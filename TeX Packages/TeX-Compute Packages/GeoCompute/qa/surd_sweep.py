"""Recall / false-positive sweep of the surd recogniser (phase 8).

Builds one document with many values, compiles it, and compares what \\GeoGet{format=surd} prints with the text the
recogniser is specified to print for the same (a, b, n, d).

    python qa/surd_sweep.py [--engine pdflatex] [--cases 400] [--seed 1]

Output: recall of (a + b sqrt(n)) / d forms, of sqrt(m) +- sqrt(k) forms, and the number of random decimals that were
(wrongly) turned into a surd or a fraction.  Exit status 1 if any specified form is not recognised.
"""
from __future__ import annotations
import argparse, math, random, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NS = [2, 3, 5, 6, 7, 10, 11, 13, 14, 15, 17, 19, 21, 22, 23, 26, 29, 30, 33, 34, 35, 37, 41]


def quad_text(a, b, n, d):
    num = "" if a == 0 else str(a)
    if b < 0:
        num += "-"
    elif num:
        num += "+"
    if abs(b) != 1:
        num += str(abs(b))
    num += r"\sqrt {%d}" % n
    return num if d == 1 else r"\frac {%s}{%d}" % (num, d)


def nested_text(m, k, plus):
    return r"\sqrt {%d}+\sqrt {%d}" % (m, k) if plus else r"\sqrt {%d}-\sqrt {%d}" % (m, k)


def make_cases(count, seed):
    rnd = random.Random(seed)
    cases = []
    while len(cases) < count:
        n = rnd.choice(NS)
        d = rnd.randint(1, 12)
        b = rnd.choice([-1, 1]) * rnd.randint(1, max(1, int(20 / math.sqrt(n))))
        a = rnd.randint(-15, 15)
        if a == 0 or math.gcd(math.gcd(abs(a), abs(b)), d) != 1:
            continue
        x = (a + b * math.sqrt(n)) / d
        if abs(x) < 1e-3 or abs(x) > 5000:
            continue
        # not already a rational or c sqrt(n)/d (a != 0 and n is not a square, so neither)
        cases.append(("quad", "%d%+d*sqrt(%d))/%d" % (a, b, n, d), (a, b, n, d)))
    expr = []
    for key, e, p in cases:
        expr.append((key, "(" + e, quad_text(*p)))
    nested = []
    for m in range(3, 30):
        for k in range(2, m):
            if int(math.isqrt(m)) ** 2 == m or int(math.isqrt(k)) ** 2 == k:
                continue
            # x^2 = m + k +- 2 sqrt(m k) must be a + b sqrt(n) with n in the table and |b| sqrt(n) <= 20
            sq = 1
            for t in range(int(math.isqrt(m * k)), 0, -1):
                if (m * k) % (t * t) == 0:
                    sq = t
                    break
            n = m * k // (sq * sq)
            if n in NS and 2 * sq * math.sqrt(n) <= 20:
                nested.append((m, k))
    rnd.shuffle(nested)
    for m, k in nested[:max(20, count // 8)]:
        plus = rnd.random() < 0.5
        e = "sqrt(%d)%ssqrt(%d)" % (m, "+" if plus else "-", k)
        # sqrt(m) - sqrt(k) with m > k is positive
        expr.append(("nested", e, nested_text(m, k, plus)))
    return expr


def random_decimals(count, seed):
    rnd = random.Random(seed + 1000)
    out = []
    for _ in range(count):
        digits = rnd.choice([5, 7, 9, 12])
        out.append("%.*f" % (digits, rnd.uniform(-30, 30)))
    return out


DOC = r"""\documentclass{article}
\usepackage{fastgeo}
\ExplSyntaxOn
\NewDocumentCommand \QS { m m }
  {
    \GeoPoint{ id = qs_pt, pos = { #2 , 0 } }
    \GeoGet{ id = qs_pt.x, format = surd, precision = 4, into = \qsres }
    \typeout { SW: #1 = \detokenize \expandafter { \qsres } }
  }
\ExplSyntaxOff
\begin{document}
%s
\end{document}
"""


def compile_doc(body, engine, sty=None):
    work = Path(tempfile.mkdtemp(prefix="fgsw_"))
    try:
        shutil.copy(sty or ROOT / "fastgeo.sty", work / "fastgeo.sty")
        (work / "sweep.tex").write_text(DOC % body, encoding="utf-8")
        t = time.time()
        subprocess.run([engine, "-interaction=nonstopmode", "-halt-on-error", "sweep.tex"], cwd=work,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=3000)
        secs = time.time() - t
        log = (work / "sweep.log").read_text(encoding="utf-8", errors="replace")
        # a long \typeout line is wrapped at 79 characters by TeX: join the continuation lines
        log = re.sub(r"\n(?=[^\n]{0,79}\n)", "\n", log)
        res = {}
        for m in re.finditer(r"SW:(\w+)=(.*?)(?=\nSW:|\n\n|\Z)", log, re.S):
            res[m.group(1)] = m.group(2).split("(./sweep")[0].replace("\n", "")
        return res, secs, log.count("\n!")
    finally:
        shutil.rmtree(work, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--engine", default="pdflatex")
    ap.add_argument("--cases", type=int, default=400)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--sty", default=None, help="package file to test (default: fastgeo.sty)")
    args = ap.parse_args()
    cases = make_cases(args.cases, args.seed)
    decs = random_decimals(args.cases, args.seed)
    lines = []
    for i, (kind, e, want) in enumerate(cases):
        lines.append(r"\QS{c%d}{%s}" % (i, e))
    for i, e in enumerate(decs):
        lines.append(r"\QS{r%d}{%s}" % (i, e))
    res, secs, nerr = compile_doc("\n".join(lines), args.engine, args.sty)
    bad = {"quad": [], "nested": []}
    tot = {"quad": 0, "nested": 0}
    for i, (kind, e, want) in enumerate(cases):
        tot[kind] += 1
        got = res.get("c%d" % i)
        if got != want:
            bad[kind].append((e, want, got))
    fp = [(decs[i], res.get("r%d" % i)) for i in range(len(decs)) if not re.fullmatch(r"-?\d+\.\d+", res.get("r%d" % i, ""))]
    print("engine %s: %d values compiled in %.1f s (%d TeX errors)" % (args.engine, len(lines), secs, nerr))
    for kind in ("quad", "nested"):
        print("%-7s recognised %d / %d" % (kind, tot[kind] - len(bad[kind]), tot[kind]))
        for e, want, got in bad[kind][:10]:
            print("   MISS %-28s want %-34s got %s" % (e, want, got))
    print("random decimals turned into a surd or fraction: %d / %d" % (len(fp), len(decs)))
    for d, g in fp[:10]:
        print("   FALSE", d, g)
    return 1 if (bad["quad"] or bad["nested"]) else 0


if __name__ == "__main__":
    sys.exit(main())
