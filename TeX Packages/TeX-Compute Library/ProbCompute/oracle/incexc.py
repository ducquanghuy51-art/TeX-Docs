"""Oracle của IncExc (fastprob). Viết từ định nghĩa toán (luật T11)."""
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, list_val, rat_val  # noqa: E402

OBJECT = "IncExc"
COMMAND = "ProbSolveIncExc"
FIELDS = [
    "universe",
    "union",
    "neither",
    "prob-union",
    "prob-neither",
    "at-least",
    "exactly",
    "exactly-zero",
]

_ITEM_RE = re.compile(
    r"^\s*([A-Za-z][A-Za-z0-9-]*(?:\s*&\s*[A-Za-z][A-Za-z0-9-]*)*)"
    r"\s*:\s*(\d+)\s*$"
)


def _parse_sets(sets):
    if isinstance(sets, str):
        pairs = []
        for chunk in sets.split(","):
            chunk = chunk.strip()
            if not chunk:
                continue
            m = _ITEM_RE.match(chunk)
            if not m:
                raise Fail("bad-input")
            pairs.append((m.group(1), int(m.group(2))))
    elif isinstance(sets, dict):
        pairs = []
        for k, v in sets.items():
            if not isinstance(v, int) or isinstance(v, bool) or v < 0:
                raise Fail("bad-input")
            key = re.sub(r"\s+", "", str(k))
            if not _ITEM_RE.match(f"{key}:{v}"):
                raise Fail("bad-input")
            pairs.append((key, v))
    else:
        raise Fail("bad-input")

    names = []
    for k, _ in pairs:
        k_clean = re.sub(r"\s+", "", k)
        if "&" not in k_clean:
            if k_clean in names:
                raise Fail("bad-input")
            names.append(k_clean)
    n = len(names)
    if n not in (2, 3):
        raise Fail("bad-input")

    idx = {name: i for i, name in enumerate(names)}
    counts = {}
    for k, val in pairs:
        parts = [p.strip() for p in re.sub(r"\s+", "", k).split("&")]
        mask = 0
        for p in parts:
            if p not in idx:
                raise Fail("bad-input")
            mask |= 1 << idx[p]
        if mask in counts:
            raise Fail("bad-input")
        counts[mask] = val

    full = (1 << n) - 1
    for m in range(1, full + 1):
        if m not in counts:
            raise Fail("bad-input")
    return n, counts


def solve(sets, universe=None):
    """Giải nguyên lý bao hàm - loại trừ cho 2 hoặc 3 tập hữu hạn."""
    n, counts = _parse_sets(sets)
    full = (1 << n) - 1

    # Nghịch đảo Mobius trên dàn Boole để tìm lực lượng từng miền nguyên tử.
    atom = dict(counts)
    for b in range(n):
        bit = 1 << b
        for m in range(1, full + 1):
            if (m & bit) == 0:
                atom[m] -= atom[m | bit]

    for m in range(1, full + 1):
        if atom[m] < 0:
            raise Fail("bad-input")

    union = sum(atom.values())
    exactly = [
        sum(v for m, v in atom.items() if m.bit_count() == k)
        for k in range(1, n + 1)
    ]
    at_least = [sum(exactly[j] for j in range(k, n)) for k in range(n)]

    if universe is not None:
        if isinstance(universe, Fraction):
            if universe.denominator != 1:
                raise Fail("bad-input")
            u = universe.numerator
        elif isinstance(universe, int) and not isinstance(universe, bool):
            u = universe
        else:
            raise Fail("bad-input")
        if u <= 0 or u < union:
            raise Fail("bad-input")
        neither = u - union
        return {
            "universe": str(u),
            "union": str(union),
            "neither": str(neither),
            "prob-union": rat_val(Fraction(union, u)),
            "prob-neither": rat_val(Fraction(neither, u)),
            "at-least": list_val(at_least),
            "exactly": list_val(exactly),
            "exactly-zero": str(neither),
        }

    return {
        "universe": "",
        "union": str(union),
        "neither": "",
        "prob-union": "",
        "prob-neither": "",
        "at-least": list_val(at_least),
        "exactly": list_val(exactly),
        "exactly-zero": "",
    }


def keys(inputs):
    """Chữ của các khóa nhập, như người dùng viết."""
    parts = ", ".join(f"{k}:{v}" for k, v in inputs["sets"].items())
    out = f"sets = {{{parts}}}"
    if inputs.get("universe") is not None:
        out += f", universe = {inputs['universe']}"
    return out


# Ca biên: luôn chạy, trước ca ngẫu nhiên.
EDGE = [
    {
        "sets": {"A": 40, "B": 35, "A&B": 12},
        "universe": 100,
    },
    {
        "sets": {"A": 40, "B": 35, "A&B": 12},
    },
    {
        "sets": {"A": 15, "B": 25, "A&B": 0},
        "universe": 40,
    },
    {
        "sets": {"A": 0, "B": 0, "A&B": 0},
        "universe": 10,
    },
    {
        "sets": {"A": 20, "B": 20, "A&B": 20},
        "universe": 20,
    },
    {
        "sets": {
            "A": 5 * 10**12,
            "B": 4 * 10**12,
            "A&B": 10**12,
        },
        "universe": 10**13,
    },
    {
        "sets": {
            "A": 30, "B": 28, "C": 25,
            "A&B": 10, "A&C": 8, "B&C": 7,
            "A&B&C": 3,
        },
        "universe": 80,
    },
    {
        "sets": {
            "A": 30, "B": 28, "C": 25,
            "A&B": 10, "A&C": 8, "B&C": 7,
            "A&B&C": 3,
        },
    },
    {
        "sets": {
            "Math": 20, "Phys": 18, "Chem": 15,
            "Phys&Math": 6, "Chem&Math": 5, "Chem&Phys": 4,
            "Chem&Phys&Math": 2,
        },
        "universe": 50,
    },
    {
        "sets": {"A": 10, "B": 10, "A&B": 15},
        "universe": 20,
    },
    {
        "sets": {"A": 40, "B": 35, "A&B": 12},
        "universe": 50,
    },
    {
        "sets": {"A": 10, "B": 10, "A&B": 5},
        "universe": 0,
    },
]

# Ví dụ tính tay: --self-test so solve() với chúng.
EXAMPLES = [
    (
        {"sets": {"A": 40, "B": 35, "A&B": 12}, "universe": 100},
        {
            "universe": "100",
            "union": "63",
            "neither": "37",
            "prob-union": "63/100",
            "prob-neither": "37/100",
            "at-least": "63, 12",
            "exactly": "51, 12",
            "exactly-zero": "37",
        },
    ),
    (
        {"sets": {"A": 40, "B": 35, "A&B": 12}},
        {
            "universe": "",
            "union": "63",
            "neither": "",
            "prob-union": "",
            "prob-neither": "",
            "at-least": "63, 12",
            "exactly": "51, 12",
            "exactly-zero": "",
        },
    ),
    (
        {
            "sets": {
                "A": 30, "B": 28, "C": 25,
                "A&B": 10, "A&C": 8, "B&C": 7,
                "A&B&C": 3,
            },
            "universe": 80,
        },
        {
            "universe": "80",
            "union": "61",
            "neither": "19",
            "prob-union": "61/80",
            "prob-neither": "19/80",
            "at-least": "61, 19, 3",
            "exactly": "42, 16, 3",
            "exactly-zero": "19",
        },
    ),
    (
        {"sets": {"A": 10, "B": 10, "A&B": 15}},
        "bad-input",
    ),
    (
        {"sets": {"A": 40, "B": 35, "A&B": 12}, "universe": 50},
        "bad-input",
    ),
]


def _rand_case(rng, names):
    n = len(names)
    full = (1 << n) - 1
    big = rng.random() < 0.08
    hi = 10**11 if big else 40
    atoms = {m: rng.randint(0, hi) for m in range(1, full + 1)}
    counts = {}
    for m in range(1, full + 1):
        total = 0
        for t in range(1, full + 1):
            if (t & m) == m:
                total += atoms[t]
        counts[m] = total

    # 8% ca lỗi: miền nguyên tử âm (tăng giao lên quá tập cha).
    if rng.random() < 0.08:
        counts[full] += rng.randint(1, hi if not big else 10**9)

    sets = {}
    for m in range(1, full + 1):
        parts = [names[i] for i in range(n) if (m >> i) & 1]
        if len(parts) > 1 and rng.random() < 0.3:
            parts.reverse()
        sets["&".join(parts)] = counts[m]

    union = sum(atoms.values())
    if rng.random() < 0.25:
        return {"sets": sets}
    if rng.random() < 0.05 and union > 0:
        u = rng.randint(1, union - 1)
    else:
        extra = rng.randint(0, hi)
        u = max(1, union + extra)
    return {"sets": sets, "universe": u}


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        names = ["A", "B"] if rng.random() < 0.5 else ["A", "B", "C"]
        out.append(_rand_case(rng, names))
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
