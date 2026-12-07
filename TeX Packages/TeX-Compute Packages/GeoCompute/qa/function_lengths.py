#!/usr/bin/env python3
"""Length of every function definition of the package (phase 6, tasks 6.4 and 6.5).

  python qa/function_lengths.py [--limit 150] [--top 30] [files ...]

A definition starts at a line beginning with \\cs_new[_protected]:Npn, \\NewDocumentCommand, \\NewExpandableDocumentCommand,
\\NewDocumentEnvironment or \\prg_new...:Npnn and ends at the line before the next definition (comments and blank lines
between two definitions are counted with the first one: the figure is an upper bound of a few lines).
Without file arguments the sources of the package (src/*.code.tex, else fastgeo.sty) are read.
Exit status 1 when a function is longer than --limit and --strict is given.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEF = re.compile(
    r"^\\(?:cs_new(?:_protected)?:Npn|NewDocumentCommand|NewExpandableDocumentCommand|NewDocumentEnvironment"
    r"|prg_new\w*:Npnn)\s*(\S+)")


def sources(args):
    if args:
        return [Path(a) for a in args]
    parts = sorted((ROOT / "src").glob("fastgeo-*.code.tex"))
    return parts or [ROOT / "src" / "fastgeo.sty"]


def lengths(files):
    out = []
    for f in files:
        lines = f.read_text(encoding="utf-8").split("\n")
        starts = [(i, DEF.match(l).group(1)) for i, l in enumerate(lines) if DEF.match(l)]
        for k, (i, name) in enumerate(starts):
            j = starts[k + 1][0] if k + 1 < len(starts) else len(lines)
            # do not count trailing comment / blank lines that introduce the next definition
            while j - 1 > i and (not lines[j - 1].strip() or lines[j - 1].lstrip().startswith("%")):
                j -= 1
            out.append((j - i, f.name, i + 1, name))
    return sorted(out, reverse=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="*")
    ap.add_argument("--limit", type=int, default=150)
    ap.add_argument("--top", type=int, default=25)
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()
    res = lengths(sources(a.files))
    over = [r for r in res if r[0] > a.limit]
    print(f"{len(res)} definitions; longer than {a.limit} lines: {len(over)}; longer than 300: {sum(r[0] > 300 for r in res)}")
    for n, f, ln, name in res[: a.top]:
        print(f"{n:6d}  {f}:{ln}  {name}")
    if a.strict and over:
        sys.exit(1)


if __name__ == "__main__":
    main()
