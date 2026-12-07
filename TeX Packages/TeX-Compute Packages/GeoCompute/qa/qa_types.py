"""Data model of the fastgeo QA harness."""
from __future__ import annotations
import dataclasses
from typing import Optional


@dataclasses.dataclass
class Check:
    key: str                       # value name printed by the case, or "@errors" / "@warnings"
    exp: object = 0.0              # float, "nan", or int for log-level checks
    rel: float = 1e-9              # relative tolerance
    abs: float = 1e-12             # absolute tolerance
    xfail: Optional[str] = None    # known-issue reference (e.g. "DG03#21: ...") -> failure is expected
    op: str = "eq"                 # for "@..." checks: eq | ge | le
    exact: bool = False            # compare the printed string exactly (e.g. "0" versus "-0")


@dataclasses.dataclass
class Case:
    name: str                      # unique id, e.g. "correctness/c01_triangle"
    tex: str                       # path relative to ROOT
    checks: list
    group: str = ""
    passes: int = 1                # number of pdflatex passes
    timeout: int = 300
    slow: bool = False             # skipped unless `qa.py run --slow` (takes about a minute or more)
    files: tuple = ()              # further files of the repository (relative paths) copied next to the document
