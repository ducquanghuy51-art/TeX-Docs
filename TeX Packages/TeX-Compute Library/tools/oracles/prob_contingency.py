"""ProbSolveTable: sums, marginal and conditional probabilities of random
integer tables, against Fractions (plan-008, step 8c).

Defines cases(rng, count) in the form of fastprob.py."""
from fractions import Fraction


def pair(value):
    return f"{{{value.numerator}}}{{{value.denominator}}}"


def letters(i):
    """A name made of letters only (an into key is one control sequence)."""
    return "".join(chr(97 + int(d)) for d in str(i))


def table(rng):
    rows, cols = rng.randint(2, 4), rng.randint(2, 4)
    while True:
        cells = [[rng.choice([0, 0, 1, 2, 5, 9, 20]) for _ in range(cols)]
                 for _ in range(rows)]
        if sum(map(sum, cells)):
            return cells


def cases(rng, count):
    result = []
    for i in range(max(count // 4, 8)):
        cells = table(rng)
        rows, cols = len(cells), len(cells[0])
        total = sum(map(sum, cells))
        rsum = [sum(r) for r in cells]
        csum = [sum(cells[r][c] for r in range(rows)) for c in range(cols)]
        text = "; ".join(", ".join(map(str, r)) for r in cells)
        first = rng.choice(["row", "col"])
        name = letters(i)
        setup = (f"\\ProbDefineTable{{id=ct{name}, counts={{{text}}}}}"
                 f"\\ProbSolveTable{{id=ct{name}, first={first}, "
                 f"into=\\tt{name}}}")
        item = lambda obj, field: f"\\tc_store_item:nn {{{obj}}} {{{field}}}"
        r, c = rng.randrange(rows), rng.randrange(cols)
        result.append((setup, item(f"ct{name}", "total"),
                       pair(Fraction(total))))
        result.append((setup, item(f"ct{name}", f"row.{r + 1}.sum"),
                       pair(Fraction(rsum[r]))))
        result.append((setup, item(f"ct{name}", f"col.{c + 1}.p"),
                       pair(Fraction(csum[c], total))))
        if rsum[r]:
            result.append((setup, item(f"ct{name}", f"cond_row.{r + 1}.{c + 1}"),
                           pair(Fraction(cells[r][c], rsum[r]))))
        if csum[c]:
            result.append((setup, item(f"ct{name}", f"cond_col.{r + 1}.{c + 1}"),
                           pair(Fraction(cells[r][c], csum[c]))))
        sums = rsum if first == "row" else csum
        result.append((setup, item(f"tt{name}", "branch.1.p"),
                       pair(Fraction(sums[0], total))))
        ind = all(Fraction(cells[a][b], total)
                  == Fraction(rsum[a], total) * Fraction(csum[b], total)
                  for a in range(rows) for b in range(cols))
        result.append((setup, item(f"ct{name}", "independent"),
                       "true" if ind else "false"))
    return result
