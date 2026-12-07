# `faststats` (`StatCompute`) — Tài liệu API Nhà phát triển (`Developer API` · `expl3`)

> **Gói:** `faststats` (`StatCompute`) · **Phiên bản:** `1.0.0` · **Cập nhật:** `2026-12-02`  
> **Kiến trúc:** `src/` (`11` tệp) + `drivers/` (`4` tệp) · **Tài liệu người dùng:** [faststats-user-api.md](./faststats-user-api.md) · **Đặc tả frontend:** [design-002_2026-11-18_fastplots-frontend-api-specification.md](../design/design-002_2026-11-18_fastplots-frontend-api-specification.md)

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
  K["faststats-kernel.code.tex"] --> KV["faststats-keyval + m1-lifecycle + math"]
  KV --> M1["m1-discrete / m1-grouped / m1-probmult / m1-transform"]
  M1 --> M2G["m2-getters.code.tex (85 getters)"]
  M2G --> M2IR["m2-irexport.code.tex (17 iterators & IR exports)"]
  M2IR --> DRV["drivers/fastplots.sty (autoscale -> themes -> charts)"]
```

### 1.2. Bảng Phân rã Mô-đun Nguồn
Điểm vào `src/faststats.sty` nạp phẳng 10 mô-đun `.code.tex` trong `src/` theo DAG một chiều (`kernel` → `math` → `keyval` → `m1-*` → `m2-*`). Tầng đồ họa `drivers/fastplots.sty` nạp phẳng `fastplots-autoscale.code.tex`, `fastplots-themes.code.tex`, `fastplots-charts.code.tex`.

| Tệp nguồn | Số hàm `expl3` công khai | Họ khóa `l3keys` |
|---|---:|---|
| `src/faststats-kernel.code.tex` | 0 | — |
| `src/faststats-keyval.code.tex` | 0 | `faststats / meta` |
| `src/faststats-m1-discrete.code.tex` | 16 | `faststats / create_discrete` |
| `src/faststats-m1-grouped.code.tex` | 15 | `faststats / create_grouped` |
| `src/faststats-m1-lifecycle.code.tex` | 22 | `faststats / init_empty`, `faststats / remove_meta`, `faststats / copy_meta`, `faststats / clone`, `faststats / rename`, `faststats / delete`, `faststats / delete_many`, `faststats / purge_prefix`, `faststats / reset_all`, `faststats / validate`, `faststats / rebuild`, `faststats / debug_dump`, `faststats / serialize` |
| `src/faststats-m1-probmult.code.tex` | 17 | `faststats / create_probmult` |
| `src/faststats-m1-transform.code.tex` | 24 | `faststats / transform` |
| `src/faststats-m2-getters.code.tex` | 98 | — |
| `src/faststats-m2-irexport.code.tex` | 33 | `faststats / map` |
| `src/faststats-math.code.tex` | 0 | — |
| `src/faststats.sty` | 0 | — |
| `drivers/fastplots-autoscale.code.tex` | 0 | `fastplots / axis` |
| `drivers/fastplots-charts.code.tex` | 5 | `fastplots / chart`, `fastplots / map` |
| `drivers/fastplots-themes.code.tex` | 2 | `fastplots / theme_def` |
| `drivers/fastplots.sty` | 0 | — |

---

<a id="dev-2-store-lifecycle"></a>

### Hợp đồng Cú pháp & Khóa (`design-016`)

- Mọi `DocumentCommand` công khai dùng chữ ký `{ m O{} }` (đã loại bỏ hoàn toàn argspec `g` và cơ chế peek thủ công).
- `\StatVal` khai báo bằng `\NewExpandableDocumentCommand { m }`.
- Mọi khóa `l3keys` công khai dùng `kebab-case`.

## 2. Kiến trúc Lưu trữ, Giao dịch & Vòng đời Đối tượng (`store`)

Mỗi dataset `<id>` được đăng ký trong `\g__faststats_registry_prop` kèm thuộc tính lưu trữ phân tách:
- **Metadata:** `\g__faststats_<id>_meta_prop` (`type`, `quantile_method`, `mode`, `round`, `auto_compute`, `n_total`).
- **Dãy số liệu `fp`/`seq`:** `\g__faststats_<id>_values_fp_seq`, `weights_fp_seq`, `cum_freq_fp_seq`, `lower_fp_seq`, `upper_fp_seq`, `midpoints_fp_seq`, `y_values_fp_seq`, `labels_seq`, `row_labels_seq`, `col_labels_seq`, `matrix_fp_seq`.
- **Quy tắc mở rộng:** Mọi hàm truy vấn/export đều có bản expandable (`\cs_new:Npn`, trả kết quả qua dòng token) và bản protected setter (`:...N`, kiểm tra tồn tại dataset trước khi gán vào biến đích).

---

<a id="dev-3-expl3-api"></a>
## 3. Giao diện Lập trình `expl3` & Hệ thống Khóa Nội bộ

### `src/faststats-m1-discrete.code.tex` (16 hàm)

- `\faststats_create_raw:nn`
- `\faststats_create_raw_unsorted:nn`
- `\faststats_create_raw_repeat:nn`
- `\faststats_create_raw_range:nnnn`
- `\faststats_create_raw_matrix:nn`
- `\faststats_create_freq:nn`
- `\faststats_create_freq_lists:nnn`
- `\faststats_create_freq_table:nn`
- `\faststats_create_freq_from_tally:nn`
- `\faststats_create_rel_freq:nnn`
- `\faststats_create_rel_freq_lists:nnnn`
- `\faststats_create_cum_freq:nn`
- `\faststats_create_cum_rel_freq:nnn`
- `\faststats_create_categorical:nn`
- `\faststats_create_categorical_lists:nnn`
- `\faststats_create_categorical_raw:nnn`

### `src/faststats-m1-grouped.code.tex` (15 hàm)

- `\faststats_create_grouped:nn`
- `\faststats_create_grouped_lists:nnn`
- `\faststats_create_grouped_table:nn`
- `\faststats_create_grouped_midpoints:nnn`
- `\faststats_create_grouped_midpoints_lists:nnnn`
- `\faststats_create_grouped_uniform:nnnnn`
- `\faststats_create_grouped_bounds:nnnn`
- `\faststats_create_grouped_from_discrete_bins:nn`
- `\faststats_create_grouped_rel_freq:nnn`
- `\faststats_create_grouped_rel_freq_lists:nnnn`
- `\faststats_create_grouped_cum_freq:nn`
- `\faststats_create_grouped_cum_freq_upper:nnn`
- `\faststats_create_grouped_density:nn`
- `\faststats_group_raw:nnn`
- `\faststats_group_quantiles:nnn`

### `src/faststats-m1-lifecycle.code.tex` (22 hàm)

- `\faststats_init_empty:nn`
- `\faststats_set_meta:nn`
- `\faststats_set_default_meta:n`
- `\faststats_get_meta:nnn`
- `\faststats_get_meta:nnnN`
- `\faststats_remove_meta:nn`
- `\faststats_copy_meta:nnn`
- `\faststats_clone:nn`
- `\faststats_rename:nnn`
- `\faststats_delete:n`
- `\faststats_delete_many:n`
- `\faststats_purge_prefix:n`
- `\faststats_reset_all:n`
- `\faststats_get_type:n`
- `\faststats_get_type:nN`
- `\faststats_list_datasets:N`
- `\faststats_count_datasets:N`
- `\faststats_validate:nn`
- `\faststats_rebuild_cache:n`
- `\faststats_debug_dump:nn`
- `\faststats_serialize:nN`
- `\faststats_serialize:n`

### `src/faststats-m1-probmult.code.tex` (17 hàm)

- `\faststats_create_rv:nn`
- `\faststats_create_rv_lists:nnn`
- `\faststats_create_rv_table:nn`
- `\faststats_create_rv_auto_last:nn`
- `\faststats_create_rv_cum_dist:nn`
- `\faststats_create_binomial:nnn`
- `\faststats_create_bernoulli:nn`
- `\faststats_create_hypergeometric:nnnn`
- `\faststats_create_discrete_uniform:nnnn`
- `\faststats_create_geometric_truncated:nnnn`
- `\faststats_create_series:nn`
- `\faststats_create_series_lists:nnn`
- `\faststats_create_multi_series:nnn`
- `\faststats_create_bivariate:nn`
- `\faststats_create_bivariate_lists:nnn`
- `\faststats_create_bivariate_weighted:nn`
- `\faststats_create_contingency:nnnn`

### `src/faststats-m1-transform.code.tex` (24 hàm)

- `\faststats_transform_linear:nnnn`
- `\faststats_standardize:nnn`
- `\faststats_center:nn`
- `\faststats_scale_minmax:nnnn`
- `\faststats_transform_map:nnn`
- `\faststats_normalize_weights:nnn`
- `\faststats_filter:nnnn`
- `\faststats_trim_outliers:nnnn`
- `\faststats_trim_percent:nnn`
- `\faststats_slice:nnnnnn`
- `\faststats_top_k:nnnn`
- `\faststats_merge:nn`
- `\faststats_append:nn`
- `\faststats_concat_series:nn`
- `\faststats_zip_bivariate:nnn`
- `\faststats_convolution_rv:nnn`
- `\faststats_rebin:nnn`
- `\faststats_discretize:nnn`
- `\faststats_expand_to_raw:nn`
- `\faststats_sort:nnn`
- `\faststats_extract_axis:nnn`
- `\faststats_extract_series:nnn`
- `\faststats_marginalize:nnn`
- `\faststats_conditional_slice:nnnnn`

### `src/faststats-m2-getters.code.tex` (98 hàm)

- `\faststats_get_group_count:n`
- `\faststats_get_group_count:nN`
- `\faststats_get_val_at:nnn`
- `\faststats_get_val_at:nnnN`
- `\faststats_get_label_at:nn`
- `\faststats_get_label_at:nnN`
- `\faststats_get_freq_at:nnn`
- `\faststats_get_freq_at:nnnN`
- `\faststats_get_rel_freq_at:nnn`
- `\faststats_get_rel_freq_at:nnnN`
- `\faststats_get_percent_at:nnn`
- `\faststats_get_percent_at:nnnN`
- `\faststats_get_cum_freq_at:nnn`
- `\faststats_get_cum_freq_at:nnnN`
- `\faststats_get_freq_of:nnn`
- `\faststats_get_freq_of:nnnN`
- `\faststats_get_cum_freq_of:nnn`
- `\faststats_get_cum_freq_of:nnnN`
- `\faststats_get_lower_at:nnn`
- `\faststats_get_lower_at:nnnN`
- `\faststats_get_upper_at:nnn`
- `\faststats_get_upper_at:nnnN`
- `\faststats_get_bin_width_at:nnn`
- `\faststats_get_bin_width_at:nnnN`
- `\faststats_get_density_at:nnn`
- `\faststats_get_density_at:nnnN`
- `\faststats_get_trimmed_mean:nnn`
- `\faststats_get_trimmed_mean:nnnN`
- `\faststats_get_mode:nn`
- `\faststats_get_mode:nnN`
- `\faststats_get_modal_class:n`
- `\faststats_get_modal_class:nN`
- `\faststats_get_quartile:nnn`
- `\faststats_get_quartile:nnnN`
- `\faststats_get_percentile:nnn`
- `\faststats_get_percentile:nnnN`
- `\faststats_get_decile:nnn`
- `\faststats_get_decile:nnnN`
- `\faststats_get_outlier_bounds:nn`
- `\faststats_get_lower_at_fence_pair:nn`
- `\faststats_get_outlier_bounds:nnN`
- `\faststats_get_outliers:nn`
- `\faststats_get_outliers:nnN`
- `\faststats_get_outlier_count:n`
- `\faststats_get_outlier_count:nN`
- `\faststats_get_cv:nnn`
- `\faststats_get_cv:nnnN`
- `\faststats_get_raw:nn`
- `\faststats_get_raw:nnN`
- `\faststats_get_metrics:nnn`
- `\faststats_expr_mean:n`
- `\faststats_expr_var_pop:n`
- `\faststats_expr_median:n`
- `\faststats_expr_quartile:nn`
- `\faststats_export_symbolic_steps:nnnn`
- `\faststats_export_symbolic_steps:nnnnN`
- `\faststats_get_prob_eq:nnn`
- `\faststats_get_prob_eq:nnnN`
- `\faststats_get_prob_le:nnn`
- `\faststats_get_prob_le:nnnN`
- `\faststats_get_prob_lt:nnn`
- `\faststats_get_prob_lt:nnnN`
- `\faststats_get_prob_ge:nnn`
- `\faststats_get_prob_ge:nnnN`
- `\faststats_get_prob_gt:nnn`
- `\faststats_get_prob_gt:nnnN`
- `\faststats_get_prob_between:nnnn`
- `\faststats_get_prob_between:nnnnN`
- `\faststats_get_var_x:nnn`
- `\faststats_get_var_x:nnnN`
- `\faststats_get_var_y:nnn`
- `\faststats_get_var_y:nnnN`
- `\faststats_get_sd_x:nnn`
- `\faststats_get_sd_x:nnnN`
- `\faststats_get_sd_y:nnn`
- `\faststats_get_sd_y:nnnN`
- `\faststats_get_var_x:nn`
- `\faststats_get_var_x:nnN`
- `\faststats_get_var_y:nn`
- `\faststats_get_var_y:nnN`
- `\faststats_get_sd_x:nn`
- `\faststats_get_sd_x:nnN`
- `\faststats_get_sd_y:nn`
- `\faststats_get_sd_y:nnN`
- `\faststats_get_predict_y:nnn`
- `\faststats_get_predict_y:nnnN`
- `\faststats_get_row_total:nnn`
- `\faststats_get_row_total:nnnN`
- `\faststats_get_col_total:nnn`
- `\faststats_get_col_total:nnnN`
- `\faststats_get_cell_at:nnnn`
- `\faststats_get_cell_at:nnnnN`
- `\faststats_get_expected_cell_at:nnnn`
- `\faststats_get_expected_cell_at:nnnnN`
- `\faststats_get_growth_abs:nnnn`
- `\faststats_get_growth_abs:nnnnN`
- `\faststats_get_growth_rate:nnnn`
- `\faststats_get_growth_rate:nnnnN`

### `src/faststats-m2-irexport.code.tex` (33 hàm)

- `\faststats_map_rows:nnn`
- `\faststats_map_cells:nnn`
- `\faststats_map_multiseries:nnn`
- `\faststats_map_bivariate:nnn`
- `\faststats_export_coords:nnnn`
- `\faststats_export_coords:nnnnN`
- `\faststats_export_hist_rects:nnn`
- `\faststats_export_hist_rects:nnnN`
- `\faststats_export_ogive_coords:nnn`
- `\faststats_export_ogive_coords:nnnN`
- `\faststats_export_freq_polygon:nnnn`
- `\faststats_export_freq_polygon:nnn`
- `\faststats_export_freq_polygon:nnnN`
- `\faststats_export_step_cdf:nn`
- `\faststats_export_step_cdf:nnN`
- `\faststats_export_box_summary:nnn`
- `\faststats_export_box_summary:nnnN`
- `\faststats_export_pie_angles:nnn`
- `\faststats_export_pie_angles:nnnN`
- `\faststats_export_scatter_coords:nn`
- `\faststats_export_scatter_coords:nnN`
- `\faststats_export_regression_segment:nnnn`
- `\faststats_export_regression_segment:nnnnN`
- `\faststats_export_delimited:nnnnn`
- `\faststats_export_delimited:nnnnnN`
- `\faststats_export_contingency_matrix:nnn`
- `\faststats_export_contingency_matrix:nnnN`
- `\faststats_export_contingency_matrix:nn`
- `\faststats_export_contingency_matrix:nnN`
- `\faststats_export_tick_specs:nnn`
- `\faststats_export_tick_specs:nnnN`
- `\faststats_export_for_plot_engine:nnn`
- `\faststats_export_for_plot_engine:nnnN`

### `drivers/fastplots-charts.code.tex` (5 hàm)

- `\fastplots_plot_histogram:nn`
- `\fastplots_plot_ogive:nn`
- `\fastplots_plot_pie:nn`
- `\fastplots_plot_scatter:nn`
- `\fastplots_plot_step_cdf:nn`

### `drivers/fastplots-themes.code.tex` (2 hàm)

- `\fastplots_set_theme:n`
- `\fastplots_define_theme:nn`

---

<a id="dev-4-contracts"></a>
## 4. Hợp đồng Truy xuất L5 & Giao tiếp Driver (`Backend ↔ Drivers`)

- Backend xuất chuỗi trung gian (IR) qua `src/faststats-m2-irexport.code.tex` (`\faststats_export_coords:...`, `\faststats_export_hist_rects:...`, `\faststats_export_ogive_coords:...`, `\faststats_export_step_cdf:...`, `\faststats_export_box_summary:...`, `\faststats_export_pie_angles:...`, `\faststats_export_scatter_coords:...`, `\faststats_export_regression_segment:...`).
- Tầng `drivers/fastplots.sty` không ghi ngược vào sổ đăng ký `faststats`; 6 helper vẽ TikZ trong `fastplots-charts.code.tex` dùng chuẩn nội bộ `\__fastplots_draw_...` và `\c_colon_str`.

---

<a id="dev-5-diagnostics"></a>
## 5. Hệ thống Chẩn đoán (`l3msg`), Tương thích & Mở rộng

- `src/faststats-kernel.code.tex` định nghĩa 50 mã `l3msg` dưới module `faststats`; `drivers/fastplots.sty` định nghĩa 7 mã dưới module `fastplots` (`dataset-not-found`, `empty-dataset`, `incompatible-type`, `invalid-bounds`, `invalid-donut-ratio`, `degenerate-regression`, `unknown-theme`).

- **Quy tắc tương thích & mở rộng:** Mọi biến/hàm nội bộ tiền tố `\__faststats_*` / `\g__faststats_*` / `\l__faststats_*` có thể thay đổi giữa các phiên bản; mã bên ngoài và driver chỉ tiêu thụ qua lệnh công khai hoặc lớp truy xuất ở Mục 3 & 4.

---

<a id="dev-6-coverage"></a>
## 6. Bảng Xác nhận Độ phủ & Quy trình Kiểm chứng (`QA`)

### 6.1. Bảng Xác nhận Độ phủ
| Hạng mục | Phạm vi thực tế | Tài liệu tham chiếu | Độ phủ |
|---|---|---|---|
| **Tệp mã nguồn** | `src/` (`11` tệp) + `drivers/` (`4` tệp) | Mục 1 tài liệu này | ✅ 100% |
| **Lệnh công khai LaTeX2e** | `203` lệnh (`qa/check_api.py`, `naming OK`) | [faststats-user-api.md](./faststats-user-api.md) | ✅ 100% |
| **Giao diện `expl3` & khóa `l3keys`** | Theo bảng từng mô-đun | Mục 3 tài liệu này | ✅ 100% |
| **Mã chẩn đoán (`l3msg`)** | 50 mã `faststats` + 7 mã `fastplots` | Mục 5 tài liệu này | ✅ 100% |

### 6.2. Quy trình Kiểm chứng Chuẩn (`QA` & `Gate`)
```powershell
python qa/check_api.py
python qa/lint_dag.py
python gate/check.py
l3build check
```

### Kiến trúc Driver L1 & Cầu nối `.cls` (`design-015`)
- **Entry-point L1:** Hỗ trợ options `draw`, `nodraw` (mặc định), `table`, `all` với guard chống nạp trùng.
- **Theme Registry & `class-sync`:** Cung cấp `\StatTheme` (local), `\StatTheme*` (global), `\StatDefineTheme{<tên>}[<base>]{<keys>}` với chuẩn hóa `_` → `-` (catcode-safe qua `l3str`), fallback `\providecolor{tc*}`, và hook `begindocument` kiểm tra `\tcClassThemeActive`.
