#!/usr/bin/env python3
"""examples/build_examples.py -- Compile examples/example-*/*.tex to PDF and run QA checks."""

from pathlib import Path
import os
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES = ROOT / "examples"
SRC = ROOT / "src"
DRIVERS = ROOT / "drivers"
COMMON = EXAMPLES / "common"

CLEAN_EXTS = {".aux", ".log", ".nav", ".out", ".snm", ".toc", ".vrb"}
OVERFULL_RE = re.compile(r"Overfull \\hbox \(([0-9.]+)pt too wide\)")


def check_log(log_text: str) -> list[str]:
    issues: list[str] = []
    if "Package fastset Error:" in log_text:
        issues.append("Package fastset Error found in log")
    for line in log_text.splitlines():
        if line.startswith("! "):
            issues.append(f"TeX error: {line}")
        if "Missing character: There is no" in line:
            issues.append(f"Missing character: {line.strip()}")
        m = OVERFULL_RE.search(line)
        if m and float(m.group(1)) > 10.0:
            issues.append(f"Overfull hbox > 10pt: {m.group(1)}pt")
    return issues


def build_one(tex_path: Path) -> bool:
    env = os.environ.copy()
    sep = ";" if sys.platform == "win32" else ":"
    env["TEXINPUTS"] = f"{SRC.as_posix()}{sep}{DRIVERS.as_posix()}{sep}{COMMON.as_posix()}{sep}{env.get('TEXINPUTS', '')}"

    passes = 2 if "example-08" in tex_path.name else 1
    cmd = [
        "lualatex",
        "-interaction=nonstopmode",
        "-halt-on-error",
        tex_path.name,
    ]
    for _ in range(passes):
        res = subprocess.run(cmd, cwd=tex_path.parent, env=env, capture_output=True, text=True, timeout=120)
        if res.returncode != 0:
            print(f"[FAIL] {tex_path.parent.name}/{tex_path.name} (exit {res.returncode})")
            print("\n".join((res.stdout + "\n" + res.stderr).splitlines()[-25:]))
            return False

    log_path = tex_path.with_suffix(".log")
    if log_path.exists():
        issues = check_log(log_path.read_text(encoding="utf-8", errors="replace"))
        if issues:
            print(f"[FAIL] {tex_path.parent.name}/{tex_path.name} QA issues:")
            for iss in issues:
                print("  -", iss)
            return False

    for p in tex_path.parent.iterdir():
        if p.suffix in CLEAN_EXTS:
            p.unlink()

    pdf_path = tex_path.with_suffix(".pdf")
    if not pdf_path.exists():
        print(f"[FAIL] {tex_path.parent.name}: PDF not produced")
        return False

    print(f"[PASS] {tex_path.parent.name}/{pdf_path.name} ({pdf_path.stat().st_size} bytes)")
    return True


def main() -> int:
    dirs = sorted(p for p in EXAMPLES.glob("example-*") if p.is_dir())
    if len(sys.argv) > 1:
        flt = sys.argv[1]
        dirs = [d for d in dirs if flt in d.name]

    if not dirs:
        print("No example-* directories found.")
        return 1

    ok_count = 0
    for d in dirs:
        tex_files = sorted(d.glob("*.tex"))
        for tf in tex_files:
            if build_one(tf):
                ok_count += 1

    print(f"\nSUMMARY: {ok_count}/{len(dirs)} example PDFs PASSED.")
    return 0 if ok_count == len(dirs) else 1


if __name__ == "__main__":
    sys.exit(main())
