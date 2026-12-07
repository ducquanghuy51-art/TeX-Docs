# SỔ TAY HƯỚNG DẪN SỬ DỤNG THỰC TẾ `fastStats.sty`
## Phân hệ: Module 2 — Nhóm 2.8: Bộ lặp Duyệt Cấu trúc (4 Structural Iterators)

- **Gói LaTeX3:** `fastStats.sty` (v1.0 Production — Headless Statistical & Probability Backend)
- **Đối tượng độc giả:** Giáo viên Toán THCS/THPT, tác giả sách và người thiết kế bảng biểu/đồ thị tự động bằng LaTeX (`tabular`, `booktabs`, `pgfplots`, `tikz`)
- **Ngày biên soạn:** `2026-11-18`
- **File mã nguồn đối chiếu:** `module2/faststats-m2-irexport.code.tex` (Dòng 1–225)
- **Phạm vi:** Đầy đủ **4 Bộ lặp Duyệt Cấu trúc (Protected)** thuộc Nhóm 2.8:
  1. `\StatMapRows` (duyệt bảng 1 chiều: `raw`, `freq`, `grouped`, `rv`, `categorical`, `series`)
  2. `\StatMapCells` (duyệt từng ô bảng chéo 2 chiều `contingency`)
  3. `\StatMapMultiSeries` (duyệt từng chuỗi trong `multiseries`)
  4. `\StatMapBivariate` (duyệt từng điểm $(x_i, y_i)$ kèm $\hat{y}_i$ và phần dư $e_i$ trong `bivariate`)

---

## PHẦN MỞ ĐẦU: TỔNG QUAN & CƠ CHẾ HOẠT ĐỘNG TRONG `tabular`

Vì `fastStats.sty` là gói **Headless** (không ép buộc định dạng bảng cố định), **Nhóm 2.8** cung cấp 4 bộ lặp tổng quát để bạn tự thiết kế bất kỳ bảng LaTeX (`tabular`, `longtable`, `tblr`) hoặc vòng vẽ TikZ nào từ dữ liệu đã tính sẵn.

### 3 Quy ước kỹ thuật cốt lõi của Nhóm 2.8
1. **Không phải hàm Expandable:** Cả 4 lệnh `\StatMap...` đều khai báo bằng `\NewDocumentCommand` (Protected) vì chúng tự gom kết quả vòng lặp vào token list tạm `\l__faststats_map_out_tl` rồi mới xuất ra một lần (`\tl_use:N`).
2. **An toàn tuyệt đối trong môi trường `tabular`:** Nhờ cơ chế tích lũy vào `\l__faststats_map_out_tl` trước khi mở rộng ra tài liệu, bạn có thể đặt `\StatMapRows{...}{ #2 & #4 & #5 \\ }` trực tiếp bên trong `\begin{tabular}...\end{tabular}` mà **không bao giờ bị lỗi kẹt dấu `&` hoặc `\\` qua nhóm TeX**!
3. **Làm tròn đồng bộ qua khóa `round`:** Truyền `round=<số>` ở đối số đầu tiên để định dạng cùng lúc tất cả các cột số bên trong thân vòng lặp `<body>`.

---

## CHI TIẾT 4 BỘ LẬP DUYỆT CẤU TRÚC

---

### Lệnh 1: `\StatMapRows`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatMapRows{id=<tên_id>, round=<số>}{<nội_dung_lặp>}`
- **`expl3` API:** `\faststats_map_rows:nnn {#1: id} {#2: round} {#3: body}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset (`raw`, `freq`, `grouped`, `rv`, `categorical`, `series`) | — |
| `round` | Tùy chọn | Số chữ số thập phân | Theo meta |
| `<body>` | Bắt buộc | Mẫu LaTeX dùng các tham số `#1`..`#8` | — |

- **8 Tham số truyền vào `<body>`:**
  - `#1`: Chỉ số dòng `index` (1-based)
  - `#2`: Nhãn (`label`, vd `"[10;20)"`, `"Tốt"`, `"2024"`)
  - `#3`: Giá trị $x_i$ hoặc giá trị đại diện $c_i$
  - `#4`: Tần số $n_i$ (hoặc xác suất $p_i$ với `rv`, giá trị chuỗi với `series`)
  - `#5`: Tần số tương đối $f_i = n_i/N$
  - `#6`: Tần số tích lũy $C_i$
  - `#7`: Đầu mút trái $a_i$ (chỉ có giá trị khi `type = grouped`, rỗng với kiểu khác)
  - `#8`: Đầu mút phải $b_i$ (chỉ có giá trị khi `type = grouped`, rỗng với kiểu khác)

#### 2. Mục đích & Bối cảnh Ứng dụng
Tự động sinh toàn bộ các dòng của **bảng tần số, bảng tần số tương đối, bảng giá trị đại diện & tần số tích lũy** trong tài liệu LaTeX mà không phải gõ thủ công từng hàng.
- **Chương trình Toán phổ thông VN:** Toán 6–12 (Tự động hóa 100% bảng phân bố tần số/tần suất/tích lũy trong lời giải).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu đặt `\StatMapRows` trong `tabular`, nhớ viết `\\` ở cuối `<body>` cho mỗi dòng bảng.
- **Edge Cases:** Với `categorical` hoặc `series`, chỉ dùng `#1, #2, #4, #5, #6` (không dùng `#7, #8`).

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedUniform{id=bang_g, start=0, width=10, weights={4, 12, 16, 8}}
\begin{tabular}{|c|c|c|c|}
\hline
Nhóm & Đại diện ($c_i$) & Tần số ($n_i$) & Tần số tích lũy ($C_i$) \\
\hline
\StatMapRows{id=bang_g, round=1}{
  #2 & #3 & #4 & #6 \\
}
\hline
\end{tabular}
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị (4 dòng bảng):**
  - `[0; 10)` | `5` | `4` | `4`
  - `[10; 20)` | `15` | `12` | `16`
  - `[20; 30)` | `25` | `16` | `32`
  - `[30; 40]` | `35` | `8` | `40`
- **Giải phẫu hoạt động bên dưới:** Định nghĩa callback tạm `\__faststats_map_rows_cb:nnnnnnnn`, lặp 4 lần nối vào `\l__faststats_map_out_tl` rồi xuất ra trong môi trường `tabular`.

---

### Lệnh 2: `\StatMapCells`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatMapCells{id=<tên_id>, round=<số>}{<nội_dung_lặp>}`
- **`expl3` API:** `\faststats_map_cells:nnn {#1: id} {#2: round} {#3: body}` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc, `contingency`) | `round` (tùy chọn) | `<body>` (bắt buộc).
- **7 Tham số truyền vào `<body>`:**
  - `#1`: Chỉ số hàng `row_idx` ($1 \dots R$)
  - `#2`: Chỉ số cột `col_idx` ($1 \dots C$)
  - `#3`: Nhãn hàng `row_label`
  - `#4`: Nhãn cột `col_label`
  - `#5`: Tần số quan sát $O_{ij}$
  - `#6`: Tần số kỳ vọng $E_{ij} = R_i C_j / N$
  - `#7`: Tần suất đồng thời $O_{ij} / N$

#### 2. Mục đích & Bối cảnh Ứng dụng
Duyệt từng ô `(row, col)` theo thứ tự hàng trước cột sau của **bảng chéo 2 chiều `contingency`** để in bảng so sánh quan sát vs kỳ vọng hoặc bảng xác suất đồng thời $P(A \cap B)$.
- **Chương trình Toán phổ thông VN:** Toán 12 (Trình bày chi tiết từng ô của bảng $2 \times 2$ trong bài toán xác suất có điều kiện).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Chỉ dùng cho `type = contingency`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastStats}
\begin{document}
\StatCreateContingency{
  id=bang_2x2,
  rows={Nam, Nữ},
  cols={Đạt, Trượt},
  data={36, 4; 44, 16}
}
\StatMapCells{id=bang_2x2, round=2}{
  Ô (#3, #4): $O = #5$, $E = #6$, tỷ lệ chung $= #7$.\par
}
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Ô (Nam, Đạt): $O = 36$, $E = 32$, tỷ lệ chung $= 0.36$.
  > Ô (Nam, Trượt): $O = 4$, $E = 8$, tỷ lệ chung $= 0.04$.
  > Ô (Nữ, Đạt): $O = 44$, $E = 48$, tỷ lệ chung $= 0.44$.
  > Ô (Nữ, Trượt): $O = 16$, $E = 12$, tỷ lệ chung $= 0.16$.
- **Giải phẫu hoạt động bên dưới:** Lặp lồng 2 vòng trên `row_labels_seq` và `col_labels_seq`, lấy $O_{ij}, E_{ij}, O_{ij}/N$ vào `\l__faststats_map_out_tl`.

---

### Lệnh 3: `\StatMapMultiSeries`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatMapMultiSeries{id=<tên_id>, round=<số>}{<nội_dung_lặp>}`
- **`expl3` API:** `\faststats_map_multiseries:nnn {#1: id} {#2: round} {#3: body}` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc, `multiseries`) | `round` (tùy chọn) | `<body>` (bắt buộc).
- **4 Tham số truyền vào `<body>`:**
  - `#1`: Chỉ số chuỗi (1-based)
  - `#2`: Tên chuỗi (ví dụ `"Gạo"`, `"Lớp 10A"`)
  - `#3`: Danh sách `clist` các giá trị đã làm tròn của chuỗi
  - `#4`: Chuỗi tọa độ sẵn sàng cho `\addplot coordinates { #4 }` dạng `(1, v1) (2, v2) ...`

#### 2. Mục đích & Bối cảnh Ứng dụng
Duyệt qua từng chuỗi con trong dataset `multiseries`, cung cấp sẵn cả dạng bảng (`#3`) lẫn chuỗi tọa độ `(x, y)` (`#4`) để vẽ tự động nhiều đường/nhóm cột trong PGFPlots chỉ với một vòng lặp!
- **Chương trình Toán phổ thông VN:** Toán 6–8 (Vẽ và trình bày bảng số liệu biểu đồ cột kép, biểu đồ đa đường).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Chỉ dùng cho `type = multiseries`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastStats}
\begin{document}
\StatCreateMultiSeries{
  id=ms_demo,
  labels={2022, 2023, 2024},
  series={Toán: 7.5, 8.0, 8.4; Lý: 7.0, 7.6, 8.1}
}
\StatMapMultiSeries{id=ms_demo, round=1}{
  Môn #2 (chuỗi #1): giá trị = [#3], tọa độ = \texttt{#4}.\par
}
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Môn Toán (chuỗi 1): giá trị = [7.5, 8, 8.4], tọa độ = `(1, 7.5) (2, 8) (3, 8.4)`.
  > Môn Lý (chuỗi 2): giá trị = [7, 7.6, 8.1], tọa độ = `(1, 7) (2, 7.6) (3, 8.1)`.
- **Giải phẫu hoạt động bên dưới:** Duyệt qua `series_prop` theo thứ tự đăng ký, tạo đồng thời `clist` và chuỗi tọa độ `(i, v_i)`.

---

### Lệnh 4: `\StatMapBivariate`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatMapBivariate{id=<tên_id>, round=<số>}{<nội_dung_lặp>}`
- **`expl3` API:** `\faststats_map_bivariate:nnn {#1: id} {#2: round} {#3: body}` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc, `bivariate`) | `round` (tùy chọn) | `<body>` (bắt buộc).
- **6 Tham số truyền vào `<body>`:**
  - `#1`: Chỉ số điểm `index` (1-based)
  - `#2`: Hoành độ $x_i$
  - `#3`: Tung độ quan sát $y_i$
  - `#4`: Trọng số $w_i$
  - `#5`: Giá trị dự báo từ hồi quy $\hat{y}_i = a x_i + b$
  - `#6`: Phần dư (sai số) $e_i = y_i - \hat{y}_i$

#### 2. Mục đích & Bối cảnh Ứng dụng
Duyệt từng cặp điểm quan sát $(x_i, y_i)$ của dữ liệu 2 chiều, tự động tính sẵn giá trị dự báo $\hat{y}_i$ và sai số phần dư $e_i$ để in bảng đối chiếu sai số hồi quy tuyến tính.
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Lập bảng so sánh giá trị thực nghiệm $y_i$ với giá trị dự báo $\hat{y}_i$ trên đường hồi quy).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Chỉ dùng cho `type = bivariate`. Nếu mô hình hồi quy suy biến ($\text{Var}(X)=0$), `#5` và `#6` có thể là `NaN`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastStats}
\begin{document}
\StatCreateBivariate{id=biv_m, data={(1;2.1), (2;3.9), (3;6.2)}}
\begin{tabular}{|c|c|c|c|c|}
\hline
STT & $x_i$ & $y_i$ & Dự báo $\hat{y}_i$ & Phần dư $e_i$ \\
\hline
\StatMapBivariate{id=biv_m, round=2}{
  #1 & #2 & #3 & #5 & #6 \\
}
\hline
\end{tabular}
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị (bảng 3 dòng):**
  - `1` | `1` | `2.1` | `2.02` | `0.08`
  - `2` | `2` | `3.9` | `4.07` | `-0.17`
  - `3` | `3` | `6.2` | `6.12` | `0.08`
- **Giải phẫu hoạt động bên dưới:** Tính $\hat{y}_i = a x_i + b$ và $e_i = y_i - \hat{y}_i$ theo `reg_slope`, `reg_intercept` trong `metrics_prop` rồi đổ vào `\l__faststats_map_out_tl`.

---

## PHẦN KẾT LUẬN: BẢNG TRA CỨU NHANH (QUICK SELECTION MATRIX)

*"Khi nào dùng bộ lặp nào?" — Chọn đúng Iterator trong 3 giây:*

| Kiểu dữ liệu bạn cần duyệt in bảng/vẽ | Tham số callback chính | Dùng lệnh nào? |
|---|---|---|
| `raw`, `freq`, `grouped`, `rv`, `categorical`, `series` | `#1..#8` (`idx, lbl, val, freq, rel, cum, a, b`) | `\StatMapRows` |
| `contingency` (bảng chéo $R \times C$) | `#1..#7` (`r_i, c_j, r_lbl, c_lbl, O, E, O/N`) | `\StatMapCells` |
| `multiseries` (nhiều chuỗi song song) | `#1..#4` (`idx, name, clist, coords`) | `\StatMapMultiSeries` |
| `bivariate` (mẫu 2 chiều $(X, Y)$) | `#1..#6` (`idx, x, y, w, y_hat, e`) | `\StatMapBivariate` |
