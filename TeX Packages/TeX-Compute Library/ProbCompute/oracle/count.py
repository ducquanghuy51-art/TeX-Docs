"""Oracle của Count (fastprob). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Count"
COMMAND = "ProbSolveCount"
FIELDS = ["value"]

VALID_OPS = (
    "fact",
    "perm",
    "comb",
    "comb-rep",
    "multinomial",
    "derangement",
    "stirling2",
    "catalan",
)


def _as_nonneg_int(val, name):
    if val is None or isinstance(val, bool):
        raise Fail("missing-key" if val is None else "bad-input")
    if isinstance(val, int):
        n = val
    else:
        text = str(val).strip()
        if not text:
            raise Fail("missing-key")
        try:
            n = int(text)
        except ValueError as exc:
            raise Fail("bad-input") from exc
    if n < 0:
        raise Fail("bad-input")
    return n


def _parse_parts(parts):
    if parts is None:
        raise Fail("missing-key")
    if isinstance(parts, (list, tuple)):
        raw = list(parts)
    else:
        text = str(parts).strip()
        if not text:
            raise Fail("missing-key")
        raw = [item.strip() for item in text.split(",") if item.strip()]
    if not raw:
        raise Fail("bad-input")
    out = []
    for item in raw:
        out.append(_as_nonneg_int(item, "parts"))
    return out


def _derangement(n):
    if n == 0:
        return 1
    if n == 1:
        return 0
    val = 1
    for i in range(1, n + 1):
        val = i * val + (-1 if i % 2 == 1 else 1)
    return val


def _stirling2(n, k):
    if n == 0 and k == 0:
        return 1
    if n == 0 or k == 0 or k > n:
        return 0
    row = [0] * (k + 1)
    row[0] = 1
    for i in range(1, n + 1):
        hi = min(i, k)
        for j in range(hi, 0, -1):
            row[j] = j * row[j] + row[j - 1]
        row[0] = 0
    return row[k]


def _catalan(n):
    return math.comb(2 * n, n) // (n + 1)


def _multinomial(parts, n=None):
    plist = _parse_parts(parts)
    total = sum(plist)
    if n is not None:
        n_val = _as_nonneg_int(n, "n")
        if n_val != total:
            raise Fail("bad-input")
    else:
        n_val = total
    res = 1
    rem = n_val
    for p in plist:
        res *= math.comb(rem, p)
        rem -= p
    return res


def solve(op, n=None, k=None, parts=None):
    op_name = str(op).strip() if op is not None else ""
    if op_name not in VALID_OPS:
        raise Fail("bad-input")
    if op_name == "fact":
        nv = _as_nonneg_int(n, "n")
        return {"value": str(math.factorial(nv))}
    if op_name == "perm":
        nv = _as_nonneg_int(n, "n")
        kv = _as_nonneg_int(k, "k")
        if kv > nv:
            raise Fail("bad-input")
        return {"value": str(math.perm(nv, kv))}
    if op_name == "comb":
        nv = _as_nonneg_int(n, "n")
        kv = _as_nonneg_int(k, "k")
        if kv > nv:
            raise Fail("bad-input")
        return {"value": str(math.comb(nv, kv))}
    if op_name == "comb-rep":
        nv = _as_nonneg_int(n, "n")
        kv = _as_nonneg_int(k, "k")
        if kv == 0:
            return {"value": "1"}
        if nv == 0:
            return {"value": "0"}
        return {"value": str(math.comb(nv + kv - 1, kv))}
    if op_name == "multinomial":
        return {"value": str(_multinomial(parts, n))}
    if op_name == "derangement":
        nv = _as_nonneg_int(n, "n")
        return {"value": str(_derangement(nv))}
    if op_name == "stirling2":
        nv = _as_nonneg_int(n, "n")
        kv = _as_nonneg_int(k, "k")
        return {"value": str(_stirling2(nv, kv))}
    if op_name == "catalan":
        nv = _as_nonneg_int(n, "n")
        return {"value": str(_catalan(nv))}
    raise Fail("bad-input")


def keys(inputs):
    """Chữ của các khóa nhập, như người dùng viết."""
    parts = [f"op = {inputs['op']}"]
    if inputs.get("n") is not None:
        parts.append(f"n = {inputs['n']}")
    if inputs.get("k") is not None:
        parts.append(f"k = {inputs['k']}")
    if inputs.get("parts") is not None:
        plist = ",".join(str(x) for x in inputs["parts"])
        parts.append(f"parts = {{{plist}}}")
    return ", ".join(parts)


# Ca biên: luôn chạy, trước ca ngẫu nhiên.
EDGE = [
    {"op": "fact", "n": 0},
    {"op": "fact", "n": 1},
    {"op": "fact", "n": 25},
    {"op": "perm", "n": 0, "k": 0},
    {"op": "perm", "n": 5, "k": 0},
    {"op": "perm", "n": 5, "k": 5},
    {"op": "perm", "n": 3, "k": 5},
    {"op": "comb", "n": 0, "k": 0},
    {"op": "comb", "n": 10, "k": 0},
    {"op": "comb", "n": 10, "k": 10},
    {"op": "comb", "n": 4, "k": 7},
    {"op": "comb-rep", "n": 0, "k": 0},
    {"op": "comb-rep", "n": 0, "k": 4},
    {"op": "comb-rep", "n": 5, "k": 0},
    {"op": "comb-rep", "n": 3, "k": 4},
    {"op": "multinomial", "n": 0, "parts": [0]},
    {"op": "multinomial", "n": 0, "parts": [0, 0]},
    {"op": "multinomial", "n": 5, "parts": [2, 2, 1]},
    {"op": "multinomial", "parts": [2, 2, 1]},
    {"op": "multinomial", "n": 6, "parts": [2, 2, 1]},
    {"op": "derangement", "n": 0},
    {"op": "derangement", "n": 1},
    {"op": "derangement", "n": 2},
    {"op": "derangement", "n": 5},
    {"op": "stirling2", "n": 0, "k": 0},
    {"op": "stirling2", "n": 5, "k": 0},
    {"op": "stirling2", "n": 0, "k": 3},
    {"op": "stirling2", "n": 3, "k": 5},
    {"op": "stirling2", "n": 5, "k": 5},
    {"op": "stirling2", "n": 5, "k": 3},
    {"op": "catalan", "n": 0},
    {"op": "catalan", "n": 1},
    {"op": "catalan", "n": 5},
    {"op": "fact", "n": -1},
    {"op": "comb", "n": -2, "k": 1},
]

# Ví dụ tính tay: --self-test so solve() với chúng.
EXAMPLES = [
    ({"op": "fact", "n": 0}, {"value": "1"}),
    ({"op": "fact", "n": 5}, {"value": "120"}),
    ({"op": "fact", "n": 21}, {"value": "51090942171709440000"}),
    ({"op": "perm", "n": 5, "k": 3}, {"value": "60"}),
    ({"op": "perm", "n": 3, "k": 5}, "bad-input"),
    ({"op": "comb", "n": 10, "k": 3}, {"value": "120"}),
    ({"op": "comb", "n": 3, "k": 5}, "bad-input"),
    ({"op": "comb-rep", "n": 3, "k": 4}, {"value": "15"}),
    ({"op": "comb-rep", "n": 0, "k": 3}, {"value": "0"}),
    ({"op": "comb-rep", "n": 0, "k": 0}, {"value": "1"}),
    ({"op": "multinomial", "n": 5, "parts": [2, 2, 1]}, {"value": "30"}),
    ({"op": "multinomial", "parts": [3, 2, 1]}, {"value": "60"}),
    ({"op": "multinomial", "n": 4, "parts": [2, 1]}, "bad-input"),
    ({"op": "derangement", "n": 4}, {"value": "9"}),
    ({"op": "derangement", "n": 5}, {"value": "44"}),
    ({"op": "stirling2", "n": 4, "k": 2}, {"value": "7"}),
    ({"op": "stirling2", "n": 5, "k": 3}, {"value": "25"}),
    ({"op": "stirling2", "n": 2, "k": 5}, {"value": "0"}),
    ({"op": "catalan", "n": 4}, {"value": "14"}),
    ({"op": "catalan", "n": 5}, {"value": "42"}),
]


def _random_case(rng):
    op = rng.choice(VALID_OPS)
    if op == "fact":
        return {"op": op, "n": rng.randint(0, 28)}
    if op == "perm":
        n = rng.randint(0, 22)
        k = rng.randint(0, n)
        return {"op": op, "n": n, "k": k}
    if op == "comb":
        n = rng.randint(0, 30)
        k = rng.randint(0, n)
        return {"op": op, "n": n, "k": k}
    if op == "comb-rep":
        n = rng.randint(0, 18)
        k = rng.randint(0, 18)
        return {"op": op, "n": n, "k": k}
    if op == "multinomial":
        m = rng.randint(1, 5)
        parts = [rng.randint(0, 5) for _ in range(m)]
        if rng.random() < 0.7:
            return {"op": op, "n": sum(parts), "parts": parts}
        return {"op": op, "parts": parts}
    if op == "derangement":
        return {"op": op, "n": rng.randint(0, 24)}
    if op == "stirling2":
        n = rng.randint(0, 18)
        k = rng.randint(0, n + 2)
        return {"op": op, "n": n, "k": k}
    return {"op": "catalan", "n": rng.randint(0, 20)}


def cases(rng, count):
    result = list(EDGE)
    while len(result) < count:
        result.append(_random_case(rng))
    return result[:count]


if __name__ == "__main__":
    cli(sys.modules[__name__])
