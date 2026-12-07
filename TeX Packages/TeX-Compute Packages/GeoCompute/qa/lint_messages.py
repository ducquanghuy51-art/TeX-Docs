#!/usr/bin/env python3
"""Static check: every message name used by fastgeo.sty must be declared with \\msg_new (phase 1, task 1.3).

A message that is used but never declared does not give a warning: it gives the hard LaTeX error
"Unknown message '<name>' for module 'fastgeo'" (DG-03 #35).  Run

    python qa/lint_messages.py [path/to/fastgeo.sty]

Exit code 0: consistent; 1: at least one undeclared (or declared-but-unused) message name is reported.
Declared-but-unused names are reported as notes only (they do not change the exit code).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BS = chr(92)


def scan(text: str):
    declared = set(re.findall(re.escape(BS) + r"msg_new:nnn\s*\{\s*fastgeo\s*\}\s*\{\s*([A-Za-z0-9_-]+)\s*\}", text))
    used_issue = set(re.findall(re.escape(BS) + r"__fastgeo_issue:nnn\s*\{\s*([A-Za-z0-9_-]+)\s*\}", text))
    # direct uses: \msg_warning:nn.. { fastgeo } { name }   (also error/info/expandable variants)
    used_direct = set(re.findall(re.escape(BS) + r"msg_[a-z_]+:nn[a-z]*\s*\{\s*fastgeo\s*\}\s*\{\s*([A-Za-z0-9_-]+)\s*\}", text))
    # names passed through a macro argument (#1) cannot be resolved statically: ignore them
    used_direct = {u for u in used_direct if not u.startswith("#")}
    return declared, used_issue | used_direct


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "src" / "fastgeo.sty"
    declared, used = scan(path.read_text(encoding="utf-8", errors="replace"))
    undeclared = sorted(used - declared)
    unused = sorted(declared - used)
    print(f"{path.name}: {len(declared)} declared message(s), {len(used)} used name(s)")
    for u in undeclared:
        print(f"ERROR: message '{u}' is used but never declared with \\msg_new -> 'Unknown message' at run time")
    for u in unused:
        print(f"note: message '{u}' is declared but not used")
    sys.exit(1 if undeclared else 0)


if __name__ == "__main__":
    main()
