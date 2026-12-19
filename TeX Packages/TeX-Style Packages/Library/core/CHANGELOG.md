# Changelog: tsbook

## [Unreleased]

### Added
- Khóa `topic`, `level`, `source` cho bài toán.
- Liên kết bài và lời giải dồn cuối: `\l_tsbook_ref_tl`, `\tsbook_page_ref:n`.

### Fixed
- Không còn dòng mồ côi, dòng góa (penalty 10000).
- Bản gắn thẻ PDF (`\DocumentMetadata`): `\BookPrintAnswers` và thuật ngữ không còn làm dừng biên dịch.
- Đầu trang và chân trang rộng đúng bằng phần chữ khi style đổi lề.
- Khóa `score` nhận dấu phẩy thập phân, kể cả dạng `0{,}25`.
- Cảnh báo tương phản gọi biến thể thông báo không tồn tại và làm dừng biên dịch.

## [1.0.0] - 2026-12-19

### Added
- First version (plan-002, P2).
