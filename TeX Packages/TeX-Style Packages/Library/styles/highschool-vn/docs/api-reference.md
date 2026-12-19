# `highschool-vn`: khác biệt so với lõi

Lệnh và khóa theo [api-reference của lõi](../../../core/docs/api-reference.md). Khác ở phần vẽ:

| Thành phần | Khác |
| :--- | :--- |
| `\BookPart` | Trang mở phần với số hai chữ số |
| `\BookChoices` | Chữ cái khoanh tròn |
| Đầu trang | Đường kẻ mảnh |

## Không mang sang từ gói cũ

| Cũ | Thay bằng |
| :--- | :--- |
| Bìa có hình vẽ, trang bản quyền riêng | `\BookCover`, `\BookTitlePage` |
| Dữ liệu đề tách khỏi trình bày, xáo mã đề | Chưa có; soạn trực tiếp trong `BookExam` |
| Phiếu trả lời đủ ba phần, nhật ký sau bài làm | `\BookAnswerSheet` (A–D), `BookTable` |
