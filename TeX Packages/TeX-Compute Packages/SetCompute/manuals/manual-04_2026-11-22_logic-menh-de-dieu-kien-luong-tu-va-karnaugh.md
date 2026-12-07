# Tập 4 — Logic Mệnh đề, Điều kiện Cần–Đủ, Lượng từ & Bìa Karnaugh

**Mục tiêu:** Làm chủ trọn bộ **6 lệnh** thuộc phân hệ Logic Mệnh đề, Kiểm chứng Tương đương/Suy diễn, Biến đổi AST, Điều kiện Cần–Đủ, Mệnh đề Lượng từ ($\forall, \exists$) và Rút gọn Hàm Boole bằng Bìa Karnaugh.

---

## Mục lục Tập 4
1. [Biểu thức Logic & Bảng chân trị (`\LogicExpr`)](#1-logicexpr)
2. [Kiểm chứng Tương đương & Suy diễn (`\LogicEquiv`)](#2-logicequiv)
3. [Biến đổi Mệnh đề trên AST (`\LogicTransform`)](#3-logictransform)
4. [Điều kiện Cần, Điều kiện Đủ (`\LogicCondition`)](#4-logiccondition)
5. [Mệnh đề Chứa Lượng từ $\forall, \exists$ (`\LogicQuantifier`)](#5-logicquantifier)
6. [Rút gọn Hàm Boole bằng Bìa Karnaugh (`\LogicKarnaugh`)](#6-logickarnaugh)

---

<a id="1-logicexpr"></a>
## 1. `\LogicExpr` — Lập bảng chân trị & Dạng chuẩn DNF/CNF *(Dual-Entry)*
Duyệt đủ $2^n$ hàng chân trị ($1 \le n \le 4$, thứ tự chuẩn SGK giảm dần từ `1,1,...,1` xuống `0,0,...,0`), lưu từng cột biểu thức con, phân loại mệnh đề và sinh dạng chuẩn tuyển/hội.

**Cú pháp chuẩn:**
```latex
\LogicExpr{<id>}[ expr = { <biểu thức logic> } ]
\LogicExpr{<id>}[ expr = { <biểu thức> }, vars = { p, q }, normal-forms = true, label = { <nhãn> } ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | Tên ID hợp lệ | *(bắt buộc)* | Định danh biểu thức logic. |
| **`expr`** | Biểu thức logic ($1..4$ biến) | *(bắt buộc)* | Ưu tiên: `\neg` $>$ `\land` $>$ `\lor` $>$ `xor` $>$ `=>` $>$ `<=>`. |
| `vars` | Danh sách biến | Tự trích xuất | Quy định thứ tự cột biến trong bảng chân trị. |
| `normal-forms` | `true` \| `false` | `false` | Khi `true`, sinh thêm `dnf` (tuyển minterm) và `cnf` (hội maxterm). |
| `label` | Chuỗi / TeX | Giá trị `id` | Nhãn hiển thị. |

**Thuộc tính hay dùng nhất sau khi chạy:**
`<id>.var_count`, `<id>.row_count`, `<id>.true_count`, `<id>.truth_vector`, `<id>.classification` (`tautology` \| `contradiction` \| `contingency`), `<id>.minterms`, `<id>.maxterms`, `<id>.dnf`, `<id>.cnf`.

**Ví dụ Tự chạy (MWE) & Kết quả PDF Dự kiến:**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\LogicExpr{Imp}[ expr = { p => q }, normal-forms = true ]
\LogicExpr{Taut}[ expr = { p \lor \neg p } ]

\begin{document}
Biểu thức $\SetPrint{Imp}$ có vector chân trị \SetVal{Imp.truth_vector},
phân loại: \SetVal{Imp.classification}, DNF: $\SetVal{Imp.dnf}$.\\
Phân loại của $p \lor \neg p$: \SetVal{Taut.classification}.
\end{document}
```
*Kết quả đối chiếu:* `Imp.truth_vector = 1011`, `Imp.classification = contingency`, `Taut.classification = tautology`.

> [!WARNING]
> Số lượng biến phân biệt trong `expr` phải từ $1$ đến $4$. Nếu vượt quá $4$ biến, gói sẽ báo lỗi `too-many-logic-vars`.

---

<a id="2-logicequiv"></a>
## 2. `\LogicEquiv` — Kiểm chứng Tương đương & Suy diễn *(Dual-Entry)*
So sánh hai biểu thức (`mode = equiv`) hoặc kiểm tra tính hợp lệ của quy tắc suy diễn từ các tiền đề (`mode = infer`), tự động trả về hàng phản ví dụ đầu tiên nếu sai.

**Cú pháp chuẩn:**
```latex
\LogicEquiv{<id>}[ lhs = { <P> }, rhs = { <Q> } ]
\LogicEquiv{<id>}[ mode = infer, premises = { <P1>, <P2> }, conclusion = { <Q> } ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | Tên ID hợp lệ | *(bắt buộc)* | Định danh kết quả kiểm chứng. |
| `mode` | `equiv` \| `infer` | `equiv` | `equiv` kiểm tra $P \equiv Q$; `infer` kiểm tra $P_1, P_2 \models Q$. |
| `lhs`, `rhs` | Biểu thức logic | *(khi `equiv`)* | Hai vế cần so sánh tương đương. |
| `premises`, `conclusion` | Danh sách BT / BT | *(khi `infer`)* | Các tiền đề (cách nhau dấu `,`) và kết luận cần chứng minh. |
| `vars` | Danh sách biến | Tự trích xuất | Thứ tự biến dùng khi xuất `counterexample`. |

**Thuộc tính hay dùng nhất sau khi chạy:** `<id>.is_equiv`, `<id>.is_valid`, `<id>.counterexample`, `<id>.tex`.

**Ví dụ Tự chạy (MWE) & Kết quả PDF Dự kiến:**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\LogicEquiv{DeM}[ lhs = { \neg(p \land q) }, rhs = { \neg p \lor \neg q } ]
\LogicEquiv{Fallacy}[ mode = infer, premises = { q, p => q }, conclusion = { p } ]

\begin{document}
De Morgan tương đương: \SetVal{DeM.is_equiv}.\\
Suy diễn ngụy biện hợp lệ: \SetVal{Fallacy.is_valid} (phản ví dụ: \SetVal{Fallacy.counterexample}).
\end{document}
```
*Kết quả đối chiếu:* `DeM.is_equiv = true`, `Fallacy.is_valid = false`, `Fallacy.counterexample = q=1, p=0`.

---

<a id="3-logictransform"></a>
## 3. `\LogicTransform` — Biến đổi mệnh đề trực tiếp trên AST *(Dual-Entry)*
Thực hiện phép phủ định, mệnh đề đảo, phản, phản đảo và đẩy phủ định theo luật De Morgan trên cây cú pháp AST.

**Cú pháp chuẩn:**
```latex
\LogicTransform{<id>}[ expr = { <biểu thức> }, op = negate|converse|inverse|contrapositive|demorgan ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | Tên ID hợp lệ | *(bắt buộc)* | Định danh mệnh đề sau biến đổi. |
| **`expr`** | Biểu thức logic | *(bắt buộc)* | Biểu thức gốc cần biến đổi. |
| `op` | `negate` \| `converse` \| `inverse` \| `contrapositive` \| `demorgan` | `demorgan` | Phép biến đổi tương ứng ($\neg A$, $Q \Rightarrow P$, $\neg P \Rightarrow \neg Q$, $\neg Q \Rightarrow \neg P$, đẩy De Morgan). |
| `vars` | Danh sách biến | Tự trích xuất | Thứ tự biến giữ nguyên từ biểu thức gốc. |

**Thuộc tính hay dùng nhất sau khi chạy:** `<id>.tex`, `<id>.source_tex`, `<id>.truth_vector`, `<id>.classification`.

**Ví dụ Tự chạy (MWE) & Kết quả PDF Dự kiến:**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\LogicTransform{Conv}[ expr = { p => q }, op = converse ]
\LogicTransform{Contra}[ expr = { p => q }, op = contrapositive ]
\LogicTransform{DM}[ expr = { \neg(p \land q) }, op = demorgan ]

\begin{document}
Đảo: $\SetPrint{Conv}$ (\SetVal{Conv.truth_vector}).\\
Phản đảo: $\SetPrint{Contra}$ (\SetVal{Contra.truth_vector}).\\
De Morgan: $\SetPrint{DM}$ (\SetVal{DM.truth_vector}).
\end{document}
```

> [!WARNING]
> Các phép `converse`, `inverse` và `contrapositive` yêu cầu phép toán gốc ở nút cao nhất của `expr` phải là phép kéo theo `=>` (nếu không sẽ báo `incompatible-option`).

---

<a id="4-logiccondition"></a>
## 4. `\LogicCondition` — Xác định Điều kiện Cần, Đủ, Cần và Đủ *(Dual-Entry)*
Giải tự động tập chân trị $T_P$ và $T_Q$ của hai mệnh đề chứa biến $P(x), Q(x)$ trên `domain`, kiểm tra bao hàm hai chiều và tự chọn phản ví dụ cụ thể.

**Cú pháp chuẩn:**
```latex
\LogicCondition{<id>}[ p = { <P(x)> }, q = { <Q(x)> }, var = x, domain = R ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | Tên ID hợp lệ | *(bắt buộc)* | Định danh bài toán điều kiện. |
| **`p`**, **`q`** | Biểu thức vị từ / BPT | *(bắt buộc)* | Hai mệnh đề $P(x)$ và $Q(x)$ cần xét quan hệ kéo theo. |
| `var` | Tên biến | `x` | Biến số trong $P(x), Q(x)$. |
| `domain` | `R` \| `[a;b]` \| `{...}` \| ID | `R` | Miền xét biến $x$ (trục thực, khoảng thực hoặc tập hữu hạn). |

**Thuộc tính hay dùng nhất sau khi chạy:**
`<id>.p_implies_q`, `<id>.q_implies_p`, `<id>.condition_type` (`sufficient-and-necessary` \| `sufficient-only` \| `necessary-only` \| `neither`), `<id>.counterexample_pq`, `<id>.counterexample_qp`, `<id>.tp_tex`, `<id>.tq_tex`.

**Ví dụ Tự chạy (MWE) & Kết quả PDF Dự kiến:**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\LogicCondition{C1}[ p = { x > 2 }, q = { x^2 > 4 }, domain = R ]
\LogicCondition{C2}[ p = { x^2 - 1 = 0 }, q = { abs(x) = 1 }, domain = R ]

\begin{document}
$C_1$: \SetVal{C1.condition_type} (phản ví dụ $Q \not\Rightarrow P$: $x = \SetVal{C1.counterexample_qp}$).\\
$C_2$: \SetVal{C2.condition_type}.
\end{document}
```
*Kết quả đối chiếu:* `C1.condition_type = sufficient-only`, `C2.condition_type = sufficient-and-necessary`.

---

<a id="5-logicquantifier"></a>
## 5. `\LogicQuantifier` — Phủ định & Kiểm chứng Lượng từ $\forall, \exists$ *(Dual-Entry)*
Tự động lập mệnh đề phủ định (đổi $\forall \leftrightarrow \exists$ và đảo dấu quan hệ vị từ) đồng thời kiểm chứng tính đúng/sai kèm nhân chứng hoặc phản ví dụ trên tập hữu hạn lẫn toàn trục $\mathbb{R}$.

**Cú pháp chuẩn:**
```latex
\LogicQuantifier{<id>}[ quant = forall|exists, var = x, domain = R|{...}, pred = { <vị từ> } ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | Tên ID hợp lệ | *(bắt buộc)* | Định danh mệnh đề lượng từ. |
| `quant` | `forall` \| `exists` \| `\forall` \| `\exists` | `forall` | Lượng từ với mọi hoặc tồn tại. |
| `var` | Tên biến | `x` | Biến bị ràng buộc bởi lượng từ. |
| `domain` | `R` \| `[a;b]` \| `{...}` \| ID | `R` | Miền biến thiên của `var`. |
| **`pred`** | Vị từ đại số / hệ `and`/`or` | *(bắt buộc)* | Điều kiện $P(x)$ cần kiểm chứng. |

**Thuộc tính hay dùng nhất sau khi chạy:**
`<id>.truth_value`, `<id>.neg_quant`, `<id>.neg_pred`, `<id>.neg_tex`, `<id>.witness`, `<id>.counterexample`, `<id>.tex`.

**Ví dụ Tự chạy (MWE) & Kết quả PDF Dự kiến:**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

% Ca biên Delta = 0: (x-1)^2 > 0 sai tại đúng x = 1!
\LogicQuantifier{Q1}[ quant = forall, var = x, domain = R, pred = { x^2 - 2x + 1 > 0 } ]
\LogicQuantifier{Q2}[ quant = exists, var = x, domain = { 1, 3, 5 }, pred = { x^2 - 9 = 0 } ]

\begin{document}
$Q_1$: đúng = \SetVal{Q1.truth_value}, phản ví dụ: $x = \SetVal{Q1.counterexample}$,
phủ định: $\SetVal{Q1.neg_tex}$.\\
$Q_2$: đúng = \SetVal{Q2.truth_value}, chứng nhân: $x = \SetVal{Q2.witness}$.
\end{document}
```
*Kết quả đối chiếu:* `Q1.truth_value = false`, `Q1.counterexample = 1`; `Q2.truth_value = true`, `Q2.witness = 3`.

---

<a id="6-logickarnaugh"></a>
## 6. `\LogicKarnaugh` — Rút gọn hàm Boole bằng Bìa Karnaugh *(Dual-Entry)*
Áp dụng thuật toán Quine–McCluskey cho hàm $2..4$ biến để tìm Essential Prime Implicants và phủ tối thiểu (bao gồm nhóm cuốn biên và nhóm 4 góc).

**Cú pháp chuẩn:**
```latex
\LogicKarnaugh{<id>}[ vars = { A, B, C, D }, minterms = { 0, 2, 8, 10 } ]
\LogicKarnaugh{<id>}[ expr = { (p \land q) \lor (p \land \neg q) } ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | Tên ID hợp lệ | *(bắt buộc)* | Định danh bìa Karnaugh. |
| `vars` | Danh sách $2..4$ biến | *(bắt buộc nếu không có `expr`)* | Tên các biến Boole theo thứ tự MSB $\to$ LSB. |
| `minterms` | Danh sách chỉ số ô `1` | *(trống)* | Chỉ số minterm từ $0$ đến $2^n - 1$. |
| `expr` | Biểu thức logic | *(trống)* | Tự động đánh giá bảng chân trị để lấy `minterms`. |

**Thuộc tính hay dùng nhất sau khi chạy:**
`<id>.var_count`, `<id>.group_count`, `<id>.simplified_tex`, `<id>.groups`, `<id>.minterms`.

**Ví dụ Tự chạy (MWE) & Kết quả PDF Dự kiến:**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

% Nhóm cuốn 4 góc trên bảng 4x4: {0, 2, 8, 10}
\LogicKarnaugh{K4}[ vars = { A, B, C, D }, minterms = { 0, 2, 8, 10 } ]
\LogicKarnaugh{K2}[ expr = { (p \land q) \lor (p \land \neg q) } ]

\begin{document}
K4 ($4$ biến, \SetVal{K4.group_count} nhóm): $\SetPrint{K4}$.\\
K2 ($2$ biến, \SetVal{K2.group_count} nhóm): $\SetPrint{K2}$.
\end{document}
```
*Kết quả đối chiếu:* `K4.simplified_tex = \overline{B}\overline{D}` (`group_count = 1`), `K2.simplified_tex = p` (`group_count = 1`).
