"""Oracle của Events (fastprob). Viết từ định nghĩa toán (luật T11)."""
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, list_val, rat_text, rat_val  # noqa: E402

OBJECT = "Events"
COMMAND = "ProbSolveEvents"
FIELDS = [
    "names",
    "regions",
    "region-probs",
    "is-independent",
    "is-exclusive",
    "p-union",
    "p-neither",
    "p-given",
    "query-prob",
    "query-regions",
]

_LETTER_MASK = {"A": 1, "B": 2, "C": 4}
_TOKEN_RE = re.compile(r"\(|\)|\band\b|\bor\b|\bnot\b|\b[ABC]\b")
_SHAPE_RE = re.compile(r"^(?:\s*(?:\(|\)|\band\b|\bor\b|\bnot\b|\b[ABC]\b)\s*)+$")
_NUM_RE = re.compile(r"^[+-]?\d+(?:/\d+)?$|^[+-]?\d+\.\d+$")


def _parse_rat(raw):
    if isinstance(raw, Fraction):
        val = raw
    elif isinstance(raw, bool):
        raise Fail("bad-input")
    elif isinstance(raw, int):
        val = Fraction(raw)
    elif isinstance(raw, str):
        s = raw.strip()
        if not s or not _NUM_RE.match(s):
            raise Fail("bad-input")
        try:
            val = Fraction(s)
        except (ValueError, ZeroDivisionError):
            raise Fail("bad-input")
    else:
        raise Fail("bad-input")
    if val < 0 or val > 1:
        raise Fail("bad-input")
    return val


def _parse_bool(val, default=False):
    if val is None:
        return default
    if isinstance(val, bool):
        return val
    s = str(val).strip().lower()
    if s in ("true", "1", "yes"):
        return True
    if s in ("false", "0", "no", ""):
        return False
    raise Fail("bad-input")


def _parse_count(val):
    if val is None:
        return 2
    if isinstance(val, Fraction):
        if val.denominator != 1:
            raise Fail("bad-input")
        n = val.numerator
    elif isinstance(val, int) and not isinstance(val, bool):
        n = val
    elif isinstance(val, str):
        s = val.strip()
        if not re.fullmatch(r"\d+", s):
            raise Fail("bad-input")
        n = int(s)
    else:
        raise Fail("bad-input")
    if n not in (2, 3):
        raise Fail("bad-input")
    return n


def _parse_names(names, count):
    default = ["A", "B"] if count == 2 else ["A", "B", "C"]
    if names is None:
        return default
    if isinstance(names, str):
        parts = [p.strip() for p in names.split(",") if p.strip()]
    elif isinstance(names, (list, tuple)):
        parts = [str(p).strip() for p in names if str(p).strip()]
    else:
        raise Fail("bad-input")
    if not parts:
        return default
    if len(parts) != count:
        raise Fail("bad-input")
    return parts


def _mask_of_events(expr, count):
    parts = [p.strip() for p in expr.split("&")]
    if not parts or any(not p for p in parts):
        raise Fail("bad-input")
    mask = 0
    for p in parts:
        if p not in _LETTER_MASK:
            raise Fail("bad-input")
        bit = _LETTER_MASK[p]
        if count == 2 and bit == 4:
            raise Fail("bad-input")
        mask |= bit
    return mask


def _parse_event_probs(event_probs, count):
    if isinstance(event_probs, str):
        raw_items = [c.strip() for c in event_probs.split(",") if c.strip()]
    elif isinstance(event_probs, dict):
        raw_items = [f"{k}:{v}" for k, v in event_probs.items()]
    else:
        raise Fail("bad-input")
    if not raw_items:
        raise Fail("bad-input")

    single = {}
    eqs = []
    full = (1 << count) - 1
    for item in raw_items:
        if ":" not in item:
            raise Fail("bad-input")
        k, v = item.split(":", 1)
        key = re.sub(r"\s+", "", k)
        val = _parse_rat(v)
        if key == "union":
            eqs.append((full, 0, Fraction(0), val, "union"))
        elif "|" in key:
            parts = key.split("|")
            if len(parts) != 2 or not parts[0] or not parts[1]:
                raise Fail("bad-input")
            mx = _mask_of_events(parts[0], count)
            my = _mask_of_events(parts[1], count)
            eqs.append((mx | my, my, val, Fraction(0), "cond"))
        else:
            m = _mask_of_events(key, count)
            eqs.append((m, 0, Fraction(0), val, "mask"))
            if m in (1, 2, 4):
                single[m] = val
    return single, eqs


def _make_row(n, m1, m2, coef, rhs):
    row = [Fraction(0)] * (n + 1)
    for r in range(n):
        c1 = Fraction(1) if (m1 & r) == m1 and m1 != 0 else Fraction(0)
        if m1 == -1:
            c1 = Fraction(1) if r != 0 else Fraction(0)
        elif m1 == 0:
            c1 = Fraction(1)
        c2 = Fraction(1) if (m2 & r) == m2 and m2 != 0 else Fraction(0)
        row[r] = c1 - coef * c2
    row[n] = rhs
    return row


def _gauss_jordan(rows, n):
    m = len(rows)
    for col in range(n):
        pivot = -1
        for r in range(col, m):
            if rows[r][col] != 0:
                pivot = r
                break
        if pivot < 0:
            raise Fail("bad-input")
        if pivot != col:
            rows[col], rows[pivot] = rows[pivot], rows[col]
        fac = rows[col][col]
        rows[col] = [x / fac for x in rows[col]]
        for r in range(m):
            if r == col:
                continue
            f = rows[r][col]
            if f != 0:
                rows[r] = [rows[r][c] - f * rows[col][c] for c in range(n + 1)]
    for r in range(n, m):
        if rows[r][n] != 0:
            raise Fail("bad-input")
    sol = [rows[i][n] for i in range(n)]
    for p in sol:
        if p < 0 or p > 1:
            raise Fail("bad-input")
    return sol


def _parse_expr(expr, count):
    if expr is None:
        return None
    s = str(expr).strip()
    if not s:
        return None
    if not _SHAPE_RE.match(s):
        raise Fail("bad-input")
    tokens = _TOKEN_RE.findall(s)
    expect_op = True
    depth = 0
    out = []
    for tok in tokens:
        if expect_op:
            if tok == "not":
                out.append("not")
            elif tok == "(":
                depth += 1
                out.append("(")
            elif tok in ("A", "B") or (tok == "C" and count == 3):
                out.append(tok)
                expect_op = False
            else:
                raise Fail("bad-input")
        else:
            if tok in ("and", "or"):
                out.append(tok)
                expect_op = True
            elif tok == ")":
                depth -= 1
                if depth < 0:
                    raise Fail("bad-input")
                out.append(")")
            else:
                raise Fail("bad-input")
    if expect_op or depth != 0:
        raise Fail("bad-input")
    return out


def _eval_expr(tokens, mask):
    env = {
        "A": bool(mask & 1),
        "B": bool(mask & 2),
        "C": bool(mask & 4),
    }
    pos = [0]

    def parse_or():
        val = parse_and()
        while pos[0] < len(tokens) and tokens[pos[0]] == "or":
            pos[0] += 1
            rhs = parse_and()
            val = val or rhs
        return val

    def parse_and():
        val = parse_not()
        while pos[0] < len(tokens) and tokens[pos[0]] == "and":
            pos[0] += 1
            rhs = parse_not()
            val = val and rhs
        return val

    def parse_not():
        if tokens[pos[0]] == "not":
            pos[0] += 1
            return not parse_not()
        if tokens[pos[0]] == "(":
            pos[0] += 1
            val = parse_or()
            pos[0] += 1
            return val
        tok = tokens[pos[0]]
        pos[0] += 1
        return env[tok]

    return parse_or()


def _bitstr(mask, count):
    bits = f"{mask & 1}{(mask >> 1) & 1}"
    if count == 3:
        bits += f"{(mask >> 2) & 1}"
    return bits


def _mask_sum(sol, mask):
    return sum(sol[r] for r in range(len(sol)) if (mask & r) == mask)


def solve(
    count=None,
    names=None,
    **kwargs,
):
    event_probs = kwargs.get("event-probs", kwargs.get("event_probs"))
    independent = kwargs.get("independent", False)
    exclusive = kwargs.get(
        "mutually-exclusive", kwargs.get("mutually_exclusive", False)
    )
    query = kwargs.get("query")
    given = kwargs.get("given")

    if event_probs is None:
        raise Fail("bad-input")

    c = _parse_count(count)
    n = 1 << c
    ev_names = _parse_names(names, c)
    ind_flag = _parse_bool(independent)
    exc_flag = _parse_bool(exclusive)

    single, eqs = _parse_event_probs(event_probs, c)
    rows = [_make_row(n, 0, 0, Fraction(0), Fraction(1))]
    for m1, m2, coef, rhs, kind in eqs:
        if kind == "union":
            rows.append(_make_row(n, -1, 0, Fraction(0), rhs))
        else:
            rows.append(_make_row(n, m1, m2, coef, rhs))

    check_masks = [3] if c == 2 else [3, 5, 6, 7]
    if exc_flag:
        for m in check_masks:
            if m < 7:
                rows.append(_make_row(n, m, 0, Fraction(0), Fraction(0)))
    if ind_flag:
        for m in check_masks:
            prod = Fraction(1)
            for bit in (1, 2, 4):
                if m & bit:
                    if bit not in single:
                        raise Fail("bad-input")
                    prod *= single[bit]
            rows.append(_make_row(n, m, 0, Fraction(0), prod))

    sol = _gauss_jordan(rows, n)

    p_neither = sol[0]
    p_union = Fraction(1) - p_neither

    p_single = {bit: _mask_sum(sol, bit) for bit in (1, 2, 4) if bit < n}
    is_ind = True
    is_exc = True
    for m in check_masks:
        s = _mask_sum(sol, m)
        prod = Fraction(1)
        for bit in (1, 2, 4):
            if m & bit:
                prod *= p_single[bit]
        if s != prod:
            is_ind = False
        if m < 7 and s != 0:
            is_exc = False

    q_toks = _parse_expr(query, c)
    g_toks = _parse_expr(given, c)

    if g_toks is not None:
        den = sum(sol[r] for r in range(n) if _eval_expr(g_toks, r))
        if den == 0:
            raise Fail("zero-division")
        p_given_str = rat_val(den)
    else:
        den = Fraction(1)
        p_given_str = ""

    if q_toks is not None:
        num = Fraction(0)
        q_regs = []
        for r in range(n):
            if g_toks is None or _eval_expr(g_toks, r):
                if _eval_expr(q_toks, r):
                    num += sol[r]
                    q_regs.append(_bitstr(r, c))
        q_prob_str = rat_val(num / den)
        q_regs_str = list_val(q_regs)
    else:
        q_prob_str = ""
        q_regs_str = ""

    return {
        "names": list_val(ev_names),
        "regions": str(n),
        "region-probs": list_val(rat_val(p) for p in sol),
        "is-independent": "true" if is_ind else "false",
        "is-exclusive": "true" if is_exc else "false",
        "p-union": rat_val(p_union),
        "p-neither": rat_val(p_neither),
        "p-given": p_given_str,
        "query-prob": q_prob_str,
        "query-regions": q_regs_str,
    }


def keys(inputs):
    """Chữ của các khóa nhập, như người dùng viết."""
    parts = []
    if inputs.get("count") is not None:
        parts.append(f"count = {inputs['count']}")
    if inputs.get("names") is not None:
        nm = inputs["names"]
        if isinstance(nm, (list, tuple)):
            nm = ", ".join(nm)
        parts.append(f"names = {{{nm}}}")
    ep = inputs["event-probs"]
    if isinstance(ep, dict):
        ep_str = ", ".join(f"{k}:{rat_text(v)}" for k, v in ep.items())
    else:
        ep_str = str(ep)
    parts.append(f"event-probs = {{{ep_str}}}")
    if inputs.get("independent"):
        parts.append("independent = true")
    if inputs.get("mutually-exclusive"):
        parts.append("mutually-exclusive = true")
    if inputs.get("query") is not None:
        parts.append(f"query = {{{inputs['query']}}}")
    if inputs.get("given") is not None:
        parts.append(f"given = {{{inputs['given']}}}")
    return ", ".join(parts)


# Ca biên: luôn chạy, trước ca ngẫu nhiên.
EDGE = [
    {
        "event-probs": {"A": Fraction(1, 2), "B": Fraction(1, 3), "A&B": Fraction(1, 6)},
    },
    {
        "event-probs": {"A": Fraction(1, 2), "B": Fraction(1, 3)},
        "independent": True,
    },
    {
        "event-probs": {"A": Fraction(2, 5), "B": Fraction(1, 4)},
        "mutually-exclusive": True,
    },
    {
        "event-probs": {"A": Fraction(1, 2), "B": Fraction(1, 3), "A&B": Fraction(1, 6)},
        "query": "A or B",
    },
    {
        "event-probs": {"A": Fraction(1, 2), "B": Fraction(1, 3), "A&B": Fraction(1, 6)},
        "query": "A and not B",
        "given": "not B",
    },
    {
        "count": 2,
        "event-probs": {"A": Fraction(3, 5), "B": Fraction(1, 2), "A|B": Fraction(2, 5)},
        "query": "B and A",
    },
    {
        "count": 2,
        "event-probs": {"A": Fraction(0), "B": Fraction(0), "A&B": Fraction(0)},
        "query": "not A and not B",
    },
    {
        "count": 2,
        "event-probs": {"A": Fraction(1), "B": Fraction(1), "A&B": Fraction(1)},
        "query": "A and B",
    },
    {
        "count": 3,
        "event-probs": {
            "A": Fraction(1, 2),
            "B": Fraction(1, 2),
            "C": Fraction(1, 2),
        },
        "independent": True,
        "query": "(A or B) and not C",
    },
    {
        "count": 3,
        "event-probs": {
            "A": Fraction(1, 4),
            "B": Fraction(1, 4),
            "C": Fraction(1, 4),
        },
        "mutually-exclusive": True,
        "query": "A or C",
    },
    {
        "count": 3,
        "names": ["X", "Y", "Z"],
        "event-probs": {
            "A": Fraction(1, 2),
            "B": Fraction(1, 2),
            "C": Fraction(1, 2),
            "A&B": Fraction(1, 4),
            "A&C": Fraction(1, 4),
            "B&C": Fraction(1, 4),
            "A&B&C": Fraction(1, 8),
        },
        "query": "A",
        "given": "B or C",
    },
    # Ca lỗi
    {
        "event-probs": {"A": Fraction(1, 2), "B": Fraction(1, 3), "A&B": Fraction(1, 2)},
    },
    {
        "event-probs": {"A": Fraction(1, 2), "B": Fraction(1, 2)},
    },
    {
        "event-probs": {"A": Fraction(1), "B": Fraction(1), "A&B": Fraction(1)},
        "query": "A",
        "given": "not A",
    },
]

# Ví dụ tính tay: --self-test so solve() với chúng.
EXAMPLES = [
    (
        {"event-probs": {"A": Fraction(1, 2), "B": Fraction(1, 3), "A&B": Fraction(1, 6)}},
        {
            "names": "A, B",
            "regions": "4",
            "region-probs": "1/3, 1/3, 1/6, 1/6",
            "is-independent": "true",
            "is-exclusive": "false",
            "p-union": "2/3",
            "p-neither": "1/3",
            "p-given": "",
            "query-prob": "",
            "query-regions": "",
        },
    ),
    (
        {
            "event-probs": {"A": Fraction(2, 5), "B": Fraction(1, 4)},
            "mutually-exclusive": True,
            "query": "A or B",
        },
        {
            "names": "A, B",
            "regions": "4",
            "region-probs": "7/20, 2/5, 1/4, 0",
            "is-independent": "false",
            "is-exclusive": "true",
            "p-union": "13/20",
            "p-neither": "7/20",
            "p-given": "",
            "query-prob": "13/20",
            "query-regions": "10, 01, 11",
        },
    ),
    (
        {
            "event-probs": {"A": Fraction(1, 2), "B": Fraction(1, 3), "A&B": Fraction(1, 6)},
            "query": "A",
            "given": "A or B",
        },
        {
            "names": "A, B",
            "regions": "4",
            "region-probs": "1/3, 1/3, 1/6, 1/6",
            "is-independent": "true",
            "is-exclusive": "false",
            "p-union": "2/3",
            "p-neither": "1/3",
            "p-given": "2/3",
            "query-prob": "3/4",
            "query-regions": "10, 11",
        },
    ),
    (
        {
            "count": 3,
            "event-probs": {
                "A": Fraction(1, 2),
                "B": Fraction(1, 2),
                "C": Fraction(1, 2),
            },
            "independent": True,
        },
        {
            "names": "A, B, C",
            "regions": "8",
            "region-probs": "1/8, 1/8, 1/8, 1/8, 1/8, 1/8, 1/8, 1/8",
            "is-independent": "true",
            "is-exclusive": "false",
            "p-union": "7/8",
            "p-neither": "1/8",
            "p-given": "",
            "query-prob": "",
            "query-regions": "",
        },
    ),
    (
        {"event-probs": {"A": Fraction(1, 2), "B": Fraction(1, 3), "A&B": Fraction(1, 2)}},
        "bad-input",
    ),
    (
        {
            "event-probs": {"A": Fraction(1), "B": Fraction(1), "A&B": Fraction(1)},
            "query": "A",
            "given": "not A",
        },
        "zero-division",
    ),
]


def _rand_query(rng, c):
    vars_ = ["A", "B"] if c == 2 else ["A", "B", "C"]
    atoms = [rng.choice([v, f"not {v}"]) for v in vars_]
    if rng.random() < 0.4:
        return rng.choice(atoms)
    a, b = rng.sample(atoms, 2)
    op = rng.choice(["and", "or"])
    if c == 3 and rng.random() < 0.4:
        d = rng.choice(atoms)
        op2 = rng.choice(["and", "or"])
        return f"({a} {op} {b}) {op2} {d}"
    return f"{a} {op} {b}"


def _rand_case(rng):
    c = 2 if rng.random() < 0.65 else 3
    n = 1 << c
    weights = [rng.randint(0, 6) for _ in range(n)]
    if sum(weights) == 0:
        weights[0] = 1
    total = sum(weights)
    sol = [Fraction(w, total) for w in weights]

    def p_of(mask):
        return sum(sol[r] for r in range(n) if (mask & r) == mask)

    mode = rng.random()
    ca = {"count": c}
    if mode < 0.15:
        p1 = Fraction(rng.randint(0, 5), 5)
        p2 = Fraction(rng.randint(0, 5), 5)
        ep = {"A": p1, "B": p2}
        if c == 3:
            ep["C"] = Fraction(rng.randint(0, 5), 5)
        ca["event-probs"] = ep
        ca["independent"] = True
    elif mode < 0.25:
        if c == 2:
            a = rng.randint(0, 4)
            b = rng.randint(0, 5 - a)
            ca["event-probs"] = {"A": Fraction(a, 5), "B": Fraction(b, 5)}
        else:
            a = rng.randint(0, 3)
            b = rng.randint(0, 4 - a)
            d = rng.randint(0, 5 - a - b)
            ca["event-probs"] = {
                "A": Fraction(a, 5),
                "B": Fraction(b, 5),
                "C": Fraction(d, 5),
            }
        ca["mutually-exclusive"] = True
    else:
        if c == 2:
            ep = {"A": p_of(1), "B": p_of(2)}
            if rng.random() < 0.35:
                ep["union"] = Fraction(1) - sol[0]
            elif rng.random() < 0.5 and p_of(2) > 0:
                ep["A|B"] = p_of(3) / p_of(2)
            else:
                ep["A&B"] = p_of(3)
        else:
            ep = {
                "A": p_of(1),
                "B": p_of(2),
                "C": p_of(4),
                "A&B": p_of(3),
                "A&C": p_of(5),
                "B&C": p_of(6),
                "A&B&C": p_of(7),
            }
        ca["event-probs"] = ep

    # 6% ca lỗi (giao > biên)
    if mode >= 0.25 and rng.random() < 0.06:
        ca["event-probs"]["A&B"] = Fraction(1)

    if rng.random() < 0.7:
        ca["query"] = _rand_query(rng, c)
        if rng.random() < 0.4:
            ca["given"] = _rand_query(rng, c)
    return ca


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        out.append(_rand_case(rng))
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
