#!/usr/bin/env python3
r"""
fastTrig v3.0 7-Layer DAG & Purity Linter (T-05).
Checks:
1. Pure expl3 in src/*.sty: zero external \RequirePackage / \usepackage.
2. Strict 7-layer DAG dependency edges.
3. Zero TikZ/PGF/color macros in src/*.sty.
4. ASCII-only (zero Vietnamese / non-ASCII) in src/*.sty.
"""

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "src"

LAYER_ALLOWED_DEPS = {
    "fasttrig-kernel": set(),
    "fasttrig-parser": {"fasttrig-kernel"},
    "fasttrig-store": {"fasttrig-kernel"},
    "fasttrig-angle": {"fasttrig-kernel", "fasttrig-parser", "fasttrig-store"},
    "fasttrig-transform": {"fasttrig-kernel", "fasttrig-parser", "fasttrig-store", "fasttrig-angle"},
    "fasttrig-verify": {"fasttrig-kernel", "fasttrig-parser", "fasttrig-store", "fasttrig-angle"},
    "fasttrig-triangle": {"fasttrig-kernel", "fasttrig-parser", "fasttrig-store", "fasttrig-angle"},
    "fasttrig-wave": {"fasttrig-kernel", "fasttrig-parser", "fasttrig-store", "fasttrig-angle"},
    "fasttrig-extrema": {"fasttrig-kernel", "fasttrig-parser", "fasttrig-store", "fasttrig-angle", "fasttrig-wave"},
    "fasttrig-model": {"fasttrig-kernel", "fasttrig-parser", "fasttrig-store", "fasttrig-angle", "fasttrig-triangle", "fasttrig-wave"},
    "fasttrig-roots": {"fasttrig-kernel", "fasttrig-parser", "fasttrig-store", "fasttrig-angle"},
    "fasttrig-equation": {"fasttrig-kernel", "fasttrig-parser", "fasttrig-store", "fasttrig-angle", "fasttrig-roots"},
    "fasttrig-param": {"fasttrig-kernel", "fasttrig-parser", "fasttrig-store", "fasttrig-angle", "fasttrig-roots", "fasttrig-equation"},
    "fasttrig-inequality": {"fasttrig-kernel", "fasttrig-parser", "fasttrig-store", "fasttrig-angle", "fasttrig-roots"},
    "fasttrig-access": {"fasttrig-kernel", "fasttrig-store"},
    "fasttrig": {
        "fasttrig-kernel",
        "fasttrig-parser",
        "fasttrig-store",
        "fasttrig-angle",
        "fasttrig-transform",
        "fasttrig-verify",
        "fasttrig-triangle",
        "fasttrig-model",
        "fasttrig-wave",
        "fasttrig-extrema",
        "fasttrig-roots",
        "fasttrig-equation",
        "fasttrig-param",
        "fasttrig-inequality",
        "fasttrig-access",
        "fasttrig-table-driver",
        "fasttrig-exam",
        "fasttrig-tikz-driver",
    },
}

FORBIDDEN_PATTERNS = [
    (re.compile(r"\\usepackage\s*(?:\[|\{)"), "Forbidden \\usepackage in src/"),
    (re.compile(r"\\usetikzlibrary\b"), "Forbidden TikZ library in src/"),
    (re.compile(r"\\begin\{tikzpicture\}"), "Forbidden tikzpicture in src/"),
    (re.compile(r"\\definecolor\b"), "Forbidden \\definecolor in src/"),
    (re.compile(r"\\colorlet\b"), "Forbidden \\colorlet in src/"),
]

REQ_PKG_RE = re.compile(r"\\RequirePackage(?:\[[^\]]*\])?\{([^}]+)\}")


def lint() -> int:
    if not SRC_DIR.is_dir():
        print(f"ERROR: Missing src directory: {SRC_DIR}")
        return 1

    sty_files = sorted(SRC_DIR.glob("*.sty"))
    if not sty_files:
        print("ERROR: No .sty files found in src/")
        return 1

    violations = []
    for path in sty_files:
        stem = path.stem
        text = path.read_text(encoding="utf-8")

        # 1. ASCII check
        for lineno, line in enumerate(text.splitlines(), 1):
            for ch in line:
                if ord(ch) > 127:
                    violations.append(f"{path.name}:{lineno}: Non-ASCII char {repr(ch)}")
                    break

        # 2. Forbidden TikZ / color / \usepackage
        for regex, msg in FORBIDDEN_PATTERNS:
            for m in regex.finditer(text):
                lineno = text.count("\n", 0, m.start()) + 1
                violations.append(f"{path.name}:{lineno}: {msg}")

        # 3. DAG & external package check
        allowed = LAYER_ALLOWED_DEPS.get(stem)
        if allowed is None:
            violations.append(f"{path.name}: Unknown module not registered in DAG")
            continue

        for m in REQ_PKG_RE.finditer(text):
            lineno = text.count("\n", 0, m.start()) + 1
            deps = [d.strip() for d in m.group(1).split(",") if d.strip()]
            for dep in deps:
                if not dep.startswith("fasttrig-"):
                    violations.append(f"{path.name}:{lineno}: External dependency '{dep}' forbidden in src/")
                elif dep not in allowed:
                    violations.append(f"{path.name}:{lineno}: DAG violation '{stem}' -> '{dep}'")

    if violations:
        print(f"DAG LINT FAILED ({len(violations)} violations):")
        for v in violations:
            print("  -", v)
        return 1

    print(f"DAG LINT PASSED: {len(sty_files)} modules checked, 0 violations.")
    return 0


if __name__ == "__main__":
    sys.exit(lint())
