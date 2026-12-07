# Hướng dẫn Khởi động nhanh & Quy tắc sử dụng (`fastprob`)

> **Gói:** `ProbCompute` (`fastprob` v2.0.0) · **Ngày:** 2026-11-28  
> **Tham chiếu API:** [fastprob-user-api.md](../api/fastprob-user-api.md)

## 1. Cài đặt và Nạp gói

Gói hỗ trợ `pdflatex`, `xelatex` và `lualatex`, không phụ thuộc gói ngoài ngoài `xparse` và `tikz` (tự động nạp):

```latex
\usepackage{fastprob}
```

## 2. Ví dụ 6 dòng (Sơ đồ cây & Công thức Bayes)

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastprob}
\begin{document}
\ProbTree{XN}[
  branches = { A/0.02 -> { B/0.98, nB/auto }, nA/auto -> { B/0.05, nB/auto } },
  labels   = { A={Bệnh ($A$)}, nA={Khỏe ($\overline{A}$)}, B={Dương tính ($B$)}, nB={Âm tính ($\overline{B}$)} }
]
\ProbBayes{XN}[ hypothesis=A, evidence=B, into=bs1 ]
\ProbTikzDrawTree{XN}[ highlight=bs1, show-joint=true ]
\ProbExplainBayes{bs1}
\end{document}
```

## 3. Ba quy tắc cốt lõi

1. **Cú pháp Key-Value (`kebab-case`):** Dùng `\ProbCmd{<id>}[ key = val ]` (hoặc `id=<id>` bên trong `[...]`). Bọc danh sách chứa dấu phẩy trong `{...}`.
2. **Một ID bất biến & Phân tích lười:** Khai báo mô hình một lần (`\ProbTree`, `\ProbTable`, `\ProbEvents`, `\ProbRV`, `\ProbUrn`). Các phép suy luận phái sinh dùng khóa `into=<res-id>` để lưu kết quả mới.
3. **Truy xuất Dot-Notation (`{id.prop}`):** `\ProbVal` (giá trị thô), `\ProbPrint` (định dạng in), `\ProbGet` (lưu vào macro).

## 4. Chọn nhanh lệnh theo bài toán

| Bài toán | Lệnh chính |
|---|---|
| Tổ hợp, chỉnh hợp, hoán vị | `\ProbCount{c1}[op=comb, n=52, k=5]` |
| Nhị thức Newton | `\ProbNewton{nw}[expr={(2x-3/x^2)^6}, find-power=0]` |
| Hộp bi (có/không hoàn lại) | `\ProbUrn{u1}[items={red:6, blue:4}, draw=3, event={red>=2}]` |
| Biến cố & Biểu đồ Ven | `\ProbEvents{ev}[...]` $\to$ `\ProbTikzDrawVenn{ev}` |
| Cây xác suất & Bayes | `\ProbTree{T}[...]` $\to$ `\ProbBayes{T}[...]` $\to$ `\ProbExplainBayes{bs}` |
| Biến ngẫu nhiên rời rạc | `\ProbRV{X}[dist={0/0.1, 1/0.3, 2/auto, 3/0.2}]` |

Xem thêm 8 kịch bản mẫu trong thư mục [examples/](../examples/).