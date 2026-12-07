"""Correctness cases c03 (circles/conics), c04 (3D), c05 (misc). References: closed forms / oracle."""
from __future__ import annotations
import math
from decimal import Decimal
from qa_types import Case, Check
import oracle as O
from cases_correctness import num, zero, flag, clean

PI = math.pi
D = Decimal


def c03_circles():
    ck = []
    # Soddy circles for radii (2,1,1): Descartes k4 = k1+k2+k3 +/- 2 sqrt(k1k2+k2k3+k3k1)
    k = [D(1) / 2, D(1), D(1)]
    root = (k[0] * k[1] + k[1] * k[2] + k[2] * k[0]).sqrt()
    k_in = sum(k) + 2 * root
    k_out = sum(k) - 2 * root                       # negative: enclosing circle
    r_in = 1 / k_in
    r_out = 1 / abs(k_out)
    ck += [num("soddy_in_r", float(r_in)), num("soddy_in_d1", float(2 + r_in)),
           num("soddy_in_d2", float(1 + r_in)), num("soddy_in_d3", float(1 + r_in)),
           num("soddy_out_r", float(r_out)), num("soddy_out_d1", float(r_out - 2)),
           num("soddy_out_d2", float(r_out - 1)), num("soddy_out_d3", float(r_out - 1))]
    # circle through (1,2) tangent to both axes: r^2 - 6r + 5 = 0
    ck += [num("pll_rmin", 1.0), num("pll_rmax", 5.0)]
    for i in (1, 2):
        ck += [zero(f"pll{i}_through_P", 1e-11), zero(f"pll{i}_tangent_x", 1e-11), zero(f"pll{i}_tangent_y", 1e-11)]
    # four circles of radius 2 tangent to both axes: centres (+-2,+-2)
    ck += [zero("llr_sum_cx", 1e-11), zero("llr_sum_cy", 1e-11), zero("llr_sum_cxcy", 1e-11),
           num("llr_sum_abs_cx", 8.0), num("llr_sum_abs_cy", 8.0), num("llr_rmax", 2.0), num("llr_rmin", 2.0)]
    # circle through (0,0),(4,0) tangent to x-4y+12=0: centre (2,k), k^2 + 112k - 128 = 0
    disc = (D(56) ** 2 + 128).sqrt()
    k1, k2 = -56 + disc, -56 - disc
    r1, r2 = (4 + k1 * k1).sqrt(), (4 + k2 * k2).sqrt()
    ck += [num("ppl_rmin", float(min(r1, r2))), num("ppl_rmax", float(max(r1, r2))),
           num("ppl_cymin", float(min(k1, k2))), num("ppl_cymax", float(max(k1, k2)))]
    # Apollonius circle: locus PB/PA = 2 for A=(0,0), B=(6,0) (convention of the current package, DG-03 #12)
    ck += [num("apollonius_cx", -2.0), num("apollonius_cy", 0.0, 0, 1e-12), num("apollonius_r", 4.0)]
    # common tangents of circles (0,0;3) and (6,0;2)
    for nm in ("e1", "e2"):
        ck += [num(f"bt_{nm}_d1", 3.0), num(f"bt_{nm}_d2", 2.0), num(f"bt_{nm}_same_side", 1.0)]
    for nm in ("i1", "i2"):
        ck += [num(f"bt_{nm}_d1", 3.0), num(f"bt_{nm}_d2", 2.0), num(f"bt_{nm}_same_side", -1.0)]
    # radical axis, power, tangent length, inversion
    ck += [num("radical_x", 41 / 12), num("radical_b_over_a", 0.0, 0, 1e-12)]
    ck += [num("power", 16.0), num("tangent_length", 4.0)]
    ck += [num("inversion_x", 0.48), num("inversion_y", 0.64)]
    # conics
    # Perimeter: since phase 10 the arithmetic-geometric mean (exact to 16 digits); compared with the oracle's AGM value.
    # (Before: Ramanujan's 2nd approximation, relative error 2e-11 for a:b = 5:3, 1.2e-5 for 10:1, 2.4e-4 for 100:1.)
    ck += [num("ell_c", 4.0), num("ell_e", 0.8), num("ell_area", 15 * PI),
           num("ell_perimeter", O.ellipse_perimeter(5, 3), 1e-12, 0.0),
           num("ell10_perimeter", O.ellipse_perimeter(10, 1), 1e-12, 0.0),
           num("ell100_perimeter", O.ellipse_perimeter(100, 1), 1e-12, 0.0),
           num("hyp_c", 5.0), num("hyp_e", 5 / 3)]
    ck += [num("arc_length", PI), num("arc_chord", 2 * math.sqrt(2)), num("sector_area", 2 * PI / 3)]
    ck += clean()
    return Case("correctness/c03_circles", "tests/correctness/c03_circles.tex", ck, "correctness")


def c04_space3d():
    s2 = math.sqrt(2)
    ck = [num("sph_x", 2 * math.cos(math.radians(45)) * math.cos(math.radians(30))),
          num("sph_y", 2 * math.cos(math.radians(45)) * math.sin(math.radians(30))),
          num("sph_z", 2 * math.sin(math.radians(45))),
          num("cyl_x", 1.0), num("cyl_y", math.sqrt(3)), num("cyl_z", 5.0),
          num("rot0_x", 0.0, 0, 1e-12), num("rot0_y", 1.0), num("rot0_z", 0.0, 0, 1e-12),
          num("rot1_x", 1.0), num("rot1_y", 2.0), num("rot1_z", 0.0, 0, 1e-12),
          num("plane_dist_origin", math.sqrt(3)),
          num("proj_x", 1.0), num("proj_y", 1.0), num("proj_z", 1.0),
          num("refl_x", -1.0), num("refl_y", -1.0), num("refl_z", -1.0),
          num("ll3_x", 1.0), num("ll3_y", 1.0), num("ll3_z", 1.0),
          num("lp3_x", 1.0), num("lp3_y", 1.0), num("lp3_z", 1.0),
          num("sphere4_cx", 0.0, 0, 1e-12), num("sphere4_cy", 0.0, 0, 1e-12), num("sphere4_cz", 0.0, 0, 1e-12),
          num("sphere4_r", 1.0),
          zero("pp_dir_dot_n1", 1e-12), zero("pp_dir_dot_n2", 1e-12), zero("pp_base_on_p1", 1e-12),
          zero("pp_base_on_p2", 1e-12),
          num("psi_cx", 0.0, 0, 1e-12), num("psi_cy", 0.0, 0, 1e-12), num("psi_cz", 0.0, 0, 1e-12),
          num("psi_r", math.sqrt(3)),
          num("mid3_x", 2.5), num("mid3_y", 4.0), num("mid3_z", 3.0)]
    ck += clean()
    return Case("correctness/c04_space3d", "tests/correctness/c04_space3d.tex", ck, "correctness")


def c05_misc():
    sc = O.tri((1, 2), (9, 1), (4, 8))
    ck = [num("harmonic_x", -2.0), num("harmonic_y", 0.0, 0, 1e-12),
          num("polygon_area_concave", 8.0),
          num("bary_pos_x", 2.0), num("bary_pos_y", 3.0), num("bary_neg_x", -6.0), num("bary_neg_y", 9.0),
          num("bcoord_u", 1 / 6), num("bcoord_v", 1 / 3), num("bcoord_w", 1 / 2),
          num("bary_centroid_x", 2.0), num("bary_centroid_y", 2.0),
          num("spiralc_x", 1.0), num("spiralc_y", 1.0), num("spiral_x", 1.0), num("spiral_y", 3.0),
          num("glide_x", 4.0), num("glide_y", -2.0),
          num("trilinear_x", 2.0), num("trilinear_y", 2.0),
          num("isog_H_x", sc["O"][0]), num("isog_H_y", sc["O"][1]),
          num("isog_G_x", sc["K"][0]), num("isog_G_y", sc["K"][1]),
          num("isot_Ge_x", sc["Na"][0]), num("isot_Ge_y", sc["Na"][1]),
          num("isodynamic_OX15_OX16", sc["R"] ** 2),
          num("mixtilinear_rA", sc["rho_A"]),
          # statistical checks (fixed seed => deterministic; tolerances are ~3 standard errors)
          Check("rand_disc_mean_r2", 0.5, 0.0, 0.05), Check("rand_disc_inner_fraction", 0.25, 0.0, 0.06),
          Check("rand_disc_outside_count", 0.0, 0.0, 0.0)]
    ck += clean()
    return Case("correctness/c05_misc", "tests/correctness/c05_misc.tex", ck, "correctness")


def cases():
    return [c03_circles(), c04_space3d(), c05_misc()]
