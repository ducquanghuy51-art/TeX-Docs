# Changelog

## [Unreleased]

- Bỏ driver `explain` của thư viện: chỉ còn driver `draw`. Gỡ các vai trò `table`, `table.stat`, `table.variation`, `explain`, `explain.exam`, token `layout.explain-fill` và nhóm token `palette.*`, và tùy chọn `explain` của lõi.
- Vai trò theme cho các gói tính toán: `chart.*` (cột, đường, trục, bảng màu `chart.series.1..6`), `tree.*`, `venn.*`, `karnaugh.*`, `graph.*`, `plot.*` (plan-007, đợt 5.0d).
- Module `expr`: đọc biểu thức (nhân ngầm, hàm, hằng), chuẩn hóa, giá trị chính xác bằng phân số (plan-007, đợt 5.0c).
- Module `eval`: giá trị `\fp_*`, tổng và tích phân điểm giữa; chạy bằng Lua trên LuaTeX (nhanh hơn 70 đến hơn 9.000 lần), cảnh báo `slow-loop` khi không có Lua.
- Thông báo `undefined-value`, `slow-loop`.
- Sửa: `<P>Val`, `<P>Get`, `<P>Print` đọc được phân số mà bộ giải lưu dạng `{p}{q}`; trước đó `200` in thành `2001`.
- Vai trò theme `curve.strict`.
- Module `msg`: thông báo `bad-input`, `unknown-id`, `unknown-field` (en, vi).
- Module `store`: kho đối tượng, mỗi trường một control sequence (design-001).
- Module `bigint` (chuyển từ kernel `fastgraph`) và `rat` (design-001, thiết kế A); oracle cho cả hai.
- Thông báo `zero-division`.
- Module `number` (đọc, làm tròn chính xác, định dạng `vi/en`, bội của π) và `surd` (căn thức).
- Module `lua`: nhân, chia, ước chung số lớn chạy bằng Lua trên LuaTeX, kết quả giống hệt nhánh TeX.
- Chia số lớn cho số tối đa 5 chữ số tính theo khối 4 chữ số, nhanh hơn nhiều lần.
- Tài liệu: trạng thái, độ phức tạp, ví dụ biên dịch được, bảng khóa sinh tự động.
- Module `theme`: token, vai trò, kế thừa, `\TCDefineTheme`, `\TCTheme`, `\TCStyle`, `\TCSetRenderer`, hook; 5 theme có sẵn.
- Module `setup` và `command`: từ điển khóa, `Setup`/`Scope`/preset, `\tc_command_new:nnn`, bộ lệnh chung theo tiền tố, `\TCDefinePreset`, `\TCShow`.
- Module `parse`: đọc số nguyên, danh sách, `tên=giá trị`, điểm, `id.trường`; thông báo `duplicate-key`.
- Thông báo `limit-exceeded`, `not-exact`; `bad-input` dùng chung cho mọi loại giá trị.
- `\tc_msg_new:nnnn`, `\tc_msg_report:nnnn` cho thông báo của gói dùng lõi.
- Thông báo `bad-input` không còn để trống phần "Cần ..." với khóa của gói khác.
