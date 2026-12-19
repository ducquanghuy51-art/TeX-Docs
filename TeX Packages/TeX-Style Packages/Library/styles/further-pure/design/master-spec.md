# Đặc tả thiết kế: `further-pure`

> Gốc: `book-02` (tag `style-legacy`). Trích tự động ngày 2026-12-19 (plan-002, P0-05); **chưa được rà bằng mắt**.
> Khi viết style, ảnh tham chiếu là chuẩn về hình: `Library/reference/further-pure/` (ảnh của thư viện cũ, không nằm trong Git; mã cũ ở tag `style-legacy`).
> Thành phần cần có: [component-inventory.md](../../../../../../docs/design/component-inventory.md), mục `further-pure`.

## 1. Đặc tả cũ

- [B4-SIZE-COMPARISON.md](parts/B4-SIZE-COMPARISON.md)
- [BADGE-ROLES.md](parts/BADGE-ROLES.md)
- [CALLOUT-ROLES.md](parts/CALLOUT-ROLES.md)
- [COLOR-ROLES.md](parts/COLOR-ROLES.md)
- [DANH-GIA-THIET-KE.md](parts/DANH-GIA-THIET-KE.md)
- [FONT-ROLES.md](parts/FONT-ROLES.md)
- [FONT-SIZE-OPTIONS.md](parts/FONT-SIZE-OPTIONS.md)
- [KNOWLEDGE-PANELS.md](parts/KNOWLEDGE-PANELS.md)
- [SPACING-GEOMETRY.md](parts/SPACING-GEOMETRY.md)

Các tệp này dùng tên lệnh, đường dẫn và tên phông của thư viện cũ; chỉ lấy phần số đo và bố cục.

## 2. Khổ giấy và lề tìm thấy trong mã

- `a4paper, inner=\cpMarginIn, outer=\cpMarginOut, top=\cpMarginTop, bottom=\cpMarginBot`
- `paperwidth=\cpPageW, paperheight=\cpPageH, inner=\cpMarginIn, outer=\cpMarginOut, top=\cpMarginTop, bottom=\cpMarginBot`
- `headheight=\cpHeadHeight, headsep=\cpHeadSep, footskip=\cpFootSkip, twoside`
- `a4paper, inner=\cpMarginIn, outer=\cpMarginOut, top=\cpMarginTop, bottom=\cpMarginBot`
- `paperwidth=\cpPageW, paperheight=\cpPageH, inner=\cpMarginIn, outer=\cpMarginOut, top=\cpMarginTop, bottom=\cpMarginBot`
- `headheight=\cpHeadHeight, headsep=\cpHeadSep, footskip=\cpFootSkip, twoside`

## 3. Màu tìm thấy trong mã (14)

| Tên cũ | Hệ màu | Giá trị |
| :--- | :--- | :--- |
| `cpPaper` | HTML | `FFFFFF` |
| `cpText` | HTML | `1B2C32` |
| `cpTextMuted` | HTML | `34525C` |
| `cpStructure` | HTML | `006B80` |
| `cpKnowledgeFill` | HTML | `EDF5F7` |
| `cpExplanationFill` | HTML | `FFF4DC` |
| `cpExplanationText` | HTML | `60430D` |
| `cpBlue` | HTML | `0072BC` |
| `cpLightBlue` | HTML | `EDF6FC` |
| `cpOrange` | HTML | `F39200` |
| `cpCream` | HTML | `FFF7D6` |
| `cpPurple` | HTML | `7030A0` |
| `cpPurpleFill` | HTML | `F4EEF8` |
| `cpReviewOrange` | HTML | `E35205` |

## 4. Tệp phông được gọi

Không gọi phông theo tên tệp.

## Bản in (TYP-5)

- Bật bằng tùy chọn lớp `mode=print`. Lõi nới mỗi cạnh giấy một khoảng bleed 3 mm (token `page/bleed`), vẽ dấu cắt và ghi `TrimBox`.
- Vùng an toàn: chữ và cột lề nằm trong lề do token `page/inner`, `page/outer`, `page/top`, `page/bottom` quy định, tính từ đường cắt. Nền tràn lề phải kéo ra hết bleed.
- Hệ màu: RGB. Chưa chuyển CMYK; nhà in chuyển đổi nếu cần. `color=gray` cho bản đen trắng.
