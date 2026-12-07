# fastTrig -- Sổ tay Hướng dẫn Người dùng (User Manual)
## Tập 5: Bảng biểu Lượng giác, Lời giải Từng bước SGK mới và Động cơ Khảo thí THPT 2025

---

### Thông tin Tài liệu
- **Gói phần mềm:** `fasttrig` (v3.0.0, phát hành 2026-11-23)
- **Tập tài liệu:** Tập 5 / 8 tập (`manual-05`)
- **Chủ đề trung tâm:** Bộ điều khiển bảng biểu (`fasttrig-table-driver.sty`) và Bộ động cơ khảo thí trắc nghiệm Đúng/Sai, Trả lời ngắn chuẩn Bộ Giáo dục & Đào tạo 2025 (`fasttrig-exam.sty`)
- **Tài liệu liên quan:** [README Master Portal](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/README.md) | [Tập 1: Khởi động Nhanh](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-01_2026-11-23_khoi-dong-nhanh-va-quy-tac-su-dung.md) | [Tập 2: Góc & Biến đổi](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-02_2026-11-23_goc-luong-giac-bien-doi-dang-thuc-va-truy-xuat.md) | [Tập 3: Tam giác & Hàm sóng](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-03_2026-11-23_tam-giac-ham-song-cuc-tri-va-mo-hinh-thuc-te.md) | [Tập 4: Phương trình & Họ nghiệm](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-04_2026-11-23_phuong-trinh-tham-so-bat-phuong-trinh-va-ho-nghiem.md)

---

### Mục lục Tập 5
1. [Giới thiệu Kiến trúc Kết xuất Bảng biểu và Khảo thí Sư phạm](#1-gioi-thieu-kien-truc-ket-xuat-bang-bieu-va-khao-thi-su-pham)
2. [Bộ điều khiển Bảng biểu và Lời giải Từng bước (Table Driver)](#2-bo-dieu-khien-bang-bieu-va-loi-giai-tung-buoc-table-driver)
   - 2.1 [\TrigPrintValueTable](#cmd-trigprintvaluetable) -- Bảng giá trị lượng giác các góc đặc biệt
   - 2.2 [\TrigPrintSignTable](#cmd-trigprintsigntable) -- Bảng xét dấu và bảng biến thiên hàm sóng
   - 2.3 [\TrigPrintTriangleReport](#cmd-trigprinttrianglereport) -- Báo cáo giải tích toàn diện các yếu tố tam giác
   - 2.4 [\TrigPrintSolutions](#cmd-trigprintsolutions) -- Kết xuất tập nghiệm dạng ngoặc vuông hoặc tập hợp
   - 2.5 [\TrigExplainEq](#cmd-trigexplaineq) -- Lời giải chi tiết phương trình, bất phương trình và tham số
   - 2.6 [\TrigPrintDomainRoots](#cmd-trigprintdomainroots) -- Liệt kê và tính tổng nghiệm rời rạc trên miền
   - 2.7 [\TrigExplainAngle](#cmd-trigexplainangle) -- Diễn giải cung góc, giá trị lượng giác và đẳng thức
   - 2.8 [\TrigExplainExtrema](#cmd-trigexplainextrema) -- Diễn giải cực trị hàm số và bài toán thực tế
3. [Bộ động cơ Khảo thí Đổi mới THPT 2025 (Exam Driver)](#3-bo-dong-co-khao-thi-doi-moi-thpt-2025-exam-driver)
   - 3.1 [\TrigBuildTrueFalse](#cmd-trigbuildtruefalse) -- Khởi tạo câu hỏi Đúng/Sai 4 ý phân hóa 4 cấp độ
   - 3.2 [\TrigPrintTrueFalseItems](#cmd-trigprinttruefalseitems) -- Xuất đề thi, đáp án và lời giải chi tiết
   - 3.3 [\TrigFormatShortAnswer](#cmd-trigformatshortanswer) -- Định dạng kết quả số chuẩn phiếu trắc nghiệm quang học
4. [Nguyên tắc An toàn Khảo thí & Tiêu chuẩn Sư phạm Đổi mới 2025](#4-nguyen-tac-an-toan-khao-thi--tieu-chuan-su-pham-doi-moi-2025)

---

### 1. Giới thiệu Kiến trúc Kết xuất Bảng biểu và Khảo thí Sư phạm

Trong công tác biên soạn tài liệu giảng dạy, giáo án chuyên đề và đề thi phân hóa môn Toán theo Chương trình Giáo dục Phổ thông mới, hai nhu cầu lớn nhất của giáo viên và tác giả sách là:
1. **Trình bày trực quan, tự động và chuẩn hóa:** Tự động tạo bảng giá trị góc đặc biệt, bảng biến thiên giải tích có mũi tên đồng biến/nghịch biến ($\nearrow, \searrow$), báo cáo nghiệm và lời giải mẫu từng bước theo đúng văn phong sách giáo khoa Việt Nam hiện hành.
2. **Khảo thí đổi mới theo cấu trúc định dạng đề thi THPT 2025 của Bộ GD&ĐT:**
   - **Phần II -- Câu hỏi trắc nghiệm Đúng/Sai:** Mỗi câu hỏi gồm 4 lệnh khẳng định $a), b), c), d)$ tương ứng với 4 cấp độ tư duy: **Nhận biết (NB)**, **Thông hiểu (TH)**, **Vận dụng (VD)** và **Vận dụng cao (VDC)**. Việc hoán vị Đúng/Sai giữa các đề thi phải được kiểm soát bằng mã số ngẫu nhiên (*seed*) tất định, không làm xáo trộn cấp độ nhận thức.
   - **Phần III -- Câu hỏi trắc nghiệm Trả lời ngắn:** Thí sinh điền kết quả vào 4 ô vuông trên phiếu trả lời trắc nghiệm quang học (OMR). Kết quả số phải tuân thủ nghiêm ngặt quy tắc: tối đa 4 ký tự (bao gồm cả dấu trừ và dấu phẩy/chấm thập phân), làm tròn bán phần ra xa số 0 (*round half away from zero*), triệt tiêu số âm zero ($-0 \to 0$) và loại bỏ số 0 vô nghĩa ở phần thập phân.

`fasttrig` v3.0.0 cung cấp trọn vẹn hai phân hệ chuyên biệt này thông qua `fasttrig-table-driver.sty` và `fasttrig-exam.sty`, được nạp tự động khi khai báo `\usepackage{fasttrig}`. Toàn bộ quá trình tính toán, lập luận và sinh mã LaTeX đều thực thi trực tiếp trong 1 lượt biên dịch duy nhất (*single-pass compilation*).

---

### 2. Bộ điều khiển Bảng biểu và Lời giải Từng bước (Table Driver)

```
                       fasttrig-table-driver.sty
                                  │
    ┌─────────────────────────────┼─────────────────────────────┐
    ▼                             ▼                             ▼
Bảng biểu cấu trúc           Trình bày nghiệm              Diễn giải sư phạm
- \TrigPrintValueTable       - \TrigPrintSolutions         - \TrigExplainEq
- \TrigPrintSignTable        - \TrigPrintDomainRoots       - \TrigExplainAngle
- \TrigPrintTriangleReport                                 - \TrigExplainExtrema
```

---

#### 2.1 \TrigPrintValueTable
<a id="cmd-trigprintvaluetable"></a>

##### 1. Tên lệnh & Cú pháp chuẩn
```latex
\TrigPrintValueTable[angles={...}, funcs={...}, show-deg=true|false, show-rad=true|false]
```

##### 2. Bảng tham số & Khóa tùy chọn
| Khóa tùy chọn | Kiểu dữ liệu | Mặc định | Ý nghĩa & Quy tắc định dạng |
| :--- | :--- | :--- | :--- |
| `angles` | `danh sách` | `0, pi/6, pi/4, pi/3, pi/2, 2*pi/3, 3*pi/4, 5*pi/6, pi` | Danh sách góc lượng giác cần lập bảng (nhận dạng theo cú pháp số nguyên, phân số hoặc bội số của `pi`). |
| `funcs` | `danh sách` | `sin, cos, tan, cot` | Danh sách các giá trị lượng giác cần xuất thành các dòng trong bảng. Thứ tự hiển thị tuân theo đúng thứ tự khai báo. |
| `show-deg` | `bool` | `true` | Bật (`true`) hoặc tắt (`false`) dòng hiển thị số đo theo đơn vị độ ($^\circ$). |
| `show-rad` | `bool` | `true` | Bật (`true`) hoặc tắt (`false`) dòng hiển thị số đo theo đơn vị radian. |

##### 3. Cơ chế hoạt động & Quy tắc kết xuất
- Lệnh tự động tính toán giá trị lượng giác chính xác dạng căn thức đại số (`Radical`) hoặc phân số số học (`RatPi`) cho từng góc.
- Với các điểm gián đoạn kỳ dị không xác định (chẳng hạn $\tan(\frac{\pi}{2})$ hoặc $\cot(0), \cot(\pi)$), hệ thống tự động điền ký hiệu song song chuẩn toán học `$||$`.
- Bảng được tạo trong môi trường `tabular` có đường kẻ đứng và ngang chuẩn mực, độ co giãn cân đối tự động theo số lượng góc cung cấp.

##### 4. Trạng thái và Dữ liệu Payload
- Lệnh này là lệnh kết xuất trực tiếp (*renderer command*), không ghi đối tượng vào bộ lưu trữ toàn cục. Các tính toán góc nội bộ được giải phóng ngay sau khi đóng nhóm `\group_end:`.

##### 5. Các bẫy thường gặp & Xử lý lỗi
- **Khai báo tên hàm không hợp lệ:** Nếu khai báo hàm ngoài 4 hàm chuẩn (`sin`, `cos`, `tan`, `cot`), lệnh sẽ bỏ qua dòng đó. Nếu truyền khóa lạ, hệ thống phát sinh lỗi `unknown-key`.
- **Tắt cả hai dòng số đo:** Nếu đặt đồng thời `show-deg=false` và `show-rad=false`, bảng sẽ chỉ hiển thị các dòng giá trị lượng giác mà không có dòng nhãn góc tương ứng.

##### 6. Mã nguồn MWE hoàn chỉnh chạy được
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\subsection*{Bảng Giá trị Lượng giác Các Góc Cơ bản}
% Bảng mặc định đầy đủ từ 0 đến pi
\TrigPrintValueTable

\subsection*{Bảng Tùy chỉnh Thu gọn trong Góc Phần tư Thứ Nhất}
% Chỉ lập bảng cho các hàm sin và tan, hiển thị số đo radian
\TrigPrintValueTable[
  angles   = { 0, pi/6, pi/4, pi/3, pi/2 },
  funcs    = { sin, tan },
  show-deg = false,
  show-rad = true
]

\end{document}
```

---

#### 2.2 \TrigPrintSignTable
<a id="cmd-trigprintsigntable"></a>

##### 1. Tên lệnh & Cú pháp chuẩn
```latex
\TrigPrintSignTable{<wave-id>}[range={a, b}, show-extrema=true|false, show-asymptotes=true|false]
```

##### 2. Bảng tham số & Khóa tùy chọn
| Tham số / Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa & Quy tắc định dạng |
| :--- | :--- | :--- | :--- |
| `{<wave-id>}` | Tham số bắt buộc | *(Bắt buộc)* | Định danh của đối tượng hàm sóng đã khởi tạo trước đó qua `\TrigWave`. |
| `range` | `danh sách` | `0, 2*pi` | Khoảng khảo sát biến thiên $[a, b]$. Cả $a$ và $b$ đều hỗ trợ biểu thức góc chứa `pi`. |
| `show-extrema` | `bool` | `true` | Tự động dò tìm và chèn tất cả các điểm cực trị (cực đại, cực tiểu) nằm trong đoạn $[a, b]$. |
| `show-asymptotes` | `bool` | `true` | Với hàm $\tan$ hoặc $\cot$, tự động phát hiện đường tiệm cận đứng và hiển thị `$||$`. Nếu tắt (`false`), hiển thị `$\infty$`. |

##### 3. Cơ chế hoạt động & Quy tắc kết xuất
- Lệnh quét biên độ, tần số góc, pha ban đầu và độ dời trục từ đối tượng `<wave-id>`.
- Thuật toán giải tích tự động tìm các điểm mốc quan trọng trên miền $[a, b]$, sắp xếp thứ tự tăng dần không trùng lặp, sau đó tính đạo hàm dấu tại các điểm giữa để chèn mũi tên tăng ($\nearrow$) hoặc giảm ($\searrow$).
- Bảng hiển thị 2 dòng: dòng $x$ và dòng giá trị $y$, tạo nên một bảng biến thiên giải tích hoàn chỉnh theo phong cách bảng số liệu SGK.

##### 4. Trạng thái và Dữ liệu Payload
- Truy xuất các thuộc tính: `func`, `A_fp`, `omega`, `phase_fp`, `shift` từ đối tượng `<wave-id>`. Báo lỗi `unknown-id` nếu đối tượng chưa được khởi tạo.

##### 5. Các bẫy thường gặp & Xử lý lỗi
- **Miền khảo sát quá rộng:** Nếu chọn `range={0, 100*pi}`, số lượng điểm cực trị sẽ rất lớn, khiến bảng tràn ra ngoài lề trang giấy. Khuyến nghị chọn miền khảo sát từ 1 đến 2 chu kỳ tuần hoàn ($[0; 2\pi]$ hoặc $[-\pi; \pi]$).

##### 6. Mã nguồn MWE hoàn chỉnh chạy được
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\subsection*{Bảng Biến thiên Hàm số Sóng}
% Khởi tạo hàm sóng dạng điều hòa
\TrigWave{songA}[expr={ 2*sin(x - pi/6) + 1 }]

\noindent Khảo sát biến thiên của hàm sóng trên đoạn $[0; 2\pi]$:
\TrigPrintSignTable{songA}[range={0, 2*pi}, show-extrema=true]

\subsection*{Bảng Biến thiên Hàm Tang có Tiệm cận đứng}
\TrigWave{tanA}[expr={ tan(x) }]

\noindent Khảo sát hàm số $\tan x$ trên đoạn $[-\pi; \pi]$:
\TrigPrintSignTable{tanA}[range={-pi, pi}, show-asymptotes=true]

\end{document}
```

---

#### 2.3 \TrigPrintTriangleReport
<a id="cmd-trigprinttrianglereport"></a>

##### 1. Tên lệnh & Cú pháp chuẩn
```latex
\TrigPrintTriangleReport{<tri-id>}[show-steps=true|false, show-table=true|false, fmt=exact|dec]
```

##### 2. Bảng tham số & Khóa tùy chọn
| Tham số / Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa & Quy tắc định dạng |
| :--- | :--- | :--- | :--- |
| `{<tri-id>}` | Tham số bắt buộc | *(Bắt buộc)* | Định danh đối tượng tam giác đã được giải thành công bằng `\TrigTriangle`. |
| `show-steps` | `bool` | `true` | In đoạn văn giải thích lý thuyết sư phạm: áp dụng định lý cosin, định lý sin và công thức diện tích. |
| `show-table` | `bool` | `true` | In bảng tổng hợp các thông số hình học: 3 cạnh $a, b, c$, diện tích $S$, bán kính ngoại tiếp $R$, nội tiếp $r$. |
| `fmt` | `string` | `exact` | Chế độ định dạng số: `exact` (căn thức đại số chính xác) hoặc `dec` (số thập phân làm tròn). |

##### 3. Cơ chế hoạt động & Quy tắc kết xuất
- Lệnh đọc các trường hình học đã được tính toán từ đối tượng `<tri-id>`.
- Nếu `show-steps=true`, lệnh tạo đoạn văn bản tiếng Việt mẫu mực:
  > **Giải tam giác triA:**
  > Áp dụng định lý côsin và định lý sin, ta thu được các yếu tố tam giác: $a = \dots, b = \dots, c = \dots$; diện tích $S = \dots$, bán kính ngoại tiếp $R = \dots$, nội tiếp $r = \dots$.
- Nếu `show-table=true`, lệnh xuất bảng tóm tắt 6 cột thẳng hàng chuẩn mực.

##### 4. Trạng thái và Dữ liệu Payload
- Truy xuất các trường: `a`, `b`, `c`, `S`, `R`, `r` (kèm hậu tố `_fp` nếu chọn `fmt=dec`).

##### 5. Các bẫy thường gặp & Xử lý lỗi
- **Đối tượng không phải tam giác hợp lệ:** Nếu truyền một đối tượng không tồn tại, lệnh báo lỗi `unknown-id`.
- **Trường hợp tam giác suy biến:** Cần đảm bảo `\TrigTriangle` đã giải thành công trước khi gọi báo cáo.

##### 6. Mã nguồn MWE hoàn chỉnh chạy được
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\subsection*{Báo cáo Kết quả Giải Tam giác Chuẩn SGK}
% Khởi tạo tam giác với 2 cạnh và góc kẹp giữa
\TrigTriangle{tamGiacABC}[b=5, c=8, A=60deg]

% Báo cáo đầy đủ cả lời giải và bảng số liệu chính xác
\TrigPrintTriangleReport{tamGiacABC}[show-steps=true, show-table=true, fmt=exact]

\bigskip
\noindent Bảng tổng hợp số liệu dưới dạng số thập phân:
\TrigPrintTriangleReport{tamGiacABC}[show-steps=false, show-table=true, fmt=dec]

\end{document}
```

---

#### 2.4 \TrigPrintSolutions
<a id="cmd-trigprintsolutions"></a>

##### 1. Tên lệnh & Cú pháp chuẩn
```latex
\TrigPrintSolutions{<sol-id>}[style=cases|set, k-symbol=k]
```

##### 2. Bảng tham số & Khóa tùy chọn
| Tham số / Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa & Quy tắc định dạng |
| :--- | :--- | :--- | :--- |
| `{<sol-id>}` | Tham số bắt buộc | *(Bắt buộc)* | Định danh đối tượng phương trình lượng giác (`\TrigSolveEq`, `\TrigExcludeRoots`, `\TrigCombineRoots`). |
| `style` | `string` | `cases` | Kiểu hiển thị toán học: `cases` (ngoặc vuông gom các họ nghiệm) hoặc `set` (tập hợp nghiệm $S = \{ \dots \mid k \in \mathbb{Z} \}$). |
| `k-symbol` | `string` | *(Lấy từ đối tượng)* | Ký hiệu số nguyên tuần hoàn (ví dụ: $k, n, m$). Mặc định kế thừa ký hiệu đã khai báo khi giải. |

##### 3. Cơ chế hoạt động & Quy tắc kết xuất
- Nếu phương trình vô nghiệm (`status = no-solution` hoặc `family_count = 0`), lệnh tự động xuất công thức toán $S = \emptyset$.
- Nếu phương trình có 1 họ nghiệm duy nhất và chọn `style=cases`, lệnh xuất dạng đơn giản không cần ngoặc vuông: $x = \alpha + k 2\pi \quad (k \in \mathbb{Z})$.
- Nếu phương trình có từ 2 họ nghiệm trở lên và chọn `style=cases`, lệnh dựng cấu trúc ngoặc vuông canh lề dấu bằng tự động qua môi trường `aligned`:
  $$\left[\begin{aligned} x &= \alpha_1 + k\frac{2\pi}{n_1} \\ x &= \alpha_2 + k\frac{2\pi}{n_2} \end{aligned}\right. \quad (k \in \mathbb{Z})$$
- Nếu chọn `style=set`, các họ nghiệm được phân tách bởi dấu phẩy và đặt trang trọng trong cặp ngoặc nhọn co giãn $\left\{ \dots \;\middle|\; k \in \mathbb{Z} \right\}$.

##### 4. Trạng thái và Dữ liệu Payload
- Truy xuất các trường: `status`, `var`, `k_symbol`, `family_count`, `family.1`, `family.2`, $\dots$

##### 5. Các bẫy thường gặp & Xử lý lỗi
- **Dùng trong môi trường hiển thị toán:** Bản thân `\TrigPrintSolutions` đã bọc sẵn cặp dấu đô la `$...$`. Do đó, người dùng có thể đặt lệnh trực tiếp trong đoạn văn bản thông thường hoặc trong khối căn giữa `\[ \TrigPrintSolutions{...} \]` một cách tự nhiên.

##### 6. Mã nguồn MWE hoàn chỉnh chạy được
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\subsection*{Trình bày Họ Nghiệm Phương trình Lượng giác}
% 1. Phương trình có 2 họ nghiệm
\TrigSolveEq{ptA}[expr={ sin(2*x) = 1/2 }, var=x, k-symbol=k]

\noindent Dạng ngoặc vuông chuẩn sách giáo khoa:
\par\noindent\TrigPrintSolutions{ptA}[style=cases]

\bigskip
\noindent Dạng tập hợp nghiệm toán học:
\par\noindent\TrigPrintSolutions{ptA}[style=set, k-symbol=n]

% 2. Phương trình vô nghiệm
\TrigSolveEq{ptVoNghiem}[expr={ cos(x) = 3 }, var=x]

\bigskip
\noindent Phương trình vô nghiệm:
\par\noindent Kết luận nghiệm: \TrigPrintSolutions{ptVoNghiem}

\end{document}
```

---

#### 2.5 \TrigExplainEq
<a id="cmd-trigexplaineq"></a>

##### 1. Tên lệnh & Cú pháp chuẩn
```latex
\TrigExplainEq{<id>}[domain=<dom-id>, style=textbook|compact, show-excluded=true|false]
```

##### 2. Bảng tham số & Khóa tùy chọn
| Tham số / Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa & Quy tắc định dạng |
| :--- | :--- | :--- | :--- |
| `{<id>}` | Tham số bắt buộc | *(Bắt buộc)* | Định danh đối tượng phương trình (`equation`), nghiệm sau loại (`roots`), tham số (`param-eq`) hoặc bất phương trình (`inequality`). |
| `domain` | `string` | *(Rỗng)* | Định danh đối tượng lọc nghiệm trên miền đã tạo qua `\TrigFilterDomain`. |
| `style` | `string` | `textbook` | Phong cách lời giải: `textbook` (lời dẫn văn bản chi tiết chuẩn SGK) hoặc `compact` (ngắn gọn). |
| `show-excluded` | `bool` | `true` | Hiển thị chi tiết số lượng và tọa độ các điểm ngọn bị loại trừ bởi điều kiện xác định. |

##### 3. Cơ chế hoạt động & Quy tắc kết xuất
Lệnh tự động nhận diện bản chất bài toán qua trường `kind` của đối tượng:
1. **Đối với bài toán chứa tham số (`param-eq`):**
   Xuất kết luận biện luận: *Tập giá trị tham số $m$ thỏa mãn là $\dots$ (có $\dots$ giá trị nguyên).*
2. **Đối với bất phương trình lượng giác (`inequality`):**
   Xuất cung nghiệm cơ sở trên vòng tròn đầu tiên: *Cung nghiệm trên $[0; 2\pi)$ là $\dots$; nghiệm tổng quát: $\dots$*
3. **Đối với phương trình có điều kiện loại nghiệm (`roots`):**
   - Nếu `show-excluded=true` và có điểm bị loại: *Điều kiện loại bỏ các điểm ngọn: $\dots$*
   - Xuất họ nghiệm qua `\TrigPrintSolutions`.
   - Nếu có truyền khóa `domain=<dom-id>`: Bổ sung câu kết luận: *Trên miền $\dots$ có $\dots$ nghiệm: $\dots$*

##### 4. Trạng thái và Dữ liệu Payload
- Truy xuất linh hoạt các thuộc tính phụ thuộc vào loại đối tượng: `kind`, `m_set_tex`, `integer_count`, `arcs_principal`, `general_solution`, `excluded_count`, `excluded_angles`.

##### 5. Các bẫy thường gặp & Xử lý lỗi
- **Khóa `domain` trỏ vào đối tượng không hợp lệ:** Nếu `<dom-id>` không tồn tại trong bộ nhớ, hệ thống sẽ báo lỗi chẩn đoán `unknown-id`.

##### 6. Mã nguồn MWE hoàn chỉnh chạy được
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\subsection*{Lời giải Chi tiết Phương trình Lượng giác có Điều kiện}
% Giải phương trình cos(3x) = 0 và loại bỏ điều kiện cos(x) = 0
\TrigSolveEq{ptGoc}[expr={ cos(3*x) = 0 }, var=x]
\TrigExcludeRoots{ptGoc}[exclude={ cos(x) = 0 }, into=nghiemThoaMan]
\TrigFilterDomain{nghiemThoaMan}[interval={[0, 2*pi]}, into=nghiemDoan]

% Kết xuất lời giải mẫu sư phạm
\TrigExplainEq{nghiemThoaMan}[domain=nghiemDoan, style=textbook, show-excluded=true]

\subsection*{Biện luận Tham số Lượng giác}
\TrigParamEq{ptThamSo}[expr={ 3*sin(x) + 4*cos(x) = m }, param=m, cond={has-solution}]
\TrigExplainEq{ptThamSo}[style=textbook]

\end{document}
```

---

#### 2.6 \TrigPrintDomainRoots
<a id="cmd-trigprintdomainroots"></a>

##### 1. Tên lệnh & Cú pháp chuẩn
```latex
\TrigPrintDomainRoots{<dom-id>}[show-k-ineq=true|false, show-sum=true|false, sep=semicolon|comma]
```

##### 2. Bảng tham số & Khóa tùy chọn
| Tham số / Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa & Quy tắc định dạng |
| :--- | :--- | :--- | :--- |
| `{<dom-id>}` | Tham số bắt buộc | *(Bắt buộc)* | Định danh đối tượng miền nghiệm đã xử lý qua `\TrigFilterDomain`. |
| `show-k-ineq` | `bool` | `true` | Hiển thị lời dẫn giải bất phương trình kẹp nghiệm đối với số nguyên $k \in \mathbb{Z}$. |
| `show-sum` | `bool` | `true` | Tự động tính và hiển thị tổng giá trị tất cả các nghiệm tìm được trên miền. |
| `sep` | `string` | `semicolon` | Dấu phân tách giữa các nghiệm: `semicolon` (chấm phẩy `;`) hoặc `comma` (dấu phẩy `,`). |

##### 3. Cơ chế hoạt động & Quy tắc kết xuất
- Lệnh trích xuất danh sách các nghiệm cụ thể nằm trong khoảng/đoạn $[a, b]$.
- Khi `sep=comma`, toàn bộ dấu chấm phẩy trong danh sách nghiệm tự động được chuyển thành dấu phẩy.
- Định dạng xuất văn bản chuẩn mực:
  > Giải bất phương trình tham số nguyên $k \in \mathbb{Z}$ trên $[a, b]$, thu được $N$ nghiệm: $x_1; x_2; \dots; x_N$. Tổng các nghiệm bằng $\Sigma$.

##### 4. Trạng thái và Dữ liệu Payload
- Truy xuất các trường: `interval`, `count`, `roots`, `sum` từ đối tượng `<dom-id>`.

##### 5. Các bẫy thường gặp & Xử lý lỗi
- **Dấu phân tách thập phân:** Nếu trong danh sách nghiệm có các phân số có dấu phẩy, dùng `sep=semicolon` (mặc định) sẽ giúp học sinh phân biệt rõ ràng giữa các nghiệm độc lập.

##### 6. Mã nguồn MWE hoàn chỉnh chạy được
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\subsection*{Liệt kê và Tính Tổng Nghiệm trên Miền}
\TrigSolveEq{ptB}[expr={ sin(2*x) = 0 }, var=x]
\TrigFilterDomain{ptB}[interval={[0, 2*pi]}, into=mienNghiem]

\noindent Định dạng đầy đủ (gồm lời dẫn bất phương trình và tổng nghiệm):
\par\noindent\TrigPrintDomainRoots{mienNghiem}[show-k-ineq=true, show-sum=true, sep=semicolon]

\bigskip
\noindent Định dạng ngắn gọn phân tách bằng dấu phẩy:
\par\noindent\TrigPrintDomainRoots{mienNghiem}[show-k-ineq=false, show-sum=false, sep=comma]

\end{document}
```

---

#### 2.7 \TrigExplainAngle
<a id="cmd-trigexplainangle"></a>

##### 1. Tên lệnh & Cú pháp chuẩn
```latex
\TrigExplainAngle{<id>}[style=textbook|compact]
```

##### 2. Bảng tham số & Khóa tùy chọn
| Tham số / Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa & Quy tắc định dạng |
| :--- | :--- | :--- | :--- |
| `{<id>}` | Tham số bắt buộc | *(Bắt buộc)* | Định danh đối tượng góc lượng giác (`\TrigAngle`), tính từ giá trị cho trước (`\TrigFromValue`), rút gọn biểu thức (`\TrigReduce`) hoặc kiểm chứng đẳng thức (`\TrigVerify`). |
| `style` | `string` | `textbook` | Phong cách diễn giải (`textbook` hoặc `compact`). |

##### 3. Cơ chế hoạt động & Quy tắc kết xuất
Dựa vào loại đối tượng (`kind`), lệnh tự động sản sinh lời giải chuyên sâu:
- **Loại `angle`:** Nêu rõ số đo radian, độ, góc chính thu gọn trên $[0; 2\pi)$, xác định góc phần tư và liệt kê đầy đủ 4 giá trị lượng giác $\sin, \cos, \tan, \cot$.
- **Loại `from-value`:** Trình bày các bước suy luận: từ giá trị đã cho và góc phần tư, áp dụng hằng đẳng thức $\sin^2\alpha + \cos^2\alpha = 1$, xét dấu đại số rồi suy ra 3 giá trị lượng giác còn lại.
- **Loại `reduce`:** Nêu công thức liên quan (hơn kém $\pi$, bù nhau, phụ nhau) và kết quả biểu thức rút gọn.
- **Loại `verify`:** Kết luận đẳng thức là **đúng** với mọi giá trị hợp lệ, hoặc **sai** kèm theo tọa độ góc phản ví dụ cụ thể (*counterexample*).

##### 4. Trạng thái và Dữ liệu Payload
- Truy xuất các trường: `kind`, `rad`, `deg`, `principal`, `quadrant`, `sin`, `cos`, `tan`, `cot`, `given_func`, `given_val`, `result`, `holds`, `counterexample`.

##### 5. Các bẫy thường gặp & Xử lý lỗi
- Không truyền đối tượng sai kiểu (như truyền đối tượng tam giác hoặc hàm sóng).

##### 6. Mã nguồn MWE hoàn chỉnh chạy được
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\subsection*{Diễn giải Góc và Đẳng thức Lượng giác}
% 1. Góc tổng quát lớn hơn 2pi
\TrigAngle{gocLon}[angle={25*pi/6}]
\TrigExplainAngle{gocLon}

\bigskip
% 2. Tính giá trị lượng giác từ 1 giá trị đã biết
\TrigFromValue{choTruoc}[given={sin=3/5}, quadrant=2]
\TrigExplainAngle{choTruoc}

\bigskip
% 3. Kiểm chứng đẳng thức
\TrigVerify{kiemChung}[lhs={ sin(2*x) }, rhs={ 2*sin(x)*cos(x) }, var=x]
\TrigExplainAngle{kiemChung}

\end{document}
```

---

#### 2.8 \TrigExplainExtrema
<a id="cmd-trigexplainextrema"></a>

##### 1. Tên lệnh & Cú pháp chuẩn
```latex
\TrigExplainExtrema{<id>}[style=textbook|compact]
```

##### 2. Bảng tham số & Khóa tùy chọn
| Tham số / Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa & Quy tắc định dạng |
| :--- | :--- | :--- | :--- |
| `{<id>}` | Tham số bắt buộc | *(Bắt buộc)* | Định danh đối tượng cực trị hàm số (`\TrigExtrema`) hoặc mô hình thực tế (`\TrigModel`). |
| `style` | `string` | `textbook` | Phong cách diễn giải (`textbook` hoặc `compact`). |

##### 3. Cơ chế hoạt động & Quy tắc kết xuất
- **Đối với bài toán Cực trị Hàm số (`extrema`):**
  Xuất câu kết luận chuẩn xác:
  > **Tìm GTLN--GTNN:** Giá trị lớn nhất $\max = \dots$ (đạt tại $x = \dots$), giá trị nhỏ nhất $\min = \dots$ (đạt tại $x = \dots$).
- **Đối với Mô hình Bánh xe Ferris (`model_type = ferris-wheel`):**
  Xuất phân tích dao động điều hòa: biên độ bán kính $A$, độ cao trục tâm quay $d$, chu kỳ quay $T$, độ cao cực đại, cực tiểu và thời điểm đầu tiên cabin đạt đến độ cao mục tiêu.
- **Đối với Mô hình Đo chiều cao tháp (`model_type = tower-height`):**
  Xuất công thức lượng giác thực nghiệm: $h = \frac{d}{\cot\alpha - \cot\beta}$ cùng kết quả số học chính xác.

##### 4. Trạng thái và Dữ liệu Payload
- Truy xuất các trường: `kind`, `max`, `max_at`, `min`, `min_at`, `model_type`, `amplitude`, `center_height`, `period`, `max_height`, `min_height`, `first_time`, `alpha_deg`, `beta_deg`, `distance`, `height`.

##### 5. Các bẫy thường gặp & Xử lý lỗi
- Đối tượng phải là kết quả của `\TrigExtrema` hoặc `\TrigModel`.

##### 6. Mã nguồn MWE hoàn chỉnh chạy được
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\subsection*{Lời giải Bài toán Cực trị và Mô hình Thực tế}
% 1. Cực trị hàm số lượng giác bậc nhất đối với sin và cos
\TrigExtrema{cucTriA}[expr={ 3*sin(x) - 4*cos(x) + 2 }]
\TrigExplainExtrema{cucTriA}

\bigskip
% 2. Bài toán đo chiều cao tháp viễn thông
\TrigModel{doThap}[
  type      = tower-height,
  base-dist = 50,
  angle1    = 30deg,
  angle2    = 45deg,
  eye-height= 0
]
\TrigExplainExtrema{doThap}

\end{document}
```

---

### 3. Bộ động cơ Khảo thí Đổi mới THPT 2025 (Exam Driver)

```
                            fasttrig-exam.sty
                                    │
    ┌───────────────────────────────┴───────────────────────────────┐
    ▼                                                               ▼
Phần II: Trắc nghiệm Đúng / Sai                      Phần III: Trả lời Ngắn
- \TrigBuildTrueFalse (Sinh 4 ý NB, TH, VD, VDC)     - \TrigFormatShortAnswer
- \TrigPrintTrueFalseItems (Xuất đề, đáp án, giải)     (OMR sheet $\le 4$ ký tự)
```

---

#### 3.1 \TrigBuildTrueFalse
<a id="cmd-trigbuildtruefalse"></a>

##### 1. Tên lệnh & Cú pháp chuẩn
```latex
\TrigBuildTrueFalse{<src-id>}[domain=<dom-id>, seed=0, into=<tf-id>]
```

##### 2. Bảng tham số & Khóa tùy chọn
| Tham số / Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa & Quy tắc định dạng |
| :--- | :--- | :--- | :--- |
| `{<src-id>}` | Tham số bắt buộc | *(Bắt buộc)* | Đối tượng toán học nguồn: phương trình (`equation`), họ nghiệm (`roots`), cực trị (`extrema`) hoặc tam giác (`triangle`). |
| `domain` | `string` | *(Tùy chọn)* | Đối tượng nghiệm trên miền đã lọc qua `\TrigFilterDomain` (dành cho nguồn nghiệm). |
| `seed` | `int` | `0` | Mã số ngẫu nhiên nguyên dương dùng để điều khiển hoán vị Đúng/Sai của 4 ý lệnh. |
| `into` | `string` | *(Bắt buộc)* | Tên định danh đối tượng câu hỏi trắc nghiệm Đúng/Sai mới sẽ được tạo trong bộ nhớ. |

##### 3. Cơ chế hoạt động & Quy tắc kết xuất
- Khóa `into` là **bắt buộc**, nếu thiếu hệ thống sẽ lập tức dừng và báo lỗi `missing-required-key`.
- Lệnh tự động thiết lập chính xác 4 ý hỏi ứng với 4 cấp độ tư duy theo ma trận đề thi THPT 2025:
  - Ý 1 (Mục $a$): Cấp độ **Nhận biết (NB)** -- Kiểm tra số lượng điểm ngọn, độ dài cạnh hoặc GTLN.
  - Ý 2 (Mục $b$): Cấp độ **Thông hiểu (TH)** -- Kiểm tra số họ nghiệm, diện tích tam giác hoặc GTNN.
  - Ý 3 (Mục $c$): Cấp độ **Vận dụng (VD)** -- Số nghiệm trên miền cụ thể, bán kính ngoại tiếp $R$.
  - Ý 4 (Mục $d$): Cấp độ **Vận dụng cao (VDC)** -- Tổng tất cả các nghiệm trên miền, bán kính nội tiếp $r$.
- **Thuật toán Hoán vị Quyết định Luận (Deterministic Seed Algorithm):**
  Tính chẵn lẻ của từng ý được xác định bởi công thức:
  $$\text{pick} = ((\text{seed} + \text{index} - 1) \bmod 2) + 1$$
  - Nếu $\text{pick} = 1$: Ý hỏi được gán câu khẳng định **ĐÚNG** kèm lời giải thích hợp thức.
  - Nếu $\text{pick} = 2$: Ý hỏi được thay thế bằng một phương án gây nhiễu rất hợp lý (**SAI**) kèm lời bác bỏ chi tiết.
  - Hai lần biên dịch với cùng một giá trị `seed` đảm bảo cho ra kết quả trắc nghiệm giống nhau 100% (*bảo toàn tính tất định*). Thay đổi `seed` (ví dụ `seed=1`, `seed=2`) sẽ hoán vị các ý đúng sai để tạo các mã đề thi khác nhau.

##### 4. Trạng thái và Dữ liệu Payload
Khởi tạo đối tượng mới kiểu `true-false` gồm các trường:
- `source_id`, `domain_id`, `seed`, `item_count` (giá trị cố định là 4).
- `item.1.level` (`NB`), `item.1.template`, `item.1.answer` (`true` hoặc `false`), `item.1.explanation`.
- `item.2.level` (`TH`), `item.2.template`, `item.2.answer`, `item.2.explanation`.
- `item.3.level` (`VD`), `item.3.template`, `item.3.answer`, `item.3.explanation`.
- `item.4.level` (`VDC`), `item.4.template`, `item.4.answer`, `item.4.explanation`.

##### 5. Các bẫy thường gặp & Xử lý lỗi
- Quên khai báo `into`: Gây lỗi `missing-required-key`.
- Đối tượng nguồn `<src-id>` chưa tồn tại: Báo lỗi `unknown-id`.

##### 6. Mã nguồn MWE hoàn chỉnh chạy được
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\subsection*{Khởi tạo Câu hỏi Trắc nghiệm Đúng/Sai từ Phương trình}
% Giải phương trình cos(3x) = 0 và loại nghiệm cos(x) = 0
\TrigSolveEq{ptMau}[expr={ cos(3*x) = 0 }, var=x]
\TrigExcludeRoots{ptMau}[exclude={ cos(x) = 0 }, into=nghiemGiao]
\TrigFilterDomain{nghiemGiao}[interval={[0, 2*pi]}, into=nghiemDoanMau]

% Khởi tạo bộ câu hỏi trắc nghiệm Đúng/Sai với seed = 0
\TrigBuildTrueFalse{nghiemGiao}[
  domain = nghiemDoanMau,
  seed   = 0,
  into   = cauHoiTF
]

\noindent Đã khởi tạo thành công đối tượng câu hỏi trắc nghiệm \texttt{cauHoiTF} gồm 
\TrigVal{cauHoiTF.item_count} ý phân hóa.

\end{document}
```

---

#### 3.2 \TrigPrintTrueFalseItems
<a id="cmd-trigprinttruefalseitems"></a>

##### 1. Tên lệnh & Cú pháp chuẩn
```latex
\TrigPrintTrueFalseItems{<tf-id>}[mode=student|key|solution, layout=1col|2col, show-levels=true|false]
```

##### 2. Bảng tham số & Khóa tùy chọn
| Tham số / Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa & Quy tắc định dạng |
| :--- | :--- | :--- | :--- |
| `{<tf-id>}` | Tham số bắt buộc | *(Bắt buộc)* | Định danh đối tượng câu hỏi Đúng/Sai đã tạo qua `\TrigBuildTrueFalse`. |
| `mode` | `string` | `student` | Chế độ kết xuất: `student` (dành cho đề thi phát cho học sinh), `key` (bảng đáp án giáo viên), `solution` (lời giải chi tiết ôn tập). |
| `layout` | `string` | `1col` | Bố cục trang in: `1col` (mỗi ý 1 đoạn độc lập) hoặc `2col` (dàn đều 2 cột trên 1 dòng qua bảng `tabular`). |
| `show-levels` | `bool` | `false` | Hiển thị nhãn cấp độ nhận thức `[NB]`, `[TH]`, `[VD]`, `[VDC]`. **Lưu ý an toàn:** Nhãn này tự động bị vô hiệu hóa trong chế độ `mode=student` để bảo mật tuyệt đối đề thi. |

##### 3. Cơ chế hoạt động & Quy tắc kết xuất
- **Chế độ `student` (Bảo mật tối cao):**
  Chỉ xuất các tiền tố **a)**, **b)**, **c)**, **d)** kèm nội dung mệnh đề. Hệ thống bảo mật lõi cam kết **không bao giờ để lộ** từ khóa Đúng/Sai, lời giải thích hay cấp độ nhận thức ra trang in, ngay cả khi người dùng vô tình bật `show-levels=true`.
- **Chế độ `key` (Bảng đáp án nhanh):**
  Xuất gọn gàng: **a)** Đúng (hoặc **a) [NB] Đúng** nếu bật `show-levels=true`).
- **Chế độ `solution` (Lời giải sư phạm chi tiết):**
  Xuất đầy đủ mệnh đề, khẳng định in đậm **(Đúng)** hoặc **(Sai)** và phần giải thích cặn kẽ nguyên nhân toán học đằng sau.

##### 4. Trạng thái và Dữ liệu Payload
- Truy xuất các trường dữ liệu `item.1.*` đến `item.4.*` từ đối tượng `<tf-id>`.

##### 5. Các bẫy thường gặp & Xử lý lỗi
- Bố cục 2 cột (`layout=2col`) nếu câu khẳng định quá dài có thể gây ngắt dòng hẹp. Khuyến nghị dùng `layout=1col` khi câu hỏi có chứa biểu thức toán học cồng kềnh.

##### 6. Mã nguồn MWE hoàn chỉnh chạy được
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

% Chuẩn bị dữ liệu câu hỏi
\TrigExtrema{hamSo}[expr={ 3*sin(x) + 4*cos(x) + 1 }]
\TrigBuildTrueFalse{hamSo}[seed=0, into=cauHoiExtrema]

\subsection*{1. Chế độ Đề thi (Dành cho Học sinh)}
\noindent\textbf{Câu 1.} Cho hàm số $y = 3\sin x + 4\cos x + 1$. Xét tính đúng/sai của các mệnh đề sau:
\TrigPrintTrueFalseItems{cauHoiExtrema}[mode=student, layout=1col]

\subsection*{2. Chế độ Đáp án Nhanh (Dành cho Giáo viên)}
\TrigPrintTrueFalseItems{cauHoiExtrema}[mode=key, show-levels=true]

\subsection*{3. Chế độ Lời giải Chi tiết (Ôn tập Chuyên đề)}
\TrigPrintTrueFalseItems{cauHoiExtrema}[mode=solution, show-levels=true]

\end{document}
```

---

#### 3.3 \TrigFormatShortAnswer
<a id="cmd-trigformatshortanswer"></a>

##### 1. Tên lệnh & Cú pháp chuẩn
```latex
\TrigFormatShortAnswer{<id>.<key>}[decimals=auto|0..3, decimal-mark=comma|dot, into=\macro]
```

##### 2. Bảng tham số & Khóa tùy chọn
| Tham số / Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa & Quy tắc định dạng |
| :--- | :--- | :--- | :--- |
| `{<id>.<key>}` | Tham số bắt buộc | *(Bắt buộc)* | Chuỗi truy xuất thuộc tính của đối tượng (ví dụ: `angA.sin_fp`, `tamGiac.a`, `mienNghiem.count`). |
| `decimals` | `string` | `auto` | Số chữ số phần thập phân: `auto` (nếu là số nguyên thì 0 chữ số; nếu là số thực làm tròn 2 chữ số và xóa các số 0 thừa ở đuôi), hoặc chỉ định số nguyên cụ thể `0`, `1`, `2`, `3`. |
| `decimal-mark` | `string` | `comma` | Dấu phân tách phần thập phân: `comma` (dấu phẩy `,` theo chuẩn SGK Việt Nam) hoặc `dot` (dấu chấm `.`). |
| `into` | `token` | *(Rỗng)* | Tên lệnh TeX nhận giá trị chuỗi (ví dụ: `into=\ketQua`). Nếu để trống, giá trị được in trực tiếp ra tài liệu. |

##### 3. Cơ chế hoạt động & Quy tắc kết xuất
1. **Ưu tiên giá trị số thực chính xác:** Hệ thống tự động kiểm tra nếu có trường `<key>_fp` sẽ ưu tiên sử dụng để thực hiện làm tròn số học độ chính xác cao.
2. **Quy tắc Làm tròn Số học:** Áp dụng nguyên tắc *Round half away from zero* (giá trị 0,5 làm tròn ra xa 0).
3. **Triệt tiêu Âm Zero:** Trường hợp làm tròn dẫn đến giá trị xấp xỉ 0 (chẳng hạn $-0{,}001 \to 0$), dấu trừ tự động bị triệt tiêu, trả về đúng ký tự `0`.
4. **Quy tắc Vàng Phiếu Trả lời Trắc nghiệm THPT 2025 (Giới hạn Cứng 4 Ký tự):**
   Theo quy định của Bộ Giáo dục & Đào tạo, phiếu trả lời trắc nghiệm Phần III gồm đúng 4 ô vuông để học sinh tô số (bao gồm cả dấu trừ và dấu phẩy).
   - Chuỗi hợp lệ ($\le 4$ ký tự): `4`, `1,25`, `-1,5`, `100`, `-12`.
   - Nếu chuỗi kết quả vượt quá 4 ký tự (ví dụ `-12,5` có 5 ký tự; `0,333` có 5 ký tự), hệ thống **lập tức chặn đứng và phát sinh lỗi chẩn đoán** `short-answer-overflow`, đồng thời giữ nguyên giá trị cũ của lệnh nhận để bảo vệ tính toàn vẹn dữ liệu đề thi.

##### 4. Trạng thái và Dữ liệu Payload
- Đọc giá trị trực tiếp từ kho lưu trữ toàn cục. Nếu có khai báo `into=\macro`, lệnh `\macro` sẽ lưu chuỗi ký tự đã định dạng. Chú ý: `\macro` phải là lệnh thông thường chưa được bảo vệ (`not protected macro`).

##### 5. Các bẫy thường gặp & Xử lý lỗi
- **Lỗi tràn ô phiếu thi (`short-answer-overflow`):** Cần điều chỉnh giảm số chữ số thập phân (`decimals=1` hoặc `decimals=0`) để tổng độ dài chuỗi không vượt quá 4 ký tự.
- **Khai báo sai cú pháp `<id>.<key>`:** Nếu thiếu dấu chấm phân cách hoặc thuộc tính không tồn tại, hệ thống báo lỗi `unknown-property`.

##### 6. Mã nguồn MWE hoàn chỉnh chạy được
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\subsection*{Định dạng Kết quả Trắc nghiệm Trả lời Ngắn Chuẩn THPT 2025}
% Khởi tạo góc và giải nghiệm
\TrigAngle{gocMau}[angle={pi/6}]
\TrigSolveEq{ptDem}[expr={ sin(x) = 1/2 }, var=x]
\TrigFilterDomain{ptDem}[interval={[0, 2*pi]}, into=mienDem]

\noindent\textbf{Câu 1.} Cho biết số nghiệm của phương trình trên đoạn $[0; 2\pi]$:
\par\noindent Đáp án điền phiếu: \textbf{\TrigFormatShortAnswer{mienDem.count}}

\bigskip
\noindent\textbf{Câu 2.} Giá trị $\sin\frac{\pi}{6}$ viết dưới dạng số thập phân:
\par\noindent Kết quả: \textbf{\TrigFormatShortAnswer{gocMau.sin_fp}[decimals=2, decimal-mark=comma]}

\bigskip
% Lưu trữ vào biến lệnh LaTeX để tái sử dụng
\TrigFormatShortAnswer{mienDem.count}[into=\dapAnCauMot]
\noindent Kiểm tra biến nhận: Biến \texttt{\string\dapAnCauMot} chứa chuỗi: \fbox{\dapAnCauMot}.

\end{document}
```

---

### 4. Nguyên tắc An toàn Khảo thí & Tiêu chuẩn Sư phạm Đổi mới 2025

| Tiêu chuẩn Đổi mới | Giải pháp Kỹ thuật trong `fasttrig` v3.0 | Lợi ích cho Tác giả & Giáo viên |
| :--- | :--- | :--- |
| **Bảo mật tuyệt đối đề thi học sinh** | Chế độ `mode=student` lọc bỏ hoàn toàn các trường `answer`, `explanation` và `level` ở cấp độ xử lý chuỗi trước khi kết xuất. | Loại trừ 100% rủi ro rò rỉ đáp án hoặc mức độ khó trong đề thi in cho học sinh. |
| **Trộn đề tất định theo hạt giống (`seed`)** | Thuật toán băm tất định modulo 2: `seed + index - 1` đảo mệnh đề Đúng/Sai mà không làm thay đổi bản chất cấp độ tư duy. | Dễ dàng sinh 4 đến 8 mã đề thi khác nhau cho cùng một bài toán gốc mà không cần viết lại mã nguồn LaTeX. |
| **Khớp chuẩn định dạng phiếu thi OMR** | Kiểm soát độ dài cứng: $\le 4$ ký tự, làm tròn nửa xa 0, triệt tiêu âm zero ($-0 \to 0$). Bắt lỗi tự động `short-answer-overflow`. | Đảm bảo kết quả in trên đáp án luôn vừa khít 4 ô tròn trên phiếu trả lời trắc nghiệm Bộ GD&ĐT. |
| **Chuẩn mực sư phạm văn phong SGK** | Tự động hóa các mẫu câu giải thích hình học và đại số chuẩn xác theo chương trình GDPT mới. | Tiết kiệm hơn 80% thời gian soạn giáo án chi tiết và đáp án bài tập tự luận/trắc nghiệm. |

---
*(Xem tiếp [Tập 6: Đồ họa TikZ -- Hệ Chủ đề Mỹ thuật, Bảng màu và Đường tròn Lượng giác](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-06_2026-11-23_do-hoa-tikz-theme-va-duong-tron-luong-giac.md))*
