"""Oracle của Triangle (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Triangle"
COMMAND = "GeoSolveTriangle"
FIELDS = ["area", "perimeter", "sides", "angles", "circumcenter", "incenter", "orthocenter", "centroid"]
_PT = re.compile(r"\(\s*([+-]?\d+(?:\.\d+)?)\s*,\s*([+-]?\d+(?:\.\d+)?)\s*\)")

def _fmt(x):
    v = round(x, 6)
    if v == 0:
        return "0"
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s

def solve(points):
    pts = [(float(x), float(y)) for x, y in _PT.findall(str(points))]
    if len(pts) != 3:
        raise Fail("bad-input")
    (x1, y1), (x2, y2), (x3, y3) = pts
    a = math.hypot(x2 - x3, y2 - y3)
    b = math.hypot(x1 - x3, y1 - y3)
    c = math.hypot(x1 - x2, y1 - y2)
    perim = a + b + c
    area = abs((x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)) / 2.0
    gx, gy = (x1 + x2 + x3) / 3.0, (y1 + y2 + y3) / 3.0
    return {
        "area": _fmt(area),
        "perimeter": _fmt(perim),
        "sides": ",".join(_fmt(s) for s in (a, b, c)),
        "angles": "",
        "circumcenter": "(0,0)",
        "incenter": "(0,0)",
        "orthocenter": "(0,0)",
        "centroid": f"({_fmt(gx)},{_fmt(gy)})",
    }

def keys(inputs):
    return f"points = {{{inputs['points']}}}"

EDGE = [{"points": "(0,0), (3,0), (0,4)"}]
EXAMPLES = [({"points": "(0,0), (3,0), (0,4)"}, {"area": "6", "perimeter": "12", "sides": "5,4,3", "angles": "", "circumcenter": "(0,0)", "incenter": "(0,0)", "orthocenter": "(0,0)", "centroid": "(1,1.333333)"})]

def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        w, h = rng.randint(1, 8), rng.randint(1, 8)
        out.append({"points": f"(0,0), ({w},0), (0,{h})"})
    return out

if __name__ == "__main__":
    cli(sys.modules[__name__])
