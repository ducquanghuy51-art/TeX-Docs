"""ProbSolveClassical: classical probabilities of TeX against Python
integers and Fractions (plan-008, step 8b).

Defines cases(rng, count) in the form of fastprob.py; fastprob.py collects it."""
from fractions import Fraction
from math import comb, factorial, perm


def atom(rng, depth):
    """A random counting atom: (text, Fraction value)."""
    kind = rng.randint(0, 7 if depth > 0 else 5)
    if kind == 0:
        n = rng.randint(0, 60)
        return str(n), Fraction(n)
    if kind == 1:
        n = rng.randint(0, 40)
        k = rng.randint(0, n)
        return f"C({n},{k})", Fraction(comb(n, k))
    if kind == 2:
        n = rng.randint(0, 30)
        k = rng.randint(0, n)
        return f"A({n},{k})", Fraction(perm(n, k))
    if kind == 3:
        n = rng.randint(0, 25)
        return f"P({n})", Fraction(factorial(n))
    if kind == 4:
        n = rng.randint(0, 25)
        return f"{n}!", Fraction(factorial(n))
    if kind == 5:
        a, e = rng.randint(0, 9), rng.randint(0, 12)
        return f"{a}^{e}", Fraction(a) ** e
    text, value = expression(rng, depth - 1)
    return f"({text})", value


def term(rng, depth):
    """Atoms joined by * and /, read from the left."""
    text, value = atom(rng, depth)
    for _ in range(rng.randint(0, 2)):
        op = rng.choice("*/")
        other_text, other = atom(rng, depth)
        if op == "/" and other == 0:
            op = "*"
        text += f" {op} {other_text}"
        value = value * other if op == "*" else value / other
    return text, value


def expression(rng, depth):
    """Terms joined by + and -."""
    text, value = term(rng, depth)
    for _ in range(rng.randint(0, 2)):
        op = rng.choice("+-")
        other_text, other = term(rng, depth)
        text += f" {op} {other_text}"
        value = value + other if op == "+" else value - other
    return text, value


def whole(rng, depth, low):
    """An expression whose value is a whole number at least `low`."""
    while True:
        text, value = expression(rng, depth)
        if value.denominator == 1 and value >= low:
            return text, int(value)


def pair(value):
    return f"{{{value.numerator}}}{{{value.denominator}}}"


def cases(rng, count):
    result = []
    for i in range(max(count // 4, 8)):
        fav_text, fav = whole(rng, 1, 0)
        extra_text, extra = whole(rng, 1, 0 if fav else 1)
        omega_text, omega = f"{fav_text} + {extra_text}", fav + extra
        flag = rng.choice(["true", "false"])
        key = f"sk{i}"
        setup = (f"\\ProbDefineClassical{{id={key}, favorable={{{fav_text}}}, "
                 f"omega={{{omega_text}}}, complement={flag}}}"
                 f"\\ProbSolveClassical{{id={key}}}")
        prob = Fraction(fav, omega)
        item = lambda name: f"\\tc_store_item:nn {{{key}}} {{{name}}}"
        result.append((setup, item("prob"), pair(prob)))
        result.append(("", item("n_a"), str(fav)))
        result.append(("", item("n_omega"), str(omega)))
        if flag == "true":
            result.append(("", item("complement_prob"), pair(1 - prob)))
            result.append(("", item("complement_count"), str(omega - fav)))
    return result
