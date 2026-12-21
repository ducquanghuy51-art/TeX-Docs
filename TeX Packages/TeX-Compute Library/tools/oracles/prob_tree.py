"""ProbSolveTree: total probability and Bayes' rule of TeX against Fraction
(plan-008, step 8b).

Defines cases(rng, count) in the form of fastprob.py; fastprob.py collects it.
Random trees of two levels; the expected values are computed with Fraction."""
from fractions import Fraction

POOL = ["B", "C", "D", "F"]


def pair(value):
    return f"{{{value.numerator}}}{{{value.denominator}}}"


def letters(number):
    """A name made of letters only (the key into takes a macro name)."""
    text = ""
    number += 1
    while number:
        number, rest = divmod(number - 1, 26)
        text = chr(97 + rest) + text
    return text


def split(rng, total, parts):
    """Positive integers that add up to total."""
    cuts = sorted(rng.sample(range(1, total), parts - 1))
    marks = [0] + cuts + [total]
    return [marks[i + 1] - marks[i] for i in range(parts)]


def fraction_text(value):
    return f"{value.numerator}/{value.denominator}"


def tree(rng):
    """Branches, and for each branch its children (a dict name -> Fraction)."""
    count = rng.randint(2, 4)
    den = rng.randint(count, 12)
    prior = [Fraction(k, den) for k in split(rng, den, count)]
    kids = []
    for _ in range(count):
        size = rng.randint(0, 3)
        if size == 0:
            kids.append({})
            continue
        names = rng.sample(POOL, size)
        cell = rng.randint(size, 10)
        kids.append({n: Fraction(k, cell)
                     for n, k in zip(names, split(rng, cell, size))})
    return prior, kids


def define(index, prior, kids):
    branches = ", ".join(f"A{i + 1}/{fraction_text(p)}"
                         for i, p in enumerate(prior))
    cells = [f"A{i + 1}/{n}/{fraction_text(p)}"
             for i, kid in enumerate(kids) for n, p in kid.items()]
    text = f"\\ProbDefineTree{{id=st{letters(index)}, branches={{{branches}}}"
    if cells:
        text += f", children={{{', '.join(cells)}}}"
    return text + "}"


def cases(rng, count):
    result = []
    for i in range(max(count // 4, 8)):
        prior, kids = tree(rng)
        events = sorted({n for kid in kids for n in kid})
        if not events:
            continue
        name = letters(i)
        setup = define(i, prior, kids)
        event = rng.choice(events)
        joint = [p * kid.get(event, 0) for p, kid in zip(prior, kids)]
        total = sum(joint, Fraction(0))
        result.append((setup + f"\\ProbSolveTree{{id=st{name}, ask=total, "
                       f"event={event}, into=\\sr{name}}}",
                       f"\\tc_store_item:nn {{sr{name}}} {{prob}}",
                       pair(total)))
        hyp = rng.randrange(len(prior))
        result.append((setup + f"\\ProbSolveTree{{id=st{name}, ask=bayes, "
                       f"hypothesis=A{hyp + 1}, evidence={event}, "
                       f"into=\\sb{name}}}",
                       f"\\tc_store_item:nn {{sb{name}}} {{prob}}",
                       pair(joint[hyp] / total)))
        other = rng.randrange(len(prior))
        result.append(("",
                       f"\\tc_store_item:nn {{sb{name}}} "
                       f"{{posterior.A{other + 1}}}",
                       pair(joint[other] / total)))
    return result
