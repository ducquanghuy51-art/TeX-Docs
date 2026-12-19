# `physics-diploma`: khác biệt so với lõi

Lệnh và khóa theo [api-reference của lõi](../../../core/docs/api-reference.md). Khác ở phần vẽ:

| Thành phần | Khác |
| :--- | :--- |
| `\BookChapter` | Ô số lớn; mỗi chương một màu (vòng 5) |
| `BookObjectives`, `BookExample`, `BookFeature` | Hộp có dải đầu đề |
| Nhãn | “Ý tưởng cốt lõi”, “Ví dụ giải”, “Câu hỏi” |

## Không mang sang từ gói cũ

| Cũ | Thay bằng |
| :--- | :--- |
| Lưới đồ thị, hệ trục | Gói `fastgraph` |
| Phông viết tay cho chú thích | `\BookMarginNote` |
| Mục lục theo nhóm màu | `\BookContents` |
| Phiếu đề thi hai cột | `BookExam`, `\BookAnswerSheet` |
