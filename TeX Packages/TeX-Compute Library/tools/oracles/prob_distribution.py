"""ProbSolveDistribution: the tables of TeX against Python (plan-008, step 8d).

Defines cases(rng, count) in the form of fastprob.py. The exact laws are
checked with Fraction and math.comb, the Poisson law with Decimal rounded to
eight decimals; the cases where the 16 digits of TeX could round the other
way (a value within 1e-12 of a tie) are dropped."""
import math
from decimal import Decimal, getcontext, ROUND_HALF_EVEN
from fractions import Fraction

getcontext().prec = 60


def pair(value):
    return f"{{{value.numerator}}}{{{value.denominator}}}"


def exact_table(kind, par):
    """List of (k, pmf) over the support of the law."""
    if kind == "binomial":
        n, p = par
        return [(k, math.comb(n, k) * p ** k * (1 - p) ** (n - k)) for k in range(n + 1)]
    if kind == "hypergeom":
        pop, suc, draw = par
        lo, hi = max(0, draw - pop + suc), min(draw, suc)
        return [(k, Fraction(math.comb(suc, k) * math.comb(pop - suc, draw - k),
                             math.comb(pop, draw))) for k in range(lo, hi + 1)]
    p, last = par
    return [(k, p * (1 - p) ** (k - 1)) for k in range(1, last + 1)]


def geo_value(p, k):
    return p * (1 - p) ** (k - 1)


def exact_cases(rng, i, kind):
    if kind == "binomial":
        par = (rng.randint(1, 12), Fraction(rng.randint(0, 9), 9) if rng.random() < .5
               else Fraction(rng.randint(0, 6), 7))
        define = f"kind=binomial, n={par[0]}, p={par[1].numerator}/{par[1].denominator}"
    elif kind == "hypergeom":
        pop = rng.randint(1, 30)
        par = (pop, rng.randint(0, pop), rng.randint(0, min(pop, 10)))
        define = f"kind=hypergeom, pop={par[0]}, success={par[1]}, draw={par[2]}"
    else:
        p = Fraction(rng.randint(1, 5), rng.randint(5, 7))
        par = (p, rng.randint(1, 8))
        define = f"kind=geometric, p={p.numerator}/{p.denominator}, max-k={par[1]}"
    table = exact_table(kind, par)
    ks = [k for k, _ in table]
    if kind == "geometric":
        top = rng.randint(0, 12)
    else:
        top = rng.randint(0, ks[-1] + 2)
    at = f", at={top}"
    setup = f"\\ProbDefineDistribution{{id=ed{i}, {define}}}\\ProbSolveDistribution{{id=ed{i}{at}}}"
    items = {f"pmf.{k}": pair(v) for k, v in table}
    cum = Fraction(0)
    pmf_at = Fraction(0)
    cdf_at = Fraction(0)
    for k, v in table:
        cum += v
        items[f"cdf.{k}"] = pair(cum)
    if kind == "geometric":
        pmf_at = geo_value(par[0], top) if top >= 1 else Fraction(0)
        cdf_at = 1 - (1 - par[0]) ** top
    else:
        pmf_at = dict(table).get(top, Fraction(0))
        cdf_at = sum((v for k, v in table if k <= top), Fraction(0))
    if kind == "geometric":
        mean, var = 1 / par[0], (1 - par[0]) / par[0] ** 2
    else:
        mean = sum(k * v for k, v in table)
        var = sum(k * k * v for k, v in table) - mean ** 2
    best = max(v for _, v in table)
    items["mode"] = ",".join(str(k) for k, v in table if v == best)
    items["median"] = str(next((k for k, v in table if sum(w for j, w in table if j <= k) >= Fraction(1, 2)), ""))
    items["mean"], items["variance"] = pair(mean), pair(var)
    items["pmf_at"], items["cdf_at"], items["sf_at"] = pair(pmf_at), pair(cdf_at), pair(1 - cdf_at)
    items["mass"] = pair(cum)
    if kind == "geometric":
        items["tail"] = pair(1 - cum)
    items["support"] = ",".join(str(k) for k in ks)
    return once([(setup, f"\\tc_store_item:nn {{ed{i}}} {{{name}}}", want) for name, want in items.items()])


def once(rows):
    """The setup is run before the first value only."""
    return [rows[0]] + [("", code, want) for _, code, want in rows[1:]]


def fmt(x):
    """Decimal rounded to 8 places, written like fp_to_decimal."""
    text = format(x.quantize(Decimal("1e-8"), rounding=ROUND_HALF_EVEN), "f")
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return text


def safe(x):
    """False if x is within 1e-12 of a tie of the 8th decimal."""
    scaled = x * Decimal(10) ** 8
    return abs(abs(scaled - scaled.to_integral_value(rounding="ROUND_FLOOR")) - Decimal("0.5")) > Decimal("1e-4")


def poisson_cases(rng, i):
    lam = Fraction(rng.randint(1, 40), rng.choice([1, 2, 4, 5, 10]))
    last = rng.randint(1, 12)
    top = rng.randint(0, 15)
    x = Decimal(lam.numerator) / Decimal(lam.denominator)
    pmf = []
    cur = (-x).exp()
    for k in range(max(last, top) + 1):
        pmf.append(cur)
        cur = cur * x / (k + 1)
    cum, items = Decimal(0), {}
    for k in range(last + 1):
        cum += pmf[k]
        items[f"pmf.{k}"], items[f"cdf.{k}"] = pmf[k], cum
    items["mass"], items["tail"] = cum, 1 - cum
    items["mean"] = items["variance"] = x
    items["pmf_at"] = pmf[top]
    items["cdf_at"] = sum(pmf[:top + 1])
    items["sf_at"] = 1 - items["cdf_at"]
    if not all(safe(v) for v in items.values()):
        return []
    setup = (f"\\ProbDefineDistribution{{id=pd{i}, kind=poisson, lambda={lam.numerator}/{lam.denominator}, "
             f"max-k={last}}}\\ProbSolveDistribution{{id=pd{i}, at={top}}}")
    out = [(setup, f"\\tc_store_item:nn {{pd{i}}} {{{name}}}", fmt(v)) for name, v in items.items()]
    median = next((k for k in range(last + 1) if sum(pmf[:k + 1]) >= Decimal("0.5")), "")
    out.append((setup, f"\\tc_store_item:nn {{pd{i}}} {{median}}", str(median)))
    return once(out)


def cases(rng, count):
    result = []
    for i in range(max(count // 20, 6)):
        result += exact_cases(rng, i, ("binomial", "hypergeom", "geometric")[i % 3])
        result += poisson_cases(rng, i)
    return result
