"""Counting and probability: TeX against exact arithmetic in Python (plan-008, T4).

Step 8a: what the Define commands read and keep. The solving modules add
their own cases as they arrive."""
from fractions import Fraction

OPTIONS = ""


def pair(value):
    return f"{{{value.numerator}}}{{{value.denominator}}}"


def probability(rng):
    """A probability written as a fraction or a decimal, with its exact value."""
    if rng.random() < 0.5:
        q = rng.randint(1, 40)
        p = rng.randint(0, q)
        return f"{p}/{q}", Fraction(p, q)
    digits = rng.randint(1, 4)
    n = rng.randint(0, 10 ** digits)
    text = f"{n / 10 ** digits:.{digits}f}"
    if rng.random() < 0.3:
        text = text.lstrip("0")
    return text or "0", Fraction(n, 10 ** digits)


def split(total, rng, parts):
    """`parts` positive fractions that add up to `total`."""
    cuts = sorted(rng.sample(range(1, 60), parts - 1))
    marks = [0, *cuts, 60]
    return [total * Fraction(b - a, 60) for a, b in zip(marks, marks[1:])]


PARTS = ("comb", "newton", "classical", "urn", "incexc", "events", "tree",
         "contingency", "distribution", "rv")


def part_cases(rng, count):
    """Cases of each solving module, from tools/oracles/prob_<module>.py (each
    defines cases(rng, count), the same form as here)."""
    import importlib.util
    from pathlib import Path
    result = []
    for part in PARTS:
        path = Path(__file__).with_name(f"prob_{part}.py")
        if path.exists():
            spec = importlib.util.spec_from_file_location(f"prob_{part}", path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            result += module.cases(rng, count)
    return result


def cases(rng, count):
    result = []
    for i in range(count // 4):
        text, value = probability(rng)
        result.append((f"\\ProbDefineEvents{{id=e{i}, p-a={{{text}}}}}",
                       f"\\tc_store_item:nn {{e{i}}} {{p-a}}", pair(value)))
    for i in range(count // 4):
        n = rng.randint(2, 6)
        parts = [rng.randint(1, 30) for _ in range(n)]
        result.append((f"\\ProbDefineCount{{id=c{i}, op=multinomial, "
                       f"parts={{{', '.join(map(str, parts))}}}}}",
                       f"\\tc_store_item:nn {{c{i}}} {{n}}", str(sum(parts))))
    for i in range(count // 4):
        k = rng.randint(2, 5)
        shares = split(Fraction(1), rng, k)
        branches = ", ".join(f"A{j}/{s.numerator}/{s.denominator}" for j, s in enumerate(shares))
        last = len(shares) - 1
        result.append((f"\\ProbDefineTree{{id=t{i}, branches={{{branches}}}}}",
                       f"\\tc_store_item:nn {{t{i}}} {{branch.{last + 1}.p}}", pair(shares[-1])))
    for i in range(count // 4):
        k = rng.randint(2, 5)
        known = split(Fraction(rng.randint(1, 9), 10), rng, k - 1) if k > 2 else [Fraction(rng.randint(1, 9), 10)]
        rest = 1 - sum(known)
        values = ", ".join(f"{j}/{s.numerator}/{s.denominator}" for j, s in enumerate(known))
        result.append((f"\\ProbDefineRV{{id=r{i}, dist={{{values}, 9/auto}}}}",
                       f"\\tc_store_item:nn {{r{i}}} {{p.{len(known) + 1}}}", pair(rest)))
    return result + part_cases(rng, count)
