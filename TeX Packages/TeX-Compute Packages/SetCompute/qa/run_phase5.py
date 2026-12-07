#!/usr/bin/env python3
"""qa/run_phase5.py -- Full fastSet v3.0 QA Suite (T-01..T-28 on 3 engines + Error Cases)."""

from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
DRIVERS = ROOT / "drivers"
TESTS = ROOT / "tests"

ENGINES = ["pdflatex", "xelatex", "lualatex"]
TEST_FILES = [
    "T-01-kernel.tex",
    "T-02-parser.tex",
    "T-03-store.tex",
    "T-04-access.tex",
    "T-06-real-sweep.tex",
    "T-07-ineq.tex",
    "T-08-eval-rel.tex",
    "T-09-param-basic.tex",
    "T-10-param-len-int.tex",
    "T-11-finite-builder.tex",
    "T-12-powerset-between.tex",
    "T-13-cartesian-rel.tex",
    "T-14-venn.tex",
    "T-15-logic-expr.tex",
    "T-16-logic-equiv.tex",
    "T-17-transform-cond.tex",
    "T-18-quantifier.tex",
    "T-19-karnaugh.tex",
    "T-20-table-reports.tex",
    "T-21-logic-tables.tex",
    "T-22-exam-engine.tex",
    "T-23-tikz-themes.tex",
    "T-24-tikz-numline.tex",
    "T-25-tikz-hierarchy.tex",
    "T-26-tikz-venn.tex",
    "T-27-tikz-discrete.tex",
    "T-28-mwe-suite.tex",
]

ERROR_CASES = [
    (
        "E-01_unbounded_int_eval",
        r"""\documentclass{article}
\usepackage{fastset}
\SetReal{A}[ expr = { (-\infty; 3] } ]
\SetEval{Bad}[ expr = { A \cap Z } ]
\begin{document}ok\end{document}
""",
        "Unbounded set cannot be enumerated as finite",
    ),
    (
        "E-02_inconsistent_venn",
        r"""\documentclass{article}
\usepackage{fastset}
\SetVennCount{Bad}[ mode = exact, universe = 20, sets = { T, L }, counts = { T:15, L:12, T&L:2 } ]
\begin{document}ok\end{document}
""",
        "Inconsistent Venn counts",
    ),
    (
        "E-03_too_many_logic_vars",
        r"""\documentclass{article}
\usepackage{fastset}
\LogicExpr{Bad}[ expr = { a \land b \land c \land d \land e } ]
\begin{document}ok\end{document}
""",
        "Too many logic variables (max 4)",
    ),
    (
        "E-04_invalid_logic_syntax",
        r"""\documentclass{article}
\usepackage{fastset}
\LogicExpr{Bad}[ expr = { p \land } ]
\begin{document}ok\end{document}
""",
        "Invalid logic expression syntax",
    ),
    (
        "E-05_short_answer_overflow",
        r"""\documentclass{article}
\usepackage{fastset}
\def\myAns{KEEP}
\SetFormatShortAnswer{ -12.34 }[ target = \myAns, decimals = 2 ]
\begin{document}ok\end{document}
""",
        "exceeds 4 characters",
    ),
]


def run_engine(engine: str, tex_path: Path, tmpdir: Path) -> tuple[bool, str]:
    import os
    env = os.environ.copy()
    sep = ";" if sys.platform == "win32" else ":"
    env["TEXINPUTS"] = f"{SRC.as_posix()}{sep}{DRIVERS.as_posix()}{sep}{env.get('TEXINPUTS', '')}"
    cmd = [
        engine,
        "-interaction=nonstopmode",
        "-halt-on-error",
        f"-output-directory={tmpdir.as_posix()}",
        tex_path.as_posix(),
    ]
    res = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=90)
    return res.returncode == 0, res.stdout + "\n" + res.stderr


def main() -> int:
    lint = subprocess.run([sys.executable, str(ROOT / "qa" / "lint_dag.py")], capture_output=True, text=True)
    print(lint.stdout.strip())
    if lint.returncode != 0:
        print(lint.stderr)
        return 1

    failures = 0
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        for tf in TEST_FILES:
            tex = TESTS / tf
            for eng in ENGINES:
                ok, out = run_engine(eng, tex, tmp)
                status = "PASS" if ok else "FAIL"
                print(f"[{status}] {tf} on {eng}")
                if not ok:
                    failures += 1
                    print("--- TAIL OF OUTPUT ---")
                    print("\n".join(out.splitlines()[-30:]))

        for name, code, expected_msg in ERROR_CASES:
            err_tex = tmp / f"{name}.tex"
            err_tex.write_text(code, encoding="utf-8")
            ok, out = run_engine("pdflatex", err_tex, tmp)
            if (not ok) and (expected_msg in out):
                print(f"[PASS] {name} triggered '{expected_msg}'")
            else:
                failures += 1
                print(f"[FAIL] {name} did NOT trigger '{expected_msg}' (ok={ok})")
                print("\n".join(out.splitlines()[-25:]))

    if failures == 0:
        print("ALL PHASE 5 TESTS PASSED!")
        return 0
    print(f"FAILED: {failures} run(s) failed.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
