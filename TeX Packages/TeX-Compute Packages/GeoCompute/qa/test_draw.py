"""Drawing primitives of fastgeo-draw.sty (plan PLAN-FRONTEND-01, phase 2.3).

Each case is a TeX body inside a geofigure; the PDF is turned into SVG (pdftocairo) and the number of drawn paths is counted, the log is
searched for warnings and errors.  The expected numbers are reasoned from the definition of each command (one path per object drawn; an
object that is missing, undefined (nan) or of the wrong kind is skipped with exactly one warning; a wrong number of objects is one warning
and nothing is drawn); the number of warnings does not count those of the objects made in the preamble (three undefined ones).

  python qa/test_draw.py [--engine xelatex]       exit code 0 when every case holds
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

PRELUDE = r"""
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoLine{id=L,through={A,C}}\GeoCircle{id=K,center=A,radius=2}
\GeoArc{id=Ar,center=A,radius=3,start-angle=10,end-angle=80}
\GeoLine{id=L1,through={A,B}}\GeoLine{id=L2,through={A,B}}
\GeoPoint{id=X,type=intersection,of={L1,L2}}       % undefined (nan): one warning
\GeoLine{id=Lbad,through={A,A}}                    % undefined: one warning
\GeoPoint{id=A3,pos={0,0,0}}\GeoPoint{id=B3,pos={1,2,3}}\GeoSphere{id=Sph,center=A3,radius=2}\GeoLine{id=L3,through={A3,B3}}
\GeoPoint{id=D,pos={2,0}}\GeoCircle{id=Kbad,through={A,B,D}}   % collinear points: undefined, one warning
"""
PRELUDE_WARNINGS = 3

# (name, body, paths, warnings, text that must appear on the page (labels), text that must not); paths None: not counted (the glyphs of a label are paths too)
CASES = [
    ("empty figure", "", 0, 0, [], []),
    ("points", r"\GeoDrawPoint{A,B,C}", 3, 0, [], []),
    ("points: missing and nan", r"\GeoDrawPoint{A,Zmiss,X,B}", 2, 2, [], []),
    ("segment", r"\GeoDrawSegment{A,B}", 1, 0, [], []),
    ("segment extended", r"\GeoDrawSegment[extend=1, red]{A,B}", 1, 0, [], []),
    ("segment with nan end", r"\GeoDrawSegment{A,X}", 0, 1, [], []),
    ("segment with a missing end", r"\GeoDrawSegment{A,Zmiss}", 0, 1, [], []),
    ("segment: one point", r"\GeoDrawSegment{A}", 0, 1, [], []),
    ("segment: three points", r"\GeoDrawSegment{A,B,C}", 0, 1, [], []),
    ("straight line", r"\GeoDrawStraight[length=3]{L}", 1, 0, [], []),
    ("straight line: undefined", r"\GeoDrawStraight{Lbad}", 0, 1, [], []),
    ("straight line: a circle is not a line", r"\GeoDrawStraight{K}", 0, 1, [], []),
    ("straight line: two objects", r"\GeoDrawStraight{L,L1}", 0, 1, [], []),
    ("circles", r"\GeoDrawCircle{K}", 1, 0, [], []),
    ("circles: undefined, missing, a point", r"\GeoDrawCircle{K,Kbad,Zmiss,A}", 1, 3, [], []),
    ("circles: a sphere is not a plane object", r"\GeoDrawCircle{Sph}", 0, 1, [], []),
    ("straight line: a 3D line is not a plane object", r"\GeoDrawStraight{L3}", 0, 1, [], []),
    ("arc", r"\GeoDrawArc{Ar}", 1, 0, [], []),
    ("arc: a point is not an arc", r"\GeoDrawArc{A}", 0, 1, [], []),
    ("polygon", r"\GeoDrawPolygon{A,B,C}", 1, 0, [], []),
    ("polygon: two points", r"\GeoDrawPolygon{A,B}", 0, 1, [], []),
    ("polygon: nan vertex", r"\GeoDrawPolygon{A,B,X}", 0, 1, [], []),
    ("labels", r"\GeoDrawLabel[pos=below]{A,B}", None, 0, ["A", "B"], []),
    ("labels: nan and missing", r"\GeoDrawLabel{A,X,Zmiss}", None, 2, ["A"], ["Zmiss"]),
    ("labels: a two-word position", r"\GeoDrawLabel[pos=below left]{A}", None, 0, ["A"], []),
    ("the whole figure", r"\GeoDrawPolygon{A,B,C}\GeoDrawSegment{A,B}\GeoDrawStraight{L}\GeoDrawCircle{K}\GeoDrawArc{Ar}\GeoDrawPoint{A,B,C}", 8, 0, [], []),
]


def document(body: str) -> str:
    return "\n".join([r"\documentclass{article}", r"\usepackage{fastgeo-draw}", r"\pagestyle{empty}", r"\begin{document}", PRELUDE,
                     r"\begin{geofigure}", body, r"\end{geofigure}", r"\end{document}"])


def run(engine: str, body: str, tmp: Path):
    tex = tmp / "t.tex"
    tex.write_text(document(body), encoding="utf-8")
    sep = ";" if sys.platform.startswith("win") else ":"
    env = dict(os.environ, TEXINPUTS=str(ROOT) + sep)
    proc = subprocess.run([engine, "-interaction=nonstopmode", "-output-directory", str(tmp), str(tex)],
                          capture_output=True, text=True, env=env, cwd=tmp)
    log = proc.stdout
    errors = sum(1 for l in log.splitlines() if l.startswith("!"))
    warnings = len(re.findall(r"Package fastgeo(?:-draw)? Warning", log))
    pdf = tmp / "t.pdf"
    paths, text = -1, ""
    if pdf.exists():
        subprocess.run(["pdftocairo", "-svg", str(pdf), str(tmp / "t.svg")], capture_output=True, cwd=tmp)
        svg = (tmp / "t.svg").read_text(encoding="utf-8", errors="replace")
        paths = len(re.findall(r"<path", svg)) if (tmp / "t.svg").exists() else -1
        text = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True, cwd=tmp).stdout
    for f in tmp.glob("t.*"):
        if f.suffix != ".tex":
            f.unlink()
    return errors, warnings, paths, text


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--engine", default="pdflatex")
    args = ap.parse_args()
    bad = 0
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        _, base_w, base_paths, _ = run(args.engine, "", tmp)
        if base_w != PRELUDE_WARNINGS:
            print(f"FAIL: the preamble gives {base_w} warning(s), expected {PRELUDE_WARNINGS}")
            bad += 1
        for name, body, paths, warns, must, must_not in CASES:
            errors, w, p, text = run(args.engine, body, tmp)
            w -= base_w
            problems = []
            if errors:
                problems.append(f"{errors} error(s)")
            if paths is not None and p - base_paths != paths:
                problems.append(f"{p - base_paths} path(s), expected {paths}")
            if w != warns:
                problems.append(f"{w} warning(s), expected {warns}")
            for s in must:
                if not re.search(r"(^|\s)%s(\s|$)" % re.escape(s), text):
                    problems.append(f"the label {s!r} is not on the page")
            for s in must_not:
                if s in text:
                    problems.append(f"{s!r} is on the page")
            if problems:
                bad += 1
                print(f"FAIL: {name}: " + "; ".join(problems))
    print(f"fastgeo-draw primitives: {len(CASES)} cases on {args.engine}: {'FAIL (%d)' % bad if bad else 'all as expected'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
