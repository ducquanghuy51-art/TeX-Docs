# KẾ HOẠCH THỰC THI KỸ THUẬT TOÀN DIỆN (`plan-002`)

## Xây Dựng Hệ Sinh Thái `fastProb` v2.0 — Đại Số Tổ Hợp, Xác Suất, Biến Ngẫu Nhiên, Khảo Thí THPT 2025+ & Đồ Họa TikZ Chính Xác (`expl3`)

* **Mã kế hoạch:** `plan-002`
* **Ngày lập:** `2026-11-20`
* **Tài liệu đặc tả nguồn (SSOT):** `design-001_2026-11-20_api-fastprob-probcompute-v2.md` (`fastProb` v2.0, `schema_version = 2`)
* **Tên gói & Module `expl3`:** `fastprob.sty` · tiền tố lệnh người dùng `\Prob...` · module nội bộ `fastprob`
* **Chế độ triển khai:** **Clean-Slate Architecture (Zero Legacy Baggage)** — xây dựng sạch hoàn toàn theo chuẩn 100% Targeted/Pure Key-Value (`kebab-case`), gỡ bỏ triệt để phụ thuộc `cornellnote` và các họ getter rời rạc của bản nháp v1.0.
* **Phạm vi bao phủ:** **100%** — Toàn bộ **38 lệnh công khai** (8 nhóm chức năng), **10 lược đồ đối tượng dữ liệu**, **6 bộ giải chuyên biệt**, **5 chủ đề TikZ dựng sẵn**, **Bộ sinh đề THPT 2025+**, và **4 kịch bản MWE đối chiếu chuẩn**.

---

## MỤC LỤC KẾ HOẠCH

1. [Kiến trúc Tổng thể, Phân rã Module & Ma trận Bao phủ 100%](#phan-1)
2. [Phase 1 — Hạ tầng Số học `BigInt`/`BigRat`/`Surd`, Parser & Kho Trạng thái (`L0`–`L2`)](#phan-2)
3. [Phase 2 — Động cơ Tổ hợp, Biến cố Ven, Sơ đồ Cây Bayes & Bảng Chéo (`L3`–`L4` Phần A)](#phan-3)
4. [Phase 3 — Động cơ Biến Ngẫu nhiên Rời rạc & 5 Phân bố Kinh điển (`L3`–`L4` Phần B)](#phan-4)
5. [Phase 4 — Truy xuất Dot-Notation, Trình bày Sư phạm SGK & Khảo thí THPT 2025+ (`L5`–`L6 Text`)](#phan-5)
6. [Phase 5 — Động cơ Đồ họa TikZ Độc lập & Theme Engine 3 Tầng (`L6 Graphics`)](#phan-6)
7. [Ma trận 20 Tình huống Biên & Bộ 26 Kịch bản Kiểm thử Đa Engine (`qa/`)](#phan-7)
8. [Lộ trình Thực thi Theo 6 Sprint Nguyên tử & Tiêu chí Nghiệm thu (DoD)](#phan-8)

---

<a id="phan-1"></a>
## Phần 1: Kiến trúc Tổng thể, Phân rã Module & Ma trận Bao phủ 100%

### 1.1. Cây Cấu trúc Tệp Mục tiêu (Modular File Tree)

Mã nguồn được phân rã theo trách nhiệm đơn nhất (Single Responsibility Principle) để dễ phát triển song song, dễ kiểm thử đơn vị và đóng gói gọn qua `l3build`:

```text
fastprob/
├── fastprob.sty                           # Entry wrapper: nạp l3keys/xparse/tikz, tự động phát hiện LuaTeX, nạp src/*.code.tex
├── src/
│   ├── fastprob-kernel-bigint.code.tex    # [L0] Số nguyên lớn BigInt (cơ số 10^4), GCD Euclid lớn, cầu nối tăng tốc Lua (tùy chọn)
│   ├── fastprob-kernel-rat.code.tex       # [L0] Phân số tối giản BigRat (p/q), căn thức Surd (a\sqrt{b}/c), làm tròn nửa ra xa 0
│   ├── fastprob-msg.code.tex              # [L0] Toàn bộ danh mục chẩn đoán l3msg (warning/error)
│   ├── fastprob-parser.code.tex           # [L1] Dual-Entry l3keys dispatcher, parser cây lồng nhau, nhị thức, logic biến cố, %/auto
│   ├── fastprob-store.code.tex            # [L2-L3] Sổ đăng ký ID (l3prop), Atomic Commit, Lazy Cache theo nhóm
│   ├── fastprob-comb.code.tex             # [L4] Solver 1A: \ProbCount (8 phép đếm BigInt), \ProbIncExc, \ProbClassical
│   ├── fastprob-newton.code.tex           # [L3-L4] Solver 1B: Khai triển Nhị thức Newton, giải phương trình số mũ k, hệ số max
│   ├── fastprob-urn.code.tex              # [L4] Solver 1C: Mô hình Hộp bi (có/không hoàn lại, bộ lọc logic nhiều màu)
│   ├── fastprob-events.code.tex           # [L4] Solver 2: Hệ tuyến tính Ven 4/8 miền trên BigRat, kiểm định độc lập/xung khắc
│   ├── fastprob-tree.code.tex             # [L3-L4] Solver 3: Cây đa tầng, tự bù auto, TreeLayout 2D, Toàn phần, Bayes & Cây đảo ngược
│   ├── fastprob-contingency.code.tex      # [L4] Solver 4: Bảng chéo r x c, chỉ số y khoa (sensitivity/specificity/PPV/NPV), TableToTree
│   ├── fastprob-rv.code.tex               # [L3-L4] Solver 5: BNN rời rạc (tự giải auto), B(n,p), H(N,K,n), G(p), P(lambda), biến đổi & tích chập
│   ├── fastprob-access.code.tex           # [L5] Bộ ba truy xuất Dot-Notation (\ProbVal, \ProbPrint, \ProbGet) & Data Contract v2
│   ├── fastprob-table-driver.code.tex     # [L6] 5 lệnh in bảng & lời giải tự luận tiếng Việt chuẩn SGK GDPT 2018
│   ├── fastprob-exam.code.tex             # [L4/L6] Bộ sinh 4 mệnh đề Đúng/Sai kiểm chứng BigRat & Trả lời ngắn <= 4 ô THPT 2025+
│   ├── fastprob-tikz-driver.code.tex      # [L6] Smart Context Hook, Theme Engine 3 tầng (5 presets) & 9 lệnh đồ họa TikZ
│   └── fastprob-bigint.lua                # [L0-Opt] Tăng tốc BigInt/GCD thuần Lua khi biên dịch trên LuaLaTeX (cùng hợp đồng đầu ra)
├── tests/                                 # 26 bộ kiểm thử tự động (T01 -> T26)
├── examples/                              # 4 kịch bản MWE thực chiến hoàn chỉnh (3.1 -> 3.4)
└── qa/                                    # Runner đa engine (pdfLaTeX, XeLaTeX, LuaLaTeX) & linter kiểm tra DAG
```

### 1.2. Sơ đồ Phụ thuộc Phân tầng 7 Lớp (Strict 7-Layer DAG)

```mermaid
flowchart TD
  L6G["L6 · fastprob-tikz-driver<br/>(9 lệnh TikZ, Smart Context, Theme 3 tầng)"]
  L6T["L6 · fastprob-table-driver & exam<br/>(8 lệnh bảng, lời giải SGK & THPT 2025+)"]
  L5["L5 · fastprob-access (Data Contract v2)<br/>(\ProbVal, \ProbPrint, \ProbGet, 10 Schema)"]
  L4["L4 · 6 Solver Engines<br/>(Comb/Newton/Urn, Events, Tree/Bayes, Table, RV, ExamVerifier)"]
  L3["L3 · Data Services<br/>(Newton Engine, TreeLayout 2D, Moments & CDF)"]
  L2["L2 · fastprob-store<br/>(Global l3prop Registry, Atomic Commit, Lazy Cache)"]
  L1["L1 · fastprob-parser<br/>(Dual-Entry l3keys, Tree/Binomial/Logic/Prob Parsers)"]
  L0["L0 · Kernel<br/>(BigInt 10^4 / Lua, BigRat p/q, Surd, l3msg)"]

  L6G --> L5
  L6G --> L1
  L6T --> L5
  L6T --> L1
  L5 --> L4
  L5 --> L3
  L5 --> L2
  L4 --> L3
  L4 --> L2
  L4 --> L0
  L3 --> L2
  L3 --> L0
  L2 --> L0
  L1 --> L0
```

**Ba bất biến kiến trúc bắt buộc (kiểm tra tự động qua `qa/lint_dag.py`):**
1. Lõi `L0`–`L5` **tuyệt đối không** chứa mã PGF/TikZ hay câu văn tiếng Việt cứng; mọi chứng cứ lời giải được xuất dạng bản ghi cấu trúc ở `L5` để `L6` trình bày.
2. Mọi phép đếm, xác suất, kỳ vọng, phương sai, kiểm định độc lập và làm tròn 4 ô đều chạy trên **`BigInt`/`BigRat` chính xác**; `l3fp` chỉ dùng cho hệ số $e^{-\lambda}$ của Poisson, giá trị thập phân căn bậc hai $\sigma(X)$ khi chọn `fmt=dec`, và tọa độ vẽ giấy ở `L6`.
3. Mọi thao tác khởi tạo đều thực hiện **Fail-Before-Commit**: dữ liệu sai (tổng xác suất khác $1$, miền Ven âm, trùng ID, khóa lạ) dừng ngay trong giai đoạn tạm và **không** ghi bẩn sổ đăng ký.

### 1.3. Ma trận Đối chiếu Độ phủ 100% (38 / 38 Lệnh Công khai)

| Nhóm | Lệnh Công khai | Entry Point `expl3` | Module Nguồn | Sprint |
| :--- | :--- | :--- | :--- | :---: |
| **1. Tổ hợp** | `\ProbCount` | `\fastprob_comb_count:nn` | `fastprob-comb` | Sprint 2 |
| *(5 lệnh)* | `\ProbNewton` | `\fastprob_newton_run:nn` | `fastprob-newton` | Sprint 2 |
| | `\ProbIncExc` | `\fastprob_incexc_run:nn` | `fastprob-comb` | Sprint 2 |
| | `\ProbClassical` | `\fastprob_classical_run:nn` | `fastprob-comb` | Sprint 2 |
| | `\ProbUrn` | `\fastprob_urn_run:nn` | `fastprob-urn` | Sprint 2 |
| **2. Biến cố** | `\ProbEvents` | `\fastprob_events_new:nn` | `fastprob-events` | Sprint 3 |
| *(2 lệnh)* | `\ProbEventQuery` | `\fastprob_events_query:nn` | `fastprob-events` | Sprint 3 |
| **3. Cây &** | `\ProbTree` | `\fastprob_tree_new:nn` | `fastprob-tree` | Sprint 3 |
| **Bayes** | `\ProbTotalProb` | `\fastprob_tree_total_prob:nn` | `fastprob-tree` | Sprint 3 |
| *(3 lệnh)* | `\ProbBayes` | `\fastprob_tree_bayes:nn` | `fastprob-tree` | Sprint 3 |
| **4. Bảng chéo** | `\ProbTable` | `\fastprob_table_new:nn` | `fastprob-contingency` | Sprint 3 |
| *(2 lệnh)* | `\ProbTableToTree` | `\fastprob_table_to_tree:nn` | `fastprob-contingency` | Sprint 3 |
| **5. BNN &** | `\ProbRV` | `\fastprob_rv_new:nn` | `fastprob-rv` | Sprint 4 |
| **Phân bố** | `\ProbBinomial` | `\fastprob_rv_binomial:nn` | `fastprob-rv` | Sprint 4 |
| *(6 lệnh)* | `\ProbHypergeom` | `\fastprob_rv_hypergeom:nn` | `fastprob-rv` | Sprint 4 |
| | `\ProbGeometric` | `\fastprob_rv_geometric:nn` | `fastprob-rv` | Sprint 4 |
| | `\ProbPoisson` | `\fastprob_rv_poisson:nn` | `fastprob-rv` | Sprint 4 |
| | `\ProbRVTransform` | `\fastprob_rv_transform:nn` | `fastprob-rv` | Sprint 4 |
| **6. Truy xuất** | `\ProbVal` | `\fastprob_query_value:n` | `fastprob-access` | Sprint 1 |
| *(3 lệnh)* | `\ProbPrint` | `\fastprob_query_print:nn` | `fastprob-access` | Sprint 1 |
| | `\ProbGet` | `\fastprob_query_get:nn` | `fastprob-access` | Sprint 1 |
| **7. Sư phạm** | `\ProbPrintNewton` | `\fastprob_print_newton:nn` | `fastprob-table-driver` | Sprint 5 |
| **& Khảo thí** | `\ProbPrintTreeTable` | `\fastprob_print_tree_table:nn` | `fastprob-table-driver` | Sprint 5 |
| *(8 lệnh)* | `\ProbExplainBayes` | `\fastprob_explain_bayes:nn` | `fastprob-table-driver` | Sprint 5 |
| | `\ProbPrintTable` | `\fastprob_print_contingency:nn` | `fastprob-table-driver` | Sprint 5 |
| | `\ProbPrintRVTable` | `\fastprob_print_rv_table:nn` | `fastprob-table-driver` | Sprint 5 |
| | `\ProbBuildTrueFalse` | `\fastprob_exam_build_tf:nn` | `fastprob-exam` | Sprint 5 |
| | `\ProbPrintTrueFalseItems` | `\fastprob_exam_print_tf:nn` | `fastprob-exam` | Sprint 5 |
| | `\ProbFormatShortAnswer` | `\fastprob_exam_short_answer:nn` | `fastprob-exam` | Sprint 5 |
| **8. Đồ họa** | `\ProbTikzSet` | `\fastprob_tikz_set:n` | `fastprob-tikz-driver` | Sprint 6 |
| **TikZ** | `\ProbTikzDefineStyle` | `\fastprob_tikz_style_define:nn` | `fastprob-tikz-driver` | Sprint 6 |
| *(9 lệnh)* | `\ProbTikzDrawTree` | `\fastprob_tikz_draw_tree:nn` | `fastprob-tikz-driver` | Sprint 6 |
| | `\ProbTikzDrawVenn` | `\fastprob_tikz_draw_venn:nn` | `fastprob-tikz-driver` | Sprint 6 |
| | `\ProbTikzDrawDistribution` | `\fastprob_tikz_draw_dist:nn` | `fastprob-tikz-driver` | Sprint 6 |
| | `\ProbTikzDrawCDF` | `\fastprob_tikz_draw_cdf:nn` | `fastprob-tikz-driver` | Sprint 6 |
| | `\ProbTikzDrawSampleSpace` | `\fastprob_tikz_draw_space:nn` | `fastprob-tikz-driver` | Sprint 6 |
| | `\ProbTikzDrawPascal` | `\fastprob_tikz_draw_pascal:nn` | `fastprob-tikz-driver` | Sprint 6 |
| | `\ProbTikzExportCoords` | `\fastprob_tikz_export_coords:nn` | `fastprob-tikz-driver` | Sprint 6 |

---

<a id="phan-2"></a>
## Phần 2: Phase 1 — Hạ tầng Số học `BigInt`/`BigRat`/`Surd`, Parser & Kho Trạng thái (`L0`–`L2`)

### Task 1.1 — Động cơ Số học `BigInt`, `BigRat` & `Surd` (`fastprob-kernel-*.code.tex`)

* **`BigInt` cơ số $10^4$ thuần `expl3` (Zero Overflow cho $n \le 200$):**
  * Biểu diễn nội bộ: `{<sign>}{<c_k>,...,<c_0>}` với $0 \le c_i < 10^4$ (`sign` $\in \{+, -, 0\}$).
  * An toàn tuyệt đối trên cả `pdfLaTeX`, `XeLaTeX`, `LuaLaTeX` vì tích hai khối cộng nhớ tối đa $10^8 \ll 2^{31}-1$.
  * Hàm cốt lõi: `\__fastprob_bi_add:nnN`, `_sub:nnN`, `_mul:nnN`, `_divmod:nnNN`, `_pow:nnN` (bình phương liên tiếp $O(\log n)$), `_gcd:nnN` (Euclid lớn), `_cmp:nn` (expandable trả `-1`/`0`/`1`), `_format_sep:nnN` (ngắt nhóm 3 chữ số theo `sep = none | thin | dot`).
  * **Cầu nối tăng tốc LuaLaTeX (`fastprob-bigint.lua`):** Khi `\sys_if_engine_luatex:T`, tự động chuyển phép nhân/chia/GCD số lớn $> 18$ chữ số sang bảng số nguyên Lua nhằm giảm thời gian biên dịch $50!$ hay $C_{200}^{100}$ xuống dưới $5\text{ms}$, đảm bảo kết quả byte-for-byte giống bản thuần `expl3`.
* **`BigRat` (`p/q` tối giản):**
  * Lưu `{<p_bi>}{<q_bi>}` với $q > 0, \gcd(|p|, q) = 1$, số $0$ là `{0}{1}`.
  * Rút gọn chéo trước nhân và rút gọn mẫu chung qua GCD trước cộng để chống phình chữ số.
  * **Bộ chuẩn hóa đầu vào xác suất (`\__fastprob_rat_parse_prob:nN`):** Hỗ trợ phân số (`3/5`), thập phân hữu hạn (`0.02` $\to \frac{1}{50}$), phần trăm (`95%` $\to \frac{19}{20}$), số nguyên (`0`, `1`), và nhận diện từ khóa đặc biệt `auto`. Từ chối mẫu $0$ ngay tại lớp parse.
  * **Làm tròn số nguyên chính xác (Half-Away-From-Zero):** `\__fastprob_rat_round_dec:nnN {<rat>} {<d>} \l_out_tl` thực hiện nhân $|p| \cdot 10^{d+1}$, chia lấy thương $Q$ cho $q$, cộng $1$ vào chữ số thứ $d$ nếu chữ số thứ $d+1 \ge 5$, tuyệt đối không qua `l3fp` (tránh sai số biểu diễn `0.285` bị làm tròn sai thành `0.28`).
* **Rút gọn căn thức bậc hai `Surd` (`\__fastprob_surd_from_rat:nNN`):**
  * Với phương sai $V(X) = \frac{p}{q}$ tối giản ($p \ge 0, q > 0$): đưa về $\sqrt{\frac{p \cdot q}{q^2}} = \frac{\sqrt{p \cdot q}}{q}$.
  * Tách thừa số chính phương lớn nhất $s^2 \mid (p \cdot q)$ bằng chia thử các số nguyên tố nhỏ và kiểm tra chính phương chính xác (giới hạn cho tích $\le 10^{12}$, vượt ngưỡng tự fallback sang thập phân) để trả về bộ $(a, b, c)$ tối giản của $\frac{a\sqrt{b}}{c}$ (ví dụ $\sqrt{\frac{14}{25}} \to \frac{\sqrt{14}}{5}$).

### Task 1.2 — Dual-Entry Parser & Bộ Phân tích Ngữ pháp Chuyên biệt (`fastprob-parser.code.tex`)

* **Dual-Entry `l3keys` Dispatcher (`\__fastprob_dispatch:nnnn`):**
  * Chấp nhận song song `\ProbCmd{<id>}[...]` và `\ProbCmd[id=<id>, ...]`. Kiểm tra regex ID `^[A-Za-z][A-Za-z0-9_-]*$`. Phát lỗi `dual-target-conflict` nếu truyền đồng thời cả hai nguồn đích.
* **4 Bộ Phân tích Chuyên biệt:**
  1. **Parser Cây lồng nhau (`\__fastprob_parse_tree_branches:nN`):** Đọc đệ quy cú pháp `Node/p -> { Child1/p1 -> {...}, Child2/auto }` theo độ sâu ngoặc nhọn; kiểm tra mỗi nhóm nút anh em có tối đa $1$ nhãn `auto`, tổng xác suất các nhánh khác $\le 1$ (hoặc $= 1$ nếu không có `auto`), và không âm.
  2. **Parser Nhị thức Newton (`\__fastprob_parse_binomial_expr:nN`):** Tách biểu thức `(u + v)^n` thành hai đơn thức $(a, p_x, p_y)$ và $(b, q_x, q_y)$ cùng số mũ nguyên $n \in [0, 40]$, hỗ trợ phân số âm, mũ âm như `-3/x^2` và biến tùy chỉnh `var=`.
  3. **Parser Biểu thức Logic Biến cố & Hộp bi (`\__fastprob_parse_bool_ast:nN`):** Xây cây AST đệ quy với độ ưu tiên chuẩn `not` $>$ `and` $>$ `xor` $>$ `or` (cho Ven 2–3 tập) và các mệnh đề so sánh `red >= 2`, `red = 2 and blue = 1`, `all-same`, `all-different` (cho `\ProbUrn`).
  4. **Parser Biểu thức Tổ hợp (`\__fastprob_eval_comb_expr:nN`):** Đánh giá biểu thức số nguyên lớn chứa `+`, `-`, `*`, `^`, ngoặc `(...)` và các hàm `C(n,k)`, `A(n,k)`, `P(n)` cho `\ProbClassical`.

### Task 1.3 — Kho Trạng thái, Atomic Commit, Lazy Cache & `l3msg` (`fastprob-store.code.tex`, `msg.code.tex`)

* **Cấu trúc sổ đăng ký:**
  * `\g__fastprob_reg_kind_prop`: `<id>` $\to$ `{count | newton | inc-exc | classical | urn | events | event-query | tree | total-prob | bayes | table | rv | binomial | hypergeom | geometric | poisson | true-false}`.
  * `\g__fastprob_obj_<id>_prop`: bảng phẳng chứa mọi thuộc tính đã công bố theo khóa đường dẫn `<prop>`.
  * `\g__fastprob_cache_<id>_prop`: đánh dấu các nhóm thuộc tính lazy đã được tính (ví dụ `moments`, `cdf`, `layout`, `medical`) để tránh tính lặp.
* **Atomic Commit (`Fail-Before-Commit`):** Toàn bộ tính toán ghi vào `\l__fastprob_stage_prop`; chỉ sao chép sang `\g__fastprob_obj_<id>_prop` khi không phát sinh lỗi nào.
* **Danh mục `l3msg` chuẩn:** `duplicate-id`, `invalid-id`, `missing-id`, `dual-target-conflict`, `unknown-id`, `unknown-key`, `missing-required-key`, `invalid-prob-range`, `prob-sum-not-one`, `multiple-auto-missing`, `inconsistent-venn-system`, `zero-evidence-prob`, `invalid-comb-domain`, `binomial-power-limit`, `short-answer-overflow`, `short-answer-nonterminating`, `insufficient-tf-candidates`, `tikz-invalid-context`, `theme-unknown`.

---

<a id="phan-3"></a>
## Phần 3: Phase 2 — Động cơ Tổ hợp, Biến cố Ven, Sơ đồ Cây Bayes & Bảng Chéo (`L3`–`L4` Phần A)

### Task 2.1 — Tổ hợp `BigInt`, Nhị thức Newton & Mô hình Hộp bi (`comb`, `newton`, `urn`)

1. **`\ProbCount` (`\fastprob_comb_count:nn`):**
   * Cài đặt 8 phép đếm chính xác trên `BigInt`:
     * `fact`: $n!$ ($0 \le n \le 200$).
     * `perm`: $A_n^k = \prod_{i=0}^{k-1} (n-i)$.
     * `comb`: $C_n^k$ dùng công thức nhân–chia xen kẽ $r \leftarrow \frac{r \cdot (n - i + 1)}{i}$ với $k' = \min(k, n-k)$ để giữ số trung gian nhỏ nhất.
     * `comb-rep`: $C_{n+k-1}^k$.
     * `multinomial`: $\frac{n!}{k_1!\cdots k_m!} = \prod_{j=1}^m C_{s_j}^{k_j}$ với $s_j = \sum_{i=j}^m k_i$.
     * `derangement`: truy hồi tuyến tính $D_0=1, D_1=0, D_i = (i-1)(D_{i-1} + D_{i-2})$.
     * `stirling2`: tam giác quy hoạch động $S(i, j) = j S(i-1, j) + S(i-1, j-1)$.
     * `catalan`: $C_n = \frac{1}{n+1} C_{2n}^n$.
   * Tự động sinh chuỗi `formula` (vd `C_{52}^{5}`, `D_6`) và hỗ trợ chế độ in tại chỗ khi bỏ `id=`.
2. **`\ProbNewton` (`\fastprob_newton_run:nn`):**
   * Tính từng số hạng $T_{k+1} = C_n^k a^{n-k} b^k x^{(n-k)p_x + k q_x}$ trên `BigRat`.
   * Khi có `find-power = m`: giải phương trình bậc nhất $(n-k)p_x + k q_x = m \iff k(q_x - p_x) = m - n p_x$ trên `BigRat`. Kiểm tra $k \in \mathbb{Z} \cap [0, n]$; lưu đầy đủ bước giải (`general_term`, `power_eq`, `found`, `found_k`, `found_term`, `found_coeff`).
   * Khi `find-max-coeff = true`: duyệt $k = 0 \dots n$ so sánh hệ số trên `BigRat` tìm $k^*$ và giá trị lớn nhất.
3. **`\ProbIncExc` (`\fastprob_incexc_run:nn`):**
   * Giải hệ $2^m$ miền nguyên tử ($m \in \{2, 3, 4\}$) bằng biến đổi Möbius nghịch đảo trên tập con để tính `union`, `neither` (khi có `universe`), `exactly.<r>` và `at_least.<r>`; kiểm tra mọi miền nguyên tử $\ge 0$.
4. **`\ProbClassical` (`\fastprob_classical_run:nn`) & `\ProbUrn` (`\fastprob_urn_run:nn`):**
   * `\ProbClassical`: đánh giá hai biểu thức `favorable` và `omega` trên `BigInt`, kiểm tra $0 \le n(A) \le n(\Omega), n(\Omega) > 0$, rút gọn `prob = n(A)/n(\Omega)`.
   * `\ProbUrn`: duyệt đệ quy có cắt nhánh mọi bộ $(k_1, \dots, k_r)$ với $\sum k_i = \text{draw}$ và $0 \le k_i \le n_i$ (nếu `replace=false`), kiểm tra bộ lọc `event`:
     * Không hoàn lại (`replace=false, ordered=false`): cộng $\prod C_{n_i}^{k_i}$ vào $n(A)$, mẫu $n(\Omega) = C_N^d$.
     * Không hoàn lại có thứ tự (`replace=false, ordered=true`): nhân thêm $d!$ (hay $\prod A_{n_i}^{k_i} \cdot \text{multinomial}$).
     * Có hoàn lại (`replace=true`): cộng $\frac{d!}{k_1!\cdots k_r!} \prod n_i^{k_i}$, mẫu $n(\Omega) = N^d$.

### Task 2.2 — Đại số Biến cố & Bộ Giải Hệ Ven (`fastprob-events.code.tex`)

* **Mô hình hệ tuyến tính trên `BigRat`:**
  * Với `count=2`: 4 ẩn nguyên tử $x_{11}=P(A\cap B)$, $x_{10}=P(A\cap \overline{B})$, $x_{01}=P(\overline{A}\cap B)$, $x_{00}=P(\overline{A}\cap \overline{B})$, luôn có phương trình $\sum x_{ij} = 1$.
  * Với `count=3`: 8 ẩn nguyên tử $x_{000}, \dots, x_{111}$ thỏa $\sum x_{ijk} = 1$.
* **Chuyển hóa mọi khóa đầu vào thành ràng buộc:**
  * `p-a`, `p-ab`, `p-union` $\to$ phương trình tuyến tính tổng các ẩn tương ứng.
  * `p-a-given-b = r` $\to$ tuyến tính hóa thành $P(A\cap B) - r P(B) = 0$ (kiểm tra thêm $P(B) > 0$ sau khi giải).
  * `independent=true` $\to$ tính trực tiếp các giao $P(A\cap B) = P(A)P(B)$, $P(A\cap B\cap C) = P(A)P(B)P(C)$ trước khi giải.
  * `mutually-exclusive=true` $\to$ đặt toàn bộ các ẩn có $\ge 2$ bit `1` bằng $0$.
* **Khử Gauss chính xác & Kiểm định nhất quán:** Giải RREF trên `BigRat`; yêu cầu nghiệm duy nhất và $0 \le x_m \le 1$ với mọi miền nguyên tử; nếu mâu thuẫn hoặc thiếu dữ kiện phát lỗi `inconsistent-venn-system`.
* **`\ProbEventQuery`:** Duyệt toàn bộ $4$ (hoặc $8$) mặt nạ bit, đánh giá cây AST `expr` (và `given` nếu có), cộng tổng xác suất các miền thỏa mãn trên `BigRat`.

### Task 2.3 — Sơ đồ Cây Đa tầng, Toàn phần, Bayes & Cây Đảo ngược (`fastprob-tree.code.tex`)

* **Cấu trúc Cây Đa tầng:**
  * Mỗi nút lưu `{node_id, parent_id, depth, edge_prob, joint_prob, label, children_seq}`.
  * Duyệt DFS tính `joint_prob = parent.joint_prob * edge_prob` trên `BigRat`, kiểm chứng bất biến $\sum_{\text{leaf}} P(\text{leaf}) = 1$.
* **`\ProbTotalProb`:** Gom toàn bộ các lá khớp `event` (theo tên nút lá hoặc mẫu đường đi), tính tổng $P(E) = \sum P(\text{leaf})$ trên `BigRat`, đồng thời lưu bản ghi cấu trúc cho công thức ký hiệu `formula_sym` và công thức thế số `formula_num`.
* **`\ProbBayes`:**
  * Tính tử số $P(H \cap E)$ (tổng xác suất lá đi qua nút giả thuyết $H$ và kết thúc ở $E$) và mẫu số $P(E)$.
  * Nếu $P(E) = 0$: lưu `status = zero-evidence` và cảnh báo `zero-evidence-prob` (không chia cho $0$).
  * Khi `hypothesis = all`: tính toàn bộ bảng phân bố hậu nghiệm $P(A_i \mid E)$ cho mọi nút tầng 1.
  * Khi có `invert-into = <inv-tree>`: dựng cây 2 tầng mới với tầng 1 là $\{E, \overline{E}\}$ (xác suất $P(E), 1-P(E)$) và tầng 2 là $\{A_i\}$ với xác suất nhánh là $P(A_i \mid E)$ và $P(A_i \mid \overline{E})$, đăng ký vào sổ đăng ký dưới dạng đối tượng `tree` hoàn chỉnh.
* **Thuật toán Dàn trang Cây 2D (`Core.TreeLayout`):**
  * Bước 1: Duyệt lá từ trên xuống dưới, gán tọa độ dọc cách đều nhau `y(leaf_j) = -j * sibling_sep`.
  * Bước 2: Duyệt hậu tố (bottom-up) gán `y(node) = (y(first_child) + y(last_child)) / 2` và `x(node) = depth * level_sep`. Đảm bảo cây cân đối tuyệt đối ở mọi độ sâu $d = 2, 3, 4$, không bao giờ cắt nhánh hay chồng nhãn.

### Task 2.4 — Bảng Thống kê Chéo $r \times c$ & Cầu nối Bảng–Cây (`fastprob-contingency.code.tex`)

* **`\ProbTable`:**
  * Nhận `counts` (số nguyên $\ge 0$, tổng $N > 0$) hoặc `probs` (`BigRat` tổng bằng $1$).
  * Tính sẵn trên `BigRat`: `row_sum.<r>`, `col_sum.<c>`, `p_row.<r>`, `p_col.<c>`, `p_joint.<r>.<c>`, `p_cond.<r>.<c>` $= P(r \mid c)$ và $P(c \mid r)$.
  * Kiểm tra `is_independent`: đúng khi và chỉ khi $P(r \cap c) = P(r)P(c)$ cho **mọi** cặp ô $(r, c)$ trên `BigRat`.
  * Riêng với bảng $2 \times 2$ (hàng 1 = Bệnh $A$, cột 1 = Dương tính $B$): tự động tính thêm 4 chỉ số y khoa chuẩn: `sensitivity` $= P(B \mid A)$, `specificity` $= P(\overline{B} \mid \overline{A})$, `ppv` $= P(A \mid B)$ và `npv` $= P(\overline{A} \mid \overline{B})$.
* **`\ProbTableToTree`:** Chuyển trực tiếp biên và xác suất có điều kiện của bảng $r \times c$ thành đối tượng `\ProbTree` 2 tầng (`row-first` hoặc `col-first`), kế thừa trọn vẹn `row-labels` và `col-labels`.

---

<a id="phan-4"></a>
## Phần 4: Phase 3 — Động cơ Biến Ngẫu nhiên Rời rạc & 5 Phân bố Kinh điển (`L3`–`L4` Phần B)

### Task 3.1 — Biến Ngẫu nhiên Rời rạc Tổng quát & Tính Mô-men Chính xác (`fastprob-rv.code.tex`)

* **`\ProbRV`:**
  * Parse danh sách `{x_1/p_1, ..., x_m/p_m}`, sắp xếp tăng dần theo $x_i$ trên `BigRat` (nếu có hai giá trị $x_i$ trùng nhau thì cộng gộp xác suất hoặc báo lỗi theo quy ước sạch).
  * Nếu có 1 mục `auto`: tính `missing_prob` $= 1 - \sum_{j \neq k} p_j$; kiểm tra `missing_prob` $\in [0, 1]$, nếu âm phát lỗi `prob-sum-not-one`.
  * Tính chính xác trên `BigRat`:
    * Kỳ vọng $\mu = E(X) = \sum x_i p_i$.
    * Mô-men bậc hai $E(X^2) = \sum x_i^2 p_i$.
    * Phương sai $V(X) = E(X^2) - \mu^2 \ge 0$.
    * Độ lệch chuẩn $\sigma(X)$: lưu cả dạng `Surd` ($\frac{a\sqrt{b}}{c}$) lẫn giá trị thập phân `l3fp`.
    * Hàm tích lũy $F(x_k) = \sum_{i \le k} p_i$, `mode` (tập giá trị $x_i$ có $p_i$ lớn nhất) và `median` (giá trị nhỏ nhất thỏa $F(x_k) \ge \frac{1}{2}$).

### Task 3.2 — Bốn Phân bố Xác suất Kinh điển

1. **`\ProbBinomial` ($X \sim B(n, p)$):**
   * Tính từng $P(X = k) = C_n^k p^k (1-p)^{n-k}$ chính xác trên `BigRat` bằng công thức truy hồi tỷ số $p_{k+1} = p_k \cdot \frac{n-k}{k+1} \cdot \frac{p}{1-p}$ (xử lý riêng biên $p=0$ và $p=1$).
   * Công thức giải tích đối chiếu: $E(X) = np$, $V(X) = np(1-p)$.
2. **`\ProbHypergeom` ($X \sim H(N, K, n)$):**
   * Miền giá trị hợp lệ $k \in [\max(0, n - (N - K)), \min(n, K)]$.
   * Tính chính xác $P(X = k) = \frac{C_K^k C_{N-K}^{n-k}}{C_N^n}$ trên `BigRat`.
   * $E(X) = \frac{nK}{N}$, $V(X) = \frac{nK(N-K)(N-n)}{N^2(N-1)}$ (nếu $N=1$ thì $V=0$).
3. **`\ProbGeometric` ($X \sim G(p)$):**
   * Lưu bảng hữu hạn cho $k = 1, \dots, \texttt{max-k}$ với $P(X=k) = (1-p)^{k-1} p$ trên `BigRat`.
   * Truy vấn động cho mọi $k > \texttt{max-k}$: $P(X=k) = (1-p)^{k-1}p$, $F(k) = 1 - (1-p)^k$, và công thức giải tích chính xác $E(X) = \frac{1}{p}$, $V(X) = \frac{1-p}{p^2}$.
4. **`\ProbPoisson` ($X \sim P(\lambda)$):**
   * Tính $p_0 = e^{-\lambda}$ bằng `l3fp` (độ chính xác 16 chữ số thập phân) và truy hồi $p_k = p_{k-1} \cdot \frac{\lambda}{k}$ cho $k = 1, \dots, \texttt{max-k}$ (tránh tràn $k!$ trong `l3fp`), lưu $E(X) = V(X) = \lambda$ chính xác trên `BigRat`.

### Task 3.3 — Biến đổi Biến Ngẫu nhiên, Tích chập & Chặn Bất đẳng thức (`\ProbRVTransform`)

* **Biến đổi tuyến tính (`linear = {a, b}`):** Ánh xạ mỗi cặp $(x_i, p_i) \mapsto (ax_i + b, p_i)$, đảo thứ tự nếu $a < 0$, cập nhật chính xác $E(Y) = aE(X) + b$, $V(Y) = a^2 V(X)$, $\sigma(Y) = |a|\sigma(X)$.
* **Tổng hai BNN độc lập (`sum = {X, Y}`):** Thực hiện tích chập chính xác $P(Z = z) = \sum_{x_i + y_j = z} P(X=x_i)P(Y=y_j)$ trên `BigRat`, gộp các tổng trùng nhau bằng bảng băm tạm `l3prop` và sắp xếp lại theo thứ tự tăng dần của $z$.
* **Chặn Markov & Chebyshev:**
  * `markov-a = a`: kiểm tra $X \ge 0$ và $a > 0$, trả về cận trên `bound = E(X)/a` và so sánh với xác suất thực $P(X \ge a)$ của đối tượng.
  * `chebyshev-k = k`: kiểm tra $k > 0$, trả về cận `bound = 1/k^2` và so sánh với xác suất thực $P(|X - \mu| \ge k\sigma)$.

---

<a id="phan-5"></a>
## Phần 5: Phase 4 — Truy xuất Dot-Notation, Trình bày Sư phạm SGK & Khảo thí THPT 2025+ (`L5`–`L6 Text`)

### Task 4.1 — Bộ Ba Truy xuất (`fastprob-access.code.tex`)

* **`\ProbVal` (Strictly Expandable):** Khai báo `\NewExpandableDocumentCommand`, hỗ trợ `\ProbVal{id.prop}` và `\ProbVal[id=id.prop]` bằng bộ đọc mở rộng thuần túy (không dùng `\keys_set:nn`). Trả `na` nếu thiếu thuộc tính; đảm bảo hoạt động sạch 100% trong `\edef` và `\fp_eval:n`.
* **`\ProbPrint`:** Tự kích hoạt nhóm lazy cần thiết; hỗ trợ đầy đủ 7 định dạng: `auto`, `frac` ($\frac{p}{q}$), `dec` (dấu phẩy `,` chuẩn VN hoặc `.`), `percent` (nhân $100$ kèm `\%`), `mixed` (hỗn số), `surd` ($\frac{a\sqrt{b}}{c}$ cho độ lệch chuẩn), `raw`.
* **`\ProbGet`:** Kiểm tra control sequence đích hợp lệ; nếu đường dẫn lỗi thì báo lỗi và **giữ nguyên** macro đích; nếu hợp lệ gán cục bộ theo nhóm TeX hiện hành.

### Task 4.2 — Năm Lệnh Trình bày Sư phạm Chuẩn SGK (`fastprob-table-driver.code.tex`)

1. **`\ProbPrintNewton`:**
   * `mode = expansion`: in chuỗi khai triển đã rút gọn dấu (`+`/`-`) chuẩn xác.
   * `mode = find-term`: in đủ 3 bước SGK — (1) Số hạng tổng quát $T_{k+1}$; (2) Giải phương trình số mũ tìm $k$; (3) Kết luận hệ số và số hạng (hoặc báo không tồn tại khi $k$ không nguyên / ngoài $[0, n]$).
2. **`\ProbPrintTreeTable`:**
   * Dựng bảng 4 cột (**Đường đi (Lá) | Phép tính xác suất nhánh | Xác suất đồng thời | Ghi chú**), tô nổi các hàng thuộc `highlight=<tp|bs>` và thêm dòng tổng kiểm chứng $\sum P = 1$.
3. **`\ProbExplainBayes`:**
   * Đọc bản ghi cấu trúc từ `L5` để xuất văn bản tiếng Việt chuẩn SGK Lớp 12 (gọi biến cố theo `labels`, công thức Xác suất Toàn phần có thế số và rút gọn, công thức Bayes có thế số và kết quả tối giản + phần trăm). Hỗ trợ `style = textbook | compact`.
4. **`\ProbPrintTable`:**
   * Dựng bảng $r \times c$ tự động bổ sung cột **Tổng** và hàng **Tổng** (hiển thị cỡ mẫu $N$ ở chế độ `count`, $1$ ở chế độ `prob`, hoặc $100\%$ ở chế độ `percent`).
5. **`\ProbPrintRVTable`:**
   * Dựng bảng phân bố 2 hàng ($X$ và $P(X = x_i)$), tùy chọn hàng thứ 3 cho $F(x_i)$ (`show-cdf=true`), hỗ trợ `orientation = horizontal | vertical`, và khối thế số tính $E(X), V(X), \sigma(X)$ (`show-moments=true`).

### Task 4.3 — Bộ Động cơ Khảo thí THPT 2025+ (`fastprob-exam.code.tex`)

1. **`\ProbBuildTrueFalse`:**
   * Sinh kho ứng viên mệnh đề chuẩn hóa cho từng mức `NB`, `TH`, `VD`, `VDC` theo loại đối tượng nguồn (`tree`+`bayes`, `table`, `events`, `urn`, `rv`/`binomial`/`hypergeom`).
   * **Cơ chế kiểm chứng kép:** Cả mệnh đề đúng lẫn biến thể nhiễu (mệnh đề sai) đều được đối chiếu lại bằng `BigRat` từ dữ liệu nguồn (tránh lỗi tạo biến thể sai vô tình trùng đáp án đúng!).
   * **Chọn tất định có thể tái lập:** Tại mức thứ $i \in \{1..4\}$ có $k_i$ ứng viên hợp lệ, chọn đúng ứng viên tại chỉ số `(seed + i - 1) mod k_i`. Nếu bất kỳ mức nào có $k_i = 0$ $\implies$ phát lỗi `insufficient-tf-candidates` và không ghi sổ đăng ký.
2. **`\ProbPrintTrueFalseItems`:**
   * `mode = student`: chỉ in 4 ý `a)`–`d)`, **tuyệt đối không rò rỉ** đáp án, chứng cứ hay nhãn mức độ `NB`/`TH`/`VD`/`VDC`.
   * `mode = key`: in bảng 4 ý kèm nhãn Đúng/Sai.
   * `mode = solution`: in đầy đủ 4 ý, đáp án, nhãn mức độ (khi `show-levels=true`) và lập luận chứng minh lấy từ `L5`.
   * Hỗ trợ `layout = 1col | 2col`.
3. **`\ProbFormatShortAnswer`:**
   * Nhận đường dẫn `{id.prop}` hoặc `[value=<BigRat>]`.
   * Nếu `decimals = auto`: kiểm tra mẫu số tối giản $q$ chỉ chứa thừa số nguyên tố $2$ và $5$ (thập phân hữu hạn); nếu không hữu hạn $\implies$ báo lỗi `short-answer-nonterminating`.
   * Nếu `decimals = 0..3`: gọi `\__fastprob_rat_round_dec:nnN` (làm tròn nửa ra xa $0$ trên `BigInt`), chuẩn hóa `-0` thành `0`, đổi dấu thập phân theo `decimal-mark = comma | dot`.
   * Đếm chính xác tổng số ký tự (gồm chữ số, dấu `-` và dấu thập phân): nếu $> 4$ $\implies$ phát lỗi `short-answer-overflow` và **giữ nguyên** macro `into`.

---

<a id="phan-6"></a>
## Phần 6: Phase 5 — Động cơ Đồ họa TikZ Độc lập & Theme Engine 3 Tầng (`L6 Graphics`)

### Task 5.1 — Smart Context Hook & Theme Engine 3 Tầng (`fastprob-tikz-driver.code.tex`)

* **Smart Context (`context = auto | standalone | embedded`):**
  * Dùng hook `\AddToHook{env/tikzpicture/begin}` / `end` theo dõi độ sâu `\g__fastprob_tikz_depth_int`.
  * Ở ngoài `tikzpicture`: tự mở và đóng `\begin{tikzpicture}...\end{tikzpicture}` (kèm vẽ nền `canvas` nếu preset như `blueprint-dark` có nền tối!).
  * Ở trong `tikzpicture`: mở `\begin{scope}...\end{scope}` vẽ trực tiếp vào hình hiện hành.
* **Theme Engine 3 Tầng & 5 Preset Dựng sẵn:**
  * Phân giải tuần tự: `Mặc định nội bộ` $\to$ `Tầng 1: Preset Role Styles` (`primary`, `secondary`, `highlight`, `accent`, `canvas`, `label`) $\to$ `Tầng 2: Named Style & \ProbTikzSet` (cục bộ theo nhóm TeX) $\to$ `Tầng 3: Local Call Overrides`.
  * Cài đặt đầy đủ 5 Preset chuẩn xuất bản: `sgk-vietnam`, `exam-bw` (dùng TikZ `patterns` gạch chéo cho cột và Ven thay mảng màu để in photocopy sắc nét), `modern-color`, `beamer-slide`, `blueprint-dark` (nền `#0F172A`, `halo` trùng màu nền tối).

### Task 5.2 — Chi tiết Thuật toán Vẽ cho 9 Lệnh TikZ

1. **`\ProbTikzSet` & `\ProbTikzDefineStyle`:** Quản lý scope cục bộ (`\ProbTikzSet`) và đăng ký mẫu toàn tài liệu (`\ProbTikzDefineStyle`, chặn trùng tên preset).
2. **`\ProbTikzDrawTree`:**
   * Đọc tọa độ đã dàn trang từ `Core.TreeLayout`, hỗ trợ `orientation = right | down`.
   * Nhãn xác suất đặt tại trung điểm cạnh với `sloped, above` + nền `halo` trùng màu `canvas` tránh đè nét.
   * Cột `show-joint = true` căn thẳng hàng dọc bên phải toàn bộ lá (khi `right`) hoặc hàng ngang dưới lá (khi `down`).
   * `highlight = <tp|bs>`: tô nổi bật tất cả nhánh dẫn tới `evidence` bằng `highlight`, và nhấn mạnh riêng nhánh `hypothesis` bằng nét đậm hơn / màu `accent`.
   * `step = beamer`: sinh overlay `\only<1>{...}...\only<d>{...}` theo từng tầng độ sâu cây, đặt sẵn hộp bao ẩn (phantom bounding box) để hình không bao giờ bị giật khung khi chuyển slide!
3. **`\ProbTikzDrawVenn`:**
   * Với 2 tập: hai hình tròn giao nhau đối xứng trong khung chữ nhật $\Omega$; với 3 tập: ba hình tròn đặt tại 3 đỉnh tam giác đều.
   * **Thuật toán tô miền theo biểu thức logic bất kỳ (`shade = {<expr>}`):** Đánh giá AST biểu thức trên $4$ (hoặc $8$) mặt nạ bit nguyên tử; với mỗi miền nguyên tử được chọn, dùng tổ hợp `\begin{scope}` + `\clip` (cho các vòng chứa bit `1`) và `even odd rule` ngược (cho các vòng chứa bit `0`) để tô chính xác $100\%$ mọi biểu thức phức tạp như `(A or B) and not C` hay `A xor B`!
   * Điền giá trị `show-probs = true` vào tọa độ tâm hình học đã tính sẵn của từng miền nguyên tử.
4. **`\ProbTikzDrawDistribution`:**
   * Tự co giãn chiều cao cột trên `l3fp` vừa khít `width` $\times$ `height` (Nice Numbers trên trục $Oy$), tô nổi bật các cột thuộc miền `highlight = {a..b}`.
   * `show-mean = true`: kẻ đường đứng nét đứt tại $x = \mu$ kèm nhãn $\mu$; `show-sd-band = true`: tô băng mờ $[\mu - \sigma, \mu + \sigma]$ phía dưới lớp cột.
5. **`\ProbTikzDrawCDF`:**
   * Vẽ hàm bậc thang $F(x)$ từ $0$ đến $1$ với đường gióng nét đứt tại từng bước nhảy $x_k$: chấm tròn **đặc** tại $(x_k, F(x_k))$ (đầu trái đóng) và chấm tròn **rỗng** (`fill=canvas`) tại $(x_k, F(x_{k-1}))$ (đầu phải mở) theo đúng chuẩn Giải tích.
6. **`\ProbTikzDrawSampleSpace`:**
   * Dựng lưới $M \times N$ ô kích thước `cell-size`, đánh giá biểu thức `event` (hỗ trợ `+`, `-`, `*`, `=`, `!=`, `<`, `<=`, `>`, `>=`, `and`, `or`) trên từng cặp $(x, y)$, tô nổi ô thuận lợi, điền nội dung `pair`/`sum`/`dot`/`none` và tính tự động $n(A)/n(\Omega)$ tối giản cho `show-count=true`.
7. **`\ProbTikzDrawPascal`:**
   * Sinh bảng $C_n^k$ ($0 \le n \le \texttt{rows} \le 10$) căn giữa dạng tam giác lục giác đều; khi bật `highlight-hockey = {k, m}`, vẽ đường bo gậy khúc côn cầu nối $C_k^k, C_{k+1}^k, \dots, C_m^k$ rẽ sang tổng $C_{m+1}^{k+1}$!
8. **`\ProbTikzExportCoords`:** Phát `\coordinate (<prefix><node>)` trong `tikzpicture` đang mở để người dùng vẽ mở rộng tự do.

---

<a id="phan-7"></a>
## Phần 7: Ma trận 20 Tình huống Biên & Bộ 26 Kịch bản Kiểm thử Đa Engine (`qa/`)

### 7.1. Ma trận 20 Tình huống Biên & Ngoại lệ Bắt buộc Kiểm soát

| # | Tình huống biên / suy biến | Tầng xử lý | Hành vi yêu cầu chính xác |
|---:|---|---|---|
| 1 | Giai thừa & tổ hợp cực lớn ($50!$, $100!$, $C_{100}^{50}$) | `L0` | `BigInt` cơ số $10^4$ (và Lua bridge) tính chính xác $100\%$, $0$ lỗi `Arithmetic overflow`. |
| 2 | Tổ hợp biên $C_n^0 = 1$, $C_n^n = 1$, $0! = 1$, $k > n$ | `L4` | Trả đúng $1$ với $k \in \{0, n\}$; trả `0` hoặc báo lỗi `invalid-comb-domain` khi $k > n$ hay $k < 0$. |
| 3 | Nhị thức Newton không tồn tại số hạng chứa $x^m$ ($k \notin \mathbb{Z}$ hoặc $k > n$) | `L4` | Lưu `found = false`, `found_k = na`; `\ProbPrintNewton` in kết luận không tồn tại rõ ràng. |
| 4 | Nhị thức có số mũ âm & phân số phức tạp $(2x - 3/x^2)^6$ | `L1`/`L4` | Giải chính xác $6 - 3k = 0 \implies k = 2$, hệ số $2160$. |
| 5 | Cây xác suất có 2 nhánh `auto` trong cùng một nhóm anh em | `L1` | Báo lỗi `multiple-auto-missing`, dừng `Fail-Before-Commit`. |
| 6 | Cây xác suất có tổng xác suất nhánh khác $1$ (khi không có `auto`) | `L1` | Báo lỗi `prob-sum-not-one`, không ghi sổ đăng ký. |
| 7 | Suy luận Bayes khi $P(E) = 0$ (mẫu số bằng $0$) | `L4` | Lưu `status = zero-evidence`, phát cảnh báo `zero-evidence-prob`, không chia cho $0$. |
| 8 | Cây xác suất sâu 3–4 tầng có số lá không đối xứng | `L3`/`L6` | `TreeLayout` chia đều khoảng cách lá, nút cha đặt giữa các con, không chồng nhãn. |
| 9 | Hệ Ven 2–3 tập có dữ kiện mâu thuẫn (ví dụ $P(A)=0.6, P(B)=0.5, P(A\cap B)=0.7$) | `L4` | Phát hiện ẩn nguyên tử âm ($-0.1 < 0$), báo lỗi `inconsistent-venn-system`. |
| 10 | Bảng $2 \times 2$ có hàng/cột tổng bằng $0$ khi hỏi xác suất điều kiện | `L4` | Trả `na` cho xác suất điều kiện tương ứng, không chia cho $0$. |
| 11 | Biến ngẫu nhiên suy biến (hằng số $P(X = c) = 1$) | `L4` | $E(X) = c$, $V(X) = 0$, $\sigma(X) = 0$ (không lỗi căn của $0$); vẽ cột & CDF chuẩn. |
| 12 | Nhị thức biên $p = 0$ hoặc $p = 1$ ($B(5, 0)$, $B(5, 1)$) | `L4` | Không chia cho $1-p = 0$ trong truy hồi tỷ số; trả $P(X=0)=1$ hoặc $P(X=n)=1$. |
| 13 | Siêu bội $H(N, K, n)$ với $n > N - K$ (giá trị nhỏ nhất $k_{\min} > 0$) | `L4` | Bắt đầu miền tại $k_{\min} = \max(0, n - (N - K))$, trả $P(X=k) = 0$ ngoài miền. |
| 14 | Độ lệch chuẩn có phương sai lớn vượt giới hạn phân tích `Surd` | `L0` | Tự động chuyển sạch sang dạng thập phân chính xác, không làm chậm biên dịch. |
| 15 | `\ProbVal{id.khong_ton_tai}` bên trong `\edef` | `L5` | Mở rộng sạch thành `na`, không gãy `\edef`. |
| 16 | `\ProbGet` gặp đường dẫn sai | `L5` | Báo lỗi và **bảo toàn nguyên vẹn** giá trị cũ của macro đích. |
| 17 | `\ProbFormatShortAnswer` với phân số vô hạn tuần hoàn ($\frac{2}{7}$) ở `decimals=auto` | `L6` | Phát lỗi `short-answer-nonterminating`; ở `decimals=2` làm tròn chính xác thành `0,29`. |
| 18 | `\ProbFormatShortAnswer` ra chuỗi $> 4$ ký tự (`-12,5`, `12,35`) hoặc `-0.001` | `L6` | Chặn chuỗi $> 4$ ô (`short-answer-overflow`), chuẩn hóa `-0` thành `0`. |
| 19 | `\ProbTikzDrawTree` / `Venn` gọi bên trong `tikzpicture` có sẵn vs đứng độc lập | `L6` | Smart Context tự chọn `scope` vs `tikzpicture`, không lỗi lồng `tikzpicture`. |
| 20 | Chữ Việt Unicode trong nhãn `labels={...}` trên cả `pdfLaTeX`, `XeLaTeX`, `LuaLaTeX` | `L6` | Không gãy `expl3` token handling khi gặp ký tự UTF-8 tiếng Việt. |

### 7.2. Ma trận 26 Bộ Kiểm thử Tự động (`tests/` & `qa/qa.py`)

Toàn bộ chạy tự động trên **3 engine (`pdfLaTeX`, `XeLaTeX`, `LuaLaTeX`)**:

* **Nhóm A — Lõi Số học, Parser & Store (`T01`–`T05`):**
  * `T01`: `BigInt` cơ số $10^4$ & Lua bridge ($50!$, $C_{52}^5$, $C_{100}^{50}$, GCD lớn, làm tròn nửa ra xa $0$).
  * `T02`: `BigRat` & `Surd` (rút gọn chéo, `%`/thập phân $\to$ phân số, $\sqrt{\frac{14}{25}} = \frac{\sqrt{14}}{5}$).
  * `T03`: Dual-Entry `l3keys` (tương đương Targeted vs Pure, lỗi trùng đích, lỗi trùng ID, Atomic Commit).
  * `T04`: Parser cây đa tầng (`auto` complement, kiểm tổng $= 1$), parser nhị thức, parser logic biến cố.
  * `T05`: Linter tĩnh `qa/lint_dag.py` xác minh 100% tuân thủ DAG 7 tầng (lõi `L0`–`L5` sạch TikZ & sạch text Việt).
* **Nhóm B — Tổ hợp, Biến cố, Cây Bayes & Bảng Chéo (`T06`–`T11`):**
  * `T06`: `\ProbCount` (8 phép đếm: `fact`, `perm`, `comb`, `comb-rep`, `multinomial`, `derangement`, `stirling2`, `catalan`).
  * `T07`: `\ProbNewton` (`(2x - 3/x^2)^6` tìm $k=2 \implies 2160$, trường hợp không tồn tại, `find-max-coeff`).
  * `T08`: `\ProbIncExc` (2–4 tập), `\ProbClassical` (biểu thức `C(n,k)` lớn), `\ProbUrn` (có/không hoàn lại, nhiều màu).
  * `T09`: `\ProbEvents` (2 & 3 tập, độc lập, xung khắc, điều kiện, từ chối dữ kiện âm) & `\ProbEventQuery`.
  * `T10`: `\ProbTree` (2–3 tầng), `\ProbTotalProb`, `\ProbBayes` (đối chiếu $P(B)=\frac{343}{5000}, P(A\mid B)=\frac{2}{7}$), cây đảo ngược `invert-into`, ca biên $P(E)=0$.
  * `T11`: `\ProbTable` ($2 \times 2$ y khoa: sensitivity $95\%$, PPV $\frac{19}{25}$; bảng $3 \times 4$) & `\ProbTableToTree`.
* **Nhóm C — BNN Rời rạc & 5 Phân bố (`T12`–`T15`):**
  * `T12`: `\ProbRV` (tự giải `auto`, hằng số $V=0$, $E, V, \sigma$, CDF, `mode`, `median`).
  * `T13`: `\ProbBinomial` ($B(5; 0{,}4)$ và biên $p=0, p=1$) & `\ProbHypergeom` ($H(10, 6, 3)$: $E=\frac{9}{5}, V=\frac{14}{25}$).
  * `T14`: `\ProbGeometric` ($G(p)$ với truy vấn vượt `max-k`) & `\ProbPoisson` ($P(\lambda)$ không tràn $k!$).
  * `T15`: `\ProbRVTransform` ($Y = 10X - 5 \implies E=13, V=56$; tích chập $X + Y$; cận Markov/Chebyshev).
* **Nhóm D — Truy xuất, Sư phạm & Khảo thí THPT 2025+ (`T16`–`T19`):**
  * `T16`: `\ProbVal` trong `\edef`, `\ProbPrint` (7 định dạng `frac`/`dec`/`percent`/`mixed`/`surd`/`raw`), `\ProbGet`.
  * `T17`: `\ProbPrintNewton`, `\ProbPrintTreeTable`, `\ProbExplainBayes`, `\ProbPrintTable`, `\ProbPrintRVTable`.
  * `T18`: `\ProbBuildTrueFalse` & `\ProbPrintTrueFalseItems` (tái lập theo `seed`, bản `student` không lộ đáp án/mức độ, 1 cột & 2 cột).
  * `T19`: `\ProbFormatShortAnswer` (làm tròn `2/7` $\to$ `0,29`, chặn $> 4$ ô, chặn vô hạn ở `auto`, chuẩn hóa `-0` $\to$ `0`).
* **Nhóm E — Đồ họa TikZ, Themes & 4 Golden MWEs (`T20`–`T26`):**
  * `T20`: Smart Context (`standalone` vs `embedded`), Theme 3 tầng & 5 Preset (`sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`).
  * `T21`: `\ProbTikzDrawTree` (ngang/dọc, `highlight`, `show-joint`, `step=beamer` giữ hộp bao).
  * `T22`: `\ProbTikzDrawVenn` (2 & 3 tập, tô miền biểu thức logic phức tạp `(A or B) and not C`).
  * `T23`: `\ProbTikzDrawDistribution` (PMF + $\mu$ + băng $\pm\sigma$ + `highlight`) & `\ProbTikzDrawCDF` (bậc thang chấm đặc/rỗng).
  * `T24`: `\ProbTikzDrawSampleSpace` (xúc xắc $6 \times 6$, $10/36 = 5/18$), `\ProbTikzDrawPascal` (hockey-stick) & `\ProbTikzExportCoords`.
  * `T25`: Biên dịch & kiểm chuẩn tự động 4 Kịch bản MWE Phần 3 (`3.1`, `3.2`, `3.3`, `3.4`) trên `LuaLaTeX` & `XeLaTeX`.
  * `T26`: Kiểm thử tương thích `pdfLaTeX` (dùng `fontenc` T5) cho toàn bộ lõi tính toán và hình vẽ.

---

<a id="phan-8"></a>
## Phần 8: Lộ trình Thực thi Theo 6 Sprint Nguyên tử & Tiêu chí Nghiệm thu (DoD)

### 8.1. Lộ trình 6 Sprint Nguyên tử (Atomic Sprints)

| Sprint | Trọng tâm kỹ thuật | Tệp sản phẩm chính | Bộ Test nghiệm thu |
| :---: | :--- | :--- | :--- |
| **Sprint 1** | **Hạ tầng Lõi (`L0`–`L2`, `L5`):** `BigInt` ($10^4$ + Lua bridge), `BigRat`, `Surd`, `l3msg`, Dual-Entry Parser, Store Atomic Commit, `\ProbVal`/`\ProbPrint`/`\ProbGet` | `kernel-*`, `msg`, `parser`, `store`, `access`, `bigint.lua` | `T01`–`T05`, `T16` |
| **Sprint 2** | **Đại số Tổ hợp (`L3`–`L4`):** `\ProbCount` (8 phép), `\ProbNewton`, `\ProbIncExc`, `\ProbClassical`, `\ProbUrn` | `comb`, `newton`, `urn` | `T06`–`T08` |
| **Sprint 3** | **Biến cố, Cây Bayes & Bảng Chéo (`L3`–`L4`):** `\ProbEvents`, `\ProbEventQuery`, `\ProbTree`, `\ProbTotalProb`, `\ProbBayes` (+ cây đảo ngược), `TreeLayout`, `\ProbTable`, `\ProbTableToTree` | `events`, `tree`, `contingency` | `T09`–`T11` |
| **Sprint 4** | **BNN & 5 Phân bố Kinh điển (`L3`–`L4`):** `\ProbRV`, `\ProbBinomial`, `\ProbHypergeom`, `\ProbGeometric`, `\ProbPoisson`, `\ProbRVTransform` | `rv` | `T12`–`T15` |
| **Sprint 5** | **Sư phạm SGK & Khảo thí THPT 2025+ (`L6 Text`):** 5 lệnh bảng/lời giải tiếng Việt + 3 lệnh khảo thí (`BuildTrueFalse`, `PrintTrueFalseItems`, `FormatShortAnswer`) | `table-driver`, `exam` | `T17`–`T19` |
| **Sprint 6** | **Đồ họa TikZ, Theme 3 Tầng & Phát hành (`L6 Graphics`):** 9 lệnh TikZ, 5 Preset, Smart Context, Beamer overlay, 4 Golden MWEs & hồi quy 3 engine | `tikz-driver`, `examples/mwe-*.tex` | `T20`–`T26` (100% PASS) |

### 8.2. Bảng Checkpoints Nghiệm thu Cuối cùng (Definition of Done)

* [ ] **CP-01:** `100%` **38/38 lệnh công khai** và toàn bộ khóa `l3keys` khớp chính xác 1-1 với SSOT `design-001_2026-11-20_api-fastprob-probcompute-v2.md`.
* [ ] **CP-02:** Cả hai dạng gọi Targeted (`\ProbCmd{id}[...]`) và Pure (`\ProbCmd[id=..., ...]`) hoạt động đồng nhất $100\%$, bắt chặt lỗi trùng đích và không ghi bẩn sổ đăng ký khi gặp lỗi.
* [ ] **CP-03:** `qa/lint_dag.py` xác nhận `0` vi phạm kiến trúc 7 tầng DAG và `0` phụ thuộc vào gói ngoài (`cornellnote`).
* [ ] **CP-04:** Động cơ `BigInt`/`BigRat` tính chính xác $C_{52}^5 = 2\,598\,960$, $50!$, $100!$ với $0$ lỗi tràn số trên cả `pdfLaTeX`, `XeLaTeX` và `LuaLaTeX`.
* [ ] **CP-05:** Rút gọn căn thức `Surd` xuất chính xác $\sigma(X) = \frac{\sqrt{14}}{5}$ cho $H(10,6,3)$ và fallback an toàn khi số quá lớn.
* [ ] **CP-06:** Hệ Ven 2–3 tập giải chính xác trên `BigRat` và từ chối mọi bộ dữ kiện sinh miền âm; Cây Bayes 2–4 tầng tự bù `auto` và sinh cây đảo ngược chuẩn xác.
* [ ] **CP-07:** Toàn bộ 5 phân bố (`RV`, `Binomial`, `Hypergeom`, `Geometric`, `Poisson`) và tích chập `sum={X,Y}` cho kết quả khớp tuyệt đối với công thức giải tích.
* [ ] **CP-08:** `\ProbVal` mở rộng sạch trong `\edef`; `\ProbGet` không ghi đè macro đích khi đường dẫn lỗi.
* [ ] **CP-09:** Bộ Khảo thí THPT 2025+ tái lập $100\%$ theo `seed`, bản `student` không rò rỉ đáp án, và `\ProbFormatShortAnswer` chặn chính xác chuỗi $> 4$ ô ký tự.
* [ ] **CP-10:** Toàn bộ 9 lệnh TikZ vận hành mượt ở cả 2 ngữ cảnh (`standalone` / `embedded`), đủ 5 preset Theme 3 tầng, Ven tô đúng mọi biểu thức logic, CDF có chấm đặc/rỗng chuẩn và Beamer không giật khung.
* [ ] **CP-11:** Toàn bộ **4 Kịch bản MWE Phần 3** biên dịch $0$ lỗi và khớp $100\%$ từng con số trong bảng đối chiếu chuẩn.
* [ ] **CP-12:** Bộ kiểm thử `T01`–`T26` đạt **100% PASS** trên cả 3 engine TeX, đồng bộ tài liệu `api/` và `examples/` trước khi gắn thẻ phát hành `v2.0.0`.