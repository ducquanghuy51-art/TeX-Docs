#!/usr/bin/env python3
"""Phase 5 QA runner: T-05 DAG lint + T-19..T-21 TikZ Graphics & MWE suite on pdflatex and xelatex."""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "src"
DRIVERS_DIR = ROOT / "drivers"
TESTS_DIR = ROOT / "tests"
ENGINES = ["pdflatex", "xelatex"]
TESTS = [
    "T-19-tikz-themes-plot.tex",
    "T-20-tikz-geom-fin.tex",
    "T-21-mwe-suite.tex",
]


def run_lint() -> bool:
    print("=== Running T-05: DAG & Core Purity Lint ===")
    res = subprocess.run([sys.executable, str(ROOT / "qa" / "lint_dag.py")], cwd=ROOT)
    return res.returncode == 0


def run_tex_test(tex_name: str, engine: str, build_dir: Path) -> bool:
    tex_path = TESTS_DIR / tex_name
    env = os.environ.copy()
    env["TEXINPUTS"] = f"{SRC_DIR}//;{DRIVERS_DIR}//;{TESTS_DIR}//;" + env.get("TEXINPUTS", "")
    cmd = [
        engine,
        "-interaction=nonstopmode",
        "-halt-on-error",
        f"-output-directory={build_dir}",
        str(tex_path),
    ]
    res = subprocess.run(
        cmd, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=40
    )
    log_text = res.stdout + "\n" + res.stderr
    ok = res.returncode == 0 and "ALL_TESTS_PASSED" in log_text and "TESTS_FAILED" not in log_text
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {tex_name} on {engine} (rc={res.returncode})")
    if not ok:
        for line in log_text.splitlines():
            if any(k in line for k in ("!", "FAIL:", "TESTS_FAILED", "Error", "Undefined")):
                print("   ", line)
    return ok


def main() -> int:
    if not run_lint():
        return 1
    all_ok = True
    with tempfile.TemporaryDirectory() as tmp:
        build_dir = Path(tmp)
        for test in TESTS:
            for engine in ENGINES:
                if not run_tex_test(test, engine, build_dir):
                    all_ok = False
    if all_ok:
        print("\nPhase 5 QA ALL PASSED (T-05 & T-19..T-21 across pdfLaTeX & XeLaTeX).")
        return 0
    print("\nPhase 5 QA FAILED.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
