# Tập 1 — Khởi động Nhanh & Quy tắc Sử dụng `fastset` (`v3.0.0`)

**Mục tiêu:** Giúp bạn cài đặt, chọn đúng mẫu Preamble, biên dịch thành công tài liệu đầu tiên trong $60$ giây và nắm vững **6 quy tắc vàng** để sử dụng `fastset v3.0.0` không bao giờ gặp lỗi.

---

## Mục lục Tập 1
1. [Giới thiệu nhanh `fastset v3.0.0`](#1-gioi-thieu)
2. [Chọn Engine & 3 Mẫu Preamble Copy–Paste](#2-preamble)
3. [Bài thực hành 60 giây đầu tiên](#3-thuc-hanh-60s)
4. [Sáu quy tắc vàng để dùng `fastset` không bao giờ lỗi](#4-sau-quy-tac-vang)

---

<a id="1-gioi-thieu"></a>
## 1. Giới thiệu nhanh `fastset v3.0.0`

`fastset` là gói LaTeX chuyên dụng cho **Tập hợp, Bất phương trình, Tham số $m$, Logic mệnh đề, Khảo thí THPT 2025+ và Đồ họa TikZ**, được xây dựng trên lõi thuần `expl3`:
- **Thuần TeX 100%:** Không cần bật `--shell-escape`, không cần cài Python hay Lua rời.
- **Đa engine đồng nhất:** Biên dịch sạch trên **`pdfLaTeX`**, **`XeLaTeX`** và **`LuaLaTeX`**.
- **Không tùy chọn Preamble:** Luôn nạp bằng `\usepackage{fastset}` (không truyền `[...]` vào `\usepackage`).
- **Số học chính xác:** Tính toán trên số nguyên lớn `BigInt`, phân số tối giản `Rat` và căn thức bậc hai `QuadRad` ($a + b\sqrt{r}$) nên không bao giờ bị sai số dấu phẩy động.

---

<a id="2-preamble"></a>
## 2. Chọn Engine & 3 Mẫu Preamble Copy–Paste

### Mẫu 1 — Dùng với `XeLaTeX` hoặc `LuaLaTeX` (Khuyên dùng cho tài liệu hiện đại)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage{fontspec}
\usepackage{amsmath,amssymb}
\usepackage{fastset}
```

### Mẫu 2 — Đa engine tự động (Chạy được trên cả `pdfLaTeX`, `XeLaTeX` và `LuaLaTeX`)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage{iftex}
\ifpdftex
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}
```

### Mẫu 3 — Preamble kèm Theme TikZ dùng chung cho cả tài liệu
```latex
\documentclass[12pt,a4paper]{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

% Tạo theme riêng kế thừa từ sgk-vietnam và kích hoạt toàn cục
\SetTikzThemeDefine{my-exam}[ parent = sgk-vietnam, primary = {blue!70!black} ]
\SetTikzThemeUse{my-exam}
```

---

<a id="3-thuc-hanh-60s"></a>
## 3. Bài thực hành 60 giây đầu tiên

Bài toán: Giải bất phương trình $\dfrac{x - 1}{x + 2} \ge 0$ (tập $A$), xét tập $B = [-2; 4)$, tìm giao $C = A \cap B$, đếm số phần tử nguyên của $C$ và vẽ chồng 3 trục số để đối chiếu trực quan.

```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

% 1. Giải BPT và khai báo tập hợp
\SetFromIneq{A}[ expr = { (x - 1)/(x + 2) >= 0 }, label = A ]
\SetReal{B}[ expr = { [-2; 4) }, label = B ]
\SetEval{C}[ expr = { A \cap B }, label = {A \cap B} ]

\begin{document}
\section*{Bài thực hành 60 giây với fastset}
\begin{itemize}
  \item Tập nghiệm $A = \SetPrint{A}$
  \item Tập $B = \SetPrint{B}$
  \item Giao $A \cap B = \SetPrint{C}$
  \item Độ dài của $C$: $\SetVal{C.length}$, số điểm nguyên: $\SetVal{C.integer_count}$
        (gồm các số nguyên: $\{\SetVal{C.integers}\}$).
\end{itemize}

\par\medskip\noindent
\SetTikzCompareLines{A, B, C}[ width = 10 ]
\end{document}
```

**Kết quả PDF dự kiến:**
- $A = (-\infty; -2) \cup [1; +\infty)$ (chú ý đầu mút $-2$ tự động mở vì là nghiệm mẫu!).
- $B = [-2; 4)$, suy ra $A \cap B = [1; 4)$.
- Độ dài của $C$: $3$, số điểm nguyên: $3$ (gồm `1, 2, 3`).
- Hình TikZ vẽ 3 trục số gióng thẳng hàng theo thang `rank` với đường gióng nét đứt qua $-2, 1, 4$.

---

<a id="4-sau-quy-tac-vang"></a>
## 4. Sáu quy tắc vàng để dùng `fastset` không bao giờ lỗi

### Quy tắc 1 — Cú pháp kép (*Dual-Entry*)
Mọi lệnh khởi tạo và tính toán trong `fastset` đều cho phép viết theo **một trong hai cách tương đương**:
```latex
\SetReal{A}[ expr = { [-2; 3) } ]         % Cách 1: ID đặt trong ngoặc nhọn (khuyên dùng)
\SetReal[ id = A, expr = { [-2; 3) } ]   % Cách 2: Khóa id= đặt trong ngoặc vuông
```
> [!WARNING]
> Không truyền đồng thời hai ID khác nhau (VD: `\SetReal{A}[ id = B, ... ]`), nếu không gói sẽ báo lỗi `conflicting-id`.

### Quy tắc 2 — Luôn bọc `$\SetPrint{A}$` trong Math Mode
Kết quả hiển thị của `\SetPrint{A}` thường chứa các ký hiệu toán học như `\infty`, `\cup`, `\cap`, `\varnothing`, `\overline{...}`, `\Rightarrow`. Vì vậy, khi đặt giữa đoạn văn bản thường, **luôn** bọc trong cặp dấu `$ ... $`:
- Đúng: `Tập nghiệm là $\SetPrint{A}$.`
- Sai: `Tập nghiệm là \SetPrint{A}.` (sẽ báo lỗi `Missing $ inserted`).

### Quy tắc 3 — Phân biệt dấu `;` (khoảng) và dấu `,` (danh sách)
- Dùng dấu **chấm phẩy `;`** để ngăn cách hai đầu mút khoảng thực (như `[1/2; 3/2)`), tránh xung đột với phân số hoặc số thập phân.
- Dùng dấu **phẩy `,`** để ngăn cách các phần tử/biểu thức trong `elements`, `vars`, `counts`, `samples`.
- **Luôn bọc `{ ... }`** quanh giá trị các khóa chứa dấu phẩy, ngoặc vuông `]` hoặc ký hiệu toán học (VD: `expr = { [1; 5] }`).

### Quy tắc 4 — Quy chuẩn đặt tên ID, 5 từ khóa cấm & tính Bất biến
- Tên `id` chỉ được chứa chữ cái, chữ số, `-`, `_` và **phải bắt đầu bằng chữ cái** (`[A-Za-z][A-Za-z0-9_-]*`).
- **5 tên bị cấm đặt làm `id`:** `R`, `Z`, `N`, `Q`, `empty` (vì đây là từ khóa tập số dự trữ).
- **Tính bất biến (*Immutability*):** Một `id` đã tạo thành công thì không thể ghi đè (`duplicate-id`). Nếu có lỗi xảy ra khi tính toán, cơ chế **Fail-Before-Commit** sẽ hủy giao dịch để `id` không bị lưu dữ liệu hỏng.

### Quy tắc 5 — Miền bị chặn khi đếm số nguyên
Để chống treo biên dịch hoặc lặp vô hạn trên tập vô hạn:
- Khi dùng `\SetEval` với `\cap Z` hoặc `\cap N`, tập thực tham gia **bắt buộc phải bị chặn** (nếu không sẽ báo `unbounded-finite-operation`).
- Khi dùng `\SetParamCondition` với `int-count(A \cap B) = k`, bắt buộc phải truyền `domain-m = { [a; b] }` bị chặn.

### Quy tắc 6 — Smart Context cho TikZ (`tikzpicture` lồng nhau)
Mọi lệnh `\SetTikz*` tự động phát hiện ngữ cảnh nhờ `\ifpgfpicture`:
- Khi gọi trực tiếp ngoài văn bản: tự mở `tikzpicture`.
- Khi gọi **bên trong** một `\begin{tikzpicture} ... \end{tikzpicture}` có sẵn (ví dụ để kết hợp `\SetTikzExportCoords` vẽ thêm mũi tên chú thích): tự động dùng `scope` mà không gây lỗi lồng `tikzpicture`. Khi lồng bên trong, nên truyền thêm `bg = none` để không tô nền đè lên hình cha.
