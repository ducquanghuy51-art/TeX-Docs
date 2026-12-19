# Review 009: TeX-Style P5, chuyển TeX Editor sang `tsbook`

Ngày: 2026-12-19. Nhánh: `style/p0-freeze` (chưa đẩy). Theo [plan-002](../plans/plan-002_tex-style-standardization.md) mục 10.

## Kết quả

| Mã | Trạng thái |
| :--- | :--- |
| P5-01 | `olympiadbook.sty` được thay bằng lõi `tsbook`, `plain`, `olympiad-contest` trong `builtin_packages/` |
| P5-02 | Catalog, `styleLine`, `rootIncludes`, `snippets` hiểu style chọn bằng `\documentclass` |
| P5-03 | `demos/book-olympiad` viết lại, dựng bằng `latexmk` được 15 trang |
| P5-04 | Daemon tự chọn LuaLaTeX cho `tsbook`, bỏ bước dump `.fmt`, đặt `LUAINPUTS` |
| P5-05 | Sửa `AGENTS.md`, hướng dẫn editor, đóng review-003. `.gitignore` sửa cùng P5-07 |
| P5-06 | Máy này không có `~/.fasttex/packages`, không có gì để dọn |
| P5-07 | Chưa làm, chờ duyệt |

## Kiểm trên máy (bổ sung 2026-12-19)

Đã cài Rust 1.100.1 và Visual Studio Build Tools 2022 (MSVC 14.44, Windows SDK 26100).

- `cargo test --workspace` đạt với `TEMP` mặc định của máy (đường dẫn rút gọn `INTELP~1`).
- Demo `book-olympiad` dựng qua daemon: 15 trang, 10 cảnh báo (Underfull, Overfull), khoảng 95 giây.
- `fasttex-studio` (bản debug) build được, mở được và hiện giao diện.
- Giao diện: `tsc -b` đạt, `vitest` 19/19 đạt (6 tệp), `oxlint` không báo lỗi.

Còn lại:

- Chưa mở và biên dịch demo bằng thao tác trong ứng dụng.

## Lỗi đường dẫn có `~` (đã sửa)

TeX đọc tên tệp trên dòng lệnh như mã TeX, nên `~` (tên rút gọn 8.3 của Windows) làm đường dẫn bị cắt và không ra PDF. Lỗi có từ trước P5.

- pdfLaTeX, XeLaTeX, LuaLaTeX: khi đường dẫn có `~`, truyền `\input{\detokenize{...}}` kèm `-jobname`.
- `latexmk` từ chối mọi tên có `~`: đổi tên rút gọn về tên đầy đủ trước khi gọi. Thư mục đặt tên thật có `~` thì `latexmk` vẫn không biên dịch.

## Đo đạc

| Việc | Kết quả |
| :--- | :--- |
| Dump `.fmt` của `tsbook` bằng LuaLaTeX | Thất bại sau khoảng 30 giây |
| `tsbook` khi chỉ đặt `TEXINPUTS` | Dừng: không tìm thấy module `tsbook-margin` |

Vì không dùng cache preamble, mỗi lượt biên dịch `tsbook` mất cả thời gian nạp lớp (13 đến 36 giây trên máy này).

## Đổi khác

- Mẫu olympiad mới đơn giản hơn: không còn bảng thống kê đề, bảng tra cứu chuyên đề, điểm ở lề, chế độ `examonly` riêng (dùng `solutions=none`), và đoạn mã `verbatim` trong lời giải.
- Áp dụng style `tsbook` thay dòng `\documentclass` và gỡ dòng gói `fasttheme`, `audino`, `olympiadbook`. Các gói khác trong preamble được giữ, có gói có thể xung đột với `tsbook`.
- Tài liệu cũ còn dùng `\usepackage{olympiadbook}` sẽ không còn biên dịch được trong editor.
