# Đặc tả thiết kế: `physics-university`

> Gốc: `book-08` (tag `style-legacy`). Trích tự động ngày 2026-12-19 (plan-002, P0-05); **chưa được rà bằng mắt**.
> Khi viết style, ảnh tham chiếu là chuẩn về hình: `Library/reference/physics-university/` (ảnh của thư viện cũ, không nằm trong Git; mã cũ ở tag `style-legacy`).
> Thành phần cần có: [component-inventory.md](../../../../../../docs/design/component-inventory.md), mục `physics-university`.

## 1. Đặc tả cũ

- [design_01_2026-11-22_brief-contents.md](parts/design_01_2026-11-22_brief-contents.md)
- [design_02_2026-11-22_detailed-contents.md](parts/design_02_2026-11-22_detailed-contents.md)
- [design_03_2026-11-22_chapter-opener-trang-le-trang-chan.md](parts/design_03_2026-11-22_chapter-opener-trang-le-trang-chan.md)
- [design_04_2026-11-22_body-spread-trang-noi-dung-hop-su-pham.md](parts/design_04_2026-11-22_body-spread-trang-noi-dung-hop-su-pham.md)
- [design_05_2026-11-22_single-column-problem-solving-strategy-box.md](parts/design_05_2026-11-22_single-column-problem-solving-strategy-box.md)
- [design_06_2026-11-22_frontiers-of-research-sidebar-box.md](parts/design_06_2026-11-22_frontiers-of-research-sidebar-box.md)
- [design_07_2026-11-22_example-box-multi-column-strategy.md](parts/design_07_2026-11-22_example-box-multi-column-strategy.md)
- [design_08_2026-11-22_academic-table-margin-technical-illustration.md](parts/design_08_2026-11-22_academic-table-margin-technical-illustration.md)
- [design_09_2026-11-22_test-your-understanding-box-worked-examples.md](parts/design_09_2026-11-22_test-your-understanding-box-worked-examples.md)
- [design_10_2026-11-22_caution-box-vector-diagram-grid.md](parts/design_10_2026-11-22_caution-box-vector-diagram-grid.md)
- [design_11_2026-11-22_chapter-summary-trang-tong-ket-chuong.md](parts/design_11_2026-11-22_chapter-summary-trang-tong-ket-chuong.md)
- [design_12_2026-11-22_end-of-chapter-problems-key-terms.md](parts/design_12_2026-11-22_end-of-chapter-problems-key-terms.md)

Các tệp này dùng tên lệnh, đường dẫn và tên phông của thư viện cũ; chỉ lấy phần số đo và bố cục.

## 2. Khổ giấy và lề tìm thấy trong mã

- `paperwidth=210mm, paperheight=275mm, top=\PTMarginTop, bottom=\PTMarginBottom, inner=\PTMarginInner, outer=\PTMarginOuter, includehead, includefoot, headheight=12pt, headsep=10pt, footskip=18pt`

## 3. Màu tìm thấy trong mã (29)

| Tên cũ | Hệ màu | Giá trị |
| :--- | :--- | :--- |
| `PTSummaryCream` | HTML | `FDF7D5` |
| `PTNavy` | HTML | `0F3D5E` |
| `PTSlateBlue` | HTML | `1B5E80` |
| `PTIceCyan` | HTML | `EBF5F8` |
| `PTBoxBorder` | HTML | `8FBED1` |
| `PTFrontierBg` | HTML | `EEF3F6` |
| `PTZebraEven` | HTML | `F5FAFC` |
| `PTVermilion` | HTML | `E03C1F` |
| `PTVermilionText` | HTML | `C8321A` |
| `PTCautionBg` | HTML | `FDF2F0` |
| `PTMagenta` | HTML | `C81E78` |
| `PTVecBase` | HTML | `7F520F` |
| `PTVecAux` | HTML | `0077B6` |
| `PTVecOrange` | HTML | `DB7B26` |
| `PTInk` | HTML | `1A1A1A` |
| `PTInkMuted` | HTML | `475569` |
| `PTRule` | HTML | `B8C2CC` |
| `PTRuleLight` | HTML | `CBD5E1` |
| `PTRuleSummary` | HTML | `C8BFA8` |
| `PTTocAccent` | HTML | `1E7898` |
| `PTTocInk` | HTML | `1E293B` |
| `PTVecSummary` | HTML | `3B82B6` |
| `PTHeroGrey` | HTML | `EEF1F4` |
| `PTCricket` | HTML | `B91C1C` |
| `PTBrick` | HTML | `D69E8E` |
| `PTTape` | HTML | `F6C884` |
| `PTMapGreen` | HTML | `D8E8D2` |
| `PTBuilding` | HTML | `E2B96F` |
| `PTTree` | HTML | `7CA678` |

## 4. Tệp phông được gọi

- `EBGaramond-Bold.otf`
- `EBGaramond-BoldItalic.otf`
- `EBGaramond-Italic.otf`
- `EBGaramond-Regular.otf`
- `LibertinusMath-Regular.otf`
- `SourceSansPro-Bold.otf`
- `SourceSansPro-BoldIt.otf`
- `SourceSansPro-Regular.otf`
- `SourceSansPro-RegularIt.otf`

## Bản in (TYP-5)

- Bật bằng tùy chọn lớp `mode=print`. Lõi nới mỗi cạnh giấy một khoảng bleed 3 mm (token `page/bleed`), vẽ dấu cắt và ghi `TrimBox`.
- Vùng an toàn: chữ và cột lề nằm trong lề do token `page/inner`, `page/outer`, `page/top`, `page/bottom` quy định, tính từ đường cắt. Nền tràn lề phải kéo ra hết bleed.
- Hệ màu: RGB. Chưa chuyển CMYK; nhà in chuyển đổi nếu cần. `color=gray` cho bản đen trắng.
