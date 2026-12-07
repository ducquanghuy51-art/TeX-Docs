# Báo cáo thực hiện Pha 4: Sửa thuật toán (10/11/2026)

Kế hoạch: mục "Pha 4" của [`fix_evaluation_03_backend_strengths_weaknesses.md`](fix_evaluation_03_backend_strengths_weaknesses.md).
Số liệu do tôi chạy lại ở cuối pha; chưa commit.

## 1. Kết quả tóm tắt

| Chỉ số | Trước Pha 4 (commit `67189dd`) | Sau Pha 4 |
|---|---|---|
| Kiểm tra số học (3 engine) | 854 PASS, 21 XFAIL | **930 PASS, 5 XFAIL, 0 FAIL**, giống hệt trên pdflatex, xelatex, lualatex |
| XFAIL còn lại (5) | | `-0` in ra (DG-03 #28, 3), chu vi elip xấp xỉ Ramanujan (2) |
| Golden (60 tài liệu) | giống hệt | giống hệt |
| `l3build check` | 7 kiểm thử | 8 kiểm thử xanh (thêm `fastgeo-008-phase4`; `fastgeo-006-phase2` sửa lại, xem 3) |
| Red-first (gói Pha 3) | | thất bại: d04 2/10, d07 6/8, d08 13/16, d09 16/18, d28 3/7, d29 12/14, d30 4/9 |
| Hiệu năng (A/B xen kẽ so với Pha 3) | | B4 1.004, tam giác N010 1.007, vmo_2024 1.002: không đổi |

## 2. Từng tác vụ

| Tác vụ | Trạng thái | Nguyên nhân gốc (đã xác định trước khi sửa) |
|---|---|---|
| **4.1** `circle-tangent-ppc` | **Xong** | **Hai nguyên nhân, không phải giả thuyết của kế hoạch** (Cramer thừa đối số): (1) `atan2(...)` không tồn tại trong l3fp (phải là `atan(y, x)`): đây là nguồn `nan` và lỗi cứng ở cấu hình tổng quát; (2) phương pháp giao điểm V của AB với trục đẳng phương **hỏng về mặt thuật toán** khi trục song song AB (cấu hình đối xứng, (a)) hoặc không tồn tại (đường tròn phụ đồng tâm, (c)). Thay bằng một phương trình bậc hai cho vị trí tâm trên trung trực AB. Cả bốn cấu hình: (a), (b), (c) đúng đến 4e-16; (d) một điểm trên đường tròn: một nghiệm, `solution=2` ra cùng đường tròn (nghiệm kép); (e) một điểm trong, một điểm ngoài: `nan` + thông điệp; (f) sai kiểu: thông điệp |
| **4.2** `circle-tangent-ppl` ∥ | **Xong** | Phương pháp dùng giao điểm V của AB với đường thẳng, không tồn tại khi ∥. Nhánh mới `(h²−e₀²)/(2e₀e₁)`, nhánh không song song **không đổi**. Kiểm tra: đường ngang, dọc (hai phía), xiên (tâm (0, 25/8)), `solution=2` ra `nan` + thông điệp, đường chứa A và B ra `nan` + thông điệp |
| **4.3** `type=monge`+`through=` | **Xong** | **Giả thuyết của kế hoạch đúng**: `\clist_if_empty:NT {..} {..} {..}`; nhóm thứ ba chạy vô điều kiện. **Quét toàn gói** bằng `qa/lint_conditionals.py` (mới, chạy trong `qa.py run`): tìm ra **một lỗi nữa** cùng loại, ở `type=chord-of-length` với `midpoint=` (`\tl_if_blank:VF A B`: B luôn chạy, nên trung điểm bị bỏ qua). Đã sửa; không còn trường hợp nào |
| **4.4** `type=newton` 4 đường | **Xong** (tùy chọn) | Bốn đường: các trung điểm của hai đường chéo nối đỉnh đối của tứ giác toàn phần; cùng đường thẳng với dạng bốn điểm. Loại sai/trộn: thông điệp + `nan` (mỗi thông điệp một lần). Hai cạnh đối song song: `nan` |
| **4.5** Đường chéo nhau 3D | **Xong, nhưng khác dự kiến** | Giải pháp tồn tại sẵn: `\GeoSolve{type=skew-lines}` (chân, khoảng cách, đường vuông góc chung), **chưa ai kiểm thử**; kiểm tra thấy nó đúng. Thêm tên `type=common-perpendicular` và khóa `mid-out` (trung điểm). Chân (2/3,2/3,2/3), (1,1,0), trung điểm (5/6,5/6,1/3) đúng đến 1e-15 |
| **4.6** Apollonius | **Xong** | `convention=pb-pa` (mặc định, không đổi) `|pa-pb`; cũng cho `\GeoCircle{type=apollonius}`. (Chỉ dạng hai điểm; dạng tam giác theo đỉnh không có quy ước tỉ số) |

## 3. Việc ngoài kế hoạch và thay đổi hành vi

- `fastgeo-006-phase2.lvt` (Pha 2) dùng bốn *đường* làm ví dụ "sai kiểu" cho `type=newton`; điều đó nay hợp lệ. Đổi thành `through={l1,l2,a,b}` (trộn đường và điểm) và lưu lại `.tlg`; thông điệp vẫn là `wrong-type`, nhưng nói về `a`,`b` (cần "line2d") thay vì `l1`,`l2` (cần "point"), vì kiểu của đối số đầu quyết định dạng đầu vào.
- `d04`, `d07`, `d08`, `d09` viết lại: bỏ XFAIL và thêm kiểm tra. `d04` kiểm bốn điểm, bốn đường, trộn, song song.
- Khi tìm nguyên nhân 4.1 tôi đã thử vá tối thiểu `atan2 -> atan`: nó chỉ sửa cấu hình (b); (a) và (c) vẫn hỏng. Đây là lý do thay thuật toán.

## 4. Những điều chưa làm hoặc chưa chắc (trung thực)

1. `circle-tangent-ppc`/`ppl` chỉ 2D. `ppc` chưa có kiểm tra ngẫu nhiên đối chiếu với `circles_ppc` (oracle quét số) cho nhiều cấu hình; có 3 cấu hình tổng quát + 1 suy biến + 1 vô nghiệm + 1 sai kiểu.
2. Thứ tự "solution 1/2" của `ppc` là quy ước mới (tâm bên trái A→B là nghiệm 1). Nó trùng với phương pháp cũ ở cấu hình (b) (trước đây là cấu hình duy nhất chạy được sau khi vá `atan2`), nhưng **không đảm bảo** giống cũ ở mọi cấu hình, vì phương pháp cũ vốn hỏng ở mọi cấu hình nên không có tài liệu nào dựa vào thứ tự đó.
3. `lint_conditionals.py` là heuristic (phân tích dấu ngoặc nhọn, bỏ chú thích); nó bắt cả hai trường hợp đã biết, nhưng không phải bằng chứng rằng không còn lỗi cú pháp nào khác (ví dụ lỗi số lượng đối số của hàm không phải điều kiện).
4. Chuỗi `-0` còn xuất hiện (`Newton: direction (1, -0)`); thuộc DG-03 #28 (Pha 7).
5. Không quét lại các `\GeoAssert*` và các bộ giải khác tìm lỗi tương tự `atan2`: `grep atan2` chỉ có một chỗ; các hàm l3fp khác không tồn tại (nếu có) sẽ hiện ra khi chạy.
