# SỔ TAY HƯỚNG DẪN SỬ DỤNG THỰC TẾ `fastStats.sty`
## Phân hệ: Module 2 — Nhóm 2.5: Tương quan & Hồi quy Tuyến tính 2 Chiều (`type = bivariate`, 13 Getters)

- **Gói LaTeX3:** `fastStats.sty` (v1.0 Production — Headless Statistical & Probability Backend)
- **Đối tượng độc giả:** Giáo viên Toán THPT (Toán 10–12), tác giả sách và người soạn đề thi
- **Ngày biên soạn:** `2026-11-18`
- **File mã nguồn đối chiếu:** `module2/faststats-m2-getters.code.tex` (Dòng 1227–1350)
- **Phạm vi:** Đầy đủ **13 lệnh Getter Expandable**, chia làm 3 tiểu nhóm:
  - **Tiểu nhóm 2.5A:** Tham số Biên của Trục $X$ và Trục $Y$ (6 lệnh)
  - **Tiểu nhóm 2.5B:** Hiệp phương sai & Mức độ Tương quan Tuyến tính (4 lệnh)
  - **Tiểu nhóm 2.5C:** Phương trình Đường thẳng Hồi quy & Dự báo (3 lệnh)

---

## PHẦN MỞ ĐẦU: TỔNG QUAN & CÔNG THỨC BÌNH PHƯƠNG TỐI THIỂU

Khi đã nạp dữ liệu 2 chiều $(X, Y)$ bằng `\StatCreateBivariate`, `\StatCreateBivariateLists`, `\StatCreateBivariateWeighted` hoặc `\StatZipBivariate`, **Module 2 — Nhóm 2.5** tính sẵn toàn bộ các đặc trưng biên, hiệp phương sai, hệ số tương quan Pearson $r$, hệ số xác định $R^2$ và đường thẳng hồi quy tuyến tính bình phương tối thiểu $\hat{y} = a x + b$:
$$a = \frac{\sum w_i (x_i - \bar{x})(y_i - \bar{y})}{\sum w_i (x_i - \bar{x})^2}, \qquad b = \bar{y} - a \bar{x}, \qquad r = \frac{\text{Cov}(X, Y)}{s_X s_Y}.$$

### Quy ước chung của Nhóm 2.5
- **100% Expandable:** Toàn bộ 13 lệnh đều khả mở rộng (`\NewExpandableDocumentCommand` + `\cs_new:Npn`) và có biến thể gán biến `:nnN` / `:nnnN`.
- **Chế độ `mode` trên `VarX/VarY/SDX/SDY`:** Hỗ trợ cả `mode=sample` (mặc định, chia $N-1$) lẫn `mode=pop` (chia $N$). Ở tầng `expl3`, có cả chữ ký 3 đối số `:nnn` lẫn wrapper 2 đối số `:nn` (mặc định `sample`).

---

## TIỂU NHÓM 2.5A: THAM SỐ BIÊN CỦA TRỤC $X$ VÀ TRỤC $Y$ (6 LỆNH)

---

### Lệnh 1: `\StatMeanX`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatMeanX{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatMeanX{<id>}`)*
- **`expl3` API:** `\faststats_get_mean_x:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn, mặc định theo meta).

#### 2. Mục đích & Bối cảnh Ứng dụng
Trả về **giá trị trung bình của biến độc lập $X$**: $\bar{x} = \frac{1}{N}\sum w_i x_i$.
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Bước 1 khi lập đường thẳng hồi quy thực nghiệm $\hat{y} = ax + b$ đi qua trọng tâm $G(\bar{x}, \bar{y})$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Đọc `metrics_prop[mean_x]` trong $O(1)$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBivariate{id=xy1, data={(1;3), (2;5), (3;7), (4;9)}}
Trọng tâm mẫu: $\bar{x} = \StatMeanX{xy1}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Trọng tâm mẫu: \bar{x} = 2.5.`
- **Giải phẫu hoạt động bên dưới:** Đọc `metrics_prop[mean_x] = 2.5`.

---

### Lệnh 2: `\StatMeanY`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatMeanY{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatMeanY{<id>}`)*
- **`expl3` API:** `\faststats_get_mean_y:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Trả về **giá trị trung bình của biến phụ thuộc $Y$**: $\bar{y} = \frac{1}{N}\sum w_i y_i$.
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Tìm tung độ trọng tâm $G(\bar{x}, \bar{y})$ của đám mây điểm).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Đọc `metrics_prop[mean_y]` trong $O(1)$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBivariate{id=xy2, data={(1;3), (2;5), (3;7), (4;9)}}
Điểm trung tâm: $(\StatMeanX{xy2}; \StatMeanY{xy2})$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Điểm trung tâm: (2.5; 6).`
- **Giải phẫu hoạt động bên dưới:** Đọc `mean_x=2.5`, `mean_y=6`.

---

### Lệnh 3: `\StatVarX`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatVarX{id=<tên_id>, mode=<sample|pop>, round=<số>}`
- **`expl3` API:** `\faststats_get_var_x:nnn {#1: id} {#2: mode} {#3: round}` (kèm `:nnnN`) và wrapper `\faststats_get_var_x:nn {#1: id} {#2: round}` (kèm `:nnN`, mặc định `sample`).
- **Bảng từ điển khóa:** `id` (bắt buộc) | `mode` (`sample` | `pop`, mặc định `sample`) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **phương sai của biến $X$** ($\text{Var}(X)$) theo chế độ mẫu (`sample`, chia $N-1$) hoặc tổng thể (`pop`, chia $N$).
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Tính mẫu số $\text{Var}(X)$ trong công thức hệ số góc $a = \text{Cov}(X,Y)/\text{Var}(X)$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Nếu `mode=sample` và $N \le 1$, trả về `NaN`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBivariate{id=vx, data={(1;2), (2;4), (3;6), (4;8)}}
$\text{Var}_{\text{pop}}(X) = \StatVarX{id=vx, mode=pop}$,
$\text{Var}_{\text{sample}}(X) = \StatVarX{id=vx, mode=sample, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `\text{Var}_{\text{pop}}(X) = 1.25, \text{Var}_{\text{sample}}(X) = 1.67.`
- **Giải phẫu hoạt động bên dưới:** Đọc `var_x_pop` (`1.25`) hoặc `var_x_sample` (`5/3 = 1.666...`) từ `metrics_prop`.

---

### Lệnh 4: `\StatVarY`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatVarY{id=<tên_id>, mode=<sample|pop>, round=<số>}`
- **`expl3` API:** `\faststats_get_var_y:nnn` / `:nnnN` và wrapper `\faststats_get_var_y:nn` / `:nnN`.
- **Bảng từ điển khóa:** `id` (bắt buộc) | `mode` (`sample` | `pop`, mặc định `sample`) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **phương sai của biến $Y$** ($\text{Var}(Y)$).
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Đánh giá độ biến thiên của biến phụ thuộc $Y$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Giống `\StatVarX`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBivariate{id=vy, data={(1;2), (2;4), (3;6), (4;8)}}
$\text{Var}_{\text{pop}}(Y) = \StatVarY{id=vy, mode=pop}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `\text{Var}_{\text{pop}}(Y) = 5.`
- **Giải phẫu hoạt động bên dưới:** Đọc `metrics_prop[var_y_pop] = 5`.

---

### Lệnh 5: `\StatSDX`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatSDX{id=<tên_id>, mode=<sample|pop>, round=<số>}`
- **`expl3` API:** `\faststats_get_sd_x:nnn` / `:nnnN` và wrapper `\faststats_get_sd_x:nn` / `:nnN`.
- **Bảng từ điển khóa:** `id` (bắt buộc) | `mode` (`sample` | `pop`, mặc định `sample`) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **độ lệch chuẩn của biến $X$** ($s_X$ hoặc $\sigma_X$).
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Dùng trong mẫu số hệ số tương quan $r = \text{Cov}/(s_X s_Y)$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Luôn là $\sqrt{\text{Var}(X)}$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBivariate{id=sdx, data={(1;2), (2;4), (3;6), (4;8)}}
$\sigma_X = \StatSDX{id=sdx, mode=pop, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `\sigma_X = 1.12.`
- **Giải phẫu hoạt động bên dưới:** Đọc `sd_x_pop = \sqrt{1.25} = 1.11803...`.

---

### Lệnh 6: `\StatSDY`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatSDY{id=<tên_id>, mode=<sample|pop>, round=<số>}`
- **`expl3` API:** `\faststats_get_sd_y:nnn` / `:nnnN` và wrapper `\faststats_get_sd_y:nn` / `:nnN`.
- **Bảng từ điển khóa:** `id` (bắt buộc) | `mode` (`sample` | `pop`, mặc định `sample`) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **độ lệch chuẩn của biến $Y$** ($s_Y$ hoặc $\sigma_Y$).
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Đánh giá mức độ phân tán của biến phụ thuộc $Y$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Luôn là $\sqrt{\text{Var}(Y)}$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBivariate{id=sdy, data={(1;2), (2;4), (3;6), (4;8)}}
$\sigma_Y = \StatSDY{id=sdy, mode=pop, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `\sigma_Y = 2.24.`
- **Giải phẫu hoạt động bên dưới:** Đọc `sd_y_pop = \sqrt{5} = 2.23606...`.

---

## TIỂU NHÓM 2.5B: HIỆP PHƯƠNG SAI & MỨC ĐỘ TƯƠNG QUAN TUYẾN TÍNH (4 LỆNH)

---

### Lệnh 7: `\StatCovPop`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCovPop{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatCovPop{<id>}`)*
- **`expl3` API:** `\faststats_get_cov_pop:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **hiệp phương sai tổng thể** $\text{Cov}_{\text{pop}}(X, Y) = \frac{1}{N} \sum w_i (x_i - \bar{x})(y_i - \bar{y})$.
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Xác định chiều tương quan đồng biến $>0$ hay nghịch biến $<0$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Đọc `metrics_prop[cov_pop]`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBivariate{id=covp, data={(1;2), (2;4), (3;6), (4;8)}}
$\text{Cov}_{\text{pop}}(X, Y) = \StatCovPop{covp}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `\text{Cov}_{\text{pop}}(X, Y) = 2.5.`
- **Giải phẫu hoạt động bên dưới:** Tính $\frac{1}{4}\sum (x_i - 2.5)(y_i - 5) = 2.5$.

---

### Lệnh 8: `\StatCovSample`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCovSample{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatCovSample{<id>}`)*
- **`expl3` API:** `\faststats_get_cov_sample:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **hiệp phương sai mẫu hiệu chỉnh** $\text{Cov}(X, Y) = \frac{1}{N - 1} \sum w_i (x_i - \bar{x})(y_i - \bar{y})$.
- **Chương trình Toán phổ thông VN:** Thống kê hai chiều mẫu hiệu chỉnh (`COVARIANCE.S`).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Trả về `NaN` nếu $N \le 1$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBivariate{id=covs, data={(1;2), (2;4), (3;6), (4;8)}}
$\text{Cov}_{\text{sample}}(X, Y) = \StatCovSample{id=covs, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `\text{Cov}_{\text{sample}}(X, Y) = 3.33.`
- **Giải phẫu hoạt động bên dưới:** Tính $10 / 3 = 3.3333...$.

---

### Lệnh 9: `\StatPearsonR`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatPearsonR{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatPearsonR{<id>}`)*
- **`expl3` API:** `\faststats_get_pearson_r:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **hệ số tương quan tuyến tính Pearson** $r \in [-1, 1]$ đo mức độ chặt chẽ của mối liên hệ tuyến tính giữa $X$ và $Y$.
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Đánh giá tương quan mạnh/yếu/thuận/nghịch qua $|r|$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Nếu $\text{Var}(X) = 0$ hoặc $\text{Var}(Y) = 0$, trả về `NaN`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBivariate{id=pr, data={(1;2.1), (2;3.9), (3;6.2), (4;7.8)}}
Hệ số tương quan: $r = \StatPearsonR{id=pr, round=4}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Hệ số tương quan: r = 0.9983.`
- **Giải phẫu hoạt động bên dưới:** Đọc `metrics_prop[pearson_r]`.

---

### Lệnh 10: `\StatRSquared`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatRSquared{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatRSquared{<id>}`)*
- **`expl3` API:** `\faststats_get_r_squared:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **hệ số xác định $R^2 = r^2 \in [0, 1]$**, cho biết tỷ lệ phần trăm biến thiên của $Y$ được giải thích bởi mô hình hồi quy tuyến tính theo $X$.
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Đánh giá độ phù hợp của đường thẳng hồi quy tuyến tính).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Trả về `NaN` nếu $r = \text{NaN}$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBivariate{id=rsq, data={(1;2.1), (2;3.9), (3;6.2), (4;7.8)}}
$R^2 = \StatRSquared{id=rsq, round=4}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `R^2 = 0.9966.`
- **Giải phẫu hoạt động bên dưới:** Đọc `metrics_prop[r_squared] = r^2`.

---

## TIỂU NHÓM 2.5C: PHƯƠNG TRÌNH ĐƯỜNG THẲNG HỒI QUY & DỰ BÁO (3 LỆNH)

---

### Lệnh 11: `\StatRegSlope`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatRegSlope{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatRegSlope{<id>}`)*
- **`expl3` API:** `\faststats_get_reg_slope:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **hệ số góc $a$** của đường thẳng hồi quy $\hat{y} = a x + b$.
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Tìm độ dốc của đường thẳng hồi quy thực nghiệm).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Nếu $\text{Var}(X) = 0$ (tất cả $x_i$ bằng nhau), trả về `NaN`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBivariate{id=reg1, data={(1;3), (2;5), (3;7)}}
Hệ số góc: $a = \StatRegSlope{reg1}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Hệ số góc: a = 2.`
- **Giải phẫu hoạt động bên dưới:** Đọc `metrics_prop[reg_slope] = cov_pop / var_x_pop = 2`.

---

### Lệnh 12: `\StatRegIntercept`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatRegIntercept{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatRegIntercept{<id>}`)*
- **`expl3` API:** `\faststats_get_reg_intercept:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **hệ số tự do (tung độ gốc) $b = \bar{y} - a\bar{x}$** của đường thẳng hồi quy $\hat{y} = a x + b$.
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Viết hoàn chỉnh phương trình đường thẳng hồi quy $\hat{y} = ax + b$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Trả về `NaN` nếu `reg_slope = NaN`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBivariate{id=reg2, data={(1;3), (2;5), (3;7)}}
Đường hồi quy: $\hat{y} = \StatRegSlope{reg2}x + \StatRegIntercept{reg2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Đường hồi quy: \hat{y} = 2x + 1.`
- **Giải phẫu hoạt động bên dưới:** Tính $b = 5 - 2 \cdot 2 = 1$ vào `metrics_prop[reg_intercept]`.

---

### Lệnh 13: `\StatPredictY`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatPredictY{id=<tên_id>, x=<giá_trị_x>, round=<số>}`
- **`expl3` API:** `\faststats_get_predict_y:nnn {#1: id} {#2: x} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset `bivariate` | — |
| `x` | Tùy chọn | Giá trị đầu vào $x_0$ cần dự báo | `0` |
| `round` | Tùy chọn | Số chữ số thập phân | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính trực tiếp **giá trị dự báo $\hat{y}(x_0) = a x_0 + b$** theo mô hình hồi quy tuyến tính (dùng **độ chính xác thô 16 chữ số** của $a, b$ trước khi làm tròn kết quả cuối, tránh sai số tích lũy).
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Bài toán thực tế dự báo doanh thu/chiều cao/điểm thi tại một mốc $x_0$ mới).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Nếu mô hình suy biến ($\text{Var}(X) = 0$), trả về `NaN`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBivariate{id=pred, data={(1;3), (2;5), (3;7), (4;9)}}
Dự báo tại $x = 5.5$: $\hat{y}(5.5) = \StatPredictY{id=pred, x=5.5}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Dự báo tại x = 5.5: \hat{y}(5.5) = 12.`
- **Giải phẫu hoạt động bên dưới:** Tính `2 * 5.5 + 1 = 12` từ `reg_slope` và `reg_intercept` thô trong `metrics_prop`.

---

## PHẦN KẾT LUẬN: BẢNG TRA CỨU NHANH (QUICK SELECTION MATRIX)

*"Khi nào dùng lệnh nào?" — Chọn đúng Getter 2 chiều trong 3 giây:*

| Đại lượng cần tính | Khóa | Dùng lệnh nào? |
|---|---|---|
| Trung bình $\bar{x}$, $\bar{y}$ | `id`, `round` | `\StatMeanX`, `\StatMeanY` |
| Phương sai trục $X$, $Y$ (`sample` \| `pop`) | `id`, `mode`, `round` | `\StatVarX`, `\StatVarY` |
| Độ lệch chuẩn trục $X$, $Y$ (`sample` \| `pop`) | `id`, `mode`, `round` | `\StatSDX`, `\StatSDY` |
| Hiệp phương sai tổng thể / mẫu | `id`, `round` | `\StatCovPop`, `\StatCovSample` |
| Hệ số tương quan Pearson $r$ / Hệ số xác định $R^2$ | `id`, `round` | `\StatPearsonR`, `\StatRSquared` |
| Hệ số góc $a$ / Hệ số tự do $b$ đường hồi quy | `id`, `round` | `\StatRegSlope`, `\StatRegIntercept` |
| Dự báo $\hat{y}(x_0) = ax_0 + b$ | `id`, `x`, `round` | `\StatPredictY` |
