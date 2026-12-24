# tccore

Lõi chung của `TeX-Compute Library` (xây lại theo `design-001` và `plan-010`).

## Các module

| Nhóm | Module | Vai trò |
| :--- | :--- | :--- |
| Thông báo & số học | `msg`, `number`, `bigint`, `rat`, `surd`, `value` | Báo lỗi `vi`/`en`, số nguyên lớn, phân số, căn thức, ba dạng giá trị |
| Nhập liệu & lệnh | `parse`, `setup`, `command`, `store`, `object` | Đọc khóa an toàn catcode, ưu tiên K8, giao dịch lưu trữ đối tượng |
| Biểu thức | `expr`, `eval`, `lua` | Phân tích biểu thức, đánh giá `l3fp` và nhánh Lua tăng tốc |
| Giao diện vẽ | `theme`, `draw` | Token/vai trò/kế thừa 4 tầng, 17 lệnh vẽ và bộ ghi vết |

## Sáu theme đi kèm

`default`, `sgk-vietnam`, `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, `class-sync`.

## Cách dùng

```latex
\usepackage{tccore}       % không nạp TikZ (giữ H6)
\usepackage[draw]{tccore} % nạp thêm lớp vẽ và TikZ
```

Tài liệu đầy đủ: `tccore.pdf` (nhà phát triển) và `tccore-user.pdf` (người dùng) sinh bởi `l3build doc`.
