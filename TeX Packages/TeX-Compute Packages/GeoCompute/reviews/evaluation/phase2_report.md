# Báo Cáo Thực Thi Pha 2: Mô Hình Lỗi Thống Nhất

- **Căn cứ:** Pha 2 của [`fix_evaluation_03_backend_strengths_weaknesses.md`](fix_evaluation_03_backend_strengths_weaknesses.md), nền kiểm thử ở [`phase0_report.md`](phase0_report.md) và kết quả [`phase1_report.md`](phase1_report.md). **ĐG-03** là [`evaluation_03_backend_strengths_weaknesses.md`](evaluation_03_backend_strengths_weaknesses.md).
- **Ngày thực thi:** 10/11/2026. Máy, TeX Live 2025 như các pha trước.
- **Điểm khôi phục:** commit `1b5ca93` (cuối Pha 1). Thay đổi của Pha 2 **chưa được commit** (mục 8).
- **Phương pháp:** đỏ trước, xanh sau. Bộ kiểm thử Pha 2 chạy trên gói Pha 1 cho **43 kiểm tra FAIL**; trên gói mới cho **0 FAIL**.
- **Điều kiện tiên quyết đã làm đầu tiên:** thử nghiệm mẫu cho `nan` (mục 2), theo yêu cầu của báo cáo Pha 0 mục 4.4.

---

## 1. Kết Luận Ngắn

Cả năm tác vụ của Pha 2 đã được thực hiện ở mức nêu trong mục 4, **không phải mọi nơi trong gói**: gói có 38 vị trí báo `degenerate` và 109 lệnh `\fp_zero:N`; tôi xử lý 12 vị trí "đặt về 0 sau suy biến" (11 trong số 38 và một chỗ vốn không có thông báo) và hai loại kiểm tra kiểu (mục 5 liệt kê rõ những gì chưa làm).

| Chỉ số | Trước Pha 2 (cuối Pha 1) | Sau Pha 2 |
|---|---|---|
| Kiểm tra số học | 607 PASS, 59 XFAIL, 0 FAIL (666 kiểm tra, 39 ca) | **691 PASS, 44 XFAIL, 0 FAIL** (49 ca; d24, d25 thêm 12 kiểm tra) |
| Ba engine | 607/59/0 | **691/44/0 giống hệt cả ba** (pdflatex, xelatex, lualatex) |
| XFAIL được giải quyết | n/a | 15 (d01, d02, d03, d04, d05, d06, d15) |
| Golden (văn bản + ảnh) | 58 tài liệu, 54 sạch | 60 tài liệu, 55 sạch; **3 thay đổi có chủ đích** (mục 6) |
| `l3build check` | 5 × 3 | **6 × 3 xanh** |
| Hiệu năng (cặp xen kẽ A/B) | n/a | **Không đổi** (mục 7) |

### 1.1. Đối chiếu tiêu chí chấp nhận

| Tác vụ | Tiêu chí trong kế hoạch | Kết quả |
|---|---|---|
| **2.1** Giá trị không xác định | Các ca "suy biến" xanh; ví dụ cũ không đổi khi bật `legacy-zero`; chế độ mặc định có khác biệt nào thì chỉ chấp nhận khi chứng minh ca đó trước đây sai | **Đạt.** 3 khác biệt golden, cả ba đã chứng minh là lỗi tiềm ẩn của tài liệu (mục 6). `legacy-zero` có 12 kiểm tra riêng (d20) |
| **2.2** Chính sách lỗi cho `\GeoVal` | `\GeoValStrict{Nope.x}` phát lỗi theo `on-error`; `\GeoVal{Nope.x}` trả `nan` | **Đạt**, trừ phần (c) "tổng kết cuối tài liệu" (**không khả thi**, mục 5.1) |
| **2.3** Kiểm tra kiểu | Ca `type=newton` với 4 đường ra thông báo kiểu | **Đạt cho `newton` và `monge`**; các lệnh khác chưa (mục 5.2) |
| **2.4** Xử lý suy biến thống nhất | Không còn `Invalid operation (…)/(…)` ở `tests/degenerate/` | **Đạt** cho các ca đã biết (trọng số tổng 0 hết lỗi cứng). `circle-tangent-ppc` vẫn còn `Invalid operation` (Pha 4); **chưa** quét toàn bộ phép chia (mục 5.3) |
| **2.5** Thông điệp có ngữ cảnh | `pos={1,}` ra **một** thông báo thay vì 4 lỗi | **Đạt** (kèm hai sửa ngữ cảnh khác) |

---

## 2. Điều Kiện Tiên Quyết: Thử Nghiệm Mẫu Cho `nan`

Báo cáo Pha 0 (mục 4.4) cảnh báo `nan` có thể không dùng được. Thử trong tài liệu chỉ nạp `expl3` (TeX Live 2025):

| Thao tác | Kết quả |
|---|---|
| Tạo bằng hằng `\c_nan_fp`, gán bằng `\fp_gset:Nn`, giữ trong biến fp toàn cục | **Đúng**, không lỗi |
| In bằng `\fp_to_tl:N`, `\fp_to_tl:n` (kể cả trong `\typeout`, `\iow_term:x`, mở rộng `x`) | **"nan"**, không lỗi |
| Số học: `nan + 1`, `2·nan + 1`, `max(nan, 3)`, `abs`, `round` | Đều ra `nan`, **không** ngoại lệ |
| So sánh: `nan = nan`, `nan < 5`, `nan > 5`, `nan = \c_nan_fp` | Đều **FALSE**; chỉ `nan != nan` là TRUE |
| Vị từ `\fp_if_nan:n` (và `_p`) | Có sẵn |
| `\fp_eval:n`, `\fp_to_decimal:n`, `\fp_to_scientific:n` với kết quả `nan` | **Lỗi giả** `Use of \??? doesn't match its definition` và in `0` |
| `0/0`, `sqrt(-1)`, `inf - inf` | Ra `nan` nhưng gây **lỗi `invalid operation`** trừ khi bẫy ngoại lệ bằng `\fp_trap:nn { invalid_operation } { flag }` |

**Hệ quả thiết kế (đã áp dụng):** (1) tạo `nan` bằng `\c_nan_fp`/`nan`, không bằng `0/0`; (2) in giá trị có thể `nan` bằng `\fp_to_tl:n`, không `\fp_eval:n`; vì vậy `\GeoCalc` và `\GeoNum` (Pha 1) đổi sang `\fp_to_tl:n`; (3) dùng `\fp_if_nan:n` để kiểm tra; (4) tầng định dạng của gói **đã** in `undefined` cho `nan` (`\GeoPrint` ở mọi định dạng) và `\GeoExportTikZ` đã bắt tọa độ không hữu hạn: không cần sửa. Gói đã dùng `nan` ở hai chỗ từ trước (đường tròn đồng tâm, đường thẳng 3D song song) và có cơ chế `\__fastgeo_fp_quiet:` bẫy ngoại lệ sau cảnh báo suy biến.

Đây cũng là câu trả lời cho nghi vấn của Pha 0: lỗi `\???` do `\fp_eval:n` trên `nan`, không do `nan` nói chung.

---

## 3. Thiết Kế

- **Một giá trị "không xác định" = `nan`**, hằng `\c_nan_fp`; helper `\__fastgeo_fp_undef:N` (đặt biến), `\__fastgeo_undef_tl:` / `\__fastgeo_undef_fp:` (khả triển). `\GeoSetup{legacy-zero=true}` đổi cả ba về `0` (một biến logic `\g__fastgeo_legacy_zero_bool`).
- **Đối tượng không tồn tại ≠ thuộc tính tùy chọn thiếu.** Một thuộc tính tùy chọn của đối tượng *có thật* (ví dụ tọa độ `z` của đối tượng 2D) vẫn đọc là `0` như xưa (mã nội bộ phụ thuộc vào điều đó). Chỉ khi **đối tượng không tồn tại** (cờ `g__fastgeo_seen_<id>_tl` không có) thì `\__fastgeo_fp_ref`/`\__fastgeo_fp_use` trả `nan`; id **trống** (đối tượng tùy chọn không nêu, ví dụ tâm quay mặc định) vẫn là `0`. Chi phí chỉ phát sinh trên nhánh lỗi.
- **`\GeoVal` nghiêm ngặt hơn mã nội bộ:** thuộc tính thiếu của đối tượng có thật cũng ra `nan` (ca d05). Chế độ legacy trả giá trị thô như cũ.
- Cờ "đã thấy" được `\GeoScopeEnd`/`\GeoClearWorkspace` xóa, nên giá trị của đối tượng trong phạm vi hết đọc được (ĐG-03 #9, #10: phần **giá trị**; phần **bộ nhớ** vẫn của Pha 5).

---

## 4. Thay Đổi Trong `fastgeo.sty`

`git diff`: +339/−67 dòng, 57 vùng. Tóm tắt theo tác vụ:

### 4.1. Tác vụ 2.1: `nan` thay cho `0`

Đã đổi sang `nan` ở các vị trí sau (đều gửi thông báo `degenerate` hoặc `unknown-object` như trước, chỉ đổi kết quả):

| Vị trí | Trước | Sau |
|---|---|---|
| Bộ Cramer 2×2 và 3×3 (cả 25 lệnh dùng bộ 2×2) | `0` | `nan` |
| `\GeoCircumcenterFromPoints` ba điểm thẳng hàng | điểm (0,0) | `nan` |
| Trọng số tổng 0: `type=barycentric`, `trilinear` (kiểm tra thành **tương đối**) | điểm (0,0,0) | `nan` |
| Trọng số tổng 0: `type=barycenter` | **lỗi cứng** `Invalid operation (0)/(0)` và `-inf` | `nan` + cảnh báo |
| Tọa độ barycentric trong tam giác suy biến | `0, 0, 0` | `nan` |
| Diện tích đa giác < 3 đỉnh (2 lệnh) | `0` | `nan` |
| Góc có cạnh bằng 0 (`\GeoAngle`) | `0` | `nan` |
| Dây "butterfly" thiếu trung điểm | `0` | `nan` |
| Giao hai đường thẳng 3D chéo nhau | **điểm giả** (trung điểm đoạn vuông góc chung) | `nan`; khóa `skew=midpoint` giữ kết quả cũ |
| `\__fastgeo_fp_ref`/`fp_use` của **đối tượng không tồn tại** | `0` | `nan` |
| `\GeoVal{id.attr}` đối tượng/thuộc tính không có | `0` | `nan` |

### 4.2. Tác vụ 2.2: `\GeoValStrict`, `\GeoValCheck`

Hai lệnh không khả triển: `\GeoValCheck{id.attr}` chỉ kiểm tra (in thông báo `unknown-object` hoặc `unknown-attribute` theo `on-error`), `\GeoValStrict` = kiểm tra + `\GeoVal`. Bí danh `.d/.diam/.diameter` được miễn.

### 4.3. Tác vụ 2.3: kiểm tra kiểu

`\__fastgeo_type_if_ok:nnTF` và `\__fastgeo_check_types:nn` (kiểu lưu sẵn: `point`, `line2d`, `line3d`, `circle`, `sphere`, `plane`, `triangle`, `arc`, `scalar`). Áp dụng cho `type=newton` (4 điểm) và `type=monge` (3 đường tròn); thông điệp mới `wrong-type`: "object 'lAB' is of kind 'line2d' (required: point)".

### 4.4. Tác vụ 2.4: suy biến thống nhất

Các vị trí ở 4.1; vị từ `\GeoIfCollinear/Parallel/Perpendicular/Concyclic/Concurrent` với đối số `nan` ra nhánh "sai" kèm **một** cảnh báo (`\__fastgeo_pred_check_nan:nn`).

### 4.5. Tác vụ 2.5: thông điệp có ngữ cảnh

- `pos={1,}`: một cảnh báo `bad-coordinates` ("key 'pos' needs 2 or 3 coordinates, but 1 were given; the point is undefined") thay cho 4 lỗi TeX dây chuyền.
- `\GeoExportTikZ` nay đặt id đối tượng đang xuất làm ngữ cảnh cho thông báo (trước đó thông báo nhắc nhầm đối tượng trước, hoặc rỗng) và không báo trùng một đối tượng không tồn tại.
- Lời của `unknown-object` theo chế độ ("are undefined (nan)" / "read as 0").
- **`redefine` đã có sẵn** từ trước dưới tên `\GeoSetup{overwrite=allow|warn|error}` (mặc định `allow`), nên không thêm khóa mới; có ca kiểm thử d23. Cập nhật mục 2.3 của bảng truy vết (kế hoạch giả định chưa có).

---

## 5. Những Gì **Chưa** Làm (Trung Thực)

### 5.1. Tổng kết cuối tài liệu cho `\GeoVal` (Tác vụ 2.2c)

Không khả thi: `\GeoVal` khả triển nên không thể đếm hay phát thông điệp. Kế hoạch đã dự liệu lối này; chỉ có `\GeoValStrict` (từng điểm gọi). Ghi trong `CHANGELOG.md`.

### 5.2. Kiểm tra kiểu: chỉ hai lệnh

Đã kiểm thêm ở lượt tiếp theo: `\GeoCircle through=` (2D, d24), `\GeoTriangle points=` (d25), `type=desargues-axis` (đã cài, chưa có ca kiểm thử riêng, chỉ được bảo vệ bởi c02 không hồi quy). Chưa kiểm: `type=miquel` (nhận đường **hoặc** điểm), mặt cầu `through=` 3D, và hàng chục bộ giải khác. Đối số sai kiểu của các lệnh đó vẫn cho kết quả rác thầm lặng như trước.

### 5.3. Suy biến: không quét hết

- Gói có 38 vị trí gọi `\__fastgeo_issue:nnn { degenerate }`. Tôi đổi **11** trong số đó (cộng một chỗ vốn không có thông báo: `type=barycenter`; mục 4.1). Còn lại: 2 đã dùng `nan` từ trước; 5 vị trí "ở vô cực" dùng `1e12` (tâm đẳng phương, tâm vị tự ngoài, liên hợp điều hòa, tâm đồng dạng xoắn, tỉ số = 1) **giữ nguyên** vì `1e12` là quy ước "ở vô cực" khác với "không xác định"; các trường hợp "vector đơn vị của vector không", tam giác tiếp tuyến của tam giác vuông, Apollonius vô hạn (bán kính lưu bằng 0), tiếp tuyến chung không tồn tại, giao đường thẳng với tâm vị tự... chưa xem xét từng cái.
- Chưa có hàm chia an toàn dùng chung (`\__fastgeo_safe_div`) như kế hoạch; mỗi vị trí kiểm tra riêng. Chưa chạy `grep` toàn bộ phép chia để tìm các chỗ chia cho đại lượng có thể bằng 0.
- Ngưỡng "chéo nhau" (bình phương khoảng cách > 1e-6) vẫn tuyệt đối (Pha 3).

### 5.4. Bộ nhớ

`\GeoScopeEnd`/`\GeoClearWorkspace` làm giá trị không đọc được nhưng chưa giải phóng bộ nhớ TeX (Pha 5).

---

## 6. Ba Thay Đổi Golden Có Chủ Đích

Bộ golden bắt đúng ba khác biệt; cả ba đều **chứng minh** là do gói nay từ chối đọc thứ không tồn tại:

| Tài liệu | Khác biệt | Nguyên nhân gốc | Xử lý |
|---|---|---|---|
| `examples/vmo_2016_geometry/vmo_2016_geometry_v2.0.tex` | Từ 0 lên **1 lỗi** (PGF: `Unknown function nancm`) | Dòng 182 và 373 dùng `\GeoVal{triABC.r_circumcenter}`, thuộc tính **không tồn tại** (bán kính ngoại tiếp là `triABC.R`; chính tài liệu in `R = 4.7170`). Trước đây đọc `0`: đường tròn ngoại tiếp **bán kính 0, không bao giờ được vẽ** | Giữ nguyên tệp; ghi vào `known_broken.json`; bản sửa `tests/regression/vmo_2016_geometry_v2.0_fixed.tex` (thay bằng `R`) biên dịch sạch, 5 trang |
| `test_random_generators.tex` | Dòng "Test 8" từ PASSED thành **FAILED** (14/0 → 13/1) | Test viết `BatchP##1` trong vòng lặp ở **mức tài liệu**, nơi `##1` là chữ thường; nó đọc đối tượng tên `BatchP##1` **không bao giờ tồn tại**, đọc ra `(0,0)` nằm trong đĩa nên "đạt". Test đạt rỗng từ trước | Giữ nguyên tệp; bản sửa `test_random_generators_fixed.tex` (`##1` → `#1`) cho **14/14**: nay mới thật sự kiểm 10 điểm ngẫu nhiên nằm trong đĩa |
| `examples/feuerbach_theorem/feuerbach_theorem.tex` | 6 cảnh báo, **nội dung đổi** | Thông báo `unknown-object` nay nêu đúng đối tượng đang xuất (trước đó rỗng hoặc nhầm đối tượng) và lời "are undefined (nan)". Đầu ra PDF **không đổi** | Ghi lại golden |

Điều đáng nói: hai trong ba là **lỗi tiềm ẩn của tài liệu có sẵn trong kho** mà gói cũ che giấu bằng `0`. Đúng với mục đích của Pha 2, nhưng đồng thời là thay đổi **làm hỏng biên dịch** một ví dụ của bạn; cờ `legacy-zero=true` (hoặc sửa thuộc tính) khôi phục.

---

## 7. Hiệu Năng

Đo bằng công cụ mới `bench/compare.py` (cặp A/B xen kẽ), vì phiên này máy rất nhiễu (xem 7.2). Chi tiết ở `bench/results/phase2-before-after.md`.

| Kịch bản | Số cặp | B/A (trung vị) | Khoảng tỉ lệ từng cặp |
|---|---|---|---|
| 10 tam giác | 5 | 0,991 | 0,713 … 1,012 |
| 40 tam giác | 3 | 0,934 | 0,934 … 0,990 |
| 200 điểm + 200 đường tròn + 199 đường | 5 | 1,020 | 0,989 … 1,034 |
| VMO 2024 (nhiều `\GeoVal`) | 5 | 1,006 | 0,992 … 1,013 |
| Feuerbach | 5 | 0,922 | 0,764 … 1,891 |
| `\GeoOptimize` | 3 | 0,888 | 0,640 … 2,326 |

**Không thấy chậm đi** (thay đổi lớn nhất có độ phân tán chặt là B4: +2,0%). Số ký tự pool tăng đúng 1.390 (0,14%): hàm và thông điệp mới. `\GeoOptimize` **không đo được tin cậy** (khoảng tỉ lệ 0,64 đến 2,33); ghi nhận chứ không kết luận.

### 7.1. Lần đo không xen kẽ đầu tiên không dùng được

Chạy hết A rồi hết B cho tỉ lệ 1,12; 1,56; 1,15; 1,00; 1,00; **0,49**: cùng một đường mã, cả hai phía của 1. Đây là nhiễu máy; giữ lại trong tài liệu như bằng chứng, **không** dùng làm kết luận.

### 7.2. Nhiễu phiên này

Số tuyệt đối cao hơn Pha 1 từ 2 đến 3 lần (ví dụ `\GeoOptimize` 20 s ở Pha 1, 58 đến 65 s ở đây). Tiến trình đáng chú ý khi tôi kiểm tra: `MsMpEng` (Windows Defender) và `SearchIndexer` có thời gian CPU tích lũy lớn; **không chứng minh** đó là nguyên nhân (mỗi lần biên dịch tạo nhiều tệp nhỏ trong thư mục tạm, dễ bị quét).

---

## 8. Việc Còn Lại Và Gợi Ý

1. **Commit** Pha 2 (chưa làm, quyết định của bạn). Gợi ý: một commit cho `fastgeo.sty` + `CHANGELOG.md`, một commit cho kiểm thử/golden/công cụ.
2. **Quyết định về `vmo_2016_geometry_v2.0.tex`:** hiện nó biên dịch với 1 lỗi. Hai lựa chọn: (a) sửa tệp (thay `r_circumcenter` bằng `R`), hoặc (b) thêm `\GeoSetup{legacy-zero=true}`. Tôi **không** sửa vì đó là tệp của bạn.
3. **Cập nhật sổ tay** cho `\GeoValStrict`, `\GeoValCheck`, `legacy-zero`, `skew=`, các thông điệp mới (Pha 9).
4. **Mở rộng kiểm tra kiểu** (5.2) và **quét suy biến** (5.3): có thể làm tiếp trong Pha 4 khi sửa từng bộ giải.
5. Pha 3 (ngưỡng tương đối) vẫn còn: ngưỡng "chéo nhau" tuyệt đối, và các mục `NEW` đã ghi.

---

## 9. Hạn Chế Của Báo Cáo Này

- Chưa kiểm tra mọi đường mã dùng `\__fastgeo_fp_ref` với đối tượng không tồn tại; bằng chứng là bộ kiểm thử (723 kiểm tra) và 60 tài liệu: chỉ một trường hợp lộ ra (tâm quay mặc định, đã xử lý bằng quy tắc "id trống đọc là 0"). Một đường mã chưa được kiểm có thể vẫn đọc đối tượng không tồn tại và nay ra `nan` thay vì `0`.
- `nan` chảy qua mọi phép tính, nhưng tôi chưa thử từng lệnh với một điểm `nan` làm đầu vào (chỉ trung điểm, đường tròn, đường tròn qua ba điểm, các vị từ, `\GeoPrint`, `\GeoExportTikZ`).
- Số đo hiệu năng bị nhiễu; kết luận "không chậm đi" dựa trên các cặp xen kẽ có độ phân tán hẹp (B4, VMO 2024) và các cặp có trung vị gần 1 ở chỗ còn lại; `\GeoOptimize` thì không kết luận được.
- Tôi chưa chạy lại `lualatex`/`xelatex` cho toàn bộ golden (chỉ bộ kiểm thử số học và `l3build`).

## Bổ sung cuối Pha 2

- `\__fastgeo_store_triangle_fp` lưu R và r bằng 0 khi diện tích là nan (do toán tử `? :`); đã sửa để diện tích nan cho R, r nan.
- `tests/selftest/selftest.tex` dùng `pos={1,}` để cố ý gây lỗi; sau Pha 2 đó chỉ còn là cảnh báo nên selftest của bộ kiểm thử báo hỏng. Đã đổi sang một lỗi gói có chủ đích (`on-error=error` + `\GeoValCheck`); selftest xanh trên cả gói Pha 1 và Pha 2.
- Kiểm tra cuối: `qa.py run` 691/44/0 trên 3 engine, `golden.py check` 60 tài liệu giống hệt, `l3build check` 6 xanh, `lint_messages` sạch, `selftest` xanh. Red-first: d24, d25 thất bại trên gói Pha 1 (2 kiểm tra mỗi ca).
- Vẫn chưa làm: rà các vị trí suy biến còn lại và 109 `p_zero:N`, hàm chia an toàn dùng chung (hoãn sang Pha 3, cùng ngưỡng tuyệt đối).
