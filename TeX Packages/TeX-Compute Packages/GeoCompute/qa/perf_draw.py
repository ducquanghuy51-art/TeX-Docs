r"""Cost of fastgeo-draw.sty in a document with many figures (plan PLAN-FRONTEND-01, task 6.x, risks R1 and R9).

Documents of N figures (default 100), each with three points, a circle, a polygon, a segment, labels and a right-angle mark:

  plain     a tikzpicture with the coordinates written out (no fastgeo at all): the floor
  backend   fastgeo objects, drawn with \draw and \GeoNum inside a plain tikzpicture
  draw      geofigure with the neutral commands, theme `default`
  book      the same with the theme `book`
  unique    as `draw`, but every figure makes new object ids (what the manual advises against)

Printed: wall-clock time of one pdflatex run, and the number of multiletter control sequences used (TeX's own statistics, \tracingstats).
One machine, one run per row, one engine; a measurement, not a benchmark.

  python qa/perf_draw.py [--figures 100] [--engine pdflatex]
"""
from __future__ import annotations
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THEMES = ROOT / "examples" / "themes"


def fig_plain(i):
    return (r"\begin{tikzpicture}[scale=0.5]" "\n" r"\draw (0,0)--(4,0)--(1,3)--cycle; \draw (0,0) circle (2); \draw (0,0)--(4,0);" "\n"
            r"\fill (0,0) circle (1.4pt)(4,0) circle (1.4pt)(1,3) circle (1.4pt);" "\n"
            r"\node at (0,0) {$A$}; \node at (4,0) {$B$}; \node at (1,3) {$C$};" "\n" r"\end{tikzpicture}\par")


def fig_backend(i, uid=False):
    s = "_%d" % i if uid else ""
    return (r"\GeoScopeBegin\GeoPoint{id=A%s,pos={0,0}}\GeoPoint{id=B%s,pos={4,0}}\GeoPoint{id=C%s,pos={1,3}}\GeoCircle{id=K%s,center=A%s,radius=2}" % ((s,) * 5) + "\n"
            r"\begin{tikzpicture}[scale=0.5]\draw (\GeoNum{A%s.x},\GeoNum{A%s.y})--(\GeoNum{B%s.x},\GeoNum{B%s.y})--(\GeoNum{C%s.x},\GeoNum{C%s.y})--cycle;" % ((s,) * 6) + "\n"
            r"\draw (\GeoNum{K%s.cx},\GeoNum{K%s.cy}) circle (\GeoNum{K%s.r});\end{tikzpicture}\GeoScopeEnd\par" % ((s,) * 3))


def fig_draw(i, uid=False, env="geofigure"):
    s = "_%d" % i if uid else ""
    ids = ",".join(x + s for x in ("A", "B", "C"))
    return (r"\begin{%s}[scale=0.5]\GeoPoint{id=A%s,pos={0,0}}\GeoPoint{id=B%s,pos={4,0}}\GeoPoint{id=C%s,pos={1,3}}\GeoCircle{id=K%s,center=A%s,radius=2}" % ((env,) + (s,) * 5) + "\n"
            r"\GeoDrawPolygon{%s}\GeoDrawSegment{A%s,B%s}\GeoDrawCircle{K%s}\GeoDrawPoint{%s}\GeoDrawLabel{%s}\GeoMarkRightAngle{B%s,A%s,C%s}\end{%s}\par"
            % (ids, s, s, s, ids, ids, s, s, s, env))


def build(engine, preamble, figures, tmp):
    text = "\n".join([r"\documentclass{article}", preamble, r"\tracingstats=1", r"\pagestyle{empty}", r"\begin{document}"] + figures + [r"\end{document}"])
    (tmp / "p.tex").write_text(text, encoding="utf-8")
    sep = ";" if sys.platform.startswith("win") else ":"
    env = dict(os.environ, TEXINPUTS=str(ROOT) + sep)
    t0 = time.perf_counter()
    log = subprocess.run([engine, "-interaction=nonstopmode", "p.tex"], capture_output=True, text=True, env=env, cwd=tmp).stdout
    secs = time.perf_counter() - t0
    log = log + chr(10) + (tmp / "p.log").read_text(encoding="utf-8", errors="replace")      # the statistics go to the log file only
    errors = sum(1 for l in log.splitlines() if l.startswith("!"))
    m = re.search(r"(\d+) multiletter control sequences out of", log)
    pages = re.search(r"\((\d+) pages?", log)
    return secs, int(m.group(1)) if m else -1, errors, int(pages.group(1)) if pages else 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--figures", type=int, default=100)
    ap.add_argument("--engine", default="pdflatex")
    args = ap.parse_args()
    n = args.figures
    rows = []
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        for f in THEMES.glob("*.sty"):
            shutil.copy(f, tmp / f.name)
        draw_pre = r"\usepackage{fastgeo-draw}"
        book_pre = r"\usepackage{fastgeo-theme-book}"
        cases = [
            ("plain", r"\usepackage{tikz}", [fig_plain(i) for i in range(n)]),
            ("backend", r"\usepackage{fastgeo}\usepackage{tikz}", [fig_backend(i) for i in range(n)]),
            ("draw", draw_pre, [fig_draw(i) for i in range(n)]),
            ("book", book_pre, [fig_draw(i, env="bookfigure") for i in range(n)]),
            ("unique ids", draw_pre, [fig_draw(i, uid=True) for i in range(n)]),
        ]
        base = None
        for name, pre, figs in cases:
            secs, cs, errors, pages = build(args.engine, pre, figs, tmp)
            rows.append((name, secs, cs, errors, pages))
    print(f"{n} figures, engine {args.engine}")
    print("%-12s %9s %12s %7s %6s" % ("variant", "seconds", "control seqs", "errors", "pages"))
    for name, secs, cs, errors, pages in rows:
        print("%-12s %9.2f %12d %7d %6d" % (name, secs, cs, errors, pages))
    floor_cs = rows[0][2]
    print("control sequences above the plain floor: " + ", ".join("%s +%d" % (r[0], r[2] - floor_cs) for r in rows[1:]))
    return 1 if any(r[3] for r in rows) else 0


if __name__ == "__main__":
    sys.exit(main())
