# `fasttrig` (`TrigCompute`) — Tài liệu API Nhà phát triển (`Developer API` · `expl3`)

> **Gói:** `fasttrig` (`TrigCompute`) · **Phiên bản:** `v3.0.0` · **Cập nhật:** `2026-12-02`  
> **Kiến trúc:** `src/` (`16` tệp) + `drivers/` (`4` tệp) · **Tài liệu người dùng:** [fasttrig-user-api.md](./fasttrig-user-api.md)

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
  K["fasttrig-kernel.sty"] --> P["fasttrig-parser.sty"]
  P --> S["fasttrig-store.sty"]
  S --> ANG["angle -> transform -> verify -> triangle -> model"]
  ANG --> SOL["wave -> extrema -> roots -> equation -> param -> inequality"]
  SOL --> ACC["fasttrig-access.sty (\TrigVal, \TrigPrint, \TrigGet)"]
  ACC --> DRV["drivers/: table-driver / exam / tikz-driver (+ themes)"]
```

### 1.2. Bảng Phân rã Mô-đun Nguồn
Điểm vào `src/fasttrig.sty` nạp phẳng toàn bộ mô-đun theo DAG một chiều (không dùng `\file_input:n { src/... }` để đảm bảo `l3build check` và `l3build install` chạy độc lập).

| Tệp nguồn | Lệnh công khai | Hàm `expl3` công khai | Họ khóa `l3keys` |
|---|---:|---:|---|
| `src/fasttrig-access.sty` | 2 | 3 | `fasttrig / print`, `fasttrig / get` |
| `src/fasttrig-angle.sty` | 3 | 4 | `fasttrig / angle`, `fasttrig / convert`, `fasttrig / from-value` |
| `src/fasttrig-equation.sty` | 1 | 1 | `fasttrig / equation` |
| `src/fasttrig-extrema.sty` | 1 | 1 | `fasttrig / extrema` |
| `src/fasttrig-inequality.sty` | 1 | 1 | `fasttrig / inequality` |
| `src/fasttrig-kernel.sty` | 0 | 56 | — |
| `src/fasttrig-model.sty` | 1 | 1 | `fasttrig / model` |
| `src/fasttrig-param.sty` | 1 | 1 | `fasttrig / param-eq` |
| `src/fasttrig-parser.sty` | 0 | 5 | — |
| `src/fasttrig-roots.sty` | 4 | 9 | `fasttrig / rootset`, `fasttrig / exclude-roots`, `fasttrig / filter-domain` |
| `src/fasttrig-store.sty` | 0 | 8 | — |
| `src/fasttrig-transform.sty` | 2 | 2 | `fasttrig / reduce`, `fasttrig / identity` |
| `src/fasttrig-triangle.sty` | 1 | 1 | `fasttrig / triangle` |
| `src/fasttrig-verify.sty` | 1 | 1 | `fasttrig / verify` |
| `src/fasttrig-wave.sty` | 1 | 1 | `fasttrig / wave` |
| `src/fasttrig.sty` | 0 | 0 | — |
| `drivers/fasttrig-exam.sty` | 3 | 0 | `fasttrig / build-tf`, `fasttrig / print-tf`, `fasttrig / short-answer` |
| `drivers/fasttrig-table-driver.sty` | 8 | 0 | `fasttrig / value-table`, `fasttrig / sign-table`, `fasttrig / triangle-report`, `fasttrig / print-solutions`, `fasttrig / explain-eq`, `fasttrig / print-domain-roots`, `fasttrig / explain-angle`, `fasttrig / explain-extrema` |
| `drivers/fasttrig-tikz-driver.sty` | 9 | 0 | `fasttrig / tikz-base-circle`, `fasttrig / tikz-directed-arc`, `fasttrig / tikz-plot-points`, `fasttrig / tikz-axis-line`, `fasttrig / tikz-unit-circle`, `fasttrig / tikz-draw-wave`, `fasttrig / tikz-draw-triangle`, `fasttrig / tikz-draw-model`, `fasttrig / tikz-export-coords` |
| `drivers/fasttrig-tikz-themes.code.tex` | 2 | 0 | `fasttrig / tikz-set`, `fasttrig / tikz-define-style` |

---

<a id="dev-2-store-lifecycle"></a>

### Hợp đồng Cú pháp & Khóa (`design-016`)

- Mọi `DocumentCommand` công khai dùng chữ ký `{ m O{} }` (đã loại bỏ hoàn toàn argspec `g` và cơ chế peek thủ công).
- `\TrigVal` khai báo bằng `\NewExpandableDocumentCommand { m }`.
- Mọi khóa `l3keys` công khai dùng `kebab-case`.

## 2. Kiến trúc Lưu trữ, Giao dịch & Vòng đời Đối tượng (`store`)

- **Tệp quản lý kho lưu trữ:** `src/fasttrig-store.sty`
- **Biến toàn cục đăng ký:** `\g__fasttrig_registry_prop`, `\g__fasttrig_warmers_prop`, `\g__fasttrig_uid_int`
- **Cơ chế Fail-Before-Commit:** Kiểm tra định danh (`[A-Za-z0-9_-]`), khóa bắt buộc, khóa lạ, xung đột ID và miền giá trị trên vùng đệm (`scratch`) trước khi ghi (commit) vào sổ đăng ký toàn cục.
- **Hàm điều phối kho (`store`):** `\fasttrig_store_begin:nn`, `\fasttrig_store_put:nn`, `\fasttrig_store_abort:`, `\fasttrig_store_commit:`, `\fasttrig_store_gput:nnn`, `\fasttrig_store_register_warmer:nn`, `\fasttrig_store_warm:n`, `\fasttrig_store_get_raw:nn`

---

<a id="dev-3-expl3-api"></a>
## 3. Giao diện Lập trình `expl3` & Hệ thống Khóa Nội bộ

### `src/fasttrig-access.sty` — Hàm công khai (3)

- `\fasttrig_query_value:n`
- `\fasttrig_query_print:nn`
- `\fasttrig_query_get:nn`

### `src/fasttrig-angle.sty` — Hàm công khai (4)

- `\fasttrig_angle_eval_ratpi:n`
- `\fasttrig_angle_new:nn`
- `\fasttrig_angle_convert:nn`
- `\fasttrig_angle_from_value:nn`

### `src/fasttrig-equation.sty` — Hàm công khai (1)

- `\fasttrig_eq_solve:nn`

### `src/fasttrig-extrema.sty` — Hàm công khai (1)

- `\fasttrig_extrema_solve:nn`

### `src/fasttrig-inequality.sty` — Hàm công khai (1)

- `\fasttrig_ineq_solve:nn`

### `src/fasttrig-kernel.sty` — Hàm công khai (56)

- `\fasttrig_msg_reset:`
- `\fasttrig_msg_error:nn`
- `\fasttrig_msg_error:nnn`
- `\fasttrig_msg_error:nnnn`
- `\fasttrig_msg_warning:nn`
- `\fasttrig_int_abs:n`
- `\fasttrig_int_gcd:nn`
- `\fasttrig_int_lcm:nn`
- `\fasttrig_int_floor_mod:nn`
- `\fasttrig_int_floor_div:nn`
- `\fasttrig_int_squarefree_split:nNN`
- `\fasttrig_bigint_from_str:nN`
- `\fasttrig_bigint_to_str:nN`
- `\fasttrig_bigint_cmp:nnN`
- `\fasttrig_bigint_add:nnN`
- `\fasttrig_bigint_sub:nnN`
- `\fasttrig_bigint_mul:nnN`
- `\fasttrig_round_half_away:nnnN`
- `\fasttrig_rat_new:nnN`
- `\fasttrig_rat_add:nnN`
- `\fasttrig_rat_sub:nnN`
- `\fasttrig_rat_mul:nnN`
- `\fasttrig_rat_div:nnN`
- `\fasttrig_rat_neg:nN`
- `\fasttrig_rat_cmp:nn`
- `\fasttrig_rat_to_fp:n`
- `\fasttrig_rat_to_tex:nN`
- `\fasttrig_ratpi_new_exact:nnN`
- `\fasttrig_ratpi_new_approx:nnnnN`
- `\fasttrig_ratpi_add:nnN`
- `\fasttrig_ratpi_sub:nnN`
- `\fasttrig_ratpi_neg:nN`
- `\fasttrig_ratpi_scale_rat:nnN`
- `\fasttrig_ratpi_div_rat:nnN`
- `\fasttrig_ratpi_normalize_pos:nN`
- `\fasttrig_ratpi_normalize_principal:nN`
- `\fasttrig_ratpi_turns:nN`
- `\fasttrig_ratpi_lcm_period:nN`
- `\fasttrig_ratpi_to_fp:n`
- `\fasttrig_ratpi_to_deg_rat:nN`
- `\fasttrig_ratpi_to_dms:nN`
- `\fasttrig_ratpi_to_tex:nN`
- `\fasttrig_rad_new_qtwelve:nnnnnN`
- `\fasttrig_rad_new_qd:nnnnN`
- `\fasttrig_rad_from_rat:nnN`
- `\fasttrig_rad_sqrt_rat:nnN`
- `\fasttrig_rad_neg:nN`
- `\fasttrig_rad_add:nnN`
- `\fasttrig_rad_sub:nnN`
- `\fasttrig_rad_mul:nnN`
- `\fasttrig_rad_div:nnN`
- `\fasttrig_rad_to_tex:nN`
- `\fasttrig_rad_to_fp:n`
- `\fasttrig_prng_seed:n`
- `\fasttrig_prng_next:N`
- `\fasttrig_prng_randint:nnN`

### `src/fasttrig-model.sty` — Hàm công khai (1)

- `\fasttrig_model_run:nn`

### `src/fasttrig-param.sty` — Hàm công khai (1)

- `\fasttrig_param_eq_solve:nn`

### `src/fasttrig-parser.sty` — Hàm công khai (5)

- `\fasttrig_dispatch_target_keys:nnnN`
- `\fasttrig_parse_angle:nnN`
- `\fasttrig_parse_family:nN`
- `\fasttrig_parse_interval:nNNNNN`
- `\fasttrig_parse_eq_ast:nN`

### `src/fasttrig-roots.sty` — Hàm công khai (9)

- `\fasttrig_roots_sort_pts:N`
- `\fasttrig_roots_expand_on_circle:NN`
- `\fasttrig_roots_combine_points:NNnNN`
- `\fasttrig_roots_commit_object:nnnnNNN`
- `\fasttrig_roots_new:nn`
- `\fasttrig_roots_combine:nn`
- `\fasttrig_roots_parse_excl_item:nN`
- `\fasttrig_roots_exclude:nn`
- `\fasttrig_roots_filter:nn`

### `src/fasttrig-store.sty` — Hàm công khai (8)

- `\fasttrig_store_begin:nn`
- `\fasttrig_store_put:nn`
- `\fasttrig_store_abort:`
- `\fasttrig_store_commit:`
- `\fasttrig_store_gput:nnn`
- `\fasttrig_store_register_warmer:nn`
- `\fasttrig_store_warm:n`
- `\fasttrig_store_get_raw:nn`

### `src/fasttrig-transform.sty` — Hàm công khai (2)

- `\fasttrig_reduce_run:nn`
- `\fasttrig_identity_run:nn`

### `src/fasttrig-triangle.sty` — Hàm công khai (1)

- `\fasttrig_triangle_solve:nn`

### `src/fasttrig-verify.sty` — Hàm công khai (1)

- `\fasttrig_verify_run:nn`

### `src/fasttrig-wave.sty` — Hàm công khai (1)

- `\fasttrig_wave_new:nn`

### `drivers/fasttrig-exam.sty` — Helper nội bộ (3)

- `\__fasttrig_exm_pick_cand:nnnnnn`
- `\__fasttrig_exm_build_roots_tf:n`
- `\__fasttrig_exm_fmt_item:nnN`

### `drivers/fasttrig-table-driver.sty` — Helper nội bộ (3)

- `\__fasttrig_tbl_fmt_fp:nN`
- `\__fasttrig_tbl_fmt_rad_fp:nN`
- `\__fasttrig_tbl_add_pt:n`

### `drivers/fasttrig-tikz-driver.sty` — Helper nội bộ (11)

- `\__fasttrig_tk_wrap:nn`
- `\__fasttrig_tk_dim_cm:N`
- `\__fasttrig_tk_draw_base_circle:`
- `\__fasttrig_tk_draw_directed_arc:`
- `\__fasttrig_tk_draw_plot_points:n`
- `\__fasttrig_tk_draw_axis_line:`
- `\__fasttrig_tk_draw_ineq_arcs:n`
- `\__fasttrig_tk_eval_wave:nN`
- `\__fasttrig_tk_draw_wave:n`
- `\__fasttrig_tk_draw_triangle:n`
- `\__fasttrig_tk_draw_model:n`

### `drivers/fasttrig-tikz-themes.code.tex` — Helper nội bộ (2)

- `\__fasttrig_tk_apply_preset:n`
- `\__fasttrig_tk_apply_theme:n`

---

<a id="dev-4-contracts"></a>
## 4. Hợp đồng Truy xuất L5 & Giao tiếp Driver (`Backend ↔ Drivers`)

- **Tầng truy xuất (`src/fasttrig-access.sty`):** `\TrigVal`, `\TrigPrint`, `\TrigGet` — đọc thuộc tính qua dot-notation `{id.prop}` (expandable $O(1)$ cho `*Val`, lazy cache warm cho `*Print`/`*Get`).
- **Các tệp tầng trình bày (`drivers/`):** `drivers/fasttrig-exam.sty`, `drivers/fasttrig-table-driver.sty`, `drivers/fasttrig-tikz-driver.sty`, `drivers/fasttrig-tikz-themes.code.tex`.
- Driver chỉ đọc dữ liệu từ sổ đăng ký qua lớp Access/Store, tuyệt đối không ghi biến đổi trạng thái bài toán gốc.

---

<a id="dev-5-diagnostics"></a>
## 5. Hệ thống Chẩn đoán (`l3msg`), Tương thích & Mở rộng

- **Mã chẩn đoán đã đăng ký (20 mã):** `fasttrig/ambiguous-ssa-triangle`, `fasttrig/conflicting-id`, `fasttrig/duplicate-id`, `fasttrig/incompatible-option`, `fasttrig/insufficient-tf-candidates`, `fasttrig/invalid-angle-syntax`, `fasttrig/invalid-eq-syntax`, `fasttrig/invalid-id`, `fasttrig/invalid-interval-syntax`, `fasttrig/invalid-triangle-data`, `fasttrig/invalid-trig-value`, `fasttrig/missing-id`, `fasttrig/missing-required-key`, `fasttrig/protected-macro-target`, `fasttrig/short-answer-overflow`, `fasttrig/undefined-trig-value`, `fasttrig/unknown-id`, `fasttrig/unknown-key`, `fasttrig/wrong-object-kind`, `fasttrig/zero-denominator-extrema`
  - `python qa/check_api.py` — kiểm tra chỉ mục `api/README.md`, 0 link chết và độ phủ 100% lệnh công khai.
  - `python qa/lint_dag.py` — kiểm tra cấu trúc DAG một chiều trong `src/`/`drivers/`.
  - `python gate/check.py` — cổng kiểm tra tổng hợp trước phát hành.
  - `l3build check` — bộ kiểm thử hồi quy `testfiles/*.lvt`.

- **Quy tắc tương thích & mở rộng:** Mọi biến/hàm nội bộ tiền tố `\__fasttrig_*` / `\g__fasttrig_*` / `\l__fasttrig_*` có thể thay đổi giữa các phiên bản; mã bên ngoài và driver chỉ tiêu thụ qua lệnh công khai hoặc lớp truy xuất ở Mục 3 & 4.

---

<a id="dev-6-coverage"></a>
## 6. Bảng Xác nhận Độ phủ & Quy trình Kiểm chứng (`QA`)

### 6.1. Bảng Xác nhận Độ phủ
| Hạng mục | Phạm vi thực tế | Tài liệu tham chiếu | Độ phủ |
|---|---|---|---|
| **Tệp mã nguồn** | `src/` (`16` tệp) + `drivers/` (`4` tệp) | Mục 1 tài liệu này | ✅ 100% |
| **Lệnh công khai LaTeX2e** | `53` lệnh (`qa/check_api.py`, `naming OK`) | [fasttrig-user-api.md](./fasttrig-user-api.md) | ✅ 100% |
| **Giao diện `expl3` & khóa `l3keys`** | Theo bảng từng mô-đun | Mục 3 tài liệu này | ✅ 100% |
| **Mã chẩn đoán (`l3msg`)** | 20 mã `fasttrig/*` | Mục 5 tài liệu này | ✅ 100% |

### 6.2. Quy trình Kiểm chứng Chuẩn (`QA` & `Gate`)
```powershell
python qa/check_api.py
python qa/lint_dag.py
python gate/check.py
l3build check
```

### Kiến trúc Driver L1 & Cầu nối `.cls` (`design-015`)
- **Entry-point L1:** Hỗ trợ options `draw`, `nodraw` (mặc định), `table`, `all` với guard chống nạp trùng.
- **Theme Registry & `class-sync`:** Cung cấp `\TrigTheme` (local), `\TrigTheme*` (global), `\TrigDefineTheme{<tên>}[<base>]{<keys>}` với chuẩn hóa `_` → `-` (catcode-safe qua `l3str`), fallback `\providecolor{tc*}`, và hook `begindocument` kiểm tra `\tcClassThemeActive`.
