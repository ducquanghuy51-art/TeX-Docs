#!/usr/bin/env python3
"""
Automated Multi-Engine Test Runner for fastTrig (T-01 -> T-13, including T-05 DAG lint).
"""

import os
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "src"
DRIVERS_DIR = ROOT / "drivers"
TESTS_DIR = ROOT / "tests"
LINT_SCRIPT = ROOT / "qa" / "lint_dag.py"

ENGINES = ["pdflatex", "xelatex", "lualatex"]
SUMMARY_RE = re.compile(r"(T-\d+)\s+SUMMARY:\s+PASS=(\d+),\s+FAIL=(\d+)")


def main() -> int:
    print("=== Running T-05: qa/lint_dag.py ===")
    lint_res = subprocess.run([sys.executable, str(LINT_SCRIPT)], cwd=str(ROOT))
    if lint_res.returncode != 0:
        return 1

    env = os.environ.copy()
    texinputs_prefix = (
        str(SRC_DIR).replace("\\", "/")
        + "//;"
        + str(DRIVERS_DIR).replace("\\", "/")
        + "//;"
    )
    env["TEXINPUTS"] = texinputs_prefix + env.get("TEXINPUTS", "")

    test_files = sorted(TESTS_DIR.glob("T-*.tex"))
    total_failures = 0

    for test_path in test_files:
        test_name = test_path.name
        for engine in ENGINES:
            with tempfile.TemporaryDirectory() as tmpdir:
                cmd = [
                    engine,
                    "-interaction=nonstopmode",
                    "-halt-on-error",
                    f"-output-directory={tmpdir}",
                    test_name,
                ]
                res = subprocess.run(
                    cmd,
                    env=env,
                    cwd=str(TESTS_DIR),
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                )
                log_path = pathlib.Path(tmpdir) / (test_path.stem + ".log")
                log_text = log_path.read_text(encoding="utf-8", errors="replace") if log_path.exists() else res.stdout
                m = SUMMARY_RE.search(log_text)
                if res.returncode != 0 or not m:
                    print(f"[FAIL] {test_name} on {engine} (rc={res.returncode})")
                    for line in log_text.splitlines():
                        if line.startswith("!") or "FAIL" in line or "Error" in line:
                            print("  ", line)
                    total_failures += 1
                    continue

                tid, passed, failed = m.group(1), int(m.group(2)), int(m.group(3))
                if failed > 0:
                    print(f"[FAIL] {test_name} on {engine}: PASS={passed}, FAIL={failed}")
                    for line in log_text.splitlines():
                        if "FAIL:" in line:
                            print("  ", line)
                    total_failures += 1
                else:
                    print(f"[PASS] {test_name} on {engine}: PASS={passed}, FAIL=0")

    if total_failures > 0:
        print(f"\nTESTS FAILED: {total_failures} engine-test failures.")
        return 1

    print(f"\nALL {len(test_files)} TEST SUITES + T-05 DAG LINT 100% PASS across all 3 engines.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
