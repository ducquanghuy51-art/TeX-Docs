# Báo Cáo Thực Thi Pha 0: Nền Móng Kiểm Thử Và Đo Lường

- **Căn cứ:** Pha 0 của [`fix_evaluation_03_backend_strengths_weaknesses.md`](fix_evaluation_03_backend_strengths_weaknesses.md), dựa trên [`evaluation_03_backend_strengths_weaknesses.md`](evaluation_03_backend_strengths_weaknesses.md) (viết tắt **ĐG-03**).
- **Ngày thực thi:** 10/11/2026. Máy: Intel Core i7-14700F (28 luồng), 63,7 GB RAM, Windows 11, TeX Live 2025 (pdfTeX 1.40.28).
- **Nguyên tắc đã tuân thủ:** không sửa `fastgeo.sty` và không sửa bất kỳ tệp có sẵn nào của dự án. Mọi thứ mới nằm trong thư mục/tệp mới. Đã kiểm tra: `fastgeo.sty` (sha256 `b1059f5f63b840d8…`) vẫn giống hệt bản sao chụp trước khi bắt đầu.
- **Chưa commit.** Kho này **chưa có commit nào** (xem 4.1), và tôi không tự commit.

---

## 1. Kết Luận Ngắn

Cả năm tác vụ của Pha 0 đã làm xong và **tự kiểm chứng được** (có đối chứng âm cho từng công cụ). Trạng thái hiện tại của gói, đo bằng bộ công cụ mới:

| Công cụ | Kết quả trên `fastgeo.sty` hiện tại |
|---|---|
| Bộ kiểm thử số học (`qa/qa.py`) | **426 PASS, 61 XFAIL, 0 FAIL** trên 30 ca / 487 kiểm tra (+3 PASS ở ca chậm); giống hệt trên `pdflatex`, `xelatex`, `lualatex` |
| Hồi quy golden (`qa/golden.py`) | 58 tài liệu, **52 biên dịch sạch**, 6 hỏng đã biết và có lý do; hai lần ghi độc lập **giống hệt** nhau (xác định) |
| l3build (`build.lua`) | 4 kiểm thử × 3 engine: **All checks passed** |
| Đo hiệu năng (`bench/bench.py`) | Có số đo cơ sở cho 12 kịch bản (mục 3.4) |
| Phủ lệnh | Bộ QA kiểm số cho 34/103 lệnh công khai; cùng tài liệu mẫu thì 53/103 được chạm tới; **50/103 chưa có kiểm thử nào** (mục 3.5) |

61 kiểm tra `XFAIL` là các lỗi/hành vi mục tiêu đã biết của ĐG-03, mỗi cái gắn mã `DG03#n`. Chúng sẽ chuyển thành `XPASS` khi Pha 1–4 sửa xong, nhắc người sửa gỡ dấu đánh dấu. Không có kiểm tra nào ở trạng thái `FAIL` (lệch mà chưa được giải thích).

### 1.1. Đối chiếu tiêu chí chấp nhận của kế hoạch

| Tác vụ | Tiêu chí trong kế hoạch | Kết quả |
|---|---|---|
| **0.1** `l3build` | `l3build check` chạy được trên kiểm thử mẫu và báo xanh | **Đạt.** 4 kiểm thử mẫu, 3 engine. Đối chứng âm: sửa một giá trị trong `.tlg` thì cả 3 engine báo lỗi; trả lại thì xanh |
| **0.2** Hồi quy golden | Script chạy đầu-cuối; chạy lại không đổi (xác định) | **Đạt.** `repeat`: hai lần ghi độc lập giống hệt (văn bản, số trang, lỗi, cảnh báo, và từng điểm ảnh). Đã bổ sung so sánh hình ảnh (kế hoạch mới chỉ nói văn bản) |
| **0.3** Tệp thử hỏng | Sửa hoặc chuyển tệp hỏng | **Đạt một phần có chủ đích.** Không sửa tệp gốc; tạo 4 bản sửa trong `tests/regression/` và ghi 6 tệp hỏng vào `qa/known_broken.json` kèm lý do (mục 5) |
| **0.4** Kiểm thử tỉ lệ và suy biến | Ca có kết quả mong đợi tính độc lập; ca "thuật toán/suy biến" ban đầu đỏ (thất bại dự kiến) | **Đạt.** Giá trị mong đợi tính bằng Python (`Fraction`/`Decimal`); 61 thất bại dự kiến đều gắn mã lỗi |
| **0.5** Bộ đo hiệu năng | Bảng số đo cơ sở B1–B5 | **Đạt.** 12 kịch bản (B0–B5), chạy khi máy rảnh, 3 lần với kịch bản nhanh; kịch bản chạy lâu chỉ 1 lần (ghi rõ) |

---

## 2. Những Gì Đã Tạo

```
build.lua                          cấu hình l3build
.gitignore                         tối thiểu: build/, __pycache__/, *.pyc
testfiles/                         4 kiểm thử l3build (.lvt) + nhật ký chuẩn (.tlg)
qa/
  README.md                        cách dùng, cách thêm ca, ý nghĩa các trạng thái
  qa.py  qa_types.py               bộ chạy kiểm thử số học (run, list, gen, selftest)
  oracle.py                        tính toán tham chiếu độc lập (Fraction/Decimal 60 chữ số)
  cases.py  cases_*.py             đăng ký ca và giá trị mong đợi
  qa-common.tex                    macro chung: \QA, \QAfp, \Resid, \DistPP, \DistC
  golden.py  golden/               hồi quy golden và dữ liệu đã ghi (8,4 MB)
  known_broken.json                6 tài liệu hỏng đã biết, kèm lý do
  baseline/                        kết quả cơ sở của bộ QA (JSON)
tests/
  correctness/   c00–c07           ca đúng-chuẩn (c07 là ca chậm)
  scale/         scale_{m9…p9}     quét tỉ lệ 1e-9…1e9 (sinh tự động)
  degenerate/    d01–d15           ca suy biến / xử lý lỗi (hành vi mục tiêu)
  regression/                      4 bản sửa của tệp thử hỏng + 1 ca vẽ (locusplot)
  selftest/                        tài liệu kiểm tra chính bộ công cụ
bench/
  bench.py  report.py              đo hiệu năng và bảng Markdown
  results/baseline.{json,md}       số đo cơ sở
```

Quy mô: 63 tệp mã/ca (không tính dữ liệu golden), khoảng 1.600 dòng Python/Lua. Cách chạy:

```bash
python qa/qa.py run                    # bộ QA số học (vài giây)
python qa/qa.py run --slow             # kèm ca chậm (\GeoOptimize, 20 s)
python qa/qa.py selftest               # kiểm tra chính bộ công cụ
python qa/golden.py check              # hồi quy golden (~40 s)
l3build check                          # l3build
python bench/bench.py                  # đo hiệu năng (~15 phút, cần máy rảnh)
```

---

## 3. Kết Quả Chi Tiết

### 3.1. Bộ kiểm thử số học

| Nhóm | PASS | XFAIL | Ghi chú |
|---|---|---|---|
| `correctness` (c00–c06) | 248 | 2 | Tam giác, Olympic (Simson, Steiner, Schiffler, Newton–Gauss, Droz-Farny, Desargues, Pascal, Pappus, Monge, Miquel, Feuerbach), đường tròn/cônic/Apollonius, 3D, điều hòa, trọng tâm, đồng dạng, liên hợp, ngẫu nhiên, `\GeoIf*`, `\GeoAssert*`, `\GeoSweep` |
| `scale` (8 tỉ lệ) | 162 | 22 | Ma trận tỉ lệ ở mục 3.1.1 |
| `degenerate` (d01–d15) | 16 | 37 | Hành vi mục tiêu; hiện hầu hết là thất bại dự kiến |
| **Tổng** | **426** | **61** | `FAIL` = 0, `MISSING` = 0, `XPASS` = 0 |

- **Kết quả giống hệt trên ba engine:** `pdflatex`, `xelatex`, `lualatex` đều 399/58/0 khi đo (trước khi thêm c06, d15; tôi không chạy lại ba engine sau khi thêm các ca đó, nên mục này chỉ bảo đảm cho 28 ca đầu).
- **Giá trị mong đợi độc lập:** hai cài đặt khác nhau (gói LaTeX và Python) đồng ý ở 426 kiểm tra. Đây là bằng chứng mạnh cho cả hai, vì khả năng cả hai sai theo cùng một cách là thấp (nhưng không bằng không: xem mục 6).
- **Đối chứng âm của chính bộ công cụ:** `qa.py selftest` kiểm 15 tình huống (PASS, FAIL, XFAIL, XPASS, MISSING, `nan`, so sánh chuỗi `-0`, dung sai tương đối, đếm lỗi TeX). Ngoài ra, một bản `fastgeo.sty` bị phá hoại có chủ đích (cộng 0,05 vào kết quả của bộ giải 2×2) làm **44 kiểm tra FAIL** và **56 khác biệt golden**.
- **Bản vá ĐG-03 mục 18 được xác nhận lần nữa bằng bộ mới:** chạy `--sty` với bản vá A+B làm **13 kiểm tra XFAIL chuyển XPASS** (giao điểm, đường tròn qua ba điểm, `\GeoIfCollinear` ở tỉ lệ nhỏ), còn lại vẫn thất bại đúng như ĐG-03 dự đoán. Cơ chế XPASS hoạt động như thiết kế.

#### 3.1.1. Ma trận tỉ lệ: bộ kiểm thử cho thấy ở tỉ lệ nào gói bắt đầu sai

Cùng một cấu hình (tam giác vuông 3-4-5, hai đường chéo hình vuông, ba điểm thẳng hàng, bốn điểm đồng viên, đường tròn qua ba điểm) dựng ở tỉ lệ s. Đúng = mọi kiểm tra của nhóm đó khớp tham chiếu.

| s | 10⁻⁹ | 10⁻⁷ | 10⁻⁵ | 10⁻³ | 1 | 10³ | 10⁶ | 10⁹ |
|---|---|---|---|---|---|---|---|---|
| Kiểm tra đúng / tổng | 12/23 | 14/23 | 21/23 | 23/23 | 23/23 | 23/23 | 23/23 | 23/23 |
| Nhóm sai | R, I, giao điểm, đường tròn, collinear, concyclic, cảnh báo | R, giao điểm, đường tròn, collinear, concyclic, cảnh báo | collinear, concyclic | không | không | không | không | không |

**Kết luận:** từ 10⁻³ đến 10⁹ (12 bậc) gói đúng hoàn toàn; sai bắt đầu ở s ≤ 10⁻⁵ và tệ dần. Lỗi nằm ở phía **nhỏ**, không ở phía lớn. Mỗi thất bại được gắn nguyên nhân đã truy ra trong ĐG-03 (ngưỡng tuyệt đối `1e-12` của bộ Cramer 2×2, mẫu `+ 1` trong `\GeoIf*`, ngưỡng của `\GeoTriangle` và `\GeoIfConcyclic`).

### 3.2. Hồi quy golden

| Chỉ số | Giá trị |
|---|---|
| Tài liệu | 58 (39 ví dụ trong `examples/`, 14 `test_*.tex` ở gốc, 5 trong `tests/regression/`) |
| Biên dịch sạch | 52 |
| Hỏng đã biết | 6 (`test_cmd_gen`, `test_labels`, `test_uv`, `test_diag`, `test_labels_ok`, `test_line61`): có lý do trong `qa/known_broken.json` |
| Trang đã ghi | 219 trang (văn bản và ảnh xám 60 dpi từng trang) |
| Cảnh báo `fastgeo` | 7 (6 ở `feuerbach_theorem`, 1 ở `test_apollonius_solvers`) |
| Tính xác định | **Đạt**: hai lần ghi độc lập giống hệt (74 giây cho cả hai lần) |
| Kiểm tra `check` | ~40 giây; báo "IDENTICAL to golden" |

**Phát hiện kỹ thuật khi làm 0.2:** nhiều ví dụ dùng `\today`, nên nếu không cố định ngày thì golden đổi hằng ngày. Dùng `SOURCE_DATE_EPOCH` kèm `FORCE_SOURCE_DATE=1` làm `\today` cố định (xác nhận: văn bản golden ghi "14 tháng 11 năm 2023"). Kế hoạch gốc không nhắc điểm này.

### 3.3. l3build

- 4 kiểm thử: nạp gói; tam giác (R, r, diện tích, O, H, I, G); giao đường, đường tròn qua 3 điểm, phương tích; cảnh báo suy biến (ghi nguyên văn thông điệp để phát hiện khi đổi lời).
- Chạy trên `pdftex`, `xetex`, `luatex` với **cùng một** nhật ký chuẩn `.tlg`: số in làm tròn 10 chữ số nên giống nhau giữa ba engine.
- Đối chứng âm: sửa tạm một giá trị trong `.tlg` → ba engine đều báo lỗi và tạo tệp khác biệt; trả lại → xanh.
- **Chưa làm:** `l3build doc` (sổ tay), `l3build ctan`; thuộc Pha 6 và 10.

### 3.4. Số đo cơ sở về hiệu năng

Đo bằng `bench/bench.py`, một lượt `pdflatex` mỗi lần, máy ít tải (CPU 3–24% trước mỗi kịch bản, do các tiến trình nền của máy; xem cột "Tải CPU"). Kịch bản chạy lâu hơn 60 giây chỉ chạy **một** lần.

| Kịch bản | Lần chạy | Trung vị (s) | Min–Max (s) | Ký tự string pool | Ghi chú |
|---|---|---|---|---|---|
| B0a: chỉ `article` | 3 | 0,48 | 0,48–0,49 | 7.769 | |
| B0b: chỉ nạp `fastgeo` | 3 | 0,58 | 0,56–0,61 | 71.952 | Nạp gói tốn ~0,09 s và ~64.000 ký tự |
| B1: 1 tam giác | 3 | 0,90 | 0,89–0,90 | 103.008 | |
| B1: 10 tam giác | 3 | 6,30 | 5,58–6,57 | 381.340 | |
| B1: 40 tam giác | 3 | 45,09 | 44,34–46,27 | 1.337.080 | |
| B1: 100 tam giác | 1 | 143,44 | n/a | 3.249.584 | một lần |
| B1: 200 tam giác | 1 | 199,30 | n/a | 5.435.982 | **`TeX capacity exceeded: pool size`** |
| B2: 250 tam giác, **cùng `id`** | 1 | 108,95 | n/a | 101.984 | Pool phẳng; một lần |
| B3: `\GeoOptimize` 30 bước | 3 | 20,08 | 20,03–20,09 | 103.035 | |
| B4: 200 điểm + 200 đường tròn + 199 đường | 3 | 1,86 | 1,83–1,86 | 252.086 | |
| B5: ví dụ VMO 2024 | 3 | 2,12 | 2,12–2,13 | 642.354 | |
| B5: ví dụ Feuerbach | 3 | 5,45 | 5,44–5,45 | 972.375 | |

Đầy đủ (kèm số chuỗi, tên lệnh nhiều chữ cái, tải CPU) ở `bench/results/baseline.md`.

#### 3.4.1. Các con số rút ra

| N tam giác `id` khác nhau | Thời gian trên mức nạp gói (s) | Giây mỗi tam giác | Ký tự pool mỗi tam giác |
|---|---|---|---|
| 1 | 0,33 | 0,33 | 31.056 |
| 10 | 5,73 | 0,57 | 30.939 |
| 40 | 44,51 | 1,11 | 31.628 |
| 100 | 142,87 | **1,43** | 31.776 |

1. **Chi phí mỗi tam giác tăng theo số đối tượng đã có** (0,33 → 0,57 → 1,11 → 1,43 s), tức tổng thời gian tăng **siêu tuyến tính** (gần bậc hai). Khi **tái dùng `id`** (B2), chi phí mỗi tam giác **không đổi**, ≈ 0,43 s. Cùng một lệnh `\GeoTriangle` nhưng chậm gấp 3 lần ở N=100 so với khi số đối tượng giữ nguyên, nên phần tăng thêm **không** thuộc về tính toán hình học mà đến từ số lượng đối tượng đã đăng ký. *Đây là giả thuyết khớp với số đo (ví dụ một thao tác tìm trong danh sách đối tượng `\g_fastgeo_objects_seq` tốn thời gian tỉ lệ với số phần tử); tôi chưa profile hàm nào để xác nhận.* Đây là mục tiêu số một cho Tác vụ 5.1.
2. **Mỗi tam giác tốn ổn định ~31.000 ký tự pool và ~1.030 chuỗi/tên lệnh** (bằng nhau ở mọi N), nên trần là tuyến tính: với `pool_size = 5.435.982`, trần ≈ (5.435.982 − 71.952) / 31.500 ≈ **170 tam giác**; B1 N=200 tràn ở đúng mức đó. Xác nhận lại ĐG-03 mục 2.3 (trần ≈160–167).
3. **Tái dùng `id` giữ pool phẳng:** 250 tam giác dùng 101.984 ký tự, chỉ hơn 1 tam giác (103.008) một chút. Xác nhận ĐG-03 mục 10.2.
4. **`\GeoOptimize` đo được 20 s** (3 lần, 20,03–20,09 s), **không phải 59 s** như ĐG-03 #11. Tôi **không giải thích được** chênh lệch này: `fastgeo.sty` không đổi giữa hai lần đo. Cả tải máy lúc đó (không được ghi lại), lịch điều phối lõi hiệu năng/lõi tiết kiệm điện của CPU lai, lẫn nhiệt độ đều là ứng viên, nhưng tôi chưa kiểm chứng cái nào. Mục tiêu "≤ 10 s" ở Tác vụ 5.5 nên tính từ số đo mới (cải thiện 2 lần), không phải từ 59 s.
5. **Thời gian tuyệt đối thay đổi giữa các phiên đo tới ±50%, theo cả hai chiều.** B1 N=40: 30,6 s (ĐG-03 mục 2.3) so với 45,1 s ở đây; B3: 59 s so với 20 s; B2: 267 s so với 109 s (lần đó có chạy song song, đã ghi trong ĐG-03). Trong **cùng một phiên** các lần lặp rất sát nhau (min–max lệch ≤ 3% cho các kịch bản ≥ 1 s, trừ N=10 lệch ~18%). Vì vậy: **chỉ so sánh trước/sau trong cùng một phiên đo, cùng máy; không dùng số tuyệt đối từ phiên khác (kể cả ĐG-03) làm mục tiêu.** Mọi phép so sánh ở Pha 5 nên chạy lại bản gốc ngay trước bản vá.
6. **Bộ nhớ chính, ví dụ thật:** ví dụ Feuerbach dùng ~972.000 ký tự pool (≈ 18% trần) và mất 5,5 s; VMO 2024 dùng ~642.000 (≈ 12%). Tài liệu thực tế còn xa trần, nhưng một tài liệu loạt bài tập sinh nhiều hình sẽ chạm trần.

### 3.5. Độ phủ lệnh

| Chỉ số | Số lệnh (trên 103) |
|---|---|
| Có kiểm tra số trong bộ QA | 34 |
| Được tài liệu/ví dụ mẫu dùng (chỉ biên dịch + golden) | 36 |
| Có ít nhất một trong hai | **53** |
| Chỉ được ví dụ mẫu dùng, không có kiểm tra số | 19 |
| **Không có kiểm thử nào** | **50** |

Phép đếm tìm tên lệnh `\Geo…` trong các tệp thử. Nhiều lệnh không có là vỏ bọc mỏng của `\GeoLine/\GeoPoint{type=…}`, mà chức năng nền (40 giá trị `type=` khác nhau) đã được kiểm. Nhưng **các lệnh có chức năng riêng chưa được kiểm** gồm: `\GeoDistance`, `\GeoLocusPlot` (chỉ có ca golden hình vẽ), `\GeoAutoClip`, `\GeoMarkAngle`, `\GeoLegendBox`, `\GeoAngle`, `\GeoHomothety`, `\GeoTranslation`, `\GeoInversion` (qua `type=` thì có), `\GeoPolygonSignedArea`, `\GeoTerquemPoint/Circle`, `\GeoHaggeCircle`, `\GeoToBarycentric` (qua `type=` thì có). Đây là khoảng trống cần lấp **trước khi** sửa các lệnh đó (xem mục 7).

---

## 4. Phát Hiện Mới Khi Thực Hiện Pha 0

### 4.1. Kho chưa có commit nào (ảnh hưởng kế hoạch)

`git log` báo "your current branch 'main' does not have any commits yet". Tác vụ 6.2 của kế hoạch giả định "Git theo dõi lịch sử đủ để bỏ `.bak`". **Giả định đó sai**: hiện không có lịch sử nào. Xóa `.bak` hoặc sửa tệp gốc trước khi có commit đầu tiên là không đảo ngược được. Đây là lý do tôi không sửa hay di chuyển tệp nào ở Tác vụ 0.3. **Khuyến nghị: tạo commit đầu tiên trước khi bắt đầu Pha 1.** (Tôi chưa làm vì đó là quyết định của bạn; có ~300 tệp đang ở trạng thái `A`/`??`.)

### 4.2. Một tệp lạ trong thư mục: `COMMANDS.md`

Có `COMMANDS.md` (24,7 KB, tạo lúc 06:55, khi tôi đang làm việc) không do tôi tạo. Tôi không đọc kỹ, không sửa, không dùng. Ghi lại để bạn biết.

### 4.3. Chu vi elip của gói dùng xấp xỉ Ramanujan II; sai số lớn với elip dẹt

`\GeoEllipse` cho `perimeter` khớp công thức Ramanujan II tới 10⁻¹⁵, nhưng so với chu vi **đúng** (tính bằng trung bình số học-hình học):

| Elip (a : b) | Sai số tương đối so với chu vi đúng |
|---|---|
| 5 : 3 | 2,4·10⁻¹¹ |
| 10 : 1 | 1,2·10⁻⁵ |
| 100 : 1 | 2,4·10⁻⁴ |

Sổ tay có ghi "Ramanujan perimeter", nên đây là *xấp xỉ có công bố* chứ không phải lỗi; nhưng giá trị được in 16 chữ số, dễ bị đọc như chính xác. Bộ QA ghi hai ca elip dẹt là `XFAIL` với nhãn `ACCURACY`. **Không có trong ĐG-03.**

### 4.3b. `\GeoCircle{through=}` hỏng ở tỉ lệ ≤ 10⁻⁷ (không có trong ĐG-03)

Ca đầu tiên của tôi dùng ba điểm có tâm đường tròn tại gốc tọa độ và **cho kết quả đúng một cách tình cờ** (nghiệm bị đặt về (0,0) trùng tâm thật). Chỉ khi dời tâm đến (2s, 3s) mới lộ ra: ở s = 10⁻⁷ và 10⁻⁹, `\GeoCircle` qua ba điểm cho tâm (0,0) và bán kính sai (4,24·10⁻⁷ thay vì 10⁻⁷). Nguyên nhân là bộ Cramer 2×2 (ĐG-03 mục 17.1); bản vá A sửa được. **Bài học phương pháp:** các ca kiểm thử cần tránh cấu hình mà "kết quả rác = 0" trùng đáp án đúng.

### 4.4. `nan` có thể không in ra được như kế hoạch giả định

Kế hoạch Pha 2 (Tác vụ 2.1) dùng `nan` của `l3fp` làm giá trị "không xác định". Trong một thử nghiệm tối thiểu (chỉ nạp `expl3`, không `fastgeo`), `\fp_use:N \c_nan_fp`, `\fp_eval:n{0/0}` và `\fp_eval:n{nan}` đều báo `Use of \??? doesn't match its definition` và in `0`. Trong các tài liệu `fastgeo`, `nan` lại in ra là `nan` (ví dụ `\GeoVal` của trọng số tổng 0). Tôi **chưa tìm ra** lý do khác biệt. **Kết luận cho kế hoạch:** Trước khi Pha 2 dựa vào `nan`, cần một *thử nghiệm mẫu* xác nhận `nan` được tạo, lưu, in và so sánh đúng trong ngữ cảnh khả triển và không khả triển trên TeX Live 2025, và trên một bản TeX Live cũ hơn. Bộ QA đã xử lý bằng cách so sánh chuỗi in ra "nan" trong ca `degenerate`, nên nếu cơ chế in `nan` thay đổi, các ca này sẽ báo.

### 4.5. Triệu chứng `ppc` khác nhau tùy ngữ cảnh

Trong thử nghiệm riêng, `circle-tangent-ppc` cho `nan, nan, nan` (ĐG-03 #33). Trong ca `d09` (ba cấu hình liên tiếp trong cùng tài liệu), `min(r1, r2)` in ra `0`. Cả hai đều sai (và bộ QA đều ghi `XFAIL`), nhưng triệu chứng phụ thuộc ngữ cảnh. Chưa điều tra.

### 4.6. `lualatex` chạy bộ QA chậm hơn nhiều

28 ca QA mất ~6 s trên `pdflatex`/`xelatex` nhưng ~80 s trên `lualatex` (lần đo đầu). Chưa phân tích; nghi do nạp font/cache `luaotfload` ở lần chạy lạnh, không do `fastgeo`. Cần đo lại trước khi kết luận.

### 4.7. Lỗi nhỏ đã gặp khi chính tôi viết kiểm thử (đã sửa; ghi để minh bạch)

- `\GeoPrint` không khả triển nên không dùng được trong `\typeout`; dùng `\GeoVal` thay thế.
- Chạy `qa/golden.py record -k …` ban đầu **ghi đè** `status.json` bằng bản rỗng. Đã sửa (gộp thay vì thay thế) và ghi lại toàn bộ golden.
- Dùng `\GeoVal{x}^2` với `x` âm cho kết quả sai (bẫy ĐG-03 #14): tôi đã dùng ngoặc trong mọi biểu thức của bộ kiểm thử.

---

## 5. Quyết Định Và Lệch So Với Kế Hoạch

| Quyết định | Lý do |
|---|---|
| **Không sửa/di chuyển tệp gốc nào** (kể cả 5 tệp `test_*.tex` hỏng) | Kho chưa có commit nên không khôi phục được (4.1). Thay vào đó: `tests/regression/*_fixed.tex` có chú thích thay đổi và `qa/known_broken.json` |
| 3 trong 5 tệp hỏng sửa được bằng thay đổi tối thiểu (bọc `tikzpicture`, thêm `\usepackage{tikz}`, `\exp_not:N \node`, `\tl_to_str:N`); `test_line61` thêm một dòng in | Đó là lỗi của tệp thử nháp, không phải của gói |
| `test_diag`, `test_labels_ok` **giữ nguyên là hỏng** | Đó là lỗi của gói (ĐG-03 #35). Sẽ biên dịch sau Tác vụ 1.3; golden sẽ đổi và danh sách `known_broken.json` phải cập nhật (script báo nhắc) |
| Dùng Python cho bộ kiểm thử số học thay vì chỉ `l3build` | Cần so sánh có dung sai với giá trị tính độc lập; `.tlg` so sánh chuỗi chính xác. `l3build` chỉ giữ vai trò kiểm thử nhật ký nhỏ |
| `.gitignore` tối thiểu | Kế hoạch để `.gitignore` đầy đủ cho Pha 6; tôi chỉ thêm các mục do công cụ mới sinh ra |
| Ca `degenerate` mô tả **hành vi mục tiêu** (ví dụ giao hai đường song song ra `nan`) | Kế hoạch yêu cầu "ca thuật toán/suy biến ban đầu đỏ". Đây là quyết định thiết kế của kế hoạch (Pha 2), không phải sự thật về gói |
| Ca `d14` (khai báo lại `id`) ghi nhận hành vi hiện tại (ghi đè thầm lặng) | Kế hoạch (mục 2.3 bảng truy vết) chọn mặc định giữ `redefine=ok` |
| So sánh golden dùng ảnh xám 60 dpi, ngưỡng 24 mức xám | Cân bằng giữa kích thước kho (8,4 MB) và độ nhạy |

---

## 6. Hạn Chế Của Pha 0 (Trung Thực)

1. **Độ phủ kiểm thử còn thấp ở mức lệnh:** 50/103 lệnh công khai không có kiểm thử nào (3.5). Các lệnh Pha 5 sẽ đụng tới (`\GeoScopeBegin/End`, `\GeoClearWorkspace`, `\GeoOptimize`) đã có ca (d15, c07), nhưng `\GeoDistance`, `\GeoLocusPlot` (chỉ golden hình), `\GeoAutoClip` thì không.
2. **Hồi quy golden chỉ thấy sai lệch lớn hơn khoảng 0,1 pt về hình vẽ.** Dịch chuyển nhỏ chỉ bắt được khi giá trị tương ứng được in thành chữ. Phép phá hoại thử (cộng 0,05 vào kết quả) bị phát hiện, nhưng tôi **không** đo độ nhạy tối thiểu.
3. **Giá trị tham chiếu của tôi có thể sai.** Hai cài đặt độc lập đồng ý ở 426 kiểm tra, nhưng cả hai do cùng một người (tôi) viết, đối chiếu với các tính chất toán học nên lỗi hiểu nhầm chung (ví dụ quy ước của một lệnh) vẫn có thể lọt qua. Ca Apollonius ghi quy ước *hiện tại* của gói (PB/PA = k), không phải quy ước "đúng".
4. **Ca thống kê (ngẫu nhiên đều trong đĩa)** dùng hạt giống cố định với dung sai ~3 sai số chuẩn; kết quả xác định nhưng không phải kiểm định ngẫu nhiên đầy đủ.
5. **Số đo hiệu năng chạy một máy, một lần cho kịch bản chậm** (B1 N=100, N=200, B2). Tải CPU nền 3–24% không kiểm soát được. Phần giả thuyết "chi phí tăng theo số đối tượng" là suy luận từ số đo, chưa profile.
6. **Ba engine** chỉ được kiểm cho 28 ca QA đầu và 4 kiểm thử `l3build`, không cho golden (chỉ `pdflatex`) và không cho bench.
7. **Một phiên bản TeX Live duy nhất (2025).** Chưa thử bản cũ hơn (đã nêu ở Tác vụ 10.1).
8. **Một số ca sinh nhiều giả định về cú pháp** (khóa `weights`, `status-out`, `error-out`...) mà tôi lấy từ đọc mã và thử nghiệm của ĐG-03, không từ tài liệu (vì 83/103 lệnh vắng sổ tay).

---

## 7. Việc Nên Làm Tiếp (Trước Hoặc Cùng Pha 1)

1. **Tạo commit đầu tiên** cho toàn bộ cây hiện có (kể cả công cụ mới) để có điểm khôi phục (xem 4.1). Quyết định của bạn.
2. Chạy `python qa/qa.py run && python qa/golden.py check && l3build check` làm cổng xác nhận sau **mỗi** tác vụ của Pha 1.
3. Pha 1 sẽ làm các ca `XFAIL` tương ứng chuyển `XPASS`: Tác vụ 1.1 (`DG03 s.17.1/#21`: 10 kiểm tra), 1.2 (`DG03#2`: 3), 1.3 (`DG03#35`: 1 + 2 tệp golden), 1.4 (`DG03#5`: 1), 1.5 (`DG03#7`: 1). Gỡ dấu `xfail` tương ứng khi đó.
4. Bổ sung kiểm thử cho các lệnh chưa có (3.5), nhất là trước Pha 5 và Pha 7.
5. Thử nghiệm mẫu cho `nan` (4.4) **trước khi** bắt đầu Pha 2.
6. Điều tra giả thuyết "chi phí tăng theo số đối tượng" bằng profile (Tác vụ 5.1), nay có số đo cơ sở làm đối chứng.
