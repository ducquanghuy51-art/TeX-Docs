# SỔ TAY HƯỚNG DẪN SỬ DỤNG THỰC TẾ `fastStats.sty`
## Phân hệ: Module 2 — Nhóm 2.7: Truy xuất Lô, Biểu thức Inline & Symbolic Steps (6 Lệnh)

- **Gói LaTeX3:** `fastStats.sty` (v1.0 Production — Headless Statistical & Probability Backend)
- **Đối tượng độc giả:** Giáo viên Toán THCS/THPT, tác giả sách giải chi tiết, người soạn lời giải tự luận tự động bằng LaTeX
- **Ngày biên soạn:** `2026-11-18`
- **File mã nguồn đối chiếu:** `module2/faststats-m2-getters.code.tex` (Dòng 643–1052)
- **Phạm vi:** Đầy đủ **6 lệnh Expandable** thuộc Nhóm 2.7, chia làm 2 tiểu nhóm:
  - **Tiểu nhóm 2.7A:** Truy xuất Lô Nhiều Chỉ số (1 lệnh: `\StatGetMetrics`)
  - **Tiểu nhóm 2.7B:** Xuất Biểu thức Thế số Inline & Symbolic Steps (5 lệnh: `\StatExprMean`, `\StatExprVarPop`, `\StatExprMedian`, `\StatExprQuartile`, `\StatExportSymbolicSteps`)

---

## PHẦN MỞ ĐẦU: TỔNG QUAN & GIÁ TRỊ SƯ PHẠM CỦA BIỂU THỨC THẾ SỐ

Khi viết lời giải tự luận cho bài toán thống kê trong SGK hoặc đề thi, giáo viên không chỉ cần đáp số cuối cùng (`\StatMean = 7.5`), mà còn cần **dòng trình bày thay số chi tiết** như:
$$\bar{x} = \frac{5 \cdot 2 + 7 \cdot 4 + 9 \cdot 4}{10} = 7.4 \quad \text{hoặc} \quad Q_1 = 10 + \frac{\frac{40}{4} - 6}{14} \cdot 15 \approx 14.29.$$

**Module 2 — Nhóm 2.7** sinh tự động các biểu thức LaTeX thay số chưa rút gọn này hoàn toàn **Expandable** (`\NewExpandableDocumentCommand` + `\cs_new:Npn`), giúp bạn viết lời giải tự luận chuẩn SGK mà không phải gõ tay từng phân số!

---

## TIỂU NHÓM 2.7A: TRUY XUẤT LÔ NHIỀU CHỈ SỐ (1 LỆNH)

---

### Lệnh 1: `\StatGetMetrics`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatGetMetrics{id=<tên_id>, keys={<k1, k2, ...>}, round=<số>}`
- **`expl3` API:** `\faststats_get_metrics:nnn {#1: id} {#2: keys_clist} {#3: round}` *(expandable)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `keys` | Bắt buộc | `clist` tên các khóa trong `metrics_prop` (vd `n, mean, median, iqr, sd_pop`) | — |
| `round` | Tùy chọn | Số chữ số thập phân | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Lấy cùng lúc **nhiều chỉ số thống kê** chỉ trong một lần gọi lệnh, trả về dạng danh sách cách nhau bởi dấu phẩy (rất tiện để lưu vào bảng đáp án trắc nghiệm hoặc kiểm tra nhanh nhiều chỉ số).
- **Chương trình Toán phổ thông VN:** Toán 10–12 (In nhanh bộ tóm tắt 5 số hoặc bảng tổng hợp `n, mean, median, q1, q3, sd_pop`).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Tên khóa trong `keys` phải đúng tên khóa nội bộ (`n`, `mean`, `median`, `q1`, `q3`, `iqr`, `var_pop`, `sd_pop`, `var_sample`, `sd_sample`...). Nếu một khóa không tồn tại sẽ trả về phần tử rỗng tại vị trí đó.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=diem_lop, values={5, 6, 7, 8, 9, 10}}
Tóm tắt ($n, \bar{x}, M_e, \sigma$):
\StatGetMetrics{id=diem_lop, keys={n, mean, median, sd_pop}, round=2}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Tóm tắt (n, \bar{x}, M_e, \sigma): 6, 7.5, 7.5, 1.71.`
- **Giải phẫu hoạt động bên dưới:** Đệ quy expandable qua `keys`, tra cứu `metrics_prop` và định dạng từng giá trị qua `\__faststats_format_fp:nnn`.

---

## TIỂU NHÓM 2.7B: BIỂU THỨC THẾ SỐ INLINE & SYMBOLIC STEPS (5 LỆNH)

---

### Lệnh 2: `\StatExprMean`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatExprMean{id=<tên_id>}` *(hỗ trợ shorthand `\StatExprMean{<id>}`)*
- **`expl3` API:** `\faststats_expr_mean:n {#1: id}` *(expandable)*
- **Bảng từ điển khóa:** `id` (bắt buộc).

#### 2. Mục đích & Bối cảnh Ứng dụng
Sinh tự động **biểu thức toán học LaTeX thay số cho Số trung bình cộng** $\frac{x_1 \cdot n_1 + x_2 \cdot n_2 + \dots}{N}$ (đối với `grouped` tự dùng giá trị đại diện $c_i$) để đặt thẳng vào môi trường toán `$ ... $` trước dấu `= \StatMean{...}`.
- **Chương trình Toán phổ thông VN:** Toán 7, 10, 11 (Trình bày bước thay số tính $\bar{x}$ trong bài giải tự luận).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Kết quả chứa lệnh `\frac{...}{...}` nên **phải đặt trong chế độ toán** (`$ ... $` hoặc `\[ ... \]`).
- **Edge Cases:** Các giá trị âm được tự động bọc ngoặc `(-x_i)` để biểu thức toán học đúng chuẩn sư phạm.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateFreq{id=ex_m, data={5/2, 7/5, 9/3}}
$\bar{x} = \StatExprMean{ex_m} = \StatMean{ex_m}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** $\bar{x} = \dfrac{5 \cdot 2 + 7 \cdot 5 + 9 \cdot 3}{10} = 7.2$.
- **Giải phẫu hoạt động bên dưới:** Duyệt `values_fp_seq` và `weights_fp_seq`, tạo chuỗi `\frac{...}{N}` thuần túy expandable.

---

### Lệnh 3: `\StatExprVarPop`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatExprVarPop{id=<tên_id>}` *(hỗ trợ shorthand `\StatExprVarPop{<id>}`)*
- **`expl3` API:** `\faststats_expr_var_pop:n {#1: id}` *(expandable)*
- **Bảng từ điển khóa:** `id` (bắt buộc).

#### 2. Mục đích & Bối cảnh Ứng dụng
Sinh tự động **biểu thức LaTeX thay số cho Phương sai tổng thể (chuẩn SGK)** $\frac{\sum n_i (x_i - \bar{x})^2}{N}$ để hiển thị bước trung gian trước kết quả `\StatVarPop{...}`.
- **Chương trình Toán phổ thông VN:** Toán 10 & Toán 12 (Trình bày bước thay số tính phương sai $s^2$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Phải đặt trong môi trường toán (`$ ... $` hoặc `\[ ... \]`).
- **Edge Cases:** Hỗ trợ cả `raw`, `freq` và `grouped` (tự lấy $c_i$ thay cho $x_i$).

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=ex_v, values={2, 4, 6}}
$s^2 = \StatExprVarPop{ex_v} = \StatVarPop{id=ex_v, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** $s^2 = \dfrac{(2 - 4)^2 + (4 - 4)^2 + (6 - 4)^2}{3} = 2.67$.
- **Giải phẫu hoạt động bên dưới:** Kết hợp `values_fp_seq` và `mean` từ `metrics_prop` thành biểu thức `\frac{...}{N}`.

---

### Lệnh 4: `\StatExprMedian`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatExprMedian{id=<tên_id>}` *(hỗ trợ shorthand `\StatExprMedian{<id>}`)*
- **`expl3` API:** `\faststats_expr_median:n {#1: id}` *(expandable)*
- **Bảng từ điển khóa:** `id` (bắt buộc).

#### 2. Mục đích & Bối cảnh Ứng dụng
Sinh tự động **biểu thức thay số cho Trung vị $M_e$** (với `grouped` là công thức nội suy SGK Toán 11: $u_m + \frac{\frac{N}{2} - C}{n_m}\cdot h_m$).
- **Chương trình Toán phổ thông VN:** Toán 11 (Trình bày bước thay số công thức Trung vị của mẫu ghép nhóm).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Đặt trong môi trường toán `$ ... $`.
- **Edge Cases:** Với `grouped`, tự động xác định đúng nhóm chứa trung vị $m$ và điền $u_m, N, C, n_m, h_m$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedUniform{id=ex_med, start=0, width=10, weights={4, 12, 14, 10}}
$M_e = \StatExprMedian{ex_med} = \StatMedian{id=ex_med, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** $M_e = 20 + \dfrac{\frac{40}{2} - 16}{14} \cdot 10 = 22.86$.
- **Giải phẫu hoạt động bên dưới:** Gọi `\__faststats_expr_quantile_grouped:nnn {#1} { 2 } { 4 }` tìm lớp thứ 3 (`[20;30)`), điền $u_m=20, C=16, n_m=14, h_m=10$.

---

### Lệnh 5: `\StatExprQuartile`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatExprQuartile{id=<tên_id>, r=<1|2|3>}` *(cũng hỗ trợ khóa `q=<1|2|3>`)*
- **`expl3` API:** `\faststats_expr_quartile:nn {#1: id} {#2: r}` *(expandable)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `r` / `q` | Tùy chọn | Bậc tứ phân vị `1`, `2`, hoặc `3` | `2` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Sinh tự động **biểu thức thay số cho Tứ phân vị $Q_r$ ($r \in \{1, 2, 3\}$)**, đặc biệt hữu ích với mẫu ghép nhóm Toán 11 khi cần viết đủ cả 3 công thức $Q_1, Q_2, Q_3$ trong bài giải.
- **Chương trình Toán phổ thông VN:** Toán 11–12 (Giải chi tiết bài toán tìm $Q_1, Q_2, Q_3$ của mẫu ghép nhóm).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Đặt trong môi trường toán `$ ... $`.
- **Edge Cases:** Hỗ trợ cả `r=...` lẫn `q=...` (nếu truyền cả hai, ưu tiên `r`).

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedUniform{id=ex_q, start=10, width=5, weights={5, 10, 15, 10}}
$Q_1 = \StatExprQuartile{id=ex_q, r=1} = \StatQuartile{id=ex_q, r=1, round=2}$,\\
$Q_3 = \StatExprQuartile{id=ex_q, r=3} = \StatQuartile{id=ex_q, r=3, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > $Q_1 = 15 + \dfrac{\frac{40}{4} - 5}{10} \cdot 5 = 17.5$,
  > $Q_3 = 20 + \dfrac{\frac{3\cdot 40}{4} - 15}{15} \cdot 5 = 25$.
- **Giải phẫu hoạt động bên dưới:** Tự động tính chỉ số lớp chứa $rN/4$, xuất biểu thức nội suy tương ứng.

---

### Lệnh 6: `\StatExportSymbolicSteps`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatExportSymbolicSteps{id=<tên_id>, key=<chỉ_số>, format=<raw|latex>, round=<số>}`
- **`expl3` API:** `\faststats_export_symbolic_steps:nnnn {#1: id} {#2: key} {#3: format} {#4: round}` *(expandable)* và `:nnnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `key` | Bắt buộc | Tên chỉ số cần xuất bước tính (`mean`, `var_pop`, `median`, `q1`, `q2`, `q3`, `mode`) | — |
| `format` | Tùy chọn | `raw` (dạng text ASCII `(a+b)/n`) \| `latex` (dạng `\frac{a+b}{n}`) | `raw` |
| `round` | Tùy chọn | Số chữ số thập phân khi định dạng số trong biểu thức | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Cung cấp một **cổng xuất thống nhất** cho mọi biểu thức thay số (cả dạng văn bản `raw` để kiểm thử/log lẫn dạng `latex` đẹp để in ra PDF, đồng thời hỗ trợ tham số `round` trong từng số hạng).
- **Chương trình Toán phổ thông VN:** Sinh lời giải chi tiết tự động cho cả `mean`, `var_pop`, `median`, `q1`, `q3`, `mode` chỉ qua một giao diện đồng nhất.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Chú ý khóa mặc định là `format=raw`! Khi muốn chèn vào công thức LaTeX đẹp có `\frac`, hãy truyền rõ `format=latex`.
- **Edge Cases:** Expandable 100%, có biến thể `:nnnnN` cho lập trình `expl3`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateFreq{id=sym, data={4/2, 6/5, 8/3}}
Dạng LaTeX: $\bar{x} = \StatExportSymbolicSteps{id=sym, key=mean, format=latex} = \StatMean{sym}$.\\
Dạng văn bản: \texttt{\StatExportSymbolicSteps{id=sym, key=mean, format=raw}}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Dạng LaTeX: $\bar{x} = \dfrac{4 \cdot 2 + 6 \cdot 5 + 8 \cdot 3}{10} = 6.2$.
  > Dạng văn bản: `(4*2 + 6*5 + 8*3) / 10`.
- **Giải phẫu hoạt động bên dưới:** Nhánh `str_case` theo `key` (`mean`/`var_pop`/`median`/`q1`..`q3`/`mode`), định dạng từng số hạng qua `round` và xuất theo `format`.

---

## PHẦN KẾT LUẬN: BẢNG TRA CỨU NHANH (QUICK SELECTION MATRIX)

*"Khi nào dùng lệnh nào?" — Chọn đúng lệnh xuất biểu thức trong 3 giây:*

| Bạn cần làm gì? | Khóa chính | Dùng lệnh nào? |
|---|---|---|
| Lấy nhiều chỉ số cùng lúc thành 1 danh sách | `id`, `keys`, `round` | `\StatGetMetrics` |
| Xuất công thức thay số $\bar{x}$ (đặt trong `$...$`) | `id` | `\StatExprMean` |
| Xuất công thức thay số phương sai $\sigma^2$ (đặt trong `$...$`) | `id` | `\StatExprVarPop` |
| Xuất công thức thay số trung vị $M_e$ (đặt trong `$...$`) | `id` | `\StatExprMedian` |
| Xuất công thức thay số tứ phân vị $Q_r$ (đặt trong `$...$`) | `id`, `r` (`1\|2\|3`) | `\StatExprQuartile` |
| Cổng xuất tổng quát hỗ trợ `format=raw\|latex` & `round` | `id`, `key`, `format`, `round` | `\StatExportSymbolicSteps` |
