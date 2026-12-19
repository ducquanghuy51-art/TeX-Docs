# Đặc tả thiết kế: `calculus-modern`

> Gốc: `book-09` (tag `style-legacy`). Trích tự động ngày 2026-12-19 (plan-002, P0-05); **chưa được rà bằng mắt**.
> Khi viết style, ảnh tham chiếu là chuẩn về hình: `Library/reference/calculus-modern/` (ảnh của thư viện cũ, không nằm trong Git; mã cũ ở tag `style-legacy`).
> Thành phần cần có: [component-inventory.md](../../../../../../docs/design/component-inventory.md), mục `calculus-modern`.

## 1. Đặc tả cũ

- [master_spec_scl_phan1.md](parts/master_spec_scl_phan1.md)
- [master_spec_scl_phan2.md](parts/master_spec_scl_phan2.md)
- [master_spec_scl_phan3.md](parts/master_spec_scl_phan3.md)
- [master_spec_scl_phan4.md](parts/master_spec_scl_phan4.md)
- [master_spec_scl_phan5.md](parts/master_spec_scl_phan5.md)
- [master_spec_scl_phan6.md](parts/master_spec_scl_phan6.md)
- [master_spec_scl_phan7.md](parts/master_spec_scl_phan7.md)
- [master_spec_scl_tong_hop.md](parts/master_spec_scl_tong_hop.md)

Các tệp này dùng tên lệnh, đường dẫn và tên phông của thư viện cũ; chỉ lấy phần số đo và bố cục.

## 2. Khổ giấy và lề tìm thấy trong mã

Không trích được tự động; đo trên ảnh tham chiếu.

## 3. Màu tìm thấy trong mã (1)

| Tên cũ | Hệ màu | Giá trị |
| :--- | :--- | :--- |
| `calcet-guidealt` | cmyk | `0.05,0.8,0.6,0` |

## 4. Tệp phông được gọi

Không gọi phông theo tên tệp.

## Bản in (TYP-5)

- Bật bằng tùy chọn lớp `mode=print`. Lõi nới mỗi cạnh giấy một khoảng bleed 3 mm (token `page/bleed`), vẽ dấu cắt và ghi `TrimBox`.
- Vùng an toàn: chữ và cột lề nằm trong lề do token `page/inner`, `page/outer`, `page/top`, `page/bottom` quy định, tính từ đường cắt. Nền tràn lề phải kéo ra hết bleed.
- Hệ màu: RGB. Chưa chuyển CMYK; nhà in chuyển đổi nếu cần. `color=gray` cho bản đen trắng.
