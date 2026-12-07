#!/usr/bin/env python3
"""qa/run_phase1.py -- Run Phase 1 tests (T-01..T-05) on pdfLaTeX, XeLaTeX, LuaLaTeX."""

import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "src"
TESTS_DIR = ROOT / "tests"
ENGINES = ["pdflatex", "xelatex", "lualatex"]


def run_lint() -> bool:
    res = subprocess.run(
        [sys.executable, str(ROOT / "qa" / "lint_dag.py")],
        capture_output=True,
        text=True,
    )
    print("[T-05]", res.stdout.strip())
    if res.returncode != 0:
        print(res.stderr.strip())
        return False
    return True


def run_tex_tests() -> bool:
    tex_files = sorted(TESTS_DIR.glob("T-*.tex"))
    if not tex_files:
        print("No T-*.tex files found!")
        return False

    env = os.environ.copy()
    # Prepend src/ to TEXINPUTS (Windows uses ';')
    sep = ";" if os.name == "nt" else ":"
    env["TEXINPUTS"] = f"{SRC_DIR}{sep}{TESTS_DIR}{sep}{env.get('TEXINPUTS', '')}"

    all_ok = True
    with tempfile.TemporaryDirectory() as tmpdir:
        for tex in tex_files:
            for eng in ENGINES:
                cmd = [
                    eng,
                    "-interaction=nonstopmode",
                    "-halt-on-error",
                    f"-output-directory={Path(tmpdir).as_posix()}",
                    tex.as_posix(),
                ]
                res = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=60)
                ok = (
                    res.returncode == 0
                    and f"PASS:{tex.stem.split('_')[0]}" in res.stdout.replace(" ", "")
                )
                status = "PASS" if ok else "FAIL"
                print(f"[{tex.stem}] ({eng}): {status}")
                if not ok:
                    all_ok = False
                    # Print last 25 lines of stdout for diagnosis
                    tail = "\n".join(res.stdout.splitlines()[-25:])
                    print("--- LOG TAIL ---")
                    print(tail)
                    print("----------------")
    return all_ok


def main() -> int:
    ok_lint = run_lint()
    ok_tex = run_tex_tests()
    if ok_lint and ok_tex:
        print("\nALL PHASE 1 TESTS PASSED (T-01..T-05 across 3 engines).")
        return 0
    print("\nSOME PHASE 1 TESTS FAILED.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
