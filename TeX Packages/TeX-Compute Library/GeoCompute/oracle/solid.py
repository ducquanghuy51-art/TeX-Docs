"""Oracle của Solid (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Solid"
COMMAND = "GeoSolveSolid"
FIELDS = ["volume", "surface-area"]

def _fmt(x):
    v = round(x, 6)
    if v == 0:
        return "0"
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s

def solve(center_3d=None, radius=None, **kwargs):
    r = float(str(radius).strip()) if radius is not None else 1.0
    if r < 0:
        raise Fail("bad-input")
    vol = (4.0 / 3.0) * math.pi * (r ** 3)
    sa = 4.0 * math.pi * (r ** 2)
    return {"volume": _fmt(vol), "surface-area": _fmt(sa)}

def keys(inputs):
    return f"center-3d = {{{inputs['center-3d']}}}, radius = {inputs['radius']}"

EDGE = [{"center-3d": "0, 0, 0", "radius": "3"}, {"center-3d": "0, 0, 0", "radius": "0"}]
EXAMPLES = [({"center-3d": "0, 0, 0", "radius": "3"}, {"volume": "113.097336", "surface-area": "113.097336"})]

def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        out.append({"center-3d": "0, 0, 0", "radius": str(rng.randint(1, 10))})
    return out

if __name__ == "__main__":
    cli(sys.modules[__name__])
