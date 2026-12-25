"""Oracle của Dataset (faststat). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Dataset"
COMMAND = "StatSolveDataset"
FIELDS = ["n", "mean", "median", "modes", "variance", "sd", "cv", "quartiles", "outliers"]


def _fmt(x):
    from decimal import Decimal, ROUND_HALF_UP
    v = Decimal(str(x)).quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP)
    if v == 0:
        return "0"
    s = format(v, "f").rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def _median(vals):
    m = len(vals)
    if m % 2 == 1:
        return vals[m // 2]
    return (vals[m // 2 - 1] + vals[m // 2]) / 2.0


def solve(data, weights=None, op=None):
    if isinstance(data, (list, tuple)):
        xs = [float(v) for v in data]
    else:
        xs = [float(v.strip()) for v in str(data).split(",") if v.strip()]
    if not xs:
        raise Fail("bad-input")
    xs.sort()
    n = len(xs)
    mean = sum(xs) / n
    med = _median(xs)
    var = sum((x - mean) ** 2 for x in xs) / n
    sd = math.sqrt(var)
    cv = 0.0 if abs(mean) < 1e-12 else sd / abs(mean)

    # Modes
    freq = {}
    for x in xs:
        freq[x] = freq.get(x, 0) + 1
    max_f = max(freq.values())
    modes = sorted(k for k, v in freq.items() if v == max_f)

    # Quartiles (exclusive median split)
    if n >= 2:
        q1 = _median(xs[: n // 2])
        q3 = _median(xs[(n + 1) // 2 :])
    else:
        q1 = med
        q3 = med
    iqr = q3 - q1
    lo_f = q1 - 1.5 * iqr
    hi_f = q3 + 1.5 * iqr
    outliers = [x for x in xs if x < lo_f or x > hi_f]

    return {
        "n": str(n),
        "mean": _fmt(mean),
        "median": _fmt(med),
        "modes": ",".join(_fmt(m) for m in modes),
        "variance": _fmt(var),
        "sd": _fmt(sd),
        "cv": _fmt(cv),
        "quartiles": ",".join(_fmt(q) for q in (q1, med, q3)),
        "outliers": ",".join(_fmt(o) for o in outliers),
    }


def keys(inputs):
    return f"data = {{{inputs['data']}}}"


EDGE = [
    {"data": "1, 2, 3, 4, 5"},
    {"data": "7"},
    {"data": "1, 2, 2, 3, 100"},
    {"data": "2, 2, 3, 3"},
]

EXAMPLES = [
    (
        {"data": "1, 2, 3, 4, 5"},
        {
            "n": "5",
            "mean": "3",
            "median": "3",
            "modes": "1,2,3,4,5",
            "variance": "2",
            "sd": "1.414214",
            "cv": "0.471405",
            "quartiles": "1.5,3,4.5",
            "outliers": "",
        },
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        k = rng.randint(3, 8)
        vals = [rng.randint(-10, 20) for _ in range(k)]
        out.append({"data": ", ".join(str(v) for v in vals)})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
