#!/usr/bin/env python3
"""Golden-output regression for the fastgeo documents shipped in the repository (Phase 0, tasks 0.2-0.3).

For every document in the manifest (examples/**/*.tex and tests/scratch/test_*.tex) the harness

  1. compiles it in a private scratch directory with a COPY of the package (never touching the repository),
     twice (so that tables of contents and references are stable),
  2. records: exit status, number of TeX errors, fastgeo warnings (text), number of pages,
     the plain text of the PDF (pdftotext -layout), and one grey raster per page (pdftoppm, 60 dpi),
  3. compares with the stored golden data.

Commands
--------
  record   create/overwrite qa/golden/ from the current package          (use deliberately, then review the diff)
  check    compile again and compare with qa/golden/                     (exit code 1 on any difference)
  repeat   record twice into temporary directories and check that the two recordings are identical (determinism)

Determinism: SOURCE_DATE_EPOCH + FORCE_SOURCE_DATE make \\today (used by many examples) constant.

Documents that are known not to compile are listed in qa/known_broken.json with the reason; a document that fails
and is NOT listed there is reported as an error (so the broken set cannot grow unnoticed).
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent.parent
QA = ROOT / "qa"
GOLDEN = QA / "golden"
KNOWN_BROKEN = QA / "known_broken.json"
DPI = 60
EPOCH = "1700000000"          # 2023-11-14, arbitrary but fixed


def manifest() -> list[Path]:
    docs = sorted(d for d in (ROOT / "examples").glob("*/*.tex")
                  if not d.name.endswith(("_construction.tex", "_verify.tex", "_figure.tex", "_detail.tex")))      # the IMO fragments are \input by the example
    docs += sorted((ROOT / "tests" / "scratch").glob("test_*.tex"))      # scratch tests (moved from the repository root)
    docs += sorted((ROOT / "tests" / "regression").glob("*.tex"))      # corrected copies of broken scratch tests
    return docs


def name_of(p: Path) -> str:
    return p.stem if p.parent == ROOT else p.stem  # stems are unique across examples and tests (checked in main)


def run_doc(tex: Path, sty: Path, engine: str, outdir: Path) -> dict:
    """Compile one document; leave artefacts (text, pngs) in outdir; return the status dict."""
    work = Path(tempfile.mkdtemp(prefix="fggold_"))
    try:
        shutil.copy(sty, work / "fastgeo.sty")
        # examples refer to ../../fastgeo.sty : flatten the path inside the scratch copy only
        src = tex.read_text(encoding="utf-8", errors="replace").replace("../../fastgeo", "fastgeo")
        # an example that reads a file of another example (\input{../usamo_2025_geometry/x.tex}): copy it next to the document and flatten the path
        for m in set(re.findall(r"\.\./([\w-]+)/([\w.-]+)", src)):
            other = tex.parent.parent / m[0] / m[1]
            if other.exists():
                shutil.copy(other, work / other.name)
                src = src.replace("../%s/%s" % m, other.name)
        for sty_file in list(tex.parent.glob("*.sty")) + [ROOT / "drivers" / "fastgeo-draw.sty"]:      # style packages of the example, and fastgeo-draw
            shutil.copy(sty_file, work / sty_file.name)
        (work / tex.name).write_text(src, encoding="utf-8", newline="")
        for frag in tex.parent.glob("*.tex"):                  # the files an example reads with \input (IMO construction, verification, figure)
            if frag != tex and frag.name.endswith(("_construction.tex", "_verify.tex", "_figure.tex", "_detail.tex")):
                shutil.copy(frag, work / frag.name)
        env = dict(os.environ)
        env.update(SOURCE_DATE_EPOCH=EPOCH, FORCE_SOURCE_DATE="1", max_print_line="10000")
        rc = 0
        timed_out = False
        for _ in range(2):
            try:
                p = subprocess.run([engine, "-interaction=nonstopmode", tex.name], cwd=work, env=env,
                                   capture_output=True, timeout=300)
                rc = p.returncode
            except subprocess.TimeoutExpired:
                timed_out = True
                rc = -9
                break
        log_path = work / (tex.stem + ".log")
        log = log_path.read_text(encoding="utf-8", errors="replace") if log_path.exists() else ""
        errors = [ln for ln in log.splitlines() if ln.startswith("!")]
        warn = []
        lines = log.splitlines()
        for i, ln in enumerate(lines):
            if "Package fastgeo Warning" in ln:
                warn.append((ln + " " + (lines[i + 1].strip() if i + 1 < len(lines) else "")).strip())
        pdf = work / (tex.stem + ".pdf")
        pages = 0
        outdir.mkdir(parents=True, exist_ok=True)
        if pdf.exists():
            subprocess.run(["pdftotext", "-layout", str(pdf), str(outdir / "text.txt")], capture_output=True)
            subprocess.run(["pdftoppm", "-r", str(DPI), "-gray", "-png", str(pdf), str(work / "pg")], capture_output=True)
            pngs = sorted(work.glob("pg-*.png"))
            pages = len(pngs)
            for i, png in enumerate(pngs, 1):
                # store as an optimised 8-bit grey PNG (smaller repository footprint; comparison uses grey levels anyway)
                Image.open(png).convert("L").save(outdir / f"page-{i:03d}.png", optimize=True)
        return dict(rc=rc, timed_out=timed_out, has_pdf=pdf.exists(), pages=pages,
                    n_errors=len(errors), first_error=(errors[0] if errors else ""), warnings=warn)
    finally:
        shutil.rmtree(work, ignore_errors=True)


def load_known() -> dict:
    return json.loads(KNOWN_BROKEN.read_text(encoding="utf-8")) if KNOWN_BROKEN.exists() else {}


def record_all(dest: Path, sty: Path, engine: str, jobs: int, only: str = "") -> dict:
    docs = [d for d in manifest() if not only or only in d.stem]
    names = [d.stem for d in docs]
    dup = {n for n in names if names.count(n) > 1}
    if dup:
        sys.exit(f"document stems must be unique, duplicated: {sorted(dup)}")
    if dest.exists() and not only:
        shutil.rmtree(dest)
    dest.mkdir(parents=True, exist_ok=True)
    status = {}
    with cf.ThreadPoolExecutor(max_workers=jobs) as ex:
        futs = {}
        for d in docs:
            od = dest / d.stem
            if od.exists():
                shutil.rmtree(od)
            futs[ex.submit(run_doc, d, sty, engine, od)] = d
        for f in cf.as_completed(futs):
            d = futs[f]
            st = f.result()
            st["source"] = str(d.relative_to(ROOT)).replace("\\", "/")
            if (dest / d.stem / "text.txt").exists():
                st["text_sha256"] = hashlib.sha256((dest / d.stem / "text.txt").read_bytes()).hexdigest()
            status[d.stem] = st
    if only and (dest / "status.json").exists():
        # partial re-recording (-k): merge into the existing status instead of replacing it
        previous = json.loads((dest / "status.json").read_text(encoding="utf-8"))["docs"]
        previous.update(status)
        status = previous
    status = dict(sorted(status.items()))
    meta = dict(engine=engine, dpi=DPI, source_date_epoch=EPOCH,
                tex=subprocess.run([engine, "--version"], capture_output=True, text=True).stdout.splitlines()[0])
    (dest / "status.json").write_text(json.dumps(dict(meta=meta, docs=status), indent=1, ensure_ascii=False), encoding="utf-8")
    return status


def img_diff(a: Path, b: Path) -> float:
    """Fraction of pixels differing by more than 24 grey levels (1.0 if sizes differ)."""
    ia, ib = Image.open(a).convert("L"), Image.open(b).convert("L")
    if ia.size != ib.size:
        return 1.0
    d = ImageChops.difference(ia, ib).point(lambda v: 255 if v > 24 else 0)
    bbox = d.getbbox()
    if bbox is None:
        return 0.0
    hist = d.histogram()
    return hist[255] / (ia.size[0] * ia.size[1])


def compare(cur: Path, gold: Path, img_tol: float) -> list[str]:
    """Return a list of human readable differences between two recording directories."""
    out = []
    cs = json.loads((cur / "status.json").read_text(encoding="utf-8"))["docs"]
    gs = json.loads((gold / "status.json").read_text(encoding="utf-8"))["docs"]
    for n in sorted(set(cs) | set(gs)):
        if n not in gs:
            out.append(f"{n}: new document not in golden (run 'record' deliberately)")
            continue
        if n not in cs:
            out.append(f"{n}: document missing in this run")
            continue
        c, g = cs[n], gs[n]
        for k in ("has_pdf", "pages", "n_errors", "rc"):
            if c[k] != g[k]:
                out.append(f"{n}: {k} changed {g[k]} -> {c[k]}")
        if c["warnings"] != g["warnings"]:
            out.append(f"{n}: fastgeo warnings changed ({len(g['warnings'])} -> {len(c['warnings'])})")
        if c.get("text_sha256") != g.get("text_sha256"):
            out.append(f"{n}: PDF text changed")
        if c["has_pdf"] and g["has_pdf"] and c["pages"] == g["pages"]:
            worst = 0.0
            where = 0
            for i in range(1, c["pages"] + 1):
                r = img_diff(cur / n / f"page-{i:03d}.png", gold / n / f"page-{i:03d}.png")
                if r > worst:
                    worst, where = r, i
            if worst > img_tol:
                out.append(f"{n}: page {where} raster differs in {worst * 100:.4f}% of pixels (tolerance {img_tol * 100:.4f}%)")
    return out


def check_manifest_vs_known(status: dict) -> list[str]:
    known = load_known()
    problems = []
    for n, st in status.items():
        broken = (not st["has_pdf"]) or st["n_errors"] > 0
        if broken and n not in known:
            problems.append(f"{n}: does not compile cleanly (errors={st['n_errors']}, pdf={st['has_pdf']}) "
                            f"and is not listed in qa/known_broken.json")
        if (not broken) and n in known:
            problems.append(f"{n}: listed in known_broken.json but now compiles cleanly -> remove it from the list")
    return problems


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["record", "check", "repeat"])
    ap.add_argument("--sty", default=str(ROOT / "src" / "fastgeo.sty"))
    ap.add_argument("--engine", default="pdflatex")
    ap.add_argument("-j", "--jobs", type=int, default=8)
    ap.add_argument("--img-tol", type=float, default=0.0, help="allowed fraction of differing pixels per page")
    ap.add_argument("-k", default="", help="only documents whose name contains this string")
    args = ap.parse_args()
    sty = Path(args.sty).resolve()
    t0 = time.perf_counter()
    if args.cmd == "record":
        st = record_all(GOLDEN, sty, args.engine, args.jobs, args.k)
        for p in check_manifest_vs_known(st):
            print("WARNING:", p)
        n_ok = sum(1 for s in st.values() if s["has_pdf"] and s["n_errors"] == 0)
        print(f"recorded {len(st)} documents ({n_ok} compile cleanly) in {time.perf_counter() - t0:.1f}s -> {GOLDEN}")
    elif args.cmd == "check":
        tmp = Path(tempfile.mkdtemp(prefix="fgcur_"))
        try:
            st = record_all(tmp, sty, args.engine, args.jobs, args.k)
            diffs = compare(tmp, GOLDEN, args.img_tol) if not args.k else \
                [d for d in compare(tmp, GOLDEN, args.img_tol) if any(d.startswith(n + ":") for n in st)]
            diffs += check_manifest_vs_known(st)
            for d in diffs:
                print("DIFF:", d)
            print(f"checked {len(st)} documents in {time.perf_counter() - t0:.1f}s: "
                  f"{'IDENTICAL to golden' if not diffs else str(len(diffs)) + ' difference(s)'}")
            sys.exit(1 if diffs else 0)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    else:  # repeat
        a, b = Path(tempfile.mkdtemp(prefix="fgrepA_")), Path(tempfile.mkdtemp(prefix="fgrepB_"))
        try:
            record_all(a, sty, args.engine, args.jobs, args.k)
            record_all(b, sty, args.engine, args.jobs, args.k)
            diffs = compare(a, b, 0.0)
            for d in diffs:
                print("NONDETERMINISTIC:", d)
            print(f"two independent recordings: {'IDENTICAL (deterministic)' if not diffs else str(len(diffs)) + ' difference(s)'}"
                  f" in {time.perf_counter() - t0:.1f}s")
            sys.exit(1 if diffs else 0)
        finally:
            shutil.rmtree(a, ignore_errors=True)
            shutil.rmtree(b, ignore_errors=True)


if __name__ == "__main__":
    main()
