"""Lean-triangle cases (phase 5, task 5.2)."""
from __future__ import annotations
from qa_types import Case, Check
from cases_correctness import num
from cases_degenerate import nanck

# The point that minimises |PA| + |PB| + |PC| for A = (0,0), B = (4,0), C = (0,3) (Weiszfeld iteration, 20000 steps)
FERMAT = (0.695788534087554, 0.7511761065051551)


def lean_triangle():
    ck = [num("lean_incx", 1.0), num("lean_R", 2.5), num("lean_ra", 6.0, 1e-12, 0),
          nanck("lean_fermat_before"), nanck("lean_Ha_before"),
          # the value itself is checked against the fully built triangle (all_eq_*) and against an oracle (fermat_*)
          Check("lean_fermat_after", FERMAT[0], 1e-9, 0),
          nanck("lean_Ha_after_fermat"),
          num("lean_Ha_after", 36 / 25), num("lean_Ha_y", 48 / 25), num("lean_M", 18 / 25),
          Check("all_eq_fermat", 0.0, 0, 1e-12), Check("all_eq_Ha", 0.0, 0, 1e-12), Check("all_eq_excenter", 0.0, 0, 1e-12),
          Check("fermat_x", FERMAT[0], 1e-9, 0), Check("fermat_y", FERMAT[1], 1e-9, 0),
          Check("req_public", FERMAT[0], 1e-9, 0), Check("req_internal", FERMAT[0], 1e-9, 0),
          nanck("req_Ha"),
          num("arg_Ha", 36 / 25), num("glob_Ha", 36 / 25), num("ow_Ha", 36 / 25),
          num("core_area", 6.0), num("core_R", 2.5), nanck("core_inc_before"), nanck("core_A"),
          num("core_inc_after", 1.0), num("core_Mk", 0.5), nanck("scope_gone"),
          nanck("strict_before"), num("strict_after", 36 / 25),
          Check("@errors", 0, op="eq")]
    return Case("perf/lean_triangle", "tests/perf/lean_triangle.tex", ck, "perf")


def scopes_many():
    ck = [num("inner_before", 69.0), nanck("inner_after"), num("outer_still", 69.0), num("outer_first", 0.0, 0, 0),
          nanck("outer_after_first"), nanck("outer_after_last"), nanck("inner_after2"), num("kept", 1.0),
          num("reused", 7.0), num("before_clear", 129.0),
          nanck("after_clear_c"), nanck("after_clear_keep"), nanck("after_clear_a3"),
          num("recreated", 55.0), nanck("z_after"), Check("@errors", 0, op="eq")]
    return Case("perf/scopes_many", "tests/perf/scopes_many.tex", ck, "perf")


def cases():
    return [lean_triangle(), scopes_many()]
