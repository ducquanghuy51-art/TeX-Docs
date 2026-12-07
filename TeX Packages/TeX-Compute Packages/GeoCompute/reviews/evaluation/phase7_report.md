# Báo cáo thực hiện Pha 7: Công thái học API (10/11/2026)

Kế hoạch: mục "Pha 7" của [`fix_evaluation_03_backend_strengths_weaknesses.md`](fix_evaluation_03_backend_strengths_weaknesses.md).
Số liệu do tôi chạy lại ở cuối pha; chưa commit. Quy ước tổng hợp: [`docs/api-conventions.md`](../docs/api-conventions.md).

## 1. Kết quả tóm tắt

| Chỉ số | Trước Pha 7 (commit `283b581`) | Sau Pha 7 |
|---|---|---|
| Kiểm tra số học (3 engine) | 975 PASS, 7 XFAIL | **1036 PASS, 4 XFAIL, 0 FAIL**, giống hệt trên pdflatex, xelatex, lualatex |
| XFAIL còn lại | `-0` (3), elip (2), Fermat (2) | elip (2), Fermat (2): ba XFAIL `-0` đã hết |
| Golden (60 tài liệu) | giống hệt | giống hệt **sau khi ghi lại 1 tài liệu**: `test_apollonius_solvers` in `(-2, 0)` thay cho `(-2, -0)` (đúng ý định của 7.4) |
| `l3build check` | 9 kiểm thử | 10 kiểm thử xanh (mới `fastgeo-010-phase7`; `fastgeo-008-phase4.tlg` lưu lại vì `(-5, -0)`, `(1, -0)` thành `0`) |
| Lint, kiểm tra ráp | sạch | sạch |
| Hiệu năng (A/B xen kẽ B4 N200, 3 cặp) | | tỉ số 1,019 (khoảng 0,997 .. 1,031): trong nhiễu đo; chi phí là một phép so sánh chuỗi mỗi lần đọc giá trị |

## 2. Từng tác vụ

| Tác vụ | Trạng thái | Ghi chú |
|---|---|---|
| **7.1** `\GeoValP` | **Xong** | Mở rộng được, trả `(giá_trị)`; `\GeoVal` giữ nguyên. Kiểm thử: `\GeoValP{Z.x}^2 = 0.25` với `Z.x = -0.5`; nan cho `(nan)` |
| **7.2** Khóa tương tự | **Một phần** | Xong: `barycentric=` cho `type=barycenter` và `weights=`/`pos=` cho `type=barycentric`; thiếu trọng số thì cảnh báo và `nan` (trước: hàng loạt lỗi TeX mức thấp); `result=` đặt tên đối tượng cho mọi loại bộ giải (điểm, đường, đường tròn, số). **Chưa**: bảng tham chiếu "trường đầu ra mỗi lệnh" (thuộc Pha 9); `type=distance` vẫn không đọc `dist-out` (có từ trước) |
| **7.3** Vỏ bọc | **Một phần** | `\GeoMidpoint` nhận cả dạng vị trí lẫn dạng khóa (kể cả `[points=..]{id=..}`). `\GeoDistance` đã nhận cả hai từ trước (xác nhận bằng kiểm thử). **Chưa** đổi 6 vỏ bọc chỉ-vị-trí khác (`\GeoPointReflect`, `\GeoPerpendicularLineFromPoints`, `\GeoOrthocenter`, `\GeoAngleBisector`...): dạng `\GeoPoint{type=..}` tương ứng nhận khóa; ghi trong `docs/api-conventions.md` |
| **7.4** `-0` | **Xong** | Chuẩn hóa tại mọi nơi in số cho người dùng: đọc thanh ghi (`\GeoVal`), `\GeoCalc`, `\GeoNum`, định dạng `raw/dec/frac/surd` (cả khi làm tròn ra -0), tọa độ TikZ, thông điệp chẩn đoán. Tiêu chí "tâm cầu in `0 | 0 | 0`" đạt (d13) |
| **7.5** Trục 3D | **Xong** | `axes=xy-depth` (mặc định, không đổi) hoặc `x-horizontal` (quay mặt phẳng ngang +90°, giữ chiều); áp dụng cho mọi phép chiếu của điểm 3D và mục tiêu của phối cảnh. Sổ tay có hàng khóa mới |
| **7.6** Pappus | **Xong** | Ghi thứ tự lục giác và quy ước X, Y, Z (Y và Z của Pascal là Z và Y theo tên thường dùng của Pappus: xem `docs/api-conventions.md`). Giao diện mới `\GeoPappusLine[keys]{A1,A2,A3 ; B1,B2,B3}` tự sắp thứ tự; dạng khóa cũ giữ nguyên |

## 3. Kiểm thử mới (viết trước khi sửa, thấy đỏ rồi mới sửa)

- `tests/degenerate/d31_api_ergonomics.tex` (38 kiểm tra): trước khi sửa 21 FAIL; sau sửa 38 PASS, 0 lỗi, 0 cảnh báo.
- `d32_barycentric_missing_weights.tex`: thiếu trọng số cho `nan` và đúng 2 cảnh báo.
- `d33_pappus_ordered.tex`: ba điểm Pascal tính độc lập bằng phân số, cộng tuyến, trùng với dạng lục giác viết tay.
- `d13` (`-0`): bỏ đánh dấu XFAIL.
- `testfiles/fastgeo-010-phase7.lvt` (+ `.tlg`).

## 4. Những điều chưa làm hoặc chưa chắc (trung thực)

1. **Thay đổi hành vi nhỏ**: văn bản "-0" không còn xuất hiện; mã người dùng so sánh chuỗi với `-0` sẽ khác (khó có). `\GeoMidpoint` có thêm đối số tùy chọn `[..]` đứng trước: văn bản `\GeoMidpoint[` theo sau là dấu `[` bất thường sẽ bị hiểu là khóa.
2. Tài liệu người dùng định nghĩa lại `\GeoMidpoint{m m m}` trong phần mở đầu (ví dụ VMO 2010) vẫn dùng định nghĩa của họ; gói chỉ định nghĩa khi chưa có (hành vi cũ).
3. `result=` đặt cùng một tên cho nhiều khóa đầu ra. Bộ giải chỉ đọc khóa đúng loại của nó, nên đến nay không gây đụng độ; chưa có kiểm thử cho **mọi** loại bộ giải (chỉ circle, distance, reflect, triangle-area, point). Với bộ giải có nhiều đầu ra cùng loại, `result=` chỉ đặt tên cho đầu ra chính.
4. `axes=x-horizontal` chưa được kiểm thử bằng hình vẽ so sánh bằng mắt; chỉ kiểm tra các số `u, v, w` trên ba điểm trục với `view={0,0}` (ortho). Phối cảnh có xoay mục tiêu nhưng chưa có kiểm thử số riêng.
5. Biên dịch `fastgeo-manual.tex` vẫn báo 80 lỗi `Unknown function nan` (PGF) **giống hệt trước Pha 7** (đã so sánh trên commit `283b581`); đây là việc của tác vụ 9.5.
6. Các chuỗi lưu trong `prop` (giá trị `u,v,w` của `coords-out`) chưa qua chuẩn hóa `-0` (không in ra trực tiếp); các giá trị người dùng tự đưa qua `\fp_eval:n` vẫn có thể in `-0` (ngoài phạm vi).
7. Tôi đã dùng `git stash` một lần để lấy bản `HEAD` làm mốc so sánh sổ tay rồi `stash pop`; cây làm việc nguyên vẹn (đã kiểm tra bằng `git status` và ráp lại `fastgeo.sty`). Lần chạy lint ngay sau đó báo `fastgeo.sty` không khớp `src/` (tệp ráp cũ); đã ráp lại và chạy lại toàn bộ cổng.
