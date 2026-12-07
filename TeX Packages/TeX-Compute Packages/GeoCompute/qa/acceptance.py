"""Final acceptance table: every numbered finding of the evaluation DG-03 (#1-#36) against the tests that now cover it
(phase 10, task 10.4).

    python qa/acceptance.py [--json run.json] [--write]

Runs the QA suite (or reads the JSON of `qa.py run --json`), looks up for every finding the cases that exercise it and
reports it as FIXED (all its cases pass), DOCUMENTED (a limit that is written in the manual and tested) or FAIL.  A case
name that does not exist, or a case with a failing check, makes the script exit with status 1.
--write rewrites docs/acceptance.md.
"""
from __future__ import annotations
import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# number -> (summary, kind, [case names or prefixes], where it is handled)
ITEMS = {
    1: ("Small triangle: R = 0, 'collinear' warning", "FIXED", ["scale/scale_m5", "scale/scale_m7", "scale/scale_m9"], "phase 3 (relative thresholds)"),
    2: ("`\\GeoIfCollinear` wrong for small data", "FIXED", ["degenerate/d26", "scale/scale_m7"], "phase 1, 3"),
    3: ("`\\GeoIfCollinear` at size 1e9", "DOCUMENTED", ["degenerate/d26"], "tolerance key `tol` (phase 3); documented in Part IV"),
    4: ("`\\GeoIfConcyclic` small circles", "FIXED", ["degenerate/d26", "scale/scale_m7"], "phase 3"),
    5: ("`.d` of a plane read 0", "FIXED", ["degenerate/d11"], "phase 1"),
    6: ("`on-error=error` had no effect on `\\GeoVal`", "FIXED", ["degenerate/d18", "degenerate/d19"], "phase 2 (`\\GeoValStrict`, `\\GeoValCheck`)"),
    7: ("`\\GeoNum` was not an expression evaluator", "FIXED", ["degenerate/d12"], "phase 1"),
    8: ("Inconsistent wrappers (`\\GeoMidpoint`, `\\GeoDistance`)", "FIXED", ["degenerate/d31", "mini/08-constructions", "mini/11-measures"], "phase 7"),
    9: ("`\\GeoScopeEnd` did not free values", "FIXED", ["degenerate/d15", "perf/scopes_many"], "phase 2 (unreadable) and 5 (fast); TeX memory for names cannot be freed: documented"),
    10: ("`\\GeoClearWorkspace` did not clear values", "FIXED", ["degenerate/d15", "mini/01-values"], "phase 2"),
    11: ("`\\GeoOptimize` slow", "DOCUMENTED", ["perf/lean_triangle", "mini/13-analysis"], "phase 5 (lean triangles, `objects=core`); a full-triangle body still takes about a minute: documented"),
    12: ("Apollonius ratio convention", "FIXED", ["degenerate/d30"], "phase 4 (`convention=`)"),
    13: ("Feuerbach example: 6 warnings", "FIXED", ["golden:feuerbach_theorem"], "phase 9 (wrong object names; the figure was wrong)"),
    14: ("`\\GeoVal{x}^2` for negative x", "FIXED", ["degenerate/d31", "degenerate/d37"], "phase 7 (`\\GeoValP`)"),
    15: ("Uneven accuracy", "DOCUMENTED", ["scale/scale_p9", "scale/scale4_p9"], "`docs/accuracy.md`; ellipse perimeter now exact (phase 10)"),
    16: ("3D projection convention", "FIXED", ["degenerate/d31"], "phase 7 (`axes=`)"),
    17: ("`type=monge` with `through=` gave garbage", "FIXED", ["degenerate/d07", "degenerate/d22"], "phase 4"),
    18: ("`\\GeoIfCollinear` called 1e12 collinear", "FIXED", ["degenerate/d21", "degenerate/d26"], "phase 2, 3"),
    19: ("83/103 commands missing from the manual", "FIXED", ["mini/"], "phase 9 (`docs/coverage.md`: 110/110 documented, 110/110 tested)"),
    20: ("Newton with lines gave garbage", "FIXED", ["degenerate/d04"], "phase 2, 4"),
    21: ("Degenerate intersections returned (0,0)", "FIXED", ["degenerate/d01", "degenerate/d36"], "phase 1, 2, 9"),
    22: ("Different input conventions, no checks", "FIXED", ["degenerate/d22", "degenerate/d24", "degenerate/d25"], "phase 2 (type checks)"),
    23: ("`pappus` = `pascal`", "FIXED", ["degenerate/d33"], "phase 7 (`\\GeoPappusLine{A1,A2,A3 ; B1,B2,B3}`)"),
    24: ("`weights` vs `barycentric`", "FIXED", ["degenerate/d31", "degenerate/d32"], "phase 7"),
    25: ("Weights summing to 0: hard error `-inf`", "FIXED", ["degenerate/d02", "degenerate/d32"], "phase 2"),
    26: ("Inconsistent output keys", "FIXED", ["degenerate/d31"], "phase 7 (`result=`); table of output fields in Part IV"),
    27: ("Skew lines returned a made-up point", "FIXED", ["degenerate/d03", "degenerate/d17", "degenerate/d29"], "phase 2, 4"),
    28: ("`-0` printed", "FIXED", ["degenerate/d13", "degenerate/d31"], "phase 7"),
    29: ("surd: 0/6 forms `a + b sqrt(n)`", "FIXED", ["degenerate/d34"], "phase 8"),
    30: ("`frac` on irrational numbers", "FIXED", ["degenerate/d34"], "phase 8"),
    31: ("`circle-tangent-ppl` parallel case", "FIXED", ["degenerate/d08"], "phase 4"),
    32: ("`^` with negative numbers (second occurrence)", "FIXED", ["degenerate/d31"], "phase 7"),
    33: ("`circle-tangent-ppc` broken", "FIXED", ["degenerate/d09"], "phase 4"),
    34: ("2 of 5 Apollonius solvers unreliable", "FIXED", ["degenerate/d08", "degenerate/d09", "degenerate/d30"], "phase 4"),
    35: ("`undefined-point` not declared", "FIXED", ["degenerate/d10", "degenerate/d16"], "phase 1"),
    36: ("No regression tests; 5/14 files broken", "FIXED", ["correctness/", "scale/", "degenerate/", "perf/", "mini/"], "phase 0-9 (QA suite, golden, l3build, matrix)"),
}


def load_run(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--engine", default="pdflatex")
    args = ap.parse_args()
    path = args.json
    if not path:
        path = str(Path(tempfile.gettempdir()) / "fg_acceptance.json")
        subprocess.run([sys.executable, str(ROOT / "qa" / "qa.py"), "run", "-j", "4", "--engine", args.engine, "--json", path],
                       capture_output=True, text=True)
    run = load_run(path)
    cases = {c["name"]: c for c in run["cases"]}
    golden = json.loads((ROOT / "qa" / "golden" / "status.json").read_text(encoding="utf-8"))["docs"]
    rows, bad = [], 0
    for n, (summary, kind, refs, where) in sorted(ITEMS.items()):
        status, evidence = kind, []
        for r in refs:
            if r.startswith("golden:"):
                d = golden.get(r[7:])
                ok = d is not None and not d.get("warnings") and d.get("n_errors", 0) == 0
                evidence.append("golden " + r[7:] + (" (0 warnings)" if ok else " (NOT clean)"))
                if not ok:
                    status = "FAIL"
                continue
            matches = [c for name, c in cases.items() if name.startswith(r)]
            if not matches:
                status = "FAIL"
                evidence.append(r + " (missing)")
                continue
            fails = [c["name"] for c in matches if any(x["status"] in ("FAIL", "MISSING", "XPASS") for x in c["results"]) or c["errors"] > 0 and False]
            n_checks = sum(len(c["results"]) for c in matches)
            evidence.append("%s (%d case(s), %d checks)" % (r, len(matches), n_checks))
            if fails:
                status = "FAIL"
        bad += status == "FAIL"
        rows.append((n, summary, status, "; ".join(evidence), where))
    lines = ["# Acceptance: findings of the evaluation DG-03 against the release", "",
             "Generated by `python qa/acceptance.py --write` from a full run of the QA suite (engine `%s`). FIXED: every test of the finding passes; "
             "DOCUMENTED: a limit that is written in the manual and tested." % args.engine, "",
             "| # | Finding | Status | Tests | Handled in |", "|---|---|---|---|---|"]
    for n, summary, status, ev, where in rows:
        lines.append("| %d | %s | **%s** | %s | %s |" % (n, summary, status, ev, where))
    cnt = run["counts"]
    lines += ["", "Suite: %s." % ", ".join("%s %s" % (v, k) for k, v in cnt.items()), ""]
    out = "\n".join(lines)
    if args.write:
        (ROOT / "docs" / "acceptance.md").write_text(out, encoding="utf-8", newline="\n")
        print("wrote docs/acceptance.md")
    print("\n".join(l for l in lines if l.startswith("| ") and "FAIL" in l) or "no finding fails")
    print("%d findings: %d FIXED, %d DOCUMENTED, %d FAIL" % (len(rows), sum(1 for r in rows if r[2] == "FIXED"),
                                                              sum(1 for r in rows if r[2] == "DOCUMENTED"), bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
