# Tập 5 — Trình bày Tự luận SGK, Bảng chân trị & Khảo thí THPT 2025+

**Mục tiêu:** Hướng dẫn giáo viên xuất nhanh lời giải tự luận chuẩn SGK, bảng chân trị đa ký hiệu và bộ đề Khảo thí THPT 2025+ (Đúng/Sai 4 mức `NB`–`VDC` và Trả lời ngắn 4 ô) bằng **9 lệnh** thuộc `fastset-table-driver` và `fastset-exam`.

---

## Mục lục Tập 5
1. [Bốn lệnh Xuất lời giải & Liệt kê Tập hợp (`\SetPrintSteps`, `\SetPrintVennReport`, `\SetPrintElements`, `\SetPrintBetween`)](#1-tu-luan)
2. [Hai lệnh Trình bày Logic (`\LogicPrintTruthTable`, `\LogicExplain`)](#2-logic-bang)
3. [Hệ thống Khảo thí THPT 2025+ (`\SetBuildTrueFalse`, `\SetPrintTrueFalseItems`, `\SetFormatShortAnswer`)](#3-khao-thi)

---

<a id="1-tu-luan"></a>
## 1. Bốn lệnh Xuất lời giải & Liệt kê Tập hợp

### 1.1. `\SetPrintSteps` — Sinh lời giải tự luận từng bước chuẩn SGK *(Dual-Entry)*
Tự động nhận diện `kind` của đối tượng (`real-set`, `param-cond`, `finite-set`) để trình bày lời giải từng bước bằng tiếng Việt.

**Cú pháp chuẩn:**
```latex
\SetPrintSteps{<id>}
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | ID `real-set`, `param-cond` hoặc `finite-set` | *(bắt buộc)* | Đối tượng cần trình bày lời giải từng bước. |

**Thuộc tính hay dùng nhất (từ đối tượng nguồn):** `<id>.tex`, `<id>.length`, `<id>.integer_count`, `<id>.integers`.

---

### 1.2. `\SetPrintVennReport` — Báo cáo công thức Ven & bảng miền nguyên tử *(Dual-Entry)*
Trình bày lời giải theo công thức cộng lực lượng (khi `mode = exact`) kèm bảng `tabular` kê từng miền nguyên tử, hoặc công thức cận Fréchet (khi `mode = bounds`).

**Cú pháp chuẩn:**
```latex
\SetPrintVennReport{<venn id>}
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | ID của đối tượng `venn` | *(bắt buộc)* | Đối tượng được tạo từ `\SetVenn` hoặc `\SetVennCount`. |

---

### 1.3. `\SetPrintElements` — In phần tử tập hữu hạn chuẩn Việt Nam *(Dual-Entry)*
Định dạng danh sách phần tử trong dấu `{ ... }` ngăn cách bằng dấu chấm phẩy `; ` (hoặc ký tự tùy chỉnh `sep`).

**Cú pháp chuẩn:**
```latex
\SetPrintElements{<id>}[ sep = {;~} ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | ID đối tượng | *(bắt buộc)* | Tập hữu hạn cần in phần tử. |
| `sep` | Chuỗi phân cách | `{;~}` | Dấu phân cách giữa các phần tử. |

---

### 1.4. `\SetPrintBetween` — Trình bày đếm và liệt kê tập $A \subseteq X \subseteq B$ *(Dual-Entry)*
In số lượng tập $X$ thỏa mãn $A \subseteq X \subseteq B$ và liệt kê tường minh các tập $X$ (tối đa `max-items`).

**Cú pháp chuẩn:**
```latex
\SetPrintBetween{<between id>}[ max-items = 16 ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | ID của đối tượng `between` | *(bắt buộc)* | Đối tượng tạo bởi `\SetBetween`. |
| `max-items` | Số nguyên dương | `16` | Số tập con $X$ tối đa được liệt kê ra văn bản. |

**Ví dụ Tự chạy (MWE) cho 4 lệnh Tự luận:**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\SetFromIneq{Q1}[ expr = { x^2 - 5x + 6 <= 0 } ]
\SetParamInterval{A}[ param = m, expr = { [m; m + 2] } ]
\SetReal{B}[ expr = { [1; 5] } ]
\SetParamCondition{P1}[ cond = { A \subset B }, domain-m = { [-10; 10] } ]
\SetVennCount{V1}[ mode = exact, universe = 45, sets = { T, L, H },
  counts = { T:25, L:22, H:18, T&L:10, T&H:8, L&H:6, T&L&H:3 } ]
\SetFinite{F1}[ elements = { 1, 2 } ]
\SetFinite{F2}[ elements = { 1, 2, 3, 4 } ]
\SetBetween{Bw1}[ lower = F1, upper = F2 ]

\begin{document}
\SetPrintSteps{Q1}
\SetPrintSteps{P1}
\SetPrintVennReport{V1}
\par\noindent Phần tử của $F_1$: \SetPrintElements{F1}.
\SetPrintBetween{Bw1}
\end{document}
```

> [!TIP]
> `\SetPrintSteps`, `\SetPrintVennReport` và `\SetPrintBetween` tự sinh cấu trúc đoạn (`enumerate`/`itemize`/`tabular`), nên gọi trực tiếp ở chế độ văn bản thường (không bọc `$ ... $`).

---

<a id="2-logic-bang"></a>
## 2. Hai lệnh Trình bày Logic (`\LogicPrintTruthTable`, `\LogicExplain`)

### 2.1. `\LogicPrintTruthTable` — Dựng bảng chân trị `tabular` *(Dual-Entry)*
Xuất bảng chân trị nhiều cột cho `logic-expr`, hỗ trợ 3 bộ ký hiệu (`ds` = `Đ`/`S`, `tf` = `T`/`F`, `10` = `1`/`0`) và tự động tô đậm cột kết quả cuối cùng.

**Cú pháp chuẩn:**
```latex
\LogicPrintTruthTable{<logic id>}[ labels = ds|tf|10 ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | ID của `logic-expr` | *(bắt buộc)* | Biểu thức cần lập bảng chân trị. |
| `labels` | `ds` \| `tf` \| `10` | `ds` | `ds`: `Đ`/`S` chuẩn SGK VN; `tf`: `T`/`F`; `10`: `1`/`0`. |

---

### 2.2. `\LogicExplain` — Xuất lập luận tự luận Logic *(Dual-Entry)*
Sinh lời giải giải thích bằng tiếng Việt cho các đối tượng `logic-condition` (nêu $T_P, T_Q$, quan hệ bao hàm, kết luận ĐK cần/đủ và phản ví dụ), `logic-quantifier` (mệnh đề gốc, phủ định, đúng/sai và nhân chứng/phản ví dụ), `logic-equiv` và `logic-transform`.

**Cú pháp chuẩn:**
```latex
\LogicExplain{<logic id>}
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | ID `logic-condition`, `logic-quantifier`, `logic-equiv` hoặc `logic-transform` | *(bắt buộc)* | Đối tượng logic cần diễn giải thành văn bản tự luận. |

**Ví dụ Tự chạy (MWE) cho Bảng chân trị & Giải thích Logic:**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\LogicExpr{L1}[ expr = { p => q } ]
\LogicCondition{C1}[ p = { x > 2 }, q = { x^2 > 4 }, domain = R ]
\LogicQuantifier{Q1}[ quant = forall, var = x, domain = R, pred = { x^2 - 2x + 1 > 0 } ]

\begin{document}
\LogicPrintTruthTable{L1}[ labels = ds ] \quad
\LogicPrintTruthTable{L1}[ labels = tf ] \quad
\LogicPrintTruthTable{L1}[ labels = 10 ]
\LogicExplain{C1}
\LogicExplain{Q1}
\end{document}
```

---

<a id="3-khao-thi"></a>
## 3. Hệ thống Khảo thí THPT 2025+

### 3.1. `\SetBuildTrueFalse` — Sinh bộ 4 câu Đúng/Sai 4 mức `NB`–`VDC` *(Dual-Entry)*
Chọn tất định $4$ phát biểu theo 4 mức độ nhận thức (`NB`, `TH`, `VD`, `VDC`) dựa trên công thức `(seed + i - 1) mod k_i` từ kho ứng viên đã kiểm chứng.

**Cú pháp chuẩn:**
```latex
\SetBuildTrueFalse{<id>}[ topic = real|finite|logic|mixed, seed = 1 ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | Tên ID hợp lệ | *(bắt buộc)* | Định danh bộ câu hỏi Đúng/Sai. |
| `topic` | `real` \| `finite` \| `logic` \| `mixed` | `mixed` | Chuyên đề sinh câu hỏi (`mixed` trộn cả 3 mảng). |
| `seed` | Số nguyên | `1` | Hạt giống chọn tất định bộ 4 câu `a)–d)`. |

**Thuộc tính hay dùng nhất sau khi chạy:** `<id>.item_count`, `<id>.answer_key` (VD: `D-S-D-S`), `<id>.topic`, `<id>.seed`.

---

### 3.2. `\SetPrintTrueFalseItems` — In câu hỏi Đúng/Sai (`student` / `teacher`) *(Dual-Entry)*
Hiển thị 4 ý `a)`, `b)`, `c)`, `d)` theo bố cục `1col` hoặc `2col`; chế độ `student` ẩn tuyệt đối đáp án, mức độ và lời giải.

**Cú pháp chuẩn:**
```latex
\SetPrintTrueFalseItems{<id>}[ mode = student|teacher, layout = 1col|2col ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | ID tạo bởi `\SetBuildTrueFalse` | *(bắt buộc)* | Bộ câu hỏi cần in. |
| `mode` | `student` \| `teacher` | `student` | `student`: chỉ in đề; `teacher`: kèm `[NB..VDC]`, `(Đúng/Sai)` và giải thích. |
| `layout` | `1col` \| `2col` | `1col` | Xếp 1 cột dọc (`itemize`) hoặc 2 cột (`tabular`). |

---

### 3.3. `\SetFormatShortAnswer` — Chuẩn hóa đáp án Trả lời ngắn 4 ô THPT 2025+
Làm tròn nửa ra xa $0$ (*round half away from zero*) trên số nguyên lớn `BigInt`/`Rat`, chuẩn hóa `-0` $\to$ `0`, lược bỏ số `0` dư ở phần thập phân và kiểm soát nghiêm ngặt độ dài tối đa $4$ ký tự.

**Cú pháp chuẩn:**
```latex
\SetFormatShortAnswer{<giá trị số hoặc phân số>}[ target = \macro, decimals = 2, sep = , ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| *(Tham số 1)* | Số nguyên, thập phân hoặc phân số `p/q` | *(bắt buộc)* | Giá trị cần làm tròn và định dạng 4 ô. |
| `target` | Tên macro đích (VD: `\ansA`) | *(in trực tiếp)* | Macro nhận chuỗi kết quả; **giữ nguyên không đổi** nếu lỗi overflow. |
| `decimals` | Số nguyên không âm | `2` | Số chữ số thập phân tối đa sau khi làm tròn. |
| `sep` | Ký tự thập phân | `,` | Dùng dấu phẩy `,` chuẩn Việt Nam (có thể đổi thành `.`). |

**Ví dụ Tự chạy (MWE) cho Hệ thống Khảo thí THPT 2025+:**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\SetBuildTrueFalse{De1}[ topic = mixed, seed = 2 ]

\begin{document}
\textbf{Bản học sinh (2 cột):}
\SetPrintTrueFalseItems{De1}[ mode = student, layout = 2col ]

\par\medskip\noindent\textbf{Bản giáo viên (1 cột, đáp án: \SetVal{De1.answer_key}):}
\SetPrintTrueFalseItems{De1}[ mode = teacher, layout = 1col ]

\par\medskip\noindent\textbf{Trả lời ngắn 4 ô:}
\SetFormatShortAnswer{ 5/2 }[ target = \ansA, decimals = 0 ]
\SetFormatShortAnswer{ -2.35 }[ target = \ansB, decimals = 1 ]
\SetFormatShortAnswer{ -0.004 }[ target = \ansC, decimals = 2 ]
$5/2 \to \fbox{\ansA}$, $-2.35 \to \fbox{\ansB}$, $-0.004 \to \fbox{\ansC}$.
\end{document}
```
*Kết quả đối chiếu:* $\ansA = \texttt{3}$, $\ansB = \texttt{-2,4}$, $\ansC = \texttt{0}$.

> [!WARNING]
> Nếu kết quả sau làm tròn vượt quá $4$ ký tự (VD: `-12.34` với `decimals=2` cho `-12,34` dài 5 ký tự, hoặc `10000`), gói sẽ báo lỗi `short-answer-overflow` và giữ nguyên giá trị cũ của `target`.
