# fastTrig -- Sổ tay Hướng dẫn Người dùng (User Manual)
## Tập 8: Xử lý Lỗi, 8 Bẫy Thường gặp & Sổ tay Tra cứu Toàn diện

---

### Thông tin Tài liệu
- **Gói phần mềm:** `fasttrig` (v3.0.0, phát hành 2026-11-23)
- **Tập tài liệu:** Tập 8 / 8 tập (`manual-08`)
- **Chủ đề trung tâm:** Cẩm nang tra cứu 20 mã lỗi chẩn đoán `l3msg`, checklist 8 bẫy kỹ thuật thực tế, sổ tay tra cứu nhanh 13 lược đồ Payload và 4 kịch bản biên soạn thực chiến tổng hợp.
- **Tài liệu liên quan:** [README Master Portal](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/README.md) | [Tập 1: Khởi động Nhanh](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-01_2026-11-23_khoi-dong-nhanh-va-quy-tac-su-dung.md) | [Tập 2: Góc & Biến đổi](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-02_2026-11-23_goc-luong-giac-bien-doi-dang-thuc-va-truy-xuat.md) | [Tập 3: Tam giác & Hàm sóng](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-03_2026-11-23_tam-giac-ham-song-cuc-tri-va-mo-hinh-thuc-te.md) | [Tập 4: Phương trình & BPT](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-04_2026-11-23_phuong-trinh-tham-so-bat-phuong-trinh-va-ho-nghiem.md) | [Tập 5: Bảng biểu & Khảo thí](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-05_2026-11-23_bang-bieu-loi-giai-sgk-va-khao-thi-thpt-2025.md) | [Tập 6: Themes & Đường tròn](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-06_2026-11-23_do-hoa-tikz-theme-va-duong-tron-luong-giac.md) | [Tập 7: Đồ thị Sóng & Tam giác](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-07_2026-11-23_do-hoa-tikz-do-thi-song-tam-giac-mo-hinh-va-toa-do.md)

---

### Mục lục Tập 8
1. [Từ điển 20 Mã lỗi Chẩn đoán Hệ thống](#1-tu-dien-20-ma-loi-chan-doan-he-thong)
   - 1.1 [Nhóm 1: Định danh & Khóa tùy chọn](#11-nhom-1-dinh-danh--khoa-tuy-chon)
   - 1.2 [Nhóm 2: Góc lượng giác, Giá trị & Tam giác](#12-nhom-2-goc-luong-giac-gia-tri--tam-giac)
   - 1.3 [Nhóm 3: Cực trị, Phương trình & Khoảng đoạn](#13-nhom-3-cuc-tri-phuong-trinh--khoang-doan)
   - 1.4 [Nhóm 4: Khảo thí & Bảo vệ Macro Hệ thống](#14-nhom-4-khao-thi--bao-ve-macro-he-thong)
2. [Checklist 8 Bẫy Kỹ thuật Thực tế & Mẹo Thực hành Chuẩn](#2-checklist-8-bay-ky-thuat-thuc-te--meo-thuc-hanh-chuan)
3. [Sổ tay Tra cứu Nhanh Thuộc tính 13 Lược đồ Payload](#3-so-tay-tra-cuu-nhanh-thuoc-tinh-13-luoc-do-payload)
4. [Bốn Kịch bản Thực chiến Trọn gói (End-to-End Recipes)](#4-bon-kich-ban-thuc-chien-tron-goi-end-to-end-recipes)
   - Kịch bản A: Phương trình Lượng giác có ĐKXĐ & Khảo thí THPT 2025+
   - Kịch bản B: Khảo sát Hàm Sóng, Bảng Biến thiên & Đồ thị Tương giao
   - Kịch bản C: Hệ thức lượng, Giải Tam giác Trọn gói & Xuất Tọa độ
   - Kịch bản D: Bài toán Thực tế Bánh xe Ferris & Ôn tập Chuyên đề

---

### 1. Từ điển 20 Mã lỗi Chẩn đoán Hệ thống

Hệ thống thông báo của `fasttrig` được xây dựng để cung cấp thông tin chẩn đoán chính xác và thân thiện nhất cho tác giả. Dưới đây là 20 mã lỗi được chia thành 4 nhóm nghiệp vụ:

#### 1.1 Nhóm 1: Định danh & Khóa tùy chọn

| Mã lỗi & Mức độ | Nguyên nhân kích hoạt | Đoạn mã Sai | Cách sửa Đúng |
| :--- | :--- | :--- | :--- |
| `conflicting-id`<br>*(Lỗi nghiêm trọng)* | Người dùng vừa truyền tên ID ở tham số thứ nhất `{id1}`, vừa khai báo `id=id2` ở tùy chọn với hai tên khác nhau. | `\TrigAngle{a1}[id=a2, angle=30deg]` | Chọn một quy ước duy nhất:<br>`\TrigAngle{a1}[angle=30deg]`<br>hoặc `\TrigAngle[id=a1, angle=30deg]` |
| `missing-id`<br>*(Lỗi nghiêm trọng)* | Gọi lệnh khởi tạo đối tượng nhưng không cung cấp bất kỳ tên định danh nào qua cả hai kênh. | `\TrigTriangle[b=5, c=8, A=60deg]` *(quên ID)* | Cung cấp tên định danh cho đối tượng:<br>`\TrigTriangle{ABC}[b=5, c=8, A=60deg]` |
| `invalid-id`<br>*(Lỗi cú pháp)* | Tên định danh chứa ký tự đặc biệt bị cấm như `#`, `$`, `\`, `^`, `%`, hoặc dấu khoảng trắng. | `\TrigAngle{goc 1}[angle=45deg]` | Đặt tên ID bằng chữ cái, số, dấu gạch nối hoặc gạch dưới:<br>`\TrigAngle{goc-1}[angle=45deg]` |
| `duplicate-id`<br>*(Lỗi giao dịch)* | Tên định danh bị trùng với một đối tượng đã khởi tạo trước đó. `fasttrig` tuân thủ quy tắc **ID bất biến**, huỷ giao dịch để bảo vệ dữ liệu cũ. | `\TrigAngle{A}[angle=30deg]`<br>`\TrigAngle{A}[angle=60deg]` | Đặt tên định danh phân biệt cho từng đối tượng:<br>`\TrigAngle{A1}[angle=30deg]`<br>`\TrigAngle{A2}[angle=60deg]` |
| `unknown-id`<br>*(Lỗi truy xuất)* | Gọi lệnh in hoặc truy xuất thuộc tính từ một ID chưa từng được tạo ra trong bộ nhớ. | `\TrigPrint{tamGiacChuaCo.area}` | Đảm bảo lệnh tính toán khởi tạo đối tượng được chạy trước lệnh truy xuất. |
| `wrong-object-kind`<br>*(Lỗi tương thích)* | Dùng lệnh chuyên biệt của đối tượng này để xử lý đối tượng loại khác (ví dụ: in báo cáo tam giác cho một hàm sóng). | `\TrigWave{song1}[expr={sin(x)}]`<br>`\TrigPrintTriangleReport{song1}` | Kiểm tra đúng loại đối tượng đầu vào:<br>`\TrigTriangle{tri1}[...]`<br>`\TrigPrintTriangleReport{tri1}` |
| `unknown-key`<br>*(Cảnh báo / Lỗi)* | Viết sai chính tả tên khóa tùy chọn trong danh sách `[...]`. | `\TrigTikzUnitCircle{ptA}[radiuss=3cm]` | Kiểm tra đúng tên khóa tùy chọn:<br>`\TrigTikzUnitCircle{ptA}[radius=3cm]` |
| `missing-required-key`<br>*(Lỗi thiếu khóa)* | Thiếu khóa bắt buộc để thực hiện thuật toán (ví dụ: quên khóa `into` khi sinh câu hỏi trắc nghiệm Đúng/Sai). | `\TrigBuildTrueFalse{ptA}[seed=0]` | Bổ sung khóa bắt buộc:<br>`\TrigBuildTrueFalse{ptA}[seed=0, into=cauHoi1]` |
| `incompatible-option`<br>*(Lỗi xung đột)* | Thiết lập các tùy chọn loại trừ lẫn nhau trong cùng một lệnh. | `\TrigPrintSolutions{ptA}[style=cases, style=set]` | Chọn một phong cách kết xuất duy nhất. |

---

#### 1.2 Nhóm 2: Góc lượng giác, Giá trị & Tam giác

| Mã lỗi & Mức độ | Nguyên nhân kích hoạt | Đoạn mã Sai | Cách sửa Đúng |
| :--- | :--- | :--- | :--- |
| `invalid-angle-syntax`<br>*(Lỗi cú pháp góc)* | Biểu thức số đo góc không thể phân tích cú pháp số học (chứa ký tự lạ, cú pháp toán sai). | `\TrigAngle{g1}[angle={pi//3}]` | Sửa lại cú pháp biểu thức góc hợp lệ:<br>`\TrigAngle{g1}[angle={pi/3}]` |
| `invalid-trig-value`<br>*(Lỗi miền giá trị)* | Nhập giá trị lượng giác vượt quá đoạn $[-1; 1]$ đối với hàm $\sin$ hoặc $\cos$. | `\TrigFromValue{g1}[given={sin=2}, quadrant=1]` | Nhập giá trị hợp lệ trong đoạn $[-1; 1]$:<br>`\TrigFromValue{g1}[given={sin=1/2}, quadrant=1]` |
| `undefined-trig-value`<br>*(Lỗi kỳ dị)* | Truy vấn giá trị tại điểm gián đoạn của hàm số mà không qua bộ lọc an toàn (ví dụ $\tan 90^\circ$). | Tính toán trực tiếp số thực $\tan(\frac{\pi}{2})$ trong biểu thức toán số. | Sử dụng `\TrigPrintValueTable` hoặc kiểm tra điều kiện xác định trước. |
| `invalid-triangle-data`<br>*(Lỗi hình học)* | Dữ liệu đầu vào vi phạm bất đẳng thức tam giác ($a+b \le c$) hoặc tổng 3 góc khác $180^\circ$. | `\TrigTriangle{t1}[a=1, b=2, c=10]` | Đảm bảo dữ liệu thỏa mãn bất đẳng thức tam giác:<br>`\TrigTriangle{t1}[a=6, b=8, c=10]` |
| `ambiguous-ssa-triangle`<br>*(Cảnh báo)* | Bài toán giải tam giác theo trường hợp cạnh-cạnh-góc ($SSA$) có 2 nghiệm hình khả dĩ. | Khởi tạo tam giác với góc nhọn và cạnh đối nhỏ hơn cạnh kề. | Chỉ định rõ góc tù/góc nhọn bổ sung, hoặc sử dụng trường dữ liệu của nghiệm hình phù hợp. |

---

#### 1.3 Nhóm 3: Cực trị, Phương trình & Khoảng đoạn

| Mã lỗi & Mức độ | Nguyên nhân kích hoạt | Đoạn mã Sai | Cách sửa Đúng |
| :--- | :--- | :--- | :--- |
| `zero-denominator-extrema`<br>*(Lỗi kỳ dị)* | Tìm cực trị của hàm phân thức lượng giác có mẫu số triệt tiêu bằng 0 trên miền khảo sát. | `\TrigExtrema{e1}[expr={1/sin(x)}, domain={[0, pi]}]` | Thu hẹp miền khảo sát tránh điểm kỳ dị:<br>`\TrigExtrema{e1}[expr={1/sin(x)}, domain={[pi/6, 5*pi/6]}]` |
| `invalid-eq-syntax`<br>*(Lỗi phương trình)* | Biểu thức phương trình thiếu dấu đẳng thức `=`, sai tên biến hoặc sai cấu trúc toán học. | `\TrigSolveEq{pt1}[expr={sin(x) + 1}]` | Bổ sung vế phải và dấu bằng:<br>`\TrigSolveEq{pt1}[expr={sin(x) + 1 = 0}, var=x]` |
| `invalid-interval-syntax`<br>*(Lỗi khoảng đoạn)* | Cú pháp miền khảo sát không đúng quy tắc cặp ngoặc vuông hoặc ngoặc tròn. | `\TrigFilterDomain{pt1}[interval={0, 2*pi}]` | Bọc đúng định dạng ngoặc vuông hoặc tròn:<br>`\TrigFilterDomain{pt1}[interval={[0, 2*pi]}]` |

---

#### 1.4 Nhóm 4: Khảo thí & Bảo vệ Macro Hệ thống

| Mã lỗi & Mức độ | Nguyên nhân kích hoạt | Đoạn mã Sai | Cách sửa Đúng |
| :--- | :--- | :--- | :--- |
| `insufficient-tf-candidates`<br>*(Lỗi dữ liệu khảo thí)* | Khởi tạo câu hỏi trắc nghiệm Đúng/Sai nhưng đối tượng nguồn không cung cấp đủ 4 ý khẳng định. | Truyền một đối tượng rỗng hoặc bị lỗi khởi tạo trước đó. | Đảm bảo phương trình hoặc tam giác nguồn đã được giải thành công. |
| `short-answer-overflow`<br>*(Lỗi tràn phiếu OMR)* | Chuỗi kết quả trắc nghiệm trả lời ngắn vượt quá 4 ký tự quy định của phiếu trả lời trắc nghiệm Bộ GD&ĐT. | Định dạng kết quả số như `-12,5` hoặc `0,333` (đều có độ dài 5 ký tự). | Giảm số chữ số phần thập phân:<br>`\TrigFormatShortAnswer{obj.val}[decimals=0]` |
| `protected-macro-target`<br>*(Lỗi bảo mật macro)* | Dùng khóa `into=\macro` trỏ vào một lệnh hệ thống đã được bảo vệ (như `\def`, `\let`, `\textbf`, $\dots$). | `\TrigFormatShortAnswer{obj.val}[into=\textbf]` | Đổi tên lệnh đích sang tên biến thông thường của người dùng:<br>`\TrigFormatShortAnswer{obj.val}[into=\dapAn]` |

---

### 2. Checklist 8 Bẫy Kỹ thuật Thực tế & Mẹo Thực hành Chuẩn

1. **Bẫy 1: Ký tự gạch dưới `_` trong văn bản thường & 15 macro hệ thống được bảo vệ:**
   - Trong văn bản thông thường ngoài công thức toán, `_` là ký tự đặc biệt của TeX. Dù `fasttrig` đã chuẩn hóa catcode bên trong các lệnh của gói, bạn vẫn nên đặt tên ID dạng `goc-1`, `pt-A` thay vì dùng dấu gạch dưới.
   - Gói nghiêm cấm ghi đè 15 macro cốt lõi: `\def`, `\edef`, `\gdef`, `\let`, `\futurelet`, `\chardef`, `\countdef`, `\dimendef`, `\skipdef`, `\muskipdef`, `\toksdef`, `\newcount`, `\newdimen`, `\newskip`, `\newtoks`.
2. **Bẫy 2: Hàm tuần hoàn bắt buộc phải chỉ định miền hữu hạn:**
   - Các phương trình lượng giác luôn có vô số nghiệm tuần hoàn trên $\mathbb{R}$. Khi cần đếm nghiệm, tính tổng hoặc vẽ đồ thị, bắt buộc phải dùng `interval={[a, b]}` hoặc `range={a, b}`.
3. **Bẫy 3: Phân biệt `\TrigVal` và `\TrigPrint` / `\TrigGet`:**
   - `\TrigVal` là lệnh thuần túy có thể khai triển tức thì (*expandable*), lý tưởng để dùng trong `\fpeval{...}` hoặc tính tọa độ TikZ.
   - `\TrigPrint` và `\TrigGet` là lệnh bảo vệ (*protected*), có cơ chế tự động hâm nóng bộ nhớ đệm (*lazy warming*) để định dạng căn thức phân số đẹp mắt.
4. **Bẫy 4: Quy tắc ID Bất biến (Immutable ID Rule):**
   - Không được định nghĩa lại một ID đã tồn tại. Nếu cần tạo biến mới cho bài toán mới, hãy đặt tên phân biệt (`pt1`, `pt2`).
5. **Bẫy 5: Cơ chế Biên dịch Đơn Lượt (Single-Pass Compilation):**
   - `fasttrig` tính toán toàn bộ đại số và hình học ngay trong bộ nhớ RAM ở lượt biên dịch đầu tiên. Không cần chạy 2-pass `.aux` và không cần `--shell-escape`.
6. **Bẫy 6: Tương thích Tiếng Việt Đa Engine:**
   - Với `pdflatex`: Luôn khai báo `\usepackage[T5]{fontenc}`.
   - Với `xelatex` hoặc `lualatex`: Dùng `\usepackage{fontspec}` kèm font chữ Unicode có hỗ trợ dấu tiếng Việt.
7. **Bẫy 7: Bọc cặp ngoặc nhọn `{...}` quanh biểu thức chứa dấu phẩy hoặc ngoặc vuông:**
   - Khi truyền giá trị khóa có dấu phẩy hoặc ngoặc vuông (như `interval={[0, 2*pi]}`, `angles={0, pi/6, pi/2}`), bắt buộc phải bọc trong `{...}` để bộ phân giải khóa của LaTeX không hiểu nhầm dấu phẩy phân tách khóa.
8. **Bẫy 8: An toàn Khảo thí Đổi mới THPT 2025:**
   - Chế độ `mode=student` luôn tự động khóa sạch các trường đáp án, cấp độ nhận thức và lời giải.
   - Luôn kiểm soát độ dài kết quả trắc nghiệm trả lời ngắn $\le 4$ ký tự để không bị chặn bởi lỗi `short-answer-overflow`.

---

### 3. Sổ tay Tra cứu Nhanh Thuộc tính 13 Lược đồ Payload

Bảng tổng hợp các thuộc tính phổ biến nhất người dùng có thể truy xuất qua cú pháp `\TrigVal{<id>.<thuoc-tinh>}` hoặc `\TrigPrint{<id>.<thuoc-tinh>}`:

| Schema | Lệnh khởi tạo | Các thuộc tính người dùng phổ biến |
| :--- | :--- | :--- |
| `angle` | `\TrigAngle` | `deg`, `rad`, `principal`, `quadrant`, `sin`, `cos`, `tan`, `cot`, `sin_fp`, `cos_fp` |
| `from-value` | `\TrigFromValue` | `given_func`, `given_val`, `quadrant`, `sin`, `cos`, `tan`, `cot` |
| `reduce` | `\TrigReduce` | `result`, `result_tex` |
| `convert` | `\TrigConvert` | `val`, `unit`, `deg`, `rad`, `grad` |
| `identity` | `\TrigIdentity` | `result`, `result_tex` |
| `verify` | `\TrigVerify` | `holds` (`true`/`false`), `counterexample` |
| `triangle` | `\TrigTriangle` | `a`, `b`, `c`, `A`, `B`, `C`, `area`, `R`, `r`, `ha`, `hb`, `hc`, `ma`, `mb`, `mc`, `a_fp`, `area_fp` |
| `wave` | `\TrigWave` | `func`, `A_fp`, `omega`, `phase_fp`, `shift`, `period`, `y_min`, `y_max`, `parity` |
| `extrema` | `\TrigExtrema` | `max`, `min`, `max_at`, `min_at`, `range_tex` |
| `model` | `\TrigModel` | `model_type`, `height`, `amplitude`, `period`, `max_height`, `min_height`, `first_time` |
| `equation` / `roots` | `\TrigSolveEq`, `\TrigExcludeRoots`, `\TrigCombineRoots` | `status`, `var`, `k_symbol`, `family_count`, `point_count`, `accepted_count`, `excluded_count`, `family.1`, `family.2` |
| `domain-roots` | `\TrigFilterDomain` | `interval`, `count`, `roots`, `sum` |
| `true-false` | `\TrigBuildTrueFalse` | `item_count`, `seed`, `item.1.level`, `item.1.answer`, `item.2.level`, `item.2.answer`, $\dots$ |

---

### 4. Bốn Kịch bản Thực chiến Trọn gói (End-to-End Recipes)

Dưới đây là 4 tài liệu LaTeX mẫu hoàn chỉnh, sẵn sàng biên dịch trực tiếp bằng `pdflatex`:

#### Kịch bản A: Phương trình Lượng giác có ĐKXĐ & Khảo thí THPT 2025+
*Mục tiêu:* Giải phương trình $\cos 3x = 0$ loại ĐKXĐ $\cos x \ne 0$, lọc nghiệm trên đoạn $[0; 2\pi]$, in lời giải SGK, xuất đề thi trắc nghiệm Đúng/Sai, định dạng ô điền phiếu trắc nghiệm và vẽ đường tròn nghiệm.

```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\section*{Kịch bản A: Giải Phương trình \& Soạn Đề thi THPT 2025}

% 1. Giải phương trình và xử lý tập nghiệm
\TrigSolveEq{ptGoc}[expr={cos(3*x) = 0}, var=x]
\TrigExcludeRoots{ptGoc}[exclude={cos(x) = 0}, into=nghiemThoa]
\TrigFilterDomain{nghiemThoa}[interval={[0, 2*pi]}, into=nghiemMien]

\subsection*{1. Lời giải Tự luận Chuẩn SGK}
\TrigExplainEq{nghiemThoa}[domain=nghiemMien, style=textbook, show-excluded=true]

\subsection*{2. Đề thi Trắc nghiệm Đúng/Sai (Phần II -- Đề Học sinh)}
\noindent\textbf{Câu 1.} Cho phương trình lượng giác $\frac{\cos 3x}{\cos x} = 0$. Xét tính đúng/sai của các mệnh đề sau:
\TrigBuildTrueFalse{nghiemThoa}[domain=nghiemMien, seed=0, into=cauHoiA]
\TrigPrintTrueFalseItems{cauHoiA}[mode=student, layout=1col]

\subsection*{3. Bảng Đáp án Dành cho Giáo viên}
\TrigPrintTrueFalseItems{cauHoiA}[mode=key, show-levels=true]

\subsection*{4. Trắc nghiệm Trả lời Ngắn (Phần III -- Điền Phiếu OMR)}
\noindent Số nghiệm của phương trình trên đoạn $[0; 2\pi]$ là: 
\fbox{\textbf{\TrigFormatShortAnswer{nghiemMien.count}}}

\subsection*{5. Minh họa Nghiệm trên Đường tròn Lượng giác}
\begin{center}
\TrigTikzUnitCircle{nghiemThoa}[
  radius          = 2.2cm,
  connect-polygon = true,
  show-excluded   = true,
  theme           = exam-bw
]
\end{center}

\end{document}
```

---

#### Kịch bản B: Khảo sát Hàm Sóng, Bảng Biến thiên & Đồ thị Tương giao
*Mục tiêu:* Khảo sát hàm sóng điều hòa $y = 2\sin(x + \frac{\pi}{3})$, xuất bảng biến thiên giải tích có mũi tên đồng biến/nghịch biến và vẽ đồ thị sóng có vạch chia $\pi$, đường tương giao $y = \sqrt{2}$.

```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\section*{Kịch bản B: Khảo sát Hàm Sóng \& Tương giao Đồ thị}

% Khởi tạo hàm sóng điều hòa
\TrigWave{songB}[expr={2*sin(x + pi/3)}]

\subsection*{1. Bảng Biến thiên Hàm số trên $[-\pi; \pi]$}
\TrigPrintSignTable{songB}[range={-pi, pi}, show-extrema=true]

\subsection*{2. Đồ thị Hàm số và Giao điểm với Đường thẳng $y = \sqrt{2}$}
\begin{center}
\TrigTikzDrawWave{songB}[
  range      = {-pi, pi},
  x-tick     = pi/2,
  width      = 9.5cm,
  height     = 4cm,
  intersect  = sqrt(2),
  show-roots = true,
  theme      = sgk-vietnam
]
\end{center}

\end{document}
```

---

#### Kịch bản C: Hệ thức lượng, Giải Tam giác Trọn gói & Xuất Tọa độ
*Mục tiêu:* Giải tam giác khi biết $b=8, c=5, \widehat{A}=60^\circ$, in báo cáo giải tích 6 thông số, vẽ tam giác chuẩn tỉ lệ kèm đường cao, đường tròn ngoại tiếp và xuất tọa độ để vẽ thêm đường trung tuyến bằng TikZ thuần.

```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\section*{Kịch bản C: Giải Tam giác \& Tùy biến Đồ họa Tọa độ}

% Giải tam giác theo trường hợp SAS
\TrigTriangle{tamGiacC}[b=8, c=5, A=60deg]

\subsection*{1. Báo cáo Chi tiết Toàn bộ Yếu tố Hình học Tam giác}
\TrigPrintTriangleReport{tamGiacC}[show-steps=true, show-table=true, fmt=exact]

\subsection*{2. Dựng hình Tam giác Chuẩn Tỉ lệ Tự động}
\begin{center}
\TrigTikzDrawTriangle{tamGiacC}[
  width             = 6.5cm,
  show-sides        = true,
  show-angles       = true,
  show-altitude     = A,
  show-circumcircle = true
]
\end{center}

\subsection*{3. Xuất Tọa độ và Vẽ thêm Đường Trung tuyến bằng TikZ Thuần}
\begin{center}
\begin{tikzpicture}
  % Xuất tọa độ đỉnh với tiền tố 'g' -> gA, gB, gC
  \TrigTikzExportCoords{tamGiacC}[prefix=g, width=6cm]
  
  % Vẽ tam giác bằng TikZ thuần
  \draw[line width=1.2pt, ftBlue, fill=ftLightGray!20] (gA) -- (gB) -- (gC) -- cycle;
  
  % Xác định trung điểm M của cạnh BC và kẻ trung tuyến AM
  \coordinate (M) at ($(gB)!0.5!(gC)$);
  \draw[dashed, ftRed, thick] (gA) -- (M) node[midway, right] {$m_a$};
  \fill[ftRed] (M) circle (1.5pt) node[below] {$M$};
  
  \node[above, ftBlue] at (gA) {$A$};
  \node[below left] at (gB) {$B$};
  \node[below right] at (gC) {$C$};
\end{tikzpicture}
\end{center}

\end{document}
```

---

#### Kịch bản D: Bài toán Thực tế Bánh xe Ferris & Ôn tập Chuyên đề
*Mục tiêu:* Lập mô hình bài toán bánh xe Ferris bán kính 25m, tâm cao 28m, chu kỳ 120s, tìm thời điểm đầu tiên đạt độ cao 40.5m, vẽ sơ đồ trực quan và xuất câu hỏi trắc nghiệm Đúng/Sai ôn tập chuyên đề.

```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\section*{Kịch bản D: Mô hình Bài toán Thực tế Vòng quay Ferris}

% Khởi tạo mô hình bánh xe Ferris
\TrigModel{ferrisD}[
  type          = ferris-wheel,
  radius        = 25,
  center-height = 28,
  period        = 120,
  start-pos     = bottom,
  target-height = 40.5
]

\subsection*{1. Lời giải Sư phạm Phân tích Chuyển động}
\TrigExplainExtrema{ferrisD}

\subsection*{2. Sơ đồ Hình học Trực quan Hóa Mô hình}
\begin{center}
\TrigTikzDrawModel{ferrisD}[width=7cm, show-target=true]
\end{center}

\subsection*{3. Bộ Câu hỏi Ôn tập Kèm Lời giải Chi tiết}
\TrigBuildTrueFalse{ferrisD}[seed=0, into=tfFerris]
\TrigPrintTrueFalseItems{tfFerris}[mode=solution, show-levels=true]

\end{document}
```

---
*Hoàn tất bộ cẩm nang hướng dẫn người dùng `fasttrig` v3.0.0 — Chúc quý thầy cô và các bạn đạt hiệu quả cao nhất trong giảng dạy và nghiên cứu toán học!*
