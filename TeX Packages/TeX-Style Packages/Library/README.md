# Thư viện `TeX-Style` mới

Đang được xây theo [TSS 2.0](../../../docs/guides/tex-style-standard-guide.md) và [plan-002](../../../docs/plans/plan-002_tex-style-standardization.md).
Đã có lõi `core/` (`tsbook` 1.0.0, chưa chốt API cho tới sau P3), bốn style (`plain`, `math-topics`, `olympiad-contest`, `cornell`) và `template/`.

| Thư mục | Nội dung | Trong Git |
| :--- | :--- | :---: |
| `core/` | Lớp `tsbook` và các mô-đun ([hướng dẫn](core/docs/user-guide.md)) | Có |
| `styles/<tên>/` | Mỗi thiết kế một dự án; mới có `plain` và ba style thí điểm | Có |
| `template/` | Khung style mới | Có |
| `styles/<tên>/design/` | Đặc tả thiết kế chuyển từ thư viện cũ | Có |
| `reference/<tên>/` | Ảnh từng trang của thư viện cũ, tạo bằng `node scripts/style-reference.mjs` | Không |

## Công cụ

| Lệnh | Việc |
| :--- | :--- |
| `.\scripts\verify-style.ps1` | Chạy mọi cổng bên dưới và `l3build check` |
| `node scripts/check-style.mjs` | Cấu trúc và lint (G0, G2) |
| `node scripts/style-ci.mjs [style ...]` | Cài sạch vào thư mục tạm rồi dựng `conformance`, `showcase` (G1, G4) |
| `node scripts/style-visual.mjs compare\|approve\|check [style ...]` | So ảnh với bản tham chiếu; duyệt và kiểm baseline |
| `node --test scripts/style-tools.test.mjs` | Test của chính bộ công cụ |
