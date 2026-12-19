# Báo cáo P1: công cụ cho thư viện `TeX-Style`

> Ngày: 2026-12-19. Kế hoạch: [plan-002](../plans/plan-002_tex-style-standardization.md), mục 6.

## 1. Kết quả theo mã việc

| Mã | Tệp | Ghi chú |
| :--- | :--- | :--- |
| P1-01 | `scripts/sync-packages.mjs`, `scripts/style-lib.mjs` | Style chỉ đọc `Library/`; chép phẳng cả `assets/`; trùng tên thì thoát mã 1; chỉ xóa tệp có trong `manifest.json`; phần Compute giữ nguyên |
| P1-02 | `scripts/check-style.mjs` | Cổng G0, G2; không có dự án thì lỗi |
| P1-03 | `scripts/style-ci.mjs` | Cài sạch, dựng song song 4, có giới hạn thời gian |
| P1-04 | `scripts/style-visual.mjs` | `compare`, `approve`, `check` |
| P1-05 | `scripts/verify-style.ps1`, `scripts/style-tools.test.mjs` | Một lệnh cho mọi cổng |

## 2. Đã kiểm

- `node --test scripts/style-tools.test.mjs`: 8/8 đạt. Gồm `sync` (cài phẳng, trùng tên, xóa tệp cũ),
  từng quy tắc của `check-style`, `style-ci` dựng thật bằng LuaLaTeX, và baseline ảnh phát hiện trang đổi.
- `verify-style.ps1` trên gói mẫu của tiêu chuẩn (ngoài repo): `style-ci` 4/4, `l3build check` đạt,
  `check-style` báo 15 lỗi đúng như mong đợi (gói mẫu thiếu tệp dự án và có một màu ngoài khối token).

## 3. Chưa kiểm

- Chế độ `style-visual compare` chưa chạy lần nào.
- `scripts/test-clean-install.mjs` (của việc khác, chưa commit) chưa chạy lại sau khi sửa `sync-packages.mjs`.
  Phần thu thập Compute không đổi, và test `sync` ở trên đã chạy đồng bộ đầy đủ vào thư mục tạm.

## 4. Khác plan hoặc tiêu chuẩn

- Màu dạng số trong style phải nằm giữa `% <tokens>` và `% </tokens>` (đã ghi vào TOK-1 và mã mẫu 17.6).
  `check-style` không kiểm độ dài viết số.
- “Thiếu thành phần”: `check-style` đối chiếu tên với `\c_tsbook_components_clist`; việc thiếu trình bày
  do `\BookCheckComplete` bắt khi `style-ci` dựng `conformance`.
- Thêm `Library/.gitattributes` để mã luôn dùng LF.

## 5. Lưu ý

- Từ lần đồng bộ sau, gói style **cũ** không còn được cài vào `~/.fasttex/packages`. Máy này chưa từng đồng bộ
  vào đó. Máy đã đồng bộ trước đây sẽ bị xóa các tệp style cũ có trong `manifest.json`.
- `Library/` chưa có mã, nên `verify-style.ps1` chạy mặc định sẽ báo lỗi cho đến khi P2 tạo lõi.
- Các commit P1 nằm trên nhánh `style/p0-freeze`: có việc khác đang sửa cùng thư mục làm việc nên không đổi nhánh.
