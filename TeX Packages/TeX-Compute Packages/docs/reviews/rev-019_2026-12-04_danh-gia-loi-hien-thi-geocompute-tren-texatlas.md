# Báo cáo Kiểm toán Lỗi Hiển thị `GeoCompute` (`fastgeo`) trên `TeXAtlas`

> **Mã tài liệu:** `rev-019` · **Ngày:** `2026-12-04`  
> **Đối tượng kiểm toán:** `GeoCompute` (`src/fastgeo.sty`, `drivers/fastgeo-draw.sty`, `api/fastgeo-user-api.md`) & tích hợp trên `TeXAtlas`  
> **Công cụ kiểm chứng:** `node TeXAtlas/scripts/verify-renders.mjs geo-compute` (biên dịch thực tế qua `/api/compile-latex` với `pdflatex` + `pdfcrop` + `pdftoppm`)

---

## 1. Tóm tắt Điều hành (Executive Summary)

Kết quả chạy kiểm thử biên dịch thực tế toàn bộ **150 lệnh công khai** của `GeoCompute` đang hiển thị trên `TeXAtlas` ghi nhận:

| Chỉ số | Số lượng | Tỉ lệ |
|---|---:|---:|
| Tổng số lệnh công khai trên `TeXAtlas` | **150** | 100.0% |
| Hiển thị ảnh thành công (`ok_img`) | **106** | 70.7% |
| Biên dịch thành công nhưng 0 trang (`ok_empty`) | **7** | 4.7% |
| **Biên dịch thất bại (`failed`)** | **37** | **24.7%** |

Ngoài **37 lệnh lỗi biên dịch**, trong **7 lệnh `ok_empty`** có **1 lệnh tính toán trả giá trị (`\GeoDistanceVal`)** bị rỗng do sinh ví dụ fallback giả thay vì in kết quả số.

---

## 2. Phân loại Chi tiết Các Lỗi Hiển thị

### 2.1. Bảng phân nhóm 37 lệnh lỗi biên dịch (`failed`)

| Nhóm | Số lệnh | Danh sách lệnh | Lỗi LaTeX thực tế | Nguyên nhân gốc |
|---|---:|---|---|---|
| **A. Lệnh `src/` bị sinh stub `{<id/arg>}`** | 12 | `\GeoNewtonLine`, `\GeoDesarguesAxis`, `\GeoPascalLine`, `\GeoMongeLine`, `\GeoHomothetyCenter`, `\GeoSpiralCenter`, `\GeoSimilarityCenter`, `\GeoTranslation`, `\GeoHomothety`, `\GeoGlideReflection`, `\GeoInversion`, `\GeoPolygonArea` | `The key 'fastgeo/.../<id/arg>' is unknown` hoặc `Emergency stop` | Khối `**Ví dụ**` trong `fastgeo-user-api.md` dài `> 700` ký tự nên bị `sync-compute-libraries.mjs` bỏ qua; sinh stub chứa literal `<id/arg>`. |
| **B. Lệnh Assert bị sinh stub trần** | 5 | `\GeoAssertCollinear`, `\GeoAssertConcyclic`, `\GeoAssertConcurrent`, `\GeoAssertOrthogonal`, `\GeoAssertTangent` | `! Emergency stop.` | Khối `**Ví dụ**` trong `fastgeo-user-api.md` dài `> 700` ký tự nên bị bỏ qua; sinh stub trần `\GeoAssert*` nuốt `\end{document}` làm đối số. |
| **C. Lệnh `drivers/` (`geodraw-*`) bị sinh stub trần** | 17 | `\GeoDrawSegment`, `\GeoDrawRay`, `\GeoDrawVector`, `\GeoDrawCircle`, `\GeoDrawArc`, `\GeoDrawSector`, `\GeoDrawPolygon`, `\GeoDrawConic`, `\GeoViewport`, `\GeoGrid`, `\GeoDrawLocus`, `\GeoDrawPlane`, `\GeoDrawSphere`, `\GeoDrawSolid`, `\GeoMarkEqual`, `\GeoMarkParallel`, `\GeoMarkLength` | `Argument of \end has an extra }`, `Emergency stop`, `Undefined control sequence \draw` (ngoài `tikzpicture`), `Missing \endcsname` | Chưa có khối `**Ví dụ**` `latex` chạy độc lập trong `fastgeo-user-api.md` (nhóm 8 lệnh `geodraw-*` Mục 6.3 chỉ có 1 dòng bảng; `\GeoMarkEqual` chưa được tài liệu hóa). |
| **D. Ví dụ gọi lệnh ma `\GeoDrawStraight`** | 3 | `\GeoDrawPoint`, `\GeoDrawLabel`, `\GeoDraw` | `! Undefined control sequence. <recently read> \GeoDrawStraight` | Ví dụ chung trong `fastgeo-user-api.md` (dòng 7365) gọi `\GeoDrawStraight[auxiliary]{L}`, nhưng lệnh này **không tồn tại** trong `src/` hay `drivers/` (đã thay bằng `\GeoDrawLine`). |

### 2.2. Kiểm tra 7 lệnh `ok_empty`

Trong 7 lệnh trả về PDF 0 trang (`ok_empty`), có:
- **3 lệnh ngữ cảnh/cấu hình thuần túy** (hợp lệ khi 0 trang hoặc có thể bổ sung dòng minh họa): `\GeoClearWorkspace` (và các lệnh ngữ cảnh/theme không xuất chữ).
- **3 lệnh Theme bị sinh fallback stub `{<id/arg>}`:** `\GeoThemeStyle`, `\GeoDefineTheme`, `\GeoTheme` — chạy không lỗi nhưng không vẽ hình minh họa theme.
- **1 lệnh tính toán bị sinh fallback stub hỏng:** `\GeoDistanceVal` (`\GeoDistanceVal{<id/arg>}{<arg2>}`) — không ra giá trị khoảng cách.

---

## 3. Phân tích Nguyên nhân Gốc rễ

### 3.1. Bộ trích xuất MWE của `TeXAtlas` bỏ qua ví dụ dài (`> 700` ký tự) và thiếu MWE Registry cho `GeoCompute`
- Trong [sync-compute-libraries.mjs](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/TeXAtlas/scripts/sync-compute-libraries.mjs#L276-L277), bộ trích xuất tự động đặt ngưỡng:
  ```js
  if (rawBlock.length > 700) continue;
  ```
- Trong [fastgeo-user-api.md](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/GeoCompute/api/fastgeo-user-api.md), các khối `**Ví dụ**` của nhóm đường thẳng nâng cao (`\GeoNewtonLine` ở dòng 3465), phép biến hình (`\GeoTranslation`, `\GeoHomothety`, `\GeoGlideReflection`, `\GeoInversion`, ...), đa giác (`\GeoPolygonArea`), và bộ 5 lệnh `\GeoAssert*` (dòng 6224) là các tệp demo dài gộp nhiều lệnh (`1,200–2,500` ký tự), nên bị `sync-compute-libraries.mjs` bỏ qua hoàn toàn.
- Khi không tìm thấy ví dụ hợp lệ và chưa có `TeXAtlas/scripts/mwe-registry/geoCompute.mjs`, `sync-compute-libraries.mjs` tự sinh chuỗi fallback `% Vi du su dung \Geo...` kèm literal `<id/arg>` hoặc không có đối số `{...}` / môi trường `tikzpicture`, gây ra **34/37 lỗi biên dịch** và **4/7 lệnh rỗng**.

### 3.2. Lệnh ma `\GeoDrawStraight` trong `fastgeo-user-api.md`
- Kiểm tra toàn bộ mã nguồn `GeoCompute/src/` và `GeoCompute/drivers/` xác nhận **`\GeoDrawStraight` không tồn tại** ở bất kỳ tệp `.sty` hay `.code.tex` nào.
- Trong bộ định tuyến đa hình [geodraw-dispatch.code.tex](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/GeoCompute/drivers/geodraw-dispatch.code.tex#L22-L23), cả `line2d` và `line3d` đều được điều phối sang `\GeoDrawLine`:
  ```latex
  { line2d } { \GeoDrawLine [#1] {##1} }
  { line3d } { \GeoDrawLine [#1] {##1} }
  ```
- Tuy nhiên, [fastgeo-user-api.md](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/GeoCompute/api/fastgeo-user-api.md#L7365) vẫn giữ `\GeoDrawStraight[auxiliary]{L}` trong ví dụ `geofigure` dùng chung cho `\GeoDraw`, `\GeoDrawPoint`, `\GeoDrawLabel`, làm cả 3 lệnh này thất bại với lỗi `Undefined control sequence \GeoDrawStraight`.

### 3.3. Thiếu đặc tả & ví dụ chạy độc lập cho `17` lệnh `geodraw-*` và `\GeoDistanceVal` trong `fastgeo-user-api.md`
- Nhóm các lệnh `geodraw-2d` (`\GeoDrawSegment`, `\GeoDrawRay`, `\GeoDrawVector`, `\GeoDrawCircle`, `\GeoDrawArc`, `\GeoDrawSector`, `\GeoDrawPolygon`, `\GeoDrawConic`) chỉ có cú pháp 1 dòng gạch đầu dòng mà không có khối ```` ```latex ```` ví dụ riêng.
- Nhóm 8 lệnh `geodraw-*` bổ sung ở Mục 6.3 (`\GeoViewport`, `\GeoGrid`, `\GeoDrawLocus`, `\GeoDrawPlane`, `\GeoDrawSphere`, `\GeoDrawSolid`, `\GeoMarkParallel`, `\GeoMarkLength`) mới chỉ có 1 hàng trong bảng tổng hợp, chưa có ví dụ minh họa.
- Riêng `\GeoMarkEqual` (định nghĩa tại [geodraw-marks.code.tex](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/GeoCompute/drivers/geodraw-marks.code.tex#L238)) chưa có mục tài liệu nào trong `fastgeo-user-api.md`.

---

## 4. Đề xuất Giải pháp Xử lý Triệt để

### Giải pháp 1: Xây dựng MWE Registry chuẩn cho `GeoCompute` trên `TeXAtlas` (`TeXAtlas/scripts/mwe-registry/geoCompute.mjs`)
- Tạo tệp `TeXAtlas/scripts/mwe-registry/geoCompute.mjs` chứa các MWE **ngắn gọn, tự chứa, chạy độc lập** cho toàn bộ `38` lệnh đang bị fallback stub + `3` lệnh bị ảnh hưởng bởi `\GeoDrawStraight` + các lệnh `ok_empty` (`\GeoDistanceVal`, `\GeoTheme`, `\GeoDefineTheme`, `\GeoThemeStyle`).
- Tích hợp `GEO_COMPUTE_MWES` vào `TeXAtlas/scripts/sync-compute-libraries.mjs` (cùng cơ chế với `FUNC_COMPUTE_MWES`) để ghi đè hoàn toàn các fallback stub khi đồng bộ `geoCompute.ts`.

### Giải pháp 2: Chuẩn hóa tài liệu `GeoCompute/api/fastgeo-user-api.md` (Single Source of Truth)
1. **Loại bỏ / cập nhật lệnh ma `\GeoDrawStraight`:** Thay toàn bộ `\GeoDrawStraight` bằng `\GeoDrawLine` trong [fastgeo-user-api.md](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/GeoCompute/api/fastgeo-user-api.md) (hoặc bổ sung định nghĩa `\GeoDrawStraight` trong `geodraw-2d.code.tex` nếu giữ API cũ — khuyến nghị dùng chuẩn `\GeoDrawLine` như `geodraw-dispatch.code.tex` để tránh trùng lặp).
2. **Bổ sung đặc tả cho `\GeoMarkEqual` và ví dụ ngắn (`<= 700` ký tự) cho các lệnh `geodraw-*` & `\GeoDistanceVal`:** Đảm bảo mọi lệnh trong `fastgeo-draw.sty` đều có mục mô tả và khối ```` ```latex ```` chạy độc lập.
3. **Tách hoặc rút gọn các ví dụ quá dài (`> 700` ký tự)** của nhóm `\GeoNewtonLine`, `\GeoAssert*`, `\GeoTranslation`..`\GeoInversion`, `\GeoPolygonArea` để chính tài liệu `api/` cũng có thể trích xuất MWE trực tiếp.

### Giải pháp 3: Kiểm chứng tự động đạt `150/150` PASS
- Sau khi triển khai Giải pháp 1 + 2:
  1. Chạy `python GeoCompute/gate/check.py` → `exit 0`.
  2. Chạy `node TeXAtlas/scripts/sync-compute-libraries.mjs`.
  3. Chạy `node TeXAtlas/scripts/verify-renders.mjs geo-compute` và xác nhận `failed=0`, `ok_empty` chỉ còn các lệnh cấu hình/ngữ cảnh thuần túy (hoặc 0 nếu mọi lệnh đều in/vẽ minh họa).
  4. Chạy `npm run lint --prefix TeXAtlas` và `npm run build --prefix TeXAtlas`.
