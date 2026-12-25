"""Oracle của Finance (fastseq). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, rat_text  # noqa: E402

OBJECT = "Finance"
COMMAND = "SeqSolveFinance"
FIELDS = ["future-value", "present-value", "interest", "payment", "schedule"]


def _rat(v, default=Fraction(0)):
    if v is None or str(v).strip() == "":
        return default
    try:
        return Fraction(str(v).strip())
    except ValueError as exc:
        raise Fail("bad-input") from exc


def solve(kind, principal=None, rate=None, periods=None, payment=None):
    k = str(kind).strip().lower()
    if k not in ("simple", "compound", "annuity", "loan"):
        raise Fail("bad-input")
    p = _rat(principal, Fraction(0))
    r = _rat(rate, Fraction(0))
    n = int(str(periods).strip()) if (periods is not None and str(periods).strip() != "") else 1
    pmt = _rat(payment, Fraction(0))
    if n < 0 or p < 0:
        raise Fail("bad-input")

    schedule = []
    if k == "simple":
        fv = p * (1 + r * n)
        pv = p
        interest = fv - p
        for t in range(1, n + 1):
            schedule.append(rat_text(p * (1 + r * t)))
    elif k == "compound":
        fv = p * ((1 + r) ** n)
        pv = p
        interest = fv - p
        for t in range(1, n + 1):
            schedule.append(rat_text(p * ((1 + r) ** t)))
    elif k == "annuity":
        if r == 0:
            fv = pmt * n
        else:
            fv = pmt * (((1 + r) ** n) - 1) / r
        pv = p
        interest = fv - pmt * n
        bal = Fraction(0)
        for _ in range(n):
            bal = bal * (1 + r) + pmt
            schedule.append(rat_text(bal))
    else:  # loan
        if n == 0:
            pmt_out = Fraction(0)
        elif r == 0:
            pmt_out = p / n
        else:
            f = (1 + r) ** n
            pmt_out = p * r * f / (f - 1)
        pmt = pmt_out
        fv = pmt * n
        pv = p
        interest = fv - p
        bal = p
        for _ in range(n):
            bal = bal * (1 + r) - pmt
            schedule.append(rat_text(bal))

    return {
        "future-value": rat_text(fv),
        "present-value": rat_text(pv),
        "interest": rat_text(interest),
        "payment": rat_text(pmt),
        "schedule": ",".join(schedule),
    }


def keys(inputs):
    parts = [f"kind = {inputs['kind']}"]
    for k in ("principal", "rate", "periods", "payment"):
        if inputs.get(k) is not None:
            parts.append(f"{k} = {inputs[k]}")
    return ", ".join(parts)


EDGE = [
    {"kind": "simple", "principal": "1000", "rate": "1/10", "periods": "3"},
    {"kind": "compound", "principal": "1000", "rate": "1/10", "periods": "3"},
    {"kind": "compound", "principal": "500", "rate": "0", "periods": "4"},
    {"kind": "annuity", "payment": "100", "rate": "1/10", "periods": "3"},
]

EXAMPLES = [
    (
        {"kind": "compound", "principal": "1000", "rate": "1/10", "periods": "3"},
        {
            "future-value": "1331",
            "present-value": "1000",
            "interest": "331",
            "payment": "0",
            "schedule": "1100,1210,1331",
        },
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        k = rng.choice(["simple", "compound", "annuity"])
        r = Fraction(rng.randint(0, 3), rng.choice([10, 20, 50]))
        n = rng.randint(1, 4)
        if k == "annuity":
            pmt = Fraction(rng.randint(1, 10) * 100)
            out.append({"kind": k, "payment": rat_text(pmt), "rate": rat_text(r), "periods": str(n)})
        else:
            p = Fraction(rng.randint(1, 10) * 100)
            out.append({"kind": k, "principal": rat_text(p), "rate": rat_text(r), "periods": str(n)})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
