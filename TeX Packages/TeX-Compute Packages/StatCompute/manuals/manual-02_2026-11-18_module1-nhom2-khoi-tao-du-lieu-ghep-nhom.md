# SỔ TAY HƯỚNG DẪN SỬ DỤNG THỰC TẾ `fastStats.sty`
## Phân hệ: Module 1 — Nhóm 2: Khởi tạo Dữ liệu Ghép nhóm (15 Grouped Data Constructors)

- **Gói LaTeX3:** `fastStats.sty` (v1.0 Production — Headless Statistical & Probability Backend)
- **Đối tượng độc giả:** Giáo viên Toán THPT (Toán 11–12), tác giả sách và người soạn đề thi Chương trình GDPT 2018 (KNTT, CTST, Cánh diều)
- **Ngày biên soạn:** `2026-11-18`
- **File mã nguồn đối chiếu:** `module1/faststats-m1-grouped.code.tex`
- **Phạm vi:** 15 lệnh khởi tạo & phân tổ dữ liệu ghép nhóm (`type = grouped`), chia làm 3 phân nhóm:
  - **Phân nhóm 2A:** Nạp chuỗi khoảng & Giá trị đại diện (5 lệnh)
  - **Phân nhóm 2B:** Sinh khoảng đều, Biên, Hiệu chỉnh liên tục, Tần suất, Tích lũy & Mật độ (8 lệnh)
  - **Phân nhóm 2C:** Phân tổ tự động từ Mẫu Rời rạc (2 lệnh)

---

## PHẦN MỞ ĐẦU: TỔNG QUAN & QUY ƯỚC TOÁN HỌC SGK TOÁN 11–12

Mẫu số liệu ghép nhóm (`type = grouped`) là trọng tâm của **Thống kê Toán 11** (Số trung bình, Trung vị $M_e$, Tứ phân vị $Q_1, Q_2, Q_3$, Mốt $M_o$) và **Toán 12** (Khoảng biến thiên, Khoảng tứ phân vị $\Delta_Q$, Phương sai $s^2$, Độ lệch chuẩn $s$).

### 4 Quy ước kỹ thuật & toán học cốt lõi của Nhóm 2
1. **Định dạng khoảng ghép nhóm:** Engine chấp nhận linh hoạt `[a;b)`, `[a;b]`, `[a,b)`, `(a;b]`, `a-b`, `a..b`. Lưu ý: nếu khoảng dùng dấu phẩy bên trong (như `[10,20)`), bạn **bắt buộc bọc ngoặc nhọn** `{[10,20)}/5` để không bị tách nhầm thành hai phần tử của `clist`. Khuyến nghị dùng dấu chấm phẩy `[10;20)` đúng chuẩn SGK Việt Nam.
2. **Kiểm tra tính liền kề & không chồng lấn:** Các lớp `[a_i; b_i)` bắt buộc tăng dần, không chồng lấn (`overlapping-bins`) và liên tiếp nhau ($b_i = a_{i+1}$, nếu hở sẽ báo `non-contiguous-bins`).
3. **Giá trị đại diện & Công thức nội suy chuẩn SGK Toán 11:**
   - Giá trị đại diện tự động tính $c_i = \frac{a_i + b_i}{2}$.
   - Trung vị $M_e$ và Tứ phân vị $Q_r$ ($r \in \{1,2,3\}$) nội suy tuyến tính:
     $$Q_r = u_m + \frac{\frac{rN}{4} - C}{n_m}(u_{m+1} - u_m)$$
   - Mốt $M_o$ của mẫu ghép nhóm (khi độ dài các nhóm bằng nhau hoặc theo công thức SGK):
     $$M_o = u_m + \frac{n_m - n_{m-1}}{(n_m - n_{m-1}) + (n_m - n_{m+1})}(u_{m+1} - u_m)$$
4. **Quy tắc đóng ngoặc lớp cuối (`close_last` & `right_closed`):** Mặc định `close_last = true`, `right_closed = false` — tức các lớp dạng `[a_1; b_1), ..., [a_k; b_k]`. Khi phân tổ từ mẫu thô (`\StatGroupRaw`, `\StatGroupQuantiles`), giá trị bằng đúng biên trên $b_k$ sẽ được gom vào lớp cuối.

---

## PHÂN NHÓM 2A: NẠP CHUỖI KHOẢNG & GIÁ TRỊ ĐẠI DIỆN (5 LỆNH)

---

### Lệnh 1: `\StatCreateGrouped`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateGrouped{id=<tên_id>, data={<[a1;b1)/n1, [a2;b2)/n2, ...>}}`
- **`expl3` API:** `\faststats_create_grouped:nn {#1: id} {#2: pairs_clist}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `data` | Bắt buộc | `clist` các cặp `khoảng/n_i` (hỗ trợ `[a;b)`, `[a;b]`, `a-b`, `a..b`) | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Lệnh thông dụng nhất để nhập trực tiếp **bảng phân bố tần số ghép nhóm** từ đề bài vào LaTeX chỉ trong một dòng.
- **Chương trình Toán phổ thông VN:** Toán 11 & Toán 12 (KNTT, CTST, Cánh diều — mọi bài toán bảng ghép nhóm chuẩn).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Dùng `[a;b)` với dấu chấm phẩy `;` để an toàn nhất trong `clist`. Nếu đầu mút là phân số (vd `[1/2; 3/2)`), bọc phần khoảng trong ngoặc nhọn: `{[1/2;3/2)}/5`.
- **Edge Cases:** Báo `empty-input` nếu rỗng; `invalid-interval` nếu $a_i \ge b_i$; `overlapping-bins` hoặc `non-contiguous-bins` nếu các lớp không liên tiếp; `negative-weight` nếu $n_i < 0$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGrouped{
  id=chieu_cao_11,
  data={[150;155)/4, [155;160)/9, [160;165)/14, [165;170)/8, [170;175]/5}
}
Số nhóm: \StatGroupCount{chieu_cao_11}, Cỡ mẫu: $N = \StatN{chieu_cao_11}$.\\
Trung bình: $\bar{x} = \StatMean{id=chieu_cao_11, round=2}$,
Trung vị: $M_e = \StatMedian{id=chieu_cao_11, round=2}$,
Mốt: $M_o = \StatMode{id=chieu_cao_11, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Số nhóm: 5, Cỡ mẫu: $N = 40$.
  > Trung bình: $\bar{x} = 162.63$, Trung vị: $M_e = 162.5$, Mốt: $M_o = 162.27$.
- **Giải phẫu hoạt động bên dưới:**
  - `type_tl` = `grouped`.
  - `lower_fp_seq` = `{150, 155, 160, 165, 170}`, `upper_fp_seq` = `{155, 160, 165, 170, 175}`.
  - `midpoints_fp_seq` = `{152.5, 157.5, 162.5, 167.5, 172.5}`, `weights_fp_seq` = `{4, 9, 14, 8, 5}`.
  - `cum_freq_fp_seq` = `{4, 13, 27, 35, 40}`.

---

### Lệnh 2: `\StatCreateGroupedLists`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateGroupedLists{id=<tên_id>, intervals={<[a1;b1), ...>}, weights={<n1, ...>}}`
- **`expl3` API:** `\faststats_create_grouped_lists:nnn {#1: id} {#2: intervals} {#3: weights}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `intervals` | Bắt buộc | `clist` các khoảng ghép nhóm | — |
| `weights` | Bắt buộc | `clist` các tần số $n_i \ge 0$ | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tách riêng danh sách khoảng và danh sách tần số, rất thuận tiện khi tái sử dụng cùng một khung khoảng `[a_i; b_i)` cho nhiều lớp/nhóm học sinh khác nhau (chỉ thay `weights`), hoặc khi khoảng có chứa phân số `/`.
- **Chương trình Toán phổ thông VN:** Toán 12 (so sánh độ phân tán của hai mẫu ghép nhóm có cùng các nhóm khoảng, ví dụ lớp 12A và lớp 12B).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Độ dài `intervals` và `weights` phải bằng nhau.
- **Edge Cases:** Báo `length-mismatch` nếu số khoảng khác số tần số; `empty-input` nếu rỗng.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedLists{
  id=lop_12A,
  intervals={[0;2), [2;4), [4;6), [6;8), [8;10]},
  weights={2, 5, 12, 15, 6}
}
Khoảng tứ phân vị lớp 12A: $\Delta_Q = \StatIQR{id=lop_12A, round=2}$,
Độ lệch chuẩn: $s = \StatSDSample{id=lop_12A, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Khoảng tứ phân vị lớp 12A: $\Delta_Q = 2.8$, Độ lệch chuẩn: $s = 2.13$.
- **Giải phẫu hoạt động bên dưới:**
  - `lower_fp_seq` = `{0, 2, 4, 6, 8}`, `upper_fp_seq` = `{2, 4, 6, 8, 10}`, `weights_fp_seq` = `{2, 5, 12, 15, 6}`, `n=40`.

---

### Lệnh 3: `\StatCreateGroupedTable`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateGroupedTable{id=<tên_id>, data={<[a1;b1), ...>; <n1, ...>}}`
- **`expl3` API:** `\faststats_create_grouped_table:nn {#1: id} {#2: table_tl}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `data` | Bắt buộc | Đúng 2 hàng tách bởi `;`: hàng 1 là `intervals`, hàng 2 là `weights` | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Nạp bảng số liệu ghép nhóm theo đúng bố cục bảng ngang 2 dòng trong đề thi/SGK (dòng trên là các khoảng, dòng dưới là tần số).
- **Chương trình Toán phổ thông VN:** Toán 11–12 (sao chép nhanh bảng ngang từ đề bài).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Lưu ý cực kỳ quan trọng:** Vì dấu `;` ở cấp ngoài dùng để tách 2 hàng của bảng, nên các khoảng ở hàng 1 **nếu viết dạng `[a;b)` có dấu `;` bên trong** thì mỗi khoảng nên bọc ngoặc nhọn `{[10;20)}, {[20;30)}` hoặc viết dạng `10-20, 20-30` để dấu `;` trong khoảng không bị hiểu nhầm là dấu tách hàng!
- **Edge Cases:** Báo `malformed-table` nếu không tách được thành đúng 2 phần.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedTable{
  id=can_nang,
  data={40-45, 45-50, 50-55, 55-60; 6, 14, 12, 8}
}
Trung bình: $\bar{x} = \StatMean{id=can_nang, round=2}$ kg,
$Q_1 = \StatQuartile{id=can_nang, r=1, round=2}$,
$Q_3 = \StatQuartile{id=can_nang, r=3, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Trung bình: $\bar{x} = 50.25$ kg, $Q_1 = 46.43$, $Q_3 = 54.17$.
- **Giải phẫu hoạt động bên dưới:**
  - Tách 2 hàng tại `;`, chuyển `40-45` $\to$ `[40;45)` ..., `n=40`, `midpoints_fp_seq` = `{42.5, 47.5, 52.5, 57.5}`.

---

### Lệnh 4: `\StatCreateGroupedMidpoints`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateGroupedMidpoints{id=<tên_id>, data={<c1/n1, c2/n2, ...>}, width=<độ_rộng>}`
- **`expl3` API:** `\faststats_create_grouped_midpoints:nnn {#1: id} {#2: pairs} {#3: width}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `data` | Bắt buộc | `clist` các cặp `giá_trị_đại_diện/tần_số` (`c_i/n_i`) | — |
| `width` | Tùy chọn | Độ rộng mỗi lớp $h > 0$ (nếu bỏ trống, tự suy luận từ $c_2 - c_1$) | Tự suy luận |

#### 2. Mục đích & Bối cảnh Ứng dụng
Khôi phục đầy đủ các khoảng `[c_i - h/2; c_i + h/2)` khi đề bài hoặc bảng rút gọn chỉ cho **giá trị đại diện $c_i$** và tần số $n_i$.
- **Chương trình Toán phổ thông VN:** Toán 11–12 (bài tập bảng giá trị đại diện hoặc đọc từ đa giác tần số có trục hoành là trung điểm lớp).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu có từ 2 lớp cách đều trở lên, có thể bỏ trống `width`; nếu chỉ có 1 lớp hoặc khoảng không đều, bắt buộc truyền `width`.
- **Edge Cases:** Nếu không đủ điểm để suy luận độ rộng hoặc khoảng cách không đều mà không truyền `width`: báo `cannot-infer-width`. Nếu `width <= 0`: báo `invalid-step`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedMidpoints{
  id=tuoi_tho_pin,
  data={12.5/5, 17.5/12, 22.5/18, 27.5/5}
}
Khoảng đầu tiên được khôi phục: $[\StatLowerAt{id=tuoi_tho_pin, i=1}; \StatUpperAt{id=tuoi_tho_pin, i=1})$,
Trung bình: \StatMean{tuoi_tho_pin},
Trung vị: \StatMedian{id=tuoi_tho_pin, round=2}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Khoảng đầu tiên được khôi phục: $[10; 15)$, Trung bình: 20.375, Trung vị: 20.83.
- **Giải phẫu hoạt động bên dưới:**
  - Tự suy luận $h = 17.5 - 12.5 = 5$, dựng `lower_fp_seq` = `{10, 15, 20, 25}`, `upper_fp_seq` = `{15, 20, 25, 30}`, `n=40`.

---

### Lệnh 5: `\StatCreateGroupedMidpointsLists`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateGroupedMidpointsLists{id=<tên_id>, midpoints={<c1, ...>}, weights={<n1, ...>}, width=<h>}`
- **`expl3` API:** `\faststats_create_grouped_midpoints_lists:nnnn {#1: id} {#2: midpoints} {#3: weights} {#4: width}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `midpoints` | Bắt buộc | `clist` các giá trị đại diện $c_i$ | — |
| `weights` | Bắt buộc | `clist` các tần số $n_i$ | — |
| `width` | Tùy chọn | Độ rộng lớp $h > 0$ | Tự suy luận |

#### 2. Mục đích & Bối cảnh Ứng dụng
Phiên bản 2 danh sách tách rời của `\StatCreateGroupedMidpoints`, tránh lỗi dấu `/` khi giá trị đại diện là phân số.
- **Chương trình Toán phổ thông VN:** Toán 11–12 (bài tập bảng giá trị đại diện dạng phân số).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Kiểm tra `length-mismatch` trước khi suy luận `width`.
- **Edge Cases:** Giống `\StatCreateGroupedMidpoints` (`cannot-infer-width`, `invalid-step`).

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedMidpointsLists{
  id=mp_lists,
  midpoints={5, 15, 25, 35},
  weights={3, 7, 6, 4},
  width=10
}
Độ rộng lớp 2: \StatBinWidthAt{id=mp_lists, i=2},
Phương sai mẫu: $s^2 = \StatVarSample{id=mp_lists, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Độ rộng lớp 2: 10, Phương sai mẫu: $s^2 = 99.74$.
- **Giải phẫu hoạt động bên dưới:**
  - Dựng 4 lớp `[0;10), [10;20), [20;30), [30;40]`, `n=20`, `mean=20.5`, `var_sample=1895/19 \approx 99.7368`.

---

## PHÂN NHÓM 2B: SINH KHOẢNG ĐỀU, BIÊN, HIỆU CHỈNH LIÊN TỤC, TẦN SUẤT, TÍCH LŨY & MẬT ĐỘ (8 LỆNH)

---

### Lệnh 6: `\StatCreateGroupedUniform`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateGroupedUniform{id=<tên_id>, start=<a0>, width=<h>, weights={<n1, ...>}, bins=<k>}`
- **`expl3` API:** `\faststats_create_grouped_uniform:nnnnn {#1: id} {#2: start} {#3: width} {#4: weights} {#5: bins}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `start` | Bắt buộc | Đầu mút trái $a_0$ của lớp đầu tiên | — |
| `width` | Bắt buộc | Độ rộng đều $h > 0$ | — |
| `weights` | Bắt buộc | `clist` tần số $n_1, \dots, n_k$ | — |
| `bins` | Tùy chọn | Số lượng nhóm $k$ (đối chiếu với độ dài `weights`) | Độ dài `weights` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Cực kỳ nhanh gọn khi mọi lớp đều có **độ dài bằng nhau** (90% bài tập SGK Toán 11–12 đều có các khoảng đều nhau như `[0;5), [5;10), [10;15)...`). Bạn không cần gõ lại từng khoảng, chỉ cần gõ `start=0, width=5` và danh sách tần số!
- **Chương trình Toán phổ thông VN:** Toán 11–12 (tiết kiệm 70% thời gian gõ bảng ghép nhóm đều).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu truyền `bins`, số lượng tần số trong `weights` phải khớp `bins`.
- **Edge Cases:** Báo `invalid-step` nếu `width <= 0`; `negative-weight` nếu có $n_i < 0$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedUniform{
  id=luong_mua,
  start=100,
  width=50,
  weights={3, 8, 12, 5, 2}
}
Lớp thứ 3: $[\StatLowerAt{id=luong_mua, i=3}; \StatUpperAt{id=luong_mua, i=3})$,
Trung bình: \StatMean{id=luong_mua, round=2} mm,
$Q_2 = \StatQuartile{id=luong_mua, r=2, round=2}$ mm.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Lớp thứ 3: $[200; 250)$, Trung bình: $216.67$ mm, $Q_2 = 216.67$ mm.
- **Giải phẫu hoạt động bên dưới:**
  - Sinh tự động 5 khoảng `[100;150), [150;200), [200;250), [250;300), [300;350]`, `n=30`.

---

### Lệnh 7: `\StatCreateGroupedBounds`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateGroupedBounds{id=<tên_id>, bounds={<b0, b1, ..., bk>}, weights={<n1, ..., nk>}, close_last=<true|false>}`
- **`expl3` API:** `\faststats_create_grouped_bounds:nnnn {#1: id} {#2: bounds} {#3: weights} {#4: close_last}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `bounds` | Bắt buộc | `clist` $k+1$ mốc biên tăng nghiêm ngặt $b_0 < b_1 < \dots < b_k$ | — |
| `weights` | Bắt buộc | `clist` $k$ tần số tương ứng | — |
| `close_last` | Tùy chọn | `true` \| `false` | `true` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tạo mẫu ghép nhóm có **độ rộng các lớp không bằng nhau** (ví dụ `[0;10), [10;25), [25;50), [50;100]`) chỉ bằng cách liệt kê dãy $k+1$ mốc biên liên tiếp mà không phải lặp lại từng biên hai lần.
- **Chương trình Toán phổ thông VN:** Toán 11–12 (bài toán bảng phân bố có khoảng không đều, cần tính mật độ tần số $\text{density} = n_i / h_i$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Số phần tử của `bounds` **luôn nhiều hơn** số phần tử của `weights` đúng **1** (`#bounds = #weights + 1`).
- **Edge Cases:** Nếu `#bounds != #weights + 1`: báo `bounds-count-mismatch`. Nếu mốc biên không tăng nghiêm ngặt ($b_i \le b_{i-1}$): báo `non-increasing-bounds`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedBounds{
  id=thu_nhap,
  bounds={0, 10, 20, 40, 80},
  weights={10, 16, 10, 4}
}
Mật độ lớp 3 ($[20;40)$): \StatDensityAt{id=thu_nhap, i=3},
Trung vị: \StatMedian{thu_nhap}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Mật độ lớp 3 ($[20;40)$): 0.5, Trung vị: 16.25.
- **Giải phẫu hoạt động bên dưới:**
  - Tạo 4 lớp `[0;10), [10;20), [20;40), [40;80]`, độ rộng `{10, 10, 20, 40}`, `n=40`.

---

### Lệnh 8: `\StatCreateGroupedFromDiscreteBins`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateGroupedFromDiscreteBins{id=<tên_id>, data={<a1-b1/n1, a2-b2/n2, ...>}}`
- **`expl3` API:** `\faststats_create_grouped_from_discrete_bins:nn {#1: id} {#2: pairs}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `data` | Bắt buộc | `clist` cặp `a_i-b_i/n_i` với `a_i \le b_i` là các nhóm số nguyên rời rạc | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tự động thực hiện **hiệu chỉnh liên tục $\pm 0.5$** theo đúng SGK Toán 11 (KNTT/CTST) khi số liệu đo là số nguyên được gom thành các nhóm rời rạc như `1-5, 6-10, 11-15`: chuyển thành `[0.5; 5.5), [5.5; 10.5), [10.5; 15.5)`.
- **Chương trình Toán phổ thông VN:** Toán 11 (bài toán *hiệu chỉnh nhóm rời rạc sang liên tục*, ví dụ số tin nhắn, số phút gọi, điểm số nguyên trong khoảng `1--5`, `6--10`).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu một nhóm chỉ có 1 giá trị (vd `5-5`), vẫn hiệu chỉnh thành `[4.5; 5.5)`.
- **Edge Cases:** Báo `invalid-interval` nếu $a_i > b_i$ hoặc thiếu dấu `-`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedFromDiscreteBins{
  id=tin_nhan,
  data={1-5/4, 6-10/11, 11-15/15, 16-20/10}
}
Khoảng sau hiệu chỉnh của lớp 1: $[\StatLowerAt{id=tin_nhan, i=1}; \StatUpperAt{id=tin_nhan, i=1})$,
Trung bình: \StatMean{tin_nhan},
Trung vị: \StatMedian{id=tin_nhan, round=2}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Khoảng sau hiệu chỉnh của lớp 1: $[0.5; 5.5)$, Trung bình: 11.875, Trung vị: 12.17.
- **Giải phẫu hoạt động bên dưới:**
  - `lower_fp_seq` = `{0.5, 5.5, 10.5, 15.5}`, `upper_fp_seq` = `{5.5, 10.5, 15.5, 20.5}`, `n=40`.

---

### Lệnh 9: `\StatCreateGroupedRelFreq`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateGroupedRelFreq{id=<tên_id>, data={<[a1;b1)/f1, ...>}, n=<N>}`
- **`expl3` API:** `\faststats_create_grouped_rel_freq:nnn {#1: id} {#2: pairs} {#3: n}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `data` | Bắt buộc | `clist` cặp `khoảng/f_i` ($f_i \in [0,1]$ hoặc `...%`) | — |
| `n` | Bắt buộc | Cỡ mẫu tổng $N > 0$ | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Khôi phục bảng tần số ghép nhóm (`n_i = f_i \cdot N`) từ **bảng tần số tương đối ghép nhóm** (dạng thập phân hoặc `%`) và cỡ mẫu $N$.
- **Chương trình Toán phổ thông VN:** Toán 9 (Tần số tương đối ghép nhóm) & Toán 11–12.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Hỗ trợ ký hiệu `%` (vd `[10;20)/25%`).
- **Edge Cases:** Báo `invalid-probability` nếu $f_i \notin [0,1]$; phát cảnh báo `relfreq-sum-mismatch` nếu $\sum f_i$ lệch khỏi `1` quá `1e-4`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedRelFreq{
  id=diem_thi_rel,
  data={[0;2)/5%, [2;4)/15%, [4;6)/35%, [6;8)/30%, [8;10]/15%},
  n=200
}
Số thí sinh đạt $[4;6)$: \StatFreqAt{id=diem_thi_rel, i=3},
Trung bình: \StatMean{diem_thi_rel}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Số thí sinh đạt $[4;6)$: 70, Trung bình: 5.7.
- **Giải phẫu hoạt động bên dưới:**
  - Nhân `{0.05, 0.15, 0.35, 0.30, 0.15}` với `n=200` $\to$ `weights_fp_seq` = `{10, 30, 70, 60, 30}`.

---

### Lệnh 10: `\StatCreateGroupedRelFreqLists`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateGroupedRelFreqLists{id=<tên_id>, intervals={<[a1;b1), ...>}, rel_weights={<f1, ...>}, n=<N>}`
- **`expl3` API:** `\faststats_create_grouped_rel_freq_lists:nnnn {#1: id} {#2: intervals} {#3: rel_weights} {#4: n}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `intervals` | Bắt buộc | `clist` các khoảng | — |
| `rel_weights` | Bắt buộc | `clist` các tần suất $f_i$ (hỗ trợ `%`) | — |
| `n` | Bắt buộc | Cỡ mẫu tổng $N > 0$ | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Phiên bản 2 danh sách tách rời của `\StatCreateGroupedRelFreq`, hữu ích khi các đầu mút khoảng là phân số hoặc cần tái dùng mảng khoảng.
- **Chương trình Toán phổ thông VN:** Toán 9–12 (bảng tần số tương đối ghép nhóm).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Kiểm tra kích thước 2 danh sách trước khi nhân `n`.
- **Edge Cases:** Báo `length-mismatch` nếu độ dài hai danh sách không khớp.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedRelFreqLists{
  id=rel_lists_g,
  intervals={[0;10), [10;20), [20;30)},
  rel_weights={0.2, 0.5, 0.3},
  n=100
}
Tần số nhóm 2: \StatFreqAt{id=rel_lists_g, i=2},
Trung bình: \StatMean{rel_lists_g}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tần số nhóm 2: 50, Trung bình: 16.
- **Giải phẫu hoạt động bên dưới:**
  - `weights_fp_seq` = `{20, 50, 30}`, `midpoints_fp_seq` = `{5, 15, 25}`, `mean=16`.

---

### Lệnh 11: `\StatCreateGroupedCumFreq`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateGroupedCumFreq{id=<tên_id>, data={<[a1;b1)/F1, [a2;b2)/F2, ...>}}`
- **`expl3` API:** `\faststats_create_grouped_cum_freq:nn {#1: id} {#2: pairs}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `data` | Bắt buộc | `clist` cặp `khoảng/F_i` ($F_i$ là tần số tích lũy không giảm) | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Chuyển đổi **bảng tần số tích lũy ghép nhóm** (dùng phổ biến trong bài toán đọc biểu đồ tích lũy / Ogive) về bảng tần số ghép nhóm chuẩn thông qua sai phân ngược $n_i = F_i - F_{i-1}$.
- **Chương trình Toán phổ thông VN:** Toán 11 (bảng tần số tích lũy khi tính $M_e, Q_r$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Dãy $F_i$ phải không âm và không giảm.
- **Edge Cases:** Báo `non-monotonic-cumfreq` nếu $F_i < F_{i-1}$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedCumFreq{
  id=cum_g,
  data={[0;5)/4, [5;10)/14, [10;15)/30, [15;20]/40}
}
Tần số lớp $[10;15)$: \StatFreqAt{id=cum_g, i=3},
Trung vị: $M_e = \StatMedian{id=cum_g, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tần số lớp $[10;15)$: 16, Trung vị: $M_e = 11.88$.
- **Giải phẫu hoạt động bên dưới:**
  - Sai phân `{4, 14, 30, 40}` $\to$ `weights_fp_seq` = `{4, 10, 16, 10}`, `cum_freq_fp_seq` = `{4, 14, 30, 40}`.

---

### Lệnh 12: `\StatCreateGroupedCumFreqUpper`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateGroupedCumFreqUpper{id=<tên_id>, bounds={<b0, b1, ..., bk>}, weights={<F1, ..., Fk>}}` *(hoặc dùng `data={<F1, ..., Fk>}`)*
- **`expl3` API:** `\faststats_create_grouped_cum_freq_upper:nnn {#1: id} {#2: bounds} {#3: cum_weights}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `bounds` | Bắt buộc | `clist` $k+1$ mốc biên $b_0 < b_1 < \dots < b_k$ | — |
| `weights` / `data` | Bắt buộc | `clist` $k$ tần số tích lũy tại các mốc trên $b_1, \dots, b_k$ | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Nhập trực tiếp dạng bảng *"Dưới $b_1$: $F_1$ người; Dưới $b_2$: $F_2$ người; ..."* (rất hay gặp trong bài toán thời gian hoàn thành, thu nhập, chiều cao) khi biết mốc khởi đầu $b_0$.
- **Chương trình Toán phổ thông VN:** Toán 11–12 (bài tập thực tế thống kê tích lũy *"nhỏ hơn mốc $b_i$"*).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- `#bounds = #weights + 1`, các mốc biên tăng nghiêm ngặt và $F_i$ không giảm.
- **Edge Cases:** Báo `non-increasing-bounds` hoặc `non-monotonic-cumfreq` nếu vi phạm thứ tự.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedCumFreqUpper{
  id=duoi_moc,
  bounds={0, 10, 20, 30, 40},
  weights={5, 18, 34, 40}
}
Tần số nhóm $[10;20)$: \StatFreqAt{id=duoi_moc, i=2},
Trung bình: \StatMean{duoi_moc}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tần số nhóm $[10;20)$: 13, Trung bình: 20.25.
- **Giải phẫu hoạt động bên dưới:**
  - Tạo 4 lớp `[0;10), [10;20), [20;30), [30;40]` với tần số `{5, 13, 16, 6}`, `n=40`.

---

### Lệnh 13: `\StatCreateGroupedDensity`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateGroupedDensity{id=<tên_id>, data={<[a1;b1)/d1, [a2;b2)/d2, ...>}}`
- **`expl3` API:** `\faststats_create_grouped_density:nn {#1: id} {#2: pairs}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `data` | Bắt buộc | `clist` các cặp `khoảng/mật_độ_d_i` ($d_i \ge 0$) | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Khôi phục tần số mỗi lớp bằng công thức diện tích hình chữ nhật $n_i = d_i \cdot (b_i - a_i)$ khi đọc số liệu từ **biểu đồ cột mật độ tần số (Histogram Density)** có các khoảng không đều.
- **Chương trình Toán phổ thông VN:** Toán 11–12 (bài toán đọc biểu đồ histogram khi trục tung là mật độ tần số).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu các khoảng có độ dài bằng nhau $h$, diện tích vẫn được tính chính xác $n_i = d_i \cdot h$.
- **Edge Cases:** Báo `negative-weight` nếu $d_i < 0$; `invalid-interval` nếu $a_i \ge b_i$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedDensity{
  id=mat_do,
  data={[0;10)/0.8, [10;20)/1.4, [20;40)/0.9}
}
Tổng cỡ mẫu: \StatN{mat_do},
Tần số nhóm 3 ($[20;40)$): \StatFreqAt{id=mat_do, i=3},
Trung bình: \StatMean{id=mat_do, round=2}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tổng cỡ mẫu: 40, Tần số nhóm 3 ($[20;40)$): 18, Trung bình: 19.75.
- **Giải phẫu hoạt động bên dưới:**
  - Tính $n_1 = 0.8 \times 10 = 8$, $n_2 = 1.4 \times 10 = 14$, $n_3 = 0.9 \times 20 = 18 \implies n=40$.

---

## PHÂN NHÓM 2C: PHÂN TỔ TỰ ĐỘNG TỪ MẪU RỜI RẠC (2 LỆNH)

---

### Lệnh 14: `\StatGroupRaw`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatGroupRaw{new_id=<id_mới>, src_id=<id_nguồn>, rule=<quy_tắc>, bins=<k>, start=<a0>, width=<h>, close_last=<true|false>, right_closed=<true|false>}`
- **`expl3` API:** `\faststats_group_raw:nnn {#1: new_id} {#2: src_id} {#3: spec_kv}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh dataset `grouped` đích (có thể trùng `src_id`) | — |
| `src_id` | Bắt buộc | Định danh dataset nguồn (`raw` hoặc `freq`) | — |
| `rule` | Tùy chọn | `sturges` \| `scott` \| `fd` \| `sqrt` | `sturges` |
| `bins` | Tùy chọn | Số nhóm cố định $k \ge 1$ | Theo `rule` |
| `start` | Tùy chọn | Đầu mút trái $a_0$ | $\min(x)$ |
| `width` | Tùy chọn | Độ rộng lớp $h > 0$ | Tự tính theo `bins` / `rule` |
| `close_last` | Tùy chọn | Đóng ngoặc lớp cuối (hoặc lớp đầu nếu `right_closed`) | `true` |
| `right_closed` | Tùy chọn | Dùng dạng `(a;b]` thay cho `[a;b)` | `false` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tự động chuyển một mẫu số liệu thô (`raw` hoặc `freq`) thành mẫu **ghép nhóm (`grouped`)** theo các quy tắc thống kê chuẩn (`Sturges`, `Scott`, `Freedman-Diaconis`, `Square-root`) hoặc theo khung `start`, `width`, `bins` do giáo viên chỉ định.
- **Chương trình Toán phổ thông VN:** Toán 11 (Thực hành ghép nhóm mẫu số liệu không ghép nhóm; so sánh kết quả trước và sau khi ghép nhóm).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Quy tắc `fd` (Freedman-Diaconis) dùng `IQR`; nếu mẫu có $\text{IQR} = 0$, engine tự phát cảnh báo `zero-iqr-fd` và lùi an toàn về `sturges`.
- **Edge Cases:** Báo `incompatible-type` nếu `src_id` không phải `raw` hay `freq`; `invalid-option` nếu `rule` sai tên; `invalid-step` nếu `width <= 0`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=tho, values={12, 14, 15, 17, 19, 21, 22, 24, 25, 28, 31, 33}}
\StatGroupRaw{new_id=nhom_tho, src_id=tho, start=10, width=10, bins=3}
Trung bình gốc: \StatMean{id=tho, round=2};
Sau ghép 3 nhóm ($[10;20),[20;30),[30;40]$):
$\bar{x} = \StatMean{id=nhom_tho, round=2}$,
Cỡ mẫu: \StatN{nhom_tho}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Trung bình gốc: 21.75; Sau ghép 3 nhóm ($[10;20),[20;30),[30;40]$): $\bar{x} = 21.67$, Cỡ mẫu: 12.
- **Giải phẫu hoạt động bên dưới:**
  - Phân bổ 12 phần tử vào 3 lớp `[10;20)` (5), `[20;30)` (5), `[30;40]` (2).
  - Dataset `nhom_tho` có `type_tl = grouped`, giữ nguyên `tho` không thay đổi.

---

### Lệnh 15: `\StatGroupQuantiles`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatGroupQuantiles{new_id=<id_mới>, src_id=<id_nguồn>, q=<số_phần>, close_last=<true|false>}`
- **`expl3` API:** `\faststats_group_quantiles:nnn {#1: new_id} {#2: src_id} {#3: q}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh dataset `grouped` đích | — |
| `src_id` | Bắt buộc | Định danh dataset nguồn (`raw` hoặc `freq`) | — |
| `q` | Tùy chọn | Số phần chia phân vị (vd `4` cho tứ phân vị, `10` cho thập phân vị) | `4` |
| `close_last` | Tùy chọn | Đóng ngoặc lớp cuối | `true` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Chia mẫu số liệu rời rạc thành $q$ nhóm có **cùng xấp xỉ $1/q$ số lượng quan sát** bằng cách lấy biên là các phân vị mẫu (equal-frequency binning).
- **Chương trình Toán phổ thông VN:** Toán 11–12 (phân tổ theo tứ phân vị/thập phân vị trong bài toán phân tầng mẫu).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu mẫu có nhiều giá trị trùng lặp dẫn đến hai mốc phân vị trùng nhau, engine tự hợp nhất các biên trùng và phát cảnh báo `duplicate-quantile-edges`.
- **Edge Cases:** Báo `invalid-option` nếu `q < 2` hoặc không phải số nguyên; `incompatible-type` nếu `src_id` không phải `raw` hay `freq`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=diem_sv, values={2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13}}
\StatGroupQuantiles{new_id=tu_phan, src_id=diem_sv, q=4}
Số nhóm: \StatGroupCount{tu_phan},
Lớp 1: $[\StatLowerAt{id=tu_phan, i=1}; \StatUpperAt{id=tu_phan, i=1})$
(tần số \StatFreqAt{id=tu_phan, i=1}).
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Số nhóm: 4, Lớp 1: $[2; 4.75)$ (tần số 3).
- **Giải phẫu hoạt động bên dưới:**
  - Tính 5 mốc biên phân vị `{2, 4.75, 7.5, 10.25, 13}`, chia 12 phần tử đều vào 4 nhóm `{3, 3, 3, 3}`.

---

## PHẦN KẾT LUẬN: BẢNG TRA CỨU NHANH (QUICK SELECTION MATRIX)

*"Khi nào dùng lệnh nào?" — Chọn đúng lệnh khởi tạo `grouped` trong 3 giây:*

| Đầu vào đề bài đang cho | Đặc điểm nổi bật | Dùng lệnh nào? |
|---|---|---|
| Cặp `[a;b)/n` đầy đủ từng nhóm | Đều hoặc không đều | `\StatCreateGrouped` |
| Hai danh sách tách rời `intervals` và `weights` | Tái dùng khung khoảng | `\StatCreateGroupedLists` |
| Bảng ngang 2 dòng cách nhau bởi `;` | Chép trực tiếp bảng ngang | `\StatCreateGroupedTable` |
| Giá trị đại diện $c_i$ và tần số $n_i$ | Biết $c_i$, không ghi khoảng | `\StatCreateGroupedMidpoints` *(hoặc `...Lists`)* |
| Các khoảng **đều nhau** $h$ bắt đầu từ `start` | Nhanh nhất cho bảng đều | `\StatCreateGroupedUniform` |
| Các mốc biên $b_0, b_1, \dots, b_k$ và tần số $n_i$ | Khoảng **không đều** | `\StatCreateGroupedBounds` |
| Nhóm số nguyên rời rạc `1-5, 6-10, ...` | Cần hiệu chỉnh $\pm 0.5$ | `\StatCreateGroupedFromDiscreteBins` |
| Tần số tương đối / `%` ghép nhóm + cỡ mẫu $N$ | Đề cho `%` hoặc $f_i$ | `\StatCreateGroupedRelFreq` *(hoặc `...Lists`)* |
| Tần số tích lũy từng nhóm `[a;b)/F_i` | Đề cho cột tích lũy $F_i$ | `\StatCreateGroupedCumFreq` |
| Dạng *"Dưới $b_1$: $F_1$; Dưới $b_2$: $F_2$..."* | Mốc biên + tích lũy trên | `\StatCreateGroupedCumFreqUpper` |
| Biểu đồ cột mật độ tần số (`[a;b)/d_i`) | $n_i = d_i \cdot (b_i - a_i)$ | `\StatCreateGroupedDensity` |
| Đã có mẫu `raw` / `freq`, muốn tự ghép nhóm đều | Theo Sturges/Scott/FD hoặc `width` | `\StatGroupRaw` |
| Đã có mẫu `raw` / `freq`, muốn chia đều tần số | Theo tứ/thập phân vị `q` | `\StatGroupQuantiles` |
