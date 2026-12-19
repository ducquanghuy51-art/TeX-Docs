# Báo cáo P0: đóng băng và kiểm kê thư viện `TeX-Style`

> Ngày: 2026-12-19. Nhánh: `style/p0-freeze` (chưa push). Kế hoạch: [plan-002](../plans/plan-002_tex-style-standardization.md).

## 1. Kết quả theo mã việc

| Mã | Kết quả |
| :--- | :--- |
| P0-01 | Commit riêng 20 tệp đang sửa dở (`dc0c265`) và các tài liệu (`cb162fc`). Các sửa đổi Compute **chưa được chạy thử** |
| P0-02 | Tag `style-legacy`; `Book/README.md` ghi đóng băng. Tag đặt ở commit đóng băng |
| P0-03 | 14 bộ ảnh trong `Library/reference/` (không commit, khoảng 9 MB), tạo lại bằng `node scripts/style-reference.mjs` |
| P0-04 | [component-inventory.md](../design/component-inventory.md): 712 mục, chia nhóm chuẩn, mở rộng lõi, bỏ |
| P0-05 | 14 tệp `design/master-spec.md`, kèm bản chép tài liệu thiết kế cũ ở gói nào có |
| P0-06 | Không tìm thấy thư mục `raw/` hay `_backups/` nào **trên máy này**. Máy khác chưa kiểm |
| P0-07 | [adr-001](../design/adr-001_tex-style-rebuild.md) ghi K1–K7 |

## 2. Ảnh tham chiếu

| Nguồn | Style | Số trang |
| :--- | :--- | :--- |
| Dựng từ mã | calculus-classic, further-pure, solution-manual, highschool-vn, olympiad-contest, olympiad-topic, cornell, calculus-modern, math-lower-secondary, math-topics | bằng `showcase.pdf` đã commit |
| `showcase.pdf` đã commit (không dựng được) | physics-university, pure-mathematics, physics-diploma | 7, 8, 6 |
| Dựng với phông thay thế TeX Gyre | math-coursebook | 2 (không có PDF cũ để đối chiếu) |

Hạn chế:

- Ảnh của `math-coursebook` không đúng số đo chữ, và trang 1 có chữ đè nhau trong khung ví dụ. Chỉ dùng để xem bố cục.
- Mới xem bằng mắt vài trang; các trang còn lại chưa rà.
- Ảnh 72 dpi. Cần soi chi tiết thì mở `reference.pdf` cạnh đó.

## 3. Việc cần lưu ý trước P2

- Kiểm kê phân loại **theo tên lệnh**, chưa đọc định nghĩa. Rà lại từng style ở P3, P4.
- Đặc tả được trích tự động; khổ giấy và màu của vài gói không trích được.
- Khi kết thúc P0, cây làm việc còn thay đổi **không thuộc P0** (`TrigCompute/build.lua`, `scripts/dev.ps1`,
  `scripts/test-clean-install.mjs`). Không đụng tới. Cần tránh hai phiên cùng làm việc trên một thư mục.

## 4. Mốc M0

Đạt, với hai ngoại lệ nêu trên: `raw/` trên máy khác chưa kiểm, và cây làm việc đang có thay đổi của việc khác.
Bước tiếp theo theo kế hoạch: P1 (công cụ), P2 (lõi).
