# `fastprob` (`ProbCompute`) — Tài liệu API Nhà phát triển (`Developer API` · `expl3`)

> **Gói:** `fastprob` (`ProbCompute`) · **Phiên bản:** `v2.0.0` · **Cập nhật:** `2026-12-02`  
> **Kiến trúc:** `src/` (`19` tệp) + `drivers/` (`8` tệp) · **Tài liệu người dùng:** [fastprob-user-api.md](./fastprob-user-api.md)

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
  K["fastprob-kernel-bigint + rat (+ fastprob-bigint.lua)"] --> M["fastprob-msg + parser + store"]
  M --> CORE["comb / events / urn / rv / distributions / contingency / tree"]
  CORE --> ADV["rv-transform / incexc / newton / solver"]
  ADV --> ACC["fastprob-access.code.tex (\ProbVal, \ProbPrint, \ProbGet)"]
  ACC --> DRV["drivers/: table-driver / exam / tikz-tree / tikz-chart / tikz-cornell (+ theme)"]
```

### 1.2. Bảng Phân rã Mô-đun Nguồn
Điểm vào `src/fastprob.sty` nạp phẳng toàn bộ mô-đun theo DAG một chiều (không dùng `\file_input:n { src/... }` để đảm bảo `l3build check` và `l3build install` chạy độc lập).

| Tệp nguồn | Lệnh công khai | Hàm `expl3` công khai | Họ khóa `l3keys` |
|---|---:|---:|---|
| `src/fastprob-access.code.tex` | 3 | 0 | `fastprob/access` |
| `src/fastprob-bigint.lua` | 0 | 0 | — |
| `src/fastprob-comb.code.tex` | 2 | 0 | — |
| `src/fastprob-contingency.code.tex` | 3 | 0 | — |
| `src/fastprob-distributions.code.tex` | 4 | 0 | — |
| `src/fastprob-events.code.tex` | 2 | 0 | — |
| `src/fastprob-incexc.code.tex` | 1 | 0 | — |
| `src/fastprob-kernel-bigint.code.tex` | 0 | 0 | — |
| `src/fastprob-kernel-rat.code.tex` | 0 | 0 | — |
| `src/fastprob-msg.code.tex` | 0 | 0 | — |
| `src/fastprob-newton.code.tex` | 1 | 0 | — |
| `src/fastprob-parser.code.tex` | 0 | 0 | `fastprob/dispatch` |
| `src/fastprob-rv-transform.code.tex` | 1 | 0 | — |
| `src/fastprob-rv.code.tex` | 1 | 0 | — |
| `src/fastprob-solver.code.tex` | 0 | 0 | — |
| `src/fastprob-store.code.tex` | 0 | 0 | — |
| `src/fastprob-tree.code.tex` | 2 | 0 | — |
| `src/fastprob-urn.code.tex` | 1 | 0 | — |
| `src/fastprob.sty` | 0 | 0 | — |
| `drivers/fastprob-exam.code.tex` | 2 | 0 | `fastprob/short` |
| `drivers/fastprob-table-driver.code.tex` | 6 | 0 | `fastprob/view` |
| `drivers/fastprob-tikz-chart.code.tex` | 0 | 0 | — |
| `drivers/fastprob-tikz-cornell.code.tex` | 4 | 0 | — |
| `drivers/fastprob-tikz-driver.code.tex` | 9 | 0 | — |
| `drivers/fastprob-tikz-layouts.code.tex` | 0 | 0 | — |
| `drivers/fastprob-tikz-theme.code.tex` | 2 | 0 | — |
| `drivers/fastprob-tikz-tree.code.tex` | 0 | 0 | — |

---

<a id="dev-2-store-lifecycle"></a>

### Hợp đồng Cú pháp & Khóa (`design-016`)

- Mọi `DocumentCommand` công khai dùng chữ ký `{ m O{} }` (đã loại bỏ hoàn toàn argspec `g` và cơ chế peek thủ công).
- `\ProbVal` khai báo bằng `\NewExpandableDocumentCommand { m }`.
- Mọi khóa `l3keys` công khai dùng `kebab-case`.

## 2. Kiến trúc Lưu trữ, Giao dịch & Vòng đời Đối tượng (`store`)

- **Tệp quản lý kho lưu trữ:** `src/fastprob-store.code.tex`
- **Biến toàn cục đăng ký:** `\g__fastprob_reg_kind_prop`
- **Cơ chế Fail-Before-Commit:** Kiểm tra định danh (`[A-Za-z0-9_-]`), khóa bắt buộc, khóa lạ, xung đột ID và miền giá trị trên vùng đệm (`scratch`) trước khi ghi (commit) vào sổ đăng ký toàn cục.
- **Hàm điều phối kho (`store`):** `\__fastprob_stage_ok_p:`, `\__fastprob_stage_begin:`, `\__fastprob_stage_fail:`, `\__fastprob_store_commit:nn`, `\__fastprob_store_get:nnN`, `\__fastprob_cache_ensure:nnn`

---

<a id="dev-3-expl3-api"></a>
## 3. Giao diện Lập trình `expl3` & Hệ thống Khóa Nội bộ

### `src/fastprob-access.code.tex` — Helper nội bộ (17)

- `\__fastprob_value_option:w`
- `\__fastprob_value_option_aux:w`
- `\__fastprob_value_option_path:w`
- `\__fastprob_value:n`
- `\__fastprob_value:w`
- `\__fastprob_value_prop:nn`
- `\__fastprob_value_prop_aux:nn`
- `\__fastprob_access_init:`
- `\__fastprob_access_fetch:nN`
- `\__fastprob_access_fetch:w`
- `\__fastprob_access_fetch:nnN`
- `\__fastprob_access_assign:N`
- `\__fastprob_access_assign_aux:NN`
- `\__fastprob_access_rv:nnN`
- `\__fastprob_access_rv_query:nnnn`
- _(... tổng 17 helper nội bộ)_

### `src/fastprob-comb.code.tex` — Helper nội bộ (8)

- `\__fastprob_count:n`
- `\__fastprob_count_catalan:n`
- `\__fastprob_count_bounded:n`
- `\__fastprob_count_multi:`
- `\__fastprob_count_derange:`
- `\__fastprob_count_stirling:`
- `\__fastprob_classical:n`
- `\__fastprob_classical_stage:`

### `src/fastprob-contingency.code.tex` — Helper nội bộ (13)

- `\__fastprob_table:n`
- `\__fastprob_table_axis:nnnNN`
- `\__fastprob_table_input_row:n`
- `\__fastprob_table_sum:n`
- `\__fastprob_table_publish:`
- `\__fastprob_table_margin:nnnn`
- `\__fastprob_table_publish_cell:nn`
- `\__fastprob_table_cond:nN`
- `\__fastprob_table_medical:nnnn`
- `\__fastprob_table_tree:n`
- `\__fastprob_table_tree_branch:nn`
- `\__fastprob_table_build_tree:n`
- `\__fastprob_bayes_source:n`

### `src/fastprob-distributions.code.tex` — Helper nội bộ (11)

- `\__fastprob_rv_probability:`
- `\__fastprob_rv_max:n`
- `\__fastprob_binomial:n`
- `\__fastprob_hypergeom:n`
- `\__fastprob_rv_exact_infinite_moments:`
- `\__fastprob_geometric:n`
- `\__fastprob_geometric_query:nnnN`
- `\__fastprob_poisson:n`
- `\__fastprob_rv_fp:nn`
- `\__fastprob_poisson_publish:n`
- `\__fastprob_poisson_mode:nn`

### `src/fastprob-events.code.tex` — Helper nội bộ (23)

- `\__fastprob_ev_error:n`
- `\__fastprob_events:n`
- `\__fastprob_matrix_put:nnn`
- `\__fastprob_matrix:nn`
- `\__fastprob_ev_row:nn`
- `\__fastprob_ev_all:n`
- `\__fastprob_ev_inter:nn`
- `\__fastprob_ev_union:n`
- `\__fastprob_ev_abunion:n`
- `\__fastprob_ev_single:nn`
- `\__fastprob_ev_cond:nn`
- `\__fastprob_ev_cond_row:nn`
- `\__fastprob_ev_solve:n`
- `\__fastprob_ev_mask:n`
- `\__fastprob_ev_product:nN`
- _(... tổng 23 helper nội bộ)_

### `src/fastprob-incexc.code.tex` — Helper nội bộ (4)

- `\__fastprob_ie:n`
- `\__fastprob_ie_input:nn`
- `\__fastprob_ie_mask:nn`
- `\__fastprob_ie_atom:n`

### `src/fastprob-kernel-bigint.code.tex` — Helper nội bộ (20)

- `\__fastprob_abs:n`
- `\__fastprob_neg:n`
- `\__fastprob_sign:n`
- `\__fastprob_ucmp:nn`
- `\__fastprob_bi_cmp:nn`
- `\__fastprob_trim:N`
- `\__fastprob_return:NN`
- `\__fastprob_limbs:nnnN`
- `\__fastprob_apply_sign:nN`
- `\__fastprob_bi_add:nnN`
- `\__fastprob_bi_sub:nnN`
- `\__fastprob_mul_limb:nnN`
- `\__fastprob_bi_mul:nnN`
- `\__fastprob_bi_divmod:nnNN`
- `\__fastprob_bi_gcd:nnN`
- _(... tổng 20 helper nội bộ)_

### `src/fastprob-kernel-rat.code.tex` — Helper nội bộ (23)

- `\__fastprob_rat_reduce:nnN`
- `\__fastprob_rat_parse:nN`
- `\__fastprob_normalize:N`
- `\__fastprob_rat_parse_prob:nN`
- `\__fastprob_check_prob:nnN`
- `\__fastprob_rat_add:nnN`
- `\__fastprob_rat_add:nnnnN`
- `\__fastprob_rat_mul:nnN`
- `\__fastprob_rat_mul:nnnnN`
- `\__fastprob_rat_mul_reduced:nnN`
- `\__fastprob_rat_mul_reduced:nnnnN`
- `\__fastprob_rat_round_dec:nnN`
- `\__fastprob_round:nnnN`
- `\__fastprob_surd_from_rat:nNN`
- `\__fastprob_surd:nnNN`
- _(... tổng 23 helper nội bộ)_

### `src/fastprob-msg.code.tex` — Helper nội bộ (1)

- `\__fastprob_error:nnn`

### `src/fastprob-newton.code.tex` — Helper nội bộ (10)

- `\__fastprob_newton:n`
- `\__fastprob_newton_parse:n`
- `\__fastprob_newton_terms:nnn`
- `\__fastprob_rat_pow:nnN`
- `\__fastprob_rat_pow:nnnN`
- `\__fastprob_newton_terms:nnnnnnn`
- `\__fastprob_newton_max:`
- `\__fastprob_newton_replace_max:`
- `\__fastprob_newton_power:nnnN`
- `\__fastprob_newton_find:nnn`

### `src/fastprob-parser.code.tex` — Helper nội bộ (32)

- `\__fastprob_dispatch:nnnn`
- `\__fastprob_key_pair:nn`
- `\__fastprob_parse_error:n`
- `\__fastprob_parse_tree_branches:nN`
- `\__fastprob_tree:nN`
- `\__fastprob_tree_error:nn`
- `\__fastprob_tree_complement:nn`
- `\__fastprob_tree_node:w`
- `\__fastprob_tree_parts:w`
- `\__fastprob_tree_children:n`
- `\__fastprob_tree_probability:w`
- `\__fastprob_take:`
- `\__fastprob_parse_bool_ast:nN`
- `\__fastprob_bool_or:N`
- `\__fastprob_bool_xor:N`
- _(... tổng 32 helper nội bộ)_

### `src/fastprob-rv-transform.code.tex` — Helper nội bộ (9)

- `\__fastprob_rv_transform:n`
- `\__fastprob_transform_finite:n`
- `\__fastprob_transform_pair:N`
- `\__fastprob_transform_linear:n`
- `\__fastprob_transform_sum:`
- `\__fastprob_transform_sum:nn`
- `\__fastprob_transform_bound:nn`
- `\__fastprob_transform_bound_eval:nn`
- `\__fastprob_transform_bound_point:nnn`

### `src/fastprob-rv.code.tex` — Helper nội bộ (14)

- `\__fastprob_rv_rat:n`
- `\__fastprob_rv_rat:w`
- `\__fastprob_rv_den:w`
- `\__fastprob_rv_reset:n`
- `\__fastprob_rv_put:nn`
- `\__fastprob_rv_compare:nnN`
- `\__fastprob_rv_stagerat:nN`
- `\__fastprob_rv_publish:`
- `\__fastprob_rv_point:n`
- `\__fastprob_rv_moments:`
- `\__fastprob_rv_finish:nn`
- `\__fastprob_rv:n`
- `\__fastprob_rv_read:w`
- `\__fastprob_rv_read_pair:w`

### `src/fastprob-solver.code.tex` — Helper nội bộ (36)

- `\__fastprob_solver:nnnnn`
- `\__fastprob_solver_run:nnn`
- `\__fastprob_option:nnN`
- `\__fastprob_required:nN`
- `\__fastprob_stage:nn`
- `\__fastprob_domain:n`
- `\__fastprob_nat:nnN`
- `\__fastprob_nat_option:nnN`
- `\__fastprob_bool_option:nnN`
- `\__fastprob_choose:nnN`
- `\__fastprob_choose_product:nnnN`
- `\__fastprob_rat_sub:nnN`
- `\__fastprob_rat_div:nnN`
- `\__fastprob_rat_div:nnnnN`
- `\__fastprob_stage_rat:nV`
- _(... tổng 36 helper nội bộ)_

### `src/fastprob-store.code.tex` — Helper nội bộ (6)

- `\__fastprob_stage_ok_p:`
- `\__fastprob_stage_begin:`
- `\__fastprob_stage_fail:`
- `\__fastprob_store_commit:nn`
- `\__fastprob_store_get:nnN`
- `\__fastprob_cache_ensure:nnn`

### `src/fastprob-tree.code.tex` — Helper nội bộ (18)

- `\__fastprob_tree_build:n`
- `\__fastprob_tree_stage:`
- `\__fastprob_tree_label:nn`
- `\__fastprob_tree_walk:nnnn`
- `\__fastprob_tree_walk:w`
- `\__fastprob_tree_node:nnnnnn`
- `\__fastprob_tree_record:nnnnnnn`
- `\__fastprob_tree_descend:nnnnn`
- `\__fastprob_totalprob:n`
- `\__fastprob_tree_collect:n`
- `\__fastprob_tree_collect_path:nn`
- `\__fastprob_bayes:n`
- `\__fastprob_bayes_one:nn`
- `\__fastprob_bayes_invert:`
- `\__fastprob_destination:n`
- _(... tổng 18 helper nội bộ)_

### `src/fastprob-urn.code.tex` — Helper nội bộ (6)

- `\__fastprob_urn:n`
- `\__fastprob_urn_item:n`
- `\__fastprob_urn_item:nn`
- `\__fastprob_urn_walk:nnn`
- `\__fastprob_urn_walk_color:nnnn`
- `\__fastprob_urn_suffix:`

### `drivers/fastprob-tikz-chart.code.tex` — Helper nội bộ (18)

- `\__fastprob_tikz_chart_measure:n`
- `\__fastprob_tikz_chart_width:n`
- `\__fastprob_tikz_chart_render:n`
- `\__fastprob_chart_accept:nn`
- `\__fastprob_tikz_chart_tick:n`
- `\__fastprob_tikz_chart_uniform_step:`
- `\__fastprob_tikz_chart_labels:n`
- `\__fastprob_tikz_chart_values:n`
- `\__fastprob_tikz_chart_modes:n`
- `\__fastprob_tikz_chart_value:nn`
- `\__fastprob_tikz_chart_mean:n`
- `\__fastprob_tikz_chart_bar_path:`
- `\__fastprob_tikz_cdf_marks:`
- `\__fastprob_tikz_chart_tail:n`
- `\__fastprob_tikz_chart_tail_note:n`
- _(... tổng 18 helper nội bộ)_

### `drivers/fastprob-tikz-layouts.code.tex` — Helper nội bộ (11)

- `\__fastprob_venn_frame:`
- `\__fastprob_venn_unpack:w`
- `\__fastprob_tikz_venn_labels:n`
- `\__fastprob_venn_label:nn`
- `\__fastprob_venn_fit:n`
- `\__fastprob_venn_check:nn`
- `\__fastprob_sample_content:nn`
- `\__fastprob_diagram_measure:n`
- `\__fastprob_sample_measure:`
- `\__fastprob_sample_grid:`
- `\__fastprob_pascal_measure:`

### `drivers/fastprob-tikz-tree.code.tex` — Helper nội bộ (39)

- `\__fastprob_tree_metric:nn`
- `\__fastprob_tree_level:nn`
- `\__fastprob_tree_max_level:nnn`
- `\__fastprob_tikz_tree_prefix:`
- `\__fastprob_tikz_tree_layout:n`
- `\__fastprob_tree_plan:n`
- `\__fastprob_tree_size_error:`
- `\__fastprob_tree_order:nn`
- `\__fastprob_tree_original:nn`
- `\__fastprob_tree_measure_text:n`
- `\__fastprob_tree_measure:n`
- `\__fastprob_tree_measure_node:nn`
- `\__fastprob_tree_measure_axes:`
- `\__fastprob_tree_arrange:n`
- `\__fastprob_tree_center:nn`
- _(... tổng 39 helper nội bộ)_

---

<a id="dev-4-contracts"></a>
## 4. Hợp đồng Truy xuất L5 & Giao tiếp Driver (`Backend ↔ Drivers`)

- **Tầng truy xuất (`src/fastprob-access.code.tex`):** `\ProbVal`, `\ProbGet`, `\ProbPrint` — đọc thuộc tính qua dot-notation `{id.prop}` (expandable $O(1)$ cho `*Val`, lazy cache warm cho `*Print`/`*Get`).
- **Các tệp tầng trình bày (`drivers/`):** `drivers/fastprob-exam.code.tex`, `drivers/fastprob-table-driver.code.tex`, `drivers/fastprob-tikz-chart.code.tex`, `drivers/fastprob-tikz-cornell.code.tex`, `drivers/fastprob-tikz-driver.code.tex`, `drivers/fastprob-tikz-layouts.code.tex`, `drivers/fastprob-tikz-theme.code.tex`, `drivers/fastprob-tikz-tree.code.tex`.
- Driver chỉ đọc dữ liệu từ sổ đăng ký qua lớp Access/Store, tuyệt đối không ghi biến đổi trạng thái bài toán gốc.

---

<a id="dev-5-diagnostics"></a>
## 5. Hệ thống Chẩn đoán (`l3msg`), Tương thích & Mở rộng

- **Mã chẩn đoán đã đăng ký (29 mã):** `fastprob/binomial-power-limit`, `fastprob/cornell-host`, `fastprob/cornell-size`, `fastprob/division-by-zero`, `fastprob/dual-target-conflict`, `fastprob/duplicate-id`, `fastprob/inconsistent-venn-system`, `fastprob/insufficient-tf-candidates`, `fastprob/invalid-comb-domain`, `fastprob/invalid-expression`, `fastprob/invalid-id`, `fastprob/invalid-number`, `fastprob/invalid-prob-range`, `fastprob/missing-id`, `fastprob/missing-required-key`, `fastprob/multiple-auto-missing`, `fastprob/prob-sum-not-one`, `fastprob/short-answer-nonterminating`, `fastprob/short-answer-overflow`, `fastprob/theme-unknown`, `fastprob/tikz-dark-host`, `fastprob/tikz-invalid-context`, `fastprob/tikz-key`, `fastprob/tikz-value`, `fastprob/tree-anchor`, `fastprob/tree-size`, `fastprob/unknown-id`, `fastprob/unknown-key`, `fastprob/zero-evidence-prob`
  - `python qa/check_api.py` — kiểm tra chỉ mục `api/README.md`, 0 link chết và độ phủ 100% lệnh công khai.
  - `python qa/lint_dag.py` — kiểm tra cấu trúc DAG một chiều trong `src/`/`drivers/`.
  - `python gate/check.py` — cổng kiểm tra tổng hợp trước phát hành.
  - `l3build check` — bộ kiểm thử hồi quy `testfiles/*.lvt`.

- **Quy tắc tương thích & mở rộng:** Mọi biến/hàm nội bộ tiền tố `\__fastprob_*` / `\g__fastprob_*` / `\l__fastprob_*` có thể thay đổi giữa các phiên bản; mã bên ngoài và driver chỉ tiêu thụ qua lệnh công khai hoặc lớp truy xuất ở Mục 3 & 4.

---

<a id="dev-6-coverage"></a>
## 6. Bảng Xác nhận Độ phủ & Quy trình Kiểm chứng (`QA`)

### 6.1. Bảng Xác nhận Độ phủ
| Hạng mục | Phạm vi thực tế | Tài liệu tham chiếu | Độ phủ |
|---|---|---|---|
| **Tệp mã nguồn** | `src/` (`19` tệp) + `drivers/` (`8` tệp) | Mục 1 tài liệu này | ✅ 100% |
| **Lệnh công khai LaTeX2e** | `52` lệnh (`qa/check_api.py`, `naming OK`) | [fastprob-user-api.md](./fastprob-user-api.md) | ✅ 100% |
| **Giao diện `expl3` & khóa `l3keys`** | Theo bảng từng mô-đun | Mục 3 tài liệu này | ✅ 100% |
| **Mã chẩn đoán (`l3msg`)** | 29 mã `fastprob/*` | Mục 5 tài liệu này | ✅ 100% |

### 6.2. Quy trình Kiểm chứng Chuẩn (`QA` & `Gate`)
```powershell
python qa/check_api.py
python qa/lint_dag.py
python gate/check.py
l3build check
```

### Kiến trúc Driver L1 & Cầu nối `.cls` (`design-015`)
- **Entry-point L1:** Hỗ trợ options `draw`, `nodraw` (mặc định), `table`, `all` với guard chống nạp trùng.
- **Theme Registry & `class-sync`:** Cung cấp `\ProbTheme` (local), `\ProbTheme*` (global), `\ProbDefineTheme{<tên>}[<base>]{<keys>}` với chuẩn hóa `_` → `-` (catcode-safe qua `l3str`), fallback `\providecolor{tc*}`, và hook `begindocument` kiểm tra `\tcClassThemeActive`.
