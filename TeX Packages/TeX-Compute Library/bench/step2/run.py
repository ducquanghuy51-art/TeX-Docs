#!/usr/bin/env python3
"""Bước 2 của plan-003: kiểm tính đúng rồi đo các thiết kế `rat` và `store`.

    python bench/step2/run.py check          # đối chiếu với fractions
    python bench/step2/run.py rat store      # đo, ghi results-*.json
"""
import json
import os
import random
import re
import statistics
import sys
import tempfile
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
from texrun import compile_tex, tex_env  # noqa: E402

OLD = HERE.parents[2] / "TeX-Compute Packages"


def environment():
    paths = ["."]
    for folder in ("GraphCompute", "ProbCompute", "LinAlgCompute"):
        paths += [(OLD / folder / "src").as_posix(), (OLD / folder / "drivers").as_posix()]
    return tex_env(TEXINPUTS=os.pathsep.join([*paths, ""]), max_print_line="100000")


def latex(body):
    return (
        "\\documentclass{article}\n\\usepackage[nodraw]{fastgraph}\n"
        "\\usepackage[nodraw]{fastprob}\n\\usepackage[nodraw]{fastlinalg}\n"
        "\\ExplSyntaxOn\n\\tl_new:N \\l_r_tl\n\\prg_generate_conditional_variant:Nnn \\str_if_eq:nn {ee} {TF}\n"
        + (HERE / "rat-a.tex").read_text(encoding="utf-8")
        + (HERE / "rat-b.tex").read_text(encoding="utf-8")
        + "\\cs_new_eq:NN \\__ratb_big_add:nnN \\__lpcompute_rat_add:nnN\n"
        + "\\cs_new_eq:NN \\__ratb_big_mul:nnN \\__lpcompute_rat_mul:nnN\n"
        + "\\ExplSyntaxOff\n\\begin{document}\n\\ExplSyntaxOn\n" + body
        + "\\ExplSyntaxOff\nx\n\\end{document}\n"
    )


def run(source):
    with tempfile.TemporaryDirectory() as tmp:
        return compile_tex(Path(tmp), source, environment())


def pair(value):
    return f"{{{value.numerator}}}{{{value.denominator}}}"


def slash(value):
    return f"{value.numerator}/{value.denominator}"


def call(kernel, op, a, b):
    """Mã TeX tính `a op b` rồi để kết quả trong \\l_r_tl."""
    if kernel == "graph":
        return f"\\tl_set:Ne \\l_r_tl {{ \\fastgraph_rat_{op}:nn {{{slash(a)}}} {{{slash(b)}}} }}"
    if kernel == "prob":
        return f"\\__fastprob_rat_{op}:nnN {{{pair(a)}}} {{{pair(b)}}} \\l_r_tl"
    if kernel == "linalg":
        return f"\\__lpcompute_rat_{op}:nnN {{{pair(a)}}} {{{pair(b)}}} \\l_r_tl"
    if kernel == "A":
        return f"\\tl_set:Ne \\l_r_tl {{ \\rata_{op}:nn {{{pair(a)}}} {{{pair(b)}}} }}"
    return f"\\ratb_{op}:nnN {{{pair(a)}}} {{{pair(b)}}} \\l_r_tl"


KERNELS = ["graph", "prob", "linalg", "A", "B"]
BIG = 123456789012345678901234567890
CASES = {  # tên: (phép, a, b, số lần lặp)
    "add nhỏ 1/6+1/3": ("add", Fraction(1, 6), Fraction(1, 3), 2000),
    "add vừa 1234/5677+3/91": ("add", Fraction(1234, 5677), Fraction(3, 91), 2000),
    "mul nhỏ 14/15*25/21": ("mul", Fraction(14, 15), Fraction(25, 21), 2000),
    "add vượt 32 bit 1/99991+1/99989": ("add", Fraction(1, 99991), Fraction(1, 99989), 200),
    "add 30 chữ số": ("add", Fraction(BIG, 7), Fraction(1, 3), 100),
    "mul 30 chữ số": ("mul", Fraction(BIG, 7), Fraction(BIG, 11), 100),
}


def random_cases(count):
    rng = random.Random(20261219)

    def number():
        digits = rng.choice([1, 2, 3, 4, 4, 5, 9, 15])
        return Fraction(rng.randint(-10**digits, 10**digits), rng.randint(1, 10**rng.choice([1, 2, 4, digits])))

    fixed = [("add", Fraction(2, 7), Fraction(-2, 7)), ("mul", Fraction(0), Fraction(5, 9)),
             ("add", Fraction(9999, 10000), Fraction(9999, 99999)), ("mul", Fraction(99999, 7), Fraction(99999, 11))]
    return fixed + [(rng.choice(["add", "mul"]), number(), number()) for _ in range(count)]


def check():
    cases = random_cases(150)
    status = 0
    for kernel in KERNELS:
        body = ""
        for i, (op, a, b) in enumerate(cases):
            body += f"{call(kernel, op, a, b)}\n\\iow_term:x {{ R~{i}~=~\\tl_to_str:N \\l_r_tl }}\n"
        found = dict(re.findall(r"^R (\d+) = (.*)$", run(latex(body)), re.M))
        wrong = []
        for i, (op, a, b) in enumerate(cases):
            want = a + b if op == "add" else a * b
            got = found.get(str(i), "").replace(" ", "")
            parts = re.fullmatch(r"\{(-?\d+)\}\{(\d+)\}", got)
            try:
                # Chính xác và đã tối giản.
                value = Fraction(int(parts[1]), int(parts[2])) if parts else Fraction(got)
                text = pair(want) if parts else (str(want.numerator) if want.denominator == 1 else slash(want))
                good = value == want and got == text
            except (ValueError, ZeroDivisionError):
                good = False
            if not good:
                wrong.append((op, slash(a), slash(b), got))
        print(f"{kernel}: {len(cases) - len(wrong)}/{len(cases)} đúng", wrong[:3])
        status |= bool(wrong)
    return status


def timed(loops, runs, prelude=""):
    """loops: {tên: (mã, số lần)}; trả µs mỗi lần, trung vị, đã trừ vòng rỗng."""
    body = prelude + "\\int_new:N \\l_b_int\n"
    all_loops = {"(empty)": ("", 2000), **loops}
    for n, (name, (code, times)) in enumerate(all_loops.items()):
        body += (f"\\int_set:Nn \\l_b_int {{ \\sys_timer: }}\n"
                 f"\\int_step_inline:nn {{ {times} }} {{ {code.replace('#', '##')} }}\n"
                 f"\\iow_term:x {{ T~{n}~=~\\int_eval:n {{ \\sys_timer: - \\l_b_int }} }}\n")
    source = latex(body)
    samples = [dict(re.findall(r"^T (\d+) = (\d+)$", run(source), re.M)) for _ in range(runs)]
    result = {}
    overhead = None
    for n, (name, (_code, times)) in enumerate(all_loops.items()):
        each = statistics.median(int(s[str(n)]) for s in samples) / 65536 / times * 1e6
        if overhead is None:
            overhead = each
        else:
            result[name] = round(each - overhead, 1)
    return result


CHAIN = 40  # số phép cộng trong chuỗi


def measure_rat(runs=5):
    result = {}
    for case, (op, a, b, times) in CASES.items():
        loops = {kernel: (call(kernel, op, a, b), times) for kernel in KERNELS}
        result[case] = timed(loops, runs)
        print(case, result[case], flush=True)
    # Chuỗi cộng dồn: tổng 1/k, k = 1..40, số lớn dần.
    chain = {}
    for kernel in KERNELS:
        step = {
            "graph": "\\tl_set:Ne \\l_r_tl { \\fastgraph_rat_add:nn { \\l_r_tl } { 1 / ##1 } }",
            "prob": "\\__fastprob_rat_add:VnN \\l_r_tl { {1} {##1} } \\l_r_tl",
            "linalg": "\\exp_args:NV \\__lpcompute_rat_add:nnN \\l_r_tl { {1} {##1} } \\l_r_tl",
            "A": "\\tl_set:Ne \\l_r_tl { \\exp_after:wN \\__rata_add:nnnn \\exp_after:wN "
                 "{ \\use_i:nn \\l_r_tl } }",
            "B": "\\exp_args:NV \\ratb_add:nnN \\l_r_tl { {1} {##1} } \\l_r_tl",
        }[kernel]
        if kernel == "A":
            step = "\\tl_set:Ne \\l_r_tl { \\exp_args:NV \\rata_add:nn \\l_r_tl { {1} {##1} } }"
        zero = "0" if kernel == "graph" else "{0}{1}"
        inner = f"\\tl_set:Nn \\l_r_tl {{ {zero} }} \\int_step_inline:nn {{ {CHAIN} }} {{ {step} }}"
        chain[kernel] = (inner, 1)
    prelude = "\\cs_generate_variant:Nn \\__fastprob_rat_add:nnN { VnN }\n"
    body = prelude + "\\int_new:N \\l_b_int\n"
    for kernel, (code, times) in chain.items():
        body += (f"\\int_set:Nn \\l_b_int {{ \\sys_timer: }}\n\\int_step_inline:nn {{ {times} }} "
                 f"{{ {code} }}\n"
                 f"\\iow_term:x {{ T~{kernel}~=~\\int_eval:n {{ \\sys_timer: - \\l_b_int }} }}\n"
                 f"\\iow_term:x {{ C~{kernel}~=~\\tl_to_str:N \\l_r_tl }}\n")
    logs = [run(latex(body)) for _ in range(min(runs, 3))]
    want = sum(Fraction(1, k) for k in range(1, CHAIN + 1))
    name = f"chuỗi {CHAIN} phép cộng 1/k (ms)"
    result[name] = {}
    for kernel in chain:
        got = re.search(rf"^C {kernel} = (.*)$", logs[0], re.M)[1].replace(" ", "")
        parts = re.fullmatch(r"\{(-?\d+)\}\{(\d+)\}", got)
        value = Fraction(int(parts[1]), int(parts[2])) if parts else Fraction(got)
        ticks = statistics.median(int(re.search(rf"^T {kernel} = (\d+)$", log, re.M)[1]) for log in logs)
        result[name][kernel] = round(ticks / 65536 * 1000, 1) if value == want else f"SAI: {got[:40]}"
    print(name, result[name])
    return result


STORES = ["sone", "sonep", "stwo"]


def check_store():
    body = ""
    for store in STORES:
        body += (f"\\{store}_write:nn {{ a }} {{ 3 }} \\{store}_write:nn {{ b }} {{ 2 }}\n"
                 f"\\iow_term:x {{ S~{store}~=~\\{store}_item:nn {{a}} {{f3}} /\\{store}_item:nn {{b}} {{f2}} "
                 f"/\\{store}_item:nn {{b}} {{f3}} / }}\n\\{store}_clear:n {{ a }}\n"
                 f"\\iow_term:x {{ S~{store}c~=~\\{store}_item:nn {{a}} {{f1}} /\\{store}_item:nn {{b}} {{f1}} / }}\n")
    body = (HERE / "store.tex").read_text(encoding="utf-8") + body
    found = dict(re.findall(r"^S (\S+) = (.*)$", run(latex(body)), re.M))
    wrong = [s for s in STORES if (found.get(s), found.get(s + "c")) != ("v3/v2//", "/v1/")]
    print("store:", "đúng" if not wrong else f"SAI {wrong} {found}")
    return int(bool(wrong))


def measure_store(runs=5):
    prelude = (HERE / "store.tex").read_text(encoding="utf-8")
    result = {}
    # (số trường, số đối tượng có sẵn, số lần ghi)
    for fields, objects, writes in ((8, 1, 500), (8, 1000, 500), (50, 100, 100), (500, 10, 10)):
        setup = prelude + "".join(
            f"\\int_step_inline:nn {{ {objects} }} {{ \\{s}_write:nn {{ o#1 }} {{ {fields} }} }}\n"
            # Dừng nếu đối tượng cuối không đọc được: số đo khi đó vô nghĩa.
            f"\\str_if_eq:eeTF {{ \\{s}_item:nn {{ o{objects} }} {{ f{fields} }} }} {{ v{fields} }} "
            f"{{ }} {{ \\errmessage {{ setup~failed~{s} }} }}\n"
            for s in STORES)
        loops = {}
        for s in STORES:
            last = f"{{o{objects}}} {{f{fields}}}"
            loops[f"{s} đọc trường đầu"] = (f"\\tl_set:Ne \\l_r_tl {{ \\{s}_item:nn {{o1}} {{f1}} }}", 5000)
            loops[f"{s} đọc trường cuối"] = (f"\\tl_set:Ne \\l_r_tl {{ \\{s}_item:nn {last} }}", 5000)
            loops[f"{s} ghi đối tượng"] = (f"\\{s}_write:nn {{ w }} {{ {fields} }}", writes)
            loops[f"{s} ghi+xóa"] = (f"\\{s}_write:nn {{ w }} {{ {fields} }} \\{s}_clear:n {{ w }}", writes)
        case = f"{fields} trường, {objects} đối tượng"
        result[case] = timed(loops, runs, setup)
        print(case, result[case], flush=True)
    return result


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    jobs = sys.argv[1:] or ["check"]
    if "check" in jobs:
        sys.exit(check() | check_store())
    for job in jobs:
        data = {"rat": measure_rat, "store": measure_store}[job]()
        (HERE / f"results-{job}.json").write_text(
            json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
