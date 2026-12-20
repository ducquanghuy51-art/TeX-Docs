#!/usr/bin/env python3
"""So kết quả gói cũ với gói mới trên cùng đầu vào (plan-003, T8).

    python tools/compare_legacy.py [hạng-mục ...]

Chỉ chạy được trong monorepo, khi gói cũ còn ở `TeX-Compute Packages/`.
Mỗi hạng mục biên dịch một tài liệu cho mỗi gói rồi so từng trường bằng
phân số chính xác. Trả mã 1 nếu có chênh lệch.
"""
import os
import random
import re
import sys
import tempfile
from fractions import Fraction
from pathlib import Path

from texrun import LIBRARY, run

OLD = LIBRARY.parent / "TeX-Compute Packages" / "LinAlgCompute"
NEW = LIBRARY / "LinAlgCompute"
SEED = 20261220
BATCH = 30


def term(value, name, star):
    text = "" if abs(value) == 1 and name else str(abs(value))
    return ("-" if value < 0 else "+") + text + (star if text and name else "") + name


def linear(coefficients, names, star):
    """Vế trái; gói cũ cần dấu `*` giữa số và ẩn."""
    text = "".join(term(c, v, star) for c, v in zip(coefficients, names) if c)
    return text.lstrip("+") or f"0{star}{names[0]}"


# --- đầu vào: mỗi ca là (mã gói cũ, mã gói mới) -------------------------

def systems(rng, i):
    n, m = rng.randint(1, 3), rng.randint(1, 3)
    names = "xyz"[:n]
    value = lambda: Fraction(rng.randint(-3, 3), rng.choice([1, 1, 1, 2, 3]))
    rows = [[value() for _ in range(n + 1)] for _ in range(m)]
    if m > 1 and rng.random() < 0.3:
        rows[-1] = [2 * v for v in rows[0]]

    def equations(star):
        return ",".join(f"{linear(r[:n], names, star)}={r[n]}" for r in rows)

    vars_ = ",".join(names)
    return (f"\\LPSystem{{c{i}}}[eq={{{equations('*')}}},vars={{{vars_}}}]",
            f"\\LPDefineSystem{{id=c{i},eq={{{equations('')}}},vars={{{vars_}}}}}\\LPSolveSystem{{id=c{i}}}")


def parametric(rng, i):
    def coefficient():
        return rng.choice(["-2", "-1", "1", "2", "3", "m", "m", "-m"])

    rows = [[coefficient(), coefficient(), rng.choice(["0", "1", "2", "-1", "m", "m+1"])] for _ in range(2)]

    def equations(star):
        def one(c, name):
            if c in ("1", "-1"):
                return c[:-1] + name
            return f"{c}{star}{name}"

        def joined(a, b):
            second = one(b, "y")
            return one(a, "x") + ("" if second.startswith("-") else "+") + second

        return ",".join(f"{joined(a, b)}={c}" for a, b, c in rows)

    return (f"\\LPSystem{{c{i}}}[eq={{{equations('*')}}},vars={{x,y}},param=m]",
            f"\\LPDefineSystem{{id=c{i},eq={{{equations(' ')}}},vars={{x,y}},param=m}}\\LPSolveSystem{{id=c{i}}}")


def matrices(rng, i):
    n = rng.randint(1, 3)
    value = lambda: Fraction(rng.randint(-3, 3), rng.choice([1, 1, 2, 3]))
    rows = [[value() for _ in range(n)] for _ in range(n)]
    if n > 1 and rng.random() < 0.25:
        rows[-1] = [2 * v for v in rows[0]]
    entries = ";".join(",".join(map(str, r)) for r in rows)
    return (f"\\LPMatrix{{c{i}}}[entries={{{entries}}}]",
            f"\\LPDefineMatrix{{id=c{i},entries={{{entries}}}}}\\LPSolveMatrix{{id=c{i}}}")


def inequalities(rng):
    rows = []
    for _ in range(rng.randint(2, 4)):
        a, b = 0, 0
        while not a and not b:
            a, b = rng.randint(-3, 3), rng.randint(-3, 3)
        rows.append((a, b, rng.choice(["<=", "<=", ">=", "<"]), rng.randint(-4, 8)))
    if rng.random() < 0.6:
        rows += [(1, 0, ">=", 0), (0, 1, rng.choice([">=", ">"]), 0)]

    def text(star):
        return ",".join(f"{linear((a, b), 'xy', star)}{rel}{c}" for a, b, rel, c in rows)

    return text


def regions(rng, i):
    text = inequalities(rng)
    return (f"\\LPIneqSystem{{c{i}}}[ineq={{{text('*')}}},vars={{x,y}}]",
            f"\\LPDefineRegion{{id=c{i},ineq={{{text('')}}},vars={{x,y}}}}\\LPSolveRegion{{id=c{i}}}")


def optima(rng, i):
    text = inequalities(rng)
    goal = (rng.randint(-4, 5), rng.randint(-4, 5))
    return (f"\\LPIneqSystem{{r{i}}}[ineq={{{text('*')}}},vars={{x,y}}]"
            f"\\LPObjective{{f{i}}}[expr={{{linear(goal, 'xy', '*')}}},vars={{x,y}}]"
            f"\\LPOptimize{{c{i}}}[region=r{i},obj=f{i},goal=both]",
            f"\\LPDefineRegion{{id=r{i},ineq={{{text('')}}},vars={{x,y}}}}\\LPSolveRegion{{id=r{i}}}"
            f"\\LPSolveOptimum{{id=c{i},region=r{i},expr={{{linear(goal, 'xy', '')}}}}}")


REACTIONS = [
    "Fe + O2 -> Fe2O3", "H2 + O2 -> H2O", "CH4 + O2 -> CO2 + H2O", "C3H8 + O2 -> CO2 + H2O",
    "Al + HCl -> AlCl3 + H2", "KClO3 -> KCl + O2", "N2 + H2 -> NH3", "Fe2O3 + CO -> Fe + CO2",
    "KMnO4 + HCl -> KCl + MnCl2 + Cl2 + H2O", "Cu + HNO3 -> Cu(NO3)2 + NO + H2O",
    "Ca(OH)2 + H3PO4 -> Ca3(PO4)2 + H2O", "C2H5OH + O2 -> CO2 + H2O", "Na + H2O -> NaOH + H2",
    "FeS2 + O2 -> Fe2O3 + SO2", "Al2(SO4)3 + NaOH -> Al(OH)3 + Na2SO4", "P + O2 -> P2O5",
]


def reactions(_rng, i):
    text = REACTIONS[i]
    return (f"\\LPBalanceChemEq[reaction={{{text}}},style=system,into=c{i}]",
            f"\\LPSolveReaction{{id=c{i},reaction={{{text}}}}}")


# --- đọc trường -----------------------------------------------------------

def rational(text):
    """`{p}{q}` (gói mới) hoặc `p/q` (gói cũ)."""
    found = re.fullmatch(r"\{(-?\d+)\}\{(\d+)\}", text)
    return Fraction(int(found[1]), int(found[2])) if found else Fraction(text)


def pick(fields, names):
    return {k: rational(fields[v]) for k, v in names.items() if v in fields}


def system_view(fields, old):
    view = {k: fields.get(k) for k in ("status", "rank", "rank.augmented")}
    names = fields.get("option.vars" if old else "vars", "").split(",")
    for x in names:
        if fields.get("status") == "unique":
            view.update(pick(fields, {x: x}))
        if fields.get("status") == "infinite":
            stem = f"solution.{x}." if old else f"{x}."
            view[f"{x}.free"] = fields.get(stem + "free", "false")
            view.update(pick(fields, {f"{x}.const": stem + "const"}))
            for y in names:
                key = stem + ("coeff." if old else "coef.") + y
                view[f"{x}.coef.{y}"] = rational(fields.get(key, "0"))
    return view


def parametric_view(fields, old):
    view = {"status": fields.get("status"), "generic": fields.get("generic.status")}
    for part, name in (("det", "det_D"), ("det.x", "det_Dx"), ("det.y", "det_Dy")):
        if old:
            found = re.findall(r"\{(-?\d+)\}\{(\d+)\}", fields.get(f"{name}.coefficients", ""))
            values = [Fraction(int(p), int(q)) for p, q in found]
        else:
            values = [rational(fields[f"{part}.{k}"]) for k in range(3) if f"{part}.{k}" in fields]
        view[part] = tuple(values) + (Fraction(0),) * (3 - len(values))
    count = int(fields.get("exception.count" if old else "cases", 0))
    stem = "exception" if old else "case"
    cases = []
    for k in range(1, count + 1):
        if old:
            # exact = {a}{b} + {c}{d} sqrt(n)
            a, b, c, d = map(int, re.findall(r"-?\d+", fields.get(f"{stem}.{k}.exact", ""))[:4])
            value = str(Fraction(a, b)) if not c else "số vô tỉ"
        else:
            try:
                value = str(rational(fields.get(f"{stem}.{k}.value", "")))
            except ValueError:
                value = "số vô tỉ"
        cases.append((value,) + tuple(fields.get(f"{stem}.{k}.{f}") for f in ("status", "rank", "rank.augmented")))
    view["cases"] = tuple(sorted(cases))
    return view


def matrix_view(fields, _old):
    return {**{k: fields.get(k) for k in ("rows", "cols", "rank")}, **pick(fields, {"det": "det", "trace": "trace"})}


def region_view(fields, old):
    if old:
        if fields.get("is_empty") == "true":
            status = "empty"
        else:
            status = "bounded" if fields.get("is_bounded") == "true" else "unbounded"
        count, inside, lattice = "vertex_count", "included", "lattice_count"
    else:
        status, count, inside, lattice = fields.get("status"), "vertices", "in", "lattice"
    vertices = sorted((rational(fields[f"vertex.{k}.x"]), rational(fields[f"vertex.{k}.y"]),
                       fields[f"vertex.{k}.{inside}"]) for k in range(1, int(fields.get(count, 0)) + 1))
    view = {"status": status, "vertices": tuple(vertices)}
    if status == "bounded":
        view["lattice"] = fields.get(lattice)
        view.update(pick(fields, {"area": "area"}))
    return view


def optimum_view(fields, old):
    view = {}
    for side, bound in (("max", "sup"), ("min", "inf")):
        status = fields.get(f"{side}_status" if old else f"{side}.status")
        view[f"{side}.status"] = status
        if status in ("attained", "unattained"):
            key = bound if old and status == "unattained" else side
            view.update(pick(fields, {side: key}))
    return view


def reaction_view(fields, _old):
    return {k: v for k, v in fields.items() if k.startswith("coefficient.")}


CATEGORIES = {
    "systems": (systems, system_view, 150),
    "parametric": (parametric, parametric_view, 100),
    "matrices": (matrices, matrix_view, 100),
    "regions": (regions, region_view, 120),
    "optima": (optima, optimum_view, 120),
    "reactions": (reactions, reaction_view, len(REACTIONS)),
}


# --- chạy -----------------------------------------------------------------

DUMP_OLD = r"""\cs_new_protected:Npn \DUMP #1
  {
    \prop_if_exist:cT { g__lpcompute_obj_#1_prop }
      { \prop_map_inline:cn { g__lpcompute_obj_#1_prop } { \iow_term:n { F|#1|##1|##2 } } }
  }
"""
DUMP_NEW = r"""\seq_new:N \l_dump_seq
\cs_new_protected:Npn \DUMP #1
  {
    \tc_store_if_exist:nT {#1}
      {
        \tc_store_fields:nN {#1} \l_dump_seq
        \seq_map_inline:Nn \l_dump_seq { \iow_term:e { F|#1|##1| \tc_store_item:nn {#1} {##1} } }
      }
  }
"""


def solve(codes, old, work, first=0):
    """Trả ({số ca: trường}, {số ca: lỗi TeX đầu tiên})."""
    paths = [OLD / "src", OLD / "drivers"] if old else [NEW / "build" / "unpacked", LIBRARY / "core" / "build" / "unpacked"]
    env = {**os.environ, "max_print_line": "100000",
           "TEXINPUTS": os.pathsep.join([".", *(p.as_posix() for p in paths), ""])}
    body = "".join(f"\\typeout{{CASE|{i}}}\n{code}\n\\ExplSyntaxOn\\DUMP{{c{i}}}\\ExplSyntaxOff\n"
                   for i, code in enumerate(codes, first))
    (work / "job.tex").write_text(
        "\\documentclass{article}\n\\usepackage{fastlinalg}\n\\ExplSyntaxOn\n"
        + (DUMP_OLD if old else DUMP_NEW)
        + "\\ExplSyntaxOff\n\\begin{document}\n\\LPSetup{on-error=warning}\n" + body + "x\n\\end{document}\n",
        encoding="utf-8")
    try:
        run(["pdflatex", "-interaction=nonstopmode", "job.tex"], work, env)
    except RuntimeError:
        pass  # lỗi từng ca được đọc từ log
    log = (work / "job.log").read_text(encoding="utf-8", errors="replace")
    if "\\end{document}" not in log and "Output written" not in log:
        bad = [line for line in log.splitlines() if line.startswith("!")]
        raise RuntimeError(f"gói {'cũ' if old else 'mới'} dừng giữa chừng từ ca {first}: {bad[-3:]}\n" + log[-600:])
    fields, errors, case = {}, {}, -1
    for line in log.splitlines():
        if line.startswith("CASE|"):
            case = int(line[5:])
        elif line.startswith("F|"):
            _, id_, key, value = line.split("|", 3)
            fields.setdefault(int(id_[1:]), {})[key] = value.strip()
        elif line.startswith("!"):
            errors.setdefault(case, line)
    return fields, errors


def compare(name):
    generate, view, count = CATEGORIES[name]
    rng = random.Random(SEED)
    cases = [generate(rng, i) for i in range(count)]
    old, old_errors, new, new_errors = {}, {}, {}, {}
    # theo lô: gói cũ không chịu được nhiều ca trong một tài liệu
    for start in range(0, count, BATCH):
        batch = range(start, min(start + BATCH, count))
        for side, fields, errors in ((0, old, old_errors), (1, new, new_errors)):
            with tempfile.TemporaryDirectory() as tmp:
                got, bad = solve([cases[i][side] for i in batch], side == 0, Path(tmp), start)
            fields.update(got)
            errors.update(bad)
    found = []
    for i, (_, code) in enumerate(cases):
        a, b = old.get(i, {}), new.get(i, {})
        left = view(a, True) if a else {}
        right = view(b, False) if b else {}
        keys = sorted(k for k in {*left, *right} if left.get(k) != right.get(k))
        if keys or (i in old_errors) != (i in new_errors):
            found.append({"code": code, "keys": {k: (left.get(k), right.get(k)) for k in keys},
                          "errors": (old_errors.get(i), new_errors.get(i))})
    empty = sum(1 for i in range(count) if i not in old and i not in new)
    return count, empty, found


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    total = 0
    for name in sys.argv[1:] or CATEGORIES:
        count, empty, found = compare(name)
        total += len(found)
        print(f"== {name}: {count} ca, {len(found)} chênh lệch, {empty} ca cả hai không có kết quả", flush=True)
        for item in found[:8]:
            print("  ", item["code"])
            for key, (old, new) in item["keys"].items():
                print(f"      {key}: cũ {old}  |  mới {new}")
            if any(item["errors"]):
                print("      lỗi:", item["errors"])
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
