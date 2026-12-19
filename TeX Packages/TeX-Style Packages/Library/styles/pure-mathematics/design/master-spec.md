# Đặc tả thiết kế: `pure-mathematics`

> Gốc: `book-10` (tag `style-legacy`). Trích tự động ngày 2026-12-19 (plan-002, P0-05); **chưa được rà bằng mắt**.
> Khi viết style, ảnh tham chiếu là chuẩn về hình: `Library/reference/pure-mathematics/` (ảnh của thư viện cũ, không nằm trong Git; mã cũ ở tag `style-legacy`).
> Thành phần cần có: [component-inventory.md](../../../../../../docs/design/component-inventory.md), mục `pure-mathematics`.

## 1. Đặc tả cũ

- [alevel_pm1_master_blueprint_pha3A.md](parts/alevel_pm1_master_blueprint_pha3A.md)
- [alevel_pm1_master_blueprint_pha3B.md](parts/alevel_pm1_master_blueprint_pha3B.md)
- [alevel_pm1_phan1_chapter_opener.md](parts/alevel_pm1_phan1_chapter_opener.md)
- [alevel_pm1_phan2_chapter_content.md](parts/alevel_pm1_phan2_chapter_content.md)
- [alevel_pm1_phan3_checklist_review.md](parts/alevel_pm1_phan3_checklist_review.md)
- [alevel_pm1_phan4_toc.md](parts/alevel_pm1_phan4_toc.md)

Các tệp này dùng tên lệnh, đường dẫn và tên phông của thư viện cũ; chỉ lấy phần số đo và bố cục.

## 2. Khổ giấy và lề tìm thấy trong mã

- `driver=luatex, paperwidth=\the\apm@paperW, paperheight=\the\apm@paperH`

## 3. Màu tìm thấy trong mã (1)

| Tên cũ | Hệ màu | Giá trị |
| :--- | :--- | :--- |
| `COL04` | cmyk | `0,0,0,1` |

## 4. Tệp phông được gọi

- `STIXTwoMath-Regular.otf`
- `texgyretermes-math.otf`
- `texgyretermes-regular.otf`

## Bản in (TYP-5)

- Bật bằng tùy chọn lớp `mode=print`. Lõi nới mỗi cạnh giấy một khoảng bleed 3 mm (token `page/bleed`), vẽ dấu cắt và ghi `TrimBox`.
- Vùng an toàn: chữ và cột lề nằm trong lề do token `page/inner`, `page/outer`, `page/top`, `page/bottom` quy định, tính từ đường cắt. Nền tràn lề phải kéo ra hết bleed.
- Hệ màu: RGB. Chưa chuyển CMYK; nhà in chuyển đổi nếu cần. `color=gray` cho bản đen trắng.
