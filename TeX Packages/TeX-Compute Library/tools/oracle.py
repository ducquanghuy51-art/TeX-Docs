#!/usr/bin/env python3
"""Đối chiếu kết quả TeX với Python, hạt giống cố định (plan-003, T4).

Mỗi gói có giải toán đặt `tools/oracles/<name>.py` với:

    OPTIONS = ""                 # tùy chọn gói
    def cases(rng, count):       # trả list (mã TeX mở rộng được, chuỗi mong đợi)
                                 # hoặc (lệnh chạy trước, mã, chuỗi mong đợi)

Ghi kết quả bằng \\iow_term, mỗi ca một dòng, rồi so từng ký tự.
"""
import importlib.util
import os
import random
import re
import sys
import tempfile
import tomllib
from pathlib import Path

from texrun import LIBRARY, compile_tex, discover, tex_env

SEED, COUNT = 20261219, 200


def compare(cases, preamble="", env=None):
    """Trả danh sách (mã, mong đợi, nhận được) cho các ca sai."""
    cases = [case if len(case) == 3 else ("", *case) for case in cases]
    body = "".join(f"{setup}\n\\iow_term:x {{ ORACLE~{i}~=~{code} }}\n"
                   for i, (setup, code, _) in enumerate(cases))
    source = ("\\documentclass{article}\n" + preamble + "\n\\begin{document}\n"
              "\\ExplSyntaxOn\n" + body + "\\ExplSyntaxOff\nx\n\\end{document}\n")
    with tempfile.TemporaryDirectory() as tmp:
        # max_print_line lớn để log không ngắt dòng giữa một kết quả.
        log = compile_tex(Path(tmp), source, env or tex_env(max_print_line="10000"))
    found = dict(re.findall(r"^ORACLE (\d+) = (.*)$", log, re.M))
    return [(setup + code, want, found.get(str(i))) for i, (setup, code, want) in enumerate(cases)
            if found.get(str(i)) != want]


def check(packages):
    errors = []
    for root in packages:
        name = tomllib.loads((root / "package.toml").read_text(encoding="utf-8"))["name"]
        source = LIBRARY / "tools" / "oracles" / f"{name}.py"
        solvers = list((root / "src").glob(f"{name}-solve-*.dtx"))
        if not source.exists():
            if solvers:
                errors.append(f"[T4] {root.name}: có module solve-* nhưng thiếu tools/oracles/{name}.py")
            continue
        spec = importlib.util.spec_from_file_location(name, source)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        unpacked = (root / "build" / "unpacked").as_posix()
        # Phần tử rỗng cuối giữ lại đường dẫn mặc định của TeX.
        core = (LIBRARY / "core" / "build" / "unpacked").as_posix()
        paths = os.pathsep.join([".", unpacked, core, ""])
        env = tex_env(max_print_line="10000", TEXINPUTS=paths)
        options = f"[{module.OPTIONS}]" if module.OPTIONS else ""
        cases = module.cases(random.Random(SEED), COUNT)
        for code, want, got in compare(cases, f"\\usepackage{options}{{{name}}}", env):
            errors.append(f"[G1] {name}: `{code}` mong đợi {want!r}, nhận {got!r}")
    return errors


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    problems = check(discover())
    print("\n".join(problems) or "oracle đạt")
    sys.exit(1 if problems else 0)
