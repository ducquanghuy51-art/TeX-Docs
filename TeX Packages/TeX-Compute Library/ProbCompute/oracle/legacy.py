"""So fastprob mới với gói cũ (luật T8). Mỗi hạng mục >= 100 ca."""
import re
from fractions import Fraction

OLD_DIR = "ProbCompute"
OLD_PREAMBLE = r"\usepackage[nodraw]{fastprob}"
SEED = 20261224

KNOWN = {}


def _rat(a, b):
    f = Fraction(a, b)
    return str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"


def _old_val(expr):
    return rf"\typeout{{LEGACY {expr}}}"


def count(rng, i):
    """Phép đếm tổ hợp: perm, comb, fact."""
    op = rng.choice(["perm", "comb", "fact"])
    if op == "fact":
        n = rng.randint(0, 10)
        old = (
            rf"\ProbCount{{o{i}}}[op=fact,n={n}]"
            + _old_val(rf"c{i}.value = \ProbVal{{o{i}.value}}")
        )
        return old, {"op": "fact", "n": str(n)}, ["value"]
    n = rng.randint(2, 12)
    k = rng.randint(0, n)
    old = (
        rf"\ProbCount{{o{i}}}[op={op},n={n},k={k}]"
        + _old_val(rf"c{i}.value = \ProbVal{{o{i}.value}}")
    )
    return old, {"op": op, "n": str(n), "k": str(k)}, ["value"]


def newton(rng, i):
    """Khai triển nhị thức Newton."""
    n = rng.randint(2, 7)
    a = rng.randint(1, 3)
    b = rng.choice([-3, -2, -1, 1, 2, 3])
    sgn = "+" if b > 0 else "-"
    expr = f"({a}*x{sgn}{abs(b)})^{n}"
    old = (
        rf"\ProbNewton{{o{i}}}[expr={{{expr}}}]"
        + _old_val(rf"c{i}.term-count = \ProbVal{{o{i}.term_count}}")
    )
    return old, {"expr": expr}, ["term-count"]


def classical(rng, i):
    """Xác suất cổ điển từ biểu thức đếm."""
    total = rng.randint(5, 12)
    r = rng.randint(1, 4)
    fav = rng.randint(1, total)
    if fav < r:
        fav = r
    fav_expr = f"C({fav},{r})"
    om_expr = f"C({total},{r})"
    old = (
        rf"\ProbClassical{{o{i}}}[favorable={{{fav_expr}}},omega={{{om_expr}}}]"
        + _old_val(rf"c{i}.prob = \ProbVal{{o{i}.prob}}")
    )
    return old, {"favorable": fav_expr, "omega": om_expr}, ["prob"]


def urn(rng, i):
    """Bài toán rút bóng từ hộp không hoàn lại."""
    red = rng.randint(2, 6)
    blue = rng.randint(2, 6)
    draw = rng.randint(1, min(4, red + blue))
    k = rng.randint(0, min(draw, red))
    ev = f"red>={k}"
    old = (
        rf"\ProbUrn{{o{i}}}[items={{red:{red},blue:{blue}}},draw={draw},event={{{ev}}}]"
        + _old_val(rf"c{i}.prob = \ProbVal{{o{i}.prob}}")
    )
    return old, {"items": f"red:{red}, blue:{blue}", "draw": str(draw), "event": ev}, ["prob"]


def incexc(rng, i):
    """Nguyên lý bao hàm - loại trừ 2 tập."""
    ab = rng.randint(0, 10)
    a = ab + rng.randint(1, 25)
    b = ab + rng.randint(1, 25)
    u = a + b - ab + rng.randint(5, 30)
    old = (
        rf"\ProbIncExc{{o{i}}}[sets={{A:{a},B:{b},A&B:{ab}}},universe={u}]"
        + _old_val(rf"c{i}.union = \ProbVal{{o{i}.union}}")
    )
    return old, {"sets": {"A": a, "B": b, "A&B": ab}, "universe": str(u)}, ["union"]


def table(rng, i):
    """Bảng chéo 2x2 số lượng: tổng."""
    a = rng.randint(1, 50)
    b = rng.randint(1, 50)
    c = rng.randint(1, 50)
    d = rng.randint(1, 50)
    old = (
        rf"\ProbTable{{o{i}}}[counts={{{{{a},{b}}},{{{c},{d}}}}},rows={{A,nA}},cols={{B,nB}}]"
        + _old_val(rf"c{i}.total = \ProbVal{{o{i}.total}}")
    )
    return old, {"counts": f"{a}, {b}; {c}, {d}", "rows": "A, nA", "cols": "B, nB"}, ["total"]


def distribution(rng, i):
    """Phân phối nhị thức: kỳ vọng."""
    n = rng.randint(2, 10)
    p = _rat(rng.randint(1, 4), 5)
    old = (
        rf"\ProbBinomial{{o{i}}}[n={n},p={p}]"
        + _old_val(rf"c{i}.mean = \ProbVal{{o{i}.mean}}")
    )
    return old, {"kind": "binomial", "n": str(n), "p": p}, ["mean"]


def rv(rng, i):
    """Biến ngẫu nhiên rời rạc tổng quát: kỳ vọng."""
    d1 = rng.randint(1, 3)
    d2 = rng.randint(1, 3)
    tot = d1 + d2 + rng.randint(1, 3)
    p1 = _rat(d1, tot)
    p2 = _rat(d2, tot)
    x1 = rng.randint(-3, 0)
    x2 = rng.randint(1, 3)
    x3 = rng.randint(4, 7)
    dist_str = f"{x1}/{p1}, {x2}/{p2}, {x3}/auto"
    old = (
        rf"\ProbRV{{o{i}}}[dist={{{dist_str}}}]"
        + _old_val(rf"c{i}.mean = \ProbVal{{o{i}.mean}}")
    )
    return old, {"dist": dist_str}, ["mean"]


def normalize(field, text):
    """Chuẩn hóa kết quả gói cũ về dạng Val của gói mới."""
    s = text.strip().replace("$", "")
    s = re.sub(r"\\frac\{([^}]+)\}\{([^}]+)\}", r"\1/\2", s)
    if "/" in s:
        try:
            a, b = s.split("/", 1)
            f = Fraction(int(a.strip()), int(b.strip()))
            return str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"
        except ValueError:
            pass
    return s


CATEGORIES = {
    "count": (count, 100),
    "newton": (newton, 100),
    "classical": (classical, 100),
    "urn": (urn, 100),
    "incexc": (incexc, 100),
    "table": (table, 100),
    "distribution": (distribution, 100),
    "rv": (rv, 100),
}
