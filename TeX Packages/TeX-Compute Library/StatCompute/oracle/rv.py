"""Oracle của RV (faststat). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "RV"
COMMAND = "StatSolveRV"
FIELDS = ["mean", "variance", "sd", "cdf", "query-prob"]


def _fmt(x):
    from decimal import Decimal, ROUND_HALF_UP
    v = Decimal(str(x)).quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP)
    if v == 0:
        return "0"
    s = format(v, "f").rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def solve(kind, x_vals=None, y_vals=None, n=None, prob=None, **kwargs):
    k = str(kind).strip().lower()
    if k != "binomial":
        raise Fail("bad-input")
    nn = int(str(n).strip()) if n is not None else 1
    p = float(str(prob).strip()) if prob is not None else 0.5
    if nn < 1 or p < 0 or p > 1:
        raise Fail("bad-input")
    mean = nn * p
    var = nn * p * (1.0 - p)
    sd = math.sqrt(var)
    cdf = []
    acc = 0.0
    for i in range(nn + 1):
        pmf = math.comb(nn, i) * (p ** i) * ((1.0 - p) ** (nn - i))
        acc += pmf
        cdf.append(_fmt(min(1.0, acc)))
    return {
        "mean": _fmt(mean),
        "variance": _fmt(var),
        "sd": _fmt(sd),
        "cdf": ",".join(cdf),
        "query-prob": "0",
    }


def keys(inputs):
    return f"kind = {inputs['kind']}, n = {inputs['n']}, prob = {inputs['prob']}"


EDGE = [
    {"kind": "binomial", "n": "5", "prob": "0.5"},
    {"kind": "binomial", "n": "1", "prob": "0.3"},
    {"kind": "binomial", "n": "4", "prob": "0"},
    {"kind": "binomial", "n": "4", "prob": "1"},
]

EXAMPLES = [
    (
        {"kind": "binomial", "n": "5", "prob": "0.5"},
        {
            "mean": "2.5",
            "variance": "1.25",
            "sd": "1.118034",
            "cdf": "0.03125,0.1875,0.5,0.8125,0.96875,1",
            "query-prob": "0",
        },
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        nn = rng.randint(1, 8)
        p = round(rng.randint(1, 9) / 10.0, 2)
        out.append({"kind": "binomial", "n": str(nn), "prob": str(p)})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
