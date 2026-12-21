"""ProbSolveIncExc: inclusion-exclusion of TeX against Python sets
(plan-008, step 8b).

Defines cases(rng, count) in the form of fastprob.py; fastprob.py collects it.
Random finite sets are built with set operations, the sizes of all their
intersections go to TeX, and the union, the elements in at least two sets,
the complement and the probability of the union are expected back."""
import itertools
from fractions import Fraction

NAMES = ["A", "B", "C", "D", "red", "blue", "tall", "odd"]


def pair(value):
    return f"{{{value.numerator}}}{{{value.denominator}}}"


def entries(rng, sets):
    """All sizes `name:size`, the intersections written in any order."""
    result = []
    for k in range(1, len(sets) + 1):
        for combo in itertools.combinations(sets, k):
            size = len(set.intersection(*(sets[name] for name in combo)))
            names = list(combo)
            rng.shuffle(names)
            joiner = rng.choice(["&", " & "])
            result.append(f"{joiner.join(names)}:{size}")
    rng.shuffle(result)
    return result


def cases(rng, count):
    result = []
    for i in range(max(count // 4, 8)):
        n = rng.randint(2, 4)
        names = rng.sample(NAMES, n)
        universe = rng.randint(1, 60)
        extra = rng.randint(0, 20)
        sets = {name: set(rng.sample(range(universe + extra),
                                     rng.randint(0, universe + extra)))
                for name in names}
        # the singletons first: the order of the names is that of the sets
        listed = [f"{name}:{len(sets[name])}" for name in names]
        rest = [e for e in entries(rng, sets) if ":" in e and
                not any(e == f"{name}:{len(sets[name])}" for name in names)]
        use_universe = rng.random() < 0.6
        whole = universe + extra if use_universe else None
        items = ", ".join(listed + rest)
        define = f"id=ie{i}, sets={{{items}}}"
        if use_universe:
            define += f", universe={whole}"
        union = set.union(*sets.values())
        twice = {x for x in union
                 if sum(x in members for members in sets.values()) >= 2}
        result.append((f"\\ProbSolveIncExc{{{define}}}",
                       f"\\tc_store_item:nn {{ie{i}}} {{union}}",
                       str(len(union))))
        result.append(("", f"\\tc_store_item:nn {{ie{i}}} {{at_least.2}}",
                       str(len(twice))))
        if use_universe:
            result.append(("", f"\\tc_store_item:nn {{ie{i}}} {{neither}}",
                           str(whole - len(union))))
            result.append(("", f"\\tc_store_item:nn {{ie{i}}} {{prob_union}}",
                           pair(Fraction(len(union), whole))))
    return result
