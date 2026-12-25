"""So fastlinalg mới với gói cũ (luật T8). Mỗi hạng mục >= 100 ca."""
import re
from fractions import Fraction

OLD_DIR = "LinAlgCompute"
OLD_PREAMBLE = r"\usepackage[nodraw]{fastlinalg}"
SEED = 20261222

KNOWN = {}

_REACTIONS = [
    "H2 + O2 -> H2O",
    "Fe + O2 -> Fe2O3",
    "N2 + H2 -> NH3",
    "CH4 + O2 -> CO2 + H2O",
    "C3H8 + O2 -> CO2 + H2O",
    "Al + O2 -> Al2O3",
    "Na + Cl2 -> NaCl",
    "K + H2O -> KOH + H2",
    "Ca + O2 -> CaO",
    "P + O2 -> P2O5",
]


def _rat(a, b):
    f = Fraction(a, b)
    return str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"


def _old_val(expr):
    return rf"\typeout{{LEGACY {expr}}}"


def system(rng, i):
    """Hệ phương trình tuyến tính 2x2 nghiệm duy nhất."""
    while True:
        a = rng.randint(-6, 6)
        b = rng.randint(-6, 6)
        c = rng.randint(-6, 6)
        d = rng.randint(-6, 6)
        det = a * d - b * c
        if det != 0:
            break
    x0 = rng.randint(-5, 5)
    y0 = rng.randint(-5, 5)
    e1 = a * x0 + b * y0
    e2 = c * x0 + d * y0
    old_eq = f"{a}*x+{b}*y={e1},{c}*x+{d}*y={e2}".replace("+-", "-")
    new_eq = [f"{a}x + {b}y = {e1}".replace("+ -", "- "), f"{c}x + {d}y = {e2}".replace("+ -", "- ")]
    method = rng.choice(["gauss", "cramer", "inverse"])
    old = (
        rf"\LPSystem{{o{i}}}[eq={{{old_eq}}},method={method}]"
        + _old_val(rf"c{i}.status = \LPVal{{o{i}.status}}")
        + _old_val(rf"c{i}.rank = \LPVal{{o{i}.rank}}")
    )
    return old, {"eq": ", ".join(new_eq), "vars": "x, y", "method": method}, ["status", "rank"]


def matrix(rng, i):
    """Ma trận 2x2: tính rank và det."""
    m = [[_rat(rng.randint(-5, 5), rng.randint(1, 3)) for _ in range(2)] for _ in range(2)]
    rows = ";".join(",".join(r) for r in m)
    old = (
        rf"\LPMatrix{{o{i}}}[entries={{{rows}}}]"
        + _old_val(rf"c{i}.det = \LPVal{{o{i}.det}}")
        + _old_val(rf"c{i}.rank = \LPVal{{o{i}.rank}}")
    )
    return old, {"entries": m}, ["det", "rank"]


def region(rng, i):
    """Miền nghiệm tam giác bị chặn: 0 <= x <= a, 0 <= y, x/a + y/b <= 1."""
    a = rng.randint(1, 8)
    b = rng.randint(1, 8)
    ineq = [f"x >= 0", f"y >= 0", f"{b}*x + {a}*y <= {a * b}"]
    old = (
        rf"\LPIneqSystem{{o{i}}}[ineq={{{','.join(ineq)}}}]"
        + _old_val(rf"c{i}.area = \LPVal{{o{i}.area}}")
    )
    return old, {"ineq": [f"x >= 0", f"y >= 0", f"{b}x + {a}y <= {a * b}"]}, ["area"]


def objective(rng, i):
    """Tối ưu tuyến tính trên miền tam giác x >= 0, y >= 0, x + y <= s."""
    s = rng.randint(2, 8)
    p = rng.randint(-6, 6)
    q = rng.randint(-6, 6)
    if p == 0 and q == 0:
        p = 1
    ineq_old = f"x>=0,y>=0,x+y<={s}"
    ineq_new = ["x >= 0", "y >= 0", f"x + y <= {s}"]
    expr_old = f"{p}*x+{q}*y".replace("+-", "-")
    expr_new = f"{p}x + {q}y".replace("+ -", "- ")
    old = (
        rf"\LPIneqSystem{{or{i}}}[ineq={{{ineq_old}}}]"
        rf"\LPObjective{{of{i}}}[expr={{{expr_old}}}]"
        rf"\LPOptimize{{o{i}}}[region=or{i},obj=of{i},goal=both]"
        + _old_val(rf"c{i}.max-value = \LPVal{{o{i}.max}}")
        + _old_val(rf"c{i}.min-value = \LPVal{{o{i}.min}}")
    )
    return old, {"ineq": ineq_new, "expr": expr_new}, ["max-value", "min-value"]


def reaction(rng, i):
    """Cân bằng phản ứng hóa học."""
    rxn = _REACTIONS[i % len(_REACTIONS)]
    n_spec = len(rxn.split("->")[0].split("+")) + len(rxn.split("->")[1].split("+"))
    coef_expr = ", ".join(rf"\LPVal{{o{i}.coefficient.{k}}}" for k in range(1, n_spec + 1))
    old = (
        rf"\LPBalanceChemEq[reaction={{{rxn}}},style=system,into=o{i}]"
        + _old_val(rf"c{i}.coefficients = {coef_expr}")
    )
    return old, {"reaction": rxn}, ["coefficients"]


def normalize(field, text):
    """Chuẩn hóa kết quả gói cũ về dạng Val của gói mới."""
    s = text.strip().replace("$", "")
    s = re.sub(r"\\frac\{([^}]+)\}\{([^}]+)\}", r"\1/\2", s)
    if field == "coefficients":
        return "".join(f"{{{p.strip()}}}" for p in s.split(","))
    return s.replace(" ", "")


CATEGORIES = {
    "system": (system, 100),
    "matrix": (matrix, 100),
    "region": (region, 100),
    "objective": (objective, 100),
    "reaction": (reaction, 100),
}
