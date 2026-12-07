# SỔ TAY HƯỚNG DẪN SỬ DỤNG THỰC TẾ `fastStats.sty`
## Phân hệ: Module 2 — Nhóm 2.1: Kích thước, Tần số & Truy xuất Phần tử (14 Getters)

- **Gói LaTeX3:** `fastStats.sty` (v1.0 Production — Headless Statistical & Probability Backend)
- **Đối tượng độc giả:** Giáo viên Toán THCS/THPT, tác giả sách, người soạn đề thi Chương trình GDPT 2018 (Lớp 6–12)
- **Ngày biên soạn:** `2026-11-18`
- **File mã nguồn đối chiếu:** `module2/faststats-m2-getters.code.tex` (Mục A — Dòng 91–359)
- **Phạm vi:** Đầy đủ **14 lệnh Getter Expandable** thuộc Nhóm 2.1, chia làm 3 tiểu nhóm chức năng:
  - **Tiểu nhóm 2.1A:** Kích thước Tổng thể & Số nhóm (2 lệnh: `\StatN`, `\StatGroupCount`)
  - **Tiểu nhóm 2.1B:** Truy xuất theo Chỉ số vị trí `index` & Tra cứu theo giá trị `x` (8 lệnh: `\StatValAt`, `\StatLabelAt`, `\StatFreqAt`, `\StatRelFreqAt`, `\StatPercentAt`, `\StatCumFreqAt`, `\StatFreqOf`, `\StatCumFreqOf`)
  - **Tiểu nhóm 2.1C:** Truy xuất Biên & Mật độ Lớp Ghép nhóm (4 lệnh: `\StatLowerAt`, `\StatUpperAt`, `\StatBinWidthAt`, `\StatDensityAt`)

---

## PHẦN MỞ ĐẦU: TỔNG QUAN & QUY ƯỚC TRUY XUẤT KHẢ MỞ RỘNG

Tất cả 14 lệnh trong **Module 2 — Nhóm 2.1** đều là **hàm thuần túy khả mở rộng (`Expandable`)**, được khai báo bằng `\NewExpandableDocumentCommand` và `\cs_new:Npn`. Điều này có nghĩa là bạn có thể nhúng trực tiếp chúng vào bên trong `\fp_eval:n{...}`, `\edef`, nội dung ô bảng `tabular`, hoặc làm tham số tọa độ cho TikZ/PGFPlots mà không gặp lỗi mở rộng.

### 4 Quy ước kỹ thuật cốt lõi của Nhóm 2.1
1. **Chỉ số vị trí `index` tính từ `1` (1-based):** Các lệnh `*At` dùng khóa `index=1, 2, ..., k` (mặc định `index=1` nếu bỏ qua).
2. **Hỗ trợ Shorthand `{<id>}`:** Với các lệnh chỉ cần `id` (như `\StatN{diem}`, `\StatGroupCount{diem}`), bạn có thể bỏ qua `id=`. Với lệnh có nhiều khóa (`index`, `x`, `round`), luôn ghi rõ `id=..., index=...`.
3. **Thứ tự ưu tiên làm tròn `round`:** Nếu truyền `round=<số>` trong lệnh Getter, hệ thống làm tròn theo `<số>` chữ số thập phân; nếu bỏ trống, dùng `round` trong metadata của dataset hoặc `default_meta_prop` toàn cục; nếu vẫn rỗng sẽ trả về nguyên độ chính xác `l3fp`.
4. **Biến thể gán biến `expl3` (`:...N`):** Mọi lệnh đều có thêm biến thể protected kết thúc bằng `N` (ví dụ `\faststats_get_freq_at:nnnN {#1:id} {#2:index} {#3:round} {#4:tl_var}`) có kiểm tra tồn tại dataset trước khi gán.

---

## TIỂU NHÓM 2.1A: KÍCH THƯỚC TỔNG THỂ & SỐ NHÓM (2 LỆNH)

---

### Lệnh 1: `\StatN`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatN{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatN{<id>}`)*
- **`expl3` API:** `\faststats_get_n:nn {#1: id} {#2: round}` *(expandable)* và `\faststats_get_n:nnN {#1: id} {#2: round} {#3: tl_var}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `round` | Tùy chọn | Số nguyên $\ge 0$ | Theo meta hoặc không làm tròn |

#### 2. Mục đích & Bối cảnh Ứng dụng
Trả về **cỡ mẫu tổng $N = \sum w_i$** của dataset (số lượng phần tử đối với `raw`, tổng tần số đối với `freq`/`grouped`/`categorical`/`contingency`, tổng xác suất $\approx 1$ đối với `rv`).
- **Chương trình Toán phổ thông VN:** Toán 6–12 (Mọi bài toán thống kê cần biết cỡ mẫu $N$ để tính công thức số trung bình, tứ phân vị, xác suất thực nghiệm).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Expandable 100%, dùng trực tiếp trong `\fp_eval:n{\StatN{a} + \StatN{b}}`. Với `bivariate` có trọng số, trả về tổng trọng số $\sum w_i$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateFreq{id=diem_thi, data={6/4, 7/10, 8/16, 9/8, 10/2}}
Tổng số học sinh dự thi: $N = \StatN{diem_thi}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tổng số học sinh dự thi: $N = 40$.
- **Giải phẫu hoạt động bên dưới:**
  - Đọc khóa `n` từ `\g__faststats_diem_thi_metrics_prop` trong thời gian $O(1)$ qua `\__faststats_format_fp:nnn`.

---

### Lệnh 2: `\StatGroupCount`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatGroupCount{id=<tên_id>}` *(hỗ trợ shorthand `\StatGroupCount{<id>}`)*
- **`expl3` API:** `\faststats_get_group_count:n {#1: id}` *(expandable)* và `\faststats_get_group_count:nN {#1: id} {#2: int_var}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Trả về **số lượng nhóm / số giá trị phân biệt $k$** (số lớp của bảng `grouped`, số giá trị phân biệt của `freq`/`rv`, số mốc của `series`, số phần tử của `raw`). Rất cần thiết khi viết vòng lặp `\int_step_inline:nn { \StatGroupCount{...} }` để duyệt hết các nhóm.
- **Chương trình Toán phổ thông VN:** Toán 11–12 (Xác định số nhóm $k$ của bảng phân bố tần số ghép nhóm).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Expandable 100%. Với `categorical` hoặc `series`, nếu cần đếm số nhãn mà `values_fp_seq` rỗng (như `categorical` chỉ dùng `labels_seq` + `weights_fp_seq`), lưu ý `categorical` có thể trả về số phần tử của `values_fp_seq` hoặc dùng `\StatMapRows` để duyệt an toàn.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedUniform{id=chieu_cao, start=150, width=5, weights={3, 9, 15, 8, 5}}
Bảng có \StatGroupCount{chieu_cao} nhóm khoảng và cỡ mẫu $N = \StatN{chieu_cao}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Bảng có 5 nhóm khoảng và cỡ mẫu $N = 40$.
- **Giải phẫu hoạt động bên dưới:**
  - Gọi `\seq_count:c { g__faststats_chieu_cao_values_fp_seq }` trả về `5`.

---

## TIỂU NHÓM 2.1B: TRUY XUẤT THEO CHỈ SỐ `index` & TRA CỨU THEO GIÁ TRỊ `x` (8 LỆNH)

---

### Lệnh 3: `\StatValAt`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatValAt{id=<tên_id>, index=<i>, round=<số>}`
- **`expl3` API:** `\faststats_get_val_at:nnn {#1: id} {#2: index} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `index` | Tùy chọn | Chỉ số nguyên 1-based ($1 \le i \le k$) | `1` |
| `round` | Tùy chọn | Số chữ số thập phân | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Lấy ra **giá trị $x_i$** tại vị trí `index` (đối với `raw`, `freq`, `rv`, `series`, hoặc trục $X$ của `bivariate`), hoặc lấy **giá trị đại diện $c_i = \frac{a_i+b_i}{2}$** của lớp thứ `index` (đối với `grouped`).
- **Chương trình Toán phổ thông VN:** Toán 11 (Điền dòng "Giá trị đại diện $c_i$" vào bảng ghép nhóm trong bài giải).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu bỏ qua `index`, mặc định trả về phần tử đầu tiên (`index=1`).
- **Edge Cases:** Nếu `index` vượt quá số phần tử $k$, `\seq_item:cn` trả về rỗng.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedUniform{id=g_val, start=10, width=10, weights={4, 12, 9}}
Giá trị đại diện của nhóm 2 là $c_2 = \StatValAt{id=g_val, index=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Giá trị đại diện của nhóm 2 là $c_2 = 25$.
- **Giải phẫu hoạt động bên dưới:**
  - Truy xuất phần tử thứ 2 trong `g__faststats_g_val_values_fp_seq` (`{15, 25, 35}`).

---

### Lệnh 4: `\StatLabelAt`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatLabelAt{id=<tên_id>, index=<i>}`
- **`expl3` API:** `\faststats_get_label_at:nn {#1: id} {#2: index}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset (`categorical`, `series`, `grouped`, `rv`) | — |
| `index` | Tùy chọn | Chỉ số nguyên 1-based | `1` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Lấy ra **nhãn văn bản** tại vị trí `index` (ví dụ `"Giỏi"`, `"2024"`, `"[10;20)"`).
- **Chương trình Toán phổ thông VN:** Toán 6–12 (In tên nhóm/khoảng hoặc mốc thời gian cụ thể vào lời giải tự luận).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Không có khóa `round` vì kết quả là chuỗi văn bản.
- **Edge Cases:** Expandable 100%; trả về rỗng nếu `index` nằm ngoài phạm vi.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastStats}
\begin{document}
\StatCreateCategorical{id=xep_loai, data={Tốt/14, Khá/18, Đạt/8}}
Nhóm đầu tiên là \textbf{\StatLabelAt{id=xep_loai, index=1}}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Nhóm đầu tiên là **Tốt**.
- **Giải phẫu hoạt động bên dưới:**
  - Gọi `\seq_item:cn { g__faststats_xep_loai_labels_seq } { 1 }`.

---

### Lệnh 5: `\StatFreqAt`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatFreqAt{id=<tên_id>, index=<i>, round=<số>}`
- **`expl3` API:** `\faststats_get_freq_at:nnn {#1: id} {#2: index} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `index` | Tùy chọn | Chỉ số nguyên 1-based | `1` |
| `round` | Tùy chọn | Số chữ số thập phân | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Lấy ra **tần số (hoặc trọng số / xác suất) $n_i$** tại nhóm thứ `index`.
- **Chương trình Toán phổ thông VN:** Toán 6–12 (Đọc tần số của một nhóm cụ thể từ bảng đã nạp).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Với `rv`, `\StatFreqAt` trả về xác suất $p_i$ tại vị trí `index`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedUniform{id=g_f, start=0, width=5, weights={3, 7, 15, 5}}
Tần số của nhóm 3 là $n_3 = \StatFreqAt{id=g_f, index=3}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tần số của nhóm 3 là $n_3 = 15$.
- **Giải phẫu hoạt động bên dưới:**
  - Đọc phần tử thứ 3 trong `g__faststats_g_f_weights_fp_seq` (`{3, 7, 15, 5}`).

---

### Lệnh 6: `\StatRelFreqAt`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatRelFreqAt{id=<tên_id>, index=<i>, round=<số>}`
- **`expl3` API:** `\faststats_get_rel_freq_at:nnn {#1: id} {#2: index} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `index` | Tùy chọn | Chỉ số nguyên 1-based | `1` |
| `round` | Tùy chọn | Số chữ số thập phân | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Lấy ra **tần số tương đối $f_i = \frac{n_i}{N}$** (dạng thập phân trong $[0, 1]$) tại nhóm thứ `index`.
- **Chương trình Toán phổ thông VN:** Toán 9 (Tính tần số tương đối của từng giá trị/nhóm từ bảng tần số).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Giá trị đã được tính sẵn trong `rel_weights_fp_seq` khi khởi tạo/rebuild cache nên truy xuất tức thì $O(1)$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateFreq{id=rf_ex, data={5/4, 6/8, 7/20, 8/8}}
Tần số tương đối của giá trị thứ 3 (điểm 7): $f_3 = \StatRelFreqAt{id=rf_ex, index=3}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tần số tương đối của giá trị thứ 3 (điểm 7): $f_3 = 0.5$.
- **Giải phẫu hoạt động bên dưới:**
  - Đọc phần tử thứ 3 trong `g__faststats_rf_ex_rel_weights_fp_seq` (`{0.1, 0.2, 0.5, 0.2}`).

---

### Lệnh 7: `\StatPercentAt`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatPercentAt{id=<tên_id>, index=<i>, round=<số>}`
- **`expl3` API:** `\faststats_get_percent_at:nnn {#1: id} {#2: index} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `index` | Tùy chọn | Chỉ số nguyên 1-based | `1` |
| `round` | Tùy chọn | Số chữ số thập phân | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Lấy ra **tỷ lệ phần trăm $100 \cdot \frac{n_i}{N}$** tại nhóm thứ `index` (chỉ trả về con số, không kèm ký tự `%` để bạn tự do chèn `\%` trong văn bản hoặc dùng vào công thức).
- **Chương trình Toán phổ thông VN:** Toán 6–9 (Tính tỷ lệ phần trăm từng loại trong biểu đồ hình quạt tròn và bảng tần số tương đối).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Nhớ thêm `\%` phía sau trong LaTeX khi hiển thị ra văn bản.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastStats}
\begin{document}
\StatCreateCategorical{id=mon, data={Toán/18, Văn/12, Anh/10}}
Học sinh thích môn Toán chiếm \StatPercentAt{id=mon, index=1}\%.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Học sinh thích môn Toán chiếm 45%.
- **Giải phẫu hoạt động bên dưới:**
  - Tính `100 * 0.45 = 45` từ `rel_weights_fp_seq[1]`.

---

### Lệnh 8: `\StatCumFreqAt`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCumFreqAt{id=<tên_id>, index=<i>, round=<số>}`
- **`expl3` API:** `\faststats_get_cum_freq_at:nnn {#1: id} {#2: index} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `index` | Tùy chọn | Chỉ số nguyên 1-based | `1` |
| `round` | Tùy chọn | Số chữ số thập phân | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Lấy ra **tần số tích lũy $C_i = n_1 + n_2 + \dots + n_i$** tại nhóm thứ `index` (hữu ích khi trình bày cột "Tần số tích lũy" trong bài toán tìm $M_e, Q_1, Q_3$ của mẫu ghép nhóm Toán 11).
- **Chương trình Toán phổ thông VN:** Toán 11 (Điền dòng/cột tần số tích lũy $cf_i$ vào bảng lời giải).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Đọc trực tiếp từ `cum_weights_fp_seq` trong $O(1)$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedUniform{id=g_cf, start=0, width=10, weights={5, 11, 16, 8}}
Tần số tích lũy đến hết nhóm 3: $C_3 = \StatCumFreqAt{id=g_cf, index=3}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tần số tích lũy đến hết nhóm 3: $C_3 = 32$.
- **Giải phẫu hoạt động bên dưới:**
  - Đọc phần tử thứ 3 trong `g__faststats_g_cf_cum_weights_fp_seq` (`{5, 16, 32, 40}`).

---

### Lệnh 9: `\StatFreqOf`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatFreqOf{id=<tên_id>, x=<giá_trị>, round=<số>}`
- **`expl3` API:** `\faststats_get_freq_of:nnn {#1: id} {#2: x} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset (`raw`, `freq`, `grouped`, `rv`) | — |
| `x` | Tùy chọn | Giá trị số cần tra cứu tần số | `0` |
| `round` | Tùy chọn | Số chữ số thập phân | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
**Tra cứu ngược tần số** của một giá trị `x` bất kỳ (nếu là `grouped`, tự động tìm lớp `[a_i; b_i)` chứa `x` và trả về tần số của lớp đó!). Nếu `x` không xuất hiện, trả về `0`.
- **Chương trình Toán phổ thông VN:** Toán 7–11 (Đếm xem trong mẫu có bao nhiêu lần xuất hiện giá trị $x$, hoặc giá trị $x$ rơi vào nhóm có tần số bao nhiêu).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Đối với `raw` hoặc `freq`, nếu có nhiều giá trị bằng `x` (như trong `raw`), engine cộng tổng tần số tất cả các phần tử bằng `x`.
- **Edge Cases:** Expandable 100%; hỗ trợ biểu thức `l3fp` cho `x` (vd `x=1/2`).

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateFreq{id=diem_so, data={6/5, 7/12, 8/15, 9/8}}
Số học sinh đạt điểm 8: \StatFreqOf{id=diem_so, x=8};
điểm 10: \StatFreqOf{id=diem_so, x=10}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Số học sinh đạt điểm 8: 15; điểm 10: 0.
- **Giải phẫu hoạt động bên dưới:**
  - Duyệt đệ quy expandable trên `values_fp_seq`, cộng dồn `weights_fp_seq` nơi `x_i == x`.

---

### Lệnh 10: `\StatCumFreqOf`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCumFreqOf{id=<tên_id>, x=<ngưỡng>, round=<số>}`
- **`expl3` API:** `\faststats_get_cum_freq_of:nnn {#1: id} {#2: x} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset (`raw`, `freq`, `grouped`, `rv`) | — |
| `x` | Tùy chọn | Ngưỡng giá trị trên $x$ | `0` |
| `round` | Tùy chọn | Số chữ số thập phân | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Đếm **tổng tần số của các quan sát có giá trị $\le x$** (đối với `grouped`, cộng tần số các lớp có $b_i \le x$, hoặc các lớp có $a_i \le x$ tùy ngưỡng). Rất tiện cho câu hỏi *"Có bao nhiêu học sinh đạt từ $x$ điểm trở xuống?"*.
- **Chương trình Toán phổ thông VN:** Toán 9–11 (Đọc tần số tích lũy tại một mốc bất kỳ).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Expandable 100%; nếu $x$ nhỏ hơn toàn bộ dữ liệu trả về `0`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateFreq{id=cum_ex, data={5/3, 6/7, 7/14, 8/10, 9/6}}
Số học sinh đạt $\le 7$ điểm: \StatCumFreqOf{id=cum_ex, x=7}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Số học sinh đạt $\le 7$ điểm: 24.
- **Giải phẫu hoạt động bên dưới:**
  - Cộng trọng số tại `5, 6, 7`: `3 + 7 + 14 = 24`.

---

## TIỂU NHÓM 2.1C: TRUY XUẤT BIÊN & MẬT ĐỘ LỚP GHÉP NHÓM (4 LỆNH)

---

### Lệnh 11: `\StatLowerAt`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatLowerAt{id=<tên_id>, index=<i>, round=<số>}`
- **`expl3` API:** `\faststats_get_lower_at:nnn {#1: id} {#2: index} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset `grouped` | — |
| `index` | Tùy chọn | Chỉ số nhóm 1-based | `1` |
| `round` | Tùy chọn | Số chữ số thập phân | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Lấy ra **đầu mút trái $a_i$** của nhóm thứ `index` trong mẫu ghép nhóm (thường dùng để điền $u_m$ vào công thức trình bày trung vị/tứ phân vị/mốt SGK Toán 11).
- **Chương trình Toán phổ thông VN:** Toán 11–12 (Trích xuất đầu mút trái $u_m$ của lớp chứa tứ phân vị/mốt).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Chỉ có nghĩa với `type = grouped` (đọc từ `lower_fp_seq`).

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedBounds{id=gb, bounds={0, 10, 25, 50}, weights={6, 14, 10}}
Đầu mút trái của nhóm 2: $a_2 = \StatLowerAt{id=gb, index=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Đầu mút trái của nhóm 2: $a_2 = 10$.
- **Giải phẫu hoạt động bên dưới:**
  - Đọc `\seq_item:cn { g__faststats_gb_lower_fp_seq } { 2 }`.

---

### Lệnh 12: `\StatUpperAt`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatUpperAt{id=<tên_id>, index=<i>, round=<số>}`
- **`expl3` API:** `\faststats_get_upper_at:nnn {#1: id} {#2: index} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset `grouped` | — |
| `index` | Tùy chọn | Chỉ số nhóm 1-based | `1` |
| `round` | Tùy chọn | Số chữ số thập phân | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Lấy ra **đầu mút phải $b_i$** của nhóm thứ `index` trong mẫu ghép nhóm.
- **Chương trình Toán phổ thông VN:** Toán 11–12 (Trích xuất đầu mút phải $u_{m+1}$ của lớp ghép nhóm).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Đọc từ `upper_fp_seq` của dataset `grouped`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedBounds{id=gb2, bounds={0, 10, 25, 50}, weights={6, 14, 10}}
Khoảng nhóm 2 là $[\StatLowerAt{id=gb2, index=2}; \StatUpperAt{id=gb2, index=2})$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Khoảng nhóm 2 là $[10; 25)$.
- **Giải phẫu hoạt động bên dưới:**
  - Đọc `\seq_item:cn { g__faststats_gb2_upper_fp_seq } { 2 }`.

---

### Lệnh 13: `\StatBinWidthAt`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatBinWidthAt{id=<tên_id>, index=<i>, round=<số>}`
- **`expl3` API:** `\faststats_get_bin_width_at:nnn {#1: id} {#2: index} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset `grouped` | — |
| `index` | Tùy chọn | Chỉ số nhóm 1-based | `1` |
| `round` | Tùy chọn | Số chữ số thập phân | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính và trả về **độ dài (độ rộng) nhóm $h_i = b_i - a_i$** tại lớp thứ `index`.
- **Chương trình Toán phổ thông VN:** Toán 11–12 (Xác định độ dài nhóm $u_{m+1} - u_m$ trong công thức $M_e, Q_r, M_o$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Expandable 100%, tính trực tiếp bằng `\fp_eval:n { upper[i] - lower[i] }`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedBounds{id=gb3, bounds={0, 10, 25, 50}, weights={6, 14, 10}}
Độ dài nhóm 2: $h_2 = \StatBinWidthAt{id=gb3, index=2}$,
nhóm 3: $h_3 = \StatBinWidthAt{id=gb3, index=3}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Độ dài nhóm 2: $h_2 = 15$, nhóm 3: $h_3 = 25$.
- **Giải phẫu hoạt động bên dưới:**
  - Tính `25 - 10 = 15` và `50 - 25 = 25` ngay tại thời điểm mở rộng.

---

### Lệnh 14: `\StatDensityAt`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatDensityAt{id=<tên_id>, index=<i>, round=<số>}`
- **`expl3` API:** `\faststats_get_density_at:nnn {#1: id} {#2: index} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset `grouped` | — |
| `index` | Tùy chọn | Chỉ số nhóm 1-based | `1` |
| `round` | Tùy chọn | Số chữ số thập phân | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **mật độ tần số $d_i = \frac{n_i}{b_i - a_i}$** của lớp thứ `index`, giúp vẽ hoặc kiểm tra chiều cao cột biểu đồ Histogram khi các nhóm có độ dài không đều.
- **Chương trình Toán phổ thông VN:** Toán 11–12 (Tính mật độ tần số khi bảng ghép nhóm có độ rộng lớp khác nhau).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Expandable 100%; nếu $b_i = a_i$ (lớp suy biến) có thể gây chia cho 0, tuy nhiên các constructor `grouped` đã chặn $a_i < b_i$ từ lúc nạp.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedBounds{id=gb4, bounds={0, 10, 30}, weights={15, 25}}
Mật độ nhóm 1: \StatDensityAt{id=gb4, index=1},
nhóm 2: \StatDensityAt{id=gb4, index=2}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Mật độ nhóm 1: 1.5, nhóm 2: 1.25.
- **Giải phẫu hoạt động bên dưới:**
  - Tính `15 / (10 - 0) = 1.5` và `25 / (30 - 10) = 1.25`.

---

## PHẦN KẾT LUẬN: BẢNG TRA CỨU NHANH (QUICK SELECTION MATRIX)

*"Khi nào dùng lệnh nào?" — Chọn đúng Getter trong 3 giây:*

| Bạn muốn lấy thông tin gì? | Khóa cần truyền | Dùng lệnh nào? |
|---|---|---|
| Tổng cỡ mẫu $N$ | `id` | `\StatN` |
| Số lượng nhóm / giá trị phân biệt $k$ | `id` | `\StatGroupCount` |
| Giá trị $x_i$ (hoặc trung điểm $c_i$) tại vị trí `index` | `id`, `index` | `\StatValAt` |
| Nhãn chữ tại vị trí `index` | `id`, `index` | `\StatLabelAt` |
| Tần số $n_i$ (hoặc xác suất $p_i$) tại vị trí `index` | `id`, `index` | `\StatFreqAt` |
| Tần số tương đối $f_i = n_i/N$ tại vị trí `index` | `id`, `index` | `\StatRelFreqAt` |
| Tỷ lệ phần trăm $100f_i$ tại vị trí `index` | `id`, `index` | `\StatPercentAt` |
| Tần số tích lũy $C_i$ tại vị trí `index` | `id`, `index` | `\StatCumFreqAt` |
| Tần số của một giá trị `x` cụ thể (tra cứu ngược) | `id`, `x` | `\StatFreqOf` |
| Tổng tần số các giá trị $\le x$ | `id`, `x` | `\StatCumFreqOf` |
| Đầu mút trái $a_i$ / phải $b_i$ của lớp `grouped` thứ `index` | `id`, `index` | `\StatLowerAt`, `\StatUpperAt` |
| Độ rộng lớp $h_i = b_i - a_i$ của lớp `grouped` | `id`, `index` | `\StatBinWidthAt` |
| Mật độ tần số $d_i = n_i / h_i$ của lớp `grouped` | `id`, `index` | `\StatDensityAt` |
