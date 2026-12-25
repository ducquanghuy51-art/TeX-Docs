"""Oracle của RV (fastprob). Viết từ định nghĩa toán (luật T11)."""
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, list_val, rat_val  # noqa: E402

OBJECT = "RV"
COMMAND = "ProbSolveRV"
FIELDS = [
    "n",
    "x",
    "p",
    "cdf",
    "mean",
    "mean-square",
    "variance",
    "sd",
    "median",
    "modes",
]

_ITEM_RE = re.compile(r"^\s*([^/]+?)\s*/\s*(.+?)\s*$")
_DEC_RE = re.compile(r"^\s*([+\-]?)\s*(\d+)(?:[.,](\d+))?\s*$")
_RAT_RE = re.compile(
    r"^\s*([+\-]?)\s*(\d+)(?:[.,](\d+)|\s*/\s*([+\-]?\d+))?\s*$"
)
_INT_RE = re.compile(r"^\s*([+\-]?\d+)\s*$")


def _parse_dec(raw):
    if isinstance(raw, Fraction):
        return raw
    if isinstance(raw, int) and not isinstance(raw, bool):
        return Fraction(raw)
    if isinstance(raw, str):
        m = _DEC_RE.match(raw)
        if not m:
            raise Fail("bad-input")
        sign, int_part, dec_part = m.groups()
        num_str = sign + int_part + (dec_part or "")
        den = 10 ** len(dec_part or "")
        return Fraction(int(num_str), den)
    raise Fail("bad-input")


def _parse_rat(raw):
    if isinstance(raw, Fraction):
        return raw
    if isinstance(raw, int) and not isinstance(raw, bool):
        return Fraction(raw)
    if isinstance(raw, str):
        m = _RAT_RE.match(raw)
        if not m:
            raise Fail("bad-input")
        sign, int_part, dec_part, den_part = m.groups()
        num_str = sign + int_part + (dec_part or "")
        if den_part is not None:
            den = int(den_part)
            if den == 0:
                raise Fail("bad-input")
            return Fraction(int(num_str), den)
        den = 10 ** len(dec_part or "")
        return Fraction(int(num_str), den)
    raise Fail("bad-input")


def _parse_prob(raw):
    p = _parse_rat(raw)
    if p < 0 or p > 1:
        raise Fail("bad-input")
    return p


def _parse_dist(dist):
    if not isinstance(dist, str) or not dist.strip():
        raise Fail("bad-input")
    rows = []
    auto_idx = None
    total = Fraction(0)
    for chunk in dist.split(","):
        chunk = chunk.strip()
        if not chunk:
            continue
        m = _ITEM_RE.match(chunk)
        if not m:
            raise Fail("bad-input")
        x_val = _parse_dec(m.group(1))
        p_raw = m.group(2).strip()
        if p_raw == "auto":
            if auto_idx is not None:
                raise Fail("bad-input")
            auto_idx = len(rows)
            rows.append((x_val, None))
        else:
            p_val = _parse_prob(p_raw)
            rows.append((x_val, p_val))
            total += p_val
    if not rows:
        raise Fail("bad-input")
    if auto_idx is not None:
        rest = Fraction(1) - total
        if rest < 0 or rest > 1:
            raise Fail("bad-input")
        x_auto, _ = rows[auto_idx]
        rows[auto_idx] = (x_auto, rest)
    elif total != 1:
        raise Fail("bad-input")
    return rows


def _apply_linear(rows, linear):
    if not isinstance(linear, str) or not linear.strip():
        raise Fail("bad-input")
    parts = [p.strip() for p in linear.split(",")]
    if len(parts) != 2 or not parts[0] or not parts[1]:
        raise Fail("bad-input")
    a = _parse_rat(parts[0])
    b = _parse_rat(parts[1])
    if a == 0:
        return [(b, Fraction(1))]
    return [(a * xi + b, pi) for xi, pi in rows]


def _parse_sum_m(raw):
    if isinstance(raw, int) and not isinstance(raw, bool):
        m = raw
    elif isinstance(raw, Fraction) and raw.denominator == 1:
        m = raw.numerator
    elif isinstance(raw, str):
        match = _INT_RE.match(raw)
        if not match:
            raise Fail("bad-input")
        m = int(match.group(1))
    else:
        raise Fail("bad-input")
    if m < 1 or m > 50:
        raise Fail("bad-input")
    return m


def _compute_stats(rows):
    mean = sum((xi * pi for xi, pi in rows), Fraction(0))
    mean_sq = sum((xi * xi * pi for xi, pi in rows), Fraction(0))
    variance = mean_sq - mean * mean
    cdfs = []
    for xi, _ in rows:
        ci = sum((pj for xj, pj in rows if xj <= xi), Fraction(0))
        cdfs.append(ci)
    half = Fraction(1, 2)
    median = min(xi for (xi, _), ci in zip(rows, cdfs) if ci > half)
    max_p = max(pi for _, pi in rows)
    modes = [xi for xi, pi in rows if pi == max_p]
    return mean, mean_sq, variance, cdfs, median, modes


def solve(
    dist,
    var=None,
    linear=None,
    sum=None,
    markov_a=None,
    chebyshev_k=None,
    **extra,
):
    """Giải biến ngẫu nhiên rời rạc tổng quát."""
    rows = _parse_dist(dist)
    if linear is not None and str(linear).strip() != "":
        rows = _apply_linear(rows, str(linear))

    if markov_a is not None and str(markov_a).strip() != "":
        a = _parse_rat(markov_a)
        if a <= 0:
            raise Fail("bad-input")
        if any(xi < 0 and pi > 0 for xi, pi in rows):
            raise Fail("bad-input")

    mean, mean_sq, variance, cdfs, median, modes = _compute_stats(rows)

    if chebyshev_k is not None and str(chebyshev_k).strip() != "":
        k = _parse_rat(chebyshev_k)
        if k <= 0 or variance == 0:
            raise Fail("bad-input")

    if sum is not None and str(sum).strip() != "":
        m = _parse_sum_m(sum)
        mean = mean * m
        variance = variance * m
        mean_sq = variance + mean * mean

    sd = math.sqrt(float(variance))
    return {
        "n": str(len(rows)),
        "x": list_val([rat_val(xi) for xi, _ in rows]),
        "p": list_val([rat_val(pi) for _, pi in rows]),
        "cdf": list_val([rat_val(ci) for ci in cdfs]),
        "mean": rat_val(mean),
        "mean-square": rat_val(mean_sq),
        "variance": rat_val(variance),
        "sd": f"{sd:.12g}",
        "median": rat_val(median),
        "modes": list_val([rat_val(mi) for mi in modes]),
    }


def keys(inputs):
    """Chữ của các khóa nhập, như người dùng viết."""
    parts = [f"dist = {{{inputs['dist']}}}"]
    if inputs.get("var"):
        parts.append(f"var = {inputs['var']}")
    if inputs.get("linear"):
        parts.append(f"linear = {{{inputs['linear']}}}")
    if inputs.get("sum") is not None:
        parts.append(f"sum = {inputs['sum']}")
    if inputs.get("markov_a") is not None:
        parts.append(f"markov-a = {rat_val(inputs['markov_a'])}")
    if inputs.get("chebyshev_k") is not None:
        parts.append(f"chebyshev-k = {rat_val(inputs['chebyshev_k'])}")
    return ", ".join(parts)


EDGE = [
    {"dist": "0/1"},
    {"dist": "0/1/4, 1/1/2, 2/1/4"},
    {"dist": "1/1/4, 2/1/2, 3/auto"},
    {"dist": "-2/0.3, 0/0.4, 5/auto"},
    {"dist": "1/0.5, 2/0.5", "linear": "2, -1"},
    {"dist": "1/0.5, 2/0.5", "linear": "0, 7"},
    {"dist": "0/1/3, 1/2/3", "sum": 4},
    {"dist": "0/1/2, 2/1/2", "markov_a": Fraction(1)},
    {"dist": "0/1/2, 2/1/2", "chebyshev_k": Fraction(2)},
    {"dist": "1/0.4, 2/0.4, 3/0.2"},
    # Error cases
    {"dist": "1/0.5, 2/0.3"},
    {"dist": "1/auto, 2/auto"},
    {"dist": "1/0.6, 2/0.6, 3/auto"},
    {"dist": "-1/0.5, 2/0.5", "markov_a": Fraction(1)},
    {"dist": "5/1", "chebyshev_k": Fraction(2)},
    {"dist": "0/0.5, 1/0.5", "sum": 0},
    {"dist": "0/0.5, 1/0.5", "sum": 51},
    {"dist": "0/0.5, 1/0.5", "linear": "2"},
]

EXAMPLES = [
    (
        {"dist": "0/1/4, 1/1/2, 2/1/4"},
        {
            "n": "3",
            "x": "0, 1, 2",
            "p": "1/4, 1/2, 1/4",
            "cdf": "1/4, 3/4, 1",
            "mean": "1",
            "mean-square": "3/2",
            "variance": "1/2",
            "sd": f"{math.sqrt(0.5):.12g}",
            "median": "1",
            "modes": "1",
        },
    ),
    (
        {"dist": "1/1/4, 2/1/2, 3/auto"},
        {
            "n": "3",
            "x": "1, 2, 3",
            "p": "1/4, 1/2, 1/4",
            "cdf": "1/4, 3/4, 1",
            "mean": "2",
            "mean-square": "9/2",
            "variance": "1/2",
            "sd": f"{math.sqrt(0.5):.12g}",
            "median": "2",
            "modes": "2",
        },
    ),
    (
        {"dist": "1/0.5, 2/0.5", "linear": "0, 7"},
        {
            "n": "1",
            "x": "7",
            "p": "1",
            "cdf": "1",
            "mean": "7",
            "mean-square": "49",
            "variance": "0",
            "sd": "0",
            "median": "7",
            "modes": "7",
        },
    ),
    ({"dist": "1/0.5, 2/0.3"}, "bad-input"),
    ({"dist": "1/auto, 2/auto"}, "bad-input"),
    ({"dist": "-1/0.5, 2/0.5", "markov_a": Fraction(1)}, "bad-input"),
    ({"dist": "5/1", "chebyshev_k": Fraction(2)}, "bad-input"),
]


def _rand_dist(rng, allow_neg=True, use_auto=False):
    n = rng.randint(1, 5)
    lo = -10 if allow_neg else 0
    xs = sorted(rng.sample(range(lo, 15), n))
    if n == 1:
        return f"{xs[0]}/1"
    weights = [rng.randint(1, 6) for _ in range(n)]
    total = __builtins__["sum"](weights) if isinstance(__builtins__, dict) else __builtins__.sum(weights)
    parts = []
    for i, (xv, w) in enumerate(zip(xs, weights)):
        if use_auto and i == n - 1:
            parts.append(f"{xv}/auto")
        else:
            p = Fraction(w, total)
            parts.append(f"{xv}/{rat_val(p)}")
    return ", ".join(parts)


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        mode = rng.random()
        if mode < 0.45:
            out.append({"dist": _rand_dist(rng, use_auto=rng.random() < 0.4)})
        elif mode < 0.65:
            a = rat_val(Fraction(rng.randint(-4, 4), rng.randint(1, 3)))
            b = rat_val(Fraction(rng.randint(-5, 5), rng.randint(1, 3)))
            out.append({"dist": _rand_dist(rng), "linear": f"{a}, {b}"})
        elif mode < 0.80:
            out.append({"dist": _rand_dist(rng), "sum": rng.randint(1, 10)})
        elif mode < 0.90:
            a = Fraction(rng.randint(1, 10), rng.randint(1, 3))
            out.append({"dist": _rand_dist(rng, allow_neg=False), "markov_a": a})
        else:
            k = Fraction(rng.randint(1, 6), rng.randint(1, 2))
            d = _rand_dist(rng)
            out.append({"dist": d, "chebyshev_k": k})
    return out[:count]


if __name__ == "__main__":
    cli(sys.modules[__name__])
