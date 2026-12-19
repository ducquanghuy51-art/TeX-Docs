# Đặc tả thiết kế: `calculus-classic`

> Gốc: `book-01` (tag `style-legacy`). Trích tự động ngày 2026-12-19 (plan-002, P0-05); **chưa được rà bằng mắt**.
> Khi viết style, ảnh tham chiếu là chuẩn về hình: `Library/reference/calculus-classic/` (ảnh của thư viện cũ, không nằm trong Git; mã cũ ở tag `style-legacy`).
> Thành phần cần có: [component-inventory.md](../../../../../../docs/design/component-inventory.md), mục `calculus-classic`.

## 1. Đặc tả cũ

Gói cũ không có tài liệu thiết kế. Căn cứ duy nhất là ảnh tham chiếu và các giá trị dưới đây.

## 2. Khổ giấy và lề tìm thấy trong mã

- `a4paper, inner=\st@print@inner, outer=\st@print@outer, bindingoffset=\st@print@bindingoffset, top=2.4cm, bottom=2.4cm, marginparwidth=3.8cm, marginparsep=0.6cm, headheight=15pt, headsep=0.55cm, footskip=1.15cm`

## 3. Màu tìm thấy trong mã (10)

| Tên cũ | Hệ màu | Giá trị |
| :--- | :--- | :--- |
| `stCrimson` | RGB | `0,112,82` |
| `stBlue` | RGB | `0,120,138` |
| `stGold` | RGB | `201,153,17` |
| `stWarmBg` | RGB | `250,249,238` |
| `stSlate` | RGB | `28,58,52` |
| `stNB` | RGB | `110,158,40` |
| `stPastel` | RGB | `228,244,240` |
| `stOK` | RGB | `0,110,70` |
| `stNO` | RGB | `176,48,40` |
| `stMark` | RGB | `204,32,32` |

## 4. Tệp phông được gọi

Không gọi phông theo tên tệp.

## Bản in (TYP-5)

- Bật bằng tùy chọn lớp `mode=print`. Lõi nới mỗi cạnh giấy một khoảng bleed 3 mm (token `page/bleed`), vẽ dấu cắt và ghi `TrimBox`.
- Vùng an toàn: chữ và cột lề nằm trong lề do token `page/inner`, `page/outer`, `page/top`, `page/bottom` quy định, tính từ đường cắt. Nền tràn lề phải kéo ra hết bleed.
- Hệ màu: RGB. Chưa chuyển CMYK; nhà in chuyển đổi nếu cần. `color=gray` cho bản đen trắng.
