"""Front-end boundary lint (plan PLAN-FRONTEND-01, phase 1.4).

A style package (a book or exam style, fastgeo-draw.sty...) must use only the public API of fastgeo (docs/api-conventions.md, "Backend API"):
no private function or variable (__fastgeo, \\l__fastgeo, \\g__fastgeo) and no stored register (g_fastgeo_obj_). Comment lines are ignored.

  python qa/lint_frontend.py [files or directories ...]   default: fastgeo-draw.sty, plans/spike, examples/themes (every *.sty except fastgeo.sty)
  python qa/lint_frontend.py --self-test                  checks the lint itself on qa/lint_frontend_fixtures/

Exit code 0 when no front-end file touches a private name.
"""
from __future__ import annotations
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "qa" / "lint_frontend_fixtures"
DEFAULTS = [ROOT / "drivers" / "fastgeo-draw.sty", ROOT / "plans" / "spike", ROOT / "examples" / "themes"]
PRIVATE = re.compile(r"__fastgeo|g_fastgeo_obj_")


def sty_files(paths):
    for p in paths:
        p = Path(p)
        if p.is_dir():
            yield from sorted(f for f in p.rglob("*.sty") if f.name != "fastgeo.sty")
        elif p.is_file():
            yield p


def violations(path: Path):
    out = []
    for n, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        code = re.split(r"(?<!\\)%", line, maxsplit=1)[0]          # drop the comment
        m = PRIVATE.search(code)
        if m:
            out.append((n, m.group(0), line.strip()))
    return out


def lint(paths) -> int:
    files = list(sty_files(paths))
    total = 0
    for f in files:
        for n, what, text in violations(f):
            total += 1
            print(f"{f.relative_to(ROOT) if f.is_relative_to(ROOT) else f}:{n}: private name '{what}': {text}")
    print(f"front ends: {len(files)} file(s), {total} private name(s) used")
    return 1 if total else 0


def self_test() -> int:
    good = FIXTURES / "good.sty"
    bad = FIXTURES / "bad.sty"
    n_good = len(violations(good))
    n_bad = len(violations(bad))
    ok = n_good == 0 and n_bad == 4
    print(f"self-test: good.sty -> {n_good} violation(s) (expected 0); bad.sty -> {n_bad} (expected 4): {'ok' if ok else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        sys.exit(self_test())
    targets = sys.argv[1:] or [d for d in DEFAULTS if d.exists()]
    sys.exit(lint(targets))
