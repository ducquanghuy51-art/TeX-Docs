"""Oracle của Distribution (fastprob). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, list_val, rat_text, rat_val  # noqa: E402

OBJECT = "Distribution"
COMMAND = "ProbSolveDistribution"
FIELDS = [
    "support",
    "pmf",
    "cdf",
    "mass",
    "tail",
    "mean",
    "variance",
    "median",
    "mode",
    "pmf-at",
    "cdf-at",
    "sf-at",
]

VALID_KINDS = ("binomial", "hypergeom", "geometric", "poisson")
POISSON_SCALE = 10**8


def _as_int(val, lo=None, hi=None, required=True):
    if val is None or isinstance(val, bool):
        if not required and val is None:
            return None
        raise Fail("missing-key" if val is None else "bad-input")
    if isinstance(val, Fraction):
        if val.denominator != 1:
            raise Fail("bad-input")
        n = val.numerator
    elif isinstance(val, int):
        n = val
    else:
        text = str(val).strip()
        if not text:
            if not required:
                return None
            raise Fail("missing-key")
        try:
            n = int(text)
        except ValueError as exc:
            raise Fail("bad-input") from exc
    if lo is not None and n < lo:
        raise Fail("bad-input")
    if hi is not None and n > hi:
        raise Fail("bad-input")
    return n


def _as_rat(val, lo=None, hi=None, strict_lo=False):
    if val is None or isinstance(val, bool):
        raise Fail("missing-key" if val is None else "bad-input")
    if isinstance(val, Fraction):
        r = val
    elif isinstance(val, int):
        r = Fraction(val, 1)
    else:
        text = str(val).strip().replace(",", ".")
        if not text:
            raise Fail("missing-key")
        try:
            r = Fraction(text)
        except (ValueError, ZeroDivisionError) as exc:
            raise Fail("bad-input") from exc
    if lo is not None:
        if strict_lo and r <= lo:
            raise Fail("bad-input")
        if not strict_lo and r < lo:
            raise Fail("bad-input")
    if hi is not None and r > hi:
        raise Fail("bad-input")
    return r


def _poisson_p0(lam):
    val = float(lam)
    return Fraction(int(round(math.exp(-val) * POISSON_SCALE)), POISSON_SCALE)


def _table_binomial(n, p):
    q = Fraction(1) - p
    support = list(range(0, n + 1))
    pmf = [Fraction(math.comb(n, k)) * (p**k) * (q ** (n - k)) for k in support]
    mean = n * p
    variance = n * p * q
    return support, pmf, mean, variance


def _table_hypergeom(pop, success, draw):
    lo = max(0, draw - (pop - success))
    hi = min(draw, success)
    denom = math.comb(pop, draw)
    support = list(range(lo, hi + 1))
    pmf = [
        Fraction(math.comb(success, k) * math.comb(pop - success, draw - k), denom)
        for k in support
    ]
    mean = Fraction(draw * success, pop)
    if pop <= 1:
        variance = Fraction(0)
    else:
        variance = Fraction(
            draw * success * (pop - success) * (pop - draw),
            pop * pop * (pop - 1),
        )
    return support, pmf, mean, variance


def _table_geometric(p, max_k):
    q = Fraction(1) - p
    support = list(range(1, max_k + 1))
    pmf = []
    curr = p
    for _ in support:
        pmf.append(curr)
        curr *= q
    mean = Fraction(1) / p
    variance = q / (p * p)
    return support, pmf, mean, variance


def _table_poisson(lam, max_k):
    support = list(range(0, max_k + 1))
    pmf = []
    curr = _poisson_p0(lam)
    for k in support:
        if k > 0:
            curr = curr * lam / k
        pmf.append(curr)
    return support, pmf, lam, lam


def _at_metrics(kind, params, at_val):
    if at_val is None:
        return Fraction(0), Fraction(0), Fraction(1)
    if kind == "binomial":
        n, p = params
        q = Fraction(1) - p
        if at_val > n:
            return Fraction(0), Fraction(1), Fraction(0)
        pmf_at = Fraction(math.comb(n, at_val)) * (p**at_val) * (q ** (n - at_val))
        cdf_at = sum(
            (Fraction(math.comb(n, k)) * (p**k) * (q ** (n - k)) for k in range(0, at_val + 1)),
            Fraction(0),
        )
        return pmf_at, cdf_at, Fraction(1) - cdf_at
    if kind == "hypergeom":
        pop, success, draw = params
        lo = max(0, draw - (pop - success))
        hi = min(draw, success)
        if at_val < lo:
            return Fraction(0), Fraction(0), Fraction(1)
        if at_val > hi:
            return Fraction(0), Fraction(1), Fraction(0)
        denom = math.comb(pop, draw)
        pmf_at = Fraction(
            math.comb(success, at_val) * math.comb(pop - success, draw - at_val),
            denom,
        )
        cdf_at = sum(
            (
                Fraction(math.comb(success, k) * math.comb(pop - success, draw - k), denom)
                for k in range(lo, at_val + 1)
            ),
            Fraction(0),
        )
        return pmf_at, cdf_at, Fraction(1) - cdf_at
    if kind == "geometric":
        (p,) = params
        q = Fraction(1) - p
        if at_val < 1:
            return Fraction(0), Fraction(0), Fraction(1)
        pmf_at = (q ** (at_val - 1)) * p
        cdf_at = Fraction(1) - (q**at_val)
        return pmf_at, cdf_at, Fraction(1) - cdf_at
    (lam,) = params
    curr = _poisson_p0(lam)
    cdf_at = curr
    for k in range(1, at_val + 1):
        curr = curr * lam / k
        cdf_at += curr
    if cdf_at > 1:
        cdf_at = Fraction(1)
    return curr, cdf_at, Fraction(1) - cdf_at


def solve(
    kind,
    n=None,
    p=None,
    pop=None,
    success=None,
    draw=None,
    **kwargs,
):
    lam = kwargs.get("lambda")
    max_k_raw = kwargs.get("max-k", kwargs.get("max_k"))
    at_raw = kwargs.get("at")

    kind_s = str(kind).strip() if kind is not None else ""
    if kind_s not in VALID_KINDS:
        raise Fail("bad-input")

    if kind_s == "binomial":
        nv = _as_int(n, lo=1, hi=200)
        pv = _as_rat(p, lo=Fraction(0), hi=Fraction(1))
        support, pmf, mean, variance = _table_binomial(nv, pv)
        params = (nv, pv)
        at_hi = None
    elif kind_s == "hypergeom":
        N = _as_int(pop, lo=1, hi=99999)
        K = _as_int(success, lo=0, hi=N)
        dr = _as_int(draw, lo=0, hi=N)
        support, pmf, mean, variance = _table_hypergeom(N, K, dr)
        params = (N, K, dr)
        at_hi = None
    elif kind_s == "geometric":
        pv = _as_rat(p, lo=Fraction(0), hi=Fraction(1), strict_lo=True)
        mk = 10 if max_k_raw is None else _as_int(max_k_raw, lo=1, hi=200)
        support, pmf, mean, variance = _table_geometric(pv, mk)
        params = (pv,)
        at_hi = 200
    else:
        lv = _as_rat(lam, lo=Fraction(0), strict_lo=True)
        mk = 12 if max_k_raw is None else _as_int(max_k_raw, lo=0, hi=200)
        support, pmf, mean, variance = _table_poisson(lv, mk)
        params = (lv,)
        at_hi = 200

    at_val = None if at_raw is None else _as_int(at_raw, lo=0, hi=at_hi)

    cdf = []
    acc = Fraction(0)
    median = Fraction(support[-1])
    found_median = False
    mode_k = support[0]
    mode_p = pmf[0]
    for k, pk in zip(support, pmf):
        acc += pk
        cdf.append(acc)
        if not found_median and acc >= Fraction(1, 2):
            median = Fraction(k)
            found_median = True
        if pk > mode_p:
            mode_p = pk
            mode_k = k

    mass = acc
    tail = Fraction(0) if mass >= 1 else Fraction(1) - mass
    pmf_at, cdf_at, sf_at = _at_metrics(kind_s, params, at_val)

    return {
        "support": list_val(support),
        "pmf": list_val(rat_val(x) for x in pmf),
        "cdf": list_val(rat_val(x) for x in cdf),
        "mass": rat_val(mass),
        "tail": rat_val(tail),
        "mean": rat_val(mean),
        "variance": rat_val(variance),
        "median": rat_val(median),
        "mode": str(mode_k),
        "pmf-at": rat_val(pmf_at),
        "cdf-at": rat_val(cdf_at),
        "sf-at": rat_val(sf_at),
    }


def keys(inputs):
    """Chữ của các khóa nhập, như người dùng viết."""
    parts = [f"kind = {inputs['kind']}"]
    for k, v in inputs.items():
        if k == "kind" or v is None:
            continue
        if isinstance(v, Fraction):
            parts.append(f"{k} = {rat_text(v)}")
        else:
            parts.append(f"{k} = {v}")
    return ", ".join(parts)


# Ca biên: luôn chạy, trước ca ngẫu nhiên.
EDGE = [
    {"kind": "binomial", "n": 1, "p": Fraction(0), "at": 0},
    {"kind": "binomial", "n": 1, "p": Fraction(1), "at": 1},
    {"kind": "binomial", "n": 4, "p": Fraction(1, 2), "at": 2},
    {"kind": "binomial", "n": 3, "p": Fraction(1, 3), "at": 5},
    {"kind": "hypergeom", "pop": 5, "success": 0, "draw": 2, "at": 0},
    {"kind": "hypergeom", "pop": 5, "success": 5, "draw": 5, "at": 5},
    {"kind": "hypergeom", "pop": 10, "success": 4, "draw": 3, "at": 2},
    {"kind": "hypergeom", "pop": 1, "success": 1, "draw": 0, "at": 0},
    {"kind": "geometric", "p": Fraction(1), "max-k": 3, "at": 1},
    {"kind": "geometric", "p": Fraction(1, 2), "max-k": 5, "at": 0},
    {"kind": "geometric", "p": Fraction(1, 3), "max-k": 4, "at": 3},
    {"kind": "poisson", "lambda": Fraction(1), "max-k": 4, "at": 2},
    {"kind": "poisson", "lambda": Fraction(2), "max-k": 0, "at": 0},
    # Error cases
    {"kind": "unknown"},
    {"kind": "binomial", "n": 0, "p": Fraction(1, 2)},
    {"kind": "binomial", "n": 4, "p": Fraction(3, 2)},
    {"kind": "hypergeom", "pop": 5, "success": 6, "draw": 2},
    {"kind": "geometric", "p": Fraction(0), "max-k": 3},
    {"kind": "poisson", "lambda": Fraction(0), "max-k": 3},
    {"kind": "binomial", "n": 4, "p": Fraction(1, 2), "at": -1},
]

# Ví dụ tính tay: --self-test so solve() với chúng.
EXAMPLES = [
    (
        {"kind": "binomial", "n": 2, "p": Fraction(1, 2), "at": 1},
        {
            "support": "0, 1, 2",
            "pmf": "1/4, 1/2, 1/4",
            "cdf": "1/4, 3/4, 1",
            "mass": "1",
            "tail": "0",
            "mean": "1",
            "variance": "1/2",
            "median": "1",
            "mode": "1",
            "pmf-at": "1/2",
            "cdf-at": "3/4",
            "sf-at": "1/4",
        },
    ),
    (
        {"kind": "hypergeom", "pop": 4, "success": 2, "draw": 2, "at": 1},
        {
            "support": "0, 1, 2",
            "pmf": "1/6, 2/3, 1/6",
            "cdf": "1/6, 5/6, 1",
            "mass": "1",
            "tail": "0",
            "mean": "1",
            "variance": "1/3",
            "median": "1",
            "mode": "1",
            "pmf-at": "2/3",
            "cdf-at": "5/6",
            "sf-at": "1/6",
        },
    ),
    (
        {"kind": "geometric", "p": Fraction(1, 2), "max-k": 3, "at": 2},
        {
            "support": "1, 2, 3",
            "pmf": "1/2, 1/4, 1/8",
            "cdf": "1/2, 3/4, 7/8",
            "mass": "7/8",
            "tail": "1/8",
            "mean": "2",
            "variance": "2",
            "median": "1",
            "mode": "1",
            "pmf-at": "1/4",
            "cdf-at": "3/4",
            "sf-at": "1/4",
        },
    ),
    ({"kind": "geometric", "p": Fraction(0)}, "bad-input"),
    ({"kind": "hypergeom", "pop": 5, "success": 2, "draw": 8}, "bad-input"),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        kind = rng.choice(VALID_KINDS)
        if kind == "binomial":
            n = rng.randint(1, 10)
            den = rng.randint(1, 6)
            num = rng.randint(0, den)
            ca = {"kind": "binomial", "n": n, "p": Fraction(num, den)}
            if rng.random() < 0.7:
                ca["at"] = rng.randint(0, n + 2)
        elif kind == "hypergeom":
            pop = rng.randint(1, 15)
            success = rng.randint(0, pop)
            draw = rng.randint(0, pop)
            ca = {"kind": "hypergeom", "pop": pop, "success": success, "draw": draw}
            if rng.random() < 0.7:
                ca["at"] = rng.randint(0, draw + 1)
        elif kind == "geometric":
            den = rng.randint(1, 6)
            num = rng.randint(1, den)
            mk = rng.randint(1, 8)
            ca = {"kind": "geometric", "p": Fraction(num, den), "max-k": mk}
            if rng.random() < 0.7:
                ca["at"] = rng.randint(0, mk + 3)
        else:
            den = rng.randint(1, 4)
            num = rng.randint(1, 4 * den)
            mk = rng.randint(0, 8)
            ca = {"kind": "poisson", "lambda": Fraction(num, den), "max-k": mk}
            if rng.random() < 0.7:
                ca["at"] = rng.randint(0, mk + 3)
        out.append(ca)
    return out[:count]


if __name__ == "__main__":
    cli(sys.modules[__name__])
