# SỔ TAY HƯỚNG DẪN SỬ DỤNG THỰC TẾ `fastStats.sty`
## Phân hệ: Module 1 — Nhóm 3: Xác suất, Chuỗi Thời gian & Dữ liệu Đa biến (17 Constructors)

- **Gói LaTeX3:** `fastStats.sty` (v1.0 Production — Headless Statistical & Probability Backend)
- **Đối tượng độc giả:** Giáo viên Toán THCS/THPT, tác giả sách giáo khoa/tham khảo, người soạn đề thi Chương trình GDPT 2018 (Lớp 8–12)
- **Ngày biên soạn:** `2026-11-18`
- **File mã nguồn đối chiếu:** `module1/faststats-m1-probmult.code.tex`
- **Phạm vi:** 17 lệnh khởi tạo chia làm 4 phân nhóm:
  - **Phân nhóm 3A:** Biến ngẫu nhiên rời rạc tùy chỉnh (`type = rv`, 5 lệnh)
  - **Phân nhóm 3B:** Các phân phối xác suất chuẩn (`type = rv`, 5 lệnh)
  - **Phân nhóm 3C:** Chuỗi thời gian & chuỗi nhãn (`type = series`, `multiseries`, 3 lệnh)
  - **Phân nhóm 3D:** Dữ liệu 2 chiều & bảng chéo (`type = bivariate`, `contingency`, 4 lệnh)

---

## PHẦN MỞ ĐẦU: TỔNG QUAN & QUY ƯỚC TOÁN HỌC

Module 1 — Nhóm 3 mở rộng `fastStats.sty` từ thống kê mô tả 1 chiều sang **Lý thuyết Xác suất** (Toán 11–12), **Chuỗi số liệu theo thời gian** (Toán 6–8–10) và **Phân tích Đa biến** (Tương quan, Hồi quy tuyến tính, Bảng chéo $R \times C$).

### 4 Quy ước kỹ thuật cốt lõi của Nhóm 3
1. **Kiểm tra tiên đề xác suất cho `type = rv`:** Mọi xác suất $p_i$ phải thỏa $0 \le p_i \le 1$ (nếu không sẽ báo `invalid-probability`). Tổng xác suất $\sum p_i$ phải xấp xỉ $1$ trong sai số `tolerance` (mặc định `1e-9`); nếu lệch quá ngưỡng, engine phát cảnh báo `rv-sum-mismatch`.
2. **Tổ hợp chống tràn số (`Binomial` & `Hypergeometric`):** Các phép tính $C_n^k$ dùng thuật toán tích liên tiếp rút gọn từng bước để tránh tràn số với $n$ lớn trong `l3fp`.
3. **Phân số trong cặp `x/p`:** Tương tự Nhóm 1, nếu giá trị $x_i$ hoặc $p_i$ có chứa `/` (như `1/3`), hãy bọc phần giá trị $x_i$ trong ngoặc nhọn nếu `x_i` là phân số: `{1/2}/0.25`. Với xác suất `p_i`, `l3fp` đánh giá trực tiếp `1/6` ở phía sau dấu `/` thứ nhất mà không cần bọc nếu `x_i` là số nguyên: `1/1/6` dễ gây nhầm, nên khuyến nghị dùng `{1}/{1/6}` hoặc `\StatCreateRVLists`.
4. **Số điểm tối thiểu cho `bivariate`:** Dữ liệu 2 chiều $(X, Y)$ dùng để tính tương quan $r$ và hồi quy $y = ax + b$ yêu cầu ít nhất **2 điểm** (`insufficient-points`).

---

## PHÂN NHÓM 3A: BIẾN NGẪU NHIÊN RỜI RẠC TÙY CHỈNH (`type = rv`, 5 LỆNH)

---

### Lệnh 1: `\StatCreateRV`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateRV{id=<tên_id>, data={<x1/p1, x2/p2, ...>}}`
- **`expl3` API:** `\faststats_create_rv:nn {#1: id} {#2: pairs_clist}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `data` | Bắt buộc | `clist` các cặp `x_i/p_i` ($p_i \in [0, 1]$) | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Nạp trực tiếp **bảng phân bố xác suất của biến ngẫu nhiên rời rạc $X$** dạng cặp `giá_trị/xác_suất`, từ đó tính ngay kỳ vọng $E(X)$, phương sai $V(X)$, độ lệch chuẩn $\sigma(X)$ và các xác suất tích lũy $P(X \le x), P(a \le X \le b)$.
- **Chương trình Toán phổ thông VN:** Toán 11–12 Chuyên đề Xác suất (Chuyên đề Toán 11 KNTT/CTST/Cánh diều: Biến ngẫu nhiên rời rạc, kỳ vọng, phương sai).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Hỗ trợ biểu thức `l3fp` cho cả $x_i$ và $p_i$. Nếu $x_i$ có dấu `/`, bọc ngoặc `{x_i}/p_i`.
- **Edge Cases:** Báo `empty-input` nếu rỗng; `invalid-probability` nếu $p_i < 0$ hoặc $p_i > 1$; phát cảnh báo `rv-sum-mismatch` nếu $|\sum p_i - 1| > 10^{-9}$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRV{id=ban_sung, data={0/0.1, 1/0.3, 2/0.4, 3/0.2}}
Kỳ vọng: $E(X) = \StatExpected{ban_sung}$,
Phương sai: $V(X) = \StatVariance{ban_sung}$,
$P(X \ge 2) = \StatProbGe{id=ban_sung, x=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Kỳ vọng: $E(X) = 1.7$, Phương sai: $V(X) = 0.81$, $P(X \ge 2) = 0.6$.
- **Giải phẫu hoạt động bên dưới:**
  - `type_tl` = `rv`, `meta_prop[is_normalized]` = `true`.
  - `values_fp_seq` = `{0, 1, 2, 3}`, `weights_fp_seq` = `{0.1, 0.3, 0.4, 0.2}`, `cum_freq_fp_seq` = `{0.1, 0.4, 0.8, 1}`.
  - `metrics_prop`: `mean=1.7`, `var_pop=0.81`, `sd_pop=0.9`.

---

### Lệnh 2: `\StatCreateRVLists`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateRVLists{id=<tên_id>, values={<x1, ...>}, probs={<p1, ...>}}`
- **`expl3` API:** `\faststats_create_rv_lists:nnn {#1: id} {#2: values} {#3: probs}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `values` | Bắt buộc | `clist` các giá trị $x_i$ | — |
| `probs` | Bắt buộc | `clist` các xác suất $p_i \in [0, 1]$ | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Nạp biến ngẫu nhiên rời rạc từ 2 danh sách tách rời `values` và `probs`, cực kỳ tiện lợi khi xác suất ở dạng phân số (`1/6, 2/6, 3/6`) vì không bị nhầm lẫn dấu `/`.
- **Chương trình Toán phổ thông VN:** Toán 11–12 Chuyên đề Xác suất (bảng phân bố xác suất có phân số).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Độ dài `values` và `probs` phải khớp nhau.
- **Edge Cases:** Báo `length-mismatch` nếu hai danh sách lệch kích thước; `invalid-probability` nếu $p_i \notin [0,1]$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRVLists{
  id=xuc_xac_lech,
  values={1, 2, 3, 4},
  probs={1/10, 2/10, 3/10, 4/10}
}
$E(X) = \StatExpected{xuc_xac_lech}$,
$\sigma(X) = \StatStdDev{id=xuc_xac_lech, round=3}$,
$P(2 \le X \le 3) = \StatProbBetween{id=xuc_xac_lech, a=2, b=3}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > $E(X) = 3$, $\sigma(X) = 1$, $P(2 \le X \le 3) = 0.5$.
- **Giải phẫu hoạt động bên dưới:**
  - Đánh giá phân số `probs` $\to$ `{0.1, 0.2, 0.3, 0.4}`, `mean=3`, `var_pop=1`, `sd_pop=1`.

---

### Lệnh 3: `\StatCreateRVTable`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateRVTable{id=<tên_id>, data={<x1, ...>; <p1, ...>}}`
- **`expl3` API:** `\faststats_create_rv_table:nn {#1: id} {#2: table_tl}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `data` | Bắt buộc | Đúng 2 hàng cách bởi `;`: hàng 1 là `values`, hàng 2 là `probs` | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Nạp bảng phân bố xác suất theo đúng định dạng bảng ngang 2 hàng trong sách giáo khoa (hàng trên là $X$, hàng dưới là $P$).
- **Chương trình Toán phổ thông VN:** Toán 11–12 Chuyên đề Xác suất (sao chép trực tiếp bảng phân bố 2 dòng).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Phải có đúng 1 dấu `;` phân tách hàng giá trị và hàng xác suất.
- **Edge Cases:** Báo `malformed-table` nếu thiếu `;` hoặc nhiều hơn 2 hàng; `length-mismatch` nếu số cột lệch nhau.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRVTable{
  id=loi_nhuan,
  data={-10, 0, 20, 50; 0.1, 0.2, 0.5, 0.2}
}
Lợi nhuận kỳ vọng: $E(X) = \StatExpected{loi_nhuan}$ triệu đồng,
Độ lệch chuẩn: $\sigma(X) = \StatStdDev{id=loi_nhuan, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Lợi nhuận kỳ vọng: $E(X) = 19$ triệu đồng, Độ lệch chuẩn: $\sigma(X) = 19.21$.
- **Giải phẫu hoạt động bên dưới:**
  - Tách `;` thành `values={-10, 0, 20, 50}`, `probs={0.1, 0.2, 0.5, 0.2}`, `mean=19`, `var_pop=369`.

---

### Lệnh 4: `\StatCreateRVAutoLast`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateRVAutoLast{id=<tên_id>, data={<x1/p1, ..., xk/?>}}`
- **`expl3` API:** `\faststats_create_rv_auto_last:nn {#1: id} {#2: pairs}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `data` | Bắt buộc | `clist` các cặp `x_i/p_i`, trong đó có **đúng 1** cặp đặt `p_i = ?` | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Giải quyết trực tiếp dạng bài toán kinh điển *"Tìm giá trị $p$ còn thiếu trong bảng phân bố xác suất rồi tính $E(X), V(X)$"* bằng cách dùng dấu `?` tại ô chưa biết. Engine tự giải $p_? = 1 - \sum_{i \ne ?} p_i$.
- **Chương trình Toán phổ thông VN:** Toán 11–12 Chuyên đề Xác suất (dạng bài tìm tham số $m/p$ từ tính chất $\sum p_i = 1$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Dấu `?` có thể đặt ở bất kỳ vị trí nào (không nhất thiết phải là phần tử cuối cùng).
- **Edge Cases:** Phải có **đúng 1** dấu `?` (nếu 0 hoặc $\ge 2$ dấu `?` sẽ báo `missing-placeholder-count`). Nếu tổng các xác suất đã biết $> 1$ (khiến $p_? < 0$): báo `invalid-probability`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRVAutoLast{id=tim_p, data={1/0.15, 2/0.35, 3/?, 4/0.2}}
Xác suất tại $X=3$ tự tính được: $P(X=3) = \StatProbEq{id=tim_p, x=3}$,
Kỳ vọng: $E(X) = \StatExpected{tim_p}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Xác suất tại $X=3$ tự tính được: $P(X=3) = 0.3$, Kỳ vọng: $E(X) = 2.55$.
- **Giải phẫu hoạt động bên dưới:**
  - Tính $1 - (0.15 + 0.35 + 0.2) = 0.3$, gán vào vị trí `?`, rồi commit `rv` với tổng bằng `1`.

---

### Lệnh 5: `\StatCreateRVCumDist`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateRVCumDist{id=<tên_id>, data={<x1/F1, x2/F2, ...>}}`
- **`expl3` API:** `\faststats_create_rv_cum_dist:nn {#1: id} {#2: pairs}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `data` | Bắt buộc | `clist` cặp `x_i/F(x_i)` với $F(x_i) = P(X \le x_i)$ không giảm | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Khôi phục bảng phân bố xác suất rời rạc ($p_i = F_i - F_{i-1}$) từ **hàm phân phối tích lũy $F(x)$**.
- **Chương trình Toán phổ thông VN:** Toán 11–12 Chuyên đề Xác suất (bài toán đọc hàm phân phối tích lũy bậc thang).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Dãy $F_i$ phải nằm trong $[0, 1]$, không giảm, và giá trị cuối cùng $F_k \approx 1$.
- **Edge Cases:** Báo `invalid-probability` nếu $F_i \notin [0,1]$; `non-monotonic-cumfreq` nếu $F_i < F_{i-1}$; cảnh báo `rv-sum-mismatch` nếu $F_k \ne 1$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRVCumDist{id=cdf_rv, data={0/0.1, 1/0.5, 2/0.85, 3/1}}
$P(X=2) = \StatProbEq{id=cdf_rv, x=2}$,
$E(X) = \StatExpected{cdf_rv}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > $P(X=2) = 0.35$, $E(X) = 1.55$.
- **Giải phẫu hoạt động bên dưới:**
  - Sai phân ngược `{0.1, 0.5, 0.85, 1}` $\to$ `weights_fp_seq` = `{0.1, 0.4, 0.35, 0.15}`.

---

## PHÂN NHÓM 3B: CÁC PHÂN PHỐI XÁC SUẤT CHUẨN (`type = rv`, 5 LỆNH)

---

### Lệnh 6: `\StatCreateBinomial`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateBinomial{id=<tên_id>, n=<n>, p=<p>}`
- **`expl3` API:** `\faststats_create_binomial:nnn {#1: id} {#2: n} {#3: p}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `n` | Bắt buộc | Số phép thử nguyên $n \ge 1$ | — |
| `p` | Bắt buộc | Xác suất thành công $p \in [0, 1]$ | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tự động sinh toàn bộ bảng phân bố xác suất cho **Phân phối Nhị thức $X \sim B(n, p)$** với công thức $P(X = k) = C_n^k p^k (1-p)^{n-k}$ ($k = 0, 1, \dots, n$). Giúp giáo viên tính chính xác xác suất nhiều phép thử Bernoulli độc lập mà không cần bấm máy tính từng số hạng.
- **Chương trình Toán phổ thông VN:** Toán 11–12 Chuyên đề Xác suất (Phép thử Bernoulli và Phân phối nhị thức $B(n,p)$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Giá trị $p$ có thể nhập là phân số như `1/4` hoặc `0.3`.
- **Edge Cases:** Nếu $n < 1$, không nguyên, hoặc $p \notin [0,1]$: báo `invalid-domain`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBinomial{id=nhi_thuc, n=10, p=0.3}
$E(X) = \StatExpected{nhi_thuc}$,
$V(X) = \StatVariance{nhi_thuc}$,
$P(X \le 3) = \StatProbLe{id=nhi_thuc, x=3, round=4}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > $E(X) = 3$, $V(X) = 2.1$, $P(X \le 3) = 0.6496$.
- **Giải phẫu hoạt động bên dưới:**
  - Sinh `values_fp_seq` = `{0, 1, ..., 10}`, 11 xác suất $P(X=k)$ bằng hàm tính tổ hợp an toàn, `meta_prop[distribution] = binomial`.

---

### Lệnh 7: `\StatCreateBernoulli`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateBernoulli{id=<tên_id>, p=<p>}`
- **`expl3` API:** `\faststats_create_bernoulli:nn {#1: id} {#2: p}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `p` | Bắt buộc | Xác suất thành công $p \in [0, 1]$ | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tạo **Phân phối Bernoulli** $X \in \{0, 1\}$ với $P(X=1)=p, P(X=0)=1-p$ (trường hợp riêng $B(1, p)$), dùng làm đơn vị cơ bản để minh họa phép thử đơn hoặc cộng các biến độc lập qua `\StatConvolutionRV`.
- **Chương trình Toán phổ thông VN:** Toán 11–12 Chuyên đề Xác suất (Phân phối Bernoulli).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Hỗ trợ biểu thức phân số cho `p`, ví dụ `p=1/6`.
- **Edge Cases:** Báo `invalid-probability` nếu $p < 0$ hoặc $p > 1$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBernoulli{id=tung_xu, p=0.6}
$E(X) = \StatExpected{tung_xu}$,
$V(X) = \StatVariance{tung_xu}$,
$\sigma(X) = \StatStdDev{id=tung_xu, round=4}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > $E(X) = 0.6$, $V(X) = 0.24$, $\sigma(X) = 0.4899$.
- **Giải phẫu hoạt động bên dưới:**
  - `values_fp_seq` = `{0, 1}`, `weights_fp_seq` = `{0.4, 0.6}`, `meta_prop[distribution] = bernoulli`.

---

### Lệnh 8: `\StatCreateHypergeometric`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateHypergeometric{id=<tên_id>, N=<N>, K=<K>, n=<n>}`
- **`expl3` API:** `\faststats_create_hypergeometric:nnnn {#1: id} {#2: N} {#3: K} {#4: n}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `N` | Bắt buộc | Kích thước tổng thể $N \ge 1$ nguyên | — |
| `K` | Bắt buộc | Số phần tử thành công trong tổng thể ($0 \le K \le N$) | — |
| `n` | Bắt buộc | Số phần tử rút ngẫu nhiên không hoàn lại ($1 \le n \le N$) | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tự động lập bảng phân bố xác suất cho **bài toán chọn ngẫu nhiên không hoàn lại** (rút bi từ hộp, chọn học sinh vào đội tuyển, kiểm tra lô hàng phế phẩm):
$$P(X = k) = \frac{C_K^k \cdot C_{N-K}^{n-k}}{C_N^n}, \quad \max(0, n+K-N) \le k \le \min(n, K).$$
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Xác suất cổ điển dùng tổ hợp & Chuyên đề phân phối siêu bội).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Lưu ý phân biệt chữ hoa `N`, `K` và chữ thường `n`.
- **Edge Cases:** Nếu vi phạm miền nguyên $N \ge 1$, $0 \le K \le N$, $1 \le n \le N$: báo `invalid-domain`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
% Hộp có N=10 bi (K=4 bi đỏ), lấy ngẫu nhiên n=3 bi
\StatCreateHypergeometric{id=rut_bi, N=10, K=4, n=3}
Số bi đỏ trung bình: $E(X) = \StatExpected{rut_bi}$,
$P(X = 2) = \StatProbEq{id=rut_bi, x=2, round=4}$,
$P(X \ge 1) = \StatProbGe{id=rut_bi, x=1, round=4}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Số bi đỏ trung bình: $E(X) = 1.2$, $P(X = 2) = 0.3$, $P(X \ge 1) = 0.8333$.
- **Giải phẫu hoạt động bên dưới:**
  - Sinh $k \in \{0, 1, 2, 3\}$ với xác suất `{1/6, 1/2, 3/10, 1/30}`, `mean=1.2`, `meta_prop[distribution] = hypergeometric`.

---

### Lệnh 9: `\StatCreateDiscreteUniform`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateDiscreteUniform{id=<tên_id>, a=<a>, b=<b>, step=<bước>}`
- **`expl3` API:** `\faststats_create_discrete_uniform:nnnn {#1: id} {#2: a} {#3: b} {#4: step}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `a` | Bắt buộc | Giá trị nhỏ nhất $a$ | — |
| `b` | Bắt buộc | Giá trị lớn nhất $b \ge a$ | — |
| `step` | Tùy chọn | Bước nhảy $s > 0$ | `1` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tạo **Phân phối Đều rời rạc** trên dãy $a, a+s, \dots, b$ với xác suất đồng đều $1/m$ tại mỗi giá trị (ví dụ gieo xúc xắc 6 mặt $a=1, b=6$, chọn số ngẫu nhiên từ 1 đến 10).
- **Chương trình Toán phổ thông VN:** Toán 11–12 (Biến ngẫu nhiên rời rạc đồng khả năng).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu `step` không chia hết $(b-a)$, chuỗi dừng tại phần tử lớn nhất $\le b$.
- **Edge Cases:** Báo `invalid-domain` nếu $b < a$ hoặc `step <= 0`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateDiscreteUniform{id=xuc_xac, a=1, b=6}
$E(X) = \StatExpected{xuc_xac}$,
$V(X) = \StatVariance{id=xuc_xac, round=4}$,
$P(X \le 2) = \StatProbLe{id=xuc_xac, x=2, round=4}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > $E(X) = 3.5$, $V(X) = 2.9167$, $P(X \le 2) = 0.3333$.
- **Giải phẫu hoạt động bên dưới:**
  - `values_fp_seq` = `{1, 2, 3, 4, 5, 6}`, mỗi xác suất bằng `1/6`, `mean=3.5`, `var_pop=35/12`.

---

### Lệnh 10: `\StatCreateGeometricTruncated`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateGeometricTruncated{id=<tên_id>, p=<p>, max_trials=<M>, overflow_mode=<absorb|truncate>}`
- **`expl3` API:** `\faststats_create_geometric_truncated:nnnn {#1: id} {#2: p} {#3: max_trials} {#4: overflow_mode}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `p` | Bắt buộc | Xác suất thành công ở mỗi lần thử ($0 < p \le 1$) | — |
| `max_trials` | Bắt buộc | Số phép thử tối đa $M \ge 1$ nguyên | — |
| `overflow_mode` | Tùy chọn | `absorb` (dồn phần dư vào lần $M$ để $\sum p_i=1$) \| `truncate` (cắt cụt) | `absorb` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Mô hình hóa **bài toán thử đến khi thành công lần đầu** (bắn bia đến khi trúng, gọi điện đến khi bắt máy, thi sát hạch tối đa $M$ lần) trong giới hạn hữu hạn $M$ phép thử.
- **Chương trình Toán phổ thông VN:** Toán 11–12 (Xác suất có điều kiện / quy tắc nhân xác suất phép thử độc lập).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Chế độ mặc định `overflow_mode = absorb` đảm bảo tổng xác suất luôn bằng đúng `1` (ý nghĩa: *"dừng ở lần thứ $M$ dù trúng hay trượt"*). Nếu dùng `truncate`, phần xác suất còn lại $(1-p)^M$ bị cắt bỏ và engine phát cảnh báo `rv-sum-mismatch`.
- **Edge Cases:** Báo `invalid-domain` nếu $p \le 0$ hoặc $p > 1$ hoặc `max_trials < 1`; báo `invalid-option` nếu `overflow_mode` khác `absorb`/`truncate`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGeometricTruncated{id=thi_lai, p=0.7, max_trials=3, overflow_mode=absorb}
$P(X=1) = \StatProbEq{id=thi_lai, x=1}$,
$P(X=2) = \StatProbEq{id=thi_lai, x=2}$,
$P(X=3) = \StatProbEq{id=thi_lai, x=3}$,
$E(X) = \StatExpected{thi_lai}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > $P(X=1) = 0.7$, $P(X=2) = 0.21$, $P(X=3) = 0.09$, $E(X) = 1.39$.
- **Giải phẫu hoạt động bên dưới:**
  - `values_fp_seq` = `{1, 2, 3}`, `weights_fp_seq` = `{0.7, 0.21, 0.09}` (với `0.09 = (1-0.7)^2` do `absorb`), tổng bằng `1`.

---

## PHÂN NHÓM 3C: CHUỖI THỜI GIAN & CHUỖI NHÃN (`type = series`, `multiseries`, 3 LỆNH)

---

### Lệnh 11: `\StatCreateSeries`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateSeries{id=<tên_id>, data={<nhãn1/v1, nhãn2/v2, ...>}}`
- **`expl3` API:** `\faststats_create_series:nn {#1: id} {#2: pairs}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `data` | Bắt buộc | `clist` các cặp `nhãn_i/giá_trị_i` (nhãn là thời điểm/danh mục, giá trị là số thực) | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Nạp **chuỗi số liệu theo thời gian hoặc theo danh mục** (doanh thu theo quý, dân số theo năm, lượng mưa theo tháng) để tính mức tăng tuyệt đối (`\StatGrowthAbs`), tốc độ tăng trưởng % (`\StatGrowthRate`), tăng trưởng kép bình quân năm (`\StatCAGR`) hoặc xuất tọa độ vẽ biểu đồ đường/cột (`\StatExportCoords`).
- **Chương trình Toán phổ thông VN:** Toán 7–8 (Biểu đồ đoạn thẳng, đọc và phân tích xu hướng tăng trưởng theo thời gian).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Thứ tự nhãn được giữ nguyên hoàn toàn theo trình tự thời gian. Giá trị có thể âm (lỗ kinh doanh, nhiệt độ âm).
- **Edge Cases:** Báo `empty-input` nếu rỗng; `empty-label` nếu nhãn bị bỏ trống; `malformed-pair` nếu thiếu dấu `/`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastStats}
\begin{document}
\StatCreateSeries{
  id=doanh_thu,
  data={2021/120, 2022/150, 2023/180, 2024/240}
}
Tăng tuyệt đối 2021--2024: \StatGrowthAbs{id=doanh_thu, t1=2021, t2=2024} tỷ,
Tốc độ tăng 2021--2022: \StatGrowthRate{id=doanh_thu, t1=2021, t2=2022}\%,
CAGR: \StatCAGR{id=doanh_thu, round=2}\%.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tăng tuyệt đối 2021--2024: 120 tỷ, Tốc độ tăng 2021--2022: 25%, CAGR: 25.99%.
- **Giải phẫu hoạt động bên dưới:**
  - `type_tl` = `series`.
  - `labels_seq` = `{2021, 2022, 2023, 2024}`, `values_fp_seq` = `{120, 150, 180, 240}`.

---

### Lệnh 12: `\StatCreateSeriesLists`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateSeriesLists{id=<tên_id>, labels={<nhãn1, ...>}, values={<v1, ...>}}`
- **`expl3` API:** `\faststats_create_series_lists:nnn {#1: id} {#2: labels} {#3: values}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `labels` | Bắt buộc | `clist` nhãn các mốc thời gian / danh mục | — |
| `values` | Bắt buộc | `clist` các giá trị số tương ứng | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Phiên bản 2 danh sách tách rời của `\StatCreateSeries`, bắt buộc dùng khi **nhãn thời gian có chứa dấu `/`** (như ngày tháng `15/11`, `20/11`, năm học `2023/24`).
- **Chương trình Toán phổ thông VN:** Toán 7–8 (chuỗi số liệu ngày/tháng dạng `dd/mm`).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Độ dài `labels` và `values` phải bằng nhau.
- **Edge Cases:** Báo `length-mismatch` nếu hai danh sách lệch độ dài; `empty-label` nếu nhãn rỗng.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastStats}
\begin{document}
\StatCreateSeriesLists{
  id=gia_vang,
  labels={01/11, 08/11, 15/11},
  values={80, 84, 82}
}
Mức thay đổi 01/11--15/11: \StatGrowthAbs{id=gia_vang, t1=01/11, t2=15/11},
Trung bình: \StatMean{id=gia_vang, round=2}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Mức thay đổi 01/11--15/11: 2, Trung bình: 82.
- **Giải phẫu hoạt động bên dưới:**
  - `labels_seq` = `{01/11, 08/11, 15/11}`, `values_fp_seq` = `{80, 84, 82}`.

---

### Lệnh 13: `\StatCreateMultiSeries`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateMultiSeries{id=<tên_id>, labels={<nhãn1, ...>}, series={<Tên1: v11, v12, ...; Tên2: v21, v22, ...>}}`
- **`expl3` API:** `\faststats_create_multi_series:nnn {#1: id} {#2: labels} {#3: series_spec}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `labels` | Bắt buộc | `clist` nhãn trục chung cho tất cả chuỗi | — |
| `series` | Bắt buộc | Các chuỗi tách bởi `;`, mỗi chuỗi dạng `Tên_chuỗi: v1, v2, ...` | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Lưu trữ **nhiều chuỗi dữ liệu song song** trên cùng một trục nhãn (ví dụ so sánh sản lượng Lúa và Ngô qua 4 năm, hoặc điểm Toán của lớp A và lớp B qua 4 kỳ thi) để duyệt vẽ biểu đồ cột ghép / đa đường bằng `\StatMapMultiSeries`, hoặc tách từng chuỗi ra bằng `\StatExtractSeries`.
- **Chương trình Toán phổ thông VN:** Toán 6–8 (Biểu đồ cột kép, biểu đồ đoạn thẳng kép so sánh 2–3 đối tượng).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Mỗi chuỗi trong `series` phải có số lượng giá trị bằng đúng số nhãn trong `labels`.
- **Edge Cases:** Báo `length-mismatch` nếu số phần tử của một chuỗi không khớp với số lượng `labels`; `duplicate-series-label` nếu trùng tên chuỗi.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastStats}
\begin{document}
\StatCreateMultiSeries{
  id=xuat_khau,
  labels={2021, 2022, 2023},
  series={Gạo: 6.2, 7.1, 8.1; Cà phê: 1.6, 1.8, 1.6}
}
\StatMapMultiSeries{id=xuat_khau}{
  Chuỗi #1 (#2): [#3].\par
}
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Chuỗi 1 (Gạo): [6.2, 7.1, 8.1].
  > Chuỗi 2 (Cà phê): [1.6, 1.8, 1.6].
- **Giải phẫu hoạt động bên dưới:**
  - `type_tl` = `multiseries`, `labels_seq` = `{2021, 2022, 2023}`, `series_prop` lưu khóa `Gạo` và `Cà phê` cùng thứ tự.

---

## PHÂN NHÓM 3D: DỮ LIỆU 2 CHIỀU & BẢNG CHÉO (`type = bivariate`, `contingency`, 4 LỆNH)

---

### Lệnh 14: `\StatCreateBivariate`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateBivariate{id=<tên_id>, data={<(x1;y1), (x2;y2), ...>}}` *(cũng hỗ trợ `x1/y1, x2/y2`)*
- **`expl3` API:** `\faststats_create_bivariate:nn {#1: id} {#2: pairs}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `data` | Bắt buộc | `clist` cặp tọa độ `(x_i; y_i)` hoặc `x_i/y_i` (tối thiểu 2 điểm) | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Nạp mẫu số liệu **2 biến định lượng $(X, Y)$** để phân tích tương quan tuyến tính (hệ số tương quan Pearson $r$, hệ số xác định $R^2$) và lập phương trình đường thẳng hồi quy thực nghiệm $\hat{y} = ax + b$, kèm dự báo giá trị $\hat{y}(x_0)$.
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Bài toán thực tế liên hệ giữa 2 đại lượng, hồi quy tuyến tính và dự báo số liệu).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu dùng ký hiệu `(x;y)`, nên bọc trong ngoặc tròn như `(1;2), (2;4)` (không dùng dấu phẩy bên trong `(x,y)` trừ khi bọc thêm `{...}`).
- **Edge Cases:** Yêu cầu tối thiểu **2 điểm**; nếu $< 2$ điểm sẽ báo `insufficient-points`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBivariate{
  id=gio_hoc_diem,
  data={(1;4), (2;5.5), (3;6.5), (4;8), (5;9)}
}
Hệ số tương quan: $r = \StatPearsonR{id=gio_hoc_diem, round=4}$,
Đường hồi quy: $\hat{y} = \StatRegSlope{id=gio_hoc_diem, round=2}x + \StatRegIntercept{id=gio_hoc_diem, round=2}$,
Dự báo tại $x=6$: $\hat{y}(6) = \StatPredictY{id=gio_hoc_diem, x=6, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Hệ số tương quan: $r = 0.9963$, Đường hồi quy: $\hat{y} = 1.25x + 2.85$, Dự báo tại $x=6$: $\hat{y}(6) = 10.35$.
- **Giải phẫu hoạt động bên dưới:**
  - `type_tl` = `bivariate`.
  - `values_fp_seq` ($X$) = `{1, 2, 3, 4, 5}`, `y_values_fp_seq` ($Y$) = `{4, 5.5, 6.5, 8, 9}`, `weights_fp_seq` = `{1, 1, 1, 1, 1}`.

---

### Lệnh 15: `\StatCreateBivariateLists`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateBivariateLists{id=<tên_id>, x={<x1, ...>}, y={<y1, ...>}}`
- **`expl3` API:** `\faststats_create_bivariate_lists:nnn {#1: id} {#2: x_list} {#3: y_list}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `x` | Bắt buộc | `clist` các giá trị biến độc lập $X$ | — |
| `y` | Bắt buộc | `clist` các giá trị biến phụ thuộc $Y$ | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Nạp mẫu 2 chiều từ 2 danh sách tách rời `x` và `y` (phù hợp khi chép từ bảng ngang 2 dòng: dòng 1 là $x$, dòng 2 là $y$).
- **Chương trình Toán phổ thông VN:** Toán 10–12 (bảng số liệu thực nghiệm hai đại lượng $x, y$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Độ dài `x` và `y` phải bằng nhau và $\ge 2$.
- **Edge Cases:** Báo `length-mismatch` nếu số phần tử lệch nhau; `insufficient-points` nếu $< 2$ điểm.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBivariateLists{
  id=chieu_cao_can_nang,
  x={150, 160, 170, 180},
  y={45, 53, 62, 70}
}
$\bar{x} = \StatMeanX{chieu_cao_can_nang}$,
$\bar{y} = \StatMeanY{chieu_cao_can_nang}$,
$R^2 = \StatRSquared{id=chieu_cao_can_nang, round=4}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > $\bar{x} = 165$, $\bar{y} = 57.5$, $R^2 = 0.9993$.
- **Giải phẫu hoạt động bên dưới:**
  - `values_fp_seq` = `{150, 160, 170, 180}`, `y_values_fp_seq` = `{45, 53, 62, 70}`, `n=4`.

---

### Lệnh 16: `\StatCreateBivariateWeighted`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateBivariateWeighted{id=<tên_id>, data={<(x1;y1)/w1, (x2;y2)/w2, ...>}}`
- **`expl3` API:** `\faststats_create_bivariate_weighted:nn {#1: id} {#2: triplets}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `data` | Bắt buộc | `clist` bộ ba `(x_i; y_i)/w_i` với $w_i \ge 0$ | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Nạp mẫu 2 chiều có **tần số / trọng số $w_i$** (ví dụ cặp $(x_i, y_i)$ xuất hiện $w_i$ lần trong bảng tương quan rút gọn).
- **Chương trình Toán phổ thông VN:** Bảng tương quan 2 chiều có tần số lặp, tính hiệp phương sai và hồi quy có trọng số.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Phải có ít nhất 2 cặp tọa độ và tổng trọng số $> 0$.
- **Edge Cases:** Báo `negative-weight` nếu $w_i < 0$; `insufficient-points` nếu $< 2$ điểm; `malformed-triplet` nếu sai cú pháp `(x;y)/w`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBivariateWeighted{
  id=biv_w,
  data={(1;2)/3, (2;4)/4, (3;6)/3}
}
Tổng trọng số: \StatN{biv_w},
$\text{Cov}_{\text{pop}}(X,Y) = \StatCovPop{biv_w}$,
$r = \StatPearsonR{biv_w}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tổng trọng số: 10, $\text{Cov}_{\text{pop}}(X,Y) = 1.2$, $r = 1$.
- **Giải phẫu hoạt động bên dưới:**
  - `values_fp_seq` = `{1, 2, 3}`, `y_values_fp_seq` = `{2, 4, 6}`, `weights_fp_seq` = `{3, 4, 3}`, `n=10`.

---

### Lệnh 17: `\StatCreateContingency`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateContingency{id=<tên_id>, rows={<h1, h2, ...>}, cols={<c1, c2, ...>}, data={<r1c1, r1c2, ...; r2c1, r2c2, ...>}}`
- **`expl3` API:** `\faststats_create_contingency:nnnn {#1: id} {#2: rows} {#3: cols} {#4: matrix_tl}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `rows` | Bắt buộc | `clist` nhãn các hàng ($R$ hàng) | — |
| `cols` | Bắt buộc | `clist` nhãn các cột ($C$ cột) | — |
| `data` | Bắt buộc | Ma trận $R \times C$ các tần số $\ge 0$ (hàng cách nhau bởi `;`, cột bởi `,`) | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Nạp **bảng chéo 2 chiều (Bảng tiếp liên $R \times C$)** giữa hai biến định tính (ví dụ: Giới tính $\times$ Khối thi, hoặc Bệnh nhân Dùng thuốc/Giả dược $\times$ Khỏi/Không khỏi) để tính tổng biên hàng/cột, tần số kỳ vọng, thống kê kiểm định $\chi^2$ (Chi-square), hệ số Cramér's $V$, hoặc trích xuất phân phối biên (`\StatMarginalize`) và phân phối có điều kiện (`\StatConditionalSlice`).
- **Chương trình Toán phổ thông VN:** Toán 12 (Xác suất có điều kiện qua bảng thống kê $2 \times 2$, công thức Bayes từ bảng số liệu thực tế).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Số hàng của `data` (tách bằng `;`) phải khớp số nhãn `rows`, và số cột mỗi hàng phải khớp số nhãn `cols`.
- **Edge Cases:** Báo `matrix-dim-mismatch` nếu kích thước `data` không khớp `rows` $\times$ `cols`; `negative-weight` nếu có ô âm.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastStats}
\begin{document}
\StatCreateContingency{
  id=khao_sat_2x2,
  rows={Nam, Nữ},
  cols={Thích, Không},
  data={30, 10; 20, 40}
}
Tổng số người: \StatN{khao_sat_2x2},
Tổng hàng Nam: \StatRowTotal{id=khao_sat_2x2, row=Nam},
Ô (Nữ, Thích): \StatCellAt{id=khao_sat_2x2, row=Nữ, col=Thích},
$\chi^2 = \StatChiSquare{id=khao_sat_2x2, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tổng số người: 100, Tổng hàng Nam: 40, Ô (Nữ, Thích): 20, $\chi^2 = 16.67$.
- **Giải phẫu hoạt động bên dưới:**
  - `type_tl` = `contingency`, `row_labels_seq` = `{Nam, Nữ}`, `col_labels_seq` = `{Thích, Không}`, `matrix_fp_seq` = `{30, 10, 20, 40}`.

---

## PHẦN KẾT LUẬN: BẢNG TRA CỨU NHANH (QUICK SELECTION MATRIX)

*"Khi nào dùng lệnh nào?" — Chọn đúng lệnh trong 3 giây:*

| Bài toán / Dữ liệu bạn có | Kiểu lưu trữ | Dùng lệnh nào? |
|---|---|---|
| Bảng phân bố xác suất $X$ cho sẵn $(x_i, p_i)$ | `rv` | `\StatCreateRV` / `...Lists` / `...Table` |
| Bảng phân bố xác suất có **1 ô `?` chưa biết** | `rv` | `\StatCreateRVAutoLast` |
| Cho hàm phân phối tích lũy $F(x_i) = P(X \le x_i)$ | `rv` | `\StatCreateRVCumDist` |
| Phép thử lặp $n$ lần độc lập, xác suất thành công $p$: $B(n, p)$ | `rv` | `\StatCreateBinomial` |
| Phép thử đơn Thành công/Thất bại: $\text{Bernoulli}(p)$ | `rv` | `\StatCreateBernoulli` |
| Rút **không hoàn lại** $n$ phần tử từ tổng thể $N$ có $K$ đạt chuẩn | `rv` | `\StatCreateHypergeometric` |
| Chọn đồng khả năng trên dãy cách đều $a \dots b$ | `rv` | `\StatCreateDiscreteUniform` |
| Thử đến khi thành công lần đầu (tối đa `max_trials` lần) | `rv` | `\StatCreateGeometricTruncated` |
| Chuỗi số liệu 1 chiều theo thời gian (năm, quý, tháng) | `series` | `\StatCreateSeries` *(hoặc `...Lists` nếu nhãn có `/`)* |
| Nhiều chuỗi song song chung 1 trục nhãn thời gian | `multiseries` | `\StatCreateMultiSeries` |
| Cặp dữ liệu 2 biến định lượng $(x_i, y_i)$ để hồi quy tuyến tính | `bivariate` | `\StatCreateBivariate` / `...Lists` / `...Weighted` |
| Bảng chéo 2 chiều $R \times C$ giữa 2 thuộc tính (tính $\chi^2$, xác suất có ĐK) | `contingency` | `\StatCreateContingency` |
