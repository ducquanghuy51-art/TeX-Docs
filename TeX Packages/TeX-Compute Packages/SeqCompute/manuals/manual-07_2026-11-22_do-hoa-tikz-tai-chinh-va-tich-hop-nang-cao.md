# Tập 7: Đồ họa TikZ Tài chính & Tích hợp Nâng cao

[← Tập 6: Đồ họa TikZ Dãy số](manual-06_2026-11-22_do-hoa-tikz-theme-va-truc-quan-hoa-day-so.md) · [Mục lục Tổng](README.md) · [Tập 8: Xử lý Lỗi & Tra cứu Nhanh →](manual-08_2026-11-22_xu-ly-loi-bay-thuong-gap-va-tra-cuu-nhanh.md)

---

## Cơ chế Auto-Scaling Chống Tràn Kích thước (`! Dimension too large`)

Trong TikZ thuần, nếu đưa trực tiếp số tiền `500000000` (500 triệu VNĐ) vào tọa độ vẽ sẽ gây lỗi `! Dimension too large`. Các lệnh đồ họa tài chính của `fastseq` tự động:
1. Chia dữ liệu theo `unit-scale` (mặc định `1e6` = triệu đồng).
2. Tính bước chia trục đẹp theo chuẩn **Nice Numbers** ($\{1, 2, 2.5, 5\} \times 10^k$).
3. Quy đổi toàn bộ tọa độ sang đơn vị giấy `cm` trước khi phát lệnh vẽ TikZ — bảo đảm **0 lỗi tràn kích thước** ngay cả với khoản vay hàng tỷ đồng!

---

## 1. `\FinTikzCashFlow` — Sơ đồ Trục Thời gian Dòng tiền

* **Mục đích:** Vẽ trục thời gian từ kỳ $0$ đến kỳ $N$ kèm mũi tên dòng tiền vào/ra (khoản vay nhận ở $t=0$ và các kỳ trả $1 \dots N$). *(Cú pháp: Chỉ nhận `{fin-id}[...]`)*

#### Cú pháp chuẩn
```latex
\FinTikzCashFlow{vayDeu}[max-periods=6, unit-scale=1e6, unit-label={tr.d}, width=9.5cm]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| `max-periods` | Số nguyên dương | `6` | Số mốc kỳ tối đa hiển thị trên trục. |
| `unit-scale` | Số thực dương | `1e6` | Hệ số chia giá trị tiền (mặc định triệu đồng). |
| `unit-label` | `{chuỗi đơn vị}` | `{tr.d}` | Nhãn đơn vị ghi cạnh mũi tên vốn gốc. |
| `width`, `theme`, `bg` | Kích thước, theme | `width=9.5cm` | Chiều rộng sơ đồ và chủ đề màu. |

#### Dữ liệu sử dụng
Đọc `periods` và `principal` từ đối tượng tài chính `<fin-id>`.

#### Ví dụ Tự chạy (MWE)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{fastseq}

\begin{document}
\FinLoan{vay500}[principal=500000000, rate=0.75\%, rate-unit=monthly, months=6]
\FinTikzCashFlow{vay500}[max-periods=6, unit-scale=1e6, unit-label={tr.đ}, theme=modern-color]
\end{document}
```
> **Kết quả PDF dự kiến:** Trục thời gian $0 \dots 6$ với mũi tên xanh đi lên `500 tr.đ` tại $t=0$ và $6$ mũi tên đỏ đi xuống tại các kỳ $1..6$.

---

## 2. `\FinTikzBreakdown` — Biểu đồ Cột Chồng Gốc / Lãi & Đường Dư nợ

* **Mục đích:** Trực quan hóa cơ cấu mỗi kỳ trả nợ (cột chồng phần **Trả gốc** + phần **Tiền lãi**) kèm đường cong **Dư nợ cuối kỳ** giảm dần về `0`; tự dùng họa tiết gạch chéo khi chọn `theme=exam-bw`. *(Cú pháp: Chỉ nhận `{loan-id}[...]`)*

#### Cú pháp chuẩn
```latex
\FinTikzBreakdown{vayDeu}[theme=modern-color, unit-scale=1e6, show-balance-line=true]
\FinTikzBreakdown{vayDeu}[theme=exam-bw, unit-scale=1e6]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| `width`, `height` | Kích thước | `8.5cm`, `5cm` | Kích thước khung biểu đồ. |
| `unit-scale` | Số thực dương | `1e6` | Hệ số chia đơn vị tiền (triệu đồng). |
| `show-balance-line` | `true` \| `false` | `true` | Vẽ đường dư nợ cuối kỳ giảm dần về `0`. |
| `theme`, `bg` | Tên theme, màu nền | *(theo cấu hình)* | `exam-bw` tự dùng gạch chéo `north east lines` cho phần lãi. |

#### Dữ liệu sử dụng
Đọc `periods`, `principal`, `row.<k>.principal`, `row.<k>.payment`, `row.<k>.end`.

#### Ví dụ Tự chạy (MWE)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{fastseq}

\begin{document}
\FinLoan{vay500}[principal=500000000, rate=0.75\%, rate-unit=monthly, months=6, method=equal-payment]

% Bản màu hiện đại + bản đen trắng in đề thi (pattern gạch chéo)
\FinTikzBreakdown{vay500}[theme=modern-color, unit-scale=1e6, show-balance-line=true]

\medskip
\FinTikzBreakdown{vay500}[theme=exam-bw, unit-scale=1e6, show-balance-line=true]
\end{document}
```
> **Kết quả PDF dự kiến:** Khoản vay 500 triệu vẽ mượt không tràn kích thước; bản `exam-bw` phân biệt rõ phần gốc (đen đặc) và phần lãi (gạch chéo `north east lines`) cùng đường dư nợ về `0`.

---

## 3. `\FinTikzCompare` — Biểu đồ So sánh 2 Phương án Tài chính

* **Mục đích:** Vẽ biểu đồ cột đối chiếu trực quan giữa 2 phương án đã ghép cặp bằng `\FinCompare`. *(Cú pháp: Chỉ nhận `{cmp-id}[...]`)*

#### Cú pháp chuẩn
```latex
\FinTikzCompare{ssVay}[metric=payment, theme=exam-bw]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| `metric` | `payment` \| `cum-interest` \| `balance` | `payment` | Chỉ số đối chiếu giữa hai phương án. |
| `width`, `height` | Kích thước | `8.5cm`, `4.8cm` | Kích thước khung biểu đồ. |
| `theme`, `bg` | Tên theme, màu nền | *(theo cấu hình)* | Chủ đề màu sắc. |

#### Dữ liệu sử dụng
Đọc `first_id`, `second_id`, `first_label`, `second_label` và `total_interest` của hai phương án.

#### Ví dụ Tự chạy (MWE)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{fastseq}

\begin{document}
\FinLoan{vayDeu}[principal=120000000, rate=0.75\%, rate-unit=monthly, months=6, method=equal-payment]
\FinLoan{vayGoc}[principal=120000000, rate=0.75\%, rate-unit=monthly, months=6, method=equal-principal]
\FinCompare{ssVay}[first=vayDeu, second=vayGoc, labels={Trả đều EMI, Gốc đều}]

\FinTikzCompare{ssVay}[theme=sgk-vietnam, metric=cum-interest]
\end{document}
```
> **Kết quả PDF dự kiến:** Hai cột so sánh tổng lãi (triệu đồng) giữa `Trả đều EMI` và `Gốc đều`.

---

## 4. `\SeqTikzExportCoords` & Tích hợp TikZ Thuần (Smart Context)

* **Mục đích:** Xuất toàn bộ các điểm $(n, u_n)$ đã qua co giãn vật lý thành các `\coordinate (<prefix><k>)` bên trong môi trường `tikzpicture` để bạn vẽ thêm mũi tên, vòng khoanh hay chú thích bằng TikZ thuần khớp $100\%$ tọa độ. *(Cú pháp: Chỉ nhận `{seq-id}[...]`)*

#### Cú pháp chuẩn
```latex
\begin{tikzpicture}
  \SeqTikzPlot{dayA}[count=6, width=7cm, height=4.5cm]
  \SeqTikzExportCoords{dayA}[prefix=pt, count=6, width=7cm, height=4.5cm]
  \draw[red, thick, ->] (pt1) -- (pt6);
\end{tikzpicture}
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| `prefix` | Tiền tố tên điểm | *(rỗng)* | Tạo các tọa độ `(<prefix>1)`, `(<prefix>2)`, ... (vd. `prefix=pt` $\to$ `pt1`). |
| `count` | Số nguyên dương | `10` | Số điểm cần xuất tọa độ (khớp với `count` của `\SeqTikzPlot`). |
| `width`, `height` | Kích thước | *(theo cấu hình)* | **Bắt buộc khớp** `width`, `height` của `\SeqTikzPlot` để tọa độ trùng khít. |

#### Ví dụ Tự chạy (MWE) — Smart Context + ExportCoords
```latex
\documentclass[12pt,a4paper]{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{fastseq}

\begin{document}
\SeqFormula{dayA}[var=n, expr={(3*n - 2)/(n + 1)}]

\begin{tikzpicture}
  % Smart Context: tự chuyển sang scope khi đặt trong tikzpicture
  \SeqTikzPlot{dayA}[count=6, width=7cm, height=4.2cm]
  \SeqTikzExportCoords{dayA}[prefix=pt, count=6, width=7cm, height=4.2cm]
  \draw[red, thick, -{Stealth}] (pt1) to[bend left=20] (pt6);
  \node[above, font=\scriptsize, red] at (pt6) {Điểm thứ 6};
\end{tikzpicture}
\end{document}
```
> **Kết quả PDF dự kiến:** Đồ thị 6 điểm kèm mũi tên cong màu đỏ nối chính xác từ điểm $n=1$ đến điểm $n=6$ và nhãn chú thích.

> [!TIP]
> Luôn truyền cùng bộ giá trị `count`, `width`, `height` cho cả `\SeqTikzPlot` và `\SeqTikzExportCoords` để hai hệ tọa độ giấy khớp tuyệt đối từng milimet.
