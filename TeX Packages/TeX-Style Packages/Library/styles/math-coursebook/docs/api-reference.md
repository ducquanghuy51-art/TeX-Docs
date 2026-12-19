# `math-coursebook`: khác biệt so với lõi

Lệnh và khóa theo [api-reference của lõi](../../../core/docs/api-reference.md). Khác ở phần vẽ:

| Thành phần | Khác |
| :--- | :--- |
| `\BookChapter` | Số chương lớn; mỗi chương một màu (vòng 3), nền lượn sóng |
| `BookExample` | Khung xanh dương đổ bóng |
| Chân trang | Đường kẻ, số trang và tên chương |

## Không mang sang từ gói cũ

| Cũ | Thay bằng |
| :--- | :--- |
| Ảnh mở chương | `\BookChapter[image=]` |
| Hộp từ khóa riêng | `\BookMarginNote` |
| Bảng hai cột lời giải và giải thích | `\BookBeside` |
