"""Oracle của Table (fastprob). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, list_val, rat_val  # noqa: E402

OBJECT = "Table"
COMMAND = "ProbSolveTable"
FIELDS = [
    "nrows",
    "ncols",
    "total",
    "independent",
    "row-sums",
    "col-sums",
    "cells",
    "branch-names",
    "branch-probs",
]


def _parse_int(raw):
    text = str(raw).strip()
    if not text:
        raise Fail("bad-input")
    if text[0] in "+-":
        sign_part = text[0]
        digits = text[1:].strip()
        if not digits.isdigit():
            raise Fail("bad-input")
        val = int(sign_part + digits)
    else:
        if not text.isdigit():
            raise Fail("bad-input")
        val = int(text)
    if val < 0:
        raise Fail("bad-input")
    return Fraction(val, 1)


def _parse_prob(raw):
    text = str(raw).strip().replace(",", ".")
    if not text:
        raise Fail("bad-input")
    try:
        val = Fraction(text)
    except (ValueError, ZeroDivisionError) as exc:
        raise Fail("bad-input") from exc
    if val < 0 or val > 1:
        raise Fail("bad-input")
    return val


def _parse_grid(raw, is_probs):
    if raw is None:
        raise Fail("missing-key")
    text = str(raw).strip()
    if not text:
        raise Fail("bad-input")
    row_strs = text.split(";")
    grid = []
    ncols = None
    parser = _parse_prob if is_probs else _parse_int
    for rstr in row_strs:
        rstr = rstr.strip()
        if not rstr:
            raise Fail("bad-input")
        parts = rstr.split(",")
        if ncols is None:
            ncols = len(parts)
            if ncols == 0:
                raise Fail("bad-input")
        elif len(parts) != ncols:
            raise Fail("bad-input")
        grid.append([parser(p) for p in parts])
    if not grid:
        raise Fail("bad-input")
    return grid, len(grid), ncols


def _parse_names(raw, expected, prefix):
    if raw is None:
        return [f"{prefix}{i}" for i in range(1, expected + 1)]
    if isinstance(raw, (list, tuple)):
        items = [str(x).strip() for x in raw]
    else:
        text = str(raw).strip()
        if not text:
            items = []
        else:
            items = [x.strip() for x in text.split(",") if x.strip()]
    if len(items) != expected:
        raise Fail("bad-input")
    return items


def solve(
    counts=None,
    probs=None,
    rows=None,
    cols=None,
    row_labels=None,
    col_labels=None,
    first="row",
    **kwargs,
):
    if "row-labels" in kwargs:
        row_labels = kwargs["row-labels"]
    if "col-labels" in kwargs:
        col_labels = kwargs["col-labels"]

    has_counts = counts is not None and str(counts).strip() != ""
    has_probs = probs is not None and str(probs).strip() != ""
    if has_counts and has_probs:
        raise Fail("bad-input")
    if not has_counts and not has_probs:
        raise Fail("missing-key")

    is_probs = has_probs
    grid, nrows, ncols = _parse_grid(probs if is_probs else counts, is_probs)

    row_names = _parse_names(rows, nrows, "R")
    col_names = _parse_names(cols, ncols, "C")
    if row_labels is not None:
        _parse_names(row_labels, nrows, "RL")
    if col_labels is not None:
        _parse_names(col_labels, ncols, "CL")

    first_val = str(first).strip() if first is not None else "row"
    if first_val == "":
        first_val = "row"
    if first_val not in ("row", "col"):
        raise Fail("bad-input")

    row_sums = [sum(row, Fraction(0)) for row in grid]
    col_sums = [
        sum((grid[i][j] for i in range(nrows)), Fraction(0))
        for j in range(ncols)
    ]
    total = sum(row_sums, Fraction(0))

    if is_probs:
        if total != 1:
            raise Fail("bad-input")
    else:
        if total == 0:
            raise Fail("bad-input")

    independent = True
    for i in range(nrows):
        for j in range(ncols):
            if grid[i][j] * total != row_sums[i] * col_sums[j]:
                independent = False
                break
        if not independent:
            break

    flat_cells = [grid[i][j] for i in range(nrows) for j in range(ncols)]
    if first_val == "row":
        bnames = row_names
        bprobs = [s / total for s in row_sums]
    else:
        bnames = col_names
        bprobs = [s / total for s in col_sums]

    return {
        "nrows": str(nrows),
        "ncols": str(ncols),
        "total": rat_val(total),
        "independent": "true" if independent else "false",
        "row-sums": list_val([rat_val(x) for x in row_sums]),
        "col-sums": list_val([rat_val(x) for x in col_sums]),
        "cells": list_val([rat_val(x) for x in flat_cells]),
        "branch-names": list_val(bnames),
        "branch-probs": list_val([rat_val(x) for x in bprobs]),
    }


def _fmt_list(val):
    if isinstance(val, (list, tuple)):
        return "{" + ", ".join(str(x) for x in val) + "}"
    return "{" + str(val) + "}"


def keys(inputs):
    """Chữ của các khóa nhập, như người dùng viết."""
    parts = []
    if inputs.get("counts") is not None:
        parts.append(f"counts = {{{inputs['counts']}}}")
    if inputs.get("probs") is not None:
        parts.append(f"probs = {{{inputs['probs']}}}")
    if inputs.get("rows") is not None:
        parts.append(f"rows = {_fmt_list(inputs['rows'])}")
    if inputs.get("cols") is not None:
        parts.append(f"cols = {_fmt_list(inputs['cols'])}")
    if inputs.get("row-labels") is not None:
        parts.append(f"row-labels = {_fmt_list(inputs['row-labels'])}")
    if inputs.get("col-labels") is not None:
        parts.append(f"col-labels = {_fmt_list(inputs['col-labels'])}")
    if inputs.get("first") is not None:
        parts.append(f"first = {inputs['first']}")
    return ", ".join(parts)


# Ca biên: luôn chạy, trước ca ngẫu nhiên.
EDGE = [
    {"counts": "38, 2; 12, 148", "rows": ["A", "nA"], "cols": ["B", "nB"]},
    {
        "counts": "38, 2; 12, 148",
        "rows": ["A", "nA"],
        "cols": ["B", "nB"],
        "first": "col",
    },
    {"counts": "10, 20; 20, 40"},
    {"counts": "10, 20; 20, 40", "first": "col"},
    {"counts": "5"},
    {"counts": "0, 0; 3, 5"},
    {"counts": "0, 4; 0, 6", "first": "col"},
    {"counts": "0, 0; 0, 0"},
    {"counts": "1, 2, 3; 4, 5, 6"},
    {"counts": "1, 2; 3, 4; 5, 6", "first": "col"},
    {
        "counts": "1, 2; 3, 4",
        "rows": ["X", "Y"],
        "cols": ["U", "V"],
        "row-labels": ["Row X", "Row Y"],
        "col-labels": ["Col U", "Col V"],
    },
    {"probs": "1/4, 1/4; 1/4, 1/4"},
    {"probs": "1/2, 1/6; 1/6, 1/6", "rows": ["A", "B"], "cols": ["C", "D"]},
    {"probs": "0.2, 0.3; 0.1, 0.4", "first": "col"},
    {"probs": "1"},
    {"probs": "0, 1/2; 1/2, 0"},
    {"probs": "1/2, 1/2; 1/2, 1/2"},
    {"probs": "1/3, 1/3; 1/3, 0"},
    {"probs": "-1/2, 1/2; 1/2, 1/2"},
    {"counts": "1, 2; 3, 4", "probs": "1/4, 1/4; 1/4, 1/4"},
    {},
    {"counts": "1, 2; 3"},
    {"counts": "1, -2; 3, 4"},
    {"counts": "1, 2; 3, 4", "rows": ["A"]},
    {"counts": "1, 2; 3, 4", "cols": ["A", "B", "C"]},
    {"counts": "1, 2; 3, 4", "first": "diag"},
]

# Ví dụ tính tay: --self-test so solve() với chúng.
EXAMPLES = [
    (
        {"counts": "38, 2; 12, 148", "rows": ["A", "nA"], "cols": ["B", "nB"]},
        {
            "nrows": "2",
            "ncols": "2",
            "total": "200",
            "independent": "false",
            "row-sums": "40, 160",
            "col-sums": "50, 150",
            "cells": "38, 2, 12, 148",
            "branch-names": "A, nA",
            "branch-probs": "1/5, 4/5",
        },
    ),
    (
        {
            "counts": "38, 2; 12, 148",
            "rows": ["A", "nA"],
            "cols": ["B", "nB"],
            "first": "col",
        },
        {
            "nrows": "2",
            "ncols": "2",
            "total": "200",
            "independent": "false",
            "row-sums": "40, 160",
            "col-sums": "50, 150",
            "cells": "38, 2, 12, 148",
            "branch-names": "B, nB",
            "branch-probs": "1/4, 3/4",
        },
    ),
    (
        {"counts": "10, 20; 20, 40"},
        {
            "nrows": "2",
            "ncols": "2",
            "total": "90",
            "independent": "true",
            "row-sums": "30, 60",
            "col-sums": "30, 60",
            "cells": "10, 20, 20, 40",
            "branch-names": "R1, R2",
            "branch-probs": "1/3, 2/3",
        },
    ),
    (
        {"probs": "1/4, 1/4; 1/4, 1/4"},
        {
            "nrows": "2",
            "ncols": "2",
            "total": "1",
            "independent": "true",
            "row-sums": "1/2, 1/2",
            "col-sums": "1/2, 1/2",
            "cells": "1/4, 1/4, 1/4, 1/4",
            "branch-names": "R1, R2",
            "branch-probs": "1/2, 1/2",
        },
    ),
    ({"counts": "1, 2; 3, 4", "probs": "1/4, 1/4; 1/4, 1/4"}, "bad-input"),
    ({}, "missing-key"),
    ({"probs": "1/2, 1/2; 1/2, 1/2"}, "bad-input"),
    ({"counts": "1, 2; 3"}, "bad-input"),
    ({"counts": "0, 0; 0, 0"}, "bad-input"),
]


def _random_case(rng):
    nrows = rng.randint(1, 4)
    ncols = rng.randint(1, 4)
    use_probs = rng.random() < 0.4
    case = {}
    if use_probs:
        if rng.random() < 0.35:
            # Independent probability table: outer product of row & col dists
            rw = [rng.randint(0, 5) for _ in range(nrows)]
            cw = [rng.randint(0, 5) for _ in range(ncols)]
            if sum(rw) == 0:
                rw[0] = 1
            if sum(cw) == 0:
                cw[0] = 1
            rt, ct = sum(rw), sum(cw)
            grid = [
                [Fraction(rw[i] * cw[j], rt * ct) for j in range(ncols)]
                for i in range(nrows)
            ]
        else:
            ws = [rng.randint(0, 10) for _ in range(nrows * ncols)]
            if sum(ws) == 0:
                ws[0] = 1
            tot = sum(ws)
            grid = [
                [Fraction(ws[i * ncols + j], tot) for j in range(ncols)]
                for i in range(nrows)
            ]
        case["probs"] = "; ".join(
            ", ".join(rat_val(c) for c in row) for row in grid
        )
    else:
        if rng.random() < 0.35:
            # Independent count table
            rw = [rng.randint(0, 8) for _ in range(nrows)]
            cw = [rng.randint(0, 8) for _ in range(ncols)]
            if sum(rw) == 0:
                rw[0] = 1
            if sum(cw) == 0:
                cw[0] = 1
            grid = [
                [rw[i] * cw[j] for j in range(ncols)] for i in range(nrows)
            ]
        else:
            grid = [
                [rng.randint(0, 20) for _ in range(ncols)]
                for _ in range(nrows)
            ]
            if sum(sum(r) for r in grid) == 0:
                grid[0][0] = 1
        case["counts"] = "; ".join(
            ", ".join(str(c) for c in row) for row in grid
        )
    if rng.random() < 0.5:
        case["rows"] = [f"R{i+1}x" for i in range(nrows)]
    if rng.random() < 0.5:
        case["cols"] = [f"C{j+1}y" for j in range(ncols)]
    if rng.random() < 0.5:
        case["first"] = rng.choice(("row", "col"))
    return case


def cases(rng, count):
    result = list(EDGE)
    while len(result) < count:
        result.append(_random_case(rng))
    return result[:count]


if __name__ == "__main__":
    cli(sys.modules[__name__])
