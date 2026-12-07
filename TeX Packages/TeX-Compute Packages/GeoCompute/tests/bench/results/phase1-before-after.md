# Phase 1: before/after benchmark (same session, same machine)

`before` = fastgeo.sty at commit 84a7c78; `after` = working tree with the phase 1 changes. Each pair was run back to back; 3 runs each, median reported.

| Scenario | Before (s) | After (s) | Change | String chars before | String chars after |
|---|---|---|---|---|---|
| B1_triangles_N010 | 3.79 | 3.79 | -0.1% | 381,340 | 381,598 |
| B1_triangles_N040 | 14.19 | 14.23 | +0.2% | 1,337,080 | 1,337,338 |
| B3_optimize_30steps | 20.45 | 20.48 | +0.1% | 103,035 | 103,293 |
| B4_objects_N200 | 1.86 | 1.96 | +5.1% | 252,086 | 252,344 |
| B5_example_vmo_2024 | 2.18 | 2.16 | -0.9% | 642,354 | 642,612 |
| B5_example_feuerbach | 5.48 | 5.47 | -0.1% | 972,375 | 972,633 |

B4 first showed +5.1%; re-measured interleaved (3 pairs x 3 runs): before 1.87 / 1.87 / 1.89 s, after 1.88 / 1.87 / 1.86 s, i.e. no measurable difference.

Absolute times in this session are about 3x lower than in the phase 0 baseline (e.g. 40 triangles: 14 s here, 45 s then);
this is the session-to-session variability noted in the phase 0 report, which is why only same-session pairs are compared.
