#!/usr/bin/env python3
"""Multi-engine QA runner for TrigCompute.

Compiles the documents in tests/ with pdflatex, xelatex and lualatex from the package
root and fails on a non-zero exit status, a TeX error line ("! ..."), or a "FAIL" marker
in the log.

    python qa/qa.py                       # every tests/*.tex, all engines
    python qa/qa.py --pattern T-01*.tex   # matching tests only
    python qa/qa.py --engine pdflatex     # one engine
"""
import argparse
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENGINES = ["pdflatex", "xelatex", "lualatex"]
FAIL_RE = re.compile(r"\[FAIL\]|FAIL=([1-9]\d*)")


def texinputs() -> str:
    parts = [str(ROOT)]
    for sub in ("src", "drivers", "support"):
        if (ROOT / sub).is_dir():
            parts.append(str(ROOT / sub) + "//")
    return os.pathsep.join(parts) + os.pathsep + os.environ.get("TEXINPUTS", "")


def run(tex: Path, engine: str) -> list[str]:
    env = dict(os.environ, TEXINPUTS=texinputs())
    with tempfile.TemporaryDirectory(prefix="qa_") as out:
        proc = subprocess.run(
            [engine, "-interaction=nonstopmode", "-halt-on-error",
             f"-output-directory={out}", tex.relative_to(ROOT).as_posix()],
            cwd=ROOT, env=env, capture_output=True)
        log_file = Path(out) / (tex.stem + ".log")
        log = log_file.read_text(encoding="utf-8", errors="replace") if log_file.exists() else ""
    problems = []
    if proc.returncode != 0:
        problems.append(f"exit status {proc.returncode}")
        if not any(ln.startswith("!") for ln in log.splitlines()):
            tail = (log or proc.stdout.decode("utf-8", "replace")).strip().splitlines()[-3:]
            problems += [f"log tail: {ln.strip()}" for ln in tail]
    problems += [ln for ln in log.splitlines() if ln.startswith("!")][:3]
    problems += [ln.strip() for ln in log.splitlines() if FAIL_RE.search(ln)][:3]
    return problems


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pattern", default="*.tex", help="glob inside tests/ (default: *.tex)")
    ap.add_argument("--engine", choices=ENGINES, help="one engine only")
    args = ap.parse_args()

    docs = sorted((ROOT / "tests").glob(args.pattern))
    if not docs:
        print(f"no documents match tests/{args.pattern}")
        return 1
    failures = 0
    for tex in docs:
        for engine in ([args.engine] if args.engine else ENGINES):
            problems = run(tex, engine)
            print(f"{'FAIL' if problems else 'ok  '}  {engine:9s} {tex.name}")
            for p in problems:
                print(f"        {p}")
            failures += bool(problems)
    print(f"\n{failures} failure(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())