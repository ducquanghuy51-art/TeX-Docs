# `solution-manual`: khác biệt so với lõi

Lệnh và khóa theo [api-reference của lõi](../../../core/docs/api-reference.md). Khác ở phần vẽ:

| Thành phần | Khác |
| :--- | :--- |
| `BookExample` | Khung “Câu” có thanh đầu đề xanh đậm |
| `\BookStep` | Nút mốc và nhãn bước |
| `BookStrategy`, `BookSummary`, `BookMarkScheme` | Khung cam, khung đáp án, khung chấm đỏ |

## Không mang sang từ gói cũ

| Cũ | Thay bằng |
| :--- | :--- |
| Mô phỏng phím Casio | `tabular` hoặc TikZ trong tài liệu |
| Phiếu đáp án tô màu đầu đề | `\BookPrintAnswers`, `\BookAnswerSheet` |
| Sao độ khó trên thanh câu | Khóa `level` của `BookProblem` |
