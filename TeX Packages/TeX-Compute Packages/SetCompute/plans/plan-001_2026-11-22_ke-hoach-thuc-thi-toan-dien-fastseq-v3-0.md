# KẾ HOẠCH THỰC THI KỸ THUẬT TOÀN DIỆN (`plan-007`)

## Xây Dựng Hệ Sinh Thái `fastSet` v3.0 — Tập Hợp, Trục Số Thực, Tham Số $m$, Biểu Đồ Ven, Logic Mệnh Đề & Đồ Họa TikZ Chuẩn Xuất Bản (`expl3`)

* **Mã kế hoạch:** `plan-007`
* **Ngày lập:** `2026-11-22`
* **Tài liệu đặc tả nguồn (SSOT):** `design/design_06_2026-11-22_api_fastset_v3_master.md` (`fastSet` v3.0, `schema_version = 3`)
* **Tên gói & Module `expl3`:** `fastset.sty` · tiền tố lệnh người dùng `\Set...` & `\Logic...` · module nội bộ `fastset`
* **Chế độ triển khai:** **Greenfield / Clean-Slate Architecture** — xây dựng sạch thuần `expl3` (Zero Lua Runtime, Zero `--shell-escape`, Zero External Package Dependency).
* **Phạm vi bao phủ:** $100\%$ — Toàn bộ **40 lệnh công khai**, **11 lược đồ Payload**, **7 bộ giải chuyên biệt**, **5 Theme Preset (hỗ trợ `bg=` & `dark-theme=`)**, **Z-Order 5 lớp**, **20 mã lỗi `l3msg`** và **4 kịch bản MWE đối chiếu chuẩn**.

---

## MỤC LỤC KẾ HOẠCH

1. [Kiến trúc Tổng thể, Cây Module & Ma trận Bao phủ 100%](#phan-1)
2. [Phase 1 — Hạ tầng Số học `Rat`/`QuadRad`/`Endpoint`, Parser & Store (`L0`–`L2`, `L5`)](#phan-2)
3. [Phase 2 — Khoảng Thực, Giải BPT, Tham số $m$, Tập Hữu hạn & Biểu đồ Ven (`L3`–`L4` Phần A)](#phan-3)
4. [Phase 3 — Logic Mệnh đề, Điều kiện Cần–Đủ, Lượng từ & Bìa Karnaugh (`L3`–`L4` Phần B)](#phan-4)
5. [Phase 4 — Driver Bảng biểu, Lời giải Tự luận SGK & Khảo thí THPT 2025+ (`L6 Text`)](#phan-5)
6. [Phase 5 — Driver Đồ họa TikZ Chuẩn Z-Order 5 Lớp & Theme 3 Tầng (`L6 Graphics`)](#phan-6)
7. [Ma trận 20 Ca Biên & Bộ 28 Kịch bản Kiểm thử Đa Engine (`qa/`)](#phan-7)
8. [Lộ trình Thực thi Theo 6 Sprint Nguyên tử & Tiêu chí Nghiệm thu (`DoD`)](#phan-8)

---

<a id="phan-1"></a>
## Phần 1: Kiến trúc Tổng thể, Cây Module & Ma trận Bao phủ 100%

### 1.1. Cây Cấu trúc Tệp Mục tiêu (Modular File Tree)

Tách rạch ròi tầng lõi tính toán (`src/`, tuyệt đối sạch TikZ, sạch màu, sạch chuỗi tiếng Việt) và tầng trình bày (`drivers/`), sẵn sàng kiểm thử tự động trên 3 engine bằng `l3build`:

```text
fastset/
├── src/
│   ├── fastset.sty                        # [L6] Entry wrapper hợp nhất L0-L5 + 3 drivers (không có preamble options)
│   ├── fastset-kernel.sty                 # [L0] BigInt (2^n), Rat (p/q), QuadRad (a+b\sqrt{d}), Endpoint tôpô, PRNG, 20 l3msg
│   ├── fastset-parser.sty                 # [L1] Dual-Entry l3keys dispatcher, parser khoảng, BPT, Set-Builder, biểu thức tập & logic
│   ├── fastset-store.sty                  # [L2] Global l3prop registry, Atomic Commit, internal_uid, Lazy Cache
│   ├── fastset-real.sty                   # [L3-L4] Sweep-Line Normalize, \SetReal, \SetEval (kể cả \cap Z/N), \SetRelation
│   ├── fastset-ineq.sty                   # [L4] \SetFromIneq (bậc 1, bậc 2, trị tuyệt đối, phân thức, hệ and/or)
│   ├── fastset-param.sty                  # [L4] \SetParamInterval & \SetParamCondition (7 dạng tìm tham số m)
│   ├── fastset-finite.sty                 # [L4] \SetFinite (liệt kê + Set-Builder), \SetPowerSet, \SetBetween, \SetCartesian
│   ├── fastset-venn.sty                   # [L4] \SetVenn (4/8 miền phần tử) & \SetVennCount (Gauss chính xác + cực trị Fréchet)
│   ├── fastset-logic.sty                  # [L4] \LogicExpr (AST, bảng chân trị, DNF/CNF), \LogicEquiv, \LogicTransform
│   ├── fastset-condition.sty              # [L4] \LogicCondition (giải T_P, T_Q & phân tích ĐK cần / ĐK đủ / ĐK cần và đủ)
│   ├── fastset-quantifier.sty             # [L4] \LogicQuantifier (phủ định \forall/\exists & kiểm chứng trên tập hữu hạn lẫn R)
│   ├── fastset-karnaugh.sty               # [L4] \LogicKarnaugh (mã Gray 2-4 biến & Quine-McCluskey nhóm cuốn biên)
│   └── fastset-access.sty                 # [L5] \SetVal (expandable), \SetPrint, \SetGet & Data Contract v3
├── drivers/
│   ├── fastset-table-driver.sty           # [L6] 6 lệnh bảng chân trị, báo cáo Ven, lời giải khoảng/m, tập X & logic
│   ├── fastset-exam.sty                   # [L6] 3 lệnh khảo thí THPT 2025+ (Đúng/Sai 4 mức & Trả lời ngắn <= 4 ô)
│   ├── fastset-tikz-themes.code.tex       # [L6] 5 Preset Theme (hỗ trợ bg=, dark-theme=, handwriting) & 11 màu RGB
│   └── fastset-tikz-driver.sty            # [L6] Z-Order 5 lớp, Smart Context, Visual Rank & 10 lệnh TikZ
├── tests/                                 # 28 bộ kiểm thử tự động (T-01 -> T-28) chạy qua l3build
├── examples/                              # 4 kịch bản MWE chuẩn (3.1 -> 3.4) & showcase đa phong cách
└── qa/                                    # Runner đa engine (pdfLaTeX, XeLaTeX, LuaLaTeX) & lint_dag.py
```

### 1.2. Ma trận Kiểm soát Độ phủ $100\%$ (`40 / 40` Lệnh Công khai)

| Nhóm | Số lệnh | Danh sách Lệnh | Module Nguồn | Sprint |
| :--- | :---: | :--- | :--- | :---: |
| **1. Khoảng & Tham số $m$** | 6 | `\SetReal`, `\SetFromIneq`, `\SetEval`, `\SetParamInterval`, `\SetParamCondition`, `\SetRelation` | `real`, `ineq`, `param` | Sprint 2 |
| **2. Hữu hạn & Ven** | 6 | `\SetFinite`, `\SetPowerSet`, `\SetBetween`, `\SetCartesian`, `\SetVenn`, `\SetVennCount` | `finite`, `venn` | Sprint 3 |
| **3. Logic & Lượng từ** | 6 | `\LogicExpr`, `\LogicEquiv`, `\LogicTransform`, `\LogicCondition`, `\LogicQuantifier`, `\LogicKarnaugh` | `logic`, `condition`, `quantifier`, `karnaugh` | Sprint 4 |
| **4. Truy xuất** | 3 | `\SetVal`, `\SetPrint`, `\SetGet` | `access` | Sprint 1 |
| **5. Sư phạm & Khảo thí** | 9 | `\SetPrintSteps`, `\SetPrintVennReport`, `\SetPrintElements`, `\SetPrintBetween`, `\LogicPrintTruthTable`, `\LogicExplain`, `\SetBuildTrueFalse`, `\SetPrintTrueFalseItems`, `\SetFormatShortAnswer` | `table-driver`, `exam` | Sprint 5 |
| **6. Đồ họa TikZ** | 10 | `\SetTikzSet`, `\SetTikzDefineStyle`, `\SetTikzNumberLine`, `\SetTikzCompareLines`, `\SetTikzNumberHierarchy`, `\SetTikzVenn`, `\SetTikzHasse`, `\SetTikzCartesian`, `\LogicTikzKarnaugh`, `\SetTikzExportCoords` | `tikz-themes`, `tikz-driver` | Sprint 6 |
| **TỔNG CỘNG** | **40** | **100% bám sát SSOT `design_06_2026-11-22_api_fastset_v3_master.md`** | **18 tệp nguồn** | **6 Sprint** |

---

<a id="phan-2"></a>
## Phần 2: Phase 1 — Hạ tầng Số học `Rat`/`QuadRad`/`Endpoint`, Parser & Store (`L0`–`L2`, `L5`)

### Task 1.1 — Kernel Số học Tôpô Chính xác (`src/fastset-kernel.sty`)
* **`BigInt` cơ số $10^4$ & `Rat` (`p/q` tối giản):** Dùng cho $2^n$ (tập lũy thừa cỡ lớn), phép toán đầu mút phân số, hệ khử Gauss Ven và làm tròn Half-Away-From-Zero cho `\SetFormatShortAnswer`.
* **`QuadRad` ($a + b\sqrt{d}$):** So sánh chính xác hai giá trị căn bậc hai $a_1 + b_1\sqrt{d_1}$ và $a_2 + b_2\sqrt{d_2}$ (bằng chuyển vế bình phương dấu chính xác trên `Rat`, không phụ thuộc `l3fp`!) để chuẩn hóa đầu mút chứa căn thức như $[1 - \sqrt{2}; \sqrt{3})$ hoặc nghiệm BPT bậc 2 có $\Delta$ không chính phương.
* **Cấu trúc Đầu mút Tôpô `Endpoint`:** Bộ 4 `{<inf_flag>}{<val_quadrad>}{<tex_display>}{<closed_bool>}` với `inf_flag` $\in \{-1, 0, +1\}$.
  * Hàm so sánh toàn phần `\fastset_ep_cmp:nn` trả về `-1, 0, 1` theo giá trị số học; hàm tính số nguyên biên `\fastset_ep_ceil_int:nnN` và `\fastset_ep_floor_int:nnN` (có xử lý chặt biên mở: với mút trái mở `(2`, số nguyên nhỏ nhất là `3`; với mút trái đóng `[2`, số nguyên nhỏ nhất là `2`).
* **PRNG & 20 thông báo `l3msg`:** LCG MINSTD đồng nhất trên cả 3 engine TeX; đăng ký đầy đủ 20 mã lỗi `l3msg` chuẩn hóa.

### Task 1.2 — Dual-Entry Parser & 5 Bộ Phân tích Ngữ pháp (`src/fastset-parser.sty`)
* **Dual-Entry Dispatcher (`\fastset_dispatch_target_keys:nnnN`):** Thống nhất 2 dạng gọi `\Cmd{id}[keys]` và `\Cmd[id=id, keys]`; phát lỗi `conflicting-id` nếu trùng đích; xác thực regex `[A-Za-z][A-Za-z0-9_-]*` và chặn 8 từ khóa cấm.
* **5 Bộ Parser Chuyên biệt:**
  1. *Parser Khoảng thực:* Đọc `(a;b)`, `[a;b]`, `[a;b)`, `(a;b]`, `{a}`, `empty`, `R`, `-inf`, `+inf`, phép hợp `\cup`/`U`, tách đầu mút bằng `;` hoặc `,` ngoài ngoặc.
  2. *Parser BPT đại số (`\SetFromIneq`):* Phân tích bậc 1, bậc 2, `abs(ax+b)`, phân thức `P(x)/Q(x)`, quan hệ `<, <=, >, >=, =, !=`, tổ hợp `and`/`or`.
  3. *Parser Biểu thức Tập hợp (`\SetEval`):* Phân cấp ưu tiên `C(...)`/`~` $>$ `\cap` $>$ `\setminus` $>$ `\Delta` $>$ `\cup`, nhận diện hằng tập `R`, `Z`, `N`, `N*`, `empty`.
  4. *Parser Set-Builder (`\SetFinite[rule=...]`):* Tách biến, miền (`N`, `N*`, `Z`) và vị từ điều kiện (`<=`, `mod`, `|`, `prime(x)`, phương trình bậc 1–2).
  5. *Parser AST Logic (`\LogicExpr` & `\LogicQuantifier`):* Phân cấp ưu tiên chuẩn `~` $>$ `/\` $>$ `\/` $>$ `xor` $>$ `=>` $>$ `<=>`, tự động thu thập danh sách biểu thức con không trùng lặp theo thứ tự hậu tố (post-order).

### Task 1.3 — Store Nguyên tử, Lazy Cache & Bộ Ba Truy xuất (`fastset-store.sty`, `fastset-access.sty`)
* **Store (`Fail-Before-Commit`):** Ghi vào `\l__fastset_scratch_prop`, chỉ `commit` khi không lỗi, gán `schema_version=3` và `internal_uid`.
* **Bộ Ba Truy xuất:**
  * `\SetVal`: `\NewExpandableDocumentCommand` tra cứu $O(1)$ không kích hoạt Lazy Cache (trả `na` khi thiếu).
  * `\SetPrint`: Tự làm ấm Lazy Cache, hỗ trợ `auto`, `tex`, `interval`, `set`, `raw` và dấu tách `sep = semicolon | comma`.
  * `\SetGet`: Gán cục bộ theo nhóm TeX; bảo vệ 15 tên macro hệ thống (`def`, `edef`, `gdef`, `xdef`, `let`, `box`, `begin`, `end`, `document`, `section`, `SetVal`, `SetPrint`, `SetGet`, `SetReal`, `SetFormatShortAnswer`).

---

<a id="phan-3"></a>
## Phần 3: Phase 2 — Khoảng Thực, Giải BPT, Tham số $m$, Tập Hữu hạn & Biểu đồ Ven (`L3`–`L4` Phần A)

### Task 2.1 — Đại số Khoảng thực Sweep-Line (`src/fastset-real.sty`)
* **Chuẩn hóa Hợp Rời rạc (`Normalize`):** Sắp xếp danh sách khoảng theo mút trái tăng dần; gộp hai khoảng liên tiếp $(a_1, b_1)$ và $(a_2, b_2)$ nếu $a_2 < b_1$, hoặc $a_2 = b_1$ và ít nhất một trong hai mút $b_1, a_2$ đóng.
* **Bốn Phép toán Đóng:**
  * `Complement`: Từ $I_1 \cup \dots \cup I_k$, sinh các khoảng bù xen kẽ bằng cách **đảo ngược trạng thái đóng/mở** của từng đầu mút hữu hạn (`[` $\leftrightarrow$ `)`, `]` $\leftrightarrow$ `(`).
  * `Union`: Hợp danh sách khoảng của $A$ và $B$ rồi chạy `Normalize`.
  * `Intersect`: Duyệt hai con trỏ $O(|A| + |B|)$ giao từng cặp khoảng và giữ mút chặt hơn (`closed` khi và chỉ khi cả hai mút tại điểm đó cùng `closed`).
  * `Diff` & `SymDiff`: Tính qua $A \setminus B = A \cap C_{\mathbb{R}} B$ và $A \Delta B = (A \setminus B) \cup (B \setminus A)$.
* **Tập số nguyên trong khoảng (`A \cap Z`, `A \cap N`, `A \cap N*`):** Với mỗi khoảng hữu hạn $I_j$, tính $l_j = \text{ceil\_int}(a_j, c_{a_j})$ và $r_j = \text{floor\_int}(b_j, c_{b_j})$; nếu $l_j \le r_j$ cộng $r_j - l_j + 1$ vào `integer_count` và $\frac{(r_j - l_j + 1)(l_j + r_j)}{2}$ vào `integer_sum` (liệt kê cụ thể khi tổng số lượng $\le 200$). Nếu có đuôi vô cực $\implies$ `integer_count = inf`.

### Task 2.2 — Giải BPT sang Khoảng & Giải Tham số $m$ (`fastset-ineq.sty`, `fastset-param.sty`)
* **`\SetFromIneq`:**
  * Phân loại và giải chính xác: bậc 1, bậc 2 ($\Delta$ trên `Rat`/`QuadRad`), trị tuyệt đối `abs(ax+b) <= c` / `>= c`, phân thức `P(x)/Q(x)` (lập bảng xét dấu qua mọi nghiệm tử & mẫu, ép toàn bộ nghiệm mẫu `closed=false`), và kết hợp `and` ($\cap$) / `or` ($\cup$).
  * Ghi lại cấu trúc bước giải vào bản ghi `L5` để `\SetPrintSteps` xuất lời giải chi tiết.
* **`\SetParamCondition`:**
  * Tạo điều kiện khác rỗng cho mọi `\SetParamInterval` (khi `require-nonempty=true`): $a_1 m + b_1 < a_2 m + b_2$ (hoặc $\le$ nếu cả hai đầu đóng).
  * Giải chính xác từng dạng:
    1. `A \cap B = empty`: giải tuyển 2 bất phương trình biên (chú ý quy tắc $\le$ vs $<$ tùy trạng thái đóng/mở của cặp đầu mút chạm nhau!).
    2. `A \cap B != empty`: lấy phần bù của `empty` rồi giao với điều kiện tồn tại khác rỗng và `domain-m`.
    3. `A \subset B` & `B \subset A`: giải hệ hội 2 bất phương trình mút trái và mút phải (xét chặt mút đóng nằm trong mút mở $\implies$ dấu ngặt!).
    4. `is-interval(A \cup B)`: hai khoảng giao nhau hoặc kề nhau có ít nhất 1 mút đóng tại điểm nối.
    5. `length(A \cap B) = L`: chia trục $m$ theo các mốc trùng đầu mút để giải phương trình tuyến tính chính xác trên từng đoạn.
    6. `int-count(A \cap B) = k`: chia trục $m$ theo các mốc biên nguyên của đầu mút tham số để tìm chính xác hợp khoảng nghiệm của $m$.

### Task 2.3 — Tập Hữu hạn, Tập $A \subset X \subset B$ & Biểu đồ Ven (`fastset-finite.sty`, `fastset-venn.sty`)
* **`\SetFinite`:** Khử trùng lặp, sắp xếp tự động cho tập số; với `rule=...`, xác định hộp biên nguyên rồi lọc từng phần tử theo vị từ (hỗ trợ chia hết `|`, `mod`, kiểm tra số nguyên tố `prime(x)`, nghiệm nguyên PT bậc 1–2).
* **`\SetPowerSet` & `\SetBetween`:**
  * `\SetPowerSet`: tính tổng số $2^n$ (hoặc $C_{n - |I| - |E|}^{k - |I|}$ khi có `include`/`exclude`/`size=k`) trên `BigInt`; liệt kê tường minh khi số lượng $\le 64$.
  * `\SetBetween`: kiểm tra $A \subset B$, tính $D = B \setminus A$, tính số lượng tập $X$ ($2^{|D|}$ điều chỉnh $-1$ cho `strict-lower`/`strict-upper`, hoặc $C_{|D|}^{k - |A|}$), sinh danh sách $X = A \cup T$ với $T \subseteq D$.
* **`\SetCartesian`:** Sinh $A \times B$, lọc theo `relation`; khi $A = B$, duyệt kiểm tra đủ 4 tính chất `reflexive`, `symmetric`, `antisymmetric`, `transitive` $\implies$ suy ra `is_equivalence` và `is_partial_order`.
* **`\SetVenn` & `\SetVennCount`:**
  * `exact`: lập hệ tuyến tính 4 ẩn (2 tập) hoặc 8 ẩn (3 tập) trên `Rat`, giải bằng khử Gauss; xác minh mọi nghiệm là số nguyên không âm (báo `inconsistent-venn-counts` nếu âm hoặc không nguyên).
  * `bounds`: tính cận Fréchet chính xác cho 2 tập ($n(A\cap B) \in [\max(0, n(A)+n(B)-N),\; \min(n(A), n(B))]$) và cận dưới/trên tương ứng cho $n(A\cup B)$ và $n(\overline{A \cup B})$.

---

<a id="phan-4"></a>
## Phần 4: Phase 3 — Logic Mệnh đề, Điều kiện Cần–Đủ, Lượng từ & Bìa Karnaugh (`L3`–`L4` Phần B)

### Task 3.1 — Bộ Giải Logic Mệnh đề & Biến đổi (`src/fastset-logic.sty`)
* **`\LogicExpr`:** Duyệt đủ $2^n$ hàng chân trị ($1 \le n \le 4$, thứ tự chuẩn SGK `Đ, Đ ...` giảm dần), lưu chân trị từng cột biểu thức con; phân loại `tautology` (`true_count = 2^n`), `contradiction` (`true_count = 0`), `contingency`; khi `normal-forms=true`, sinh tuyển các minterm (`dnf`) và hội các maxterm (`cnf`).
* **`\LogicEquiv`:** So sánh cột kết quả hai vế trên $2^n$ hàng (chế độ tương đương) hoặc kiểm tra không có hàng nào mọi tiền đề Đúng mà kết luận Sai (chế độ suy diễn); ghi hàng đầu tiên vi phạm vào `counterexample`.
* **`\LogicTransform`:** Biến đổi trực tiếp trên cây AST cho `negate`, `converse` ($Q \Rightarrow P$), `inverse` ($\neg P \Rightarrow \neg Q$), `contrapositive` ($\neg Q \Rightarrow \neg P$) và đẩy phủ định đệ quy bằng luật De Morgan (`demorgan`).

### Task 3.2 — Điều kiện Cần–Đủ, Lượng từ & Bìa Karnaugh (`condition`, `quantifier`, `karnaugh`)
* **`\LogicCondition`:**
  * Dùng `\SetFromIneq` (khi `domain=R`) hoặc `\SetFinite[rule=...]` (khi `domain` là tập hữu hạn / `Z` có chặn) để tìm chính xác $T_P$ và $T_Q$.
  * Gọi bộ so sánh tập hợp kiểm tra `p_implies_q` ($T_P \subset T_Q$) và `q_implies_p` ($T_Q \subset T_P$); sinh phản ví dụ cụ thể lấy từ $T_P \setminus T_Q$ và $T_Q \setminus T_P$.
* **`\LogicQuantifier`:**
  * Tự động lập phủ định bằng phép đổi lượng từ ($\forall \leftrightarrow \exists$) và đảo quan hệ vị từ (`=` $\leftrightarrow$ `!=`, `<` $\leftrightarrow$ `>=`, `>` $\leftrightarrow$ `<=`, `and` $\leftrightarrow$ `or`).
  * Kiểm chứng chân trị:
    * Trên tập hữu hạn: duyệt toàn bộ phần tử tìm chứng nhân (`exists`) hoặc phản ví dụ (`forall`).
    * Trên `domain = R` (vị từ bậc $\le 2$): dùng `\SetFromIneq` giải tập chân trị $T$ của vị từ — với $\forall x \in \mathbb{R}$, Đúng $\iff T = \mathbb{R}$ (nếu Sai, chọn 1 điểm hữu tỉ nằm trong $C_{\mathbb{R}} T$ làm phản ví dụ!); với $\exists x \in \mathbb{R}$, Đúng $\iff T \neq \varnothing$ (nếu Đúng, chọn 1 điểm hữu tỉ trong $T$ làm chứng nhân!).
* **`\LogicKarnaugh`:** Map bảng chân trị sang ma trận mã Gray ($2\times 2$, $2\times 4$, $4\times 4$), chạy Quine–McCluskey tìm tập nhóm khoanh lũy thừa $2$ tối thiểu phủ hết các ô `1` (kể cả nhóm cuốn biên trái–phải, trên–dưới và 4 góc!).

---

<a id="phan-5"></a>
## Phần 5: Phase 4 — Driver Bảng biểu, Lời giải Tự luận SGK & Khảo thí THPT 2025+ (`L6 Text`)

### Task 4.1 — Sáu Lệnh Bảng & Lời giải Tự luận (`drivers/fastset-table-driver.sty`)
1. **`\SetPrintSteps`:** Sinh lời giải từng bước bằng tiếng Việt chuẩn SGK cho: (a) giải BPT sang khoảng (`\SetFromIneq`); (b) giao/hợp/hiệu khoảng kèm danh sách số nguyên (`\SetEval`); (c) giải bài toán tham số $m$ gồm 2 bước điều kiện khác rỗng + giải hệ đầu mút (`\SetParamCondition`).
2. **`\SetPrintVennReport`:** Viết lời giải theo công thức cộng lực lượng 2–3 tập (hoặc công thức cận Fréchet cho `mode=bounds`) kèm bảng kê từng miền nguyên tử.
3. **`\SetPrintElements` & `\SetPrintBetween`:** Định dạng tập hợp dùng dấu `;` chuẩn Việt Nam, trình bày công thức $2^{|B \setminus A|}$ và liệt kê tường minh từng tập $X$.
4. **`\LogicPrintTruthTable`:** Dựng bảng `tabular` nhiều cột (ký hiệu `Đ`/`S`, `T`/`F`, `1`/`0`), tô sáng cột kết quả cuối cùng và đánh dấu hàng phản ví dụ (nếu có).
5. **`\LogicExplain`:** Xuất lập luận tự luận cho `\LogicCondition` (nêu $T_P, T_Q$, quan hệ bao hàm, kết luận ĐK cần/đủ và phản ví dụ), `\LogicQuantifier` (mệnh đề gốc, phủ định, chứng nhân/phản ví dụ), `\LogicTransform` và `\LogicEquiv`.

### Task 4.2 — Bộ Động cơ Khảo thí THPT 2025+ (`drivers/fastset-exam.sty`)
* **`\SetBuildTrueFalse`:** Kho ứng viên 4 mức `NB`–`TH`–`VD`–`VDC` cho cả 3 mảng (Khoảng/Tham số $m$, Tập hữu hạn/Ven, Logic/Lượng từ), kiểm chứng kép bằng lõi chính xác, chọn tất định theo `(seed + i - 1) mod k_i`.
* **`\SetPrintTrueFalseItems`:** Bản `student` ẩn tuyệt đối đáp án/mức độ; hỗ trợ `1col` và `2col`.
* **`\SetFormatShortAnswer`:** Làm tròn nửa ra xa $0$ trên `BigInt`, chuẩn hóa `-0` $\to$ `0`, chặn chặt chuỗi $> 4$ ký tự (`short-answer-overflow`) và giữ nguyên macro đích khi lỗi.

---

<a id="phan-6"></a>
## Phần 6: Phase 5 — Driver Đồ họa TikZ Chuẩn Z-Order 5 Lớp & Theme 3 Tầng (`L6 Graphics`)

### Task 5.1 — Kiến trúc Theme Engine 3 Tầng & Z-Order 5 Lớp (`fastset-tikz-themes.code.tex`, `driver.sty`)
* **Theme 3 tầng mở rộng linh hoạt:** Cài đặt 5 Preset (`sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`) + 11 màu RGB chuẩn, hỗ trợ khóa `bg = <color|none>` và `dark-theme = true|false` để theme con (như `handwriting-sketch` hay `chalkboard`) tùy biến trọn vẹn nền mà không dính nền preset cha.
* **Z-Order 5 Lớp Bất biến & Smart Context:**
  `Lớp 1 (Canvas/Fill/Vùng gạch bỏ ///)` $\to$ `Lớp 2 (Đường gióng dọc & Lưới)` $\to$ `Lớp 3 (Trục số / Vòng Ven / Đoạn giữ lại)` $\to$ `Lớp 4 (Ngoặc [ ] ( ) hoặc chấm ● ○ / Nút Hasse)` $\to$ `Lớp 5 (Nhãn đầu mút, số miền Ven & Chú thích có Halo trùng bg)`.
  Smart Context dùng `\ifpgfpicture` tự chọn `tikzpicture` vs `scope`.

### Task 5.2 — Chi tiết Triển khai 8 Lệnh Vẽ Chuyên biệt
1. **`\SetTikzNumberLine`:** Ánh xạ `rank` (phân bổ đều mọi đầu mút vào $[0.14W, 0.86W]$) hoặc `linear`; vẽ vùng gạch chéo `///` (Lớp 1), đoạn giữ lại đậm (Lớp 3), ngoặc vuông `[ ]` / ngoặc tròn `( )` vẽ trực tiếp bằng vector sắc nét hoặc chấm `● ○` (Lớp 4), nhãn đầu mút tự so le nếu gần nhau (`stagger-labels=true`, Lớp 5).
2. **`\SetTikzCompareLines`:** Gom toàn bộ đầu mút của $2..4$ tập lên **cùng 1 thang Rank chung**, vẽ các đường gióng dọc nét đứt qua mọi đầu mút (Lớp 2); hỗ trợ `step = beamer` phát overlay từng dòng trục từ trên xuống với `\useasboundingbox` cố định (tự hạ cấp mượt về bước cuối trên `article`).
3. **`\SetTikzNumberHierarchy`:** Vẽ 5 hình chữ nhật bo góc/elip lồng nhau theo tỉ lệ vàng ($\mathbb{N}^* \subset \mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$), tự động phân loại từng giá trị trong `samples={...}` (`3`, `0`, `-2`, `1/2`, `sqrt(2)`) và chấm + ghi nhãn vào đúng vùng tương ứng!
4. **`\SetTikzVenn`:** Ven 2 tập & 3 tập; tô miền biểu thức logic bất kỳ (`shade={(T \cup L) \setminus H}`) bằng tổ hợp `\clip` + `even odd rule` theo 4/8 mặt nạ bit nguyên tử; điền số lượng/phần tử vào đúng tâm hình học từng miền kèm `halo` sạch.
5. **`\SetTikzHasse` & `\SetTikzCartesian`:** Bố cục Hasse theo cấp kích thước tập con (chỉ nối cạnh phủ tối thiểu $S \subset T$ với $|T| = |S| + 1$); lưới Đề-các tô nổi cặp thuộc `relation`.
6. **`\LogicTikzKarnaugh` & `\SetTikzExportCoords`:** Vẽ lưới mã Gray (`00, 01, 11, 10`), vẽ khung bo góc nhóm rút gọn (hỗ trợ vẽ 2 nửa khung mở khi nhóm cuốn qua biên bảng!), và xuất tọa độ `\coordinate (<prefix><name>)`.

---

<a id="phan-7"></a>
## Phần 7: Ma trận 20 Ca Biên & Bộ 28 Kịch bản Kiểm thử Đa Engine (`qa/`)

### 7.1. Ma trận 20 Tình huống Biên Bắt buộc Kiểm soát

| # | Tình huống biên / suy biến | Tầng | Hành vi chính xác yêu cầu |
|---:|---|:---:|---|
| 1 | Giao hai nửa khoảng chạm đúng 1 điểm đóng $(-\infty; 3] \cap [3; +\infty)$ | `L4` | Trả về tập đơn tử $\{3\}$ (không rỗng, `integer_count=1`, `length=0`). |
| 2 | Giao chạm 1 điểm có ít nhất 1 mút mở $(-\infty; 3) \cap [3; +\infty)$ | `L4` | Trả về $\varnothing$ (`is_empty=true`, `integer_count=0`). |
| 3 | Hợp hai khoảng kề nhau có 1 mút đóng $(1; 3) \cup [3; 5)$ | `L3` | Tự động gộp thành một khoảng duy nhất $(1; 5)$. |
| 4 | Hợp hai khoảng kề nhau cùng mở $(1; 3) \cup (3; 5)$ | `L3` | Giữ nguyên 2 khoảng rời rạc (không được gộp nhầm qua điểm $3$). |
| 5 | Hiệu tại biên đóng/mở $[-2; 5] \setminus (1; 5]$ | `L4` | Trả về $[-2; 1]$ (mút $1$ đổi từ mở sang đóng!). |
| 6 | Đầu mút chứa căn bậc hai so sánh với phân số $[\sqrt{2}; \frac{3}{2})$ | `L0`/`L4` | `QuadRad` so sánh chính xác $\sqrt{2} < \frac{3}{2}$ ($2 < \frac{9}{4}$), `integer_count=0`. |
| 7 | BPT phân thức $\frac{x-1}{x+2} \ge 0$ có nghiệm mẫu $x = -2$ | `L4` | Đầu mút $-2$ **bắt buộc mở**: $(-\infty; -2) \cup [1; +\infty)$. |
| 8 | BPT trị tuyệt đối vô nghiệm $\lvert x - 1\rvert \le -2$ và đúng mọi $x$: $\lvert x - 1\rvert \ge -2$ | `L4` | Trả `empty` và `R` tương ứng. |
| 9 | Giao tập thực với $\mathbb{Z}$ khi tập thực không bị chặn $(-\infty; 3] \cap \mathbb{Z}$ | `L4` | Báo `unbounded-finite-operation` rõ ràng (không lặp vô hạn!). |
| 10 | Tham số $m$ cho khoảng có điều kiện khác rỗng bị vi phạm $[m+5; 2m-1]$ | `L4` | Tự cộng ràng buộc $m+5 \le 2m-1 \iff m \ge 6$ khi `require-nonempty=true`. |
| 11 | Bài toán $A \subset X \subset B$ khi $A \not\subset B$ | `L4` | Trả `is_valid=false`, `card=0`, `subsets={}` (không báo lỗi crash). |
| 12 | Tập lũy thừa $\mathcal{P}(A)$ với $|A| = 50$ | `L0`/`L4` | `BigInt` tính chính xác $2^{50} = 1125899906842624$ không tràn 32-bit; không liệt kê tràn bộ nhớ. |
| 13 | Bài toán đếm Ven 3 tập có dữ kiện mâu thuẫn (sinh miền âm) | `L4` | Phát lỗi `inconsistent-venn-counts` và dừng `Fail-Before-Commit`. |
| 14 | Cực trị Ven khi $n(A) + n(B) < n(U)$ (ví dụ $N=45, A=20, B=15$) | `L4` | Cận dưới giao là $\max(0, 20+15-45) = 0$ (không ra số âm `-10`!). |
| 15 | `\LogicCondition` khi $T_P$ và $T_Q$ không tập nào chứa tập nào | `L4` | Kết luận "không phải ĐK cần và cũng không phải ĐK đủ", xuất cả 2 phản ví dụ `counter_pq` & `counter_qp`. |
| 16 | `\LogicQuantifier` trên $\mathbb{R}$ cho $\forall x \in \mathbb{R}, x^2 - 2x + 1 > 0$ (nghiệm kép!) | `L4` | Phát hiện $\Delta = 0 \implies$ Sai tại đúng phản ví dụ $x = 1$! |
| 17 | Bìa Karnaugh có nhóm khoanh cuốn qua 4 góc bảng $4 \times 4$ | `L4`/`L6` | Rút gọn đúng thành $\bar{B}\bar{D}$ và vẽ đủ 4 góc bo tròn không đè số. |
| 18 | Trục số có các mút cách rất lệch nhau: $-100, 2, \frac{5}{2}, 50$ | `L6` | `scale-mode=rank` giãn đều khoảng cách, nhãn không dính nhau. |
| 19 | `\SetTikzCompareLines[step=beamer]` biên dịch trên `\documentclass{article}` | `L6` | Tự hạ cấp mượt về khung cuối, `0` lỗi `\only undefined`. |
| 20 | `\SetFormatShortAnswer` ra chuỗi $> 4$ ký tự (vd `-12,5` hoặc `10000`) | `L6` | Phát lỗi `short-answer-overflow`, bảo toàn nguyên vẹn macro đích. |

### 7.2. Ma trận 28 Bộ Kiểm thử Tự động (`tests/T-01` $\to$ `T-28` qua `l3build`)

Chạy tự động trên **3 engine: `pdfLaTeX`, `XeLaTeX`, `LuaLaTeX`**:

* **Nhóm A — Lõi & Truy xuất (`T-01`–`T-05`):** `Rat`/`QuadRad`/`Endpoint` (`T-01`), Dual-Entry Parser & 20 `l3msg` (`T-02`), Store Atomic Commit & Lazy Cache (`T-03`), `\SetVal`/`\SetPrint`/`\SetGet` (`T-04`), `qa/lint_dag.py` xác minh `0` vi phạm DAG (`T-05`).
* **Nhóm B — Khoảng thực, BPT & Tham số $m$ (`T-06`–`T-10`):** Ca biên tôpô Sweep-Line (`T-06`), `\SetFromIneq` (bậc 1/2, trị tuyệt đối, phân thức, hệ) (`T-07`), `\SetEval` + giao $\mathbb{Z}/\mathbb{N}$ + `\SetRelation` (`T-08`), `\SetParamCondition` (rỗng, khác rỗng, tập con, hợp là khoảng) (`T-09`), `\SetParamCondition` nâng cao (`length=L`, `int-count=k`, đếm $m \in \mathbb{Z}$) (`T-10`).
* **Nhóm C — Tập Hữu hạn, Tập $X$ & Biểu đồ Ven (`T-11`–`T-14`):** `\SetFinite` (liệt kê & Set-Builder) (`T-11`), `\SetPowerSet` ($2^{50}$, `include`/`exclude`) & `\SetBetween` ($A \subset X \subset B$) (`T-12`), `\SetCartesian` (6 cờ quan hệ nhị phân) (`T-13`), `\SetVenn` & `\SetVennCount` (3 tập 45 HS, từ chối dữ kiện âm, cực trị Fréchet `mode=bounds`) (`T-14`).
* **Nhóm D — Logic, Điều kiện Cần–Đủ, Lượng từ & Karnaugh (`T-15`–`T-19`):** `\LogicExpr` (bảng chân trị, DNF/CNF) (`T-15`), `\LogicEquiv` (De Morgan, suy diễn & phản ví dụ) (`T-16`), `\LogicTransform` (đảo, phản, phản đảo) & `\LogicCondition` (ĐK cần, ĐK đủ, ĐK cần và đủ) (`T-17`), `\LogicQuantifier` (hữu hạn & toàn trục $\mathbb{R}$ kể cả $\Delta=0$) (`T-18`), `\LogicKarnaugh` (2–4 biến & nhóm cuốn 4 góc) (`T-19`).
* **Nhóm E — Sư phạm, Khảo thí 2025+ & Đồ họa TikZ (`T-20`–`T-28`):** `\SetPrintSteps`, `\SetPrintVennReport`, `\SetPrintBetween` (`T-20`), `\LogicPrintTruthTable` & `\LogicExplain` (`T-21`), Khảo thí THPT 2025+ Đúng/Sai & Trả lời ngắn 4 ô (`T-22`), Z-Order 5 lớp & Theme 3 tầng với `bg=` (`T-23`), `\SetTikzNumberLine` (`rank`, `vn`/`dot`) & `\SetTikzCompareLines` (Beamer fallback) (`T-24`), `\SetTikzNumberHierarchy` (phân loại đúng `3, 0, -2, 1/2, sqrt(2)`) (`T-25`), `\SetTikzVenn` (tô miền biểu thức phức tạp trên 2–3 tập) (`T-26`), `\SetTikzHasse`, `\SetTikzCartesian`, `\LogicTikzKarnaugh`, `\SetTikzExportCoords` (`T-27`), và biên dịch hoàn chỉnh **4 Kịch bản MWE Phần 3** (`T-28`).

---

<a id="phan-8"></a>
## Phần 8: Lộ trình Thực thi Theo 6 Sprint Nguyên tử & Tiêu chí Nghiệm thu (`DoD`)

### 8.1. Lộ trình 6 Sprint Nguyên tử

| Sprint | Trọng tâm kỹ thuật | Tệp sản phẩm chính | Bộ Test nghiệm thu |
| :---: | :--- | :--- | :---: |
| **Sprint 1** | **Lõi `L0`–`L2`, `L5`:** `BigInt`/`Rat`/`QuadRad`/`Endpoint`, 20 `l3msg`, Dual-Entry Parser, Store Atomic Commit, `\SetVal`/`\SetPrint`/`\SetGet` | `kernel`, `parser`, `store`, `access` | `T-01`–`T-05` |
| **Sprint 2** | **Khoảng Thực, Giải BPT & Tham số $m$ (`L3`–`L4`):** `\SetReal`, `\SetFromIneq`, `\SetEval`, `\SetRelation`, `\SetParamInterval`, `\SetParamCondition` | `real`, `ineq`, `param` | `T-06`–`T-10` |
| **Sprint 3** | **Tập Hữu hạn, Tập $X$ & Ven (`L4`):** `\SetFinite`, `\SetPowerSet`, `\SetBetween`, `\SetCartesian`, `\SetVenn`, `\SetVennCount` (exact + bounds) | `finite`, `venn` | `T-11`–`T-14` |
| **Sprint 4** | **Logic, Điều kiện Cần–Đủ, Lượng từ & Karnaugh (`L4`):** `\LogicExpr`, `\LogicEquiv`, `\LogicTransform`, `\LogicCondition`, `\LogicQuantifier`, `\LogicKarnaugh` | `logic`, `condition`, `quantifier`, `karnaugh` | `T-15`–`T-19` |
| **Sprint 5** | **Sư phạm SGK & Khảo thí THPT 2025+ (`L6 Text`):** 6 lệnh bảng/lời giải tiếng Việt + 3 lệnh khảo thí | `table-driver`, `exam` | `T-20`–`T-22` |
| **Sprint 6** | **Đồ họa TikZ Z-Order 5 Lớp, Theme 3 Tầng & 4 Golden MWEs (`L6 Graphics`):** 10 lệnh TikZ (kể cả Tháp tập số), 5 Preset (`bg=`, `dark-theme=`), hồi quy 3 engine | `tikz-themes`, `tikz-driver`, `examples/` | `T-23`–`T-28` (`100% PASS`) |

### 8.2. Bảng Checkpoints Nghiệm thu Cuối cùng (Definition of Done)

* [ ] **CP-01:** `100%` **40/40 lệnh công khai** và toàn bộ khóa `l3keys` khớp chính xác 1-1 với `design/design_06_2026-11-22_api_fastset_v3_master.md`.
* [ ] **CP-02:** `qa/lint_dag.py` xác nhận `0` vi phạm kiến trúc 7 lớp DAG (lõi `src/` sạch TikZ, sạch màu, sạch văn bản tiếng Việt) và `0` phụ thuộc ngoài.
* [ ] **CP-03:** Đại số khoảng thực vượt qua 100% ca biên tôpô (đơn tử $\{3\}$, rỗng, gộp đóng/mở, căn thức `QuadRad`) và `\SetFromIneq` giải đúng bậc 1/2, trị tuyệt đối, phân thức.
* [ ] **CP-04:** Bộ giải tham số $m$ khớp 100% Kịch bản 3.2 ($m \in (-1; 6]$ với 7 giá trị nguyên, $m \in [2; 3]$, độ dài giao bằng $2 \iff m \in \{1; 4\}$).
* [ ] **CP-05:** `\SetBetween` đếm & liệt kê đúng $2^{|B \setminus A|}$ tập $X$; `\SetVennCount` giải đúng cả bài 45 HS 3 tập lẫn cận cực trị Fréchet $10 \le n(T \cap V) \le 25$.
* [ ] **CP-06:** `\LogicCondition` kết luận đúng ĐK cần / ĐK đủ kèm phản ví dụ; `\LogicQuantifier` chứng minh chính xác chân trị trên cả tập hữu hạn lẫn toàn trục $\mathbb{R}$ (kể cả trường hợp $\Delta = 0$).
* [ ] **CP-07:** Bộ Khảo thí THPT 2025+ tái lập $100\%$ theo `seed`, bản `student` không rò rỉ đáp án, và `\SetFormatShortAnswer` chặn chặt chuỗi $> 4$ ký tự.
* [ ] **CP-08:** Driver TikZ tuân thủ tuyệt đối Z-Order 5 lớp (nhãn đầu mút, số lượng Ven, chữ Bìa Karnaugh không bao giờ bị nét đè), hỗ trợ `bg=` trên theme con, vẽ đúng Tháp tập số $\mathbb{N}^* \subset \mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$, và Beamer không giật khung.
* [ ] **CP-09:** Toàn bộ 28 bộ test (`T-01`–`T-28`) và 4 Kịch bản MWE Phần 3 đạt **100% PASS** trên `pdfLaTeX`, `XeLaTeX` và `LuaLaTeX`, đồng bộ tài liệu `api/` và `manuals/` trước khi gắn thẻ `v3.0.0`.