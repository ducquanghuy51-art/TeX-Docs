# Benchmark `baseline`

- Date: 2026-11-10T07:17:37
- Package: `fastgeo.sty` (sha256 `b1059f5f63b840d8…`)
- Machine: Intel(R) Core(TM) i7-14700F / 28 logical cores / 63.7 GB / Windows-11-10.0.26200-SP0
- TeX: pdfTeX 3.141592653-2.6-1.40.28 (TeX Live 2025)

| Scenario | Runs | Median s | Min s | Max s | CPU load before | String chars | Strings | Multiletter cs | TeX errors | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| B0a_article_only | 3 | 0.48 | 0.48 | 0.49 | 6.0 % | 7,769 | 421 | 29,150 | 0 |  |
| B0b_load_only | 3 | 0.58 | 0.56 | 0.61 | 5.0 % | 71,952 | 3,308 | 32,012 | 0 |  |
| B1_triangles_N001 | 3 | 0.90 | 0.89 | 0.90 | 11.0 % | 103,008 | 4,340 | 33,044 | 0 |  |
| B1_triangles_N010 | 3 | 6.30 | 5.58 | 6.57 | 21.0 % | 381,340 | 13,548 | 42,252 | 0 |  |
| B1_triangles_N040 | 3 | 45.09 | 44.34 | 46.27 | 16.0 % | 1,337,080 | 44,268 | 72,972 | 0 |  |
| B1_triangles_N100 | 1 | 143.44 | 143.44 | 143.44 | 10.0 % | 3,249,584 | 105,708 | 134,412 | 0 | single run |
| B1_triangles_N200 | 1 | 199.30 | 199.30 | 199.30 | 3.0 % | 5,435,982 | 173,806 | 202,514 | 2 | **TeX capacity exceeded: pool size=5435982**; single run |
| B2_triangles_reuse_N250 | 1 | 108.95 | 108.95 | 108.95 | 21.0 % | 101,984 | 4,340 | 33,044 | 0 | single run |
| B3_optimize_30steps | 3 | 20.08 | 20.03 | 20.09 | 21.0 % | 103,035 | 4,339 | 33,043 | 0 |  |
| B4_objects_N200 | 3 | 1.86 | 1.83 | 1.86 | 7.0 % | 252,086 | 10,898 | 39,602 | 0 |  |
| B5_example_vmo_2024 | 3 | 2.12 | 2.12 | 2.13 | 24.0 % | 642,354 | 29,067 | 57,330 | 0 |  |
| B5_example_feuerbach | 3 | 5.45 | 5.44 | 5.45 | 20.0 % | 972,375 | 35,865 | 64,161 | 0 |  |

## Derived figures

Package load alone: 0.09 s over a bare article (64,183 string characters).

| N distinct triangles | Time above load (s) | s per triangle | String chars per triangle |
|---|---|---|---|
| 1 | 0.33 | 0.325 | 31,056 |
| 10 | 5.73 | 0.573 | 30,939 |
| 40 | 44.51 | 1.113 | 31,628 |
| 100 | 142.87 | 1.429 | 31,776 |

With the SAME ids reused 250 times: 0.433 s per triangle, 30,032 string characters in total (single run; the other processes of the machine were not controlled beyond the CPU load shown above).
