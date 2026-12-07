# `fastcalc` (`FuncCompute`) — Tài liệu API Người dùng (`User API`)

> **Gói:** `fastcalc` (`FuncCompute`) · **Phiên bản:** `0.1.0` · **Cập nhật:** `2026-12-02`  
> **Phạm vi:** `107` lệnh công khai (`\Calc*` chuẩn, `src/` + `drivers/`) · **Tài liệu phát triển:** [fastcalc-developer-api.md](./fastcalc-developer-api.md)

## Mục lục

1. [Tổng quan, Cài đặt & Cách nạp gói](#sec-1-overview)
2. [Bảng Tra cứu Nhanh (Master Quick-Reference Index)](#sec-2-index)
3. [Quy ước Cú pháp & Hệ thống Khóa `l3keys`](#sec-3-syntax-keys)
4. [Đặc tả Chi tiết Theo Nhóm Lệnh & Ví dụ (MWE)](#sec-4-commands)
5. [Hợp đồng Truy xuất Dữ liệu (`Val` · `Print` · `Get`)](#sec-5-access)
6. [Tầng Trình bày, Khảo thí & Đồ họa (`drivers/`)](#sec-6-drivers)
7. [Danh mục Mã Chẩn đoán (`l3msg`)](#sec-7-diagnostics)
8. [Bẫy Thường gặp, Giới hạn & Tương thích](#sec-8-pitfalls)

---

<a id="sec-1-overview"></a>
## 1. Tổng quan, Cài đặt & Cách nạp gói

> **Đối tượng & Triết lý thiết kế:** Gói dành cho giáo viên Toán/Vật lý, tác giả giáo trình và người dùng LaTeX phổ thông. Mọi lệnh `\Calc...` (lớp `fastcalc-user.sty`) chạy trực tiếp trong `\begin{document}` mà **không cần** `\ExplSyntaxOn`. Các tác vụ lập trình mở rộng bằng `expl3` (`\fastcalc_...`) được mô tả tại [fastcalc-developer-api.md](./fastcalc-developer-api.md).

### 1.1. Nạp gói & các Driver tùy chọn

Gói lõi `fastcalc` chỉ làm nhiệm vụ tính toán và lưu trữ dữ liệu. Tùy vào nhu cầu hiển thị, bạn nạp thêm các driver tương ứng ở phần mở đầu (`\documentclass{...}`):

```latex
\usepackage{fastcalc}                    % Bắt buộc: lõi tính toán & lệnh \Calc*
% Các driver tùy chọn (mỗi driver tự động nạp sẵn fastcalc):
\usepackage{fastcalc-tikz-driver}        % Vẽ đồ thị, miền tích phân, Riemann, ODE trên TikZ
\usepackage{fastcalc-tkztab-driver}      % Dựng bảng biến thiên tự động bằng tkz-tab
\usepackage{fastcalc-projection-driver}  % Chiếu 3D khối tròn xoay sang tọa độ 2D
\usepackage{fastcalc-json-driver}        % Mã hóa & xuất kết quả phân tích ra JSON
```

### 1.2. Sơ đồ luồng làm việc 4 bước

```
  [1. Khai báo đối tượng]      [2. Chạy phân tích]         [3. Đọc / Lặp kết quả]       [4. Vẽ hình / BBT]
  \CalcNewFunction    ───► \CalcGet...        ───► \CalcGet / Field    ───► \CalcTkzTab
  {name=f, expr={...}}         {func=f,...}{id}            \CalcMapRecords          \CalcDrawCurves
```

### 1.3. Ví dụ tối giản chạy ngay

Đoạn mã 10 dòng dưới đây khai báo hàm $y = x^3 - 3x + 1$, in số lượng điểm cực trị kèm tọa độ và tự động dựng Bảng biến thiên hoàn chỉnh:

```latex
\documentclass{article}
\usepackage{fastcalc-tkztab-driver}
\begin{document}
\CalcNewFunction{name=f, expr={x^3 - 3x + 1}}
\CalcGetSpecialPoints{sp}[func=f]
\CalcGetVariationTable{vt}[func=f]

Hàm số có $\CalcCountRecords{sp}{extrema}$ cực trị:
\CalcMapRecords{sp}{extrema}{($\CalcField{x_display}; \CalcField{y_display}$) }

\CalcTkzTab{vt}
\end{document}
```
---

> **Cơ chế nạp L1 (`design-015`):** Mặc định `\usepackage{fastcalc}` chỉ nạp lõi tính toán (`nodraw`, không nạp TikZ). Bật driver vẽ nhanh qua `\usepackage[draw]{fastcalc}` hoặc `\usepackage[all]{fastcalc}` (hỗ trợ `[table]`, `[nodraw]`).

<a id="sec-2-index"></a>

### Quy chuẩn Cú pháp Lệnh (`design-016`)

- **Cú pháp đơn thức chuẩn (`{id}[keys]`):** `\Calc<Cmd>{<id>}[<key>=<val>, ...]` (chữ ký `{ m O{} }`; không lặp `id=` trong `[...]`).
- **Truy xuất giá trị & biến:** `\CalcVal{<id>.<prop>}` (expandable), `\CalcGet{<id>.<prop>}[into=\macro]`, `\CalcPrint{<id>.<prop>}[<opts>]`.
- **Quy ước khóa:** Toàn bộ khóa công khai dùng `kebab-case` (chữ thường, nối bằng dấu `-`).

## 2. Bảng Tra cứu Nhanh (Master Quick-Reference Index)

| Nhóm lớn | Nhóm con | Lệnh | Công dụng tóm tắt (1 dòng) |
| :--- | :--- | :--- | :--- |
| **1. Cấu hình & Khởi tạo** | **1.1. Engine, Phiên bản & Lỗi** | `\CalcSetup{...}` / `\CalcSet{...}` | Chọn `backend` (`l3fp`/`lua`), `on-error` (`error`/`warning`/`silent`), `locale` |
| | | `\CalcVersion`, `\CalcVersionDate`, `\CalcRequireVersion` | Tra cứu phiên bản/ngày phát hành và kiểm tra tương thích tối thiểu |
| | | `\CalcSetupPush`, `\CalcSetupPop` | Lưu/khôi phục ngăn xếp cấu hình (`backend`, `on-error`, `locale`) |
| | | `\CalcScopeBegin`, `\CalcScopeEnd` *(env `CalcScope`)* | Cô lập phạm vi khai báo đối tượng hàm số |
| | | `\CalcClearWorkspace` / `\CalcClear{<tên1, tên2>}` | Xóa toàn bộ workspace hoặc danh sách đối tượng chỉ định |
| | | `\CalcSetLocale{vi\|en}` `[MỚI]` | Chuẩn hóa dấu thập phân `,`/`.` theo ngôn ngữ |
| | | `\CalcQuiet` / `\CalcLoud` | Chuyển lỗi `fastcalc` thành cảnh báo nhẹ hoặc khôi phục báo lỗi |
| | **1.2. Vòng đời hàm** | `\CalcNewFunction{...}` | Khai báo hàm số đại số/siêu việt vào bộ nhớ |
| | | `\CalcSetParams{<f>}{...}` | Gán hoặc cập nhật giá trị tham số (như `m=2`) cho hàm |
| | | `\CalcDeleteFunction{<f>}` `[Deprecated]` | Xóa 1 hàm số (khuyến nghị dùng `\CalcClear{<f>}`) |
| | **1.3. Biến đổi & Hợp** | `\CalcNewTransform{...}` | Tạo hàm trị tuyệt đối `\lvert f(x)\rvert` hoặc `f(\lvert x\rvert)` từ hàm gốc |
| | | `\CalcNewComposite{...}` | Tạo hàm hợp `f(u(x))` từ hai hàm đã khai báo |
| | **1.4. Nội suy & Tích lũy** | `\CalcNewSpline{...}` | Tạo hàm trơn nội suy Hermite bậc 3 từ điểm và hệ số góc |
| | | `\CalcNewPolyline{...}` | Tạo hàm gấp khúc từng đoạn thẳng từ danh sách đỉnh |
| | | `\CalcNewAccumulation{...}` | Tạo hàm tích phân tích lũy $f(x) = y_0 + \int_{x_0}^x g(t)\,dt$ |
| | **1.5. Hình học Giải tích** | `\CalcNewConic{...}` | Khai báo đường Conic (Elip, Hypebol, Parabol) |
| | **1.6. Nhiều công thức, Tham số, Cực, Ẩn** `[MỚI]` | `\CalcNewPiecewise{...}` / `\CalcAddBranch{...}` | Khai báo & thêm nhánh hàm nhiều công thức theo từng miền |
| | | `\CalcNewParametric{...}` / `\CalcNewPolar{...}` | Khai báo đường cong tham số $(x(t),y(t))$ và cực $r(\theta)$ |
| | | `\CalcNewImplicit{...}[eq={...}]` | Khai báo đường cong ẩn $F(x,y)=0$ (Marching Squares) |
| **2. Giải tích Cơ bản** | **2.1. Khung xương đồ thị** | `\CalcGetDomain{<id>}[...]` | Tìm tập xác định và các điểm loại trừ/gián đoạn |
| | | `\CalcGetAsymptotes{<id>}[...]` | Tìm tiệm cận đứng, ngang, xiên và tâm đối xứng |
| | | `\CalcGetSpecialPoints{<id>}[...]` | Tìm nghiệm $f(x)=0$, cực trị, điểm uốn và giao trục $Oy$ |
| | **2.2. Biến thiên & Đường cong** | `\CalcGetVariationTable{<id>}[...]` | Tính dữ liệu bảng biến thiên 3 hàng (kèm độ lồi/lõm nếu bật) |
| | | `\CalcGetValueTable{<id>}[...]` | Lập bảng giá trị $(x, f(x))$ theo danh sách hoặc bước nhảy |
| | | `\CalcGetCurvePath{<id>}[...]` | Sinh các nhánh tọa độ trơn để vẽ đồ thị (tự ngắt tại tiệm cận) |
| | **2.3. Tiếp tuyến & Cực trị** | `\CalcGetTangents{<id>}[...]` | Tìm tiếp tuyến tại điểm, theo hệ số góc hoặc qua điểm ngoài |
| | | `\CalcGetLineRelation{<id>}[...]` | Xét song song / cắt nhau / vuông góc giữa 2 đường thẳng |
| | | `\CalcGetOptimum{<id>}[...]` | Tìm GTLN / GTNN trên đoạn đóng hoặc khoảng mở |
| | **2.4. Cấu trúc & Đạo hàm** | `\CalcGetSummary{<id>}[...]` | Tóm tắt loại hàm, tính chẵn/lẻ và biểu thức đạo hàm $f'(x)$ |
| | **2.5. Giới hạn, Liên tục & Hình học đồ thị** `[MỚI]` | `\CalcGetLimit{<id>}[...]` | Tính giới hạn tại điểm hoặc $\pm\infty$ (`dir=+ \| - \| both`) |
| | | `\CalcGetContinuity{<id>}[...]` / `Differentiability` | Kiểm tra liên tục (`jump`/`removable`) & đạo hàm 1 phía tại điểm nối |
| | | `\CalcGetConcavity{<id>}[...]` / `Symmetry` | Xét khoảng lồi/lõm ($f''$) và nhận diện tính chẵn/lẻ |
| | | `\CalcGetCurveIntersections{<id>}[...]` / `Inverse` | Tìm giao điểm 2 đường cong bất kỳ và quỹ đạo hàm ngược $f^{-1}$ |
| **3. Giải tích Nâng cao** | **3.1. Tích phân Hình học** | `\CalcGetArea{<id>}[...]` | Tính diện tích hình phẳng giữa hai đồ thị và biên tô màu |
| | | `\CalcGetSolid{<id>}[...]` | Tính thể tích khối tròn xoay (đĩa, vòng đệm, vỏ trụ) & lát cắt |
| | | `\CalcGetArcLength{<id>}[...]` | Tính độ dài cung cong (và diện tích mặt tròn xoay) |
| | **3.2. Tham số & Biện luận** | `\CalcGetParametricAnalysis{<id>}[...]` | Biện luận số nghiệm phương trình $f(x) = \alpha m + \beta$ |
| | | `\CalcGetParamCondition{<id>}[...]` | Giải điều kiện tham số $m$ (đơn điệu, cực trị, tiệm cận...) |
| | **3.3. Đường Conic** | `\CalcGetConic{<id>}[...]` | Tính tiêu điểm, đỉnh, tâm sai, đường chuẩn và nhánh Conic |
| | **3.4. Số, Chuỗi & Động học** | `\CalcGetKinematics{<id>}[...]` | Phân tích chuyển động $s-v-a$, quãng đường và tăng/giảm tốc |
| | | `\CalcGetTaylor{<id>}[...]` | Khai triển đa thức Taylor/Maclaurin bậc $\le 15$ và sai số Lagrange |
| | | `\CalcGetRiemann{<id>}[...]` | Tính tổng Riemann (trái, phải, giữa, hình thang) và độ lệch |
| | | `\CalcGetODE{<id>}[...]` | Giải gần đúng phương trình vi phân bằng Euler & sinh trường hướng |
| | **3.5. Pháp tuyến, Mặt tròn xoay & RK4** `[MỚI]` | `\CalcGetNormal{<id>}[...]` / `SurfaceArea` / `Centroid` | Pháp tuyến, diện tích mặt tròn xoay và trọng tâm hình phẳng |
| | | `\CalcGetODERungeKutta{<id>}[...]` | Giải ODE bậc 1 bằng phương pháp Runge-Kutta bậc 4 (RK4) |
| **4. Đọc & Duyệt Dữ liệu** | **4.1. Giá trị đơn & Đếm** | `\CalcGet*{<id>}{<field>}[\m]` | Đọc giá trị chuỗi của trường `<field>` (in trực tiếp hoặc lưu `\m`) |
| | | `\CalcGetFP*{<id>}{<field>}[\m]` | Đọc giá trị số thập phân thuần túy (không ký hiệu khoa học) |
| | | `\CalcQuerySolutionsAt*{<f>}{<m>}[\c]` | Đếm nhanh số nghiệm của $f(x) = m$ tại một giá trị $m$ cụ thể |
| | | `\CalcCountRecords*{<id>}{<field>}[\n]` | Đếm số lượng bản ghi trong danh sách `<field>` |
| | **4.2. Duyệt danh sách** | `\CalcMapRecords{<id>}{<field>}{...}` | Lặp qua từng bản ghi trong danh sách `<field>` |
| | | `\CalcRecordGet*{<rec>}{<key>}[\m]` | Đọc trường `<key>` của bản ghi `#1` bên trong vòng lặp |
| | | `\CalcField*{<key>}[\m]` | Đọc nhanh trường `<key>` của bản ghi hiện tại (không cần `#1`) |
| | | `\CalcRecordMap{<rec>}{<key>}{...}` | Lặp qua danh sách con (ví dụ tọa độ nhánh) bên trong bản ghi |
| | **4.3. Kiểm tra & Hợp lệ** | `\CalcIfField{<id>}{<field>}{T}{F}` | Rẽ nhánh nếu trường `<field>` tồn tại và khác rỗng |
| | | `\CalcValidate{<id>}` / `\CalcIfValid` | Kiểm tra tính hợp lệ của gói kết quả `<id>` |
| | **4.4. Định dạng & Xuất bảng** `[MỚI]` | `\CalcFormatNumber[<opts>]{<val>}` / `PrintPiecewise` | Định dạng số theo Locale và in `\left\{\begin{array}...\end{array}\right.` |
| | | `\CalcExportTable{<id>}{<list>}[<opts>]` | Tự động dựng bảng `tabular` từ danh sách bản ghi |
| **5. Vẽ TikZ** | **5.1. Viewport & Trục tọa độ** `[MỚI]` | `\CalcViewport{<kv>}` / `\CalcViewportFit{<id>}[<kv>]` | Auto-scaling khung `width x height` (cm) & Nice Ticks (`auto`/`pi`) |
| | | `\CalcDrawAxes` | Vẽ lưới tọa độ, trục $Ox/Oy$, và vạch chia theo viewport hiện hành |
| | **5.2. Theme Engine** `[MỚI]` | `\CalcTheme[*]{<tên>}` | Kích hoạt theme chuẩn (cục bộ hoặc toàn cục `*`) |
| | | `\CalcDefineTheme{<tên>}[<base>]{<kv>}` | Định nghĩa theme mới (kế thừa từ `<base>`, mặc định `sgk-vietnam`) |
| | | `\CalcThemeStyle{<slot>}` | Lệnh expandable trả về chuỗi style TikZ của `<slot>` trong theme hiện hành |
| | **5.3. Đồ thị Một chạm** `[MỚI]` | `\CalcDraw{<kv>}` | Lệnh một chạm hoàn chỉnh: Data $\to$ Viewport $\to$ Theme $\to$ Draw |
| | **5.4. Thành phần (Low-Level)** | `\CalcExportCoords*{<pts>}[\m]` | Chuyển chuỗi `{x}{y}...` thành `(x,y) (x,y)...` cho TikZ |
| | | `\CalcDrawCurves{<id>}[<opts>]` | Vẽ toàn bộ các nhánh đồ thị từ kết quả `CurvePath` |
| | | `\CalcDrawRegion{<id>}[<opts>]` | Tô miền diện tích hình phẳng từ kết quả `Area` |
| | | `\CalcDrawRiemann{<id>}[<opts>]` | Vẽ các hình chữ nhật/hình thang từ kết quả `Riemann` |
| | | `\CalcDrawSpecialPoints{<id>}[<opts>]` | Đánh dấu điểm cực trị, nghiệm, điểm uốn từ `SpecialPoints` |
| | | `\CalcDrawODE{<id>}[<eOpts>][<fOpts>]` | Vẽ đường nghiệm Euler/RK4 và lưới trường hướng từ `ODE` |
| | **5.5. Bổ trợ Hình học Mới** `[MỚI]` | `\CalcDrawAsymptotes{<id>}[<opts>]{<tikz>}` | Vẽ tiệm cận đứng/ngang/xiên tự động cắt theo khung (Liang-Barsky) |
| | | `\CalcDrawTangents{<id>}[<opts>]{<tikz>}` | Vẽ tiếp tuyến cắt theo khung, tùy chọn chấm tiếp điểm (`dot`) |
| | | `\CalcDrawLabelPoints{<id>}[<opts>]{<tikz>}` | Tự động gán nhãn cực trị/nghiệm/điểm uốn kèm chọn vị trí tránh đè |
| | | `\CalcDrawEndpoints{<id>}[<opts>]{<tikz>}` | Vẽ chấm đặc/rỗng tại đầu mút nhánh của hàm nhiều công thức |
| | | `\CalcDrawProjections` / `\CalcLegend` | Vẽ đường gióng cực trị xuống $Ox, Oy$ và hộp chú giải theo Theme |
| | | `\CalcDrawSubplots[cols=2]{...}` | Sắp xếp lưới nhiều đồ thị đồng bộ |
| **6. Bảng Biến Thiên** | **6.1. Dựng BBT `tkz-tab`** | `\CalcTkzTab[<opts>]{<id>}` | Vẽ bảng biến thiên hoàn chỉnh bằng `tkz-tab` |
| | | `\CalcTkzTabSign` `[MỚI]` | Dựng bảng xét dấu 2 dòng gọn nhẹ cho lớp 10 (đồng bộ theme từ `\CalcTheme`) |
| **7. Chiếu 3D & JSON** | **7.1. Chiếu 3D tròn xoay** | `\CalcProjectionBuild{<id>}{<ang>}{<d>}` | Chiếu khối tròn xoay từ kết quả `Solid` theo góc và độ sâu |
| | | `\CalcProjectionMapEllipses{...}` | Lặp qua từng elip lát cắt đã chiếu để vẽ |
| | | `\CalcProjectionMapOutline{...}` | Lặp qua hai đường bao trên/dưới đã chiếu để vẽ |
| | | `\CalcDrawSolid{<id>}[<opts>]` / `\CalcDrawSurface` `[MỚI]` | Vẽ khối tròn xoay 3D một chạm và mặt cong $z=f(x,y)$ |
| | **7.2. Xuất JSON** | `\CalcJsonEncode*{<id>}[\m]` | Mã hóa gói kết quả `<id>` thành chuỗi JSON |
| | | `\CalcJsonWrite{<id>}{<file>}` | Ghi chuỗi JSON của `<id>` ra tệp `<file>` |
| | | `\CalcJsonExportAll{<file>}` `[MỚI]` | Xuất toàn bộ đối tượng đã khai báo trong tài liệu ra tệp JSON |

---

---

<a id="sec-3-syntax-keys"></a>
## 3. Quy ước Cú pháp & Hệ thống Khóa `l3keys`

### 3.1. Quy tắc viết biểu thức toán học hợp lệ (`expr`)

- **Phép toán:** `+`, `-`, `*`, `/`, `^` (lũy thừa). Hỗ trợ nhân ngầm định như `2x`, `3m`, `2sin(x)`, `(m+1)x`.
- **Hàm sơ cấp được hỗ trợ:** `sqrt(...)`, `root(n, ...)`, `abs(...)`, `sin(...)`, `cos(...)`, `tan(...)`, `cot(...)`, `exp(...)`, `ln(...)`, `log(base, ...)` (nếu viết 1 đối số `log(...)` hiểu là lôgarit cơ số $10$).
- **Biến & Tham số:** Biến độc lập mặc định là `x` (có thể đổi qua khóa `var`). Mọi tham số tự do (như `m`, `a`, `k`) phải liệt kê trong `params={...}`.
- **Lưu ý ký hiệu:** Dùng cặp ngoặc nhọn `{...}` bọc biểu thức nếu biểu thức có chứa dấu phẩy `,` (như `root(3, x)` hoặc `log(2, x)`) hoặc khoảng trắng.

---


### 3.2. Quy ước Đối số LaTeX2e (`fastcalc-user`)
| Chủ đề | Quy tắc chuẩn |
|---|---|
| **Payload `id`** | Chuỗi gồm `A-Z a-z 0-9 - _`, không rỗng. Gọi lại `\CalcGet...` cùng `id` sẽ **ghi đè**. `id` sai cú pháp báo `user-bad-id`; chưa tồn tại báo `user-unknown-payload` (trừ `\CalcIfValid`, `\CalcIfField` trả `False`). |
| **Truyền macro làm `id` / khóa** | Macro dài hơn 1 ký tự được khai triển **một lần** (`\def\myid{vt1}` rồi `{\myid}`). Control symbol như `\_` không bị khai triển. |
| **Dấu gạch dưới** | Trong tên trường và khóa, `_`, `\_` và `_` ở trạng thái active (gói `underscore`) đều tương đương (`{y_val}` $\equiv$ `{y\_val}`). Không áp dụng cho giá trị biểu thức. |
| **Danh sách khóa** | Trong `\CalcGet...{<keys>}{<id>}`, từng giá trị khóa được khai triển `e` một lần (cho phép `from=\a`), dấu ngoặc nhọn bảo toàn (`range={-5,5}`, `relation={S^2-2*P=3}`). |
| **Tùy chọn `[\macro]`** | Lệnh vô hướng nhận tùy chọn sát cuối: bỏ qua để in tại chỗ, hoặc truyền `[\macro]` (cục bộ) / dấu `*` (toàn cục, vd `\CalcGet*{...}{...}[\m]`). Nếu ký tự ngay sau lệnh là `[`, chèn `{}`. |
| **Vòng lặp** | `\CalcMapRecords`, `\CalcRecordMap` chạy trong một nhóm; `#1` là bản ghi hiện tại (trong `\newcommand` viết `##1`). `\CalcField{<key>}` đọc vòng trong, `\CalcField*{<key>}` đọc vòng cha. |

### 3.3. Nhóm Khóa `l3keys` Tổng quan
- **Engine & Locale (`fastcalc`):** `backend=l3fp|lua`, `locale=vi|en`.
- **Khởi tạo đối tượng (`fastcalc / function`, `newobj`, `shape`, `conic`, `pw`, `pw_branch`):** `name`, `expr`, `var`, `params`, `kind`, `of`, `knots`, `vertices`, `branches`, `eq`.
- **Truy vấn giải tích (`fastcalc / get`, `paramcond`):** `func`, `range`, `from`, `to`, `step`, `on`, `domain-crop`, `samples`, `y-clip`, `at`, `slope`, `through`, `param`, `condition`, `relation`, `degree`, `center`, `mode`, `method`.
- **Trình bày & Định dạng (`fastcalc / fmt`, `exptbl`, `viewport`, `plot`, `theme_def`, `tikz`, `tkz_sign`, `solid3d`, `surface`, `subplots`):** `decimals`, `theme`, `width`, `height`, `ticks`, `x-mode`, `show_asymptotes`, `cols`.

---

<a id="sec-4-commands"></a>
## 4. Đặc tả Chi tiết Theo Nhóm Lệnh & Ví dụ (MWE)

### 4.1. Cấu hình Toàn cục & Khởi tạo Đối tượng Toán học

#### 4.1.1. Cấu hình Engine & Kiểm soát Chế độ Lỗi

*Dùng cụm lệnh này ở phần mở đầu hoặc trước các khối tính toán để chọn bộ xử lý số học (`l3fp`/`lua`) và kiểm soát cách báo lỗi khi thử nghiệm các dữ kiện có thể thiếu.* Khi kết hợp `\CalcQuiet` với `\CalcIfValid` (Nhóm 4.3), tài liệu vẫn biên dịch thông suốt ngay cả khi gặp dữ kiện không hợp lệ.

##### 1. `\CalcSetup` *(cũng hỗ trợ `\CalcSet`)*
Thiết lập cấu hình toàn cục cho bộ máy tính toán `fastCalc`.

- **Cú pháp chuẩn:**
  ```latex
  \CalcSetup{<danh sách khóa>}
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `backend` | `l3fp` \| `lua` | `l3fp` | Chọn bộ tính số thực: `l3fp` chạy trên mọi engine (`pdflatex`, `xelatex`, `lualatex`); `lua` tăng tốc tính toán khi biên dịch bằng `lualatex` (nếu gọi trên `pdflatex` sẽ tự lùi về `l3fp` kèm cảnh báo). |
| `on-error` | `error` \| `warning` \| `silent` | `error` | Điều chỉnh mức báo lỗi toàn cục của mô-đun `fastcalc` (`error`: dừng biên dịch; `warning`: hạ xuống cảnh báo; `silent`: bỏ qua cả lỗi và cảnh báo). |
| `locale` | `vi` \| `en` \| chuỗi | `vi` | Đặt ngôn ngữ/quy ước hiển thị số học toàn cục (đồng bộ với `\CalcSetLocale`). |

- **Đầu ra / Trường trả về:** Không có (thay đổi trạng thái cấu hình toàn cục).
- **Ví dụ thực tế:**
  ```latex
  \CalcSetup{backend=lua, on-error=warning, locale=vi}
  ```

---

##### 2. `\CalcQuiet` và `\CalcLoud`
Chuyển đổi chế độ xử lý lỗi của `fastCalc` (hữu ích khi kiểm tra các trường hợp nhập thiếu hoặc đối tượng không hợp lệ mà không muốn dừng biên dịch).

- **Cú pháp chuẩn:**
  ```latex
  \CalcQuiet
  \CalcLoud
  ```
- **Bảng Tham số & Tùy chọn:** Không có tham số.
- **Đầu ra / Trường trả về:** Không có. `\CalcQuiet` hạ cấp các thông báo lỗi `fastcalc` xuống thành cảnh báo trong `.log`; `\CalcLoud` khôi phục chế độ báo lỗi chuẩn.

---

##### 3. `\CalcVersion`, `\CalcVersionDate` và `\CalcRequireVersion` `[MỚI]`
Tra cứu phiên bản gói `fastcalc` (dạng mở rộng được — *expandable*) và kiểm tra phiên bản tối thiểu yêu cầu.

- **Cú pháp chuẩn:**
  ```latex
  \CalcVersion
  \CalcVersionDate
  \CalcRequireVersion{<major.minor.patch>}
  ```
- **Ví dụ thực tế:**
  ```latex
  \CalcRequireVersion{0.1.0}
  Phiên bản hiện tại: \CalcVersion{} (\CalcVersionDate).
  ```

---

##### 4. `\CalcSetupPush`, `\CalcSetupPop`, `\CalcClearWorkspace` và `\CalcScopeBegin` / `\CalcScopeEnd` `[MỚI]`
Quản lý ngăn xếp cấu hình tạm thời, phạm vi cô lập đối tượng và dọn dẹp toàn bộ workspace — đối xứng với `GeoCompute`.

- **Cú pháp chuẩn:**
  ```latex
  \CalcSetupPush
  \CalcSetupPop
  \CalcScopeBegin ... \CalcScopeEnd
  \begin{CalcScope}[<tùy chọn CalcSetup>] ... \end{CalcScope}
  \CalcClearWorkspace
  ```
- **Ý nghĩa:**
  - `\CalcSetupPush` / `\CalcSetupPop`: lưu và khôi phục 3 trạng thái cấu hình toàn cục (`backend`, `on-error`, `locale`).
  - `\CalcScopeBegin` / `\CalcScopeEnd` (hoặc môi trường `CalcScope`): tự động xóa các đối tượng mới khai báo bên trong phạm vi khi kết thúc.
  - `\CalcClearWorkspace`: xóa toàn bộ đối tượng đã đăng ký trong workspace hiện tại.

- **Ví dụ thực tế:**
  ```latex
  \CalcQuiet
  \CalcGetTangents{tg}[func=f] % Thiếu at/slope/through -> chỉ cảnh báo, không dừng PDF
  \CalcIfValid{tg}{Hợp lệ}{Không đủ dữ kiện}
  \CalcLoud
  ```

---

#### 4.1.2. Quản lý Vòng đời Hàm số Cơ bản

*Đây là điểm khởi đầu bắt buộc cho mọi bài toán giải tích: khai báo hàm vào bộ nhớ một lần bằng `\CalcNewFunction`, thay đổi tham số linh hoạt bằng `\CalcSetParams` (tự động làm mới bộ nhớ đệm), và giải phóng bằng `\CalcDeleteFunction` khi không còn sử dụng.*

##### 1. `\CalcNewFunction`
Khai báo một đối tượng hàm số toán học mới và lưu vào bộ nhớ để tái sử dụng nhiều lần.

- **Cú pháp chuẩn:**
  ```latex
  \CalcNewFunction{<danh sách khóa>}
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `name` | tên định danh | *(bắt buộc)* | Tên gợi nhớ của hàm (ví dụ `f`, `g`, `ham1`). |
| `expr` | biểu thức | *(bắt buộc)* | Công thức giải tích của hàm (ví dụ `{x^3 - 3x}`). |
| `var` | tên biến | `x` | Tên biến độc lập (ví dụ `t` cho bài toán động học). |
| `params` | danh sách tên | *(rỗng)* | Danh sách tham số tự do, phân tách bằng dấu phẩy (ví dụ `m` hoặc `a,b`). |
| `domain` | chuỗi miền | *(toàn $\mathbb{R}$)* | Miền khảo sát giới hạn ban đầu nếu có (ví dụ `{-5,5}` hoặc `[-2,3)`). |

- **Đầu ra / Trường trả về:** Lưu đối tượng hàm `<name>` vào bộ nhớ (không tạo gói kết quả).
- **Ví dụ thực tế:**
  ```latex
  \CalcNewFunction{name=f, expr={(x^2 + 1)/(x - 1)}}
  \CalcNewFunction{name=fm, expr={x^3 - 3*m*x + 1}, params={m}}
  \CalcNewFunction{name=st, expr={t^3 - 6*t^2 + 9*t}, var=t}
  ```

---

##### 2. `\CalcSetParams`
Gán hoặc cập nhật giá trị cụ thể cho các tham số tự do của một hàm đã khai báo (tự động xóa bộ nhớ đệm cũ của hàm đó và các hàm phụ thuộc).

- **Cú pháp chuẩn:**
  ```latex
  \CalcSetParams{<tên hàm>}{<tham số 1 = giá trị 1, ...>}
  ```
- **Bảng Tham số & Tùy chọn:**
  - Đối số 1: Tên hàm đã tạo bằng `\CalcNewFunction`.
  - Đối số 2: Danh sách gán dạng `m = 2` hoặc `a = 1, b = -3`.
- **Đầu ra / Trường trả về:** Cập nhật giá trị tham số trực tiếp trong bộ nhớ hàm.
- **Ví dụ thực tế:**
  ```latex
  \CalcNewFunction{name=fm, expr={x^3 - 3*m*x + 1}, params={m}}
  \CalcSetParams{fm}{m=1}
  \CalcGetVariationTable{vt_m1}[func=fm]
  ```

---

##### 3. `\CalcDeleteFunction` `[Deprecated]`
Xóa bỏ một đối tượng hàm số khỏi bộ nhớ (trường hợp riêng của `\CalcClear{<tên>}`; khuyến nghị dùng `\CalcClear` hoặc `\CalcClearWorkspace`).

- **Cú pháp chuẩn:**
  ```latex
  \CalcDeleteFunction{<tên đối tượng>}
  ```
- **Bảng Tham số & Tùy chọn:** Đối số duy nhất là tên hàm/đối tượng cần xóa.
- **Đầu ra / Trường trả về:** Không có.
- **Ví dụ thực tế:**
  ```latex
  \CalcDeleteFunction{fm}
  ```

---

#### 4.1.3. Khởi tạo Hàm Biến đổi & Hàm Hợp

*Dùng khi cần dựng nhanh các hàm trị tuyệt đối ($\lvert f(x)\rvert$, $f(\lvert x\rvert)$) hoặc hàm hợp $f(u(x))$ trực tiếp từ các hàm gốc đã khai báo ở 1.2 mà không phải viết lại biểu thức phức tạp.* Mọi cập nhật tham số trên hàm gốc tự động làm mới các hàm dẫn xuất này.

##### 1. `\CalcNewTransform`
Tạo một đối tượng hàm biến đổi trị tuyệt đối từ một hàm số gốc đã có.

- **Cú pháp chuẩn:**
  ```latex
  \CalcNewTransform{name=<tên mới>, of=<hàm gốc>, op=<loại biến đổi>}
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `name` | tên định danh | *(bắt buộc)* | Tên đối tượng hàm mới. |
| `of` | tên hàm | *(bắt buộc)* | Tên hàm gốc $f(x)$ đã khai báo. |
| `op` | `abs_y` \| `abs_x` | *(bắt buộc)* | `abs_y` tạo hàm $y = \lvert f(x) \rvert$; `abs_x` tạo hàm $y = f(\lvert x \rvert)$. |

- **Đầu ra / Trường trả về:** Đối tượng dạng `transform` liên kết động với hàm gốc.
- **Ví dụ thực tế:**
  ```latex
  \CalcNewFunction{name=f, expr={x^3 - 3x}}
  \CalcNewTransform{fabs}[of=f, op=abs_y]
  \CalcGetSpecialPoints{sp_abs}[func=fabs] % Đếm ra đúng 5 cực trị của |x^3 - 3x|
  ```

---

##### 2. `\CalcNewComposite`
Tạo đối tượng hàm hợp $g(x) = f(u(x))$ từ hai hàm đã khai báo trước.

- **Cú pháp chuẩn:**
  ```latex
  \CalcNewComposite{name=<tên mới>, outer=<hàm ngoài>, inner=<hàm trong>}
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `name` | tên định danh | *(bắt buộc)* | Tên hàm hợp mới. |
| `outer` | tên hàm | *(bắt buộc)* | Hàm ngoài $f$. |
| `inner` | tên hàm | *(bắt buộc)* | Hàm lõi bên trong $u$. |

- **Đầu ra / Trường trả về:** Đối tượng dạng `composite` (tự động áp dụng quy tắc đạo hàm hàm hợp khi tính toán).
- **Ví dụ thực tế:**
  ```latex
  \CalcNewFunction{name=f, expr={x^3 - 3x}}
  \CalcNewFunction{name=u, expr={x^2 - 2x}}
  \CalcNewComposite{fu}[outer=f, inner=u]
  ```

---

#### 4.1.4. Khởi tạo Hàm Nội suy, Gấp khúc & Tích lũy

*Phục vụ các bài toán đọc đồ thị khái niệm (AP/IB/THPT) khi đề bài không cho công thức đại số mà chỉ cho bảng điểm/độ dốc hoặc đồ thị của $f'(x)$.* Bạn thường dựng đồ thị $f'(x)$ bằng `\CalcNewPolyline` hoặc `\CalcNewSpline`, sau đó truyền vào `\CalcNewAccumulation` để khôi phục nguyên hàm $f(x)$.

##### 1. `\CalcNewSpline`
Tạo một hàm số trơn $C^1$ không cần công thức đại số, dựa trên danh sách các nút nội suy Hermite bậc 3 gồm hoành độ, tung độ và hệ số góc tiếp tuyến $(x_k, y_k, m_k)$.

- **Cú pháp chuẩn:**
  ```latex
  \CalcNewSpline{<tên>}[knots={{x1,y1,m1}, {x2,y2,m2}, ...}]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `name` | tên định danh | *(bắt buộc)* | Tên hàm spline mới. |
| `knots` | danh sách bộ 3 | *(bắt buộc)* | Các điểm nút `{{x1, y1, m1}, {x2, y2, m2}, ...}` với $x_1 < x_2 < \dots$ và $m_k = f'(x_k)$. |

- **Đầu ra / Trường trả về:** Đối tượng dạng `spline`, có thể dùng ngay cho `\CalcGetCurvePath`, `\CalcGetVariationTable`, v.v.
- **Ví dụ thực tế:**
  ```latex
  \CalcNewSpline{spfn}[knots={{-2,0,3}, {0,2,0}, {2,0,-3}}]
  \CalcGetCurvePath{cp_sp}[func=spfn, range={-2,2}, samples=50]
  ```

---

##### 2. `\CalcNewPolyline`
Tạo một hàm gấp khúc nối các đỉnh bằng đoạn thẳng (thường dùng mô tả đồ thị $f'(x)$ cho trước trong các bài toán đọc đồ thị AP/IB/THPT).

- **Cú pháp chuẩn:**
  ```latex
  \CalcNewPolyline{<tên>}[vertices={{x1,y1}, {x2,y2}, ...}]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `name` | tên định danh | *(bắt buộc)* | Tên hàm gấp khúc mới. |
| `vertices` | danh sách cặp | *(bắt buộc)* | Danh sách đỉnh `{{x1, y1}, {x2, y2}, ...}` theo thứ tự $x$ tăng dần. |

- **Đầu ra / Trường trả về:** Đối tượng dạng `piecewise_linear`.
- **Ví dụ thực tế:**
  ```latex
  \CalcNewPolyline{df}[vertices={{-2,-2}, {0,2}, {2,0}, {4,2}}]
  ```

---

##### 3. `\CalcNewAccumulation`
Tạo hàm tích phân tích lũy $f(x) = y_0 + \int_{x_0}^x g(t)\,dt$ từ một hàm $g$ đã có (chuyên dùng phục dựng $f(x)$ khi biết đồ thị đạo hàm $g(x) = f'(x)$).

- **Cú pháp chuẩn:**
  ```latex
  \CalcNewAccumulation{<tên>}[of=<hàm g>, x0=<x0>, y0=<y0>]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `name` | tên định danh | *(bắt buộc)* | Tên hàm tích lũy mới. |
| `of` | tên hàm | *(bắt buộc)* | Tên hàm dưới dấu tích phân $g$. |
| `x0` | số thực | `0` | Cận dưới $x_0$ của tích phân. |
| `y0` | số thực | `0` | Giá trị ban đầu $f(x_0) = y_0$. |

- **Đầu ra / Trường trả về:** Đối tượng dạng `accumulation`.
- **Ví dụ thực tế:**
  ```latex
  \CalcNewPolyline{df}[vertices={{-2,-2}, {0,2}, {2,0}}]
  \CalcNewAccumulation{fx}[of=df, x0=0, y0=1]
  \CalcGetCurvePath{cp_fx}[func=fx, range={-2,2}, samples=60]
  ```

---

#### 4.1.5. Khởi tạo Đối tượng Hình học Giải tích

*Dùng để khai báo ba đường bậc hai chuẩn tắc (Elip, Hypebol, Parabol) vào bộ nhớ.* Sau khi khai báo bằng `\CalcNewConic`, bạn gọi `\CalcGetConic` (Nhóm 3.3) để lấy tiêu điểm, tâm sai và tọa độ vẽ.

##### 1. `\CalcNewConic`
Khai báo một trong ba đường Conic chuẩn tắc (Elip, Hypebol, Parabol) trong mặt phẳng tọa độ.

- **Cú pháp chuẩn:**
  ```latex
  \CalcNewConic{<tên>}[type=<ellipse|hyperbola|parabola>, ...]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `name` | tên định danh | *(bắt buộc)* | Tên đối tượng Conic. |
| `type` | `ellipse` \| `hyperbola` \| `parabola` | *(bắt buộc)* | Loại đường Conic. |
| `a` | số dương | `1` | Bán trục lớn (Elip) hoặc nửa trục thực (Hypebol). |
| `b` | số dương | `1` | Bán trục nhỏ (Elip) hoặc nửa trục ảo (Hypebol). |
| `p` | số thực $\neq 0$ | `1` | Tham số tiêu của Parabol ($y^2 = 2px$ hoặc $x^2 = 2py$). |
| `center` | `{xC, yC}` | `{0, 0}` | Tọa độ tâm (Elip, Hypebol) hoặc đỉnh (Parabol). |
| `axis` | `x` \| `y` | `x` | Trục chính/trục đối xứng song song với $Ox$ (`x`) hoặc $Oy$ (`y`). |

- **Đầu ra / Trường trả về:** Đối tượng Conic lưu trong bộ nhớ để truy vấn bằng `\CalcGetConic`.
- **Ví dụ thực tế:**
  ```latex
  \CalcNewConic{el}[type=ellipse, a=5, b=3, center={0,0}, axis=x]
  ```

---

#### 4.1.6. Khởi tạo Hàm Nhiều Công thức, Tham số, Cực & Đường Ẩn `[MỚI]`

*Mở rộng hệ đối tượng cho hàm phân mảnh nhiều công thức, đường cong tham số, tọa độ cực và đường cong ẩn $F(x,y)=0$.*

##### 1. `\CalcNewPiecewise` & `\CalcAddBranch` `[MỚI]`
Khai báo hoặc bổ sung nhánh cho hàm số nhiều công thức theo từng miền điều kiện (`<`, `<=`, `>`, `>=`, `==`, `otherwise`).

- **Cú pháp chuẩn:**
  ```latex
  \CalcNewPiecewise{<tên>}[branches={{cond={<điều kiện>}, expr={<biểu thức>}}, ...}]
  \CalcAddBranch{func=<tên>, cond={<điều kiện>}, expr={<biểu thức>}}
  ```
- **Bảng Tham số & Tùy chọn:**
  - `name` / `func`: Tên đối tượng hàm nhiều công thức.
  - `branches`: Danh sách các nhánh `{cond={...}, expr={...}}`.
  - `cond`: Điều kiện miền (ví dụ `x < 0`, `0 <= x <= 2`, `x > 2`, `otherwise`).
  - `expr`: Biểu thức toán học hợp lệ trên miền đó.
- **Đầu ra / Trường trả về:** Đối tượng `piecewise` kèm danh sách điểm nối `pw_junctions`.
- **Ví dụ thực tế:**
  ```latex
  \CalcNewPiecewise{pw}[branches={{cond={x < 0}, expr={x^2 + 1}}, {cond={x >= 0}, expr={2*x - 1}}}
  ]
  ```

---

##### 2. `\CalcNewParametric`, `\CalcNewPolar` & `\CalcNewImplicit` `[MỚI]`
Khai báo đường cong tham số $(x(t), y(t))$, đường cong tọa độ cực $r = f(\theta)$, hoặc đường cong ẩn $F(x, y) = 0$.

- **Cú pháp chuẩn:**
  ```latex
  \CalcNewParametric{<tên>}[x={<x(t)>}, y={<y(t)>}, t-range={a, b}]
  \CalcNewPolar{<tên>}[r={<r(t)>}, theta-range={a, b}]
  \CalcNewImplicit{<tên>}[eq={<F(x,y)>}]
  ```
- **Bảng Tham số & Tùy chọn:**
  - `name`: Tên đối tượng.
  - `x`, `y` (`Parametric`): Biểu thức theo biến `t`; `t-range={a, b}` (mặc định `{0, 6.283185}`).
  - `r` (`Polar`): Biểu thức theo biến `t` ($\theta$); `theta-range={a, b}` (mặc định `{0, 6.283185}`).
  - `eq` (`Implicit`): Biểu thức $F(x, y)$ (ví dụ `x^2 + y^2 - 4`).
- **Đầu ra / Trường trả về:** Đối tượng `parametric` / `polar` / `implicit` sẵn sàng vẽ bằng `\CalcDraw`.
- **Ví dụ thực tế:**
  ```latex
  \CalcNewParametric{cyc}[x={t - sin(t)}, y={1 - cos(t)}, t-range={0, 6.28318}]
  \CalcNewPolar{rose}[r={cos(3*t)}, theta-range={0, 3.14159}]
  \CalcNewImplicit{circ}[eq={x^2 + y^2 - 4}]
  ```

---

##### 3. `\CalcSetLocale` & `\CalcClear` `[MỚI]`
Cấu hình bản địa hóa định dạng số (`vi` dùng dấu `,`, `en` dùng dấu `.`) và giải phóng bộ nhớ các đối tượng không còn dùng.

- **Cú pháp chuẩn:**
  ```latex
  \CalcSetLocale{vi|en}
  \CalcClear{<tên1, tên2, ...>}
  ```
- **Bảng Tham số & Tùy chọn:** `vi` hoặc `en` cho `\CalcSetLocale`; danh sách tên hàm cách nhau bằng dấu phẩy cho `\CalcClear`.
- **Đầu ra / Trường trả về:** Cập nhật locale toàn cục hoặc xóa đối tượng khỏi registry.
- **Ví dụ thực tế:**
  ```latex
  \CalcSetLocale{vi}
  \CalcClear{cyc, rose}
  ```

---

---

### 4.2. Khảo sát Hàm số & Giải tích Cơ bản

#### 4.2.1. Tập xác định, Tiệm cận & Điểm đặc biệt

*Cụm lệnh này trích xuất các đặc trưng khung xương của đồ thị hàm số trước khi vẽ hoặc lập bảng.* Kết quả của `\CalcGetSpecialPoints` có thể đưa thẳng sang `\CalcDrawSpecialPoints` (Nhóm 5.3) để chấm điểm cực trị và nghiệm trên hình vẽ.

##### 1. `\CalcGetDomain`
Tìm tập xác định (dưới dạng hợp các khoảng) và danh sách các điểm loại trừ/gián đoạn của hàm số.

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetDomain{<id>}[func=<hàm>[, range={a,b}]]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `func` | tên hàm | *(bắt buộc)* | Tên hàm số cần tìm tập xác định. |
| `range` | `{a, b}` | *(miền của hàm)* | Khoảng giới hạn khảo sát (bắt buộc nếu là hàm lượng giác tuần hoàn). |

- **Đầu ra / Các trường dữ liệu trả về (`Fields`):**
  - Trường đơn: `func` (tên hàm).
  - Danh sách `intervals` (các khoảng xác định): mỗi bản ghi có `min_val`, `max_val`, `min_closed` (`true`/`false`), `max_closed` (`true`/`false`).
  - Danh sách `excluded` (các điểm bị loại): mỗi bản ghi có `x_val`, `x_display`, `kind` (`pole`, `removable`, `excluded`).
- **Ví dụ thực tế:**
  ```latex
  \CalcNewFunction{name=f, expr={sqrt(x - 1)/(x - 3)}}
  \CalcGetDomain{dom}[func=f]
  Số khoảng xác định: \CalcCountRecords{dom}{intervals}.
  ```

---

##### 2. `\CalcGetAsymptotes`
Tự động phát hiện toàn bộ đường tiệm cận đứng, tiệm cận ngang, tiệm cận xiên và tâm đối xứng (giao điểm 2 tiệm cận nếu có).

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetAsymptotes{<id>}[func=<hàm>[, range={a,b}]]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `func` | tên hàm | *(bắt buộc)* | Tên hàm số cần tìm tiệm cận. |
| `range` | `{a, b}` | *(miền của hàm)* | Giới hạn vùng quét tiệm cận đứng (nếu cần). |

- **Đầu ra / Các trường dữ liệu trả về (`Fields`):**
  - Trường đơn: `func`, `center_x`, `center_y` (tọa độ tâm đối xứng; rỗng nếu không xác định).
  - Danh sách `vertical` (tiệm cận đứng $x = x_0$): `x_val`, `x_display`, `side_left`, `side_right` (giới hạn trái/phải `+infinity` hoặc `-infinity`).
  - Danh sách `horizontal` (tiệm cận ngang $y = y_0$): `y_val`, `y_display`, `side` (`plus`, `minus`, hoặc `both`).
  - Danh sách `oblique` (tiệm cận xiên $y = ax + b$): `a_val`, `b_val`, `a_display`, `b_display`, `side`.
- **Ví dụ thực tế:**
  ```latex
  \CalcNewFunction{name=h, expr={(x^2 + 1)/(x - 1)}}
  \CalcGetAsymptotes{as}[func=h]
  \CalcMapRecords{as}{oblique}{TCX: $y = \CalcField{a_display}x + \CalcField{b_display}$}
  ```

---

##### 3. `\CalcGetSpecialPoints`
Tìm tất cả các điểm đặc biệt trên đồ thị: giao điểm với trục tung $Oy$, nghiệm $f(x)=0$ (giao trục $Ox$), cực đại/cực tiểu và điểm uốn.

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetSpecialPoints{<id>}[func=<hàm>[, range={a,b}]]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `func` | tên hàm | *(bắt buộc)* | Tên hàm số cần khảo sát. |
| `range` | `{a, b}` | *(miền của hàm)* | Khoảng tìm điểm đặc biệt (bắt buộc cho hàm tuần hoàn như `sin`, `cos`). |

- **Đầu ra / Các trường dữ liệu trả về (`Fields`):**
  - Trường đơn: `func`, `y_intercept` (giá trị $f(0)$ hoặc rỗng nếu $0$ ngoài tập xác định), `converged` (`true`/`false`).
  - Danh sách `zeros` (nghiệm $f(x)=0$): `x_val`, `x_display`, `parity` (`odd`/`even`), `exact` (`true`/`false`).
  - Danh sách `extrema` (cực trị): `x_val`, `x_display`, `y_val`, `y_display`, `kind` (`local_maximum`/`local_minimum`).
  - Danh sách `inflections` (điểm uốn): `x_val`, `x_display`, `y_val`, `y_display`.
- **Ví dụ thực tế:**
  ```latex
  \CalcNewFunction{name=f, expr={x^3 - 3x}}
  \CalcGetSpecialPoints{sp}[func=f]
  Giao với trục tung: $(0; \CalcGet{sp}{y_intercept})$.
  ```

---

#### 4.2.2. Bảng biến thiên, Bảng giá trị & Quỹ đạo Đồ thị

*Dùng cụm lệnh này để tổng hợp toàn bộ dữ liệu biến thiên và tọa độ điểm rời rạc phục vụ trình bày lời giải hoặc vẽ hình.* Payload từ `\CalcGetVariationTable` được truyền thẳng vào `\CalcTkzTab` (Nhóm 6.1), còn `\CalcGetCurvePath` truyền thẳng vào `\CalcDrawCurves` (Nhóm 5.1).

##### 1. `\CalcGetVariationTable`
Tính toán toàn bộ cấu trúc dữ liệu Bảng biến thiên 3 hàng (mốc $x$, dấu đạo hàm $f'(x)$, giá trị/giới hạn $f(x)$ và tùy chọn độ lồi/lõm).

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetVariationTable{<id>}[func=<hàm>[, range={a,b}, with-concavity=true]]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `func` | tên hàm | *(bắt buộc)* | Tên hàm số cần lập bảng biến thiên. |
| `range` | `{a, b}` | *(toàn miền)* | Cắt bảng biến thiên về đoạn `[a, b]` (cũng nhận alias `domain-crop`). |
| `with-concavity` | `true` \| `false` | `false` | Nếu `true`, tính thêm dấu đạo hàm cấp 2 (`concave_up`/`concave_down`) và điểm uốn. |

- **Đầu ra / Các trường dữ liệu trả về (`Fields`):**
  - Trường đơn: `func`.
  - Danh sách `nodes` (các mốc cột): `index`, `x_val`, `x_display`, `node_type`, `fprime_state` (`0`, `undefined`, ...), `f_val`, `f_display`, `continuity`, `limit_left_val`, `limit_right_val`, `is_inflection`.
  - Danh sách `intervals` (các khoảng giữa 2 mốc): `left_index`, `right_index`, `is_defined`, `fprime_sign` (`+1`, `-1`, `0`), `monotonicity` (`strictly_increasing`, `strictly_decreasing`, ...), `concavity`.
- **Ví dụ thực tế:**
  ```latex
  \CalcGetVariationTable{vt}[func=f]
  \CalcTkzTab{vt} % Truyền thẳng sang tkz-tab driver để vẽ bảng
  ```

---

##### 2. `\CalcGetValueTable`
Lập bảng giá trị $(x_i, f(x_i))$ tại một danh sách hoành độ cho trước hoặc theo khoảng chia đều.

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetValueTable{<id>}[func=<hàm>, x-list={x1,x2,...}]
  % hoặc dùng bước nhảy đều:
  \CalcGetValueTable{<id>}[func=<hàm>, from=<a>, to=<b>, step=<h>]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `func` | tên hàm | *(bắt buộc)* | Tên hàm cần tính bảng giá trị. |
| `x-list` | danh sách số | *(rỗng)* | Danh sách các giá trị $x$ cụ thể (nếu dùng khóa này thì không cần `from`/`to`/`step`). |
| `from`, `to` | số thực | *(rỗng)* | Cận đầu và cận cuối khi sinh bảng theo bước nhảy. |
| `step` | số dương | `1` | Bước nhảy $\Delta x$ giữa hai giá trị liên tiếp. |

- **Đầu ra / Các trường dữ liệu trả về (`Fields`):**
  - Trường đơn: `func`.
  - Danh sách `rows`: mỗi dòng chứa `x_val`, `y_val`, `y_display`.
- **Ví dụ thực tế:**
  ```latex
  \CalcNewFunction{name=d1, expr={2x - 1}}
  \CalcGetValueTable{tb}[func=d1, x-list={-1, 0, 1, 2}]
  \CalcMapRecords{tb}{rows}{($\CalcField{x_val}; \CalcField{y_display}$) }
  ```

---

##### 3. `\CalcGetCurvePath`
Sinh chuỗi tọa độ điểm rời rạc của đồ thị hàm số (tự động chia nhánh tại tiệm cận đứng và cắt gọn theo biên dọc `y-clip`), sẵn sàng để vẽ bằng `TikZ`.

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetCurvePath{<id>}[func=<hàm>, range={a,b}[, samples=100, adaptive=true, y-clip=100]]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `func` | tên hàm | *(bắt buộc)* | Tên hàm số (hoặc `spline`, `polyline`, `accumulation`, `transform`). |
| `range` | `{a, b}` | *(miền của hàm)* | Miền $x$ cần vẽ đồ thị. |
| `samples` | số nguyên | `100` | Số lượng điểm lấy mẫu cơ sở. |
| `adaptive` | `true` \| `false` | `true` | Tự động tăng mật độ điểm ở vùng cong gắt. |
| `y-clip` | số dương | `100` | Ngưỡng cắt giá trị $\lvert y \rvert$ quá lớn gần tiệm cận đứng. |

- **Đầu ra / Các trường dữ liệu trả về (`Fields`):**
  - Trường đơn: `func`.
  - Danh sách `curves`: mỗi phần tử có `id`, `role`, và `branches` (danh sách các nhánh liên tục chứa chuỗi tọa độ `{x}{y}`).
- **Ví dụ thực tế:**
  ```latex
  \CalcGetCurvePath{cp}[func=f, range={-3,3}, samples=80]
  ```

---

#### 4.2.3. Tiếp tuyến, Tương giao Đường thẳng & Cực trị Toàn cục

*Giải quyết nhóm bài toán tương tác hình học (viết phương trình tiếp tuyến, xét vị trí tương đối giữa 2 đường thẳng) và tìm GTLN/GTNN trên một khoảng/đoạn cụ thể.*

##### 1. `\CalcGetTangents`
Tìm phương trình các tiếp tuyến của đồ thị hàm số theo một trong ba dạng chuẩn: tại điểm có hoành độ $x_0$, biết trước hệ số góc $k$, hoặc đi qua một điểm $A(x_A; y_A)$ cho trước.

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetTangents{<id>}[func=<hàm>, at=<x0>]
  \CalcGetTangents{<id>}[func=<hàm>, slope=<k>]
  \CalcGetTangents{<id>}[func=<hàm>, through={xA, yA}[, range={a,b}]]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `func` | tên hàm | *(bắt buộc)* | Tên hàm số gốc. |
| `at` | số thực | *(rỗng)* | Hoành độ tiếp điểm $x_0$ (Dạng 1). |
| `slope` | số thực | *(rỗng)* | Hệ số góc $k$ của tiếp tuyến (Dạng 2). |
| `through` | `{xA, yA}` | *(rỗng)* | Tọa độ điểm $A$ mà tiếp tuyến đi qua (Dạng 3). |
| `range` | `{a, b}` | *(miền của hàm)* | Khoảng quét tìm tiếp điểm cho Dạng 2 & Dạng 3. |

- **Đầu ra / Các trường dữ liệu trả về (`Fields`):**
  - Trường đơn: `func`, `count` (số tiếp tuyến tìm được).
  - Danh sách `tangents`: mỗi tiếp tuyến $y = ax + b$ tại $(x_0; y_0)$ gồm `x_val`, `y_val`, `slope_val` ($a$), `intercept_val` ($b$).
- **Ví dụ thực tế:**
  ```latex
  \CalcGetTangents{tg}[func=f, through={0, 2}, range={-5,5}]
  Số tiếp tuyến kẻ qua $A(0;2)$: \CalcGet{tg}{count}.
  ```

---

##### 2. `\CalcGetLineRelation`
Xác định vị trí tương đối giữa hai đường thẳng (song song, trùng nhau, cắt nhau, vuông góc) bằng tính toán chính xác và trả về tọa độ giao điểm nếu cắt nhau.

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetLineRelation{<id>}[first=<đường 1>, second=<đường 2>]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `first` | tên hàm | *(bắt buộc)* | Tên hàm bậc nhất thứ nhất (cũng có thể dùng khóa `func`). |
| `second` | tên hàm | *(bắt buộc)* | Tên hàm bậc nhất thứ hai. |

- **Đầu ra / Các trường dữ liệu trả về (`Fields`):**
  - Trường đơn: `relation` (`intersecting` \| `parallel` \| `coincident`), `perpendicular` (`true` \| `false`), và nếu cắt nhau có thêm tọa độ giao điểm `x_val`, `y_val`, `x_display`, `y_display`.
- **Ví dụ thực tế:**
  ```latex
  \CalcNewFunction{name=d1, expr={2x + 1}}
  \CalcNewFunction{name=d2, expr={-0.5x + 3}}
  \CalcGetLineRelation{rel}[first=d1, second=d2]
  Vị trí: \CalcGet{rel}{relation}, vuông góc: \CalcGet{rel}{perpendicular}.
  ```

---

##### 3. `\CalcGetOptimum`
Tìm giá trị lớn nhất (GTLN) và giá trị nhỏ nhất (GTNN) của hàm số trên một đoạn đóng $[a; b]$ hoặc khoảng mở $(a; b)$.

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetOptimum{<id>}[func=<hàm>, range={a,b}[, closed=true]]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `func` | tên hàm | *(bắt buộc)* | Tên hàm mục tiêu. |
| `range` | `{a, b}` | *(miền của hàm)* | Khoảng/đoạn xét cực trị toàn cục (cũng chấp nhận `from`, `to` hoặc `on`). |
| `closed` | `true` \| `false` | `true` | `true` cho đoạn đóng $[a; b]$; `false` cho khoảng mở $(a; b)$. |

- **Đầu ra / Các trường dữ liệu trả về (`Fields`):**
  - Trường đơn: `func`, `max_val`, `max_at` (hoành độ đạt GTLN), `max_attained` (`true`/`false`), `min_val`, `min_at`, `min_attained` (`true`/`false`).
- **Ví dụ thực tế:**
  ```latex
  \CalcGetOptimum{opt}[func=f, range={-2, 3}, closed=true]
  $\max_{[-2;3]} f = \CalcGet{opt}{max_val}$ tại $x = \CalcGet{opt}{max_at}$.
  ```

---

#### 4.2.4. Nhận diện Cấu trúc Đại số & Đạo hàm

*Cung cấp cái nhìn tổng quan về họ hàm số, tính chẵn/lẻ và công thức LaTeX tường minh của đạo hàm $f'(x)$ để chèn trực tiếp vào bước đầu tiên của lời giải tự luận.*

##### 1. `\CalcGetSummary`
Trả về thông tin phân loại đại số, tính chẵn/lẻ và biểu thức LaTeX của đạo hàm cấp 1 $f'(x)$.

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetSummary{<id>}[func=<hàm>]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):** `func` (tên hàm, bắt buộc).
- **Đầu ra / Các trường dữ liệu trả về (`Fields`):**
  - Trường đơn: `func`, `class` (`linear`, `polynomial`, `rational`, `algebraic`, `trig`, `exp_log`, `mixed`), `parity` (`even`, `odd`, `neither`), `derivative_tex` (chuỗi công thức LaTeX của $f'(x)$).
- **Ví dụ thực tế:**
  ```latex
  \CalcGetSummary{sum}[func=f]
  Đạo hàm: $f'(x) = \CalcGet{sum}{derivative_tex}$.
  ```

---

#### 4.2.5. Giới hạn, Liên tục, Khả vi, Độ cong, Đối xứng & Giao 2 Đồ thị `[MỚI]`

*Mở rộng phân tích giải tích: tính giới hạn, xét liên tục/khả vi tại điểm nối hàm nhiều công thức, độ cong $f''$, tính chẵn/lẻ và giao điểm hai đường cong bất kỳ.*

##### 1. `\CalcGetLimit` `[MỚI]`
Tính giới hạn $\lim_{x \to x_0^\pm} f(x)$ hoặc $\lim_{x \to \pm\infty} f(x)$.

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetLimit{<id>}[func=<tên>, at=<x0|inf|-inf>, dir=<+|-|both>]
  ```
- **Bảng Tham số & Tùy chọn:** `func` (bắt buộc), `at` (số thực hoặc `inf`/`-inf`, mặc định `0`), `dir` (`+`, `-`, `both`, mặc định `both`).
- **Đầu ra / Trường trả về:** `val`, `display` (có thể là `+infinity`/`-infinity`/`undefined`), `exists` (`true`|`false`).
- **Ví dụ thực tế:**
  ```latex
  \CalcGetLimit{lim_inf}[func=h, at=inf]
  \CalcGet{lim_inf}{display}
  ```

---

##### 2. `\CalcGetContinuity` & `\CalcGetDifferentiability` `[MỚI]`
Kiểm tra tính liên tục và khả vi tại các điểm chuyển công thức (`pw_junctions`) của hàm `piecewise`.

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetContinuity{<id>}[func=<tên piecewise>]
  \CalcGetDifferentiability{<id>}[func=<tên piecewise>]
  ```
- **Bảng Tham số & Tùy chọn:** `func` (tên hàm `piecewise`).
- **Đầu ra / Trường trả về:** Danh sách `junctions`:
  - `Continuity`: `x_val`, `x_display`, `left_limit`, `right_limit`, `value`, `kind` (`continuous` | `removable` | `jump` | `infinite`).
  - `Differentiability`: `x_val`, `x_display`, `left_deriv`, `right_deriv`, `kind` (`differentiable` | `corner` | `discontinuous`).
- **Ví dụ thực tế:**
  ```latex
  \CalcGetContinuity{pwc}[func=pw]
  \CalcGet{pwc}{junctions[1].kind}
  ```

---

##### 3. `\CalcGetConcavity`, `\CalcGetSymmetry`, `\CalcGetCurveIntersections` & `\CalcGetInverse` `[MỚI]`
Xét khoảng lồi/lõm theo dấu $f''(x)$, nhận diện tính chẵn/lẻ, tìm giao điểm giữa 2 hàm bất kỳ và xuất quỹ đạo hàm ngược $f^{-1}$.

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetConcavity{<id>}[func=<tên>, range={a, b}]
  \CalcGetSymmetry{<id>}[func=<tên>, range={a, b}]
  \CalcGetCurveIntersections{<id>}[f1=<hàm 1>, f2=<hàm 2>, range={a, b}]
  \CalcGetInverse{<id>}[func=<tên>, range={a, b}]
  ```
- **Bảng Tham số & Tùy chọn:** `func` / `f1`, `f2`; `range={a, b}` (mặc định `{-5, 5}` hoặc `{-2, 2}` cho `Inverse`).
- **Đầu ra / Trường trả về:**
  - `Concavity`: danh sách `intervals` (`min_val`, `max_val`, `kind` = `concave_up` | `concave_down` | `linear`).
  - `Symmetry`: `kind` (`even` | `odd` | `none`), `axis_x`.
  - `CurveIntersections`: danh sách `intersections` (`x_val`, `y_val`, `x_display`, `y_display`).
  - `Inverse`: payload `CurvePath` phản xạ qua $y = x$ (`curves` với `role = inverse`).
- **Ví dụ thực tế:**
  ```latex
  \CalcGetCurveIntersections{ci}[f1=p, f2=q, range={-3, 4}]
  \CalcCountRecords{ci}{intersections}
  ```

---

---

### 4.3. Giải tích Nâng cao, Hình học & Ứng dụng

#### 4.3.1. Ứng dụng Hình học của Tích phân

*Dùng cho các bài toán tính diện tích hình phẳng, thể tích vật thể tròn xoay và độ dài cung cong.* Đầu ra của `\CalcGetArea` nối trực tiếp với `\CalcDrawRegion` (Nhóm 5.2) để tô màu miền, còn đầu ra của `\CalcGetSolid` nối trực tiếp với `\CalcProjectionBuild` (Nhóm 7.1) để dựng hình chiếu 3D.

##### 1. `\CalcGetArea`
Tính diện tích hình phẳng giới hạn bởi hai đường cong $y = f(x)$, $y = g(x)$ trên $[a; b]$ và xuất chuỗi đa giác khép kín của từng miền con để tô màu.

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetArea{<id>}[upper=<f>, lower=<g>, from=<a>, to=<b>]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `upper` | tên hàm | *(bắt buộc)* | Hàm thứ nhất $f(x)$ (có thể cắt hàm thứ hai bên trong $(a, b)$). |
| `lower` | tên hàm | *(hàm $0$)* | Hàm thứ hai $g(x)$; nếu bỏ trống mặc định tính diện tích với trục hoành $y = 0$. |
| `from`, `to` | số thực | *(bắt buộc)* | Hai cận tích phân $a$ và $b$. |

- **Đầu ra / Các trường dữ liệu trả về (`Fields`):**
  - Trường đơn: `upper`, `lower`, `from`, `to`, `area_val`, `area_display`, `exact`, `count` (số miền con tách bởi giao điểm).
  - Danh sách `regions`: mỗi miền con gồm `x_from`, `x_to`, `area_val`, `sign`, `points` (chuỗi tọa độ đa giác khép kín).
- **Ví dụ thực tế:**
  ```latex
  \CalcNewFunction{name=p1, expr={x^2}}
  \CalcNewFunction{name=p2, expr={2x + 3}}
  \CalcGetArea{ar}[upper=p2, lower=p1, from=-1, to=3]
  Diện tích $S = \CalcGet{ar}{area_display}$.
  ```

---

##### 2. `\CalcGetSolid`
Tính thể tích khối tròn xoay theo phương pháp Đĩa (Disk), Vòng đệm (Washer) hoặc Vỏ trụ (Cylindrical Shell) và xuất tọa độ lát cắt.

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetSolid{<id>}[outer=<f>[, inner=<g>], axis=<y=k|x=h>, method=<disk|washer|shell>, from=<a>, to=<b>[, sections=5]]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `outer` | tên hàm | *(bắt buộc)* | Hàm biên ngoài $f(x)$ (bán kính ngoài hoặc chiều cao trên). |
| `inner` | tên hàm | *(rỗng)* | Hàm biên trong $g(x)$ (dùng cho vòng đệm hoặc giữa 2 đường cong). |
| `axis` | `y=<k>` \| `x=<h>` | `y=0` | Trục quay: `y=0` (trục $Ox$), `y=k`, `x=0` (trục $Oy$), hoặc `x=h`. |
| `method` | `disk` \| `washer` \| `shell` | *(tự chọn theo `axis`)* | Mặc định `disk` khi quay quanh `y=k` và `shell` khi quay quanh `x=h`. |
| `from`, `to` | số thực | *(bắt buộc)* | Cận tích phân $a, b$. |
| `sections` | số nguyên | `5` | Số lát cắt đại diện cần xuất để dựng hình chiếu 3D. |

- **Đầu ra / Các trường dữ liệu trả về (`Fields`):**
  - Trường đơn: `method`, `axis_kind`, `axis_value`, `volume_val`, `volume_display`, `exact`, `from`, `to`, `slice_roles`.
  - Danh sách `slices`: mỗi lát cắt có `x_val`, `p_val`, `q_val` (đầu mút bán kính/chiều cao).
- **Ví dụ thực tế:**
  ```latex
  \CalcGetSolid{sol}[outer=p1, axis={y=0}, method=disk, from=0, to=2, sections=6]
  Thể tích $V = \CalcGet{sol}{volume_display}$.
  ```

---

##### 3. `\CalcGetArcLength`
Tính độ dài cung cong $L = \int_a^b \sqrt{1 + [f'(x)]^2}\,dx$ và tùy chọn diện tích mặt tròn xoay quanh trục $Ox$.

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetArcLength{<id>}[func=<hàm>, from=<a>, to=<b>[, surface=true]]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `func` | tên hàm | *(bắt buộc)* | Tên hàm số cần đo độ dài cung. |
| `from`, `to` | số thực | *(bắt buộc)* | Hai cận $a, b$. |
| `surface` | `true` \| `false` | `false` | Nếu `true`, tính thêm diện tích mặt tròn xoay quanh trục $Ox$. |

- **Đầu ra / Các trường dữ liệu trả về (`Fields`):**
  - Trường đơn: `func`, `from`, `to`, `length_val`, `length_display`, `has_surface` (và `surface_val`, `surface_display` khi `surface=true`).
- **Ví dụ thực tế:**
  ```latex
  \CalcGetArcLength{arc}[func=p1, from=0, to=1, surface=true]
  Độ dài cung: $\CalcGetFP{arc}{length_val}$.
  ```

---

#### 4.3.2. Bài toán Chứa Tham số & Biện luận Nghiệm

*Phục vụ hai bài toán đặc trưng nhất của chương trình Toán THPT Việt Nam: biện luận số nghiệm phương trình $f(x) = \alpha m + \beta$ theo cực trị và giải tự động điều kiện tham số $m$ (đơn điệu, cực trị, tiệm cận).*

##### 1. `\CalcGetParametricAnalysis`
Tự động biện luận số nghiệm của phương trình $f(x) = \alpha m + \beta$ theo tham số $m$ dựa trên các mốc cực trị và tiệm cận ngang.

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetParametricAnalysis{<id>}[func=<hàm>[, rhs={alpha, beta}, range={a,b}]]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `func` | tên hàm | *(bắt buộc)* | Tên hàm vế trái $f(x)$. |
| `rhs` | `{alpha, beta}` | `{1, 0}` | Hệ số vế phải $\alpha m + \beta$ (mặc định `{1, 0}` tức là $f(x) = m$). |
| `range` | `{a, b}` | *(toàn miền)* | Khoảng $x$ yêu cầu có nghiệm. |

- **Đầu ra / Các trường dữ liệu trả về (`Fields`):**
  - Trường đơn: `func`, `param`.
  - Danh sách `records`: mỗi bản ghi phân hoạch có `type` (`interval` \| `point`), `num_solutions`, kèm `range_min`/`range_max` (nếu là khoảng) hoặc `value` (nếu là điểm biên) và `details`.
- **Ví dụ thực tế:**
  ```latex
  \CalcGetParametricAnalysis{pa}[func=f]
  \CalcMapRecords{pa}{records}{Loại \CalcField{type}: \CalcField{num_solutions} nghiệm; }
  ```

---

##### 2. `\CalcGetParamCondition`
Giải tự động bài toán tìm tập giá trị của một tham số (như $m$) để hàm số thỏa mãn điều kiện khảo sát (đơn điệu, số cực trị, hệ thức Viète cực trị, tam giác cực trị, tiệm cận...).

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetParamCondition{<id>}[func=<hàm>, param=<m>, condition=<mẫu điều kiện>[, <tùy chọn bổ sung>]]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `func` | tên hàm | *(bắt buộc)* | Tên hàm chứa đúng 1 tham số tự do. |
| `param` | tên tham số | *(tự nhận)* | Tên tham số cần giải (ví dụ `m`). |
| `condition` | chuỗi mã | *(bắt buộc)* | Gồm: `monotone_on_R`, `monotone_on_domain`, `monotone_on_interval`, `extrema_count`, `extrema_position`, `extrema_relation`, `extrema_triangle`, `vertical_asymptote_count`, `asymptote_rectangle_area`. |
| `direction` | `increasing` \| `decreasing` | `increasing` | Chiều đơn điệu (cho nhóm `monotone_*`). |
| `on` | `{a, b}` | *(rỗng)* | Khoảng/đoạn xét đơn điệu (cho `monotone_on_interval`). |
| `count` | số nguyên | *(rỗng)* | Số lượng cực trị hoặc số tiệm cận đứng yêu cầu. |
| `relation` | biểu thức | *(rỗng)* | Hệ thức cực trị (cho `extrema_relation`, dùng `x1`, `x2`) hoặc vị trí (cho `extrema_position`). |
| `shape` | `right_isosceles` \| `equilateral` \| `area` | *(rỗng)* | Dạng tam giác 3 cực trị hàm trùng phương (`extrema_triangle`). |
| `value` | số thực | *(rỗng)* | Giá trị diện tích mục tiêu (cho `shape=area` hoặc `asymptote_rectangle_area`). |

- **Đầu ra / Các trường dữ liệu trả về (`Fields`):**
  - Trường đơn: `func`, `param`, `condition`, `status` (`ok` \| `unsupported`).
  - Danh sách `cases` (`when`) và `solution` (các khoảng nghiệm của $m$: `type`, `min_val`, `max_val`, `min_closed`, `max_closed`, `exact`).
- **Ví dụ thực tế:**
  ```latex
  \CalcNewFunction{name=r, expr={(x - 1)/(x^2 - 2*m*x + m + 2)}, params={m}}
  \CalcGetParamCondition{pc}[func=r, param=m, condition=vertical_asymptote_count, count=2]
  ```

---

#### 4.3.3. Khảo sát Đường Conic

*Trích xuất toàn bộ yếu tố hình học chuẩn tắc (tiêu điểm, đỉnh, tâm sai, đường chuẩn) và các nhánh tọa độ của Elip, Hypebol, Parabol đã khai báo qua `\CalcNewConic` (Nhóm 1.5).*

##### 1. `\CalcGetConic`
Tính các yếu tố hình học chuẩn tắc và tọa độ các nhánh của đối tượng đường Conic đã khai báo bằng `\CalcNewConic`.

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetConic{<id>}[func=<tên conic>[, samples=80]]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `func` | tên Conic | *(bắt buộc)* | Tên đối tượng Conic đã tạo bằng `\CalcNewConic`. |
| `samples` | số nguyên | `100` | Số điểm lấy mẫu cho mỗi nhánh Conic. |

- **Đầu ra / Các trường dữ liệu trả về (`Fields`):**
  - Trường đơn: `name`, `conic_type`, `center_x`, `center_y`, `a_val`, `b_val`, `p_val`, `c_val`, `e_val` (tâm sai), `axis`.
  - Danh sách: `foci` (`x_val`, `y_val`), `vertices` (`x_val`, `y_val`), `directrices` (`orientation`, `value`), `branches` (`points`).
- **Ví dụ thực tế:**
  ```latex
  \CalcGetConic{cn}[func=el]
  Tâm sai $e = \CalcGetFP{cn}{e_val}$, tiêu cự $c = \CalcGetFP{cn}{c_val}$.
  ```

---

#### 4.3.4. Giải tích Số, Xấp xỉ & Động học Ứng dụng

*Nhóm lệnh chuyên biệt cho giải tích ứng dụng và chương trình quốc tế (AP Calculus BC / IB Math HL / A-Levels): phân tích chuyển động $s-v-a$, khai triển Taylor, tổng Riemann và phương trình vi phân.* Đầu ra của `\CalcGetRiemann` và `\CalcGetODE` được vẽ trực tiếp bằng `\CalcDrawRiemann` (Nhóm 5.2) và `\CalcDrawODE` (Nhóm 5.3).

##### 1. `\CalcGetKinematics`
Phân tích chuyển động học từ hàm vị trí $s(t)$: tính độ dịch chuyển, tổng quãng đường, thời điểm đổi chiều và các khoảng chuyển động nhanh dần / chậm dần.

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetKinematics{<id>}[func=<hàm s(t)>, from=<t1>, to=<t2>]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `func` | tên hàm | *(bắt buộc)* | Tên hàm vị trí $s(t)$. |
| `from`, `to` | số thực | *(bắt buộc)* | Thời điểm bắt đầu $t_1$ và kết thúc $t_2$. |

- **Đầu ra / Các trường dữ liệu trả về (`Fields`):**
  - Trường đơn: `func`, `from`, `to`, `displacement_val`, `distance_val`, `velocity_func`, `acceleration_func`, `turning_count`.
  - Danh sách `turning_points` (`t_val`, `t_display`, `s_val`) và `intervals` (`t_from`, `t_to`, `v_sign`, `a_sign`, `state` là `speeding_up` hoặc `slowing_down`).
- **Ví dụ thực tế:**
  ```latex
  \CalcGetKinematics{kin}[func=st, from=0, to=4]
  Tổng quãng đường đi được: \CalcGetFP{kin}{distance_val}.
  ```

---

##### 2. `\CalcGetTaylor`
Tính đa thức khai triển Taylor/Maclaurin bậc $n \le 15$ quanh tâm $x_0$ và chặn trên sai số Lagrange trên bán kính hội tụ $r$.

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetTaylor{<id>}[func=<hàm>, at=<x0>, order=<n>[, radius=<r>]]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `func` | tên hàm | *(bắt buộc)* | Tên hàm cần khai triển. |
| `at` | số thực | `0` | Tâm khai triển $x_0$ (`0` cho Maclaurin). |
| `order` | số nguyên ($\le 15$) | `5` | Bậc của đa thức Taylor. |
| `radius` | số dương | `1` | Bán kính $r$ quanh $x_0$ để đánh giá sai số Lagrange. |

- **Đầu ra / Các trường dữ liệu trả về (`Fields`):**
  - Trường đơn: `func`, `center`, `order`, `status`, `poly_display` (biểu thức LaTeX), `error_bound`, `radius`.
  - Danh sách `coefficients` (từng hệ số $c_k$): `k`, `value`, `display`, `exact`.
- **Ví dụ thực tế:**
  ```latex
  \CalcNewFunction{name=sn, expr={sin(x)}}
  \CalcGetTaylor{tay}[func=sn, at=0, order=5, radius=1]
  $P_5(x) = \CalcGet{tay}{poly_display}$
  ```

---

##### 3. `\CalcGetRiemann`
Tính tổng Riemann xấp xỉ tích phân xác định (trái, phải, trung điểm, hình thang), xuất tọa độ các ô để vẽ và đánh giá ước lượng thừa/thiếu.

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetRiemann{<id>}[func=<hàm>, from=<a>, to=<b>, n=<số ô>, method=<left|right|midpoint|trapezoid>]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `func` | tên hàm | *(bắt buộc)* | Hàm cần tính xấp xỉ tích phân. |
| `from`, `to` | số thực | *(bắt buộc)* | Đoạn tích phân $[a, b]$. |
| `n` | số nguyên | `10` | Số khoảng chia đều. |
| `method` | `left` \| `right` \| `midpoint` \| `trapezoid` | `left` | Quy tắc tính tổng Riemann hoặc hình thang. |

- **Đầu ra / Các trường dữ liệu trả về (`Fields`):**
  - Trường đơn: `func`, `from`, `to`, `n`, `method`, `width`, `sum_val`, `reference_val`, `estimate_bias` (`overestimate` \| `underestimate` \| `exact` \| `mixed`).
  - Danh sách `cells`: `x_left`, `x_right`, `y_left`, `y_right`.
- **Ví dụ thực tế:**
  ```latex
  \CalcGetRiemann{riem}[func=p1, from=0, to=2, n=4, method=right]
  Tổng Riemann phải $R_4 = \CalcGetFP{riem}{sum_val}$ (\CalcGet{riem}{estimate_bias}).
  ```

---

##### 4. `\CalcGetODE`
Giải gần đúng phương trình vi phân cấp 1 $y' = F(x, y)$ bằng phương pháp Euler và sinh lưới trường hướng tiếp tuyến (Slope Field).

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetODE{<id>}[func=<hàm F(x,y)>, x0=<x0>, y0=<y0>, step=<h>, steps=<N>, range={xmin,xmax}, field={ymin,ymax,nx,ny}]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `func` | tên hàm | *(bắt buộc)* | Hàm hai biến $F(x, y)$ (chú ý thêm `params={y}` hoặc khai báo biến `y` trong biểu thức). |
| `x0`, `y0` | số thực | `0`, `0` | Điều kiện ban đầu $y(x_0) = y_0$. |
| `step` | số thực | `0.1` | Bước nhảy $h$ của phương pháp Euler. |
| `steps` | số nguyên | `10` | Số bước Euler cần chạy. |
| `range` | `{xmin, xmax}` | *(theo Euler)* | Phạm vi hoành độ của trường hướng. |
| `field` | `{ymin, ymax, nx, ny}` | *(rỗng)* | Phạm vi tung độ và số lưới điểm $(n_x \times n_y)$ của trường hướng. |

- **Đầu ra / Các trường dữ liệu trả về (`Fields`):**
  - Trường đơn: `func`, `x0`, `y0`, `step`, `steps`, `status`.
  - Danh sách `euler` (`x_val`, `y_val`) và `field` (`x_val`, `y_val`, `slope_val`).
- **Ví dụ thực tế:**
  ```latex
  \CalcNewFunction{name=ode_fn, expr={x + y}}
  \CalcGetODE{ode1}[func=ode_fn, x0=0, y0=1, step=0.2, steps=10, range={-1,2}, field={-1,3,10,10}]
  ```

---

#### 4.3.5. Pháp tuyến, Diện tích Mặt tròn xoay, Trọng tâm & RK4 `[MỚI]`

*Các phép toán giải tích nâng cao phục vụ hình học vi phân, cơ học và phương trình vi phân bậc cao.*

##### 1. `\CalcGetNormal`, `\CalcGetSurfaceArea`, `\CalcGetCentroid` & `\CalcGetODERungeKutta` `[MỚI]`
Tìm đường pháp tuyến, tính diện tích xung quanh mặt tròn xoay, tính trọng tâm $(\bar{x}, \bar{y})$ hình phẳng và giải ODE bằng phương pháp RK4 bậc 4.

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetNormal{<id>}[func=<tên>, at=<x0>]
  \CalcGetSurfaceArea{<id>}[func=<tên>, from=a, to=b]
  \CalcGetCentroid{<id>}[upper=<f>, lower=<g>, from=a, to=b]
  \CalcGetODERungeKutta{<id>}[rhs=<F(x,y)>, x0=<x0>, y0=<y0>, to=<b_val>, steps=<n>]
  ```
- **Bảng Tham số & Tùy chọn:**
  - `Normal`: `func`, `at` (mặc định `0`).
  - `SurfaceArea`: `func`, `from` (`0`), `to` (`1`).
  - `Centroid`: `upper`, `lower`, `from` (`0`), `to` (`1`).
  - `ODERungeKutta`: `rhs` (hàm 2 biến $x, y$), `x0` (`0`), `y0` (`1`), `to` (`1`), `steps` (`20`).
- **Đầu ra / Trường trả về:**
  - `Normal`: `normals` (`x_val`, `y_val`, `slope_val`, `intercept_val`, `eq_display`).
  - `SurfaceArea`: `val`, `display`.
  - `Centroid`: `area`, `x_val`, `y_val`, `x_display`, `y_display`.
  - `ODERungeKutta`: `ode` payload (`euler` chứa chuỗi điểm nghiệm RK4, vẽ trực tiếp qua `\CalcDrawODE`).
- **Ví dụ thực tế:**
  ```latex
  \CalcGetCentroid{cent}[upper=q, lower=p, from=-1, to=2]
  Trọng tâm: $(\CalcGet{cent}{x_display}; \CalcGet{cent}{y_display})$
  ```

---

---

<a id="sec-5-access"></a>
## 5. Hợp đồng Truy xuất Dữ liệu (`Val` · `Print` · `Get`)

> **Cơ chế chung cho các lệnh có dấu `*[ \macro ]`:**
> - Viết không có `[\macro]`: in thẳng kết quả ra văn bản tại chỗ.
> - Viết kèm `[\tenmacro]`: lưu kết quả vào `\tenmacro` (cục bộ) để tái sử dụng hoặc đưa vào biểu thức toán.
> - Thêm dấu `*` kèm `[\tenmacro]` (ví dụ `\CalcGet*{...}{...}[\m]`): lưu `\m` ở mức toàn cục (rất hữu ích khi gọi bên trong vòng lặp hoặc `tikzpicture`).

### 5.1. Truy xuất Giá trị Đơn & Đếm Nhanh

*Dùng để lấy các giá trị đơn lẻ (số hoặc chuỗi) từ gói kết quả hoặc đếm nhanh số nghiệm/số phần tử danh sách nhằm chèn trực tiếp vào văn bản lời giải.*

#### 1. `\CalcGet`
Đọc giá trị chuỗi của một trường đơn từ gói kết quả `<id>`.

- **Cú pháp chuẩn:**
  ```latex
  \CalcGet*{<id>}{<field>}[\macro]
  ```
- **Bảng Tham số & Tùy chọn:** `<id>` (mã kết quả), `<field>` (tên trường đơn), `*` và `[\macro]` (tùy chọn).
- **Đầu ra / Trường trả về:** Giá trị chuỗi của trường `<field>` (in trực tiếp hoặc gán vào `\macro`).
- **Ví dụ thực tế:**
  ```latex
  \CalcGet{opt}{max_val}[\giatriMax]
  Giá trị lớn nhất là $\giatriMax$.
  ```

---

#### 2. `\CalcGetFP`
Đọc giá trị số thực của trường `<field>` và định dạng thành số thập phân thuần túy (tuyệt đối không xuất ký hiệu khoa học như `1e-5`, an toàn để nạp vào TikZ/LaTeX).

- **Cú pháp chuẩn:**
  ```latex
  \CalcGetFP*{<id>}{<field>}[\macro]
  ```
- **Bảng Tham số & Tùy chọn:** `<id>` (mã kết quả), `<field>` (tên trường số), `*` và `[\macro]` (tùy chọn).
- **Đầu ra / Trường trả về:** Chuỗi số thập phân thuần túy.
- **Ví dụ thực tế:**
  ```latex
  $L \approx \CalcGetFP{arc}{length_val}$
  ```

---

#### 3. `\CalcQuerySolutionsAt`
Đếm nhanh số nghiệm thực của phương trình $f(x) = m$ tại một giá trị tham số $m$ cụ thể.

- **Cú pháp chuẩn:**
  ```latex
  \CalcQuerySolutionsAt*{<tên hàm>}{<giá trị m>}[\macro]
  ```
- **Bảng Tham số & Tùy chọn:** Tên hàm `<func>`, giá trị số `<m>`, `*` và `[\macro]` (tùy chọn).
- **Đầu ra / Trường trả về:** Một số nguyên (số nghiệm thực).
- **Ví dụ thực tế:**
  ```latex
  Với $m = 1$, phương trình $f(x)=1$ có $\CalcQuerySolutionsAt{f}{1}$ nghiệm.
  ```

---

#### 4. `\CalcCountRecords`
Đếm số lượng bản ghi có trong một danh sách `<field>` của gói kết quả `<id>`.

- **Cú pháp chuẩn:**
  ```latex
  \CalcCountRecords*{<id>}{<field>}[\macro]
  ```
- **Bảng Tham số & Tùy chọn:** `<id>` (mã kết quả), `<field>` (tên danh sách, ví dụ `extrema`, `zeros`, `vertical`), `*` và `[\macro]` (tùy chọn).
- **Đầu ra / Trường trả về:** Số nguyên $\ge 0$.
- **Ví dụ thực tế:**
  ```latex
  Hàm có $\CalcCountRecords{sp}{zeros}$ nghiệm thực.
  ```

---

#### 5. `\CalcVal`
*(Expandable)* Đọc trực tiếp giá trị chuỗi của trường `<field>` từ gói kết quả `<id>` mà không cần gán qua macro trung gian.

- **Cú pháp chuẩn:**
  ```latex
  \CalcVal{<id>.<field>}
  ```
- **Bảng Tham số & Tùy chọn:** `<id>.<field>` (mã kết quả và tên trường phân tách bằng dấu chấm).
- **Đầu ra / Trường trả về:** Chuỗi giá trị thô của trường (expandable, dùng trực tiếp trong văn bản hoặc đối số lệnh khác).
- **Ví dụ thực tế:**
  ```latex
  Giá trị lớn nhất là $\CalcVal{opt.max_val}$.
  ```

---

#### 5b. `\CalcValStrict` `[MỚI]`
Phiên bản kiểm tra chặt của `\CalcVal{<id>.<field>}` (tương đương `\GeoValStrict` của `GeoCompute`): báo lỗi `user-unknown-payload` hoặc `user-no-field` nếu `<id>` hoặc `<field>` không tồn tại thay vì trả về chuỗi rỗng im lặng.

- **Cú pháp chuẩn:**
  ```latex
  \CalcValStrict{<id>.<field>}
  ```
- **Ví dụ thực tế:**
  ```latex
  Giá trị lớn nhất là $\CalcValStrict{opt.max_val}$.
  ```

---

#### 6. `\CalcPrint`
In giá trị trường `<field>` của gói kết quả `<id>` kèm định dạng số học tùy chọn (hỗ trợ các khóa của `\CalcFormatNumber`).

- **Cú pháp chuẩn:**
  ```latex
  \CalcPrint[<opts>]{<id>.<field>}
  ```
- **Bảng Tham số & Tùy chọn:** `[<opts>]` (tùy chọn định dạng số, ví dụ `decimals=2`), `<id>.<field>` (mã kết quả và tên trường).
- **Đầu ra / Trường trả về:** Giá trị đã định dạng theo `<opts>` in trực tiếp ra tài liệu.
- **Ví dụ thực tế:**
  ```latex
  Diện tích xấp xỉ: $\CalcPrint[decimals=4]{area1.area}$.
  ```

---

### 5.2. Duyệt Danh sách & Đọc Trường Bản ghi

*Khi kết quả trả về nhiều phần tử (như danh sách cực trị, tiệm cận, miền con), dùng `\CalcMapRecords` để lặp qua từng bản ghi, kết hợp với `\CalcField` (hoặc `\CalcRecordGet` khi lồng vòng lặp) và `\CalcRecordMap` để đọc từng giá trị bên trong.*

#### 1. `\CalcMapRecords`
Duyệt tuần tự từng bản ghi trong danh sách `<field>` của kết quả `<id>` và thực thi khối mã người dùng trên mỗi bản ghi (`#1` đại diện cho bản ghi hiện tại).

- **Cú pháp chuẩn:**
  ```latex
  \CalcMapRecords{<id>}{<field>}{<khối lệnh xử lý #1>}
  ```
- **Bảng Tham số & Tùy chọn:** `<id>`, `<field>` (tên danh sách), và khối lệnh chứa `#1` (hoặc dùng `\CalcField{...}` bên trong).
- **Đầu ra / Trường trả về:** Thực thi khối lệnh cho từng bản ghi theo đúng thứ tự.
- **Ví dụ thực tế:**
  ```latex
  \CalcMapRecords{sp}{extrema}{($\CalcField{x_display}; \CalcField{y_display}$) }
  ```

---

#### 2. `\CalcRecordGet` và `\CalcField`
Đọc giá trị một trường con `<key>` của bản ghi bên trong vòng lặp `\CalcMapRecords`. `\CalcRecordGet` dùng biến `#1` tường minh (hữu ích khi lồng hai vòng lặp), còn `\CalcField` đọc trực tiếp bản ghi của vòng lặp trong cùng.

- **Cú pháp chuẩn:**
  ```latex
  \CalcRecordGet*{<bản ghi #1>}{<key>}[\macro]
  \CalcField*{<key>}[\macro]
  ```
- **Bảng Tham số & Tùy chọn:** `<bản ghi>` (`#1`), `<key>` (tên trường của bản ghi), `*` và `[\macro]` (tùy chọn).
- **Đầu ra / Trường trả về:** Giá trị của `<key>` (in trực tiếp hoặc lưu vào `\macro`).
- **Ví dụ thực tế:**
  ```latex
  \CalcMapRecords{sp}{extrema}{%
    \CalcRecordGet{#1}{x_display}[\xc]%
    \CalcRecordGet{#1}{y_display}[\yc]%
    Cực trị tại $x = \xc$, $y = \yc$.\par
  }
  ```

---

#### 3. `\CalcRecordMap`
Duyệt một danh sách con lồng bên trong một bản ghi (ví dụ duyệt từng nhánh `branches` hoặc tọa độ `points` của một miền).

- **Cú pháp chuẩn:**
  ```latex
  \CalcRecordMap{<bản ghi #1>}{<key>}{<khối lệnh xử lý #1 của phần tử con>}
  ```
- **Bảng Tham số & Tùy chọn:** `<bản ghi>`, `<key>` (trường chứa danh sách con), khối lệnh xử lý phần tử con.
- **Đầu ra / Trường trả về:** Thực thi khối lệnh cho từng phần tử con.
- **Ví dụ thực tế:**
  ```latex
  \CalcMapRecords{ar}{regions}{%
    Miền con: \CalcRecordMap{#1}{points}{...}%
  }
  ```

---

### 5.3. Kiểm tra Tồn tại & Tính Hợp lệ Dữ liệu

*Giúp kiểm tra an toàn xem một trường dữ liệu có tồn tại hoặc gói kết quả có hợp lệ hay không trước khi in ra tài liệu hay truyền sang driver đồ họa.*

#### 1. `\CalcIfField`
Kiểm tra điều kiện xem một trường `<field>` trong `<id>` có tồn tại và khác rỗng hay không để rẽ nhánh văn bản.

- **Cú pháp chuẩn:**
  ```latex
  \CalcIfField{<id>}{<field>}{<nhánh đúng>}{<nhánh sai>}
  ```
- **Bảng Tham số & Tùy chọn:** `<id>`, `<field>`, `<nhánh đúng>`, `<nhánh sai>`.
- **Đầu ra / Trường trả về:** Mở rộng `<nhánh đúng>` nếu có dữ liệu, ngược lại mở rộng `<nhánh sai>`.
- **Ví dụ thực tế:**
  ```latex
  \CalcIfField{as}{center_x}{Tâm đối xứng $I(\CalcGet{as}{center_x}; \CalcGet{as}{center_y})$}{Không có tâm đối xứng.}
  ```

---

#### 2. `\CalcValidate` và `\CalcIfValid`
Kiểm tra xem một gói kết quả `<id>` có hợp lệ theo đúng cấu trúc dữ liệu (schema) hay không.

- **Cú pháp chuẩn:**
  ```latex
  \CalcValidate{<id>}
  \CalcIfValid{<id>}{<nhánh hợp lệ>}{<nhánh không hợp lệ>}
  ```
- **Bảng Tham số & Tùy chọn:** `<id>` (mã kết quả), `<nhánh hợp lệ>`, `<nhánh không hợp lệ>`.
- **Đầu ra / Trường trả về:** `\CalcIfValid` tự động kiểm tra và thực thi nhánh tương ứng.
- **Ví dụ thực tế:**
  ```latex
  \CalcIfValid{vt}{\CalcTkzTab{vt}}{Không thể lập bảng biến thiên.}
  ```

---

### 5.4. Định dạng Số, In Công thức & Xuất Bảng Tự động `[MỚI]`

*Hỗ trợ định dạng số theo Locale, xuất hệ công thức hàm phân mảnh và dựng bảng `tabular` trực tiếp từ bản ghi.*

#### 1. `\CalcFormatNumber`, `\CalcPrintPiecewise` & `\CalcExportTable` `[MỚI]`
Định dạng số làm tròn theo Locale, in công thức hàm nhiều nhánh dạng $\left\{\begin{array}{ll}...\end{array}\right.$ và xuất bảng giá trị/bản ghi.

- **Cú pháp chuẩn:**
  ```latex
  \CalcFormatNumber[digits=2, locale=<vi|en>]{<biểu thức số>}
  \CalcPrintPiecewise{<tên hàm piecewise>}
  \CalcExportTable{<id>}{<tên danh sách>}[cols={<cột1, cột2>}, headers={<tiêu đề>}]
  ```
- **Bảng Tham số & Tùy chọn:**
  - `digits`: Số chữ số thập phân (mặc định `2`); `locale`: `vi` (dấu `,`) hoặc `en` (dấu `.`).
  - `cols`: Danh sách trường cần in (mặc định `x_display, y_display`); `headers`: Dòng tiêu đề tùy chọn.
- **Đầu ra / Trường trả về:** Chuỗi số đã định dạng, công thức toán học, hoặc môi trường `tabular`.
- **Ví dụ thực tế:**
  ```latex
  \CalcFormatNumber[digits=3]{3.14159}
  \CalcPrintPiecewise{pw}
  \CalcExportTable{pwc}{junctions}[cols={x_display, kind}]
  ```

---

---

<a id="sec-6-drivers"></a>
## 6. Tầng Trình bày, Khảo thí & Đồ họa (`drivers/`)

### 6.1. Trực quan hóa Đồ thị `TikZ` (`fastcalc-tikz-driver`)

> **Yêu cầu:** Nạp `\usepackage{fastcalc-tikz-driver}` (tự động nạp `fastcalc-themes.code.tex` và `fastcalc-viewport.code.tex`). Các lệnh thành phần đặt trong `\begin{tikzpicture} ... \end{tikzpicture}`; riêng `\CalcDraw` và `\CalcDrawSubplots` tự quản lý môi trường `tikzpicture`.

#### 6.1.1. Auto-Scaling Viewport & Trục Tọa Độ `[MỚI]`

*Ánh xạ tọa độ toán học $[x_{\min}, x_{\max}] \times [y_{\min}, y_{\max}]$ sang kích thước vật lý `width x height` (đơn vị `cm`, giữ tỷ lệ TikZ đẳng hướng `1cm` để chấm tròn, mũi tên và nét vẽ không bị méo dẹt khi $X$ và $Y$ chênh lệch nhiều bậc).*

##### 1. `\CalcViewport` & `\CalcViewportFit` `[MỚI]`
Cấu hình khung nhìn vật lý, tự động quét biên từ `CurvePath` (và `SpecialPoints`), tính vạch chia đẹp (**Heckbert's Nice Ticks** hoặc chế độ lượng giác `ticks=pi`/`x-mode=pi` rút gọn phân số bằng $\gcd$).

- **Cú pháp chuẩn:**
  ```latex
  \CalcViewport{<khóa viewport>}
  \CalcViewportFit{<id CurvePath>}[<khóa viewport>]
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):**

| Tên tham số | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `width`, `height` | kích thước / `auto` | `8cm`, `auto` | Kích thước khung vật lý; nếu chỉ truyền 1 chiều hoặc bỏ qua, chiều còn lại tự suy ra theo tỷ lệ $\Delta y/\Delta x$ (kẹp $[0.45W, 1.15W]$). |
| `xmin`, `xmax`, `ymin`, `ymax` | số thực | *(auto)* | Ép cứng biên toán học (nếu bỏ qua khi dùng `Fit`, tự động quét từ dữ liệu). |
| `xticks`, `yticks` | số nguyên | `5` | Số lượng vạch chia mục tiêu trên mỗi trục. |
| `ticks` (alias `x-mode`) | `auto` \| `pi` \| `none` | `auto` | `pi` chia vạch theo bội số $\frac{\pi}{4}, \frac{\pi}{2}, \pi, 2\pi$ và rút gọn nhãn phân số. |
| `ypad` | số thực | `0.1` | Tỷ lệ đệm biên trên/dưới ($10\%$) khi auto-scale. |
| `y-clip` | số thực | `1e9` | Ngưỡng chặn tung độ khi quét đa nguồn (`SpecialPoints`). |
| `grid` | `true` \| `false` | `true` | Bật/tắt lưới tọa độ `fc grid`. |
| `axis style` | `center` \| `box` | `center` | `center` vẽ trục $Ox, Oy$ qua gốc; `box` vẽ khung hộp bao quanh. |
| `xlabel`, `ylabel` | chuỗi LaTeX | `$x$`, `$y$` | Nhãn đặt tại đầu mũi tên trục. |

- **Đầu ra / Trường trả về:** Kích hoạt trạng thái Viewport và danh sách vạch chia `xticks_seq`, `yticks_seq` (nhiễu $< 10^{-10}$ được ép về `0`).
- **Ví dụ thực tế:**
  ```latex
  \CalcViewportFit{cp}[width=8cm, x-mode=pi, ypad=0.12]
  ```

---

##### 2. `\CalcDrawAxes` `[MỚI]`
Vẽ lưới tọa độ (`fc grid`), hai trục tọa độ (`fc axis`), vạch chia và nhãn số (`fc label`) theo Viewport đang kích hoạt.

- **Cú pháp chuẩn:**
  ```latex
  \CalcDrawAxes
  ```
- **Bảng Tham số & Tùy chọn:** Không có tham số; đọc trực tiếp trạng thái từ `\CalcViewport` / `\CalcViewportFit`.
- **Đầu ra / Trường trả về:** Sinh các đường lưới, trục, vạch chia và nhãn tọa độ trong `tikzpicture`.
- **Ví dụ thực tế:**
  ```latex
  \begin{tikzpicture}[fc theme=modern_flat]
    \CalcDrawAxes
    \CalcDrawCurves{cp}[fc curve primary]
  \end{tikzpicture}
  ```

---

#### 6.1.2. Theme Engine & Phong cách Đồ họa `[MỚI]`

*Tách biệt hoàn toàn dữ liệu toán học khỏi bảng màu và phong cách hiển thị thông qua **9 Semantic Style Slots**: `fc canvas`, `fc grid`, `fc axis`, `fc curve primary`, `fc curve secondary`, `fc asymptote`, `fc point`, `fc region`, `fc label`.*

##### 1. `\CalcTheme` `[MỚI]`
Kích hoạt một trong 6 theme chuẩn dựng sẵn (`sgk_bw`, `modern_flat`, `cornell_pastel`, `blueprint_dark`, `academic_serif`, `handdrawn_sketch`) hoặc theme tùy chỉnh. Nếu tên theme không hợp lệ, gói phát cảnh báo và tự lùi về `modern_flat`.

- **Cú pháp chuẩn:**
  ```latex
  \CalcTheme{<tên theme>}
  ```
- **Bảng Tham số & Tùy chọn:** Tên theme đã đăng ký (hoặc truyền `fc theme=<tên>` vào tùy chọn `tikzpicture`).
- **Đầu ra / Trường trả về:** Cập nhật toàn bộ 9 semantic style slots.
- **Ví dụ thực tế:**
  ```latex
  \CalcTheme{blueprint_dark}
  ```

---

##### 2. `\CalcDefineTheme` `[MỚI]`
Đăng ký một theme tùy chỉnh mới thông qua các khóa `l3keys`, tùy chọn kế thừa từ `<base>` (mặc định `sgk-vietnam`).

- **Cú pháp chuẩn:**
  ```latex
  \CalcDefineTheme{<tên theme>}[<base>]{<danh sách key=value>}
  ```
- **Bảng Tham số & Tùy chọn (`Keys`):** `canvas`, `grid`, `axis`, `curve-primary` (`curve primary` / `primary`), `curve-secondary` (`curve secondary` / `secondary`), `asymptote`, `point`, `region` (`fill`), `label`, `show-background` (`true`|`false`, mặc định `true`).
- **Đầu ra / Trường trả về:** Đăng ký theme mới vào registry `g__fastcalc_themes_prop` và tạo `fc_themes/<tên>`.
- **Ví dụ thực tế:**
  ```latex
  \CalcDefineTheme{my-exam}[sgk-vietnam]{
    grid = {dotted, gray!40},
    curve-primary = {very thick, blue!80!black},
    point = {red}
  }
  ```

---

##### 3. `\CalcThemeStyle` `[MỚI]`
Lệnh mở rộng trực tiếp (**expandable**, `\NewExpandableDocumentCommand`) trả về chuỗi style TikZ tương ứng với `<slot>` của theme hiện hành — đối xứng với `\GeoThemeStyle` của `GeoCompute`.

- **Cú pháp chuẩn:**
  ```latex
  \CalcThemeStyle{<slot>}
  ```
- **Các `<slot>` chuẩn:** `canvas`, `grid`, `axis`, `curve-primary` (hoặc `primary`), `curve-secondary` (hoặc `secondary`), `asymptote`, `point`, `region` (hoặc `fill`), `label`.
- **Ví dụ thực tế:**
  ```latex
  \CalcTheme{sgk-vietnam}
  \draw[\CalcThemeStyle{primary}] (0,0) -- (2,2);
  ```

---

#### 6.1.3. Lệnh Vẽ Đồ Thị Một Chạm (High-Level) `[MỚI]`

##### 1. `\CalcDraw` `[MỚI]`
Lệnh vẽ đồ thị **một chạm** hoàn chỉnh: tự động chạy pipeline *Tính/Nạp Dữ liệu $\to$ Quét Viewport & Nice Ticks $\to$ Mở `tikzpicture` gắn Theme $\to$ Vẽ lưới/trục $\to$ Vẽ miền, tiệm cận, đường cong, tiếp tuyến, điểm đặc biệt, đầu mút, đường gióng và chú giải $\to$ Đóng & Reset*.

- **Cú pháp chuẩn:**
  ```latex
  \CalcDraw{<danh sách key=value>}
  ```
- **Bảng Tham số & Tùy chọn (chia theo 3 nhóm):**

| Nhóm Keys | Tên tham số | Kiểu / Giá trị | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- | :--- |
| **Keys Dữ liệu** | `func` / `parametric` / `polar` / `implicit` | tên đối tượng | *(trống)* | Chế độ tự tính trực tiếp từ đối tượng hàm số, tham số, cực hoặc đường ẩn. |
| | `funcs` | `{f1, f2, ...}` | *(trống)* | Vẽ đồng thời nhiều hàm số, tự gộp biên và tuần hoàn màu theo Theme. |
| | `range`, `samples`, `y-clip` | khoảng, int, số | `{-5,5}`, `80`, `6` | Miền lấy mẫu, số điểm mẫu và ngưỡng nội suy cắt tung độ. |
| | `curves`, `secondary`, `asymptotes`, `points`, `tangents`, `region`, `riemann` | id payload | *(trống)* | Chế độ dùng các payload đã tính sẵn từ Nhóm 2 & 3. |
| **Keys Viewport** | `width`, `height` | kích thước / `auto` | `8cm`, `auto` | Kích thước khung vật lý (tự suy ra chiều còn lại nếu bỏ qua). |
| | `xmin`, `xmax`, `ymin`, `ymax` | số thực | *(auto)* | Ghi đè biên toán học. |
| | `xticks`, `yticks`, `ticks`/`x-mode`, `ypad`, `grid`, `axis style`, `xlabel`, `ylabel` | xem Mục 5.1 | xem Mục 5.1 | Chuyển tiếp trực tiếp sang động cơ Viewport. |
| **Keys Theme & Hiển thị** | `theme` | tên theme | `modern_flat` | Áp dụng một trong 6 theme chuẩn hoặc theme tùy chỉnh. |
| | `title` | chuỗi LaTeX | *(trống)* | Tiêu đề đặt phía trên tâm khung đồ thị. |
| | `labels`, `zeros`, `inflections` | bool | `true`, `false`, `false` | Bật/tắt gán nhãn cực trị, nghiệm, điểm uốn. |
| | `endpoints`, `tangent dot`, `projections` | bool | `true`, `true`, `false` | Vẽ đầu mút đóng/mở (`piecewise`), tiếp điểm, đường gióng cực trị. |
| | `legend` | `north east` \| `north west` \| ... | *(trống)* | Hiển thị hộp chú giải cho chế độ đa hàm `funcs`. |

- **Đầu ra / Trường trả về:** Hình vẽ `tikzpicture` hoàn chỉnh, tự reset Viewport sau khi đóng.
- **Ví dụ thực tế:**
  ```latex
  \CalcNewFunction{name=f, expr={(x^2 - x + 1)/(x - 1)}}
  \CalcDraw{
    func=f, range={-3, 5}, y-clip=6,
    theme=blueprint_dark, width=8cm, height=6cm,
    xmin=-3, xmax=5, ymin=-5, ymax=7
  }
  ```

---

#### 6.1.4. Các Lệnh Vẽ Thành phần (Low-Level Primitives)

*Các lệnh nền tảng đặt trực tiếp bên trong `tikzpicture` để tự do phối ghép từng lớp đồ họa.*

##### 1. `\CalcExportCoords`
Chuyển đổi một danh sách cặp tọa độ phẳng `{x1}{y1}{x2}{y2}...` thành chuỗi `(x1,y1) (x2,y2)...` tương thích trực tiếp với `\draw plot coordinates` (tự ánh xạ sang `cm` nếu Viewport đang bật).

- **Cú pháp chuẩn:**
  ```latex
  \CalcExportCoords*{<chuỗi tọa độ phẳng>}[\macro]
  ```
- **Bảng Tham số & Tùy chọn:** Chuỗi tọa độ dạng `{x}{y}...`, `*` và `[\macro]` (tùy chọn).
- **Đầu ra / Trường trả về:** Chuỗi tọa độ TikZ `(x1,y1) (x2,y2)...`.
- **Ví dụ thực tế:**
  ```latex
  \CalcExportCoords{{0}{0}{1}{1}{2}{4}}[\pts]
  \draw plot coordinates {\pts};
  ```

---

##### 2. `\CalcDrawCurves`
Vẽ toàn bộ các nhánh đồ thị mượt từ gói kết quả của `\CalcGetCurvePath` (tự động tách riêng từng nhánh không nối xuyên qua tiệm cận đứng hay bước nhảy `piecewise`).

- **Cú pháp chuẩn:**
  ```latex
  \CalcDrawCurves{<id CurvePath>}[<tùy chọn TikZ cho \draw>]
  ```
- **Bảng Tham số & Tùy chọn:** `<id>` (từ `\CalcGetCurvePath`), `<tùy chọn TikZ>` (ví dụ `thick, blue, smooth`).
- **Đầu ra / Trường trả về:** Vẽ trực tiếp các đường `\draw [<opts>] plot coordinates {...};` cho từng nhánh.
- **Ví dụ thực tế:**
  ```latex
  \CalcGetCurvePath{cp}[func=f, range={-2.5, 2.5}, samples=80]
  \begin{tikzpicture}
    \CalcDrawCurves{cp}[very thick, blue]
  \end{tikzpicture}
  ```

---

##### 3. `\CalcDrawRegion`
Tô màu các miền diện tích hình phẳng khép kín từ gói kết quả của `\CalcGetArea`.

- **Cú pháp chuẩn:**
  ```latex
  \CalcDrawRegion{<id Area>}[<tùy chọn TikZ cho \fill>]
  ```
- **Bảng Tham số & Tùy chọn:** `<id>` (từ `\CalcGetArea`), `<tùy chọn TikZ>` (ví dụ `blue!20, draw=blue`).
- **Đầu ra / Trường trả về:** Tô các đa giác khép kín của từng miền con.
- **Ví dụ thực tế:**
  ```latex
  \begin{tikzpicture}
    \CalcDrawRegion{ar}[teal!20]
  \end{tikzpicture}
  ```

---

##### 4. `\CalcDrawRiemann`
Vẽ các hình chữ nhật (hoặc hình thang) xấp xỉ tích phân từ gói kết quả của `\CalcGetRiemann`.

- **Cú pháp chuẩn:**
  ```latex
  \CalcDrawRiemann{<id Riemann>}[<tùy chọn TikZ cho \draw>]
  ```
- **Bảng Tham số & Tùy chọn:** `<id>` (từ `\CalcGetRiemann`), `<tùy chọn TikZ>` (ví dụ `fill=orange!20, draw=orange`).
- **Đầu ra / Trường trả về:** Vẽ trực tiếp từng ô chữ nhật hoặc hình thang lên hệ trục TikZ.
- **Ví dụ thực tế:**
  ```latex
  \begin{tikzpicture}
    \CalcDrawRiemann{riem}[fill=amber!20, draw=orange!80!black]
  \end{tikzpicture}
  ```

---

##### 5. `\CalcDrawSpecialPoints`
Tự động chấm điểm (nút tròn nhỏ bán kính `1.5pt`) tại toàn bộ nghiệm $f(x)=0$, cực trị và điểm uốn từ gói kết quả của `\CalcGetSpecialPoints`.

- **Cú pháp chuẩn:**
  ```latex
  \CalcDrawSpecialPoints{<id SpecialPoints>}[<tùy chọn TikZ cho \fill>]
  ```
- **Bảng Tham số & Tùy chọn:** `<id>` (từ `\CalcGetSpecialPoints`), `<tùy chọn TikZ>` (ví dụ `red`, `blue!80!black`).
- **Đầu ra / Trường trả về:** Vẽ chấm tròn tại tất cả điểm đặc biệt hội tụ.
- **Ví dụ thực tế:**
  ```latex
  \begin{tikzpicture}
    \CalcDrawCurves{cp}[thick]
    \CalcDrawSpecialPoints{sp}[red]
  \end{tikzpicture}
  ```

---

##### 6. `\CalcDrawODE`
Vẽ đồng thời lưới các đoạn thẳng trường hướng tiếp tuyến và đường gấp khúc nghiệm xấp xỉ Euler/RK4 từ gói kết quả của `\CalcGetODE` hoặc `\CalcGetODERungeKutta`.

- **Cú pháp chuẩn:**
  ```latex
  \CalcDrawODE{<id ODE>}[<tùy chọn đường Euler>][<tùy chọn trường hướng>]
  ```
- **Bảng Tham số & Tùy chọn:** `<id>`, tùy chọn vẽ đường nghiệm (ví dụ `very thick, red`), tùy chọn vẽ các vạch trường hướng (ví dụ `gray, thin`).
- **Đầu ra / Trường trả về:** Vẽ các đoạn thẳng trường hướng (nửa chiều dài $0.1$ theo $x$) và đường cong nghiệm.
- **Ví dụ thực tế:**
  ```latex
  \begin{tikzpicture}
    \CalcDrawODE{ode1}[very thick, red][gray!70]
  \end{tikzpicture}
  ```

---

#### 6.1.5. Các Lệnh Bổ trợ Hình học Mới `[MỚI]`

*Loại bỏ hoàn toàn vòng lặp `\CalcMapRecords` thủ công khi vẽ tiệm cận, tiếp tuyến, gán nhãn, đầu mút hàm phân mảnh, đường gióng cực trị, chú giải và lưới nhiều đồ thị.*

##### 1. `\CalcDrawAsymptotes` `[MỚI]`
Vẽ toàn bộ tiệm cận đứng (`vertical`), tiệm cận ngang (`horizontal`) và tiệm cận xiên (`oblique`) từ `\CalcGetAsymptotes`, tự động cắt đoạn thẳng theo khung bằng thuật toán **Liang-Barsky**.

- **Cú pháp chuẩn:**
  ```latex
  \CalcDrawAsymptotes{<id Asymptotes>}[<khóa viewport>]{<tùy chọn TikZ cho \draw>}
  ```
- **Bảng Tham số & Tùy chọn:** `xmin`, `xmax`, `ymin`, `ymax` (mặc định `-5, 5, -5, 5`, hoặc tự kế thừa Viewport đang bật).
- **Đầu ra / Trường trả về:** Các đoạn thẳng tiệm cận đã cắt gọn trong khung.
- **Ví dụ thực tế:**
  ```latex
  \CalcDrawAsymptotes{as}[xmin=-3, xmax=5, ymin=-5, ymax=6]{fc asymptote}
  ```

---

##### 2. `\CalcDrawTangents` `[MỚI]`
Vẽ các đường tiếp tuyến từ `\CalcGetTangents`, tự động cắt theo khung viewport và tùy chọn chấm tiếp điểm.

- **Cú pháp chuẩn:**
  ```latex
  \CalcDrawTangents{<id Tangents>}[<tùy chọn>]{<tùy chọn TikZ cho \draw>}
  ```
- **Bảng Tham số & Tùy chọn:** `xmin`, `xmax`, `ymin`, `ymax`, và `dot=true|false` (mặc định `false`).
- **Đầu ra / Trường trả về:** Đường tiếp tuyến đã cắt theo khung (kèm chấm tròn `fc point` nếu `dot=true`).
- **Ví dụ thực tế:**
  ```latex
  \CalcDrawTangents{tg}[xmin=-2, xmax=3, ymin=-4, ymax=4, dot=true]{fc curve secondary}
  ```

---

##### 3. `\CalcDrawLabelPoints` `[MỚI]`
Tự động gán nhãn tọa độ lên các điểm đặc biệt từ `\CalcGetSpecialPoints`, tự chọn hướng neo (`above` cho `local_maximum`, `below` cho `local_minimum`, `below right` cho nghiệm, `above right` cho điểm uốn).

- **Cú pháp chuẩn:**
  ```latex
  \CalcDrawLabelPoints{<id SpecialPoints>}[<tùy chọn>]{<tùy chọn TikZ cho \node>}
  ```
- **Bảng Tham số & Tùy chọn:** `extrema=true|false` (`true`), `zeros=true|false` (`false`), `inflections=true|false` (`false`), `format=coord|x|y` (`coord`).
- **Đầu ra / Trường trả về:** Các `\node` nhãn tọa độ đặt đúng vị trí tránh đè nét vẽ.
- **Ví dụ thực tế:**
  ```latex
  \CalcDrawLabelPoints{sp}[extrema=true, zeros=true]{fc label}
  ```

---

##### 4. `\CalcDrawEndpoints`, `\CalcDrawProjections`, `\CalcLegend` & `\CalcDrawSubplots` `[MỚI]`
Bộ lệnh bổ trợ chuyên dụng cho đầu mút hàm nhiều công thức, đường gióng cực trị chuẩn SGK, hộp chú giải theo Theme và lưới nhiều đồ thị.

- **Cú pháp chuẩn:**
  ```latex
  \CalcDrawEndpoints{<id CurvePath>}[<opts>]{<tùy chọn TikZ>}
  \CalcDrawProjections{<id SpecialPoints>}[<opts>]{<tùy chọn TikZ>}
  \CalcLegend[<vị trí>]{<danh sách nhãn>}
  \CalcDrawSubplots[cols=2]{ {\CalcDraw{...}} {\CalcDraw{...}} }
  ```
- **Bảng Tham số & Tùy chọn:**
  - `Endpoints`: đọc `left_marker`/`right_marker` (`closed`|`open`) từ `CurvePath` để vẽ chấm đặc hoặc vòng tròn rỗng.
  - `Projections`: vẽ đường gióng nét đứt vuông góc từ cực trị xuống $Ox, Oy$.
  - `Legend`: vị trí `north east` (mặc định), `north west`, `south east`, `south west`.
  - `PlotSubplots`: `cols` (số cột, mặc định `2`).
- **Đầu ra / Trường trả về:** Các thành phần hình học hoặc lưới `minipage` chứa nhiều đồ thị.
- **Ví dụ thực tế:**
  ```latex
  \CalcDrawSubplots[cols=2]{
    {\CalcDraw{func=f1, range={-2, 2}, width=6cm}}
    {\CalcDraw{func=f2, range={-2, 2}, width=6cm}}
  }
  ```

---

---

### 6.2. Bảng Biến Thiên Tự động (`fastcalc-tkztab-driver`)

#### 6.2.1. Dựng Bảng Biến Thiên Chuẩn Sách Giáo Khoa

*Nhận trực tiếp gói dữ liệu từ `\CalcGetVariationTable` (Nhóm 2.2) và dựng hoàn chỉnh môi trường `tkz-tab` 3 hàng chuẩn sư phạm Việt Nam chỉ với một lệnh duy nhất.*

##### 1. `\CalcTkzTab`
Dựng hoàn chỉnh môi trường Bảng biến thiên 3 hàng chuẩn sách giáo khoa Việt Nam bằng gói `tkz-tab` (tự động xử lý `+`, `-`, `0`, dấu hai gạch `||` tại tiệm cận đứng/điểm không xác định, và phân tầng cao độ mũi tên cực đại/cực tiểu/vô cực). Hỗ trợ **cả hai chế độ**: **Một chạm (`func=...`)** giống `\CalcDraw` và **Payload (`<id>`)** để tái sử dụng kết quả.

- **Cú pháp chuẩn:**
  ```latex
  % Chế độ Một chạm (Khuyến nghị):
  \CalcTkzTab[<tùy chọn \tkzTabInit>]{func=<hàm>[, range={a,b}, with-concavity=true]}

  % Chế độ Payload (khi đã gọi \CalcGetVariationTable):
  \CalcTkzTab[<tùy chọn \tkzTabInit>]{<id VariationTable>}
  ```
- **Bảng Tham số & Tùy chọn:**
  - `[<tùy chọn>]` (tùy chọn): Mọi tùy chọn chuẩn của `\tkzTabInit` trong gói `tkz-tab`, ví dụ `lgt=1.5, espcl=2.5, color, colorC=blue!10`.
  - `{func=...}` hoặc `{<id>}` (bắt buộc): Tham số truy vấn trực tiếp (`func`, `range`, `with-concavity`) hoặc mã gói kết quả từ `\CalcGetVariationTable`.
- **Đầu ra / Trường trả về:** Sinh hoàn chỉnh khối `\begin{tikzpicture} \tkzTabInit ... \tkzTabLine ... \tkzTabVar ... \end{tikzpicture}` với 3 hàng cố định `$x$` (cao 1), `$f'(x)$` (cao 1), `$f(x)$` (cao 2).
- **Ví dụ thực tế:**
  ```latex
  \CalcNewFunction{name=h, expr={(2*x - 1)/(x + 1)}}
  \CalcTkzTab[lgt=1.4, espcl=2.2]{func=h}
  ```

##### 2. `\CalcTkzTabSign` `[MỚI]`
- `\CalcTkzTabSign[row-label={$f'(x)$}]{func=<hàm> | <id>}`: dựng **Bảng xét dấu** 2 dòng ($x$ và $f'(x)$) gọn nhẹ cho lớp 10 (hỗ trợ cả chế độ một chạm `func=...` và payload `<id>`). Màu sắc tự động đồng bộ qua `\CalcTheme{<tên>}`.

---

---

### 6.3. Chiếu Phối cảnh 3D Khối Tròn Xoay (`fastcalc-projection-driver`)

*Phối hợp với `\CalcGetSolid` (Nhóm 3.1): `\CalcProjectionBuild` tính phép chiếu 3D sang 2D một lần, sau đó `\CalcProjectionMapEllipses` và `\CalcProjectionMapOutline` duyệt qua các elip lát cắt và đường sinh để vẽ lên TikZ.*

##### 1. `\CalcProjectionBuild`, `\CalcProjectionMapEllipses` và `\CalcProjectionMapOutline`
Bộ 3 lệnh thuộc `fastcalc-projection-driver` dùng để chiếu dữ liệu khối tròn xoay từ `\CalcGetSolid` lên mặt phẳng 2D (tạo các elip lát cắt và đường bao trên/dưới) rồi vẽ trong `tikzpicture`.

- **Cú pháp chuẩn:**
  ```latex
  \CalcProjectionBuild{<id Solid>}{<góc chiếu độ>}{<hệ số chiều sâu>}
  \CalcProjectionMapEllipses{<khối lệnh vẽ elip, #1 = vai trò, #2 = chuỗi tọa độ>}
  \CalcProjectionMapOutline{<khối lệnh vẽ bao, #1 = upper|lower, #2 = chuỗi tọa độ>}
  ```
- **Bảng Tham số & Tùy chọn:**
  - `<id Solid>`: Mã kết quả từ `\CalcGetSolid`.
  - `<góc chiếu độ>`: Góc nghiêng chiếu (ví dụ `25`).
  - `<hệ số chiều sâu>`: Tỉ lệ co theo chiều sâu (ví dụ `0.35`).
  - Trong `MapEllipses`: `#1` là vai trò lát cắt, `#2` là danh sách tọa độ phẳng `{x}{y}...` (truyền qua `\CalcExportCoords` để vẽ).
  - Trong `MapOutline`: `#1` là `upper` hoặc `lower`, `#2` là danh sách tọa độ đường bao.
- **Đầu ra / Trường trả về:** Thực thi mã vẽ cho từng elip thiết diện và 2 đường sinh bao quanh.
- **Ví dụ thực tế:**
  ```latex
  \CalcProjectionBuild{sol}{25}{0.35}
  \begin{tikzpicture}
    \CalcProjectionMapEllipses{\CalcExportCoords{#2}[\pts]\draw[blue] plot coordinates {\pts};}
    \CalcProjectionMapOutline{\CalcExportCoords{#2}[\pts]\draw[thick] plot coordinates {\pts};}
  \end{tikzpicture}
  ```

---

---

### 6.4. Mã hóa & Xuất Dữ liệu JSON (`fastcalc-json-driver`)

*Chuyển đổi bất kỳ gói kết quả `<id>` nào thành chuỗi JSON chuẩn để lưu trữ, kiểm thử tự động hoặc truyền sang các ứng dụng Web/Python bên ngoài.*

##### 1. `\CalcJsonEncode` và `\CalcJsonWrite`
Bộ lệnh thuộc `fastcalc-json-driver` giúp chuyển toàn bộ một gói kết quả `<id>` sang định dạng JSON chuẩn để trao đổi với Web, Python hoặc hệ thống chấm tự động.

- **Cú pháp chuẩn:**
  ```latex
  \CalcJsonEncode*{<id>}[\macro]
  \CalcJsonWrite{<id>}{<đường dẫn tệp .json>}
  ```
- **Bảng Tham số & Tùy chọn:**
  - `<id>`: Mã của bất kỳ gói kết quả nào (trong 20 loại phân tích).
  - `*` và `[\macro]` (cho `Encode`): Lưu chuỗi JSON vào `\macro` (khuyên dùng `[\macro]` thay vì in trực tiếp chuỗi dài có ký tự đặc biệt ra PDF).
  - `<đường dẫn tệp .json>` (cho `Write`): Tên tệp đầu ra trên đĩa.
- **Đầu ra / Trường trả về:** Chuỗi JSON hợp lệ (hoặc tệp `.json` được ghi thành công).
- **Ví dụ thực tế:**
  ```latex
  \CalcJsonEncode{sp}[\jsonStr]
  \CalcJsonWrite{vt}{variation_table.json}
  ```

##### 2. `\CalcDrawSolid`, `\CalcDrawSurface` & `\CalcJsonExportAll` `[MỚI]`
- `\CalcDrawSolid{<id Solid>}[azimuth=45, elevation=0.5, scale=1, color=blue!70!black]`: vẽ khối tròn xoay 3D một chạm (tự dựng elip lát cắt + đường sinh bao).
- `\CalcDrawSurface{expr={x^2 - y^2}, xmin=-1.5, xmax=1.5, ymin=-1.5, ymax=1.5, grid=10, color=..., scale=1}`: vẽ mặt cong $z = f(x, y)$ theo phép chiếu xiên (Painter's algorithm).
- `\CalcJsonExportAll{<file.json>}`: xuất danh sách toàn bộ đối tượng đã đăng ký trong tài liệu ra JSON.

---

---

### Chuẩn Theme & Cầu nối `.cls` (`design-015`)
- **Bộ 4+1 Theme chuẩn (`kebab-case`, tự nhận `_` → `-`):** `sgk-vietnam` (mặc định), `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, và `class-sync`.
- **API thống nhất:** `\CalcTheme{<tên>}` (đổi cục bộ trong nhóm TeX), `\CalcTheme*{<tên>}` (đổi toàn cục), và `\CalcDefineTheme{<tên>}[<base>]{<keys>}` (kế thừa từ `<base>`, mặc định `sgk-vietnam`).
- **Cầu nối `.cls` (`class-sync`):** Khi bộ thiết kế sách `.cls` định nghĩa Layer 1 Semantic Tokens (`tcCanvas`, `tcInk`, `tcPrimary`, `tcSecondary`, `tcAccent`, `tcHighlight`, `tcMuted`, `tcAxis`, `tcGrid`, `\tcClassBWMode`, `\tcClassLineWidth`, `\tcClassLabelFont`) và đặt `\tcClassThemeActive`, gói tự động đồng bộ theo `.cls` tại `begindocument`.
- **Khóa `kebab-case` chuẩn hóa (giữ alias cũ):** `y-clip` (`y-clip`), `tangent-dot`, `curve-primary`, `curve-secondary`, `show-background`.
- **Đồng bộ bảng biến thiên:** `\CalcTheme{<tên>}` tự động đồng bộ luôn bảng biến thiên `tkz-tab`.

<a id="sec-7-diagnostics"></a>
## 7. Danh mục Mã Chẩn đoán (`l3msg`)

### 7.1. Kiểm soát chế độ lỗi ở tầng Người dùng
- Mặc định mọi lỗi của `fastcalc` dừng biên dịch (`error`). Gọi `\CalcQuiet` để chuyển các lỗi sang `warning` rồi kiểm tra trạng thái hợp lệ bằng `\CalcIfValid{<id>}{<Đúng>}{<Sai>}`. Gọi `\CalcLoud` để khôi phục chế độ báo lỗi nghiêm ngặt.

### 7.2. Mã thông báo Lõi & Lớp Người dùng (Module `fastcalc`)
| Nhóm mã | Tên mã `l3msg` | Ý nghĩa & Hướng xử lý |
|---|---|---|
| **Cú pháp & Tham số** | `parse-error`, `unknown-function`, `not-a-function`, `unknown-param`, `bad-param-value`, `unassigned-param`, `too-many-params` | Kiểm tra biểu thức `expr`, tên hàm đã khai báo, và gán đủ tham số qua `\CalcSetParams` (trừ `GetParamCondition` cho phép 1 tham số tự do). |
| **Khoảng & Khóa** | `missing-key`, `bad-range`, `wrong-kind`, `degenerate-range`, `periodic-needs-range`, `bad-op`, `bad-knots`, `bad-conic` | Cung cấp đủ 2 cận `range={a,b}` cho hàm lượng giác tuần hoàn, truyền đúng loại đối tượng và tối thiểu 2 nút tăng ngặt cho `spline`/`polyline`. |
| **Cảnh báo số học** | `not-converged` *(warning)*, `lua-unavailable` *(warning)* | Thuật toán số chưa hội tụ trong số bước tối đa hoặc chạy `backend=lua` trên pdfTeX/XeTeX (tự lùi về `l3fp`). |
| **Lớp `fastcalc-user`** | `user-bad-id`, `user-unknown-payload`, `user-bad-target`, `user-no-field` | Đảm bảo `id` chỉ chứa `A-Z a-z 0-9 - _`, đã gọi `\CalcGet...` trước khi đọc, và đối số `[\macro]` là một control sequence hợp lệ. |

---

<a id="sec-8-pitfalls"></a>
## 8. Bẫy Thường gặp, Giới hạn & Tương thích

### 8.1. Lưu ý sử dụng & Giới hạn kỹ thuật
1. **Hàm tuần hoàn cần `range` hữu hạn:** `\CalcGetSpecialPoints`, `\CalcGetVariationTable`, `\CalcGetOptimum` với `sin/cos/tan/cot` bắt buộc truyền `range={a,b}`, nếu không sẽ báo `periodic-needs-range`.
2. **Cửa sổ số cho miền vô hạn:** Bộ giải số quét mặc định trên `[-50, 50]`; riêng `GetCurvePath` dùng `[-5, 5]` và `GetTangents` dùng `[-10, 10]` nếu `range` không hữu hạn.
3. **Biện luận `extrema_relation`:** Phải bọc biểu thức chứa dấu `=` trong ngoặc nhọn: `relation={S^2 - 2*P = 3}` với đúng hai biến `S` và `P`.
4. **Dữ liệu cực lớn khi vẽ TikZ:** Nếu đồ thị tiệm cận dựng đứng gây lỗi `Dimension too large`, hãy giới hạn biên tung độ qua khóa `y-clip` (ví dụ `y-clip={-8, 8}`) hoặc dùng `\CalcViewportFit`.
5. **Tác dụng phụ của `GetKinematics`:** Lệnh tạo tự động hai đối tượng phụ `<func>_v` và `<func>_a`; tránh đặt tên hàm người dùng trùng mẫu này.
6. **Giới hạn `GetTaylor` và `GetODE`:** `GetTaylor` hỗ trợ bậc tối đa `15` (chính xác phân số hữu tỉ phụ thuộc tràn số nguyên `2^31`, an toàn ở bậc $\le 12$); `GetODE` mặc định `step=1`, nên chủ động đặt `step=0.1` cho bước giải nhỏ.
7. **Tương thích engine & backend `lua`:** Đã kiểm chứng trên `pdflatex`, `xelatex` và `lualatex`. Chế độ `backend=lua` chỉ có tác dụng trên LuaLaTeX khi `src/fastcalc-kernel.lua` nằm trong đường dẫn tìm kiếm.

### 8.2. Xác nhận Độ phủ Tài liệu Người dùng
| Hạng mục | Phạm vi | Trạng thái |
|---|---|---|
| Lệnh công khai (`qa/check_api.py`) | `107/107` lệnh (`\Calc*` chuẩn) | ✅ 100% |
| Ví dụ thực hành (MWE) | Đầy đủ cho Khởi tạo, Giải tích Cơ bản/Nâng cao, Truy xuất, TikZ, `tkz-tab`, Chiếu 3D & JSON | ✅ Đầy đủ |
| Mã chẩn đoán (`l3msg`) | `17` mã lõi + `4` mã lớp `fastcalc-user` | ✅ 100% |
