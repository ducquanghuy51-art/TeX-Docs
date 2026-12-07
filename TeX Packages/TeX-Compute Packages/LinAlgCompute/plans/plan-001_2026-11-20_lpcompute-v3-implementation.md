# KẾ HOẠCH THỰC THI KỸ THUẬT TOÀN DIỆN (`plan-001`)

## Xây Dựng Hệ Sinh Thái `LPCompute` v3.0 — Đại Số Tuyến Tính, Miền Nghiệm 2D, Quy Hoạch Tuyến Tính & Đồ Họa TikZ Chính Xác (`expl3`)

* **Mã kế hoạch:** `plan-001`
* **Ngày lập:** `2026-11-20`
* **Tài liệu đặc tả nguồn (SSOT):** `design_02_20261119_api_fastlinalg_lpcompute_2.md` (`LPCompute` v3.0)
* **Tên gói & Module `expl3`:** `lpcompute.sty` · tiền tố lệnh người dùng `\LP...` · module nội bộ `lpcompute`
* **Chế độ triển khai:** **Greenfield / Clean-Slate Architecture** — xây dựng sạch từ đầu theo đặc tả v3.0 (không mang nợ kỹ thuật từ các lệnh phân rã cũ).
* **Phạm vi bao phủ:** **100%** — Toàn bộ **27 lệnh công khai cốt lõi** + **4 lệnh Khảo thí Phụ lục A** (tách riêng thành Pha mở rộng độc lập), **7 loại đối tượng**, **5 bộ giải đại số/hình học**, **10 phép toán ma trận**, **6 thuật toán hình học TikZ**, và **3 kịch bản MWE hoàn chỉnh**.

---

## MỤC LỤC KẾ HOẠCH

1. [Kiến trúc Tổng thể, Phân rã Module & Ma trận Bao phủ 100%](#phan-1)
2. [Phase 1 — Hạ tầng Số học `Rat`/`QuadRad`, Parser & Kho Trạng thái (`L0`–`L3`)](#phan-2)
3. [Phase 2 — Năm Bộ Giải Đại số & Hình học Chính xác (`L4`)](#phan-3)
4. [Phase 3 — Hệ thống Truy xuất Dot-Notation & Trình bày Tự luận SGK (`L3`, `L5`)](#phan-4)
5. [Phase 4 — Động cơ Đồ họa TikZ, Ngữ cảnh Thông minh & Style 3 Tầng (`L6`)](#phan-5)
6. [Phase 5 *(Mở rộng)* — Phân hệ Khảo thí THPT 2025+ (Phụ lục A)](#phan-6)
7. [Ma trận Xử lý Biên, Chẩn đoán Lỗi & Bộ Kiểm thử Đa Engine (`qa/`)](#phan-7)
8. [Lộ trình Thực thi Theo Sprint & Tiêu chí Nghiệm thu (Definition of Done)](#phan-8)

---

<a id="phan-1"></a>
## Phần 1: Kiến trúc Tổng thể, Phân rã Module & Ma trận Bao phủ 100%

### 1.1. Cây Cấu trúc Tệp Mục tiêu (Modular File Tree)

Toàn bộ mã nguồn được tổ chức thành 1 tệp vỏ nạp gói và 12 module `src/*.code.tex` theo nguyên tắc trách nhiệm đơn nhất (Single Responsibility Principle), sẵn sàng đóng gói thành 1 tệp phân phối CTAN bằng `l3build`:

```text
lpcompute/
├── lpcompute.sty                          # Entry wrapper: kiểm tra engine, nạp xparse/l3keys/tikz (nếu có), nạp src/*.code.tex
├── src/
│   ├── lpcompute-kernel-bigint.code.tex   # [L0] Số nguyên đa chính xác (cơ số 10^4), GCD Euclid lớn
│   ├── lpcompute-kernel-rat.code.tex      # [L0] Phân số tối giản Rat (p/q), căn bậc hai đại số QuadRad (a + b\sqrt{d})
│   ├── lpcompute-msg.code.tex             # [L0] Toàn bộ danh mục chẩn đoán l3msg (warning/error)
│   ├── lpcompute-parser.code.tex          # [L1] Dual-Entry l3keys dispatcher, tách ngoặc theo độ sâu, parser affine/ma trận/hóa học
│   ├── lpcompute-store.code.tex           # [L2-L3] Sổ đăng ký ID (l3prop), Atomic Commit, trì hoãn solve=false, Dot-Notation Accessors
│   ├── lpcompute-solver-gauss.code.tex    # [L4] Solver 1: GaussJordan RREF, lưu vết hàng, Cramer, Inverse
│   ├── lpcompute-solver-param.code.tex    # [L4] Solver 2: ParametricLinear 2x2 (D, Dx, Dy bậc <= 2, nghiệm vô tỉ, D \equiv 0)
│   ├── lpcompute-solver-region.code.tex   # [L4] Solver 3: HalfPlane2D (khả thi dấu ngặt, đỉnh thật, hướng lùi, Sutherland-Hodgman)
│   ├── lpcompute-solver-simplex.code.tex  # [L4] Solver 4: Simplex2D (cực trị thực, sup/inf unattained, chiếu trục F, Integer LP)
│   ├── lpcompute-solver-matrix.code.tex   # [L4] Solver 5: MatrixAlgebra (10 phép toán ma trận & bản ghi vô hướng)
│   ├── lpcompute-pedagogy.code.tex        # [L5] 8 lệnh trình bày tự luận SGK, CASIO 580/880, cân bằng Hóa học
│   ├── lpcompute-tikz.code.tex            # [L6] Hook ngữ cảnh tikzpicture, Style 3 tầng, 6 thuật toán hình học & 10 lệnh TikZ
│   └── lpcompute-exam.code.tex            # [Pha 5 - Phụ lục A] 4 lệnh khảo thí THPT 2025+ (tách rời, bật có điều kiện)
├── tests/                                 # Bộ kiểm thử tự động (24 test suites)
├── examples/                              # 3 kịch bản MWE hoàn chỉnh (3.1, 3.2, 3.3)
└── qa/                                    # Runner đa engine (pdfLaTeX, XeLaTeX, LuaLaTeX) & linter kiểm tra DAG
```

### 1.2. Sơ đồ Phụ thuộc Phân tầng 7 Lớp (Strict 7-Layer DAG)

```mermaid
flowchart TD
  L6["L6 · lpcompute-tikz.code.tex<br/>(10 lệnh TikZ, Style 3 tầng, 6 thuật toán hình học)"]
  L5["L5 · lpcompute-pedagogy.code.tex<br/>(8 lệnh tự luận SGK, CASIO, Hóa học)"]
  L4["L4 · 5 Solvers (Gauss, Param, HalfPlane2D, Simplex2D, Matrix)"]
  L3["L3 · lpcompute-store.code.tex<br/>(Registry l3prop, Atomic Commit, \LPVal/\LPPrint/\LPGet)"]
  L2["L2 · 7 Algebraic Data Models<br/>(system, sys_sol, ineq_system, region, objective, opt, matrix)"]
  L1["L1 · lpcompute-parser.code.tex<br/>(Dual-Entry l3keys, Affine/Matrix/Chem Parsers)"]
  L0["L0 · Kernel (BigInt 10^4, Rat p/q, QuadRad, l3msg)"]

  L6 --> L5
  L6 --> L3
  L6 --> L1
  L5 --> L4
  L5 --> L3
  L5 --> L1
  L4 --> L3
  L4 --> L1
  L4 --> L0
  L3 --> L2
  L2 --> L0
  L1 --> L0
```

**Bất biến kiến trúc bắt buộc:**
1. Tầng `L0`–`L4` **tuyệt đối không** sinh mã trình bày LaTeX văn bản, bảng hay TikZ.
2. Mọi quyết định đại số (so sánh bằng 0, kiểm tra dấu ngặt, tính hạng, đếm điểm nguyên) chạy **100% trên `L0` (`Rat`/`QuadRad`)**, cấm dùng `l3fp`. `l3fp` chỉ được dùng ở `L6` sau khi đã hoàn tất toán học để ánh xạ sang kích thước giấy `cm`/`pt`.
3. Tầng `L6` không bao giờ thay đổi dữ liệu toán học trong `L3`.

### 1.3. Ma trận Đối chiếu Độ phủ 100% (SSOT Coverage Matrix)

| Nhóm | Lệnh Công khai | Entry Point `expl3` | Tệp đích | Phase / Sprint |
| :--- | :--- | :--- | :--- | :--- |
| **1. Khởi tạo & Giải** | `\LPSystem` | `\lpcompute_system_entry:nn` | `solver-gauss` / `param` | Phase 2 / Sprint 2 |
| *(6 lệnh)* | `\LPIneqSystem` | `\lpcompute_ineq_entry:nn` | `solver-region` | Phase 2 / Sprint 3 |
| | `\LPObjective` | `\lpcompute_objective_entry:nn` | `store` | Phase 1 / Sprint 1 |
| | `\LPMatrix` | `\lpcompute_matrix_entry:nn` | `solver-matrix` | Phase 2 / Sprint 2 |
| | `\LPSolve` | `\lpcompute_solve:n` | `store` (dispatcher) | Phase 2 / Sprint 2 |
| | `\LPOptimize` | `\lpcompute_optimize_entry:nn` | `solver-simplex` | Phase 2 / Sprint 3 |
| **2. Truy xuất** | `\LPVal` | `\lpcompute_get_val:n` | `store` | Phase 3 / Sprint 4 |
| *(3 lệnh)* | `\LPPrint` | `\lpcompute_print_val:nn` | `store` | Phase 3 / Sprint 4 |
| | `\LPGet` | `\lpcompute_assign_val:nn` | `store` | Phase 3 / Sprint 4 |
| **3. Tự luận SGK** | `\LPExplainRegionSteps` | `\lpcompute_pedagogy_explain_region:nn` | `pedagogy` | Phase 3 / Sprint 4 |
| *(8 lệnh)* | `\LPPrintVertexTable` | `\lpcompute_table_print_vertices:nn` | `pedagogy` | Phase 3 / Sprint 4 |
| | `\LPPrintVertexList` | `\lpcompute_region_print_vertices:nn` | `pedagogy` | Phase 3 / Sprint 4 |
| | `\LPPrintGaussSteps` | `\lpcompute_table_print_gauss:nn` | `pedagogy` | Phase 3 / Sprint 4 |
| | `\LPPrintParamDiscussion` | `\lpcompute_pedagogy_print_param:nn` | `pedagogy` | Phase 3 / Sprint 4 |
| | `\LPPrintMatrix` | `\lpcompute_matrix_print:nn` | `pedagogy` | Phase 3 / Sprint 4 |
| | `\LPCasioSystemKeys` | `\lpcompute_pedagogy_casio_keys:nn` | `pedagogy` | Phase 3 / Sprint 4 |
| | `\LPBalanceChemEq` | `\lpcompute_app_balance_chem:n` | `pedagogy` | Phase 3 / Sprint 4 |
| **4. Đồ họa TikZ** | `\LPTikzSet` | `\lpcompute_tikz_set:n` | `tikz` | Phase 4 / Sprint 5 |
| *(10 lệnh)* | `\LPTikzDefineStyle` | `\lpcompute_tikz_define_style:nn` | `tikz` | Phase 4 / Sprint 5 |
| | `\LPTikzDrawRegion` | `\lpcompute_tikz_draw_region:nn` | `tikz` | Phase 4 / Sprint 5 |
| | `\LPTikzDrawSystem` | `\lpcompute_tikz_draw_system:nn` | `tikz` | Phase 4 / Sprint 5 |
| | `\LPTikzDrawParamLine` | `\lpcompute_tikz_draw_param_line:n` | `tikz` | Phase 4 / Sprint 5 |
| | `\LPTikzDrawStep` | `\lpcompute_tikz_draw_step:nn` | `tikz` | Phase 4 / Sprint 5 |
| | `\LPTikzDrawObjective` | `\lpcompute_tikz_draw_objective:nn` | `tikz` | Phase 4 / Sprint 5 |
| | `\LPTikzDrawLattice` | `\lpcompute_tikz_draw_lattice:nn` | `tikz` | Phase 4 / Sprint 5 |
| | `\LPTikzTestPoint` | `\lpcompute_tikz_test_point:nn` | `tikz` | Phase 4 / Sprint 5 |
| | `\LPTikzExportCoords` | `\lpcompute_tikz_export_coords:nn` | `tikz` | Phase 4 / Sprint 5 |
| **5. Phụ lục A** | `\LPExam` | `\lpcompute_exam_entry:nn` | `exam` | Phase 5 / Sprint 6 |
| *(4 lệnh — Mở rộng)* | `\LPBuildTrueFalse` | `\lpcompute_exam_build_tf:nn` | `exam` | Phase 5 / Sprint 6 |
| | `\LPPrintTrueFalseItems` | `\lpcompute_exam_print_tf:nn` | `exam` | Phase 5 / Sprint 6 |
| | `\LPFormatShortAnswer` | `\lpcompute_exam_format_short_answer:nn` | `exam` | Phase 5 / Sprint 6 |

---

<a id="phan-2"></a>
## Phần 2: Phase 1 — Hạ tầng Số học `Rat`/`QuadRad`, Parser & Kho Trạng thái (`L0`–`L3`)

### Task 1.1 — Động cơ Số học Đa chính xác (`src/lpcompute-kernel-bigint.code.tex` & `rat.code.tex`)

* **Biểu diễn `BigInt` an toàn tràn TeX:**
  * Lưu số nguyên lớn dạng `{<sign>}{<chunk_k>, ..., <chunk_0>}` theo cơ số $B = 10^4$ (`0..9999` mỗi khối).
  * **Lý do kỹ thuật:** Tích hai khối lớn nhất là $9999 \times 9999 < 10^8 \ll 2^{31}-1 \approx 2{,}14 \times 10^9$, cho phép cộng dồn hàng chục tích từng phần trong `\int_eval:n` trên cả `pdfLaTeX`, `XeLaTeX` và `LuaLaTeX` mà tuyệt đối không gặp `Arithmetic overflow`.
  * **Các hàm lõi bắt buộc:**
    * `\__lpcompute_bi_add:nnN`, `\__lpcompute_bi_sub:nnN`, `\__lpcompute_bi_mul:nnN`, `\__lpcompute_bi_divmod:nnNN` (chia Knuth rút gọn theo cơ số $10^4$), `\__lpcompute_bi_gcd:nnN` (Euclid kết hợp Lehmer/nhị phân), `\__lpcompute_bi_compare:nn` (expandable trả về `-1`, `0`, `1`).
* **Biểu diễn `Rat` tối giản:**
  * Chuỗi chuẩn hóa nội bộ `{<p_bi>}{<q_bi>}` với $q > 0$, $\gcd(|p|, q) = 1$, số $0$ luôn là `{0}{1}`. Chuỗi xuất máy cho `\LPVal` là `p/q` (hoặc `p` nếu $q = 1$).
  * **Tối ưu chống phình tử/mẫu:**
    * Trước khi nhân $\frac{p_1}{q_1} \cdot \frac{p_2}{q_2}$: rút gọn chéo $g_1 = \gcd(|p_1|, q_2)$ và $g_2 = \gcd(|p_2|, q_1)$.
    * Trước khi cộng $\frac{p_1}{q_1} + \frac{p_2}{q_2}$: chia cho $g = \gcd(q_1, q_2)$ để tính $\frac{p_1(q_2/g) + p_2(q_1/g)}{(q_1/g)\cdot q_2}$ rồi rút gọn kết quả.
  * **Các hàm lõi bắt buộc:**
    * `\__lpcompute_rat_parse:nN` (nhận số nguyên, phân số `p/q`, thập phân hữu hạn `2.75` $\to$ `11/4`; từ chối mẫu $0$ bằng `l3msg`), `\__lpcompute_rat_add:nnN`, `_sub:nnN`, `_mul:nnN`, `_div:nnN`, `_neg:nN`, `_abs:nN`, `_pow:nnN` (bình phương liên tiếp $O(\log n)$), `_cmp:nnN`, `_to_fp:n` (chuyển sang `l3fp` chỉ dùng cho TikZ), `_format_frac:nN`, `_format_dec:nnN` (dấu phẩy `,`, tối đa 6 chữ số, bỏ số `0` thừa), `_format_mixed:nN`.
* **Biểu diễn Căn bậc hai Đại số `QuadRad` (phục vụ `ParametricLinear`):**
  * Khi $D(m) = \alpha m^2 + \beta m + \gamma = 0$ có biệt thức $\Delta > 0$ không phải số chính phương, nghiệm thực vô tỉ được biểu diễn chính xác dạng bộ ba `{<a_rat>}{<b_rat>}{<d_int>}` biểu diễn $a + b\sqrt{d}$ với $d > 1$ không chứa ước chính phương ($d$ square-free).
  * Cài đặt cộng, trừ, nhân, kiểm tra bằng $0$ ($a + b\sqrt{d} = 0 \iff a = 0 \land b = 0$) và đánh giá đa thức tại $m_0 = a + b\sqrt{d}$ để kiểm tra hạng ma trận bổ sung $[A(m_0) \mid b(m_0)]$ chính xác $100\%$ mà không xấp xỉ!

### Task 1.2 — Bộ Phân tích Cú pháp & Dual-Entry `l3keys` Dispatcher (`src/lpcompute-parser.code.tex`)

* **Cơ chế Dual-Entry Key-Value (`\__lpcompute_dispatch:nnnn`):**
  * Mọi lệnh có đối tượng đích dùng chữ ký `\NewDocumentCommand \LPCmd { g O{} }`:
    1. Nếu `#1` (`{<id>}`) được truyền **và** bên trong `#2` (`[...]`) cũng có khóa `id=` $\to$ phát lỗi `dual-target-conflict` và hủy lệnh.
    2. Nếu `#1` không truyền, đọc bắt buộc `id=` từ `#2`; nếu thiếu $\to$ phát lỗi `missing-id`.
    3. Xác thực tên ID theo regex `^[A-Za-z][A-Za-z0-9_-]*$` (dùng `\regex_match:NnTF`); nếu sai $\to$ phát lỗi `invalid-id`.
  * **Xử lý riêng cho 3 lệnh truy xuất (`\LPVal`, `\LPPrint`, `\LPGet`):**
    * `\LPPrint` hỗ trợ cả `\LPPrint[dec]{he.x}` lẫn `\LPPrint[fmt=dec, id=he.x]`.
    * `\LPVal` giữ **expandable hoàn toàn** (xem Task 3.1).
  * **Bảo toàn thông tin ngoặc nhọn cho khóa `obj=` trong `\LPOptimize`:**
    * Đặc tả yêu cầu phân biệt `obj=x` (ID của đối tượng `\LPObjective` tên `x`) với `obj={x}` (biểu thức trực tiếp $F = x$).
    * *Giải pháp kỹ thuật `expl3`:* Trước khi chạy `\keys_set:nn`, quét token list đối số tùy chọn bằng `\__lpcompute_peek_braced_key:nnN { obj } {#2} \l__lpcompute_obj_was_braced_bool` (kiểm tra xem token ngay sau `obj=` có phải nhóm `{...}` hay không bằng `\peek_meaning:NTF \c_group_begin_token`) trước khi `l3keys` tự động lột một lớp ngoặc.
* **Bộ tách danh sách theo độ sâu ngoặc (`\__lpcompute_split_top_level:nnN`):**
  * Dùng cho `points={O(0,0), N(4,1)}` (tách dấu `,` ngoài ngoặc `(...)`), `window={xmin:xmax, ymin:ymax}` và ma trận `entries={1,2; 3,4}` (tách `;` hàng rồi `,` cột, kiểm tra đồng đều số cột).
* **Bộ phân tích Biểu thức Tuyến tính / Affine (`\__lpcompute_parse_affine:nnnN`):**
  * Hỗ trợ đầy đủ: dấu `+`/`-` ở đầu, tích tường minh `2*x`, tích ngầm `2x`, phân số `(3/2)*x` hoặc `3/2*x`, thập phân `0.5*x`, hệ số chứa tham số `(m-1)*x`, `m*x`, hằng số hai vế (`2x + y - 4 = 0` hay `2x + y = 4`).
  * Kiểm tra tính tuyến tính sau chuẩn hóa: phát hiện và báo lỗi `nonlinear-expression` nếu gặp $x^2$, $x \cdot y$, hay $m^2 \cdot x$ (khi `param=m` chỉ cho phép hệ số affine theo $m$).
  * Chuẩn hóa quan hệ: `=`, `<=`, `>=`, `<`, `>` (tự động đảo chiều nếu chuyển vế và chuẩn hóa bất phương trình về dạng $a x + b y \le c$ hoặc $a x + b y < c$ kèm giữ lại dấu gốc `rel` để hiển thị).

### Task 1.3 — Mô hình 7 Đối tượng, Kho Trạng thái & Giao dịch Nguyên tử (`src/lpcompute-store.code.tex`)

* **Cấu trúc sổ đăng ký (`l3prop`):**
  * `\g__lpcompute_registry_type_prop`: ánh xạ `<id>` $\to$ `{system | ineq_system | objective | opt | matrix | matrix_scalar}`.
  * `\g__lpcompute_registry_state_prop`: ánh xạ `<id>` $\to$ `{pending | solved}` (phục vụ `solve=false` $\to$ `\LPSolve`).
  * `\g__lpcompute_obj_<id>_prop`: bảng phẳng chứa toàn bộ thuộc tính chuẩn hóa của `<id>` (khóa là đường dẫn con `<prop>`, ví dụ `x`, `eq.1.coeff.x`, `vertex.2.x`, `cell.1.2`).
* **Cơ chế Giao dịch Nguyên tử (`Fail-Before-Commit`):**
  1. Kiểm tra ID chưa tồn tại trong `\g__lpcompute_registry_type_prop` (mỗi ID chỉ được khai báo 1 lần trong tài liệu).
  2. Mọi bước parse và giải ghi vào `l3prop` tạm cục bộ `\l__lpcompute_stage_prop`.
  3. Chỉ khi cờ `\l__lpcompute_error_bool` là `false`, mới gọi `\__lpcompute_store_commit:nnn {<id>} {<type>} {<state>}` để chép từ stage sang biến toàn cục. Nếu có bất kỳ lỗi nào, sổ đăng ký giữ nguyên 100% không bị bẩn.
* **Cơ chế Trì hoãn (`solve=false`) & Idempotent `\LPSolve{<id>}`:**
  * Khi `solve=false`: lưu dữ liệu đầu vào đã parse hợp lệ (phương trình, hệ số, ô ma trận, và cả các tùy chọn in tự động `show-steps`, `show-keys`, `explain`, `print`) với trạng thái `pending`. Các thuộc tính đầu vào (`eq.i`, `cell.i.j`, `rows`, `cols`) đọc được ngay; các thuộc tính kết quả chỉ sẵn sàng sau khi giải.
  * Khi gọi `\LPSolve{<id>}`: nếu `state = solved` $\to$ **không chạy lại, không lặp đầu ra in tự động** (idempotent). Nếu `state = pending` $\to$ chạy bộ giải tương ứng; nếu lỗi thì giữ nguyên `pending` để có thể chẩn đoán; nếu thành công thì cập nhật sang `solved` và kích hoạt tùy chọn in tự động đã lưu lúc khai báo.

### Task 1.4 — Danh mục Chẩn đoán Lỗi Chuẩn (`src/lpcompute-msg.code.tex`)

Thiết lập đầy đủ các mã lỗi `\msg_new:nnn { lpcompute } { <msg-id> }` (báo rõ tên lệnh, ID, số hàng/khóa lỗi):
`duplicate-id`, `invalid-id`, `missing-id`, `dual-target-conflict`, `unknown-id`, `unsolved-object`, `unknown-key`, `missing-required-key`, `conflicting-keys`, `division-by-zero`, `nonlinear-expression`, `matrix-dim-mismatch`, `matrix-not-square`, `matrix-singular`, `cramer-not-applicable`, `casio-unsupported-size`, `chem-ambiguous-balance`, `tikz-invalid-context`, `tikz-conflicting-window`, `invalid-property`, `short-answer-overflow`.

---

<a id="phan-3"></a>
## Phần 3: Phase 2 — Năm Bộ Giải Đại số & Hình học Chính xác (`L4`)

### Task 2.1 — Solver 1: `GaussJordan` (`src/lpcompute-solver-gauss.code.tex`)

* **Hàm lõi:** `\__lpcompute_solve_gauss:nN {<stage_prop>} \l_out_prop`
* **Thuật toán RREF trên `Rat`:**
  1. Dựng ma trận bổ sung $[A \mid b]$ kích thước $m \times (n + 1)$ trên `Rat`.
  2. Duyệt từng cột trụ $c = 1 \dots n$: tìm hàng đầu tiên $r \ge \text{row}$ có $A_{rc} \neq 0$; nếu $r > \text{row}$, hoán đổi hàng và ghi bản ghi vết `{swap}{row}{r}{}`.
  3. Nếu phần tử trụ $p = A_{\text{row}, c} \neq 1$: chia toàn bộ hàng `row` cho $p$ và ghi vết `{scale}{row}{1/p}{}`.
  4. Khử mọi hàng $i \neq \text{row}$ có $f = A_{ic} \neq 0$: gán $R_i \leftarrow R_i - f R_{\text{row}}$ và ghi vết `{add}{i}{row}{-f}`.
  5. Tính $\operatorname{rank}(A)$ và $\operatorname{rank}([A \mid b])$:
     * $\operatorname{rank}(A) < \operatorname{rank}([A \mid b]) \implies$ `status = none`.
     * $\operatorname{rank}(A) = \operatorname{rank}([A \mid b]) = n \implies$ `status = unique`, gán nghiệm vào `id.<var>` theo thứ tự `vars`.
     * $\operatorname{rank}(A) = \operatorname{rank}([A \mid b]) < n \implies$ `status = infinite`, lưu biểu diễn tham số theo biến tự do.
* **Chế độ `method = cramer | inverse`:** Kiểm tra $m = n$ và $\det(A) \neq 0$; nếu vi phạm phát lỗi `cramer-not-applicable`. Khi `show-steps=true`, yêu cầu `method=gauss` và không có `param`.

### Task 2.2 — Solver 2: `ParametricLinear` (`src/lpcompute-solver-param.code.tex`)

* **Hàm lõi:** `\__lpcompute_solve_param_twod:nN {<stage_prop>} \l_out_prop`
* **Thuật toán chính xác cho hệ $2 \times 2$ affine theo tham số $m$:**
  1. Mỗi hệ số là đa thức bậc $\le 1$: $a_{ij}(m) = p_{ij} m + q_{ij}$.
  2. Tính chính xác 3 đa thức bậc $\le 2$:
     $$D(m) = a_{11}a_{22} - a_{12}a_{21}, \quad D_x(m) = b_1 a_{22} - b_2 a_{12}, \quad D_y(m) = a_{11} b_2 - a_{21} b_1$$
     Lưu dạng chuỗi LaTeX rút gọn vào `det_D`, `det_Dx`, `det_Dy`.
  3. **Nhánh 1 — $D(m) \not\equiv 0$:**
     * Giải chính xác phương trình $D(m) = 0$:
       * Bậc 0 (hằng số $\neq 0$): nghiệm duy nhất với mọi $m \in \mathbb{R}$.
       * Bậc 1: nghiệm $m_0 \in \mathbb{Q}$.
       * Bậc 2: tính $\Delta = \beta^2 - 4\alpha\gamma$ trên `Rat`: nếu $\Delta < 0$ (vô nghiệm thực $\implies$ nghiệm duy nhất mọi $m$); nếu $\Delta = 0$ (nghiệm kép hữu tỉ); nếu $\Delta > 0$ (tách thừa số chính phương để lấy nghiệm hữu tỉ hoặc nghiệm đại số `QuadRad` $a \pm b\sqrt{d}$).
     * Với từng giá trị kỳ dị $m_0$ (sắp tăng dần): thế $m = m_0$ chính xác (trên `Rat` hoặc `QuadRad`) vào hệ gốc $[A(m_0) \mid b(m_0)]$, tính chính xác hạng của $A(m_0)$ và $[A(m_0) \mid b(m_0)]$ để phân loại chuẩn xác **vô nghiệm** hay **vô số nghiệm** (kể cả khi $D_x(m_0) = D_y(m_0) = 0$ nhưng hệ vẫn vô nghiệm do cột vế phải khác $0$ khi $A(m_0) = 0$!).
     * Lưu phân thức nghiệm tổng quát rút gọn $\left(\frac{D_x(m)}{D(m)}; \frac{D_y(m)}{D(m)}\right)$ cho miền $D(m) \neq 0$ (tự động khử nhân tử chung $(m - m_0)$ nếu $D_x(m_0)=D(m_0)=0$!).
  4. **Nhánh 2 — $D(m) \equiv 0$ đồng nhất:**
     * Nếu cả $D_x(m) \equiv 0$ và $D_y(m) \equiv 0$: tìm các giá trị kỳ dị làm toàn bộ 4 hệ số của $A(m)$ triệt tiêu đồng thời (nếu có) để xét $0x + 0y = b_i(m)$; tách miền tương ứng.
     * Nếu $D_x(m) \not\equiv 0$ hoặc $D_y(m) \not\equiv 0$: giải các nghiệm chung $m_0$ của $D_x(m) = 0$ và $D_y(m) = 0$, thế ngược kiểm tra hạng tại từng $m_0$; trên phần còn lại kết luận vô nghiệm.

### Task 2.3 — Solver 3: `HalfPlane2D` (`src/lpcompute-solver-region.code.tex`)

* **Hàm lõi:** `\__lpcompute_solve_halfplane_twod:nN {<stage_prop>} \l_out_prop`
* **Thuật toán 5 bước chính xác trên `Rat` (không lẫn đỉnh khung nhìn vào đỉnh thật!):**
  1. **Chuẩn hóa từng bất phương trình:** Đưa về $a_i x + b_i y \le c_i$ kèm cờ `strict_i` (`true` nếu là `<`, `false` nếu là `<=`). Nếu $a_i = b_i = 0$: kiểm tra hằng thức $0 \le c_i$ (hoặc $0 < c_i$); nếu sai $\implies$ miền rỗng ngay lập tức (`is_empty = true`, `is_bounded = true`, `vertex_count = 0`, `area = 0`, `lattice_count = 0`).
  2. **Kiểm tra khả thi chính xác khi có dấu ngặt (`Strict Feasibility`):**
     * Giải hệ đóng trước để tìm bao đóng $\overline{R}$. Nếu $\overline{R} = \varnothing \implies R = \varnothing$.
     * Nếu có ít nhất 1 bất phương trình ngặt, chạy bước kiểm tra tồn tại điểm thỏa đồng thời toàn bộ dấu ngặt bằng **Khử Fourier–Motzkin 2D có gắn cờ biên mở** (hoặc kiểm tra điểm trong của đa giác/đoạn thẳng bao đóng $\overline{R}$: trung điểm của cặp đỉnh, trọng tâm các đỉnh thật, hoặc tia lùi $(x_0, y_0) + t\vec{d}$ với $t > 0$ đủ lớn). Nếu mọi điểm của $\overline{R}$ đều vi phạm ít nhất 1 dấu ngặt (ví dụ $x \le 2$ và $x > 2$, hoặc $x+y \le 2, x+y \ge 2, x+y < 2$) $\implies$ `is_empty = true`.
  3. **Tìm tập đỉnh thật hữu hạn của bao đóng $\overline{R}$:**
     * Duyệt mọi cặp đường bờ không song song $(i, j)$ ($1 \le i < j \le m$), giải giao điểm chính xác $(x^*, y^*) \in \mathbb{Q}^2$.
     * Giữ lại $(x^*, y^*)$ nếu nó thỏa mãn toàn bộ $m$ bất phương trình dạng **đóng** $a_k x^* + b_k y^* \le c_k$.
     * Khử các đỉnh trùng nhau chính xác trên `Rat`.
     * Với mỗi đỉnh thật $V$, gắn cờ `included = true` nếu $V$ thỏa mãn mọi bất phương trình **gốc** (kể cả dấu ngặt `<`), ngược lại `included = false` (đỉnh mở).
  4. **Phân tích Nón hướng lùi (Recession Cone) & Tính bị chặn (`is_bounded`):**
     * Xét hệ thuần nhất $a_i d_x + b_i d_y \le 0$. Miền $\overline{R}$ bị chặn khi và chỉ khi nón nghiệm của hệ thuần nhất chỉ chứa $\{(0, 0)\}$ (kiểm tra bằng giao các cung góc nửa mặt phẳng trên đường tròn hướng bằng tích có hướng chính xác trên `Rat`, không dùng `atan2`!).
     * Lưu tối đa 2 tia cực biên $\vec{r}_1, \vec{r}_2$ của nón hướng lùi để dùng cho `Simplex2D` và lọc cạnh không bị chặn ở TikZ.
  5. **Sắp xếp đỉnh, Gán nhãn & Tính diện tích:**
     * Nếu có $\ge 3$ đỉnh thật không thẳng hàng: sắp theo chiều ngược kim đồng hồ (CCW) quanh trọng tâm (dùng tích có hướng trên `Rat`), xoay vòng sao cho nếu $O(0;0)$ là đỉnh thì đứng đầu tiên (`vertex.1`), ngược lại đặt đỉnh nhỏ nhất theo thứ tự từ điển $(x, y)$ ở vị trí 1.
     * Nếu tập đỉnh suy biến (1 điểm hoặc 2 điểm của đoạn thẳng): sắp tăng dần theo $(x, y)$.
     * Gán nhãn `vertex-labels=auto`: gán `O` nếu là gốc tọa độ, còn lại lần lượt `A, B, C, ...`.
     * Nếu `is_bounded = true`: tính diện tích chính xác bằng công thức Shoelace $S = \frac{1}{2}\left|\sum (x_i y_{i+1} - x_{i+1} y_i)\right|$ trên `Rat`.

### Task 2.4 — Solver 4: `Simplex2D` (`src/lpcompute-solver-simplex.code.tex`)

* **Hàm lõi:** `\__lpcompute_solve_simplex_twod:nN {<stage_prop>} \l_out_prop`
* **Thuật toán xử lý toàn diện 4 trạng thái (`attained`, `unattained`, `unbounded`, `infeasible`):**
  1. Kiểm tra `vars` của hàm mục tiêu khớp thứ tự `vars` của `region`. Nếu `region.is_empty = true` $\implies$ trả `infeasible` cho cả phía yêu cầu.
  2. **Nhánh Tối ưu Thực (`domain = real`), xét phía `max` (phía `min` đổi dấu $F \mapsto -F$):**
     * **Kiểm tra không bị chặn:** Với mọi tia cực biên $\vec{r} = (r_x, r_y)$ của nón hướng lùi (nếu có): nếu $a r_x + b r_y > 0$ $\implies$ `max_status = unbounded` (không tồn tại `max`, `sup`).
     * **Tính cận trên `sup` trên bao đóng $\overline{R}$:**
       * Nếu có đỉnh thật: tính $F(V_k)$ tại tất cả các đỉnh thật, lấy $M^* = \max_k F(V_k)$. Lưu sẵn mọi `val_at.<V_k>`.
       * Nếu miền không có đỉnh thật (ví dụ nửa mặt phẳng $a_1 x + b_1 y \le c_1$ hoặc dải song song $c_1 \le a_1 x + b_1 y \le c_2$, và $\vec{c} = (a, b)$ cùng phương pháp tuyến bờ): khử biến bằng hệ mở rộng $F = ax + by + c$ để chiếu lên trục $F$ tìm chính xác cận $M^*$.
       * Ghi `sup = M^*`.
     * **Phân biệt `attained` vs `unattained`:**
       * Xây dựng mặt tối ưu $\mathcal{F}^* = \overline{R} \cap \{ (x, y) \mid ax + by + c = M^* \}$ (có thể là 1 điểm, 1 đoạn thẳng, 1 tia, hoặc cả đường thẳng).
       * Cắt $\mathcal{F}^*$ với hệ bất phương trình **gốc** (có giữ nguyên các dấu ngặt `<`):
         * Nếu $\mathcal{F}^* \cap R = \varnothing$ $\implies$ `max_status = unattained` (chỉ công bố `sup`, không công bố `max` và `max_point`).
         * Nếu $\mathcal{F}^* \cap R \neq \varnothing$ $\implies$ `max_status = attained`, công bố `max = M^*`:
           * Nếu tồn tại đỉnh thật $V_k$ có `included = true` và $F(V_k) = M^*$: chọn đỉnh **đầu tiên** theo thứ tự của miền làm đại diện (`max_point`, `max_vertex_name`).
           * Nếu mọi đỉnh của mặt tối ưu đều mở nhưng phần trong đoạn/tia thuộc $R$ (ví dụ đoạn nối 2 đỉnh mở trên cạnh biên đóng): chọn điểm trung điểm hữu tỉ thuộc $R$ (hoặc 1 điểm nguyên/hữu tỉ tường minh trên tia) làm `max_point` và bỏ trống `max_vertex_name`.
  3. **Nhánh Tối ưu Nguyên (`domain = integer`):**
     * Yêu cầu `region.is_bounded = true` (nếu không bị chặn báo lỗi rõ ràng).
     * Xác định hộp nguyên bao đóng $[\lceil x_{\min} \rceil, \lfloor x_{\max} \rfloor] \times [\lceil y_{\min} \rceil, \lfloor y_{\max} \rfloor]$.
     * Duyệt từng hàng nguyên $y$, giải khoảng hoành độ khả thi $[L_x(y), R_x(y)]$ trực tiếp từ hệ bất phương trình trên `Rat` (nhanh hơn duyệt toàn hộp $O(W \cdot H)$), kiểm tra chính xác dấu ngặt.
     * Nếu không tìm thấy điểm nguyên nào $\implies$ `max_status = infeasible` / `min_status = infeasible`. Ngược lại ghi `attained`, `max`/`min`, tọa độ điểm nguyên tối ưu (chọn nhỏ nhất theo thứ tự $(x, y)$ nếu hòa).

### Task 2.5 — Solver 5: `MatrixAlgebra` (`src/lpcompute-solver-matrix.code.tex`)

* **Hàm lõi:** `\__lpcompute_solve_matrix_op:nN {<stage_prop>} \l_out_prop`
* Cài đặt đầy đủ 10 phép toán trên `Rat`:
  * `add`, `sub`: kiểm tra `rows(a)=rows(b)` và `cols(a)=cols(b)`.
  * `mul`: kiểm tra `cols(a)=rows(b)`, tính $C_{ij} = \sum_{k} A_{ik} B_{kj}$.
  * `smul`: nhân từng ô với `scalar` (`Rat`).
  * `power`: kiểm tra `a` vuông, `power >= 0`; nếu `power = 0` trả ma trận đơn vị $I_n$; nếu `power > 0` dùng thuật toán bình phương liên tiếp $O(n^3 \log p)$.
  * `transpose`: hoán đổi $(i, j) \leftrightarrow (j, i)$.
  * `det`, `rank`, `trace`: công bố bản ghi kiểu `matrix_scalar` có thuộc tính `id.value` (ngoài ra mọi bản ghi `matrix` thông thường cũng tính sẵn `id.rank`, và nếu vuông thì tính sẵn `id.det`, `id.trace`).
  * `inv`: kiểm tra `a` vuông; chạy Gauss–Jordan trên $[A \mid I_n]$; nếu $\operatorname{rank}(A) < n$ phát lỗi `matrix-singular` và không công bố bản ghi.

---

<a id="phan-4"></a>
## Phần 4: Phase 3 — Hệ thống Truy xuất Dot-Notation & Trình bày Tự luận SGK (`L3`, `L5`)

### Task 3.1 — Bộ Ba Truy xuất (`\LPVal`, `\LPPrint`, `\LPGet`)

* **`\LPVal` (Strictly Expandable):**
  * Khai báo bằng `\NewExpandableDocumentCommand \LPVal { m }` (và nhánh Pure Key-Value `\LPVal[id=...]` dùng bộ đọc mở rộng thuần túy không dùng `\keys_set:nn`).
  * Truy xuất trực tiếp `\prop_item:cn { g__lpcompute_obj_<id>_prop } { <prop> }`.
  * Nếu đường dẫn không tồn tại hoặc chưa giải: mở rộng thành **chuỗi rỗng** (không phát lỗi, không gán biến, an toàn tuyệt đối trong `\edef`).
* **`\LPPrint`:**
  * Hỗ trợ cả `\LPPrint[fmt]{id.prop}` và `\LPPrint[fmt=..., id=id.prop]`.
  * Kiểm tra tồn tại đối tượng, kiểm tra trạng thái `solved` (cho thuộc tính kết quả), kiểm tra đường dẫn hợp lệ; nếu sai phát lỗi `invalid-property` / `unsolved-object`.
  * Định dạng theo kiểu lưu trong metadata: kiểu `rat` áp dụng `frac` ($\frac{p}{q}$), `dec` (dấu phẩy `,`, tối đa 6 chữ số) hoặc `mixed` (hỗn số); kiểu `point` in $(x; y)$; kiểu `tex` in nguyên biểu thức LaTeX; kiểu `bool`/`status` in chuẩn.
* **`\LPGet`:**
  * Kiểm tra đích `into=\macro` là một control sequence hợp lệ. Nếu đường dẫn lỗi $\to$ báo lỗi và **giữ nguyên** giá trị cũ của `\macro`. Nếu hợp lệ $\to$ gán cục bộ `\tl_set:Nx` trong phạm vi nhóm TeX hiện hành.

### Task 3.2 — Tám Lệnh Trình bày Tự luận & Ứng dụng (`src/lpcompute-pedagogy.code.tex`)

1. **`\LPExplainRegionSteps`:**
   * Sinh 3 bước chuẩn SGK: (1) Vẽ các đường thẳng bờ $d_i: a_i x + b_i y = c_i$ (nêu rõ nét liền/nét đứt); (2) Chọn điểm thử `point` (mặc định thử $O(0;0)$ trước; nếu điểm thử nằm trên đường bờ $d_i$, tự động chọn điểm thay thế nguyên gần nhất $(1;0), (0;1), (1;1), \dots$ không nằm trên $d_i$ và **ghi rõ lời giải thích việc đổi điểm thử** cho bờ đó!); (3) Kết luận miền nghiệm (đa giác, miền không bị chặn, hoặc miền rỗng).
   * Hỗ trợ 2 phong cách: `textbook` (3 gạch đầu dòng/bước đầy đủ) và `compact` (1 đoạn văn cô đọng).
2. **`\LPPrintVertexTable`:**
   * Nhận ID từ `\LPOptimize`. Dựng bảng 3 cột (Đỉnh | Tọa độ | Giá trị $F(x; y)$) ở `style=standard` hoặc dạng ngang ở `style=compact`.
   * Tô đậm (`highlight = both | max | min | none`) các đỉnh đạt cực trị; nếu có đỉnh mở (`included=false`), gắn chú thích giá trị tại đỉnh là giá trị giới hạn; nếu là tối ưu nguyên (`domain=integer`), thêm dòng chú thích bảng đỉnh chỉ dùng để đối chiếu.
3. **`\LPPrintVertexList`:**
   * In danh sách đỉnh hữu hạn theo thứ tự chuẩn của miền (`sep=semicolon` $\to O(0;0), A(4;0)$ hoặc `sep=comma`); gắn ký hiệu phân biệt (ví dụ dấu ngoặc vuông/chú thích mở) cho đỉnh có `included=false`.
4. **`\LPPrintGaussSteps`:**
   * Yêu cầu hệ đã giải bằng `method=gauss`. Duyệt danh sách vết hàng đã lưu ở Task 2.1:
     * `style=augmented`: chuỗi ma trận bổ sung `\left(\begin{array}{ccc|c} ... \end{array}\right)` nối bằng mũi tên $\xrightarrow{h_2 \leftarrow h_2 - 2h_1}$ (khi `annotate=true`).
     * `style=system`: chuỗi hệ phương trình trong `\left\{\begin{aligned} ... \end{aligned}\right.`.
5. **`\LPPrintParamDiscussion`:**
   * Yêu cầu hệ đã giải bằng `param=m`. Nếu `show-determinants=true`, in trước khối công thức $D, D_x, D_y$.
   * `style=textbook`: trình bày từng trường hợp thành các gạch đầu dòng rõ ràng ($D \neq 0$, rồi từng giá trị kỳ dị $m = m_0$).
   * `style=cases`: trình bày dạng bảng tổng hợp 3 cột (Điều kiện của $m$ | Trạng thái | Tập nghiệm).
6. **`\LPPrintMatrix`:**
   * Nhận `type = pmatrix | bmatrix | vmatrix | Vmatrix`. Tự kiểm tra `\mode_if_math:TF` để tự vào chế độ toán `$...$` nếu gọi ngoài công thức.
7. **`\LPCasioSystemKeys`:**
   * Kiểm tra hệ vuông số hữu tỉ có số ẩn $n \in \{2, 3, 4\}$ (được hỗ trợ trên cả `fx-580VN X` và `fx-880BTG`; ngoài miền báo lỗi `casio-unsupported-size`).
   * Sinh chuỗi phím chính xác theo mẫu máy:
     * `model=580`: `MENU` $\to$ `9` $\to$ `1` $\to$ `<n>` $\to$ nhập từng hàng hệ số + `=`.
     * `model=880`: `HOME` $\to$ `Equation` $\to$ `Simul Equation` $\to$ `<n> Unknowns` $\to$ nhập từng hàng hệ số + `EXE`.
   * Hỗ trợ `display=boxed` (hộp phím nổi bật) và `display=inline`.
8. **`\LPBalanceChemEq`:**
   * **Parser công thức hóa học:** Tách vế trái/phải qua `->`, tách chất qua `+`, phân tích ký hiệu nguyên tố `[A-Z][a-z]?`, chỉ số nguyên và nhóm ngoặc `(SO4)3` thành bảng đếm nguyên tử.
   * **Giải hệ bảo toàn nguyên tố:** Dựng ma trận bảo toàn nguyên tố thuần nhất $M \vec{x} = \vec{0}$ trên `Rat`, chạy RREF (`GaussJordan`).
   * Kiểm tra số chiều không gian nghiệm (nullity) bằng đúng $1$ và mọi thành phần cùng dấu (khác $0$); nếu không duy nhất tỉ lệ nguyên dương $\to$ báo lỗi `chem-ambiguous-balance`.
   * Nhân bội chung nhỏ nhất của mẫu số và chia GCD để thu bộ hệ số nguyên dương tối giản. Nếu có `into=<id>`, lưu hệ bảo toàn vào kho trạng thái; xuất `style=equation` ($4\mathrm{Fe}+3\mathrm{O}_2 \to 2\mathrm{Fe}_2\mathrm{O}_3$) hoặc `style=system` (kèm hệ phương trình cân bằng).

---

<a id="phan-5"></a>
## Phần 5: Phase 4 — Động cơ Đồ họa TikZ, Ngữ cảnh Thông minh & Style 3 Tầng (`L6`)

### Task 4.1 — Smart Context Hook & Hệ Tọa độ Dùng Chung (`src/lpcompute-tikz.code.tex`)

* **Nhận diện ngữ cảnh `tikzpicture`:**
  * Đăng ký hook chuẩn LaTeX mới:
    ```latex
    \AddToHook{env/tikzpicture/begin}{\int_gincr:N \g__lpcompute_tikz_depth_int \__lpcompute_tikz_reset_pic_state:}
    \AddToHook{env/tikzpicture/end}{\int_gdecr:N \g__lpcompute_tikz_depth_int}
    ```
  * Khi `\g__lpcompute_tikz_depth_int = 0` (ngoài hình): lệnh vẽ tự mở khối căn lề (`align=left|center|right`), mở `\begin{tikzpicture}`, vẽ toàn bộ lớp, đóng `\end{tikzpicture}`, in `caption` (không đánh số) nếu có.
  * Khi `\g__lpcompute_tikz_depth_int > 0` (trong hình có sẵn):
    * Nếu có `caption=` hoặc `align=` $\to$ báo lỗi `tikz-invalid-context`.
    * **Lớp đầu tiên trong hình:** thiết lập ánh xạ tọa độ chung `(x_scale, y_scale, x_off, y_off)` cho hình hiện tại (nếu người dùng bỏ `width`/`height`, giữ đơn vị mặc định `1cm` của TikZ; nếu truyền `width`/`height`, tính tỉ lệ co giãn và áp dụng `\pgftransform...` hoặc phép biến đổi hệ tọa độ nhất quán cho toàn bộ các lớp sau và `\coordinate`).
    * **Các lớp tiếp theo:** tự động kế thừa `window` và phép biến đổi tọa độ từ lớp đầu (nếu truyền `window=` xung đột $\to$ báo lỗi `tikz-conflicting-window`), mặc định không vẽ lại trục/lưới trừ khi bật tường minh `axes=true`/`grid=true`.
* **Xuất tọa độ & Thoát biến `count-into` khỏi nhóm TikZ:**
  * `\LPTikzExportCoords` và `export-coords=true` tạo `\coordinate (<prefix><name>)` tại đúng vị trí sau phép biến đổi tọa độ để `\draw (O)--(B);` khớp $100\%$.
  * Với `count-into=\Count` trong `\LPTikzDrawLattice`: khi đứng độc lập (trong `center`/`tikzpicture`), dùng cơ chế lưu giá trị vào biến toàn cục tạm `\g__lpcompute_tmp_count_tl` rồi sau khi đóng khối nhóm TikZ mới gán cục bộ `\tl_set_eq:NN \Count \g__lpcompute_tmp_count_tl` tại đúng nhóm gọi lệnh!

### Task 4.2 — Động cơ Style 3 Tầng, 4 Presets & 4 Chế độ Gạch bỏ

* **Thứ tự phân giải Preset & Khóa:**
  1. Xác định Preset nền theo thứ tự: `call[preset]` $\to$ `named_style[preset]` $\to$ `LPTikzSet[preset]` $\to$ `sgk-vietnam`.
  2. Áp dụng từng khóa theo thứ tự: `Preset defaults` $\to$ `LPTikzSet overrides` $\to$ `named_style overrides` $\to$ `call overrides`.
  3. Tại mỗi lớp đường thẳng thứ $i$: `line-<i>-style` ưu tiên cao hơn `strict-line-style` (nếu bờ ngặt) và `line-style` (nếu bờ thường). Một giá trị style thay thế trọn danh sách tùy chọn của khóa đó.
* **Thông số chuẩn 4 Presets:**
  * `sgk-vietnam`: `exclude-mode=full-hatch`, góc gạch luân phiên $45^\circ, 135^\circ, 15^\circ, 105^\circ$, đường bờ đen `thick`, nhãn có `fill=white, fill opacity=0.85`.
  * `exam-bw`: đen trắng 100%, mặc định `exclude-mode=complement` (gạch phần bù một lớp bằng `even odd rule` không bị chồng chéo đen kịt khi photocopy), nét đứt rõ cho biên ngặt.
  * `modern-color`: `exclude-mode=band` (`band-width=3.5mm`), tô vùng khả thi mờ hài hòa (`blue!12`), đường bờ màu tương phản.
  * `beamer-slide`: nét `very thick`, chữ `\normalsize\bfseries`, chấm điểm lớn hơn $1{,}4\times$.

### Task 4.3 — Cài đặt 6 Thuật toán Hình học Tính toán Tự động

1. **Thuật toán 1 — Tự tìm Khung nhìn (`window=auto`):**
   * Thu thập tập điểm đặc trưng: toàn bộ đỉnh thật của bao đóng $\overline{R}$, giao điểm hữu hạn của các đường bờ với hai trục $Ox, Oy$, điểm thử/điểm cố định (nếu có).
   * Tính $[x_{\min}, x_{\max}] \times [y_{\min}, y_{\max}]$; nếu suy biến (0 điểm, 1 điểm, hoặc ngang/dọc bằng 0) mở rộng hộp dự phòng quanh điểm đó (hoặc $[-4, 4]^2$).
   * Nới đều 2 phía theo `window-padding` (mặc định `25%`).
2. **Thuật toán 2 — Co giãn Vật lý & Nice Numbers Ticks:**
   * Từ `width`/`height` và `aspect-ratio` (`equal` giữ $s_x = s_y = \min(W/\Delta x, H/\Delta y)$; `auto` cho $s_x, s_y$ độc lập), tính hệ số quy đổi trên `l3fp` trước khi phát bất kỳ tọa độ nào cho TikZ $\implies$ triệt tiêu $100\%$ `! Dimension too large` ngay cả với tọa độ $(5000; 8000)$.
   * Chọn bước vạch đẹp $\Delta \in \{1, 2, 5\} \times 10^k$ sao cho có khoảng $4\text{--}8$ vạch mỗi trục.
3. **Thuật toán 3 — Đặt Nhãn Đỉnh Theo Phân giác Ngoài:**
   * Tính trọng tâm $G = \frac{1}{k}\sum V_i$ của các đỉnh thật; vector đẩy nhãn tại $V_i$ là đơn vị hóa của $\overrightarrow{GV_i}$.
   * Nếu $\overrightarrow{GV_i} = \vec{0}$ (miền 1 điểm) hoặc va chạm đường bờ/nhãn lân cận: duyệt danh sách 8 hướng dự phòng cố định (`above right`, `above left`, `below right`, `below left`, `above`, `below`, `right`, `left`) chọn hướng có khoảng cách tối tiểu tới các đường bờ lớn nhất.
4. **Thuật toán 4 — Cắt Đa giác & Lọc Cạnh Không bị chặn:**
   * Chạy **Sutherland–Hodgman Polygon Clipping** cắt hộp nhìn `window` theo từng nửa mặt phẳng đóng $a_i x + b_i y \le c_i$, gắn nhãn từng cạnh kết quả là `true_boundary` (kèm cờ `strict_i`) hoặc `viewport_clip`.
   * Khi tô màu nền (`region-style`): đóng kín toàn bộ đa giác đã cắt (gồm cả cạnh `viewport_clip`).
   * Khi vẽ viền miền: **chỉ vẽ** các cạnh `true_boundary` (nét liền nếu đóng, nét đứt `strict-line-style` nếu ngặt); đỉnh mở vẽ chấm vòng rỗng (`fill=white, draw=...`).
5. **Thuật toán 5 — Chế độ Đọc Đồ thị Ngược (`exam-blind-mode`):**
   * Khi `line-labels=none` kết hợp `show-intercepts=true`: tìm mọi giao điểm đơn lẻ của từng đường bờ với trục $Ox$ và $Oy$ nằm trong `window`, gộp điểm trùng, chấm mốc và ghi giá trị hữu tỉ chính xác lên trục.
6. **Thuật toán 6 — Dóng Tọa độ Hữu tỉ & So le Nhãn (`stagger-ticks=true`):**
   * Đọc trực tiếp tọa độ `Rat` từ đỉnh/giao điểm, vẽ nét đứt `proj-style` xuống hai trục, in phân số tối giản $\frac{p}{q}$ từ `Rat`; nếu hai nhãn trên cùng một trục cách nhau vật lý $< 5\text{mm}$, tự động đẩy nhãn thứ hai xuống tầng lệch `3.2mm` để không đè chữ.

### Task 4.4 — Đặc tả Triển khai 10 Lệnh TikZ

Triển khai tuần tự:
1. `\LPTikzSet` (phạm vi nhóm TeX cục bộ) & `\LPTikzDefineStyle` (đăng ký mẫu đặt tên toàn tài liệu).
2. `\LPTikzDrawRegion` (tích hợp đủ 6 thuật toán trên + 4 `exclude-mode` + `skip-axes-hatch`).
3. `\LPTikzDrawSystem` (vẽ 2 đường thẳng từ `\LPSystem` 2 ẩn, chấm `intersection-label` và dóng nếu `status=unique`; nếu song song/trùng đường thì không chấm giao điểm duy nhất).
4. `\LPTikzDrawParamLine` (tìm điểm cố định `I` bằng cách giải giao của 2 thành phần hệ số theo $m$ và hằng số; vẽ từng giá trị trong `values`, bỏ qua mẫu suy biến $0x+0y=c$ kèm 1 cảnh báo).
5. `\LPTikzDrawStep` (giữ khung nhìn cố định qua tất cả các bước; hỗ trợ `step=k`, `step=1..k` và `step=beamer` phát `\only<1>{...}...\only<m>{...}` — kiểm tra `\@ifclassloaded{beamer}`).
6. `\LPTikzDrawObjective` (vẽ mũi tên pháp tuyến $(a;b)$ khi khác $\vec{0}$, vẽ các mức `levels={0, max, min, all-vertices, <số>}`, nhấn đỉnh hoặc đoạn cạnh tối ưu nếu vô số điểm tối ưu trên biên; từ chối tạo đường mức cho hàm hằng $a=b=0$).
7. `\LPTikzDrawLattice` (với miền bị chặn đếm toàn miền; với miền không bị chặn bắt buộc có `window` tường minh và chỉ đếm trong khung; lọc `feasible`/`interior`/`boundary` loại biên ngặt; hỗ trợ `optimize-obj` và `count-into`).
8. `\LPTikzTestPoint` (tách `Name(x,y)` theo độ sâu ngoặc, thay tọa độ chính xác trên `Rat` vào hệ, gắn `\checkmark` với `pass-style` hoặc `\times` với `fail-style`).
9. `\LPTikzExportCoords` (yêu cầu đang mở `tikzpicture`, phát `\coordinate (<prefix><name>)`).

---

<a id="phan-6"></a>
## Phần 6: Phase 5 *(Mở rộng)* — Phân hệ Khảo thí THPT 2025+ (Phụ lục A)

> Tách cô lập trong `src/lpcompute-exam.code.tex` (có thể bật độc lập mà không ảnh hưởng lõi 27 lệnh v3.0).

* **Task 5.1 — `\LPBuildTrueFalse`:**
  * Xác thực điều kiện: `region` là đa giác đóng, bị chặn, `area > 0`; `opt` cùng miền với `region` và có ít nhất 1 cực trị `attained`.
  * Sinh 4 mệnh đề chuẩn hóa kiểm chứng $100\%$ bằng `Rat`: (1) số đỉnh/biên; (2) kiểm tra 1 điểm thuộc/không thuộc miền; (3) tọa độ đỉnh hoặc diện tích đa giác; (4) cực trị $F_{\max}/F_{\min}$ hoặc tổng điểm nguyên.
  * Khi `shuffle=true`, xáo trộn 4 ý bằng thuật toán Fisher–Yates dùng bộ sinh LCG tất định khởi tạo từ `seed` (tái lập $100\%$ qua các lần biên dịch).
* **Task 5.2 — `\LPPrintTrueFalseItems`:**
  * Hỗ trợ `layout=1col|2col`, luôn đánh nhãn `a)` đến `d)` theo thứ tự hiển thị; ẩn hoàn toàn đáp án khi `show-answers=false`.
* **Task 5.3 — `\LPFormatShortAnswer`:**
  * Xác thực cực trị `target=max|min` có trạng thái `attained`.
  * Thực hiện làm tròn **nửa ra xa 0** chính xác bằng phép chia số nguyên lớn `BigInt` (tuyệt đối không dùng `l3fp`), cắt số `0` thập phân thừa, chuẩn hóa `-0` thành `0`, ghép ký tự `sep=comma|dot`.
  * Kiểm tra độ dài chuỗi (tính cả `-` và `,`/`.`): nếu $> 4$ ký tự $\to$ phát lỗi `short-answer-overflow` và **giữ nguyên** macro đích `into`.
* **Task 5.4 — `\LPExam`:**
  * Bộ bọc hợp nhất điều phối `type=true-false` và `type=short-answer` (bắt buộc `prompt=` cho `short-answer`; `into=` hoạt động ngay cả khi `show-answers=false` để tác giả lưu đáp án vào bản đề).

---

<a id="phan-7"></a>
## Phần 7: Ma trận Xử lý Biên, Chẩn đoán Lỗi & Bộ Kiểm thử Đa Engine (`qa/`)

### 7.1. Ma trận 18 Tình huống Biên & Suy biến Bắt buộc Kiểm soát

| # | Tình huống biên / suy biến | Tầng xử lý | Hành vi yêu cầu chính xác |
|---:|---|---|---|
| 1 | Phân số lớn vượt $2^{31}-1$ (vd $C$, ma trận $5\times 5$ lũy thừa $A^{10}$) | `L0` | `BigInt` cơ số $10^4$ tính chính xác $100\%$, $0$ lỗi `Arithmetic overflow`. |
| 2 | Mẫu số bằng `0` (`3/0`, nghịch đảo ma trận suy biến) | `L0`/`L4` | Phát `l3msg` lỗi rõ ràng, không ghi sổ đăng ký (`Fail-Before-Commit`). |
| 3 | Truyền đồng thời `{id}` và `[id=...]` | `L1` | Phát lỗi `dual-target-conflict`, hủy lệnh. |
| 4 | Phân biệt `obj=x` (ID hàm) vs `obj={x}` (biểu thức $F=x$) | `L1` | Bộ dò ngoặc phân tách chính xác $100\%$. |
| 5 | Gọi `\LPSolve{id}` nhiều lần liên tiếp | `L3` | Idempotent: không tính lại, không in lặp kết quả tự động. |
| 6 | `\LPVal{he.khong_ton_tai}` bên trong `\edef` | `L3` | Mở rộng sạch thành chuỗi rỗng, không gãy `\edef`. |
| 7 | Hệ $2\times 2$ có $D(m) = m^2 - 2$ (nghiệm vô tỉ $\pm\sqrt{2}$) | `L4` | Đánh giá hạng tại $\pm\sqrt{2}$ chính xác bằng `QuadRad`, không xấp xỉ. |
| 8 | Hệ $2\times 2$ có $D(m) \equiv 0$ đồng nhất | `L4` | Xét nghiệm định thức con & trường hợp $A(m)=0$, phân nhánh đầy đủ. |
| 9 | Hệ BPT có dấu ngặt tạo miền rỗng ($x \le 2, x > 2$) | `L4` | Trả `is_empty=true`, `vertex_count=0`, `area=0`, `lattice_count=0`. |
| 10 | Miền mở có cận hữu hạn không đạt ($0 \le x < 3, 0 \le y \le 1$, max $x$) | `L4` | Trả `max_status=unattained`, `sup=3`, không công bố `max`. |
| 11 | Miền dải song song không có đỉnh thật ($0 \le x+y \le 4$, max $2x+2y$) | `L4` | Chiếu lên trục $F$ trả `max_status=attained`, `max=8`, chọn 1 điểm đại diện. |
| 12 | Miền thực khả thi nhưng không chứa điểm nguyên nào (`domain=integer`) | `L4` | Trả `infeasible` cho tối ưu nguyên (dù tối ưu thực `attained`). |
| 13 | Điểm thử truyền vào `\LPExplainRegionSteps` nằm đúng trên đường bờ | `L5` | Tự chọn điểm thay thế ngoài bờ và thuyết minh tường minh trong lời giải. |
| 14 | Phản ứng hóa học thiếu/thừa chất (nullity $\neq 1$ hoặc hệ số âm) | `L5` | Phát lỗi `chem-ambiguous-balance`, không xuất phương trình sai. |
| 15 | Tọa độ đỉnh lớn $(600; 400)$ khi vẽ TikZ | `L6` | Co giãn vật lý trên `l3fp` trước khi gọi TikZ, $0$ lỗi `! Dimension too large`. |
| 16 | Miền không bị chặn vẽ với `\LPTikzDrawRegion` | `L6` | Không vẽ nét viền đậm trên cạnh cắt khung nhìn (`viewport_clip`). |
| 17 | Đặt `caption=` hoặc `align=` bên trong `tikzpicture` có sẵn | `L6` | Phát lỗi `tikz-invalid-context`. |
| 18 | Chuỗi trả lời ngắn dài $> 4$ ký tự (vd `12,35` hay `-1234`) | `Phụ lục A` | Phát lỗi `short-answer-overflow` và giữ nguyên giá trị macro `into`. |

### 7.2. Ma trận 24 Bộ Kiểm thử Tự động (`tests/` & `qa/qa.py`)

Tất cả chạy tự động trên **3 engine: `pdfLaTeX`, `XeLaTeX`, `LuaLaTeX`**:

* **Nhóm A — Lõi & Parser (`T01`–`T05`):**
  * `T01`: `BigInt` & `Rat` (số 50 chữ số, rút gọn chéo, thập phân $\to$ phân số, mẫu 0).
  * `T02`: `QuadRad` (cộng/trừ/nhân/kiểm tra 0 trên $\mathbb{Q}(\sqrt{d})$).
  * `T03`: Dual-Entry `l3keys` (tương đương Targeted vs Pure, lỗi trùng đích, lỗi trùng ID, phân biệt `obj=x` vs `obj={x}`).
  * `T04`: Parser affine/ma trận/hóa học (`2x`, `2*x`, `(m-1)*x`, dấu phẩy trong ngoặc, báo lỗi phi tuyến).
  * `T05`: Atomic Commit & `solve=false` + `\LPSolve` idempotent (lỗi không làm bẩn sổ đăng ký).
* **Nhóm B — 5 Bộ Giải (`T06`–`T12`):**
  * `T06`: `GaussJordan` (hệ vuông, hệ chữ nhật, vô nghiệm, vô số nghiệm, Cramer, Inverse).
  * `T07`: `ParametricLinear` ($D$ hằng, bậc 1, bậc 2 nghiệm hữu tỉ, nghiệm kép, nghiệm vô tỉ $\sqrt{2}$, $D \equiv 0$).
  * `T08`: `HalfPlane2D` (đa giác đóng, miền rỗng, điểm, đoạn thẳng, dải song song, không bị chặn, dấu ngặt, đỉnh mở `included=false`).
  * `T09`: `Simplex2D` thực (`attained`, `unattained` + `sup`/`inf`, `unbounded`, `infeasible`, cực trị cả cạnh, hàm hằng).
  * `T10`: `Simplex2D` nguyên (đếm đúng điểm nguyên, miền thực khả thi nhưng rỗng nguyên).
  * `T11`: `MatrixAlgebra` (đủ 10 phép `add`, `sub`, `mul`, `smul`, `power` kể cả $A^0=I$, `transpose`, `det`, `inv`, `rank`, `trace`, lỗi suy biến).
  * `T12`: Linter tĩnh `qa/lint_dag.py` xác nhận 100% tuân thủ đồ thị phụ thuộc 7 tầng DAG (lõi `L0`–`L4` không chứa TikZ/text).
* **Nhóm C — Truy xuất & Sư phạm (`T13`–`T16`):**
  * `T13`: `\LPVal` trong `\edef`, `\LPPrint` (`frac`/`dec`/`mixed`), `\LPGet` (cục bộ theo nhóm, không sửa macro khi lỗi).
  * `T14`: `\LPExplainRegionSteps` (điểm thử tự động và điểm thử rơi trên bờ), `\LPPrintVertexTable`, `\LPPrintVertexList`.
  * `T15`: `\LPPrintGaussSteps` (`augmented`/`system`), `\LPPrintParamDiscussion` (`textbook`/`cases`), `\LPPrintMatrix`.
  * `T16`: `\LPCasioSystemKeys` (`580`/`880`, từ chối hệ 5 ẩn) & `\LPBalanceChemEq` (`Fe + O2 -> Fe2O3`, nhóm ngoặc `Al2(SO4)3`, phản ứng bất định).
* **Nhóm D — Đồ họa TikZ & MWE (`T17`–`T21`):**
  * `T17`: Ngữ cảnh TikZ (hình độc lập có `caption`/`align`, chồng lớp trong `tikzpicture` dùng chung hệ tọa độ và `\draw (O)--(B)`).
  * `T18`: Style 3 tầng (4 presets, 4 `exclude-mode`, ghi đè `line-<i>-style`, phạm vi cục bộ `\LPTikzSet`).
  * `T19`: 6 thuật toán hình học (tọa độ lớn `(600; 400)` không tràn TeX, `stagger-ticks`, `exam-blind-mode`, cạnh cắt khung không bị tô viền).
  * `T20`: `\LPTikzDrawStep` (`step=k`, `1..k`, `beamer`), `\LPTikzDrawObjective`, `\LPTikzDrawLattice` (`count-into` thoát nhóm), `\LPTikzTestPoint`, `\LPTikzDrawParamLine`.
  * `T21`: Biên dịch hoàn chỉnh và kiểm chuẩn kết quả 3 MWE của Phần 3 (3.1, 3.2, 3.3).
* **Nhóm E — Phụ lục A Khảo thí (`T22`–`T24`):**
  * `T22`: `\LPBuildTrueFalse` + `\LPPrintTrueFalseItems` (tái lập theo `seed`, bản đề ẩn đáp án, 1 cột & 2 cột).
  * `T23`: `\LPFormatShortAnswer` (làm tròn nửa ra xa 0, `-0` $\to$ `0`, chặn chặt $> 4$ ký tự, giữ nguyên macro đích khi lỗi).
  * `T24`: `\LPExam` nối tiếp MWE 3.1.

---

<a id="phan-8"></a>
## Phần 8: Lộ trình Thực thi Theo Sprint & Tiêu chí Nghiệm thu (Definition of Done)

### 8.1. Lộ trình 6 Sprint Nguyên tử (Atomic Sprints)

| Sprint | Trọng tâm kỹ thuật | Tệp sản phẩm chính | Bộ Test nghiệm thu |
| :--- | :--- | :--- | :--- |
| **Sprint 1** | **Lõi `L0`–`L3`:** `BigInt`, `Rat`, `QuadRad`, `l3msg`, Parser Dual-Entry, Store Atomic Commit, `\LPObjective` | `kernel-*`, `msg`, `parser`, `store` | `T01`–`T05` (100% PASS) |
| **Sprint 2** | **Đại số Tuyến tính (`L4`):** `GaussJordan`, `ParametricLinear`, `MatrixAlgebra`, `\LPSystem`, `\LPMatrix`, `\LPSolve` | `solver-gauss`, `solver-param`, `solver-matrix` | `T06`, `T07`, `T11` |
| **Sprint 3** | **Hình học & QHTT (`L4`):** `HalfPlane2D` (có dấu ngặt + nón lùi), `Simplex2D` (thực + nguyên), `\LPIneqSystem`, `\LPOptimize` | `solver-region`, `solver-simplex` | `T08`, `T09`, `T10` |
| **Sprint 4** | **Truy xuất & Tự luận (`L3`, `L5`):** `\LPVal`, `\LPPrint`, `\LPGet` + 8 lệnh sư phạm/CASIO/Hóa học | `store` (accessors), `pedagogy` | `T12`–`T16` |
| **Sprint 5** | **Đồ họa TikZ (`L6`):** Smart Context Hook, Style 3 tầng, 6 thuật toán hình học, 10 lệnh TikZ & 3 MWE hoàn chỉnh | `tikz`, `examples/mwe-*.tex` | `T17`–`T21` (3 engine) |
| **Sprint 6** *(Tùy chọn)* | **Phụ lục A — Khảo thí THPT 2025+:** `\LPExam`, `\LPBuildTrueFalse`, `\LPPrintTrueFalseItems`, `\LPFormatShortAnswer` | `exam` | `T22`–`T24` (3 engine) |

### 8.2. Bảng Checkpoints Nghiệm thu Cuối cùng (Definition of Done)

* [ ] **CP-01:** `100%` 27 lệnh cốt lõi (và 4 lệnh Phụ lục A nếu triển khai Sprint 6) khớp chính xác từng tên khóa, giá trị mặc định và chữ ký `expl3` với `design_02_20261119_api_fastlinalg_lpcompute_2.md`.
* [ ] **CP-02:** Cả hai dạng gọi Targeted (`\LPCmd{id}[...]`) và Pure (`\LPCmd[id=..., ...]`) hoạt động đồng nhất $100\%$, bắt chính xác lỗi trùng đích.
* [ ] **CP-03:** `qa/lint_dag.py` xác nhận `0` vi phạm phân tầng DAG (không có `l3fp` trong quyết định đại số `L0`–`L4`, không có mã TikZ trong lõi tính toán).
* [ ] **CP-04:** Bộ số học `BigInt`/`Rat`/`QuadRad` vượt qua bài test số 50 chữ số và nghiệm vô tỉ $m = \pm\sqrt{2}$ mà không có bất kỳ lỗi tràn hay sai số làm tròn nào.
* [ ] **CP-05:** Mọi ca biên suy biến của miền nghiệm (rỗng, mở, dải song song, không bị chặn, `unattained` vs `attained`, rỗng điểm nguyên) trả đúng mã trạng thái và thuộc tính theo Bảng Schema 2.2.
* [ ] **CP-06:** `\LPVal` mở rộng hoàn toàn trong `\edef`, trả chuỗi rỗng khi thiếu thuộc tính; `\LPGet` không làm hỏng macro đích khi gặp lỗi.
* [ ] **CP-07:** Toàn bộ 10 lệnh TikZ hoạt động chuẩn xác ở cả 2 ngữ cảnh (độc lập và chồng lớp trong `tikzpicture`), dùng chung hệ tọa độ với `\draw`, không bị `! Dimension too large` với tọa độ lớn.
* [ ] **CP-08:** 3 kịch bản MWE Phần 3 (3.1, 3.2, 3.3) biên dịch $0$ lỗi, $0$ cảnh báo lạ trên cả **3 engine (`pdfLaTeX`, `XeLaTeX`, `LuaLaTeX`)**, và khớp $100\%$ kết quả dự kiến (diện tích $13$, $F_{\max}=200$, $20$ điểm nguyên, $M(1;2)$, $D=m^2-1$, $\det A = -2$).
* [ ] **CP-09:** Bộ test tự động `T01`–`T21` (và `T22`–`T24` ở Sprint 6) đạt **100% PASS** trên CI/runner `qa/qa.py`.
* [ ] **CP-10:** Đồng bộ hoàn chỉnh tài liệu người dùng (`api/`), hướng dẫn thực hành (`manuals/`) và ví dụ (`examples/`) trước khi phát hành `v3.0.0`.