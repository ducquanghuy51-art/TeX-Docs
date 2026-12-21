#!/usr/bin/env python3
"""Đợt 5.0b của plan-007: số thực bằng `\\fp_*` của expl3 hay bằng Lua?

Ba bài, mỗi bài chạy ba cách trên cùng một máy trong một lượt:
  fp-pdf  : `\\fp_*` dưới pdfLaTeX
  fp-lua  : `\\fp_*` dưới LuaLaTeX
  lua     : `\\directlua` dưới LuaLaTeX
Thời gian là trung vị của `RUNS` lượt, đã trừ tài liệu rỗng của cùng engine.
Ghi `results.json`: giây, giá trị tính được và tỉ số fp/lua.
"""
import json
import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path

RUNS = 5
N = 10000
OUT = Path(__file__).with_name("results.json")

# Mỗi bài: mã fp (expl3) và mã Lua cho cùng phép tính; kết quả ghi bằng \typeout.
TASKS = {
    "integral": (
        # tổng điểm giữa của sin(x)exp(-x/3)+sqrt(x) trên [0,10]
        rf"\fp_zero:N \l_tmpa_fp \int_step_inline:nn {{ {N} }} "
        rf"{{ \fp_add:Nn \l_tmpa_fp {{ ( sin ( (#1 - 0.5) * 10 / {N} ) * exp ( -(#1 - 0.5) * 10 / {N} / 3 ) "
        rf"+ sqrt ( (#1 - 0.5) * 10 / {N} ) ) * 10 / {N} }} }} \typeout {{ RESULT \fp_to_decimal:N \l_tmpa_fp }}",
        rf"local s=0 for k=1,{N} do local x=(k-0.5)*10/{N} s=s+(math.sin(x)*math.exp(-x/3)+math.sqrt(x))*10/{N} end "
        r"texio.write_nl('RESULT ' .. tostring(math.floor(s*1e10+0.5)/1e10))",
    ),
    "series": (
        rf"\fp_zero:N \l_tmpa_fp \int_step_inline:nn {{ {N} }} {{ \fp_add:Nn \l_tmpa_fp {{ 1 / (#1 * #1) }} }} "
        r"\typeout { RESULT \fp_to_decimal:N \l_tmpa_fp }",
        rf"local s=0 for k=1,{N} do s=s+1/(k*k) end texio.write_nl('RESULT ' .. tostring(math.floor(s*1e10+0.5)/1e10))",
    ),
    "table": (
        # 2000 giá trị sin làm tròn 6 chữ số, nối thành một chuỗi
        r"\tl_clear:N \l_tmpa_tl \int_step_inline:nn { 2000 } "
        r"{ \tl_put_right:Ne \l_tmpa_tl { \fp_eval:n { round ( sin ( #1 / 7 ) , 6 ) } , } } "
        r"\typeout { RESULT \int_eval:n { \tl_count:N \l_tmpa_tl } }",
        r"local t={} for k=1,2000 do t[k]=tostring(math.floor(math.sin(k/7)*1e6+0.5)/1e6) end "
        r"texio.write_nl('RESULT ' .. string.len(table.concat(t, ',')))",
    ),
}


def document(body, lua):
    if lua:
        return ("\\documentclass{article}\n\\begin{document}\n\\directlua{ " + body
                + " }\nx\n\\end{document}\n")
    return ("\\documentclass{article}\n\\begin{document}\n\\ExplSyntaxOn " + body
            + " \\ExplSyntaxOff\nx\n\\end{document}\n")


def run(engine, source, tmp):
    (tmp / "b.tex").write_text(source, encoding="utf-8")
    begin = time.perf_counter()
    done = subprocess.run([engine, "-interaction=nonstopmode", "-halt-on-error", "b.tex"],
                          cwd=tmp, capture_output=True, text=True, timeout=900)
    elapsed = time.perf_counter() - begin
    log = (tmp / "b.log").read_text(encoding="utf-8", errors="replace")
    if done.returncode:
        sys.exit(f"{engine} lỗi:\n{log[-1500:]}")
    value = next((line.split("RESULT", 1)[1].split()[0] for line in log.splitlines() if "RESULT" in line), None)
    return elapsed, value


def measure(engine, source, tmp):
    times, value = [], None
    for _ in range(RUNS):
        elapsed, value = run(engine, source, tmp)
        times.append(elapsed)
    return statistics.median(times), value


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    result = {"n": N, "runs": RUNS, "tasks": {}}
    with tempfile.TemporaryDirectory() as folder:
        tmp = Path(folder)
        empty = {e: measure(e, "\\documentclass{article}\n\\begin{document}\nx\n\\end{document}\n", tmp)[0]
                 for e in ("pdflatex", "lualatex")}
        result["empty_s"] = {k: round(v, 3) for k, v in empty.items()}
        for name, (fp_code, lua_code) in TASKS.items():
            row = {}
            for label, engine, source, base in (
                ("fp-pdf", "pdflatex", document(fp_code, False), empty["pdflatex"]),
                ("fp-lua", "lualatex", document(fp_code, False), empty["lualatex"]),
                ("lua", "lualatex", document(lua_code, True), empty["lualatex"]),
            ):
                seconds, value = measure(engine, source, tmp)
                row[label] = {"s": round(max(seconds - base, 0.0), 3), "value": value}
            row["fp_over_lua"] = round(row["fp-lua"]["s"] / max(row["lua"]["s"], 0.001), 2)
            result["tasks"][name] = row
            print(name, json.dumps(row, ensure_ascii=False), flush=True)
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
