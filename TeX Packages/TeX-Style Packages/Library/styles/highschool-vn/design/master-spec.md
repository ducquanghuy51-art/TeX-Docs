# Đặc tả thiết kế: `highschool-vn`

> Gốc: `book-04` (tag `style-legacy`). Trích tự động ngày 2026-12-19 (plan-002, P0-05); **chưa được rà bằng mắt**.
> Khi viết style, ảnh tham chiếu là chuẩn về hình: `Library/reference/highschool-vn/` (ảnh của thư viện cũ, không nằm trong Git; mã cũ ở tag `style-legacy`).
> Thành phần cần có: [component-inventory.md](../../../../../../docs/design/component-inventory.md), mục `highschool-vn`.

## 1. Đặc tả cũ

Gói cũ không có tài liệu thiết kế. Căn cứ duy nhất là ảnh tham chiếu và các giá trị dưới đây.

## 2. Khổ giấy và lề tìm thấy trong mã

- `paperwidth=\dimexpr2\vnthpt@trimwidth+\vnthpt@spinewidth+2\vnthpt@bleed\relax, paperheight=\dimexpr\vnthpt@trimheight+2\vnthpt@bleed\relax,left=0pt,right=0pt,top=0pt,bottom=0pt,headheight=0pt,headsep=0pt,footskip=0pt`

## 3. Màu tìm thấy trong mã (2)

| Tên cũ | Hệ màu | Giá trị |
| :--- | :--- | :--- |
| `vnthptcoverpaper` | HTML | `F4F0E6` |
| `vnthptlink` | HTML | `164F78` |

## 4. Tệp phông được gọi

Không gọi phông theo tên tệp.

## Bản in (TYP-5)

- Bật bằng tùy chọn lớp `mode=print`. Lõi nới mỗi cạnh giấy một khoảng bleed 3 mm (token `page/bleed`), vẽ dấu cắt và ghi `TrimBox`.
- Vùng an toàn: chữ và cột lề nằm trong lề do token `page/inner`, `page/outer`, `page/top`, `page/bottom` quy định, tính từ đường cắt. Nền tràn lề phải kéo ra hết bleed.
- Hệ màu: RGB. Chưa chuyển CMYK; nhà in chuyển đổi nếu cần. `color=gray` cho bản đen trắng.
