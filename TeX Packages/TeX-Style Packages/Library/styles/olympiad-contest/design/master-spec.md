# Đặc tả thiết kế: `olympiad-contest`

> Gốc: `book-05` (tag `style-legacy`). Trích tự động ngày 2026-12-19 (plan-002, P0-05); **chưa được rà bằng mắt**.
> Khi viết style, ảnh tham chiếu là chuẩn về hình: `Library/reference/olympiad-contest/` (ảnh của thư viện cũ, không nằm trong Git; mã cũ ở tag `style-legacy`).
> Thành phần cần có: [component-inventory.md](../../../../../../docs/design/component-inventory.md), mục `olympiad-contest`.

## 1. Đặc tả cũ

Gói cũ không có tài liệu thiết kế. Căn cứ duy nhất là ảnh tham chiếu và các giá trị dưới đây.

## 2. Khổ giấy và lề tìm thấy trong mã

- `paperwidth=\the\ob@mediaw,paperheight=\the\ob@mediah, layoutwidth=\the\ob@trimw,layoutheight=\the\ob@trimh,layouthoffset=\the\ob@moff,layoutvoffset=\the\ob@moff, inner=1.9cm,outer=2.1cm,bindingoffset=\OB@binding,top=2.4cm,bottom=2.5cm, marginparwidth=1.5cm,marginparsep=0.3cm, headheight=22pt,headsep=0.75cm,footskip=1.1cm`
- `paperwidth=\the\ob@mediaw,paperheight=\the\ob@mediah, layoutwidth=\the\ob@trimw,layoutheight=\the\ob@trimh,layouthoffset=\the\ob@moff,layoutvoffset=\the\ob@moff, inner=2.1cm,outer=2.3cm,bindingoffset=\OB@binding,top=2.6cm,bottom=2.7cm, marginparwidth=1.6cm,marginparsep=0.3cm, headheight=22pt,headsep=0.8cm,footskip=1.2cm`
- `paperwidth=\the\ob@mediaw,paperheight=\the\ob@mediah, layoutwidth=\the\ob@trimw,layoutheight=\the\ob@trimh,layouthoffset=\the\ob@moff,layoutvoffset=\the\ob@moff, inner=2.6cm,outer=2.8cm,bindingoffset=\OB@binding,top=2.8cm,bottom=3cm, marginparwidth=1.8cm,marginparsep=0.3cm, headheight=22pt,headsep=0.9cm,footskip=1.3cm`

## 3. Màu tìm thấy trong mã (4)

| Tên cũ | Hệ màu | Giá trị |
| :--- | :--- | :--- |
| `ob@main` | HTML | `14274E` |
| `ob@accent` | HTML | `B5883E` |
| `ob@gray` | HTML | `5C6370` |
| `ob@rule` | HTML | `B7BDCA` |

## 4. Tệp phông được gọi

Không gọi phông theo tên tệp.

## Bản in (TYP-5)

- Bật bằng tùy chọn lớp `mode=print`. Lõi nới mỗi cạnh giấy một khoảng bleed 3 mm (token `page/bleed`), vẽ dấu cắt và ghi `TrimBox`.
- Vùng an toàn: chữ và cột lề nằm trong lề do token `page/inner`, `page/outer`, `page/top`, `page/bottom` quy định, tính từ đường cắt. Nền tràn lề phải kéo ra hết bleed.
- Hệ màu: RGB. Chưa chuyển CMYK; nhà in chuyển đổi nếu cần. `color=gray` cho bản đen trắng.
