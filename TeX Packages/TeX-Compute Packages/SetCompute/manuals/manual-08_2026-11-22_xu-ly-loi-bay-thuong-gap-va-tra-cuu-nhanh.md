# Tập 8 — Xử lý Lỗi, Bẫy Thường gặp & Tra cứu Nhanh (`fastset v3.0.0`)

**Mục tiêu:** Sổ tay tra cứu tức thì toàn bộ **20 mã lỗi `l3msg`**, **8 bẫy thực tế phổ biến**, **16 loại Payload (`kind`)**, và **4 kịch bản thực chiến tổng hợp (End-to-End Recipes)** cho gói `fastset v3.0.0`.

---

## Mục lục Tập 8
1. [Từ điển 20 Mã lỗi `l3msg` Cho Người dùng](#1-tu-dien-loi)
2. [Checklist 8 Bẫy Phổ biến & Mẹo Thực hành Chuẩn](#2-bay-thuong-gap)
3. [Sổ tay Thuộc tính Nhanh Cho 16 Loại Payload (`kind`)](#3-so-tay-payload)
4. [4 Kịch bản Thực chiến Tổng hợp (End-to-End Recipes)](#4-kich-ban-tong-hop)

---

<a id="1-tu-dien-loi"></a>
## 1. Từ điển 20 Mã lỗi `l3msg` Cho Người dùng

### Nhóm 1 — Định danh & Khóa (`ID` & `Keys`)

| Mã lỗi | Thông báo gốc | Nguyên nhân | Sai $\to$ Sửa Đúng |
| :--- | :--- | :--- | :--- |
| `conflicting-id` | `Conflicting object ID between braced argument and 'id=' key: '#1'.` | Truyền cả `{A}` lẫn `id = B` khác nhau | `\SetReal{A}[id=B,...]` $\to$ `\SetReal{A}[expr=...]` |
| `missing-id` | `Missing required object ID for command '#1'.` | Quên truyền `{id}` và `id=...` | `\SetReal[expr={...}]` $\to$ `\SetReal{A}[expr={...}]` |
| `invalid-id` | `Invalid object ID '#1' (must match [A-Za-z][A-Za-z0-9_-]* and not be reserved).` | ID bắt đầu bằng số/ký tự lạ hoặc trùng `R, Z, N, Q, empty` | `\SetReal{R}[...]` $\to$ `\SetReal{TapR}[...]` |
| `duplicate-id` | `Object ID '#1' already exists; objects are immutable.` | Khai báo đè lên `id` đã tồn tại | `\SetEval{A}[...]` (nếu `A` đã có) $\to$ `\SetEval{A_new}[...]` |
| `unknown-id` | `Unknown object ID '#1'.` | Tham chiếu `id` chưa khai báo hoặc sai chính tả | `\SetPrint{Z9}` $\to$ Khai báo `\SetReal{Z9}` trước |
| `wrong-object-kind` | `Object '#1' has incompatible kind '#2'.` | Truyền sai loại đối tượng (VD: `finite-set` vào lệnh cần `venn`) | Kiểm tra đúng loại đối tượng trước khi truyền |
| `unknown-key` | `Unknown key '#1' in fastSet command.` | Gõ sai tên khóa `l3keys` | `sub = A` $\to$ `lower = A` (trong `\SetBetween`) |
| `missing-required-key` | `Missing required key '#1'.` | Thiếu khóa bắt buộc (`expr`, `p`/`q`, `pred`, `val`, `vars`...) | `\SetReal{A}[]` $\to$ `\SetReal{A}[expr={[1;2]}]` |
| `incompatible-option` | `Incompatible option '#1'.` | Tùy chọn mâu thuẫn với dữ liệu (VD: `op=converse` khi gốc không là `=>`) | `\LogicTransform{T}[expr={p/\q}, op=converse]` $\to$ dùng `=>` hoặc `op=demorgan` |

### Nhóm 2 — Khoảng, Bất phương trình & Số học

| Mã lỗi | Thông báo gốc | Nguyên nhân | Sai $\to$ Sửa Đúng |
| :--- | :--- | :--- | :--- |
| `invalid-interval-syntax` | `Invalid interval syntax: '#1'.` | Sai dấu ngoặc, thiếu `;` hoặc đầu mút không hợp lệ | `[1, 3]` $\to$ `[1; 3]` |
| `invalid-ineq-syntax` | `Invalid inequality syntax: '#1'.` | Thiếu toán tử so sánh, bậc $> 2$ hoặc lỗi cú pháp BPT | `x^3 - 1 > 0` $\to$ dùng đa thức bậc $\le 2$ hoặc phân thức |
| `division-by-zero` | `Division by zero encountered in '#1'.` | Mẫu số bằng `0` trong phân số hoặc phân thức | `1/0` $\to$ kiểm tra lại mẫu số khác `0` |
| `mixed-set-types` | `Cannot mix incompatible set types in '#1'.` | Trộn `real-set` với `finite-set` trong phép toán không hợp lệ | Tách biểu thức hoặc dùng `\cap Z` đúng quy tắc |
| `unbounded-finite-operation` | `Unbounded set cannot be enumerated as finite in '#1'.` | Giao tập thực vô hạn với `Z`/`N`, hoặc `int-count` với `domain-m = R` | `(-\infty; 3] \cap Z` $\to$ `[-10; 3] \cap Z`; thêm `domain-m={[0;5]}` |

### Nhóm 3 — Hữu hạn, Ven & Logic

| Mã lỗi | Thông báo gốc | Nguyên nhân | Sai $\to$ Sửa Đúng |
| :--- | :--- | :--- | :--- |
| `inconsistent-venn-counts` | `Inconsistent Venn counts (negative or non-integer region) in '#1'.` | Số liệu Ven trong `mode=exact` sinh miền nguyên tử âm | `U:20, T:15, L:12, T&L:2` ($25 > 20$) $\to$ sửa `T&L:8` |
| `invalid-logic-syntax` | `Invalid logic expression syntax: '#1'.` | Thiếu toán hạng, sai ngoặc hoặc toán tử logic không hợp lệ | `p \land` $\to$ `p \land q` |
| `too-many-logic-vars` | `Too many logic variables (max 4) in '#1'.` | Số biến trong biểu thức logic vượt quá $4$ (hoặc $< 2$ với Karnaugh) | `a \land b \land c \land d \land e` $\to$ tối đa $4$ biến |

### Nhóm 4 — Khảo thí & Bảo vệ Macro

| Mã lỗi | Thông báo gốc | Nguyên nhân | Sai $\to$ Sửa Đúng |
| :--- | :--- | :--- | :--- |
| `insufficient-tf-candidates` | `Insufficient true/false candidates for '#1'.` | Chủ đề hoặc mức độ không đủ ứng viên Đúng/Sai | Chọn `topic = real | finite | logic | mixed` |
| `short-answer-overflow` | `Short answer '#1' exceeds 4 characters.` | Chuỗi kết quả `\SetFormatShortAnswer` dài hơn $4$ ký tự | `-12.34` (`decimals=2` $\to$ `-12,34`) $\to$ giảm `decimals=1` (`-12,3`) |
| `protected-macro-target` | `Target macro '#1' is protected and cannot be overwritten.` | `\SetGet` nhắm tới macro hệ thống được bảo vệ (VD: `\section`) | `into = \section` $\to$ `into = \myResult` |

---

<a id="2-bay-thuong-gap"></a>
## 2. Checklist 8 Bẫy Phổ biến & Mẹo Thực hành Chuẩn

1. **Bẫy Math Mode cho `\SetPrint`:** Kết quả `tex` của tập hợp chứa `\infty`, `\cup`, `\varnothing`, `\overline{...}`. Luôn bọc `$\SetPrint{A}$` trong cặp `$ ... $` khi đặt giữa đoạn văn bản.
2. **Bẫy khoảng trắng trong `\ExplSyntaxOn`:** Nếu gọi `\SetFromIneq` hoặc `\LogicExpr` bên trong `\ExplSyntaxOn`, khoảng trắng quanh `and`/`or` bị bỏ qua. Trong văn bản thông thường (`\ExplSyntaxOff`) gõ bình thường; nếu viết trong `\ExplSyntaxOn`, thay khoảng trắng bằng `~` (VD: `x >= 0~and~x < 4`).
3. **Bẫy dấu `;` và dấu `,`:** Trong khoảng thực luôn dùng `;` (`[1/2; 3/2)`); trong danh sách phần tử/biến/đếm Ven dùng `,` (`{ 1, 2, 3 }`). Luôn bọc `{...}` quanh giá trị của `expr`, `elements`, `counts`, `samples`.
4. **Bẫy 5 tên ID cấm & Bất biến:** Không đặt `id` là `R`, `Z`, `N`, `Q`, `empty`; mỗi `id` chỉ được khai báo 1 lần.
5. **Bẫy vòng lặp vô hạn trên $\mathbb{Z}$:** Luôn chặn hai đầu tập thực trước khi lấy `\cap Z` / `\cap N`, và luôn cung cấp `domain-m = { [a; b] }` bị chặn khi dùng `int-count(A \cap B) = k`.
6. **Bẫy Smart Context + `bg=none`:** Khi đặt `\SetTikzNumberLine{A}` bên trong `\begin{tikzpicture} ... \end{tikzpicture}` (VD: dùng chung với `\SetTikzExportCoords`), luôn kèm `bg = none` để tránh tô nền đè lên hình cha.
7. **Bẫy `step=beamer` trên `article`:** `\SetTikzCompareLines{A, B}[ step = beamer ]` hoàn toàn an toàn khi biên dịch thử trên `\documentclass{article}` (tự hạ cấp mượt về khung cuối, không lỗi `\only`).
8. **Bẫy macro đích trong `\SetFormatShortAnswer`:** Khi `short-answer-overflow` xảy ra, macro đích `target=\macro` được bảo toàn nguyên vẹn giá trị cũ.

---

<a id="3-so-tay-payload"></a>
## 3. Sổ tay Thuộc tính Nhanh Cho 16 Loại Payload (`kind`)

Truy xuất bằng `\SetVal{<id>.<field>}` (expandable) hoặc `\SetGet{<id>.<field>}[ into = \macro ]`:

| `kind` | Các trường `<field>` thiết thực nhất |
| :--- | :--- |
| `real-set` | `tex`, `label`, `interval_count`, `is_empty`, `is_bounded`, `is_all_reals`, `inf`, `sup`, `length`, `integer_count`, `integers`, `integer_sum`, `min_int`, `max_int` |
| `param-interval` | `param`, `left_ep`, `right_ep`, `require_nonempty`, `nonempty_intervals`, `nonempty_cond` |
| `param-cond` | `tex`, `raw_cond`, `interval_count`, `is_empty`, `length`, `integer_count`, `integers`, `inf`, `sup` |
| `relation` | `holds` (`true` \| `false`) |
| `finite-set` | `tex`, `label`, `card`, `is_empty`, `elements`, `min`, `max`, `sum`, `subset_count` |
| `power-set` | `card`, `subsets`, `is_valid` |
| `between` | `is_valid`, `card`, `subsets`, `diff_card`, `lower_id`, `upper_id` |
| `cartesian` | `card`, `pairs`, `rel_pairs`, `is_reflexive`, `is_symmetric`, `is_antisymmetric`, `is_transitive`, `is_equivalence`, `is_partial_order` |
| `venn` | `mode`, `set_count`, `universe_card`, `union_card`, `neither_card`, `exactly_1`, `exactly_2`, `at_least_2`, `region.<mask>.card`, `inter_min`, `inter_max`, `union_min`, `union_max` |
| `logic-expr` | `tex`, `var_count`, `vars`, `row_count`, `true_count`, `truth_vector`, `classification`, `minterms`, `maxterms`, `dnf`, `cnf`, `subexpr_count` |
| `logic-equiv` | `tex`, `mode`, `is_equiv`, `is_valid`, `counterexample` |
| `logic-transform` | `tex`, `source_tex`, `op`, `truth_vector`, `true_count`, `classification` |
| `logic-condition` | `condition_type`, `p_implies_q`, `q_implies_p`, `counterexample_pq`, `counterexample_qp`, `tp_tex`, `tq_tex` |
| `logic-quantifier` | `tex`, `neg_tex`, `quant`, `neg_quant`, `neg_pred`, `truth_value`, `witness`, `counterexample` |
| `logic-karnaugh` | `var_count`, `group_count`, `simplified_tex`, `groups`, `minterms` |
| `exam-tf` | `topic`, `seed`, `item_count`, `answer_key`, `items` |

---

<a id="4-kich-ban-tong-hop"></a>
## 4. 4 Kịch bản Thực chiến Tổng hợp (End-to-End Recipes)

### Kịch bản A — Toán 10: BPT, Khoảng thực, Tự luận & Chồng 3 Trục số
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\SetFromIneq{A}[ expr = { (x - 1)/(x + 2) >= 0 }, label = A ]
\SetReal{B}[ expr = { [-2; 4) }, label = B ]
\SetEval{AB}[ expr = { A \cap B }, label = {A \cap B} ]

\begin{document}
\section*{Kịch bản A: BPT Phân thức \& Giao Khoảng}
\SetPrintSteps{A}
\SetPrintSteps{AB}
\par\medskip\noindent
\SetTikzCompareLines{A, B, AB}[ width = 10 ]
\end{document}
```

### Kịch bản B — Toán 10: Tham số $m$ & Đề thi THPT 2025+ (Đúng/Sai + Trả lời ngắn)
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\SetParamInterval{Am}[ param = m, expr = { [m; m + 2] }, require-nonempty = true ]
\SetReal{B}[ expr = { [1; 5] } ]
\SetParamCondition{Pm}[ cond = { Am \subset B }, domain-m = { [-5; 10] } ]
\SetBuildTrueFalse{DeThi}[ topic = real, seed = 3 ]

\begin{document}
\section*{Kịch bản B: Tham số $m$ \& Khảo thí THPT 2025+}
\SetPrintSteps{Pm}
\SetFormatShortAnswer{ \SetVal{Pm.length} }[ target = \lenM, decimals = 2 ]
Độ dài miền $m$ (4 ô): \fbox{\lenM}.
\par\medskip\noindent\textbf{Câu Đúng/Sai (Bản GV):}
\SetPrintTrueFalseItems{DeThi}[ mode = teacher, layout = 2col ]
\end{document}
```

### Kịch bản C — Toán 10: Biểu đồ Ven 3 Tập, Fréchet & Tập $A \subseteq X \subseteq B$
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\SetVennCount{V3}[ mode = exact, universe = 45, sets = { T, L, H },
  counts = { T:25, L:22, H:18, T&L:10, T&H:8, L&H:6, T&L&H:3 } ]
\SetFinite{SubA}[ elements = { 1, 2 } ]
\SetFinite{SupB}[ elements = { 1, 2, 3, 4 } ]
\SetBetween{Bet}[ lower = SubA, upper = SupB ]

\begin{document}
\section*{Kịch bản C: Ven 3 Tập \& Tập Trung gian}
\SetPrintVennReport{V3}
\par\medskip\noindent\SetTikzVenn{V3}[ shade = { (T \cup L) \setminus H } ]
\par\medskip\noindent\SetPrintBetween{Bet}
\par\medskip\noindent\SetTikzHasse{Bet}
\end{document}
```

### Kịch bản D — Logic Mệnh đề, Điều kiện Cần–Đủ, Lượng từ & Karnaugh
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\LogicExpr{L1}[ expr = { p => q }, normal-forms = true ]
\LogicCondition{C1}[ p = { x > 2 }, q = { x^2 > 4 }, domain = R ]
\LogicQuantifier{Q1}[ quant = forall, var = x, domain = R, pred = { x^2 - 2x + 1 > 0 } ]
\LogicKarnaugh{K4}[ vars = { A, B, C, D }, minterms = { 0, 2, 8, 10 } ]

\begin{document}
\section*{Kịch bản D: Logic \& Bìa Karnaugh}
\LogicPrintTruthTable{L1}[ labels = ds ]
\LogicExplain{C1}
\LogicExplain{Q1}
\par\medskip\noindent Biểu thức rút gọn: $\SetPrint{K4}$ \quad \LogicTikzKarnaugh{K4}
\end{document}
```
