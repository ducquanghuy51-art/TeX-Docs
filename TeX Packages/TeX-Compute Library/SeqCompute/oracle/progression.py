"""Oracle của Progression (fastseq). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, rat_text  # noqa: E402

OBJECT = "Progression"
COMMAND = "SeqSolveProgression"
FIELDS = ["term-n", "sum-n", "is-ap", "is-gp", "common", "fraction"]


def _rat(v, default=Fraction(0)):
    if v is None or str(v).strip() == "":
        return default
    try:
        return Fraction(str(v).strip())
    except ValueError as exc:
        raise Fail("bad-input") from exc


def solve(kind, first_term=None, diff=None, ratio=None, n=None, terms=None, **kwargs):
    if first_term is None:
        first_term = kwargs.get("first-term")
    k = str(kind).strip().lower()
    if k not in ("ap", "gp"):
        raise Fail("bad-input")
    u1 = _rat(first_term, Fraction(1))
    d = _rat(diff, Fraction(0))
    q = _rat(ratio, Fraction(1))
    nn = int(str(n).strip()) if (n is not None and str(n).strip() != "") else 1
    if nn < 1:
        raise Fail("bad-input")

    if k == "ap":
        term_n = u1 + (nn - 1) * d
        sum_n = Fraction(nn, 2) * (2 * u1 + (nn - 1) * d)
        common = d
        is_ap = True
        is_gp = (d == 0)
    else:
        term_n = u1 * (q ** (nn - 1))
        if q == 1:
            sum_n = u1 * nn
        else:
            sum_n = u1 * (1 - q ** nn) / (1 - q)
        common = q
        is_gp = True
        is_ap = (q == 1) or (u1 == 0)

    if terms is not None and str(terms).strip() != "":
        tlist = [_rat(x) for x in str(terms).split(",") if x.strip()]
        if len(tlist) >= 3:
            cd = tlist[1] - tlist[0]
            is_ap = all(tlist[i + 1] - tlist[i] == cd for i in range(len(tlist) - 1))
            if tlist[0] != 0 and all(tlist[i] != 0 for i in range(len(tlist) - 1)):
                cr = tlist[1] / tlist[0]
                is_gp = all(tlist[i + 1] / tlist[i] == cr for i in range(len(tlist) - 1))
            else:
                is_gp = False

    return {
        "term-n": rat_text(term_n),
        "sum-n": rat_text(sum_n),
        "is-ap": "true" if is_ap else "false",
        "is-gp": "true" if is_gp else "false",
        "common": rat_text(common),
        "fraction": "0",
    }


def keys(inputs):
    parts = [f"kind = {inputs['kind']}"]
    for k in ("first-term", "diff", "ratio", "n"):
        if inputs.get(k) is not None:
            parts.append(f"{k} = {inputs[k]}")
    if inputs.get("terms"):
        parts.append(f"terms = {{{inputs['terms']}}}")
    return ", ".join(parts)


EDGE = [
    {"kind": "ap", "first-term": "1", "diff": "2", "n": "5"},
    {"kind": "ap", "first-term": "3", "diff": "0", "n": "4"},
    {"kind": "gp", "first-term": "2", "ratio": "3", "n": "4"},
    {"kind": "gp", "first-term": "5", "ratio": "1", "n": "6"},
]

EXAMPLES = [
    (
        {"kind": "ap", "first-term": "1", "diff": "2", "n": "5"},
        {
            "term-n": "9",
            "sum-n": "25",
            "is-ap": "true",
            "is-gp": "false",
            "common": "2",
            "fraction": "0",
        },
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        k = rng.choice(["ap", "gp"])
        u1 = Fraction(rng.randint(-6, 6), rng.randint(1, 3))
        nn = rng.randint(1, 6)
        if k == "ap":
            d = Fraction(rng.randint(-5, 5), rng.randint(1, 3))
            out.append({"kind": "ap", "first-term": rat_text(u1), "diff": rat_text(d), "n": str(nn)})
        else:
            q = Fraction(rng.randint(-3, 3), rng.randint(1, 2))
            out.append({"kind": "gp", "first-term": rat_text(u1), "ratio": rat_text(q), "n": str(nn)})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
