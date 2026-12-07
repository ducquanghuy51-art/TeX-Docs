r"""The two style packages of examples/themes (plan PLAN-FRONTEND-01, phase 5, tasks 3.4, 5.1-5.3 and the print-safe test d07).

Each case is a small document; the PDF is turned into SVG (pdftocairo) and the colours of the drawn paths and glyphs are read back.

  1. exam is print safe: every colour of the page made with theme `exam` has r = g = b;
  2. book is not: the same figure with theme `book` has at least one coloured path (so test 1 can fail);
  3. the template, the book and the exam package load in any order, and the page of a figure does not depend on the order;
  4. name collision (task 3.4): a second definition of the theme `book` is exactly one warning and the first one stays (the figure keeps the book colours);
     two packages with different names give no warning;
  5. the three style packages use only the public API (qa/lint_frontend.py).

  python qa/test_theme_packages.py [--engine xelatex]       exit code 0 when everything holds
"""
from __future__ import annotations
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THEMES = ROOT / "examples" / "themes"

FIGURE = r"""
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoLine{id=L,through={A,C}}\GeoCircle{id=K,center=A,radius=2}\GeoArc{id=Ar,center=A,radius=3,start-angle=10,end-angle=80}
\newcommand\Figure{%
  \GeoDrawPolygon{A,B,C}\GeoDrawSegment[extend=0.5]{B,C}\GeoDrawStraight[length=2]{L}\GeoDrawCircle{K}\GeoDrawArc{Ar}\GeoDrawPoint{A,B,C}\GeoDrawLabel{A,B,C}
  \GeoMarkRightAngle{B,A,C}\GeoMarkEqualSegments{A,B,A,C}\GeoMarkAngle{B,C,A}}
"""


def build(engine: str, packages: list[str], body: str, tmp: Path):
    for f in THEMES.glob("*.sty"):
        shutil.copy(f, tmp / f.name)
    shutil.copy(ROOT / "fastgeo-draw.sty", tmp / "fastgeo-draw.sty")
    text = "\n".join([r"\documentclass{article}"] + [r"\usepackage{%s}" % p for p in packages] + [r"\pagestyle{empty}", r"\begin{document}", r"\mbox{}", FIGURE, body, r"\end{document}"])
    (tmp / "t.tex").write_text(text, encoding="utf-8")
    sep = ";" if sys.platform.startswith("win") else ":"
    env = dict(os.environ, TEXINPUTS=str(ROOT) + sep)
    log = subprocess.run([engine, "-interaction=nonstopmode", "-output-directory", str(tmp), str(tmp / "t.tex")],
                         capture_output=True, text=True, env=env, cwd=tmp).stdout
    errors = sum(1 for l in log.splitlines() if l.startswith("!"))
    warnings = len(re.findall(r"Package fastgeo(?:-draw)? Warning", log))
    svg = ""
    if (tmp / "t.pdf").exists():
        subprocess.run(["pdftocairo", "-svg", str(tmp / "t.pdf"), str(tmp / "t.svg")], capture_output=True, cwd=tmp)
        if (tmp / "t.svg").exists():
            svg = (tmp / "t.svg").read_text(encoding="utf-8", errors="replace")
    for f in list(tmp.glob("t.*")):
        if f.suffix != ".tex":
            f.unlink()
    return errors, warnings, svg


def colours(svg: str):
    return re.findall(r"rgb\(([\d.]+)%,\s*([\d.]+)%,\s*([\d.]+)%\)", svg)


def coloured(svg: str):
    return sorted({c for c in colours(svg) if not (abs(float(c[0]) - float(c[1])) < 0.01 and abs(float(c[1]) - float(c[2])) < 0.01)})


def drawing(svg: str) -> str:
    return "\n".join(re.findall(r"<(?:path|use|rect|g)[^>]*>", svg))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--engine", default="pdflatex")
    args = ap.parse_args()
    bad = 0

    def check(ok: bool, what: str):
        nonlocal bad
        if not ok:
            bad += 1
            print("FAIL", what)

    pk = ["fastgeo-theme-book", "fastgeo-theme-exam", "TEMPLATE-theme"]
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        figs = {n: r"\begin{%sfigure}\Figure\end{%sfigure}" % (n, n) for n in ("book", "exam", "template")}
        pages = {}
        for n, body in figs.items():
            e, w, svg = build(args.engine, pk, body, tmp)
            pages[n] = svg
            check(e == 0 and w == 0, f"{n}: errors={e} warnings={w}")
            check(len(re.findall(r"<path", svg)) > 10, f"{n}: the figure has too few paths")
        # 1, 2
        bad_colours = coloured(pages["exam"])
        check(not bad_colours, f"1: the exam figure has coloured paths or glyphs: {bad_colours[:3]}")
        check(len(colours(pages["exam"])) > 5, "1: no colours were read from the exam page (the test cannot fail)")
        check(len(coloured(pages["book"])) >= 2, "2: the book figure has no colour: test 1 would pass for any page")
        check(pages["book"] != pages["exam"] != pages["template"] and pages["book"] != pages["template"], "the three themes give the same page")
        # 3: the order of loading
        for order in ([pk[1], pk[0], pk[2]], [pk[2], pk[1], pk[0]]):
            for n, body in figs.items():
                e, w, svg = build(args.engine, order, body, tmp)
                check(e == 0 and w == 0 and drawing(svg) == drawing(pages[n]), f"3: order {order}: the {n} figure differs or gives errors/warnings")
        # 4: a second definition of `book`
        redefine = r"\GeoDefineTheme{book}{segment={red}, circle={red}, polygon={red}}" + figs["book"]
        e, w, svg = build(args.engine, pk, redefine, tmp)
        check(e == 0 and w == 1, f"4: a second definition of theme book: errors={e} warnings={w}, expected 0 and 1")
        check(drawing(svg) == drawing(pages["book"]), "4: the second definition of theme book replaced the first")
        e, w, svg = build(args.engine, pk, r"\GeoDefineTheme{other}{segment={red}}\GeoTheme{other}\begin{geofigure}\Figure\end{geofigure}", tmp)
        check(e == 0 and w == 0, f"4: a theme with another name: errors={e} warnings={w}")
        # 5
        lint = subprocess.run([sys.executable, str(ROOT / "qa" / "lint_frontend.py"), str(THEMES)], capture_output=True, text=True)
        check(lint.returncode == 0 and "3 file(s)" in lint.stdout, f"5: lint_frontend: {lint.stdout.strip()}")
        print(f"theme packages: {'ok' if not bad else str(bad) + ' failure(s)'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
