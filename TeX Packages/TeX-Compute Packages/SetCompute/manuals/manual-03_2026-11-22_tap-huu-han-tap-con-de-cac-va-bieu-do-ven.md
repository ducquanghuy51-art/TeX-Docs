# Tập 3 — Tập Hữu hạn, Tập con, Tích Đề-các & Biểu đồ Ven

**Mục tiêu:** Làm chủ trọn vẹn **6 lệnh** thuộc phân hệ Tập hợp hữu hạn, Tập lũy thừa, Tập trung gian $A \subseteq X \subseteq B$, Quan hệ nhị phân trên tích Đề-các và Biểu đồ Ven thực tế Toán 10.

---

## Mục lục Tập 3
1. [Tập hữu hạn (`\SetFinite`)](#1-setfinite)
2. [Tập lũy thừa $\mathcal{P}(A)$ (`\SetPowerSet`)](#2-setpowerset)
3. [Tập trung gian $A \subseteq X \subseteq B$ (`\SetBetween`)](#3-setbetween)
4. [Tích Đề-các & Quan hệ nhị phân (`\SetCartesian`)](#4-setcartesian)
5. [Biểu đồ Ven từ tập phần tử (`\SetVenn`)](#5-setvenn)
6. [Bài toán Đếm Ven & Cực trị Fréchet (`\SetVennCount`)](#6-setvenncount)

---

<a id="1-setfinite"></a>
## 1. `\SetFinite` — Khai báo tập hợp hữu hạn *(Dual-Entry)*
Khởi tạo một tập hữu hạn bằng cách liệt kê phần tử (`elements`) hoặc mô tả theo tính chất đặc trưng Set-Builder (`rule`), tự động khử trùng và sắp xếp.

**Cú pháp chuẩn:**
```latex
\SetFinite{<id>}[ elements = { <danh sách phần tử> } ]
\SetFinite{<id>}[ rule = { <biến> \in <miền> : <điều kiện> }, sort = true, label = { <nhãn> } ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | Tên ID hợp lệ | *(bắt buộc)* | Định danh tập hữu hạn. |
| `elements` | Danh sách phần tử (cách `,` hoặc `;`) | *(trống)* | Dùng khi liệt kê trực tiếp, VD: `{ 3, 1, 2, 2 }`. |
| `rule` | Biểu thức Set-Builder | *(trống)* | Dùng khi tạo theo điều kiện, VD: `{ x \in Z : x^2 <= 4 and x != 0 }`. |
| `sort` | `true` \| `false` | `true` | Sắp xếp tăng dần (số) hoặc theo từ điển và loại bỏ phần tử trùng. |
| `label` | Chuỗi / TeX | Giá trị `id` | Nhãn hiển thị. |

**Thuộc tính hay dùng nhất sau khi chạy:**
`<id>.card`, `<id>.is_empty`, `<id>.elements`, `<id>.tex`, `<id>.min`, `<id>.max`, `<id>.sum`, `<id>.subset_count`.

**Ví dụ Tự chạy (MWE) & Kết quả PDF Dự kiến:**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\SetFinite{F1}[ elements = { 5, 1, 3, 1, 2 } ]
\SetFinite{F2}[ rule = { x \in Z : x^2 <= 4 and x != 0 } ]

\begin{document}
$F_1 = \SetPrint{F1}$ (số phần tử: \SetVal{F1.card}, tổng: \SetVal{F1.sum}).\\
$F_2 = \SetPrint{F2}$ (min: \SetVal{F2.min}, max: \SetVal{F2.max}, số tập con: \SetVal{F2.subset_count}).
\end{document}
```
*Kết quả đối chiếu:* $F_1 = \{1; 2; 3; 5\}$ (`card = 4`, `sum = 11`), $F_2 = \{-2; -1; 1; 2\}$ (`min = -2`, `max = 2`, `subset_count = 16`).

> [!TIP]
> Có thể truyền `elements` và dùng `\SetPrint{F1}` trong math mode để tự động hiển thị dấu `; ` theo đúng chuẩn SGK Việt Nam.

---

<a id="2-setpowerset"></a>
## 2. `\SetPowerSet` — Tính và lọc tập lũy thừa $\mathcal{P}(A)$ *(Dual-Entry)*
Tính chính xác số tập con $2^{|A|}$ bằng số nguyên lớn `BigInt` (không tràn 32-bit ngay cả với $|A| = 50$) và tự động liệt kê có lọc khi $|A| \le 10$.

**Cú pháp chuẩn:**
```latex
\SetPowerSet{<id>}[ of = <finite-set id> ]
\SetPowerSet{<id>}[ of = <id>, size = k, proper-only = true|false, include = {...}, exclude = {...} ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | Tên ID hợp lệ | *(bắt buộc)* | Định danh đối tượng $\mathcal{P}(A)$. |
| **`of`** | ID của `finite-set` | *(bắt buộc)* | Tập gốc $A$ cần lấy tập lũy thừa. |
| `size` | Số nguyên không âm | *(tất cả)* | Chỉ giữ các tập con có đúng `size` phần tử. |
| `proper-only` | `true` \| `false` | `false` | Loại bỏ chính tập $A$ (chỉ giữ tập con thực sự). |
| `include` | Danh sách phần tử | *(trống)* | Bắt buộc mọi tập con phải chứa các phần tử này. |
| `exclude` | Danh sách phần tử | *(trống)* | Loại trừ mọi tập con chứa các phần tử này. |

**Thuộc tính hay dùng nhất sau khi chạy:** `<id>.card`, `<id>.subsets`, `<id>.is_valid`.

**Ví dụ Tự chạy (MWE) & Kết quả PDF Dự kiến:**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

% Tập 50 phần tử: 2^50 không tràn số
\SetFinite{S50}[ rule = { x \in Z : x >= 1 and x <= 50 } ]
\SetPowerSet{P50}[ of = S50 ]

% Lọc tập con của Base = {1,2,3,4,5} chứa {1,2}, không chứa 5, đúng 3 phần tử
\SetFinite{Base}[ elements = { 1, 2, 3, 4, 5 } ]
\SetPowerSet{PSub}[ of = Base, include = { 1, 2 }, exclude = { 5 }, size = 3 ]

\begin{document}
$|\mathcal{P}(S_{50})| = \SetVal{P50.card}$.\\
Số tập con lọc được của Base: \SetVal{PSub.card}.
\end{document}
```
*Kết quả đối chiếu:* `P50.card = 1125899906842624`, `PSub.card = 2` (gồm $\{1; 2; 3\}$ và $\{1; 2; 4\}$).

> [!WARNING]
> Khi $|A| > 10$, `\SetPowerSet` vẫn tính chính xác `card` bằng `BigInt`, nhưng tự động bỏ qua việc liệt kê `subsets` để tránh tràn bộ nhớ TeX.

---

<a id="3-setbetween"></a>
## 3. `\SetBetween` — Đếm và liệt kê tập trung gian $A \subseteq X \subseteq B$ *(Dual-Entry)*
Giải bài toán tìm các tập $X$ kẹp giữa hai tập hữu hạn $A$ (`lower`) và $B$ (`upper`), hỗ trợ lọc kích thước và bao hàm ngặt.

**Cú pháp chuẩn:**
```latex
\SetBetween{<id>}[ lower = <A>, upper = <B> ]
\SetBetween{<id>}[ lower = <A>, upper = <B>, size = k, strict-lower = true, strict-upper = true ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | Tên ID hợp lệ | *(bắt buộc)* | Định danh kết quả bài toán. |
| **`lower`** | ID `finite-set` | *(bắt buộc)* | Tập cận dưới $A$. |
| **`upper`** | ID `finite-set` | *(bắt buộc)* | Tập cận trên $B$. |
| `size` | Số nguyên | *(tất cả)* | Lọc các tập $X$ có đúng `size` phần tử. |
| `strict-lower` | `true` \| `false` | `false` | Yêu cầu $A \subsetneq X$ (loại trừ $X = A$). |
| `strict-upper` | `true` \| `false` | `false` | Yêu cầu $X \subsetneq B$ (loại trừ $X = B$). |

**Thuộc tính hay dùng nhất sau khi chạy:** `<id>.is_valid`, `<id>.card`, `<id>.subsets`.

**Ví dụ Tự chạy (MWE) & Kết quả PDF Dự kiến:**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\SetFinite{A}[ elements = { 1, 2 } ]
\SetFinite{B}[ elements = { 1, 2, 3, 4 } ]
\SetFinite{Bad}[ elements = { 1, 9 } ]

\SetBetween{X1}[ lower = A, upper = B ]
\SetBetween{X2}[ lower = A, upper = B, strict-lower = true, strict-upper = true ]
\SetBetween{Xbad}[ lower = Bad, upper = B ] % Bad không là con của B

\begin{document}
Số tập $X$ ($A \subseteq X \subseteq B$): \SetVal{X1.card}.\\
Số tập $X$ ($A \subsetneq X \subsetneq B$): \SetVal{X2.card}.\\
Trường hợp $Bad \not\subseteq B$: hợp lệ = \SetVal{Xbad.is_valid}, số tập = \SetVal{Xbad.card}.
\end{document}
```
*Kết quả đối chiếu:* `X1.card = 4`, `X2.card = 2`, `Xbad.is_valid = false`, `Xbad.card = 0`.

> [!TIP]
> Khi $A \not\subseteq B$, `\SetBetween` không phát lỗi dừng biên dịch mà trả về `is_valid = false`, `card = 0`, `subsets = {}` rất an toàn.

---

<a id="4-setcartesian"></a>
## 4. `\SetCartesian` — Tích Đề-các $A \times B$ & Quan hệ nhị phân *(Dual-Entry)*
Sinh tất cả cặp có thứ tự $(a; b) \in A \times B$, lọc các cặp thỏa điều kiện `relation` và kiểm tra 6 tính chất của quan hệ nhị phân.

**Cú pháp chuẩn:**
```latex
\SetCartesian{<id>}[ first = <A>, second = <B> ]
\SetCartesian{<id>}[ first = <A>, second = <B>, relation = { <biểu thức theo a, b> } ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | Tên ID hợp lệ | *(bắt buộc)* | Định danh tích Đề-các / quan hệ. |
| **`first`** | ID `finite-set` | *(bắt buộc)* | Tập thứ nhất $A$. |
| **`second`** | ID `finite-set` | *(bắt buộc)* | Tập thứ hai $B$. |
| `relation` | Vị từ theo biến `a`, `b` | *(trống)* | Hỗ trợ `=`, `!=`, `<`, `<=`, `>`, `>=`, `a + b = k`, `(a + b) mod k = r`, `a \| b`. |

**Thuộc tính hay dùng nhất sau khi chạy:**
`<id>.card`, `<id>.pairs`, `<id>.rel_pairs`, `<id>.is_reflexive`, `<id>.is_symmetric`, `<id>.is_antisymmetric`, `<id>.is_transitive`, `<id>.is_equivalence`, `<id>.is_partial_order`.

**Ví dụ Tự chạy (MWE) & Kết quả PDF Dự kiến:**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\SetFinite{S}[ elements = { 1, 2, 3 } ]
\SetCartesian{Ord}[ first = S, second = S, relation = { a <= b } ]

\begin{document}
Số cặp của $S \times S$: \SetVal{Ord.card}.\\
Phản xạ: \SetVal{Ord.is_reflexive}; Đối xứng: \SetVal{Ord.is_symmetric};
Phản đối xứng: \SetVal{Ord.is_antisymmetric}; Bắc cầu: \SetVal{Ord.is_transitive};
Thứ tự bộ phận: \SetVal{Ord.is_partial_order}.
\end{document}
```
*Kết quả đối chiếu:* `Ord.card = 9`, `is_reflexive = true`, `is_symmetric = false`, `is_antisymmetric = true`, `is_transitive = true`, `is_partial_order = true`.

---

<a id="5-setvenn"></a>
## 5. `\SetVenn` — Phân tích miền nguyên tử Ven từ 2–3 tập hữu hạn *(Dual-Entry)*
Tính lực lượng và liệt kê phần tử cho từng miền nguyên tử trên biểu đồ Ven từ 2 hoặc 3 tập `\SetFinite` cụ thể.

**Cú pháp chuẩn:**
```latex
\SetVenn{<id>}[ sets = { <A>, <B>[, <C>] }, universe = <U> ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | Tên ID hợp lệ | *(bắt buộc)* | Định danh đối tượng `venn`. |
| **`sets`** | Danh sách 2 hoặc 3 ID `finite-set` | *(bắt buộc)* | Các tập cần lập biểu đồ Ven. |
| `universe` | ID `finite-set` | *(tùy chọn)* | Tập vũ trụ $U$ để tính phần ngoài `neither_card`. |

**Thuộc tính hay dùng nhất sau khi chạy:**
`<id>.union_card`, `<id>.neither_card`, `<id>.region.10.card`, `<id>.region.11.card`, `<id>.region.111.card`, `<id>.region.11.elements`.

**Ví dụ Tự chạy (MWE) & Kết quả PDF Dự kiến:**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\SetFinite{U}[ elements = { 1, 2, 3, 4, 5, 6 } ]
\SetFinite{A}[ elements = { 1, 2, 3 } ]
\SetFinite{B}[ elements = { 2, 3, 4 } ]
\SetVenn{V}[ sets = { A, B }, universe = U ]

\begin{document}
$|A \cup B| = \SetVal{V.union_card}$, phần ngoài $U \setminus (A \cup B)$: \SetVal{V.neither_card}.\\
Chỉ thuộc $A$: \SetVal{V.region.10.card} (phần tử: \SetVal{V.region.10.elements}).
\end{document}
```

---

<a id="6-setvenncount"></a>
## 6. `\SetVennCount` — Giải bài toán đếm Ven & Cực trị Fréchet *(Dual-Entry)*
Giải các bài toán đếm số phần tử (như 45 học sinh thích 3 môn Toán–Lý–Hóa) theo `mode = exact`, hoặc tìm giá trị lớn nhất/nhỏ nhất theo bất đẳng thức Fréchet với `mode = bounds`.

**Cú pháp chuẩn:**
```latex
\SetVennCount{<id>}[ mode = exact, universe = <N>, sets = { T, L, H }, counts = { ... } ]
\SetVennCount{<id>}[ mode = bounds, universe = <N>, sets = { A, B }, counts = { ... } ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | Tên ID hợp lệ | *(bắt buộc)* | Định danh kết quả bài toán Ven. |
| `mode` | `exact` \| `bounds` | `exact` | `exact` giải chính xác các miền; `bounds` tìm chặn cực trị Fréchet. |
| `universe` | Số nguyên không âm | `0` | Tổng số phần tử $|U|$ của vũ trụ. |
| **`sets`** | Danh sách 2–3 ký hiệu tập | *(bắt buộc)* | VD: `{ T, L, H }`. |
| `labels` | Danh sách nhãn TeX | *(như `sets`)* | Nhãn hiển thị tương ứng cho từng tập. |
| **`counts`** | Danh sách cặp `key:val` | *(bắt buộc)* | Hỗ trợ `T:25`, `T&L:10`, `T&L&H:3`, `none:5`. |

**Thuộc tính hay dùng nhất sau khi chạy:**
- `mode = exact`: `<id>.union_card`, `<id>.neither_card`, `<id>.exactly_1`, `<id>.exactly_2`, `<id>.at_least_2`, `<id>.region.100.card`, ..., `<id>.region.111.card`.
- `mode = bounds`: `<id>.inter_min`, `<id>.inter_max`, `<id>.union_min`, `<id>.union_max`, `<id>.neither_min`, `<id>.neither_max`.

**Ví dụ Tự chạy (MWE) & Kết quả PDF Dự kiến:**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

% Bài toán 45 học sinh lớp 10A với 3 môn Toán (T), Lý (L), Hóa (H)
\SetVennCount{Lop10A}[ mode = exact, universe = 45, sets = { T, L, H },
  counts = { T:25, L:22, H:18, T&L:10, T&H:8, L&H:6, T&L&H:3 } ]

% Cực trị Fréchet khi |U|=45, |A|=20, |B|=15 (cận dưới giao không bị âm!)
\SetVennCount{Bounds}[ mode = bounds, universe = 45, sets = { A, B },
  counts = { A:20, B:15 } ]

\begin{document}
Học sinh thích ít nhất 1 môn: \SetVal{Lop10A.union_card}; không thích môn nào: \SetVal{Lop10A.neither_card}.\\
Cận Fréchet cho $|A \cap B|$: từ \SetVal{Bounds.inter_min} đến \SetVal{Bounds.inter_max}.
\end{document}
```
*Kết quả đối chiếu:* `Lop10A.union_card = 44`, `Lop10A.neither_card = 1`, `Bounds.inter_min = 0` (đã chặn $\max(0, 20+15-45) = 0$), `Bounds.inter_max = 15`.

> [!WARNING]
> Trong `mode = exact`, nếu số liệu nhập vào mâu thuẫn dẫn tới bất kỳ miền nguyên tử nào có giá trị âm, gói sẽ phát lỗi `inconsistent-venn-counts` và hủy giao dịch (`Fail-Before-Commit`).
