# Quy chuẩn Kiểm thử Hồi quy `l3build` (`design-017`, `T-Full`)

Chi tiết đầy đủ xem tại `docs/design/design-017_2026-12-02_chuan-hoa-kiem-thu-hoi-quy-l3build-t-full.md`.

1. **Độ phủ & Quy ước đặt tên trong `testfiles/`:**
   - Mỗi gói `*Compute` bắt buộc đạt độ phủ **≥ 85%** tổng số lệnh công khai (`\NewDocumentCommand` / `\NewExpandableDocumentCommand` trong `src/` và `drivers/`).
   - Quy ước đặt tên tệp mới: `<pkg>-NNN-<mo-ta-ngan-khong-dau>.lvt` (với `NNN` 3 chữ số, `000`–`899` cho unit/integration tests, `900`–`909` cho contract tests).
   - Bắt buộc có 2 bài kiểm thử hợp đồng chuẩn trên mọi gói:
     - `<pkg>-900-contract-syntax-theme.lvt`: kiểm tra tiền tố chuẩn (`design-013`), cú pháp đơn thức `{ m O{} }` (`design-016`), `\*Val` expandable, `\*Get` với `[into=\macro]`, và hệ thống `4+1` theme (`sgk-vietnam`, `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, `class-sync`, theo `design-015`).
     - `<pkg>-901-nodraw-guard.lvt`: kiểm tra chế độ `[nodraw]` nạp được bình thường và phát sinh guard báo lỗi chuẩn khi gọi lệnh vẽ.

2. **Quy tắc ổn định `.tlg` đa engine (`pdftex`, `xetex`, `luatex`):**
   - Dùng `\documentclass{article}`, `\input{regression-test.tex}`, nội dung `.lvt` thuần ASCII (không dùng `fontspec`, không dùng `[T5]{fontenc}`, không chứa ký tự UTF-8 có dấu).
   - **Không** đặt `\makeatletter` hoặc `\ExplSyntaxOn` bên trong `\TEST{...}{...}`; đặt các macro trợ giúp ở preamble trước `\START`.
   - Mọi đầu ra trực quan (TikZ, bảng biểu, văn bản trang trí) phải bọc trong `\OMIT \hfuzz=\maxdimen \hbadness=10000 ... \par \TIMO` (chèn `\par\noindent` giữa các hình liên tiếp) và chỉ ghi kết quả xác định dạng ASCII qua `\TYPE{key=val}` vào `.tlg`, tránh sai khác `Overfull \hbox` giữa `OT1/cmr` (`pdftex`) và `TU/lmr` (`xetex`/`luatex`).
   - Tránh bung trực tiếp macro toán học dễ vỡ (như `\sqrt`) trong `\TYPE{...}`; ưu tiên ghi giá trị số/ASCII.
   - Sinh `.tlg` chuẩn bằng `l3build save -e pdftex <test>` và kiểm chứng pass đồng thời trên cả 3 engine qua `l3build check`.
