#!/usr/bin/env python3
"""
build_examples.py - Automated Multi-Example PDF Compilation and Regression Runner
fastTrig v3.0.0 Example Showcase Gallery
"""

import os
import sys
import subprocess
import glob

def find_example_dirs(base_dir):
    subdirs = sorted([
        d for d in os.listdir(base_dir)
        if os.path.isdir(os.path.join(base_dir, d)) and d.startswith("example-")
    ])
    return subdirs

def compile_tex(tex_file, cwd, root_dir):
    # Setup TEXINPUTS
    env = os.environ.copy()
    src_dir = os.path.abspath(os.path.join(root_dir, "src"))
    drivers_dir = os.path.abspath(os.path.join(root_dir, "drivers"))
    common_dir = os.path.abspath(os.path.join(root_dir, "examples", "common"))
    texinputs = f".;{common_dir}//;{src_dir}//;{drivers_dir}//;"
    env["TEXINPUTS"] = texinputs

    # Choose engine
    with open(tex_file, "r", encoding="utf-8") as f:
        content = f.read()

    engine = "pdflatex"
    if "\\documentclass" in content and "beamer" in content:
        # Beamer requires 2 passes
        passes = 2
    else:
        passes = 1

    if "usepackage{fontspec}" in content and "usepackage{iftex}" not in content:
        engine = "xelatex"

    base_name = os.path.basename(tex_file)
    print(f"  Compiling {base_name} with {engine} ({passes} pass{'es' if passes > 1 else ''})...")

    log_content = ""
    for p in range(passes):
        res = subprocess.run(
            [engine, "-interaction=nonstopmode", base_name],
            cwd=cwd,
            env=env,
            capture_output=True,
            text=True,
            errors="replace"
        )
        log_content = res.stdout

    # Check for errors in log
    log_file = os.path.splitext(tex_file)[0] + ".log"
    has_error = False
    error_lines = []

    if os.path.exists(log_file):
        with open(log_file, "r", encoding="utf-8", errors="ignore") as f:
            lines = f.readlines()
        for idx, line in enumerate(lines):
            if line.startswith("! ") or "Fatal " in line:
                has_error = True
                error_lines.append(line.strip())
                # Grab a few surrounding lines
                for extra in lines[max(0, idx-2):min(len(lines), idx+5)]:
                    error_lines.append("    " + extra.strip())
                break
    else:
        has_error = (res.returncode != 0)

    pdf_file = os.path.splitext(tex_file)[0] + ".pdf"
    has_pdf = os.path.exists(pdf_file) and os.path.getsize(pdf_file) > 0

    if has_error or not has_pdf:
        return False, error_lines
    else:
        # Clean auxiliary files
        aux_exts = [".aux", ".log", ".nav", ".out", ".snm", ".toc", ".vrb", ".synctex.gz"]
        base_no_ext = os.path.splitext(tex_file)[0]
        for ext in aux_exts:
            aux_f = base_no_ext + ext
            if os.path.exists(aux_f):
                try:
                    os.remove(aux_f)
                except OSError:
                    pass
        return True, []

def main():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    examples_dir = os.path.abspath(os.path.join(root_dir, "examples"))

    print("=====================================================================")
    print("  fastTrig v3.0.0 -- Automated Example Showcase Compilation Runner  ")
    print("=====================================================================")
    print(f"Root Directory: {root_dir}")
    print(f"Examples Directory: {examples_dir}\n")

    dirs = find_example_dirs(examples_dir)
    if not dirs:
        print("No example directories found.")
        sys.exit(0)

    print(f"Found {len(dirs)} example director{'ies' if len(dirs) > 1 else 'y'}:")
    for d in dirs:
        print(f"  - {d}")
    print()

    total = 0
    passed = 0
    failed = []

    for d in dirs:
        dir_path = os.path.join(examples_dir, d)
        tex_files = [f for f in os.listdir(dir_path) if f.endswith(".tex")]
        for tf in tex_files:
            total += 1
            tex_path = os.path.join(dir_path, tf)
            print(f"[{total}/{len(dirs)}] Processing: {d}/{tf}")
            ok, errors = compile_tex(tex_path, dir_path, root_dir)
            if ok:
                passed += 1
                print("    -> PASS: PDF successfully generated.")
            else:
                failed.append((d, tf, errors))
                print("    -> FAIL: Error during compilation!")
                for err in errors[:10]:
                    print("       ", err)

    print("\n---------------------------------------------------------------------")
    print(f"SUMMARY: Total: {total} | Passed: {passed} | Failed: {len(failed)}")
    if not failed:
        print(">>> ALL EXAMPLES COMPILED WITH 100% SUCCESS (0 ERRORS) <<<")
        sys.exit(0)
    else:
        print(">>> SOME EXAMPLES FAILED. CHECK LOGS ABOVE <<<")
        sys.exit(1)

if __name__ == "__main__":
    main()
