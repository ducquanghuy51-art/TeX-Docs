"""Compile FastProb regression tests and examples on all supported TeX engines."""

import argparse
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[1]
ENGINES = ("pdflatex", "xelatex", "lualatex")


def compile_suite(engine, output, cornell_dir=None):
    output.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    tex_dirs = os.pathsep.join([ROOT.as_posix(), (ROOT / "src").as_posix() + "//", (ROOT / "drivers").as_posix() + "//"])
    env["TEXINPUTS"] = tex_dirs + os.pathsep + env.get("TEXINPUTS", "")
    if engine == "lualatex" and not env.get("TEXMFCACHE"):
        cache = output / "cache"
        cache.mkdir(exist_ok=True)
        env["TEXMFCACHE"] = cache.as_posix()
    failed = []
    documents = sorted((ROOT / "tests").glob("phase*.tex"))
    documents += sorted((ROOT / "examples").glob("example-*/example-*.tex"))
    if cornell_dir:
        env["TEXINPUTS"] = cornell_dir.as_posix() + os.pathsep + env.get("TEXINPUTS", "")
        if not env["TEXINPUTS"].endswith(os.pathsep):
            env["TEXINPUTS"] += os.pathsep
        documents.append(ROOT / "tests" / "cornell-theme.tex")
    for document in documents:
        relative = document.relative_to(ROOT).as_posix()
        result = subprocess.run(
            [engine, "-interaction=nonstopmode", "-halt-on-error",
             f"-output-directory={output.as_posix()}", relative],
            cwd=ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        )
        (output / f"{document.stem}.console.log").write_bytes(result.stdout)
        phase = re.fullmatch(r"phase([1-4])", document.stem)
        passed = result.returncode == 0
        if phase:
            passed &= f"FASTPROB PHASE {phase[1]} PASS".encode() in result.stdout
        elif document.stem == "phase5-beamer":
            passed &= bool(re.search(rb"Output\s+written\s+on\s+[^(]*\(2 pages\b", result.stdout))
        else:
            passed &= bool(re.search(rb"Output\s+written\s+on\b", result.stdout))
        passed &= not bool(re.search(rb"(?m)^Overfull|Missing character:", result.stdout))
        if passed and document.stem == "cornell-theme":
            raster = subprocess.run(
                ["pdftoppm", "-r", "150", "-singlefile", "-png",
                 str(output / f"{document.stem}.pdf"), str(output / document.stem)],
                capture_output=True,
            )
            passed = raster.returncode == 0 and b"Syntax Error" not in raster.stderr
            (output / "cornell.render.log").write_bytes(raster.stderr)
        print(f"{engine} {relative}: {'PASS' if passed else 'FAIL'}", flush=True)
        if not passed:
            failed.append(f"{engine}/{document.stem}.console.log")
            print(result.stdout.decode("utf-8", errors="replace").splitlines()[-12:])
    return failed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", choices=ENGINES, action="append")
    parser.add_argument("--output-dir", type=Path, help="Keep logs and PDFs in this directory.")
    parser.add_argument("--visual", choices=("record", "check"),
                        help="Check geometry and record or compare locked raster references.")
    parser.add_argument("--baseline-dir", type=Path, help="Override the visual reference directory.")
    parser.add_argument("--cornell-dir", type=Path, help="Run the real Cornell integration fixture.")
    args = parser.parse_args()
    if args.cornell_dir and not (args.cornell_dir / "cornellnote.sty").is_file():
        parser.error("--cornell-dir must contain cornellnote.sty")
    subprocess.run([sys.executable, str(ROOT / "qa" / "lint_dag.py")], check=True)
    with TemporaryDirectory(prefix="fastprob-") as temporary:
        output = (args.output_dir or Path(temporary)).resolve()
        failures = []
        for engine in args.engine or ENGINES:
            engine_output = output / engine
            failed = compile_suite(engine, engine_output, args.cornell_dir)
            failures.extend(failed)
            if args.visual and not failed:
                from visual import BASELINE, verify

                try:
                    verify(engine, engine_output, args.visual,
                           (args.baseline_dir or BASELINE).resolve())
                except (KeyError, ValueError, OSError, subprocess.CalledProcessError) as error:
                    failures.append(f"{engine}/visual")
                    print(f"{engine} visual FAIL: {error}", flush=True)
    if failures:
        raise SystemExit(f"{len(failures)} failed: {', '.join(failures)}")


if __name__ == "__main__":
    main()
