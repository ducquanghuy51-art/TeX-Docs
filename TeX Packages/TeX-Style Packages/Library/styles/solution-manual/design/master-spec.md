# Đặc tả thiết kế: `solution-manual`

> Gốc: `book-03` (tag `style-legacy`). Trích tự động ngày 2026-12-19 (plan-002, P0-05); **chưa được rà bằng mắt**.
> Khi viết style, ảnh tham chiếu là chuẩn về hình: `Library/reference/solution-manual/` (ảnh của thư viện cũ, không nằm trong Git; mã cũ ở tag `style-legacy`).
> Thành phần cần có: [component-inventory.md](../../../../../../docs/design/component-inventory.md), mục `solution-manual`.

## 1. Đặc tả cũ

Gói cũ không có tài liệu thiết kế. Căn cứ duy nhất là ảnh tham chiếu và các giá trị dưới đây.

## 2. Khổ giấy và lề tìm thấy trong mã

- `a4paper, left=1.8cm,right=1.8cm,top=2.0cm,bottom=2.0cm, includehead,includefoot, headheight=14pt,headsep=0.45cm,footskip=0.75cm`

## 3. Màu tìm thấy trong mã (16)

| Tên cũ | Hệ màu | Giá trị |
| :--- | :--- | :--- |
| `smRolePrimary` | RGB | `20,50,95` |
| `smRoleSuccess` | RGB | `0,135,90` |
| `smRoleDanger` | RGB | `195,35,50` |
| `smRoleAccent` | RGB | `215,125,10` |
| `smHackText` | RGB | `170,92,0` |
| `smBg` | RGB | `248,250,252` |
| `smRoleInfo` | RGB | `33,100,170` |
| `smIdeaBg` | RGB | `255,248,228` |
| `smTipBg` | RGB | `255,243,214` |
| `smCasioDark` | RGB | `36,41,53` |
| `smCasioKey` | RGB | `62,68,82` |
| `smLcd` | RGB | `205,216,192` |
| `smLcdText` | RGB | `28,34,26` |
| `smPhA` | RGB | `33,100,170` |
| `smPhB` | RGB | `118,66,160` |
| `smPhC` | RGB | `0,125,130` |

## 4. Tệp phông được gọi

Không gọi phông theo tên tệp.

## Bản in (TYP-5)

- Bật bằng tùy chọn lớp `mode=print`. Lõi nới mỗi cạnh giấy một khoảng bleed 3 mm (token `page/bleed`), vẽ dấu cắt và ghi `TrimBox`.
- Vùng an toàn: chữ và cột lề nằm trong lề do token `page/inner`, `page/outer`, `page/top`, `page/bottom` quy định, tính từ đường cắt. Nền tràn lề phải kéo ra hết bleed.
- Hệ màu: RGB. Chưa chuyển CMYK; nhà in chuyển đổi nếu cần. `color=gray` cho bản đen trắng.
