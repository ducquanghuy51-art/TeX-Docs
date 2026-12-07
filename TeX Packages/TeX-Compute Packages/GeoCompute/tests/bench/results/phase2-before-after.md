# Phase 2: before/after benchmark

`A` = fastgeo.sty at commit 1b5ca93 (end of phase 1); `B` = working tree with the phase 2 changes.

## Interleaved pairs (A, B, A, B, ...), `bench/compare.py`: the numbers to trust

| Scenario | Pairs | A median (s) | B median (s) | B / A | Per-pair B/A (min .. max) | String chars A -> B |
|---|---|---|---|---|---|---|
| B1: 10 triangles | 5 | 3.83 | 3.80 | 0.991 | 0.713 .. 1.012 | 381,598 -> 382,988 |
| B1: 40 triangles | 3 | 41.87 | 39.12 | 0.934 | 0.934 .. 0.990 | 1,337,338 -> 1,338,728 |
| B4: 200 points + 200 circles + 199 lines | 5 | 1.88 | 1.92 | 1.020 | 0.989 .. 1.034 | 252,344 -> 253,734 |
| B3: `\GeoOptimize`, 30 steps | 3 | 65.39 | 58.09 | 0.888 | 0.640 .. 2.326 | 103,293 -> 104,683 |
| B5: VMO 2024 (many `\GeoVal`) | 5 | 2.16 | 2.17 | 1.006 | 0.992 .. 1.013 | 642,612 -> 644,002 |
| B5: Feuerbach | 5 | 12.68 | 11.69 | 0.922 | 0.764 .. 1.891 | 972,633 -> 974,023 |

Reading: no consistent change. `\GeoOptimize` is inconclusive: this scenario took 20 s in the previous session and 58-65 s now,
with per-pair ratios from 0.64 to 2.33, so the machine was too busy for a reliable figure; there is no sign of a slowdown. The largest ratio with a tight spread is B4 (+2.0%, pairs within -1% .. +3%); the slow
Feuerbach pairs are dominated by noise (one pair at 1.89). String characters grow by 1,390 (0.14% of the larger
documents): the new messages and helper functions.

## The first, non-interleaved measurement is NOT usable (kept for the record)

Running all A scenarios and then all B scenarios gave B/A = 1.12 (10 triangles), 1.56 (40 triangles), 1.15
(`\GeoOptimize`), 1.00 (B4), 1.00 (VMO 2024) and 0.49 (Feuerbach). Ratios on both sides of 1 for the same code
path, and the interleaved re-measurement above, show that this was machine noise (absolute times were also 2-3x
higher than in the phase 1 session). Raw results: `bench/results/phase2/`.
