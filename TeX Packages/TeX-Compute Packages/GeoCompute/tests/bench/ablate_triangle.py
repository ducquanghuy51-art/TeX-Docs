#!/usr/bin/env python3
"""Cost breakdown of \\GeoTriangle by ablation (phase 5, task 5.1).

The package copy is cut at successive section markers (everything after the marker, up to the end of the command, is
wrapped in \\use_none:n {...}).  Compile time, string-pool characters, objects and fp variables created are measured
for N triangles with distinct ids; the differences between consecutive cuts are the cost of the section.

  python bench/ablate_triangle.py [--n 12] [--pairs 3]

Only the copy is modified.  The cut points are comment lines of fastgeo.sty; if a marker disappears the script stops.
"""
from __future__ import annotations

import argparse
import re
import statistics
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location("fgprofile", HERE / "profile.py")
P = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(P)

ROOT = HERE.parent

# (label, marker comment that STARTS the section to be cut away)
CUTS = [
    ("core (sides, area, R, r, centres O/H, scalar metrics)", "    % POINTS (internal copy <id>_<name> always built; public copy if requested)"),
    ("+ vertices and nine classical centres, feet, touch points", "    % Advanced Triangle Centers: Fermat, Feuerbach, Brocard, Soddy, Apollo"),
    ("+ advanced centres (Fermat, Feuerbach, Brocard, Soddy ...)", "    % LINES"),
    ("+ lines", "    % CIRCLES (2D triangles only)"),
    ("+ circles", "    % Standard Triangle Derived Points & Excenters / Extouch / Brocard"),
    ("+ excenters, extouch, Brocard ... (everything: the full command)", None),
]


def cut_copy(src: str, marker: str | None) -> str:
    if marker is None:
        return src
    n = src.index("\\NewDocumentCommand \\GeoTriangle { m }")
    i = src.index(marker, n)
    # start of the comment block: the preceding rule line "    % ----" if present
    j = src.rfind("\n", 0, i) + 1
    prev = src.rfind("\n", 0, j - 1) + 1
    if src[prev:j].strip().startswith("% ------"):
        j = prev
    # end: the "\__fastgeo_ctx_pop:" that closes \GeoTriangle
    end = src.index("    \\__fastgeo_ctx_pop:\n  }", i)
    return src[:j] + "    \\use_none:n {\n" + src[j:end] + "    }\n" + src[end:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=12)
    ap.add_argument("--pairs", type=int, default=3)
    args = ap.parse_args()
    src = (ROOT / "fastgeo.sty").read_text(encoding="utf-8")
    work = Path(tempfile.mkdtemp(prefix="fgabl_"))
    body = P.SCENARIOS["triangle"](args.n)
    zero = P.SCENARIOS["empty"](0)
    base = [P.run_tex(ROOT / "fastgeo.sty", zero, work, "b", False) for _ in range(3)]
    base_t = statistics.median(b["secs"] for b in base)
    base_chars = base[0]["chars"]
    print(f"N = {args.n} triangles; empty document {base_t:.2f} s, {base_chars:,} pool characters\n")
    print("| section kept (cumulative) | seconds per triangle | pool characters per triangle | step: seconds | step: pool characters |")
    print("|---|---:|---:|---:|---:|")
    prev_t = prev_c = 0.0
    for label, marker in CUTS:
        sty = work / "cut.sty"
        sty.write_text(cut_copy(src, marker), encoding="utf-8", newline="\n")
        ts, last = [], None
        for _ in range(args.pairs):
            last = P.run_tex(sty, body, work, "c", False)
            ts.append(last["secs"])
        if last["errors"]:
            print(f"| {label} | (compile errors: {last['errors']}) | | | |")
            continue
        t = (statistics.median(ts) - base_t) / args.n
        c = (last["chars"] - base_chars) / args.n
        print(f"| {label} | {t:.3f} | {c:,.0f} | {t - prev_t:+.3f} | {c - prev_c:+,.0f} |", flush=True)
        prev_t, prev_c = t, c


if __name__ == "__main__":
    main()
