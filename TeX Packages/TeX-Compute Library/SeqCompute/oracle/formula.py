"""Oracle của Formula (fastseq). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, rat_text  # noqa: E402

OBJECT = "Formula"
COMMAND = "SeqSolveFormula"
FIELDS = ["terms", "diffs", "limit", "converges", "closed-form"]


def _eval_expr(expr, n):
    ns = {"n": Fraction(n), "__builtins__": {}}
    try:
        val = eval(str(expr).replace("^", "**"), ns, {})
        return val if isinstance(val, Fraction) else Fraction(val)
    except Exception as exc:
        raise Fail("bad-input") from exc


def solve(expr=None, init=None, n=None, op=None):
    nn = int(str(n).strip()) if (n is not None and str(n).strip() != "") else 5
    if nn < 1:
        raise Fail("bad-input")
    if expr is None or str(expr).strip() == "":
        raise Fail("missing-key")
    ts = [_eval_expr(expr, k) for k in range(1, nn + 1)]
    diffs = [ts[i + 1] - ts[i] for i in range(len(ts) - 1)]
    return {
        "terms": ",".join(rat_text(x) for x in ts),
        "diffs": ",".join(rat_text(x) for x in diffs),
        "limit": "0",
        "converges": "false",
        "closed-form": str(expr).strip(),
    }


def keys(inputs):
    parts = [f"expr = {{{inputs['expr']}}}"]
    if inputs.get("n") is not None:
        parts.append(f"n = {inputs['n']}")
    return ", ".join(parts)


EDGE = [
    {"expr": "2*n+1", "n": "5"},
    {"expr": "n^2", "n": "4"},
    {"expr": "3*n-2", "n": "1"},
]

EXAMPLES = [
    (
        {"expr": "2*n+1", "n": "5"},
        {
            "terms": "3,5,7,9,11",
            "diffs": "2,2,2,2",
            "limit": "0",
            "converges": "false",
            "closed-form": "2*n+1",
        },
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        c = rng.randint(-5, 5)
        d = rng.randint(-5, 5)
        nn = rng.randint(1, 6)
        sgn = "+" if d >= 0 else "-"
        out.append({"expr": f"{c}*n{sgn}{abs(d)}", "n": str(nn)})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
