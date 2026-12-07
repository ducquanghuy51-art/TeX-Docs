#!/usr/bin/env python3
"""Structure lint of StatCompute: src/faststats.sty must load every .code.tex in src/."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
STY = SRC / "faststats.sty"


def main() -> int:
    text = STY.read_text(encoding="utf-8", errors="replace")
    loaded = re.findall(r"\\file_input:n\s*\{\s*([^}\s]+)\s*\}", text)
    problems = []
    for rel in loaded:
        if not (SRC / rel).is_file():
            problems.append(f"missing file loaded by src/faststats.sty: {rel}")
    for rel in {r for r in loaded if loaded.count(r) > 1}:
        problems.append(f"loaded more than once: {rel}")
    on_disk = {p.name for p in SRC.glob("*.code.tex")}
    for rel in sorted(on_disk - set(loaded)):
        problems.append(f"not loaded by src/faststats.sty: {rel}")
    for p in problems:
        print("LINT:", p)
    print(f"{len(loaded)} parts loaded, {len(on_disk)} on disk, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())