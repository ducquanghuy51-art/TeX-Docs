"""Oracle của Karnaugh (fastset). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Karnaugh"
COMMAND = "SetSolveKarnaugh"
FIELDS = ["simplified", "implicants", "literal-count"]


def _parse_minterms(raw):
    if isinstance(raw, (list, tuple)):
        items = list(raw)
    else:
        text = str(raw).strip()
        if not text:
            return []
        items = [x.strip() for x in text.split(",") if x.strip()]
    out = []
    for item in items:
        try:
            v = int(item)
        except ValueError as exc:
            raise Fail("bad-input") from exc
        if v < 0:
            raise Fail("bad-input")
        if v not in out:
            out.append(v)
    return sorted(out)


def _parse_vars(raw, minterms):
    if raw is None or str(raw).strip() == "":
        mx = max(minterms) if minterms else 0
        nv = 2 if mx < 4 else (3 if mx < 8 else (4 if mx < 16 else 5))
        return ["a", "b", "c", "d"][:nv] if nv <= 4 else None
    if isinstance(raw, (list, tuple)):
        return [str(v).strip() for v in raw if str(v).strip()]
    return [v.strip() for v in str(raw).split(",") if v.strip()]


def _pattern_to_term(pat, vlist):
    parts = []
    for ch, v in zip(pat, vlist):
        if ch == "1":
            parts.append(v)
        elif ch == "0":
            parts.append(v + "'")
    return "".join(parts) if parts else "1"


def _combine(p1, p2):
    diffs = 0
    out = []
    for a, b in zip(p1, p2):
        if a != b:
            diffs += 1
            if diffs > 1:
                return None
            out.append("-")
        else:
            out.append(a)
    return "".join(out) if diffs == 1 else None


def _covers(pat, m, nv):
    bits = format(m, f"0{nv}b")
    return all(p == "-" or p == b for p, b in zip(pat, bits))


def solve(minterms, vars=None):
    ms = _parse_minterms(minterms)
    vlist = _parse_vars(vars, ms)
    if vlist is None or len(vlist) < 2 or len(vlist) > 4:
        raise Fail("bad-input")
    nv = len(vlist)
    if any(m >= (1 << nv) for m in ms):
        raise Fail("bad-input")
    if not ms:
        return {"simplified": "0", "implicants": "", "literal-count": "0"}
    if len(ms) == (1 << nv):
        return {"simplified": "1", "implicants": "1", "literal-count": "0"}

    # Quine-McCluskey prime implicants
    current = {format(m, f"0{nv}b") for m in ms}
    primes = set()
    while current:
        used = set()
        nxt = set()
        clist = sorted(current)
        for i in range(len(clist)):
            for j in range(i + 1, len(clist)):
                c = _combine(clist[i], clist[j])
                if c is not None:
                    used.add(clist[i])
                    used.add(clist[j])
                    nxt.add(c)
        primes.update(current - used)
        current = nxt

    # Essential prime implicants + deterministic greedy cover
    plist = sorted(primes)
    uncovered = set(ms)
    chosen = []
    while uncovered:
        # Look for minterm covered by only one remaining prime
        found = None
        for m in sorted(uncovered):
            cov = [p for p in plist if p not in chosen and _covers(p, m, nv)]
            if len(cov) == 1:
                found = cov[0]
                break
        if found is None:
            # Pick prime covering most uncovered, tie-break by fewest literals then lexicographic
            best = None
            best_key = None
            for p in plist:
                if p in chosen:
                    continue
                c_cnt = sum(1 for m in uncovered if _covers(p, m, nv))
                if c_cnt == 0:
                    continue
                lit = sum(1 for ch in p if ch != "-")
                key = (-c_cnt, lit, p)
                if best_key is None or key < best_key:
                    best_key = key
                    best = p
            found = best
        chosen.append(found)
        uncovered = {m for m in uncovered if not _covers(found, m, nv)}

    chosen.sort()
    terms = [_pattern_to_term(p, vlist) for p in chosen]
    lit_count = sum(1 for p in chosen for ch in p if ch != "-")
    return {
        "simplified": " + ".join(terms),
        "implicants": ",".join(terms),
        "literal-count": str(lit_count),
    }


def keys(inputs):
    parts = [f"minterms = {{{inputs['minterms']}}}"]
    if inputs.get("vars"):
        parts.append(f"vars = {{{inputs['vars']}}}")
    return ", ".join(parts)


EDGE = [
    {"minterms": "0", "vars": "a, b"},
    {"minterms": "0, 1, 2, 3", "vars": "a, b"},
    {"minterms": "0, 1, 2", "vars": "a, b"},
    {"minterms": "0, 2, 5, 7", "vars": "a, b, c"},
]

EXAMPLES = [
    (
        {"minterms": "0, 1, 2", "vars": "a, b"},
        {"simplified": "a' + b'", "implicants": "a',b'", "literal-count": "2"},
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        nv = rng.choice([2, 3])
        vs = ", ".join(["a", "b", "c"][:nv])
        limit = 1 << nv
        k = rng.randint(1, limit - 1)
        ms = sorted(rng.sample(range(limit), k))
        out.append({"minterms": ", ".join(str(m) for m in ms), "vars": vs})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
