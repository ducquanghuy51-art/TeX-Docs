# Đặc tả thiết kế: `math-coursebook`

> Gốc: `book-12` (tag `style-legacy`). Trích tự động ngày 2026-12-19 (plan-002, P0-05); **chưa được rà bằng mắt**.
> Khi viết style, ảnh tham chiếu là chuẩn về hình: `Library/reference/math-coursebook/` (ảnh của thư viện cũ, không nằm trong Git; mã cũ ở tag `style-legacy`).
> Thành phần cần có: [component-inventory.md](../../../../../../docs/design/component-inventory.md), mục `math-coursebook`.

## 1. Đặc tả cũ

- [igcse_math_MASTER_BLUEPRINT_pha3A.md](parts/igcse_math_MASTER_BLUEPRINT_pha3A.md)
- [igcse_math_MASTER_BLUEPRINT_pha3B.md](parts/igcse_math_MASTER_BLUEPRINT_pha3B.md)
- [igcse_math_phan1_toc_master_spec.md](parts/igcse_math_phan1_toc_master_spec.md)
- [igcse_math_phan2_intro_ack_delta.md](parts/igcse_math_phan2_intro_ack_delta.md)
- [igcse_math_phan3_chapter_page_delta.md](parts/igcse_math_phan3_chapter_page_delta.md)
- [igcse_math_phan4_chapter_content_delta.md](parts/igcse_math_phan4_chapter_content_delta.md)
- [igcse_math_phan5_summary_exam_delta.md](parts/igcse_math_phan5_summary_exam_delta.md)

Các tệp này dùng tên lệnh, đường dẫn và tên phông của thư viện cũ; chỉ lấy phần số đo và bố cục.

## 2. Khổ giấy và lề tìm thấy trong mã

Không trích được tự động; đo trên ảnh tham chiếu.

## 3. Màu tìm thấy trong mã (34)

| Tên cũ | Hệ màu | Giá trị |
| :--- | :--- | :--- |
| `COL01` | cmyk | `0,0,0,1` |
| `COL02` | cmyk | `0.43,0.95,0,0` |
| `COL03` | cmyk | `0.56,0,1,0.27` |
| `COL04` | cmyk | `0,0.95,1,0.29` |
| `COL05` | cmyk | `0.67,0.41,0,0` |
| `COL06` | cmyk | `0,0.74,1,0` |
| `COL07` | cmyk | `0.75,0,0.6,0.55` |
| `COL08` | cmyk | `1,0,0.45,0.32` |
| `COL09` | cmyk | `0.69,1,0,0.02` |
| `COL10` | cmyk | `0,0.47,1,0.08` |
| `COL11` | cmyk | `0,1,0.51,0.2` |
| `COL12` | cmyk | `0.5,0.31,1,0.25` |
| `COL13` | cmyk | `0,0,0,0` |
| `COL14` | cmyk | `0.06,1,0,0.26` |
| `COL15` | cmyk | `0,0.03,0.189,0` |
| `COL16` | cmyk | `1,0.98,0.137,0.169` |
| `COL17` | cmyk | `0,0.41,0.67,0` |
| `COL19` | cmyk | `0.294,0,0.168,0` |
| `COL21` | cmyk | `0.102,0.168,0,0` |
| `COL22` | cmyk | `0,0.15,0.35,0` |
| `COL23` | cmyk | `0,0.10,0.18,0` |
| `COL24` | cmyk | `0,0,0,0.2` |
| `COL25` | cmyk | `1,0.5,0,0` |
| `COL30` | cmyk | `0.49,0,0.28,0` |
| `COL32` | cmyk | `0.634,0.935,0,0` |
| `igcKeyEdge` | cmyk | `0.386,0.56,0.011,0` |
| `igcKeyFace` | cmyk | `0.059,0.098,0,0` |
| `igcBodmasB` | cmyk | `0.957,0.953,0,0` |
| `igcBodmasO` | cmyk | `0,0.6,1,0` |
| `igcBodmasDM` | cmyk | `0,0.92,0.826,0` |
| `igcBodmasAS` | cmyk | `0.5,1,0,0` |
| `igcGraphGrid` | cmyk | `0.7,0.1,0,0` |
| `igcGraphLine` | cmyk | `0,0.92,0.826,0` |
| `COL33` | cmyk | `0.2107,0,0.1204,0` |

## 4. Tệp phông được gọi

- `SymbolStd.otf`

## Bản in (TYP-5)

- Bật bằng tùy chọn lớp `mode=print`. Lõi nới mỗi cạnh giấy một khoảng bleed 3 mm (token `page/bleed`), vẽ dấu cắt và ghi `TrimBox`.
- Vùng an toàn: chữ và cột lề nằm trong lề do token `page/inner`, `page/outer`, `page/top`, `page/bottom` quy định, tính từ đường cắt. Nền tràn lề phải kéo ra hết bleed.
- Hệ màu: RGB. Chưa chuyển CMYK; nhà in chuyển đổi nếu cần. `color=gray` cho bản đen trắng.
