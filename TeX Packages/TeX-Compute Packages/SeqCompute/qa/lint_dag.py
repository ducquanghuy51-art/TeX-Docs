#!/usr/bin/env python3
"""T-05: 7-Layer DAG & Core Purity Linter for fastSeq src/."""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "src"

LAYER_MAP = {
    "fastseq-kernel": 0,
    "fastseq-parser": 1,
    "fastseq-store": 2,
    "fastseq-prog": 4,
    "fastseq-sum": 3,
    "fastseq-general": 4,
    "fastseq-recurrence": 4,
    "fastseq-diff": 4,
    "fastseq-limit": 4,
    "fastseq-induction": 4,
    "fastseq-finance": 4,
    "fastseq-access": 5,
    "fastseq": 6,
}

REQ_PKG_RE = re.compile(r"\\RequirePackage(?:\[[^\]]*\])?\{([^}]+)\}")
FORBIDDEN_TEX_RE = re.compile(
    r"(\\begin\{tikzpicture\}|\\tikz\b|\\definecolor\b|\\colorlet\b|\\color\b|xcolor|pgfplots)"
)


def check_file(path: Path) -> list[str]:
    errors: list[str] = []
    name = path.stem
    if name not in LAYER_MAP:
        errors.append(f"{path.name}: unknown module not in LAYER_MAP")
        return errors

    layer = LAYER_MAP[name]
    text = path.read_text(encoding="utf-8")

    # 1. Check non-ASCII / Vietnamese characters in L0-L5
    if layer <= 5:
        for lineno, line in enumerate(text.splitlines(), 1):
            for ch in line:
                if ord(ch) > 127:
                    errors.append(
                        f"{path.name}:{lineno}: non-ASCII character U+{ord(ch):04X} in core layer L{layer}"
                    )
                    break

    # 2. Check forbidden TikZ / color commands in L0-L5
    if layer <= 5:
        for lineno, line in enumerate(text.splitlines(), 1):
            stripped = line.split("%", 1)[0]
            m = FORBIDDEN_TEX_RE.search(stripped)
            if m:
                errors.append(
                    f"{path.name}:{lineno}: forbidden presentation/TikZ token '{m.group(1)}' in L{layer}"
                )

    # 3. Check RequirePackage DAG & zero external dependencies
    for lineno, line in enumerate(text.splitlines(), 1):
        stripped = line.split("%", 1)[0]
        for m in REQ_PKG_RE.finditer(stripped):
            pkgs = [p.strip() for p in m.group(1).split(",") if p.strip()]
            for pkg in pkgs:
                if pkg == "expl3":
                    continue
                if pkg not in LAYER_MAP:
                    errors.append(
                        f"{path.name}:{lineno}: external dependency '{pkg}' is forbidden"
                    )
                    continue
                dep_layer = LAYER_MAP[pkg]
                if dep_layer >= layer:
                    errors.append(
                        f"{path.name}:{lineno}: DAG violation L{layer} -> {pkg} (L{dep_layer})"
                    )

    return errors


def main() -> int:
    sty_files = sorted(SRC_DIR.glob("*.sty"))
    if not sty_files:
        print("FAIL: no .sty files found in src/", file=sys.stderr)
        return 1

    all_errors: list[str] = []
    for f in sty_files:
        all_errors.extend(check_file(f))

    if all_errors:
        print(f"DAG/Purity lint FAILED with {len(all_errors)} violation(s):", file=sys.stderr)
        for err in all_errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"T-05 DAG & Purity lint PASSED ({len(sty_files)} files checked, 0 violations).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
