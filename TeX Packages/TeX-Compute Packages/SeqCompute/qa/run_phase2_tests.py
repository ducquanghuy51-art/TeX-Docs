#!/usr/bin/env python3
"""Run Phase 2 QA: T-05 (lint_dag.py) and T-06..T-11 across pdfLaTeX & XeLaTeX."""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "src"
TESTS_DIR = ROOT / "tests"
LINT_SCRIPT = ROOT / "qa" / "lint_dag.py"

ENGINES = ["pdflatex", "xelatex"]
TESTS = [
    "T-06-ap.tex",
    "T-07-gp.tex",
    "T-08-check-repeat.tex",
    "T-09-findindex-sum.tex",
    "T-10-formula-rec-diff.tex",
    "T-11-limit-induction.tex",
]


def main() -> int:
    print("=== Running T-05: DAG & Core Purity Lint ===")
    if subprocess.run([sys.executable, str(LINT_SCRIPT)], check=False).returncode != 0:
        return 1

    env = os.environ.copy()
    texinputs_sep = ";" if os.name == "nt" else ":"
    env["TEXINPUTS"] = f"{SRC_DIR.as_posix()}//{texinputs_sep}" + env.get("TEXINPUTS", "")

    failures = 0
    with tempfile.TemporaryDirectory(prefix="fastseq_p2_") as tmpdir:
        tmp_path = Path(tmpdir)
        for test_name in TESTS:
            test_file = TESTS_DIR / test_name
            for engine in ENGINES:
                out_dir = tmp_path / f"{test_file.stem}_{engine}"
                out_dir.mkdir(parents=True, exist_ok=True)
                cmd = [
                    engine,
                    "-interaction=nonstopmode",
                    "-halt-on-error",
                    f"-output-directory={out_dir}",
                    str(test_file),
                ]
                try:
                    res = subprocess.run(
                        cmd,
                        env=env,
                        capture_output=True,
                        text=True,
                        encoding="utf-8",
                        errors="replace",
                        timeout=25,
                        check=False,
                    )
                except subprocess.TimeoutExpired:
                    print(f"[TIMEOUT] {test_name} on {engine}")
                    failures += 1
                    continue
                passed = (res.returncode == 0) and ("ALL_TESTS_PASSED" in res.stdout)
                status = "PASS" if passed else "FAIL"
                print(f"[{status}] {test_name} on {engine} (rc={res.returncode})")
                if not passed:
                    failures += 1
                    for line in res.stdout.splitlines():
                        if any(k in line for k in ("FAIL:", "TESTS_FAILED", "!", "Error", "Undefined")):
                            print(f"    {line}")

    if failures:
        print(f"\nPhase 2 QA FAILED ({failures} run(s) failed).", file=sys.stderr)
        return 1

    print("\nPhase 2 QA ALL PASSED (T-05..T-11 across pdfLaTeX & XeLaTeX).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
