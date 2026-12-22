"""Oracle của tccore-rat (Phụ lục B5). 500 ca với fractions.Fraction."""
import math
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, rat_val  # noqa: E402


def solve(a, b, k=0):
    a, b, k = Fraction(a), Fraction(b), int(k)
    if b == 0:
        raise Fail("zero-division")
    if a == 0 and k < 0:
        raise Fail("zero-division")
    return {
        "add": rat_val(a + b),
        "sub": rat_val(a - b),
        "mul": rat_val(a * b),
        "div": rat_val(a / b),
        "neg": rat_val(-a),
        "abs": rat_val(abs(a)),
        "sign": "-1" if a < 0 else ("1" if a > 0 else "0"),
        "floor": str(math.floor(a)),
        "pow": rat_val(a ** k),
    }


EXAMPLES = [
    (
        {"a": Fraction(-3, 2), "b": Fraction(1, 4), "k": -2},
        {
            "add": "-5/4",
            "sub": "-7/4",
            "mul": "-3/8",
            "div": "-6",
            "neg": "3/2",
            "abs": "3/2",
            "sign": "-1",
            "floor": "-2",
            "pow": "4/9",
        },
    ),
]


def cases(rng, count=500):
    def num():
        return Fraction(rng.randint(-500, 500), rng.randint(1, 100))
    return [{"a": num(), "b": num(), "k": rng.randint(-4, 4)} for _ in range(count)]


if __name__ == "__main__":
    cli(sys.modules[__name__])
