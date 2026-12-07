# `fastcalc` (`FuncCompute`) — Tài liệu API Nhà phát triển (`Developer API` · `expl3`)

> **Gói:** `fastcalc` (`FuncCompute`) · **Phiên bản:** `0.1.0` · **Cập nhật:** `2026-12-02`  
> **Kiến trúc:** `src/` (`29` tệp) + `drivers/` (`6` tệp) · **Tài liệu người dùng:** [fastcalc-user-api.md](./fastcalc-user-api.md)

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

Gói `FuncCompute` (`fastcalc`) được phân tầng nghiêm ngặt từ `L0` đến `L6` trong `src/` (tổng **29 tệp**: 28 tệp `.sty` + 1 tệp `fastcalc-kernel.lua`), tách biệt hoàn toàn với **6 tệp** trình bày trong `drivers/`. Toàn bộ mô-đun dùng `\RequirePackage{...}` phẳng để `l3build` vận hành độc lập mà không phụ thuộc đường dẫn tương đối `src/`.

### 1.1. Sơ đồ DAG Kiến trúc Phân tầng
```mermaid
flowchart TD
  L0["L0: fastcalc-kernel.sty (+ fastcalc-kernel.lua)"]
  L1P["L1: fastcalc-parser.sty"]
  L1S["L1: fastcalc-store.sty"]
  L2["L2: symbolic / evaluator / series-core"]
  L3["L3: solver / domain / integrator / shapes"]
  L4["L4: 12 fastcalc-analysis-*.sty"]
  L5["L5: exporter / exporter-batch2 / exporter-batch3"]
  L6A["L6: fastcalc-api.sty -> fastcalc-user.sty -> fastcalc.sty"]
  DRV["drivers/: tikz (+ themes, viewport) / tkztab / projection / json"]

  L0 --> L1P --> L1S --> L2 --> L3 --> L4 --> L5 --> L6A --> DRV
```

### 1.2. Bảng Phân rã Tệp Mã nguồn
| Tầng | Tệp (`src/` & `drivers/`) | Số dòng | Vai trò cốt lõi |
|---|---|---:|---|
| **L0** | `src/fastcalc-kernel.sty`, `src/fastcalc-kernel.lua` | 342 + 30 | Số học hữu tỉ `Rat` `{p}{q}`, số thực mở rộng, bảng dung sai, cầu `l3fp`/Lua |
| **L1** | `src/fastcalc-parser.sty`, `src/fastcalc-store.sty` | 750 + 608 | Bộ phân tích biểu thức (`AST`), kho đăng ký đối tượng, bộ nhớ đệm lười & xóa phụ thuộc ngược |
| **L2** | `src/fastcalc-symbolic.sty`, `src/fastcalc-evaluator.sty`, `src/fastcalc-series-core.sty` | 1,408 + 355 + 464 | Đạo hàm hình thức, định giá `AST`, số học chuỗi lũy thừa cắt cụt (Taylor) |
| **L3** | `src/fastcalc-solver.sty`, `src/fastcalc-domain.sty`, `src/fastcalc-integrator.sty`, `src/fastcalc-shapes.sty` | 777 + 650 + 242 + 464 | Bộ giải nghiệm, tập xác định/tiệm cận/giới hạn, tích phân số, `spline`/`polyline`/`accumulation` |
| **L4** | `src/fastcalc-analysis-*.sty` (12 tệp: `variation`, `tangent`, `parametric`, `linear`, `optimum`, `measure`, `transform`, `paramcond`, `kinematics`, `series`, `numerics`, `conic`) | 4,067 | Các phân hệ phân tích chuyên biệt không chứa từ vựng hiển thị (`TikZ`/màu/đơn vị) |
| **L5** | `src/fastcalc-exporter.sty`, `src/fastcalc-exporter-batch2.sty`, `src/fastcalc-exporter-batch3.sty` | 1,914 + 391 + 424 | Đóng gói kết quả thành Payload `schema_version = 2` và bộ truy cập/kiểm tra payload |
| **L6** | `src/fastcalc-api.sty`, `src/fastcalc-user.sty`, `src/fastcalc.sty` | 1,044 + 536 + 8 | API `expl3` công khai qua `l3keys` (`fastcalc-api`), lớp bọc LaTeX2e (`fastcalc-user`), entry-point `fastcalc.sty` |
| **Drivers** | `drivers/fastcalc-tikz-driver.sty`, `drivers/fastcalc-themes.code.tex`, `drivers/fastcalc-viewport.code.tex`, `drivers/fastcalc-tkztab-driver.sty`, `drivers/fastcalc-projection-driver.sty`, `drivers/fastcalc-json-driver.sty` | 928 + 242 + 544 + 301 + 333 + 155 | Chuyển đổi Payload L5 thành `TikZ`, bảng biến thiên `tkz-tab`, phép chiếu 3D và chuỗi/tệp `JSON` |

---

<a id="dev-2-store-lifecycle"></a>

### Hợp đồng Cú pháp & Khóa (`design-016`)

- Mọi `DocumentCommand` công khai dùng chữ ký `{ m O{} }` (đã loại bỏ hoàn toàn argspec `g` và cơ chế peek thủ công).
- `\CalcVal` khai báo bằng `\NewExpandableDocumentCommand { m }`.
- Mọi khóa `l3keys` công khai dùng `kebab-case`.

## 2. Kiến trúc Lưu trữ, Giao dịch & Vòng đời Đối tượng (`store`)

### 2.1. Biến Toàn cục & Quy ước Container
Quản lý trạng thái đặt tại `src/fastcalc-store.sty` (tầng `L1`):
- **Sổ đăng ký & cờ bảo vệ:** `\g__fastcalc_registry_seq` (danh sách tên đối tượng chuẩn hóa chuỗi), `\g__fastcalc_visit_seq` (chống vòng lặp đệ quy vô hạn khi invalidation), `\g__fastcalc_store_status_tl` (`ok`, `parse-error`, `unknown-function`, `unknown-param`, `bad-param-value`, `bad-knots`, `bad-conic`).
- **4 container toàn cục cho mỗi đối tượng `<name>`** (định danh chuẩn hóa bởi `\tl_to_str:n {#1}`):
  - `\g__fastcalc_obj_<name>_prop`: lưu metadata (`kind`, `raw_expr`, `var`, `params_list`, `params_assigned`, `domain_spec`, `ast`, `func_class`).
  - `\g__fastcalc_par_<name>_prop`: ánh xạ `<param> -> Rat {p}{q}`.
  - `\g__fastcalc_cache_<name>_prop`: bộ nhớ đệm lười (lazy cache) của các tầng `L2`–`L4`.
  - `\g__fastcalc_dep_<name>_seq`: danh sách tên đối tượng phụ thuộc vào `<name>` (ví dụ `transform`, `composite`, `accumulation`).

### 2.2. Vòng đời Giao dịch & Xóa Cache Lan truyền
1. **Parse-Before-Commit (`\__fastcalc_store_new:n`):** Khi gọi `\fastcalc_function_new:n`, parser chạy trước trong nhóm cục bộ để dựng `\l__fastcalc_new_ast_tl`. Nếu `\g__fastcalc_perr_bool` bật, giao dịch dừng lại với `store_status = parse-error`, không ghi đè hoặc làm bẩn sổ đăng ký.
2. **Ghi đè & Hủy phụ thuộc ngược (`\__fastcalc_store_register:n` & `\__fastcalc_store_invalidate:n`):** Khi đối tượng `<name>` được định nghĩa lại, cập nhật tham số (`\fastcalc_function_set_params:nn`) hoặc đổi miền (`\__fastcalc_store_set_domain:nn`), store xóa cache của chính `<name>` đồng thời duyệt đệ quy `\g__fastcalc_dep_<name>_seq` (bảo vệ bằng `\g__fastcalc_visit_seq`) để vô hiệu hóa toàn bộ đối tượng dẫn xuất.
3. **Phân loại `kind`:**
   - Có AST biểu thức (`\__fastcalc_store_has_ast:n` = true): `expr`, `transform`, `composite`.
   - Hình học/nội suy/mở rộng: `spline`, `polyline`, `accumulation`, `conic`, `piecewise`, `parametric`, `polar`, `implicit`.

---

<a id="dev-3-expl3-api"></a>
## 3. Giao diện Lập trình `expl3` & Hệ thống Khóa Nội bộ

Tổng cộng có **86** hàm công khai tiền tố `\fastcalc_*` được định nghĩa trong `src/` (`61` hàm) và `drivers/` (`25` hàm). Khi gọi trực tiếp các hàm này, mã nguồn phải nằm trong `\ExplSyntaxOn ... \ExplSyntaxOff`.

### 3.1. Danh mục Hàm `expl3` Công khai theo Phân hệ (`86` hàm)
| Tệp cài đặt | Số hàm | Nhóm hàm `\fastcalc_*` |
|---|---:|---|
| `src/fastcalc-kernel.sty` | 1 | `\fastcalc_set:n` |
| `src/fastcalc-store.sty` | 8 | `\fastcalc_function_new:n`, `\fastcalc_function_set_params:nn`, `\fastcalc_function_delete:n`, `\fastcalc_piecewise_new:nn`, `\fastcalc_piecewise_add_branch:nn`, `\fastcalc_parametric_new:nnnnn`, `\fastcalc_polar_new:nnnn`, `\fastcalc_implicit_new:nn` |
| `src/fastcalc-exporter.sty` | 7 | `\fastcalc_payload_get:NnN`, `\fastcalc_payload_get_fp:NnN`, `\fastcalc_payload_map_records:Nnn`, `\fastcalc_payload_count_records:NnN`, `\fastcalc_record_get:nnN`, `\fastcalc_record_map_records:nnn`, `\fastcalc_payload_validate:N` *(cộng điều kiện `\fastcalc_payload_if_field:Nn(TF)`, `\fastcalc_payload_valid:N(TF)`)* |
| `src/fastcalc-api.sty` | 45 | Khởi tạo (`\fastcalc_transform_new:n`, `composite_new`, `conic_new`, `spline_new`, `polyline_new`, `accumulation_new`, `piecewise_new_kv`, `piecewise_add_branch_kv`, `parametric_new_kv`, `polar_new_kv`, `implicit_new_kv`, `clear_objects_n`), cấu hình (`set_locale`), truy vấn (`query_solutions_at:nnN` + 31 lệnh `\fastcalc_get_*:nN` gồm `variation_table`, `domain`, `asymptotes`, `special_points`, `value_table`, `curve_path`, `parametric_analysis`, `tangents`, `line_relation`, `summary`, `optimum`, `area`, `solid`, `arc_length`, `param_condition`, `kinematics`, `taylor`, `riemann`, `ode`, `conic`, `continuity`, `differentiability`, `limit`, `normal`, `curve_intersections`, `concavity`, `symmetry`, `surface_area`, `ode_rkiv`, `centroid`, `inverse`) |
| `drivers/fastcalc-tikz-driver.sty` | 13 | `\fastcalc_tikz_coordinates:nN`, `curves:Nn`, `region:Nn`, `riemann:Nn`, `ode:Nnn`, `special_points:Nn`, `asymptotes:Nnn`, `tangents:Nnn`, `label_points:Nnn`, `endpoints:Nnn`, `projections:Nnn`, `legend:nn`, `\fastcalc_plot:n` |
| `drivers/fastcalc-viewport.code.tex` | 6 | `\fastcalc_vp_scan_curve:N`, `scan_curve_keep:N`, `scan_special_points:N`, `compute_nice_ticks:nnnNNN`, `x_cm:n`, `y_cm:n` *(cùng `\fastcalc_vp_reset:`, `finalize:`, `draw_axes:`)* |
| `drivers/fastcalc-themes.code.tex` | 2 | `\fastcalc_set_theme:n`, `\fastcalc_define_theme:nn` |
| `drivers/fastcalc-tkztab-driver.sty` | 1 | `\fastcalc_tkztab_build:N` |
| `drivers/fastcalc-projection-driver.sty` | 1 | `\fastcalc_projection_build:Nnn` |
| `drivers/fastcalc-json-driver.sty` | 2 | `\fastcalc_json_encode:NN`, `\fastcalc_json_write:Nn` |

### 3.2. Các Không gian Tên Khóa `l3keys` (22 module)
- **Tùy chọn gói (`\usepackage[...]{fastcalc}`):** Không có (`fastcalc.sty` không gọi `\ProcessOptions`).
- **Module lõi (`src/`):**
  - `fastcalc`: `backend = l3fp | lua` (mặc định `l3fp`, cờ `\g__fastcalc_lua_bool`), `locale = vi | en`.
  - `fastcalc / function`: `name`, `expr`, `var` (`x`), `params`, `domain`.
  - `fastcalc / get`: 40+ khóa cho nhóm `\fastcalc_get_*:nN` (`func`, alias `first`, `second`, `with`, `range` / `domain_crop` / `on`, `rhs`, `through`, `x_list`, `at`, `slope`, `from`, `to`, `step`, `samples`, `adaptive`, `with_concavity`, `y_clip`, `x0`, `y0`, `steps`, `n`, `order`, `radius`, `field`, `upper`, `lower`, `outer`, `inner`, `axis`, `method`, `sections`, `surface`, `closed`, `param`, `condition`, `direction`, `count`, `relation`, `shape`, `value`). Mỗi lần gọi `\fastcalc_get_*:nN` đều reset toàn bộ khóa về mặc định trước khi nạp đầu vào.
  - `fastcalc / newobj`: `name`, `of`, `op` (`abs_y` | `abs_x`), `outer`, `inner`.
  - `fastcalc / shape`: `name`, `knots`, `vertices`, `of`, `x0`, `y0`.
  - `fastcalc / conic`: `name`, `type` (`ellipse` | `hyperbola` | `parabola`), `a`, `b`, `p`, `center`, `axis`.
  - `fastcalc / paramcond`: kênh chuyển tiếp nội bộ nhận `direction`, `on`, `count`, `relation`, `shape`, `value`.
  - Mở rộng & định dạng (`src/fastcalc-api.sty`, `fastcalc-user.sty`): `fastcalc / pw`, `fastcalc / pw_branch`, `fastcalc / fmt`, `fastcalc / exptbl`, `fastcalc / w2`, `fastcalc / wiii`, `fastcalc / wiv`.
- **Module trình bày (`drivers/`):** `fastcalc / viewport`, `fastcalc / plot`, `fastcalc / theme_def`, `fastcalc / tikz`, `fastcalc / tkz_sign`, `fastcalc / solid3d`, `fastcalc / surface`, `fastcalc / subplots`.

---

<a id="dev-4-contracts"></a>
## 4. Hợp đồng Truy xuất L5 & Giao tiếp Driver (`Backend ↔ Drivers`)

### 4.1. Cấu trúc Payload (`schema_version = 2`)
Mọi lệnh `\fastcalc_get_*:nN <kv> <prop>` xây dựng dữ liệu trong bộ đệm dùng chung `\g__fastcalc_wk_prop` qua chuỗi nội bộ `\__fastcalc_wk_new:n` → `\__fastcalc_wk_set:nn` / `\__fastcalc_wk_add:n` → `\__fastcalc_wk_done:N <prop>`:
- **Trường vô hướng:** Lưu token list (`status`, `schema`, `schema_version`, `length_val`, `*_display`). Giá trị số là chuỗi `l3fp` hoặc `+infinity`/`-infinity`/`undefined`.
- **Trường danh sách:** Lưu chuỗi các nhóm `{ key1 = {val1}, key2 = {val2}, ... }` đọc tuần tự bằng `\fastcalc_payload_map_records:Nnn` + `\fastcalc_record_get:nnN` (và danh sách lồng bằng `\fastcalc_record_map_records:nnn`).
- **Quy tắc Guard & Trạng thái:** Khi Guard thất bại (`missing-func`, `wrong-kind`, `degenerate-range`, `unassigned-param`, `too-many-params`, `periodic-needs-range`), `\g__fastcalc_api_status_tl` lưu mã lỗi và biến `<prop>` của người gọi bị xóa sạch (riêng `get_tangents` thiếu `at`/`slope`/`through` chỉ phát `missing-key` mà không tự xóa `<prop>` cũ — người gọi nên chủ động `\prop_clear:N` trước).
- **Lớp L6 (`fastcalc-user.sty`):** Quản lý payload qua các property list toàn cục `\g__fastcalc_user_payload_<id>_prop` (chỉ đặt tên theo `[A-Za-z0-9_-]`), chuẩn hóa khóa có `_` / `\_` / active `_` và khai triển một lần macro tên biến.

### 4.2. Hợp đồng Giao tiếp `Backend ↔ Drivers`
| Driver | Giao thức nhận Payload & Trạng thái đầu ra | Quy tắc an toàn / Giới hạn |
|---|---|---|
| `fastcalc-tikz-driver.sty` + `viewport` + `themes` | Đọc `curve_path`, `region`, `riemann`, `ode`, `special_points`, `asymptotes`, `tangent`, `pw_junctions`. Ánh xạ qua `\__fastcalc_tk_mapx:n` / `_mapy:n` (`\fastcalc_vp_x_cm:n` khi viewport bật hoặc `\fp_to_decimal:n` khi tắt). | Ép thập phân thường tránh ký hiệu khoa học; dùng thuật toán **Liang-Barsky** cắt tiệm cận/tiếp tuyến và **Heckbert (1990)** sinh nice ticks; nội suy biên `y_clip` bằng `\__fastcalc_ex_clip_cross:nnn`. |
| `fastcalc-tkztab-driver.sty` | Đọc `variation_table` qua `\fastcalc_tkztab_build:N`, ghi 3 token list công khai `\g_fastcalc_tkz_x_tl`, `\g_fastcalc_tkz_line_tl`, `\g_fastcalc_tkz_var_tl`. | Không triển khai phân tầng cao độ (`Export.HeightLevels`); nút `continuity = infinite` chuyển thành `<L>D<R>/left/right`. |
| `fastcalc-projection-driver.sty` | Đọc `solid` qua `\fastcalc_projection_build:Nnn`, xuất 2 sequence công khai `\g_fastcalc_proj_ellipse_seq` (`{vai trò}{điểm}`) và `\g_fastcalc_proj_outline_seq` (`{upper\|lower}{điểm}`). | Mỗi elip cố định 36 điểm; đường bao là xấp xỉ theo lát cắt kinh tuyến (trống với `shell`/`section`). |
| `fastcalc-json-driver.sty` | Đọc mọi payload `<prop>`, mã hóa bằng `\fastcalc_json_encode:NN` thành token catcode 12 hoặc ghi tệp bằng `\fastcalc_json_write:Nn`. | Số & boolean giữ trần; chuỗi TeX thoát `\` và `"`; nhóm `{...}` thành mảng JSON; rỗng thành `[]`. |

---

<a id="dev-5-diagnostics"></a>
## 5. Hệ thống Chẩn đoán (`l3msg`), Tương thích & Mở rộng

### 5.1. Danh mục `l3msg` (Module `fastcalc`)
- **Mã lõi (17 mã):** `parse-error`, `unknown-function`, `not-a-function`, `unknown-param`, `bad-param-value`, `missing-key`, `bad-range`, `wrong-kind`, `degenerate-range`, `unassigned-param`, `too-many-params`, `periodic-needs-range`, `bad-op`, `bad-knots`, `bad-conic`, `not-converged` *(warning)*, `lua-unavailable` *(warning)*.
- **Mã lớp `fastcalc-user.sty` (4 mã):** `user-bad-id`, `user-unknown-payload`, `user-bad-target`, `user-no-field`.
- Toàn bộ mã đều dùng chung module `fastcalc` nên có thể điều hướng bằng `\msg_redirect_module:nnn { fastcalc } { error } { warning | none }`.

### 5.2. Hợp đồng Cô lập Lõi, Khả năng Tương thích & Giới hạn Nội tại
| Hạng mục | Quy định kỹ thuật |
|---|---|
| **Cấm từ vựng hiển thị trong `src/`** | Bộ lint `scripts/lint-src.lua` cấm `draw/tikz/pgf/colour/units` và không khai báo `\newcounter`, `\newlength`, `\definecolor`, `\AddToHook` trong `src/`. |
| **Biến nội bộ vs công khai** | Cấm code bên ngoài gọi `\__fastcalc_*`, `\l__fastcalc_*`, `\g__fastcalc_*`, `\c__fastcalc_*`, `\q__fastcalc_*`. Biến đọc trạng thái tham khảo: `\g__fastcalc_api_status_tl`, `\g__fastcalc_ex_status_tl`, `\g__fastcalc_store_status_tl`; biến đầu ra driver công khai: `\g_fastcalc_tkz_*`, `\g_fastcalc_proj_*`. |
| **Giới hạn số học** | Số hữu tỉ `Rat {p}{q}` dùng số nguyên TeX (`< 2^31`, ảnh hưởng độ chính xác Taylor bậc `> 12`); cửa sổ giải số mặc định `[-50, 50]`; nghiệm vô tỉ tốn khoảng `0.5–0.7s`/hàm. |
| **Backend `lua`** | Khi đặt `backend=lua` trên LuaTeX, `fastcalc-kernel.lua` cần nằm trong `TEXINPUTS`/`LUAINPUTS`. Trên pdfTeX/XeTeX tự động lùi về `l3fp` với cảnh báo `lua-unavailable`. |

---

<a id="dev-6-coverage"></a>
## 6. Bảng Xác nhận Độ phủ & Quy trình Kiểm chứng (`QA`)

### 6.1. Bảng Xác nhận Độ phủ
| Thành phần | Thống kê thực tế trong mã nguồn | Tài liệu tham chiếu | Độ phủ |
|---|---|---|---|
| **Tệp mã nguồn** | `29` tệp `src/` (`L0`–`L6`) + `6` tệp `drivers/` | Mục 1 tài liệu này | ✅ 100% |
| **Hàm `expl3` (`\fastcalc_*`)** | `86` hàm (`61` ở `src/` + `25` ở `drivers/`) | Mục 3 & 4 tài liệu này | ✅ 100% |
| **Lệnh công khai LaTeX2e** | `107` lệnh chuẩn `\Calc*` (`qa/check_api.py`, `naming OK`) | [fastcalc-user-api.md](./fastcalc-user-api.md) | ✅ 100% |
| **Không gian tên `l3keys` & `l3msg`** | `22` module `l3keys` + `22` mã `l3msg` (`18` lõi + `4` user) | Mục 3 & 5 tài liệu này | ✅ 100% |

### 6.2. Quy trình Kiểm chứng Bắt buộc (`QA` & `Gate`)
```powershell
# 1. Kiểm tra cấu trúc 3 tệp api/, liên kết nội bộ và độ phủ 107/107 lệnh công khai & quy ước đặt tên (`design-013`):
python qa/check_api.py

# 2. Kiểm tra DAG nạp phẳng và tách biệt lõi (scripts/lint-src.lua):
python qa/lint_dag.py

# 3. Cổng kiểm tra tổng hợp trước phát hành:
python gate/check.py

# 4. Kiểm thử hồi quy l3build và biên dịch đa engine (khi sửa mã nguồn/test/ví dụ):
l3build check
python qa/qa.py
```

### Kiến trúc Driver L1 & Cầu nối `.cls` (`design-015`)
- **Entry-point L1:** Hỗ trợ options `draw`, `nodraw` (mặc định), `table`, `all` với guard chống nạp trùng.
- **Theme Registry & `class-sync`:** Cung cấp `\CalcTheme` (local), `\CalcTheme*` (global), `\CalcDefineTheme{<tên>}[<base>]{<keys>}` với chuẩn hóa `_` → `-` (catcode-safe qua `l3str`), fallback `\providecolor{tc*}`, và hook `begindocument` kiểm tra `\tcClassThemeActive`.
