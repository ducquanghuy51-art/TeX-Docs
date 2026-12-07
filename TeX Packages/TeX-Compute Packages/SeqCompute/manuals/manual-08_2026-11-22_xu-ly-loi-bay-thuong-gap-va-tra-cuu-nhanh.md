# Tập 8: Xử lý Lỗi, Bẫy Thường gặp & Tra cứu Nhanh

[← Tập 7: Đồ họa TikZ Tài chính](manual-07_2026-11-22_do-hoa-tikz-tai-chinh-va-tich-hop-nang-cao.md) · [Mục lục Tổng](README.md)

---

## 1. Từ điển 20 Mã lỗi Cho Người dùng

Mỗi thông báo lỗi của `fastseq` đều dừng biên dịch ngay tại nguyên nhân gốc và **không** lưu dữ liệu rác vào bộ nhớ (*Fail-Before-Commit*).

### Nhóm A — Định danh (`ID`) & Khóa Tùy chọn

| # | Mã lỗi & Thông báo gốc | Nguyên nhân | Đoạn mã Sai $\to$ Sửa Đúng |
|---:|---|---|---|
| 1 | `conflicting-id`: *Conflicting object ID between braced argument and id=...* | Truyền cả `{id1}` lẫn `id=id2` khác tên. | **Sai:** `\SeqAP{a}[id=b, u1=1, d=2]`<br>**Đúng:** `\SeqAP{a}[u1=1, d=2]` |
| 2 | `missing-id`: *Missing required object ID* | Thiếu cả `{id}` và `id=...`. | **Sai:** `\SeqAP[u1=1, d=2]`<br>**Đúng:** `\SeqAP{a}[u1=1, d=2]` |
| 3 | `invalid-id`: *Invalid or reserved object ID* | ID rỗng, có khoảng trắng/ký tự lạ hoặc trùng `na`, `all`. | **Sai:** `\SeqAP{day 1}[u1=1, d=2]`<br>**Đúng:** `\SeqAP{day_1}[u1=1, d=2]` |
| 4 | `duplicate-id`: *Object ID already exists* | Khai báo trùng ID đã tồn tại (đối tượng là bất biến). | **Sai:** Gọi `\SeqAP{a}[...]` hai lần.<br>**Đúng:** Đổi sang ID mới `a2`. |
| 5 | `unknown-id`: *Unknown object ID* | Tham chiếu đến ID chưa khai báo. | **Sai:** `\SeqLimit{chuaCo}`<br>**Đúng:** Khai báo `\SeqFormula{chuaCo}[...]` trước. |
| 6 | `wrong-object-kind`: *Object has incompatible kind* | Truyền sai loại đối tượng (vd. đưa CSC vào lệnh vẽ CSN hình học). | **Sai:** `\SeqTikzGeometric{csc1}`<br>**Đúng:** `\SeqTikzGeometric{csn1}` |
| 7 | `unknown-key`: *Unknown key '...'* | Sai tên khóa hoặc quên bọc `{...}` quanh giá trị có dấu `,`. | **Sai:** `\SeqRepeatDecimal{r}[value=0,(36)]`<br>**Đúng:** `\SeqRepeatDecimal{r}[value={0,(36)}]` |
| 8 | `missing-required-key`: *Missing required key '...'* | Thiếu khóa bắt buộc như `into` hoặc `principal/rate/years`. | **Sai:** `\SeqGet{a.u1}`<br>**Đúng:** `\SeqGet{a.u1}[into=\x]` |
| 9 | `incompatible-option`: *Incompatible option combination* | Kết hợp hai chế độ loại trừ nhau. | **Sai:** Truyền đồng thời `of=` và `expr=` mâu thuẫn.<br>**Đúng:** Chọn 1 phương thức khởi tạo. |

### Nhóm B — Số học & Cấu trúc Dãy số

| # | Mã lỗi & Thông báo gốc | Nguyên nhân | Đoạn mã Sai $\to$ Sửa Đúng |
|---:|---|---|---|
| 10 | `invalid-number-format`: *Invalid number or expression format* | Chuỗi số/biểu thức sai cú pháp hoặc quên thoát `\%`. | **Sai:** `\FinCompound{f}[..., rate=6%, ...]`<br>**Đúng:** `\FinCompound{f}[..., rate=6\%, ...]` |
| 11 | `division-by-zero`: *Division by zero* | Chia cho `0` hoặc truy hồi phân tuyến tính gặp mẫu $0$. | **Sai:** `u_{n+1} = 1/(u_n - 2)` với $u_1=2$.<br>**Đúng:** Kiểm tra điều kiện $u_1$ khác điểm kỳ dị. |
| 12 | `unsolvable-system`: *System is unsolvable or degenerate* | Hệ `given` vô nghiệm hoặc mức trả nợ $X \le P \cdot r$. | **Sai:** `given={u_3=7, u_3=8}`<br>**Đúng:** `given={u_3=7, u_8=22}` |
| 13 | `ambiguous-gp-sign`: *Ambiguous geometric progression ratio sign* | CSN mũ chẵn ra $q = \pm c$ nhưng chưa chọn dấu. | **Sai:** `\SeqGP{g}[given={u_2=4, u_4=16}]`<br>**Đúng:** `\SeqGP{g}[given={u_2=4, u_4=16}, sign=positive]` |
| 14 | `non-convergent-gp`: *Geometric progression does not converge* | Dùng CSN có $|q| \ge 1$ cho mô hình lùi vô hạn. | **Sai:** `\SeqGP{g}[u1=10, q=2]` rồi vẽ bóng nảy.<br>**Đúng:** Đảm bảo $0 < q < 1$. |
| 15 | `invalid-recurrence-init`: *Invalid recurrence initial conditions* | Số phần tử trong `init={...}` không đủ cho bậc truy hồi. | **Sai:** Bậc 2 truyền `init={1}`.<br>**Đúng:** Bậc 2 truyền `init={1, 1}`. |

### Nhóm C — Tài chính, Khảo thí & Đồ họa

| # | Mã lỗi & Thông báo gốc | Nguyên nhân | Đoạn mã Sai $\to$ Sửa Đúng |
|---:|---|---|---|
| 16 | `negative-finance-param`: *Negative or invalid financial parameter* | Vốn, lãi suất hoặc số kỳ không hợp lệ. | **Sai:** Truyền `months=-5`.<br>**Đúng:** Truyền số kỳ dương `months=5`. |
| 17 | `insufficient-tf-candidates`: *Insufficient true/false candidates* | Đối tượng nguồn không hợp lệ khi tạo câu Đúng/Sai. | **Sai:** Gọi `\SeqBuildTrueFalse` trên ID lỗi.<br>**Đúng:** Kiểm tra đối tượng nguồn đã tạo thành công. |
| 18 | `short-answer-overflow`: *Short answer value exceeds 4 characters* | Kết quả `\SeqFormatShortAnswer` dài hơn 4 ký tự. | **Sai:** `\SeqFormatShortAnswer{tk1.final_amount}` (`133822558`).<br>**Đúng:** Thêm `[unit-scale=1e6, decimals=0]` (`134`). |
| 19 | `protected-macro-target`: *Cannot overwrite protected macro* | `\SeqGet` cố ghi đè một trong 15 macro hệ thống. | **Sai:** `\SeqGet{a.u1}[into=\begin]`<br>**Đúng:** `\SeqGet{a.u1}[into=\giaTri]` |
| 20 | `tikz-invalid-context`: *Invalid TikZ drawing context* | Đặt lệnh vẽ ở ngữ cảnh không hợp lệ. | **Sai:** Gọi lệnh vẽ trong preamble.<br>**Đúng:** Đặt sau `\begin{document}`. |

---

## 2. Checklist 10 Bẫy Phổ biến & Mẹo Thực hành Chuẩn

1. **Thoát dấu phần trăm `\%`:** Luôn viết `rate=6\%` hoặc `rate=0.06`; tuyệt đối tránh `rate=6%`.
2. **Bọc `{...}` cho giá trị có dấu `,`:** Áp dụng cho `value={0,(36)}`, `value={-2,1(45)}`, `rows={head-tail:4,2}`, `given={u_3=7, u_8=22}`, `range={0, 7}`.
3. **Phân biệt `\SeqVal` vs `\SeqPrint`/`\SeqGet`:** `\SeqVal{id.prop}` không nhận `[...]` và không kích hoạt tính lười (*Lazy Cache*). Với `term.<n>`, `limit`, `formula` chưa từng truy vấn, hãy gọi `\SeqPrint` hoặc `\SeqGet` trước.
4. **Biên dịch tiếng Việt đa Engine:** Trên `pdfLaTeX` dùng `\usepackage[T5]{fontenc}`; trên `XeLaTeX`/`LuaLaTeX` dùng `\usepackage{fontspec}` (khuyên dùng `iftex` để tự động chuyển).
5. **Chế độ `head-tail` cho lịch trả nợ dài:** Luôn dùng `rows={head-tail:4,2}` kết hợp `page-breaks=true` khi vay 36–360 tháng.
6. **15 macro bảo vệ của `\SeqGet`:** Không truyền vào `into=` các tên: `\def`, `\edef`, `\gdef`, `\xdef`, `\let`, `\box`, `\begin`, `\end`, `\document`, `\section`, `\SeqVal`, `\SeqPrint`, `\SeqGet`, `\SeqAP`, `\SeqFormatShortAnswer`.
7. **Kiểm tra hội tụ trước khi vẽ hình học CSN:** Đảm bảo `is_convergent = true` ($|q| < 1$) khi dùng `\SeqTikzGeometric`.
8. **Điều kiện giải ngược `\FinLoan`:** Khoản trả `payment` bắt buộc lớn hơn tiền lãi tháng đầu $P \cdot r$.
9. **Khảo thí Phần III THPT 2025+:** Luôn kiểm tra `unit-scale=1e6`/`1e9` và `decimals=0..3` để kết quả $\le 4$ ký tự; lệnh tự giữ nguyên macro cũ nếu xảy ra `short-answer-overflow`.
10. **Smart Context & `ExportCoords`:** Đặt `\SeqTikzPlot` và `\SeqTikzExportCoords` trong cùng `\begin{tikzpicture}...\end{tikzpicture}` với cùng `count`, `width`, `height`.

---

## 3. Sổ tay Thuộc tính Nhanh Cho 19 Loại Đối tượng (`kind`)

Mọi đối tượng đều có `kind` và `schema_version` (`3`). Dưới đây là các thuộc tính thiết thực nhất dùng với `\SeqVal`, `\SeqPrint`, `\SeqGet`:

| `kind` | Các thuộc tính `<id>.<prop>` hay dùng nhất |
|---|---|
| `ap` | `u1`, `d`, `term.<n>`, `sum.<n>`, `formula`, `sum_formula`, `inserted_terms`, `monotonicity` |
| `gp` | `u1`, `q`, `term.<n>`, `sum.<n>`, `formula`, `sum_formula`, `inserted_terms`, `is_convergent`, `infinite_sum`, `bouncing_distance` |
| `seq-check` | `is_ap`, `is_gp`, `detected_type`, `step`, `first_fail_index`, `solutions`, `solution_count` |
| `repeat-decimal` | `raw`, `u1`, `q`, `fraction`, `numerator`, `denominator` |
| `find-index` | `found`, `n`, `term_at_n`, `sum_at_n` |
| `sum` | `value`, `from`, `to`, `closed_form`, `sum_type` |
| `formula` | `term.<n>`, `sum.<n>`, `monotonicity`, `boundedness`, `lower_bound`, `upper_bound`, `limit`, `limit_status` |
| `recurrence` | `order`, `term.<n>`, `sum.<n>`, `char_roots`, `fixed_point`, `closed_form`, `monotonicity`, `limit` |
| `diff` | `count`, `max_order`, `order`, `is_polynomial`, `poly_degree`, `formula`, `delta.<k>.<i>` |
| `transform` | `op`, `term.<n>`, `sum.<n>`, `monotonicity`, `boundedness`, `limit`, `limit_status` |
| `limit` | `limit`, `limit_status`, `limit_form`, `epsilon`, `n0`, `first_n_in_band` |
| `induction` | `type`, `base`, `base_ok`, `step_verified`, `base_lhs`, `base_rhs` |
| `fin-simple` | `principal`, `rate`, `effective_rate`, `periods`, `final_amount`, `total_interest`, `solved_var`, `solved_value` |
| `fin-compound` | `principal`, `rate`, `effective_rate`, `periods`, `final_amount`, `total_interest`, `real_value`, `solved_var`, `solved_value` |
| `fin-savings` | `principal`, `deposit`, `rate`, `periods`, `final_amount`, `total_paid`, `total_interest`, `real_value`, `solved_var`, `solved_value` |
| `fin-loan` | `principal`, `rate`, `periods`, `payment`, `first_payment`, `last_payment`, `total_paid`, `total_interest`, `row.<k>.begin/interest/principal/payment/end` |
| `fin-annuity` | `principal`, `withdraw`, `rate`, `periods`, `max_periods`, `final_amount`, `total_paid`, `total_interest` |
| `fin-compare` | `first_id`, `second_id`, `first_label`, `second_label`, `interest_diff`, `final_diff`, `better_plan`, `summary_tex` |
| `true-false` | `source_id`, `seed`, `item_count`, `item.<i>.level`, `item.<i>.template`, `item.<i>.answer`, `item.<i>.explanation` |

---

## 4. Bốn Kịch bản Thực chiến Tổng hợp (End-to-End Recipes)

### Kịch bản A — Toán 11: Cấp số, Tham số $m$, Số tuần hoàn & Tổng sai phân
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
\section*{Kịch bản A: Cấp số cộng \& Tổng sai phân}
\SeqAP{csc1}[given={u_3 = 7, u_8 = 22}]
\SeqAP{xen5}[insert=5, between={2, 20}]
\SeqExplainProgression{csc1}[style=textbook]
Năm số xen vào: $\SeqPrint{xen5.inserted_terms}[fmt=list]$.

\SeqCheck{timM}[type=ap, param=m, terms={m - 1, 2*m + 1, m^2 + 3}]
\SeqExplainProgression{timM}[style=compact]

\SeqRepeatDecimal{rd36}[value={0,(36)}]
\SeqSum{tele}[var=k, expr={1/(k*(k+1))}, from=1, to=99, closed-form=true]
Ta có $0,(36) = \SeqPrint{rd36.fraction}[fmt=frac]$ và
$\sum_{k=1}^{99} \frac{1}{k(k+1)} = \SeqPrint{tele.value}[fmt=frac]$
($S_n = \SeqPrint{tele.closed_form}$).
\end{document}
```

### Kịch bản B — Toán 11 & CĐ 10.1: Giới hạn, Dải $\varepsilon$, Cobweb, Sai phân & Quy nạp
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
\section*{Kịch bản B: Giới hạn, Cobweb, Sai phân \& Quy nạp}
\SeqFormula{dayA}[var=n, expr={(3*n - 2)/(n + 1)}]
\SeqLimit{dayA}[epsilon=0.4, into=limA]
\SeqLimit[expr={sqrt(n^2 + 4*n) - n}, var=n, into=limCan]

\SeqTikzPlot{dayA}[theme=modern-color, count=14, limit=limA, show-epsilon-band=true]
\SeqExplainLimit{limA}[style=textbook]
Giới hạn căn thức: $\lim (\sqrt{n^2+4n}-n) = \SeqPrint{limCan.limit}$.

\SeqRecurrence{rec1}[init={2}, expr={(1/2)*u_n + 3}]
\SeqTikzCobweb{rec1}[theme=sgk-vietnam, steps=5, range={0, 7}]

\SeqDiff{sqDiff}[terms={1, 4, 9, 16, 25}, max-order=3]
\SeqPrintTermsTable{sqDiff}

\SeqInduction{indSq}[type=sum, var=k, lhs={k^2}, rhs={n*(n+1)*(2*n+1)/6}, base=1]
\SeqPrintInduction{indSq}[style=textbook]
\end{document}
```

### Kịch bản C — Chuyên đề 12.3 & Khảo thí THPT 2025+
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
\section*{Kịch bản C: Vay trả góp 120 triệu \& Đề thi THPT 2025+}
\FinLoan{vayDeu}[principal=120000000, rate=0.75\%, rate-unit=monthly, months=6, method=equal-payment]
\FinLoan{vayGoc}[principal=120000000, rate=0.75\%, rate-unit=monthly, months=6, method=equal-principal]
\FinCompare{ssVay}[first=vayDeu, second=vayGoc, labels={Trả đều EMI, Gốc đều}]

\FinPrintSchedule{vayDeu}[show-totals=true]
\FinTikzBreakdown{vayDeu}[theme=exam-bw, unit-scale=1e6, show-balance-line=true]
\FinTikzCompare{ssVay}[theme=modern-color, metric=payment]

\FinCompound{tk1}[principal=100000000, rate=6\%, years=5, inflation=3\%]
\FinSavings{sav1}[deposit=5000000, rate=0.5\%, rate-unit=monthly, target=100000000, timing=begin]

\SeqBuildTrueFalse{vayDeu}[seed=2026, into=tfFin]
\SeqPrintTrueFalseItems{tfFin}[mode=student, layout=2col]
\SeqPrintTrueFalseItems{tfFin}[mode=solution, show-levels=true]

Đáp án Phần III — Tiền cuối kỳ (triệu đồng):
\fbox{\textbf{\SeqFormatShortAnswer{tk1.final_amount}[unit-scale=1e6, decimals=0]}} ;
Số tháng tối thiểu:
\fbox{\textbf{\SeqFormatShortAnswer{sav1.periods}}}.
\end{document}
```

### Kịch bản D — Bài giảng Trình chiếu & Hình học Quả bóng nảy (`sketch=true`)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{fastseq}

\SeqTikzDefineStyle{phongCachTay}[preset=modern-color, bg=fgBgLight, sketch=true]

\begin{document}
\section*{Kịch bản D: Trình chiếu \& Quả bóng nảy}
\SeqFormula{dayA}[var=n, expr={(3*n - 2)/(n + 1)}]
\SeqLimit{dayA}[epsilon=0.4, into=limA]
\SeqTikzPlot{dayA}[theme=phongCachTay, count=10, limit=limA, show-epsilon-band=true, step=beamer]

\SeqGP{Bong}[u1=10, q=3/5]
\SeqTikzGeometric{Bong}[mode=bouncing-ball, steps=5, width=8.5cm, theme=phongCachTay]
Tổng quãng đường quả bóng đi được: $\SeqPrint{Bong.bouncing_distance}\text{ m}$.
\end{document}
```
