"""Oracle của RealSet (fastset). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, rat_text  # noqa: E402

OBJECT = "RealSet"
COMMAND = "SetSolveRealSet"
FIELDS = ["normalized", "kind", "lower", "upper", "is-empty", "is-bounded", "contains"]

_INT_RE = re.compile(r"^\s*([(\[])\s*([^,]+?)\s*,\s*([^)\]]+?)\s*([)\]])\s*$")


def _parse_bound(s):
    t = s.strip().lower()
    if t in ("-inf", "-infinity"):
        return ("-inf", None)
    if t in ("inf", "+inf", "infinity", "+infinity"):
        return ("+inf", None)
    try:
        return ("fin", Fraction(t))
    except ValueError as exc:
        raise Fail("bad-input") from exc


def solve(expr, param=None, op=None):
    m = _INT_RE.match(str(expr))
    if not m:
        raise Fail("bad-input")
    lb, ls, us, rb = m.groups()
    lk, lv = _parse_bound(ls)
    uk, uv = _parse_bound(us)
    if lk == "+inf" or uk == "-inf":
        raise Fail("bad-input")
    if lk == "-inf" and lb == "[":
        lb = "("
    if uk == "+inf" and rb == "]":
        rb = ")"

    is_empty = False
    if lk == "fin" and uk == "fin":
        if lv > uv or (lv == uv and not (lb == "[" and rb == "]")):
            is_empty = True

    if is_empty:
        return {
            "normalized": "empty",
            "kind": "empty",
            "lower": "0",
            "upper": "0",
            "is-empty": "true",
            "is-bounded": "true",
            "contains": "false",
        }

    low_txt = "-inf" if lk == "-inf" else rat_text(lv)
    up_txt = "+inf" if uk == "+inf" else rat_text(uv)
    norm = f"{lb}{low_txt},{up_txt}{rb}"
    bounded = lk == "fin" and uk == "fin"
    if not bounded:
        kind = "line" if (lk == "-inf" and uk == "+inf") else "ray"
    elif lv == uv:
        kind = "singleton"
    elif lb == "[" and rb == "]":
        kind = "closed"
    elif lb == "(" and rb == ")":
        kind = "open"
    else:
        kind = "half-open"

    contains = False
    if param is not None and str(param).strip() != "":
        pk, pv = _parse_bound(str(param))
        if pk == "fin":
            ok_l = True if lk == "-inf" else (pv >= lv if lb == "[" else pv > lv)
            ok_u = True if uk == "+inf" else (pv <= uv if rb == "]" else pv < uv)
            contains = ok_l and ok_u

    return {
        "normalized": norm,
        "kind": kind,
        "lower": low_txt,
        "upper": up_txt,
        "is-empty": "false",
        "is-bounded": "true" if bounded else "false",
        "contains": "true" if contains else "false",
    }


def keys(inputs):
    parts = [f"expr = {{{inputs['expr']}}}"]
    if inputs.get("param") is not None:
        parts.append(f"param = {inputs['param']}")
    return ", ".join(parts)


EDGE = [
    {"expr": "[0, 2]"},
    {"expr": "(0, 2)"},
    {"expr": "[1, 1]"},
    {"expr": "(1, 1)"},
    {"expr": "[2, 1]"},
    {"expr": "(-inf, 3]"},
    {"expr": "(-inf, +inf)"},
]

EXAMPLES = [
    (
        {"expr": "[0, 2]", "param": "1"},
        {
            "normalized": "[0,2]",
            "kind": "closed",
            "lower": "0",
            "upper": "2",
            "is-empty": "false",
            "is-bounded": "true",
            "contains": "true",
        },
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        lb = rng.choice(["[", "("])
        rb = rng.choice(["]", ")"])
        a = Fraction(rng.randint(-10, 10), rng.randint(1, 3))
        b = Fraction(rng.randint(-10, 10), rng.randint(1, 3))
        e = f"{lb}{rat_text(a)}, {rat_text(b)}{rb}"
        p = rat_text(Fraction(rng.randint(-10, 10), rng.randint(1, 3)))
        out.append({"expr": e, "param": p})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
