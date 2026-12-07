#!/usr/bin/env python3
"""Synchronize shared example template files (tc-example.sty, example-template.tex)
into <Pkg>/examples/common/ across all 9 *Compute packages.
"""

from __future__ import annotations

import argparse
import hashlib
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SRC_DIR = Path(__file__).resolve().parent
FILES = ("tc-example.sty", "example-template.tex")
PACKAGES = (
    "FuncCompute",
    "GeoCompute",
    "GraphCompute",
    "LinAlgCompute",
    "ProbCompute",
    "SeqCompute",
    "SetCompute",
    "StatCompute",
    "TrigCompute",
)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync tc-example template to all 9 *Compute packages.")
    parser.add_argument("--check", action="store_true", help="Check whether all 9 packages are in sync.")
    args = parser.parse_args()

    src_hashes = {name: sha256(SRC_DIR / name) for name in FILES}
    out_of_sync: list[str] = []

    for pkg in PACKAGES:
        target_dir = ROOT / pkg / "examples" / "common"
        if not target_dir.exists():
            if args.check:
                out_of_sync.append(f"{pkg}: missing examples/common/")
                continue
            target_dir.mkdir(parents=True, exist_ok=True)

        for name in FILES:
            src = SRC_DIR / name
            dst = target_dir / name
            if args.check:
                if not dst.exists() or sha256(dst) != src_hashes[name]:
                    out_of_sync.append(f"{pkg}/examples/common/{name}")
            else:
                shutil.copyfile(src, dst)

    if args.check:
        if out_of_sync:
            print("OUT OF SYNC:")
            for item in out_of_sync:
                print(f"  - {item}")
            return 1
        print(f"IN SYNC: all {len(PACKAGES)} packages match docs/templates/examples/.")
        return 0

    print(f"Synced {', '.join(FILES)} to {len(PACKAGES)} packages.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
