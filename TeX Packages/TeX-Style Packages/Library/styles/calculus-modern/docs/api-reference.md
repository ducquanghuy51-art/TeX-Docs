# `calculus-modern`: khác biệt so với lõi

Lệnh và khóa theo [api-reference của lõi](../../../core/docs/api-reference.md). Khác ở phần vẽ:

| Thành phần | Khác |
| :--- | :--- |
| `\BookChapter`, `\BookSection` | Ô số đỏ, tiêu đề xanh in hoa |
| `BookStrategy` | `kind=check` có dấu kiểm, đầu khung xanh |
| Đầu trang | Vạch đỏ ở mép ngoài |

## Không mang sang từ gói cũ

| Cũ | Thay bằng |
| :--- | :--- |
| Ảnh mở chương, ảnh lề có ghi nguồn | `\BookChapter[image=]`, `\BookMarginFigure` |
| Phông chữ và cỡ riêng cho phân số | Phân số chuẩn của LaTeX |
| Bảng “mở” riêng, đồ thị `graphpanel` | `BookTable`, gói `fastgraph` |
