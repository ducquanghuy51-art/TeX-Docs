"""Check the numbers typed in the prose of the IMO examples (phase 6 of fix_example_evaluation_03).

The examples give coordinates such as  $O(0.1000, -0.0816)$  and radii such as  $R \approx 4.3384$  in running text.  Those numbers are
typed, so this script compares each of them with the independent construction of qa/imo_oracle.py, to the number of decimals typed.
Points are checked by name (NAMES of cases_imo); a number after \approx must be a distance between two points of the construction, a scalar of the oracle or listed in PROSE_EXTRA; everything inside Verbatim environments and comments is ignored.

    python qa/imo_prose_check.py            print every mismatch (exit 1 if there is one)
    python qa/imo_prose_check.py --check    the same, silent when everything agrees
"""
from __future__ import annotations
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import imo_oracle as I          # noqa: E402
import cases_imo as C           # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
BS = chr(92)
POINT = re.compile(r"\$\s*(" + re.escape(BS) + r"?[A-Za-z]+(?:_\{?[A-Za-z0-9]+\}?)?'?)\s*\(\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)\s*\)\s*\$")
APPROX = re.compile(re.escape(BS) + r"approx\s*(-?\d+\.\d+)")


def prose_lines(text: str):
    verb = False
    for n, line in enumerate(text.splitlines(), 1):
        if BS + "begin{Verbatim" in line or BS + "begin{lstlisting" in line:
            verb = True
        if not verb and not line.lstrip().startswith("%"):
            yield n, line.split("%")[0] if "%" in line and BS + "%" not in line else line
        if BS + "end{Verbatim" in line or BS + "end{lstlisting" in line:
            verb = False


def decimals(s: str) -> int:
    return len(s.split(".")[1]) if "." in s else 0


def check_year(y: int):
    vals = C.YEARS_VALUES[y]
    names = C.NAMES.get(y, {})
    path = next((ROOT / "examples").glob(f"example-*_imo-{y}-geometry/imo_{y}_geometry.tex"))
    problems, checked = [], 0
    pts = sorted({k[:-2] for k in vals if k.endswith("_x")})
    cands = {abs(v) for k, v in vals.items() if not k.endswith(("_x", "_y"))}
    cands |= {((vals[a + "_x"] - vals[b + "_x"]) ** 2 + (vals[a + "_y"] - vals[b + "_y"]) ** 2) ** 0.5 for a in pts for b in pts if a < b}
    cands |= set(C.PROSE_EXTRA.get(y, ()))
    for n, line in prose_lines(path.read_text(encoding="utf-8")):
        for m in POINT.finditer(line):
            tex, xs, ys = m.groups()
            obj = names.get(tex, tex)
            if obj + "_x" not in vals:
                continue
            checked += 1
            for val, typed in ((vals[obj + "_x"], xs), (vals[obj + "_y"], ys)):
                tol = 1.01 * 10 ** -decimals(typed) + 1e-9
                if abs(val - float(typed)) > tol:
                    problems.append(f"imo_{y} line {n}: ${tex}(...)$ typed {typed}, the construction gives {val:.6f}")
        for m in APPROX.finditer(line):
            typed = m.group(1)
            checked += 1
            tol = 1.01 * 10 ** -decimals(typed) + 1e-9
            if not any(abs(c - float(typed)) <= tol for c in cands):
                problems.append(f"imo_{y} line {n}: approx {typed} is not a distance, a scalar or an extra quantity of the construction")
    return checked, problems


def main():
    bad, total = [], 0
    for y in sorted(I.YEARS):
        c, p = check_year(y)
        total += c
        bad += p
    if bad:
        print("\n".join(bad))
        print(f"{len(bad)} typed number(s) disagree with the construction ({total} checked)")
        return 1
    if "--check" not in sys.argv:
        print(f"IMO examples: {total} typed coordinates and radii agree with the independent construction")
    return 0


if __name__ == "__main__":
    sys.exit(main())
