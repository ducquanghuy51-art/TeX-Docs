# SỔ TAY HƯỚNG DẪN SỬ DỤNG THỰC TẾ `fastStats.sty`
## Phân hệ: Module 1 — Nhóm 5: Vòng đời, Siêu dữ liệu, Kiểm định & Sổ đăng ký (Lifecycle, Metadata & Registry API)

- **Gói LaTeX3:** `fastStats.sty` (v1.0 Production — Headless Statistical & Probability Backend)
- **Đối tượng độc giả:** Giáo viên Toán THCS/THPT, tác giả sách/ngân hàng đề thi động, kỹ sư phát triển macro LaTeX3
- **Ngày biên soạn:** `2026-11-18`
- **File mã nguồn đối chiếu:** `module1/faststats-m1-lifecycle.code.tex`
- **Phạm vi:** Đầy đủ **100% lệnh quản trị hệ thống** (bao gồm `\StatInitEmpty`, các biến thể expandable `TF`/`T`/`F`, và alias `\StatConfig`), chia theo cấu trúc mã nguồn:
  - **Khởi tạo rỗng nền tảng:** `\StatInitEmpty`
  - **Phân nhóm 5A:** Quản lý Siêu dữ liệu & Cấu hình Tính toán (6 lệnh + 1 alias)
  - **Phân nhóm 5B:** Quản lý Vòng đời & Sổ đăng ký Dataset (6 lệnh)
  - **Phân nhóm 5C:** Truy vấn Trạng thái & Điều hướng Luồng *Expandable* (5 lệnh)
  - **Phân nhóm 5D:** Kiểm định Toàn vẹn & Ngữ nghĩa Toán học (4 lệnh)
  - **Phân nhóm 5E:** Gỡ lỗi, Kiểm thử Đơn vị & Xuất Ảnh chụp Trạng thái (2 lệnh)

---

## PHẦN MỞ ĐẦU: TỔNG QUAN & KIẾN TRÚC METADATA / REGISTRY

Khi biên soạn một ngân hàng đề thi gồm hàng chục câu hỏi thống kê trong cùng một tài liệu LaTeX, bạn cần kiểm soát cách làm tròn (`round`), phương pháp tính tứ phân vị (`quantile_method`), dọn dẹp bộ nhớ giữa các câu hỏi (`\StatDelete`, `\StatResetAll`), hoặc viết macro tự động rẽ nhánh tùy theo kiểu dữ liệu (`\StatIfTypeTF`). **Module 1 — Nhóm 5** cung cấp đầy đủ công cụ quản trị bộ nhớ và điều khiển luồng cho toàn bộ hệ thống.

### 3 Quy ước kỹ thuật cốt lõi của Nhóm 5
1. **Cơ chế Cấu hình 2 tầng (Dataset Meta vs Global Default Meta):**
   - Mỗi dataset có bảng metadata riêng (`g__faststats_<id>_meta_prop`). Khi thay đổi khóa tính toán (`quantile_method`, `var_mode`, `round`, `tolerance`...) qua `\StatSetMeta` / `\StatConfig`, engine tự động gọi `\StatRebuildCache` để tính lại toàn bộ chỉ số liên quan!
   - Nếu một dataset không khai báo khóa đó, engine tự động tra cứu cấu hình mặc định toàn cục (`\StatSetDefaultMeta`).
2. **Tính khả mở rộng tuyệt đối ở Phân nhóm 5C & Predicates:** Các lệnh `\StatGetMeta`, `\StatHasMetaTF`, `\StatIfExistTF`, `\StatGetType`, `\StatIfTypeTF`, `\StatListDatasets`, `\StatCountDatasets`, `\StatIsValidTF`, `\StatAssertCompatibleTF` đều được khai báo bằng `\NewExpandableDocumentCommand` và `\cs_new:Npn`, dùng được trực tiếp bên trong `\edef`, `\tl_set:Nx` và điều kiện rẽ nhánh của macro tự tạo.
3. **Hỗ trợ Shorthand `{<id>}`:** Các lệnh 1 tham số định danh như `\StatDelete{...}`, `\StatRebuildCache{...}`, `\StatSerialize{...}`, `\StatGetType{...}`, `\StatIfExistTF{...}` chấp nhận truyền trực tiếp `{<id>}` mà không cần ghi `id=<id>`.

---

## KHỞI TẠO NỀN TẢNG

---

### Lệnh 1: `\StatInitEmpty`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatInitEmpty{id=<tên_id>, type=<kiểu>}`
- **`expl3` API:** `\faststats_init_empty:nn {#1: id} {#2: type}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Chuỗi định danh duy nhất | — |
| `type` | Tùy chọn | Một trong 9 kiểu hợp lệ (`raw`, `freq`, `grouped`, `rv`, `categorical`, `series`, `multiseries`, `bivariate`, `contingency`) | `raw` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Cấp phát sẵn bộ biến nội bộ rỗng và đăng ký `id` vào sổ đăng ký (`g__faststats_registry_prop`) trước khi nạp dữ liệu dần bằng `\StatAppend` hoặc trước khi thiết lập metadata.
- **Chương trình Toán phổ thông VN:** Hữu ích cho các macro sinh đề tự động cần tạo khung dataset rỗng rồi điền dữ liệu theo vòng lặp.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Nếu `type` không nằm trong 9 kiểu hợp lệ: báo `invalid-option`. Vì dataset mới tạo chưa có dữ liệu (`n = 0`), chưa nên gọi các getter như `\StatMean` trước khi nạp phần tử.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatInitEmpty{id=khung_mau, type=raw}
Tồn tại: \StatIfExistTF{khung_mau}{Có}{Không},
Kiểu: \StatGetType{khung_mau},
Cỡ mẫu ban đầu: \StatN{khung_mau}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Tồn tại: Có, Kiểu: raw, Cỡ mẫu ban đầu: 0.
- **Giải phẫu hoạt động bên dưới:**
  - Khởi tạo toàn bộ `seq`/`prop` cho `khung_mau`, ghi `khung_mau -> raw` vào `g__faststats_registry_prop`.

---

## PHÂN NHÓM 5A: QUẢN LÝ SIÊU DỮ LIỆU & CẤU HÌNH TÍNH TOÁN (6 LỆNH + 1 ALIAS)

---

### Lệnh 2: `\StatSetMeta` *(Alias: `\StatConfig`)*

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatSetMeta{id=<tên_id>, <key1>=<val1>, <key2>=<val2>, ...}` *(Alias `\StatConfig{...}` hoạt động giống hệt)*
- **`expl3` API:** `\faststats_set_meta:nn {#1: id} {#2: kv_list}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset đã tồn tại | — |
| `quantile_method` | Tùy chọn | `legacy` (SGK Toán 10 VN) \| `inclusive` \| `exclusive` | `legacy` |
| `var_mode` | Tùy chọn | `sample` \| `pop` | `sample` |
| `round` | Tùy chọn | Số chữ số thập phân mặc định (vd `2`) | Rỗng |
| `title`, `unit`, `x_label`, `y_label` | Tùy chọn | Chuỗi nhãn hiển thị / đơn vị | Rỗng |
| `tolerance` | Tùy chọn | Ngưỡng sai số so khớp tổng xác suất | `1e-9` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Gắn nhãn mô tả (tiêu đề, đơn vị tính) hoặc thay đổi **chế độ tính toán thống kê** cho riêng một dataset (ví dụ đổi phương pháp tính tứ phân vị sang `inclusive` để so sánh với Excel, hoặc đặt `round=2` dùng chung).
- **Chương trình Toán phổ thông VN:** Toán 10–12 (Gắn đơn vị `cm`, `kg`, `điểm`; chuyển đổi qua lại giữa chuẩn SGK VN `legacy` và chuẩn phần mềm `inclusive`/`exclusive`).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Khi cập nhật các khóa ảnh hưởng đến tính toán (`quantile_method`, `var_mode`, `tolerance`...), engine **tự động gọi lại `\StatRebuildCache`** để làm mới kết quả.
- **Edge Cases:** Báo `dataset-not-found` nếu `id` chưa được tạo.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=luong, values={1, 2, 3, 4, 5, 6}}
Mặc định (legacy): $Q_1 = \StatQuartile{id=luong, r=1}$.\\
\StatConfig{id=luong, quantile_method=inclusive, unit=triệu đồng, round=2}
Sau khi đổi sang inclusive: $Q_1 = \StatQuartile{id=luong, r=1}$
(\StatGetMeta{id=luong, key=unit}).
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Mặc định (legacy): $Q_1 = 2$.
  > Sau khi đổi sang inclusive: $Q_1 = 2.25$ (triệu đồng).
- **Giải phẫu hoạt động bên dưới:**
  - Cập nhật `g__faststats_luong_meta_prop`, tự động rebuild cache nên `metrics_prop[q1]` đổi từ `2` sang `2.25`.

---

### Lệnh 3: `\StatSetDefaultMeta`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatSetDefaultMeta{<key1>=<val1>, <key2>=<val2>, ...}`
- **`expl3` API:** `\faststats_set_default_meta:n {#1: kv_list}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `<meta_key>` | Bắt buộc | Bất kỳ khóa cấu hình toàn cục nào (`round`, `quantile_method`, `var_mode`, `auto_compute`, `tolerance`) | Theo mặc định hệ thống |

#### 2. Mục đích & Bối cảnh Ứng dụng
Thiết lập cấu hình **mặc định cho toàn bộ tài liệu** (đặt ở đầu bài viết hoặc preamble) để không phải lặp lại `round=2` hay `quantile_method=...` ở từng câu hỏi riêng lẻ.
- **Chương trình Toán phổ thông VN:** Soạn đề thi 50 câu thống kê yêu cầu đồng bộ làm tròn 2 chữ số thập phân trên toàn đề.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu một dataset riêng đã thiết lập khóa đó bằng `\StatSetMeta`, giá trị riêng của dataset sẽ ghi đè giá trị mặc định toàn cục.
- **Edge Cases:** Nên đặt trước khi khởi tạo các dataset hoặc gọi `\StatRebuildCache` nếu muốn áp dụng ngược cho các dataset đã tạo trước đó.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatSetDefaultMeta{round=2, quantile_method=legacy}
\StatCreateRaw{id=cau1, values={5.1, 6.2, 7.8, 8.3, 9.1}}
Trung bình tự làm tròn theo cấu hình chung: \StatMean{cau1}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Trung bình tự làm tròn theo cấu hình chung: 7.3.
- **Giải phẫu hoạt động bên dưới:**
  - Ghi vào `\g__faststats_default_meta_prop` (`round=2`, `quantile_method=legacy`).

---

### Lệnh 4: `\StatGetMeta` *(Expandable)*

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatGetMeta{id=<tên_id>, key=<tên_khóa>, fallback=<giá_trị_dự_phòng>}`
- **`expl3` API:** `\faststats_get_meta:nnn {#1: id} {#2: key} {#3: fallback}` *(expandable)* và `\faststats_get_meta:nnnN {#1} {#2} {#3} {#4: tl_var}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `key` | Bắt buộc | Tên khóa metadata cần đọc | — |
| `fallback` | Tùy chọn | Giá trị trả về nếu khóa chưa được gán | Rỗng |

#### 2. Mục đích & Bối cảnh Ứng dụng
Truy xuất giá trị metadata (tiêu đề bảng, đơn vị đo, phương pháp tứ phân vị) trực tiếp vào văn bản hoặc tiêu đề bảng TikZ/PGFPlots với tính năng mở rộng hoàn toàn (`expandable`).
- **Chương trình Toán phổ thông VN:** Tự động điền đơn vị (`cm`, `kg`, `phút`) vào lời giải và trục đồ thị.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Thứ tự ưu tiên tra cứu: `meta_prop` của `id` $\to$ `default_meta_prop` toàn cục $\to$ `fallback`.
- **Edge Cases:** Hoàn toàn expandable, dùng được trong `\edef` và `\tl_set:Nx`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=can_nang, values={45, 50, 55}}
\StatSetMeta{id=can_nang, unit=kg, title=Cân nặng học sinh}
\textbf{\StatGetMeta{id=can_nang, key=title}}:
TB = \StatMean{can_nang} \StatGetMeta{id=can_nang, key=unit},
Ghi chú: \StatGetMeta{id=can_nang, key=note, fallback=Không có}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > **Cân nặng học sinh**: TB = 50 kg, Ghi chú: Không có.
- **Giải phẫu hoạt động bên dưới:**
  - Đọc `\prop_item:cn` trên `g__faststats_can_nang_meta_prop` thuần túy expandable.

---

### Lệnh 5: `\StatHasMetaTF` / `\StatHasMetaT` / `\StatHasMetaF` *(Expandable)*

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatHasMetaTF{id=<tên_id>, key=<tên_khóa>}{<nhánh_Đúng>}{<nhánh_Sai>}` *(kèm `\StatHasMetaT`, `\StatHasMetaF`)*
- **`expl3` API:** `\faststats_has_meta:nnTF {#1: id} {#2: key} {#3: T} {#4: F}` *(expandable, kèm `p`, `T`, `F`)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `key` | Bắt buộc | Tên khóa metadata cần kiểm tra | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Kiểm tra xem một dataset đã được gán khóa metadata cụ thể (như `unit` hay `title`) hay chưa để rẽ nhánh hiển thị có điều kiện trong macro trình bày bảng/đáp án.
- **Chương trình Toán phổ thông VN:** Chỉ in đơn vị trong ngoặc `(\StatGetMeta{...})` nếu giáo viên có khai báo `unit`.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Chỉ kiểm tra sự tồn tại trong `meta_prop` riêng của `id` (không tính `default_meta_prop`).
- **Edge Cases:** Expandable 100%; nếu `id` không tồn tại sẽ trả về nhánh `<F>`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=m_test, values={1, 2, 3}}
\StatSetMeta{id=m_test, unit=m}
Đơn vị: \StatHasMetaTF{id=m_test, key=unit}{\StatGetMeta{id=m_test, key=unit}}{Chưa rõ};
Tiêu đề: \StatHasMetaTF{id=m_test, key=title}{Có}{Chưa đặt}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Đơn vị: m; Tiêu đề: Chưa đặt.
- **Giải phẫu hoạt động bên dưới:**
  - Kiểm tra `\prop_if_in:cnTF` trên `g__faststats_m_test_meta_prop` và trả về nhánh tương ứng.

---

### Lệnh 6: `\StatRemoveMeta`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatRemoveMeta{id=<tên_id>, keys={<key1, key2, ...>}}`
- **`expl3` API:** `\faststats_remove_meta:nn {#1: id} {#2: keys_clist}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `keys` | Bắt buộc | `clist` các khóa metadata muốn xóa | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Xóa bỏ các khóa metadata riêng của một dataset (ví dụ xóa `round` riêng để dataset quay lại dùng `round` mặc định toàn cục).
- **Chương trình Toán phổ thông VN:** Khôi phục cấu hình chuẩn cho một câu hỏi sau khi thử nghiệm làm tròn riêng.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu xóa khóa ảnh hưởng đến tính toán (`quantile_method`, `var_mode`, `tolerance`), cache tự động được tính lại.
- **Edge Cases:** Báo `dataset-not-found` nếu `id` không tồn tại.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=rm_m, values={1, 2, 3, 4, 5, 6}}
\StatSetMeta{id=rm_m, quantile_method=inclusive, unit=cm}
Trước xóa: \StatQuartile{id=rm_m, r=1}.
\StatRemoveMeta{id=rm_m, keys={quantile_method, unit}}
Sau xóa (quay về legacy): \StatQuartile{id=rm_m, r=1},
Có unit không? \StatHasMetaTF{id=rm_m, key=unit}{Có}{Không}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Trước xóa: 2.25. Sau xóa (quay về legacy): 2, Có unit không? Không.
- **Giải phẫu hoạt động bên dưới:**
  - Gỡ `quantile_method` và `unit` khỏi `g__faststats_rm_m_meta_prop`, tự rebuild cache về `legacy`.

---

### Lệnh 7: `\StatCopyMeta`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCopyMeta{target_id=<id_đích>, src_id=<id_nguồn>, keys={<k1, ...>}}`
- **`expl3` API:** `\faststats_copy_meta:nnn {#1: target_id} {#2: src_id} {#3: keys_clist}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `target_id` | Bắt buộc | Định danh dataset đích | — |
| `src_id` | Bắt buộc | Định danh dataset nguồn | — |
| `keys` | Tùy chọn | `clist` các khóa muốn chép (nếu bỏ trống sẽ chép **toàn bộ** metadata trừ `type`) | Rỗng (chép hết) |

#### 2. Mục đích & Bối cảnh Ứng dụng
Sao chép nhanh toàn bộ cấu hình (đơn vị, tiêu đề, cách làm tròn, phương pháp tứ phân vị) từ một dataset mẫu sang các dataset khác cùng bài toán.
- **Chương trình Toán phổ thông VN:** Đồng bộ nhãn và đơn vị giữa mẫu số liệu của hai lớp 11A và 11B.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu `keys` rỗng, toàn bộ khóa trong `src_id` được chép sang `target_id` và cache của `target_id` được rebuild.
- **Edge Cases:** Báo `dataset-not-found` nếu `src_id` hoặc `target_id` không tồn tại.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=lopA, values={6, 7, 8}}
\StatCreateRaw{id=lopB, values={7, 8, 9}}
\StatSetMeta{id=lopA, unit=điểm, round=2}
\StatCopyMeta{target_id=lopB, src_id=lopA, keys={unit, round}}
Đơn vị của lớp B: \StatGetMeta{id=lopB, key=unit},
TB lớp B: \StatMean{lopB}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Đơn vị của lớp B: điểm, TB lớp B: 8.
- **Giải phẫu hoạt động bên dưới:**
  - Chép `unit` và `round` từ `g__faststats_lopA_meta_prop` sang `g__faststats_lopB_meta_prop`.

---

## PHÂN NHÓM 5B: QUẢN LÝ VÒNG ĐỜI & SỔ ĐĂNG KÝ DATASET (6 LỆNH)

---

### Lệnh 8: `\StatClone`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatClone{new_id=<id_bản_sao>, src_id=<id_nguồn>}`
- **`expl3` API:** `\faststats_clone:nn {#1: new_id} {#2: src_id}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `new_id` | Bắt buộc | Định danh bản sao mới | — |
| `src_id` | Bắt buộc | Định danh dataset nguồn | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Nhân bản sâu (deep copy) toàn bộ dữ liệu, metadata và cache của một dataset sang `new_id` để thử nghiệm biến đổi mà vẫn giữ nguyên bản gốc không bị ảnh hưởng.
- **Chương trình Toán phổ thông VN:** Tạo bản sao dữ liệu gốc để biến đổi song song nhiều kịch bản trong cùng câu hỏi.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Sao chép đầy đủ cả 10 biến cốt lõi và 5 biến mở rộng (`y_values_fp_seq`, `series_prop`, `row_labels_seq`, `col_labels_seq`, `matrix_fp_seq`).
- **Edge Cases:** Báo `dataset-not-found` nếu `src_id` không tồn tại.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=goc, values={2, 4, 6, 8}}
\StatClone{new_id=ban_sao, src_id=goc}
\StatTransformLinear{new_id=ban_sao, src_id=ban_sao, a=10, b=0}
TB bản gốc: \StatMean{goc}, TB bản sao ($\times 10$): \StatMean{ban_sao}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > TB bản gốc: 5, TB bản sao ($\times 10$): 50.
- **Giải phẫu hoạt động bên dưới:**
  - Tạo đầy đủ biến toàn cục cho `ban_sao` độc lập hoàn toàn với `goc`.

---

### Lệnh 9: `\StatRename`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatRename{old_id=<id_cũ>, new_id=<id_mới>, force=<true|false>}`
- **`expl3` API:** `\faststats_rename:nnn {#1: old_id} {#2: new_id} {#3: force_bool}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `old_id` | Bắt buộc | Định danh hiện tại | — |
| `new_id` | Bắt buộc | Định danh mới | — |
| `force` | Tùy chọn | `true` (ghi đè nếu `new_id` đã tồn tại) \| `false` | `false` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Đổi tên định danh của dataset (chép sang `new_id` rồi xóa `old_id`) giúp giữ mã nguồn sạch sẽ khi kết thúc bước xử lý trung gian.
- **Chương trình Toán phổ thông VN:** Đổi tên kết quả trung gian thành tên chính thức trước khi xuất ra đề thi.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu `new_id` đã tồn tại và `force=false`: báo `dataset-already-exists`.
- **Edge Cases:** Báo `dataset-not-found` nếu `old_id` chưa tồn tại.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=tam_thoi, values={10, 20, 30}}
\StatRename{old_id=tam_thoi, new_id=chinh_thuc, force=true}
tam\_thoi còn tồn tại? \StatIfExistTF{tam_thoi}{Có}{Không};
TB chinh\_thuc: \StatMean{chinh_thuc}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > tam\_thoi còn tồn tại? Không; TB chinh\_thuc: 20.
- **Giải phẫu hoạt động bên dưới:**
  - Clone `tam_thoi` sang `chinh_thuc`, sau đó xóa sạch `tam_thoi` khỏi bộ nhớ và sổ đăng ký.

---

### Lệnh 10: `\StatDelete`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatDelete{id=<tên_id>}` *(hỗ trợ shorthand `\StatDelete{<tên_id>}`)*
- **`expl3` API:** `\faststats_delete:n {#1: id}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset cần xóa (hỗ trợ shorthand không cần `id=`) | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Giải phóng bộ nhớ và gỡ bỏ một dataset khỏi sổ đăng ký sau khi đã dùng xong trong một câu hỏi.
- **Chương trình Toán phổ thông VN:** Dọn dẹp biến tạm sau mỗi câu trắc nghiệm để tránh trùng tên `id` ở câu sau.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Hỗ trợ xóa an toàn: làm rỗng tất cả biến nội bộ của `id` và gỡ khỏi `g__faststats_registry_prop` / `seq`.
- **Edge Cases:** Nếu `id` không tồn tại: phát cảnh báo/lỗi `dataset-not-found` tùy cấu hình.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=xoa_thu, values={1, 2, 3}}
Trước khi xóa: \StatCountDatasets{} dataset.
\StatDelete{xoa_thu}
Sau khi xóa: \StatCountDatasets{} dataset
(Tồn tại? \StatIfExistTF{xoa_thu}{Có}{Không}).
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Trước khi xóa: 1 dataset. Sau khi xóa: 0 dataset (Tồn tại? Không).
- **Giải phẫu hoạt động bên dưới:**
  - Giải phóng toàn bộ seq/prop của `xoa_thu` và gỡ tên khỏi sổ đăng ký.

---

### Lệnh 11: `\StatDeleteMany`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatDeleteMany{ids={<id1, id2, ...>}}`
- **`expl3` API:** `\faststats_delete_many:n {#1: ids_clist}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `ids` | Bắt buộc | `clist` danh sách các định danh dataset cần xóa | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Xóa hàng loạt nhiều dataset cùng lúc chỉ bằng một lệnh duy nhất (ví dụ cuối mỗi phần hoặc chương).
- **Chương trình Toán phổ thông VN:** Dọn dẹp toàn bộ dataset `lopA, lopB, toan_khoi` sau khi kết thúc một bài toán so sánh.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Lặp qua từng `id` trong `ids` và gọi `\faststats_delete:n`.
- **Edge Cases:** Nếu một `id` trong danh sách không tồn tại sẽ bỏ qua an toàn hoặc cảnh báo tùy trạng thái.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=a1, values={1, 2}}
\StatCreateRaw{id=a2, values={3, 4}}
\StatCreateRaw{id=giu_lai, values={5, 6}}
\StatDeleteMany{ids={a1, a2}}
Số dataset còn lại: \StatCountDatasets{} (\StatListDatasets).
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Số dataset còn lại: 1 (giu\_lai).
- **Giải phẫu hoạt động bên dưới:**
  - Xóa lần lượt `a1`, `a2`; chỉ giữ lại `giu_lai` trong `g__faststats_registry_seq`.

---

### Lệnh 12: `\StatPurgePrefix`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatPurgePrefix{prefix=<tiền_tố>}`
- **`expl3` API:** `\faststats_purge_prefix:n {#1: prefix}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `prefix` | Bắt buộc | Tiền tố tên dataset cần xóa hàng loạt (vd `tmp_` hoặc `cau1_`) | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Xóa toàn bộ các dataset có tên bắt đầu bằng một tiền tố cho trước (ví dụ đặt tên mọi dataset tạm của Câu 5 là `c5_goc`, `c5_loc`, `c5_nhom` rồi cuối câu chỉ cần gọi `\StatPurgePrefix{prefix=c5_}`).
- **Chương trình Toán phổ thông VN:** Quản lý bộ nhớ theo từng câu hỏi / từng chương trong sách dày hàng trăm trang.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Khớp tiền tố phân biệt chữ hoa/thường chính xác từ ký tự đầu tiên.
- **Edge Cases:** Nếu không có dataset nào khớp tiền tố, lệnh kết thúc êm đẹp không báo lỗi.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=c1_a, values={1, 2}}
\StatCreateRaw{id=c1_b, values={3, 4}}
\StatCreateRaw{id=c2_a, values={5, 6}}
\StatPurgePrefix{prefix=c1_}
Còn lại: \StatListDatasets{} (\StatCountDatasets).
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Còn lại: c2\_a (1).
- **Giải phẫu hoạt động bên dưới:**
  - Duyệt sổ đăng ký, xóa mọi `id` bắt đầu bằng `c1_`.

---

### Lệnh 13: `\StatResetAll`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatResetAll` hoặc `\StatResetAll[mode=<soft|hard>]` *(tham số tùy chọn đặt trong `[...]`)*
- **`expl3` API:** `\faststats_reset_all:n {#1: mode}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `mode` | Tùy chọn | `soft` (xóa toàn bộ dataset, giữ cấu hình mặc định toàn cục) \| `hard` (xóa sạch cả cấu hình toàn cục) | `soft` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Làm sạch toàn bộ hệ thống về trạng thái ban đầu (ví dụ giữa Đề số 1 và Đề số 2 trong cùng một file biên dịch tổng hợp nhiều đề).
- **Chương trình Toán phổ thông VN:** Tổng hợp nhiều đề thi thử trong 1 file TeX độc lập.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Chú ý cặp ngoặc vuông `[mode=hard]` khi truyền tham số tùy chọn cho `\StatResetAll`.
- **Edge Cases:** `mode=soft` giữ lại các thiết lập từ `\StatSetDefaultMeta`; `mode=hard` reset cả `default_meta_prop`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=d1, values={1, 2, 3}}
\StatCreateRaw{id=d2, values={4, 5, 6}}
Trước reset: \StatCountDatasets{}.
\StatResetAll[mode=soft]
Sau reset: \StatCountDatasets{}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Trước reset: 2. Sau reset: 0.
- **Giải phẫu hoạt động bên dưới:**
  - Xóa tất cả dataset trong `g__faststats_registry_seq`, làm rỗng `g__faststats_registry_prop`.

---

## PHÂN NHÓM 5C: TRUY VẤN TRẠNG THÁI & ĐIỀU HƯỚNG LUỒNG (5 LỆNH EXPANDABLE)

---

### Lệnh 14: `\StatIfExistTF` / `\StatIfExistT` / `\StatIfExistF` *(Expandable)*

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatIfExistTF{<id>}{<nhánh_Đúng>}{<nhánh_Sai>}` *(hoặc `id=<id>`, kèm `T` và `F`)*
- **`expl3` API:** `\faststats_if_exist:nTF` *(nội bộ qua `\prop_if_in:NnTF \g__faststats_registry_prop`)* *(expandable)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `#1` (`id`) | Bắt buộc | Định danh dataset (shorthand hoặc `id=<id>`) | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Kiểm tra sự tồn tại của một dataset trước khi gọi getter để tránh lỗi `dataset-not-found` trong các macro tự động.
- **Chương trình Toán phổ thông VN:** Viết macro mẫu đáp án tự động chỉ in phần phân tích nâng cao nếu dataset phụ tồn tại.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Expandable 100%, dùng được trong `\edef` và `\if...`.
- **Edge Cases:** Trả về nhánh `<F>` nếu dataset đã bị xóa bằng `\StatDelete` hoặc `\StatResetAll`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=ton_tai, values={5, 10}}
ton\_tai: \StatIfExistTF{ton_tai}{Có (TB=\StatMean{ton_tai})}{Chưa có}.
chua\_tao: \StatIfExistTF{chua_tao}{Có}{Chưa có}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > ton\_tai: Có (TB=7.5). chua\_tao: Chưa có.
- **Giải phẫu hoạt động bên dưới:**
  - Tra cứu `g__faststats_registry_prop` thuần túy expandable.

---

### Lệnh 15: `\StatGetType` *(Expandable)*

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatGetType{<id>}` *(hoặc `id=<id>`)*
- **`expl3` API:** `\faststats_get_type:n {#1: id}` *(expandable)* và `\faststats_get_type:nN {#1: id} {#2: tl_var}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `#1` (`id`) | Bắt buộc | Định danh dataset | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Trả về chuỗi tên kiểu dữ liệu (`raw`, `freq`, `grouped`, `rv`, `categorical`, `series`, `multiseries`, `bivariate`, `contingency`) của một dataset.
- **Chương trình Toán phổ thông VN:** Kiểm tra hoặc hiển thị loại dữ liệu sau khi áp dụng phép biến đổi (ví dụ sau `\StatDiscretize` chuyển từ `grouped` sang `freq`).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nếu `id` không tồn tại, hàm expandable trả về chuỗi rỗng.
- **Edge Cases:** Expandable 100%.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedUniform{id=g_test, start=0, width=10, weights={2, 5, 3}}
\StatDiscretize{new_id=f_test, src_id=g_test, mode=midpoints}
Kiểu ban đầu: \StatGetType{g_test}; Kiểu sau rời rạc hóa: \StatGetType{f_test}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Kiểu ban đầu: grouped; Kiểu sau rời rạc hóa: freq.
- **Giải phẫu hoạt động bên dưới:**
  - Đọc trực tiếp giá trị từ `g__faststats_registry_prop` theo khóa `id`.

---

### Lệnh 16: `\StatIfTypeTF` / `\StatIfTypeT` / `\StatIfTypeF` *(Expandable)*

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatIfTypeTF{id=<tên_id>, types={<k1, k2, ...>}}{<nhánh_Đúng>}{<nhánh_Sai>}` *(kèm `T`, `F`)*
- **`expl3` API:** `\__faststats_if_type_kv:nnTF` *(expandable)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset | — |
| `types` | Bắt buộc | `clist` một hoặc nhiều tên kiểu cần đối chiếu | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Rẽ nhánh logic dựa trên kiểu của dataset (ví dụ nếu là `grouped` thì in công thức nội suy $M_o$, còn nếu là `raw`/`freq` thì in danh sách giá trị có tần số lớn nhất).
- **Chương trình Toán phổ thông VN:** Xây dựng macro `\InDapAnThongKe{id}` dùng chung cho cả mẫu không ghép nhóm (Lớp 10) và mẫu ghép nhóm (Lớp 11–12).

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Hỗ trợ kiểm tra thuộc tập nhiều kiểu: `types={raw, freq}`.
- **Edge Cases:** Expandable 100%; nếu `id` chưa tồn tại trả về nhánh `<F>`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateGroupedUniform{id=ds1, start=0, width=5, weights={3, 7, 2}}
\StatIfTypeTF{id=ds1, types={grouped}}{Mẫu ghép nhóm (\StatGroupCount{ds1} lớp)}{Mẫu rời rạc}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Mẫu ghép nhóm (3 lớp).
- **Giải phẫu hoạt động bên dưới:**
  - Tra cứu kiểu của `ds1` (`grouped`), đối chiếu với `clist` `{grouped}` $\to$ thực thi nhánh `<T>`.

---

### Lệnh 17: `\StatListDatasets` *(Expandable)*

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatListDatasets` *(không có đối số)*
- **`expl3` API:** `\faststats_list_datasets:` *(expandable)* và `\faststats_list_datasets:N {#1: clist_var}` *(protected)*
- **Bảng từ điển khóa:** Không có.

#### 2. Mục đích & Bối cảnh Ứng dụng
Trả về danh sách (dạng `clist`) toàn bộ tên `id` các dataset hiện đang có trong bộ nhớ theo đúng thứ tự đăng ký.
- **Chương trình Toán phổ thông VN:** Kiểm tra nhanh những dataset nào đang hoạt động trong tài liệu hoặc lặp qua tất cả dataset.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Expandable 100%, nếu chưa có dataset nào sẽ trả về rỗng.
- **Edge Cases:** Khi in trực tiếp ra PDF, nếu tên `id` có dấu `_`, cần đảm bảo cơ chế thoát ký tự hoặc tránh dùng `_` trong phần văn bản hiển thị.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=dsA, values={1, 2}}
\StatCreateRaw{id=dsB, values={3, 4}}
Danh sách hiện có: \StatListDatasets.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Danh sách hiện có: dsA, dsB.
- **Giải phẫu hoạt động bên dưới:**
  - Gọi `\seq_use:Nn \g__faststats_registry_seq { ,~ }`.

---

### Lệnh 18: `\StatCountDatasets` *(Expandable)*

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatCountDatasets` *(không có đối số)*
- **`expl3` API:** `\faststats_count_datasets:` *(expandable)* và `\faststats_count_datasets:N {#1: int_var}` *(protected)*
- **Bảng từ điển khóa:** Không có.

#### 2. Mục đích & Bối cảnh Ứng dụng
Trả về tổng số dataset đang lưu trong sổ đăng ký.
- **Chương trình Toán phổ thông VN:** Kiểm soát số lượng bộ nhớ đang mở hoặc kiểm tra sau khi dọn dẹp bằng `\StatDelete` / `\StatResetAll`.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Expandable 100%, dùng trực tiếp trong `\int_compare:nNnTF { \StatCountDatasets } > { 0 }`.
- **Edge Cases:** Luôn trả về số nguyên $\ge 0$.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=m1, values={10}}
\StatCreateRaw{id=m2, values={20}}
Đang lưu trữ: \StatCountDatasets{} dataset.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Đang lưu trữ: 2 dataset.
- **Giải phẫu hoạt động bên dưới:**
  - Gọi `\seq_count:N \g__faststats_registry_seq`.

---

## PHÂN NHÓM 5D: KIỂM ĐỊNH TOÀN VẸN & NGỮ NGHĨA TOÁN HỌC (4 LỆNH)

---

### Lệnh 19: `\StatValidate`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatValidate{id=<tên_id>, mode=<strict|basic>}` *(hỗ trợ shorthand `\StatValidate{<id>}`)*
- **`expl3` API:** `\faststats_validate:nn {#1: id} {#2: mode}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset cần kiểm định | — |
| `mode` | Tùy chọn | `strict` \| `basic` | `strict` |

#### 2. Mục đích & Bối cảnh Ứng dụng
Chạy bộ kiểm định toàn vẹn dữ liệu chuyên sâu (kiểm tra kích thước mảng, tổng trọng số dương, khoảng `grouped` liên tiếp không chồng lấn, tổng xác suất `rv` $\approx 1$...). Nếu phát hiện sai lệch, phát sinh thông báo lỗi `integrity-check-failed`.
- **Chương trình Toán phổ thông VN:** Kiểm tra tự động bộ đề thi trước khi xuất bản để đảm bảo không có bảng số liệu lỗi.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Báo `integrity-check-failed` nếu bất kỳ điều kiện toàn vẹn nào bị vi phạm.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRV{id=rv_ok, data={1/0.4, 2/0.6}}
\StatValidate{id=rv_ok, mode=strict}
Kiểm định hoàn tất không có lỗi cho \texttt{rv\_ok} ($E(X) = \StatExpected{rv_ok}$).
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Kiểm định hoàn tất không có lỗi cho `rv_ok` ($E(X) = 1.6$).
- **Giải phẫu hoạt động bên dưới:**
  - Chạy kiểm tra nội bộ trên `values_fp_seq`, `weights_fp_seq`, tổng xác suất $= 1$, không phát sinh lỗi.

---

### Lệnh 20: `\StatIsValidTF` / `\StatIsValidT` / `\StatIsValidF` *(Expandable)*

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatIsValidTF{<id>}{<nhánh_Đúng>}{<nhánh_Sai>}` *(hoặc `id=<id>`, kèm `T`, `F`)*
- **`expl3` API:** Kiểm tra boolean expandable nội bộ *(expandable)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `#1` (`id`) | Bắt buộc | Định danh dataset | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Phiên bản **không gây dừng biên dịch** của `\StatValidate`: kiểm tra nhanh một dataset có tồn tại và hợp lệ để dùng làm đầu vào tính toán hay không, trả về nhánh `<T>` hoặc `<F>`.
- **Chương trình Toán phổ thông VN:** Kiểm tra an toàn trước khi gọi chuỗi các getter trên dữ liệu người dùng tự nhập.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Expandable 100%.
- **Edge Cases:** Dataset rỗng tạo bởi `\StatInitEmpty` (chưa nạp dữ liệu) sẽ trả về nhánh `<F>`.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatInitEmpty{id=rong, type=raw}
\StatCreateRaw{id=du, values={4, 8}}
rong: \StatIsValidTF{rong}{Hợp lệ}{Không hợp lệ};
du: \StatIsValidTF{du}{Hợp lệ}{Không hợp lệ}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > rong: Không hợp lệ; du: Hợp lệ.
- **Giải phẫu hoạt động bên dưới:**
  - Kiểm tra tồn tại + kích thước $> 0$ + toàn vẹn trọng số thuần túy expandable.

---

### Lệnh 21: `\StatAssertCompatibleTF` / `T` / `F` *(Expandable)*

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatAssertCompatibleTF{id1=<id1>, id2=<id2>, op=<phép_toán>}{<nhánh_Đúng>}{<nhánh_Sai>}` *(kèm `T`, `F`)*
- **`expl3` API:** `\__faststats_assert_compatible_kv:eeeTF` *(expandable)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id1` | Bắt buộc | Định danh dataset thứ nhất | — |
| `id2` | Bắt buộc | Định danh dataset thứ hai | — |
| `op` | Bắt buộc | Phép toán dự kiến: `merge` \| `zip` \| `conv` \| `bivariate` | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Kiểm tra trước xem hai dataset có **tương thích** để thực hiện phép gộp (`merge`), ghép đôi (`zip`), tích chập (`conv`) hay không trước khi gọi lệnh biến đổi.
- **Chương trình Toán phổ thông VN:** Kiểm tra hai lớp có cùng khung khoảng ghép nhóm trước khi gọi `\StatMerge`.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Expandable 100%.
- **Edge Cases:** Trả về `<F>` nếu khác kiểu, khác độ dài (với `zip`), hoặc lệch mốc khoảng (với `merge` trên `grouped`).

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateDiscreteUniform{id=x1, a=1, b=6}
\StatCreateDiscreteUniform{id=x2, a=1, b=6}
\StatCreateRaw{id=x3, values={1, 2}}
x1 và x2 dùng conv? \StatAssertCompatibleTF{id1=x1, id2=x2, op=conv}{Tương thích}{Không};
x1 và x3 dùng merge? \StatAssertCompatibleTF{id1=x1, id2=x3, op=merge}{Tương thích}{Không}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > x1 và x2 dùng conv? Tương thích; x1 và x3 dùng merge? Không.
- **Giải phẫu hoạt động bên dưới:**
  - Đối chiếu kiểu và ràng buộc phép toán của `id1`, `id2` thuần túy expandable.

---

### Lệnh 22: `\StatRebuildCache`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatRebuildCache{id=<tên_id>}` *(hỗ trợ shorthand `\StatRebuildCache{<id>}`)*
- **`expl3` API:** `\faststats_rebuild_cache:n {#1: id}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset cần tính lại cache | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Tính lại toàn bộ `metrics_prop` từ dữ liệu gốc (cực kỳ hữu ích khi bạn vừa dùng `\StatSetDefaultMeta` thay đổi cấu hình toàn cục và muốn các dataset cũ cập nhật theo).
- **Chương trình Toán phổ thông VN:** Làm mới lại toàn bộ đáp án sau khi đổi cấu hình làm tròn hoặc `quantile_method` toàn cục.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- **Edge Cases:** Báo `dataset-not-found` nếu `id` không tồn tại.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=re_ds, values={1, 2, 3, 4, 5, 6}}
Trước: $Q_1 = \StatQuartile{id=re_ds, r=1}$.
\StatSetDefaultMeta{quantile_method=exclusive}
\StatRebuildCache{re_ds}
Sau khi đổi default sang exclusive và rebuild: $Q_1 = \StatQuartile{id=re_ds, r=1}$.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Trước: $Q_1 = 2$. Sau khi đổi default sang exclusive và rebuild: $Q_1 = 1.75$.
- **Giải phẫu hoạt động bên dưới:**
  - Tính lại `g__faststats_re_ds_metrics_prop` theo `quantile_method=exclusive` hiện hành.

---

## PHÂN NHÓM 5E: GỠ LỖI, KIỂM THỬ ĐƠN VỊ & XUẤT ẢNH CHỤP TRẠNG THÁI (2 LỆNH)

---

### Lệnh 23: `\StatDebugDump`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatDebugDump{id=<tên_id>, mode=<log|inline>}` *(hỗ trợ shorthand `\StatDebugDump{<id>}`)*
- **`expl3` API:** `\faststats_debug_dump:nn {#1: id} {#2: mode}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset cần soi cấu trúc nội bộ | — |
| `mode` | Tùy chọn | `log` (ghi vào file `.log` của TeX) \| `inline` (in trực tiếp ra PDF) | `log` |

#### 2. Mục đích & Bối cảnh Ứng dụng
"Chụp X-quang" toàn bộ nội dung bộ nhớ của một dataset (`type`, `n`, `values`, `weights`, `metrics`) ra file `.log` hoặc trực tiếp trên trang PDF để kiểm tra nhanh khi cần gỡ lỗi bài toán phức tạp.
- **Chương trình Toán phổ thông VN:** Kiểm tra đối chiếu toàn bộ bảng số liệu và tất cả các chỉ số thống kê trong một lần biên dịch nháp.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Nên dùng `mode=inline` khi muốn xem ngay trên PDF bản nháp, và `mode=log` khi không muốn làm xáo trộn bố cục PDF.
- **Edge Cases:** Báo `dataset-not-found` nếu `id` không tồn tại.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateRaw{id=dbg, values={3, 5, 7}}
\StatDebugDump{id=dbg, mode=inline}
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > In trực tiếp khối thông tin chẩn đoán của `dbg` (`type=raw`, `n=3`, `values={3, 5, 7}`, `mean=5`, ...).
- **Giải phẫu hoạt động bên dưới:**
  - Trích xuất toàn bộ `type`, `values_fp_seq`, `weights_fp_seq` và `metrics_prop` ra stream hiển thị/log.

---

### Lệnh 24: `\StatSerialize`

#### 1. Cú pháp & Tham số
- **Document Command:** `\StatSerialize{id=<tên_id>}` *(hỗ trợ shorthand `\StatSerialize{<id>}`)*
- **`expl3` API:** `\faststats_serialize:n {#1: id}` và `\faststats_serialize:nN {#1: id} {#2: tl_var}` *(protected)*
- **Bảng từ điển khóa:**

| Tên khóa | Bắt buộc / Tùy chọn | Kiểu dữ liệu & Định dạng | Mặc định |
|---|---|---|---|
| `id` | Bắt buộc | Định danh dataset cần tuần tự hóa | — |

#### 2. Mục đích & Bối cảnh Ứng dụng
Xuất cấu trúc dữ liệu của dataset thành chuỗi chuẩn hóa gọn gàng (dạng `type=...; n=...; values=...`) để lưu log kiểm thử tự động (unit test snapshot) hoặc truyền sang hệ thống khác.
- **Chương trình Toán phổ thông VN:** Lưu trữ bản chụp dữ liệu đã xử lý vào tệp phụ hoặc đối chiếu kiểm thử hồi quy.

#### 3. Cách sử dụng & Lưu ý Kỹ thuật
- Trong lập trình `expl3`, dùng `\faststats_serialize:nN {id} \l_tmpa_tl` để lấy chuỗi vào biến.
- **Edge Cases:** Báo `dataset-not-found` nếu `id` không tồn tại.

#### 4. Code Demo Thực tế
```latex
\documentclass{article}
\usepackage{fastStats}
\begin{document}
\StatCreateFreq{id=ser_f, data={2/3, 4/5}}
Chuỗi snapshot: \texttt{\StatSerialize{ser_f}}.
\end{document}
```

#### 5. Kết quả Đầu ra & Trạng thái Nội bộ
- **Kết quả hiển thị:**
  > Chuỗi snapshot: `id=ser_f;type=freq;n=8;values={2,4};weights={3,5}`.
- **Giải phẫu hoạt động bên dưới:**
  - Ghép chuỗi tuần tự các trường cốt lõi của `ser_f` và xuất ra stream tài liệu.

---

## PHẦN KẾT LUẬN: BẢNG TRA CỨU NHANH (QUICK SELECTION MATRIX)

*"Khi nào dùng lệnh nào?" — Chọn đúng công cụ quản trị trong 3 giây:*

| Nhu cầu quản trị / điều hướng | Lệnh cần dùng |
|---|---|
| Tạo dataset rỗng đúng kiểu trước khi nạp dần | `\StatInitEmpty` |
| Cấu hình đơn vị, tiêu đề, `round`, `quantile_method` cho 1 dataset | `\StatSetMeta` *(hoặc `\StatConfig`)* |
| Đặt cấu hình `round`, `quantile_method` mặc định toàn tài liệu | `\StatSetDefaultMeta` |
| Đọc giá trị metadata (expandable) hoặc kiểm tra khóa có tồn tại | `\StatGetMeta`, `\StatHasMetaTF` |
| Xóa hoặc sao chép metadata giữa các dataset | `\StatRemoveMeta`, `\StatCopyMeta` |
| Nhân bản sâu hoặc đổi tên dataset | `\StatClone`, `\StatRename` |
| Xóa 1 dataset, nhiều dataset, theo tiền tố, hoặc xóa sạch tất cả | `\StatDelete`, `\StatDeleteMany`, `\StatPurgePrefix`, `\StatResetAll` |
| Kiểm tra tồn tại / kiểu dữ liệu / đếm & liệt kê (expandable) | `\StatIfExistTF`, `\StatGetType`, `\StatIfTypeTF`, `\StatListDatasets`, `\StatCountDatasets` |
| Kiểm định toàn vẹn / kiểm tra tương thích / tính lại cache | `\StatValidate`, `\StatIsValidTF`, `\StatAssertCompatibleTF`, `\StatRebuildCache` |
| Soi nội bộ ra log/PDF hoặc xuất chuỗi snapshot | `\StatDebugDump`, `\StatSerialize` |
