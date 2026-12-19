#!/usr/bin/env python3
"""Gate check: verify required root files, core directories, api/ integrity and conventions before release."""
import subprocess
import sys
from pathlib import Path

from common import parser

TOOLS = Path(__file__).resolve().parent
REQUIRED_FILES = ("build.lua", "README.md", "CHANGELOG.md", "LICENSE", ".gitignore")
REQUIRED_DIRS = ("tests", "qa", "examples", "plans")


def main() -> int:
    root = parser(__doc__).parse_args().package.resolve()
    missing_files = [f for f in REQUIRED_FILES if not (root / f).is_file()]
    missing_dirs = [d for d in REQUIRED_DIRS if not (root / d).is_dir()]
    has_src = (root / "src").is_dir() or all(
        (root / d).is_dir() for d in ("core", "module1", "module2")
    )
    if not has_src:
        missing_dirs.append("src (or core/module1/module2)")

    if missing_files or missing_dirs:
        if missing_files:
            print("MISSING FILES:", ", ".join(missing_files))
        if missing_dirs:
            print("MISSING DIRS:", ", ".join(missing_dirs))
        return 1

    for tool in ("check_api.py", "check_conventions.py"):
        res = subprocess.run([sys.executable, str(TOOLS / tool), "--package", str(root)])
        if res.returncode != 0:
            return res.returncode

    print(f"Gate check passed: {root.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
