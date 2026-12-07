#!/usr/bin/env python3
"""Automated PDF builder & QA gate for fastSeq v3.0.0 examples/."""

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "src"
DRIVERS_DIR = ROOT / "drivers"
COMMON_DIR = ROOT / "examples" / "common"
EXAMPLES_DIR = ROOT / "examples"

OVERFULL_RE = re.compile(r"Overfull \\hbox \(([0-9.]+)pt too wide\)")
TEMP_EXTS = (".aux", ".log", ".nav", ".out", ".snm", ".toc", ".vrb")


def compile_example(tex_path: Path, engine: str) -> bool:
    ex_dir = tex_path.parent
    env = os.environ.copy()
    env["TEXINPUTS"] = f"{SRC_DIR}//;{DRIVERS_DIR}//;{COMMON_DIR}//;{ex_dir}//;" + env.get("TEXINPUTS", "")
    is_beamer = "beamer" in tex_path.read_text(encoding="utf-8")[:500]
    passes = 2 if is_beamer else 1

    for p in range(passes):
        cmd = [
            engine,
            "-interaction=nonstopmode",
            "-halt-on-error",
            tex_path.name,
        ]
        res = subprocess.run(
            cmd,
            cwd=ex_dir,
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=60,
        )
        if res.returncode != 0:
            print(f"[FAIL] {tex_path.name} (pass {p+1}/{passes}, rc={res.returncode})")
            for line in (res.stdout + "\n" + res.stderr).splitlines():
                if line.startswith("!") or "Error" in line or "Fatal" in line:
                    print("   ", line)
            return False

    log_path = tex_path.with_suffix(".log")
    log_text = log_path.read_text(encoding="utf-8", errors="replace") if log_path.exists() else ""

    errors = []
    if "Package fastseq Error" in log_text:
        errors.append("Package fastseq Error detected in log")
    for line in log_text.splitlines():
        if "Missing character: There is no" in line:
            errors.append(line.strip())
        m = OVERFULL_RE.search(line)
        if m and float(m.group(1)) > 10.0:
            errors.append(f"Overfull > 10pt: {line.strip()}")

    if errors:
        print(f"[FAIL] {tex_path.name} QA log checks failed:")
        for err in errors[:10]:
            print("   ", err)
        return False

    for ext in TEMP_EXTS:
        tmp = tex_path.with_suffix(ext)
        if tmp.exists():
            tmp.unlink()

    pdf_path = tex_path.with_suffix(".pdf")
    print(f"[PASS] {tex_path.name} -> {pdf_path.name} ({engine})")
    return pdf_path.exists()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--engine", default="xelatex", choices=["xelatex", "lualatex", "pdflatex"])
    args = parser.parse_args()

    ex_dirs = sorted(p for p in EXAMPLES_DIR.glob("example-*") if p.is_dir())
    if not ex_dirs:
        print("No example-* directories found.")
        return 1

    ok_count = 0
    for d in ex_dirs:
        tex_files = list(d.glob("example-*.tex"))
        for tex in tex_files:
            if compile_example(tex, args.engine):
                ok_count += 1

    total = sum(len(list(d.glob("example-*.tex"))) for d in ex_dirs)
    print(f"\nSummary: {ok_count}/{total} examples compiled and passed QA Gate.")
    return 0 if ok_count == total else 1


if __name__ == "__main__":
    sys.exit(main())
