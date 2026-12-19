# `olympiad-topic`: khác biệt so với lõi

Lệnh và khóa theo [api-reference của lõi](../../../core/docs/api-reference.md). Khác ở phần vẽ:

| Thành phần | Khác |
| :--- | :--- |
| `\BookChapter`, `\BookSection` | Băng chuyên đề; số mục trong ô xanh |
| `BookProblem` | Khung có đường kẻ trên dưới |
| `BookStrategy` | `kind=check` nền xanh lá, `kind=explain` nền cam |

## Không mang sang từ gói cũ

| Cũ | Thay bằng |
| :--- | :--- |
| Macro hình học riêng | `\documentclass[style=olympiad-topic, compute={geo}]{tsbook}` để nạp fastgeo |
| Bảng quy ước ký hiệu, danh mục định lý | `BookTable`, `\BookGlossary` |
| Liên kết hai chiều bài và gợi ý theo nút | Liên kết trang của `solutions=end` |
