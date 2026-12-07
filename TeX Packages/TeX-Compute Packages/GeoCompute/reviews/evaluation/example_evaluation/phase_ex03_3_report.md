# Báo Cáo Pha 3 (kế hoạch `FIX-EVAL-EXAMPLE-03`): Lệnh Dựng Hình Còn Thiếu

Kế hoạch: `fix_example_evaluation_03.md`, mục 7. Mã: `src/fastgeo-extra.code.tex` mục 6.8, các điểm gọi trong `fastgeo-solve-main`, `fastgeo-point`, `fastgeo-solve`.

## 1. Đã làm, đối chiếu với các bước của kế hoạch

| Bước | Giới hạn | Cách làm | Khác với kế hoạch |
|---|---|---|---|
| 3.1 | N3 | `\GeoSolve{type=tangent-points, point=, circle=, points-out={T1,T2}, lines-out={t1,t2}}` | Không làm `\GeoLine{tangents-from=}` (đã có `lines-out=`) |
| 3.2 | N4 | `type=arc-midpoint, circle=, from=, to=, ref-point=C` hoặc `which=1\|2` | Dùng khóa `ref-point` sẵn có thay vì khóa mới `not-containing` |
| 3.3 | N5 | `type=segment-segment-intersect`, `type=segment-circle-intersect`, khóa mới `domain=segment\|ray\|line` | **Không** thêm `domain` vào `line-line-intersect` (đối tượng đường không nhớ đầu mút; cần danh sách điểm, nên dùng hai type mới) |
| 3.4 | A13 | `type=reflect, line=, across=, line-out=` | như kế hoạch |
| 3.5 | A14 | `type=parallel-tangents` | như kế hoạch (`lines-out`) |
| 3.6 | A15 | `\GeoPoint{type=parallelogram, of={A,B,C}}` | như kế hoạch |
| 3.7 | A10 | `\GeoPoint{type=tangent-contact, of={K1,K2}}`, ngưỡng tương đối `\GeoSetup{tol=}` | như kế hoạch |
| 3.8 | A16 | `type=isogonal-line` (chỉ lấy hướng của đường), `type=angle-copy` (quay điểm quanh đỉnh theo góc có dấu) | như kế hoạch |
| 3.9 | N6 | `type=line-bisector, lines=, which=1\|2` | như kế hoạch |
| 3.10 | E2 | `\GeoIfInside[tol=,strict=]{P}{A,B,C}{..}{..}`, `\GeoAssertInside{P,A,B,C}` | như kế hoạch |
| 3.11 | A17 | Trung trực ∩ cung = `arc-midpoint` (đã có). Ba tiện ích còn lại (cát tuyến song song, tam giác biết cạnh và hai góc, tứ giác ngoại tiếp) **không làm**: định nghĩa mơ hồ trong EVAL, chưa có yêu cầu cụ thể | quyết định "không làm" |

Mọi trường hợp không xác định cho `nan` và đúng một cảnh báo (điểm trong đường tròn không có tiếp tuyến, hai đường song song, tâm tiếp xúc khi hai đường tròn không tiếp xúc, ...). Chỉ hình phẳng 2D. Không có ngưỡng tuyệt đối mới: mọi so sánh theo kích thước hình (các hằng 1e-12 là tỉ lệ so với độ dài hoặc tham số không thứ nguyên).

## 2. Kiểm thử

- `tests/degenerate/d44_constructions.tex` (96 kiểm tra), viết **trước** khi cài đặt (trên bản chưa cài đặt: 57 kiểm tra FAIL, 39 PASS là các ca `nan`/suy biến; 47 lỗi TeX vì `type=` chưa có). Giá trị mong đợi do Python tính độc lập: tiếp điểm bằng phương pháp góc (`acos(r/d)`), điểm giữa cung bằng hình học đối xứng, đường bằng tích có hướng. Gồm ca suy biến và đúng 13 cảnh báo, mỗi cảnh báo đã đối chiếu với từng ca.
- `tests/scale/s_constructions.tex` (32 kiểm tra): cùng hình ở kích thước 1e3, 1, 1e-3, giá trị chia cho kích thước.
- `examples/mini/15-constructions-more.tex` (mới) và `12-predicates` (thêm `GeoIfInside`/`GeoAssertInside`): giá trị do `qa/mini_oracle.py` tính độc lập.
- Sổ tay: nhóm mới "More constructions" (11 mục) và 2 mục `GeoIfInside`/`GeoAssertInside`; `tools/make_reference.py` được mở rộng để một hộp tham chiếu có thể mang tên "lệnh + chế độ". Đã xem trang 123.

| Cổng | Kết quả |
|---|---|
| `qa/qa.py run` pdflatex / xelatex / lualatex | **1610 PASS**, 0 FAIL/XFAIL/XPASS (1454 trước + 156) |
| assemble --check, make_reference --check, mini_oracle --check, coverage (120/120) | đạt |
| golden: 74 tài liệu cũ; l3build; matrix 51/51; acceptance 0 FAIL; 3 lint; độ dài hàm | không đổi / đạt |
| sổ tay xelatex | 0 lỗi; 27 `Overfull \hbox` (24 trước Pha 3: thêm 3, trong phần tham chiếu mới, chưa chỉnh) |

## 3. Lỗi tôi gây ra và đã sửa trong pha này

- Một lệnh `sed` sửa số cảnh báo kỳ vọng của `d42` đã sửa nhầm luôn ca `d38_compat_flags` (từ Pha 10): phát hiện nhờ 1 FAIL trên cả 3 engine, đã khôi phục (`git diff` xác nhận không còn dòng bị xóa).
- Tên hàm có chữ số (`__fastgeo_p3_...`) bị TeX tách ở chữ số; đổi thành `__fastgeo_cons_...`.
- Dùng `<=` / `>=` trong `\fp_compare:nNn` (không hợp lệ) ở 7 chỗ; đổi sang `\fp_compare:n`.

## 4. Chưa làm / chưa kiểm chứng

- `\GeoSolve{type=reflect, line=...}` đổi hành vi: trước đây `line=` bị bỏ qua và kết quả là `nan`; không có tài liệu nào trong kho bị đổi (golden không đổi); đã ghi trong CHANGELOG, chưa ghi trong UPGRADING.
- `isogonal-line` không kiểm tra đường L có đi qua đỉnh A hay không (chỉ dùng hướng).
- `arc-midpoint` không kiểm tra A, B nằm trên đường tròn.
- Chỉ thử trên TeX Live 2025; chỉ 2D (không có phiên bản 3D của các lệnh mới).
- `docs/fastgeo-api-reference.md`, `COMMANDS.md` chưa cập nhật (như hai pha trước).
- N11 (`\GeoIf...` bỏ qua đối tượng thừa) vẫn chưa sửa.
