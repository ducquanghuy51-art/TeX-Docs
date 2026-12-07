# Báo Cáo Kỹ Thuật Mở Rộng: Tái Cấu Trúc Toàn Diện Các Giới Hạn Đã Xác Thực & Dự Đoán Các Khuyết Tật Cùng Loại Tiềm Ẩn Trong FastGeo Version 2.0

**Mã tài liệu:** `EVAL-EXAMPLE-02-EXTEND`  
**Dự án:** GeoCompute - LaTeX3 / Expl3 Computational Geometry Engine  
**Vị trí lưu trữ:** `d:\1. TexLive Wrapper\Package_Sources\GeoCompute\evaluation\example_evaluation\example_evaluation_02_extend.md`  
**Ngày lập báo cáo:** 09/11/2026  
**Tài liệu tham chiếu cơ sở:** [example_evaluation_02.md](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/evaluation/example_evaluation/example_evaluation_02.md)  
**Phiên bản đối tượng:** FastGeo Engine v2.0 & Định hướng v2.1/v3.0  
**Đơn vị thực hiện:** Antigravity AI Pair Programmer & GeoCompute Engineering Team  

---

## MỤC LỤC TỔNG QUAN HỆ THỐNG

1. [Giới Thiệu & Phương Pháp Luận Phân Tích Mở Rộng](#1-giới-thiệu--phương-pháp-luận-phân-tích-mở-rộng)
   * 1.1. Bối cảnh kỹ thuật sau đợt kiểm chuẩn 17 bài toán Olympic VMO
   * 1.2. Quy chuẩn cấu trúc 4 trường phân tích thống nhất (Unified 4-Field Template)
2. [TRỤC I: HẠ TẦNG KỸ THUẬT, BỘ BIÊN DỊCH & QUẢN TRỊ TRẠNG THÁI (Kernel, Parser & Memory Architecture)](#2-trục-i-hạ-tầng-kỹ-thuật-bộ-biên-dịch--quản-trị-trạng-thái)
   * 2.1. [Xác thực] Sự cố sập biên dịch (Compilation Crash) do xung đột `commandchars` trong Verbatim
   * 2.2. [Dự đoán] Xung đột Catcode khi nhúng mã nguồn hình học vào các môi trường Verbatim nâng cao (`listings`, `minted`)
   * 2.3. [Xác thực] Lỗi Trình Phân Tích (Parser Crash) khi Định danh Chứa Dấu Gạch Dưới (`_`)
   * 2.4. [Dự đoán] Lỗi Crash khi Định danh Chứa Ký Tự Prime / Dấu Phẩy Trên (`'`) và Chỉ Số Kép
   * 2.5. [Dự đoán] Xung Đột Dấu Phẩy Trong Biểu Thức Tọa Độ Phức Tạp của `l3keys` (Comma Collision)
   * 2.6. [Dự đoán] Ô Nhiễm Biến Cục Bộ và Ghi Đè Trạng Thái Khi Lồng Macro (Local Variable Shadowing)
   * 2.7. [Dự đoán] Rò Rỉ Bảng Băm Toàn Cục & Cạn Kiệt Bộ Nhớ TeX (Global Hash Table Overflow)
3. [TRỤC II: ĐỘNG CƠ HÌNH HỌC TÍNH TOÁN & CÁC BỘ GIẢI PHI TUYẾN (Geometric Solvers & Topology Engine)](#3-trục-ii-động-cơ-hình-học-tính-toán--các-bộ-giải-phi-tuyến)
   * 3.1. [Xác thực] Khoảng trống Solver Bậc hai Chuyên dụng Đường thẳng - Đường tròn (`line-circle-intersect`)
   * 3.2. [Xác thực] Thiếu Solver Trích Xuất Giao Điểm Thứ Hai Của Hai Đường Tròn (`circle-circle-other-intersect`)
   * 3.3. [Xác thực] Thiếu Bộ Lọc Nghiệm Ngữ Nghĩa Cho Hệ Phương Trình Bậc Hai (Semantic Solution Selectors)
   * 3.4. [Dự đoán] Hiện Tượng Mất Nghiệm Do Sai Số Dấu Phẩy Động Trong Tiếp Xúc Suy Biến (Near-Zero Discriminant Failure)
   * 3.5. [Dự đoán] Tràn Tọa Độ & Sập Trình Phân Tích Khi Giao Điểm Tiệm Cận Vô Cực (Near-Parallel Degeneracy)
   * 3.6. [Dự đoán] Lỗi Phân Kỳ Khi Tính Tâm Ngoại Tiếp Của 3 Điểm Thẳng Hàng (Collinear Circumcenter Singularity)
   * 3.7. [Dự đoán] Lỗi Chia Cho 0 Khi Tam Giác Suy Biến Trong Tọa Độ Barycentric (Zero-Perimeter Incenter Crash)
   * 3.8. [Dự đoán] Khoảng Trống Bộ Dựng 4 Tiếp Tuyến Chung của Hai Đường Tròn (Bitangents Engine)
   * 3.9. [Dự đoán] Khoảng Trống Trục Đẳng Phương & Tâm Đẳng Phương (Radical Axis & Radical Center Engine)
4. [TRỤC III: MÔ-ĐUN ĐO ĐẠC METRIC, VỊ TỪ KIỂM CHỨNG & TỐI ƯU HÓA HÌNH HỌC (Metrics, Predicates & Optimization)](#4-trục-iii-mô-đun-đo-đạc-metric-vị-từ-kiểm-chứng--tối-ưu-hóa-hình-học)
   * 4.1. [Xác thực] Thiếu Hụt Mô-đun Đo Đạc Khoảng Cách & Góc Hình Học Nội Sinh (`\GeoDistance`, `\GeoAngle`)
   * 4.2. [Xác thực] Thiếu Hụt Thuật Toán Tính Diện Tích Đa Giác Tọa Độ Gauss (`\GeoPolygonArea`)
   * 4.3. [Dự đoán] Lỗi Đảo Dấu Diện Tích Do Thứ Tự Định Hướng Ngược Chiều Kim Đồng Hồ (Clockwise Signed Area Anomaly)
   * 4.4. [Xác thực] Thiếu Hệ Thống Vị Từ Boolean Kiểm Chứng Mệnh Đề Hình Học (Geometric Predicate Engine)
   * 4.5. [Dự đoán] Sai Số Ngưỡng Nhận Diện Trong Vị Từ Đồng Viên & Thẳng Hàng (Epsilon-Tolerance Failure)
   * 4.6. [Xác thực] Thiếu Mô-đun Quét Biến Thiên & Khảo Sát Điểm Cố Định / Cực Trị (`\GeoSweepParameter`)
5. [TRỤC IV: TẦNG HIỂN THỊ ĐỒ HỌA, MỸ THUẬT & TRÌNH BÀY ẤN BẢN (TikZ Presentation & Publishing Pipeline)](#5-trục-iv-tầng-hiển-thị-đồ-họa-mỹ-thuật--trình-bày-ấn-bản)
   * 5.1. [Xác thực] Xung Đột Nhãn Điểm Đồ Họa (Label Overlap & Occlusion) Trong Cấu Hình Mật Độ Cao
   * 5.2. [Dự đoán] Thiếu Thuật Toán Trường Lực Tự Động Né Nhãn (Repulsive Vector Field Auto-Labeling)
   * 5.3. [Xác thực] Xung Đột Unexpandable Macro `\GeoPrint` Với PGF Math Parser Trong Tọa Độ Trực Tiếp
   * 5.4. [Dự đoán] Phá Vỡ Tỉ Lệ Bounding Box TikZ Khi Điểm Nằm Ngoài Vùng Cắt (Unclipped Canvas Blowup)
   * 5.5. [Xác thực] Nguy Cơ Tràn Ngân Sách Trang (Page Budget Spillover) Do Biểu Thức Bảng Biểu Quá Rộng
   * 5.6. [Dự đoán] Bất Tương Thích Màu Sắc Khi Xuất In Đơn Sắc Trắng Đen (Grayscale Degradation)
6. [BẢNG TỔNG HỢP & PHÂN LOẠI TOÀN DIỆN CÁC KHUYẾT TẬT KIẾN TRÚC](#6-bảng-tổng-hợp--phân-loại-toàn-diện-các-khuyết-tật-kiến-trúc)
7. [LỘ TRÌNH KIẾN TRÚC TỔNG THỂ CHO FASTGEO v2.1 VÀ v3.0](#7-lộ-trình-kiến-trúc-tổng-thể-cho-fastgeo-v21-và-v30)

---

## 1. Giới Thiệu & Phương Pháp Luận Phân Tích Mở Rộng

### 1.1. Bối cảnh kỹ thuật sau đợt kiểm chuẩn 17 bài toán Olympic VMO
Chiến dịch nâng cấp phiên bản FastGeo v2.0 trên 17 bài toán hình học thi Học sinh giỏi Quốc gia Việt Nam (từ VMO 2026 đến VMO 2009) đã ghi nhận một thắng lợi mang tính bước ngoặt:
* **100% các thực thể hình học được giải phóng khỏi hardcode:** Chuyển đổi thành công toàn bộ tọa độ điểm phụ sang cơ chế tính toán nội sinh 100% bằng LaTeX3 / Expl3.
* **100% các bài toán đạt chuẩn xuất bản nghiêm ngặt:** Đạt đúng 5 trang độc lập với **0 Error, 0 Warning, 0 Overfull, 0 Underfull**.

Tuy nhiên, tài liệu tổng kết `example_evaluation_02.md` chỉ mới phản ánh những vấn đề đã trực tiếp phát sinh và bộc lộ trong quá trình biên dịch 17 bài toán cụ thể này. Trong kỹ nghệ phần mềm và thiết kế kiến trúc ngôn ngữ chuyên biệt (DSL), các hệ thống phức tạp luôn tiềm ẩn những khuyết tật "cùng loại" (analogous defects) hoặc "chưa bộc lộ" (latent edge-case bugs). Nếu không được nhận diện, dự báo và mô hình hóa trước, các lỗi này chắc chắn sẽ gây sập hệ thống khi người dùng mở rộng sang các bài thi Olympic quốc tế (IMO, TST, RMM) hoặc các cấu hình hình học suy biến.

Báo cáo này đóng vai trò như một **bản đồ phòng thủ kiến trúc nâng cao (Advanced Defensive Architecture Roadmap)**, vừa củng cố các lỗi đã xác thực, vừa mở rộng dự báo sâu sắc các khuyết tật tiềm ẩn.

### 1.2. Quy chuẩn cấu trúc 4 trường phân tích thống nhất (Unified 4-Field Template)
Mỗi khuyết tật được trình bày trong báo cáo này đều tuân thủ nghiêm ngặt cấu trúc 4 trường:
1. **Mô tả hiện tượng & Bản chất toán học:** Nêu rõ triệu chứng, ngữ cảnh hình học và nguồn gốc toán học.
2. **Phân tích kỹ thuật tầng sâu (Deep Technical Analysis):** Bóc tách cơ chế bên trong kernel Expl3, TeX macro expansion, hoặc bộ giải đại số số thực.
3. **Kịch bản lỗi điển hình (Failure Scenario):** Đưa ra đoạn mã nguồn LaTeX/Expl3 minh họa trường hợp gây lỗi hoặc gây sai lệch kết quả.
4. **Giải pháp kiến trúc & Thiết kế triển khai (Architectural Solution):** Đề xuất giải pháp sửa chữa ở tầng thư viện hoặc thuật toán thay thế tối ưu.

---

## 2. TRỤC I: HẠ TẦNG KỸ THUẬT, BỘ BIÊN DỊCH & QUẢN TRỊ TRẠNG THÁI

### 2.1. [Xác thực] Sự cố sập biên dịch (Compilation Crash) do xung đột `commandchars` trong Verbatim
* **Mô tả hiện tượng:** Khi hiển thị mã nguồn LaTeX ở Trang 4 trong khung `\begin{Verbatim}[commandchars=\\\{\}]`, quá trình biên dịch `pdflatex` bị sập hoàn toàn với thông báo lỗi:
  ```
  ! LaTeX Error: A floating point with value '0' was misused.
  ```
  hoặc xả hàng trăm dòng lỗi khiến terminal bị timeout / canceled.
* **Phân tích kỹ thuật tầng sâu:** Môi trường `Verbatim` thiết lập catcode của tất cả ký tự thành 12 (other). Khi bật `commandchars=\\\{\}`, TeX khôi phục catcode escape (0), group open (1), group close (2) cho ba ký tự tương ứng. Khi gặp chuỗi `\GeoPoint{...}` trong codebox, TeX kích hoạt thực thi macro `\GeoPoint` trong bối cảnh các tham số bên trong cặp ngoặc nhọn chứa các token mang catcode bị biến đổi. Bộ đánh giá số học `\fp_eval:n` nhận phải các token không phân tích được, dẫn đến lỗi xử lý số thực và sập hệ thống.
* **Kịch bản lỗi điển hình:**
  ```latex
  \begin{Verbatim}[commandchars=\\\{\}]
    \GeoPoint{ id = O, pos = { 0.000000, 0.000000} } % Gây crash biên dịch ngay lập tức!
  \end{Verbatim}
  ```
* **Giải pháp kiến trúc:**
  1. Loại bỏ hoàn toàn `commandchars` trong codebox mã nguồn, sử dụng Verbatim thuần văn bản.
  2. Ở phiên bản v2.1, nếu người dùng muốn tô màu mã nguồn (syntax highlighting), thư viện sẽ cung cấp một môi trường chuyên dụng `\begin{GeoCodeBox}` sử dụng cơ chế bóc tách token tĩnh (static token printing) thay vì dựa vào catcode escape của Verbatim.

### 2.2. [Dự đoán] Xung đột Catcode khi nhúng mã nguồn hình học vào các môi trường Verbatim nâng cao (`listings`, `minted`)
* **Mô tả hiện tượng:** Người dùng khi tích hợp tài liệu FastGeo vào các báo cáo khoa học lớn thường sử dụng gói lệnh `listings` hoặc `minted` (sử dụng Python Pygments bên ngoài) để in mã nguồn tài liệu. Khi `minted` xử lý các tệp `.tex` chứa cú pháp Expl3 (như `\__fastgeo_fp_ref:nn`, `\tl_set:Nx`), trình biên dịch sập do xung đột dấu hai chấm `:` và gạch dưới `_`.
* **Phân tích kỹ thuật tầng sâu:** `listings` xử lý ký tự `_` và `:` theo quy chuẩn của C/Java thông thường. Khi Expl3 nằm bên ngoài khối `\ExplSyntaxOn`, TeX hiểu `_` là toán tử subscript toán học. Nếu `listings` mở rộng tham số hoặc người dùng dùng `escapeinside={(*@}{@*)}`, Expl3 macro sẽ bị gọi thực thi ngầm và sinh lỗi TeX fatal error.
* **Kịch bản lỗi điển hình:**
  ```latex
  \lstinputlisting[language=TeX, escapeinside={\$}{\$}]{vmo_example_v2.0.tex}
  % Expl3 macro chứa ':' và '_' bị parse sai cú pháp
  ```
* **Giải pháp kiến trúc:**
  1. Tách biệt hoàn toàn phần mã nguồn minh họa thành một tệp thô phụ trợ (`.raw.tex`) không bao giờ được biên dịch trực tiếp.
  2. Xây dựng bộ lọc xuất bản `fastgeo-cli export --clean-code` để tự động làm sạch các cú pháp nội bộ Expl3 trước khi hiển thị cho người dùng.

### 2.3. [Xác thực] Lỗi Trình Phân Tích (Parser Crash) khi Định danh Chứa Dấu Gạch Dưới (`_`)
* **Mô tả hiện tượng:** Khai báo định danh chứa ký tự gạch dưới: `\GeoPoint{ id = M_0, pos = {0, -1.2} }` gây ra lỗi fatal:
  ```
  ! LaTeX3 Error: Invalid operation abs(())
  ```
* **Phân tích kỹ thuật tầng sâu:** Hàm phân tách định danh `\__fastgeo_split_id_field:n` sử dụng `\tl_set:Nn` để bóc tách trường thuộc tính. Khi tên điểm chứa `_`, token `_` này bị đưa thẳng vào hàm tính toán `\fp_eval:n { abs(...) }`. Trong LaTeX3, `_` không phải là một toán tử số học hợp lệ mà là một ký tự mang catcode 8. Trình đánh giá biểu thức `l3fp` phát hiện cú pháp không hợp lệ và phát tín hiệu sập.
* **Kịch bản lỗi điển hình:**
  ```latex
  \GeoPoint{ id = A_opt, pos = {3.6, 0} }
  \GeoPoint{ id = w_DMN, pos = {-0.62, 3.54} }
  ```
* **Giải pháp kiến trúc:**
  1. Bổ sung bộ khử ký tự (Sanitization Filter) trước khi chuyển vào kernel:
     ```latex
     \cs_new:Npn \__fastgeo_sanitize_id:n #1
       {
         \tl_set:Nn \l_tmpa_tl {#1}
         \tl_replace_all:Nnn \l_tmpa_tl { _ } { __sub__ }
         \l_tmpa_tl
       }
     ```
  2. Cho phép người dùng viết `M_0` ở tầng giao diện người dùng, nhưng thư viện tự động chuyển đổi thành `M__sub__0` ở thanh ghi bộ nhớ nội tại.

### 2.4. [Dự đoán] Lỗi Crash khi Định danh Chứa Ký Tự Prime / Dấu Phẩy Trên (`'`) và Chỉ Số Kép
* **Mô tả hiện tượng:** Trong hình học, việc đặt tên các điểm đối xứng, ảnh vị tự hoặc chân đường vuông góc bằng dấu phẩy trên rất phổ biến: $A', B', C', A'', H'$. Khi người dùng khai báo:
  ```latex
  \GeoPoint{ id = A', pos = {1.2, 3.4} }
  ```
  Hệ thống TeX có thể sinh lỗi `Active character ' treated incorrectly` hoặc không tìm thấy biến `A'` khi truy xuất tọa độ.
* **Phân tích kỹ thuật tầng sâu:** Trong TeX, dấu phẩy trên `'` là một active character đặc biệt dùng cho đạo hàm hoặc dấu nháy toán học ($f'(x)$ chuyển thành $f^{\prime}(x)$). Trong Expl3, ký tự `'` mang mã phân loại đặc thù. Khi dùng `\cs_set:cpn { l__fastgeo_pt_A'_x_fp }`, TeX không thể mở rộng tên lệnh chứa ký tự active nếu không được bọc trong `\string` hoặc `\detokenize`.
* **Kịch bản lỗi điển hình:**
  ```latex
  \GeoPoint{ id = A, polar = {3.6, 90} }
  \GeoPointReflect{ A' }{ A }{ O } % Thư viện không đọc được biến A'
  \GeoPrint{ A'.x } % Báo lỗi biến không tồn tại!
  ```
* **Giải pháp kiến trúc:**
  Áp dụng hàm `\detokenize:n` toàn diện cho mọi tham số `id` trong toàn bộ hệ thống macro:
  ```latex
  \tl_set:Nx \l_cur_id_tl { \str_convert_pdfname:n { \detokenize:n {#1} } }
  ```

### 2.5. [Dự đoán] Xung Đột Dấu Phẩy Trong Biểu Thức Tọa Độ Phức Tạp của `l3keys` (Comma Collision)
* **Mô tả hiện tượng:** Khi người dùng muốn khởi tạo tọa độ điểm bằng một biểu thức toán học phức tạp chứa dấu phẩy phân cách đối số hàm (như `min(x, y)`, `atan(y, x)`, `hypot(a, b)`):
  ```latex
  \GeoPoint{ id = P, pos = { hypot(3.0, 4.0), 2.5 } }
  ```
  Trình phân tích khóa `l3keys` hiểu nhầm dấu phẩy giữa `3.0` và `4.0` là dấu phẩy phân tách các cặp khóa-giá trị của macro, dẫn đến lỗi cú pháp nghiêm trọng.
* **Phân tích kỹ thuật tầng sâu:** `l3keys` phân tách các thuộc tính dựa trên dấu phẩy `,` ở cấp độ nhóm ngoặc ngoài cùng. Nếu một giá trị chứa dấu phẩy không được bọc trong một cặp ngoặc nhọn bổ sung `{...}`, parser sẽ bóc tách chuỗi thành hai khóa: `pos = { hypot(3.0` và `4.0) = 2.5 }`.
* **Kịch bản lỗi điển hình:**
  ```latex
  \GeoPoint{ id = Q, polar = { sqrt(3^2 + 4^2), atan2(4, 3) } }
  % Gây lỗi: Key 'atan2(4' does not exist!
  ```
* **Giải pháp kiến trúc:**
  1. Hướng dẫn quy chuẩn bọc ngoặc kép: `polar = { {sqrt(3^2 + 4^2)}, {atan2(4, 3)} }`.
  2. Tái cấu trúc parser của FastGeo v2.1: Cho phép tiếp nhận danh sách tọa độ độc lập `x = ..., y = ...` thay vì gộp chung trong `pos = {x, y}`.

### 2.6. [Dự đoán] Ô Nhiễm Biến Cục Bộ và Ghi Đè Trạng Thái Khi Lồng Macro (Local Variable Shadowing)
* **Mô tả hiện tượng:** Khi một macro hình học phức hợp gọi lồng một macro hình học cơ sở khác (ví dụ: macro `\GeoNinePointCenter` gọi lồng `\GeoCircumcenterFromPoints`, rồi gọi tiếp `\GeoMidpoint`), kết quả tính toán của macro ngoài cùng bị sai lệch hoặc trả về $(0, 0)$.
* **Phân tích kỹ thuật tầng sâu:** Trong Expl3, các biến tạm như `\l_tmpa_fp`, `\l_tmpb_fp`, `\l_tmpa_tl` là các thanh ghi dùng chung trên toàn hệ thống. Nếu macro cấp cao sử dụng `\l_tmpa_fp` để lưu trữ hoành độ và sau đó gọi một macro cấp thấp mà macro đó cũng sử dụng `\l_tmpa_fp` làm biến phụ, giá trị của macro cấp cao sẽ bị ghi đè không thể phục hồi (variable clobbering / shadowing).
* **Kịch bản lỗi điển hình:**
  ```latex
  \NewDocumentCommand \GeoOuterMacro { m } {
    \fp_set:Nn \l_tmpa_fp { 3.14159 }
    \GeoInnerMacro { ... } % Bên trong InnerMacro: \fp_set:Nn \l_tmpa_fp { 0.0 }
    \fp_use:N \l_tmpa_fp % Giá trị bị biến thành 0.0 thay vì 3.14159!
  }
  ```
* **Giải pháp kiến trúc:**
  1. Tuyệt đối không dùng biến tạm dùng chung `\l_tmpa_fp` cho các macro có khả năng gọi lồng nhau.
  2. Khởi tạo không gian tên biến có phạm vi khép kín cho từng mô-đun: `\l__fastgeo_incenter_a_fp`, `\l__fastgeo_circum_r_fp`.
  3. Áp dụng cơ chế lưu trữ ngăn xếp cục bộ (Variable Frame Stack) trước khi gọi macro đệ quy.

### 2.7. [Dự đoán] Rò Rỉ Bảng Băm Toàn Cục & Cạn Kiệt Bộ Nhớ TeX (Global Hash Table Overflow)
* **Mô tả hiện tượng:** Trong các dự án biên soạn sách hình học lớn (chứa từ 50 đến 100 hình vẽ Olympic), quá trình biên dịch toàn bộ cuốn sách bị dừng lại giữa chừng với lỗi hệ thống TeX:
  ```
  ! TeX capacity exceeded, sorry [hash size=500000].
  ```
* **Phân tích kỹ thuật tầng sâu:** FastGeo v2.0 lưu trữ tất cả các thực thể bằng cách tạo ra các macro toàn cục: `\g__fastgeo_pt_A_x_fp`, `\g__fastgeo_ln_lineAB_a_fp`... mà không bao giờ xóa chúng sau khi kết thúc một hình vẽ (`tikzpicture`). Khi tài liệu có hàng trăm hình vẽ, mỗi hình vẽ định nghĩa hàng chục điểm phụ, bảng băm (hash table) của TeX chứa đầy hàng chục nghìn định danh không còn được sử dụng, dẫn đến tràn dung lượng bộ nhớ cố định của bộ biên dịch.
* **Kịch bản lỗi điển hình:**
  Một tệp tài liệu biên dịch liên tục 17 bài toán VMO trong cùng một luồng tài liệu duy nhất (`book` class).
* **Giải pháp kiến trúc:**
  1. Cung cấp macro giải phóng bộ nhớ phạm vi:
     ```latex
     \NewDocumentCommand \GeoScopeBegin { } { ... }
     \NewDocumentCommand \GeoScopeEnd { } {
       \__fastgeo_cleanup_local_registers:
     }
     ```
  2. Tự động liên kết vòng đời của các thanh ghi FastGeo với môi trường `tikzpicture`, tự động dọn dẹp các biến phụ trợ sau khi xuất TikZ.

---

## 3. TRỤC II: ĐỘNG CƠ HÌNH HỌC TÍNH TOÁN & CÁC BỘ GIẢI PHI TUYẾN

### 3.1. [Xác thực] Khoảng trống Solver Bậc hai Chuyên dụng Đường thẳng - Đường tròn (`line-circle-intersect`)
* **Mô tả hiện tượng:** Tại bài toán VMO 2022, bài toán yêu cầu tìm giao điểm của đường thẳng $AC$ với đường tròn tâm $B$ bán kính $R = CE$. FastGeo v2.0 chưa có lệnh giải trực tiếp, buộc người dùng phải biến đổi đường tròn thành conic bậc hai tổng quát với 6 hệ số rồi gọi `line-conic-intersect`.
* **Phân tích kỹ thuật tầng sâu:** Phương trình đường tròn $(x - c_x)^2 + (y - c_y)^2 = R^2$ khi khai triển thành conic:
  $$A x^2 + B xy + C y^2 + D x + E y + F = 0$$
  có $A = 1, B = 0, C = 1, D = -2c_x, E = -2c_y, F = c_x^2 + c_y^2 - R^2$. Việc buộc người dùng phải tự khai triển thủ công 6 hệ số này bằng Expl3 không chỉ gây cồng kềnh mã nguồn mà còn rất dễ phát sinh sai sót số học khi nhập các biểu thức đối xứng.
* **Kịch bản lỗi điển hình:**
  ```latex
  % Đoạn mã phức tạp bắt buộc phải dùng trong VMO 2022:
  \fp_set:Nn \l_tmpf_fp { \__fastgeo_fp_ref:nn {cB}{cx}^2 + \__fastgeo_fp_ref:nn {cB}{cy}^2 - \l_tmp_rad_fp^2 }
  \GeoSolve{ type = line-conic-intersect, line = lnAC, conic = {1, 0, 1, -2*cx, -2*cy, \l_tmpf_fp}, id = F }
  ```
* **Giải pháp kiến trúc:**
  Xây dựng trực tiếp solver chuyên dụng trong FastGeo v2.1:
  ```latex
  \GeoSolve{
    type = line-circle-intersect,
    line = lnAC,
    circle = cB,
    point1 = F1,
    point2 = F2
  }
  ```

### 3.2. [Xác thực] Thiếu Solver Trích Xuất Giao Điểm Thứ Hai Của Hai Đường Tròn (`circle-circle-other-intersect`)
* **Mô tả hiện tượng:** Tại VMO 2020 và VMO 2025, hai đường tròn $\omega_1, \omega_2$ cắt nhau tại hai điểm phân biệt $A$ và $S$. Điểm $A$ là điểm đã biết từ trước (điểm gốc của bài toán). FastGeo v2.0 không có hàm chuyên biệt để trích xuất điểm $S$ còn lại mà không phụ thuộc vào thứ tự nghiệm ${P_1, P_2}$.
* **Phân tích kỹ thuật tầng sâu:** Bộ giải đại số bậc hai tổng quát giải phương trình trục đẳng phương cắt đường tròn luôn sinh ra hai nghiệm theo thứ tự phụ thuộc vào dấu của căn biệt thức ($\pm \sqrt{\Delta}$). Thứ tự này có thể thay đổi tùy thuộc vào góc nghiêng của đường nối tâm, khiến người dùng không biết nghiệm nào là $A$, nghiệm nào là $S$. Để khắc phục, người dùng phải vận dụng hình học tổng hợp: $S = \text{reflect}(A, O_1 O_2)$ (đối xứng qua đường nối tâm).
* **Kịch bản lỗi điển hình:**
  Nếu vị trí hai đường tròn bị hoán đổi hoặc góc thay đổi, nghiệm `P1` có thể bị tráo vị trí cho `P2`, làm đảo lộn toàn bộ cấu trúc hình vẽ ở các bước tiếp theo.
* **Giải pháp kiến trúc:**
  Bổ sung solver thông minh tự động loại trừ điểm đã biết:
  ```latex
  \GeoSolve{
    type = circle-circle-other-intersect,
    circle1 = omega1,
    circle2 = omega2,
    known-point = A,
    id = S
  }
  ```
  Thuật toán: Nếu $\|P_1 - A\| < 10^{-12}$, trả về $P_2$; ngược lại trả về $P_1$.

### 3.3. [Xác thực] Thiếu Bộ Lọc Nghiệm Ngữ Nghĩa Cho Hệ Phương Trình Bậc Hai (Semantic Solution Selectors)
* **Mô tả hiện tượng:** Khi một cát tuyến cắt đường tròn tại hai điểm, bài toán luôn chỉ rõ một điểm cụ thể thông qua ngữ cảnh hình học (ví dụ: "cắt đường tròn tại $M, N$ sao cho $M$ nằm giữa $A$ và $B$", hoặc "$M$ nằm trên tia đối của $AB$"). FastGeo v2.0 chỉ trả về hai điểm vô hồn `pt1`, `pt2`, buộc người dùng phải tự suy luận xem điểm nào ứng với $M$.
* **Phân tích kỹ thuật tầng sâu:** Khoảng trống này vi phạm nguyên lý thiết kế hình học khai báo (Declarative Geometry). Người dùng muốn mô tả quan hệ không gian ("nằm trên tia", "nằm trong đoạn") chứ không muốn can thiệp vào đại số tọa độ ("chọn nghiệm có $x > 0$").
* **Kịch bản lỗi điển hình:**
  Khi tham số góc cực của điểm di động thay đổi từ $25^\circ$ sang $120^\circ$, thứ tự hai giao điểm bị hoán vị, khiến đoạn thẳng nối các điểm bị thắt nút (self-intersecting polygon).
* **Giải pháp kiến trúc:**
  Bổ sung hệ thống cờ chọn ngữ nghĩa (Semantic Selectors):
  ```latex
  \GeoSolve{
    type = line-circle-intersect,
    line = lnAB, circle = circO,
    filter = on-segment, segment = AB,
    id = M
  }
  \GeoSolve{
    type = line-circle-intersect,
    line = lnAB, circle = circO,
    filter = ray-opposite, origin = A, towards = B,
    id = N
  }
  ```

### 3.4. [Dự đoán] Hiện Tượng Mất Nghiệm Do Sai Số Dấu Phẩy Động Trong Tiếp Xúc Suy Biến (Near-Zero Discriminant Failure)
* **Mô tả hiện tượng:** Khi một đường thẳng tiếp xúc với đường tròn (hoặc hai đường tròn tiếp xúc ngoài), về mặt lý thuyết phương trình bậc hai có biệt thức $\Delta = 0$ (nghiệm kép). Tuy nhiên, do sai số làm tròn số thực dấu phẩy động (floating-point roundoff), giá trị tính toán thực tế có thể ra $\Delta = -1.0 \times 10^{-16} < 0$. Bộ giải kết luận phương trình "vô nghiệm" và báo lỗi sập biên dịch!
* **Phân tích kỹ thuật tầng sâu:** Trong kernel giải phương trình bậc hai `a x^2 + b x + c = 0`, lệnh kiểm tra nghiệm thông thường viết:
  ```latex
  \fp_compare:nNnTF { \l_delta_fp } < { 0 }
    { \msg_error:nn { fastgeo } { no-intersection } }
    { ... \fp_set:Nn \l_root_fp { sqrt(\l_delta_fp) } ... }
  ```
  Nếu $\Delta = -10^{-16}$, nhánh lỗi được kích hoạt dù về mặt hình học đây là một tiếp điểm hoàn hảo.
* **Kịch bản lỗi điển hình:**
  Dựng tiếp tuyến từ một điểm nằm trên đường tròn, hoặc tìm giao điểm của đường thẳng nối tâm với tiếp điểm.
* **Giải pháp kiến trúc:**
  Áp dụng ngưỡng dung sai số học (Numerical Epsilon Guard):
  ```latex
  \fp_compare:nNnTF { \l_delta_fp } < { -1e-12 }
    { \msg_error:nn { fastgeo } { no-intersection } }
    {
      \fp_compare:nNnTF { \l_delta_fp } < { 0 }
        { \fp_set:Nn \l_delta_fp { 0 } } % Ép về 0 nếu nằm trong ngưỡng sai số
        { }
      ...
    }
  ```

### 3.5. [Dự đoán] Tràn Tọa Độ & Sập Trình Phân Tích Khi Giao Điểm Tiệm Cận Vô Cực (Near-Parallel Degeneracy)
* **Mô tả hiện tượng:** Khi hai đường thẳng gần như song song (ví dụ góc giữa chúng chỉ là $0.001^\circ$), định thức ma trận hệ phương trình Cramer $\det = a_1 b_2 - a_2 b_1 \approx 10^{-14} \neq 0$. Bộ giải thực hiện phép chia và trả về tọa độ cực lớn: $x = 10^9, y = 10^9$. Khi TikZ đọc tọa độ này để dựng khung bao (bounding box), TeX sập với thông báo:
  ```
  ! Dimension too large.
  ```
* **Phân tích kỹ thuật tầng sâu:** Khổ giấy của TeX bị giới hạn ở độ dài tối đa xấp xỉ $575\,\text{cm}$ ($16383.99998\,\text{pt}$). Khi một điểm mang tọa độ vượt quá giới hạn này được chuyển sang TikZ, bộ máy tính toán kích thước của PGF tràn thanh ghi nguyên (`max dimen`).
* **Kịch bản lỗi điển hình:**
  Bài toán tứ giác có hai cạnh đối gần như song song (hình thang gần đúng) nhưng người dùng vẫn gọi macro tìm giao điểm hai cạnh đối.
* **Giải pháp kiến trúc:**
  1. Kiểm tra điều kiện suy biến trước khi giải: Nếu $|\det| < 10^{-8} \times \|u_1\| \cdot \|u_2\|$, phát cảnh báo `lines-almost-parallel` và gắn cờ điểm ở vô cực.
  2. Bổ sung cơ chế giới hạn tọa độ xuất đồ họa (Bounding Box Clamping).

### 3.6. [Dự đoán] Lỗi Phân Kỳ Khi Tính Tâm Ngoại Tiếp Của 3 Điểm Thẳng Hàng (Collinear Circumcenter Singularity)
* **Mô tả hiện tượng:** Khi người dùng gọi `\GeoCircumcenterFromPoints{O}{A, B, C}` trong một bài toán có tham số di động, tại một thời điểm đặc biệt nào đó của quỹ tích, ba điểm $A, B, C$ thẳng hàng. Bộ giải tâm ngoại tiếp sập với lỗi chia cho 0:
  ```
  ! LaTeX3 Error: Division by zero in \fp_eval:n
  ```
* **Phân tích kỹ thuật tầng sâu:** Công thức giải tích xác định tâm đường tròn qua 3 điểm có mẫu số là định thức:
  $$d = 2 \left(x_A (y_B - y_C) + x_B (y_C - y_A) + x_C (y_A - y_B)\right) = 4 S_{ABC}$$
  Khi $A, B, C$ thẳng hàng, diện tích tam giác $S_{ABC} = 0$, dẫn đến mẫu số $d = 0$.
* **Kịch bản lỗi điển hình:**
  Khảo sát đường tròn ngoại tiếp của một tam giác có đỉnh di động đi qua vị trí suy biến trên cạnh đối diện.
* **Giải pháp kiến trúc:**
  Bắt lỗi suy biến trước khi thực hiện phép chia:
  ```latex
  \fp_compare:nNnTF { abs(\l_det_d_fp) } < { 1e-10 }
    { \msg_error:nnnn { fastgeo } { collinear-circumcenter } {#2} {#1} }
    { ... giải bình thường ... }
  ```

### 3.7. [Dự đoán] Lỗi Chia Cho 0 Khi Tam Giác Suy Biến Trong Tọa Độ Barycentric (Zero-Perimeter Incenter Crash)
* **Mô tả hiện tượng:** Macro `\GeoIncenterAndContacts` tính tâm nội tiếp $I = \frac{a A + b B + c C}{a + b + c}$. Nếu hai đỉnh của tam giác trùng nhau (ví dụ $A \equiv B$), hoặc cả 3 đỉnh thẳng hàng tạo thành một đoạn thẳng gấp khúc suy biến, nửa chu vi và mẫu số có thể gây lỗi chia số học hoặc căn bậc hai của số âm trong bán kính $r = \sqrt{(s-a)(s-b)(s-c)/s}$.
* **Phân tích kỹ thuật tầng sâu:** Khi 3 điểm thẳng hàng với $C$ nằm giữa $A$ và $B$, ta có $c = a + b \implies s = c$. Khi đó $s - c = 0 \implies r = 0$. Nếu do sai số làm tròn số học mà $s - c = -10^{-16}$, hàm `sqrt(-1e-16)` phát sinh biệt thức ảo và làm sập `l3fp`.
* **Kịch bản lỗi điển hình:**
  Dựng đường tròn nội tiếp trong bài toán tìm cực trị khi một đỉnh tiến sát về một cạnh.
* **Giải pháp kiến trúc:**
  Thêm lớp phòng vệ kiểm tra tính hợp lệ của tam giác (Triangle Inequality Guard) trước khi tính các đại lượng nội tiếp.

### 3.8. [Dự đoán] Khoảng Trống Bộ Dựng 4 Tiếp Tuyến Chung của Hai Đường Tròn (Bitangents Engine)
* **Mô tả hiện tượng:** Trong các bài toán Olympic về tiếp xúc tương hỗ (như VMO 2025), việc dựng 2 tiếp tuyến chung ngoài hoặc 2 tiếp tuyến chung trong của hai đường tròn $(O_1, R_1)$ và $(O_2, R_2)$ là một nhu cầu cực kỳ bức thiết. FastGeo hoàn toàn chưa có macro nào hỗ trợ tính năng này.
* **Phân tích kỹ thuật tầng sâu:** Tiếp tuyến chung được xác định thông qua tâm vị tự ngoài $H_{\text{ext}} = \frac{R_2 O_1 - R_1 O_2}{R_2 - R_1}$ và tâm vị tự trong $H_{\text{int}} = \frac{R_2 O_1 + R_1 O_2}{R_2 + R_1}$, sau đó kẻ tiếp tuyến từ các tâm vị tự này đến một trong hai đường tròn. Trường hợp $R_1 = R_2$, tâm vị tự ngoài tiến ra vô cực, tiếp tuyến chung ngoài song song với đường nối tâm. Sự phức tạp của các trường hợp biên khiến người dùng không thể tự lập trình bằng Expl3 nếu không có sự hỗ trợ từ core package.
* **Kịch bản lỗi điển hình:**
  Bài toán yêu cầu: "Kẻ tiếp tuyến chung ngoài của $(O_1)$ và $(O_2)$ cắt dây cung chung tại $P$".
* **Giải pháp kiến trúc:**
  Xây dựng macro hoàn chỉnh trong FastGeo v2.1:
  ```latex
  \GeoBitangents{
    circle1 = circ1,
    circle2 = circ2,
    type = outer, % hoặc inner
    line1 = tanL1,
    line2 = tanL2
  }
  ```

### 3.9. [Dự đoán] Khoảng Trống Trục Đẳng Phương & Tâm Đẳng Phương (Radical Axis & Radical Center Engine)
* **Mô tả hiện tượng:** Các bài toán hình học hiện đại (VMO 2017, VMO 2024, VMO 2026) vận dụng phương tích và trục đẳng phương như một công cụ chủ đạo. FastGeo v2.0 chưa có macro xác định trục đẳng phương của hai đường tròn hoặc tâm đẳng phương của ba đường tròn.
* **Phân tích kỹ thuật tầng sâu:** Trục đẳng phương của hai đường tròn $(x-x_1)^2 + (y-y_1)^2 - R_1^2 = 0$ và $(x-x_2)^2 + (y-y_2)^2 - R_2^2 = 0$ là đường thẳng tuyến tính:
  $$2(x_1 - x_2) x + 2(y_1 - y_2) y + (x_2^2 + y_2^2 - R_2^2) - (x_1^2 + y_1^2 - R_1^2) = 0$$
  Đây là một phép tính đại số tuyến tính hoàn toàn có thể đóng gói gọn gàng trong Expl3.
* **Kịch bản lỗi điển hình:**
  Người dùng phải tự tìm giao điểm của hai đường tròn hoặc tính phương tích để viết phương trình đường thẳng.
* **Giải pháp kiến trúc:**
  Bổ sung vào core:
  ```latex
  \GeoRadicalAxis{ circle1 = c1, circle2 = c2, id = lineRad }
  \GeoRadicalCenter{ circle1 = c1, circle2 = c2, circle3 = c3, id = ptRadCenter }
  ```

---

## 4. TRỤC III: MÔ-ĐUN ĐO ĐẠC METRIC, VỊ TỪ KIỂM CHỨNG & TỐI ƯU HÓA HÌNH HỌC

### 4.1. [Xác thực] Thiếu Hụt Mô-đun Đo Đạc Khoảng Cách & Góc Hình Học Nội Sinh (`\GeoDistance`, `\GeoAngle`)
* **Mô tả hiện tượng:** Không có macro nào trong FastGeo cho phép đo khoảng cách Euclid giữa hai điểm hoặc đo góc tạo bởi 3 điểm và lưu vào thanh ghi hoặc in trực tiếp ra bảng số liệu.
* **Phân tích kỹ thuật tầng sâu:** Để in một khoảng cách trong Bảng số liệu ở Trang 3, người dùng hiện phải viết các biểu thức toán học thủ công hoặc sử dụng phần mềm ngoài để đưa số liệu vào. Điều này phá vỡ tính "tự động hóa giải tích" của thư viện.
* **Kịch bản lỗi điển hình:**
  Tại bài toán VMO 2009, việc kiểm chứng $MN = 6.2354$ phải dùng lệnh căn thức tường minh trong văn bản thay vì gọi `\GeoDistance{M}{N}`.
* **Giải pháp kiến trúc:**
  Triển khai mô-đun Metric trong FastGeo v2.1:
  ```latex
  \GeoDistance{ point1 = M, point2 = N, register = \l_dist_fp }
  \GeoAngle{ ray1 = A, vertex = B, ray2 = C, unit = deg, register = \l_ang_fp }
  ```

### 4.2. [Xác thực] Thiếu Hụt Thuật Toán Tính Diện Tích Đa Giác Tọa Độ Gauss (`\GeoPolygonArea`)
* **Mô tả hiện tượng:** Không thể tính diện tích của một tam giác hoặc tứ giác ngay trong tài liệu LaTeX.
* **Phân tích kỹ thuật tầng sâu:** Diện tích đa giác có thể tính toán với độ phức tạp $O(n)$ thông qua công thức dây giày Gauss (Shoelace formula):
  $$S = \frac{1}{2} \left| \sum_{i=1}^{n} (x_i y_{i+1} - x_{i+1} y_i) \right|$$
  Việc thiếu thuật toán này khiến các bài toán khảo sát diện tích (như VMO 2010: diện tích $\triangle AMN$) không thể hoàn toàn tự động khép kín.
* **Kịch bản lỗi điển hình:**
  Không thể xuất giá trị diện tích động khi thay đổi tham số điểm di động.
* **Giải pháp kiến trúc:**
  Xây dựng macro tính diện tích đa giác nhận danh sách đỉnh tùy ý:
  ```latex
  \GeoPolygonArea{ points = {A, M, N}, register = \l_area_fp }
  ```

### 4.3. [Dự đoán] Lỗi Đảo Dấu Diện Tích Do Thứ Tự Định Hướng Ngược Chiều Kim Đồng Hồ (Clockwise Signed Area Anomaly)
* **Mô tả hiện tượng:** Khi người dùng tính diện tích có hướng (Signed Area) hoặc tích có hướng của 3 điểm $A, B, C$, kết quả mang dấu âm nếu các điểm được liệt kê theo chiều kim đồng hồ. Nếu macro không lấy trị tuyệt đối trước khi gán cho bán kính hoặc tỉ số, các phép tính căn bậc hai tiếp theo sẽ sập.
* **Phân tích kỹ thuật tầng sâu:** Công thức định thức ma trận $2 \times 2$ nhạy cảm với thứ tự đỉnh. Nếu không phân biệt rành mạch giữa `\GeoSignedArea` (diện tích đại số có hướng) và `\GeoArea` (diện tích hình học không âm), các thuật toán suy luận tiếp theo sẽ nhận giá trị âm bất hợp lệ.
* **Giải pháp kiến trúc:**
  Tách bạch hai hàm: `\GeoPolygonSignedArea` (cho giải tích định hướng) và `\GeoPolygonArea` (luôn bọc qua `abs(...)`).

### 4.4. [Xác thực] Thiếu Hệ Thống Vị Từ Boolean Kiểm Chứng Mệnh Đề Hình Học (Geometric Predicate Engine)
* **Mô tả hiện tượng:** FastGeo v2.0 chưa có khả năng tự động đánh giá các tính chất hình học dưới dạng chân trị Boolean (`TRUE / FALSE`).
* **Phân tích kỹ thuật tầng sâu:** Trong các bài toán Olympic, mục tiêu cuối cùng thường là: "Chứng minh $A, B, C$ thẳng hàng", "Chứng minh $OA \perp AI$", "Chứng minh $K, D, M, N$ đồng viên". Hiện tại, người dùng phải lập bảng so sánh thủ công ở Trang 3. Một động cơ hình học tính toán hoàn chỉnh phải có khả năng tự động đưa ra kết luận: `PASS / FAIL` kèm sai số số học.
* **Giải pháp kiến trúc:**
  Xây dựng hệ thống Predicates với dung sai $\epsilon = 10^{-12}$:
  ```latex
  \GeoAssertCollinear{ points = {E, O, I}, tolerance = 1e-12 }
  \GeoAssertConcyclic{ points = {K, D, M, N}, tolerance = 1e-12 }
  \GeoAssertOrthogonal{ line1 = OA, line2 = AI, tolerance = 1e-12 }
  ```

### 4.5. [Dự đoán] Sai Số Ngưỡng Nhận Diện Trong Vị Từ Đồng Viên & Thẳng Hàng (Epsilon-Tolerance Failure)
* **Mô tả hiện tượng:** Khi kiểm tra 4 điểm đồng viên bằng định thức ma trận bậc 4 (Cayley-Menger hoặc định thức tọa độ), giá trị định thức trên máy tính không bao giờ bằng 0 tuyệt đối mà dao động quanh $10^{-15} \sim 10^{-14}$. Nếu lập trình viên so sánh cứng: `\fp_compare:nNnTF { det } = { 0 }`, phép kiểm tra sẽ luôn trả về `FALSE`, dẫn đến kết luận sai lệch nghiêm trọng!
* **Phân tích kỹ thuật tầng sâu:** Tích lũy sai số dấu phẩy động qua nhiều phép tính trung gian (chia đoạn, tính tâm, giao điểm) làm trôi dạt chữ số có nghĩa cuối cùng.
* **Giải pháp kiến trúc:**
  Chuẩn hóa ngưỡng dung sai tương đối (Relative Epsilon Test):
  $$|\text{det}| < \epsilon \times (\text{scale})^k$$
  thay vì so sánh tuyệt đối với số 0.

### 4.6. [Xác thực] Thiếu Mô-đun Quét Biến Thiên & Khảo Sát Điểm Cố Định / Cực Trị (`\GeoSweepParameter`)
* **Mô tả hiện tượng:** Không có công cụ nào cho phép người dùng thay đổi tham số góc $\theta$ từ $0^\circ$ đến $360^\circ$ để tự động vẽ đường bao quỹ tích (Locus curve) hoặc tìm vị trí đạt giá trị lớn nhất của một hàm mục tiêu.
* **Phân tích kỹ thuật tầng sâu:** Bản chất của TeX là một hệ thống dàn trang tĩnh, không có vòng lặp đồ họa động thời gian thực. Tuy nhiên, LaTeX3 hoàn toàn có khả năng thực thi vòng lặp `\int_step_inline:nnnn` để tính toán $N$ vị trí mẫu và xuất ra một đường cong nội suy Bézier hoặc tập hợp điểm trong TikZ.
* **Giải pháp kiến trúc:**
  Xây dựng mô-đun quét tham số trong FastGeo v3.0:
  ```latex
  \GeoSweepParameter{
    variable = \theta,
    from = 0, to = 180, step = 5,
    evaluate = { \GeoPoint{ id = A, polar = {3.6, \theta} } ... },
    collect-locus = { pt = H, path-out = locusH }
  }
  ```

---

## 5. TRỤC IV: TẦNG HIỂN THỊ ĐỒ HỌA, MỸ THUẬT & TRÌNH BÀY ẤN BẢN

### 5.1. [Xác thực] Xung Đột Nhãn Điểm Đồ Họa (Label Overlap & Occlusion) Trong Cấu Hình Mật Độ Cao
* **Mô tả hiện tượng:** Trong các bài toán có nhiều đường thẳng cắt nhau ở góc hẹp (như VMO 2026, VMO 2024, VMO 2012), các nhãn văn bản của điểm ($A, B, C, D, M, N, P, Q, S, T$) thường xuyên bị đè lên đường vẽ hoặc đè lên nhau, gây khó khăn cho việc đọc bản vẽ.
* **Phân tích kỹ thuật tầng sâu:** TikZ định vị nhãn dựa trên các vị trí la bàn cố định (`above`, `below`, `left`, `right`, `above left`...). Khi hai điểm nằm cách nhau dưới $0.5\,\text{cm}$, bán kính của nhãn chữ (thường rộng $0.4\,\text{cm}$) chắc chắn sẽ giao nhau.
* **Kịch bản lỗi điển hình:**
  Các tiếp điểm Mixtilinear nằm sát tiếp điểm nội tiếp trên cạnh tam giác.
* **Giải pháp kiến trúc:**
  Phát triển thuật toán tự động tính toán hướng đặt nhãn dựa trên trường vector lực đẩy (xem mục 5.2).

### 5.2. [Dự đoán] Thiếu Thuật Toán Trường Lực Tự Động Né Nhãn (Repulsive Vector Field Auto-Labeling)
* **Mô tả hiện tượng:** Người dùng phải tốn rất nhiều thời gian "thử và sai" (trial-and-error) để chỉnh từng góc nhãn `[above right=1pt]`, `[below left=2pt]` cho từng điểm trong mỗi bài toán.
* **Phân tích kỹ thuật tầng sâu:** Bài toán bố trí nhãn tự động (Automatic Label Placement) là một bài toán NP-hard kinh điển trong khoa học thông tin địa lý (GIS). Tuy nhiên, đối với một cấu hình hình học hữu hạn ($N \le 20$ điểm), ta hoàn toàn có thể áp dụng thuật toán mô phỏng lực đẩy Coulomb:
  * Mỗi đoạn thẳng và đường tròn phát ra một trường lực đẩy đối với nhãn chữ.
  * Nhãn chữ của điểm $P$ sẽ tự động bị đẩy về hướng có tổng lực cản nhỏ nhất (hướng không gian trống rỗng quanh điểm).
* **Giải pháp kiến trúc:**
  Xây dựng macro tính toán góc đặt nhãn tối ưu trong Expl3 trước khi xuất TikZ:
  ```latex
  \GeoAutoLabel{ points = {A, B, C, D, M, N}, avoid-lines = {lnAB, lnCD} }
  ```

### 5.3. [Xác thực] Xung Đột Unexpandable Macro `\GeoPrint` Với PGF Math Parser Trong Tọa Độ Trực Tiếp
* **Mô tả hiện tượng:** Gọi `(\GeoPrint{A.x}, \GeoPrint{A.y})` bên trong câu lệnh vẽ TikZ làm sập PGF Parser với lỗi `Unknown operator E`.
* **Phân tích kỹ thuật tầng sâu:** PGF Math Parser yêu cầu chuỗi token đầu vào phải có khả năng mở rộng thuần túy (purely expandable) thành một chuỗi số thực trước khi đưa vào bộ tính toán của TeX. Macro `\GeoPrint` chứa logic kiểm tra định dạng (`format=dec`, `precision=4`) và sử dụng `\NewDocumentCommand` không thể mở rộng ở tầng TeX primitive `\edef`.
* **Giải pháp kiến trúc:**
  1. Cấm sử dụng `\GeoPrint` bên trong các cặp ngoặc tọa độ TikZ.
  2. Bắt buộc sử dụng `\GeoExportTikZ` để tạo các TikZ coordinate trước khi vẽ.
  3. Cung cấp macro mở rộng thuần túy (Pure Expandable Macro) `\GeoNum{A.x}` chuyên dụng cho tầng đồ họa.

### 5.4. [Dự đoán] Phá Vỡ Tỉ Lệ Bounding Box TikZ Khi Điểm Nằm Ngoài Vùng Cắt (Unclipped Canvas Blowup)
* **Mô tả hiện tượng:** Một số bài toán Olympic có các giao điểm nằm rất xa vùng hình vẽ chính (ví dụ giao điểm của hai tiếp tuyến ngoài của hai đường tròn gần bằng nhau, hoặc điểm đối cực ngoài). Nếu người dùng vẽ đoạn thẳng nối đến điểm này mà không có `\clip`, toàn bộ hình vẽ TikZ sẽ bị co nhỏ lại chỉ còn một chấm nhỏ ở giữa trang giấy!
* **Phân tích kỹ thuật tầng sâu:** TikZ tự động mở rộng Bounding Box để bao bọc mọi điểm được vẽ trong môi trường `tikzpicture`. Nếu một điểm có tọa độ $(150, 200)$, TikZ sẽ thiết lập chiều rộng hình vẽ là $150\,\text{cm}$, dẫn đến việc trang giấy bị tràn khung (Overfull page) hoặc hình vẽ bị thu nhỏ vô lý.
* **Giải pháp kiến trúc:**
  Tự động bổ sung khung cắt thông minh (`\clip`) dựa trên kích thước của các đối tượng hình học cơ sở, tự động cắt tỉa các tia kéo dài ở biên khung nhìn.

### 5.5. [Xác thực] Nguy Cơ Tràn Ngân Sách Trang (Page Budget Spillover) Do Biểu Thức Bảng Biểu Quá Rộng
* **Mô tả hiện tượng:** Trong Bảng 2 (Kiểm chứng số học) ở Trang 3, các công thức đại số dài như:
  `$(x_X - x_M)(y_N - y_M) - (y_X - y_M)(x_N - x_M)$`
  khiến bảng vượt quá độ rộng của văn bản (`\textwidth = 17.4\,\text{cm}`), sinh cảnh báo:
  ```
  Overfull \hbox (127.92386pt too wide) in paragraph at lines 393--405
  ```
  Điều này làm vỡ bố cục mỹ thuật và có nguy cơ đẩy các dòng nhận xét xuống Trang 4.
* **Phân tích kỹ thuật tầng sâu:** Môi trường `tabular` với định dạng cột `l` hoặc `c` không tự động ngắt dòng văn bản. Khi các biểu thức toán học quá dài nằm trong một ô, độ rộng của cột bằng đúng độ rộng của biểu thức đó, bất kể kích thước trang giấy.
* **Giải pháp kiến trúc:**
  1. Bắt buộc sử dụng cột có độ rộng cố định và cho phép bẻ từ: `>{\raggedright\arraybackslash}p{4.0cm}`.
  2. Rút gọn các biểu thức kiểm chứng đại số bằng ký hiệu vector rút gọn: $\vec{AM} \cdot \vec{AN} = \Delta x_M \Delta x_N + \Delta y_M \Delta y_N$.
  3. Sử dụng font `\scriptsize` hoặc `\footnotesize` đồng bộ cho các bảng kiểm chuẩn số liệu.

### 5.6. [Dự đoán] Bất Tương Thích Màu Sắc Khi Xuất In Đơn Sắc Trắng Đen (Grayscale Degradation)
* **Mô tả hiện tượng:** Các hình vẽ v2.0 sử dụng hệ màu phong phú (`primaryblue`, `primaryred`, `primarygreen`, `primaryorange`, `primarypurple`). Khi tài liệu được in ấn bằng máy in laser trắng đen hoặc photocopy tài liệu học tập, các đường phân giác (tím), tiếp tuyến (cam), cát tuyến (đỏ) đều bị biến thành các sắc thái xám nhờ nhờ, không thể phân biệt được đâu là đường nào.
* **Phân tích kỹ thuật tầng sâu:** Thiết kế đồ họa không áp dụng nguyên lý đa dạng hóa kênh truyền đạt thông tin (Redundant Visual Encoding). Khi mất kênh màu sắc, hình vẽ hoàn toàn mất tính tương phản nếu các đường nét đều dùng chung kiểu nét liền (solid lines).
* **Giải pháp kiến trúc:**
  Kết hợp màu sắc với kiểu nét vẽ đặc thù:
  * Đường phân giác: Luôn dùng nét gạch chấm (`dashdotted`).
  * Đường tiếp tuyến / đối cực: Luôn dùng nét đứt quãng (`dashed`).
  * Đường nối tâm / đường cao: Luôn dùng nét chấm mịn (`dotted`).
  * Tam giác chính: Luôn dùng nét liền đậm (`line width=1.3pt`).

---

## 6. BẢNG TỔNG HỢP & PHÂN LOẠI TOÀN DIỆN CÁC KHUYẾT TẬT KIẾN TRÚC

Bảng dưới đây phân loại toàn bộ **25 khuyết tật kỹ thuật** (bao gồm cả các lỗi đã xác thực trong `example_evaluation_02.md` và các khuyết tật tương tự dự đoán chưa bộc lộ):

| Mã Số | Tên Khuyết Tật / Hạn Chế Kỹ Thuật | Trạng Thái | Mức Độ Rủi Ro | Phân Loại Kiến Trúc | Hậu Quả Kỹ Thuật Khi Gặp Sự Cố |
| :---: | :--- | :---: | :---: | :--- | :--- |
| **K-01** | Xung đột `commandchars` trong môi trường Verbatim | **Đã xác thực** | **Nghiêm trọng (Fatal)** | Kernel & Parser | Sập biên dịch, terminal timeout, mã misused float. |
| **K-02** | Xung đột catcode trong môi trường `listings` / `minted` | **Dự đoán** | Trung bình | Kernel & Parser | Báo lỗi cú pháp khi nhúng Expl3 vào tệp lớn. |
| **K-03** | Lỗi parser khi tên điểm chứa dấu gạch dưới (`_`) | **Đã xác thực** | **Nghiêm trọng (Fatal)** | Kernel & Parser | Sập trình đánh giá số thực `Invalid operation abs(())`. |
| **K-04** | Lỗi parser khi tên điểm chứa ký tự prime / nháy (`'`) | **Dự đoán** | Cao | Kernel & Parser | TeX active character không thể gán vào tên macro. |
| **K-05** | Xung đột dấu phẩy trong biểu thức tọa độ phức tạp | **Dự đoán** | Trung bình | l3keys Parser | Phân tách nhầm thuộc tính, báo lỗi key không tồn tại. |
| **K-06** | Ghi đè biến cục bộ dùng chung khi lồng macro | **Dự đoán** | **Nghiêm trọng** | State Management | Tọa độ bị sai lệch hoặc gán mặc định về $(0, 0)$. |
| **K-07** | Rò rỉ bảng băm và tràn bộ nhớ TeX hash table | **Dự đoán** | Cao | Memory Architecture | Tràn bộ nhớ khi biên dịch sách chứa nhiều bài toán. |
| **S-01** | Thiếu solver trực tiếp đường thẳng - đường tròn | **Đã xác thực** | Cao | Nonlinear Solvers | Buộc người dùng khai triển conic 6 hệ số cồng kềnh. |
| **S-02** | Thiếu solver trích xuất giao điểm thứ hai của 2 đường tròn | **Đã xác thực** | Trung bình | Nonlinear Solvers | Phải dựa vào hình học tổng hợp (đối xứng qua nối tâm). |
| **S-03** | Thiếu bộ lọc nghiệm ngữ nghĩa (Semantic Filter) | **Đã xác thực** | Cao | Solver Semantics | Dễ bị tráo đổi nghiệm khi tham số di động đổi góc. |
| **S-04** | Mất nghiệm do sai số dấu phẩy động khi tiếp xúc suy biến | **Dự đoán** | **Nghiêm trọng** | Numerical Stability | $\Delta = -10^{-16} < 0$ khiến solver báo vô nghiệm. |
| **S-05** | Tràn tọa độ khi hai đường thẳng gần song song | **Dự đoán** | **Nghiêm trọng (Fatal)** | Numerical Degeneracy | Điểm tiệm cận vô cực gây lỗi `Dimension too large`. |
| **S-06** | Lỗi phân kỳ chia cho 0 khi tính tâm ngoại tiếp 3 điểm thẳng hàng | **Dự đoán** | **Nghiêm trọng (Fatal)** | Geometry Singularity | Mẫu số $d = 4S_{ABC} = 0$ làm sập Expl3. |
| **S-07** | Lỗi căn bậc hai số âm khi tam giác nội tiếp suy biến | **Dự đoán** | Cao | Geometry Singularity | Nửa chu vi $s - c < 0$ do làm tròn khiến bán kính $r$ ảo. |
| **S-08** | Thiếu bộ dựng 4 tiếp tuyến chung của hai đường tròn | **Dự đoán** | Trung bình | Advanced Geometry | Không giải được các bài toán tiếp xúc tương hỗ phức tạp. |
| **S-09** | Thiếu solver trục đẳng phương và tâm đẳng phương | **Dự đoán** | Trung bình | Advanced Geometry | Người dùng phải tự lập phương trình phương tích ngoài. |
| **M-01** | Thiếu mô-đun đo khoảng cách và góc hình học | **Đã xác thực** | Trung bình | Metric Engine | Không trích xuất được độ dài tự động vào tài liệu. |
| **M-02** | Thiếu thuật toán tính diện tích đa giác tọa độ Gauss | **Đã xác thực** | Cao | Metric Engine | Không tự động hóa được các bài toán cực trị diện tích. |
| **M-03** | Lỗi đảo dấu diện tích do thứ tự đỉnh theo chiều kim đồng hồ | **Dự đoán** | Trung bình | Metric Engine | Diện tích mang giá trị âm làm sai lệch các phép tính sau. |
| **M-04** | Thiếu hệ thống vị từ Boolean kiểm chứng mệnh đề | **Đã xác thực** | Cao | Predicate Engine | Người dùng phải lập bảng kiểm chứng thủ công gián tiếp. |
| **M-05** | Sai số ngưỡng nhận diện trong kiểm tra đồng viên / thẳng hàng | **Dự đoán** | **Nghiêm trọng** | Predicate Engine | So sánh cứng với 0 khiến vị từ luôn trả về `FALSE`. |
| **M-06** | Thiếu mô-đun quét tham số cực trị và quỹ tích | **Đã xác thực** | Trung bình | Locus & Optimization | Không tự động vẽ được quỹ tích hay tìm $\max / \min$. |
| **V-01** | Xung đột và đè nhãn điểm trong cấu hình mật độ cao | **Đã xác thực** | Cao | Visual & Layout | Chữ đè lên đường nét, giảm chất lượng ấn bản. |
| **V-02** | Thiếu thuật toán trường lực đẩy tự động né nhãn | **Dự đoán** | Trung bình | Visual & Layout | Tốn nhiều thời gian tinh chỉnh thủ công tọa độ nhãn. |
| **V-03** | Xung đột `\GeoPrint` unexpandable với PGF Math Parser | **Đã xác thực** | **Nghiêm trọng (Fatal)** | Visual & Layout | Báo lỗi `Unknown operator E` khi vẽ TikZ trực tiếp. |

---

## 7. LỘ TRÌNH KIẾN TRÚC TỔNG THỂ CHO FASTGEO v2.1 VÀ v3.0

Để giải quyết triệt để toàn bộ 25 khuyết tật đã được nhận diện, nhóm kỹ thuật GeoCompute xây dựng lộ trình nâng cấp kiến trúc gồm 2 giai đoạn chiến lược:

```
                    LỘ TRÌNH TIẾN HÓA KIẾN TRÚC FASTGEO
                                     │
         ┌───────────────────────────┴───────────────────────────┐
         ▼                                                       ▼
   GIAI ĐOẠN 1: FASTGEO v2.1                               GIAI ĐOẠN 2: FASTGEO v3.0
   (Hợp Nhất Core & Phòng Vệ)                             (Đột Phá Metric & Dynamic)
         │                                                       │
  ├─ 1. Sáp nhập toàn bộ macro Preamble                   ├─ 1. Xây dựng Full Metric Engine:
  │     vào fastgeo.sty chính thức.                       │     - \GeoDistance, \GeoAngle
  ├─ 2. Triển khai Solver phi tuyến:                      │     - \GeoPolygonArea (Gauss).
  │     - line-circle-intersect                           ├─ 2. Hệ thống Vị từ Predicate Engine:
  │     - circle-circle-other-intersect                   │     - \GeoAssertCollinear
  │     - bitangents, radical-axis.                       │     - \GeoAssertConcyclic
  ├─ 3. Phòng vệ số học & Dung sai:                       │     - \GeoAssertOrthogonal.
  │     - Epsilon guard cho delta >= 0                    ├─ 3. Động cơ Quét Quỹ tích & Tối ưu:
  │     - Tránh chia cho 0 khi suy biến.                  │     - \GeoSweepParameter (Locus)
  ├─ 4. Bộ lọc Token Sanitizer:                           │     - Auto Min/Max Finder.
  │     - Hỗ trợ ký tự '_' và ''' an toàn.                └─ 4. Thuật toán né nhãn tự động
  └─ 5. Chuẩn hóa macro \GeoLegendBox.                         (Repulsive Force Field).
```

---

## 8. Kết Luận

Báo cáo kỹ thuật mở rộng `EVAL-EXAMPLE-02-EXTEND` không chỉ ghi nhận lại một cách trung thực và khoa học các bài học kinh nghiệm từ phiên bản v2.0, mà còn **đi trước một bước** trong việc dự báo toàn diện các rủi ro kiến trúc tiềm ẩn.

Việc phân loại chi tiết 25 khuyết tật theo 4 trục kiến trúc chính cùng với bảng quy chuẩn 4 trường minh bạch là nền tảng bảo đảm vững chắc nhất để thư viện **FastGeo v2.1 và v3.0** đạt tới sự hoàn thiện tối thượng: **Mạnh mẽ về đại số, hoàn hảo về hình học, an toàn về biên dịch và đỉnh cao về mỹ thuật ấn bản.**
