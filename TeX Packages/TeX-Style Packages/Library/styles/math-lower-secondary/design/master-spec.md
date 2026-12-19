# Đặc tả thiết kế: `math-lower-secondary`

> Gốc: `book-13` (tag `style-legacy`). Trích tự động ngày 2026-12-19 (plan-002, P0-05); **chưa được rà bằng mắt**.
> Khi viết style, ảnh tham chiếu là chuẩn về hình: `Library/reference/math-lower-secondary/` (ảnh của thư viện cũ, không nằm trong Git; mã cũ ở tag `style-legacy`).
> Thành phần cần có: [component-inventory.md](../../../../../../docs/design/component-inventory.md), mục `math-lower-secondary`.

## 1. Đặc tả cũ

- [master-spec.md](parts/master-spec.md)
- [p01_toc.md](parts/p01_toc.md)
- [p02_introduction.md](parts/p02_introduction.md)
- [p03_chapter-page-summary-consolidation.md](parts/p03_chapter-page-summary-consolidation.md)
- [p04_chapter-content-index.md](parts/p04_chapter-content-index.md)

Các tệp này dùng tên lệnh, đường dẫn và tên phông của thư viện cũ; chỉ lấy phần số đo và bố cục.

## 2. Khổ giấy và lề tìm thấy trong mã

Không trích được tự động; đo trên ảnh tham chiếu.

## 3. Màu tìm thấy trong mã (25)

| Tên cũ | Hệ màu | Giá trị |
| :--- | :--- | :--- |
| `mcs-col-01` | HTML | `FFDE2F` |
| `mcs-col-02` | HTML | `015584` |
| `mcs-col-03` | HTML | `000000` |
| `mcs-col-04` | HTML | `FFFFFF` |
| `mcs-col-05` | HTML | `A8CF3E` |
| `mcs-col-06` | HTML | `FAA725` |
| `mcs-col-07` | HTML | `234CA2` |
| `mcs-col-08` | HTML | `5AC6C8` |
| `mcs-col-09` | HTML | `B83135` |
| `mcs-col-10` | HTML | `E3DEDB` |
| `mcs-col-11` | HTML | `8AC5DD` |
| `mcs-col-12` | HTML | `C2DFED` |
| `mcs-col-13` | HTML | `B7DDC8` |
| `mcs-col-14` | HTML | `BD2934` |
| `mcs-col-15` | HTML | `352065` |
| `mcs-col-16` | HTML | `CBC8DD` |
| `mcs-col-17` | HTML | `008FBA` |
| `mcs-col-18` | HTML | `D0E6F1` |
| `mcs-col-19` | HTML | `D22C30` |
| `mcs-col-20` | HTML | `F6DCCF` |
| `mcs-col-21` | HTML | `E9E5E4` |
| `mcs-col-22` | HTML | `9DB5BE` |
| `mcs-col-23` | HTML | `01265A` |
| `mcs-col-24` | HTML | `3DA3B4` |
| `mcs-col-25` | HTML | `7A3775` |

## 4. Tệp phông được gọi

- `AlphaSlabOne-Regular.otf`
- `ComicNeue-Regular.otf`
- `LibreFranklin-Bold.otf`
- `LibreFranklin-ExtraBold.otf`
- `QTVagaRound-Bold.otf`
- `RobotoCondensed-Regular.otf`
- `RobotoSlab-Bold.otf`
- `RobotoSlab-Regular.otf`
- `latinmodern-math.otf`
- `texgyretermes-math.otf`

## Bản in (TYP-5)

- Bật bằng tùy chọn lớp `mode=print`. Lõi nới mỗi cạnh giấy một khoảng bleed 3 mm (token `page/bleed`), vẽ dấu cắt và ghi `TrimBox`.
- Vùng an toàn: chữ và cột lề nằm trong lề do token `page/inner`, `page/outer`, `page/top`, `page/bottom` quy định, tính từ đường cắt. Nền tràn lề phải kéo ra hết bleed.
- Hệ màu: RGB. Chưa chuyển CMYK; nhà in chuyển đổi nếu cần. `color=gray` cho bản đen trắng.
