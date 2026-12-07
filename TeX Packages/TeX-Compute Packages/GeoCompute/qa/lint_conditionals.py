#!/usr/bin/env python3
"""Static check for a classic expl3 mistake: a conditional used with one branch (…T or …F) but written with two
groups, e.g.  \\clist_if_empty:NT \\l_x_clist { A } { B }.  The second group is not a branch: TeX typesets / executes it
unconditionally, which silently breaks the logic (phase 4, task 4.3: `type=monge, through=` read no circle at all).

  python qa/lint_conditionals.py [file.sty]

A use is reported when a conditional whose name ends in `T` or `F` (not `TF`) is followed, after its arguments and its
one branch group, by another brace group on the same logical position.  Heuristic: it parses braces, ignores
comments, and only looks at functions whose signature has an `_if_` in the name.  Exit status 1 if anything is found.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# \xxx_if_yyy:SIGT  with SIG made of N n c V v e o x w p (letters) and ending in T or F but not TF
COND = re.compile(
    r"\\(?:(?:[a-z]+_)+if_[a-z_]+|(?:fp|int|dim|str)_compare|bool_if):([NncVveoxfFTwp]*)")


def strip_comments(text: str) -> str:
    out = []
    for line in text.split("\n"):
        i = 0
        res = []
        while i < len(line):
            ch = line[i]
            if ch == "\\" and i + 1 < len(line):
                res.append(line[i:i + 2])
                i += 2
                continue
            if ch == "%":
                break
            res.append(ch)
            i += 1
        out.append("".join(res))
    return "\n".join(out)


def skip_space(t: str, i: int) -> int:
    while i < len(t) and t[i] in " \t\r\n":
        i += 1
    return i


def read_group(t: str, i: int):
    """t[i] == '{'; returns index after the matching '}' or -1."""
    depth = 0
    n = len(t)
    while i < n:
        c = t[i]
        if c == "\\":
            i += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    return -1


def read_arg(t: str, i: int):
    """Read one macro argument starting at i (after spaces); returns the index after it."""
    i = skip_space(t, i)
    if i >= len(t):
        return -1
    if t[i] == "{":
        return read_group(t, i)
    if t[i] == "\\":
        m = re.match(r"\\(?:[A-Za-z_@:]+|.)", t[i:])
        return i + m.end()
    return i + 1


def scan(text: str):
    t = strip_comments(text)
    hits = []
    for m in COND.finditer(t):
        sig = m.group(1)
        if not sig or sig[-1] not in "TF" or sig.endswith("TF"):
            continue
        # arguments = every signature letter except the trailing T / F branch letters
        args = sig.rstrip("TF")
        if any(c in args for c in "wp"):
            continue
        if not args:
            continue
        i = m.end()
        ok = True
        for _ in args:
            i = read_arg(t, i)
            if i < 0:
                ok = False
                break
        if not ok:
            continue
        j = skip_space(t, i)
        if j >= len(t) or t[j] != "{":
            continue
        k = read_group(t, j)
        if k < 0:
            continue
        j2 = skip_space(t, k)
        if j2 < len(t) and t[j2] == "{":
            line = t.count("\n", 0, m.start()) + 1
            hits.append((line, m.group(0)))
    return hits


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "src" / "fastgeo.sty"
    hits = scan(path.read_text(encoding="utf-8", errors="replace"))
    for line, name in hits:
        print(f"{path.name}:{line}: {name} has a branch group followed by another group (one-branch conditional with two groups?)")
    print(f"{path.name}: {len(hits)} suspicious conditional(s)")
    sys.exit(1 if hits else 0)


if __name__ == "__main__":
    main()
