r"""The drawing commands of fastgeo.sty read the theme of fastgeo-draw.sty (plan PLAN-FRONTEND-01, phase 4).

The page of tests/draw/d05_legacy_defaults.tex (every drawing command, default style, no theme) was made into SVG before phase 4:
tests/draw/d05_legacy_defaults.svg (pdflatex).  This test checks, on the SVG of the page:

  A. unchanged: the page now, without fastgeo-draw, is the recorded one; with fastgeo-draw loaded (theme `default`) it is the same;
  B. one element, one change: a theme that sets only element E changes the page, and the page of E's theme differs from the other elements' pages
     (the elements do not stand in for each other);
  C. compat: `\GeoSetup{themes=false}` and `compat=2.2` give the recorded page again, whatever the theme;
  D. the call wins: when every call gives its own style, no theme changes the page;
  E. the document theme is changed, then restored with \GeoTheme{default};
  F. \GeoSetupPush / \GeoSetupPop save and restore `themes`.

  python qa/test_legacy_defaults.py [--engine xelatex]       exit code 0 when everything holds
"""
from __future__ import annotations
import argparse
import hashlib
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "tests" / "draw" / "d05_legacy_defaults.tex"
BASE_SVG = ROOT / "tests" / "draw" / "d05_legacy_defaults.svg"

# element -> options that make it visible; fill is a colour
ELEMENTS = {
    "line": "red", "right angle mark": "red", "fill": "yellow", "angle mark": "red", "equal tick": "red", "leader": "red", "point label": "red",
    "primary": "red", "secondary": "red", "auxiliary": "red", "locus": "red", "point": "fill=red", "aux point": "fill=red", "locus point": "fill=red",
    "locus plot": "red",
}
# the page of the second document: every call gives its own style
EXPLICIT = r"""
\begin{tikzpicture}
  \GeoDrawLine[style=blue]{A,B}
  \GeoMarkRightAngle[style=blue, fill=green]{A,D,C}
  \GeoMarkAngle[style=blue]{B,A,C}
  \GeoMarkEqualSegments[style=blue]{A,D,B,C}
  \GeoAutoLabel[leader=true, style=blue, leader-style=blue]{A,B,C,D}
  \GeoLocusPlot[blue, thick]{var=u,from=0,to=6.2831853,steps=20,point=P,cycle=true,path-out=ell}{\GeoPoint{id=P,pos={8+cos(\u),sin(\u)}}}
\end{tikzpicture}
"""


def theme_def(name: str, elements: dict) -> str:
    return r"\GeoDefineTheme{%s}{%s}" % (name, ", ".join("%s={%s}" % (k, v) for k, v in elements.items()))


def make_doc(draw: bool, theme_elements: dict | None, setup: str = "", body_replace: str | None = None) -> str:
    text = SRC.read_text(encoding="utf-8")
    if draw:
        text = text.replace(r"\usepackage{fastgeo}", "\\usepackage{fastgeo}\n\\usepackage{fastgeo-draw}")
    extra = ""
    if theme_elements:
        extra += theme_def("T", theme_elements) + "\\GeoTheme{T}\n"
    extra += setup
    text = text.replace(r"\GeoActivatePrintStyles", extra + r"\GeoActivatePrintStyles", 1)
    if body_replace is not None:
        a = text.index(r"\begin{tikzpicture}")
        b = text.index(r"\end{document}")
        text = text[:a] + body_replace + text[b:]
    return text


def svg_of(engine: str, text: str, tmp: Path):
    tex = tmp / "t.tex"
    tex.write_text(text, encoding="utf-8")
    sep = ";" if sys.platform.startswith("win") else ":"
    env = dict(os.environ, TEXINPUTS=str(ROOT) + sep)
    log = subprocess.run([engine, "-interaction=nonstopmode", "-output-directory", str(tmp), str(tex)],
                         capture_output=True, text=True, env=env, cwd=tmp).stdout
    errors = sum(1 for l in log.splitlines() if l.startswith("!"))
    warnings = len(re.findall(r"Package fastgeo(?:-draw)? Warning", log))
    svg = ""
    if (tmp / "t.pdf").exists():
        subprocess.run(["pdftocairo", "-svg", str(tmp / "t.pdf"), str(tmp / "t.svg")], capture_output=True, cwd=tmp)
        if (tmp / "t.svg").exists():
            svg = (tmp / "t.svg").read_text(encoding="utf-8", errors="replace")
    for f in tmp.glob("t.*"):
        if f.suffix != ".tex":
            f.unlink()
    # glyph ids in the SVG depend on the run only through their order: compare the drawing instructions
    return errors, warnings, normalise(svg)


def normalise(svg: str) -> str:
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

    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        base_engine = svg_of("pdflatex", SRC.read_text(encoding="utf-8"), tmp)
        recorded = normalise(BASE_SVG.read_text(encoding="utf-8"))
        # A
        e, w, now = svg_of(args.engine, make_doc(False, None), tmp)
        if args.engine == "pdflatex":
            check(now == recorded, "A: the page without fastgeo-draw is not the recorded one")
        check(e == 0 and w == 0, f"A: errors={e} warnings={w} (without fastgeo-draw)")
        e, w, with_draw = svg_of(args.engine, make_doc(True, None), tmp)
        check(with_draw == now, "A: loading fastgeo-draw (theme default) changes the page")
        check(e == 0 and w == 0, f"A: errors={e} warnings={w} (with fastgeo-draw)")
        # B
        pages = {}
        for el, val in ELEMENTS.items():
            e, w, pg = svg_of(args.engine, make_doc(True, {el: val}), tmp)
            pages[el] = pg
            check(e == 0 and w == 0, f"B {el}: errors={e} warnings={w}")
            check(pg != now, f"B: setting only '{el}' does not change the page (the command does not read it)")
        # elements that share the command or that must not stand in for each other
        names = list(pages)
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                check(pages[a] != pages[b], f"B: the pages of '{a}' and '{b}' are the same")
        # C
        for setup in (r"\GeoSetup{themes=false}", r"\GeoSetup{compat=2.2}", r"\GeoSetup{compat=2.1}"):
            allel = dict(ELEMENTS)
            e, w, pg = svg_of(args.engine, make_doc(True, allel, setup), tmp)
            check(pg == now and e == 0, f"C: {setup} does not give the recorded page (errors={e})")
        e, w, pg = svg_of(args.engine, make_doc(True, dict(ELEMENTS), r"\GeoSetup{themes=false}\GeoSetup{themes=true}"), tmp)
        check(pg != now, "C: themes=true after themes=false does not bring the theme back")
        e, w, pg = svg_of(args.engine, make_doc(True, dict(ELEMENTS), r"\GeoSetup{compat=2.2}\GeoSetup{compat=2.3}"), tmp)
        check(pg != now, "C: compat=2.3 after compat=2.2 does not bring the theme back")
        # D
        e, w, plain = svg_of(args.engine, make_doc(False, None, body_replace=EXPLICIT), tmp)
        e2, w2, themed = svg_of(args.engine, make_doc(True, {k: v for k, v in ELEMENTS.items() if k not in ("fill",)}, body_replace=EXPLICIT), tmp)
        check(plain == themed and e == 0 and e2 == 0, f"D: a theme changes a page where every call gives its own style (errors {e},{e2})")
        # E
        e, w, pg = svg_of(args.engine, make_doc(True, {"line": "red"}, r"\GeoTheme{default}"), tmp)
        check(pg == now, "E: \\GeoTheme{default} after a theme does not give the default page")
        # F
        e, w, pg = svg_of(args.engine, make_doc(True, dict(ELEMENTS), r"\GeoSetupPush\GeoSetup{themes=false}\GeoSetupPop"), tmp)
        check(pg != now and e == 0, "F: GeoSetupPop does not restore themes=true")
        print(f"{len(ELEMENTS)} elements; A-F: {'ok' if not bad else str(bad) + ' failure(s)'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
