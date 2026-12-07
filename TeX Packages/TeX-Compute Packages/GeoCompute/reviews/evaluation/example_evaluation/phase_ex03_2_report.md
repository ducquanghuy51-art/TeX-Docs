# Báo Cáo Pha 2 (kế hoạch `FIX-EVAL-EXAMPLE-03`): Bổ Sung Họ `\GeoAssert`

Kế hoạch: `fix_example_evaluation_03.md`, mục 6. Mã: `src/fastgeo-extra.code.tex` (mục 6.6b).

## 1. Đã làm

| Bước | Lệnh | Giới hạn | Sai số (đều tương đối, không ngưỡng tuyệt đối mới) |
|---|---|---|---|
| 2.1 | `\GeoAssertParallel{L1,L2}` | B6 | \|u×v\| / (\|u\|\|v\|); hai đường trùng nhau thì PASS; dùng được cho hai mặt phẳng |
| 2.2 | `\GeoAssertMidpoint{M,A,B}` | B7 | \|M−(A+B)/2\| chia cho max(\|AB\|,\|MA\|,\|MB\|); ba điểm trùng nhau thì PASS |
| 2.3 | `\GeoAssertEqualDistances{A,B,C,D,...}` | B13 | theo cặp; max \|d_i−d_1\|/max(d_i,d_1); số điểm lẻ hoặc dưới 4 thì FAIL + cảnh báo |
| 2.4 | `\GeoAssertBisector{P,A,B,C}` | B8 | \|∠BAP−∠PAC\|/π (phân giác ngoài cho 1/2) |
| 2.5 | `\GeoAssertSupplementary{A,B,C,D,E,F}` | B9 | \|∠ABC+∠DEF−π\|/π |
| 2.6 | `\GeoAssertPower{P,K,value}`, `\GeoAssertEqualPower{P,K,Q,L}` | B11 | \|pow−v\|/max(\|pow\|,\|v\|,r²) |
| 2.7 | `\GeoAssertBetween{A,M,B}` | B12 | max(\|AM×AB\|/\|AB\|², −t, t−1, 0) |

Cùng bộ điều phối của Pha 1: số đối tượng sai → một cảnh báo, FAIL, `error-out`=`nan`. Đường tròn trong `Power` là đường tròn phẳng (`cx`, `cy`, `r`).

**Không làm (2.8, B10, chu vi hai đường gấp khúc)**: chưa có cú pháp rõ ràng (hai danh sách điểm), và chỉ một ví dụ (IMO 2021) cần. Có thể thay bằng `\GeoAssertEqualDistances` cho từng đoạn hoặc so hai tổng `\GeoDistance` bằng tay. Mở lại khi có nhu cầu.

## 2. Kiểm thử

- `tests/degenerate/d42_assert_more.tex` (70 kiểm tra): mỗi lệnh có ca PASS, ca FAIL **với sai số khớp giá trị Python tính độc lập** (tol 1e-9 tương đối), ca suy biến, ca sai số lượng. Viết trước khi cài đặt: đỏ (44 FAIL) rồi xanh.
- `tests/scale/s_assert_more.tex` (50 kiểm tra): cùng một hình ở kích thước 1e3, 1, 1e-3, mọi lệnh cho cùng kết luận cả ca PASS lẫn FAIL (bằng chứng không có ngưỡng tuyệt đối).
- `examples/mini/12-predicates.tex` thêm 9 dòng; giá trị mong đợi do `qa/mini_oracle.py` tính độc lập (từ tọa độ), không gõ tay.
- Sổ tay: 8 mục tham chiếu mới (sinh từ `tools/reference_data.py`), đã nhìn trang 112 của PDF: công thức hiển thị đúng.

| Cổng | Kết quả |
|---|---|
| `qa/qa.py run` pdflatex / xelatex / lualatex | **1454 PASS**, 0 FAIL/XFAIL/XPASS (1325 trước; +79 ca d42/mini, +50 ca scale) |
| assemble --check, make_reference --check, mini_oracle --check | khớp |
| golden (74 tài liệu cũ), l3build, matrix 51/51, acceptance (0 FAIL), 3 lint | không đổi / đạt |
| Sổ tay xelatex | 0 lỗi (24 Overfull như trước Pha 1, không ở các mục mới) |

## 3. Ghi chú và điều chưa kiểm chứng

- Cảnh báo "cạnh có độ dài 0" của `\GeoAssertBisector` xuất hiện **hai lần** khi P trùng đỉnh (một lần cho mỗi góc); thông báo có `''` rỗng thay tên đối tượng (cùng kiểu với `\GeoAngle`). Chưa chỉnh.
- `Bisector` nhận cả tia đối của phân giác trong (hai góc cùng bằng π − α/2); đã ghi trong sổ tay.
- Chưa thử với đối tượng 3D (điểm có `z`, mặt phẳng) ngoài những gì mã dùng chung; chỉ test 2D.
- `Power` chỉ cho đường tròn phẳng; mặt cầu chưa hỗ trợ.
- `docs/fastgeo-api-reference.md` và `COMMANDS.md` vẫn chưa cập nhật (như báo cáo Pha 1).
- N11 (họ `\GeoIf...` bỏ qua đối tượng thừa) vẫn chưa sửa.
