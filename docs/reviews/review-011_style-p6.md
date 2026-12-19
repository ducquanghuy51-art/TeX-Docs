# Review 011: TeX-Style P6, chuẩn bị xuất bản

Ngày: 2026-12-19. Nhánh: `style/p0-freeze` (chưa đẩy). Theo [plan-002](../plans/plan-002_tex-style-standardization.md) mục 11.

## Kết quả

| Mã | Trạng thái |
| :--- | :--- |
| P6-01 | Chưa chọn style phát hành đầu tiên |
| P6-02 | 30/30 bản dựng màn hình và 15/15 bản `mode=print,color=gray` không lỗi, không `Overfull` quá 1 pt |
| P6-03 | 13/15 style dựng được với `\DocumentMetadata`; xem dưới |
| P6-04 | Chưa đạt CNT-1; quyền thiết kế chưa rà |
| P6-05 | Đã thêm `Library/LICENSE` (LPPL 1.3c); chưa đóng gói, chưa gắn tag |
| P6-06 | Đã đo; không viết lại lịch sử |

## Đã sửa

- Lõi đặt `widowpenalty`, `clubpenalty`, `displaywidowpenalty` = 10000 (TYP-2). Không trang baseline nào đổi.
- `\BookPrintAnswers` và thuật ngữ làm dừng bản gắn thẻ vì tùy chọn của `enumitem`; nay chỉ bỏ tùy chọn khi có `\DocumentMetadata`.
- `math-topics`: cảnh báo hyperref trong bookmark.
- `conformance.tex` thêm `\BookAnswer`, nay dùng đủ 36 lệnh công khai.
- 14 `master-spec.md` ghi bleed, vùng an toàn, hệ màu (TYP-5).

## Tiếp cận (ACC)

- ACC-1: lõi cảnh báo khi 5 màu ngữ nghĩa dưới 4,5:1 trên nền; bản dựng không cảnh báo. Màu riêng của hộp trong từng style chưa đo.
- ACC-4: showcase của 15 style có đủ khóa `Title`, `Author`, `Lang`, `Outlines` (kiểm sự có mặt của khóa). Liên kết chưa bấm thử.
- ACC-5: khóa `alt` ghi văn bản thay thế qua `accsupp`; chưa thử bằng trình đọc màn hình.
- ACC-2, ACC-3: chưa soát bằng mắt từng style.
- ACC-6 (NÊN): hai style chưa dựng được với `testphase=phase-III`, `ua-2`:
  - `cornell`: tagpdf báo số móc mở và đóng đoạn lệch (56 và 54).
  - `highschool-vn`: `\titleclass` không còn định nghĩa.
- Dựng được chưa có nghĩa đạt PDF/UA: chưa chạy veraPDF.

## Còn thiếu trước khi phát hành

1. CNT-1: chưa showcase nào dùng đủ 36 lệnh công khai (thiếu 20 đến 30). Bổ sung sẽ đổi trang, phải duyệt lại baseline; nên làm cho style được chọn.
2. CNT-2: không có chữ giữ chỗ; độ đúng của toán, lý chưa được người thứ hai soát.
3. CNT-3 và quyền: nhiều thiết kế mô phỏng sách của nhà xuất bản (mục 10 của hướng dẫn). Cần bạn xác nhận quyền trước khi phát hành.
4. Chưa có tệp đóng gói và tag `style/<tên>/vX.Y.Z`.

## Dung lượng repo

Cây làm việc 43,8 MB (TeX-Compute 37,3 MB, TeX-Style 4,7 MB). Lịch sử Git (pack) 130 MB, phần lớn là thư viện cũ và tệp sinh đã xóa. Chỉ giảm được bằng viết lại lịch sử, làm khi bạn yêu cầu riêng.
