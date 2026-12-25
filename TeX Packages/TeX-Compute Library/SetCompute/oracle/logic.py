"""Oracle của Logic (fastset). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Logic"
COMMAND = "SetSolveLogic"
FIELDS = ["result", "is-tautology", "is-contradiction", "is-equiv", "truth-values"]

_TOK_RE = re.compile(r"\s*(<->|<=>|->|=>|[&|~()!^]|[A-Za-z][A-Za-z0-9_]*|[01])\s*")


def _tokenize(expr):
    pos = 0
    tokens = []
    while pos < len(expr):
        m = _TOK_RE.match(expr, pos)
        if not m:
            if expr[pos:].strip() == "":
                break
            raise Fail("bad-input")
        tok = m.group(1)
        pos = m.end()
        if tok in ("~", "not", "NOT"):
            tokens.append("!")
        elif tok in ("and", "AND"):
            tokens.append("&")
        elif tok in ("or", "OR"):
            tokens.append("|")
        elif tok == "=>":
            tokens.append("->")
        elif tok == "<=>":
            tokens.append("<->")
        elif tok in ("true", "TRUE"):
            tokens.append("1")
        elif tok in ("false", "FALSE"):
            tokens.append("0")
        else:
            tokens.append(tok)
    if not tokens:
        raise Fail("bad-input")
    return tokens


def _parse_expr(tokens):
    idx = [0]

    def peek():
        return tokens[idx[0]] if idx[0] < len(tokens) else None

    def consume(expected=None):
        tok = peek()
        if tok is None or (expected is not None and tok != expected):
            raise Fail("bad-input")
        idx[0] += 1
        return tok

    def parse_iff():
        node = parse_imp()
        while peek() == "<->":
            consume("<->")
            right = parse_imp()
            node = ("iff", node, right)
        return node

    def parse_imp():
        node = parse_or()
        if peek() == "->":
            consume("->")
            right = parse_imp()
            node = ("imp", node, right)
        return node

    def parse_or():
        node = parse_and()
        while peek() in ("|", "^"):
            op = consume()
            right = parse_and()
            node = ("or" if op == "|" else "xor", node, right)
        return node

    def parse_and():
        node = parse_not()
        while peek() == "&":
            consume("&")
            right = parse_not()
            node = ("and", node, right)
        return node

    def parse_not():
        if peek() == "!":
            consume("!")
            return ("not", parse_not())
        tok = peek()
        if tok == "(":
            consume("(")
            node = parse_iff()
            consume(")")
            return node
        if tok in ("0", "1"):
            consume()
            return ("const", tok == "1")
        if tok is not None and re.match(r"^[A-Za-z][A-Za-z0-9_]*$", tok):
            consume()
            return ("var", tok)
        raise Fail("bad-input")

    ast = parse_iff()
    if idx[0] != len(tokens):
        raise Fail("bad-input")
    return ast


def _eval(ast, env):
    kind = ast[0]
    if kind == "const":
        return ast[1]
    if kind == "var":
        return env[ast[1]]
    if kind == "not":
        return not _eval(ast[1], env)
    if kind == "and":
        return _eval(ast[1], env) and _eval(ast[2], env)
    if kind == "or":
        return _eval(ast[1], env) or _eval(ast[2], env)
    if kind == "xor":
        return _eval(ast[1], env) != _eval(ast[2], env)
    if kind == "imp":
        return (not _eval(ast[1], env)) or _eval(ast[2], env)
    if kind == "iff":
        return _eval(ast[1], env) == _eval(ast[2], env)
    raise Fail("bad-input")


def _collect_vars(ast, out):
    if ast[0] == "var" and ast[1] not in out:
        out.append(ast[1])
    elif ast[0] == "not":
        _collect_vars(ast[1], out)
    elif ast[0] in ("and", "or", "xor", "imp", "iff"):
        _collect_vars(ast[1], out)
        _collect_vars(ast[2], out)


def solve(expr, vars=None, op=None):
    tokens = _tokenize(str(expr))
    ast = _parse_expr(tokens)
    if vars is None or str(vars).strip() == "":
        vlist = []
        _collect_vars(ast, vlist)
    else:
        if isinstance(vars, list):
            vlist = [str(v).strip() for v in vars if str(v).strip()]
        else:
            vlist = [v.strip() for v in str(vars).split(",") if v.strip()]
    if len(vlist) > 4:
        raise Fail("limit-exceeded")
    n = len(vlist)
    vals = []
    for mask in range(1 << n):
        env = {vlist[i]: bool((mask >> (n - 1 - i)) & 1) for i in range(n)}
        vals.append(_eval(ast, env))
    is_taut = all(vals)
    is_cont = not any(vals)
    is_equiv = is_taut if ast[0] == "iff" else False
    if is_taut:
        res = "tautology"
    elif is_cont:
        res = "contradiction"
    else:
        res = "contingent"
    return {
        "result": res,
        "is-tautology": "true" if is_taut else "false",
        "is-contradiction": "true" if is_cont else "false",
        "is-equiv": "true" if is_equiv else "false",
        "truth-values": ",".join("true" if v else "false" for v in vals),
    }


def keys(inputs):
    parts = [f"expr = {{{inputs['expr']}}}"]
    if inputs.get("vars"):
        parts.append(f"vars = {{{inputs['vars']}}}")
    if inputs.get("op"):
        parts.append(f"op = {inputs['op']}")
    return ", ".join(parts)


EDGE = [
    {"expr": "p | !p", "vars": "p"},
    {"expr": "p & !p", "vars": "p"},
    {"expr": "p -> q", "vars": "p, q"},
    {"expr": "(p -> q) <-> (!p | q)", "vars": "p, q"},
]

EXAMPLES = [
    (
        {"expr": "p & q", "vars": "p, q"},
        {
            "result": "contingent",
            "is-tautology": "false",
            "is-contradiction": "false",
            "is-equiv": "false",
            "truth-values": "false,false,false,true",
        },
    ),
]


def cases(rng, count):
    out = list(EDGE)
    vpool = ["p", "q", "r"]
    ops = ["&", "|", "->", "<->"]
    while len(out) < count:
        nv = rng.choice([1, 2, 3])
        vs = vpool[:nv]
        def atom():
            v = rng.choice(vs)
            return f"!{v}" if rng.random() < 0.3 else v
        e = atom()
        for _ in range(rng.randint(1, 3)):
            o = rng.choice(ops)
            e = f"({e} {o} {atom()})"
        out.append({"expr": e, "vars": ", ".join(vs)})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
