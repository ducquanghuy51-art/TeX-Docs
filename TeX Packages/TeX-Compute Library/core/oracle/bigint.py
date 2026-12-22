"""Oracle của tccore-bigint (Phụ lục B4). 500 ca ngẫu nhiên 1..120 chữ số."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import cli  # noqa: E402


def _trunc_divmod(a, b):
    q = abs(a) // abs(b)
    r = abs(a) % abs(b)
    if (a < 0) ^ (b < 0):
        q = -q
    if a < 0:
        r = -r
    return q, r


def solve(a, b, k=0):
    a, b, k = int(a), int(b), int(k)
    q, r = _trunc_divmod(a, b) if b != 0 else (None, None)
    return {
        "add": str(a + b),
        "sub": str(a - b),
        "mul": str(a * b),
        "q": str(q) if q is not None else "",
        "r": str(r) if r is not None else "",
        "gcd": str(math.gcd(a, b)),
        "pow": str(a ** k),
    }


EXAMPLES = [
    ({"a": 2, "b": 3, "k": 10}, {"add": "5", "sub": "-1", "mul": "6", "q": "0", "r": "2", "gcd": "1", "pow": "1024"}),
    ({"a": -17, "b": 5, "k": 3}, {"add": "-12", "sub": "-22", "mul": "-85", "q": "-3", "r": "-2", "gcd": "1", "pow": "-4913"}),
]


def _rand_bigint(rng):
    digits = rng.randint(1, 120)
    low = 0 if digits == 1 else 10 ** (digits - 1)
    high = 10 ** digits - 1
    val = rng.randint(low, high)
    return -val if rng.random() < 0.5 else val


def cases(rng, count=500):
    return [
        {"a": _rand_bigint(rng), "b": _rand_bigint(rng), "k": rng.randint(0, 8)}
        for _ in range(count)
    ]


if __name__ == "__main__":
    cli(sys.modules[__name__])
