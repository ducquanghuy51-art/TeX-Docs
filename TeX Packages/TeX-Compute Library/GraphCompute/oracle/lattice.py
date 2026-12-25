"""Oracle của Lattice (fastgraph). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, rat_text  # noqa: E402

OBJECT = "Lattice"
COMMAND = "GraphSolveLattice"
FIELDS = ["hull", "area", "interior", "boundary", "count"]

_PT_RE = re.compile(r"\(\s*([+-]?\d+)\s*,\s*([+-]?\d+)\s*\)")


def _cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def solve(points=None, n=None, op=None):
    pts = [(int(x), int(y)) for x, y in _PT_RE.findall(str(points or ""))]
    if len(pts) < 3:
        raise Fail("bad-input")
    pts = sorted(set(pts))
    lower = []
    for p in pts:
        while len(lower) >= 2 and _cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and _cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    hull = lower[:-1] + upper[:-1]

    # Shoelace area * 2
    area2 = 0
    boundary = 0
    m = len(hull)
    for i in range(m):
        x1, y1 = hull[i]
        x2, y2 = hull[(i + 1) % m]
        area2 += x1 * y2 - x2 * y1
        boundary += math.gcd(abs(x2 - x1), abs(y2 - y1))
    area2 = abs(area2)
    area = Fraction(area2, 2)
    interior = (area2 - boundary + 2) // 2 if area2 >= boundary - 2 else 0
    return {
        "hull": ",".join(f"({x},{y})" for x, y in hull),
        "area": rat_text(area),
        "interior": str(interior),
        "boundary": str(boundary),
        "count": str(len(hull)),
    }


def keys(inputs):
    return f"points = {{{inputs['points']}}}"


EDGE = [
    {"points": "(0,0), (2,0), (0,2)"},
    {"points": "(0,0), (4,0), (4,4), (0,4)"},
    {"points": "(0,0), (3,0), (0,3), (1,1)"},
]

EXAMPLES = [
    (
        {"points": "(0,0), (2,0), (0,2)"},
        {
            "hull": "(0,0),(2,0),(0,2)",
            "area": "2",
            "interior": "0",
            "boundary": "6",
            "count": "3",
        },
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        k = rng.randint(3, 6)
        pts = set()
        while len(pts) < k:
            pts.add((rng.randint(-4, 4), rng.randint(-4, 4)))
        s = ", ".join(f"({x},{y})" for x, y in sorted(pts))
        out.append({"points": s})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
