# StatCompute — Thống kê mô tả và xác suất thống kê

> Gói LaTeX `faststats` (phiên bản 1.0.0-phase2), thuộc bộ `*Compute`.

## Sử dụng

```latex
\usepackage{faststats}
```

Điểm vào của gói: `src/faststats.sty` (nạp phẳng 10 mô-đun trong `src/`). Trên Windows NTFS, `\usepackage{fastStats}` vẫn tự động nạp `src/faststats.sty` qua `TEXINPUTS` chứa `src//`.

## Cấu trúc thư mục

Gói tuân theo cấu trúc chuẩn của bộ `*Compute`; xem
[docs/plans/plan-001_2026-11-28_standardization-v1-phases-0-to-8.md](../docs/plans/plan-001_2026-11-28_standardization-v1-phases-0-to-8.md) (Mục 1) và
[docs/reviews/rev-001_2026-11-28_for-plan-001_structure-comparison-initial-and-post.md](../docs/reviews/rev-001_2026-11-28_for-plan-001_structure-comparison-initial-and-post.md).

### Quy ước đặt tên tài liệu mới

* Các tài liệu mới trong `plans/`, `manuals/`, `reviews/`, `design/` dùng định dạng chuẩn với dấu gạch ngang: `<loại>-<NNN>_<YYYY-MM-DD>_<mo-ta-ngan>.md` (ví dụ: `plan-010_2026-11-28_ke-hoach-moi.md`).
* Các tệp cũ dùng dấu gạch dưới (`_`) được giữ nguyên để không làm gãy liên kết nội bộ.

## Tài liệu & Tham chiếu API

* Chỉ mục API: [api/README.md](./api/README.md)
* Tài liệu chính: [api/faststats-user-api.md](./api/faststats-user-api.md) — Tài liệu đặc tả API hợp nhất `faststats`.

## Giấy phép

Xem [LICENSE](./LICENSE) và [CHANGELOG.md](./CHANGELOG.md).