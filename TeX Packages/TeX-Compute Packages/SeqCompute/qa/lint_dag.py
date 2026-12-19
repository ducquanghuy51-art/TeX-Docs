#!/usr/bin/env python3
"""Layer and dependency lint of this package. The implementation is shared: ../tools/lint_dag.py."""
import runpy
import sys
from pathlib import Path

PACKAGE = Path(__file__).resolve().parent.parent
TOOLS = PACKAGE.parent / "tools"
sys.path.insert(0, str(TOOLS))
sys.argv[1:1] = ["--package", str(PACKAGE)]
runpy.run_path(str(TOOLS / "lint_dag.py"), run_name="__main__")
