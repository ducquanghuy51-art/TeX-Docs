# Khuôn mẫu Ví dụ Chuẩn (`docs/templates/examples/`)

Thư mục này chứa bộ khuôn mẫu dùng chung cho toàn bộ 9 gói `*Compute`, triển khai trực tiếp quy chuẩn **6 thành phần bắt buộc** trong [design-014](../../docs/design/design-014_2026-12-02_chuan-hoa-vi-du-thuc-te-va-quy-chuan-examples.md).

## 1. Thành phần tệp
- `tc-example.sty`: Gói macro/style chuẩn dùng chung, tự động thích ứng 3 engine (`pdflatex`, `xelatex`, `lualatex`) với tiếng Việt UTF-8 và cung cấp các môi trường chuẩn hóa cho 6 thành phần.
- `example-template.tex`: Tệp LaTeX mẫu sẵn sàng copy để tạo ví dụ mới.
- `sync_template.py`: Script đồng bộ `tc-example.sty` và `example-template.tex` vào `<Pkg>/examples/common/` của cả 9 gói `*Compute`.

## 2. Cách tạo ví dụ mới
1. Tạo thư mục theo chuẩn `design-000`:
   `<Pkg>/examples/example-NN_YYYY-MM-DD_<mo-ta-khong-dau>/`
2. Sao chép `examples/common/example-template.tex` thành `example-NN_YYYY-MM-DD_<mo-ta-khong-dau>.tex`.
3. Điền đầy đủ 6 thành phần, chỉ dùng bộ lệnh chuẩn `design-013`, biên dịch kiểm tra trên `pdflatex`, `xelatex`, `lualatex` qua `python <Pkg>/qa/qa.py`, và dọn sạch artifacts trước khi hoàn tất.

## 3. Tham chiếu nhanh Macro & Môi trường trong `tc-example.sty`
| Thành phần (`design-014`) | Lệnh / Môi trường | Ghi chú sử dụng |
|---|---|---|
| Tùy chỉnh màu nhấn | `\tcSetAccent{<HEX>}` hoặc `[accent=<HEX>]` | Mặc định `1E3A5F` |
| Thành phần 1 (Header) | `\tcExampleHeader{<Gói>}{<Tiêu đề>}{<Mô tả>}` | Hộp tiêu đề đầu trang |
| Thành phần 1 (Metadata) | `\tcMetadata{pkg=..., category=..., source=..., commands=..., engines=...}` | Tự định dạng bảng 5 dòng |
| Thành phần 2 (Đề bài) | `\begin{tcProblem}[<Tiêu đề phụ>] ... \end{tcProblem}` | Hộp xanh dương nhấn trái |
| Thành phần 3 (Lời giải) | `\begin{tcSolution}[<Tiêu đề phụ>] ... \end{tcSolution}`, `\tcResultBadge{<Nhãn>}{<Giá trị>}` | Hộp xanh lá cho kết quả động |
| Thành phần 4 (Mã nguồn) | `\begin{tcCodeAndOutput}[<Tiêu đề>]` hoặc `\begin{tcCodeListing}[<Tiêu đề>]` | Dùng `tcblisting` |
| Thành phần 5 (Gói phụ trợ) | `\begin{tcPackages} \tcPkgRow{<Gói>}{<Vai trò>}{<Phân loại>} \end{tcPackages}` | Bảng 3 cột chuẩn |
| Thành phần 6 (Đề xuất) | `\begin{tcFeedback}`, `\tcStrength`, `\tcFriction`, `\tcSuggestion{<Lệnh>}{<P1/P2/P3>}{<Mô tả>}`, `\tcNoSuggestion` | Hộp vàng ghi nhận phản hồi |

## 4. Đồng bộ vào 9 gói `*Compute`
```bash
python docs/templates/examples/sync_template.py
python docs/templates/examples/sync_template.py --check
```
