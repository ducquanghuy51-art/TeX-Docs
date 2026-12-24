"""Oracle của System (fastlinalg). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, list_val, rat_text, rat_val  # noqa: E402

OBJECT = "System"
COMMAND = "LPSolveSystem"
FIELDS = [
    "status",
    "rank",
    "rank-augmented",
    "det",
    "solution",
    "cramer-dets",
    "inverse",
    "free-vars",
    "general-solution",
    "det-polys",
    "generic-status",
    "cases",
]

_NUM_RE = r"\d+(?:\.\d+|/0*[1-9]\d*)?"
_TERM_SPLIT_RE = re.compile(r"[+\-]?(?:\([^()]*\)|[^+\-()])+")
_INNER_SPLIT_RE = re.compile(r"[+\-]?[^+\-]+")
_LETTER_TERM_RE = re.compile(
    rf"^([+-]?)(?:(\([^()]+\)|{_NUM_RE}|[A-Za-z])\*?)?([A-Za-z])$"
)
_CONST_TERM_RE = re.compile(rf"^([+-]?)(\([^()]+\)|{_NUM_RE})$")
_INNER_NUM_RE = re.compile(rf"^([+-]?)({_NUM_RE})$")
_INNER_PARAM_RE = re.compile(rf"^([+-]?)(?:({_NUM_RE})\*?)?([A-Za-z])$")


def _to_frac(text):
    if "/" in text:
        n, d = text.split("/", 1)
        return Fraction(int(n), int(d))
    return Fraction(text)


def _fmt_surd(p, q, r):
    val = rat_val(Fraction(p, q))
    return val if r == 1 else f"{val}*sqrt({r})"


def _fmt_poly(coeffs, var):
    parts = []
    for k, c in enumerate(coeffs):
        if c == 0:
            continue
        mag = abs(c)
        sign = "-" if c < 0 else "+"
        if k == 0:
            body = rat_val(mag)
        elif k == 1:
            body = var if mag == 1 else f"{rat_val(mag)}*{var}"
        else:
            body = f"{var}^{k}" if mag == 1 else f"{rat_val(mag)}*{var}^{k}"
        if not parts:
            parts.append(f"-{body}" if sign == "-" else body)
        else:
            parts.append(f" {sign} {body}")
    return "".join(parts) if parts else "0"


def _fmt_linear(const, terms):
    parts = []
    if const != 0:
        parts.append(rat_val(const))
    for name, c in terms:
        if c == 0:
            continue
        mag = abs(c)
        sign = "-" if c < 0 else "+"
        body = name if mag == 1 else f"{rat_val(mag)}*{name}"
        if not parts:
            parts.append(f"-{body}" if sign == "-" else body)
        else:
            parts.append(f" {sign} {body}")
    return "".join(parts) if parts else "0"


def _split_list(val):
    if isinstance(val, (list, tuple)):
        return [str(x).strip() for x in val if str(x).strip()]
    return [x.strip() for x in str(val).split(",") if x.strip()]


def _parse_coeff(raw, param, var_set):
    if not raw:
        return Fraction(1), Fraction(0)
    if raw.startswith("(") and raw.endswith(")"):
        raw = raw[1:-1]
    parts = _INNER_SPLIT_RE.findall(raw)
    if "".join(parts) != raw:
        raise Fail("bad-input")
    a, b = Fraction(0), Fraction(0)
    for part in parts:
        m = _INNER_NUM_RE.match(part)
        if m:
            v = _to_frac(m.group(2))
            a += -v if m.group(1) == "-" else v
            continue
        m = _INNER_PARAM_RE.match(part)
        if not m:
            raise Fail("bad-input")
        letter = m.group(3)
        if letter != param:
            raise Fail("bad-input")
        v = _to_frac(m.group(2)) if m.group(2) else Fraction(1)
        b += -v if m.group(1) == "-" else v
    return a, b


def _parse_equation(eq_text, vars_list, param):
    s = re.sub(r"\s+", "", eq_text)
    if s.count("=") != 1:
        raise Fail("bad-input")
    lhs, rhs = s.split("=", 1)
    if not lhs or not rhs:
        raise Fail("bad-input")
    var_set = set(vars_list)
    coeffs = {v: [Fraction(0), Fraction(0)] for v in vars_list}
    const = [Fraction(0), Fraction(0)]
    for side_sign, side in ((1, lhs), (-1, rhs)):
        terms = _TERM_SPLIT_RE.findall(side)
        if "".join(terms) != side:
            raise Fail("bad-input")
        for term in terms:
            m = _LETTER_TERM_RE.match(term)
            if m:
                sgn = -side_sign if m.group(1) == "-" else side_sign
                a, b = _parse_coeff(m.group(2) or "", param, var_set)
                letter = m.group(3)
                if param and letter == param:
                    if b != 0:
                        raise Fail("bad-input")
                    const[1] += sgn * a
                elif letter in var_set:
                    coeffs[letter][0] += sgn * a
                    coeffs[letter][1] += sgn * b
                else:
                    raise Fail("bad-input")
                continue
            m = _CONST_TERM_RE.match(term)
            if not m:
                raise Fail("bad-input")
            sgn = -side_sign if m.group(1) == "-" else side_sign
            a, b = _parse_coeff(m.group(2), param, var_set)
            const[0] += sgn * a
            const[1] += sgn * b
    return coeffs, [-const[0], -const[1]]


def _infer_vars(eqs, param):
    found = []
    for eq in eqs:
        for ch in eq:
            if ch.isalpha() and ch != param and ch not in found:
                found.append(ch)
    return sorted(found)


def _rref(mat, n):
    """Gauss-Jordan trên ma trận m x w, pivot trong n cột đầu."""
    m = len(mat)
    w = len(mat[0]) if m else 0
    rows = [list(r) for r in mat]
    pivots = {}
    rank = 0
    det = Fraction(1)
    for col in range(n):
        if rank >= m:
            break
        found = -1
        for r in range(rank, m):
            if rows[r][col] != 0:
                found = r
                break
        if found == -1:
            continue
        if found != rank:
            rows[rank], rows[found] = rows[found], rows[rank]
            det = -det
        piv = rows[rank][col]
        det *= piv
        rows[rank] = [x / piv for x in rows[rank]]
        for r in range(m):
            if r != rank and rows[r][col] != 0:
                fac = rows[r][col]
                rows[r] = [rows[r][c] - fac * rows[rank][c] for c in range(w)]
        pivots[col] = rank
        rank += 1
    if rank < n:
        det = Fraction(0)
    rank_aug = rank
    for r in range(rank, m):
        if rows[r][n] != 0:
            rank_aug = rank + 1
            break
    if rank_aug > rank:
        status = "none"
    elif rank == n:
        status = "unique"
    else:
        status = "infinite"
    return rows, pivots, rank, rank_aug, det, status


def _solve_numeric(parsed, vars_list, method):
    m = len(parsed)
    n = len(vars_list)
    mat = []
    for coeffs, rhs in parsed:
        row = [coeffs[v][0] for v in vars_list] + [rhs[0]]
        mat.append(row)
    if method == "inverse":
        for i in range(m):
            mat[i].extend(Fraction(1 if i == j else 0) for j in range(n))
    rows, pivots, rank, rank_aug, det, status = _rref(mat, n)
    if method != "gauss" and (status != "unique" or m != n):
        raise Fail("bad-input")
    out = {
        "status": status,
        "rank": str(rank),
        "rank-augmented": str(rank_aug),
        "det": rat_val(det) if m == n else "0",
        "solution": "",
        "cramer-dets": "",
        "inverse": "",
        "free-vars": "",
        "general-solution": "",
        "det-polys": "",
        "generic-status": "",
        "cases": "",
    }
    if status == "unique":
        sol = [rows[i][n] for i in range(n)]
        out["solution"] = list_val(rat_val(x) for x in sol)
        if method == "cramer":
            out["cramer-dets"] = list_val(rat_val(det * x) for x in sol)
        elif method == "inverse":
            inv_items = []
            for i in range(n):
                for j in range(n):
                    inv_items.append(rat_val(rows[i][n + 1 + j]))
            out["inverse"] = list_val(inv_items)
    elif status == "infinite":
        free_cols = [c for c in range(n) if c not in pivots]
        out["free-vars"] = list_val(vars_list[c] for c in free_cols)
        gen = []
        for c in range(n):
            if c not in pivots:
                gen.append(vars_list[c])
            else:
                r = pivots[c]
                terms = [(vars_list[fc], -rows[r][fc]) for fc in free_cols]
                gen.append(_fmt_linear(rows[r][n], terms))
        out["general-solution"] = list_val(gen)
    return out


def _poly_det(a, b, c, d):
    """(a0+a1*m)(b0+b1*m) - (c0+c1*m)(d0+d1*m)."""
    return [
        a[0] * b[0] - c[0] * d[0],
        a[0] * b[1] + a[1] * b[0] - c[0] * d[1] - c[1] * d[0],
        a[1] * b[1] - c[1] * d[1],
    ]


def _sqrt_exact_rat(frac):
    """Trả (p, q, r) với sqrt(frac) = (p/q)*sqrt(r), r squarefree."""
    num, den = frac.numerator, frac.denominator
    if num < 0:
        raise Fail("bad-input")
    if len(str(num) + str(den)) > 9:
        raise Fail("limit-exceeded")
    if num == 0:
        return 0, 1, 1
    rem = num * den
    outside = 1
    d = 2
    while d * d <= rem:
        sq = d * d
        while rem % sq == 0:
            rem //= sq
            outside *= d
        d += 1
    g = math.gcd(outside, den)
    return outside // g, den // g, rem


def _poly_roots(poly):
    """Trả list các tuple (u, (p, q, r), poly) với u là Fraction, p/q*sqrt(r)."""
    c0, c1, c2 = poly
    roots = []
    if c2 == 0:
        if c1 != 0:
            u = -c0 / c1
            roots.append((u, None, poly))
        return roots
    disc = c1 * c1 - 4 * c0 * c2
    if disc < 0:
        return roots
    sp, sq, sr = _sqrt_exact_rat(disc)
    two_a = 2 * c2
    mid = -c1 / two_a
    scaled = Fraction(sp, sq) / abs(two_a)
    if sr == 1:
        roots.append((mid - scaled, None, poly))
        if scaled != 0:
            roots.append((mid + scaled, None, poly))
    else:
        if mid != 0:
            raise Fail("not-exact")
        roots.append((mid, (-scaled.numerator, scaled.denominator, sr), poly))
        roots.append((mid, (scaled.numerator, scaled.denominator, sr), poly))
    return roots


def _eval_lin(pair, m):
    return pair[0] + pair[1] * m


def _root_sort_key(item):
    u, surd, _ = item
    if surd is None:
        return float(u)
    p, q, r = surd
    return float(u) + (p / q) * math.sqrt(r)


def _is_multiple(poly, ref):
    return poly[0] * ref[2] == poly[2] * ref[0] and poly[1] * ref[2] == poly[2] * ref[1]


def _solve_parametric(parsed, vars_list, param):
    if len(parsed) != 2 or len(vars_list) != 2:
        raise Fail("bad-input")
    x_name, y_name = vars_list[0], vars_list[1]
    a1, b1, c1 = parsed[0][0][x_name], parsed[0][0][y_name], parsed[0][1]
    a2, b2, c2 = parsed[1][0][x_name], parsed[1][0][y_name], parsed[1][1]
    pd = _poly_det(a1, b2, a2, b1)
    px = _poly_det(c1, b2, c2, b1)
    py = _poly_det(a1, c2, a2, c1)

    seen = set()
    cands = []

    def add_roots(poly):
        for u, surd, ref in _poly_roots(poly):
            key = (u, surd)
            if key not in seen:
                seen.add(key)
                cands.append((u, surd, ref))

    if pd == [0, 0, 0]:
        add_roots(px)
        add_roots(py)
        for entry in (a1, b1, c1, a2, b2, c2):
            add_roots([entry[0], entry[1], Fraction(0)])
        sample = 0
        while (Fraction(sample), None) in seen:
            sample += 1
        sval = Fraction(sample)
        smat = [
            [_eval_lin(a1, sval), _eval_lin(b1, sval), _eval_lin(c1, sval)],
            [_eval_lin(a2, sval), _eval_lin(b2, sval), _eval_lin(c2, sval)],
        ]
        _, _, gen_rank, _, _, gen_status = _rref(smat, 2)
    else:
        gen_status = "unique"
        gen_rank = 2
        add_roots(pd)

    cands.sort(key=_root_sort_key)
    special = []
    for u, surd, ref in cands:
        if surd is None:
            mat = [
                [_eval_lin(a1, u), _eval_lin(b1, u), _eval_lin(c1, u)],
                [_eval_lin(a2, u), _eval_lin(b2, u), _eval_lin(c2, u)],
            ]
            _, _, r, _, _, st = _rref(mat, 2)
            if (st, r) != (gen_status, gen_rank):
                special.append(_fmt_surd(u.numerator, u.denominator, 1))
        else:
            r = 1
            if _is_multiple(px, ref) and _is_multiple(py, ref):
                st = "infinite"
            else:
                st = "none"
            if (st, r) != (gen_status, gen_rank):
                p, q, rad = surd
                special.append(_fmt_surd(p, q, rad))

    return {
        "status": "parametric",
        "rank": "0",
        "rank-augmented": "0",
        "det": "0",
        "solution": "",
        "cramer-dets": "",
        "inverse": "",
        "free-vars": "",
        "general-solution": "",
        "det-polys": list_val([_fmt_poly(pd, param), _fmt_poly(px, param), _fmt_poly(py, param)]),
        "generic-status": gen_status,
        "cases": list_val(special),
    }


def solve(eq, vars=None, param="", method="gauss"):
    eqs = _split_list(eq)
    if not eqs:
        raise Fail("missing-key")
    param = str(param).strip() if param else ""
    if param and (len(param) != 1 or not param.isalpha()):
        raise Fail("bad-input")
    vars_list = _split_list(vars) if vars else _infer_vars(eqs, param)
    if not vars_list:
        raise Fail("bad-input")
    for v in vars_list:
        if len(v) != 1 or not v.isalpha() or v == param:
            raise Fail("bad-input")
    if len(set(vars_list)) != len(vars_list):
        raise Fail("bad-input")
    method = str(method).strip() if method else "gauss"
    if method not in ("gauss", "cramer", "inverse"):
        raise Fail("bad-input")
    if param and method != "gauss":
        raise Fail("bad-input")
    parsed = [_parse_equation(e, vars_list, param) for e in eqs]
    if param:
        return _solve_parametric(parsed, vars_list, param)
    return _solve_numeric(parsed, vars_list, method)


def keys(inputs):
    parts = [f"eq = {{{inputs['eq']}}}"]
    if inputs.get("vars"):
        parts.append(f"vars = {{{inputs['vars']}}}")
    if inputs.get("param"):
        parts.append(f"param = {inputs['param']}")
    if inputs.get("method") and inputs["method"] != "gauss":
        parts.append(f"method = {inputs['method']}")
    return ", ".join(parts)


EDGE = [
    {"eq": "2x+y=5, x-y=1", "vars": "x, y", "method": "gauss"},
    {"eq": "2x+y=5, x-y=1", "vars": "x, y", "method": "cramer"},
    {"eq": "2x+y=5, x-y=1", "vars": "x, y", "method": "inverse"},
    {"eq": "x+y=2, 2x+2y=5", "vars": "x, y", "method": "gauss"},
    {"eq": "x+y=2, 2x+2y=4", "vars": "x, y", "method": "gauss"},
    {"eq": "x+y+z=6, 2x-y+z=3, x+2y-z=2", "vars": "x, y, z", "method": "gauss"},
    {"eq": "x+y+z=6, 2x-y+z=3, x+2y-z=2", "vars": "x, y, z", "method": "cramer"},
    {"eq": "x+y+z=6, 2x-y+z=3, x+2y-z=2", "vars": "x, y, z", "method": "inverse"},
    {"eq": "x+2y=3", "vars": "x, y", "method": "gauss"},
    {"eq": "mx+y=2, x+my=2", "vars": "x, y", "param": "m"},
    {"eq": "mx+2y=1, x+my=1", "vars": "x, y", "param": "m"},
    {"eq": "mx+y=1, x+y=2", "vars": "x, y", "param": "m"},
    {"eq": "mx+2y=m, 2x+my=2", "vars": "x, y", "param": "m"},
    {"eq": "mx+2y=0, x+my=0", "vars": "x, y", "param": "m"},
    {"eq": "0x+0y=0, 0x+0y=0", "vars": "x, y", "method": "gauss"},
]

_EMPTY = {
    "status": "",
    "rank": "0",
    "rank-augmented": "0",
    "det": "0",
    "solution": "",
    "cramer-dets": "",
    "inverse": "",
    "free-vars": "",
    "general-solution": "",
    "det-polys": "",
    "generic-status": "",
    "cases": "",
}

EXAMPLES = [
    (
        {"eq": "2x+y=5, x-y=1", "vars": "x, y", "method": "gauss"},
        {**_EMPTY, "status": "unique", "rank": "2", "rank-augmented": "2", "det": "-3", "solution": "2, 1"},
    ),
    (
        {"eq": "2x+y=5, x-y=1", "vars": "x, y", "method": "cramer"},
        {
            **_EMPTY,
            "status": "unique",
            "rank": "2",
            "rank-augmented": "2",
            "det": "-3",
            "solution": "2, 1",
            "cramer-dets": "-6, -3",
        },
    ),
    (
        {"eq": "x+y=2, 2x+2y=5", "vars": "x, y", "method": "gauss"},
        {**_EMPTY, "status": "none", "rank": "1", "rank-augmented": "2", "det": "0"},
    ),
    (
        {"eq": "x+y=2, 2x+2y=4", "vars": "x, y", "method": "gauss"},
        {
            **_EMPTY,
            "status": "infinite",
            "rank": "1",
            "rank-augmented": "1",
            "det": "0",
            "free-vars": "y",
            "general-solution": "2 - y, y",
        },
    ),
    (
        {"eq": "mx+y=2, x+my=2", "vars": "x, y", "param": "m"},
        {
            **_EMPTY,
            "status": "parametric",
            "det-polys": "-1 + m^2, -2 + 2*m, -2 + 2*m",
            "generic-status": "unique",
            "cases": "-1, 1",
        },
    ),
]


def _fmt_term(coef, var, first):
    if coef == 0:
        return ""
    sign = "-" if coef < 0 else ("" if first else "+")
    mag = abs(coef)
    if mag == 1 and var:
        return f"{sign}{var}"
    return f"{sign}{mag}{var}"


def _build_eq(coefs, rhs, vars_list):
    parts = []
    for c, v in zip(coefs, vars_list):
        t = _fmt_term(c, v, not parts)
        if t:
            parts.append(t)
    lhs = "".join(parts) if parts else "0"
    return f"{lhs}={rhs}"


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        kind = rng.random()
        if kind < 0.7:
            n = 2 if rng.random() < 0.7 else 3
            vars_list = ["x", "y", "z"][:n]
            eqs = [
                _build_eq([rng.randint(-5, 5) for _ in range(n)], rng.randint(-6, 6), vars_list)
                for _ in range(n)
            ]
            method = rng.choice(["gauss", "gauss", "cramer", "inverse"])
            item = {"eq": ", ".join(eqs), "vars": ", ".join(vars_list), "method": method}
            try:
                solve(**item)
            except Fail:
                item["method"] = "gauss"
            out.append(item)
        else:
            # Hệ 2x2 chứa tham số m với hệ số nhỏ, tránh nghiệm vô tỉ lệch tâm
            a1 = rng.choice(["m", "2m", "1", "-1", "2", "0"])
            b1 = rng.choice(["1", "-1", "2", "m", "0"])
            c1 = str(rng.randint(-3, 3))
            a2 = rng.choice(["1", "-1", "2", "m", "0"])
            b2 = rng.choice(["m", "2m", "1", "-1", "2", "0"])
            c2 = str(rng.randint(-3, 3))
            eq = f"{a1}x+{b1}y={c1}, {a2}x+{b2}y={c2}".replace("+-", "-")
            item = {"eq": eq, "vars": "x, y", "param": "m"}
            try:
                solve(**item)
                out.append(item)
            except Fail:
                continue
    return out[:count]


if __name__ == "__main__":
    cli(sys.modules[__name__])
