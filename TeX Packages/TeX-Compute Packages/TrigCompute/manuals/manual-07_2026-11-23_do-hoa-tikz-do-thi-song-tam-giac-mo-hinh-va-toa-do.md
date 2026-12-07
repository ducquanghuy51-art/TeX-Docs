# fastTrig -- Sổ tay Hướng dẫn Người dùng (User Manual)
## Tập 7: Đồ họa TikZ -- Đồ thị Sóng, Tam giác Giải tích, Mô hình Thực tế và Xuất Tọa độ

---

### Thông tin Tài liệu
- **Gói phần mềm:** `fasttrig` (v3.0.0, phát hành 2026-11-23)
- **Tập tài liệu:** Tập 7 / 8 tập (`manual-07`)
- **Chủ đề trung tâm:** Đồ họa giải tích nâng cao bằng TikZ: dựng đồ thị sóng tuần hoàn có vạch chia $\pi$, dựng hình học tam giác tỉ lệ chuẩn, trực quan hóa mô hình bài toán thực tế và xuất tọa độ tùy biến (`\TrigTikzExportCoords`).
- **Tài liệu liên quan:** [README Master Portal](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/README.md) | [Tập 1: Khởi động Nhanh](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-01_2026-11-23_khoi-dong-nhanh-va-quy-tac-su-dung.md) | [Tập 3: Tam giác & Hàm sóng](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-03_2026-11-23_tam-giac-ham-song-cuc-tri-va-mo-hinh-thuc-te.md) | [Tập 6: Themes & Đường tròn](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-06_2026-11-23_do-hoa-tikz-theme-va-duong-tron-luong-giac.md) | [Tập 8: Xử lý Lỗi & Tra cứu](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-08_2026-11-23_xu-ly-loi-bay-thuong-gap-va-tra-cuu-nhanh.md)

---

### Mục lục Tập 7
1. [Giới thiệu Kiến trúc Đồ họa Giải tích Nâng cao](#1-gioi-thieu-kien-truc-do-hoa-giai-tich-nang-cao)
2. [Đặc tả Chi tiết 4 Lệnh Đồ họa Chuyên sâu](#2-dac-ta-chi-tiet-4-lenh-do-hoa-chuyen-sau)
   - 2.1 [\TrigTikzDrawWave](#cmd-trigtikzdrawwave) -- Dựng đồ thị hàm sóng tuần hoàn có vạch chia $\pi$
   - 2.2 [\TrigTikzDrawTriangle](#cmd-trigtikzdrawtriangle) -- Dựng hình học giải tích tam giác chuẩn tỉ lệ
   - 2.3 [\TrigTikzDrawModel](#cmd-trigtikzdrawmodel) -- Vẽ sơ đồ hình học bài toán thực tế
   - 2.4 [\TrigTikzExportCoords](#cmd-trigtikzexportcoords) -- Xuất tọa độ TikZ để vẽ thủ công tùy biến
3. [Kỹ thuật Kết hợp TikZ Thuần và Điểm Tọa độ Xuất](#3-ky-thuat-ket-hop-tikz-thuan-va-diem-toa-do-xuat)

---

### 1. Giới thiệu Kiến trúc Đồ họa Giải tích Nâng cao

Trong khi đường tròn lượng giác (ở Tập 6) là công cụ nền tảng để biểu diễn nghiệm phương trình trên góc pha, thì các bài toán hàm số lớp 11, hình học lớp 10 và ứng dụng thực tế lại đòi hỏi những bức tranh đồ họa hoàn toàn khác biệt:
1. **Đồ thị hàm số tuần hoàn trên mặt phẳng tọa độ Decartes:** Vẽ các sóng điều hòa hình sin/côsin với các vạch chia trục hoành theo bội số hữu tỉ của $\pi$ ($\frac{\pi}{2}, \pi, \frac{3\pi}{2}, 2\pi$), đường cắt tương giao đồ thị $y = m$ và đặc biệt là kỹ thuật **tự động ngắt nhánh tiệm cận đứng** không bị nối xiên nét vẽ đối với các hàm số gián đoạn $\tan x$ và $\cot x$.
2. **Dựng hình học giải tích tam giác chuẩn xác:** Tự động tính toán tọa độ 3 đỉnh $A, B, C$ trên hệ trục tọa độ thực tế từ các yếu tố cạnh và góc ban đầu, vẽ các cạnh, góc, đường cao và đường tròn ngoại tiếp chuẩn xác theo tỉ lệ thực.
3. **Mô hình trực quan bài toán thực tế:** Vẽ sơ đồ vòng quay Ferris (với cabin và đường cao mục tiêu) hoặc tháp quan sát (với 2 góc nâng và đáy đo đạc).
4. **Cơ chế Cầu nối Xuất tọa độ (`\TrigTikzExportCoords`):** Cho phép xuất các điểm mút hình học thành các tọa độ TikZ chuẩn `(prefixA)`, `(prefixB)`, `(prefixP1)`, v.v., để tác giả tự do dùng các lệnh `\draw`, `\node`, `\fill` của TikZ thuần nhằm trang trí thêm mũi tên, văn bản chú thích hoặc vùng tô màu tùy thích.

---

### 2. Đặc tả Chi tiết 4 Lệnh Đồ họa Chuyên sâu

#### 2.1 \TrigTikzDrawWave
<a id="cmd-trigtikzdrawwave"></a>

##### 1. Tên lệnh & Cú pháp chuẩn
```latex
\TrigTikzDrawWave{<wave-id>}[range={a, b}, x-tick=..., width=..., height=..., intersect=..., shade-ineq=...]
```
*(Ghi chú: Lệnh có bí danh tương đương là `\TrigDrawWave`)*.

##### 2. Bảng tham số & Khóa tùy chọn
| Tham số / Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa & Quy tắc định dạng |
| :--- | :--- | :--- | :--- |
| `{<wave-id>}` | Tham số bắt buộc | *(Bắt buộc)* | Định danh đối tượng hàm sóng đã khởi tạo qua `\TrigWave`. |
| `range` | `danh sách` | `0, 2*pi` | Khoảng biến thiên $x \in [a, b]$ cần dựng đồ thị. Hỗ trợ biểu thức góc chứa `pi` (như `-pi, pi`). |
| `x-tick` | `chuỗi` | `pi` | Kiểu vạch chia trên trục hoành: `pi` (chia theo $\pi$), `pi/2` (chia theo $\frac{\pi}{2}$), `auto` hoặc `dec` (số thập phân). |
| `width` | `kích thước` | `9cm` | Chiều rộng tổng thể của khung đồ thị trên trang giấy. |
| `height` | `kích thước` | `4cm` | Chiều cao tổng thể của khung đồ thị trên trang giấy. |
| `intersect` | `chuỗi` | *(Rỗng)* | Giá trị tham số $m$ để kẻ đường thẳng tương giao nằm ngang $y = m$ và gióng các giao điểm xuống trục hoành $Ox$. |
| `shade-ineq` | `chuỗi` | `none` | Tô bóng miền nghiệm bất phương trình: `above` (phần đồ thị nằm phía trên đường $y=m$), `below` (nằm phía dưới) hoặc `none`. |
| `show-roots` | `boolean` | `false` | Đánh dấu các điểm giao của đồ thị với trục hoành $Ox$ ($y = 0$). |
| `show-asymptotes` | `boolean` | `true` | Với hàm $\tan x$ hoặc $\cot x$, tự động vẽ các đường tiệm cận đứng nét đứt màu xám. |
| `theme` | `chuỗi` | *(Mặc định)* | Áp dụng chủ đề màu sắc cục bộ (`sgk-vietnam`, `exam-bw`, `modern-color`, $\dots$). |
| `context` | `chuỗi` | `auto` | Tự động bọc `tikzpicture` nếu gọi độc lập, hoặc nhúng `inline`. |

##### 3. Cơ chế hoạt động & Quy tắc kết xuất
- **Kỹ thuật Ngắt Nhánh Tiệm cận Đứng Hoàn hảo (Clean Asymptote Breaks):**
  Khi vẽ hàm $\tan x$ trên $[-\pi; \pi]$, tại $x = \pm\frac{\pi}{2}$ hàm số tiến ra $\pm\infty$. Trong TikZ thông thường, nếu tính tọa độ thô, đồ thị sẽ xuất hiện một đoạn thẳng xiên nối liền từ $-\infty$ lên $+\infty$ làm sai bản chất toán học. Động cơ `fasttrig` tự động dò tìm các điểm kỳ dị và chủ động ngắt đường cong thành các nhánh độc lập, đồng thời kẻ đường tiệm cận đứng nét đứt tại các vị trí gián đoạn.
- **Tương giao Đồ thị Minh họa Nghiệm:** Khi khai báo `intersect=sqrt(2)` hoặc `intersect=1`, hệ thống tự động kẻ đường thẳng $y = m$, tìm các điểm cắt trên đường cong sóng và phóng các đoạn thẳng nét đứt gióng vuông góc xuống trục hoành, minh họa trực quan nghiệm của phương trình.

##### 4. Trạng thái và Dữ liệu Payload
- Truy xuất các thông số giải tích từ đối tượng `<wave-id>`: `func`, `A_fp`, `omega`, `phase_fp`, `shift`.

##### 5. Các bẫy thường gặp & Xử lý lỗi
- **Khai báo miền quá lớn:** Khuyến nghị chọn miền vẽ từ 1 đến 2 chu kỳ ($[0; 2\pi]$ hoặc $[-\pi; \pi]$) để đồ thị hiển thị rõ nét và đẹp mắt nhất.

##### 6. Mã nguồn MWE hoàn chỉnh chạy được
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\subsection*{1. Đồ thị Hàm số Sóng Sin có Vạch chia Pi và Đường Tương giao}
% Khởi tạo hàm sóng điều hòa y = 2sin(x + pi/3)
\TrigWave{hamSin}[expr={ 2*sin(x + pi/3) }]

\noindent Đồ thị sóng trên $[-\pi; \pi]$ kèm đường tương giao $y = \sqrt{2}$:
\par\noindent\TrigTikzDrawWave{hamSin}[
  theme      = sgk-vietnam,
  range      = {-pi, pi},
  x-tick     = pi/2,
  width      = 9cm,
  height     = 4cm,
  intersect  = sqrt(2),
  show-roots = true
]

\subsection*{2. Đồ thị Hàm Tang có Ngắt Nhánh Tiệm cận Đứng}
\TrigWave{hamTan}[expr={ tan(x) }]

\noindent Đồ thị hàm số $y = \tan x$ ngắt nhánh hoàn hảo tại $\pm\frac{\pi}{2}$:
\par\noindent\TrigTikzDrawWave{hamTan}[
  range           = {-pi, pi},
  x-tick          = pi/2,
  width           = 8.5cm,
  height          = 4cm,
  show-asymptotes = true
]

\end{document}
```

---

#### 2.2 \TrigTikzDrawTriangle
<a id="cmd-trigtikzdrawtriangle"></a>

##### 1. Tên lệnh & Cú pháp chuẩn
```latex
\TrigTikzDrawTriangle{<tri-id>}[width=..., show-sides=true|false, show-angles=true|false, show-altitude=none|A|B|C|all, show-circumcircle=true|false]
```
*(Ghi chú: Lệnh có bí danh tương đương là `\TrigDrawTriangle`)*.

##### 2. Bảng tham số & Khóa tùy chọn
| Tham số / Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa & Quy tắc định dạng |
| :--- | :--- | :--- | :--- |
| `{<tri-id>}` | Tham số bắt buộc | *(Bắt buộc)* | Định danh đối tượng tam giác đã giải qua `\TrigTriangle`. |
| `width` | `kích thước` | `6cm` | Chiều rộng chuẩn của cạnh đáy tam giác trên trang in. |
| `show-sides` | `boolean` | `true` | Hiển thị nhãn độ dài các cạnh $a, b, c$ tại trung điểm mỗi cạnh. |
| `show-angles` | `boolean` | `true` | Vẽ cung góc và nhãn số đo các góc $\widehat{A}, \widehat{B}, \widehat{C}$ tại các đỉnh. |
| `show-altitude` | `chuỗi` | `none` | Vẽ đường cao và ký hiệu góc vuông: `none`, `A` (kẻ từ đỉnh A), `B`, `C` hoặc `all`. |
| `show-circumcircle`| `boolean` | `false` | Vẽ đường tròn ngoại tiếp tam giác kèm tâm $O$ và bán kính $R$. |
| `theme` | `chuỗi` | *(Mặc định)* | Chủ đề màu sắc hiển thị. |
| `context` | `chuỗi` | `auto` | Tự động bọc `tikzpicture` hoặc nhúng `inline`. |

##### 3. Cơ chế hoạt động & Quy tắc kết xuất
- Lệnh tự động lấy tọa độ chính xác của 3 đỉnh: đặt đỉnh $B$ tại gốc $(0, 0)$, đỉnh $C$ tại $(a, 0)$ trên trục hoành, và đỉnh $A$ tại $(c\cos B, c\sin B)$. Toàn bộ hình vẽ được chuẩn hóa tỉ lệ theo tham số `width`.
- Cung góc tại các đỉnh được vẽ tự động bằng thư viện `angles` của TikZ với nhãn chữ đặt ở vị trí đối xứng thẩm mỹ.
- Khi bật `show-circumcircle=true`, tọa độ tâm ngoại tiếp $O$ được tính toán giải tích chính xác từ giao điểm các đường trung trực, đảm bảo đường tròn đi qua khít khao cả 3 đỉnh $A, B, C$.

##### 4. Trạng thái và Dữ liệu Payload
- Truy xuất các yếu tố hình học từ đối tượng `<tri-id>`: độ dài các cạnh $a, b, c$, số đo các góc và bán kính $R$.

##### 5. Các bẫy thường gặp & Xử lý lỗi
- Đối tượng tam giác phải được giải thành công bằng `\TrigTriangle` trước khi gọi lệnh vẽ.

##### 6. Mã nguồn MWE hoàn chỉnh chạy được
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\subsection*{Dựng Hình Tam giác Giải tích Chuẩn Tỉ lệ}
% Khởi tạo tam giác với b=8, c=5, góc A=60 độ
\TrigTriangle{tamGiacG}[b=8, c=5, A=60deg]

\noindent Hình vẽ tam giác tỉ lệ chuẩn kèm đường cao hạ từ đỉnh $A$ và đường tròn ngoại tiếp:
\par\noindent\TrigTikzDrawTriangle{tamGiacG}[
  width             = 6.5cm,
  show-sides        = true,
  show-angles       = true,
  show-altitude     = A,
  show-circumcircle = true
]

\end{document}
```

---

#### 2.3 \TrigTikzDrawModel
<a id="cmd-trigtikzdrawmodel"></a>

##### 1. Tên lệnh & Cú pháp chuẩn
```latex
\TrigTikzDrawModel{<mod-id>}[width=..., show-annotations=true|false, show-target=true|false]
```
*(Ghi chú: Lệnh có bí danh tương đương là `\TrigDrawModel`)*.

##### 2. Bảng tham số & Khóa tùy chọn
| Tham số / Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa & Quy tắc định dạng |
| :--- | :--- | :--- | :--- |
| `{<mod-id>}` | Tham số bắt buộc | *(Bắt buộc)* | Định danh đối tượng mô hình thực tế đã khởi tạo qua `\TrigModel`. |
| `width` | `kích thước` | `7cm` | Kích thước hiển thị tổng thể của mô hình. |
| `show-annotations` | `boolean` | `true` | Hiển thị các kích thước đo đạc, góc nâng và nhãn đại lượng thực tế. |
| `show-target` | `boolean` | `true` | Với mô hình bánh xe Ferris, vẽ đường thẳng nét đứt biểu diễn độ cao mục tiêu cần xét. |
| `theme` | `chuỗi` | *(Mặc định)* | Áp dụng chủ đề màu sắc. |
| `context` | `chuỗi` | `auto` | Tự động bọc `tikzpicture` hoặc nhúng `inline`. |

##### 3. Cơ chế hoạt động & Quy tắc kết xuất
Dựa trên trường `model_type` đã lưu, lệnh tự động chọn bức tranh trực quan phù hợp:
1. **Mô hình Vòng quay Ferris (`ferris-wheel`):**
   Dựng hình bánh xe tròn với các nan hoa đối xứng, trục tâm quay ở độ cao $d$ so với mặt đất, cabin tại vị trí ban đầu và đường nét đứt biểu diễn mức độ cao mục tiêu cần tính thời gian.
2. **Mô hình Đo chiều cao tháp (`tower-height`):**
   Dựng hình ngọn tháp đứng thẳng vuông góc mặt đất, hai điểm quan sát cách nhau khoảng cách $d$, hai tia ngắm tạo góc nâng $\alpha$ và $\beta$ lên đỉnh tháp, kèm các kích thước đo đạc rõ ràng.

##### 4. Trạng thái và Dữ liệu Payload
- Truy xuất các trường thông số: `radius`, `center_height`, `target_height`, `base_dist`, `angle1_deg`, `angle2_deg` từ đối tượng `<mod-id>`.

##### 5. Các bẫy thường gặp & Xử lý lỗi
- Đối tượng phải thuộc loại `model` do `\TrigModel` sinh ra.

##### 6. Mã nguồn MWE hoàn chỉnh chạy được
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\subsection*{Trực quan hóa Mô hình Bài toán Thực tế}
% 1. Mô hình vòng quay Ferris
\TrigModel{vongQuay}[
  type          = ferris-wheel,
  radius        = 25,
  center-height = 28,
  period        = 120,
  start-pos     = bottom,
  target-height = 40.5
]

\noindent Sơ đồ hình học bài toán Vòng quay Ferris:
\par\noindent\TrigTikzDrawModel{vongQuay}[width=6.5cm, show-target=true]

\bigskip
% 2. Mô hình đo chiều cao tháp
\TrigModel{thapVienThong}[
  type      = tower-height,
  base-dist = 50,
  angle1    = 30deg,
  angle2    = 45deg,
  eye-height= 0
]

\noindent Sơ đồ đo chiều cao tháp từ hai góc nâng:
\par\noindent\TrigTikzDrawModel{thapVienThong}[width=7cm, show-annotations=true]

\end{document}
```

---

#### 2.4 \TrigTikzExportCoords
<a id="cmd-trigtikzexportcoords"></a>

##### 1. Tên lệnh & Cú pháp chuẩn
```latex
\TrigTikzExportCoords{<id>}[prefix=..., radius=..., width=...]
```

##### 2. Bảng tham số & Khóa tùy chọn
| Tham số / Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa & Quy tắc định dạng |
| :--- | :--- | :--- | :--- |
| `{<id>}` | Tham số bắt buộc | *(Bắt buộc)* | Đối tượng cần xuất tọa độ: tam giác (`triangle`), phương trình/họ nghiệm (`equation`/`roots`), hoặc góc (`angle`). |
| `prefix` | `chuỗi` | `ft` | Tiền tố đặt trước tên các điểm tọa độ TikZ sinh ra (ví dụ `prefix=t` cho ra tọa độ `tA`, `tB`, `tC`). |
| `radius` | `kích thước` | `2.5cm` | Bán kính quy chiếu khi xuất tọa độ điểm trên đường tròn lượng giác. |
| `width` | `kích thước` | `6cm` | Chiều rộng cạnh đáy quy chiếu khi xuất tọa độ tam giác. |

##### 3. Cơ chế hoạt động & Quy tắc kết xuất
Lệnh này là một **công cụ cầu nối cực mạnh** giữa cơ sở dữ liệu số học của `fasttrig` và sức mạnh đồ họa tự do của TikZ thuần. Thay vì vẽ trực tiếp ra hình, lệnh tạo các điểm mút chuẩn `\coordinate (<prefix><TênĐiểm>) at (x, y);` nằm ngay trong môi trường `tikzpicture` hiện hành:
- **Đối với Tam giác (`triangle`):**
  Xuất 3 tọa độ đỉnh: `(<prefix>A)`, `(<prefix>B)`, `(<prefix>C)`.
- **Đối với Phương trình / Họ nghiệm (`equation`, `roots`):**
  Xuất danh sách tọa độ các điểm ngọn trên đường tròn: `(<prefix>P1)`, `(<prefix>P2)`, `(<prefix>P3)`, $\dots$
- **Đối với Cung góc (`angle`):**
  Xuất tọa độ điểm ngọn `(<prefix>P)`.

Sau khi gọi lệnh, người dùng có thể sử dụng các lệnh chuẩn của TikZ như `\draw`, `\fill`, `\node`, `\clip` để thỏa sức sáng tạo mà không bị bó hẹp trong bất kỳ khuôn mẫu định sẵn nào.

##### 4. Trạng thái và Dữ liệu Payload
- Đọc thuộc tính đối tượng và sinh các tọa độ tương ứng trong phiên bản TikZ hiện thời.

##### 5. Các bẫy thường gặp & Xử lý lỗi
- **Bắt buộc gọi bên trong môi trường `tikzpicture`:** Vì lệnh sinh ra các tọa độ `\coordinate`, bạn bắt buộc phải đặt lệnh này bên trong cặp thẻ `\begin{tikzpicture}...\end{tikzpicture}`.

##### 6. Mã nguồn MWE hoàn chỉnh chạy được
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\subsection*{Tùy biến Hình vẽ với Lệnh Xuất Tọa độ}

\TrigTriangle{tamGiacE}[b=8, c=5, A=60deg]
\TrigSolveEq{ptE}[expr={ cos(x) = 1/2 }, var=x]

\begin{figure}[h]
\centering
% 1. Vẽ tam giác với màu viền và nét đứt tùy biến
\begin{tikzpicture}
  % Xuất tọa độ đỉnh với tiền tố 't' -> tạo ra các điểm tA, tB, tC
  \TrigTikzExportCoords{tamGiacE}[prefix=t, width=5cm]
  
  % Tự do dùng TikZ thuần để vẽ tam giác theo ý muốn
  \draw[line width=1.5pt, ftBlue, fill=ftLightGray!30] (tA) -- (tB) -- (tC) -- cycle;
  \node[above, ftBlue] at (tA) {$A$};
  \node[below left] at (tB) {$B$};
  \node[below right] at (tC) {$C$};
\end{tikzpicture}
\qquad
% 2. Vẽ đường tròn và nối dây cung nghiệm bằng TikZ thuần
\begin{tikzpicture}
  \TrigTikzBaseCircle[radius=2cm]
  % Xuất tọa độ điểm ngọn nghiệm với tiền tố 'r' -> tạo ra rP1, rP2
  \TrigTikzExportCoords{ptE}[prefix=r, radius=2cm]
  
  % Nối dây cung giữa 2 điểm ngọn nghiệm
  \draw[dashed, red, thick] (rP1) -- (rP2);
  \fill[red] (rP1) circle (2pt) node[right] {$M_1$};
  \fill[red] (rP2) circle (2pt) node[right] {$M_2$};
\end{tikzpicture}
\caption{Hình vẽ tùy biến thủ công từ các tọa độ xuất tự động.}
\end{figure}

\end{document}
```

---

### 3. Kỹ thuật Kết hợp TikZ Thuần và Điểm Tọa độ Xuất

Bảng tổng kết cú pháp tên điểm được xuất tự động tương ứng với từng loại đối tượng:

| Loại đối tượng nguồn | Tên lệnh khởi tạo | Tọa độ TikZ sinh ra (với `prefix=p`) | Ý nghĩa hình học |
| :--- | :--- | :--- | :--- |
| Tam giác (`triangle`) | `\TrigTriangle` | `(pA)`, `(pB)`, `(pC)` | Tọa độ 3 đỉnh của tam giác chuẩn tỉ lệ. |
| Phương trình (`equation`) | `\TrigSolveEq`, `\TrigExcludeRoots` | `(pP1)`, `(pP2)`, `(pP3)`, $\dots$ | Tọa độ các điểm ngọn nghiệm trên đường tròn bán kính $R$. |
| Góc lượng giác (`angle`) | `\TrigAngle`, `\TrigFromValue` | `(pP)` | Tọa độ điểm ngọn của góc lượng giác $\alpha$. |

Nhờ cơ chế xuất tọa độ này, `fasttrig` vừa đảm bảo tính toán giải tích chuẩn xác tuyệt đối $100\%$, vừa giữ nguyên sự linh hoạt không giới hạn vốn có của gói đồ họa TikZ.

---
*(Xem tiếp [Tập 8: Xử lý Lỗi, 8 Bẫy Thường gặp & Sổ tay Tra cứu Toàn diện](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-08_2026-11-23_xu-ly-loi-bay-thuong-gap-va-tra-cuu-nhanh.md))*
