# `physics-university`: khác biệt so với lõi

Lệnh và khóa theo [api-reference của lõi](../../../core/docs/api-reference.md). Khác ở phần vẽ:

| Thành phần | Khác |
| :--- | :--- |
| `\BookChapter` | Dải xám đầu trang, số chương ở góc |
| `BookStrategy`, `BookFeature` | Hộp đầu xanh đậm |
| `\BookNote[kind=warning]` | Khung đỏ son |

## Không mang sang từ gói cũ

| Cũ | Thay bằng |
| :--- | :--- |
| Khổ 210 × 275 mm | `a4` |
| Trang tổng kết nền kem toàn trang | `BookSummary` |
| Hai cột bài tập | Môi trường `multicols` trong tài liệu |
| Hình vector minh họa vật lí | Thuộc về tài liệu, không thuộc style |
| Chữ cái lớn đầu chương | Không có |
