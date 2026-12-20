"""Đối chiếu số nguyên lớn và phân số của tccore với Python (T4)."""
import math
from fractions import Fraction

OPTIONS = ""


def integer(rng):
    digits = rng.choice([1, 2, 4, 5, 9, 10, 13, 20])
    return rng.randint(-10**digits, 10**digits)


def pair(value):
    return f"{{{value.numerator}}}{{{value.denominator}}}"


def decimal(value, places):
    """Làm tròn nửa ra xa 0, bỏ số 0 thừa ở cuối."""
    scaled = math.floor(abs(value) * 10**places + Fraction(1, 2))
    if not scaled:
        return "0"
    whole, rest = divmod(scaled, 10**places)
    digits = f"{rest:0{places}d}".rstrip("0") if places else ""
    return ("-" if value < 0 else "") + str(whole) + ("." + digits if digits else "")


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
    for _ in range(40):
        value = Fraction(integer(rng), abs(integer(rng)) or 1)
        places = rng.randint(0, 6)
        found.append((f"\\tc_number_round:nn {{{pair(value)}}}{{{places}}}",
                      decimal(value, places)))
        value = Fraction(rng.randint(0, 5000), rng.randint(1, 60))
        out, rest = 1, value.numerator * value.denominator
        for k in range(math.isqrt(rest), 1, -1):
            while rest % (k * k) == 0:
                out, rest = out * k, rest // (k * k)
        coefficient = Fraction(out if rest else 0, value.denominator)
        found.append((f"\\tc_surd_sqrt:n {{{pair(value)}}}",
                      pair(coefficient) + f"{{{rest or 1}}}"))
    return found
