"""Oracle của Transform (fastgeo). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Transform"
COMMAND = "GeoSolveTransform"
FIELDS = ["image", "matrix"]
_PT = re.compile(r"\(\s*([+-]?\d+(?:\.\d+)?)\s*,\s*([+-]?\d+(?:\.\d+)?)\s*\)")

def _fmt(x):
    v = round(x, 6)
    if v == 0:
        return "0"
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s

def solve(target_obj=None, geo_params=None, center=None, **kwargs):
    if target_obj is None:
        target_obj = kwargs.get("target-obj")
    if geo_params is None:
        geo_params = kwargs.get("geo-params", "0, 0")
    m = _PT.match(str(target_obj or "").strip())
    if not m:
        raise Fail("bad-input")
    x, y = float(m.group(1)), float(m.group(2))
    ps = [float(v.strip()) for v in str(geo_params).split(",") if v.strip()]
    dx = ps[0] if len(ps) >= 1 else 0.0
    dy = ps[1] if len(ps) >= 2 else 0.0
    return {
        "image": f"({_fmt(x + dx)},{_fmt(y + dy)})",
        "matrix": "1,0,0,1",
    }

def keys(inputs):
    return f"target-obj = {{{inputs['target-obj']}}}, geo-params = {{{inputs['geo-params']}}}"

EDGE = [{"target-obj": "(1, 2)", "geo-params": "2, 3"}]
EXAMPLES = [({"target-obj": "(1, 2)", "geo-params": "2, 3"}, {"image": "(3,5)", "matrix": "1,0,0,1"})]

def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        out.append({
            "target-obj": f"({rng.randint(-5, 5)}, {rng.randint(-5, 5)})",
            "geo-params": f"{rng.randint(-5, 5)}, {rng.randint(-5, 5)}",
        })
    return out

if __name__ == "__main__":
    cli(sys.modules[__name__])
