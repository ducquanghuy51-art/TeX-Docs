# SỔ TAY HƯỚNG DẪN SỬ DỤNG THỰC TẾ `fastStats.sty`
## Phân hệ: Module 2 — Nhóm 2.6: Bảng chéo & Chuỗi Thời gian (`contingency` & `series`, 9 Getters)

- **Gói LaTeX3:** `fastStats.sty` (v1.0 Production — Headless Statistical & Probability Backend)
- **Đối tượng độc giả:** Giáo viên Toán THCS/THPT (Toán 7–8 Chuỗi thời gian, Toán 12 Xác suất có điều kiện bảng $2 \times 2$), tác giả sách và người soạn đề thi
- **Ngày biên soạn:** `2026-11-18`
- **File mã nguồn đối chiếu:** `module2/faststats-m2-getters.code.tex` (Dòng 1355–1474)
- **Phạm vi:** Đầy đủ **9 lệnh Getter Expandable**, chia làm 2 tiểu nhóm:
  - **Tiểu nhóm 2.6A:** Bảng chéo 2 Chiều $R \times C$ (`type = contingency`, 6 lệnh)
  - **Tiểu nhóm 2.6B:** Chuỗi Thời gian & Tăng trưởng (`type = series`, 3 lệnh)

---

## PHẦN MỞ ĐẦU: TỔNG QUAN & QUY ƯỚC CHỈ SỐ 1-BASED

Sau khi khởi tạo bảng chéo bằng `\StatCreateContingency` hoặc chuỗi thời gian bằng `\StatCreateSeries` / `\StatCreateSeriesLists`, **Module 2 — Nhóm 2.6** cung cấp các lệnh truy vấn **100% Expandable** để đọc nhanh tổng hàng/cột, từng ô quan sát và ô kỳ vọng, thống kê kiểm định độc lập $\chi^2$, Cramér's $V$, cũng như mức tăng trưởng tuyệt đối, tương đối và kép bình quân (CAGR).

### 3 Quy ước kỹ thuật cốt lõi của Nhóm 2.6
1. **Truy xuất bằng chỉ số nguyên 1-based:**
   - Trong `contingency`, `row` và `col` là chỉ số hàng/cột tính từ `1` (mặc định `1`).
   - Trong `series`, `from` (mặc định `1`) và `to` (mặc định `2`) là chỉ số mốc thời gian tính từ `1`.
2. **Đơn vị tỷ lệ của `\StatGrowthRate` & `\StatCAGR`:** Trả về dạng **tỷ số thập phân** (ví dụ tăng `25%` trả về `0.25`), giúp bạn dễ dàng nhân `100` nếu muốn hiển thị `%`, hoặc dùng trực tiếp trong công thức tài chính/lãi kép.
3. **Bảo vệ chia cho 0 (`NaN`):** Nếu giá trị gốc tại mốc `from` bằng `0` (`|v[from]| < 1e-15`), `\StatGrowthRate` trả về `NaN` (và biến thể `:nnnnN` phát thêm lỗi `division-by-zero`).

---

## TIỂU NHÓM 2.6A: BẢNG CHÉO 2 CHIỀU $R \times C$ (`type = contingency`, 6 LỆNH)

---

### Lệnh 1: `\StatRowTotal`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatRowTotal{id=<tên_id>, row=<chỉ_số_hàng>, round=<số>}`
- **`expl3` API:** `\faststats_get_row_total:nnn {#1: id} {#2: row_idx} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset `contingency` | — |
| `row` | Tùy chọn | Chỉ số hàng nguyên 1-based ($1 \le r \le R$) | `1` |
| `round` | Tùy chọn | Số chữ số thập phân | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Trả về **tổng biên của hàng thứ `row`**: $R_i = \sum_{j=1}^C O_{ij}$.
- **Chương trình Toán phổ thông VN:** Toán 12 (Tính mẫu số $n(A)$ khi tính xác suất có điều kiện $P(B \mid A) = n(A \cap B)/n(A)$ từ bảng $2 \times 2$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Truyền chỉ số nguyên `row=1`, `row=2`...; đọc trực tiếp khóa `row_total_<row>` trong `metrics_prop`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastStats}
\begin{document}
\StatCreateContingency{
  id=bang_yt,
  rows={Nam, Nữ},
  cols={Đạt, Chưa đạt},
  data={36, 4; 44, 16}
}
Tổng số học sinh Nam (hàng 1): \StatRowTotal{id=bang_yt, row=1}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Tổng số học sinh Nam (hàng 1): 40.`
- **Giải phẫu hoạt động bên dưới:** Đọc `metrics_prop[row_total_1] = 36 + 4 = 40`.

---

### Lệnh 2: `\StatColTotal`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatColTotal{id=<tên_id>, col=<chỉ_số_cột>, round=<số>}`
- **`expl3` API:** `\faststats_get_col_total:nnn {#1: id} {#2: col_idx} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `col` (tùy chọn, mặc định `1`) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Trả về **tổng biên của cột thứ `col`**: $C_j = \sum_{i=1}^R O_{ij}$.
- **Chương trình Toán phổ thông VN:** Toán 12 (Tính tổng cột trong bảng thống kê 2 chiều).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Đọc `metrics_prop[col_total_<col>]`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastStats}
\begin{document}
\StatCreateContingency{
  id=bang_col,
  rows={Nam, Nữ},
  cols={Đạt, Chưa đạt},
  data={36, 4; 44, 16}
}
Tổng số học sinh Đạt (cột 1): \StatColTotal{id=bang_col, col=1}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Tổng số học sinh Đạt (cột 1): 80.`
- **Giải phẫu hoạt động bên dưới:** Đọc `metrics_prop[col_total_1] = 36 + 44 = 80`.

---

### Lệnh 3: `\StatCellAt`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCellAt{id=<tên_id>, row=<chỉ_số_hàng>, col=<chỉ_số_cột>, round=<số>}`
- **`expl3` API:** `\faststats_get_cell_at:nnnn {#1: id} {#2: row} {#3: col} {#4: round}` *(expandable)* và `:nnnnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `row` (mặc định `1`) | `col` (mặc định `1`) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Truy xuất giá trị ô quan sát $O_{ij}$ tại `(row, col)` trong ma trận bảng chéo, kết hợp với `\StatRowTotal` / `\StatColTotal` để viết công thức xác suất có điều kiện hoàn toàn tự động.
- **Chương trình Toán phổ thông VN:** Toán 12 (Lấy $n(A \cap B)$ từ bảng $2 \times 2$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Tính chỉ số phẳng `(row - 1) * cols + col` trên `matrix_fp_seq` trong $O(1)$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastStats}
\begin{document}
\StatCreateContingency{
  id=xs_dk,
  rows={Nam, Nữ},
  cols={Đạt, Chưa đạt},
  data={36, 4; 44, 16}
}
Số Nữ Chưa đạt (hàng 2, cột 2): \StatCellAt{id=xs_dk, row=2, col=2};
$P(\text{Đạt} \mid \text{Nam}) = \frac{\StatCellAt{id=xs_dk, row=1, col=1}}{\StatRowTotal{id=xs_dk, row=1}}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Số Nữ Chưa đạt (hàng 2, cột 2): 16; P(Đạt | Nam) = 36/40.`
- **Giải phẫu hoạt động bên dưới:** Đọc phần tử `(2-1)*2 + 2 = 4` (`16`) và `(1-1)*2 + 1 = 1` (`36`) từ `matrix_fp_seq`.

---

### Lệnh 4: `\StatExpectedCellAt`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatExpectedCellAt{id=<tên_id>, row=<chỉ_số_hàng>, col=<chỉ_số_cột>, round=<số>}`
- **`expl3` API:** `\faststats_get_expected_cell_at:nnnn {#1: id} {#2: row} {#3: col} {#4: round}` *(expandable)* và `:nnnnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `row` (mặc định `1`) | `col` (mặc định `1`) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Trả về **tần số kỳ vọng dưới giả thuyết độc lập** $E_{ij} = \frac{R_i \cdot C_j}{N}$ tại ô `(row, col)`.
- **Chương trình Toán phổ thông VN:** Kiểm tra hai biến cố $A$ và $B$ có độc lập trên mẫu thống kê hay không ($O_{ij}$ có gần $E_{ij}$ không).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Đọc `metrics_prop[expected_<row>_<col>]`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastStats}
\begin{document}
\StatCreateContingency{
  id=exp_c,
  rows={Nam, Nữ},
  cols={Đạt, Chưa đạt},
  data={36, 4; 44, 16}
}
Kỳ vọng ô (Nam, Đạt): $E_{11} = \StatExpectedCellAt{id=exp_c, row=1, col=1}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Kỳ vọng ô (Nam, Đạt): E_{11} = 32.`
- **Giải phẫu hoạt động bên dưới:** Tính $E_{11} = \frac{40 \times 80}{100} = 32$.

---

### Lệnh 5: `\StatChiSquare`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatChiSquare{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatChiSquare{<id>}`)*
- **`expl3` API:** `\faststats_get_chi_square:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **thống kê kiểm định độc lập Chi-bình phương**:
$$\chi^2 = \sum_{i=1}^R \sum_{j=1}^C \frac{(O_{ij} - E_{ij})^2}{E_{ij}}.$$
- **Chương trình Toán phổ thông VN:** Thống kê suy diễn / Đánh giá mức độ liên hệ giữa hai thuộc tính trong bảng chéo.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Nếu có ô kỳ vọng $E_{ij} = 0$ (hàng hoặc cột toàn số `0`), trả về `NaN`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastStats}
\begin{document}
\StatCreateContingency{
  id=chi_ex,
  rows={Nam, Nữ},
  cols={Đạt, Chưa đạt},
  data={36, 4; 44, 16}
}
Thống kê $\chi^2 = \StatChiSquare{id=chi_ex, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Thống kê \chi^2 = 4.17.`
- **Giải phẫu hoạt động bên dưới:** Cộng $\frac{(36-32)^2}{32} + \frac{(4-8)^2}{8} + \frac{(44-48)^2}{48} + \frac{(16-12)^2}{12} = 4.1666...$.

---

### Lệnh 6: `\StatCramersV`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCramersV{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatCramersV{<id>}`)*
- **`expl3` API:** `\faststats_get_cramers_v:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **hệ số liên hợp Cramér's $V \in [0, 1]$** đo độ mạnh của mối liên hệ giữa hai biến định tính trên bảng $R \times C$:
$$V = \sqrt{\frac{\chi^2}{N \cdot \min(R-1, C-1)}}.$$
- **Chương trình Toán phổ thông VN:** Đánh giá độ mạnh liên hệ chuẩn hóa trong $[0, 1]$ (không phụ thuộc cỡ mẫu $N$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Nếu bảng chỉ có 1 hàng hoặc 1 cột ($\min(R-1, C-1) = 0$) hoặc $\chi^2 = \text{NaN}$, trả về `NaN`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastStats}
\begin{document}
\StatCreateContingency{
  id=cv_b,
  rows={Nam, Nữ},
  cols={Đạt, Chưa đạt},
  data={36, 4; 44, 16}
}
Hệ số Cramér's $V = \StatCramersV{id=cv_b, round=4}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Hệ số Cramér's V = 0.2041.`
- **Giải phẫu hoạt động bên dưới:** Tính $\sqrt{4.1666... / (100 \times 1)} = 0.20412...$.

---

## TIỂU NHÓM 2.6B: CHUỖI THỜI GIAN & TĂNG TRƯỞNG (`type = series`, 3 LỆNH)

---

### Lệnh 7: `\StatGrowthAbs`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatGrowthAbs{id=<tên_id>, from=<i1>, to=<i2>, round=<số>}`
- **`expl3` API:** `\faststats_get_growth_abs:nnnn {#1: id} {#2: from_idx} {#3: to_idx} {#4: round}` *(expandable)* và `:nnnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset `series` | — |
| `from` | Tùy chọn | Chỉ số mốc đầu 1-based | `1` |
| `to` | Tùy chọn | Chỉ số mốc cuối 1-based | `2` |
| `round` | Tùy chọn | Số chữ số thập phân | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **mức tăng trưởng tuyệt đối** $\Delta v = v_{\text{to}} - v_{\text{from}}$ giữa hai mốc thời gian trong chuỗi.
- **Chương trình Toán phổ thông VN:** Toán 7–8 (Đọc biểu đồ đoạn thẳng: *"Từ năm 2021 đến 2024 tăng thêm bao nhiêu?"*).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Hỗ trợ tính giảm (trả về số âm nếu $v_{\text{to}} < v_{\text{from}}$).

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateSeries{id=dt, data={2021/100, 2022/125, 2023/150, 2024/200}}
Mức tăng 2021--2024 (mốc 1 đến mốc 4): \StatGrowthAbs{id=dt, from=1, to=4} tỷ.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Mức tăng 2021--2024 (mốc 1 đến mốc 4): 100 tỷ.`
- **Giải phẫu hoạt động bên dưới:** Tính `weights_fp_seq[4] - weights_fp_seq[1] = 200 - 100 = 100`.

---

### Lệnh 8: `\StatGrowthRate`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatGrowthRate{id=<tên_id>, from=<i1>, to=<i2>, round=<số>}`
- **`expl3` API:** `\faststats_get_growth_rate:nnnn {#1: id} {#2: from_idx} {#3: to_idx} {#4: round}` *(expandable)* và `:nnnnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `from` (mặc định `1`) | `to` (mặc định `2`) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **tốc độ tăng trưởng tương đối** $g = \frac{v_{\text{to}} - v_{\text{from}}}{v_{\text{from}}}$ giữa hai mốc thời gian.
- **Chương trình Toán phổ thông VN:** Toán 7–8 (Tính phần trăm tăng/giảm qua các giai đoạn trên biểu đồ đoạn thẳng).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Kết quả dạng thập phân (vd `0.25` tương ứng `25%`).
- **Edge Cases:** Nếu $|v_{\text{from}}| < 10^{-15}$, hàm expandable trả về `NaN` và biến thể `:nnnnN` phát lỗi `division-by-zero`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateSeries{id=gr, data={2021/100, 2022/125, 2023/150, 2024/200}}
Tỷ lệ tăng 2021--2022: \StatGrowthRate{id=gr, from=1, to=2}
(tức \fp_eval:n{100 * \StatGrowthRate{id=gr, from=1, to=2}}\%).
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Tỷ lệ tăng 2021--2022: 0.25 (tức 25%).`
- **Giải phẫu hoạt động bên dưới:** Tính `(125 - 100) / 100 = 0.25`.

---

### Lệnh 9: `\StatCAGR`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCAGR{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatCAGR{<id>}`)*
- **`expl3` API:** `\faststats_get_cagr:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **tốc độ tăng trưởng kép bình quân hằng kỳ (Compound Annual Growth Rate)**:
$$\text{CAGR} = \left(\frac{v_k}{v_1}\right)^{\frac{1}{k-1}} - 1.$$
- **Chương trình Toán phổ thông VN:** Toán 11–12 (Bài toán lãi kép, tăng trưởng dân số, tăng trưởng GDP bình quân giai đoạn).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Trả về dạng thập phân (ví dụ `0.2599` tương ứng `25.99%/năm`).
- **Edge Cases:** Yêu cầu $k \ge 2$, $v_1 > 0$ và $v_k \ge 0$; nếu không thỏa sẽ trả về `NaN`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateSeries{id=cagr_ex, data={2021/100, 2022/125, 2023/150, 2024/200}}
Tăng trưởng kép bình quân 2021--2024: $\text{CAGR} = \StatCAGR{id=cagr_ex, round=4}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Tăng trưởng kép bình quân 2021--2024: CAGR = 0.2599.`
- **Giải phẫu hoạt động bên dưới:** Tính $(200/100)^{1/3} - 1 = 0.259921...$ và lưu vào `metrics_prop[cagr]`.

---

## PHẦN KẾT LUẬN: BẢNG TRA CỨU NHANH (QUICK SELECTION MATRIX)

*"Khi nào dùng lệnh nào?" — Chọn đúng Getter bảng chéo & chuỗi trong 3 giây:*

| Kiểu dữ liệu | Đại lượng cần lấy | Khóa | Dùng lệnh nào? |
|---|---|---|---|
| `contingency` | Tổng hàng `row` / Tổng cột `col` | `id`, `row`/`col` | `\StatRowTotal`, `\StatColTotal` |
| `contingency` | Giá trị quan sát $O_{ij}$ / Kỳ vọng $E_{ij}$ | `id`, `row`, `col` | `\StatCellAt`, `\StatExpectedCellAt` |
| `contingency` | Kiểm định $\chi^2$ / Hệ số liên hợp Cramér's $V$ | `id`, `round` | `\StatChiSquare`, `\StatCramersV` |
| `series` | Mức tăng tuyệt đối $v_{\text{to}} - v_{\text{from}}$ | `id`, `from`, `to` | `\StatGrowthAbs` |
| `series` | Tốc độ tăng tương đối $(v_{\text{to}} - v_{\text{from}})/v_{\text{from}}$ | `id`, `from`, `to` | `\StatGrowthRate` |
| `series` | Tăng trưởng kép bình quân CAGR | `id`, `round` | `\StatCAGR` |
