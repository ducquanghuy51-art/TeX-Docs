# `fastSet` (v3.0) — Đặc Tả API & Cẩm Nang Toàn Diện Tập Hợp, Trục Số Thực & Logic Mệnh Đề LaTeX

> **Thẻ Tóm Tắt Nhanh (Executive Card)** · Phiên bản đặc tả: `v3.0 (Master Specification)` · `schema_version = 3` · `22/11/2026`
>
> * **Định danh gói:** `fastset` (Lõi đại số khoảng thực tôpô chính xác `Endpoint`, giải BPT đại số, tập hữu hạn, đại số tập hợp & AST logic thuần `expl3` — không cần `--shell-escape`, không phụ thuộc Lua) $\cdot$ tự động tích hợp `fastset-table-driver` (bảng chân trị, lời giải tự luận SGK), `fastset-exam` (Khảo thí THPT 2025+) và `fastset-tikz-driver` (Đồ họa TikZ chuẩn Z-Order 5 lớp & Theme Engine 3 tầng độc lập).
> * **Phạm vi bao phủ toàn diện THPT & Toán Rời rạc (40 lệnh chuẩn hóa):**
>   * **Toán 6–7 & Toán 10 GDPT 2018 (3 bộ SGK KNTT, CTST, Cánh Diều):** Hệ thống tập hợp số ($\mathbb{N}^* \subset \mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$), giải bất phương trình sang tập con của $\mathbb{R}$, phép toán khoảng ($\cap, \cup, \setminus, C_{\mathbb{R}}, \Delta$), đếm số nguyên trong khoảng, **bài toán khoảng chứa tham số $m$** (giao rỗng, khác rỗng, tập con, độ dài giao, đếm số nguyên $m$), **tìm tập $X$ thỏa $A \subset X \subset B$**, **bài toán thực tế Biểu đồ Ven 2–3 tập** (cả giải chính xác lẫn tìm cực trị Min–Max Fréchet), **Mệnh đề, Mệnh đề chứa biến, Điều kiện Cần – Đủ – Cần và Đủ**, đảo/phản/phản đảo và **phủ định lượng từ $\forall, \exists$**.
>   * **Bồi dưỡng HSG & Toán Rời rạc:** Tập lũy thừa $\mathcal{P}(A)$, Tích Đề-các & kiểm định 4 tính chất quan hệ nhị phân, Biểu đồ Hasse, DNF/CNF, Quy tắc suy diễn hợp lệ và Bìa Karnaugh 2–4 biến.
>   * **Khảo thí THPT 2025+:** Tự động sinh 4 mệnh đề Đúng/Sai (`NB`, `TH`, `VD`, `VDC`) có kiểm chứng toán học & chuẩn hóa Trả lời ngắn $\le 4$ ô ký tự.
> * **Triết lý thiết kế:** **100% Dual-Entry Key-Value (`kebab-case`)** $\cdot$ **Một ID đối tượng bất biến (Lazy Auto-Analyze)** $\cdot$ **Truy xuất Dot-Notation** $\cdot$ **Zero External Package Dependency**.

**Ví dụ 6 dòng chạy trọn vẹn từ giải bất phương trình sang khoảng thực, tính giao đến vẽ 3 trục số gióng thẳng hàng:**

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastset}
\begin{document}
\SetFromIneq{A}[expr={abs(x - 2) <= 3}]
\SetFromIneq{B}[expr={x^2 - 7*x + 10 < 0}]
\SetEval{AB}[expr={A \cap B}]
\SetTikzCompareLines{A, B, AB}[theme=sgk-vietnam, labels={A, B, A \cap B}]
Kết quả: $A \cap B = \SetPrint{AB.tex}$ (có $\SetVal{AB.integer_count}$ số nguyên: $\SetPrint{AB.integers}$).
\end{document}
```

---

## MỤC LỤC ĐIỀU HƯỚNG 2 CẤP

* [Phần 1. Khởi động trong 60 giây & Bản đồ Toàn cảnh](#phan-1)
  * [1.1. Ba Quy tắc Vàng của Cú pháp & Hợp đồng An toàn](#muc-1-1)
  * [1.2. Sơ đồ Luồng Tư duy Tập hợp & Logic Mệnh đề](#muc-1-2)
  * [1.3. Chọn nhanh Lệnh theo 18 Tình huống THPT & Bồi dưỡng HSG](#muc-1-3)
  * [1.4. Master Cheat Sheet — Bảng Tra cứu Toàn bộ 40 Lệnh](#muc-1-4)
* [Phần 2. Từ điển API Người dùng Toàn diện (6 Nhóm chức năng)](#phan-2)
  * [2.1. Nhóm 1 — Tập hợp Số thực, Giải BPT sang Khoảng & Bài toán Tham số $m$ (6 lệnh)](#nhom-1)
  * [2.2. Nhóm 2 — Tập hợp Hữu hạn, Tập $A \subset X \subset B$, Đề-các & Biểu đồ Ven (6 lệnh)](#nhom-2)
  * [2.3. Nhóm 3 — Logic Mệnh đề, Điều kiện Cần–Đủ, Lượng từ & Bìa Karnaugh (6 lệnh)](#nhom-3)
  * [2.4. Nhóm 4 — Hệ thống Truy xuất Dot-Notation & Lược đồ Thuộc tính (3 lệnh)](#nhom-4)
  * [2.5. Nhóm 5 — Trình bày Sư phạm SGK, Bảng Chân trị & Khảo thí THPT 2025+ (9 lệnh)](#nhom-5)
  * [2.6. Nhóm 6 — Động cơ Đồ họa TikZ Chuẩn Z-Order 5 Lớp & Theme 3 Tầng (10 lệnh)](#nhom-6)
* [Phần 3. Bộ 4 Kịch bản Thực chiến Hoàn chỉnh (Có Bảng Đối chiếu Chuẩn)](#phan-3)
  * [3.1. Kịch bản 1 — Giải BPT sang Khoảng, Giao/Hiệu/Phần bù, Chồng 3 Trục số & Khảo thí 2025+](#mwe-1)
  * [3.2. Kịch bản 2 — Bài toán Khoảng chứa Tham số $m$ (Vận dụng cao Toán 10)](#mwe-2)
  * [3.3. Kịch bản 3 — Biểu đồ Ven 3 Tập, Cực trị Min–Max Ven & Đếm tập $A \subset X \subset B$](#mwe-3)
  * [3.4. Kịch bản 4 — Điều kiện Cần–Đủ, Phủ định Lượng từ $\forall/\exists$ & Bảng Chân trị](#mwe-4)
* [Phần 4. Đặc tả Kiến trúc & Triển khai Lõi (Dành cho Maintainer)](#phan-4)
  * [4.1. Kiến trúc 7 lớp (7-Layer DAG) & Động cơ Đầu mút Tôpô Chính xác](#muc-4-1)
  * [4.2. Thuật toán Cốt lõi: Giải BPT, Tham số $m$, Ven/Fréchet, Điều kiện Cần–Đủ & Rank Trục số](#muc-4-2)
  * [4.3. Bảng Ánh xạ Đầy đủ 40 Lệnh Người dùng $\leftrightarrow$ Hàm Lõi `expl3`](#muc-4-3)
  * [4.4. Quy ước Dễ nhầm lẫn (Gotchas) & Danh mục Chẩn đoán Lỗi (`l3msg`)](#muc-4-4)

---

<a id="phan-1"></a>
## Phần 1. Khởi động trong 60 giây & Bản đồ Toàn cảnh

<a id="muc-1-1"></a>
### 1.1. Ba Quy tắc Vàng của Cú pháp & Hợp đồng An toàn

1. **Một chuẩn cú pháp duy nhất — Dual-Entry Key-Value (`100% kebab-case`):**
   * Mọi lệnh tính toán, truy vấn và trình bày bảng/đề thi đều hỗ trợ song song hai dạng tương đương $100\%$:
     * *Targeted Key-Value (khuyên dùng):* `\SetCmd{<id>}[ key-1 = val-1, key-2 = val-2 ]` (hoặc `\LogicCmd{<id>}[ ... ]` cho phân hệ Logic).
     * *Pure Key-Value:* `\SetCmd[ id = <id>, key-1 = val-1, key-2 = val-2 ]`.
   * *Ngoại lệ gọn nhẹ và nhất quán cho nhóm TikZ:* Tất cả $8$ lệnh vẽ hình (`\SetTikzNumberLine`, `\SetTikzCompareLines`, `\SetTikzNumberHierarchy`, `\SetTikzVenn`, `\SetTikzHasse`, `\SetTikzCartesian`, `\LogicTikzKarnaugh`, `\SetTikzExportCoords`) luôn đặt đối tượng đích trong ngoặc nhọn đầu tiên `{<id>}[...]` (kể cả `\SetTikzCompareLines{A, B, AB}[...]`); riêng `\SetTikzSet[...]` chỉ nhận ngoặc vuông.
   * Có thể bỏ hoàn toàn ngoặc vuông `[...]` khi dùng mọi giá trị mặc định. Giá trị có chứa dấu phẩy (như `elements={1,2,3}`, `counts={T:25, L:20}`, `vars={P,Q}`) **bắt buộc bọc trong `{...}`**.

2. **Một ID Đối tượng Bất biến & Lưu đệm Lười (Single Object ID & Lazy Auto-Analyze):**
   * Khai báo tập hợp hoặc mệnh đề **một lần duy nhất** (`\SetReal{A}`, `\SetFromIneq{B}`, `\SetFinite{S}`, `\SetVennCount{V}`, `\LogicExpr{E}`). Mọi thuộc tính phái sinh (hợp rời rạc chuẩn tắc, tập số nguyên nằm trong khoảng, lực lượng $n(A)$, bảng chân trị, DNF/CNF) tự động tính theo nhu cầu và lưu đệm ngay trong đối tượng gốc.
   * Mọi đối tượng đều **bất biến** (không ghi đè ID cũ). Các kết quả mới lưu vào một ID mới tường minh (`\SetEval{AB}[expr={A \cap B}]` hoặc `into = <res-id>`).

3. **Độ chính xác Tôpô Biên, Định danh & Fail-Before-Commit:**
   * **Tôpô đầu mút tuyệt đối (`Endpoint` trên `Rat` & `QuadRad`):** Phân biệt rạch ròi mút đóng `[ ]` và mút mở `( )`, vô cực $-\infty, +\infty$, tập đơn tử $\{a\} = [a; a]$ và tập rỗng $\varnothing$. Hỗ trợ so sánh chính xác đầu mút là phân số (`-5/3`) và căn bậc hai (`sqrt(2)`, `(1 - sqrt(5))/2`), tuyệt đối không sai tại biên như $(-\infty; 3] \cap [3; +\infty) = \{3\}$ so với $(-\infty; 3) \cap [3; +\infty) = \varnothing$.
   * **Định danh & An toàn Giao dịch:** ID khớp `[A-Za-z][A-Za-z0-9_-]*` (không trùng 8 từ khóa cấm `na`, `inf`, `-inf`, `true`, `false`, `auto`, `all`, `none`). Mọi lỗi đầu vào (trùng ID, sai khóa, dữ kiện Ven mâu thuẫn sinh miền âm, biểu thức logic sai ngoặc) đều dừng trước khi ghi sổ đăng ký (**Fail-Before-Commit**). Tập rỗng $\varnothing$, vô nghiệm tham số $m$, hay mệnh đề mâu thuẫn (`contradiction`) là dữ liệu hợp lệ kèm mã `status` tường minh.

---

<a id="muc-1-2"></a>
### 1.2. Sơ đồ Luồng Tư duy Tập hợp & Logic Mệnh đề

```mermaid
flowchart LR
    Init["1. KHỞI TẠO ĐỐI TƯỢNG<br/>Khoảng thực: \SetReal, \SetFromIneq, \SetParamInterval<br/>Hữu hạn & Ven: \SetFinite, \SetVenn, \SetVennCount<br/>Logic: \LogicExpr, \LogicCondition, \LogicQuantifier"] --> Ops["2. PHÉP TOÁN & SUY LUẬN<br/>Khoảng & Tham số: \SetEval, \SetParamCondition, \SetRelation<br/>Cấu trúc: \SetPowerSet, \SetBetween, \SetCartesian<br/>Logic: \LogicEquiv, \LogicTransform, \LogicKarnaugh"]
    Init --> Out1["3. TRUY XUẤT, SƯ PHẠM & ĐỀ THI<br/>\SetVal, \SetPrint, \SetGet<br/>Lời giải khoảng/m, Báo cáo Ven, Bảng chân trị<br/>Giải thích ĐK cần-đủ & Khảo thí THPT 2025+"]
    Ops --> Out1
    Init --> Out2["4. ĐỒ HỌA TIKZ (Z-ORDER 5 LỚP)<br/>Trục số thực SGK, Chồng trục gióng dọc,<br/>Tháp tập số N⊂Z⊂Q⊂R, Ven 2-3 tập,<br/>Hasse, Đề-các & Bìa Karnaugh"]
    Ops --> Out2
```

---

<a id="muc-1-3"></a>
### 1.3. Chọn nhanh Lệnh theo 18 Tình huống THPT & Bồi dưỡng HSG

| # | Nhu cầu thực tế của Giáo viên / Học sinh THPT | Tổ hợp Lệnh Khuyên Dùng | Nhóm |
|---:|---|---|---|
| 1 | Chuyển tập hợp cho bằng bất phương trình ($\lvert x-2\rvert \le 3$, $x^2-7x+10 < 0$, $\frac{x-1}{x+2}\ge 0$) sang khoảng | `\SetFromIneq{A}[expr={abs(x-2) <= 3}]` $\to$ `\SetPrintSteps{A}` | 1 & 5 |
| 2 | Tính biểu thức giao, hợp, hiệu, phần bù $(A \cap B) \setminus C$, $C_{\mathbb{R}} A$, hay $A \cap \mathbb{Z}$, $A \cap \mathbb{N}$ | `\SetEval{R}[expr={(A \cap B) \setminus C}]` ; `\SetEval{Az}[expr={A \cap Z}]` | 1 |
| 3 | Đếm số lượng, liệt kê và tính tổng các **số nguyên $x \in \mathbb{Z}$** trong khoảng/tập nghiệm | `\SetVal{AB.integer_count}`, `\SetPrint{AB.integers}`, `\SetVal{AB.integer_sum}` | 1 & 4 |
| 4 | Giải bài toán **tìm tham số $m$** để $A \cap B = \varnothing$, $A \cap B \neq \varnothing$, $A \subset B$, độ dài giao $= L$, hay có $k$ số nguyên | `\SetParamInterval{Am}[expr={[m-1; m+3]}]` $\to$ `\SetParamCondition{pm}[cond={length(Am \cap B) = 2}]` | 1 |
| 5 | Vẽ trục số thực chuẩn 3 bộ SGK mới (ngoặc `[ ] ( )` + gạch chéo `///`) hoặc kiểu chấm `● ○` | `\SetTikzNumberLine{AB}[theme=sgk-vietnam, bracket-style=vn]` | 6 |
| 6 | Vẽ chồng 2–4 trục số gióng thẳng hàng tại mọi đầu mút (kèm trình chiếu Beamer) | `\SetTikzCompareLines{A, B, AB}[labels={A, B, A \cap B}, step=beamer]` | 6 |
| 7 | Vẽ sơ đồ bao hàm hệ thống tập số $\mathbb{N}^* \subset \mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$ kèm gắn số mẫu | `\SetTikzNumberHierarchy{Num}[samples={3, 0, -2, 1/2, sqrt(2)}]` | 6 |
| 8 | Khai báo tập hữu hạn bằng liệt kê hoặc quy tắc đặc trưng (ước, bội, nguyên tố, nghiệm nguyên) | `\SetFinite{S}[rule={x in N* : x | 12}]` | 2 |
| 9 | Giải bài toán **tìm & đếm số tập hợp $X$ thỏa mãn $A \subset X \subset B$** (Toán 10 kinh điển) | `\SetBetween{Xset}[lower=A, upper=B]` $\to$ `\SetPrintBetween{Xset}` | 2 & 5 |
| 10 | Sinh tập lũy thừa $\mathcal{P}(A)$, tập con $k$ phần tử & vẽ sơ đồ bao hàm Hasse | `\SetPowerSet{P}[of=S]` $\to$ `\SetTikzHasse{P}` | 2 & 6 |
| 11 | Giải bài toán thực tế Biểu đồ Ven 2–3 tập (45 HS lớp 10A) & xuất báo cáo công thức cộng | `\SetVennCount{L10A}[universe=45, counts={...}]` $\to$ `\SetPrintVennReport{L10A}` | 2 & 5 |
| 12 | Tìm **giá trị lớn nhất / nhỏ nhất (cận Fréchet)** của $n(A \cap B)$ khi chỉ biết $n(U), n(A), n(B)$ | `\SetVennCount{MM}[mode=bounds, universe=45, counts={T:30, V:25}]` | 2 |
| 13 | Vẽ Biểu đồ Ven 2–3 tập tự tô sáng biểu thức miền $(T \cup L) \setminus H$ & điền số lượng | `\SetTikzVenn{L10A}[shade={(T \cup L) \setminus H}, mode=counts]` | 6 |
| 14 | Phân tích **Mệnh đề chứa biến & Điều kiện Cần – Đủ – Cần và Đủ** giữa $P(x)$ và $Q(x)$ | `\LogicCondition{cd1}[var=x, domain=R, p={x = 2}, q={x^2 - 5*x + 6 = 0}]` | 3 & 5 |
| 15 | Dựng bảng chân trị nhiều cột (`Đ`/`S`), phân loại Hằng đúng/Mâu thuẫn & xuất DNF/CNF | `\LogicExpr{E1}[expr={(P => Q) <=> (~Q => ~P)}]` $\to$ `\LogicPrintTruthTable{E1}` | 3 & 5 |
| 16 | Kiểm tra tương đương logic (De Morgan), suy diễn hợp lệ & tạo mệnh đề đảo/phản/phản đảo | `\LogicEquiv{dm}[lhs={~(P /\ Q)}, rhs={~P \/ ~Q}]` ; `\LogicTransform{E}[op=contrapositive, into=E2]` | 3 |
| 17 | Tự động lập **mệnh đề phủ định chứa lượng từ $\forall, \exists$** & tìm chứng nhân / phản ví dụ | `\LogicQuantifier{M1}[quant=forall, var=x, domain={1,2,3,4}, pred={x^2-5*x+6 != 0}]` | 3 & 5 |
| 18 | Sinh **Câu Đúng/Sai 4 mức (Phần II)** & **Trả lời ngắn $\le 4$ ô (Phần III THPT 2025+)** | `\SetBuildTrueFalse{AB}[into=tf1]` $\to$ `\SetFormatShortAnswer{AB.integer_sum}` | 5 |

---

<a id="muc-1-4"></a>
### 1.4. Master Cheat Sheet — Bảng Tra cứu Toàn bộ 40 Lệnh

| Nhóm | Lệnh API | Cú pháp chuẩn hóa | Công dụng tóm tắt |
| :--- | :--- | :--- | :--- |
| **1. Khoảng** | [`\SetReal`](#cmd-setreal) | `\SetReal{A}[expr={(-inf; 3] \cup {5}}]` | Khai báo tập con chuẩn tắc của $\mathbb{R}$ (khoảng, đoạn, đơn tử, hợp rời rạc). |
| **thực &** | [`\SetFromIneq`](#cmd-setfromineq) | `\SetFromIneq{A}[expr={abs(x-2) <= 3}, var=x]` | Giải BPT bậc 1/2, trị tuyệt đối, phân thức, hệ `and`/`or` sang `real-set`. |
| **Tham số $m$** | [`\SetEval`](#cmd-seteval) | `\SetEval{R}[expr={(A \cap B) \setminus C}]` \| `[expr={A \cap Z}]` | Tính biểu thức đại số tập hợp tổng hợp ($\cap, \cup, \setminus, \Delta, C_{\mathbb{R}}$) & giao với $\mathbb{N}, \mathbb{Z}$. |
| *(6 lệnh)* | [`\SetParamInterval`](#cmd-setparaminterval) | `\SetParamInterval{Am}[param=m, expr={[m-1; m+3]}]` | Khai báo khoảng/đoạn chứa tham số $m$ (tự lưu điều kiện khác rỗng). |
| | [`\SetParamCondition`](#cmd-setparamcondition) | `\SetParamCondition{pm}[cond={Am \cap B = empty}, domain-m={...}]` | Giải tập giá trị $m$ (rỗng, khác rỗng, tập con, hợp là khoảng, độ dài, số nguyên). |
| | [`\SetRelation`](#cmd-setrelation) | `\SetRelation{rel}[type=subset \| equal \| disjoint \| member, ...]` | Kiểm tra quan hệ tập hợp kèm trích xuất phần tử phản ví dụ. |
| **2. Hữu hạn,** | [`\SetFinite`](#cmd-setfinite) | `\SetFinite{S}[elements={1,2,3}]` \| `[rule={...}]` | Khai báo tập hữu hạn bằng liệt kê hoặc Set-Builder (ước, bội, nguyên tố, PT). |
| **Tập con &** | [`\SetPowerSet`](#cmd-setpowerset) | `\SetPowerSet{P}[of=S, size=all \| 2]` | Sinh tập lũy thừa $\mathcal{P}(A)$ ($2^n$ tập con) hoặc họ tập con $k$ phần tử. |
| **Biểu đồ Ven** | [`\SetBetween`](#cmd-setbetween) | `\SetBetween{X}[lower=A, upper=B, size=all \| k]` | Tìm & đếm tất cả tập hợp $X$ thỏa mãn $A \subset X \subset B$ ($2^{\lvert B\setminus A\rvert}$). |
| *(6 lệnh)* | [`\SetCartesian`](#cmd-setcartesian) | `\SetCartesian{AB}[first=A, second=B, relation={...}]` | Tích Đề-các $A \times B$ & kiểm định 4 tính chất quan hệ nhị phân. |
| | [`\SetVenn`](#cmd-setvenn) | `\SetVenn{V}[sets={A, B} \| {A, B, C}, universe=U]` | Phân hoạch 4 hoặc 8 miền nguyên tử Ven từ các tập hữu hạn. |
| | [`\SetVennCount`](#cmd-setvenncount) | `\SetVennCount{V}[universe=45, counts={...}, mode=exact \| bounds]` | Giải bài toán đếm Ven 2–3 tập chính xác hoặc tìm cực trị Min–Max Fréchet. |
| **3. Logic,** | [`\LogicExpr`](#cmd-logicexpr) | `\LogicExpr{E}[expr={(P => Q) <=> (~Q => ~P)}]` | Phân tích biểu thức logic (1–4 biến), bảng chân trị, phân loại, DNF/CNF. |
| **ĐK Cần–Đủ** | [`\LogicEquiv`](#cmd-logicequiv) | `\LogicEquiv{eq}[lhs={...}, rhs={...}]` \| `[premises={...}, conclusion={...}]` | Kiểm chứng tương đương logic & tính hợp lệ suy diễn kèm phản ví dụ. |
| **& Lượng từ** | [`\LogicTransform`](#cmd-logictransform) | `\LogicTransform{E}[op=negate \| converse \| inverse \| contrapositive, into=E2]` | Tự sinh mệnh đề phủ định, đảo, phản, phản đảo & rút gọn De Morgan. |
| *(6 lệnh)* | [`\LogicCondition`](#cmd-logiccondition) | `\LogicCondition{cd}[var=x, domain=R, p={...}, q={...}]` | Giải tập chân trị $T_P, T_Q$ & kết luận **ĐK cần / ĐK đủ / ĐK cần và đủ**. |
| | [`\LogicQuantifier`](#cmd-logicquantifier) | `\LogicQuantifier{q}[quant=forall \| exists, var=x, domain={...}, pred={...}]` | Phân tích mệnh đề lượng từ $\forall/\exists$, tự lập phủ định & tìm phản ví dụ. |
| | [`\LogicKarnaugh`](#cmd-logickarnaugh) | `\LogicKarnaugh{km}[expr={...}]` \| `[vars={A,B,C}, minterms={...}]` | Lập bảng Karnaugh 2–4 biến & rút gọn biểu thức Boolean tối thiểu (SOP). |
| **4. Truy xuất** | [`\SetVal`](#cmd-setval) | `\SetVal{id.prop}` \| `\SetVal[id=id.prop]` | Đọc thô $O(1)$ mở rộng hoàn toàn (trong `\edef`, `\inteval`, `\fpeval`). |
| *(3 lệnh)* | [`\SetPrint`](#cmd-setprint) | `\SetPrint{id.prop}[fmt=auto \| tex \| interval \| set \| raw]` | Tự làm ấm Lazy Cache & in chuẩn SGK ($\varnothing, \mathbb{R}$, `(1; 3]`, `\{1; 2\}`). |
| | [`\SetGet`](#cmd-setget) | `\SetGet{id.prop}[into=\macro]` | Tự làm ấm Lazy Cache & gán cục bộ giá trị thô vào macro người dùng. |
| **5. Sư phạm** | [`\SetPrintSteps`](#cmd-setprintsteps) | `\SetPrintSteps{id}[style=textbook \| compact, show-integers=true]` | Lời giải tự luận từng bước cho giải BPT, phép toán khoảng & tham số $m$. |
| **& Khảo thí** | [`\SetPrintVennReport`](#cmd-setprintvennreport) | `\SetPrintVennReport{V}[show-formula=true, show-table=true]` | Lời giải bài toán đếm Biểu đồ Ven 2–3 tập (kể cả bài cực trị Min–Max). |
| *(9 lệnh)* | [`\SetPrintElements`](#cmd-setprintelements) | `\SetPrintElements{id}[sep=semicolon, max-items=all]` | In danh sách phần tử tập hữu hạn, $\mathcal{P}(A)$ hoặc cặp $A \times B$. |
| | [`\SetPrintBetween`](#cmd-setprintbetween) | `\SetPrintBetween{X}[show-formula=true, list-all=true]` | Xuất lời giải đếm & liệt kê toàn bộ tập $X$ thỏa $A \subset X \subset B$. |
| | [`\LogicPrintTruthTable`](#cmd-logicprinttruthtable) | `\LogicPrintTruthTable{E}[labels={Đ,S}, show-subexprs=true]` | Bảng chân trị nhiều cột, tô nổi cột kết quả & hàng phản ví dụ. |
| | [`\LogicExplain`](#cmd-logicexplain) | `\LogicExplain{id}[style=textbook \| compact]` | Lời giải tiếng Việt cho ĐK cần–đủ, phủ định lượng từ, đảo/phản đảo & suy diễn. |
| | [`\SetBuildTrueFalse`](#cmd-setbuildtruefalse) | `\SetBuildTrueFalse{id}[seed=0, into=tf]` | Sinh 4 mệnh đề Đúng/Sai THPT 2025+ (`NB`, `TH`, `VD`, `VDC`) có kiểm chứng. |
| | [`\SetPrintTrueFalseItems`](#cmd-setprinttruefalseitems) | `\SetPrintTrueFalseItems{tf}[mode=student \| key \| solution, layout=2col]` | In 4 ý a)–d) cho bản đề học sinh, bảng đáp án hoặc bản lời giải giáo viên. |
| | [`\SetFormatShortAnswer`](#cmd-setformatshortanswer) | `\SetFormatShortAnswer{id.prop}[decimals=auto, decimal-mark=comma]` | Chuẩn hóa đáp án số vào tối đa 4 ô ký tự (kiểm tra chặt tràn ô). |
| **6. Đồ họa** | [`\SetTikzSet`](#cmd-settikzset) | `\SetTikzSet[theme=sgk-vietnam, bg=..., bracket-style=vn]` | Cấu hình Theme & ghi đè Tầng 2 theo nhóm TeX cục bộ. |
| **TikZ** | [`\SetTikzDefineStyle`](#cmd-settikzdefinestyle) | `\SetTikzDefineStyle{Name}[preset=exam-bw, bg=..., ...]` | Đăng ký kiểu vẽ cá nhân toàn tài liệu (hỗ trợ `bg=`, `dark-theme=`, viết tay). |
| *(10 lệnh)* | [`\SetTikzNumberLine`](#cmd-settikznumberline) | `\SetTikzNumberLine{A}[width=8cm, bracket-style=vn, shade-excluded=true]` | Vẽ trục số thực chuẩn SGK VN (`[ ] ( )` + `///`) hoặc quốc tế (`● ○`). |
| | [`\SetTikzCompareLines`](#cmd-settikzcomparelines) | `\SetTikzCompareLines{A, B, AB}[labels={...}, step=all \| beamer]` | Vẽ chồng 2–4 trục số gióng dọc tại mọi đầu mút (hỗ trợ Beamer overlay). |
| | [`\SetTikzNumberHierarchy`](#cmd-settikznumberhierarchy) | `\SetTikzNumberHierarchy{H}[samples={3, 0, -2, 1/2, sqrt(2)}]` | Vẽ sơ đồ lồng nhau $\mathbb{N}^* \subset \mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$ kèm gắn số mẫu. |
| | [`\SetTikzVenn`](#cmd-settikzvenn) | `\SetTikzVenn{V}[mode=counts \| elements, shade={A \setminus B}]` | Vẽ Biểu đồ Ven 2–3 tập tự tô sáng biểu thức miền & điền số liệu có halo. |
| | [`\SetTikzHasse`](#cmd-settikzhasse) | `\SetTikzHasse{P}[orientation=up, width=7cm]` | Vẽ sơ đồ bao hàm tập con (Biểu đồ Hasse cho $\mathcal{P}(A)$ / thứ tự bộ phận). |
| | [`\SetTikzCartesian`](#cmd-settikzcartesian) | `\SetTikzCartesian{AB}[show-relation=true, cell-size=7mm]` | Vẽ lưới tích Đề-các $A \times B$ kèm đánh dấu cặp thuộc quan hệ. |
| | [`\LogicTikzKarnaugh`](#cmd-logictikzkarnaugh) | `\LogicTikzKarnaugh{km}[show-groups=true, cell-size=9mm]` | Vẽ Bìa Karnaugh 2–4 biến kèm khoanh vòng nhóm rút gọn (cả cuốn biên). |
| | [`\SetTikzExportCoords`](#cmd-settikzexportcoords) | `\SetTikzExportCoords{id}[prefix=x]` | Xuất tọa độ đầu mút trục số hoặc tâm vòng Ven sang `\coordinate` TikZ thuần. |

---

<a id="phan-2"></a>
## Phần 2. Từ điển API Người dùng Toàn diện (6 Nhóm chức năng)

<a id="nhom-1"></a>
### 2.1. Nhóm 1 — Tập hợp Số thực, Giải BPT sang Khoảng & Bài toán Tham số $m$ (6 lệnh)

<a id="cmd-setreal"></a>
#### 1. `\SetReal` — Khai báo Tập con Chuẩn tắc của $\mathbb{R}$
* **Mục đích:** Khai báo khoảng, đoạn, nửa khoảng, tập đơn tử $\{a\}$, `empty`, `R`, hoặc hợp hữu hạn các khoảng bất kỳ; tự động chuẩn hóa thành hợp rời rạc tăng dần từ trái sang phải.
* **Cú pháp chuẩn:** `\SetReal{<id>}[ expr = { (-inf; 3] \cup {5} }, sep = semicolon | comma, label = A ]`
* **Bảng Tham số (`l3keys`):** `id`, `expr` (hỗ trợ `(a;b)`, `[a;b]`, `{a}`, `empty`, `R`, `-inf`, `+inf`, `\cup`/`U`, phân số `-5/3`, căn bậc hai `sqrt(2)`, `(1-sqrt(5))/2`), `sep` (`semicolon` chuẩn VN | `comma`), `label`.

---

<a id="cmd-setfromineq"></a>
#### 2. `\SetFromIneq` — Giải Bất phương trình / Hệ BPT thành Tập con của $\mathbb{R}$
* **Mục đích:** Chuyển trực tiếp cách cho tập hợp bằng tính chất đặc trưng cực phổ biến trong SGK Toán 10 ($A = \{x \in \mathbb{R} \mid \lvert x - 2\rvert \le 3\}$, $B = \{x \in \mathbb{R} \mid x^2 - 7x + 10 < 0\}$, $C = \{x \in \mathbb{R} \mid \frac{x-1}{x+2} \ge 0\}$) thành đối tượng `real-set` chuẩn tắc (tự động lưu các bước biến đổi cho `\SetPrintSteps`).
* **Cú pháp chuẩn:**
  ```latex
  \SetFromIneq{A}[ var = x, expr = { abs(x - 2) <= 3 } ]
  \SetFromIneq{B}[ var = x, expr = { x^2 - 7*x + 10 < 0 } ]
  \SetFromIneq{C}[ var = x, expr = { (x - 1)/(x + 2) >= 0 and x != 3 } ]
  ```
* **Bảng Tham số (`l3keys`):**

| Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID | Bắt buộc | Tên tập nghiệm (là đối tượng `real-set` hoàn chỉnh, dùng ngay cho `\SetEval` & `\SetTikzNumberLine`). |
| `expr` | Bất phương trình / hệ | Bắt buộc | Hỗ trợ: bậc 1, bậc 2 ($\Delta$ trên `Rat`/`QuadRad`), trị tuyệt đối `abs(ax+b) <= c`, phân thức bậc 1/1 & 2/1, phương trình `=`/`!=`, tổ hợp `and`/`or` và ngoặc `(...)`. |
| `var` | Tên ẩn | `x` | Biến số trong bất phương trình. |
| `domain` | `R`, `Z`, `N`, `N*` | `R` | Nếu chọn `Z`/`N`/`N*`, tự động giao tập nghiệm thực với tập số nguyên/tự nhiên thành tập hữu hạn (`finite-set`) khi bị chặn! |
| `label` | Chuỗi LaTeX | ID | Nhãn hiển thị khi in và vẽ trục số. |

---

<a id="cmd-seteval"></a>
#### 3. `\SetEval` — Tính Biểu thức Đại số Tập hợp Tổng hợp (kể cả Giao với $\mathbb{N}, \mathbb{Z}$)
* **Mục đích:** Thực hiện lồng ghép tùy ý các phép toán $\cap, \cup, \setminus, \Delta, C_{\mathbb{R}}$ trên các tập `\SetReal`/`\SetFromIneq` hoặc tập hữu hạn `\SetFinite`; hỗ trợ đặc biệt phép giao với tập số tự nhiên/nguyên (`A \cap Z`, `A \cap N`, `A \cap N*`) để rút ngay danh sách các phần tử nguyên!
* **Cú pháp chuẩn:**
  ```latex
  \SetEval{AB}[ expr = { A \cap B } ]
  \SetEval{CompA}[ expr = { C(A) } ]
  \SetEval{Az}[ expr = { (A \cap B) \cap Z } ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `expr` (`\cap`/`and`, `\cup`/`or`, `\setminus`/`-`, `\Delta`/`xor`, `C(A)`/`~A`, hằng tập `R`, `Z`, `N`, `N*`, `empty`), `universe` (tập $U$ khi lấy bù tập hữu hạn), `label`.

---

<a id="cmd-setparaminterval"></a>
#### 4. `\SetParamInterval` — Khai báo Khoảng chứa Tham số $m$
* **Cú pháp chuẩn:** `\SetParamInterval{<id>}[ param = m, expr = { [m - 1; m + 3] }, require-nonempty = true ]`
* **Khóa chính:** `id`, `param` (`m`), `expr` (khoảng có đầu mút tuyến tính theo `param`), `require-nonempty` (`true` — tự cộng ràng buộc tập tồn tại khác rỗng).

---

<a id="cmd-setparamcondition"></a>
#### 5. `\SetParamCondition` — Giải Điều kiện Tham số $m$ cho Bài toán Khoảng (Toán 10)
* **Mục đích:** Giải chính xác tập giá trị $m$ (trả về đối tượng `real-set` chuẩn tắc, vẽ trục số và đếm số nguyên $m$ được ngay) cho 7 dạng câu hỏi trọng tâm trong đề thi THPT: giao rỗng, giao khác rỗng, tập con ($A \subset B$, $B \subset A$), hợp thành 1 khoảng duy nhất (`is-interval(A \cup B)`), **độ dài giao bằng $L$** (`length(A \cap B) = L`), và **giao chứa đúng $k$ số nguyên** (`int-count(A \cap B) = k`).
* **Cú pháp chuẩn:**
  ```latex
  \SetParamCondition{mNonEmpty}[ cond = { Am \cap B != empty }, domain-m = {[-5; 10]} ]
  \SetParamCondition{mLen}[ cond = { length(Am \cap B) = 2 } ]
  ```
* **Khóa chính:** `id`, `cond`, `domain-m` (mặc định `R`).

---

<a id="cmd-setrelation"></a>
#### 6. `\SetRelation` — Kiểm tra Quan hệ Tập hợp & Trích xuất Phản ví dụ
* **Cú pháp chuẩn:** `\SetRelation{<res-id>}[ type = subset | proper-subset | equal | disjoint | member, first = <A|x>, second = <B> ]`

---

<a id="nhom-2"></a>
### 2.2. Nhóm 2 — Tập hợp Hữu hạn, Tập $A \subset X \subset B$, Đề-các & Biểu đồ Ven (6 lệnh)

<a id="cmd-setfinite"></a>
#### 1. `\SetFinite` — Tập Hữu hạn (Liệt kê hoặc Set-Builder)
* **Cú pháp chuẩn:**
  ```latex
  \SetFinite{S}[ elements = {1, 2, 3, 4, 5} ]
  \SetFinite{Uoc12}[ rule = { x in N* : x | 12 } ]
  \SetFinite{NgTo}[ rule = { x in N : x <= 20 and prime(x) } ]
  ```
* **Khóa chính:** `id`, `elements` *hoặc* `rule` (hỗ trợ `N`, `N*`, `Z`, `mod`, `|`, `prime(x)`, phương trình bậc 1–2), `sort` (`auto` | `asc` | `input`), `label`.

---

<a id="cmd-setpowerset"></a>
#### 2. `\SetPowerSet` — Tập Lũy thừa $\mathcal{P}(A)$ & Họ Tập con $k$ Phần tử
* **Cú pháp chuẩn:** `\SetPowerSet{<id>}[ of = <S>, size = all | <k>, proper-only = false, include = {...}, exclude = {...} ]`
* **Khóa nâng cao THPT:** `include={a}` và `exclude={b}` cho phép giải thẳng bài toán *"đếm & liệt kê số tập con có $k$ phần tử của $S$ chứa $a$ nhưng không chứa $b$"*!

---

<a id="cmd-setbetween"></a>
#### 3. `\SetBetween` — Bài toán Đếm & Liệt kê Tập $X$ Thỏa mãn $A \subset X \subset B$
* **Mục đích:** Giải tự động dạng toán rất thường gặp trong kiểm tra giữa kỳ Toán 10: cho hai tập hữu hạn $A, B$ (kiểm tra $A \subset B$; nếu không thì kết luận `0` tập $X$), tính $D = B \setminus A$, số tập $X$ là $2^{|D|}$ (hoặc $C_{|D|}^{k - |A|}$ khi giới hạn kích thước `size=k`), và liệt kê đầy đủ từng tập $X$ khi $|D| \le 5$.
* **Cú pháp chuẩn:** `\SetBetween{<id>}[ lower = <A>, upper = <B>, size = all | <k>, strict-lower = false, strict-upper = false ]`
* **Khóa chính:** `id`, `lower` ($A$), `upper` ($B$), `size` (`all` hoặc số phần tử $k$ của $X$), `strict-lower` ($A \subsetneq X$), `strict-upper` ($X \subsetneq B$).

---

<a id="cmd-setcartesian"></a>
#### 4. `\SetCartesian` — Tích Đề-các $A \times B$ & Quan hệ Nhị phân
* **Cú pháp chuẩn:** `\SetCartesian{<id>}[ first = <A>, second = <B>, relation = { a | b } ]`

---

<a id="cmd-setvenn"></a>
#### 5. `\SetVenn` — Phân tích Biểu đồ Ven 2–3 Tập từ Phần tử Thực tế
* **Cú pháp chuẩn:** `\SetVenn{<id>}[ sets = {A, B} | {A, B, C}, universe = <U> ]`

---

<a id="cmd-setvenncount"></a>
#### 6. `\SetVennCount` — Giải Bài toán Đếm Biểu đồ Ven 2–3 Tập (Chính xác & Cực trị Min–Max)
* **Mục đích:**
  1. `mode = exact` *(mặc định)*: Giải hệ tuyến tính xác định đầy đủ lực lượng của $4$ (hoặc $8$) miền nguyên tử từ số liệu thực tế; báo lỗi ngay nếu sinh miền âm.
  2. `mode = bounds`: Khi bài toán chỉ cho $n(U)$ và lực lượng các tập đơn ($n(A), n(B)$), tự động tính **cận Fréchet chính xác** cho giá trị lớn nhất và nhỏ nhất của $n(A \cap B)$, $n(A \cup B)$ và số phần tử không thuộc tập nào!
* **Cú pháp chuẩn:**
  ```latex
  % Chế độ chính xác (3 tập):
  \SetVennCount{Lop10A}[
    mode     = exact,
    universe = 45,
    sets     = {T, L, H},
    labels   = {T={Toán}, L={Lý}, H={Hóa}},
    counts   = {T:25, L:20, H:18, T&L:10, L&H:8, T&H:7, T&L&H:4}
  ]
  % Chế độ cực trị Min-Max (2 tập):
  \SetVennCount{MinMax}[
    mode     = bounds,
    universe = 45,
    sets     = {T, V},
    labels   = {T={Toán}, V={Văn}},
    counts   = {T:30, V:25}
  ]
  ```

---

<a id="nhom-3"></a>
### 2.3. Nhóm 3 — Logic Mệnh đề, Điều kiện Cần–Đủ, Lượng từ & Bìa Karnaugh (6 lệnh)

<a id="cmd-logicexpr"></a>
#### 1. `\LogicExpr` — Biểu thức Logic Mệnh đề, Bảng Chân trị & DNF/CNF
* **Cú pháp chuẩn:** `\LogicExpr{<id>}[ vars = {P, Q}, expr = { (P => Q) <=> (~Q => ~P) }, normal-forms = true ]`
* **Khóa chính:** `id`, `expr` (`~`/`\neg`, `/\`/`\land`, `\/`/`\lor`, `=>`/`\Rightarrow`, `<=>`/`\Leftrightarrow`, `xor`), `vars` (1–4 biến), `normal-forms` (`false`).

---

<a id="cmd-logicequiv"></a>
#### 2. `\LogicEquiv` — Kiểm chứng Tương đương Logic & Suy diễn Hợp lệ
* **Cú pháp chuẩn:**
  ```latex
  \LogicEquiv{dm}[ lhs = { ~(P /\ Q) }, rhs = { ~P \/ ~Q } ]
  \LogicEquiv{mp}[ premises = { P => Q, ~Q }, conclusion = { ~P } ]
  ```

---

<a id="cmd-logictransform"></a>
#### 3. `\LogicTransform` — Mệnh đề Phủ định, Đảo, Phản, Phản đảo & Rút gọn De Morgan
* **Cú pháp chuẩn:** `\LogicTransform{<expr-id>}[ op = negate | converse | inverse | contrapositive | demorgan, into = <new-id> ]`

---

<a id="cmd-logiccondition"></a>
#### 4. `\LogicCondition` — Mệnh đề chứa biến & Phân tích Điều kiện Cần – Đủ – Cần và Đủ (Toán 10)
* **Mục đích:** Giải tự động bài toán cực kỳ trọng tâm ở Bài 1 Toán 10: cho hai mệnh đề chứa biến $P(x)$ và $Q(x)$ trên miền `domain` ($R, Z, N$, hoặc tập hữu hạn), tự động giải tập chân trị $T_P$ và $T_Q$ (tái sử dụng động cơ `\SetFromIneq` / `\SetFinite`), so sánh quan hệ bao hàm $T_P \subset T_Q$ và $T_Q \subset T_P$ để kết luận chính xác:
  * $P(x)$ là **điều kiện đủ** để có $Q(x)$ ($T_P \subset T_Q$, tức $P \Rightarrow Q$ đúng).
  * $P(x)$ là **điều kiện cần** để có $Q(x)$ ($T_Q \subset T_P$, tức $Q \Rightarrow P$ đúng).
  * $P(x)$ là **điều kiện cần và đủ** để có $Q(x)$ ($T_P = T_Q$, tức $P \Leftrightarrow Q$ đúng).
  * Nếu chiều thuận hoặc chiều đảo sai, **tự động xuất phần tử phản ví dụ** cụ thể!
* **Cú pháp chuẩn:**
  ```latex
  \LogicCondition{cd1}[
    var    = x,
    domain = R,
    p      = { x = 2 },
    q      = { x^2 - 5*x + 6 = 0 }
  ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `var` (`x`), `domain` (`R` | `Z` | `N` | `N*` | tập hữu hạn), `p` (vị từ $P(x)$), `q` (vị từ $Q(x)$).

---

<a id="cmd-logicquantifier"></a>
#### 5. `\LogicQuantifier` — Mệnh đề Chứa Lượng từ $\forall, \exists$ & Phủ định Tự động
* **Cú pháp chuẩn:**
  ```latex
  \LogicQuantifier{M1}[
    quant  = forall | exists,
    var    = x,
    domain = {1, 2, 3, 4} | R | Z | N,
    pred   = { x^2 - 5*x + 6 != 0 }
  ]
  ```
* **Khả năng mở rộng:** Khi `domain = R` và vị từ là phương trình/BPT bậc $\le 2$ (ví dụ $\forall x \in \mathbb{R},\ x^2 - 2x + 3 > 0$), tự động dùng biệt thức $\Delta$ trên `Rat` để **chứng minh chân trị Đúng/Sai ngay trên toàn trục thực $\mathbb{R}$** (không chỉ trên tập hữu hạn!) và xuất phản ví dụ thực cụ thể nếu Sai!

---

<a id="cmd-logickarnaugh"></a>
#### 6. `\LogicKarnaugh` — Bìa Karnaugh (2–4 Biến) & Rút gọn Boolean Tối thiểu
* **Cú pháp chuẩn:** `\LogicKarnaugh{<id>}[ vars = {A, B, C}, minterms = {0, 1, 2, 3, 5, 7}, dont-cares = {...} ]` *(hoặc `[ expr = {...} ]`)*

---

<a id="nhom-4"></a>
### 2.4. Nhóm 4 — Hệ thống Truy xuất Dot-Notation & Lược đồ Thuộc tính (3 lệnh)

<a id="cmd-setval"></a>
<a id="cmd-setprint"></a>
<a id="cmd-setget"></a>
#### Bộ Ba Truy Xuất Chuẩn Duy Nhất
* **`\SetVal{id.prop}`** *(hoặc `\SetVal[id=id.prop]`)*: Đọc thô $O(1)$ **mở rộng hoàn toàn (Fully Expandable)** trong `\edef`, `\inteval`, `\fpeval`. Không tự làm ấm Lazy Cache; trả `na` nếu thiếu.
* **`\SetPrint{id.prop}[ fmt = auto | tex | interval | set | raw, sep = semicolon | comma ]`**: Tự làm ấm Lazy Cache và in định dạng chuẩn SGK.
* **`\SetGet{id.prop}[ into = \macro ]`**: Tự làm ấm Lazy Cache và gán cục bộ vào macro đích (bảo vệ 15 tên macro hệ thống).

#### Bảng Tra Cứu Toàn Diện Thuộc Tính (`Property Schema`, `schema_version = 3`)

> **Thuộc tính chung:** Mọi đối tượng đều có `kind`, `schema_version` (`3`), `internal_uid` và `status`.

| Đối tượng (`kind`) | Thuộc tính Dot-Notation (`<id>.<property>`) | Ý nghĩa giá trị trả về |
| :--- | :--- | :--- |
| **`real-set`** | `tex`, `is_empty`, `is_all_reals`, `is_bounded`, `is_single_interval`, `interval_count`, `inf`, `sup`, `length`, `integer_count`, `integers`, `integer_sum`, `min_int`, `max_int` | Chuỗi LaTeX chuẩn tắc, cờ rỗng/bị chặn, cận, tổng độ dài, số lượng/danh sách/tổng các số nguyên. |
| **`param-cond`** | Toàn bộ thuộc tính `real-set` + `param`, `nonempty_cond`, `raw_cond` | Tập nghiệm $m$ dạng `real-set` (đếm số nguyên $m$ trực tiếp!) kèm điều kiện khác rỗng. |
| **`relation`** | `holds`, `witness`, `reason_tex` | Kết quả kiểm tra (`true`/`false`) và phần tử phản ví dụ nếu `false`. |
| **`finite-set`** | `card`, `is_empty`, `elements`, `min`, `max`, `sum`, `subset_count` | Lực lượng $n(A)$, danh sách phần tử, min/max/tổng, số tập con $2^n$. |
| **`power-set` / `between`** | `card`, `subsets`, `diff_card`, `is_valid` | Số lượng tập con / tập $X$ thỏa $A \subset X \subset B$ và danh sách tường minh. |
| **`cartesian`** | `card`, `pairs`, `is_reflexive`, `is_symmetric`, `is_antisymmetric`, `is_transitive`, `is_equivalence`, `is_partial_order` | Lực lượng, danh sách cặp và 6 cờ phân loại quan hệ nhị phân. |
| **`venn` / `venn-count`** | `universe_card`, `union_card`, `neither_card`, `exactly_1`, `exactly_2`, `at_least_2`, `region.<mask>.card`, `inter_min`, `inter_max`, `union_min`, `union_max`, `neither_min`, `neither_max` | Đầy đủ lực lượng 4/8 miền nguyên tử (`exact`) và các cận cực trị Fréchet (`bounds`). |
| **`logic-expr` / `logic-equiv`** | `var_count`, `row_count`, `true_count`, `false_count`, `class`, `class_tex`, `dnf`, `cnf`, `tex`, `holds`, `counterexample`, `counterexample_tex` | Phân loại mệnh đề, DNF/CNF, kết luận tương đương/suy diễn và phản ví dụ. |
| **`logic-cond`** | `truth_p`, `truth_q`, `p_implies_q`, `q_implies_p`, `is_equiv`, `relation_tex`, `counter_pq`, `counter_qp` | Tập chân trị $T_P, T_Q$, kết luận ĐK cần/đủ/cần và đủ cùng phản ví dụ từng chiều. |
| **`quantifier` / `karnaugh`** | `tex`, `negation_tex`, `truth_value`, `witness`, `counterexample`, `simplified_tex`, `group_count`, `minterms` | Mệnh đề lượng từ, phủ định tự động, chân trị trên tập hữu hạn lẫn $\mathbb{R}$, và rút gọn Karnaugh. |
| **`true-false`** | `source_id`, `seed`, `item_count`, `item.<i>.level`, `item.<i>.template`, `item.<i>.answer` | Bộ 4 mệnh đề Đúng/Sai THPT 2025+ ($i = 1, \dots, 4$). |

---

<a id="nhom-5"></a>
### 2.5. Nhóm 5 — Trình bày Sư phạm SGK, Bảng Chân trị & Khảo thí THPT 2025+ (9 lệnh)

<a id="cmd-setprintsteps"></a>
#### 1. `\SetPrintSteps` — Lời giải Tự luận Giải BPT, Phép toán Khoảng & Tham số $m$
* **Cú pháp:** `\SetPrintSteps{<id>}[ style = textbook | compact, show-integers = true ]`

<a id="cmd-setprintvennreport"></a>
#### 2. `\SetPrintVennReport` — Lời giải Bài toán Thực tế Biểu đồ Ven (Chính xác & Cực trị Min–Max)
* **Cú pháp:** `\SetPrintVennReport{<venn-id>}[ show-formula = true, show-table = true, style = textbook | compact ]`

<a id="cmd-setprintelements"></a>
#### 3. `\SetPrintElements` — In Danh sách Phần tử Tập Hữu hạn, $\mathcal{P}(A)$ hoặc $A \times B$
* **Cú pháp:** `\SetPrintElements{<id>}[ sep = semicolon | comma, wrap = true, max-items = all ]`

<a id="cmd-setprintbetween"></a>
#### 4. `\SetPrintBetween` — Lời giải Đếm & Liệt kê Tập $X$ Thỏa mãn $A \subset X \subset B$
* **Cú pháp:** `\SetPrintBetween{<between-id>}[ show-formula = true, list-all = true, style = textbook | compact ]`

<a id="cmd-logicprinttruthtable"></a>
#### 5. `\LogicPrintTruthTable` — Dựng Bảng Chân trị Chuẩn SGK
* **Cú pháp:** `\LogicPrintTruthTable{<expr-or-equiv-id>}[ labels = {Đ, S} | {T, F} | {1, 0}, show-subexprs = true, highlight-result = true, highlight-counter = true ]`

<a id="cmd-logicexplain"></a>
#### 6. `\LogicExplain` — Lời giải Tiếng Việt Cho ĐK Cần–Đủ, Phủ định Lượng từ, Đảo/Phản đảo & Suy diễn
* **Cú pháp:** `\LogicExplain{<id>}[ style = textbook | compact ]`

<a id="cmd-setbuildtruefalse"></a>
<a id="cmd-setprinttruefalseitems"></a>
<a id="cmd-setformatshortanswer"></a>
#### 7–9. Bộ 3 Lệnh Khảo thí Đề thi Tốt nghiệp THPT 2025+
* **`\SetBuildTrueFalse{<src-id>}[ seed = 0, into = <tf-id> ]`:** Sinh đúng 4 mệnh đề phân hóa `NB` $\to$ `TH` $\to$ `VD` $\to$ `VDC`, kiểm chứng $100\%$ bằng số học đầu mút / AST logic và chọn tất định qua `(seed + i - 1) mod k`.
* **`\SetPrintTrueFalseItems{<tf-id>}[ mode = student | key | solution, layout = 1col | 2col, show-levels = false ]`:** Chế độ `student` ẩn tuyệt đối đáp án, chứng cứ và mức độ.
* **`\SetFormatShortAnswer{<id>.<prop>}[ decimals = auto | 0..3, decimal-mark = comma | dot, into = \macro ]`:** Làm tròn nửa ra xa $0$ trên `BigInt`, chuẩn hóa `-0` $\to$ `0`, chặn chặt chuỗi vượt quá $4$ ô ký tự.

---

<a id="nhom-6"></a>
### 2.6. Nhóm 6 — Động cơ Đồ họa TikZ Chuẩn Z-Order 5 Lớp & Theme 3 Tầng (10 lệnh)

Driver `fastset-tikz-driver` tuân thủ **4 bảo chứng thẩm mỹ xuất bản**:
1. **Z-Order 5 Lớp Bất biến:** `Lớp 1 (Canvas/Fill/Vùng gạch bỏ)` $\to$ `Lớp 2 (Lưới & Đường gióng dọc)` $\to$ `Lớp 3 (Trục số / Vòng Ven / Đoạn giữ lại)` $\to$ `Lớp 4 (Ngoặc [ ] ( ) hoặc chấm ● ○ / Nút Hasse)` $\to$ `Lớp 5 (Nhãn đầu mút, số lượng miền Ven & Chú thích có Halo trùng bg)`. Tuyệt đối không còn cảnh nét gạch chéo hay vòng tròn cắt nát chữ số!
2. **Smart Context & Nhất quán Cú pháp:** $8$ lệnh vẽ đều nhận `{<id>}[...]`; tự nhận diện `\ifpgfpicture` để mở `tikzpicture` (`standalone`) hay `scope` (`embedded`).
3. **Theme Engine 3 Tầng Có `bg=` & `dark-theme=`:** Cho phép ghi đè tự do nền `bg=` trên theme con (kể cả kế thừa từ `blueprint-dark`), hỗ trợ `handwriting-sketch` (nét vẽ tay `random steps`) và họa tiết `pattern` sắc nét trên `exam-bw` khi in photocopy.
4. **Cố định Khung hình Beamer:** `step = beamer` đặt sẵn `\useasboundingbox` kèm đệm đáy an toàn và tự hạ cấp mượt về bước cuối khi biên dịch trên lớp `article`.

#### Bảng 5 Chủ đề Dựng sẵn (`preset`)

| Preset | Nền (`bg`) | Trục & Vòng Ven (`primary`) | Miền giữ lại (`kept`) & Tô sáng | Vùng gạch bỏ (`excluded`) |
| :--- | :--- | :--- | :--- | :--- |
| `sgk-vietnam` *(mặc định)* | `none` (trắng) | Nét đen `0.9pt`, ngoặc `[ ] ( )` đậm | Nét xanh/đỏ đậm `1.6pt`, Ven tô mờ 18% | Gạch chéo `///` đều thưa xám đậm |
| `exam-bw` | `none` (trắng) | Đen tuyền sắc nét tối ưu in photocopy | Nét đậm `1.8pt` đen, Ven dùng họa tiết `pattern` | Gạch chéo `///` mảnh sắc nét không bết |
| `modern-color` | `#FAFBFD` | Trục Slate, vòng Indigo | Xanh Teal / Cam Amber nổi bật | Gạch chéo Slate nhạt góc $60^\circ$ |
| `beamer-slide` | `none` | Nét dày `1.3pt`, phông chữ lớn | Đỏ tươi `2.2pt`, hộp bao cố định qua overlay | Gạch chéo thưa dễ nhìn từ cuối lớp |
| `blueprint-dark` | `#0F172A` *(ghi đè qua `bg=`)* | Trắng / Cyan sáng (`dark-theme=true`) | Vàng `#FACC15`, chữ tương phản WCAG AA | Gạch chéo Cyan mờ, `halo` trùng `bg` |

<a id="cmd-settikzset"></a>
<a id="cmd-settikzdefinestyle"></a>
#### 1–2. `\SetTikzSet` & `\SetTikzDefineStyle`
* `\SetTikzSet[ theme = sgk-vietnam, bg = <color|none>, bracket-style = vn, width = 8.5cm ]`
* `\SetTikzDefineStyle{<name>}[ preset = exam-bw, bg = ..., dark-theme = false, kept-style = {...} ]`

<a id="cmd-settikznumberline"></a>
#### 3. `\SetTikzNumberLine` — Trục số Thực Chuẩn SGK Việt Nam & Quốc tế
* **Cú pháp:** `\SetTikzNumberLine{<real-set-id>}[ width = 8.5cm, scale-mode = rank | linear, bracket-style = vn | dot, shade-excluded = true, highlight-kept = true, show-integers = false, stagger-labels = true, label-pos = below | above, show-origin = auto, theme = ... ]`

<a id="cmd-settikzcomparelines"></a>
#### 4. `\SetTikzCompareLines` — Chồng 2–4 Trục số Gióng Thẳng hàng
* **Cú pháp chuẩn nhất quán:** `\SetTikzCompareLines{ A, B, AB }[ width = 9cm, row-sep = 1.15cm, labels = { A, B, A \cap B }, align-guides = true, step = all | beamer | <k>, overlay-from = 1, theme = ... ]`

<a id="cmd-settikznumberhierarchy"></a>
#### 5. `\SetTikzNumberHierarchy` — Sơ đồ Bao hàm Hệ thống Tập số $\mathbb{N}^* \subset \mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$
* **Mục đích:** Vẽ trực quan các hình elip / chữ nhật bo góc lồng nhau biểu diễn hệ thống tập số chuẩn SGK Toán 10, tự động phân loại từng số trong `samples={...}` (như `3`, `0`, `-2`, `1/2`, `sqrt(2)`, `pi`) vào đúng miền sở hữu (ví dụ `0` nằm trong $\mathbb{N} \setminus \mathbb{N}^*$, `-2` trong $\mathbb{Z} \setminus \mathbb{N}$, `sqrt(2)` trong $\mathbb{R} \setminus \mathbb{Q}$)!
* **Cú pháp:** `\SetTikzNumberHierarchy{<id>}[ sets = {N*, N, Z, Q, R}, samples = {3, 0, -2, 1/2, sqrt(2)}, width = 8.5cm, theme = ... ]`

<a id="cmd-settikzvenn"></a>
#### 6. `\SetTikzVenn` — Biểu đồ Ven 2 Tập & 3 Tập Tự động Tô miền
* **Cú pháp:** `\SetTikzVenn{<venn-or-count-id>}[ width = 6.8cm, mode = auto | counts | elements | none, shade = {<expr>}, show-universe = true, show-totals = false, theme = ... ]`

<a id="cmd-settikzhasse"></a>
<a id="cmd-settikzcartesian"></a>
<a id="cmd-logictikzkarnaugh"></a>
<a id="cmd-settikzexportcoords"></a>
#### 7–10. Biểu đồ Hasse, Lưới Đề-các, Bìa Karnaugh & Xuất Tọa độ
* **`\SetTikzHasse{<powerset-or-rel-id>}[ orientation = up | down, level-sep = 1.2cm, sibling-sep = 1.1cm, theme = ... ]`**
* **`\SetTikzCartesian{<cart-id>}[ cell-size = 8mm, show-relation = true, show-pairs = false, theme = ... ]`**
* **`\LogicTikzKarnaugh{<km-id>}[ cell-size = 9mm, show-groups = true, show-indices = false, theme = ... ]`**
* **`\SetTikzExportCoords{<id>}[ prefix = {}, width = ... ]`**

---

<a id="phan-3"></a>
## Phần 3. Bộ 4 Kịch bản Thực chiến Hoàn chỉnh (Có Bảng Đối chiếu Chuẩn)

Tất cả ví dụ dưới đây đều **độc lập $100\%$** (chỉ cần `\usepackage{fastset}` và `\usepackage{fontspec}` trên `LuaLaTeX`/`XeLaTeX`, hoặc `\usepackage[T5]{fontenc}` trên `pdfLaTeX`).

<a id="mwe-1"></a>
### 3.1. Kịch bản 1 — Giải BPT sang Khoảng, Giao/Hiệu/Phần bù, Chồng 3 Trục số & Khảo thí 2025+

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastset}
\begin{document}
\section*{Bài toán 1: Giải BPT sang Khoảng thực & Phép toán Tập hợp (Toán 10)}

% 1. Giải trực tiếp 2 bất phương trình thành tập con của R
\SetFromIneq{A}[var=x, expr={abs(x - 2) <= 3}]
\SetFromIneq{B}[var=x, expr={x^2 - 7*x + 10 < 0}]
\SetEval{AB}[expr={A \cap B}]
\SetEval{AdB}[expr={A \setminus B}]
\SetEval{CompA}[expr={C(A)}]

% 2. Vẽ chồng 3 trục số gióng thẳng hàng chuẩn SGK Việt Nam
\SetTikzCompareLines{A, B, AB}[
  theme        = sgk-vietnam,
  width        = 8.5cm,
  align-guides = true,
  labels       = { A = [-1; 5], B = (2; 5), A \cap B }
]

% 3. Lời giải tự luận & Khảo thí THPT 2025+
\SetPrintSteps{A}[style=compact]
\SetPrintSteps{AB}[style=textbook, show-integers=true]
Ta có $A \setminus B = \SetPrint{AdB.tex}$ và $C_{\mathbb{R}} A = \SetPrint{CompA.tex}$.

\SetBuildTrueFalse{AB}[seed=2026, into=tf1]
\SetPrintTrueFalseItems{tf1}[mode=student, layout=2col]
\SetPrintTrueFalseItems{tf1}[mode=solution, show-levels=true]
Tổng các số nguyên thuộc $A \cap B$ (Phần III):
\fbox{\textbf{\SetFormatShortAnswer{AB.integer_sum}}}.
\end{document}
```

**Bảng đối chiếu kết quả chuẩn:** $A = [-1; 5]$, $B = (2; 5)$ $\cdot$ $A \cap B = (2; 5)$ có $2$ số nguyên $\{3; 4\}$, tổng $= 7$ $\cdot$ $A \setminus B = [-1; 2] \cup \{5\}$ (có $5$ số nguyên $\{-1; 0; 1; 2; 5\}$) $\cdot$ $C_{\mathbb{R}} A = (-\infty; -1) \cup (5; +\infty)$.

---

<a id="mwe-2"></a>
### 3.2. Kịch bản 2 — Bài toán Khoảng chứa Tham số $m$ (Vận dụng cao Toán 10)

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastset}
\begin{document}
\section*{Bài toán 2: Tìm tham số $m$ cho $A = [m - 1; m + 3]$ và $B = (2; 5]$}

\SetParamInterval{Am}[param=m, expr={[m - 1; m + 3]}]
\SetReal{B}[expr={(2; 5]}]

\SetParamCondition{mNonEmpty}[cond={Am \cap B != empty}, domain-m={[-5; 10]}]
\SetParamCondition{mSub}[cond={B \subset Am}]
\SetParamCondition{mLen}[cond={length(Am \cap B) = 2}]

\SetPrintSteps{mNonEmpty}[style=textbook, show-integers=true]
\SetTikzNumberLine{mNonEmpty}[theme=modern-color, width=7.5cm, show-integers=true]

Điều kiện $B \subset A \iff m \in \SetPrint{mSub.tex}$;
độ dài $A \cap B$ bằng $2 \iff m \in \SetPrint{mLen.tex}$.
Số giá trị nguyên của $m \in [-5; 10]$ để $A \cap B \neq \varnothing$:
\fbox{\textbf{\SetFormatShortAnswer{mNonEmpty.integer_count}}}.
\end{document}
```

**Bảng đối chiếu kết quả chuẩn:** $A \cap B \neq \varnothing \iff m \in (-1; 6]$ (có **7 giá trị nguyên** $\{0..6\}$ trong $[-5; 10]$) $\cdot$ $B \subset A \iff m \in [2; 3]$ $\cdot$ $\text{length}(A \cap B) = 2 \iff m \in \{1; 4\}$.

---

<a id="mwe-3"></a>
### 3.3. Kịch bản 3 — Biểu đồ Ven 3 Tập, Cực trị Min–Max Ven & Đếm tập $A \subset X \subset B$

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastset}
\begin{document}
\section*{Bài toán 3: Biểu đồ Ven 3 Tập, Cực trị Fréchet & Tập hợp $A \subset X \subset B$}

% 1. Bài toán thực tế 45 HS lớp 10A
\SetVennCount{Lop10A}[
  universe = 45, sets = {T, L, H},
  labels   = {T={Toán}, L={Lý}, H={Hóa}},
  counts   = {T:25, L:20, H:18, T&L:10, L&H:8, T&H:7, T&L&H:4}
]
\SetTikzVenn{Lop10A}[theme=modern-color, mode=counts, shade={(T \cup L) \setminus H}, show-totals=true]
\SetPrintVennReport{Lop10A}[show-formula=true, show-table=true]

% 2. Cực trị Min-Max giao 2 tập (45 HS, 30 giỏi Toán, 25 giỏi Văn)
\SetVennCount{MM}[mode=bounds, universe=45, sets={T, V}, labels={T={Toán}, V={Văn}}, counts={T:30, V:25}]
Số HS giỏi cả 2 môn ít nhất là $\SetVal{MM.inter_min}$ và nhiều nhất là $\SetVal{MM.inter_max}$.

% 3. Đếm & liệt kê tập X thỏa A \subset X \subset B
\SetFinite{A0}[elements={1, 2}]
\SetFinite{B0}[elements={1, 2, 3, 4, 5}]
\SetBetween{Xset}[lower=A0, upper=B0]
\SetPrintBetween{Xset}[show-formula=true, list-all=true]
\end{document}
```

**Bảng đối chiếu kết quả chuẩn:** `Lop10A`: hợp $= 42$, ngoài $= 3$, đúng 1 môn $= 25$, đúng 2 môn $= 13$, cả 3 môn $= 4$ $\cdot$ `MM`: $10 \le n(T \cap V) \le 25$ $\cdot$ `Xset`: $|B \setminus A| = 3 \implies$ có $2^3 = 8$ tập hợp $X$.

---

<a id="mwe-4"></a>
### 3.4. Kịch bản 4 — Điều kiện Cần–Đủ, Phủ định Lượng từ $\forall/\exists$ & Bảng Chân trị

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastset}
\begin{document}
\section*{Bài toán 4: Mệnh đề, Điều kiện Cần–Đủ, Lượng từ & Hệ thống Tập số}

% 1. Phân tích Điều kiện Cần - Đủ từ tập chân trị
\LogicCondition{cd1}[var=x, domain=R, p={x = 2}, q={x^2 - 5*x + 6 = 0}]
\LogicExplain{cd1}[style=textbook]

% 2. Phủ định lượng từ trên tập hữu hạn & trên toàn trục R
\LogicQuantifier{M1}[quant=forall, var=x, domain={1, 2, 3, 4}, pred={x^2 - 5*x + 6 != 0}]
\LogicQuantifier{M2}[quant=forall, var=x, domain=R, pred={x^2 - 2*x + 3 > 0}]
\LogicExplain{M1}[style=textbook]
Mệnh đề $M_2$ trên $\mathbb{R}$ có chân trị: \SetPrint{M2.truth_value}.

% 3. Bảng chân trị chứng minh luật phản đảo & sơ đồ tập hợp số
\LogicExpr{PhanDao}[vars={P, Q}, expr={(P => Q) <=> (~Q => ~P)}]
\LogicPrintTruthTable{PhanDao}[labels={Đ, S}, show-subexprs=true]
\SetTikzNumberHierarchy{NumH}[samples={3, 0, -2, 1/2, sqrt(2)}, width=8cm, theme=sgk-vietnam]
\end{document}
```

**Bảng đối chiếu kết quả chuẩn:** `cd1`: $T_P = \{2\} \subsetneq T_Q = \{2; 3\} \implies P(x)$ là **điều kiện đủ** (không cần) để có $Q(x)$, phản ví dụ chiều đảo $x = 3$ $\cdot$ `M1`: Sai (phản ví dụ $x = 2$), phủ định $\exists x \in \{1;2;3;4\}, x^2-5x+6=0$ là Đúng $\cdot$ `M2`: Đúng ($\Delta' = -2 < 0$) $\cdot$ `PhanDao`: `tautology`.

---

<a id="phan-4"></a>
## Phần 4. Đặc tả Kiến trúc & Triển khai Lõi (Dành cho Maintainer)

<a id="muc-4-1"></a>
### 4.1. Kiến trúc 7 lớp (7-Layer DAG) & Động cơ Đầu mút Tôpô Chính xác

| Tầng | Trách nhiệm cốt lõi | Phụ thuộc |
| :--- | :--- | :--- |
| **L0 · Kernel** | `BigInt` cơ số $10^4$ (cho $2^n$), `Rat` (`p/q`), `QuadRad` ($a+b\sqrt{d}$), đầu mút tôpô `Endpoint(val, tex, closed, inf_flag)`, PRNG, 20 `l3msg` | TeX, `expl3` |
| **L1 · Parser** | Dual-entry `l3keys` dispatcher, parser khoảng thực, BPT đại số, Set-Builder, biểu thức tập hợp, AST logic & lượng từ | L0 |
| **L2 · Object Store** | Sổ đăng ký ID toàn cục (`l3prop`), Atomic Commit (`Fail-Before-Commit`), `internal_uid`, bộ đệm Lazy Cache | L0 |
| **L3 · Data Services** | Bộ chuẩn hóa Sweep-Line `Normalize`, ánh xạ trục `NumberLineRank`, phân hoạch Ven 4/8 miền, tách AST con | L0, L2 |
| **L4 · Solver Engines** | 7 bộ giải độc lập: `RealIntervalAlgebra`, `IneqToSetSolver`, `ParamIntervalSolver`, `FiniteAndBetween`, `VennAndBounds`, `LogicAndCondition`, `QuantifierAndKarnaugh` | L0, L2, L3 |
| **L5 · Data Contract** | Kiểm tra kiểu, truy vấn Dot-Notation (`schema_version=3`), xuất bản ghi cấu trúc thuần | L2, L3, L4 |
| **L6 · Frontend & Drivers** | 40 lệnh LaTeX2e (`\Set...`/`\Logic...`), `fastset-table-driver`, `fastset-exam` (THPT 2025+), `fastset-tikz-driver` (Z-Order 5 lớp & Theme 3 tầng) | L1, L5 |

<a id="muc-4-2"></a>
### 4.2. Thuật toán Cốt lõi: Giải BPT, Tham số $m$, Ven/Fréchet, Điều kiện Cần–Đủ & Rank Trục số

* **Giải BPT sang `real-set` (`IneqToSetSolver`):**
  * Bậc 1 $ax + b \lessgtr 0$: chia cho $a \ne 0$ (đảo chiều khi $a < 0$).
  * Bậc 2 $ax^2 + bx + c \lessgtr 0$: tính $\Delta = b^2 - 4ac$ trên `Rat`, sinh nghiệm chính xác trên `Rat` hoặc `QuadRad`, xét dấu ngoài/trong hai nghiệm theo dấu $a$.
  * Trị tuyệt đối $\lvert ax + b\rvert \le c \iff -c \le ax + b \le c$ (trả `empty` nếu $c < 0$); $\lvert ax+b\rvert \ge c \iff ax+b \le -c \lor ax+b \ge c$ (trả `R` nếu $c \le 0$).
  * Phân thức $\frac{P(x)}{Q(x)} \lessgtr 0$: tìm mọi nghiệm tử/mẫu (mút của $Q(x)=0$ **luôn mở `closed=false`**!), lập bảng xét dấu trên các khoảng liên tiếp và hợp các khoảng thỏa mãn bằng Sweep-Line.
* **Giải Tham số $m$ (`ParamIntervalSolver`):** Quy mọi điều kiện đóng/mở biên về hội/tuyển các bất phương trình tuyến tính trên `Rat`; riêng `length(A \cap B) = L` giải phương trình mảnh tuyến tính $\min(a_2(m), b_2) - \max(a_1(m), b_1) = L$ trên từng miền thứ tự tương đối của các đầu mút.
* **Ven Chính xác & Cực trị Fréchet (`VennAndBounds`):** Chế độ `exact` giải hệ $4$ hoặc $8$ ẩn nguyên không âm bằng Gauss trên `Rat`; chế độ `bounds` áp dụng trực tiếp định lý Fréchet cho 2 tập ($\max(0, n(A)+n(B)-N) \le n(A\cap B) \le \min(n(A), n(B))$) và bất đẳng thức bao hàm 3 tập.
* **Phân tích Điều kiện Cần–Đủ (`LogicCondition`):** Đánh giá $T_P, T_Q$ thành 2 đối tượng tập hợp, gọi bộ kiểm tra bao hàm `SetRelation` theo cả 2 chiều ($T_P \subset T_Q$ và $T_Q \subset T_P$), trích xuất phần tử đầu tiên trong $T_P \setminus T_Q$ làm `counter_pq` và trong $T_Q \setminus T_P$ làm `counter_qp`.
* **Visual Rank Mapping Trục số:** Tập hợp mọi đầu mút hữu hạn phân biệt từ 1 trục (hoặc cả 2–4 trục trong `\SetTikzCompareLines`), sắp tăng dần và ánh xạ đều vào $[0.14W, 0.86W]$ (chừa $14\%$ đuôi vô cực mỗi bên) để các trục gióng dọc thẳng tắp và không bao giờ chồng nhãn.

<a id="muc-4-3"></a>
### 4.3. Bảng Ánh xạ Đầy đủ 40 Lệnh Người dùng $\leftrightarrow$ Hàm Lõi `expl3`

| Nhóm | Lệnh Công khai (`LaTeX2e`) | Entry Point Lõi (`expl3`) | Module Nguồn |
| :--- | :--- | :--- | :--- |
| **1. Khoảng &** | `\SetReal` / `\SetFromIneq` | `\fastset_real_new:nn`, `\fastset_ineq_solve:nn` | `fastset-real.sty`, `fastset-ineq.sty` |
| **Tham số $m$** | `\SetEval` / `\SetRelation` | `\fastset_eval_run:nn`, `\fastset_relation_check:nn` | `fastset-real.sty` |
| | `\SetParamInterval` / `\SetParamCondition` | `\fastset_param_new:nn`, `\fastset_param_solve:nn` | `fastset-param.sty` |
| **2. Hữu hạn** | `\SetFinite` / `\SetPowerSet` | `\fastset_finite_new:nn`, `\fastset_finite_powerset:nn` | `fastset-finite.sty` |
| **& Ven** | `\SetBetween` / `\SetCartesian` | `\fastset_finite_between:nn`, `\fastset_finite_cartesian:nn` | `fastset-finite.sty` |
| | `\SetVenn` / `\SetVennCount` | `\fastset_venn_from_sets:nn`, `\fastset_venn_from_counts:nn` | `fastset-venn.sty` |
| **3. Logic &** | `\LogicExpr` / `\LogicEquiv` | `\fastset_logic_new:nn`, `\fastset_logic_equiv:nn` | `fastset-logic.sty` |
| **Lượng từ** | `\LogicTransform` / `\LogicCondition` | `\fastset_logic_transform:nn`, `\fastset_logic_condition:nn` | `fastset-logic.sty`, `fastset-condition.sty` |
| | `\LogicQuantifier` / `\LogicKarnaugh` | `\fastset_logic_quantifier:nn`, `\fastset_logic_karnaugh:nn` | `fastset-quantifier.sty`, `fastset-karnaugh.sty` |
| **4. Truy xuất** | `\SetVal` / `\SetPrint` / `\SetGet` | `\fastset_query_value:n`, `_print:nn`, `_get:nn` | `fastset-access.sty` |
| **5. Sư phạm** | `\SetPrintSteps` / `\SetPrintVennReport` | `\fastset_print_steps:nn`, `_print_venn_report:nn` | `fastset-table-driver.sty` |
| **& Khảo thí** | `\SetPrintElements` / `\SetPrintBetween` | `\fastset_print_elements:nn`, `_print_between:nn` | `fastset-table-driver.sty` |
| | `\LogicPrintTruthTable` / `\LogicExplain` | `\fastset_print_truth_table:nn`, `_explain_logic:nn` | `fastset-table-driver.sty` |
| | `\SetBuildTrueFalse` / `_Print...` / `_ShortAnswer` | `\fastset_exam_build_tf:nn`, `_print_tf:nn`, `_short_answer:nn` | `fastset-exam.sty` |
| **6. Đồ họa** | `\SetTikzSet` / `\SetTikzDefineStyle` | `\fastset_tikz_set:n`, `_style_define:nn` | `fastset-tikz-themes.code.tex` |
| **TikZ** | `\SetTikzNumberLine` / `\SetTikzCompareLines` | `\fastset_tikz_number_line:nn`, `_compare_lines:nn` | `fastset-tikz-driver.sty` |
| | `\SetTikzNumberHierarchy` / `\SetTikzVenn` | `\fastset_tikz_hierarchy:nn`, `_venn:nn` | `fastset-tikz-driver.sty` |
| | `\SetTikzHasse` / `\SetTikzCartesian` | `\fastset_tikz_hasse:nn`, `_cartesian:nn` | `fastset-tikz-driver.sty` |
| | `\LogicTikzKarnaugh` / `\SetTikzExportCoords` | `\fastset_tikz_karnaugh:nn`, `_export_coords:nn` | `fastset-tikz-driver.sty` |

<a id="muc-4-4"></a>
### 4.4. Quy ước Dễ nhầm lẫn (Gotchas) & Danh mục Chẩn đoán Lỗi (`l3msg`)

* **Gotchas cần nhớ:** (1) Bọc `{...}` quanh mọi danh sách có dấu phẩy (`elements={1,2,3}`, `counts={T:25, L:20}`, `labels={A, B, A\cap B}`); (2) Mút của mẫu số trong `\SetFromIneq` luôn mở; (3) `\SetVal` không tự làm ấm Lazy Cache; (4) Tất cả 8 lệnh vẽ TikZ luôn đặt `{<id>}` (hoặc `{A, B, AB}`) ở đối số đầu trước `[...]`.
* **Mã lỗi chuẩn `l3msg` (20 mã):** `conflicting-id`, `missing-id`, `invalid-id`, `duplicate-id`, `unknown-id`, `wrong-object-kind`, `unknown-key`, `missing-required-key`, `incompatible-option`, `invalid-interval-syntax`, `invalid-ineq-syntax`, `division-by-zero`, `mixed-set-types`, `unbounded-finite-operation`, `inconsistent-venn-counts`, `invalid-logic-syntax`, `too-many-logic-vars`, `insufficient-tf-candidates`, `short-answer-overflow`, `protected-macro-target`.