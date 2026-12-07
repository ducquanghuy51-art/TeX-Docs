#!/usr/bin/env python3
"""Run Phase 1 QA: T-05 (lint_dag.py) and T-01..T-04 across pdfLaTeX, XeLaTeX, LuaLaTeX."""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "src"
TESTS_DIR = ROOT / "tests"
LINT_SCRIPT = ROOT / "qa" / "lint_dag.py"

ENGINES = ["pdflatex", "xelatex", "lualatex"]
TESTS = [
    "T-01-bigint.tex",
    "T-02-bigrat-quadrad.tex",
    "T-03-parser-store.tex",
    "T-04-access.tex",
]


def main() -> int:
    print("=== Running T-05: DAG & Core Purity Lint ===")
    lint_res = subprocess.run([sys.executable, str(LINT_SCRIPT)], check=False)
    if lint_res.returncode != 0:
        return 1

    env = os.environ.copy()
    texinputs_sep = ";" if os.name == "nt" else ":"
    env["TEXINPUTS"] = f"{SRC_DIR.as_posix()}//{texinputs_sep}" + env.get("TEXINPUTS", "")

    texmf_var = Path(tempfile.gettempdir()) / "fastseq_texmf_var"
    texmf_var.mkdir(parents=True, exist_ok=True)
    env["TEXMFVAR"] = str(texmf_var)
    env["TEXMFCACHE"] = str(texmf_var)
    env["LOCALAPPDATA"] = str(texmf_var)
    env["USERPROFILE"] = str(texmf_var)
    env["HOME"] = str(texmf_var)

    failures = 0
    with tempfile.TemporaryDirectory(prefix="fastseq_qa_") as tmpdir:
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
                        timeout=60,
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
                    if res.stderr.strip():
                        print(f"    stderr: {res.stderr.strip()[:400]}")

    if failures:
        print(f"\nPhase 1 QA FAILED ({failures} run(s) failed).", file=sys.stderr)
        return 1

    print("\nPhase 1 QA ALL PASSED (T-01..T-05 across pdfLaTeX, XeLaTeX, LuaLaTeX).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
