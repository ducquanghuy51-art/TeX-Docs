"""Oracle của Venn (fastset). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Venn"
COMMAND = "SetSolveVenn"
FIELDS = ["universe", "union", "neither", "regions"]

_ITEM_RE = re.compile(r"^\s*([A-Za-z][A-Za-z0-9\-]*(?:\s*&\s*[A-Za-z][A-Za-z0-9\-]*)*)\s*:\s*(\d+)\s*$")


def _parse_sets(raw):
    if isinstance(raw, list):
        items = raw
    else:
        items = [s.strip() for s in str(raw).split(",") if s.strip()]
    if not items:
        raise Fail("bad-input")
    counts = {}
    names = []
    for item in items:
        m = _ITEM_RE.match(item)
        if not m:
            raise Fail("bad-input")
        parts = [p.strip() for p in m.group(1).split("&")]
        val = int(m.group(2))
        if val < 0:
            raise Fail("bad-input")
        for p in parts:
            if p not in names:
                names.append(p)
        key = frozenset(parts)
        counts[key] = val
    if len(names) not in (2, 3):
        raise Fail("bad-input")
    return names, counts


def solve(sets, universe=None):
    names, counts = _parse_sets(sets)
    n = len(names)
    # Build atomic regions via Mobius inversion over subsets of {0..n-1}
    total_masks = 1 << n
    def get_count(mask):
        fs = frozenset(names[i] for i in range(n) if (mask >> i) & 1)
        return counts.get(fs, 0)

    regions = []
    union_val = 0
    for r in range(1, total_masks):
        # exact region where precisely bits in r are present
        val = 0
        for s in range(total_masks):
            if (s & r) == r:
                diff_bits = bin(s ^ r).count("1")
                sign = 1 if (diff_bits % 2 == 0) else -1
                val += sign * get_count(s)
        if val < 0:
            raise Fail("bad-input")
        regions.append(str(val))
        union_val += val

    if universe is None or str(universe).strip() == "":
        u_val = union_val
    else:
        try:
            u_val = int(str(universe).strip())
        except ValueError as exc:
            raise Fail("bad-input") from exc
        if u_val < union_val:
            raise Fail("bad-input")
    neither = u_val - union_val
    return {
        "universe": str(u_val),
        "union": str(union_val),
        "neither": str(neither),
        "regions": ",".join(regions),
    }


def keys(inputs):
    parts = [f"sets = {{{inputs['sets']}}}"]
    if inputs.get("universe") is not None:
        parts.append(f"universe = {inputs['universe']}")
    return ", ".join(parts)


EDGE = [
    {"sets": "A:10, B:8, A&B:3", "universe": 20},
    {"sets": "A:5, B:5, A&B:0", "universe": 10},
    {"sets": "A:5, B:5, A&B:5", "universe": 5},
    {"sets": "A:10, B:8, C:6, A&B:3, A&C:2, B&C:1, A&B&C:1", "universe": 25},
]

EXAMPLES = [
    (
        {"sets": "A:10, B:8, A&B:3", "universe": 20},
        {"universe": "20", "union": "15", "neither": "5", "regions": "7,5,3"},
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        if rng.random() < 0.5:
            ab = rng.randint(0, 10)
            a_only = rng.randint(0, 15)
            b_only = rng.randint(0, 15)
            u = a_only + b_only + ab + rng.randint(0, 15)
            s = f"A:{a_only + ab}, B:{b_only + ab}, A&B:{ab}"
            out.append({"sets": s, "universe": u})
        else:
            r = [rng.randint(0, 6) for _ in range(7)]
            # r[0]=A, r[1]=B, r[2]=AB, r[3]=C, r[4]=AC, r[5]=BC, r[6]=ABC
            a = r[0] + r[2] + r[4] + r[6]
            b = r[1] + r[2] + r[5] + r[6]
            c = r[3] + r[4] + r[5] + r[6]
            ab = r[2] + r[6]
            ac = r[4] + r[6]
            bc = r[5] + r[6]
            abc = r[6]
            u = sum(r) + rng.randint(0, 15)
            s = f"A:{a}, B:{b}, C:{c}, A&B:{ab}, A&C:{ac}, B&C:{bc}, A&B&C:{abc}"
            out.append({"sets": s, "universe": u})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
