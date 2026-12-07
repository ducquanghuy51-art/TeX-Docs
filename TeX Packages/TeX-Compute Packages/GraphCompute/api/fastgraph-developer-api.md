# `fastgraph` (`GraphCompute`) — Tài liệu API Nhà phát triển (`Developer API` · `expl3`)

> **Gói:** `fastgraph` (`GraphCompute`) · **Phiên bản:** `v2.0.0` · **Cập nhật:** `2026-12-02`  
> **Kiến trúc:** `src/` (`23` tệp) + `drivers/` (`4` tệp) · **Tài liệu người dùng:** [fastgraph-user-api.md](./fastgraph-user-api.md)

## Mục lục

1. [Bản đồ Mã nguồn & DAG Nạp phẳng (`src/` + `drivers/`)](#dev-1-architecture)
2. [Kiến trúc Lưu trữ, Giao dịch & Vòng đời Đối tượng (`store`)](#dev-2-store-lifecycle)
3. [Giao diện Lập trình `expl3` & Hệ thống Khóa Nội bộ](#dev-3-expl3-api)
4. [Hợp đồng Truy xuất L5 & Giao tiếp Driver (`Backend ↔ Drivers`)](#dev-4-contracts)
5. [Hệ thống Chẩn đoán (`l3msg`), Tương thích & Mở rộng](#dev-5-diagnostics)
6. [Bảng Xác nhận Độ phủ & Quy trình Kiểm chứng (`QA`)](#dev-6-coverage)

---

<a id="dev-1-architecture"></a>
## 1. Bản đồ Mã nguồn & DAG Nạp phẳng (`src/` + `drivers/`)

### 1.1. Sơ đồ DAG Nạp phẳng & Phụ thuộc Mô-đun
```mermaid
flowchart TD
  K["fastgraph-kernel.sty"] --> P["fastgraph-parser.sty"]
  P --> S["fastgraph-store.sty"]
  S --> SV["fastgraph-services.sty"]
  SV --> C["fastgraph-core.sty + tree / analyze / algebra"]
  C --> ALG["10 mô-đun fastgraph-algo-*.sty + geo / lattice / grid"]
  ALG --> ACC["fastgraph-access.sty (\GraphVal, \GraphPrint, \GraphGet)"]
  ACC --> DRV["drivers/: table-driver / exam / tikz-driver (+ themes)"]
```

### 1.2. Bảng Phân rã Mô-đun Nguồn
Điểm vào `src/fastgraph.sty` nạp phẳng toàn bộ mô-đun theo DAG một chiều (không dùng `\file_input:n { src/... }` để đảm bảo `l3build check` và `l3build install` chạy độc lập).

| Tệp nguồn | Lệnh công khai | Hàm `expl3` công khai | Họ khóa `l3keys` |
|---|---:|---:|---|
| `src/fastgraph-access.sty` | 4 | 4 | `fastgraph / print`, `fastgraph / get` |
| `src/fastgraph-algebra.sty` | 1 | 1 | `fastgraph / algebra` |
| `src/fastgraph-algo-basic.sty` | 1 | 1 | `fastgraph / traverse` |
| `src/fastgraph-algo-coloring.sty` | 1 | 1 | `fastgraph / coloring` |
| `src/fastgraph-algo-euler.sty` | 1 | 1 | `fastgraph / euler` |
| `src/fastgraph-algo-extremal.sty` | 1 | 1 | `fastgraph / extremal` |
| `src/fastgraph-algo-flow.sty` | 1 | 1 | `fastgraph / flow` |
| `src/fastgraph-algo-hamilton.sty` | 1 | 1 | `fastgraph / hamilton` |
| `src/fastgraph-algo-matching.sty` | 1 | 1 | `fastgraph / matching` |
| `src/fastgraph-algo-mst.sty` | 1 | 1 | `fastgraph / mst` |
| `src/fastgraph-algo-path.sty` | 2 | 2 | `fastgraph / dijkstra`, `fastgraph / floydwarshall` |
| `src/fastgraph-algo-tournament.sty` | 1 | 1 | `fastgraph / tournament` |
| `src/fastgraph-analyze.sty` | 1 | 2 | `fastgraph / analyze` |
| `src/fastgraph-core.sty` | 2 | 2 | `fastgraph / new`, `fastgraph / transform` |
| `src/fastgraph-geo.sty` | 2 | 2 | `fastgraph / from-points`, `fastgraph / convex-hull` |
| `src/fastgraph-grid.sty` | 1 | 1 | `fastgraph / grid-tile` |
| `src/fastgraph-kernel.sty` | 6 | 33 | `fastgraph / setup` |
| `src/fastgraph-lattice.sty` | 2 | 2 | `fastgraph / lattice-polygon`, `fastgraph / farey` |
| `src/fastgraph-parser.sty` | 0 | 9 | — |
| `src/fastgraph-services.sty` | 0 | 4 | — |
| `src/fastgraph-store.sty` | 3 | 12 | — |
| `src/fastgraph-tree.sty` | 1 | 2 | `fastgraph / prufer` |
| `src/fastgraph.sty` | 0 | 0 | — |
| `drivers/fastgraph-exam.sty` | 3 | 5 | `fastgraph / true-false`, `fastgraph / print-true-false`, `fastgraph / short-answer` |
| `drivers/fastgraph-table-driver.sty` | 5 | 7 | `fastgraph / table-degrees`, `fastgraph / table-matrix`, `fastgraph / table-trace`, `fastgraph / table-euler`, `fastgraph / table-proof` |
| `drivers/fastgraph-tikz-driver.sty` | 9 | 11 | `fastgraph / tikz-draw`, `fastgraph / tikz-edges`, `fastgraph / tikz-highlight`, `fastgraph / tikz-vertices`, `fastgraph / tikz-step`, `fastgraph / tikz-tree`, `fastgraph / tikz-hull`, `fastgraph / tikz-grid`, `fastgraph / tikz-export` |
| `drivers/fastgraph-tikz-themes.code.tex` | 2 | 2 | `fastgraph / tikz-set`, `fastgraph / tikz-define-style` |

---

<a id="dev-2-store-lifecycle"></a>

### Hợp đồng Cú pháp & Khóa (`design-016`)

- Mọi `DocumentCommand` công khai dùng chữ ký `{ m O{} }` (đã loại bỏ hoàn toàn argspec `g` và cơ chế peek thủ công).
- `\GraphVal` khai báo bằng `\NewExpandableDocumentCommand { m }`.
- Mọi khóa `l3keys` công khai dùng `kebab-case`.

## 2. Kiến trúc Lưu trữ, Giao dịch & Vòng đời Đối tượng (`store`)

- **Tệp quản lý kho lưu trữ:** `src/fastgraph-store.sty`
- **Biến toàn cục đăng ký:** `\g__fastgraph_registry_prop`, `\g__fastgraph_uid_int`
- **Cơ chế Fail-Before-Commit:** Kiểm tra định danh (`[A-Za-z0-9_-]`), khóa bắt buộc, khóa lạ, xung đột ID và miền giá trị trên vùng đệm (`scratch`) trước khi ghi (commit) vào sổ đăng ký toàn cục.
- **Hàm điều phối kho (`store`):** `\fastgraph_store_get_scratch_handle:N`, `\fastgraph_store_get_kind:n`, `\fastgraph_store_begin_scratch:nN`, `\fastgraph_store_scratch_put:nn`, `\fastgraph_store_scratch_get:nN`, `\fastgraph_store_abort_scratch:`, `\fastgraph_store_commit:nn`, `\fastgraph_store_get_raw_expandable:nn`, `\fastgraph_store_get_prop:nnN`, `\fastgraph_store_put_committed:nnn`, `\fastgraph_store_verify_result_graph:nnN`, `\fastgraph_store_delete:n`

---

<a id="dev-3-expl3-api"></a>
## 3. Giao diện Lập trình `expl3` & Hệ thống Khóa Nội bộ

### `src/fastgraph-access.sty` — Hàm công khai (4)

- `\fastgraph_query_value:n`
- `\fastgraph_access_read_prop:nNN`
- `\fastgraph_query_print:nn`
- `\fastgraph_query_get:nn`

### `src/fastgraph-algebra.sty` — Hàm công khai (1)

- `\fastgraph_algebra_run:nn`

### `src/fastgraph-algo-basic.sty` — Hàm công khai (1)

- `\fastgraph_traverse_run:nn`

### `src/fastgraph-algo-coloring.sty` — Hàm công khai (1)

- `\fastgraph_coloring_run:nn`

### `src/fastgraph-algo-euler.sty` — Hàm công khai (1)

- `\fastgraph_euler_run:nn`

### `src/fastgraph-algo-extremal.sty` — Hàm công khai (1)

- `\fastgraph_extremal_run:nn`

### `src/fastgraph-algo-flow.sty` — Hàm công khai (1)

- `\fastgraph_flow_run:nn`

### `src/fastgraph-algo-hamilton.sty` — Hàm công khai (1)

- `\fastgraph_hamilton_run:nn`

### `src/fastgraph-algo-matching.sty` — Hàm công khai (1)

- `\fastgraph_matching_run:nn`

### `src/fastgraph-algo-mst.sty` — Hàm công khai (1)

- `\fastgraph_mst_run:nn`

### `src/fastgraph-algo-path.sty` — Hàm công khai (2)

- `\fastgraph_dijkstra_run:nn`
- `\fastgraph_floyd_warshall_run:nn`

### `src/fastgraph-algo-tournament.sty` — Hàm công khai (1)

- `\fastgraph_tournament_run:nn`

### `src/fastgraph-analyze.sty` — Hàm công khai (2)

- `\fastgraph_graph_analyze:nn`
- `\fastgraph_analyze_ensure_group:nn`

### `src/fastgraph-core.sty` — Hàm công khai (2)

- `\fastgraph_graph_new:nn`
- `\fastgraph_graph_transform:nn`

### `src/fastgraph-geo.sty` — Hàm công khai (2)

- `\fastgraph_geo_from_points:nn`
- `\fastgraph_geo_hull_run:nn`

### `src/fastgraph-grid.sty` — Hàm công khai (1)

- `\fastgraph_grid_tile_run:nn`

### `src/fastgraph-kernel.sty` — Hàm công khai (33)

- `\fastgraph_bigint_norm:n`
- `\fastgraph_bigint_sign:n`
- `\fastgraph_bigint_abs:n`
- `\fastgraph_bigint_neg:n`
- `\fastgraph_bigint_cmp:nn`
- `\fastgraph_bigint_add:nn`
- `\fastgraph_bigint_sub:nn`
- `\fastgraph_bigint_mul:nn`
- `\fastgraph_bigint_udiv:nn`
- `\fastgraph_bigint_umod:nn`
- `\fastgraph_bigint_divmod:nnNN`
- `\fastgraph_bigint_gcd:nn`
- `\fastgraph_rat_norm:nn`
- `\fastgraph_rat_add:nn`
- `\fastgraph_rat_neg:n`
- `\fastgraph_rat_sub:nn`
- `\fastgraph_rat_abs:n`
- `\fastgraph_rat_mul:nn`
- `\fastgraph_rat_div:nn`
- `\fastgraph_rat_cmp:nn`
- `\fastgraph_rat_to_fp:n`
- `\fastgraph_rat_parse:nN`
- `\fastgraph_linalg_det_rat:nN`
- `\fastgraph_cyclotomic_reduce:nnNN`
- `\fastgraph_heap_clear:`
- `\fastgraph_heap_push:nnn`
- `\fastgraph_heap_pop:NNN`
- `\fastgraph_dsu_init:n`
- `\fastgraph_dsu_find:nN`
- `\fastgraph_dsu_union:nnN`
- `\fastgraph_dsu_format_sets:NN`
- `\fastgraph_prng_seed:n`
- `\fastgraph_prng_next_int:nnN`

### `src/fastgraph-lattice.sty` — Hàm công khai (2)

- `\fastgraph_lattice_polygon_run:nn`
- `\fastgraph_lattice_farey_run:nn`

### `src/fastgraph-parser.sty` — Hàm công khai (9)

- `\fastgraph_parser_validate_id:nN`
- `\fastgraph_parser_extract_id_key:nNN`
- `\fastgraph_dispatch_target_keys:nnnN`
- `\fastgraph_parser_parse_vertices:nNN`
- `\fastgraph_parser_parse_edges:nnNN`
- `\fastgraph_parser_parse_matrix:nnnNN`
- `\fastgraph_parser_parse_points:nNN`
- `\fastgraph_parser_parse_labels:nNN`
- `\fastgraph_parser_parse_preset_spec:nNNN`

### `src/fastgraph-services.sty` — Hàm công khai (4)

- `\fastgraph_services_compute_degrees:N`
- `\fastgraph_services_apply_layout:nnnnN`
- `\fastgraph_services_trace_init:nN`
- `\fastgraph_services_trace_add:NnnN`

### `src/fastgraph-store.sty` — Hàm công khai (12)

- `\fastgraph_store_get_scratch_handle:N`
- `\fastgraph_store_get_kind:n`
- `\fastgraph_store_begin_scratch:nN`
- `\fastgraph_store_scratch_put:nn`
- `\fastgraph_store_scratch_get:nN`
- `\fastgraph_store_abort_scratch:`
- `\fastgraph_store_commit:nn`
- `\fastgraph_store_get_raw_expandable:nn`
- `\fastgraph_store_get_prop:nnN`
- `\fastgraph_store_put_committed:nnn`
- `\fastgraph_store_verify_result_graph:nnN`
- `\fastgraph_store_delete:n`

### `src/fastgraph-tree.sty` — Hàm công khai (2)

- `\fastgraph_tree_from_prufer:nn`
- `\fastgraph_tree_encode_prufer:nN`

### `drivers/fastgraph-exam.sty` — Hàm công khai (5)

- `\fastgraph_driver_capture_begin:`
- `\fastgraph_driver_capture_end:`
- `\fastgraph_exam_build_true_false:nn`
- `\fastgraph_exam_print_true_false:nn`
- `\fastgraph_exam_format_short_answer:nn`

### `drivers/fastgraph-table-driver.sty` — Hàm công khai (7)

- `\fastgraph_driver_capture_begin:`
- `\fastgraph_driver_capture_end:`
- `\fastgraph_table_degrees:nn`
- `\fastgraph_table_matrix:nn`
- `\fastgraph_table_trace:nn`
- `\fastgraph_explain_euler:nn`
- `\fastgraph_proof_box:nn`

### `drivers/fastgraph-tikz-driver.sty` — Hàm công khai (11)

- `\fastgraph_driver_capture_begin:`
- `\fastgraph_driver_capture_end:`
- `\fastgraph_tikz_draw:nn`
- `\fastgraph_tikz_edges:nn`
- `\fastgraph_tikz_highlight_path:nn`
- `\fastgraph_tikz_vertices:nn`
- `\fastgraph_tikz_draw_step:nn`
- `\fastgraph_tikz_draw_tree:nn`
- `\fastgraph_tikz_draw_hull:nn`
- `\fastgraph_tikz_draw_grid:nn`
- `\fastgraph_tikz_export_coords:nn`

### `drivers/fastgraph-tikz-themes.code.tex` — Hàm công khai (2)

- `\fastgraph_tikz_set:n`
- `\fastgraph_tikz_style_define:nn`

---

<a id="dev-4-contracts"></a>
## 4. Hợp đồng Truy xuất L5 & Giao tiếp Driver (`Backend ↔ Drivers`)

- **Tầng truy xuất (`src/fastgraph-access.sty`):** `\GraphVal`, `\GraphPrint`, `\GraphGet` — đọc thuộc tính qua dot-notation `{id.prop}` (expandable $O(1)$ cho `*Val`, lazy cache warm cho `*Print`/`*Get`).
- **Các tệp tầng trình bày (`drivers/`):** `drivers/fastgraph-exam.sty`, `drivers/fastgraph-table-driver.sty`, `drivers/fastgraph-tikz-driver.sty`, `drivers/fastgraph-tikz-themes.code.tex`.
- Driver chỉ đọc dữ liệu từ sổ đăng ký qua lớp Access/Store, tuyệt đối không ghi biến đổi trạng thái bài toán gốc.

---

<a id="dev-5-diagnostics"></a>
## 5. Hệ thống Chẩn đoán (`l3msg`), Tương thích & Mở rộng

- **Mã chẩn đoán đã đăng ký (27 mã):** `fastgraph/conflicting-id`, `fastgraph/duplicate-id`, `fastgraph/incompatible-algorithm-option`, `fastgraph/insufficient-tf-candidates`, `fastgraph/invalid-edge-syntax`, `fastgraph/invalid-id`, `fastgraph/invalid-matrix-shape`, `fastgraph/invalid-number-format`, `fastgraph/invalid-preset-spec`, `fastgraph/invalid-property-path`, `fastgraph/mismatched-result-graph`, `fastgraph/missing-id`, `fastgraph/missing-required-key`, `fastgraph/multigraph-not-enabled`, `fastgraph/multiple-graph-sources`, `fastgraph/negative-capacity`, `fastgraph/negative-weight-dijkstra`, `fastgraph/not-bipartite`, `fastgraph/not-planar-operation`, `fastgraph/not-tournament`, `fastgraph/protected-macro-target`, `fastgraph/short-answer-overflow`, `fastgraph/trace-not-enabled`, `fastgraph/unknown-id`, `fastgraph/unknown-key`, `fastgraph/unknown-vertex`, `fastgraph/wrong-object-kind`
  - `python qa/check_api.py` — kiểm tra chỉ mục `api/README.md`, 0 link chết và độ phủ 100% lệnh công khai.
  - `python qa/lint_dag.py` — kiểm tra cấu trúc DAG một chiều trong `src/`/`drivers/`.
  - `python gate/check.py` — cổng kiểm tra tổng hợp trước phát hành.
  - `l3build check` — bộ kiểm thử hồi quy `testfiles/*.lvt`.

- **Quy tắc tương thích & mở rộng:** Mọi biến/hàm nội bộ tiền tố `\__fastgraph_*` / `\g__fastgraph_*` / `\l__fastgraph_*` có thể thay đổi giữa các phiên bản; mã bên ngoài và driver chỉ tiêu thụ qua lệnh công khai hoặc lớp truy xuất ở Mục 3 & 4.

---

<a id="dev-6-coverage"></a>
## 6. Bảng Xác nhận Độ phủ & Quy trình Kiểm chứng (`QA`)

### 6.1. Bảng Xác nhận Độ phủ
| Hạng mục | Phạm vi thực tế | Tài liệu tham chiếu | Độ phủ |
|---|---|---|---|
| **Tệp mã nguồn** | `src/` (`23` tệp) + `drivers/` (`4` tệp) | Mục 1 tài liệu này | ✅ 100% |
| **Lệnh công khai LaTeX2e** | `54` lệnh (`qa/check_api.py`, `naming OK`) | [fastgraph-user-api.md](./fastgraph-user-api.md) | ✅ 100% |
| **Giao diện `expl3` & khóa `l3keys`** | Theo bảng từng mô-đun | Mục 3 tài liệu này | ✅ 100% |
| **Mã chẩn đoán (`l3msg`)** | 27 mã `fastgraph/*` | Mục 5 tài liệu này | ✅ 100% |

### 6.2. Quy trình Kiểm chứng Chuẩn (`QA` & `Gate`)
```powershell
python qa/check_api.py
python qa/lint_dag.py
python gate/check.py
l3build check
```

### Kiến trúc Driver L1 & Cầu nối `.cls` (`design-015`)
- **Entry-point L1:** Hỗ trợ options `draw`, `nodraw` (mặc định), `table`, `all` với guard chống nạp trùng.
- **Theme Registry & `class-sync`:** Cung cấp `\GraphTheme` (local), `\GraphTheme*` (global), `\GraphDefineTheme{<tên>}[<base>]{<keys>}` với chuẩn hóa `_` → `-` (catcode-safe qua `l3str`), fallback `\providecolor{tc*}`, và hook `begindocument` kiểm tra `\tcClassThemeActive`.
