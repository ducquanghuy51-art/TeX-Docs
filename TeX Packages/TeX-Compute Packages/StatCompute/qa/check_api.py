#!/usr/bin/env python3
"""API check of this package. The implementation is shared: ../tools/check_api.py."""
import runpy
import sys
from pathlib import Path

PACKAGE = Path(__file__).resolve().parent.parent
TOOLS = PACKAGE.parent / "tools"
sys.path.insert(0, str(TOOLS))
sys.argv[1:1] = ["--package", str(PACKAGE)]
runpy.run_path(str(TOOLS / "check_api.py"), run_name="__main__")
