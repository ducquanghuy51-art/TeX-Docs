# Toàn tập Phép Tính toán, Khảo sát Giải tích và Danh mục Lệnh `FuncCompute` (`fastcalc.sty`)

- **Ngày tạo:** `2026-12-05`
- **Nguồn dữ liệu:** Trích xuất trực tiếp từ mã nguồn `FuncCompute/src/` và `TeXAtlas/src/data/libraries/funcCompute.ts`
- **Quy mô:** **106 lệnh công khai** thuộc **14 nhóm chuyên đề** (trên nền 28 mô-đun `expl3`).

---

## Phần I — Bảng tra nhanh các Phép tính toán Giải tích & Ứng dụng

| Bài toán / Nhu cầu tính toán | Lệnh chuẩn trong `FuncCompute` | Khả năng nổi bật |
| :--- | :--- | :--- |
| **Khai báo hàm số & gán tham số $m$** | `\CalcNewFunction`, `\CalcSetParams` | Hỗ trợ đại số, lượng giác (`sin`, `cos`, `tan`, `cot`), `exp`, `ln`, `log`, `sqrt`, `abs`, hằng $\pi, e$ và tham số $m$ |
| **Hàm hợp, trị tuyệt đối, từng khúc, nội suy** | `\CalcNewComposite`, `\CalcNewTransform`, `\CalcNewPiecewise`, `\CalcAddBranch`, `\CalcNewSpline`, `\CalcNewPolyline` | Tạo $f(u(x))$, $\lvert f(x)\rvert$, $f(\lvert x\rvert)$, hàm nhiều nhánh, nội suy Hermite bậc 3, gấp khúc |
| **Đường cong tham số, cực, ẩn & Conic** | `\CalcNewParametric`, `\CalcNewPolar`, `\CalcNewImplicit`, `\CalcNewConic`, `\CalcGetConic` | $(x(t), y(t))$, $r(\theta)$, $F(x,y)=0$ (Marching Squares), Elip/Hypebol/Parabol (tiêu điểm, tâm sai, đường chuẩn) |
| **Hàm tích phân tích lũy $F(x)=y_0+\int_{x_0}^x g(t)\,dt$** | `\CalcNewAccumulation` | Khảo sát & vẽ trực tiếp nguyên hàm số |
| **Tập xác định, tiệm cận & tâm đối xứng** | `\CalcGetDomain`, `\CalcGetAsymptotes`, `\CalcGetSymmetry`, `\CalcGetConcavity` | Tìm điểm loại trừ, tiệm cận đứng/ngang/xiên, xét chẵn/lẻ, khoảng lồi/lõm ($f''$) |
| **Giới hạn, liên tục & khả vi tại điểm nối** | `\CalcGetLimit`, `\CalcGetContinuity`, `\CalcGetDifferentiability` | Giới hạn tại điểm và $\pm\infty$, phát hiện gián đoạn (nhảy/khử được), đạo hàm trái/phải |
| **Nghiệm, cực trị, điểm uốn, bảng biến thiên & GTLN/GTNN** | `\CalcGetSpecialPoints`, `\CalcGetVariationTable`, `\CalcGetOptimum`, `\CalcGetSummary` | Đạo hàm ký hiệu $f'(x)$, bảng biến thiên 3 hàng (kèm $f''$), GTLN/GTNN trên đoạn đóng hoặc khoảng mở |
| **Tiếp tuyến, pháp tuyến & quan hệ hai đường thẳng** | `\CalcGetTangents`, `\CalcGetNormal`, `\CalcGetLineRelation` | Tiếp tuyến tại điểm, theo hệ số góc, hoặc kẻ từ điểm ngoài; pháp tuyến; song song/cắt/vuông góc |
| **Tương giao hai đồ thị & hàm ngược $f^{-1}$** | `\CalcGetCurveIntersections`, `\CalcGetInverse` | Tìm mọi giao điểm giữa 2 đường cong bất kỳ và dựng quỹ đạo hàm ngược |
| **Biện luận phương trình $f(x)=\alpha m+\beta$ & điều kiện tham số $m$** | `\CalcGetParametricAnalysis`, `\CalcQuerySolutionsAt`, `\CalcGetParamCondition` | Đếm số nghiệm theo $m$; giải điều kiện $m$ cho đơn điệu, cực trị, tiệm cận |
| **Tích phân: diện tích, thể tích tròn xoay, độ dài cung, diện tích mặt & trọng tâm** | `\CalcGetArea`, `\CalcGetSolid`, `\CalcGetArcLength`, `\CalcGetSurfaceArea`, `\CalcGetCentroid` | Diện tích giữa 2 đồ thị; thể tích đĩa, vòng đệm, vỏ trụ & lát cắt; độ dài cung; mặt tròn xoay; trọng tâm phẳng |
| **Tổng Riemann, khai triển Taylor/Maclaurin** | `\CalcGetRiemann`, `\CalcGetTaylor` | Tổng trái/phải/giữa/hình thang kèm độ lệch; đa thức Taylor/Maclaurin bậc $\le 15$ & sai số Lagrange |
| **Giải phương trình vi phân (ODE)** | `\CalcGetODE`, `\CalcGetODERungeKutta` | Phương pháp Euler, Runge-Kutta bậc 4 (RK4) và sinh trường hướng (slope field) |
| **Chuyển động học $s - v - a$** | `\CalcGetKinematics` | Phân tích quãng đường, vận tốc, gia tốc, thời điểm tăng/giảm tốc |
| **Truy xuất kết quả, lặp bản ghi, xuất bảng & JSON** | `\CalcVal`, `\CalcValStrict`, `\CalcGetFP`, `\CalcMapRecords`, `\CalcExportTable`, `\CalcExportJSON` | Truy xuất thuần expandable hoặc strict, lặp tọa độ, dựng `tabular` tự động, xuất JSON |

---

## Phần II — Danh mục Toàn bộ 14 Nhóm Lệnh Công khai của `FuncCompute`

### 1. Cấu hình, Phiên bản & Phạm vi (15 lệnh)

- **\CalcVersion** — `\CalcVersion`: Tra cứu phiên bản/ngày phát hành và kiểm tra tương thích tối thiểu
- **\CalcVersionDate** — `\CalcVersionDate`: Tra cứu phiên bản/ngày phát hành và kiểm tra tương thích tối thiểu
- **\CalcRequireVersion** — `\CalcRequireVersion{<id/arg>}`: Tra cứu phiên bản/ngày phát hành và kiểm tra tương thích tối thiểu
  - *Tham số:* `{<id/arg>}`
- **\CalcSet** — `\CalcSet{<id/arg>}`: Chọn backend (l3fp/lua), on-error (error/warning/silent), locale
  - *Tham số:* `{<id/arg>}`
- **\CalcSetup** — `\CalcSetup{<id/arg>}`: Chọn backend (l3fp/lua), on-error (error/warning/silent), locale
  - *Tham số:* `{<id/arg>}`
- **\CalcSetupPush** — `\CalcSetupPush`: Lưu/khôi phục ngăn xếp cấu hình (backend, on-error, locale)
- **\CalcSetupPop** — `\CalcSetupPop`: Lưu/khôi phục ngăn xếp cấu hình (backend, on-error, locale)
- **\CalcClearWorkspace** — `\CalcClearWorkspace`: Xóa toàn bộ workspace hoặc danh sách đối tượng chỉ định
- **\CalcScopeBegin** — `\CalcScopeBegin`: Cô lập phạm vi khai báo đối tượng hàm số
- **\CalcScopeEnd** — `\CalcScopeEnd`: Cô lập phạm vi khai báo đối tượng hàm số
- **\CalcDeleteFunction** — `\CalcDeleteFunction{<id/arg>}`: Xóa 1 hàm số (khuyến nghị dùng \CalcClear{ })
  - *Tham số:* `{<id/arg>}`
- **\CalcQuiet** — `\CalcQuiet`: Chuyển lỗi fastcalc thành cảnh báo nhẹ hoặc khôi phục báo lỗi
- **\CalcLoud** — `\CalcLoud`: Chuyển lỗi fastcalc thành cảnh báo nhẹ hoặc khôi phục báo lỗi
- **\CalcSetLocale** — `\CalcSetLocale{<id/arg>}`: Chuẩn hóa dấu thập phân ,/. theo ngôn ngữ
  - *Tham số:* `{<id/arg>}`
- **\CalcClear** — `\CalcClear{<id/arg>}`: Xóa toàn bộ workspace hoặc danh sách đối tượng chỉ định
  - *Tham số:* `{<id/arg>}`

### 2. Khai báo Hàm số & Đường cong (13 lệnh)

- **\CalcSetParams** — `\CalcSetParams{<id/arg>}{<arg2>}`: Gán hoặc cập nhật giá trị tham số (như m=2) cho hàm
  - *Tham số:* `{<id/arg>}`, `{<arg2>}`
- **\CalcNewTransform** — `\CalcNewTransform{<id/arg>}`: Tạo hàm trị tuyệt đối \lvert f(x)\rvert hoặc f(\lvert x\rvert) từ hàm gốc
  - *Tham số:* `{<id/arg>}`
- **\CalcNewComposite** — `\CalcNewComposite{<id/arg>}`: Tạo hàm hợp f(u(x)) từ hai hàm đã khai báo
  - *Tham số:* `{<id/arg>}`
- **\CalcNewSpline** — `\CalcNewSpline{<id/arg>}`: Tạo hàm trơn nội suy Hermite bậc 3 từ điểm và hệ số góc
  - *Tham số:* `{<id/arg>}`
- **\CalcNewPolyline** — `\CalcNewPolyline{<id/arg>}`: Tạo hàm gấp khúc từng đoạn thẳng từ danh sách đỉnh
  - *Tham số:* `{<id/arg>}`
- **\CalcNewAccumulation** — `\CalcNewAccumulation{<id/arg>}`: Tạo hàm tích phân tích lũy $f(x) = y_0 + \int_{x_0}^x g(t)\,dt$
  - *Tham số:* `{<id/arg>}`
- **\CalcNewConic** — `\CalcNewConic{<id/arg>}`: Khai báo đường Conic (Elip, Hypebol, Parabol)
  - *Tham số:* `{<id/arg>}`
- **\CalcNewPiecewise** — `\CalcNewPiecewise{<id/arg>}`: Khai báo & thêm nhánh hàm nhiều công thức theo từng miền
  - *Tham số:* `{<id/arg>}`
- **\CalcAddBranch** — `\CalcAddBranch{<id/arg>}`: Khai báo & thêm nhánh hàm nhiều công thức theo từng miền
  - *Tham số:* `{<id/arg>}`
- **\CalcNewParametric** — `\CalcNewParametric{<id/arg>}`: Khai báo đường cong tham số $(x(t),y(t))$ và cực $r(\theta)$
  - *Tham số:* `{<id/arg>}`
- **\CalcNewPolar** — `\CalcNewPolar{<id/arg>}`: Khai báo đường cong tham số $(x(t),y(t))$ và cực $r(\theta)$
  - *Tham số:* `{<id/arg>}`
- **\CalcNewImplicit** — `\CalcNewImplicit{<id/arg>}`: Khai báo đường cong ẩn $F(x,y)=0$ (Marching Squares)
  - *Tham số:* `{<id/arg>}`
- **\CalcNewFunction** — `\CalcNewFunction{<id/arg>}`: Khai báo hàm số đại số/siêu việt vào bộ nhớ
  - *Tham số:* `{<id/arg>}`

### 3. Khảo sát Hàm số Cơ bản (12 lệnh)

- **\CalcGetVariationTable** — `\CalcGetVariationTable{<id/arg>}`: Tính dữ liệu bảng biến thiên 3 hàng (kèm độ lồi/lõm nếu bật)
  - *Tham số:* `{<id/arg>}`
- **\CalcGetDomain** — `\CalcGetDomain{<id/arg>}`: Tìm tập xác định và các điểm loại trừ/gián đoạn
  - *Tham số:* `{<id/arg>}`
- **\CalcGetAsymptotes** — `\CalcGetAsymptotes{<id/arg>}`: Tìm tiệm cận đứng, ngang, xiên và tâm đối xứng
  - *Tham số:* `{<id/arg>}`
- **\CalcGetSpecialPoints** — `\CalcGetSpecialPoints{<id/arg>}`: Tìm nghiệm $f(x)=0$, cực trị, điểm uốn và giao trục $Oy$
  - *Tham số:* `{<id/arg>}`
- **\CalcGetValueTable** — `\CalcGetValueTable{<id/arg>}`: Lập bảng giá trị $(x, f(x))$ theo danh sách hoặc bước nhảy
  - *Tham số:* `{<id/arg>}`
- **\CalcGetCurvePath** — `\CalcGetCurvePath{<id/arg>}`: Sinh các nhánh tọa độ trơn để vẽ đồ thị (tự ngắt tại tiệm cận)
  - *Tham số:* `{<id/arg>}`
- **\CalcGetSummary** — `\CalcGetSummary{<id/arg>}`: Tóm tắt loại hàm, tính chẵn/lẻ và biểu thức đạo hàm $f'(x)$
  - *Tham số:* `{<id/arg>}`
- **\CalcGetContinuity** — `\CalcGetContinuity{<id/arg>}`: Kiểm tra liên tục (jump/removable) & đạo hàm 1 phía tại điểm nối
  - *Tham số:* `{<id/arg>}`
- **\CalcGetDifferentiability** — `\CalcGetDifferentiability{<id/arg>}`: Lệnh công khai thuộc src/fastcalc-user.sty (fastcalc.sty).
  - *Tham số:* `{<id/arg>}`
- **\CalcGetLimit** — `\CalcGetLimit{<id/arg>}`: Tính giới hạn tại điểm hoặc $\pm\infty$ (`dir=+ \
  - *Tham số:* `{<id/arg>}`
- **\CalcGetConcavity** — `\CalcGetConcavity{<id/arg>}`: Xét khoảng lồi/lõm ($f''$) và nhận diện tính chẵn/lẻ
  - *Tham số:* `{<id/arg>}`
- **\CalcGetSymmetry** — `\CalcGetSymmetry{<id/arg>}`: Lệnh công khai thuộc src/fastcalc-user.sty (fastcalc.sty).
  - *Tham số:* `{<id/arg>}`

### 4. Tiếp tuyến, Cực trị & Tương giao (6 lệnh)

- **\CalcGetTangents** — `\CalcGetTangents{<id/arg>}`: Tìm tiếp tuyến tại điểm, theo hệ số góc hoặc qua điểm ngoài
  - *Tham số:* `{<id/arg>}`
- **\CalcGetLineRelation** — `\CalcGetLineRelation{<id/arg>}`: Xét song song / cắt nhau / vuông góc giữa 2 đường thẳng
  - *Tham số:* `{<id/arg>}`
- **\CalcGetOptimum** — `\CalcGetOptimum{<id/arg>}`: Tìm GTLN / GTNN trên đoạn đóng hoặc khoảng mở
  - *Tham số:* `{<id/arg>}`
- **\CalcGetNormal** — `\CalcGetNormal{<id/arg>}`: Pháp tuyến, diện tích mặt tròn xoay và trọng tâm hình phẳng
  - *Tham số:* `{<id/arg>}`
- **\CalcGetCurveIntersections** — `\CalcGetCurveIntersections{<id/arg>}`: Tìm giao điểm 2 đường cong bất kỳ và quỹ đạo hàm ngược $f^{-1}$
  - *Tham số:* `{<id/arg>}`
- **\CalcGetInverse** — `\CalcGetInverse{<id/arg>}`: Lệnh công khai thuộc src/fastcalc-user.sty (fastcalc.sty).
  - *Tham số:* `{<id/arg>}`

### 5. Tích phân, Chuỗi, ODE & Tham số (14 lệnh)

- **\CalcGetParametricAnalysis** — `\CalcGetParametricAnalysis{<id/arg>}`: Biện luận số nghiệm phương trình $f(x) = \alpha m + \beta$
  - *Tham số:* `{<id/arg>}`
- **\CalcGetArea** — `\CalcGetArea{<id/arg>}`: Tính diện tích hình phẳng giữa hai đồ thị và biên tô màu
  - *Tham số:* `{<id/arg>}`
- **\CalcGetSolid** — `\CalcGetSolid{<id/arg>}`: Tính thể tích khối tròn xoay (đĩa, vòng đệm, vỏ trụ) & lát cắt
  - *Tham số:* `{<id/arg>}`
- **\CalcGetArcLength** — `\CalcGetArcLength{<id/arg>}`: Tính độ dài cung cong (và diện tích mặt tròn xoay)
  - *Tham số:* `{<id/arg>}`
- **\CalcGetParamCondition** — `\CalcGetParamCondition{<id/arg>}`: Giải điều kiện tham số $m$ (đơn điệu, cực trị, tiệm cận...)
  - *Tham số:* `{<id/arg>}`
- **\CalcGetKinematics** — `\CalcGetKinematics{<id/arg>}`: Phân tích chuyển động $s-v-a$, quãng đường và tăng/giảm tốc
  - *Tham số:* `{<id/arg>}`
- **\CalcGetTaylor** — `\CalcGetTaylor{<id/arg>}`: Khai triển đa thức Taylor/Maclaurin bậc $\le 15$ và sai số Lagrange
  - *Tham số:* `{<id/arg>}`
- **\CalcGetRiemann** — `\CalcGetRiemann{<id/arg>}`: Tính tổng Riemann (trái, phải, giữa, hình thang) và độ lệch
  - *Tham số:* `{<id/arg>}`
- **\CalcGetODE** — `\CalcGetODE{<id/arg>}`: Giải gần đúng phương trình vi phân bằng Euler & sinh trường hướng
  - *Tham số:* `{<id/arg>}`
- **\CalcGetConic** — `\CalcGetConic{<id/arg>}`: Tính tiêu điểm, đỉnh, tâm sai, đường chuẩn và nhánh Conic
  - *Tham số:* `{<id/arg>}`
- **\CalcQuerySolutionsAt** — `\CalcQuerySolutionsAt*{<id/arg>}{<arg2>}[<keys>]`: Đếm nhanh số nghiệm của $f(x) = m$ tại một giá trị $m$ cụ thể
  - *Tham số:* `*`, `{<id/arg>}`, `{<arg2>}`, `[<keys>]`
- **\CalcGetSurfaceArea** — `\CalcGetSurfaceArea{<id/arg>}`: Lệnh công khai thuộc src/fastcalc-user.sty (fastcalc.sty).
  - *Tham số:* `{<id/arg>}`
- **\CalcGetODERungeKutta** — `\CalcGetODERungeKutta{<id/arg>}`: Giải ODE bậc 1 bằng phương pháp Runge-Kutta bậc 4 (RK4)
  - *Tham số:* `{<id/arg>}`
- **\CalcGetCentroid** — `\CalcGetCentroid{<id/arg>}`: Lệnh công khai thuộc src/fastcalc-user.sty (fastcalc.sty).
  - *Tham số:* `{<id/arg>}`

### 6. Truy xuất, Định dạng & Payload (16 lệnh)

- **\CalcGetFP** — `\CalcGetFP*{<id/arg>}{<arg2>}[<keys>]`: Đọc giá trị số thập phân thuần túy (không ký hiệu khoa học)
  - *Tham số:* `*`, `{<id/arg>}`, `{<arg2>}`, `[<keys>]`
- **\CalcIfField** — `\CalcIfField{<id/arg>}`: Rẽ nhánh nếu trường tồn tại và khác rỗng
  - *Tham số:* `{<id/arg>}`
- **\CalcValidate** — `\CalcValidate{<id/arg>}`: Kiểm tra tính hợp lệ của gói kết quả
  - *Tham số:* `{<id/arg>}`
- **\CalcIfValid** — `\CalcIfValid{<id/arg>}`: Kiểm tra tính hợp lệ của gói kết quả
  - *Tham số:* `{<id/arg>}`
- **\CalcCountRecords** — `\CalcCountRecords*{<id/arg>}{<arg2>}[<keys>]`: Đếm số lượng bản ghi trong danh sách
  - *Tham số:* `*`, `{<id/arg>}`, `{<arg2>}`, `[<keys>]`
- **\CalcMapRecords** — `\CalcMapRecords{<id/arg>}`: Lặp qua từng bản ghi trong danh sách
  - *Tham số:* `{<id/arg>}`
- **\CalcRecordGet** — `\CalcRecordGet*{<id/arg>}{<arg2>}[<keys>]`: Đọc trường của bản ghi #1 bên trong vòng lặp
  - *Tham số:* `*`, `{<id/arg>}`, `{<arg2>}`, `[<keys>]`
- **\CalcRecordMap** — `\CalcRecordMap{<id/arg>}`: Lặp qua danh sách con (ví dụ tọa độ nhánh) bên trong bản ghi
  - *Tham số:* `{<id/arg>}`
- **\CalcField** — `\CalcField*{<id/arg>}[<keys>]`: Đọc nhanh trường của bản ghi hiện tại (không cần #1)
  - *Tham số:* `*`, `{<id/arg>}`, `[<keys>]`
- **\CalcFormatNumber** — `\CalcFormatNumber`: Định dạng số theo Locale và in \left\{\begin{array}...\end{array}\right.
- **\CalcPrintPiecewise** — `\CalcPrintPiecewise{<id/arg>}`: Lệnh công khai thuộc src/fastcalc-user.sty (fastcalc.sty).
  - *Tham số:* `{<id/arg>}`
- **\CalcExportTable** — `\CalcExportTable{<id/arg>}{<arg2>}`: Tự động dựng bảng tabular từ danh sách bản ghi
  - *Tham số:* `{<id/arg>}`, `{<arg2>}`
- **\CalcVal** — `\CalcVal{<id/arg>}`: Lệnh công khai thuộc src/fastcalc-user.sty (fastcalc.sty).
  - *Tham số:* `{<id/arg>}`
- **\CalcValStrict** — `\CalcValStrict{<id/arg>}`: Lệnh công khai thuộc src/fastcalc-user.sty (fastcalc.sty).
  - *Tham số:* `{<id/arg>}`
- **\CalcPrint** — `\CalcPrint`: Lệnh công khai thuộc src/fastcalc-user.sty (fastcalc.sty).
- **\CalcGet** — `\CalcGet*{<id/arg>}`: Đọc giá trị chuỗi của trường (in trực tiếp hoặc lưu \m)
  - *Tham số:* `*`, `{<id/arg>}`

### 7. Vẽ Tổng hợp, Khung nhìn & Hệ trục (7 lệnh)

- **\CalcExportCoords** — `\CalcExportCoords*{<id/arg>}[<keys>]`: Chuyển chuỗi {x}{y}... thành (x,y) (x,y)... cho TikZ
  - *Tham số:* `*`, `{<id/arg>}`, `[<keys>]`
- **\CalcDraw** — `\CalcDraw{<id/arg>}`: Lệnh một chạm hoàn chỉnh: Data $\to$ Viewport $\to$ Theme $\to$ Draw
  - *Tham số:* `{<id/arg>}`
- **\CalcLegend** — `\CalcLegend`: Vẽ đường gióng cực trị xuống $Ox, Oy$ và hộp chú giải theo Theme
- **\CalcDrawSubplots** — `\CalcDrawSubplots`: Sắp xếp lưới nhiều đồ thị đồng bộ
- **\CalcViewport** — `\CalcViewport{<id/arg>}`: Auto-scaling khung width x height (cm) & Nice Ticks (auto/pi)
  - *Tham số:* `{<id/arg>}`
- **\CalcViewportFit** — `\CalcViewportFit{<id/arg>}`: Auto-scaling khung width x height (cm) & Nice Ticks (auto/pi)
  - *Tham số:* `{<id/arg>}`
- **\CalcDrawAxes** — `\CalcDrawAxes`: Vẽ lưới tọa độ, trục $Ox/Oy$, và vạch chia theo viewport hiện hành

### 8. Vẽ Đường cong, Tiệm cận & Tiếp tuyến (3 lệnh)

- **\CalcDrawCurves** — `\CalcDrawCurves{<id/arg>}`: Vẽ toàn bộ các nhánh đồ thị từ kết quả CurvePath
  - *Tham số:* `{<id/arg>}`
- **\CalcDrawAsymptotes** — `\CalcDrawAsymptotes{<id/arg>}`: Vẽ tiệm cận đứng/ngang/xiên tự động cắt theo khung (Liang-Barsky)
  - *Tham số:* `{<id/arg>}`
- **\CalcDrawTangents** — `\CalcDrawTangents{<id/arg>}`: Vẽ tiếp tuyến cắt theo khung, tùy chọn chấm tiếp điểm (dot)
  - *Tham số:* `{<id/arg>}`

### 9. Vẽ Điểm, Nhãn & Đường gióng (4 lệnh)

- **\CalcDrawSpecialPoints** — `\CalcDrawSpecialPoints{<id/arg>}`: Đánh dấu điểm cực trị, nghiệm, điểm uốn từ SpecialPoints
  - *Tham số:* `{<id/arg>}`
- **\CalcDrawLabelPoints** — `\CalcDrawLabelPoints{<id/arg>}`: Tự động gán nhãn cực trị/nghiệm/điểm uốn kèm chọn vị trí tránh đè
  - *Tham số:* `{<id/arg>}`
- **\CalcDrawEndpoints** — `\CalcDrawEndpoints{<id/arg>}`: Vẽ chấm đặc/rỗng tại đầu mút nhánh của hàm nhiều công thức
  - *Tham số:* `{<id/arg>}`
- **\CalcDrawProjections** — `\CalcDrawProjections{<id/arg>}`: Vẽ đường gióng cực trị xuống $Ox, Oy$ và hộp chú giải theo Theme
  - *Tham số:* `{<id/arg>}`

### 10. Vẽ Miền Tích phân, ODE & Khối 3D (5 lệnh)

- **\CalcDrawSolid** — `\CalcDrawSolid{<id/arg>}`: Vẽ khối tròn xoay 3D một chạm và mặt cong $z=f(x,y)$
  - *Tham số:* `{<id/arg>}`
- **\CalcDrawSurface** — `\CalcDrawSurface{<id/arg>}`: Vẽ khối tròn xoay 3D một chạm và mặt cong $z=f(x,y)$
  - *Tham số:* `{<id/arg>}`
- **\CalcDrawRegion** — `\CalcDrawRegion{<id/arg>}`: Tô miền diện tích hình phẳng từ kết quả Area
  - *Tham số:* `{<id/arg>}`
- **\CalcDrawRiemann** — `\CalcDrawRiemann{<id/arg>}`: Vẽ các hình chữ nhật/hình thang từ kết quả Riemann
  - *Tham số:* `{<id/arg>}`
- **\CalcDrawODE** — `\CalcDrawODE{<id/arg>}`: Vẽ đường nghiệm Euler/RK4 và lưới trường hướng từ ODE
  - *Tham số:* `{<id/arg>}`

### 11. Bảng Biến Thiên (2 lệnh)

- **\CalcTkzTab** — `\CalcTkzTab`: Vẽ bảng biến thiên hoàn chỉnh bằng tkz-tab
- **\CalcTkzTabSign** — `\CalcTkzTabSign`: Dựng bảng xét dấu 2 dòng gọn nhẹ cho lớp 10 (đồng bộ theme từ \CalcTheme)

### 12. Chiếu 3D (3 lệnh)

- **\CalcProjectionBuild** — `\CalcProjectionBuild{<id/arg>}`: Chiếu khối tròn xoay từ kết quả Solid theo góc và độ sâu
  - *Tham số:* `{<id/arg>}`
- **\CalcProjectionMapEllipses** — `\CalcProjectionMapEllipses{<id/arg>}`: Lặp qua từng elip lát cắt đã chiếu để vẽ
  - *Tham số:* `{<id/arg>}`
- **\CalcProjectionMapOutline** — `\CalcProjectionMapOutline{<id/arg>}`: Lặp qua hai đường bao trên/dưới đã chiếu để vẽ
  - *Tham số:* `{<id/arg>}`

### 13. Xuất JSON (3 lệnh)

- **\CalcJsonEncode** — `\CalcJsonEncode*{<id/arg>}[<keys>]`: Mã hóa gói kết quả thành chuỗi JSON
  - *Tham số:* `*`, `{<id/arg>}`, `[<keys>]`
- **\CalcJsonWrite** — `\CalcJsonWrite{<id/arg>}{<arg2>}`: Ghi chuỗi JSON của ra tệp
  - *Tham số:* `{<id/arg>}`, `{<arg2>}`
- **\CalcJsonExportAll** — `\CalcJsonExportAll{<id/arg>}`: Xuất toàn bộ đối tượng đã khai báo trong tài liệu ra tệp JSON
  - *Tham số:* `{<id/arg>}`

### 14. Hệ thống Theme (3 lệnh)

- **\CalcThemeStyle** — `\CalcThemeStyle{<id/arg>}`: Lệnh expandable trả về chuỗi style TikZ của trong theme hiện hành
  - *Tham số:* `{<id/arg>}`
- **\CalcTheme** — `\CalcTheme*{<id/arg>}`: Kích hoạt theme chuẩn (cục bộ hoặc toàn cục *)
  - *Tham số:* `*`, `{<id/arg>}`
- **\CalcDefineTheme** — `\CalcDefineTheme{<id/arg>}`: Định nghĩa theme mới (kế thừa từ , mặc định sgk-vietnam)
  - *Tham số:* `{<id/arg>}`
