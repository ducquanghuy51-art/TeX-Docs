"""Correctness cases: values that must be right (expected values come from qa/oracle.py)."""
from __future__ import annotations
import math
from qa_types import Case, Check
import oracle as O

L = O.line_through


def num(key, exp, rel=1e-9, abs=1e-12, xfail=None):
    return Check(key, float(exp), rel, abs, xfail)


def zero(key, tol=1e-10, xfail=None):
    """A residual that must vanish (distance to a line, difference of two equal quantities...)."""
    return Check(key, 0.0, 0.0, tol, xfail)


def flag(key, value, xfail=None):
    """A 0/1 predicate result."""
    return Check(key, float(value), 0.0, 0.0, xfail)


def clean(xfail=None):
    return [Check("@errors", 0, op="eq", xfail=xfail)]


def c00_smoke():
    t = O.tri((0, 4), (-3, 0), (3, 0))
    ck = [num("R", t["R"]), num("Ox", 0.0), num("Oy", t["O"][1]), num("dist_OA", t["R"])] + clean()
    return Case("correctness/c00_smoke", "tests/correctness/c00_smoke.tex", ck, "correctness")


def c01_triangle():
    iso = O.tri((0, 4), (-3, 0), (3, 0))
    sc = O.tri((1, 2), (9, 1), (4, 8))
    ck = [
        num("iso_R", iso["R"]), num("iso_r", iso["r"]), num("iso_area", iso["area"]),
        num("iso_Ox", iso["O"][0]), num("iso_Oy", iso["O"][1]),
        num("iso_Hx", iso["H"][0]), num("iso_Hy", iso["H"][1]),
        num("iso_Gy", iso["G"][1]), num("iso_Iy", iso["I"][1]),
        num("iso_Ky", iso["K"][1]), num("iso_Gey", iso["Ge"][1]), num("iso_Nay", iso["Na"][1]),
        num("sc_R", sc["R"]), num("sc_r", sc["r"]), num("sc_area", sc["area"]),
        num("sc_Ox", sc["O"][0]), num("sc_Oy", sc["O"][1]),
        num("sc_Hx", sc["H"][0]), num("sc_Hy", sc["H"][1]),
        num("sc_Gx", sc["G"][0]), num("sc_Gy", sc["G"][1]),
        num("sc_Ix", sc["I"][0]), num("sc_Iy", sc["I"][1]),
        num("sc_Kx", sc["K"][0]), num("sc_Ky", sc["K"][1]),
        num("sc_Gex", sc["Ge"][0]), num("sc_Gey", sc["Ge"][1]),
        num("sc_Nax", sc["Na"][0]), num("sc_Nay", sc["Na"][1]),
        zero("sc_euler_x"), zero("sc_euler_y"),
        num("sc_OP", sc["R"]), num("sc_OQ", sc["R"]), num("sc_OS", sc["R"]),
    ] + clean()
    return Case("correctness/c01_triangle", "tests/correctness/c01_triangle.tex", ck, "correctness")


def c02_olympic():
    ck = []
    # --- Simson / Steiner / Schiffler: theorem residuals must vanish
    R = O.tri((0, 4), (-3, 0), (5, 0))["R"]
    ck += [num("P_on_circ", R), zero("steiner_H_resid", 1e-11), zero("simson_midHP_resid", 1e-11),
           zero("schiffler_euler_resid", 1e-11)]
    # --- Newton-Gauss: E = AB cap CD, F = AD cap BC (exact), residual of mid(EF) on the Newton line
    A, B, C, D = (0, 0), (6, 1), (7, 5), (2, 4)
    E = O.intersect(L(A, B), L(C, D))
    F = O.intersect(L(A, D), L(B, C))
    ck += [num("ng_Ex", E[0]), num("ng_Ey", E[1]), num("ng_Fx", F[0]), num("ng_Fy", F[1]),
           zero("newton_gauss_resid", 1e-11)]
    # --- Droz-Farny: independent construction (two perpendicular lines through H, angle 30 deg)
    t = O.tri((0, 4), (-3, 0), (5, 0))
    H = t["H"]
    c, s = math.cos(math.radians(30)), math.sin(math.radians(30))
    d1, d2 = (c, s), (-s, c)
    sides = {"a": L((-3, 0), (5, 0)), "b": L((5, 0), (0, 4)), "c": L((0, 4), (-3, 0))}

    def hit(d, side):
        a, b, c0 = [float(x) for x in side]
        tp = -(a * H[0] + b * H[1] + c0) / (a * d[0] + b * d[1])
        return (H[0] + tp * d[0], H[1] + tp * d[1])
    for k, side in sides.items():
        p, q = hit(d1, side), hit(d2, side)
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        ck += [num(f"df_M{k}x", m[0], 1e-9, 1e-10), num(f"df_M{k}y", m[1], 1e-9, 1e-10)]
    ck += [zero("df_resid_a", 1e-9), zero("df_resid_b", 1e-9), zero("df_resid_c", 1e-9)]
    # --- Desargues
    dA, dB = (1, 1), (4, 0)
    dA2, dB2 = (2, 2), (12, 0)
    X1 = O.intersect(L(dA, dB), L(dA2, dB2))
    ck += [num("des_X1x", X1[0]), num("des_X1y", X1[1]),
           zero("des_resid1", 1e-11), zero("des_resid2", 1e-11), zero("des_resid3", 1e-11)]
    # --- Pascal: hexagon on the unit circle (decimal constants exactly as typed in the .tex)
    hx = [("0.984807753012208", "0.173648177666930"), ("0.342020143325669", "0.939692620785908"),
          ("-0.642787609686539", "0.766044443118978"), ("-0.939692620785908", "-0.342020143325669"),
          ("-0.342020143325669", "-0.939692620785908"), ("0.866025403784438", "-0.500000000000000")]
    h = [(O.fr(x), O.fr(y)) for x, y in hx]
    X = O.intersect(L(h[0], h[1]), L(h[3], h[4]))
    Y = O.intersect(L(h[1], h[2]), L(h[4], h[5]))
    Z = O.intersect(L(h[2], h[3]), L(h[5], h[0]))
    ck += [num("pascal_Xx", X[0]), num("pascal_Xy", X[1]), num("pascal_Yx", Y[0]), num("pascal_Yy", Y[1]),
           num("pascal_Zx", Z[0]), num("pascal_Zy", Z[1]), flag("pascal_collinear", 1)]
    # --- Pappus: hexagon A1 B2 A3 B1 A2 B3
    P = [(0, 0), (2, 2), (5, 0), (0, 1), (2, 0), (6, 4)]
    X = O.intersect(L(P[0], P[1]), L(P[3], P[4]))
    Y = O.intersect(L(P[1], P[2]), L(P[4], P[5]))
    Z = O.intersect(L(P[2], P[3]), L(P[5], P[0]))
    ck += [num("pappus_Xx", X[0]), num("pappus_Xy", X[1]), num("pappus_Yx", Y[0]), num("pappus_Yy", Y[1]),
           num("pappus_Zx", Z[0]), num("pappus_Zy", Z[1])]
    # --- Monge: external similitude centres (r2*O1 - r1*O2)/(r2 - r1)
    Oc = [(0, 0), (5, 0), (2, 4)]
    Rr = [1, 2, 3]
    for nm, (i, j) in {"S12": (0, 1), "S23": (1, 2), "S31": (2, 0)}.items():
        e = [O.flt(O.F(Rr[j] * Oc[i][k] - Rr[i] * Oc[j][k], Rr[j] - Rr[i])) for k in (0, 1)]
        ck += [num(f"monge_{nm}x", e[0]), num(f"monge_{nm}y", e[1])]
    # --- Miquel: M = reflection of P12 in the line of centres of circ(P12 P13 P23) and circ(P12 P14 P24)
    lines = [L((0, 0), (4, 1)), L((0, 3), (5, 0)), L((1, -2), (2, 5)), L((-3, 1), (3, 4))]
    Pij = {(i, j): O.intersect(lines[i], lines[j]) for i in range(4) for j in range(i + 1, 4)}

    def perp_bisector(p, q):
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        return L((mx, my), (mx - (q[1] - p[1]), my + (q[0] - p[0])))

    def ccenter(p, q, r):
        return O.intersect(perp_bisector(p, q), perp_bisector(p, r))
    O1 = ccenter(Pij[(0, 1)], Pij[(0, 2)], Pij[(1, 2)])
    O2 = ccenter(Pij[(0, 1)], Pij[(0, 3)], Pij[(1, 3)])
    a, b, c0 = L(O1, O2)
    p = Pij[(0, 1)]
    k = (a * p[0] + b * p[1] + c0) / (a * a + b * b)
    M = (p[0] - 2 * a * k, p[1] - 2 * b * k)
    ck += [num("miquel_x", M[0]), num("miquel_y", M[1])]
    ck += [flag(f"miquel_{nm}", 1) for nm in ("c123", "c124", "c134", "c234")]
    ck += [zero("feuerbach_diff", 1e-11)] + clean()
    return Case("correctness/c02_olympic", "tests/correctness/c02_olympic.tex", ck, "correctness")


def c06_predicates():
    def exact(key, val):
        return Check(key, val, exact=True)
    ck = [flag("if_col_yes", 1), flag("if_col_no", 0), flag("if_par_yes", 1), flag("if_par_no", 0),
          flag("if_perp_yes", 1), flag("if_perp_no", 0), flag("if_conc_yes", 1), flag("if_conc_no", 0),
          flag("if_tan_yes", 1), flag("if_tan_no", 0),
          exact("assert_col_exact_status", "PASS"), zero("assert_col_exact_error", 1e-12),
          exact("assert_col_far_status", "FAIL"),
          # points (0,0), (1,0), (2,1e-7): sine of the angle is 5e-8
          exact("assert_col_loose_status", "PASS"), exact("assert_col_tight_status", "FAIL"),
          exact("assert_conc_yes_status", "PASS"), exact("assert_conc_no_status", "FAIL"),
          exact("assert_concurrent_yes_status", "PASS"), exact("assert_concurrent_no_status", "FAIL"),
          exact("assert_orth_yes_status", "PASS"), exact("assert_orth_no_status", "FAIL"),
          exact("assert_tangent_yes_status", "PASS"), exact("assert_tangent_no_status", "FAIL"),
          num("sweep_sum", 6.0)] + clean()
    return Case("correctness/c06_predicates", "tests/correctness/c06_predicates.tex", ck, "correctness")


def c07_optimize_slow():
    # maximum of the area 2 * 2 sin t is 4 at t = pi/2; the golden-section refinement stops at tolerance 1e-7
    ck = [num("optimize_t", math.pi / 2, 0.0, 1e-6), num("optimize_area", 4.0, 0.0, 1e-9)] + clean()
    return Case("correctness/c07_optimize_slow", "tests/correctness/c07_optimize_slow.tex", ck, "correctness",
                timeout=900, slow=True)


def c08_core_keyvalue():
    """The eight core construction commands: positional and key forms agree with an independent computation (2.3)."""
    t = O.tri((0, 0), (5, 0), (1, 4))
    b, c = t["b"], t["c"]                          # b = |AC|, c = |AB|
    foot_x, foot_y = (b * 5 + c * 1) / (b + c), (c * 4) / (b + c)
    s, a = t["s"], t["a"]
    ta = (5 + (s - t["b"]) / a * (1 - 5), (s - t["b"]) / a * 4)          # touching point on BC, at s-b from B
    tb = (1 + (s - t["c"]) / b * (0 - 1), 4 + (s - t["c"]) / b * (0 - 4))  # on CA, at s-c from C (tangent length from C)
    ck = []
    for p, k in (("Rp", "Rk"),):
        ck += [num(p + "_x", -2.0), num(k + "_x", -2.0), num(p + "_y", -2.0), num(k + "_y", -2.0)]
    # line through P = (2,2) perpendicular to AB (the x axis): x = 2, i.e. a = 1, b = 0, c = -2 up to a common factor
    ck += [num("Lp_a", 5.0), num("Lk_a", 5.0), zero("Lp_b"), zero("Lk_b"), num("Lp_c", -10.0), num("Lk_c", -10.0)]
    for n in ("Op", "Ok"):
        ck += [num(n + "_x", t["O"][0]), num(n + "_y", t["O"][1])]
    ck += [num("Rop", t["R"]), num("Rok", t["R"])]
    for n in ("Hp", "Hk", "Ho"):
        ck += [num(n + "_x", t["H"][0]), num(n + "_y", t["H"][1])]
    ck += [num("Fp_x", foot_x), num("Fk_x", foot_x), num("Fp_y", foot_y), num("Fk_y", foot_y)]
    ck += [num("Ip_x", t["I"][0]), num("Ik_x", t["I"][0]), num("Id_x", t["I"][0]),
           num("Ip_y", t["I"][1]), num("Ik_y", t["I"][1]), num("Id_y", t["I"][1]),
           num("rip", t["r"]), num("rik", t["r"])]
    ck += [num("Tap_x", ta[0]), num("Tak_x", ta[0]), num("Tad_x", ta[0]),
           num("Tap_y", ta[1]), num("Tak_y", ta[1]), num("Tad_y", ta[1]),
           num("Tbp_x", tb[0]), num("Tbk_x", tb[0]), num("Tbd_x", tb[0])]
    ck += [num("Mp_x", 2.5), num("Mk_x", 2.5)]
    ck += [Check("Hbad_x", "nan"), Check("Bbad_a", "nan"), Check("Rbad_x", "nan")]
    return Case("correctness/c08_core_keyvalue", "tests/correctness/c08_core_keyvalue.tex", ck, "correctness")


def c09_transformations():
    """Images of points, lines and circles under translation, homothety, reflection, rotation, glide reflection and inversion (2.3).
    The expected numbers are computed here from the definitions, not read from the package."""
    import math
    # inversion in the circle (O = origin, R = 2): R^2 = 4
    R2 = 4.0
    # line x - 3y + 2 = 0 (through (1,1) and (4,2)); its foot from O is F = -c (a,b)/(a^2+b^2); F' = R^2 F/|F|^2
    a, b, c = 1.0, -3.0, 2.0
    F = (-c * a / (a * a + b * b), -c * b / (a * a + b * b))
    f2 = F[0] ** 2 + F[1] ** 2
    Fp = (R2 * F[0] / f2, R2 * F[1] / f2)
    li = (Fp[0] / 2, Fp[1] / 2, math.hypot(*Fp) / 2)
    # circle centre (2,3), r = 1.5: k = R^2 / (d^2 - r^2)
    k = R2 / (13.0 - 2.25)
    ki = (2 * k, 3 * k, abs(k) * 1.5)
    ck = [
        # translation by (1,-2)
        zero("Lt_P"), zero("Lt_Q"), num("Lt_far", 5 / math.sqrt(10)),   # the image x - 3y - 5 = 0 is 5/sqrt(10) from O
        num("Kt_x", 3.0), num("Kt_y", 1.0), num("Kt_r", 1.5), num("Ko_x", 3.0), num("Pt_x", 2.0), num("Pt_y", -1.0),
        # homothety, centre O, ratio -2: the line goes through (-2,-2) and (-8,-4); the circle to centre (-4,-6), radius 3
        zero("Lh_P"), zero("Lh_Q"), num("Kh_x", -4.0), num("Kh_y", -6.0), num("Kh_r", 3.0),
        # reflection in y = x: (1,1) -> (1,1), (4,2) -> (2,4); centre (2,3) -> (3,2).  In the point D = (1,0): (2,3) -> (0,-3)
        zero("Lr_P"), zero("Lr_Q"), num("Kr_x", 3.0), num("Kr_y", 2.0), num("Kr_r", 1.5), num("Kp_x", 0.0, 0.0, 1e-12), num("Kp_y", -3.0),
        # rotation by 90 degrees about O: (x,y) -> (-y,x)
        zero("Lo_P"), zero("Lo_Q"), num("Ko2_x", -3.0), num("Ko2_y", 2.0), num("Ko2_r", 1.5), num("Po_x", -2.0), num("Po_y", 4.0),
        # glide reflection: across the x axis and by (3,0): (2,3) -> (2,-3) -> (5,-3)
        num("Kg_x", 5.0), num("Kg_y", -3.0), num("Kg_r", 1.5),
        # inversion
        num("Li_x", li[0]), num("Li_y", li[1]), num("Li_r", li[2]),
        zero("Lm_P"), num("Lm_far", 3 / math.sqrt(2)),
        num("Ki_x", ki[0]), num("Ki_y", ki[1]), num("Ki_r", ki[2]),
        zero("Kdi_on"), num("Kdi_dev", 2.0),
        num("Pi_x", 2.0), num("Pi_y", 2.0),
        num("Kii_x", 2.0, 1e-9, 1e-9), num("Kii_y", 3.0, 1e-9, 1e-9), num("Kii_r", 1.5, 1e-9, 1e-9),
        Check("Lbad_x", "nan"), Check("Sbad_x", "nan"),
    ]
    return Case("correctness/c09_transformations", "tests/correctness/c09_transformations.tex", ck, "correctness")


def c10_power_axis():
    """Group 6: every accepted way of writing a command gives the same result; numbers computed here from the definitions."""
    import math
    # P = (4,3), K1 = ((0,0), 2): power |PO|^2 - r^2 = 25 - 4; tangent length sqrt(21)
    # radical axis of K1 and K2 (centre (6,0), r 1): x^2+y^2-4 = (x-6)^2+y^2-1  ->  x = 39/12;  with K3 (centre (2,5), r 1.5): 4x+10y = 30.75
    rcx = 39 / 12
    rcy = (30.75 - 4 * rcx) / 10
    ck = [num("pw1", 21.0), num("pw2", 21.0), num("tl1", math.sqrt(21)), num("tl2", math.sqrt(21))]
    for n in ("Rc1", "Rc2", "Rc3", "Rc4"):
        ck += [num(n + "_x", rcx), num(n + "_y", rcy)]
    ck += [zero("Ra1_a"), zero("Ra1_b"), num("Ra1_far", rcx), zero("Ra2_a"), zero("Ra3_a")]
    for n in ("e1", "e2", "i1", "i2", "f1", "f2"):      # a common tangent is at distance 2 from O1 and 1 from O2
        ck += [num(n + "_O1", 2.0), num(n + "_O2", 1.0)]
    ck += [Check("tlin", "nan"), Check("Rcon_a", "nan")]
    return Case("correctness/c10_power_axis", "tests/correctness/c10_power_axis.tex", ck, "correctness")


def c11_solve_id():
    """GeoSolve: id= names the main result whatever its kind (2.3); numbers computed here from the definitions."""
    import math
    # triangle A(0,0) B(6,0) C(1,5); circumcentre (3,2), R^2 = 13; S = (6,4) is on it: its feet are (6,0), (1,5), (4,2), on x + y = 6
    # polar of A in the circle ((3,1), 2): 3x + y = 6.  Mirror 2x + y = 7 (through C and P): the x axis goes to the line through (5.6,2.8) and (2,-2)
    # circle through A, B tangent to y = 4: centre (3, 7/8), radius 25/8
    ck = [num("d1", 6.0), num("d2", 6.0), num("ar1", 15.0),
          zero("s1_a"), zero("s1_b"), zero("s1_c"), num("s1_far", 6 / math.sqrt(2)),
          zero("pl1_a"), zero("pl1_b"), zero("rl1_a"), zero("rl1_b"),
          num("rp1_x", 5.6), num("rp1_y", 2.8),
          num("ct1_x", 3.0), num("ct1_y", 7 / 8), num("ct1_r", 25 / 8),
          num("X_x", 3.5), num("X_y", 0.0, 0.0, 1e-12),
          num("dy", 6.0), Check("dx", "nan")] + clean()
    return Case("correctness/c11_solve_id", "tests/correctness/c11_solve_id.tex", ck, "correctness")


def c12_measure_forms():
    """Group 8: every way of writing the measuring commands gives the same number; expected numbers computed here (2.3)."""
    import math
    ang = math.degrees(math.atan2(3, 4))                  # the angle BAC of the rectangle A(0,0) B(4,0) C(4,3) D(0,3)
    # lines AC (3x - 4y = 0) and BD (3x + 4y = 12): the angle between them is 2 atan(3/4) = 73.74 degrees (the acute one)
    between = 2 * ang
    ck = [num(k, 5.0) for k in ("d1", "d2", "d3", "d5", "d6")] + [num("d4", 12 / 5)]
    ck += [num(k, ang) for k in ("a1", "a2", "a3")] + [num("a4", math.atan2(3, 4)), num("a5", between), num("a6", between)]
    ck += [num("s1", 12.0), num("s2", 12.0), num("s3", -12.0), num("s4", 12.0), num("s5", 12.0)]
    # 3D: S = (0,0,5) is 5 from the plane z = 0; the x axis and the line through U = (1,1,7), S are skew: |(S-P).(u x v)| / |u x v| with
    # u = (1,0,0), v = (1,1,2), u x v = (0,-2,1): 5 / sqrt(5); the x axis is perpendicular to the line through R = (0,3,0) and S
    ck += [num("e1", 5.0), num("e2", 5 / math.sqrt(5)), num("g1", 90.0), num("g2", 90.0), num("g3", -90.0),
           Check("g4", "nan"), num("e3", 0.0, 0.0, 1e-12)]
    return Case("correctness/c12_measure_forms", "tests/correctness/c12_measure_forms.tex", ck, "correctness")


def c13_predicates_all():
    """GeoIf...: every object of the list is examined and the count is checked (2.3), compat=2.2 restores the old reading.
    Expected answers by reasoning: A, B, C, E lie on y = x, D = (0,5) does not; P, Q, R, S are on the circle x^2 + y^2 = 16 and T = (5,5) is not;
    L1..L3 pass through A, L4 (through D and E) does not; K2 has centre (4,3) and radius 1 and K1 has centre O, radius 4: distance 5 = 4 + 1."""
    yes = ["col3", "col4_on", "conc4", "cc3", "par_yes", "perp_yes", "tan_cc", "in_list", "in_pos", "legacy_col4_off"]
    no = ["col4_off", "col2", "conc5_off", "conc3", "cc4_off", "par_no", "par3", "perp_no", "tan_no", "out_list"]
    ck = [flag(k, 1) for k in yes] + [flag(k, 0) for k in no]
    return Case("correctness/c13_predicates_all", "tests/correctness/c13_predicates_all.tex", ck, "correctness")


def c14_sweep_optimize():
    """GeoSweep / GeoOptimize: defaults are restored at every call, steps= and step= are understood by both (2.3)."""
    # sweeps: from 1 to 3 -> 3 values, sum 6; to=2 without from (0) -> 0, 1, 2: sum 3; 4 intervals on [0,1] -> 5 values, sum 2.5; step 0.25 the same;
    # 3 down to 1 by -1 -> 3 values, sum 6; only from=5 -> one value
    ck = [num("s1_n", 3), num("s1_sum", 6), num("s2_n", 3), num("s2_sum", 3), num("s3_n", 5), num("s3_sum", 2.5),
          num("s4_n", 5), num("s4_sum", 2.5), num("s5_n", 3), num("s5_sum", 6), num("s6_n", 1), num("s6_sum", 5)]
    # the minimum of |t - 2.5| on [1,4] is at 2.5 (value 0); the maximum on [0,2] is at 0 (value 2.5), not at 1 (value 1.5: the old from)
    ck += [num("bt1", 2.5, 0.0, 1e-6), num("bv1", 0.0, 0.0, 1e-6), num("bt2", 2.5, 0.0, 1e-6), num("bv2", 0.0, 0.0, 1e-6),
           num("bt3", 0.0, 0.0, 1e-6), num("bv3", 2.5, 0.0, 1e-6)]
    return Case("correctness/c14_sweep_optimize", "tests/correctness/c14_sweep_optimize.tex", ck, "correctness")


def c15_draw_guards():
    """Drawing helpers (2.3): wrong counts, missing objects and undefined coordinates are warnings, never errors.
    Warnings: X (1) + RightAngle{A,B}, MarkAngle{B,A}, DrawLine{A,B,C}, EqualSegments{A,B,C} (4) + Zmissing in RightAngle (1) + X in DrawLine, MarkAngle,
    EqualSegments (3) + AutoLabel: X, Zmissing (2) + AutoClip: X, Zmissing (2) = 13."""
    ck = [num("done", 1), Check("@errors", 0, op="eq"), Check("@warnings", 13, op="eq")]
    return Case("correctness/c15_draw_guards", "tests/correctness/c15_draw_guards.tex", ck, "correctness")


def c16_code_display():
    """Group 12: GeoCode, GeoCodeRule and GeoVerbatimSetup compile without error or warning when fancyvrb is loaded."""
    ck = [num("done", 1), Check("@errors", 0, op="eq"), Check("@warnings", 0, op="eq")]
    return Case("correctness/c16_code_display", "tests/correctness/c16_code_display.tex", ck, "correctness")


def c17_new_in_23():
    """Items added in 2.3: undefined input is nan; a line through two coinciding points is undefined (it was 0x + 0y + 0 = 0), legacy-zero keeps zeros."""
    # tangent points from P = (5,0) to the circle (O, 2): x = r^2 / 5 = 0.8
    ck = [Check("L0_a", "nan"), Check("L0_b", "nan"), Check("Pb0_a", "nan"), Check("L3_ux", "nan"), num("Lgood_b", 4.0),
          num("L0z_a", 0.0, 0.0, 1e-12), num("L0z_b", 0.0, 0.0, 1e-12),
          Check("e1", "nan"), Check("e2", "nan"), Check("e3", "nan"), Check("e4", "nan"), Check("e5", "nan"),
          num("t1_x", 0.8), Check("tp_x", "nan"), Check("@errors", 0, op="eq"), Check("@warnings", 8, op="ge")]
    return Case("correctness/c17_new_in_23", "tests/correctness/c17_new_in_23.tex", ck, "correctness")


def c18_ifdefined():
    r"""\GeoIfDefined{id} and {id.attr}: true when the object exists and its numbers are finite; never a warning (2.4).
    The three warnings are those of the constructions that make an undefined object (X, Lbad, Kbad)."""
    yes = ["pt", "pt_x", "line", "line_a", "circle", "circle_r", "circle_diam", "pt3", "line3", "plane", "plane_d", "sphere",
           "scalar", "scalar_value", "angle", "triangle", "triangle_area", "lean_sub", "lean_sub_x", "in_scope", "arc", "sector", "conic", "vector"]
    no = ["pt_nosuch", "pt_value", "missing", "missing_x", "nan_pt", "nan_pt_x", "line_bad", "circle_bad", "after_scope"]
    ck = [flag(k, 1) for k in yes] + [flag(k, 0) for k in no] + [Check("@errors", 0, op="eq"), Check("@warnings", 3, op="eq")]
    return Case("correctness/c18_ifdefined", "tests/correctness/c18_ifdefined.tex", ck, "correctness")


def c19_require_version():
    """GeoRequireVersion: silent for a version up to the loaded one (2.4.0), one error for each newer one (2.4.1, 2.5, 3)."""
    ck = [flag("ok_so_far", 1), flag("done", 1), Check("@errors", 3, op="eq")]
    return Case("correctness/c19_require_version", "tests/correctness/c19_require_version.tex", ck, "correctness")


def c20_setup_push():
    """GeoSetupPush / GeoSetupPop: the GeoSetup values are saved and restored (they were global even inside a group).
    Warnings: X1 and X3 (the parallel lines) = 2; X2 is silent; the assertion in the old mode warns that surplus objects are ignored = 1; total 3."""
    ck = [flag("tol_before", 0), flag("tol_inside", 1), flag("tol_after", 0),
          Check("zero_before", "nan"), num("zero_inside", 0.0, 0.0, 1e-12), Check("zero_after", "nan"),
          flag("assert_before", 0), flag("assert_inside", 1), flag("assert_after", 0),
          flag("nest_outer", 1), flag("nest_after", 0), flag("done", 1),
          Check("@errors", 0, op="eq"), Check("@warnings", 3, op="eq")]
    return Case("correctness/c20_setup_push", "tests/correctness/c20_setup_push.tex", ck, "correctness")


def cases():
    return [c00_smoke(), c01_triangle(), c02_olympic(), c06_predicates(), c08_core_keyvalue(), c09_transformations(), c10_power_axis(), c11_solve_id(), c12_measure_forms(), c13_predicates_all(), c14_sweep_optimize(), c15_draw_guards(), c16_code_display(), c17_new_in_23(), c18_ifdefined(), c19_require_version(), c20_setup_push(), c07_optimize_slow()]
