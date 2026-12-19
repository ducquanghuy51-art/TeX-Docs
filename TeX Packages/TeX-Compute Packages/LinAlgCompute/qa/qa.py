"""Run the LPCompute Phase 1 through 4 checks on all supported TeX engines."""

import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "phase1": (
        "RESULT=11/4; 1; 10; 40",
        "GRAB=11/4; RAW=11/4",
        "MUL={3}{10}",
        "POW={27}{8}",
        "QR={{-1}{1}}{{0}{1}}{2}",
        "BIG=1" + "0" * 50,
        "BIGMUL=9999999800000001",
        "ZERO-DENOMINATOR=rejected",
        "BRACED",
        "UNBRACED",
        "CHEM=2,3,12",
        "POINTS=2",
        "PENDING=pending",
        "UNCOMMITTED=",
        "SOLVED=solved,1,2",
        "ATOMIC=7,3,2",
    ),
    "phase2": (
        "T06a=unique,1,2,2,2",
        "T06b=none,2,infinite,-1",
        "T07a=1,0,1,infinite",
        "T07b=1,0,1",
        "T07c=-1,1,infinite",
        r"T07d=-\sqrt {2},none,0",
        "T07e=infinite,none,none,infinite",
        "T07f=none,0,infinite",
        "T08a=true,4,13,20",
        "T08b=true,1,(-1;0),2",
        "T08c=false,0,false",
        "T09a=attained,200,(2;4),0",
        "T09b=unattained,3,,attained,1",
        "T09c=attained,(1;1),2,unbounded",
        "T09d=3,3,infeasible,infeasible",
        "T10=0,infeasible,2,(1;1),(1;0)",
        "T11a=3,-1,8,3/2,118",
        "T11b=1,0,3,-2,3/2",
        "T11c=2,5,2,5,7,7",
        "Package lpcompute Warning: matrix-singular:",
        "Package lpcompute Warning: cramer-not-applicable:",
    ),
    "phase3": (
        "RAW=1/2",
        "FE=4,3,2",
        "AL=1,3,2,3",
        "T13-LOCAL=1/2",
        "T13-OUTER=outer",
        "T13-PENDING=",
        "T13-AFTER-ERROR=outer",
        "T13-SOLVED=7",
        "T15-AUTO=1",
        "T16-RETRY=2,1,2",
        "T14-T16-PRODUCED",
        "Package lpcompute Warning: unsolved-object:",
        "Package lpcompute Warning: invalid-property:",
        "Package lpcompute Warning: casio-unsupported-size:",
        "Package lpcompute Warning: chem-ambiguous-balance:",
    ),
    "phase4": (
        "T17-MAPPING=consistent",
        "T17-DIAGNOSTICS=DONE",
        "T18-PRESET=beamer-slide",
        "T18-STYLE=band,red,dashed",
        "T18-SCOPE=6cm",
        "T19-LARGE=5000,8000",
        "T20-COUNT=17",
        "T20-BOUNDARY=5",
        "T20-INTERIOR=4",
        "T20-COUNT-OUTER=5",
        "T20-CROPPED=17",
        "Package lpcompute Warning: tikz-invalid-context:",
        "Package lpcompute Warning: tikz-conflicting-window:",
        "Package lpcompute Warning: duplicate-id:",
        "Package lpcompute Warning: missing-required-key:",
    ),
    "visual-phase1": (
        "VISUAL-ANCHOR=aligned",
        "VISUAL-CORNER=1",
        "VISUAL-VIEWPORT-EDGE=2",
        "VISUAL-OUTSIDE=0",
    ),
    "visual-phase2": (
        "VISUAL-P2-ANCHORS=aligned",
        "VISUAL-P2-MINIPAGE=fits",
        "VISUAL-P2-MULTICOLS=fits",
        "VISUAL-P2-LABELS=measured",
        "VISUAL-P2-BOXES=disjoint",
    ),
    "visual-phase3": (
        "VISUAL-P3-SOLVER=31,(4;3),unattained,4",
        "VISUAL-P3-AFTER-THEMES=31,(4;3),unattained,4",
        "VISUAL-P3-FACE-P=point,closed,closed",
        "VISUAL-P3-FACE-T=segment,closed,open",
        "VISUAL-P3-FACE-J=ray,open,closed",
    ),
    "visual-phase3-beamer": ("VISUAL-P3-OVERLAY=3",),
    "visual-phase3-cornell": ("VISUAL-P3-CORNELL-COMPILED",),
    "phase4-beamer": ("T20-BEAMER=3",),
    "mwe-linear-programming": ("T21-LP=13,200,20",),
    "mwe-system": ("T21-HE=1,2,none,infinite",),
    "mwe-matrix": ("T21-MAT=2,5,6,9,3/2,-2",),
}


def run(engine, phase, directory, env):
    result = subprocess.run(
        [engine, "-interaction=nonstopmode", "-halt-on-error",
         f"-output-directory={directory}", f"qa/{phase}.tex"],
        cwd=ROOT, env=env, capture_output=True, text=True,
        encoding="utf-8", errors="replace", timeout=300,  # phase2 alone takes over 60 s (big-integer arithmetic)
    )
    lines = set(result.stdout.splitlines())
    missing = [
        check for check in EXPECTED[phase]
        if (
            not any(line.startswith(check) for line in lines)
            if check.startswith("Package lpcompute Warning:")
            else check not in lines
        )
    ]
    visual_overflow = phase in {"visual-phase2", "visual-phase3"} and (
        "Overfull \\hbox" in result.stdout or "Overfull \\vbox" in result.stdout
    )
    if result.returncode or missing or visual_overflow or "Missing character:" in result.stdout:
        raise SystemExit(
            f"{engine} / {phase}: exit {result.returncode}, missing {missing}\n"
            f"{result.stdout}\n{result.stderr}"
        )
    print(f"{engine}: {phase} checks passed")


def main():
    subprocess.run([sys.executable, str(ROOT / "qa" / "lint_dag.py")], check=True)
    with tempfile.TemporaryDirectory(prefix="lpcompute-qa-") as directory:
        cache = Path(directory) / "texmf-cache"
        cache.mkdir()
        env = os.environ.copy()
        env.setdefault("TEXMFCACHE", str(cache))
        env.setdefault("TEXMFVAR", str(cache))
        tex_dirs = os.pathsep.join([str(ROOT), str(ROOT / "src") + "//", str(ROOT / "drivers") + "//"])
        env["TEXINPUTS"] = tex_dirs + os.pathsep + env.get("TEXINPUTS", "")
        for engine in ("pdflatex", "xelatex", "lualatex"):
            for phase in EXPECTED:
                run(engine, phase, directory, env)


if __name__ == "__main__":
    main()

