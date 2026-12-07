#!/usr/bin/env python3
"""Observed accuracy of fastgeo (phase 3, task 3.5): relative error of every numeric check against its reference.

  python qa/accuracy.py [-k substring] [--engine pdflatex]

For every case the case is compiled, every numeric check with a non-zero expected value gets the relative error
|got - expected| / |expected| (checks that expect 0 get the absolute error and are listed separately), and the
distribution per group is printed as Markdown.  Checks registered as known failures (xfail) and the statistical
checks of the random generators (keys containing 'rand') are left out.  This is a measurement of the test suite, not a guarantee: the
references come from qa/oracle.py (exact rational / 50-digit decimal arithmetic) or from closed forms.
"""
from __future__ import annotations

import argparse
import math
import statistics
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import qa  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-k", default="")
    ap.add_argument("--engine", default="pdflatex")
    ap.add_argument("--sty", default=str(qa.ROOT / "src" / "fastgeo.sty"))
    args = ap.parse_args()
    sty = Path(args.sty).resolve()
    per_group = defaultdict(list)   # group -> [(rel_err, case, key)]
    per_zero = defaultdict(list)    # group -> [(abs_err, case, key)]
    for case in qa.load_cases():
        if args.k and args.k not in case.name:
            continue
        if case.slow:
            continue
        work_res = qa.run_case_values(case, sty, args.engine)
        for ck in case.checks:
            if ck.key.startswith("@") or ck.exact or ck.exp == "nan" or ck.xfail or "rand" in ck.key:
                continue
            raw = work_res.get(ck.key)
            if raw is None:
                continue
            try:
                got = qa.to_float(raw)
            except ValueError:
                continue
            if math.isnan(got) or math.isinf(got):
                continue
            exp = float(ck.exp)
            err = abs(got - exp)
            if exp == 0.0:
                per_zero[case.group or case.name.split("/")[0]].append((err, case.name, ck.key))
            else:
                per_group[case.group or case.name.split("/")[0]].append((err / abs(exp), case.name, ck.key))
    print("| group | checks | median rel. error | 90th percentile | maximum | worst check |")
    print("|---|---:|---:|---:|---:|---|")
    for g, rows in sorted(per_group.items()):
        errs = sorted(r[0] for r in rows)
        p90 = errs[min(len(errs) - 1, int(0.9 * len(errs)))]
        worst = max(rows)
        print(f"| {g} | {len(rows)} | {statistics.median(errs):.1e} | {p90:.1e} | {errs[-1]:.1e} | {worst[1]}:{worst[2]} |")
    print()
    print("Checks whose reference is 0 (absolute error):")
    print()
    print("| group | checks | median abs. error | maximum | worst check |")
    print("|---|---:|---:|---:|---|")
    for g, rows in sorted(per_zero.items()):
        errs = sorted(r[0] for r in rows)
        worst = max(rows)
        print(f"| {g} | {len(rows)} | {statistics.median(errs):.1e} | {errs[-1]:.1e} | {worst[1]}:{worst[2]} |")


if __name__ == "__main__":
    main()
