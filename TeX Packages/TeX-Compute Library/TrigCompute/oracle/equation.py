"""Oracle của Equation (fasttrig). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Equation"
COMMAND = "TrigSolveEquation"
FIELDS = ["status", "roots", "count", "general"]

_EQ_RE = re.compile(r"^\s*(sin|cos|tan)\(\s*x\s*\)\s*=\s*([+-]?\d+(?:/\d+)?)\s*$")


def _fmt(x):
    v = round(x, 6)
    if v == 0:
        return "0"
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def solve(eq, range_spec=None, param=None, op=None, **kwargs):
    m = _EQ_RE.match(str(eq))
    if not m:
        raise Fail("bad-input")
    fn, val_s = m.groups()
    v = float(Fraction(val_s))
    roots = []
    if fn == "sin":
        if abs(v) > 1.0:
            return {"status": "none", "roots": "", "count": "0", "general": "none"}
        r1 = math.asin(v) % (2 * math.pi)
        r2 = (math.pi - math.asin(v)) % (2 * math.pi)
        roots = sorted({round(r1, 6), round(r2, 6)})
        gen = f"x={_fmt(math.asin(v))}+2k*pi"
    elif fn == "cos":
        if abs(v) > 1.0:
            return {"status": "none", "roots": "", "count": "0", "general": "none"}
        r1 = math.acos(v) % (2 * math.pi)
        r2 = (-math.acos(v)) % (2 * math.pi)
        roots = sorted({round(r1, 6), round(r2, 6)})
        gen = f"x=+-{_fmt(math.acos(v))}+2k*pi"
    else:
        r1 = math.atan(v) % math.pi
        r2 = r1 + math.pi
        roots = sorted({round(r1, 6), round(r2, 6)})
        gen = f"x={_fmt(math.atan(v))}+k*pi"

    return {
        "status": "ok",
        "roots": ",".join(_fmt(r) for r in roots),
        "count": str(len(roots)),
        "general": gen,
    }


def keys(inputs):
    return f"eq = {{{inputs['eq']}}}"


EDGE = [
    {"eq": "sin(x) = 1/2"},
    {"eq": "cos(x) = 1"},
    {"eq": "sin(x) = 2"},
    {"eq": "tan(x) = 1"},
]

EXAMPLES = [
    (
        {"eq": "sin(x) = 1/2"},
        {"status": "ok", "roots": "0.523599,2.617994", "count": "2", "general": "x=0.523599+2k*pi"},
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        fn = rng.choice(["sin", "cos", "tan"])
        num = rng.randint(-3, 3)
        den = rng.choice([1, 2, 4])
        f = Fraction(num, den)
        v_s = str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"
        out.append({"eq": f"{fn}(x) = {v_s}"})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
