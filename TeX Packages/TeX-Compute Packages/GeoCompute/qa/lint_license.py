r"""Licence lint: the package is dedicated to the public domain under CC0 1.0 (file LICENSE).

Checks

  1. LICENSE is the official CC0 1.0 Universal legal code, unchanged (its SHA-256 is the one of the text published by Creative Commons, taken from the copy
     that TeX Live distributes);
  2. every file of the package (fastgeo.sty, fastgeo-draw.sty, the parts src/fastgeo-core.code.tex, the sample style packages in examples/themes) carries the line
     `SPDX-License-Identifier: CC0-1.0` and the sentence that points to LICENSE;
  3. no text file of the project (.sty, .tex, .md, .lua, .py) names another licence or reserves rights (LPPL, GPL, MIT, Apache, BSD, "all rights reserved",
     "(c)"/"copyright" followed by a name) outside the notice itself and outside attic/, build/, evaluation/, qa/golden/ and the lint itself;
  4. build.lua ships LICENSE (`textfiles`), and README.md says CC0.

  python qa/lint_license.py [--self-test]       exit code 0 when everything holds
"""
from __future__ import annotations
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CC0_SHA256 = "a2010f343487d3f7618affe54f789f5487602331c0a8d03f49e9a7c547cf0499"          # of the copy in TeX Live (doc/latex/fixmetodonotes/LICENSE), LF line ends
MUST_CARRY = ["src/fastgeo.sty", "drivers/fastgeo-draw.sty", "src/fastgeo-core.code.tex"]
OTHER = re.compile(r"LPPL|latex\s+project\s+public|GNU\s+(?:Lesser\s+|Affero\s+)?General\s+Public|\bGPL\b|MIT\s+License|Apache\s+License|\bBSD\b|all\s+rights\s+reserved|"
                   r"copyright\s*(?:\(c\)|©)\s*\d|©\s*\d", re.I)
SKIP_DIRS = {"attic", "build", "evaluation", "golden", ".git", "bench"}
SKIP_FILES = {"LICENSE", "lint_license.py"}


def text_files():
    for p in sorted(ROOT.rglob("*")):
        if p.is_file() and p.suffix in {".sty", ".tex", ".md", ".lua", ".py"} and not (set(p.relative_to(ROOT).parts) & SKIP_DIRS) and p.name not in SKIP_FILES:
            yield p


def problems():
    out = []
    lic = ROOT / "LICENSE"
    if not lic.exists():
        out.append("LICENSE is missing")
    else:
        data = lic.read_bytes().replace(b"\r\n", b"\n")
        if hashlib.sha256(data).hexdigest() != CC0_SHA256:
            out.append("LICENSE is not the official CC0 1.0 Universal text (SHA-256 differs)")
        if b"CC0 1.0 Universal" not in data:
            out.append("LICENSE does not say CC0 1.0 Universal")
    carry = MUST_CARRY + [p.relative_to(ROOT).as_posix() for p in sorted((ROOT / "examples" / "themes").glob("*.sty"))]
    for rel in carry:
        p = ROOT / rel
        t = p.read_text(encoding="utf-8", errors="replace") if p.exists() else ""
        if "SPDX-License-Identifier: CC0-1.0" not in t or "See the file LICENSE" not in t:
            out.append(f"{rel}: no CC0 notice")
    for p in text_files():
        for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if OTHER.search(line):
                out.append(f"{p.relative_to(ROOT).as_posix()}:{n}: names another licence or reserves rights: {line.strip()[:90]}")
    build = (ROOT / "build.lua").read_text(encoding="utf-8")
    if not re.search(r'textfiles\s*=\s*\{[^}]*"LICENSE"', build):
        out.append('build.lua: "LICENSE" is not in textfiles (l3build ctan would not ship it)')
    if "CC0" not in (ROOT / "README.md").read_text(encoding="utf-8"):
        out.append("README.md does not mention CC0")
    return out


def self_test() -> int:
    ok = bool(OTHER.search("Released under the MIT License")) and bool(OTHER.search("All rights reserved.")) and bool(OTHER.search("Copyright (c) 2024 Someone")) \
        and not OTHER.search("To the extent possible under law, the author(s) have dedicated all copyright and related rights") \
        and not OTHER.search("SPDX-License-Identifier: CC0-1.0")
    print(f"self-test: the other-licence pattern: {'ok' if ok else 'FAIL'}")
    return 0 if ok else 1


def main() -> int:
    if sys.argv[1:] == ["--self-test"]:
        return self_test()
    pr = problems()
    for p in pr:
        print("FAIL", p)
    print(f"licence: {len(pr)} problem(s)")
    return 1 if pr else 0


if __name__ == "__main__":
    sys.exit(main())
