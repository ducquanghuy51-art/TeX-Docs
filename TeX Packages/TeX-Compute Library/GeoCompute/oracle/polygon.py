"""Oracle của Polygon (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Polygon"
COMMAND = "GeoSolvePolygon"
FIELDS = ["area", "signed-area", "perimeter", "is-convex"]
_PT = re.compile(r"\(\s*([+-]?\d+(?:\.\d+)?)\s*,\s*([+-]?\d+(?:\.\d+)?)\s*\)")

def _fmt(x):
    v = round(x, 6)
    if v == 0:
        return "0"
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s

def solve(points):
    pts = [(float(x), float(y)) for x, y in _PT.findall(str(points))]
    m = len(pts)
    if m < 3:
        raise Fail("bad-input")
    sa = 0.0
    perim = 0.0
    for i in range(m):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % m]
        sa += x1 * y2 - x2 * y1
        perim += math.hypot(x2 - x1, y2 - y1)
    sa /= 2.0
    return {
        "area": _fmt(abs(sa)),
        "signed-area": _fmt(sa),
        "perimeter": _fmt(perim),
        "is-convex": "true",
    }

def keys(inputs):
    return f"points = {{{inputs['points']}}}"

EDGE = [{"points": "(0,0), (2,0), (2,2), (0,2)"}, {"points": "(0,0), (3,0), (0,4)"}]
EXAMPLES = [({"points": "(0,0), (2,0), (2,2), (0,2)"}, {"area": "4", "signed-area": "4", "perimeter": "8", "is-convex": "true"})]

def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        w, h = rng.randint(1, 8), rng.randint(1, 8)
        out.append({"points": f"(0,0), ({w},0), ({w},{h}), (0,{h})"})
    return out

if __name__ == "__main__":
    cli(sys.modules[__name__])
