#!/usr/bin/env python3
"""So kết quả gói cũ với gói mới trên cùng đầu vào (plan-003, T8).

    python tools/compare_legacy.py [gói] [hạng-mục ...]

`gói` là tên một hồ sơ trong `tools/legacy/` (mặc định `linalg`). Chỉ chạy được
trong monorepo, khi gói cũ còn ở `TeX-Compute Packages/`. Mỗi hạng mục biên dịch
một tài liệu cho mỗi gói rồi so từng trường bằng phân số chính xác. Trả mã 1
nếu có chênh lệch. Thêm gói mới: viết `tools/legacy/<gói>.py`.
"""
import importlib
import os
import random
import sys
import tempfile
from pathlib import Path

from texrun import run

from legacy import linalg as _linalg

# Giữ tên cũ cho `bench/linalg/run.py`.
OLD, NEW = _linalg.OLD, _linalg.NEW
SEED, BATCH, CATEGORIES = _linalg.SEED, _linalg.BATCH, _linalg.CATEGORIES


def load_profile(name):
    try:
        return importlib.import_module(f"legacy.{name}")
    except ModuleNotFoundError as problem:
        if problem.name != f"legacy.{name}":
            raise
        known = sorted(p.stem for p in Path(__file__).with_name("legacy").glob("*.py") if p.stem != "__init__")
        raise SystemExit(f"không có hồ sơ `{name}`; có: {', '.join(known)}")


def solve(profile, codes, old, work, first=0):
    """Trả ({số ca: trường}, {số ca: lỗi TeX đầu tiên})."""
    paths = profile.old_paths() if old else profile.new_paths()
    env = {**os.environ, "max_print_line": "100000",
           "TEXINPUTS": os.pathsep.join([".", *(p.as_posix() for p in paths), ""])}
    body = "".join(f"\\typeout{{CASE|{i}}}\n{code}\n\\ExplSyntaxOn\\DUMP{{c{i}}}\\ExplSyntaxOff\n"
                   for i, code in enumerate(codes, first))
    (work / "job.tex").write_text(
        "\\documentclass{article}\n\\usepackage{" + profile.PACKAGE + "}\n\\ExplSyntaxOn\n"
        + (profile.DUMP_OLD if old else profile.DUMP_NEW)
        + "\\ExplSyntaxOff\n\\begin{document}\n" + profile.PREAMBLE + body + "x\n\\end{document}\n",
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


def compare(profile, name):
    generate, view, count = profile.CATEGORIES[name]
    rng = random.Random(profile.SEED)
    cases = [generate(rng, i) for i in range(count)]
    old, old_errors, new, new_errors = {}, {}, {}, {}
    # theo lô: gói cũ không chịu được nhiều ca trong một tài liệu
    for start in range(0, count, profile.BATCH):
        batch = range(start, min(start + profile.BATCH, count))
        for side, fields, errors in ((0, old, old_errors), (1, new, new_errors)):
            with tempfile.TemporaryDirectory() as tmp:
                got, bad = solve(profile, [cases[i][side] for i in batch], side == 0, Path(tmp), start)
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
    args = sys.argv[1:]
    name = args.pop(0) if args and not args[0].startswith(("-",)) and _is_profile(args[0]) else "linalg"
    profile = load_profile(name)
    total = 0
    for category in args or profile.CATEGORIES:
        count, empty, found = compare(profile, category)
        total += len(found)
        print(f"== {name}/{category}: {count} ca, {len(found)} chênh lệch, {empty} ca cả hai không có kết quả", flush=True)
        for item in found[:8]:
            print("  ", item["code"])
            for key, (old, new) in item["keys"].items():
                print(f"      {key}: cũ {old}  |  mới {new}")
            if any(item["errors"]):
                print("      lỗi:", item["errors"])
    sys.exit(1 if total else 0)


def _is_profile(word):
    return Path(__file__).with_name("legacy").joinpath(word + ".py").exists()


if __name__ == "__main__":
    main()
