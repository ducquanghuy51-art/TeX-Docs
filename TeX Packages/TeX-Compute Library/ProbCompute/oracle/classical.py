"""Oracle của Classical (fastprob). Viết từ định nghĩa toán (luật T11)."""
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, rat_val  # noqa: E402

OBJECT = "Classical"
COMMAND = "ProbSolveClassical"
FIELDS = ["n-a", "n-omega", "prob", "complement-count", "complement-prob"]

_TOKEN_RE = re.compile(r"\d+|.")
_MAX_ARG = 200
_MAX_EXP = 1000


class _ExprParser:
    def __init__(self, text):
        cleaned = re.sub(r"\s+", "", str(text))
        self.tokens = _TOKEN_RE.findall(cleaned)
        self.pos = 0

    def peek(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else ""

    def consume(self, expected=None):
        tok = self.peek()
        if expected is not None and tok != expected:
            raise Fail("bad-input")
        self.pos += 1
        return tok

    def parse(self):
        if not self.tokens:
            raise Fail("bad-input")
        val = self.parse_expr()
        if self.pos != len(self.tokens):
            raise Fail("bad-input")
        return val

    def _as_int(self, val, limit):
        if val.denominator != 1 or val.numerator < 0 or val.numerator > limit:
            raise Fail("bad-input")
        return val.numerator

    def parse_expr(self):
        val = self.parse_term()
        while self.peek() in ("+", "-"):
            op = self.consume()
            rhs = self.parse_term()
            val = val + rhs if op == "+" else val - rhs
        return val

    def parse_term(self):
        val = self.parse_power()
        while self.peek() in ("*", "/"):
            op = self.consume()
            rhs = self.parse_power()
            if op == "/":
                if rhs == 0:
                    raise Fail("zero-division")
                val = val / rhs
            else:
                val = val * rhs
        return val

    def parse_power(self):
        base = self.parse_post()
        if self.peek() == "^":
            self.consume("^")
            exp = self._as_int(self.parse_power(), _MAX_EXP)
            return base ** exp
        return base

    def parse_post(self):
        val = self.parse_atom()
        while self.peek() == "!":
            self.consume("!")
            n = self._as_int(val, _MAX_ARG)
            val = Fraction(math.factorial(n))
        return val

    def parse_atom(self):
        tok = self.peek()
        if tok.isdigit():
            self.consume()
            return Fraction(int(tok))
        if tok == "(":
            self.consume("(")
            val = self.parse_expr()
            self.consume(")")
            return val
        if tok == "-":
            self.consume("-")
            return -self.parse_atom()
        if tok in ("C", "A"):
            self.consume()
            self.consume("(")
            n = self._as_int(self.parse_expr(), _MAX_ARG)
            self.consume(",")
            k = self._as_int(self.parse_expr(), _MAX_ARG)
            self.consume(")")
            res = math.comb(n, k) if tok == "C" else math.perm(n, k)
            return Fraction(res)
        if tok == "P":
            self.consume("P")
            self.consume("(")
            n = self._as_int(self.parse_expr(), _MAX_ARG)
            self.consume(")")
            return Fraction(math.factorial(n))
        raise Fail("bad-input")


def _eval_count(expr):
    if expr is None:
        raise Fail("missing-key")
    text = str(expr).strip()
    if not text:
        raise Fail("bad-input")
    return _ExprParser(text).parse()


def _check_bool(val):
    if val is None or isinstance(val, bool):
        return
    text = str(val).strip()
    if text not in ("true", "false"):
        raise Fail("bad-input")


def solve(favorable=None, omega=None, complement=None):
    _check_bool(complement)
    fav = _eval_count(favorable)
    omg = _eval_count(omega)
    if fav.denominator != 1 or omg.denominator != 1:
        raise Fail("bad-input")
    n_a = fav.numerator
    n_omega = omg.numerator
    if n_omega <= 0 or n_a < 0 or n_a > n_omega:
        raise Fail("bad-input")
    prob = Fraction(n_a, n_omega)
    comp_count = n_omega - n_a
    comp_prob = Fraction(comp_count, n_omega)
    return {
        "n-a": str(n_a),
        "n-omega": str(n_omega),
        "prob": rat_val(prob),
        "complement-count": str(comp_count),
        "complement-prob": rat_val(comp_prob),
    }


def keys(inputs):
    """Chữ của các khóa nhập, như người dùng viết."""
    parts = [
        f"favorable = {{{inputs['favorable']}}}",
        f"omega = {{{inputs['omega']}}}",
    ]
    if "complement" in inputs and inputs["complement"] is not None:
        val = inputs["complement"]
        text = str(val).lower() if isinstance(val, bool) else str(val)
        parts.append(f"complement = {text}")
    return ", ".join(parts)


EDGE = [
    {"favorable": "0", "omega": "1"},
    {"favorable": "1", "omega": "1"},
    {"favorable": "0", "omega": "6", "complement": True},
    {"favorable": "6", "omega": "6", "complement": True},
    {"favorable": "C(5,2)", "omega": "C(10,2)", "complement": True},
    {"favorable": "A(4,2)", "omega": "A(6,2)"},
    {"favorable": "P(3)", "omega": "4!"},
    {"favorable": "2^3", "omega": "2^4"},
    {"favorable": "6/2", "omega": "10/2"},
    {"favorable": "C(5,6)", "omega": "10"},
    {"favorable": "C(30,15)", "omega": "2^30"},
    {"favorable": "1", "omega": "0"},
    {"favorable": "5", "omega": "4"},
    {"favorable": "-1", "omega": "4"},
    {"favorable": "1/2", "omega": "2"},
    {"favorable": "1", "omega": "1/0"},
    {"favorable": "C(5,)", "omega": "10"},
]

EXAMPLES = [
    (
        {"favorable": "0", "omega": "5"},
        {
            "n-a": "0",
            "n-omega": "5",
            "prob": "0",
            "complement-count": "5",
            "complement-prob": "1",
        },
    ),
    (
        {"favorable": "5", "omega": "5"},
        {
            "n-a": "5",
            "n-omega": "5",
            "prob": "1",
            "complement-count": "0",
            "complement-prob": "0",
        },
    ),
    (
        {"favorable": "C(5,2)", "omega": "C(10,2)", "complement": True},
        {
            "n-a": "10",
            "n-omega": "45",
            "prob": "2/9",
            "complement-count": "35",
            "complement-prob": "7/9",
        },
    ),
    (
        {"favorable": "A(4,2)+P(2)", "omega": "4!"},
        {
            "n-a": "14",
            "n-omega": "24",
            "prob": "7/12",
            "complement-count": "10",
            "complement-prob": "5/12",
        },
    ),
    (
        {"favorable": "2^3*3", "omega": "5!"},
        {
            "n-a": "24",
            "n-omega": "120",
            "prob": "1/5",
            "complement-count": "96",
            "complement-prob": "4/5",
        },
    ),
    (
        {"favorable": "C(2,0)+C(4,2)", "omega": "C(5,2)"},
        {
            "n-a": "7",
            "n-omega": "10",
            "prob": "7/10",
            "complement-count": "3",
            "complement-prob": "3/10",
        },
    ),
    ({"favorable": "1", "omega": "0"}, "bad-input"),
    ({"favorable": "7", "omega": "5"}, "bad-input"),
    ({"favorable": "1/2", "omega": "2"}, "bad-input"),
    ({"favorable": "1", "omega": "2/0"}, "zero-division"),
]


def _rand_term_pair(rng):
    kind = rng.choice(["comb", "perm", "fact", "pow", "sum", "div", "nest"])
    if kind == "comb":
        n = rng.randint(1, 20)
        k = rng.randint(0, n)
        m = rng.randint(0, n)
        return f"C({n},{k})", f"C({n+1},{k})+C({n},{m})"
    if kind == "perm":
        n = rng.randint(1, 12)
        k = rng.randint(0, n)
        return f"A({n},{k})", f"A({n+1},{k})"
    if kind == "fact":
        n = rng.randint(0, 12)
        d = rng.randint(0, 3)
        return f"P({n})", f"{n+d}!"
    if kind == "pow":
        b = rng.randint(2, 6)
        e1 = rng.randint(0, 5)
        e2 = e1 + rng.randint(1, 4)
        return f"{b}^{e1}", f"{b}^{e2}"
    if kind == "sum":
        a = rng.randint(0, 10)
        b = rng.randint(0, 10)
        c = rng.randint(1, 10)
        return f"({a}+{b})*2", f"({a}+{b}+{c})*2"
    if kind == "div":
        q = rng.randint(2, 8)
        a = rng.randint(0, 12)
        b = a + rng.randint(1, 12)
        return f"{a*q}/{q}", f"{b*q}/{q}"
    n = rng.randint(2, 10)
    k = rng.randint(1, n)
    return f"C({n},{k})*P({k})", f"C({n+1},{k})*P({k})"


def cases(rng, count):
    result = list(EDGE)
    while len(result) < count:
        fav, omg = _rand_term_pair(rng)
        case = {"favorable": fav, "omega": omg}
        if rng.random() < 0.5:
            case["complement"] = rng.choice([True, False])
        result.append(case)
    return result[:count]


if __name__ == "__main__":
    cli(sys.modules[__name__])
