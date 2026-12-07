# TẬP 1: KHỞI ĐỘNG NHANH & 6 QUY TẮC VÀNG TRONG `fasttrig`

Chào mừng bạn đến với Tập 1 của Bộ cẩm nang hướng dẫn sử dụng `fasttrig`. Tập tài liệu này giúp bạn làm quen với gói chỉ trong vài phút, thiết lập phần mở đầu tài liệu (Preamble) chuẩn xác và nắm vững 6 nguyên tắc cốt lõi để tài liệu luôn biên dịch mượt mà, không gặp lỗi.

---

## 1. Giới Thiệu Tổng Quan Về `fasttrig` (v3.0.0)

`fasttrig` là một gói mở rộng hiện đại dành cho LaTeX, được xây dựng nhằm giải quyết toàn diện các bài toán lượng giác trong chương trình giáo dục phổ thông và đại học đại cương:

* **Tính toán giải tích chính xác:** Tự động quy đổi các giá trị lượng giác về dạng căn thức phân số tối giản (ví dụ: $\frac{\sqrt{3}}{2}$, $\frac{\sqrt{6}-\sqrt{2}}{4}$) dựa trên bảng góc đặc biệt chuẩn bội $\frac{\pi}{12}$.
* **Biên dịch một lượt duy nhất (Single-Pass Execution):** Toàn bộ các thuật toán đại số và hình học giải tích được thực thi tức thì trong bộ nhớ RAM ở ngay lượt biên dịch đầu tiên, không phụ thuộc vào tệp trung gian `.aux`, giúp quá trình biên dịch tài liệu cực nhanh.
* **Không cần cấu hình phức tạp:** Không đòi hỏi bật cờ `--shell-escape`, không cần cài thêm Python hay các phần mềm bên ngoài.
* **Tương thích hoàn hảo mọi trình biên dịch:** Chạy ổn định tuyệt đối trên cả `pdfLaTeX`, `XeLaTeX`, và `LuaLaTeX`.
* **Cách nạp gói đơn giản:** Chỉ cần khai báo `\usepackage{fasttrig}` mà không cần truyền bất kỳ tùy chọn nào ở phần mở đầu.

---

## 2. Ba Mẫu Phần Mở Đầu Tài Liệu (Preamble Templates) Chuẩn

Bạn có thể sao chép trực tiếp một trong ba mẫu Preamble dưới đây vào đầu tệp `.tex` của mình:

### Mẫu 1: Dành cho `XeLaTeX` hoặc `LuaLaTeX` (Khuyên dùng)
Trình biên dịch hiện đại hỗ trợ phông chữ Unicode hệ thống sắc nét và gõ tiếng Việt tự nhiên:

```latex
\documentclass[12pt,a4paper]{article}
\usepackage{fontspec}
\setmainfont{Times New Roman} % Hoặc phông chữ tuỳ chọn trên máy bạn

\usepackage{amsmath,amssymb}
\usepackage{fasttrig}
% Nếu cần dùng các lệnh bảng biểu hoặc vẽ hình TikZ, nạp thêm:
\usepackage{fasttrig-table-driver}
\usepackage{fasttrig-tikz-driver}

\begin{document}
  % Nội dung tài liệu ở đây
\end{document}
```

### Mẫu 2: Dành cho `pdfLaTeX` (Đa nền tảng, tương thích máy chấm thi)
Sử dụng gói mã hóa phông chữ tiếng Việt chuẩn `T5`:

```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}

\usepackage{fasttrig}
\usepackage{fasttrig-table-driver}
\usepackage{fasttrig-tikz-driver}

\begin{document}
  % Nội dung tài liệu ở đây
\end{document}
```

### Mẫu 3: Đa Trình Biên Dịch Tự Động (Tự thích ứng bằng `iftex`)
Tự động phát hiện engine biên dịch để chọn mã hóa phù hợp, đi kèm thiết lập chủ đề TikZ:

```latex
\documentclass[12pt,a4paper]{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[utf8]{inputenc}
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
  \setmainfont{Times New Roman}
\fi

\usepackage{amsmath,amssymb}
\usepackage{fasttrig}
\usepackage{fasttrig-table-driver}
\usepackage{fasttrig-tikz-driver}

% Cấu hình chủ đề vẽ hình mặc định theo phong cách Sách giáo khoa
\TrigTikzSet[theme=sgk-vietnam, radius=2.5cm]

\begin{document}
  % Nội dung tài liệu ở đây
\end{document}
```

---

## 3. Bài Thực Hành 60 Giây: Từ Giải Toán Đến Dựng Hình

Dưới đây là một ví dụ hoàn chỉnh, khép kín minh họa quy trình làm việc chuẩn của `fasttrig`:
1. Phân tích một góc lượng giác $\alpha = 150^\circ$.
2. In giá trị chính xác của $\sin, \cos$.
3. Vẽ đường tròn lượng giác biểu diễn điểm ngọn của góc.

```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}
\usepackage{fasttrig-tikz-driver}

\begin{document}

\section*{Khảo Sát Góc Lượng Giác $150^\circ$}

% 1. Khởi tạo đối tượng góc lượng giác mang tên "alpha"
\TrigAngle{alpha}[angle=150, unit=deg]

Cho góc lượng giác $\alpha = 150^\circ$.
\begin{itemize}
  \item Góc thuộc góc phần tư: \textbf{thứ \TrigVal{alpha.quadrant}}.
  \item Giá trị chính xác: $\sin 150^\circ = \TrigPrint{alpha.sin}$, $\cos 150^\circ = \TrigPrint{alpha.cos}$.
  \item Giá trị tang và cotang: $\tan 150^\circ = \TrigPrint{alpha.tan}$, $\cot 150^\circ = \TrigPrint{alpha.cot}$.
\end{itemize}

\begin{center}
  % 2. Dựng hình đường tròn lượng giác tự động biểu diễn điểm alpha
  \TrigTikzUnitCircle{alpha}[show-projections=true, theme=sgk-vietnam]
\end{center}

\end{document}
```

> **Kết quả biên dịch dự kiến:**
> * Góc thuộc góc phần tư: **thứ 2**.
> * Giá trị chính xác: $\sin 150^\circ = \frac{1}{2}$, $\cos 150^\circ = -\frac{\sqrt{3}}{2}$, $\tan 150^\circ = -\frac{\sqrt{3}}{3}$, $\cot 150^\circ = -\sqrt{3}$.
> * Đồ thị TikZ tự động vẽ đường tròn bán kính $2.5\text{ cm}$, đánh dấu điểm $M$ tại $150^\circ$ và vẽ đường gióng nét đứt xuống hai trục tọa độ $\sin$ và $\cos$.

---

## 4. Sáu Quy Tắc Vàng Dành Cho Người Mới Bắt Đầu

Để sử dụng gói hiệu quả và không gặp phải các thông báo lỗi khó hiểu, bạn chỉ cần ghi nhớ 6 nguyên tắc cốt lõi sau:

### Quy tắc 1: Cú Pháp Kép Linh Hoạt (Dual-Entry Convention)
Hầu hết các lệnh tính toán của `fasttrig` đều hỗ trợ 2 cách gọi tương đương nhau:
* **Cách 1 (Viết tắt có định danh):** `\TrigAngle{g1}[angle=60]` — Đặt tên đối tượng trong cặp ngoặc nhọn `{...}` đầu tiên.
* **Cách 2 (Viết thuần khóa):** `\TrigAngle[id=g1, angle=60]` — Truyền tên đối tượng qua khóa `id=...`.

> [!WARNING]
> **Tránh lỗi xung đột định danh (`conflicting-id`):** Tuyệt đối không vừa truyền tên ở ngoặc nhọn vừa ghi một tên khác trong khóa, ví dụ `\TrigAngle{g1}[id=g2, ...]` sẽ khiến trình biên dịch dừng lại và báo lỗi. Hãy chọn duy nhất một cách viết.

### Quy tắc 2: Quy Tắc Đặt Tên Định Danh & Tính Bất Biến (Immutable IDs)
* Tên định danh (ID) đối tượng chỉ nên bao gồm chữ cái La-tinh không dấu (`a-z`, `A-Z`), chữ số (`0-9`), dấu gạch dưới (`_`) và dấu gạch nối (`-`). Ví dụ: `gocA`, `tam_giac_1`, `wave-01`.
* **ID là bất biến trong suốt tài liệu:** Mỗi định danh đại diện cho một đối tượng duy nhất. Nếu bạn cố tình định nghĩa lại một ID đã tồn tại (ví dụ gọi `\TrigAngle{A}[angle=30]` rồi lại gọi tiếp `\TrigAngle{A}[angle=60]`), gói sẽ phát lỗi `duplicate-id` và từ chối ghi đè nhằm bảo toàn tính toàn vẹn dữ liệu cho các hình vẽ và công thức phía sau. Hãy đặt tên mới như `A1`, `A2`.

### Quy tắc 3: Luôn Bọc Ngoặc Nhọn `{...}` Biểu Thức Có Dấu Phẩy Hoặc Ngoặc Vuông
Trình phân tích khóa của LaTeX sử dụng dấu phẩy `,` để tách các khóa và dấu ngoặc vuông `[...]` để bao đóng tùy chọn. Do đó:
* Khi giá trị của một khóa chứa dấu phẩy (như danh sách số đo `angles={0, 30, 45}`) hoặc đoạn khảo sát (như `interval={[0, 2*pi]}`), bạn **bắt buộc** phải bọc toàn bộ giá trị đó trong cặp ngoặc nhọn `{...}`.
* **Đúng:** `\TrigPrintValueTable[angles={0, 30, 45, 60, 90}]`
* **Sai:** `\TrigPrintValueTable[angles=0, 30, 45]` *(LaTeX sẽ hiểu nhầm `30` là một khóa riêng biệt và báo lỗi)*.

### Quy tắc 4: Phân Biệt `\TrigVal` và `\TrigPrint` / `\TrigGet`
* `\TrigVal{id.thuoc_tinh}`: Là lệnh thuần số học có tính năng **mở rộng trực tiếp**. Lệnh này trả về số thực thô (không định dạng, không kèm dấu `$`), rất thích hợp để đặt bên trong các phép tính độ dài TikZ hoặc hàm toán `\fpeval{...}`. Lệnh này không tự động tính toán các trường phức tạp nếu chưa được kích hoạt trước đó.
* `\TrigPrint{id.thuoc_tinh}`: Là lệnh **in ấn định dạng toán học**. Lệnh này tự động tính toán mọi chi tiết còn thiếu và xuất ra mã căn thức phân số đẹp mắt (như `\frac{\sqrt{3}}{2}`).
* `\TrigGet{id.thuoc_tinh}[into=\myMacro]`: Dùng để lưu trữ giá trị đã tính vào một lệnh tùy chỉnh do bạn đặt tên.

### Quy tắc 5: Luôn Chỉ Định Miền Hữu Hạn Khi Đếm Nghiệm Hàm Tuần Hoàn
Các hàm lượng giác có chu kỳ lặp lại vô tận trên tập số thực $\mathbb{R}$. Khi sử dụng lệnh lọc nghiệm `\TrigFilterDomain` hoặc tìm cực trị `\TrigExtrema`, bạn luôn phải cung cấp đoạn khảo sát hữu hạn bằng khóa `interval={[a, b]}` hoặc `domain={[a, b]}` để hệ thống biết chính xác phạm vi cần tìm nghiệm.

### Quy tắc 6: Bảo Vệ Lệnh Hệ Thống Của LaTeX
Khi dùng lệnh `\TrigGet` để gán kết quả vào một lệnh người dùng, gói sẽ tự động kiểm tra nhằm bảo vệ 15 lệnh hệ thống cốt lõi của LaTeX (như `\def`, `\let`, `\newcommand`, `\begin`, `\end`, `\relax`, v.v.). Nếu bạn vô tình gán vào `into=\begin`, gói sẽ lập tức cảnh báo lỗi `protected-macro-target` để bảo vệ tài liệu của bạn không bị hỏng cấu trúc. Hãy luôn đặt tên lệnh riêng biệt, ví dụ `\myKetQua`, `\chieuCaoH`.

---
*Tiếp theo: Mời bạn xem [Tập 2: Góc Lượng Giác, Biến Đổi & Truy Xuất Dữ Liệu](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-02_2026-11-23_goc-luong-giac-bien-doi-dang-thuc-va-truy-xuat.md).*
