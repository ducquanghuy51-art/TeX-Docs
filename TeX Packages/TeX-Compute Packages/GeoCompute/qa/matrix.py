"""Engine x document class x companion package matrix (phase 10, task 10.1).

Each cell compiles a short document that loads fastgeo in that environment, builds a triangle and a few objects, prints
values with \\typeout, formats numbers with \\GeoGet (surd), exports to TikZ, and is judged by the same rules as the QA suite:
no TeX error, no fastgeo warning, and every printed value equal to the one computed independently.

    python qa/matrix.py                 whole matrix on pdflatex, xelatex, lualatex
    python qa/matrix.py --engine xelatex --kind classes
    python qa/matrix.py --json out.json

A cell whose class or package is not installed is reported as SKIP (never as a pass).
"""
from __future__ import annotations
import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import qa as Q  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
BS = chr(92)

ENGINES = ["pdflatex", "xelatex", "lualatex"]
# class name, options, extra preamble, begin, end
CLASSES = [
    ("article", "", "", "", ""),
    ("report", "", "", "", ""),
    ("book", "", "", "", ""),
    ("memoir", "", "", "", ""),
    ("scrartcl", "", "", "", ""),
    ("amsart", "", "", "", ""),
    ("standalone", "", "", "", ""),
    ("beamer", "", "", BS + "begin{frame}", BS + "end{frame}"),
    ("revtex4-2", "", "", "", ""),
    ("llncs", "", "", "", ""),
    ("elsarticle", "", "", "", ""),
    ("IEEEtran", "", "", "", ""),
]
# label, packages loaded after fastgeo, packages loaded before fastgeo, engines allowed
PACKAGES = [
    ("hyperref", "", "hyperref", None),
    ("tikz+pgfplots", "pgfplots", "tikz", None),
    ("tcolorbox", "", "tcolorbox", None),
    ("babel-vietnamese-T5", "", "", ["pdflatex"]),
    ("fontspec+unicode-math", "", "", ["xelatex", "lualatex"]),
    ("all-after-fastgeo", "hyperref,tcolorbox", "", None),
]

BODY = r"""
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoTriangle{id=T,points={A,B,C}}
\typeout{QA:area=\GeoVal{T.area}}
\typeout{QA:circumradius=\GeoVal{T.R}}
\typeout{QA:hx=\GeoVal{T_orthocenter.x}}
\typeout{QA:square=\GeoCalc{\GeoValP{T_orthocenter.x}^2}}
\GeoPoint{id=G,type=midpoint,of={B,C}}
\typeout{QA:midx=\GeoVal{G.x}}
\GeoPoint{id=Q,pos={(1+sqrt(5))/2,0}}
\GeoGet{id=Q.x,format=surd,into=\fgres}
\typeout{QA:surd=\detokenize\expandafter{\fgres}}
\begin{tikzpicture}
\GeoExportTikZ{A,B,C}
\draw (A)--(B)--(C)--cycle;
\end{tikzpicture}
"""
EXPECT = {"area": 6.0, "circumradius": 2.23606797749979, "hx": 1.0, "square": 1.0, "midx": 2.5}
EXPECT_TEXT = {"surd": r"\frac {1+\sqrt {5}}{2}"}


def document(cls, opts, pre, begin, end, before_pkgs, after_pkgs, engine):
    lines = [BS + "documentclass" + ("[%s]" % opts if opts else "") + "{%s}" % cls]
    for p in before_pkgs.split(","):
        if p:
            lines.append(BS + "usepackage{%s}" % p)
    if "tikz" not in before_pkgs and "pgfplots" not in after_pkgs:
        lines.append(BS + "usepackage{tikz}")
    lines.append(BS + "usepackage{fastgeo}")
    for p in after_pkgs.split(","):
        if p:
            lines.append(BS + "usepackage{%s}" % p)
    lines.append(pre)
    lines.append(BS + "begin{document}")
    lines.append(begin)
    lines.append(BODY)
    lines.append(end)
    lines.append(BS + "end{document}")
    return "\n".join(lines) + "\n"


def special(label, engine):
    """Extra lines for the companion packages that need their own set-up."""
    if label == "babel-vietnamese-T5":
        return (BS + "usepackage[T5]{fontenc}" + BS + "usepackage[utf8]{inputenc}" + BS + "usepackage[vietnamese]{babel}", "")
    if label == "fontspec+unicode-math":
        return (BS + "usepackage{fontspec}" + BS + "usepackage{unicode-math}", "")
    return ("", "")


def installed(cls_or_pkgs: list[str]) -> bool:
    for name in cls_or_pkgs:
        ext = ".cls" if name in {c[0] for c in CLASSES} else ".sty"
        r = subprocess.run(["kpsewhich", name + ext], capture_output=True, text=True)
        if not r.stdout.strip():
            return False
    return True


def run_cell(kind, label, engine, doc_text, work_root):
    work = Path(tempfile.mkdtemp(prefix="fgmx_", dir=work_root))
    try:
        shutil.copy(ROOT / "fastgeo.sty", work / "fastgeo.sty")
        (work / "cell.tex").write_text(doc_text, encoding="utf-8")
        res = Q.run_engine(engine, "cell.tex", work, 1, 120)
        parsed = Q.parse_log(res["log"])
        problems = []
        if res["timed_out"]:
            problems.append("timeout")
        if parsed["errors"]:
            problems.append("%d TeX error(s)" % parsed["errors"])
        if parsed["warnings"]:
            problems.append("%d fastgeo warning(s)" % parsed["warnings"])
        for k, v in EXPECT.items():
            raw = parsed["values"].get(k)
            try:
                ok = raw is not None and abs(Q.to_float(raw) - v) <= 1e-9 * max(1.0, abs(v))
            except ValueError:
                ok = False
            if not ok:
                problems.append("%s=%r (expected %r)" % (k, raw, v))
        for k, v in EXPECT_TEXT.items():
            raw = parsed["values"].get(k)
            if raw != v:
                problems.append("%s=%r (expected %r)" % (k, raw, v))
        return dict(kind=kind, label=label, engine=engine, status="PASS" if not problems else "FAIL", problems=problems,
                    secs=round(res["secs"], 1))
    finally:
        shutil.rmtree(work, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--engine", action="append", help="engine(s); default: all three")
    ap.add_argument("--kind", choices=["classes", "packages", "all"], default="all")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--json")
    args = ap.parse_args()
    engines = args.engine or ENGINES
    cells = []
    work_root = tempfile.mkdtemp(prefix="fgmatrix_")
    if args.kind in ("classes", "all"):
        for cls, opts, pre, begin, end in CLASSES:
            for eng in engines:
                if not installed([cls]):
                    cells.append(dict(kind="class", label=cls, engine=eng, status="SKIP", problems=["not installed"], secs=0))
                    continue
                cells.append(("class", cls, eng, document(cls, opts, pre, begin, end, "", "", eng)))
    if args.kind in ("packages", "all"):
        for label, after, before, only in PACKAGES:
            for eng in engines:
                if only and eng not in only:
                    continue
                pkgs = [p for p in (after + "," + before).split(",") if p]
                if not installed(pkgs):
                    cells.append(dict(kind="package", label=label, engine=eng, status="SKIP", problems=["not installed"], secs=0))
                    continue
                extra, _ = special(label, eng)
                cells.append(("package", label, eng, document("article", "", extra, "", "", before, after, eng)))
    jobs = [c for c in cells if isinstance(c, tuple)]
    done = [c for c in cells if isinstance(c, dict)]
    with ThreadPoolExecutor(max_workers=args.jobs) as ex:
        done += list(ex.map(lambda c: run_cell(c[0], c[1], c[2], c[3], work_root), jobs))
    shutil.rmtree(work_root, ignore_errors=True)
    done.sort(key=lambda r: (r["kind"], r["label"], r["engine"]))
    for r in done:
        print("%-5s %-8s %-24s %-10s %s" % (r["status"], r["kind"], r["label"], r["engine"], "; ".join(r["problems"])))
    n = {s: sum(1 for r in done if r["status"] == s) for s in ("PASS", "FAIL", "SKIP")}
    print("\nPASS=%d FAIL=%d SKIP=%d" % (n["PASS"], n["FAIL"], n["SKIP"]))
    if args.json:
        Path(args.json).write_text(json.dumps(done, indent=1), encoding="utf-8")
    return 1 if n["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
