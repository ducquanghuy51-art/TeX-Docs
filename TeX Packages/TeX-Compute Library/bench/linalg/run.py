#!/usr/bin/env python3
"""G2 và G3 của plan-003 cho fastlinalg: gói mới so với gói cũ.

    python bench/linalg/run.py [--runs N] [--cases N]

- Nạp: thời gian đồng hồ của pdflatex, trung vị, trừ tài liệu rỗng.
- Giải: \\sys_timer: quanh cùng bộ đầu vào của tools/compare_legacy.py.
"""
import argparse
import json
import os
import re
import statistics
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIBRARY = HERE.parents[1]
sys.path.insert(0, str(LIBRARY / "tools"))
import compare_legacy as legacy  # noqa: E402
from texrun import run  # noqa: E402


def environment(old):
    paths = ([legacy.OLD / "src", legacy.OLD / "drivers"] if old else
             [legacy.NEW / "build" / "unpacked", LIBRARY / "core" / "build" / "unpacked"])
    return {**os.environ, "TEXINPUTS": os.pathsep.join([".", *(p.as_posix() for p in paths), ""])}


def pdflatex(work, source, old):
    (work / "job.tex").write_text(source, encoding="utf-8")
    start = time.perf_counter()
    run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "job.tex"], work, environment(old))
    return time.perf_counter() - start


def load(runs):
    jobs = {"rỗng": ("", False), "cũ": ("\\usepackage{fastlinalg}", True),
            "mới": ("\\usepackage{fastlinalg}", False),
            "mới, explain": ("\\usepackage[explain]{fastlinalg}", False),
            "mới, draw": ("\\usepackage[draw]{fastlinalg}", False)}
    samples = {name: [] for name in jobs}
    with tempfile.TemporaryDirectory() as tmp:
        for _ in range(runs):  # xen kẽ để nhiễu chia đều
            for name, (preamble, old) in jobs.items():
                source = f"\\documentclass{{article}}\n{preamble}\n\\begin{{document}}\nx\n\\end{{document}}\n"
                samples[name].append(pdflatex(Path(tmp), source, old))
    empty = statistics.median(samples.pop("rỗng"))
    return {name: round(statistics.median(v) - empty, 3) for name, v in samples.items()}


def ticks(codes, old):
    """Số giây TeX dùng cho mọi ca, theo lô như khi so kết quả."""
    total = 0
    for start in range(0, len(codes), legacy.BATCH):
        body = "".join(code + "\n" for code in codes[start:start + legacy.BATCH])
        source = ("\\documentclass{article}\n\\usepackage{fastlinalg}\n\\begin{document}\n"
                  "\\ExplSyntaxOn\\int_new:N\\l_bench_int\\int_set:Nn\\l_bench_int{\\sys_timer:}\\ExplSyntaxOff\n"
                  "\\LPSetup{on-error=warning}\n" + body +
                  "\\ExplSyntaxOn\\iow_term:e{TICKS~\\int_eval:n{\\sys_timer:-\\l_bench_int}}\\ExplSyntaxOff\n"
                  "x\n\\end{document}\n")
        with tempfile.TemporaryDirectory() as tmp:
            pdflatex(Path(tmp), source, old)
            log = (Path(tmp) / "job.log").read_text(encoding="utf-8", errors="replace")
        total += int(re.search(r"TICKS (\d+)", log)[1])
    return total / 65536


def solve(runs, cases):
    result = {}
    for name, (generate, _view, count) in legacy.CATEGORIES.items():
        rng = legacy.random.Random(legacy.SEED)
        codes = [generate(rng, i) for i in range(min(count, cases))]
        seconds = {}
        for side, label in ((0, "cũ"), (1, "mới")):
            seconds[label] = statistics.median(ticks([c[side] for c in codes], side == 0) for _ in range(runs))
        result[name] = {"ca": len(codes), "cũ_ms": round(seconds["cũ"] / len(codes) * 1000, 2),
                        "mới_ms": round(seconds["mới"] / len(codes) * 1000, 2),
                        "cũ/mới": round(seconds["cũ"] / seconds["mới"], 2)}
        print(name, result[name], flush=True)
    return result


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    parser.add_argument("--runs", type=int, default=5)
    parser.add_argument("--cases", type=int, default=1000)
    args = parser.parse_args()
    data = {"load_s": load(args.runs)}
    print("nạp", data["load_s"], flush=True)
    data["solve"] = solve(args.runs, args.cases)
    (HERE / "results.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
