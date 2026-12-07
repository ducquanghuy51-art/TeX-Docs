# Báo cáo Rà soát: Tình trạng Cú pháp Vị trí (Positional) trong `FuncCompute`

> **Mã tài liệu:** `rev-022` · **Ngày:** `2026-12-04`  
> **Đối tượng rà soát:** `FuncCompute` (`src/fastcalc-user.sty`, `drivers/*.sty`, `drivers/fastcalc-themes.code.tex`, `api/fastcalc-user-api.md`)  
> **Tham chiếu quy chuẩn:** `design-016` (`.agents/rules/api-syntax-and-theme-standards.md`)

---

## 1. Tóm tắt Kiểm toán (Executive Summary)

Trên tổng số **97 lệnh công khai `\Calc*`** của `FuncCompute` (`src/` + `drivers/`), dù gói đã xóa xong toàn bộ alias tiền tố cũ (`\FastCalc*`, `\fastcalcTkzTab`) và đạt `97/97` PASS trên `TeXAtlas`, vẫn còn **4 nhóm tồn dư cú pháp vị trí / phi đơn thức** chưa đồng bộ hoàn toàn với chuẩn `design-016` (`\<Cmd>{<id>}[<keys>]`):

| Nhóm tồn dư | Số lệnh | Dạng cú pháp hiện tại | Chuẩn mục tiêu (`design-016`) |
|---|---:|---|---|
| **1. `peek_catcode` thủ công (`\CalcDefineTheme`)** | 1 | `\CalcDefineTheme { m o }` + `\peek_catcode:NTF` | `{ m O{} m }` (cấm peek `{}`/`o` thủ công) |
| **2. Lệnh `Get*` nhận `{<keys>}{<out-id>}` vị trí** | 31 | `\CalcGet* {<keys>}{<out-id>}` (`#1#2` hoặc `{ m m }`) | `\CalcGet* {<out-id>}[<keys>]` (`{ m O{} }`) |
| **3. Lệnh nhận nhiều đối số vị trí / `!o` cũ** | 23 | `#1#2`, `#1#2#3`, `#1#2#3#4`, `{ s m m !o }`, `{ s m !o }` | `{ m O{} }` hoặc `{ s m O{} }` (`into=`) |
| **4. Khởi tạo `New*` & Vẽ `Draw*`/`TkzTab*` đặt `[opts]` trước hoặc nhét `name=`/`func=` vào `{...}`** | 16 | `\CalcNew*{name=..., ...}`, `\CalcTkzTab[opts]{...}`, `\CalcPrint[opts]{...}[opts]` | `{ m O{} }` (`\Calc* {<id>}[<keys>]`) |

> **Lưu ý:** Khác với `GeoCompute` (nơi 8 lệnh dựng cốt lõi từng dùng cú pháp positional đọc nhiều cặp `{A}{B}{C}` và vừa bị xóa ở `Phương án B`), `FuncCompute` dùng **khóa `key=value` bên trong `{...}`** cho hầu hết lệnh tính toán, nhưng **vị trí đặt `<id>` đầu ra và `[<opts>]`** ở nhiều nhóm lệnh vẫn đang ở dạng đối số vị trí `#1#2` hoặc `!o`.

---

## 2. Chi tiết Từng Nhóm Lệnh Còn Cú pháp Vị trí

### 2.1. Vi phạm cứng `design-016`: `peek_catcode` thủ công ở `\CalcDefineTheme` (1 lệnh)
- **Vị trí:** [fastcalc-themes.code.tex](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/FuncCompute/drivers/fastcalc-themes.code.tex#L342-L351)
- **Hiện trạng:**
  ```latex
  \NewDocumentCommand \CalcDefineTheme { m o }
    {
      \IfNoValueTF {#2}
        { \__FastCalcDefineTheme_two:nn {#1} }
        {
          \peek_catcode:NTF \c_group_begin_token
            { \__FastCalcDefineTheme_three:nnn {#1} {#2} }
            { \__FastCalcDefineTheme_two:nn {#1} {#2} }
        }
    }
  ```
- **Vấn đề:** Dùng `{ m o }` kết hợp `\peek_catcode:NTF \c_group_begin_token` để đọc lén nhóm `{<keys>}` thứ 3 — vi phạm trực tiếp quy tắc *"Cấm tuyệt đối: không dùng `{}`/`o` peek thủ công"* của `design-016` (cần đổi về `{ m O{} m }`, tương tự `\GeoDefineTheme` của `GeoCompute`).

### 2.2. Nhóm 31 lệnh truy vấn giải tích `\CalcGet*` đặt `<out-id>` ở đối số vị trí thứ 2
- **Vị trí:** [fastcalc-user.sty](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/FuncCompute/src/fastcalc-user.sty#L223-L440)
- **Hiện trạng:**
  - **20 lệnh** dùng `\cs_new_protected:Npn \CalcGet* #1#2`: `\CalcGetVariationTable`, `\CalcGetDomain`, `\CalcGetAsymptotes`, `\CalcGetSpecialPoints`, `\CalcGetValueTable`, `\CalcGetCurvePath`, `\CalcGetParametricAnalysis`, `\CalcGetTangents`, `\CalcGetLineRelation`, `\CalcGetSummary`, `\CalcGetOptimum`, `\CalcGetArea`, `\CalcGetSolid`, `\CalcGetArcLength`, `\CalcGetParamCondition`, `\CalcGetKinematics`, `\CalcGetTaylor`, `\CalcGetRiemann`, `\CalcGetODE`, `\CalcGetConic`.
  - **11 lệnh** dùng `\NewDocumentCommand \CalcGet* { m m }`: `\CalcGetContinuity`, `\CalcGetDifferentiability`, `\CalcGetLimit`, `\CalcGetNormal`, `\CalcGetCurveIntersections`, `\CalcGetConcavity`, `\CalcGetSymmetry`, `\CalcGetSurfaceArea`, `\CalcGetODERungeKutta`, `\CalcGetCentroid`, `\CalcGetInverse`.
- **Cú pháp hiện tại:** `\CalcGetVariationTable{func=f, range={-2,2}}{vt}` — người dùng truyền `<keys>` vào `{#1}` và `<id>` lưu kết quả vào đối số vị trí `{#2}`, ngược với chuẩn đơn thức `{<id>}[<keys>]`.

### 2.3. Nhóm lệnh dùng nhiều đối số vị trí (`#1#2#3`, `!o`, `{ m m O{} }`)
1. **Nhóm `!o` kiểu cũ (`\CalcQuerySolutionsAt`, `\CalcGetFP`, `\CalcCountRecords`, `\CalcRecordGet` `{ s m m !o }`; `\CalcField`, `\CalcJsonEncode`, `\CalcExportCoords` `{ s m !o }`):**
   - Trong [fastcalc-user.sty](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/FuncCompute/src/fastcalc-user.sty#L277-L380), các lệnh này nhận `2–3` đối số vị trí bắt buộc + `!o` tùy chọn ở cuối (`[\macro]`) thay vì `{id}[into=\macro]` như `\CalcGet{id.prop}[into=\macro]`.
2. **Nhóm `drivers/` dùng `#1#2` hoặc `#1#2#3`:**
   - `\CalcDrawCurves`, `\CalcDrawRegion`, `\CalcDrawRiemann`, `\CalcDrawSpecialPoints` (`#1#2`: `{<id>}{<tikz-opts>}` thay vì `{<id>}[<opts>]`).
   - `\CalcDrawODE` (`#1#2#3`: `{<id>}{<steps>}{<tikz-opts>}` — 3 đối số vị trí).
   - `\CalcProjectionBuild` (`#1#2#3`: `{<solid-id>}{<angle>}{<depth>}` — 3 đối số vị trí).
   - `\CalcJsonWrite` (`#1#2`: `{<id>}{<file>}`).
3. **Nhóm điều khiển luồng & tham số:**
   - `\CalcSetParams` (`#1#2`: `{f}{a=1,b=2}`), `\CalcIfField` (`#1#2#3#4`), `\CalcIfValid` (`#1#2#3`), `\CalcMapRecords` (`#1#2#3`), `\CalcRecordMap` (`#1#2#3`), `\CalcExportTable` (`{ m m O{} }`).

### 2.4. Nhóm Khởi tạo & Vẽ còn giữ `{name=...}` / `[opts]{...}`
- Chỉ mới `\CalcNewFunction` có `{ m O{} }` (`\CalcNewFunction{f}[expr=...]`).
- Các lệnh `\CalcNewTransform`, `\CalcNewComposite`, `\CalcNewSpline`, `\CalcNewPolyline`, `\CalcNewAccumulation`, `\CalcNewConic`, `\CalcNewPiecewise`, `\CalcNewParametric`, `\CalcNewPolar`, `\CalcNewImplicit`, `\CalcAddBranch`, `\CalcDraw` vẫn nhận toàn bộ `name=...` / `func=...` trong 1 cặp ngoặc `{...}`.
- `\CalcTkzTab`, `\CalcTkzTabSign` (`{ O{} m }`) đặt `[<opts>]` trước `{...}`; `\CalcPrint` (`{ O{} m O{} }`) giữ `[<opts>]` đầu để tương thích ngược.

---

## 3. Đánh giá & Đề xuất Lộ trình Xử lý

Do `FuncCompute` hiện đang có **32 tệp kiểm thử hồi quy `l3build`** (pass 100% trên 3 engine) và **97/97 MWE** trên `TeXAtlas` phụ thuộc vào chữ ký `\CalcGet*{<keys>}{<id>}`, nên tách việc chuẩn hóa thành 2 mức:

- **Mức 1 (Ưu tiên cao, ít rủi ro — Sửa ngay vi phạm cứng `design-016`):**
  1. Thay `\CalcDefineTheme { m o }` + `\peek_catcode:NTF` trong `drivers/fastcalc-themes.code.tex` bằng `\NewDocumentCommand \CalcDefineTheme { m O{} m }` (hỗ trợ mặc định `sgk-vietnam` khi `#2` rỗng).
  2. Chuyển 4 lệnh TikZ driver (`\CalcDrawCurves`, `\CalcDrawRegion`, `\CalcDrawRiemann`, `\CalcDrawSpecialPoints`) từ `#1#2` (`{id}{opts}`) sang `{ m O{} }` hoặc giữ hỗ trợ kép `{id}[opts]` để đồng bộ với `\CalcDrawAsymptotes`, `\CalcDrawTangents`.
- **Mức 2 (Chuẩn hóa toàn diện `{id}[keys]` cho `\CalcNew*` & `\CalcGet*` nếu thực hiện đợt refactoring lớn):**
  - Mở rộng `\CalcGet*` hỗ trợ `{ m O{} }` (`\CalcGetVariationTable{vt}[func=f, ...]`) và các lệnh `\CalcNew*` hỗ trợ `{<id>}[<keys>]` giống `\CalcNewFunction`, đi kèm cập nhật đồng loạt `32` tệp `testfiles/*.lvt`, `examples/`, `api/fastcalc-user-api.md` và `mwe-registry/funcCompute.mjs`.
