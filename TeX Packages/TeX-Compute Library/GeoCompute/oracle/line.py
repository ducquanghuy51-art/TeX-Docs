"""Oracle của Line (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Line"
COMMAND = "GeoSolveLine"
FIELDS = ["a", "b", "c", "slope", "length", "angle"]
_PT = re.compile(r"\(\s*([+-]?\d+(?:\.\d+)?)\s*,\s*([+-]?\d+(?:\.\d+)?)\s*\)")

def _fmt(x):
    v = round(x, 6)
    if v == 0:
        return "0"
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s

def solve(points=None, eq=None):
    pts = [(float(x), float(y)) for x, y in _PT.findall(str(points or ""))]
    if len(pts) < 2:
        raise Fail("bad-input")
    (x1, y1), (x2, y2) = pts[0], pts[1]
    dx, dy = x2 - x1, y2 - y1
    a, b = dy, -dx
    c = -(a * x1 + b * y1)
    length = math.hypot(dx, dy)
    slope = 0.0 if abs(dx) < 1e-12 else dy / dx
    angle = math.degrees(math.atan2(dy, dx))
    return {
        "a": _fmt(a), "b": _fmt(b), "c": _fmt(c),
        "slope": _fmt(slope), "length": _fmt(length), "angle": _fmt(angle),
    }

def keys(inputs):
    return f"points = {{{inputs['points']}}}"

EDGE = [{"points": "(0,0), (3,4)"}, {"points": "(1,1), (4,1)"}, {"points": "(2,0), (2,5)"}]
EXAMPLES = [({"points": "(0,0), (3,4)"}, {"a": "4", "b": "-3", "c": "0", "slope": "1.333333", "length": "5", "angle": "53.130102"})]

def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        x1, y1 = rng.randint(-6, 6), rng.randint(-6, 6)
        x2, y2 = rng.randint(-6, 6), rng.randint(-6, 6)
        if x1 != x2 or y1 != y2:
            out.append({"points": f"({x1},{y1}), ({x2},{y2})"})
    return out

if __name__ == "__main__":
    cli(sys.modules[__name__])
