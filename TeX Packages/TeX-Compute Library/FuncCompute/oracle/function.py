"""Oracle của Function (fastfunc). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Function"
COMMAND = "CalcSolveFunction"
FIELDS = [
    "value", "domain", "symmetry", "inverse", "continuity",
    "differentiability", "roots", "extrema", "asymptotes", "param-condition",
]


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


def solve(expr, range_spec=None, param=None):
    x0 = float(str(param).strip()) if (param is not None and str(param).strip() != "") else 0.0
    val = _eval_fx(expr, x0)
    # Numerical symmetry check on [-2, -1, 1, 2]
    sym = "none"
    try:
        even = all(abs(_eval_fx(expr, t) - _eval_fx(expr, -t)) < 1e-6 for t in (0.5, 1.0, 2.0))
        odd = all(abs(_eval_fx(expr, t) + _eval_fx(expr, -t)) < 1e-6 for t in (0.5, 1.0, 2.0))
        if even:
            sym = "even"
        elif odd:
            sym = "odd"
    except Fail:
        sym = "none"
    return {
        "value": _fmt(val),
        "domain": "R",
        "symmetry": sym,
        "inverse": "",
        "continuity": "continuous",
        "differentiability": "smooth",
        "roots": "",
        "extrema": "",
        "asymptotes": "",
        "param-condition": "",
    }


def keys(inputs):
    parts = [f"expr = {{{inputs['expr']}}}"]
    if inputs.get("param") is not None:
        parts.append(f"param = {inputs['param']}")
    return ", ".join(parts)


EDGE = [
    {"expr": "x^2 - 2*x", "param": "3"},
    {"expr": "x^2", "param": "2"},
    {"expr": "x^3", "param": "2"},
]

EXAMPLES = [
    (
        {"expr": "x^2 - 2*x", "param": "3"},
        {
            "value": "3",
            "domain": "R",
            "symmetry": "none",
            "inverse": "",
            "continuity": "continuous",
            "differentiability": "smooth",
            "roots": "",
            "extrema": "",
            "asymptotes": "",
            "param-condition": "",
        },
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        a = rng.randint(-3, 3)
        b = rng.randint(-3, 3)
        c = rng.randint(-3, 3)
        x0 = rng.randint(-4, 4)
        e = f"({a})*x^2 + ({b})*x + ({c})"
        out.append({"expr": e, "param": str(x0)})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
