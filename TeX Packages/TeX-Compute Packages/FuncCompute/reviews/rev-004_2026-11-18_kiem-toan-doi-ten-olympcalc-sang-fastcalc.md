# Báo cáo 004 — Kiểm Toán Tác Động Đổi Tên Gói `olympCalc` sang `fastCalc` (`rev-004`)

- **Mã tài liệu:** `rev-004`
- **Tên tệp lưu trữ:** `reviews/rev-004_2026-11-18_kiem-toan-doi-ten-olympcalc-sang-fastcalc.md`
- **Ngày thực hiện:** 2026-11-18
- **Chế độ thực thi:** 100% Read-Only Audit (không sửa, đổi tên, di chuyển hay xóa bất kỳ tệp nguồn/cấu hình nào)
- **Phạm vi quét:** Toàn bộ cây thư mục `FuncCompute` (loại trừ `.git/` và các tệp nhị phân/tạm biên dịch `.pdf`, `.aux`, `.log`, `.synctex.gz`, `.png`, `.toc`, `.out`, `.fdb_latexmk`, `.fls`)

---

## Bảng Thống Kê Tổng Quan (Executive Summary)

| Hạng mục kiểm toán | Mã nguồn gốc (Non-`build/`) | Thư mục sinh tự động (`build/`) | Tổng toàn kho |
| :--- | :---: | :---: | :---: |
| **Tổng số tệp văn bản đã quét** | 122 | 183 | 305 |
| **Tổng số tệp bị ảnh hưởng (chứa `olympcalc`, không phân biệt hoa/thường)** | **87** | 153 | 240 |
| **Số tệp cần đổi tên (tên tệp chứa `olympcalc`)** | **40** | 173 *(tạo lại khi build)* | 213 |
| **Số thư mục cần đổi tên** | **0** | 9 *(trong `build/tds/`)* | 9 |
| **Tổng số dòng khớp (`olympcalc` / `OlympCalc` / `OLYMPCALC`)** | **10.906** | 27.033 | 37.939 |
| **Tổng số lần xuất hiện (occurrences)** | **15.363** | 39.533 | 54.896 |

### Phân bố theo biến thể chữ hoa/thường (trong 122 tệp gốc Non-`build/`):
- `olympcalc` (lowercase): **14.701** lần
- `OlympCalc` (PascalCase — lệnh người dùng & tên thương hiệu): **661** lần (trên 11 tệp)
- `OLYMPCALC` (UPPERCASE — nhãn huy hiệu trong ví dụ): **1** lần (`examples/example-001_2026-11-17_olympcalc-calculus-showcase.tex:78`)
- `olympCalc` (camelCase): **0** lần

> **Lưu ý kiến trúc quan trọng:** Thư mục `build/` chứa cây TDS dựng sẵn (`build/tds/`) và gói nén `build/olympcalc.tds.zip` được sinh tự động bởi `scripts/release.lua` và `l3build`. Khi thực thi đổi tên ở bước sau, **chỉ sửa/đổi tên 87 tệp trong cây gốc**, sau đó xóa `build/` và chạy lại `l3build` + `scripts/release.lua` để tái sinh toàn bộ `build/` sạch sẽ.

---

## 1. Thống kê Tệp tin & Thư mục Cần Đổi tên (Filesystem Rename Inventory)

### 1.1. Trong cây mã nguồn gốc (40 tệp, 0 thư mục)

| Nhóm | Đường dẫn hiện tại | Tên mới đề xuất |
| :--- | :--- | :--- |
| **L0 (Kernel)** | `src/olympcalc-kernel.sty` | `src/fastcalc-kernel.sty` |
| **L0 (Lua)** | `src/olympcalc-kernel.lua` | `src/fastcalc-kernel.lua` |
| **L1 (Core)** | `src/olympcalc-parser.sty` | `src/fastcalc-parser.sty` |
| **L1 (Core)** | `src/olympcalc-store.sty` | `src/fastcalc-store.sty` |
| **L2 (Core)** | `src/olympcalc-symbolic.sty` | `src/fastcalc-symbolic.sty` |
| **L2 (Core)** | `src/olympcalc-evaluator.sty` | `src/fastcalc-evaluator.sty` |
| **L2 (Core)** | `src/olympcalc-series-core.sty` | `src/fastcalc-series-core.sty` |
| **L3 (Core)** | `src/olympcalc-solver.sty` | `src/fastcalc-solver.sty` |
| **L3 (Core)** | `src/olympcalc-domain.sty` | `src/fastcalc-domain.sty` |
| **L3 (Core)** | `src/olympcalc-integrator.sty` | `src/fastcalc-integrator.sty` |
| **L3 (Core)** | `src/olympcalc-shapes.sty` | `src/fastcalc-shapes.sty` |
| **L4 (Analysis)** | `src/olympcalc-analysis-variation.sty` | `src/fastcalc-analysis-variation.sty` |
| **L4 (Analysis)** | `src/olympcalc-analysis-tangent.sty` | `src/fastcalc-analysis-tangent.sty` |
| **L4 (Analysis)** | `src/olympcalc-analysis-linear.sty` | `src/fastcalc-analysis-linear.sty` |
| **L4 (Analysis)** | `src/olympcalc-analysis-parametric.sty` | `src/fastcalc-analysis-parametric.sty` |
| **L4 (Analysis)** | `src/olympcalc-analysis-measure.sty` | `src/fastcalc-analysis-measure.sty` |
| **L4 (Analysis)** | `src/olympcalc-analysis-optimum.sty` | `src/fastcalc-analysis-optimum.sty` |
| **L4 (Analysis)** | `src/olympcalc-analysis-transform.sty` | `src/fastcalc-analysis-transform.sty` |
| **L4 (Analysis)** | `src/olympcalc-analysis-paramcond.sty` | `src/fastcalc-analysis-paramcond.sty` |
| **L4 (Analysis)** | `src/olympcalc-analysis-kinematics.sty` | `src/fastcalc-analysis-kinematics.sty` |
| **L4 (Analysis)** | `src/olympcalc-analysis-series.sty` | `src/fastcalc-analysis-series.sty` |
| **L4 (Analysis)** | `src/olympcalc-analysis-conic.sty` | `src/fastcalc-analysis-conic.sty` |
| **L4 (Analysis)** | `src/olympcalc-analysis-numerics.sty` | `src/fastcalc-analysis-numerics.sty` |
| **L5 (Exporter)** | `src/olympcalc-exporter.sty` | `src/fastcalc-exporter.sty` |
| **L5 (Exporter)** | `src/olympcalc-exporter-batch2.sty` | `src/fastcalc-exporter-batch2.sty` |
| **L5 (Exporter)** | `src/olympcalc-exporter-batch3.sty` | `src/fastcalc-exporter-batch3.sty` |
| **L6 (API/Entry)** | `src/olympcalc-api.sty` | `src/fastcalc-api.sty` |
| **L6 (User)** | `src/olympcalc-user.sty` | `src/fastcalc-user.sty` |
| **L6 (Meta)** | `src/olympcalc.sty` | `src/fastcalc.sty` |
| **Drivers** | `drivers/olympcalc-tikz-driver.sty` | `drivers/fastcalc-tikz-driver.sty` |
| **Drivers** | `drivers/olympcalc-tkztab-driver.sty` | `drivers/fastcalc-tkztab-driver.sty` |
| **Drivers** | `drivers/olympcalc-projection-driver.sty` | `drivers/fastcalc-projection-driver.sty` |
| **Drivers** | `drivers/olympcalc-json-driver.sty` | `drivers/fastcalc-json-driver.sty` |
| **Support** | `support/olympcalc-test.sty` | `support/fastcalc-test.sty` |
| **Docs** | `docs/olympcalc-developer-reference.tex` | `docs/fastcalc-developer-reference.tex` |
| **Docs (Gen)** | `docs/olympcalc-generated.tex` | `docs/fastcalc-generated.tex` *(sinh lại bởi `scripts/gen-docs.lua`)* |
| **API Docs** | `api/olympcalc-api-reference.md` | `api/fastcalc-api-reference.md` |
| **Examples** | `examples/example-001_2026-11-17_olympcalc-calculus-showcase.tex` | `examples/example-001_2026-11-17_fastcalc-calculus-showcase.tex` |
| **Plans** | `plans/plan-001_2026-11-17_olympcalc-v2-master-execution-plan.md` | `plans/plan-001_2026-11-17_fastcalc-v2-master-execution-plan.md` *(tài liệu lịch sử — cân nhắc giữ hoặc đổi kèm ghi chú)* |
| **Plans** | `plans/plan-002_2026-11-17_olympcalc-user-wrapper-api.md` | `plans/plan-002_2026-11-17_fastcalc-user-wrapper-api.md` *(tài liệu lịch sử)* |

### 1.2. Thư mục & tệp sinh tự động trong `build/` (9 thư mục, 173 tệp + 1 tệp zip)
- `build/tds/tex/latex/olympcalc/` $\to$ `build/tds/tex/latex/fastcalc/`
- `build/tds/doc/latex/olympcalc/` (và `.../bench/`) $\to$ `build/tds/doc/latex/fastcalc/`
- `build/tds/source/latex/olympcalc/` (và `.../scripts/`, `.../testfiles/`, `.../support/`, `.../design/`, `.../plans/`) $\to$ `build/tds/source/latex/fastcalc/`
- `build/olympcalc.tds.zip` $\to$ `build/fastcalc.tds.zip`

---

## 2. Bản đồ Phụ thuộc & Nạp Tệp (Dependency & Loading Graph)

Tổng cộng có **273 dòng khớp** lệnh nạp gói/tệp chứa `olympcalc` trong cây gốc (không tính `build/`).

### 2.1. Khai báo gói (`\ProvidesExplPackage`) & Nạp nội bộ theo DAG (`\RequirePackage`, `\lua_load_module:n`)

| Tệp nguồn | Số dòng | Đoạn trích ngắn gọn |
| :--- | :--- | :--- |
| `src/olympcalc-kernel.sty` | L5, L320 | `\ProvidesExplPackage{olympcalc-kernel}...`, `\lua_load_module:n { olympcalc-kernel }` |
| `src/olympcalc-parser.sty` | L5–L6 | `\RequirePackage{olympcalc-kernel}`, `\ProvidesExplPackage{olympcalc-parser}...` |
| `src/olympcalc-store.sty` | L5–L7 | `\RequirePackage{olympcalc-kernel}`, `\RequirePackage{olympcalc-parser}`, `\ProvidesExplPackage{olympcalc-store}...` |
| `src/olympcalc-symbolic.sty` | L5–L7 | `\RequirePackage{olympcalc-kernel}`, `\RequirePackage{olympcalc-parser}`, `\ProvidesExplPackage{olympcalc-symbolic}...` |
| `src/olympcalc-evaluator.sty` | L5–L9 | `\RequirePackage{olympcalc-kernel}`, `...-parser`, `...-store`, `...-symbolic`, `\ProvidesExplPackage{olympcalc-evaluator}...` |
| `src/olympcalc-series-core.sty` | L7–L11 | `\RequirePackage{olympcalc-kernel}`, `...-parser`, `...-store`, `...-symbolic`, `\ProvidesExplPackage{olympcalc-series-core}...` |
| `src/olympcalc-solver.sty` | L7–L12 | `\RequirePackage{olympcalc-kernel}`, `...-parser`, `...-store`, `...-symbolic`, `...-evaluator`, `\ProvidesExplPackage{olympcalc-solver}...` |
| `src/olympcalc-domain.sty` | L4–L10 | `\RequirePackage{olympcalc-kernel}`, `...-parser`, `...-store`, `...-symbolic`, `...-evaluator`, `...-solver`, `\ProvidesExplPackage{olympcalc-domain}...` |
| `src/olympcalc-integrator.sty` | L5–L10 | `\RequirePackage{olympcalc-kernel}`, `...-parser`, `...-store`, `...-symbolic`, `...-evaluator`, `\ProvidesExplPackage{olympcalc-integrator}...` |
| `src/olympcalc-shapes.sty` | L5–L11 | `\RequirePackage{olympcalc-kernel}` ... `...-integrator`, `\ProvidesExplPackage{olympcalc-shapes}...` |
| `src/olympcalc-analysis-variation.sty` | L5–L12 | `\RequirePackage{olympcalc-kernel}` ... `...-domain`, `\ProvidesExplPackage{olympcalc-analysis-variation}...` |
| `src/olympcalc-analysis-tangent.sty` | L4–L11 | `\RequirePackage{olympcalc-kernel}` ... `...-domain`, `\ProvidesExplPackage{olympcalc-analysis-tangent}...` |
| `src/olympcalc-analysis-linear.sty` | L4–L11 | `\RequirePackage{olympcalc-kernel}` ... `...-domain`, `\ProvidesExplPackage{olympcalc-analysis-linear}...` |
| `src/olympcalc-analysis-parametric.sty` | L5–L7 | `\RequirePackage{olympcalc-kernel}`, `\RequirePackage{olympcalc-analysis-variation}`, `\ProvidesExplPackage{olympcalc-analysis-parametric}...` |
| `src/olympcalc-analysis-measure.sty` | L5–L12 | `\RequirePackage{olympcalc-kernel}` ... `...-integrator`, `\ProvidesExplPackage{olympcalc-analysis-measure}...` |
| `src/olympcalc-analysis-optimum.sty` | L6–L13 | `\RequirePackage{olympcalc-kernel}` ... `...-domain`, `\ProvidesExplPackage{olympcalc-analysis-optimum}...` |
| `src/olympcalc-analysis-transform.sty` | L5–L11 | `\RequirePackage{olympcalc-kernel}` ... `...-variation`, `\ProvidesExplPackage{olympcalc-analysis-transform}...` |
| `src/olympcalc-analysis-paramcond.sty` | L7–L15 | `\RequirePackage{olympcalc-kernel}` ... `...-optimum`, `\ProvidesExplPackage{olympcalc-analysis-paramcond}...` |
| `src/olympcalc-analysis-kinematics.sty` | L5–L13 | `\RequirePackage{olympcalc-kernel}` ... `...-integrator`, `\ProvidesExplPackage{olympcalc-analysis-kinematics}...` |
| `src/olympcalc-analysis-series.sty` | L4–L10 | `\RequirePackage{olympcalc-kernel}` ... `...-series-core`, `\ProvidesExplPackage{olympcalc-analysis-series}...` |
| `src/olympcalc-analysis-conic.sty` | L4–L7 | `\RequirePackage{olympcalc-kernel}`, `...-parser`, `...-store`, `\ProvidesExplPackage{olympcalc-analysis-conic}...` |
| `src/olympcalc-analysis-numerics.sty` | L5–L11 | `\RequirePackage{olympcalc-kernel}` ... `...-variation`, `\ProvidesExplPackage{olympcalc-analysis-numerics}...` |
| `src/olympcalc-exporter.sty` | L5–L16 | Nạp 11 module L0–L4 + `\ProvidesExplPackage{olympcalc-exporter}...` |
| `src/olympcalc-exporter-batch2.sty` | L4–L10 | `\RequirePackage{olympcalc-exporter}` ... `...-paramcond`, `\ProvidesExplPackage{olympcalc-exporter-batch2}...` |
| `src/olympcalc-exporter-batch3.sty` | L5–L11 | `\RequirePackage{olympcalc-exporter}` ... `...-numerics`, `\ProvidesExplPackage{olympcalc-exporter-batch3}...` |
| `src/olympcalc-api.sty` | L5–L8 | `\RequirePackage{olympcalc-exporter}`, `...-batch2`, `...-batch3`, `\ProvidesExplPackage{olympcalc-api}...` |
| `src/olympcalc-user.sty` | L10–L11 | `\RequirePackage{olympcalc-api}`, `\ProvidesExplPackage{olympcalc-user}...` |
| `src/olympcalc.sty` | L3–L5 | `\RequirePackage{olympcalc-api}`, `\RequirePackage{olympcalc-user}`, `\ProvidesExplPackage{olympcalc}...` |

### 2.2. Nạp ở Drivers, Support, Docs, Examples, Bench & Testfiles

- **Drivers (4 tệp):**
  - `drivers/olympcalc-tikz-driver.sty:3,5`: `\RequirePackage{olympcalc}` & `\ProvidesExplPackage{olympcalc-tikz-driver}...`
  - `drivers/olympcalc-tkztab-driver.sty:4,6`: `\RequirePackage{olympcalc}` & `\ProvidesExplPackage{olympcalc-tkztab-driver}...`
  - `drivers/olympcalc-projection-driver.sty:5-6`: `\RequirePackage{olympcalc}` & `\ProvidesExplPackage{olympcalc-projection-driver}...`
  - `drivers/olympcalc-json-driver.sty:7-8`: `\RequirePackage{olympcalc}` & `\ProvidesExplPackage{olympcalc-json-driver}...`
- **Support (1 tệp):**
  - `support/olympcalc-test.sty:4`: `\ProvidesExplPackage{olympcalc-test}{2026-11-17}{0.1.0}{olympcalc unit-test helpers}`
- **Docs, Examples, Bench (5 tệp):**
  - `docs/olympcalc-developer-reference.tex:38,77`: `\usepackage{olympcalc}` và `\input{olympcalc-generated}`
  - `docs/demo-drivers.tex:2`: `\usepackage{olympcalc,olympcalc-tikz-driver,olympcalc-tkztab-driver,olympcalc-json-driver,olympcalc-projection-driver}`
  - `docs/demo-user-api.tex:3-4`: `\usepackage{olympcalc-tikz-driver}`, `\usepackage{olympcalc-tkztab-driver}` (và `\usepackage{olympcalc}` ở dòng trước)
  - `examples/example-001_2026-11-17_olympcalc-calculus-showcase.tex:36-38`: `\usepackage{olympcalc}`, `\usepackage{olympcalc-tikz-driver}`, `\usepackage{olympcalc-tkztab-driver}`
  - `bench/benchmark50.tex:2`: `\usepackage{olympcalc}`
- **Testfiles (`testfiles/*.lvt`):** Toàn bộ các tệp `.lvt` nạp `olympcalc-test` và các gói `olympcalc-*` tương ứng (nằm trong phần lớn số còn lại của 273 dòng khớp).

---

## 3. Kiểm toán Định danh Nội bộ `expl3` & `pgfkeys` (Namespace & Key Audit)

Kết quả thống kê trên toàn bộ 122 tệp gốc (Non-`build/`):

| Nhóm định danh `expl3` / khóa | Số lần xuất hiện | Ví dụ thực tế (đường dẫn + dòng) |
| :--- | :---: | :--- |
| **Biến cục bộ (`\l__olympcalc_*`)** | **5.681** | `\l__olympcalc_tmpa_fp`, `\l__olympcalc_fn_name_tl` (`src/olympcalc-store.sty`, `src/olympcalc-api.sty`) |
| **Biến toàn cục (`\g__olympcalc_*`)** | **1.555** | `\g__olympcalc_lua_bool` (`src/olympcalc-kernel.sty:296`), `\g__olympcalc_registry_seq` (`src/olympcalc-store.sty`) |
| **Hằng số (`\c__olympcalc_*`)** | **15** | `\c__olympcalc_max_iter_int` (`src/olympcalc-kernel.sty`) |
| **Hàm nội bộ (`\__olympcalc_*`)** | **5.424** | `\__olympcalc_lua_load:` (`src/olympcalc-kernel.sty:317`), `\__olympcalc_ex_scal:nn` (`src/olympcalc-exporter.sty`) |
| **Hàm công khai (`\olympcalc_*`)** | **1.039** | `\olympcalc_set:n` (`src/olympcalc-kernel.sty:313`), `\olympcalc_payload_map_records:Nnn` (`src/olympcalc-exporter.sty`) |
| **Module thông báo `l3msg`** | **57** *(trong `src/`+`drivers/`)* | `\msg_new:nnn { olympcalc }` (21), `\msg_error:nnn { olympcalc }` (30), `\msg_warning:nn { olympcalc }` (4), `\msg_redirect_module:nnn { olympcalc }` (2 — trong `src/olympcalc-user.sty`) |
| **Đường dẫn khóa `l3keys`** | **18** *(dòng lệnh `keys_*`)* | `\keys_define:nn { olympcalc }` (`src/olympcalc-kernel.sty:297`), `{ olympcalc / function }` (`src/olympcalc-store.sty:127`), `{ olympcalc / get }` (`src/olympcalc-api.sty:66`), `{ olympcalc / newobj }` (`:649`), `{ olympcalc / shape }` (`:757`), `{ olympcalc / paramcond }` (`src/olympcalc-analysis-paramcond.sty:375`), `{ olympcalc / conic }` (`src/olympcalc-analysis-conic.sty:13`) |
| **Đường dẫn khóa `pgfkeys`** | **0** | Không sử dụng `pgfkeys`; toàn bộ dùng `l3keys`. |

> **Lưu ý về Lua namespace:** Trong `src/olympcalc-kernel.lua:6,21,22,29` và `src/olympcalc-kernel.sty:324`, bảng Lua toàn cục tên là `olympcalc` (`olympcalc.eval(...)`). Cần đổi đồng bộ sang `fastcalc` (`fastcalc.eval(...)`).

---

## 4. Kiểm toán Lệnh Giao diện Người dùng & Tài liệu (Public Commands & Docs Audit)

### 4.1. Lệnh Giao diện Người dùng (`src/olympcalc-user.sty` & `drivers/`)

Toàn bộ lệnh giao diện người dùng đều mang tiền tố `OlympCalc` (hoặc `olympcalc` cho alias `\olympcalcTkzTab`), **không có lệnh nghiệp vụ độc lập nào kiểu `\Calc...` cần giữ nguyên tiền tố cũ**:

1. **Trong `src/olympcalc-user.sty` (42 lệnh người dùng):**
   - **Định nghĩa qua `\NewDocumentCommand` (6 lệnh):**
     - L277: `\OlympCalcQuerySolutionsAt` $\to$ `\FastCalcQuerySolutionsAt`
     - L288: `\OlympCalcGet` $\to$ `\FastCalcGet`
     - L306: `\OlympCalcGetFP` $\to$ `\FastCalcGetFP`
     - L351: `\OlympCalcCountRecords` $\to$ `\FastCalcCountRecords`
     - L379: `\OlympCalcRecordGet` $\to$ `\FastCalcRecordGet`
     - L408: `\OlympCalcField` $\to$ `\FastCalcField`
   - **Định nghĩa qua `\cs_new_protected:Npn` (36 lệnh):**
     - Khởi tạo & cấu hình (L193–L217, 12 lệnh): `\OlympCalcSet`, `\OlympCalcNewFunction`, `\OlympCalcSetParams`, `\OlympCalcDeleteFunction`, `\OlympCalcNewTransform`, `\OlympCalcNewComposite`, `\OlympCalcNewSpline`, `\OlympCalcNewPolyline`, `\OlympCalcNewAccumulation`, `\OlympCalcNewConic`, `\OlympCalcQuiet`, `\OlympCalcLoud` $\to$ `\FastCalc...`
     - Truy vấn phân tích (L235–L273, 20 lệnh): `\OlympCalcGetVariationTable`, `\OlympCalcGetDomain`, `\OlympCalcGetAsymptotes`, `\OlympCalcGetSpecialPoints`, `\OlympCalcGetValueTable`, `\OlympCalcGetCurvePath`, `\OlympCalcGetParametricAnalysis`, `\OlympCalcGetTangents`, `\OlympCalcGetLineRelation`, `\OlympCalcGetSummary`, `\OlympCalcGetOptimum`, `\OlympCalcGetArea`, `\OlympCalcGetSolid`, `\OlympCalcGetArcLength`, `\OlympCalcGetParamCondition`, `\OlympCalcGetKinematics`, `\OlympCalcGetTaylor`, `\OlympCalcGetRiemann`, `\OlympCalcGetODE`, `\OlympCalcGetConic` $\to$ `\FastCalc...`
     - Tiện ích & kiểm tra (L319–L394, 4 lệnh): `\OlympCalcIfField`, `\OlympCalcValidate`, `\OlympCalcIfValid`, `\OlympCalcMapRecords`, `\OlympCalcRecordMap` $\to$ `\FastCalc...` (tổng 5 lệnh ở nhóm này, cộng 12 + 20 = 37 lệnh `\cs_new_protected:Npn`, tổng cộng 43 lệnh `OlympCalc*` nếu tính cả alias).
2. **Trong `drivers/` (12 lệnh):**
   - `drivers/olympcalc-tikz-driver.sty`: `\OlympCalcTikzCoordinates` (L183, `\NewDocumentCommand`), `\OlympCalcTikzCurves` (L188), `\OlympCalcTikzRegion` (L194), `\OlympCalcTikzRiemann` (L200), `\OlympCalcTikzODE` (L206), `\OlympCalcTikzSpecialPoints` (L212) $\to$ `\FastCalcTikz...`
   - `drivers/olympcalc-tkztab-driver.sty`: `\OlympCalcTkzTab` (L245, `\NewDocumentCommand`) $\to$ `\FastCalcTkzTab`; và alias chữ thường `\olympcalcTkzTab` (L247, `\NewDocumentCommand`) $\to$ `\fastcalcTkzTab`.
   - `drivers/olympcalc-projection-driver.sty`: `\OlympCalcProjectionBuild` (L130), `\OlympCalcProjectionMapEllipses` (L136), `\OlympCalcProjectionMapOutline` (L143) $\to$ `\FastCalcProjection...`
   - `drivers/olympcalc-json-driver.sty`: `\OlympCalcJsonEncode` (L115, `\NewDocumentCommand`), `\OlympCalcJsonWrite` (L126) $\to$ `\FastCalcJson...`
3. **Lệnh cục bộ trong ví dụ (giữ nguyên):**
   - `examples/example-001_2026-11-17_olympcalc-calculus-showcase.tex:121`: `\NewDocumentCommand \key { m }` — lệnh định dạng nội bộ của riêng tài liệu ví dụ, giữ nguyên.

### 4.2. Xuất hiện trong Tài liệu, Ví dụ, Kiểm thử & Scripts tự động hóa
- **Tài liệu & Hướng dẫn:** `README.md`, `api/olympcalc-api-reference.md` (có 57 lần `OlympCalc`), `docs/olympcalc-developer-reference.tex`, `docs/olympcalc-generated.tex`, `docs/demo-drivers.tex`, `docs/demo-user-api.tex` (14 lần `OlympCalc`), `docs/benchmark.md`, `design/design-001_2026-11-17_architecture-blueprint.md`, `design/design-002_2026-11-17_architecture-blueprint-v2.md`, `reviews/rev-002_*.md`, `reviews/rev-003_*.md`, `plans/plan-001_*.md`, `plans/plan-002_*.md`.
- **Ví dụ & Benchmark:** `examples/example-001_2026-11-17_olympcalc-calculus-showcase.tex` (170 lần `OlympCalc`, 1 lần `OLYMPCALC` tại L78), `bench/benchmark50.tex`.
- **Bộ kiểm thử (`testfiles/`):** 37 tệp (34 tệp `.lvt` + 3 tệp chuẩn đầu ra `.tlg`: `test-api-batch1.tlg`, `test-api-batch2.tlg`, `test-api-batch3.tlg`, `test-user-api.tlg` — lưu ý thực tế có 33 `.lvt` + 4 `.tlg` = 37 tệp). **Đặc biệt chú ý:** các tệp `.tlg` lưu log chính xác của TeX; khi đổi tên module thông báo `{ olympcalc }` $\to$ `{ fastcalc }` và tên macro `\olympcalc_...` $\to$ `\fastcalc_...`, các tệp `.tlg` cũng phải được cập nhật (hoặc sinh lại bằng `l3build save`).
- **Cấu hình & Scripts tự động hóa (`.lua`):**
  - `build.lua:1,3,4,15`: `module = "olympcalc"`, `ctanpkg = "olympcalc"`, `checksuppfiles = {"olympcalc-test.sty"}`.
  - `scripts/layers.lua:8-47`: Bảng 40 module `["olympcalc-*"] = <layer>`.
  - `scripts/gen-docs.lua:1,5,12,15,26,44,46,54,56,66`: Các biểu thức `gmatch` cứng chuỗi `olympcalc` để sinh `docs/olympcalc-generated.tex`.
  - `scripts/lint-src.lua:7`: Chuỗi chú thích (và kiểm tra logic đọc từ `layers.lua`).
  - `scripts/release.lua:1,4-6,44-46,51,63,66`: Đường dẫn TDS `tex/latex/olympcalc`, lệnh `pdflatex olympcalc-developer-reference.tex`, và `build/olympcalc.tds.zip`.

---

## 5. Đánh giá Rủi ro & Bảng Ánh xạ Chuyển đổi Chuẩn (Risk Assessment & Migration Matrix)

### 5.1. Cảnh báo Rủi ro Khi Thay thế Hàng loạt
1. **Phân biệt hoa/thường tuyệt đối (`OlympCalc` vs `olympcalc` vs `OLYMPCALC`):**
   - Lệnh người dùng dùng PascalCase `\OlympCalc...` $\to$ `\FastCalc...`, **ngoại trừ** alias `\olympcalcTkzTab` (`drivers/olympcalc-tkztab-driver.sty:247` và `api/olympcalc-api-reference.md:985`) dùng `olympcalcTkzTab` $\to$ `fastcalcTkzTab`. Nếu thay thế không phân biệt hoa/thường (`case-insensitive replace`), mọi `\OlympCalcGet` sẽ biến thành `\fastcalcGet` và làm gãy toàn bộ API người dùng!
   - Dòng 78 của `examples/example-001_...tex` dùng chữ in hoa `OLYMPCALC` trong nhãn huy hiệu (`\def\ocBadge{BACKEND · TÍNH TOÁN DỮ LIỆU (OLYMPCALC)}`) $\to$ đổi thành `FASTCALC`.
2. **Tệp chuẩn đối chiếu `.tlg` (`test-api-batch1..3.tlg`, `test-user-api.tlg`):**
   - Chứa chuỗi log thô của LaTeX3 (kể cả tên gói trong thông báo lỗi `Package olympcalc Error:`). Phải chạy `l3build check` sau khi đổi tên để xác minh và/hoặc `l3build save` cho từng `.tlg` nếu có khác biệt độ dài dòng ngắt (line-wrapping của TeX log ở 79 ký tự khi `olympcalc` dài 9 ký tự $\to$ `fastcalc` dài 8 ký tự!).
3. **Thư mục `build/` và `docs/olympcalc-generated.tex`:**
   - Không chạy replace thủ công vào `build/tds/` hay `build/olympcalc.tds.zip`. Sau khi đổi tên 87 tệp gốc, chạy `lua scripts/gen-docs.lua` để tái sinh `docs/fastcalc-generated.tex`, chạy `l3build check`, rồi chạy `lua scripts/release.lua`.
4. **Tài liệu lịch sử (`design/`, `reviews/`, `plans/`):**
   - `reviews/rev-001..003` và `plans/plan-001..002` ghi lại lịch sử thiết kế/kiểm toán ban đầu dưới tên `olympcalc`. Nên giữ nguyên nội dung lịch sử hoặc chỉ thêm chú thích chuyển tên, tránh sửa sai lệch ngữ cảnh kiểm toán cũ (trừ khi chủ dự án yêu cầu đồng bộ cả tài liệu lịch sử).

### 5.2. Bảng Quy tắc Ánh xạ 1-1 Chuẩn (Migration Mapping Table)

Thứ tự áp dụng **bắt buộc (từ đặc hiệu đến tổng quát, phân biệt chính xác hoa/thường)**:

| Thứ tự | Mẫu gốc (Exact Case) | Mẫu đích (Exact Case) | Phạm vi áp dụng |
| :---: | :--- | :--- | :--- |
| **1** | `olympcalcTkzTab` | `fastcalcTkzTab` | Alias lệnh trong `tkztab-driver.sty`, `api-reference.md` |
| **2** | `OlympCalc` | `FastCalc` | Toàn bộ lệnh `\OlympCalc*` và tên thương hiệu `OlympCalc` |
| **3** | `OLYMPCALC` | `FASTCALC` | Huy hiệu in hoa trong `examples/example-001_*.tex` |
| **4** | `olympcalc` | `fastcalc` | Tên tệp, `\ProvidesExplPackage`, `\RequirePackage`, `\usepackage`, `\lua_load_module:n`, biến/hàm `expl3` (`\l__olympcalc_*`, `\g__olympcalc_*`, `\c__olympcalc_*`, `\__olympcalc_*`, `\olympcalc_*`), `l3keys` (`{ olympcalc / ... }`), `l3msg` (`{ olympcalc }`), bảng Lua `olympcalc`, `build.lua`, `scripts/*.lua` |
