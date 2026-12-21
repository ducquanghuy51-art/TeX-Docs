"""ProbSolveEvents: the probabilities of TeX against the regions of the
Venn diagram in Python (plan-008, step 8b).

Defines cases(rng, count) in the form of fastprob.py; fastprob.py collects it.
The regions are chosen first; the facts given to TeX are computed from them
and the answer is the sum of the regions, in exact Fractions."""
import itertools
from fractions import Fraction


def pair(value):
    return f"{{{value.numerator}}}{{{value.denominator}}}"


def frac(value):
    return f"{value.numerator}/{value.denominator}"


def regions(rng, count, independent=None):
    """The probability of each region, as {(a, b[, c]): Fraction}."""
    keys = list(itertools.product((0, 1), repeat=count))
    if independent:
        mass = {k: Fraction(1) for k in keys}
        for k in keys:
            for i, p in enumerate(independent):
                mass[k] *= p if k[i] else 1 - p
        return mass
    weights = [rng.randint(1, 9) for _ in keys]
    return {k: Fraction(w, sum(weights)) for k, w in zip(keys, weights)}


def prob(mass, test):
    return sum((v for k, v in mass.items() if test(*k)), Fraction(0))


def expression(rng, names, depth=0):
    """A condition for TeX and the same condition for Python."""
    roll = rng.random()
    if depth >= 2 or roll < 0.35:
        name = rng.choice(names)
        if rng.random() < 0.3:
            return f"not {name}", f"(not {name})"
        return name, name
    if roll < 0.5:
        text, py = expression(rng, names, depth + 1)
        return f"not ({text})", f"(not {py})"
    left, lpy = expression(rng, names, depth + 1)
    right, rpy = expression(rng, names, depth + 1)
    word = rng.choice(["and", "or"])
    return f"({left}) {word} ({right})", f"({lpy} {word} {rpy})"


def facts(rng, mass, count):
    """Some facts that fix every region, written as keys for TeX."""
    a = prob(mass, lambda *k: k[0])
    b = prob(mass, lambda *k: k[1])
    ab = prob(mass, lambda *k: k[0] and k[1])
    if count == 3:
        c = prob(mass, lambda *k: k[2])
        ac = prob(mass, lambda *k: k[0] and k[2])
        bc = prob(mass, lambda *k: k[1] and k[2])
        abc = mass[(1, 1, 1)]
        return (f"count=3, p-a={frac(a)}, p-b={frac(b)}, p-c={frac(c)}, "
                f"p-ab={frac(ab)}, p-ac={frac(ac)}, p-bc={frac(bc)}, "
                f"p-abc={frac(abc)}")
    union = a + b - ab
    form = rng.randint(0, 3)
    if form == 0:
        return f"p-a={frac(a)}, p-b={frac(b)}, p-ab={frac(ab)}"
    if form == 1:
        return f"p-a={frac(a)}, p-b={frac(b)}, p-union={frac(union)}"
    if form == 2:
        return f"p-a={frac(a)}, p-b={frac(b)}, p-b-given-a={frac(ab / a)}"
    return f"p-b={frac(b)}, p-a-given-b={frac(ab / b)}, p-union={frac(union)}"


def cases(rng, count):
    result = []
    for i in range(max(count // 4, 8)):
        n = rng.choice([2, 2, 3])
        names = ["A", "B", "C"][:n]
        independent = None
        if rng.random() < 0.25:
            independent = [Fraction(rng.randint(1, 9), 10) for _ in range(n)]
            mass = regions(rng, n, independent)
            define = ("count=3, " if n == 3 else "") + ", ".join(
                f"p-{'abc'[j]}={frac(p)}" for j, p in enumerate(independent)
            ) + ", independent=true"
        else:
            mass = regions(rng, n)
            define = facts(rng, mass, n)
        text, py = expression(rng, names)
        given_text = given_py = None
        if rng.random() < 0.5:
            given_text, given_py = expression(rng, names)
        letters = {"A": 0, "B": 1, "C": 2}

        def holds(source, k):
            return eval(source, {}, {name: bool(k[j]) for name, j in letters.items() if j < n})

        den = sum((v for k, v in mass.items()
                   if given_py is None or holds(given_py, k)), Fraction(0))
        if den == 0:
            given_text = given_py = None
            den = Fraction(1)
        num = sum((v for k, v in mass.items()
                   if holds(py, k) and (given_py is None or holds(given_py, k))), Fraction(0))
        name = "evq" + "".join(chr(97 + int(d)) for d in str(i))
        keys = f"id=sev{i}, query={{{text.replace(' ', '~')}}}, into=\\{name}"
        if given_text:
            keys += f", given={{{given_text.replace(' ', '~')}}}"
        setup = f"\\ProbDefineEvents{{id=sev{i}, {define}}}\\ProbSolveEvents{{{keys}}}"
        result.append((setup, f"\\tc_store_item:nn {{{name}}} {{prob}}", pair(num / den)))
    return result
