# Hướng dẫn Khởi động nhanh & Quy tắc sử dụng (`fastlinalg` / `lpcompute`)

> **Gói:** `LinAlgCompute` (`fastlinalg` / `lpcompute` v3.0.0-alpha.4) · **Ngày:** 2026-11-28  
> **Tham chiếu đầy đủ:** [fastlinalg-user-api.md](../api/fastlinalg-user-api.md)

## 1. Cài đặt và Nạp gói

Gói hỗ trợ `pdflatex`, `xelatex` và `lualatex`. Có thể nạp bằng tên chuẩn mới hoặc tên cũ để tương thích ngược:

```latex
\usepackage{fastlinalg} % hoặc \usepackage{lpcompute}
```

## 2. Ví dụ 5 dòng đầu tiên

```latex
\documentclass{article}
\usepackage{fastlinalg}
\begin{document}
\LPSystem{he}[eq={2x+y=4, x-y=-1}]
Nghiệm của hệ: $x = \LPPrint{he.x}$, $y = \LPPrint{he.y}$.
\end{document}
```

## 3. Ba quy tắc cốt lõi

1. **Định danh (ID):** Bắt đầu bằng chữ cái ASCII, theo sau là chữ, số, `-` hoặc `_`. Mỗi ID khai báo một lần.
2. **Cú pháp danh sách & đối tượng:** Bọc danh sách chứa dấu phẩy trong `{...}`. Chọn đối số vị trí `{id}` hoặc khóa `id=...`, không dùng cả hai cùng lúc.
3. **Truy xuất Dot-Notation (`id.trường`):**
   * `\LPVal{id.prop}`: Đọc giá trị thô (expandable).
   * `\LPPrint{id.prop}`: Định dạng đẹp để in trong văn bản/toán.
   * `\LPGet{id.prop}{\macro}`: Gán giá trị vào macro cục bộ.

## 4. Các tình huống sử dụng phổ biến

| Tác vụ | Chuỗi lệnh |
|---|---|
| Giải & trình bày hệ phương trình | `\LPSystem` $\to$ `\LPPrintGaussSteps` hoặc `\LPPrintParamDiscussion` |
| Quy hoạch tuyến tính (miền nghiệm) | `\LPIneqSystem` $\to$ `\LPObjective` $\to$ `\LPOptimize` $\to$ `\LPPrintVertexTable` |
| Vẽ miền nghiệm & đường mức TikZ | `\LPTikzDrawRegion` + `\LPTikzDrawObjective` trong `tikzpicture` |
| Đếm điểm nguyên | `\LPIneqSystem` $\to$ `\LPTikzDrawLattice` |
| Ma trận hữu tỉ | `\LPMatrix` $\to$ `\LPPrintMatrix` |

Xem thêm các ví dụ biên dịch hoàn chỉnh trong thư mục [examples/](../examples/).