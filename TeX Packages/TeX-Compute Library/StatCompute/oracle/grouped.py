"""Oracle của Grouped (faststat). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Grouped"
COMMAND = "StatSolveGrouped"
FIELDS = ["n", "midpoints", "widths", "mean", "median", "modal-class", "variance", "sd"]

_BIN_RE = re.compile(r"^\s*[\[(]\s*([^,;]+?)\s*[,;]\s*([^\]\)]+?)\s*[\])]\s*$")


def _fmt(x):
    from decimal import Decimal, ROUND_HALF_UP
    v = Decimal(str(x)).quantize(Decimal("0.000001"), rounding=ROUND_HALF_UP)
    if v == 0:
        return "0"
    s = format(v, "f").rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def solve(bins, freqs):
    braw = [b.strip() for b in re.findall(r"[\[(][^\]\)]+[\])]", str(bins))]
    if isinstance(freqs, (list, tuple)):
        fs = [float(x) for x in freqs]
    else:
        fs = [float(x.strip()) for x in str(freqs).split(",") if x.strip()]
    if not braw or len(braw) != len(fs):
        raise Fail("bad-input")
    los, his, mids, widths = [], [], [], []
    for b in braw:
        m = _BIN_RE.match(b)
        if not m:
            raise Fail("bad-input")
        lo, hi = float(m.group(1)), float(m.group(2))
        if hi <= lo:
            raise Fail("bad-input")
        los.append(lo)
        his.append(hi)
        mids.append((lo + hi) / 2.0)
        widths.append(hi - lo)
    n = sum(fs)
    if n <= 0:
        raise Fail("bad-input")
    mean = sum(m * f for m, f in zip(mids, fs)) / n
    var = sum(f * (m - mean) ** 2 for m, f in zip(mids, fs)) / n
    sd = math.sqrt(var)

    # Median class interpolation
    half = n / 2.0
    cum = 0.0
    med = mids[0]
    for lo, w, f in zip(los, widths, fs):
        if cum + f >= half and f > 0:
            med = lo + ((half - cum) / f) * w
            break
        cum += f

    modal_idx = max(range(len(fs)), key=lambda i: fs[i])
    return {
        "n": _fmt(n),
        "midpoints": ",".join(_fmt(m) for m in mids),
        "widths": ",".join(_fmt(w) for w in widths),
        "mean": _fmt(mean),
        "median": _fmt(med),
        "modal-class": braw[modal_idx].replace(" ", ""),
        "variance": _fmt(var),
        "sd": _fmt(sd),
    }


def keys(inputs):
    return f"bins = {{{inputs['bins']}}}, freqs = {{{inputs['freqs']}}}"


EDGE = [
    {"bins": "[0,10), [10,20)", "freqs": "5, 8"},
    {"bins": "[0,5), [5,10), [10,15)", "freqs": "3, 7, 5"},
]

EXAMPLES = [
    (
        {"bins": "[0,10), [10,20)", "freqs": "5, 8"},
        {
            "n": "13",
            "midpoints": "5,15",
            "widths": "10,10",
            "mean": "11.153846",
            "median": "11.875",
            "modal-class": "[10,20)",
            "variance": "23.668639",
            "sd": "4.865043",
        },
    ),
]


def cases(rng, count):
    out = list(EDGE)
    while len(out) < count:
        k = rng.randint(2, 5)
        w = rng.choice([5, 10, 20])
        bs = [f"[{i*w},{(i+1)*w})" for i in range(k)]
        fs = [str(rng.randint(1, 15)) for _ in range(k)]
        out.append({"bins": ", ".join(bs), "freqs": ", ".join(fs)})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
