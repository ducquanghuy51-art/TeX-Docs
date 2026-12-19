# Thư viện `TeX-Style` mới

Đang được xây theo [TSS 2.0](../../../docs/guides/tex-style-standard-guide.md) và [plan-002](../../../docs/plans/plan-002_tex-style-standardization.md).
**Chưa có mã dùng được.**

| Thư mục | Nội dung | Trong Git |
| :--- | :--- | :---: |
| `styles/<tên>/design/` | Đặc tả thiết kế chuyển từ thư viện cũ | Có |
| `reference/<tên>/` | Ảnh từng trang của thư viện cũ, tạo bằng `node scripts/style-reference.mjs` | Không |

Lõi `core/` và `template/` được tạo ở giai đoạn P2.

## Công cụ

| Lệnh | Việc |
| :--- | :--- |
| `.\scripts\verify-style.ps1` | Chạy mọi cổng bên dưới và `l3build check` |
| `node scripts/check-style.mjs` | Cấu trúc và lint (G0, G2) |
| `node scripts/style-ci.mjs [style ...]` | Cài sạch vào thư mục tạm rồi dựng `conformance`, `showcase` (G1, G4) |
| `node scripts/style-visual.mjs compare\|approve\|check [style ...]` | So ảnh với bản tham chiếu; duyệt và kiểm baseline |
| `node --test scripts/style-tools.test.mjs` | Test của chính bộ công cụ |

Khi lõi chưa có (trước P2), `check-style` và `style-ci` **báo lỗi** vì không có dự án nào để kiểm.
