"""Linear systems: TeX against exact arithmetic in Python (plan-003, T4)."""
from fractions import Fraction
from functools import cmp_to_key
from math import ceil, floor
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


def determinant(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum((-1) ** j * v * determinant([r[:j] + r[j + 1:] for r in rows[1:]])
               for j, v in enumerate(rows[0]) if v)


def cells(id_, matrix):
    code = get(id_, "rows") + get(id_, "cols")
    want = f"{len(matrix)}{len(matrix[0])}"
    for i, row in enumerate(matrix, 1):
        for j, v in enumerate(row, 1):
            code += get(id_, f"cell.{i}.{j}")
            want += pair(v)
    return code, want


def matrices(rng, id_):
    value = lambda: Fraction(rng.randint(-3, 3), rng.choice([1, 1, 2, 3]))
    make = lambda m, n: [[value() for _ in range(n)] for _ in range(m)]
    entries = lambda x: ";".join(",".join(str(v) for v in row) for row in x)
    product = lambda x, y: [[sum(a * b for a, b in zip(r, c)) for c in zip(*y)] for r in x]
    n = rng.randint(1, 3)
    a = make(n, n)
    if n > 1 and rng.random() < 0.25:
        a[-1] = [2 * v for v in a[0]]
    b = make(n, n)
    setup = (f"\\LPDefineMatrix{{id={id_}a,entries={{{entries(a)}}}}}"
             f"\\LPDefineMatrix{{id={id_}b,entries={{{entries(b)}}}}}"
             f"\\LPSolveMatrix{{id={id_}a}}")
    rank = len(reduce(a, n)[1])
    found = [(setup, get(f"{id_}a", "rank") + get(f"{id_}a", "det") + get(f"{id_}a", "trace"),
              f"{rank}{pair(determinant(a))}{pair(sum((a[i][i] for i in range(n)), Fraction(0)))}")]
    identity = [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    power = rng.randint(0, 3)
    powered = identity
    for _ in range(power):
        powered = product(powered, a)
    operations = [("mul", f",b={id_}b", product(a, b)),
                  ("add", f",b={id_}b", [[x + y for x, y in zip(r, s)] for r, s in zip(a, b)]),
                  ("transpose", "", [list(c) for c in zip(*a)]),
                  ("power", f",power={power}", powered)]
    if rank == n:
        augmented = [row + identity[i] for i, row in enumerate(a)]
        operations.append(("inv", "", [row[n:] for row in reduce(augmented, n)[0]]))
    op, extra, result = rng.choice(operations)
    code, want = cells(f"{id_}c", result)
    found.append((f"\\LPSolveMatrix{{id={id_}c,op={op},a={id_}a{extra}}}", code, want))
    return found


# Balanced by hand: the expected coefficients, reactants first.
REACTIONS = [
    ("H2 + O2 -> H2O", [2, 1, 2]),
    ("Fe + O2 -> Fe2O3", [4, 3, 2]),
    ("Al + HCl -> AlCl3 + H2", [2, 6, 2, 3]),
    ("C3H8 + O2 -> CO2 + H2O", [1, 5, 3, 4]),
    ("KMnO4 + HCl -> KCl + MnCl2 + Cl2 + H2O", [2, 16, 2, 2, 5, 8]),
    ("Cu + HNO3 -> Cu(NO3)2 + NO + H2O", [3, 8, 3, 2, 4]),
    ("Ca(OH)2 + H3PO4 -> Ca3(PO4)2 + H2O", [3, 2, 1, 6]),
    ("FeS2 + O2 -> Fe2O3 + SO2", [4, 11, 2, 8]),
    ("Al2(SO4)3 + NaOH -> Al(OH)3 + Na2SO4", [1, 6, 2, 3]),
    ("K4(Fe(CN)6) + H2SO4 + H2O -> K2SO4 + FeSO4 + (NH4)2SO4 + CO", [1, 6, 6, 2, 1, 3, 6]),
]


def reactions():
    found = []
    for i, (text, coefficients) in enumerate(REACTIONS):
        code = get(f"r{i}", "status") + get(f"r{i}", "reactants") + get(f"r{i}", "products") + "".join(get(f"r{i}", f"coefficient.{k}")
                                                 for k in range(1, len(coefficients) + 1))
        left, right = (len(side.split("+")) for side in text.split("->"))
        found.append((f"\\LPSolveReaction{{id=r{i},reaction={{{text}}}}}", code,
                      f"balanced{left}{right}" + "".join(map(str, coefficients))))
    return found


def value(coefficients, point):
    return coefficients[0] * point[0] + coefficients[1] * point[1]


def holds(row, point):
    total = value(row, point) + row[2]
    return total < 0 if row[3] else total <= 0


def generators(rows):
    """Points and directions spanning the closure of a region of the plane."""
    closure = [(a, b, c, False) for a, b, c, _ in rows]
    points = set()
    for i, (a, b, c, _) in enumerate(rows):
        for d, e, f, _ in rows[i + 1:]:
            det = a * e - d * b
            if det:
                points.add(((b * f - e * c) / det, (c * d - f * a) / det))
    points = {p for p in points if all(holds(r, p) for r in closure)}
    corners = sorted(points)
    if not points:
        for a, b, c, _ in rows:
            if a or b:
                foot = (-c * a / (a * a + b * b), -c * b / (a * a + b * b))
                if all(holds(r, foot) for r in closure):
                    points.add(foot)
    one = Fraction(1)
    candidates = [(one, 0), (-one, 0), (0, one), (0, -one)]
    for a, b, _, _ in rows:
        candidates += [(b, -a), (-b, a), (-a, -b)]
    rays = [d for d in candidates
            if any(d) and all(value(r, d) <= 0 for r in rows)]
    nonempty = bool(points) and all(
        any(value(r, p) + r[2] < 0 for p in points) or any(value(r, d) < 0 for d in rays)
        for r in rows if r[3])
    return nonempty, corners if nonempty else [], points, rays


def counterclockwise(corners):
    if len(corners) > 2:
        first, rest = corners[0], corners[1:]
        cross = lambda p, q: ((p[0] - first[0]) * (q[1] - first[1])
                              - (p[1] - first[1]) * (q[0] - first[0]))
        corners = [first] + sorted(rest, key=cmp_to_key(lambda p, q: -1 if cross(p, q) > 0 else 1))
    if (0, 0) in corners:
        at = corners.index((0, 0))
        corners = corners[at:] + corners[:at]
    return corners


def optimum(rows, objective, sign, points, rays):
    """Status, value and uniqueness of the largest sign * objective."""
    if any(sign * value(objective, d) > 0 for d in rays):
        return "unbounded", None, None
    best = max(sign * value(objective, p) for p in points)
    face = [p for p in points if sign * value(objective, p) == best]
    along = [d for d in rays if value(objective, d) == 0]
    reached = all(any(value(r, p) + r[2] < 0 for p in face) or any(value(r, d) < 0 for d in along)
                  for r in rows if r[3])
    result = sign * best + objective[2]
    if not reached:
        return "unattained", result, None
    return "attained", result, len(face) == 1 and not along


def region(rng, id_):
    number = lambda: Fraction(rng.randint(-3, 3), rng.choice([1, 1, 1, 2]))
    rows = []
    for _ in range(rng.randint(1, 3)):
        a, b = number(), number()
        if not a and not b:
            a = Fraction(1)
        rows.append((a, b, Fraction(rng.randint(-6, 4)), rng.random() < 0.2))
    if rng.random() < 0.6:
        side = Fraction(rng.randint(2, 5))
        rows += [(Fraction(-1), Fraction(0), -side, False), (Fraction(1), Fraction(0), -side, False),
                 (Fraction(0), Fraction(-1), Fraction(0), rng.random() < 0.3),
                 (Fraction(0), Fraction(1), -side, False)]
    text = ",".join(f"({a})x+({b})y{'<' if strict else '<='}({-c})" for a, b, c, strict in rows)
    nonempty, corners, points, rays = generators(rows)
    corners = counterclockwise(corners)
    bounded = nonempty and not rays
    status = "empty" if not nonempty else "bounded" if bounded else "unbounded"
    setup = f"\\LPDefineRegion{{id={id_},ineq={{{text}}}}}\\LPSolveRegion{{id={id_}}}"
    code, want = get(id_, "status") + get(id_, "vertices"), f"{status}{len(corners)}"
    for i, (x, y) in enumerate(corners, 1):
        code += get(id_, f"vertex.{i}.x") + get(id_, f"vertex.{i}.y")
        want += pair(x) + pair(y)
    inside = []
    if bounded:
        area = sum((p[0] * q[1] - q[0] * p[1] for p, q in zip(corners, corners[1:] + corners[:1])),
                   Fraction(0)) / 2
        span = lambda i: range(floor(min(p[i] for p in corners)), ceil(max(p[i] for p in corners)) + 1)
        inside = [(x, y) for x in span(0) for y in span(1) if all(holds(r, (x, y)) for r in rows)]
        code += get(id_, "area") + get(id_, "lattice")
        want += f"{pair(area)}{len(inside)}"
    found = [(setup, code, want)]
    objective = (number(), number(), number())
    text = f"({objective[0]})x+({objective[1]})y+({objective[2]})"
    domain = "integer" if bounded and rng.random() < 0.5 else "real"
    setup = f"\\LPSolveOptimum{{id={id_}o,region={id_},expr={{{text}}},domain={domain}}}"
    code, want = "", ""
    for side, sign in (("max", 1), ("min", -1)):
        if domain == "integer" and inside:
            results = [value(objective, p) + objective[2] for p in inside]
            best = sign * max(sign * r for r in results)
            state, result, unique = "attained", best, results.count(best) == 1
        elif domain == "integer" or not nonempty:
            state, result, unique = "infeasible", None, None
        else:
            state, result, unique = optimum(rows, objective, sign, points, rays)
        code += get(f"{id_}o", f"{side}.status")
        want += state
        if result is not None:
            code += get(f"{id_}o", side)
            want += pair(result)
        if unique is not None:
            code += get(f"{id_}o", f"{side}.unique")
            want += "true" if unique else "false"
    found.append((setup, code, want))
    return found


def cases(rng, count):
    found = []
    for i in range(count // 4):
        found += numeric(rng, f"n{i}")
        found += parametric(rng, f"p{i}")
        found += singular(rng, f"s{i}")
        found += matrices(rng, f"m{i}")
        found += region(rng, f"g{i}")
        found += region(rng, f"h{i}")
    return found + reactions()
