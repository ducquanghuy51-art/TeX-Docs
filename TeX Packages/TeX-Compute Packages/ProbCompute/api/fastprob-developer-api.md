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
- **Hàm điều phối kho (`store`):** `\__fp_stage_ok_p:`, `\__fastprob_stage_begin:`, `\__fastprob_stage_fail:`, `\__fastprob_store_commit:nn`, `\__fastprob_store_get:nnN`, `\__fastprob_cache_ensure:nnn`

---

<a id="dev-3-expl3-api"></a>
## 3. Giao diện Lập trình `expl3` & Hệ thống Khóa Nội bộ

### `src/fastprob-access.code.tex` — Helper nội bộ (17)

- `\__fp_value_option:w`
- `\__fp_value_option_aux:w`
- `\__fp_value_option_path:w`
- `\__fp_value:n`
- `\__fp_value:w`
- `\__fp_value_prop:nn`
- `\__fp_value_prop_aux:nn`
- `\__fp_access_init:`
- `\__fp_access_fetch:nN`
- `\__fp_access_fetch:w`
- `\__fp_access_fetch:nnN`
- `\__fp_access_assign:N`
- `\__fp_access_assign_aux:NN`
- `\__fp_access_rv:nnN`
- `\__fp_access_rv_query:nnnn`
- _(... tổng 17 helper nội bộ)_

### `src/fastprob-comb.code.tex` — Helper nội bộ (8)

- `\__fp_count:n`
- `\__fp_count_catalan:n`
- `\__fp_count_bounded:n`
- `\__fp_count_multi:`
- `\__fp_count_derange:`
- `\__fp_count_stirling:`
- `\__fp_classical:n`
- `\__fp_classical_stage:`

### `src/fastprob-contingency.code.tex` — Helper nội bộ (13)

- `\__fp_table:n`
- `\__fp_table_axis:nnnNN`
- `\__fp_table_input_row:n`
- `\__fp_table_sum:n`
- `\__fp_table_publish:`
- `\__fp_table_margin:nnnn`
- `\__fp_table_publish_cell:nn`
- `\__fp_table_cond:nN`
- `\__fp_table_medical:nnnn`
- `\__fp_table_tree:n`
- `\__fp_table_tree_branch:nn`
- `\__fp_table_build_tree:n`
- `\__fp_bayes_source:n`

### `src/fastprob-distributions.code.tex` — Helper nội bộ (11)

- `\__fp_rv_probability:`
- `\__fp_rv_max:n`
- `\__fp_binomial:n`
- `\__fp_hypergeom:n`
- `\__fp_rv_exact_infinite_moments:`
- `\__fp_geometric:n`
- `\__fp_geometric_query:nnnN`
- `\__fp_poisson:n`
- `\__fp_rv_fp:nn`
- `\__fp_poisson_publish:n`
- `\__fp_poisson_mode:nn`

### `src/fastprob-events.code.tex` — Helper nội bộ (23)

- `\__fp_ev_error:n`
- `\__fp_events:n`
- `\__fp_matrix_put:nnn`
- `\__fp_matrix:nn`
- `\__fp_ev_row:nn`
- `\__fp_ev_all:n`
- `\__fp_ev_inter:nn`
- `\__fp_ev_union:n`
- `\__fp_ev_abunion:n`
- `\__fp_ev_single:nn`
- `\__fp_ev_cond:nn`
- `\__fp_ev_cond_row:nn`
- `\__fp_ev_solve:n`
- `\__fp_ev_mask:n`
- `\__fp_ev_product:nN`
- _(... tổng 23 helper nội bộ)_

### `src/fastprob-incexc.code.tex` — Helper nội bộ (4)

- `\__fp_ie:n`
- `\__fp_ie_input:nn`
- `\__fp_ie_mask:nn`
- `\__fp_ie_atom:n`

### `src/fastprob-kernel-bigint.code.tex` — Helper nội bộ (20)

- `\__fp_abs:n`
- `\__fp_neg:n`
- `\__fp_sign:n`
- `\__fp_ucmp:nn`
- `\__fastprob_bi_cmp:nn`
- `\__fp_trim:N`
- `\__fp_return:NN`
- `\__fp_limbs:nnnN`
- `\__fp_apply_sign:nN`
- `\__fastprob_bi_add:nnN`
- `\__fastprob_bi_sub:nnN`
- `\__fp_mul_limb:nnN`
- `\__fastprob_bi_mul:nnN`
- `\__fastprob_bi_divmod:nnNN`
- `\__fastprob_bi_gcd:nnN`
- _(... tổng 20 helper nội bộ)_

### `src/fastprob-kernel-rat.code.tex` — Helper nội bộ (23)

- `\__fp_rat_reduce:nnN`
- `\__fp_rat_parse:nN`
- `\__fp_normalize:N`
- `\__fastprob_rat_parse_prob:nN`
- `\__fp_check_prob:nnN`
- `\__fastprob_rat_add:nnN`
- `\__fp_rat_add:nnnnN`
- `\__fastprob_rat_mul:nnN`
- `\__fp_rat_mul:nnnnN`
- `\__fp_rat_mul_reduced:nnN`
- `\__fp_rat_mul_reduced:nnnnN`
- `\__fastprob_rat_round_dec:nnN`
- `\__fp_round:nnnN`
- `\__fastprob_surd_from_rat:nNN`
- `\__fp_surd:nnNN`
- _(... tổng 23 helper nội bộ)_

### `src/fastprob-msg.code.tex` — Helper nội bộ (1)

- `\__fp_error:nnn`

### `src/fastprob-newton.code.tex` — Helper nội bộ (10)

- `\__fp_newton:n`
- `\__fp_newton_parse:n`
- `\__fp_newton_terms:nnn`
- `\__fp_rat_pow:nnN`
- `\__fp_rat_pow:nnnN`
- `\__fp_newton_terms:nnnnnnn`
- `\__fp_newton_max:`
- `\__fp_newton_replace_max:`
- `\__fp_newton_power:nnnN`
- `\__fp_newton_find:nnn`

### `src/fastprob-parser.code.tex` — Helper nội bộ (32)

- `\__fastprob_dispatch:nnnn`
- `\__fp_key_pair:nn`
- `\__fp_parse_error:n`
- `\__fastprob_parse_tree_branches:nN`
- `\__fp_tree:nN`
- `\__fp_tree_error:nn`
- `\__fp_tree_complement:nn`
- `\__fp_tree_node:w`
- `\__fp_tree_parts:w`
- `\__fp_tree_children:n`
- `\__fp_tree_probability:w`
- `\__fp_take:`
- `\__fastprob_parse_bool_ast:nN`
- `\__fp_bool_or:N`
- `\__fp_bool_xor:N`
- _(... tổng 32 helper nội bộ)_

### `src/fastprob-rv-transform.code.tex` — Helper nội bộ (9)

- `\__fp_rv_transform:n`
- `\__fp_transform_finite:n`
- `\__fp_transform_pair:N`
- `\__fp_transform_linear:n`
- `\__fp_transform_sum:`
- `\__fp_transform_sum:nn`
- `\__fp_transform_bound:nn`
- `\__fp_transform_bound_eval:nn`
- `\__fp_transform_bound_point:nnn`

### `src/fastprob-rv.code.tex` — Helper nội bộ (14)

- `\__fp_rv_rat:n`
- `\__fp_rv_rat:w`
- `\__fp_rv_den:w`
- `\__fp_rv_reset:n`
- `\__fp_rv_put:nn`
- `\__fp_rv_compare:nnN`
- `\__fp_rv_stagerat:nN`
- `\__fp_rv_publish:`
- `\__fp_rv_point:n`
- `\__fp_rv_moments:`
- `\__fp_rv_finish:nn`
- `\__fp_rv:n`
- `\__fp_rv_read:w`
- `\__fp_rv_read_pair:w`

### `src/fastprob-solver.code.tex` — Helper nội bộ (36)

- `\__fp_solver:nnnnn`
- `\__fp_solver_run:nnn`
- `\__fp_option:nnN`
- `\__fp_required:nN`
- `\__fp_stage:nn`
- `\__fp_domain:n`
- `\__fp_nat:nnN`
- `\__fp_nat_option:nnN`
- `\__fp_bool_option:nnN`
- `\__fp_choose:nnN`
- `\__fp_choose_product:nnnN`
- `\__fp_rat_sub:nnN`
- `\__fp_rat_div:nnN`
- `\__fp_rat_div:nnnnN`
- `\__fp_stage_rat:nV`
- _(... tổng 36 helper nội bộ)_

### `src/fastprob-store.code.tex` — Helper nội bộ (6)

- `\__fp_stage_ok_p:`
- `\__fastprob_stage_begin:`
- `\__fastprob_stage_fail:`
- `\__fastprob_store_commit:nn`
- `\__fastprob_store_get:nnN`
- `\__fastprob_cache_ensure:nnn`

### `src/fastprob-tree.code.tex` — Helper nội bộ (18)

- `\__fp_tree_build:n`
- `\__fp_tree_stage:`
- `\__fp_tree_label:nn`
- `\__fp_tree_walk:nnnn`
- `\__fp_tree_walk:w`
- `\__fp_tree_node:nnnnnn`
- `\__fp_tree_record:nnnnnnn`
- `\__fp_tree_descend:nnnnn`
- `\__fp_totalprob:n`
- `\__fp_tree_collect:n`
- `\__fp_tree_collect_path:nn`
- `\__fp_bayes:n`
- `\__fp_bayes_one:nn`
- `\__fp_bayes_invert:`
- `\__fp_destination:n`
- _(... tổng 18 helper nội bộ)_

### `src/fastprob-urn.code.tex` — Helper nội bộ (6)

- `\__fp_urn:n`
- `\__fp_urn_item:n`
- `\__fp_urn_item:nn`
- `\__fp_urn_walk:nnn`
- `\__fp_urn_walk_color:nnnn`
- `\__fp_urn_suffix:`

### `drivers/fastprob-tikz-chart.code.tex` — Helper nội bộ (18)

- `\__fp_tikz_chart_measure:n`
- `\__fp_tikz_chart_width:n`
- `\__fp_tikz_chart_render:n`
- `\__fp_chart_accept:nn`
- `\__fp_tikz_chart_tick:n`
- `\__fp_tikz_chart_uniform_step:`
- `\__fp_tikz_chart_labels:n`
- `\__fp_tikz_chart_values:n`
- `\__fp_tikz_chart_modes:n`
- `\__fp_tikz_chart_value:nn`
- `\__fp_tikz_chart_mean:n`
- `\__fp_tikz_chart_bar_path:`
- `\__fp_tikz_cdf_marks:`
- `\__fp_tikz_chart_tail:n`
- `\__fp_tikz_chart_tail_note:n`
- _(... tổng 18 helper nội bộ)_

### `drivers/fastprob-tikz-layouts.code.tex` — Helper nội bộ (11)

- `\__fp_venn_frame:`
- `\__fp_venn_unpack:w`
- `\__fp_tikz_venn_labels:n`
- `\__fp_venn_label:nn`
- `\__fp_venn_fit:n`
- `\__fp_venn_check:nn`
- `\__fp_sample_content:nn`
- `\__fp_diagram_measure:n`
- `\__fp_sample_measure:`
- `\__fp_sample_grid:`
- `\__fp_pascal_measure:`

### `drivers/fastprob-tikz-tree.code.tex` — Helper nội bộ (39)

- `\__fp_tree_metric:nn`
- `\__fp_tree_level:nn`
- `\__fp_tree_max_level:nnn`
- `\__fp_tikz_tree_prefix:`
- `\__fp_tikz_tree_layout:n`
- `\__fp_tree_plan:n`
- `\__fp_tree_size_error:`
- `\__fp_tree_order:nn`
- `\__fp_tree_original:nn`
- `\__fp_tree_measure_text:n`
- `\__fp_tree_measure:n`
- `\__fp_tree_measure_node:nn`
- `\__fp_tree_measure_axes:`
- `\__fp_tree_arrange:n`
- `\__fp_tree_center:nn`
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
