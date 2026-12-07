# Báo cáo thực hiện Pha 10: Phát hành và bảo đảm chất lượng (10/11/2026)

Kế hoạch: mục "Pha 10" của [`fix_evaluation_03_backend_strengths_weaknesses.md`](fix_evaluation_03_backend_strengths_weaknesses.md).
Số liệu do tôi chạy lại ở cuối pha; chưa commit, chưa gắn thẻ Git.

## 1. Kết quả tóm tắt

| Chỉ số | Trước Pha 10 (commit `370be15`) | Sau Pha 10 |
|---|---|---|
| Kiểm tra số học (3 engine) | 1265 PASS, **4 XFAIL** | **1289 PASS, 0 XFAIL, 0 FAIL**, giống hệt trên pdflatex, xelatex, lualatex |
| Ma trận engine × lớp × gói (`qa/matrix.py`) | chưa có | **51/51 ô PASS** (36 ô lớp, 15 ô gói), 0 SKIP |
| So với đầu ra của gói **gốc** (`qa/release_diff.py`) | chưa có | 52/55 tài liệu **giống hệt về văn bản và từng điểm ảnh**; 3 khác có chủ đích |
| 36 phát hiện đánh số của ĐG-03 (`qa/acceptance.py`) | | 33 FIXED, 3 DOCUMENTED, 0 FAIL |
| Golden | 74 tài liệu | 74 tài liệu giống hệt |
| `l3build check` | 11 kiểm thử | 11 kiểm thử xanh; `l3build ctan` tạo `fastgeo-ctan.zip` |
| Sổ tay | 0 lỗi, 0 cảnh báo | 0 lỗi, 0 cảnh báo (xelatex 121 s) |

## 2. Từng tác vụ

| Tác vụ | Trạng thái | Ghi chú |
|---|---|---|
| **10.1** Ma trận | **Xong cho TeX Live 2025; không làm được cho bản cũ** | `qa/matrix.py`: 12 lớp (`article`, `report`, `book`, `memoir`, `scrartcl`, `amsart`, `standalone`, `beamer`, `revtex4-2`, `llncs`, `elsarticle`, `IEEEtran`) × 3 engine, và 6 cấu hình gói (`hyperref`, `tikz`+`pgfplots`, `tcolorbox`, `babel[vietnamese]`+T5, `fontspec`+`unicode-math`, gộp). **Không có bản TeX Live cũ hơn trên máy** nên "Requires" chỉ là ước lượng: ghi trong README/UPGRADING rằng chỉ thử trên TeX Live 2025 và cần kernel có kiểu `e` (2022+) |
| **10.2** So sánh hình ảnh | **Xong** | `qa/release_diff.py` so golden của commit đầu (gói gốc) với bản hiện tại trên 55 tài liệu, văn bản và điểm ảnh từng trang. Kế hoạch đề nghị ≥ 10 ví dụ: ở đây 52 giống hệt. Ba tài liệu khác (Descartes: surd chính xác; Feuerbach: hình đã đúng; Apollonius: `-0` → `0`) đã xem từng khác biệt. `test_random_generators` từng khác (xem 3, mục 2) |
| **10.3** UPGRADING và cờ | **Xong** | `UPGRADING.md`; khóa mới `\GeoSetup{compat=2.1\|2.2}` (= `legacy-zero`, `triangle-objects=all`, `surd-search=false`); kiểm thử `d38`. Mục "No way back" ghi rõ cái gì **không** quay lại được |
| **10.4** Kiểm thử chấp nhận | **Xong, bằng bộ kiểm thử của kho, không bằng tệp thử gốc** | Các tệp thử của vòng 1–13 của ĐG-03 không còn nguyên văn trong kho; chúng được thể hiện bằng các ca QA (`d01`..`d39`, scale, correctness, mini). `qa/acceptance.py` ánh xạ từng phát hiện #1–#36 sang các ca đó (ánh xạ do tôi viết tay, tên ca được kiểm tồn tại, mọi kiểm tra phải đạt). Cả 4 XFAIL đã hết: xem 3 |
| **10.5** Quy trình phát hành | **Một phần: chuẩn bị xong, chưa gắn thẻ** | `CHANGELOG.md` có mục 2.2.0; `README.md` mới; `build.lua` cho `l3build ctan` (đã chạy thành công, gói gồm `.sty`, sổ tay `.tex`+`.pdf`, phần sinh tự động, README, CHANGELOG, UPGRADING); `docs/compatibility.md`. **Chưa tạo thẻ Git** (cần commit trước); **chưa chọn giấy phép** (xem 4) |

## 3. Việc tìm thấy và sửa trong pha này

1. **Hai XFAIL còn lại do lỗi thật đã được sửa** (kế hoạch 10.4 buộc "xanh hoặc ghi giới hạn"; tôi chọn sửa):
   - Điểm Fermat (`<T>_fermat`, `_fermat1`, `_torricelli`, `_fermat2`) sai từ bản gốc: trọng số dùng `S_A + √3·S` thay cho `√3·S_A + S`. Tôi tìm lại công thức từ `b·c·sin(A+60°)`, đối chiếu với lặp Weiszfeld và với dựng hình tam giác đều (cho cả tam giác có góc > 120°, khớp 1e-15). Kiểm thử `d39`; bảng trong sổ tay vốn đã ghi công thức đúng.
   - Chu vi elip dùng xấp xỉ Ramanujan (sai 2e-11 đến 2,4e-4); nay dùng trung bình số học-hình học, khớp oracle 1e-15 kể cả a:b = 10⁶:1.
2. `test_random_generators.tex` Test 8 (gõ `##1` ở mức cao nhất) **đọc các đối tượng không tồn tại** và chỉ "đạt" vì đối tượng thiếu đọc thành 0 (ĐG-03/Pha 2 đã ghi nhận nhưng tôi để nguyên bài thử báo FAILED trong golden). Đã sửa bài thử: nay 14/14 đạt thật, và tài liệu giống hệt bản gốc về văn bản.
3. Tham số `prefix` của `\GeoSetup` được khai báo nhưng **không được dùng ở đâu** (không có tác dụng); ghi trong sổ tay thay vì lờ đi.

## 4. Những điều chưa làm hoặc chưa chắc (trung thực)

1. **Không có bản TeX Live cũ, Linux hay macOS để thử**: mọi tuyên bố tương thích chỉ cho TeX Live 2025 trên Windows. "Cần LaTeX 2022 trở lên" là suy luận (kiểu `e` của `expl3`), không phải kết quả thử.
2. **Chưa gắn thẻ `v2.2.0` và chưa chọn giấy phép.** Kho không có tệp giấy phép; không thể đưa lên CTAN trước khi chọn (README ghi rõ). Tôi không tạo thẻ vì chưa có commit phát hành.
3. Ánh xạ #1–#36 → ca kiểm thử trong `qa/acceptance.py` là phán đoán của tôi; một phát hiện được coi là FIXED khi các ca nêu tên đều đạt, không chứng minh rằng các ca đó bao phủ mọi biến thể của phát hiện. Ba mục DOCUMENTED (#3, #11, #15) là giới hạn đã ghi, không phải đã sửa.
4. `fastgeo-manual.pdf` (tệp đã được theo dõi trong kho) thay đổi do biên dịch lại; có thể là nhiễu nhị phân trong commit.
5. `compat=2.1` **không** hoàn nguyên: dung sai tương đối, `format=frac` chặt hơn, `-0` → `0`, `.d` của mặt phẳng, `\GeoNum`, các sửa kết quả sai (Fermat, chu vi elip, ppc, ...). Mục "No way back" của `UPGRADING.md` nói rõ.
6. Các điểm Fermat đổi kết quả: tài liệu nào dùng chúng sẽ đổi (không có ví dụ nào của kho dùng).
7. Chưa kiểm thời gian biên dịch tuyệt đối của ma trận; ma trận chỉ đo đúng/sai.
