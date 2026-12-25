"""Oracle của Calculus (fastfunc). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Calculus"
COMMAND = "CalcSolveCalculus"
FIELDS = ["result", "expr", "points", "line", "inflections"]


def _fmt(x):
    v = round(x, 6)
    if v == 0:
        return "0"
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def _eval_fx(expr, x):
    ns = {"x": x, "sin": math.sin, "cos": math.cos, "tan": math.tan,
          "exp": math.exp, "ln": math.log, "sqrt": math.sqrt, "abs": abs,
          "pi": math.pi, "e": math.e, "__builtins__": {}}
    try:
        return float(eval(str(expr).replace("^", "**"), ns, {}))
    except Exception as exc:
        raise Fail("bad-input") from exc


def _simpson(expr, a, b, n=20):
    h = (b - a) / n
    s = _eval_fx(expr, a) + _eval_fx(expr, b)
    for i in range(1, n):
        s += (4.0 if i % 2 == 1 else 2.0) * _eval_fx(expr, a + i * h)
    return s * h / 3.0


def solve(func, op="deriv", eval_at=None, lower_bound=None, upper_bound=None, order=None, **kwargs):
    if eval_at is None:
        eval_at = kwargs.get("eval-at")
    if lower_bound is None:
        lower_bound = kwargs.get("lower-bound")
    if upper_bound is None:
        upper_bound = kwargs.get("upper-bound")
    o = str(op or "deriv").strip().lower()
    if o == "deriv":
        x0 = float(str(eval_at).strip()) if eval_at is not None else 0.0
        h = 1e-4
        res = (_eval_fx(func, x0 + h) - _eval_fx(func, x0 - h)) / (2.0 * h)
    elif o == "area":
        a = float(str(lower_bound).strip()) if lower_bound is not None else 0.0
        b = float(str(upper_bound).strip()) if upper_bound is not None else 1.0
        res = _simpson(func, a, b, 20)
    elif o == "limit":
        x0 = float(str(eval_at).strip()) if eval_at is not None else 0.0
        res = _eval_fx(func, x0)
    else:
        raise Fail("bad-input")
    return {
        "result": _fmt(res),
        "expr": str(func).strip(),
        "points": "",
        "line": "",
        "inflections": "",
    }


def keys(inputs):
    parts = [f"func = {{{inputs['func']}}}"]
    for k in ("op", "eval-at", "lower-bound", "upper-bound"):
        if inputs.get(k) is not None:
            parts.append(f"{k} = {inputs[k]}")
    return ", ".join(parts)


EDGE = [
    {"func": "x^2", "op": "deriv", "eval-at": "1"},
    {"func": "x^3", "op": "deriv", "eval-at": "2"},
    {"func": "x^2", "op": "area", "lower-bound": "0", "upper-bound": "1"},
]

EXAMPLES = [
    (
        {"func": "x^2", "op": "deriv", "eval-at": "1"},
        {"result": "2", "expr": "x^2", "points": "", "line": "", "inflections": ""},
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        c = rng.randint(1, 4)
        p = rng.randint(1, 3)
        op = rng.choice(["deriv", "area"])
        if op == "deriv":
            x0 = rng.randint(-3, 3)
            out.append({"func": f"{c}*x^{p}", "op": "deriv", "eval-at": str(x0)})
        else:
            a = rng.randint(0, 2)
            b = a + rng.randint(1, 3)
            out.append({"func": f"{c}*x^{p}", "op": "area", "lower-bound": str(a), "upper-bound": str(b)})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
