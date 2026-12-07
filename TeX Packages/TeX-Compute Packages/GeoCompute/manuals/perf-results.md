# Before / after, phase 5 (task 5.6)

A = the package of phase 4 (commit `16388e4`), B = the phase 5 working tree. Interleaved A/B pairs
(`python bench/compare.py --a <phase 4 fastgeo.sty> -k <scenario> --pairs N`), pdflatex. Raw output:
`bench/results/phase5-raw.txt`. Absolute times differ by 2-3x between sessions; the ratio of interleaved runs is the
reliable figure.

| scenario | pairs | A median s | B median s | A/B | per-pair B/A (min .. max) | pool characters A -> B |
|---|---:|---:|---:|---:|---|---|
| B1 10 triangles | 3 | 6.41 | 1.63 | 3.9 | 0.247 .. 0.262 | 384,353 -> 178,076 |
| B1 40 triangles | 2 | 45.01 | 9.28 | 4.9 | 0.200 .. 0.212 | 1,340,093 -> 493,292 |
| B2 250 triangles, same ids | 3 | 293.02 | 93.41 | 3.1 | 0.312 .. 0.509 | 104,997 -> 86,050 |
| B3 `\GeoOptimize`, 30 steps | 2 | 65.55 | 13.71 | 4.8 | 0.178 .. 0.251 | 106,048 -> 86,412 |
| B3b `\GeoOptimize`, body with `objects=core` | 1 | - | 1.71 | - | - | -> 77,782 |
| B4 200 points/circles/lines | 3 | 1.89 | 1.94 | 0.97 | 0.987 .. 1.031 | 255,099 -> 256,392 |
| B5 example vmo_2024 | 3 | 2.22 | 2.21 | 1.0 | 0.966 .. 1.001 | 645,367 -> 623,911 |
| B5 example feuerbach | 3 | 12.68 | 2.78 | 4.6 | 0.215 .. 0.244 | 975,388 -> 664,103 |

Other measurements (single runs, not paired):

- 250 triangles with **distinct** ids: 35 s and 2.61 M of 5.44 M pool characters; 500: 144 s and 5.18 M (compiles);
  600: pool exhausted (errors). Before: about 175 triangles.
- 400 scopes after 400 objects: 27.7 s (phase 4) against 0.8 s.

## Targets of the plan

| target | result |
|---|---|
| B1 (N = 40) at least 3 times faster | **met**: 4.9 times |
| 47/47 examples unchanged | **met**: 60 documents identical to the golden outputs (28 of 119 triangles completed on demand) |
| B1 with 250 distinct ids does not exhaust the pool | **met** (2.61 M of 5.44 M); the proposed "at least 1,000" was **not** reached: the ceiling is about 520 |
| B3 at most 10 s | **not met with the default body** (13.7 s); **met** with `objects=core` (1.7 s) |
| After `\GeoScopeEnd`, `\GeoVal` gives `nan` | met (since phase 2; now also for lean-triangle marks) |
| No regression on the examples, every unmet target stated | B4 and vmo_2024 unchanged (ratio 0.97-1.0); the unmet targets are the two lines above |
