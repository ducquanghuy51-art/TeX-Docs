# Đặc tả thiết kế: `physics-diploma`

> Gốc: `book-11` (tag `style-legacy`). Trích tự động ngày 2026-12-19 (plan-002, P0-05); **chưa được rà bằng mắt**.
> Khi viết style, ảnh tham chiếu là chuẩn về hình: `Library/reference/physics-diploma/` (ảnh của thư viện cũ, không nằm trong Git; mã cũ ở tag `style-legacy`).
> Thành phần cần có: [component-inventory.md](../../../../../../docs/design/component-inventory.md), mục `physics-diploma`.

## 1. Đặc tả cũ

- [IB_Physics_Deviation_Report.md](parts/IB_Physics_Deviation_Report.md)
- [IB_Physics_Master_Blueprint.md](parts/IB_Physics_Master_Blueprint.md)
- [Part01_TOC_MasterSpec.md](parts/Part01_TOC_MasterSpec.md)
- [Part02_Introduction_Delta.md](parts/Part02_Introduction_Delta.md)
- [Part03_ChapterPage_Delta.md](parts/Part03_ChapterPage_Delta.md)
- [Part04_ChapterContent_Delta.md](parts/Part04_ChapterContent_Delta.md)
- [Part05_ExamQuestions_Delta.md](parts/Part05_ExamQuestions_Delta.md)
- [Part06_Answers_Delta.md](parts/Part06_Answers_Delta.md)
- [Part07_BackMatter_Delta.md](parts/Part07_BackMatter_Delta.md)

Các tệp này dùng tên lệnh, đường dẫn và tên phông của thư viện cũ; chỉ lấy phần số đo và bố cục.

## 2. Khổ giấy và lề tìm thấy trong mã

Không trích được tự động; đo trên ảnh tham chiếu.

## 3. Màu tìm thấy trong mã (36)

| Tên cũ | Hệ màu | Giá trị |
| :--- | :--- | :--- |
| `ibWhite` | HTML | `FFFFFF` |
| `ibBlack` | HTML | `000000` |
| `ibGray` | HTML | `6E6F73` |
| `ibC1` | HTML | `67B52D` |
| `ibC2` | HTML | `009A3C` |
| `ibC3` | HTML | `009DB0` |
| `ibC4` | HTML | `005EB0` |
| `ibC5` | HTML | `615BA5` |
| `ibC6` | HTML | `682B88` |
| `ibC7` | HTML | `B10015` |
| `ibC8` | HTML | `E95815` |
| `ibURL` | HTML | `009EE7` |
| `ibNoS` | HTML | `4BAD32` |
| `ibSkills` | HTML | `F18308` |
| `ibNameGray` | HTML | `5B5B5E` |
| `ibCapRed` | HTML | `E0001B` |
| `ibKey` | HTML | `0084D5` |
| `ibCiSquare` | HTML | `93C975` |
| `ibToK` | HTML | `EE750C` |
| `ibToKFill` | HTML | `FFFBC1` |
| `ibPanel` | HTML | `9E007D` |
| `ibPanelFill` | HTML | `EEDDED` |
| `ibBand` | HTML | `D2E7BE` |
| `ibHand` | HTML | `774E9C` |
| `ibWE` | HTML | `222282` |
| `ibWEFill` | HTML | `D2D0E8` |
| `ibQFill` | HTML | `D5EFFC` |
| `ibQRule` | HTML | `8EC2E7` |
| `ibGridMinor` | HTML | `A3A3A3` |
| `ibGridMajor` | HTML | `818183` |
| `ibPlotMajor` | HTML | `3FA3DF` |
| `ibPlotMinor` | HTML | `8CCBEE` |
| `ibPlotRed` | HTML | `E0001B` |
| `ibPlotBlue` | HTML | `2B95D9` |
| `ibPlotGreen` | HTML | `2EA32E` |
| `ibPlotShade` | HTML | `CDE6C8` |

## 4. Tệp phông được gọi

- `EBGaramond-Italic.otf`
- `EBGaramond-Regular.otf`
- `EBGaramond-SemiBold.otf`
- `EBGaramond-SemiBoldItalic.otf`
- `Garamond-Math.otf`
- `LeteSansMath.otf`
- `SourceSansPro-Black.otf`
- `SourceSansPro-Bold.otf`
- `SourceSansPro-BoldIt.otf`
- `SourceSansPro-LightIt.otf`
- `SourceSansPro-Regular.otf`
- `SourceSansPro-RegularIt.otf`

## Bản in (TYP-5)

- Bật bằng tùy chọn lớp `mode=print`. Lõi nới mỗi cạnh giấy một khoảng bleed 3 mm (token `page/bleed`), vẽ dấu cắt và ghi `TrimBox`.
- Vùng an toàn: chữ và cột lề nằm trong lề do token `page/inner`, `page/outer`, `page/top`, `page/bottom` quy định, tính từ đường cắt. Nền tràn lề phải kéo ra hết bleed.
- Hệ màu: RGB. Chưa chuyển CMYK; nhà in chuyển đổi nếu cần. `color=gray` cho bản đen trắng.
