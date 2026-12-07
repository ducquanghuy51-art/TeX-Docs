# `fastseq` (`SeqCompute`) — Tài liệu API Nhà phát triển (`Developer API` · `expl3`)

> **Gói:** `fastseq` (`SeqCompute`) · **Phiên bản:** `v3.0.0` · **Cập nhật:** `2026-12-02`  
> **Kiến trúc:** `src/` (`13` tệp) + `drivers/` (`4` tệp) · **Tài liệu người dùng:** [fastseq-user-api.md](./fastseq-user-api.md)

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
  K["fastseq-kernel.sty"] --> P["fastseq-parser.sty"]
  P --> S["fastseq-store.sty"]
  S --> MOD["prog / recurrence / general / diff / sum / limit / induction / finance"]
  MOD --> ACC["fastseq-access.sty (\SeqVal, \SeqPrint, \SeqGet)"]
  ACC --> DRV["drivers/: table-driver / exam / tikz-driver (+ themes)"]
```

### 1.2. Bảng Phân rã Mô-đun Nguồn
Điểm vào `src/fastseq.sty` nạp phẳng toàn bộ mô-đun theo DAG một chiều (không dùng `\file_input:n { src/... }` để đảm bảo `l3build check` và `l3build install` chạy độc lập).

| Tệp nguồn | Lệnh công khai | Hàm `expl3` công khai | Họ khóa `l3keys` |
|---|---:|---:|---|
| `src/fastseq-access.sty` | 2 | 2 | `fastseq / print`, `fastseq / get` |
| `src/fastseq-diff.sty` | 2 | 3 | `fastseq / diff`, `fastseq / transform` |
| `src/fastseq-finance.sty` | 12 | 6 | `fastseq / fin-simple`, `fastseq / fin-compound`, `fastseq / fin-savings`, `fastseq / fin-loan`, `fastseq / fin-annuity`, `fastseq / fin-compare` |
| `src/fastseq-general.sty` | 1 | 2 | `fastseq / formula` |
| `src/fastseq-induction.sty` | 1 | 1 | `fastseq / induction` |
| `src/fastseq-kernel.sty` | 0 | 45 | — |
| `src/fastseq-limit.sty` | 1 | 1 | `fastseq / limit` |
| `src/fastseq-parser.sty` | 0 | 9 | `fastseq / #1` |
| `src/fastseq-prog.sty` | 4 | 6 | `fastseq / ap`, `fastseq / gp`, `fastseq / check`, `fastseq / repeat-decimal` |
| `src/fastseq-recurrence.sty` | 1 | 2 | `fastseq / recurrence` |
| `src/fastseq-store.sty` | 0 | 7 | — |
| `src/fastseq-sum.sty` | 2 | 2 | `fastseq / find-index`, `fastseq / sum` |
| `src/fastseq.sty` | 0 | 0 | — |
| `drivers/fastseq-exam.sty` | 3 | 3 | `fastseq / build-tf`, `fastseq / print-tf`, `fastseq / short-answer` |
| `drivers/fastseq-table-driver.sty` | 8 | 6 | `fastseq / print-terms-table`, `fastseq / explain-progression`, `fastseq / explain-limit`, `fastseq / print-induction`, `fastseq / print-schedule`, `fastseq / explain-plan` |
| `drivers/fastseq-tikz-driver.sty` | 11 | 8 | `fastseq / tikz-plot`, `fastseq / tikz-cobweb`, `fastseq / tikz-partial-sums`, `fastseq / tikz-geom`, `fastseq / tikz-cashflow`, `fastseq / tikz-breakdown`, `fastseq / tikz-compare`, `fastseq / tikz-export` |
| `drivers/fastseq-tikz-themes.code.tex` | 2 | 0 | `fastseq / tikz-set` |

---

<a id="dev-2-store-lifecycle"></a>

### Hợp đồng Cú pháp & Khóa (`design-016`)

- Mọi `DocumentCommand` công khai dùng chữ ký `{ m O{} }` (đã loại bỏ hoàn toàn argspec `g` và cơ chế peek thủ công).
- `\SeqVal` khai báo bằng `\NewExpandableDocumentCommand { m }`.
- Mọi khóa `l3keys` công khai dùng `kebab-case`.

## 2. Kiến trúc Lưu trữ, Giao dịch & Vòng đời Đối tượng (`store`)

- **Tệp quản lý kho lưu trữ:** `src/fastseq-store.sty`
- **Biến toàn cục đăng ký:** `\g__fastseq_registry_prop`, `\g__fastseq_lazy_hooks_prop`, `\g__fastseq_uid_int`
- **Cơ chế Fail-Before-Commit:** Kiểm tra định danh (`[A-Za-z0-9_-]`), khóa bắt buộc, khóa lạ, xung đột ID và miền giá trị trên vùng đệm (`scratch`) trước khi ghi (commit) vào sổ đăng ký toàn cục.
- **Hàm điều phối kho (`store`):** `\fastseq_store_begin:nn`, `\fastseq_store_put:nn`, `\fastseq_store_commit:n`, `\fastseq_store_get_raw:nn`, `\fastseq_store_cache_put:nnn`, `\fastseq_store_register_lazy:nn`, `\fastseq_store_ensure_prop:nn`

---

<a id="dev-3-expl3-api"></a>
## 3. Giao diện Lập trình `expl3` & Hệ thống Khóa Nội bộ

### `src/fastseq-access.sty` — Hàm công khai (2)

- `\fastseq_split_dot_notation:nNN`
- `\fastseq_print_value:n`

### `src/fastseq-diff.sty` — Hàm công khai (3)

- `\fastseq_diff_run:nn`
- `\fastseq_transform_lazy:nn`
- `\fastseq_transform_run:nn`

### `src/fastseq-finance.sty` — Hàm công khai (6)

- `\fastseq_fin_simple:nn`
- `\fastseq_fin_compound:nn`
- `\fastseq_fin_savings:nn`
- `\fastseq_fin_loan:nn`
- `\fastseq_fin_annuity:nn`
- `\fastseq_fin_compare:nn`

### `src/fastseq-general.sty` — Hàm công khai (2)

- `\fastseq_formula_lazy:nn`
- `\fastseq_formula_new:nn`

### `src/fastseq-induction.sty` — Hàm công khai (1)

- `\fastseq_induction_new:nn`

### `src/fastseq-kernel.sty` — Hàm công khai (45)

- `\fastseq_error_clear:`
- `\fastseq_raise_error:nn`
- `\fastseq_raise_error:nnn`
- `\fastseq_prng_seed:n`
- `\fastseq_prng_next:N`
- `\fastseq_prng_range:nnN`
- `\fastseq_bigint_from_str:nN`
- `\fastseq_bigint_to_str:nN`
- `\fastseq_bigint_neg:nN`
- `\fastseq_bigint_abs:nN`
- `\fastseq_bigint_cmp:nnN`
- `\fastseq_bigint_add:nnN`
- `\fastseq_bigint_sub:nnN`
- `\fastseq_bigint_mul:nnN`
- `\fastseq_bigint_divmod:nnNN`
- `\fastseq_bigint_gcd:nnN`
- `\fastseq_bigint_pow:nnN`
- `\fastseq_bigint_factorial:nN`
- `\fastseq_bigint_isqrt:nNN`
- `\fastseq_bigint_to_fp:nN`
- `\fastseq_rat_from_bigint:nnN`
- `\fastseq_rat_from_str:nN`
- `\fastseq_rat_to_str:nN`
- `\fastseq_rat_to_tex:nN`
- `\fastseq_rat_to_fp:nN`
- `\fastseq_rat_neg:nN`
- `\fastseq_rat_abs:nN`
- `\fastseq_rat_add:nnN`
- `\fastseq_rat_sub:nnN`
- `\fastseq_rat_mul:nnN`
- `\fastseq_rat_div:nnN`
- `\fastseq_rat_cmp:nnN`
- `\fastseq_rat_pow:nnN`
- `\fastseq_rat_round:nnN`
- `\fastseq_int_squarefree:nNN`
- `\fastseq_surd_simplify:nnN`
- `\fastseq_surd_to_tex:nN`
- `\fastseq_quadrad_new:nnnN`
- `\fastseq_quadrad_add:nnN`
- `\fastseq_quadrad_sub:nnN`
- `\fastseq_quadrad_mul:nnN`
- `\fastseq_quadrad_div:nnN`
- `\fastseq_quadrad_solve_quadratic:nnnNN`
- `\fastseq_quadrad_to_tex:nN`
- `\fastseq_quadrad_to_fp:nN`

### `src/fastseq-limit.sty` — Hàm công khai (1)

- `\fastseq_limit_analyze:nn`

### `src/fastseq-parser.sty` — Hàm công khai (9)

- `\fastseq_register_id_key:n`
- `\fastseq_dispatch_target_keys:nnnN`
- `\fastseq_parse_expr:nN`
- `\fastseq_ast_eval_rat:nnN`
- `\fastseq_ast_eval_fp:nnN`
- `\fastseq_parse_given:nN`
- `\fastseq_parse_repeat_decimal:nNNNNN`
- `\fastseq_parse_cond:nNNNN`
- `\fastseq_parse_finance_num:nN`

### `src/fastseq-prog.sty` — Hàm công khai (6)

- `\fastseq_ap_lazy:nn`
- `\fastseq_ap_new:nn`
- `\fastseq_gp_lazy:nn`
- `\fastseq_gp_new:nn`
- `\fastseq_check_run:nn`
- `\fastseq_repeat_decimal:nn`

### `src/fastseq-recurrence.sty` — Hàm công khai (2)

- `\fastseq_recurrence_lazy:nn`
- `\fastseq_recurrence_new:nn`

### `src/fastseq-store.sty` — Hàm công khai (7)

- `\fastseq_store_begin:nn`
- `\fastseq_store_put:nn`
- `\fastseq_store_commit:n`
- `\fastseq_store_get_raw:nn`
- `\fastseq_store_cache_put:nnn`
- `\fastseq_store_register_lazy:nn`
- `\fastseq_store_ensure_prop:nn`

### `src/fastseq-sum.sty` — Hàm công khai (2)

- `\fastseq_find_index:nn`
- `\fastseq_sum_run:nn`

### `drivers/fastseq-exam.sty` — Hàm công khai (3)

- `\fastseq_build_true_false:nn`
- `\fastseq_print_true_false_items:nn`
- `\fastseq_format_short_answer:nn`

### `drivers/fastseq-table-driver.sty` — Hàm công khai (6)

- `\fastseq_print_terms_table:nn`
- `\fastseq_explain_progression:nn`
- `\fastseq_explain_limit:nn`
- `\fastseq_print_induction:nn`
- `\fastseq_fin_print_schedule:nn`
- `\fastseq_fin_explain_plan:nn`

### `drivers/fastseq-tikz-driver.sty` — Hàm công khai (8)

- `\fastseq_tikz_plot:nn`
- `\fastseq_tikz_cobweb:nn`
- `\fastseq_tikz_partial_sums:nn`
- `\fastseq_tikz_geometric:nn`
- `\fastseq_fin_tikz_cashflow:nn`
- `\fastseq_fin_tikz_breakdown:nn`
- `\fastseq_fin_tikz_compare:nn`
- `\fastseq_tikz_export_coords:nn`

### `drivers/fastseq-tikz-themes.code.tex` — Helper nội bộ (2)

- `\__fastseq_tz_sync_halo:`
- `\__fastseq_tz_apply_preset:n`

---

<a id="dev-4-contracts"></a>
## 4. Hợp đồng Truy xuất L5 & Giao tiếp Driver (`Backend ↔ Drivers`)

- **Tầng truy xuất (`src/fastseq-access.sty`):** `\SeqVal`, `\SeqPrint`, `\SeqGet` — đọc thuộc tính qua dot-notation `{id.prop}` (expandable $O(1)$ cho `*Val`, lazy cache warm cho `*Print`/`*Get`).
- **Các tệp tầng trình bày (`drivers/`):** `drivers/fastseq-exam.sty`, `drivers/fastseq-table-driver.sty`, `drivers/fastseq-tikz-driver.sty`, `drivers/fastseq-tikz-themes.code.tex`.
- Driver chỉ đọc dữ liệu từ sổ đăng ký qua lớp Access/Store, tuyệt đối không ghi biến đổi trạng thái bài toán gốc.

---

<a id="dev-5-diagnostics"></a>
## 5. Hệ thống Chẩn đoán (`l3msg`), Tương thích & Mở rộng

- **Mã chẩn đoán đã đăng ký (20 mã):** `fastseq/ambiguous-gp-sign`, `fastseq/conflicting-id`, `fastseq/division-by-zero`, `fastseq/duplicate-id`, `fastseq/incompatible-option`, `fastseq/insufficient-tf-candidates`, `fastseq/invalid-id`, `fastseq/invalid-number-format`, `fastseq/invalid-recurrence-init`, `fastseq/missing-id`, `fastseq/missing-required-key`, `fastseq/negative-finance-param`, `fastseq/non-convergent-gp`, `fastseq/protected-macro-target`, `fastseq/short-answer-overflow`, `fastseq/tikz-invalid-context`, `fastseq/unknown-id`, `fastseq/unknown-key`, `fastseq/unsolvable-system`, `fastseq/wrong-object-kind`
  - `python qa/check_api.py` — kiểm tra chỉ mục `api/README.md`, 0 link chết và độ phủ 100% lệnh công khai.
  - `python qa/lint_dag.py` — kiểm tra cấu trúc DAG một chiều trong `src/`/`drivers/`.
  - `python gate/check.py` — cổng kiểm tra tổng hợp trước phát hành.
  - `l3build check` — bộ kiểm thử hồi quy `testfiles/*.lvt`.

- **Quy tắc tương thích & mở rộng:** Mọi biến/hàm nội bộ tiền tố `\__fastseq_*` / `\g__fastseq_*` / `\l__fastseq_*` có thể thay đổi giữa các phiên bản; mã bên ngoài và driver chỉ tiêu thụ qua lệnh công khai hoặc lớp truy xuất ở Mục 3 & 4.

---

<a id="dev-6-coverage"></a>
## 6. Bảng Xác nhận Độ phủ & Quy trình Kiểm chứng (`QA`)

### 6.1. Bảng Xác nhận Độ phủ
| Hạng mục | Phạm vi thực tế | Tài liệu tham chiếu | Độ phủ |
|---|---|---|---|
| **Tệp mã nguồn** | `src/` (`13` tệp) + `drivers/` (`4` tệp) | Mục 1 tài liệu này | ✅ 100% |
| **Lệnh công khai LaTeX2e** | `61` lệnh (`qa/check_api.py`, `naming OK`) | [fastseq-user-api.md](./fastseq-user-api.md) | ✅ 100% |
| **Giao diện `expl3` & khóa `l3keys`** | Theo bảng từng mô-đun | Mục 3 tài liệu này | ✅ 100% |
| **Mã chẩn đoán (`l3msg`)** | 20 mã `fastseq/*` | Mục 5 tài liệu này | ✅ 100% |

### 6.2. Quy trình Kiểm chứng Chuẩn (`QA` & `Gate`)
```powershell
python qa/check_api.py
python qa/lint_dag.py
python gate/check.py
l3build check
```

### Kiến trúc Driver L1 & Cầu nối `.cls` (`design-015`)
- **Entry-point L1:** Hỗ trợ options `draw`, `nodraw` (mặc định), `table`, `all` với guard chống nạp trùng.
- **Theme Registry & `class-sync`:** Cung cấp `\SeqTheme` (local), `\SeqTheme*` (global), `\SeqDefineTheme{<tên>}[<base>]{<keys>}` với chuẩn hóa `_` → `-` (catcode-safe qua `l3str`), fallback `\providecolor{tc*}`, và hook `begindocument` kiểm tra `\tcClassThemeActive`.
