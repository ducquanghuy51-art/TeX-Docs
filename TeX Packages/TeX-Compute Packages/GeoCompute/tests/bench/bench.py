#!/usr/bin/env python3
"""Performance / memory benchmark for fastgeo (Phase 0, task 0.5).

Each scenario generates a LaTeX document in a scratch directory, compiles it with ONE pdflatex pass and records

  * wall-clock time of the compilation (time.perf_counter around the subprocess, includes TeX start-up),
  * TeX memory statistics read from the log (strings, string characters, multiletter control sequences, words of memory),
  * whether the run ended with "TeX capacity exceeded" (and which resource, and the last id being processed).

Fast scenarios are repeated (default 3 times, the median is reported); scenarios whose single run exceeds
--slow-seconds are run only once, and the report says so.

Run it on an otherwise idle machine; the harness records the CPU load percentage before each scenario and the
machine description, because absolute times depend on both.

  python bench/bench.py                    # all scenarios
  python bench/bench.py -k B1              # only scenarios whose name contains "B1"
  python bench/bench.py --sty /path/to/other/fastgeo.sty --tag patched
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import platform
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "bench" / "results"


# ---------------------------------------------------------------- scenario generators
def doc(body: str, preamble: str = "") -> str:
    return "\\documentclass{article}\n\\usepackage{fastgeo}\n" + preamble + "\\begin{document}\n" + body + "\n\\end{document}\n"


def b_triangles(n: int, reuse_ids: bool) -> str:
    lines = []
    for i in range(1, n + 1):
        k = "" if reuse_ids else str(i)
        lines.append(f"\\GeoPoint{{id=a{k},pos={{{i},0}}}}\\GeoPoint{{id=b{k},pos={{0,{i + 3}}}}}\\GeoPoint{{id=c{k},pos={{-{i + 1},2}}}}")
        lines.append(f"\\GeoTriangle{{id=t{k},points={{a{k},b{k},c{k}}},centers={{circumcenter=o{k},orthocenter=h{k},incenter=i{k}}}}}")
    return doc("\n".join(lines) + "\nlast: \\GeoVal{o%s.x}\n" % ("" if reuse_ids else str(n)))


def b_objects(n: int) -> str:
    lines = []
    for i in range(1, n + 1):
        lines.append(f"\\GeoPoint{{id=p{i},pos={{{i},{i % 7}}}}}\\GeoCircle{{id=k{i},center=p{i},r={i % 5 + 1}}}")
        if i > 1:
            lines.append(f"\\GeoLine{{id=l{i},through={{p{i - 1},p{i}}}}}")
    return doc("\n".join(lines) + "\nlast: \\GeoVal{k%d.r}\n" % n)


def b_optimize(core: bool = False) -> str:
    body = (
        "\\GeoPoint{id=A,pos={-2,0}}\\GeoPoint{id=B,pos={2,0}}\n"
        "\\GeoOptimize{var=\\tvar, from=0, to=3.14159265, steps=30, mode=max, target=Tt.area, opt-var-out=bestT, opt-val-out=bestA}\n"
        " {\\GeoPoint{id=Pp,pos={2*cos(\\tvar),2*sin(\\tvar)}}\\GeoTriangle{id=Tt,points={A,B,Pp}@OBJ@}}\n"
        "best t = \\GeoVal{bestT}, best area = \\GeoVal{bestA}\n"
    ).replace("@OBJ@", ",objects=core" if core else "")
    return doc(body)


def b_load() -> str:
    return doc("x")


def b_noload() -> str:
    return "\\documentclass{article}\n\\begin{document}\nx\n\\end{document}\n"


def b_file(path: str):
    p = ROOT / path
    return p.read_text(encoding="utf-8", errors="replace").replace("../../fastgeo", "fastgeo")


# name -> (generator, max runs hint)
SCENARIOS = {
    "B0a_article_only": lambda: b_noload(),
    "B0b_load_only": lambda: b_load(),
    "B1_triangles_N001": lambda: b_triangles(1, False),
    "B1_triangles_N010": lambda: b_triangles(10, False),
    "B1_triangles_N040": lambda: b_triangles(40, False),
    "B1_triangles_N100": lambda: b_triangles(100, False),
    "B1_triangles_N200": lambda: b_triangles(200, False),      # expected to overflow the string pool (DG-03 sec. 2.3)
    "B2_triangles_reuse_N250": lambda: b_triangles(250, True),
    "B3_optimize_30steps": lambda: b_optimize(),
    "B3b_optimize_core": lambda: b_optimize(True),
    "B4_objects_N200": lambda: b_objects(200),
    "B5_example_vmo_2024": lambda: b_file("examples/vmo_2024_geometry/vmo_2024_geometry.tex"),
    "B5_example_feuerbach": lambda: b_file("examples/feuerbach_theorem/feuerbach_theorem.tex"),
}


# ---------------------------------------------------------------- measuring
STAT_PATTERNS = {
    "strings": re.compile(r"^\s*(\d+) strings out of (\d+)", re.M),
    "string_chars": re.compile(r"^\s*(\d+) string characters out of (\d+)", re.M),
    "words_of_memory": re.compile(r"^\s*(\d+) words of memory out of (\d+)", re.M),
    "multiletter_cs": re.compile(r"^\s*(\d+) multiletter control sequences out of ([\d+]+)", re.M),
}


def parse_stats(log: str) -> dict:
    out = {}
    for k, rx in STAT_PATTERNS.items():
        m = rx.search(log)
        if m:
            out[k] = int(m.group(1))
            out[k + "_limit"] = m.group(2)
    m = re.search(r"! TeX capacity exceeded, sorry \[([^\]]+)\]", log)
    if m:
        out["capacity_exceeded"] = m.group(1)
        ctx = re.search(r"! TeX capacity exceeded.*?\n(.*?)\n", log, re.S)
        ids = re.findall(r"\{t(\d+)", log[m.start():m.start() + 600])
        if ids:
            out["overflow_near_triangle"] = int(ids[0])
    out["tex_errors"] = len(re.findall(r"^!", log, re.M))
    out["fastgeo_warnings"] = len(re.findall(r"Package fastgeo Warning", log))
    return out


def cpu_load_percent() -> float | None:
    try:
        r = subprocess.run(["powershell", "-NoProfile", "-Command",
                            "(Get-CimInstance Win32_Processor | Measure-Object -Property LoadPercentage -Average).Average"],
                           capture_output=True, text=True, timeout=30)
        return float(r.stdout.strip())
    except Exception:
        return None


def machine_info() -> dict:
    info = dict(platform=platform.platform(), python=platform.python_version(), logical_cores=os.cpu_count())
    try:
        r = subprocess.run(["powershell", "-NoProfile", "-Command",
                            "(Get-CimInstance Win32_Processor).Name; [math]::Round((Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory/1GB,1)"],
                           capture_output=True, text=True, timeout=30)
        lines = [x.strip() for x in r.stdout.splitlines() if x.strip()]
        info["cpu"], info["ram_gb"] = lines[0], float(lines[1])
    except Exception:
        pass
    try:
        info["tex"] = subprocess.run(["pdflatex", "--version"], capture_output=True, text=True).stdout.splitlines()[0]
    except Exception:
        pass
    return info


def run_once(tex: str, sty: Path, timeout: int) -> dict:
    work = Path(tempfile.mkdtemp(prefix="fgbench_"))
    try:
        shutil.copy(sty, work / "fastgeo.sty")
        (work / "doc.tex").write_text(tex, encoding="utf-8", newline="\n")
        env = dict(os.environ, max_print_line="10000", SOURCE_DATE_EPOCH="1700000000", FORCE_SOURCE_DATE="1")
        t0 = time.perf_counter()
        try:
            p = subprocess.run(["pdflatex", "-interaction=nonstopmode", "doc.tex"], cwd=work, env=env,
                               capture_output=True, timeout=timeout)
            rc, timed_out = p.returncode, False
        except subprocess.TimeoutExpired:
            rc, timed_out = -9, True
        secs = time.perf_counter() - t0
        logp = work / "doc.log"
        log = logp.read_text(encoding="utf-8", errors="replace") if logp.exists() else ""
        res = dict(secs=round(secs, 3), rc=rc, timed_out=timed_out, pdf=(work / "doc.pdf").exists())
        res.update(parse_stats(log))
        return res
    finally:
        shutil.rmtree(work, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sty", default=str(ROOT / "fastgeo.sty"))
    ap.add_argument("-k", default="")
    ap.add_argument("--reps", type=int, default=3)
    ap.add_argument("--slow-seconds", type=float, default=60.0, help="a scenario whose first run takes longer is not repeated")
    ap.add_argument("--timeout", type=int, default=900)
    ap.add_argument("--tag", default="baseline")
    args = ap.parse_args()
    sty = Path(args.sty).resolve()
    OUT.mkdir(parents=True, exist_ok=True)
    report = dict(tag=args.tag, date=dt.datetime.now().isoformat(timespec="seconds"), sty=str(sty),
                  sty_sha256=__import__("hashlib").sha256(sty.read_bytes()).hexdigest(), machine=machine_info(), scenarios={})
    for name, gen in SCENARIOS.items():
        if args.k and args.k not in name:
            continue
        tex = gen()
        load_before = cpu_load_percent()
        runs = [run_once(tex, sty, args.timeout)]
        first = runs[0]
        repeat = args.reps > 1 and first["secs"] <= args.slow_seconds and not first.get("capacity_exceeded")
        if repeat:
            runs += [run_once(tex, sty, args.timeout) for _ in range(args.reps - 1)]
        secs = [r["secs"] for r in runs]
        sc = dict(runs=len(runs), secs=secs, median_secs=round(statistics.median(secs), 3), min_secs=min(secs), max_secs=max(secs),
                  cpu_load_before_percent=load_before, repeated=repeat, last_run=runs[-1])
        report["scenarios"][name] = sc
        flag = "OVERFLOW " + sc["last_run"].get("capacity_exceeded", "") if sc["last_run"].get("capacity_exceeded") else ""
        print(f"{name:28s} runs={len(runs)} median={sc['median_secs']:8.2f}s  chars={sc['last_run'].get('string_chars', '-')}  "
              f"errs={sc['last_run'].get('tex_errors')} {flag}", flush=True)
    path = OUT / f"{args.tag}.json"
    path.write_text(json.dumps(report, indent=1, ensure_ascii=False), encoding="utf-8")
    print("wrote", path)


if __name__ == "__main__":
    main()
