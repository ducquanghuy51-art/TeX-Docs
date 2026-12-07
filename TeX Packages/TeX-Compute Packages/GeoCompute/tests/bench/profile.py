#!/usr/bin/env python3
"""Profile of fastgeo (phase 5, task 5.1): what does one command create and cost?

  python bench/profile.py            # prints Markdown tables, writes nothing
  python bench/profile.py --out docs/perf-profile.md

An instrumented COPY of fastgeo.sty (the repository file is never touched) counts, per command:
  objects registered, fp registers read/written (fp_set calls), NEW fp variables (= new control-sequence names in the
  string pool), NEW property lists, property writes, deferred Layer-2 builders, and calls of the save_* functions.
Pool characters, hash entries and time come from the TeX log / wall clock of compilations of 0, 1, 10, 40 identical-shape
documents (differences give the cost per object).  Times of single runs are noisy (see bench/compare.py); the counts
and pool characters are exact.
"""
from __future__ import annotations

import argparse
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

COUNTERS = ["reg_calls", "reg_new", "fp_set_calls", "fp_new", "prop_new", "prop_put", "cache_defer",
            "save_point", "save_line", "save_circle", "save_other"]


def instrument(src: str) -> str:
    def after_open(name_re: str, counter: str, text: str) -> str:
        pat = re.compile(r"(\\cs_new_protected:Npn " + name_re + r"[^\n]*\n  \{\n)")
        new, n = pat.subn(lambda m: m.group(1) + f"    \\int_gincr:N \\g_prof_{counter}_int\n", text, count=1)
        assert n == 1, (name_re, n)
        return new

    text = src
    for c in COUNTERS:
        text = text.replace("\\cs_new_protected:Npn \\__fastgeo_register_obj:n",
                            "\\int_new:N \\g_prof_%s_int\n\\cs_new_protected:Npn \\__fastgeo_register_obj:n" % c, 1) if c == COUNTERS[0] else text
    decl = "".join("\\int_new:N \\g_prof_%s_int\n" % c for c in COUNTERS)
    text = src.replace("\\cs_new_protected:Npn \\__fastgeo_register_obj:n", decl + "\\cs_new_protected:Npn \\__fastgeo_register_obj:n", 1)
    text = after_open(r"\\__fastgeo_register_obj:n #1", "reg_calls", text)
    text = text.replace("        \\cs_gset_eq:cN { g__fastgeo_seen_ #1 _tl } \\c_empty_tl\n",
                        "        \\int_gincr:N \\g_prof_reg_new_int\n        \\cs_gset_eq:cN { g__fastgeo_seen_ #1 _tl } \\c_empty_tl\n", 1)
    text = after_open(r"\\__fastgeo_fp_set:nnn #1 #2 #3", "fp_set_calls", text)
    text = text.replace("      { \\fp_new:c { g_fastgeo_obj_ #1 _ #2 _fp } }",
                        "      { \\int_gincr:N \\g_prof_fp_new_int \\fp_new:c { g_fastgeo_obj_ #1 _ #2 _fp } }", 1)
    text = text.replace("      { \\fp_new:c { g_fastgeo_obj_ \\__fastgeo_sanitize_id:n {#1} _ #2 _fp } }",
                        "      { \\int_gincr:N \\g_prof_fp_new_int \\fp_new:c { g_fastgeo_obj_ \\__fastgeo_sanitize_id:n {#1} _ #2 _fp } }", 1)
    text = text.replace("      { \\prop_new:c { g_fastgeo_str_ #1 _prop } }",
                        "      { \\int_gincr:N \\g_prof_prop_new_int \\prop_new:c { g_fastgeo_str_ #1 _prop } }", 1)
    text = after_open(r"\\__fastgeo_prop_put:nnn #1 #2 #3", "prop_put", text)
    text = after_open(r"\\__fastgeo_cache_defer:nnN #1 #2 #3", "cache_defer", text)
    for fn, c in [(r"\\__fastgeo_save_point:nnnnn", "save_point"), (r"\\__fastgeo_save_line_twod:nnnnnn", "save_line"),
                  (r"\\__fastgeo_save_line_threed:nnnnnnn", "save_line"), (r"\\__fastgeo_save_hypersphere:nnnnnn", "save_circle")]:
        text = after_open(fn + r"[^\n]*", c, text)
    text = text.replace("\\ProvidesExplPackage", "\\ProvidesExplPackage", 1)
    return text


REPORT = r"""
\AtEndDocument{\typeout{PROF: %s}}
""" % " ".join("%s=\\the\\g_prof_%s_int" % (c, c) for c in COUNTERS)


def run_tex(sty: Path, body: str, workdir: Path, tag: str, instrumented: bool) -> dict:
    d = Path(tempfile.mkdtemp(prefix="fgprof_", dir=workdir))
    shutil.copy(sty, d / "fastgeo.sty")
    pre = "\\documentclass{article}\n\\usepackage{fastgeo}\n"
    if instrumented:
        pre += "\\ExplSyntaxOn\n\\AtEndDocument{"
        for c in COUNTERS:
            pre += f"\\typeout{{PROF:{c}=\\int_use:N\\g_prof_{c}_int}}"
        pre += "}\n\\ExplSyntaxOff\n"
    (d / "t.tex").write_text(pre + "\\begin{document}\n" + body + "\n\\end{document}\n", encoding="utf-8")
    t0 = time.perf_counter()
    subprocess.run(["pdflatex", "-interaction=batchmode", "t.tex"], cwd=d, capture_output=True, timeout=900)
    secs = time.perf_counter() - t0
    log = (d / "t.log").read_text(encoding="utf-8", errors="replace")
    out = {"secs": secs}
    for k, v in re.findall(r"^PROF:(\w+)=(\d+)", log, re.M):
        out[k] = int(v)
    for key, pat in [("strings", r"(\d+) strings out of"), ("chars", r"(\d+) string characters out of"),
                     ("hash", r"(\d+) multiletter control sequences out of"), ("words", r"(\d+) words of memory out of")]:
        mm = re.search(pat, log)
        out[key] = int(mm.group(1)) if mm else -1
    out["errors"] = len(re.findall(r"^!", log, re.M))
    return out


SCENARIOS = {
    "empty": lambda n: "x",
    "point": lambda n: "\n".join(f"\\GeoPoint{{id=p{i},pos={{{i},{i % 7}}}}}" for i in range(1, n + 1)),
    "circle": lambda n: "\\GeoPoint{id=o,pos={0,0}}\n" + "\n".join(f"\\GeoCircle{{id=k{i},center=o,r={i}}}" for i in range(1, n + 1)),
    "line": lambda n: "\\GeoPoint{id=o,pos={0,0}}\\GeoPoint{id=q,pos={1,2}}\n" + "\n".join(f"\\GeoLine{{id=l{i},through={{o,q}}}}" for i in range(1, n + 1)),
    "triangle": lambda n: "\n".join(
        f"\\GeoPoint{{id=A{i},pos={{0,0}}}}\\GeoPoint{{id=B{i},pos={{{4 + i % 3},0}}}}\\GeoPoint{{id=C{i},pos={{1,{3 + i % 2}}}}}"
        f"\\GeoTriangle{{id=T{i},points={{A{i},B{i},C{i}}}}}" for i in range(1, n + 1)),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sty", default=str(ROOT / "fastgeo.sty"))
    ap.add_argument("--out", default="")
    ap.add_argument("--n", type=int, default=10)
    args = ap.parse_args()
    sty = Path(args.sty).resolve()
    work = Path(tempfile.mkdtemp(prefix="fgprof_root_"))
    inst = work / "fastgeo_prof.sty"
    inst.write_text(instrument(sty.read_text(encoding="utf-8")), encoding="utf-8", newline="\n")
    lines = []
    lines.append("| scenario (N objects) | objects registered per command | fp_set calls | NEW fp names | NEW prop names | prop writes | deferred builders | save_point / line / circle |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---|")
    base = run_tex(inst, SCENARIOS["empty"](0), work, "empty", True)
    results = {}
    for name in ("point", "circle", "line", "triangle"):
        r = run_tex(inst, SCENARIOS[name](args.n), work, name, True)
        results[name] = r
        n = args.n
        def per(k):
            return (r.get(k, 0) - base.get(k, 0)) / n
        lines.append(f"| {name} (N={n}) | {per('reg_new'):.1f} | {per('fp_set_calls'):.1f} | {per('fp_new'):.1f} | {per('prop_new'):.1f} | "
                     f"{per('prop_put'):.1f} | {per('cache_defer'):.1f} | {per('save_point'):.1f} / {per('save_line'):.1f} / {per('save_circle'):.1f} |")
    print("\n".join(lines))
    print()
    # pool characters and time with the original file (no counters)
    print("| scenario | N | seconds | string characters | strings | hash entries | words of memory | per object: chars | per object: seconds |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    b = run_tex(sty, SCENARIOS["empty"](0), work, "empty0", False)
    rows = []
    for name in ("point", "circle", "line", "triangle"):
        for n in (args.n, 4 * args.n):
            secs = []
            for _ in range(3):
                r = run_tex(sty, SCENARIOS[name](n), work, name, False)
                secs.append(r["secs"])
            bs = [run_tex(sty, SCENARIOS["empty"](0), work, "e", False)["secs"] for _ in range(1)]
            rows.append((name, n, statistics.median(secs), r, statistics.median(bs)))
            print(f"| {name} | {n} | {statistics.median(secs):.2f} | {r['chars']:,} | {r['strings']:,} | {r['hash']:,} | {r['words']:,} | "
                  f"{(r['chars'] - b['chars']) / n:,.0f} | {(statistics.median(secs) - b['secs']) / n:.3f} |", flush=True)
    shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    main()
