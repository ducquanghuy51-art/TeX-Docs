"""Oracle của ODE (fastfunc). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "ODE"
COMMAND = "CalcSolveODE"
FIELDS = ["points", "final-value", "status"]

_PT_RE = re.compile(r"\(\s*([+-]?\d+(?:\.\d+)?)\s*,\s*([+-]?\d+(?:\.\d+)?)\s*\)")


def _fmt(x):
    v = round(x, 6)
    if v == 0:
        return "0"
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def _rhs(eq, x, y):
    s = str(eq).split("=")[-1].strip()
    ns = {"x": x, "y": y, "sin": math.sin, "cos": math.cos, "exp": math.exp, "__builtins__": {}}
    try:
        return float(eval(s.replace("^", "**"), ns, {}))
    except Exception as exc:
        raise Fail("bad-input") from exc


def solve(eq, init_point=None, lower_bound=None, upper_bound=None, step_size=None, **kwargs):
    if init_point is None:
        init_point = kwargs.get("init-point", "(0, 1)")
    if lower_bound is None:
        lower_bound = kwargs.get("lower-bound", 0)
    if upper_bound is None:
        upper_bound = kwargs.get("upper-bound", 1)
    if step_size is None:
        step_size = kwargs.get("step-size", 0.1)
    m = _PT_RE.match(str(init_point).strip())
    if not m:
        raise Fail("bad-input")
    x = float(m.group(1))
    y = float(m.group(2))
    xb = float(str(upper_bound).strip())
    h = float(str(step_size).strip())
    if h <= 0 or xb < x:
        raise Fail("bad-input")
    steps = max(0, int(round((xb - x) / h)))
    pts = [f"({_fmt(x)},{_fmt(y)})"]
    for _ in range(steps):
        k1 = _rhs(eq, x, y)
        k2 = _rhs(eq, x + h / 2.0, y + h * k1 / 2.0)
        k3 = _rhs(eq, x + h / 2.0, y + h * k2 / 2.0)
        k4 = _rhs(eq, x + h, y + h * k3)
        y = y + (h / 6.0) * (k1 + 2 * k2 + 2 * k3 + k4)
        x = x + h
        pts.append(f"({_fmt(x)},{_fmt(y)})")
    return {
        "points": ",".join(pts),
        "final-value": _fmt(y),
        "status": "ok",
    }


def keys(inputs):
    parts = [f"eq = {{{inputs['eq']}}}"]
    for k in ("init-point", "lower-bound", "upper-bound", "step-size"):
        if inputs.get(k) is not None:
            v = inputs[k]
            parts.append(f"{k} = {{{v}}}" if k == "init-point" else f"{k} = {v}")
    return ", ".join(parts)


EDGE = [
    {"eq": "y' = y", "init-point": "(0, 1)", "lower-bound": "0", "upper-bound": "1", "step-size": "0.5"},
    {"eq": "y' = x", "init-point": "(0, 0)", "lower-bound": "0", "upper-bound": "1", "step-size": "0.5"},
]

EXAMPLES = [
    (
        {"eq": "y' = y", "init-point": "(0, 1)", "lower-bound": "0", "upper-bound": "1", "step-size": "0.5"},
        {
            "points": "(0,1),(0.5,1.648438),(1,2.717346)",
            "final-value": "2.717346",
            "status": "ok",
        },
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        a = rng.randint(-1, 2)
        b = rng.randint(-1, 1)
        rhs = f"{a}*x + {b}*y".replace("+ -", "- ")
        y0 = rng.randint(0, 3)
        out.append({"eq": f"y' = {rhs}", "init-point": f"(0, {y0})", "lower-bound": "0", "upper-bound": "1", "step-size": "0.5"})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
