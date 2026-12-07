#!/usr/bin/env python3
"""Gate check: verify required root files, core directories, and api/ integrity before release."""
import subprocess
import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
REQUIRED_FILES = ("build.lua", "README.md", "CHANGELOG.md", "LICENSE", ".gitignore")
REQUIRED_DIRS = ("tests", "qa", "examples", "plans")


def main() -> int:
    missing_files = [f for f in REQUIRED_FILES if not (PKG_ROOT / f).is_file()]
    missing_dirs = [d for d in REQUIRED_DIRS if not (PKG_ROOT / d).is_dir()]
    has_src = (PKG_ROOT / "src").is_dir() or all(
        (PKG_ROOT / d).is_dir() for d in ("core", "module1", "module2")
    )
    if not has_src:
        missing_dirs.append("src (or core/module1/module2)")

    if missing_files or missing_dirs:
        if missing_files:
            print("MISSING FILES:", ", ".join(missing_files))
        if missing_dirs:
            print("MISSING DIRS:", ", ".join(missing_dirs))
        return 1

    check_api = PKG_ROOT / "qa" / "check_api.py"
    if check_api.is_file():
        res = subprocess.run([sys.executable, str(check_api)], cwd=str(PKG_ROOT))
        if res.returncode != 0:
            return res.returncode

    print(f"Gate check passed: {PKG_ROOT.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
