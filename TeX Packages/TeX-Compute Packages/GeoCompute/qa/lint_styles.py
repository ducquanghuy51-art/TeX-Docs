"""Style lint (plan PLAN-FRONTEND-01, task 3.1): a TikZ style is defined in one place only.

The files src/*.code.tex and fastgeo-draw.sty are scanned for definitions written out as `name/.style = ...` (or `/.code`, `/.append style`);
a name that is defined twice is reported, because the second definition silently replaces the first (this is how `geo point` was defined in
two commands before phase 3).  Comment lines are ignored.  Styles whose names are built by a loop (the /geo/<theme>/<element> ones) are not
written out and are not seen; they are tested by qa/test_theme.py.

  python qa/lint_styles.py               exit code 0 when no style is defined twice
  python qa/lint_styles.py --self-test   checks the lint itself on a text with a double definition
"""
from __future__ import annotations
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEF = re.compile(r"([A-Za-z][A-Za-z0-9~ _/-]*?)\s*/\.(?:style|code|append~style|append style)\b")


def definitions(text: str, origin: str):
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        code = re.split(r"(?<!\\)%", line, maxsplit=1)[0]
        for m in DEF.finditer(code):
            out.append((m.group(1).strip().replace("~", " "), f"{origin}:{n}"))
    return out


def double(defs):
    where = defaultdict(list)
    for name, at in defs:
        where[name].append(at)
    return {k: v for k, v in where.items() if len(v) > 1}


def self_test() -> int:
    text = "\\tikzset{ geo~point/.style = {red}, geo~line/.style = {blue} }\n% geo~line/.style = {green}\n\\tikzset{ geo~point/.style = {black} }\n"
    d = double(definitions(text, "sample"))
    ok = list(d) == ["geo point"] and len(d["geo point"]) == 2
    print(f"self-test: {len(d)} double definition(s) found in the sample (expected 1: 'geo point', the commented one ignored): {'ok' if ok else 'FAIL'}")
    return 0 if ok else 1


def main() -> int:
    if sys.argv[1:] == ["--self-test"]:
        return self_test()
    files = sorted((ROOT / "src").glob("*.code.tex")) + [ROOT / "drivers" / "fastgeo-draw.sty"]
    defs = []
    for f in files:
        defs += definitions(f.read_text(encoding="utf-8", errors="replace"), f.relative_to(ROOT).as_posix())
    d = double(defs)
    for name, at in sorted(d.items()):
        print(f"style '{name}' is defined {len(at)} times: {', '.join(at)}")
    print(f"styles: {len(files)} file(s), {len(set(n for n, _ in defs))} style name(s), {len(d)} defined twice")
    return 1 if d else 0


if __name__ == "__main__":
    sys.exit(main())
