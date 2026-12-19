# `math-lower-secondary`: khác biệt so với lõi

Lệnh và khóa theo [api-reference của lõi](../../../core/docs/api-reference.md). Khác ở phần vẽ:

| Thành phần | Khác |
| :--- | :--- |
| `\BookChapter` | Dải màu đầu trang (vòng 3 màu), số chương trong ô bo tròn |
| Hộp mục tiêu, khởi động, tóm tắt | Khung bo tròn có nhãn |
| `\BookMarginNote` | Phông viết tay TeX Gyre Chorus, đủ tiếng Việt |

## Không mang sang từ gói cũ

| Cũ | Thay bằng |
| :--- | :--- |
| Comic Neue, Alfa Slab One | TeX Gyre Chorus và Libre Franklin |
| Bong bóng thoại, nhân vật | `BookFeature`, `\BookNote` |
| Thước, nhiệt kế, mặt đồng hồ | TikZ trong tài liệu |
| Khung trang mở chương toàn trang | Dải màu đầu trang |
