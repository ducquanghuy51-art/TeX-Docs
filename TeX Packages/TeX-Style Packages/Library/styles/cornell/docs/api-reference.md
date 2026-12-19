# `cornell`: khác biệt so với lõi

Lệnh và khóa theo [api-reference của lõi](../../../core/docs/api-reference.md). Khác ở phần vẽ:

| Thành phần | Khác |
| :--- | :--- |
| `BookCueLayout`, `\BookCue` | Cột gợi ý bên trái có đường kẻ dọc chạy qua các trang |
| `\BookWriteSpace`, `BookEssay` | Lưới chấm thay cho dòng kẻ |
| `BookFeature` | Thêm `type=cheatsheet` (bảng công thức, đầu đề tối) |
| `\BookChoices` | Chữ cái khoanh tròn |
| `\BookChapter` | Trang mở chương có số lớn; thẻ màu ở mép ngoài |

## Không mang sang từ gói cũ

| Cũ | Thay bằng |
| :--- | :--- |
| Sơ đồ cây, đường cong, dãy phím máy tính (nhóm D2, `CS*`) | TikZ hoặc gói `*Compute` trong tài liệu |
| Bảng điền lượt ôn trên trang mở chương | `BookChecklist` |
| Trang tra theo thẻ (`PrintTagIndex`) | Khóa `topic` + `\BookPrintIndex` |
| `CornellFillBlank` | `\BookShortAnswer` |
| Khổ letter | `a4`, `b5`, `17x24` |
