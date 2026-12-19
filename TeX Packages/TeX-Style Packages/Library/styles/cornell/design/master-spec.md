# Đặc tả thiết kế: `cornell`

> Gốc: `book-07` (tag `style-legacy`). Trích tự động ngày 2026-12-19 (plan-002, P0-05); **chưa được rà bằng mắt**.
> Khi viết style, ảnh tham chiếu là chuẩn về hình: `Library/reference/cornell/` (ảnh của thư viện cũ, không nằm trong Git; mã cũ ở tag `style-legacy`).
> Thành phần cần có: [component-inventory.md](../../../../../../docs/design/component-inventory.md), mục `cornell`.

## 1. Đặc tả cũ

Gói cũ không có tài liệu thiết kế. Căn cứ duy nhất là ảnh tham chiếu và các giá trị dưới đây.

## 2. Khổ giấy và lề tìm thấy trong mã

- `a4paper`
- `b5paper`
- `letterpaper`
- `twoside=true,inner=\g__cornell_outer_right_dim,outer=\g__cornell_text_left_dim`
- `twoside=false,left=\g__cornell_text_left_dim,right=\g__cornell_outer_right_dim`

## 3. Màu tìm thấy trong mã (0)

Không trích được tự động (màu khai bằng cơ chế riêng); lấy từ mã ở tag `style-legacy`.

## 4. Tệp phông được gọi

Không gọi phông theo tên tệp.

## Bản in (TYP-5)

- Bật bằng tùy chọn lớp `mode=print`. Lõi nới mỗi cạnh giấy một khoảng bleed 3 mm (token `page/bleed`), vẽ dấu cắt và ghi `TrimBox`.
- Vùng an toàn: chữ và cột lề nằm trong lề do token `page/inner`, `page/outer`, `page/top`, `page/bottom` quy định, tính từ đường cắt. Nền tràn lề phải kéo ra hết bleed.
- Hệ màu: RGB. Chưa chuyển CMYK; nhà in chuyển đổi nếu cần. `color=gray` cho bản đen trắng.
