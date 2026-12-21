"""ProbSolveNewton: the expansion of a binomial, against Fraction in Python.

Same form as fastprob.py: cases(rng, count) returns (setup, code, expected)."""
from fractions import Fraction
from math import comb


def pair(value):
    return f"{{{value.numerator}}}{{{value.denominator}}}"


def term(rng):
    """A term c*x^e as TeX text, with its coefficient and power."""
    num, den = rng.randint(1, 9), rng.choice([1, 1, 2, 3, 5])
    exp = rng.randint(-4, 4)
    sign = rng.choice([1, -1])
    text = str(num)
    if den != 1:
        text += f"/{den}"
    if exp == 0:
        pass
    elif rng.random() < 0.5:
        text += f"*x^{exp}" if exp != 1 else "*x"
    else:
        text = f"{num}*x^{exp}" if den == 1 else text + f"*x^{exp}"
    return text, sign * Fraction(num, den), exp


def expand(a, b, n, order):
    """Terms (power, coefficient) of (a+b)^n, a and b being (coefficient, power)."""
    merged = {}
    for k in range(n + 1):
        power = (n - k) * a[1] + k * b[1]
        coeff = comb(n, k) * a[0] ** (n - k) * b[0] ** k
        merged[power] = merged.get(power, 0) + coeff
    return sorted(merged.items(), reverse=(order == "desc"))


def cases(rng, count):
    result = []
    for i in range(max(1, count // 8)):
        ta, ca, ea = term(rng)
        tb, cb, eb = term(rng)
        n = rng.choice([rng.randint(1, 12), rng.randint(1, 12), rng.randint(1, 45)])
        if i == 0:
            n = rng.randint(150, 200)  # the slowest case, kept to one
        order = rng.choice(["asc", "desc"])
        terms = expand((ca, ea), (cb, eb), n, order)
        sign_b = "-" if cb < 0 else "+"
        left = ("-" if ca < 0 else "") + ta
        expr = f"({left}{sign_b}{tb})^{n}"
        pick = rng.randrange(len(terms))
        m = terms[pick][0]
        setup = (f"\\ProbDefineNewton{{id=nw{i}, expr={{{expr}}}, order={order}, "
                 f"find-power={m}, find-max-coeff=true}}\\ProbSolveNewton{{id=nw{i}}}")
        best = max(range(len(terms)), key=lambda j: (terms[j][1], -j))
        count_code = f"\\tc_store_item:nn {{nw{i}}} {{term_count}}"
        result.append((setup, count_code, str(len(terms))))
        j = rng.randrange(len(terms))
        result.append(("", f"\\tc_store_item:nn {{nw{i}}} {{coeff.{j + 1}}}", pair(Fraction(terms[j][1]))))
        result.append(("", f"\\tc_store_item:nn {{nw{i}}} {{power.{j + 1}}}", str(terms[j][0])))
        result.append(("", f"\\tc_store_item:nn {{nw{i}}} {{found_coeff}}", pair(Fraction(terms[pick][1]))))
        result.append(("", f"\\tc_store_item:nn {{nw{i}}} {{max_coeff}}", pair(Fraction(terms[best][1]))))
        result.append(("", f"\\tc_store_item:nn {{nw{i}}} {{max_coeff_power}}", str(terms[best][0])))
    return result
