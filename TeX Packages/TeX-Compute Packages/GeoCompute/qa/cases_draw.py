"""QA cases of the drawing layer fastgeo-draw.sty (plan PLAN-FRONTEND-01, phase 2)."""
from __future__ import annotations
from qa_types import Case, Check
from cases_correctness import num, flag

FILES = ("drivers/fastgeo-draw.sty",)


def _case(name, checks):
    return Case("draw/" + name, "tests/draw/%s.tex" % name, checks, "draw", files=FILES)


def cases():
    out = []
    for n in ("d00a_load_draw_only", "d00b_load_fastgeo_first", "d00c_load_draw_first", "d00d_load_tikz_after"):
        out.append(_case(n, [flag("loaded", 1), Check("@errors", 0, op="eq"), Check("@warnings", 0, op="eq")]))
    out.append(_case("d01_geofigure", [
        flag("tol_before", 0), flag("tol_inside", 1), flag("tol_after", 0),               # the setting does not leak out of the figure
        num("first_Px", 1), num("first_Qx", 4), num("second_Px", 10), num("second_Qx", 40),  # same ids, other coordinates
        Check("after_Px", "nan"), Check("after_Rx", "nan"), num("before_Ax", 0.0, 0.0, 1e-12),  # the scope forgot P, R; A (made before) stays
        flag("done", 1), Check("@errors", 0, op="eq"), Check("@warnings", 0, op="eq")]))
    out.append(_case("d02_theme_define", [
        flag(k, 1) for k in ("one_segment", "one_circle_default", "one_leader_default", "two_segment_parent", "two_circle_own", "two_leader_default",
                             "three_segment_override", "three_circle_grandparent", "three_arc_own", "three_label_cleared", "three_leader_default",
                             "one_still_segment", "style_exists", "style_default_exists", "done")]
        + [flag("style_none_exists", 0), Check("@errors", 0, op="eq"), Check("@warnings", 0, op="eq")]))
    themes = tuple("examples/themes/" + n for n in ("fastgeo-theme-book.sty", "fastgeo-theme-exam.sty", "TEMPLATE-theme.sty"))
    out.append(Case("draw/d06_two_themes", "tests/draw/d06_two_themes.tex",
                    [flag(k, 1) for k in ("theme_book_segment", "theme_exam_segment", "theme_template_circle", "theme_template_leader", "theme_exam_fill", "done")]
                    + [Check("@errors", 0, op="eq"), Check("@warnings", 0, op="eq")], "draw", files=FILES + themes))
    return out
