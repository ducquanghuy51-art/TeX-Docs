# SỔ TAY HƯỚNG DẪN SỬ DỤNG THỰC TẾ `fastStats.sty`
## Phân hệ: Module 2 — Nhóm 2.9: Xuất Tầng Trung gian IR (13 IR Exports — Expandable)

- **Gói LaTeX3:** `fastStats.sty` (v1.0 Production — Headless Statistical & Probability Backend)
- **Đối tượng độc giả:** Giáo viên Toán THCS/THPT, tác giả sách, kỹ sư thiết kế gói vẽ đồ thị TikZ / PGFPlots / `tkz-tab` / `fastPlots`
- **Ngày biên soạn:** `2026-11-18`
- **File mã nguồn đối chiếu:** `module2/faststats-m2-irexport.code.tex` (Dòng 250–920)
- **Phạm vi:** Đầy đủ **13 lệnh IR Export Expandable** thuộc Nhóm 2.9 *(cùng với `\StatExportSymbolicSteps` ở Nhóm 2.7 và 4 Iterators ở Nhóm 2.8 tạo thành trọn bộ 18 API Mục 2.3)*, chia làm 4 tiểu nhóm:
  - **Tiểu nhóm 2.9A:** Xuất Tọa độ & Đường cong Biểu đồ (5 lệnh)
  - **Tiểu nhóm 2.9B:** Xuất Dữ liệu Biểu đồ Chuyên biệt (4 lệnh)
  - **Tiểu nhóm 2.9C:** Xuất Cấu trúc Bảng & Ma trận (2 lệnh)
  - **Tiểu nhóm 2.9D:** Cầu nối Tích hợp Liên Module Đồ thị (2 lệnh)

---

## PHẦN MỞ ĐẦU: TỔNG QUAN TẦNG TRUNG GIAN IR (INTERMEDIATE REPRESENTATION)

`fastStats.sty` tuân thủ nguyên tắc **100% Presentation-Agnostic**: không vẽ trực tiếp bất kỳ đường nét TikZ nào mà xuất ra **chuỗi token trung gian thuần túy (`IR`)** hoàn toàn **Expandable** (`\NewExpandableDocumentCommand` + `\cs_new:Npn`, kèm biến thể setter `:...N`). Nhờ tính khả mở rộng, bạn có thể truyền thẳng kết quả vào `\addplot coordinates { \StatExportCoords{...} }` của PGFPlots hoặc vào gói vẽ đồ thị chuyên dụng của riêng bạn.

---

## TIỂU NHÓM 2.9A: XUẤT TỌA ĐỘ & ĐƯỜNG CONG BIỂU ĐỒ (5 LỆNH)

---

### Lệnh 1: `\StatExportCoords`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatExportCoords{id=<tên_id>, y=<trục_y>, x=<trục_x>, round=<số>}`
- **`expl3` API:** `\faststats_export_coords:nnnn {#1: id} {#2: y_mode} {#3: x_mode} {#4: round}` *(expandable)* và `:nnnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset (`raw`, `freq`, `grouped`, `rv`, `series`) | — |
| `y` | Tùy chọn | `freq` \| `rel_freq` \| `percent` \| `density` \| `cum_freq` | `freq` |
| `x` | Tùy chọn | `value` (giá trị/trung điểm) \| `index` (chỉ số 1..k) | `value` |
| `round` | Tùy chọn | Số chữ số thập phân | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Xuất chuỗi tọa độ dạng `(x1, y1) (x2, y2) ...` chuẩn xác để nạp thẳng vào `\addplot coordinates { ... }` của PGFPlots (vẽ biểu đồ cột, biểu đồ đoạn thẳng, biểu đồ tần số).
- **Chương trình Toán phổ thông VN:** Toán 6–11 (Biểu đồ đoạn thẳng, biểu đồ tần số / tần số tương đối).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Expandable 100%, dùng trực tiếp trong `\edef` hoặc PGFPlots `\addplot`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateFreq{id=ex_c, data={5/4, 6/8, 7/12}}
Tọa độ tần số: \texttt{\StatExportCoords{id=ex_c, y=freq}}.\\
Tọa độ phần trăm: \texttt{\StatExportCoords{id=ex_c, y=percent, round=1}}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tọa độ tần số: `(5, 4) (6, 8) (7, 12)`.
  > Tọa độ phần trăm: `(5, 16.7) (6, 33.3) (7, 50)`.
- **Giải phẫu hoạt động bên dưới:** Duyệt `1..k` và ghép cặp `(x_i, y_i)` thuần túy expandable.

---

### Lệnh 2: `\StatExportHistRects`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatExportHistRects{id=<tên_id>, y=<freq|density|rel_freq>, round=<số>}`
- **`expl3` API:** `\faststats_export_hist_rects:nnn {#1: id} {#2: y_mode} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc, `grouped`) | `y` (`freq` | `density` | `rel_freq`, mặc định `freq`) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Xuất danh sách các hình chữ nhật `{a_1, b_1, h_1}, {a_2, b_2, h_2}, ...` cho **Biểu đồ tần số ghép nhóm (Histogram)** (kể cả khi độ rộng các nhóm không đều nếu dùng `y=density`).
- **Chương trình Toán phổ thông VN:** Toán 9 & Toán 11 (Vẽ biểu đồ cột liền nhau của mẫu số liệu ghép nhóm).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Chỉ dùng cho `type = grouped`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedBounds{id=h_g, bounds={0, 10, 30}, weights={10, 30}}
Hình chữ nhật mật độ: \texttt{\StatExportHistRects{id=h_g, y=density}}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Hình chữ nhật mật độ: `{0, 10, 1}, {10, 30, 1.5}`.
- **Giải phẫu hoạt động bên dưới:** Trích `lower_fp_seq`, `upper_fp_seq` và chiều cao theo `y_mode`.

---

### Lệnh 3: `\StatExportOgiveCoords`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatExportOgiveCoords{id=<tên_id>, y=<freq|rel_freq|percent>, round=<số>}`
- **`expl3` API:** `\faststats_export_ogive_coords:nnn {#1: id} {#2: y_mode} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc, `grouped`) | `y` (`freq` | `rel_freq` | `percent`, mặc định `freq`) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Xuất chuỗi tọa độ đường gấp khúc **tần số tích lũy (Ogive)** bắt đầu từ điểm neo `(a_1, 0)` rồi qua các mốc `(b_1, F_1), (b_2, F_2), ..., (b_k, F_k)`.
- **Chương trình Toán phổ thông VN:** Toán 11 (Vẽ biểu đồ tích lũy để minh họa trực quan phép nội suy $M_e, Q_1, Q_3$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Điểm đầu luôn là `(a_1, 0)` để đường cong Ogive xuất phát đúng từ trục hoành.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedUniform{id=og, start=0, width=10, weights={4, 12, 4}}
Ogive tần số tích lũy: \texttt{\StatExportOgiveCoords{id=og, y=freq}}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Ogive tần số tích lũy: `(0, 0) (10, 4) (20, 16) (30, 20)`.
- **Giải phẫu hoạt động bên dưới:** Ghép `(a_1, 0)` với chuỗi `(b_i, cum_weights[i])`.

---

### Lệnh 4: `\StatExportFreqPolygon`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatExportFreqPolygon{id=<tên_id>, y=<freq|density|rel_freq>, anchor=<bounds|outer>, round=<số>}`
- **`expl3` API:** `\faststats_export_freq_polygon:nnnn {#1: id} {#2: y_mode} {#3: round} {#4: anchor}` *(expandable, kèm `:nnn` mặc định `anchor=bounds` và `:nnnN`)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset `grouped` | — |
| `y` | Tùy chọn | `freq` \| `density` \| `rel_freq` | `freq` |
| `anchor` | Tùy chọn | `bounds` (neo tại `(a_1, 0)` và `(b_k, 0)`) \| `outer` (neo tại trung điểm lớp ảo ngoài `(a_1 - h_1/2, 0)` và `(b_k + h_k/2, 0)`) | `bounds` |
| `round` | Tùy chọn | Số chữ số thập phân | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Xuất chuỗi tọa độ **Đa giác tần số** nối các trung điểm đỉnh $(c_i, y_i)$ của biểu đồ cột ghép nhóm và tự động khép kín xuống trục hoành ở hai đầu theo tùy chọn `anchor`.
- **Chương trình Toán phổ thông VN:** Toán 9 & Toán 11 (Vẽ đường gấp khúc tần số / đa giác tần số).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Dùng `anchor=outer` khi cần đa giác khép kín bằng đúng bước trung điểm ngoài (chuẩn vẽ đa giác tần số đều); dùng `anchor=bounds` để neo gọn vào hai biên `[a_1, b_k]`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedUniform{id=fp, start=0, width=10, weights={5, 15, 10}}
Neo bounds: \texttt{\StatExportFreqPolygon{id=fp, anchor=bounds}}.\\
Neo outer: \texttt{\StatExportFreqPolygon{id=fp, anchor=outer}}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Neo bounds: `(0, 0) (5, 5) (15, 15) (25, 10) (30, 0)`.
  > Neo outer: `(-5, 0) (5, 5) (15, 15) (25, 10) (35, 0)`.
- **Giải phẫu hoạt động bên dưới:** Tính điểm neo trái/phải theo `anchor` rồi ghép các cặp `(c_i, y_i)` ở giữa.

---

### Lệnh 5: `\StatExportStepCDF`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatExportStepCDF{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatExportStepCDF{<id>}`)*
- **`expl3` API:** `\faststats_export_step_cdf:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc, `raw`/`freq`/`rv`) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Xuất chuỗi tọa độ dạng **bậc thang (step function)** của hàm phân phối tích lũy $F(x)$ cho biến ngẫu nhiên rời rạc hoặc mẫu thực nghiệm.
- **Chương trình Toán phổ thông VN:** Toán 11–12 Chuyên đề Xác suất (Vẽ đồ thị hàm phân phối $F(x)$ bậc thang).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Xuất các cặp chuyển bậc `(x_i, F_{i-1}) (x_i, F_i)` để vẽ đúng nét đứt/liền của đồ thị bậc thang.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRV{id=rv_cdf, data={1/0.2, 2/0.5, 3/0.3}}
Tọa độ bậc thang $F(x)$: \texttt{\StatExportStepCDF{rv_cdf}}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tọa độ bậc thang $F(x)$: `(1, 0) (1, 0.2) (2, 0.2) (2, 0.7) (3, 0.7) (3, 1)`.
- **Giải phẫu hoạt động bên dưới:** Duyệt `values_fp_seq` và `cum_weights_fp_seq` để sinh các góc bậc thang.

---

## TIỂU NHÓM 2.9B: XUẤT DỮ LIỆU BIỂU ĐỒ CHUYÊN BIỆT (4 LỆNH)

---

### Lệnh 6: `\StatExportBoxSummary`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatExportBoxSummary{id=<tên_id>, mode=<tukey|minmax>, round=<số>}`
- **`expl3` API:** `\faststats_export_box_summary:nnn {#1: id} {#2: mode} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset (`raw`, `freq`, `grouped`) | — |
| `mode` | Tùy chọn | `tukey` (râu giới hạn tại điểm không ngoại lai) \| `minmax` (râu tại `min`/`max` thuần túy) | `tukey` |
| `round` | Tùy chọn | Số chữ số thập phân | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Xuất **bộ 5 số tóm tắt** `{whisker_low, Q1, Q2, Q3, whisker_high}` chuẩn bị cho vẽ **Biểu đồ hộp (Boxplot)**.
- **Chương trình Toán phổ thông VN:** Toán 10 & Toán 12 (Vẽ biểu đồ hộp và râu, biểu diễn miền phân bố 50% dữ liệu trung tâm).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Với `grouped`, luôn dùng `min` ($a_1$) và `max` ($b_k$).

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=box_d, values={1, 10, 12, 14, 16, 18, 40}}
5 số tóm tắt (tukey): \texttt{\StatExportBoxSummary{id=box_d, mode=tukey}}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `5 số tóm tắt (tukey): 10, 10, 14, 18, 18.` *(1 và 40 là ngoại lai, râu dừng tại 10 và 18).*
- **Giải phẫu hoạt động bên dưới:** Tính râu dưới/trên theo `tukey` hoặc `minmax` kết hợp `q1, q2, q3` trong `metrics_prop`.

---

### Lệnh 7: `\StatExportPieAngles`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatExportPieAngles{id=<tên_id>, start=<góc_đầu>, round=<số>}`
- **`expl3` API:** `\faststats_export_pie_angles:nnn {#1: id} {#2: start_deg} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc) | `start` (góc bắt đầu bằng độ, mặc định `90` — hướng 12 giờ) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Quy đổi toàn bộ tần số thành **danh sách cung quạt tròn** `{nhãn, góc_đầu, góc_cuối, phần_trăm}` để vẽ **Biểu đồ hình quạt tròn** trong TikZ chỉ bằng một vòng lặp `\foreach`.
- **Chương trình Toán phổ thông VN:** Toán 6–7–8 (Biểu đồ hình quạt tròn: tính số đo cung $360^\circ \cdot f_i$).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Góc quay cộng dồn liên tiếp từ `start` đảm bảo khép kín đủ $360^\circ$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastStats}
\begin{document}
\StatCreateCategorical{id=pie_d, data={Giỏi/10, Khá/20, Đạt/10}}
Cung quạt tròn: \texttt{\StatExportPieAngles{id=pie_d, start=90}}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Cung quạt tròn: `{Giỏi, 90, 180, 25}, {Khá, 180, 360, 50}, {Đạt, 360, 450, 25}`.
- **Giải phẫu hoạt động bên dưới:** Cộng dồn góc `360 * rel_weights[i]` bắt đầu từ `90`.

---

### Lệnh 8: `\StatExportScatterCoords`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatExportScatterCoords{id=<tên_id>, round=<số>}` *(hỗ trợ shorthand `\StatExportScatterCoords{<id>}`)*
- **`expl3` API:** `\faststats_export_scatter_coords:nn {#1: id} {#2: round}` *(expandable)* và `:nnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc, `bivariate`) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Xuất chuỗi tọa độ `(x1, y1) (x2, y2) ...` từ dataset `bivariate` để vẽ **Biểu đồ tán xạ (Scatter Plot)**.
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Vẽ đám mây điểm $(x_i, y_i)$ minh họa tương quan tuyến tính).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Chỉ dùng cho `type = bivariate`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBivariate{id=sc, data={(1;2.5), (2;4.1), (3;5.8)}}
Tọa độ scatter: \texttt{\StatExportScatterCoords{id=sc, round=1}}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Tọa độ scatter: (1, 2.5) (2, 4.1) (3, 5.8).`
- **Giải phẫu hoạt động bên dưới:** Ghép `values_fp_seq` và `y_values_fp_seq` thành chuỗi tọa độ PGFPlots.

---

### Lệnh 9: `\StatExportRegressionSegment`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatExportRegressionSegment{id=<tên_id>, xmin=<x1>, xmax=<x2>, round=<số>}`
- **`expl3` API:** `\faststats_export_regression_segment:nnnn {#1: id} {#2: xmin} {#3: xmax} {#4: round}` *(expandable)* và `:nnnnN` *(protected)*
- **Bảng từ điển khóa:** `id` (bắt buộc, `bivariate`) | `xmin` (mặc định $\min X$) | `xmax` (mặc định $\max X$) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Xuất đúng 2 điểm đầu mút `(xmin, \hat{y}(xmin)) (xmax, \hat{y}(xmax))` để vẽ **đường thẳng hồi quy tuyến tính** chồng lên biểu đồ tán xạ.
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Vẽ đường thẳng hồi quy thực nghiệm đi qua đám mây điểm).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Nếu bỏ trống `xmin`, `xmax`, tự động lấy `min(X)` và `max(X)` của mẫu.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateBivariate{id=rs, data={(1;3), (2;5), (3;7)}}
Đoạn thẳng hồi quy: \texttt{\StatExportRegressionSegment{id=rs, xmin=0, xmax=4}}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Đoạn thẳng hồi quy: (0, 1) (4, 9).`
- **Giải phẫu hoạt động bên dưới:** Tính $\hat{y}(0) = 1$ và $\hat{y}(4) = 9$ từ `reg_slope` và `reg_intercept`.

---

## TIỂU NHÓM 2.9C: XUẤT CẤU TRÚC BẢNG & MA TRẬN (2 LỆNH)

---

### Lệnh 10: `\StatExportDelimited`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatExportDelimited{id=<tên_id>, col_sep=<phân_cách_cột>, row_sep=<phân_cách_hàng>, fields={<f1, f2, ...>}, round=<số>}`
- **`expl3` API:** `\faststats_export_delimited:nnnnn {#1: id} {#2: col_sep} {#3: row_sep} {#4: fields} {#5: round}` *(expandable)* và `:nnnnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `col_sep` | Tùy chọn | Chuỗi phân cách giữa các cột (vd `, `, ` & `) | `, ` |
| `row_sep` | Tùy chọn | Chuỗi phân cách giữa các hàng (vd `; `, ` \\ `) | `; ` |
| `fields` | Tùy chọn | `clist` các trường: `index`, `label`, `value`, `weight`, `rel_freq`, `percent`, `cum_freq`, `lower`, `upper` | `label, value, weight` |
| `round` | Tùy chọn | Số chữ số thập phân | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Xuất toàn bộ bảng số liệu thành chuỗi CSV/TSV hoặc hàng bảng LaTeX tùy biến chỉ trong một lần gọi expandable.
- **Chương trình Toán phổ thông VN:** Xuất dữ liệu sang file ngoài hoặc tạo bảng tổng hợp nhanh.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Nếu `col_sep` hoặc `row_sep` chứa dấu `,` hoặc khoảng trắng, nhớ bọc trong `{...}` (ví dụ `col_sep={ & }`).

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateFreq{id=del, data={5/2, 6/5}}
CSV: \texttt{\StatExportDelimited{id=del, fields={value, weight, percent}, col_sep={,}, row_sep={ | }}}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `CSV: 5,2,28.57142857142857 | 6,5,71.42857142857143.`
- **Giải phẫu hoạt động bên dưới:** Lặp expandable `1..k` và ghép giá trị từng trường theo `fields`.

---

### Lệnh 11: `\StatExportContingencyMatrix`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatExportContingencyMatrix{id=<tên_id>, include_margins=<true|false>, round=<số>}`
- **`expl3` API:** `\faststats_export_contingency_matrix:nnn {#1: id} {#2: include_margins} {#3: round}` (kèm `:nnnN`) và wrapper 2 đối số `\faststats_export_contingency_matrix:nn {#1: id} {#2: include_margins}` (kèm `:nnN`, mặc định `round={}`).
- **Bảng từ điển khóa:** `id` (bắt buộc, `contingency`) | `include_margins` (`true` | `false`, mặc định `false`) | `round` (tùy chọn).

#### 2. Mục đích & Bối cảnh Ứng dụng
Xuất ma trận số liệu của bảng chéo `contingency` theo từng hàng cách nhau bởi `;` (có thể kèm cột tổng hàng và hàng tổng cột nếu đặt `include_margins=true`).
- **Chương trình Toán phổ thông VN:** Toán 12 (Xuất nhanh ma trận bảng $2 \times 2$ kèm tổng biên để kiểm tra hoặc dựng lại bảng).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Chỉ dùng cho `type = contingency`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateContingency{id=cm, rows={A, B}, cols={X, Y}, data={10, 20; 30, 40}}
Có tổng biên: \texttt{\StatExportContingencyMatrix{id=cm, include_margins=true}}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Có tổng biên: 10, 20, 30; 30, 40, 70; 40, 60, 100.`
- **Giải phẫu hoạt động bên dưới:** Đọc `matrix_fp_seq` và cộng thêm `row_total_i`, `col_total_j`, `n` khi `include_margins=true`.

---

## TIỂU NHÓM 2.9D: CẦU NỐI TÍCH HỢP LIÊN MODULE ĐỒ THỊ (2 LỆNH)

---

### Lệnh 12: `\StatExportTickSpecs`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatExportTickSpecs{id=<tên_id>, mode=<chế_độ>, round=<số>}`
- **`expl3` API:** `\faststats_export_tick_specs:nnn {#1: id} {#2: mode} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `mode` | Tùy chọn | `edges` (các mốc biên $b_0..b_k$) \| `midpoints` ($c_1..c_k$) \| `labels` (nhãn `1/lbl1, ...`) | Tự chọn theo kiểu dataset |
| `round` | Tùy chọn | Số chữ số thập phân | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
Sinh tự động danh sách **vị trí vạch chia trục hoành (`xtick`)** và **nhãn trục (`xticklabels`)** phù hợp cho từng loại biểu đồ trên PGFPlots/TikZ.
- **Chương trình Toán phổ thông VN:** Tự động căn vạch chia trục cho biểu đồ ghép nhóm (`edges` = `0, 10, 20, 30`) hoặc biểu đồ cột phân loại (`labels`).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Nếu bỏ trống `mode`, engine tự động chọn `edges` cho `grouped`, `labels` cho `categorical`/`series`, và `values` cho `raw`/`freq`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedUniform{id=tk, start=0, width=10, weights={4, 8, 6}}
Vạch chia trục biên: \texttt{\StatExportTickSpecs{id=tk, mode=edges}}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:** `Vạch chia trục biên: 0, 10, 20, 30.`
- **Giải phẫu hoạt động bên dưới:** Trích `lower[1]` cùng toàn bộ `upper_fp_seq` cho chế độ `edges`.

---

### Lệnh 13: `\StatExportForPlotEngine`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatExportForPlotEngine{id=<tên_id>, kind=<loại_biểu_đồ>, round=<số>}`
- **`expl3` API:** `\faststats_export_for_plot_engine:nnn {#1: id} {#2: kind} {#3: round}` *(expandable)* và `:nnnN` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `kind` | Tùy chọn | `histogram` \| `ogive` \| `polygon` \| `boxplot` \| `pie` \| `scatter` | `histogram` |
| `round` | Tùy chọn | Số chữ số thập phân | Theo meta |

#### 2. Mục đích & Bối cảnh Ứng dụng
**Cổng đóng gói một chạm (One-shot Plot Bundle):** gom toàn bộ tọa độ, vạch chia trục, nhãn, hoặc 5 số tóm tắt vào một chuỗi `key=value` duy nhất để truyền thẳng cho gói vẽ đồ thị frontend (`fastPlots` hoặc macro TikZ tùy chỉnh).
- **Chương trình Toán phổ thông VN:** Tích hợp liền mạch giữa khâu tính toán số liệu và khâu vẽ hình tự động trong sách giáo khoa/đề thi.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Expandable 100%, đóng gói mọi giá trị trong cặp ngoặc `{...}` an toàn cho bộ phân tích `l3keys` ở phía frontend.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedUniform{id=pe, start=0, width=10, weights={5, 10, 5}}
Gói tham số đồ thị: \texttt{\StatExportForPlotEngine{id=pe, kind=histogram}}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Gói tham số đồ thị: `rects={{0, 10, 5}, {10, 20, 10}, {20, 30, 5}}, ticks={0, 10, 20, 30}, ymax={10}`.
- **Giải phẫu hoạt động bên dưới:** Gọi kết hợp `\StatExportHistRects`, `\StatExportTickSpecs`, `\StatMaxFreq` rồi đóng gói thành chuỗi `key=value` chuẩn hóa.

---

## PHẦN KẾT LUẬN: BẢNG TRA CỨU NHANH (QUICK SELECTION MATRIX)

*"Khi nào dùng lệnh xuất IR nào?" — Chọn đúng định dạng đầu ra trong 3 giây:*

| Biểu đồ / Định dạng bạn cần xuất | Đầu ra IR | Dùng lệnh nào? |
|---|---|---|
| Biểu đồ cột / đoạn thẳng rời rạc | `(x, y) ...` | `\StatExportCoords` |
| Biểu đồ Histogram ghép nhóm | `{a, b, h}, ...` | `\StatExportHistRects` |
| Đường cong tích lũy Ogive | `(a1, 0) (b1, F1) ...` | `\StatExportOgiveCoords` |
| Đa giác tần số khép kín 2 đầu | `(x0, 0) (c1, y1) ...` | `\StatExportFreqPolygon` |
| Đồ thị bậc thang hàm phân phối $F(x)$ | `(x1, 0) (x1, F1) ...` | `\StatExportStepCDF` |
| Biểu đồ hộp (Boxplot 5 số) | `wl, q1, q2, q3, wh` | `\StatExportBoxSummary` |
| Biểu đồ hình quạt tròn (Pie Chart) | `{lbl, a1, a2, %}, ...` | `\StatExportPieAngles` |
| Biểu đồ tán xạ & Đường hồi quy | `(x, y) ...` / `(xmin,y1) (xmax,y2)` | `\StatExportScatterCoords`, `\StatExportRegressionSegment` |
| Bảng CSV / LaTeX / Ma trận bảng chéo | Chuỗi phân cách tùy biến | `\StatExportDelimited`, `\StatExportContingencyMatrix` |
| Vạch chia trục hoặc Gói `key=value` trọn bộ cho Frontend vẽ hình | `ticks` / `key=val` bundle | `\StatExportTickSpecs`, `\StatExportForPlotEngine` |
