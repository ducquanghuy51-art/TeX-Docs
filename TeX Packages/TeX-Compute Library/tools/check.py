#!/usr/bin/env python3
"""Một lệnh kiểm tra cho TeX-Compute Library (plan-003, mục 10).

    python tools/check.py            # đầy đủ (gồm tầng nhanh)
    python tools/check.py fast       # cấu trúc, tên, quy tắc mã, khóa, độ phủ
    python tools/check.py perf       # so bench với bench/baseline.json
    python tools/check.py --generate # sinh lại test hợp đồng từ tools/templates/
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

import images
import oracle
from texrun import LIBRARY, TEMPLATES, compile_tex, discover, run, tex_env

PACKAGE_REQUIRED = {"package.toml", "build.lua", "README.md", "CHANGELOG.md", "src", "testfiles", "bench"}
PACKAGE_ALLOWED = PACKAGE_REQUIRED | {"drivers", "build"}
MODULE_NAME = re.compile(r"^(msg|parse|store|solve-[a-z0-9]+(-[a-z0-9]+)*|access|export)$")
CORE_MODULES = {"bigint", "rat", "surd", "number", "parse", "store", "setup", "command", "msg", "theme", "lua", "expr", "eval"}
DRIVER_NAME = re.compile(r"^draw(-[a-z0-9]+)*$")
BANNED_NAME = re.compile(r"(^|-)(batch|phase|m\d+|v\d+|extra|misc)($|-|\d)")
KEY_TYPES = {"int", "number", "rational", "rat", "real", "point", "list", "id", "ref", "macro", "choice", "bool", "text", "expr", "keyval", "map<text>"}
KEBAB = re.compile(r"^[a-z][a-z0-9]*(-[a-z0-9]+)*$")
GROUPS = {f"N{i}" for i in range(1, 9)}
MAX_FILE_LINES, MAX_FUNCTION_LINES = 600, 60

FORBIDDEN_PRIMITIVES = re.compile(
    r"\\(def|edef|gdef|xdef|newcommand|renewcommand|providecommand|makeatletter|"
    r"NewDocumentCommand|NewExpandableDocumentCommand)(?![A-Za-z_:])"
)
DOCUMENT_COMMAND = re.compile(r"\\New(Expandable)?DocumentCommand(?![A-Za-z_:])")
PRESENTATION = re.compile(
    r"\\(draw|node|fill|path|textbf|textit|color|textcolor|definecolor|usetikzlibrary)(?![A-Za-z_:])"
    r"|\{\s*(tikz|xcolor|color|booktabs)\s*\}"
)
HARDCODED_STYLE = re.compile(
    r"(?<![A-Za-z])(red|blue|green|black|gray|orange|cyan|magenta|yellow)(?![A-Za-z])"
    r"|(?<![A-Za-z_])tc[A-Z][a-z]+(?![A-Za-z_])|radius\s*=\s*[\d.]+|[\d.](pt|cm|mm)(?![A-Za-z_])"
    r"|line\s*width\s*=\s*[\d.]+|\\(bfseries|itshape|sffamily|small|footnotesize|large)(?![A-Za-z_:])"
)


def macrocode(path, guards=("code", "package")):
    """Các dòng mã (số dòng, nội dung) trong macrocode, bỏ chú thích và guard."""
    inside = False
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if re.match(r"^%    \\begin\{macrocode\}", line):
            inside = True
        elif re.match(r"^%    \\end\{macrocode\}", line):
            inside = False
        elif inside and not line.startswith("%"):
            code = re.sub(r"(?<!\\)%.*", "", line)
            if code.strip():
                yield number, code


class Report:
    def __init__(self):
        self.errors = []

    def add(self, rule, where, message):
        self.errors.append(f"[{rule}] {where}: {message}")


def check_keys(report, keys, source):
    if "keys" in keys and isinstance(keys["keys"], dict) and "type" not in keys["keys"]:
        keys = keys["keys"]
    for name, spec in keys.items():
        if not KEBAB.match(name):
            report.add("K7", source, f"khóa `{name}` không phải kebab-case")
        if spec.get("type") not in KEY_TYPES:
            report.add("K3", source, f"khóa `{name}` có kiểu không hợp lệ: {spec.get('type')!r}")
        if not spec.get("meaning"):
            report.add("K6", source, f"khóa `{name}` thiếu `meaning`")


def check_structure(report, root, manifest):
    where = root.name
    entries = {p.name for p in root.iterdir()}
    for name in sorted(PACKAGE_REQUIRED - entries):
        report.add("2", where, f"thiếu `{name}`")
    for name in sorted(entries - PACKAGE_ALLOWED):
        report.add("2", where, f"`{name}` nằm ngoài cấu trúc gói")
    for folder, patterns in (("src", [".dtx"]), ("drivers", [".dtx"]),
                             ("testfiles", [".lvt", ".tlg"]), ("bench", [".tex"])):
        for path in sorted((root / folder).glob("*")):
            if path.suffix not in patterns:
                report.add("S1" if folder in ("src", "drivers") else "2", where,
                           f"`{folder}/{path.name}` sai loại tệp")
    for field in ("name", "prefixes", "modules"):
        if field not in manifest:
            report.add("2", where, f"package.toml thiếu `{field}`")


def check_modules(report, root, manifest):
    where, name = root.name, manifest.get("name", "")
    modules, drivers = manifest.get("modules", {}), manifest.get("drivers", {})
    is_core = name == "tccore"
    for module in modules:
        if BANNED_NAME.search(module):
            report.add("S5", where, f"tên module theo đợt phát triển: `{module}`")
        if not (module in CORE_MODULES if is_core else MODULE_NAME.match(module)):
            report.add("S4", where, f"tên module không đúng chuẩn: `{module}`")
    for driver in drivers:
        if not DRIVER_NAME.match(driver):
            report.add("S4", where, f"driver chỉ được là draw: `{driver}`")
    declared = {**modules, **drivers}
    for module, deps in declared.items():
        for dep in deps:
            # tệp driver được dựa vào tệp driver khác
            if dep not in modules and not (module in drivers and dep in drivers):
                report.add("2", where, f"`{module}` phụ thuộc module không tồn tại `{dep}`")

    def cyclic(module, seen):
        return module in seen or any(cyclic(d, seen | {module}) for d in modules.get(module, []))

    for module in modules:
        if cyclic(module, set()):
            report.add("2", where, f"phụ thuộc vòng qua `{module}`")
    for folder, expected in (("src", modules), ("drivers", drivers)):
        found = {p.stem for p in (root / folder).glob("*.dtx")}
        wanted = {f"{name}-{m}" for m in expected}
        if folder == "src":
            wanted |= {name} | {f"tctheme-{t}" for t in manifest.get("themes", [])}
        for stem in sorted(found - wanted):
            report.add("2", where, f"`{folder}/{stem}.dtx` không khai báo trong package.toml")
        for stem in sorted(wanted - found):
            report.add("2", where, f"thiếu `{folder}/{stem}.dtx`")
    for module, deps in declared.items():
        folder = "src" if module in modules else "drivers"
        path = root / folder / f"{name}-{module}.dtx"
        if not path.exists():
            continue
        for number, code in macrocode(path):
            for used in re.findall(rf"\\file_input:n\s*\{{\s*{name}-([a-z0-9-]+)\.code\.tex", code):
                if used not in deps:
                    report.add("2", f"{where}/{path.name}:{number}", f"nạp `{used}` mà không khai báo")


def check_code(report, root, manifest):
    name = manifest.get("name", "")
    short = "tc" if name == "tccore" else name
    limits = manifest.get("exceptions", {})
    commands = manifest.get("commands", {})
    user_command = None
    if commands:
        user_command = re.compile(r"\\(" + "|".join(map(re.escape, commands)) + r")(?![A-Za-z_:])")
    for path in sorted([*(root / "src").glob("*.dtx"), *(root / "drivers").glob("*.dtx")]):
        lines = list(macrocode(path))
        is_driver = path.parent.name == "drivers"
        where = f"{root.name}/{path.parent.name}/{path.name}"
        if len(lines) > MAX_FILE_LINES and path.name not in limits:
            report.add("S6", where, f"{len(lines)} dòng mã, tối đa {MAX_FILE_LINES}")
        start, function = None, ""
        for number, code in lines:
            here = f"{where}:{number}"
            match = re.match(r"\\cs_(?:new|set|gset)\w*:[A-Za-z]+\s+(\\[A-Za-z_:]+)", code)
            if match:
                start, function = number, match.group(1)
            # Hàm kết thúc ở dấu } đóng thân, thụt đúng hai khoảng trắng.
            if start and re.match(r"^  \}\s*$", code):
                if number - start + 1 > MAX_FUNCTION_LINES and function not in limits:
                    report.add("S6", here, f"hàm `{function}` dài hơn {MAX_FUNCTION_LINES} dòng")
                start = None
            # Chỉ module sinh lệnh của lõi được định nghĩa lệnh tài liệu (6.7).
            allowed = path.name == "tccore-command.dtx"
            searched = DOCUMENT_COMMAND.sub("", code) if allowed else code
            if found := FORBIDDEN_PRIMITIVES.search(searched):
                report.add("L1", here, f"dùng `{found.group(0)}`")
            for owner in re.findall(r"\\(?:[lgc]_)?__([a-z]+)_", code):
                if owner != short:
                    report.add("A5", here, f"gọi tên nội bộ `__{owner}_` của mô-đun khác")
            for used in re.findall(r"\\(?:RequirePackage|usepackage)\s*(?:\[[^]]*\])?\{([^}]*)\}", code):
                for package in used.split(","):
                    if package.strip().startswith("fast") and package.strip() != name:
                        report.add("L7", here, f"nạp gói tính toán khác `{package.strip()}`")
            if not is_driver and (found := PRESENTATION.search(code)):
                report.add("L6", here, f"mã trình bày trong src/: `{found.group(0)}`")
            if is_driver and (found := HARDCODED_STYLE.search(code)):
                report.add("H1", here, f"viết cứng hình thức: `{found.group(0)}`")
            theme_file = path.name.startswith("tctheme-")  # viết bằng API công khai (7.5)
            if user_command and not theme_file and (found := user_command.search(code)):
                report.add("A4", here, f"gọi lệnh người dùng `{found.group(0)}`")


def check_registry(report, root, manifest, shared_keys):
    where = f"{root.name}/package.toml"
    own = manifest.get("keys", {})
    check_keys(report, own, where)
    for key, spec in own.items():
        base = shared_keys.get(key)
        if base and (spec.get("type"), spec.get("meaning")) != (base.get("type"), base.get("meaning")):
            report.add("K6", where, f"khóa `{key}` khác nghĩa hoặc kiểu so với keys.toml")
    commands = manifest.get("commands", {})
    prefixes = manifest.get("prefixes", [])
    for command, spec in commands.items():
        if not any(command.startswith(p) for p in prefixes):
            report.add("6.5", where, f"`{command}` sai tiền tố")
        for field, allowed in (("group", GROUPS), ("level", {"basic", "advanced"}),
                               ("status", {"experimental", "stable", "deprecated"})):
            if spec.get(field) not in allowed:
                report.add("6.7", where, f"`{command}`: `{field}` không hợp lệ")
        for key in spec.get("keys", []):
            if key not in shared_keys and key not in own:
                report.add("K6", where, f"`{command}` dùng khóa chưa khai báo `{key}`")
    in_code = set()
    for path in [*(root / "src").glob("*.dtx"), *(root / "drivers").glob("*.dtx")]:
        for _number, code in macrocode(path):
            in_code.update(re.findall(r"\\tc_command_new:nnn\s*\{\s*\\?([A-Za-z]+)", code))
    for command in sorted(in_code - set(commands)):
        report.add("6.7", where, f"`{command}` có trong mã nhưng không có trong sổ")
    for command in sorted(set(commands) - in_code):
        report.add("6.7", where, f"`{command}` có trong sổ nhưng không có trong mã")


def contract_tests(name):
    for template in sorted(TEMPLATES.glob("contract-*.lvt")):
        text = template.read_text(encoding="utf-8").replace("@NAME@", name)
        yield template.name, text


def bench_files(name, manifest):
    """Tệp đo G2 sinh từ mẫu: nạp gói, và nạp cùng các driver."""
    template = (TEMPLATES / "bench-load.tex").read_text(encoding="utf-8")
    files = {"load.tex": template.replace("@OPTIONS@", "").replace("@NAME@", name)}
    drivers = ",".join(d for d in ("draw",) if d in manifest.get("drivers", {}))
    if drivers:
        files["load-drivers.tex"] = template.replace("@OPTIONS@", f"[{drivers}]").replace("@NAME@", name)
    return files


def check_bench(report, root, manifest):
    """Công thức đo chung (plan-007, 5.0e): load, load-drivers (G2) và solve (G4)."""
    where, name = root.name, manifest.get("name", "")
    for filename, expected in bench_files(name, manifest).items():
        path = root / "bench" / filename
        if not path.exists() or path.read_text(encoding="utf-8").replace("\r\n", "\n") != expected:
            report.add("G2", f"{where}/bench/{filename}", "khác mẫu; chạy check.py --generate")
    if name != "tccore" and manifest.get("commands"):
        solve = root / "bench" / "solve.tex"
        if not solve.exists():
            report.add("G4", where, "thiếu bench/solve.tex (bài giải cố định của gói)")
        elif not re.search(rf"\\usepackage(\[[^\]]*\])?\{{{name}\}}", solve.read_text(encoding="utf-8")):
            report.add("G4", f"{where}/bench/solve.tex", f"không nạp gói `{name}`")


def check_coverage(report, root, manifest):
    where, name = root.name, manifest.get("name", "")
    tests = ""
    for path in sorted((root / "testfiles").glob("*.lvt")):
        text = path.read_text(encoding="utf-8")
        tests += text
        if not text.isascii():
            report.add("T1", f"{where}/testfiles/{path.name}", "không thuần ASCII")
        if not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*-\d\d\.lvt$", path.name):
            report.add("T1", f"{where}/testfiles/{path.name}", "tên phải là <module>-NN.lvt")
        if not path.with_suffix(".tlg").exists():
            report.add("T1", f"{where}/testfiles/{path.name}", "thiếu .tlg")
    for filename, expected in contract_tests(name):
        path = root / "testfiles" / filename
        if not path.exists() or path.read_text(encoding="utf-8") != expected:
            report.add("T3", f"{where}/testfiles/{filename}", "khác mẫu; chạy check.py --generate")
    used = {k for spec in manifest.get("commands", {}).values() for k in spec.get("keys", [])}
    for key in sorted(used):
        if not re.search(rf"(?<![A-Za-z_-]){key}\s*[=,}}]", tests):
            report.add("T2", where, f"khóa `{key}` chưa có test")
    for command in manifest.get("commands", {}):
        if not re.search(rf"\\{command}(?![A-Za-z])", tests):
            report.add("T2", where, f"lệnh `{command}` chưa có test")
    for path in (root / "src").glob("*.dtx"):
        for _number, code in macrocode(path):
            for message in re.findall(r"\\(?:msg_new:nn(?:nn|n)|tc_msg_new:nnnn)\s*\{[^}]*\}\s*\{\s*([a-z-]+)", code):
                if message not in tests:
                    report.add("T2", where, f"thông báo `{message}` chưa có test")


def check_tracked(report, library):
    done = subprocess.run(["git", "ls-files", "--", "."], cwd=library, capture_output=True, text=True)
    for line in done.stdout.splitlines():
        if line.endswith((".sty", ".code.tex", ".ins")):
            report.add("S2", line, "tệp sinh tự động đang được Git theo dõi")


def fast(library=LIBRARY, packages=None):
    report = Report()
    keys = tomllib.loads((library / "keys.toml").read_text(encoding="utf-8"))
    check_keys(report, keys, "keys.toml")
    if not re.match(r"^\d+\.\d+\.\d+(-[\w.]+)? \d{4}-\d\d-\d\d\s*$", (library / "VERSION").read_text()):
        report.add("9", "VERSION", "phải có dạng `<SemVer> <YYYY-MM-DD>`")
    check_tracked(report, library)
    for root in packages if packages is not None else discover(library):
        manifest = tomllib.loads((root / "package.toml").read_text(encoding="utf-8"))
        check_structure(report, root, manifest)
        check_modules(report, root, manifest)
        check_code(report, root, manifest)
        check_registry(report, root, manifest, keys)
        check_coverage(report, root, manifest)
        check_bench(report, root, manifest)
    return report.errors


WARNING = re.compile(r"^(LaTeX.*Warning|Package \S+ Warning|Class \S+ Warning|Overfull|Underfull|pdfTeX warning).*", re.M)


def warnings_in(folder):
    found = []
    for log in sorted(folder.rglob("*.log")):
        for match in WARNING.finditer(log.read_text(encoding="utf-8", errors="replace")):
            found.append(f"{log.name}: {match.group(0)}")
    return found


def clean_install(root, name, work):
    """Cài vào một TEXMFHOME trống rồi biên dịch từ đó."""
    home = work / "texmf"
    packages_to_install = [root]
    if (LIBRARY / "core").is_dir():
        packages_to_install.insert(0, LIBRARY / "core")
    for package in dict.fromkeys(packages_to_install):
        run(["l3build", "install", "--texmfhome", str(home)], package)
    env = tex_env(TEXMFHOME=home.as_posix())
    # Mọi engine: test l3build đổi bảng catcode nên không bắt được lỗi lúc nạp.
    for engine, options in [(e, o) for e in ("pdflatex", "xelatex", "lualatex")
                            for o in ("", "[draw]")]:
        source = ("\\documentclass{article}\n\\usepackage" + options + "{" + name + "}\n"
                  "\\begin{document}\nx\n\\end{document}\n")
        compile_tex(work, source, env, engine=engine, recorder=True)
        loaded = [line for line in (work / "job.fls").read_text(errors="replace").splitlines()
                  if line.startswith("INPUT ") and line.endswith(f"/{name}.sty")]
        if not loaded or "/texmf/" not in loaded[0]:
            raise RuntimeError(f"{name}.sty không được nạp từ bản vừa cài: {loaded}")
        if found := warnings_in(work):
            raise RuntimeError("cảnh báo khi cài sạch: " + "; ".join(found))
    if name == "fastlinalg":
        if found := images.check(work, name, env, compile_tex):
            raise RuntimeError("; ".join(found))


ENGINES = ("pdftex", "xetex", "luatex")
PARTS = (*ENGINES, "rest")
MAINLINE = "rebuild"


def changed_packages(library, base):
    """Gói có tệp đổi so với `base`; đổi lõi, công cụ hay workflow thì mọi gói."""
    done = subprocess.run(["git", "diff", "--name-only", f"{base}...HEAD"], cwd=library,
                          capture_output=True, text=True)
    top = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=library,
                         capture_output=True, text=True).stdout.strip()
    prefix = library.resolve().relative_to(Path(top).resolve()).as_posix() + "/"
    files = [line for line in done.stdout.splitlines()]
    everything = any(not f.startswith(prefix) or f[len(prefix):].split("/")[0] in ("core", "tools", "keys.toml", "build-common.lua")
                     for f in files)
    names = [p.name for p in discover(library)]
    if everything:
        return names
    return [n for n in names if any(f.startswith(prefix + n + "/") for f in files)]


def matrix(library, ref, base):
    """Ma trận job cho Actions: gói x phần x bản TeX Live."""
    names = [p.name for p in discover(library)]
    if ref != MAINLINE and base:
        names = changed_packages(library, base)
    texlive = ["latest", "2025"] if ref == MAINLINE else ["latest"]
    return {"include": [{"package": n, "part": part, "texlive": tl}
                        for n in names for part in PARTS for tl in texlive]}


def full(packages, part=None):
    errors = []
    for root in packages:
        name = tomllib.loads((root / "package.toml").read_text(encoding="utf-8"))["name"]
        steps = [("check", ["l3build", "check"]), ("doc", ["l3build", "doc"]), ("ctan", ["l3build", "ctan"])]
        if part in ENGINES:
            steps = [("check", ["l3build", "check", "-e", part])]
        elif part == "rest":
            steps = steps[1:]
        for step, command in steps:
            print(f"  {root.name}: l3build {step}", flush=True)
            try:
                run(command, root)
            except RuntimeError as problem:
                errors.append(f"[{step}] {root.name}: {problem}")
                break
            build = root / "build"
            folders = {"check": build.glob("test*"), "doc": [build / "doc"], "ctan": []}[step]
            for folder in folders:
                errors += [f"[G6] {root.name}: {w}" for w in warnings_in(folder)]
        if part in ENGINES:
            continue
        print(f"  {root.name}: cài sạch", flush=True)
        try:
            with tempfile.TemporaryDirectory() as tmp:
                clean_install(root, name, Path(tmp))
        except RuntimeError as problem:
            errors.append(f"[install] {root.name}: {problem}")
        finally:
            # `l3build doc` và `l3build ctan` để lại PDF, zip ở gốc gói.
            for leftover in [*root.glob("*.pdf"), *root.glob("*.zip")]:
                leftover.unlink()
    return errors


def generate(packages):
    for root in packages:
        name = tomllib.loads((root / "package.toml").read_text(encoding="utf-8"))["name"]
        for filename, text in contract_tests(name):
            (root / "testfiles" / filename).write_text(text, encoding="utf-8", newline="\n")
        manifest = tomllib.loads((root / "package.toml").read_text(encoding="utf-8"))
        for filename, text in bench_files(name, manifest).items():
            (root / "bench" / filename).write_text(text, encoding="utf-8", newline="\n")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    parser.add_argument("tier", nargs="?", default="full", choices=["fast", "full", "perf", "tools", "list", "matrix"])
    parser.add_argument("--package", help="chỉ một gói, theo tên thư mục")
    parser.add_argument("--generate", action="store_true")
    parser.add_argument("--part", choices=PARTS, help="full: một engine, hoặc `rest` (tài liệu, ctan, cài sạch, oracle)")
    parser.add_argument("--ref", default=MAINLINE, help="matrix: tên nhánh")
    parser.add_argument("--base", help="matrix: commit gốc để chọn gói đổi")
    parser.add_argument("--no-tools", action="store_true", help="full: bỏ test công cụ (chạy ở job riêng)")
    parser.add_argument("--baseline", type=Path, default=LIBRARY / "bench" / "baseline.json")
    args = parser.parse_args()
    packages = [p for p in discover(LIBRARY) if not args.package or p.name == args.package]
    if not packages:
        sys.exit(f"không có gói `{args.package}`")
    if args.generate:
        generate(packages)
        return
    if args.tier == "matrix":
        print(json.dumps(matrix(LIBRARY, args.ref, args.base)))
        return
    if args.tier == "list":
        print(json.dumps([p.name for p in packages]))
        return
    if args.tier == "tools":
        try:
            run([sys.executable, "-m", "unittest", "discover", "-s", "tools", "-q"], LIBRARY)
        except RuntimeError as problem:
            sys.exit(f"[tools] {problem}")
        return
    if args.tier == "perf":
        sys.exit(subprocess.run([sys.executable, str(Path(__file__).with_name("bench.py")),
                                 "check", "--baseline", str(args.baseline)]).returncode)
    errors = fast(LIBRARY, packages)
    print(f"tầng nhanh: {len(errors)} lỗi, {len(packages)} gói")
    if args.tier == "full" and not errors:
        for label, command in ((("test công cụ", [sys.executable, "-m", "unittest", "discover", "-s", "tools", "-q"]),) if not (args.no_tools or args.part) else ()):
            print(f"  {label}", flush=True)
            try:
                run(command, LIBRARY)
            except RuntimeError as problem:
                errors.append(f"[tools] {problem}")
        errors += full(packages, args.part)
        if args.part in (None, "rest"):
            print("  oracle", flush=True)
            errors += oracle.check(packages)
    for error in errors:
        print(error)
    print("ĐẠT" if not errors else f"HỎNG: {len(errors)} lỗi")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
