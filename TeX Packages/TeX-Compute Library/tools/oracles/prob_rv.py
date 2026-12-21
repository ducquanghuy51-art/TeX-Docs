"""ProbSolveRV: moments, linear change, sums and bounds against Python
Fractions (plan-008, step 8d).

Defines cases(rng, count) in the form of fastprob.py; fastprob.py collects it."""
from fractions import Fraction


def pair(value):
    return f"{{{value.numerator}}}{{{value.denominator}}}"


def table(rng):
    """Distinct values 0..9 and positive masses adding up to 1."""
    n = rng.randint(2, 5)
    values = rng.sample(range(10), n)
    weights = [rng.randint(1, 9) for _ in range(n)]
    total = sum(weights)
    return values, [Fraction(w, total) for w in weights]


def cases(rng, count):
    result = []
    for i in range(max(count // 8, 6)):
        values, probs = table(rng)
        mean = sum(x * p for x, p in zip(values, probs))
        var = sum(x * x * p for x, p in zip(values, probs)) - mean ** 2
        items = ", ".join(f"{x}/{p.numerator}/{p.denominator}"
                          for x, p in zip(values, probs))
        a, b = rng.randint(-5, 5), rng.randint(-9, 9)
        m = rng.randint(1, 50)
        t = Fraction(rng.randint(1, 8), rng.randint(1, 4))
        k = Fraction(rng.randint(1, 8), rng.randint(1, 4))
        j = rng.randint(0, len(values) - 1)
        define = f"\\ProbDefineRV{{id=sv{i}, dist={{{items}}}}}"
        solve = f"\\ProbSolveRV{{id=sv{i}"
        cdf = sum(p for x, p in zip(values, probs) if x <= values[j])
        markov_actual = sum(p for x, p in zip(values, probs) if x >= t)
        cheb_actual = sum(p for x, p in zip(values, probs)
                          if (x - mean) ** 2 >= k * k * var)
        runs = [
            (solve + "}", "mean", mean),
            (solve + "}", "variance", var),
            (solve + "}", f"cdf.{j + 1}", cdf),
            (solve + f", linear={{{a},{b}}}}}", "linear_mean", a * mean + b),
            (solve + f", linear={{{a},{b}}}}}", "linear_variance", a * a * var),
            (solve + f", sum={m}}}", "sum_variance", m * var),
            (solve + f", markov-a={{{t.numerator}/{t.denominator}}}}}",
             "markov_bound", mean / t),
            (solve + f", markov-a={{{t.numerator}/{t.denominator}}}}}",
             "markov_actual", markov_actual),
        ]
        if var != 0:
            runs.append((solve + f", chebyshev-k={{{k.numerator}/{k.denominator}}}}}",
                         "chebyshev_bound", 1 / (k * k)))
            runs.append((solve + f", chebyshev-k={{{k.numerator}/{k.denominator}}}}}",
                         "chebyshev_actual", cheb_actual))
        for command, field, value in runs:
            result.append((define + command, f"\\tc_store_item:nn {{sv{i}}} {{{field}}}",
                           pair(value)))
    return result
