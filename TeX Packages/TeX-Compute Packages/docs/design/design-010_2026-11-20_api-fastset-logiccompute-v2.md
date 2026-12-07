# `fastSet` (v2.0) — Đặc Tả API & Cẩm Nang Toàn Diện Tập Hợp, Trục Số Thực & Logic Mệnh Đề LaTeX

> **Thẻ Tóm Tắt Nhanh (Executive Card)** · Phiên bản đặc tả: `v2.0 (Master Specification)` · `schema_version = 2` · `20/11/2026`
>
> * **Định danh gói:** `fastset` (Lõi đại số khoảng thực tôpô chính xác, tập hữu hạn & AST logic thuần `expl3`) $\cdot$ tự động tích hợp `fastset-table-driver` (bảng chân trị, lời giải tự luận SGK, khảo thí 2025+) và `fastset-tikz-driver` (Trục số thực chuẩn SGK, Chồng trục gióng dọc, Biểu đồ Ven 2–3 tập, Biểu đồ Hasse, Lưới Đề-các, Bìa Karnaugh & Theme Engine 3 tầng độc lập).
> * **Phạm vi bao phủ (35 lệnh chuẩn hóa):** Trọn vẹn **Tập hợp số & Trục số** (Lớp 6–7), **Mệnh đề, Lượng từ $\forall/\exists$, Phép toán Tập hợp trên $\mathbb{R}$, Bài toán khoảng chứa tham số $m$, Biểu đồ Ven thực tế** (Lớp 10 GDPT 2018), **Toán Rời rạc mở rộng** (Tập lũy thừa $\mathcal{P}(A)$, Tích Đề-các, DNF/CNF, Suy diễn logic, Bìa Karnaugh), và **Khảo thí Quốc gia THPT 2025+** (Phần II Đúng/Sai & Phần III Trả lời ngắn $\le 4$ ô).
> * **Triết lý thiết kế:** **100% Targeted/Pure Key-Value (`kebab-case`)** $\cdot$ **Một ID đối tượng bất biến (Lazy Auto-Analyze)** $\cdot$ **Truy xuất Dot-Notation** $\cdot$ **Độc lập hoàn toàn (Zero External Package Dependency)**.

**Ví dụ 6 dòng chạy trọn vẹn từ khai báo khoảng thực, tính giao–hợp đến vẽ 3 trục số gióng thẳng hàng:**

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastset}
\begin{document}
\SetReal{A}[expr={(-inf; 3]}]
\SetReal{B}[expr={(1; 7)}]
\SetEval{AB}[expr={A \cap B}]
\SetTikzCompareLines[theme=sgk-vietnam, labels={A, B, A \cap B}]{A, B, AB}
Kết quả: $A \cap B = \SetPrint{AB.tex}$ (có $\SetVal{AB.integer_count}$ số nguyên).
\end{document}
```

---

## MỤC LỤC ĐIỀU HƯỚNG 2 CẤP

- [Phần 1. Khởi động trong 60 giây & Bản đồ Toàn cảnh](#phan-1)
  - [1.1. Quy tắc cú pháp, Định danh & Hợp đồng lỗi](#muc-1-1)
  - [1.2. Sơ đồ luồng làm việc thống nhất](#muc-1-2)
  - [1.3. Chọn nhanh lệnh theo 14 tình huống sư phạm & đề thi](#muc-1-3)
  - [1.4. Master Cheat Sheet — Bảng tra cứu toàn bộ 35 lệnh](#muc-1-4)
- [Phần 2. Từ điển API Người dùng Toàn diện (6 Nhóm chức năng)](#phan-2)
  - [2.1. Nhóm 1 — Tập hợp Số thực, Khoảng & Bài toán Tham số $m$ (5 lệnh)](#nhom-1)
  - [2.2. Nhóm 2 — Tập hợp Hữu hạn, Tập Lũy thừa, Tích Đề-các & Biểu đồ Ven (5 lệnh)](#nhom-2)
  - [2.3. Nhóm 3 — Logic Mệnh đề, Quy luật Suy diễn, Lượng từ & Bìa Karnaugh (5 lệnh)](#nhom-3)
  - [2.4. Nhóm 4 — Truy xuất Thuộc tính Dot-Notation & Lược đồ Dữ liệu (3 lệnh)](#nhom-4)
  - [2.5. Nhóm 5 — Trình bày Sư phạm SGK, Lời giải Tự luận & Khảo thí THPT 2025+ (8 lệnh)](#nhom-5)
  - [2.6. Nhóm 6 — Động cơ Đồ họa TikZ Độc lập & Theme Engine 3 Tầng (9 lệnh)](#nhom-6)
- [Phần 3. Bộ 4 Kịch bản Thực chiến Hoàn chỉnh (Có Bảng Đối chiếu Kết quả)](#phan-3)
  - [3.1. Kịch bản 1 — Phép toán Khoảng thực, Chồng 3 Trục số & Khảo thí THPT 2025+](#mwe-1)
  - [3.2. Kịch bản 2 — Bài toán Khoảng chứa Tham số $m$ (Toán 10 Vận dụng cao)](#mwe-2)
  - [3.3. Kịch bản 3 — Bài toán Thực tế Biểu đồ Ven 3 Tập hợp & Tập Lũy thừa $\mathcal{P}(A)$](#mwe-3)
  - [3.4. Kịch bản 4 — Bảng Chân trị, Tương đương De Morgan, Phản đảo & Phủ định Lượng từ](#mwe-4)
- [Phần 4. Đặc tả Kiến trúc & Triển khai Lõi (Dành cho Maintainer)](#phan-4)
  - [4.1. Kiến trúc 7 lớp (7-Layer DAG) & Động cơ Đầu mút Tôpô Chính xác](#muc-4-1)
  - [4.2. Cấu trúc Dữ liệu Nội bộ, Bộ Giải Tham số $m$ & Thuật toán Rank Trục số](#muc-4-2)
  - [4.3. Bảng Ánh xạ Đầy đủ 35 Lệnh Người dùng $\leftrightarrow$ Hàm Lõi `expl3`](#muc-4-3)
  - [4.4. Lộ trình Triển khai 5 Pha, Tiêu chí Nghiệm thu & Chuyển đổi từ v1.0](#muc-4-4)

---

<a id="phan-1"></a>
## Phần 1. Khởi động trong 60 giây & Bản đồ Toàn cảnh

<a id="muc-1-1"></a>
### 1.1. Quy tắc cú pháp, Định danh & Hợp đồng lỗi

1. **Một chuẩn cú pháp duy nhất (Dual-Entry Key-Value, 100% `kebab-case`):**
   - Mọi lệnh thao tác đối tượng đều hỗ trợ song song hai dạng tương đương 100%:
     - *Targeted Key-Value (khuyên dùng):* `\SetCmd{<id>}[ key-1 = val-1, key-2 = val-2 ]` (và `\LogicCmd{<id>}[ ... ]` cho phân hệ Logic).
     - *Pure Key-Value:* `\SetCmd[ id = <id>, key-1 = val-1, key-2 = val-2 ]`.
   - Với lệnh truy xuất (`\SetVal`, `\SetPrint`, `\SetGet`), đích là đường dẫn `{id.prop}` hoặc `[id=id.prop]`. Các lệnh cấu hình toàn cục (`\SetTikzSet[...]`) chỉ nhận `[...]`.
   - Có thể bỏ hoàn toàn ngoặc vuông `[...]` khi dùng mọi giá trị mặc định. Biểu thức hoặc danh sách chứa dấu phẩy phải bọc trong ngoặc nhọn `{...}`. Xóa bỏ hoàn toàn đối số vị trí nhiều ngoặc nhọn `{...}{...}{...}` và ngoặc vuông treo cuối `[\macro]`.

2. **Một ID đối tượng bất biến & Phân tích lười (Single Object ID & Lazy Cache):**
   - Khai báo tập hợp hoặc mệnh đề một lần duy nhất (`\SetReal{A}`, `\SetFinite{S}`, `\SetVennCount{V}`, `\LogicExpr{E}`). Mọi thuộc tính phái sinh (dạng chuẩn tắc hợp rời rạc, tập số nguyên nằm trong khoảng, lực lượng $n(A)$, bảng chân trị, DNF/CNF) tự động tính theo nhu cầu và lưu đệm ngay bên trong đối tượng.
   - Các phép toán mới ghi vào ID đích tường minh (`\SetEval{AB}[expr={A \cap B}]` hoặc `into = <res-id>`).

3. **Độ chính xác Tôpô Biên, Định danh & Hợp đồng Lỗi:**
   - **Tôpô đầu mút tuyệt đối:** Phân biệt rạch ròi mút đóng `[ ]` và mút mở `( )`, vô cực $-\infty, +\infty$, tập đơn tử $\{a\} = [a; a]$ và tập rỗng $\varnothing$. Biểu thức đầu mút hỗ trợ số nguyên, phân số tối giản (`-5/3`) và căn bậc hai (`sqrt(2)`, `1 - sqrt(3)`) so sánh chính xác, tuyệt đối không gộp sai tại biên (như $(-\infty; 3] \cap [3; +\infty) = \{3\}$ so với $(-\infty; 3) \cap [3; +\infty) = \varnothing$).
   - **Quy ước Định danh & Lỗi (Fail-Before-Commit):** ID tuân theo `[A-Za-z][A-Za-z0-9_-]*` (phân biệt hoa–thường), dùng chung sổ đăng ký toàn phiên. Trùng ID, khóa lạ, thiếu khóa bắt buộc hoặc dữ kiện Ven mâu thuẫn (sinh miền có số phần tử âm) đều báo lỗi và **dừng trước khi ghi sổ đăng ký**. Tập rỗng $\varnothing$, vô nghiệm tham số $m$, hay mệnh đề mâu thuẫn (`contradiction`) là **dữ liệu hợp lệ** kèm mã `status` tường minh.

---

<a id="muc-1-2"></a>
### 1.2. Sơ đồ luồng làm việc thống nhất

```mermaid
flowchart LR
    Init["1. KHỞI TẠO ĐỐI TƯỢNG<br/>Khoảng thực: \SetReal, \SetParamInterval<br/>Hữu hạn & Ven: \SetFinite, \SetVenn, \SetVennCount<br/>Logic: \LogicExpr, \LogicQuantifier"] --> Ops["2. PHÉP TOÁN & SUY LUẬN<br/>Tập hợp: \SetEval, \SetParamCondition, \SetRelation<br/>Cấu trúc: \SetPowerSet, \SetCartesian<br/>Logic: \LogicEquiv, \LogicTransform, \LogicKarnaugh"]
    Init --> Out1["3. TRUY XUẤT, SƯ PHẠM & ĐỀ THI<br/>\SetVal, \SetPrint, \SetGet<br/>Lời giải từng bước, Báo cáo Ven, Bảng chân trị<br/>Đúng/Sai & Trả lời ngắn 2025+"]
    Ops --> Out1
    Init --> Out2["4. ĐỒ HỌA TIKZ & THEME 3 TẦNG<br/>Trục số thực SGK, Chồng nhiều trục,<br/>Biểu đồ Ven 2-3 tập, Hasse, Đề-các, Karnaugh"]
    Ops --> Out2
```

---

<a id="muc-1-3"></a>
### 1.3. Chọn nhanh lệnh theo 14 tình huống sư phạm & đề thi

| # | Nhu cầu thực tế của Giáo viên khi soạn giáo án / đề thi | Tổ hợp Lệnh Khuyên Dùng | Nhóm |
|---:|---|---|---|
| 1 | Khai báo các khoảng/đoạn trên $\mathbb{R}$ và tính biểu thức $(A \cap B) \setminus C$, $C_{\mathbb{R}} A$ | `\SetReal{A}[expr={(-inf;3]}]` $\to$ `\SetEval{R}[expr={(A \cap B) \setminus C}]` | 1 |
| 2 | Đếm số lượng, liệt kê và tính tổng các **số nguyên $x \in \mathbb{Z}$** thuộc một khoảng hoặc tập nghiệm | `\SetEval{AB}[expr={A \cap B}]` $\to$ `\SetVal{AB.integer_count}`, `\SetPrint{AB.integers}` | 1 & 4 |
| 3 | Giải bài toán **tìm tham số $m$** để $A \cap B = \varnothing$, $A \cap B \neq \varnothing$, $A \subset B$, hay $A \cap B$ có $k$ số nguyên | `\SetParamInterval{Am}[expr={[m-1; m+3]}]` $\to$ `\SetParamCondition{pm}[cond={B \subset Am}]` | 1 |
| 4 | Vẽ trục số thực chuẩn SGK Việt Nam (ngoặc `[ ] ( )` + gạch bỏ `///`) hoặc kiểu chấm `● ○` | `\SetTikzNumberLine{AB}[theme=sgk-vietnam, bracket-style=vn]` | 6 |
| 5 | Vẽ chồng 3 trục số $A$, $B$, $A \cap B$ có nét đứt gióng thẳng hàng tại mọi đầu mút (kèm Beamer) | `\SetTikzCompareLines[labels={A, B, A \cap B}]{A, B, AB}` | 6 |
| 6 | Khai báo tập hữu hạn bằng liệt kê hoặc tính chất đặc trưng (ước, bội, số nguyên tố, BPT nguyên) | `\SetFinite{S}[rule={x in Z : -2 <= x <= 6 and x mod 2 = 0}]` | 2 |
| 7 | Liệt kê tập lũy thừa $\mathcal{P}(A)$ (hoặc tập con $k$ phần tử) và vẽ sơ đồ bao hàm Hasse | `\SetPowerSet{P}[of=S]` $\to$ `\SetTikzHasse{P}` | 2 & 6 |
| 8 | Giải bài toán thực tế Biểu đồ Ven 2–3 tập cho số lượng học sinh thích môn học (Toán 10) | `\SetVennCount{L10A}[universe=45, counts={T:25, L:20, H:18, T&L:10, ...}]` | 2 & 5 |
| 9 | Vẽ Biểu đồ Ven 2–3 tập tự tô sáng miền $(A \cup B) \setminus C$ và điền sẵn số lượng / phần tử | `\SetTikzVenn{L10A}[shade={(T \cup L) \setminus H}, mode=counts]` | 6 |
| 10 | Dựng bảng chân trị từng cột (ký hiệu `Đ`/`S`), phân loại Hằng đúng / Mâu thuẫn & xuất DNF/CNF | `\LogicExpr{E1}[expr={(P => Q) <=> (~Q => ~P)}]` $\to$ `\LogicPrintTruthTable{E1}` | 3 & 5 |
| 11 | Kiểm tra hai mệnh đề có tương đương logic (De Morgan) hay quy tắc suy diễn có hợp lệ không | `\LogicEquiv{eq1}[lhs={~(P /\ Q)}, rhs={~P \/ ~Q}]` | 3 |
| 12 | Tự động tạo mệnh đề đảo, phản, phản đảo và **phủ định mệnh đề chứa lượng từ $\forall, \exists$** | `\LogicQuantifier{q1}[quant=forall, var=x, domain={1,2,3,4}, pred={x^2-5*x+6 != 0}]` | 3 & 5 |
| 13 | Lập và vẽ Bìa Karnaugh 2–4 biến kèm khoanh nhóm rút gọn biểu thức Boolean tối thiểu | `\LogicKarnaugh{km1}[expr={...}]` $\to$ `\LogicTikzKarnaugh{km1}` | 3 & 6 |
| 14 | Tự động sinh Câu Đúng/Sai 4 mức (Phần II) & Đáp án Trả lời ngắn $\le 4$ ô (Phần III THPT 2025+) | `\SetBuildTrueFalse{L10A}[into=tf1]` $\to$ `\SetFormatShortAnswer{pm.integer_count}` | 5 |

---

<a id="muc-1-4"></a>
### 1.4. Master Cheat Sheet — Bảng tra cứu toàn bộ 35 lệnh

| Nhóm | Lệnh API | Cú pháp chuẩn hóa (Targeted Key-Value) | Công dụng tóm tắt |
| :--- | :--- | :--- | :--- |
| **1. Khoảng thực** | [`\SetReal`](#cmd-setreal) | `\SetReal{A}[expr={(-inf; 3] \cup {5}}]` | Khai báo tập con của $\mathbb{R}$ (khoảng, đoạn, đơn tử, hợp rời rạc chuẩn tắc). |
| **& Tham số $m$** | [`\SetEval`](#cmd-seteval) | `\SetEval{R}[expr={(A \cap B) \setminus C}]` | Tính biểu thức đại số tập hợp tổng hợp ($\cap, \cup, \setminus, \Delta, C_{\mathbb{R}}$). |
| *(5 lệnh)* | [`\SetParamInterval`](#cmd-setparaminterval) | `\SetParamInterval{Am}[param=m, expr={[m-1; m+3]}]` | Khai báo khoảng/đoạn chứa tham số $m$ (tự lưu điều kiện khác rỗng). |
| | [`\SetParamCondition`](#cmd-setparamcondition) | `\SetParamCondition{pm}[cond={Am \cap B = empty}]` | Giải tập giá trị $m$ cho quan hệ rỗng, khác rỗng, tập con, độ dài, số nguyên. |
| | [`\SetRelation`](#cmd-setrelation) | `\SetRelation{rel}[type=subset \| equal \| disjoint \| member, ...]` | Kiểm tra $A \subset B$, $A = B$, $A \cap B = \varnothing$, $x \in A$ kèm phần tử phản ví dụ. |
| **2. Hữu hạn** | [`\SetFinite`](#cmd-setfinite) | `\SetFinite{S}[elements={1,2,3}]` \| `[rule={...}]` | Khai báo tập hữu hạn bằng liệt kê hoặc tính chất đặc trưng (Set-Builder). |
| **& Ven** | [`\SetPowerSet`](#cmd-setpowerset) | `\SetPowerSet{P}[of=S, size=all \| 2]` | Sinh tập lũy thừa $\mathcal{P}(A)$ ($2^n$ tập con) hoặc họ tập con $k$ phần tử. |
| *(5 lệnh)* | [`\SetCartesian`](#cmd-setcartesian) | `\SetCartesian{AB}[first=A, second=B, relation={...}]` | Tính tích Đề-các $A \times B$ và kiểm định tính chất quan hệ nhị phân. |
| | [`\SetVenn`](#cmd-setvenn) | `\SetVenn{V}[sets={A, B} \| {A, B, C}]` | Phân hoạch 4 hoặc 8 miền nguyên tử Ven từ các tập hữu hạn đã khai báo. |
| | [`\SetVennCount`](#cmd-setvenncount) | `\SetVennCount{V}[universe=45, counts={T:25, L:20, ...}]` | Giải bài toán đếm Biểu đồ Ven 2–3 tập từ số liệu thực tế (tìm mọi miền). |
| **3. Logic &** | [`\LogicExpr`](#cmd-logicexpr) | `\LogicExpr{E}[expr={(P => Q) <=> (~Q => ~P)}]` | Phân tích biểu thức logic (1–4 biến), bảng chân trị, phân loại, DNF/CNF. |
| **Lượng từ** | [`\LogicEquiv`](#cmd-logicequiv) | `\LogicEquiv{eq}[lhs={...}, rhs={...}]` \| `[premises={...}, conclusion={...}]` | Kiểm chứng tương đương logic & tính hợp lệ của quy tắc suy diễn. |
| *(5 lệnh)* | [`\LogicTransform`](#cmd-logictransform) | `\LogicTransform{E}[op=negate \| converse \| inverse \| contrapositive, into=E2]` | Sinh mệnh đề phủ định, đảo, phản, phản đảo & rút gọn De Morgan. |
| | [`\LogicQuantifier`](#cmd-logicquantifier) | `\LogicQuantifier{q}[quant=forall \| exists, var=x, domain={...}, pred={...}]` | Phân tích mệnh đề chứa lượng từ $\forall/\exists$, sinh phủ định & tìm phản ví dụ. |
| | [`\LogicKarnaugh`](#cmd-logickarnaugh) | `\LogicKarnaugh{km}[expr={...}]` \| `[vars={A,B,C}, minterms={...}]` | Lập bảng Karnaugh 2–4 biến & rút gọn biểu thức Boolean tối thiểu. |
| **4. Truy xuất** | [`\SetVal`](#cmd-setval) | `\SetVal{id.prop}` | Đọc giá trị thô (Fully Expandable trong `\edef`, `\fpeval`, TikZ). |
| *(3 lệnh)* | [`\SetPrint`](#cmd-setprint) | `\SetPrint{id.prop}[fmt=auto \| tex \| interval \| set \| raw]` | In kết quả định dạng toán học chuẩn SGK (khoảng, tập hợp, chân trị). |
| | [`\SetGet`](#cmd-setget) | `\SetGet{id.prop}[into=\macro]` | Gán bản sao giá trị thô vào macro cục bộ để tái sử dụng. |
| **5. Sư phạm** | [`\SetPrintSteps`](#cmd-setprintsteps) | `\SetPrintSteps{id}[style=textbook \| compact]` | Xuất lời giải từng bước cho phép toán khoảng, đếm số nguyên & tham số $m$. |
| **& Khảo thí** | [`\SetPrintVennReport`](#cmd-setprintvennreport) | `\SetPrintVennReport{V}[show-formula=true, show-table=true]` | Xuất lời giải bài toán thực tế Biểu đồ Ven 2–3 tập chuẩn SGK 10. |
| *(8 lệnh)* | [`\SetPrintElements`](#cmd-setprintelements) | `\SetPrintElements{id}[sep=semicolon, max-items=all]` | In danh sách phần tử tập hữu hạn, tập con $\mathcal{P}(A)$ hoặc cặp $A \times B$. |
| | [`\LogicPrintTruthTable`](#cmd-logicprinttruthtable) | `\LogicPrintTruthTable{E}[labels={Đ,S}, show-subexprs=true]` | Dựng bảng chân trị nhiều cột, tô nổi cột kết quả & hàng phản ví dụ. |
| | [`\LogicExplain`](#cmd-logicexplain) | `\LogicExplain{id}[style=textbook \| compact]` | Xuất lời giải tiếng Việt cho phủ định lượng từ, đảo/phản đảo & suy diễn. |
| | [`\SetBuildTrueFalse`](#cmd-setbuildtruefalse) | `\SetBuildTrueFalse{id}[seed=0, into=tf]` | Sinh 4 mệnh đề Đúng/Sai THPT 2025+ (`NB`, `TH`, `VD`, `VDC`) có kiểm chứng. |
| | [`\SetPrintTrueFalseItems`](#cmd-setprinttruefalseitems) | `\SetPrintTrueFalseItems{tf}[mode=student \| key \| solution]` | In 4 ý a)–d) cho bản đề học sinh, bảng đáp án hoặc lời giải giáo viên. |
| | [`\SetFormatShortAnswer`](#cmd-setformatshortanswer) | `\SetFormatShortAnswer{id.prop}[decimals=auto, decimal-mark=comma]` | Chuẩn hóa đáp án số vào tối đa 4 ô ký tự (kiểm tra chặt tràn ô). |
| **6. Đồ họa** | [`\SetTikzSet`](#cmd-settikzset) | `\SetTikzSet[theme=sgk-vietnam, bracket-style=vn, ...]` | Đặt chủ đề và ghi đè style TikZ cho phạm vi nhóm TeX hiện hành. |
| **TikZ** | [`\SetTikzDefineStyle`](#cmd-settikzdefinestyle) | `\SetTikzDefineStyle{Name}[preset=exam-bw, ...]` | Đăng ký kiểu vẽ cá nhân có tên dựa trên Theme Engine 3 tầng. |
| *(9 lệnh)* | [`\SetTikzNumberLine`](#cmd-settikznumberline) | `\SetTikzNumberLine{A}[width=8cm, bracket-style=vn, shade-excluded=true]` | Vẽ trục số thực chuẩn SGK Việt Nam (ngoặc + gạch chéo `///`) hoặc chấm `● ○`. |
| | [`\SetTikzCompareLines`](#cmd-settikzcomparelines) | `\SetTikzCompareLines[labels={A, B, A \cap B}, step=all]{A, B, AB}` | Vẽ chồng 2–4 trục số gióng thẳng đứng qua các mút (hỗ trợ Beamer overlay). |
| | [`\SetTikzVenn`](#cmd-settikzvenn) | `\SetTikzVenn{V}[mode=counts \| elements, shade={A \setminus B}]` | Vẽ Biểu đồ Ven 2–3 tập tự tô sáng biểu thức miền & điền dữ liệu vào từng vùng. |
| | [`\SetTikzHasse`](#cmd-settikzhasse) | `\SetTikzHasse{P}[orientation=up, width=7cm]` | Vẽ sơ đồ bao hàm tập con (Biểu đồ Hasse cho $\mathcal{P}(A)$ / quan hệ thứ tự). |
| | [`\SetTikzCartesian`](#cmd-settikzcartesian) | `\SetTikzCartesian{AB}[show-relation=true, cell-size=7mm]` | Vẽ lưới tích Đề-các $A \times B$ kèm đánh dấu cặp thuộc quan hệ. |
| | [`\LogicTikzKarnaugh`](#cmd-logictikzkarnaugh) | `\LogicTikzKarnaugh{km}[show-groups=true, cell-size=9mm]` | Vẽ Bìa Karnaugh 2–4 biến kèm khoanh vòng màu/nét các nhóm rút gọn. |
| | [`\SetTikzExportCoords`](#cmd-settikzexportcoords) | `\SetTikzExportCoords{id}[prefix=x]` | Xuất tọa độ đầu mút trục số hoặc tâm vòng Ven sang `\coordinate` TikZ thuần. |

---

<a id="phan-2"></a>
## Phần 2. Từ điển API Người dùng Toàn diện (6 Nhóm chức năng)

---

<a id="nhom-1"></a>
### 2.1. Nhóm 1 — Tập hợp Số thực, Khoảng & Bài toán Tham số $m$ (5 lệnh)

<a id="cmd-setreal"></a>
#### 1. `\SetReal` — Khai báo Tập con Chuẩn tắc của $\mathbb{R}$
* **Mục đích:** Khai báo một khoảng, đoạn, nửa khoảng, tập đơn tử $\{a\}$, tập rỗng `empty`, toàn bộ $\mathbb{R}$ (`R`) hoặc hợp hữu hạn các khoảng bất kỳ; hệ thống tự động chuẩn hóa thành hợp rời rạc tăng dần từ trái sang phải.
* **Cú pháp chuẩn:**
  ```latex
  \SetReal{<id>}[ expr = {<interval-expr>}, <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID | Bắt buộc trong dạng khóa | Thay vị trí `{<id>}`. |
| `expr` | Biểu thức khoảng thực | Bắt buộc | Hỗ trợ `(a;b)`, `[a;b]`, `[a;b)`, `(a;b]`, `{a}`, `empty`, `R`, `-inf`, `+inf`, phép hợp `\cup` / `U`, đầu mút phân số (`-5/3`) và căn bậc hai (`sqrt(2)`). Chấp nhận cả `;` và `,` làm dấu tách mút. |
| `sep` | `semicolon`, `comma` | `semicolon` | Ký hiệu ngăn cách hai đầu mút khi in (`(1; 3]` chuẩn Việt Nam hoặc `(1, 3]` chuẩn quốc tế). |
| `label` | Chuỗi LaTeX | ID | Tên hiển thị của tập hợp khi in lời giải và vẽ trục số. |

* **Ví dụ ngắn:**
  ```latex
  \SetReal{A}[expr={(-inf; 3]}]
  \SetReal{C}[expr={[-2; 0) \cup {1} \cup [sqrt(2); +inf)}]
  ```

---

<a id="cmd-seteval"></a>
#### 2. `\SetEval` — Tính Biểu thức Đại số Tập hợp Tổng hợp
* **Mục đích:** Thực hiện đồng thời và lồng ghép tùy ý mọi phép toán tập hợp ($\cap$, $\cup$, $\setminus$, hiệu đối xứng $\Delta$, phần bù $C_{\mathbb{R}} A$ hoặc $C_U A$) trên các tập thực `\SetReal` hoặc các tập hữu hạn `\SetFinite`.
* **Cú pháp chuẩn:**
  ```latex
  \SetEval{<new-id>}[ expr = { (A \cap B) \setminus C }, universe = <U> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID kết quả mới | Bắt buộc | Tên tập hợp kết quả được đăng ký. |
| `expr` | Biểu thức tập hợp | Bắt buộc | Hỗ trợ `\cap` / `and`, `\cup` / `or`, `\setminus` / `-`, `\Delta` / `xor`, `C(A)` / `~A` (phần bù) và dấu ngoặc `(...)`. Không trộn tập thực với tập hữu hạn chứa chuỗi ký tự. |
| `universe` | ID tập vũ trụ | `R` (cho tập thực) | Tập vũ trụ $U$ khi lấy phần bù $C_U A$ trên tập hữu hạn. |
| `label` | Chuỗi LaTeX | Biểu thức `expr` | Nhãn hiển thị mặc định khi vẽ trục số. |

* **Ví dụ ngắn:**
  ```latex
  \SetEval{AB}[expr={A \cap B}]
  \SetEval{BuA}[expr={C(A)}]
  \SetEval{TongHop}[expr={(A \cup B) \setminus C}]
  ```

---

<a id="cmd-setparaminterval"></a>
#### 3. `\SetParamInterval` — Khai báo Khoảng chứa Tham số $m$
* **Mục đích:** Khai báo một khoảng/đoạn/nửa khoảng có hai đầu mút là biểu thức tuyến tính theo tham số $m$ (ví dụ $[m-1; 2m+3)$), tự động ghi nhận điều kiện tồn tại khác rỗng ($a(m) < b(m)$ hoặc $a(m) \le b(m)$).
* **Cú pháp chuẩn:**
  ```latex
  \SetParamInterval{<id>}[ param = m, expr = { [m - 1; m + 3] }, require-nonempty = true ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `param` (tên tham số, mặc định `m`), `expr` (khoảng chứa biểu thức tuyến tính theo `param`), `require-nonempty` (Boolean, mặc định `true` — tự cộng ràng buộc tập hợp đã cho phải khác rỗng khi giải điều kiện).

---

<a id="cmd-setparamcondition"></a>
#### 4. `\SetParamCondition` — Giải Điều kiện Tham số $m$ cho Bài toán Khoảng (Toán 10)
* **Mục đích:** Giải chính xác tập giá trị của tham số $m$ (trả về đối tượng `\SetReal` hoàn chỉnh!) thỏa mãn các điều kiện kinh điển trong đề thi THPT: giao rỗng, giao khác rỗng, quan hệ tập con, hợp thành một khoảng duy nhất, độ dài giao bằng $L$ hoặc giao chứa đúng $k$ số nguyên.
* **Cú pháp chuẩn:**
  ```latex
  \SetParamCondition{<res-id>}[ cond = { Am \cap B = empty }, domain-m = {[-5; 10]} ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID kết quả | Bắt buộc | Tên tập nghiệm $m$ (kế thừa mọi thuộc tính của `\SetReal`, vẽ được trục số và đếm số nguyên $m$!). |
| `cond` | Điều kiện quan hệ | Bắt buộc | Hỗ trợ: `A \cap B = empty`, `A \cap B != empty`, `A \subset B`, `B \subset A`, `is-interval(A \cup B)`, `length(A \cap B) = L`, `int-count(A \cap B) = k`. |
| `domain-m` | Biểu thức khoảng thực | `R` | Giới hạn miền xét của tham số $m$ (ví dụ `{[-5; 10]}` để đếm số giá trị nguyên của $m$). |

* **Ví dụ ngắn:**
  ```latex
  \SetParamInterval{Am}[param=m, expr={[m - 1; m + 3]}]
  \SetReal{B}[expr={(2; 5]}]
  \SetParamCondition{mSub}[cond={B \subset Am}]
  $B \subset A \iff m \in \SetPrint{mSub.tex}$. % Kết quả: [2; 3]
  ```

---

<a id="cmd-setrelation"></a>
#### 5. `\SetRelation` — Kiểm tra Quan hệ Tập hợp & Trích xuất Phản ví dụ
* **Mục đích:** Kiểm tra chính xác quan hệ tập con ($A \subset B$), bằng nhau ($A = B$), rời nhau ($A \cap B = \varnothing$) hoặc thuộc tập ($x \in A$), và tự động xuất một phần tử phản ví dụ (witness) nếu khẳng định sai.
* **Cú pháp chuẩn:**
  ```latex
  \SetRelation{<res-id>}[ type = subset | equal | disjoint | member, first = <A|x>, second = <B> ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `type` (`subset`, `proper-subset`, `equal`, `disjoint`, `member`), `first`, `second`.

---

<a id="nhom-2"></a>
### 2.2. Nhóm 2 — Tập hợp Hữu hạn, Tập Lũy thừa, Tích Đề-các & Biểu đồ Ven (5 lệnh)

<a id="cmd-setfinite"></a>
#### 1. `\SetFinite` — Khai báo Tập Hữu hạn (Liệt kê hoặc Tính chất Đặc trưng)
* **Mục đích:** Khai báo tập hợp hữu hạn các số hoặc ký hiệu bằng cách liệt kê trực tiếp (tự động khử trùng lặp và sắp xếp) hoặc bằng **quy tắc đặc trưng (Set-Builder)** sinh phần tử tự động từ số học nguyên.
* **Cú pháp chuẩn:**
  ```latex
  \SetFinite{<id>}[ elements = {1, 2, 3, 4, 5}, <keys> ]
  \SetFinite{<id>}[ rule = { x in Z : -3 < x <= 5 and x mod 2 = 0 } ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID | Bắt buộc | Tên tập hữu hạn. |
| `elements` | Danh sách phần tử | — | Liệt kê phần tử số hoặc chuỗi (`{An, Bình, Chi}`); dùng đúng 1 trong `elements` hoặc `rule`. |
| `rule` | Biểu thức Set-Builder | — | Hỗ trợ miền `x in N`, `x in N*`, `x in Z`, bất đẳng thức biên, phép chia hết (`x mod k = r`, `x | 12` là ước của $12$, `prime(x)` là số nguyên tố) và phương trình bậc 1–2. |
| `sort` | `auto`, `asc`, `input` | `auto` | Sắp xếp tăng dần cho tập số, giữ thứ tự khai báo cho tập ký hiệu. |
| `label` | Chuỗi LaTeX | ID | Nhãn hiển thị của tập hợp. |

* **Ví dụ ngắn:**
  ```latex
  \SetFinite{Uoc12}[rule={x in N* : x | 12}] % {1; 2; 3; 4; 6; 12}
  \SetFinite{NgTo}[rule={x in N : x <= 15 and prime(x)}] % {2; 3; 5; 7; 11; 13}
  ```

---

<a id="cmd-setpowerset"></a>
#### 2. `\SetPowerSet` — Tập Lũy thừa $\mathcal{P}(A)$ & Họ Tập con $k$ Phần tử
* **Mục đích:** Liệt kê toàn bộ $2^n$ tập con của tập hữu hạn $A$ ($n \le 6$ để liệt kê tường minh; $n$ bất kỳ cho đếm số lượng $2^n$ trên `BigInt`) hoặc lọc riêng các tập con có đúng $k$ phần tử.
* **Cú pháp chuẩn:**
  ```latex
  \SetPowerSet{<id>}[ of = <S>, size = all | <k>, proper-only = false ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `of` (ID tập hữu hạn nguồn), `size` (`all` hoặc số nguyên $0 \le k \le n$), `proper-only` (bỏ chính tập $A$).

---

<a id="cmd-setcartesian"></a>
#### 3. `\SetCartesian` — Tích Đề-các $A \times B$ & Quan hệ Nhị phân
* **Mục đích:** Tạo tập các cặp có thứ tự $(a, b) \in A \times B$ và tùy chọn lọc ra một quan hệ nhị phân $R \subseteq A \times B$; khi $A = B$, tự động kiểm tra 4 tính chất nền tảng: **phản xạ, đối xứng, phản đối xứng, bắc cầu** (phân loại quan hệ tương đương / quan hệ thứ tự).
* **Cú pháp chuẩn:**
  ```latex
  \SetCartesian{<id>}[ first = <A>, second = <B>, relation = { a | b } ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `first`, `second`, `relation` (điều kiện lọc cặp `(a, b)`, ví dụ `{a <= b}`, `{a | b}`, `{(a - b) mod 3 = 0}`).

---

<a id="cmd-setvenn"></a>
#### 4. `\SetVenn` — Phân tích Biểu đồ Ven 2–3 Tập từ Phần tử Thực tế
* **Mục đích:** Nhận 2 hoặc 3 tập hữu hạn đã khai báo (kèm tập vũ trụ `universe=` tùy chọn), tự động phân hoạch thành $4$ hoặc $8$ miền nguyên tử rời rạc (lưu cả danh sách phần tử lẫn lực lượng từng miền) và kiểm chứng công thức Bao hàm – Loại trừ.
* **Cú pháp chuẩn:**
  ```latex
  \SetVenn{<id>}[ sets = {A, B, C}, universe = <U> ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `sets` (2 hoặc 3 ID tập `\SetFinite`), `universe` (tập vũ trụ $U$ tùy chọn để xác định phần tử nằm ngoài cả 2–3 tập).

---

<a id="cmd-setvenncount"></a>
#### 5. `\SetVennCount` — Giải Bài toán Đếm Biểu đồ Ven 2–3 Tập (Toán 10 Thực tế)
* **Mục đích:** Giải tự động bài toán đếm kinh điển trong SGK Toán 10 (không cần liệt kê tên phần tử): nhận tổng lực lượng $n(U)$ và các số liệu thành phần (`T:25`, `T&L:10`, `only-T:12`, `neither:3`...), giải hệ tuyến tính xác định chính xác lực lượng toàn bộ $4$ hoặc $8$ miền nguyên tử Ven.
* **Cú pháp chuẩn:**
  ```latex
  \SetVennCount{<id>}[
    universe = 45,
    sets     = {T, L, H},
    labels   = {T={Toán}, L={Lý}, H={Hóa}},
    counts   = {T:25, L:20, H:18, T&L:10, L&H:8, T&H:7, T&L&H:4}
  ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `universe` (tổng số phần tử $n(U)$, có thể để `auto` nếu cho `neither`), `sets` (2 hoặc 3 tên ngắn của tập), `labels` (nhãn tiếng Việt hiển thị trên hình và báo cáo), `counts` (danh sách khóa số lượng: `A:n`, `A&B:n`, `A&B&C:n`, `only-A:n`, `union:n`, `neither:n`).

---

<a id="nhom-3"></a>
### 2.3. Nhóm 3 — Logic Mệnh đề, Quy luật Suy diễn, Lượng từ & Bìa Karnaugh (5 lệnh)

<a id="cmd-logicexpr"></a>
#### 1. `\LogicExpr` — Phân tích Biểu thức Logic Mệnh đề & Bảng Chân trị
* **Mục đích:** Phân tích cú pháp biểu thức logic (tối đa 4 biến mệnh đề $P, Q, R, S$), dựng cây biểu thức con (sub-expressions), tính đầy đủ $2^n$ hàng chân trị, phân loại (`tautology` / `contradiction` / `contingency`) và tự động sinh dạng chuẩn tuyển **DNF** & dạng chuẩn hội **CNF**.
* **Cú pháp chuẩn:**
  ```latex
  \LogicExpr{<id>}[ vars = {P, Q}, expr = { (P => Q) <=> (~Q => ~P) }, normal-forms = true ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID | Bắt buộc | Tên đối tượng mệnh đề. |
| `expr` | Biểu thức logic | Bắt buộc | 5 phép toán chuẩn: `~` / `\neg` (phủ định), `/\` / `\land` (hội), `\/` / `\lor` (tuyển), `=>` / `\Rightarrow` (kéo theo), `<=>` / `\Leftrightarrow` (tương đương), `xor`. |
| `vars` | Danh sách $1..4$ biến | Tự quét theo thứ tự chữ cái | Thứ tự cột biến đầu vào trong bảng chân trị. |
| `normal-forms` | Boolean | `false` | Tự động tính dạng chuẩn tuyển (DNF) và dạng chuẩn hội (CNF). |

* **Ví dụ ngắn:**
  ```latex
  \LogicExpr{PhanDao}[vars={P, Q}, expr={(P => Q) <=> (~Q => ~P)}]
  Phân loại: \SetPrint{PhanDao.class_tex}. % Mệnh đề hằng đúng (quy luật logic)
  ```

---

<a id="cmd-logicequiv"></a>
#### 2. `\LogicEquiv` — Kiểm chứng Tương đương Logic & Quy tắc Suy diễn Hợp lệ
* **Mục đích:** Kiểm chứng hai mệnh đề có tương đương logic ($E_1 \equiv E_2$) hoặc một lập luận suy diễn ($H_1, \dots, H_k \models C$, như Modus Ponens, Modus Tollens, Tam đoạn luận) có hợp lệ hay không; nếu sai, tự động xuất bộ giá trị chân trị **phản ví dụ**.
* **Cú pháp chuẩn:**
  ```latex
  \LogicEquiv{<id>}[ lhs = { ~(P /\ Q) }, rhs = { ~P \/ ~Q } ]
  \LogicEquiv{<id>}[ premises = { P => Q, ~Q }, conclusion = { ~P } ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `lhs` & `rhs` (chế độ tương đương), *hoặc* `premises` & `conclusion` (chế độ suy diễn hợp lệ), `vars` (tùy chọn).

---

<a id="cmd-logictransform"></a>
#### 3. `\LogicTransform` — Mệnh đề Phủ định, Đảo, Phản, Phản đảo & Rút gọn De Morgan
* **Mục đích:** Tự động biến đổi một mệnh đề kéo theo $P \Rightarrow Q$ thành mệnh đề đảo ($Q \Rightarrow P$), mệnh đề phản ($\neg P \Rightarrow \neg Q$), mệnh đề phản đảo ($\neg Q \Rightarrow \neg P$), hoặc đẩy dấu phủ định vào sâu trong biểu thức bằng luật De Morgan.
* **Cú pháp chuẩn:**
  ```latex
  \LogicTransform{<expr-id>}[ op = negate | converse | inverse | contrapositive | demorgan, into = <new-id> ]
  ```
* **Bảng Tham số (`l3keys`):** `id` (mệnh đề nguồn), `op` (loại biến đổi), `into` (ID mệnh đề kết quả mới).

---

<a id="cmd-logicquantifier"></a>
#### 4. `\LogicQuantifier` — Mệnh đề Chứa Lượng từ $\forall, \exists$ & Phủ định Tự động
* **Mục đích:** Khai báo mệnh đề chứa lượng từ (1 hoặc 2 lượng từ lồng nhau như $\forall x \in X, P(x)$), **tự động sinh mệnh đề phủ định chuẩn SGK** ($\exists x \in X, \overline{P(x)}$, tự đảo đúng dấu $= \leftrightarrow \neq$, $< \leftrightarrow \ge$, $> \leftrightarrow \le$), và tự kiểm tra tính đúng/sai kèm phần tử chứng nhân / phản ví dụ khi miền $X$ là tập hữu hạn.
* **Cú pháp chuẩn:**
  ```latex
  \LogicQuantifier{<id>}[
    quant  = forall | exists,
    var    = x,
    domain = {1, 2, 3, 4} | R | Z | N,
    pred   = { x^2 - 5*x + 6 != 0 }
  ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `quant` (`forall` hoặc `exists`), `var` (biến lượng từ), `domain` (miền giá trị: `R`, `Z`, `N`, `N*`, ID `\SetFinite`, hoặc tập số liệt kê `{1,2,3,4}`), `pred` (vị từ so sánh `=`, `!=`, `<`, `<=`, `>`, `>=`, chia hết).

---

<a id="cmd-logickarnaugh"></a>
#### 5. `\LogicKarnaugh` — Bìa Karnaugh (2–4 Biến) & Rút gọn Biểu thức Boolean
* **Mục đích:** Chuyển biểu thức logic (hoặc danh sách `minterms` / `dont-cares`) sang Bìa Karnaugh theo thứ tự mã Gray, tự động tìm các nhóm khoanh lũy thừa của $2$ tối ưu để xuất biểu thức tối thiểu (SOP).
* **Cú pháp chuẩn:**
  ```latex
  \LogicKarnaugh{<id>}[ vars = {A, B, C}, minterms = {0, 1, 2, 3, 5, 7} ]
  \LogicKarnaugh{<id>}[ expr = { (A /\ B) \/ (~A /\ B) \/ (A /\ ~B) } ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `vars` (2–4 biến), `expr` *hoặc* `minterms` (chỉ số hàng bảng chân trị nhận giá trị 1), `dont-cares` (tùy chọn).

---

<a id="nhom-4"></a>
### 2.4. Nhóm 4 — Truy xuất Thuộc tính Dot-Notation & Lược đồ Dữ liệu (3 lệnh)

<a id="cmd-setval"></a>
<a id="cmd-setprint"></a>
<a id="cmd-setget"></a>
#### Bộ Ba Truy Xuất Chuẩn Duy Nhất
* **`\SetVal{id.prop}`** (hoặc `\SetVal[id=id.prop]`): Đọc giá trị thô **mở rộng hoàn toàn (Fully Expandable)** dùng trực tiếp trong `\edef`, `\fpeval` hoặc tọa độ TikZ. Chỉ đọc giá trị đã sẵn sàng trong bộ đệm; nếu thiếu trả `na`.
* **`\SetPrint{id.prop}[ fmt = auto | tex | interval | set | raw, sep = semicolon | comma ]`**: Tự tính dữ liệu lazy và in định dạng toán học chuẩn SGK (khoảng `(-\infty; 3]`, tập hợp `\{1; 2; 3\}`, $\varnothing$, $\mathbb{R}$, mệnh đề `P \Rightarrow Q`).
* **`\SetGet{id.prop}[ into = \macro ]`**: Tự tính dữ liệu lazy và gán bản sao giá trị thô vào macro cục bộ `\macro`.

#### Bảng Tra Cứu Toàn Diện Thuộc Tính (`Property Schema`, `schema_version = 2`)

> **Thuộc tính chung:** Mọi đối tượng đều có `kind`, `schema_version` (`2`) và `status`.

| Đối tượng (`kind`) | Thuộc tính Dot-Notation (`<id>.<property>`) | Ý nghĩa giá trị trả về |
| :--- | :--- | :--- |
| **`real-set`** | `tex`, `is_empty`, `is_all_reals`, `is_bounded`, `is_single_interval`, `interval_count`, `inf`, `sup`, `length`, `integer_count`, `integers`, `integer_sum`, `min_int`, `max_int` | Chuỗi LaTeX chuẩn tắc, cờ rỗng/bị chặn, cận dưới/trên, tổng độ dài, số lượng/danh sách/tổng các số nguyên nằm trong tập. |
| **`param-cond`** | Toàn bộ thuộc tính của `real-set` + `param`, `nonempty_cond`, `raw_cond` | Tập nghiệm của $m$ dạng `real-set` (hỗ trợ đếm số nguyên $m$ trực tiếp!), kèm điều kiện khác rỗng. |
| **`relation`** | `holds`, `witness`, `reason_tex` | Kết quả kiểm tra (`true`/`false`) và phần tử phản ví dụ nếu `false`. |
| **`finite-set`** | `card`, `is_empty`, `elements`, `min`, `max`, `sum`, `subset_count` | Lực lượng $n(A)$, danh sách phần tử, min/max/tổng (nếu là tập số), số tập con $2^n$. |
| **`power-set` / `cartesian`** | `card`, `subsets`, `pairs`, `is_reflexive`, `is_symmetric`, `is_antisymmetric`, `is_transitive`, `is_equivalence`, `is_partial_order` | Lực lượng, danh sách tập con/cặp và 6 cờ phân loại quan hệ nhị phân. |
| **`venn` / `venn-count`** | `universe_card`, `union_card`, `neither_card`, `exactly_1`, `exactly_2`, `at_least_2`, `region.<mask>.card`, `region.<mask>.elements`, `set.<name>.card` | Lực lượng tổng, hợp, phần ngoài, đúng $1$/$2$ tập, và chi tiết từng trong 4/8 miền nguyên tử (vd `region.TLnH.card`). |
| **`logic-expr`** | `var_count`, `row_count`, `true_count`, `false_count`, `class` (`tautology`/`contradiction`/`contingency`), `class_tex`, `dnf`, `cnf`, `tex` | Số biến, số hàng Đúng/Sai, phân loại mệnh đề, biểu thức DNF và CNF. |
| **`logic-equiv`** | `holds`, `counterexample`, `counterexample_tex` | Kết luận tương đương / suy diễn hợp lệ và hàng phản ví dụ đầu tiên nếu sai. |
| **`quantifier`** | `tex`, `negation_tex`, `truth_value`, `witness`, `counterexample` | Mệnh đề gốc, mệnh đề phủ định tự động, chân trị (khi miền hữu hạn) và phần tử chứng nhân / phản ví dụ. |
| **`karnaugh`** | `simplified_tex`, `group_count`, `minterms` | Biểu thức rút gọn tối thiểu SOP và số vòng khoanh Karnaugh. |
| **`true-false`** | `source_id`, `seed`, `item_count`, `item.<i>.level`, `item.<i>.template`, `item.<i>.answer` | Bộ 4 mệnh đề Đúng/Sai THPT 2025+ ($i = 1, \dots, 4$). |

---

<a id="nhom-5"></a>
### 2.5. Nhóm 5 — Trình bày Sư phạm SGK, Lời giải Tự luận & Khảo thí THPT 2025+ (8 lệnh)

<a id="cmd-setprintsteps"></a>
#### 1. `\SetPrintSteps` — Xuất Lời giải Tự luận Phép toán Khoảng & Tham số $m$
* **Cú pháp:** `\SetPrintSteps{<id>}[ style = textbook | compact, show-integers = true ]`
* **Hành vi:** Với `\SetEval`: nêu hai tập nguồn, đối chiếu đầu mút đóng/mở và kết luận hợp rời rạc (kèm danh sách số nguyên nếu bật). Với `\SetParamCondition`: trình bày đầy đủ 2 bước chuẩn SGK — (1) Điều kiện tập khác rỗng; (2) Giải hệ bất phương trình đầu mút (kèm dấu $=$ tại biên đóng/mở) và kết luận tập giá trị $m$.

<a id="cmd-setprintvennreport"></a>
#### 2. `\SetPrintVennReport` — Lời giải Tự luận Bài toán Thực tế Biểu đồ Ven 2–3 Tập
* **Cú pháp:** `\SetPrintVennReport{<venn-id>}[ show-formula = true, show-table = true, style = textbook | compact ]`
* **Hành vi:** Tự động viết lời giải theo công thức cộng lực lượng ($n(A \cup B) = n(A) + n(B) - n(A \cap B)$ hoặc công thức 3 tập) và bảng kê lực lượng từng miền nguyên tử.

<a id="cmd-setprintelements"></a>
#### 3. `\SetPrintElements` — In Danh sách Phần tử Tập Hữu hạn, $\mathcal{P}(A)$ hoặc $A \times B$
* **Cú pháp:** `\SetPrintElements{<id>}[ sep = semicolon | comma, wrap = true, max-items = all ]`

<a id="cmd-logicprinttruthtable"></a>
#### 4. `\LogicPrintTruthTable` — Dựng Bảng Chân trị Chuẩn SGK
* **Cú pháp:** `\LogicPrintTruthTable{<expr-or-equiv-id>}[ labels = {Đ, S} | {T, F} | {1, 0}, show-subexprs = true, highlight-result = true, highlight-counter = true ]`
* **Hành vi:** Căn giữa toàn bộ cột, tự tách các biểu thức con theo độ sâu AST, tô sáng cột kết quả cuối (và tô nổi hàng phản ví dụ nếu nhận ID từ `\LogicEquiv` bị sai).

<a id="cmd-logicexplain"></a>
#### 5. `\LogicExplain` — Lời giải Tiếng Việt Cho Phủ định Lượng từ, Đảo/Phản đảo & Suy diễn
* **Cú pháp:** `\LogicExplain{<id>}[ style = textbook | compact ]`
* **Hành vi:** Xuất câu lập luận hoàn chỉnh (ví dụ: chỉ rõ đổi $\forall \to \exists$, đảo dấu $\neq \to =$, kiểm chứng chân trị tại $x = 2$, hoặc nêu mệnh đề đảo/phản đảo từ $P \Rightarrow Q$).

<a id="cmd-setbuildtruefalse"></a>
<a id="cmd-setprinttruefalseitems"></a>
<a id="cmd-setformatshortanswer"></a>
#### 6–8. Bộ 3 Lệnh Khảo thí Đề thi Tốt nghiệp THPT 2025+
* **`\SetBuildTrueFalse{<src-id>}[ seed = 0, into = <tf-id> ]`:**
  - Sinh đúng **4 mệnh đề Đúng/Sai** phân hóa 4 mức nội bộ `NB` $\to$ `TH` $\to$ `VD` $\to$ `VDC`, kiểm chứng 100% bằng số học đầu mút / AST logic chính xác (chọn xác định qua `(seed + i - 1) mod k`):
    - *NB:* Kiểm tra 1 phần tử thuộc tập ($x_0 \in A$), số phần tử $n(A)$, hay xác định mệnh đề phủ định / chân trị cơ bản.
    - *TH:* Kết quả giao/hợp/hiệu đơn, kiểm tra quan hệ tập con $A \subset B$, hay số tập con $2^n$.
    - *VD:* Số giá trị nguyên trong $A \cap B$, lực lượng miền "chỉ thuộc đúng 1 tập" trên Ven, hay kiểm định tương đương logic.
    - *VDC:* Điều kiện tham số $m$ (đếm số nguyên $m$ để $A \cap B \neq \varnothing$ hoặc $B \subset A$) hoặc bài toán tối ưu lực lượng giao trên Ven 3 tập.
* **`\SetPrintTrueFalseItems{<tf-id>}[ mode = student | key | solution, layout = 1col | 2col, show-levels = false ]`:**
  - Chế độ `student` in a)–d) và ẩn tuyệt đối đáp án, chứng cứ và nhãn mức độ; `key` in bảng Đúng/Sai; `solution` in đầy đủ lập luận.
* **`\SetFormatShortAnswer{<id>.<prop>}[ decimals = auto | 0..3, decimal-mark = comma | dot, into = \macro ]`** *(hoặc `[ value = <rat>, ... ]`):*
  - Chuẩn hóa đáp án số vào **tối đa 4 ô ký tự** phiếu thi THPT 2025+ (tính cả dấu `-` và `,`); báo lỗi ngay nếu vượt 4 ô.

---

<a id="nhom-6"></a>
### 2.6. Nhóm 6 — Động cơ Đồ họa TikZ Độc lập & Theme Engine 3 Tầng (9 lệnh)

Driver `fastset-tikz-driver` được nạp sẵn cùng `\usepackage{fastset}`, **độc lập 100%** (chỉ dùng PGF/TikZ, không phụ thuộc `cornellnote` hay bất kỳ gói lớp tài liệu ngoài nào). Mọi lệnh vẽ hỗ trợ **Smart Context** (`context = auto | standalone | embedded`): tự mở/đóng `tikzpicture` khi đứng ngoài và mở `scope` khi đứng bên trong `tikzpicture`.

#### Kiến trúc Style 3 Tầng & 5 Chủ đề Dựng sẵn (`theme` / `preset`)
$$\text{Mặc định nội bộ} \longrightarrow \textbf{Tầng 1: Preset / Theme (Role Styles)} \longrightarrow \textbf{Tầng 2: Kiểu có tên \& \texttt{\textbackslash SetTikzSet}} \longrightarrow \textbf{Tầng 3: Ghi đè cục bộ tại lệnh vẽ}$$

| Chủ đề (`preset`) | Nền (`canvas`) | Trục & Vòng Ven (`primary`) | Miền giữ lại (`kept`) & Tô sáng | Vùng gạch bỏ (`excluded`) |
| :--- | :--- | :--- | :--- | :--- |
| `sgk-vietnam` *(mặc định)* | Trắng | Nét đen `0.9pt`, ngoặc `[ ] ( )` đậm | Nét xanh/đỏ đậm `1.6pt`, Ven tô mờ 18% | Gạch chéo `///` đều thưa xám đậm |
| `exam-bw` | Trắng | Đen tuyền sắc nét tối ưu in photocopy | Nét đậm `1.8pt` đen, Ven dùng họa tiết `pattern` | Gạch chéo `///` mảnh sắc nét không bết |
| `modern-color` | Kem nhạt `#FAFBFD` | Trục Slate, vòng Indigo | Xanh Teal / Cam Amber nổi bật | Gạch chéo Slate nhạt góc $60^\circ$ |
| `beamer-slide` | Trong suốt | Nét dày `1.3pt`, phông chữ lớn | Đỏ tươi `2.2pt`, hộp bao cố định qua overlay | Gạch chéo thưa dễ nhìn từ cuối lớp |
| `blueprint-dark` | Xanh đậm `#0F172A` | Trắng / Cyan sáng | Vàng phát sáng `#FACC15` | Gạch chéo Cyan mờ, nhãn nền `#0F172A` |

---

<a id="cmd-settikzset"></a>
<a id="cmd-settikzdefinestyle"></a>
#### 1–2. `\SetTikzSet` & `\SetTikzDefineStyle` — Cấu hình & Định nghĩa Theme Cá nhân
* **Cú pháp:**
  ```latex
  \SetTikzSet[ theme = sgk-vietnam, bracket-style = vn, width = 8.5cm ]
  \SetTikzDefineStyle{DeThiToan10}[ preset = exam-bw, bracket-style = vn, kept-style = {line width=1.8pt, black} ]
  ```

---

<a id="cmd-settikznumberline"></a>
#### 3. `\SetTikzNumberLine` — Vẽ Trục số Thực Chuẩn SGK Việt Nam & Quốc tế
* **Cú pháp chuẩn:** `\SetTikzNumberLine{<real-set-id>}[ <keys> ]`
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu / Giá trị | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `theme`, `context` | Preset/style, `auto`/`standalone`/`embedded` | Hiện hành, `auto` | Chủ đề 3 tầng và ngữ cảnh TikZ. |
| `width` | Độ dài TeX | `8.5cm` | Tổng chiều dài trục số trên giấy in. |
| `scale-mode` | `rank`, `linear` | `rank` | `rank` tự phân bổ đều khoảng cách giữa các đầu mút (tránh dính sát nhãn như $2$ và $\frac{5}{2}$ khi có mút $-100$); `linear` vẽ đúng tỷ lệ tuyến tính. |
| `bracket-style` | `vn`, `dot` | `vn` | `vn`: ngoặc vuông `[ ]` / ngoặc tròn `( )` trực tiếp trên trục (chuẩn SGK VN); `dot`: chấm tròn đặc `●` / rỗng `○` (chuẩn quốc tế). |
| `shade-excluded` | Boolean | `true` | Gạch chéo `///` vùng không thuộc tập hợp (theo chuẩn SGK 10 VN). |
| `highlight-kept` | Boolean | `true` | Tô đậm đoạn/nửa đường thẳng thuộc tập hợp (và chấm nổi bật điểm đơn tử $\{a\}$). |
| `show-integers` | Boolean | `false` | Đánh dấu thêm các mốc số nguyên nằm trong tập hợp. |
| `label-pos` | `below`, `above` | `below` | Vị trí đặt nhãn số đầu mút. |
| `show-origin` | `auto`, `true`, `false` | `auto` | Hiển thị mốc `0` trên trục khi nằm trong vùng nhìn. |

---

<a id="cmd-settikzcomparelines"></a>
#### 4. `\SetTikzCompareLines` — Vẽ Chồng 2–4 Trục số Gióng Thẳng hàng
* **Mục đích:** Dựng đồng thời $2, 3$ hoặc $4$ trục số xếp chồng thẳng đứng trên **cùng một thang tọa độ chung**, kẻ các đường gióng dọc nét đứt qua mọi đầu mút để học sinh nhìn thấy ngay lập tức quy tắc lấy giao, hợp, hiệu từ trên xuống dưới.
* **Cú pháp chuẩn:**
  ```latex
  \SetTikzCompareLines[
    width = 9cm, row-sep = 1.15cm,
    labels = { A = (-\infty; 3], B = (1; 7), A \cap B },
    align-guides = true, step = all | beamer, theme = sgk-vietnam
  ]{ A, B, AB }
  ```
* **Bảng Tham số (`l3keys`):** Kế thừa các khóa của `\SetTikzNumberLine` + `row-sep` (khoảng cách dọc giữa các trục), `labels` (nhãn đầu dòng bên trái mỗi trục), `align-guides` (đường gióng dọc nét đứt, mặc định `true`), `step` (`all`, `beamer`, số hàng $1..k$), `overlay-from` (`1`).

---

<a id="cmd-settikzvenn"></a>
#### 5. `\SetTikzVenn` — Vẽ Biểu đồ Ven 2 Tập & 3 Tập Tự động Tô miền
* **Cú pháp chuẩn:** `\SetTikzVenn{<venn-or-count-id>}[ <keys> ]`
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu / Giá trị | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `theme`, `context` | Preset/style, `auto`/`standalone`/`embedded` | Hiện hành, `auto` | Chủ đề 3 tầng và ngữ cảnh TikZ. |
| `width` | Độ dài TeX | `6.8cm` | Chiều rộng khung hình chữ nhật không gian $U$. |
| `mode` | `counts`, `elements`, `none` | `auto` | Hiển thị số lượng phần tử (`counts`), danh sách phần tử (`elements`), hay chỉ tô miền (`none`). |
| `shade` | Biểu thức miền tập hợp | `none` | Tô màu/họa tiết bất kỳ biểu thức miền nào (vd `A \cap B`, `(A \cup B) \setminus C`, `C(A)`). |
| `show-universe` | Boolean | `true` | Vẽ khung chữ nhật tập vũ trụ $U$ kèm số phần tử ngoài (`neither`). |
| `show-totals` | Boolean | `false` | Ghi thêm lực lượng tổng cạnh nhãn mỗi vòng tròn (vd `Toán (25)`). |

---

<a id="cmd-settikzhasse"></a>
#### 6. `\SetTikzHasse` — Vẽ Sơ đồ Bao hàm Tập con (Biểu đồ Hasse)
* **Mục đích:** Tự động bố cục phân tầng theo kích thước tập con ($0, 1, 2, \dots, n$) và nối các cạnh phủ bao hàm tối thiểu cho `\SetPowerSet` hoặc quan hệ thứ tự bộ phận từ `\SetCartesian`.
* **Cú pháp:** `\SetTikzHasse{<powerset-or-rel-id>}[ orientation = up | down, level-sep = 1.2cm, sibling-sep = 1.1cm, theme = ... ]`

---

<a id="cmd-settikzcartesian"></a>
#### 7. `\SetTikzCartesian` — Vẽ Lưới Tích Đề-các $A \times B$
* **Mục đích:** Vẽ hệ lưới các điểm $(a, b) \in A \times B$ với nhãn trục là các phần tử của $A$ và $B$, tô nổi bật các cặp thỏa mãn quan hệ nhị phân `relation=`.
* **Cú pháp:** `\SetTikzCartesian{<cart-id>}[ cell-size = 8mm, show-relation = true, show-pairs = false, theme = ... ]`

---

<a id="cmd-logictikzkarnaugh"></a>
#### 8. `\LogicTikzKarnaugh` — Vẽ Bìa Karnaugh (2–4 Biến)
* **Mục đích:** Dựng bảng Karnaugh mã Gray chuẩn (`00, 01, 11, 10`), điền giá trị `0`/`1`/`×` và tự động vẽ các vòng bo góc khoanh nhóm rút gọn tối thiểu (kể cả nhóm cuốn biên wrap-around!).
* **Cú pháp:** `\LogicTikzKarnaugh{<km-id>}[ cell-size = 9mm, show-groups = true, show-indices = false, theme = ... ]`

---

<a id="cmd-settikzexportcoords"></a>
#### 9. `\SetTikzExportCoords` — Xuất Tọa độ sang Native TikZ
* **Cú pháp:** `\SetTikzExportCoords{<id>}[ prefix = {} ]`
* **Hành vi:** Xuất tọa độ các đầu mút trục số hoặc tâm các đường tròn Ven thành `\coordinate (<prefix><name>)` bên trong `tikzpicture` để giáo viên vẽ thêm chú thích tùy biến.

---

<a id="phan-3"></a>
## Phần 3. Bộ 4 Kịch bản Thực chiến Hoàn chỉnh (Có Bảng Đối chiếu Kết quả)

Tất cả ví dụ dưới đây đều **độc lập 100%** (chỉ cần `\usepackage{fastset}`, dùng `LuaLaTeX`/`XeLaTeX` với `fontspec` cho tiếng Việt Unicode). Các bảng đối chiếu đi kèm là giá trị kiểm chuẩn (golden fixtures).

<a id="mwe-1"></a>
### 3.1. Kịch bản 1 — Phép toán Khoảng thực, Chồng 3 Trục số & Khảo thí THPT 2025+

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastset}
\begin{document}
\section*{Bài toán 1: Giao, Hợp, Hiệu và Phần bù của Tập hợp Số thực (Toán 10)}

% 1. Khai báo tập hợp và tính các phép toán
\SetReal{A}[expr={(-inf; 3]}]
\SetReal{B}[expr={(1; 7)}]
\SetEval{AB}[expr={A \cap B}]
\SetEval{AuB}[expr={A \cup B}]
\SetEval{AdB}[expr={A \setminus B}]
\SetEval{CompAB}[expr={C(AB)}]

% 2. Vẽ chồng 3 trục số gióng thẳng hàng chuẩn SGK Việt Nam
\SetTikzCompareLines[
  theme        = sgk-vietnam,
  width        = 8.5cm,
  align-guides = true,
  labels       = { A = (-\infty; 3], B = (1; 7), A \cap B }
]{ A, B, AB }

% 3. In kết quả và lời giải tự luận từng bước
\SetPrintSteps{AB}[style=textbook, show-integers=true]
Ta có $A \cup B = \SetPrint{AuB.tex}$, $A \setminus B = \SetPrint{AdB.tex}$,
$C_{\mathbb{R}}(A \cap B) = \SetPrint{CompAB.tex}$.

% 4. Khảo thí THPT 2025+ (Phần II & Phần III)
\SetBuildTrueFalse{AB}[seed=2, into=tf1]
\section*{Phần II — Trắc nghiệm Đúng/Sai}
\SetPrintTrueFalseItems{tf1}[mode=student, layout=2col]

\section*{Đáp án Giáo viên}
\SetPrintTrueFalseItems{tf1}[mode=solution, show-levels=true]
Tổng các số nguyên thuộc $A \cap B$ (Phần III):
\fbox{\textbf{\SetFormatShortAnswer{AB.integer_sum}}}.
\end{document}
```

**Bảng đối chiếu kết quả chuẩn:**

| Phép toán / Đại lượng | Kết quả chuẩn tắc | Tập số nguyên / Giá trị số |
| :--- | :--- | :--- |
| $A \cap B$ | $(1; 3]$ | $\{2; 3\}$ (số lượng $= 2$, tổng $= 5$) |
| $A \cup B$ | $(-\infty; 7)$ | Vô hạn |
| $A \setminus B$ | $(-\infty; 1]$ | Vô hạn |
| $C_{\mathbb{R}}(A \cap B)$ | $(-\infty; 1] \cup (3; +\infty)$ | Vô hạn |

---

<a id="mwe-2"></a>
### 3.2. Kịch bản 2 — Bài toán Khoảng chứa Tham số $m$ (Toán 10 Vận dụng cao)

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastset}
\begin{document}
\section*{Bài toán 2: Tìm tham số $m$ cho hai tập hợp $A = [m-1; m+3]$ và $B = (2; 5]$}

\SetParamInterval{Am}[param=m, expr={[m - 1; m + 3]}]
\SetReal{B}[expr={(2; 5]}]

% 1. Tìm m để A giao B khác rỗng (xét m thuộc [-5; 10])
\SetParamCondition{mNonEmpty}[cond={Am \cap B != empty}, domain-m={[-5; 10]}]
% 2. Tìm m để B là tập con của A
\SetParamCondition{mSub}[cond={B \subset Am}]

\SetPrintSteps{mNonEmpty}[style=textbook, show-integers=true]
\SetTikzNumberLine{mNonEmpty}[theme=modern-color, width=7.5cm, show-integers=true]

Điều kiện $B \subset A \iff m \in \SetPrint{mSub.tex}$.
Số giá trị nguyên của $m \in [-5; 10]$ để $A \cap B \neq \varnothing$ là:
\fbox{\textbf{\SetFormatShortAnswer{mNonEmpty.integer_count}}}.
\end{document}
```

**Bảng đối chiếu kết quả chuẩn:**
* $A \cap B = \varnothing \iff m + 3 \le 2 \lor m - 1 > 5 \iff m \in (-\infty; -1] \cup (6; +\infty)$.
* $A \cap B \neq \varnothing \iff m \in (-1; 6]$; các giá trị nguyên trong $[-5; 10]$ là $\{0, 1, 2, 3, 4, 5, 6\}$ (**7 giá trị**).
* $B \subset A \iff m - 1 \le 2 \land m + 3 \ge 5 \iff m \in [2; 3]$ (chú ý mút mở tại $2$ của $B$ vẫn cho phép $m - 1 = 2$).

---

<a id="mwe-3"></a>
### 3.3. Kịch bản 3 — Bài toán Thực tế Biểu đồ Ven 3 Tập hợp & Tập Lũy thừa $\mathcal{P}(A)$

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastset}
\begin{document}
\section*{Bài toán 3: Khảo sát sở thích môn học lớp 10A (45 học sinh)}

\SetVennCount{Lop10A}[
  universe = 45,
  sets     = {T, L, H},
  labels   = {T={Toán}, L={Lý}, H={Hóa}},
  counts   = {T:25, L:20, H:18, T&L:10, L&H:8, T&H:7, T&L&H:4}
]

\SetTikzVenn{Lop10A}[
  theme      = modern-color,
  mode       = counts,
  shade      = {(T \cup L) \setminus H},
  show-totals = true
]
\SetPrintVennReport{Lop10A}[show-formula=true, show-table=true]

Số học sinh không thích môn nào: $\SetVal{Lop10A.neither_card}$;
chỉ thích đúng 1 môn: $\SetVal{Lop10A.exactly_1}$.

% Sinh tập hữu hạn bằng quy tắc đặc trưng & vẽ biểu đồ Hasse của P(S)
\SetFinite{S}[rule={x in N* : x | 6 and x < 6}] % {1; 2; 3}
\SetPowerSet{PS}[of=S]
Tập $\mathcal{P}(S)$ gồm $\SetVal{PS.card}$ tập con: $\SetPrintElements{PS}$.
\SetTikzHasse{PS}[theme=exam-bw, orientation=up]
\end{document}
```

**Bảng đối chiếu kết quả chuẩn:**
* Miền nguyên tử `Lop10A`: cả 3 môn $= 4$; chỉ Toán–Lý $= 6$; chỉ Lý–Hóa $= 4$; chỉ Toán–Hóa $= 3$; chỉ Toán $= 12$; chỉ Lý $= 6$; chỉ Hóa $= 7$.
* Hợp $n(T \cup L \cup H) = 42$; không thích môn nào $= 3$; chỉ thích đúng 1 môn $= 25$; thích đúng 2 môn $= 13$.
* $S = \{1; 2; 3\}$ có $2^3 = 8$ tập con trong $\mathcal{P}(S)$.

---

<a id="mwe-4"></a>
### 3.4. Kịch bản 4 — Bảng Chân trị, Tương đương De Morgan, Phản đảo & Phủ định Lượng từ

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastset}
\begin{document}
\section*{Bài toán 4: Logic Mệnh đề & Lượng từ (Toán 10)}

% 1. Bảng chân trị chứng minh luật phản đảo (P => Q) <=> (~Q => ~P)
\LogicExpr{PhanDao}[vars={P, Q}, expr={(P => Q) <=> (~Q => ~P)}]
\LogicPrintTruthTable{PhanDao}[labels={Đ, S}, show-subexprs=true]
Kết luận: \SetPrint{PhanDao.class_tex}.

% 2. Kiểm chứng định luật De Morgan
\LogicEquiv{DeMorgan}[lhs={~(P /\ Q)}, rhs={~P \/ ~Q}]
Hai mệnh đề tương đương logic? \SetPrint{DeMorgan.holds}.

% 3. Mệnh đề chứa lượng từ & tự động lập phủ định + tìm phản ví dụ
\LogicQuantifier{M1}[
  quant  = forall,
  var    = x,
  domain = {1, 2, 3, 4},
  pred   = { x^2 - 5*x + 6 != 0 }
]
\LogicExplain{M1}[style=textbook]
\end{document}
```

**Bảng đối chiếu kết quả chuẩn:** `PhanDao`: 4 hàng đều nhận `Đ` (`tautology`) $\cdot$ `DeMorgan`: `holds = true` $\cdot$ `M1`: mệnh đề $\forall x \in \{1; 2; 3; 4\}, \, x^2 - 5x + 6 \neq 0$ là **Sai** (phản ví dụ $x = 2$ hoặc $x = 3$); phủ định tự động $\exists x \in \{1; 2; 3; 4\}, \, x^2 - 5x + 6 = 0$ là **Đúng**.

---

<a id="phan-4"></a>
## Phần 4. Đặc tả Kiến trúc & Triển khai Lõi (Dành cho Maintainer)

<a id="muc-4-1"></a>
### 4.1. Kiến trúc 7 lớp (7-Layer DAG) & Động cơ Đầu mút Tôpô Chính xác

Phụ thuộc luôn đi một chiều từ trên xuống; lõi `src/` (L0–L5) hoàn toàn sạch chuỗi tiếng Việt và sạch mã PGF/TikZ.

| Tầng | Trách nhiệm cốt lõi | Phụ thuộc |
| :--- | :--- | :--- |
| **L0 · Kernel** | Số hữu tỉ tối giản `Rat`, căn bậc hai `Radical`, đầu mút tôpô `Endpoint(val, tex, closed, inf_flag)`, số nguyên lớn `BigInt` cho $2^n$ | TeX, `expl3` |
| **L1 · Parser** | Dual-entry `l3keys` dispatcher, phân tích khoảng thực, Set-Builder, biểu thức tập hợp, AST logic mệnh đề & lượng từ | L0 |
| **L2 · Object Store** | Sổ đăng ký ID toàn cục (`prop` $\to$ handle), lưu trữ bất biến và bộ đệm lazy theo nhóm thuộc tính | L0 |
| **L3 · Data Services** | Bộ chuẩn hóa khoảng `Normalize`, bộ ánh xạ tọa độ trục `NumberLineRank`, phân hoạch Ven 4/8 miền, bộ sinh cây AST con | L0, L2 |
| **L4 · Solver Engines** | 6 bộ giải độc lập: `RealIntervalAlgebra`, `ParamIntervalSolver`, `FiniteAndVenn`, `LogicEvaluator`, `QuantifierAndKarnaugh`, `ExamVerifier` | L0, L2, L3 |
| **L5 · Data Contract** | Kiểm tra kiểu, truy vấn Dot-Notation (`schema_version=2`), xuất bản ghi thuần túy cho tầng hiển thị | L2, L3, L4 |
| **L6 · Frontend & Drivers** | 35 lệnh LaTeX2e (`\Set...` / `\Logic...`), bảng chân trị, lời giải SGK, khảo thí THPT 2025+, TikZ & Beamer overlay | L1, L5 |

* **Chuẩn hóa Tôpô Khoảng thực (`Canonical Disjoint Union`):**
  - Mỗi khoảng lưu `(left_val, left_closed, right_val, right_closed)`. Mọi phép giao/hợp/hiệu được thực hiện bằng thuật toán **Sweep-Line trên danh sách đầu mút sắp xếp** với thứ tự tôpô: tại cùng một tọa độ $x_0$, thứ tự ưu tiên sự kiện là `start-closed < start-open < end-closed < end-open` (khi hợp) và ngược lại (khi giao).
  - Tự động gộp hai khoảng liền kề $(a; x_0) \cup [x_0; b) \to (a; b)$, giữ riêng $(a; x_0) \cup (x_0; b)$ và tạo đơn tử $\{x_0\} = [x_0; x_0]$ khi $(-\infty; x_0] \cap [x_0; +\infty)$.

---

<a id="muc-4-2"></a>
### 4.2. Cấu trúc Dữ liệu Nội bộ, Bộ Giải Tham số $m$ & Thuật toán Rank Trục số

* **Bộ Giải Khoảng chứa Tham số $m$ (`ParamIntervalSolver`):**
  - Với hai khoảng $A(m) = \langle a_1 m + b_1;\; a_2 m + b_2 \rangle$ và $B(m) = \langle c_1 m + d_1;\; c_2 m + d_2 \rangle$, mọi điều kiện cơ bản ($A \cap B = \varnothing$, $A \subset B$, $A \cup B$ là khoảng) đều quy về hội/tuyển các bất phương trình tuyến tính chính xác trên `Rat`, xét riêng quy tắc **đóng/mở tại dấu bằng** (ví dụ $[u; v] \cap (w; z] = \varnothing \iff v \le w \lor u > z$ — lưu ý $\le$ ở trái vì $w$ mở, còn $>$ ngặt ở phải vì $z$ đóng!).
  - Kết quả trả về được chuẩn hóa bằng chính `RealIntervalAlgebra` thành đối tượng `real-set` tiêu chuẩn, nên thừa hưởng tức thì khả năng vẽ trục số và đếm giá trị nguyên $m$.

* **Thuật toán Giải Bài toán Ven 2–3 Tập (`VennCountSolver`):**
  - Với 2 tập: hệ 4 ẩn nguyên không âm $(x_{00}, x_{01}, x_{10}, x_{11})$; với 3 tập: hệ 8 ẩn nguyên không âm $(x_{000}, \dots, x_{111})$.
  - Giải hệ tuyến tính chính xác trên $\mathbb{Q}$ bằng khử Gauss; kiểm tra mọi nghiệm đều là **số nguyên không âm** (nếu ra số âm hoặc phân số không nguyên $\implies$ báo lỗi dữ kiện mâu thuẫn trước khi ghi sổ đăng ký).

* **Thuật toán Phân bổ Trục số Không Chồng Chữ (`Visual Rank Mapping`):**
  - Khi `scale-mode = rank`, thu thập toàn bộ $M$ đầu mút hữu hạn phân biệt (của 1 trục hoặc hợp tất cả đầu mút của $2..4$ trục trong `\SetTikzCompareLines`), sắp xếp tăng dần $t_1 < t_2 < \dots < t_M$ và ánh xạ đều vào đoạn $[0.14W, 0.86W]$ (chừa hai đuôi vô cực $14\%$ mỗi đầu). Nhờ đó dù khoảng cách số học giữa $2$ và $\frac{5}{2}$ rất nhỏ so với $-100$, trục số vẫn thông thoáng, sắc nét và các đường gióng dọc của `\SetTikzCompareLines` luôn thẳng hàng tuyệt đối.

* **Động cơ Logic & Bìa Karnaugh (`LogicEvaluator` & `Karnaugh`):**
  - Parser đệ quy phân cấp ưu tiên chuẩn: `~` > `/\` > `\/` > `=>` > `<=>`, xây AST và trích xuất danh sách biểu thức con không trùng lặp theo thứ tự hậu tố (post-order) để tạo các cột bảng chân trị.
  - Quine–McCluskey cỡ nhỏ (2–4 biến, tối đa 16 ô) tìm bộ nhóm khoanh chữ nhật lũy thừa 2 tối thiểu kèm tọa độ vòng bo (hỗ trợ khoanh cuốn qua 2 mép bảng).

---

<a id="muc-4-3"></a>
### 4.3. Bảng Ánh xạ Đầy đủ 35 Lệnh Người dùng $\leftrightarrow$ Hàm Lõi `expl3`

| Nhóm | Lệnh Công khai (`LaTeX2e`) | Entry Point Lõi (`expl3`) | Module Nguồn |
| :--- | :--- | :--- | :--- |
| **1. Khoảng thực** | `\SetReal` | `\fastset_real_new:nn` | `fastset-real.sty` |
| **& Tham số $m$** | `\SetEval` | `\fastset_eval_run:nn` | `fastset-real.sty` |
| | `\SetParamInterval` | `\fastset_param_new:nn` | `fastset-param.sty` |
| | `\SetParamCondition` | `\fastset_param_solve:nn` | `fastset-param.sty` |
| | `\SetRelation` | `\fastset_relation_check:nn` | `fastset-real.sty` |
| **2. Hữu hạn** | `\SetFinite` | `\fastset_finite_new:nn` | `fastset-finite.sty` |
| **& Ven** | `\SetPowerSet` | `\fastset_finite_powerset:nn` | `fastset-finite.sty` |
| | `\SetCartesian` | `\fastset_finite_cartesian:nn` | `fastset-finite.sty` |
| | `\SetVenn` | `\fastset_venn_from_sets:nn` | `fastset-venn.sty` |
| | `\SetVennCount` | `\fastset_venn_from_counts:nn` | `fastset-venn.sty` |
| **3. Logic &** | `\LogicExpr` | `\fastset_logic_new:nn` | `fastset-logic.sty` |
| **Lượng từ** | `\LogicEquiv` | `\fastset_logic_equiv:nn` | `fastset-logic.sty` |
| | `\LogicTransform` | `\fastset_logic_transform:nn` | `fastset-logic.sty` |
| | `\LogicQuantifier` | `\fastset_logic_quantifier:nn` | `fastset-logic.sty` |
| | `\LogicKarnaugh` | `\fastset_logic_karnaugh:nn` | `fastset-karnaugh.sty` |
| **4. Truy xuất** | `\SetVal` | `\fastset_query_value:n` | `fastset-access.sty` |
| | `\SetPrint` | `\fastset_query_print:nn` | `fastset-access.sty` |
| | `\SetGet` | `\fastset_query_get:nn` | `fastset-access.sty` |
| **5. Sư phạm** | `\SetPrintSteps` | `\fastset_print_steps:nn` | `fastset-table-driver.sty` |
| **& Khảo thí** | `\SetPrintVennReport` | `\fastset_print_venn_report:nn` | `fastset-table-driver.sty` |
| | `\SetPrintElements` | `\fastset_print_elements:nn` | `fastset-table-driver.sty` |
| | `\LogicPrintTruthTable` | `\fastset_print_truth_table:nn` | `fastset-table-driver.sty` |
| | `\LogicExplain` | `\fastset_explain_logic:nn` | `fastset-table-driver.sty` |
| | `\SetBuildTrueFalse` | `\fastset_exam_build_tf:nn` | `fastset-exam.sty` |
| | `\SetPrintTrueFalseItems` | `\fastset_exam_print_tf:nn` | `fastset-exam.sty` |
| | `\SetFormatShortAnswer` | `\fastset_exam_short_answer:nn` | `fastset-exam.sty` |
| **6. Đồ họa** | `\SetTikzSet` | `\fastset_tikz_set:n` | `fastset-tikz-driver.sty` |
| **TikZ** | `\SetTikzDefineStyle` | `\fastset_tikz_style_define:nn` | `fastset-tikz-driver.sty` |
| | `\SetTikzNumberLine` | `\fastset_tikz_number_line:nn` | `fastset-tikz-driver.sty` |
| | `\SetTikzCompareLines` | `\fastset_tikz_compare_lines:nn` | `fastset-tikz-driver.sty` |
| | `\SetTikzVenn` | `\fastset_tikz_venn:nn` | `fastset-tikz-driver.sty` |
| | `\SetTikzHasse` | `\fastset_tikz_hasse:nn` | `fastset-tikz-driver.sty` |
| | `\SetTikzCartesian` | `\fastset_tikz_cartesian:nn` | `fastset-tikz-driver.sty` |
| | `\LogicTikzKarnaugh` | `\fastset_tikz_karnaugh:nn` | `fastset-tikz-driver.sty` |
| | `\SetTikzExportCoords` | `\fastset_tikz_export_coords:nn` | `fastset-tikz-driver.sty` |

---

<a id="muc-4-4"></a>
### 4.4. Lộ trình Triển khai 5 Pha, Tiêu chí Nghiệm thu & Chuyển đổi từ v1.0

| Pha | Hạng mục triển khai | Điều kiện nghiệm thu bắt buộc (Definition of Done) |
| :--- | :--- | :--- |
| **Pha 1 · Lõi Tôpô Khoảng & Tham số $m$** | Kernel `Rat`/`Radical`/`Endpoint`, Dual-Entry Parser, Registry, Nhóm 1 (`SetReal`, `SetEval`, `SetParamInterval`, `SetParamCondition`, `SetRelation`) & Bộ ba truy xuất. | Kiểm chứng chính xác toàn bộ ca biên tinh vi: $(-\infty;3]\cap[3;+\infty)=\{3\}$, $(-\infty;3)\cap[3;+\infty)=\varnothing$, $[-2;5]\setminus(1;5]=[-2;1]$, và Kịch bản 2 ($A \cap B \neq \varnothing \iff m \in (-1; 6]$, $B \subset A \iff m \in [2; 3]$). |
| **Pha 2 · Tập Hữu hạn & Ven** | Nhóm 2 (`SetFinite` + Set-Builder, `SetPowerSet`, `SetCartesian`, `SetVenn`, `SetVennCount`). | Giải chính xác bài toán 45 học sinh lớp 10A (8 miền nguyên tử khớp 100%, phát hiện dữ kiện mâu thuẫn âm); sinh đúng $\mathcal{P}(S)$ và 6 cờ quan hệ nhị phân. |
| **Pha 3 · Logic, Lượng từ & Karnaugh** | Nhóm 3 (`LogicExpr`, `LogicEquiv`, `LogicTransform`, `LogicQuantifier`, `LogicKarnaugh`). | Xác minh luật phản đảo (`tautology`), De Morgan (`holds=true`), phản ví dụ khi lập luận sai, tự động phủ định lượng từ $\forall/\exists$ và rút gọn Bìa Karnaugh 2–4 biến. |
| **Pha 4 · Sư phạm & Khảo thí THPT 2025+** | Nhóm 5 (5 lệnh in bảng/lời giải SGK + 3 lệnh khảo thí THPT 2025+). | Bản `student` không lộ đáp án/mức độ; `ShortAnswer` chặn chính xác chuỗi $> 4$ ô; bảng chân trị căn cột chuẩn với `Đ`/`S` và tô nổi cột kết quả. |
| **Pha 5 · Đồ họa TikZ & Theme 3 Tầng** | Nhóm 6 (9 lệnh TikZ, 5 Preset Theme, Smart Context, Beamer overlay) & kiểm thử hồi quy đa engine (`LuaLaTeX`, `XeLaTeX`, `pdfLaTeX`). | Biên dịch $0$ lỗi 100% 4 Kịch bản Phần 3; `rank` trục số chống chồng nhãn; `\SetTikzCompareLines` gióng thẳng đứng chính xác; Biểu đồ Ven 3 tập tô đúng mọi biểu thức miền; `exam-bw` dùng họa tiết sắc nét khi in đen trắng. |

**Ghi chú chuyển đổi từ bản nháp v1.0:** Thống nhất toàn bộ lệnh sang chuẩn 100% Targeted/Pure Key-Value (xóa bỏ các dạng vị trí 3 ngoặc nhọn `\SetIntersect{A}{B}{C}`, `\SetAnalyzeVenn{A}{B}[C]{V}` và ngoặc vuông treo cuối `[\macro]`); gom các phép toán tập hợp về `\SetEval`; thay họ getter rời bằng Bộ ba Dot-Notation (`\SetVal`, `\SetPrint`, `\SetGet`); bổ sung trọn bộ bài toán khoảng chứa tham số $m$, đếm số nguyên trong khoảng, giải bài toán đếm Ven thực tế `\SetVennCount`, Set-Builder, Tập lũy thừa, Phủ định lượng từ $\forall/\exists$, Bìa Karnaugh, Khảo thí THPT 2025+ và Theme Engine 3 tầng độc lập (gỡ bỏ hoàn toàn phụ thuộc `cornellnote`).