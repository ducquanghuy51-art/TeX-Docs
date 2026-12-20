#!/usr/bin/env python3
"""G3 của plan-003: từng phép của tccore so với nhân của các gói cũ.

    python bench/g3/run.py            # đo, ghi results.json và in bảng

Mọi phương án đo trên cùng một máy trong một lượt. Dùng lại khung đo của
bench/step2. Trước khi đo, mỗi phương án phải tính đúng ca đang đo.
"""
import importlib.util
import json
import os
import re
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("step2", HERE.parent / "step2" / "run.py")
step2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(step2)

LIBRARY = HERE.parents[1]
UNPACKED = LIBRARY / "core" / "build" / "unpacked"
KERNELS = ["tccore", "graph", "linalg", "prob"]
OPERATIONS = {"add": lambda a, b: a + b, "sub": lambda a, b: a - b,
              "mul": lambda a, b: a * b, "div": lambda a, b: a / b}
CASES = dict(step2.CASES)
CASES["sub nhỏ 5/6-1/4"] = ("sub", Fraction(5, 6), Fraction(1, 4), 2000)
CASES["div nhỏ 14/15:25/21"] = ("div", Fraction(14, 15), Fraction(25, 21), 2000)


def environment():
    env = step2_environment()
    env["TEXINPUTS"] = os.pathsep.join([UNPACKED.as_posix(), env["TEXINPUTS"]])
    return env


def latex(body):
    return ("\\documentclass{article}\n\\usepackage{tccore}\n"
            "\\usepackage[nodraw]{fastgraph}\n\\usepackage[nodraw]{fastprob}\n"
            "\\usepackage[nodraw]{fastlinalg}\n\\ExplSyntaxOn\n\\tl_new:N \\l_r_tl\n"
            "\\ExplSyntaxOff\n\\begin{document}\n\\ExplSyntaxOn\n" + body
            + "\\ExplSyntaxOff\nx\n\\end{document}\n")


step2_environment = step2.environment
step2.environment, step2.latex = environment, latex


def call(kernel, op, a, b):
    if kernel == "tccore":
        return f"\\tl_set:Ne \\l_r_tl {{ \\tc_rat_{op}:nn {{{step2.pair(a)}}} {{{step2.pair(b)}}} }}"
    return step2.call(kernel, op, a, b)


def supports(kernel, op):
    # Nhân prob cũ chỉ có cộng và nhân.
    return kernel != "prob" or op in ("add", "mul")


def correct(kernel, op, a, b):
    body = f"{call(kernel, op, a, b)}\n\\iow_term:x {{ R~=~\\tl_to_str:N \\l_r_tl }}\n"
    found = re.search(r"^R = (.*)$", step2.run(latex(body)), re.M)
    got = found[1].replace(" ", "") if found else ""
    parts = re.fullmatch(r"\{(-?\d+)\}\{(\d+)\}", got)
    try:
        value = Fraction(int(parts[1]), int(parts[2])) if parts else Fraction(got)
    except (ValueError, ZeroDivisionError):
        return False
    return value == OPERATIONS[op](a, b)


def measure_rat(runs=5):
    result = {}
    for case, (op, a, b, times) in CASES.items():
        kernels = [k for k in KERNELS if supports(k, op)]
        good = [k for k in kernels if correct(k, op, a, b)]
        loops = {k: (call(k, op, a, b), times) for k in good}
        result[case] = step2.timed(loops, runs)
        result[case].update({k: "SAI" for k in kernels if k not in good})
        print(case, result[case], flush=True)
    return result


def measure_chain(runs=3):
    steps = {
        "tccore": "\\tl_set:Ne \\l_r_tl { \\exp_args:NV \\tc_rat_add:nn \\l_r_tl { {1} {#1} } }",
        "graph": "\\tl_set:Ne \\l_r_tl { \\fastgraph_rat_add:nn { \\l_r_tl } { 1 / #1 } }",
        "linalg": "\\exp_args:NV \\__lpcompute_rat_add:nnN \\l_r_tl { {1} {#1} } \\l_r_tl",
        "prob": "\\__fastprob_rat_add:VnN \\l_r_tl { {1} {#1} } \\l_r_tl",
    }
    body = "\\cs_generate_variant:Nn \\__fastprob_rat_add:nnN { VnN }\n\\int_new:N \\l_b_int\n"
    for kernel, step in steps.items():
        zero = "0" if kernel == "graph" else "{0}{1}"
        body += (f"\\int_set:Nn \\l_b_int {{ \\sys_timer: }}\n\\tl_set:Nn \\l_r_tl {{ {zero} }}\n"
                 f"\\int_step_inline:nn {{ {step2.CHAIN} }} {{ {step} }}\n"
                 f"\\iow_term:x {{ T~{kernel}~=~\\int_eval:n {{ \\sys_timer: - \\l_b_int }} }}\n"
                 f"\\iow_term:x {{ C~{kernel}~=~\\tl_to_str:N \\l_r_tl }}\n")
    logs = [step2.run(latex(body)) for _ in range(runs)]
    want = sum(Fraction(1, k) for k in range(1, step2.CHAIN + 1))
    result = {}
    for kernel in steps:
        got = re.search(rf"^C {kernel} = (.*)$", logs[0], re.M)[1].replace(" ", "")
        parts = re.fullmatch(r"\{(-?\d+)\}\{(\d+)\}", got)
        value = Fraction(int(parts[1]), int(parts[2])) if parts else Fraction(got)
        ticks = sorted(int(re.search(rf"^T {kernel} = (\d+)$", log, re.M)[1]) for log in logs)
        result[kernel] = round(ticks[len(ticks) // 2] / 65536 * 1000, 1) if value == want else "SAI"
    print("chuỗi", result, flush=True)
    return result


def measure_store(runs=5):
    """Ghi đè rồi xóa, và đọc trường cuối: tccore so với hai cách lưu của bước 2."""
    result = {}
    for fields, times in ((8, 500), (50, 100)):
        prelude = (step2.HERE / "store.tex").read_text(encoding="utf-8") + (
            "\\prop_new:N \\l_b_prop\n"
            f"\\int_step_inline:nn {{ {fields} }} {{ \\prop_put:Nnn \\l_b_prop {{ f#1 }} {{ v#1 }} }}\n"
            "\\tc_store_set:nN { r } \\l_b_prop\n"
            f"\\sone_write:nn {{ r }} {{ {fields} }} \\stwo_write:nn {{ r }} {{ {fields} }}\n")
        loops = {"tccore đọc": (f"\\tl_set:Ne \\l_r_tl {{ \\tc_store_item:nn {{r}} {{f{fields}}} }}", 5000),
                 "tccore ghi+xóa": ("\\tc_store_set:nN { w } \\l_b_prop \\tc_store_clear:n { w }", times)}
        for name in ("sone", "stwo"):
            loops[f"{name} đọc"] = (f"\\tl_set:Ne \\l_r_tl {{ \\{name}_item:nn {{r}} {{f{fields}}} }}", 5000)
            loops[f"{name} ghi+xóa"] = (f"\\{name}_write:nn {{ w }} {{ {fields} }} \\{name}_clear:n {{ w }}", times)
        result[f"{fields} trường"] = step2.timed(loops, runs, prelude)
        print(fields, result[f"{fields} trường"], flush=True)
    return result


def measure_lua(runs=3):
    """LuaLaTeX: nhánh Lua so với nhánh TeX của tccore (µs mỗi phép)."""
    big, other = "123456789012345678901234567890", "98765432109876543210"
    cases = {"mul 30x20": (f"\\tc_bigint_mul:nn {{{big}}} {{{other}}}", 100),
             "udiv 30:20": (f"\\tc_bigint_udiv:nn {{{big}}} {{{other}}}", 100),
             "gcd 30,20": (f"\\tc_bigint_gcd:nn {{{big}}} {{{other}}}", 20)}
    body = "\\int_new:N \\l_b_int\n"
    for n, (code, times) in enumerate(cases.values()):
        for branch in ("enable", "disable"):
            body += (f"\\tc_lua_{branch}:\n\\int_set:Nn \\l_b_int {{ \\sys_timer: }}\n"
                     f"\\int_step_inline:nn {{ {times} }} {{ \\tl_set:Ne \\l_r_tl {{ {code} }} }}\n"
                     f"\\iow_term:x {{ T~{branch}~{n}~=~\\int_eval:n {{ \\sys_timer: - \\l_b_int }} }}\n")
    logs = []
    for _ in range(runs):
        with step2.tempfile.TemporaryDirectory() as tmp:
            logs.append(step2.compile_tex(Path(tmp), latex(body), environment(), engine="lualatex"))
    result = {}
    for n, (name, (_code, times)) in enumerate(cases.items()):
        result[name] = {}
        for branch, label in (("enable", "lua"), ("disable", "tex")):
            ticks = sorted(int(re.search(rf"^T {branch} {n} = (\d+)$", log, re.M)[1]) for log in logs)
            result[name][label] = round(ticks[len(ticks) // 2] / 65536 / times * 1e6, 1)
    print("lua", result, flush=True)
    return result


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    data = {"rat_us": measure_rat(), "chain_ms": measure_chain(),
            "store_us": measure_store(), "lua_us": measure_lua()}
    (HERE / "results.json").write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
