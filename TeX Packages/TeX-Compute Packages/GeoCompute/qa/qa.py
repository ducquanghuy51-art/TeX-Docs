#!/usr/bin/env python3
"""fastgeo QA harness (Phase 0 of the improvement plan).

Sub-commands
------------
  run        compile every QA case and compare the printed values ("QA:key=value"
             lines in the TeX log) with independently computed references
  list       list cases and checks
  gen        (re)generate the scale-sweep case files in tests/scale

A check can have one of these outcomes:
  PASS    value agrees with the independent reference
  FAIL    value disagrees and no known issue is registered   -> exit code 1
  XFAIL   value disagrees and a known issue is registered     (expected)
  XPASS   a registered known issue unexpectedly passes        -> exit code 2
  MISSING the value was never printed (usually a TeX error)   -> counts like FAIL/XFAIL

Every compilation is done in a private scratch directory with a *copy* of the
package file selected by --sty (default: <repo>/fastgeo.sty), so the repository
is never modified by a run.

Usage examples
--------------
  python qa/qa.py run                       # all cases, original package
  python qa/qa.py run --sty /path/other.sty # test a patched copy of the package
  python qa/qa.py run -k scale              # only cases whose name contains "scale"
  python qa/qa.py run --engine lualatex
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import dataclasses
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Optional

ROOT = Path(__file__).resolve().parent.parent
QA_DIR = ROOT / "qa"
sys.path.insert(0, str(QA_DIR))

QA_LINE = re.compile(r"^QA:\s*(\S+?)\s*=\s*(.*?)\s*$")


# --------------------------------------------------------------------------
# Data model
# --------------------------------------------------------------------------
from qa_types import Case, Check  # noqa: E402


# --------------------------------------------------------------------------
# Running TeX
# --------------------------------------------------------------------------
def run_engine(engine: str, tex_name: str, workdir: Path, passes: int, timeout: int) -> dict:
    env = dict(os.environ)
    env["max_print_line"] = "10000"      # never wrap QA lines in the log
    env["error_line"] = "254"
    env["half_error_line"] = "238"
    t0 = time.perf_counter()
    rc = 0
    timed_out = False
    for _ in range(passes):
        try:
            p = subprocess.run(
                [engine, "-interaction=nonstopmode", tex_name],
                cwd=workdir, env=env, capture_output=True, timeout=timeout,
            )
            rc = p.returncode
        except subprocess.TimeoutExpired:
            timed_out = True
            rc = -9
            break
    secs = time.perf_counter() - t0
    log_path = workdir / (Path(tex_name).stem + ".log")
    log = log_path.read_text(encoding="utf-8", errors="replace") if log_path.exists() else ""
    return dict(rc=rc, secs=secs, log=log, timed_out=timed_out)


def parse_log(log: str) -> dict:
    values: dict = {}
    dup = []
    errors = 0
    warnings = 0
    for line in log.splitlines():
        m = QA_LINE.match(line)
        if m:
            k, v = m.group(1), m.group(2)
            if k in values:
                dup.append(k)
            values[k] = v
        if line.startswith("!"):
            errors += 1
        if "Package fastgeo Warning" in line or "Package fastgeo-draw Warning" in line:
            warnings += 1
    return dict(values=values, duplicates=dup, errors=errors, warnings=warnings)


def to_float(s: str) -> float:
    s = s.strip().replace("−", "-")
    low = s.lower()
    if low in ("nan",):
        return math.nan
    if low in ("inf", "+inf"):
        return math.inf
    if low == "-inf":
        return -math.inf
    return float(s)


def evaluate(check: Check, parsed: dict) -> tuple[str, str]:
    """Return (status, detail) for one check."""
    if check.key.startswith("@"):
        got = {"@errors": parsed["errors"], "@warnings": parsed["warnings"]}[check.key]
        ok = {"eq": got == check.exp, "ge": got >= check.exp, "le": got <= check.exp}[check.op]
        detail = f"{check.key}={got} (expected {check.op} {check.exp})"
    else:
        raw = parsed["values"].get(check.key)
        if raw is None:
            return ("XFAIL" if check.xfail else "MISSING"), "value not printed"
        if check.exact:
            ok = (raw == check.exp)
            detail = f"printed {raw!r} (expected exactly {check.exp!r})"
            if ok:
                return ("XPASS" if check.xfail else "PASS"), detail
            return ("XFAIL" if check.xfail else "FAIL"), detail
        try:
            got = to_float(raw)
        except ValueError:
            return ("XFAIL" if check.xfail else "FAIL"), f"unparsable value {raw!r}"
        if check.exp == "nan":
            ok = math.isnan(got)
            detail = f"got {raw} (expected nan)"
        elif math.isnan(got) or math.isinf(got):
            ok = False
            detail = f"got {raw} (expected {check.exp!r})"
        else:
            e = float(check.exp)
            tol = max(check.abs, check.rel * abs(e))
            err = abs(got - e)
            ok = err <= tol
            detail = f"got {raw} expected {e!r} |err|={err:.3g} tol={tol:.3g}"
    if ok:
        return ("XPASS" if check.xfail else "PASS"), detail
    return ("XFAIL" if check.xfail else "FAIL"), detail


def run_case(case: Case, sty: Path, engine: str) -> dict:
    work = Path(tempfile.mkdtemp(prefix="fgqa_"))
    try:
        shutil.copy(sty, work / "fastgeo.sty")
        shutil.copy(QA_DIR / "qa-common.tex", work / "qa-common.tex")
        src = ROOT / case.tex
        shutil.copy(src, work / src.name)
        for extra in getattr(case, "files", ()):
            shutil.copy(ROOT / extra, work / Path(extra).name)
        res = run_engine(engine, src.name, work, case.passes, case.timeout)
        parsed = parse_log(res["log"])
        results = []
        for ck in case.checks:
            st, detail = evaluate(ck, parsed)
            results.append(dict(key=ck.key, status=st, detail=detail, xfail=ck.xfail))
        return dict(name=case.name, secs=round(res["secs"], 2), rc=res["rc"],
                    timed_out=res["timed_out"], errors=parsed["errors"],
                    warnings=parsed["warnings"], duplicates=parsed["duplicates"],
                    results=results)
    finally:
        shutil.rmtree(work, ignore_errors=True)


def run_case_values(case: Case, sty: Path, engine: str) -> dict:
    """Compile a case and return the printed values {key: raw string} (used by qa/accuracy.py)."""
    work = Path(tempfile.mkdtemp(prefix="fgqa_"))
    try:
        shutil.copy(sty, work / "fastgeo.sty")
        shutil.copy(QA_DIR / "qa-common.tex", work / "qa-common.tex")
        src = ROOT / case.tex
        shutil.copy(src, work / src.name)
        res = run_engine(engine, src.name, work, case.passes, case.timeout)
        return parse_log(res["log"])["values"]
    finally:
        shutil.rmtree(work, ignore_errors=True)


# --------------------------------------------------------------------------
# Commands
# --------------------------------------------------------------------------
def load_cases():
    import cases  # noqa: WPS433 (local import on purpose)
    return cases.all_cases()


def cmd_list(args):
    for c in load_cases():
        if args.k and args.k not in c.name:
            continue
        print(f"{c.name}  ({len(c.checks)} checks)  [{c.tex}]")
        if args.verbose:
            for ck in c.checks:
                print(f"    {ck.key:28s} exp={ck.exp!r:>24} {'XFAIL: ' + ck.xfail if ck.xfail else ''}")


def cmd_run(args):
    sty = Path(args.sty).resolve()
    if not sty.exists():
        sys.exit(f"package file not found: {sty}")
    # static check first: every message name used by the package must be declared (DG-03 #35)
    import lint_messages
    declared, used = lint_messages.scan(sty.read_text(encoding="utf-8", errors="replace"))
    undeclared = sorted(used - declared)
    for u in undeclared:
        print(f"LINT ERROR: message '{u}' is used but never declared with msg_new (-> 'Unknown message' at run time)")
    # static check: a one-branch conditional followed by a second group runs that group unconditionally (phase 4)
    import lint_conditionals
    suspicious = lint_conditionals.scan(sty.read_text(encoding="utf-8", errors="replace"))
    for line, name in suspicious:
        print(f"LINT ERROR: line {line}: {name} has a branch group followed by another group")
    # static check: the committed fastgeo.sty is the assembly of src/ (phase 6, task 6.1)
    assembly_bad = False
    if (ROOT / "src" / "PARTS").exists() and sty == (ROOT / "src" / "fastgeo.sty").resolve() and shutil.which("texlua"):
        chk = subprocess.run(["texlua", str(ROOT / "scripts" / "assemble.lua"), "--check"], capture_output=True, text=True)
        if chk.returncode != 0:
            assembly_bad = True
            print("LINT ERROR: fastgeo.sty is not the assembly of src/ (run: texlua scripts/assemble.lua)")
    # static check: the table of the surd recogniser is the one scripts/gen_surd_table.py generates (phase 8, task 8.1)
    if (ROOT / "scripts" / "gen_surd_table.py").exists() and sty == (ROOT / "src" / "fastgeo.sty").resolve():
        tbl = subprocess.run([sys.executable, str(ROOT / "scripts" / "gen_surd_table.py"), "--check"], capture_output=True, text=True)
        if tbl.returncode != 0:
            assembly_bad = True
            print("LINT ERROR: the surd table is out of date (run: python scripts/gen_surd_table.py --write, then texlua scripts/assemble.lua)")
    # static checks of phase 9: the mini examples carry the values of the independent oracle, the generated reference part
    # of the manual is current, every command is documented and tested
    for script, arg, what in ((QA_DIR / "mini_oracle.py", "--check", "expected values of the mini examples"),
                              (ROOT / "scripts" / "make_reference.py", "--check", "reference-commands.tex"),
                              (ROOT / "scripts" / "coverage.py", "--check", "command coverage"),
                              (QA_DIR / "imo_prose_check.py", "--check", "numbers typed in the IMO examples")):
        if script.exists() and sty == (ROOT / "src" / "fastgeo.sty").resolve():
            res = subprocess.run([sys.executable, str(script), arg], capture_output=True, text=True)
            if res.returncode != 0:
                assembly_bad = True
                print((res.stdout + res.stderr).strip())
                print(f"LINT ERROR: {what} is out of date or incomplete")
    # static check: declared / defined exactly once, nothing used without a declaration (phase 6, task 6.4)
    lint_vars = subprocess.run([sys.executable, str(QA_DIR / "lint_variables.py")] + ([str(sty)] if sty != (ROOT / "src" / "fastgeo.sty").resolve() else []),
                               capture_output=True, text=True)
    if lint_vars.returncode != 0:
        print(lint_vars.stdout.strip())
        print("LINT ERROR: qa/lint_variables.py found problems")
        assembly_bad = True
    cases_ = [c for c in load_cases() if (not args.k or args.k in c.name) and (args.slow or not c.slow)]
    skipped = [c.name for c in load_cases() if c.slow and not args.slow and (not args.k or args.k in c.name)]
    if skipped:
        print(f"(skipping slow cases: {', '.join(skipped)}; use --slow to run them)")
    if not cases_:
        sys.exit("no case selected")
    t0 = time.perf_counter()
    out = []
    with cf.ThreadPoolExecutor(max_workers=args.jobs) as ex:
        futs = {ex.submit(run_case, c, sty, args.engine): c for c in cases_}
        for f in cf.as_completed(futs):
            out.append(f.result())
    out.sort(key=lambda r: r["name"])
    counts = dict(PASS=0, FAIL=0, XFAIL=0, XPASS=0, MISSING=0)
    for r in out:
        for x in r["results"]:
            counts[x["status"]] += 1
    # ---- report
    for r in out:
        bad = [x for x in r["results"] if x["status"] in ("FAIL", "MISSING", "XPASS")]
        flag = "ok " if not bad else "!! "
        npass = sum(x["status"] == "PASS" for x in r["results"])
        nxf = sum(x["status"] == "XFAIL" for x in r["results"])
        print(f"{flag}{r['name']:42s} pass={npass:3d} xfail={nxf:2d} err={r['errors']:2d} warn={r['warnings']:2d} {r['secs']:6.1f}s")
        if r["timed_out"]:
            print("     TIMED OUT")
        if r["duplicates"]:
            print(f"     duplicate keys printed: {r['duplicates']}")
        for x in r["results"]:
            if x["status"] in ("FAIL", "MISSING", "XPASS") or (args.verbose and x["status"] == "XFAIL"):
                print(f"     {x['status']:7s} {x['key']:26s} {x['detail']}" + (f"   [{x['xfail']}]" if x["xfail"] else ""))
    print()
    print("TOTAL " + "  ".join(f"{k}={v}" for k, v in counts.items()) + f"   ({time.perf_counter() - t0:.1f}s, engine={args.engine}, sty={sty})")
    if args.json:
        Path(args.json).write_text(json.dumps(dict(sty=str(sty), engine=args.engine, counts=counts, cases=out), indent=1, ensure_ascii=False), encoding="utf-8")
        print(f"wrote {args.json}")
    if counts["FAIL"] or counts["MISSING"] or undeclared or suspicious or assembly_bad:
        sys.exit(1)
    if counts["XPASS"]:
        print("NOTE: XPASS means a registered known issue now passes: update qa/cases.py (remove its xfail).")
        sys.exit(2)


def cmd_selftest(args):
    """Check the harness itself: deliberately wrong expectations must be reported as FAIL, etc."""
    sty = Path(args.sty).resolve()
    ck = [
        Check("one", 1.0),                                   # PASS
        Check("one", 2.0),                                   # FAIL      (wrong expectation is detected)
        Check("one", 2.0, xfail="selftest"),                 # XFAIL     (registered known failure)
        Check("one", 1.0, xfail="selftest"),                 # XPASS     (known failure that now passes)
        Check("not_there", 1.0),                             # MISSING   (value never printed)
        Check("not_a_number", "nan"),                        # PASS      (nan expected, nan printed)
        Check("one", "nan"),                                 # FAIL      (nan expected, number printed)
        Check("not_a_number", 1.0),                          # FAIL      (number expected, nan printed)
        Check("pi_approx", 3.14159265358979, 1e-12, 0.0),    # PASS      (relative tolerance)
        Check("pi_approx", 3.1416, 1e-12, 0.0),              # FAIL      (tolerance too tight for the value)
        Check("negzero", "-0", exact=True),                  # PASS      (exact string)
        Check("negzero", "0", exact=True),                   # FAIL      (exact string: -0 != 0)
        Check("negzero", 0.0, 0.0, 0.0),                     # PASS      (numeric: -0 == 0)
        Check("@errors", 0, op="eq"),                        # FAIL      (the file contains deliberate errors)
        Check("@errors", 1, op="ge"),                        # PASS
    ]
    expected = ["PASS", "FAIL", "XFAIL", "XPASS", "MISSING", "PASS", "FAIL", "FAIL", "PASS", "FAIL", "PASS", "FAIL", "PASS", "FAIL", "PASS"]
    case = Case("selftest/selftest", "tests/selftest/selftest.tex", ck, "selftest")
    r = run_case(case, sty, args.engine)
    got = [x["status"] for x in r["results"]]
    for i, (g, e, c) in enumerate(zip(got, expected, ck)):
        print(f"  {'ok ' if g == e else 'BAD'} check {i:2d} {c.key:14s} exp={c.exp!r:>18} -> {g:7s} (wanted {e})")
    if got == expected:
        print("selftest: the harness classifies PASS / FAIL / XFAIL / XPASS / MISSING correctly")
    else:
        sys.exit("selftest FAILED: the harness itself is broken")


def cmd_gen(args):
    import cases
    cases.write_scale_files()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("run")
    p.add_argument("--sty", default=str(ROOT / "src" / "fastgeo.sty"))
    p.add_argument("--engine", default="pdflatex")
    p.add_argument("-k", default="")
    p.add_argument("-j", "--jobs", type=int, default=8)
    p.add_argument("-v", "--verbose", action="store_true")
    p.add_argument("--slow", action="store_true", help="also run the slow cases")
    p.add_argument("--json", default="")
    p.set_defaults(fn=cmd_run)
    p = sub.add_parser("list")
    p.add_argument("-k", default="")
    p.add_argument("-v", "--verbose", action="store_true")
    p.set_defaults(fn=cmd_list)
    p = sub.add_parser("selftest")
    p.add_argument("--sty", default=str(ROOT / "src" / "fastgeo.sty"))
    p.add_argument("--engine", default="pdflatex")
    p.set_defaults(fn=cmd_selftest)
    p = sub.add_parser("gen")
    p.set_defaults(fn=cmd_gen)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
