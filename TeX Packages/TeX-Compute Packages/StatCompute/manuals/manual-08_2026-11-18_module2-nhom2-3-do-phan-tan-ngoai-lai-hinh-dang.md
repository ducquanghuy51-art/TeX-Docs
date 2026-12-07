# SỔ TAY HƯỚNG DẪN SỬ DỤNG THỰC TẾ `fastStats.sty`
## Phân hệ: Module 2 — Nhóm 2.3: Thước đo Độ phân tán, Ngoại lai & Hình dạng Phân phối (22 Getters)

- **Gói LaTeX3:** `fastStats.sty` (v1.0 Production — Headless Statistical & Probability Backend)
- **Đối tượng độc giả:** Giáo viên Toán THPT (Toán 10–12), tác giả sách và người soạn đề thi Chương trình GDPT 2018
- **Ngày biên soạn:** `2026-11-18`
- **File mã nguồn đối chiếu:** `module2/faststats-m2-getters.code.tex` (Dòng 528–608)
- **Phạm vi:** Đầy đủ **22 lệnh Getter Expandable**, chia làm 5 tiểu nhóm:
  - **Tiểu nhóm 2.3A:** Cực trị, Khoảng biến thiên & Khoảng tứ phân vị (5 lệnh)
  - **Tiểu nhóm 2.3B:** Phát hiện Giá trị Bất thường / Ngoại lai (5 lệnh)
  - **Tiểu nhóm 2.3C:** Tổng đại lượng & Độ lệch Tuyệt đối Trung bình (4 lệnh)
  - **Tiểu nhóm 2.3D:** Phương sai, Độ lệch chuẩn, Sai số chuẩn & Hệ số biến thiên (6 lệnh)
  - **Tiểu nhóm 2.3E:** Hình dạng Phân phối — Skewness & Kurtosis (2 lệnh)

---

## PHẦN MỞ ĐẦU: TỔNG QUAN & PHÂN BIỆT PHƯƠNG SAI TỔNG THỂ VS MẪU

Trong Chương trình Toán phổ thông Việt Nam (Toán 10 & Toán 12):
- **Toán 10 & 12 (SGK KNTT, CTST, Cánh diều)** chủ yếu định nghĩa phương sai $s^2 = \frac{1}{n}\sum n_i(x_i - \bar{x})^2$ (chia cho $n$ — tương ứng **`\StatVarPop`**, **`\StatSDPop`**), nhưng một số tài liệu chuyên đề và phần mềm (Excel `VAR.S`, máy tính cầm tay $s_{n-1}$) dùng phương sai mẫu hiệu chỉnh không chệch (chia cho $n-1$ — tương ứng **`\StatVarSample`**, **`\StatSDSample`**).
- `fastStats.sty` cung cấp **cả hai** bộ lệnh rõ ràng và tính sẵn trong `metrics_prop` ngay khi khởi tạo, giúp bạn không bao giờ nhầm lẫn giữa mẫu ($n-1$) và tổng thể ($n$).

### Quy ước chung của Nhóm 2.3
- **100% Expandable:** Toàn bộ 22 lệnh đều dùng được trong `\fp_eval:n`, `\edef`, và có biến thể setter `:nnN` / `:nnnN`.
- **Shorthand `{<id>}`:** 21/22 lệnh (trừ `\StatCV` khi cần truyền `mode`) đều hỗ trợ gọi tắt `\StatRange{id}` thay cho `\StatRange{id=id}`.

---

## TIỂU NHÓM 2.3A: CỰC TRỊ, KHOẢNG BIẾN THIÊN & KHOẢNG TỨ PHÂN VỊ (5 LỆNH)

---

### Lệnh 1: `\StatMin`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatMin{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatMin{<id>}`)*
- **`expl3` API:** `\faststats_get_min:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn, mặc định theo meta).

#### 2. Mục đích & Bối cảnh Ứng dụng
Trả về **giá trị nhỏ nhất $\min$** của mẫu (hoặc đầu mút trái $a_1$ của nhóm đầu tiên nếu là `grouped`).
- **Chương trình Toán phổ thông VN:** Toán 10 & 12 (Tìm giá trị nhỏ nhất, tính khoảng biến thiên $R$, vẽ biểu đồ hộp).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Với `grouped`, trả về $a_1$ (đầu mút trái lớp đầu) đúng chuẩn SGK Toán 12.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=diem_10, values={4.5, 6.0, 7.5, 8.0, 9.5}}
Điểm thấp nhất: \StatMin{diem_10}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Điểm thấp nhất: 4.5.`
- **Giải phẫu hoạt động bên dưới:** Đọc `metrics_prop[min]` (`4.5`).

---

### Lệnh 2: `\StatMax`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatMax{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatMax{<id>}`)*
- **`expl3` API:** `\faststats_get_max:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn, mặc định theo meta).

#### 2. Mục đích & Bối cảnh Ứng dụng
Trả về **giá trị lớn nhất $\max$** của mẫu (hoặc đầu mút phải $b_k$ của nhóm cuối cùng nếu là `grouped`).
- **Chương trình Toán phổ thông VN:** Toán 10 & 12 (Xác định giá trị lớn nhất, biên trên khoảng biến thiên).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Với `grouped`, trả về $b_k$ đúng chuẩn SGK Toán 12.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedUniform{id=g_m, start=10, width=5, weights={2, 8, 5}}
Giá trị nhỏ nhất $a_1 = \StatMin{g_m}$, lớn nhất $b_k = \StatMax{g_m}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Giá trị nhỏ nhất a_1 = 10, lớn nhất b_k = 25.`
- **Giải phẫu hoạt động bên dưới:** Đọc `metrics_prop[min] = 10`, `metrics_prop[max] = 25`.

---

### Lệnh 3: `\StatRange`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatRange{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatRange{<id>}`)*
- **`expl3` API:** `\faststats_get_range:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn, mặc định theo meta).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **khoảng biến thiên $R = \max - \min$** (với `grouped` là $b_k - a_1$).
- **Chương trình Toán phổ thông VN:** Toán 10 & Toán 12 (KNTT Chương III, CTST Chương III, Cánh diều Chương III: Khoảng biến thiên của mẫu số liệu ghép nhóm).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Nếu mọi phần tử bằng nhau, trả về `0`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedUniform{id=r_g, start=150, width=5, weights={3, 7, 12, 8}}
Khoảng biến thiên: $R = \StatRange{r_g}$ cm.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Khoảng biến thiên: R = 20 cm.`
- **Giải phẫu hoạt động bên dưới:** Tính `170 - 150 = 20` và lưu `metrics_prop[range]`.

---

### Lệnh 4: `\StatIQR`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatIQR{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatIQR{<id>}`)*
- **`expl3` API:** `\faststats_get_iqr:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn, mặc định theo meta).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **khoảng tứ phân vị $\Delta_Q = Q_3 - Q_1$**, thước đo độ phân tán ổn định không bị ảnh hưởng bởi giá trị ngoại lai.
- **Chương trình Toán phổ thông VN:** Toán 10 & Toán 12 (Tính $\Delta_Q$ cho cả mẫu rời rạc và mẫu ghép nhóm).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Giá trị $\Delta_Q$ phụ thuộc vào `quantile_method` (mặc định `legacy` chuẩn SGK VN).
- **Edge Cases:** Tự động cập nhật khi gọi `\StatSetMeta{..., quantile_method=...}`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=iqr_ex, values={2, 4, 5, 7, 9, 10, 14}}
$Q_1 = \StatQuartile{id=iqr_ex, r=1}$, $Q_3 = \StatQuartile{id=iqr_ex, r=3}$,
Khoảng tứ phân vị: $\Delta_Q = \StatIQR{iqr_ex}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `$Q_1 = 4$, $Q_3 = 10$, Khoảng tứ phân vị: \Delta_Q = 6.`
- **Giải phẫu hoạt động bên dưới:** Tính `q3 - q1 = 10 - 4 = 6` vào `metrics_prop[iqr]`.

---

### Lệnh 5: `\StatQuartileCoeff`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatQuartileCoeff{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatQuartileCoeff{<id>}`)*
- **`expl3` API:** `\faststats_get_quartile_coeff:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn, mặc định theo meta).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **hệ số tứ phân vị** (Coefficient of Quartile Dispersion) $V_Q = \frac{Q_3 - Q_1}{Q_3 + Q_1}$, dùng để so sánh độ phân tán tương đối của 50% dữ liệu trung tâm giữa hai mẫu có đơn vị hoặc quy mô khác nhau.
- **Chương trình Toán phổ thông VN:** Toán 10–12 Chuyên đề / Bồi dưỡng HSG (so sánh độ ổn định theo phân vị).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Nếu $Q_3 + Q_1 = 0$, trả về `NaN`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=qc, values={10, 12, 14, 16, 18, 20, 22}}
Hệ số tứ phân vị: \StatQuartileCoeff{id=qc, round=3}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Hệ số tứ phân vị: 0.25.`
- **Giải phẫu hoạt động bên dưới:** Tính $(20 - 12) / (20 + 12) = 8 / 32 = 0.25$.

---

## TIỂU NHÓM 2.3B: PHÁT HIỆN GIÁ TRỊ BẤT THƯỜNG / NGOẠI LAI (5 LỆNH)

---

### Lệnh 6: `\StatLowerFence`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatLowerFence{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatLowerFence{<id>}`)*
- **`expl3` API:** `\faststats_get_lower_fence:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn, mặc định theo meta).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **ngưỡng dưới (hàng rào Tukey dưới)** $F_L = Q_1 - 1.5 \cdot \Delta_Q$; mọi giá trị $< F_L$ đều bị coi là ngoại lai dưới.
- **Chương trình Toán phổ thông VN:** Toán 10 (Phát hiện giá trị bất thường bằng khoảng tứ phân vị).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Dùng chuẩn `1.5 * IQR` đúng SGK Toán 10.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=fence_ex, values={1, 10, 11, 12, 13, 14, 15, 30}}
Ngưỡng dưới: $Q_1 - 1.5\Delta_Q = \StatLowerFence{fence_ex}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Ngưỡng dưới: Q_1 - 1.5\Delta_Q = 4.5.`
- **Giải phẫu hoạt động bên dưới:** $Q_1 = 10.5$, $Q_3 = 14.5$, $\text{IQR} = 4 \implies 10.5 - 6 = 4.5$.

---

### Lệnh 7: `\StatUpperFence`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatUpperFence{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatUpperFence{<id>}`)*
- **`expl3` API:** `\faststats_get_upper_fence:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn, mặc định theo meta).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **ngưỡng trên (hàng rào Tukey trên)** $F_U = Q_3 + 1.5 \cdot \Delta_Q$; mọi giá trị $> F_U$ đều là ngoại lai trên.
- **Chương trình Toán phổ thông VN:** Toán 10 (Phát hiện giá trị bất thường).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Có thể kết hợp với `\StatLowerFence` hoặc gọi gộp `\StatOutlierBounds`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=fence_u, values={1, 10, 11, 12, 13, 14, 15, 30}}
Ngưỡng trên: $Q_3 + 1.5\Delta_Q = \StatUpperFence{fence_u}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Ngưỡng trên: Q_3 + 1.5\Delta_Q = 20.5.`
- **Giải phẫu hoạt động bên dưới:** $14.5 + 1.5 \times 4 = 20.5$.

---

### Lệnh 8: `\StatOutlierBounds`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatOutlierBounds{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatOutlierBounds{<id>}`)*
- **`expl3` API:** `\faststats_get_outlier_bounds:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn, mặc định theo meta).

#### 2. Mục đích & Bối cảnh Ứng dụng
Trả về nhanh cặp khoảng chấp nhận `lower_fence, upper_fence` chỉ trong một lần gọi lệnh.
- **Chương trình Toán phổ thông VN:** Toán 10 (Kiểm tra nhanh đoạn $[Q_1 - 1.5\Delta_Q;\, Q_3 + 1.5\Delta_Q]$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Kết quả là hai số cách nhau bởi `, ` nên có thể bọc `[\StatOutlierBounds{...}]` hoặc truyền vào `clist`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=ob, values={1, 10, 11, 12, 13, 14, 15, 30}}
Khoảng giá trị bình thường: $[\StatOutlierBounds{ob}]$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Khoảng giá trị bình thường: [4.5, 20.5].`
- **Giải phẫu hoạt động bên dưới:** Gọi ghép `\faststats_get_lower_fence:nn` và `\faststats_get_upper_fence:nn`.

---

### Lệnh 9: `\StatOutliers`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatOutliers{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatOutliers{<id>}`)*
- **`expl3` API:** `\faststats_get_outliers:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn, mặc định theo meta).

#### 2. Mục đích & Bối cảnh Ứng dụng
Trả về danh sách (`clist`) tất cả các giá trị bất thường nằm ngoài $[F_L, F_U]$ (trả về rỗng nếu không có ngoại lai).
- **Chương trình Toán phổ thông VN:** Toán 10 (Liệt kê các giá trị bất thường trong mẫu số liệu).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Nếu mẫu không có ngoại lai, kết quả là rỗng; có thể kiểm tra bằng `\StatOutlierCount` trước khi in.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=out_l, values={1, 10, 11, 12, 13, 14, 15, 30}}
Các giá trị bất thường: \StatOutliers{out_l}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Các giá trị bất thường: 1, 30.`
- **Giải phẫu hoạt động bên dưới:** Đọc `metrics_prop[outliers]` (`{1, 30}`) và định dạng từng phần tử.

---

### Lệnh 10: `\StatOutlierCount`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatOutlierCount{id=<tên_id>}` *(hỗ trợ shorthand `\StatOutlierCount{<id>}`)*
- **`expl3` API:** `\faststats_get_outlier_count:n {#1: id}` *(expandable)* và `:nN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc).

#### 2. Mục đích & Bối cảnh Ứng dụng
Đếm **tổng số giá trị bất thường** xuất hiện trong mẫu (tính cả tần số lặp nếu là `freq`).
- **Chương trình Toán phổ thông VN:** Toán 10 (Câu hỏi trắc nghiệm *"Mẫu số liệu có bao nhiêu giá trị bất thường?"*).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Trả về `0` nếu không có ngoại lai; rất tiện dùng trong `\int_compare:nNnTF { \StatOutlierCount{id} } > { 0 }`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=oc, values={1, 10, 11, 12, 13, 14, 15, 30}}
Mẫu có \StatOutlierCount{oc} giá trị bất thường.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Mẫu có 2 giá trị bất thường.`
- **Giải phẫu hoạt động bên dưới:** Đọc `metrics_prop[outlier_count] = 2`.

---

## TIỂU NHÓM 2.3C: TỔNG ĐẠI LƯỢNG & ĐỘ LỆCH TUYỆT ĐỐI TRUNG BÌNH (4 LỆNH)

---

### Lệnh 11: `\StatSumX`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatSumX{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatSumX{<id>}`)*
- **`expl3` API:** `\faststats_get_sum_x:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Trả về tổng có trọng số $\sum n_i x_i$ (hoặc $\sum n_i c_i$ với `grouped`).
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Bước trung gian kiểm tra $\bar{x} = \frac{\sum n_i x_i}{N}$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Expandable 100%, đọc trực tiếp từ `metrics_prop[sum_x]`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateFreq{id=sx, data={5/2, 7/4, 9/4}}
Tổng $\sum n_i x_i = \StatSumX{sx}$, suy ra $\bar{x} = \StatMean{sx}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Tổng \sum n_i x_i = 74, suy ra \bar{x} = 7.4.`
- **Giải phẫu hoạt động bên dưới:** Tính `5*2 + 7*4 + 9*4 = 74` vào `metrics_prop[sum_x]`.

---

### Lệnh 12: `\StatSumXSq`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatSumXSq{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatSumXSq{<id>}`)*
- **`expl3` API:** `\faststats_get_sum_x_sq:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Trả về tổng bình phương $\sum n_i x_i^2$, phục vụ công thức tính nhanh phương sai $\sigma^2 = \frac{1}{N}\sum n_i x_i^2 - \bar{x}^2$ trong lời giải tự luận.
- **Chương trình Toán phổ thông VN:** Toán 10 & 12 (Áp dụng công thức rút gọn phương sai).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Expandable 100%.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=sx2, values={2, 4, 6}}
$\sum x_i^2 = \StatSumXSq{sx2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `\sum x_i^2 = 56.`
- **Giải phẫu hoạt động bên dưới:** Tính `4 + 16 + 36 = 56` vào `metrics_prop[sum_x_sq]`.

---

### Lệnh 13: `\StatSumDevSq`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatSumDevSq{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatSumDevSq{<id>}`)*
- **`expl3` API:** `\faststats_get_sum_dev_sq:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Trả về **tổng bình phương độ lệch** $\text{SS} = \sum n_i (x_i - \bar{x})^2$ — tử số của cả phương sai tổng thể và phương sai mẫu hiệu chỉnh.
- **Chương trình Toán phổ thông VN:** Toán 10 & 12 (Kiểm tra tử số của công thức phương sai định nghĩa).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Luôn $\ge 0$; bằng `0` khi mọi giá trị bằng nhau.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=ss, values={2, 4, 6}}
Tổng bình phương độ lệch: $\text{SS} = \StatSumDevSq{ss}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Tổng bình phương độ lệch: SS = 8.`
- **Giải phẫu hoạt động bên dưới:** Tính $(2-4)^2 + (4-4)^2 + (6-4)^2 = 8$ vào `metrics_prop[sum_dev_sq]`.

---

### Lệnh 14: `\StatMAD`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatMAD{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatMAD{<id>}`)*
- **`expl3` API:** `\faststats_get_mad:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **độ lệch tuyệt đối trung bình (Mean Absolute Deviation)** $\text{MAD} = \frac{1}{N}\sum n_i |x_i - \bar{x}|$.
- **Chương trình Toán phổ thông VN:** Toán 10 Chuyên đề / Giải thích ý nghĩa độ lệch trung bình trước khi bình phương thành phương sai.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Luôn $\le \sigma$ (do bất đẳng thức Cauchy-Schwarz).

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=mad_ex, values={2, 4, 6, 8}}
Độ lệch tuyệt đối TB: $\text{MAD} = \StatMAD{mad_ex}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Độ lệch tuyệt đối TB: MAD = 2.`
- **Giải phẫu hoạt động bên dưới:** Tính $(|-3|+|-1|+|1|+|3|)/4 = 8/4 = 2$.

---

## TIỂU NHÓM 2.3D: PHƯƠNG SAI, ĐỘ LỆCH CHUẨN, SAI SỐ CHUẨN & HỆ SỐ BIẾN THIÊN (6 LỆNH)

---

### Lệnh 15: `\StatVarPop`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatVarPop{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatVarPop{<id>}`)*
- **`expl3` API:** `\faststats_get_var_pop:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **phương sai tổng thể (chuẩn SGK Toán 10 & 12 VN)**:
$$s^2_{\text{pop}} = \frac{1}{N} \sum_{i=1}^k n_i (x_i - \bar{x})^2.$$
- **Chương trình Toán phổ thông VN:** Toán 10 & Toán 12 (Tất cả các bộ SGK KNTT, CTST, Cánh diều đều dùng công thức chia $N$ này cho phương sai mẫu mô tả).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Phân biệt rõ với `\StatVarSample` (chia cho $N-1$).

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=vp, values={2, 4, 6, 8}}
Phương sai (chia $N=4$): $\sigma^2 = \StatVarPop{vp}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Phương sai (chia N=4): \sigma^2 = 5.`
- **Giải phẫu hoạt động bên dưới:** Tính `sum_dev_sq / n = 20 / 4 = 5`.

---

### Lệnh 16: `\StatSDPop`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatSDPop{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatSDPop{<id>}`)*
- **`expl3` API:** `\faststats_get_sd_pop:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **độ lệch chuẩn tổng thể (chuẩn SGK Toán 10 & 12 VN)**: $\sigma = \sqrt{\text{Var}_{\text{pop}}}$.
- **Chương trình Toán phổ thông VN:** Toán 10 & Toán 12 (Đo độ phân tán cùng đơn vị với dữ liệu gốc).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Luôn $\ge 0$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=sdp, values={2, 4, 6, 8}}
Độ lệch chuẩn (SGK): $\sigma = \StatSDPop{id=sdp, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Độ lệch chuẩn (SGK): \sigma = 2.24.`
- **Giải phẫu hoạt động bên dưới:** Tính $\sqrt{5} = 2.23606...$ vào `metrics_prop[sd_pop]`.

---

### Lệnh 17: `\StatVarSample`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatVarSample{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatVarSample{<id>}`)*
- **`expl3` API:** `\faststats_get_var_sample:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **phương sai mẫu hiệu chỉnh** $s^2 = \frac{1}{N - 1} \sum n_i (x_i - \bar{x})^2$ (giống hàm `VAR.S` trong Excel và $s_{n-1}^2$ trên máy tính Casio).
- **Chương trình Toán phổ thông VN:** Thống kê suy diễn / Ước lượng phương sai, đối chiếu kết quả máy tính bỏ túi.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Nếu $N \le 1$, không chia cho $N-1$ được nên giá trị trong `metrics_prop[var_sample]` là `NaN`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=vs, values={2, 4, 6, 8}}
Phương sai mẫu hiệu chỉnh (chia $N-1=3$): $s^2 = \StatVarSample{id=vs, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Phương sai mẫu hiệu chỉnh (chia N-1=3): s^2 = 6.67.`
- **Giải phẫu hoạt động bên dưới:** Tính `20 / 3 = 6.6666...`.

---

### Lệnh 18: `\StatSDSample`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatSDSample{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatSDSample{<id>}`)*
- **`expl3` API:** `\faststats_get_sd_sample:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **độ lệch chuẩn mẫu hiệu chỉnh** $s = \sqrt{\text{Var}_{\text{sample}}}$.
- **Chương trình Toán phổ thông VN:** Đối chiếu $s_{n-1}$ trên máy tính cầm tay.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Trả về `NaN` khi $N \le 1$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=sds, values={2, 4, 6, 8}}
Độ lệch chuẩn mẫu: $s = \StatSDSample{id=sds, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Độ lệch chuẩn mẫu: s = 2.58.`
- **Giải phẫu hoạt động bên dưới:** Tính $\sqrt{20/3} = 2.58198...$.

---

### Lệnh 19: `\StatSEM`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatSEM{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatSEM{<id>}`)*
- **`expl3` API:** `\faststats_get_sem:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **sai số chuẩn của trung bình mẫu (Standard Error of the Mean)** $\text{SEM} = \frac{s}{\sqrt{N}}$.
- **Chương trình Toán phổ thông VN:** Ứng dụng thống kê thực nghiệm, khoảng tin cậy cho giá trị trung bình.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Trả về `NaN` khi $N \le 1$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=sem_ex, values={2, 4, 6, 8}}
Sai số chuẩn: $\text{SEM} = \StatSEM{id=sem_ex, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Sai số chuẩn: SEM = 1.29.`
- **Giải phẫu hoạt động bên dưới:** Tính $2.58198... / \sqrt{4} = 1.29099...$.

---

### Lệnh 20: `\StatCV`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCV{id=<tên_id>, mode=<sample|pop>, round=<số>}`
- **`expl3` API:** `\faststats_get_cv:nnn {#1: id} {#2: mode} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `mode` | Tùy chọn | `sample` \| `pop` | `sample` |
| `round` | Tùy chọn | Số chữ số thập phân | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **hệ số biến thiên (Coefficient of Variation)** $\text{CV} = \frac{\text{SD}}{|\bar{x}|}$, dùng để so sánh mức độ phân tán tương đối giữa hai mẫu có trung bình hoặc đơn vị khác hẳn nhau (ví dụ độ ổn định giá cổ phiếu vs giá vàng).
- **Chương trình Toán phổ thông VN:** Toán 10–12 (So sánh độ đồng đều của hai nhóm dữ liệu có đơn vị/quy mô khác nhau).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Kết quả dạng tỷ số (không nhân 100; bạn có thể nhân 100 trong `\fp_eval:n` nếu muốn `%`).
- **Edge Cases:** Nếu $\bar{x} = 0$, cả `cv_pop` và `cv_sample` đều trả về `NaN` để tránh chia cho 0.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=cv_ex, values={10, 12, 14, 16}}
Hệ số biến thiên (pop): $\text{CV} = \StatCV{id=cv_ex, mode=pop, round=3}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Hệ số biến thiên (pop): CV = 0.172.`
- **Giải phẫu hoạt động bên dưới:** Đọc `cv_pop = 2.23606... / 13 = 0.172005...`.

---

## TIỂU NHÓM 2.3E: HÌNH DẠNG PHÂN PHỐI (2 LỆNH)

---

### Lệnh 21: `\StatSkewness`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatSkewness{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatSkewness{<id>}`)*
- **`expl3` API:** `\faststats_get_skewness:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **hệ số bất đối xứng (Skewness)** $\gamma_1 = \frac{\mu_3}{\sigma^3}$ để nhận biết phân phối lệch trái ($\gamma_1 < 0$), đối xứng ($\gamma_1 = 0$), hay lệch phải ($\gamma_1 > 0$).
- **Chương trình Toán phổ thông VN:** Toán 10–11 (Nhận xét hình dạng phân phối lệch trái/phải qua biểu đồ và so sánh $\bar{x}$ với $M_e$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Nếu $\sigma = 0$ (mẫu hằng số), trả về `NaN`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=lech_phai, values={1, 1, 2, 2, 3, 10}}
Hệ số bất đối xứng: $\gamma_1 = \StatSkewness{id=lech_phai, round=2} > 0$ (lệch phải).
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Hệ số bất đối xứng: \gamma_1 = 1.67 > 0 (lệch phải).`
- **Giải phẫu hoạt động bên dưới:** Tính mô-men trung tâm bậc 3 chia cho $\sigma^3$.

---

### Lệnh 22: `\StatKurtosis`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatKurtosis{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatKurtosis{<id>}`)*
- **`expl3` API:** `\faststats_get_kurtosis:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **độ nhọn dư (Excess Kurtosis)** $\gamma_2 = \frac{\mu_4}{\sigma^4} - 3$ để đánh giá mức độ tập trung quanh đỉnh và độ nặng đuôi so với phân phối chuẩn ($\gamma_2 = 0$).
- **Chương trình Toán phổ thông VN:** Thống kê nâng cao / Đánh giá độ tập trung của phổ điểm thi.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Nếu $\sigma = 0$, trả về `NaN`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=kurt_ex, values={1, 2, 3, 4, 5, 6}}
Độ nhọn dư: $\gamma_2 = \StatKurtosis{id=kurt_ex, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Độ nhọn dư: \gamma_2 = -1.27.`
- **Giải phẫu hoạt động bên dưới:** Tính $\mu_4 / \sigma^4 - 3$ cho phân phối đều 6 điểm (`-1.2685...`).

---

## PHẦN KẾT LUẬN: BẢNG TRA CỨU NHANH (QUICK SELECTION MATRIX)

*"Khi nào dùng lệnh nào?" — Chọn đúng thước đo độ phân tán trong 3 giây:*

| Bạn cần tính chỉ số gì? | Dùng lệnh nào? |
|---|---|
| Giá trị nhỏ nhất / lớn nhất / Khoảng biến thiên $R$ | `\StatMin`, `\StatMax`, `\StatRange` |
| Khoảng tứ phân vị $\Delta_Q$ / Hệ số tứ phân vị | `\StatIQR`, `\StatQuartileCoeff` |
| Ngưỡng ngoại lai dưới / trên / Cả cặp ngưỡng | `\StatLowerFence`, `\StatUpperFence`, `\StatOutlierBounds` |
| Danh sách các giá trị ngoại lai / Số lượng ngoại lai | `\StatOutliers`, `\StatOutlierCount` |
| Tổng $\sum n_i x_i$, $\sum n_i x_i^2$, $\sum n_i (x_i - \bar{x})^2$, $\text{MAD}$ | `\StatSumX`, `\StatSumXSq`, `\StatSumDevSq`, `\StatMAD` |
| Phương sai & Độ lệch chuẩn **chuẩn SGK (chia $N$)** | `\StatVarPop`, `\StatSDPop` |
| Phương sai & Độ lệch chuẩn **mẫu hiệu chỉnh (chia $N-1$)** | `\StatVarSample`, `\StatSDSample` |
| Sai số chuẩn $\text{SEM}$ / Hệ số biến thiên $\text{CV}$ | `\StatSEM`, `\StatCV` |
| Độ lệch (Skewness) / Độ nhọn dư (Excess Kurtosis) | `\StatSkewness`, `\StatKurtosis` |
