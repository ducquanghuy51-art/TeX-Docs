#!/usr/bin/env python3
"""Error cases of fastSet: each document must fail with the expected message.

Documents that must succeed are in tests/ and are run by qa/qa.py.
"""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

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


def main() -> int:
    env = dict(os.environ)
    env["TEXINPUTS"] = os.pathsep.join(
        [str(ROOT / "src"), str(ROOT / "drivers"), env.get("TEXINPUTS", "")])
    failures = 0
    with tempfile.TemporaryDirectory() as tmp:
        for name, code, expected in ERROR_CASES:
            tex = Path(tmp) / f"{name}.tex"
            tex.write_text(code, encoding="utf-8")
            res = subprocess.run(
                ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", tex.name],
                cwd=tmp, env=env, capture_output=True, timeout=90)
            ok = res.returncode != 0 and expected in res.stdout.decode("utf-8", "replace")
            print(f"{'ok  ' if ok else 'FAIL'}  {name}")
            failures += not ok
    print(f"\n{failures} failure(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
