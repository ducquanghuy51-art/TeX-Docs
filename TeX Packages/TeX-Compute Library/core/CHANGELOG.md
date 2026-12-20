# Changelog

## [Unreleased]

- Module `msg`: thông báo `bad-input`, `unknown-id`, `unknown-field` (en, vi).
- Module `store`: kho đối tượng, mỗi trường một control sequence (design-001).
- Module `bigint` (chuyển từ kernel `fastgraph`) và `rat` (design-001, thiết kế A); oracle cho cả hai.
- Thông báo `zero-division`.
- Module `number` (đọc, làm tròn chính xác, định dạng `vi/en`, bội của π) và `surd` (căn thức).
- Module `parse`: đọc số nguyên, danh sách, `tên=giá trị`, điểm, `id.trường`; thông báo `duplicate-key`.
- Thông báo `limit-exceeded`, `not-exact`; `bad-input` dùng chung cho mọi loại giá trị.
