#!/usr/bin/env python3
"""Đo tốc độ (plan-003, mục 5.2).

    python tools/bench.py old      # mốc các gói *Compute cũ (bước 0)
    python tools/bench.py update   # ghi mốc thư viện mới
    python tools/bench.py check    # so với mốc (G2, G4)

- Thời gian nạp: thời gian đồng hồ của pdflatex, trung vị, trừ tài liệu rỗng.
- Phép cơ bản: \\sys_timer: quanh vòng lặp, trung vị, trừ vòng lặp rỗng.
Gói được nạp thẳng từ cây nguồn qua TEXINPUTS, không dùng bản đã cài.
"""
import argparse
import datetime
import hashlib
import json
import os
import platform
import re
import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from texrun import LIBRARY, TEMPLATES, discover, run

OLD = LIBRARY.parent / "TeX-Compute Packages"
PACKAGES = {
    "fastcalc": "FuncCompute",
    "fastgraph": "GraphCompute",
    "fastgeo": "GeoCompute",
    "fastprob": "ProbCompute",
    "fastlinalg": "LinAlgCompute",
    "fastseq": "SeqCompute",
    "fasttrig": "TrigCompute",
    "fastset": "SetCompute",
    "faststats": "StatCompute",
}
ITERATIONS = 20000
LOAD_LIMIT_S = 0.5
NOISE_FLOOR_S = 0.05
OPERATIONS = {
    "int_assign": r"\int_set:Nn \l_tmpa_int { 123 + 456 }",
    "fp_multiply": r"\fp_set:Nn \l_tmpa_fp { 1.2345 * 6.789 }",
    "fp_sqrt": r"\fp_set:Nn \l_tmpa_fp { sqrt(2.5) }",
    "fp_sin": r"\fp_set:Nn \l_tmpa_fp { sin(1.2345) }",
}


def environment(folder=None):
    env = dict(os.environ)
    if folder:
        root = OLD / folder
        paths = [".", f"{(root / 'src').as_posix()}//", f"{(root / 'drivers').as_posix()}//"]
        # Phần tử rỗng cuối cùng giữ lại đường dẫn mặc định của TeX.
        env["TEXINPUTS"] = os.pathsep.join(paths) + os.pathsep
    return env


def pdflatex(work, source, env):
    (work / "b.tex").write_text(source, encoding="utf-8")
    start = time.perf_counter()
    done = subprocess.run(
        ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "-recorder", "b.tex"],
        cwd=work, env=env, capture_output=True, timeout=600,
    )
    elapsed = time.perf_counter() - start
    log = (work / "b.log").read_text(encoding="utf-8", errors="replace")
    if done.returncode:
        sys.exit(f"pdflatex lỗi:\n{log[-2000:]}")
    return elapsed, log


def document(preamble="", body="x"):
    return f"\\documentclass{{article}}\n{preamble}\n\\begin{{document}}\n{body}\n\\end{{document}}\n"


def check_source_tree(work, name, folder):
    """Dừng nếu <name>.sty không được lấy từ cây nguồn đang đo."""
    for line in (work / "b.fls").read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("INPUT ") and line.endswith(f"/{name}.sty"):
            if f"/{folder}/" not in line:
                sys.exit(f"{name}.sty được nạp từ ngoài cây nguồn: {line[6:]}")
            return
    sys.exit(f"không thấy {name}.sty trong .fls")


def measure_load(work, runs):
    jobs = {"(empty)": None, **PACKAGES}
    samples = {name: [] for name in jobs}
    # Xen kẽ các gói theo lượt để nhiễu của máy chia đều.
    for _ in range(runs):
        for name, folder in jobs.items():
            preamble = f"\\usepackage{{{name}}}" if folder else ""
            elapsed, _log = pdflatex(work, document(preamble), environment(folder))
            if folder:
                check_source_tree(work, name, folder)
            samples[name].append(elapsed)
    empty = statistics.median(samples.pop("(empty)"))
    return {
        "empty_document_s": round(empty, 3),
        "packages_s": {
            name: {
                "median_minus_empty": round(statistics.median(values) - empty, 3),
                "samples": [round(v, 3) for v in values],
            }
            for name, values in samples.items()
        },
    }


def measure_operations(work, runs):
    loops = {"(empty)": "", **OPERATIONS}
    body = "\\ExplSyntaxOn\n\\int_new:N \\l__bench_start_int\n"
    for name, code in loops.items():
        body += (
            "\\int_set:Nn \\l__bench_start_int { \\sys_timer: }\n"
            f"\\int_step_inline:nn {{ {ITERATIONS} }} {{ {code} }}\n"
            f"\\iow_term:x {{ BENCH~{name}~\\int_eval:n {{ \\sys_timer: - \\l__bench_start_int }} }}\n"
        )
    body += "\\ExplSyntaxOff\nx"
    samples = {name: [] for name in loops}
    for _ in range(runs):
        _elapsed, log = pdflatex(work, document(body=body), environment())
        found = dict(re.findall(r"BENCH (\S+) (\d+)", log))
        for name in loops:
            samples[name].append(int(found[name]) / 65536)
    empty = statistics.median(samples.pop("(empty)"))
    return {
        "iterations": ITERATIONS,
        "microseconds_per_operation": {
            name: round((statistics.median(values) - empty) / ITERATIONS * 1e6, 1)
            for name, values in samples.items()
        },
    }


def output(*command):
    return subprocess.run(command, cwd=LIBRARY, capture_output=True, text=True, check=True).stdout


def measure_library(runs, skip_failing=False):
    """Tỉ số thời gian so với một phép chuẩn, để bớt phụ thuộc máy."""
    reference = "\\ExplSyntaxOn\\int_step_inline:nn{2000}{\\fp_set:Nn\\l_tmpa_fp{sin(1.2345)}}\\ExplSyntaxOff x"
    jobs = {"(empty)": (document(), None), "(reference)": (document(body=reference), None)}
    core = LIBRARY / "core"
    pkgs = [p for p in discover() if TEMPLATES not in p.parents]
    if not pkgs:
        return {"reference_s": 0.0, "jobs": {}}
    if (core / "build.lua").is_file():
        run(["l3build", "unpack"], core)
    for root in pkgs:
        run(["l3build", "unpack"], root)
        unpacked = (root / "build" / "unpacked").as_posix()
        core_unpacked = (core / "build" / "unpacked").as_posix()
        texinputs = [p for p in (".", unpacked, core_unpacked if (core / "build" / "unpacked").is_dir() else "") if p]
        env = dict(os.environ, TEXINPUTS=os.pathsep.join([*texinputs, ""]))
        for path in sorted((root / "bench").glob("*.tex")):
            jobs[f"{root.name}/{path.stem}"] = (path.read_text(encoding="utf-8"), env)
    digests = {name: hashlib.sha256(source.encode()).hexdigest()[:12] for name, (source, _) in jobs.items()}
    with tempfile.TemporaryDirectory() as tmp:
        if skip_failing:  # commit gốc có thể chưa có lệnh mà bài đo mới dùng
            for name, (source, env) in list(jobs.items()):
                try:
                    pdflatex(Path(tmp), source, env or environment())
                except SystemExit:
                    print(f"bỏ qua {name}: không biên dịch được")
                    del jobs[name]
        samples = {name: [] for name in jobs}
        for _ in range(runs):
            for name, (source, env) in jobs.items():
                elapsed, _log = pdflatex(Path(tmp), source, env or environment())
                samples[name].append(elapsed)
    median = {name: statistics.median(values) for name, values in samples.items()}
    empty, unit = median.pop("(empty)"), median.pop("(reference)")
    unit -= empty
    return {
        "reference_s": round(unit, 3),
        "jobs": {
            name: {"seconds": round(value - empty, 3), "ratio": round((value - empty) / unit, 3),
                   "source": digests[name]}
            for name, value in median.items()
        },
    }


def regressions(base, current):
    """G2: nạp <= 0,5 s. G4: chậm hơn mốc quá 10% và quá 0,05 s."""
    found = []
    for name, job in current["jobs"].items():
        if name.endswith(("/load", "/load-draw")) and job["seconds"] > LOAD_LIMIT_S:
            found.append(f"[G2] {name}: nạp {job['seconds']} s, ngưỡng {LOAD_LIMIT_S} s")
        old = base.get("jobs", {}).get(name)
        # bài đo đã đổi nội dung thì hai số không so được
        if old is None or old.get("source") != job.get("source"):
            continue
        allowed = old["ratio"] * current["reference_s"]
        if job["seconds"] > allowed * 1.10 and job["seconds"] - allowed > NOISE_FLOOR_S:
            found.append(f"[G4] {name}: tỉ số {old['ratio']} -> {job['ratio']}")
    return found


def self_test(base, current):
    """Mốc hạ còn một nửa phải làm mọi bài đủ lớn báo G4; nếu không, cổng vô dụng."""
    lowered = {"jobs": {name: {**job, "ratio": job["ratio"] / 2} for name, job in base.get("jobs", {}).items()}}
    compared = [name for name, job in current["jobs"].items()
                if job["seconds"] > 4 * NOISE_FLOOR_S
                and lowered["jobs"].get(name, {}).get("source", "?") == job.get("source")]
    flagged = [line for line in regressions(lowered, current) if line.startswith("[G4]")]
    return compared, [name for name in compared if not any(f" {name}:" in line for line in flagged)]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    parser.add_argument("mode", choices=["old", "update", "check"])
    parser.add_argument("--runs", type=int, default=5)
    parser.add_argument("--self-test", action="store_true",
                        help="với check: kiểm cả việc cổng G4 báo đỏ khi mốc hạ một nửa")
    parser.add_argument("--baseline", type=Path, default=LIBRARY / "bench" / "baseline.json")
    parser.add_argument("--skip-failing", action="store_true",
                        help="với update: bỏ bài không biên dịch được")
    args = parser.parse_args()
    data = json.loads(args.baseline.read_text(encoding="utf-8")) if args.baseline.exists() else {}
    if args.mode == "check":
        if "library" not in data:
            sys.exit(f"{args.baseline} chưa có mốc thư viện; chạy `bench.py update`")
        current = measure_library(args.runs)
        for name, job in current["jobs"].items():
            old = data["library"].get("jobs", {}).get(name, {})
            same = old.get("source") == job["source"]
            print(f"  {name}: {job['seconds']} s, tỉ số {job['ratio']}"
                  + (f", mốc {old['ratio']}" if same else ", không có mốc"))
        found = regressions(data["library"], current)
        if args.self_test:
            compared, missed = self_test(data["library"], current)
            print(f"tự kiểm: {len(compared)} bài, mốc hạ một nửa")
            if missed:
                found.append(f"[G4] cổng không báo đỏ khi mốc hạ một nửa: {missed}")
            elif not compared:
                print("tự kiểm: bỏ qua (chưa có bài đo nào > 0,2 s)")
        print("\n".join(found) or "hiệu năng đạt")
        sys.exit(1 if found else 0)
    result = {
        "date": datetime.datetime.now().isoformat(timespec="seconds"),
        "commit": output("git", "rev-parse", "HEAD").strip(),
        "tex": output("pdflatex", "--version").splitlines()[0],
        "machine": {"os": platform.platform(), "cpu": platform.processor(), "cores": os.cpu_count()},
        "runs": args.runs,
    }
    if args.mode == "update":
        result.update(measure_library(args.runs, args.skip_failing))
        data["library"] = result
    else:
        result["uncommitted_changes"] = bool(output("git", "status", "--porcelain", "--", str(OLD)).strip())
        with tempfile.TemporaryDirectory() as tmp:
            result["load"] = measure_load(Path(tmp), args.runs)
            result["operations"] = measure_operations(Path(tmp), args.runs)
        data["old"] = result
    args.baseline.parent.mkdir(parents=True, exist_ok=True)
    args.baseline.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
