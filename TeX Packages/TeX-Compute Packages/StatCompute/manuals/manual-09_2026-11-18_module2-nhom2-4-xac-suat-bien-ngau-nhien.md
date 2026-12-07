# SỔ TAY HƯỚNG DẪN SỬ DỤNG THỰC TẾ `fastStats.sty`
## Phân hệ: Module 2 — Nhóm 2.4: Xác suất Biến ngẫu nhiên Rời rạc (`type = rv`, 9 Getters)

- **Gói LaTeX3:** `fastStats.sty` (v1.0 Production — Headless Statistical & Probability Backend)
- **Đối tượng độc giả:** Giáo viên Toán THPT (Toán 11–12 Chuyên đề Xác suất), tác giả sách và người soạn đề thi
- **Ngày biên soạn:** `2026-11-18`
- **File mã nguồn đối chiếu:** `module2/faststats-m2-getters.code.tex` (Dòng 1055–1220)
- **Phạm vi:** Đầy đủ **9 lệnh Getter Expandable** thuộc Nhóm 2.4, chia làm 2 tiểu nhóm:
  - **Tiểu nhóm 2.4A:** Tham số Đặc trưng của Biến ngẫu nhiên (3 lệnh: `\StatExpected`, `\StatVariance`, `\StatStdDev`)
  - **Tiểu nhóm 2.4B:** Truy vấn Xác suất Biến cố (6 lệnh: `\StatProbEq`, `\StatProbLe`, `\StatProbLt`, `\StatProbGe`, `\StatProbGt`, `\StatProbBetween`)

---

## PHẦN MỞ ĐẦU: TỔNG QUAN & QUY ƯỚC XÁC SUẤT BIẾN NGẪU NHIÊN

Sau khi nạp một biến ngẫu nhiên rời rạc $X$ bằng Nhóm 3 (`\StatCreateRV`, `\StatCreateBinomial`, `\StatCreateHypergeometric`, `\StatCreateDiscreteUniform`, `\StatCreateGeometricTruncated`, hoặc sau phép tích chập `\StatConvolutionRV`), **Module 2 — Nhóm 2.4** cho phép bạn đọc ngay các tham số đặc trưng $E(X), V(X), \sigma(X)$ và tính xác suất của bất kỳ biến cố nào dạng $X = x$, $X \le x$, $X < x$, $X \ge x$, $X > x$, hoặc $a \le X \le b$.

### 3 Quy ước kỹ thuật cốt lõi của Nhóm 2.4
1. **100% Expandable:** Toàn bộ 9 lệnh đều là hàm khả mở rộng (`\NewExpandableDocumentCommand` + `\cs_new:Npn`), có biến thể gán biến protected `:...N`. Bạn có thể dùng trực tiếp bên trong `\fp_eval:n{ 1 - \StatProbLt{...} }` hoặc so sánh đáp án trắc nghiệm.
2. **Dung sai so sánh số thực `1e-12`:** Các phép so sánh `=`, `<=`, `<`, `>=`, `>` trên `x`, `a`, `b` đều tích hợp ngưỡng dung sai `1e-12` để tránh lỗi sai số dấu phẩy động khi `x` là phân số (như `1/3` hay `0.1 + 0.2`).
3. **Tính tương thích mở rộng:** Các lệnh `\StatProb...` tính tổng trên `rel_weights_fp_seq`, nên ngoài `type = rv`, chúng vẫn hoạt động chính xác như **xác suất thực nghiệm** khi gọi trên `freq` hoặc `raw`!

---

## TIỂU NHÓM 2.4A: THAM SỐ ĐẶC TRƯNG CỦA BIẾN NGẪU NHIÊN (3 LỆNH)

---

### Lệnh 1: `\StatExpected`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatExpected{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatExpected{<id>}`)*
- **`expl3` API:** `\faststats_get_expected:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset `rv` | — |
| `round` | Tùy chọn | Số nguyên $\ge 0$ | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **Kỳ vọng toán $E(X) = \sum x_i p_i$** của biến ngẫu nhiên rời rạc $X$.
- **Chương trình Toán phổ thông VN:** Toán 11–12 Chuyên đề Xác suất (Kỳ vọng của biến ngẫu nhiên rời rạc, bài toán trò chơi công bằng, lợi nhuận kỳ vọng).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Đọc `metrics_prop[mean]` trong $O(1)$. Nếu `rv` tạo từ `\StatCreateBinomial{n=..., p=...}`, kết quả khớp chính xác $np$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRV{id=tro_choi, data={-20/0.4, 0/0.3, 50/0.3}}
Tiền thưởng kỳ vọng: $E(X) = \StatExpected{tro_choi}$ nghìn đồng.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Tiền thưởng kỳ vọng: E(X) = 7 nghìn đồng.`
- **Giải phẫu hoạt động bên dưới:** Đọc `metrics_prop[mean] = (-20)(0.4) + 0 + 50(0.3) = 7`.

---

### Lệnh 2: `\StatVariance`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatVariance{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatVariance{<id>}`)*
- **`expl3` API:** `\faststats_get_variance:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **Phương sai lý thuyết $V(X) = E[(X - E(X))^2] = \sum (x_i - E(X))^2 p_i$** của biến ngẫu nhiên rời rạc (chia tổng trọng số $\sum p_i = 1$, không chia $n-1$).
- **Chương trình Toán phổ thông VN:** Toán 11–12 Chuyên đề Xác suất (Đo mức độ rủi ro / phân tán quanh kỳ vọng).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Ánh xạ tới khóa `var_pop` trong `metrics_prop`. Với phân phối nhị thức $B(n,p)$, khớp $np(1-p)$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBinomial{id=b_var, n=20, p=0.25}
Kỳ vọng: $E(X) = \StatExpected{b_var}$,
Phương sai: $V(X) = \StatVariance{b_var}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Kỳ vọng: E(X) = 5, Phương sai: V(X) = 3.75.`
- **Giải phẫu hoạt động bên dưới:** Đọc `metrics_prop[var_pop] = 20 * 0.25 * 0.75 = 3.75`.

---

### Lệnh 3: `\StatStdDev`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatStdDev{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatStdDev{<id>}`)*
- **`expl3` API:** `\faststats_get_stddev:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **Độ lệch chuẩn $\sigma(X) = \sqrt{V(X)}$** của biến ngẫu nhiên rời rạc.
- **Chương trình Toán phổ thông VN:** Toán 11–12 Chuyên đề Xác suất (Đánh giá mức độ biến động của kết quả ngẫu nhiên cùng đơn vị với $X$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Ánh xạ tới `sd_pop` trong `metrics_prop`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateDiscreteUniform{id=u_sd, a=1, b=6}
Độ lệch chuẩn số chấm xúc xắc: $\sigma(X) \approx \StatStdDev{id=u_sd, round=3}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Độ lệch chuẩn số chấm xúc xắc: \sigma(X) \approx 1.708.`
- **Giải phẫu hoạt động bên dưới:** Đọc `metrics_prop[sd_pop] = \sqrt{35/12} \approx 1.707825...`.

---

## TIỂU NHÓM 2.4B: TRUY VẤN XÁC SUẤT BIẾN CỐ (6 LỆNH)

---

### Lệnh 4: `\StatProbEq`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatProbEq{id=<tên_id>, x=<giá_trị>, round=<số>}`
- **`expl3` API:** `\faststats_get_prob_eq:nnn {#1: id} {#2: x} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset `rv` (hoặc `freq`/`raw`) | — |
| `x` | Tùy chọn | Giá trị số thực hoặc biểu thức `l3fp` | `0` |
| `round` | Tùy chọn | Số nguyên $\ge 0$ | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính xác suất điểm **$P(X = x)$**. Nếu `x` không thuộc tập giá trị của $X$, trả về `0`.
- **Chương trình Toán phổ thông VN:** Toán 11–12 (Tính xác suất đúng $k$ lần thành công trong phép thử Bernoulli/Nhị thức hoặc Siêu bội).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** So khớp $|x_i - x| < 10^{-12}$, an toàn với phân số `x=1/2`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBinomial{id=ban_trung, n=5, p=0.8}
Xác suất bắn trúng đúng 4 phát: $P(X = 4) = \StatProbEq{id=ban_trung, x=4, round=4}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Xác suất bắn trúng đúng 4 phát: P(X = 4) = 0.4096.`
- **Giải phẫu hoạt động bên dưới:** Cộng các `rel_weights_fp_seq` tại vị trí khớp $x_i = 4$ ($C_5^4 \cdot 0.8^4 \cdot 0.2 = 0.4096$).

---

### Lệnh 5: `\StatProbLe`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatProbLe{id=<tên_id>, x=<ngưỡng>, round=<số>}`
- **`expl3` API:** `\faststats_get_prob_le:nnn {#1: id} {#2: x} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `x` (tùy chọn, mặc định `0`) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **hàm phân phối tích lũy $F(x) = P(X \le x)$** (*"tối đa $x$"* hoặc *"không quá $x$"*).
- **Chương trình Toán phổ thông VN:** Toán 11–12 (Bài toán *"có nhiều nhất $k$ phế phẩm / nhiều nhất $k$ lần trúng"*).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Tính tất cả các điểm $x_i \le x + 10^{-12}$ (bao gồm cả dấu bằng).

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBinomial{id=phe_pham, n=6, p=0.1}
Xác suất có tối đa 1 phế phẩm: $P(X \le 1) = \StatProbLe{id=phe_pham, x=1, round=4}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Xác suất có tối đa 1 phế phẩm: P(X <= 1) = 0.8857.`
- **Giải phẫu hoạt động bên dưới:** Cộng `P(X=0) + P(X=1) = 0.531441 + 0.354294 = 0.885735`.

---

### Lệnh 6: `\StatProbLt`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatProbLt{id=<tên_id>, x=<ngưỡng>, round=<số>}`
- **`expl3` API:** `\faststats_get_prob_lt:nnn {#1: id} {#2: x} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `x` (tùy chọn, mặc định `0`) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính xác suất nghiêm ngặt **$P(X < x)$** (*"ít hơn $x$"*).
- **Chương trình Toán phổ thông VN:** Toán 11–12 (Phân biệt rõ *"ít hơn $x$"* với *"không quá $x$"*).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Không tính điểm $x_i = x$ (điều kiện $x_i < x - 10^{-12}$).

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateDiscreteUniform{id=xx_lt, a=1, b=6}
$P(X < 3) = \StatProbLt{id=xx_lt, x=3, round=4}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `P(X < 3) = 0.3333.`
- **Giải phẫu hoạt động bên dưới:** Cộng `P(X=1) + P(X=2) = 1/6 + 1/6 = 1/3`.

---

### Lệnh 7: `\StatProbGe`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatProbGe{id=<tên_id>, x=<ngưỡng>, round=<số>}`
- **`expl3` API:** `\faststats_get_prob_ge:nnn {#1: id} {#2: x} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `x` (tùy chọn, mặc định `0`) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính xác suất đuôi phải **$P(X \ge x)$** (*"ít nhất $x$"* hoặc *"từ $x$ trở lên"*). Tiết kiệm thao tác lấy biến cố đối $1 - P(X < x)$ bằng tay!
- **Chương trình Toán phổ thông VN:** Toán 11–12 (Bài toán *"có ít nhất 1 lần thành công / ít nhất 2 viên bi đỏ"*).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Bao gồm cả điểm $x_i = x$ ($x_i \ge x - 10^{-12}$).

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateHypergeometric{id=bi_ge, N=10, K=3, n=4}
Xác suất lấy được ít nhất 2 bi đỏ: $P(X \ge 2) = \StatProbGe{id=bi_ge, x=2, round=4}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Xác suất lấy được ít nhất 2 bi đỏ: P(X >= 2) = 0.3333.`
- **Giải phẫu hoạt động bên dưới:** Cộng `P(X=2) + P(X=3) = 0.3 + 1/30 = 1/3`.

---

### Lệnh 8: `\StatProbGt`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatProbGt{id=<tên_id>, x=<ngưỡng>, round=<số>}`
- **`expl3` API:** `\faststats_get_prob_gt:nnn {#1: id} {#2: x} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `x` (tùy chọn, mặc định `0`) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính xác suất nghiêm ngặt **$P(X > x)$** (*"lớn hơn hẳn $x$"*).
- **Chương trình Toán phổ thông VN:** Toán 11–12 (Bài toán *"vượt quá mức $x$"*).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Không tính điểm $x_i = x$ ($x_i > x + 10^{-12}$).

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateDiscreteUniform{id=xx_gt, a=1, b=6}
$P(X > 4) = \StatProbGt{id=xx_gt, x=4, round=4}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `P(X > 4) = 0.3333.`
- **Giải phẫu hoạt động bên dưới:** Cộng `P(X=5) + P(X=6) = 1/3`.

---

### Lệnh 9: `\StatProbBetween`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatProbBetween{id=<tên_id>, a=<cận_dưới>, b=<cận_trên>, round=<số>}`
- **`expl3` API:** `\faststats_get_prob_between:nnnn {#1: id} {#2: a} {#3: b} {#4: round}` *(expandable)* và `:nnnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `a` | Tùy chọn | Cận dưới đóng $a$ | `0` |
| `b` | Tùy chọn | Cận trên đóng $b \ge a$ | `0` |
| `round` | Tùy chọn | Số nguyên $\ge 0$ | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính xác suất trên đoạn đóng **$P(a \le X \le b)$** (*"từ $a$ đến $b$"*).
- **Chương trình Toán phổ thông VN:** Toán 11–12 (Tính xác suất số lần thành công nằm trong khoảng $[a; b]$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Cả hai đầu mút $a$ và $b$ đều được tính ($a - 10^{-12} \le x_i \le b + 10^{-12}$). Nếu $a > b$, trả về `0`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBinomial{id=btw, n=8, p=0.5}
Xác suất có từ 3 đến 5 mặt ngửa: $P(3 \le X \le 5) = \StatProbBetween{id=btw, a=3, b=5, round=4}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Xác suất có từ 3 đến 5 mặt ngửa: P(3 <= X <= 5) = 0.7109.`
- **Giải phẫu hoạt động bên dưới:** Cộng $P(X=3)+P(X=4)+P(X=5) = (56+70+56)/256 = 182/256 = 0.7109375$.

---

## PHẦN KẾT LUẬN: BẢNG TRA CỨU NHANH (QUICK SELECTION MATRIX)

*"Khi nào dùng lệnh nào?" — Chọn đúng Getter xác suất trong 3 giây:*

| Đại lượng / Biến cố cần tính | Khóa | Dùng lệnh nào? |
|---|---|---|
| Kỳ vọng toán $E(X)$ | `id`, `round` | `\StatExpected` |
| Phương sai $V(X)$ / Độ lệch chuẩn $\sigma(X)$ | `id`, `round` | `\StatVariance`, `\StatStdDev` |
| $P(X = x)$ (đúng bằng $x$) | `id`, `x`, `round` | `\StatProbEq` |
| $P(X \le x)$ (tối đa $x$) | `id`, `x`, `round` | `\StatProbLe` |
| $P(X < x)$ (ít hơn $x$) | `id`, `x`, `round` | `\StatProbLt` |
| $P(X \ge x)$ (ít nhất $x$) | `id`, `x`, `round` | `\StatProbGe` |
| $P(X > x)$ (lớn hơn $x$) | `id`, `x`, `round` | `\StatProbGt` |
| $P(a \le X \le b)$ (từ $a$ đến $b$) | `id`, `a`, `b`, `round` | `\StatProbBetween` |
