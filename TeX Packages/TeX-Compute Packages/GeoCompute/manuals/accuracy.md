# Observed accuracy of fastgeo

This is a **measurement of the test suite, not a promise**. It was produced by `python qa/accuracy.py` (phase 3,
task 3.5; engine `pdflatex`, table refreshed in phase 10). For every numeric check of `qa/` it compares the
value printed by the package with a reference computed independently (`qa/oracle.py`: exact rational / 50-digit decimal
arithmetic, or a closed form) and reports the **relative** error. Checks that expect exactly 0 are listed separately with
their **absolute** error. Known failures registered as `xfail` and the statistical checks of the random generators
are left out.

The package computes with `l3fp` (decimal floating point with 16 significant digits), so a relative error of about
1e-16 is the best one can hope for; errors an order of magnitude larger are normal after a few operations.

| group | checks | median rel. error | 90th percentile | maximum | worst check |
|---|---:|---:|---:|---:|---|
| correctness (hand-written configurations) | 177 | 0 | 4.4e-16 | 8.9e-15 | `c05_misc:isodynamic_OX15_OX16` |
| degenerate / edge cases | 163 | 0 | 2.0e-16 | 1.0e-15 | `d39_fermat_points:f2_x` |
| mini examples | 113 | 0 | 2.5e-15 | 2.1e-08 | `13-analysis:best_t` (an optimiser stopped at its tolerance) |
| lean triangles | 25 | 0 | 4.8e-16 | 4.8e-16 | `lean_triangle:req_public` |
| scale sweep (sizes 1e-9 ... 1e9, 4 families) | 360 | 0 | 1.5e-16 | 1.1e-15 | `scale4_p9:soddy_out_r` |

| group (reference value 0) | checks | median abs. error | maximum | worst check |
|---|---:|---:|---:|---|
| correctness | 49 | 0 | 2.2e-15 | `c02_olympic:feuerbach_diff` |
| degenerate | 42 | 0 | 3.6e-16 | `d33_pappus_ordered:res_Z` |
| mini examples | 7 | 0 | 1.0e-15 | `11-measures:ext_through_centre` |
| scale | 56 | 0 | 0 | |

## How to read this

- Until phase 9 the largest relative error was the perimeter of an ellipse: the package used Ramanujan's second
  approximation, whose own error is 2e-11 for a = 5, b = 3, 1.2e-5 for a = 10, b = 1 and 2.4e-4 for a = 100, b = 1 (registered
  as `ACCURACY` known failures). Since phase 10 the perimeter is computed with the arithmetic-geometric mean and agrees with the
  oracle to 1e-15 for every shape tried (including a:b = 1e6:1 and a circle).
- The largest relative errors of the correctness checks are 8.9e-15
  (`c05_misc:isodynamic_OX15_OX16`), 5.0e-15 (`c02_olympic:df_Mbx`, Droz-Farny) and 3.0e-15
  (`c05_misc:mixtilinear_rA`); the scale sweep never exceeds 1.1e-15, at any scale between 1e-9 and 1e9. The
  Euler-line and Feuerbach identities (value 0) hold to 2.2e-15 absolute for objects of size 1.
- The suite checks **well-conditioned** configurations. Near-degenerate inputs (almost parallel lines, almost
  collinear points, very flat triangles) lose digits in proportion to the condition number; the relative tolerances
  of phase 3 decide *when a configuration is called degenerate*, they do not improve the conditioning.
- Numbers printed by `\GeoVal` are rounded to `l3fp`'s 16 digits and then to the display format of `\GeoPrint`; the
  figures above are for the full values written by the `\QA` macro.

Reproduce: `python qa/accuracy.py` (about 40 s).
