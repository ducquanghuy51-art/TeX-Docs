"""Aggregates all QA case groups (Phase 0)."""
from __future__ import annotations
import importlib

_GROUPS = ["cases_correctness", "cases_scale", "cases_degenerate", "cases_circles3d", "cases_perf", "cases_mini", "cases_imo", "cases_draw"]


def all_cases():
    out = []
    for g in _GROUPS:
        try:
            mod = importlib.import_module(g)
        except ModuleNotFoundError as e:       # group not written yet
            if e.name == g:
                continue
            raise
        out += mod.cases()
    names = [c.name for c in out]
    assert len(names) == len(set(names)), "duplicate case names"
    return out


def write_scale_files():
    import cases_scale
    cases_scale.write_files()
