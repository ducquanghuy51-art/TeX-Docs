"""Oracle của Wave (fasttrig). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Wave"
COMMAND = "TrigSolveWave"
FIELDS = ["amplitude", "period", "phase", "min-val", "max-val"]

_WAVE_RE = re.compile(
    r"^\s*([+-]?(?:\d+(?:\.\d+)?)?)?\*?(sin|cos)\(\s*([+-]?(?:\d+(?:\.\d+)?)?)?\*?x(?:\s*([+-]\s*\d+(?:\.\d+)?))?\s*\)(?:\s*([+-]\s*\d+(?:\.\d+)?))?\s*$"
)


def _num(s, default):
    if s is None:
        return default
    t = s.replace(" ", "")
    if t in ("", "+"):
        return 1.0
    if t == "-":
        return -1.0
    return float(t)


def _fmt(x):
    v = round(x, 6)
    if v == 0:
        return "0"
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def solve(expr, range_spec=None, **kwargs):
    m = _WAVE_RE.match(str(expr))
    if not m:
        raise Fail("bad-input")
    a_s, _fn, w_s, phi_s, c_s = m.groups()
    a = _num(a_s, 1.0)
    w = _num(w_s, 1.0)
    phi = _num(phi_s, 0.0)
    c = _num(c_s, 0.0)
    if w == 0:
        raise Fail("bad-input")
    amp = abs(a)
    period = 2.0 * math.pi / abs(w)
    return {
        "amplitude": _fmt(amp),
        "period": _fmt(period),
        "phase": _fmt(phi),
        "min-val": _fmt(c - amp),
        "max-val": _fmt(c + amp),
    }


def keys(inputs):
    return f"expr = {{{inputs['expr']}}}"


EDGE = [
    {"expr": "2*sin(x)"},
    {"expr": "3*cos(2*x+1)-1"},
    {"expr": "sin(x)+5"},
]

EXAMPLES = [
    (
        {"expr": "2*sin(x)"},
        {
            "amplitude": "2",
            "period": "6.283185",
            "phase": "0",
            "min-val": "-2",
            "max-val": "2",
        },
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        a = rng.choice([-4, -3, -2, -1, 1, 2, 3, 4])
        fn = rng.choice(["sin", "cos"])
        w = rng.choice([1, 2, 3, 4])
        phi = rng.randint(-3, 3)
        c = rng.randint(-4, 4)
        p_s = f"{'+' if phi >= 0 else '-'}{abs(phi)}" if phi != 0 else ""
        c_s = f"{'+' if c >= 0 else '-'}{abs(c)}" if c != 0 else ""
        out.append({"expr": f"{a}*{fn}({w}*x{p_s}){c_s}"})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
