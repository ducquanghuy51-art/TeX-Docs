# SỔ TAY HƯỚNG DẪN SỬ DỤNG THỰC TẾ `fastStats.sty`
## Phân hệ: Module 1 — Nhóm 1: Khởi tạo Dữ liệu Rời rạc & Định tính (16 Basic & Discrete Constructors)

- **Gói LaTeX3:** `fastStats.sty` (v1.0 Production — Headless Statistical & Probability Backend)
- **Đối tượng độc giả:** Giáo viên Toán phổ thông (THCS & THPT), tác giả sách giáo khoa/tham khảo, người soạn đề thi trắc nghiệm/tự luận bằng LaTeX
- **Ngày biên soạn:** `2026-11-18`
- **File mã nguồn đối chiếu:** `module1/faststats-m1-discrete.code.tex`
- **Phạm vi:** 16 lệnh khởi tạo chính thức + 4 lệnh alias tương thích ngược, chia làm 3 phân nhóm:
  - **Phân nhóm 1A:** Nạp mẫu số liệu thô (`type = raw`, 5 lệnh + 2 alias)
  - **Phân nhóm 1B:** Bảng tần số, tần suất & tần số tích lũy (`type = freq`, 8 lệnh + 1 alias)
  - **Phân nhóm 1C:** Dữ liệu định tính / phân loại (`type = categorical`, 3 lệnh + 1 alias)

---

## PHẦN MỞ ĐẦU: TỔNG QUAN & QUY ƯỚC CỐT LÕI

`fastStats.sty` là một **Headless Backend** (động cơ tính toán thuần túy, không tự in văn bản hay vẽ hình). Mọi lệnh trong **Module 1 — Nhóm 1** chỉ làm một việc duy nhất: **phân tích cú pháp đầu vào, kiểm tra tính hợp lệ, nạp dữ liệu vào bộ nhớ `expl3` theo định danh `id`, và kích hoạt tính toán sẵn các chỉ số thống kê** (khi `auto_compute = true`). Sau đó, bạn dùng các lệnh ở Module 2 (như `\StatMean`, `\StatMedian`, `\StatQuartile`, `\StatMapRows`...) để lấy kết quả hiển thị ra đề thi hoặc bảng biểu.

### 4 Quy ước kỹ thuật dùng chung cho toàn bộ Nhóm 1
1. **Đánh giá biểu thức toán học (`l3fp`):** Mọi giá trị số học ở đầu vào đều đi qua `\fp_eval:n`. Bạn có thể nhập trực tiếp `1/3`, `sqrt(2)`, `2^3`, `pi`, `0.25*100` mà không cần tính tay trước.
2. **Quy tắc bọc ngoặc phân số `{a/b}/w`:** Trong các lệnh dùng dấu `/` để tách `giá_trị/trọng_số` (như `\StatCreateFreq`, `\StatCreateRelFreq`, `\StatCreateCumFreq`), nếu phần giá trị chứa dấu `/`, bạn **bắt buộc** bọc phần giá trị trong ngoặc nhọn: `{1/2}/5`, `{3/4}/0.25`.
3. **Tự động sắp xếp & Tính sẵn (`auto_compute`):**
   - `raw` (trừ `RawUnsorted`) và `freq` tự động sắp xếp tăng dần theo giá trị $x_i$ và tính sẵn `\g__faststats_<id>_metrics_prop` ngay khi khởi tạo.
   - `categorical` giữ nguyên thứ tự nhãn bạn khai báo (trừ `CategoricalRaw` hỗ trợ `sort=first|freq_desc|freq_asc|alpha`).
4. **Tính tương thích khóa `values` và `data`:** Trong `\StatCreateRaw` và `\StatCreateRawUnsorted`, bạn có thể dùng `values={...}` hoặc `data={...}` đều hợp lệ.

---

## PHÂN NHÓM 1A: NẠP MẪU SỐ LIỆU THÔ (`type = raw`)

---

### Lệnh 1: `\StatCreateRaw`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateRaw{id=<tên_id>, values={<x1, x2, ...>}}` *(hoặc dùng `data={...}`)*
- **`expl3` API:** `\faststats_create_raw:nn {#1: id} {#2: data_clist}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất (không chứa dấu cách/ký tự đặc biệt) | — |
| `values` / `data` | Bắt buộc | `clist` các số hoặc biểu thức `l3fp`; hỗ trợ nhân bản `N*x` | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Nạp nhanh một dãy số liệu thô rời rạc chưa gộp nhóm. Động cơ tự động sắp xếp tăng dần để phục vụ tính trung vị, tứ phân vị, khoảng tứ phân vị, ngoại lai (outliers).
- **Chương trình Toán phổ thông VN:** Toán 7 (số trung bình cộng của dãy số liệu), Toán 10 (KNTT Chương V, CTST Chương X, Cánh diều Chương VI: các số đặc trưng đo xu thế trung tâm và độ phân tán của mẫu số liệu không ghép nhóm).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Có thể viết lặp giá trị bằng cú pháp `N*x`, ví dụ `3*7.5` tương đương `7.5, 7.5, 7.5` (với `N` là số nguyên dương $\ge 1$).
- **Edge Cases:** Nếu danh sách rỗng hoặc chứa biểu thức không phải số thực, engine phát sinh lỗi `empty-input` hoặc `invalid-fp`. Nếu `id` đã tồn tại, sẽ ghi đè cảnh báo/lỗi tùy cấu hình `dataset-already-exists`. Dữ liệu sau khi nạp được sắp tăng dần; nếu cần giữ nguyên thứ tự ban đầu (ví dụ bài toán dãy số theo thời gian), hãy dùng `\StatCreateRawUnsorted`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=diem_toan, values={7, 8.5, 2*9, 6.5, 10, 8}}
Cỡ mẫu: $n = \StatN{diem_toan}$,
Trung bình: $\bar{x} = \StatMean{id=diem_toan, round=2}$,
Trung vị: $M_e = \StatMedian{diem_toan}$,
Tứ phân vị: $Q_1 = \StatQuartile{id=diem_toan, r=1}$, $Q_3 = \StatQuartile{id=diem_toan, r=3}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Cỡ mẫu: $n = 7$, Trung bình: $\bar{x} = 8.29$, Trung vị: $M_e = 8.5$, Tứ phân vị: $Q_1 = 7$, $Q_3 = 9$.
- **Giải phẫu hoạt động bên dưới:**
  - `type_tl` = `raw`, `meta_prop[sorted]` = `true`.
  - `values_fp_seq` = `{6.5, 7, 8, 8.5, 9, 9, 10}` (đã bung `2*9` và sắp tăng).
  - `weights_fp_seq` = `{1, 1, 1, 1, 1, 1, 1}`, `cum_freq_fp_seq` = `{1, 2, 3, 4, 5, 6, 7}`.
  - `metrics_prop` tính sẵn `n=7`, `mean=8.2857...`, `median=8.5`, `q1=7`, `q3=9`, `iqr=2`, `var_pop`, `var_sample`.

---

### Lệnh 2: `\StatCreateRawUnsorted`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateRawUnsorted{id=<tên_id>, values={<x1, x2, ...>}}` *(hoặc `data={...}`)*
- **`expl3` API:** `\faststats_create_raw_unsorted:nn {#1: id} {#2: data_clist}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `values` / `data` | Bắt buộc | `clist` các số hoặc biểu thức `l3fp` (hỗ trợ `N*x`) | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Nạp mẫu số liệu thô **giữ nguyên thứ tự gốc** theo trình tự quan sát (ví dụ điểm kiểm tra qua các tuần, sản lượng theo ngày). Rất hữu ích khi cần xuất lại đúng thứ tự ban đầu qua `\StatValAt` hoặc `\StatMapRows`, hoặc dùng làm một trục để ghép thành dữ liệu 2 chiều (`\StatZipBivariate`).
- **Chương trình Toán phổ thông VN:** Toán 6–10 (bài toán ghi chép số liệu thô theo thứ tự thu thập, so sánh mẫu trước và sau khi sắp xếp).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Mặc dù `values_fp_seq` không bị sắp lại, các hàm tính vị trí như `\StatMedian`, `\StatQuartile` vẫn tự động sắp trên bản sao tạm để đảm bảo giá trị toán học đúng chuẩn SGK.
- **Edge Cases:** Không dùng `\StatCreateRawUnsorted` nếu bạn muốn duyệt `\StatMapRows` theo thứ tự tăng dần; khi đó hãy dùng `\StatCreateRaw` hoặc gọi thêm `\StatSort`. Lỗi có thể gặp: `empty-input`, `invalid-fp`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRawUnsorted{id=nhiet_do, data={28, 31, 26, 29, 30}}
Nhiệt độ ngày đầu: \StatValAt{id=nhiet_do, i=1}$^\circ$C;
ngày thứ ba: \StatValAt{id=nhiet_do, i=3}$^\circ$C;
trung vị cả đợt: \StatMedian{nhiet_do}$^\circ$C.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Nhiệt độ ngày đầu: $28^\circ$C; ngày thứ ba: $26^\circ$C; trung vị cả đợt: $29^\circ$C.
- **Giải phẫu hoạt động bên dưới:**
  - `type_tl` = `raw`, `meta_prop[sorted]` = `false`.
  - `values_fp_seq` = `{28, 31, 26, 29, 30}` (giữ nguyên thứ tự nạp).
  - `metrics_prop` vẫn tính chính xác `median=29`, `min=26`, `max=31`.

---

### Lệnh 3: `\StatCreateRawRepeat` *(Alias: `\StatCreateRepeat`)*

#### 1. Cú pháp & Tham số
- **Document Command:**
  - Dạng 1 (cặp `n*x`): `\StatCreateRawRepeat{id=<tên_id>, data={<n1*x1, n2*x2, ...>}}`
  - Dạng 2 (lặp đơn): `\StatCreateRawRepeat{id=<tên_id>, a=<giá_trị>, n=<số_lần>}`
  - *(Alias rút gọn `\StatCreateRepeat{...}` hoạt động giống hệt)*
- **`expl3` API:** `\faststats_create_raw_repeat:nn {#1: id} {#2: spec}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `data` | Bắt buộc (nếu dùng Dạng 1) | `clist` dạng `n1*x1, n2*x2` | — |
| `a` | Bắt buộc (nếu dùng Dạng 2) | Giá trị số thực hoặc biểu thức `l3fp` | — |
| `n` | Bắt buộc (nếu dùng Dạng 2) | Số nguyên dương $\ge 1$ | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tạo nhanh một mẫu `raw` có nhiều giá trị lặp lại mà không phải gõ thủ công hàng chục lần (ví dụ tạo mẫu đối chứng hằng số, hoặc bung nhanh dữ liệu từ bảng ghi chép rút gọn).
- **Chương trình Toán phổ thông VN:** Toán 10 (mẫu số liệu có độ phân tán bằng $0$, hoặc ghép mẫu có nhiều phần tử trùng nhau).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu truyền cả `data` và `a`/`n`, engine ưu tiên xử lý `data` trước.
- **Edge Cases:** Số lần lặp `n` bắt buộc là số nguyên $\ge 1$; nếu `n <= 0` hoặc không phải số nguyên sẽ báo lỗi `invalid-repeat-count`. Nếu rỗng sẽ báo `empty-input`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRawRepeat{id=hang_so, a=5.5, n=6}
\StatCreateRepeat{id=nhom_diem, data={4*7, 3*8.5}}
Mẫu 1: $n=\StatN{hang_so}$, $s=\StatSDSample{hang_so}$.
Mẫu 2: $n=\StatN{nhom_diem}$, $\bar{x}=\StatMean{id=nhom_diem, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Mẫu 1: $n=6$, $s=0$. Mẫu 2: $n=7$, $\bar{x}=7.64$.
- **Giải phẫu hoạt động bên dưới:**
  - `hang_so`: `values_fp_seq` = `{5.5, 5.5, 5.5, 5.5, 5.5, 5.5}`, `var_sample=0`.
  - `nhom_diem`: `values_fp_seq` = `{7, 7, 7, 7, 8.5, 8.5, 8.5}`, `mean=53.5/7 \approx 7.6428...`.

---

### Lệnh 4: `\StatCreateRawRange` *(Alias: `\StatCreateRange`)*

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateRawRange{id=<tên_id>, a=<đầu>, b=<cuối>, step=<bước>}` *(Alias: `\StatCreateRange{...}`)*
- **`expl3` API:** `\faststats_create_raw_range:nnnn {#1: id} {#2: a} {#3: b} {#4: step}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `a` | Bắt buộc | Giá trị bắt đầu (`l3fp`) | — |
| `b` | Bắt buộc | Giá trị kết thúc (`l3fp`) | — |
| `step` | Tùy chọn | Bước nhảy khác `0` (`l3fp`) | `1` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Sinh tự động cấp số cộng từ `a` đến `b` với công sai `step`. Tiết kiệm thao tác khi tạo mẫu số nguyên liên tiếp (ví dụ các số từ 1 đến 20, hoặc lưới điểm chia đều để kiểm chứng tính chất cấp số cộng).
- **Chương trình Toán phổ thông VN:** Toán 10–11 (tính trung bình, phương sai của dãy số cách đều / cấp số cộng).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Hỗ trợ cả bước âm (`a > b` và `step < 0`, sau đó vẫn tự sắp tăng dần trong `raw`).
- **Edge Cases:**
  - Nếu `step = 0` hoặc dấu của `step` ngược chiều từ `a` đến `b` (vd `a=1, b=10, step=-1`), báo lỗi `invalid-step`.
  - Giới hạn an toàn tối đa **10.000 phần tử**; vượt quá sẽ báo lỗi `range-overflow` để tránh treo trình biên dịch TeX.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRawRange{id=chan_20, a=2, b=20, step=2}
Có \StatN{chan_20} số chẵn từ 2 đến 20;
trung bình: \StatMean{chan_20},
phương sai tổng thể: \StatVarPop{chan_20}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Có 10 số chẵn từ 2 đến 20; trung bình: 11, phương sai tổng thể: 33.
- **Giải phẫu hoạt động bên dưới:**
  - `values_fp_seq` = `{2, 4, 6, 8, 10, 12, 14, 16, 18, 20}`, `n=10`.
  - `metrics_prop` tính sẵn `mean=11`, `median=11`, `var_pop=33`.

---

### Lệnh 5: `\StatCreateRawMatrix`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateRawMatrix{id=<tên_id>, data={<hàng_1>; <hàng_2>; ...}}`
- **`expl3` API:** `\faststats_create_raw_matrix:nn {#1: id} {#2: matrix_tl}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `data` | Bắt buộc | Các hàng cách nhau bởi `;`, mỗi hàng là `clist` các số | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Nạp nhanh bảng số liệu chữ nhật nhiều dòng (thường chép trực tiếp từ đề bài dạng bảng $m \times n$ chứa $m \cdot n$ số liệu đo đạc của cùng một biến) và tự động duỗi phẳng thành một mẫu `raw` duy nhất.
- **Chương trình Toán phổ thông VN:** Toán 10 (các bài toán thống kê bảng số liệu nhiều hàng: sản lượng, chiều cao, điểm thi của cả lớp trình bày theo từng bàn/tổ).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Các hàng không bắt buộc phải có cùng độ dài; mọi phần tử sau khi tách `;` và `,` đều được nối lại và sắp xếp tăng dần.
- **Edge Cases:** Không dùng dấu `;` ở cuối chuỗi nếu không cần thiết (nếu có hàng rỗng sẽ bị bỏ qua hoặc báo `empty-input` nếu toàn bộ rỗng).

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRawMatrix{
  id=chieu_cao,
  data={158, 162, 165, 160; 170, 168, 164, 166; 161, 163, 167, 169}
}
Tổng số học sinh: \StatN{chieu_cao},
Khoảng biến thiên: $R = \StatRange{chieu_cao}$ cm,
Độ lệch chuẩn mẫu: $s \approx \StatSDSample{id=chieu_cao, round=2}$ cm.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tổng số học sinh: 12, Khoảng biến thiên: $R = 12$ cm, Độ lệch chuẩn mẫu: $s \approx 3.61$ cm.
- **Giải phẫu hoạt động bên dưới:**
  - Chuỗi 3 hàng được tách `;` rồi ghép thành 12 phần tử, sắp tăng `{158, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170}`.
  - `metrics_prop`: `n=12`, `min=158`, `max=170`, `range=12`, `sd_sample \approx 3.60555...`.

---

## PHÂN NHÓM 1B: BẢNG TẦN SỐ, TẦN SUẤT & TẦN SỐ TÍCH LŨY (`type = freq`)

---

### Lệnh 6: `\StatCreateFreq`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateFreq{id=<tên_id>, data={<x1/n1, x2/n2, ...>}}`
- **`expl3` API:** `\faststats_create_freq:nn {#1: id} {#2: pairs_clist}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `data` | Bắt buộc | `clist` các cặp `x_i/n_i` (`x_i` là giá trị, `n_i \ge 0` là tần số) | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Lệnh chủ lực để nhập **bảng phân bố tần số rời rạc** dạng gọn `giá_trị/tần_số`.
- **Chương trình Toán phổ thông VN:** Toán 7, Toán 9 (KNTT, CTST, Cánh diều), Toán 10 (tính trung bình, mốt, trung vị, tứ phân vị, phương sai, độ lệch chuẩn từ bảng tần số).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu `x_i` là phân số hoặc biểu thức có dấu `/`, **bắt buộc bọc ngoặc nhọn phần giá trị**: `{1/2}/4, {3/2}/6`.
- Nếu nhập trùng giá trị $x_i$ hoặc chưa đúng thứ tự tăng dần, engine tự động sắp xếp tăng dần theo $x_i$.
- **Edge Cases:**
  - Nếu thiếu dấu `/` hoặc có nhiều hơn 1 dấu `/` ngoài ngoặc nhọn: báo `malformed-pair` hoặc `ambiguous-slash`.
  - Nếu $n_i < 0$: báo `negative-weight`. Nếu $\sum n_i = 0$: báo `zero-total-weight`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateFreq{id=so_loi, data={0/5, 1/12, 2/15, 3/6, 4/2}}
Số bài: $N = \StatN{so_loi}$,
Số lỗi TB: $\bar{x} = \StatMean{id=so_loi, round=2}$,
Mốt: $M_o = \StatMode{so_loi}$,
Khoảng tứ phân vị: $\Delta_Q = \StatIQR{so_loi}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Số bài: $N = 40$, Số lỗi TB: $\bar{x} = 1.7$, Mốt: $M_o = 2$, Khoảng tứ phân vị: $\Delta_Q = 1$.
- **Giải phẫu hoạt động bên dưới:**
  - `type_tl` = `freq`.
  - `values_fp_seq` = `{0, 1, 2, 3, 4}`, `weights_fp_seq` = `{5, 12, 15, 6, 2}`, `cum_freq_fp_seq` = `{5, 17, 32, 38, 40}`.
  - `metrics_prop`: `n=40`, `mean=1.7`, `mode=2`, `q1=1`, `q3=2`, `iqr=1`.

---

### Lệnh 7: `\StatCreateFreqLists`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateFreqLists{id=<tên_id>, values={<x1, x2, ...>}, weights={<n1, n2, ...>}}`
- **`expl3` API:** `\faststats_create_freq_lists:nnn {#1: id} {#2: values} {#3: weights}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `values` | Bắt buộc | `clist` các giá trị $x_i$ | — |
| `weights` | Bắt buộc | `clist` các tần số $n_i$ tương ứng | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Nhập bảng tần số khi bạn đã có sẵn hai danh sách tách rời (ví dụ sao chép từ hai cột/hàng riêng biệt của bảng Excel hoặc từ macro sinh biến khác). Hoàn toàn tránh được xung đột dấu `/` khi $x_i$ là phân số.
- **Chương trình Toán phổ thông VN:** Toán 9–10 (bảng tần số có giá trị dạng phân số hoặc biểu thức căn thức).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Số lượng phần tử ở `values` và `weights` phải bằng nhau tuyệt đối.
- **Edge Cases:** Nếu số phần tử hai danh sách khác nhau: báo `length-mismatch`. Nếu có $n_i < 0$: báo `negative-weight`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateFreqLists{
  id=nang_suat,
  values={1/2, 3/4, 1, 5/4},
  weights={4, 8, 12, 6}
}
Cỡ mẫu: \StatN{nang_suat},
Trung bình: $\bar{x} = \StatMean{id=nang_suat, round=3}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Cỡ mẫu: 30, Trung bình: $\bar{x} = 0.917$.
- **Giải phẫu hoạt động bên dưới:**
  - Các phân số `1/2`, `3/4`, `5/4` được `l3fp` đánh giá trực tiếp thành `0.5`, `0.75`, `1.25` mà không cần bọc `{...}`.
  - `weights_fp_seq` = `{4, 8, 12, 6}`, `n=30`, `mean=27.5/30 \approx 0.91667`.

---

### Lệnh 8: `\StatCreateFreqTable`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateFreqTable{id=<tên_id>, data={<x1, x2, ...>; <n1, n2, ...>}}`
- **`expl3` API:** `\faststats_create_freq_table:nn {#1: id} {#2: table_tl}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `data` | Bắt buộc | Đúng 2 hàng cách nhau bởi `;`: hàng 1 là `values`, hàng 2 là `weights` | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Nhập bảng tần số theo đúng bố cục bảng ngang 2 dòng trong sách giáo khoa (dòng trên là Giá trị $x$, dòng dưới là Tần số $n$).
- **Chương trình Toán phổ thông VN:** Toán 7–10 (bảng tần số ngang chuẩn SGK).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Phải có đúng 1 dấu `;` chia tách 2 hàng.
- **Edge Cases:** Nếu thiếu dấu `;` hoặc có hơn 2 hàng: báo `malformed-table`. Nếu số cột hai hàng lệch nhau: báo `length-mismatch`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateFreqTable{
  id=diem_15p,
  data={5, 6, 7, 8, 9, 10; 2, 5, 11, 14, 6, 2}
}
Sĩ số: \StatN{diem_15p},
Điểm TB: \StatMean{id=diem_15p, round=2},
Độ lệch chuẩn: \StatSDPop{id=diem_15p, round=2}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Sĩ số: 40, Điểm TB: 7.58, Độ lệch chuẩn: 1.16.
- **Giải phẫu hoạt động bên dưới:**
  - Tự động tách 2 hàng qua `;` rồi gọi `\faststats_create_freq_lists:nnn`.
  - `values_fp_seq` = `{5, 6, 7, 8, 9, 10}`, `weights_fp_seq` = `{2, 5, 11, 14, 6, 2}`, `n=40`.

---

### Lệnh 9: `\StatCreateFreqFromTally` *(Alias: `\StatCreateTally`)*

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateFreqFromTally{id=<tên_id>, data={<x1: ||||, x2: ||, ...>}}` *(Alias: `\StatCreateTally{...}`)*
- **`expl3` API:** `\faststats_create_freq_from_tally:nn {#1: id} {#2: tally_clist}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `data` | Bắt buộc | `clist` dạng `giá_trị: vạch_đếm` (dùng ký tự `|`, `/`, `\`, `I`; khoảng trắng bị bỏ qua) | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Chuyển đổi trực tiếp **bảng kiểm đếm (tally chart)** với các nét gạch bó 5 (`||||/` hoặc `||||`) thành bảng tần số `freq` chuẩn xác, giúp giáo viên THCS mô phỏng bài học thu thập dữ liệu thực hành ngay trong tài liệu LaTeX.
- **Chương trình Toán phổ thông VN:** Toán 6 (KNTT/CTST/Cánh diều: Thu thập và phân loại dữ liệu, bảng kiểm đếm).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Tách giá trị và phần gạch đếm bằng dấu `:`. Khoảng trắng giữa các nhóm 5 gạch (ví dụ `||||/ |||`) được tự động bỏ qua khi đếm.
- **Edge Cases:** Nếu trong phần vạch đếm có ký tự lạ ngoài `|`, `/`, `\`, `I` và khoảng trắng: báo lỗi `invalid-tally-char`. Nếu thiếu dấu `:`: báo `malformed-pair`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateFreqFromTally{
  id=co_ao,
  data={38: ||||/, 39: ||||/ |||, 40: ||||/ ||||/, 41: ||||}
}
Tổng số áo đã kiểm: \StatN{co_ao},
Cỡ áo phổ biến nhất (Mốt): \StatMode{co_ao},
Tần số cỡ 39: \StatFreqOf{id=co_ao, x=39}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tổng số áo đã kiểm: 27, Cỡ áo phổ biến nhất (Mốt): 40, Tần số cỡ 39: 8.
- **Giải phẫu hoạt động bên dưới:**
  - `38` $\to$ 5 gạch, `39` $\to$ 8 gạch, `40` $\to$ 10 gạch, `41` $\to$ 4 gạch.
  - `type_tl` = `freq`, `values_fp_seq` = `{38, 39, 40, 41}`, `weights_fp_seq` = `{5, 8, 10, 4}`, `n=27`.

---

### Lệnh 10: `\StatCreateRelFreq`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateRelFreq{id=<tên_id>, data={<x1/f1, x2/f2, ...>}, n=<N>}`
- **`expl3` API:** `\faststats_create_rel_freq:nnn {#1: id} {#2: pairs} {#3: n}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `data` | Bắt buộc | `clist` cặp `x_i/f_i` (`f_i` là số thập phân trong `[0,1]` hoặc phần trăm `25%`) | — |
| `n` | Bắt buộc | Cỡ mẫu tổng $N > 0$ | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Khôi phục đầy đủ bảng tần số (`n_i = f_i \cdot N`) từ **bảng tần số tương đối (bảng tần suất)** dạng số thập phân hoặc phần trăm `%` khi đề bài cho trước cỡ mẫu $N$.
- **Chương trình Toán phổ thông VN:** Toán 9 (KNTT Chương VI, CTST Chương VII: Bảng tần số tương đối và biểu đồ tần số tương đối).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu có ký tự `%` ở cuối trọng số (vd `25%`), engine tự động chia `100` để đổi về `0.25`.
- **Edge Cases:**
  - Nếu $f_i < 0$ hoặc $f_i > 1$: báo lỗi `invalid-probability`.
  - Nếu tổng các $f_i$ lệch khỏi `1` quá ngưỡng dung sai (`1e-4`): phát cảnh báo `relfreq-sum-mismatch` (nhưng vẫn tiếp tục nạp để không làm gãy số liệu làm tròn của SGK).

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRelFreq{
  id=ket_qua,
  data={5/10%, 6/20%, 7/40%, 8/20%, 9/10%},
  n=50
}
Tần số điểm 7: \StatFreqOf{id=ket_qua, x=7},
Điểm trung bình: \StatMean{ket_qua}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tần số điểm 7: 20, Điểm trung bình: 7.
- **Giải phẫu hoạt động bên dưới:**
  - Đổi `{10%, 20%, 40%, 20%, 10%}` thành `{0.1, 0.2, 0.4, 0.2, 0.1}`, nhân `n=50` thu được `weights_fp_seq` = `{5, 10, 20, 10, 5}`.
  - `type_tl` = `freq`, `n=50`, `mean=7`.

---

### Lệnh 11: `\StatCreateRelFreqLists`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateRelFreqLists{id=<tên_id>, values={<x1, ...>}, rel_weights={<f1, ...>}, n=<N>}`
- **`expl3` API:** `\faststats_create_rel_freq_lists:nnnn {#1: id} {#2: values} {#3: rel_weights} {#4: n}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `values` | Bắt buộc | `clist` các giá trị $x_i$ | — |
| `rel_weights` | Bắt buộc | `clist` các tần suất $f_i$ (hỗ trợ `%`) | — |
| `n` | Bắt buộc | Cỡ mẫu tổng $N > 0$ | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Phiên bản 2 danh sách tách rời của `\StatCreateRelFreq`, thuận tiện khi giá trị $x_i$ chứa phân số hoặc cần tái sử dụng danh sách tần suất có sẵn.
- **Chương trình Toán phổ thông VN:** Toán 9 (bài tập bảng tần số tương đối).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Quy tắc `%` và kiểm tra tổng $\sum f_i \approx 1$ giống `\StatCreateRelFreq`.
- **Edge Cases:** Báo lỗi `length-mismatch` nếu độ dài `values` khác `rel_weights`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRelFreqLists{
  id=thoi_gian,
  values={1/2, 1, 3/2, 2},
  rel_weights={0.2, 0.3, 0.4, 0.1},
  n=40
}
Số học sinh học từ 1.5h trở xuống: \StatCumFreqOf{id=thoi_gian, x=1.5},
Trung bình: \StatMean{id=thoi_gian, round=2} giờ.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Số học sinh học từ 1.5h trở xuống: 36, Trung bình: 1.2 giờ.
- **Giải phẫu hoạt động bên dưới:**
  - `values_fp_seq` = `{0.5, 1, 1.5, 2}`, `weights_fp_seq` = `{8, 12, 16, 4}`, `cum_freq_fp_seq` = `{8, 20, 36, 40}`.

---

### Lệnh 12: `\StatCreateCumFreq`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateCumFreq{id=<tên_id>, data={<x1/F1, x2/F2, ...>}}`
- **`expl3` API:** `\faststats_create_cum_freq:nn {#1: id} {#2: pairs}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `data` | Bắt buộc | `clist` các cặp `x_i/F_i` với $F_i$ là tần số tích lũy không giảm | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Khi đề bài chỉ cho **bảng tần số tích lũy** $F_i = n_1 + \dots + n_i$, lệnh này tự động sai phân ngược ($n_1 = F_1$, $n_i = F_i - F_{i-1}$) để khôi phục bảng tần số chuẩn `freq`, giúp tính ngay trung bình, mốt, độ lệch chuẩn mà không cần trừ tay.
- **Chương trình Toán phổ thông VN:** Toán 9–10 (bài tập đọc và chuyển đổi giữa bảng tần số tích lũy và bảng tần số).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu $x_i$ có dấu `/`, nhớ bọc ngoặc `{a/b}/F_i`.
- **Edge Cases:** Vì tần số $n_i \ge 0$, dãy $F_i$ phải không âm và không giảm ($0 \le F_1 \le F_2 \le \dots \le F_k$). Nếu $F_i < F_{i-1}$: báo lỗi `non-monotonic-cumfreq`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateCumFreq{id=tich_luy, data={4/3, 5/9, 6/21, 7/33, 8/40}}
Tần số tại điểm 6: \StatFreqOf{id=tich_luy, x=6},
Trung bình: \StatMean{id=tich_luy, round=2}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tần số tại điểm 6: 12, Trung bình: 6.3.
- **Giải phẫu hoạt động bên dưới:**
  - Sai phân ngược từ `{3, 9, 21, 33, 40}` thành `weights_fp_seq` = `{3, 6, 12, 12, 7}`.
  - `cum_freq_fp_seq` = `{3, 9, 21, 33, 40}`, `n=40`.

---

### Lệnh 13: `\StatCreateCumRelFreq`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateCumRelFreq{id=<tên_id>, data={<x1/CRF1, x2/CRF2, ...>}, n=<N>}`
- **`expl3` API:** `\faststats_create_cum_rel_freq:nnn {#1: id} {#2: pairs} {#3: n}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `data` | Bắt buộc | `clist` cặp `x_i/CRF_i` ($CRF_i \in [0, 1]$ hoặc `...%`, không giảm) | — |
| `n` | Bắt buộc | Cỡ mẫu tổng $N > 0$ | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Khôi phục bảng tần số `freq` từ **bảng tần số tương đối tích lũy** (ví dụ `20%, 55%, 85%, 100%`) và cỡ mẫu $N$. Engine tự đổi `%`, kiểm tra tính đơn điệu, sai phân ngược để lấy $f_i$, rồi nhân $N$ ra tần số $n_i$.
- **Chương trình Toán phổ thông VN:** Toán 9–10 (bài tập đọc đồ thị/bảng tần số tương đối tích lũy).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Hỗ trợ cả dạng thập phân (`0.2, 0.55, 1.0`) và dạng phần trăm (`20%, 55%, 100%`).
- **Edge Cases:**
  - Nếu $CRF_i \notin [0, 1]$: báo `invalid-probability`.
  - Nếu $CRF_i < CRF_{i-1}$: báo `non-monotonic-cumfreq`.
  - Nếu $CRF_k$ cuối cùng lệch khỏi `1` quá `1e-4`: phát cảnh báo `relfreq-sum-mismatch`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateCumRelFreq{
  id=crf_mau,
  data={1/20%, 2/50%, 3/85%, 4/100%},
  n=20
}
Tần số tại $x=3$: \StatFreqOf{id=crf_mau, x=3},
Giá trị trung bình: \StatMean{crf_mau}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tần số tại $x=3$: 7, Giá trị trung bình: 2.45.
- **Giải phẫu hoạt động bên dưới:**
  - Sai phân `{0.2, 0.5, 0.85, 1.0}` $\to$ `{0.2, 0.3, 0.35, 0.15}`, nhân `n=20` $\to$ `weights_fp_seq` = `{4, 6, 7, 3}`.

---

## PHÂN NHÓM 1C: DỮ LIỆU ĐỊNH TÍNH / PHÂN LOẠI (`type = categorical`)

---

### Lệnh 14: `\StatCreateCategorical`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateCategorical{id=<tên_id>, data={<nhãn1/n1, nhãn2/n2, ...>}}`
- **`expl3` API:** `\faststats_create_categorical:nn {#1: id} {#2: pairs}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `data` | Bắt buộc | `clist` các cặp `nhãn_i/n_i` (nhãn là chuỗi chữ UTF-8, $n_i \ge 0$) | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Nạp dữ liệu định tính (không phải số, như xếp loại học lực `Giỏi, Khá, Đạt`, phương tiện đi học, môn học yêu thích) kèm tần số để tính cỡ mẫu $N$, tỷ lệ phần trăm từng loại, xuất góc biểu đồ hình quạt tròn (`\StatExportPieAngles`) hoặc duyệt in bảng (`\StatMapRows`).
- **Chương trình Toán phổ thông VN:** Toán 6–7–8 (Biểu đồ cột, biểu đồ hình quạt tròn cho dữ liệu phân loại).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Giữ nguyên thứ tự nhãn bạn nhập vào.
- **Edge Cases:** Nhãn không được rỗng (nếu rỗng báo `empty-label`). Trọng số $n_i < 0$ báo `negative-weight`. Không gọi `\StatMean` hay `\StatMedian` trên `categorical` vì không có ý nghĩa toán học (hãy dùng `\StatN`, `\StatFreqAt`, `\StatPercentAt`, `\StatMode`).

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastStats}
\begin{document}
\StatCreateCategorical{
  id=hoc_luc,
  data={Tốt/12, Khá/18, Đạt/8, Chưa đạt/2}
}
Tổng số HS: \StatN{hoc_luc},
Loại phổ biến nhất: \StatMode{hoc_luc},
Tỷ lệ Tốt: \StatPercentAt{id=hoc_luc, i=1}\%.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tổng số HS: 40, Loại phổ biến nhất: Khá, Tỷ lệ Tốt: 30%.
- **Giải phẫu hoạt động bên dưới:**
  - `type_tl` = `categorical`.
  - `labels_seq` = `{Tốt, Khá, Đạt, Chưa đạt}`, `weights_fp_seq` = `{12, 18, 8, 2}`, `n=40`, `mode=Khá`.

---

### Lệnh 15: `\StatCreateCategoricalLists`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateCategoricalLists{id=<tên_id>, labels={<nhãn1, ...>}, weights={<n1, ...>}}`
- **`expl3` API:** `\faststats_create_categorical_lists:nnn {#1: id} {#2: labels} {#3: weights}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `labels` | Bắt buộc | `clist` các nhãn chuỗi | — |
| `weights` | Bắt buộc | `clist` các tần số $n_i \ge 0$ tương ứng | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Phiên bản 2 danh sách tách rời của `\StatCreateCategorical`, đặc biệt hữu ích khi **tên nhãn chứa dấu `/`** (ví dụ `Nam/Nữ`, `Toán/Lý`) mà nếu viết `Nam/Nữ/15` sẽ bị hiểu nhầm dấu phân cách.
- **Chương trình Toán phổ thông VN:** Toán 6–8 (thống kê dữ liệu định tính có nhãn ghép).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Độ dài `labels` và `weights` phải bằng nhau.
- **Edge Cases:** Báo `length-mismatch` nếu 2 danh sách lệch kích thước, `empty-label` nếu có nhãn rỗng.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastStats}
\begin{document}
\StatCreateCategoricalLists{
  id=phuong_tien,
  labels={Đi bộ, Xe đạp, Xe buýt, Xe máy/Ô tô},
  weights={10, 15, 9, 6}
}
Tổng: \StatN{phuong_tien} HS;
Tỷ lệ đi bộ: \StatPercentAt{id=phuong_tien, i=1}\%.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tổng: 40 HS; Tỷ lệ đi bộ: 25%.
- **Giải phẫu hoạt động bên dưới:**
  - `labels_seq` = `{Đi bộ, Xe đạp, Xe buýt, Xe máy/Ô tô}` (giữ nguyên dấu `/` trong nhãn).
  - `weights_fp_seq` = `{10, 15, 9, 6}`, `n=40`.

---

### Lệnh 16: `\StatCreateCategoricalRaw` *(Alias: `\StatCreateVote`)*

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCreateCategoricalRaw{id=<tên_id>, items={<l1, l2, ...>}, sort=<chế_độ>}` *(Alias: `\StatCreateVote{...}`)*
- **`expl3` API:** `\faststats_create_categorical_raw:nnn {#1: id} {#2: items} {#3: sort}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `items` | Bắt buộc | `clist` danh sách thô các phiếu bầu / nhãn lặp lại | — |
| `sort` | Tùy chọn | `first` \| `freq_desc` \| `freq_asc` \| `alpha` | `first` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tự động **gom nhóm và đếm tần số** từ một danh sách phiếu thô lộn xộn (ví dụ kết quả bầu lớp trưởng, khảo sát màu sắc yêu thích của 30 học sinh), rồi tùy chọn sắp xếp theo thứ tự xuất hiện (`first`), tần số giảm dần (`freq_desc`), tần số tăng dần (`freq_asc`) hoặc bảng chữ cái (`alpha`).
- **Chương trình Toán phổ thông VN:** Toán 6 (thực hành kiểm phiếu, lập bảng thống kê từ danh sách ghi chép thô).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- `sort=freq_desc` rất tiện khi muốn đứng đầu là đối tượng được chọn nhiều nhất (đồng thời là `\StatLabelAt{id=..., i=1}`).
- **Edge Cases:** Nếu `items` rỗng: báo `empty-input`. Nếu có phần tử rỗng: báo `empty-label`. Nếu truyền giá trị `sort` ngoài 4 tùy chọn trên: báo `invalid-option`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastStats}
\begin{document}
\StatCreateVote{
  id=bau_chon,
  items={An, Bình, An, Chi, Bình, An, Chi, An},
  sort=freq_desc
}
Tổng số phiếu: \StatN{bau_chon}.
Dẫn đầu: \StatLabelAt{id=bau_chon, i=1}
(\StatFreqAt{id=bau_chon, i=1} phiếu, \StatPercentAt{id=bau_chon, i=1}\%).
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tổng số phiếu: 8. Dẫn đầu: An (4 phiếu, 50%).
- **Giải phẫu hoạt động bên dưới:**
  - Tự động đếm: `An: 4`, `Bình: 2`, `Chi: 2`.
  - Với `sort=freq_desc`, sắp lại thành `labels_seq` = `{An, Bình, Chi}`, `weights_fp_seq` = `{4, 2, 2}`, `n=8`.

---

## PHẦN KẾT LUẬN: BẢNG TRA CỨU NHANH (QUICK SELECTION MATRIX)

*"Khi nào dùng lệnh nào?" — Chọn đúng lệnh trong 3 giây:*

| Dữ liệu bạn đang có trên tay | Cần lưu kiểu gì? | Dùng lệnh nào? |
|---|---|---|
| Dãy số rời rạc thô: `7, 8, 9, 8.5...` (cần tự sắp tăng) | `raw` | `\StatCreateRaw` |
| Dãy số thô muốn giữ nguyên thứ tự thu thập ban đầu | `raw` | `\StatCreateRawUnsorted` |
| Một giá trị lặp nhiều lần (`a, n`) hoặc cặp `n*x` | `raw` | `\StatCreateRawRepeat` *(hoặc `\StatCreateRepeat`)* |
| Dãy số cách đều từ `a` đến `b` với bước `step` | `raw` | `\StatCreateRawRange` *(hoặc `\StatCreateRange`)* |
| Bảng số thô nhiều dòng cách nhau bởi `;` | `raw` | `\StatCreateRawMatrix` |
| Bảng tần số dạng cặp gọn `x1/n1, x2/n2` | `freq` | `\StatCreateFreq` |
| Bảng tần số gồm 2 danh sách tách rời `values`, `weights` | `freq` | `\StatCreateFreqLists` |
| Bảng tần số ngang 2 dòng tách bởi `;` (`values; weights`) | `freq` | `\StatCreateFreqTable` |
| Bảng kiểm đếm vạch `x1: ||||/, x2: |||` | `freq` | `\StatCreateFreqFromTally` *(hoặc `\StatCreateTally`)* |
| Bảng tần số tương đối / phần trăm (`x1/25%`) + cỡ mẫu `n` | `freq` | `\StatCreateRelFreq` (hoặc `\StatCreateRelFreqLists`) |
| Bảng tần số tích lũy (`x1/F1, x2/F2`) | `freq` | `\StatCreateCumFreq` |
| Bảng tần số tương đối tích lũy (`x1/20%`) + cỡ mẫu `n` | `freq` | `\StatCreateCumRelFreq` |
| Bảng dữ liệu chữ/định tính dạng `nhãn1/n1, nhãn2/n2` | `categorical` | `\StatCreateCategorical` |
| Dữ liệu chữ/định tính 2 danh sách (nhãn có chứa `/`) | `categorical` | `\StatCreateCategoricalLists` |
| Danh sách phiếu bầu / nhãn thô lặp lại cần tự đếm & sắp | `categorical` | `\StatCreateCategoricalRaw` *(hoặc `\StatCreateVote`)* |
