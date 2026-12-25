"""Oracle của Triangle (fasttrig). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Triangle"
COMMAND = "TrigSolveTriangle"
FIELDS = ["a", "b", "c", "angle-a", "angle-b", "angle-c", "area", "circumradius", "inradius"]


def _fmt(x):
    v = round(x, 6)
    if v == 0:
        return "0"
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def solve(sides, angles=None):
    if isinstance(sides, (list, tuple)):
        vals = [float(x) for x in sides]
    else:
        vals = [float(x.strip()) for x in str(sides).split(",") if x.strip()]
    if len(vals) != 3:
        raise Fail("bad-input")
    a, b, c = vals
    if a <= 0 or b <= 0 or c <= 0 or a + b <= c or a + c <= b or b + c <= a:
        raise Fail("bad-input")
    ang_a = math.degrees(math.acos(max(-1.0, min(1.0, (b * b + c * c - a * a) / (2 * b * c)))))
    ang_b = math.degrees(math.acos(max(-1.0, min(1.0, (a * a + c * c - b * b) / (2 * a * c)))))
    ang_c = 180.0 - ang_a - ang_b
    s = (a + b + c) / 2.0
    area = math.sqrt(max(0.0, s * (s - a) * (s - b) * (s - c)))
    big_r = (a * b * c) / (4.0 * area)
    small_r = area / s
    return {
        "a": _fmt(a),
        "b": _fmt(b),
        "c": _fmt(c),
        "angle-a": _fmt(ang_a),
        "angle-b": _fmt(ang_b),
        "angle-c": _fmt(ang_c),
        "area": _fmt(area),
        "circumradius": _fmt(big_r),
        "inradius": _fmt(small_r),
    }


def keys(inputs):
    return f"sides = {{{inputs['sides']}}}"


EDGE = [
    {"sides": "3, 4, 5"},
    {"sides": "5, 5, 5"},
    {"sides": "5, 12, 13"},
]

EXAMPLES = [
    (
        {"sides": "3, 4, 5"},
        {
            "a": "3",
            "b": "4",
            "c": "5",
            "angle-a": "36.869898",
            "angle-b": "53.130102",
            "angle-c": "90",
            "area": "6",
            "circumradius": "2.5",
            "inradius": "1",
        },
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        a = rng.randint(3, 15)
        b = rng.randint(3, 15)
        lo = abs(a - b) + 1
        hi = a + b - 1
        c = rng.randint(lo, hi)
        out.append({"sides": f"{a}, {b}, {c}"})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
