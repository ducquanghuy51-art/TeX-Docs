"""Themes of fastgeo-draw.sty (plan PLAN-FRONTEND-01, phase 3).

Each case is a small document; the PDF is turned into SVG (pdftocairo) and the colour and width of the drawn paths are read back, in order.
The expectations are reasoned from the definition of each theme (never read from the output).  Also checked:

  * warnings (a theme that exists, an unknown theme, an unknown element): exactly one each, never an error;
  * the default theme against the values that fastgeo.sty writes in its own code (read from src/*.code.tex with a regular expression).

  python qa/test_theme.py [--engine xelatex]       exit code 0 when every case holds
"""
from __future__ import annotations
import argparse
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

RED, BLUE, BLACK, GREEN = "rgb(100%,0%,0%)", "rgb(0%,0%,100%)", "rgb(0%,0%,0%)", "rgb(0%,100%,0%)"

PRELUDE = r"""
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoLine{id=L,through={A,C}}\GeoCircle{id=K,center=A,radius=2}
\GeoArc{id=Ar,center=A,radius=3,start-angle=10,end-angle=80}
\GeoDefineTheme{red}{segment={red, line width=2pt}, line={red, line width=2pt}, circle={red}, arc={red}, polygon={red}, point={fill=red}}
\GeoDefineTheme{blue}{segment={blue, line width=3pt}, circle={blue}}
\newcommand\seg{\begin{geofigure}\GeoDrawSegment{A,B}\end{geofigure}\par}
"""

# (name, TeX body, expected (stroke, width, fill) of the first paths in order, warnings)
# width None: not compared; fill None means `fill:none`
L = lambda stroke, width: (stroke, width, None)
CASES = [
    ("figure theme, then the next figure falls back to default",
     r"\begin{geofigure}[theme=red]\GeoDrawSegment{A,B}\end{geofigure}\par\begin{geofigure}[theme=blue]\GeoDrawSegment{A,B}\end{geofigure}\seg",
     [L(RED, 1.99255), L(BLUE, 2.98883), L(BLACK, 0.3985)], 0),
    ("document theme, a figure theme over it, and back",
     r"\GeoTheme{blue}\seg\begin{geofigure}[theme=red]\GeoDrawSegment{A,B}\end{geofigure}\par\seg\GeoTheme{red}\seg\GeoTheme{default}\seg",
     [L(BLUE, 2.98883), L(RED, 1.99255), L(BLUE, 2.98883), L(RED, 1.99255), L(BLACK, 0.3985)], 0),
    ("an option of the call wins over the theme",
     r"\GeoTheme{red}\begin{geofigure}\GeoDrawSegment[green]{A,B}\GeoDrawSegment[blue, line width=1pt]{A,B}\end{geofigure}",
     [L(GREEN, 1.99255), L(BLUE, 0.99626)], 0),
    ("every drawing command reads its element",
     r"\GeoTheme{red}\begin{geofigure}\GeoDrawStraight[length=2]{L}\GeoDrawCircle{K}\GeoDrawArc{Ar}\GeoDrawPolygon{A,B,C}\end{geofigure}",
     [L(RED, 1.99255), L(RED, None), L(RED, None), L(RED, None)], 0),
    ("a point is filled with the colour of the theme",
     r"\begin{geofigure}[theme=red]\GeoDrawPoint{A}\end{geofigure}\par\begin{geofigure}\GeoDrawPoint{A}\end{geofigure}",
     [(None, None, RED), (None, None, BLACK)], 0),
    ("a theme that sets one element leaves the others to default",
     r"\begin{geofigure}[theme=blue]\GeoDrawSegment{A,B}\GeoDrawStraight[length=2]{L}\end{geofigure}",
     [L(BLUE, 2.98883), L(BLACK, 0.3985)], 0),
    ("an unknown theme in a figure: one warning, the document theme is used",
     r"\GeoTheme{blue}\begin{geofigure}[theme=nope]\GeoDrawSegment{A,B}\end{geofigure}",
     [L(BLUE, 2.98883)], 1),
    ("an unknown theme in \\GeoTheme: one warning, nothing changes",
     r"\GeoTheme{red}\GeoTheme{nope}\seg",
     [L(RED, 1.99255)], 1),
    ("a theme name that exists: one warning, the first definition stays",
     r"\GeoDefineTheme{red}{segment={blue}}\GeoDefineTheme{default}{segment={blue}}\GeoTheme{red}\seg\GeoTheme{default}\seg",
     [L(RED, 1.99255), L(BLACK, 0.3985)], 2),
    ("an unknown element: one warning, the other keys are applied",
     r"\GeoDefineTheme{odd}{segment={green}, wavy thing={x}}\GeoTheme{odd}\seg",
     [L(GREEN, 0.3985)], 1),
    ("inherits an unknown theme: one warning, the theme is made",
     r"\GeoDefineTheme{orphan}{inherits=nope, segment={green}}\GeoTheme{orphan}\seg",
     [L(GREEN, 0.3985)], 1),
    ("a TikZ style /geo/<theme>/<element> gives the same options",
     r"\begin{tikzpicture}\draw[/geo/red/segment] (0,0) -- (1,0);\draw[/geo/blue/segment] (0,0) -- (1,0);\draw[/geo/blue/leader] (0,0) -- (1,0);\end{tikzpicture}",
     [L(RED, 1.99255), L(BLUE, 2.98883), L("rgb(69.999695%,69.999695%,69.999695%)", 0.3985)], 0),
    ("the older style `geo primary` follows the theme",
     r"\GeoDefineTheme{fat}{primary={line width=3pt, blue}}\begin{tikzpicture}\draw[geo primary] (0,0) -- (1,0);\end{tikzpicture}"
     r"\GeoTheme{fat}\begin{tikzpicture}\draw[geo primary] (0,0) -- (1,0);\end{tikzpicture}",
     [L(BLACK, 1.00375), L(BLUE, 2.98883)], 0),
]


def document(body: str) -> str:
    return "\n".join([r"\documentclass{article}", r"\usepackage{fastgeo-draw}", r"\pagestyle{empty}", r"\begin{document}", PRELUDE, body, r"\end{document}"])


def build(engine: str, body: str, tmp: Path):
    tex = tmp / "t.tex"
    tex.write_text(document(body), encoding="utf-8")
    sep = ";" if sys.platform.startswith("win") else ":"
    env = dict(os.environ, TEXINPUTS=str(ROOT) + sep, max_print_line="2000")
    proc = subprocess.run([engine, "-interaction=nonstopmode", "-output-directory", str(tmp), str(tex)], capture_output=True, text=True, env=env, cwd=tmp)
    log = proc.stdout
    errors = sum(1 for l in log.splitlines() if l.startswith("!"))
    warnings = len(re.findall(r"Package fastgeo(?:-draw)? Warning", log))
    paths = []
    pdf = tmp / "t.pdf"
    if pdf.exists():
        subprocess.run(["pdftocairo", "-svg", str(pdf), str(tmp / "t.svg")], capture_output=True, cwd=tmp)
        svg = (tmp / "t.svg").read_text(encoding="utf-8", errors="replace") if (tmp / "t.svg").exists() else ""
        for m in re.finditer(r'<path style="([^"]*)"', svg):
            st = dict(kv.split(":", 1) for kv in m.group(1).split(";") if ":" in kv)
            stroke = st.get("stroke")
            width = float(st["stroke-width"]) if "stroke-width" in st else None
            fill = st.get("fill")
            paths.append((stroke if stroke and stroke != "none" else None, width, None if fill in (None, "none") else fill.replace(" ", "")))
    for f in tmp.glob("t.*"):
        if f.suffix != ".tex":
            f.unlink()
    return errors, warnings, paths


def close(a, b):
    return b is None or (a is not None and abs(a - b) <= 0.01 * max(abs(b), 1) + 0.002)


def same(got, want):
    gs, gw, gf = got
    ws, ww, wf = want
    if ws is not None and (gs is None or gs.replace(" ", "") != ws):
        return False
    return close(gw, ww) if ww is not None else True and (wf is None or (gf is not None and gf.replace(" ", "") == wf))


# --- the default theme against the values written in fastgeo.sty's source
def source_values():
    """element -> options, read from the source of the backend (R3 of plan PLAN-FRONTEND-01, report of phase 0, section 5)."""
    out = {}
    text = "\n".join((ROOT / "src" / n).read_text(encoding="utf-8") for n in ("fastgeo-extra.code.tex", "fastgeo-draw.code.tex"))
    for m in re.finditer(r"geo~([a-z~]+)/\.style\s*=\s*\{([^{}]*)\}", text):
        out[m.group(1).replace("~", " ")] = m.group(2)           # the later definition wins, as in TikZ
    # since phase 4 the legacy value is the second argument of \__fastgeo_style:nn {element} {legacy value}
    for m in re.finditer(r"__fastgeo_style:nn\s*\{\s*([a-z~]+)\s*\}\s*\{([^{}]+)\}", text):
        out[m.group(1).replace("~", " ")] = m.group(2)
    return out


def norm(s: str) -> str:
    return re.sub(r"\s+", "", s.replace("~", " "))


def default_theme_test(engine: str, tmp: Path) -> int:
    values = source_values()
    names = sorted(values)
    body = "".join(r"\typeout{DEF:%s=\GeoThemeStyle{%s}}" % (n.replace(" ", "_"), n) for n in names)
    (tmp / "t.tex").write_text(document(body), encoding="utf-8")
    sep = ";" if sys.platform.startswith("win") else ":"
    env = dict(os.environ, TEXINPUTS=str(ROOT) + sep, max_print_line="2000")
    log = subprocess.run([engine, "-interaction=nonstopmode", "-output-directory", str(tmp), str(tmp / "t.tex")],
                         capture_output=True, text=True, env=env, cwd=tmp).stdout
    got = dict(re.findall(r"DEF:([a-z_]+)=([^\n]*)", log))
    bad = 0
    for n in names:
        g = got.get(n.replace(" ", "_"))
        if g is None or norm(g) != norm(values[n]):
            print(f"FAIL default theme, element '{n}': theme gives {g!r}, the source has {values[n]!r}")
            bad += 1
    print(f"default theme: {len(names)} element(s) compared with the source: {'ok' if not bad else str(bad) + ' differ'}")
    for f in tmp.glob("t.*"):
        if f.suffix != ".tex":
            f.unlink()
    return bad


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--engine", default="pdflatex")
    args = ap.parse_args()
    bad = 0
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        _, base_w, base_paths = build(args.engine, "", tmp)
        if base_w:
            print(f"FAIL: the preamble gives {base_w} warning(s)")
            bad += 1
        for name, body, want, warns in CASES:
            errors, w, paths = build(args.engine, body, tmp)
            problems = []
            if errors:
                problems.append(f"{errors} error(s)")
            if w != warns:
                problems.append(f"{w} warning(s), expected {warns}")
            if len(paths) < len(want):
                problems.append(f"{len(paths)} path(s), expected at least {len(want)}")
            else:
                for i, (g, e) in enumerate(zip(paths, want)):
                    if not same(g, e):
                        problems.append(f"path {i + 1}: got {g}, expected {e}")
            if problems:
                bad += 1
                print(f"FAIL {name}: " + "; ".join(problems))
        print(f"{len(CASES)} theme case(s), {bad} failure(s)")
        bad += default_theme_test(args.engine, tmp)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
