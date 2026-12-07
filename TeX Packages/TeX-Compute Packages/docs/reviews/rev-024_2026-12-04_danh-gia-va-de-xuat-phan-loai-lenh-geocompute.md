# Đánh giá Hệ thống Lệnh `GeoCompute` (`fastgeo`) & Đề xuất Phân loại Khoa học

> **Mã tài liệu:** `rev-024` · **Ngày:** `2026-12-04`  
> **Đối tượng đánh giá:** Toàn bộ `150` lệnh công khai `\Geo*` của `GeoCompute` (`src/fastgeo.sty`, `drivers/fastgeo-draw.sty`, `api/fastgeo-user-api.md`) và hiển thị phân nhóm trên `TeXAtlas` ([geoCompute.ts](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/TeXAtlas/src/data/libraries/geoCompute.ts))

---

## 1. Đánh giá Hiện trạng Hệ thống Lệnh `GeoCompute`

Sau các đợt chuẩn hóa (`design-013`, `015`, `016`, xóa alias `\GeoExportTikZ` và xóa nhánh positional cũ), `GeoCompute` đã đạt `150/150` lệnh chuẩn `\Geo*`, chạy ổn định `25/25` test `l3build` trên 3 engine và `150/150` PASS trên `TeXAtlas`. Tuy nhiên, khi rà soát **cách phân nhóm và danh mục lệnh hiện tại**, có **4 bất cập lớn** làm giảm tính khoa học và gây khó tra cứu:

### 1.1. Phân nhóm trên `TeXAtlas` bị lệch và gắn số đếm tĩnh lỗi thời
- **Nhãn nhóm chứa số đếm tĩnh sai thực tế:** Các tên nhóm trong `fastgeo-user-api.md` ghi cứng `(26 mục)`, `(10 mục)`, `(11 mục)`, `(5 mục)` nhưng số lệnh thực tế hiển thị trên `TeXAtlas` bị lệch (`Vẽ Hình & Hệ thống Theme (26 mục)` chỉ có `22`; `Bộ giải Đa năng... (10 mục)` chỉ có `4`).
- **Lệnh bị rơi vào nhóm fallback rời rạc:**
  - `\GeoDistanceVal` bị tách riêng thành 1 nhóm lẻ **`"Lệnh Tính toán & Xử lý"` (`1` lệnh)** thay vì đứng cùng nhóm Đo lường (`\GeoPolygonArea`, `\GeoPower`, `\GeoTangentLength`).
  - `9` lệnh `geodraw-*` (`\GeoViewport`, `\GeoGrid`, `\GeoDrawLocus`, `\GeoDrawPlane`, `\GeoDrawSphere`, `\GeoDrawSolid`, `\GeoMarkEqual`, `\GeoMarkParallel`, `\GeoMarkLength`) bị đẩy vào nhóm fallback `"Driver Trình bày & Vẽ (TikZ / Bảng)"`, tách rời khỏi `22` lệnh vẽ khác ở `"Vẽ Hình & Hệ thống Theme"`.
  - `\GeoClipVal` và `\GeoAutoClip` (thuộc nhóm Vẽ hình/Viewport) bị đặt nhầm vào nhóm `"Truy xuất Số học, Tính toán & Xuất TikZ"`.

### 1.2. Trùng lặp & Chồng chéo giữa các lệnh (`Command Redundancy`)
Trong `150` lệnh hiện tại có nhiều cặp/bộ lệnh trùng chức năng do kế thừa qua nhiều phiên bản (`v2.0` → `v2.4`):
- **Cặp đồng nghĩa gần như 100%:**
  - `\GeoHarmonicConjugate` vs `\GeoHarmonicPoint`
  - `\GeoHomothetyCenter` vs `\GeoHomotheticCenter`
  - `\GeoSpiralCenter` vs `\GeoSimilarityCenter`
  - `\GeoPointReflection` vs `\GeoReflection` vs `\GeoPointReflect` (`3` lệnh cho phép đối xứng)
- **Chồng chéo giữa `fastgeo.sty` cũ và `fastgeo-draw.sty` mới:**
  - `\GeoMarkEqualSegments` vs `\GeoMarkEqual`
  - `\GeoAutoLabel` vs `\GeoDrawLabel`
  - `\GeoAutoClip` vs `\GeoViewport`
  - `\GeoActivatePrintStyles` *(deprecated)* vs `\GeoTheme{exam}`
- **Quá nhiều lệnh đọc/tính số (`7` lệnh):** `\GeoVal`, `\GeoValP`, `\GeoValStrict`, `\GeoValCheck`, `\GeoGet`, `\GeoCalc`, `\GeoNum`.

### 1.3. Trộn lẫn cấp độ THPT cơ bản với Olympiad chuyên sâu
Nhóm `"Dựng hình Cổ điển & Hình học Tam giác Olympiad"` (`30` lệnh) xếp chung các lệnh phổ thông (`\GeoMidpoint`, `\GeoOrthocenter`, `\GeoCircumcenterFromPoints`, `\GeoAngleBisector`) với các định lý chuyên sâu (`\GeoDrozFarnyLine`, `\GeoOrthopole`, `\GeoSchifflerPoint`, `\GeoExMixtilinearCircle`, `\GeoHaggeCircle`, `\GeoTerquemCircle`). Người mới học phải lướt qua cả nhóm dài 30 lệnh mới tìm được lệnh dựng trung điểm hay trực tâm.

### 1.4. Nhóm `"Vẽ Hình & Hệ thống Theme"` trộn 3 tầng khác nhau
Lệnh vẽ hình 2D/3D (`\GeoDraw*`), lệnh đánh dấu (`\GeoMark*`), lệnh xuất tọa độ (`\GeoExportCoords`), và lệnh cấu hình theme (`\GeoTheme`, `\GeoDefineTheme`) đang nằm chung một nhóm.

---

## 2. Đề xuất Phân loại Mới: Khoa học, Dễ hiểu, Dễ sử dụng (10 Nhóm Chuyên đề · 150 Lệnh)

Đề xuất sắp xếp toàn bộ `150` lệnh theo **luồng dựng hình & giải toán tự nhiên** (*Thiết lập → Khai báo đối tượng cơ bản → Dựng hình THPT → Hình học nâng cao/Olympiad → Biến hình/Xạ ảnh → Giải/Đo lường → Truy xuất số → Kiểm chứng logic → Vẽ hình 2D/3D → Theme & Chú giải*):

| STT | Tên Nhóm Đề xuất | Số lệnh | Danh sách lệnh cụ thể | Vai trò |
|---:|---|---:|---|---|
| **1** | **Cấu hình, Phiên bản & Phạm vi** | **10** | `\GeoVersion`, `\GeoVersionDate`, `\GeoRequireVersion`, `\GeoSetup`, `\GeoSetupPush`, `\GeoSetupPop`, `\GeoSetSeed`, `\GeoClearWorkspace`, `\GeoScopeBegin`, `\GeoScopeEnd` | Thiết lập dung sai/chính sách lỗi và cô lập biến theo nhóm. |
| **2** | **Khởi tạo Đối tượng Cơ bản** | **14** | `\GeoPoint`, `\GeoLine`, `\GeoVector`, `\GeoTriangle`, `\GeoCircle`, `\GeoArc`, `\GeoSector`, `\GeoConic`, `\GeoEllipse`, `\GeoHyperbola`, `\GeoParabola`, `\GeoPlane`, `\GeoSphere`, `\GeoRealize` | Khai báo điểm, đường, tam giác, đường tròn, conic, mặt phẳng và mặt cầu 3D. |
| **3** | **Dựng hình Cơ bản & Tam giác THPT** | **9** | `\GeoMidpoint`, `\GeoPerpendicularLineFromPoints`, `\GeoCircumcenterFromPoints`, `\GeoOrthocenter`, `\GeoAngleBisector`, `\GeoAngleBisectorEx`, `\GeoIncenterAndContacts`, `\GeoPointReflect`, `\GeoDivideSegment` | Các phép dựng phổ thông dùng thường xuyên trong SGK và đề thi THPT. |
| **4** | **Hình học Tam giác & Olympiad** | **22** | `\GeoPointBarycentric`, `\GeoPointTrilinear`, `\GeoToBarycentric`, `\GeoGergonnePoint`, `\GeoNagelPoint`, `\GeoLemoineAxis`, `\GeoNewtonLine`, `\GeoDrozFarnyLine`, `\GeoOrthopole`, `\GeoMiquelPoint`, `\GeoSchifflerPoint`, `\GeoSimsonLine`, `\GeoSteinerLine`, `\GeoDesarguesAxis`, `\GeoPascalLine`, `\GeoPappusLine`, `\GeoMongeLine`, `\GeoExMixtilinearCircle`, `\GeoHaggeCircle`, `\GeoTerquemCircle`, `\GeoTerquemPoint`, `\GeoTerquemPoints` | Điểm/đường/đường tròn đặc biệt trong hình học Olympiad (IMO/VMO/TST). |
| **5** | **Phép Biến hình & Xạ ảnh** | **16** | `\GeoTranslation`, `\GeoRotation`, `\GeoHomothety`, `\GeoReflection`, `\GeoPointReflection`, `\GeoGlideReflection`, `\GeoSpiral`, `\GeoInversion`, `\GeoHomothetyCenter`, `\GeoHomotheticCenter`, `\GeoSpiralCenter`, `\GeoSimilarityCenter`, `\GeoHarmonicConjugate`, `\GeoHarmonicPoint`, `\GeoPolarLine`, `\GeoPolePoint` | Tịnh tiến, quay, vị tự, đối xứng, nghịch đảo, cực–đối cực và liên hợp điều hòa. |
| **6** | **Bộ giải, Đo lường & Quét Tham số** | **8** | `\GeoSolve`, `\GeoDistanceVal`, `\GeoPolygonArea`, `\GeoPower`, `\GeoTangentLength`, `\GeoOptimize`, `\GeoLocusPlot`, `\GeoSweep` | Tìm giao điểm/tiếp tuyến/khoảng cách, tính diện tích/phương tích, tối ưu và quỹ tích. |
| **7** | **Truy xuất Giá trị & Tính toán (`Val`·`Print`)** | **9** | `\GeoVal`, `\GeoValP`, `\GeoValStrict`, `\GeoValCheck`, `\GeoGet`, `\GeoPrint`, `\GeoCalc`, `\GeoNum`, `\GeoTypeOf` | Đọc tọa độ/thuộc tính, tính biểu thức `l3fp` và in kết quả vào bài giải. |
| **8** | **Điều kiện Logic & Kiểm chứng Định lý** | **25** | **Kiểm tra (`11`):** `\GeoIfDefined`, `\GeoIfType`, `\GeoIfClipActive`, `\GeoIfInside`, `\GeoIfThemesOn`, `\GeoIfCollinear`, `\GeoIfConcyclic`, `\GeoIfConcurrent`, `\GeoIfParallel`, `\GeoIfPerpendicular`, `\GeoIfTangent`<br>**Khẳng định (`14`):** `\GeoAssertCollinear`, `\GeoAssertConcyclic`, `\GeoAssertConcurrent`, `\GeoAssertOrthogonal`, `\GeoAssertTangent`, `\GeoAssertParallel`, `\GeoAssertMidpoint`, `\GeoAssertEqualDistances`, `\GeoAssertBisector`, `\GeoAssertSupplementary`, `\GeoAssertPower`, `\GeoAssertEqualPower`, `\GeoAssertBetween`, `\GeoAssertInside` | Rẽ nhánh điều kiện hình học và tự động kiểm chứng giả thiết/định lý. |
| **9** | **Vẽ Hình 2D/3D, Khung nhìn & Ký hiệu** | **29** | **Vẽ (`15`):** `\GeoDraw`, `\GeoDrawPoint`, `\GeoDrawSegment`, `\GeoDrawLine`, `\GeoDrawRay`, `\GeoDrawVector`, `\GeoDrawCircle`, `\GeoDrawArc`, `\GeoDrawSector`, `\GeoDrawPolygon`, `\GeoDrawConic`, `\GeoDrawLocus`, `\GeoDrawPlane`, `\GeoDrawSphere`, `\GeoDrawSolid`<br>**Nhãn & Ký hiệu (`8`):** `\GeoDrawLabel`, `\GeoAutoLabel`, `\GeoMarkRightAngle`, `\GeoMarkAngle`, `\GeoMarkEqual`, `\GeoMarkEqualSegments`, `\GeoMarkParallel`, `\GeoMarkLength`<br>**Khung nhìn & Xuất (`6`):** `\GeoViewport`, `\GeoGrid`, `\GeoAutoClip`, `\GeoClipVal`, `\GeoExportCoords`, `\GeoActivateLayers` | Toàn bộ hệ thống dựng hình TikZ 2D/3D, lưới trục, nhãn tự tránh đè và ký hiệu chuẩn SGK. |
| **10** | **Hệ thống Theme, Chú giải & Mã nguồn** | **8** | `\GeoTheme`, `\GeoDefineTheme`, `\GeoThemeStyle`, `\GeoActivatePrintStyles`, `\GeoPrintLegend`, `\GeoLegendBox`, `\GeoCodeRule`, `\GeoVerbatimSetup` | Quản lý 4+1 theme chuẩn, hộp chú giải và trình bày mã LaTeX minh họa. |

**Tổng cộng:** $10 + 14 + 9 + 22 + 16 + 8 + 9 + 25 + 29 + 8 = 150$ lệnh (**100%** lệnh công khai).

---

## 3. Đề xuất Cải tiến Tính dễ sử dụng (Usability & Lộ trình Tinh gọn)

### 3.1. Phân tầng "8 Lệnh Vàng" cho Người mới (`Quick Start`)
- Chỉ cần nhớ **8 lệnh** để dựng và vẽ hầu hết bài toán hình học phẳng:
  `\GeoPoint`, `\GeoLine`, `\GeoCircle`, `\GeoSolve`, `\GeoViewport`, `\GeoDraw`, `\GeoDrawLabel`, `\GeoTheme`.

### 3.2. Định hướng Tinh gọn ở các phiên bản tới (`v2.5.0`)
1. **Gom các cặp lệnh đồng nghĩa** (chọn 1 tên chính thức, đánh dấu hoặc loại bỏ tên trùng):
   - Giữ `\GeoHarmonicConjugate`, `\GeoHomothetyCenter`, `\GeoSimilarityCenter`, `\GeoReflection`.
   - Giữ `\GeoMarkEqual` (driver mới) thay cho `\GeoMarkEqualSegments`, `\GeoDrawLabel` thay cho `\GeoAutoLabel`, `\GeoViewport` thay cho `\GeoAutoClip`.
2. **Áp dụng ngay bảng phân loại 10 nhóm lên `TeXAtlas`:**
   - Thêm `GEO_COMPUTE_TAXONOMY` vào [sync-compute-libraries.mjs](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/TeXAtlas/scripts/sync-compute-libraries.mjs) (tương tự `FUNC_COMPUTE_TAXONOMY` đã làm cho `FuncCompute`), loại bỏ số đếm `(N mục)` lỗi thời khỏi tiêu đề nhóm và gom đúng `\GeoDistanceVal` + `9` lệnh `geodraw-*` vào đúng nhóm chuyên đề.
