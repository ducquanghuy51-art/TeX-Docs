# Báo Cáo Thực Thi Pha 1: Vá Nhanh, Đòn Bẩy Cao

- **Căn cứ:** Pha 1 của [`fix_evaluation_03_backend_strengths_weaknesses.md`](fix_evaluation_03_backend_strengths_weaknesses.md) và nền kiểm thử của [`phase0_report.md`](phase0_report.md). Viết tắt **ĐG-03** là [`evaluation_03_backend_strengths_weaknesses.md`](evaluation_03_backend_strengths_weaknesses.md).
- **Ngày thực thi:** 10/11/2026, cùng máy và TeX Live 2025 như Pha 0.
- **Điểm khôi phục:** commit `84a7c78` (trạng thái trước Pha 1). Mọi thay đổi của Pha 1 **chưa được commit**; chúng nằm trong cây làm việc (xem mục 7).
- **Phương pháp:** mỗi tác vụ làm theo kiểu *đỏ trước, xanh sau*: viết hoặc chạy ca kiểm thử trên bản gói ở `84a7c78` (phải thất bại), rồi sửa, rồi chạy lại (phải qua). Bản gói cũ được giữ làm tệp tham chiếu `--sty` để chứng minh các ca thật sự bắt được lỗi.

---

## 1. Kết Luận Ngắn

Cả năm tác vụ đã xong. Số liệu bộ kiểm thử trước và sau:

| Chỉ số | Trước Pha 1 (Pha 0) | Sau Pha 1 |
|---|---|---|
| Kiểm tra số học | 426 PASS, 61 XFAIL, 0 FAIL (487 kiểm tra) | **607 PASS, 59 XFAIL, 0 FAIL** (666 kiểm tra) |
| Ba engine (`pdflatex`, `xelatex`, `lualatex`) | 399/58/0 (28 ca) | **607/59/0 giống hệt cả ba** |
| Golden (58 tài liệu, văn bản + ảnh từng trang) | 52 sạch, 6 hỏng | **54 sạch**, 4 hỏng; mọi tài liệu cũ **giống hệt** |
| `l3build check` | 4 kiểm thử × 3 engine | **5 × 3, xanh** |
| Hiệu năng (cùng phiên, trước và sau liền nhau) | n/a | **Không đổi** (|Δ| ≤ 1%; B4 đo lại xen kẽ cũng không đổi) |
| Bản vá thay đổi đầu ra của tài liệu nào trong kho? | n/a | **Không**, ngoài hai tài liệu `test_diag`, `test_labels_ok` nay hết lỗi |

### 1.1. Đối chiếu tiêu chí chấp nhận

| Tác vụ | Tiêu chí trong kế hoạch | Kết quả |
|---|---|---|
| **1.1** Cramer tương đối | Giao điểm ở tỉ lệ 10⁻⁷ ra đúng; 47/47 tài liệu giữ nguyên; 3×3 và tâm ngoại tiếp kiểm riêng trước khi vá | **Đạt.** Cả ba vị trí vá và có ca kiểm riêng (`scale3d`): 10 + 22 kiểm tra XFAIL chuyển XPASS; 58/58 tài liệu giữ nguyên |
| **1.2** Bỏ `+ 1` | `\GeoIfCollinear` tỉ lệ nhỏ trả đúng | **Đạt**, mở rộng sang `\GeoIfParallel`, `\GeoIfPerpendicular`; phát hiện thêm **vị trí thứ tư** (`\GeoIfConcurrent`) **không** vá được theo cùng cách (mục 4.2) |
| **1.3** Thông điệp thiếu | `test_diag`, `test_labels_ok` biên dịch; kiểm tra tự động chống tái phát | **Đạt.** Còn tìm thấy thông điệp thứ hai chưa khai báo (`missing-key`); kiểm tra tự động là `qa/lint_messages.py`, gắn vào `qa.py run` |
| **1.4** Bí danh `.d` | `\GeoVal{Pl.d}` = −3; `\GeoVal{K.d}` vẫn = 2r | **Đạt**; thêm `.diam`, `.diameter` |
| **1.5** `\GeoNum` | `\GeoCalc{1+2}` → 3; đúng với số âm | **Đạt**, cả hai: `\GeoNum` đánh giá biểu thức (tương thích ngược với tham chiếu) và `\GeoCalc` mới |

---

## 2. Thay Đổi Trong `fastgeo.sty`

`git diff` báo +103/−9 dòng, 10 vùng. Không thay đổi nào khác.

### 2.1. Tác vụ 1.1: ngưỡng tương đối cho ba bộ giải

| Vị trí | Trước | Sau |
|---|---|---|
| `\__fastgeo_cramer_twod:nnnnnnNN` (~dòng 1608) | `abs(det) < 1e-12` | `abs(det) <= 1e-12 * ( abs((#1)*(#5)) + abs((#2)*(#4)) )` |
| `\__fastgeo_cramer_threed_rowc:nnnn` (~dòng 1659) | `abs(det) < 1e-12` | `abs(det) <= 1e-12 * \|u\| \|v\| \|w\|` (tích chuẩn ba hàng; chặn Hadamard) |
| `\__fastgeo_cmd_circumcenter:nnnnn` (~dòng 17276) | `abs(det) < 1e-12` | `abs(det) <= 1e-12 * 2 \|AB\| \|AC\|` |

Bộ 2×2 được gọi từ 25 nơi (giao điểm, đường tròn qua ba điểm, trục/tâm đẳng phương, tâm vị tự...). `\GeoOrthocenter` dùng chung hàm tâm ngoại tiếp nên được sửa theo. Kế hoạch dặn "kiểm tra từng nơi trước khi vá" cho bộ 3×3 và tâm ngoại tiếp; cả ba vị trí đều có ca kiểm riêng chạy **đỏ** trước khi vá (mục 3.1).

### 2.2. Tác vụ 1.2: bỏ `+ 1` (3 hàm)

`\GeoIfCollinear`, `\GeoIfParallel`, `\GeoIfPerpendicular`: `1e-9 * ( t + 1 )` → `1e-9 * t`. Dung sai nay là **góc** khoảng 10⁻⁹ rad, không còn tuyệt đối 10⁻⁹ khi vectơ nhỏ.

### 2.3. Tác vụ 1.3: hai thông điệp

Thêm `\msg_new:nnn { fastgeo } { undefined-point }` và `{ missing-key }` (câu chữ: "key 'in' is required for the spieker circle.").

### 2.4. Tác vụ 1.4: `.d`

`\__fastgeo_val_strip_dot:w`: `.diam`, `.diameter` luôn là 2r; `.d` trả thuộc tính `d` đã lưu **nếu đối tượng có**, nếu không mới là 2r.

### 2.5. Tác vụ 1.5: `\GeoNum` và `\GeoCalc`

- `\GeoCalc{<biểu thức>}` = `\fp_eval:n`, khả triển.
- `\GeoNum{<đối số>}`: coi là **tham chiếu** nếu đối tượng có thuộc tính đó (hoặc `.d/.diam/.diameter` với đối tượng có bán kính r), ngược lại **đánh giá biểu thức**. Tham chiếu hoạt động như cũ.

---

## 3. Bằng Chứng

### 3.1. Đỏ trước, xanh sau

| Thay đổi | Ca kiểm thử | Trên bản `84a7c78` | Sau khi sửa |
|---|---|---|---|
| 1.1, bộ 2×2 | `scale_m7/m9`: `inter_x/y`, `circ3_r/cx/cy` | 10 FAIL | 10 XPASS (rồi gỡ xfail) |
| 1.1, bộ 3×3 | `scale3d_m5/m7/m9`: `sph4_*` (mặt cầu qua 4 điểm, tâm lệch gốc) | 12 FAIL | 12 PASS |
| 1.1, tâm ngoại tiếp | `scale3d_m7/m9`: `ccp_*`, `ortho_*` | 10 FAIL | 10 PASS |
| 1.2 | `scale_m5/m7/m9`: `col_noncollinear`, `par_no`, `perp_no` | 9 FAIL | 9 PASS |
| 1.3 | `d16` (thiếu khóa): 2 lỗi cứng; `d10` | FAIL | PASS / XPASS |
| 1.4 | `d11`: `plane_d`, `circle_diameter`, `circle_diam` | 3 FAIL | 6 PASS |
| 1.5 | `d12`: 11 trong 14 kiểm tra | 11 FAIL | 14 PASS |

Cả ba ca `scale3d` dùng tâm lệch gốc ((2s, 3s, 5s)...) để kết quả "đặt về 0" không trùng đáp án (bài học Pha 0).

### 3.2. Không hồi quy

- **Golden:** 58 tài liệu, văn bản và ảnh từng trang **giống hệt** bản ghi Pha 0, sau mỗi tác vụ và sau cùng. Ngoại lệ có chủ đích: `test_diag`, `test_labels_ok` nay biên dịch với 0 lỗi (trang in ra **giống hệt** bản Pha 0, chỉ số lỗi 16 → 0 và 16 cảnh báo; hai tệp bị khỏi danh sách hỏng).
- **Sổ tay và showcase:** biên dịch bản cũ và bản mới, văn bản PDF của `fastgeo-manual.pdf` (105 trang) và `fastgeo-showcase.pdf` (6 trang) **giống hệt**.
- **Ba engine:** 607/59/0 trên `pdflatex`, `xelatex`, `lualatex`.

### 3.3. Hiệu năng

Cặp "trước/sau" chạy liền nhau cùng phiên (3 lần mỗi kịch bản, trung vị), chi tiết ở `bench/results/phase1-before-after.md`:

| Kịch bản | Trước (s) | Sau (s) | Đổi |
|---|---|---|---|
| 10 tam giác | 3,79 | 3,79 | −0,1% |
| 40 tam giác | 14,19 | 14,23 | +0,2% |
| `\GeoOptimize` 30 bước | 20,45 | 20,48 | +0,1% |
| 200 điểm + 200 đường tròn + 199 đường | 1,86 | 1,96 | +5,1% lần đầu; đo lại xen kẽ 3 cặp: 1,87–1,89 trước, 1,86–1,88 sau, **không đổi** |
| VMO 2024 | 2,18 | 2,16 | −0,9% |
| Feuerbach | 5,48 | 5,47 | −0,1% |

Số ký tự string pool tăng đúng 258 (hai thông điệp và hàm phụ mới): 0,02% ở kịch bản lớn nhất.

**Số tuyệt đối trong phiên này thấp hơn khoảng 3 lần** so với baseline Pha 0 (40 tam giác: 14 s so với 45 s). Đây là biến thiên giữa các phiên đã được cảnh báo ở Pha 0 và là lý do chỉ so sánh cặp cùng phiên.

---

## 4. Phát Hiện Mới Trong Pha 1

### 4.1. Một thông điệp thứ hai chưa khai báo: `missing-key` (không có trong kế hoạch)

Kế hoạch chỉ nhắc `undefined-point`. Quét toàn tệp phát hiện `missing-key` cũng được dùng hai lần (`\GeoCircle{type=spieker}` và `type=brocard` khi thiếu `in=`) mà chưa khai báo, tức một lỗi cứng `Unknown message` khác. Đã khai báo và có ca `d16`. Kiểm tra tự động `qa/lint_messages.py` giờ chặn cả lớp lỗi này (xác nhận: trên bản `84a7c78` nó báo hai thông điệp thiếu và thoát mã 1).

### 4.2. Vị trí thứ tư của "`+ 1`": `\GeoIfConcurrent` **không** vá được bằng cách đó

Ngoài ba hàm trong kế hoạch, `\GeoIfConcurrent` (~dòng 14311) có cùng mẫu `1e-9 * (t + 1)`. Tôi **không vá** vì định thức ở đó gộp cả hệ số tự do `c` (có thứ nguyên độ dài) còn `t` chỉ là tích chuẩn các pháp tuyến, nên bỏ `+ 1` không cho một dung sai tương đối đúng nghĩa; cần thiết kế riêng. Thử nghiệm cho thấy kết quả **không đơn điệu theo tỉ lệ**: hàm trả "đồng quy" sai cho ba đường không đồng quy ở s = 10⁻³, đúng ở 10⁻⁵ và 10⁻⁷ và 10⁻⁹ (lý do chưa truy). Đã ghi `XFAIL` ở `scale_m3`, thuộc Pha 3.

### 4.3. `\GeoPlane{through=}` suy biến **không báo gì** ở tỉ lệ ≤ 10⁻⁵ (mới, chưa có trong ĐG-03)

Mặt phẳng qua ba điểm cỡ 10⁻⁵ cho `a = b = c = 0` mà không có cảnh báo nào, rồi gây 28 lỗi TeX ở các lệnh sau (giao tuyến hai mặt phẳng). Nguyên nhân (đọc mã, khớp với số liệu): `\__fastgeo_normalize_quad:nnnn` dùng ngưỡng tuyệt đối `1e-10`. Thuộc Pha 3; 11 kiểm tra `XFAIL` gắn nhãn `NEW`.

Kèm theo: hệ số mặt phẳng được **nhân về số nguyên** (mặt phẳng z = 10⁻³ lưu thành `1000 z − 1 = 0`), nên vectơ chỉ phương của `intersection-of` **không phải vectơ đơn vị** (ở s = 10⁻³ độ lớn 5·10⁵). Đây là thiết kế, không phải lỗi, nhưng không có trong tài liệu; kiểm thử của tôi ban đầu giả định sai điều này.

### 4.3b. Hai tệp thử hỏng có lỗi do chính chúng

Cả 16 cảnh báo `undefined-point` của `test_diag.tex` và `test_labels_ok.tex` đến từ đoạn gỡ lỗi trong chính hai tệp (`\clist_map_inline:Nn ... {##1}` ở mức tài liệu, nên tên điểm là chuỗi `##1` chứ không phải tên điểm). Gói báo đúng: "point ##1 not defined". Hai tài liệu nay biên dịch; trang in ra không đổi.

### 4.4. Ghi nhận ngoài Pha 1

- **Sổ tay `fastgeo-manual.tex` biên dịch bằng `pdflatex` cho 426 dòng `!`** (`Invalid UTF-8 byte sequence ... \lst@EC`, trong các khối `listings` tiếng Việt) **ở cả bản trước và sau**, văn bản giống hệt. Có thể bạn biên dịch sổ tay bằng engine khác (XeTeX/LuaTeX); tôi chưa thử. Không liên quan đến Pha 1.
- **`lualatex` chạy bộ QA 80 s ở Pha 0 nhưng 7,7 s lúc này:** lần đầu là do cache font lạnh. Ghi chú 4.6 của báo cáo Pha 0 được giải quyết.
- `\GeoVal{x}^2` với x âm vẫn cho −(x²): `\GeoCalc` không "sửa" điều đó, chỉ cung cấp dạng biểu thức rõ ràng. Tác vụ 7.1 sẽ xử lý.

---

## 5. Quyết Định Và Lệch So Với Kế Hoạch

| Quyết định | Lý do |
|---|---|
| Vá cả ba vị trí Cramer (2×2, 3×3, tâm ngoại tiếp) | Kế hoạch nói "kiểm tra từng nơi trước khi vá". Đã viết ca kiểm trước (đỏ), rồi vá |
| Không vá `\GeoIfConcurrent`, `normalize_quad`, `\GeoTriangle`, `\GeoIfConcyclic` | Cơ chế khác hoặc cần thiết kế; thuộc Pha 3. Được đăng ký là `XFAIL` với nhãn rõ, không bị "giấu" |
| `\GeoNum`: lai tham chiếu và biểu thức | Giữ tương thích ngược (tham chiếu vẫn chạy), sửa lỗi. Phương án thay thế của kế hoạch (chỉ thêm `\GeoCalc`) cũng được thực hiện |
| `.d`: giữ làm bí danh đường kính khi đối tượng **không** có `d` | Tương thích ngược với tài liệu dùng `K.d` cho đường tròn |
| Không cập nhật sổ tay | `\GeoCalc`, `.diam`, hai thông điệp mới vẫn chưa có trong `fastgeo-manual.tex` (Pha 9). Chỉ có `CHANGELOG.md` |
| Không đổi số phiên bản trong `\ProvidesExplPackage` | Thuộc Tác vụ 6.3 |
| **Không commit** | Bạn chưa yêu cầu; kế hoạch ghi "một commit mỗi tác vụ" như danh sách kiểm tra, nhưng tôi coi commit là quyết định của bạn |
| Tạo `CHANGELOG.md` và ghi chú nâng cấp | Danh sách kiểm tra mục 6 của kế hoạch yêu cầu khi đổi hành vi nhìn thấy được |

---

## 6. Hạn Chế (Trung Thực)

1. **Không có bằng chứng về độ tối ưu của hằng số `1e-12`/`1e-9`.** Chúng giữ nguyên từ mã gốc, chỉ chuyển từ tuyệt đối sang tương đối. Ở cấu hình cỡ đơn vị kết quả giống hệt (58 tài liệu); tôi **không** nghiên cứu hệ gần suy biến thật (ví dụ hai đường chỉ lệch góc 10⁻¹¹ rad) xem có nên là "song song" hay không.
2. **Kiểm thử tỉ lệ chỉ phủ các cấu hình đã chọn.** Tỉ lệ 10⁻³ … 10⁹ đúng ở 8 cấu hình; chưa thử hệ số rất khác nhau trong một hệ (ví dụ một đường dài 10⁹ cắt một đường dài 10⁻⁹).
3. **`\GeoNum` dựa vào kiểm tra tồn tại thuộc tính để phân biệt tham chiếu với biểu thức.** `\GeoNum{A.zzz}` (đối tượng `A` có nhưng thuộc tính sai) giờ bị coi là biểu thức và gây lỗi `fp` thay vì trả 0; không có ca thử cho điều này.
4. **Bộ giải 25 nơi gọi Cramer 2×2** chỉ được kiểm chứng bằng bộ QA và golden; tôi không viết ca riêng cho từng lệnh trong số 25.
5. **Chưa cập nhật tài liệu hướng dẫn** (sổ tay) nên `\GeoCalc` và `.diam` chưa "có thật" với người dùng đọc sổ tay.
6. **`l3build` kiểm câu chữ thông điệp bằng cách khớp nhật ký chính xác:** nếu đổi lời thông điệp, kiểm thử sẽ cần `l3build save` có chủ đích (đúng ý định).

---

## 7. Việc Nên Làm Tiếp

1. **Commit** các thay đổi của Pha 1. Gợi ý chia 2 commit: (a) sửa `fastgeo.sty` + `CHANGELOG.md`, (b) kiểm thử và công cụ. Hoặc từng tác vụ riêng như kế hoạch.
2. **Pha 2** (mô hình lỗi thống nhất) cần thử nghiệm mẫu cho `nan` trước (báo cáo Pha 0, mục 4.4).
3. **Bổ sung vào Pha 3** ba mục mới của báo cáo này: `normalize_quad` (4.3), `\GeoIfConcurrent` (4.2), và `\GeoPlane` suy biến im lặng.
4. Cập nhật sổ tay cho `\GeoCalc`, `\GeoNum`, `.diam/.diameter`, thông điệp mới (Pha 9).
