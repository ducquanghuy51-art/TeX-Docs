r"""Risk R6 of the frontend plan (task 6.2): an example that defines the wrapper commands itself, with \GeoSetup{preamble-commands=true}.

The documentation says to put the key AFTER your own definitions (a definition with \NewDocumentCommand after the key is an error, because the
command already exists).  This checks both halves on the two VMO examples that define wrapper commands themselves, with the real files:

  A. the example as it is: compiles with no error (the reference);
  B. `preamble-commands=true` inserted right before \begin{document} (after the definitions): no error, and the page has the same text as A;
  C. `preamble-commands=true` inserted right after \usepackage{fastgeo} (before the definitions): the document gets errors (this is the documented pitfall,
     so the test expects them: if it stops being an error the documentation is out of date).

  python qa/test_preamble_vmo.py [--engine xelatex]       exit code 0 when A, B and C are as expected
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
DOCS = ["examples/example-26_2026-11-18_vmo-2009-geometry/vmo_2009_geometry_v2.0.tex", "examples/example-27_2026-11-18_vmo-2010-geometry/vmo_2010_geometry_v2.0.tex"]
KEY = r"\GeoSetup{preamble-commands=true}"


def compile_text(engine, src: Path, text: str, tmp: Path):
    for f in src.parent.glob("*.tex"):
        if f != src and f.name.endswith(("_construction.tex", "_verify.tex", "_figure.tex", "_detail.tex")):
            shutil.copy(f, tmp / f.name)
    shutil.copy(ROOT / "fastgeo.sty", tmp / "fastgeo.sty")
    (tmp / "d.tex").write_text(text, encoding="utf-8", newline="")
    env = dict(os.environ, SOURCE_DATE_EPOCH="1700000000", FORCE_SOURCE_DATE="1", max_print_line="10000")
    log = ""
    for _ in range(2):
        log = subprocess.run([engine, "-interaction=nonstopmode", "d.tex"], capture_output=True, env=env, cwd=tmp).stdout.decode("utf-8", errors="replace")
    errors = sum(1 for l in log.splitlines() if l.startswith("!"))
    out = ""
    if (tmp / "d.pdf").exists():
        out = subprocess.run(["pdftotext", "-layout", "-enc", "UTF-8", str(tmp / "d.pdf"), "-"], capture_output=True).stdout.decode("utf-8", errors="replace")
    for f in list(tmp.iterdir()):
        f.unlink()
    return errors, out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--engine", default="pdflatex")
    args = ap.parse_args()
    bad = 0
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        for rel in DOCS:
            src = ROOT / rel
            text = src.read_text(encoding="utf-8").replace("../../fastgeo", "fastgeo")
            defines = re.search(r"\\NewDocumentCommand\s*\{?\\Geo(Midpoint|PointReflect|PerpendicularLineFromPoints|CircumcenterFromPoints|Orthocenter|AngleBisector|IncenterAndContacts)", text)
            if not defines:
                print(f"SKIP {rel}: it does not define a wrapper command itself")
                continue
            begin = text.index(r"\begin{document}")
            e_a, out_a = compile_text(args.engine, src, text, tmp)
            e_b, out_b = compile_text(args.engine, src, text[:begin] + KEY + "\n" + text[begin:], tmp)
            use = re.search(r"\\usepackage\{fastgeo\}", text)
            e_c = None
            if use:
                e_c, _ = compile_text(args.engine, src, text[:use.end()] + "\n" + KEY + text[use.end():], tmp)
            ok_a = e_a == 0 and bool(out_a)
            ok_b = e_b == 0 and out_b == out_a
            ok_c = e_c is None or e_c > 0
            print(f"{'ok  ' if ok_a and ok_b and ok_c else 'FAIL'} {rel}: A errors={e_a}; B (key after the definitions) errors={e_b}, same text as A: {out_b == out_a}; "
                  f"C (key before them) errors={e_c} (expected > 0)")
            bad += (not ok_a) + (not ok_b) + (not ok_c)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
