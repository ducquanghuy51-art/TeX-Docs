#!/usr/bin/env python3
"""Build and QA-verify all fastgraph showcase examples into PDFs."""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES_DIR = ROOT / "examples"
AUX_EXTS = (".aux", ".log", ".nav", ".out", ".snm", ".toc", ".listing")
OVERFULL_THRESHOLD_PT = 10.0


def build_texinputs() -> str:
    parts = [
        str(ROOT / "src"),
        str(ROOT / "drivers"),
        str(EXAMPLES_DIR / "common"),
        os.environ.get("TEXINPUTS", ""),
    ]
    return ";".join(parts)


def check_log(log_path: Path) -> tuple[list[str], list[str]]:
    text = log_path.read_text(encoding="utf-8", errors="replace")
    errors: list[str] = []
    overfulls: list[str] = []
    for line in text.splitlines():
        if line.startswith("! ") or "Package fastgraph Error" in line:
            errors.append(line)
        m = re.search(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", line)
        if m and float(m.group(1)) > OVERFULL_THRESHOLD_PT:
            overfulls.append(line)
    return errors, overfulls


def clean_aux(folder: Path, stem: str) -> None:
    for ext in AUX_EXTS:
        p = folder / f"{stem}{ext}"
        if p.exists():
            p.unlink()


def main() -> int:
    folders = sorted(
        p for p in EXAMPLES_DIR.iterdir()
        if p.is_dir() and p.name.startswith("example-")
    )
    if not folders:
        print("No example-* directories found.")
        return 1

    env = os.environ.copy()
    env["TEXINPUTS"] = build_texinputs()

    passed = 0
    failed = 0

    for folder in folders:
        tex_files = sorted(folder.glob("*.tex"))
        if not tex_files:
            print(f"[SKIP] {folder.name}: no .tex file")
            continue
        tex_file = tex_files[0]
        stem = tex_file.stem
        passes = 2 if "beamer" in folder.name else 1

        ok = True
        for run_idx in range(passes):
            proc = subprocess.run(
                ["lualatex", "-interaction=nonstopmode", "-halt-on-error", tex_file.name],
                cwd=folder,
                env=env,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=120,
            )
            if proc.returncode != 0:
                ok = False
                break

        log_path = folder / f"{stem}.log"
        errors, overfulls = ([], [])
        if log_path.exists():
            errors, overfulls = check_log(log_path)

        pdf_path = folder / f"{stem}.pdf"
        if ok and not errors and not overfulls and pdf_path.exists():
            clean_aux(folder, stem)
            passed += 1
            print(f"[PASS] {folder.name} -> {pdf_path.name}")
        else:
            failed += 1
            print(f"[FAIL] {folder.name}")
            for e in errors[:5]:
                print(f"   ERR: {e}")
            for o in overfulls[:5]:
                print(f"   OVF: {o}")

    print(f"\nSummary: {passed}/{passed + failed} examples passed.")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
