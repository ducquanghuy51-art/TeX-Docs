# ADR 001: Xây lại sạch thư viện `TeX-Style`

> Ngày: 2026-12-19. Trạng thái: **đã duyệt**. Liên quan: [plan-002](../plans/plan-002_tex-style-standardization.md), [tiêu chuẩn TSS 2.0](../guides/tex-style-standard-guide.md).

## Bối cảnh

Đo trên TeX Live 2026: đồng bộ rồi nạp thử chỉ đạt 5/14 gói, showcase dựng được 10/14, mỗi gói một bộ cơ chế riêng.
Chi tiết ở mục 2 của plan-002.

## Quyết định

| Mã | Quyết định | Cách duyệt |
| :--- | :--- | :--- |
| K1 | Không alias, không lớp tương thích, không tệp chuyển hướng | Chủ dự án yêu cầu |
| K2 | Xây ở cây mới `Library/`, đóng băng `Book/` | Đề xuất được nêu trước khi bắt đầu P0, không bị phản đối |
| K3 | Một lớp `tsbook`, lõi dùng chung, mỗi thiết kế là một style | Duyệt trực tiếp |
| K4 | Chỉ LuaLaTeX | Duyệt trực tiếp |
| K5 | 100% expl3, không chép mã LaTeX2e cũ | Như K2 |
| K6 | Tên style trung tính (bảng ở mục 4 của plan-002) | Duyệt trực tiếp |
| K7 | Chỉ phông tự do có trong TeX Live, đủ chữ Việt | Như K2 |

## Hệ quả

- Tài liệu viết cho gói cũ không biên dịch được với thư viện mới.
- `TeX Editor` phải chuyển đổi trước khi xóa `Book/` (plan-002, P5).
- Thiết kế từng dùng phông thương mại sẽ khác bản cũ về số đo chữ.
