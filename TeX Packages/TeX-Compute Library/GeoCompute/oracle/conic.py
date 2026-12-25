"""Oracle của Conic (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Conic"
COMMAND = "GeoSolveConic"
FIELDS = ["eccentricity", "foci", "area", "arc-length"]

def _fmt(x):
    v = round(x, 6)
    if v == 0:
        return "0"
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s

def solve(center=None, geo_params=None, **kwargs):
    if geo_params is None:
        geo_params = kwargs.get("geo-params", "3, 2")
    ps = [float(v.strip()) for v in str(geo_params).split(",") if v.strip()]
    if len(ps) < 2 or ps[0] <= 0 or ps[1] <= 0:
        raise Fail("bad-input")
    a, b = max(ps[0], ps[1]), min(ps[0], ps[1])
    c = math.sqrt(max(0.0, a * a - b * b))
    e = c / a
    area = math.pi * a * b
    return {
        "eccentricity": _fmt(e),
        "foci": f"({_fmt(-c)},0),({_fmt(c)},0)",
        "area": _fmt(area),
        "arc-length": "0",
    }

def keys(inputs):
    return f"center = {{{inputs['center']}}}, geo-params = {{{inputs['geo-params']}}}"

EDGE = [{"center": "(0, 0)", "geo-params": "5, 3"}, {"center": "(0, 0)", "geo-params": "4, 4"}]
EXAMPLES = [({"center": "(0, 0)", "geo-params": "5, 3"}, {"eccentricity": "0.8", "foci": "(-4,0),(4,0)", "area": "47.12389", "arc-length": "0"})]

def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        a = rng.randint(2, 10)
        b = rng.randint(1, a)
        out.append({"center": "(0, 0)", "geo-params": f"{a}, {b}"})
    return out

if __name__ == "__main__":
    cli(sys.modules[__name__])
