# Cầu nối `.cls` (`class-sync` Demo — `design-015`)

Thư mục này cung cấp bộ `.cls` mẫu kiểm chứng giao thức **Layer 1 Semantic Tokens** giữa lớp tài liệu (`.cls`) và toàn bộ 9 gói `*Compute`:

- `tc-book-demo.cls`: Lớp sách mẫu hỗ trợ `[sgk]`, `[ruby]`, `[bw]`, định nghĩa bộ token `tcCanvas`, `tcInk`, `tcPrimary`, `tcSecondary`, `tcAccent`, `tcHighlight`, `tcMuted`, `tcAxis`, `tcGrid`, `\tcClassBWMode`, `\tcClassLineWidth`, `\tcClassLabelFont`, `\tcClassThemeActive`.
- `demo-class-sync.tex`: Tài liệu minh họa nạp nhiều gói `[draw]` cùng lúc mà không cần gọi `\<Pfx>Theme`; toàn bộ hình vẽ tự động đồng bộ theo `.cls`.

## Chạy thử (với `TEXINPUTS` trỏ vào `src/` + `drivers/` của các gói)
Chỉ cần đổi `\documentclass[ruby]{tc-book-demo}` sang `[bw]` hoặc `[sgk]` là toàn bộ hình vẽ của các gói `*Compute` tự đổi theo phong cách mới.
