"""Linear systems: TeX against exact arithmetic in Python (plan-003, T4)."""
from fractions import Fraction
from math import isqrt

OPTIONS = ""
NAMES = "xyz"


def pair(value):
    return f"{{{value.numerator}}}{{{value.denominator}}}"


def reduce(rows, columns):
    """Gauss-Jordan on a copy; returns the matrix and the pivot columns."""
    rows = [list(row) for row in rows]
    pivots = []
    for column in range(columns):
        rank = len(pivots)
        found = next((r for r in range(rank, len(rows)) if rows[r][column]), None)
        if found is None:
            continue
        rows[rank], rows[found] = rows[found], rows[rank]
        rows[rank] = [v / rows[rank][column] for v in rows[rank]]
        for r in range(len(rows)):
            if r != rank:
                factor = rows[r][column]
                rows[r] = [a - factor * b for a, b in zip(rows[r], rows[rank])]
        pivots.append(column)
    return rows, pivots


def ranks(rows, n):
    reduced, pivots = reduce(rows, n)
    rank = len(pivots)
    augmented = rank + any(row[n] for row in reduced[rank:])
    status = "none" if augmented > rank else "unique" if rank == n else "infinite"
    return status, rank, augmented


def term(value, name):
    text = str(abs(value)) if abs(value) != 1 or not name else ""
    return ("-" if value < 0 else "+") + text + name


def expression(coefficients, names):
    text = "".join(term(c, v) for c, v in zip(coefficients, names) if c)
    return text.lstrip("+") or f"0{names[0]}"


def get(id_, field):
    return f"\\tc_store_item:nn{{{id_}}}{{{field}}}"


def numeric(rng, id_):
    n, m = rng.randint(1, 3), rng.randint(1, 3)
    names = NAMES[:n]
    value = lambda: Fraction(rng.randint(-3, 3), rng.choice([1, 1, 1, 2, 3]))
    rows = [[value() for _ in range(n + 1)] for _ in range(m)]
    if m > 1 and rng.random() < 0.3:
        rows[-1] = [2 * v for v in rows[0]]
    equations = ", ".join(f"{expression(row[:n], names)} = {row[n]}" for row in rows)
    setup = (f"\\LPDefineSystem{{id={id_},eq={{{equations}}},vars={{{','.join(names)}}}}}"
             f"\\LPSolveSystem{{id={id_}}}")
    reduced, pivots = reduce(rows, n)
    status, rank, augmented = ranks(rows, n)
    cases = [(setup, get(id_, "status"), status),
             ("", get(id_, "rank") + get(id_, "rank.augmented"), f"{rank}{augmented}")]
    if status == "unique":
        cases.append(("", "".join(get(id_, v) for v in names),
                      "".join(pair(reduced[i][n]) for i in range(n))))
    if status == "infinite":
        free = [j for j in range(n) if j not in pivots]
        for i, column in enumerate(pivots):
            code = get(id_, f"{names[column]}.const")
            want = pair(reduced[i][n])
            for j in free:
                code += get(id_, f"{names[column]}.coef.{names[j]}")
                want += pair(-reduced[i][j])
            cases.append(("", code, want))
    return cases


def affine(k, letter="m"):
    """k0 + k1*m as input text."""
    k0, k1 = k
    if not k1:
        return f"({k0})"
    return f"({term(Fraction(k1), letter).lstrip('+')}{'+' if k0 >= 0 else '-'}{abs(k0)})"


def evaluate(row, t):
    return [k0 + k1 * t for k0, k1 in row]


def square_root(value):
    """Exact square root of a fraction, or None."""
    p, q = isqrt(value.numerator), isqrt(value.denominator)
    if p * p == value.numerator and q * q == value.denominator:
        return Fraction(p, q)
    return None


def parametric(rng, id_):
    """D is not identically zero: the special values are exactly its roots."""
    while True:
        rows = [[(rng.randint(-2, 2), rng.choice([0, 0, 1, -1])) for _ in range(3)] for _ in range(2)]
        times = lambda p, q: (p[0] * q[0], p[0] * q[1] + p[1] * q[0], p[1] * q[1])
        (a, b, _), (c, d, _) = rows
        det = [u - v for u, v in zip(times(a, d), times(c, b))]
        if any(det):
            break
    equations = ", ".join(f"{affine(a)} x + {affine(b)} y = {affine(c)}" for a, b, c in rows)
    setup = (f"\\LPDefineSystem{{id={id_},eq={{{equations}}},vars={{x,y}},param=m}}"
             f"\\LPSolveSystem{{id={id_}}}")
    c0, c1, c2 = map(Fraction, det)
    rational, irrational = [], False
    if c2:
        disc = c1 * c1 - 4 * c0 * c2
        if disc >= 0:
            root = square_root(disc)
            if root is None:
                irrational = True
            else:
                rational = sorted({(-c1 - root) / (2 * c2), (-c1 + root) / (2 * c2)})
    elif c1:
        rational = [-c0 / c1]
    count = 2 if irrational else len(rational)
    cases = [(setup, get(id_, "generic.status") + "~" + get(id_, "cases"), f"unique {count}"),
             ("", "".join(get(id_, f"det.{k}") for k in range(3)), "".join(map(pair, (c0, c1, c2))))]
    for k, t in enumerate(rational, 1):
        values = [evaluate(row, t) for row in rows]
        status, rank, augmented = ranks([[Fraction(v) for v in row] for row in values], 2)
        cases.append(("", get(id_, f"case.{k}.value") + get(id_, f"case.{k}.status")
                      + get(id_, f"case.{k}.rank") + get(id_, f"case.{k}.rank.augmented"),
                      f"{pair(t)}{status}{rank}{augmented}"))
    return cases


def singular(rng, id_):
    """D = 0 for every m: the second row repeats the coefficients k times."""
    a, b, c1, c2 = [(rng.randint(-2, 2), rng.choice([0, 0, 1, -1])) for _ in range(4)]
    k = rng.choice([-1, 0, 1, 2])
    rows = [[a, b, c1], [(k * a[0], k * a[1]), (k * b[0], k * b[1]), c2]]
    equations = ", ".join(f"{affine(x)} x + {affine(y)} y = {affine(z)}" for x, y, z in rows)
    setup = (f"\\LPDefineSystem{{id={id_},eq={{{equations}}},vars={{x,y}},param=m}}"
             f"\\LPSolveSystem{{id={id_}}}")

    def at(t):
        return ranks([[Fraction(v) for v in evaluate(row, t)] for row in rows], 2)

    generic = at(Fraction(97))
    # Every special value is rational and small, so a finite search finds all.
    values = sorted({Fraction(p, q) for p in range(-12, 13) for q in range(1, 7)})
    special = [(t, at(t)) for t in values if at(t) != generic]
    cases = [(setup, get(id_, "generic.status") + "~" + get(id_, "cases"),
              f"{generic[0]} {len(special)}")]
    for i, (t, (status, rank, augmented)) in enumerate(special, 1):
        cases.append(("", get(id_, f"case.{i}.value") + get(id_, f"case.{i}.status")
                      + get(id_, f"case.{i}.rank") + get(id_, f"case.{i}.rank.augmented"),
                      f"{pair(t)}{status}{rank}{augmented}"))
    return cases


def cases(rng, count):
    found = []
    for i in range(count // 4):
        found += numeric(rng, f"n{i}")
        found += parametric(rng, f"p{i}")
        found += singular(rng, f"s{i}")
    return found
