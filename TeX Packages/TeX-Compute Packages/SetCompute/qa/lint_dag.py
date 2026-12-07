#!/usr/bin/env python3
"""qa/lint_dag.py -- Enforce 7-layer DAG and src/ cleanliness for fastSet v3.0."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "src"

LAYERS = {
    "fastset-kernel": 0,
    "fastset-parser": 1,
    "fastset-store": 2,
    "fastset-real": 3,
    "fastset-ineq": 4,
    "fastset-param": 4,
    "fastset-finite": 4,
    "fastset-venn": 4,
    "fastset-logic": 4,
    "fastset-condition": 4,
    "fastset-quantifier": 4,
    "fastset-karnaugh": 4,
    "fastset-access": 5,
    "fastset": 6,
}

ALLOWED_EXTERNAL = {"expl3"}
ALLOWED_L6_DRIVERS = {"fastset-table-driver", "fastset-exam", "fastset-tikz-driver"}
FORBIDDEN_IN_SRC_PATTERNS = [
    (re.compile(r"\\usetikzlibrary|\\begin\{tikzpicture\}|\\tikz\b"), "TikZ reference in src/"),
    (re.compile(r"\\RequirePackage\{(?:tikz|pgf|xcolor)\}"), "Forbidden external package in src/"),
    (re.compile(r"[^\x00-\x7F]"), "Non-ASCII / Vietnamese character in src/"),
]

REQ_RE = re.compile(r"\\RequirePackage\{([^}]+)\}")


def main() -> int:
    if not SRC_DIR.exists():
        print(f"ERROR: {SRC_DIR} does not exist")
        return 1

    errors: list[str] = []
    checked = 0

    for path in sorted(SRC_DIR.glob("*.sty")):
        mod = path.stem
        checked += 1
        if mod not in LAYERS:
            errors.append(f"{path.name}: unknown module not in 7-layer DAG")
            continue

        my_layer = LAYERS[mod]
        text = path.read_text(encoding="utf-8")

        for line_no, line in enumerate(text.splitlines(), 1):
            for pat, desc in FORBIDDEN_IN_SRC_PATTERNS:
                if pat.search(line):
                    errors.append(f"{path.name}:{line_no}: {desc}: {line.strip()}")

            for m in REQ_RE.finditer(line):
                dep = m.group(1).strip()
                if dep in ALLOWED_EXTERNAL or dep.startswith("#"):
                    continue
                if my_layer == 6 and dep in ALLOWED_L6_DRIVERS:
                    continue
                if dep not in LAYERS:
                    errors.append(f"{path.name}:{line_no}: forbidden external dependency '{dep}'")
                    continue
                dep_layer = LAYERS[dep]
                # L1/L2 may only depend on L0; L5 may depend on L0-L4; L6 may depend on L0-L5
                if dep_layer >= my_layer and not (my_layer == 4 and dep_layer == 4):
                    errors.append(
                        f"{path.name}:{line_no}: DAG violation L{my_layer} -> L{dep_layer} ({dep})"
                    )
                if my_layer in (1, 2) and dep_layer != 0:
                    errors.append(
                        f"{path.name}:{line_no}: L{my_layer} may only depend on L0, found {dep} (L{dep_layer})"
                    )

    if errors:
        print("DAG / Cleanliness Lint FAILED:")
        for e in errors:
            print("  -", e)
        return 1

    print(f"DAG / Cleanliness Lint PASSED ({checked} src/*.sty files checked, 0 violations).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
