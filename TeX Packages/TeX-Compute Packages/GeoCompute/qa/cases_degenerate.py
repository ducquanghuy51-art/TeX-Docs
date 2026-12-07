"""Degenerate / error-handling cases (Phase 0, task 0.4).

Most checks here describe the TARGET behaviour of the improved package (see the improvement plan, phases 1-4)
and therefore start as registered known failures (xfail) that cite the DG-03 issue number.  When a later phase
fixes an issue the corresponding check turns into XPASS, which fails the run until the xfail is removed.
"""
from __future__ import annotations
import math
from qa_types import Case, Check
import oracle as O
from cases_correctness import num, zero, flag, clean

NAN = "nan"


def nanck(key, xfail=None):
    return Check(key, NAN, xfail=xfail)


def circles_ppc(A, B, O0, r0):
    """All circles through A, B tangent to the circle (O0, r0): returns the list of radii (numerical roots)."""
    (ax, ay), (bx, by) = A, B
    mx, my = (ax + bx) / 2, (ay + by) / 2
    h = math.hypot(bx - ax, by - ay) / 2
    nx, ny = -(by - ay) / (2 * h), (bx - ax) / (2 * h)

    def parts(t):
        cx, cy = mx + t * nx, my + t * ny
        r = math.hypot(h, t)
        d = math.hypot(cx - O0[0], cy - O0[1])
        return d, r
    funcs = [lambda t: parts(t)[0] - (parts(t)[1] + r0),            # external tangency
             lambda t: parts(t)[0] - abs(parts(t)[1] - r0)]          # internal tangency
    radii = []
    N = 400000
    lo = -200.0
    step = 400.0 / N
    for f in funcs:
        prev_t, prev_v = lo, f(lo)
        for i in range(1, N + 1):
            t = lo + i * step
            v = f(t)
            if prev_v == 0.0 or prev_v * v < 0:
                a, b = prev_t, t
                for _ in range(80):
                    m = (a + b) / 2
                    if f(a) * f(m) <= 0:
                        b = m
                    else:
                        a = m
                tt = (a + b) / 2
                if abs(f(tt)) < 1e-9:           # a genuine root, not a sign change at a kink
                    radii.append(parts(tt)[1])
            prev_t, prev_v = t, v
    # remove duplicates
    out = []
    for r in sorted(radii):
        if not out or abs(r - out[-1]) > 1e-9:
            out.append(r)
    return out


def d01():
    # fixed in phase 2 (DG03#21): parallel lines have no intersection, the result is undefined
    ck = [nanck("par_x"), nanck("par_y"), Check("@warnings", 1, op="ge"), num("ctl_x", 1.5), num("ctl_y", 1.5)]
    return Case("degenerate/d01_parallel_intersection", "tests/degenerate/d01_parallel_intersection.tex", ck, "degenerate")


def d02():
    # fixed in phase 2 (DG03#25): weights summing to 0 give no barycentre, and no hard LaTeX error
    ck = [nanck("zw_x"), nanck("zw_y"), Check("@errors", 0, op="eq"), Check("@warnings", 1, op="ge")]
    return Case("degenerate/d02_barycenter_zero_weights", "tests/degenerate/d02_barycenter_zero_weights.tex", ck, "degenerate")


def d03():
    # fixed in phase 2 (DG03#27): skew lines have no intersection point
    ck = [nanck("skew_x"), nanck("skew_y"), nanck("skew_z"), Check("@warnings", 1, op="ge")]
    return Case("degenerate/d03_skew_lines", "tests/degenerate/d03_skew_lines.tex", ck, "degenerate")


def d04():
    # phase 2 (DG03#20): wrong kinds of argument are rejected; phase 4 (task 4.4): four lines are accepted
    ck = [Check("newton_pts_res1", 0.0, 0, 1e-12), Check("newton_pts_res2", 0.0, 0, 1e-12),
          Check("newton_lines_res1", 0.0, 0, 1e-12), Check("newton_lines_res2", 0.0, 0, 1e-12),
          Check("newton_lines_ux", 1.0, 1e-12, 0),
          nanck("newton_mixed_a"), nanck("newton_mixed2_a"), nanck("newton_parallel_a"),
          Check("@warnings", 3, op="ge"), Check("@errors", 0, op="eq")]
    return Case("degenerate/d04_newton_wrong_type", "tests/degenerate/d04_newton_wrong_type.tex", ck, "degenerate")


def d05():
    # fixed in phase 2 (DG03#6): a missing object or attribute is undefined, not 0
    ck = [nanck("missing_object"), nanck("missing_attribute"), num("existing", 3.0)]
    return Case("degenerate/d05_undefined_object", "tests/degenerate/d05_undefined_object.tex", ck, "degenerate")


def d06():
    # fixed in phase 2: a malformed coordinate list is one clear warning (it used to be a chain of 4 TeX errors)
    ck = [Check("@errors", 0, op="eq"), Check("@warnings", 1, op="ge"), flag("after_bad_point", 1)]
    return Case("degenerate/d06_empty_coordinate", "tests/degenerate/d06_empty_coordinate.tex", ck, "degenerate")


def d07():
    # fixed in phase 4 (task 4.3, DG03#17): `\clist_if_empty:NT A B' with two groups ignored through=
    why = None
    ck = []
    for nm, v in {"S12x": -5.0, "S12y": 0.0, "S23x": 11.0, "S23y": -8.0, "S31x": -1.0, "S31y": -2.0}.items():
        ck.append(num(f"monge_through_{nm}", v, 1e-9, 1e-10, why))
    ck += [num("monge_in_S12x", -5.0), num("monge_in_S12y", 0.0, 0, 1e-10)]
    return Case("degenerate/d07_monge_through", "tests/degenerate/d07_monge_through.tex", ck, "degenerate")


def d08():
    # fixed in phase 4 (task 4.2, DG03#31): a line parallel to the chord has exactly one tangent circle
    ck = [num("ppl_par_cx", 2.0, 1e-12, 0), num("ppl_par_cy", 5 / 6, 1e-12, 0), num("ppl_par_r", 13 / 6, 1e-12, 0),
          num("ppl_v1_cx", 3 - 13 / 6, 1e-12, 0), num("ppl_v1_cy", 2.0, 1e-12, 0), num("ppl_v1_r", 13 / 6, 1e-12, 0),
          num("ppl_v2_cx", -3 + 13 / 6, 1e-12, 0), num("ppl_v2_r", 13 / 6, 1e-12, 0),
          num("ppl_o_cx", 0.0, 0, 1e-12), num("ppl_o_cy", 25 / 8, 1e-12, 0), num("ppl_o_r", 25 / 8, 1e-12, 0),
          num("ppl_o_touch_on_line", 0.0, 0, 1e-12),
          nanck("ppl_par_sol2_r"), nanck("ppl_on_line_r"),
          Check("@errors", 0, op="eq"), Check("@warnings", 2, op="eq")]
    return Case("degenerate/d08_ppl_parallel", "tests/degenerate/d08_ppl_parallel.tex", ck, "degenerate")


def d09():
    # fixed in phase 4 (task 4.1, DG03#33): `atan2' does not exist in l3fp; the construction through the point V
    # also failed for symmetric configurations (V at infinity); replaced by a quadratic equation in the centre position
    ck = []
    rad = {}
    for tag, (A, B, O0, r0) in {"a": ((-1, 0), (1, 0), (0, 5), 1), "b": ((-1, 0), (2, 0), (3, 5), 1),
                                "c": ((-1, 0), (1, 0), (0, 0), 3)}.items():
        radii = circles_ppc(A, B, O0, r0)
        # (c) has two mirror-image solutions with the SAME radius 5/3, which collapse in the radius list
        assert len(radii) == (1 if tag == "c" else 2), (tag, radii)
        rad[tag] = radii
        ck += [num(f"ppc_{tag}_rmin", min(radii), 1e-9, 0), num(f"ppc_{tag}_rmax", max(radii), 1e-9, 0)]
    h = 1.5
    t1, t2 = (math.sqrt(r * r - h * h) for r in (max(rad["b"]), min(rad["b"])))
    ck += [num("ppc_b1_cx", 0.5, 1e-12, 0), num("ppc_b1_cy", t1, 1e-9, 0),
           num("ppc_b2_cx", 0.5, 1e-12, 0), num("ppc_b2_cy", t2, 1e-9, 0),
           num("ppc_d1_cy", 7 / 8, 1e-12, 0), num("ppc_d1_r", 25 / 8, 1e-12, 0),
           num("ppc_d2_cy", 7 / 8, 1e-12, 0), num("ppc_d2_r", 25 / 8, 1e-12, 0),
           nanck("ppc_e_r"), nanck("ppc_f_r"),
           Check("@errors", 0, op="eq"), Check("@warnings", 2, op="eq")]
    return Case("degenerate/d09_ppc", "tests/degenerate/d09_ppc.tex", ck, "degenerate")


def d10():
    # fixed in phase 1 task 1.3 (DG03#35): the message undefined-point is now declared
    ck = [Check("@errors", 0, op="eq"), flag("reached_end", 1)]
    return Case("degenerate/d10_autolabel_undefined_point", "tests/degenerate/d10_autolabel_undefined_point.tex", ck, "degenerate")


def d11():
    # fixed in phase 1 task 1.4 (DG03#5): .d means the diameter only when the object has no attribute d of its own
    ck = [num("plane_d", -3.0), num("circle_d_is_diameter", 5.0), num("circle_diameter", 5.0), num("circle_diam", 5.0),
          num("sphere_d_is_diameter", 3.0)] + clean()
    return Case("degenerate/d11_plane_d_alias", "tests/degenerate/d11_plane_d_alias.tex", ck, "degenerate")


def d12():
    # fixed in phase 1 task 1.5 (DG03#7): \GeoNum evaluates expressions; \GeoCalc is the plain expression form
    ck = [num("geonum_attr", 6.0), num("geonum_expr", 3.0), num("geonum_expr_geoval", 12.0),
          num("geonum_expr_neg_square", 0.25), num("geonum_constant", math.pi), num("geonum_decimal", 3.5),
          num("geonum_alias_d", 5.0), num("geonum_alias_diameter", 5.0), num("geonum_ref_r", 2.5),
          num("geocalc_basic", 3.0), num("geocalc_geoval", 36.0), num("geocalc_neg", 0.25), num("geocalc_sqrt", 4.0)] + clean()
    return Case("degenerate/d12_geonum", "tests/degenerate/d12_geonum.tex", ck, "degenerate")


def d13():
    # fixed in phase 7 (DG03#28): a zero is printed as 0
    ck = [Check(k, "0", exact=True) for k in ("sphere_cx", "sphere_cy", "sphere_cz")]
    return Case("degenerate/d13_negative_zero", "tests/degenerate/d13_negative_zero.tex", ck, "degenerate")


def d14():
    # behaviour documentation: re-defining an id silently overwrites (plan: default stays 'ok', warn on request)
    ck = [num("A_after_redefine", 5.0), Check("@errors", 0, op="eq")]
    return Case("degenerate/d14_redefine_id", "tests/degenerate/d14_redefine_id.tex", ck, "degenerate")


def d15():
    # fixed in phase 2 (DG03#9, #10): objects created inside a scope / before \GeoClearWorkspace are no longer
    # readable afterwards.  (Their TeX memory is still not released: that is phase 5.)
    ck = [num("scope_inside", 9.0), nanck("scope_after_end"), num("scope_outer_kept", 1.0),
          nanck("clear_after"), nanck("clear_after_keep")]
    return Case("degenerate/d15_scope_and_clear", "tests/degenerate/d15_scope_and_clear.tex", ck, "degenerate")


def d16():
    ck = [Check("@errors", 0, op="eq"), Check("@warnings", 2, op="ge"), flag("reached_end", 1)]
    return Case("degenerate/d16_missing_key_message", "tests/degenerate/d16_missing_key_message.tex", ck, "degenerate")


def d17():
    ck = [num("skew_mid_x", 5 / 6), num("skew_mid_y", 5 / 6), num("skew_mid_z", 1 / 3),
          num("int_x", 1.0), num("int_y", 1.0), num("int_z", 1.0), Check("@warnings", 0, op="eq")]
    return Case("degenerate/d17_skew_midpoint_option", "tests/degenerate/d17_skew_midpoint_option.tex", ck, "degenerate")


def d18():
    ck = [num("strict_ok", 3.0), num("strict_alias_d", 5.0), nanck("strict_missing_object"),
          nanck("strict_missing_attribute"), nanck("silent_missing_object"),
          Check("@warnings", 2, op="eq"), Check("@errors", 0, op="eq")]
    return Case("degenerate/d18_valstrict", "tests/degenerate/d18_valstrict.tex", ck, "degenerate")


def d19():
    ck = [nanck("err_mode_missing"), nanck("silent_mode_missing"), nanck("silent_mode_attribute"),
          Check("@errors", 1, op="eq"), Check("@warnings", 0, op="eq")]
    return Case("degenerate/d19_valstrict_error_mode", "tests/degenerate/d19_valstrict_error_mode.tex", ck, "degenerate")


def d20():
    ck = [num("leg_par_x", 0.0, 0, 0), num("leg_par_y", 0.0, 0, 0), num("leg_missing_object", 0.0, 0, 0),
          num("leg_missing_attribute", 0.0, 0, 0), num("leg_scope_after_end", 9.0),
          num("leg_zero_weights_x", 0.0, 0, 0), num("leg_zero_weights_y", 0.0, 0, 0),
          num("leg_skew_x", 5 / 6), num("leg_skew_z", 1 / 3), num("leg_calc", 3.0),
          Check("@errors", 0, op="eq"), Check("@warnings", 3, op="eq")]
    return Case("degenerate/d20_legacy_zero", "tests/degenerate/d20_legacy_zero.tex", ck, "degenerate")


def d21():
    ck = [nanck("X_x"), nanck("M_x"), nanck("M_y"), nanck("K_cx"), nanck("K2_r"),
          flag("ifcol_with_nan", 0), flag("ifpar", 1), flag("ifcol_ok", 1),
          nanck("calc_nan"), nanck("num_nan"), flag("reached_end", 1),
          Check("@errors", 0, op="eq"), Check("@warnings", 3, op="ge")]
    return Case("degenerate/d21_nan_propagation", "tests/degenerate/d21_nan_propagation.tex", ck, "degenerate")


def d22():
    ck = [nanck("monge_pts_S12x"), nanck("monge_pts_S23y"), num("monge_ok_T12x", -5.0),
          Check("@warnings", 3, op="ge"), Check("@errors", 0, op="eq")]
    return Case("degenerate/d22_wrong_type_monge", "tests/degenerate/d22_wrong_type_monge.tex", ck, "degenerate")


def d23():
    ck = [num("default_value", 1.0), num("warn_value", 2.0), Check("@warnings", 1, op="eq"), Check("@errors", 0, op="eq")]
    return Case("degenerate/d23_overwrite_policy", "tests/degenerate/d23_overwrite_policy.tex", ck, "degenerate")


def d31():
    ex = lambda k, s: Check(k, s, exact=True)
    ck = [ex("val_raw", "-0.5"), ex("valp_text", "(-0.5)"), num("valp_square", 0.25), num("valp_sum", 3.5),
          ex("valp_missing", "(nan)"),
          num("g1_x", 1.0), num("g1_y", 1.5), num("g2_x", 1.0), num("g2_y", 1.5),
          num("g3_x", 1.0), num("g3_y", 1.5), num("g4_x", 1.0), num("g4_y", 1.5),
          num("mid_pos_x", 2.0), num("mid_key_x", 2.0), num("mid_opt_x", 2.0), num("mid_opt_y", 1.5),
          num("dist_from_to", 4.0), num("dist_points", 4.0), num("dist_of", 5.0),
          num("res_circle_r", 8 / 3), num("res_dist", 4.0), num("res_point_x", 0.5), num("res_point_y", -2.0),
          ex("nz_val", "0"), ex("nz_calc", "0"), ex("nz_num", "0"),
          ex("nz_print_dec", "0"), ex("nz_print_surd", "0"),
          Check("ax_def_Pu", 0.0, 0, 1e-12), num("ax_def_Qu", 1.0), Check("ax_xyd_Pu", 0.0, 0, 1e-12),
          num("ax_xh_Pu", 1.0), Check("ax_xh_Qu", 0.0, 0, 1e-12), num("ax_xh_Qw", -1.0), num("ax_xh_Rv", 1.0),
          Check("@errors", 0, op="eq"), Check("@warnings", 0, op="eq")]
    return Case("degenerate/d31_api_ergonomics", "tests/degenerate/d31_api_ergonomics.tex", ck, "degenerate")


def d32():
    ck = [nanck("none_x"), nanck("two_x"), num("ok_x", 1.0), num("ok_y", 1.5),
          Check("@warnings", 2, op="ge"), Check("@errors", 0, op="eq")]
    return Case("degenerate/d32_barycentric_missing_weights", "tests/degenerate/d32_barycentric_missing_weights.tex", ck, "degenerate")


def d33():
    z = lambda k: Check(k, 0.0, 0, 1e-10)
    ck = [num("px", 1.2), num("py", 1.6), num("qx", 10 / 3), num("qy", 10 / 3), num("rx", 10 / 7), num("ry", 25 / 14),   # Y = A2B3 /\ A3B2, Z = A1B3 /\ A3B1
          z("res_X"), z("res_Y"), z("res_Z"), z("same_a"), z("same_b"), z("same_c"),
          Check("@errors", 0, op="eq"), Check("@warnings", 0, op="eq")]
    return Case("degenerate/d33_pappus_ordered", "tests/degenerate/d33_pappus_ordered.tex", ck, "degenerate")


def d34():
    ex = lambda k, s: Check(k, s, exact=True)
    ck = [ex("s_golden", r"\frac {1+\sqrt {5}}{2}"), ex("s_3m_sqrt2", r"3-\sqrt {2}"),
          ex("s_2m_sqrt2_over2", r"\frac {2-\sqrt {2}}{2}"), ex("s_3p2sqrt2", r"3+2\sqrt {2}"),
          ex("s_1m_sqrt3_over2", r"\frac {2-\sqrt {3}}{2}"), ex("s_sqrt2_sqrt3", r"\sqrt {3}+\sqrt {2}"),
          ex("s_neg", r"-3+\sqrt {2}"), ex("s_over12", r"\frac {1+\sqrt {2}}{12}"),
          ex("s_sqrt3_m_sqrt2", r"\sqrt {3}-\sqrt {2}"), ex("s_2p5sqrt7", r"2+5\sqrt {7}"),
          ex("s_big_a", r"57-\sqrt {5}"),
          ex("s_rat", r"\frac {355}{113}"), ex("s_2sqrt3", r"2\sqrt {3}"), ex("s_sqrt2_over2", r"\frac {\sqrt {2}}{2}"),
          ex("n_pi", "3.1416"), ex("n_dec7", "0.1235"), ex("n_dec10", "1.2346"), ex("n_e", "2.7183"), ex("n_cbrt2", "1.2599"),
          ex("f_2sqrt3", "3.4641"), ex("f_2m_sqrt2_over2", "0.2929"), ex("f_075", r"\frac {3}{4}"),
          ex("f_third", r"\frac {1}{3}"), ex("f_dec7", "0.1235"), ex("f_pi", "3.1416"), ex("f_neg", r"-\frac {5}{8}"),
          Check("@errors", 0, op="eq"), Check("@warnings", 0, op="eq")]
    return Case("degenerate/d34_surd_forms", "tests/degenerate/d34_surd_forms.tex", ck, "degenerate")


def d35():
    # fixed in phase 9: \GeoAutoClip ignored its [keys] and looped forever without a focus list.  \clip is replaced by a
    # macro that prints its rectangle (QA:clip1 .. clip4, one per call; the last call has no focus list: default +-5, padding 1).
    ck = [Check("clip1", "-1,-1|5,3", exact=True), Check("clip2", "-3,-3|7,5", exact=True),
          Check("clip3", "-0.5,-2|4.5,4", exact=True), Check("clip4", "-6,-6|6,6", exact=True), Check("reached_end", 1.0, 0, 0),
          Check("@errors", 0, op="eq"), Check("@warnings", 0, op="eq")]
    return Case("degenerate/d35_autoclip", "tests/degenerate/d35_autoclip.tex", ck, "degenerate")


def d36():
    # fixed in phase 9: undefined cases that returned a number (tangent length from inside a circle: 0; pole of a line
    # through the centre: inf; centre of a pure translation: the origin) are now nan with one warning each
    ck = [num("tl_outside", 6.0), Check("tl_on_circle", 0.0, 0, 1e-12), nanck("tl_inside"),
          num("pole_x", -4 / 11), num("pole_y", 16 / 11), nanck("pole_centre_x"), nanck("pole_centre_y"),
          num("spiral_x", -12.0), num("spiral_y", 4.0), nanck("translation_x"), nanck("translation_y"),
          Check("@warnings", 3, op="eq"), Check("@errors", 0, op="eq")]
    return Case("degenerate/d36_undefined_geometry", "tests/degenerate/d36_undefined_geometry.tex", ck, "degenerate")


def d37():
    # fixed in phase 9: an object name that contains a macro (R\i in a loop) read as nan since phase 2
    ck = [num("direct", 3.0), num("spaces", -4.0), Check("valp", "(-4)", exact=True), num("num", 3.0), num("calc", -8.0),
          num("edef", 3.0), num("loop1", 3.0), num("loop2", 5.0), num("reached_end", 1.0),
          Check("@errors", 0, op="eq"), Check("@warnings", 0, op="eq")]
    return Case("degenerate/d37_macro_in_name", "tests/degenerate/d37_macro_in_name.tex", ck, "degenerate")


def d38():
    # task 10.3: GeoSetup{compat=2.1} restores legacy-zero, eager triangles and no surd search; compat=2.2 the defaults
    ex = lambda k, v: Check(k, v, exact=True)
    frac = r"\frac {1+\sqrt {5}}{2}"
    ck = [nanck("def_missing"), nanck("def_lean"), ex("def_surd", frac),
          num("old_missing", 0.0), num("old_eager", 2.0), ex("old_surd", "1.618"),
          nanck("new_missing"), nanck("new_lean"), ex("new_surd", frac),
          Check("@errors", 0, op="eq"), Check("@warnings", 0, op="ge")]
    return Case("degenerate/d38_compat_flags", "tests/degenerate/d38_compat_flags.tex", ck, "degenerate")


def d39():
    # task 10.4 (found in phase 5): the Fermat points were wrong.  Expected values: intersection of the lines from two vertices to
    # the apexes of the equilateral triangles built outward (X13) or inward (X14) on the opposite sides (qa/mini_oracle.py style, here
    # computed once with the construction of the definition; the 4 values agree with it to 1e-15)
    t = lambda k, v: Check(k, v, 1e-9, 1e-12)
    ck = [t("f1_x", 0.6957885340875543), t("f1_y", 0.7511761065051552), t("f2_x", 0.9829679425963838), t("f2_y", 3.2280985048938082),
          Check("torricelli_same", 0.0, 0, 1e-12),
          t("h1_x", 5.025282814266242), t("h1_y", 1.0783280854343082), t("h2_x", 5.690874390973932), t("h2_y", -0.44950712473561827),
          Check("@errors", 0, op="eq"), Check("@warnings", 0, op="eq")]
    return Case("degenerate/d39_fermat_points", "tests/degenerate/d39_fermat_points.tex", ck, "degenerate")


def cases():
    return [d48()] + d46() + [d47(), d45_scale(), d44(), d43_scale(), d42(), d41(), d40(), d39(), d38(), d37(), d36(), d35(), d34(),d33(),d32(),d31(),d30(),d29(), d28(), d26(), d25(), d24(), d23(), d22(), d21(), d20(), d19(), d18(), d17(), d16(), d15(), d01(), d02(), d03(), d04(), d05(), d06(), d07(), d08(), d09(), d10(), d11(), d12(), d13(), d14()]


def d24():
    ck = [nanck("bad_r"), nanck("bad_cx"), num("ok_r", math.sqrt(2) / 2), num("ok_cx", 0.5),
          Check("@warnings", 1, op="ge"), Check("@errors", 0, op="eq")]
    return Case("degenerate/d24_circle_through_wrong_type", "tests/degenerate/d24_circle_through_wrong_type.tex", ck, "degenerate")


def d25():
    ck = [nanck("bad_area"), nanck("bad_R"), num("ok_area", 6), num("ok_R", 2.5),
          Check("@warnings", 1, op="ge"), Check("@errors", 0, op="eq")]
    return Case("degenerate/d25_wrong_type_triangle", "tests/degenerate/d25_wrong_type_triangle_desargues.tex", ck, "degenerate")


def d26():
    f = lambda k, v: Check(k, float(v), 0, 0)
    ck = [f("col_default", 0), f("col_tol", 1), f("col_global", 1), f("col_restored", 0),
          f("par_default", 0), f("par_tol", 1),
          f("conc_yes", 1), f("conc_no", 0), f("conc_tol", 1),
          f("conc_coincident_pair", 1), f("conc_parallel", 0), f("conc_identical", 1),
          f("cyc_default", 0), f("cyc_tol", 1),
          f("tan_default", 0), f("tan_tol", 1), f("tan_tiny_far", 0), f("tan_tiny_on", 1),
          Check("@errors", 0, op="eq"), Check("@warnings", 0, op="eq")]
    return Case("degenerate/d26_predicate_tolerance", "tests/degenerate/d26_predicate_tolerance.tex", ck, "degenerate")


def d28():
    ck = [Check("chord_mid_ux", 0.0, 0, 1e-12), Check("chord_mid_uy", 1.0, 1e-12, 0),
          Check("chord_mid_on_line", 0.0, 0, 1e-12),
          Check("chord_def_ux", 1.0, 1e-12, 0), Check("chord_def_uy", 0.0, 0, 1e-12),
          Check("@errors", 0, op="eq"), Check("@warnings", 0, op="eq")]
    return Case("degenerate/d28_chord_midpoint", "tests/degenerate/d28_chord_midpoint.tex", ck, "degenerate")


def d29():
    # feet (2/3,2/3,2/3) and (1,1,0), midpoint (5/6,5/6,1/3), distance sqrt(1/3 + 1/3... ) = |(1/3,1/3,-2/3)| = sqrt(2/3)
    ck = [num("cp_f1x", 2 / 3), num("cp_f1y", 2 / 3), num("cp_f1z", 2 / 3),
          num("cp_f2x", 1.0), num("cp_f2y", 1.0), Check("cp_f2z", 0.0, 0, 1e-12),
          num("cp_mx", 5 / 6), num("cp_my", 5 / 6), num("cp_mz", 1 / 3),
          num("cp_dist", math.sqrt(2 / 3)),
          Check("cp_meet_dist", 0.0, 0, 1e-12), Check("cp_meet_mx", 0.0, 0, 1e-12),
          nanck("cp_par_mx"), Check("@errors", 0, op="eq")]
    return Case("degenerate/d29_common_perpendicular", "tests/degenerate/d29_common_perpendicular.tex", ck, "degenerate")


def d30():
    ck = [num("apo_def_cx", -2.0), num("apo_def_r", 4.0), num("apo_pbpa_cx", -2.0),
          num("apo_papb_cx", 8.0), num("apo_papb_r", 4.0), num("apo_gc_cx", 8.0),
          Check("apo_locus_pa_pb", 0.0, 0, 1e-12),
          Check("@errors", 0, op="eq"), Check("@warnings", 0, op="eq")]
    return Case("degenerate/d30_apollonius_convention", "tests/degenerate/d30_apollonius_convention.tex", ck, "degenerate")


def d40():
    # Phase 1 (EVAL-EXAMPLE-03 N1/N2): every object of an assertion is examined; a wrong count is reported
    ck = [flag("col_3", 1), flag("col_5", 1), flag("col_bad5", 0), flag("col_bad4", 0), flag("col_bad3", 0), flag("col_bad1", 0),
          flag("col_one", 0), flag("col_two", 0),
          flag("cyc_4", 1), flag("cyc_5", 1), flag("cyc_bad5", 0), flag("cyc_bad4", 0), flag("cyc_bad1", 0), flag("cyc_three", 0),
          flag("con_3", 1), flag("con_4", 1), flag("con_bad4", 0), flag("con_bad3", 0), flag("con_bad1", 0), flag("con_two", 0),
          flag("ort_2", 1), flag("ort_three", 0), flag("tan_2", 1), flag("tan_three", 0),
          Check("@errors", 0, op="eq"), Check("@warnings", 6, op="eq")]
    return Case("degenerate/d40_assert_arity", "tests/degenerate/d40_assert_arity.tex", ck, "degenerate")


def d41():
    # Phase 1: compat=2.2 restores the old behaviour (one warning per command with surplus objects), 2.3 is the default
    ck = [flag("def_col", 0), flag("key_ok", 1), flag("key_bad", 0),
          flag("old_col", 1), flag("old_cyc", 1), flag("old_con", 1), flag("old_three", 1), flag("back_col", 0),
          Check("@errors", 0, op="eq"), Check("@warnings", 3, op="eq")]
    return Case("degenerate/d41_assert_compat", "tests/degenerate/d41_assert_compat.tex", ck, "degenerate")


def d42():
    # Phase 2 (EVAL-EXAMPLE-03 B6-B13): the new assertions; errors computed here, independently of the package
    pi = math.pi
    def st(key, ok):
        return flag(key + "_st", 1 if ok else 0)
    def er(key, val):
        return Check(key + "_err", val, 1e-9, 1e-12)
    ck = []
    # parallel
    e = 0.001 / (math.sqrt(5) * math.sqrt(1 + 2.001 ** 2))
    ck += [st("par_yes", 1), er("par_yes", 0), st("par_no", 0), er("par_no", e), st("par_same", 1), er("par_same", 0),
           flag("par_one", 0), flag("par_three", 0)]
    # midpoint
    ab = math.sqrt(20)
    ck += [st("mid_yes", 1), er("mid_yes", 0), st("mid_no", 0), er("mid_no", 0.1 / ab), st("mid_all", 1), er("mid_all", 0),
           st("mid_same", 0), er("mid_same", 1.0), flag("mid_two", 0)]
    # equal distances
    d5 = math.hypot(10, 5.5)
    ck += [st("eqd_yes", 1), er("eqd_yes", 0), st("eqd_no", 0), er("eqd_no", 0.5 / 5.5), st("eqd_three", 1), er("eqd_three", 0),
           st("eqd_third_bad", 0), er("eqd_third_bad", (d5 - 5) / d5), st("eqd_zero", 1), er("eqd_zero", 0),
           flag("eqd_odd", 0), flag("eqd_two", 0)]
    # bisector
    ck += [st("bis_yes", 1), er("bis_yes", 0), st("bis_no", 0), er("bis_no", abs(math.atan(2) - math.atan(0.5)) / pi),
           st("bis_external", 0), er("bis_external", 0.5), flag("bis_zero_st", 0), flag("bis_three", 0)]
    # supplementary
    ck += [st("sup_yes", 1), er("sup_yes", 0), st("sup_no", 0), er("sup_no", 20 / 180), flag("sup_zero_st", 0), flag("sup_five", 0)]
    # power
    ck += [st("pow_yes", 1), er("pow_yes", 0), st("pow_no", 0), er("pow_no", 1 / 6), flag("pow_two", 0),
           st("epw_yes", 1), er("epw_yes", 0), st("epw_no", 0), er("epw_no", 3 / 8), flag("epw_three", 0)]
    # between
    ck += [st("btw_yes", 1), er("btw_yes", 0), st("btw_beyond", 0), er("btw_beyond", 0.25), st("btw_before", 0), er("btw_before", 0.25),
           st("btw_off", 0), er("btw_off", 0.25), st("btw_end", 1), er("btw_end", 0), st("btw_point", 1), er("btw_point", 0),
           st("btw_same_ends", 0), er("btw_same_ends", 1.0), flag("btw_two", 0)]
    ck += [Check("@errors", 0, op="eq"), Check("@warnings", 13, op="eq")]
    return Case("degenerate/d42_assert_more", "tests/degenerate/d42_assert_more.tex", ck, "degenerate")


def d43_scale():
    # Phase 2: the same verdicts at size 1e3, 1 and 1e-3 (no absolute threshold in the new assertions)
    keys = {"par": (1, 0), "mid": (1, 0), "eqd": (1, 0), "bis": (1, 0), "sup": (1, 0), "pow": (1, 0), "epw": (1, 0), "btw": (1, 0)}
    ck = []
    for name in keys:
        for suffix in ("h", "m", "s"):
            ck += [flag("%s_ok%s" % (name, suffix), 1), flag("%s_bad%s" % (name, suffix), 0)]
    ck += [Check("@errors", 0, op="eq"), Check("@warnings", 0, op="eq")]
    return Case("scale/s_assert_more", "tests/scale/s_assert_more.tex", ck, "scale")


def d44():
    # Phase 3 (EVAL-EXAMPLE-03): new constructions; every expected value is computed here, not by the package
    sq = math.sqrt
    z = lambda k: Check(k, 0.0, 0, 1e-9)
    ck = []
    # --- tangents from P = (13, 0) to the circle (0,0,5), by the angle method (independent of the polar formula)
    d, r = 13.0, 5.0
    delta = math.acos(r / d)
    t1 = (r * math.cos(delta), r * math.sin(delta)); t2 = (r * math.cos(-delta), r * math.sin(-delta))
    ck += [num("tp_t1x", t1[0]), num("tp_t1y", t1[1]), num("tp_t2x", t2[0]), num("tp_t2y", t2[1])]
    ck += [z("tp_l1_P"), z("tp_l1_T"), z("tp_l2_P"), z("tp_l2_T"), num("tp_l1_O", 5.0)]
    ck += [num("tp_on1x", 5.0), z("tp_on1y"), num("tp_on2x", 5.0), z("tp_on2y")]
    ck += [nanck("tp_in1x"), nanck("tp_in2y"), nanck("tp_in_la"), nanck("tp_ctr")]
    # --- arc midpoints on the circle (0,0,5), A = (5,0), B = (0,5)
    h = 5 / sq(2)
    ck += [num("am_1x", h), num("am_1y", h), num("am_2x", -h), num("am_2y", -h),
           num("am_3x", -h), num("am_3y", -h), num("am_4x", h), num("am_4y", h),
           z("am_5x"), num("am_5y", -5.0), nanck("am_6x"), nanck("am_7x")]
    # --- segments and rays
    ck += [nanck("ss_seg"), num("ss_ray_x", 2.0), num("ss_ray_y", 2.0), num("ss_line_x", 2.0), nanck("ss_back_ray"),
           num("ss_touch_x", 2.0), num("ss_touch_y", 2.0), nanck("ss_par")]
    ck += [num("sc_seg1", -5.0), nanck("sc_seg2"), num("sc_ray1", -5.0), num("sc_ray2", 5.0), num("sc_line1", -5.0), num("sc_line2", 5.0),
           z("sc_tan1x"), num("sc_tan1y", 5.0), z("sc_tan2x"), nanck("sc_none")]
    # --- reflection of lines in the line y = x
    ck += [z("rl_axis_O"), z("rl_axis_Y"), num("rl_axis_off", 1.0), z("rl_vert_c"), z("rl_vert_d"), z("rl_same_a"), z("rl_same_b")]
    # --- tangents parallel to y = x at distance sqrt(2)... the circle (0,0,2): distance 2 from the centre
    ck += [num("ptn_d1", 2.0), num("ptn_d2", 2.0), z("ptn_par1"), z("ptn_par2"), num("ptn_distinct", 4.0)]
    # --- parallelogram, tangent contact
    ck += [num("pg_x", 1.0), num("pg_y", 3.0), num("tc_ext_x", 2.0), z("tc_ext_y"), num("tc_int_x", 5.0), num("tc_int2_x", 5.0),
           nanck("tc_none"), nanck("tc_conc")]
    # --- isogonal lines, angle copy, bisectors
    ck += [z("ig1_C"), z("ig1_A"), num("ig1_B", 4.0), z("ig2_P"), z("ig2_A")]
    ck += [num("ac_ax", 10.0), num("ac_ay", 12.0), num("ac_bx", 10.0), num("ac_by", 8.0)]
    ck += [z("lb_min11"), z("lb_min12"), num("lb_max11", sq(2)), z("lb_origin"),
           z("lbp_mid"), nanck("lbp_nan")]
    # --- inside a triangle
    ck += [flag("in_yes", 1), flag("in_no", 0), flag("in_edge", 1), flag("in_edge_strict", 0), flag("in_vertex", 1),
           flag("in_degenerate", 0), flag("in_reversed", 1)]
    # barycentric coordinates of (-1, 1) in the triangle (0,0), (4,0), (0,4): (1 - x/4 - y/4, x/4, y/4) = (1.0, -0.25, 0.25)
    ck += [flag("ai_yes", 1), z("ai_yes_err"), flag("ai_no", 0), num("ai_no_err", 0.25), flag("ai_three", 0)]
    ck += [Check("@errors", 0, op="eq"), Check("@warnings", 13, op="eq")]
    return Case("degenerate/d44_constructions", "tests/degenerate/d44_constructions.tex", ck, "degenerate")


def d45_scale():
    # Phase 3: the new constructions at sizes 1e3, 1 and 1e-3; every value is divided by the scale
    h, r = 5 / math.sqrt(2), 5.0
    delta = math.acos(5.0 / 13.0)
    exp = {"tp_x": r * math.cos(delta), "tp_y": r * math.sin(delta), "am_x": -h, "am_y": -h, "ss_x": 2.0, "sc_x": 5.0,
           "tc_x": 2.0, "ac_y": 12.0, "in_yes": 1.0, "in_no": 0.0}
    ck = []
    for k, v in exp.items():
        for suffix in ("h", "m", "s"):
            ck.append(num(k + suffix, v))
    ck += [Check("@errors", 0, op="eq"), Check("@warnings", 0, op="eq")]
    return Case("scale/s_constructions", "tests/scale/s_constructions.tex", ck, "scale")


def d46():
    # Phase 4 (C1): preamble use of the construction wrappers
    a = Case("degenerate/d46a_preamble_own", "tests/degenerate/d46a_preamble_own.tex",
             [num("own_x", 100.0), Check("@errors", 0, op="eq"), Check("@warnings", 0, op="eq")], "degenerate")
    b = Case("degenerate/d46b_preamble_commands", "tests/degenerate/d46b_preamble_commands.tex",
             [num("pre_mx", 2.0), num("pre_my", 1.0), num("pre_hx", O.tri((0, 0), (4, 2), (1, 5))["H"][0]), num("body_nx", 2.5),
              Check("@errors", 0, op="eq"), Check("@warnings", 0, op="eq")], "degenerate")
    return [a, b]


def d47():
    # Phase 4 (N8): zero up to rounding is 0 (relative to the size of the figure); a real small value stays
    ex = lambda k, v: Check(k, v, exact=True)
    ck = []
    for sfx in ("m", "h", "s"):
        ck += [ex("lc_x" + sfx, "0"), num("lc_y" + sfx, 5.0), num("lc_other_x" + sfx, 56 / 13)]
    ck += [num("small_x", 1e-9), ex("cc_x", "0"), num("cc_y", 4.0), num("cc_y2", 4.0)]
    ck += [ex("raw_x", "1e-15"), Check("@errors", 0, op="eq"), Check("@warnings", 0, op="eq")]
    return Case("degenerate/d47_snap_zero", "tests/degenerate/d47_snap_zero.tex", ck, "degenerate")


def d48():
    # Phase 5 (D4): fit-width / fit-height / outlier-factor of \GeoAutoClip
    cm = 72.27 / 2.54
    ex = lambda k, v: Check(k, v, exact=True)
    ck = [Check("wx", 12 * cm / 6, 1e-6, 1e-6), Check("wy", 12 * cm / 6, 1e-6, 1e-6),
          Check("hx", 3 * cm / 4, 1e-6, 1e-6), Check("hy", 3 * cm / 4, 1e-6, 1e-6),
          Check("bx", 3 * cm / 4, 1e-6, 1e-6), Check("by", 3 * cm / 4, 1e-6, 1e-6),
          Check("nx", cm, 1e-6, 1e-6),
          ex("clip1", "-1,-1|5,3"), ex("clip2", "-1,-1|5,3"), ex("clip3", "-1,-1|5,3"), ex("clip4", "-1,-1|5,3"),
          ex("clip5", "-1,-1|101,101"), ex("clip6", "-1,-1|2,2"), ex("clip7", "-1,-1|2,2"),
          ex("clip8", "-1,-1|101,101"), ex("clip9", "-1,-1|6,6"),
          ex("clip10", "-1,-1|5,3"), Check("lx", 0.5 * 345.0 / 6, 1e-6, 1e-6), Check("linewidth", 345.0, 1e-9, 1e-9),
          Check("reached_end", 1.0, 0, 0), Check("@errors", 0, op="eq"), Check("@warnings", 0, op="eq")]
    return Case("degenerate/d48_autoclip_fit", "tests/degenerate/d48_autoclip_fit.tex", ck, "degenerate")
