"""Oracle của Angle (fasttrig). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, rat_text  # noqa: E402

OBJECT = "Angle"
COMMAND = "TrigSolveAngle"
FIELDS = ["rad", "deg", "sin", "cos", "tan", "cot", "quadrant"]

_SPECIAL = {
    Fraction(0): ("0", "1", "0", "undefined"),
    Fraction(1, 6): ("1/2", "sqrt(3)/2", "sqrt(3)/3", "sqrt(3)"),
    Fraction(1, 4): ("sqrt(2)/2", "sqrt(2)/2", "1", "1"),
    Fraction(1, 3): ("sqrt(3)/2", "1/2", "sqrt(3)", "sqrt(3)/3"),
    Fraction(1, 2): ("1", "0", "undefined", "0"),
    Fraction(2, 3): ("sqrt(3)/2", "-1/2", "-sqrt(3)", "-sqrt(3)/3"),
    Fraction(3, 4): ("sqrt(2)/2", "-sqrt(2)/2", "-1", "-1"),
    Fraction(5, 6): ("1/2", "-sqrt(3)/2", "-sqrt(3)/3", "-sqrt(3)"),
    Fraction(1): ("0", "-1", "0", "undefined"),
    Fraction(7, 6): ("-1/2", "-sqrt(3)/2", "sqrt(3)/3", "sqrt(3)"),
    Fraction(5, 4): ("-sqrt(2)/2", "-sqrt(2)/2", "1", "1"),
    Fraction(4, 3): ("-sqrt(3)/2", "-1/2", "sqrt(3)", "sqrt(3)/3"),
    Fraction(3, 2): ("-1", "0", "undefined", "0"),
    Fraction(5, 3): ("-sqrt(3)/2", "1/2", "-sqrt(3)", "-sqrt(3)/3"),
    Fraction(7, 4): ("-sqrt(2)/2", "sqrt(2)/2", "-1", "-1"),
    Fraction(11, 6): ("-1/2", "sqrt(3)/2", "-sqrt(3)/3", "-sqrt(3)"),
}


def _parse_pi_mult(text):
    s = str(text).strip().lower().replace(" ", "")
    if s in ("0", "0pi"):
        return Fraction(0)
    m = re.match(r"^([+-]?\d*)pi(?:/(\d+))?$", s)
    if m:
        num_s, den_s = m.groups()
        num = 1 if num_s in ("", "+") else (-1 if num_s == "-" else int(num_s))
        den = int(den_s) if den_s else 1
        return Fraction(num, den)
    raise Fail("bad-input")


def solve(angle, unit="rad", op=None):
    u = str(unit).strip().lower() if unit else "rad"
    if u == "deg":
        deg_f = Fraction(str(angle).strip())
        pi_mult = deg_f / 180
    elif u == "rad":
        pi_mult = _parse_pi_mult(angle)
        deg_f = pi_mult * 180
    else:
        raise Fail("bad-input")

    norm = pi_mult % 2
    deg_norm = float(norm * 180)
    if 0 <= deg_norm < 90:
        quad = 1
    elif 90 <= deg_norm < 180:
        quad = 2
    elif 180 <= deg_norm < 270:
        quad = 3
    else:
        quad = 4

    if norm in _SPECIAL:
        sv, cv, tv, ctv = _SPECIAL[norm]
    else:
        r = float(norm) * math.pi
        sv = f"{math.sin(r):.6f}"
        cv = f"{math.cos(r):.6f}"
        tv = "undefined" if abs(math.cos(r)) < 1e-12 else f"{math.tan(r):.6f}"
        ctv = "undefined" if abs(math.sin(r)) < 1e-12 else f"{1 / math.tan(r):.6f}"

    return {
        "rad": rat_text(norm),
        "deg": f"{float(deg_f):.6g}",
        "sin": sv,
        "cos": cv,
        "tan": tv,
        "cot": ctv,
        "quadrant": str(quad),
    }


def keys(inputs):
    parts = [f"angle = {{{inputs['angle']}}}"]
    if inputs.get("unit"):
        parts.append(f"unit = {inputs['unit']}")
    return ", ".join(parts)


EDGE = [
    {"angle": "0", "unit": "rad"},
    {"angle": "pi/6", "unit": "rad"},
    {"angle": "pi/4", "unit": "rad"},
    {"angle": "pi/3", "unit": "rad"},
    {"angle": "pi/2", "unit": "rad"},
    {"angle": "180", "unit": "deg"},
]

EXAMPLES = [
    (
        {"angle": "pi/3", "unit": "rad"},
        {
            "rad": "1/3",
            "deg": "60",
            "sin": "sqrt(3)/2",
            "cos": "1/2",
            "tan": "sqrt(3)",
            "cot": "sqrt(3)/3",
            "quadrant": "1",
        },
    ),
]


def cases(rng, count):
    special_rad = [
        "0", "pi/6", "pi/4", "pi/3", "pi/2", "2pi/3", "3pi/4", "5pi/6",
        "pi", "7pi/6", "5pi/4", "4pi/3", "3pi/2", "5pi/3", "7pi/4", "11pi/6",
    ]
    out = list(EDGE)
    while len(out) < count:
        if rng.random() < 0.7:
            out.append({"angle": rng.choice(special_rad), "unit": "rad"})
        else:
            deg = rng.choice([0, 30, 45, 60, 90, 120, 135, 150, 180, 210, 225, 240, 270, 300, 315, 330])
            out.append({"angle": str(deg), "unit": "deg"})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
