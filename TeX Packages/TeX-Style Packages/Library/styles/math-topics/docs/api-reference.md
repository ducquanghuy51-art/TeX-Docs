# `math-topics`: khác biệt so với lõi

Lệnh và khóa theo [api-reference của lõi](../../../core/docs/api-reference.md). Khác ở phần vẽ:

| Thành phần | Khác |
| :--- | :--- |
| `\BookPart` | Trang “Chủ đề n” dạng thẻ gấp góc; đổi màu `tcPrimary` cho cả chủ đề (vòng 5 màu) |
| `BookObjectives` | Khung “Đề cương” nền kem, viền cam |
| `BookExample` | “Ví dụ mẫu”, dải xanh có mũi tên |
| `BookExercise` | Nhãn bài tập treo ở lề; không đóng khung |
| `\BookMarginNote` | Chữ nghiêng đỏ, như lời giáo viên |

## Không mang sang từ gói cũ

| Cũ | Thay bằng |
| :--- | :--- |
| Mũi tên nối ghi chú lề vào dòng chữ (`calloutanchor`) | Ghi chú lề không nối |
| Sơ đồ chia thừa số (`factorladder`), bảng chấm (`dottedtable`) | `tabular` hoặc TikZ trong tài liệu |
| Phông Zemke Hand, Comic Neue | Fira Sans nghiêng (Comic Neue thiếu chữ Việt) |
| Danh sách nội dung trên thẻ chủ đề | `\BookContents` |
| Mức cơ bản và nâng cao (`core`, `extended`) | Không có |
