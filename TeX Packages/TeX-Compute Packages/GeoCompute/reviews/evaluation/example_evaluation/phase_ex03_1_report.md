# Báo Cáo Pha 1 (kế hoạch `FIX-EVAL-EXAMPLE-03`): Sửa Kết Quả Sai Thầm Lặng Của `\GeoAssert`

Kế hoạch: `fix_example_evaluation_03.md`, mục 5. Mã: `src/fastgeo-extra.code.tex`, `src/fastgeo-core.code.tex`, `src/fastgeo-point.code.tex`.

## 1. Đã làm

| Bước kế hoạch | Kết quả |
|---|---|
| 0.4 / 1.7 ca đỏ trước | `tests/degenerate/d40_assert_arity.tex`: mỗi lệnh thử với danh sách đúng, và với một đối tượng sai ở **từng vị trí** (1, 3, 4, 5 ...), cùng số đối tượng sai. Chạy trên 2.2.0: 9 trong 26 kiểm tra đỏ (`col_bad5`, `col_bad4`, `col_one`, `col_two`, `cyc_bad5`, `con_bad4`, `ort_three`, ...), đúng như N1/N2 |
| 1.1 kiểm số đối tượng | `\__fastgeo_assert_arity:nnnnn`: Collinear ≥3, Concyclic ≥4, Concurrent ≥3, Orthogonal và Tangent đúng 2. Sai số lượng → một cảnh báo (`assert-arity`), trạng thái `FAIL`, `error-out` = `nan` |
| 1.2–1.4 duyệt mọi đối tượng | `\__fastgeo_assert_variadic:nNN`: Collinear (đường qua hai điểm đầu), Concyclic (đường tròn qua ba điểm đầu), Concurrent (giao hai đường đầu); sai số báo cáo là **lớn nhất** trên các đối tượng còn lại |
| 1.6 đường lui | `\GeoSetup{compat=2.1\|2.2\|2.3}` (thêm `2.3`) và khóa `assert-legacy`. Ở chế độ cũ, đối tượng thừa bị bỏ qua kèm cảnh báo `assert-extra-ignored`; số đối tượng dưới mức tối thiểu vẫn bị báo ở cả hai chế độ |
| Tài liệu | `tools/reference_data.py` → `reference-commands.tex` (sinh lại, `--check` xanh), `UPGRADING.md`, `CHANGELOG.md` |
| Ca thứ hai | `tests/degenerate/d41_assert_compat.tex`: hành vi mặc định, dạng khóa (`point1=`...), `compat=2.2`, quay lại `2.3` |

Quyết định chính sách 0.2 (mặc định mới là FAIL kèm cảnh báo, cờ lùi `compat=2.2`) tôi áp dụng đúng như đề xuất trong kế hoạch; **người sở hữu chưa xác nhận riêng** quyết định này.

## 2. Số liệu sau sửa

| Cổng | Kết quả |
|---|---|
| `texlua tools/assemble.lua --check` | khớp `src/` |
| `qa/qa.py run` pdflatex / xelatex / lualatex | **1325 PASS**, 0 FAIL, 0 XFAIL, 0 XPASS (1289 trước + 36 ca mới: d40 26, d41 10) |
| `qa/golden.py check` | 74 tài liệu cũ **giống hệt**; 18 "difference" là 18 ví dụ IMO chưa từng được ghi vào golden (`new document not in golden`), không phải hồi quy |
| `l3build check` | All checks passed |
| `qa/matrix.py` | 51/51 |
| `qa/acceptance.py` | 36 phát hiện: 33 FIXED, 3 DOCUMENTED, 0 FAIL |
| lint điều kiện, thông báo, biến, độ dài hàm | không phát hiện mới |
| Sổ tay (xelatex, 2 lượt) | 0 lỗi; 24 `Overfull \hbox`, **không cái nào ở các mục `\GeoAssert` đã sửa** (nằm rải rác trong phần tham chiếu sinh tự động). Tôi chưa đo số Overfull trước thay đổi (nhật ký đã commit là từ ngày 3/11, cũ) |
| Bước 1.8: 18 ví dụ IMO | biên dịch bằng `fastgeo.sty` cũ (HEAD) và mới, so `pdftotext`: **18/18 giống hệt**. Chúng chứa `\GeoAssert` trong văn bản mã nhưng không in PASS/FAIL, nên không có tài liệu nào đổi |

## 3. Phát hiện thêm khi làm (chưa sửa)

- **N11**: họ `\GeoIf...` cùng lỗi: `\GeoIfCollinear{A,B,C,X}` với X không thẳng hàng cho `yes`; `\GeoIfCollinear{A,B}` cho `yes` không cảnh báo (thử một bộ điểm, một lệnh). Chưa quét `\GeoIfConcyclic`, `\GeoIfConcurrent` và các lệnh còn lại. Đã thêm vào kế hoạch. Đề xuất làm thành Pha 1b với cùng khung `arity`/`variadic` và cùng cờ `assert-legacy`.
- Ba điểm đầu của `\GeoAssertConcyclic` thẳng hàng → `nan`, FAIL, một cảnh báo (không tự chọn bộ ba khác như kế hoạch 1.3 đề xuất). Đã ghi trong tài liệu: người dùng đặt ba điểm không thẳng hàng lên trước.
- Lệnh `\GeoAssertConcurrent` khi hai đường đầu song song: dùng nhánh định thức đã có, không thử cặp khác. Chưa có ca thử riêng cho trường hợp này.

## 4. Chưa làm / chưa kiểm chứng

- `docs/fastgeo-api-reference.md` và `COMMANDS.md` **chưa cập nhật** (không có công cụ sinh trong `tools/`; mô tả cũ "ba điểm", "bốn điểm" còn đó).
- `docs/compatibility.md` chưa nhắc `compat=2.3`.
- Phiên bản vẫn 2.2.0 (`src/VERSION`); lựa chọn `compat=2.3` đã có nhưng việc tăng số phiên bản để Pha 7.
- Chỉ thử trên TeX Live 2025 (pdflatex, xelatex, lualatex).
