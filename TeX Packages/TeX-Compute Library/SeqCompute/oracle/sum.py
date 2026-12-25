"""Oracle của Sum (fastseq). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, rat_text  # noqa: E402

OBJECT = "Sum"
COMMAND = "SeqSolveSum"
FIELDS = ["total", "partials", "found-index"]


def _eval_expr(expr, n):
    ns = {"n": Fraction(n), "__builtins__": {}}
    try:
        val = eval(str(expr).replace("^", "**"), ns, {})
        return val if isinstance(val, Fraction) else Fraction(val)
    except Exception as exc:
        raise Fail("bad-input") from exc


def solve(expr, lo=None, hi=None, target=None):
    a = int(str(lo).strip()) if (lo is not None and str(lo).strip() != "") else 1
    b = int(str(hi).strip()) if (hi is not None and str(hi).strip() != "") else a
    if b < a:
        raise Fail("bad-input")
    tgt = None
    if target is not None and str(target).strip() != "":
        tgt = Fraction(str(target).strip())
    total = Fraction(0)
    partials = []
    found = 0
    for k in range(a, b + 1):
        total += _eval_expr(expr, k)
        partials.append(rat_text(total))
        if tgt is not None and found == 0 and total >= tgt:
            found = k
    return {
        "total": rat_text(total),
        "partials": ",".join(partials),
        "found-index": str(found),
    }


def keys(inputs):
    parts = [f"expr = {{{inputs['expr']}}}"]
    for k in ("lo", "hi", "target"):
        if inputs.get(k) is not None:
            parts.append(f"{k} = {inputs[k]}")
    return ", ".join(parts)


EDGE = [
    {"expr": "n", "lo": "1", "hi": "5"},
    {"expr": "2*n+1", "lo": "0", "hi": "4"},
    {"expr": "n^2", "lo": "1", "hi": "5", "target": "20"},
]

EXAMPLES = [
    (
        {"expr": "n", "lo": "1", "hi": "5"},
        {"total": "15", "partials": "1,3,6,10,15", "found-index": "0"},
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        c = rng.randint(-4, 4)
        d = rng.randint(-5, 5)
        lo = rng.randint(1, 3)
        hi = lo + rng.randint(0, 5)
        sgn = "+" if d >= 0 else "-"
        e = f"{c}*n{sgn}{abs(d)}"
        out.append({"expr": e, "lo": str(lo), "hi": str(hi)})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
