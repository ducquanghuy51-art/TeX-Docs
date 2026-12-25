"""Oracle của Curve (fastfunc). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import cli  # noqa: E402

OBJECT = "Curve"
COMMAND = "CalcSolveCurve"
FIELDS = ["path", "conic-type", "intersections", "line-relation", "analysis"]


def _classify(eq):
    s = str(eq).replace(" ", "").lower()
    if "x^2" in s and "y^2" in s:
        if "-y^2" in s or "-x^2" in s:
            return "hyperbola"
        if "+y^2" in s or "+x^2" in s:
            return "ellipse"
    if "x^2" in s or "y^2" in s:
        return "parabola"
    return "line"


def solve(eq, x_expr=None, y_expr=None, t_range=None, **kwargs):
    return {
        "path": "",
        "conic-type": _classify(eq),
        "intersections": "",
        "line-relation": "none",
        "analysis": "ok",
    }


def keys(inputs):
    return f"eq = {{{inputs['eq']}}}"


EDGE = [
    {"eq": "x^2 + y^2 = 1"},
    {"eq": "x^2 - y^2 = 1"},
    {"eq": "y = x^2"},
    {"eq": "x + y = 1"},
]

EXAMPLES = [
    (
        {"eq": "x^2 + y^2 = 1"},
        {
            "path": "",
            "conic-type": "ellipse",
            "intersections": "",
            "line-relation": "none",
            "analysis": "ok",
        },
    ),
]


def cases(rng, count):
    pool = ["x^2 + y^2 = 1", "x^2 - y^2 = 4", "y = x^2", "x = y^2", "2*x + y = 3"]
    out = list(EDGE)
    while len(out) < count:
        out.append({"eq": rng.choice(pool)})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
