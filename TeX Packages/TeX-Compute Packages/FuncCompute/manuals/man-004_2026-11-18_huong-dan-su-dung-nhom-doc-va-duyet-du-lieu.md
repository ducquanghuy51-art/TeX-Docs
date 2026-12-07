# Hướng Dẫn Sử Dụng Chi Tiết Nhóm Lệnh 4: Đọc Kết Quả, Truy Vấn & Xuất Bảng (`man-004`)

- **Mã tài liệu:** `man-004`
- **Phạm vi:** Nhóm 4 (`4.1` $\to$ `4.4`) — Truy xuất trường đơn (`\FastCalcGet`, `\FastCalcGetFP`), Đếm bản ghi (`\FastCalcCountRecords`), Duyệt danh sách để in báo cáo/bảng (`\FastCalcMapRecords`, `\FastCalcExportTable`), Định dạng số & Kiểm tra hợp lệ
- **Tài liệu tham chiếu API:** [fastcalc-user-api.md](../api/fastcalc-user-api.md) | [fastcalc-developer-api.md](../api/fastcalc-developer-api.md)
- **Đối tượng:** Người dùng muốn trích xuất kết quả tính toán ra văn bản LaTeX, lời giải tự động, đề thi trắc nghiệm hoặc bảng tổng hợp số liệu một cách an toàn tuyệt đối.

---

## 1. Mục tiêu Bài học (Learning Objectives)

Sau khi hoàn thành tài liệu này, bạn sẽ nắm vững:

1. **Truy xuất giá trị đơn an toàn:** Phân biệt rõ khi nào dùng `\FastCalcGet` (in LaTeX đẹp) và `\FastCalcGetFP` (lấy số thực thuần túy cho tính toán tiếp theo), kèm biến thể sao `*` để lưu vào macro.
2. **Kiểm tra tồn tại & hợp lệ trước khi đọc:** Dùng `\FastCalcCountRecords`, `\FastCalcIfField` và `\FastCalcIfValid` để tránh lỗi rỗng dữ liệu khi sinh đề thi tự động.
3. **Dùng `\FastCalcMapRecords` đúng mục đích:** Dùng vòng lặp để **in danh sách nghiệm, lời giải, hoặc dòng bảng** — tuyệt đối **không** dùng để vẽ tiệm cận/tiếp tuyến trong TikZ (việc đó đã có `\FastCalcPlot` và các lệnh Primitive Nhóm 5.5 đảm nhiệm).
4. **Xuất bảng & công thức một chạm (`4.4`):** Sử dụng `\FastCalcFormatNumber`, `\FastCalcPrintPiecewise` và `\FastCalcExportTable` để tạo bảng LaTeX chỉ trong 1 dòng.

---

## 2. Sơ đồ Tư duy (Mental Model)

Mỗi lệnh tính toán ở Nhóm 2 và Nhóm 3 lưu kết quả vào một **Payload (`<id>`)** gồm hai phần: **Trường đơn (Fields)** và **Danh sách bản ghi (Record Lists)**.

```text
  Payload <id>
  ├── Trường đơn (VD: area, max_val, count) ──► \FastCalcGet{id}{field} / \FastCalcGetFP*{id}{field}[\var]
  └── Danh sách bản ghi (VD: extrema, zeros)
       ├── Đếm số phần tử                   ──► \FastCalcCountRecords*{id}{list}[\n]
       ├── Xuất bảng LaTeX tự động          ──► \FastCalcExportTable{id}{list}[cols={...}]
       └── In từng dòng lời giải văn bản    ──► \FastCalcMapRecords{id}{list}{ ... \FastCalcRecordGet{##1}{key} ... }
```

> **Cảnh báo DX (Anti-Pattern):**
> Không bao giờ viết `\FastCalcMapRecords{as}{vertical}{\draw ...}` để tự vẽ tiệm cận hay tiếp tuyến! Hãy dùng `\FastCalcPlot{...}` hoặc `\FastCalcTikzAsymptotes` / `\FastCalcTikzTangents` ở Nhóm 5 (`man-005`).

---

## 3. Các Bài Thực Hành (Step-by-Step Recipes)

### Bài học 1: Truy Xuất Giá Trị Đơn & So Sánh An Toàn (`\FastCalcGet`, `\FastCalcGetFP`, `\FastCalcCountRecords`)

#### Bài thực hành 1.1: Kiểm tra tính hợp lệ, đếm nghiệm và tái sử dụng số thực vào tính toán

- **Đề bài / Tình huống:** Tìm GTLN/GTNN và các điểm cực trị của $f(x) = x^3 - 6x^2 + 9x + 1$ trên $[0, 4]$. Kiểm tra hợp lệ payload, đếm số cực trị, lấy giá trị thực `max_val` vào macro `\ymax` để tính biên độ $\Delta y = y_{\max} - y_{\min}$ bằng `\fpeval`, rồi in kết luận.
- **Mã nguồn hoàn chỉnh (MWE):**

```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastcalc}

\begin{document}
\FastCalcNewFunction{name=f, expr={x^3 - 6*x^2 + 9*x + 1}}
\FastCalcGetSpecialPoints{func=f, range={0, 4}}{sp}
\FastCalcGetOptimum{func=f, range={0, 4}, closed=true}{opt}

% 1. Kiểm tra hợp lệ & đếm an toàn trước khi đọc
\FastCalcValidate{opt}
\FastCalcIfValid{opt}{%
  \FastCalcCountRecords*{sp}{extrema}[\numExt]
  \FastCalcGetFP*{opt}{max_val}[\ymax]
  \FastCalcGetFP*{opt}{min_val}[\ymin]

  \noindent Hàm số có \numExt\ điểm cực trị trong $(0; 4)$. \\
  GTLN: $\FastCalcGet{opt}{max_val}$ (tại $x = \FastCalcGet{opt}{max_x}$);
  GTNN: $\FastCalcGet{opt}{min_val}$ (tại $x = \FastCalcGet{opt}{min_x}$). \\
  Biên độ dao động trên $[0; 4]$: $\Delta y = \fpeval{\ymax - \ymin}$.
}{%
  \noindent Không thể tính tối ưu cho hàm số này.
}
\end{document}
```

- **Giải phẫu Mã nguồn:**
  - `\FastCalcValidate{opt}` & `\FastCalcIfValid{opt}{...}{...}`: Bảo vệ tài liệu khỏi sập biên dịch nếu một câu hỏi sinh ngẫu nhiên bị lỗi miền xác định.
  - `\FastCalcCountRecords*{sp}{extrema}[\numExt]`: Lưu số lượng bản ghi cực trị vào `\numExt` (không in ra ngay nhờ dấu `*` và `[\numExt]`).
  - `\FastCalcGetFP*{opt}{max_val}[\ymax]`: Lấy **số thực thuần túy** (không kèm định dạng LaTeX hay dấu phẩy tiếng Việt) để nạp an toàn vào `\fpeval`.

---

### Bài học 2: In Báo Cáo Văn Bản & Xuất Bảng Tự Động (`\FastCalcMapRecords`, `\FastCalcExportTable`)

#### Bài thực hành 2.1: Lập bảng giá trị và in danh sách điểm nối hàm nhiều công thức

- **Đề bài / Tình huống:** Tạo bảng giá trị cho $g(x) = \sqrt{x + 2}$ tại $x \in \{-1, 0, 2, 7\}$ và xuất thẳng thành bảng LaTeX chuyên nghiệp bằng `\FastCalcExportTable`, đồng thời in công thức hàm nhiều công thức bằng `\FastCalcPrintPiecewise` và định dạng số chuẩn Việt Nam.
- **Mã nguồn hoàn chỉnh (MWE):**

```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastcalc}

\begin{document}
\FastCalcSetLocale{vi}

\FastCalcNewFunction{name=g, expr={sqrt(x + 2)}}
\FastCalcGetValueTable{func=g, x_list={-1, 0, 2, 7}}{vtbl}

\noindent\textbf{1. Bảng giá trị tự động:}
\begin{center}
  \FastCalcExportTable{vtbl}{rows}[
    cols={x_display, y_display},
    headers={$x$, $g(x)$}
  ]
\end{center}

\noindent\textbf{2. Định dạng số & in hàm nhiều công thức:}
\FastCalcNewPiecewise{
  name=pw,
  branches={
    {cond={x < 1}, expr={x^2}},
    {cond={x >= 1}, expr={2*x - 1}}
  }
}
\[
  p(x) = \FastCalcPrintPiecewise{pw}
\]
Giá trị làm tròn 2 chữ số của $\pi$: \FastCalcFormatNumber[digits=2, locale=vi]{3.1415926}.
\end{document}
```

- **Giải phẫu Mã nguồn:**
  - `\FastCalcExportTable{vtbl}{rows}[cols={...}, headers={...}]`: Tự động lặp qua danh sách `rows` và dựng nguyên môi trường `tabular` hoàn chỉnh mà không cần viết vòng lặp `\FastCalcMapRecords` thủ công.
  - `\FastCalcPrintPiecewise{pw}`: Tự động sinh môi trường `\begin{cases} ... \end{cases}` chuẩn LaTeX từ đối tượng `piecewise`.
  - `\FastCalcFormatNumber[digits=2, locale=vi]{...}`: Hiển thị `3,14` theo chuẩn dấu phẩy thập phân Việt Nam.

---

## 4. Cẩm nang Xử lý Lỗi (Troubleshooting)

| Triệu chứng / Lỗi thường gặp | Nguyên nhân gốc rễ | Cách khắc phục chuẩn |
| :--- | :--- | :--- |
| **Dùng `\FastCalcGet{id}{field}` đưa vào `\fpeval` bị lỗi cú pháp số** | `\FastCalcGet` trả về chuỗi hiển thị LaTeX (có thể chứa `\frac`, `,` theo locale). | Luôn dùng **`\FastCalcGetFP*{id}{field}[\macro]`** khi cần số thực để tính toán tiếp. |
| **Gọi `\FastCalcGet{id}{center_x}` trên hàm bậc 3 gây lỗi rỗng** | Hàm bậc 3 không có tâm đối xứng tiệm cận (`center_x` rỗng). | Dùng `\FastCalcIfField{id}{center_x}{...}{...}` để kiểm tra tồn tại trước khi in. |
| **Quên dấu `*` khi muốn lưu vào macro `[\macro]`** | Cú pháp chuẩn quy định có `*` mới lưu vào `[\macro]`; không có `*` sẽ in trực tiếp ra trang giấy. | Kiểm tra kỹ dấu `*`: `\FastCalcGet*{id}{field}[\var]`, `\FastCalcCountRecords*{id}{list}[\n]`. |
| **Dùng `\FastCalcMapRecords` để vẽ tiệm cận/tiếp tuyến gây lệch tọa độ với Viewport** | Các đường vẽ thủ công bằng `\draw` không qua bộ ánh xạ Viewport và Liang-Barsky. | Xóa vòng lặp đó và thay bằng `\FastCalcPlot` hoặc `\FastCalcTikzAsymptotes` / `\FastCalcTikzTangents`. |
