"""Oracle của Contingency (faststat). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Contingency"
COMMAND = "StatSolveContingency"
FIELDS = ["total", "row-totals", "col-totals", "mean-x", "mean-y", "sd-x", "sd-y", "corr", "slope", "intercept"]


def _fmt(x):
    from decimal import Decimal, ROUND_HALF_UP
    v = Decimal(str(x)).quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP)
    if v == 0:
        return "0"
    s = format(v, "f").rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def _parse_floats(raw):
    if isinstance(raw, (list, tuple)):
        return [float(x) for x in raw]
    return [float(x.strip()) for x in str(raw).split(",") if x.strip()]


def solve(x_vals=None, y_vals=None, counts=None, **kwargs):
    if x_vals is None:
        x_vals = kwargs.get("x-vals")
    if y_vals is None:
        y_vals = kwargs.get("y-vals")
    xs = _parse_floats(x_vals) if x_vals is not None else []
    ys = _parse_floats(y_vals) if y_vals is not None else []
    if not xs or len(xs) != len(ys):
        raise Fail("bad-input")
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sdx = math.sqrt(sxx / n)
    sdy = math.sqrt(syy / n)
    denom = math.sqrt(sxx * syy)
    corr = 0.0 if denom < 1e-12 else sxy / denom
    slope = 0.0 if sxx < 1e-12 else sxy / sxx
    intercept = my - slope * mx
    return {
        "total": str(n),
        "row-totals": "",
        "col-totals": "",
        "mean-x": _fmt(mx),
        "mean-y": _fmt(my),
        "sd-x": _fmt(sdx),
        "sd-y": _fmt(sdy),
        "corr": _fmt(corr),
        "slope": _fmt(slope),
        "intercept": _fmt(intercept),
    }


def keys(inputs):
    return f"x-vals = {{{inputs['x-vals']}}}, y-vals = {{{inputs['y-vals']}}}"


EDGE = [
    {"x-vals": "1, 2, 3", "y-vals": "2, 4, 5"},
    {"x-vals": "1, 2, 3, 4", "y-vals": "2, 4, 6, 8"},
    {"x-vals": "1, 2, 3, 4", "y-vals": "8, 6, 4, 2"},
]

EXAMPLES = [
    (
        {"x-vals": "1, 2, 3", "y-vals": "2, 4, 5"},
        {
            "total": "3",
            "row-totals": "",
            "col-totals": "",
            "mean-x": "2",
            "mean-y": "3.666667",
            "sd-x": "0.816497",
            "sd-y": "1.247219",
            "corr": "0.981981",
            "slope": "1.5",
            "intercept": "0.666667",
        },
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        k = rng.randint(3, 7)
        xs = [rng.randint(-5, 10) for _ in range(k)]
        ys = [rng.randint(-5, 10) for _ in range(k)]
        out.append({"x-vals": ", ".join(map(str, xs)), "y-vals": ", ".join(map(str, ys))})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
