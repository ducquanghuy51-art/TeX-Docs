"""Oracle của Matrix (fastlinalg). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, rat_text, rat_val  # noqa: E402

OBJECT = "Matrix"
COMMAND = "LPSolveMatrix"
FIELDS = ["rows", "cols", "entries", "rank", "det", "trace"]


def _matrix_val(mat):
    """Dạng Val hiện tại của tccore cho list<list<rat>>: {{{p}{q}}...}."""
    def cell(x):
        frac = Fraction(x)
        return f"{{{{{frac.numerator}}}{{{frac.denominator}}}}}"
    return "".join("{" + "".join(cell(x) for x in row) + "}" for row in mat)


def _parse_entries(entries):
    """Đọc chuỗi 'a, b; c, d' thành list[list[Fraction]]."""
    if isinstance(entries, list):
        return [[Fraction(x) for x in row] for row in entries]
    text = str(entries).strip()
    if not text:
        raise Fail("bad-input")
    rows = []
    cols = None
    for raw_row in text.split(";"):
        raw_row = raw_row.strip()
        if not raw_row:
            raise Fail("bad-input")
        cells = []
        for raw_cell in raw_row.split(","):
            raw_cell = raw_cell.strip()
            if not raw_cell:
                raise Fail("bad-input")
            try:
                cells.append(Fraction(raw_cell))
            except (ValueError, ZeroDivisionError) as exc:
                raise Fail("bad-input") from exc
        if cols is None:
            cols = len(cells)
        elif len(cells) != cols:
            raise Fail("bad-input")
        rows.append(cells)
    return rows


def _format_entries_key(mat):
    return "; ".join(", ".join(rat_text(x) for x in row) for row in mat)


def _rref_and_det(mat):
    """Khử Gauss-Jordan chính xác trên Q, trả (rank, det hoặc None, rref)."""
    m = len(mat)
    n = len(mat[0]) if m else 0
    grid = [list(row) for row in mat]
    rank = 0
    det = Fraction(1)
    for col in range(n):
        if rank >= m:
            break
        pivot_row = None
        for r in range(rank, m):
            if grid[r][col] != 0:
                pivot_row = r
                break
        if pivot_row is None:
            continue
        if pivot_row != rank:
            grid[rank], grid[pivot_row] = grid[pivot_row], grid[rank]
            det = -det
        pivot = grid[rank][col]
        det *= pivot
        grid[rank] = [v / pivot for v in grid[rank]]
        for r in range(m):
            if r != rank and grid[r][col] != 0:
                factor = grid[r][col]
                grid[r] = [grid[r][c] - factor * grid[rank][c] for c in range(n)]
        rank += 1
    if m == n:
        if rank < n:
            det = Fraction(0)
    else:
        det = None
    return rank, det, grid


def _mat_mul(a, b):
    m = len(a)
    k = len(a[0])
    n = len(b[0])
    if len(b) != k:
        raise Fail("bad-input")
    return [
        [sum((a[i][t] * b[t][j] for t in range(k)), Fraction(0)) for j in range(n)]
        for i in range(m)
    ]


def _mat_power(mat, power):
    n = len(mat)
    if n != len(mat[0]) or power < 0:
        raise Fail("bad-input")
    res = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    base = [list(row) for row in mat]
    exp = int(power)
    while exp > 0:
        if exp % 2 == 1:
            res = _mat_mul(res, base)
        exp //= 2
        if exp > 0:
            base = _mat_mul(base, base)
    return res


def _mat_inv(mat):
    n = len(mat)
    if n != len(mat[0]):
        raise Fail("bad-input")
    aug = [
        list(mat[i]) + [Fraction(1 if i == j else 0) for j in range(n)]
        for i in range(n)
    ]
    rank = 0
    for col in range(n):
        pivot_row = None
        for r in range(rank, n):
            if aug[r][col] != 0:
                pivot_row = r
                break
        if pivot_row is None:
            continue
        if pivot_row != rank:
            aug[rank], aug[pivot_row] = aug[pivot_row], aug[rank]
        pivot = aug[rank][col]
        aug[rank] = [v / pivot for v in aug[rank]]
        for r in range(n):
            if r != rank and aug[r][col] != 0:
                factor = aug[r][col]
                aug[r] = [aug[r][c] - factor * aug[rank][c] for c in range(2 * n)]
        rank += 1
    if rank < n:
        raise Fail("no-solution")
    return [row[n:] for row in aug]


def _apply_op(op, left, right=None, scalar=None, power=None):
    a = _parse_entries(left)
    if op == "add":
        b = _parse_entries(right)
        if len(a) != len(b) or len(a[0]) != len(b[0]):
            raise Fail("bad-input")
        return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
    if op == "sub":
        b = _parse_entries(right)
        if len(a) != len(b) or len(a[0]) != len(b[0]):
            raise Fail("bad-input")
        return [[a[i][j] - b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
    if op == "mul":
        return _mat_mul(a, _parse_entries(right))
    if op == "smul":
        if scalar is None:
            raise Fail("bad-input")
        k = Fraction(scalar)
        return [[k * x for x in row] for row in a]
    if op == "transpose":
        return [[a[i][j] for i in range(len(a))] for j in range(len(a[0]))]
    if op == "power":
        if power is None:
            raise Fail("bad-input")
        p = Fraction(power)
        if p.denominator != 1 or p.numerator < 0:
            raise Fail("bad-input")
        return _mat_power(a, p.numerator)
    if op == "inv":
        return _mat_inv(a)
    raise Fail("bad-input")


def solve(entries=None, op=None, left=None, right=None, scalar=None, power=None):
    """Trả {trường: dạng Val} cho ma trận hoặc phép toán ma trận."""
    if op is not None:
        if left is None:
            raise Fail("missing-key")
        mat = _apply_op(str(op), left, right=right, scalar=scalar, power=power)
    else:
        if entries is None:
            raise Fail("missing-key")
        mat = _parse_entries(entries)

    rows = len(mat)
    cols = len(mat[0]) if rows else 0
    rank, det, _ = _rref_and_det(mat)
    result = {
        "rows": str(rows),
        "cols": str(cols),
        "entries": _matrix_val(mat),
        "rank": str(rank),
    }
    if rows == cols:
        trace = sum((mat[i][i] for i in range(rows)), Fraction(0))
        result["det"] = rat_val(det)
        result["trace"] = rat_val(trace)
    return result


def keys(inputs):
    """Chữ của các khóa nhập cho LPSolveMatrix."""
    parts = []
    if "op" in inputs and inputs["op"] is not None:
        parts.append(f"op = {inputs['op']}")
    if "entries" in inputs and inputs["entries"] is not None:
        val = inputs["entries"]
        text = _format_entries_key(val) if isinstance(val, list) else str(val)
        parts.append(f"entries = {{{text}}}")
    if "left" in inputs and inputs["left"] is not None:
        parts.append(f"left = {inputs['left']}")
    if "right" in inputs and inputs["right"] is not None:
        parts.append(f"right = {inputs['right']}")
    if "scalar" in inputs and inputs["scalar"] is not None:
        parts.append(f"scalar = {rat_text(inputs['scalar'])}")
    if "power" in inputs and inputs["power"] is not None:
        parts.append(f"power = {int(inputs['power'])}")
    return ", ".join(parts)


# Ca biên (vuông để kiểm đủ cả 6 trường trong oracle.py).
EDGE = [
    {"entries": "0"},
    {"entries": "-7/3"},
    {"entries": "1, 0; 0, 1"},
    {"entries": "1, 2; 2, 4"},
    {"entries": "0, 1; 1, 0"},
    {"entries": "0, 0, 1; 1, 0, 0; 0, 1, 0"},
    {"entries": "1, 2, 3; 4, 5, 6; 7, 8, 9"},
    {"entries": "1/2, -1/3, 0; 2/3, 0, -5/4; 0, 3/2, 1/5"},
    {"entries": "1000000, 0; 0, 1/1000000"},
    {"entries": "2, -1, 0, 0; -1, 2, -1, 0; 0, -1, 2, -1; 0, 0, -1, 2"},
]

# Ví dụ tính tay: --self-test so solve() với chúng.
EXAMPLES = [
    (
        {"entries": "1, 2; 3, 4"},
        {
            "rows": "2",
            "cols": "2",
            "entries": "{{{1}{1}}{{2}{1}}}{{{3}{1}}{{4}{1}}}",
            "rank": "2",
            "det": "-2",
            "trace": "5",
        },
    ),
    (
        {"entries": "1, 2, 3; 4, 5, 6"},
        {
            "rows": "2",
            "cols": "3",
            "entries": "{{{1}{1}}{{2}{1}}{{3}{1}}}{{{4}{1}}{{5}{1}}{{6}{1}}}",
            "rank": "2",
        },
    ),
    (
        {"op": "add", "left": "1, 2; 3, 4", "right": "5, -2; 1, 0"},
        {
            "rows": "2",
            "cols": "2",
            "entries": "{{{6}{1}}{{0}{1}}}{{{4}{1}}{{4}{1}}}",
            "rank": "2",
            "det": "24",
            "trace": "10",
        },
    ),
    (
        {"op": "sub", "left": "1, 2; 3, 4", "right": "5, -2; 1, 0"},
        {
            "rows": "2",
            "cols": "2",
            "entries": "{{{-4}{1}}{{4}{1}}}{{{2}{1}}{{4}{1}}}",
            "rank": "2",
            "det": "-24",
            "trace": "0",
        },
    ),
    (
        {"op": "mul", "left": "1, 2; 3, 4", "right": "2, 0; 1, 2"},
        {
            "rows": "2",
            "cols": "2",
            "entries": "{{{4}{1}}{{4}{1}}}{{{10}{1}}{{8}{1}}}",
            "rank": "2",
            "det": "-8",
            "trace": "12",
        },
    ),
    (
        {"op": "smul", "left": "1, -2/3; 3, 0", "scalar": Fraction(3)},
        {
            "rows": "2",
            "cols": "2",
            "entries": "{{{3}{1}}{{-2}{1}}}{{{9}{1}}{{0}{1}}}",
            "rank": "2",
            "det": "18",
            "trace": "3",
        },
    ),
    (
        {"op": "transpose", "left": "1, 2; 3, 4"},
        {
            "rows": "2",
            "cols": "2",
            "entries": "{{{1}{1}}{{3}{1}}}{{{2}{1}}{{4}{1}}}",
            "rank": "2",
            "det": "-2",
            "trace": "5",
        },
    ),
    (
        {"op": "power", "left": "1, 1; 1, 0", "power": 4},
        {
            "rows": "2",
            "cols": "2",
            "entries": "{{{5}{1}}{{3}{1}}}{{{3}{1}}{{2}{1}}}",
            "rank": "2",
            "det": "1",
            "trace": "7",
        },
    ),
    (
        {"op": "inv", "left": "1, 2; 3, 4"},
        {
            "rows": "2",
            "cols": "2",
            "entries": "{{{-2}{1}}{{1}{1}}}{{{3}{2}}{{-1}{2}}}",
            "rank": "2",
            "det": "-1/2",
            "trace": "-5/2",
        },
    ),
    ({"op": "inv", "left": "1, 2; 2, 4"}, "no-solution"),
]


def cases(rng, count):
    def number():
        return Fraction(rng.randint(-12, 12), rng.randint(1, 6))

    result = list(EDGE)
    while len(result) < count:
        n = rng.choice([1, 2, 2, 3, 3, 3, 4])
        mat = [[number() for _ in range(n)] for _ in range(n)]
        result.append({"entries": _format_entries_key(mat)})
    return result[:count]


if __name__ == "__main__":
    cli(sys.modules[__name__])
