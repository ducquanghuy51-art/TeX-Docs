"""Backend API contract (plan PLAN-FRONTEND-01, phase 1.1).

Reads the table between the markers <!-- backend-api-table:begin/end --> of docs/api-conventions.md; for every row it builds the object with the
code of the second column and checks, on pdfLaTeX (or --engine), that every attribute of the third column can be read with \\GeoVal, is a finite
number, and that \\GeoIfDefined{T.attr} is true; and that \\GeoIfDefined{T} is true.   python qa/test_backend_api.py [--engine lualatex]
Exit code 0 when everything holds.
"""
from __future__ import annotations
import argparse
import math
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOC = ROOT / "design" / "design-002_2026-11-19_api-conventions.md"
PRELUDE = (r"\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}" "\n"
           r"\GeoPoint{id=A3,pos={0,0,0}}\GeoPoint{id=B3,pos={1,2,3}}\GeoPoint{id=C3,pos={4,0,1}}" "\n")


def read_table(text: str):
    a = text.index("<!-- backend-api-table:begin -->")
    b = text.index("<!-- backend-api-table:end -->")
    rows = []
    for line in text[a:b].splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 3 and cells[0] not in ("Kind",) and not set(cells[0]) <= {"-"}:
            kind, code, attrs = cells
            code = code.strip("`").replace("id=`T`", "id=T")
            rows.append((kind, code, [x.strip() for x in attrs.split(",") if x.strip()]))
    return rows


def object_name(n: int) -> str:
    return "T" + chr(65 + n)                  # TA, TB, ... letters only (no digits in names)


def build_document(rows) -> str:
    body = [r"\documentclass{article}", r"\usepackage{fastgeo}", r"\begin{document}", PRELUDE]
    for n, (kind, code, attrs) in enumerate(rows):
        name = object_name(n)
        body.append(code.replace("id=T", "id=" + name))
        body.append(r"\GeoIfDefined{%s}{\typeout{QA:%d:object=1}}{\typeout{QA:%d:object=0}}" % (name, n, n))
        for attr in attrs:
            body.append(r"\typeout{QA:%d:%s=\GeoVal{%s.%s}}" % (n, attr, name, attr))
            body.append(r"\GeoIfDefined{%s.%s}{\typeout{QA:%d:%s_def=1}}{\typeout{QA:%d:%s_def=0}}" % (name, attr, n, attr, n, attr))
    body.append(r"\end{document}")
    return "\n".join(body)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--engine", default="pdflatex")
    args = ap.parse_args()
    rows = read_table(DOC.read_text(encoding="utf-8"))
    if not rows:
        print("FAIL: no table found in", DOC)
        return 1
    with tempfile.TemporaryDirectory() as tmp:
        tex = Path(tmp) / "api.tex"
        tex.write_text(build_document(rows), encoding="utf-8")
        sep = ";" if sys.platform.startswith("win") else ":"
        env = dict(os.environ, TEXINPUTS=str(ROOT) + sep)
        proc = subprocess.run([args.engine, "-interaction=nonstopmode", "-halt-on-error", "-output-directory", tmp, str(tex)],
                              capture_output=True, text=True, env=env, cwd=tmp)
        log = proc.stdout
    values = dict(re.findall(r"^QA:(\d+:[A-Za-z0-9_]+)=(.*)$", log, re.M))
    bad = []
    if proc.returncode != 0:
        bad.append("the test document does not compile (%s)" % args.engine)
    checked = 0
    for n, (kind, code, attrs) in enumerate(rows):
        if values.get(f"{n}:object") != "1":
            bad.append(f"{kind}: \\GeoIfDefined{{T}} is not true")
        for attr in attrs:
            checked += 1
            raw = values.get(f"{n}:{attr}")
            try:
                ok = raw is not None and math.isfinite(float(raw))
            except ValueError:
                ok = False
            if not ok:
                bad.append(f"{kind}: attribute {attr} is not a finite number (got {raw!r})")
            if values.get(f"{n}:{attr}_def") != "1":
                bad.append(f"{kind}: \\GeoIfDefined{{T.{attr}}} is not true")
    for b in bad:
        print("FAIL:", b)
    print(f"backend API: {len(rows)} kinds, {checked} attributes checked on {args.engine}: {'FAIL (%d)' % len(bad) if bad else 'all stable'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
