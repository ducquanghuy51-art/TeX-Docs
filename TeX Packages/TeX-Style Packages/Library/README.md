# Thư viện `TeX-Style` mới

Đang được xây theo [TSS 2.0](../../../docs/guides/tex-style-standard-guide.md) và [plan-002](../../../docs/plans/plan-002_tex-style-standardization.md).
Đã có lõi `core/` (`tsbook` 1.0.0, chưa chốt API cho tới sau P3), đủ 14 style, `plain` và `template/`. 14 thiết kế đã duyệt bằng mắt, có ảnh baseline.

| Thư mục | Nội dung | Trong Git |
| :--- | :--- | :---: |
| `core/` | Lớp `tsbook` và các mô-đun ([hướng dẫn](core/docs/user-guide.md)) | Có |
| `styles/<tên>/` | Mỗi thiết kế một dự án; 14 style và `plain` | Có |
| `template/` | Khung style mới | Có |
| `styles/<tên>/design/` | Đặc tả thiết kế chuyển từ thư viện cũ | Có |
| `reference/<tên>/` | Ảnh từng trang của thư viện cũ (chỉ có ở máy đã dựng; mã cũ ở tag `style-legacy`) | Không |

## Công cụ

| Lệnh | Việc |
| :--- | :--- |
| `.\scripts\verify-style.ps1` | Chạy mọi cổng bên dưới và `l3build check` |
| `node scripts/check-style.mjs` | Cấu trúc và lint (G0, G2) |
| `node scripts/style-ci.mjs [style ...]` | Cài sạch vào thư mục tạm rồi dựng `conformance`, `showcase` (G1, G4) |
| `node scripts/style-visual.mjs compare\|approve\|check [style ...]` | So ảnh với bản tham chiếu; duyệt và kiểm baseline |
| `node --test scripts/style-tools.test.mjs` | Test của chính bộ công cụ |
