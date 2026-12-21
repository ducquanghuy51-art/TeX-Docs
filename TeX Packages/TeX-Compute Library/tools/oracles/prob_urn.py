"""ProbSolveUrn: the probabilities of TeX against brute force in Python
(plan-008, step 8b).

Defines cases(rng, count) in the form of fastprob.py; fastprob.py collects it.
The outcomes of small urns are enumerated with itertools and the event is
evaluated by Python itself."""
import itertools
import re
from fractions import Fraction

RELATIONS = [">=", "<=", "!=", "=", ">", "<"]
NAMES = ["red", "blue", "green", "white", "black"]


def pair(value):
    return f"{{{value.numerator}}}{{{value.denominator}}}"


def condition(rng, names, draw):
    rel = rng.choice(RELATIONS)
    return f"{rng.choice(names)}{rel}{rng.randint(0, min(draw, 3))}"


def expression(rng, names, draw, depth=0):
    """An event text of TeX and the same event written for Python."""
    roll = rng.random()
    if depth >= 2 or roll < 0.4:
        text = condition(rng, names, draw)
        return text, to_python(text)
    if roll < 0.55:
        text, py = expression(rng, names, draw, depth + 1)
        return f"not ({text})", f"(not ({py}))"
    left, lpy = expression(rng, names, draw, depth + 1)
    right, rpy = expression(rng, names, draw, depth + 1)
    word = rng.choice(["and", "or"])
    return f"({left}) {word} ({right})", f"(({lpy}) {word} ({rpy}))"


def to_python(text):
    return re.sub(r"([A-Za-z][A-Za-z0-9\-]*)(>=|<=|!=|=|>|<)(\d+)",
                  lambda m: f"K['{m[1]}']{'==' if m[2] == '=' else m[2]}{m[3]}",
                  text)


def probability(counts, draw, replace, ordered, event):
    """The pair {p}{q} by listing every outcome (a sequence of draws)."""
    names = list(counts)
    items = [name for name in names for _ in range(counts[name])]
    if replace:
        outcomes = itertools.product(range(len(items)), repeat=draw)
    elif ordered:
        outcomes = itertools.permutations(range(len(items)), draw)
    else:
        outcomes = itertools.combinations(range(len(items)), draw)
    good = total = 0
    for outcome in outcomes:
        total += 1
        K = {name: 0 for name in names}
        for index in outcome:
            K[items[index]] += 1
        if event is None or eval(event, {"K": K}):
            good += 1
    return Fraction(good, total)


def cases(rng, count):
    result = []
    for i in range(max(count // 4, 8)):
        kinds = rng.randint(2, 4)
        names = rng.sample(NAMES, kinds)
        counts = {name: rng.randint(1, 4) for name in names}
        replace = rng.random() < 0.4
        total = sum(counts.values())
        draw = rng.randint(1, 4 if replace else min(total, 4))
        ordered = replace or rng.random() < 0.3
        if replace and rng.random() < 0.3:
            ordered = False
        items = ", ".join(f"{name}:{counts[name]}" for name in names)
        text, py = (None, None)
        if rng.random() < 0.85:
            text, py = expression(rng, names, draw)
        define = (f"items={{{items}}}, draw={draw}, replace={str(replace).lower()}, "
                  f"ordered={str(ordered).lower()}")
        if text:
            define += f", event={{{text}}}"
        setup = f"\\ProbDefineUrn{{id=su{i}, {define}}}\\ProbSolveUrn{{id=su{i}}}"
        value = probability(counts, draw, replace, ordered, py)
        result.append((setup, f"\\tc_store_item:nn {{su{i}}} {{prob}}", pair(value)))
    return result
