# `olympiad-contest`: khác biệt so với lõi

Lệnh và khóa theo [api-reference của lõi](../../../core/docs/api-reference.md). Khác ở phần vẽ:

| Thành phần | Khác |
| :--- | :--- |
| `BookProblem` | Thẻ có huy hiệu số bài và điểm; khi `solutions=end` có liên kết “Lời giải tr. n” |
| `BookHint`, `BookSolution` | Ghi tên bài; lời giải dồn cuối có liên kết “Xem đề tr. n” |
| `BookExam` | Thẻ đầu đề: nhận thêm `source`, `year`; dùng như khối rỗng đứng trước các bài |
| `\BookPart` | Trang riêng, dải xanh, số lớn |
| `\BookCover` | Bìa xanh, cung tròn vàng |

## Không mang sang từ gói cũ

| Cũ | Thay bằng |
| :--- | :--- |
| Bảng thống kê cấu trúc đề (`printexamstats`) | Không có |
| Bảng tra theo chuyên đề (`printtopicindex`) | Khóa `topic` + `\BookPrintIndex` |
| Lời giải nhóm lại theo đề, lặp đầu đề | Lời giải theo thứ tự bài |
| Trang bìa, mở phần có hoa văn guilloche | Cung tròn |
