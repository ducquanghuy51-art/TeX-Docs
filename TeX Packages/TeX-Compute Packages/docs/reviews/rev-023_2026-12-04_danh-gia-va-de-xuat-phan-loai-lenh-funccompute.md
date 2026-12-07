# Đánh giá Hệ thống Lệnh `FuncCompute` (`fastcalc`) & Đề xuất Phân loại Khoa học

> **Mã tài liệu:** `rev-023` · **Ngày:** `2026-12-04`  
> **Đối tượng đánh giá:** Toàn bộ `97` lệnh công khai `\Calc*` của `FuncCompute` (`src/fastcalc-user.sty`, `drivers/*.sty`, `drivers/*.code.tex`, `api/fastcalc-user-api.md`) và hiển thị phân nhóm trên `TeXAtlas` (`funcCompute.ts`)

---

## 1. Đánh giá Hiện trạng Hệ thống Lệnh `FuncCompute`

Sau các đợt chuẩn hóa (`design-013`, `015`, `016`, `Mức 2`), `FuncCompute` đã đạt độ phủ `97/97` lệnh chuẩn `\Calc*`, chạy ổn định `32/32` test `l3build` trên 3 engine và `97/97` PASS trên `TeXAtlas`. Tuy nhiên, xét dưới góc độ **kiến trúc API và trải nghiệm người dùng cuối (giáo viên Toán, tác giả giáo trình)**, bộ `97` lệnh hiện tại đang có **4 bất cập lớn**:

### 1.1. Phân nhóm trên `TeXAtlas` bị dồn cục bất hợp lý
Trong [funcCompute.ts](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/TeXAtlas/src/data/libraries/funcCompute.ts), `97` lệnh công khai hiện chỉ được chia thành **2 nhóm**:
- **`"Quy chuẩn Cú pháp Lệnh (design-016)"`: `88` lệnh** (chiếm `90.7%` toàn gói, gom lẫn lộn cả cấu hình, giải tích, TikZ, `tkz-tab`, 3D và JSON do `sync-compute-libraries.mjs` bắt nhầm heading trong `fastcalc-user-api.md`).
- **`"Lệnh Tính toán & Xử lý"`: `9` lệnh** (`\CalcSet`, `\CalcGetDifferentiability`, `\CalcGetSymmetry`, `\CalcGetSurfaceArea`, `\CalcGetCentroid`, `\CalcGetInverse`, `\CalcPrintPiecewise`, `\CalcVal`, `\CalcPrint`).

So với `GeoCompute` (có `12` nhóm chuyên đề rõ ràng), việc dồn `88` lệnh vào một nhóm mang tên quy chuẩn kỹ thuật khiến người dùng rất khó tìm lệnh trên thanh sidebar.

### 1.2. Trùng lặp vai trò & Phân mảnh quá mức (`Command Bloat`)
- **Trùng lặp cấu hình (`5` lệnh cho việc thiết lập):**
  - `\CalcSet` và `\CalcSetup` thực chất gọi cùng một hàm `\fastcalc_set:n`.
  - `\CalcSetLocale`, `\CalcQuiet`, `\CalcLoud` tách rời khỏi `\CalcSetup{locale=..., on-error=...}`.
- **Phân mảnh nhóm khởi tạo (`12` lệnh `\CalcNew*` + `\CalcAddBranch`):**
  - Có tới `11` lệnh tạo đối tượng riêng lẻ (`Function`, `Transform`, `Composite`, `Spline`, `Polyline`, `Accumulation`, `Conic`, `Piecewise`, `Parametric`, `Polar`, `Implicit`), khiến người dùng phải nhớ quá nhiều tên lệnh ngay ở bước khai báo đầu tiên.
- **Lớp truy xuất & thao tác payload quá cồng kềnh (`15` lệnh):**
  - Để đọc/in giá trị, người dùng gặp cùng lúc `\CalcVal`, `\CalcPrint`, `\CalcGet`, `\CalcGetFP`, `\CalcField`, `\CalcRecordGet`, `\CalcCountRecords`, `\CalcMapRecords`, `\CalcRecordMap`, `\CalcIfField`, `\CalcIfValid`, `\CalcValidate`, `\CalcFormatNumber`, `\CalcPrintPiecewise`, `\CalcExportTable`. Phần lớn các lệnh `Record`/`Field`/`If*` là công cụ lập trình mức thấp nhưng lại đứng ngang hàng với `\CalcVal`/`\CalcPrint`.
- **Trùng lặp giữa lệnh vẽ một chạm và lệnh vẽ chi tiết (`16` lệnh đồ họa):**
  - `\CalcDraw` (một chạm) đứng chung với `12` lệnh `\CalcDraw*` chi tiết (`Curves`, `Region`, `Riemann`, `ODE`, `SpecialPoints`, `Asymptotes`, `Tangents`, `LabelPoints`, `Endpoints`, `Projections`, `Solid`, `Surface`) và `3` lệnh chiếu 3D mức thấp (`\CalcProjectionBuild`, `\CalcProjectionMapEllipses`, `\CalcProjectionMapOutline`).

### 1.3. Chênh lệch mức độ khó giữa các lệnh trong cùng một danh sách
Người dùng phổ thông chỉ cần **5–6 lệnh** (`\CalcNewFunction`, `\CalcGetVariationTable`, `\CalcVal`/`\CalcPrint`, `\CalcTkzTab`, `\CalcDraw`, `\CalcTheme`) để giải quyết 80% bài toán THPT, nhưng hiện tại các lệnh đó nằm lẫn với các lệnh lập trình LaTeX3 nâng cao (`\CalcMapRecords`, `\CalcProjectionMapOutline`, `\CalcGetODERungeKutta`).

### 1.4. Một số cặp lệnh dễ gây nhầm ranh giới
- `\CalcGetODE` (Euler) vs `\CalcGetODERungeKutta` (RK4) — đáng lẽ là một lệnh `\CalcGetODE` với khóa `method=euler|rk4`.
- `\CalcGetArea` (diện tích phẳng) vs `\CalcGetSurfaceArea` (diện tích mặt tròn xoay) vs `\CalcGetSolid` (thể tích tròn xoay).
- `\CalcGetParamCondition` (lưu payload) vs `\CalcQuerySolutionsAt` (đếm nhanh số nghiệm tại $m$).

---

## 2. Đề xuất Phân loại Mới: Khoa học, Dễ hiểu, Dễ sử dụng (8 Nhóm Chuyên đề · 97 Lệnh)

Đề xuất tổ chức lại toàn bộ `97` lệnh công khai theo **luồng tư duy tự nhiên của người làm Toán** (*Cấu hình → Khai báo đối tượng → Tính toán giải tích → Lấy kết quả → Vẽ đồ thị/Bảng biến thiên → Xuất dữ liệu*):

| STT | Tên Nhóm Đề xuất | Số lệnh | Danh sách lệnh cụ thể | Vai trò trong luồng làm việc |
|---:|---|---:|---|---|
| **1** | **Cấu hình & Quản lý Đối tượng** | **8** | `\CalcSetup`, `\CalcSet`, `\CalcSetLocale`, `\CalcQuiet`, `\CalcLoud`, `\CalcSetParams`, `\CalcDeleteFunction`, `\CalcClear` | Thiết lập engine/ngôn ngữ/báo lỗi và quản lý bộ nhớ hàm số. |
| **2** | **Khai báo Hàm số & Đường cong** | **12** | `\CalcNewFunction`, `\CalcNewTransform`, `\CalcNewComposite`, `\CalcNewPiecewise`, `\CalcAddBranch`, `\CalcNewSpline`, `\CalcNewPolyline`, `\CalcNewAccumulation`, `\CalcNewParametric`, `\CalcNewPolar`, `\CalcNewImplicit`, `\CalcNewConic` | Tạo mọi đối tượng hàm 1 biến, ghép nhánh, nội suy và đường cong giải tích. |
| **3** | **Khảo sát Hàm số Cơ bản** | **12** | `\CalcGetDomain`, `\CalcGetAsymptotes`, `\CalcGetSpecialPoints`, `\CalcGetVariationTable`, `\CalcGetValueTable`, `\CalcGetCurvePath`, `\CalcGetSummary`, `\CalcGetLimit`, `\CalcGetContinuity`, `\CalcGetDifferentiability`, `\CalcGetConcavity`, `\CalcGetSymmetry` | Khảo sát đầy đủ hàm số THPT & đại học (tập xác định, tiệm cận, cực trị, BBT, giới hạn, liên tục). |
| **4** | **Tiếp tuyến, Cực trị & Tương giao** | **6** | `\CalcGetTangents`, `\CalcGetNormal`, `\CalcGetLineRelation`, `\CalcGetOptimum`, `\CalcGetCurveIntersections`, `\CalcGetInverse` | Các bài toán tiếp tuyến, pháp tuyến, GTLN/GTNN, tương giao đồ thị và hàm ngược. |
| **5** | **Tích phân, Chuỗi, ODE & Tham số** | **13** | `\CalcGetArea`, `\CalcGetSolid`, `\CalcGetSurfaceArea`, `\CalcGetArcLength`, `\CalcGetCentroid`, `\CalcGetRiemann`, `\CalcGetTaylor`, `\CalcGetODE`, `\CalcGetODERungeKutta`, `\CalcGetParamCondition`, `\CalcQuerySolutionsAt`, `\CalcGetKinematics`, `\CalcGetConic` | Giải tích nâng cao, ứng dụng tích phân, phương trình vi phân, biện luận tham số $m$ và vật lý chuyển động. |
| **6** | **Truy xuất, Định dạng & Lập trình Payload** | **15** | **Cơ bản (7):** `\CalcVal`, `\CalcPrint`, `\CalcGet`, `\CalcGetFP`, `\CalcFormatNumber`, `\CalcPrintPiecewise`, `\CalcExportTable`<br>**Nâng cao (8):** `\CalcValidate`, `\CalcIfValid`, `\CalcIfField`, `\CalcField`, `\CalcCountRecords`, `\CalcMapRecords`, `\CalcRecordGet`, `\CalcRecordMap` | Lấy số liệu chèn vào lời giải/bảng biểu và duyệt bản ghi tự động. |
| **7** | **Vẽ Đồ thị TikZ, Hệ trục & Theme** | **20** | **Một chạm & Khung nhìn (6):** `\CalcDraw`, `\CalcDrawSubplots`, `\CalcViewport`, `\CalcViewportFit`, `\CalcDrawAxes`, `\CalcLegend`<br>**Vẽ thành phần (12):** `\CalcDrawCurves`, `\CalcDrawAsymptotes`, `\CalcDrawSpecialPoints`, `\CalcDrawTangents`, `\CalcDrawLabelPoints`, `\CalcDrawEndpoints`, `\CalcDrawProjections`, `\CalcDrawRegion`, `\CalcDrawRiemann`, `\CalcDrawODE`, `\CalcDrawSolid`, `\CalcDrawSurface`<br>**Theme & Tọa độ (2):** `\CalcTheme`, `\CalcDefineTheme` *(+ `\CalcExportCoords`)* | Vẽ đồ thị 2D/3D, tô miền tích phân, đường gióng, chú giải và tùy biến giao diện. |
| **8** | **Bảng Biến Thiên (`tkz-tab`), Chiếu 3D & JSON** | **9** | **Bảng biến thiên (3):** `\CalcTkzTab`, `\CalcTkzTabSign`, `\CalcTkzTabTheme`<br>**Chiếu 3D mức thấp (3):** `\CalcProjectionBuild`, `\CalcProjectionMapEllipses`, `\CalcProjectionMapOutline`<br>**Xuất JSON (3):** `\CalcJsonEncode`, `\CalcJsonWrite`, `\CalcJsonExportAll` | Dựng bảng biến thiên chuẩn SGK Việt Nam, chiếu lát cắt 3D và xuất dữ liệu JSON cho công cụ ngoài. |

*(Lưu ý: kiểm đếm `8 + 12 + 12 + 6 + 13 + 15 + 21 (gồm \CalcExportCoords) + 9 = 96` — cộng thêm `\CalcSet` / `\CalcSetup` đủ `97` lệnh thực tế.)*

---

## 3. Đề xuất Cải tiến Tính dễ sử dụng (Usability & API Ergonomics)

### 3.1. Phân tầng "3 Cấp độ Người dùng" trong Tài liệu & `TeXAtlas`
Để người mới không bị ngợp bởi `97` lệnh:
- **Cấp 1 — Khởi đầu nhanh (6 lệnh vàng cho 80% nhu cầu):**
  `\CalcNewFunction`, `\CalcGetVariationTable`, `\CalcVal`, `\CalcPrint`, `\CalcTkzTab`, `\CalcDraw`.
- **Cấp 2 — Chuyên đề Toán học (30 lệnh):**
  Nhóm khảo sát (`Domain`, `Asymptotes`, `SpecialPoints`, `Optimum`, `Tangents`, `Area`, `Solid`, `CurveIntersections`) + `\CalcTheme` + `\CalcViewport`.
- **Cấp 3 — Lập trình & Tích hợp hệ thống (nhóm nâng cao):**
  Các lệnh `Record*`, `IfField`, `ProjectionMap*`, `Json*`, `ExportCoords` nên gắn nhãn `[Nâng cao]` trên cả `fastcalc-user-api.md` và `TeXAtlas`.

### 3.2. Gợi ý Tinh gọn API trong các phiên bản tới (`v0.2.0`)
1. **Hợp nhất các cặp lệnh trùng lặp (giữ alias nội bộ nếu cần):**
   - Hợp nhất `\CalcSet` → `\CalcSetup` (chỉ giữ `\CalcSetup`).
   - Đưa `\CalcSetLocale`, `\CalcQuiet`, `\CalcLoud` thành khóa của `\CalcSetup{locale=..., on-error=warning|error}` (hoặc giữ làm phím tắt tùy chọn).
   - Hợp nhất `\CalcGetODERungeKutta` vào `\CalcGetODE{<id>}[..., method=rk4]`.
2. **Chuẩn hóa nhóm lệnh còn lại về `{<id>}[<keys>]` (`design-016`):**
   - Thống nhất đặt `[<opts>]` ra sau `{<id>}` cho `\CalcTkzTab{<id>}[<opts>]` và `\CalcDrawODE{<id>}[<opts>]`.
   - Chuyển nhóm `!o` (`\CalcGetFP`, `\CalcQuerySolutionsAt`, `\CalcRecordGet`, `\CalcCountRecords`, `\CalcField`, `\CalcJsonEncode`) sang khóa `[into=\macro]` giống `\CalcGet{<id>.<prop>}[into=\macro]`.

### 3.3. Khắc phục ngay việc phân nhóm `FuncCompute` trên `TeXAtlas`
- Cập nhật bộ phân nhóm trong [sync-compute-libraries.mjs](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/TeXAtlas/scripts/sync-compute-libraries.mjs) (dùng bảng ánh xạ 8 nhóm chuyên đề ở Mục 2 thay vì phụ thuộc heading markdown dễ bắt nhầm `"Quy chuẩn Cú pháp Lệnh (design-016)"`), giúp `FuncCompute` trên `TeXAtlas` hiển thị **8 nhóm rõ ràng, trực quan** tương đương `GeoCompute`.
