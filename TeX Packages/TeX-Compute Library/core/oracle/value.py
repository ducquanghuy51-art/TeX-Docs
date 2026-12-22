"""Oracle của tccore-value (Phụ lục B7). 300 ca mỗi kiểu số."""
import math
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import cli, rat_val  # noqa: E402


def _round_half_away(frac, digits):
    scale = 10 ** digits
    num = abs(frac.numerator) * scale
    den = frac.denominator
    q, r = divmod(num, den)
    if 2 * r >= den:
        q += 1
    sign = "-" if frac < 0 and q != 0 else ""
    if digits == 0:
        return f"{sign}{q}"
    s = str(q).zfill(digits + 1)
    text = f"{s[:-digits]}.{s[-digits:]}".rstrip("0").rstrip(".")
    return f"{sign}{text}"


def solve(kind, value, digits=3):
    digits = int(digits)
    if kind == "int":
        v = int(value)
        return {"val": str(v), "decimal": str(v)}
    if kind == "rat":
        f = Fraction(value)
        return {"val": rat_val(f), "decimal": _round_half_away(f, digits)}
    if kind == "real":
        x = float(value)
        return {"val": str(x), "decimal": str(round(x, digits))}
    raise ValueError(f"unknown kind: {kind}")


EXAMPLES = [
    ({"kind": "int", "value": -42, "digits": 2}, {"val": "-42", "decimal": "-42"}),
    ({"kind": "rat", "value": Fraction(-3, 4), "digits": 2}, {"val": "-3/4", "decimal": "-0.75"}),
    ({"kind": "rat", "value": Fraction(1, 3), "digits": 3}, {"val": "1/3", "decimal": "0.333"}),
    ({"kind": "real", "value": 2.34567, "digits": 2}, {"val": "2.34567", "decimal": "2.35"}),
]


def cases(rng, count=300):
    out = []
    for _ in range(count):
        out.append({"kind": "int", "value": rng.randint(-10**9, 10**9), "digits": rng.randint(0, 4)})
        out.append({"kind": "rat", "value": Fraction(rng.randint(-500, 500), rng.randint(1, 100)), "digits": rng.randint(0, 4)})
        out.append({"kind": "real", "value": round(rng.uniform(-1000, 1000), 6), "digits": rng.randint(0, 4)})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
