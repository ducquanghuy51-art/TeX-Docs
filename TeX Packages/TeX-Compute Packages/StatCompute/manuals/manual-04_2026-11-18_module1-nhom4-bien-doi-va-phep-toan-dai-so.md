# SỔ TAY HƯỚNG DẪN SỬ DỤNG THỰC TẾ `fastStats.sty`
## Phân hệ: Module 1 — Nhóm 4: Biến đổi & Phép toán Đại số (24 Transformations & Algebraic Operations)

- **Gói LaTeX3:** `fastStats.sty` (v1.0 Production — Headless Statistical & Probability Backend)
- **Đối tượng độc giả:** Giáo viên Toán THCS/THPT, tác giả sách, người soạn đề thi Chương trình GDPT 2018 (Lớp 10–12)
- **Ngày biên soạn:** `2026-11-18`
- **File mã nguồn đối chiếu:** `module1/faststats-m1-transform.code.tex`
- **Phạm vi:** 24 lệnh biến đổi & đại số trên dataset, chia làm 5 phân nhóm:
  - **Phân nhóm 4A:** Phép biến đổi Đại số & Hàm số (6 lệnh)
  - **Phân nhóm 4B:** Lọc, Loại bỏ Ngoại lệ & Cắt lát (5 lệnh)
  - **Phân nhóm 4C:** Tổ hợp, Nối & Phép toán Tập hợp nhiều Dataset (5 lệnh)
  - **Phân nhóm 4D:** Chuyển đổi Cấu trúc & Mức độ Chi tiết (4 lệnh)
  - **Phân nhóm 4E:** Trích xuất Chiều & Chiếu Dữ liệu Đa biến (4 lệnh)

---

## PHẦN MỞ ĐẦU: TỔNG QUAN & NGUYÊN TẮC AN TOÀN BỘ NHỚ

Module 1 — Nhóm 4 đóng vai trò **bộ xử lý biến đổi dữ liệu (Data Pipeline)** cho `fastStats.sty`. Thay vì phải tự tính tay lại toàn bộ bảng số liệu sau khi nhân đôi điểm số, cộng thêm điểm khuyến khích, loại bỏ điểm ngoại lai hay gộp dữ liệu của hai lớp 12A và 12B, bạn chỉ cần gọi một lệnh biến đổi để sinh ra `new_id` mới và truy vấn ngay bằng các Getter ở Module 2.

### 3 Quy ước kỹ thuật cốt lõi của Nhóm 4
1. **An toàn khi ghi đè tại chỗ (`new_id == src_id`):** Mọi lệnh biến đổi đều tính toán toàn bộ kết quả trên các biến tạm cục bộ (`\l__faststats_...`) trước khi commit vào bộ nhớ toàn cục. Do đó, bạn hoàn toàn có thể đặt `new_id=diem, src_id=diem` để cập nhật trực tiếp mà không bao giờ bị hỏng dữ liệu giữa chừng.
2. **Bảo toàn Metadata:** Khi biến đổi một dataset có sẵn, các khóa metadata quan trọng như `round`, `quantile_method`, `var_mode`, `title`, `unit` được tự động sao chép sang `new_id`.
3. **Biểu thức tham chiếu `#1` / `x`:** Trong `\StatTransformMap` và `\StatFilter`, phần tử đang xét được truyền qua `#1` (hoặc biến `x` tự động thế vào biểu thức `l3fp`).

---

## PHÂN NHÓM 4A: PHÉP BIẾN ĐỔI ĐẠI SỐ & HÀM SỐ (6 LỆNH)

---

### Lệnh 1: `\StatTransformLinear`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatTransformLinear{new_id=<id_mới>, src_id=<id_nguồn>, a=<a>, b=<b>, axis=<x|y|both>}`
- **`expl3` API:** `\faststats_transform_linear:nnnn {#1: new_id} {#2: src_id} {#3: a} {#4: b}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh dataset đích | — |
| `src_id` | Bắt buộc | Định danh dataset nguồn (`raw`, `freq`, `grouped`, `rv`, `series`, `bivariate`) | — |
| `a` | Bắt buộc | Hệ số nhân $a$ (`l3fp`) | — |
| `b` | Tùy chọn | Hằng số cộng $b$ (`l3fp`) | `0` |
| `axis` | Tùy chọn | Chỉ dùng cho `bivariate`: `x` \| `y` \| `both` | `x` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Thực hiện phép biến đổi tuyến tính $Y = aX + b$ trên toàn bộ giá trị (hoặc biên khoảng `[a \cdot l_i + b; a \cdot u_i + b)` nếu là `grouped`). Khi $a < 0$ trên `grouped`, engine tự động đảo ngược đầu mút và sắp lại thứ tự lớp để khoảng vẫn tăng dần hợp lệ!
- **Chương trình Toán phổ thông VN:** Toán 10 & 12 (Chứng minh và kiểm nghiệm tính chất $\bar{y} = a\bar{x} + b$, $s_Y = |a| s_X$, $\Delta_{Q}(Y) = |a| \Delta_Q(X)$; đổi đơn vị đo từ cm sang m hoặc $^{\circ}\text{C}$ sang $^{\circ}\text{F}$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu $a = 0$, toàn bộ giá trị quy về hằng số $b$ và engine phát cảnh báo `degenerate-scale`.
- **Edge Cases:** Báo `incompatible-type` nếu `src_id` là `categorical` hoặc `contingency`; `degenerate-scale` khi $a = 0$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=goc, values={4, 5, 6, 7, 8}}
\StatTransformLinear{new_id=moi, src_id=goc, a=2, b=1}
Gốc: $\bar{x} = \StatMean{goc}$, $s = \StatSDSample{id=goc, round=2}$.\\
Sau $y = 2x + 1$: $\bar{y} = \StatMean{moi}$, $s_y = \StatSDSample{id=moi, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Gốc: $\bar{x} = 6$, $s = 1.58$.
  > Sau $y = 2x + 1$: $\bar{y} = 13$, $s_y = 3.16$.
- **Giải phẫu hoạt động bên dưới:**
  - `moi` nhận `values_fp_seq = {9, 11, 13, 15, 17}`, tính lại `mean=13`, `sd_sample = 2 * 1.5811...`.

---

### Lệnh 2: `\StatStandardize`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatStandardize{new_id=<id_mới>, src_id=<id_nguồn>, mode=<sample|pop>}`
- **`expl3` API:** `\faststats_standardize:nnn {#1: new_id} {#2: src_id} {#3: mode}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh dataset đích | — |
| `src_id` | Bắt buộc | Định danh dataset nguồn (`raw`, `freq`, `grouped`, `rv`, `series`) | — |
| `mode` | Tùy chọn | Dùng $s$ mẫu (`sample`) hay $\sigma$ tổng thể (`pop`) | `sample` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Chuẩn hóa điểm $Z$ theo công thức $z_i = \frac{x_i - \bar{x}}{s}$ (hoặc chia cho $\sigma$ khi `mode=pop`), đưa mẫu về trung bình $0$ và độ lệch chuẩn $1$.
- **Chương trình Toán phổ thông VN:** Toán 10–12 (So sánh vị thế tương đối của học sinh ở hai môn học/kỳ thi có thang điểm và độ phân tán khác nhau bằng $z$-score).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu chọn `mode=pop`, $\bar{z} = 0$ và $\sigma_z = 1$. Nếu `mode=sample`, $s_z = 1$.
- **Edge Cases:** Nếu mọi phần tử bằng nhau ($s = 0$): báo `zero-variance` vì không thể chia cho 0.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=diem_ly, values={5, 6, 7, 8, 9}}
\StatStandardize{new_id=z_ly, src_id=diem_ly, mode=pop}
Trung bình sau chuẩn hóa: \StatMean{id=z_ly, round=2},
Độ lệch chuẩn tổng thể: \StatSDPop{id=z_ly, round=2}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Trung bình sau chuẩn hóa: 0, Độ lệch chuẩn tổng thể: 1.
- **Giải phẫu hoạt động bên dưới:**
  - Với $\bar{x}=7, \sigma=\sqrt{2}$, `z_ly` lưu `{-1.4142..., -0.7071..., 0, 0.7071..., 1.4142...}`.

---

### Lệnh 3: `\StatCenter`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCenter{new_id=<id_mới>, src_id=<id_nguồn>}`
- **`expl3` API:** `\faststats_center:nn {#1: new_id} {#2: src_id}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh dataset đích | — |
| `src_id` | Bắt buộc | Định danh dataset nguồn (`raw`, `freq`, `grouped`, `rv`, `series`) | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Dịch chuyển toàn bộ mẫu về gốc $0$ bằng phép trừ giá trị trung bình ($x_i' = x_i - \bar{x}$), giúp quan sát trực tiếp độ lệch của từng phần tử so với trung bình cộng mà không làm thay đổi phương sai.
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Khảo sát độ lệch $x_i - \bar{x}$, kiểm chứng $\sum (x_i - \bar{x}) = 0$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Tương đương `\StatTransformLinear` với `a=1, b=-\bar{x}` nhưng tự động lấy $\bar{x}$.
- **Edge Cases:** Báo `incompatible-type` nếu `src_id` không phải kiểu số 1 chiều.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=goc_c, values={10, 12, 14, 16, 18}}
\StatCenter{new_id=lech_c, src_id=goc_c}
$\bar{x}_{\text{mới}} = \StatMean{lech_c}$,
Giá trị đầu sau quy tâm: \StatValAt{id=lech_c, i=1},
Phương sai giữ nguyên: \StatVarPop{lech_c}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > $\bar{x}_{\text{mới}} = 0$, Giá trị đầu sau quy tâm: -4, Phương sai giữ nguyên: 8.
- **Giải phẫu hoạt động bên dưới:**
  - Trừ $\bar{x} = 14$ khỏi mọi phần tử $\to$ `{-4, -2, 0, 2, 4}`, `sum_x = 0`, `var_pop = 8`.

---

### Lệnh 4: `\StatScaleMinMax`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatScaleMinMax{new_id=<id_mới>, src_id=<id_nguồn>, min=<m>, max=<M>}`
- **`expl3` API:** `\faststats_scale_minmax:nnnn {#1: new_id} {#2: src_id} {#3: target_min} {#4: target_max}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh dataset đích | — |
| `src_id` | Bắt buộc | Định danh dataset nguồn (`raw`, `freq`, `grouped`, `series`) | — |
| `min` | Tùy chọn | Cận dưới đích $m$ | `0` |
| `max` | Tùy chọn | Cận trên đích $M > m$ | `1` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Co giãn tuyến tính toàn bộ mẫu từ đoạn $[\min(x), \max(x)]$ về đoạn $[m, M]$ (mặc định $[0, 1]$, hoặc quy đổi thang điểm về $[0, 10]$ / $[0, 100]$).
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Bài toán quy đổi thang điểm thi về thang 10 hoặc chuẩn hóa dữ liệu vào $[0, 1]$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu bỏ qua `min` và `max`, mặc định đưa về $[0, 1]$.
- **Edge Cases:** Báo `invalid-domain` nếu $M \le m$; báo `zero-range` nếu $\max(x) = \min(x)$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=thang_30, values={15, 20, 25, 30}}
\StatScaleMinMax{new_id=thang_10, src_id=thang_30, min=0, max=10}
Min mới: \StatMin{thang_10}, Max mới: \StatMax{thang_10},
Trung bình mới: \StatMean{thang_10}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Min mới: 0, Max mới: 10, Trung bình mới: 5.
- **Giải phẫu hoạt động bên dưới:**
  - Áp dụng $x' = \frac{x - 15}{30 - 15} \cdot 10 \to \{0, 3.333..., 6.666..., 10\}$, `mean=5`.

---

### Lệnh 5: `\StatTransformMap`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatTransformMap{new_id=<id_mới>, src_id=<id_nguồn>, expr=<biểu_thức>}`
- **`expl3` API:** `\faststats_transform_map:nnn {#1: new_id} {#2: src_id} {#3: expr}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh dataset đích | — |
| `src_id` | Bắt buộc | Định danh dataset nguồn (`raw`, `freq`, `series`) | — |
| `expr` | Bắt buộc | Biểu thức `l3fp` dùng `#1` hoặc `x` đại diện cho từng giá trị | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Áp dụng một **hàm số phi tuyến bất kỳ** $y_i = f(x_i)$ lên từng phần tử (ví dụ $x^2$, $\sqrt{x}$, $\ln(x)$, $10 \cdot \sqrt{x}$ để nâng điểm theo công thức căn bậc hai).
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Tính kỳ vọng của hàm biến ngẫu nhiên $E(X^2)$, hoặc biến đổi phi tuyến bảng số liệu).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu biểu thức có dấu phẩy hoặc ngoặc, bọc cẩn thận `expr={...}`.
- **Edge Cases:** Báo `incompatible-type` nếu dùng trên `grouped` hoặc `contingency` (hàm phi tuyến làm thay đổi quy tắc trung điểm của khoảng).

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=canh, values={1, 2, 3, 4}}
\StatTransformMap{new_id=dien_tich, src_id=canh, expr={#1 * #1}}
Diện tích trung bình: \StatMean{dien_tich},
Phần tử lớn nhất: \StatMax{dien_tich}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Diện tích trung bình: 7.5, Phần tử lớn nhất: 16.
- **Giải phẫu hoạt động bên dưới:**
  - Đánh giá `{1^2, 2^2, 3^2, 4^2} = {1, 4, 9, 16}`, `mean = 30/4 = 7.5`.

---

### Lệnh 6: `\StatNormalizeWeights`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatNormalizeWeights{new_id=<id_mới>, src_id=<id_nguồn>, target=<tổng_đích>}`
- **`expl3` API:** `\faststats_normalize_weights:nnn {#1: new_id} {#2: src_id} {#3: target}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh dataset đích | — |
| `src_id` | Bắt buộc | Định danh dataset nguồn (`freq`, `grouped`, `categorical`, `rv`) | — |
| `target` | Tùy chọn | Tổng trọng số mong muốn sau chuẩn hóa $> 0$ (vd `1` cho tần suất, `100` cho `%`) | `1` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Quy đổi toàn bộ cột tần số $n_i$ về **tần số tương đối** (`target=1`) hoặc **tần suất phần trăm** (`target=100`) mà vẫn giữ nguyên mọi đặc trưng vị trí/phân tán của mẫu.
- **Chương trình Toán phổ thông VN:** Toán 9–11 (Chuyển bảng tần số sang bảng tần số tương đối / phần trăm).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu `target <= 0`: báo `invalid-domain`.
- **Edge Cases:** Báo `zero-total-weight` nếu tổng trọng số ban đầu bằng 0.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateFreq{id=ts_goc, data={5/4, 6/8, 7/12, 8/16}}
\StatNormalizeWeights{new_id=ts_pct, src_id=ts_goc, target=100}
Tổng phần trăm: \StatN{ts_pct}\%,
Tỷ lệ điểm 8: \StatFreqOf{id=ts_pct, x=8}\%,
Trung bình giữ nguyên: \StatMean{ts_pct}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tổng phần trăm: 100%, Tỷ lệ điểm 8: 40%, Trung bình giữ nguyên: 7.
- **Giải phẫu hoạt động bên dưới:**
  - Nhân mỗi trọng số với $100/40 = 2.5 \to$ `{10, 20, 30, 40}`, `n=100`, `mean=7`.

---

## PHÂN NHÓM 4B: LỌC, LOẠI BỎ NGOẠI LỆ & CẮT LÁT (5 LỆNH)

---

### Lệnh 7: `\StatFilter`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatFilter{new_id=<id_mới>, src_id=<id_nguồn>, where=<điều_kiện>, min=<cận_dưới>, max=<cận_trên>}` *(hỗ trợ `expr=...`)*
- **`expl3` API:** `\faststats_filter:nnnn {#1: new_id} {#2: src_id} {#3: where_expr} {#4: bounds_spec}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh dataset đích | — |
| `src_id` | Bắt buộc | Định danh dataset nguồn (`raw`, `freq`, `grouped`, `bivariate`, `series`) | — |
| `where` / `expr` | Tùy chọn | Biểu thức điều kiện `l3fp` với `#1` / `x` (vd `#1 >= 5`) | Rỗng |
| `min`, `max` | Tùy chọn | Lọc theo đoạn $[min, max]$ nếu không dùng `where` | `0`, `1` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Lọc ra tập con các quan sát thỏa mãn điều kiện (ví dụ chỉ xét học sinh đạt điểm $\ge 5.0$, hoặc các ngày có nhiệt độ $> 30^{\circ}\text{C}$) để thống kê riêng nhóm đạt chuẩn.
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Phân tích nhóm con đạt ngưỡng trong mẫu số liệu thực tế).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu truyền `where`, `where` được ưu tiên dùng trước `min`/`max`.
- **Edge Cases:** Nếu sau khi lọc không còn phần tử nào: báo lỗi `empty-after-filter`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=lop_toan, values={3.5, 4.5, 5.0, 6.5, 7.0, 8.5, 9.0}}
\StatFilter{new_id=dat_chuan, src_id=lop_toan, where={#1 >= 5}}
Số học sinh đạt từ 5.0 trở lên: \StatN{dat_chuan},
Điểm TB nhóm đạt chuẩn: \StatMean{id=dat_chuan, round=2}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Số học sinh đạt từ 5.0 trở lên: 5, Điểm TB nhóm đạt chuẩn: 7.2.
- **Giải phẫu hoạt động bên dưới:**
  - Loại bỏ `3.5, 4.5`, giữ lại `{5.0, 6.5, 7.0, 8.5, 9.0}`, `n=5`, `mean=7.2`.

---

### Lệnh 8: `\StatTrimOutliers`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatTrimOutliers{new_id=<id_mới>, src_id=<id_nguồn>, method=<iqr|zscore>, threshold=<ngưỡng>}`
- **`expl3` API:** `\faststats_trim_outliers:nnnn {#1: new_id} {#2: src_id} {#3: method} {#4: threshold}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh dataset đích | — |
| `src_id` | Bắt buộc | Định danh dataset nguồn (`raw`, `freq`) | — |
| `method` | Tùy chọn | `iqr` (quy tắc $1.5\cdot\text{IQR}$ chuẩn SGK) \| `zscore` ($|z| > k$) | `iqr` |
| `threshold` | Tùy chọn | Hệ số ngưỡng $k > 0$ | `1.5` (nếu `iqr`), `3` (nếu `zscore`) |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tự động phát hiện và **loại bỏ các giá trị bất thường (ngoại lai)** khỏi mẫu theo quy tắc $[Q_1 - 1.5\,\text{IQR};\, Q_3 + 1.5\,\text{IQR}]$ của SGK Toán 10, rồi tính lại trung bình và độ lệch chuẩn sau khi làm sạch mẫu.
- **Chương trình Toán phổ thông VN:** Toán 10 (KNTT, CTST, Cánh diều: Phát hiện giá trị bất thường bằng khoảng tứ phân vị và đánh giá mức độ ảnh hưởng đến số trung bình).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Kết hợp rất hay với `\StatOutliers` (in ra các số bị loại) và `\StatMean` (so sánh trước và sau khi loại ngoại lai).
- **Edge Cases:** Báo `invalid-domain` nếu `threshold <= 0`; `zero-variance` nếu dùng `zscore` trên mẫu hằng số.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=luong_nv, values={8, 9, 10, 10, 11, 12, 12, 50}}
Trước khi loại ngoại lai: $\bar{x} = \StatMean{luong_nv}$ (ngoại lai: \StatOutliers{luong_nv}).\\
\StatTrimOutliers{new_id=luong_sach, src_id=luong_nv, method=iqr}
Sau khi loại ngoại lai: $\bar{x}_{\text{sạch}} = \StatMean{id=luong_sach, round=2}$, $n = \StatN{luong_sach}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Trước khi loại ngoại lai: $\bar{x} = 15.25$ (ngoại lai: 50).
  > Sau khi loại ngoại lai: $\bar{x}_{\text{sạch}} = 10.29$, $n = 7$.
- **Giải phẫu hoạt động bên dưới:**
  - Tính `lower_fence=5, upper_fence=17`, loại bỏ `50`, tạo `luong_sach` gồm 7 phần tử `{8,9,10,10,11,12,12}`.

---

### Lệnh 9: `\StatTrimPercent`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatTrimPercent{new_id=<id_mới>, src_id=<id_nguồn>, alpha=<tỷ_lệ>}`
- **`expl3` API:** `\faststats_trim_percent:nnn {#1: new_id} {#2: src_id} {#3: alpha}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh dataset đích | — |
| `src_id` | Bắt buộc | Định danh dataset nguồn (`raw`, `freq`) | — |
| `alpha` | Bắt buộc | Tỷ lệ cắt bỏ ở **mỗi đầu** ($0 \le \alpha < 0.5$) | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Cắt bỏ $\lfloor \alpha \cdot n \rfloor$ phần tử nhỏ nhất và $\lfloor \alpha \cdot n \rfloor$ phần tử lớn nhất khỏi dataset (giống chấm điểm thể thao nghệ thuật bỏ điểm cao nhất và thấp nhất).
- **Chương trình Toán phổ thông VN:** Toán 10 (Bài toán tính điểm trung bình cắt đầu đuôi trong các cuộc thi).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu chỉ muốn lấy số trung bình cắt tỉa mà không cần lưu thành dataset mới, bạn có thể dùng trực tiếp getter `\StatTrimmedMean{id=..., alpha=...}`.
- **Edge Cases:** Báo `invalid-domain` nếu $\alpha < 0$ hoặc $\alpha \ge 0.5$; `insufficient-points` nếu sau khi cắt không còn phần tử nào.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=giam_khao, values={6.0, 8.0, 8.5, 8.5, 9.0, 9.0, 9.5, 10.0}}
\StatTrimPercent{new_id=gk_cat, src_id=giam_khao, alpha=0.15}
Còn lại \StatN{gk_cat} điểm ($\lfloor 0.15 \times 8 \rfloor = 1$ đầu mỗi bên bị cắt),
Trung bình: \StatMean{id=gk_cat, round=2}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Còn lại 6 điểm ($\lfloor 0.15 \times 8 \rfloor = 1$ đầu mỗi bên bị cắt), Trung bình: 8.75.
- **Giải phẫu hoạt động bên dưới:**
  - Cắt 1 phần tử đầu (`6.0`) và 1 phần tử cuối (`10.0`), còn `{8.0, 8.5, 8.5, 9.0, 9.0, 9.5}`.

---

### Lệnh 10: `\StatSlice`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatSlice{new_id=<id_mới>, src_id=<id_nguồn>, start=<i>, end=<j>, min=<m>, max=<M>}`
- **`expl3` API:** `\faststats_slice:nnnnnn {#1: new_id} {#2: src_id} {#3: start} {#4: end} {#5: min} {#6: max}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh dataset đích | — |
| `src_id` | Bắt buộc | Định danh dataset nguồn (`raw`, `freq`, `grouped`, `series`) | — |
| `start`, `end` | Tùy chọn | Chỉ số 1-based bắt đầu và kết thúc lát cắt | `1`, độ dài chuỗi |
| `min`, `max` | Tùy chọn | Cắt theo ngưỡng giá trị $[min, max]$ (nếu không dùng `start`/`end`) | `0`, `1` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Cắt một đoạn con liên tiếp của mẫu số liệu hoặc chuỗi thời gian (ví dụ chỉ xét quý 2 đến quý 4, hoặc chỉ lấy 5 phần tử giữa của dãy).
- **Chương trình Toán phổ thông VN:** Toán 7–10 (Phân tích chuỗi thời gian theo từng giai đoạn con).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Chỉ số `start` và `end` tính từ `1` (1-based).
- **Edge Cases:** Báo `invalid-slice-range` nếu `start < 1`, `end > length`, hoặc `start > end`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateSeries{id=nam_2024, data={T1/10, T2/12, T3/15, T4/14, T5/18, T6/20}}
\StatSlice{new_id=quy_2, src_id=nam_2024, start=4, end=6}
Số tháng Quý II: \StatGroupCount{quy_2},
Doanh thu TB Quý II: \StatMean{id=quy_2, round=2}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Số tháng Quý II: 3, Doanh thu TB Quý II: 17.33.
- **Giải phẫu hoạt động bên dưới:**
  - Trích phần tử 4..6 (`T4/14, T5/18, T6/20`) sang dataset `series` mới `quy_2`.

---

### Lệnh 11: `\StatTopK`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatTopK{new_id=<id_mới>, src_id=<id_nguồn>, k=<k>, mode=<top|bottom>, by=<val|freq>}`
- **`expl3` API:** `\faststats_top_k:nnnn {#1: new_id} {#2: src_id} {#3: k} {#4: mode}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh dataset đích | — |
| `src_id` | Bắt buộc | Định danh dataset nguồn (`raw`, `freq`, `categorical`, `series`) | — |
| `k` | Bắt buộc | Số lượng phần tử muốn lấy ($k \ge 1$ nguyên) | — |
| `mode` | Tùy chọn | `top` (lớn nhất) \| `bottom` (nhỏ nhất) | `top` |
| `by` | Tùy chọn | Tiêu chí xếp hạng: `val` (theo giá trị) \| `freq` (theo tần số) | `val` (`freq` với `categorical`) |

#### 2. Mục đích & Bối cảnh Ứng dụng
Lấy ra **Top $k$ giá trị cao nhất / thấp nhất** hoặc **Top $k$ nhóm phổ biến nhất** (ví dụ Top 3 điểm cao nhất lớp, Top 3 phương tiện được học sinh chọn nhiều nhất).
- **Chương trình Toán phổ thông VN:** Toán 6–10 (Xác định nhóm đứng đầu / cuối bảng xếp hạng).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu `k` lớn hơn số lượng phần tử hiện có, engine tự động lấy toàn bộ hiện có mà không lỗi.
- **Edge Cases:** Báo `invalid-domain` nếu $k < 1$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastStats}
\begin{document}
\StatCreateCategorical{id=mon_hoc, data={Toán/20, Văn/10, Anh/15, Lý/8, Hóa/7}}
\StatTopK{new_id=top2_mon, src_id=mon_hoc, k=2, mode=top, by=freq}
Top 1: \StatLabelAt{id=top2_mon, i=1} (\StatFreqAt{id=top2_mon, i=1}),
Top 2: \StatLabelAt{id=top2_mon, i=2} (\StatFreqAt{id=top2_mon, i=2}).
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Top 1: Toán (20), Top 2: Anh (15).
- **Giải phẫu hoạt động bên dưới:**
  - Sắp giảm dần theo tần số và cắt lấy 2 phần tử đầu `{Toán/20, Anh/15}`.

---

## PHÂN NHÓM 4C: TỔ HỢP, NỐI & PHÉP TOÁN TẬP HỢP NHIỀU DATASET (5 LỆNH)

---

### Lệnh 12: `\StatMerge`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatMerge{new_id=<id_mới>, ids={<id1, id2, ...>}}`
- **`expl3` API:** `\faststats_merge:nn {#1: new_id} {#2: ids_clist}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh dataset đích sau khi gộp | — |
| `ids` | Bắt buộc | `clist` từ 2 định danh dataset trở lên | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
**Gộp nhiều mẫu số liệu cùng loại** (ví dụ gộp bảng điểm lớp 11A và lớp 11B thành mẫu chung toàn khối) để tính trung bình cộng gộp, phương sai gộp và tứ phân vị chung. Với `freq` sẽ cộng dồn tần số các giá trị trùng; với `grouped` sẽ cộng dồn tần số các khoảng trùng khớp nhau.
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Bài toán gộp 2 mẫu số liệu, so sánh phương sai gộp với trung bình phương sai).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu gộp `grouped`, các dataset phải có hệ thống khoảng giống hệt nhau.
- **Edge Cases:** Báo `incompatible-type` nếu gộp hai dataset khác kiểu; `bin-mismatch` nếu các mẫu `grouped` lệch mốc khoảng.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedUniform{id=lopA, start=4, width=2, weights={3, 7, 10}}
\StatCreateGroupedUniform{id=lopB, start=4, width=2, weights={5, 11, 4}}
\StatMerge{new_id=toan_khoi, ids={lopA, lopB}}
Tổng sĩ số khối: \StatN{toan_khoi},
Trung bình chung: \StatMean{id=toan_khoi, round=2}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tổng sĩ số khối: 40, Trung bình chung: 7.3.
- **Giải phẫu hoạt động bên dưới:**
  - Cộng từng cặp tần số tương ứng: `{3+5, 7+11, 10+4} = {8, 18, 14}`, `n=40`.

---

### Lệnh 13: `\StatAppend`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatAppend{new_id=<id_mới>, src_id=<id_nguồn>, items={<x1, x2, ...>}}` *(hoặc `data={...}`)*
- **`expl3` API:** `\faststats_append:nn {#1: new_id} {#2: spec}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh dataset đích | — |
| `src_id` / `id` | Bắt buộc | Định danh dataset nguồn (`raw`, `freq`, `grouped`, `categorical`, `series`) | — |
| `items` / `data` | Bắt buộc | Dữ liệu bổ sung thêm (định dạng khớp kiểu của `src_id`) | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Bổ sung thêm một hoặc vài quan sát mới vào mẫu hiện có (ví dụ *"Nếu có thêm 2 học sinh đạt điểm 10 thì trung bình và trung vị thay đổi thế nào?"*).
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Bài toán thay đổi các số đặc trưng khi thêm số liệu mới vào mẫu).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu `src_id` là `grouped`, các phần tử thêm vào có thể viết dạng `[a;b)/n` hoặc số thô để tự cộng vào nhóm tương ứng.
- **Edge Cases:** Báo `empty-input` nếu `items` rỗng; `incompatible-type` nếu kiểu không hỗ trợ.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=ban_dau, values={6, 7, 8, 8, 9}}
\StatAppend{new_id=bo_sung, src_id=ban_dau, items={10, 10}}
Trước: $n=\StatN{ban_dau}, \bar{x}=\StatMean{ban_dau}$.
Sau thêm hai điểm 10: $n=\StatN{bo_sung}, \bar{x}=\StatMean{id=bo_sung, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Trước: $n=5, \bar{x}=7.6$. Sau thêm hai điểm 10: $n=7, \bar{x}=8.29$.
- **Giải phẫu hoạt động bên dưới:**
  - Nối `{10, 10}` vào `ban_dau`, sắp lại thành `{6, 7, 8, 8, 9, 10, 10}`, tính lại `metrics_prop`.

---

### Lệnh 14: `\StatConcatSeries`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatConcatSeries{new_id=<id_mới>, ids={<id1, id2, ...>}}`
- **`expl3` API:** `\faststats_concat_series:nn {#1: new_id} {#2: ids_clist}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh chuỗi mới | — |
| `ids` | Bắt buộc | `clist` các dataset kiểu `series` cần nối nối tiếp nhau | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Nối nối tiếp nhiều chuỗi thời gian theo đúng thứ tự (ví dụ ghép chuỗi 6 tháng đầu năm và chuỗi 6 tháng cuối năm thành chuỗi cả năm 12 tháng).
- **Chương trình Toán phổ thông VN:** Toán 7–8 (Ghép chuỗi số liệu nhiều giai đoạn để phân tích xu hướng dài hạn).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu có nhãn trùng giữa hai chuỗi, engine phát cảnh báo `duplicate-series-label` nhưng vẫn nối tuần tự.
- **Edge Cases:** Báo `incompatible-type` nếu có dataset không phải `series`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateSeries{id=ky1, data={T1/10, T2/12}}
\StatCreateSeries{id=ky2, data={T3/15, T4/19}}
\StatConcatSeries{new_id=ca_dot, ids={ky1, ky2}}
Tổng số mốc: \StatGroupCount{ca_dot},
Tăng trưởng từ T1 đến T4: \StatGrowthRate{id=ca_dot, t1=T1, t2=T4}\%.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tổng số mốc: 4, Tăng trưởng từ T1 đến T4: 90%.
- **Giải phẫu hoạt động bên dưới:**
  - `ca_dot` có `labels_seq = {T1, T2, T3, T4}`, `values_fp_seq = {10, 12, 15, 19}`.

---

### Lệnh 15: `\StatZipBivariate`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatZipBivariate{new_id=<id_mới>, x_id=<id_X>, y_id=<id_Y>}`
- **`expl3` API:** `\faststats_zip_bivariate:nnn {#1: new_id} {#2: x_id} {#3: y_id}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh dataset `bivariate` đích | — |
| `x_id` | Bắt buộc | Định danh dataset 1 chiều đóng vai trò trục $X$ | — |
| `y_id` | Bắt buộc | Định danh dataset 1 chiều đóng vai trò trục $Y$ | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Ghép đôi hai mẫu 1 chiều rời rạc (nên dùng `RawUnsorted` hoặc `Series` để giữ đúng thứ tự từng cặp quan sát) thành một dataset 2 chiều `bivariate` $(X, Y)$ để tính ngay hệ số tương quan Pearson $r$ và đường hồi quy.
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Kiểm tra mối tương quan giữa điểm Toán và điểm Lý của cùng một nhóm học sinh).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Hai dataset `x_id` và `y_id` phải có cùng số lượng phần tử ($\ge 2$).
- **Edge Cases:** Báo `length-mismatch` nếu độ dài khác nhau; `insufficient-points` nếu $< 2$ điểm.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRawUnsorted{id=gio, values={2, 4, 6, 8}}
\StatCreateRawUnsorted{id=diem, values={5, 6.5, 8, 9.5}}
\StatZipBivariate{new_id=cap_xy, x_id=gio, y_id=diem}
Hệ số tương quan: $r = \StatPearsonR{cap_xy}$,
Độ dốc hồi quy: $a = \StatRegSlope{cap_xy}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Hệ số tương quan: $r = 1$, Độ dốc hồi quy: $a = 0.75$.
- **Giải phẫu hoạt động bên dưới:**
  - Ghép thành `bivariate` gồm 4 cặp `(2;5), (4;6.5), (6;8), (8;9.5)`.

---

### Lệnh 16: `\StatConvolutionRV`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatConvolutionRV{new_id=<id_mới>, id1=<rv1>, id2=<rv2>}`
- **`expl3` API:** `\faststats_convolution_rv:nnn {#1: new_id} {#2: id1} {#3: id2}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh biến ngẫu nhiên tổng $Z = X + Y$ | — |
| `id1` | Bắt buộc | Định danh biến ngẫu nhiên $X$ (`type = rv`) | — |
| `id2` | Bắt buộc | Định danh biến ngẫu nhiên $Y$ (`type = rv`, độc lập với $X$) | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **phân phối xác suất chính xác của tổng hai biến ngẫu nhiên rời rạc độc lập** $Z = X + Y$ bằng phép tích chập rời rạc: $P(Z = z) = \sum_{x+y=z} P(X=x) P(Y=y)$.
- **Chương trình Toán phổ thông VN:** Toán 11–12 Chuyên đề Xác suất (Tổng số chấm khi gieo 2 con xúc xắc, tổng số sản phẩm đạt chuẩn từ 2 dây chuyền độc lập).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Cả `id1` và `id2` đều bắt buộc có kiểu `rv`.
- **Edge Cases:** Báo `incompatible-type` nếu một trong hai dataset không phải `rv`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateDiscreteUniform{id=xx1, a=1, b=6}
\StatCreateDiscreteUniform{id=xx2, a=1, b=6}
\StatConvolutionRV{new_id=tong_2xx, id1=xx1, id2=xx2}
$E(X+Y) = \StatExpected{tong_2xx}$,
$P(X+Y = 7) = \StatProbEq{id=tong_2xx, x=7, round=4}$,
$P(X+Y \ge 10) = \StatProbGe{id=tong_2xx, x=10, round=4}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > $E(X+Y) = 7$, $P(X+Y = 7) = 0.1667$, $P(X+Y \ge 10) = 0.1667$.
- **Giải phẫu hoạt động bên dưới:**
  - Sinh `tong_2xx` (`type=rv`) với các giá trị `{2, 3, ..., 12}` và xác suất `{1/36, 2/36, ..., 6/36, ..., 1/36}`.

---

## PHÂN NHÓM 4D: CHUYỂN ĐỔI CẤU TRÚC & MỨC ĐỘ CHI TIẾT (4 LỆNH)

---

### Lệnh 17: `\StatRebin`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatRebin{new_id=<id_mới>, src_id=<id_nguồn>, spec={<quy_tắc_gộp>}}` *(hoặc `bins={...}`)*
- **`expl3` API:** `\faststats_rebin:nnn {#1: new_id} {#2: src_id} {#3: spec}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh dataset `grouped` đích | — |
| `src_id` | Bắt buộc | Định danh dataset `grouped` nguồn | — |
| `spec` / `bins` | Bắt buộc | `clist` số lượng lớp gộp liên tiếp (vd `{2, 2, 1}` gộp 5 lớp thành 3 lớp) hoặc mốc biên mới | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
**Gộp các nhóm liền kề** của một bảng ghép nhóm chi tiết thành bảng ít nhóm hơn (ví dụ gộp bảng 6 lớp độ rộng 5 thành bảng 3 lớp độ rộng 10 bằng `spec={2, 2, 2}`).
- **Chương trình Toán phổ thông VN:** Toán 11–12 (Bài toán gộp lớp để xử lý các nhóm có tần số quá nhỏ, so sánh sai số khi tăng độ rộng nhóm).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu truyền danh sách số nguyên `{k_1, k_2, ...}`, tổng $k_1 + k_2 + \dots$ phải bằng đúng số nhóm hiện tại của `src_id`.
- **Edge Cases:** Báo `rebin-count-mismatch` nếu tổng số lớp gộp không khớp số nhóm nguồn; `incompatible-type` nếu `src_id` không phải `grouped`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedUniform{id=g4, start=0, width=5, weights={2, 6, 8, 4}}
\StatRebin{new_id=g2, src_id=g4, spec={2, 2}}
Số nhóm mới: \StatGroupCount{g2},
Nhóm 1 mới: $[\StatLowerAt{id=g2, i=1}; \StatUpperAt{id=g2, i=1})$ (tần số \StatFreqAt{id=g2, i=1}),
Trung bình mới: \StatMean{g2}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Số nhóm mới: 2, Nhóm 1 mới: $[0; 10)$ (tần số 8), Trung bình mới: 11.
- **Giải phẫu hoạt động bên dưới:**
  - Gộp `[0;5)/2 + [5;10)/6` $\to$ `[0;10)/8` và `[10;15)/8 + [15;20]/4` $\to$ `[10;20]/12`.

---

### Lệnh 18: `\StatDiscretize`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatDiscretize{new_id=<id_mới>, src_id=<id_nguồn>, mode=<midpoints|lower|upper>}`
- **`expl3` API:** `\faststats_discretize:nnn {#1: new_id} {#2: src_id} {#3: mode}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh dataset `freq` đích | — |
| `src_id` | Bắt buộc | Định danh dataset `grouped` nguồn | — |
| `mode` | Tùy chọn | `midpoints` (lấy giá trị đại diện $c_i$) \| `lower` ($a_i$) \| `upper` ($b_i$) | `midpoints` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Chuyển đổi bảng ghép nhóm (`grouped`) thành **bảng tần số rời rạc (`freq`)** bằng cách đại diện mỗi khoảng bởi trung điểm $c_i$ (hoặc cận dưới/cận trên), giúp dùng được các phép biến đổi dành riêng cho `freq`/`raw`.
- **Chương trình Toán phổ thông VN:** Toán 11 (Minh họa cách quy mẫu ghép nhóm về mẫu giá trị đại diện để tính số trung bình và phương sai).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Với `mode=midpoints`, trung bình $\bar{x}$ và phương sai $s^2$ giữ nguyên y hệt bản `grouped`.
- **Edge Cases:** Báo `incompatible-type` nếu `src_id` không phải `grouped`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedUniform{id=g_src, start=10, width=10, weights={4, 10, 6}}
\StatDiscretize{new_id=f_mid, src_id=g_src, mode=midpoints}
Kiểu mới: \StatGetType{f_mid},
Giá trị thứ 2: \StatValAt{id=f_mid, i=2},
Trung bình: \StatMean{f_mid}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Kiểu mới: freq, Giá trị thứ 2: 25, Trung bình: 26.
- **Giải phẫu hoạt động bên dưới:**
  - Chuyển 3 khoảng `[10;20), [20;30), [30;40]` thành `values = {15, 25, 35}`, `weights = {4, 10, 6}`.

---

### Lệnh 19: `\StatExpandToRaw`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatExpandToRaw{new_id=<id_mới>, src_id=<id_nguồn>}`
- **`expl3` API:** `\faststats_expand_to_raw:nn {#1: new_id} {#2: src_id}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh dataset `raw` đích | — |
| `src_id` | Bắt buộc | Định danh dataset `freq` nguồn (có tần số nguyên dương) | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Bung ngược một bảng tần số `freq` thành **dãy số liệu thô `raw`** (lặp lại mỗi giá trị $x_i$ đúng $n_i$ lần), hữu ích khi muốn hiển thị toàn bộ dãy số liệt kê hoặc áp dụng các thuật toán trên `raw`.
- **Chương trình Toán phổ thông VN:** Toán 10 (Chuyển bảng tần số về dãy số liệu đầy đủ để minh họa cách đếm vị trí tứ phân vị).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Tần số $n_i$ phải là số nguyên không âm.
- **Edge Cases:** Báo `non-integer-weight` nếu có tần số là số thập phân; `incompatible-type` nếu `src_id` không phải `freq`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateFreq{id=bang_ts, data={5/2, 7/3, 9/1}}
\StatExpandToRaw{new_id=day_tho, src_id=bang_ts}
Kiểu mới: \StatGetType{day_tho},
Cỡ mẫu: \StatN{day_tho},
Dãy số: \StatGetRaw{day_tho}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Kiểu mới: raw, Cỡ mẫu: 6, Dãy số: 5, 5, 7, 7, 7, 9.
- **Giải phẫu hoạt động bên dưới:**
  - Bung `{5/2, 7/3, 9/1}` thành `values_fp_seq = {5, 5, 7, 7, 7, 9}`, `weights_fp_seq = {1, 1, 1, 1, 1, 1}`.

---

### Lệnh 20: `\StatSort`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatSort{new_id=<id_mới>, src_id=<id_nguồn>, by=<val|freq|label>, mode=<asc|desc>}`
- **`expl3` API:** `\faststats_sort:nnn {#1: new_id} {#2: src_id} {#3: spec}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh dataset đích | — |
| `src_id` | Bắt buộc | Định danh dataset nguồn (`raw`, `freq`, `categorical`, `series`) | — |
| `by` | Tùy chọn | `val` (giá trị) \| `freq` (tần số) \| `label` (nhãn chữ cái) | `val` |
| `mode` | Tùy chọn | `asc` (tăng dần) \| `desc` (giảm dần) | `asc` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Sắp xếp lại thứ tự các phần tử/nhóm theo giá trị, tần số hoặc thứ tự bảng chữ cái của nhãn (rất tiện để lập bảng xếp hạng hoặc sắp xếp mẫu `RawUnsorted`).
- **Chương trình Toán phổ thông VN:** Toán 6–10 (Sắp xếp bảng thống kê theo thứ tự tăng/giảm của tần số hoặc giá trị).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu dùng `by=freq` trên `freq`, thứ tự giá trị $x_i$ sẽ đổi theo tần số — lưu ý khi đó không dùng các công thức cần trục $x_i$ tăng dần.
- **Edge Cases:** Báo `invalid-option` nếu `by` hoặc `mode` không hợp lệ; `incompatible-type` nếu dùng trên `grouped`/`contingency`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastStats}
\begin{document}
\StatCreateCategorical{id=xe_co, data={Xe đạp/12, Đi bộ/18, Xe buýt/7}}
\StatSort{new_id=xe_sap, src_id=xe_co, by=freq, mode=desc}
Đứng đầu: \StatLabelAt{id=xe_sap, i=1} (\StatFreqAt{id=xe_sap, i=1}),
Cuối bảng: \StatLabelAt{id=xe_sap, i=3} (\StatFreqAt{id=xe_sap, i=3}).
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Đứng đầu: Đi bộ (18), Cuối bảng: Xe buýt (7).
- **Giải phẫu hoạt động bên dưới:**
  - Hoán vị `labels_seq` và `weights_fp_seq` theo thứ tự tần số giảm dần `{18, 12, 7}`.

---

## PHÂN NHÓM 4E: TRÍCH XUẤT CHIỀU & CHIẾU DỮ LIỆU ĐA BIẾN (4 LỆNH)

---

### Lệnh 21: `\StatExtractAxis`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatExtractAxis{new_id=<id_mới>, src_id=<id_nguồn>, axis=<x|y>}`
- **`expl3` API:** `\faststats_extract_axis:nnn {#1: new_id} {#2: src_id} {#3: axis}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh dataset `raw` đích | — |
| `src_id` | Bắt buộc | Định danh dataset `bivariate` nguồn | — |
| `axis` | Tùy chọn | Trục muốn tách: `x` \| `y` | `x` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tách riêng biến $X$ hoặc biến $Y$ từ một mẫu 2 chiều `bivariate` thành mẫu 1 chiều `raw` độc lập để tính trung vị, tứ phân vị, khoảng tứ phân vị hoặc vẽ biểu đồ hộp riêng cho từng trục.
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Phân tích đơn biến từng đại lượng từ bảng dữ liệu hai chiều).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu `src_id` không phải `bivariate`: báo `incompatible-type`.
- **Edge Cases:** Báo `invalid-option` nếu `axis` khác `x` và `y`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBivariate{id=xy_data, data={(2;10), (4;14), (6;18), (8;22)}}
\StatExtractAxis{new_id=truc_y, src_id=xy_data, axis=y}
Trung vị của $Y$: \StatMedian{truc_y},
Khoảng tứ phân vị của $Y$: \StatIQR{truc_y}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Trung vị của $Y$: 16, Khoảng tứ phân vị của $Y$: 8.
- **Giải phẫu hoạt động bên dưới:**
  - Trích `y_values_fp_seq` = `{10, 14, 18, 22}` thành dataset `raw` tên `truc_y`.

---

### Lệnh 22: `\StatExtractSeries`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatExtractSeries{new_id=<id_mới>, src_id=<id_nguồn>, series=<tên_chuỗi>}`
- **`expl3` API:** `\faststats_extract_series:nnn {#1: new_id} {#2: src_id} {#3: series_name}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh dataset `series` đích | — |
| `src_id` | Bắt buộc | Định danh dataset `multiseries` nguồn | — |
| `series` | Bắt buộc | Tên chính xác của chuỗi cần tách | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tách một chuỗi con từ dataset `multiseries` thành một dataset `series` độc lập để tính tốc độ tăng trưởng riêng (`\StatGrowthRate`, `\StatCAGR`) hoặc trung bình cộng của chuỗi đó.
- **Chương trình Toán phổ thông VN:** Toán 7–8 (Phân tích riêng từng đường/nhóm cột trong biểu đồ đa chuỗi).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Tên chuỗi `series` phân biệt chữ hoa/thường và phải khớp với tên khai báo trong `\StatCreateMultiSeries`.
- **Edge Cases:** Báo `series-not-found` nếu không tìm thấy tên chuỗi; `incompatible-type` nếu `src_id` không phải `multiseries`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastStats}
\begin{document}
\StatCreateMultiSeries{
  id=hai_lop,
  labels={HK1, HK2},
  series={10A: 7.5, 8.1; 10B: 7.0, 7.7}
}
\StatExtractSeries{new_id=rieng_10A, src_id=hai_lop, series=10A}
Tăng trưởng điểm TB của 10A: \StatGrowthRate{id=rieng_10A, t1=HK1, t2=HK2}\%.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tăng trưởng điểm TB của 10A: 8%.
- **Giải phẫu hoạt động bên dưới:**
  - Tạo `rieng_10A` (`type=series`) với `labels_seq={HK1, HK2}` và `values_fp_seq={7.5, 8.1}`.

---

### Lệnh 23: `\StatMarginalize`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatMarginalize{new_id=<id_mới>, src_id=<id_nguồn>, dim=<row|col>}`
- **`expl3` API:** `\faststats_marginalize:nnn {#1: new_id} {#2: src_id} {#3: dim}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh dataset `categorical` đích | — |
| `src_id` | Bắt buộc | Định danh dataset `contingency` nguồn | — |
| `dim` | Tùy chọn | Chiều lấy tổng biên: `row` (tổng từng hàng) \| `col` (tổng từng cột) | `row` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Rút gọn bảng chéo 2 chiều `contingency` thành **phân phối biên 1 chiều (`categorical`)** bằng cách cộng dồn toàn bộ tần số theo hàng hoặc theo cột.
- **Chương trình Toán phổ thông VN:** Toán 12 (Tính xác suất biên $P(A)$ và $P(B)$ từ bảng thống kê hai chiều trong bài toán xác suất có điều kiện).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- `dim=row` giữ lại `row_labels_seq` với trọng số là tổng mỗi hàng; `dim=col` giữ `col_labels_seq` với trọng số là tổng mỗi cột.
- **Edge Cases:** Báo `invalid-option` nếu `dim` khác `row`/`col`; `incompatible-type` nếu `src_id` không phải `contingency`.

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
  data={35, 5; 45, 15}
}
\StatMarginalize{new_id=theo_ket_qua, src_id=bang_2x2, dim=col}
Tỷ lệ Đạt chung: \StatPercentAt{id=theo_ket_qua, i=1}\%
(\StatFreqAt{id=theo_ket_qua, i=1}/\StatN{theo_ket_qua}).
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tỷ lệ Đạt chung: 80% (80/100).
- **Giải phẫu hoạt động bên dưới:**
  - `theo_ket_qua` (`type=categorical`) có `labels_seq={Đạt, Trượt}`, `weights_fp_seq={80, 20}`, `n=100`.

---

### Lệnh 24: `\StatConditionalSlice`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatConditionalSlice{new_id=<id_mới>, src_id=<id_nguồn>, dim=<row|col>, at=<nhãn>, normalize=<true|false>}`
- **`expl3` API:** `\faststats_conditional_slice:nnnnn {#1: new_id} {#2: src_id} {#3: dim} {#4: at_label} {#5: normalize}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh dataset `categorical` đích | — |
| `src_id` | Bắt buộc | Định danh dataset `contingency` nguồn | — |
| `dim` | Tùy chọn | Cố định theo `row` hay `col` | `row` |
| `at` | Bắt buộc | Tên nhãn hàng (nếu `dim=row`) hoặc nhãn cột (nếu `dim=col`) | — |
| `normalize` | Tùy chọn | `true` (chuẩn hóa về xác suất điều kiện tổng bằng 1) \| `false` (giữ tần số) | `false` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Cắt một hàng hoặc một cột cố định từ bảng chéo `contingency` để thu được **phân phối có điều kiện** (ví dụ: *"Biết học sinh là Nữ (`dim=row, at=Nữ`), tính tỷ lệ Đạt/Trượt"*).
- **Chương trình Toán phổ thông VN:** Toán 12 (Xác suất có điều kiện $P(B \mid A)$ trực tiếp từ bảng dữ liệu $2 \times 2$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu đặt `normalize=true`, trọng số lưu ra chính là xác suất có điều kiện (tổng bằng `1`), còn `normalize=false` giữ nguyên tần số đếm.
- **Edge Cases:** Báo `label-not-found` nếu `at` không tồn tại trong nhãn tương ứng; `incompatible-type` nếu `src_id` không phải `contingency`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastStats}
\begin{document}
\StatCreateContingency{
  id=khao_sat,
  rows={Nam, Nữ},
  cols={Đạt, Trượt},
  data={35, 5; 45, 15}
}
\StatConditionalSlice{new_id=neu_nu, src_id=khao_sat, dim=row, at=Nữ, normalize=true}
$P(\text{Đạt} \mid \text{Nữ}) = \StatFreqAt{id=neu_nu, i=1}$
(tức \StatPercentAt{id=neu_nu, i=1}\%).
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > $P(\text{Đạt} \mid \text{Nữ}) = 0.75$ (tức 75%).
- **Giải phẫu hoạt động bên dưới:**
  - Cắt hàng `Nữ` (`{45, 15}`), chia cho tổng hàng `60` do `normalize=true` $\to$ `{0.75, 0.25}` trên `labels_seq={Đạt, Trượt}`.

---

## PHẦN KẾT LUẬN: BẢNG TRA CỨU NHANH (QUICK SELECTION MATRIX)

*"Khi nào dùng lệnh nào?" — Chọn đúng phép biến đổi trong 3 giây:*

| Bạn muốn làm gì với dataset hiện có? | Lệnh cần dùng |
|---|---|
| Nhân và cộng tuyến tính $aX + b$ (đổi đơn vị, tăng điểm) | `\StatTransformLinear` |
| Chuẩn hóa về trung bình $0$, độ lệch chuẩn $1$ ($z$-score) | `\StatStandardize` |
| Quy tâm $X - \bar{X}$ (trung bình về $0$, giữ nguyên phương sai) | `\StatCenter` |
| Co giãn đoạn giá trị về $[m, M]$ (vd $[0, 1]$ hoặc $[0, 10]$) | `\StatScaleMinMax` |
| Áp dụng hàm phi tuyến tùy ý ($x^2, \sqrt{x}, \dots$) | `\StatTransformMap` |
| Quy đổi tần số về tổng $1$ (tần suất) hoặc $100$ (`%`) | `\StatNormalizeWeights` |
| Lọc phần tử thỏa điều kiện `where` (vd `#1 >= 5`) | `\StatFilter` |
| Loại giá trị bất thường theo quy tắc `iqr` hoặc `zscore` | `\StatTrimOutliers` |
| Cắt bỏ tỷ lệ $\alpha$ phần tử ở cả hai đầu nhỏ nhất và lớn nhất | `\StatTrimPercent` |
| Cắt một đoạn con theo vị trí `start..end` | `\StatSlice` |
| Lấy Top $k$ giá trị hoặc nhãn đứng đầu/cuối | `\StatTopK` |
| Gộp nhiều dataset cùng loại (vd 2 lớp thành 1 khối) | `\StatMerge` |
| Thêm phần tử mới vào cuối dataset có sẵn | `\StatAppend` |
| Nối nối tiếp các chuỗi thời gian `series` | `\StatConcatSeries` |
| Ghép hai mẫu 1 chiều thành dữ liệu 2 chiều $(X, Y)$ | `\StatZipBivariate` |
| Tính phân phối tổng $X + Y$ của hai biến ngẫu nhiên độc lập | `\StatConvolutionRV` |
| Gộp các khoảng liền kề của mẫu ghép nhóm | `\StatRebin` |
| Đổi mẫu ghép nhóm thành bảng tần số rời rạc `freq` | `\StatDiscretize` |
| Bung bảng tần số `freq` thành dãy số thô `raw` | `\StatExpandToRaw` |
| Sắp xếp lại dataset theo giá trị, tần số hoặc nhãn | `\StatSort` |
| Tách riêng trục $X$ hoặc $Y$ từ dữ liệu `bivariate` | `\StatExtractAxis` |
| Tách một chuỗi con từ `multiseries` | `\StatExtractSeries` |
| Lấy phân phối biên hàng/cột từ bảng chéo `contingency` | `\StatMarginalize` |
| Lấy phân phối có điều kiện tại 1 hàng/cột của `contingency` | `\StatConditionalSlice` |
