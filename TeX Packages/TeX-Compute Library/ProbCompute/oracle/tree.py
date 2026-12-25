"""Oracle của Tree (fastprob). Viết từ định nghĩa toán (luật T11)."""
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, list_val, rat_val  # noqa: E402

OBJECT = "Tree"
COMMAND = "ProbSolveTree"
FIELDS = [
    "prob",
    "complement",
    "numerator",
    "denominator",
    "posterior",
    "branch-names",
    "branch-probs",
    "child-parents",
    "child-names",
    "child-probs",
]

_BRANCH_RE = re.compile(r"^\s*([A-Za-z][A-Za-z0-9]*)\s*/\s*(.+?)\s*$")
_CHILD_RE = re.compile(
    r"^\s*([A-Za-z][A-Za-z0-9]*)\s*/\s*([A-Za-z][A-Za-z0-9]*)\s*/\s*(.+?)\s*$"
)
_NUM_RE = re.compile(
    r"^\s*([+\-]?)\s*(\d+)(?:[.,](\d+)|\s*/\s*([+\-]?\d+))?\s*$"
)


def _parse_prob(raw):
    if isinstance(raw, Fraction):
        p = raw
    elif isinstance(raw, int) and not isinstance(raw, bool):
        p = Fraction(raw)
    elif isinstance(raw, str):
        m = _NUM_RE.match(raw)
        if not m:
            raise Fail("bad-input")
        sign, int_part, dec_part, den_part = m.groups()
        num_str = sign + int_part + (dec_part or "")
        if den_part is not None:
            den = int(den_part)
            if den == 0:
                raise Fail("bad-input")
            p = Fraction(int(num_str), den)
        else:
            den = 10 ** len(dec_part or "")
            p = Fraction(int(num_str), den)
    else:
        raise Fail("bad-input")
    if p < 0 or p > 1:
        raise Fail("bad-input")
    return p


def _parse_branches(branches):
    if not isinstance(branches, str) or not branches.strip():
        raise Fail("bad-input")
    out = []
    seen = set()
    total = Fraction(0)
    for chunk in branches.split(","):
        chunk = chunk.strip()
        if not chunk:
            continue
        m = _BRANCH_RE.match(chunk)
        if not m:
            raise Fail("bad-input")
        name, raw_p = m.group(1), m.group(2)
        if name in seen:
            raise Fail("bad-input")
        p = _parse_prob(raw_p)
        seen.add(name)
        out.append((name, p))
        total += p
    if not out or total != 1:
        raise Fail("bad-input")
    return out, seen


def _parse_children(children, branch_names):
    if children is None or (isinstance(children, str) and not children.strip()):
        return [], {}
    if not isinstance(children, str):
        raise Fail("bad-input")
    out = []
    seen = set()
    sums = {}
    for chunk in children.split(","):
        chunk = chunk.strip()
        if not chunk:
            continue
        m = _CHILD_RE.match(chunk)
        if not m:
            raise Fail("bad-input")
        parent, name, raw_p = m.group(1), m.group(2), m.group(3)
        if parent not in branch_names:
            raise Fail("bad-input")
        if (parent, name) in seen:
            raise Fail("bad-input")
        p = _parse_prob(raw_p)
        seen.add((parent, name))
        out.append((parent, name, p))
        sums[parent] = sums.get(parent, Fraction(0)) + p
    for total in sums.values():
        if total != 1:
            raise Fail("bad-input")
    return out, sums


def solve(
    branches,
    children=None,
    root_label=None,
    ask=None,
    event=None,
    hypothesis=None,
    evidence=None,
    **extra,
):
    """Giải sơ đồ cây xác suất, xác suất toàn phần và Bayes."""
    br_list, br_names = _parse_branches(branches)
    ch_list, _ = _parse_children(children, br_names)
    br_map = dict(br_list)
    ch_names = {name for _, name, _ in ch_list}
    cond = {(par, nm): p for par, nm, p in ch_list}

    result = {
        "prob": "",
        "complement": "",
        "numerator": "",
        "denominator": "",
        "posterior": "",
        "branch-names": list_val([name for name, _ in br_list]),
        "branch-probs": list_val([rat_val(p) for _, p in br_list]),
        "child-parents": list_val([par for par, _, _ in ch_list]),
        "child-names": list_val([nm for _, nm, _ in ch_list]),
        "child-probs": list_val([rat_val(p) for _, _, p in ch_list]),
    }

    if ask is None or (isinstance(ask, str) and not ask.strip()):
        return result

    ask_s = str(ask).strip()
    if ask_s == "total":
        if event is None or not str(event).strip():
            raise Fail("bad-input")
        ev = str(event).strip()
        if ev not in ch_names:
            raise Fail("bad-input")
        total_p = sum(
            (br_map[nm] * cond.get((nm, ev), Fraction(0)) for nm, _ in br_list),
            Fraction(0),
        )
        result["prob"] = rat_val(total_p)
        result["complement"] = rat_val(Fraction(1) - total_p)
        return result

    if ask_s == "bayes":
        if hypothesis is None or not str(hypothesis).strip():
            raise Fail("bad-input")
        if evidence is None or not str(evidence).strip():
            raise Fail("bad-input")
        hyp = str(hypothesis).strip()
        ev = str(evidence).strip()
        if hyp not in br_names or ev not in ch_names:
            raise Fail("bad-input")
        den = sum(
            (br_map[nm] * cond.get((nm, ev), Fraction(0)) for nm, _ in br_list),
            Fraction(0),
        )
        if den == 0:
            raise Fail("zero-division")
        num = br_map[hyp] * cond.get((hyp, ev), Fraction(0))
        post = num / den
        result["numerator"] = rat_val(num)
        result["denominator"] = rat_val(den)
        result["posterior"] = rat_val(post)
        result["prob"] = rat_val(post)
        result["complement"] = rat_val(Fraction(1) - post)
        return result

    raise Fail("bad-input")


def keys(inputs):
    """Chữ của các khóa nhập, như người dùng viết."""
    parts = [f"branches = {{{inputs['branches']}}}"]
    if inputs.get("children"):
        parts.append(f"children = {{{inputs['children']}}}")
    if inputs.get("root_label"):
        parts.append(f"root-label = {{{inputs['root_label']}}}")
    if inputs.get("ask"):
        parts.append(f"ask = {inputs['ask']}")
    if inputs.get("event"):
        parts.append(f"event = {inputs['event']}")
    if inputs.get("hypothesis"):
        parts.append(f"hypothesis = {inputs['hypothesis']}")
    if inputs.get("evidence"):
        parts.append(f"evidence = {inputs['evidence']}")
    return ", ".join(parts)


# Ca biên: luôn chạy, trước ca ngẫu nhiên.
EDGE = [
    {
        "branches": "A/3/5, B/2/5",
        "children": "A/X/1/5, A/Y/4/5, B/X/1/2, B/Y/1/2",
        "ask": "total",
        "event": "X",
    },
    {
        "branches": "A/0.6, B/0.4",
        "children": "A/X/0.2, A/Y/0.8, B/X/0.5, B/Y/0.5",
        "ask": "bayes",
        "hypothesis": "A",
        "evidence": "X",
    },
    {
        "branches": "A/1",
        "children": "A/X/1/3, A/Y/2/3",
        "ask": "total",
        "event": "X",
    },
    {
        "branches": "A/1",
        "children": "A/X/1",
    },
    {
        "branches": "A/1/2, B/1/2",
        "children": "A/X/0, A/Y/1, B/X/0, B/Y/1",
        "ask": "total",
        "event": "X",
    },
    {
        "branches": "A/1/2, B/1/2",
        "children": "A/X/0, A/Y/1, B/X/0, B/Y/1",
        "ask": "bayes",
        "hypothesis": "A",
        "evidence": "X",
    },
    {
        "branches": "A/1/2, B/1/2",
        "children": "A/X/1/3, A/Y/2/3",
        "ask": "bayes",
        "hypothesis": "B",
        "evidence": "X",
    },
    {
        "branches": "A/1/3, B/1/3, C/1/3",
        "children": "A/D/1/10, A/N/9/10, B/D/1/5, B/N/4/5, C/D/3/10, C/N/7/10",
        "ask": "bayes",
        "hypothesis": "C",
        "evidence": "D",
    },
    {
        "branches": "A/0.3, B/0.4",
        "children": "A/X/1",
        "ask": "total",
        "event": "X",
    },
    {
        "branches": "A/0.6, B/0.4",
        "children": "A/X/0.3, A/Y/0.5",
        "ask": "total",
        "event": "X",
    },
    {
        "branches": "A/0.6, B/0.4",
        "children": "C/X/1",
        "ask": "total",
        "event": "X",
    },
]

# Ví dụ tính tay: --self-test so solve() với chúng.
EXAMPLES = [
    (
        {
            "branches": "A/0.6, B/0.4",
            "children": "A/X/0.2, A/Y/0.8, B/X/0.5, B/Y/0.5",
            "ask": "total",
            "event": "X",
        },
        {
            "prob": "8/25",
            "complement": "17/25",
            "numerator": "",
            "denominator": "",
            "posterior": "",
            "branch-names": "A, B",
            "branch-probs": "3/5, 2/5",
            "child-parents": "A, A, B, B",
            "child-names": "X, Y, X, Y",
            "child-probs": "1/5, 4/5, 1/2, 1/2",
        },
    ),
    (
        {
            "branches": "A/0.6, B/0.4",
            "children": "A/X/0.2, A/Y/0.8, B/X/0.5, B/Y/0.5",
            "ask": "bayes",
            "hypothesis": "A",
            "evidence": "X",
        },
        {
            "prob": "3/8",
            "complement": "5/8",
            "numerator": "3/25",
            "denominator": "8/25",
            "posterior": "3/8",
            "branch-names": "A, B",
            "branch-probs": "3/5, 2/5",
            "child-parents": "A, A, B, B",
            "child-names": "X, Y, X, Y",
            "child-probs": "1/5, 4/5, 1/2, 1/2",
        },
    ),
    (
        {
            "branches": "A/1/3, B/1/3, C/1/3",
            "children": "A/D/1/10, A/N/9/10, B/D/1/5, B/N/4/5, C/D/3/10, C/N/7/10",
            "ask": "bayes",
            "hypothesis": "C",
            "evidence": "D",
        },
        {
            "prob": "1/2",
            "complement": "1/2",
            "numerator": "1/10",
            "denominator": "1/5",
            "posterior": "1/2",
            "branch-names": "A, B, C",
            "branch-probs": "1/3, 1/3, 1/3",
            "child-parents": "A, A, B, B, C, C",
            "child-names": "D, N, D, N, D, N",
            "child-probs": "1/10, 9/10, 1/5, 4/5, 3/10, 7/10",
        },
    ),
    (
        {"branches": "A/0.3, B/0.4"},
        "bad-input",
    ),
    (
        {
            "branches": "A/1/2, B/1/2",
            "children": "A/X/0, A/Y/1, B/X/0, B/Y/1",
            "ask": "bayes",
            "hypothesis": "A",
            "evidence": "X",
        },
        "zero-division",
    ),
]


def _rand_simplex(rng, k):
    ws = [rng.randint(0, 10) for _ in range(k)]
    if sum(ws) == 0:
        ws[rng.randrange(k)] = 1
    total = sum(ws)
    return [Fraction(w, total) for w in ws]


def _rand_case(rng):
    k = rng.randint(2, 4)
    br_names = [f"A{i + 1}" for i in range(k)]
    br_probs = _rand_simplex(rng, k)
    branches = ", ".join(
        f"{nm}/{rat_val(p)}" for nm, p in zip(br_names, br_probs)
    )

    m = rng.randint(2, 3)
    ch_names = [f"E{j + 1}" for j in range(m)]
    ch_parts = []
    for nm in br_names:
        if rng.random() < 0.15 and ch_parts:
            continue
        ps = _rand_simplex(rng, m)
        for cnm, p in zip(ch_names, ps):
            ch_parts.append(f"{nm}/{cnm}/{rat_val(p)}")
    children = ", ".join(ch_parts)

    r = rng.random()
    if r < 0.05:
        # Bad branch sum
        bad = f"{br_names[0]}/1/2, {br_names[1]}/1/3"
        return {"branches": bad, "children": children, "ask": "total", "event": ch_names[0]}
    if r < 0.2:
        return {"branches": branches, "children": children}
    if r < 0.6:
        return {
            "branches": branches,
            "children": children,
            "ask": "total",
            "event": rng.choice(ch_names),
        }
    return {
        "branches": branches,
        "children": children,
        "ask": "bayes",
        "hypothesis": rng.choice(br_names),
        "evidence": rng.choice(ch_names),
    }


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        out.append(_rand_case(rng))
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
