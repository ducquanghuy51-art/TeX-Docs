# `pure-mathematics`: khác biệt so với lõi

Lệnh và khóa theo [api-reference của lõi](../../../core/docs/api-reference.md). Khác ở phần vẽ:

| Thành phần | Khác |
| :--- | :--- |
| `\BookChapter` | Dải tối đầu trang mở chương |
| Đầu trang, số trang | Dải xanh; nhãn số trang ở mép |
| `BookExample`, `BookConcept`, `BookExam` | Khung có thẻ đầu đề |

## Không mang sang từ gói cũ

| Cũ | Thay bằng |
| :--- | :--- |
| Trang mở chương tối toàn trang | Dải tối; phần còn lại của trang dùng cho nội dung |
| Cột chú thích trong ví dụ giải | `\BookMarginNote` hoặc `\BookBeside` |
| Liên kết web, điểm thi trong lề | `\BookLink`, khóa `score` |
