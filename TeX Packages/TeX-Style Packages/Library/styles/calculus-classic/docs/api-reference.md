# `calculus-classic`: khác biệt so với lõi

Lệnh và khóa theo [api-reference của lõi](../../../core/docs/api-reference.md). Khác ở phần vẽ:

| Thành phần | Khác |
| :--- | :--- |
| `\BookChapter` | Trang mở chương nền kem |
| `BookTheorem`, `BookExample`, `BookFeature` | Hộp có dải đầu đề màu |
| Số trang | Ô đỏ ở mép ngoài |

## Không mang sang từ gói cũ

| Cũ | Thay bằng |
| :--- | :--- |
| Bảng biến thiên, đồ thị (`stbbt`, `stgraph`) | Gói `fastgraph` hoặc TikZ trong tài liệu |
| Phím Casio (`stcsbox`) | `tabular` trong tài liệu |
| Lời giải hai cột | `\BookBeside` |
| Sơ đồ tư duy | TikZ trong tài liệu |
