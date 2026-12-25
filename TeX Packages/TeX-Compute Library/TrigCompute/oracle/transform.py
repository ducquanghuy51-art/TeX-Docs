"""Oracle của Transform (fasttrig). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import cli  # noqa: E402

OBJECT = "Transform"
COMMAND = "TrigSolveTransform"
FIELDS = ["result", "is-valid"]

_IDENTITIES = {
    "sin(x)^2+cos(x)^2": "1",
    "cos(x)^2+sin(x)^2": "1",
    "1-sin(x)^2": "cos(x)^2",
    "1-cos(x)^2": "sin(x)^2",
    "1+tan(x)^2": "sec(x)^2",
    "1+cot(x)^2": "csc(x)^2",
    "2*sin(x)*cos(x)": "sin(2*x)",
    "cos(x)^2-sin(x)^2": "cos(2*x)",
    "sin(x)/cos(x)": "tan(x)",
    "cos(x)/sin(x)": "cot(x)",
}


def solve(expr, op="simplify"):
    key = str(expr).replace(" ", "").lower()
    if key in _IDENTITIES:
        return {"result": _IDENTITIES[key], "is-valid": "true"}
    return {"result": str(expr).strip(), "is-valid": "false"}


def keys(inputs):
    parts = [f"expr = {{{inputs['expr']}}}"]
    if inputs.get("op"):
        parts.append(f"op = {inputs['op']}")
    return ", ".join(parts)


EDGE = [
    {"expr": "sin(x)^2 + cos(x)^2", "op": "simplify"},
    {"expr": "1 - sin(x)^2", "op": "simplify"},
    {"expr": "2*sin(x)*cos(x)", "op": "simplify"},
    {"expr": "sin(x)", "op": "simplify"},
]

EXAMPLES = [
    (
        {"expr": "sin(x)^2 + cos(x)^2", "op": "simplify"},
        {"result": "1", "is-valid": "true"},
    ),
]


def cases(rng, count):
    items = list(_IDENTITIES.keys()) + ["sin(x)", "cos(x)", "tan(x)"]
    out = list(EDGE)
    while len(out) < count:
        out.append({"expr": rng.choice(items), "op": "simplify"})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
