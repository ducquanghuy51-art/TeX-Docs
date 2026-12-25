"""Oracle của Finite (fastset). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Finite"
COMMAND = "SetSolveFinite"
FIELDS = ["elements", "size", "is-empty", "is-subset", "pairs", "power-count"]

_SET_RE = re.compile(r"([A-Za-z][A-Za-z0-9_]*)\s*=\s*\{([^}]*)\}")


def _parse_set_list(text):
    items = []
    for x in text.split(","):
        t = x.strip()
        if t and t not in items:
            items.append(t)
    return items


def _sort_elems(elems):
    def key(x):
        try:
            return (0, int(x), "")
        except ValueError:
            return (1, 0, x)
    return sorted(elems, key=key)


def _parse_sets(raw):
    text = str(raw)
    matches = _SET_RE.findall(text)
    if not matches:
        raise Fail("bad-input")
    return [(name, _parse_set_list(body)) for name, body in matches]


def solve(sets, universe_set=None, op="union", **kwargs):
    if universe_set is None:
        universe_set = kwargs.get("universe-set")
    parsed = _parse_sets(sets)
    if op is None or str(op).strip() == "":
        op = "union"
    op = str(op).strip().lower()
    a = set(parsed[0][1])
    b = set(parsed[1][1]) if len(parsed) >= 2 else set()
    u = set(_parse_set_list(str(universe_set).strip().strip("{}"))) if universe_set else set()

    pairs = []
    if op == "union":
        res = a | b
    elif op == "inter":
        res = a & b
    elif op == "diff":
        res = a - b
    elif op == "symdiff":
        res = a ^ b
    elif op == "comp":
        res = u - a
    elif op == "cartesian":
        res = set()
        sa, sb = _sort_elems(a), _sort_elems(b)
        pairs = [f"({x},{y})" for x in sa for y in sb]
        return {
            "elements": "",
            "size": str(len(pairs)),
            "is-empty": "true" if not pairs else "false",
            "is-subset": "true" if a.issubset(b) else "false",
            "pairs": ",".join(pairs),
            "power-count": str(1 << len(a)),
        }
    elif op == "powerset":
        res = a
    else:
        raise Fail("bad-input")

    elems = _sort_elems(res)
    return {
        "elements": ",".join(elems),
        "size": str(len(elems)),
        "is-empty": "true" if not elems else "false",
        "is-subset": "true" if a.issubset(b) else "false",
        "pairs": "",
        "power-count": str(1 << len(elems)),
    }


def keys(inputs):
    parts = [f"sets = {{{inputs['sets']}}}"]
    if inputs.get("universe-set"):
        parts.append(f"universe-set = {{{inputs['universe-set']}}}")
    if inputs.get("op"):
        parts.append(f"op = {inputs['op']}")
    return ", ".join(parts)


EDGE = [
    {"sets": "A={1,2}, B={2,3}", "op": "union"},
    {"sets": "A={1,2}, B={2,3}", "op": "inter"},
    {"sets": "A={1,2}, B={2,3}", "op": "diff"},
    {"sets": "A={1,2}, B={2,3}", "op": "symdiff"},
    {"sets": "A={1,2}, B={2,3}", "op": "cartesian"},
    {"sets": "A={1,2}", "universe-set": "{1,2,3,4}", "op": "comp"},
]

EXAMPLES = [
    (
        {"sets": "A={1,2}, B={2,3}", "op": "union"},
        {
            "elements": "1,2,3",
            "size": "3",
            "is-empty": "false",
            "is-subset": "false",
            "pairs": "",
            "power-count": "8",
        },
    ),
]


def cases(rng, count):
    out = list(EDGE)
    ops = ["union", "inter", "diff", "symdiff", "cartesian", "comp"]
    while len(out) < count:
        op = rng.choice(ops)
        sa = sorted(rng.sample(range(1, 10), rng.randint(1, 4)))
        sb = sorted(rng.sample(range(1, 10), rng.randint(1, 4)))
        s = f"A={{{','.join(map(str, sa))}}}, B={{{','.join(map(str, sb))}}}"
        entry = {"sets": s, "op": op}
        if op == "comp":
            su = sorted(set(sa) | set(rng.sample(range(1, 10), rng.randint(2, 5))))
            entry["universe-set"] = "{" + ",".join(map(str, su)) + "}"
        out.append(entry)
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
