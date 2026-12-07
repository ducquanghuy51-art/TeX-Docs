#!/usr/bin/env python3
"""A/B benchmark with INTERLEAVED runs (phase 2 tool).

Absolute compile times on this machine vary by a factor 2-3 between sessions and by tens of percent within a
session (other processes, CPU scheduling).  Comparing "all runs of A" with "all runs of B" therefore says little.
This tool alternates A and B (A, B, A, B, ...) so that both see the same conditions, and reports for every scenario
the median of each side, the ratio B/A of the medians, and the spread of the per-pair ratios.

  python bench/compare.py --a path/to/old.sty --b fastgeo.sty -k B5 --pairs 5
"""
from __future__ import annotations

import argparse
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bench  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--a", required=True, help="reference package file (e.g. the previous release)")
    ap.add_argument("--b", default=str(bench.ROOT / "fastgeo.sty"), help="package file under test")
    ap.add_argument("-k", default="", help="substring selecting scenarios")
    ap.add_argument("--pairs", type=int, default=5)
    ap.add_argument("--timeout", type=int, default=900)
    args = ap.parse_args()
    a, b = Path(args.a).resolve(), Path(args.b).resolve()
    print(f"A = {a}\nB = {b}\n")
    print(f"{'scenario':28s} {'A med s':>9s} {'B med s':>9s} {'B/A':>7s}   per-pair B/A (min .. max)   string chars A -> B")
    for name, gen in bench.SCENARIOS.items():
        if args.k and args.k not in name:
            continue
        tex = gen()
        ta, tb, ratios = [], [], []
        ra = rb = None
        for _ in range(args.pairs):
            ra = bench.run_once(tex, a, args.timeout)
            rb = bench.run_once(tex, b, args.timeout)
            ta.append(ra["secs"])
            tb.append(rb["secs"])
            ratios.append(rb["secs"] / ra["secs"])
        ma, mb = statistics.median(ta), statistics.median(tb)
        print(f"{name:28s} {ma:9.2f} {mb:9.2f} {mb / ma:7.3f}   {min(ratios):.3f} .. {max(ratios):.3f}"
              f"   {ra.get('string_chars', '-'):,} -> {rb.get('string_chars', '-'):,}", flush=True)


if __name__ == "__main__":
    main()
