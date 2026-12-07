"""QA cases for the IMO examples (phase 6 of fix_example_evaluation_03).

For every year Y in imo_oracle.YEARS: a wrapper document tests/imo/imo_Y_construct.tex inputs
examples/imo_Y_geometry/imo_Y_construction.tex and imo_Y_verify.tex (the same files the example inputs) and prints the coordinates of every
point and the scalars that imo_oracle computes independently.  The assertions of the verify file must say PASS with an error below 1e-9.
SCALARS maps the scalar names of the oracle to the TeX expression that reads them; ASSERTS lists (status macro, error object) pairs.
"""
from __future__ import annotations
from pathlib import Path
from qa_types import Case, Check
import imo_oracle as I

ROOT = Path(__file__).resolve().parent.parent
TEST_DIR = ROOT / "tests" / "imo"

SCALARS = {
    2009: {"RABC": "RABC.value", "RGamma": "RGamma.value", "OP": "OP.value", "OQ": "OQ.value", "powP": "powP.value", "powQ": "powQ.value",
           "AQ_BQ": r"=\GeoValP{dAQ.value}*\GeoValP{dQB.value}", "AP_CP": r"=\GeoValP{dAP.value}*\GeoValP{dCP.value}",
           "KM": "dKM.value", "LM": "dLM.value", "dGl": "dGl.value"},
}
# LaTeX name used in the prose -> name of the object, and the scalars quoted with \approx
NAMES = {2009: {r"\Omega": "wGamma"}, 2011: {"A'": "Ap", "B'": "Bp", "C'": "Cp", "O'": "Op"},
         2013: {r"\omega_1": "w1"},
         2019: {"A_1": "A1", "B_1": "B1", "P_1": "P1", "Q_1": "Q1", "A_2": "A2", "B_2": "B2"}}
PROSE_EXTRA = {}          # year -> numbers that appear after \approx and are not distances or oracle scalars (each with a reason)
ASSERTS = {
    2009: [("stOPOQ", "eOPOQ"), ("stTan", "eTan"), ("stKM", "eKM"), ("stLM", "eLM"), ("stGM", "eGM")],
}

SCALARS[2010] = {"RABC": "RABC.value", "dOX": "dOX.value", "dDB": "dDB.value", "angBAC": "angBAC.value", "angBAF": "angBAF.value", "angCAE": "angCAE.value"}
ASSERTS[2010] = [("stOX", "eOX"), ("stD", "eD"), ("stF", "eF"), ("stDGX", "eDGX"), ("stEIX", "eEIX"), ("stG", "eG")]
SCALARS[2011] = {"RABC": "RABC.value", "ROp": "ROp.value", "dOOp": "dOOp.value", "dOK": "dOK.value", "dOpK": "dOpK.value"}
ASSERTS[2011] = [("stTan", "eTan"), ("stOK", "eOK"), ("stOpK", "eOpK"), ("stOOpK", "eOOpK")]
SCALARS[2012] = {k: k + ".value" for k in ("dJM", "dMS", "dMT", "dAK", "dAL", "dBS", "dAB", "dCT", "dAC")}
ASSERTS[2012] = [("stMid", "eMid"), ("stJ", "eJ"), ("stLMF", "eLMF"), ("stKMG", "eKMG"), ("stFAS", "eFAS"), ("stGAT", "eGAT"), ("stLM", "eLM"), ("stKM", "eKM")]
SCALARS[2013] = {"R1": "R1.value", "R2": "R2.value"}
ASSERTS[2013] = [(a, "e" + a[2:]) for a in ("stXYH", "stXZYH", "stAZW", "stZA", "stZB", "stAH", "stBM", "stCN", "stBX", "stCY")]
SCALARS[2014] = {k: k + ".value" for k in ("dOX", "angPAB", "angBCA", "angCAQ", "angABC")}
SCALARS[2014]["RABC"] = "RABC.value"
ASSERTS[2014] = [(a, "e" + a[2:]) for a in ("stOX", "stP", "stQ", "stPBC", "stQBC")]
SCALARS[2015] = {"ROmega": "ROmega.value", "dAX": "dAX.value", "RBDF": "RBDF.value", "RCGE": "RCGE.value"}
ASSERTS[2015] = [(a, "e" + a[2:]) for a in ("stAOX", "stOm", "stGam", "stBDE", "stDEC", "stK", "stL", "stBDFK", "stCGEL")]
SCALARS[2016] = {k: k + ".value" for k in ("r1", "r2", "r3", "angBAC", "angCAD", "angDAE", "dFA", "dFB", "dSBD", "dSFX", "dSME")}
ASSERTS[2016] = [(a, "e" + a[2:]) for a in ("stCon", "stFAB", "stDAC", "stEAD", "stFBC", "stAMEX", "stAEMX", "stABDE", "stFBCD", "stEFMX")]
SCALARS[2017] = {"RGamma": "RGamma.value", "dKGam": "dKGam.value"}
ASSERTS[2017] = [(a, "e" + a[2:]) for a in ("stTan", "stS", "stOm", "stGam", "stAJK", "stRA")]
SCALARS[2018] = {"RABC": "RABC.value", "dAD": "dAD.value", "dAE": "dAE.value"}
ASSERTS[2018] = [(a, "e" + a[2:]) for a in ("stPar", "stAD", "stFB", "stGC", "stGam", "stD", "stE")]
SCALARS[2019] = {"Romega": "Romega.value", "angPP1C": "angPP1C.value", "angCQ1Q": "angCQ1Q.value", "angA": "angA.value", "angB": "angB.value"}
ASSERTS[2019] = [(a, "e" + a[2:]) for a in ("stCyc", "stPQ", "stPB", "stQA", "stQB", "stPA")]
SCALARS[2020] = {k: k + ".value" for k in ("R1", "R2", "dKA", "angPAD", "angPBA", "angDPA", "angCBP", "angBAP", "angBPC")}
ASSERTS[2020] = [(a, "e" + a[2:]) for a in ("stCon", "stK", "stOA", "stOB")]
SCALARS[2021] = {"ROmega": "ROmega.value", "dTX": "dTX.value", "dYZ": "dYZ.value",
                 "lhs": r"=\GeoValP{dAD.value}+\GeoValP{dDT.value}+\GeoValP{dTX.value}+\GeoValP{dXA.value}",
                 "rhs": r"=\GeoValP{dCD.value}+\GeoValP{dDY.value}+\GeoValP{dYZ.value}+\GeoValP{dZC.value}"}
ASSERTS[2021] = [(a, "e" + a[2:]) for a in ("stOm", "stTX", "stTan", "stXA", "stZC", "stDY", "stDT")]
SCALARS[2022] = {k: k + ".value" for k in ("Romega", "Rcdqs", "angABT", "angTEA", "dTA")}
ASSERTS[2022] = [(a, "e" + a[2:]) for a in ("stPSQR", "stCDQS", "stTBD", "stTCE", "stBCDE")]
SCALARS[2023] = {k: k + ".value" for k in ("romega", "angBAT", "angTAC", "angBAC", "dAB", "dAC")}
ASSERTS[2023] = [(a, "e" + a[2:]) for a in ("stBis", "stOm", "stW", "stDL", "stBDS", "stAE", "stBEL")]
SCALARS[2024] = {"rI": "rI.value", "RABC": "RABC.value", "rO1": "rO1.value", "rO2": "rO2.value", "angKIL": "angKIL.value", "angYPX": "angYPX.value"}
ASSERTS[2024] = [(a, "e" + a[2:]) for a in ("stSup", "stX", "stY", "stTX", "stTY", "stAC", "stBPAX", "stCYAP", "stAIP")]
SCALARS[2025] = {"rBEF": "rBEF.value", "dOt": "dOt.value", "dMN": "dMN.value"}
ASSERTS[2025] = [(a, "e" + a[2:]) for a in ("stTan", "stOm", "stGam", "stP", "stAPE", "stH", "stPar")]
SCALARS[2026] = {k: k + ".value" for k in ("dOM", "dON", "angKBA", "angACL", "angLBK", "angLNC", "angLCK", "angBMK")}
SCALARS[2026]["rAKL"] = "rAKL.value"
ASSERTS[2026] = [("stOMN", "eOMN")]

HEAD = r"""% Generated by qa/cases_imo.py write_wrappers(): do not edit.  Phase 6: the construction of the IMO __Y__ example, checked against qa/imo_oracle.py.
\documentclass{article}
\usepackage{fastgeo}
\input{qa-common}
\makeatletter
\newcommand\St[1]{\expandafter\expandafter\expandafter\St@\csname #1\endcsname\relax}
\def\St@#1#2\relax{\if P#1 1\else 0\fi}
\makeatother
\begin{document}
\GeoSetup{on-error=warning}
\input{imo___Y___construction.tex}
\input{imo___Y___verify.tex}
"""


def wrapper_text(y: int) -> str:
    vals = YEARS_VALUES[y]
    lines = [HEAD.replace("__Y__", str(y))]
    for key in vals:
        if key.endswith("_x") or key.endswith("_y"):
            name, attr = key[:-2], key[-1]
            lines.append(r"\QA{%s}{\GeoVal{%s.%s}}" % (key, name, attr))
        else:
            expr = SCALARS[y].get(key)
            if expr and expr.startswith("="):
                lines.append(r"\QA{%s}{\GeoCalc{%s}}" % (key, expr[1:]))
            elif expr:
                lines.append(r"\QA{%s}{\GeoVal{%s}}" % (key, expr))
    for st, er in ASSERTS[y]:
        lines.append(r"\QA{%s}{\St{%s}} \QA{err_%s}{\GeoVal{%s}}" % (st, st, st, er))
    lines.append(r"\end{document}")
    return "\n".join(lines) + "\n"


YEARS_VALUES = {y: f() for y, f in I.YEARS.items()}


def write_wrappers():
    TEST_DIR.mkdir(parents=True, exist_ok=True)
    for y in I.YEARS:
        (TEST_DIR / f"imo_{y}_construct.tex").write_text(wrapper_text(y), encoding="utf-8", newline="\n")


def cases():
    out = []
    for y, vals in YEARS_VALUES.items():
        ck = []
        for key, v in vals.items():
            if key.endswith(("_x", "_y")) or SCALARS[y].get(key):
                ck.append(Check(key, float(v), 1e-9, 1e-9))
        for st, _ in ASSERTS[y]:
            ck.append(Check(st, 1.0, 0, 0))
            ck.append(Check("err_" + st, 0.0, 0, 1e-9))
        ck += [Check("@errors", 0, op="eq"), Check("@warnings", 0, op="eq")]
        ex_dir = next((ROOT / "examples").glob(f"example-*_imo-{y}-geometry")).name
        files = (f"examples/{ex_dir}/imo_{y}_construction.tex", f"examples/{ex_dir}/imo_{y}_verify.tex")
        out.append(Case(f"imo/imo_{y}_construct", f"tests/imo/imo_{y}_construct.tex", ck, "imo", files=files))
    return out
