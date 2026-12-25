"""Oracle của Circle (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Circle"
COMMAND = "GeoSolveCircle"
FIELDS = ["center", "radius", "area", "circumference", "power"]
_PT = re.compile(r"\(\s*([+-]?\d+(?:\.\d+)?)\s*,\s*([+-]?\d+(?:\.\d+)?)\s*\)")

def _fmt(x):
    v = round(x, 6)
    if v == 0:
        return "0"
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s

def solve(center=None, radius=None, points=None):
    m = _PT.match(str(center or "(0,0)").strip())
    if not m:
        raise Fail("bad-input")
    cx, cy = float(m.group(1)), float(m.group(2))
    r = float(str(radius).strip()) if radius is not None else 1.0
    if r < 0:
        raise Fail("bad-input")
    area = math.pi * r * r
    circ = 2.0 * math.pi * r
    power = cx * cx + cy * cy - r * r
    return {
        "center": f"({_fmt(cx)},{_fmt(cy)})",
        "radius": _fmt(r),
        "area": _fmt(area),
        "circumference": _fmt(circ),
        "power": _fmt(power),
    }

def keys(inputs):
    return f"center = {{{inputs['center']}}}, radius = {inputs['radius']}"

EDGE = [{"center": "(0, 0)", "radius": "5"}, {"center": "(3, 4)", "radius": "5"}]
EXAMPLES = [({"center": "(0, 0)", "radius": "5"}, {"center": "(0,0)", "radius": "5", "area": "78.539816", "circumference": "31.415927", "power": "-25"})]

def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        cx, cy = rng.randint(-6, 6), rng.randint(-6, 6)
        r = rng.randint(1, 10)
        out.append({"center": f"({cx}, {cy})", "radius": str(r)})
    return out

if __name__ == "__main__":
    cli(sys.modules[__name__])
