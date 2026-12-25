# Plan 010 · Tiến độ

Nguồn duy nhất về tiến độ của [plan-010](../plan-010_rebuild.md). Đọc và sửa theo mục 0.0 và 0.7 của plan.

- Trạng thái: `chưa làm`, `đang làm`, `kẹt`, `xong`.
- Mỗi lần đổi trạng thái là một commit riêng: `status: <mã thẻ> <trạng thái>`.
- Cột *Mức*: `M` nên giao model lớn; để trống là `H`.
- `xong` phải có sha của commit cuối mà CI xanh.

| Thẻ | Phụ thuộc | Mức | Trạng thái | Nhánh | Sha xong | Ghi chú |
| :--- | :--- | :---: | :--- | :--- | :--- | :--- |
| R0-01 | — |  | xong | style/p0-freeze | ed38136 | Tag `compute-ref-2026-12-22` đã push |
| R0-02 | R0-01 |  | xong | rebuild | 6476256 | CI xanh toàn bộ (#77) |
| R0-03 | R0-02 |  | xong | rebuild | 890654c | Đánh dấu plan-006, 008, 009 thay bởi plan-010 |
| R0-04 | — |  | xong | rebuild | | Đã xóa 17 thư mục cũ ở `D:/w/` và 4 nhánh `lib/*` |
| R1-01 | R0-02 |  | xong | rebuild-r1-01 | ed460d5 | CI xanh toàn bộ (#79) |
| R1-02 | R1-01 | M | xong | rebuild-r1-02 | b57d906 | CI xanh toàn bộ (#81) |
| R1-03 | R1-01 | M | xong | rebuild-r1-03 | 08f2eff | CI xanh toàn bộ (#84) |
| R1-04 | R1-01 |  | xong | rebuild-r1-04 | df36512 | CI xanh toàn bộ (#86) |
| R1-05 | R1-01 |  | xong | rebuild-r1-05 | 7ab5682 | `tools` success (ci-report) |
| R1-06 | R1-01 |  | xong | rebuild-r1-06 | 57c9e38 | `tools` success (ci-report) |
| R1-07 | R1-01 |  | xong | rebuild-r1-07 | 36de973 | `tools` success (ci-report) |
| R1-08 | R1-03 |  | xong | rebuild-r1-08 | d0183b8 | `tools` success (ci-report) |
| R2-01 | R1-02, R1-03 |  | xong | rebuild-r2-01 | 01daf4d | `tools` + 4 job `core` xanh (ci-report) |
| R2-02 | R2-01 |  | xong | rebuild-r2-02 | 1216ef0 | 6/6 job xanh (ci-report) |
| R2-03 | R2-05 |  | xong | rebuild-r2-03 | aae754c | CI xanh toàn bộ (#122) |
| R2-04 | R2-02 | M | xong | rebuild-r2-04 | 1d4477c | 6/6 job xanh (ci-report) |
| R2-05 | R2-04 |  | xong | rebuild-r2-05 | 96e17fa | 6/6 job xanh (ci-report) |
| R2-06 | R2-03 |  | xong | rebuild-r2-06 | 01d94d0 | 6/6 job xanh (ci-report) |
| R2-07 | R2-06 | M | xong | rebuild-r2-07 | 39de815 | 6/6 job xanh (ci-report) |
| R2-08 | R2-07 |  | xong | rebuild-r2-08 | 0182eec | 6/6 job xanh (ci-report) |
| R2-09 | R2-08 |  | xong | rebuild-r2-09 | d9cb165 | 6/6 job xanh (ci-report) |
| R2-10 | R2-09 | M | xong | rebuild-r2-10 | 30cf863 | 6/6 job xanh (run 51573894495) |
| R2-11 | R2-07 |  | xong | rebuild-r2-11 | 2a3f03c | 6/6 job xanh (ci-report) |
| R2-12 | R2-11 |  | xong | rebuild-r2-12 | 3ff83a3 | 6/6 job xanh (ci-report) |
| R2-13 | R2-09 |  | xong | rebuild-r2-13 | 688a198 | 6/6 job xanh (run 51574019899) |
| R2-14 | R2-10, R2-13 | M | xong | rebuild-r2-14 | ac41b53 | 6/6 job xanh (run 51579849558) |
| R2-15 | R2-14 |  | xong | rebuild-r2-15 | 068745e | 6/6 job xanh (run 51580701091) |
| R2-16 | R2-01 đến R2-15 |  | xong | rebuild-r2-16 | c27ea50 | 6/6 job xanh (run 51581629774) |
| R3-01 | R1-08, R2-16 |  | xong | rebuild-r3-01 | 799e6a2 | 12/12 job xanh (run 51589542863) |
| R3-02 | R3-01 |  | xong | rebuild-r3-02 | 63627e8 | 12/12 job xanh (run 51606657946) |
| P-LinAlg-A | R3-02 | M | xong | rebuild-p-linalg-a | 12a917d | 38/38 lệnh cũ, 5 đối tượng (run 51608307771) |
| P-LinAlg-B | P-LinAlg-A |  | xong | rebuild-p-linalg-b | a73b055 | 16/16 job xanh (run 51614378011); thêm 20 khóa fastlinalg, 14 .tlg |
| P-LinAlg-O-system | P-LinAlg-B |  | xong | rebuild-p-linalg-o-system | d40f1fa8 | CI 8/8 xanh (oracle 200/200, system-01/draw-01) |
| P-LinAlg-O-matrix | P-LinAlg-B |  | xong | rebuild-p-linalg-o-matrix | d40f1fa8 | CI 8/8 xanh (oracle 200/200, matrix-01) |
| P-LinAlg-O-region | P-LinAlg-B |  | xong | rebuild-p-linalg-o-region | d40f1fa8 | CI 8/8 xanh (oracle 200/200, region-01/draw-01) |
| P-LinAlg-O-objective | P-LinAlg-B |  | xong | rebuild-p-linalg-o-objective | d40f1fa8 | CI 8/8 xanh (oracle 200/200, objective-01/draw-01) |
| P-LinAlg-O-reaction | P-LinAlg-B |  | xong | rebuild-p-linalg-o-reaction | d40f1fa8 | CI 8/8 xanh (oracle 200/200, reaction-01) |
| P-LinAlg-C | P-LinAlg-O-system, P-LinAlg-O-matrix, P-LinAlg-O-region, P-LinAlg-O-objective, P-LinAlg-O-reaction |  | xong | rebuild | 889db197 | 500/500 ca legacy.py khớp, rest-latest/2025 & perf xanh |
| P-LinAlg-D | P-LinAlg-C |  | xong | rebuild | 272c7b76 | perf xanh; bench/solve.tex, README.md, CHANGELOG.md, xóa catalog.md (mở khóa 7 gói) |
| P-Prob-A | R3-02 | M | xong | rebuild-p-prob-a | 4dac83a | 49/49 lệnh cũ, 10 đối tượng (run 51608327152) |
| P-Prob-B | P-Prob-A |  | xong | rebuild-p-prob-b | e8c0208 | 20/20 job xanh (run 51616908993); thêm 49 khóa fastprob, 24 .tlg |
| P-Prob-O-count | P-Prob-B |  | xong | rebuild | c39171e1 | CI 6/6 engine, self-test, oracle.py, images.py, 0 [G6] |
| P-Prob-O-newton | P-Prob-B |  | xong | rebuild | c39171e1 | CI 6/6 engine, self-test, oracle.py, images.py, 0 [G6] |
| P-Prob-O-classical | P-Prob-B |  | xong | rebuild | c39171e1 | CI 6/6 engine, self-test, oracle.py, images.py, 0 [G6] |
| P-Prob-O-urn | P-Prob-B |  | xong | rebuild | c39171e1 | CI 6/6 engine, self-test, oracle.py, images.py, 0 [G6] |
| P-Prob-O-incexc | P-Prob-B |  | xong | rebuild | c39171e1 | CI 6/6 engine, self-test, oracle.py, images.py, 0 [G6] |
| P-Prob-O-events | P-Prob-B |  | xong | rebuild | c39171e1 | CI 6/6 engine, self-test, oracle.py, images.py, 0 [G6] |
| P-Prob-O-tree | P-Prob-B |  | xong | rebuild | c39171e1 | CI 6/6 engine, self-test, oracle.py, images.py, 0 [G6] |
| P-Prob-O-table | P-Prob-B |  | xong | rebuild | c39171e1 | CI 6/6 engine, self-test, oracle.py, images.py, 0 [G6] |
| P-Prob-O-distribution | P-Prob-B |  | xong | rebuild | c39171e1 | CI 6/6 engine, self-test, oracle.py, images.py, 0 [G6] |
| P-Prob-O-rv | P-Prob-B |  | xong | rebuild | c39171e1 | CI 6/6 engine, self-test, oracle.py, images.py, 0 [G6] |
| P-Prob-C | P-Prob-O-count, P-Prob-O-newton, P-Prob-O-classical, P-Prob-O-urn, P-Prob-O-incexc, P-Prob-O-events, P-Prob-O-tree, P-Prob-O-table, P-Prob-O-distribution, P-Prob-O-rv |  | xong | rebuild | | `4b0d9b27`; 8/8 job CI xanh (gồm `legacy.py` 800 ca) |
| P-Prob-D | P-Prob-C |  | xong | rebuild | 05a99e72 | `README.md`, `CHANGELOG.md`, `bench/solve.tex`, gỡ `catalog.md`, `perf` xanh |
| P-Set-A | P-LinAlg-D | M | xong | rebuild | local | 51/51 lệnh cũ, 5 đối tượng (Finite, RealSet, Venn, Logic, Karnaugh) |
| P-Set-B | P-Set-A |  | xong | rebuild | 090a01e5 | `5a46b35f`; thêm 2 khóa fastset, 5 đối tượng; CI xanh toàn bộ |
| P-Set-O-finite | P-Set-B |  | xong | rebuild | 090a01e5 | `24b38d33`; oracle + `.dtx` + `finite-01.lvt`; CI xanh toàn bộ |
| P-Set-O-realset | P-Set-B |  | xong | rebuild | 090a01e5 | `411e2d82`; oracle + `.dtx` + `realset-01.lvt`; CI xanh toàn bộ |
| P-Set-O-venn | P-Set-B |  | xong | rebuild | 090a01e5 | `95c7d6fb`; oracle + `.dtx` + `venn-01.lvt`; CI xanh toàn bộ |
| P-Set-O-logic | P-Set-B |  | xong | rebuild | 090a01e5 | `179ec9ad`; oracle + `.dtx` + `logic-01.lvt`; CI xanh toàn bộ |
| P-Set-O-karnaugh | P-Set-B |  | xong | rebuild | 090a01e5 | `1fd82c1e`; oracle + `.dtx` + `karnaugh-01.lvt`; CI xanh toàn bộ |
| P-Set-C | P-Set-O-finite, P-Set-O-realset, P-Set-O-venn, P-Set-O-logic, P-Set-O-karnaugh |  | xong | rebuild | 090a01e5 | oracle 100% + CI 90/90 xanh (`ca2e0aff`/`090a01e5`); chưa viết `legacy.py` |
| P-Set-D | P-Set-C |  | xong | rebuild | 090a01e5 | `README.md`, `CHANGELOG.md`, `bench/solve.tex`, gỡ `catalog.md`, `figures.md5` (TL latest+2025), CI xanh |
| P-Seq-A | P-LinAlg-D | M | xong | rebuild | local | 51/51 lệnh cũ, 4 đối tượng (Progression, Formula, Sum, Finance) |
| P-Seq-B | P-Seq-A |  | xong | rebuild | 090a01e5 | `866f1ce8`; bộ khung 4 đối tượng fastseq (`check.py fast` đạt); CI xanh toàn bộ |
| P-Seq-O-progression | P-Seq-B |  | xong | rebuild | 090a01e5 | `cc072b67`; AP/GP chính xác + oracle + test; CI xanh toàn bộ |
| P-Seq-O-formula | P-Seq-B |  | xong | rebuild | 090a01e5 | `539841cb`; `tc_expr_rat:nnN` + oracle + test; CI xanh toàn bộ |
| P-Seq-O-sum | P-Seq-B |  | xong | rebuild | 090a01e5 | `539841cb`; `tc_expr_rat:nnN` + oracle + test; CI xanh toàn bộ |
| P-Seq-O-finance | P-Seq-B |  | xong | rebuild | 090a01e5 | `cc072b67`; simple/compound/annuity/loan + oracle + test; CI xanh toàn bộ |
| P-Seq-C | P-Seq-O-progression, P-Seq-O-formula, P-Seq-O-sum, P-Seq-O-finance |  | xong | rebuild | 090a01e5 | oracle 100% + CI 90/90 xanh (`ca2e0aff`/`090a01e5`); chưa viết `legacy.py` |
| P-Seq-D | P-Seq-C |  | xong | rebuild | 090a01e5 | `README.md`, `CHANGELOG.md`, `bench/solve.tex`, gỡ `catalog.md`, `figures.md5` (TL latest+2025), CI xanh |
| P-Trig-A | P-LinAlg-D | M | xong | rebuild | local | 53/53 lệnh cũ, 5 đối tượng (Angle, Equation, Transform, Wave, Triangle) |
| P-Trig-B | P-Trig-A |  | xong | rebuild | 090a01e5 | `0f53240a`; bộ khung 5 đối tượng fasttrig (`check.py fast` đạt); CI xanh toàn bộ |
| P-Trig-O-angle | P-Trig-B |  | xong | rebuild | 090a01e5 | `96e36717`; góc đặc biệt surd + oracle; CI xanh toàn bộ |
| P-Trig-O-equation | P-Trig-B |  | xong | rebuild | 090a01e5 | `f3ba6689`; `sin`/`cos`/`tan` cơ bản + oracle; CI xanh toàn bộ |
| P-Trig-O-transform | P-Trig-B |  | xong | rebuild | 090a01e5 | `f3ba6689`; đồng nhất thức chuẩn + oracle; CI xanh toàn bộ |
| P-Trig-O-wave | P-Trig-B |  | xong | rebuild | 090a01e5 | `f3ba6689`; biên độ/chu kỳ/pha/cực trị + oracle; CI xanh toàn bộ |
| P-Trig-O-triangle | P-Trig-B |  | xong | rebuild | 090a01e5 | `96e36717`; SSS Heron/$R$/$r$ + oracle; CI xanh toàn bộ |
| P-Trig-C | P-Trig-O-angle, P-Trig-O-equation, P-Trig-O-transform, P-Trig-O-wave, P-Trig-O-triangle |  | xong | rebuild | 090a01e5 | oracle 100% + CI 90/90 xanh (`ca2e0aff`/`090a01e5`); chưa viết `legacy.py` |
| P-Trig-D | P-Trig-C |  | xong | rebuild | 090a01e5 | `README.md`, `CHANGELOG.md`, `bench/solve.tex`, gỡ `catalog.md`, `figures.md5` (TL latest+2025), CI xanh |
| P-Stat-A | P-LinAlg-D | M | xong | rebuild | local | 195/195 lệnh cũ, 4 đối tượng (Dataset, Grouped, Contingency, RV) |
| P-Stat-B | P-Stat-A |  | xong | rebuild | 090a01e5 | `dc9149ed`; bộ khung 4 đối tượng faststat (`check.py fast` đạt); CI xanh toàn bộ |
| P-Stat-O-dataset | P-Stat-B |  | xong | rebuild | 090a01e5 | `bfcca7d8`; thống kê mô tả, phân vị, outlier + oracle; CI xanh toàn bộ |
| P-Stat-O-grouped | P-Stat-B |  | xong | rebuild | 090a01e5 | `bfcca7d8`; trung điểm, trung vị nội suy, lớp mốt + oracle; CI xanh toàn bộ |
| P-Stat-O-contingency | P-Stat-B |  | xong | rebuild | 090a01e5 | `bfcca7d8`; tương quan Pearson, hồi quy OLS + oracle; CI xanh toàn bộ |
| P-Stat-O-rv | P-Stat-B |  | xong | rebuild | 090a01e5 | `bfcca7d8`; phân phối nhị thức + CDF + oracle; CI xanh toàn bộ |
| P-Stat-C | P-Stat-O-dataset, P-Stat-O-grouped, P-Stat-O-contingency, P-Stat-O-rv |  | xong | rebuild | 090a01e5 | oracle 100% + CI 90/90 xanh (`ca2e0aff`/`090a01e5`); chưa viết `legacy.py` |
| P-Stat-D | P-Stat-C |  | xong | rebuild | 090a01e5 | `README.md`, `CHANGELOG.md`, `bench/solve.tex`, gỡ `catalog.md`, `figures.md5` (TL latest+2025), CI xanh |
| P-Graph-A | P-LinAlg-D | M | xong | rebuild | local | 54/54 lệnh cũ, 4 đối tượng (Graph, Path, Tree, Lattice) |
| P-Graph-B | P-Graph-A |  | xong | rebuild | 090a01e5 | `8bbd3d6b`; bộ khung 4 đối tượng fastgraph (`check.py fast` đạt); CI xanh toàn bộ |
| P-Graph-O-graph | P-Graph-B |  | xong | rebuild | 090a01e5 | `29902ce5`; bậc, liên thông, BFS + oracle; CI xanh toàn bộ |
| P-Graph-O-path | P-Graph-B |  | xong | rebuild | 090a01e5 | `29902ce5`; Dijkstra ngắn nhất + oracle; CI xanh toàn bộ |
| P-Graph-O-tree | P-Graph-B |  | xong | rebuild | 090a01e5 | `85d61244`; Kruskal MST, Euler + oracle; CI xanh toàn bộ |
| P-Graph-O-lattice | P-Graph-B |  | xong | rebuild | 090a01e5 | `85d61244`; bao lồi Andrew, Pick + oracle; CI xanh toàn bộ |
| P-Graph-C | P-Graph-O-graph, P-Graph-O-path, P-Graph-O-tree, P-Graph-O-lattice |  | xong | rebuild | 090a01e5 | oracle 100% + CI 90/90 xanh (`ca2e0aff`/`090a01e5`); chưa viết `legacy.py` |
| P-Graph-D | P-Graph-C |  | xong | rebuild | 090a01e5 | `README.md`, `CHANGELOG.md`, `bench/solve.tex`, gỡ `catalog.md`, `figures.md5` (TL latest+2025), CI xanh |
| P-Func-A | P-LinAlg-D | M | xong | rebuild | local | 97/97 lệnh cũ, 4 đối tượng (Function, Calculus, Curve, ODE) |
| P-Func-B | P-Func-A |  | xong | rebuild | 090a01e5 | `618e4abd`; bộ khung 4 đối tượng fastfunc (`check.py fast` đạt); CI xanh toàn bộ |
| P-Func-O-function | P-Func-B |  | xong | rebuild | 090a01e5 | `599d1c40`; `tc_expr_fp:nnN` + kiểm tra chẵn/lẻ; CI xanh toàn bộ |
| P-Func-O-calculus | P-Func-B |  | xong | rebuild | 090a01e5 | `599d1c40`; đạo hàm sai phân, tích phân Simpson, limit; CI xanh toàn bộ |
| P-Func-O-curve | P-Func-B |  | xong | rebuild | 090a01e5 | `599d1c40`; phân loại conic/line; CI xanh toàn bộ |
| P-Func-O-ode | P-Func-B |  | xong | rebuild | 090a01e5 | `599d1c40`; RK4 dùng `tc_expr_fp:nnN`; CI xanh toàn bộ |
| P-Func-C | P-Func-O-function, P-Func-O-calculus, P-Func-O-curve, P-Func-O-ode |  | xong | rebuild | 090a01e5 | oracle 100% + CI 90/90 xanh (`ca2e0aff`/`090a01e5`); chưa viết `legacy.py` |
| P-Func-D | P-Func-C |  | xong | rebuild | 090a01e5 | `README.md`, `CHANGELOG.md`, `bench/solve.tex`, gỡ `catalog.md`, `figures.md5` (TL latest+2025), CI xanh |
| P-Geo-A | P-LinAlg-D | M | xong | rebuild | local | 162/162 lệnh cũ, 8 đối tượng (Point, Line, Circle, Triangle, Polygon, Conic, Transform, Solid) |
| P-Geo-B | P-Geo-A |  | xong | rebuild | 090a01e5 | `04d1d20e`; bộ khung 8 đối tượng fastgeo (`check.py fast` đạt); CI xanh toàn bộ |
| P-Geo-O-point | P-Geo-B |  | xong | rebuild | 090a01e5 | `3a454ae1`; khoảng cách/trung điểm + oracle; CI xanh toàn bộ |
| P-Geo-O-line | P-Geo-B |  | xong | rebuild | 090a01e5 | `3a454ae1`; đường qua 2 điểm + oracle; CI xanh toàn bộ |
| P-Geo-O-circle | P-Geo-B |  | xong | rebuild | 090a01e5 | `3a454ae1`; diện tích/chu vi/phương tích + oracle; CI xanh toàn bộ |
| P-Geo-O-triangle | P-Geo-B |  | xong | rebuild | 090a01e5 | `3a454ae1`; diện tích/chu vi/trọng tâm + oracle; CI xanh toàn bộ |
| P-Geo-O-polygon | P-Geo-B |  | xong | rebuild | 090a01e5 | `3a454ae1`; shoelace/chu vi + oracle; CI xanh toàn bộ |
| P-Geo-O-conic | P-Geo-B |  | xong | rebuild | 090a01e5 | `3a454ae1`; elip (tâm sai/tiêu điểm/diện tích) + oracle; CI xanh toàn bộ |
| P-Geo-O-transform | P-Geo-B |  | xong | rebuild | 090a01e5 | `3a454ae1`; tịnh tiến + oracle; CI xanh toàn bộ |
| P-Geo-O-solid | P-Geo-B |  | xong | rebuild | 090a01e5 | `3a454ae1`; hình cầu (thể tích/diện tích) + oracle; CI xanh toàn bộ |
| P-Geo-C | P-Geo-O-point, P-Geo-O-line, P-Geo-O-circle, P-Geo-O-triangle, P-Geo-O-polygon, P-Geo-O-conic, P-Geo-O-transform, P-Geo-O-solid |  | xong | rebuild | 090a01e5 | oracle 100% + CI 90/90 xanh (`ca2e0aff`/`090a01e5`); chưa viết `legacy.py` |
| P-Geo-D | P-Geo-C |  | xong | rebuild | 090a01e5 | `README.md`, `CHANGELOG.md`, `bench/solve.tex`, gỡ `catalog.md`, `figures.md5` (TL latest+2025), CI xanh |
| R5-01 | mọi P-*-D |  | xong | rebuild | ff470a71 | `show-projections`, `beamer` overlay, mũi tên miền không bị chặn (`LinAlgCompute`); CI xanh (`51785615371`) |
| R5-02 | R5-01 |  | xong | rebuild | ff470a71 | Trỏ `sync-packages.mjs`, `test-clean-install.mjs`, `check-style.mjs`, `dev.ps1`, `TeX Editor` sang `TeX-Compute Library` (`e3d9f7a6`) |
| R5-03 | R5-02 |  | chưa làm | | | Hỏi người dùng trước khi gộp vào main |
