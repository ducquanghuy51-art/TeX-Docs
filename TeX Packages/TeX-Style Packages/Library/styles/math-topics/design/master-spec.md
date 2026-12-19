# Đặc tả thiết kế: `math-topics`

> Gốc: `book-14` (tag `style-legacy`). Trích tự động ngày 2026-12-19 (plan-002, P0-05); **chưa được rà bằng mắt**.
> Khi viết style, ảnh tham chiếu là chuẩn về hình: `Library/reference/math-topics/` (ảnh của thư viện cũ, không nằm trong Git; mã cũ ở tag `style-legacy`).
> Thành phần cần có: [component-inventory.md](../../../../../../docs/design/component-inventory.md), mục `math-topics`.

## 1. Đặc tả cũ

- [design_01_2026-11-28_TOC.md](parts/design_01_2026-11-28_TOC.md)
- [design_02_2026-11-28_Topic-pages.md](parts/design_02_2026-11-28_Topic-pages.md)
- [design_03_2026-11-28_Chapter-page.md](parts/design_03_2026-11-28_Chapter-page.md)
- [design_04_2026-11-28_Chapter-content.md](parts/design_04_2026-11-28_Chapter-content.md)
- [design_05_2026-11-28_Index.md](parts/design_05_2026-11-28_Index.md)
- [design_06_2026-11-28_SCL-v5-checkpoint.md](parts/design_06_2026-11-28_SCL-v5-checkpoint.md)
- [design_08_2026-11-28_Delta-fullbook.md](parts/design_08_2026-11-28_Delta-fullbook.md)
- [design_09_2026-11-28_SCL-v6-checkpoint.md](parts/design_09_2026-11-28_SCL-v6-checkpoint.md)
- [design_11_2026-11-28_Delta-S1-duong-le.md](parts/design_11_2026-11-28_Delta-S1-duong-le.md)
- [design_12_2026-11-28_SCL-v7-checkpoint.md](parts/design_12_2026-11-28_SCL-v7-checkpoint.md)
- [design_13_2026-11-28_Delta-S2-investigation.md](parts/design_13_2026-11-28_Delta-S2-investigation.md)
- [design_14_2026-11-28_SCL-v8-checkpoint.md](parts/design_14_2026-11-28_SCL-v8-checkpoint.md)
- [design_15_2026-11-28_Delta-S3-callouts.md](parts/design_15_2026-11-28_Delta-S3-callouts.md)
- [design_16_2026-11-28_SCL-v9-checkpoint.md](parts/design_16_2026-11-28_SCL-v9-checkpoint.md)
- [design_17_2026-11-28_SCL-v10-checkpoint.md](parts/design_17_2026-11-28_SCL-v10-checkpoint.md)
- [design_18_2026-11-28_SCL-v11-checkpoint.md](parts/design_18_2026-11-28_SCL-v11-checkpoint.md)
- [design_19_2026-11-28_SCL-v12-checkpoint.md](parts/design_19_2026-11-28_SCL-v12-checkpoint.md)

Các tệp này dùng tên lệnh, đường dẫn và tên phông của thư viện cũ; chỉ lấy phần số đo và bố cục.

## 2. Khổ giấy và lề tìm thấy trong mã

Không trích được tự động; đo trên ảnh tham chiếu.

## 3. Màu tìm thấy trong mã (0)

Không trích được tự động (màu khai bằng cơ chế riêng); lấy từ mã ở tag `style-legacy`.

## 4. Tệp phông được gọi

- `ComicNeue-Regular.otf`
- `CourierStd-Bold.otf`
- `CourierStd-Oblique.otf`
- `CourierStd.otf`
- `DIN-Black.otf`
- `DIN-Bold.otf`
- `DIN-Light.otf`
- `DIN-Medium.otf`
- `DIN-Regular.otf`
- `DIN-RegularItalic.otf`
- `FiraSans-Bold.otf`
- `FiraSans-Book.otf`
- `FiraSans-Heavy.otf`
- `FiraSans-Italic.otf`
- `FiraSans-Light.otf`
- `FiraSans-Medium.otf`
- `FiraSans-Regular.otf`
- `OfficinaSansStd-Bold.otf`
- `OfficinaSansStd-Book.otf`
- `STIXTwoMath-Regular.otf`
- `TimesTenLTStd-Bold.otf`
- `TimesTenLTStd-BoldItalic.otf`
- `TimesTenLTStd-Italic.otf`
- `TimesTenLTStd-Roman.otf`
- `ZemkeHandITCStd.otf`
- `texgyrecursor-bold.otf`
- `texgyrecursor-italic.otf`
- `texgyrecursor-regular.otf`
- `texgyretermes-bold.otf`
- `texgyretermes-bolditalic.otf`
- `texgyretermes-italic.otf`
- `texgyretermes-math.otf`
- `texgyretermes-regular.otf`

## Bản in (TYP-5)

- Bật bằng tùy chọn lớp `mode=print`. Lõi nới mỗi cạnh giấy một khoảng bleed 3 mm (token `page/bleed`), vẽ dấu cắt và ghi `TrimBox`.
- Vùng an toàn: chữ và cột lề nằm trong lề do token `page/inner`, `page/outer`, `page/top`, `page/bottom` quy định, tính từ đường cắt. Nền tràn lề phải kéo ra hết bleed.
- Hệ màu: RGB. Chưa chuyển CMYK; nhà in chuyển đổi nếu cần. `color=gray` cho bản đen trắng.
