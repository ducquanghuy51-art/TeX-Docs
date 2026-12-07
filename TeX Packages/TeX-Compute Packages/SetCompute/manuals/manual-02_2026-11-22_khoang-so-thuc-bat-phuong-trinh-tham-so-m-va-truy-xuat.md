# Tập 2 — Khoảng Số thực, Bất phương trình, Tham số $m$ & Truy xuất Dữ liệu

**Mục tiêu:** Làm chủ trọn vẹn **9 lệnh** thuộc nhóm đại số khoảng thực, giải bất phương trình, bài toán tham số $m$ và bộ ba truy xuất dùng chung cho toàn bộ gói `fastset`.

---

## Mục lục Tập 2
1. [Phần A — Tập con của $\mathbb{R}$ & Phép toán (`\SetReal`, `\SetEval`, `\SetRelation`)](#phan-a)
2. [Phần B — Giải Bất phương trình sang Khoảng (`\SetFromIneq`)](#phan-b)
3. [Phần C — Bài toán Khoảng chứa Tham số $m$ (`\SetParamInterval`, `\SetParamCondition`)](#phan-c)
4. [Phần D — Bộ Ba Truy xuất Dữ liệu (`\SetVal`, `\SetPrint`, `\SetGet`)](#phan-d)

---

<a id="phan-a"></a>
## Phần A — Tập con của $\mathbb{R}$ & Phép toán

### 1. `\SetReal` — Khai báo tập hợp số thực từ hợp các khoảng *(Dual-Entry)*
Lệnh khởi tạo một tập con của $\mathbb{R}$ từ khoảng, đoạn, nửa khoảng, tập đơn tử hoặc hợp/hiệu các khoảng rồi chuẩn hóa tự động bằng thuật toán Sweep-Line.

**Cú pháp chuẩn:**
```latex
\SetReal{<id>}[ expr = { <biểu thức khoảng> } ]
\SetReal{<id>}[ expr = { <biểu thức> }, sep = ;, label = { <nhãn TeX> } ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | Tên ID hợp lệ | *(bắt buộc)* | Định danh tập hợp (truyền qua `{id}` hoặc `id=...`). |
| **`expr`** | Biểu thức khoảng, `R`, `empty` | *(bắt buộc)* | VD: `(-\infty; 3]`, `[1; 4) \cup (5; +\infty)`, `[sqrt(2); 3/2)`. |
| `sep` | Ký tự phân cách đầu mút | `;` | Dấu phân cách giữa mút trái và mút phải trong từng khoảng. |
| `label` | Chuỗi / công thức TeX | Giá trị `id` | Nhãn hiển thị khi vẽ trục số hoặc in lời giải. |

**Thuộc tính hay dùng nhất sau khi chạy:**
`<id>.tex`, `<id>.interval_count`, `<id>.is_empty`, `<id>.is_bounded`, `<id>.length`, `<id>.integer_count`, `<id>.integers`, `<id>.inf`, `<id>.sup`.

**Ví dụ Tự chạy (MWE) & Kết quả PDF Dự kiến:**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

% Ca biên 1: (1; 3) U [3; 5) tự gộp thành (1; 5)
\SetReal{R1}[ expr = { (1; 3) \cup [3; 5) } ]
% Ca biên 2: (1; 3) U (3; 5) giữ nguyên 2 khoảng rời rạc
\SetReal{R2}[ expr = { (1; 3) \cup (3; 5) } ]
% Ca biên 3: Đầu mút căn thức [sqrt(2); 3/2)
\SetReal{R3}[ expr = { [sqrt(2); 3/2) } ]

\begin{document}
$R_1 = \SetPrint{R1}$ (số khoảng: \SetVal{R1.interval_count}).\\
$R_2 = \SetPrint{R2}$ (số khoảng: \SetVal{R2.interval_count}).\\
$R_3 = \SetPrint{R3}$ (số điểm nguyên: \SetVal{R3.integer_count}).
\end{document}
```
*Kết quả đối chiếu:* `R1.interval_count = 1`, `R2.interval_count = 2`, `R3.integer_count = 0` (vì $1 < \sqrt{2} < \frac{3}{2} < 2$).

> [!TIP]
> Có thể khai báo tập đơn tử $\{3\}$ bằng cú pháp `[3; 3]` hoặc `{3}` trong biểu thức khoảng.

---

### 2. `\SetEval` — Tính toán biểu thức tập hợp tổng quát *(Dual-Entry)*
Thực hiện hợp (`\cup`), giao (`\cap`), hiệu (`\setminus`), hiệu đối xứng (`\Delta`), phần bù (`C(...)`, `\sim`) trên các tập thực đã có, hoặc trích xuất tập số nguyên khi giao với `Z`, `N`, `N*`.

**Cú pháp chuẩn:**
```latex
\SetEval{<id>}[ expr = { <biểu thức tập hợp> } ]
\SetEval{<id>}[ expr = { <biểu thức> }, universe = R, label = { <nhãn TeX> } ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | Tên ID hợp lệ | *(bắt buộc)* | Định danh đối tượng kết quả. |
| **`expr`** | Biểu thức chứa tên tập, phép toán | *(bắt buộc)* | Hỗ trợ `\cup`, `\cap`, `\setminus`, `\Delta`, `C(...)`, `\sim`, `Z`, `N`, `N*`. |
| `universe` | ID tập hợp hoặc `R` | `R` | Tập vũ trụ dùng cho phép lấy phần bù `C(...)`. |
| `label` | Chuỗi / công thức TeX | Giá trị `id` | Nhãn hiển thị. |

**Thuộc tính hay dùng nhất sau khi chạy:**
- Khi kết quả là `real-set`: `<id>.tex`, `<id>.is_empty`, `<id>.length`, `<id>.integer_count`, `<id>.integers`.
- Khi kết quả là giao với `Z`/`N`/`N*` (`finite-set`): `<id>.tex`, `<id>.card`, `<id>.elements`, `<id>.sum`.

**Ví dụ Tự chạy (MWE) & Kết quả PDF Dự kiến:**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\SetReal{A}[ expr = { (-\infty; 3] } ]
\SetReal{B}[ expr = { [3; +\infty) } ]
\SetReal{C}[ expr = { (-\infty; 3) } ]
\SetEval{Single}[ expr = { A \cap B } ]        % Tập đơn tử {3}
\SetEval{Empty}[ expr = { C \cap B } ]         % Rỗng
\SetReal{D}[ expr = { [-2; 5] } ]
\SetReal{E}[ expr = { (1; 5] } ]
\SetEval{Diff}[ expr = { D \setminus E } ]     % [-2; 1] (mút 1 đổi sang đóng!)
\SetEval{IntSet}[ expr = { Diff \cap Z } ]     % {-2; -1; 0; 1}

\begin{document}
$A \cap B = \SetPrint{Single}$ (rỗng: \SetVal{Single.is_empty}, nguyên: \SetVal{Single.integer_count}).\\
$C \cap B = \SetPrint{Empty}$ (rỗng: \SetVal{Empty.is_empty}).\\
$D \setminus E = \SetPrint{Diff}$, giao $\mathbb{Z}$: $\SetPrint{IntSet}$ (tổng: \SetVal{IntSet.sum}).
\end{document}
```

> [!WARNING]
> Giao tập thực **không bị chặn** với `Z`/`N` (như `(-\infty; 3] \cap Z`) sẽ báo lỗi `unbounded-finite-operation` để tránh lặp vô hạn.

---

### 3. `\SetRelation` — Kiểm tra quan hệ bao hàm, bằng nhau và rời nhau *(Dual-Entry)*
Kiểm tra hai tập số thực có thỏa mãn quan hệ `subset` ($A \subseteq B$), `equal` ($A = B$) hay `disjoint` ($A \cap B = \varnothing$) hay không.

**Cú pháp chuẩn:**
```latex
\SetRelation{<id>}[ type = subset|equal|disjoint, first = <id1>, second = <id2> ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | Tên ID hợp lệ | *(bắt buộc)* | Định danh kết quả kiểm tra quan hệ. |
| `type` | `subset` \| `equal` \| `disjoint` | `subset` | Quan hệ cần kiểm tra giữa `first` và `second`. |
| **`first`** | ID `real-set` | *(bắt buộc)* | Tập thứ nhất. |
| **`second`** | ID `real-set` | *(bắt buộc)* | Tập thứ hai. |

**Thuộc tính hay dùng nhất sau khi chạy:** `<id>.holds` (`true` hoặc `false`).

**Ví dụ Tự chạy (MWE) & Kết quả PDF Dự kiến:**
```latex
\documentclass{article}
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\SetReal{A}[ expr = { [1; 3) } ]
\SetReal{B}[ expr = { [1; 3] } ]
\SetRelation{R1}[ type = subset, first = A, second = B ]
\SetRelation{R2}[ type = equal, first = A, second = B ]

\begin{document}
$A \subseteq B$: \SetVal{R1.holds}; $A = B$: \SetVal{R2.holds}.
\end{document}
```
*Kết quả đối chiếu:* `R1.holds = true`, `R2.holds = false`.

---

<a id="phan-b"></a>
## Phần B — Giải Bất phương trình sang Khoảng

### 4. `\SetFromIneq` — Giải bất phương trình đại số sang tập nghiệm khoảng thực *(Dual-Entry)*
Giải chính xác bất phương trình bậc 1, bậc 2 (kể cả $\Delta = 0$ và nghiệm căn thức), trị tuyệt đối `abs(...)`, phân thức `(P(x))/(Q(x)) <op> 0` và hệ liên kết `and`/`or`.

**Cú pháp chuẩn:**
```latex
\SetFromIneq{<id>}[ expr = { <bất phương trình> } ]
\SetFromIneq{<id>}[ var = x, expr = { <bpt> }, domain = R, label = { <nhãn> } ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | Tên ID hợp lệ | *(bắt buộc)* | Định danh tập nghiệm. |
| `var` | Tên biến 1 chữ cái | `x` | Biến số trong biểu thức bất phương trình. |
| **`expr`** | Biểu thức BPT / hệ BPT | *(bắt buộc)* | Dùng `<=`, `>=`, `<`, `>`, `=`, `!=`, `abs(...)`, `(P)/(Q)`, `and`, `or`. |
| `domain` | Tập thực | `R` | Miền tham chiếu. |
| `label` | Chuỗi / TeX | Giá trị `id` | Nhãn hiển thị. |

**Thuộc tính hay dùng nhất sau khi chạy:** `<id>.tex`, `<id>.interval_count`, `<id>.is_empty`, `<id>.length`, `<id>.integer_count`, `<id>.integers`, `<id>.raw_expr`, `<id>.var`.

**Ví dụ Tự chạy (MWE) & Kết quả PDF Dự kiến:**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\SetFromIneq{Q1}[ expr = { x^2 - 5x + 6 <= 0 } ]
\SetFromIneq{Abs1}[ expr = { abs(x - 1) <= -2 } ]
\SetFromIneq{Rat1}[ expr = { (x - 1)/(x + 2) >= 0 } ]
\SetFromIneq{Sys1}[ expr = { x - 1 >= 0 and x < 4 } ]

\begin{document}
$Q_1 = \SetPrint{Q1}$, số nguyên: \SetVal{Q1.integer_count}.\\
$Abs_1 = \SetPrint{Abs1}$ (rỗng: \SetVal{Abs1.is_empty}).\\
$Rat_1 = \SetPrint{Rat1}$ (mút $-2$ luôn mở!).\\
$Sys_1 = \SetPrint{Sys1}$ (độ dài: \SetVal{Sys1.length}).
\end{document}
```

> [!WARNING]
> Với BPT phân thức như `(x - 1)/(x + 2) >= 0`, luôn đặt ngoặc tròn bao quanh cả tử số `(P)` và mẫu số `(Q)` để bộ phân tích tách đúng tử–mẫu và tự động mở ngoặc tại nghiệm mẫu.

---

<a id="phan-c"></a>
## Phần C — Bài toán Khoảng chứa Tham số $m$

### 5. `\SetParamInterval` — Khai báo khoảng có đầu mút phụ thuộc tham số $m$ *(Dual-Entry)*
Khai báo một khoảng/đoạn có đầu mút dạng tuyến tính $a \cdot m + b$ (với $a, b \in \mathbb{Q}$) hoặc $\pm\infty$.

**Cú pháp chuẩn:**
```latex
\SetParamInterval{<id>}[ param = m, expr = { [a(m); b(m)] }, require-nonempty = true|false ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | Tên ID hợp lệ | *(bắt buộc)* | Định danh khoảng tham số. |
| `param` | Tên biến tham số | `m` | Ký hiệu tham số (mặc định `m`). |
| **`expr`** | Khoảng tuyến tính theo `m` | *(bắt buộc)* | VD: `[m - 1; m + 3]`, `[m + 5; 2m - 1]`, `(-\infty; m]`. |
| `require-nonempty` | `true` \| `false` | `false` | Khi `true`, tự động ràng buộc điều kiện để khoảng khác rỗng. |

**Thuộc tính hay dùng nhất sau khi chạy:** `<id>.param`, `<id>.require_nonempty`, `<id>.nonempty_intervals`, `<id>.nonempty_cond`.

**Ví dụ Tự chạy (MWE) & Kết quả PDF Dự kiến:**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\SetParamInterval{Am}[ param = m, expr = { [m + 5; 2m - 1] }, require-nonempty = true ]

\begin{document}
Điều kiện khác rỗng: $\SetVal{Am.nonempty_cond}$.
\end{document}
```

---

### 6. `\SetParamCondition` — Giải điều kiện tham số $m$ cho 5 dạng toán chuẩn *(Dual-Entry)*
Tìm chính xác tập hợp các giá trị tham số $m$ thỏa mãn điều kiện giữa hai tập hợp (tham số hoặc hằng).

**Cú pháp chuẩn:**
```latex
\SetParamCondition{<id>}[ cond = { <điều kiện> }, domain-m = { <miền m> } ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | Tên ID hợp lệ | *(bắt buộc)* | Định danh tập giá trị $m$ thỏa mãn. |
| **`cond`** | 5 mẫu điều kiện chuẩn | *(bắt buộc)* | `A \cap B = empty`, `A \cap B != empty`, `A \subset B`, `is-interval(A \cup B)`, `length(A \cap B) = L`, `int-count(A \cap B) = k`. |
| `domain-m` | Khoảng thực hoặc `R` | `R` | Miền xét của $m$; **bắt buộc bị chặn** khi dùng `int-count`. |

**Thuộc tính hay dùng nhất sau khi chạy:** `<id>.tex`, `<id>.interval_count`, `<id>.is_empty`, `<id>.length`, `<id>.integer_count`, `<id>.integers`.

**Ví dụ Tự chạy (MWE) & Kết quả PDF Dự kiến:**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\SetParamInterval{Am}[ param = m, expr = { [m; m + 2] }, require-nonempty = true ]
\SetReal{B}[ expr = { [1; 5] } ]
\SetReal{C}[ expr = { (2; 6] } ]

% Dạng 1 & 2: Giao rỗng / khác rỗng
\SetParamCondition{P1}[ cond = { Am \cap B = empty } ]
% Dạng 3: Tập con
\SetParamCondition{P2}[ cond = { Am \subset B } ]
% Dạng 4: Hợp là một khoảng
\SetParamCondition{P3}[ cond = { is-interval(Am \cup C) } ]
% Dạng 5: Độ dài giao bằng L và đếm đúng k số nguyên trong giao
\SetParamCondition{P4}[ cond = { length(Am \cap B) = 1 } ]
\SetParamCondition{P5}[ cond = { int-count(Am \cap B) = 2 }, domain-m = { [0; 6] } ]

\begin{document}
$P_1$: $m \in \SetPrint{P1}$.\\
$P_2$: $m \in \SetPrint{P2}$ (số giá trị $m \in \mathbb{Z}$: \SetVal{P2.integer_count}).\\
$P_3$: $m \in \SetPrint{P3}$.\\
$P_4$: $m \in \SetPrint{P4}$.\\
$P_5$: $m \in \SetPrint{P5}$.
\end{document}
```

> [!TIP]
> Sau khi giải `\SetParamCondition{P2}`, có thể đếm ngay số giá trị nguyên của $m$ bằng `\SetVal{P2.integer_count}` hoặc liệt kê bằng `\SetVal{P2.integers}`.

---

<a id="phan-d"></a>
## Phần D — Bộ Ba Truy xuất Dữ liệu

| Lệnh | Tính chất | Cú pháp | Khi nào nên dùng |
| :--- | :---: | :--- | :--- |
| **`\SetVal`** | **Expandable** | `\SetVal{id.field}` hoặc `\SetVal[id=..., field=...]` | Nhúng giá trị số/chuỗi vào câu văn, bảng, hoặc tham số lệnh khác (`\SetFormatShortAnswer`, so sánh...). |
| **`\SetPrint`** | In trực tiếp | `\SetPrint{id}[fmt=tex\|raw, sep=semicolon\|comma]` | Hiển thị tập hợp đẹp theo chuẩn SGK (nhớ bọc `$ ... $` với tập hợp/biểu thức toán). |
| **`\SetGet`** | Gán macro | `\SetGet{id.field}[into=\macro]` | Lưu kết quả vào biến macro riêng để tái sử dụng nhiều lần trong tài liệu. |

### 7. `\SetVal` — Truy xuất trường Payload mở rộng được *(Expandable)*
- **Cú pháp:** `\SetVal{<id>.<field>}` hoặc `\SetVal[ id = <id>, field = <field> ]`.
- **Hành vi:** Tự động kích hoạt Lazy Analysis nếu đối tượng chưa tính các chỉ số phụ (`length`, `integer_count`, `inf`, `sup`). Trả về chuỗi rỗng nếu `<id>` chưa tồn tại.

### 8. `\SetPrint` — In biểu diễn đối tượng
- **Cú pháp:** `\SetPrint{<id>}[ fmt = tex|raw, sep = semicolon|comma ]`.
- **Khóa:** `fmt` (`tex` mặc định, hoặc `raw` để xem chuỗi khoảng/dữ liệu gốc); `sep` (`semicolon` mặc định `; `, hoặc `comma` `, ` cho tập hữu hạn).

### 9. `\SetGet` — Lưu trường Payload vào macro đích
- **Cú pháp:** `\SetGet{<id>.<field>}[ into = \myMacro ]`.
- **Hành vi:** Gán giá trị `<id>.<field>` vào `\myMacro`. Tự động kiểm tra an toàn để không ghi đè lên các macro hệ thống được bảo vệ (`protected-macro-target`).

**Ví dụ Tổng hợp Bộ ba Truy xuất:**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\SetReal{A}[ expr = { [-1; 4) } ]

\begin{document}
Biểu diễn: $\SetPrint{A}$.\\
Độ dài (expandable): \SetVal{A.length}, cận dưới: \SetVal{A.inf}.\\
\SetGet{A.integer_count}[ into = \soNguyen ]
Số phần tử nguyên đã lưu vào macro: \soNguyen.
\end{document}
```
