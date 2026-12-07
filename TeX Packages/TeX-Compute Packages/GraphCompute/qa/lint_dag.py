#!/usr/bin/env python3
"""Static layer/DAG lint of GraphCompute: delegates to the existing texlua linters in scripts/."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINTERS = ["scripts/lint-src.lua", "scripts/lint-drivers.lua"]

def main() -> int:
    status = 0
    for script in LINTERS:
        print(f"== texlua {script}")
        status |= subprocess.run(["texlua", script], cwd=ROOT).returncode != 0
    return status

if __name__ == "__main__":
    sys.exit(main())