#!/usr/bin/env python3
"""Cross-check the rational kernels of the *Compute packages.

Every package gets the same cases through its own kernel; the printed values are
compared with Python's fractions. Verdicts: ok, WRONG (a value, but not the
right one, without any TeX error) and error (TeX reported an error).

  python tools/numcheck.py [--engine pdflatex|xelatex|lualatex] [--only PKG] [--root DIR]

StatCompute has no rational kernel and is not covered.
Exit code: 0 all ok, 1 some case is not ok, 2 a package did not run at all.
"""
import argparse
import os
import re
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path

# name, operation, left, right
CASES = [
    ("add-small", "add", "1/6", "1/3"),
    ("sub-negative", "sub", "1/4", "5/6"),
    ("mul-reduce", "mul", "14/15", "25/21"),
    ("div-negative", "div", "-3/8", "9/4"),
    ("add-zero-result", "add", "2/7", "-2/7"),
    ("add-int32-den", "add", "1/99991", "1/99989"),
    ("mul-int32-num", "mul", "123456/7", "654321/11"),
    ("add-30-digits", "add", "123456789012345678901234567890/7", "1/3"),
    ("mul-40-digits", "mul", "99999999999999999999/3", "99999999999999999999/7"),
]

# How each package reads a fraction, computes and prints it as p or p/q.
# #1 = operation, #2 = left, #3 = right.
ADAPTERS = {
    "FuncCompute": ("fastcalc", r"""
\cs_new:Npn \nc_show:nn #1#2 { #1 \int_compare:nNnF {#2} = {1} { / #2 } }
\cs_new:Npn \nc_pair:w #1/#2 \q_stop { {#1}{#2} }
\cs_new_protected:Npn \nc_run:nnn #1#2#3
  {
    \tl_set:Ne \l_nc_a_tl { \nc_pair:w #2 \q_stop }
    \tl_set:Ne \l_nc_b_tl { \nc_pair:w #3 \q_stop }
    \tl_set:Ne \l_nc_r_tl
      { \exp_args:NcVV \use:n { __fastcalc_rat_#1:nn } \l_nc_a_tl \l_nc_b_tl }
    \tl_set:Ne \l_nc_out_tl { \exp_after:wN \nc_show:nn \l_nc_r_tl }
  }
"""),
    "GraphCompute": ("fastgraph", r"""
\cs_new_protected:Npn \nc_run:nnn #1#2#3
  { \tl_set:Ne \l_nc_out_tl { \use:c { fastgraph_rat_#1:nn } {#2} {#3} } }
"""),
    "LinAlgCompute": ("fastlinalg", r"""
\cs_new_protected:Npn \nc_run:nnn #1#2#3
  {
    \__lpcompute_rat_parse:nN {#2} \l_nc_a_tl
    \__lpcompute_rat_parse:nN {#3} \l_nc_b_tl
    \exp_args:NcVV \use:n { __lpcompute_rat_#1:nnN } \l_nc_a_tl \l_nc_b_tl \l_nc_r_tl
    \tl_set:Ne \l_nc_out_tl { \exp_args:NV \__lpcompute_rat_machine:n \l_nc_r_tl }
  }
"""),
    "ProbCompute": ("fastprob", r"""
\cs_new:Npn \nc_show:nn #1#2 { #1 \str_if_eq:nnF {#2} {1} { / #2 } }
\cs_new_protected:Npn \nc_run:nnn #1#2#3
  {
    \__fastprob_rat_parse:nN {#2} \l_nc_a_tl
    \__fastprob_rat_parse:nN {#3} \l_nc_b_tl
    \exp_args:NcVV \use:n { __fastprob_rat_#1:nnN } \l_nc_a_tl \l_nc_b_tl \l_nc_r_tl
    \tl_set:Ne \l_nc_out_tl { \exp_after:wN \nc_show:nn \l_nc_r_tl }
  }
"""),
    "SeqCompute": ("fastseq", r"""
\cs_new_protected:Npn \nc_run:nnn #1#2#3
  {
    \fastseq_rat_from_str:nN {#2} \l_nc_a_tl
    \fastseq_rat_from_str:nN {#3} \l_nc_b_tl
    \exp_args:NcVV \use:n { fastseq_rat_#1:nnN } \l_nc_a_tl \l_nc_b_tl \l_nc_r_tl
    \exp_args:NV \fastseq_rat_to_str:nN \l_nc_r_tl \l_nc_out_tl
  }
"""),
    "SetCompute": ("fastset", r"""
\cs_new_protected:Npn \nc_run:nnn #1#2#3
  {
    \fastset_rat_from_str:nN {#2} \l_nc_a_tl
    \fastset_rat_from_str:nN {#3} \l_nc_b_tl
    \exp_args:NcVV \use:n { fastset_rat_#1:nnN } \l_nc_a_tl \l_nc_b_tl \l_nc_r_tl
    \fastset_bigint_to_str:xN { \exp_args:NV \__fastset_rat_num:n \l_nc_r_tl } \l_nc_a_tl
    \fastset_bigint_to_str:xN { \exp_args:NV \__fastset_rat_den:n \l_nc_r_tl } \l_nc_b_tl
    \tl_set:Ne \l_nc_out_tl
      { \l_nc_a_tl \str_if_eq:VnF \l_nc_b_tl {1} { / \l_nc_b_tl } }
  }
"""),
    "TrigCompute": ("fasttrig", r"""
\cs_new:Npn \nc_show:nn #1#2 { #1 \int_compare:nNnF {#2} = {1} { / #2 } }
\cs_new_protected:Npn \nc_new:w #1/#2 \q_stop #3 { \fasttrig_rat_new:nnN {#1} {#2} #3 }
\cs_new_protected:Npn \nc_run:nnn #1#2#3
  {
    \nc_new:w #2 \q_stop \l_nc_a_tl
    \nc_new:w #3 \q_stop \l_nc_b_tl
    \exp_args:NcVV \use:n { fasttrig_rat_#1:nnN } \l_nc_a_tl \l_nc_b_tl \l_nc_r_tl
    \tl_set:Ne \l_nc_out_tl { \exp_after:wN \nc_show:nn \l_nc_r_tl }
  }
"""),
}


def document(package: str, adapter: str) -> str:
    body = "\n".join(
        f"\\nc_case:nnnn {{{name}}} {{{op}}} {{{a}}} {{{b}}}" for name, op, a, b in CASES
    )
    return rf"""\documentclass{{article}}
\usepackage[nodraw]{{{package}}}
\ExplSyntaxOn
\tl_new:N \l_nc_a_tl \tl_new:N \l_nc_b_tl \tl_new:N \l_nc_r_tl \tl_new:N \l_nc_out_tl
{adapter}
\cs_new_protected:Npn \nc_case:nnnn #1#2#3#4
  {{
    \iow_log:n {{ NCBEGIN|#1| }}
    \group_begin:
    \tl_clear:N \l_nc_out_tl
    \nc_run:nnn {{#2}} {{#3}} {{#4}}
    \iow_now:Ne \g_nc_iow {{ #1|\tl_to_str:V \l_nc_out_tl }}
    \group_end:
    \iow_log:n {{ NCEND|#1| }}
  }}
\iow_new:N \g_nc_iow
\iow_open:Nn \g_nc_iow {{ \c_sys_jobname_str .out }}
\AtBeginDocument{{}}
{body}
\iow_close:N \g_nc_iow
\ExplSyntaxOff
\begin{{document}}x\end{{document}}
"""


def expected(op: str, a: str, b: str) -> Fraction:
    x, y = Fraction(a), Fraction(b)
    return {"add": x + y, "sub": x - y, "mul": x * y, "div": x / y}[op]


def run(root: Path, folder: str, engine: str, work: Path) -> dict:
    package, adapter = ADAPTERS[folder]
    job = work / folder
    job.mkdir()
    (job / "nc.tex").write_text(document(package, adapter), encoding="ascii")
    env = dict(os.environ)
    env["TEXINPUTS"] = os.pathsep.join(
        [str(root / folder / "src"), str(root / folder / "drivers"), ""])
    env["LUAINPUTS"] = env["TEXINPUTS"]
    env["max_print_line"] = "10000"
    try:
        subprocess.run([engine, "-interaction=nonstopmode", "nc.tex"], cwd=job, env=env,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
    except subprocess.TimeoutExpired:
        pass
    read = lambda name: (job / name).read_text(encoding="utf-8", errors="replace") if (job / name).is_file() else ""
    log = read("nc.log")
    values = dict(line.split("|", 1) for line in read("nc.out").splitlines() if "|" in line)
    result = {}
    for name, op, a, b in CASES:
        part = re.search(rf"NCBEGIN\|{name}\|(.*?)NCEND\|{name}\|", log, re.S)
        if part is None:
            continue
        got = values.get(name, "").replace(" ", "")
        if re.search(r"^! ", part[1], re.M):
            result[name] = ("error", got)
        else:
            try:
                good = Fraction(got) == expected(op, a, b)
            except (ValueError, ZeroDivisionError):
                good = False
            result[name] = ("ok" if good else "WRONG", got)
    return result


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--engine", default="pdflatex", choices=("pdflatex", "xelatex", "lualatex"))
    ap.add_argument("--only", choices=sorted(ADAPTERS))
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = ap.parse_args()
    status = 0
    with tempfile.TemporaryDirectory(prefix="numcheck-") as tmp:
        for folder in [args.only] if args.only else ADAPTERS:
            result = run(args.root.resolve(), folder, args.engine, Path(tmp))
            if not result:
                print(f"{folder}: did not run")
                status = 2
                continue
            bad = {n: v for n, v in result.items() if v[0] != "ok"}
            print(f"{folder}: {len(result) - len(bad)}/{len(CASES)} ok")
            for name, *_ in CASES:
                verdict, got = result.get(name, ("error", "not reached"))
                if verdict != "ok":
                    print(f"  {verdict:5} {name}: {got[:60]}")
                    status = max(status, 1)
    return status


if __name__ == "__main__":
    sys.exit(main())
