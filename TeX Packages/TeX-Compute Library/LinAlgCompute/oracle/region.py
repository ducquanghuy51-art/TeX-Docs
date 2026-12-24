"""Oracle của Region (fastlinalg). Viết từ định nghĩa toán (luật T11)."""
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, list_val, point_val, rat_text, rat_val  # noqa: E402

OBJECT = "Region"
COMMAND = "LPSolveRegion"
FIELDS = [
    "status",
    "vertex-count",
    "vertices",
    "vertex-names",
    "vertex-in",
    "area",
    "lattice",
    "points-inside",
]

_NUM_RE = r"\d+(?:\.\d+|/0*[1-9]\d*)?"
_TERM_RE = re.compile(r"([\+\-]?(?:\([^()]*\)|[^\+\-()])+)")
_LETTER_RE = re.compile(rf"\A([\+\-]?)(?:({_NUM_RE})\*?)?([A-Za-z])\Z")
_CONST_RE = re.compile(rf"\A([\+\-]?)({_NUM_RE})\Z")
_PT_RE = re.compile(r"\(([^(),]+),([^(),]+)\)")


def _parse_num(text):
    return Fraction(text)


def _parse_side(text, v1, v2, sign):
    a = b = c = Fraction(0)
    parts = _TERM_RE.findall(text)
    if "".join(parts) != text:
        raise Fail("bad-input")
    for part in parts:
        m = _LETTER_RE.match(part)
        if m:
            sgn = -sign if m.group(1) == "-" else sign
            coeff = _parse_num(m.group(2)) if m.group(2) else Fraction(1)
            var = m.group(3)
            if var == v1:
                a += sgn * coeff
            elif var == v2:
                b += sgn * coeff
            else:
                raise Fail("bad-input")
        else:
            mc = _CONST_RE.match(part)
            if not mc:
                raise Fail("bad-input")
            sgn = -sign if mc.group(1) == "-" else sign
            c += sgn * _parse_num(mc.group(2))
    return a, b, c


def _parse_ineq(text, v1, v2):
    cleaned = re.sub(r"\s+", "", str(text))
    m = re.match(r"\A([^<>=]+)(<=|>=|<|>)([^<>=]+)\Z", cleaned)
    if not m:
        raise Fail("bad-input")
    lhs, rel, rhs = m.group(1), m.group(2), m.group(3)
    side = -1 if ">" in rel else 1
    strict = rel in ("<", ">")
    a1, b1, c1 = _parse_side(lhs, v1, v2, side)
    a2, b2, c2 = _parse_side(rhs, v1, v2, -side)
    return (a1 + a2, b1 + b2, c1 + c2, strict)


def _parse_vars(vars_arg):
    if vars_arg is None or vars_arg == "":
        return ("x", "y")
    if isinstance(vars_arg, str):
        items = [v.strip() for v in vars_arg.split(",") if v.strip()]
    else:
        items = [str(v).strip() for v in vars_arg if str(v).strip()]
    if len(items) != 2 or items[0] == items[1]:
        raise Fail("bad-input")
    return (items[0], items[1])


def _parse_points(points_arg):
    if points_arg is None or points_arg == "":
        return []
    if isinstance(points_arg, str):
        cleaned = re.sub(r"\s+", "", points_arg)
        matches = _PT_RE.findall(cleaned)
        return [(Fraction(x), Fraction(y)) for x, y in matches]
    return [(Fraction(p[0]), Fraction(p[1])) for p in points_arg]


def _tighten(bound, is_open, val, strict, is_lo):
    if bound is None:
        return val, strict
    if (is_lo and val > bound) or (not is_lo and val < bound):
        return val, strict
    if val == bound and strict:
        return bound, True
    return bound, is_open


def _project(rows):
    """Eliminate second variable via Fourier-Motzkin.

    Row (a, b, c, strict) means a*t + b*u + c <= 0 (or < 0 if strict).
    Returns (lo, lo_open, hi, hi_open, empty).
    """
    lo = hi = None
    lo_open = hi_open = False
    empty = False
    upper = []
    lower = []

    def apply_bound(a, c, strict):
        nonlocal lo, lo_open, hi, hi_open, empty
        if a == 0:
            if c > 0 or (c == 0 and strict):
                empty = True
        elif a > 0:
            hi, hi_open = _tighten(hi, hi_open, -c / a, strict, False)
        else:
            lo, lo_open = _tighten(lo, lo_open, -c / a, strict, True)

    for a, b, c, strict in rows:
        if b == 0:
            apply_bound(a, c, strict)
        elif b > 0:
            upper.append((a, b, c, strict))
        else:
            lower.append((a, b, c, strict))

    for a1, b1, c1, s1 in upper:
        for a2, b2, c2, s2 in lower:
            apply_bound(a2 * b1 - a1 * b2, c2 * b1 - c1 * b2, s1 or s2)

    if lo is not None and hi is not None:
        if lo > hi or (lo == hi and (lo_open or hi_open)):
            empty = True
    return lo, lo_open, hi, hi_open, empty


def _int_range(lo, lo_open, hi, hi_open):
    first = math.floor(lo) + 1 if lo_open else math.ceil(lo)
    last = math.ceil(hi) - 1 if hi_open else math.floor(hi)
    return first, last


def _in_closure(pt, rows):
    x, y = pt
    return all(a * x + b * y + c <= 0 for a, b, c, _ in rows)


def _in_region(pt, rows):
    x, y = pt
    for a, b, c, strict in rows:
        val = a * x + b * y + c
        if val > 0 or (strict and val == 0):
            return False
    return True


def _order_vertices(pts):
    if not pts:
        return []
    pts = sorted(set(pts), key=lambda p: (p[0], p[1]))
    if len(pts) > 2:
        p0 = pts[0]
        rest = pts[1:]
        from functools import cmp_to_key

        def cmp_turn(p1, p2):
            c1 = (p1[0] - p0[0]) * (p2[1] - p0[1])
            c2 = (p1[1] - p0[1]) * (p2[0] - p0[0])
            if c1 < c2:
                return 1
            if c1 > c2:
                return -1
            return 0

        pts = [p0] + sorted(rest, key=cmp_to_key(cmp_turn))
    origin = (Fraction(0), Fraction(0))
    if origin in pts:
        idx = pts.index(origin)
        pts = pts[idx:] + pts[:idx]
    return pts


def _vertex_names(verts):
    names = []
    label = 0
    for x, y in verts:
        if x == 0 and y == 0:
            names.append("O")
        else:
            label += 1
            names.append(chr(ord("A") + label - 1))
    return names


def _shoelace_area(verts):
    n = len(verts)
    if n < 3:
        return Fraction(0)
    total = Fraction(0)
    for i in range(n):
        x1, y1 = verts[i]
        x2, y2 = verts[(i + 1) % n]
        total += x1 * y2 - x2 * y1
    return abs(total) / 2


def _count_lattice(rows):
    lo, lo_open, hi, hi_open, empty = _project(rows)
    if empty or lo is None or hi is None:
        return 0
    first_x, last_x = _int_range(lo, lo_open, hi, hi_open)
    if last_x - first_x > 1000:
        return 0
    total = 0
    for ix in range(first_x, last_x + 1):
        sliced = [(b, Fraction(0), a * ix + c, s) for a, b, c, s in rows]
        ylo, ylo_o, yhi, yhi_o, yempty = _project(sliced)
        if not yempty and ylo is not None and yhi is not None:
            bot, top = _int_range(ylo, ylo_o, yhi, yhi_o)
            if bot <= top:
                total += top - bot + 1
    return total


def _find_vertices(rows):
    raw = []
    for i in range(len(rows)):
        a1, b1, c1, _ = rows[i]
        for j in range(i + 1, len(rows)):
            a2, b2, c2, _ = rows[j]
            det = a1 * b2 - a2 * b1
            if det != 0:
                x = (b1 * c2 - b2 * c1) / det
                y = (c1 * a2 - c2 * a1) / det
                if _in_closure((x, y), rows):
                    raw.append((x, y))
    return _order_vertices(raw)


def solve(ineq, vars=None, points=None):
    """Giải miền nghiệm 2 ẩn và trả về đủ 8 trường dạng Val."""
    if not ineq:
        raise Fail("bad-input")
    v1, v2 = _parse_vars(vars)
    if isinstance(ineq, str):
        ineq_list = [s.strip() for s in ineq.split(",") if s.strip()]
    else:
        ineq_list = list(ineq)
    if not ineq_list:
        raise Fail("bad-input")
    rows = [_parse_ineq(item, v1, v2) for item in ineq_list]
    pts = _parse_points(points)
    pts_in = [_in_region(p, rows) for p in pts]

    swapped = [(b, a, c, s) for a, b, c, s in rows]
    ylo, _, yhi, _, empty_y = _project(swapped)
    xlo, _, xhi, _, empty_x = _project(rows)
    empty = empty_x or empty_y
    bounded = (
        not empty
        and xlo is not None
        and xhi is not None
        and ylo is not None
        and yhi is not None
    )

    if empty:
        return {
            "status": "empty",
            "vertex-count": "0",
            "vertices": "",
            "vertex-names": "",
            "vertex-in": "",
            "area": "0",
            "lattice": "0",
            "points-inside": list_val("true" if b else "false" for b in pts_in),
        }

    verts = _find_vertices(rows)
    names = _vertex_names(verts)
    v_in = [_in_region(v, rows) for v in verts]
    area = _shoelace_area(verts) if bounded else Fraction(0)
    lattice = _count_lattice(rows) if bounded else 0

    return {
        "status": "bounded" if bounded else "unbounded",
        "vertex-count": str(len(verts)),
        "vertices": list_val(point_val(x, y) for x, y in verts),
        "vertex-names": list_val(names),
        "vertex-in": list_val("true" if b else "false" for b in v_in),
        "area": rat_val(area),
        "lattice": str(lattice),
        "points-inside": list_val("true" if b else "false" for b in pts_in),
    }


def keys(inputs):
    """Chữ của các khóa nhập, như người dùng viết."""
    parts = [f"ineq = {{{', '.join(inputs['ineq'])}}}"]
    if inputs.get("vars"):
        parts.append(f"vars = {{{', '.join(inputs['vars'])}}}")
    if inputs.get("points"):
        pts = ", ".join(
            f"({rat_text(x)},{rat_text(y)})" for x, y in inputs["points"]
        )
        parts.append(f"points = {{{pts}}}")
    return ", ".join(parts)


EDGE = [
    {"ineq": ["x >= 2", "x <= 1"]},
    {"ineq": ["x >= 0", "x <= 0", "x < 0"]},
    {"ineq": ["x >= 0", "y >= 0", "x + y <= 4"]},
    {"ineq": ["x > 0", "y > 0", "x + y < 4"]},
    {"ineq": ["x >= 0", "y >= 0", "2x + 3y <= 6"]},
    {
        "ineq": ["x >= 0", "y >= 0", "x <= 3", "y <= 2"],
        "points": [(1, 1), (3, 2), (4, 0)],
    },
    {"ineq": ["x >= 0", "y >= 0"]},
    {"ineq": ["x >= 0", "y >= 1", "y <= 3"]},
    {"ineq": ["x >= 1", "x <= 1", "y >= 2", "y <= 2"]},
    {
        "ineq": ["u >= 0", "v >= 0", "u + v <= 2"],
        "vars": ["u", "v"],
        "points": [(1, 1), (2, 1)],
    },
    {"ineq": ["x >= 0", "x <= 3", "y >= 0", "y <= 0"]},
]

EXAMPLES = [
    (
        {"ineq": ["x >= 0", "y >= 0", "x + y <= 4"]},
        {
            "status": "bounded",
            "vertex-count": "3",
            "vertices": "(0, 0), (4, 0), (0, 4)",
            "vertex-names": "O, A, B",
            "vertex-in": "true, true, true",
            "area": "8",
            "lattice": "15",
            "points-inside": "",
        },
    ),
    (
        {"ineq": ["x > 0", "y > 0", "x + y < 2"]},
        {
            "status": "bounded",
            "vertex-count": "3",
            "vertices": "(0, 0), (2, 0), (0, 2)",
            "vertex-names": "O, A, B",
            "vertex-in": "false, false, false",
            "area": "2",
            "lattice": "0",
            "points-inside": "",
        },
    ),
    (
        {"ineq": ["x >= 2", "x <= 1"], "points": [(0, 0)]},
        {
            "status": "empty",
            "vertex-count": "0",
            "vertices": "",
            "vertex-names": "",
            "vertex-in": "",
            "area": "0",
            "lattice": "0",
            "points-inside": "false",
        },
    ),
]


def _rand_ineq(rng, strict_prob=0.25):
    a = rng.randint(-3, 3)
    b = rng.randint(-3, 3)
    if a == 0 and b == 0:
        a = rng.choice([-1, 1])
    c = rng.randint(-6, 6)
    rel = rng.choice(["<", ">"]) if rng.random() < strict_prob else rng.choice(["<=", ">="])
    terms = []
    if a != 0:
        terms.append(f"{a}x")
    if b != 0:
        terms.append(f"+{b}y" if b > 0 and terms else f"{b}y")
    return f"{''.join(terms)} {rel} {c}"


def cases(rng, count):
    result = list(EDGE)
    while len(result) < count:
        mode = rng.randint(0, 2)
        if mode == 0:
            x0, y0 = rng.randint(-2, 1), rng.randint(-2, 1)
            x1, y1 = x0 + rng.randint(1, 5), y0 + rng.randint(1, 5)
            ineqs = [f"x >= {x0}", f"x <= {x1}", f"y >= {y0}", f"y <= {y1}"]
            if rng.random() < 0.7:
                ineqs.append(_rand_ineq(rng))
        elif mode == 1:
            n = rng.randint(2, 4)
            ineqs = [_rand_ineq(rng) for _ in range(n)]
        else:
            x0, y0 = rng.randint(0, 2), rng.randint(0, 2)
            ineqs = [f"x >= {x0}", f"y >= {y0}", _rand_ineq(rng, 0.2)]
        entry = {"ineq": ineqs}
        if rng.random() < 0.5:
            npts = rng.randint(1, 3)
            entry["points"] = [
                (Fraction(rng.randint(-3, 5), rng.choice([1, 2])),
                 Fraction(rng.randint(-3, 5), rng.choice([1, 2])))
                for _ in range(npts)
            ]
        result.append(entry)
    return result[:count]


if __name__ == "__main__":
    cli(sys.modules[__name__])
