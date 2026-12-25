"""Oracle của Urn (fastprob). Viết từ định nghĩa toán (luật T11)."""
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, rat_val  # noqa: E402

OBJECT = "Urn"
COMMAND = "ProbSolveUrn"
FIELDS = ["n-a", "n-omega", "prob", "complement-count", "complement-prob"]

_ITEM_RE = re.compile(r"^\s*([A-Za-z][A-Za-z0-9\-]*)\s*:\s*(\d+)\s*$")
_TOKEN_RE = re.compile(
    r"[A-Za-z][A-Za-z0-9\-]*|>=|<=|!=|=|>|<|\d+|\(|\)|\S"
)
_RELOPS = {">=", "<=", "!=", "=", ">", "<"}
_KEYWORDS = {"and", "or", "not"}


def _parse_bool(val, default=False):
    if val is None:
        return default
    if isinstance(val, bool):
        return val
    text = str(val).strip()
    if text == "true":
        return True
    if text == "false":
        return False
    raise Fail("bad-input")


def _parse_items(raw):
    if raw is None:
        raise Fail("missing-key")
    if isinstance(raw, (list, tuple)):
        entries = [str(x) for x in raw]
    else:
        text = str(raw).strip()
        if not text:
            raise Fail("bad-input")
        entries = text.split(",")
    items = []
    seen = set()
    for entry in entries:
        m = _ITEM_RE.match(entry)
        if not m:
            raise Fail("bad-input")
        name, cnt_str = m.group(1), m.group(2)
        if name in _KEYWORDS or name in seen:
            raise Fail("bad-input")
        cnt = int(cnt_str)
        if cnt < 1:
            raise Fail("bad-input")
        seen.add(name)
        items.append((name, cnt))
    if not items:
        raise Fail("bad-input")
    return items


def _parse_draw(raw):
    if raw is None:
        raise Fail("missing-key")
    if isinstance(raw, bool):
        raise Fail("bad-input")
    text = str(raw).strip()
    if not re.fullmatch(r"\d+", text):
        raise Fail("bad-input")
    return int(text)


class _EventParser:
    def __init__(self, text, names):
        self.tokens = _TOKEN_RE.findall(str(text))
        self.names = names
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
        fn = self._parse_or()
        if self.pos != len(self.tokens):
            raise Fail("bad-input")
        return fn

    def _parse_or(self):
        parts = [self._parse_and()]
        while self.peek() == "or":
            self.consume("or")
            parts.append(self._parse_and())
        return lambda env: any(p(env) for p in parts)

    def _parse_and(self):
        parts = [self._parse_not()]
        while self.peek() == "and":
            self.consume("and")
            parts.append(self._parse_not())
        return lambda env: all(p(env) for p in parts)

    def _parse_not(self):
        if self.peek() == "not":
            self.consume("not")
            sub = self._parse_not()
            return lambda env: not sub(env)
        return self._parse_atom()

    def _parse_atom(self):
        tok = self.peek()
        if tok == "(":
            self.consume("(")
            sub = self._parse_or()
            self.consume(")")
            return sub
        if tok not in self.names:
            raise Fail("bad-input")
        name = self.consume()
        op = self.consume()
        if op not in _RELOPS:
            raise Fail("bad-input")
        num_tok = self.consume()
        if not re.fullmatch(r"\d+", num_tok):
            raise Fail("bad-input")
        rhs = int(num_tok)
        return self._make_cmp(name, op, rhs)

    @staticmethod
    def _make_cmp(name, op, rhs):
        if op == "=":
            return lambda env: env[name] == rhs
        if op == "!=":
            return lambda env: env[name] != rhs
        if op == "<":
            return lambda env: env[name] < rhs
        if op == "<=":
            return lambda env: env[name] <= rhs
        if op == ">":
            return lambda env: env[name] > rhs
        return lambda env: env[name] >= rhs


def _count_favorable(items, draw, replace, ordered, pred):
    m = len(items)
    suffix = [0] * m
    acc = 0
    for i in range(m - 1, -1, -1):
        suffix[i] = acc
        acc += items[i][1]
    env = {}

    def walk(idx, rem, weight):
        if idx == m:
            if rem == 0 and pred(env):
                return weight
            return 0
        name, cap = items[idx]
        if replace:
            lo = rem if idx == m - 1 else 0
            hi = rem
        else:
            lo = max(0, rem - suffix[idx])
            hi = min(rem, cap)
        total = 0
        for k in range(lo, hi + 1):
            env[name] = k
            if replace:
                w = math.comb(rem, k) * (cap ** k)
            else:
                w = math.comb(cap, k)
            total += walk(idx + 1, rem - k, weight * w)
        return total

    n_a = walk(0, draw, 1)
    if ordered and not replace:
        n_a *= math.factorial(draw)
    return n_a


def solve(items=None, draw=None, event=None, replace=None, ordered=None):
    rep = _parse_bool(replace, False)
    ord_ = _parse_bool(ordered, False)
    parsed = _parse_items(items)
    r = _parse_draw(draw)
    if event is None:
        raise Fail("missing-key")
    ev_text = str(event).strip()
    if not ev_text:
        raise Fail("bad-input")
    names = {name for name, _ in parsed}
    pred = _EventParser(ev_text, names).parse()
    total = sum(cnt for _, cnt in parsed)
    if not rep and r > total:
        raise Fail("bad-input")
    if rep:
        n_omega = total ** r
    elif ord_:
        n_omega = math.perm(total, r)
    else:
        n_omega = math.comb(total, r)
    n_a = _count_favorable(parsed, r, rep, ord_, pred)
    comp_count = n_omega - n_a
    prob = Fraction(n_a, n_omega)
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
    raw_items = inputs["items"]
    if isinstance(raw_items, (list, tuple)):
        item_str = ", ".join(str(x) for x in raw_items)
    else:
        item_str = str(raw_items)
    parts = [
        f"items = {{{item_str}}}",
        f"draw = {inputs['draw']}",
        f"event = {{{inputs['event']}}}",
    ]
    if "replace" in inputs and inputs["replace"] is not None:
        val = inputs["replace"]
        txt = str(val).lower() if isinstance(val, bool) else str(val)
        parts.append(f"replace = {txt}")
    if "ordered" in inputs and inputs["ordered"] is not None:
        val = inputs["ordered"]
        txt = str(val).lower() if isinstance(val, bool) else str(val)
        parts.append(f"ordered = {txt}")
    return ", ".join(parts)


EDGE = [
    {"items": "red:3, blue:5", "draw": 2, "event": "red=2"},
    {
        "items": "red:3, blue:5",
        "draw": 2,
        "ordered": True,
        "event": "red=1",
    },
    {
        "items": "red:3, blue:5",
        "draw": 2,
        "replace": True,
        "event": "red>=1",
    },
    {
        "items": "red:3, blue:5",
        "draw": 3,
        "replace": True,
        "ordered": True,
        "event": "red=2 and blue=1",
    },
    {"items": "red:4, blue:4", "draw": 0, "event": "red=0"},
    {"items": "red:4, blue:4", "draw": 0, "event": "red=1"},
    {"items": "red:4, blue:4", "draw": 8, "event": "red=4"},
    {"items": "red:3, blue:2, green:4", "draw": 3, "event": "not green=0"},
    {
        "items": "red:3, blue:2, green:4",
        "draw": 3,
        "event": "(red>=1 and blue>=1) or green=3",
    },
    {"items": "a:1", "draw": 1, "event": "a!=0"},
    {"items": "a:2, b:3", "draw": 2, "event": "a<2 and b>0"},
    {"items": "a:2, b:3", "draw": 2, "event": "a<=1 or b>=2"},
    {"items": "red:2, blue:2", "draw": 5, "event": "red=1"},
    {"items": "and:2, blue:2", "draw": 1, "event": "blue=1"},
    {"items": "red:2, red:3", "draw": 1, "event": "red=1"},
    {"items": "red:0, blue:2", "draw": 1, "event": "blue=1"},
    {"items": "red:2, blue:2", "draw": 1, "event": "green=1"},
    {"items": "red:2, blue:2", "draw": 1, "event": "red=1 and"},
    {"items": "red:2, blue:2", "draw": 1, "event": "(red=1"},
    {"items": "red:2, blue:2", "draw": 1, "event": "red==1"},
]

EXAMPLES = [
    (
        {"items": "red:3, blue:5", "draw": 2, "event": "red=2"},
        {
            "n-a": "3",
            "n-omega": "28",
            "prob": "3/28",
            "complement-count": "25",
            "complement-prob": "25/28",
        },
    ),
    (
        {
            "items": "red:3, blue:5",
            "draw": 2,
            "ordered": True,
            "event": "red=1",
        },
        {
            "n-a": "30",
            "n-omega": "56",
            "prob": "15/28",
            "complement-count": "26",
            "complement-prob": "13/28",
        },
    ),
    (
        {
            "items": "red:3, blue:5",
            "draw": 2,
            "replace": True,
            "event": "red>=1",
        },
        {
            "n-a": "39",
            "n-omega": "64",
            "prob": "39/64",
            "complement-count": "25",
            "complement-prob": "25/64",
        },
    ),
    (
        {
            "items": "red:3, blue:5",
            "draw": 3,
            "replace": True,
            "ordered": True,
            "event": "red=2 and blue=1",
        },
        {
            "n-a": "135",
            "n-omega": "512",
            "prob": "135/512",
            "complement-count": "377",
            "complement-prob": "377/512",
        },
    ),
    (
        {
            "items": "red:2, blue:3, green:4",
            "draw": 2,
            "event": "red=1 or green=2",
        },
        {
            "n-a": "20",
            "n-omega": "36",
            "prob": "5/9",
            "complement-count": "16",
            "complement-prob": "4/9",
        },
    ),
    (
        {"items": "red:4, blue:4", "draw": 0, "event": "red=0"},
        {
            "n-a": "1",
            "n-omega": "1",
            "prob": "1",
            "complement-count": "0",
            "complement-prob": "0",
        },
    ),
    (
        {"items": "red:2, blue:2", "draw": 5, "event": "red=1"},
        "bad-input",
    ),
    (
        {"items": "red:2, blue:2", "draw": 1, "event": "yellow=1"},
        "bad-input",
    ),
    (
        {"items": "red:2, blue:2", "draw": 1, "event": "red=1 and"},
        "bad-input",
    ),
]


def _rand_event(rng, names, draw):
    ops = ["=", "!=", "<", "<=", ">", ">="]

    def cond():
        return f"{rng.choice(names)}{rng.choice(ops)}{rng.randint(0, draw)}"

    kind = rng.randint(0, 4)
    if kind == 0:
        return cond()
    if kind == 1:
        return f"not {cond()}"
    if kind == 2:
        return f"{cond()} and {cond()}"
    if kind == 3:
        return f"{cond()} or {cond()}"
    return f"({cond()} or {cond()}) and not {cond()}"


def cases(rng, count):
    pool = ["red", "blue", "green", "white", "black"]
    result = list(EDGE)
    while len(result) < count:
        k = rng.randint(2, 4)
        names = pool[:k]
        counts = [rng.randint(1, 6) for _ in range(k)]
        total = sum(counts)
        rep = rng.choice([False, True])
        ord_ = rng.choice([False, True])
        max_d = 5 if rep else min(total, 6)
        draw = rng.randint(0, max_d)
        items = ", ".join(f"{n}:{c}" for n, c in zip(names, counts))
        ev = _rand_event(rng, names, draw)
        case = {"items": items, "draw": draw, "event": ev}
        if rng.random() < 0.7:
            case["replace"] = rep
        if rng.random() < 0.7:
            case["ordered"] = ord_
        result.append(case)
    return result[:count]


if __name__ == "__main__":
    cli(sys.modules[__name__])
