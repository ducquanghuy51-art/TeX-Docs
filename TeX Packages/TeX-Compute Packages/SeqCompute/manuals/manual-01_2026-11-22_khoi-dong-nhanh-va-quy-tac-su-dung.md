# Tập 1: Khởi động Nhanh & 6 Quy tắc Sử dụng `fastseq` (`v3.0.0`)

[← Quay về Mục lục Tổng](README.md) · [Tiếp theo: Tập 2 — Cấp số, Tổng & Truy xuất →](manual-02_2026-11-22_cap-so-cong-cap-so-nhan-tong-va-truy-xuat.md)

---

## 1. Giới thiệu nhanh `fastseq` (`v3.0.0`)

**`fastseq`** là gói LaTeX chuyên dụng cho Toán phổ thông (Đại số & Giải tích 11, Quy nạp Chuyên đề 10.1, Toán Tài chính Chuyên đề 12.3, Khảo thí THPT 2025+) và trực quan hóa đồ họa TikZ.

* **Chạy hoàn toàn bằng TeX thuần:** Không cần `--shell-escape`, không cần Python/Lua bên ngoài, tương thích cả `pdfLaTeX`, `XeLaTeX` và `LuaLaTeX`.
* **Số học chính xác tùy ý:** Tính đúng từng chữ số với số nguyên rất lớn như tổng bàn cờ vua $S_{64} = 2^{64} - 1 = 18446744073709551615$ hay $50!$, rút gọn phân số và căn thức bậc hai ($\frac{-1 \pm \sqrt{5}}{2}$) mà không bị sai số dấu phẩy động.
* **Khai báo một lần — dùng mọi nơi:** Chỉ cần đặt tên đối tượng (ví dụ `dayA`), bạn có thể tái sử dụng nó để lấy số hạng, tính giới hạn, in bảng, xuất lời giải tự luận tiếng Việt, tạo câu hỏi Đúng/Sai THPT và vẽ biểu đồ TikZ.
* **Lưu ý nạp gói:** Gói nạp trực tiếp bằng `\usepackage{fastseq}` và **không** nhận tùy chọn trong cặp `[...]` của `\usepackage`. Mọi thiết lập giao diện hay tham số tính toán được truyền qua các lệnh cấu hình riêng.

---

## 2. Chọn Engine & 3 Mẫu Preamble Copy–Paste

Do các lệnh xuất bảng, lời giải và đề thi của `fastseq` sinh văn bản tiếng Việt có dấu, bạn hãy chọn một trong 3 mẫu mở đầu tài liệu dưới đây:

### Mẫu 1: Khuyên dùng cho `XeLaTeX` / `LuaLaTeX` (Hỗ trợ Unicode trực tiếp)

```latex
\documentclass[12pt,a4paper]{article}
\usepackage{fontspec}
\usepackage{fastseq}

\begin{document}
Xin chào \texttt{fastseq} v3.0.0!
\end{document}
```

### Mẫu 2: Đa Engine Tự động (`pdfLaTeX` + `XeLaTeX` + `LuaLaTeX`)

Dùng gói `iftex` để tự động nạp bảng mã `T5` khi biên dịch bằng `pdfLaTeX`, và dùng `fontspec` khi biên dịch bằng `XeLaTeX`/`LuaLaTeX`:

```latex
\documentclass[12pt,a4paper]{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{fastseq}

\begin{document}
Tài liệu này biên dịch sạch trên cả pdfLaTeX, XeLaTeX và LuaLaTeX.
\end{document}
```

### Mẫu 3: Preamble Kèm Giao diện Đồ họa Dùng Chung

```latex
\documentclass[12pt,a4paper]{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{fastseq}

% Định nghĩa phong cách đồ họa dùng chung cho toàn tài liệu
\SeqTikzDefineStyle{sgkMau}[preset=modern-color, bg=fgBgLight]

\begin{document}
Đã sẵn sàng soạn giáo án kèm đồ họa màu hiện đại.
\end{document}
```

---

## 3. Bài Thực hành 60 Giây Đầu tiên

Đoạn mã hoàn chỉnh dưới đây thực hiện trọn vẹn 4 bước chỉ trong vài dòng lệnh: khai báo dãy số $u_n = \frac{3n-2}{n+1}$, tìm giới hạn kèm dải $\varepsilon = 0{,}4$, xuất lời giải tự luận tiếng Việt và vẽ đồ thị $(n, u_n)$ kèm băng hội tụ $\varepsilon$:

```latex
\documentclass[12pt,a4paper]{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{fastseq}

\begin{document}
\section*{Khảo sát nhanh dãy số $u_n = \frac{3n-2}{n+1}$}

% 1. Khai báo dãy số
\SeqFormula{dayA}[var=n, expr={(3*n - 2)/(n + 1)}]

% 2. Phân tích giới hạn và tìm mốc N0 với epsilon = 0.4
\SeqLimit{dayA}[epsilon=0.4, into=limA]

% 3. In kết quả và lời giải chuẩn SGK
Giá trị giới hạn: $\lim u_n = \SeqPrint{limA.limit}$, bắt đầu rơi vào dải từ $n = \SeqVal{limA.first_n_in_band}$.

\SeqExplainLimit{limA}[style=textbook]

% 4. Vẽ đồ thị điểm rời rạc kèm đường y = L và băng epsilon
\begin{center}
  \SeqTikzPlot{dayA}[theme=modern-color, count=14, limit=limA, show-epsilon-band=true]
\end{center}
\end{document}
```

**Kết quả PDF dự kiến:**
* Hiển thị giới hạn $\lim u_n = 3$, mốc `first_n_in_band = 12` (vì với mọi $n \ge 12$, $|u_n - 3| = \frac{5}{n+1} < 0{,}4$).
* Xuất đoạn lời giải tiếng Việt giải thích phương pháp chia tử và mẫu cho lũy thừa bậc cao nhất của $n$.
* Vẽ biểu đồ $14$ điểm $(n, u_n)$ tiệm cận dần tới đường nét đứt $y = 3$ nằm trong dải băng màu $\varepsilon$.

---

## 4. Sáu Quy tắc Vàng Để Dùng `fastseq` Không Bao giờ Lỗi

### Quy tắc 1 — Cú pháp Dual-Entry (Hai cách viết tương đương)
Mọi lệnh khởi tạo đối tượng (`\SeqAP`, `\SeqGP`, `\SeqFormula`, `\FinLoan`, ...) và nhóm lệnh truy xuất (`\SeqPrint`, `\SeqGet`) đều hỗ trợ **2 cách viết hoàn toàn tương đương**:
```latex
\SeqAP{c1}[u1=1, d=3]          % Cách 1: tên đối tượng trong {...}
\SeqAP[id=c1, u1=1, d=3]       % Cách 2: truyền qua khóa id=...
```

### Quy tắc 2 — Luôn Thoát Dấu Phần trăm `\%`
> [!WARNING]
> Trong LaTeX, ký tự `%` đứng một mình là dấu bắt đầu chú thích (comment), khiến toàn bộ phần còn lại của dòng bị cắt bỏ!

Khi nhập lãi suất hoặc lạm phát, **luôn viết `\%`** (hoặc đổi sang số thập phân):
* **Đúng:** `\FinCompound{tk1}[principal=100000000, rate=6\%, years=5, inflation=3\%]`
* **Đúng:** `\FinCompound{tk1}[principal=100000000, rate=0.06, years=5, inflation=0.03]`
* **Sai:** `\FinCompound{tk1}[principal=100000000, rate=6%, years=5]` *(gây lỗi thiếu dấu `]`)*

### Quy tắc 3 — Luôn Bọc `{...}` Quanh Giá trị Có Dấu Phẩy
Bộ đọc tùy chọn dùng dấu `,` để tách các khóa. Nếu giá trị của một khóa bản thân đã chứa dấu phẩy, **bắt buộc bọc trong cặp ngoặc nhọn `{...}`**:
* `value={0,(36)}` hoặc `value={-2,1(45)}`
* `rows={head-tail:4,2}`
* `given={u_3=7, u_8=22}`
* `range={0, 7}`
* `terms={1, 4, 9, 16}`

### Quy tắc 4 — Tên ID Hợp lệ, Tính Bất biến & Cơ chế *Fail-Before-Commit*
* Tên ID chỉ gồm chữ cái không dấu, chữ số, gạch ngang `-` hoặc gạch dưới `_` (ví dụ: `day_1`, `vay-emi`). Không được dùng rỗng, `na` hoặc `all`.
* **Tính bất biến:** Một ID đã tạo thành công không thể bị khai báo đè lại (tránh nhầm lẫn dữ liệu giữa các phần trong đề thi).
* **Fail-Before-Commit:** Nếu lệnh khởi tạo gặp lỗi (ví dụ hệ phương trình vô nghiệm hoặc tiền trả nợ không đủ trả lãi), `fastseq` sẽ **không** lưu đối tượng lỗi vào bộ nhớ — tài liệu không bị giữ lại dữ liệu hỏng.

### Quy tắc 5 — Phân biệt Rạch ròi `\SeqVal` với `\SeqPrint` / `\SeqGet`
`fastseq` áp dụng cơ chế **tính lười (Lazy Cache)**: các đại lượng phức tạp như số hạng thứ $n$ (`term.100`), tổng (`sum.50`), hay công thức tổng quát chỉ được tính khi bạn thực sự hỏi đến.
* **`\SeqVal{id.prop}`:** Đọc nhanh giá trị thô có sẵn, **không** nhận cặp `[...]`, và **không** tự kích hoạt tính lười. Thích hợp để đưa vào phép tính `\fpeval{...}`, `\inteval{...}` hoặc tọa độ TikZ.
* **`\SeqPrint{id.prop}[...]` & `\SeqGet{id.prop}[into=\macro]`:** Tự động **kích hoạt tính lười** nếu giá trị chưa có, rồi in đẹp ra LaTeX hoặc lưu vào `\macro`.

### Quy tắc 6 — Smart Context của Hệ thống Vẽ TikZ
Mọi lệnh vẽ đồ họa (`\SeqTikzPlot`, `\SeqTikzCobweb`, `\FinTikzBreakdown`, ...) đều tự động nhận diện ngữ cảnh đặt lệnh:
* Đặt trực tiếp trong văn bản: lệnh **tự mở** môi trường `tikzpicture`.
* Đặt bên trong `\begin{tikzpicture} ... \end{tikzpicture}` có sẵn: lệnh **tự chuyển** sang `scope` để bạn vẽ thêm chú thích chồng lên hình mà không gây lỗi lồng khung.
