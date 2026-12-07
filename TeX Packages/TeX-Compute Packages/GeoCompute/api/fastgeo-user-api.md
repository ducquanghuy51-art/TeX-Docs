# `fastgeo` (`GeoCompute`) — Tài liệu API Người dùng (`User API`)

> **Gói:** `fastgeo` (`GeoCompute`) · **Phiên bản:** `2.4.0` (`fastgeo.sty`) & `0.2.0` (`fastgeo-draw.sty`) · **Cập nhật:** `2026-12-02`  
> **Phạm vi:** `157` lệnh & môi trường công khai (`src/` + `drivers/`) · **Tài liệu phát triển:** [fastgeo-developer-api.md](./fastgeo-developer-api.md)

## Mục lục

1. [Tổng quan, Cài đặt & Cách nạp gói](#sec-1-overview)
2. [Bảng Tra cứu Nhanh (Master Quick-Reference Index)](#sec-2-index)
3. [Quy ước Cú pháp & Hệ thống Khóa `l3keys`](#sec-3-syntax-keys)
4. [Đặc tả Chi tiết Theo Nhóm Lệnh & Ví dụ (MWE)](#sec-4-commands)
5. [Hợp đồng Truy xuất Dữ liệu (`Val` · `Print` · `Get` · Kiểm chứng)](#sec-5-access)
6. [Tầng Trình bày, Khảo thí & Đồ họa (`drivers/fastgeo-draw.sty`)](#sec-6-drivers)
7. [Danh mục Mã Chẩn đoán (`l3msg`)](#sec-7-diagnostics)
8. [Bẫy Thường gặp, Giới hạn & Tương thích](#sec-8-pitfalls)

---

<a id="sec-1-overview"></a>
<a id="part-0"></a>
## 1. Tổng quan, Cài đặt & Cách nạp gói

> **Mã tài liệu gốc:** `API-002` · **Đối tượng:** Giáo viên Toán, Học sinh, Tác giả Đề thi & Chuyên đề Olympiad LaTeX.  
> **Phạm vi vét cạn:** **132** lệnh công khai `\Geo...` + **2** môi trường (`GeoScope`, `GeoCode`) trong `fastgeo.sty` + **16** lệnh + **1** môi trường (`geofigure`) + **20** phần tử `themes` (4 preset sẵn) trong `fastgeo-draw.sty` + **37** họ khóa `l3keys` + **217+** nhánh `type=`.

### 1.1. Cách nạp gói lệnh
```latex
% 1. Chỉ tính toán & xuất tọa độ TikZ thủ công:
\usepackage{fastgeo}
\usepackage{tikz}

% 2. Đề xuất cho tài liệu/đề thi: dùng lớp vẽ cấp cao + theme + cô lập phạm vi:
\usepackage{fastgeo-draw}   % tự nạp cả fastgeo và tikz (yêu cầu fastgeo >= 2.4)

% 3. Nếu dùng môi trường hiển thị mã nguồn GeoCode:
\usepackage{fancyvrb}
```

### 1.2. Sơ đồ Luồng Tư duy Sử dụng

```mermaid
flowchart LR
    G1["Nhóm 1: Cấu hình & Phạm vi<br/>\GeoSetup, GeoScope"] --> G2["Nhóm 2: Đối tượng Cơ bản<br/>\GeoPoint, \GeoLine, \GeoCircle<br/>\GeoPlane, \GeoSphere, \GeoTriangle, \GeoConic"]
    G2 --> G3["Nhóm 3 & 4: Dựng Olympiad & Biến hình<br/>\GeoMidpoint, \GeoPascalLine<br/>\GeoRotation, \GeoInversion, \GeoPolarLine"]
    G3 --> G5["Nhóm 5: Bộ Giải & Đo lường<br/>\GeoSolve, \GeoBitangents<br/>\GeoDistance, \GeoAngle, \GeoPolygonArea"]
    G5 --> G67["Nhóm 6, 7, 8: Đọc, Kiểm chứng & Quỹ tích<br/>\GeoVal, \GeoPrint, \GeoIf*, \GeoAssert*<br/>\GeoSweep, \GeoOptimize, \GeoLocusPlot"]
    G67 --> G9["Nhóm 9 & 10: Vẽ TikZ & Chú giải<br/>\GeoExportCoords, geofigure, \GeoDraw*<br/>\GeoDefineTheme, \GeoPrintLegend"]
```

---

> **Cơ chế nạp L1 (`design-015`):** Mặc định `\usepackage{fastgeo}` chỉ nạp lõi tính toán (`nodraw`, không nạp TikZ). Bật driver vẽ nhanh qua `\usepackage[draw]{fastgeo}` hoặc `\usepackage[all]{fastgeo}` (hỗ trợ `[table]`, `[nodraw]`).

<a id="sec-2-index"></a>

### Quy chuẩn Cú pháp Lệnh (`design-016`)

- **Cú pháp đơn thức chuẩn (`{id}[keys]`):** `\Geo<Cmd>{<id>}[<key>=<val>, ...]` (chữ ký `{ m O{} }`; không lặp `id=` trong `[...]`).
- **Truy xuất giá trị & biến:** `\GeoVal{<id>.<prop>}` (expandable), `\GeoGet{<id>.<prop>}[into=\macro]`, `\GeoPrint{<id>.<prop>}[<opts>]`.
- **Quy ước khóa:** Toàn bộ khóa công khai dùng `kebab-case` (chữ thường, nối bằng dấu `-`).

## 2. Bảng Tra cứu Nhanh (Master Quick-Reference Index)

> **Nhảy nhanh theo nhóm:** [1. Thiết lập, Vòng đời & Phạm vi](#cs-1) · [2. Khởi tạo Đối tượng Hình học Cơ bản](#cs-2) · [3. Dựng hình Cổ điển & Hình học Tam giác Olympiad](#cs-3) · [4. Phép Biến hình & Hình học Xạ ảnh](#cs-4) · [5. Bộ giải Đa năng, Tiếp tuyến & Đo lường](#cs-5) · [6. Truy xuất Số học, Tính toán & Xuất TikZ](#cs-6) · [7. Điều kiện Logic & Kiểm chứng Định lý](#cs-7) · [8. Quét Tham số, Cực trị & Quỹ tích](#cs-8) · [9. Vẽ Hình & Hệ thống Theme](#cs-9) · [10. Chú giải & Hiển thị Mã nguồn](#cs-10)

<a id="cs-1"></a>
### 2.1. Thiết lập, Vòng đời & Phạm vi (11 mục)

| Nhóm | Lệnh / Môi trường | Mô tả nhanh |
|---|---|---|
| Phiên bản & Thiết lập toàn cục | [`\GeoVersion`](#cmd-geoversion) | Trả về phiên bản package dưới dạng văn bản có thể khai triển. |
|  | [`\GeoVersionDate`](#cmd-geoversiondate) | Trả về ngày phát hành theo dạng `yyyy/mm/dd`; có thể khai triển. |
|  | [`\GeoRequireVersion`](#cmd-georequireversion) | Gói giao diện gọi lệnh này ngay sau `\RequirePackage{fastgeo}`: một lỗi khi bản fastgeo đang nạp cũ hơn bản yêu cầu; im lặng nếu bằng hoặc mới hơn. |
|  | [`\GeoSetup`](#cmd-geosetup) | Thiết lập chính sách báo lỗi, ghi đè ID, dung sai và chế độ tương thích. |
|  | [`\GeoSetupPush`](#cmd-geosetuppush) | Lưu các giá trị thiết lập hiện hành của `\GeoSetup` vào ngăn xếp (`on-error`, `overwrite`, `legacy-zero`, `tol`, `assert-legacy`, `snap-zero`, `surd-search`, `triangle-objects`, `compat`). |
|  | [`\GeoSetupPop`](#cmd-geosetuppop) | Khôi phục bộ giá trị thiết lập đã lưu gần nhất bởi `\GeoSetupPush`. |
|  | [`\GeoSetSeed`](#cmd-geosetseed) | Đặt hạt giống số nguyên cho bộ sinh điểm ngẫu nhiên để tái lập cấu hình. |
| Quản lý vòng đời & Phạm vi | [`\GeoClearWorkspace`](#cmd-geoclearworkspace) | Quên toàn bộ đối tượng đã đăng ký trong workspace. |
|  | [`\GeoScopeBegin`](#cmd-geoscopebegin) | Ghi mốc đối tượng hiện tại để các đối tượng tạo sau mốc được quên khi kết thúc scope. |
|  | [`\GeoScopeEnd`](#cmd-geoscopeend) | Đóng scope trong cùng và quên các đối tượng tạo sau mốc tương ứng; không khôi phục giá trị cũ của ID bị ghi đè. |
|  | [Môi trường `GeoScope`](#cmd-geoscope) | Tạo nhóm TeX và scope đối tượng; nhận các khóa setup khi mở. |

<a id="cs-2"></a>
### 2.2. Khởi tạo Đối tượng Hình học Cơ bản (14 mục)

| Nhóm | Lệnh / Môi trường | Mô tả nhanh |
|---|---|---|
| Điểm & Vector | [`\GeoPoint`](#cmd-geopoint) | Tạo điểm 2D/3D từ tọa độ, phép dựng, phép biến hình hoặc bộ sinh ngẫu nhiên. |
|  | [`\GeoVector`](#cmd-geovector) | Tạo vector bằng cách gọi bộ dựng điểm với `type=vector`. |
| Đường thẳng & Mặt phẳng | [`\GeoLine`](#cmd-geoline) | Tạo đường thẳng 2D/3D từ các điểm, phương trình, vector, điều kiện vuông góc/song song hoặc phép dựng chuyên biệt. |
|  | [`\GeoPlane`](#cmd-geoplane) | Tạo mặt phẳng 3D theo phương trình, điểm và pháp tuyến, ba điểm hoặc quan hệ với các đối tượng khác. |
| Đường tròn, Mặt cầu, Cung & Hình quạt | [`\GeoCircle`](#cmd-geocircle) | Tạo đường tròn 2D từ tâm, bán kính, đường kính, các điểm đi qua hoặc một phép dựng đường tròn chuyên biệt. |
|  | [`\GeoSphere`](#cmd-geosphere) | Tạo mặt cầu 3D; dùng chung họ khóa `fastgeo/hypersphere` với đường tròn. |
|  | [`\GeoArc`](#cmd-geoarc) | Tạo cung tròn từ đường tròn hoặc tâm–bán kính và hai góc, hay từ các điểm/điều kiện dây cung. |
|  | [`\GeoSector`](#cmd-geosector) | Tạo miền quạt tròn, viên phân hoặc vành khăn theo `type=sector`, `segment`, `annulus`. |
| Đường Conic | [`\GeoConic`](#cmd-geoconic) | Tạo conic dạng ellipse, hyperbola hoặc parabola, từ tham số hình học, phương trình hoặc năm điểm. |
|  | [`\GeoEllipse`](#cmd-geoellipse) | Gọi bộ dựng conic với `type=ellipse`; có thể đặt tâm và bán trục hoặc hai tiêu điểm và tổng khoảng cách. |
|  | [`\GeoHyperbola`](#cmd-geohyperbola) | Gọi bộ dựng conic với `type=hyperbola`; có thể dùng tâm và bán trục hoặc tiêu điểm và hiệu khoảng cách. |
|  | [`\GeoParabola`](#cmd-geoparabola) | Gọi bộ dựng conic với `type=parabola`. |
| Tam giác & Đối tượng Dẫn xuất | [`\GeoTriangle`](#cmd-geotriangle) | Tạo tam giác từ ba điểm, tính các đại lượng và tạo các đối tượng con theo mức chi tiết. |
|  | [`\GeoRealize`](#cmd-georealize) | Dựng ngay các đối tượng con chưa có của tam giác lean. |

<a id="cs-3"></a>
### 2.3. Dựng hình Cổ điển & Hình học Tam giác Olympiad (30 mục)

| Nhóm | Lệnh / Môi trường | Mô tả nhanh |
|---|---|---|
| Phép dựng cốt lõi (hỗ trợ cả dạng vị trí & key–value) | [`\GeoMidpoint`](#cmd-geomidpoint) | Dựng trung điểm của hai điểm bằng dạng vị trí hoặc dạng key–value. |
|  | [`\GeoPointReflect`](#cmd-geopointreflect) | Dạng vị trí của phép phản xạ: Q là ảnh của P qua đối tượng across, có thể là điểm, đường hoặc mặt phẳng. |
|  | [`\GeoPerpendicularLineFromPoints`](#cmd-geoperpendicularlinefrompoints) | Dựng đường thẳng phẳng qua P và vuông góc với đường AB. |
|  | [`\GeoCircumcenterFromPoints`](#cmd-geocircumcenterfrompoints) | Dựng tâm ngoại tiếp từ ba điểm, tùy chọn lưu bán kính vào một scalar. |
|  | [`\GeoOrthocenter`](#cmd-geoorthocenter) | Dựng trực tâm của tam giác có ba đỉnh cho trước. |
|  | [`\GeoAngleBisector`](#cmd-geoanglebisector) | Dựng đường phân giác trong tại điểm đầu tiên `A` của góc $BAC$. |
|  | [`\GeoAngleBisectorEx`](#cmd-geoanglebisectorex) | Dựng đường phân giác ngoài tại `A`. |
|  | [`\GeoIncenterAndContacts`](#cmd-geoincenterandcontacts) | Dựng tâm nội tiếp và ba tiếp điểm trên các cạnh BC, CA, AB theo thứ tự. |
| Tọa độ Trọng tâm, Tam tuyến & Tâm Nâng cao | [`\GeoPointBarycentric`](#cmd-geopointbarycentric) | Dựng điểm theo ba trọng số barycentric đối với ba đỉnh tam giác. |
|  | [`\GeoPointTrilinear`](#cmd-geopointtrilinear) | Dựng điểm theo tọa độ tam tuyến x:y:z, tương đương trọng số barycentric ax:by:cz. |
|  | [`\GeoToBarycentric`](#cmd-geotobarycentric) | Chuyển một điểm sang ba tọa độ trọng tâm chuẩn hóa có tổng bằng 1 và lưu vào ba scalar. |
|  | [`\GeoGergonnePoint`](#cmd-geogergonnepoint) | Dựng điểm Gergonne của tam giác: giao ba đường nối đỉnh với tiếp điểm nội tiếp trên cạnh đối diện. |
|  | [`\GeoNagelPoint`](#cmd-geonagelpoint) | Dựng điểm Nagel của tam giác, có tọa độ trọng tâm (s-a:s-b:s-c). |
|  | [`\GeoSchifflerPoint`](#cmd-geoschifflerpoint) | Dựng điểm Schiffler của tam giác, nơi đồng quy các đường Euler của ABC, IBC, ICA, IAB với I là tâm nội tiếp. |
|  | [`\GeoOrthopole`](#cmd-geoorthopole) | Dựng cực trực giao của một đường thẳng đối với tam giác bằng các hình chiếu của ba đỉnh và các đường vuông góc tương ứng. |
| Đường tròn & Điểm Đặc biệt Olympiad | [`\GeoExMixtilinearCircle`](#cmd-geoexmixtilinearcircle) | Dựng đường tròn mixtilinear bàng tiếp tại đỉnh chọn của tam giác, tiếp xúc với hai đường cạnh và tiếp xúc ngoài đường tròn ngoại tiếp. |
|  | [`\GeoHaggeCircle`](#cmd-geohaggecircle) | Dựng đường tròn Hagge của điểm P đối với tam giác. |
|  | [`\GeoTerquemCircle`](#cmd-geoterquemcircle) | Dựng đường tròn đi qua ba chân cevian của điểm P đối với tam giác. |
|  | [`\GeoTerquemPoint`](#cmd-geoterquempoint) | Dựng điểm Terquem từ các giao điểm thứ hai của đường tròn cevian với ba đường cạnh. |
|  | [`\GeoTerquemPoints`](#cmd-geoterquempoints) | Tên đồng nghĩa của GeoTerquemPoint; lệnh tạo một điểm, không phải một cặp điểm. |
| Các Đường thẳng & Định lý Cổ điển | [`\GeoLemoineAxis`](#cmd-geolemoineaxis) | Dựng trục Lemoine bằng các giao điểm của tiếp tuyến tại đỉnh với đường cạnh đối diện. |
|  | [`\GeoNewtonLine`](#cmd-geonewtonline) | Dựng đường Newton–Gauss của tứ giác toàn phần qua trung điểm các đường chéo. |
|  | [`\GeoDrozFarnyLine`](#cmd-geodrozfarnyline) | Dựng đường Droz–Farny từ hai đường vuông góc qua trực tâm. Hướng đường đầu được chọn bằng angle hoặc line. |
|  | [`\GeoMiquelPoint`](#cmd-geomiquelpoint) | Dựng điểm Miquel của bốn đường thẳng ở vị trí tổng quát, là điểm chung của các đường tròn ngoại tiếp tam giác tạo bởi chúng. |
|  | [`\GeoDesarguesAxis`](#cmd-geodesarguesaxis) | Dựng trục Desargues của hai tam giác phối cảnh, chứa các giao điểm của những cặp cạnh tương ứng. |
|  | [`\GeoPascalLine`](#cmd-geopascalline) | Dựng đường Pascal của sáu điểm trên conic theo thứ tự lục giác. |
|  | [`\GeoPappusLine`](#cmd-geopappusline) | Dựng đường Pappus của hai bộ ba điểm thẳng hàng. |
|  | [`\GeoSimsonLine`](#cmd-geosimsonline) | Dựng đường qua các chân chiếu của P lên ba đường cạnh tam giác. |
|  | [`\GeoSteinerLine`](#cmd-geosteinerline) | Dựng đường qua các ảnh phản xạ của P trên ba đường cạnh khi P thuộc đường tròn ngoại tiếp. |
|  | [`\GeoMongeLine`](#cmd-geomongeline) | Dựng đường Monge qua ba tâm vị tự ngoài của ba cặp đường tròn. |

<a id="cs-4"></a>
### 2.4. Phép Biến hình & Hình học Xạ ảnh (17 mục)

| Nhóm | Lệnh / Môi trường | Mô tả nhanh |
|---|---|---|
| Biến hình Affine & Nghịch đảo (điểm, đường thẳng, đường tròn) | [`\GeoTranslation`](#cmd-geotranslation) | Tạo ảnh của điểm, đường thẳng phẳng hoặc đường tròn phẳng qua phép tịnh tiến theo vector cho trước. |
|  | [`\GeoRotation`](#cmd-georotation) | Quay điểm (2D hoặc 3D quanh `axis=`), đường thẳng phẳng hoặc đường tròn phẳng một góc `angle` (độ, ngược chiều kim đồng hồ) quanh `center`. |
|  | [`\GeoReflection`](#cmd-georeflection) | Tên đồng nghĩa 100% của `\GeoPointReflection`; hỗ trợ đối xứng trục/tâm/mặt phẳng (điểm) cho `point`, `line`, `circle`, `object`. |
|  | [`\GeoPointReflection`](#cmd-geopointreflection) | Tạo ảnh đối xứng của điểm, đường thẳng phẳng hoặc đường tròn phẳng qua một điểm, đường hoặc mặt phẳng (điểm). |
|  | [`\GeoHomothety`](#cmd-geohomothety) | Tạo ảnh P' = O + k(P-O) của điểm, đường thẳng phẳng hoặc đường tròn phẳng qua phép vị tự tâm O, tỉ số k. |
|  | [`\GeoGlideReflection`](#cmd-geoglidereflection) | Phản xạ đối tượng (`point`, `line`, `circle`, `object`) qua đường (`across=`/`axis=`) rồi tịnh tiến theo thành phần vector song song với đường đó. |
|  | [`\GeoInversion`](#cmd-geoinversion) | Tạo ảnh nghịch đảo của điểm, đường thẳng phẳng hoặc đường tròn phẳng (`object=`) qua đường tròn (`circle=`) hoặc mặt cầu (điểm 3D). |
|  | [`\GeoSpiral`](#cmd-geospiral) | Thực hiện phép vị tự quay (spiral similarity) tâm `center`, góc `angle`, tỉ số `ratio` cho `point`, `line`, `circle`, `object` trong mặt phẳng 2D. |
| Tâm Đồng dạng, Tâm Vị tự & Chia đoạn | [`\GeoSpiralCenter`](#cmd-geospiralcenter) | Dựng tâm đồng dạng thuận ánh xạ đầu mút của đoạn thứ nhất sang đầu mút tương ứng của đoạn thứ hai. |
|  | [`\GeoSimilarityCenter`](#cmd-geosimilaritycenter) | Tên đồng nghĩa của GeoSpiralCenter. |
|  | [`\GeoHomothetyCenter`](#cmd-geohomothetycenter) | Dựng tâm vị tự ngoài hoặc trong của hai đường tròn theo branch=external hoặc internal. |
|  | [`\GeoHomotheticCenter`](#cmd-geohomotheticcenter) | Tên đồng nghĩa của GeoHomothetyCenter. |
|  | [`\GeoDivideSegment`](#cmd-geodividesegment) | Dựng điểm P=(A-rB)/(1-r) theo tỉ số đại số r. |
| Cực, Đối cực & Hàng điểm Điều hòa | [`\GeoPolarLine`](#cmd-geopolarline) | Dựng đường đối cực của điểm đối với đường tròn. |
|  | [`\GeoPolePoint`](#cmd-geopolepoint) | Dựng điểm cực của đường thẳng đối với đường tròn. |
|  | [`\GeoHarmonicConjugate`](#cmd-geoharmonicconjugate) | Dựng điểm D liên hợp điều hòa với C đối với A và B, thỏa tỉ số kép (A,B;C,D)=-1. |
|  | [`\GeoHarmonicPoint`](#cmd-geoharmonicpoint) | Tên đồng nghĩa của GeoHarmonicConjugate. |

<a id="cs-5"></a>
### 2.5. Bộ giải Đa năng, Tiếp tuyến & Đo lường (10 mục)

| Nhóm | Lệnh / Môi trường | Mô tả nhanh |
|---|---|---|
| Bộ giải đa năng | [`\GeoSolve`](#cmd-geosolve) | Chạy bộ giải theo `type`: giao điểm, hình chiếu, khoảng cách, góc, phép biến hình và các phép dựng nâng cao. |
| Tiếp tuyến chung & Đẳng phương | [`\GeoBitangents`](#cmd-geobitangents) | Dựng các tiếp tuyến chung ngoài và trong của hai đường tròn, đồng thời có thể đặt tên các tiếp điểm. |
|  | [`\GeoRadicalAxis`](#cmd-georadicalaxis) | Dựng trục đẳng phương của hai đường tròn; kết quả là đối tượng đường thẳng. |
|  | [`\GeoRadicalCenter`](#cmd-georadicalcenter) | Dựng tâm đẳng phương của ba đường tròn. Kết quả không xác định khi ba tâm thẳng hàng. |
|  | [`\GeoPower`](#cmd-geopower) | Tính phương tích của điểm P đối với đường tròn (O,r): \|PO\|²-r². |
|  | [`\GeoTangentLength`](#cmd-geotangentlength) | Tính độ dài tiếp tuyến từ điểm tới đường tròn. Điểm trong đường tròn cho kết quả nan theo mặc định. |
| Đo lường trực tiếp | [`\GeoDistance`](#cmd-geodistance) | Tính khoảng cách Euclid giữa hai điểm 2D/3D. |
|  | [`\GeoAngle`](#cmd-geoangle) | Tính góc giữa ba điểm (đỉnh ở giữa) hoặc hai đường thẳng; mặc định dùng độ và góc không hướng. |
|  | [`\GeoPolygonArea`](#cmd-geopolygonarea) | Tính trị tuyệt đối diện tích đa giác phẳng theo công thức dây giày. |
|  | [`\GeoPolygonSignedArea`](#cmd-geopolygonsignedarea) | Tính diện tích đa giác có dấu theo thứ tự đỉnh. Thứ tự ngược chiều kim đồng hồ cho dấu dương. |

<a id="cs-6"></a>
### 2.6. Truy xuất Số học, Tính toán & Xuất TikZ (10 mục)

| Nhóm | Lệnh / Môi trường | Mô tả nhanh |
|---|---|---|
| Truy xuất số học, tính biểu thức & định dạng xuất | [`\GeoVal`](#cmd-geoval) | Đọc giá trị số của `id.attr` hoặc scalar `id` dưới dạng văn bản có thể khai triển. |
|  | [`\GeoValP`](#cmd-geovalp) | Đọc như `\GeoVal`, nhưng đặt kết quả trong ngoặc tròn để dùng an toàn trong biểu thức có lũy thừa hoặc dấu âm. |
|  | [`\GeoValCheck`](#cmd-geovalcheck) | Kiểm tra sự tồn tại của đối tượng và thuộc tính, không in kết quả. |
|  | [`\GeoValStrict`](#cmd-geovalstrict) | Kiểm tra như GeoValCheck rồi in giá trị số dạng văn bản; dữ liệu thiếu được báo và cho nan. |
|  | [`\GeoCalc`](#cmd-geocalc) | Đánh giá biểu thức l3fp và trả về số dạng văn bản có thể khai triển, tối đa khoảng 16 chữ số có nghĩa. |
|  | [`\GeoNum`](#cmd-geonum) | Đọc tham chiếu id.attr đã tồn tại hoặc đánh giá đối số như biểu thức l3fp. |
|  | [`\GeoPrint`](#cmd-geoprint) | In tọa độ, phương trình hoặc trường dữ liệu của đối tượng ở dạng toán học, với định dạng `surd`, `frac`, `dec`, `raw`. |
|  | [`\GeoGet`](#cmd-geoget) | Lấy kết quả đã định dạng và gán vào macro chỉ định bởi `into=\macro`; lệnh không trực tiếp in kết quả. |
|  | [`\GeoTypeOf`](#cmd-geotypeof) | *(Expandable)* Trả về chuỗi kiểu nội bộ của đối tượng (`point`, `line2d`, `circle`, `triangle`, `conic`, `arc`, `sector`, ...) hoặc rỗng nếu chưa định nghĩa. |
|  | [`\GeoClipVal`](#cmd-geoclipval) | *(Expandable)* Đọc biên hộp cắt hiện hành của `\GeoAutoClip` theo khóa `xmin`, `ymin`, `xmax`, `ymax`. |

<a id="cs-7"></a>
### 2.7. Điều kiện Logic & Kiểm chứng Định lý (25 mục)

| Nhóm | Lệnh / Môi trường | Mô tả nhanh |
|---|---|---|
| Rẽ nhánh điều kiện (11 lệnh) | [`\GeoIfDefined`](#cmd-geoifdefined) | Chạy nhánh then khi đối tượng tồn tại và các số xác định nó đều hữu hạn (không phải `nan`, không vô cực); với `<id>.<attr>`, khi thuộc tính đó tồn tại và hữu hạn. |
|  | [`\GeoIfType`](#cmd-geoiftype) | Chạy nhánh then khi kiểu của `<id>` khớp một trong các kiểu liệt kê trong `<clist>` (vd `line2d,line3d`). |
|  | [`\GeoIfThemesOn`](#cmd-geoifthemeson) | *(Expandable)* Chạy nhánh then khi `\GeoSetup{themes=true}` đang bật, ngược lại chạy else. |
|  | [`\GeoIfClipActive`](#cmd-geoifclipactive) | Chạy nhánh then khi `\GeoAutoClip` đang hoạt động trong phạm vi hình hiện tại. |
|  | [`\GeoIfCollinear`](#cmd-geoifcollinear) | Chạy nhánh then khi ba điểm thẳng hàng trong dung sai; ngược lại chạy else. |
|  | [`\GeoIfConcyclic`](#cmd-geoifconcyclic) | Chạy nhánh then khi bốn điểm cùng thuộc một đường tròn trong dung sai. |
|  | [`\GeoIfConcurrent`](#cmd-geoifconcurrent) | Chạy nhánh then khi ba đường đồng quy trong dung sai; hai đường trùng và đường thứ ba cũng được tính là đồng quy. |
|  | [`\GeoIfParallel`](#cmd-geoifparallel) | Chạy nhánh then khi hai đường song song hoặc trùng nhau trong dung sai. |
|  | [`\GeoIfPerpendicular`](#cmd-geoifperpendicular) | Chạy nhánh then khi hai đường vuông góc trong dung sai. |
|  | [`\GeoIfTangent`](#cmd-geoiftangent) | Chạy nhánh then khi một đường thẳng tiếp xúc một đường tròn trong dung sai. |
|  | [`\GeoIfInside`](#cmd-geoifinside) | Chạy nhánh then khi điểm $P$ nằm trong tam giác $ABC$: các tọa độ trọng tâm của $P$ đều $\ge -\mathrm{tol}$ (biên được tính là trong; với `strict=true` đòi $>\mathrm{tol}$). |
| Kiểm chứng định lý PASS/FAIL (14 lệnh) | [`\GeoAssertCollinear`](#cmd-geoassertcollinear) | Đo sai số thẳng hàng của ba điểm hoặc nhiều hơn (mỗi điểm sau hai điểm đầu được so với đường thẳng qua hai điểm đó; sai số báo cáo là lớn nhất) và in PASS/FAIL, hoặc lưu kết quả theo các khóa đầu ra. |
|  | [`\GeoAssertConcyclic`](#cmd-geoassertconcyclic) | Đo sai số đồng viên của bốn điểm hoặc nhiều hơn: đường tròn đi qua ba điểm đầu, sai số là lớn nhất của \|khoảng cách − bán kính\| / bán kính trên các điểm còn lại. |
|  | [`\GeoAssertConcurrent`](#cmd-geoassertconcurrent) | Đo sai số đồng quy của ba đường thẳng hoặc nhiều hơn (giao điểm của hai đường đầu, khoảng cách tới các đường còn lại). |
|  | [`\GeoAssertOrthogonal`](#cmd-geoassertorthogonal) | Đo sai số vuông góc của hai đường thẳng (hoặc hai mặt phẳng, hai vectơ). |
|  | [`\GeoAssertTangent`](#cmd-geoasserttangent) | Đo sai số tiếp xúc giữa đường thẳng và đường tròn, hoặc giữa hai đường tròn, rồi in hoặc lưu PASS/FAIL. |
|  | [`\GeoAssertParallel`](#cmd-geoassertparallel) | Đo sai số song song của hai đường thẳng (hoặc hai mặt phẳng): $\|\vec u\times\vec v\|/(\|\vec u\|\|\vec v\|)$ với $\vec u,\vec v$ là hai vectơ chỉ phương (pháp tuyến). |
|  | [`\GeoAssertMidpoint`](#cmd-geoassertmidpoint) | Kiểm tra $M$ là trung điểm của $AB$. |
|  | [`\GeoAssertEqualDistances`](#cmd-geoassertequaldistances) | Kiểm tra các đoạn lấy theo cặp bằng nhau: $\|AB\|=\|CD\|=\dots$ Sai số là lớn nhất của $\|d_i-d_1\|/\max(d_i,d_1)$ (0 khi cả hai bằng 0). |
|  | [`\GeoAssertBisector`](#cmd-geoassertbisector) | Kiểm tra đường thẳng $AP$ là phân giác trong của góc $BAC$: sai số là $\|\angle BAP-\angle PAC\|/\pi$, nên phân giác ngoài cho $1/2$. |
|  | [`\GeoAssertSupplementary`](#cmd-geoassertsupplementary) | Kiểm tra $\angle ABC+\angle DEF=180^\circ$ (đỉnh là điểm thứ hai và thứ năm). |
|  | [`\GeoAssertPower`](#cmd-geoassertpower) | Kiểm tra phương tích của $P$ đối với đường tròn phẳng $K$ bằng số `value`: sai số $\|\mathrm{pow}-v\|/\max(\|\mathrm{pow}\|,\|v\|,r^2)$. |
|  | [`\GeoAssertEqualPower`](#cmd-geoassertequalpower) | Kiểm tra phương tích của $P$ đối với $K$ bằng phương tích của $Q$ đối với $L$ (đường tròn phẳng). |
|  | [`\GeoAssertBetween`](#cmd-geoassertbetween) | Kiểm tra $M$ thuộc đoạn $AB$: sai số là $\max(\|\vec{AM}\times\vec{AB}\|/\|AB\|^2,\,-t,\,t-1,\,0)$ với $t=\vec{AM}\cdot\vec{AB}/\|AB\|^2$. |
|  | [`\GeoAssertInside`](#cmd-geoassertinside) | Kiểm tra $P$ nằm trong (hoặc trên biên) tam giác $ABC$: sai số là $\max(0,-\min\lambda_i)$ với $\lambda_i$ là các tọa độ trọng tâm của $P$. |

<a id="cs-8"></a>
### 2.8. Quét Tham số, Cực trị & Quỹ tích (3 mục)

| Nhóm | Lệnh / Môi trường | Mô tả nhanh |
|---|---|---|
| Quét tham số, cực trị & quỹ tích | [`\GeoSweep`](#cmd-geosweep) | Lặp thân mã với các giá trị từ from đến to theo bước step. Điểm cuối được chạy khi rơi trên lưới bước quét. |
|  | [`\GeoOptimize`](#cmd-geooptimize) | Lấy mẫu đại lượng target theo tham số rồi tinh chỉnh quanh mẫu tốt nhất bằng tìm kiếm tỉ lệ vàng. |
|  | [`\GeoLocusPlot`](#cmd-geolocusplot) | Chạy thân mã qua các giá trị tham số và nối các vị trí của điểm thành quỹ tích TikZ. |

<a id="cs-9"></a>
### 2.9. Vẽ Hình & Hệ thống Theme (26 mục)

| Nhóm | Lệnh / Môi trường | Mô tả nhanh |
|---|---|---|
| Lệnh vẽ & trình bày tích hợp trong `fastgeo.sty` | [`\GeoExportCoords`](#cmd-geoexportcoords) | Xuất tọa độ, macro và đường dẫn TikZ cho danh sách đối tượng; các điểm 3D được chiếu lên mặt phẳng theo cấu hình. |
|  | [`\GeoActivateLayers`](#cmd-geoactivatelayers) | Kích hoạt thứ tự lớp TikZ geo-fill, geo-grid, main, geo-main, geo-nodes và các style lớp tương ứng. |
|  | [`\GeoAutoClip`](#cmd-geoautoclip) | Thiết lập miền cắt theo bounding box (`fit-width`, `outlier-factor`, `label-margin=` bảo vệ nhãn biên, `<TikZ opts>` trực tiếp và cắt Liang–Barsky). |
|  | [`\GeoAutoLabel`](#cmd-geoautolabel) | Tự đặt nhãn điểm bằng lực đẩy (dịch chuyển screen-space bất biến theo `scale=`, hỗ trợ `distance-mode=`, `labels={...}`, `<TikZ opts>` trực tiếp). |
|  | [`\GeoDrawLine`](#cmd-geodrawline) | Vẽ đối tượng đường thẳng `line2d` (`length=<d>`) hoặc đoạn kéo dài qua 2 điểm (`extend=`/`overshoot=`, legacy). |
|  | [`\GeoMarkRightAngle`](#cmd-geomarkrightangle) | Vẽ dấu vuông tại điểm giữa của danh sách ba điểm (nhận `<TikZ opts>` trực tiếp và `size=` hỗ trợ đơn vị `pt`). |
|  | [`\GeoMarkAngle`](#cmd-geomarkangle) | Vẽ một hoặc nhiều cung đánh dấu góc; điểm ở giữa danh sách là đỉnh (nhận `<TikZ opts>` trực tiếp). |
|  | [`\GeoMarkEqualSegments`](#cmd-geomarkequalsegments) | Vẽ các vạch bằng nhau ở giữa những đoạn lấy theo từng cặp điểm liên tiếp (nhận `<TikZ opts>` trực tiếp). |
| Gói vẽ `fastgeo-draw.sty` | [Môi trường `geofigure`](#cmd-geofigure) | Môi trường TikZ cô lập phạm vi, cấu hình, `theme=` (`default`/`exam`/`textbook`/`slide`), phân lớp `layers=true\|false` và cầu nối 3D (`projection=`, `view=`, `axes=`). |
|  | [`\GeoDraw`](#cmd-geodraw) | Lệnh vẽ đa hình một chạm: tự nhận diện `\GeoTypeOf` và điều phối cho 11 kiểu (`point`, `line2d`, `circle`, `arc`, `triangle`, `ellipse`, `hyperbola`, `parabola`, `sector`, `segment`, `annulus`). |
|  | [`\GeoDrawPoint`](#cmd-geodrawpoint) | Vẽ chấm điểm cho danh sách điểm 2D/3D (`size=<dim\|num>`, mặc định `1.4pt`, hỗ trợ `role=`, bỏ qua `nan`). |
|  | [`\GeoDrawSegment`](#cmd-geodrawsegment) | Vẽ đoạn thẳng nối đúng 2 điểm 2D/3D (`extend=<d>`, `overshoot=<d>`, `role=`, `hidden`). |
|  | [`\GeoDrawLine`](#cmd-geodrawline) | Vẽ đối tượng đường thẳng `line2d`/`line3d` (tự cắt theo `\GeoAutoClip` hoặc `length=<d>`) hoặc đoạn kéo dài qua 2 điểm. |
|  | [`\GeoDrawCircle`](#cmd-geodrawcircle) | Vẽ một hoặc nhiều đường tròn phẳng (`role=`, kiểm tra kiểu bằng `\GeoIfType`). |
|  | [`\GeoDrawArc`](#cmd-geodrawarc) | Vẽ một hoặc nhiều cung tròn phẳng (`arc`). |
|  | [`\GeoDrawPolygon`](#cmd-geodrawpolygon) | Vẽ đa giác khép kín từ 3 điểm 2D/3D trở lên. |
|  | [`\GeoDrawTriangle`](#cmd-geodrawtriangle) | Vẽ trực tiếp một hoặc nhiều đối tượng tam giác `triangle` từ ID của nó (`T`). |
|  | [`\GeoDrawConic`](#cmd-geodrawconic) | Vẽ trực tiếp `ellipse`, `hyperbola` (2 nhánh, `domain=-1.8:1.8`) hoặc `parabola` (`domain=-4:4`, `samples=80`). |
|  | [`\GeoDrawSector`](#cmd-geodrawsector) | Vẽ trực tiếp miền hình quạt (`sector`), viên phân (`segment`) hoặc vành khăn (`annulus`, `even odd rule`) kèm tô màu `fill`. |
|  | [`\GeoDrawVector`](#cmd-geodrawvector) | Vẽ mũi tên vector (`->`) từ 1 vector `{V}` (gốc `(0,0)`) hoặc 2 điểm `{A,B}` (hỗ trợ 2D/3D). |
|  | [`\GeoDrawRay`](#cmd-geodrawray) | Vẽ tia từ gốc `A` qua điểm hướng `B` với độ dài `length=<d>` (mặc định `8`, hỗ trợ 2D/3D). |
|  | [`\GeoDrawLabel`](#cmd-geodrawlabel) | Đặt nhãn điểm 2D/3D (`pos=<anchor>`, `text=<code>`, `auto=true` ủy quyền sang `\GeoAutoLabel` kèm `auto-avoid=true` mặc định). |
|  | [`\GeoDefineTheme`](#cmd-geodefinetheme) | Định nghĩa theme mới (Theme Engine 3 tầng kế thừa `primary`, hỗ trợ `inherits=<parent>` trên 20 phần tử). |
|  | [`\GeoTheme`](#cmd-geotheme) | Kích hoạt theme cho toàn tài liệu (`default`, `exam`, `textbook`, `slide`, hoặc theme tùy biến). |
|  | [`\GeoThemeStyle`](#cmd-geothemestyle) | *(Expandable)* Trả về chuỗi tùy chọn TikZ của một phần tử trong theme hiện hành (rơi về `default` khi `themes=false`). |

<a id="cs-10"></a>
### 2.10. Chú giải & Hiển thị Mã nguồn (5 mục)

| Nhóm | Lệnh / Môi trường | Mô tả nhanh |
|---|---|---|
| Chú giải & hiển thị mã | [`\GeoPrintLegend`](#cmd-geoprintlegend) | In bảng tên, loại và dữ liệu của danh sách đối tượng; có thể tùy chỉnh định dạng số và tiêu đề cột. |
|  | [`\GeoLegendBox`](#cmd-geolegendbox) | In bảng GeoPrintLegend với cấu hình cột mặc định dành phần lớn bề rộng cho dữ liệu. |
|  | [`\GeoCodeRule`](#cmd-geocoderule) | Vẽ đường kẻ ngang dày 0.6pt, mặc định màu gray!40 khi có hỗ trợ màu. |
|  | [`\GeoVerbatimSetup`](#cmd-geoverbatimsetup) | Đặt cấu hình fancyvrb với số dòng bên trái, khoảng cách số dòng 6pt và commandchars=none. |
|  | [Môi trường `GeoCode`](#cmd-geocode) | Hiển thị nguyên dạng mã nguồn với số dòng và cỡ chữ small. |

---

<a id="sec-3-syntax-keys"></a>
<a id="appendix-a"></a>
## 3. Quy ước Cú pháp & Hệ thống Khóa `l3keys`

> Các quy tắc cốt lõi: mọi khóa `id=`, `out=`, `result=` dùng thống nhất ở `\GeoSolve` từ v2.3.0; tọa độ thành phần đọc bằng dot-notation (`{A.x}`, `{A.y}`, `{A.z}`); xem chi tiết danh mục toàn bộ **37 họ khóa `l3keys`** bên dưới.

### 3.1. Danh mục Vét cạn Toàn bộ 37 Họ khóa `l3keys`

### A.1. 34 Họ khóa của `fastgeo.sty` (v2.4.0)

Các bảng này liệt kê mọi khóa được khai báo trong các họ mà giao diện công khai sử dụng, kể cả tên đồng nghĩa. Kiểu `token list` trong triển khai có thể chứa biểu thức số hoặc ID; kiểu ngữ nghĩa được ghi cụ thể khi xác định được. Khóa không liên quan đến nhánh `type` hiện tại không tự kích hoạt phép dựng đó.

- [`fastgeo/setup`](#keys-fastgeo-setup)
- [`fastgeo/point`](#keys-fastgeo-point)
- [`fastgeo/triangle`](#keys-fastgeo-triangle)
- [`fastgeo/triangle/centers`](#keys-fastgeo-triangle-centers)
- [`fastgeo/line`](#keys-fastgeo-line)
- [`fastgeo/plane`](#keys-fastgeo-plane)
- [`fastgeo/hypersphere`](#keys-fastgeo-hypersphere)
- [`fastgeo/solve`](#keys-fastgeo-solve)
- [`fastgeo/sweep`](#keys-fastgeo-sweep)
- [`fastgeo/pred`](#keys-fastgeo-pred)
- [`fastgeo/predinside`](#keys-fastgeo-predinside)
- [`fastgeo/conic`](#keys-fastgeo-conic)
- [`fastgeo/arc`](#keys-fastgeo-arc)
- [`fastgeo/sector`](#keys-fastgeo-sector)
- [`fastgeo/print`](#keys-fastgeo-print)
- [`fastgeo/get`](#keys-fastgeo-get)
- [`fastgeo/tikz`](#keys-fastgeo-tikz)
- [`fastgeo/mark right angle`](#keys-fastgeo-mark-right-angle)
- [`fastgeo/mark equal segments`](#keys-fastgeo-mark-equal-segments)
- [`fastgeo/mark angle`](#keys-fastgeo-mark-angle)
- [`fastgeo/draw line`](#keys-fastgeo-draw-line)
- [`fastgeo/auto clip`](#keys-fastgeo-auto-clip)
- [`fastgeo/auto label`](#keys-fastgeo-auto-label)
- [`fastgeo/legend`](#keys-fastgeo-legend)
- [`fastgeo/bitangents`](#keys-fastgeo-bitangents)
- [`fastgeo/metric/distance`](#keys-fastgeo-metric-distance)
- [`fastgeo/metric/angle`](#keys-fastgeo-metric-angle)
- [`fastgeo/metric/area`](#keys-fastgeo-metric-area)
- [`fastgeo/assert`](#keys-fastgeo-assert)
- [`fastgeo/optimize`](#keys-fastgeo-optimize)
- [`fastgeo/locus`](#keys-fastgeo-locus)

<a id="keys-fastgeo-setup"></a>

### `fastgeo/setup`

**Dùng bởi:** `\GeoSetup`, `\GeoScope`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `seed` | Số nguyên | Hạt giống nguyên; đặt lại trạng thái bộ sinh ngẫu nhiên. |
| `on-error` | Lựa chọn: `warning`, `error`, `silent` | warning (mặc định), error hoặc silent. |
| `overwrite` | Lựa chọn: `allow`, `warn`, `error` | allow (mặc định), warn hoặc error khi định nghĩa lại ID. |
| `prefix` | Chuỗi / token list | solve: tiền tố ID điểm sinh ra; setup: được nhận nhưng không có hiệu lực. |
| `legacy-zero` | Boolean `true` / `false` | true trả 0 thay nan cho đại lượng không xác định; mặc định false. |
| `tol` | Số thực / biểu thức l3fp | Dung sai số thực; pred/assert dùng sai số tương đối. |
| `compat` | Lựa chọn: `2.1`, `2.2`, `2.3` | 2.1: legacy-zero=true, triangle-objects=all, surd-search=false, assert-legacy=true, snap-zero=false; 2.2: các mặc định của 2.2 (assert-legacy=true, snap-zero=false); 2.3: mặc định hiện nay. |
| `assert-legacy` | Boolean `true` / `false` | true: `\GeoAssertCollinear/Concyclic/Concurrent` chỉ đọc 3/4/3 đối tượng đầu như trước 2.3 (kèm cảnh báo); mặc định false. |
| `snap-zero` | Boolean `true` / `false` | true: tọa độ của giao đường–đường tròn và hai đường tròn nhỏ hơn 1e-13 kích thước hình là 0; mặc định true. |
| `preamble-commands` | Lựa chọn: `true`, `false` | true: định nghĩa ngay tám lệnh vỏ bọc (`\GeoMidpoint`, `\GeoPointReflect`, `\GeoPerpendicularLineFromPoints`, `\GeoCircumcenterFromPoints`, `\GeoOrthocenter`, `\GeoAngleBisector`, `\GeoAngleBisectorEx`, `\GeoIncenterAndContacts`) để dùng ở preamble; mặc định chúng được định nghĩa ở `\begin{document}` và chỉ khi tài liệu chưa tự định nghĩa. |
| `surd-search` | Boolean `true` / `false` | Nhận dạng căn thức mở rộng; mặc định true. |
| `triangle-objects` | Lựa chọn: `lean`, `all` | lean (mặc định) hoặc all cho các tam giác mới. |
| `themes` | Boolean `true` / `false` | (sau 2.3.0) false: các lệnh vẽ bỏ qua theme của `fastgeo-draw.sty` và dùng giá trị gõ cứng; mặc định true; `compat=2.1` / `2.2` đặt false, `compat=2.3` đặt true. Không có tác dụng khi `fastgeo-draw.sty` không được nạp. |

**Mặc định:** `on-error=warning`, `overwrite=allow`, `legacy-zero=false`, `tol=1e-9`, `triangle-objects=lean`, `surd-search=true`, `assert-legacy=false`, `snap-zero=true`, `themes=true`. `prefix` được nhận nhưng không được áp dụng. Các chính sách dùng biến toàn cục; `prefix` dùng phép gán cục bộ.

<a id="keys-fastgeo-point"></a>

### `fastgeo/point`

**Dùng bởi:** `\GeoPoint`, `\GeoVector`, `\GeoMidpoint`, `\GeoOrthopole`, `\GeoMiquelPoint`, `\GeoSchifflerPoint`, `\GeoTerquemPoint`, `\GeoTerquemPoints`, `\GeoGergonnePoint`, `\GeoNagelPoint`, `\GeoHarmonicConjugate`, `\GeoHarmonicPoint`, `\GeoPolePoint`, `\GeoHomothetyCenter`, `\GeoHomotheticCenter`, `\GeoGlideReflection`, `\GeoSpiralCenter`, `\GeoSimilarityCenter`, `\GeoDivideSegment`, `\GeoTranslation`, `\GeoPointReflection`, `\GeoHomothety`, `\GeoPointBarycentric`, `\GeoPointTrilinear`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `id` | Chuỗi / token list | ID đối tượng được tạo; ở get là ID/trường được đọc. |
| `pos` | Danh sách / bộ tọa độ | Tọa độ Descartes {x,y} hoặc {x,y,z}; có thể bọc thêm ngoặc tròn. |
| `coord` | Danh sách / bộ tọa độ | Đồng nghĩa pos. |
| `coords` | Danh sách / bộ tọa độ | Đồng nghĩa pos. |
| `x` | Chuỗi / token list | Thêm thành phần x vào danh sách tọa độ; nên nhập theo thứ tự x,y,z. |
| `y` | Chuỗi / token list | Thêm thành phần y vào danh sách tọa độ. |
| `z` | Chuỗi / token list | Thêm thành phần z vào danh sách tọa độ. |
| `polar` | Danh sách phân cách dấu phẩy, bọc `{...}` | Tọa độ cực {r,góc}; góc theo độ. |
| `cylindrical` | Danh sách phân cách dấu phẩy, bọc `{...}` | Tọa độ trụ {r,góc,z}; góc theo độ. |
| `spherical` | Danh sách phân cách dấu phẩy, bọc `{...}` | Tọa độ cầu {r,góc phương vị,góc nâng}; z=r*sin(góc nâng), các góc theo độ. |
| `type` | Chuỗi / token list | Chọn phương pháp dựng hoặc loại phép tính; xem bảng nhánh type. |
| `from` | Chuỗi / token list | Đối tượng/điểm đầu; trong vòng lặp là giá trị bắt đầu. |
| `to` | Chuỗi / token list | Đối tượng/điểm cuối; trong vòng lặp là giá trị kết thúc. |
| `unit` | Boolean `true` / `false` | Với point/vector: chuẩn hóa vector khi true; với metric/angle: deg hoặc rad. |
| `of` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đối tượng hoặc danh sách đầu vào theo nhánh. |
| `lines` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `of` trong cùng họ khóa. |
| `circles` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `of` trong cùng họ khóa. |
| `other-than` | Chuỗi / token list | ID giao điểm đã biết cần loại. |
| `exclude` | Chuỗi / token list | Đồng nghĩa `other-than` trong cùng họ khóa. |
| `weights` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách trọng số. |
| `barycentric` | Danh sách phân cách dấu phẩy, bọc `{...}` | Ba tọa độ trọng tâm; barycenter tổng quát cho phép nhiều trọng số. |
| `trilinear` | Danh sách phân cách dấu phẩy, bọc `{...}` | Ba tọa độ tam tuyến. |
| `point` | Chuỗi / token list | ID điểm đầu vào. |
| `in` | Chuỗi / token list | Tam giác/đối tượng tham chiếu. |
| `triangle` | Chuỗi / token list | Đồng nghĩa `in` trong cùng họ khóa. |
| `wrt` | Chuỗi / token list | Đồng nghĩa `in` trong cùng họ khóa. |
| `of-point` | Chuỗi / token list | ID điểm tham chiếu bổ sung. |
| `onto` | Chuỗi / token list | ID đường/mặt phẳng nhận hình chiếu. |
| `across` | Chuỗi / token list | ID điểm/đường/mặt phẳng đối xứng. |
| `which` | Chuỗi / token list | Chỉ số nhánh nghiệm, thường 1 hoặc 2. |
| `skew` | Lựa chọn: `undefined`, `midpoint` | Hai đường 3D chéo nhau: undefined hoặc midpoint. |
| `vector` | Danh sách phân cách dấu phẩy, bọc `{...}` | ID vector hoặc danh sách thành phần dịch chuyển. |
| `center` | Chuỗi / token list | ID tâm; trong conic có thể là tọa độ tâm. |
| `ratio` | Biểu thức số thực (lưu dạng chuỗi) | Tỉ số đại số; quy ước phụ thuộc phép dựng, xem mô tả lệnh. |
| `angle` | Biểu thức số thực (lưu dạng chuỗi) | Góc theo độ, trừ nơi có unit riêng. |
| `axis` | Danh sách phân cách dấu phẩy, bọc `{...}` | Trục quay 3D theo dạng mà phép quay nhận. |
| `on` | Chuỗi / token list | Đối tượng mà điểm nằm trên; random-points nhận danh sách chỉ phương pháp và dữ liệu. |
| `param` | Biểu thức số thực (lưu dạng chuỗi) | Tham số vị trí của điểm trên đường/conic. |
| `dim` | Số nguyên | Số chiều 2 hoặc 3; 0 cho phép suy ra từ dữ liệu. |
| `line` | Chuỗi / token list | ID đường thẳng đầu vào. |
| `circle` | Chuỗi / token list | ID đường tròn đầu vào. |
| `radius` | Biểu thức số thực (lưu dạng chuỗi) | Bán kính, biểu thức số thực. |
| `power` | Biểu thức số thực (lưu dạng chuỗi) | Phương tích cần dùng/giá trị mục tiêu theo phép dựng. |
| `segment1` | Danh sách phân cách dấu phẩy, bọc `{...}` | Hai ID đầu mút đoạn thứ nhất. |
| `segment2` | Danh sách phân cách dấu phẩy, bọc `{...}` | Hai ID đầu mút đoạn thứ hai. |
| `seed` | Số nguyên | Hạt giống nguyên; đặt lại trạng thái bộ sinh ngẫu nhiên. |
| `random-on` | Danh sách phân cách dấu phẩy, bọc `{...}` | Dữ liệu chọn hình để sinh điểm ngẫu nhiên trên biên. |
| `random-in` | Chuỗi / token list | ID miền/hình để sinh điểm ngẫu nhiên bên trong. |
| `range` | Danh sách phân cách dấu phẩy, bọc `{...}` | Cặp giới hạn tham số. |
| `angle-range` | Danh sách phân cách dấu phẩy, bọc `{...}` | Cặp giới hạn góc theo độ. |
| `range-x` | Danh sách phân cách dấu phẩy, bọc `{...}` | Cặp giới hạn tọa độ x. |
| `range-y` | Danh sách phân cách dấu phẩy, bọc `{...}` | Cặp giới hạn tọa độ y. |
| `range-z` | Danh sách phân cách dấu phẩy, bọc `{...}` | Cặp giới hạn tọa độ z. |
| `segment` | Danh sách phân cách dấu phẩy, bọc `{...}` | Hai ID đầu mút đoạn. |
| `sphere` | Chuỗi / token list | ID mặt cầu đầu vào. |
| `points` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `of` trong cùng họ khóa. |
| `vertices` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `of` trong cùng họ khóa. |
| `quad` | Chuỗi / token list | Đồng nghĩa `in` trong cùng họ khóa. |
| `arc` | Chuỗi / token list | ID cung tròn. |
| `base` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `of` trong cùng họ khóa. |
| `branch` | Chuỗi / token list | Chọn nhánh theo phép dựng, ví dụ external/internal. |
| `conic` | Chuỗi / token list | ID conic. |
| `ellipse` | Chuỗi / token list | Đồng nghĩa `conic` trong cùng họ khóa. |

**Mặc định chính:** `type=pos`, `unit=false`, `which=1`, `skew=undefined`, `ratio=1`, `angle=0`, `param=0`, `dim=0` (suy ra). `x`, `y`, `z` nối phần tử vào danh sách tọa độ, không gán độc lập theo vị trí.

**Tọa độ cầu:** với `spherical={r,az,el}`, $x=r\cos(el)\cos(az)$, $y=r\cos(el)\sin(az)$, $z=r\sin(el)$; các góc tính bằng độ.

<a id="keys-fastgeo-triangle"></a>

### `fastgeo/triangle`

**Dùng bởi:** `\GeoTriangle`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `objects` | Lựa chọn: `lean`, `all`, `core` | triangle: lean, all, core; assert: danh sách ID đối tượng. |
| `level` | Số nguyên | Mức chi tiết đối tượng con tam giác, từ 0 đến 5. |
| `id` | Chuỗi / token list | ID đối tượng được tạo; ở get là ID/trường được đọc. |
| `vertices` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách ID các đỉnh. |
| `centers` | Chuỗi / token list | Danh sách tâm cần dựng; có thể viết tên-tâm=ID-đầu-ra. |
| `lines` | Chuỗi / token list | Danh sách đường; ở triangle là danh sách tên đối tượng con và tên đổi tùy chọn. |
| `circles` | Chuỗi / token list | Danh sách đường tròn; ở triangle là danh sách tên đối tượng con và tên đổi tùy chọn. |
| `points` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `vertices` trong cùng họ khóa. |
| `type` | Chuỗi / token list | Chọn phương pháp dựng hoặc loại phép tính; xem bảng nhánh type. |
| `of` | Chuỗi / token list | Đối tượng hoặc danh sách đầu vào theo nhánh. |
| `point` | Chuỗi / token list | ID điểm đầu vào. |
| `derived` | Chuỗi / token list | Danh sách tam giác dẫn xuất cần dựng. |
| `all-derived` | Boolean `true` / `false` | Bật dựng toàn bộ tam giác dẫn xuất. |
| `circle` | Chuỗi / token list | ID đường tròn đầu vào. |
| `wrt` | Chuỗi / token list | Đồng nghĩa `circle` trong cùng họ khóa. |
| `center` | Chuỗi / token list | ID tâm; trong conic có thể là tọa độ tâm. |
| `ratio` | Biểu thức số thực (lưu dạng chuỗi) | Tỉ số đại số; quy ước phụ thuộc phép dựng, xem mô tả lệnh. |
| `angle` | Biểu thức số thực (lưu dạng chuỗi) | Góc theo độ, trừ nơi có unit riêng. |

**Mức dựng:** `objects=core` chỉ dựng lõi, `lean` dựng mức cơ bản và hoàn thiện khi được yêu cầu, `all` dựng toàn bộ. `level` có thể nâng mức lên tối đa 5; `all-derived=true` hoặc `derived` không rỗng yêu cầu mức 5.

<a id="keys-fastgeo-triangle-centers"></a>

### `fastgeo/triangle/centers`

Các tên tâm này có thể dùng trong cấu hình `centers={centroid=G,incenter=I,...}` của `\GeoTriangle`. Không phải khóa cấp đầu của `\GeoSetup`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `centroid` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `centroid` của tam giác. |
| `orthocenter` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `orthocenter` của tam giác. |
| `circumcenter` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `circumcenter` của tam giác. |
| `incenter` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `incenter` của tam giác. |
| `ninepoint` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `ninepoint` của tam giác. |
| `symmedian` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `symmedian` của tam giác. |
| `excenter-a` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `excenter-a` của tam giác. |
| `excenter-b` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `excenter-b` của tam giác. |
| `excenter-c` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `excenter-c` của tam giác. |
| `isodynamic1` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `isodynamic1` của tam giác. |
| `isodynamic2` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `isodynamic2` của tam giác. |
| `spieker` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `spieker` của tam giác. |
| `brocard1` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `brocard1` của tam giác. |
| `brocard2` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `brocard2` của tam giác. |
| `nagel` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `nagel` của tam giác. |
| `gergonne` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `gergonne` của tam giác. |
| `mittenpunkt` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `mittenpunkt` của tam giác. |
| `fermat1` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `fermat1` của tam giác. |
| `fermat2` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `fermat2` của tam giác. |
| `feuerbach-a` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `feuerbach-a` của tam giác. |
| `feuerbach-b` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `feuerbach-b` của tam giác. |
| `feuerbach-c` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `feuerbach-c` của tam giác. |
| `kosnita` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `kosnita` của tam giác. |
| `musselman` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `musselman` của tam giác. |
| `schiffler` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `schiffler` của tam giác. |
| `taylor` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `taylor` của tam giác. |
| `johnson` | Chuỗi / token list | ID đầu ra tùy chọn cho tâm `johnson` của tam giác. |

<a id="keys-fastgeo-line"></a>

### `fastgeo/line`

**Dùng bởi:** `\GeoLine`, `\GeoLemoineAxis`, `\GeoNewtonLine`, `\GeoDrozFarnyLine`, `\GeoSimsonLine`, `\GeoSteinerLine`, `\GeoDesarguesAxis`, `\GeoPascalLine`, `\GeoPappusLine`, `\GeoPolarLine`, `\GeoMongeLine`, `\GeoRadicalAxis`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `id` | Chuỗi / token list | ID đối tượng được tạo; ở get là ID/trường được đọc. |
| `type` | Chuỗi / token list | Chọn phương pháp dựng hoặc loại phép tính; xem bảng nhánh type. |
| `in` | Chuỗi / token list | Tam giác/đối tượng tham chiếu. |
| `triangle` | Chuỗi / token list | Đồng nghĩa `in` trong cùng họ khóa. |
| `quad` | Chuỗi / token list | Đồng nghĩa `in` trong cùng họ khóa. |
| `wrt` | Chuỗi / token list | Đồng nghĩa `in` trong cùng họ khóa. |
| `dim` | Số nguyên | Số chiều 2 hoặc 3; 0 cho phép suy ra từ dữ liệu. |
| `through` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách điểm/đối tượng mà hình phải đi qua. |
| `vertices` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `through` trong cùng họ khóa. |
| `points` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `through` trong cùng họ khóa. |
| `line1` | Chuỗi / token list | ID đường thẳng thứ nhất; trong bitangents là tên đường đầu ra. |
| `line2` | Chuỗi / token list | ID đường thẳng thứ hai; trong bitangents là tên đường đầu ra. |
| `point` | Chuỗi / token list | ID điểm đầu vào. |
| `dir` | Danh sách phân cách dấu phẩy, bọc `{...}` | Vector chỉ phương dạng danh sách thành phần. |
| `normal` | Danh sách phân cách dấu phẩy, bọc `{...}` | Vector pháp tuyến dạng danh sách thành phần. |
| `parallel-to` | Chuỗi / token list | ID đường/mặt phẳng cần song song. |
| `perp-to` | Chuỗi / token list | ID đường/mặt phẳng cần vuông góc. |
| `intersection-of` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách hình giao nhau. |
| `slope` | Biểu thức số thực (lưu dạng chuỗi) | Hệ số góc đường thẳng. |
| `intercept` | Biểu thức số thực (lưu dạng chuỗi) | Tung độ gốc. |
| `coeffs` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách hệ số phương trình: 3 cho đường 2D, 4 cho mặt phẳng; hình cầu/tròn theo dạng của bộ dựng. |
| `intercepts` | Danh sách phân cách dấu phẩy, bọc `{...}` | Các đoạn chắn trục của đường/mặt phẳng. |
| `horizontal` | Biểu thức số thực (lưu dạng chuỗi) | Tung độ đường nằm ngang. |
| `vertical` | Biểu thức số thực (lưu dạng chuỗi) | Hoành độ đường thẳng đứng. |
| `angle` | Biểu thức số thực (lưu dạng chuỗi) | Góc theo độ, trừ nơi có unit riêng. |
| `perp-bisector` | Danh sách phân cách dấu phẩy, bọc `{...}` | Hai ID đầu mút để dựng trung trực/trung trực diện. |
| `bisector` | Danh sách phân cách dấu phẩy, bọc `{...}` | Các đường/mặt phẳng cần lấy phân giác. |
| `bisector-sign` | Chuỗi / token list | Dấu chọn phân giác, thường + hoặc -. |
| `angle-bisector` | Danh sách phân cách dấu phẩy, bọc `{...}` | Ba ID điểm xác định góc. |
| `project` | Chuỗi / token list | Đối tượng cần chiếu. |
| `onto` | Chuỗi / token list | ID đường/mặt phẳng nhận hình chiếu. |
| `radical-axis` | Danh sách phân cách dấu phẩy, bọc `{...}` | Hai ID đường tròn. |
| `line` | Chuỗi / token list | ID đường thẳng đầu vào. |
| `center` | Chuỗi / token list | ID tâm; trong conic có thể là tọa độ tâm. |
| `ratio` | Biểu thức số thực (lưu dạng chuỗi) | Tỉ số đại số; quy ước phụ thuộc phép dựng, xem mô tả lệnh. |
| `radius` | Biểu thức số thực (lưu dạng chuỗi) | Bán kính, biểu thức số thực. |
| `power` | Biểu thức số thực (lưu dạng chuỗi) | Phương tích cần dùng/giá trị mục tiêu theo phép dựng. |
| `tangent-circle` | Chuỗi / token list | ID đường tròn để dựng tiếp tuyến. |
| `at` | Chuỗi / token list | ID tiếp điểm hoặc điểm đặt. |
| `circle` | Chuỗi / token list | ID đường tròn đầu vào. |
| `vertex` | Chuỗi / token list | Đỉnh A, B hoặc C hoặc ID đỉnh theo phép dựng. |
| `of` | Chuỗi / token list | Đồng nghĩa `in` trong cùng họ khóa. |
| `from` | Chuỗi / token list | Đồng nghĩa `point` trong cùng họ khóa. |
| `to` | Chuỗi / token list | Đồng nghĩa `circle` trong cùng họ khóa. |
| `param` | Biểu thức số thực (lưu dạng chuỗi) | Tham số vị trí của điểm trên đường/conic. |
| `chord-length` | Biểu thức số thực (lưu dạng chuỗi) | Độ dài dây cung. |
| `length` | Biểu thức số thực (lưu dạng chuỗi) | Đồng nghĩa `chord-length` trong cùng họ khóa. |
| `circles` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách đường tròn; ở triangle là danh sách tên đối tượng con và tên đổi tùy chọn. |
| `circle1` | Chuỗi / token list | ID đường tròn thứ nhất. |
| `circle2` | Chuỗi / token list | ID đường tròn thứ hai. |
| `branch` | Chuỗi / token list | Chọn nhánh theo phép dựng, ví dụ external/internal. |
| `chords` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách đường dây cung. |
| `lines` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `chords` trong cùng họ khóa. |
| `intersections` | Danh sách phân cách dấu phẩy, bọc `{...}` | Tên các giao điểm đầu ra. |
| `endpoints` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `intersections` trong cùng họ khóa. |
| `contacts` | Danh sách phân cách dấu phẩy, bọc `{...}` | Tên các tiếp điểm đầu ra. |
| `touch-points` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `contacts` trong cùng họ khóa. |
| `midpoint` | Chuỗi / token list | ID trung điểm đầu ra. |
| `which` | Chuỗi / token list | Chỉ số nhánh nghiệm, thường 1 hoặc 2. |
| `triangles` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `through` trong cùng họ khóa. |
| `center-out` | Chuỗi / token list | Tên đối tượng/scalar đầu ra center. |

<a id="keys-fastgeo-plane"></a>

### `fastgeo/plane`

**Dùng bởi:** `\GeoPlane`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `id` | Chuỗi / token list | ID đối tượng được tạo; ở get là ID/trường được đọc. |
| `through` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách điểm/đối tượng mà hình phải đi qua. |
| `point` | Chuỗi / token list | ID điểm đầu vào. |
| `normal` | Danh sách phân cách dấu phẩy, bọc `{...}` | Vector pháp tuyến dạng danh sách thành phần. |
| `dir1` | Danh sách phân cách dấu phẩy, bọc `{...}` | Vector chỉ phương thứ nhất. |
| `dir2` | Danh sách phân cách dấu phẩy, bọc `{...}` | Vector chỉ phương thứ hai. |
| `perp-bisector` | Danh sách phân cách dấu phẩy, bọc `{...}` | Hai ID đầu mút để dựng trung trực/trung trực diện. |
| `tangent-to` | Chuỗi / token list | Đối tượng cần tiếp xúc. |
| `at` | Chuỗi / token list | ID tiếp điểm hoặc điểm đặt. |
| `parallel-to` | Chuỗi / token list | ID đường/mặt phẳng cần song song. |
| `perp-to` | Chuỗi / token list | ID đường/mặt phẳng cần vuông góc. |
| `coeffs` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách hệ số phương trình: 3 cho đường 2D, 4 cho mặt phẳng; hình cầu/tròn theo dạng của bộ dựng. |
| `intercepts` | Danh sách phân cách dấu phẩy, bọc `{...}` | Các đoạn chắn trục của đường/mặt phẳng. |
| `special` | Chuỗi / token list | Tên mặt phẳng tọa độ xy, yz hoặc zx. |
| `xy` | Chuỗi / token list | Mặt phẳng song song Oxy với cao độ chỉ định. |
| `yz` | Chuỗi / token list | Mặt phẳng song song Oyz với hoành độ chỉ định. |
| `zx` | Chuỗi / token list | Mặt phẳng song song Ozx với tung độ chỉ định. |
| `line` | Chuỗi / token list | ID đường thẳng đầu vào. |
| `lines` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách đường; ở triangle là danh sách tên đối tượng con và tên đổi tùy chọn. |
| `parallel-lines` | Danh sách phân cách dấu phẩy, bọc `{...}` | Hai ID đường thẳng song song. |
| `bisector` | Danh sách phân cách dấu phẩy, bọc `{...}` | Các đường/mặt phẳng cần lấy phân giác. |
| `bisector-sign` | Chuỗi / token list | Dấu chọn phân giác, thường + hoặc -. |
| `radical-plane` | Danh sách phân cách dấu phẩy, bọc `{...}` | Hai ID mặt cầu. |

<a id="keys-fastgeo-hypersphere"></a>

### `fastgeo/hypersphere`

**Dùng bởi:** `\GeoCircle`, `\GeoSphere`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `id` | Chuỗi / token list | ID đối tượng được tạo; ở get là ID/trường được đọc. |
| `type` | Chuỗi / token list | Chọn phương pháp dựng hoặc loại phép tính; xem bảng nhánh type. |
| `in` | Chuỗi / token list | Tam giác/đối tượng tham chiếu. |
| `triangle` | Chuỗi / token list | Đồng nghĩa `in` trong cùng họ khóa. |
| `vertex` | Chuỗi / token list | Đỉnh A, B hoặc C hoặc ID đỉnh theo phép dựng. |
| `touch-out` | Chuỗi / token list | Tên đối tượng/scalar đầu ra touch. |
| `center` | Chuỗi / token list | ID tâm; trong conic có thể là tọa độ tâm. |
| `center-pt` | Chuỗi / token list | Đồng nghĩa `center` trong cùng họ khóa. |
| `radius` | Biểu thức số thực (lưu dạng chuỗi) | Bán kính, biểu thức số thực. |
| `r` | Biểu thức số thực (lưu dạng chuỗi) | Đồng nghĩa radius. |
| `pass` | Chuỗi / token list | ID điểm mà đường tròn/mặt cầu đi qua. |
| `diameter` | Danh sách phân cách dấu phẩy, bọc `{...}` | Hai ID đầu mút đường kính. |
| `through` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách điểm/đối tượng mà hình phải đi qua. |
| `tangent-to` | Chuỗi / token list | Đối tượng cần tiếp xúc. |
| `coeffs` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách hệ số phương trình: 3 cho đường 2D, 4 cho mặt phẳng; hình cầu/tròn theo dạng của bộ dựng. |
| `points` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách ID điểm theo thứ tự của phép dựng. |
| `center-on` | Chuỗi / token list | ID đường chứa tâm. |
| `concentric-to` | Chuỗi / token list | ID đường tròn/mặt cầu đồng tâm. |
| `line` | Chuỗi / token list | ID đường thẳng đầu vào. |
| `lines` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách đường; ở triangle là danh sách tên đối tượng con và tên đổi tùy chọn. |
| `circle` | Chuỗi / token list | ID đường tròn đầu vào. |
| `circles` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách đường tròn; ở triangle là danh sách tên đối tượng con và tên đổi tùy chọn. |
| `point` | Chuỗi / token list | ID điểm đầu vào. |
| `cevian-point` | Chuỗi / token list | Đồng nghĩa `point` trong cùng họ khóa. |
| `ratio` | Biểu thức số thực (lưu dạng chuỗi) | Tỉ số đại số; quy ước phụ thuộc phép dựng, xem mô tả lệnh. |
| `convention` | Lựa chọn: `pb-pa`, `pa-pb` | pb-pa: &#124;PB&#124;/&#124;PA&#124;; pa-pb: &#124;PA&#124;/&#124;PB&#124; cho đường tròn Apollonius. |
| `contact` | Chuỗi / token list | Chọn kiểu tiếp xúc theo phép dựng. |
| `solution` | Chuỗi / token list | Chọn nghiệm của bài toán tiếp xúc. |
| `wrt` | Chuỗi / token list | Đối tượng quy chiếu của phép dựng. |
| `angle` | Biểu thức số thực (lưu dạng chuỗi) | Góc theo độ, trừ nơi có unit riêng. |
| `power` | Biểu thức số thực (lưu dạng chuỗi) | Phương tích cần dùng/giá trị mục tiêu theo phép dựng. |
| `lambda` | Biểu thức số thực (lưu dạng chuỗi) | Tham số chùm đường tròn. |
| `to` | Chuỗi / token list | Đối tượng/điểm cuối; trong vòng lặp là giá trị kết thúc. |

**Phạm vi:** họ khóa dùng chung cho đường tròn và mặt cầu; các phép dựng mixtilinear, Hagge, Terquem và các đường tròn gắn tam giác là phép dựng phẳng. Không suy ra rằng mọi giá trị type đều hỗ trợ không gian 3D.

<a id="keys-fastgeo-solve"></a>

### `fastgeo/solve`

**Dùng bởi:** `\GeoSolve`, `\GeoInversion`, `\GeoPower`, `\GeoTangentLength`, `\GeoRadicalCenter`, `\GeoToBarycentric`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `domain` | Lựa chọn: `segment`, `ray`, `line` | Độ dài các đoạn của `segment-segment-intersect` và `segment-circle-intersect`: đoạn (mặc định), tia từ điểm đầu qua điểm thứ hai, hoặc cả đường thẳng. |
| `type` | Chuỗi / token list | Chọn phương pháp dựng hoặc loại phép tính; xem bảng nhánh type. |
| `line` | Chuỗi / token list | ID đường thẳng đầu vào. |
| `plane` | Chuỗi / token list | ID mặt phẳng đầu vào. |
| `point-out` | Chuỗi / token list | Tên đối tượng/scalar đầu ra point. |
| `result` | Chuỗi / token list | Tên đối tượng kết quả đơn; cập nhật các tên đầu ra theo loại trong solve. |
| `id` | Chuỗi / token list | Tên của kết quả chính, dù là điểm, đường thẳng, đường tròn hay số (từ 2.3; trước đó chỉ là đồng nghĩa của `point-out`, nên với kết quả không phải điểm lệnh âm thầm không làm gì). Khóa riêng `point-out`/`line-out`/`circle-out`/`out` nếu có thì được ưu tiên; lệnh nhiều kết quả dùng `id` cho điểm đầu. |
| `line1` | Chuỗi / token list | ID đường thẳng thứ nhất; trong bitangents là tên đường đầu ra. |
| `line2` | Chuỗi / token list | ID đường thẳng thứ hai; trong bitangents là tên đường đầu ra. |
| `plane1` | Chuỗi / token list | ID mặt phẳng thứ nhất. |
| `plane2` | Chuỗi / token list | ID mặt phẳng thứ hai. |
| `line-out` | Chuỗi / token list | Tên đối tượng/scalar đầu ra line. |
| `point` | Chuỗi / token list | ID điểm đầu vào. |
| `onto` | Chuỗi / token list | ID đường/mặt phẳng nhận hình chiếu. |
| `across` | Chuỗi / token list | ID điểm/đường/mặt phẳng đối xứng. |
| `points` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách ID điểm theo thứ tự của phép dựng. |
| `dist-out` | Chuỗi / token list | Tên đối tượng/scalar đầu ra dist. |
| `foot1-out` | Chuỗi / token list | Tên đối tượng/scalar đầu ra foot1. |
| `foot2-out` | Chuỗi / token list | Tên đối tượng/scalar đầu ra foot2. |
| `perp-line-out` | Chuỗi / token list | Tên đối tượng/scalar đầu ra perp-line. |
| `mid-out` | Chuỗi / token list | Tên đối tượng/scalar đầu ra mid. |
| `sphere` | Chuỗi / token list | ID mặt cầu đầu vào. |
| `center-out` | Chuỗi / token list | Tên đối tượng/scalar đầu ra center. |
| `radius-out` | Chuỗi / token list | Tên đối tượng/scalar đầu ra radius. |
| `from` | Chuỗi / token list | Đối tượng/điểm đầu; trong vòng lặp là giá trị bắt đầu. |
| `to` | Chuỗi / token list | Đối tượng/điểm cuối; trong vòng lặp là giá trị kết thúc. |
| `out` | Chuỗi / token list | Tên kết quả; solve dùng làm tên dự phòng cho đầu ra đơn. |
| `between` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách các đối tượng cần đo. |
| `cos-out` | Chuỗi / token list | Tên đối tượng/scalar đầu ra cos. |
| `sin-out` | Chuỗi / token list | Tên đối tượng/scalar đầu ra sin. |
| `conic` | Chuỗi / token list | ID conic. |
| `points-out` | Danh sách phân cách dấu phẩy, bọc `{...}` | Tên các đối tượng đầu ra points. |
| `lines-out` | Danh sách phân cách dấu phẩy, bọc `{...}` | Tên các đối tượng đầu ra lines. |
| `segment1` | Danh sách phân cách dấu phẩy, bọc `{...}` | Hai ID đầu mút đoạn thứ nhất. |
| `segment2` | Danh sách phân cách dấu phẩy, bọc `{...}` | Hai ID đầu mút đoạn thứ hai. |
| `ratio-out` | Chuỗi / token list | Tên đối tượng/scalar đầu ra ratio. |
| `angle-out` | Chuỗi / token list | Tên đối tượng/scalar đầu ra angle. |
| `center` | Chuỗi / token list | ID tâm; trong conic có thể là tọa độ tâm. |
| `ratio` | Biểu thức số thực (lưu dạng chuỗi) | Tỉ số đại số; quy ước phụ thuộc phép dựng, xem mô tả lệnh. |
| `convention` | Lựa chọn: `pb-pa`, `pa-pb` | pb-pa: &#124;PB&#124;/&#124;PA&#124;; pa-pb: &#124;PA&#124;/&#124;PB&#124; cho đường tròn Apollonius. |
| `angle` | Biểu thức số thực (lưu dạng chuỗi) | Góc theo độ, trừ nơi có unit riêng. |
| `radius` | Biểu thức số thực (lưu dạng chuỗi) | Bán kính, biểu thức số thực. |
| `power` | Biểu thức số thực (lưu dạng chuỗi) | Phương tích cần dùng/giá trị mục tiêu theo phép dựng. |
| `wrt` | Chuỗi / token list | Đối tượng quy chiếu của phép dựng. |
| `of` | Chuỗi / token list | Đối tượng hoặc danh sách đầu vào theo nhánh. |
| `into` | Chuỗi / token list | get: macro LaTeX nhận kết quả; metric: ID scalar nhận kết quả. |
| `tri1` | Chuỗi / token list | ID tam giác thứ nhất. |
| `tri2` | Chuỗi / token list | ID tam giác thứ hai. |
| `axis-out` | Chuỗi / token list | Tên đối tượng/scalar đầu ra axis. |
| `triangle` | Chuỗi / token list | ID tam giác hoặc ba ID đỉnh theo từng lệnh. |
| `tri` | Chuỗi / token list | Đồng nghĩa `triangle` trong cùng họ khóa. |
| `in` | Chuỗi / token list | Tam giác/đối tượng tham chiếu. |
| `vertex` | Chuỗi / token list | Đỉnh A, B hoặc C hoặc ID đỉnh theo phép dựng. |
| `touch-out` | Chuỗi / token list | Tên đối tượng/scalar đầu ra touch. |
| `circle-out` | Chuỗi / token list | Tên đối tượng/scalar đầu ra circle. |
| `circle` | Chuỗi / token list | ID đường tròn đầu vào. |
| `circle1` | Chuỗi / token list | ID đường tròn thứ nhất. |
| `circle2` | Chuỗi / token list | ID đường tròn thứ hai. |
| `circle3` | Chuỗi / token list | ID đường tròn thứ ba. |
| `circles` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách đường tròn; ở triangle là danh sách tên đối tượng con và tên đổi tùy chọn. |
| `circles-out` | Danh sách phân cách dấu phẩy, bọc `{...}` | Tên các đối tượng đầu ra circles. |
| `lines` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách đường; ở triangle là danh sách tên đối tượng con và tên đổi tùy chọn. |
| `contact` | Chuỗi / token list | Chọn kiểu tiếp xúc theo phép dựng. |
| `mode` | Chuỗi / token list | optimize: min/max; solve: chế độ của bài toán cụ thể. |
| `solution` | Chuỗi / token list | Chọn nghiệm của bài toán tiếp xúc. |
| `triangle-out` | Chuỗi / token list | Tên đối tượng/scalar đầu ra triangle. |
| `count` | Số nguyên | Số điểm ngẫu nhiên cần sinh. |
| `prefix` | Chuỗi / token list | solve: tiền tố ID điểm sinh ra; setup: được nhận nhưng không có hiệu lực. |
| `seed` | Số nguyên | Hạt giống nguyên; đặt lại trạng thái bộ sinh ngẫu nhiên. |
| `on` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đối tượng mà điểm nằm trên; random-points nhận danh sách chỉ phương pháp và dữ liệu. |
| `range` | Danh sách phân cách dấu phẩy, bọc `{...}` | Cặp giới hạn tham số. |
| `angle-range` | Danh sách phân cách dấu phẩy, bọc `{...}` | Cặp giới hạn góc theo độ. |
| `range-x` | Danh sách phân cách dấu phẩy, bọc `{...}` | Cặp giới hạn tọa độ x. |
| `range-y` | Danh sách phân cách dấu phẩy, bọc `{...}` | Cặp giới hạn tọa độ y. |
| `range-z` | Danh sách phân cách dấu phẩy, bọc `{...}` | Cặp giới hạn tọa độ z. |
| `param` | Biểu thức số thực (lưu dạng chuỗi) | Tham số vị trí của điểm trên đường/conic. |
| `chord-length` | Biểu thức số thực (lưu dạng chuỗi) | Độ dài dây cung. |
| `length` | Biểu thức số thực (lưu dạng chuỗi) | Đồng nghĩa `chord-length` trong cùng họ khóa. |
| `intersections` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `points-out` trong cùng họ khóa. |
| `contacts` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `points-out` trong cùng họ khóa. |
| `midpoint` | Chuỗi / token list | Đồng nghĩa `point-out` trong cùng họ khóa. |
| `mid` | Chuỗi / token list | ID trung điểm cho phép dựng. |
| `branch` | Chuỗi / token list | Chọn nhánh theo phép dựng, ví dụ external/internal. |
| `chords` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `lines` trong cùng họ khóa. |
| `which` | Chuỗi / token list | Chỉ số nhánh nghiệm, thường 1 hoặc 2. |
| `vertices` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách ID các đỉnh. |
| `signed` | Boolean `true` / `false` | Giữ dấu diện tích khi nhánh phép tính hỗ trợ. |
| `tangent-length` | Chuỗi / token list | ID scalar độ dài tiếp tuyến đầu ra. |
| `tangent-length-out` | Chuỗi / token list | Đồng nghĩa `tangent-length` trong cùng họ khóa. |
| `power-out` | Chuỗi / token list | Tên đối tượng/scalar đầu ra power. |
| `orthogonal-circle` | Chuỗi / token list | ID đường tròn trực giao liên quan. |
| `coords-out` | Danh sách phân cách dấu phẩy, bọc `{...}` | Ba tên scalar tọa độ trọng tâm đầu ra. |
| `other-than` | Chuỗi / token list | ID giao điểm đã biết cần loại. |
| `exclude` | Chuỗi / token list | Đồng nghĩa `other-than` trong cùng họ khóa. |
| `filter` | Chuỗi / token list | Chọn nghiệm bằng quan hệ hình học với ref-point. |
| `ref-point` | Chuỗi / token list | ID điểm dùng lọc nghiệm. |
| `segment` | Danh sách phân cách dấu phẩy, bọc `{...}` | Hai ID đầu mút đoạn. |

**Đầu ra:** `id` chỉ đặt tên đầu ra điểm, không phải tên chung cho mọi loại. `result` đặt các tên đầu ra đơn; `out` là tên dự phòng. Với `type=distance`, dùng `out`/`result`; `dist-out` không được nhánh này đọc. Các nhánh trả nhiều kết quả dùng các khóa `*-out` dạng danh sách.

**Lọc giao điểm:** `filter=near-point` hoặc `far-point` cần `ref-point`; `filter=on-segment` cần `segment={A,B}`. Bộ lọc chọn giữa hai nghiệm thực của các nhánh giao đường–tròn và tròn–tròn.

<a id="keys-fastgeo-sweep"></a>

### `fastgeo/sweep`

**Dùng bởi:** `\GeoSweep`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `var` | Tên macro / chuỗi tên | Tên macro tham số, ví dụ \t hoặc t tùy lệnh. |
| `from` | Số thực / biểu thức l3fp | Đối tượng/điểm đầu; trong vòng lặp là giá trị bắt đầu. |
| `to` | Số thực / biểu thức l3fp | Đối tượng/điểm cuối; trong vòng lặp là giá trị kết thúc. |
| `step` | Số thực / biểu thức l3fp | Bước quét số thực; locus dùng steps khi step=0. |
| `steps` | Số nguyên | Số khoảng (n+1 giá trị); đặt `step=(to-from)/n` (từ 2.3). |

<a id="keys-fastgeo-pred"></a>

### `fastgeo/pred`

**Dùng bởi:** `\GeoIfCollinear`, `\GeoIfConcyclic`, `\GeoIfConcurrent`, `\GeoIfParallel`, `\GeoIfPerpendicular`, `\GeoIfTangent`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `tol` | Số thực / biểu thức l3fp | Dung sai số thực; pred/assert dùng sai số tương đối. |

**Mặc định:** `tol` lấy từ `\GeoSetup{tol=...}`, ban đầu `1e-9`.

<a id="keys-fastgeo-predinside"></a>

### `fastgeo/predinside`

**Dùng bởi:** `\GeoIfInside`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `tol` | Số thực / biểu thức l3fp | Dung sai tương đối trên các tọa độ trọng tâm. |
| `strict` | Boolean `true` / `false` | true: biên không tính là trong; mặc định false. |

**Mặc định:** `tol` lấy từ `\GeoSetup{tol=...}`, `strict=false`.

<a id="keys-fastgeo-conic"></a>

### `fastgeo/conic`

**Dùng bởi:** `\GeoConic`, `\GeoEllipse`, `\GeoHyperbola`, `\GeoParabola`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `id` | Chuỗi / token list | ID đối tượng được tạo; ở get là ID/trường được đọc. |
| `type` | Chuỗi / token list | Chọn phương pháp dựng hoặc loại phép tính; xem bảng nhánh type. |
| `center` | Chuỗi / token list | ID tâm; trong conic có thể là tọa độ tâm. |
| `a` | Biểu thức số thực (lưu dạng chuỗi) | Bán trục a của ellipse/hyperbola. |
| `b` | Biểu thức số thực (lưu dạng chuỗi) | Bán trục b của ellipse/hyperbola. |
| `p` | Biểu thức số thực (lưu dạng chuỗi) | Tham số parabola y^2=2px trong hệ trục cục bộ. |
| `theta` | Biểu thức số thực (lưu dạng chuỗi) | Góc quay trục conic theo độ. |
| `foci` | Danh sách phân cách dấu phẩy, bọc `{...}` | Hai ID tiêu điểm. |
| `sum` | Biểu thức số thực (lưu dạng chuỗi) | Tổng khoảng cách tới hai tiêu điểm của ellipse. |
| `diff` | Biểu thức số thực (lưu dạng chuỗi) | Hiệu khoảng cách tới hai tiêu điểm của hyperbola. |
| `focus` | Chuỗi / token list | Danh sách ID tính miền cắt trong auto clip; với conic là ID tiêu điểm. |
| `directrix` | Chuỗi / token list | ID đường chuẩn. |
| `e` | Biểu thức số thực (lưu dạng chuỗi) | Tâm sai. |
| `equation` | Danh sách phân cách dấu phẩy, bọc `{...}` | Sáu hệ số A,B,C,D,E,F của Ax^2+Bxy+Cy^2+Dx+Ey+F=0. |
| `five-points` | Danh sách phân cách dấu phẩy, bọc `{...}` | Năm ID điểm trên conic. |

<a id="keys-fastgeo-arc"></a>

### `fastgeo/arc`

**Dùng bởi:** `\GeoArc`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `id` | Chuỗi / token list | ID đối tượng được tạo; ở get là ID/trường được đọc. |
| `circle` | Chuỗi / token list | ID đường tròn đầu vào. |
| `center` | Chuỗi / token list | ID tâm; trong conic có thể là tọa độ tâm. |
| `radius` | Biểu thức số thực (lưu dạng chuỗi) | Bán kính, biểu thức số thực. |
| `r` | Biểu thức số thực (lưu dạng chuỗi) | Đồng nghĩa `radius` trong cùng họ khóa. |
| `start-angle` | Biểu thức số thực (lưu dạng chuỗi) | Góc bắt đầu theo độ. |
| `end-angle` | Biểu thức số thực (lưu dạng chuỗi) | Góc kết thúc theo độ. |
| `points` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách ID điểm theo thứ tự của phép dựng. |
| `chord` | Danh sách / bộ tọa độ | Hai đầu dây cung hoặc dữ liệu dây theo bộ dựng cung. |
| `inscribed-angle` | Biểu thức số thực (lưu dạng chuỗi) | Góc nội tiếp theo độ. |
| `side` | Chuỗi / token list | Nhánh phía của cung. |

<a id="keys-fastgeo-sector"></a>

### `fastgeo/sector`

**Dùng bởi:** `\GeoSector`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `id` | Chuỗi / token list | ID đối tượng được tạo; ở get là ID/trường được đọc. |
| `type` | Chuỗi / token list | Chọn phương pháp dựng hoặc loại phép tính; xem bảng nhánh type. |
| `circle` | Chuỗi / token list | ID đường tròn đầu vào. |
| `center` | Chuỗi / token list | ID tâm; trong conic có thể là tọa độ tâm. |
| `radius` | Biểu thức số thực (lưu dạng chuỗi) | Bán kính, biểu thức số thực. |
| `r` | Biểu thức số thực (lưu dạng chuỗi) | Đồng nghĩa `radius` trong cùng họ khóa. |
| `inner-radius` | Biểu thức số thực (lưu dạng chuỗi) | Bán kính trong của vành khăn. |
| `r-inner` | Biểu thức số thực (lưu dạng chuỗi) | Đồng nghĩa `inner-radius` trong cùng họ khóa. |
| `start-angle` | Biểu thức số thực (lưu dạng chuỗi) | Góc bắt đầu theo độ. |
| `end-angle` | Biểu thức số thực (lưu dạng chuỗi) | Góc kết thúc theo độ. |
| `points` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách ID điểm theo thứ tự của phép dựng. |

<a id="keys-fastgeo-print"></a>

### `fastgeo/print`

**Dùng bởi:** `\GeoPrint`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `format` | Chuỗi / token list | Định dạng surd, frac, dec, raw; legend hỗ trợ các dạng qua cùng bộ định dạng. |
| `precision` | Số nguyên | Số chữ số sau dấu thập phân khi làm tròn; mặc định 4. |
| `field` | Chuỗi / token list | Tên thuộc tính cần xuất. |

**Mặc định:** `format=surd`, `precision=4`. `surd` thử phân số/căn thức rồi mới dùng thập phân; `frac` thử phân số; `dec` làm tròn; `raw` xuất số thô.

<a id="keys-fastgeo-get"></a>

### `fastgeo/get`

**Dùng bởi:** `\GeoGet`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `id` | Chuỗi / token list | ID đối tượng được tạo; ở get là ID/trường được đọc. |
| `field` | Chuỗi / token list | Tên thuộc tính cần xuất. |
| `format` | Chuỗi / token list | Định dạng surd, frac, dec, raw; legend hỗ trợ các dạng qua cùng bộ định dạng. |
| `precision` | Số nguyên | Số chữ số sau dấu thập phân khi làm tròn; mặc định 4. |
| `into` | Chuỗi / token list | get: macro LaTeX nhận kết quả; metric: ID scalar nhận kết quả. |

**Mặc định:** `format=surd`, `precision=4`. `surd` thử phân số/căn thức rồi mới dùng thập phân; `frac` thử phân số; `dec` làm tròn; `raw` xuất số thô.

<a id="keys-fastgeo-tikz"></a>

### `fastgeo/tikz`

**Dùng bởi:** `\GeoExportCoords`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `projection` | Chuỗi / token list | Phép chiếu ortho, isometric, cabinet, cavalier, perspective. |
| `view` | Danh sách phân cách dấu phẩy, bọc `{...}` | Hai góc nhìn theo độ; mặc định {65,25}. |
| `angle` | Biểu thức số thực (lưu dạng chuỗi) | Góc theo độ, trừ nơi có unit riêng. |
| `foreshorten` | Biểu thức số thực (lưu dạng chuỗi) | Hệ số co trục sâu; mặc định 0.5. |
| `scale` | Biểu thức số thực (lưu dạng chuỗi) | Hệ số tỉ lệ xuất; mặc định 1. |
| `distance` | Biểu thức số thực (lưu dạng chuỗi) | Khoảng cách phối cảnh (mặc định `12`). |
| `target` | Danh sách phân cách dấu phẩy, bọc `{...}` | optimize: id.attr cần tối ưu; tikz: tọa độ đích look-at {x,y,z}. |
| `axes` | Chuỗi / token list | xy-depth mặc định: x là chiều sâu; x-horizontal: x nằm ngang. |

**Mặc định:** `projection=ortho`, `view={65,25}`, `angle=45`, `foreshorten=0.5`, `scale=1`, `distance=12`, `axes=xy-depth`. Khi không đặt `target`, phối cảnh suy ra tâm nhìn từ danh sách đối tượng.

<a id="keys-fastgeo-mark-right-angle"></a>

### `fastgeo/mark right angle`

**Dùng bởi:** `\GeoMarkRightAngle`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `size` | Số thực / biểu thức l3fp | Kích thước dấu, số thực theo đơn vị tọa độ hình. |
| `style` | Chuỗi / token list | Danh sách tùy chọn TikZ; bọc trong {} nếu có dấu phẩy. |
| `fill` | Chuỗi / token list | Màu tô dấu góc vuông. |

<a id="keys-fastgeo-mark-equal-segments"></a>

### `fastgeo/mark equal segments`

**Dùng bởi:** `\GeoMarkEqualSegments`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `ticks` | Số nguyên | Số vạch trên mỗi đoạn. |
| `size` | Số thực / biểu thức l3fp | Kích thước dấu, số thực theo đơn vị tọa độ hình. |
| `gap` | Số thực / biểu thức l3fp | Khoảng cách giữa các vạch/cung. |
| `style` | Chuỗi / token list | Danh sách tùy chọn TikZ; bọc trong {} nếu có dấu phẩy. |

<a id="keys-fastgeo-mark-angle"></a>

### `fastgeo/mark angle`

**Dùng bởi:** `\GeoMarkAngle`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `radius` | Số thực / biểu thức l3fp | Bán kính, biểu thức số thực. |
| `arcs` | Số nguyên | Số cung đánh dấu góc. |
| `gap` | Số thực / biểu thức l3fp | Khoảng cách giữa các vạch/cung. |
| `label` | Chuỗi / token list | Nội dung nhãn góc. |
| `eccentricity` | Số thực / biểu thức l3fp | Tỉ lệ bán kính đặt nhãn so với cung. |
| `style` | Chuỗi / token list | Danh sách tùy chọn TikZ; bọc trong {} nếu có dấu phẩy. |
| `label-style` | Chuỗi / token list | Kiểu TikZ của nhãn. |
| `label-style` | Chuỗi / token list | Đồng nghĩa `label-style` trong cùng họ khóa. |

<a id="keys-fastgeo-draw-line"></a>

### `fastgeo/draw line`

**Dùng bởi:** `\GeoDrawLine` (hỗ trợ thêm `<TikZ opts>` trực tiếp).

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `extend` | Số thực / biểu thức `l3fp` | Độ dài kéo dài qua mỗi đầu đoạn (khi truyền 2 điểm `{A,B}`); mặc định `0.6`. |
| `overshoot` | Số thực / biểu thức `l3fp` | Đồng nghĩa với `extend` (tương thích cũ). |
| `length` | Số thực / biểu thức `l3fp` | Độ dài vẽ về mỗi phía từ điểm mốc `(x0, y0)` (khi truyền 1 đối tượng `line2d` `{L}`); mặc định `8`. |
| `style` | Chuỗi / token list | Danh sách tùy chọn TikZ (alias tương thích; có thể truyền trực tiếp `<TikZ opts>`). |

<a id="keys-fastgeo-auto-clip"></a>

### `fastgeo/auto clip`

**Dùng bởi:** `\GeoAutoClip` (15 khóa hợp nhất duy nhất + hỗ trợ `<TikZ opts>` trực tiếp).

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `focus` | Danh sách ID bọc `{...}` | Danh sách đối tượng tính hộp cắt (nếu truyền nhóm `{...}` thứ 2, nhóm `{...}` được ưu tiên). |
| `padding` | Số thực / biểu thức `l3fp` | Phần đệm áp dụng cho cả hai trục (`padding-x` & `padding-y`); mặc định `1`. |
| `padding-x` | Số thực / biểu thức `l3fp` | Phần đệm trục $x$. |
| `padding-x` | Số thực / biểu thức `l3fp` | Đồng nghĩa `padding-x` trong cùng họ khóa. |
| `padding-y` | Số thực / biểu thức `l3fp` | Phần đệm trục $y$. |
| `padding-y` | Số thực / biểu thức `l3fp` | Đồng nghĩa `padding-y` trong cùng họ khóa. |
| `draw` | Boolean `true` / `false` | Bật vẽ khung clip (mặc định `false`). |
| `style` | Chuỗi / token list | Danh sách tùy chọn TikZ cho khung clip (alias tương thích; có thể truyền trực tiếp `<TikZ opts>`). |
| `fit-width` | Kích thước TeX | Đặt đơn vị $x, y$ sao cho hộp cắt rộng đúng bằng giá trị này (nhận cả `0.5\linewidth`). |
| `fit-height` | Kích thước TeX | Tương tự cho chiều cao; có cả hai thì lấy đơn vị nhỏ hơn. |
| `outlier-factor` | Số thực | Bỏ khỏi hộp các điểm xa hơn hệ số này lần khoảng cách trung vị; cần ít nhất 3 điểm; `0` (mặc định) là tắt. |
| `outlier-arrows` | Boolean `true` / `false` | Vẽ mũi tên ở biên hộp về phía mỗi điểm bị bỏ; mặc định `false`. |
| `outlier-style` | Chuỗi / token list | Kiểu TikZ của mũi tên; mặc định `->, thick`. |
| `label-margin` | Kích thước TeX (`mm`/`pt`/`cm`) | Nới riêng hình chữ nhật `\clip` thêm khoảng an toàn cho nhãn biên mà giữ nguyên hộp `\GeoClipVal` & khung `draw=true`; mặc định `0pt`. |
| `label-margin` | Kích thước TeX | Đồng nghĩa `label-margin` trong cùng họ khóa. |

**Mặc định:** `padding-x=padding-y=1`, `draw=false`, `outlier-factor=0`, `outlier-arrows=false`. Gán `padding` đặt cả hai trục; khóa xuất hiện sau có thể ghi đè giá trị trước. Hộp cắt được xuất ra `\GeoIfClipActive` / `\GeoClipVal`.

<a id="keys-fastgeo-auto-label"></a>

### `fastgeo/auto label`

**Dùng bởi:** `\GeoAutoLabel`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `points` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách ID điểm theo thứ tự của phép dựng. |
| `distance` | Kích thước TeX hoặc số thực | Khoảng dịch nhãn (mặc định `3.5mm`); khi có đơn vị TeX dùng dịch chuyển screen-space (bất biến theo `scale=`). |
| `distance-mode` | `auto` \| `screen` \| `coord` | Chế độ tính khoảng cách nhãn (`auto` mặc định: dùng `screen` nếu có đơn vị TeX, `coord` nếu là số trần). |
| `distance-mode` | `auto` \| `screen` \| `coord` | Đồng nghĩa `distance-mode` trong cùng họ khóa. |
| `labels` | Danh sách `id=<nội_dung>, ...` | Ghi đè nội dung hiển thị cho từng điểm cụ thể (vd `labels={O=$O^*$, A=$A_0$}`). |
| `style` | Chuỗi / token list | Danh sách tùy chọn TikZ; bọc trong {} nếu có dấu phẩy. |
| `node-style` | Chuỗi / token list | Đồng nghĩa `style` trong cùng họ khóa. |
| `node-style` | Chuỗi / token list | Đồng nghĩa `style` trong cùng họ khóa. |
| `leader` | Boolean `true` / `false` | Bật đường dẫn tới nhãn. |
| `leader-style` | Chuỗi / token list | Kiểu TikZ đường dẫn. |
| `leader-style` | Chuỗi / token list | Đồng nghĩa `leader-style` trong cùng họ khóa. |
| `avoid` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách đường cần tránh khi đặt nhãn. |
| `avoid-lines` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `avoid` trong cùng họ khóa. |
| `avoid-lines` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `avoid` trong cùng họ khóa. |
| `avoid-circles` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách đường tròn cần tránh. |
| `avoid-circles` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `avoid-circles` trong cùng họ khóa. |

<a id="keys-fastgeo-legend"></a>

### `fastgeo/legend`

**Dùng bởi:** `\GeoPrintLegend`, `\GeoLegendBox`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `format` | Chuỗi / token list | Định dạng surd, frac, dec, raw; legend hỗ trợ các dạng qua cùng bộ định dạng. |
| `precision` | Số nguyên | Số chữ số sau dấu thập phân khi làm tròn; mặc định 4. |
| `lang` | Chuỗi / token list | Ngôn ngữ en hoặc vi; một số tiêu đề mặc định vẫn là tiếng Anh. |
| `header` | Boolean `true` / `false` | Hiển thị hàng tiêu đề bảng. |
| `align` | Chuỗi / token list | Đặc tả cột tabular. |
| `label-obj` | Chuỗi / token list | Tiêu đề cột đối tượng. |
| `label-obj` | Chuỗi / token list | Đồng nghĩa `label-obj` trong cùng họ khóa. |
| `label-type` | Chuỗi / token list | Tiêu đề cột loại. |
| `label-type` | Chuỗi / token list | Đồng nghĩa `label-type` trong cùng họ khóa. |
| `label-val` | Chuỗi / token list | Tiêu đề cột giá trị. |
| `label-val` | Chuỗi / token list | Đồng nghĩa `label-val` trong cùng họ khóa. |
| `label-value` | Chuỗi / token list | Đồng nghĩa `label-val` trong cùng họ khóa. |
| `label-value` | Chuỗi / token list | Đồng nghĩa `label-val` trong cùng họ khóa. |

<a id="keys-fastgeo-bitangents"></a>

### `fastgeo/bitangents`

**Dùng bởi:** `\GeoBitangents`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `circle1` | Chuỗi / token list | ID đường tròn thứ nhất. |
| `circle2` | Chuỗi / token list | ID đường tròn thứ hai. |
| `circles` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách đường tròn; ở triangle là danh sách tên đối tượng con và tên đổi tùy chọn. |
| `type` | Chuỗi / token list | Chọn phương pháp dựng hoặc loại phép tính; xem bảng nhánh type. |
| `line1` | Chuỗi / token list | ID đường thẳng thứ nhất; trong bitangents là tên đường đầu ra. |
| `line2` | Chuỗi / token list | ID đường thẳng thứ hai; trong bitangents là tên đường đầu ra. |
| `external` | Danh sách phân cách dấu phẩy, bọc `{...}` | Hai ID tiếp tuyến chung ngoài. |
| `outer` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `external` trong cùng họ khóa. |
| `internal` | Danh sách phân cách dấu phẩy, bọc `{...}` | Hai ID tiếp tuyến chung trong. |
| `inner` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `internal` trong cùng họ khóa. |
| `contacts-external` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách tên tiếp điểm của các tiếp tuyến ngoài. |
| `contacts-internal` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách tên tiếp điểm của các tiếp tuyến trong. |

<a id="keys-fastgeo-metric-distance"></a>

### `fastgeo/metric/distance`

**Dùng bởi:** `\GeoDistance`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `id` | Chuỗi / token list | ID đối tượng được tạo; ở get là ID/trường được đọc. |
| `from` | Chuỗi / token list | Đối tượng/điểm đầu; trong vòng lặp là giá trị bắt đầu. |
| `to` | Chuỗi / token list | Đối tượng/điểm cuối; trong vòng lặp là giá trị kết thúc. |
| `point1` | Chuỗi / token list | Đồng nghĩa `from` trong cùng họ khóa. |
| `point2` | Chuỗi / token list | Đồng nghĩa `to` trong cùng họ khóa. |
| `points` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách ID điểm theo thứ tự của phép dựng. |
| `between` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `points` trong cùng họ khóa. |
| `of` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `points` trong cùng họ khóa. |
| `into` | Chuỗi / token list | Đồng nghĩa `id` trong cùng họ khóa. |
| `out` | Chuỗi / token list | Đồng nghĩa `id` trong cùng họ khóa. |
| `register` | Tên macro / chuỗi tên | Tên macro nhận giá trị số thô của phép đo. |

<a id="keys-fastgeo-metric-angle"></a>

### `fastgeo/metric/angle`

**Dùng bởi:** `\GeoAngle`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `id` | Chuỗi / token list | ID đối tượng được tạo; ở get là ID/trường được đọc. |
| `of` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đối tượng hoặc danh sách đầu vào theo nhánh. |
| `points` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `of` trong cùng họ khóa. |
| `between` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `of` trong cùng họ khóa. |
| `lines` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `of` trong cùng họ khóa. |
| `line1` | Chuỗi / token list | ID đường thẳng thứ nhất; trong bitangents là tên đường đầu ra. |
| `line2` | Chuỗi / token list | ID đường thẳng thứ hai; trong bitangents là tên đường đầu ra. |
| `ray1` | Chuỗi / token list | Đồng nghĩa `line1` trong cùng họ khóa. |
| `vertex` | Chuỗi / token list | Đỉnh A, B hoặc C hoặc ID đỉnh theo phép dựng. |
| `ray2` | Chuỗi / token list | Đồng nghĩa `line2` trong cùng họ khóa. |
| `directed` | Boolean `true` / `false` | Góc có hướng; mặc định false. |
| `unit` | Chuỗi / token list | Với point/vector: chuẩn hóa vector khi true; với metric/angle: deg hoặc rad. |
| `into` | Chuỗi / token list | Đồng nghĩa `id` trong cùng họ khóa. |
| `out` | Chuỗi / token list | Đồng nghĩa `id` trong cùng họ khóa. |
| `register` | Tên macro / chuỗi tên | Tên macro nhận giá trị số thô của phép đo. |

<a id="keys-fastgeo-metric-area"></a>

### `fastgeo/metric/area`

**Dùng bởi:** `\GeoPolygonArea`, `\GeoPolygonSignedArea`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `id` | Chuỗi / token list | ID đối tượng được tạo; ở get là ID/trường được đọc. |
| `points` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách ID điểm theo thứ tự của phép dựng. |
| `vertices` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `points` trong cùng họ khóa. |
| `of` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `points` trong cùng họ khóa. |
| `into` | Chuỗi / token list | Đồng nghĩa `id` trong cùng họ khóa. |
| `out` | Chuỗi / token list | Đồng nghĩa `id` trong cùng họ khóa. |
| `register` | Tên macro / chuỗi tên | Tên macro nhận giá trị số thô của phép đo. |

<a id="keys-fastgeo-assert"></a>

### `fastgeo/assert`

**Dùng bởi:** `\GeoAssertCollinear`, `\GeoAssertConcyclic`, `\GeoAssertConcurrent`, `\GeoAssertOrthogonal`, `\GeoAssertTangent`, `\GeoAssertParallel`, `\GeoAssertMidpoint`, `\GeoAssertEqualDistances`, `\GeoAssertBisector`, `\GeoAssertSupplementary`, `\GeoAssertPower`, `\GeoAssertEqualPower`, `\GeoAssertBetween`, `\GeoAssertInside`. Các lệnh mới chỉ đọc danh sách vị trí (không dùng khóa `point1`, `line1`...).

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `tol` | Số thực / biểu thức l3fp | Dung sai số thực; pred/assert dùng sai số tương đối. |
| `tolerance` | Số thực / biểu thức l3fp | Đồng nghĩa `tol` trong cùng họ khóa. |
| `error-out` | Chuỗi / token list | ID scalar chứa sai số đo được. |
| `err-out` | Chuỗi / token list | Đồng nghĩa `error-out` trong cùng họ khóa. |
| `error-out` | Chuỗi / token list | Đồng nghĩa `error-out` trong cùng họ khóa. |
| `err-out` | Chuỗi / token list | Đồng nghĩa `error-out` trong cùng họ khóa. |
| `status-out` | Chuỗi / token list | Tên macro chứa PASS/FAIL. |
| `status-out` | Chuỗi / token list | Đồng nghĩa `status-out` trong cùng họ khóa. |
| `print` | Boolean `true` / `false` | In PASS/FAIL khi true; mặc định true. |
| `points` | Danh sách phân cách dấu phẩy, bọc `{...}` | Danh sách ID điểm theo thứ tự của phép dựng. |
| `lines` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `points` trong cùng họ khóa. |
| `circles` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `points` trong cùng họ khóa. |
| `objects` | Danh sách phân cách dấu phẩy, bọc `{...}` | Đồng nghĩa `points` trong cùng họ khóa. |
| `point1` | Chuỗi / token list | ID đối tượng thứ nhất. |
| `point2` | Chuỗi / token list | ID đối tượng thứ hai. |
| `point3` | Chuỗi / token list | ID đối tượng thứ ba. |
| `point4` | Chuỗi / token list | ID đối tượng thứ tư. |
| `line1` | Chuỗi / token list | Đồng nghĩa `point1` trong cùng họ khóa. |
| `line2` | Chuỗi / token list | Đồng nghĩa `point2` trong cùng họ khóa. |
| `line3` | Chuỗi / token list | Đồng nghĩa `point3` trong cùng họ khóa. |
| `line` | Chuỗi / token list | Đồng nghĩa `point1` trong cùng họ khóa. |
| `circle` | Chuỗi / token list | Đồng nghĩa `point2` trong cùng họ khóa. |
| `circle1` | Chuỗi / token list | Đồng nghĩa `point1` trong cùng họ khóa. |
| `circle2` | Chuỗi / token list | Đồng nghĩa `point2` trong cùng họ khóa. |

**Mặc định mỗi lần gọi:** `tol=1e-7`, `print=true`; tên macro trong `status-out` không cần dấu gạch chéo. `error-out` là ID scalar, đọc bằng `\GeoVal`.

<a id="keys-fastgeo-optimize"></a>

### `fastgeo/optimize`

**Dùng bởi:** `\GeoOptimize`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `var` | Tên macro / chuỗi tên | Tên macro tham số, ví dụ \t hoặc t tùy lệnh. |
| `variable` | Tên macro / chuỗi tên | Đồng nghĩa var. |
| `from` | Số thực / biểu thức l3fp | Đối tượng/điểm đầu; trong vòng lặp là giá trị bắt đầu. |
| `to` | Số thực / biểu thức l3fp | Đối tượng/điểm cuối; trong vòng lặp là giá trị kết thúc. |
| `steps` | Số nguyên | Số khoảng lấy mẫu; số mẫu thông thường là steps+1. |
| `step` | Số thực / biểu thức l3fp | Độ dài một khoảng lấy mẫu; thay `steps` khi dương (từ 2.3). |
| `mode` | Chuỗi / token list | optimize: min/max; solve: chế độ của bài toán cụ thể. |
| `target` | Chuỗi / token list | optimize: id.attr cần tối ưu; tikz: tọa độ đích look-at {x,y,z}. |
| `opt-var-out` | Tên macro / chuỗi tên | Tên scalar và macro chứa tham số tối ưu. |
| `opt-val-out` | Tên macro / chuỗi tên | Tên scalar và macro chứa giá trị tối ưu. |
| `tol` | Số thực / biểu thức l3fp | Dung sai số thực; pred/assert dùng sai số tương đối. |
| `tolerance` | Số thực / biểu thức l3fp | Đồng nghĩa `tol` trong cùng họ khóa. |
| `max-iter` | Số nguyên | Số vòng tinh chỉnh tối đa của tìm kiếm tỉ lệ vàng. |

**Mặc định mỗi lần gọi:** `from=0`, `steps=50`, `step=0`, `mode=max`, `tol=1e-7`, `max-iter=40`; `var`, `target` và các tên đầu ra rỗng, `to` chưa đặt (cảnh báo). Nên chỉ định `var`, `from`, `to`, `target` rõ ràng.

<a id="keys-fastgeo-locus"></a>

### `fastgeo/locus`

**Dùng bởi:** `\GeoLocusPlot`.

| Khóa | Kiểu / miền giá trị | Ý nghĩa |
|---|---|---|
| `var` | Tên macro / chuỗi tên | Tên macro tham số, ví dụ \t hoặc t tùy lệnh. |
| `variable` | Tên macro / chuỗi tên | Đồng nghĩa var. |
| `from` | Số thực / biểu thức l3fp | Đối tượng/điểm đầu; trong vòng lặp là giá trị bắt đầu. |
| `to` | Số thực / biểu thức l3fp | Đối tượng/điểm cuối; trong vòng lặp là giá trị kết thúc. |
| `step` | Số thực / biểu thức l3fp | Bước quét số thực; locus dùng steps khi step=0. |
| `steps` | Số nguyên | Số khoảng lấy mẫu; số mẫu thông thường là steps+1. |
| `point` | Chuỗi / token list | ID điểm đầu vào. |
| `style` | Chuỗi / token list | Danh sách tùy chọn TikZ; bọc trong {} nếu có dấu phẩy. |
| `path-out` | Tên macro / chuỗi tên | Tên macro lưu danh sách tọa độ quỹ tích. |
| `path-out` | Tên macro / chuỗi tên | Đồng nghĩa path-out. |
| `draw` | Boolean `true` / `false` | Bật vẽ khung clip hoặc đường quỹ tích theo họ khóa. |
| `cycle` | Boolean `true` / `false` | Nối kín quỹ tích. |

**Mặc định mỗi lần gọi:** `from=0`, `style={blue,thick}`, `steps=50`, `step=0`, `draw=true`, `cycle=false`; `var`, `point`, `path-out` rỗng, `to` chưa đặt (cảnh báo, chỉ một vị trí). Từ 2.3 `var`, `from`, `to`, `point` của lần gọi trước không còn được giữ. `path-out` lưu tọa độ làm tròn đến 4 chữ số thập phân.

<a id="types"></a>


<a id="keys-fastgeo-xf"></a>
#### Họ khóa `fastgeo/xf`

| Khóa | Kiểu xử lý `l3keys` | Giá trị / Đích nội bộ |
|---|---|---|
| `id` | `tl_set:N` | `\l__fastgeo_xf_id_tl` |
| `point` | `tl_set:N` | `\l__fastgeo_xf_point_tl` |
| `line` | `tl_set:N` | `\l__fastgeo_xf_line_tl` |
| `circle` | `tl_set:N` | `\l__fastgeo_xf_circle_tl` |
| `object` | `tl_set:N` | `\l__fastgeo_xf_object_tl` |
| `ratio` | `tl_set:N` | `\l__fastgeo_xf_ratio_tl` |

#### Họ khóa `fastgeo/xfinv`

| Khóa | Kiểu xử lý `l3keys` | Giá trị / Đích nội bộ |
|---|---|---|
| `id` | `tl_set:N` | `\l__fastgeo_xf_id_tl` |
| `point` | `tl_set:N` | `\l__fastgeo_xf_point_tl` |
| `line` | `tl_set:N` | `\l__fastgeo_xf_line_tl` |
| `circle` | `tl_set:N` | `\l__fastgeo_xf_circle_tl` |
| `object` | `tl_set:N` | `\l__fastgeo_xf_object_tl` |

#### Họ khóa `fastgeo/markrightangle`

| Khóa | Kiểu xử lý `l3keys` | Giá trị / Đích nội bộ |
|---|---|---|
| `size` | `fp_set:N` | `\l__fastgeo_mk_size_fp` |
| `style` | `tl_set:N` | `\l__fastgeo_mk_style_tl` |
| `fill` | `tl_set:N` | `\l__fastgeo_mk_fill_tl` |

#### Họ khóa `fastgeo/markequalsegments`

| Khóa | Kiểu xử lý `l3keys` | Giá trị / Đích nội bộ |
|---|---|---|
| `ticks` | `int_set:N` | `\l__fastgeo_mk_ticks_int` |
| `size` | `fp_set:N` | `\l__fastgeo_mk_size_fp` |
| `gap` | `fp_set:N` | `\l__fastgeo_mk_gap_fp` |
| `style` | `tl_set:N` | `\l__fastgeo_mk_style_tl` |

#### Họ khóa `fastgeo/markangle`

| Khóa | Kiểu xử lý `l3keys` | Giá trị / Đích nội bộ |
|---|---|---|
| `radius` | `fp_set:N` | `\l__fastgeo_mk_radius_fp` |
| `arcs` | `int_set:N` | `\l__fastgeo_mk_arcs_int` |
| `gap` | `fp_set:N` | `\l__fastgeo_mk_gap_fp` |
| `label` | `tl_set:N` | `\l__fastgeo_mk_label_tl` |
| `eccentricity` | `fp_set:N` | `\l__fastgeo_mk_ecc_fp` |
| `style` | `tl_set:N` | `\l__fastgeo_mk_style_tl` |
| `label-style` | `tl_set:N` | `\l__fastgeo_mk_lblstyle_tl` |
| `label-style` | `tl_set:N` | `\l__fastgeo_mk_lblstyle_tl` |

#### Họ khóa `fastgeo/drawline`

| Khóa | Kiểu xử lý `l3keys` | Giá trị / Đích nội bộ |
|---|---|---|
| `overshoot` | `fp_set:N` | `\l__fastgeo_mk_overshoot_fp` |
| `style` | `tl_set:N` | `\l__fastgeo_mk_style_tl` |

#### Họ khóa `fastgeo/autoclip`

| Khóa | Kiểu xử lý `l3keys` | Giá trị / Đích nội bộ |
|---|---|---|
| `focus` | `clist_set:N` | `\l__fastgeo_clip_focus_clist` |
| `padding` | `code:n` | `{ \fp_set:Nn \l__fastgeo_clip_pad_fp {#1} \fp_set:Nn \l__fastgeo_clip_padx_fp {#1} \fp_set` |
| `padding-x` | `fp_set:N` | `\l__fastgeo_clip_padx_fp` |
| `padding-x` | `fp_set:N` | `\l__fastgeo_clip_padx_fp` |
| `padding-y` | `fp_set:N` | `\l__fastgeo_clip_pady_fp` |
| `padding-y` | `fp_set:N` | `\l__fastgeo_clip_pady_fp` |
| `draw` | `bool_set:N` | `\l__fastgeo_clip_draw_bool` |
| `style` | `tl_set:N` | `\l__fastgeo_clip_style_tl` |
| `fit-width` | `code:n` | `{ \fp_set:Nn \l__fastgeo_clip_fitw_fp { \dim_to_fp:n {#1} } }` |
| `fit-height` | `code:n` | `{ \fp_set:Nn \l__fastgeo_clip_fith_fp { \dim_to_fp:n {#1} } }` |
| `outlier-factor` | `fp_set:N` | `\l__fastgeo_clip_outf_fp` |
| `outlier-arrows` | `bool_set:N` | `\l__fastgeo_clip_outarrow_bool` |
| `outlier-style` | `tl_set:N` | `\l__fastgeo_clip_outstyle_tl` |

#### Họ khóa `fastgeo/autolabel`

| Khóa | Kiểu xử lý `l3keys` | Giá trị / Đích nội bộ |
|---|---|---|
| `points` | `clist_set:N` | `\l__fastgeo_lbl_pts_clist` |
| `distance` | `tl_set:N` | `\l__fastgeo_lbl_dist_tl` |
| `style` | `tl_set:N` | `\l__fastgeo_lbl_style_tl` |
| `node-style` | `tl_set:N` | `\l__fastgeo_lbl_style_tl` |
| `node-style` | `tl_set:N` | `\l__fastgeo_lbl_style_tl` |
| `leader` | `bool_set:N` | `\l__fastgeo_lbl_leader_bool` |
| `leader-style` | `tl_set:N` | `\l__fastgeo_lbl_ldrstyle_tl` |
| `leader-style` | `tl_set:N` | `\l__fastgeo_lbl_ldrstyle_tl` |
| `avoid` | `clist_set:N` | `\l__fastgeo_lbl_avoid_clist` |
| `avoid-lines` | `clist_set:N` | `\l__fastgeo_lbl_avoid_clist` |
| `avoid-lines` | `clist_set:N` | `\l__fastgeo_lbl_avoid_clist` |
| `avoid-circles` | `clist_set:N` | `\l__fastgeo_lbl_avoid_circ_clist` |
| `avoid-circles` | `clist_set:N` | `\l__fastgeo_lbl_avoid_circ_clist` |

#### Họ khóa `fastgeo/cons`

| Khóa | Kiểu xử lý `l3keys` | Giá trị / Đích nội bộ |
|---|---|---|
| `id` | `tl_set:N` | `\l__fastgeo_cons_id_tl` |
| `of` | `clist_set:N` | `\l__fastgeo_cons_of_clist` |
| `point` | `tl_set:N` | `\l__fastgeo_cons_point_tl` |
| `across` | `tl_set:N` | `\l__fastgeo_cons_across_tl` |
| `through` | `tl_set:N` | `\l__fastgeo_cons_through_tl` |
| `perpendicular-to` | `clist_set:N` | `\l__fastgeo_cons_perp_clist` |
| `radius` | `tl_set:N` | `\l__fastgeo_cons_radius_tl` |
| `foot` | `tl_set:N` | `\l__fastgeo_cons_foot_tl` |
| `vertex` | `tl_set:N` | `\l__fastgeo_cons_vertex_tl` |
| `between` | `clist_set:N` | `\l__fastgeo_cons_between_clist` |
| `contacts` | `clist_set:N` | `\l__fastgeo_cons_contacts_clist` |

### A.2. 3 Họ khóa của `fastgeo-draw.sty` (v0.2.0)

<a id="keys-geodraw"></a>
#### Họ khóa `geodraw` (17 khóa)
| Khóa | Kiểu | Mặc định | Lệnh sử dụng |
|---|---|---|---|
| `extend` | `fp` | `0` | `\GeoDrawSegment` (kéo dài hai đầu) |
| `overshoot` | `fp` | `0` | Alias tương thích cho `extend` trong `\GeoDrawSegment` |
| `length` | `code` (`fp`) | `8` | `\GeoDrawStraight` (ghi đè cắt clip Liang–Barsky), `\GeoDrawRay` (tổng độ dài tia từ gốc `A`) |
| `size` | `code` (`dim\|num`) | `1.4pt` | `\GeoDrawPoint` (số trần `2` tự đổi thành `2pt`) |
| `pos` | `tl` | `above right` | `\GeoDrawLabel` (vị trí neo TikZ) |
| `text` | `tl` | rỗng (`$<id>$`) | `\GeoDrawLabel` (nội dung hiển thị tùy chỉnh) |
| `style` | `code` | rỗng | Alias tương thích truyền thêm tùy chọn TikZ cho mọi `\GeoDraw*` |
| `auto` | `bool` | `false` | `\GeoDrawLabel` (`auto=true` ủy quyền sang `\GeoAutoLabel`) |
| `auto-avoid` | `bool` | `true` | `\GeoDrawLabel[auto=true]` (tự động truyền `avoid=`/`avoid-circles=` từ các nét đã vẽ trong `geofigure`) |
| `samples` | `int` | `80` | `\GeoDrawConic` (số mẫu vẽ hyperbola / parabola) |
| `domain` | `tl` | `-1.8:1.8` / `-4:4` | `\GeoDrawConic` (miền tham số `a:b` cho hyperbola / parabola) |
| `role` | `tl` | rỗng | Mọi `\GeoDraw*` (`primary`, `secondary`, `auxiliary`, `locus`) |
| `primary` | `code` | — | Viết tắt cho `role=primary` |
| `secondary` | `code` | — | Viết tắt cho `role=secondary` |
| `auxiliary` | `code` | — | Viết tắt cho `role=auxiliary` |
| `locus` | `code` | — | Viết tắt cho `role=locus` |
| `hidden` | `code` | — | Đặt `role=auxiliary` kèm nối thêm `, dashed` (vẽ nét khuất) |

<a id="keys-geodraw-figure"></a>
#### Họ khóa `geodraw/figure` (5 khóa)
| Khóa | Kiểu | Mặc định | Lệnh sử dụng |
|---|---|---|---|
| `theme` | `tl` | theme tài liệu | Môi trường `geofigure` (`default`, `exam`, `textbook`, `slide`, hoặc tùy biến) |
| `layers` | `bool` | `false` | Bật phân lớp Z-index tự động (`geo-fill` cho `\GeoDrawSector`, `geo-nodes` cho `\GeoDrawPoint`/`\GeoDrawLabel`) |
| `projection` | `tl` | rỗng (2D) | Bật cầu nối chiếu 3D trong `geofigure` (`ortho`, `isometric`, `cabinet`, `cavalier`, `perspective`) |
| `view` | `tl` | rỗng | Góc nhìn `{azimuth, elevation}` chuyển cho `\GeoExportCoords` khi bật `projection=` |
| `axes` | `tl` | rỗng | Quy ước trục chiếu 3D (vd `x-horiz`) chuyển cho `\GeoExportCoords` |

<a id="keys-geodraw-theme"></a>
#### Họ khóa `geodraw/theme` (2 khóa)
| Khóa | Kiểu | Mặc định | Lệnh sử dụng |
|---|---|---|---|
| `inherits` | `code` | `default` | `\GeoDefineTheme` (kế thừa từ theme đã có) |
| `unknown` | `code` | — | 20 phần tử theme trong `\c__geodraw_elements_clist` |

### A.3. Thuộc tính Đầu ra & Giới hạn

| Loại đối tượng | Trường số thường dùng |
|---|---|
| Điểm / vector | `x`, `y`, `z`, `dim`; điểm đã xuất TikZ có thể có `u`, `v` |
| Scalar | `value`; đọc trực tiếp bằng `\GeoVal{id}` |
| Đường 2D | `a`, `b`, `c` của $ax+by+c=0$ |
| Đường tròn / mặt cầu | `cx`, `cy`, `cz` (3D), `r`; alias `d`, `diam`, `diameter` cho đường kính khi đọc |
| Tam giác | `a`, `b`, `c`, `s`, `area`, `R`, `r`; các tâm là đối tượng con theo tên `T_centroid`, `T_incenter`, … |

Dùng `\GeoRealize{T_fermat}` trước khi đọc trực tiếp đối tượng con chưa được dựng bằng `\GeoVal`. Các lệnh có kiểm tra đầu vào như `\GeoValCheck` có thể kích hoạt dựng bổ sung; lệnh khai triển thuần túy không làm việc này.

Từ 2.3, một đại lượng không xác định (điểm trong đường tròn không có tiếp tuyến, hai đường song song không cắt nhau, ...) là `nan` kèm đúng một cảnh báo; các lệnh `\GeoAssert...` cho `nan` là FAIL.

Dữ liệu dùng số thực hữu hạn, không phải hệ đại số ký hiệu. Định dạng `surd` nhận dạng gần đúng: bước thử phân số dùng dung sai tuyệt đối `1e-8`; `frac` dùng dung sai tương đối `1e-12`. `surd-search=false` tắt bước nhận dạng căn thức mở rộng.

Các cấu hình gần suy biến có thể mất chữ số; điểm ở vô cực trong một số phép dựng được thay bằng tọa độ cỡ `1e12` kèm thông báo. Tối ưu dùng lấy mẫu rồi tinh chỉnh cục bộ bằng tỉ lệ vàng, nên có thể bỏ sót cực trị hẹp hơn bước lấy mẫu.

`\GeoDivideSegment` dùng $P=(A-rB)/(1-r)$: $r<0$ chia trong, $r>0$ chia ngoài. Đường tròn Apollonius mặc định dùng $|PB|/|PA|$; đặt `convention=pa-pb` để đổi. Phân giác dạng vị trí lấy đỉnh ở đối số điểm đầu, nhưng `\GeoMarkAngle` và phép đo góc ba điểm lấy đỉnh ở giữa.

---

<a id="sec-4-commands"></a>
## 4. Đặc tả Chi tiết Theo Nhóm Lệnh & Ví dụ (MWE)

<a id="group-1"></a>
### 4.1. Khởi tạo, Cấu hình, Phiên bản & Phạm vi (`Scope`)

#### 1.1. Phiên bản & Thiết lập toàn cục

<a id="cmd-geoversion"></a>
##### `\GeoVersion`

**Cú pháp**

```latex
\GeoVersion
```

**Mô tả.** Trả về phiên bản package dưới dạng văn bản có thể khai triển.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| — | — | Không có | Lệnh không nhận đối số. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoVersion
\mbox{}
\end{document}
```

<a id="geoversiondate"></a>

<a id="cmd-geoversiondate"></a>
##### `\GeoVersionDate`

**Cú pháp**

```latex
\GeoVersionDate
```

**Mô tả.** Trả về ngày phát hành theo dạng `yyyy/mm/dd`; có thể khai triển.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| — | — | Không có | Lệnh không nhận đối số. |

**Kết quả:** text.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoVersionDate
\mbox{}
\end{document}
```

<a id="geosetup"></a>

<a id="cmd-georequireversion"></a>
##### `\GeoRequireVersion`

**Cú pháp**

```latex
\GeoRequireVersion{<major>[.<minor>[.<patch>]]}
```

**Mô tả.** Gói giao diện gọi lệnh này ngay sau `\RequirePackage{fastgeo}`: một lỗi khi bản fastgeo đang nạp cũ hơn bản yêu cầu; im lặng nếu bằng hoặc mới hơn. Các thành phần thiếu coi là 0 (`2.3` là `2.3.0`). `\GeoVersion` cho biết bản đang nạp.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | version | major[.minor[.patch]] | Bản fastgeo tối thiểu. |

**Kết quả:** không có (hoặc một lỗi).

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoRequireVersion{2.3}
fastgeo \GeoVersion{} is at least 2.3.
\end{document}
```

<a id="geosetuppush"></a>

<a id="cmd-geosetup"></a>
##### `\GeoSetup`

**Cú pháp**

```latex
\GeoSetup{<keys>}
```

**Mô tả.** Thiết lập chính sách báo lỗi, ghi đè ID, dung sai và chế độ tương thích. Khóa được liệt kê tại nhóm `fastgeo/setup`.

**Thêm ở 2.3:** `compat=2.3` (mặc định; `2.2` và `2.1` phục hồi hành vi cũ), `assert-legacy`, `snap-zero`, `preamble-commands` — xem bảng khóa `fastgeo/setup`.

**Họ khóa:** [`fastgeo/setup`](#keys-fastgeo-setup). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/setup; xem bảng khóa tương ứng. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoSetup{on-error=warning,overwrite=warn,tol=1e-9}
\GeoPoint{id=A,pos={1,2}}
\GeoPrint{A}
\mbox{}
\end{document}
```

<a id="georequireversion"></a>

<a id="cmd-geosetuppush"></a>
##### `\GeoSetupPush` và `\GeoSetupPop`

**Cú pháp**

```latex
\GeoSetupPush
\GeoSetupPop
```

**Mô tả.** `\GeoSetupPush` lưu các giá trị mà `\GeoSetup` đặt (`on-error`, `overwrite`, `legacy-zero`, `tol`, `assert-legacy`, `snap-zero`, `surd-search`, `triangle-objects`; `compat` là tổ hợp của chúng), `\GeoSetupPop` khôi phục bộ giá trị đã lưu gần nhất. Các cặp lồng nhau được; `\GeoSetupPop` khi chưa có gì được lưu thì không làm gì. Hạt giống ngẫu nhiên và khóa `prefix` không được lưu.

`\GeoSetup` có hiệu lực toàn cục kể cả đặt trong nhóm TeX; đây là cách cho một hình cấu hình riêng. Môi trường `geofigure` của `fastgeo-draw.sty` dùng cặp lệnh này.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| — | — | Không có | Hai lệnh không nhận đối số. |

**Kết quả:** không có.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={1,1}}\GeoPoint{id=C,pos={2,2.00000002}}
\GeoIfCollinear{A,B,C}{collinear}{not collinear}; \GeoSetupPush \GeoSetup{tol=1e-3}\GeoIfCollinear{A,B,C}{collinear}{not collinear}; \GeoSetupPop \GeoIfCollinear{A,B,C}{collinear}{not collinear}.
\end{document}
```

<a id="geosetseed"></a>

<a id="cmd-geosetuppop"></a>
##### `\GeoSetupPop`
*(Đã trình bày đầy đủ cùng `\GeoSetupPush` ở ngay phía trên — xem [`\GeoSetupPush`](#cmd-geosetuppush)).*

<a id="cmd-geosetseed"></a>
##### `\GeoSetSeed`

**Cú pháp**

```latex
\GeoSetSeed{<argument 1>}
```

**Mô tả.** Đặt hạt giống số nguyên cho bộ sinh điểm ngẫu nhiên để tái lập cấu hình.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | seed | Số nguyên | Hạt giống bộ sinh ngẫu nhiên. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoSetSeed{2026}
\GeoPoint{id=R,type=random-in-box,range-x={0,1},range-y={0,1}}
\GeoPrint{R}
\mbox{}
\end{document}
```

<a id="geoclearworkspace"></a>


#### 1.2. Quản lý vòng đời & Phạm vi

<a id="cmd-geoclearworkspace"></a>
##### `\GeoClearWorkspace`

**Cú pháp**

```latex
\GeoClearWorkspace
```

**Mô tả.** Quên toàn bộ đối tượng đã đăng ký trong workspace. Tên điều khiển TeX đã tạo không được giải phóng khỏi bộ nhớ.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| — | — | Không có | Lệnh không nhận đối số. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={-0.5,2}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoDistance{id=AB,from=A,to=B}
\GeoValCheck{A.x}\GeoValStrict{A.y}
\GeoScopeBegin
\GeoPoint{id=tmp,pos={7,7}}
\GeoScopeEnd
\GeoTriangle{id=T,points={A,B,C}}
\GeoRealize{T_Ha}
\GeoClearWorkspace
\noindent fastgeo \GeoVersion, \GeoVersionDate
\mbox{}
\end{document}
```

<a id="geoscopebegin"></a>

<a id="cmd-geoscopebegin"></a>
##### `\GeoScopeBegin`

**Cú pháp**

```latex
\GeoScopeBegin
```

**Mô tả.** Ghi mốc đối tượng hiện tại để các đối tượng tạo sau mốc được quên khi kết thúc scope. Có thể lồng nhau; không lưu bản sao giá trị cũ khi ghi đè một ID đã tồn tại.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| — | — | Không có | Lệnh không nhận đối số. |

**Lưu ý:** Scope quản lý vòng đời đối tượng mới; không phải cơ chế giao dịch hoàn tác các phép ghi đè. `GeoScopeBegin/End` tự chúng không tạo nhóm TeX.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={-0.5,2}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoDistance{id=AB,from=A,to=B}
\GeoValCheck{A.x}\GeoValStrict{A.y}
\GeoScopeBegin
\GeoPoint{id=tmp,pos={7,7}}
\GeoScopeEnd
\GeoTriangle{id=T,points={A,B,C}}
\GeoRealize{T_Ha}
\GeoClearWorkspace
\noindent fastgeo \GeoVersion, \GeoVersionDate
\mbox{}
\end{document}
```

<a id="geoscopeend"></a>

<a id="cmd-geoscopeend"></a>
##### `\GeoScopeEnd`

**Cú pháp**

```latex
\GeoScopeEnd
```

**Mô tả.** Đóng scope trong cùng và quên các đối tượng tạo sau mốc tương ứng; không khôi phục giá trị cũ của ID bị ghi đè.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| — | — | Không có | Lệnh không nhận đối số. |

**Lưu ý:** Scope quản lý vòng đời đối tượng mới; không phải cơ chế giao dịch hoàn tác các phép ghi đè. `GeoScopeBegin/End` tự chúng không tạo nhóm TeX.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={-0.5,2}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoDistance{id=AB,from=A,to=B}
\GeoValCheck{A.x}\GeoValStrict{A.y}
\GeoScopeBegin
\GeoPoint{id=tmp,pos={7,7}}
\GeoScopeEnd
\GeoTriangle{id=T,points={A,B,C}}
\GeoRealize{T_Ha}
\GeoClearWorkspace
\noindent fastgeo \GeoVersion, \GeoVersionDate
\mbox{}
\end{document}
```

<a id="geoscope"></a>

<a id="cmd-geoscope"></a>
##### Môi trường `GeoScope`

**Cú pháp**

```latex
\begin{GeoScope}[<setup keys>]
  <code>
\end{GeoScope}
```

**Mô tả.** Tạo nhóm TeX và scope đối tượng; nhận các khóa setup khi mở. Các đối tượng mới được quên khi đóng; những khóa setup dùng phép gán toàn cục vẫn giữ hiệu lực.

**Họ khóa:** [`fastgeo/setup`](#keys-fastgeo-setup). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | setup keys | Key–value, tùy chọn | Cấu hình áp dụng khi mở môi trường; các khóa gán toàn cục vẫn tồn tại sau khi đóng. |
| — | code | Mã LaTeX | Nội dung phạm vi đối tượng. |

**Lưu ý:** Scope quản lý vòng đời đối tượng mới; không phải cơ chế giao dịch hoàn tác các phép ghi đè. `GeoScopeBegin/End` tự chúng không tạo nhóm TeX.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\begin{GeoScope}[overwrite=warn]
\GeoPoint{id=A,pos={1,2}}
\GeoPrint{A}
\end{GeoScope}
\mbox{}
\end{document}
```

---

<a id="group-2"></a>
### 4.2. Đối tượng Hình học Cơ bản (2D & 3D)

#### 2.1. Điểm & Vector

<a id="cmd-geopoint"></a>
##### `\GeoPoint`

**Cú pháp**

```latex
\GeoPoint{id=<P>,pos={<x>,<y>}}
\GeoPoint{id=<P>,pos={<x>,<y>,<z>}}
\GeoPoint{id=<P>,type=<construction>,<point keys>}
```

**Mô tả.** Tạo điểm 2D/3D từ tọa độ, phép dựng, phép biến hình hoặc bộ sinh ngẫu nhiên. `id` đặt tên đối tượng; `type` chọn phương pháp dựng.

**Thêm ở 2.3:** `type=parallelogram, of={A,B,C}` cho đỉnh thứ tư $D=A+C-B$ (2D hoặc 3D); `type=tangent-contact, of={K1,K2}` cho tiếp điểm của hai đường tròn tiếp xúc (khoảng cách tâm bằng $r_1+r_2$ hoặc $|r_1-r_2|$ trong dung sai `tol` của `\GeoSetup`; ngược lại `nan` và một cảnh báo).

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/point; xem bảng khóa tương ứng. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={1,2}}
\GeoPrint{A}
\mbox{}
\end{document}
```

<a id="geovector"></a>

<a id="cmd-geovector"></a>
##### `\GeoVector`

**Cú pháp**

```latex
\GeoVector{id=<v>,from=<A>,to=<B>,unit=true}
\GeoVector{id=<v>,pos={<vx>,<vy>}}
\GeoVector{id=<v>,pos={<vx>,<vy>,<vz>}}
```

**Mô tả.** Tạo vector bằng cách gọi bộ dựng điểm với `type=vector`. Dùng `from`, `to` hoặc tọa độ thành phần và tùy chọn `unit=true`.

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/point; xem bảng khóa tương ứng. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=P,pos={2,1}}
\GeoMidpoint{id=M, points={A,C}}    \GeoMidpoint{id=N,points={B,C}}
\GeoOrthocenter{id=H, of={A,B,C}}                 
\GeoCircumcenterFromPoints{id=O, of={A,B,C}}      
\GeoPerpendicularLineFromPoints{id=Pp, through=P, perpendicular-to={A,B}}
\GeoAngleBisector{id=Bi, vertex=A, between={B,C}}
\GeoAngleBisectorEx{id=Be, vertex=A, between={B,C}}
\GeoIncenterAndContacts{id=I, contacts={Ta,Tb,Tc}, of={A,B,C}}
\GeoConic{id=E,type=ellipse,center=A,a=3,b=2,theta=0}   
\GeoParabola{id=Pa,center=A,p=2,theta=0}                
\GeoVector{id=V,from=A,to=C,unit=true}                  
\noindent \GeoPrint{H}
\mbox{}
\end{document}
```

<a id="geoline"></a>

##### `point`: giá trị `type`

| `type` | Khóa liên quan |
|---|---|
| `parallelogram` | `of` (ba điểm $A,B,C$; kết quả $A+C-B$) |
| `tangent-contact` | `of` (hai đường tròn) |
| `pos` | `pos / coord / coords`, `x`, `y`, `z`, `dim` |
| `polar` | `polar / pos` |
| `cylindrical` | `cylindrical / pos` |
| `spherical` | `spherical / pos` |
| `vector` | `from`, `to`, `of` |
| `midpoint` | `of` |
| `centroid` | `of` |
| `barycenter` | `of`, `weights`, `barycentric` |
| `translation` | `of`, `point`, `vector` |
| `homothety` | `of`, `point`, `center`, `ratio` |
| `inversion` | `of`, `point`, `in`, `center`, `circle`, `radius`, `power`, `sphere` |
| `spiral` | `of`, `point`, `center`, `ratio`, `angle` |
| `spiral-center` | `segment1`, `segment2` |
| `rotation` | `of`, `point`, `center`, `angle`, `axis` |
| `intersection` | `of`, `other-than`, `which`, `line`, `circle` |
| `linepoint` | `on`, `param` |
| `projection` | `of`, `point`, `onto` |
| `reflection` | `of`, `point`, `across`, `center` |
| `isogonal` | `of`, `point`, `in` |
| `isotomic` | `of`, `point`, `in` |
| `cyclocevian` | `of`, `point`, `in` |
| `pole` | `of`, `line`, `circle` |
| `isodynamic1` | `in` |
| `random-on-segment` | `of`, `range`, `segment` |
| `random-segment` | `of`, `range`, `segment` |
| `random-on-line` | `of`, `on`, `line`, `range` |
| `random-line` | `of`, `on`, `line`, `range` |
| `random-on-circle` | `of`, `on`, `circle`, `range`, `angle-range` |
| `random-circle` | `of`, `on`, `circle`, `range`, `angle-range` |
| `random-in-circle` | `of`, `in`, `circle`, `range`, `angle-range` |
| `random-disk` | `of`, `in`, `circle`, `range`, `angle-range` |
| `random-in-triangle` | `of`, `in` |
| `random-triangle` | `of`, `in` |
| `random-on-triangle` | `of`, `in` |
| `random-in-box` | `range-x`, `range-y`, `range-z` |
| `random-box` | `range-x`, `range-y`, `range-z` |
| `random-on-sphere` | `of`, `on`, `sphere` |
| `random-sphere` | `of`, `on`, `sphere` |
| `random-in-sphere` | `of`, `in`, `sphere` |
| `random-ball` | `of`, `in`, `sphere` |
| `random-on-arc` | `of`, `arc` |
| `random-arc` | `of`, `arc` |
| `random-on-conic` | `of`, `conic` |
| `random-in-conic` | `of`, `conic` |
| `isodynamic2` | `in` |
| `poncelet` | `of`, `which` |
| `fermat` | `of`, `in` |
| `fermat1` | `of`, `in` |
| `fermat2` | `of`, `in` |
| `kosnita` | `of`, `in` |
| `musselman` | `of`, `in` |
| `schiffler` | `of`, `in` |
| `feuerbach` | `of`, `in`, `which` |
| `feuerbach-a` | `of`, `in` |
| `feuerbach-b` | `of`, `in` |
| `feuerbach-c` | `of`, `in` |
| `taylor` | `of`, `in` |
| `johnson` | `of`, `in` |
| `orthopole` | `of`, `in`, `line` |
| `miquel` | `of`, `in` |
| `terquem` | `of`, `point`, `in` |
| `terquem-point` | `of`, `point`, `in` |
| `gergonne` | `of`, `in` |
| `nagel` | `of`, `in` |
| `harmonic` | `of`, `point` |
| `harmonic-conjugate` | `of`, `point` |
| `homothety-center` | `of`, `branch` |
| `homothetic-center` | `of`, `branch` |
| `glide-reflection` | `of`, `point`, `across`, `vector`, `axis`, `line` |
| `similarity-center` | `segment1`, `segment2` |
| `divide-segment` | `from`, `to`, `of`, `ratio`, `segment` |
| `radical-center` | `of` |
| `barycentric` | `of`, `weights`, `barycentric`, `in` |
| `trilinear` | `of`, `trilinear`, `in` |


#### 2.2. Đường thẳng & Mặt phẳng

<a id="cmd-geoline"></a>
##### `\GeoLine`

**Cú pháp**

```latex
\GeoLine{id=<L>,through={<A>,<B>}}
\GeoLine{id=<L>,<line keys>}
```

**Mô tả.** Tạo đường thẳng 2D/3D từ các điểm, phương trình, vector, điều kiện vuông góc/song song hoặc phép dựng chuyên biệt.

**Họ khóa:** [`fastgeo/line`](#keys-fastgeo-line). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/line; xem bảng khóa tương ứng. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\GeoLine{id=L,through={A,B}}
\GeoPrint{L}
\mbox{}
\end{document}
```

<a id="geoplane"></a>

<a id="cmd-geoplane"></a>
##### `\GeoPlane`

**Cú pháp**

```latex
\GeoPlane{id=<Pi>,point=<P>,normal={<nx>,<ny>,<nz>}}
\GeoPlane{id=<Pi>,<plane keys>}
```

**Mô tả.** Tạo mặt phẳng 3D theo phương trình, điểm và pháp tuyến, ba điểm hoặc quan hệ với các đối tượng khác.

**Họ khóa:** [`fastgeo/plane`](#keys-fastgeo-plane). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/plane; xem bảng khóa tương ứng. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0,0}}
\GeoPlane{id=Pi,point=A,normal={0,0,1}}
\GeoPrint{Pi}
\mbox{}
\end{document}
```

<a id="geocircle"></a>

##### `line`: giá trị `type`

| `type` | Khóa liên quan |
|---|---|
| `euler` | `in` |
| `external-bisector-axis` | `in` |
| `splitter` | `in`, `vertex` |
| `cleaver` | `in`, `vertex` |
| `symmedian` | `in`, `vertex` |
| `altitude` | `in`, `vertex` |
| `median` | `in`, `vertex` |
| `bisector` | `in`, `vertex` |
| `internal-bisector` | `in`, `vertex` |
| `external-bisector` | `in`, `vertex` |
| `secant` | `point`, `parallel-to`, `circle`, `param`, `chord-length`, `intersections`, `contacts`, `midpoint`, `which` |
| `chord-of-contact` | `point`, `circle`, `intersections`, `contacts`, `midpoint` |
| `common-tangent` | `circles`, `branch`, `intersections`, `contacts`, `which` |
| `chord-of-length` | `point`, `parallel-to`, `circle`, `param`, `chord-length`, `intersections`, `contacts`, `midpoint`, `which` |
| `butterfly-chord` | `through`, `point`, `circle`, `chords`, `intersections`, `contacts`, `midpoint`, `which` |
| `simson` | `in`, `point` |
| `steiner` | `in`, `point` |
| `trilinear-polar` | `in`, `point` |
| `orthic-axis` | `in` |
| `polar` | `point`, `circle` |
| `inversion` | `in`, `line`, `center`, `radius`, `power`, `circle` |
| `spiral` | `line`, `center`, `ratio` |
| `lemoine-axis` | `in`, `through` |
| `lemoine` | `in`, `through` |
| `newton` | `in`, `through` |
| `newton-gauss` | `in`, `through` |
| `droz-farny` | `in`, `through`, `line` |
| `desargues-axis` | `in`, `through`, `center`, `intersections`, `center-out` |
| `pascal` | `in`, `through`, `intersections` |
| `pappus` | `in`, `through`, `intersections` |
| `monge-line` | `in`, `through`, `circles`, `branch`, `intersections` |
| `monge` | `in`, `through`, `circles`, `branch`, `intersections` |


#### 2.3. Đường tròn, Mặt cầu, Cung & Hình quạt

<a id="cmd-geocircle"></a>
##### `\GeoCircle`

**Cú pháp**

```latex
\GeoCircle{id=<K>,center=<O>,radius=<r>}
\GeoCircle{id=<K>,<hypersphere keys>}
```

**Mô tả.** Tạo đường tròn 2D từ tâm, bán kính, đường kính, các điểm đi qua hoặc một phép dựng đường tròn chuyên biệt.

**Họ khóa:** [`fastgeo/hypersphere`](#keys-fastgeo-hypersphere). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/hypersphere; xem bảng khóa tương ứng. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\GeoCircle{id=K,center=A,radius=2}
\GeoPrint{K}
\mbox{}
\end{document}
```

<a id="geosphere"></a>

<a id="cmd-geosphere"></a>
##### `\GeoSphere`

**Cú pháp**

```latex
\GeoSphere{id=<S>,center=<O>,radius=<r>}
\GeoSphere{id=<S>,<hypersphere keys>}
```

**Mô tả.** Tạo mặt cầu 3D; dùng chung họ khóa `fastgeo/hypersphere` với đường tròn.

**Họ khóa:** [`fastgeo/hypersphere`](#keys-fastgeo-hypersphere). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/hypersphere; xem bảng khóa tương ứng. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=O,pos={0,0,0}}
\GeoSphere{id=S,center=O,radius=3}
\GeoPrint{S}
\mbox{}
\end{document}
```

<a id="geotriangle"></a>

<a id="cmd-geoarc"></a>
##### `\GeoArc`

**Cú pháp**

```latex
\GeoArc{<keys>}
```

**Mô tả.** Tạo cung tròn từ đường tròn hoặc tâm–bán kính và hai góc, hay từ các điểm/điều kiện dây cung.

**Họ khóa:** [`fastgeo/arc`](#keys-fastgeo-arc). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/arc; xem bảng khóa tương ứng. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\GeoArc{id=Arc,center=A,radius=2,start-angle=0,end-angle=90}
\GeoPrint{Arc}
\mbox{}
\end{document}
```

<a id="geosector"></a>

<a id="cmd-geosector"></a>
##### `\GeoSector`

**Cú pháp**

```latex
\GeoSector{<keys>}
```

**Mô tả.** Tạo miền quạt tròn, viên phân hoặc vành khăn theo `type=sector`, `segment`, `annulus`.

**Họ khóa:** [`fastgeo/sector`](#keys-fastgeo-sector). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/sector; xem bảng khóa tương ứng. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\GeoSector{id=Sec,center=A,radius=2,start-angle=0,end-angle=90}
\GeoPrint{Sec}
\mbox{}
\end{document}
```

<a id="construction"></a>

##### `hypersphere`: giá trị `type`

| `type` | Khóa liên quan |
|---|---|
| `mixtilinear` | `in`, `vertex`, `touch-out` |
| `ex-mixtilinear` | `in`, `vertex` |
| `mixtilinear-ex` | `in`, `vertex` |
| `hagge` | `in`, `point` |
| `terquem` | `in`, `point` |
| `terquem-circle` | `in`, `point` |
| `apollonius` | `in`, `vertex`, `points`, `ratio` |
| `ppl` | `touch-out`, `points`, `line`, `solution` |
| `pll` | `lines`, `point`, `solution` |
| `ppc` | `touch-out`, `points`, `circle`, `solution` |
| `llr` | `radius`, `lines`, `solution` |
| `ccc` | `circles`, `contact` |
| `inversion` | `in`, `center`, `radius`, `line`, `circle`, `wrt`, `power` |
| `spiral` | `center`, `circle`, `ratio`, `angle` |
| `spieker` | `in` |
| `brocard` | `in` |
| `coaxial` | `through`, `circles`, `lambda` |
| `orthogonal` | `center`, `center-on`, `circle`, `circles`, `to` |
| `taylor` | `in` |


#### 2.4. Đường Conic

<a id="cmd-geoconic"></a>
##### `\GeoConic`

**Cú pháp**

```latex
\GeoConic{<keys>}
```

**Mô tả.** Tạo conic dạng ellipse, hyperbola hoặc parabola, từ tham số hình học, phương trình hoặc năm điểm.

**Họ khóa:** [`fastgeo/conic`](#keys-fastgeo-conic). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/conic; xem bảng khóa tương ứng. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\GeoConic{id=E,type=ellipse,center=A,a=3,b=2}
\GeoPrint{E}
\mbox{}
\end{document}
```

<a id="geoellipse"></a>

<a id="cmd-geoellipse"></a>
##### `\GeoEllipse`

**Cú pháp**

```latex
\GeoEllipse{<keys>}
```

**Mô tả.** Gọi bộ dựng conic với `type=ellipse`; có thể đặt tâm và bán trục hoặc hai tiêu điểm và tổng khoảng cách.

**Họ khóa:** [`fastgeo/conic`](#keys-fastgeo-conic). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/conic; xem bảng khóa tương ứng. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\GeoEllipse{id=E,center=A,a=3,b=2}
\GeoPrint{E}
\mbox{}
\end{document}
```

<a id="geohyperbola"></a>

<a id="cmd-geohyperbola"></a>
##### `\GeoHyperbola`

**Cú pháp**

```latex
\GeoHyperbola{<keys>}
```

**Mô tả.** Gọi bộ dựng conic với `type=hyperbola`; có thể dùng tâm và bán trục hoặc tiêu điểm và hiệu khoảng cách.

**Họ khóa:** [`fastgeo/conic`](#keys-fastgeo-conic). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/conic; xem bảng khóa tương ứng. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\GeoHyperbola{id=H,center=A,a=3,b=2}
\GeoPrint{H}
\mbox{}
\end{document}
```

<a id="geoparabola"></a>

<a id="cmd-geoparabola"></a>
##### `\GeoParabola`

**Cú pháp**

```latex
\GeoParabola{<keys>}
```

**Mô tả.** Gọi bộ dựng conic với `type=parabola`. Với `center`, `p`, `theta=0`, phương trình cục bộ là $y^2=2px$; tiêu điểm cách đỉnh $p/2$.

**Họ khóa:** [`fastgeo/conic`](#keys-fastgeo-conic). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/conic; xem bảng khóa tương ứng. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\GeoParabola{id=Pa,center=A,p=2}
\GeoPrint{Pa}
\mbox{}
\end{document}
```

<a id="geoarc"></a>

##### Các lựa chọn khác

| Giao diện | Giá trị |
|---|---|
| Conic | `ellipse`, `hyperbola`, `parabola` |
| Sector | `sector`, `segment`, `annulus` |
| Projection | `ortho`, `isometric`, `cabinet`, `cavalier`, `perspective` |
| Axes | `xy-depth`, `x-horizontal` |
| Định dạng số | `surd`, `frac`, `dec`, `raw` |

<a id="outputs"></a>


#### 2.5. Tam giác & Đối tượng Dẫn xuất

<a id="cmd-geotriangle"></a>
##### `\GeoTriangle`

**Cú pháp**

```latex
\GeoTriangle{id=<T>,points={<A>,<B>,<C>},<triangle keys>}
```

**Mô tả.** Tạo tam giác từ ba điểm, tính các đại lượng và tạo các đối tượng con theo mức chi tiết. Mặc định dùng chế độ `lean`; các phần nâng cao được dựng khi cần.

**Họ khóa:** [`fastgeo/triangle`](#keys-fastgeo-triangle). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/triangle; xem bảng khóa tương ứng. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\GeoTriangle{id=T,points={A,B,C}}
\GeoPrint{T}
\mbox{}
\end{document}
```

<a id="georealize"></a>

<a id="cmd-georealize"></a>
##### `\GeoRealize`

**Cú pháp**

```latex
\GeoRealize{<argument 1>}
```

**Mô tả.** Dựng ngay các đối tượng con chưa có của tam giác lean. Truyền ID tam giác để hoàn thiện toàn bộ hoặc tên đối tượng con để hoàn thiện phần cần thiết.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | names | Danh sách ID phân cách dấu phẩy | ID tam giác hoặc đối tượng con như T_fermat. |

**Kết quả:** the sub-objects.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={-0.5,2}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoDistance{id=AB,from=A,to=B}
\GeoValCheck{A.x}\GeoValStrict{A.y}
\GeoScopeBegin
\GeoPoint{id=tmp,pos={7,7}}
\GeoScopeEnd
\GeoTriangle{id=T,points={A,B,C}}
\GeoRealize{T_Ha}
\GeoClearWorkspace
\noindent fastgeo \GeoVersion, \GeoVersionDate
\mbox{}
\end{document}
```

<a id="geoconic"></a>

##### `triangle`: giá trị `type`

| `type` | Khóa liên quan |
|---|---|
| `medial` | Dùng dữ liệu đã cấu hình của bộ dựng. |
| `orthic` | Dùng dữ liệu đã cấu hình của bộ dựng. |
| `intouch` | Dùng dữ liệu đã cấu hình của bộ dựng. |
| `contact` | Dùng dữ liệu đã cấu hình của bộ dựng. |
| `extouch` | Dùng dữ liệu đã cấu hình của bộ dựng. |
| `tangential` | Dùng dữ liệu đã cấu hình của bộ dựng. |
| `euler` | Dùng dữ liệu đã cấu hình của bộ dựng. |
| `polar` | `circle` |
| `anticomplementary` | Dùng dữ liệu đã cấu hình của bộ dựng. |
| `cevian` | `point` |
| `pedal` | `point` |
| `antipedal` | `point` |
| `morley` | Dùng dữ liệu đã cấu hình của bộ dựng. |
| `spiral` | `center`, `ratio`, `angle` |
| `excentral` | Dùng dữ liệu đã cấu hình của bộ dựng. |
| `billiard` | Dùng dữ liệu đã cấu hình của bộ dựng. |
| `symmedian` | Dùng dữ liệu đã cấu hình của bộ dựng. |
| `macbeath` | Dùng dữ liệu đã cấu hình của bộ dựng. |
| `cevian-nest` | `point` |
| `napoleon` | Dùng dữ liệu đã cấu hình của bộ dựng. |
| `napoleon-outer` | Dùng dữ liệu đã cấu hình của bộ dựng. |
| `napoleon-inner` | Dùng dữ liệu đã cấu hình của bộ dựng. |
| `johnson` | Dùng dữ liệu đã cấu hình của bộ dựng. |

---

<a id="group-3"></a>
### 4.3. Phép Dựng Cơ bản, Tâm Tam giác & Hình học Olympiad

#### 3.1. Phép dựng cốt lõi (hỗ trợ cả dạng vị trí & key–value)

<a id="cmd-geomidpoint"></a>
##### `\GeoMidpoint`

**Cú pháp**

```latex
\GeoMidpoint{id=<M>, points={<A>,<B>}}
\GeoMidpoint[<point keys>]{id=<M>,points={<A>,<B>}}
```

**Mô tả.** Dựng trung điểm của hai điểm bằng dạng vị trí hoặc dạng key–value. Dạng vị trí đọc thêm hai nhóm ID đầu mút bằng macro phụ.

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value, tùy chọn | Khóa của point trong dạng key–value. |
| 2 | keys hoặc M | Key–value hoặc chuỗi ID | Dạng khóa: id và points/of; dạng vị trí: ID trung điểm. |
| 3–4 | A, B | Hai chuỗi ID | Chỉ ở dạng vị trí; được macro phụ đọc thêm. |

**Kết quả:** point.

**Thời điểm khả dụng:** Được đăng ký tại hook đầu tài liệu nếu tên lệnh chưa tồn tại; dùng sau `\begin{document}`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=P,pos={2,1}}
\GeoMidpoint{id=M, points={A,C}}    \GeoMidpoint{id=N,points={B,C}}
\GeoOrthocenter{id=H, of={A,B,C}}                 
\GeoCircumcenterFromPoints{id=O, of={A,B,C}}      
\GeoPerpendicularLineFromPoints{id=Pp, through=P, perpendicular-to={A,B}}
\GeoAngleBisector{id=Bi, vertex=A, between={B,C}}
\GeoAngleBisectorEx{id=Be, vertex=A, between={B,C}}
\GeoIncenterAndContacts{id=I, contacts={Ta,Tb,Tc}, of={A,B,C}}
\GeoConic{id=E,type=ellipse,center=A,a=3,b=2,theta=0}   
\GeoParabola{id=Pa,center=A,p=2,theta=0}                
\GeoVector{id=V,from=A,to=C,unit=true}                  
\noindent \GeoPrint{H}
\mbox{}
\end{document}
```

<a id="georeflection"></a>

<a id="cmd-geopointreflect"></a>
##### `\GeoPointReflect`

**Cú pháp**

```latex
\GeoPointReflect{id=<P'>, point=<P>, across=<L>}
\GeoPointReflect{id=<P'>, point=<P>, across=<L>}
```

**Mô tả.** Dạng vị trí của phép phản xạ: Q là ảnh của P qua đối tượng across, có thể là điểm, đường hoặc mặt phẳng.

**Dạng key–value (từ 2.3).** Khi đối số thứ nhất chứa dấu `=`, lệnh đọc các khóa thay vì các đối số vị trí; có thể viết thêm `[<khóa>]` trước đối số đó. Dạng vị trí không đổi. Thiếu khóa hoặc sai số phần tử là một cảnh báo và kết quả không xác định (`nan`). Khóa: `id` (điểm đầu ra), `point` (điểm cần phản xạ), `across` (điểm, đường thẳng hoặc mặt phẳng). Tương đương `\GeoPointReflection{id=,point=,across=}`.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | Q | Chuỗi ID | ID điểm đầu ra |
| 2 | P | Chuỗi ID | ID điểm cần phản xạ |
| 3 | across | Chuỗi ID | ID điểm, đường thẳng hoặc mặt phẳng đối xứng |

**Kết quả:** point.

**Thời điểm khả dụng:** Được đăng ký tại hook đầu tài liệu nếu tên lệnh chưa tồn tại; dùng sau `\begin{document}`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\GeoCircle{id=K,center=A,radius=2}
\GeoLine{id=L,through={B,C}}
\GeoPointReflect{id=Q, point=P, across=L}
\GeoPrint{Q}
\mbox{}
\end{document}
```

<a id="geoperpendicularlinefrompoints"></a>

<a id="cmd-geoperpendicularlinefrompoints"></a>
##### `\GeoPerpendicularLineFromPoints`

**Cú pháp**

```latex
\GeoPerpendicularLineFromPoints{id=<L>, through=<P>, perpendicular-to={<A>,<B>}}
\GeoPerpendicularLineFromPoints{id=<L>, through=<P>, perpendicular-to={<A>,<B>}}
```

**Mô tả.** Dựng đường thẳng phẳng qua P và vuông góc với đường AB.

> [!NOTE]
> **Phân biệt nhanh — Dựng đường vuông góc:** `\GeoPerpendicularLineFromPoints{id=..., through=P, perpendicular-to={A,B}}` bắt buộc truyền đúng **2 điểm** `{A,B}` (không nhận object `line`). Nếu đã có sẵn object `line` (2D) hoặc `plane` (3D), hãy dùng `\GeoLine{id=..., point=P, perp-to=L}`.

**Dạng key–value (từ 2.3).** Khi đối số thứ nhất chứa dấu `=`, lệnh đọc các khóa thay vì các đối số vị trí; có thể viết thêm `[<khóa>]` trước đối số đó. Dạng vị trí không đổi. Thiếu khóa hoặc sai số phần tử là một cảnh báo và kết quả không xác định (`nan`). Khóa: `id` (đường đầu ra), `through` (điểm đường đi qua), `perpendicular-to` (đúng hai điểm xác định đường AB).

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | L | Chuỗi ID | ID đường đầu ra |
| 2 | P | Chuỗi ID | ID điểm đường đi qua |
| 3 | A | Chuỗi ID | ID điểm đầu đoạn |
| 4 | B | Chuỗi ID | ID điểm cuối đoạn |

**Kết quả:** line.

**Thời điểm khả dụng:** Được đăng ký tại hook đầu tài liệu nếu tên lệnh chưa tồn tại; dùng sau `\begin{document}`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=P,pos={2,1}}
\GeoMidpoint{id=M, points={A,C}}    \GeoMidpoint{id=N,points={B,C}}
\GeoOrthocenter{id=H, of={A,B,C}}                 
\GeoCircumcenterFromPoints{id=O, of={A,B,C}}      
\GeoPerpendicularLineFromPoints{id=Pp, through=P, perpendicular-to={A,B}}
\GeoAngleBisector{id=Bi, vertex=A, between={B,C}}
\GeoAngleBisectorEx{id=Be, vertex=A, between={B,C}}
\GeoIncenterAndContacts{id=I, contacts={Ta,Tb,Tc}, of={A,B,C}}
\GeoConic{id=E,type=ellipse,center=A,a=3,b=2,theta=0}   
\GeoParabola{id=Pa,center=A,p=2,theta=0}                
\GeoVector{id=V,from=A,to=C,unit=true}                  
\noindent \GeoPrint{H}
\mbox{}
\end{document}
```

<a id="geocircumcenterfrompoints"></a>

<a id="cmd-geocircumcenterfrompoints"></a>
##### `\GeoCircumcenterFromPoints`

**Cú pháp**

```latex
\GeoCircumcenterFromPoints{id=<O>, radius=<radius-id>, of={<A>,<B>,<C>}}
\GeoCircumcenterFromPoints{id=<O>, radius=<radius-id>, of={<A>}}{<B>}{<C>}
\GeoCircumcenterFromPoints{id=<O>, of={<A>,<B>,<C>}, radius=<radius-id>}
```

**Mô tả.** Dựng tâm ngoại tiếp từ ba điểm, tùy chọn lưu bán kính vào một scalar. Nhận cả danh sách ba ID trong một nhóm và ba nhóm riêng.

> [!NOTE]
> **Phân biệt nhanh — Tâm ngoại tiếp vs Đường tròn ngoại tiếp:** `\GeoCircumcenterFromPoints{id=O, of={A,B,C}, radius=R}` **luôn lưu điểm tâm ngoại tiếp** (`point`) vào `id=O` (`O.x`, `O.y`), còn `radius=R` chỉ là tùy chọn lưu thêm bán kính dạng `scalar`. Nếu muốn lưu trọn bộ đường tròn ngoại tiếp (`C.cx`, `C.cy`, `C.r`), hãy dùng `\GeoCircle{id=C, through={A,B,C}}`.

**Dạng key–value (từ 2.3).** Khi đối số thứ nhất chứa dấu `=`, lệnh đọc các khóa thay vì các đối số vị trí; có thể viết thêm `[<khóa>]` trước đối số đó. Dạng vị trí không đổi. Thiếu khóa hoặc sai số phần tử là một cảnh báo và kết quả không xác định (`nan`). Khóa: `id` (tâm đầu ra), `of` (đúng ba điểm), `radius` (tùy chọn: scalar bán kính).

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | O | Chuỗi ID | Tâm ngoại tiếp đầu ra. |
| 2 | radius-id | Chuỗi ID, tùy chọn | Scalar bán kính đầu ra. |
| 3 | A,B,C hoặc A | Danh sách ID hoặc ID | Ba đỉnh, hoặc đỉnh đầu tiên ở dạng tách nhóm. |
| 4–5 | B, C | Chuỗi ID | Macro phụ đọc thêm ở dạng tách nhóm. |

**Kết quả:** point.

**Thời điểm khả dụng:** Được đăng ký tại hook đầu tài liệu nếu tên lệnh chưa tồn tại; dùng sau `\begin{document}`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=P,pos={2,1}}
\GeoMidpoint{id=M, points={A,C}}    \GeoMidpoint{id=N,points={B,C}}
\GeoOrthocenter{id=H, of={A,B,C}}                 
\GeoCircumcenterFromPoints{id=O, of={A,B,C}}      
\GeoPerpendicularLineFromPoints{id=Pp, through=P, perpendicular-to={A,B}}
\GeoAngleBisector{id=Bi, vertex=A, between={B,C}}
\GeoAngleBisectorEx{id=Be, vertex=A, between={B,C}}
\GeoIncenterAndContacts{id=I, contacts={Ta,Tb,Tc}, of={A,B,C}}
\GeoConic{id=E,type=ellipse,center=A,a=3,b=2,theta=0}   
\GeoParabola{id=Pa,center=A,p=2,theta=0}                
\GeoVector{id=V,from=A,to=C,unit=true}                  
\noindent \GeoPrint{H}
\mbox{}
\end{document}
```

<a id="geoorthocenter"></a>

<a id="cmd-geoorthocenter"></a>
##### `\GeoOrthocenter`

**Cú pháp**

```latex
\GeoOrthocenter{id=<H>, of={<A>,<B>,<C>}}
\GeoOrthocenter{id=<H>, of={<A>,<B>,<C>}}
```

**Mô tả.** Dựng trực tâm của tam giác có ba đỉnh cho trước.

**Dạng key–value (từ 2.3).** Khi đối số thứ nhất chứa dấu `=`, lệnh đọc các khóa thay vì các đối số vị trí; có thể viết thêm `[<khóa>]` trước đối số đó. Dạng vị trí không đổi. Thiếu khóa hoặc sai số phần tử là một cảnh báo và kết quả không xác định (`nan`). Khóa: `id` (trực tâm đầu ra), `of` (đúng ba đỉnh).

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | H | Chuỗi ID | ID trực tâm đầu ra |
| 2 | A | Chuỗi ID | ID đỉnh thứ nhất |
| 3 | B | Chuỗi ID | ID đỉnh thứ hai |
| 4 | C | Chuỗi ID | ID đỉnh thứ ba |

**Kết quả:** point.

**Thời điểm khả dụng:** Được đăng ký tại hook đầu tài liệu nếu tên lệnh chưa tồn tại; dùng sau `\begin{document}`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=P,pos={2,1}}
\GeoMidpoint{id=M, points={A,C}}    \GeoMidpoint{id=N,points={B,C}}
\GeoOrthocenter{id=H, of={A,B,C}}                 
\GeoCircumcenterFromPoints{id=O, of={A,B,C}}      
\GeoPerpendicularLineFromPoints{id=Pp, through=P, perpendicular-to={A,B}}
\GeoAngleBisector{id=Bi, vertex=A, between={B,C}}
\GeoAngleBisectorEx{id=Be, vertex=A, between={B,C}}
\GeoIncenterAndContacts{id=I, contacts={Ta,Tb,Tc}, of={A,B,C}}
\GeoConic{id=E,type=ellipse,center=A,a=3,b=2,theta=0}   
\GeoParabola{id=Pa,center=A,p=2,theta=0}                
\GeoVector{id=V,from=A,to=C,unit=true}                  
\noindent \GeoPrint{H}
\mbox{}
\end{document}
```

<a id="geoanglebisector"></a>

<a id="cmd-geoanglebisector"></a>
##### `\GeoAngleBisector`

**Cú pháp**

```latex
\GeoAngleBisector{id=<L>, foot=<D>, vertex=<A>, between={<B>,<C>}}
\GeoAngleBisector{id=<L>, vertex=<A>, between={<B>,<C>}, foot=<D>}
```

**Mô tả.** Dựng đường phân giác trong tại điểm đầu tiên `A` của góc $BAC$. Đối số tùy chọn đặt tên giao điểm của phân giác với đường thẳng $BC$, không phải vector chỉ phương.

**Dạng key–value (từ 2.3).** Khi đối số thứ nhất chứa dấu `=`, lệnh đọc các khóa thay vì các đối số vị trí; có thể viết thêm `[<khóa>]` trước đối số đó. Dạng vị trí không đổi. Thiếu khóa hoặc sai số phần tử là một cảnh báo và kết quả không xác định (`nan`). Khóa: `id` (đường đầu ra), `vertex` (đỉnh góc), `between` (hai điểm trên hai tia, đúng hai phần tử), `foot` (tùy chọn: giao điểm với BC). Dạng key viết đỉnh bằng khóa riêng nên không cần nhớ "đỉnh đứng đầu" của dạng vị trí.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | L | Chuỗi ID | ID đường đầu ra |
| 2 | D | Chuỗi ID | ID giao điểm với BC, tùy chọn; bỏ trống thì không lưu |
| 3 | A | Chuỗi ID | ID đỉnh góc |
| 4 | B | Chuỗi ID | ID điểm trên tia thứ nhất |
| 5 | C | Chuỗi ID | ID điểm trên tia thứ hai |

**Kết quả:** line.

**Thời điểm khả dụng:** Được đăng ký tại hook đầu tài liệu nếu tên lệnh chưa tồn tại; dùng sau `\begin{document}`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=P,pos={2,1}}
\GeoMidpoint{id=M, points={A,C}}    \GeoMidpoint{id=N,points={B,C}}
\GeoOrthocenter{id=H, of={A,B,C}}                 
\GeoCircumcenterFromPoints{id=O, of={A,B,C}}      
\GeoPerpendicularLineFromPoints{id=Pp, through=P, perpendicular-to={A,B}}
\GeoAngleBisector{id=Bi, vertex=A, between={B,C}}
\GeoAngleBisectorEx{id=Be, vertex=A, between={B,C}}
\GeoIncenterAndContacts{id=I, contacts={Ta,Tb,Tc}, of={A,B,C}}
\GeoConic{id=E,type=ellipse,center=A,a=3,b=2,theta=0}   
\GeoParabola{id=Pa,center=A,p=2,theta=0}                
\GeoVector{id=V,from=A,to=C,unit=true}                  
\noindent \GeoPrint{H}
\mbox{}
\end{document}
```

<a id="geoanglebisectorex"></a>

<a id="cmd-geoanglebisectorex"></a>
##### `\GeoAngleBisectorEx`

**Cú pháp**

```latex
\GeoAngleBisectorEx{id=<L>, foot=<D>, vertex=<A>, between={<B>,<C>}}
\GeoAngleBisectorEx{id=<L>, vertex=<A>, between={<B>,<C>}, foot=<D>}
```

**Mô tả.** Dựng đường phân giác ngoài tại `A`. Đối số tùy chọn đặt tên giao điểm với đường thẳng $BC$ khi hữu hạn; khi $AB=AC$, đường kết quả song song $BC$.

**Dạng key–value (từ 2.3).** Khi đối số thứ nhất chứa dấu `=`, lệnh đọc các khóa thay vì các đối số vị trí; có thể viết thêm `[<khóa>]` trước đối số đó. Dạng vị trí không đổi. Thiếu khóa hoặc sai số phần tử là một cảnh báo và kết quả không xác định (`nan`). Khóa như `\GeoAngleBisector`: `id`, `vertex`, `between`, `foot` (tùy chọn).

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | L | Chuỗi ID | ID đường đầu ra |
| 2 | D | Chuỗi ID | ID giao điểm với BC, tùy chọn; bỏ trống thì không lưu |
| 3 | A | Chuỗi ID | ID đỉnh góc |
| 4 | B | Chuỗi ID | ID điểm trên tia thứ nhất |
| 5 | C | Chuỗi ID | ID điểm trên tia thứ hai |

**Kết quả:** line.

**Thời điểm khả dụng:** Được đăng ký tại hook đầu tài liệu nếu tên lệnh chưa tồn tại; dùng sau `\begin{document}`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=P,pos={2,1}}
\GeoMidpoint{id=M, points={A,C}}    \GeoMidpoint{id=N,points={B,C}}
\GeoOrthocenter{id=H, of={A,B,C}}                 
\GeoCircumcenterFromPoints{id=O, of={A,B,C}}      
\GeoPerpendicularLineFromPoints{id=Pp, through=P, perpendicular-to={A,B}}
\GeoAngleBisector{id=Bi, vertex=A, between={B,C}}
\GeoAngleBisectorEx{id=Be, vertex=A, between={B,C}}
\GeoIncenterAndContacts{id=I, contacts={Ta,Tb,Tc}, of={A,B,C}}
\GeoConic{id=E,type=ellipse,center=A,a=3,b=2,theta=0}   
\GeoParabola{id=Pa,center=A,p=2,theta=0}                
\GeoVector{id=V,from=A,to=C,unit=true}                  
\noindent \GeoPrint{H}
\mbox{}
\end{document}
```

<a id="geoincenterandcontacts"></a>

<a id="cmd-geoincenterandcontacts"></a>
##### `\GeoIncenterAndContacts`

**Cú pháp**

```latex
\GeoIncenterAndContacts{id=<I>, contacts={<Ta>,<Tb>,<Tc>}, radius=<r>, of={<A>,<B>,<C>}}
\GeoIncenterAndContacts{id=<I>, of={<A>,<B>,<C>}, contacts={<Ta>,<Tb>,<Tc>}, radius=<r>}
```

**Mô tả.** Dựng tâm nội tiếp và ba tiếp điểm trên các cạnh BC, CA, AB theo thứ tự. Đối số tùy chọn đặt tên scalar bán kính nội tiếp.

**Dạng key–value (từ 2.3).** Khi đối số thứ nhất chứa dấu `=`, lệnh đọc các khóa thay vì các đối số vị trí; có thể viết thêm `[<khóa>]` trước đối số đó. Dạng vị trí không đổi. Thiếu khóa hoặc sai số phần tử là một cảnh báo và kết quả không xác định (`nan`). Khóa: `id` (tâm nội tiếp), `of` (đúng ba đỉnh), `contacts` (tùy chọn: ba ID tiếp điểm trên BC, CA, AB; bỏ trống thì đặt tên `<id>_a`, `<id>_b`, `<id>_c`), `radius` (tùy chọn: scalar bán kính nội tiếp).

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | I | Chuỗi ID | ID tâm nội tiếp |
| 2 | Ta | Chuỗi ID | ID tiếp điểm trên BC |
| 3 | Tb | Chuỗi ID | ID tiếp điểm trên CA |
| 4 | Tc | Chuỗi ID | ID tiếp điểm trên AB |
| 5 | r | Chuỗi ID | ID scalar bán kính, tùy chọn |
| 6 | A | Chuỗi ID | ID đỉnh thứ nhất |
| 7 | B | Chuỗi ID | ID đỉnh thứ hai |
| 8 | C | Chuỗi ID | ID đỉnh thứ ba |

**Kết quả:** points.

**Thời điểm khả dụng:** Được đăng ký tại hook đầu tài liệu nếu tên lệnh chưa tồn tại; dùng sau `\begin{document}`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=P,pos={2,1}}
\GeoMidpoint{id=M, points={A,C}}    \GeoMidpoint{id=N,points={B,C}}
\GeoOrthocenter{id=H, of={A,B,C}}                 
\GeoCircumcenterFromPoints{id=O, of={A,B,C}}      
\GeoPerpendicularLineFromPoints{id=Pp, through=P, perpendicular-to={A,B}}
\GeoAngleBisector{id=Bi, vertex=A, between={B,C}}
\GeoAngleBisectorEx{id=Be, vertex=A, between={B,C}}
\GeoIncenterAndContacts{id=I, contacts={Ta,Tb,Tc}, of={A,B,C}}
\GeoConic{id=E,type=ellipse,center=A,a=3,b=2,theta=0}   
\GeoParabola{id=Pa,center=A,p=2,theta=0}                
\GeoVector{id=V,from=A,to=C,unit=true}                  
\noindent \GeoPrint{H}
\mbox{}
\end{document}
```

<a id="geogergonnepoint"></a>


#### 3.2. Tọa độ Trọng tâm, Tam tuyến & Tâm Nâng cao

<a id="cmd-geopointbarycentric"></a>
##### `\GeoPointBarycentric`

**Cú pháp**

```latex
\GeoPointBarycentric{id=<P>, in={<A>,<B>,<C>}, barycentric={<u>,<v>,<w>}}
```

**Mô tả.** Dựng điểm theo ba trọng số barycentric đối với ba đỉnh tam giác. Tổng trọng số bằng 0 cho kết quả không xác định.

> [!NOTE]
> **Phân biệt nhanh — Tỉ cự tam giác (3 điểm) vs Tâm tỉ cự $n$ điểm:** `\GeoPointBarycentric` bắt buộc nhận đúng **3 đỉnh tam giác** (`triangle=T` hoặc `in/of={A,B,C}`) và đúng **3 trọng số**. Nếu cần tính tâm tỉ cự cho **$n$ điểm – $n$ trọng số** bất kỳ ($n \ge 1$, hỗ trợ 2D/3D), hãy dùng `\GeoPoint{id=G, type=barycenter, of={A,B,C,D}, weights={1,2,3,4}}`.

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/point; xem bảng khóa tương ứng. |

**Kết quả:** point: `x` `y`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoTriangle{id=T,points={A,B,C}}
\GeoGergonnePoint{id=Ge,in=T}
\GeoNagelPoint{id=Na,in=T}
\GeoSchifflerPoint{id=Sc,in=T}
\GeoPointBarycentric{id=Pb,in={A,B,C},barycentric={1,2,3}}
\GeoPointTrilinear{id=Pt,in={A,B,C},trilinear={1,2,3}}
\GeoToBarycentric{point=Pb,triangle={A,B,C},out={u,v,w}}
\noindent \GeoPrint{Ge}
\mbox{}
\end{document}
```

<a id="geopointtrilinear"></a>

<a id="cmd-geopointtrilinear"></a>
##### `\GeoPointTrilinear`

**Cú pháp**

```latex
\GeoPointTrilinear{id=<P>, in={<A>,<B>,<C>}, trilinear={<x>,<y>,<z>}}
```

**Mô tả.** Dựng điểm theo tọa độ tam tuyến x:y:z, tương đương trọng số barycentric ax:by:cz.

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/point; xem bảng khóa tương ứng. |

**Kết quả:** point: `x` `y`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoTriangle{id=T,points={A,B,C}}
\GeoGergonnePoint{id=Ge,in=T}
\GeoNagelPoint{id=Na,in=T}
\GeoSchifflerPoint{id=Sc,in=T}
\GeoPointBarycentric{id=Pb,in={A,B,C},barycentric={1,2,3}}
\GeoPointTrilinear{id=Pt,in={A,B,C},trilinear={1,2,3}}
\GeoToBarycentric{point=Pb,triangle={A,B,C},out={u,v,w}}
\noindent \GeoPrint{Ge}
\mbox{}
\end{document}
```

<a id="geotobarycentric"></a>

<a id="cmd-geotobarycentric"></a>
##### `\GeoToBarycentric`

**Cú pháp**

```latex
\GeoToBarycentric{point=<P>, triangle={<A>,<B>,<C>}, out={<u>,<v>,<w>}}
```

**Mô tả.** Chuyển một điểm sang ba tọa độ trọng tâm chuẩn hóa có tổng bằng 1 và lưu vào ba scalar.

**Họ khóa:** [`fastgeo/solve`](#keys-fastgeo-solve). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/solve; xem bảng khóa tương ứng. |

**Kết quả:** scalars `u`, `v`, `w`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoTriangle{id=T,points={A,B,C}}
\GeoGergonnePoint{id=Ge,in=T}
\GeoNagelPoint{id=Na,in=T}
\GeoSchifflerPoint{id=Sc,in=T}
\GeoPointBarycentric{id=Pb,in={A,B,C},barycentric={1,2,3}}
\GeoPointTrilinear{id=Pt,in={A,B,C},trilinear={1,2,3}}
\GeoToBarycentric{point=Pb,triangle={A,B,C},out={u,v,w}}
\noindent \GeoPrint{Ge}
\mbox{}
\end{document}
```

<a id="geoexmixtilinearcircle"></a>

<a id="cmd-geogergonnepoint"></a>
##### `\GeoGergonnePoint`

**Cú pháp**

```latex
\GeoGergonnePoint{id=<G>, in=<T>}
```

**Mô tả.** Dựng điểm Gergonne của tam giác: giao ba đường nối đỉnh với tiếp điểm nội tiếp trên cạnh đối diện.

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/point; xem bảng khóa tương ứng. |

**Kết quả:** point: `x` `y`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoTriangle{id=T,points={A,B,C}}
\GeoGergonnePoint{id=Ge,in=T}
\GeoNagelPoint{id=Na,in=T}
\GeoSchifflerPoint{id=Sc,in=T}
\GeoPointBarycentric{id=Pb,in={A,B,C},barycentric={1,2,3}}
\GeoPointTrilinear{id=Pt,in={A,B,C},trilinear={1,2,3}}
\GeoToBarycentric{point=Pb,triangle={A,B,C},out={u,v,w}}
\noindent \GeoPrint{Ge}
\mbox{}
\end{document}
```

<a id="geonagelpoint"></a>

<a id="cmd-geonagelpoint"></a>
##### `\GeoNagelPoint`

**Cú pháp**

```latex
\GeoNagelPoint{id=<N>, in=<T>}
```

**Mô tả.** Dựng điểm Nagel của tam giác, có tọa độ trọng tâm (s-a:s-b:s-c).

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/point; xem bảng khóa tương ứng. |

**Kết quả:** point: `x` `y`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoTriangle{id=T,points={A,B,C}}
\GeoGergonnePoint{id=Ge,in=T}
\GeoNagelPoint{id=Na,in=T}
\GeoSchifflerPoint{id=Sc,in=T}
\GeoPointBarycentric{id=Pb,in={A,B,C},barycentric={1,2,3}}
\GeoPointTrilinear{id=Pt,in={A,B,C},trilinear={1,2,3}}
\GeoToBarycentric{point=Pb,triangle={A,B,C},out={u,v,w}}
\noindent \GeoPrint{Ge}
\mbox{}
\end{document}
```

<a id="geoschifflerpoint"></a>

<a id="cmd-geoschifflerpoint"></a>
##### `\GeoSchifflerPoint`

**Cú pháp**

```latex
\GeoSchifflerPoint{id=<S>, in=<T>}
```

**Mô tả.** Dựng điểm Schiffler của tam giác, nơi đồng quy các đường Euler của ABC, IBC, ICA, IAB với I là tâm nội tiếp.

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/point; xem bảng khóa tương ứng. |

**Kết quả:** point: `x` `y`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoTriangle{id=T,points={A,B,C}}
\GeoGergonnePoint{id=Ge,in=T}
\GeoNagelPoint{id=Na,in=T}
\GeoSchifflerPoint{id=Sc,in=T}
\GeoPointBarycentric{id=Pb,in={A,B,C},barycentric={1,2,3}}
\GeoPointTrilinear{id=Pt,in={A,B,C},trilinear={1,2,3}}
\GeoToBarycentric{point=Pb,triangle={A,B,C},out={u,v,w}}
\noindent \GeoPrint{Ge}
\mbox{}
\end{document}
```

<a id="geopointbarycentric"></a>

<a id="cmd-geoorthopole"></a>
##### `\GeoOrthopole`

**Cú pháp**

```latex
\GeoOrthopole{id=<O>, in=<T>, line=<L>}
```

**Mô tả.** Dựng cực trực giao của một đường thẳng đối với tam giác bằng các hình chiếu của ba đỉnh và các đường vuông góc tương ứng.

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/point; xem bảng khóa tương ứng. |

**Kết quả:** point: `x` `y`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=P,pos={2,1.5}}
\GeoTriangle{id=T,points={A,B,C}}
\GeoTerquemCircle{id=Kt,in=T,point=P}
\GeoTerquemPoint{id=Qt,in=T,point=P}
\GeoTerquemPoints{id=Qs,in=T,point=P}
\GeoHaggeCircle{id=Kh,in=T,point=P}
\GeoExMixtilinearCircle{id=Ke,in=T}
\GeoLine{id=L,through={A,P}}
\GeoOrthopole{id=Op,in=T,line=L}
\noindent \GeoPrint{Op}
\mbox{}
\end{document}
```

<a id="theorems"></a>


#### 3.3. Đường tròn & Điểm Đặc biệt Olympiad

<a id="cmd-geoexmixtilinearcircle"></a>
##### `\GeoExMixtilinearCircle`

**Cú pháp**

```latex
\GeoExMixtilinearCircle{id=<K>, in=<T>, vertex=<A|B|C>}
```

**Mô tả.** Dựng đường tròn mixtilinear bàng tiếp tại đỉnh chọn của tam giác, tiếp xúc với hai đường cạnh và tiếp xúc ngoài đường tròn ngoại tiếp.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/solve; xem bảng khóa tương ứng. |

**Kết quả:** circle: `cx` `cy` `r`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=P,pos={2,1.5}}
\GeoTriangle{id=T,points={A,B,C}}
\GeoTerquemCircle{id=Kt,in=T,point=P}
\GeoTerquemPoint{id=Qt,in=T,point=P}
\GeoTerquemPoints{id=Qs,in=T,point=P}
\GeoHaggeCircle{id=Kh,in=T,point=P}
\GeoExMixtilinearCircle{id=Ke,in=T}
\GeoLine{id=L,through={A,P}}
\GeoOrthopole{id=Op,in=T,line=L}
\noindent \GeoPrint{Op}
\mbox{}
\end{document}
```

<a id="geohaggecircle"></a>

<a id="cmd-geohaggecircle"></a>
##### `\GeoHaggeCircle`

**Cú pháp**

```latex
\GeoHaggeCircle{id=<K>, in=<T>, point=<P>}
```

**Mô tả.** Dựng đường tròn Hagge của điểm P đối với tam giác. Các giao điểm thứ hai của AP, BP, CP với đường tròn ngoại tiếp được phản xạ qua các cạnh tương ứng.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/solve; xem bảng khóa tương ứng. |

**Kết quả:** circle: `cx` `cy` `r`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=P,pos={2,1.5}}
\GeoTriangle{id=T,points={A,B,C}}
\GeoTerquemCircle{id=Kt,in=T,point=P}
\GeoTerquemPoint{id=Qt,in=T,point=P}
\GeoTerquemPoints{id=Qs,in=T,point=P}
\GeoHaggeCircle{id=Kh,in=T,point=P}
\GeoExMixtilinearCircle{id=Ke,in=T}
\GeoLine{id=L,through={A,P}}
\GeoOrthopole{id=Op,in=T,line=L}
\noindent \GeoPrint{Op}
\mbox{}
\end{document}
```

<a id="geoterquemcircle"></a>

<a id="cmd-geoterquemcircle"></a>
##### `\GeoTerquemCircle`

**Cú pháp**

```latex
\GeoTerquemCircle{id=<K>, in=<T>, point=<P>}
```

**Mô tả.** Dựng đường tròn đi qua ba chân cevian của điểm P đối với tam giác.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/solve; xem bảng khóa tương ứng. |

**Kết quả:** circle: `cx` `cy` `r`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=P,pos={2,1.5}}
\GeoTriangle{id=T,points={A,B,C}}
\GeoTerquemCircle{id=Kt,in=T,point=P}
\GeoTerquemPoint{id=Qt,in=T,point=P}
\GeoTerquemPoints{id=Qs,in=T,point=P}
\GeoHaggeCircle{id=Kh,in=T,point=P}
\GeoExMixtilinearCircle{id=Ke,in=T}
\GeoLine{id=L,through={A,P}}
\GeoOrthopole{id=Op,in=T,line=L}
\noindent \GeoPrint{Op}
\mbox{}
\end{document}
```

<a id="geoterquempoint"></a>

<a id="cmd-geoterquempoint"></a>
##### `\GeoTerquemPoint`

**Cú pháp**

```latex
\GeoTerquemPoint{id=<Q>, in=<T>, point=<P>}
```

**Mô tả.** Dựng điểm Terquem từ các giao điểm thứ hai của đường tròn cevian với ba đường cạnh.

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/point; xem bảng khóa tương ứng. |

**Kết quả:** point: `x` `y`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=P,pos={2,1.5}}
\GeoTriangle{id=T,points={A,B,C}}
\GeoTerquemCircle{id=Kt,in=T,point=P}
\GeoTerquemPoint{id=Qt,in=T,point=P}
\GeoTerquemPoints{id=Qs,in=T,point=P}
\GeoHaggeCircle{id=Kh,in=T,point=P}
\GeoExMixtilinearCircle{id=Ke,in=T}
\GeoLine{id=L,through={A,P}}
\GeoOrthopole{id=Op,in=T,line=L}
\noindent \GeoPrint{Op}
\mbox{}
\end{document}
```

<a id="geoterquempoints"></a>

<a id="cmd-geoterquempoints"></a>
##### `\GeoTerquemPoints`

**Cú pháp**

```latex
\GeoTerquemPoints{id=<Q>, in=<T>, point=<P>}
```

**Mô tả.** Tên đồng nghĩa của GeoTerquemPoint; lệnh tạo một điểm, không phải một cặp điểm.

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/point; xem bảng khóa tương ứng. |

**Kết quả:** point: `x` `y`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\GeoTriangle{id=T,points={A,B,C}}
\GeoTerquemPoints{id=Q,in=T,point=P}
\GeoPrint{Q}
\mbox{}
\end{document}
```

<a id="geoorthopole"></a>


#### 3.4. Các Đường thẳng & Định lý Cổ điển

<a id="cmd-geolemoineaxis"></a>
##### `\GeoLemoineAxis`

**Cú pháp**

```latex
\GeoLemoineAxis{id=<L>, in=<T>}
```

**Mô tả.** Dựng trục Lemoine bằng các giao điểm của tiếp tuyến tại đỉnh với đường cạnh đối diện.

**Họ khóa:** [`fastgeo/line`](#keys-fastgeo-line). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/line; xem bảng khóa tương ứng. |

**Kết quả:** line: `a` `b` `c`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoTriangle{id=T,points={A,B,C}}
\GeoLemoineAxis{id=Lm,in=T}
\GeoDrozFarnyLine{id=Df,in=T,angle=30}
\GeoPoint{id=D,pos={1,1}}\GeoPoint{id=E,pos={5,1}}\GeoPoint{id=F,pos={1,4}}
\GeoTriangle{id=U,points={D,E,F}}
\GeoPoint{id=P,pos={5,4}}
\GeoSimsonLine{id=Sm,point=P,in=U}
\GeoSteinerLine{id=St,point=P,in=U}
\noindent \GeoPrint{Lm}
\mbox{}
\end{document}
```

<a id="geonewtonline"></a>

<a id="cmd-geonewtonline"></a>
##### `\GeoNewtonLine`

**Cú pháp**

```latex
\GeoNewtonLine{id=<L>, through={<A>,<B>,<C>,<D>}}
```

**Mô tả.** Dựng đường Newton–Gauss của tứ giác toàn phần qua trung điểm các đường chéo. Nhận bốn điểm hoặc bốn đường, không trộn hai loại đầu vào.

**Họ khóa:** [`fastgeo/line`](#keys-fastgeo-line). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/line; xem bảng khóa tương ứng. |

**Kết quả:** line: `a` `b` `c`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=a,pos={0,0}}\GeoPoint{id=b,pos={6,1}}\GeoPoint{id=c,pos={7,5}}\GeoPoint{id=d,pos={2,4}}
\GeoNewtonLine{id=N,through={a,b,c,d}}
\GeoPoint{id=p1,pos={4,0}}\GeoPoint{id=p2,pos={2.4,3.2}}\GeoPoint{id=p3,pos={0,4}}
\GeoPoint{id=p4,pos={-3.2,2.4}}\GeoPoint{id=p5,pos={-2.4,-3.2}}\GeoPoint{id=p6,pos={3.2,-2.4}}
\GeoPascalLine{id=Pa,through={p1,p2,p3,p4,p5,p6},intersections={X,Y,Z}}
\GeoPoint{id=q1,pos={1,1}}\GeoPoint{id=q2,pos={4,0}}\GeoPoint{id=q3,pos={2,3}}
\GeoPoint{id=r1,pos={2,2}}\GeoPoint{id=r2,pos={12,0}}\GeoPoint{id=r3,pos={1,1.5}}
\GeoTriangle{id=Q,points={q1,q2,q3}}\GeoTriangle{id=R,points={r1,r2,r3}}
\GeoDesarguesAxis{id=De,through={Q,R}}
\GeoPoint{id=o1,pos={0,0}}\GeoPoint{id=o2,pos={5,0}}\GeoPoint{id=o3,pos={2,4}}
\GeoCircle{id=K1,center=o1,r=1}\GeoCircle{id=K2,center=o2,r=2}\GeoCircle{id=K3,center=o3,r=3}
\GeoMongeLine{id=Mo,circles={K1,K2,K3}}
\noindent \GeoPrint{N}
\mbox{}
\end{document}
```

<a id="geodrozfarnyline"></a>

<a id="cmd-geodrozfarnyline"></a>
##### `\GeoDrozFarnyLine`

**Cú pháp**

```latex
\GeoDrozFarnyLine{id=<L>, in=<T>, angle=<deg>}
```

**Mô tả.** Dựng đường Droz–Farny từ hai đường vuông góc qua trực tâm. Hướng đường đầu được chọn bằng angle hoặc line.

**Họ khóa:** [`fastgeo/line`](#keys-fastgeo-line). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/line; xem bảng khóa tương ứng. |

**Kết quả:** line: `a` `b` `c`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoTriangle{id=T,points={A,B,C}}
\GeoLemoineAxis{id=Lm,in=T}
\GeoDrozFarnyLine{id=Df,in=T,angle=30}
\GeoPoint{id=D,pos={1,1}}\GeoPoint{id=E,pos={5,1}}\GeoPoint{id=F,pos={1,4}}
\GeoTriangle{id=U,points={D,E,F}}
\GeoPoint{id=P,pos={5,4}}
\GeoSimsonLine{id=Sm,point=P,in=U}
\GeoSteinerLine{id=St,point=P,in=U}
\noindent \GeoPrint{Lm}
\mbox{}
\end{document}
```

<a id="geomiquelpoint"></a>

<a id="cmd-geomiquelpoint"></a>
##### `\GeoMiquelPoint`

**Cú pháp**

```latex
\GeoMiquelPoint{id=<M>, of={<L1>,<L2>,<L3>,<L4>}}
```

**Mô tả.** Dựng điểm Miquel của bốn đường thẳng ở vị trí tổng quát, là điểm chung của các đường tròn ngoại tiếp tam giác tạo bởi chúng.

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/point; xem bảng khóa tương ứng. |

**Kết quả:** point: `x` `y`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=p1,pos={0,0}}\GeoPoint{id=q1,pos={4,1}}\GeoPoint{id=p2,pos={0,3}}\GeoPoint{id=q2,pos={5,0}}
\GeoPoint{id=p3,pos={1,-2}}\GeoPoint{id=q3,pos={2,5}}\GeoPoint{id=p4,pos={-3,1}}\GeoPoint{id=q4,pos={3,4}}
\GeoLine{id=L1,through={p1,q1}}\GeoLine{id=L2,through={p2,q2}}\GeoLine{id=L3,through={p3,q3}}\GeoLine{id=L4,through={p4,q4}}
\GeoMiquelPoint{id=Mq,of={L1,L2,L3,L4}}
\noindent \GeoPrint{Mq}
\mbox{}
\end{document}
```

<a id="geodesarguesaxis"></a>

<a id="cmd-geodesarguesaxis"></a>
##### `\GeoDesarguesAxis`

**Cú pháp**

```latex
\GeoDesarguesAxis{id=<L>, through={<T1>,<T2>}}
```

**Mô tả.** Dựng trục Desargues của hai tam giác phối cảnh, chứa các giao điểm của những cặp cạnh tương ứng.

**Họ khóa:** [`fastgeo/line`](#keys-fastgeo-line). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/line; xem bảng khóa tương ứng. |

**Kết quả:** line: `a` `b` `c`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=a,pos={0,0}}\GeoPoint{id=b,pos={6,1}}\GeoPoint{id=c,pos={7,5}}\GeoPoint{id=d,pos={2,4}}
\GeoNewtonLine{id=N,through={a,b,c,d}}
\GeoPoint{id=p1,pos={4,0}}\GeoPoint{id=p2,pos={2.4,3.2}}\GeoPoint{id=p3,pos={0,4}}
\GeoPoint{id=p4,pos={-3.2,2.4}}\GeoPoint{id=p5,pos={-2.4,-3.2}}\GeoPoint{id=p6,pos={3.2,-2.4}}
\GeoPascalLine{id=Pa,through={p1,p2,p3,p4,p5,p6},intersections={X,Y,Z}}
\GeoPoint{id=q1,pos={1,1}}\GeoPoint{id=q2,pos={4,0}}\GeoPoint{id=q3,pos={2,3}}
\GeoPoint{id=r1,pos={2,2}}\GeoPoint{id=r2,pos={12,0}}\GeoPoint{id=r3,pos={1,1.5}}
\GeoTriangle{id=Q,points={q1,q2,q3}}\GeoTriangle{id=R,points={r1,r2,r3}}
\GeoDesarguesAxis{id=De,through={Q,R}}
\GeoPoint{id=o1,pos={0,0}}\GeoPoint{id=o2,pos={5,0}}\GeoPoint{id=o3,pos={2,4}}
\GeoCircle{id=K1,center=o1,r=1}\GeoCircle{id=K2,center=o2,r=2}\GeoCircle{id=K3,center=o3,r=3}
\GeoMongeLine{id=Mo,circles={K1,K2,K3}}
\noindent \GeoPrint{N}
\mbox{}
\end{document}
```

<a id="geopascalline"></a>

<a id="cmd-geopascalline"></a>
##### `\GeoPascalLine`

**Cú pháp**

```latex
\GeoPascalLine{id=<L>, through={<P1>,...,<P6>}, intersections={<X>,<Y>,<Z>}}
```

**Mô tả.** Dựng đường Pascal của sáu điểm trên conic theo thứ tự lục giác. intersections đặt tên ba giao điểm cạnh đối được dùng để dựng đường.

**Họ khóa:** [`fastgeo/line`](#keys-fastgeo-line). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/line; xem bảng khóa tương ứng. |

**Kết quả:** line, and the three points.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=a,pos={0,0}}\GeoPoint{id=b,pos={6,1}}\GeoPoint{id=c,pos={7,5}}\GeoPoint{id=d,pos={2,4}}
\GeoNewtonLine{id=N,through={a,b,c,d}}
\GeoPoint{id=p1,pos={4,0}}\GeoPoint{id=p2,pos={2.4,3.2}}\GeoPoint{id=p3,pos={0,4}}
\GeoPoint{id=p4,pos={-3.2,2.4}}\GeoPoint{id=p5,pos={-2.4,-3.2}}\GeoPoint{id=p6,pos={3.2,-2.4}}
\GeoPascalLine{id=Pa,through={p1,p2,p3,p4,p5,p6},intersections={X,Y,Z}}
\GeoPoint{id=q1,pos={1,1}}\GeoPoint{id=q2,pos={4,0}}\GeoPoint{id=q3,pos={2,3}}
\GeoPoint{id=r1,pos={2,2}}\GeoPoint{id=r2,pos={12,0}}\GeoPoint{id=r3,pos={1,1.5}}
\GeoTriangle{id=Q,points={q1,q2,q3}}\GeoTriangle{id=R,points={r1,r2,r3}}
\GeoDesarguesAxis{id=De,through={Q,R}}
\GeoPoint{id=o1,pos={0,0}}\GeoPoint{id=o2,pos={5,0}}\GeoPoint{id=o3,pos={2,4}}
\GeoCircle{id=K1,center=o1,r=1}\GeoCircle{id=K2,center=o2,r=2}\GeoCircle{id=K3,center=o3,r=3}
\GeoMongeLine{id=Mo,circles={K1,K2,K3}}
\noindent \GeoPrint{N}
\mbox{}
\end{document}
```

<a id="geopappusline"></a>

<a id="cmd-geopappusline"></a>
##### `\GeoPappusLine`

**Cú pháp**

```latex
\GeoPappusLine[<keys>]{A1,A2,A3 ; B1,B2,B3}
\GeoPappusLine{id=<L>, through={<six points>}}
```

**Mô tả.** Dựng đường Pappus của hai bộ ba điểm thẳng hàng. Dạng phân cách bằng dấu chấm phẩy tự sắp các điểm vào thứ tự lục giác phù hợp.

**Họ khóa:** [`fastgeo/line`](#keys-fastgeo-line). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value | Tùy chọn; mặc định rỗng. |
| 2 | keys | Danh sách key–value | Khóa trong họ fastgeo/line; xem bảng khóa tương ứng. |

**Kết quả:** line.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A1,pos={0,0}}
\GeoPoint{id=A2,pos={2,0}}
\GeoPoint{id=A3,pos={5,0}}
\GeoPoint{id=B1,pos={1,2}}
\GeoPoint{id=B2,pos={4,2}}
\GeoPoint{id=B3,pos={8,2}}
\GeoPappusLine[id=L]{A1,A2,A3;B1,B2,B3}
\GeoPrint{L}
\mbox{}
\end{document}
```

<a id="geosimsonline"></a>

<a id="cmd-geosimsonline"></a>
##### `\GeoSimsonLine`

**Cú pháp**

```latex
\GeoSimsonLine{id=<L>, point=<P>, in=<T>}
```

**Mô tả.** Dựng đường qua các chân chiếu của P lên ba đường cạnh tam giác. Ba chân chiếu thẳng hàng khi P nằm trên đường tròn ngoại tiếp.

**Họ khóa:** [`fastgeo/line`](#keys-fastgeo-line). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/line; xem bảng khóa tương ứng. |

**Kết quả:** line: `a` `b` `c`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoTriangle{id=T,points={A,B,C}}
\GeoLemoineAxis{id=Lm,in=T}
\GeoDrozFarnyLine{id=Df,in=T,angle=30}
\GeoPoint{id=D,pos={1,1}}\GeoPoint{id=E,pos={5,1}}\GeoPoint{id=F,pos={1,4}}
\GeoTriangle{id=U,points={D,E,F}}
\GeoPoint{id=P,pos={5,4}}
\GeoSimsonLine{id=Sm,point=P,in=U}
\GeoSteinerLine{id=St,point=P,in=U}
\noindent \GeoPrint{Lm}
\mbox{}
\end{document}
```

<a id="geosteinerline"></a>

<a id="cmd-geosteinerline"></a>
##### `\GeoSteinerLine`

**Cú pháp**

```latex
\GeoSteinerLine{id=<L>, point=<P>, in=<T>}
```

**Mô tả.** Dựng đường qua các ảnh phản xạ của P trên ba đường cạnh khi P thuộc đường tròn ngoại tiếp. Đường đi qua trực tâm và song song với đường Simson.

**Họ khóa:** [`fastgeo/line`](#keys-fastgeo-line). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/line; xem bảng khóa tương ứng. |

**Kết quả:** line: `a` `b` `c`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoTriangle{id=T,points={A,B,C}}
\GeoLemoineAxis{id=Lm,in=T}
\GeoDrozFarnyLine{id=Df,in=T,angle=30}
\GeoPoint{id=D,pos={1,1}}\GeoPoint{id=E,pos={5,1}}\GeoPoint{id=F,pos={1,4}}
\GeoTriangle{id=U,points={D,E,F}}
\GeoPoint{id=P,pos={5,4}}
\GeoSimsonLine{id=Sm,point=P,in=U}
\GeoSteinerLine{id=St,point=P,in=U}
\noindent \GeoPrint{Lm}
\mbox{}
\end{document}
```

<a id="geomongeline"></a>

<a id="cmd-geomongeline"></a>
##### `\GeoMongeLine`

**Cú pháp**

```latex
\GeoMongeLine{id=<L>, circles={<K1>,<K2>,<K3>}}
```

**Mô tả.** Dựng đường Monge qua ba tâm vị tự ngoài của ba cặp đường tròn.

**Họ khóa:** [`fastgeo/line`](#keys-fastgeo-line). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/line; xem bảng khóa tương ứng. |

**Kết quả:** line: `a` `b` `c`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=a,pos={0,0}}\GeoPoint{id=b,pos={6,1}}\GeoPoint{id=c,pos={7,5}}\GeoPoint{id=d,pos={2,4}}
\GeoNewtonLine{id=N,through={a,b,c,d}}
\GeoPoint{id=p1,pos={4,0}}\GeoPoint{id=p2,pos={2.4,3.2}}\GeoPoint{id=p3,pos={0,4}}
\GeoPoint{id=p4,pos={-3.2,2.4}}\GeoPoint{id=p5,pos={-2.4,-3.2}}\GeoPoint{id=p6,pos={3.2,-2.4}}
\GeoPascalLine{id=Pa,through={p1,p2,p3,p4,p5,p6},intersections={X,Y,Z}}
\GeoPoint{id=q1,pos={1,1}}\GeoPoint{id=q2,pos={4,0}}\GeoPoint{id=q3,pos={2,3}}
\GeoPoint{id=r1,pos={2,2}}\GeoPoint{id=r2,pos={12,0}}\GeoPoint{id=r3,pos={1,1.5}}
\GeoTriangle{id=Q,points={q1,q2,q3}}\GeoTriangle{id=R,points={r1,r2,r3}}
\GeoDesarguesAxis{id=De,through={Q,R}}
\GeoPoint{id=o1,pos={0,0}}\GeoPoint{id=o2,pos={5,0}}\GeoPoint{id=o3,pos={2,4}}
\GeoCircle{id=K1,center=o1,r=1}\GeoCircle{id=K2,center=o2,r=2}\GeoCircle{id=K3,center=o3,r=3}
\GeoMongeLine{id=Mo,circles={K1,K2,K3}}
\noindent \GeoPrint{N}
\mbox{}
\end{document}
```

---

<a id="group-4"></a>
### 4.4. Phép Biến hình, Cực – Đối cực & Tỉ số Điều hòa

#### 4.1. Biến hình Affine & Nghịch đảo (điểm, đường thẳng, đường tròn)

<a id="cmd-geotranslation"></a>
##### `\GeoTranslation`

**Cú pháp**

```latex
\GeoTranslation{id=<P'>, point=<P>, vector={<dx>,<dy>}}
\GeoTranslation{id=<L'>, line=<L>, vector={<dx>,<dy>}}
\GeoTranslation{id=<K'>, circle=<K>, vector={<dx>,<dy>}}
```

**Mô tả.** Tạo ảnh của điểm qua phép tịnh tiến theo vector cho trước.

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Đối tượng là đường thẳng hoặc đường tròn (từ 2.3).** Ngoài `point=`, đối tượng được chuyển có thể là đường thẳng phẳng (`line=`), đường tròn phẳng (`circle=`) hoặc `object=<id>` (điểm, đường thẳng hay đường tròn, tự nhận dạng); với đường và đường tròn khóa `id=` là bắt buộc. Ảnh của đường thẳng đi qua ảnh của hai điểm của nó; ảnh của đường tròn có tâm là ảnh của tâm. Bán kính đường tròn giữ nguyên. Đối tượng trong không gian cho một cảnh báo và không có ảnh. Ảnh của điểm không đổi so với trước.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/point; xem bảng khóa tương ứng. |

**Kết quả:** point, line hoặc circle.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=D,pos={5,4}}\GeoPoint{id=P,pos={2,1}}
\GeoLine{id=L,through={A,B}}\GeoLine{id=M,through={C,D}}
\GeoTranslation{id=Tr,point=P,vector={1,2}}          
\GeoHomothety{id=Hm,center=A,point=P,ratio=3}        
\GeoPointReflection{id=Rl,point=P,across=M}          
\GeoPointReflect{id=Rm, point=P, across=M}                           
\GeoGlideReflection{id=Gl,point=P,across=L,vector={3,0}}   
\GeoSpiralCenter{id=Sp,segment1={A,B},segment2={C,D}}      
\GeoSimilarityCenter{id=Si,segment1={A,B},segment2={C,D}}  
\GeoPoint{id=O1,pos={0,0}}\GeoPoint{id=O2,pos={6,2}}
\GeoCircle{id=K1,center=O1,radius=2}\GeoCircle{id=K2,center=O2,radius=1}
\GeoHomothetyCenter{id=Hx,of={K1,K2}}                
\GeoHomotheticCenter{id=Hi,of={K1,K2},branch=internal}     
\GeoInversion{id=Iv,point=P,circle=K1}           
\noindent \GeoPrint{Sp}
\mbox{}
\end{document}
```

**Mô tả.** Quay điểm (2D hoặc 3D quanh `axis=`), đường thẳng phẳng hoặc đường tròn phẳng một góc `angle` (độ, ngược chiều kim đồng hồ) quanh `center` (gốc tọa độ nếu bỏ khóa này). Lệnh mới ở 2.3; hỗ trợ đầy đủ quay điểm 3D với `axis=<P|L>` (chuyển tiếp thẳng sang `\GeoPoint{type=rotation}`), còn `line=` và `circle=` chỉ hỗ trợ đối tượng phẳng (2D).

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | `id`; một trong `point`, `line`, `circle`, `object`; `center` (ID điểm, tùy chọn); `angle` (độ). |

**Kết quả:** point, line hoặc circle.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=O,pos={0,0}}\GeoPoint{id=P,pos={1,1}}\GeoPoint{id=Q,pos={4,2}}\GeoPoint{id=C,pos={2,3}}
\GeoLine{id=L,through={P,Q}}\GeoCircle{id=K,center=C,radius=1.5}
\GeoRotation{id=P2,point=Q,center=O,angle=90}   % (-2, 4)
\GeoRotation{id=K2,circle=K,center=O,angle=90}  % tâm (-3, 2), bán kính 1.5
\GeoRotation{id=L2,line=L,center=O,angle=90}
\noindent \GeoPrint{P2.x}, \GeoPrint{P2.y}; \GeoPrint{K2.cx}, \GeoPrint{K2.cy}; \GeoPrint{K2.r}
\end{document}
```

<a id="geohomothety"></a>

<a id="cmd-georeflection"></a>
##### `\GeoReflection`

**Cú pháp**

```latex
\GeoReflection{id=<P'>, point=<P>, across=<L|O|Pl>}
\GeoReflection{id=<P'>, point=<P>, center=<O>}
\GeoReflection{id=<L'>, line=<L>, across=<M|O>}
\GeoReflection{id=<K'>, circle=<K>, across=<M|O>}
\GeoReflection{id=<X'>, object=<id>, across=<M|O>}
```

**Mô tả.** Tên đồng nghĩa **100%** của `\GeoPointReflection`, thêm ở 2.3 vì vật đối xứng không nhất thiết là điểm. Hỗ trợ đầy đủ cả **đối xứng trục** (`across=<L>`), **đối xứng tâm** (`across=<O>` hoặc `center=<O>`), và **đối xứng mặt phẳng 3D** (cho điểm, `across=<Pl>`), áp dụng cho `point`, `line`, `circle` và `object`.

> [!NOTE]
> **Phân biệt nhanh — Bộ ba lệnh đối xứng:** `\GeoReflection` $\equiv$ `\GeoPointReflection` (cùng nhận `point`, `line`, `circle`, `object`). Riêng `\GeoPointReflect` (không có `-ion`, thuộc nhóm dựng hình nhanh) chỉ dành cho **điểm** và hỗ trợ thêm cú pháp vị trí `{P'}{P}{L}`.

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Như `\GeoPointReflection`. |

**Kết quả:** point, line hoặc circle.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=O,pos={0,0}}\GeoPoint{id=P,pos={1,1}}\GeoPoint{id=C,pos={2,3}}
\GeoLine{id=M,through={O,P}}\GeoCircle{id=K,center=C,radius=1.5}
\GeoReflection{id=K2,circle=K,across=M}   % tâm (3, 2)
\noindent \GeoPrint{K2.cx}, \GeoPrint{K2.cy}
\end{document}
```

<a id="geopointreflect"></a>

<a id="cmd-geopointreflection"></a>
##### `\GeoPointReflection`

**Cú pháp**

```latex
\GeoPointReflection{id=<P'>, point=<P>, across=<L>}
\GeoPointReflection{id=<L'>, line=<L>, across=<M>}
\GeoPointReflection{id=<K'>, circle=<K>, across=<M>}
```

**Mô tả.** Tạo ảnh đối xứng của điểm qua một điểm, một đường 2D/3D hoặc một mặt phẳng.

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Đối tượng là đường thẳng hoặc đường tròn (từ 2.3).** Ngoài `point=`, đối tượng được chuyển có thể là đường thẳng phẳng (`line=`), đường tròn phẳng (`circle=`) hoặc `object=<id>` (điểm, đường thẳng hay đường tròn, tự nhận dạng); với đường và đường tròn khóa `id=` là bắt buộc. Ảnh của đường thẳng đi qua ảnh của hai điểm của nó; ảnh của đường tròn có tâm là ảnh của tâm. `across` là điểm hoặc đường thẳng; bán kính giữ nguyên. Từ 2.3 lệnh còn có tên `\GeoReflection`. Đối tượng trong không gian cho một cảnh báo và không có ảnh. Ảnh của điểm không đổi so với trước.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/point; xem bảng khóa tương ứng. |

**Kết quả:** point.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\GeoCircle{id=K,center=A,radius=2}
\GeoLine{id=L,through={B,C}}
\GeoPointReflection{id=Q,point=P,across=L}
\GeoPrint{Q}
\mbox{}
\end{document}
```

<a id="georotation"></a>

<a id="cmd-georotation"></a>
##### `\GeoRotation`

**Cú pháp**

```latex
\GeoRotation{id=<P'>, point=<P>,  center=<O>, angle=<deg>}
\GeoRotation{id=<L'>, line=<L>,   center=<O>, angle=<deg>}
\GeoRotation{id=<K'>, circle=<K>, center=<O>, angle=<deg>}
\GeoRotation{id=<X'>, object=<X>, center=<O>, angle=<deg>}
```

**Mô tả.** Quay đối tượng quanh tâm `center` một góc `angle` (tính bằng độ, ngược chiều kim đồng hồ) trong mặt phẳng 2D. Hỗ trợ điểm (`point=`), đường thẳng 2D (`line=`), đường tròn phẳng (`circle=`) hoặc tự nhận dạng kiểu qua `object=`. Với đường thẳng và đường tròn, khóa `id=` là bắt buộc; đối tượng 3D cho cảnh báo và không tạo ảnh.

**Họ khóa:** [`fastgeo/xf`](#keys-fastgeo-xf) + [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ `fastgeo/xf` và `fastgeo/point`: `id`, `point`/`line`/`circle`/`object`, `center`, `angle` (độ). |

**Kết quả:** `point`, `line2d` hoặc `circle`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=O,pos={0,0}}\GeoPoint{id=A,pos={3,0}}
\GeoRotation{id=B,point=A,center=O,angle=60}
\noindent $B = \GeoPrint{B}$
\end{document}
```

<a id="cmd-geohomothety"></a>
##### `\GeoHomothety`

**Cú pháp**

```latex
\GeoHomothety{id=<P'>, center=<O>, point=<P>, ratio=<k>}
\GeoHomothety{id=<L'>, center=<O>, line=<L>, ratio=<k>}
\GeoHomothety{id=<K'>, center=<O>, circle=<K>, ratio=<k>}
```

**Mô tả.** Tạo ảnh P' = O + k(P-O) qua phép vị tự tâm O, tỉ số k.

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Đối tượng là đường thẳng hoặc đường tròn (từ 2.3).** Ngoài `point=`, đối tượng được chuyển có thể là đường thẳng phẳng (`line=`), đường tròn phẳng (`circle=`) hoặc `object=<id>` (điểm, đường thẳng hay đường tròn, tự nhận dạng); với đường và đường tròn khóa `id=` là bắt buộc. Ảnh của đường thẳng đi qua ảnh của hai điểm của nó; ảnh của đường tròn có tâm là ảnh của tâm. Bán kính đường tròn nhân với |k|. Đối tượng trong không gian cho một cảnh báo và không có ảnh. Ảnh của điểm không đổi so với trước.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/point; xem bảng khóa tương ứng. |

**Kết quả:** point, line hoặc circle.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=D,pos={5,4}}\GeoPoint{id=P,pos={2,1}}
\GeoLine{id=L,through={A,B}}\GeoLine{id=M,through={C,D}}
\GeoTranslation{id=Tr,point=P,vector={1,2}}          
\GeoHomothety{id=Hm,center=A,point=P,ratio=3}        
\GeoPointReflection{id=Rl,point=P,across=M}          
\GeoPointReflect{id=Rm, point=P, across=M}                           
\GeoGlideReflection{id=Gl,point=P,across=L,vector={3,0}}   
\GeoSpiralCenter{id=Sp,segment1={A,B},segment2={C,D}}      
\GeoSimilarityCenter{id=Si,segment1={A,B},segment2={C,D}}  
\GeoPoint{id=O1,pos={0,0}}\GeoPoint{id=O2,pos={6,2}}
\GeoCircle{id=K1,center=O1,radius=2}\GeoCircle{id=K2,center=O2,radius=1}
\GeoHomothetyCenter{id=Hx,of={K1,K2}}                
\GeoHomotheticCenter{id=Hi,of={K1,K2},branch=internal}     
\GeoInversion{id=Iv,point=P,circle=K1}           
\noindent \GeoPrint{Sp}
\mbox{}
\end{document}
```

<a id="geoglidereflection"></a>

<a id="cmd-geoglidereflection"></a>
##### `\GeoGlideReflection`

**Cú pháp**

```latex
\GeoGlideReflection{id=<P'>, point=<P>,  across=<Axis>, vector={<vx>,<vy>}}
\GeoGlideReflection{id=<L'>, line=<L>,   across=<Axis>, vector={<vx>,<vy>}}
\GeoGlideReflection{id=<K'>, circle=<K>, across=<Axis>, vector={<vx>,<vy>}}
\GeoGlideReflection{id=<X'>, object=<X>, across=<Axis>, vector={<vx>,<vy>}}
```

**Mô tả.** Phản xạ đối tượng qua đường rồi tịnh tiến theo thành phần vector song song với đường đó.

> [!WARNING]
> **Không dùng `line=` làm trục phản xạ!** Luôn dùng `across=<Axis>` hoặc `axis=<Axis>` để chỉ định trục phản xạ; khóa `line=` dùng để chỉ định **đối tượng đường thẳng cần biến hình**. (Truyền đồng thời `point=` và `line=` chỉ còn chạy ở chế độ tương thích cũ kèm cảnh báo deprecation.)

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Đối tượng là đường thẳng hoặc đường tròn (từ 2.3).** Ngoài `point=`, đối tượng được chuyển có thể là đường thẳng phẳng (`line=`), đường tròn phẳng (`circle=`) hoặc `object=<id>` (điểm, đường thẳng hay đường tròn, tự nhận dạng); với đường và đường tròn khóa `id=` là bắt buộc. Ảnh của đường thẳng đi qua ảnh của hai điểm của nó; ảnh của đường tròn có tâm là ảnh của tâm. Bán kính giữ nguyên. Đối tượng trong không gian cho một cảnh báo và không có ảnh. Ảnh của điểm không đổi so với trước.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/point; xem bảng khóa tương ứng. |

**Kết quả:** point, line hoặc circle.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=D,pos={5,4}}\GeoPoint{id=P,pos={2,1}}
\GeoLine{id=L,through={A,B}}\GeoLine{id=M,through={C,D}}
\GeoTranslation{id=Tr,point=P,vector={1,2}}          
\GeoHomothety{id=Hm,center=A,point=P,ratio=3}        
\GeoPointReflection{id=Rl,point=P,across=M}          
\GeoPointReflect{id=Rm, point=P, across=M}                           
\GeoGlideReflection{id=Gl,point=P,across=L,vector={3,0}}   
\GeoSpiralCenter{id=Sp,segment1={A,B},segment2={C,D}}      
\GeoSimilarityCenter{id=Si,segment1={A,B},segment2={C,D}}  
\GeoPoint{id=O1,pos={0,0}}\GeoPoint{id=O2,pos={6,2}}
\GeoCircle{id=K1,center=O1,radius=2}\GeoCircle{id=K2,center=O2,radius=1}
\GeoHomothetyCenter{id=Hx,of={K1,K2}}                
\GeoHomotheticCenter{id=Hi,of={K1,K2},branch=internal}     
\GeoInversion{id=Iv,point=P,circle=K1}           
\noindent \GeoPrint{Sp}
\mbox{}
\end{document}
```

<a id="geoinversion"></a>

<a id="cmd-geoinversion"></a>
##### `\GeoInversion`

**Cú pháp**

```latex
\GeoInversion{id=<P'>, point=<P>,  circle=<K_inv>}
\GeoInversion{id=<X'>, line=<L>,   circle=<K_inv>}
\GeoInversion{id=<X'>, object=<X>, circle=<K_inv>}
```

**Mô tả.** Tạo ảnh nghịch đảo của điểm qua đường tròn; tích khoảng cách tới tâm của điểm và ảnh bằng bình phương bán kính.

`result=` và `point-out=` là các tên khác của `id=`. Từ 2.3 nghịch đảo được cả đường thẳng và đường tròn (xem bên dưới).

**Họ khóa:** [`fastgeo/solve`](#keys-fastgeo-solve). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Đường thẳng và đường tròn (từ 2.3).** `circle=` là đường tròn nghịch đảo, nên đường tròn cần nghịch đảo được viết là `object=<id>` (còn đường thẳng là `line=`, điểm có thể dùng `point=` hoặc `object=`); `id=` là bắt buộc. Đường thẳng không qua tâm $O$ cho đường tròn đi qua $O$; đường thẳng qua $O$ cho chính nó; đường tròn đi qua $O$ cho đường thẳng vuông góc với đường nối tâm; đường tròn khác cho đường tròn. Đường tròn phẳng của phép nghịch đảo là bắt buộc cho `line=`/`object=circle`.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/solve; xem bảng khóa tương ứng. |

**Kết quả:** point, line hoặc circle.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=D,pos={5,4}}\GeoPoint{id=P,pos={2,1}}
\GeoLine{id=L,through={A,B}}\GeoLine{id=M,through={C,D}}
\GeoTranslation{id=Tr,point=P,vector={1,2}}          
\GeoHomothety{id=Hm,center=A,point=P,ratio=3}        
\GeoPointReflection{id=Rl,point=P,across=M}          
\GeoPointReflect{id=Rm, point=P, across=M}                           
\GeoGlideReflection{id=Gl,point=P,across=L,vector={3,0}}   
\GeoSpiralCenter{id=Sp,segment1={A,B},segment2={C,D}}      
\GeoSimilarityCenter{id=Si,segment1={A,B},segment2={C,D}}  
\GeoPoint{id=O1,pos={0,0}}\GeoPoint{id=O2,pos={6,2}}
\GeoCircle{id=K1,center=O1,radius=2}\GeoCircle{id=K2,center=O2,radius=1}
\GeoHomothetyCenter{id=Hx,of={K1,K2}}                
\GeoHomotheticCenter{id=Hi,of={K1,K2},branch=internal}     
\GeoInversion{id=Iv,point=P,circle=K1}           
\noindent \GeoPrint{Sp}
\mbox{}
\end{document}
```

#### 4.2. Tâm Vị tự, Tâm Đồng dạng & Chia đoạn

<a id="geospiralcenter"></a>

<a id="cmd-geospiralcenter"></a>
##### `\GeoSpiralCenter`

**Cú pháp**

```latex
\GeoSpiralCenter{id=<S>, segment1={<A>,<B>}, segment2={<C>,<D>}}
```

**Mô tả.** Dựng tâm đồng dạng thuận ánh xạ đầu mút của đoạn thứ nhất sang đầu mút tương ứng của đoạn thứ hai.

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/point; xem bảng khóa tương ứng. |

**Kết quả:** point, line hoặc circle.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=D,pos={5,4}}\GeoPoint{id=P,pos={2,1}}
\GeoLine{id=L,through={A,B}}\GeoLine{id=M,through={C,D}}
\GeoTranslation{id=Tr,point=P,vector={1,2}}          
\GeoHomothety{id=Hm,center=A,point=P,ratio=3}        
\GeoPointReflection{id=Rl,point=P,across=M}          
\GeoPointReflect{id=Rm, point=P, across=M}                           
\GeoGlideReflection{id=Gl,point=P,across=L,vector={3,0}}   
\GeoSpiralCenter{id=Sp,segment1={A,B},segment2={C,D}}      
\GeoSimilarityCenter{id=Si,segment1={A,B},segment2={C,D}}  
\GeoPoint{id=O1,pos={0,0}}\GeoPoint{id=O2,pos={6,2}}
\GeoCircle{id=K1,center=O1,radius=2}\GeoCircle{id=K2,center=O2,radius=1}
\GeoHomothetyCenter{id=Hx,of={K1,K2}}                
\GeoHomotheticCenter{id=Hi,of={K1,K2},branch=internal}     
\GeoInversion{id=Iv,point=P,circle=K1}           
\noindent \GeoPrint{Sp}
\mbox{}
\end{document}
```

<a id="geosimilaritycenter"></a>

<a id="cmd-geosimilaritycenter"></a>
##### `\GeoSimilarityCenter`

**Cú pháp**

```latex
\GeoSimilarityCenter{id=<S>, segment1={<A>,<B>}, segment2={<C>,<D>}}
```

**Mô tả.** Tên đồng nghĩa của GeoSpiralCenter.

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/point; xem bảng khóa tương ứng. |

**Kết quả:** point, line hoặc circle.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=D,pos={5,4}}\GeoPoint{id=P,pos={2,1}}
\GeoLine{id=L,through={A,B}}\GeoLine{id=M,through={C,D}}
\GeoTranslation{id=Tr,point=P,vector={1,2}}          
\GeoHomothety{id=Hm,center=A,point=P,ratio=3}        
\GeoPointReflection{id=Rl,point=P,across=M}          
\GeoPointReflect{id=Rm, point=P, across=M}                           
\GeoGlideReflection{id=Gl,point=P,across=L,vector={3,0}}   
\GeoSpiralCenter{id=Sp,segment1={A,B},segment2={C,D}}      
\GeoSimilarityCenter{id=Si,segment1={A,B},segment2={C,D}}  
\GeoPoint{id=O1,pos={0,0}}\GeoPoint{id=O2,pos={6,2}}
\GeoCircle{id=K1,center=O1,radius=2}\GeoCircle{id=K2,center=O2,radius=1}
\GeoHomothetyCenter{id=Hx,of={K1,K2}}                
\GeoHomotheticCenter{id=Hi,of={K1,K2},branch=internal}     
\GeoInversion{id=Iv,point=P,circle=K1}           
\noindent \GeoPrint{Sp}
\mbox{}
\end{document}
```

<a id="geohomothetycenter"></a>

<a id="cmd-geohomothetycenter"></a>
##### `\GeoHomothetyCenter`

**Cú pháp**

```latex
\GeoHomothetyCenter{id=<H>, of={<K1>,<K2>}, branch=external|internal}
```

**Mô tả.** Dựng tâm vị tự ngoài hoặc trong của hai đường tròn theo branch=external hoặc internal.

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/point; xem bảng khóa tương ứng. |

**Kết quả:** point, line hoặc circle.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=D,pos={5,4}}\GeoPoint{id=P,pos={2,1}}
\GeoLine{id=L,through={A,B}}\GeoLine{id=M,through={C,D}}
\GeoTranslation{id=Tr,point=P,vector={1,2}}          
\GeoHomothety{id=Hm,center=A,point=P,ratio=3}        
\GeoPointReflection{id=Rl,point=P,across=M}          
\GeoPointReflect{id=Rm, point=P, across=M}                           
\GeoGlideReflection{id=Gl,point=P,across=L,vector={3,0}}   
\GeoSpiralCenter{id=Sp,segment1={A,B},segment2={C,D}}      
\GeoSimilarityCenter{id=Si,segment1={A,B},segment2={C,D}}  
\GeoPoint{id=O1,pos={0,0}}\GeoPoint{id=O2,pos={6,2}}
\GeoCircle{id=K1,center=O1,radius=2}\GeoCircle{id=K2,center=O2,radius=1}
\GeoHomothetyCenter{id=Hx,of={K1,K2}}                
\GeoHomotheticCenter{id=Hi,of={K1,K2},branch=internal}     
\GeoInversion{id=Iv,point=P,circle=K1}           
\noindent \GeoPrint{Sp}
\mbox{}
\end{document}
```

<a id="cmd-geospiral"></a>
##### `\GeoSpiral`

**Cú pháp**

```latex
\GeoSpiral{id=<P'>, point=<P>,  center=<O>, angle=<deg>, ratio=<k>}
\GeoSpiral{id=<L'>, line=<L>,   center=<O>, angle=<deg>, ratio=<k>}
\GeoSpiral{id=<K'>, circle=<K>, center=<O>, angle=<deg>, ratio=<k>}
\GeoSpiral{id=<X'>, object=<X>, center=<O>, angle=<deg>, ratio=<k>}
```

**Mô tả.** Thực hiện phép vị tự quay (spiral similarity) tâm `center`, góc quay `angle` (độ, ngược chiều kim đồng hồ) và tỉ số vị tự `ratio` trong mặt phẳng 2D. Với đường tròn, bán kính mới bằng $|k| \cdot r$ (phát cảnh báo `degenerate` nếu $k = 0$).

**Họ khóa:** [`fastgeo/xf`](#keys-fastgeo-xf) + [`fastgeo/point`](#keys-fastgeo-point).

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | `id`; một trong `point`, `line`, `circle`, `object`; `center` (ID điểm); `angle` (độ); `ratio` (tỉ số). |

**Kết quả:** point, line hoặc circle.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=O,pos={0,0}}\GeoPoint{id=A,pos={1,0}}\GeoPoint{id=C,pos={2,0}}
\GeoCircle{id=K,center=C,radius=1.5}
\GeoSpiral{id=A2,point=A,center=O,angle=90,ratio=2}    % (0, 2)
\GeoSpiral{id=K2,circle=K,center=O,angle=90,ratio=2}   % tâm (0, 4), r = 3
\noindent \GeoPrint{A2}, r=\GeoPrint{K2.r}
\end{document}
```

<a id="geohomotheticcenter"></a>

<a id="cmd-geohomotheticcenter"></a>
##### `\GeoHomotheticCenter`

**Cú pháp**

```latex
\GeoHomotheticCenter{id=<X>, of={<K1>,<K2>}, branch=external|internal}
```

**Mô tả.** Tên đồng nghĩa của GeoHomothetyCenter.

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/point; xem bảng khóa tương ứng. |

**Kết quả:** point.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\GeoCircle{id=K1,center=A,r=1}
\GeoCircle{id=K2,center=B,r=2}
\GeoHomotheticCenter{id=S,of={K1,K2},branch=internal}
\GeoPrint{S}
\mbox{}
\end{document}
```

<a id="geoinversion"></a>

<a id="cmd-geodividesegment"></a>
##### `\GeoDivideSegment`

**Cú pháp**

```latex
\GeoDivideSegment{id=<P>, of={<A>,<B>}, ratio=<r>}
```

**Mô tả.** Dựng điểm P=(A-rB)/(1-r) theo tỉ số đại số r. r âm cho điểm chia trong; r=1 cho điểm ở vô cực theo quy ước của package.

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/point; xem bảng khóa tương ứng. |

**Kết quả:** point.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=O,pos={0,0}}\GeoPoint{id=P,pos={2,1}}\GeoPoint{id=Q,pos={6,2}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=D,pos={5,4}}
\GeoCircle{id=K,center=O,radius=2}\GeoLine{id=M,through={C,D}}
\GeoPolarLine{id=Pl,circle=K,point=P}
\GeoPolePoint{id=Po,circle=K,line=M}
\GeoPower{point=P,circle=K,out=pw}
\GeoTangentLength{point=Q,circle=K,out=tl}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=X,pos={3,0}}
\GeoHarmonicConjugate{id=H1,of={A,B},point=X}
\GeoHarmonicPoint{id=H2,of={A,B},point=X}
\GeoDivideSegment{id=S1,of={A,B},ratio=-3}
\GeoDivideSegment{id=S2,of={A,B},ratio=3}
\noindent \GeoPrint{Pl}
\mbox{}
\end{document}
```

<a id="solve"></a>


#### 4.3. Cực, Đối cực & Hàng điểm Điều hòa

<a id="cmd-geopolarline"></a>
##### `\GeoPolarLine`

**Cú pháp**

```latex
\GeoPolarLine{id=<L>, circle=<K>, point=<P>}
```

**Mô tả.** Dựng đường đối cực của điểm đối với đường tròn.

**Họ khóa:** [`fastgeo/line`](#keys-fastgeo-line). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/line; xem bảng khóa tương ứng. |

**Kết quả:** line.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=O,pos={0,0}}\GeoPoint{id=P,pos={2,1}}\GeoPoint{id=Q,pos={6,2}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=D,pos={5,4}}
\GeoCircle{id=K,center=O,radius=2}\GeoLine{id=M,through={C,D}}
\GeoPolarLine{id=Pl,circle=K,point=P}
\GeoPolePoint{id=Po,circle=K,line=M}
\GeoPower{point=P,circle=K,out=pw}
\GeoTangentLength{point=Q,circle=K,out=tl}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=X,pos={3,0}}
\GeoHarmonicConjugate{id=H1,of={A,B},point=X}
\GeoHarmonicPoint{id=H2,of={A,B},point=X}
\GeoDivideSegment{id=S1,of={A,B},ratio=-3}
\GeoDivideSegment{id=S2,of={A,B},ratio=3}
\noindent \GeoPrint{Pl}
\mbox{}
\end{document}
```

<a id="geopolepoint"></a>

<a id="cmd-geopolepoint"></a>
##### `\GeoPolePoint`

**Cú pháp**

```latex
\GeoPolePoint{id=<P>, circle=<K>, line=<L>}
```

**Mô tả.** Dựng điểm cực của đường thẳng đối với đường tròn.

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/point; xem bảng khóa tương ứng. |

**Kết quả:** point.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=O,pos={0,0}}\GeoPoint{id=P,pos={2,1}}\GeoPoint{id=Q,pos={6,2}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=D,pos={5,4}}
\GeoCircle{id=K,center=O,radius=2}\GeoLine{id=M,through={C,D}}
\GeoPolarLine{id=Pl,circle=K,point=P}
\GeoPolePoint{id=Po,circle=K,line=M}
\GeoPower{point=P,circle=K,out=pw}
\GeoTangentLength{point=Q,circle=K,out=tl}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=X,pos={3,0}}
\GeoHarmonicConjugate{id=H1,of={A,B},point=X}
\GeoHarmonicPoint{id=H2,of={A,B},point=X}
\GeoDivideSegment{id=S1,of={A,B},ratio=-3}
\GeoDivideSegment{id=S2,of={A,B},ratio=3}
\noindent \GeoPrint{Pl}
\mbox{}
\end{document}
```

<a id="geoharmonicconjugate"></a>

<a id="cmd-geoharmonicconjugate"></a>
##### `\GeoHarmonicConjugate`

**Cú pháp**

```latex
\GeoHarmonicConjugate{id=<D>, of={<A>,<B>}, point=<C>}
```

**Mô tả.** Dựng điểm D liên hợp điều hòa với C đối với A và B, thỏa tỉ số kép (A,B;C,D)=-1.

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/point; xem bảng khóa tương ứng. |

**Kết quả:** point.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=O,pos={0,0}}\GeoPoint{id=P,pos={2,1}}\GeoPoint{id=Q,pos={6,2}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=D,pos={5,4}}
\GeoCircle{id=K,center=O,radius=2}\GeoLine{id=M,through={C,D}}
\GeoPolarLine{id=Pl,circle=K,point=P}
\GeoPolePoint{id=Po,circle=K,line=M}
\GeoPower{point=P,circle=K,out=pw}
\GeoTangentLength{point=Q,circle=K,out=tl}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=X,pos={3,0}}
\GeoHarmonicConjugate{id=H1,of={A,B},point=X}
\GeoHarmonicPoint{id=H2,of={A,B},point=X}
\GeoDivideSegment{id=S1,of={A,B},ratio=-3}
\GeoDivideSegment{id=S2,of={A,B},ratio=3}
\noindent \GeoPrint{Pl}
\mbox{}
\end{document}
```

<a id="geoharmonicpoint"></a>

<a id="cmd-geoharmonicpoint"></a>
##### `\GeoHarmonicPoint`

**Cú pháp**

```latex
\GeoHarmonicPoint{id=<D>, of={<A>,<B>}, point=<C>}
```

**Mô tả.** Tên đồng nghĩa của GeoHarmonicConjugate.

**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/point; xem bảng khóa tương ứng. |

**Kết quả:** point.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\GeoPoint{id=Q,pos={1,0}}
\GeoHarmonicPoint{id=D,of={A,B},point=Q}
\GeoPrint{D}
\mbox{}
\end{document}
```

---

<a id="group-5"></a>
### 4.5. Bộ Giải Tổng hợp (`\GeoSolve`), Tiếp tuyến, Đẳng phương & Đo lường

#### 5.1. Bộ giải đa năng

<a id="cmd-geosolve"></a>
##### `\GeoSolve`

**Cú pháp**

```latex
\GeoSolve{type=<solver>,<input keys>,<output keys>}
```

**Mô tả.** Chạy bộ giải theo `type`: giao điểm, hình chiếu, khoảng cách, góc, phép biến hình và các phép dựng nâng cao. Đặt tên đầu ra bằng `out`, `result` hoặc khóa đầu ra tương ứng với loại đối tượng.

**Chế độ thêm ở 2.3** (tất cả cho `nan` kèm một cảnh báo khi không xác định; chỉ hình phẳng):

| `type` | Đầu vào | Đầu ra |
|---|---|---|
| `tangent-points` | `point`, `circle` | `points-out={T1,T2}`, `lines-out={t1,t2}` (hai tiếp điểm và hai tiếp tuyến) |
| `arc-midpoint` | `circle`, `from`, `to`, `ref-point` hoặc `which=1\|2` | `point-out` (trung điểm của cung không chứa `ref-point`) |
| `segment-segment-intersect` | `segment1`, `segment2`, `domain=segment\|ray\|line` | `point-out` |
| `segment-circle-intersect` | `segment1`, `circle`, `domain` | `points-out={X1,X2}` (X1 gần điểm đầu hơn) hoặc `point-out` + `which` |
| `reflect` với `line=` | `line`, `across` (đường thẳng) | `line-out` (ảnh của đường thẳng) |
| `parallel-tangents` | `line`, `circle` | `lines-out={t1,t2}` |
| `isogonal-line` | `line` (chỉ lấy hướng), `points={A,B,C}` | `line-out` (đẳng giác tại $A$) |
| `angle-copy` | `between={X,Y,Z}`, `vertex`, `point` | `point-out` ($P$ quay quanh `vertex` theo góc có dấu $\angle XYZ$) |
| `line-bisector` | `lines={L1,L2}`, `which=1\|2` | `line-out` (hai đường song song chỉ có một phân giác) |


**Họ khóa:** [`fastgeo/solve`](#keys-fastgeo-solve). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/solve; xem bảng khóa tương ứng. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\GeoCircle{id=K,center=A,radius=2}
\GeoLine{id=L,through={B,C}}
\GeoSolve{type=project,point=P,onto=L,point-out=H}
\GeoPrint{H}
\mbox{}
\end{document}
```

<a id="geobitangents"></a>

##### `solve`: giá trị `type`

| `type` | Khóa liên quan |
|---|---|
| `random-points` | `point-out`, `point`, `sphere`, `center-out`, `segment1`, `segment2`, `ratio-out`, `angle-out`, `center`, `ratio`, `angle`, `radius`, `power`, `wrt`, `of`, `in`, `circle`, `count`, `prefix`, `on`, `range`, `angle-range`, `range-x`, `range-y`, `range-z` |
| `inversion` | `line`, `point-out`, `line-out`, `point`, `sphere`, `center-out`, `radius-out`, `center`, `radius`, `power`, `wrt`, `of`, `circle-out`, `circle`, `circle1`, `circle2` |
| `spiral` | `line`, `point-out`, `line-out`, `point`, `center-out`, `radius-out`, `center`, `ratio`, `angle`, `of`, `circle-out`, `circle` |
| `spiral-center` | `point-out`, `center-out`, `segment1`, `segment2`, `ratio-out`, `angle-out` |
| `line-plane-intersect` | `line`, `plane`, `point-out` |
| `line-line-intersect` | `point-out`, `line1`, `line2`, `lines` |
| `plane-plane-intersect` | `plane1`, `plane2`, `line-out` |
| `skew-lines` | `line1`, `line2`, `dist-out`, `foot1-out`, `foot2-out`, `perp-line-out`, `mid-out` |
| `plane-sphere-intersect` | `plane`, `sphere`, `center-out`, `radius-out` |
| `project` | `point-out`, `point`, `onto`, `dist-out` |
| `reflect` | `point-out`, `point`, `across`; với `line` thay cho `point`: `line-out` (ảnh của đường thẳng) |
| `tangent-points` | `point`, `circle`, `points-out`, `lines-out` |
| `arc-midpoint` | `circle`, `from`, `to`, `ref-point`, `which`, `point-out` |
| `segment-segment-intersect` | `segment1`, `segment2`, `domain`, `point-out` |
| `segment-circle-intersect` | `segment1`, `circle`, `domain`, `points-out`, `point-out`, `which` |
| `parallel-tangents` | `line`, `circle`, `lines-out` |
| `isogonal-line` | `line`, `points`, `line-out` |
| `angle-copy` | `between`, `vertex`, `point`, `point-out` |
| `line-bisector` | `lines`, `which`, `line-out` |
| `distance` | `from`, `to`, `out` |
| `angle` | `out`, `between`, `cos-out`, `sin-out` |
| `tetrahedron-volume` | `points`, `out` |
| `triangle-area` | `points`, `out` |
| `line-conic-intersect` | `line`, `conic`, `points-out` |
| `area` | `point-out`, `points`, `sphere`, `out`, `of`, `into`, `vertices`, `signed` |
| `perimeter` | `sphere`, `out`, `of`, `into` |
| `perspective-triangles` | `point-out`, `line-out`, `center-out`, `tri1`, `tri2`, `axis-out` |
| `isogonal-conjugate` | `point-out`, `point`, `triangle` |
| `isotomic-conjugate` | `point-out`, `point`, `triangle` |
| `cyclocevian-conjugate` | `point-out`, `point`, `triangle` |
| `simson-line` | `line-out`, `point`, `triangle` |
| `steiner-line` | `line-out`, `point`, `triangle` |
| `trilinear-polar` | `line-out`, `point`, `triangle` |
| `orthic-axis` | `line-out`, `triangle` |
| `mixtilinear-circle` | `point-out`, `center-out`, `radius-out`, `triangle`, `vertex`, `touch-out`, `circle-out` |
| `polar-line` | `line-out`, `point`, `sphere`, `circle` |
| `pole-point` | `line`, `point-out`, `line1`, `sphere`, `circle` |
| `polar-triangle` | `sphere`, `of`, `triangle`, `circle`, `triangle-out` |
| `secant` | `point-out`, `line-out`, `point`, `points-out`, `angle`, `circle`, `param`, `chord-length` |
| `chord-of-contact` | `point-out`, `line-out`, `point`, `points-out`, `circle` |
| `common-tangent` | `line-out`, `points-out`, `circle1`, `circle2`, `circles`, `branch`, `which` |
| `chord-of-length` | `line`, `point-out`, `line-out`, `point`, `points-out`, `angle`, `circle`, `chord-length` |
| `butterfly-chord` | `point-out`, `line-out`, `point`, `points-out`, `circle`, `lines`, `mid`, `which` |
| `apollonius-circle` | `points`, `center-out`, `radius-out`, `ratio`, `triangle`, `vertex`, `circle-out` |
| `isodynamic1` | `point-out`, `triangle` |
| `isodynamic2` | `point-out`, `triangle` |
| `circle-tangent-ppl` | `line`, `points`, `center-out`, `radius-out`, `touch-out`, `circle-out`, `circles-out`, `solution` |
| `circle-tangent-pll` | `line1`, `line2`, `point`, `center-out`, `radius-out`, `circle-out`, `lines`, `solution` |
| `circle-tangent-ppc` | `points`, `sphere`, `center-out`, `radius-out`, `touch-out`, `circle-out`, `circle`, `solution` |
| `circle-tangent-llr` | `line1`, `line2`, `center-out`, `radius-out`, `radius`, `circle-out`, `lines`, `solution` |
| `circle-tangent-ccc` | `center-out`, `radius-out`, `circle-out`, `circle1`, `circle2`, `circle3`, `circles`, `contact`, `mode` |
| `polygon-area` | `point-out`, `points`, `out`, `of`, `into`, `vertices`, `signed` |
| `power` | `point-out`, `point`, `from`, `out`, `wrt`, `of`, `into`, `in`, `circle`, `circle1`, `tangent-length`, `power-out` |
| `tangent-length` | `point-out`, `point`, `from`, `out`, `wrt`, `of`, `into`, `in`, `circle`, `circle1`, `tangent-length`, `power-out` |
| `radical-center` | `point-out`, `points`, `out`, `into`, `circle-out`, `circle1`, `circle2`, `circle3`, `circles`, `orthogonal-circle` |
| `barycentric-coords` | `point`, `out`, `of`, `into`, `triangle`, `in`, `coords-out` |
| `barycentric` | `point`, `out`, `of`, `into`, `triangle`, `in`, `coords-out` |
| `line-circle-intersect` | `line`, `point-out`, `line1`, `points-out`, `circle`, `circle1`, `which`, `other-than`, `filter` |
| `line-circle-other-intersect` | `line`, `point-out`, `line1`, `points-out`, `circle`, `circle1`, `which`, `other-than`, `filter` |
| `circle-circle-intersect` | `point-out`, `points-out`, `circle`, `circle1`, `circle2`, `circles`, `which`, `other-than`, `filter` |
| `circle-circle-other-intersect` | `point-out`, `points-out`, `circle`, `circle1`, `circle2`, `circles`, `which`, `other-than`, `filter` |
| `common-perpendicular` | `line1`, `line2`, `dist-out`, `foot1-out`, `foot2-out`, `perp-line-out`, `mid-out` |


#### 5.2. Tiếp tuyến chung & Đẳng phương

<a id="cmd-geobitangents"></a>
##### `\GeoBitangents`

**Cú pháp**

```latex
\GeoBitangents{circle1=<K1>,circle2=<K2>,external={<e1>,<e2>},internal={<i1>,<i2>}}
\GeoBitangents{<K1>}{<K2>}{<e1>}{<e2>}
```

**Mô tả.** Dựng các tiếp tuyến chung ngoài và trong của hai đường tròn, đồng thời có thể đặt tên các tiếp điểm. Số tiếp tuyến thực phụ thuộc vị trí tương đối của hai đường tròn.

**Họ khóa:** [`fastgeo/bitangents`](#keys-fastgeo-bitangents). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys hoặc K1 | Key–value hoặc ID đường tròn | Dạng khóa hoặc đường tròn thứ nhất. |
| 2 | K2 | ID đường tròn | Chỉ trong dạng vị trí. |
| 3–4 | e1,e2 | ID đường đầu ra | Hai tiếp tuyến chung ngoài; chỉ trong dạng vị trí. |

**Kết quả:** lines: `a` `b` `c`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=D,pos={5,4}}\GeoPoint{id=Q,pos={6,2}}
\GeoDistance{id=d,from=A,to=C}                     
\GeoAngle{id=an,ray1=B,vertex=A,ray2=C}            
\GeoPolygonArea{points={A,B,D,C},out=ar}           
\GeoPolygonSignedArea{id=sa,points={A,B,D,C}}      
\GeoPolygonSignedArea{id=sb,points={A,C,D,B}}      
\GeoCircle{id=K1,center=A,radius=2}\GeoCircle{id=K2,center=Q,radius=1}\GeoCircle{id=K3,center=B,radius=1.5}
\GeoRadicalAxis{id=Ra,circles={K1,K2}}
\GeoRadicalCenter{circles={K1,K2,K3},result=Rc}
\GeoBitangents{circle1=K1,circle2=K2,external={e1,e2},internal={i1,i2}}
\GeoPoint{id=Xe,pos={12,4}}\GeoPoint{id=Xi,pos={4,4/3}}
\noindent \GeoPrint{Rc}
\mbox{}
\end{document}
```

<a id="georadicalaxis"></a>

<a id="cmd-georadicalaxis"></a>
##### `\GeoRadicalAxis`

**Cú pháp**

```latex
\GeoRadicalAxis{id=<L>, circles={<K1>,<K2>}}
```

**Mô tả.** Dựng trục đẳng phương của hai đường tròn; kết quả là đối tượng đường thẳng. Hai đường tròn đồng tâm không xác định được trục này.

**Họ khóa:** [`fastgeo/line`](#keys-fastgeo-line). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/line; xem bảng khóa tương ứng. |

**Kết quả:** line: `a` `b` `c`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=D,pos={5,4}}\GeoPoint{id=Q,pos={6,2}}
\GeoDistance{id=d,from=A,to=C}                     
\GeoAngle{id=an,ray1=B,vertex=A,ray2=C}            
\GeoPolygonArea{points={A,B,D,C},out=ar}           
\GeoPolygonSignedArea{id=sa,points={A,B,D,C}}      
\GeoPolygonSignedArea{id=sb,points={A,C,D,B}}      
\GeoCircle{id=K1,center=A,radius=2}\GeoCircle{id=K2,center=Q,radius=1}\GeoCircle{id=K3,center=B,radius=1.5}
\GeoRadicalAxis{id=Ra,circles={K1,K2}}
\GeoRadicalCenter{circles={K1,K2,K3},result=Rc}
\GeoBitangents{circle1=K1,circle2=K2,external={e1,e2},internal={i1,i2}}
\GeoPoint{id=Xe,pos={12,4}}\GeoPoint{id=Xi,pos={4,4/3}}
\noindent \GeoPrint{Rc}
\mbox{}
\end{document}
```

<a id="georadicalcenter"></a>

<a id="cmd-georadicalcenter"></a>
##### `\GeoRadicalCenter`

**Cú pháp**

```latex
\GeoRadicalCenter{id=<P>, circles={<K1>,<K2>,<K3>}}
\GeoRadicalCenter{<P>}{<K1>,<K2>,<K3>}
\GeoRadicalCenter{<P>}{<K1>}{<K2>}{<K3>}
```

**Mô tả.** Dựng tâm đẳng phương của ba đường tròn. Kết quả không xác định khi ba tâm thẳng hàng.

`id=` là khóa kết quả; `result=` là tên cũ vẫn dùng được. Hai dạng vị trí đọc danh sách `K1,K2,K3` hoặc ba nhóm riêng.

**Họ khóa:** [`fastgeo/solve`](#keys-fastgeo-solve). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/solve; xem bảng khóa tương ứng. |

**Kết quả:** point: `x` `y`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=D,pos={5,4}}\GeoPoint{id=Q,pos={6,2}}
\GeoDistance{id=d,from=A,to=C}                     
\GeoAngle{id=an,ray1=B,vertex=A,ray2=C}            
\GeoPolygonArea{points={A,B,D,C},out=ar}           
\GeoPolygonSignedArea{id=sa,points={A,B,D,C}}      
\GeoPolygonSignedArea{id=sb,points={A,C,D,B}}      
\GeoCircle{id=K1,center=A,radius=2}\GeoCircle{id=K2,center=Q,radius=1}\GeoCircle{id=K3,center=B,radius=1.5}
\GeoRadicalAxis{id=Ra,circles={K1,K2}}
\GeoRadicalCenter{circles={K1,K2,K3},result=Rc}
\GeoBitangents{circle1=K1,circle2=K2,external={e1,e2},internal={i1,i2}}
\GeoPoint{id=Xe,pos={12,4}}\GeoPoint{id=Xi,pos={4,4/3}}
\noindent \GeoPrint{Rc}
\mbox{}
\end{document}
```

<a id="geodistance"></a>

<a id="cmd-geopower"></a>
##### `\GeoPower`

**Cú pháp**

```latex
\GeoPower{id=<p>, point=<P>, circle=<K>}
```

**Mô tả.** Tính phương tích của điểm P đối với đường tròn (O,r): |PO|²-r².

`id=` là khóa kết quả; `out=` và `result=` là các tên cũ vẫn dùng được.

**Họ khóa:** [`fastgeo/solve`](#keys-fastgeo-solve). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/solve; xem bảng khóa tương ứng. |

**Kết quả:** scalar.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=O,pos={0,0}}\GeoPoint{id=P,pos={2,1}}\GeoPoint{id=Q,pos={6,2}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=D,pos={5,4}}
\GeoCircle{id=K,center=O,radius=2}\GeoLine{id=M,through={C,D}}
\GeoPolarLine{id=Pl,circle=K,point=P}
\GeoPolePoint{id=Po,circle=K,line=M}
\GeoPower{point=P,circle=K,out=pw}
\GeoTangentLength{point=Q,circle=K,out=tl}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=X,pos={3,0}}
\GeoHarmonicConjugate{id=H1,of={A,B},point=X}
\GeoHarmonicPoint{id=H2,of={A,B},point=X}
\GeoDivideSegment{id=S1,of={A,B},ratio=-3}
\GeoDivideSegment{id=S2,of={A,B},ratio=3}
\noindent \GeoPrint{Pl}
\mbox{}
\end{document}
```

<a id="geotangentlength"></a>

<a id="cmd-geotangentlength"></a>
##### `\GeoTangentLength`

**Cú pháp**

```latex
\GeoTangentLength{id=<t>, point=<P>, circle=<K>}
```

**Mô tả.** Tính độ dài tiếp tuyến từ điểm tới đường tròn. Điểm trong đường tròn cho kết quả nan theo mặc định.

`id=` là khóa kết quả; `out=` và `result=` là các tên cũ vẫn dùng được.

**Họ khóa:** [`fastgeo/solve`](#keys-fastgeo-solve). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/solve; xem bảng khóa tương ứng. |

**Kết quả:** scalar.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=O,pos={0,0}}\GeoPoint{id=P,pos={2,1}}\GeoPoint{id=Q,pos={6,2}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=D,pos={5,4}}
\GeoCircle{id=K,center=O,radius=2}\GeoLine{id=M,through={C,D}}
\GeoPolarLine{id=Pl,circle=K,point=P}
\GeoPolePoint{id=Po,circle=K,line=M}
\GeoPower{point=P,circle=K,out=pw}
\GeoTangentLength{point=Q,circle=K,out=tl}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=X,pos={3,0}}
\GeoHarmonicConjugate{id=H1,of={A,B},point=X}
\GeoHarmonicPoint{id=H2,of={A,B},point=X}
\GeoDivideSegment{id=S1,of={A,B},ratio=-3}
\GeoDivideSegment{id=S2,of={A,B},ratio=3}
\noindent \GeoPrint{Pl}
\mbox{}
\end{document}
```

<a id="values"></a>


#### 5.3. Đo lường trực tiếp

<a id="cmd-geodistance"></a>
##### `\GeoDistance`

**Cú pháp**

```latex
\GeoDistance{id=<d>,from=<A>,to=<B>}
\GeoDistance{<A>,<B>}
\GeoDistance{<d>}{<A>,<B>}
\GeoDistance{<d>}{<A>}{<B>}
```

**Mô tả.** Tính khoảng cách Euclid giữa hai điểm 2D/3D. Lưu scalar theo tên đầu ra hoặc in số khi không chỉ định nơi lưu.

**Họ khóa:** [`fastgeo/metric/distance`](#keys-fastgeo-metric-distance). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys / points / d | Key–value, danh sách ID hoặc ID | Dạng khóa; {A,B} để in; hoặc ID đầu ra d trong dạng vị trí. |
| 2 | A,B hoặc A | Danh sách hai ID hoặc ID | Macro phụ đọc khi đối số 1 là ID đầu ra. |
| 3 | B | ID điểm | Chỉ trong dạng {d}{A}{B}. |

**Kết quả:** `value`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={-0.5,2}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoDistance{id=AB,from=A,to=B}
\GeoValCheck{A.x}\GeoValStrict{A.y}
\GeoScopeBegin
\GeoPoint{id=tmp,pos={7,7}}
\GeoScopeEnd
\GeoTriangle{id=T,points={A,B,C}}
\GeoRealize{T_Ha}
\GeoClearWorkspace
\noindent fastgeo \GeoVersion, \GeoVersionDate
\mbox{}
\end{document}
```

<a id="geoangle"></a>

<a id="cmd-geoangle"></a>
##### `\GeoAngle`

**Cú pháp**

```latex
\GeoAngle{id=<a>,of={<A>,<O>,<B>},unit=deg}
\GeoAngle{<A>,<O>,<B>}
\GeoAngle{<a>}{<A>,<O>,<B>}
\GeoAngle{<a>}{<A>}{<O>}{<B>}
```

**Mô tả.** Tính góc giữa ba điểm (đỉnh ở giữa) hoặc hai đường thẳng; mặc định dùng độ và góc không hướng. directed=true chọn góc có hướng, unit=rad đổi sang radian.

**Họ khóa:** [`fastgeo/metric/angle`](#keys-fastgeo-metric-angle). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys / points / a | Key–value, danh sách ID hoặc ID | Dạng khóa; {A,O,B} để in; hoặc tên đầu ra a. |
| 2 | A,O,B hoặc A | Danh sách ba ID hoặc ID | Macro phụ đọc trong dạng vị trí có tên đầu ra. |
| 3–4 | O, B | ID điểm | Chỉ trong dạng {a}{A}{O}{B}; O là đỉnh. |

**Kết quả:** `value`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=D,pos={5,4}}\GeoPoint{id=Q,pos={6,2}}
\GeoDistance{id=d,from=A,to=C}                     
\GeoAngle{id=an,ray1=B,vertex=A,ray2=C}            
\GeoPolygonArea{points={A,B,D,C},out=ar}           
\GeoPolygonSignedArea{id=sa,points={A,B,D,C}}      
\GeoPolygonSignedArea{id=sb,points={A,C,D,B}}      
\GeoCircle{id=K1,center=A,radius=2}\GeoCircle{id=K2,center=Q,radius=1}\GeoCircle{id=K3,center=B,radius=1.5}
\GeoRadicalAxis{id=Ra,circles={K1,K2}}
\GeoRadicalCenter{circles={K1,K2,K3},result=Rc}
\GeoBitangents{circle1=K1,circle2=K2,external={e1,e2},internal={i1,i2}}
\GeoPoint{id=Xe,pos={12,4}}\GeoPoint{id=Xi,pos={4,4/3}}
\noindent \GeoPrint{Rc}
\mbox{}
\end{document}
```

<a id="geopolygonarea"></a>

<a id="cmd-geopolygonarea"></a>
##### `\GeoPolygonArea`

**Cú pháp**

```latex
\GeoPolygonArea{id=<S>,points={<A>,<B>,<C>,...}}
\GeoPolygonArea{<A>,<B>,<C>,...}
\GeoPolygonArea{<S>}{<A>,<B>,<C>,...}
```

**Mô tả.** Tính trị tuyệt đối diện tích đa giác phẳng theo công thức dây giày. Với đa giác tự cắt, kết quả là trị tuyệt đối tổng diện tích có dấu.

**Họ khóa:** [`fastgeo/metric/area`](#keys-fastgeo-metric-area). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys / vertices / S | Key–value, danh sách ID hoặc ID | Dạng khóa; danh sách đỉnh để in; hoặc tên scalar S. |
| 2 | vertices | Danh sách ID | Macro phụ đọc trong dạng {S}{A,B,C,...}. |

**Kết quả:** `value`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=D,pos={5,4}}\GeoPoint{id=Q,pos={6,2}}
\GeoDistance{id=d,from=A,to=C}                     
\GeoAngle{id=an,ray1=B,vertex=A,ray2=C}            
\GeoPolygonArea{points={A,B,D,C},out=ar}           
\GeoPolygonSignedArea{id=sa,points={A,B,D,C}}      
\GeoPolygonSignedArea{id=sb,points={A,C,D,B}}      
\GeoCircle{id=K1,center=A,radius=2}\GeoCircle{id=K2,center=Q,radius=1}\GeoCircle{id=K3,center=B,radius=1.5}
\GeoRadicalAxis{id=Ra,circles={K1,K2}}
\GeoRadicalCenter{circles={K1,K2,K3},result=Rc}
\GeoBitangents{circle1=K1,circle2=K2,external={e1,e2},internal={i1,i2}}
\GeoPoint{id=Xe,pos={12,4}}\GeoPoint{id=Xi,pos={4,4/3}}
\noindent \GeoPrint{Rc}
\mbox{}
\end{document}
```

<a id="geopolygonsignedarea"></a>

<a id="cmd-geopolygonsignedarea"></a>
##### `\GeoPolygonSignedArea`

**Cú pháp**

```latex
\GeoPolygonSignedArea{id=<S>,points={<A>,<B>,<C>,...}}
\GeoPolygonSignedArea{<A>,<B>,<C>,...}
\GeoPolygonSignedArea{<S>}{<A>,<B>,<C>,...}
```

**Mô tả.** Tính diện tích đa giác có dấu theo thứ tự đỉnh. Thứ tự ngược chiều kim đồng hồ cho dấu dương.

**Họ khóa:** [`fastgeo/metric/area`](#keys-fastgeo-metric-area). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys / vertices / S | Key–value, danh sách ID hoặc ID | Dạng khóa; danh sách đỉnh để in; hoặc tên scalar S. |
| 2 | vertices | Danh sách ID | Macro phụ đọc trong dạng {S}{A,B,C,...}. |

**Kết quả:** `value`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}\GeoPoint{id=D,pos={5,4}}\GeoPoint{id=Q,pos={6,2}}
\GeoDistance{id=d,from=A,to=C}                     
\GeoAngle{id=an,ray1=B,vertex=A,ray2=C}            
\GeoPolygonArea{points={A,B,D,C},out=ar}           
\GeoPolygonSignedArea{id=sa,points={A,B,D,C}}      
\GeoPolygonSignedArea{id=sb,points={A,C,D,B}}      
\GeoCircle{id=K1,center=A,radius=2}\GeoCircle{id=K2,center=Q,radius=1}\GeoCircle{id=K3,center=B,radius=1.5}
\GeoRadicalAxis{id=Ra,circles={K1,K2}}
\GeoRadicalCenter{circles={K1,K2,K3},result=Rc}
\GeoBitangents{circle1=K1,circle2=K2,external={e1,e2},internal={i1,i2}}
\GeoPoint{id=Xe,pos={12,4}}\GeoPoint{id=Xi,pos={4,4/3}}
\noindent \GeoPrint{Rc}
\mbox{}
\end{document}
```

---

<a id="group-8"></a>
### 4.6. Quét Tham số, Tối ưu Hóa & Vẽ Quỹ tích

#### 8.1. Quét tham số, cực trị & quỹ tích

<a id="cmd-geosweep"></a>
##### `\GeoSweep`

**Cú pháp**

```latex
\GeoSweep{var=\t, from=<a>, to=<b>, step=<h>}{<code>}
\GeoSweep{var=\t, from=<a>, to=<b>, steps=<n>}{<code>}
```

**Mô tả.** Lặp thân mã với các giá trị từ from đến to theo bước step. Điểm cuối được chạy khi rơi trên lưới bước quét.

**Mặc định mỗi lần gọi (từ 2.3).** `from=0`, `step=1`, không có `steps`; trước đó `from`, `to`, `var` của lần gọi trước được giữ khi bỏ khóa. `steps=n` là n khoảng (n+1 giá trị) và thay `step`. Thiếu `to`: một cảnh báo và chỉ một giá trị. `step` âm đếm ngược; `step` dương với `from>to` không chạy lần nào.

**Họ khóa:** [`fastgeo/sweep`](#keys-fastgeo-sweep). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/sweep; xem bảng khóa tương ứng. |
| 2 | code | Mã LaTeX dài (+m) | Thực thi lại ở từng giá trị tham số; có thể chứa đoạn văn. |

**Kết quả:** the code's own.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{tikz}
\usepackage{fastgeo}
\begin{document}
\def\total{0}
\GeoSweep{var=\t,from=0,to=3,step=1}{\xdef\total{\GeoCalc{\total+\t}}}
\GeoOptimize{var=\tv,from=0,to=3,steps=30,mode=max,target=M.y,opt-var-out=bestT,opt-val-out=bestY}
  {\GeoPoint{id=M,pos={\tv,3-(\tv-1)^2}}}
\begin{tikzpicture}[scale=0.5]
\GeoLocusPlot[red,thick]{var=u,from=0,to=6.2831853,steps=40,point=P,cycle=true,path-out=ell}
  {\GeoPoint{id=P,pos={3*cos(\u),2*sin(\u)}}}
\end{tikzpicture}
\mbox{}
\end{document}
```

<a id="geooptimize"></a>

<a id="cmd-geooptimize"></a>
##### `\GeoOptimize`

**Cú pháp**

```latex
\GeoOptimize{var=\t, from=<a>, to=<b>, steps=<n>, mode=max|min, target=<id.attr>, opt-var-out=<name>, opt-val-out=<name>}{<code>}
```

**Mô tả.** Lấy mẫu đại lượng target theo tham số rồi tinh chỉnh quanh mẫu tốt nhất bằng tìm kiếm tỉ lệ vàng. Lưu tham số và giá trị cực trị vào các đầu ra được chỉ định.

**Từ 2.3.** Mỗi lần gọi bắt đầu từ mặc định (`from=0`, `steps=50`, `mode=max`, `target`, `var` rỗng); `step=h` thay `steps` (số khoảng = |to-from|/h, làm tròn, ít nhất 1). Thiếu `to` là một cảnh báo và chỉ thử `from`; thiếu `target` là một cảnh báo.

**Họ khóa:** [`fastgeo/optimize`](#keys-fastgeo-optimize). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/optimize; xem bảng khóa tương ứng. |
| 2 | code | Mã LaTeX dài (+m) | Thực thi lại ở từng giá trị tham số; có thể chứa đoạn văn. |

**Kết quả:** scalars `opt-var-out`, `opt-val-out`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{tikz}
\usepackage{fastgeo}
\begin{document}
\def\total{0}
\GeoSweep{var=\t,from=0,to=3,step=1}{\xdef\total{\GeoCalc{\total+\t}}}
\GeoOptimize{var=\tv,from=0,to=3,steps=30,mode=max,target=M.y,opt-var-out=bestT,opt-val-out=bestY}
  {\GeoPoint{id=M,pos={\tv,3-(\tv-1)^2}}}
\begin{tikzpicture}[scale=0.5]
\GeoLocusPlot[red,thick]{var=u,from=0,to=6.2831853,steps=40,point=P,cycle=true,path-out=ell}
  {\GeoPoint{id=P,pos={3*cos(\u),2*sin(\u)}}}
\end{tikzpicture}
\mbox{}
\end{document}
```

<a id="geolocusplot"></a>

<a id="cmd-geolocusplot"></a>
##### `\GeoLocusPlot`

**Cú pháp**

```latex
\GeoLocusPlot[<tikz options>]{var=\u, from=<a>, to=<b>, steps=<n>, point=<id>, cycle=true, path-out=<name>}{<code>}
```

**Mô tả.** Chạy thân mã qua các giá trị tham số và nối các vị trí của điểm thành quỹ tích TikZ. Có thể lưu danh sách tọa độ bằng path-out hoặc tắt vẽ bằng draw=false.

**Họ khóa:** [`fastgeo/locus`](#keys-fastgeo-locus). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value | Tùy chọn; mặc định rỗng. |
| 2 | keys | Danh sách key–value | Khóa trong họ fastgeo/locus; xem bảng khóa tương ứng. |
| 3 | code | Mã LaTeX dài (+m) | Thực thi lại ở từng giá trị tham số; có thể chứa đoạn văn. |

**Kết quả:** a TikZ path, `path-out`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{tikz}
\usepackage{fastgeo}
\begin{document}
\def\total{0}
\GeoSweep{var=\t,from=0,to=3,step=1}{\xdef\total{\GeoCalc{\total+\t}}}
\GeoOptimize{var=\tv,from=0,to=3,steps=30,mode=max,target=M.y,opt-var-out=bestT,opt-val-out=bestY}
  {\GeoPoint{id=M,pos={\tv,3-(\tv-1)^2}}}
\begin{tikzpicture}[scale=0.5]
\GeoLocusPlot[red,thick]{var=u,from=0,to=6.2831853,steps=40,point=P,cycle=true,path-out=ell}
  {\GeoPoint{id=P,pos={3*cos(\u),2*sin(\u)}}}
\end{tikzpicture}
\mbox{}
\end{document}
```

---

<a id="sec-5-access"></a>
## 5. Hợp đồng Truy xuất Dữ liệu (`Val` · `Print` · `Get` · Kiểm chứng)

<a id="group-6"></a>
### 5.1. Đọc, Tính toán & Định dạng Dữ liệu

#### 6.1. Truy xuất số học, tính biểu thức & định dạng xuất

<a id="cmd-geoval"></a>
##### `\GeoVal`

**Cú pháp**

```latex
\GeoVal{<id>.<field>}
\GeoVal{<scalar-id>}
```

**Mô tả.** Đọc giá trị số của `id.attr` hoặc scalar `id` dưới dạng văn bản có thể khai triển. Không kiểm tra hoặc dựng bổ sung đối tượng; giá trị thiếu trả về `nan` theo mặc định.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | reference | Chuỗi id.attr hoặc ID scalar | Đối tượng/trường cần đọc hoặc kiểm tra. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\GeoVal{A.x}
\mbox{}
\end{document}
```

<a id="geovalp"></a>

<a id="cmd-geovalp"></a>
##### `\GeoValP`

**Cú pháp**

```latex
\GeoValP{<id>.<field>}
\GeoValP{<scalar-id>}
```

**Mô tả.** Đọc như `\GeoVal`, nhưng đặt kết quả trong ngoặc tròn để dùng an toàn trong biểu thức có lũy thừa hoặc dấu âm.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | reference | Chuỗi id.attr hoặc ID scalar | Đối tượng/trường cần đọc hoặc kiểm tra. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\GeoCalc{\GeoValP{A.x}^2}
\mbox{}
\end{document}
```

<a id="geovalcheck"></a>

<a id="cmd-geovalcheck"></a>
##### `\GeoValCheck`

**Cú pháp**

```latex
\GeoValCheck{<id>.<attr>}
```

**Mô tả.** Kiểm tra sự tồn tại của đối tượng và thuộc tính, không in kết quả. Nếu cần, dựng bổ sung đối tượng con của tam giác lean và báo vấn đề theo chính sách on-error.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | reference | Chuỗi id.attr hoặc ID scalar | Đối tượng/trường cần đọc hoặc kiểm tra. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={-0.5,2}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoDistance{id=AB,from=A,to=B}
\GeoValCheck{A.x}\GeoValStrict{A.y}
\GeoScopeBegin
\GeoPoint{id=tmp,pos={7,7}}
\GeoScopeEnd
\GeoTriangle{id=T,points={A,B,C}}
\GeoRealize{T_Ha}
\GeoClearWorkspace
\noindent fastgeo \GeoVersion, \GeoVersionDate
\mbox{}
\end{document}
```

<a id="geovalstrict"></a>

<a id="cmd-geovalstrict"></a>
##### `\GeoValStrict`

**Cú pháp**

```latex
\GeoValStrict{<id>.<attr>}
```

**Mô tả.** Kiểm tra như GeoValCheck rồi in giá trị số dạng văn bản; dữ liệu thiếu được báo và cho nan. Lệnh không thể khai triển như GeoVal.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | reference | Chuỗi id.attr hoặc ID scalar | Đối tượng/trường cần đọc hoặc kiểm tra. |

**Kết quả:** the value (text).

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={-0.5,2}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoDistance{id=AB,from=A,to=B}
\GeoValCheck{A.x}\GeoValStrict{A.y}
\GeoScopeBegin
\GeoPoint{id=tmp,pos={7,7}}
\GeoScopeEnd
\GeoTriangle{id=T,points={A,B,C}}
\GeoRealize{T_Ha}
\GeoClearWorkspace
\noindent fastgeo \GeoVersion, \GeoVersionDate
\mbox{}
\end{document}
```

<a id="geocalc"></a>

<a id="cmd-geocalc"></a>
##### `\GeoCalc`

**Cú pháp**

```latex
\GeoCalc{<expression>}
```

**Mô tả.** Đánh giá biểu thức l3fp và trả về số dạng văn bản có thể khai triển, tối đa khoảng 16 chữ số có nghĩa. Chuẩn hóa số không thành 0 thay vì -0.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | expression | Biểu thức l3fp | Dùng GeoValP khi ghép giá trị âm vào lũy thừa. |

**Kết quả:** a number (text).

**Ví dụ**

```latex
\documentclass{article}
\usepackage{tikz}
\usepackage{fastgeo}
\begin{document}
\def\total{0}
\GeoSweep{var=\t,from=0,to=3,step=1}{\xdef\total{\GeoCalc{\total+\t}}}
\GeoOptimize{var=\tv,from=0,to=3,steps=30,mode=max,target=M.y,opt-var-out=bestT,opt-val-out=bestY}
  {\GeoPoint{id=M,pos={\tv,3-(\tv-1)^2}}}
\begin{tikzpicture}[scale=0.5]
\GeoLocusPlot[red,thick]{var=u,from=0,to=6.2831853,steps=40,point=P,cycle=true,path-out=ell}
  {\GeoPoint{id=P,pos={3*cos(\u),2*sin(\u)}}}
\end{tikzpicture}
\mbox{}
\end{document}
```

<a id="geonum"></a>

<a id="cmd-geonum"></a>
##### `\GeoNum`

**Cú pháp**

```latex
\GeoNum{<id>.<attr>}
\GeoNum{<expression>}
```

**Mô tả.** Đọc tham chiếu id.attr đã tồn tại hoặc đánh giá đối số như biểu thức l3fp. Các hậu tố d, diam, diameter của đường tròn đọc ra hai lần bán kính.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | reference/expression | Chuỗi tham chiếu hoặc biểu thức l3fp | Đọc trường đã tồn tại; nếu không khớp, đánh giá như biểu thức. |

**Kết quả:** a number (text).

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\GeoNum{sqrt(2)}
\mbox{}
\end{document}
```

<a id="geoprint"></a>

<a id="cmd-geoprint"></a>
##### `\GeoPrint`

**Cú pháp**

```latex
\GeoPrint[format=<format>,precision=<n>,field=<field>]{<id>}[<field>]
\GeoPrint[<print keys>]{<id>.<field>}
```

**Mô tả.** In tọa độ, phương trình hoặc trường dữ liệu của đối tượng ở dạng toán học, với định dạng `surd`, `frac`, `dec`, `raw`.

**Họ khóa:** [`fastgeo/print`](#keys-fastgeo-print). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value | Tùy chọn; mặc định rỗng. |
| 2 | objects | Chuỗi ID hoặc danh sách ID | Đối tượng cần xử lý; thứ tự điểm có ý nghĩa với dấu góc và đoạn thẳng. |
| 3 | field | Chuỗi | Tên trường; ưu tiên hơn field= và hậu tố id.field. |

**Ưu tiên trường:** đối số `[field]` cuối lệnh ghi đè khóa `field=`, khóa này ghi đè hậu tố trong `id.field`. Mặc định `format=surd`, `precision=4`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\GeoPrint[format=dec,precision=2]{A}[x]
\mbox{}
\end{document}
```

<a id="geoget"></a>

<a id="cmd-geoget"></a>
##### `\GeoGet`

**Cú pháp**

```latex
\GeoGet{id=<id>.<field>,format=<format>,precision=<n>,into=\macro}
```

**Mô tả.** Lấy kết quả đã định dạng và gán vào macro chỉ định bởi `into=\macro`; lệnh không trực tiếp in kết quả.

**Họ khóa:** [`fastgeo/get`](#keys-fastgeo-get). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | keys | Danh sách key–value | Khóa trong họ fastgeo/get; xem bảng khóa tương ứng. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\GeoGet{id=A.x,format=dec,precision=2,into=\result}
$\result$
\mbox{}
\end{document}
```

<a id="cmd-geotypeof"></a>
##### `\GeoTypeOf`

**Cú pháp**

```latex
\GeoTypeOf{<id>}
```

**Mô tả.** *(Expandable)* Trả về chuỗi kiểu nội bộ của đối tượng `<id>` (`point`, `line2d`, `line3d`, `plane`, `circle`, `sphere`, `triangle`, `conic`, `arc`, `sector`, `scalar`). Nếu `<id>` chưa tồn tại hoặc đã bị `\GeoScopeEnd` thu hồi, trả về chuỗi rỗng. Đây là một phần của **Public Backend Contract** giúp các gói vẽ và macro người dùng nhận diện kiểu chính xác mà không dùng duck-typing.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | id | Chuỗi | Tên định danh đối tượng cần truy vấn kiểu. |

**Kết quả:** Chuỗi kiểu thuần văn bản (có thể khai triển hoàn toàn).

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=O,pos={0,0}}\GeoCircle{id=K,center=O,radius=3}
Type of O: \GeoTypeOf{O}; Type of K: \GeoTypeOf{K}.
\end{document}
```

<a id="cmd-geoclipval"></a>
##### `\GeoClipVal`

**Cú pháp**

```latex
\GeoClipVal{xmin|ymin|xmax|ymax}
```

**Mô tả.** *(Expandable)* Trả về tọa độ biên tương ứng (`xmin`, `ymin`, `xmax` hoặc `ymax`) của hộp cắt `\GeoAutoClip` hiện hành trong phạm vi `tikzpicture`/`geofigure`. Dùng kết hợp với `\GeoIfClipActive` (ví dụ trong `\GeoDrawStraight` để cắt đường thẳng bằng thuật toán Liang–Barsky).

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | key | `xmin` \| `ymin` \| `xmax` \| `ymax` | Tên biên hộp cắt cần đọc. |

**Kết quả:** Số thực dạng văn bản (có thể khai triển).

**Ví dụ**

```latex
\documentclass{article}
\usepackage{tikz}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,3}}
\begin{tikzpicture}
  \GeoAutoClip[padding=1]{A,B}
  \node at (2,1.5) {$x \in [\GeoClipVal{xmin}, \GeoClipVal{xmax}]$};
\end{tikzpicture}
\end{document}
```

---

<a id="group-7"></a>
### 5.2. Kiểm tra Điều kiện (`\GeoIf...`) & Kiểm chứng Số (`\GeoAssert...`)

#### 7.1. Rẽ nhánh điều kiện (11 lệnh)

<a id="cmd-geoifdefined"></a>
##### `\GeoIfDefined`

**Cú pháp**

```latex
\GeoIfDefined{<id>}{<then>}{<else>}
\GeoIfDefined{<id>.<attr>}{<then>}{<else>}
```

**Mô tả.** Chạy nhánh then khi đối tượng tồn tại và các số xác định nó đều hữu hạn (không phải `nan`, không vô cực); với `<id>.<attr>`, khi thuộc tính đó tồn tại và hữu hạn. Lệnh **không bao giờ cảnh báo**: đây là phép thử mà lệnh vẽ phải làm trước khi viết một số vào `\draw`, nơi `nan` là lỗi cứng (`Unknown function nan`). Các số xác định theo loại: số `value`; đường tròn và mặt cầu `cx, cy, cz, r`; mặt phẳng `a, b, c, d`; đường thẳng 2D và tam giác `a, b, c`; đường thẳng 3D `x0, y0, z0, ux, uy, uz`; điểm `x, y, z`; đối tượng loại khác: chỉ cần tồn tại. Các tên `.d`, `.diam`, `.diameter` của đường tròn tính từ bán kính. Đối tượng con của tam giác "lean" chưa dựng sẽ được dựng khi hỏi.

Thuộc tính ổn định của từng loại đối tượng (hợp đồng giữa backend và các gói giao diện): `docs/api-conventions.md`, mục "Backend API".

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | id hoặc id.attr | Chuỗi | Đối tượng hoặc thuộc tính cần kiểm tra. |
| 2 | then | Mã LaTeX | Thực thi khi xác định. |
| 3 | else | Mã LaTeX | Thực thi khi không tồn tại hoặc không xác định. |

**Kết quả:** branch.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}
\GeoLine{id=L1,through={A,B}}\GeoLine{id=L2,through={A,B}}
\GeoPoint{id=X,type=intersection,of={L1,L2}}   % hai đường trùng nhau: X không xác định
\GeoIfDefined{A}{A defined}{A undefined}; \GeoIfDefined{X}{X defined}{X undefined}; \GeoIfDefined{X.x}{x defined}{x undefined}.
\end{document}
```

<a id="cmd-geoiftype"></a>
##### `\GeoIfType`

**Cú pháp**

```latex
\GeoIfType{<id>}{<type1>,<type2>,...}{<then>}{<else>}
```

**Mô tả.** Chạy nhánh `<then>` nếu đối tượng `<id>` tồn tại và có kiểu (`\GeoTypeOf{<id>}`) thuộc danh sách phân tách dấu phẩy `<type1>,<type2>,...` (ví dụ `circle,sphere` hoặc `line2d`); ngược lại chạy `<else>`. Nếu đối tượng là thành phần con của tam giác `lean` chưa dựng, lệnh tự động hiện thực hóa trước khi kiểm tra.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | id | Chuỗi | Tên định danh đối tượng cần kiểm tra kiểu. |
| 2 | types | Danh sách chuỗi (`clist`) | Một hoặc nhiều kiểu hợp lệ (`point`, `line2d`, `line3d`, `plane`, `circle`, `sphere`, `triangle`, `conic`, `arc`, `sector`, `scalar`). |
| 3 | then | Mã LaTeX | Thực thi khi kiểu đối tượng khớp. |
| 4 | else | Mã LaTeX | Thực thi khi không tồn tại hoặc không khớp kiểu. |

**Kết quả:** Nhánh điều kiện (`branch`).

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=O,pos={0,0}}\GeoCircle{id=K,center=O,radius=2}
\GeoIfType{K}{circle,sphere}{K là đường tròn/mặt cầu}{Khác}
\end{document}
```

<a id="cmd-geoifthemeson"></a>
##### `\GeoIfThemesOn`

**Cú pháp**

```latex
\GeoIfThemesOn{<then>}{<else>}
```

**Mô tả.** *(Expandable)* Kiểm tra công tắc `\GeoSetup{themes=true|false}` hiện hành. Chạy `<then>` khi hệ thống theme đang bật (mặc định ở `compat=2.3`), ngược lại chạy `<else>`. Được `fastgeo-draw.sty` sử dụng để đồng bộ việc tắt/bật theme với `fastgeo.sty`.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | then | Mã LaTeX | Thực thi khi `themes=true`. |
| 2 | else | Mã LaTeX | Thực thi khi `themes=false`. |

**Kết quả:** Nhánh điều kiện (`branch`, có thể khai triển).

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoSetup{themes=false}
\GeoIfThemesOn{Themes ON}{Themes OFF}
\end{document}
```

<a id="cmd-geoifclipactive"></a>
##### `\GeoIfClipActive`

**Cú pháp**

```latex
\GeoIfClipActive{<then>}{<else>}
```

**Mô tả.** Chạy `<then>` nếu `\GeoAutoClip` đã được gọi trong phạm vi hiện tại (có hộp cắt hoạt động với các giá trị đọc được qua `\GeoClipVal`), ngược lại chạy `<else>`. Trạng thái clip mang tính cục bộ trong nhóm `tikzpicture` / `geofigure`.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | then | Mã LaTeX | Thực thi khi có hộp clip hoạt động. |
| 2 | else | Mã LaTeX | Thực thi khi chưa gọi `\GeoAutoClip`. |

**Kết quả:** Nhánh điều kiện (`branch`).

**Ví dụ**

```latex
\documentclass{article}
\usepackage{tikz}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={3,2}}
\begin{tikzpicture}
  \GeoAutoClip{A,B}
  \GeoIfClipActive{\draw[dashed] (\GeoClipVal{xmin},\GeoClipVal{ymin}) rectangle (\GeoClipVal{xmax},\GeoClipVal{ymax});}{}
\end{tikzpicture}
\end{document}
```

<a id="geoassertcollinear"></a>

<a id="cmd-geoifcollinear"></a>
##### `\GeoIfCollinear`

**Cú pháp**

```latex
\GeoIfCollinear[tol=<t>]{A,B,C}{<then>}{<else>}
```

**Mô tả.** Chạy nhánh then khi ba điểm thẳng hàng trong dung sai; ngược lại chạy else.

**Số đối tượng (từ 2.3).** Giống các lệnh `\GeoAssert...`, mọi đối tượng trong danh sách đều được kiểm tra và số đối tượng được kiểm tra (trước 2.3 chỉ đọc 3, 4, 3 đối tượng đầu và bỏ qua phần còn lại, nên `\GeoIfCollinear{A,B,C,D}` vẫn đúng khi D lệch). Từ 3 điểm trở lên: ba điểm đầu được kiểm tra cùng nhau, rồi mỗi điểm còn lại cùng hai điểm đầu; tất cả phải thẳng hàng. Ít hơn 3 điểm: một cảnh báo và nhánh else. `\GeoSetup{compat=2.2}` (hoặc `assert-legacy=true`) quay về cách đọc cũ: đối tượng thừa bị bỏ qua, kèm một cảnh báo.

**Họ khóa:** [`fastgeo/pred`](#keys-fastgeo-pred). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value, tùy chọn | Dung sai tol; mặc định lấy GeoSetup. |
| 2 | objects | Danh sách ID | Các điểm/đường/đường tròn cần kiểm tra. |
| 3 | then | Mã LaTeX | Thực thi khi điều kiện đúng. |
| 4 | else | Mã LaTeX | Thực thi khi điều kiện sai, kể cả dữ liệu không xác định. |

**Kết quả:** branch.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=o,pos={0,0}}\GeoPoint{id=a,pos={1,1}}\GeoPoint{id=b,pos={2,2}}\GeoPoint{id=c,pos={2,3}}\GeoPoint{id=r,pos={1.0001,1}}
\GeoPoint{id=p,pos={1,0}}\GeoPoint{id=q,pos={0,1}}\GeoPoint{id=s,pos={4,1}}\GeoPoint{id=w,pos={-1,0}}
\GeoLine{id=lx,through={o,p}}\GeoLine{id=ly,through={o,q}}\GeoLine{id=lh,through={q,s}}\GeoLine{id=ld,through={o,a}}
\GeoCircle{id=K,center=o,radius=1}
\GeoIfCollinear[tol=1e-3]{o,a,r}{}{}
\GeoIfCollinear[tol=1e-9]{o,a,r}{}{}
\GeoAssertCollinear[print=false,status-out=stA]{o,a,b}                
\GeoAssertCollinear[print=false,status-out=stB,error-out=erB]{o,a,c}  
\GeoAssertOrthogonal[print=false,status-out=stC]{lx,ly}               
\GeoAssertConcurrent[print=false,status-out=stD]{lx,ly,ld}            
\GeoAssertTangent[print=false,status-out=stE]{lh,K}                   
\GeoAssertConcyclic[print=false,status-out=stF]{p,q,w,o}              
\noindent \GeoPrint{K}
\mbox{}
\end{document}
```

<a id="geoifconcyclic"></a>

<a id="cmd-geoifconcyclic"></a>
##### `\GeoIfConcyclic`

**Cú pháp**

```latex
\GeoIfConcyclic[tol=<t>]{A,B,C,D}{<then>}{<else>}
```

**Mô tả.** Chạy nhánh then khi bốn điểm cùng thuộc một đường tròn trong dung sai. Bốn điểm thẳng hàng không được xem là đồng viên.

**Số đối tượng (từ 2.3).** Giống các lệnh `\GeoAssert...`, mọi đối tượng trong danh sách đều được kiểm tra và số đối tượng được kiểm tra (trước 2.3 chỉ đọc 3, 4, 3 đối tượng đầu và bỏ qua phần còn lại, nên `\GeoIfCollinear{A,B,C,D}` vẫn đúng khi D lệch). Từ 4 điểm trở lên: bốn điểm đầu được kiểm tra cùng nhau, rồi mỗi điểm còn lại cùng ba điểm đầu; tất cả phải cùng nằm trên một đường tròn. Ít hơn 4 điểm: một cảnh báo và nhánh else. `\GeoSetup{compat=2.2}` (hoặc `assert-legacy=true`) quay về cách đọc cũ: đối tượng thừa bị bỏ qua, kèm một cảnh báo.

**Họ khóa:** [`fastgeo/pred`](#keys-fastgeo-pred). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value, tùy chọn | Dung sai tol; mặc định lấy GeoSetup. |
| 2 | objects | Danh sách ID | Các điểm/đường/đường tròn cần kiểm tra. |
| 3 | then | Mã LaTeX | Thực thi khi điều kiện đúng. |
| 4 | else | Mã LaTeX | Thực thi khi điều kiện sai, kể cả dữ liệu không xác định. |

**Kết quả:** branch.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={1,0}}
\GeoPoint{id=B,pos={0,1}}
\GeoPoint{id=C,pos={-1,0}}
\GeoPoint{id=D,pos={0,-1}}
\GeoIfConcyclic{A,B,C,D}{Yes}{No}
\mbox{}
\end{document}
```

<a id="geoifconcurrent"></a>

<a id="cmd-geoifconcurrent"></a>
##### `\GeoIfConcurrent`

**Cú pháp**

```latex
\GeoIfConcurrent[tol=<t>]{L1,L2,L3}{<then>}{<else>}
```

**Mô tả.** Chạy nhánh then khi ba đường đồng quy trong dung sai; hai đường trùng và đường thứ ba cũng được tính là đồng quy.

**Số đối tượng (từ 2.3).** Giống các lệnh `\GeoAssert...`, mọi đối tượng trong danh sách đều được kiểm tra và số đối tượng được kiểm tra (trước 2.3 chỉ đọc 3, 4, 3 đối tượng đầu và bỏ qua phần còn lại, nên `\GeoIfCollinear{A,B,C,D}` vẫn đúng khi D lệch). Từ 3 đường trở lên: mỗi đường còn lại được kiểm tra cùng hai đường đầu. Ít hơn 3 đường: một cảnh báo và nhánh else. `\GeoSetup{compat=2.2}` (hoặc `assert-legacy=true`) quay về cách đọc cũ: đối tượng thừa bị bỏ qua, kèm một cảnh báo.

**Họ khóa:** [`fastgeo/pred`](#keys-fastgeo-pred). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value, tùy chọn | Dung sai tol; mặc định lấy GeoSetup. |
| 2 | objects | Danh sách ID | Các điểm/đường/đường tròn cần kiểm tra. |
| 3 | then | Mã LaTeX | Thực thi khi điều kiện đúng. |
| 4 | else | Mã LaTeX | Thực thi khi điều kiện sai, kể cả dữ liệu không xác định. |

**Kết quả:** branch.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\GeoLine{id=L1,through={A,B}}
\GeoLine{id=L2,point=C,parallel-to=L1}
\GeoLine{id=L3,point=A,perp-to=L1}
\GeoIfConcurrent{L1,L2,L3}{Yes}{No}
\mbox{}
\end{document}
```

<a id="geoifparallel"></a>

<a id="cmd-geoifparallel"></a>
##### `\GeoIfParallel`

**Cú pháp**

```latex
\GeoIfParallel[tol=<t>]{L1,L2}{<then>}{<else>}
```

**Mô tả.** Chạy nhánh then khi hai đường song song hoặc trùng nhau trong dung sai.

**Số đối tượng (từ 2.3).** Giống các lệnh `\GeoAssert...`, mọi đối tượng trong danh sách đều được kiểm tra và số đối tượng được kiểm tra (trước 2.3 chỉ đọc 3, 4, 3 đối tượng đầu và bỏ qua phần còn lại, nên `\GeoIfCollinear{A,B,C,D}` vẫn đúng khi D lệch). Đúng hai đường; số khác là một cảnh báo và nhánh else. `\GeoSetup{compat=2.2}` (hoặc `assert-legacy=true`) quay về cách đọc cũ: đối tượng thừa bị bỏ qua, kèm một cảnh báo.

**Họ khóa:** [`fastgeo/pred`](#keys-fastgeo-pred). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value, tùy chọn | Dung sai tol; mặc định lấy GeoSetup. |
| 2 | objects | Danh sách ID | Các điểm/đường/đường tròn cần kiểm tra. |
| 3 | then | Mã LaTeX | Thực thi khi điều kiện đúng. |
| 4 | else | Mã LaTeX | Thực thi khi điều kiện sai, kể cả dữ liệu không xác định. |

**Kết quả:** branch.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\GeoLine{id=L1,through={A,B}}
\GeoLine{id=L2,point=C,parallel-to=L1}
\GeoLine{id=L3,point=A,perp-to=L1}
\GeoIfParallel{L1,L2}{Yes}{No}
\mbox{}
\end{document}
```

<a id="geoifperpendicular"></a>

<a id="cmd-geoifperpendicular"></a>
##### `\GeoIfPerpendicular`

**Cú pháp**

```latex
\GeoIfPerpendicular[tol=<t>]{L1,L2}{<then>}{<else>}
```

**Mô tả.** Chạy nhánh then khi hai đường vuông góc trong dung sai.

**Số đối tượng (từ 2.3).** Giống các lệnh `\GeoAssert...`, mọi đối tượng trong danh sách đều được kiểm tra và số đối tượng được kiểm tra (trước 2.3 chỉ đọc 3, 4, 3 đối tượng đầu và bỏ qua phần còn lại, nên `\GeoIfCollinear{A,B,C,D}` vẫn đúng khi D lệch). Đúng hai đường; số khác là một cảnh báo và nhánh else. `\GeoSetup{compat=2.2}` (hoặc `assert-legacy=true`) quay về cách đọc cũ: đối tượng thừa bị bỏ qua, kèm một cảnh báo.

**Họ khóa:** [`fastgeo/pred`](#keys-fastgeo-pred). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value, tùy chọn | Dung sai tol; mặc định lấy GeoSetup. |
| 2 | objects | Danh sách ID | Các điểm/đường/đường tròn cần kiểm tra. |
| 3 | then | Mã LaTeX | Thực thi khi điều kiện đúng. |
| 4 | else | Mã LaTeX | Thực thi khi điều kiện sai, kể cả dữ liệu không xác định. |

**Kết quả:** branch.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\GeoLine{id=L1,through={A,B}}
\GeoLine{id=L2,point=C,parallel-to=L1}
\GeoLine{id=L3,point=A,perp-to=L1}
\GeoIfPerpendicular{L1,L3}{Yes}{No}
\mbox{}
\end{document}
```

<a id="geoiftangent"></a>

<a id="cmd-geoiftangent"></a>
##### `\GeoIfTangent`

**Cú pháp**

```latex
\GeoIfTangent[tol=<t>]{L,K}{<then>}{<else>}
```

**Mô tả.** Chạy nhánh then khi một đường thẳng tiếp xúc một đường tròn trong dung sai.

**Số đối tượng (từ 2.3).** Giống các lệnh `\GeoAssert...`, mọi đối tượng trong danh sách đều được kiểm tra và số đối tượng được kiểm tra (trước 2.3 chỉ đọc 3, 4, 3 đối tượng đầu và bỏ qua phần còn lại, nên `\GeoIfCollinear{A,B,C,D}` vẫn đúng khi D lệch). Đúng hai đối tượng (đường và đường tròn, hoặc hai đường tròn); số khác là một cảnh báo và nhánh else. `\GeoSetup{compat=2.2}` (hoặc `assert-legacy=true`) quay về cách đọc cũ: đối tượng thừa bị bỏ qua, kèm một cảnh báo.

**Họ khóa:** [`fastgeo/pred`](#keys-fastgeo-pred). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value, tùy chọn | Dung sai tol; mặc định lấy GeoSetup. |
| 2 | objects | Danh sách ID | Các điểm/đường/đường tròn cần kiểm tra. |
| 3 | then | Mã LaTeX | Thực thi khi điều kiện đúng. |
| 4 | else | Mã LaTeX | Thực thi khi điều kiện sai, kể cả dữ liệu không xác định. |

**Kết quả:** branch.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\GeoCircle{id=K,center=A,r=2}
\GeoLine{id=L,horizontal=2}
\GeoIfTangent{L,K}{Yes}{No}
\mbox{}
\end{document}
```

<a id="geoifinside"></a>

<a id="cmd-geoifinside"></a>
##### `\GeoIfInside`

**Cú pháp**

```latex
\GeoIfInside[tol=<t>, strict=true|false]{P,A,B,C}{<then>}{<else>}
\GeoIfInside[tol=<t>, strict=true|false]{P}{A,B,C}{<then>}{<else>}
```

**Mô tả.** Chạy nhánh then khi điểm $P$ nằm trong tam giác $ABC$: các tọa độ trọng tâm của $P$ đều $\ge -\mathrm{tol}$ (biên được tính là trong; với `strict=true` đòi $>\mathrm{tol}$). Tam giác suy biến cho nhánh else và một cảnh báo.

Dạng danh sách `{P,A,B,C}` giống `\GeoAssertInside` và các phép thử khác; dạng `{P}{A,B,C}` (đối số đầu là một đối tượng) vẫn dùng được.

**Họ khóa:** [`fastgeo/predinside`](#keys-fastgeo-predinside). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value, tùy chọn | `tol` (mặc định lấy từ `\GeoSetup{tol=}`, ban đầu 1e-9), `strict`. |
| 2 | P | ID điểm | Điểm cần kiểm tra. |
| 3 | triangle | Danh sách 3 ID điểm | Ba đỉnh; hướng của tam giác không quan trọng. |
| 4 | then | Mã LaTeX | Thực thi khi điều kiện đúng. |
| 5 | else | Mã LaTeX | Thực thi khi điều kiện sai hoặc dữ liệu không xác định. |

**Kết quả:** branch.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={0,4}}
\GeoPoint{id=P,pos={1,1}}\GeoPoint{id=Q,pos={5,5}}\GeoPoint{id=E,pos={2,0}}
\GeoIfInside{P}{A,B,C}{P inside}{P outside}; \GeoIfInside{Q}{A,B,C}{Q inside}{Q outside};
\GeoIfInside{E}{A,B,C}{E on the edge: inside}{outside};
\GeoIfInside[strict=true]{E}{A,B,C}{inside}{E on the edge: not strictly inside}
\end{document}
```

<a id="geoifdefined"></a>


#### 7.2. Kiểm chứng định lý PASS/FAIL (14 lệnh)

<a id="cmd-geoassertcollinear"></a>
##### `\GeoAssertCollinear`

**Cú pháp**

```latex
\GeoAssertCollinear[print=false, tol=<t>, status-out=<name>, error-out=<id>]{A,B,C,...}
```

**Mô tả.** Đo sai số thẳng hàng của ba điểm hoặc nhiều hơn (mỗi điểm sau hai điểm đầu được so với đường thẳng qua hai điểm đó; sai số báo cáo là lớn nhất) và in PASS/FAIL, hoặc lưu kết quả theo các khóa đầu ra. Từ 2.3 mọi điểm trong danh sách đều được kiểm tra, ít hơn ba điểm là FAIL kèm cảnh báo; `compat=2.2` giữ cách đọc cũ (chỉ ba điểm đầu).

**Họ khóa:** [`fastgeo/assert`](#keys-fastgeo-assert). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value | Tùy chọn; mặc định rỗng. |
| 2 | objects/keys | Danh sách ID hoặc key–value | Danh sách đối tượng; có thể đưa khóa points/lines/objects trực tiếp. |

**Kết quả:** `PASS` / `FAIL`, the error.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=o,pos={0,0}}\GeoPoint{id=a,pos={1,1}}\GeoPoint{id=b,pos={2,2}}\GeoPoint{id=c,pos={2,3}}\GeoPoint{id=r,pos={1.0001,1}}
\GeoPoint{id=p,pos={1,0}}\GeoPoint{id=q,pos={0,1}}\GeoPoint{id=s,pos={4,1}}\GeoPoint{id=w,pos={-1,0}}
\GeoLine{id=lx,through={o,p}}\GeoLine{id=ly,through={o,q}}\GeoLine{id=lh,through={q,s}}\GeoLine{id=ld,through={o,a}}
\GeoCircle{id=K,center=o,radius=1}
\GeoIfCollinear[tol=1e-3]{o,a,r}{}{}
\GeoIfCollinear[tol=1e-9]{o,a,r}{}{}
\GeoAssertCollinear[print=false,status-out=stA]{o,a,b}                
\GeoAssertCollinear[print=false,status-out=stB,error-out=erB]{o,a,c}  
\GeoAssertOrthogonal[print=false,status-out=stC]{lx,ly}               
\GeoAssertConcurrent[print=false,status-out=stD]{lx,ly,ld}            
\GeoAssertTangent[print=false,status-out=stE]{lh,K}                   
\GeoAssertConcyclic[print=false,status-out=stF]{p,q,w,o}              
\noindent \GeoPrint{K}
\mbox{}
\end{document}
```

<a id="geoassertconcyclic"></a>

<a id="cmd-geoassertconcyclic"></a>
##### `\GeoAssertConcyclic`

**Cú pháp**

```latex
\GeoAssertConcyclic[<options>]{<argument 2>}
```

**Mô tả.** Đo sai số đồng viên của bốn điểm hoặc nhiều hơn: đường tròn đi qua ba điểm đầu, sai số là lớn nhất của |khoảng cách − bán kính| / bán kính trên các điểm còn lại. Ba điểm đầu thẳng hàng cho `nan` (FAIL) và một cảnh báo. Ít hơn bốn điểm là FAIL kèm cảnh báo; `compat=2.2` chỉ đọc bốn điểm đầu.

**Họ khóa:** [`fastgeo/assert`](#keys-fastgeo-assert). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value | Tùy chọn; mặc định rỗng. |
| 2 | objects/keys | Danh sách ID hoặc key–value | Danh sách đối tượng; có thể đưa khóa points/lines/objects trực tiếp. |

**Kết quả:** `PASS` / `FAIL`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=o,pos={0,0}}\GeoPoint{id=a,pos={1,1}}\GeoPoint{id=b,pos={2,2}}\GeoPoint{id=c,pos={2,3}}\GeoPoint{id=r,pos={1.0001,1}}
\GeoPoint{id=p,pos={1,0}}\GeoPoint{id=q,pos={0,1}}\GeoPoint{id=s,pos={4,1}}\GeoPoint{id=w,pos={-1,0}}
\GeoLine{id=lx,through={o,p}}\GeoLine{id=ly,through={o,q}}\GeoLine{id=lh,through={q,s}}\GeoLine{id=ld,through={o,a}}
\GeoCircle{id=K,center=o,radius=1}
\GeoIfCollinear[tol=1e-3]{o,a,r}{}{}
\GeoIfCollinear[tol=1e-9]{o,a,r}{}{}
\GeoAssertCollinear[print=false,status-out=stA]{o,a,b}                
\GeoAssertCollinear[print=false,status-out=stB,error-out=erB]{o,a,c}  
\GeoAssertOrthogonal[print=false,status-out=stC]{lx,ly}               
\GeoAssertConcurrent[print=false,status-out=stD]{lx,ly,ld}            
\GeoAssertTangent[print=false,status-out=stE]{lh,K}                   
\GeoAssertConcyclic[print=false,status-out=stF]{p,q,w,o}              
\noindent \GeoPrint{K}
\mbox{}
\end{document}
```

<a id="geoassertconcurrent"></a>

<a id="cmd-geoassertconcurrent"></a>
##### `\GeoAssertConcurrent`

**Cú pháp**

```latex
\GeoAssertConcurrent[<options>]{<argument 2>}
```

**Mô tả.** Đo sai số đồng quy của ba đường thẳng hoặc nhiều hơn (giao điểm của hai đường đầu, khoảng cách tới các đường còn lại). Ít hơn ba đường là FAIL kèm cảnh báo; `compat=2.2` chỉ đọc ba đường đầu.

**Họ khóa:** [`fastgeo/assert`](#keys-fastgeo-assert). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value | Tùy chọn; mặc định rỗng. |
| 2 | objects/keys | Danh sách ID hoặc key–value | Danh sách đối tượng; có thể đưa khóa points/lines/objects trực tiếp. |

**Kết quả:** `PASS` / `FAIL`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=o,pos={0,0}}\GeoPoint{id=a,pos={1,1}}\GeoPoint{id=b,pos={2,2}}\GeoPoint{id=c,pos={2,3}}\GeoPoint{id=r,pos={1.0001,1}}
\GeoPoint{id=p,pos={1,0}}\GeoPoint{id=q,pos={0,1}}\GeoPoint{id=s,pos={4,1}}\GeoPoint{id=w,pos={-1,0}}
\GeoLine{id=lx,through={o,p}}\GeoLine{id=ly,through={o,q}}\GeoLine{id=lh,through={q,s}}\GeoLine{id=ld,through={o,a}}
\GeoCircle{id=K,center=o,radius=1}
\GeoIfCollinear[tol=1e-3]{o,a,r}{}{}
\GeoIfCollinear[tol=1e-9]{o,a,r}{}{}
\GeoAssertCollinear[print=false,status-out=stA]{o,a,b}                
\GeoAssertCollinear[print=false,status-out=stB,error-out=erB]{o,a,c}  
\GeoAssertOrthogonal[print=false,status-out=stC]{lx,ly}               
\GeoAssertConcurrent[print=false,status-out=stD]{lx,ly,ld}            
\GeoAssertTangent[print=false,status-out=stE]{lh,K}                   
\GeoAssertConcyclic[print=false,status-out=stF]{p,q,w,o}              
\noindent \GeoPrint{K}
\mbox{}
\end{document}
```

<a id="geoassertorthogonal"></a>

<a id="cmd-geoassertorthogonal"></a>
##### `\GeoAssertOrthogonal`

**Cú pháp**

```latex
\GeoAssertOrthogonal[<options>]{<argument 2>}
```

**Mô tả.** Đo sai số vuông góc của hai đường thẳng (hoặc hai mặt phẳng, hai vectơ). Nhận đúng hai đối tượng: từ 2.3 số lượng khác là FAIL kèm cảnh báo.

**Họ khóa:** [`fastgeo/assert`](#keys-fastgeo-assert). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value | Tùy chọn; mặc định rỗng. |
| 2 | objects/keys | Danh sách ID hoặc key–value | Danh sách đối tượng; có thể đưa khóa points/lines/objects trực tiếp. |

**Kết quả:** `PASS` / `FAIL`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=o,pos={0,0}}\GeoPoint{id=a,pos={1,1}}\GeoPoint{id=b,pos={2,2}}\GeoPoint{id=c,pos={2,3}}\GeoPoint{id=r,pos={1.0001,1}}
\GeoPoint{id=p,pos={1,0}}\GeoPoint{id=q,pos={0,1}}\GeoPoint{id=s,pos={4,1}}\GeoPoint{id=w,pos={-1,0}}
\GeoLine{id=lx,through={o,p}}\GeoLine{id=ly,through={o,q}}\GeoLine{id=lh,through={q,s}}\GeoLine{id=ld,through={o,a}}
\GeoCircle{id=K,center=o,radius=1}
\GeoIfCollinear[tol=1e-3]{o,a,r}{}{}
\GeoIfCollinear[tol=1e-9]{o,a,r}{}{}
\GeoAssertCollinear[print=false,status-out=stA]{o,a,b}                
\GeoAssertCollinear[print=false,status-out=stB,error-out=erB]{o,a,c}  
\GeoAssertOrthogonal[print=false,status-out=stC]{lx,ly}               
\GeoAssertConcurrent[print=false,status-out=stD]{lx,ly,ld}            
\GeoAssertTangent[print=false,status-out=stE]{lh,K}                   
\GeoAssertConcyclic[print=false,status-out=stF]{p,q,w,o}              
\noindent \GeoPrint{K}
\mbox{}
\end{document}
```

<a id="geoasserttangent"></a>

<a id="cmd-geoasserttangent"></a>
##### `\GeoAssertTangent`

**Cú pháp**

```latex
\GeoAssertTangent[<options>]{<argument 2>}
```

**Mô tả.** Đo sai số tiếp xúc giữa đường thẳng và đường tròn, hoặc giữa hai đường tròn, rồi in hoặc lưu PASS/FAIL. Nhận đúng hai đối tượng: từ 2.3 số lượng khác là FAIL kèm cảnh báo.

**Họ khóa:** [`fastgeo/assert`](#keys-fastgeo-assert). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value | Tùy chọn; mặc định rỗng. |
| 2 | objects/keys | Danh sách ID hoặc key–value | Danh sách đối tượng; có thể đưa khóa points/lines/objects trực tiếp. |

**Kết quả:** `PASS` / `FAIL`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=o,pos={0,0}}\GeoPoint{id=a,pos={1,1}}\GeoPoint{id=b,pos={2,2}}\GeoPoint{id=c,pos={2,3}}\GeoPoint{id=r,pos={1.0001,1}}
\GeoPoint{id=p,pos={1,0}}\GeoPoint{id=q,pos={0,1}}\GeoPoint{id=s,pos={4,1}}\GeoPoint{id=w,pos={-1,0}}
\GeoLine{id=lx,through={o,p}}\GeoLine{id=ly,through={o,q}}\GeoLine{id=lh,through={q,s}}\GeoLine{id=ld,through={o,a}}
\GeoCircle{id=K,center=o,radius=1}
\GeoIfCollinear[tol=1e-3]{o,a,r}{}{}
\GeoIfCollinear[tol=1e-9]{o,a,r}{}{}
\GeoAssertCollinear[print=false,status-out=stA]{o,a,b}                
\GeoAssertCollinear[print=false,status-out=stB,error-out=erB]{o,a,c}  
\GeoAssertOrthogonal[print=false,status-out=stC]{lx,ly}               
\GeoAssertConcurrent[print=false,status-out=stD]{lx,ly,ld}            
\GeoAssertTangent[print=false,status-out=stE]{lh,K}                   
\GeoAssertConcyclic[print=false,status-out=stF]{p,q,w,o}              
\noindent \GeoPrint{K}
\mbox{}
\end{document}
```

<a id="geoassertparallel"></a>

<a id="cmd-geoassertparallel"></a>
##### `\GeoAssertParallel`

**Cú pháp**

```latex
\GeoAssertParallel[<options>]{L1,L2}
```

**Mô tả.** Đo sai số song song của hai đường thẳng (hoặc hai mặt phẳng): $|\vec u\times\vec v|/(|\vec u||\vec v|)$ với $\vec u,\vec v$ là hai vectơ chỉ phương (pháp tuyến). Hai đường trùng nhau cho PASS.

**Họ khóa:** [`fastgeo/assert`](#keys-fastgeo-assert). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value, tùy chọn | `tol` (mặc định 1e-7, sai số tương đối), `status-out`, `error-out`, `print` (mặc định true). |
| 2 | objects | Danh sách 2 ID | Hai đường thẳng (hoặc hai mặt phẳng) cùng loại. |

**Kết quả:** `PASS` / `FAIL`, sai số.

**Ghi chú.** Số đối tượng ngoài miền cho phép gây một cảnh báo và kết quả FAIL (`error-out` nhận `nan`); `compat=2.2` giữ cách đọc cũ cho `Collinear`/`Concyclic`/`Concurrent`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=O,pos={0,0}}\GeoPoint{id=P,pos={1,2}}\GeoPoint{id=Q,pos={0,1}}\GeoPoint{id=R,pos={1,3}}
\GeoLine{id=L1,through={O,P}}\GeoLine{id=L2,through={Q,R}}
\GeoAssertParallel{L1,L2}
\end{document}
```

<a id="geoassertmidpoint"></a>

<a id="cmd-geoassertmidpoint"></a>
##### `\GeoAssertMidpoint`

**Cú pháp**

```latex
\GeoAssertMidpoint[<options>]{M,A,B}
```

**Mô tả.** Kiểm tra $M$ là trung điểm của $AB$. Sai số là $|M-(A+B)/2|$ chia cho lớn nhất của $|AB|,|MA|,|MB|$; ba điểm trùng nhau cho PASS.

**Họ khóa:** [`fastgeo/assert`](#keys-fastgeo-assert). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value, tùy chọn | `tol` (mặc định 1e-7, sai số tương đối), `status-out`, `error-out`, `print` (mặc định true). |
| 2 | objects | Danh sách 3 ID điểm | Thứ tự $M, A, B$. |

**Kết quả:** `PASS` / `FAIL`, sai số.

**Ghi chú.** Số đối tượng ngoài miền cho phép gây một cảnh báo và kết quả FAIL (`error-out` nhận `nan`); `compat=2.2` giữ cách đọc cũ cho `Collinear`/`Concyclic`/`Concurrent`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,2}}\GeoPoint{id=M,pos={2,1}}
\GeoAssertMidpoint{M,A,B}
\end{document}
```

<a id="geoassertequaldistances"></a>

<a id="cmd-geoassertequaldistances"></a>
##### `\GeoAssertEqualDistances`

**Cú pháp**

```latex
\GeoAssertEqualDistances[<options>]{A,B,C,D,...}
```

**Mô tả.** Kiểm tra các đoạn lấy theo cặp bằng nhau: $|AB|=|CD|=\dots$ Sai số là lớn nhất của $|d_i-d_1|/\max(d_i,d_1)$ (0 khi cả hai bằng 0). Số điểm phải chẵn và không ít hơn bốn.

**Họ khóa:** [`fastgeo/assert`](#keys-fastgeo-assert). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value, tùy chọn | `tol` (mặc định 1e-7, sai số tương đối), `status-out`, `error-out`, `print` (mặc định true). |
| 2 | objects | Danh sách ID điểm, số chẵn | Các cặp $(A,B),(C,D),\dots$. |

**Kết quả:** `PASS` / `FAIL`, sai số.

**Ghi chú.** Số đối tượng ngoài miền cho phép gây một cảnh báo và kết quả FAIL (`error-out` nhận `nan`); `compat=2.2` giữ cách đọc cũ cho `Collinear`/`Concyclic`/`Concurrent`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=O,pos={0,0}}\GeoPoint{id=P,pos={3,4}}\GeoPoint{id=Q,pos={5,0}}\GeoPoint{id=R,pos={0,-5}}
\GeoAssertEqualDistances{O,P,O,Q,O,R}
\end{document}
```

<a id="geoassertbisector"></a>

<a id="cmd-geoassertbisector"></a>
##### `\GeoAssertBisector`

**Cú pháp**

```latex
\GeoAssertBisector[<options>]{P,A,B,C}
```

**Mô tả.** Kiểm tra đường thẳng $AP$ là phân giác trong của góc $BAC$: sai số là $|\angle BAP-\angle PAC|/\pi$, nên phân giác ngoài cho $1/2$. Tia đối của phân giác trong cũng cho PASS; một cạnh dài 0 cho `nan` (FAIL) và cảnh báo.

**Họ khóa:** [`fastgeo/assert`](#keys-fastgeo-assert). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value, tùy chọn | `tol` (mặc định 1e-7, sai số tương đối), `status-out`, `error-out`, `print` (mặc định true). |
| 2 | objects | Danh sách 4 ID điểm | Thứ tự $P, A, B, C$ (đỉnh là $A$). |

**Kết quả:** `PASS` / `FAIL`, sai số.

**Ghi chú.** Số đối tượng ngoài miền cho phép gây một cảnh báo và kết quả FAIL (`error-out` nhận `nan`); `compat=2.2` giữ cách đọc cũ cho `Collinear`/`Concyclic`/`Concurrent`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={1,0}}\GeoPoint{id=C,pos={0,1}}\GeoPoint{id=P,pos={1,1}}
\GeoAssertBisector{P,A,B,C}
\end{document}
```

<a id="geoassertsupplementary"></a>

<a id="cmd-geoassertsupplementary"></a>
##### `\GeoAssertSupplementary`

**Cú pháp**

```latex
\GeoAssertSupplementary[<options>]{A,B,C,D,E,F}
```

**Mô tả.** Kiểm tra $\angle ABC+\angle DEF=180^\circ$ (đỉnh là điểm thứ hai và thứ năm). Sai số là $|\angle ABC+\angle DEF-\pi|/\pi$; một cạnh dài 0 cho `nan` (FAIL).

**Họ khóa:** [`fastgeo/assert`](#keys-fastgeo-assert). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value, tùy chọn | `tol` (mặc định 1e-7, sai số tương đối), `status-out`, `error-out`, `print` (mặc định true). |
| 2 | objects | Danh sách 6 ID điểm | $A,B,C$ rồi $D,E,F$. |

**Kết quả:** `PASS` / `FAIL`, sai số.

**Ghi chú.** Số đối tượng ngoài miền cho phép gây một cảnh báo và kết quả FAIL (`error-out` nhận `nan`); `compat=2.2` giữ cách đọc cũ cho `Collinear`/`Concyclic`/`Concurrent`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={1,0}}\GeoPoint{id=B,pos={0,0}}\GeoPoint{id=C,pos={0,1}}
\GeoPoint{id=D,pos={11,0}}\GeoPoint{id=E,pos={10,0}}\GeoPoint{id=F,pos={10,1}}
\GeoAssertSupplementary{A,B,C,D,E,F}
\end{document}
```

<a id="geoassertpower"></a>

<a id="cmd-geoassertpower"></a>
##### `\GeoAssertPower`

**Cú pháp**

```latex
\GeoAssertPower[<options>]{P,K,value}
```

**Mô tả.** Kiểm tra phương tích của $P$ đối với đường tròn phẳng $K$ bằng số `value`: sai số $|\mathrm{pow}-v|/\max(|\mathrm{pow}|,|v|,r^2)$.

**Họ khóa:** [`fastgeo/assert`](#keys-fastgeo-assert). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value, tùy chọn | `tol` (mặc định 1e-7, sai số tương đối), `status-out`, `error-out`, `print` (mặc định true). |
| 2 | objects | 3 phần tử | ID điểm, ID đường tròn, rồi một số (biểu thức l3fp). |

**Kết quả:** `PASS` / `FAIL`, sai số.

**Ghi chú.** Số đối tượng ngoài miền cho phép gây một cảnh báo và kết quả FAIL (`error-out` nhận `nan`); `compat=2.2` giữ cách đọc cũ cho `Collinear`/`Concyclic`/`Concurrent`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=O,pos={0,0}}\GeoPoint{id=P,pos={3,0}}\GeoCircle{id=K,center=O,radius=2}
\GeoAssertPower{P,K,5}
\end{document}
```

<a id="geoassertequalpower"></a>

<a id="cmd-geoassertequalpower"></a>
##### `\GeoAssertEqualPower`

**Cú pháp**

```latex
\GeoAssertEqualPower[<options>]{P,K,Q,L}
```

**Mô tả.** Kiểm tra phương tích của $P$ đối với $K$ bằng phương tích của $Q$ đối với $L$ (đường tròn phẳng).

**Họ khóa:** [`fastgeo/assert`](#keys-fastgeo-assert). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value, tùy chọn | `tol` (mặc định 1e-7, sai số tương đối), `status-out`, `error-out`, `print` (mặc định true). |
| 2 | objects | Danh sách 4 ID | Điểm, đường tròn, điểm, đường tròn. |

**Kết quả:** `PASS` / `FAIL`, sai số.

**Ghi chú.** Số đối tượng ngoài miền cho phép gây một cảnh báo và kết quả FAIL (`error-out` nhận `nan`); `compat=2.2` giữ cách đọc cũ cho `Collinear`/`Concyclic`/`Concurrent`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=O,pos={0,0}}\GeoPoint{id=P,pos={3,0}}\GeoPoint{id=Q,pos={0,3}}\GeoCircle{id=K,center=O,radius=2}
\GeoAssertEqualPower{P,K,Q,K}
\end{document}
```

<a id="geoassertbetween"></a>

<a id="cmd-geoassertbetween"></a>
##### `\GeoAssertBetween`

**Cú pháp**

```latex
\GeoAssertBetween[<options>]{A,M,B}
```

**Mô tả.** Kiểm tra $M$ thuộc đoạn $AB$: sai số là $\max(|\vec{AM}\times\vec{AB}|/|AB|^2,\,-t,\,t-1,\,0)$ với $t=\vec{AM}\cdot\vec{AB}/|AB|^2$. Nếu $A=B$ sai số là 0 khi $M=A$, ngược lại là 1.

**Họ khóa:** [`fastgeo/assert`](#keys-fastgeo-assert). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value, tùy chọn | `tol` (mặc định 1e-7, sai số tương đối), `status-out`, `error-out`, `print` (mặc định true). |
| 2 | objects | Danh sách 3 ID điểm | Thứ tự $A, M, B$. |

**Kết quả:** `PASS` / `FAIL`, sai số.

**Ghi chú.** Số đối tượng ngoài miền cho phép gây một cảnh báo và kết quả FAIL (`error-out` nhận `nan`); `compat=2.2` giữ cách đọc cũ cho `Collinear`/`Concyclic`/`Concurrent`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=M,pos={1,0}}
\GeoAssertBetween{A,M,B}
\end{document}
```

<a id="geoassertinside"></a>

<a id="cmd-geoassertinside"></a>
##### `\GeoAssertInside`

**Cú pháp**

```latex
\GeoAssertInside[<options>]{P,A,B,C}
```

**Mô tả.** Kiểm tra $P$ nằm trong (hoặc trên biên) tam giác $ABC$: sai số là $\max(0,-\min\lambda_i)$ với $\lambda_i$ là các tọa độ trọng tâm của $P$. Tam giác suy biến cho `nan` (FAIL).

**Họ khóa:** [`fastgeo/assert`](#keys-fastgeo-assert). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value, tùy chọn | `tol` (mặc định 1e-7, sai số tương đối), `status-out`, `error-out`, `print` (mặc định true). |
| 2 | objects | Danh sách 4 ID điểm | Thứ tự $P, A, B, C$. |

**Kết quả:** `PASS` / `FAIL`, sai số.

**Ghi chú.** Số đối tượng ngoài miền cho phép gây một cảnh báo và kết quả FAIL (`error-out` nhận `nan`); `compat=2.2` giữ cách đọc cũ cho `Collinear`/`Concyclic`/`Concurrent`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={0,4}}\GeoPoint{id=P,pos={1,1}}
\GeoAssertInside{P,A,B,C}
\end{document}
```

---

<a id="sec-6-drivers"></a>
## 6. Tầng Trình bày, Khảo thí & Đồ họa (`drivers/fastgeo-draw.sty`)

<a id="group-9"></a>
### 6.1. Xuất TikZ Cốt lõi & Gói Vẽ Cấp cao (`fastgeo-draw.sty`)

#### 9.1. Lệnh vẽ & trình bày tích hợp trong `fastgeo.sty`

<a id="cmd-geoexportcoords"></a>
##### `\GeoExportCoords`

**Cú pháp**

```latex
\GeoExportCoords[projection=ortho|isometric|cabinet|cavalier|perspective, view={<theta>,<phi>}, angle=<a>, foreshorten=<k>, scale=<s>, distance=<d>, target={<x>,<y>,<z>}, axes=xy-depth|x-horizontal]{<P1>,<P2>,...}
```

**Mô tả.** Xuất tọa độ, macro và đường dẫn TikZ cho danh sách đối tượng; các điểm 3D được chiếu lên mặt phẳng theo cấu hình. Không tự vẽ toàn bộ hình.

**Họ khóa:** [`fastgeo/tikz`](#keys-fastgeo-tikz). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value | Tùy chọn; mặc định rỗng. |
| 2 | objects | Chuỗi ID hoặc danh sách ID | Đối tượng cần xử lý; thứ tự điểm có ý nghĩa với dấu góc và đoạn thẳng. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{tikz}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}
\GeoPoint{id=B,pos={4,0}}
\GeoPoint{id=C,pos={1,3}}
\GeoPoint{id=P,pos={2,1}}
\begin{tikzpicture}
\GeoExportCoords{A,B,C,P}
\draw (A)--(B)--(C)--cycle;
\end{tikzpicture}
\mbox{}
\end{document}
```

<a id="geoactivatelayers"></a>

<a id="cmd-geoactivatelayers"></a>
##### `\GeoActivateLayers`

**Cú pháp**

```latex
\GeoActivateLayers
```

**Mô tả.** Kích hoạt thứ tự lớp TikZ geo-fill, geo-grid, main, geo-main, geo-nodes và các style lớp tương ứng.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| — | — | Không có | Lệnh không nhận đối số. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{tikz}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={4,3}}\GeoPoint{id=D,pos={0,3}}
\GeoActivateLayers
\begin{tikzpicture}[scale=0.8]
\GeoExportCoords{A,B,C,D}
\GeoAutoClip{A,B,C,D}
\draw (A)--(B)--(C)--(D)--cycle;
\GeoDrawLine[overshoot=0.8]{A,C}
\GeoMarkRightAngle[size=0.3]{A,B,C}
\GeoMarkAngle[radius=0.6,label=$\alpha$]{B,A,C}
\GeoMarkEqualSegments[ticks=2]{A,D,B,C}
\GeoAutoLabel{A,B,C,D}
\end{tikzpicture}
\mbox{}
\end{document}
```

<a id="geoautoclip"></a>

<a id="cmd-geoautoclip"></a>
##### `\GeoAutoClip`

**Cú pháp**

```latex
\GeoAutoClip[<clip keys>, <TikZ opts>]
\GeoAutoClip[<clip keys>, <TikZ opts>]{<object-id>,...}
```

**Mô tả.** Thiết lập miền cắt theo bounding box của các điểm, đường tròn hoặc tam giác và phần đệm. Nhận thêm một nhóm `{danh sách}` nếu có; khi không có đối tượng dùng miền dự phòng $[-6,6]^2$. Ngoài khóa `style=`, mọi tùy chọn TikZ không thuộc `fastgeo/auto clip` (như `draw, dashed, gray`) được chuyển thẳng vào lệnh vẽ khung (khi `draw=true`). Hộp cắt hình học được lưu cục bộ và truy vấn qua `\GeoIfClipActive` / `\GeoClipVal{xmin|ymin|xmax|ymax}` (tự động kích hoạt cắt đường thẳng Liang–Barsky cho `\GeoDrawStraight`); truyền `label-margin=<dim>` (vd `label-margin=6mm`) để nới riêng hình chữ nhật `\clip` bảo vệ nhãn ở sát biên mà không làm thay đổi biên hình học.

**Thêm ở 2.3:** `fit-width=<dim>` / `fit-height=<dim>` đặt đơn vị `x`, `y` của hình để hộp cắt (kể cả đệm) có kích thước đó (nếu có cả hai, lấy đơn vị nhỏ hơn; gọi trước khi vẽ); `outlier-factor=<f>` bỏ khỏi hộp các điểm xa hơn $f$ lần khoảng cách trung vị tới điểm trung vị, `outlier-arrows=true` vẽ mũi tên ở biên về phía các điểm đó, `outlier-style` là kiểu mũi tên.

**Điểm không hợp lệ (từ 2.3).** Sai số lượng điểm, đối tượng không tồn tại hoặc tọa độ không xác định (`nan`) chỉ cho một cảnh báo và điểm (hoặc ký hiệu) đó bị bỏ qua; trước đó ký hiệu được vẽ tại (0,0), còn `\GeoAutoLabel` và `\GeoAutoClip` làm TeX dừng với "Invalid operation fp_to_decimal(nan)". Điểm không xác định bị bỏ khỏi khung. 

**Họ khóa:** [`fastgeo/auto clip`](#keys-fastgeo-auto-clip). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value hoặc danh sách ID, tùy chọn | Khóa clip hoặc danh sách focus dạng ngắn. |
| 2 | objects | Danh sách ID, có thể bỏ cả nhóm | Nếu có, thay danh sách focus trong options. |

**Kết quả:** a `\clip`.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{tikz}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={4,3}}\GeoPoint{id=D,pos={0,3}}
\GeoActivateLayers
\begin{tikzpicture}[scale=0.8]
\GeoExportCoords{A,B,C,D}
\GeoAutoClip{A,B,C,D}
\draw (A)--(B)--(C)--(D)--cycle;
\GeoDrawLine[overshoot=0.8]{A,C}
\GeoMarkRightAngle[size=0.3]{A,B,C}
\GeoMarkAngle[radius=0.6,label=$\alpha$]{B,A,C}
\GeoMarkEqualSegments[ticks=2]{A,D,B,C}
\GeoAutoLabel{A,B,C,D}
\end{tikzpicture}
\mbox{}
\end{document}
```

<a id="geoautolabel"></a>

<a id="cmd-geoautolabel"></a>
##### `\GeoAutoLabel`

**Cú pháp**

```latex
\GeoAutoLabel[distance=<d>, distance-mode=auto|screen|coord, labels={A=$A_0$,...}, leader=true, leader-style=<tikz>, avoid={<L1>,...}, avoid-circles={<K1>,...}, <TikZ opts>]{<P1>,<P2>,...}
```

**Mô tả.** Tự đặt nhãn điểm theo hướng tránh tâm cụm điểm (hoặc tâm hộp `\GeoAutoClip` khi chỉ truyền 1 điểm đơn lẻ) và các đường/đường tròn được chỉ định. Khi `distance` có đơn vị TeX (mặc định `3.5mm`) và `distance-mode=auto` (hoặc `screen`), nhãn dịch chuyển theo **hệ tọa độ giấy (screen-space)** nên khoảng cách hiển thị không bị méo theo `scale=` hay `fit-width=`. Hỗ trợ ghi đè nội dung từng nhãn qua `labels={A=$A_0$, P=$P^*$}`, bật đường dẫn `leader=true`, và truyền trực tiếp `<TikZ opts>`.

**Điểm không hợp lệ (từ 2.3).** Sai số lượng điểm, đối tượng không tồn tại hoặc tọa độ không xác định (`nan`) chỉ cho một cảnh báo và điểm (hoặc ký hiệu) đó bị bỏ qua; trước đó ký hiệu được vẽ tại (0,0), còn `\GeoAutoLabel` và `\GeoAutoClip` làm TeX dừng với "Invalid operation fp_to_decimal(nan)". Điểm không xác định không có nhãn. 

**Họ khóa:** [`fastgeo/auto label`](#keys-fastgeo-auto-label). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value | Tùy chọn; mặc định rỗng. |
| 2 | objects | Chuỗi ID hoặc danh sách ID | Đối tượng cần xử lý; thứ tự điểm có ý nghĩa với dấu góc và đoạn thẳng. |

**Kết quả:** TikZ nodes.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{tikz}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={4,3}}\GeoPoint{id=D,pos={0,3}}
\GeoActivateLayers
\begin{tikzpicture}[scale=0.8]
\GeoExportCoords{A,B,C,D}
\GeoAutoClip{A,B,C,D}
\draw (A)--(B)--(C)--(D)--cycle;
\GeoDrawLine[overshoot=0.8]{A,C}
\GeoMarkRightAngle[size=0.3]{A,B,C}
\GeoMarkAngle[radius=0.6,label=$\alpha$]{B,A,C}
\GeoMarkEqualSegments[ticks=2]{A,D,B,C}
\GeoAutoLabel{A,B,C,D}
\end{tikzpicture}
\mbox{}
\end{document}
```

<a id="geodrawline"></a>

<a id="cmd-geodrawline"></a>
##### `\GeoDrawLine`

**Cú pháp**

```latex
\GeoDrawLine[length=<d>, <TikZ opts>]{<L>}
\GeoDrawLine[extend=<d>, overshoot=<d>, <TikZ opts>]{<A>,<B>}
```

**Mô tả.** Hỗ trợ **Smart Dispatch**:
- Khi truyền **1 đối tượng đường thẳng `line2d`** (`{L}`): vẽ đường thẳng đi qua điểm mốc `(x0, y0)` kéo dài `length` về mỗi phía (mặc định `length=8`).
- Khi truyền **2 điểm** (`{A,B}`, chế độ tương thích cũ): vẽ đoạn qua hai điểm và kéo dài thêm `extend=` (hoặc alias `overshoot=`) ở mỗi đầu.

Mọi tùy chọn TikZ truyền trực tiếp (như `red, dashed, thick`) được chuyển thẳng vào `\draw` (khóa `style=` vẫn giữ làm alias tương thích).

**Điểm không hợp lệ (từ 2.3).** Sai số lượng điểm, đối tượng không tồn tại hoặc tọa độ không xác định (`nan`) chỉ cho một cảnh báo và điểm (hoặc ký hiệu) đó bị bỏ qua; trước đó ký hiệu được vẽ tại (0,0), còn `\GeoAutoLabel` và `\GeoAutoClip` làm TeX dừng với "Invalid operation fp_to_decimal(nan)". Cần đúng 2 điểm. 

**Họ khóa:** [`fastgeo/draw line`](#keys-fastgeo-draw-line). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value | Tùy chọn; mặc định rỗng. |
| 2 | objects | Chuỗi ID hoặc danh sách ID | Đối tượng cần xử lý; thứ tự điểm có ý nghĩa với dấu góc và đoạn thẳng. |

**Kết quả:** a path.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{tikz}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={4,3}}\GeoPoint{id=D,pos={0,3}}
\GeoActivateLayers
\begin{tikzpicture}[scale=0.8]
\GeoExportCoords{A,B,C,D}
\GeoAutoClip{A,B,C,D}
\draw (A)--(B)--(C)--(D)--cycle;
\GeoDrawLine[overshoot=0.8]{A,C}
\GeoMarkRightAngle[size=0.3]{A,B,C}
\GeoMarkAngle[radius=0.6,label=$\alpha$]{B,A,C}
\GeoMarkEqualSegments[ticks=2]{A,D,B,C}
\GeoAutoLabel{A,B,C,D}
\end{tikzpicture}
\mbox{}
\end{document}
```

<a id="geomarkrightangle"></a>

<a id="cmd-geomarkrightangle"></a>
##### `\GeoMarkRightAngle`

**Cú pháp**

```latex
\GeoMarkRightAngle[size=<s>, fill=<colour>, <TikZ opts>]{<A>,<B>,<C>}
```

**Mô tả.** Vẽ dấu vuông tại điểm giữa (`B`) của danh sách ba điểm. Hỗ trợ truyền trực tiếp `<TikZ opts>` (bên cạnh alias `style=`), và `size=` nhận cả đơn vị tọa độ (vd `0.3`) lẫn đơn vị TeX (`pt`/`mm`/`cm`, vd `size=8pt`).

**Điểm không hợp lệ (từ 2.3).** Sai số lượng điểm, đối tượng không tồn tại hoặc tọa độ không xác định (`nan`) chỉ cho một cảnh báo và điểm (hoặc ký hiệu) đó bị bỏ qua; trước đó ký hiệu được vẽ tại (0,0), còn `\GeoAutoLabel` và `\GeoAutoClip` làm TeX dừng với "Invalid operation fp_to_decimal(nan)". Cần đúng 3 điểm. 

**Họ khóa:** [`fastgeo/mark right angle`](#keys-fastgeo-mark-right-angle). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value | Tùy chọn; mặc định rỗng. |
| 2 | objects | Chuỗi ID hoặc danh sách ID | Đối tượng cần xử lý; thứ tự điểm có ý nghĩa với dấu góc và đoạn thẳng. |

**Kết quả:** a path.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{tikz}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={4,3}}\GeoPoint{id=D,pos={0,3}}
\GeoActivateLayers
\begin{tikzpicture}[scale=0.8]
\GeoExportCoords{A,B,C,D}
\GeoAutoClip{A,B,C,D}
\draw (A)--(B)--(C)--(D)--cycle;
\GeoDrawLine[overshoot=0.8]{A,C}
\GeoMarkRightAngle[size=0.3]{A,B,C}
\GeoMarkAngle[radius=0.6,label=$\alpha$]{B,A,C}
\GeoMarkEqualSegments[ticks=2]{A,D,B,C}
\GeoAutoLabel{A,B,C,D}
\end{tikzpicture}
\mbox{}
\end{document}
```

<a id="geomarkangle"></a>

<a id="cmd-geomarkangle"></a>
##### `\GeoMarkAngle`

**Cú pháp**

```latex
\GeoMarkAngle[radius=<r>, arcs=<n>, label=<text>, <TikZ opts>]{<B>,<A>,<C>}
```

**Mô tả.** Vẽ một hoặc nhiều cung đánh dấu góc; điểm ở giữa danh sách là đỉnh. Có thể đặt nhãn và truyền trực tiếp tùy chọn TikZ (bên cạnh alias `style=`).

**Điểm không hợp lệ (từ 2.3).** Sai số lượng điểm, đối tượng không tồn tại hoặc tọa độ không xác định (`nan`) chỉ cho một cảnh báo và điểm (hoặc ký hiệu) đó bị bỏ qua; trước đó ký hiệu được vẽ tại (0,0), còn `\GeoAutoLabel` và `\GeoAutoClip` làm TeX dừng với "Invalid operation fp_to_decimal(nan)". Cần đúng 3 điểm. 

**Họ khóa:** [`fastgeo/mark angle`](#keys-fastgeo-mark-angle). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value | Tùy chọn; mặc định rỗng. |
| 2 | objects | Chuỗi ID hoặc danh sách ID | Đối tượng cần xử lý; thứ tự điểm có ý nghĩa với dấu góc và đoạn thẳng. |

**Kết quả:** a path.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{tikz}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={4,3}}\GeoPoint{id=D,pos={0,3}}
\GeoActivateLayers
\begin{tikzpicture}[scale=0.8]
\GeoExportCoords{A,B,C,D}
\GeoAutoClip{A,B,C,D}
\draw (A)--(B)--(C)--(D)--cycle;
\GeoDrawLine[overshoot=0.8]{A,C}
\GeoMarkRightAngle[size=0.3]{A,B,C}
\GeoMarkAngle[radius=0.6,label=$\alpha$]{B,A,C}
\GeoMarkEqualSegments[ticks=2]{A,D,B,C}
\GeoAutoLabel{A,B,C,D}
\end{tikzpicture}
\mbox{}
\end{document}
```

<a id="geomarkequalsegments"></a>

<a id="cmd-geomarkequalsegments"></a>
##### `\GeoMarkEqualSegments`

**Cú pháp**

```latex
\GeoMarkEqualSegments[ticks=<n>, size=<s>, gap=<g>, <TikZ opts>]{<A>,<B>,<C>,<D>,...}
```

**Mô tả.** Vẽ các vạch bằng nhau ở giữa những đoạn lấy theo từng cặp điểm liên tiếp. Hỗ trợ truyền trực tiếp `<TikZ opts>` (bên cạnh alias `style=`), và `size=` nhận cả đơn vị tọa độ lẫn đơn vị TeX (`pt`/`mm`/`cm`).

**Điểm không hợp lệ (từ 2.3).** Sai số lượng điểm, đối tượng không tồn tại hoặc tọa độ không xác định (`nan`) chỉ cho một cảnh báo và điểm (hoặc ký hiệu) đó bị bỏ qua; trước đó ký hiệu được vẽ tại (0,0), còn `\GeoAutoLabel` và `\GeoAutoClip` làm TeX dừng với "Invalid operation fp_to_decimal(nan)". Cần số chẵn các điểm (từ 2); mỗi cặp được kiểm tra riêng. 

**Họ khóa:** [`fastgeo/mark equal segments`](#keys-fastgeo-mark-equal-segments). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value | Tùy chọn; mặc định rỗng. |
| 2 | objects | Chuỗi ID hoặc danh sách ID | Đối tượng cần xử lý; thứ tự điểm có ý nghĩa với dấu góc và đoạn thẳng. |

**Kết quả:** paths.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{tikz}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={4,3}}\GeoPoint{id=D,pos={0,3}}
\GeoActivateLayers
\begin{tikzpicture}[scale=0.8]
\GeoExportCoords{A,B,C,D}
\GeoAutoClip{A,B,C,D}
\draw (A)--(B)--(C)--(D)--cycle;
\GeoDrawLine[overshoot=0.8]{A,C}
\GeoMarkRightAngle[size=0.3]{A,B,C}
\GeoMarkAngle[radius=0.6,label=$\alpha$]{B,A,C}
\GeoMarkEqualSegments[ticks=2]{A,D,B,C}
\GeoAutoLabel{A,B,C,D}
\end{tikzpicture}
\mbox{}
\end{document}
```

<a id="text"></a>


#### 9.2. Gói Vẽ Cấp cao & Hệ thống Theme (`fastgeo-draw.sty` v2.0.0)

> **Lưu ý nâng cấp v2.0.0:** Kể từ `fastgeo-draw v2.0.0`, toàn bộ hệ thống vẽ hình và theme được thiết kế lại theo chuẩn **Clean-Slate `100% kebab-case`** (25 lệnh thống nhất trong 5 nhóm, 5 preset `default | exam | textbook | slide | blueprint`, đơn vị giấy TeX cho `\GeoMark*` theo `\pgf@xx`, không dùng `style=`). Xem đặc tả đầy đủ tại [api-003_fastgeo-draw-theme-api.md](../design/design-001_2026-11-19_fastgeo-draw-theme-api.md) và 3 ví dụ mẫu trong `examples/v2_*.tex`.

<a id="cmd-geofigure"></a>
##### Môi trường `geofigure`

- **Cú pháp:** `\begin{geofigure}[theme=<tên>, layers=true|false, projection=<proj>, view={<az>,<el>}, axes=<mode>, <tùy chọn tikzpicture>] ... \end{geofigure}`
- **Họ khóa:** [`geodraw/figure`](#keys-geodraw-figure) (`theme=`, `layers=`, `projection=`, `view=`, `axes=`; mọi khóa khác chuyển thẳng vào `tikzpicture`).
- **Hành vi:** Tự động chạy `\GeoSetupPush` + `\GeoScopeBegin` ở đầu và `\GeoScopeEnd` + `\GeoSetupPop` ở cuối, cô lập hoàn toàn tên đối tượng và cài đặt `\GeoSetup` cho từng hình. Khi bật `layers=true` (mặc định `false`), tự gọi `\GeoActivateLayers` và tự phân lớp `\GeoDrawSector` $\to$ `geo-fill`, nét hình học $\to$ `main`, `\GeoDrawPoint`/`\GeoDrawLabel` $\to$ `geo-nodes`. Khi đặt `projection=` (`ortho`, `isometric`, `cabinet`, `cavalier`, `perspective`), 6 lệnh hỗ trợ 3D (`\GeoDrawPoint`, `\GeoDrawSegment`, `\GeoDrawPolygon`, `\GeoDrawVector`, `\GeoDrawRay`, `\GeoDrawLabel`) tự động chiếu điểm 3D sang 2D bằng `\GeoExportCoords` (nếu điểm chưa có `.u`) rồi đọc tọa độ chiếu `(u, v)`.

<a id="cmd-geodraw"></a>
##### `\GeoDraw`

- **Cú pháp:** `\GeoDraw[<geodraw keys>, <TikZ opts>]{<id1>, <id2>, ...}` · **Họ khóa:** `geodraw`
- **Mô tả:** Lệnh vẽ đa hình một chạm: duyệt từng `<id>`, đọc `\GeoTypeOf{<id>}` và điều phối đúng cho **11 kiểu vẽ được**:
  - `point` $\to$ `\GeoDrawPoint`
  - `line2d` $\to$ `\GeoDrawLine`
  - `circle` $\to$ `\GeoDrawCircle`
  - `arc` $\to$ `\GeoDrawArc`
  - `triangle` $\to$ `\GeoDrawTriangle`
  - `ellipse`, `hyperbola`, `parabola` $\to$ `\GeoDrawConic`
  - `sector`, `segment`, `annulus` $\to$ `\GeoDrawSector`
- **Hành vi biên:** Nếu `<id>` chưa định nghĩa phát cảnh báo `undefined`; nếu mang kiểu chưa hỗ trợ trực tiếp (`line3d`, `plane`, `sphere`, `scalar`, ...) phát cảnh báo `wrong-kind` và bỏ qua.
- **Ví dụ:** `\GeoDraw[primary]{T, K, L, A, B, C}`

<a id="cmd-geodrawpoint"></a>
##### `\GeoDrawPoint`

- **Cú pháp:** `\GeoDrawPoint[size=<dim|num>, <role>, <TikZ opts>]{A, B, ...}` · **Họ khóa:** `geodraw`
- **Mô tả:** Vẽ chấm điểm (`\fill ... circle (<size>)`) cho từng điểm 2D (hoặc 3D chiếu) trong danh sách. Kiểm tra kiểu `point` qua `\GeoIfType`. Mặc định `size=1.4pt` (số trần như `size=2` tự hiểu là `2pt`). Đọc style `point` (hoặc style của `role=` nếu chỉ định).

<a id="cmd-geodrawsegment"></a>
##### `\GeoDrawSegment`

- **Cú pháp:** `\GeoDrawSegment[extend=<d>, overshoot=<d>, <role>, <TikZ opts>]{A, B}` · **Họ khóa:** `geodraw`
- **Mô tả:** Vẽ đoạn thẳng nối đúng 2 điểm `A, B` (2D hoặc 3D chiếu; sai số lượng phát cảnh báo `count`). Khóa `extend=<d>` (alias `overshoot=<d>`) kéo dài thêm `d` về cả hai đầu (mặc định `0`). Đọc style `segment` (kế thừa `primary` trong theme khác `default`). Dùng `hidden` để vẽ nét khuất (`auxiliary` + `dashed`).

<a id="cmd-geodrawcircle"></a>
##### `\GeoDrawCircle`

- **Cú pháp:** `\GeoDrawCircle[<role>, <TikZ opts>]{K1, K2, ...}` · **Họ khóa:** `geodraw`
- **Mô tả:** Vẽ một hoặc nhiều đường tròn phẳng (`circle`; kiểm tra kiểu bằng `\GeoIfType` và `dim=2`, phát `not-plane` với `sphere`), đọc tâm `(cx, cy)` và bán kính `r`, style `circle`.

<a id="cmd-geodrawarc"></a>
##### `\GeoDrawArc`

- **Cú pháp:** `\GeoDrawArc[<role>, <TikZ opts>]{Arc1, Arc2, ...}` · **Họ khóa:** `geodraw`
- **Mô tả:** Vẽ một hoặc nhiều cung tròn tạo từ `\GeoArc` (`arc`, `dim=2`), đọc `cx`, `cy`, `r`, `start_angle`, `end_angle`, style `arc`.

<a id="cmd-geodrawpolygon"></a>
##### `\GeoDrawPolygon`

- **Cú pháp:** `\GeoDrawPolygon[<role>, <TikZ opts>]{A, B, C, ...}` · **Họ khóa:** `geodraw`
- **Mô tả:** Vẽ đa giác khép kín (`-- cycle`) từ 3 điểm 2D (hoặc 3D chiếu) trở lên (ít hơn 3 điểm phát cảnh báo `count`). Đọc style `polygon`, truyền `fill=...` trực tiếp.

<a id="cmd-geodrawtriangle"></a>
##### `\GeoDrawTriangle`

- **Cú pháp:** `\GeoDrawTriangle[<role>, <TikZ opts>]{T1, T2, ...}` · **Họ khóa:** `geodraw`
- **Mô tả:** Vẽ trực tiếp một hoặc nhiều đối tượng tam giác (`triangle` tạo từ `\GeoTriangle`) qua 3 đỉnh nội bộ `T_A`, `T_B`, `T_C` mà không cần gõ lại tên đỉnh. Đọc style `polygon`.
- **Ví dụ:** `\GeoDrawTriangle[primary, fill=blue!5]{T}`

<a id="cmd-geodrawconic"></a>
##### `\GeoDrawConic`

- **Cú pháp:** `\GeoDrawConic[samples=<n>, domain=<a:b>, <role>, <TikZ opts>]{E1, H1, P1, ...}` · **Họ khóa:** `geodraw`
- **Mô tả:** Vẽ trực tiếp đường conic (`ellipse`, `hyperbola` hoặc `parabola`), xoay theo góc `theta` quanh tâm/đỉnh `(cx, cy)`, đọc style `circle`:
  - `ellipse`: vẽ đường cong khép kín `ellipse [x radius=a, y radius=b]`.
  - `hyperbola`: vẽ đầy đủ cả **2 nhánh** $(\pm a\cosh t, b\sinh t)$ trên `domain` (mặc định `-1.8:1.8`, `samples=80`).
  - `parabola`: tính tham số tiêu $p = 2\|F - V\|$ từ `id_focus` và `(cx, cy)`, vẽ nhánh $(t^2/(2p), t)$ trên `domain` (mặc định `-4:4`, `samples=80`).
- **Ví dụ:** `\GeoDrawConic[samples=100, domain=-2.2:2.2, primary]{H}`

<a id="cmd-geodrawsector"></a>
##### `\GeoDrawSector`

- **Cú pháp:** `\GeoDrawSector[<role>, <TikZ opts>]{S1, S2, ...}` · **Họ khóa:** `geodraw`
- **Mô tả:** Vẽ trực tiếp đối tượng kiểu `sector`, `segment` hoặc `annulus` tạo từ `\GeoSector`, tự động lấy màu tô từ phần tử `fill` của theme hiện hành (có thể ghi đè trực tiếp bằng `fill=...`):
  - `sub_type = 1` (`sector` — hình quạt): nối tâm `(cx, cy)` với cung `start_angle..end_angle` rồi khép kín, nét `arc`.
  - `sub_type = 2` (`segment` — viên phân): vẽ cung `start_angle..end_angle` rồi nối dây cung `-- cycle`, nét `arc`.
  - `sub_type = 3` (`annulus` — vành khăn): vẽ hai đường tròn đồng tâm bán kính `r` và `r_inner` với `even odd rule`, nét `circle`.
- **Ví dụ:** `\GeoDrawSector[fill=orange!20]{Sec}`

<a id="cmd-geodrawvector"></a>
##### `\GeoDrawVector`

- **Cú pháp:** `\GeoDrawVector[<role>, <TikZ opts>]{V}` hoặc `\GeoDrawVector[<role>, <TikZ opts>]{A, B}` · **Họ khóa:** `geodraw`
- **Mô tả:** Vẽ mũi tên vector (`->`, đọc style `segment`) trong 2D hoặc 3D chiếu:
  - Truyền **1 đối tượng** `{V}`: vẽ mũi tên từ gốc tọa độ `(0,0)` tới vị trí của `V`.
  - Truyền **2 điểm** `{A, B}`: vẽ mũi tên từ `A` tới `B`.
  - Truyền khác 1 hoặc 2 ID: phát cảnh báo `count`.
- **Ví dụ:** `\GeoDrawVector[blue, thick]{A,B}`

<a id="cmd-geodrawray"></a>
##### `\GeoDrawRay`

- **Cú pháp:** `\GeoDrawRay[length=<d>, <role>, <TikZ opts>]{A, B}` · **Họ khóa:** `geodraw`
- **Mô tả:** Vẽ tia xuất phát từ điểm gốc `A` đi theo hướng $\overrightarrow{AB}$ với tổng độ dài tính từ `A` bằng `length` (mặc định `length=8`, đọc style `line`, hỗ trợ 2D và 3D chiếu). Cần đúng 2 điểm (sai số lượng phát cảnh báo `count`).
- **Ví dụ:** `\GeoDrawRay[length=6, auxiliary]{A,B}`

<a id="cmd-geodrawlabel"></a>
##### `\GeoDrawLabel`

- **Cú pháp:** `\GeoDrawLabel[pos=<anchor>, text={<mã>}, auto=true|false, auto-avoid=true|false, <TikZ opts>]{A, B, ...}` · **Họ khóa:** `geodraw`
- **Mô tả:** Đặt nhãn cho từng điểm 2D hoặc 3D chiếu (mặc định `pos=above right`, nội dung mặc định `$<id>$`, đọc style `point label`). Khi bật `auto=true`, tự động ủy quyền sang `\GeoAutoLabel` và (với `auto-avoid=true` mặc định) tự động truyền các đường thẳng `line2d` & đường tròn `circle` đã vẽ trong `geofigure` vào `avoid=` / `avoid-circles=` (hỗ trợ cả `labels={...}`, `distance=`, `leader=true` truyền tiếp).

<a id="cmd-geodefinetheme"></a>
##### `\GeoDefineTheme`

- **Cú pháp:** `\GeoDefineTheme{<tên>}{inherits=<parent>, <phần_tử>={<TikZ opts>}, ...}` · **Họ khóa:** [`geodraw/theme`](#keys-geodraw-theme)
- **20 phần tử hợp lệ:** `point`, `point label`, `segment`, `line`, `polygon`, `circle`, `arc`, `fill`, `angle mark`, `right angle mark`, `equal tick`, `leader`, `legend`, `locus plot`, `primary`, `secondary`, `auxiliary`, `locus`, `aux point`, `locus point`.
- **Cơ chế Kế thừa 3 Tầng:** Trong các theme khác `default`, nếu định nghĩa `primary={...}` mà không ghi đè riêng từng phần tử nét vẽ (`segment`, `line`, `circle`, `polygon`, `arc`), phần tử đó tự động kế thừa `primary`.
- **4 Preset tích hợp sẵn:**

| Preset | Phong cách chính (`primary`) | Điểm (`point`) & Tô (`fill`) | Mục đích sử dụng |
|---|---|---|---|
| `default` | `1.0pt, solid, black` (nét phần tử để trống) | chấm đen `1.4pt`, `fill` trống | Trung lập, tương thích ngược 100% |
| `exam` | `0.85pt, solid, black` | chấm đen `1.2pt`, `fill=black!10`, nhãn `\small` | Đề thi, tài liệu in đen trắng sắc nét |
| `textbook` | `0.9pt, solid, blue!70!black` | chấm đỏ `1.4pt`, `fill=blue!12`, góc cam/xanh | Sách giáo khoa, chuyên đề học thuật |
| `slide` | `1.4pt, solid, blue!80!black` | chấm đỏ `2.0pt`, `fill=blue!18`, nhãn `\normalsize\bfseries` | Bài giảng trình chiếu Beamer |

Ba preset `exam`, `textbook`, `slide` mang cờ nội bộ `builtin_tl`, cho phép gói theme ngoài (như `fastgeo-theme-exam.sty`) ghi đè sạch một lần bằng `\GeoDefineTheme` mà không phát cảnh báo `theme-exists`.

<a id="cmd-geotheme"></a>
##### `\GeoTheme`

- **Cú pháp:** `\GeoTheme{<tên>}`
- **Mô tả:** Đổi theme hiện hành của toàn tài liệu từ vị trí gọi trở đi (`default`, `exam`, `textbook`, `slide`, hoặc theme tùy biến). Phát cảnh báo `theme-unknown` nếu theme chưa định nghĩa, hoặc `themes-off` nếu `\GeoSetup{themes=false}` đang tắt hệ thống theme.

<a id="cmd-geothemestyle"></a>
##### `\GeoThemeStyle`

- **Cú pháp:** `\GeoThemeStyle{<phần_tử>}` *(Expandable)*
- **Mô tả:** Trả về chuỗi tùy chọn TikZ của `<phần_tử>` trong theme hiện hành (nếu `\GeoSetup{themes=false}`, tự động rơi về giá trị của theme `default`).

**Ví dụ tự chạy với `fastgeo-draw.sty`:**
```latex
\documentclass{article}
\usepackage{fastgeo-draw}
\begin{document}
\begin{geofigure}[theme=textbook, scale=0.9]
  \GeoPoint{id=A, pos={0,3}}
  \GeoPoint{id=B, pos={-2,0}}
  \GeoPoint{id=C, pos={3,0}}
  \GeoTriangle{id=T, vertices={A,B,C}, centers={circumcenter=O}, circles={circumcircle=K}}
  \GeoLine{id=L, through={O,A}}
  \GeoAutoClip[padding=1]{A,B,C,K}
  \GeoDraw[primary]{T, K}
  \GeoDrawLine[auxiliary]{L}
  \GeoDrawPoint{A,B,C,O}
  \GeoDrawLabel[auto=true]{A,B,C,O}
\end{geofigure}
\end{document}
```

---

<a id="group-10"></a>
### 6.2. Bảng Chú giải & Trình bày Mã nguồn

#### 10.1. Chú giải & hiển thị mã

<a id="cmd-geoprintlegend"></a>
##### `\GeoPrintLegend`

**Cú pháp**

```latex
\GeoPrintLegend[format=<format>, precision=<n>, lang=<en|vi>, header=true|false, align={<cols>}, label-obj=<text>, label-type=<text>, label-val=<text>]{<P1>,<K1>,...}
```

**Mô tả.** In bảng tên, loại và dữ liệu của danh sách đối tượng; có thể tùy chỉnh định dạng số và tiêu đề cột.

**Họ khóa:** [`fastgeo/legend`](#keys-fastgeo-legend). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value | Tùy chọn; mặc định rỗng. |
| 2 | objects | Chuỗi ID hoặc danh sách ID | Đối tượng cần xử lý; thứ tự điểm có ý nghĩa với dấu góc và đoạn thẳng. |

**Kết quả:** a table.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoTriangle{id=T,points={A,B,C}}
\GeoPrintLegend[format=dec,precision=2]{A,B,C}
\GeoLegendBox{A,B,C}
\GeoCodeRule
\GeoVerbatimSetup
\mbox{}
\end{document}
```

<a id="geolegendbox"></a>

<a id="cmd-geolegendbox"></a>
##### `\GeoLegendBox`

**Cú pháp**

```latex
\GeoLegendBox[<legend keys>]{<P1>,<K1>,...}
```

**Mô tả.** In bảng GeoPrintLegend với cấu hình cột mặc định dành phần lớn bề rộng cho dữ liệu.

**Họ khóa:** [`fastgeo/legend`](#keys-fastgeo-legend). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value | Tùy chọn; mặc định rỗng. |
| 2 | objects | Chuỗi ID hoặc danh sách ID | Đối tượng cần xử lý; thứ tự điểm có ý nghĩa với dấu góc và đoạn thẳng. |

**Kết quả:** a table.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fastgeo}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoTriangle{id=T,points={A,B,C}}
\GeoPrintLegend[format=dec,precision=2]{A,B,C}
\GeoLegendBox{A,B,C}
\GeoCodeRule
\GeoVerbatimSetup
\mbox{}
\end{document}
```

<a id="geocoderule"></a>

<a id="cmd-geocoderule"></a>
##### `\GeoCodeRule`

**Cú pháp**

```latex
\GeoCodeRule[<colour>]
```

**Mô tả.** Vẽ đường kẻ ngang dày 0.6pt, mặc định màu gray!40 khi có hỗ trợ màu.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | color | Chuỗi màu xcolor, tùy chọn | Mặc định gray!40; không có color thì vẽ nét đơn sắc. |

**Kết quả:** a rule.

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fancyvrb}
\usepackage{fastgeo}
\begin{document}
\GeoCodeRule[gray!40]
\mbox{}
\end{document}
```

<a id="geoverbatimsetup"></a>

<a id="cmd-geoverbatimsetup"></a>
##### `\GeoVerbatimSetup`

**Cú pháp**

```latex
\GeoVerbatimSetup
```

**Mô tả.** Đặt cấu hình fancyvrb với số dòng bên trái, khoảng cách số dòng 6pt và commandchars=none.

**Phạm vi.** `\fvset` đặt mặc định **toàn cục** cho mọi môi trường verbatim của `fancyvrb` từ điểm gọi về sau, không chỉ `GeoCode`: sau lệnh này `Verbatim` của chính bạn cũng có số dòng. Muốn đổi cho một khối, đặt tùy chọn ngay trong `\begin{GeoCode}[...]`. Không làm gì nếu `fancyvrb` chưa được nạp.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| — | — | Không có | Lệnh không nhận đối số. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fancyvrb}
\usepackage{fastgeo}
\begin{document}
\GeoVerbatimSetup
\begin{GeoCode}
\GeoPoint{id=A,pos={1,2}}
\end{GeoCode}
\mbox{}
\end{document}
```

<a id="geocode"></a>

<a id="cmd-geocode"></a>
##### Môi trường `GeoCode`

**Cú pháp**

```latex
\begin{GeoCode}[<fancyvrb options>]
  <verbatim source>
\end{GeoCode}
```

**Mô tả.** Hiển thị nguyên dạng mã nguồn với số dòng và cỡ chữ small. Môi trường được đăng ký ở đầu tài liệu nếu fancyvrb đã được nạp và tên GeoCode chưa tồn tại.

**Điều kiện.** Cần nạp `fancyvrb` trước `\begin{document}`; nếu không môi trường không tồn tại (lỗi "Environment GeoCode undefined"), vì bộ quét verbatim của LaTeX chỉ dừng ở `\end{verbatim}` nên không có phương án thay thế mà không cần gói. Ký tự điều khiển bị tắt (`commandchars=none`): `\`, `{`, `}` là ký tự thường.

**Tham số**

| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|---|
| 1 | options | Key–value fancyvrb, tùy chọn | Định dạng listing; cần nạp fancyvrb trước khi bắt đầu tài liệu. |
| — | body | Văn bản nguyên dạng | Mã được hiển thị, không thực thi. |

**Ví dụ**

```latex
\documentclass{article}
\usepackage{fancyvrb}
\usepackage{fastgeo}
\begin{document}
\begin{GeoCode}
\GeoPoint{id=A,pos={1,2}}
\end{GeoCode}
\mbox{}
\end{document}
```

---

<a id="supplement-p1"></a>
### 6.3. Bổ sung Đồng bộ Mã nguồn: `\GeoDistanceVal` & Tầng `fastgeo-draw` (`geodraw-*`)

Phần này bổ sung 9 lệnh công khai có mặt trong `src/fastgeo.sty` và `drivers/fastgeo-draw.sty` (`geodraw-2d`, `geodraw-3d`, `geodraw-marks`, `geodraw-viewport`) để đồng bộ 100% chữ ký thực tế với mã nguồn:

| Lệnh | Chữ ký | Tệp nguồn | Khóa `l3keys` & Mô tả |
|---|---|---|---|
| `\GeoDistanceVal` | `{A}{B}` | `src/fastgeo-extra.code.tex` | Expandable: trả về giá trị số học khoảng cách giữa hai điểm `A`, `B` (hoặc `nan` nếu chưa tồn tại) |
| `\GeoViewport` | `[keys]` | `drivers/geodraw-viewport.code.tex` | `padding`, `padding-x`, `padding-y`, `aspect`, `fit-width`, `fit-height`, `label-margin`, `draw`, `outlier-factor`, `outlier-arrows`, `outlier-style` — Thiết lập khung nhìn 2D/3D tự động |
| `\GeoGrid` | `[keys]` | `drivers/geodraw-viewport.code.tex` | `grid`, `subgrid`, `step`, `x-step`, `y-step`, `z-step`, `x-ticks`, `axes`, `axes-3d`, `x-label`, `y-label`, `z-label`, `origin-label`, `labels` — Vẽ lưới & hệ trục `Oxy`/`Oxyz` |
| `\GeoDrawLocus` | `[keys]` | `drivers/geodraw-2d.code.tex` | `var`, `from`, `to`, `steps`, `point`, `cycle`, `smooth`, `jump-threshold`, `show-direction` — Vẽ quỹ tích điểm theo biến quét |
| `\GeoDrawPlane` | `[keys]` | `drivers/geodraw-3d.code.tex` | `size`, `center`, `through`, `label`, `label-corner`, `fill`, `fill-opacity` — Vẽ mặt phẳng 3D kèm ký hiệu góc SGK |
| `\GeoDrawSphere` | `[keys]` | `drivers/geodraw-3d.code.tex` | `equator`, `tilt`, `show-center`, `show-radius`, `radius-label`, `cut-by`, `shade` — Vẽ mặt cầu 3D và giao tuyến mặt phẳng |
| `\GeoDrawSolid` | `[keys]` | `drivers/geodraw-3d.code.tex` | `shape`, `faces`, `highlight-face`, `fill-faces`, `center`, `top`, `apex`, `radius`, `show-axis` — Vẽ khối đa diện/tròn xoay 3D tự tách nét đứt/liền |
| `\GeoMarkEqual` | `[keys]{A,B; C,D}` | `drivers/geodraw-marks.code.tex` | `mark=tick|cross|circle`, `ticks`, `tilt`, `size`, `gap` — Đánh dấu các đoạn thẳng bằng nhau |
| `\GeoMarkParallel` | `[keys]` | `drivers/geodraw-marks.code.tex` | `arrows`, `pos`, `size`, `gap` — Đánh dấu mũi tên song song trên hai đường/đoạn |
| `\GeoMarkLength` | `[keys]` | `drivers/geodraw-marks.code.tex` | `label`, `style`, `offset`, `side`, `sloped` — Ghi nhãn độ dài/kích thước song song đoạn thẳng |

---

### Chuẩn Theme & Cầu nối `.cls` (`design-015`)
- **Bộ 4+1 Theme chuẩn (`kebab-case`, tự nhận `_` → `-`):** `sgk-vietnam` (mặc định), `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, và `class-sync`.
- **API thống nhất:** `\GeoTheme{<tên>}` (đổi cục bộ trong nhóm TeX), `\GeoTheme*{<tên>}` (đổi toàn cục), và `\GeoDefineTheme{<tên>}[<base>]{<keys>}` (kế thừa từ `<base>`, mặc định `sgk-vietnam`).
- **Cầu nối `.cls` (`class-sync`):** Khi bộ thiết kế sách `.cls` định nghĩa Layer 1 Semantic Tokens (`tcCanvas`, `tcInk`, `tcPrimary`, `tcSecondary`, `tcAccent`, `tcHighlight`, `tcMuted`, `tcAxis`, `tcGrid`, `\tcClassBWMode`, `\tcClassLineWidth`, `\tcClassLabelFont`) và đặt `\tcClassThemeActive`, gói tự động đồng bộ theo `.cls` tại `begindocument`.

<a id="sec-7-diagnostics"></a>
## 7. Danh mục Mã Chẩn đoán (`l3msg`)

Quản lý chính sách báo lỗi thông qua `\GeoSetup{on-error=error|warning|silent}` hoặc phạm vi tạm thời `\GeoSetupPush` / `\GeoSetupPop` / môi trường `GeoScope`.

### 7.1. Mã thuộc module `fastgeo` (`src/`, 16 mã)
- **Định danh, Khóa & Kiểu (7):** `missing-id`, `missing-key`, `ignored-key`, `unknown-object`, `undefined-point`, `unknown-attribute`, `wrong-type`.
- **Giá trị, Tọa độ & Hình học suy biến (6):** `bad-coordinates`, `degenerate`, `unknown-value`, `several-modes`, `object-redefined`, `version-too-old`.
- **Kiểm chứng & Khuyến cáo (3):** `assert-arity`, `assert-extra-ignored`, `deprecated`.

### 7.2. Mã thuộc module `fastgeo-draw` (`drivers/`, 10 mã)
- **Tương thích & Đối tượng (5):** `backend-too-old`, `wrong-kind`, `undefined`, `nan-object`, `count`.
- **Không gian 3D & Mặt phẳng (2):** `not-3d`, `not-plane`.
- **Theme Engine (3):** `theme-unknown`, `theme-exists`, `theme-element`.

---

<a id="sec-8-pitfalls"></a>
## 8. Bẫy Thường gặp, Giới hạn & Tương thích

<a id="appendix-b"></a>
### 8.1. Bảng Quy ước Dễ nhầm lẫn (Gotchas & Conventions)

| Chủ đề | Quy ước chính xác trong `fastgeo` v2.4.0 | Lỗi phổ biến cần tránh |
|---|---|---|
| **`\GeoVal` vs `\GeoValP`** | `\GeoVal{P.x}` trả về chuỗi thô `-0.5`; `\GeoValP{P.x}` bọc ngoặc `(-0.5)`. | Viết `\GeoVal{P.x}^2` ra `-0.5^2 = -0.25`; luôn dùng `\GeoValP{P.x}^2` trong `\GeoCalc`/`\GeoNum`/`\fp_eval:n`. |
| **Thứ tự đỉnh góc** | `\GeoAngle{A,B,C}` và `\GeoMarkAngle{A,B,C}` lấy đỉnh ở **giữa (`B`)**; riêng `\GeoAngleBisector{id=L, vertex=A, between={B,C}}` (vị trí) lấy đỉnh ở **đầu (`A`)**! | Nhầm thứ tự đỉnh giữa `\GeoAngleBisector` và `\GeoAngle`/`\GeoMarkAngle`. Dùng dạng key–value `vertex=A, rays={B,C}` để tránh nhầm. |
| **Dấu tỉ số `r` ở `\GeoDivideSegment`** | Chia trong `r > 0` theo $\overrightarrow{AP} = r\overrightarrow{PB}$ (tức $P = \frac{A + rB}{1+r}$); chia ngoài `r < 0` ($r \ne -1$). | Nhầm với tham số $t = AP/AB$ (khi đó $P = (1-t)A + tB$). |
| **Quy ước `convention` ở Apollonius** | Mặc định `convention=pb-pa` hay `pa-pb` tùy bài toán tỉ số $PA/PB = k$; chỉ định rõ `convention=pa-pb` hoặc `pb-pa` khi cần chắc chắn. | Bỏ qua khóa `convention` khiến đường tròn Apollonius bị lật sang phía đối diện. |
| **8 lệnh dựng cốt lõi trong preamble** | `\GeoMidpoint`, `\GeoPointReflect`, `\GeoPerpendicularLineFromPoints`, `\GeoCircumcenterFromPoints`, `\GeoOrthocenter`, `\GeoAngleBisector`, `\GeoAngleBisectorEx`, `\GeoIncenterAndContacts` mặc định đăng ký ở `\AtBeginDocument` (chỉ khi chưa tồn tại). | Gọi 8 lệnh này trong preamble mà quên bật `\GeoSetup{preamble-commands=true}`. |
| **`nan` vs `legacy-zero`** | Từ v2.2+, mọi đại lượng suy biến/chưa định nghĩa trả về `nan` (khử `-0` $\to$ `0`). | Tài liệu cũ kỳ vọng `0` khi lỗi: dùng `\GeoSetup{legacy-zero=true}` hoặc `\GeoSetup{compat=2.1}`. |
| **Trục 3D ở `\GeoExportCoords`** | Mặc định trục `x` là trục chiều sâu hướng về người xem, trục `y` nằm ngang. | Muốn trục `x` nằm ngang kiểu truyền thống: truyền tùy chọn `axes=x-horiz` trong `\GeoExportCoords`. |
| **Khóa kết quả ở `\GeoSolve`** | Từ v2.3.0, `id=`, `out=`, `result=` dùng thống nhất cho mọi `type=`; riêng `type=distance` không đọc `dist-out` (hãy dùng `id=` hoặc `out=`). | Dùng `dist-out=` trong `\GeoSolve{type=distance}`. |
| **Vuông góc từ 2 điểm vs từ `line`** | `\GeoPerpendicularLineFromPoints` nhận đúng 2 điểm (`perpendicular-to={A,B}`); `\GeoLine{point=P, perp-to=L}` nhận object `line` (2D) hoặc `plane` (3D). | Truyền `perpendicular-to=L` (1 ID đường thẳng) vào `\GeoPerpendicularLineFromPoints`. |
| **Tâm ngoại tiếp vs Đường tròn ngoại tiếp** | `\GeoCircumcenterFromPoints{id=O, of={A,B,C}, radius=R}` luôn lưu **điểm tâm** vào `id=O` (`radius=R` là scalar tùy chọn); `\GeoCircle{id=C, through={A,B,C}}` lưu cả đường tròn. | Tưởng `\GeoCircumcenterFromPoints` chỉ lưu `radius` mà không lưu tâm `O`. |
| **Tỉ cự tam giác vs Tâm tỉ cự $n$ điểm** | `\GeoPointBarycentric` bắt buộc 3 đỉnh & 3 trọng số; `\GeoPoint{type=barycenter, of={...}, weights={...}}` nhận $n$ điểm & $n$ trọng số bất kỳ (2D/3D). | Truyền 4 điểm/4 trọng số vào `\GeoPointBarycentric`. |
| **Bộ ba lệnh đối xứng** | `\GeoReflection` $\equiv$ `\GeoPointReflection` (nhận `point`, `line`, `circle`, `object`, cả `across=` và `center=`); `\GeoPointReflect` chỉ dành cho điểm. | Tưởng `\GeoReflection` chỉ dành cho điểm hoặc không hỗ trợ đối xứng tâm. |
| **Trục trong `\GeoGlideReflection`** | Luôn dùng `across=<Axis>` hoặc `axis=<Axis>` cho trục phản xạ; `line=` là đối tượng đường thẳng cần biến hình. | Truyền `line=<Axis>` làm trục phản xạ khi biến hình `point=P`. |
| **`\GeoDrawLine` trong `geofigure`** | `\GeoDrawLine{L}` nhận đối tượng `line2d`/`line3d` (hoặc 2 điểm `{A,B}`); dùng `length=<d>` hoặc `extend=<d>` để điều chỉnh độ dài. | Truyền sai kiểu đối tượng vào `\GeoDrawLine` thay vì dùng `\GeoDraw` đa hình. |
| **Đơn vị `size=` ở lớp vẽ** | `\GeoDrawPoint[size=2]` tự đổi số trần sang `2pt`; `\GeoMarkRightAngle[size=8pt]` & `\GeoMarkEqualSegments[size=6pt]` tự đổi đơn vị TeX (`pt`/`mm`/`cm`) sang đơn vị tọa độ (`1cm = 28.45274pt`). | Nhầm đơn vị giữa tọa độ và `pt` khiến dấu góc vuông hoặc chấm điểm quá lớn/nhỏ. |
| **Tắt Theme (`themes=false`)** | Khi `\GeoSetup{themes=false}` (hoặc `compat=2.1\|2.2`), `\GeoThemeStyle` rơi về theme `default` và `\GeoTheme` phát cảnh báo `themes-off`. | Dùng `compat=2.2` rồi gọi `\GeoTheme{textbook}` mà không bật lại `\GeoSetup{themes=true}`. |
| **Chống xén nhãn ở biên `\GeoAutoClip`** | Truyền `label-margin=6mm` để nới riêng hình chữ nhật `\clip` bảo vệ nhãn biên trong khi vẫn giữ nguyên hộp cắt hình học `\GeoClipVal` cho `\GeoDrawLine`. | Dùng `padding` nhỏ (vd `0.3`) mà không đặt `label-margin`, khiến nhãn đặt gần biên bị cắt cụt nửa chữ. |

---

<a id="coverage-audit"></a>
### 8.2. Bảng Xác nhận Độ phủ (Coverage Verification)

| Hạng mục đối chiếu trực tiếp mã nguồn | Thực tế trong kho | Có mặt trong `API-002` | Tỉ lệ phủ |
|---|---:|---:|---:|
| Lệnh công khai `\Geo...` trong `fastgeo.sty` (`v2.4.0`) | 132 | 132 | **100%** |
| Lệnh công khai trong `fastgeo-draw.sty` (`v0.2.0`) | 16 | 16 | **100%** |
| Môi trường (`GeoScope`, `GeoCode`, `geofigure`) | 3 | 3 | **100%** |
| Họ khóa `l3keys` (`fastgeo/*`: 34 + `geodraw*`: 3) | 37 | 37 | **100%** |
| Nhánh `type=` của `point` | 77 | 77 | **100%** |
| Nhánh `type=` của `line` | 33 | 33 | **100%** |
| Nhánh `type=` của `hypersphere` | 20 | 20 | **100%** |
| Nhánh `type=` của `solve` | 63 | 63 | **100%** |
| Nhánh `type=` của `triangle` | 24 | 24 | **100%** |
| Khóa tâm trong `fastgeo/triangle/centers` | 27 | 27 | **100%** |
