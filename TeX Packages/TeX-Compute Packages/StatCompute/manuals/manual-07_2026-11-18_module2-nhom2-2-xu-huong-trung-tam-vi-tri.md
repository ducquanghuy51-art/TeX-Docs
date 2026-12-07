# SỔ TAY HƯỚNG DẪN SỬ DỤNG THỰC TẾ `fastStats.sty`
## Phân hệ: Module 2 — Nhóm 2.2: Thước đo Xu hướng Trung tâm & Vị trí (12 Getters)

- **Gói LaTeX3:** `fastStats.sty` (v1.0 Production — Headless Statistical & Probability Backend)
- **Đối tượng độc giả:** Giáo viên Toán THCS/THPT, tác giả sách, người soạn đề thi Chương trình GDPT 2018 (Lớp 7–12)
- **Ngày biên soạn:** `2026-11-18`
- **File mã nguồn đối chiếu:** `module2/faststats-m2-getters.code.tex` (Mục B & Dòng 616)
- **Phạm vi:** Đầy đủ **12 lệnh Getter Expandable** thuộc Nhóm 2.2, chia làm 3 tiểu nhóm:
  - **Tiểu nhóm 2.2A:** Các loại Số trung bình (4 lệnh: `\StatMean`, `\StatGeoMean`, `\StatHarmonicMean`, `\StatTrimmedMean`)
  - **Tiểu nhóm 2.2B:** Trung vị, Mốt & Lớp chứa Mốt (4 lệnh: `\StatMedian`, `\StatMode`, `\StatModalClass`, `\StatMaxFreq`)
  - **Tiểu nhóm 2.2C:** Tứ phân vị, Thập phân vị, Bách phân vị & Truy xuất Thô (4 lệnh: `\StatQuartile`, `\StatPercentile`, `\StatDecile`, `\StatGetRaw`)

---

## PHẦN MỞ ĐẦU: TỔNG QUAN & QUY ƯỚC TOÁN HỌC SGK TOÁN 10–11

Các thước đo xu thế trung tâm và vị trí trong **Module 2 — Nhóm 2.2** được tính sẵn ngay khi khởi tạo dữ liệu (vào `metrics_prop`) và truy xuất tức thì bằng các lệnh **100% Expandable**.

### 3 Quy ước toán học cốt lõi của Nhóm 2.2
1. **Tứ phân vị mẫu rời rạc (`quantile_method = legacy` mặc định):** Tuân thủ tuyệt đối SGK Toán 10 Việt Nam (KNTT, CTST, Cánh diều):
   - $Q_2$ là trung vị của cả mẫu.
   - $Q_1$ là trung vị của nửa dưới (không bao gồm $Q_2$ nếu $n$ lẻ); $Q_3$ là trung vị của nửa trên.
   - Bạn có thể đổi sang `inclusive` hoặc `exclusive` (chuẩn Excel/R) qua `\StatSetMeta{id=..., quantile_method=...}`.
2. **Trung vị, Tứ phân vị & Mốt mẫu ghép nhóm (`type = grouped`):** Tự động áp dụng công thức nội suy tuyến tính chuẩn SGK Toán 11:
   $$Q_r = u_m + \frac{\frac{rN}{4} - C}{n_m}(u_{m+1} - u_m), \qquad M_o = u_m + \frac{n_m - n_{m-1}}{(n_m - n_{m-1}) + (n_m - n_{m+1})}(u_{m+1} - u_m).$$
3. **Bảo vệ miền xác định (`NaN`):** Các thước đo có điều kiện miền chặt chẽ (`GeoMean`, `HarmonicMean` yêu cầu $x_i > 0$; `TrimmedMean` yêu cầu $\alpha \in [0, 0.5)$ và còn lại ít nhất 1 phần tử) sẽ trả về `NaN` ở tầng expandable nếu vi phạm miền.

---

## TIỂU NHÓM 2.2A: CÁC LOẠI SỐ TRUNG BÌNH (4 LỆNH)

---

### Lệnh 1: `\StatMean`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatMean{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatMean{<id>}`)*
- **`expl3` API:** `\faststats_get_mean:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset (`raw`, `freq`, `grouped`, `rv`, `series`) | — |
| `round` | Tùy chọn | Số nguyên $\ge 0$ | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Trả về **số trung bình cộng $\bar{x} = \frac{1}{N}\sum n_i x_i$** (hoặc $\sum n_i c_i / N$ đối với mẫu ghép nhóm).
- **Chương trình Toán phổ thông VN:** Toán 7, 10, 11, 12 (Số trung bình cộng của mẫu số liệu rời rạc và ghép nhóm).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Expandable 100%, dùng trực tiếp trong `\fp_eval:n`. Với `grouped`, dùng giá trị đại diện $c_i = (a_i+b_i)/2$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateFreq{id=diem, data={6/3, 7/10, 8/17, 9/8, 10/2}}
Điểm trung bình của lớp: $\bar{x} = \StatMean{id=diem, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Điểm trung bình của lớp: $\bar{x} = 7.9$.
- **Giải phẫu hoạt động bên dưới:**
  - Đọc khóa `mean` từ `g__faststats_diem_metrics_prop` (`316 / 40 = 7.9`).

---

### Lệnh 2: `\StatGeoMean`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatGeoMean{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatGeoMean{<id>}`)*
- **`expl3` API:** `\faststats_get_geo_mean:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset dương ($x_i > 0$) | — |
| `round` | Tùy chọn | Số nguyên $\ge 0$ | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **trung bình nhân** $G = \left(\prod x_i^{n_i}\right)^{1/N} = \exp\left(\frac{1}{N}\sum n_i \ln x_i\right)$ dùng cho tốc độ tăng trưởng, tỷ lệ lãi suất hoặc hệ số nhân liên tiếp.
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Bài toán thực tế lãi kép, tốc độ tăng trưởng trung bình các giai đoạn).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Tính qua logarit tự nhiên để tránh tràn số khi $N$ lớn.
- **Edge Cases:** Nếu có bất kỳ giá trị $x_i \le 0$, giá trị trong `metrics_prop` là `NaN`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=he_so_tang, values={1.08, 1.12, 1.10, 1.15}}
Hệ số tăng trưởng bình quân (TB nhân): $G \approx \StatGeoMean{id=he_so_tang, round=4}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Hệ số tăng trưởng bình quân (TB nhân): $G \approx 1.1122$.
- **Giải phẫu hoạt động bên dưới:**
  - Tính $\exp(\frac{1}{4}\sum \ln x_i) = 1.11219...$ và lưu vào `metrics_prop[geo_mean]`.

---

### Lệnh 3: `\StatHarmonicMean`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatHarmonicMean{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatHarmonicMean{<id>}`)*
- **`expl3` API:** `\faststats_get_harmonic_mean:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset dương ($x_i > 0$) | — |
| `round` | Tùy chọn | Số nguyên $\ge 0$ | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **trung bình điều hòa** $H = \frac{N}{\sum (n_i / x_i)}$, chuyên dùng cho các bài toán tính **vận tốc trung bình** trên các quãng đường bằng nhau hoặc năng suất làm việc.
- **Chương trình Toán phổ thông VN:** Toán 8–10 (Bài toán vận tốc trung bình đi trên hai nửa quãng đường, bất đẳng thức $H \le G \le \bar{x}$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Yêu cầu mọi $x_i > 0$; nếu có $x_i \le 0$, trả về `NaN`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=van_toc, values={40, 60}}
Vận tốc TB trên 2 nửa quãng đường: $H = \StatHarmonicMean{van_toc}$ km/h
(nhỏ hơn TB cộng $\bar{x} = \StatMean{van_toc}$ km/h).
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Vận tốc TB trên 2 nửa quãng đường: $H = 48$ km/h (nhỏ hơn TB cộng $\bar{x} = 50$ km/h).
- **Giải phẫu hoạt động bên dưới:**
  - Tính $2 / (1/40 + 1/60) = 48$ và lưu trong `metrics_prop[harmonic_mean]`.

---

### Lệnh 4: `\StatTrimmedMean`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatTrimmedMean{id=<tên_id>, alpha=<tỷ_lệ>, round=<số>}`
- **`expl3` API:** `\faststats_get_trimmed_mean:nnn {#1: id} {#2: alpha} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset (`raw`, `freq`) | — |
| `alpha` | Tùy chọn | Tỷ lệ cắt bỏ ở mỗi đầu ($0 \le \alpha < 0.5$) | `0` |
| `round` | Tùy chọn | Số nguyên $\ge 0$ | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **số trung bình cắt tỉa** (bỏ $\lfloor \alpha n \rfloor$ phần tử nhỏ nhất và lớn nhất) mà không cần tạo dataset trung gian mới như `\StatTrimPercent`.
- **Chương trình Toán phổ thông VN:** Toán 10 (Tính điểm trung bình bỏ điểm cao nhất và thấp nhất).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Bản expandable trả về `NaN` nếu $\alpha < 0$, $\alpha \ge 0.5$, hoặc mẫu bị cắt hết; bản `:nnnN` phát thêm lỗi `invalid-domain` / `insufficient-points`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=cham_diem, values={5.5, 8.0, 8.5, 8.5, 9.0, 9.5, 10.0}}
TB thường: \StatMean{id=cham_diem, round=2};
TB cắt 15\% mỗi đầu: \StatTrimmedMean{id=cham_diem, alpha=0.15, round=2}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > TB thường: 8.43; TB cắt 15% mỗi đầu: 8.7.
- **Giải phẫu hoạt động bên dưới:**
  - Tính $\lfloor 0.15 \times 7 \rfloor = 1$, cộng các phần tử từ chỉ số 2 đến 6 (`{8.0, 8.5, 8.5, 9.0, 9.5}`) chia cho `5` $\to$ `8.7`.

---

## TIỂU NHÓM 2.2B: TRUNG VỊ, MỐT & LỚP CHỨA MỐT (4 LỆNH)

---

### Lệnh 5: `\StatMedian`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatMedian{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatMedian{<id>}`)*
- **`expl3` API:** `\faststats_get_median:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `round` | Tùy chọn | Số nguyên $\ge 0$ | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Trả về **Trung vị $M_e$** (bằng $Q_2$):
- Với `raw`/`freq`: phần tử đứng giữa (nếu $n$ lẻ) hoặc trung bình cộng hai phần tử giữa (nếu $n$ chẵn).
- Với `grouped`: nội suy tuyến tính chuẩn SGK Toán 11 trên nhóm đầu tiên có $C_m \ge N/2$.
- **Chương trình Toán phổ thông VN:** Toán 10 & Toán 11 (Trung vị mẫu không ghép nhóm và ghép nhóm).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Luôn khớp 100% với `\StatQuartile{id=..., r=2}`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=med_ex, values={3, 5, 7, 8, 12, 100}}
Trung bình bị kéo lệch: $\bar{x} = \StatMean{id=med_ex, round=2}$;
Trung vị ổn định: $M_e = \StatMedian{med_ex}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Trung bình bị kéo lệch: $\bar{x} = 22.5$; Trung vị ổn định: $M_e = 7.5$.
- **Giải phẫu hoạt động bên dưới:**
  - Đọc `metrics_prop[median] = (7+8)/2 = 7.5`.

---

### Lệnh 6: `\StatMode`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatMode{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatMode{<id>}`)*
- **`expl3` API:** `\faststats_get_mode:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `round` | Tùy chọn | Số nguyên $\ge 0$ | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Trả về **Mốt $M_o$**:
- Với `raw`/`freq`/`categorical`: giá trị (hoặc danh sách `clist` các giá trị) có tần số lớn nhất.
- Với `grouped`: áp dụng công thức nội suy mốt SGK Toán 11 tại lớp có tần số lớn nhất.
- **Chương trình Toán phổ thông VN:** Toán 7, 10, 11 (Tìm Mốt của mẫu rời rạc và Mốt của mẫu ghép nhóm).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu mẫu rời rạc có **nhiều mốt** cùng đạt tần số cực đại, `\StatMode` trả về danh sách cách nhau bởi dấu phẩy (ví dụ `7, 9`).
- **Edge Cases:** Với `categorical`, trả về chuỗi nhãn không qua làm tròn số học.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedUniform{id=g_mo, start=0, width=5, weights={4, 12, 18, 10, 6}}
Lớp chứa mốt: \StatModalClass{g_mo},
Mốt ước lượng: $M_o = \StatMode{id=g_mo, round=2}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Lớp chứa mốt: $[10; 15)$, Mốt ước lượng: $M_o = 12.14$.
- **Giải phẫu hoạt động bên dưới:**
  - Tính $10 + \frac{18-12}{(18-12)+(18-10)} \times 5 = 10 + \frac{30}{14} = 12.1428...$.

---

### Lệnh 7: `\StatModalClass`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatModalClass{id=<tên_id>}` *(hỗ trợ shorthand `\StatModalClass{<id>}`)*
- **`expl3` API:** `\faststats_get_modal_class:n {#1: id}` *(expandable)* và `:nN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset `grouped` | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Trả về chuỗi khoảng `[a_m; b_m)` (hoặc `[a_m; b_m]` nếu là lớp cuối) của **nhóm chứa mốt** trong mẫu ghép nhóm.
- **Chương trình Toán phổ thông VN:** Toán 11 (Bước 1 khi giải bài toán tìm mốt: *"Nhóm chứa mốt là..."*).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Chỉ có nghĩa với `type = grouped`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedUniform{id=mc, start=10, width=5, weights={2, 9, 4}}
Nhóm có tần số lớn nhất là \StatModalClass{mc} với tần số \StatMaxFreq{mc}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Nhóm có tần số lớn nhất là $[15; 20)$ với tần số 9.
- **Giải phẫu hoạt động bên dưới:**
  - Đọc `metrics_prop[modal_class]` đã tạo sẵn khi tính cache.

---

### Lệnh 8: `\StatMaxFreq`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatMaxFreq{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatMaxFreq{<id>}`)*
- **`expl3` API:** `\faststats_get_max_freq:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `round` | Tùy chọn | Số nguyên $\ge 0$ | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Trả về **tần số lớn nhất $\max n_i$** xuất hiện trong mẫu (giúp xác định nhanh giá trị cực đại của cột trục tung khi vẽ biểu đồ hoặc kiểm tra nhóm chứa mốt).
- **Chương trình Toán phổ thông VN:** Toán 7–11 (Xác định tần số lớn nhất của bảng tần số).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Với `rv`, trả về xác suất lớn nhất $\max p_i$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateFreq{id=mf, data={5/4, 6/11, 7/18, 8/7}}
Tần số cao nhất là \StatMaxFreq{mf} (tại điểm \StatMode{mf}).
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tần số cao nhất là 18 (tại điểm 7).
- **Giải phẫu hoạt động bên dưới:**
  - Đọc `metrics_prop[max_freq] = 18`.

---

## TIỂU NHÓM 2.2C: PHÂN VỊ & TRUY XUẤT THÔ (4 LỆNH)

---

### Lệnh 9: `\StatQuartile`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatQuartile{id=<tên_id>, r=<1|2|3>, round=<số>}`
- **`expl3` API:** `\faststats_get_quartile:nnn {#1: id} {#2: r} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `r` | Tùy chọn | Bậc tứ phân vị `1`, `2`, hoặc `3` | `2` |
| `round` | Tùy chọn | Số nguyên $\ge 0$ | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Trả về **Tứ phân vị $Q_1$, $Q_2$, hoặc $Q_3$** cho cả mẫu rời rạc (theo `quantile_method` mặc định `legacy` chuẩn SGK Toán 10) lẫn mẫu ghép nhóm (nội suy tuyến tính chuẩn SGK Toán 11).
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Tìm tứ phân vị $Q_1, Q_2, Q_3$ và khoảng tứ phân vị $\Delta_Q$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu truyền `r` ngoài `{1, 2, 3}` (hoặc `0`, `4`), hàm expandable trả về `NaN`.
- **Edge Cases:** Nhớ có thể đổi `quantile_method=inclusive|exclusive` bằng `\StatSetMeta` khi cần đối chiếu chuẩn Excel.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=q_ex, values={2, 5, 7, 9, 11, 14, 18}}
$Q_1 = \StatQuartile{id=q_ex, r=1}$,
$Q_2 = \StatQuartile{id=q_ex, r=2}$,
$Q_3 = \StatQuartile{id=q_ex, r=3}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > $Q_1 = 5$, $Q_2 = 9$, $Q_3 = 14$.
- **Giải phẫu hoạt động bên dưới:**
  - Đọc trực tiếp `q1`, `q2`, `q3` từ `metrics_prop` (nửa dưới `{2,5,7}` $\to 5$; giữa `9`; nửa trên `{11,14,18}` $\to 14$).

---

### Lệnh 10: `\StatPercentile`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatPercentile{id=<tên_id>, p=<0..100>, round=<số>}`
- **`expl3` API:** `\faststats_get_percentile:nnn {#1: id} {#2: p} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `p` | Tùy chọn | Phân vị phần trăm $p \in [0, 100]$ | `50` |
| `round` | Tùy chọn | Số nguyên $\ge 0$ | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **Bách phân vị thứ $p$** ($P_{10}, P_{25}=Q_1, P_{50}=M_e, P_{75}=Q_3, P_{90}, P_{95}\dots$) bằng nội suy tuyến tính trên mẫu rời rạc hoặc mẫu ghép nhóm.
- **Chương trình Toán phổ thông VN:** Toán 11–12 Mở rộng / Đánh giá ngưỡng phân loại học sinh (ví dụ *"Tìm mức điểm để chọn top 10% thí sinh cao nhất"* $\to P_{90}$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Nếu $p < 0$ hoặc $p > 100$, hàm trả về `NaN`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedUniform{id=p_g, start=0, width=10, weights={10, 20, 40, 20, 10}}
Ngưỡng 90\% ($P_{90}$): \StatPercentile{id=p_g, p=90}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Ngưỡng 90% ($P_{90}$): 40.
- **Giải phẫu hoạt động bên dưới:**
  - Vị trí $0.90 \times 100 = 90$ khớp đúng biên trên của nhóm 4 (`[30;40)`).

---

### Lệnh 11: `\StatDecile`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatDecile{id=<tên_id>, d=<1..9>, round=<số>}`
- **`expl3` API:** `\faststats_get_decile:nnn {#1: id} {#2: d} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `d` | Tùy chọn | Bậc thập phân vị nguyên $d \in \{1, \dots, 9\}$ | `5` |
| `round` | Tùy chọn | Số nguyên $\ge 0$ | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính **Thập phân vị thứ $d$** ($D_d = P_{10d}$, chia mẫu thành 10 phần bằng nhau).
- **Chương trình Toán phổ thông VN:** Toán 11–12 (Chia nhóm thu nhập/năng suất theo 10 phần bằng nhau).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Gọi nội bộ `\faststats_get_percentile:nnn {#1} { 10 * #2 } {#3}`.
- **Edge Cases:** Nếu $d \notin [1, 9]$ sẽ trả về `NaN`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRawRange{id=dec, a=1, b=10, step=1}
$D_1 = \StatDecile{id=dec, d=1}$, $D_5 = \StatDecile{id=dec, d=5}$, $D_9 = \StatDecile{id=dec, d=9}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > $D_1 = 1.9$, $D_5 = 5.5$, $D_9 = 9.1$.
- **Giải phẫu hoạt động bên dưới:**
  - Quy đổi `d=1` $\to$ `p=10`, `d=5` $\to$ `p=50`, `d=9` $\to$ `p=90`.

---

### Lệnh 12: `\StatGetRaw`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatGetRaw{id=<tên_id>, key=<tên_chỉ_số>}`
- **`expl3` API:** `\faststats_get_raw:nn {#1: id} {#2: metric_key}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `key` | Bắt buộc | Tên khóa trong `metrics_prop` (`mean`, `median`, `q1`, `var_sample`...) | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Truy xuất **giá trị thô đầy đủ độ chính xác `l3fp` (16 chữ số)** trực tiếp từ `metrics_prop`, **bỏ qua hoàn toàn thiết lập `round`** của dataset hay toàn cục. Rất quan trọng khi bạn cần truyền giá trị trung gian vào một phép tính `\fp_eval:n` khác mà không bị sai số làm tròn tích lũy!
- **Chương trình Toán phổ thông VN:** Dùng kết quả trung bình/phương sai chính xác tuyệt đối ở bước 1 để tính bước 2 trong lời giải nhiều bước.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Nếu `key` không tồn tại trong `metrics_prop`, trả về chuỗi rỗng.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=raw_m, values={1, 2, 4}}
\StatSetMeta{id=raw_m, round=1}
Hiển thị làm tròn: \StatMean{raw_m};
Giá trị thô nguyên bản: \StatGetRaw{id=raw_m, key=mean}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Hiển thị làm tròn: 2.3; Giá trị thô nguyên bản: 2.333333333333333.
- **Giải phẫu hoạt động bên dưới:**
  - Gọi trực tiếp `\prop_item:cn { g__faststats_raw_m_metrics_prop } { mean }` không qua `\__faststats_format_fp:nnn`.

---

## PHẦN KẾT LUẬN: BẢNG TRA CỨU NHANH (QUICK SELECTION MATRIX)

*"Khi nào dùng lệnh nào?" — Chọn đúng thước đo trong 3 giây:*

| Chỉ số cần tìm | Điều kiện / Ghi chú | Dùng lệnh nào? |
|---|---|---|
| Số trung bình cộng $\bar{x}$ | Mọi mẫu số 1D & `grouped` | `\StatMean` |
| Trung bình nhân $G$ (tăng trưởng, lãi suất) | Mọi $x_i > 0$ | `\StatGeoMean` |
| Trung bình điều hòa $H$ (vận tốc, năng suất) | Mọi $x_i > 0$ | `\StatHarmonicMean` |
| Trung bình cắt tỉa bỏ $\alpha$ mỗi đầu | $0 \le \alpha < 0.5$ | `\StatTrimmedMean` |
| Trung vị $M_e$ | Rời rạc hoặc nội suy `grouped` | `\StatMedian` |
| Mốt $M_o$, Lớp chứa mốt, Tần số cực đại | — | `\StatMode`, `\StatModalClass`, `\StatMaxFreq` |
| Tứ phân vị $Q_1, Q_2, Q_3$ | Theo `quantile_method` (`legacy`) | `\StatQuartile` |
| Bách phân vị $P_p$ ($0..100$) / Thập phân vị $D_d$ ($1..9$) | — | `\StatPercentile`, `\StatDecile` |
| Giá trị thô 16 chữ số bỏ qua `round` | Dùng để tính tiếp bằng `\fp_eval:n` | `\StatGetRaw` |
