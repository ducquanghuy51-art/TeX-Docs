"""Image and text comparison of the shipped documents against the ORIGINAL package (phase 10, task 10.2).

qa/golden/ holds, for every document, the text and a 60 dpi grey raster of every page.  The golden data recorded at the first
commit (phase 0, before any change of the package) is the output of the original fastgeo; the data in the working tree is the
output of the release candidate.  This script compares the two and lists, per document, whether the text changed, whether the
number of pages changed and how many pixels of each page differ.

    python qa/release_diff.py [--base 84a7c78] [--text-diff DOC]

--text-diff DOC prints the changed lines of the text of one document (words that differ, not layout).
"""
from __future__ import annotations
import argparse
import difflib
import io
import json
import re
import subprocess
import sys
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GOLD = ROOT / "qa" / "golden"


def base_files(rev: str) -> dict:
    """{path-inside-qa/golden: bytes} of the golden data at the revision."""
    out = subprocess.run(["git", "archive", rev, "qa/golden"], cwd=ROOT, capture_output=True)
    if out.returncode != 0:
        sys.exit("git archive failed: " + out.stderr.decode(errors="replace"))
    files = {}
    with tarfile.open(fileobj=io.BytesIO(out.stdout)) as tf:
        for m in tf.getmembers():
            if m.isfile():
                files[m.name[len("qa/golden/"):]] = tf.extractfile(m).read()
    return files


def pixel_diff(a: bytes, b: bytes) -> float:
    from PIL import Image, ImageChops
    ia, ib = Image.open(io.BytesIO(a)).convert("L"), Image.open(io.BytesIO(b)).convert("L")
    if ia.size != ib.size:
        return 1.0
    d = ImageChops.difference(ia, ib).point(lambda v: 255 if v else 0)
    return sum(1 for v in d.getdata() if v) / (ia.size[0] * ia.size[1])


def words(text: str) -> list[str]:
    text = text.replace("\x0c", " ")
    return re.sub(r"\s+", " ", text).strip().split(" ")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="84a7c78")
    ap.add_argument("--text-diff")
    ap.add_argument("--json")
    args = ap.parse_args()
    base = base_files(args.base)
    docs = sorted({k.split("/")[0] for k in base if "/" in k})
    if args.text_diff:
        d = args.text_diff
        a = words(base[d + "/text.txt"].decode("utf-8", "replace"))
        b = words((GOLD / d / "text.txt").read_text(encoding="utf-8", errors="replace"))
        sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op != "equal":
                print("%-8s %-60s -> %s" % (op, " ".join(a[i1:i2])[:60], " ".join(b[j1:j2])[:80]))
        return 0
    status_old = json.loads(base["status.json"].decode("utf-8"))["docs"]
    status_new = json.loads((GOLD / "status.json").read_text(encoding="utf-8"))["docs"]
    rows = []
    for d in docs:
        if d not in status_new:
            continue
        pages_old, pages_new = len([k for k in base if k.startswith(d + "/page-")]), len(list((GOLD / d).glob("page-*.png")))
        same_text = words(base[d + "/text.txt"].decode("utf-8", "replace")) == words(
            (GOLD / d / "text.txt").read_text(encoding="utf-8", errors="replace"))
        worst, nd = 0.0, 0
        for p in range(1, min(pages_old, pages_new) + 1):
            name = "page-%03d.png" % p
            frac = pixel_diff(base[d + "/" + name], (GOLD / d / name).read_bytes())
            worst = max(worst, frac)
            nd += frac > 0
        rows.append(dict(doc=d, pages_old=pages_old, pages_new=pages_new, same_text=same_text, pages_differing=nd, worst_pixels=worst,
                         warn_old=len(status_old[d].get("warnings", [])), warn_new=len(status_new[d].get("warnings", [])),
                         err_old=status_old[d].get("n_errors", 0), err_new=status_new[d].get("n_errors", 0)))
    rows.sort(key=lambda r: (r["same_text"] and r["pages_differing"] == 0, r["doc"]))
    print("%-34s %5s %5s %-5s %-9s %-8s %-9s %-9s" % ("document", "pg(0)", "pg(n)", "text", "pg diff", "worst px", "warn 0>n", "err 0>n"))
    for r in rows:
        print("%-34s %5d %5d %-5s %-9d %7.2f%% %4d>%-4d %4d>%-4d" % (
            r["doc"], r["pages_old"], r["pages_new"], "same" if r["same_text"] else "DIFF", r["pages_differing"], 100 * r["worst_pixels"],
            r["warn_old"], r["warn_new"], r["err_old"], r["err_new"]))
    n_same = sum(1 for r in rows if r["same_text"] and r["pages_differing"] == 0)
    print("\n%d documents compared with the output of %s: %d identical (text and pixels), %d changed" % (len(rows), args.base, n_same, len(rows) - n_same))
    if args.json:
        Path(args.json).write_text(json.dumps(rows, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
