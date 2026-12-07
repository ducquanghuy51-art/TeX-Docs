# Bảng Tra Cứu Toàn Bộ Lệnh Của Gói `fastgeo` (Phiên Bản 2.3)

Tài liệu này tổng hợp **104 lệnh và môi trường của bản 2.1** (bản 2.3 có tổng cộng **122** lệnh (thêm `\GeoIfDefined` và `\GeoRequireVersion` sau 2.3.0: 124) `\Geo...`; phần thêm ở mục 13) của gói LaTeX `fastgeo`, được phân loại theo các nhóm chức năng logic nhằm giúp người dùng tra cứu nhanh chóng và chính xác ý nghĩa của từng lệnh.

---

## Mục Lục
1. [Cấu Hình, Quản Lý Phạm Vi & Bộ Nhớ](#1-cấu-hình-quản-lý-phạm-vi--bộ-nhớ)
2. [Khởi Tạo Đối Tượng Hình Học Cơ Bản](#2-khởi-tạo-đối-tượng-hình-học-cơ-bản)
3. [Dựng Hình Cốt Lõi & Các Điểm Đặc Biệt Tam Giác](#3-dựng-hình-cốt-lõi--các-điểm-đặc-biệt-tam-giác)
4. [Định Lý Hình Học & Các Đường/Điểm Nổi Tiếng](#4-định-lý-hình-học--các-đườngđiểm-nổi-tiếng)
5. [Phép Biến Hình Hình Học](#5-phép-biến-hình-hình-học)
6. [Hệ Trục Đẳng Phương, Tiếp Tuyến Chung & Phương Tích](#6-hệ-trục-đẳng-phương-tiếp-tuyến-chung--phương-tích)
7. [Bộ Giải Hình Học Đa Năng `\GeoSolve`](#7-bộ-giải-hình-học-đa-năng-geosolve)
8. [Đo Đạc & Tính Toán Metric](#8-đo-đạc--tính-toán-metric)
9. [Bộ Khẳng Định & Kiểm Chứng Hình Học (Assertions & Predicates)](#9-bộ-khẳng-định--kiểm-chứng-hình-học-assertions--predicates)
10. [Quét Quỹ Tích & Tối Ưu Hóa Cực Trị](#10-quét-quỹ-tích--tối-ưu-hóa-cực-trị)
11. [Xuất TikZ, Tự Động Gắn Nhãn & Trình Bày Đồ Họa](#11-xuất-tikz-tự-động-gắn-nhãn--trình-bày-đồ-họa)
12. [Môi Trường Trình Bày Mã Lệnh & Tiện Ích Văn Bản](#12-môi-trường-trình-bày-mã-lệnh--tiện-ích-văn-bản)

---

## 1. Cấu Hình, Quản Lý Phạm Vi & Bộ Nhớ

| Tên Lệnh | Cú Pháp | Ý Nghĩa / Chức Năng |
| :--- | :--- | :--- |
| `\GeoSetup` | `\GeoSetup{...}` | Thiết lập các cấu hình toàn cục cho gói (chế độ báo lỗi `on-error = silent/warning/error`, dung sai số học `tolerance`, độ chính xác, giao diện). |
| `\GeoSetupPush`, `\GeoSetupPop` | `\GeoSetupPush` ... `\GeoSetupPop` | Lưu và khôi phục các giá trị của `\GeoSetup` (vốn toàn cục kể cả trong nhóm TeX); các cặp lồng nhau được. |
| `\GeoSetSeed` | `\GeoSetSeed{<seed>}` | Thiết lập hạt giống (seed) số học cho bộ sinh số ngẫu nhiên phục vụ dựng điểm/hình ngẫu nhiên có thể tái lập. |
| `\GeoRequireVersion` | `\GeoRequireVersion{2.3}` | Gói giao diện yêu cầu phiên bản fastgeo tối thiểu; một lỗi nếu bản đang nạp cũ hơn. |
| `\GeoClearWorkspace` | `\GeoClearWorkspace` | Xóa sạch toàn bộ các đối tượng, biến và kết quả trung gian đang lưu trữ trong bộ nhớ workspace của phiên làm việc. |
| `\GeoScopeBegin` | `\GeoScopeBegin` | Mở một phạm vi cục bộ mới (đẩy frame mới vào stack), cô lập các định nghĩa điểm và đường thẳng bên trong để không làm rò rỉ hoặc đè biến ra ngoài. |
| `\GeoScopeEnd` | `\GeoScopeEnd` | Kết thúc phạm vi cục bộ hiện tại (kéo frame khỏi stack), tự động hủy toàn bộ đối tượng cục bộ đã định nghĩa trong scope và khôi phục trạng thái trước đó. |

---

## 2. Khởi Tạo Đối Tượng Hình Học Cơ Bản

| Tên Lệnh | Cú Pháp | Ý Nghĩa / Chức Năng |
| :--- | :--- | :--- |
| `\GeoPoint` | `\GeoPoint{...}` | Khởi tạo điểm 2D hoặc 3D với ID xác định theo nhiều hệ tọa độ: Descartes `(x, y)`, cực `(r, theta)`, cầu, hoặc tọa độ trọng tâm. |
| `\GeoVector` | `\GeoVector{...}` | Khởi tạo vector 2D/3D thông qua tọa độ thành phần hoặc xác định bởi hiệu tọa độ giữa hai điểm. |
| `\GeoLine` | `\GeoLine{...}` | Khởi tạo đường thẳng 2D hoặc 3D thông qua hai điểm, điểm và vector chỉ phương, hoặc phương trình tổng quát `ax + by + c = 0`. |
| `\GeoPlane` | `\GeoPlane{...}` | Khởi tạo mặt phẳng trong không gian 3D qua ba điểm không thẳng hàng, qua một điểm và vector pháp tuyến, hoặc phương trình `ax + by + cz + d = 0`. |
| `\GeoCircle` | `\GeoCircle{...}` | Khởi tạo đường tròn qua tâm và bán kính, qua 3 điểm, theo đường kính, hoặc tiếp xúc với các đường/điểm đã cho. |
| `\GeoSphere` | `\GeoSphere{...}` | Khởi tạo mặt cầu trong không gian 3D qua tâm và bán kính hoặc qua 4 điểm không đồng phẳng. |
| `\GeoTriangle` | `\GeoTriangle{...}` | Khởi tạo một đối tượng tam giác hoàn chỉnh từ 3 đỉnh và tự động tính toán sẵn các thông số metric, tâm đặc biệt, và các cạnh liên kết. |
| `\GeoArc` | `\GeoArc{...}` | Định nghĩa cung tròn theo tâm, bán kính và khoảng góc quét từ góc bắt đầu đến góc kết thúc. |
| `\GeoSector` | `\GeoSector{...}` | Định nghĩa hình quạt tròn khép kín giới hạn bởi hai bán kính và một cung tròn. |
| `\GeoConic` | `\GeoConic{...}` | Khởi tạo đường conic tổng quát theo ma trận hệ số bậc hai hoặc qua các yếu tố hình học (tiêu điểm, đường chuẩn, tâm sai). |
| `\GeoEllipse` | `\GeoEllipse{...}` | Khởi tạo hình elip qua tâm và hai bán trục, hoặc qua hai tiêu điểm và độ dài trục lớn. |
| `\GeoHyperbola` | `\GeoHyperbola{...}` | Khởi tạo đường hypebol qua tâm và các bán trục thực/ảo, hoặc qua hai tiêu điểm và khoảng cách trục. |
| `\GeoParabola` | `\GeoParabola{...}` | Khởi tạo đường parabol qua đỉnh và tham số tiêu cự, hoặc qua tiêu điểm và đường chuẩn. |

---

## 3. Dựng Hình Cốt Lõi & Các Điểm Đặc Biệt Tam Giác

| Tên Lệnh | Cú Pháp | Ý Nghĩa / Chức Năng |
| :--- | :--- | :--- |
| `\GeoMidpoint` | `\GeoMidpoint{M}{A}{B}` hoặc `\GeoMidpoint{id=M, of={A,B}}` | Dựng trung điểm `M` của đoạn thẳng nối hai điểm `A` và `B`. |
| `\GeoPointReflect` | `\GeoPointReflect{A'}{A}{O}` hoặc `\GeoPointReflect{id=A', point=A, across=O}` | Dựng điểm đối xứng `A'` của điểm `A` qua tâm đối xứng là điểm `O`. |
| `\GeoPerpendicularLineFromPoints` | `\GeoPerpendicularLineFromPoints{L}{P}{A}{B}` hoặc `\GeoPerpendicularLineFromPoints{id=L, through=P, perpendicular-to={A,B}}` | Dựng đường thẳng `L` đi qua điểm `P` và vuông góc với đường thẳng nối hai điểm `A`, `B`. |
| `\GeoCircumcenterFromPoints` | `\GeoCircumcenterFromPoints{O}[R]{A, B, C}` hoặc `\GeoCircumcenterFromPoints{id=O, of={A,B,C}, radius=R}` | Dựng tâm đường tròn ngoại tiếp `O` của tam giác `ABC` (tùy chọn lưu bán kính ngoại tiếp vào biến `R`). Tích hợp phòng vệ suy biến khi 3 điểm thẳng hàng. |
| `\GeoOrthocenter` | `\GeoOrthocenter{H}{A}{B}{C}` hoặc `\GeoOrthocenter{id=H, of={A,B,C}}` | Dựng trực tâm `H` của tam giác `ABC` (giao điểm của ba đường cao). |
| `\GeoIncenterAndContacts` | `\GeoIncenterAndContacts{I}{Ta}{Tb}{Tc}[r]{A}{B}{C}` hoặc `\GeoIncenterAndContacts{id=I, of={A,B,C}, contacts={Ta,Tb,Tc}, radius=r}` | Dựng tâm đường tròn nội tiếp `I`, ba tiếp điểm `Ta, Tb, Tc` trên ba cạnh đối diện và bán kính nội tiếp `r` của tam giác `ABC`. |
| `\GeoAngleBisector` | `\GeoAngleBisector{L}[D]{A}{B}{C}` hoặc `\GeoAngleBisector{id=L, vertex=A, between={B,C}, foot=D}` | Dựng đường phân giác trong `L` của góc `\angle BAC` (đỉnh là điểm **đầu tiên** `A`; `D` tùy chọn là giao điểm với đường thẳng `BC`). |
| `\GeoAngleBisectorEx` | `\GeoAngleBisectorEx{L}[D]{A}{B}{C}` hoặc `\GeoAngleBisectorEx{id=L, vertex=A, between={B,C}, foot=D}` | Dựng đường phân giác ngoài `L` của góc `\angle BAC` (đỉnh là điểm **đầu tiên** `A`; `D` tùy chọn là giao điểm với đường thẳng `BC`). Khi `AB = AC` đường này song song `BC`. |
| `\GeoGergonnePoint` | `\GeoGergonnePoint{...}` | Dựng điểm Gergonne của tam giác (đồng quy của 3 đoạn thẳng nối mỗi đỉnh với tiếp điểm nội tiếp trên cạnh đối diện). |
| `\GeoNagelPoint` | `\GeoNagelPoint{...}` | Dựng điểm Nagel của tam giác (đồng quy của 3 đoạn thẳng nối mỗi đỉnh với tiếp điểm bàng tiếp trên cạnh đối diện). |
| `\GeoSchifflerPoint` | `\GeoSchifflerPoint{...}` | Dựng điểm Schiffler của tam giác (điểm đồng quy của 4 đường thẳng Euler của tam giác gốc và 3 tam giác tạo bởi tâm nội tiếp). |
| `\GeoExMixtilinearCircle` | `\GeoExMixtilinearCircle{...}` | Dựng đường tròn mixtilinear bàng tiếp (tiếp xúc với 2 cạnh tam giác và tiếp xúc ngoài/trong với đường tròn ngoại tiếp). |
| `\GeoTerquemCircle` | `\GeoTerquemCircle{...}` | Dựng đường tròn Terquem (đường tròn Pedal của tam giác). |
| `\GeoTerquemPoint` | `\GeoTerquemPoint{...}` | Dựng điểm Terquem thứ nhất liên kết với đường tròn Terquem. |
| `\GeoTerquemPoints` | `\GeoTerquemPoints{...}` | Dựng đồng thời cả hai điểm Terquem liên hợp của tam giác. |
| `\GeoHaggeCircle` | `\GeoHaggeCircle{...}` | Dựng đường tròn Hagge của một điểm cho trước đối với tam giác (phản xạ của đường tròn cevian qua các cạnh). |
| `\GeoPointBarycentric` | `\GeoPointBarycentric{...}` | Dựng điểm theo tọa độ trọng tâm (barycentric weights `u:v:w`) quy chiếu theo một tam giác cho trước. |
| `\GeoPointTrilinear` | `\GeoPointTrilinear{...}` | Dựng điểm theo tọa độ tam tuyến (trilinear coordinates `x:y:z`) đối với tam giác quy chiếu. |
| `\GeoToBarycentric` | `\GeoToBarycentric{...}` | Tính toán và chuyển đổi tọa độ Descartes của một điểm bất kỳ thành bộ tọa độ trọng tâm đối với tam giác. |

---

## 4. Định Lý Hình Học & Các Đường/Điểm Nổi Tiếng

Cả 16 lệnh của nhóm này đã nhận key–value (cũng như `\GeoPoint`, `\GeoLine`); không có dạng đối số vị trí. `\GeoPappusLine` thêm một dạng ngắn với danh sách `A1,A2,A3 ; B1,B2,B3`.

| Tên Lệnh | Cú Pháp | Ý Nghĩa / Chức Năng |
| :--- | :--- | :--- |
| `\GeoSimsonLine` | `\GeoSimsonLine{id=L, point=P, in=T}` | Dựng đường thẳng Simson của một điểm nằm trên đường tròn ngoại tiếp tam giác (đường thẳng đi qua 3 hình chiếu vuông góc lên 3 cạnh). |
| `\GeoSteinerLine` | `\GeoSteinerLine{id=L, point=P, in=T}` | Dựng đường thẳng Steiner của một điểm trên đường tròn ngoại tiếp tam giác (đi qua trực tâm, song song và cách Simson gấp đôi). |
| `\GeoMiquelPoint` | `\GeoMiquelPoint{id=M, of={L1,L2,L3,L4}}` | Dựng điểm Miquel của một tứ giác toàn phần (điểm đồng quy của 4 đường tròn ngoại tiếp 4 tam giác thành phần). |
| `\GeoNewtonLine` | `\GeoNewtonLine{id=L, through={A,B,C,D}}` | Dựng đường thẳng Newton của tứ giác toàn phần (đường thẳng nối trung điểm của 3 đường chéo). |
| `\GeoDrozFarnyLine` | `\GeoDrozFarnyLine{id=L, in=T, angle=deg}` | Dựng đường thẳng Droz-Farny của tam giác từ hai đường thẳng vuông góc đi qua trực tâm. |
| `\GeoOrthopole` | `\GeoOrthopole{id=O, in=T, line=L}` | Dựng cực trực giao (Orthopole) của một đường thẳng đối với một tam giác. |
| `\GeoLemoineAxis` | `\GeoLemoineAxis{id=L, in=T}` | Dựng trục Lemoine của tam giác (đường đối cực của điểm đối trung Lemoine đối với đường tròn ngoại tiếp). |
| `\GeoDesarguesAxis` | `\GeoDesarguesAxis{id=L, through={T1,T2}}` | Dựng trục thấu xạ Desargues của hai tam giác phối cảnh (đường thẳng chứa giao điểm của các cặp cạnh tương ứng). |
| `\GeoPascalLine` | `\GeoPascalLine{id=L, through={P1,...,P6}, intersections={X,Y,Z}}` | Dựng đường thẳng Pascal từ 6 điểm nằm trên một đường tròn hoặc đường conic (giao điểm 3 cặp cạnh đối thẳng hàng). |
| `\GeoPappusLine` | `\GeoPappusLine[id=L]{A1,A2,A3 ; B1,B2,B3}` hoặc `\GeoPappusLine{id=L, through={sáu điểm theo thứ tự lục giác}}` | Dựng đường thẳng Pappus từ hai bộ ba điểm nằm trên hai đường thẳng cắt nhau. |
| `\GeoMongeLine` | `\GeoMongeLine{id=L, circles={K1,K2,K3}}` | Dựng đường thẳng Monge nối 3 tâm vị tự ngoài của 3 đường tròn phân biệt (định lý Monge-d'Alembert). |
| `\GeoPolarLine` | `\GeoPolarLine{id=L, circle=K, point=P}` | Dựng đường đối cực (Polar line) của một điểm cực đối với đường tròn hoặc đường conic. |
| `\GeoPolePoint` | `\GeoPolePoint{id=P, circle=K, line=L}` | Dựng điểm cực (Pole point) của một đường thẳng đối với đường tròn hoặc đường conic. |
| `\GeoHarmonicPoint` | `\GeoHarmonicPoint{id=D, of={A,B}, point=C}` | Dựng điểm chia trong hoặc chia ngoài điều hòa theo một tỉ số kép. |
| `\GeoHarmonicConjugate` | `\GeoHarmonicConjugate{id=D, of={A,B}, point=C}` | Dựng điểm liên hợp điều hòa của điểm `C` đối với đoạn thẳng `AB` sao cho `(AB, CD) = -1`. |
| `\GeoDivideSegment` | `\GeoDivideSegment{id=P, of={A,B}, ratio=r}` | Chia một đoạn thẳng theo một tỉ số đại số `k` cho trước. |

---

## 5. Phép Biến Hình Hình Học

Cả 9 lệnh đã nhận key–value, không có dạng đối số vị trí (ngoại lệ duy nhất là `\GeoPointReflect` ở nhóm 3). Từ 2.3 các phép biến hình tác động lên **điểm, đường thẳng và đường tròn phẳng** (khóa `point=`, `line=`, `circle=` hoặc `object=`); đối tượng trong không gian chỉ là điểm.

| Tên Lệnh | Cú Pháp | Ý Nghĩa / Chức Năng |
| :--- | :--- | :--- |
| `\GeoTranslation` | `\GeoTranslation{id=P', point=P, vector={dx,dy}}`; thay `point` bằng `line=` hoặc `circle=` | Tịnh tiến một điểm, đường thẳng hoặc đường tròn (phẳng) theo vectơ `(dx, dy)`. |
| `\GeoPointReflection` | `\GeoPointReflection{id=P', point=P, across=L}`; thay `point` bằng `line=` hoặc `circle=` | Ảnh của điểm, đường thẳng hoặc đường tròn qua `across`: đối xứng tâm khi `across` là điểm, đối xứng trục khi là đường thẳng (điểm còn qua mặt phẳng ở 3D). Có tên khác `\GeoReflection`. |
| `\GeoReflection` | `\GeoReflection{id=P', point=P, across=L}` | Tên khác của `\GeoPointReflection` (thêm ở 2.3). |
| `\GeoRotation` | `\GeoRotation{id=P', point=P, center=O, angle=deg}`; cũng `line=`, `circle=` | Quay một điểm, đường thẳng hoặc đường tròn (phẳng) góc `deg` độ, ngược chiều kim đồng hồ, quanh `O` (gốc tọa độ nếu bỏ `center`). Lệnh mới ở 2.3. |
| `\GeoHomothety` | `\GeoHomothety{id=P', center=O, point=P, ratio=k}`; thay `point` bằng `line=` hoặc `circle=` | Phép vị tự tâm `O` tỉ số `k`; bán kính đường tròn nhân với `|k|`. |
| `\GeoHomothetyCenter` | `\GeoHomothetyCenter{id=X, of={K1,K2}, branch=external|internal}` | Tâm vị tự (ngoài hoặc trong, mặc định ngoài) của hai đường tròn. |
| `\GeoHomotheticCenter` | `\GeoHomotheticCenter{id=X, of={K1,K2}, branch=external|internal}` | Bí danh đồng nghĩa với `\GeoHomothetyCenter`. |
| `\GeoInversion` | `\GeoInversion{id=P', point=P, circle=K}`; cũng `line=L` hoặc `object=K1` (đường tròn cần nghịch đảo) | Nghịch đảo qua đường tròn `K` (`OP * OP' = r^2`). Đường thẳng không qua tâm cho đường tròn qua tâm, đường thẳng qua tâm cho chính nó, đường tròn qua tâm cho đường thẳng, đường tròn khác cho đường tròn. |
| `\GeoGlideReflection` | `\GeoGlideReflection{id=P', point=P, across=L, vector={dx,dy}}`; cũng `line=`, `circle=` | Phép đối xứng trượt: phản chiếu qua đường thẳng `L` rồi tịnh tiến theo vectơ cho trước. |
| `\GeoSpiralCenter` | `\GeoSpiralCenter{id=S, segment1={A,B}, segment2={C,D}}` | Tâm của phép đồng dạng xoắn (quay kèm vị tự) biến đoạn `AB` thành đoạn `CD` (`A` thành `C`, `B` thành `D`). |
| `\GeoSimilarityCenter` | `\GeoSimilarityCenter{id=S, segment1={A,B}, segment2={C,D}}` | Bí danh đồng nghĩa với `\GeoSpiralCenter`. |

---

## 6. Hệ Trục Đẳng Phương, Tiếp Tuyến Chung & Phương Tích

Cả 5 lệnh nhận key–value; `\GeoRadicalAxis`, `\GeoRadicalCenter` và `\GeoBitangents` còn có dạng vị trí (đối số đầu không chứa dấu `=`). Khóa kết quả thống nhất là `id=` (các tên cũ `out=`, `result=` vẫn dùng được).

| Tên Lệnh | Cú Pháp | Ý Nghĩa / Chức Năng |
| :--- | :--- | :--- |
| `\GeoRadicalAxis` | `\GeoRadicalAxis{id=L, circles={K1,K2}}` hoặc `\GeoRadicalAxis{L}{K1,K2}`, `\GeoRadicalAxis{L}{K1}{K2}` | Trục đẳng phương của hai đường tròn (tập các điểm có cùng phương tích đối với cả hai). Hai đường tròn đồng tâm: một cảnh báo và đường thẳng không xác định (`nan`). |
| `\GeoRadicalCenter` | `\GeoRadicalCenter{id=P, circles={K1,K2,K3}}` hoặc `\GeoRadicalCenter{P}{K1,K2,K3}`, `\GeoRadicalCenter{P}{K1}{K2}{K3}` | Tâm đẳng phương của ba đường tròn (giao của ba trục đẳng phương). Ba tâm thẳng hàng: không xác định. `result=` là tên khác của `id=`. |
| `\GeoBitangents` | `\GeoBitangents{circle1=K1, circle2=K2, external={e1,e2}, internal={i1,i2}}` hoặc `\GeoBitangents{K1}{K2}{e1}{e2}` (dạng vị trí chỉ cho hai tiếp tuyến chung ngoài) | Các tiếp tuyến chung ngoài (`external`) và trong (`internal`) của hai đường tròn; số tiếp tuyến thực phụ thuộc vị trí tương đối, hai đường tròn đồng tâm không có. |
| `\GeoPower` | `\GeoPower{id=p, point=P, circle=K}` | Phương tích của điểm `P` đối với đường tròn `K`: `PO^2 - r^2` (số vô hướng). `out=` và `result=` là các tên khác của `id=`. |
| `\GeoTangentLength` | `\GeoTangentLength{id=t, point=P, circle=K}` | Độ dài tiếp tuyến kẻ từ `P` tới `K`: `sqrt(PO^2 - r^2)`; `P` nằm trong đường tròn thì không xác định (`nan`). `out=` và `result=` là các tên khác của `id=`. |

---

## 7. Bộ Giải Hình Học Đa Năng `\GeoSolve`

`\GeoSolve{type=<loại>, ...}` là động cơ giải trung tâm; mọi chế độ đều dùng key–value (không có dạng vị trí). Khóa kết quả thống nhất là `id=`: tên của kết quả chính, dù đó là điểm, đường thẳng, đường tròn hay số (từ 2.3; trước đó `id=` chỉ có nghĩa với kết quả là điểm). Các khóa kết quả riêng (`point-out`, `line-out`, `circle-out`, `out`, `points-out`...) vẫn dùng được và được ưu tiên hơn `id=`; các lệnh có nhiều kết quả (ví dụ `secant`, `tangent-points`) dùng `id=` cho điểm đầu. `result=` là tên khác của `id=` cho mọi loại.

Bảng dưới liệt kê **mọi** giá trị `type` (được sinh từ bảng khóa của tài liệu API) với các khóa mà chế độ đó đọc.

| `type` | Ý nghĩa | Khóa liên quan |
| :--- | :--- | :--- |
| `random-points` | Sinh điểm ngẫu nhiên (`count`, `seed`, `prefix`, miền `range-x`...). | `point-out`, `point`, `sphere`, `center-out`, `segment1`, `segment2`, `ratio-out`, `angle-out`, `center`, `ratio`, `angle`, `radius`, `power`, `wrt`, `of`, `in`, `circle`, `count`, `prefix`, `on`, `range`, `angle-range`, `range-x`, `range-y`, `range-z` |
| `inversion` | Nghịch đảo một điểm qua đường tròn (xem `\GeoInversion`). | `line`, `point-out`, `line-out`, `point`, `sphere`, `center-out`, `radius-out`, `center`, `radius`, `power`, `wrt`, `of`, `circle-out`, `circle`, `circle1`, `circle2` |
| `spiral` | Phép đồng dạng xoắn (quay và vị tự) một điểm. | `line`, `point-out`, `line-out`, `point`, `center-out`, `radius-out`, `center`, `ratio`, `angle`, `of`, `circle-out`, `circle` |
| `spiral-center` | Tâm phép đồng dạng xoắn biến đoạn này thành đoạn kia. | `point-out`, `center-out`, `segment1`, `segment2`, `ratio-out`, `angle-out` |
| `line-plane-intersect` | Giao của đường thẳng và mặt phẳng (3D). | `line`, `plane`, `point-out` |
| `line-line-intersect` | Giao của hai đường thẳng (2D, hoặc 3D khi cắt nhau). | `point-out`, `line1`, `line2`, `lines` |
| `plane-plane-intersect` | Giao tuyến của hai mặt phẳng. | `plane1`, `plane2`, `line-out` |
| `skew-lines` | Khoảng cách, chân và đường vuông góc chung của hai đường chéo nhau. | `line1`, `line2`, `dist-out`, `foot1-out`, `foot2-out`, `perp-line-out`, `mid-out` |
| `plane-sphere-intersect` | Đường tròn giao của mặt phẳng và mặt cầu (tâm, bán kính). | `plane`, `sphere`, `center-out`, `radius-out` |
| `project` | Hình chiếu của một điểm lên đường thẳng hoặc mặt phẳng. | `point-out`, `point`, `onto`, `dist-out` |
| `reflect` | Điểm đối xứng của một điểm (hoặc ảnh của đường thẳng, khi có `line=`) qua điểm, đường hoặc mặt phẳng. | `point-out`, `point`, `across`; với `line` thay cho `point`: `line-out` (ảnh của đường thẳng) |
| `tangent-points` | Hai tiếp điểm và hai tiếp tuyến kẻ từ một điểm tới đường tròn. | `point`, `circle`, `points-out`, `lines-out` |
| `arc-midpoint` | Điểm chính giữa của một cung. | `circle`, `from`, `to`, `ref-point`, `which`, `point-out` |
| `segment-segment-intersect` | Giao của hai đoạn (hoặc tia, đường thẳng) theo `domain`. | `segment1`, `segment2`, `domain`, `point-out` |
| `segment-circle-intersect` | Giao của đoạn (hoặc tia) và đường tròn. | `segment1`, `circle`, `domain`, `points-out`, `point-out`, `which` |
| `parallel-tangents` | Hai tiếp tuyến của đường tròn song song với một đường cho trước. | `line`, `circle`, `lines-out` |
| `isogonal-line` | Đường đẳng giác của một đường qua đỉnh của tam giác. | `line`, `points`, `line-out` |
| `angle-copy` | Quay một điểm quanh đỉnh theo góc có dấu cho trước. | `between`, `vertex`, `point`, `point-out` |
| `line-bisector` | Phân giác của hai đường thẳng. | `lines`, `which`, `line-out` |
| `distance` | Khoảng cách giữa hai đối tượng. | `from`, `to`, `out` |
| `angle` | Góc (độ) và cos, sin của nó. | `out`, `between`, `cos-out`, `sin-out` |
| `tetrahedron-volume` | Thể tích tứ diện. | `points`, `out` |
| `triangle-area` | Diện tích tam giác. | `points`, `out` |
| `line-conic-intersect` | Giao của đường thẳng và conic. | `line`, `conic`, `points-out` |
| `area` | Diện tích đa giác hoặc hình tròn. | `point-out`, `points`, `sphere`, `out`, `of`, `into`, `vertices`, `signed` |
| `perimeter` | Chu vi. | `sphere`, `out`, `of`, `into` |
| `perspective-triangles` | Tâm và trục phối cảnh của hai tam giác. | `point-out`, `line-out`, `center-out`, `tri1`, `tri2`, `axis-out` |
| `isogonal-conjugate` | Liên hợp đẳng giác của một điểm. | `point-out`, `point`, `triangle` |
| `isotomic-conjugate` | Liên hợp đẳng trọng của một điểm. | `point-out`, `point`, `triangle` |
| `cyclocevian-conjugate` | Liên hợp cyclocevian của một điểm. | `point-out`, `point`, `triangle` |
| `simson-line` | Đường Simson của một điểm trên đường tròn ngoại tiếp. | `line-out`, `point`, `triangle` |
| `steiner-line` | Đường Steiner của một điểm trên đường tròn ngoại tiếp. | `line-out`, `point`, `triangle` |
| `trilinear-polar` | Đường cực tam tuyến của một điểm. | `line-out`, `point`, `triangle` |
| `orthic-axis` | Trục trực tâm của tam giác. | `line-out`, `triangle` |
| `mixtilinear-circle` | Đường tròn mixtilinear nội tiếp tại một đỉnh. | `point-out`, `center-out`, `radius-out`, `triangle`, `vertex`, `touch-out`, `circle-out` |
| `polar-line` | Đường đối cực của một điểm đối với đường tròn. | `line-out`, `point`, `sphere`, `circle` |
| `pole-point` | Cực của một đường thẳng đối với đường tròn. | `line`, `point-out`, `line1`, `sphere`, `circle` |
| `polar-triangle` | Tam giác đối cực. | `sphere`, `of`, `triangle`, `circle`, `triangle-out` |
| `secant` | Cát tuyến qua một điểm theo góc hoặc độ dài dây. | `point-out`, `line-out`, `point`, `points-out`, `angle`, `circle`, `param`, `chord-length` |
| `chord-of-contact` | Dây tiếp xúc (nối hai tiếp điểm) kẻ từ một điểm. | `point-out`, `line-out`, `point`, `points-out`, `circle` |
| `common-tangent` | Tiếp tuyến chung của hai đường tròn. | `line-out`, `points-out`, `circle1`, `circle2`, `circles`, `branch`, `which` |
| `chord-of-length` | Dây có độ dài cho trước qua một điểm. | `line`, `point-out`, `line-out`, `point`, `points-out`, `angle`, `circle`, `chord-length` |
| `butterfly-chord` | Dây cánh bướm. | `point-out`, `line-out`, `point`, `points-out`, `circle`, `lines`, `mid`, `which` |
| `apollonius-circle` | Đường tròn Apollonius của tam giác tại một đỉnh. | `points`, `center-out`, `radius-out`, `ratio`, `triangle`, `vertex`, `circle-out` |
| `isodynamic1` | Điểm đẳng động thứ nhất. | `point-out`, `triangle` |
| `isodynamic2` | Điểm đẳng động thứ hai. | `point-out`, `triangle` |
| `circle-tangent-ppl` | Đường tròn qua hai điểm và tiếp xúc một đường thẳng. | `line`, `points`, `center-out`, `radius-out`, `touch-out`, `circle-out`, `circles-out`, `solution` |
| `circle-tangent-pll` | Đường tròn qua một điểm và tiếp xúc hai đường thẳng. | `line1`, `line2`, `point`, `center-out`, `radius-out`, `circle-out`, `lines`, `solution` |
| `circle-tangent-ppc` | Đường tròn qua hai điểm và tiếp xúc một đường tròn. | `points`, `sphere`, `center-out`, `radius-out`, `touch-out`, `circle-out`, `circle`, `solution` |
| `circle-tangent-llr` | Đường tròn bán kính cho trước tiếp xúc hai đường thẳng. | `line1`, `line2`, `center-out`, `radius-out`, `radius`, `circle-out`, `lines`, `solution` |
| `circle-tangent-ccc` | Đường tròn tiếp xúc ba đường tròn (Apollonius, Soddy). | `center-out`, `radius-out`, `circle-out`, `circle1`, `circle2`, `circle3`, `circles`, `contact`, `mode` |
| `polygon-area` | Diện tích đa giác (có hoặc không dấu). | `point-out`, `points`, `out`, `of`, `into`, `vertices`, `signed` |
| `power` | Phương tích của điểm đối với đường tròn. | `point-out`, `point`, `from`, `out`, `wrt`, `of`, `into`, `in`, `circle`, `circle1`, `tangent-length`, `power-out` |
| `tangent-length` | Độ dài tiếp tuyến từ điểm tới đường tròn. | `point-out`, `point`, `from`, `out`, `wrt`, `of`, `into`, `in`, `circle`, `circle1`, `tangent-length`, `power-out` |
| `radical-center` | Tâm đẳng phương của ba đường tròn. | `point-out`, `points`, `out`, `into`, `circle-out`, `circle1`, `circle2`, `circle3`, `circles`, `orthogonal-circle` |
| `barycentric-coords` | Tọa độ trọng tâm của một điểm. | `point`, `out`, `of`, `into`, `triangle`, `in`, `coords-out` |
| `barycentric` | Tọa độ trọng tâm của một điểm (tên khác). | `point`, `out`, `of`, `into`, `triangle`, `in`, `coords-out` |
| `line-circle-intersect` | Giao của đường thẳng và đường tròn. | `line`, `point-out`, `line1`, `points-out`, `circle`, `circle1`, `which`, `other-than`, `filter` |
| `line-circle-other-intersect` | Giao điểm thứ hai của đường thẳng và đường tròn, khác `other-than`. | `line`, `point-out`, `line1`, `points-out`, `circle`, `circle1`, `which`, `other-than`, `filter` |
| `circle-circle-intersect` | Giao của hai đường tròn. | `point-out`, `points-out`, `circle`, `circle1`, `circle2`, `circles`, `which`, `other-than`, `filter` |
| `circle-circle-other-intersect` | Giao điểm thứ hai của hai đường tròn, khác `other-than`. | `point-out`, `points-out`, `circle`, `circle1`, `circle2`, `circles`, `which`, `other-than`, `filter` |
| `common-perpendicular` | Đường vuông góc chung của hai đường chéo nhau. | `line1`, `line2`, `dist-out`, `foot1-out`, `foot2-out`, `perp-line-out`, `mid-out` |

Bộ lọc nghiệm ngữ nghĩa cho các chế độ giao điểm: `filter = near-point / far-point / on-segment` (cùng `ref-point`, `segment`).

---

## 8. Đo Đạc & Tính Toán Metric

Bốn lệnh đo (`\GeoDistance`, `\GeoAngle`, `\GeoPolygonArea`, `\GeoPolygonSignedArea`) viết được bằng key–value hoặc bằng đối số vị trí, và cho cùng một số; khóa kết quả là `id=` (`out=` và `into=` là tên khác). Các lệnh còn lại đọc hoặc in giá trị đã có.

| Tên Lệnh | Cú Pháp | Ý Nghĩa / Chức Năng |
| :--- | :--- | :--- |
| `\GeoDistance` | `\GeoDistance{id=d, from=A, to=B}`; `\GeoDistance{d}{A,B}`; `\GeoDistance{d}{A}{B}`; `\GeoDistance{A,B}` (chỉ in) | Khoảng cách giữa hai điểm, từ điểm tới đường thẳng hoặc mặt phẳng, hoặc giữa hai đường thẳng (kể cả chéo nhau). Khóa `from`/`to` còn viết được `points={A,B}` hoặc `between={A,B}`. |
| `\GeoAngle` | `\GeoAngle{id=a, of={A,O,B}, unit=deg}`; `\GeoAngle{a}{A,O,B}`; `\GeoAngle{a}{A}{O}{B}`; `\GeoAngle{A,O,B}` (chỉ in) | Góc `AOB` (đỉnh `O`, độ hoặc `unit=rad`), hoặc góc giữa hai đường thẳng `between={L,M}` (`lines=`); `directed=true` cho góc có dấu. Cạnh dài 0 cho `nan` kèm cảnh báo. |
| `\GeoPolygonArea` | `\GeoPolygonArea{id=S, points={A,B,C,...}}`; `\GeoPolygonArea{S}{A,B,C,...}`; `\GeoPolygonArea{A,B,C,...}` (chỉ in) | Diện tích (luôn không âm) của đa giác theo tọa độ các đỉnh (công thức dây giày). |
| `\GeoPolygonSignedArea` | `\GeoPolygonSignedArea{id=S, points={A,B,C,...}}`; `\GeoPolygonSignedArea{S}{A,B,C,...}` | Diện tích có hướng: dương khi các đỉnh đi ngược chiều kim đồng hồ, âm khi ngược lại. |
| `\GeoVal` | `\GeoVal{id.thuộc_tính}`; `\GeoVal{scalar}` | Giá trị số của một thuộc tính hoặc scalar, khai triển được; thiếu thì `nan`. |
| `\GeoValP` | `\GeoValP{id.thuộc_tính}` | Như `\GeoVal` nhưng đặt trong ngoặc, dùng an toàn khi lũy thừa hoặc dấu âm (`\GeoValP{x}^2`). |
| `\GeoValCheck` | `\GeoValCheck{id.thuộc_tính}` | Kiểm tra đối tượng và thuộc tính có tồn tại (báo theo `on-error`), không in gì. |
| `\GeoValStrict` | `\GeoValStrict{id.thuộc_tính}` | Như `\GeoValCheck` rồi in giá trị; thiếu dữ liệu thì báo và cho `nan`. Không khai triển được. |
| `\GeoCalc` | `\GeoCalc{biểu thức}` | Tính biểu thức l3fp (kể cả `\GeoValP{...}` bên trong); khai triển được, tối đa khoảng 16 chữ số; `-0` thành `0`. |
| `\GeoNum` | `\GeoNum{id.thuộc_tính}` hoặc `\GeoNum{biểu thức}` | Khai triển hoàn toàn thành số, để nhúng vào lệnh vẽ TikZ (`(\GeoNum{A.x}, \GeoNum{A.y})`). |
| `\GeoGet` | `\GeoGet{id=id.thuộc_tính, format=surd, precision=4, into=\macro}` | Gán giá trị đã định dạng vào một macro, không in. |
| `\GeoPrint` | `\GeoPrint[format=surd, precision=4]{id}`; `\GeoPrint{id.thuộc_tính}` | In tọa độ, phương trình hoặc giá trị theo dạng toán học (`surd`, `frac`, `dec`, `raw`). |

---

## 9. Bộ Khẳng Định & Kiểm Chứng Hình Học (Assertions & Predicates)

Hai họ lệnh cùng một quy ước: `[tùy chọn]{danh sách đối tượng}`; `\GeoIf...` thêm hai nhóm `{then}{else}` ở cuối. Mọi đối tượng trong danh sách đều được kiểm tra (từ 2.3; trước đó chỉ đọc 3, 4 hoặc 3 đối tượng đầu), số đối tượng sai là một cảnh báo (FAIL với `\GeoAssert`, nhánh else với `\GeoIf`); `\GeoSetup{compat=2.2}` quay về cách đọc cũ. Dạng cũ `\GeoIfCollinear{A}{B}{C}{then}{else}` (mỗi điểm một nhóm) **không** còn được hỗ trợ.

### A. Bộ Kiểm Chứng Tương Đối (Assertion Engine - Hỗ Trợ Xuất Sai Số & Trạng Thái)

Tùy chọn chung: `tol=` (mặc định 1e-7, sai số tương đối), `status-out=<tên>` (PASS/FAIL), `error-out=<tên>` (sai số), `print=true|false`. Đối tượng cũng viết được bằng khóa `objects={...}` (hoặc `points=`, `lines=`, `circles=`, `point1=`, `line1=`...).

| Tên Lệnh | Cú Pháp | Ý Nghĩa / Chức Năng |
| :--- | :--- | :--- |
| `\GeoAssertCollinear` | `\GeoAssertCollinear[opts]{A,B,C,...}` | Các điểm thẳng hàng (từ 3 điểm). |
| `\GeoAssertConcyclic` | `\GeoAssertConcyclic[opts]{A,B,C,D,...}` | Các điểm đồng viên (từ 4 điểm). |
| `\GeoAssertConcurrent` | `\GeoAssertConcurrent[opts]{L1,L2,L3,...}` | Các đường thẳng đồng quy (từ 3 đường). |
| `\GeoAssertOrthogonal` | `\GeoAssertOrthogonal[opts]{L1,L2}` | Hai đường thẳng vuông góc (đúng 2 đối tượng). |
| `\GeoAssertTangent` | `\GeoAssertTangent[opts]{L,K}` | Đường thẳng tiếp xúc đường tròn, hoặc hai đường tròn tiếp xúc (đúng 2 đối tượng). |
| `\GeoAssertParallel`, `Midpoint`, `EqualDistances`, `Bisector`, `Supplementary`, `Power`, `EqualPower`, `Between`, `Inside` | xem mục 13.1 | Chín phép khẳng định thêm ở 2.3. |

### B. Bộ Rẽ Nhánh Điều Kiện Nhị Phân (Branching Predicates)

Tùy chọn: `tol=` (mặc định lấy từ `\GeoSetup{tol=}`, ban đầu 1e-9, so góc); `\GeoIfInside` thêm `strict=`. Dữ liệu không xác định cho nhánh else và một cảnh báo.

| Tên Lệnh | Cú Pháp | Ý Nghĩa / Chức Năng |
| :--- | :--- | :--- |
| `\GeoIfCollinear` | `\GeoIfCollinear[opts]{A,B,C,...}{then}{else}` | Các điểm thẳng hàng (từ 3 điểm). |
| `\GeoIfConcyclic` | `\GeoIfConcyclic[opts]{A,B,C,D,...}{then}{else}` | Các điểm đồng viên (từ 4 điểm). |
| `\GeoIfConcurrent` | `\GeoIfConcurrent[opts]{L1,L2,L3,...}{then}{else}` | Các đường thẳng đồng quy (từ 3 đường). |
| `\GeoIfParallel` | `\GeoIfParallel[opts]{L1,L2}{then}{else}` | Hai đường thẳng song song (hoặc trùng nhau). |
| `\GeoIfPerpendicular` | `\GeoIfPerpendicular[opts]{L1,L2}{then}{else}` | Hai đường thẳng vuông góc. |
| `\GeoIfTangent` | `\GeoIfTangent[opts]{Obj1,Obj2}{then}{else}` | Tiếp xúc đường - tròn hoặc tròn - tròn. |
| `\GeoIfInside` | `\GeoIfInside[opts]{P,A,B,C}{then}{else}` (hoặc `{P}{A,B,C}`) | Điểm `P` nằm trong (hoặc trên biên) tam giác `ABC`. |
| `\GeoIfDefined` | `\GeoIfDefined{id}{then}{else}` hoặc `\GeoIfDefined{id.thuộc_tính}{then}{else}` | Đối tượng (hoặc thuộc tính) tồn tại và hữu hạn, không phải `nan`; không bao giờ cảnh báo. Dùng trước khi viết số vào `\draw` (`nan` là lỗi cứng của TikZ). |

---

## 10. Quét Quỹ Tích & Tối Ưu Hóa Cực Trị

Cả ba lệnh có dạng `{khóa}{mã}` (`\GeoLocusPlot` thêm `[tùy chọn TikZ]` ở đầu): mã được chạy lại với mỗi giá trị của tham số `var` (một macro như `\t`) từ `from` đến `to`. Cặp khóa chung: `step=h` (độ dài mỗi khoảng) hoặc `steps=n` (số khoảng, tức n+1 giá trị). Từ 2.3 mỗi lần gọi bắt đầu từ giá trị mặc định (trước đó `from`, `to`, `var`... của lần gọi trước được giữ lại khi bỏ khóa); thiếu `to` là một cảnh báo và chỉ có một giá trị (tại `from`).

| Tên Lệnh | Cú Pháp | Ý Nghĩa / Chức Năng |
| :--- | :--- | :--- |
| `\GeoSweep` | `\GeoSweep{var=\t, from=a, to=b, step=h}{mã}` hoặc `steps=n` | Lặp mã với `t = a, a+h, ...` đến hết `b` (mặc định `from=0`, `step=1`); `step` âm đếm ngược. Dùng để kiểm tra sự biến thiên hoặc dựng hình lặp. |
| `\GeoOptimize` | `\GeoOptimize{var=\t, from=a, to=b, steps=n, mode=max|min, target=id.attr, opt-var-out=tên, opt-val-out=tên}{mã}` | Cực đại (`mode=max`, mặc định) hoặc cực tiểu của `target` theo tham số: quét lưới `steps` khoảng (mặc định 50, hoặc `step=h`), rồi tinh chỉnh quanh mẫu tốt nhất bằng tìm kiếm tỉ lệ vàng (`tol`, `max-iter`). Tham số và giá trị cực trị lưu vào scalar `opt-var-out`, `opt-val-out`. |
| `\GeoLocusPlot` | `\GeoLocusPlot[tùy chọn TikZ]{var=\u, from=a, to=b, steps=n, point=id, cycle=true, path-out=tên}{mã}` | Chạy mã qua n+1 giá trị và nối các vị trí của điểm `point` thành đường quỹ tích TikZ (mặc định `steps=50`; `draw=false` chỉ lưu tọa độ vào `path-out`). |

---

## 11. Xuất TikZ, Tự Động Gắn Nhãn & Trình Bày Đồ Họa

Mọi lệnh có tham số đều theo một quy ước: `[khóa]{danh sách đối tượng}`, trong đó danh sách là các ID cách nhau bằng dấu phẩy (không phải mỗi điểm một nhóm `{A}{B}{C}`); mỗi lần gọi bắt đầu từ giá trị mặc định. Từ 2.3, sai số lượng điểm (`\GeoDrawLine` cần đúng 2, `\GeoMarkRightAngle` và `\GeoMarkAngle` đúng 3, `\GeoMarkEqualSegments` số chẵn), đối tượng không tồn tại hoặc tọa độ không xác định (`nan`) chỉ cho một cảnh báo và điểm hoặc ký hiệu đó bị bỏ qua (trước đó ký hiệu được vẽ tại (0,0), còn `\GeoAutoLabel` và `\GeoAutoClip` làm TeX dừng với "Invalid operation fp_to_decimal(nan)").

| Tên Lệnh | Cú Pháp | Ý Nghĩa / Chức Năng |
| :--- | :--- | :--- |
| `\GeoExportTikZ` | `\GeoExportTikZ[projection=ortho|isometric|cabinet|cavalier|perspective, view={θ,φ}, angle=, foreshorten=, scale=, distance=, target={x,y,z}, axes=xy-depth|x-horizontal]{P1,P2,...}` | Xuất các điểm thành `\coordinate (ID) at (x,y);` của TikZ; điểm 3D được chiếu lên mặt phẳng theo `projection`. Tọa độ không hữu hạn được xuất thành (0,0) kèm cảnh báo; bộ kẹp biên $[-500,500]$ cm tránh lỗi tràn. |
| `\GeoAutoLabel` | `\GeoAutoLabel[distance=3.5mm, style=, leader=true, leader-style=, avoid={L1,...}, avoid-circles={K1,...}]{P1,P2,...}` | Tự đặt nhãn của các điểm theo hướng tránh tâm cụm điểm và các đường, đường tròn trong `avoid`; `leader=true` thêm đường gióng. |
| `\GeoAutoClip` | `\GeoAutoClip[padding=1, draw=true, fit-width=, fit-height=, outlier-factor=]{P1,K1,...}` | Tính khung chữ nhật bao các điểm, đường tròn, tam giác đã cho và thiết lập `\clip` quanh hình (xem bảng khóa `fastgeo/auto clip`); điểm không xác định bị bỏ khỏi khung. |
| `\GeoDrawLine` | `\GeoDrawLine[overshoot=0.6, style=]{A,B}` | Vẽ đường thẳng qua `A`, `B`, kéo dài `overshoot` về hai phía. |
| `\GeoMarkRightAngle` | `\GeoMarkRightAngle[size=0.22, style=, fill=]{A,B,C}` | Ký hiệu góc vuông tại đỉnh `B` (điểm **giữa**) của góc `ABC`. |
| `\GeoMarkAngle` | `\GeoMarkAngle[radius=0.45, arcs=1, gap=, label=, eccentricity=, style=, label-style=]{B,A,C}` | Cung ký hiệu góc `BAC` (đỉnh là điểm **giữa** `A`) kèm nhãn tùy chọn. |
| `\GeoMarkEqualSegments` | `\GeoMarkEqualSegments[ticks=1, size=0.12, gap=0.05, style=]{A,B,C,D}` | Gạch đánh dấu hai đoạn bằng nhau `AB`, `CD` (các điểm lấy theo từng cặp: `AB`, `CD`, ...); `ticks=2` cho gạch đôi. |
| `\GeoActivateLayers` | `\GeoActivateLayers` | Bật các lớp vẽ `geo-fill`, `geo-grid`, `main`, `geo-main`, `geo-nodes` của TikZ để màu tô không đè lên nét và điểm. |
| `\GeoActivatePrintStyles` | `\GeoActivatePrintStyles` | Bộ kiểu nét an toàn cho in đơn sắc/thang xám (nét liền, nét đứt, độ đậm khác nhau, không dựa vào màu). |
| `\GeoPrintLegend` | `\GeoPrintLegend[format=surd, precision=4, lang=en, header=true, align={c c l}, label-obj=, label-type=, label-val=]{P1,K1,...}` | Bảng chú giải: tên, loại và dữ liệu của các đối tượng. |
| `\GeoLegendBox` | `\GeoLegendBox[...]{P1,K1,...}` | Như `\GeoPrintLegend` với cột dữ liệu rộng 0.62 bề rộng dòng (ngắt dòng, tránh `Overfull \hbox`). |

---

## 12. Môi Trường Trình Bày Mã Lệnh & Tiện Ích Văn Bản

Ba mục này chỉ phục vụ trình bày mã nguồn trong tài liệu; chúng không dựng hay tính hình học. `GeoCode` cần gói `fancyvrb` được nạp **trước** `\begin{document}` (nếu không, `\begin{GeoCode}` là lỗi "Environment GeoCode undefined": bộ quét verbatim của LaTeX chỉ dừng ở `\end{verbatim}` nên không có phương án thay thế).

| Tên Lệnh / Môi Trường | Cú Pháp | Ý Nghĩa / Chức Năng |
| :--- | :--- | :--- |
| `GeoCode` *(môi trường)* | `\begin{GeoCode}[tùy chọn fancyvrb] ... \end{GeoCode}` | Hiển thị nguyên văn mã nguồn (verbatim của `fancyvrb`): đánh số dòng bên trái (`numbersep=5pt`), cỡ chữ `\small`, `commandchars=none` nên `\`, `{`, `}` là ký tự thường. Tùy chọn trong `[...]` ghi đè mặc định (ví dụ `[fontsize=\scriptsize, numbers=none]`). Được định nghĩa ở `\begin{document}` nếu `fancyvrb` đã nạp và tên `GeoCode` chưa bị dùng. |
| `\GeoCodeRule` | `\GeoCodeRule[màu]` | Kẻ đường ngang dài bằng `\linewidth`, dày 0.6pt, màu mặc định `gray!40` (cần `xcolor` hoặc `color`; không có thì nét đen). |
| `\GeoVerbatimSetup` | `\GeoVerbatimSetup` | Gọi `\fvset{commandchars=none, numbers=left, numbersep=6pt}`: đặt mặc định cho **mọi** môi trường verbatim của `fancyvrb` từ đó về sau (kể cả `Verbatim` của bạn, nay có số dòng). Không nhận đối số; không làm gì nếu `fancyvrb` chưa nạp. |

## 13. Bản Đồ Phần Thêm Ở Bản 2.3

Mục này chỉ liệt kê **những gì bản 2.3 thêm hoặc đổi so với 2.2.0** và chỉ tới mục chứa cú pháp đầy đủ; các mục 3-12 ở trên đã được cập nhật cho 2.3. Thay đổi hành vi và cách quay về cũ: `UPGRADING.md`; lịch sử đầy đủ: `CHANGELOG.md`; ví dụ chạy được: Phần IV của sổ tay (`reference-commands.tex`, sinh từ `tools/reference_data.py`).

### 13.1 Lệnh mới

| Lệnh | Mục | Ghi chú |
| :--- | :--- | :--- |
| `\GeoAssertParallel`, `Midpoint`, `EqualDistances`, `Bisector`, `Supplementary`, `Power`, `EqualPower`, `Between`, `Inside` | 9.A | cùng quy ước `[tùy chọn]{danh sách}`; đối số không xác định cho FAIL với sai số `nan` |
| `\GeoIfInside` | 9.B | `{P,A,B,C}{then}{else}` hoặc `{P}{A,B,C}{then}{else}` |
| `\GeoRotation`, `\GeoReflection` | 5 | quay và đối xứng điểm, đường thẳng, đường tròn |

### 13.2 Chế độ mới

| Chế độ | Mục | Ghi chú |
| :--- | :--- | :--- |
| `\GeoSolve`: `tangent-points`, `arc-midpoint`, `segment-segment-intersect`, `segment-circle-intersect` (khóa `domain=segment|ray|line`), `reflect` với `line=`, `parallel-tangents`, `isogonal-line`, `angle-copy`, `line-bisector` | 7 | `tangent-points`, `parallel-tangents` có hai kết quả: dùng `points-out`, `lines-out` (`id=` ở đó là một cảnh báo) |
| `\GeoPoint{type=parallelogram, of={A,B,C}}` (đỉnh thứ tư `A + C - B`) và `type=tangent-contact, of={K1,K2}` (tiếp điểm của hai đường tròn tiếp xúc) | 2 | kết quả không xác định (`nan`) kèm cảnh báo khi hai đường tròn không tiếp xúc |
| dạng key–value của tám lệnh dựng cốt lõi (`\GeoOrthocenter{id=H, of={A,B,C}}`...) | 3 | dạng vị trí cũ không đổi |
| phép biến hình cho đường thẳng và đường tròn (`line=`, `circle=`, `object=`); nghịch đảo đường thẳng và đường tròn | 5 | |
| `steps=` và `step=` cho `\GeoSweep`, `\GeoOptimize`, `\GeoLocusPlot` | 10 | |

### 13.3 Khóa mới

| Khóa | Ý nghĩa |
| :--- | :--- |
| `\GeoSetup{compat=2.1|2.2|2.3}` | `2.2` và `2.1` phục hồi hành vi cũ (xem `UPGRADING.md`); mặc định `2.3` |
| `assert-legacy` | `\GeoAssert...` và `\GeoIf...` bỏ qua đối tượng thừa như trước 2.3 (kèm cảnh báo) |
| `snap-zero` | tọa độ giao điểm nhỏ hơn 1e-13 kích thước hình là 0 (nhiễu làm tròn); mặc định bật |
| `preamble-commands` | định nghĩa tám lệnh vỏ bọc ngay ở preamble |
| `\GeoAutoClip[fit-width=, fit-height=]` | đặt đơn vị của hình để hộp cắt đạt kích thước cho trước |
| `\GeoAutoClip[outlier-factor=, outlier-arrows=, outlier-style=]` | loại điểm xa khỏi hộp, tùy chọn vẽ mũi tên |
| `\GeoSolve{id=...}` | khóa kết quả chung cho mọi `type` (số, điểm, đường thẳng, đường tròn) |

### 13.4 Hành vi đổi (chi tiết ở `UPGRADING.md`)

- `\GeoAssert...` và `\GeoIf...` kiểm tra mọi đối tượng và số đối tượng.
- Đường thẳng qua hai điểm trùng nhau (và trung trực của hai điểm trùng nhau) là không xác định (`nan`), không phải `0x + 0y + 0 = 0`; `legacy-zero=true` giữ số 0.
- Trục đẳng phương của hai đường tròn đồng tâm là không xác định (`nan`).
- `\GeoSweep`, `\GeoOptimize`, `\GeoLocusPlot` bắt đầu mỗi lần gọi từ giá trị mặc định.
- Lệnh vẽ và nhãn bỏ qua điểm không xác định (một cảnh báo) thay vì vẽ tại (0,0) hoặc làm TeX dừng.

---

*Các mục 3-12 được cập nhật cho bản 2.3; mục 1 và 2 còn ghi `{...}` thay cho cú pháp cụ thể (xem `docs/fastgeo-api-reference.md`).*

## 14. Gói Vẽ Chung `fastgeo-draw.sty` (Sau 2.3.0, Phiên Bản 0.2.0)

Gói riêng (`\usepackage{fastgeo-draw}`, nạp cả `fastgeo` và `tikz`); chi tiết, ví dụ và kiểm thử: `docs/fastgeo-draw-reference.md`. Chỉ dùng API công khai của fastgeo; theme từ 0.2.0; từ Pha 4 các lệnh vẽ của `fastgeo.sty` (`\GeoDrawLine`, `\GeoMarkRightAngle`, `\GeoMarkAngle`, `\GeoMarkEqualSegments`, `\GeoAutoLabel`, `\GeoLocusPlot`, các kiểu `geo primary`...) lấy kiểu mặc định từ theme; `\GeoSetup{themes=false}` tắt.

| Tên | Cú pháp | Ý nghĩa |
| :--- | :--- | :--- |
| `geofigure` *(môi trường)* | `\begin{geofigure}[tùy chọn tikzpicture] ... \end{geofigure}` | `tikzpicture` có phạm vi đối tượng riêng (`\GeoScopeBegin/End`) và cấu hình `\GeoSetup` riêng (`\GeoSetupPush/Pop`). |
| `\GeoDrawPoint` | `\GeoDrawPoint[size=1.4pt]{A,B,...}` | Chấm tròn tại mỗi điểm. |
| `\GeoDrawSegment` | `\GeoDrawSegment[extend=d]{A,B}` | Đoạn `AB`, kéo dài thêm `d` ở hai đầu. |
| `\GeoDrawStraight` | `\GeoDrawStraight[length=d]{L}` | Đường thẳng `L` (đối tượng) dưới dạng đoạn dài `d` mỗi bên điểm gốc. |
| `\GeoDrawCircle` | `\GeoDrawCircle{K1,K2,...}` | Đường tròn phẳng. |
| `\GeoDrawArc` | `\GeoDrawArc{Ar1,...}` | Cung phẳng. |
| `\GeoDrawPolygon` | `\GeoDrawPolygon{A,B,C,...}` | Đa giác khép kín (từ 3 điểm). |
| `\GeoDefineTheme` | `\GeoDefineTheme{tên}{phần tử={tùy chọn}, ..., inherits=cha}` | Định nghĩa theme (tên đã có: một cảnh báo, giữ bản cũ). Ba tầng: của theme, của cha, `default`. |
| `\GeoTheme` | `\GeoTheme{tên}` | Theme của cả tài liệu từ đây; `geofigure[theme=tên]` cho một hình. |
| `\GeoThemeStyle` | `\GeoThemeStyle{phần tử}` | Khai triển được: tùy chọn của phần tử trong theme hiện hành. |
| `\GeoDrawLabel` | `\GeoDrawLabel[pos=below, text=...]{A,B,...}` | Tên điểm là một `node`. |

Tùy chọn không phải khóa của lệnh là tùy chọn TikZ. Đối tượng không tồn tại, không xác định (`nan`) hoặc sai loại: **một cảnh báo** và bị bỏ qua; sai số lượng: một cảnh báo, không vẽ gì; không bao giờ là lỗi.
