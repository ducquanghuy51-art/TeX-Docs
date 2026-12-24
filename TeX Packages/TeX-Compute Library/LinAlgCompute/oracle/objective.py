"""Oracle của Objective (fastlinalg). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, list_val, point_val, rat_val  # noqa: E402

OBJECT = "Objective"
COMMAND = "LPSolveObjective"
FIELDS = [
    "coeffs",
    "max-status",
    "max-value",
    "max-point",
    "max-unique",
    "min-status",
    "min-value",
    "min-point",
    "min-unique",
    "vertex-values",
]

_TERM_RE = re.compile(r"([+-]?)\s*(\d+(?:/\d+|\.\d+)?)?\s*([A-Za-z]+)?")


def _parse_num(raw):
    if not raw:
        return Fraction(1)
    if "/" in raw:
        return Fraction(raw)
    if "." in raw:
        return Fraction(raw)
    return Fraction(int(raw))


def _parse_side(text, v1, v2):
    """Phân tích vế tuyến tính thành (a, b, c) cho a*v1 + b*v2 + c."""
    s = text.strip().replace(" ", "")
    if not s:
        return Fraction(0), Fraction(0), Fraction(0)
    a = Fraction(0)
    b = Fraction(0)
    c = Fraction(0)
    pos = 0
    while pos < len(s):
        m = _TERM_RE.match(s, pos)
        if not m or m.end() == pos:
            raise Fail("bad-input")
        sign_str, num_str, var_str = m.groups()
        if not num_str and not var_str:
            raise Fail("bad-input")
        sign = -1 if sign_str == "-" else 1
        coeff = sign * _parse_num(num_str)
        if var_str is None:
            c += coeff
        elif var_str == v1:
            a += coeff
        elif var_str == v2:
            b += coeff
        else:
            raise Fail("bad-input")
        pos = m.end()
    return a, b, c


def _parse_linear(expr, vars_):
    v1, v2 = vars_
    return _parse_side(expr, v1, v2)


def _parse_ineq(text, vars_):
    """Trả về (a, b, strict, c) cho a*v1 + b*v2 <= c (hoặc < c)."""
    v1, v2 = vars_
    for op in ("<=", ">=", "<", ">"):
        if op in text:
            left, right = text.split(op, 1)
            if op in right:
                raise Fail("bad-input")
            la, lb, lc = _parse_side(left, v1, v2)
            ra, rb, rc = _parse_side(right, v1, v2)
            a, b, c = la - ra, lb - rb, rc - lc
            if op in (">=", ">"):
                a, b, c = -a, -b, -c
            strict = op in ("<", ">")
            return (a, b, strict, c)
    raise Fail("bad-input")


def _satisfies(rows, x, y):
    for a, b, strict, c in rows:
        val = a * x + b * y
        if strict:
            if not (val < c):
                return False
        else:
            if not (val <= c):
                return False
    return True


def _update_lo(lo, lo_open, val, strict):
    if lo is None or val > lo:
        return val, strict
    if val == lo:
        return lo, (lo_open or strict)
    return lo, lo_open


def _update_hi(hi, hi_open, val, strict):
    if hi is None or val < hi:
        return val, strict
    if val == hi:
        return hi, (hi_open or strict)
    return hi, hi_open


def _project_first(rows):
    """Chiếu hệ u*s + v*t <= c (hoặc <) lên biến s (khử t)."""
    lo = None
    lo_open = False
    hi = None
    hi_open = False
    pos = []
    neg = []
    for u, v, strict, c in rows:
        if v == 0:
            if u == 0:
                if (strict and c <= 0) or (not strict and c < 0):
                    return None, False, None, False, True
            elif u > 0:
                hi, hi_open = _update_hi(hi, hi_open, c / u, strict)
            else:
                lo, lo_open = _update_lo(lo, lo_open, c / u, strict)
        elif v > 0:
            pos.append((u / v, c / v, strict))
        else:
            neg.append((-u / v, -c / v, strict))
    # t <= (c1 - u1*s) and t >= (c2 - u2*s) => (u1 - u2)*s <= c1 - c2
    for u1, c1, s1 in pos:
        for u2, c2, s2 in neg:
            du = u1 - u2
            dc = c1 - c2
            st = s1 or s2
            if du == 0:
                if (st and dc <= 0) or (not st and dc < 0):
                    return None, False, None, False, True
            elif du > 0:
                hi, hi_open = _update_hi(hi, hi_open, dc / du, st)
            else:
                lo, lo_open = _update_lo(lo, lo_open, dc / du, st)
    if lo is not None and hi is not None:
        if lo > hi or (lo == hi and (lo_open or hi_open)):
            return None, False, None, False, True
    return lo, lo_open, hi, hi_open, False


def _slice_second(rows, s_val):
    """Khoảng giá trị của t khi cố định s = s_val."""
    lo = None
    lo_open = False
    hi = None
    hi_open = False
    for u, v, strict, c in rows:
        rhs = c - u * s_val
        if v == 0:
            if (strict and rhs <= 0) or (not strict and rhs < 0):
                return None, False, None, False, True
        elif v > 0:
            hi, hi_open = _update_hi(hi, hi_open, rhs / v, strict)
        else:
            lo, lo_open = _update_lo(lo, lo_open, rhs / v, strict)
    if lo is not None and hi is not None:
        if lo > hi or (lo == hi and (lo_open or hi_open)):
            return None, False, None, False, True
    return lo, lo_open, hi, hi_open, False


def _is_singleton(lo, lo_open, hi, hi_open):
    return (
        lo is not None
        and hi is not None
        and lo == hi
        and not lo_open
        and not hi_open
    )


def _sample_interval(lo, lo_open, hi, hi_open):
    if lo is not None and hi is not None:
        return (lo + hi) / 2
    if lo is not None:
        return lo + (1 if lo_open else 0)
    if hi is not None:
        return hi - (1 if hi_open else 0)
    return Fraction(0)


def _order_vertices(pts):
    if not pts:
        return []
    pts = sorted(set(pts), key=lambda p: (p[0], p[1]))
    if len(pts) > 2:
        from functools import cmp_to_key

        p0 = pts[0]

        def cmp_turn(p1, p2):
            c1 = (p1[0] - p0[0]) * (p2[1] - p0[1])
            c2 = (p1[1] - p0[1]) * (p2[0] - p0[0])
            if c1 < c2:
                return 1
            if c1 > c2:
                return -1
            d1 = (p1[0] - p0[0]) ** 2 + (p1[1] - p0[1]) ** 2
            d2 = (p2[0] - p0[0]) ** 2 + (p2[1] - p0[1]) ** 2
            return (d1 > d2) - (d1 < d2)

        pts = [p0] + sorted(pts[1:], key=cmp_to_key(cmp_turn))
    return pts


def _find_vertices(rows):
    """Tìm các đỉnh (giao hai đường biên thỏa mãn dạng đóng)."""
    closed = [(a, b, False, c) for a, b, _st, c in rows]
    pts = []
    n = len(rows)
    for i in range(n):
        a1, b1, _, c1 = rows[i]
        for j in range(i + 1, n):
            a2, b2, _, c2 = rows[j]
            det = a1 * b2 - a2 * b1
            if det == 0:
                continue
            x = (c1 * b2 - c2 * b1) / det
            y = (a1 * c2 - a2 * c1) / det
            if _satisfies(closed, x, y) and (x, y) not in pts:
                pts.append((x, y))
    return _order_vertices(pts)


def _is_bounded(rows):
    lo_x, _, hi_x, _, empty = _project_first(rows)
    if empty:
        return False, True
    swapped = [(b, a, st, c) for a, b, st, c in rows]
    lo_y, _, hi_y, _, empty_y = _project_first(swapped)
    if empty_y:
        return False, True
    bounded = (
        lo_x is not None
        and hi_x is not None
        and lo_y is not None
        and hi_y is not None
    )
    return bounded, False


def _turn_rows(rows, oa, ob):
    """Chuyển hệ (x, y) sang (t, u) với t = oa*x + ob*y."""
    turned = []
    for a, b, strict, c in rows:
        if oa != 0:
            turned.append((a / oa, b - a * ob / oa, strict, c))
        else:
            turned.append((b / ob, a, strict, c))
    return turned


def _ceil_frac(q):
    return math.ceil(q)


def _floor_frac(q):
    return math.floor(q)


def _solve_side_real(side, rows, oa, ob, oc, vertices):
    if oa == 0 and ob == 0:
        lo_x, lo_xo, hi_x, hi_xo, _ = _project_first(rows)
        px = _sample_interval(lo_x, lo_xo, hi_x, hi_xo)
        unique = _is_singleton(lo_x, lo_xo, hi_x, hi_xo)
        lo_y, lo_yo, hi_y, hi_yo, _ = _slice_second(rows, px)
        py = _sample_interval(lo_y, lo_yo, hi_y, hi_yo)
        unique = unique and _is_singleton(lo_y, lo_yo, hi_y, hi_yo)
        if vertices and _satisfies(rows, vertices[0][0], vertices[0][1]):
            px, py = vertices[0]
        return "attained", oc, (px, py), unique

    turned = _turn_rows(rows, oa, ob)
    lo, lo_open, hi, hi_open, _ = _project_first(turned)
    if side == "max":
        limit, is_open = hi, hi_open
    else:
        limit, is_open = lo, lo_open
    if limit is None:
        return "unbounded", None, None, None
    best = limit + oc
    if is_open:
        return "unattained", best, None, None
    s_lo, s_lo_o, s_hi, s_hi_o, _ = _slice_second(turned, limit)
    unique = _is_singleton(s_lo, s_lo_o, s_hi, s_hi_o)
    chosen = None
    for vx, vy in vertices:
        if _satisfies(rows, vx, vy) and oa * vx + ob * vy + oc == best:
            chosen = (vx, vy)
            break
    if chosen is None:
        u_val = _sample_interval(s_lo, s_lo_o, s_hi, s_hi_o)
        if oa == 0:
            chosen = (u_val, limit / ob)
        else:
            chosen = ((limit - ob * u_val) / oa, u_val)
    return "attained", best, chosen, unique


def _solve_side_int(side, rows, oa, ob, oc):
    lo_x, lo_xo, hi_x, hi_xo, empty = _project_first(rows)
    if empty:
        return "infeasible", None, None, None
    if lo_x is None or hi_x is None:
        raise Fail("limit-exceeded")
    x_start = _ceil_frac(lo_x)
    x_end = _floor_frac(hi_x)
    if lo_xo and x_start == lo_x:
        x_start += 1
    if hi_xo and x_end == hi_x:
        x_end -= 1
    if x_end - x_start > 1000:
        raise Fail("limit-exceeded")
    best = None
    best_pt = None
    ties = 0
    for xi in range(x_start, x_end + 1):
        xf = Fraction(xi)
        lo_y, lo_yo, hi_y, hi_yo, emp = _slice_second(rows, xf)
        if emp:
            continue
        if lo_y is None or hi_y is None:
            raise Fail("limit-exceeded")
        y_bot = _ceil_frac(lo_y)
        y_top = _floor_frac(hi_y)
        if lo_yo and y_bot == lo_y:
            y_bot += 1
        if hi_yo and y_top == hi_y:
            y_top -= 1
        if y_bot > y_top:
            continue
        dir_y = ob if side == "max" else -ob
        if dir_y > 0:
            yi = y_top
            col_ties = 1
        elif dir_y < 0:
            yi = y_bot
            col_ties = 1
        else:
            yi = y_bot
            col_ties = y_top - y_bot + 1
        val = oa * xf + ob * Fraction(yi) + oc
        if best is None:
            best = val
            best_pt = (xf, Fraction(yi))
            ties = col_ties
        else:
            cmp = (val > best) - (val < best)
            if side == "min":
                cmp = -cmp
            if cmp > 0:
                best = val
                best_pt = (xf, Fraction(yi))
                ties = col_ties
            elif cmp == 0:
                ties += col_ties
    if best is None:
        return "infeasible", None, None, None
    return "attained", best, best_pt, (ties == 1)


def _fmt_side(res):
    status, val, pt, uniq = res
    return (
        status,
        "" if val is None else rat_val(val),
        "" if pt is None else point_val(pt[0], pt[1]),
        "" if uniq is None else ("true" if uniq else "false"),
    )


def solve(ineq, expr, vars=("x", "y"), goal="both", domain="real"):
    """Giải bài toán tối ưu hàm mục tiêu tuyến tính trên miền ineq."""
    if isinstance(vars, str):
        vars_ = tuple(v.strip() for v in vars.split(","))
    else:
        vars_ = tuple(vars)
    if len(vars_) != 2:
        raise Fail("bad-input")
    if isinstance(ineq, str):
        ineq_list = [s.strip() for s in ineq.split(",") if s.strip()]
    else:
        ineq_list = list(ineq)
    if not ineq_list:
        raise Fail("bad-input")
    rows = [_parse_ineq(item, vars_) for item in ineq_list]
    oa, ob, oc = _parse_linear(expr, vars_)
    bounded, empty = _is_bounded(rows)
    vertices = [] if empty else _find_vertices(rows)
    vvals = [rat_val(oa * vx + ob * vy + oc) for vx, vy in vertices]
    goals = ("max", "min") if goal == "both" else (goal,)

    out = {
        "coeffs": list_val([rat_val(oa), rat_val(ob), rat_val(oc)]),
        "max-status": "",
        "max-value": "",
        "max-point": "",
        "max-unique": "",
        "min-status": "",
        "min-value": "",
        "min-point": "",
        "min-unique": "",
        "vertex-values": list_val(vvals),
    }

    if empty:
        for g in goals:
            out[f"{g}-status"] = "infeasible"
        return out

    if domain == "integer" and not bounded:
        raise Fail("limit-exceeded")

    for g in goals:
        if domain == "real":
            res = _solve_side_real(g, rows, oa, ob, oc, vertices)
        else:
            res = _solve_side_int(g, rows, oa, ob, oc)
        st, val, pt, uniq = _fmt_side(res)
        out[f"{g}-status"] = st
        out[f"{g}-value"] = val
        out[f"{g}-point"] = pt
        out[f"{g}-unique"] = uniq
    return out


def setup(cid, inputs):
    """Tạo và giải Region r0 trước khi gọi LPSolveObjective."""
    ineq = inputs["ineq"]
    ineq_str = ", ".join(ineq) if not isinstance(ineq, str) else ineq
    parts = [f"id = r0", f"ineq = {{{ineq_str}}}"]
    if inputs.get("vars") and tuple(inputs["vars"]) != ("x", "y"):
        v = ", ".join(inputs["vars"])
        parts.append(f"vars = {{{v}}}")
    return [f"\\LPSolveRegion{{{', '.join(parts)}}}"]


def keys(inputs):
    """Chữ của các khóa nhập Objective (dùng Region `r0` do setup() giải)."""
    parts = ["region = r0", f"expr = {{{inputs['expr']}}}"]
    if inputs.get("vars") and tuple(inputs["vars"]) != ("x", "y"):
        v = ", ".join(inputs["vars"])
        parts.append(f"vars = {{{v}}}")
    if inputs.get("goal") and inputs["goal"] != "both":
        parts.append(f"goal = {inputs['goal']}")
    if inputs.get("domain") and inputs["domain"] != "real":
        parts.append(f"domain = {inputs['domain']}")
    return ", ".join(parts)


EDGE = [
    # Miền tam giác bị chặn, cực trị duy nhất
    {
        "ineq": ["x >= 0", "y >= 0", "x + y <= 4"],
        "expr": "3x + 2y",
    },
    # Nhiều điểm tối ưu trên một cạnh
    {
        "ineq": ["x >= 0", "y >= 0", "x + y <= 4"],
        "expr": "2x + 2y",
    },
    # Hàm mục tiêu hằng số
    {
        "ineq": ["x >= 0", "x <= 2", "y >= 0", "y <= 3"],
        "expr": "5",
    },
    # Miền rỗng (vô nghiệm)
    {
        "ineq": ["x <= 0", "x >= 2", "y >= 0"],
        "expr": "x + y",
    },
    # Miền không bị chặn
    {
        "ineq": ["x >= 0", "y >= 0"],
        "expr": "x + y",
    },
    # Bất phương trình chặt (unattained)
    {
        "ineq": ["x > 0", "x < 3", "y >= 0", "y <= 2"],
        "expr": "x",
    },
    # Miền chỉ một điểm
    {
        "ineq": ["x >= 1", "x <= 1", "y >= 2", "y <= 2"],
        "expr": "3x - 4y + 5",
    },
    # Chỉ tìm max
    {
        "ineq": ["x >= 0", "y >= 0", "x + 2y <= 6"],
        "expr": "x + y",
        "goal": "max",
    },
    # Chỉ tìm min
    {
        "ineq": ["x >= 0", "y >= 0", "x + 2y <= 6"],
        "expr": "2x - y",
        "goal": "min",
    },
    # Miền nguyên (integer)
    {
        "ineq": ["x >= 0", "y >= 0", "2x + 3y <= 7"],
        "expr": "x + y",
        "domain": "integer",
    },
    # Miền nguyên rỗng
    {
        "ineq": ["x >= 1/4", "x <= 3/4", "y >= 0", "y <= 1"],
        "expr": "x + y",
        "domain": "integer",
    },
    # Biến tùy chỉnh
    {
        "ineq": ["a >= 0", "b >= 0", "a + b <= 3"],
        "expr": "4a - b + 2",
        "vars": ("a", "b"),
    },
    # Hệ số hữu tỉ
    {
        "ineq": ["x >= 0", "y >= 0", "x + y <= 5"],
        "expr": "1/2x - 3/4y + 1/3",
    },
]

EXAMPLES = [
    (
        {"ineq": ["x >= 0", "y >= 0", "x + y <= 4"], "expr": "3x + 2y"},
        {
            "coeffs": "3, 2, 0",
            "max-status": "attained",
            "max-value": "12",
            "max-point": "(4, 0)",
            "max-unique": "true",
            "min-status": "attained",
            "min-value": "0",
            "min-point": "(0, 0)",
            "min-unique": "true",
            "vertex-values": "0, 8, 12",
        },
    ),
    (
        {"ineq": ["x <= 0", "x >= 2", "y >= 0"], "expr": "x + y"},
        {
            "coeffs": "1, 1, 0",
            "max-status": "infeasible",
            "max-value": "",
            "max-point": "",
            "max-unique": "",
            "min-status": "infeasible",
            "min-value": "",
            "min-point": "",
            "min-unique": "",
            "vertex-values": "",
        },
    ),
    (
        {"ineq": ["x >= 0", "y >= 0"], "expr": "x + y"},
        {
            "coeffs": "1, 1, 0",
            "max-status": "unbounded",
            "max-value": "",
            "max-point": "",
            "max-unique": "",
            "min-status": "attained",
            "min-value": "0",
            "min-point": "(0, 0)",
            "min-unique": "true",
            "vertex-values": "0",
        },
    ),
    (
        {
            "ineq": ["x > 0", "x < 3", "y >= 0", "y <= 2"],
            "expr": "x",
        },
        {
            "coeffs": "1, 0, 0",
            "max-status": "unattained",
            "max-value": "3",
            "max-point": "",
            "max-unique": "",
            "min-status": "unattained",
            "min-value": "0",
            "min-point": "",
            "min-unique": "",
            "vertex-values": "0, 0, 3, 3",
        },
    ),
    (
        {
            "ineq": ["x >= 0", "y >= 0", "2x + 3y <= 7"],
            "expr": "x + y",
            "domain": "integer",
        },
        {
            "coeffs": "1, 1, 0",
            "max-status": "attained",
            "max-value": "3",
            "max-point": "(3, 0)",
            "max-unique": "false",
            "min-status": "attained",
            "min-value": "0",
            "min-point": "(0, 0)",
            "min-unique": "true",
            "vertex-values": "0, 7/3, 7/2",
        },
    ),
]


def _fmt_term(coef, var):
    if coef == 0:
        return ""
    if var == "":
        return f"{coef:+d}"
    if coef == 1:
        return f"+{var}"
    if coef == -1:
        return f"-{var}"
    return f"{coef:+d}{var}"


def _make_expr(a, b, c):
    s = _fmt_term(a, "x") + _fmt_term(b, "y") + _fmt_term(c, "")
    return s.lstrip("+") or "0"


def cases(rng, count):
    result = list(EDGE)
    while len(result) < count:
        kind = rng.randint(0, 4)
        if kind == 0:
            # Hình chữ nhật bị chặn
            x1 = rng.randint(-5, 2)
            x2 = x1 + rng.randint(1, 6)
            y1 = rng.randint(-5, 2)
            y2 = y1 + rng.randint(1, 6)
            ineq = [f"x >= {x1}", f"x <= {x2}", f"y >= {y1}", f"y <= {y2}"]
        elif kind == 1:
            # Tam giác góc phần tư thứ nhất
            a = rng.randint(1, 4)
            b = rng.randint(1, 4)
            c = rng.randint(2, 12)
            ineq = ["x >= 0", "y >= 0", f"{a}x + {b}y <= {c}"]
        elif kind == 2:
            # Đa giác 4 cạnh
            c1 = rng.randint(4, 10)
            c2 = rng.randint(4, 10)
            ineq = [
                "x >= 0",
                "y >= 0",
                f"x + 2y <= {c1}",
                f"2x + y <= {c2}",
            ]
        elif kind == 3:
            # Miền không bị chặn
            ineq = [
                f"x >= {rng.randint(-2, 3)}",
                f"y >= {rng.randint(-2, 3)}",
            ]
        else:
            # Có bất phương trình chặt
            x1 = rng.randint(0, 2)
            x2 = x1 + rng.randint(2, 5)
            ineq = [
                f"x > {x1}",
                f"x <= {x2}",
                "y >= 0",
                f"y < {rng.randint(2, 5)}",
            ]
        oa = rng.randint(-5, 5)
        ob = rng.randint(-5, 5)
        oc = rng.randint(-4, 4)
        goal = rng.choice(["both", "max", "min"])
        domain = "integer" if kind in (0, 1, 2) and rng.random() < 0.25 else "real"
        result.append(
            {
                "ineq": ineq,
                "expr": _make_expr(oa, ob, oc),
                "goal": goal,
                "domain": domain,
            }
        )
    return result


if __name__ == "__main__":
    cli(sys.modules[__name__])
