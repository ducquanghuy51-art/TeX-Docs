# Báo Cáo Tổng Hợp Kỹ Thuật: Đánh Giá Toàn Diện Các Giới Hạn Cốt Lõi Của Thư Viện FastGeo Qua 22 Ví Dụ Thực Nghiệm

**Mã tài liệu:** `EVAL-EXAMPLE-01`  
**Dự án:** GeoCompute - LaTeX3 / Expl3 Computational Geometry Engine  
**Vị trí lưu trữ:** `d:\1. TexLive Wrapper\Package_Sources\GeoCompute\evaluation\example_evaluation\example_evaluation_01.md`  
**Ngày lập báo cáo:** 08/11/2026  
**Đơn vị thực hiện:** Antigravity AI Pair Programmer & GeoCompute Engineering Team  

---

## MỤC LỤC TỔNG QUAN

1. [Giới thiệu & Phạm vi Tổng hợp](#1-giới-thiệu--phạm-vi-tổng-hợp)
2. [Các Lỗi Hệ Thống & Khuyết Tật Kiến Trúc Nghiêm Trọng](#2-các-lỗi-hệ-thống--khuyết-tật-kiến-trúc-nghiêm-trọng)
   * 2.1. Lỗi Mở rộng Token (Token List Expansion Failure) trong `\GeoSolve`
   * 2.2. Lỗi Trình Phân Tích (Parser Crash) khi Định danh Chứa Dấu Gạch Dưới (`_`)
   * 2.3. Bất Tương Thích Kiểu Dữ Liệu giữa `\GeoPrint` và TikZ Math Parser
   * 2.4. Tính Bất Nhất trong Cú pháp Khóa-Giá Trị (Key-Value Inconsistency)
3. [Khoảng Trống Tính Năng Dựng Hình Hình Học (Missing Constructors)](#3-khoảng-trống-tính-năng-dựng-hình-hình-học-missing-constructors)
   * 3.1. Nhóm Dựng Hình Phi Tuyến (Đường Tròn & Conic)
   * 3.2. Nhóm Các Đường & Tâm Cổ Điển Trong Tam Giác
   * 3.3. Nhóm Phép Biến Hình & Hình Chiếu
4. [Thiếu Hụt Mô-đun Đo Đạc, Kiểm Chứng & Tối Ưu Hóa (Metrics & Verification)](#4-thiếu-hụt-mô-đun-đo-đạc-kiểm-chứng--tối-ưu-hóa-metrics--verification)
   * 4.1. Đo Đạc Khoảng Cách, Góc & Diện Tích
   * 4.2. Kiểm Chứng Tính Đồng Viên & Thẳng Hàng
   * 4.3. Khảo Sát Cực Trị & Quét Tham Số (Parameter Sweeper)
5. [Hạn Chế Trong Tầng Hiển Thị Đồ Họa & Xuất TikZ](#5-hạn-chế-trong-tầng-hiển-thị-đồ-họa--xuất-tikz)
   * 5.1. Xung Đột Nhãn Điểm (Label Collision)
   * 5.2. `\GeoExportTikZ` Thiếu Cơ Chế Xuất Đối Tượng Bậc Cao
   * 5.3. Hộp Chú Giải (Legend Box) Chưa Được Chuẩn Hóa
6. [Bảng Ma Trận Đối Chiếu Giới Hạn Qua 22 Ví Dụ Thực Nghiệm](#6-bảng-ma-trận-đối-chiếu-giới-hạn-qua-22-ví-dụ-thực-nghiệm)
7. [Lộ Trình Nâng Cấp Kiến Trúc FastGeo v2.0 (Architectural Roadmap)](#7-lộ-trình-nâng-cấp-kiến-trúc-fastgeo-v20-architectural-roadmap)

---

## 1. Giới thiệu & Phạm vi Tổng hợp

Trong quá trình phát triển và kiểm thử gói lệnh tính toán hình học `fastgeo.sty` (viết trên nền tảng LaTeX3 / Expl3), một hệ thống gồm **22 bộ ví dụ chuyên sâu** đã được xây dựng và biên dịch kiểm thử độc lập:
* **4 Định lý Hình học Cổ điển:** Định lý Feuerbach (`feuerbach_theorem`), Đường thẳng Simson & Steiner (`simson_steiner_olympiad`), Điểm Brocard (`brocard_theorem`), Đường tròn Descartes-Soddy (`descartes_soddy_circles`).
* **18 Bài toán Hình học Thi Chọn Học sinh Giỏi Quốc gia Việt Nam (VMO):** Từ VMO 2026 lùi liên tục đến VMO 2009 (`vmo_2026_geometry` $\rightarrow$ `vmo_2009_geometry`).

Tất cả 22 ví dụ đều được lập trình với chuẩn mực tài liệu 5 trang, bao gồm đề bài trong `problembox`, phân tích giải tích, đồ thị TikZ sắc nét với hộp chú giải độc lập, bảng dữ liệu trích xuất tự động qua `\GeoPrint`, và mã nguồn tái lập 100%.

Báo cáo này tổng hợp một cách **trung thực, chi tiết và có hệ thống** toàn bộ các hạn chế, lỗi kỹ thuật và khiếm khuyết kiến trúc đã được ghi nhận tại 22 tập tin `limitations_evaluation.md` đơn lẻ, nhằm cung cấp cơ sở dữ liệu kỹ thuật vững chắc cho việc tái cấu trúc thư viện trong phiên bản FastGeo v2.0.

---

## 2. Các Lỗi Hệ Thống & Khuyết Tật Kiến Trúc Nghiêm Trọng

### 2.1. Lỗi Mở rộng Token (Token List Expansion Failure) trong `\GeoSolve`
* **Mô tả hiện tượng:** Khi người dùng khai báo giao điểm của hai đường thẳng bằng cú pháp tự động:
  ```latex
  \GeoPoint{ id = M, type = intersection, lines = {line1, line2} }
  ```
  hoặc gọi macro giải hệ phương trình tuyến tính:
  ```latex
  \GeoSolve{ type = line-line-intersect, lines = {L1, L2}, result = M }
  ```
  bộ nhân Expl3 không mở rộng các biến danh sách token trước khi chuyển vào hàm phân tách `\__fastgeo_solve_intersection:nn`. Kết quả là các hệ số đại số $a_1, b_1, c_1, a_2, b_2, c_2$ không được nạp vào ma trận tính định thức Cramer, dẫn đến việc biến tọa độ luôn trả về giá trị mặc định $(0, 0)$.
* **Phạm vi ảnh hưởng:** Xuất hiện ở **100% các ví dụ** có chứa giao điểm đường thẳng động (từ VMO 2026 đến VMO 2009).
* **Giải pháp khắc phục tạm thời:** Toàn bộ các ví dụ buộc phải tính tọa độ giải tích ngoài lề (qua Python hoặc Node.js) rồi nạp thủ công tọa độ cố định qua khóa `pos = {x, y}`.

### 2.2. Lỗi Trình Phân Tích (Parser Crash) khi Định danh Chứa Dấu Gạch Dưới (`_`)
* **Mô tả hiện tượng:** Khi đặt tên điểm hoặc đường tròn theo quy ước toán học thông thường chứa chỉ số dưới, ví dụ: `M_0`, `A_opt`, `c_O`, `w_DMN`, `T_1`, trình phân tích cú pháp Expl3 sập hoàn toàn với thông báo lỗi nghiêm trọng:
  ```
  ! LaTeX3 Error: Invalid operation abs(())
  ```
* **Bản chất kỹ thuật:** Macro `\__fastgeo_split_id_field:n` chia tách chuỗi định danh nhưng không khử toán tử subscript `_` của TeX trước khi chuyển token vào bộ đánh giá số học `\fp_eval:n`.
* **Giải pháp khắc phục tạm thời:** Người dùng bắt buộc phải làm phẳng tên biến thành chuỗi chữ-số viết liền (ví dụ: `M0`, `Aopt`, `cO`, `wDMN`, `T1`).

### 2.3. Bất Tương Thích Kiểu Dữ Liệu giữa `\GeoPrint` và TikZ Math Parser
* **Mô tả hiện tượng:** Người dùng mong muốn sử dụng trực tiếp kết quả tính toán của FastGeo trong câu lệnh vẽ TikZ, chẳng hạn:
  ```latex
  \draw (0,0) circle (\GeoPrint[format=dec]{cO.r});
  ```
  Lệnh này sẽ gây lỗi biên dịch TikZ vì `\GeoPrint` không phải là một macro thuần túy mở rộng ra một chuỗi số (expandable float), mà nó chèn thêm các khối định dạng typographic và kiểm tra cờ.
* **Tác động:** Không thể liên kết dữ liệu bán kính động vào lệnh vẽ `circle (...)` của TikZ; người lập trình buộc phải sao chép số thực thủ công vào TikZ.

### 2.4. Tính Bất Nhất trong Cú pháp Khóa-Giá Trị (Key-Value Inconsistency)
* **Mô tả hiện tượng:** 
  * Cú pháp khai báo điểm không đồng nhất: `\GeoPoint{ id = A, pos = {x, y} }` đối nghịch với `\GeoPoint{ id = A, x = ..., y = ... }` (bị lỗi trong `brocard_theorem`).
  * Danh sách đường thẳng: `lines = {L1, L2}` nếu có dấu cách sau dấu phẩy đôi khi bị phân tích thành chuỗi chứa space rác, làm sai lệch việc truy xuất thanh ghi.
  * Lỗi copy-paste nội bộ: Trong module `apollonius-circle`, các khóa nội bộ bị gán đè lên thanh ghi của `circumcircle`, gây mất dữ liệu bán kính.

---

## 3. Khoảng Trống Tính Năng Dựng Hình Hình Học (Missing Constructors)

Qua việc giải các bài toán thi học sinh giỏi quốc gia, thư viện bộc lộ sự thiếu hụt hoàn toàn của các toán tử hình học từ trung cấp đến cao cấp:

```
+-----------------------------------------------------------------------------------+
|               KHOẢNG TRỐNG TÍNH NĂNG DỰNG HÌNH CỐT LÕI (GAP MATRIX)                |
+------------------------------------+----------------------------------------------+
| Phân Nhóm Tính Năng               | Các Macro Hoàn Toàn Chưa Có Trong fastgeo    |
+------------------------------------+----------------------------------------------+
| 1. Dựng hình Phi tuyến             | - Giao điểm Cát tuyến - Đường tròn           |
|    (Đường tròn & Conic)            | - Giao điểm Hai đường tròn cắt nhau          |
|                                    | - Tiếp tuyến tại điểm / từ điểm ngoài        |
|                                    | - Trục đẳng phương & Tâm đẳng phương         |
|                                    | - Dựng đường tròn tiếp xúc (Apollonius/Soddy)|
+------------------------------------+----------------------------------------------+
| 2. Các Tâm & Đường Cổ điển         | - Đường tròn ngoại tiếp qua 3 điểm độc lập   |
|    (Triangle Geometry)             | - Đường tròn nội tiếp, bàng tiếp & tiếp điểm |
|                                    | - Đường phân giác trong & phân giác ngoài    |
|                                    | - Trực tâm, trọng tâm, tâm đường tròn Euler  |
|                                    | - Điểm chính giữa cung (Arc Midpoint)        |
+------------------------------------+----------------------------------------------+
| 3. Phép Biến Hình & Hình Chiếu     | - Hình chiếu vuông góc của điểm lên đường    |
|    (Transformations & Projection)  | - Đối xứng trục qua đường thẳng bất kỳ       |
|                                    | - Đối xứng tâm qua một điểm                  |
|                                    | - Lấy điểm trên tia theo độ dài cho trước    |
|                                    | - Phép vị tự & phép quay điểm                |
+------------------------------------+----------------------------------------------+
```

### 3.1. Nhóm Dựng Hình Phi Tuyến (Đường Tròn & Conic)
* **Giao điểm Cát tuyến - Đường tròn (`secant-circle intersection`):** Bài toán VMO 2026, 2025, 2024, 2023, 2021, 2018, 2017, 2014, 2011 đều cần tìm giao điểm thứ hai của đường thẳng nối hai điểm với đường tròn. `fastgeo` chỉ có đại số bậc nhất, hoàn toàn không giải được hệ bậc hai.
* **Giao điểm Hai đường tròn (`circle-circle intersection`):** Xuất hiện trong VMO 2026, 2025, 2017, 2014; `fastgeo` không thể tìm hai điểm chung của hai đường tròn cắt nhau.
* **Tiếp tuyến của đường tròn (`tangents`):** Xuất hiện trong VMO 2016, 2015, 2011, 2010. Không có macro kẻ tiếp tuyến tại một điểm trên đường tròn (`\GeoTangentAtPoint`) hay kẻ hai tiếp tuyến từ một điểm ngoài đường tròn (`\GeoTangentsFromPoint`).
* **Trục đẳng phương & Tâm đẳng phương (`radical axis / radical center`):** Xuất hiện trong VMO 2026, 2025, 2015; không hỗ trợ phương tích điểm đối với đường tròn.

### 3.2. Nhóm Các Đường & Tâm Cổ Điển Trong Tam Giác
* **Đường tròn ngoại tiếp qua 3 điểm tự do (`\GeoCircumcircle`):** Xuất hiện trong VMO 2026, 2020, 2019, 2018, 2017, 2016, 2014, 2009. `fastgeo` chỉ hỗ trợ đường tròn ngoại tiếp của tam giác chính `\GeoTriangle`, không thể dựng đường tròn ngoại tiếp của tam giác phụ bất kỳ.
* **Đường phân giác trong & ngoài (`\GeoAngleBisector`):** Xuất hiện trong VMO 2012, 2010, 2009; người dùng phải tự lập công thức giải tích chia đoạn theo tỷ số cạnh để tìm chân đường phân giác.
* **Đường tròn nội tiếp & tiếp điểm (`\GeoIncircle`):** Xuất hiện trong VMO 2009, 2013; không có macro tự động tính bán kính nội tiếp $r$ và ba tiếp điểm $D, E, F$.

### 3.3. Nhóm Phép Biến Hình & Hình Chiếu
* **Hình chiếu vuông góc (`\GeoProjection`):** Xuất hiện trong Simson-Steiner, VMO 2026, 2023, 2018. `fastgeo` không có macro chiếu điểm $P$ lên đường thẳng $d$.
* **Phép đối xứng trục (`\GeoReflectLine`):** Xuất hiện trong VMO 2020, 2010. Không có hàm lấy điểm đối xứng qua một đường thẳng nghiêng bất kỳ.
* **Dựng điểm trên tia theo khoảng cách (`\GeoPointOnRay`):** Xuất hiện trong VMO 2022, 2019. Không thể lấy một điểm $M$ trên tia $Ax$ sao cho $AM = d$.

---

## 4. Thiếu Hụt Mô-đun Đo Đạc, Kiểm Chứng & Tối Ưu Hóa (Metrics & Verification)

Một thư viện hình học tính toán (Computational Geometry Engine) không thể chỉ dừng lại ở việc gán tọa độ tĩnh, mà bắt buộc phải có tầng phân tích số học tự động:

### 4.1. Đo Đạc Khoảng Cách, Góc & Diện Tích
* `fastgeo.sty` không cung cấp macro `\GeoDistance{A, B}` để tính độ dài đại số.
* Macro `\GeoAngle{A, B, C}` chưa tồn tại để tính góc giữa ba điểm.
* `\GeoPrint{...area}` chỉ hỗ trợ cho đối tượng `\GeoTriangle` cố định, hoàn toàn không tính được diện tích đa giác hay tam giác phụ bất kỳ (công thức tọa độ Gauss / Shoelace Formula). Điều này gây cản trở lớn trong VMO 2019, VMO 2011, VMO 2010.

### 4.2. Kiểm Chứng Tính Đồng Viên, Thẳng Hàng & Đồng Quy
* Không có các vị từ kiểm chứng số học (Predicates):
  * `\GeoIsCollinear{A, B, C}` (kiểm tra thẳng hàng).
  * `\GeoIsConcyclic{A, B, C, D}` (kiểm tra đồng viên qua định thức Cayley-Menger).
  * `\GeoIsConcurrent{L1, L2, L3}` (kiểm tra đồng quy).
* Toàn bộ việc kiểm chứng trong 22 ví dụ đều phải viết biểu thức tính toán tay hoặc viết script ngoài rồi đưa vào bảng số liệu.

### 4.3. Khảo Sát Cực Trị & Quét Tham Số (Parameter Sweeper)
* Các bài toán VMO 2019, 2011, 2010 đều là bài toán tìm vị trí điểm để diện tích đạt giá trị lớn nhất/nhỏ nhất.
* `fastgeo.sty` hoàn toàn thiếu cơ chế quét tham số (parameter sweep) hay tìm cực trị số học của một hàm mục tiêu hình học.

---

## 5. Hạn Chế Trong Tầng Hiển Thị Đồ Họa & Xuất TikZ

### 5.1. Xung Đột Nhãn Điểm (Label Collision)
* Trong các cấu hình dày đặc (như cụm điểm tiếp xúc Feuerbach, chùm điểm phân giác VMO 2010, tâm đẳng phương VMO 2015), các nhãn điểm thường xuyên bị đè lên nhau hoặc đè lên các đoạn thẳng.
* `fastgeo.sty` chưa có thuật toán vật lý lực đẩy nhãn (Force-directed label placement) hay tự động chọn góc đặt nhãn (`above`, `below left`, v.v.).

### 5.2. `\GeoExportTikZ` Thiếu Cơ Chế Xuất Đối Tượng Bậc Cao
* Lệnh `\GeoExportTikZ` hiện tại chỉ xuất danh sách các điểm `\coordinate (A) at (x, y);`.
* Hoàn toàn thiếu khả năng tự động sinh mã vẽ đường tròn `\draw (O) circle (R);`, tiếp tuyến, đường phân giác, hay ký hiệu góc vuông.

### 5.3. Hộp Chú Giải (Legend Box) Chưa Được Chuẩn Hóa
* Ban đầu, các ví dụ thường đặt chú giải lồng trong hình vẽ, gây che khuất các đối tượng hình học.
* Qua quá trình tinh chỉnh, giải pháp tối ưu được thống nhất là: **Đặt Dedicated Legend Box độc lập hoàn toàn bên dưới hình vẽ**. Tuy nhiên, đây là giải pháp người dùng tự định nghĩa qua `tcolorbox`, `fastgeo.sty` chưa hỗ trợ macro dựng legend chuẩn hóa.

---

## 6. Bảng Ma Trận Đối Chiếu Giới Hạn Qua 22 Ví Dụ Thực Nghiệm

Dưới đây là bảng tổng hợp chi tiết mức độ ảnh hưởng của các lỗi và giới hạn trên toàn bộ 22 ví dụ:

| STT | Tên Ví Dụ Thực Nghiệm | Lỗi Token `\GeoSolve` | Crash Dấu Gạch Dưới `_` | TikZ `\GeoPrint` Không Mở Rộng | Thiếu Giao Điểm Phi Tuyến | Thiếu Tiếp Tuyến / Cực - Đối Cực | Thiếu Tâm & Đường Tam Giác | Thiếu Đo Đạc & Cực Trị |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `feuerbach_theorem` | ❌ Có | ❌ Có | ❌ Có | ❌ Có | ❌ Có | ❌ Có | ❌ Có |
| 2 | `simson_steiner_olympiad` | ❌ Có | ❌ Có | ❌ Có | ❌ Có | — | ❌ Có | ❌ Có |
| 3 | `brocard_theorem` | ❌ Có | ❌ Có | ❌ Có | — | ❌ Có | ❌ Có | ❌ Có |
| 4 | `descartes_soddy_circles` | ❌ Có | ❌ Có | ❌ Có | ❌ Có | ❌ Có | — | ❌ Có |
| 5 | `vmo_2026_geometry` | ❌ Có | ❌ Có | ❌ Có | ❌ Có | — | ❌ Có | — |
| 6 | `vmo_2025_geometry` | ❌ Có | ❌ Có | ❌ Có | ❌ Có | — | ❌ Có | — |
| 7 | `vmo_2024_geometry` | ❌ Có | ❌ Có | ❌ Có | ❌ Có | ❌ Có | ❌ Có | — |
| 8 | `vmo_2023_geometry` | ❌ Có | ❌ Có | ❌ Có | ❌ Có | — | ❌ Có | — |
| 9 | `vmo_2022_geometry` | ❌ Có | ❌ Có | ❌ Có | — | — | ❌ Có | ❌ Có |
| 10 | `vmo_2021_geometry` | ❌ Có | ❌ Có | ❌ Có | ❌ Có | — | ❌ Có | — |
| 11 | `vmo_2020_geometry` | ❌ Có | ❌ Có | ❌ Có | ❌ Có | — | ❌ Có | — |
| 12 | `vmo_2019_geometry` | ❌ Có | ❌ Có | ❌ Có | — | — | ❌ Có | ❌ Có |
| 13 | `vmo_2018_geometry` | ❌ Có | ❌ Có | ❌ Có | ❌ Có | — | ❌ Có | — |
| 14 | `vmo_2017_geometry` | ❌ Có | ❌ Có | ❌ Có | ❌ Có | — | ❌ Có | — |
| 15 | `vmo_2016_geometry` | ❌ Có | ❌ Có | ❌ Có | — | ❌ Có | ❌ Có | — |
| 16 | `vmo_2015_geometry` | ❌ Có | ❌ Có | ❌ Có | ❌ Có | ❌ Có | ❌ Có | — |
| 17 | `vmo_2014_geometry` | ❌ Có | ❌ Có | ❌ Có | ❌ Có | — | ❌ Có | — |
| 18 | `vmo_2013_geometry` | ❌ Có | ❌ Có | ❌ Có | ❌ Có | — | ❌ Có | — |
| 19 | `vmo_2012_geometry` | ❌ Có | ❌ Có | ❌ Có | — | ❌ Có | ❌ Có | — |
| 20 | `vmo_2011_geometry` | ❌ Có | ❌ Có | ❌ Có | ❌ Có | ❌ Có | — | ❌ Có |
| 21 | `vmo_2010_geometry` | ❌ Có | ❌ Có | ❌ Có | — | ❌ Có | ❌ Có | ❌ Có |
| 22 | `vmo_2009_geometry` | ❌ Có | ❌ Có | ❌ Có | — | — | ❌ Có | ❌ Có |

---

## 7. Lộ Trình Nâng Cấp Kiến Trúc FastGeo v2.0 (Architectural Roadmap)

Để đưa FastGeo từ một công cụ lưu trữ tọa độ thụ động trở thành một **Hệ Thống Tính Toán Hình Học Toàn Diện (Full-Fledged Computational Geometry Engine)**, lộ trình tái cấu trúc phiên bản 2.0 cần tập trung vào 4 trụ cột chính:

```
+-----------------------------------------------------------------------------------+
|                     KIẾN TRÚC MỤC TIÊU FASTGEO PHIÊN BẢN 2.0                       |
+-----------------------------------------------------------------------------------+
|  [TẦNG 1: Expl3 Core & Sanitization]                                              |
|  - Sửa triệt để token expansion bằng \tl_replace_all:Nnn và \fp_set:Nn             |
|  - Bộ lọc khử ký tự đặc biệt (Sanitizer) cho phép ID dạng A_1, M_opt, c_O          |
|  - Cung cấp \GeoVal{point.x} thuần túy số thực (purely expandable) cho TikZ      |
+-----------------------------------------------------------------------------------+
|  [TẦNG 2: Non-Linear Algebraic Solvers (Bộ Giải Đại Số Phi Tuyến)]                |
|  - Solver Cát tuyến - Đường tròn (phương trình bậc 2 có lựa chọn nghiệm)          |
|  - Solver Hai đường tròn cắt nhau (trục đẳng phương -> giao điểm)                 |
|  - Solver Tiếp tuyến: tại điểm trên đường tròn, từ điểm ngoài, tiếp tuyến chung   |
+-----------------------------------------------------------------------------------+
|  [TẦNG 3: Classical Triangle & Transformation Engine (Hình Học Cổ Điển)]          |
|  - Bộ macro: \GeoIncircle, \GeoCircumcircle, \GeoExcircle, \GeoEulerLine           |
|  - Phép biến hình phẳng: Đối xứng trục, Phép quay, Phép vị tự, Chiếu vuông góc   |
|  - Dựng phân giác trong/ngoài và đường tròn Apollonius                            |
+-----------------------------------------------------------------------------------+
|  [TẦNG 4: Metrics, Verification & Presentation (Đo Đạc & Trực Quan Hóa)]          |
|  - Đo khoảng cách (\GeoDistance), góc (\GeoAngle), diện tích (\GeoPolygonArea)    |
|  - Vị từ kiểm chứng: \GeoIsCollinear, \GeoIsConcyclic, \GeoIsConcurrent           |
|  - Tự động sinh Dedicated Legend Box bên dưới hình vẽ                             |
|  - Thuật toán đẩy nhãn tự động tránh va chạm (Label Collision Avoidance)           |
+-----------------------------------------------------------------------------------+
```

### Các Giai đoạn Triển khai Đề xuất:
1. **Sprint 1 (Khắc phục lỗi nền tảng - Hotfixes):** Sửa lỗi mở rộng token trong `\GeoSolve` và cho phép dấu gạch dưới `_` trong định danh điểm. Bổ sung macro `\GeoVal` mở rộng thuần túy số thực cho TikZ.
2. **Sprint 2 (Bộ giải phi tuyến bậc hai):** Lập trình các thuật toán giao điểm bậc hai (Đường thẳng - Đường tròn, Đường tròn - Đường tròn, Tiếp tuyến).
3. **Sprint 3 (Mở rộng thư viện hình học tam giác):** Đóng gói các macro dựng đường tròn ngoại tiếp qua 3 điểm, đường tròn nội tiếp, phân giác và các tâm Euler.
4. **Sprint 4 (Engine đo đạc và kiểm chứng hình học):** Xây dựng hàm diện tích Gauss, khoảng cách, và hệ thống vị từ kiểm tra đồng viên, thẳng hàng, cực trị.

---
*Tài liệu này đóng vai trò là bản đặc tả khiếm khuyết kỹ thuật chính thức (Formal Defect Specification) cho toàn bộ hệ thống ví dụ của gói `fastgeo.sty`.*
