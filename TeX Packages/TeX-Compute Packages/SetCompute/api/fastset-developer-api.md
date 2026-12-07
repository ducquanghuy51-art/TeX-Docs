# `fastset` (`SetCompute`) — Tài liệu API Nhà phát triển (`Developer API` · `expl3`)

> **Gói:** `fastset` (`SetCompute`) · **Phiên bản:** `v3.0.0` · **Cập nhật:** `2026-12-02`  
> **Kiến trúc:** `src/` (`14` tệp) + `drivers/` (`4` tệp) · **Tài liệu người dùng:** [fastset-user-api.md](./fastset-user-api.md)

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
  K["fastset-kernel.sty"] --> P["fastset-parser.sty"]
  P --> S["fastset-store.sty"]
  S --> MOD["finite / real / ineq / logic / condition / karnaugh / venn / quantifier / param"]
  MOD --> ACC["fastset-access.sty (\SetVal, \SetPrint, \SetGet)"]
  ACC --> DRV["drivers/: table-driver / exam / tikz-driver (+ themes)"]
```

### 1.2. Bảng Phân rã Mô-đun Nguồn
Điểm vào `src/fastset.sty` nạp phẳng toàn bộ mô-đun theo DAG một chiều (không dùng `\file_input:n { src/... }` để đảm bảo `l3build check` và `l3build install` chạy độc lập).

| Tệp nguồn | Lệnh công khai | Hàm `expl3` công khai | Họ khóa `l3keys` |
|---|---:|---:|---|
| `src/fastset-access.sty` | 2 | 4 | `fastset / print`, `fastset / get` |
| `src/fastset-condition.sty` | 2 | 1 | `fastset / logiccond` |
| `src/fastset-finite.sty` | 4 | 6 | `fastset / finite`, `fastset / powerset`, `fastset / between`, `fastset / cartesian` |
| `src/fastset-ineq.sty` | 1 | 3 | `fastset / fromineq` |
| `src/fastset-karnaugh.sty` | 2 | 1 | `fastset / logickarnaugh` |
| `src/fastset-kernel.sty` | 0 | 46 | — |
| `src/fastset-logic.sty` | 6 | 7 | `fastset / logicexpr`, `fastset / logicequiv`, `fastset / logictransform` |
| `src/fastset-param.sty` | 2 | 2 | `fastset / paraminterval`, `fastset / paramcond` |
| `src/fastset-parser.sty` | 0 | 11 | — |
| `src/fastset-quantifier.sty` | 2 | 1 | `fastset / logicquant` |
| `src/fastset-real.sty` | 3 | 14 | `fastset / real`, `fastset / eval`, `fastset / relation` |
| `src/fastset-store.sty` | 0 | 10 | — |
| `src/fastset-venn.sty` | 2 | 0 | `fastset / venn`, `fastset / venn_count` |
| `src/fastset.sty` | 0 | 0 | — |
| `drivers/fastset-exam.sty` | 3 | 3 | `fastset / shortanswer`, `fastset / buildtf`, `fastset / printtf` |
| `drivers/fastset-table-driver.sty` | 8 | 6 | `fastset / printsteps`, `fastset / printvenn`, `fastset / printelems`, `fastset / printbetween`, `fastset / printtruthtable`, `fastset / logicexplain` |
| `drivers/fastset-tikz-driver.sty` | 11 | 8 | `fastset / tikznumline`, `fastset / tikzcompare`, `fastset / tikzhier`, `fastset / tikzvenn`, `fastset / tikzhasse`, `fastset / tikzcart`, `fastset / tikzkmap`, `fastset / tikzexport` |
| `drivers/fastset-tikz-themes.code.tex` | 2 | 1 | `fastset / tikztheme` |

---

<a id="dev-2-store-lifecycle"></a>

### Hợp đồng Cú pháp & Khóa (`design-016`)

- Mọi `DocumentCommand` công khai dùng chữ ký `{ m O{} }` (đã loại bỏ hoàn toàn argspec `g` và cơ chế peek thủ công).
- `\SetVal` khai báo bằng `\NewExpandableDocumentCommand { m }`.
- Mọi khóa `l3keys` công khai dùng `kebab-case`.

## 2. Kiến trúc Lưu trữ, Giao dịch & Vòng đời Đối tượng (`store`)

- **Tệp quản lý kho lưu trữ:** `src/fastset-store.sty`
- **Biến toàn cục đăng ký:** `\g__fastset_registry_prop`, `\g__fastset_lazy_handlers_prop`, `\g__fastset_uid_int`
- **Cơ chế Fail-Before-Commit:** Kiểm tra định danh (`[A-Za-z0-9_-]`), khóa bắt buộc, khóa lạ, xung đột ID và miền giá trị trên vùng đệm (`scratch`) trước khi ghi (commit) vào sổ đăng ký toàn cục.
- **Hàm điều phối kho (`store`):** `\fastset_tx_begin:n`, `\fastset_tx_put:nn`, `\fastset_tx_put:nx`, `\fastset_tx_commit:nN`, `\fastset_store_put:nnn`, `\fastset_store_put:nnx`, `\fastset_store_get:nnN`, `\fastset_store_val_expandable:nn`, `\fastset_store_register_lazy:nn`, `\fastset_store_ensure_warm:n`

---

<a id="dev-3-expl3-api"></a>
## 3. Giao diện Lập trình `expl3` & Hệ thống Khóa Nội bộ

### `src/fastset-access.sty` — Hàm công khai (4)

- `\fastset_query_value:n`
- `\fastset_query_value_kv:n`
- `\fastset_access_print:nn`
- `\fastset_access_get:nn`

### `src/fastset-condition.sty` — Hàm công khai (1)

- `\fastset_logic_cond_run:nn`

### `src/fastset-finite.sty` — Hàm công khai (6)

- `\fastset_finite_commit_seq:nNn`
- `\fastset_finite_new:nn`
- `\fastset_bigint_binom:nnN`
- `\fastset_finite_powerset:nn`
- `\fastset_finite_between:nn`
- `\fastset_finite_cartesian:nn`

### `src/fastset-ineq.sty` — Hàm công khai (3)

- `\fastset_ineq_parse_poly:nnN`
- `\fastset_ineq_solve:nn`
- `\fastset_ineq_solve_to_seq:nnN`

### `src/fastset-karnaugh.sty` — Hàm công khai (1)

- `\fastset_logic_karnaugh_run:nn`

### `src/fastset-kernel.sty` — Hàm công khai (46)

- `\fastset_tx_reset_error:`
- `\fastset_error:n`
- `\fastset_error:nn`
- `\fastset_error:nnn`
- `\fastset_prng_seed:n`
- `\fastset_prng_next:N`
- `\fastset_prng_range:nN`
- `\fastset_bigint_from_int:nN`
- `\fastset_bigint_from_str:nN`
- `\fastset_bigint_to_str:nN`
- `\fastset_bigint_neg:nN`
- `\fastset_bigint_cmp:nnN`
- `\fastset_bigint_add:nnN`
- `\fastset_bigint_sub:nnN`
- `\fastset_bigint_mul:nnN`
- `\fastset_bigint_mul_int:nnN`
- `\fastset_bigint_pow_two:nN`
- `\fastset_bigint_div_mod_int:nnNN`
- `\fastset_bigint_div_mod:nnNN`
- `\fastset_bigint_gcd:nnN`
- `\fastset_rat_reduce:nnN`
- `\fastset_rat_from_int:nN`
- `\fastset_rat_from_ints:nnN`
- `\fastset_rat_from_str:nN`
- `\fastset_rat_neg:nN`
- `\fastset_rat_add:nnN`
- `\fastset_rat_sub:nnN`
- `\fastset_rat_mul:nnN`
- `\fastset_rat_div:nnN`
- `\fastset_rat_cmp:nnN`
- `\fastset_rat_sign:n`
- `\fastset_rat_floor_int:nN`
- `\fastset_rat_ceil_int:nN`
- `\fastset_rat_to_tex:nN`
- `\fastset_quadrad_make:nnnN`
- `\fastset_quadrad_cmp:nnN`
- `\fastset_quadrad_floor_int:nN`
- `\fastset_quadrad_ceil_int:nN`
- `\fastset_ep_inf:n`
- `\fastset_ep_val:n`
- `\fastset_ep_tex:n`
- `\fastset_ep_closed:n`
- `\fastset_ep_make:nnnnN`
- `\fastset_ep_cmp:nnN`
- `\fastset_ep_ceil_int:nnN`
- `\fastset_ep_floor_int:nnN`

### `src/fastset-logic.sty` — Hàm công khai (7)

- `\fastset_logic_collect_vars:nN`
- `\fastset_logic_eval_ast:nN`
- `\fastset_logic_ast_to_tex:nN`
- `\fastset_logic_eval_table:VN`
- `\fastset_logic_expr_run:nn`
- `\fastset_logic_equiv_run:nn`
- `\fastset_logic_transform_run:nn`

### `src/fastset-param.sty` — Hàm công khai (2)

- `\fastset_param_new:nn`
- `\fastset_param_solve:nn`

### `src/fastset-parser.sty` — Hàm công khai (11)

- `\fastset_validate_id:nN`
- `\fastset_dispatch_target_keys:nnnN`
- `\fastset_dual_entry_read:N`
- `\fastset_parse_quadrad:nNN`
- `\fastset_parse_endpoint:nnN`
- `\fastset_parse_interval_expr:nN`
- `\fastset_parse_ineq_expr:nnN`
- `\fastset_parse_set_expr:nN`
- `\fastset_parse_setbuilder:nN`
- `\fastset_parse_logic_expr:nN`
- `\fastset_logic_collect_subexprs:nN`

### `src/fastset-quantifier.sty` — Hàm công khai (1)

- `\fastset_logic_quant_run:nn`

### `src/fastset-real.sty` — Hàm công khai (14)

- `\fastset_interval_nonempty:nnN`
- `\fastset_real_normalize:NN`
- `\fastset_real_complement:NN`
- `\fastset_real_union:NNN`
- `\fastset_real_intersect:NNN`
- `\fastset_real_diff:NNN`
- `\fastset_real_symdiff:NNN`
- `\fastset_real_format_tex:NN`
- `\fastset_real_lazy_analyze:n`
- `\fastset_real_commit_seq:nNn`
- `\fastset_real_new:nn`
- `\fastset_eval_run:nn`
- `\fastset_relation_check:nn`
- `\fastset_real_pick_witness:NN`

### `src/fastset-store.sty` — Hàm công khai (10)

- `\fastset_tx_begin:n`
- `\fastset_tx_put:nn`
- `\fastset_tx_put:nx`
- `\fastset_tx_commit:nN`
- `\fastset_store_put:nnn`
- `\fastset_store_put:nnx`
- `\fastset_store_get:nnN`
- `\fastset_store_val_expandable:nn`
- `\fastset_store_register_lazy:nn`
- `\fastset_store_ensure_warm:n`

### `src/fastset-venn.sty` — Helper nội bộ (9)

- `\__fastset_venn_load_elems:nN`
- `\__fastset_venn_add_to_mask:nn`
- `\__fastset_venn_tx_put_region:n`
- `\__fastset_venn_build:nn`
- `\__fastset_venn_parse_counts:V`
- `\__fastset_venn_get_count_one:VN`
- `\__fastset_venn_get_count_two:VVN`
- `\__fastset_venn_get_count_three:VVVN`
- `\__fastset_venn_count_build:nn`

### `drivers/fastset-exam.sty` — Hàm công khai (3)

- `\fastset_format_short_answer_run:nn`
- `\fastset_build_tf_run:nn`
- `\fastset_print_tf_run:nn`

### `drivers/fastset-table-driver.sty` — Hàm công khai (6)

- `\fastset_print_steps_run:nn`
- `\fastset_print_venn_report_run:nn`
- `\fastset_print_elements_run:nn`
- `\fastset_print_between_run:nn`
- `\fastset_print_truth_table_run:nn`
- `\fastset_logic_explain_run:nn`

### `drivers/fastset-tikz-driver.sty` — Hàm công khai (8)

- `\fastset_tikz_numline_run:nn`
- `\fastset_tikz_compare_run:nn`
- `\fastset_tikz_hier_run:nn`
- `\fastset_tikz_venn_run:nn`
- `\fastset_tikz_hasse_run:nn`
- `\fastset_tikz_cart_run:nn`
- `\fastset_tikz_karnaugh_run:nn`
- `\fastset_tikz_export_run:nn`

### `drivers/fastset-tikz-themes.code.tex` — Hàm công khai (1)

- `\fastset_tikz_apply_preset:nn`

---

<a id="dev-4-contracts"></a>
## 4. Hợp đồng Truy xuất L5 & Giao tiếp Driver (`Backend ↔ Drivers`)

- **Tầng truy xuất (`src/fastset-access.sty`):** `\SetVal`, `\SetPrint`, `\SetGet` — đọc thuộc tính qua dot-notation `{id.prop}` (expandable $O(1)$ cho `*Val`, lazy cache warm cho `*Print`/`*Get`).
- **Các tệp tầng trình bày (`drivers/`):** `drivers/fastset-exam.sty`, `drivers/fastset-table-driver.sty`, `drivers/fastset-tikz-driver.sty`, `drivers/fastset-tikz-themes.code.tex`.
- Driver chỉ đọc dữ liệu từ sổ đăng ký qua lớp Access/Store, tuyệt đối không ghi biến đổi trạng thái bài toán gốc.

---

<a id="dev-5-diagnostics"></a>
## 5. Hệ thống Chẩn đoán (`l3msg`), Tương thích & Mở rộng

- **Mã chẩn đoán đã đăng ký (20 mã):** `fastset/conflicting-id`, `fastset/division-by-zero`, `fastset/duplicate-id`, `fastset/incompatible-option`, `fastset/inconsistent-venn-counts`, `fastset/insufficient-tf-candidates`, `fastset/invalid-id`, `fastset/invalid-ineq-syntax`, `fastset/invalid-interval-syntax`, `fastset/invalid-logic-syntax`, `fastset/missing-id`, `fastset/missing-required-key`, `fastset/mixed-set-types`, `fastset/protected-macro-target`, `fastset/short-answer-overflow`, `fastset/too-many-logic-vars`, `fastset/unbounded-finite-operation`, `fastset/unknown-id`, `fastset/unknown-key`, `fastset/wrong-object-kind`
  - `python qa/check_api.py` — kiểm tra chỉ mục `api/README.md`, 0 link chết và độ phủ 100% lệnh công khai.
  - `python qa/lint_dag.py` — kiểm tra cấu trúc DAG một chiều trong `src/`/`drivers/`.
  - `python gate/check.py` — cổng kiểm tra tổng hợp trước phát hành.
  - `l3build check` — bộ kiểm thử hồi quy `testfiles/*.lvt`.

- **Quy tắc tương thích & mở rộng:** Mọi biến/hàm nội bộ tiền tố `\__fastset_*` / `\g__fastset_*` / `\l__fastset_*` có thể thay đổi giữa các phiên bản; mã bên ngoài và driver chỉ tiêu thụ qua lệnh công khai hoặc lớp truy xuất ở Mục 3 & 4.

---

<a id="dev-6-coverage"></a>
## 6. Bảng Xác nhận Độ phủ & Quy trình Kiểm chứng (`QA`)

### 6.1. Bảng Xác nhận Độ phủ
| Hạng mục | Phạm vi thực tế | Tài liệu tham chiếu | Độ phủ |
|---|---|---|---|
| **Tệp mã nguồn** | `src/` (`14` tệp) + `drivers/` (`4` tệp) | Mục 1 tài liệu này | ✅ 100% |
| **Lệnh công khai LaTeX2e** | `58` lệnh (`qa/check_api.py`, `naming OK`) | [fastset-user-api.md](./fastset-user-api.md) | ✅ 100% |
| **Giao diện `expl3` & khóa `l3keys`** | Theo bảng từng mô-đun | Mục 3 tài liệu này | ✅ 100% |
| **Mã chẩn đoán (`l3msg`)** | 20 mã `fastset/*` | Mục 5 tài liệu này | ✅ 100% |

### 6.2. Quy trình Kiểm chứng Chuẩn (`QA` & `Gate`)
```powershell
python qa/check_api.py
python qa/lint_dag.py
python gate/check.py
l3build check
```

### Kiến trúc Driver L1 & Cầu nối `.cls` (`design-015`)
- **Entry-point L1:** Hỗ trợ options `draw`, `nodraw` (mặc định), `table`, `all` với guard chống nạp trùng.
- **Theme Registry & `class-sync`:** Cung cấp `\SetTheme` (local), `\SetTheme*` (global), `\SetDefineTheme{<tên>}[<base>]{<keys>}` với chuẩn hóa `_` → `-` (catcode-safe qua `l3str`), fallback `\providecolor{tc*}`, và hook `begindocument` kiểm tra `\tcClassThemeActive`.
