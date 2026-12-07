# Tập 5: Bảng biểu, Lời giải SGK & Khảo thí THPT 2025+

[← Tập 4: Toán Tài chính CĐ 12.3](manual-04_2026-11-22_toan-tai-chinh-chuyen-de-12-3.md) · [Mục lục Tổng](README.md) · [Tập 6: Đồ họa TikZ Dãy số →](manual-06_2026-11-22_do-hoa-tikz-theme-va-truc-quan-hoa-day-so.md)

---

## Phần A — Bảng Số hạng & Lời giải Tự luận Dãy số

### 1. `\SeqPrintTermsTable` — Bảng Số hạng & Tam giác Sai phân

* **Mục đích:** In bảng giá trị $(n, u_n, S_n)$ theo chiều ngang (tự ngắt bảng nếu vượt quá $10$ cột) hoặc chiều dọc, và tự động dựng tam giác sai phân nhiều tầng tô đậm hàng hằng số cho `\SeqDiff`. *(Cú pháp: Chỉ nhận `{id}[...]`)*

#### Cú pháp chuẩn
```latex
\SeqPrintTermsTable{ap1}[from=1, to=12, show-sum=true]
\SeqPrintTermsTable{sqDiff}[fmt=frac]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| `from`, `to` | Số nguyên | `from=1`, `to=8` | Khoảng chỉ số cần in bảng (với dãy thường). |
| `show-sum` | `true` \| `false` | `false` | Thêm hàng/cột tổng riêng phần $S_n$. |
| `orientation` | `horizontal` \| `vertical` | `horizontal` | `horizontal` tự tách nhiều bảng $\le 10$ cột. |
| `fmt` | `auto` \| `frac` \| `dec` | `auto` | Định dạng số hạng trong bảng. |

#### Dữ liệu sử dụng
Đọc trực tiếp `term.<i>`, `sum.<i>` (dãy thường) hoặc `count`, `max_order`, `order`, `delta.<k>.<i>` (với đối tượng `diff`).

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
\SeqAP{ap1}[u1=2, d=3]
\SeqPrintTermsTable{ap1}[from=1, to=12, show-sum=true, orientation=horizontal, fmt=frac]

\SeqDiff{sqDiff}[terms={1, 4, 9, 16, 25}, max-order=3]
\SeqPrintTermsTable{sqDiff}[fmt=frac]
\end{document}
```
> **Kết quả PDF dự kiến:** `ap1` tự tách thành 2 bảng (cột $1..10$ và $11..12$); `sqDiff` in tam giác sai phân 4 hàng và tô đậm hàng $\Delta^2 u_i = 2$.

---

### 2. `\SeqExplainProgression` — Lời giải Tự luận Cấp số & Chỉ số

* **Mục đích:** Xuất lời giải tiếng Việt chuẩn SGK cho 5 loại đối tượng: `\SeqAP`, `\SeqGP`, `\SeqCheck`, `\SeqRepeatDecimal`, `\SeqFindIndex`. *(Cú pháp: Chỉ nhận `{id}[...]`)*

#### Cú pháp chuẩn
```latex
\SeqExplainProgression{csc1}[style=textbook, show-system=true]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| `style` | `textbook` \| `compact` | `textbook` | Phong cách diễn giải đầy đủ hoặc gọn. |
| `show-system` | `true` \| `false` | `true` | Hiển thị bước xác định $(u_1, d/q)$. |

#### Thuộc tính sử dụng
Đọc `u1`, `d`/`q`, `formula`, `sum_formula`, `inserted_terms`, `is_convergent`, `infinite_sum`, `solutions`, `fraction`, `found`, `n`.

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
\SeqAP{csc1}[given={u_3 = 7, u_8 = 22}]
\SeqRepeatDecimal{rd1}[value={0,(36)}]

\SeqExplainProgression{csc1}[style=textbook]
\SeqExplainProgression{rd1}
\end{document}
```
> **Kết quả PDF dự kiến:** Sinh lời giải nêu rõ $u_1 = 1, d = 3$, công thức $u_n, S_n$ cho `csc1` và bước tách phân số $\frac{4}{11}$ cho `rd1`.

---

### 3. `\SeqExplainLimit` — Lời giải Tự luận Giới hạn 6 Dạng

* **Mục đích:** Sinh lời giải tự luận tiếng Việt khớp đúng với dạng giới hạn đã nhận diện (`rational`, `radical-conjugate`, `exponential`, `telescoping-sum`, `squeeze`, `recurrence-weierstrass`) kèm đơn điệu và mốc $N_0(\varepsilon)$. *(Cú pháp: Chỉ nhận `{id}[...]`)*

#### Cú pháp chuẩn
```latex
\SeqExplainLimit{limA}[style=textbook, show-monotone=true, show-epsilon=auto]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| `style` | `textbook` \| `compact` | `textbook` | Kiểu trình bày lời giải. |
| `show-monotone` | `true` \| `false` | `true` | Kèm nhận xét tính đơn điệu của dãy (nếu có). |
| `show-epsilon` | `auto` \| `true` \| `false` | `auto` | Hiển thị kết quả giải $|u_n - L| < \varepsilon$ và mốc `first_n_in_band`. |

#### Thuộc tính sử dụng
Đọc `limit_form`, `limit_status`, `limit`, `monotonicity`, `epsilon`, `n0`, `first_n_in_band`.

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
\SeqFormula{dayA}[var=n, expr={(3*n - 2)/(n + 1)}]
\SeqLimit{dayA}[epsilon=0.4, into=limA]
\SeqExplainLimit{limA}[style=textbook]
\end{document}
```
> **Kết quả PDF dự kiến:** Lời giải nêu phương pháp chia lũy thừa bậc cao nhất của $n$, kết luận $\lim u_n = 3$ và mốc $n \ge 12$ ($N_0 = 11$).

---

### 4. `\SeqPrintInduction` — Khung Chứng minh Quy nạp 3 Bước (CĐ 10.1)

* **Mục đích:** Xuất bài chứng minh quy nạp hoàn chỉnh theo 3 bước chuẩn Chuyên đề 10.1 từ đối tượng `\SeqInduction`. *(Cú pháp: Chỉ nhận `{id}[...]`)*

#### Cú pháp chuẩn
```latex
\SeqPrintInduction{indSq}[style=textbook]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| `style` | `textbook` \| `compact` | `textbook` | Kiểu trình bày 3 bước (Cơ sở $\to$ Giả thiết $\to$ Quy nạp & Kết luận). |

#### Thuộc tính sử dụng
Đọc `type`, `base`, `base_ok`, `step_verified`, `base_lhs`, `base_rhs`.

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
\SeqInduction{indSq}[type=sum, var=k, lhs={k^2}, rhs={n*(n+1)*(2*n+1)/6}, base=1]
\SeqPrintInduction{indSq}[style=textbook]
\end{document}
```
> **Kết quả PDF dự kiến:** Khung 3 bước với Bước 1 kiểm tra $\text{VT} = 1$, $\text{VP} = 1$ (`true`), Bước 2 giả thiết $n=k$, Bước 3 xác minh `true` và kết luận.

---

## Phần B — Lịch Trả nợ & Phân tích Tài chính Chuyên đề 12.3

### 5. `\FinPrintSchedule` — Bảng Lịch Trả nợ 6 Cột

* **Mục đích:** In bảng lịch trả nợ chuẩn tài chính (Kỳ, Dư đầu kỳ, Tiền lãi, Trả gốc, Tổng trả, Dư cuối kỳ), hỗ trợ rút gọn cho khoản vay dài hạn $36$–$360$ tháng và ngắt trang tự động. *(Cú pháp: Chỉ nhận `{id}[...]`)*

#### Cú pháp chuẩn
```latex
\FinPrintSchedule{vayDeu}[show-totals=true]
\FinPrintSchedule{vay360}[rows={head-tail:4,2}, unit-scale=1e6, page-breaks=true]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| `rows` | `all` \| `{head-tail:h,t}` | `all` | In toàn bộ hoặc rút gọn $h$ dòng đầu + `\vdots` + $t$ dòng cuối (**bắt buộc bọc `{...}`**). |
| `show-totals` | `true` \| `false` | `true` | Thêm dòng tổng hợp lãi, gốc và tổng tiền đã trả ở cuối bảng. |
| `unit-scale` | Số thực dương (vd. `1e6`) | `1` | Quy đổi đơn vị hiển thị (vd. sang triệu đồng). |
| `page-breaks` | `true` \| `false` | `false` | Dùng `longtable` để tự động ngắt trang khi bảng dài. |

#### Thuộc tính sử dụng
Đọc `periods`, `principal`, `total_interest`, `total_paid` và các ô `row.<k>.begin/interest/principal/payment/end`.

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
\FinLoan{vay12}[principal=120000000, rate=0.75\%, rate-unit=monthly, months=12, method=equal-payment]
\FinPrintSchedule{vay12}[rows={head-tail:4,2}, show-totals=true, unit-scale=1e6]
\end{document}
```
> **Kết quả PDF dự kiến:** Bảng 6 cột in kỳ $1..4$, dòng `\vdots`, kỳ $11..12$ (đơn vị triệu đồng) kèm dòng Tổng có dư cuối bằng `0`.

> [!WARNING]
> Khi dùng chế độ rút gọn, **luôn bọc `rows={head-tail:4,2}` trong cặp ngoặc nhọn `{...}`** vì bên trong chứa dấu phẩy `,`.

---

### 6. `\FinExplainPlan` — Lời giải Tự luận Tài chính & So sánh

* **Mục đích:** Xuất đoạn văn bản phân tích chi tiết cho bất kỳ đối tượng nào thuộc nhóm `\Fin*` (lãi đơn, lãi kép + lạm phát, gửi góp, vay trả góp, quỹ rút tiền, hoặc so sánh 2 phương án). *(Cú pháp: Chỉ nhận `{id}[...]`)*

#### Cú pháp chuẩn
```latex
\FinExplainPlan{tk1}[style=textbook, show-formula=true, show-inflation=auto]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| `style` | `textbook` \| `compact` | `textbook` | Kiểu trình bày phân tích. |
| `show-formula` | `true` \| `false` | `true` | Kèm công thức áp dụng. |
| `show-inflation` | `auto` \| `true` \| `false` | `auto` | Hiển thị sức mua thực sau lạm phát với `fin-compound`. |

#### Thuộc tính sử dụng
Đọc `final_amount`, `total_interest`, `real_value`, `periods`, `principal`, `total_paid`, `better_plan`, `interest_diff`.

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
\FinCompound{tk1}[principal=100000000, rate=6\%, years=5, inflation=3\%]
\FinExplainPlan{tk1}
\end{document}
```
> **Kết quả PDF dự kiến:** Đoạn phân tích nêu rõ $A = P(1+r/m)^{mt}$, số tiền cuối kỳ `133.822.558`, tổng lãi `33.822.558` và sức mua thực `115.436.514`.

---

## Phần C — Bộ Động cơ Khảo thí THPT 2025+

### 7. `\SeqBuildTrueFalse` — Sinh Bộ 4 Ý Đúng/Sai Phân hóa 4 Mức độ

* **Mục đích:** Từ một đối tượng dãy số hoặc tài chính đã khai báo, sinh tất định bộ 4 mệnh đề Đúng/Sai theo đúng 4 mức độ `NB` $\to$ `TH` $\to$ `VD` $\to$ `VDC` dựa trên `seed`. *(Cú pháp: Chỉ nhận `{src-id}[...]`)*

#### Cú pháp chuẩn
```latex
\SeqBuildTrueFalse{vayDeu}[seed=2026, into=tfFin]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| `seed` | Số nguyên | `0` | Hạt giống chọn biến thể tất định (cùng `seed` cho ra cùng một đề). |
| **`into`** | Tên định danh đích | *(bắt buộc)* | ID lưu bộ 4 câu hỏi Đúng/Sai mới tạo. |

#### Thuộc tính hay dùng nhất
* `into.item_count`: Luôn bằng `4`.
* `into.item.<i>.level`, `into.item.<i>.template`, `into.item.<i>.answer`, `into.item.<i>.explanation` ($i = 1..4$).

#### Ví dụ Tự chạy (MWE)
*(Xem ví dụ tổng hợp cùng `\SeqPrintTrueFalseItems` ở mục 8 ngay bên dưới.)*

---

### 8. `\SeqPrintTrueFalseItems` — In Câu hỏi Đúng/Sai (Đề thi / Đáp án / Lời giải)

* **Mục đích:** In 4 mệnh đề `a)`, `b)`, `c)`, `d)` dưới dạng 1 cột hoặc 2 cột theo 3 chế độ phát hành: `student` (đề thi học sinh), `key` (bảng đáp án), `solution` (lời giải chi tiết). *(Cú pháp: Chỉ nhận `{tf-id}[...]`)*

#### Cú pháp chuẩn
```latex
\SeqPrintTrueFalseItems{tfFin}[mode=student, layout=2col]
\SeqPrintTrueFalseItems{tfFin}[mode=solution, layout=1col, show-levels=true]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| `mode` | `student` \| `key` \| `solution` | `student` | `student` chỉ in đề; `key` thêm `[Đúng]`/`[Sai]`; `solution` thêm giải thích. |
| `layout` | `1col` \| `2col` | `1col` | Xếp dọc 1 cột hoặc chia 2 cột song song (`0.47\textwidth`). |
| `show-levels` | `true` \| `false` | `false` | Hiện nhãn `[NB]`, `[TH]`, `[VD]`, `[VDC]` (chỉ có tác dụng ở `key`/`solution`). |

#### Thuộc tính sử dụng
Đọc `item.<i>.level`, `item.<i>.template`, `item.<i>.answer`, `item.<i>.explanation` ($i=1..4$).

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
\SeqBuildTrueFalse{vayDeu}[seed=2026, into=tfFin]

\subsection*{Đề học sinh (2 cột)}
\SeqPrintTrueFalseItems{tfFin}[mode=student, layout=2col, show-levels=true]

\subsection*{Đáp án \& Lời giải}
\SeqPrintTrueFalseItems{tfFin}[mode=solution, layout=1col, show-levels=true]
\end{document}
```
> **Kết quả PDF dự kiến:** Phần "Đề học sinh" **ẩn tuyệt đối** đáp án, giải thích và nhãn mức độ (ngay cả khi cố tình truyền `show-levels=true`); phần "Đáp án & Lời giải" hiển thị đầy đủ `[NB]`..`[VDC]`, `[Đúng]`/`[Sai]` và giải thích.

> [!TIP]
> Nhờ cơ chế bảo vệ của `mode=student`, giáo viên có thể giữ nguyên tùy chọn `show-levels=true` và chỉ cần đổi `mode=student` $\leftrightarrow$ `mode=solution` khi xuất đề gốc và hướng dẫn chấm!

---

### 9. `\SeqFormatShortAnswer` — Chuẩn hóa Đáp án Phần III (Tối đa 4 Ô Ký tự)

* **Mục đích:** Quy đổi đơn vị, làm tròn Half-Away-From-Zero, chuẩn hóa `-0` $\to$ `0` và kiểm tra nghiêm ngặt độ dài tối đa 4 ký tự cho phiếu trả lời trắc nghiệm THPT 2025+. *(Cú pháp: Chỉ nhận `{id.prop}[...]`)*

#### Cú pháp chuẩn
```latex
\SeqFormatShortAnswer{tk1.final_amount}[unit-scale=1e6, decimals=0]
\SeqFormatShortAnswer{sav1.periods}[into=\dapAnB]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| `unit-scale` | `1` \| `1e6` \| `1e9` | `1` | Chia giá trị cho $10^6$ (triệu) hoặc $10^9$ (tỷ) trước khi làm tròn. |
| `decimals` | `auto` \| `0`..`3` | `auto` | Số chữ số thập phân sau khi làm tròn. |
| `decimal-mark` | `comma` \| `dot` | `comma` | Dấu thập phân `,` (chuẩn THPT VN) hoặc `.`. |
| `into` | Tên macro `\macro` | *(in trực tiếp)* | Lưu kết quả vào `\macro` thay vì in ngay ra văn bản. |

#### Quy tắc an toàn
Nếu chuỗi sau định dạng dài hơn $4$ ký tự (kể cả dấu `-` và dấu `,`), lệnh phát lỗi `short-answer-overflow` và **giữ nguyên giá trị cũ** của `\macro` (nếu có `into=\macro`).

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
\FinCompound{tk1}[principal=100000000, rate=6\%, years=5]
\FinSavings{sav1}[deposit=5000000, rate=0.5\%, rate-unit=monthly, target=100000000, timing=begin]

Đáp án Phần III — Tiền cuối kỳ (triệu đồng):
\fbox{\textbf{\SeqFormatShortAnswer{tk1.final_amount}[unit-scale=1e6, decimals=0]}} ;
Số tháng tối thiểu:
\fbox{\textbf{\SeqFormatShortAnswer{sav1.periods}}}.
\end{document}
```
> **Kết quả PDF dự kiến:** Hiển thị `134` (làm tròn từ `133,822558` triệu) và `20`.

> [!WARNING]
> Nếu truyền số `133822558` mà quên đặt `unit-scale=1e6`, chuỗi `133822558` có 9 ký tự nên sẽ bị chặn bằng lỗi `short-answer-overflow` thay vì in tràn ra ngoài 4 ô phiếu tô!
