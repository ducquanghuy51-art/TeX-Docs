"""Oracle của Newton (fastprob). Viết từ định nghĩa toán (luật T11)."""
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, list_val, rat_val  # noqa: E402

OBJECT = "Newton"
COMMAND = "ProbSolveNewton"
FIELDS = [
    "n",
    "term-count",
    "other",
    "coeffs",
    "powers",
    "powers2",
    "found",
    "found-index",
    "found-coeff",
    "max-coeff",
    "max-coeff-index",
    "max-coeff-power",
]

_SHAPE_RE = re.compile(r"^\(([^()]*)\)\^(\d{1,3})$")
_SPLIT_RE = re.compile(
    r"^([+-]?(?:\^[+-]|[^+-])+)([+-](?:\^[+-]|[^+-])+)$"
)
_SIGN_RE = re.compile(r"^([+-]?)(.+)$")
_CHAIN_RE = re.compile(r"^[*/][^*/]+(?:[*/][^*/]+)*$")
_FACTOR_RE = re.compile(r"[*/][^*/]+")
_ATOM_RE = re.compile(r"^([A-Za-z])(?:\^([+-]?\d{1,3}))?$")
_VAR_RE = re.compile(r"^[A-Za-z]$")


def _parse_term(raw, var, other):
    m = _SIGN_RE.match(raw)
    if not m:
        raise Fail("bad-input")
    sign_str, body = m.group(1), m.group(2)
    coef = Fraction(-1) if sign_str == "-" else Fraction(1)
    chain = "*" + body
    if not _CHAIN_RE.match(chain):
        raise Fail("bad-input")
    e_var = 0
    e_other = 0
    for item in _FACTOR_RE.findall(chain):
        op, tok = item[0], item[1:]
        if tok.isdigit():
            val = int(tok)
            if op == "*":
                coef *= val
            else:
                if val == 0:
                    raise Fail("bad-input")
                coef /= val
        else:
            am = _ATOM_RE.match(tok)
            if not am:
                raise Fail("bad-input")
            letter = am.group(1)
            exp = int(am.group(2)) if am.group(2) is not None else 1
            if op == "/":
                exp = -exp
            if letter == var:
                e_var += exp
            else:
                if other is None:
                    other = letter
                elif other != letter:
                    raise Fail("bad-input")
                e_other += exp
    if coef == 0:
        raise Fail("bad-input")
    return coef, e_var, e_other, other


def _parse_int(value):
    if isinstance(value, bool):
        raise Fail("bad-input")
    if isinstance(value, int):
        return value
    if isinstance(value, Fraction):
        if value.denominator != 1:
            raise Fail("bad-input")
        return value.numerator
    if isinstance(value, str) and re.fullmatch(r"[+-]?\d+", value.strip()):
        return int(value.strip())
    raise Fail("bad-input")


def solve(expr, var="x", find_power=None, find_max_coeff=False, order="desc"):
    """Khai triển nhị thức Newton (T1 + T2)^n với số học hữu tỉ chính xác."""
    if not isinstance(expr, str):
        raise Fail("bad-input")
    if not isinstance(var, str) or not _VAR_RE.match(var):
        raise Fail("bad-input")
    if order not in ("asc", "desc"):
        raise Fail("bad-input")
    if not isinstance(find_max_coeff, bool):
        raise Fail("bad-input")

    compact = re.sub(r"\s+", "", expr)
    sm = _SHAPE_RE.match(compact)
    if not sm:
        raise Fail("bad-input")
    inner, n_str = sm.group(1), sm.group(2)
    n = int(n_str)
    if n < 0 or n > 200:
        raise Fail("bad-input")

    pm = _SPLIT_RE.match(inner)
    if not pm:
        raise Fail("bad-input")
    ca, ea, fa, other = _parse_term(pm.group(1), var, None)
    cb, eb, fb, other = _parse_term(pm.group(2), var, other)

    fp_val = _parse_int(find_power) if find_power is not None else None

    if n == 0:
        terms = [(Fraction(1), 0, 0)]
    elif ea == eb and fa == fb:
        terms = [((ca + cb) ** n, n * ea, n * fa)]
    else:
        terms = []
        for k in range(n + 1):
            c = math.comb(n, k) * (ca ** (n - k)) * (cb ** k)
            pv = (n - k) * ea + k * eb
            po = (n - k) * fa + k * fb
            terms.append((c, pv, po))
        if order == "desc":
            terms.sort(key=lambda t: (t[1], t[2]), reverse=True)
        else:
            terms.sort(key=lambda t: (t[1], t[2]))

    coeffs = [rat_val(t[0]) for t in terms]
    powers = [t[1] for t in terms]
    powers2 = [t[2] for t in terms] if other is not None else []

    found_s = ""
    found_idx = ""
    found_coef = ""
    if fp_val is not None:
        hit = None
        for idx, (c, pv, _po) in enumerate(terms, start=1):
            if pv == fp_val:
                hit = (idx, c)
                break
        if hit is not None:
            found_s = "true"
            found_idx = str(hit[0])
            found_coef = rat_val(hit[1])
        else:
            found_s = "false"
            found_idx = ""
            found_coef = "0"

    max_coef = ""
    max_idx = ""
    max_pow = ""
    if find_max_coeff:
        best_i = 1
        best_c = terms[0][0]
        best_p = terms[0][1]
        for idx, (c, pv, _po) in enumerate(terms[1:], start=2):
            if c > best_c:
                best_i, best_c, best_p = idx, c, pv
        max_coef = rat_val(best_c)
        max_idx = str(best_i)
        max_pow = str(best_p)

    return {
        "n": str(n),
        "term-count": str(len(terms)),
        "other": other or "",
        "coeffs": list_val(coeffs),
        "powers": list_val(powers),
        "powers2": list_val(powers2) if other is not None else "",
        "found": found_s,
        "found-index": found_idx,
        "found-coeff": found_coef,
        "max-coeff": max_coef,
        "max-coeff-index": max_idx,
        "max-coeff-power": max_pow,
    }


def keys(inputs):
    """Chữ của các khóa nhập, như người dùng viết."""
    parts = [f"expr = {{{inputs['expr']}}}"]
    if inputs.get("var") is not None:
        parts.append(f"var = {inputs['var']}")
    if inputs.get("find_power") is not None:
        parts.append(f"find-power = {inputs['find_power']}")
    if inputs.get("find_max_coeff") is True:
        parts.append("find-max-coeff = true")
    elif inputs.get("find_max_coeff") is False:
        parts.append("find-max-coeff = false")
    if inputs.get("order") is not None:
        parts.append(f"order = {inputs['order']}")
    return ", ".join(parts)


EDGE = [
    {"expr": "(x+1)^0"},
    {"expr": "(x+1)^1"},
    {"expr": "(2*x-3)^4", "find_power": 2, "find_max_coeff": True},
    {"expr": "(2*x-3)^4", "order": "asc", "find_max_coeff": True},
    {"expr": "(x+2/x)^5", "find_power": 1, "find_max_coeff": True},
    {"expr": "(x+2/x)^5", "find_power": 0},
    {"expr": "(x+x)^3", "find_power": 3, "find_max_coeff": True},
    {"expr": "(x-x)^3", "find_max_coeff": True},
    {"expr": "(a+b)^3", "var": "a", "find_power": 2},
    {"expr": "(y^2+3/y)^4", "var": "y", "order": "asc"},
    {"expr": "(2*x-1/x^2)^6", "find_power": 0, "find_max_coeff": True},
    {"expr": "(3*x/2+5/3)^3", "find_max_coeff": True},
    {"expr": "(-x-1)^3", "find_max_coeff": True},
    {"expr": "(x^2+2*x^2)^4", "find_power": 8},
    {"expr": "(a*b+2/a)^3", "var": "a", "order": "desc"},
    {"expr": "(x+1)^20", "find_power": 10, "find_max_coeff": True},
    # Ca lỗi
    {"expr": "(0*x+1)^3"},
    {"expr": "(x+1/0)^3"},
    {"expr": "(a+b+c)^2"},
    {"expr": "(x+1)^201"},
    {"expr": "x+1"},
    {"expr": "(a+b)^2", "var": "x"},
]

EXAMPLES = [
    (
        {"expr": "(x+1)^3"},
        {
            "n": "3",
            "term-count": "4",
            "other": "",
            "coeffs": "1, 3, 3, 1",
            "powers": "3, 2, 1, 0",
            "powers2": "",
            "found": "",
            "found-index": "",
            "found-coeff": "",
            "max-coeff": "",
            "max-coeff-index": "",
            "max-coeff-power": "",
        },
    ),
    (
        {"expr": "(2*x-3)^2", "find_power": 1, "find_max_coeff": True},
        {
            "n": "2",
            "term-count": "3",
            "other": "",
            "coeffs": "4, -12, 9",
            "powers": "2, 1, 0",
            "powers2": "",
            "found": "true",
            "found-index": "2",
            "found-coeff": "-12",
            "max-coeff": "9",
            "max-coeff-index": "3",
            "max-coeff-power": "0",
        },
    ),
    (
        {"expr": "(x+2/x)^4", "find_power": 0, "find_max_coeff": True},
        {
            "n": "4",
            "term-count": "5",
            "other": "",
            "coeffs": "1, 8, 24, 32, 16",
            "powers": "4, 2, 0, -2, -4",
            "powers2": "",
            "found": "true",
            "found-index": "3",
            "found-coeff": "24",
            "max-coeff": "32",
            "max-coeff-index": "4",
            "max-coeff-power": "-2",
        },
    ),
    (
        {"expr": "(x+x)^3", "find_max_coeff": True},
        {
            "n": "3",
            "term-count": "1",
            "other": "",
            "coeffs": "8",
            "powers": "3",
            "powers2": "",
            "found": "",
            "found-index": "",
            "found-coeff": "",
            "max-coeff": "8",
            "max-coeff-index": "1",
            "max-coeff-power": "3",
        },
    ),
    (
        {"expr": "(a+b)^2", "var": "a", "order": "asc"},
        {
            "n": "2",
            "term-count": "3",
            "other": "b",
            "coeffs": "1, 2, 1",
            "powers": "0, 1, 2",
            "powers2": "2, 1, 0",
            "found": "",
            "found-index": "",
            "found-coeff": "",
            "max-coeff": "",
            "max-coeff-index": "",
            "max-coeff-power": "",
        },
    ),
    ({"expr": "(x+1/0)^2"}, "bad-input"),
    ({"expr": "(0+x)^2"}, "bad-input"),
    ({"expr": "(x+1)^201"}, "bad-input"),
]


def _rand_term(rng, var, other):
    sign = rng.choice(["", "+", "-"])
    num = rng.randint(1, 5)
    den = rng.randint(1, 4) if rng.random() < 0.3 else 1
    parts = []
    if num != 1 or rng.random() < 0.5:
        parts.append(str(num))
    letter = other if (other and rng.random() < 0.35) else var
    if rng.random() < 0.85:
        exp = rng.randint(1, 3)
        atom = f"{letter}^{exp}" if exp > 1 else letter
        if rng.random() < 0.25:
            parts.append("/" + atom)
        else:
            parts.append(("*" if parts else "") + atom)
    if den != 1:
        parts.append(f"/{den}")
    if not parts:
        parts.append(str(num))
    body = "".join(parts)
    if body.startswith("/"):
        body = "1" + body
    elif body.startswith("*"):
        body = body[1:]
    return sign + body


def _rand_case(rng):
    var = rng.choice(["x", "x", "x", "y", "a"])
    other = None
    if rng.random() < 0.2:
        other = rng.choice([c for c in ["b", "y", "z"] if c != var])
    t1 = _rand_term(rng, var, other)
    t2 = _rand_term(rng, var, other)
    if not t2.startswith(("+", "-")):
        t2 = rng.choice(["+", "-"]) + t2
    n = rng.randint(0, 12)
    ca = {"expr": f"({t1}{t2})^{n}"}
    if var != "x":
        ca["var"] = var
    if rng.random() < 0.5:
        ca["find_power"] = rng.randint(-6, 12)
    if rng.random() < 0.5:
        ca["find_max_coeff"] = True
    if rng.random() < 0.4:
        ca["order"] = rng.choice(["asc", "desc"])
    return ca


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        out.append(_rand_case(rng))
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
