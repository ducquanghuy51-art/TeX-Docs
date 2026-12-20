"""Đối chiếu số nguyên lớn và phân số của tccore với Python (T4)."""
import math
from fractions import Fraction

OPTIONS = ""


def integer(rng):
    digits = rng.choice([1, 2, 4, 5, 9, 10, 13, 20])
    return rng.randint(-10**digits, 10**digits)


def pair(value):
    return f"{{{value.numerator}}}{{{value.denominator}}}"


def cases(rng, count):
    found = []
    for _ in range(count // 2):
        a, b = integer(rng), integer(rng)
        op = rng.choice(["add", "sub", "mul", "udiv", "umod", "gcd", "cmp"])
        if op in ("udiv", "umod") and b == 0:
            b = 7
        want = {
            "add": lambda: a + b, "sub": lambda: a - b, "mul": lambda: a * b,
            "udiv": lambda: abs(a) // abs(b), "umod": lambda: abs(a) % abs(b),
            "gcd": lambda: math.gcd(a, b), "cmp": lambda: (a > b) - (a < b),
        }[op]()
        found.append((f"\\tc_bigint_{op}:nn {{{a}}}{{{b}}}", str(want)))
    for _ in range(count - count // 2):
        a = Fraction(integer(rng), abs(integer(rng)) or 1)
        b = Fraction(integer(rng), abs(integer(rng)) or 1)
        op = rng.choice(["add", "sub", "mul", "div", "cmp"])
        if op == "div" and b == 0:
            b = Fraction(-3, 7)
        if op == "cmp":
            want = str((a > b) - (a < b))
        else:
            want = pair({"add": lambda: a + b, "sub": lambda: a - b,
                         "mul": lambda: a * b, "div": lambda: a / b}[op]())
        found.append((f"\\tc_rat_{op}:nn {{{pair(a)}}}{{{pair(b)}}}", want))
    return found
