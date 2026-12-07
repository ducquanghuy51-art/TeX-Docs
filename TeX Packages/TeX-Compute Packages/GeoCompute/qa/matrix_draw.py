r"""Load matrix of fastgeo-draw.sty (plan PLAN-FRONTEND-01, tasks 6.1 and 6.2), the counterpart of qa/matrix.py.

Each cell compiles a short document that loads fastgeo-draw (and a style package of examples/themes) in one environment and draws one figure
with the neutral commands.  A cell passes when there is no TeX error, no fastgeo / fastgeo-draw warning, the figure has the expected number of
paths, and the theme is applied (the figure is red: the document theme sets every element to red).  A cell whose class or package is not
installed is SKIP (never PASS).

  kinds
    classes   document class x engine           (article, report, book, standalone, beamer, scrartcl)
    packages  companion package x engine        (tikz libraries, tcolorbox, babel[vietnamese], fontspec, hyperref, all together)
    order     the order of loading (task 6.2)   fastgeo / fastgeo-draw / tikz in all six orders, theme packages in both orders,
                                                preamble-commands=true before and after the packages: the page does not depend on it

  python qa/matrix_draw.py [--engine xelatex] [--kind classes|packages|order|all]       exit code 0 when no cell fails
"""
from __future__ import annotations
import argparse
import itertools
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THEMES = ROOT / "examples" / "themes"
BS = chr(92)
ENGINES = ["pdflatex", "xelatex", "lualatex"]

CLASSES = [("article", "", "", ""), ("report", "", "", ""), ("book", "", "", ""), ("scrartcl", "", "", ""), ("standalone", "", "", ""),
           ("beamer", "", BS + "begin{frame}", BS + "end{frame}")]
# label, preamble lines, packages that must exist, engines allowed, body wrapper (begin, end)
PACKAGES = [
    ("tikz-libraries", BS + "usepackage{tikz}" + BS + "usetikzlibrary{calc,arrows.meta,intersections,decorations.pathmorphing,positioning,shapes.geometric}", ["tikz"], None, ("", "")),
    ("tcolorbox", BS + "usepackage{tcolorbox}" + BS + "tcbuselibrary{skins}", ["tcolorbox"], None, (BS + "begin{tcolorbox}", BS + "end{tcolorbox}")),
    ("hyperref", BS + "usepackage{hyperref}", ["hyperref"], None, ("", "")),
    ("babel-vietnamese-T5", BS + "usepackage[T5]{fontenc}" + BS + "usepackage[utf8]{inputenc}" + BS + "usepackage[vietnamese]{babel}", ["babel"], ["pdflatex"], ("", "")),
    ("fontspec+unicode-math", BS + "usepackage{fontspec}" + BS + "usepackage{unicode-math}", ["fontspec", "unicode-math"], ["xelatex", "lualatex"], ("", "")),
    ("all-together", BS + "usepackage{hyperref}" + BS + "usepackage{tcolorbox}" + BS + "usetikzlibrary{calc,arrows.meta,intersections}", ["hyperref", "tcolorbox"], None,
     (BS + "begin{tcolorbox}", BS + "end{tcolorbox}")),
]

THEME = BS + "GeoDefineTheme{red}{" + ", ".join("%s={red}" % k for k in ("segment", "line", "polygon", "circle", "arc")) + ", point={fill=red}, fill={red}, angle mark={red}, right angle mark={red}}" + BS + "GeoTheme{red}"
BODY = r"""
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoCircle{id=K,center=A,radius=2}
\begin{geofigure}[scale=0.5]
  \GeoDrawPolygon{A,B,C}\GeoDrawSegment{A,B}\GeoDrawCircle{K}\GeoDrawPoint{A,B,C}\GeoMarkRightAngle{B,A,C}
\end{geofigure}
"""
RED = "rgb(100%,0%,0%)"
MIN_PATHS = 5


def installed(names, cls=None):
    for n in ([cls] if cls else []) + list(names):
        ext = ".cls" if n == cls else ".sty"
        if not subprocess.run(["kpsewhich", n + ext], capture_output=True, text=True).stdout.strip():
            return False
    return True


def compile_doc(engine: str, text: str, work_root: str):
    work = Path(tempfile.mkdtemp(prefix="fgdm_", dir=work_root))
    try:
        for f in THEMES.glob("*.sty"):
            shutil.copy(f, work / f.name)
        shutil.copy(ROOT / "fastgeo.sty", work / "fastgeo.sty")
        shutil.copy(ROOT / "fastgeo-draw.sty", work / "fastgeo-draw.sty")
        (work / "cell.tex").write_text(text, encoding="utf-8")
        try:
            log = subprocess.run([engine, "-interaction=nonstopmode", "cell.tex"], capture_output=True, text=True, cwd=work, timeout=180).stdout
        except subprocess.TimeoutExpired:
            return 1, 0, "", "timeout"
        errors = sum(1 for l in log.splitlines() if l.startswith("!"))
        warnings = len(re.findall(r"Package fastgeo(?:-draw)? Warning", log))
        svg = ""
        if (work / "cell.pdf").exists():
            subprocess.run(["pdftocairo", "-svg", "-f", "1", "-l", "1", str(work / "cell.pdf"), str(work / "cell.svg")], capture_output=True, cwd=work)
            if (work / "cell.svg").exists():
                svg = (work / "cell.svg").read_text(encoding="utf-8", errors="replace")
        return errors, warnings, svg, ""
    finally:
        shutil.rmtree(work, ignore_errors=True)


def drawing(svg: str) -> str:
    return "\n".join(re.findall(r"<(?:path|use|rect|g)[^>]*>", svg))


def judge(errors, warnings, svg, note):
    problems = []
    if note:
        problems.append(note)
    if errors:
        problems.append(f"{errors} TeX error(s)")
    if warnings:
        problems.append(f"{warnings} warning(s)")
    if len(re.findall(r"<path", svg)) < MIN_PATHS:
        problems.append("the figure has fewer than %d paths" % MIN_PATHS)
    if RED.replace("%", "%") not in svg.replace(" ", ""):
        problems.append("the theme is not applied (no red stroke or fill)")
    return problems


def doc(cls, opts, pre, begin, end, packages_before=(), theme=True, extra_setup=""):
    lines = [BS + "documentclass" + ("[%s]" % opts if opts else "") + "{%s}" % cls, pre]
    lines += [BS + "usepackage{%s}" % p for p in packages_before]
    lines += [extra_setup, BS + "begin{document}", begin, THEME if theme else "", BODY, end, BS + "end{document}"]
    return "\n".join(lines) + "\n"


def cells(kind: str, engines):
    out = []
    if kind in ("classes", "all"):
        for cls, opts, begin, end in CLASSES:
            for eng in engines:
                out.append(("class", cls, eng, doc(cls, opts, BS + "usepackage{fastgeo-draw}", begin, end), None if installed([], cls) else "not installed"))
    if kind in ("packages", "all"):
        for label, pre, need, only, (begin, end) in PACKAGES:
            for eng in engines:
                if only and eng not in only:
                    continue
                text = doc("article", "", pre + BS + "usepackage{fastgeo-draw}", begin, end)
                out.append(("package", label, eng, text, None if installed(need) else "not installed"))
    return out


def order_cells(engines):
    """Task 6.2: the page must not depend on the order of loading; each variant is compared with the reference variant."""
    variants = {}
    for perm in itertools.permutations(["tikz", "fastgeo", "fastgeo-draw"]):
        variants["order " + "<".join(perm)] = (BS + "documentclass{article}\n" + "".join(BS + "usepackage{%s}\n" % p for p in perm), "")
    variants["themes book<exam"] = (BS + "documentclass{article}\n" + BS + "usepackage{fastgeo-theme-book}\n" + BS + "usepackage{fastgeo-theme-exam}\n", "")
    variants["themes exam<book"] = (BS + "documentclass{article}\n" + BS + "usepackage{fastgeo-theme-exam}\n" + BS + "usepackage{fastgeo-theme-book}\n", "")
    pc = BS + "GeoSetup{preamble-commands=true}\n"
    variants["preamble-commands before packages"] = (BS + "documentclass{article}\n" + BS + "usepackage{fastgeo}\n" + pc + BS + "usepackage{fastgeo-draw}\n", "")
    variants["preamble-commands after packages"] = (BS + "documentclass{article}\n" + BS + "usepackage{fastgeo-draw}\n" + pc, "")
    variants["preamble-commands after theme packages"] = (BS + "documentclass{article}\n" + BS + "usepackage{fastgeo-theme-book}\n" + pc, "")
    return variants


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--engine", action="append")
    ap.add_argument("--kind", choices=["classes", "packages", "order", "all"], default="all")
    ap.add_argument("--jobs", type=int, default=4)
    args = ap.parse_args()
    engines = args.engine or ENGINES
    work_root = tempfile.mkdtemp(prefix="fgdmx_")
    results = []
    todo = []
    for kind, label, eng, text, skip in cells(args.kind, engines):
        if skip:
            results.append((kind, label, eng, "SKIP", [skip]))
        else:
            todo.append((kind, label, eng, text))
    with ThreadPoolExecutor(max_workers=args.jobs) as ex:
        for (kind, label, eng, _), r in zip(todo, ex.map(lambda c: compile_doc(c[2], c[3], work_root), todo)):
            problems = judge(*r)
            results.append((kind, label, eng, "PASS" if not problems else "FAIL", problems))
    if args.kind in ("order", "all"):
        for eng in engines:
            variants = order_cells(eng)
            names = list(variants)
            texts = []
            for n in names:
                head, _ = variants[n]
                has_theme_pkgs = "theme-" in head
                body_theme = "" if has_theme_pkgs else THEME
                texts.append(head + BS + "begin{document}\n" + (body_theme or "") + BODY.replace(r"\begin{geofigure}[scale=0.5]", r"\begin{geofigure}[scale=0.5]") + BS + "end{document}\n")
            with ThreadPoolExecutor(max_workers=args.jobs) as ex:
                outs = list(ex.map(lambda t: compile_doc(eng, t, work_root), texts))
            groups = {"loading order of fastgeo/fastgeo-draw/tikz": [n for n in names if n.startswith("order ")],
                      "theme packages book/exam": [n for n in names if n.startswith("themes ")]}
            for n, o in zip(names, outs):
                e, w, svg, note = o
                problems = ([note] if note else []) + ([f"{e} TeX error(s)"] if e else []) + ([f"{w} warning(s)"] if w else []) + \
                           (["fewer than %d paths" % MIN_PATHS] if len(re.findall(r"<path", svg)) < MIN_PATHS else [])
                results.append(("order", n, eng, "PASS" if not problems else "FAIL", problems))
            by = dict(zip(names, outs))
            for gname, members in groups.items():
                ref = drawing(by[members[0]][2])
                same = all(drawing(by[m][2]) == ref for m in members)
                # the book and exam themes give different pages by design: compare orders of the same package set only
                if gname.startswith("theme"):
                    same = drawing(by["themes book<exam"][2]) == drawing(by["themes exam<book"][2])
                results.append(("order", "same page: " + gname, eng, "PASS" if same else "FAIL", [] if same else ["the page depends on the order"]))
            pcs = [n for n in names if n.startswith("preamble-commands")]
            base = drawing(by["order tikz<fastgeo<fastgeo-draw"][2])
            same = all(drawing(by[n][2]) == base for n in pcs[:2])
            results.append(("order", "same page: preamble-commands=true before/after", eng, "PASS" if same else "FAIL", [] if same else ["the page changes"]))
    shutil.rmtree(work_root, ignore_errors=True)
    results.sort(key=lambda r: (r[0], r[1], r[2]))
    for kind, label, eng, st, problems in results:
        print("%-5s %-8s %-52s %-10s %s" % (st, kind, label, eng, "; ".join(problems)))
    n = {s: sum(1 for r in results if r[3] == s) for s in ("PASS", "FAIL", "SKIP")}
    print("\nPASS=%d FAIL=%d SKIP=%d" % (n["PASS"], n["FAIL"], n["SKIP"]))
    return 1 if n["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
