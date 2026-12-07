# Kế Hoạch Cải Thiện Toàn Diện `fastgeo.sty`: Nhanh, Chính Xác, Dễ Bảo Trì, Dễ Phát Triển

- **Căn cứ:** [`evaluation_03_backend_strengths_weaknesses.md`](evaluation_03_backend_strengths_weaknesses.md) (sau đây viết tắt **ĐG-03**), gồm 13 vòng thử nghiệm, 36 lỗi/giới hạn đánh số (#1–#36) và các nhận định ở mục 2–4.
- **Đối tượng sửa:** [`fastgeo.sty`](../fastgeo.sty) (18.874 dòng `expl3`), bộ tài liệu [`fastgeo-manual.tex`](../fastgeo-manual.tex) và hạ tầng kiểm thử.
- **Ngày lập:** 10/11/2026
- **Trạng thái:** **Kế hoạch, chưa thực thi.** Tôi chưa sửa `fastgeo.sty` trong kho. Hai bản vá một dòng ở ĐG-03 mục 18 chỉ được chạy thử trên bản sao tạm.

---

## 0. Cách Đọc Tài Liệu Này

### 0.1. Ba mục tiêu và cách đo

| Mục tiêu | Hiện trạng đã đo (ĐG-03) | Mục tiêu đề xuất | Cách xác nhận |
|---|---|---|---|
| **Nhanh** | ≈0,5–0,75 s mỗi `\GeoTriangle` đầy đủ (mục 2.3); `\GeoOptimize` 59 s cho bài đơn giản (#11) | Giảm ≥5 lần cho `\GeoTriangle` điển hình; `\GeoOptimize` ≤ 10 s cho cùng bài | Bộ đo hiệu năng ở Pha 0 (`bench/`), chạy trước và sau mỗi pha |
| **Chính xác / đáng tin** | Lõi đúng ~10⁻¹⁴–10⁻¹⁵ ở tỉ lệ thường (khoảng 40 định lý, mục 8–15 ĐG-03); sai thầm lặng ở dữ liệu nhỏ, đầu vào suy biến, sai kiểu (họ lỗi #1–5, 17–21, 25, 27, 31–35) | **Không còn kết quả sai thầm lặng**: mọi suy biến phải ra `nan` kèm thông điệp có ngữ cảnh; kết quả đúng ở tỉ lệ 10⁻⁹…10⁹ | Bộ kiểm thử tỉ lệ (`tests/scale/`) và bộ kiểm thử suy biến (`tests/degenerate/`) |
| **Dễ bảo trì, phát triển** | Một tệp 18,9k dòng; 6 tệp `.bak`; 5/14 `test_*.tex` không biên dịch; 83/103 lệnh vắng sổ tay (#19, #36, mục 4.5) | Tách module ≤ 1.500 dòng/tệp; `l3build` chạy trong một lệnh; mọi lệnh công khai có tài liệu và ít nhất một kiểm thử | `l3build check` xanh; bảng độ phủ lệnh–kiểm thử–tài liệu đạt 100% |

> **Lưu ý trung thực về các mục tiêu số.** "Giảm ≥5 lần", "≥1.000 tam giác trong `pool_size` mặc định", "`\GeoOptimize` ≤ 10 s" là **mục tiêu đề xuất**. Tôi chưa profile từng hàm, nên chưa biết chúng khả thi tới đâu. Pha 0 và Pha 5 có bước đo trước khi cam kết; nếu đo cho thấy không khả thi thì điều chỉnh mục tiêu, không ép mã chạy theo con số.

### 0.2. Nguyên tắc xuyên suốt

1. **Đo trước, sửa sau.** Không tối ưu hiệu năng khi chưa có số liệu cơ sở và bộ hồi quy.
2. **Một thay đổi, một kiểm thử.** Mỗi tác vụ có tiêu chí chấp nhận cụ thể (lệnh biên dịch + kết quả mong đợi).
3. **Không phá tương thích ngược khi chưa cần.** Hành vi cũ có thể sai (ví dụ trả `0`), nhưng tài liệu người dùng đã dựa vào nó. Mọi thay đổi hành vi có thể nhìn thấy được đi kèm một tùy chọn `legacy` hoặc mục ghi chú nâng cấp (xem Tác vụ 2.1 và 10.3).
4. **Sửa gốc rễ trước, sửa từng ca sau.** ĐG-03 mục 17–18 cho thấy hai thay đổi một dòng giải quyết hai nhóm lỗi. Ưu tiên các điểm có đòn bẩy cao.
5. **Phân biệt hai loại lỗi** (ĐG-03 mục 18.4): *(i) ngưỡng sai* thì vá bằng ngưỡng tương đối; *(ii) thuật toán không phủ hết cấu hình* (`ppl` ∥, `ppc`) thì phải viết lại thuật toán, không vá ngưỡng.

### 0.3. Quy tắc an toàn khi sửa mã `expl3` (cho người hoặc tác tử thực thi)

Các quy tắc này lặp lại tinh thần của [`fix_evaluation_01.md`](fix_evaluation_01.md), bổ sung theo bài học của ĐG-03:

1. **Làm việc trên nhánh riêng và một tác vụ mỗi lần.** Đọc 30–50 dòng quanh vị trí trước khi sửa. Không sửa nhiều vùng xa nhau trong một lần.
2. **Không dùng biến chưa khai báo.** Mọi biến `\l__fastgeo_*` phải có `\fp_new:N`, `\tl_new:N`, `\int_new:N`, v.v.
3. **Cẩn thận chữ ký điều kiện `expl3`:** `\tl_if_empty:NTF` nhận hai nhánh; `NT` và `NF` chỉ nhận một. (ĐG-03 mục 11.2 #17 nghi lỗi Monge xuất phát từ việc gọi `\clist_if_empty:NT` với ba đối số.)
4. **Đếm cân bằng `{ }` sau mỗi sửa.**
5. **Chạy lại bộ hồi quy** (Pha 0) sau mỗi tác vụ; không gộp nhiều tác vụ rồi mới chạy.
6. **Không dùng `\cs_undefine:c` để "dọn bộ nhớ" mà không đo:** `\cs_undefine:c` không trả lại string pool (tên đã vào bảng băm). Chi tiết ở Pha 5.
7. **Khi viết kiểm thử, bọc giá trị âm khi dùng trong `\fp_eval:n`:** `(\GeoVal{x})^2`, không `\GeoVal{x}^2` (ĐG-03 #14, #32).

---

## 1. Tổng Quan Lộ Trình

| Pha | Tên | Mục tiêu chính | Phụ thuộc | Ước lượng công sức* | Rủi ro |
|---|---|---|---|---|---|
| **0** | Nền móng kiểm thử và đo lường | Có bộ hồi quy tự động và số liệu cơ sở | — | 3–5 ngày | Thấp |
| **1** | Vá nhanh, đòn bẩy cao | Hai bản vá ngưỡng, thông điệp thiếu, bí danh `.d`, `\GeoNum` | 0 | 1–2 ngày | Thấp |
| **2** | Mô hình lỗi thống nhất | Giá trị "không xác định" (`nan`), kiểm tra kiểu, chính sách `on-error` | 0, 1 | 4–6 ngày | Trung bình (đổi hành vi) |
| **3** | Độ bền số học | Ngưỡng tương đối toàn gói, khóa `tol`, chuẩn hóa tỉ lệ | 0, 2 | 4–6 ngày | Trung bình |
| **4** | Sửa thuật toán | `ppl` ∥, `ppc`, Monge+`through`, Newton, skew, trọng số 0 | 0, 2 | 5–8 ngày | Trung bình |
| **5** | Hiệu năng và bộ nhớ | Tạo đối tượng lười, lưu trữ gọn, dọn dẹp thật, `\GeoOptimize` nhanh | 0 (bắt buộc), 2 | 8–15 ngày | **Cao** (đụng kiến trúc lưu trữ) |
| **6** | Kiến trúc và bảo trì | Tách module, `l3build`, phiên bản, loại `.bak` | 0 | 5–8 ngày | Trung bình |
| **7** | Công thái học API | Thống nhất khóa, `\GeoVal` an toàn với số âm, `-0` | 2 | 3–5 ngày | Thấp–trung bình |
| **8** | Dạng đại số (surd/frac) | Nhận dạng `a + b√n`, kiểm tra ngược | 3 | 4–6 ngày | Trung bình |
| **9** | Tài liệu và độ phủ | Phủ 83 lệnh còn thiếu, bảng tham chiếu tự sinh | 6 | 5–8 ngày | Thấp |
| **10** | Phát hành và bảo đảm chất lượng | Kiểm thử đa engine, đối chiếu ví dụ VMO, phát hành có phiên bản | tất cả | 3–4 ngày | Thấp |

\* *Ước lượng công sức là cảm nhận tương đối của một người quen `expl3`, **không** phải kết quả đo. Dùng để xếp thứ tự, không phải cam kết tiến độ.*

**Thứ tự thực thi khuyến nghị:** `0 → 1 → 2 → 3 → 4`, rồi `6` có thể song song với `5` (nếu dùng hai người, xem 11), `7`, `8`, `9`, `10`. **Không bắt đầu Pha 5 trước khi hoàn thành Pha 0**, vì đó là pha đổi kiến trúc dễ gây hồi quy nhất.

---

## Pha 0: Nền Móng Kiểm Thử Và Đo Lường

**Lý do:** ĐG-03 #36 cho thấy 5/14 tệp thử không biên dịch mà không ai biết. Mọi pha sau cần thước đo.

### 0.1. Thiết lập `l3build` và cấu trúc thư mục

- **Việc làm:** tạo `build.lua` ở thư mục gốc, cấu trúc đề xuất:

```
GeoCompute/
├── build.lua
├── fastgeo.dtx hoặc fastgeo.sty + fastgeo-*.code.tex   (xem Pha 6)
├── testfiles/                 # *.lvt + *.tlg (kết quả chuẩn)
├── bench/                     # đo hiệu năng
├── tests/scale/               # kiểm thử tỉ lệ
├── tests/degenerate/          # kiểm thử suy biến
├── examples/                  # giữ nguyên
└── evaluation/
```

- **Tiêu chí chấp nhận:** `l3build check` chạy được trên một kiểm thử mẫu và báo xanh.

### 0.2. Bộ hồi quy "đầu ra trước khi sửa" (golden)

- **Việc làm:** dựa trên phương pháp của ĐG-03 mục 19: biên dịch **tất cả** 39 ví dụ trong `examples/` và các tệp `test_*.tex` biên dịch được (9/14), lưu văn bản PDF (`pdftotext`) làm đầu ra chuẩn. Đây là *bộ hồi quy tối thiểu có sẵn ngay*.
- **Lệnh mẫu** (Git Bash, đã dùng ở ĐG-03 vòng 13):

```bash
for f in examples/*/*.tex test_*.tex; do
  b=$(basename "$f" .tex)
  sed 's#\.\./\.\./fastgeo#fastgeo#g' "$f" > "$WORK/$b.tex"
  (cd "$WORK" && pdflatex -interaction=nonstopmode "$b.tex" >"o_$b.txt" 2>&1; pdftotext "$b.pdf" "$b.out")
done
```

- **Hạn chế đã biết (ĐG-03 mục 19.1):** so văn bản PDF **không** thấy khác biệt vị trí vẽ TikZ. **Việc bổ sung:** thêm bước so sánh hình ảnh (ví dụ rasterize bằng `pdftoppm -r 72` rồi so mức độ khác biệt điểm ảnh) cho một tập ví dụ có hình. Nếu chưa làm được, ghi rõ giới hạn khi báo kết quả.
- **Tiêu chí chấp nhận:** script chạy đầu-cuối trên bản `fastgeo.sty` hiện tại và tạo thư mục golden; chạy lại không đổi (xác định, không ngẫu nhiên).

### 0.3. Sửa hoặc loại bỏ các tệp thử hỏng (ĐG-03 #36, mục 19.2)

| Tệp | Hiện trạng | Việc làm |
|---|---|---|
| `test_cmd_gen.tex`, `test_labels.tex`, `test_uv.tex` | `\node`/`\coordinate` ngoài `tikzpicture`, một tệp thiếu `\usepackage{tikz}` | Sửa tệp (bọc `tikzpicture`, nạp `tikz`) hoặc chuyển vào `scratch/` (ngoài bộ kiểm thử) |
| `test_diag.tex`, `test_labels_ok.tex` | Dính lỗi `undefined-point` (ĐG-03 #35) | Sẽ xanh sau Tác vụ 1.3; giữ làm ca kiểm thử hồi quy |
| `test_line61.tex` | Không in chữ | Thêm một dòng in giá trị để kiểm thử có đầu ra |

### 0.4. Bộ kiểm thử tỉ lệ và suy biến (nhóm "chấm điểm" cho Pha 1–4)

Chuyển các thử nghiệm của ĐG-03 thành tệp `.lvt` có **kết quả mong đợi tính độc lập (Python hoặc công thức)**. Danh sách khởi đầu:

| Nhóm | Ca thử | Nguồn ĐG-03 | Kết quả mong đợi |
|---|---|---|---|
| Tỉ lệ | Giao hai đường ở tỉ lệ 10⁻⁷ | mục 17.1 | (5·10⁻⁸; 5·10⁻⁸) |
| Tỉ lệ | Tam giác 3-4-5 thu nhỏ 10⁻⁷, `R`, `r`, diện tích | #1 | R = 2,5·10⁻⁷, r = 10⁻⁷, không cảnh báo collinear |
| Tỉ lệ | `\GeoIfCollinear` (0,0), (10⁻⁷,0), (0,10⁻⁷) | #2 | *không* thẳng hàng |
| Tỉ lệ | `\GeoIfConcyclic` 4 điểm trên đường tròn bán kính 10⁻⁶ | #4 | đồng viên |
| Tỉ lệ | Tam giác tọa độ ~10⁶ (có sẵn ở mục 2.1) | mục 2.1 | khớp `Fraction` tới ≥14 chữ số |
| Suy biến | Giao hai đường song song | #21 | `nan` + thông điệp |
| Suy biến | Trọng số barycenter tổng 0 | #25 | `nan` + thông điệp, **không** lỗi cứng |
| Suy biến | Đường thẳng chéo nhau ở 3D | #27 | `nan` + thông điệp |
| Sai kiểu | `type=newton` với 4 đường thẳng | #20 | thông điệp lỗi kiểu, không rác |
| Thiếu | `\GeoVal{Nope.x}` | #6 | theo chính sách `on-error` (Pha 2) |
| Đúng chuẩn | Euler, Feuerbach, Simson, Steiner, Schiffler, Miquel, Desargues, Newton–Gauss, Droz-Farny, Pascal, Monge (`circles=`), Soddy, Pappus, điều hòa, phương tích | mục 8–13 ĐG-03 | giá trị đã đối chiếu trong ĐG-03 |
| Thuật toán | `ppl` ∥ AB, `ppc` (3 cấu hình), Monge `through=` | #31, #33, #17 | nghiệm đã tính bằng Python ở ĐG-03 |

> **Các ca của nhóm "Thuật toán" và "Suy biến" ban đầu sẽ đỏ.** Đó là chủ ý: chúng là kiểm thử thất bại *được ghi nhận* (`expected failure`), chuyển sang xanh khi tác vụ tương ứng ở Pha 2–4 hoàn thành.

### 0.5. Bộ đo hiệu năng (`bench/`)

Đo hai đại lượng cho mỗi kịch bản: **thời gian biên dịch** và **ký tự string pool** (đọc từ `.log`: dòng `string characters out of`).

| Kịch bản | Mô tả | Số đo cơ sở đã có (ĐG-03) |
|---|---|---|
| B1 | N tam giác với `id` khác nhau, `centers={circumcenter, orthocenter, incenter}`, N = 1, 10, 40, 100 | 0,75 s; 5,3 s; 30,6 s; thất bại ở ~167 (mục 2.3) |
| B2 | 250 tam giác cùng `id` (tái dùng) | 4 phút 27 s (nhiễu), pool 102.002 ký tự (mục 10.2) |
| B3 | `\GeoOptimize` cực đại diện tích tam giác nội tiếp nửa đường tròn, 30 bước | 59 s (#11) |
| B4 | 200 `\GeoPoint` + 200 `\GeoCircle` đơn giản, không tam giác | chưa đo |
| B5 | `vmo_2024_geometry.tex` và `feuerbach_theorem.tex` (biên dịch đầy đủ) | Feuerbach ≈10 s (mục 14.2, đo thô) |

**Quy trình đo:** mỗi kịch bản chạy 3 lần trên máy không tải, lấy trung vị. Báo cáo kèm cấu hình máy. *ĐG-03 ghi rõ một phép đo B2 bị nhiễu do chạy song song; phép đo mới phải tránh điều đó.*

- **Tiêu chí chấp nhận Pha 0:** (a) `l3build check` hoặc script tương đương chạy xanh trên toàn bộ tệp biên dịch được; (b) có bảng số đo cơ sở B1–B5; (c) các ca kiểm thử mục 0.4 đã được ghi nhận (xanh hoặc "thất bại dự kiến").

---

## Pha 1: Vá Nhanh, Đòn Bẩy Cao

**Nguyên tắc:** mỗi tác vụ ≤ vài dòng, đã có bằng chứng trong ĐG-03, và chạy bộ hồi quy ngay sau.

### Tác vụ 1.1: Ngưỡng tương đối cho bộ giải 2×2 trung tâm (ĐG-03 mục 18.1, Vá A; liên quan #1, #21, #31)

- **Vị trí:** `\__fastgeo_cramer_twod:nnnnnnNN`, `fastgeo.sty` dòng 1608.
- **Thay đổi:**

```diff
-    \fp_compare:nNnTF { abs(\l__fastgeo_math_det_fp) } < { 1e-12 }
+    \fp_compare:nTF { abs(\l__fastgeo_math_det_fp) <= 1e-12 * ( abs( (#1)*(#5) ) + abs( (#2)*(#4) ) ) }
```

- **Đã kiểm chứng (bản sao):** giao điểm ở tỉ lệ 10⁻⁷ từ (0,0) thành (5·10⁻⁸; 5·10⁻⁸); văn bản PDF giống hệt ở 47/47 tài liệu (ĐG-03 mục 19.1).
- **Còn phải làm:** hai vị trí tương tự có cùng mẫu ngưỡng `abs(det) < 1e-12`: dòng 1656 (bộ giải 3×3) và dòng 17261 (tâm ngoại tiếp từ ba điểm, Module 6). **Chưa vá thử**; kiểm tra từng nơi bằng một ca tỉ lệ 10⁻⁷ trước khi vá.
- **Rủi ro:** thấp. Với hệ số cỡ đơn vị, ngưỡng mới tương đương ngưỡng cũ.

### Tác vụ 1.2: Bỏ số hạng `+ 1` trong ba phép kiểm tra hình học (ĐG-03 mục 18.1, Vá B; #2)

- **Vị trí:** `\GeoIfCollinear` (dòng ~14145), `\GeoIfParallel` (~14357), `\GeoIfPerpendicular` (~14414).
- **Thay đổi:**

```diff
-    \fp_compare:nTF { \l__fastgeo_math_s_fp <= 1e-9 * ( \l__fastgeo_math_t_fp + 1 ) }
+    \fp_compare:nTF { \l__fastgeo_math_s_fp <= 1e-9 * \l__fastgeo_math_t_fp }
```

- **Đã kiểm chứng:** `\GeoIfCollinear` ca tỉ lệ 10⁻⁷ trả "không thẳng hàng" (đúng); 47/47 tài liệu không đổi.
- **Chú ý ngữ nghĩa:** sau vá, dung sai là **tương đối theo góc** (≈10⁻⁹ rad). Ba điểm (0,0), (10⁹,10⁹), (2·10⁹, 2·10⁹+1) (góc ≈5·10⁻¹⁰ rad) vẫn được coi là thẳng hàng (ĐG-03 mục 18.3). Ghi rõ điều này trong tài liệu (Tác vụ 9.x) và cho phép đổi dung sai bằng khóa `tol` (Pha 3).

### Tác vụ 1.3: Khai báo thông điệp `undefined-point` (ĐG-03 #35)

- **Vị trí:** thêm cạnh các `\msg_new:nnn` ở dòng 450–462; dòng sử dụng ở 16164.
- **Thay đổi:** thêm `\msg_new:nnn { fastgeo } { undefined-point }` cùng định dạng các thông điệp khác (xem 2–3 dòng quanh dòng 456 để khớp kiểu `{ ... }{ ... }`).
- **Tiêu chí chấp nhận:** `test_diag.tex`, `test_labels_ok.tex` biên dịch ra PDF (có thể kèm cảnh báo `undefined-point`), không còn lỗi `Unknown message`.
- **Kiểm tra bổ sung:** `grep -oE "__fastgeo_issue:nnn *\{ *[a-z-]+" fastgeo.sty | sort -u` và đối chiếu từng tên với danh sách `\msg_new`; thêm kiểm tra này vào bộ hồi quy để không tái phát.

### Tác vụ 1.4: Bí danh `.d` trùng tên (ĐG-03 #5)

- **Vị trí:** `\__fastgeo_val_strip_dot:w`, dòng ~320–327.
- **Vấn đề:** `.d` được gán cứng là `2·r` (đường kính) nên `\GeoVal{<plane>.d}` trả `0`.
- **Thay đổi đề xuất:** (a) đổi bí danh đường kính thành `.diam`/`.diameter` và giữ `.d` làm bí danh **chỉ khi đối tượng không có thuộc tính `d`** (kiểm tra bằng `\__fastgeo_fp_if_exist:eeTF`); (b) ghi chú nâng cấp cho tài liệu cũ dùng `.d` cho đường tròn. Phương án (a) giữ tương thích ngược.
- **Tiêu chí chấp nhận:** `\GeoVal{Pl.d}` = −3 cho mặt phẳng x+y+z=3; `\GeoVal{K.d}` vẫn = 2r cho đường tròn K.

### Tác vụ 1.5: Làm rõ hoặc sửa `\GeoNum` (ĐG-03 #7)

- **Vị trí:** dòng ~17200 (Module 6.1).
- **Vấn đề:** chú thích mô tả "Expandable PGF Math Bridge" nhưng hàm chỉ nhận `id.attr`. `\GeoNum{1+2}` → `0`.
- **Thay đổi đề xuất:** làm `\GeoNum` đánh giá biểu thức tổng quát: nếu đối số là dạng `id.attr` (không chứa toán tử `+ - * / ^ ( )` ngoài dấu `.`) thì giữ hành vi cũ; ngược lại gọi `\fp_eval:n`. Vì `\GeoVal` khả triển, `\GeoNum{(\GeoVal{A.x})-(\GeoVal{B.x})}` sẽ hoạt động.
- **Lựa chọn thay thế (đơn giản hơn):** thêm lệnh mới `\GeoCalc{<biểu thức>}` = `\fp_eval:n{...}` và đánh dấu `\GeoNum` là *deprecated* trong tài liệu. Chọn phương án này nếu không muốn tự đoán ý định của đối số.
- **Tiêu chí chấp nhận:** `\GeoCalc{1+2}` → 3; `\GeoCalc{(\GeoVal{A.x})^2}` đúng với `A.x` âm.

---

## Pha 2: Mô Hình Lỗi Thống Nhất

**Gốc rễ (ĐG-03 mục 12.3, 17.1):** thuộc tính thiếu đọc thành `0`, hệ suy biến "trả (0,0) và đi tiếp", không có kiểm tra kiểu. Các lỗi #5, #6, #13, #17–#21, #25, #27, #31, #33, #35 đều có phần của mẫu này.

### Tác vụ 2.1: Giá trị "không xác định" thay cho `0`

- **Thiết kế:** dùng `nan` của `l3fp` làm giá trị không xác định. `nan` lan truyền tự nhiên qua mọi biểu thức (kết quả ra `nan`), và `\fp_compare` với `nan` cho `false`.
- **Việc làm:**
  1. `\__fastgeo_cramer_twod` (và bản 3×3): khi suy biến, gán `\fp_set:Nn #7 { nan }` thay vì `\fp_zero:N`. Giữ thông điệp `degenerate`.
  2. `\__fastgeo_fp_ref:nn` / `\__fastgeo_fp_use:nn` khi thuộc tính **không tồn tại**: trả `nan` và (khi gọi từ lệnh không khả triển) phát `unknown-object`/`unknown-attribute`.
  3. Các nơi "kết quả đặt về 0" khác: tìm bằng `grep -n "set~to~0\|fp_zero" fastgeo.sty` và phân loại.
- **Rủi ro (cao nhất của Pha 2):** tài liệu cũ có thể vô tình dựa vào `0` (ví dụ Feuerbach có 6 cảnh báo `values read as 0`, ĐG-03 #13). **Biện pháp:** thêm tùy chọn `\GeoSetup{legacy-zero=true}` đưa về hành vi cũ, mặc định tắt ở bản mới và ghi trong ghi chú phát hành. Chạy bộ hồi quy ở cả hai chế độ.
- **Tiêu chí chấp nhận:** các ca "Suy biến" ở mục 0.4 chuyển xanh; 47/47 ví dụ cho kết quả không đổi **khi bật** `legacy-zero`; ở chế độ mặc định, danh sách khác biệt (nếu có) được xem xét từng ca và chỉ chấp nhận khi chứng minh được ca đó trước đây sai.

### Tác vụ 2.2: Chính sách lỗi cho `\GeoVal` (ĐG-03 #6, mục 2.4)

- **Vấn đề:** `\GeoVal` khả triển nên không thể phát thông điệp; `on-error=error` vô tác dụng.
- **Thiết kế:** (a) `\GeoVal` khi thiếu thuộc tính trả `nan` (xem 2.1); (b) thêm `\GeoValStrict{id.attr}` (không khả triển) phát lỗi theo `on-error`; (c) thêm một bước **kiểm tra sau khi biên dịch** (ở `\AtEndDocument`) in cảnh báo tổng hợp "N lần đọc thuộc tính không tồn tại" nếu bộ đếm toàn cục > 0 (không thể đếm bên trong ngữ cảnh khả triển; xem rủi ro bên dưới).
- **Giới hạn kỹ thuật cần kiểm chứng:** trong ngữ cảnh hoàn toàn khả triển không thể thay đổi biến toàn cục hay phát thông điệp. Nếu (c) không khả thi, chỉ làm (a) và (b), và ghi rõ trong tài liệu.
- **Tiêu chí chấp nhận:** `\GeoValStrict{Nope.x}` phát lỗi/cảnh báo đúng chính sách; `\GeoVal{Nope.x}` trả `nan` (không `0`).

### Tác vụ 2.3: Kiểm tra kiểu đối tượng ở đầu mỗi bộ giải (ĐG-03 #20, #22)

- **Thiết kế:** thêm hàm nội bộ `\__fastgeo_require_type:nn {id} {point|line|circle|sphere|plane|triangle|...}` dùng thuộc tính `type` đã lưu (tồn tại: `\__fastgeo_get_type:n` dòng ~4900). Gọi ở đầu các bộ giải nhận đối tượng có kiểu cố định.
- **Phạm vi thử trước:** `type=newton` (4 điểm), `type=monge` (3 đường tròn), `type=desargues-axis` (2 tam giác), `type=miquel` (4 đường hoặc 4 điểm: chấp nhận cả hai, nhưng kiểm tra đúng một trong hai), `\GeoTriangle points=`, `\GeoCircle through=`.
- **Tiêu chí chấp nhận:** ca `type=newton` với 4 đường thẳng (ĐG-03 #20) ra thông điệp "expected point, got line" và `nan`, không phải `y=0`.

### Tác vụ 2.4: Thống nhất xử lý suy biến (ĐG-03 #25, #27)

- **Việc làm:** liệt kê mọi nơi chia bởi biểu thức có thể bằng 0 (`grep -n "/ *\\\\l__fastgeo" fastgeo.sty` rồi phân loại), và dùng một hàm chung `\__fastgeo_safe_div:nnN` (hoặc kiểm tra mẫu số tương đối) phát `degenerate`, trả `nan`.
- **Ca cần phủ:** trọng số barycenter tổng bằng 0 (#25: hiện lỗi cứng `Invalid operation (0)/(0)` và `-inf`), đường thẳng chéo nhau (#27: trả trung điểm đoạn vuông góc chung với tên như giao điểm thật; đề xuất: `type=intersection` trả `nan`; thêm kiểu riêng `type=common-perpendicular-midpoint` để giữ chức năng cũ).
- **Tiêu chí chấp nhận:** không còn `Invalid operation (…)/(…)` trong bất kỳ ca nào ở `tests/degenerate/`.

### Tác vụ 2.5: Thông điệp có ngữ cảnh

- **Việc làm:** mọi thông điệp `degenerate`/`unknown-*` nêu rõ: tên lệnh, `id` đối tượng, khóa nhập sai. Cơ chế `\__fastgeo_ctx_push:n` đã có ở nhiều lệnh (ví dụ `GeoIfCollinear`); kiểm tra các lệnh còn lại gọi đủ `ctx_push`/`ctx_pop`.
- **Tiêu chí chấp nhận:** ca `pos={1,}` (ĐG-03 mục 2.4) ra **một** thông điệp "empty coordinate in \GeoPoint 'E'" thay vì chuỗi 4 lỗi dây chuyền.

---

## Pha 3: Độ Bền Số Học

**Gốc rễ (ĐG-03 mục 4.3, 17.1):** khoảng 60 chỗ dùng `1e-12`, 5 chỗ `1e-8`, và `\c__fastgeo_eps_fp` ở những chỗ khác, nhưng đại lượng so sánh thay đổi (độ dài, diện tích, tích, góc).

### Tác vụ 3.1: Kiểm kê ngưỡng

- **Việc làm:** tạo bảng (CSV hoặc Markdown trong `docs/`) liệt kê **từng** vị trí ngưỡng, gồm: số dòng, hàm, đại lượng được so sánh, **thứ nguyên** (không thứ nguyên / độ dài / diện tích L² / tích hai độ dài), và cách chuẩn hóa đề xuất.
- **Lệnh khởi đầu:** `grep -nE "1e-1[0-9]|1e-[5-9]|eps_fp" fastgeo.sty`.
- **Đầu ra:** bảng có cột "cách sửa": (a) so với tích độ dài (như Vá A/B), (b) so với bình phương độ dài lớn nhất, (c) không thứ nguyên giữ nguyên.
- **Tiêu chí chấp nhận:** 100% vị trí được phân loại. *Chưa sửa mã ở bước này.*

### Tác vụ 3.2: Hàm so sánh tương đối dùng chung

- **Thiết kế:** thêm các hàm nội bộ:
  - `\__fastgeo_is_zero:nnTF {giá trị} {thang đo}`: đúng khi `abs(giá trị) <= tol * thang đo`.
  - `\__fastgeo_tol` (khóa `\GeoSetup{tol=...}`, mặc định 10⁻⁹ cho các so sánh hình học, 10⁻¹² cho nghiệm hệ tuyến tính).
- **Ghi chú:** `\GeoAssert*` đã có khóa `tol` (ĐG-03 mục 9.1). Tái sử dụng cơ chế đó cho `\GeoIf*`.
- **Tiêu chí chấp nhận:** `\GeoIfCollinear[tol=1e-6]{...}` hoạt động; mặc định không đổi so với sau Tác vụ 1.2.

### Tác vụ 3.3: Áp dụng lần lượt theo nhóm (mỗi nhóm một lần chạy hồi quy)

| Nhóm | Vị trí / lệnh | ĐG-03 | Thay đổi | Kiểm thử mới |
|---|---|---|---|---|
| a | `\GeoTriangle`: `R`, `r`, và `\__fastgeo_guard_nonzero:nn` trên diện tích | #1 | So diện tích với `(độ dài lớn nhất)²`; `R` dùng ngưỡng tương đối | Tam giác 3-4-5 ×10⁻⁷ |
| b | `\GeoIfConcyclic` và `\GeoAssertConcyclic` (`abs(sum_w) < 1e-12`, dòng ~14185 và lân cận) | #4 | Chuẩn hóa theo thang bình phương độ dài | 4 điểm trên đường tròn r=10⁻⁶ |
| c | `\GeoConic`, `\GeoEllipse`, `\GeoHyperbola`, `\GeoParabola` | mục 4.3 | Kiểm kê ở 3.1, ngưỡng theo a, b | Cônic ở tỉ lệ 10⁻⁴ và 10⁴ |
| d | `\GeoPoint type=...` (các biến hình, cực/đối cực) | mục 4.3 | Kiểm kê ở 3.1 | Điểm ở tỉ lệ 10⁻⁷ |
| e | `\GeoSolve` các loại | mục 4.3 | Kiểm kê ở 3.1 | Soddy ở tỉ lệ 10⁻⁶ |

- **Quy tắc cho mỗi nhóm:** áp dụng, chạy bộ hồi quy (Pha 0) và bộ tỉ lệ, rồi mới sang nhóm kế.

### Tác vụ 3.4: Chuẩn hóa tỉ lệ đầu vào (tùy chọn, rủi ro cao)

- **Ý tưởng:** nếu một lệnh nhận nhiều điểm, tính một hệ số tỉ lệ (độ lớn tọa độ lớn nhất), chia trước khi giải và nhân lại sau. Giải quyết triệt để vấn đề tỉ lệ nhưng làm đổi mọi đường tính toán và có nguy cơ làm giảm độ chính xác ở dữ liệu thường.
- **Khuyến nghị:** **không làm** trước khi Tác vụ 3.3 hoàn tất và đo kết quả. Chỉ cân nhắc nếu ngưỡng tương đối vẫn chưa đủ cho các ca ở `tests/scale/`.

### Tác vụ 3.5: Ghi nhận độ chính xác kỳ vọng (ĐG-03 #15)

- **Việc làm:** với mỗi lệnh có kiểm chứng, ghi trong `docs/accuracy.md` sai số quan sát (ví dụ Euler/Feuerbach ≈10⁻¹⁵, Simson ≈5,5·10⁻¹⁴) và điều kiện đo. Đây là *tài liệu*, không phải cam kết.

---

## Pha 4: Sửa Thuật Toán

**Nguyên tắc:** lỗi ở đây không vá được bằng ngưỡng (ĐG-03 mục 18.3). Mỗi tác vụ cần xác định nguyên nhân gốc *trước khi sửa*.

### Tác vụ 4.1: `circle-tangent-ppc` (ĐG-03 #33, mục 16.2, 17.1c)

- **Hiện trạng:** hỏng trong mọi cấu hình đã thử (`nan`, lỗi cứng `Invalid operation ((-5.5357…, 4.42…`), cả dạng `\GeoCircle{type=ppc}` và `\GeoSolve{type=circle-tangent-ppc}`.
- **Đã biết:** bước 1 (điểm V = AB ∩ trục đẳng phương với đường tròn đường kính AB) **đúng**, kiểm tra riêng cho V = (7, 0) trong cấu hình (b). Lỗi nằm ở bước sau trong `\__fastgeo_solve_circle_ppc:` (dòng ~12141–12250).
- **Phương pháp chẩn đoán:** sao chép hàm ra một tệp thử, chèn `\typeout{...}` (hoặc `\fp_show:N`) sau mỗi `\fp_set:Nn` để tìm biểu thức đầu tiên cho `nan` hoặc cặp số `(x, y)`. Nghi ngờ: tham số cho `\__fastgeo_cramer_twod` cuối có một đối số là biểu thức chứa dấu phẩy.
- **Nghiệm tham chiếu để kiểm thử** (ĐG-03 mục 16.2, tính bằng Python): A(−1,0), B(2,0), C₀ tâm (3,5), r=1 → tâm (0,5; 2,2575), r=2,7104 và tâm (0,5; 3,575), r=3,8769.
- **Cấu hình kiểm thử tối thiểu (4):** (a) đối xứng (hai điểm đối xứng qua trục qua tâm C₀); (b) tổng quát, hai điểm ngoài C₀; (c) hai điểm trong C₀; (d) một điểm trên C₀ (suy biến, có đúng một nghiệm hoặc vô số; cần quyết định hành vi và ghi tài liệu).
- **Tiêu chí chấp nhận:** cả hai nghiệm đúng ≥ 10 chữ số ở (a)–(c); (d) có thông điệp rõ ràng.

### Tác vụ 4.2: `circle-tangent-ppl` khi đường thẳng ∥ AB (ĐG-03 #31)

- **Hiện trạng:** báo `singular system`, trả r = 0 dù nghiệm tồn tại (A(0,0), B(4,0), đường y=3 → tâm (2; 5/6), r = 13/6). Phương pháp dựa vào giao điểm của AB với đường đã cho.
- **Hướng sửa:** khi AB ∥ L, nghiệm duy nhất có tâm trên trung trực AB và cách L đúng bằng khoảng cách tới A. Giải trực tiếp: gọi trung trực x = x_M (hoặc tổng quát theo hệ trục), giải phương trình bậc nhất cho tọa độ còn lại. Giữ nguyên phương pháp cũ cho trường hợp không song song (đã kiểm chứng đúng cả hai nghiệm).
- **Chú ý quy ước `solution=`:** ở trường hợp ∥ chỉ có **một** nghiệm; ghi trong tài liệu rằng `solution=2` ra `nan` + thông điệp.
- **Tiêu chí chấp nhận:** ca ∥ ra tâm (2; 5/6), r = 13/6 (sai số ≤10⁻¹²); ca không ∥ không đổi.

### Tác vụ 4.3: `type=monge` + `through=` (ĐG-03 #17)

- **Hiện trạng:** ba tâm vị tự đều = 1e12; `circles=` và `in=` đúng.
- **Giả thuyết (chưa xác nhận):** đoạn khởi tạo `circles` từ `in`/`through` trong `\__fastgeo_solve_monge_line:` (dòng ~10560) gọi `\clist_if_empty:NT` với ba đối số (hàm `NT` chỉ nhận hai).
- **Việc làm:** (1) đọc đoạn mã, (2) viết lại thành `\clist_if_empty:NTF` đúng chữ ký hoặc cấu trúc `if` lồng nhau rõ ràng, (3) chạy ca `through=` và đối chiếu với tâm vị tự tính tay ((−5,0), (11,−8), (−1,−2), ĐG-03 mục 11.1).
- **Quét mẫu lỗi này toàn gói:** `grep -nE "clist_if_empty:NT|tl_if_empty:NT" fastgeo.sty` rồi lọc các lần gọi có **nhóm `{…}` thứ ba** sau hai nhóm. Đây là lớp lỗi cú pháp có thể còn ở nơi khác.

### Tác vụ 4.4: `type=newton` nhận 4 đường (ĐG-03 #20, #22)

- **Hiện trạng:** nhận 4 *điểm* (đường nối trung điểm hai đường chéo); với 4 đường ra `y = 0`.
- **Việc làm:** sau Tác vụ 2.3 (kiểm tra kiểu) có lỗi kiểu rõ ràng. **Tùy chọn mở rộng:** hỗ trợ đầu vào 4 đường (tính 6 giao điểm → ba đường chéo → đường nối trung điểm) để `type=newton` chấp nhận cả hai dạng, giống `type=miquel`.
- **Tiêu chí chấp nhận:** cả hai dạng đầu vào ra cùng một đường cho cùng một tứ giác.

### Tác vụ 4.5: Đường chéo nhau 3D (ĐG-03 #27)

- Xem Tác vụ 2.4: `type=intersection` trả `nan` + thông điệp; thêm `type=common-perpendicular` (đoạn vuông góc chung, trả hai chân và trung điểm) để giữ chức năng.
- **Tiêu chí:** kiểm tra với L₁ qua (0,0,0)–(1,1,1), L₄ qua (2,0,0)–(0,2,0): chân (2/3,2/3,2/3) và (1,1,0), trung điểm (5/6, 5/6, 1/3).

### Tác vụ 4.6: Chuẩn hóa quy ước Apollonius (ĐG-03 #12)

- Ghi trong sổ tay: `apollonius-circle, ratio=k` là quỹ tích PB/PA = k (ĐG-03 mục 9.2 #12). Thêm khóa `convention=pa-pb|pb-pa` (mặc định giữ hành vi hiện tại).
- **Tiêu chí:** A=(0,0), B=(6,0), k=2 → tâm (−2,0), r=4 với mặc định; tâm (8,0), r=4 với `convention=pa-pb`.

---

## Pha 5: Hiệu Năng Và Bộ Nhớ

**Đây là pha rủi ro cao nhất.** Trước khi sửa, cần *hiểu* nơi tiêu tốn thời gian và bộ nhớ. ĐG-03 chỉ có số đo tổng; **chưa có profile theo hàm**.

### Tác vụ 5.1: Lập hồ sơ (profile) trước khi thiết kế

- **Đo 1: số đối tượng con mỗi `\GeoTriangle`.** Chạy một tài liệu có 1 `\GeoTriangle` và in `\seq_count:N \g_fastgeo_objects_seq` trước/sau (đây là danh sách đối tượng đã đăng ký). Đánh giá cũ (`evaluation_01.md`) nêu ~88 đối tượng con; **số hiện tại chưa được xác nhận trong ĐG-03**.
- **Đo 2: chi phí mỗi hàm.** Dùng `\tracingcommands` hoặc đếm số lần `\fp_set:Nn` gọi trong một `\GeoTriangle` (`\int_gincr:N` vào bộ đếm tạm trong bản sao).
- **Đo 3: tách chi phí.** (i) Đăng ký/tên biến (`\cs_new`/`\fp_new` trên tên mới), (ii) tính toán `fp`, (iii) lưu `l3prop`/Layer 2.
- **Đo 4: ký tự string pool mỗi đối tượng.** Từ số liệu cũ: ≈33.000 ký tự/tam giác (ĐG-03 mục 2.3, suy từ 1,34 triệu ký tự / 40 tam giác); ghi lại cách phân bổ.
- **Đầu ra:** `docs/perf-profile.md` với bảng "thành phần – thời gian – ký tự pool".
- **Tiêu chí chấp nhận:** xác định được ít nhất **ba** thành phần lớn nhất của chi phí; chọn các tác vụ 5.2–5.5 dựa trên đó (nếu profile cho thấy khác giả thuyết dưới đây, đổi kế hoạch).

### Tác vụ 5.2: Tạo đối tượng dẫn xuất theo yêu cầu (lazy)

- **Giả thuyết cần xác nhận bằng 5.1:** phần lớn đối tượng con của `\GeoTriangle` không được người dùng đọc. Bản gốc tính tất cả khi tạo.
- **Thiết kế:** `\GeoTriangle` chỉ lưu thuộc tính cốt lõi (đỉnh, độ dài cạnh, diện tích, R, r) và các đối tượng được yêu cầu qua `centers=`/`lines=`/`circles=`. Các tâm khác (Gergonne, Nagel, Lemoine, mix-tiếp xúc...) tính **khi `\GeoVal`/lệnh khác đọc lần đầu**, hoặc khi gọi `\GeoTriangle[all]`.
- **Khó khăn:** `\GeoVal` là khả triển, không thể kích hoạt tính toán trong ngữ cảnh khả triển. **Phương án:** tạo "giai đoạn": đối tượng dẫn xuất được tính bởi lệnh không khả triển `\GeoRealize{T.nagel}` hoặc tự động ở lần dùng đầu qua các lệnh không khả triển (`\GeoPoint{of=T_nagel}`). Với `\GeoVal` trên đối tượng chưa tính: trả `nan` + (khi gọi từ `\GeoValStrict`) thông điệp "chưa tính; dùng centers=". **Đây là thay đổi hành vi**, cần cờ tương thích (xem Tác vụ 2.1 và 10.3).
- **Phương án rẻ hơn (thử trước):** giữ tạo theo yêu cầu **ở mức khai báo**: chỉ tạo các đối tượng liệt kê trong `centers=`; còn lại mặc định *không tạo*. Nếu bộ hồi quy cho thấy ví dụ cũ đọc đối tượng không liệt kê (ví dụ `T_orthocenter` dùng ở Droz-Farny, ĐG-03 mục 12.1), thêm một danh sách "đối tượng mặc định" nhỏ.
- **Tiêu chí chấp nhận:** B1 (N=40) giảm thời gian ≥ 3 lần; 47/47 ví dụ cho văn bản không đổi (hoặc khác biệt đã xem xét).

### Tác vụ 5.3: Lưu trữ gọn để giảm string pool

- **Vấn đề (ĐG-03 mục 2.3, 10.2):** mỗi `id` mới tạo nhiều tên biến `\g_fastgeo_obj_<id>_<attr>_fp`; tên là chuỗi mới trong pool. Trần ≈160 tam giác `id` khác nhau; tái dùng `id` thì phẳng (mục 10.2).
- **Các hướng (đánh giá và chọn bằng đo, không chọn theo cảm tính):**

| Hướng | Mô tả | Ưu | Nhược / rủi ro |
|---|---|---|---|
| A | Rút ngắn tiền tố tên biến (`g_fastgeo_obj_` → `g__fg_`) và tên thuộc tính | Dễ, không đổi kiến trúc | Chỉ giảm hằng số, không đổi bậc tăng trưởng |
| B | Gộp mọi thuộc tính số của một đối tượng vào **một** biến `seq`/`clist`/`prop` | Số tên mới theo `id` giảm từ ~k xuống 1 | `\GeoVal` khả triển cần truy cập nhanh: `\prop_item:Nn` khả triển trong `expl3` hiện đại, nhưng chậm hơn tra biến trực tiếp; cần đo |
| C | Một vùng nhớ `fp` chung kiểu mảng (`\fp_array`/`\int_array` chỉ số) | Không tạo tên mới theo `id` | Cần ánh xạ `id.attr` → chỉ số; thay đổi lớn. Có `l3intarray`; không có sẵn mảng `fp` khả triển trong mọi bản TeX Live (cần kiểm tra phiên bản) |
| D | Giữ nguyên lưu trữ nhưng **không tạo thuộc tính chưa dùng** | Gộp với 5.2 | Phụ thuộc 5.2 |

- **Khuyến nghị:** làm **D (cùng 5.2)** trước, rồi đo lại B1/B2. Chỉ xét B hoặc C nếu pool vẫn là nút thắt. **Không bắt đầu từ C.**
- **Tiêu chí chấp nhận:** B1 chạy N=250 `id` khác nhau không hết `pool size` ở cấu hình mặc định TeX Live 2025 (5.435.982 ký tự). Mục tiêu đề xuất "≥1.000" chỉ đặt sau khi có số đo sau 5.2 + D.

### Tác vụ 5.4: Dọn dẹp thật sự (ĐG-03 #9, #10)

- **Vấn đề:** `\GeoScopeEnd` và `\GeoClearWorkspace` chỉ xóa cờ/đệm chuỗi, không xóa thanh ghi số; giá trị vẫn đọc được sau khi đóng phạm vi.
- **Điều cần biết trước khi hứa "giải phóng bộ nhớ":** trong TeX, `\cs_undefine:c` hoặc `\cs_gset_eq:cN ... \relax` **không** trả lại string pool (tên đã được thêm vào bảng băm); chỉ giải phóng nội dung macro (main memory), không phải tên. Vì vậy *giá trị* có thể xóa, nhưng *trần ký tự pool* không giảm. Đây là suy luận từ cách TeX hoạt động; xác nhận bằng một thử nghiệm: tạo rồi xóa N đối tượng `id` khác nhau, đọc `string characters out of` trong `.log`.
- **Hệ quả thiết kế:** cách thật sự giữ pool phẳng là **tái dùng `id`** (đã đo ở ĐG-03 mục 10.2). Vì vậy:
  1. `\GeoClearWorkspace`/`\GeoScopeEnd`: gán giá trị về `nan` (không xác định) cho toàn bộ thuộc tính của các đối tượng bị xóa, để `\GeoVal` sau đó không trả giá trị cũ (khắc phục "rò rỉ giá trị").
  2. Cung cấp **hồ bơi id (id pool)**: `\GeoRecycle{...}` hoặc quy ước `id` tạm có chỉ số (`tmp1`…`tmpK`) được tái dùng.
  3. **Ghi tài liệu** rằng tái dùng `id` là cách chuẩn để chạy hàng trăm đối tượng (hiện sổ tay không nêu, ĐG-03 mục 10.2).
- **Tiêu chí chấp nhận:** sau `\GeoScopeEnd`, `\GeoVal{Loc.x}` = `nan`, không phải `9` (ca ở ĐG-03 #9); bộ B2 vẫn thành công và pool phẳng.

### Tác vụ 5.5: `\GeoOptimize` và `\GeoLocusPlot` nhanh hơn (ĐG-03 #11)

- **Vấn đề:** mỗi lần lặp chạy lại cả thân (dựng `\GeoTriangle` đầy đủ): 59 s cho ~70 lần đánh giá (≈0,85 s/lần), và tăng pool.
- **Thiết kế:**
  1. **Dùng chung tái dùng `id`** trong thân lặp (đã tự nhiên nếu thân dùng `id` cố định, nhưng kiểm tra `\GeoOptimize` không tạo `id` mới mỗi vòng).
  2. Khuyến khích viết thân bằng công thức `\fp_eval:n` thay vì dựng đối tượng; cung cấp **chế độ biểu thức**: `target={\fp_eval hoặc biểu thức}` đánh giá trực tiếp, không dựng đối tượng.
  3. Sau Tác vụ 5.2 (lazy), thân chỉ tạo đối tượng cần thiết, nên `\GeoTriangle` trong thân rẻ hơn ~k lần.
- **Tiêu chí chấp nhận:** B3 ≤ 10 s (mục tiêu đề xuất) với đáp án không đổi (t = π/2 ± 10⁻⁷, diện tích 4).
- **Ghi chú:** thuật toán hiện tại (quét lưới 30 bước + vàng 40 lần lặp tối đa) chỉ tìm cực trị **trong lưới thô**; hàm nhiều cực trị có thể bị bỏ sót. Ghi giới hạn trong tài liệu (ĐG-03 mục 4.7).

### Tác vụ 5.6: Kiểm tra lại sau pha

- Chạy lại B1–B5 và bộ hồi quy đầy đủ; so với số đo cơ sở ở 0.5; viết bảng "trước/sau" vào `docs/perf-results.md`.
- **Điều kiện đóng pha:** không hồi quy ở bộ ví dụ; **mọi** mục tiêu hiệu năng chưa đạt được ghi rõ là chưa đạt, kèm giải thích.

---

## Pha 6: Kiến Trúc Và Bảo Trì

### Tác vụ 6.1: Tách tệp theo module (ĐG-03 mục 4.5)

- **Hiện trạng:** 18.874 dòng trong một `.sty`, các khối đã có tiêu đề module (Module 1–6) ở các dòng 8, 338, 909, 1514, 1780, 15610, 16106, 16488, 16970, 17165.
- **Đề xuất:** giữ một tệp công khai `fastgeo.sty` (nạp phụ thuộc, khai báo phiên bản, `\input` hoặc `\RequirePackage` các tệp con) và các tệp con:

| Tệp con | Nội dung | Nguồn hiện tại (dòng) |
|---|---|---|
| `fastgeo-core.code.tex` | Lưu trữ (Layer 1/2), `\GeoVal`, thông điệp | 1–907 |
| `fastgeo-format.code.tex` | Phân số liên tục, căn thức (surd) | 909–1513 |
| `fastgeo-linalg.code.tex` | Đại số tuyến tính 2D/3D, Cramer | 1514–1779 |
| `fastgeo-objects.code.tex` | `\GeoPoint`, `\GeoLine`, `\GeoCircle`, `\GeoPlane`, `\GeoSphere`, `\GeoVector` | trong 1780–15609 |
| `fastgeo-triangle.code.tex` | `\GeoTriangle` và tâm/đường của tam giác | trong 1780–15609 |
| `fastgeo-conic.code.tex` | `\GeoConic`, `\GeoArc`, `\GeoSector` | ~14642–15400 |
| `fastgeo-solve.code.tex` | `\GeoSolve` và bộ giải Apollonius, Soddy, ... | ~8817–14100 |
| `fastgeo-predicates.code.tex` | `\GeoIf*`, `\GeoAssert*`, `\GeoDistance` | ~14098–15600, 18040–18490 |
| `fastgeo-export.code.tex` | `\GeoPrint`, `\GeoGet`, `\GeoExportTikZ` | 15610–16105 |
| `fastgeo-draw.code.tex` | Đánh dấu, tự gắn nhãn, tầng z-index, chú giải | 16106–17164 |
| `fastgeo-extra.code.tex` | Module 6: `\GeoNum`, `\GeoOptimize`, `\GeoLocusPlot`, `\GeoSweep` | 17165–18874 |

*(Số dòng cho nhóm giữa là ước lượng; cần xác định ranh giới chính xác bằng cách đọc tiêu đề module.)*

- **Phương pháp an toàn:** di chuyển *thuần túy* (cắt dán, không sửa logic) từng tệp con một, rồi chạy bộ hồi quy sau mỗi lần. Một commit mỗi tệp. **Tuyệt đối không trộn di chuyển với sửa lỗi.**
- **Lưu ý phát hành:** gói gồm nhiều tệp cần phân phối cùng nhau (CTAN yêu cầu danh sách tệp). Nếu muốn giữ một tệp duy nhất để dễ phân phối, dùng `docstrip` (`fastgeo.dtx` → sinh `fastgeo.sty`) để vẫn *viết* theo module nhưng *phát hành* một tệp.
- **Tiêu chí chấp nhận:** văn bản PDF của 47 ví dụ không đổi sau tách; không còn biến `\l__fastgeo_*` khai báo ở hai tệp.

### Tác vụ 6.2: Loại bỏ bản sao lưu và tệp trùng

- **Hiện trạng (ĐG-03 mục 4.5):** `fastgeo.sty.bak` … `.bak6`, `fastgeo-manual.tex.bak`, `fastgeo-manual.pre-regroup.bak`, `tests/fastgeo.sty`, và các tệp biên dịch (`.aux`, `.log`, `.pdf`) trong cây.
- **Việc làm:** (1) xác nhận Git theo dõi lịch sử đủ để bỏ `.bak` (nếu chưa có commit tương ứng, commit trước khi xóa); (2) thêm `.gitignore` cho `*.aux *.log *.out *.toc *.bak* *.synctex.gz` và PDF trung gian; (3) so sánh `tests/fastgeo.sty` với bản chính (`diff`) rồi xóa nếu trùng.
- **Cảnh báo:** repo hiện có nhiều tệp đã `git add` (xem `git status` ban đầu: `A debug_cyclo.aux`, `A examples/.../*.pdf`...). Không xóa khi chưa thống nhất với chủ dự án; đây là quyết định của họ.

### Tác vụ 6.3: Một nguồn sự thật cho phiên bản

- **Hiện trạng:** `\ProvidesExplPackage {fastgeo} {2026/11/01} {1.0.0}` trong khi đánh giá và tài liệu nhắc v2.0, "v2.1 extensions" (ĐG-03 mục 4.5).
- **Việc làm:** chọn phiên bản (đề xuất: coi bản sau Pha 2–4 là **2.2.0** nếu thay đổi hành vi mặc định, theo ngữ nghĩa phiên bản), đặt ở một nơi (`build.lua` hoặc macro), sinh ngày và số vào `fastgeo.sty`, sổ tay và `README`. Thêm `CHANGELOG.md`.

### Tác vụ 6.4: Quy ước mã và công cụ kiểm tra

- Thêm `docs/STYLE.md`: quy ước tên (`\__fastgeo_<module>_<verb>:<args>`), quy ước biến (`l`/`g`, kiểu), quy ước thông điệp, quy tắc "mỗi hàm một mục đích".
- Chạy `l3build check` hoặc `texlua`+`expltools` (nếu có) để bắt lỗi cú pháp `expl3` (đối số thừa, biến chưa khai báo). Mục tiêu: bắt được lớp lỗi như #17 và #35 *trước khi* biên dịch ví dụ.

### Tác vụ 6.5: Cắt các hàm khổng lồ

- **Hiện trạng:** `\GeoConic` chiếm hàng trăm dòng; `\GeoTriangle` tính mọi thứ trong một khối (mục 4.5, đánh giá cũ).
- **Việc làm (sau Pha 5):** tách mỗi chế độ/loại thành hàm riêng (`\__fastgeo_conic_ellipse:`, `..._hyperbola:`...), dùng bảng điều phối `\str_case:nn`. Ưu tiên các hàm dài nhất (đếm bằng script: số dòng giữa hai `\cs_new_protected:Npn`).
- **Tiêu chí:** không hàm nào > 150 dòng (mục tiêu đề xuất).

---

## Pha 7: Công Thái Học API

### Tác vụ 7.1: `\GeoVal` an toàn với số âm (ĐG-03 #14, #32)

- **Vấn đề:** `\GeoVal` trả `-0.0478`; `\GeoVal{x}^2` thành −(0,0478²). Tôi mắc lỗi này hai lần trong các thử nghiệm.
- **Giải pháp:** thêm `\GeoValP{id.attr}` trả giá trị **bọc ngoặc** `(-0.0478)`; ghi trong sổ tay: dùng `\GeoValP` trong biểu thức `fp`. Giữ `\GeoVal` nguyên (dùng để in).
- **Phương án thay thế, không khuyến nghị:** đổi `\GeoVal` luôn bọc ngoặc làm hỏng việc in ra văn bản.

### Tác vụ 7.2: Thống nhất khóa tương tự (ĐG-03 #24, #26)

| Cặp/nhóm khóa | Vấn đề | Đề xuất |
|---|---|---|
| `type=barycenter` + `weights` vs `type=barycentric` + `barycentric` | Hai kiểu, hai khóa, sai khóa cho `nan` | Chấp nhận cả `weights` và `barycentric` ở cả hai kiểu, và phát lỗi rõ ràng khi thiếu |
| Khóa đầu ra: `out`, `point-out`, `line-out`, `circle-out`, `dist-out`, `external`, `intersections`... | 40+ khóa khác nhau | Bổ sung bí danh thống nhất `result=` hoặc `out=` cho mọi `\GeoSolve`; giữ khóa cũ |
| Đọc kết quả: `.value`, `.x`, `.cx` ... | Phải nhớ theo lệnh | Bảng tham chiếu tự sinh (Pha 9) ghi rõ trường đầu ra mỗi lệnh |

### Tác vụ 7.3: Dạng khóa nhất quán của vỏ bọc (ĐG-03 #8)

- `\GeoMidpoint`, `\GeoDistance` nhận cú pháp khác với phần còn lại (`\GeoMidpoint{id=N,points={..}}` lỗi `Misplaced '='`; dạng đúng `\GeoPoint{type=midpoint, of={..}}` và `\GeoDistance{A,B}`). Cho phép **cả hai** dạng ở mọi vỏ bọc, hoặc loại bỏ vỏ bọc không nhất quán.

### Tác vụ 7.4: Số không âm `-0` (ĐG-03 #28)

- Chuẩn hóa đầu ra: trong hàm định dạng số, nếu kết quả là `-0` thì in `0`. Kiểm tra bằng `\fp_compare:nNnT { #1 } = { 0 }`.
- **Tiêu chí:** tâm mặt cầu (0,0,0) in `0 | 0 | 0`.

### Tác vụ 7.5: Trục chiếu 3D (ĐG-03 #16)

- Ghi rõ trong sổ tay quy ước hiện tại (x là chiều sâu). **Tùy chọn mới** `axes=xy-depth|x-horizontal` để chọn quy ước, mặc định giữ nguyên.

### Tác vụ 7.6: Tên lệnh `\GeoPappusLine`

- Ghi trong tài liệu rằng `type=pappus` dùng bộ giải Pascal và yêu cầu thứ tự lục giác A₁B₂A₃B₁A₂B₃ (ĐG-03 #23). Cân nhắc giao diện riêng `\GeoPappusLine{A1,A2,A3 ; B1,B2,B3}` tự sắp xếp thứ tự.

---

## Pha 8: Dạng Đại Số (Surd / Phân Số)

**Hiện trạng (ĐG-03 #29, #30):** nhận dạng `c·√n`, `c·√n/d`, phân số đơn giản; **0/6** dạng `a + b√n` (tỉ lệ vàng, 3−√2, (2−√2)/2, 3+2√2, 1−√3/2, √2+√3).

### Tác vụ 8.1: Nhận dạng `(a + b√n)/d`

- **Phương pháp đề xuất:** với mỗi `n` không chính phương trong danh sách (hoặc quét `n` ≤ N_max), tìm `a, b, d` nguyên nhỏ thỏa `x·d ≈ a + b√n` (tương đương bài toán quan hệ nguyên PSLQ/LLL cỡ hai biến). Với hai biến nhỏ có thể quét trực tiếp: cho `d` từ 1 tới D_max và `n`, kiểm tra `x·d − b√n` gần nguyên với `b` thử trong khoảng hợp lý.
- **Kiểm tra ngược bắt buộc (chống nhận dạng ngẫu nhiên):** sau khi tìm được `(a, b, d, n)`, tính lại giá trị bằng `\fp_eval:n` và chỉ chấp nhận khi sai khác ≤ `10^-(độ chính xác - 2)`; ngoài ra giới hạn kích thước hệ số (`|a|, |b|, d ≤ 50`) để xác suất khớp ngẫu nhiên với giá trị 16 chữ số là rất nhỏ.
- **Rủi ro:** thời gian CPU (tăng theo `n_max · d_max · b_range`); kết hợp với bộ nhớ đệm lười (Layer 2) đã có để chỉ chạy khi định dạng `surd` được yêu cầu.
- **Tiêu chí chấp nhận:** 6/6 dạng ở ĐG-03 #29 được nhận dạng; các giá trị `π`, `0,1234567`, `355/113` **không** bị nhận nhầm thành surd (ĐG-03 mục 14.2 #30 cho thấy π hiện lùi đúng về thập phân; giữ hành vi đó).

### Tác vụ 8.2: Nhận diện đúng chuyển đổi `frac`

- `format=frac` trên số vô tỉ nên chỉ trả phân số khi **sai số ≤ ε chặt** (ví dụ 10⁻¹²·|x|) và mẫu số ≤ D_max (ví dụ 1000); ngoài ra lùi về thập phân (ĐG-03 #30: `2√3 → 18817/5432` là xấp xỉ 10⁻⁸ nhưng in như thể chính xác).
- **Tiêu chí:** `2√3` và `(2−√2)/2` với `format=frac` in thập phân (hoặc surd nếu 8.1 xong), không in phân số lớn.

---

## Pha 9: Tài Liệu Và Độ Phủ

### Tác vụ 9.1: Bảng độ phủ lệnh–tài liệu–kiểm thử tự động

- **Việc làm:** viết script (`texlua` hoặc `bash`) sinh bảng với ba cột cho từng tên `\Geo...` được định nghĩa: có trong sổ tay không, có kiểm thử `.lvt` không, có ví dụ không. (ĐG-03 #19 đã làm bước đầu bằng `grep -F`: 83/103 vắng sổ tay.)
- **Mục tiêu:** 103/103 có mặt ở sổ tay; mỗi lệnh có ít nhất một kiểm thử.

### Tác vụ 9.2: Viết tài liệu cho 83 lệnh thiếu

Ưu tiên theo mức độ ảnh hưởng (lệnh có chức năng thật, ĐG-03 mục 11.2 #19):

| Ưu tiên | Lệnh |
|---|---|
| Cao | `\GeoAssert*`, `\GeoIf*`, `\GeoDistance`, `\GeoPolygonArea`, `\GeoTangentLength`, `\GeoPower`, `\GeoBitangents`, `\GeoScopeBegin/End`, `\GeoClearWorkspace`, `\GeoOptimize`, `\GeoLocusPlot`, `\GeoSweep`, `\GeoNum`/`\GeoCalc` |
| Trung bình | Các vỏ bọc đường/điểm đặc biệt (`\GeoSimsonLine`, `\GeoPascalLine`, `\GeoMongeLine`, `\GeoMiquelPoint`...): ghi bảng "tương đương `type=…`" |
| Thấp | Lệnh tiện ích dựng/vẽ (`\GeoActivateLayers`, `\GeoLegendBox`, `\GeoPrintLegend`...) |

- **Mỗi mục tài liệu gồm:** cú pháp, bảng khóa (bắt buộc/tùy chọn/mặc định), **quy ước toán học** (ví dụ tỉ số Apollonius, thứ tự lục giác Pascal, thứ nguyên của ngưỡng), trường đầu ra, một ví dụ chạy được, và **giới hạn đã biết** (lấy từ ĐG-03).
- **Tiêu chí:** ví dụ trong sổ tay được biên dịch tự động trong bộ hồi quy (tài liệu không lỗi thời được).

### Tác vụ 9.3: Trang "Giới hạn và lưu ý" trong sổ tay

Rút từ ĐG-03: độ chính xác kỳ vọng (3.5), quy ước dung sai (Pha 3), tái dùng `id` để tránh cạn bộ nhớ (5.4), bẫy `^` với số âm (7.1), thứ tự lục giác Pascal/Pappus, cấu hình bộ giải Apollonius đã biết hạn chế.

### Tác vụ 9.4: Ví dụ nhỏ có ý nghĩa

- Thêm ví dụ tối thiểu cho mỗi nhóm lệnh (`examples/mini/*.tex`), mỗi tệp ≤ 30 dòng, có kết quả mong đợi ghi bằng chú thích và được kiểm bởi bộ hồi quy.

### Tác vụ 9.5: Sửa các ví dụ đang cảnh báo

- `feuerbach_theorem.tex` phát 6 cảnh báo `object 'T_med_A' is not defined; values read as 0` (ĐG-03 #13). **Điều tra:** các điểm bị đọc thành (0,0) có ảnh hưởng hình in hay không (ĐG-03 chưa kiểm tra). Sửa ví dụ (khai báo đối tượng còn thiếu hoặc bỏ khỏi `\GeoExportTikZ`).
- Hai ví dụ nạp `../../fastgeo.sty` (VMO 2015, Feuerbach): chuyển sang `\usepackage{fastgeo}` kèm `TEXINPUTS` hoặc `l3build`, để biên dịch được ở bất kỳ vị trí nào.

---

## Pha 10: Phát Hành Và Bảo Đảm Chất Lượng

### Tác vụ 10.1: Ma trận kiểm thử đa engine và đa lớp tài liệu

| Chiều | Giá trị |
|---|---|
| Engine | `pdflatex`, `xelatex`, `lualatex` |
| Lớp tài liệu (đã kiểm ở ĐG-03) | `article`, `memoir`, `book`, `report`, `scrartcl`, `amsart`, `standalone`, `beamer`, `revtex4-2`, `llncs`, `elsarticle`, `IEEEtran` |
| Gói đi kèm | `babel[vietnamese]`+`T5`, `hyperref`, `tikz`, `pgfplots`, `tcolorbox`, `fontspec`+`unicode-math` |
| Phiên bản TeX Live | 2025 (đã thử), và một bản cũ hơn (đề xuất 2023) để xác nhận chỉ cần `expl3` kernel tương ứng |

- **Việc làm:** chạy bộ hồi quy trên ma trận (không cần toàn bộ tổ hợp; chọn đại diện). Ghi `Requires` trong README (phiên bản LaTeX kernel tối thiểu).

### Tác vụ 10.2: Đối chiếu hình in các ví dụ VMO

- ĐG-03 mục 19.1 chỉ so **văn bản**; bổ sung so **hình ảnh** (đã nêu ở Tác vụ 0.2) cho ít nhất 10 ví dụ có hình, trước khi phát hành các thay đổi ở Pha 2–5.

### Tác vụ 10.3: Ghi chú nâng cấp và cờ tương thích

- `UPGRADING.md`: liệt kê mọi thay đổi hành vi nhìn thấy được (trả `nan` thay `0`, `.d`, `\GeoNum`, dung sai, đối tượng lười), kèm cách quay về cũ (`legacy-zero`, `legacy-eager`...).

### Tác vụ 10.4: Kiểm thử mới nhất trước khi phát hành

- Chạy lại **toàn bộ** các kiểm thử có trong ĐG-03 (vòng 1–13) như một bộ kiểm thử chấp nhận cuối. Mọi ca "thất bại dự kiến" ở mục 0.4 phải chuyển xanh hoặc được ghi rõ là "giới hạn đã biết" trong tài liệu.

### Tác vụ 10.5: Quy trình phát hành

- `CHANGELOG.md`, gắn thẻ phiên bản trong Git, kiểm tra `l3build ctan` (nếu định phát hành CTAN), cập nhật `README`.

---

## 2. Bảng Truy Vết: Mọi Mục Của ĐG-03 → Tác Vụ

### 2.1. Các lỗi đánh số (#1–#36)

| # ĐG-03 | Tóm tắt | Tác vụ xử lý | Loại sửa |
|---|---|---|---|
| 1 | Tam giác nhỏ: R=0, cảnh báo collinear | 3.3a | Ngưỡng |
| 2 | `\GeoIfCollinear` dữ liệu nhỏ sai | **1.2** | Ngưỡng (đã kiểm chứng bản sao) |
| 3 | `\GeoIfCollinear` ở 10⁹ | 3.2 (khóa `tol`), tài liệu 9.3 | Dung sai có chủ đích |
| 4 | `\GeoIfConcyclic` đường tròn nhỏ | 3.3b | Ngưỡng |
| 5 | `.d` của mặt phẳng = 0 | **1.4** | Va chạm tên |
| 6 | `on-error=error` vô tác dụng với `\GeoVal` | 2.2 | Thiết kế |
| 7 | `\GeoNum` không phải bộ tính biểu thức | **1.5** | Đặt tên/chức năng |
| 8 | Vỏ bọc không nhất quán (`\GeoMidpoint`, `\GeoDistance`) | 7.3 | API |
| 9 | `\GeoScopeEnd` không giải phóng | 5.4 | Kiến trúc |
| 10 | `\GeoClearWorkspace` không xóa giá trị | 5.4 | Kiến trúc |
| 11 | `\GeoOptimize` chậm (59 s) | 5.5 (phụ thuộc 5.2) | Hiệu năng |
| 12 | Quy ước tỉ số Apollonius | 4.6 | Tài liệu/khóa |
| 13 | Ví dụ Feuerbach 6 cảnh báo | 9.5 | Ví dụ |
| 14 | `^` với số âm | 7.1 | Công thái học |
| 15 | Sai số không đều | 3.5 | Tài liệu |
| 16 | Quy ước chiếu 3D | 7.5 | Tài liệu/tùy chọn |
| 17 | Monge+`through` rác 1e12 | 4.3 | Thuật toán/cú pháp |
| 18 | `\GeoIfCollinear` coi 1e12 là thẳng hàng | 2.1 (nan), 1.2 | Sai thầm lặng |
| 19 | 83/103 lệnh vắng sổ tay | 9.1, 9.2 | Tài liệu |
| 20 | Newton với đường thẳng ra rác | 2.3, 4.4 | Kiểm tra kiểu |
| 21 | Giao điểm suy biến → (0,0) | **1.1**, 2.1 | Ngưỡng + sentinel |
| 22 | Quy ước đầu vào khác nhau | 2.3, 7.2 | Kiểm tra kiểu/API |
| 23 | `pappus` = `pascal` | 7.6 | Tài liệu/API |
| 24 | `weights` vs `barycentric` | 7.2 | API |
| 25 | Trọng số tổng 0: lỗi cứng `-inf` | 2.4 | Suy biến |
| 26 | Khóa đầu ra không thống nhất | 7.2, 9.1 | API/tài liệu |
| 27 | Đường chéo nhau trả điểm giả | 2.4, 4.5 | Suy biến |
| 28 | In `-0` | 7.4 | Định dạng |
| 29 | surd: 0/6 dạng `a+b√n` | 8.1 | Thuật toán nhận dạng |
| 30 | `frac` trên số vô tỉ | 8.2 | Định dạng |
| 31 | `ppl` ∥ hỏng | 4.2 | Thuật toán |
| 32 | `^` với số âm (lần hai) | 7.1 | Công thái học |
| 33 | `ppc` hỏng hoàn toàn | 4.1 | Thuật toán |
| 34 | 2/5 bộ giải Apollonius không đáng tin | 4.1, 4.2 | Thuật toán |
| 35 | `undefined-point` chưa khai báo | **1.3** | Lỗi cú pháp thông điệp |
| 36 | Thiếu kiểm thử hồi quy; 5/14 tệp hỏng | 0.1–0.3, 6.4 | Quy trình |

### 2.2. Nhận định ở mục 2–4 của ĐG-03

| Mục ĐG-03 | Nội dung | Tác vụ |
|---|---|---|
| 2.3, 4.1 | Hiệu năng; trần ≈160 `id`; ~0,5–0,75 s/tam giác | 5.1–5.4, 0.5 |
| 2.4, 4.2 | Chẩn đoán lỗi kém (`pos={1,}`, `0` im lặng, ghi đè `id`) | 2.1, 2.2, 2.5; thêm: cảnh báo `object-redefined` (xem mục 2.3 của bảng truy vết bên dưới) |
| 4.3 | Ngưỡng cố định, không phải số học chính xác | Pha 3; **không giải quyết** phần "không có số hữu tỉ chính xác" (ngoài phạm vi, xem mục 3) |
| 4.4 | Surd heuristic | Pha 8 |
| 4.5 | Kiến trúc một tệp, `.bak`, phiên bản | 6.1–6.3, 6.5 |
| 4.6 | API và định danh (`_` đã ổn: ĐG-03 mục 11.1) | 7.x; không cần việc cho `_` |
| 4.7 | Phạm vi thuật toán (giao cônic–cônic, đa giác cắt...) | Ngoài phạm vi (mục 3) |
| 4.8 | Phụ thuộc có điều kiện `fancyvrb` (Module 6) | 10.1 (ma trận tương thích) |

### 2.3. Bổ sung: khai báo trùng `id` (ĐG-03 mục 2.4)

Khai báo lại `id` hiện ghi đè thầm lặng, dù đã có thông điệp `object-redefined` (dòng 462). **Việc làm** (thêm vào Pha 2, sau 2.5): kiểm tra khi nào thông điệp được kích hoạt (ĐG-03: không thấy cảnh báo ở cấu hình mặc định; có thể chỉ ở chế độ nghiêm ngặt, *chưa kiểm chứng*), rồi thêm `\GeoSetup{redefine=warn|ok|error}`. Mặc định `ok` (vì tái dùng `id` là cách giữ pool phẳng, mục 5.4), chọn `warn` khi gỡ lỗi.

---

## 3. Ngoài Phạm Vi (Có Chủ Ý)

| Hạng mục | Lý do |
|---|---|
| Số học chính xác/ký hiệu (số hữu tỉ, đa thức, CAS) | Thay đổi bản chất gói. `l3fp` 16 chữ số là lựa chọn thiết kế; mục tiêu là *không sai thầm lặng*, không phải *chứng minh* |
| Giao cônic–cônic tổng quát, đa giác cắt, hình học vi phân | Mở rộng chức năng, không thuộc "cải thiện hiện có" (ĐG-03 mục 4.7). Có thể làm sau Pha 10 |
| Chạy thuật toán bằng Lua | Phá tính độc lập engine (điểm mạnh số 2, ĐG-03 mục 3.2) |
| Tự chọn hệ tọa độ thuận lợi cho bài toán | Ngoài phạm vi backend |
| Viết lại toàn bộ gói | Rủi ro cao, thiếu bộ hồi quy tương đương; kế hoạch này theo hướng sửa từng bước có kiểm chứng |

---

## 4. Rủi Ro Và Biện Pháp

| Rủi ro | Khả năng/Tác động | Biện pháp |
|---|---|---|
| Đổi hành vi (`nan` thay `0`) làm hỏng tài liệu người dùng | Trung bình / Cao | Cờ `legacy-zero`; `UPGRADING.md`; chạy hồi quy ở hai chế độ (2.1) |
| Tối ưu hiệu năng phá tính khả triển của `\GeoVal` | Trung bình / Cao | Giữ `\GeoVal` khả triển; đối tượng lười chỉ ảnh hưởng thuộc tính chưa tính; kiểm thử trong tiêu đề mục/TOC (ĐG-03 mục 17.2 đã chứng minh `\GeoVal` hoạt động ở đó) |
| Tách module làm lệch thứ tự nạp (macro dùng trước định nghĩa) | Trung bình / Trung bình | Di chuyển thuần túy; 1 commit/tệp; bộ hồi quy mỗi lần |
| Bộ hồi quy chỉ so văn bản, bỏ sót thay đổi hình | Trung bình / Trung bình | So hình ảnh ở 0.2 và 10.2 |
| Mục tiêu hiệu năng không khả thi | Trung bình / Thấp | Đo ở 5.1 trước khi cam kết; ghi nhận "chưa đạt" công khai |
| Sửa một ngưỡng làm đổi kết quả ở dữ liệu thường | Thấp / Trung bình | Mỗi nhóm 3.3 chạy hồi quy riêng; ngưỡng tương đối tương đương cũ ở hệ số cỡ đơn vị (đã chứng minh với Vá A/B) |
| Tác tử thực thi tự sinh biến chưa khai báo / sai chữ ký điều kiện | Trung bình / Trung bình | Quy tắc an toàn mục 0.3; `expltools` (6.4) |
| Phạm vi quá rộng, không hoàn thành | Cao / Trung bình | Phân pha; mỗi pha tự thân có giá trị (xem 5) |

---

## 5. Gợi Ý Phát Hành Theo Đợt (Mỗi Đợt Có Giá Trị Độc Lập)

| Đợt | Gồm | Giá trị người dùng nhận được |
|---|---|---|
| **Đợt A: "Sửa lỗi nhanh"** | Pha 0 + Pha 1 | Kiểm thử có thể chạy; hết lỗi `Unknown message`; dữ liệu nhỏ đúng hơn; `.d`, `\GeoNum` rõ ràng |
| **Đợt B: "Không sai thầm lặng"** | Pha 2 + Pha 3 + Pha 4 | Mọi suy biến ra `nan` kèm thông điệp; các bộ giải Apollonius/Monge/Newton đúng; dung sai tương đối |
| **Đợt C: "Nhanh và gọn"** | Pha 5 + Pha 6 | Biên dịch nhanh hơn, ít tốn bộ nhớ; mã tách module, có `l3build` |
| **Đợt D: "Dễ dùng và đầy đủ tài liệu"** | Pha 7 + Pha 8 + Pha 9 + Pha 10 | API nhất quán, surd tốt hơn, tài liệu 103/103 lệnh, phát hành có phiên bản |

Có thể dừng sau bất kỳ đợt nào mà gói vẫn ở trạng thái dùng được và tốt hơn trước.

---

## 6. Danh Sách Kiểm Tra Cho Mỗi Tác Vụ (Dùng Khi Thực Thi)

- [ ] Đã đọc 30–50 dòng quanh vị trí sửa
- [ ] Không dùng biến chưa khai báo; chữ ký điều kiện `expl3` đúng
- [ ] Đã chạy bộ hồi quy (Pha 0) và so sánh văn bản PDF (và hình, nếu có)
- [ ] Đã chạy ca kiểm thử riêng của tác vụ, đối chiếu với giá trị độc lập (Python/công thức), không chỉ so với đầu ra cũ
- [ ] Đã chạy trên ít nhất `pdflatex` và `lualatex`
- [ ] Đã cập nhật `CHANGELOG.md` và tài liệu liên quan
- [ ] Nếu đổi hành vi nhìn thấy được: đã thêm cờ `legacy` và ghi `UPGRADING.md`
- [ ] Một commit cho một tác vụ, thông điệp commit nêu số `#` của ĐG-03

---

## 7. Hạn Chế Của Chính Kế Hoạch Này

- **Chưa thực thi, chưa kiểm chứng trên toàn kho.** Chỉ hai thay đổi (Vá A, Vá B) đã được thử trên bản sao, với bộ hồi quy 47 tài liệu so sánh văn bản (ĐG-03 mục 18–19). Mọi tác vụ khác là *đề xuất* dựa trên đọc mã và thử nghiệm của ĐG-03.
- **Ước lượng công sức mang tính cảm tính**, không có cơ sở đo; nên dùng để xếp thứ tự.
- **Chưa biết nguyên nhân gốc của `ppc` (4.1)**, giả thuyết cho Monge (4.3), và số đối tượng con hiện tại của `\GeoTriangle` (5.1). Các tác vụ này bắt đầu bằng bước chẩn đoán, không bằng thay đổi mã.
- **Một số ranh giới dòng** ở bảng tách module (6.1) là ước lượng; cần xác định chính xác khi thực hiện.
- **Mục tiêu hiệu năng và dung lượng bộ nhớ** là mục tiêu đề xuất; kết quả thực có thể thấp hơn.
- **ĐG-03 còn các khu vực chưa kiểm tra** (Terquem, Haggé, tiếp tuyến chung 3D, so hình ảnh các ví dụ, hiệu năng 3D ở quy mô lớn); kế hoạch không bao gồm sửa các lỗi chưa biết ở đó, nhưng Pha 0.4 và 10.4 nên mở rộng bộ kiểm thử khi chúng được kiểm tra.

---

## 8. Cập Nhật Sau Khi Thực Hiện Pha 0 (10/11/2026)

Pha 0 đã được thực hiện; chi tiết trong [`phase0_report.md`](phase0_report.md). Các điều chỉnh sau đây **thay thế** những chỗ tương ứng ở trên:

| Mục trong kế hoạch | Điều chỉnh |
|---|---|
| **0.2** (golden) | Phải đặt `SOURCE_DATE_EPOCH` và `FORCE_SOURCE_DATE=1` khi biên dịch, nếu không `\today` (dùng ở nhiều ví dụ) làm golden đổi hằng ngày. Đã so sánh cả **ảnh** từng trang, không chỉ văn bản. Hạn chế: không thấy dịch chuyển dưới ~0,1 pt |
| **0.5** (đo hiệu năng) | Số tuyệt đối thay đổi giữa các phiên tới ±50% (theo cả hai chiều); trong cùng phiên rất ổn định. **Mọi so sánh trước/sau phải chạy bản gốc ngay trước bản vá**, không dùng số cũ. `\GeoOptimize` đo cơ sở 20 s (không phải 59 s), nên mục tiêu ≤ 10 s của 5.5 là cải thiện 2 lần |
| **5.1 / 5.2** (hiệu năng) | Số đo cơ sở cho thấy **chi phí mỗi tam giác tăng theo số đối tượng đã đăng ký** (0,33 → 0,57 → 1,11 → 1,43 s ở N = 1, 10, 40, 100) và **không đổi** khi tái dùng `id` (0,43 s). Đây là gợi ý mạnh rằng một phần lớn chi phí là *quản lý danh sách đối tượng*, không phải tính hình học; Tác vụ 5.1 nên kiểm tra giả thuyết này trước. Mỗi tam giác tạo ~1.030 chuỗi/tên lệnh và ~31.000 ký tự pool, nên mục tiêu "≥1.000 tam giác" cần giảm ~6 lần số tên lệnh mỗi tam giác |
| **2.1** (`nan`) | Chưa xác nhận `nan` in và so sánh được ổn định: trong thử nghiệm tối thiểu chỉ nạp `expl3`, in `nan` báo `Use of \??? doesn't match its definition` và ra `0`. **Cần một thử nghiệm mẫu trước khi dùng `nan` làm giá trị "không xác định"** (phụ lục 4.4 của báo cáo Pha 0) |
| **6.2** (loại `.bak`) | Giả định "Git theo dõi lịch sử đủ" **sai**: kho chưa có commit nào. Phải tạo commit đầu tiên trước khi xóa hay sửa bất kỳ tệp gốc nào |
| **0.3** (tệp hỏng) | Đã chọn không sửa tệp gốc; có bản sửa trong `tests/regression/` và danh sách `qa/known_broken.json`. `test_diag`, `test_labels_ok` do lỗi thật ĐG-03 #35, sẽ hết hỏng sau Tác vụ 1.3 |
| **9.1** (độ phủ) | Số đo hiện tại: 34/103 lệnh có kiểm tra số, 53/103 có ít nhất một kiểm thử hoặc ví dụ, **50/103 chưa có kiểm thử nào** (danh sách ở báo cáo Pha 0, mục 3.5) |
| Bổ sung vào Pha 4/3 | Ba phát hiện mới ngoài ĐG-03: chu vi elip dùng xấp xỉ Ramanujan II (sai số tương đối 1,2·10⁻⁵ ở a:b = 10:1; 2,4·10⁻⁴ ở 100:1); `\GeoCircle{through=}` hỏng ở tỉ lệ ≤ 10⁻⁷ (cùng nguyên nhân Cramer, sửa bởi Vá A); và triệu chứng `ppc` phụ thuộc ngữ cảnh |

---

## 9. Trạng Thái Sau Khi Thực Hiện Pha 1 (10/11/2026)

Pha 1 đã được thực hiện (chi tiết: [`phase1_report.md`](phase1_report.md)); chưa commit. Điều chỉnh cho các pha sau:

| Mục | Điều chỉnh |
|---|---|
| **1.1** | Đã vá cả ba vị trí Cramer (2×2 ~dòng 1608, 3×3 ~1659, tâm ngoại tiếp ~17276), mỗi nơi có ca kiểm riêng. 58/58 tài liệu giữ nguyên |
| **1.2** | Đã vá 3 hàm. **Vị trí thứ tư `\GeoIfConcurrent` (~dòng 14311) không vá được bằng cách bỏ `+ 1`** (thứ nguyên khác nhau trong định thức); chuyển sang Pha 3 kèm thiết kế riêng |
| **1.3** | Còn thiếu thêm thông điệp `missing-key` (không có trong kế hoạch gốc); đã khai báo. Có `qa/lint_messages.py` chạy tự động trong `qa.py run` |
| **1.4, 1.5** | Xong như thiết kế. `\GeoCalc` mới, `\GeoNum` lai tham chiếu/biểu thức, `.diam/.diameter` mới. Chưa cập nhật sổ tay (Pha 9) |
| **Pha 3, bổ sung** | (a) `normalize_quad` dùng ngưỡng tuyệt đối `1e-10`: `\GeoPlane{through}` ra `a=b=c=0` im lặng ở tỉ lệ ≤ 10⁻⁵; (b) `\GeoIfConcurrent` sai không đơn điệu theo tỉ lệ; (c) vectơ chỉ phương `intersection-of` không đơn vị do hệ số mặt phẳng nhân về số nguyên. Mỗi mục có kiểm tra `XFAIL` gắn nhãn `NEW` |
| **Số liệu hiện tại của bộ kiểm thử** | 607 PASS, 59 XFAIL, 0 FAIL; golden 54/58 sạch; `l3build` 5 kiểm thử |
| **Việc cần làm trước Pha 2** | Thử nghiệm mẫu cho `nan` (báo cáo Pha 0 mục 4.4) |

---

## 10. Trạng Thái Sau Khi Thực Hiện Pha 2 (10/11/2026)

Pha 2 đã được thực hiện (chi tiết: [`phase2_report.md`](phase2_report.md)); chưa commit. Điều chỉnh cho các pha sau:

| Mục | Điều chỉnh |
|---|---|
| **2.1** | `nan` dùng được: thử nghiệm mẫu xác nhận tạo bằng `\c_nan_fp`, in bằng `\fp_to_tl:n` (**không** `\fp_eval:n`, nó báo lỗi giả trên `nan`), kiểm tra bằng `\fp_if_nan:n`. Đã đổi 12 vị trí; **không** quét hết 38 vị trí `degenerate` và 109 `\fp_zero:N` |
| **2.2** | Có `\GeoValStrict` và `\GeoValCheck`. Phần (c) tổng kết cuối tài liệu **không khả thi** (`\GeoVal` khả triển) |
| **2.3** | Chỉ `type=newton` và `type=monge` có kiểm tra kiểu. Cần mở rộng (miquel, desargues, GeoTriangle, GeoCircle) khi sửa từng bộ giải ở Pha 4 |
| **2.3 bảng truy vết** | `redefine` đã tồn tại với tên `\GeoSetup{overwrite=allow|warn|error}`; không thêm khóa mới |
| **Phát hiện** | Hai lỗi tiềm ẩn của tài liệu có sẵn bị gói cũ che bằng `0`: `vmo_2016_geometry_v2.0.tex` (thuộc tính `r_circumcenter` không tồn tại) và `test_random_generators.tex` Test 8 (đạt rỗng). Tác vụ 9.5 (sửa ví dụ) nên gồm cả hai |
| **Pha 5** | `\GeoScopeEnd`/`\GeoClearWorkspace`: phần **giá trị** đã xong (hết đọc được), còn phần **giải phóng bộ nhớ** |
| **0.5** | Thêm `bench/compare.py` (cặp A/B xen kẽ). Mọi so sánh hiệu năng từ nay nên dùng công cụ này |
| **Số liệu hiện tại** | 679 PASS, 44 XFAIL, 0 FAIL (3 engine); golden 60 tài liệu, 55 sạch, 5 hỏng đã biết; `l3build` 5 kiểm thử |

---

## 11. Trạng Thái Sau Khi Thực Hiện Pha 3 (10/11/2026)

Pha 3 đã được thực hiện (chi tiết: [`phase3_report.md`](phase3_report.md)); chưa commit. Điều chỉnh cho các pha sau:

| Mục | Điều chỉnh |
|---|---|
| **3.1–3.2, 3.5** | Xong. `docs/thresholds.md`, `docs/accuracy.md`, `\__fastgeo_is_zero:nnnTF`, `\GeoSetup{tol=}`, `[tol=]` |
| **3.3** | Nhóm a, b xong; c, d, e làm một phần (xem báo cáo). Còn 62/140 ngưỡng tuyệt đối, trong đó 28 trên đại lượng cỡ diện tích — cần ca kiểm tra tỉ lệ cho từng bộ trước khi sửa (Pha 4 nên đi kèm) |
| **3.4** | Không làm (đúng khuyến nghị) |
| **Pha 4** | Các XFAIL còn lại (21) thuộc Pha 4: monge `through` (6), `ppl` song song (3), `ppc` (7), `-0` (3), chu vi elip (2) |
| **Số liệu hiện tại** | 854 PASS, 21 XFAIL, 0 FAIL (3 engine); golden 60/60 giống hệt; `l3build` 7 kiểm thử |

---

## 12. Trạng Thái Sau Khi Thực Hiện Pha 4 (10/11/2026)

Pha 4 đã được thực hiện (chi tiết: [`phase4_report.md`](phase4_report.md)); chưa commit. Điều chỉnh cho các pha sau:

| Mục | Điều chỉnh |
|---|---|
| **4.1** | Nguyên nhân gốc khác giả thuyết: `atan2` không tồn tại trong l3fp, và phương pháp V hỏng khi trục đẳng phương ∥ AB hoặc không tồn tại. Thuật toán mới là phương trình bậc hai |
| **4.3** | Giả thuyết đúng; quét toàn gói bằng `qa/lint_conditionals.py` tìm thêm một lỗi (`chord-of-length`, `midpoint=`) |
| **4.5** | `skew-lines` đã tồn tại và đúng; thêm tên `common-perpendicular` và `mid-out` |
| **Pha 7** | `-0` (DG-03 #28) vẫn in ra ở vài kết quả; 3 XFAIL |
| **Số liệu hiện tại** | 930 PASS, 5 XFAIL, 0 FAIL (3 engine); golden 60/60; `l3build` 8 kiểm thử |

---

## 13. Trạng Thái Sau Khi Thực Hiện Pha 5 (10/11/2026)

Pha 5 đã được thực hiện (chi tiết: [`phase5_report.md`](phase5_report.md)); chưa commit. Điều chỉnh cho các pha sau:

| Mục | Điều chỉnh |
|---|---|
| **5.1** | `\GeoTriangle` tạo 112 đối tượng (không phải 88), 99% chi phí là đối tượng dẫn xuất; hồ sơ ở `docs/perf-profile.md` |
| **5.2–5.3** | Lean theo mức; **thay đổi hành vi mặc định** (`\GeoVal{T_tên}` mức 2/4/5 chưa xây = `nan`); cần ghi trong sổ tay (Pha 9) và cân nhắc cờ tương thích khi phát hành (Pha 10.3) |
| **5.4** | Pool không giải phóng được (đã đo); chuẩn là tái dùng `id` (`docs/performance.md`) |
| **5.5** | Thân `\GeoOptimize` nên dùng `objects=core` |
| **Phát hiện** | `T_fermat` sai (XFAIL `NEW`): đưa vào Pha 4b hoặc Pha 8; thời gian/đối tượng tăng theo số tên (chưa rõ nguyên nhân) |
| **Số liệu hiện tại** | 975 PASS, 7 XFAIL, 0 FAIL (3 engine); golden 60/60; `l3build` 9 kiểm thử |

---

## 14. Trạng Thái Sau Khi Thực Hiện Pha 6 (10/11/2026)

Pha 6 đã được thực hiện (chi tiết: [`phase6_report.md`](phase6_report.md)); chưa commit. Điều chỉnh cho các pha sau:

| Mục | Điều chỉnh |
|---|---|
| **6.1** | Nguồn là `src/*.code.tex` (16 phần), `fastgeo.sty` được ráp bằng `texlua tools/assemble.lua`. **Từ nay sửa trong `src/`, không sửa `fastgeo.sty`.** Các phần mô tả ở các pha sau (số dòng) nay là số dòng của phần |
| **6.2** | Chưa xóa gì; chờ chủ dự án (`docs/cleanup-candidates.md`) |
| **6.3** | Phiên bản 2.2.0 ở `src/VERSION`; Pha 10.3 (cờ tương thích, phát hành) dùng nó |
| **6.4** | Thêm `lint_variables.py`, kiểm tra ráp, `docs/STYLE.md`; mọi pha sau phải qua các kiểm tra này |
| **6.5** | Còn 5 hàm > 150 dòng; cắt tiếp cần truyền đối số |
| **Số liệu hiện tại** | 975 PASS, 7 XFAIL, 0 FAIL (3 engine); golden 60/60; `l3build` 9 kiểm thử; 573 hàm, dài nhất 360 dòng |

---

## 15. Trạng Thái Sau Khi Thực Hiện Pha 7 (10/11/2026)

Pha 7 đã được thực hiện (chi tiết: [`phase7_report.md`](phase7_report.md)); chưa commit. Điều chỉnh cho các pha sau:

| Mục | Điều chỉnh |
|---|---|
| **7.1** | `\GeoValP` có; sổ tay ghi bẫy `^` (Pha 9.3 chỉ cần dẫn tới) |
| **7.2** | Còn thiếu bảng "trường đầu ra mỗi lệnh" (Pha 9); `type=distance` chưa đọc `dist-out` |
| **7.3** | 6 vỏ bọc chỉ-vị-trí chưa đổi (liệt kê trong `docs/api-conventions.md`) |
| **7.4–7.6** | Xong; `-0` hết ở mọi nơi in |
| **Pha 9** | Chuyển `docs/api-conventions.md` vào sổ tay; sổ tay vẫn có 80 lỗi PGF `nan` có từ trước (9.5) |
| **Số liệu hiện tại** | 1036 PASS, 4 XFAIL (elip 2, Fermat 2), 0 FAIL (3 engine); golden 60/60; `l3build` 10 kiểm thử |

---

## 16. Trạng Thái Sau Khi Thực Hiện Pha 8 (10/11/2026)

Pha 8 đã được thực hiện (chi tiết: [`phase8_report.md`](phase8_report.md)); chưa commit. Điều chỉnh cho các pha sau:

| Mục | Điều chỉnh |
|---|---|
| **8.1** | Làm bằng bảng `{b√n}` + tìm nhị phân (không quét `b`); `d ≤ 12`, 23 giá trị `n`, `|b|√n ≤ 20`; 6/6 dạng, quét 400/400 và 47/47; tắt bằng `\GeoSetup{surd-search=false}` |
| **8.2** | `frac` dùng 1e-12 tương đối; `surd` giữ 1e-8 vì tài liệu gõ 8 chữ số (vmo_2021); còn ~1/400 phân số sai (ghi trong sổ tay Pha 9) |
| **Pha 9** | Sổ tay có mục mới "Quadratic Irrationals"; chuyển `docs/api-conventions.md` vào sổ tay; ghi chi phí ~18 ms/giá trị |
| **Pha 10** | Cờ tương thích: `surd-search=false` đã có; cân nhắc gom vào `compat=2.1` cùng `legacy-zero` |
| **Số liệu hiện tại** | 1064 PASS, 4 XFAIL (elip 2, Fermat 2), 0 FAIL (3 engine); golden 60/60; `l3build` 11 kiểm thử |

---

## 17. Trạng Thái Sau Khi Thực Hiện Pha 9 (10/11/2026)

Pha 9 đã được thực hiện (chi tiết: [`phase9_report.md`](phase9_report.md)); chưa commit. Điều chỉnh cho các pha sau:

| Mục | Điều chỉnh |
|---|---|
| **9.1–9.2** | 110/110 lệnh có trong sổ tay (Phần IV, chỉ tiếng Anh) và có kiểm thử; `qa.py run` kiểm tra độ phủ |
| **9.3–9.4** | Trang giới hạn trong Phần IV; 14 ví dụ nhỏ có giá trị mong đợi tính độc lập |
| **9.5** | Ví dụ Feuerbach in sai hình (đã sửa); 19 ví dụ dùng `\usepackage{fastgeo}` |
| **Phát hiện** | `\GeoVal{R\i.x}` = `nan` từ Pha 2 (gây 80 lỗi sổ tay), `\GeoAutoClip` treo, ba trường hợp suy biến trả số thay vì `nan`: đã sửa, có kiểm thử. Cần ghi vào `UPGRADING.md` (Pha 10.3): `\GeoTangentLength` từ điểm trong, cực qua tâm, tịnh tiến nay là `nan` |
| **Pha 10** | Sổ tay chỉ biên dịch bằng xelatex/lualatex (pdflatex: lỗi UTF-8 trong `lstlisting`, có từ trước); ma trận engine 10.1 phải nói rõ điều này |
| **Số liệu hiện tại** | 1265 PASS, 4 XFAIL (elip 2, Fermat 2), 0 FAIL (3 engine); golden 74 tài liệu; `l3build` 11 kiểm thử; sổ tay 0 lỗi |

---

## 18. Trạng Thái Sau Khi Thực Hiện Pha 10 (10/11/2026)

Pha 10 đã được thực hiện (chi tiết: [`phase10_report.md`](phase10_report.md)); chưa commit, chưa gắn thẻ. Kế hoạch 0–10 đã hoàn tất, trừ các việc nêu dưới đây.

| Mục | Trạng thái |
|---|---|
| **10.1** | Ma trận 51/51 trên TeX Live 2025; không thử được bản cũ hơn |
| **10.2** | 52/55 tài liệu giống hệt gói gốc (văn bản và điểm ảnh); 3 khác có chủ đích |
| **10.3** | `UPGRADING.md`, `\GeoSetup{compat=2.1}` |
| **10.4** | 36/36 phát hiện (33 FIXED, 3 DOCUMENTED); **0 XFAIL** (Fermat và chu vi elip đã sửa) |
| **10.5** | `l3build ctan` chạy được; **chưa gắn thẻ Git, chưa chọn giấy phép** |
| **Còn mở** | Giấy phép; thử trên TeX Live cũ/Linux/macOS; dọn tệp sao lưu đã theo dõi (`docs/cleanup-candidates.md`); 62 ngưỡng tuyệt đối (`docs/thresholds.md`); 5 hàm > 150 dòng; Phần III (tiếng Việt) chưa có 88 lệnh của Phần IV |
| **Số liệu cuối** | 1289 PASS, 0 XFAIL, 0 FAIL (3 engine); golden 74 tài liệu; `l3build` 11 kiểm thử; ma trận 51/51; sổ tay 0 lỗi |
