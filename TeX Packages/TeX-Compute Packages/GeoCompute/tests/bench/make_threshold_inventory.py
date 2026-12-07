#!/usr/bin/env python3
"""Generate docs/thresholds.md: every numeric threshold of fastgeo.sty, with the quantity compared, its dimension,
the smallest object size for which an *absolute* threshold would misfire, and what phase 3 did about it.

  python bench/make_threshold_inventory.py            # rewrites docs/thresholds.md

The list of sites is extracted from fastgeo.sty (regex 1e-N or eps_fp on a non-comment line); the classification per
function is the table CLASS below (made by hand while reading the code).  A site whose function is missing from the
table is reported as UNCLASSIFIED and the script exits with an error, so the inventory cannot silently go stale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# function -> (quantity compared, dimension, status, remark).  dimension: 1 = length, 2 = length^2, 4 = length^4,
# 0 = dimensionless (angle, ratio, count), "d" = display only (affects how a number is printed, not its value)
FIXED3 = "fixed in phase 3"
FIXED12 = "fixed in phase 1/2"
KEEP = "kept"
OPEN = "open"
CLASS = {
    r"\__fastgeo_store_triangle_fp:nnnnnn": ("area vs largest side squared; perimeter > 0", 2, FIXED3, "(a) relative to max(a,b,c)^2"),
    r"\__fastgeo_issue:nnn": ("constant eps = 1e-12 (used by guard_nonzero)", 1, KEEP, "definition only"),
    r"\__fastgeo_guard_nonzero:nn": ("argument vs eps", 1, OPEN, "still used for: line coefficients a=b=0, radical axis of concentric circles, ratio = 1, equal sides (Apollonius); the 'two points coincide' and 'three points collinear' uses were replaced by relative tests"),
    r"\__fastgeo_cf_rational:nn": ("|x - p/q| < 1e-8 (format=surd; format=frac sets 1e-12 relative, phase 8), remainder < 1e-10", "d", KEEP, "continued fraction used to print fractions; 1e-8 kept for surd because documents type 8-digit values (3.0882353 for 105/34); tightening it changed vmo_2021 (phase 8, reverted)"),
    r"\__fastgeo_solve_circle_power:": ("power < -1e-12 (r^2 + |PO|^2): no tangent from an inside point", 2, FIXED3, "written in phase 9, relative to the squares in the expression"),
    r"\__fastgeo_solve_pole_point:": ("|distance centre-line| <= 1e-12 (sum of the terms): pole at infinity", 1, FIXED3, "written in phase 9, relative to the terms of the sum"),
    r"\__fastgeo_q_try:n": ("fractional part of d x within 1e-8 of a table entry; then |d x - a - b sqrt(n)| < 5e-12 max(1, |d x|)", "d", KEEP, "display only; the second test is the real one, relative"),
    r"\__fastgeo_format_number:nnnN": ("|value| < 1e-11 printed as 0", "d", KEEP, "display only; the number printed as '0' has size < 1e-11"),
    r"\__fastgeo_eq_append_term:nnN": ("|coefficient| < 1e-10 omitted from an equation text", "d", KEEP, "display only"),
    r"\__fastgeo_normalize_quad:nnnn": ("which coefficient is divided out; rationalisation of coefficients", 1, FIXED3, "(a) the divisor test is relative to max(|a|,|b|,|c|); coefficients below 1e-3 are no longer rounded as rationals"),
    r"\__fastgeo_fmt_shifted_var:nnN": ("coefficient < 1e-10 omitted", "d", KEEP, "display only"),
    r"\__fastgeo_fmt_sq_term:nnN": ("coefficient < 1e-10 omitted", "d", KEEP, "display only"),
    r"\__fastgeo_format_line_twod_canonical:nnnnN": ("a, b > 1e-10 (which form to print)", "d", KEEP, "display only"),
    r"\__fastgeo_format_line_threed_canonical:nnnnnnN": ("a, b, c > 1e-10 (which form to print)", "d", KEEP, "display only"),
    r"\__fastgeo_cramer_twod:nnnnnnNN": ("|det| <= 1e-12 (|a11 a22| + |a12 a21|)", 2, FIXED12, "relative since phase 1"),
    r"\__fastgeo_cramer_threed_rowc:nnnn": ("|det| <= 1e-12 |u||v||w|", 4, FIXED12, "relative since phase 1"),
    r"\__fastgeo_circ_inter_cc:nnn": ("distance between centres < 1e-12 (concentric); discriminant < 1e-8", 1, OPEN, "scale family 4 passes down to size 1e-9; concentric test still absolute"),
    r"\__fastgeo_circ_inter_lc:nnn": ("discriminant < 1e-8", 2, OPEN, "scale family 4 passes down to size 1e-9"),
    r"\__fastgeo_pt_execute:": ("barycentre weight sums (relative since phase 2), skew lines (1e-6 on squared distance), 1e-12 on t", 2, OPEN, "type=barycenter sum is relative; the skew-line test (squared distance 1e-6) and two lesser sites remain absolute"),
    r"\__fastgeo_compute_derived_triangle:": ("sum of weights < 1e-7", 2, FIXED3, "(a) relative to a^2+b^2+c^2 (3 sites)"),
    r"\GeoTriangle": ("derived-object tests: squared distance, distances, side differences, weights", 1, FIXED3, "(a) relative to the largest side (9 sites)"),
    r"\__fastgeo_ln_from_two_pts:nn": ("determinant < 1e-12", 2, OPEN, "size 1e-6"),
    r"\__fastgeo_ln_secant_execute:": ("distance point-centre < 1e-12", 1, OPEN, "size 1e-12: no practical risk"),
    r"\__fastgeo_ln_common_tangent_execute:": ("distance < 1e-12; |r1-r2| vs d + 1e-9", 1, OPEN, "the +1e-9 is an absolute length"),
    r"\__fastgeo_ln_chord_of_length_execute:": ("distance < 1e-12", 1, OPEN, "size 1e-12"),
    r"\__fastgeo_ln_butterfly_chord_execute:": ("distance < 1e-12", 1, OPEN, "size 1e-12"),
    r"\GeoLine": ("tangent to a circle: 1e-6 max(1, r); intercepts: |b|,|a| < 1e-12", 1, OPEN, "the 1e-6 max(1, r) in the tangent construction mixes an absolute and a relative term"),
    r"\GeoPlane": ("parallel lines |u x v|^2; plane coefficients for intercepts", 4, FIXED3, "(a) relative to |u|^2|v|^2 and to the normal"),
    r"\__fastgeo_solve_simson_line:": ("squared distance < threshold", 2, OPEN, ""),
    r"\__fastgeo_solve_trilinear_polar:": ("|v-w|, |w-u| > 1e-6 (trilinear coordinates)", 0, OPEN, "trilinear coordinates are ratios; absolute 1e-6 on their differences"),
    r"\__fastgeo_solve_lemoine_axis:": ("determinant < 1e-12", 2, OPEN, "size 1e-6"),
    r"\__fastgeo_solve_newton_line:": ("determinant < 1e-12 (2 sites)", 2, OPEN, "size 1e-6"),
    r"\__fastgeo_solve_droz_farny_line:": ("coefficients > 1e-10 (4 sites), determinant < 1e-12", 2, OPEN, "size 1e-5"),
    r"\__fastgeo_solve_orthopole_point:": ("determinant < 1e-12", 2, OPEN, "size 1e-6"),
    r"\__fastgeo_solve_miquel_point:": ("|c|, determinant < 1e-12", 2, OPEN, "size 1e-6"),
    r"\__fastgeo_solve_mixtilinear_circle:": ("distance centre-circumcentre > 1e-9", 1, FIXED3, "relative to R"),
    r"\__fastgeo_solve_harmonic_point:": ("|2t - 1| < 1e-12", 0, KEEP, "dimensionless parameter"),
    r"\__fastgeo_solve_desargues_axis:": ("squared distance X-Y < 1e-12", 2, OPEN, "size 1e-6"),
    r"\__fastgeo_solve_pascal_line:": ("squared distance < 1e-12", 2, OPEN, "size 1e-6"),
    r"\__fastgeo_calc_homothety_center:nnnNN": ("|k - 1| style test < 1e-11", 0, KEEP, "ratio of radii"),
    r"\__fastgeo_solve_monge_line:": ("squared distance < 1e-12", 2, OPEN, "size 1e-6"),
    r"\__fastgeo_solve_glide_reflection_pt:": ("norm of the axis direction < 1e-12 (2 sites)", 1, OPEN, "size 1e-12"),
    r"\__fastgeo_solve_spiral_center_pt:": ("determinant < 1e-12", 0, KEEP, "1 - k cos / k sin of a user-given ratio and angle"),
    r"\__fastgeo_solve_divide_segment_pt:": ("|1 - w| < 1e-11", 0, KEEP, "dimensionless ratio"),
    r"\__fastgeo_calc_radical_center:nnnNNN": ("determinant < 1e-11", 2, OPEN, "size 3e-6"),
    r"\__fastgeo_solve_radical_center_sv:": ("determinant > 1e-12", 2, OPEN, "size 1e-6"),
    r"\__fastgeo_solve_barycentric_pt:": ("|sum| <= 1e-12 (|u|+|v|+|w|)", 0, FIXED12, "relative since phase 2"),
    r"\__fastgeo_solve_trilinear_pt:": ("|sum| <= 1e-12 (|u|+|v|+|w|)", 0, FIXED12, "relative since phase 2"),
    r"\__fastgeo_solve_barycentric_coords_sv:": ("area-type determinant < 1e-12", 2, OPEN, "size 1e-6"),
    r"\__fastgeo_solve_inversion_point:": ("squared distance point-centre vs power", 2, FIXED3, "(b) relative to the power r^2"),
    r"\__fastgeo_solve_inversion_line:": ("distance centre-line vs radius", 1, FIXED3, "relative to the radius"),
    r"\__fastgeo_solve_inversion_circle:": ("power of the centre vs inversion power", 2, FIXED3, "relative to the power"),
    r"\__fastgeo_solve_spiral_center:": ("norm < 1e-14", 1, OPEN, "size 1e-14"),
    r"\__fastgeo_guard_distinct:nnnn": ("distance of two points vs |A| + |B|", 1, FIXED3, "(a) relative; new helper"),
    r"\__fastgeo_is_zero:nnn": ("the shared relative zero test itself", 1, FIXED3, "definition only"),
    r"\__fastgeo_tri_pt_bary:nnnn": ("sum of barycentric weights < 1e-7", 0, FIXED3, "relative to |w1|+|w2|+|w3| (this is what broke the incentre at size 1e-9)"),
    r"\__fastgeo_if_concyclic": ("sum of weights; |OD^2 - R^2|", 4, FIXED3, "(b) relative"),
    r"\__fastgeo_if_tangent": ("|d - (r1 + r2)| <= tol (r1 + r2)", 1, FIXED3, "(a) the absolute '+ 1' term was removed"),
    r"\__fastgeo_solve_circle_ppc:": ("coefficients of the quadratic in the centre position (relative)", 0, "written in phase 4", "new algorithm, all tests relative"),
    r"\__fastgeo_solve_circle_ppl:": ("parallel test of AB and the line; line through A and B (relative)", 0, "written in phase 4", "relative; the non-parallel branch is unchanged"),
    r"\GeoIfCollinear": ("sin of the angle <= tol", 0, FIXED12, "tolerance now configurable (tol)"),
    r"\GeoIfConcyclic": ("sum of weights; |OD^2 - R^2|", 4, FIXED3, "(b) relative"),
    r"\GeoIfConcurrent": ("normalised coefficients, distance vs scale", 1, FIXED3, "rewritten; relative to the lengths of the configuration"),
    r"\GeoIfParallel": ("sin of the angle <= tol", 0, FIXED12, "tolerance configurable"),
    r"\GeoIfPerpendicular": ("cos of the angle <= tol", 0, FIXED12, "tolerance configurable"),
    r"\GeoIfTangent": ("|d - (r1 + r2)| <= tol (r1 + r2)", 1, FIXED3, "(a) the absolute '+ 1' term was removed"),
    r"\__fastgeo_fmt_conic_sq_term:nnN": ("coefficient < 1e-10 omitted", "d", KEEP, "display only"),
    r"\__fastgeo_fmt_conic_lin_term:nnN": ("coefficient < 1e-10 omitted", "d", KEEP, "display only"),
    r"\GeoConic": ("discriminant B^2 - 4AC against 1e-9; |w|, |A|, |C| < 1e-9", 2, FIXED3, "(c) the discriminant is compared with B^2 + 4|AC|; the remaining |A|,|C|,|w| tests are absolute"),
    r"\GeoSector": ("span - 360 < 1e-7 degrees", 0, KEEP, "angle"),
    r"\GeoMarkRightAngle": ("length > 1e-12", 1, KEEP, "drawing: size 1e-12"),
    r"\GeoMarkEqualSegments": ("length > 1e-12", 1, KEEP, "drawing"),
    r"\GeoDrawLine": ("length > 1e-12", 1, KEEP, "drawing"),
    r"\GeoAutoLabel": ("label placement: +1e-6, > 1e-9, > 1e-6, < 1e-5", 1, KEEP, "layout heuristics in TeX units"),
    r"\__fastgeo_cmd_circumcenter:nnnnn": ("|det| <= 1e-12 * 2|AB||AC|", 2, FIXED12, "relative since phase 1"),
    r"\__fastgeo_cmd_bisector:nnnnn": ("norm < 1e-12", 1, OPEN, "size 1e-12"),
    r"\__fastgeo_cmd_bisector_ex:nnnnn": ("norm < 1e-12", 1, OPEN, "size 1e-12"),
    r"\__fastgeo_cmd_incenter_contacts:nnnnnnnn": ("side lengths and their sum < 1e-12", 1, OPEN, "size 1e-12"),
    r"\__fastgeo_apply_semantic_filter:NNNN": ("value <= 1e-9", 1, OPEN, "filter keeps points within 1e-9 of the target: an absolute length"),
    r"\__fastgeo_cmd_bitangents_execute:": ("distance < 1e-12, + 1e-9 absolute", 1, OPEN, "absolute length 1e-9 added to the distance"),
    r"\__fastgeo_calc_angle:": ("arm length < 1e-12", 1, OPEN, "size 1e-12"),
    r"\__fastgeo_assert_dispatch:nnn": ("default tol = 1e-7 of \\GeoAssert", 0, KEEP, "user-visible key"),
    r"\__fastgeo_assert_collinear_exec:": ("vector length < 1e-12", 1, OPEN, "size 1e-12"),
    r"\__fastgeo_assert_concyclic_exec:": ("weight sum < 1e-12", 4, OPEN, "size 1e-3: the assertion version of \\GeoIfConcyclic, not converted"),
    r"\__fastgeo_assert_concurrent_exec:": ("determinant 1e-9, norms 1e-12", 2, OPEN, "assertion version of \\GeoIfConcurrent, not converted"),
    r"\__fastgeo_assert_orthogonal_exec:": ("norm product < 1e-12", 2, OPEN, "size 1e-6"),
    r"\__fastgeo_assert_tangent_exec:": ("distance < 1e-12", 1, OPEN, "size 1e-12"),
    r"\GeoOptimize": ("default tol = 1e-7 of the optimiser", 0, KEEP, "user-visible key"),
}

RISK = {1: "size ~ threshold", 2: "size ~ sqrt(threshold)", 4: "size ~ threshold^(1/4)"}


def sites():
    """(line, function, text) for every threshold; a function generated by tools/split_functions.py is reported under
    the function it was cut from (the comment `% (split from \f)` above its definition names it)."""
    pat_fn = re.compile(r"\\(?:cs_new\w*:Npn|NewDocumentCommand|NewExpandableDocumentCommand|prg_new\w*:Npnn|ProvideDocumentCommand)\s*(\\\S+)")
    pat_from = re.compile(r"% \(split (?:run )?from (\\\S+)\)")
    lines = (ROOT / "fastgeo.sty").read_text(encoding="utf-8").splitlines()
    parent = {}
    for i, line in enumerate(lines):
        m = pat_fn.match(line)
        if m and i > 0:
            f = pat_from.match(lines[i - 1])
            if f:
                parent[m.group(1)] = f.group(1)
    out = []
    fn = None
    for i, line in enumerate(lines, 1):
        m = pat_fn.match(line)
        if m:
            fn = m.group(1)
        if re.search(r"1e-\d+|0\.0000001|eps_fp", line) and not line.lstrip().startswith("%"):
            root = fn
            if "cf_tol_fp" in line:       # the default of the tolerance, set at file level
                root = r"\__fastgeo_cf_rational:nn"
            while root in parent:
                root = parent[root]
            out.append((i, root, line.strip()))
    return out


def main():
    rows = sites()
    missing = sorted({fn for _, fn, _ in rows if fn not in CLASS})
    if missing:
        print("UNCLASSIFIED functions:", *missing, sep="\n  ")
        sys.exit(1)
    counts = {}
    for _, fn, _ in rows:
        st = CLASS[fn][2]
        counts[st] = counts.get(st, 0) + 1
    lines = [
        "# Numeric thresholds of fastgeo.sty",
        "",
        "GENERATED by `python bench/make_threshold_inventory.py` (phase 3, task 3.1); do not edit by hand.",
        "",
        f"{len(rows)} sites (lines of `fastgeo.sty` that contain a literal `1e-N`, `0.0000001` or `\\c__fastgeo_eps_fp`).",
        "Dimension: `1` length, `2` length^2 (area, determinant of two direction vectors), `4` length^4, `0` dimensionless "
        "(angle, ratio), `d` display only.",
        "An *absolute* threshold t on a quantity of dimension k misfires for objects smaller than about t^(1/k) "
        "(1e-12 on a length: size 1e-12, harmless; 1e-12 on an area: size 1e-6; 1e-12 on a length^4: size 1e-3).",
        "",
        "Status counts: " + ", ".join(f"{k}: {v}" for k, v in sorted(counts.items())) + ".",
        "",
        "Fix classes used: (a) compare with a product of lengths of the data, (b) compare with the square of the largest length, "
        "(c) dimensionless: keep.",
        "",
        "| line | function | site | quantity | dim | status | remark |",
        "|---:|---|---|---|:-:|---|---|",
    ]
    for i, fn, text in rows:
        q, dim, st, rem = CLASS[fn]
        text = text.replace("|", "\\|")[:70]
        lines.append(f"| {i} | `{fn}` | `{text}` | {q} | {dim} | {st} | {rem} |")
    out = ROOT / "docs" / "thresholds.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {out} ({len(rows)} sites)", counts)


if __name__ == "__main__":
    main()
