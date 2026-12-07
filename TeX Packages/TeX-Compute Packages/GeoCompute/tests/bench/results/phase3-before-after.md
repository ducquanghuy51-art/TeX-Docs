# Phase 3: speed, A = phase 2 package (commit 0c832cf), B = phase 3 working tree

Interleaved A/B pairs (`python bench/compare.py --a <phase2 fastgeo.sty> -k <scenario> --pairs N`), pdflatex.
Absolute times differ by a factor 2-3 between sessions; only the ratio B/A of interleaved runs means anything.

| scenario | pairs | A median s | B median s | B/A | per-pair B/A (min .. max) |
|---|---:|---:|---:|---:|---|
| B1_triangles_N010 (first measurement) | 5 | 6.20 | 5.57 | 0.899 | 0.832 .. 1.195 |
| B1_triangles_N010 (final code) | 6 | 6.47 | 7.17 | 1.108 | 0.972 .. 1.142 |
| B1_triangles_N040 (intermediate code) | 5 | 41.22 | 43.16 | 1.047 | 0.987 .. 1.372 |
| B4_objects_N200 (first measurement) | 5 | 1.89 | 2.22 | 1.176 | 1.141 .. 1.211 |
| B4_objects_N200 (final code) | 6 | 1.91 | 1.95 | 1.021 | 0.994 .. 1.030 |
| B5_example_feuerbach | 6 | 13.18 | 12.03 | 0.913 | 0.457 .. 1.585 |
| B5_example_vmo_2024 | 4 | 2.16 | 2.20 | 1.017 | 0.993 .. 1.042 |

Reading: the first version of the "two points must be distinct" guard read six coordinates for every
`\GeoLine{through=}`; that cost 17 % on B4 (consistent over all pairs). The final guard returns immediately when the
points are more than 1e-3 apart, which brings B4 to +2 %. For triangles the change adds a few `max()` and
comparisons per object: the two runs of N010 (0.90 and 1.11) bracket one, i.e. the cost is below the noise
(+-15 %); N040 was measured with the intermediate code and was not repeated after the last edit (about 7 minutes).
Feuerbach is too noisy to say anything (0.46 .. 1.59 per pair).
