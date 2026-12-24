"""Oracle của Reaction (fastlinalg). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, list_val  # noqa: E402

OBJECT = "Reaction"
COMMAND = "LPSolveReaction"
FIELDS = ["status", "reactants", "products", "species", "coefficients"]

_TOKEN_RE = re.compile(r"[A-Z][a-z]?|\d{1,4}|[()]")


def _parse_formula(formula):
    """Phân tích công thức hóa học thành dict {nguyên tố: số nguyên tử}."""
    if not formula or "()" in formula:
        raise Fail("bad-input")
    tokens = _TOKEN_RE.findall(formula)
    if "".join(tokens) != formula:
        raise Fail("bad-input")
    counts = {}
    stack = []
    factor = 1
    pending = 0
    for tok in reversed(tokens):
        if tok == ")":
            stack.append(factor)
            factor *= max(pending, 1)
            pending = 0
        elif tok == "(":
            if pending != 0 or not stack:
                raise Fail("bad-input")
            factor = stack.pop()
        elif tok.isdigit():
            val = int(tok)
            if val <= 0 or pending != 0:
                raise Fail("bad-input")
            pending = val
        else:
            counts[tok] = counts.get(tok, 0) + factor * max(pending, 1)
            pending = 0
    if pending != 0 or stack:
        raise Fail("bad-input")
    return counts


def _parse_reaction(text):
    """Phân tích phản ứng 'A + B -> C + D' thành (n_r, n_p, species, elements, matrix)."""
    compact = re.sub(r"\s+", "", str(text))
    sides = compact.split("->")
    if len(sides) != 2 or not sides[0] or not sides[1]:
        raise Fail("bad-input")
    reactants = sides[0].split("+")
    products = sides[1].split("+")
    species = reactants + products
    elements = []
    elem_index = {}
    cols = []
    for idx, sp in enumerate(species):
        atoms = _parse_formula(sp)
        sign = 1 if idx < len(reactants) else -1
        col = {}
        for elem, cnt in atoms.items():
            if elem not in elem_index:
                elem_index[elem] = len(elements)
                elements.append(elem)
            col[elem_index[elem]] = sign * cnt
        cols.append(col)
    m = len(elements)
    n = len(species)
    matrix = [[Fraction(0) for _ in range(n)] for _ in range(m)]
    for j, col in enumerate(cols):
        for i, val in col.items():
            matrix[i][j] = Fraction(val)
    return len(reactants), len(products), species, elements, matrix


def _rref(matrix):
    """Đưa ma trận hữu tỉ về dạng bậc thang rút gọn (RREF), trả (grid, pivots)."""
    m = len(matrix)
    n = len(matrix[0]) if m else 0
    grid = [list(row) for row in matrix]
    pivots = {}  # col -> row
    row = 0
    for col in range(n):
        if row >= m:
            break
        piv = None
        for r in range(row, m):
            if grid[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        if piv != row:
            grid[row], grid[piv] = grid[piv], grid[row]
        scale = grid[row][col]
        grid[row] = [v / scale for v in grid[row]]
        for r in range(m):
            if r != row and grid[r][col] != 0:
                factor = grid[r][col]
                grid[r] = [grid[r][c] - factor * grid[row][c] for c in range(n)]
        pivots[col] = row
        row += 1
    return grid, pivots


def solve(reaction):
    """Cân bằng phản ứng hóa học trung hòa điện bằng nullspace hữu tỉ."""
    n_r, n_p, species, _elements, matrix = _parse_reaction(reaction)
    n = len(species)
    grid, pivots = _rref(matrix)
    rank = len(pivots)
    nullity = n - rank
    status = "balanced"
    coeffs = []
    if nullity == 0:
        status = "none"
    elif nullity > 1:
        status = "ambiguous"
    else:
        free_cols = [c for c in range(n) if c not in pivots]
        free_col = free_cols[0]
        vec = []
        for c in range(n):
            if c in pivots:
                val = -grid[pivots[c]][free_col]
            else:
                val = Fraction(1)
            vec.append(val)
        if any(v <= 0 for v in vec):
            status = "none"
        else:
            lcm = 1
            for v in vec:
                lcm = math.lcm(lcm, v.denominator)
            coeffs = [int(v * lcm) for v in vec]
    return {
        "status": status,
        "reactants": str(n_r),
        "products": str(n_p),
        "species": list_val(species),
        "coefficients": list_val(coeffs) if status == "balanced" else "",
    }


def keys(inputs):
    """Chữ của các khóa nhập, như người dùng viết."""
    return f"reaction = {{{inputs['reaction']}}}"


# Ca biên: luôn chạy, trước ca ngẫu nhiên.
EDGE = [
    {"reaction": "H2 + O2 -> H2O"},
    {"reaction": "Ca(OH)2 + H3PO4 -> Ca3(PO4)2 + H2O"},
    {"reaction": "Fe2(SO4)3 + NH3 + H2O -> Fe(OH)3 + (NH4)2SO4"},
    {"reaction": "KMnO4 + HCl -> KCl + MnCl2 + H2O + Cl2"},
    {"reaction": "Cu + HNO3 -> Cu(NO3)2 + NO + H2O"},
    {"reaction": "Fe(NO3)2 + H2SO4 -> Fe2(SO4)3 + Fe(NO3)3 + NO + H2O"},
    {"reaction": "Al + HCl -> AlCl3 + H2"},
    {"reaction": "C6H12O6 + O2 -> CO2 + H2O"},
    {"reaction": "H2 + O2 -> CO2"},
    {"reaction": "H2 + H2O -> O2"},
    {"reaction": "Fe + O2 -> FeO + Fe2O3"},
    {"reaction": "C + O2 -> CO + CO2"},
    {"reaction": "  NaOH  +  H2SO4  ->  Na2SO4  +  H2O  "},
    {"reaction": "A -> A"},
    {"reaction": "H2 + O2 ->"},
    {"reaction": "H2 + O2"},
    {"reaction": "H2 + O2 -> H2O -> H2O"},
    {"reaction": "H2O0 -> H2"},
    {"reaction": "Ca(OH2 -> CaO"},
    {"reaction": "2H2 + O2 -> H2O"},
    {"reaction": "H2 + () -> H2"},
    {"reaction": "h2 + O2 -> H2O"},
    {"reaction": ""},
]

# Ví dụ tính tay: --self-test so solve() với chúng.
EXAMPLES = [
    (
        {"reaction": "H2 + O2 -> H2O"},
        {
            "status": "balanced",
            "reactants": "2",
            "products": "1",
            "species": "H2, O2, H2O",
            "coefficients": "2, 1, 2",
        },
    ),
    (
        {"reaction": "Ca(OH)2 + H3PO4 -> Ca3(PO4)2 + H2O"},
        {
            "status": "balanced",
            "reactants": "2",
            "products": "2",
            "species": "Ca(OH)2, H3PO4, Ca3(PO4)2, H2O",
            "coefficients": "3, 2, 1, 6",
        },
    ),
    (
        {"reaction": "KMnO4 + HCl -> KCl + MnCl2 + H2O + Cl2"},
        {
            "status": "balanced",
            "reactants": "2",
            "products": "4",
            "species": "KMnO4, HCl, KCl, MnCl2, H2O, Cl2",
            "coefficients": "2, 16, 2, 2, 8, 5",
        },
    ),
    (
        {"reaction": "H2 + O2 -> CO2"},
        {
            "status": "none",
            "reactants": "2",
            "products": "1",
            "species": "H2, O2, CO2",
            "coefficients": "",
        },
    ),
    (
        {"reaction": "Fe + O2 -> FeO + Fe2O3"},
        {
            "status": "ambiguous",
            "reactants": "2",
            "products": "2",
            "species": "Fe, O2, FeO, Fe2O3",
            "coefficients": "",
        },
    ),
    (
        {"reaction": "2H2 + O2 -> H2O"},
        "bad-input",
    ),
]

_REAL_REACTIONS = [
    "N2 + H2 -> NH3",
    "Fe + O2 -> Fe2O3",
    "Fe + Cl2 -> FeCl3",
    "CH4 + O2 -> CO2 + H2O",
    "C2H6 + O2 -> CO2 + H2O",
    "C3H8 + O2 -> CO2 + H2O",
    "C4H10 + O2 -> CO2 + H2O",
    "C2H5OH + O2 -> CO2 + H2O",
    "Al + O2 -> Al2O3",
    "Al + H2SO4 -> Al2(SO4)3 + H2",
    "Fe2O3 + CO -> Fe + CO2",
    "Fe3O4 + H2 -> Fe + H2O",
    "Na2CO3 + HCl -> NaCl + H2O + CO2",
    "CaCO3 + HCl -> CaCl2 + H2O + CO2",
    "Mg(OH)2 + HCl -> MgCl2 + H2O",
    "Ba(OH)2 + H3PO4 -> Ba3(PO4)2 + H2O",
    "Al2(SO4)3 + BaCl2 -> BaSO4 + AlCl3",
    "FeCl3 + NaOH -> Fe(OH)3 + NaCl",
    "CuSO4 + NaOH -> Cu(OH)2 + Na2SO4",
    "Zn + HNO3 -> Zn(NO3)2 + NH4NO3 + H2O",
    "Cu + H2SO4 -> CuSO4 + SO2 + H2O",
    "P + O2 -> P2O5",
    "KClO3 -> KCl + O2",
    "H2O2 -> H2O + O2",
    "NH3 + O2 -> NO + H2O",
    "NH3 + O2 -> N2 + H2O",
    "SO2 + O2 -> SO3",
    "H2S + O2 -> SO2 + H2O",
    "AgNO3 + CaCl2 -> AgCl + Ca(NO3)2",
    "(NH4)2SO4 + NaOH -> Na2SO4 + NH3 + H2O",
    "Fe(OH)3 + H2SO4 -> Fe2(SO4)3 + H2O",
    "Cr2O3 + Al -> Al2O3 + Cr",
    "Pb(NO3)2 -> PbO + NO2 + O2",
    "Na + H2O -> NaOH + H2",
    "Ca + H2O -> Ca(OH)2 + H2",
    "Li + N2 -> Li3N",
    "C2H2 + O2 -> CO2 + H2O",
    "C6H6 + O2 -> CO2 + H2O",
    "HCl + O2 -> H2O + Cl2",
    "SiO2 + HF -> SiF4 + H2O",
    "K2Cr2O7 + HCl -> KCl + CrCl3 + Cl2 + H2O",
    "Ca3(PO4)2 + SiO2 + C -> CaSiO3 + CO + P4",
    "FeS2 + O2 -> Fe2O3 + SO2",
    "Mg3N2 + H2O -> Mg(OH)2 + NH3",
    "NaHCO3 -> Na2CO3 + H2O + CO2",
    "K + H2O -> KOH + H2",
    "CO2 + H2O -> C6H12O6 + O2",
    "NO2 + H2O -> HNO3 + NO",
    "Cl2 + NaOH -> NaCl + NaClO + H2O",
    "H3PO4 + KOH -> K3PO4 + H2O",
]

_POOL = ["H", "O", "N", "C", "S", "P", "Cl", "Na", "Ca", "Fe", "Al", "Mg", "K"]


def _random_formula(rng, elems):
    chosen = rng.sample(elems, rng.randint(1, min(3, len(elems))))
    parts = []
    for el in chosen:
        sub = rng.randint(1, 3)
        parts.append(el if sub == 1 else f"{el}{sub}")
    if len(parts) >= 2 and rng.random() < 0.35:
        mul = rng.randint(2, 3)
        return f"({''.join(parts[:2])}){mul}" + "".join(parts[2:])
    return "".join(parts)


def cases(rng, count):
    result = list(EDGE)
    for rxn in _REAL_REACTIONS:
        if len(result) >= count:
            return result[:count]
        result.append({"reaction": rxn})
    while len(result) < count:
        k = rng.randint(2, 4)
        elems = rng.sample(_POOL, k)
        n_r = rng.randint(1, 3)
        n_p = rng.randint(1, 3)
        lhs = [_random_formula(rng, elems) for _ in range(n_r)]
        rhs = [_random_formula(rng, elems) for _ in range(n_p)]
        result.append({"reaction": f"{' + '.join(lhs)} -> {' + '.join(rhs)}"})
    return result[:count]


if __name__ == "__main__":
    cli(sys.modules[__name__])
