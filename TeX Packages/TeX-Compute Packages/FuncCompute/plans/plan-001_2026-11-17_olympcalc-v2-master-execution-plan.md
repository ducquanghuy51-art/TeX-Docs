# Kế Hoạch Thực Thi Tổng Thể Hệ Thống Backend Giải Tích `olympcalc` v2 (`plan-015`)

- **Mã kế hoạch:** `plan-015`
- **Tên tệp lưu trữ:** `plans/plan-015_2026-11-17_olympcalc-v2-master-execution-plan.md`
- **Tài liệu kiến trúc gốc:** `design/design-002_2026-11-17_architecture-blueprint-v2.md` (`FuncCompute` / `olympcalc` v2)
- **Ngày lập kế hoạch:** 2026-11-17
- **Kiến trúc mục tiêu:** Đồ thị phụ thuộc có hướng (DAG) 7 tầng (`L0` $\rightarrow$ `L6`) + Tầng `Driver` tách biệt ngoài lõi (Strict Separation of Concerns)

---

## 0. QUY TẮC KỶ LUẬT KIẾN TRÚC & HẠ TẦNG DỰ ÁN (PRE-FLIGHT SETUP)

Trước khi bắt đầu Giai đoạn 1, thiết lập cấu trúc thư mục và lưới kiểm thử tự động `l3build`:

- [x] **Thiết lập cấu trúc tệp nguồn theo đúng 7 tầng DAG:**
  - `L0`: `src/olympcalc-kernel.sty` (và `src/olympcalc-kernel.lua` cho nhánh tăng tốc LuaLaTeX)
  - `L1`: `src/olympcalc-parser.sty`, `src/olympcalc-store.sty`
  - `L2`: `src/olympcalc-symbolic.sty`, `src/olympcalc-evaluator.sty`
  - `L3`: `src/olympcalc-solver.sty`, `src/olympcalc-domain.sty`, `src/olympcalc-integrator.sty`
  - `L4`: `src/olympcalc-analysis-variation.sty`, `src/olympcalc-analysis-optimum.sty`, `src/olympcalc-analysis-tangent.sty`, `src/olympcalc-analysis-parametric.sty`, `src/olympcalc-analysis-transform.sty`, `src/olympcalc-analysis-linear.sty`, `src/olympcalc-analysis-measure.sty`, `src/olympcalc-analysis-kinematics.sty`, `src/olympcalc-analysis-series.sty`, `src/olympcalc-analysis-numerics.sty`, `src/olympcalc-analysis-conic.sty`, `src/olympcalc-analysis-paramcond.sty`
  - `L5`: `src/olympcalc-exporter.sty`
  - `L6`: `src/olympcalc-api.sty` và gói nạp tổng `src/olympcalc.sty`
  - `Drivers`: `drivers/olympcalc-tikz-driver.sty`, `drivers/olympcalc-tkztab-driver.sty`, `drivers/olympcalc-projection-driver.sty`, `drivers/olympcalc-json-driver.sty`
- [x] **Cấu hình `build.lua` (`l3build`):**
  - Thiết lập chạy tự động trên cả `pdftex`, `xetex`, và `luatex`.
  - Bắt buộc áp dụng quy tắc cổng kiểm soát (Gatekeeping): Mọi kiểm thử đơn vị của tầng $L_k$ phải đạt 100% (`l3build check`) trước khi khởi tạo bất kỳ tệp nào ở tầng $L_{k+1}$.
  - Thêm script kiểm tra tĩnh (linter) cấm tuyệt đối từ khóa `\draw`, `\node`, `\tkzTab`, màu sắc hoặc đơn vị đo lường hiển thị (`pt`, `mm`, `cm`) xuất hiện trong thư mục `src/`.

---

## 1. GIAI ĐOẠN 1 — NỀN TẢNG: KERNEL, PARSER, OBJECTSTORE, SYMBOLIC, EVALUATOR (`L0` – `L2`)

> **Mục tiêu Giai đoạn 1:** Hoàn thiện nền tảng tính toán lai (Symbolic + Numerical), cấu trúc đa thức chứa tham số `PolyM` ngay từ gốc, bộ lưu trữ có cơ chế lan truyền vô hiệu hóa cache (reverse-dependency invalidation) và bộ định giá điểm/đạo hàm.

### Bước 1.1: Xây dựng `Core.Kernel` (`olympcalc-kernel.sty` — Tầng `L0`)
- [x] **1.1.1. Khởi tạo không gian tên & Bảng dung sai tập trung:**
  - Khai báo các hằng số cấu hình toàn cục trong namespace `\g__olympcalc_tol_*_fp`:
    - `tol_root = 1e-9` (ngưỡng hội tụ nghiệm)
    - `tol_zero = 1e-11` (ngưỡng coi một giá trị bằng 0)
    - `tol_equal = 1e-7` (ngưỡng khử trùng nghiệm/điểm tới hạn)
    - `fdm_step_1 = 1e-3` (bước sai phân bậc 4 cho $f'$)
    - `fdm_step_2 = 1e-2` (bước sai phân bậc 4 cho $f''$)
    - `\c__olympcalc_max_iter_int = 30` (giới hạn vòng lặp Watchdog)
- [x] **1.1.2. Thực thi kiểu dữ liệu Số hữu tỉ chính xác `Rat` (`p/q`):**
  - Biểu diễn chuẩn hóa dưới dạng cặp số nguyên `{p}{q}` với $q > 0$ và $\gcd(|p|, q) = 1$ (nếu $p = 0$ thì lưu `{0}{1}`).
  - Viết các hàm số học có khả năng mở rộng (expandable): `\__olympcalc_rat_add:nn`, `\__olympcalc_rat_sub:nn`, `\__olympcalc_rat_mul:nn`, `\__olympcalc_rat_div:nn`, `\__olympcalc_rat_pow_int:nn`, `\__olympcalc_rat_cmp:nnTF`, `\__olympcalc_rat_sign:n`, `\__olympcalc_rat_to_fp:n`, và `\__olympcalc_rat_to_tex:n` (xuất `\frac{p}{q}` hoặc số nguyên).
- [x] **1.1.3. Thực thi Số học Thực Mở rộng & Cầu nối Engine (`l3fp` / `Lua`):**
  - Định nghĩa các hằng hạng nhất `+infinity`, `-infinity`, `undefined`.
  - Viết bộ bao bọc (wrapper) cho các phép toán số thực `\__olympcalc_fp_eval:n` tự động kiểm tra và truyền qua (pass-through) `undefined` / `±infinity` mà không làm dừng trình biên dịch TeX.
  - Thiết lập khóa cấu hình `backend = l3fp | lua` (tự động dùng Lua khi chạy dưới `luatex` và cờ `lua` được bật cho vòng lặp lớn).
- [x] **1.1.4. Kiểm thử đơn vị `test-kernel.lvt`:**
  - Kiểm chứng rút gọn phân số âm/dương, chia cho 0 trả về `undefined`, lan truyền `undefined` qua chuỗi phép tính phức hợp, và độ khớp giữa nhánh `l3fp` với nhánh `lua` trong phạm vi `1e-12`.

### Bước 1.2: Xây dựng `Core.Parser` (`olympcalc-parser.sty` — Tầng `L1`)
- [x] **1.2.1. Bộ phân tích từ vựng (Tokenizer / Lexer):**
  - Chuyển chuỗi biểu thức đầu vào thành danh sách token mang kèm chỉ số vị trí ký tự (để báo lỗi cú pháp chính xác).
  - Nhận diện: số nguyên/thập phân, toán tử `+ - * / ^`, ngoặc `()`, dấu phẩy, tên hàm (`sqrt`, `root`, `sin`, `cos`, `tan`, `cot`, `exp`, `ln`, `log`, `abs`), biến độc lập (`x`, hoặc theo khóa `var`), biến thứ hai (`y` cho ODE), và danh sách tham số (`params = {m, ...}`).
  - Tự động chèn token nhân ngầm định (`*`) cho các mẫu: `<số><biến/tham số>` (`2x`, `3m`), `<số><hàm/ngoặc>` (`2sin(x)`, `2(x+1)`), `<ngoặc><ngoặc/biến>` (`(m+1)x`).
- [x] **1.2.2. Bộ dựng cây cú pháp trừu tượng (Pratt / Shunting-Yard AST Builder):**
  - Chuẩn hóa các nút AST: ` {num}{Rat} `, ` {param}{tên} `, ` {var}{tên} `, ` {unary}{op}{child} `, ` {bin}{op}{left}{right} `, ` {call}{fn}{args...} `.
  - Kiểm tra tính cân bằng ngoặc, số lượng đối số của từng hàm (`root(n, expr)` và `log(base, expr)` nhận 2 đối số; các hàm còn lại 1 đối số).
- [x] **1.2.3. Bộ Phân loại Hàm tự động (Function Classifier):**
  - Duyệt AST gán nhãn phân loại chính xác vào metadata của AST:
    - `linear`: đa thức bậc $\le 1$ theo biến chính.
    - `polynomial`: chỉ gồm `+ - *` và lũy thừa số mũ nguyên không âm trên biến chính.
    - `rational`: thương của hai nhánh `polynomial` với mẫu có bậc $\ge 1$ theo biến chính.
    - `algebraic`: chứa `sqrt` hoặc lũy thừa hữu tỉ của biến chính.
    - `trig`: chứa `sin`, `cos`, `tan`, `cot` của biến chính.
    - `exp_log`: chứa `exp`, $a^{u(x)}$, `ln`, `log`.
    - `mixed`: tổ hợp của nhiều họ siêu việt hoặc chứa `abs`.
- [x] **1.2.4. Kiểm thử đơn vị `test-parser.lvt`:**
  - Chạy bộ 50 biểu thức đại số, phân thức, căn thức, lượng giác, mũ, lôgarit (kèm tham số `m`) kiểm tra cấu trúc AST và nhãn phân loại.
  - Chạy 15 biểu thức lỗi cú pháp (thiếu ngoặc, toán tử treo, tên hàm lạ) xác nhận thông báo lỗi chỉ đúng vị trí ký tự.

### Bước 1.3: Xây dựng `Core.ObjectStore` (`olympcalc-store.sty` — Tầng `L1`)
- [x] **1.3.1. Kiến trúc Registry & Thuộc tính Đối tượng:**
  - Quản lý danh sách đối tượng toàn cục `\g__olympcalc_registry_seq`; mỗi đối tượng `<name>` được lưu trong một `prop` riêng `\g__olympcalc_obj_<name>_prop`.
  - Các trường cốt lõi trong `prop` của đối tượng `kind = expr`: `kind`, `raw_expr`, `var`, `params_list`, `params_values` (danh sách `m = val`), `params_ fully_assigned_bool`, `domain_spec`, `ast`, `func_class`.
- [x] **1.3.2. Cơ chế Cache Lười & Đồ thị Phụ thuộc Ngược (Reverse-Dependency Graph):**
  - Thiết lập các hàm đọc/ghi cache: `\__olympcalc_store_get_cache:nnN { <name> } { <key> } \l_tmpa_tl` và `\__olympcalc_store_put_cache:nnn { <name> } { <key> } { <val> }`.
  - Duy trì danh sách `dependents` (các đối tượng `transform`, `composite`, `accumulation` phụ thuộc vào `<name>`).
  - Thực thi `\__olympcalc_store_invalidate:n { <name> }`: khi cập nhật `domain` hoặc gọi `\olympcalc_function_set_params:nn`, xóa sạch mọi khóa `cache/*` của `<name>` và gọi đệ quy vô hiệu hóa toàn bộ các đối tượng trong `dependents`.
- [x] **1.3.3. Kiểm thử đơn vị `test-store.lvt`:**
  - Tạo đối tượng `f`, ghi dữ liệu giả lập vào cache, tạo đối tượng phụ thuộc `g` trỏ tới `f`, đổi tham số `m` của `f` và xác nhận cache của cả `f` lẫn `g` đều bị xóa sạch. Kiểm tra lệnh xóa đối tượng `\olympcalc_function_delete:n`.

### Bước 1.4: Xây dựng `Core.Symbolic` (`olympcalc-symbolic.sty` — Tầng `L2`)
- [x] **1.4.1. Bộ Đạo hàm Hình thức & Rút gọn Đại số (Symbolic Differentiator & Simplifier):**
  - Viết đệ quy `\__olympcalc_sym_diff:nnN { <ast> } { <var> } \l_deriv_ast_tl` cho toàn bộ toán tử và hàm sơ cấp ở §2.2 (bao gồm quy tắc dây chuyền cho $u(x)^{v(x)}$ và $\log_{g(x)} h(x)$).
  - Viết bộ rút gọn AST một lượt (`\__olympcalc_sym_simplify:nN`): gộp hằng số `Rat`, triệt tiêu `0 + u -> u`, `0 * u -> 0`, `1 * u -> u`, `u ^ 0 -> 1`, `u ^ 1 -> u`, gộp dấu âm kép.
  - Viết bộ kết xuất AST sang chuỗi LaTeX chuẩn (`\__olympcalc_sym_ast_to_tex:nN`) phục vụ xuất biểu thức $f'(x)$ trong `FunctionSummaryPayload`.
- [x] **1.4.2. Kiểu dữ liệu Đa thức Chứa Tham số `PolyM` (Single Unified Polynomial Representation):**
  - Biểu diễn đa thức một biến $x$ có hệ số là đa thức theo tham số $m$ trên trường số hữu tỉ `Rat`:
    $$\text{PolyM}(x; m) = \sum_{k=0}^{d} C_k(m) \, x^k, \quad \text{với } C_k(m) = \sum_{j=0}^{s_k} r_{k,j} \, m^j \ (r_{k,j} \in \text{Rat})$$
  - Viết bộ trích xuất `\__olympcalc_sym_ast_to_polym:nNN { <ast> } \l_num_polym_tl \l_den_polym_tl` chuyển mọi AST thuộc lớp `linear`, `polynomial`, `rational` (có hoặc không có tham số $m$) về cặp tử/mẫu `PolyM`.
- [x] **1.4.3. Các Phép toán Đại số trên `PolyM`:**
  - Cộng, trừ, nhân hai `PolyM`; đạo hàm hình thức của `PolyM` theo $x$.
  - **Chia đa thức có dư (`Alg.PolyDivision`):** Chia $P(x; m)$ cho $Q(x; m)$ theo biến $x$, trả về thương $ S(x; m) $, phần dư $ R(x; m) $ (các hệ số là phân thức hữu tỉ theo $m$: cặp tử/mẫu đa thức theo $m$), kèm danh sách điều kiện hệ số dẫn đầu của mẫu $\neq 0$.
  - **Thuật toán Euclid tìm ƯCLN (`Alg.RootCancellation`):** Tìm nhân tử chung giữa tử và mẫu; trả về điều kiện trên $m$ để tử và mẫu có nghiệm chung (phục vụ bài toán đếm tiệm cận đứng).
  - **Biệt thức & Động cơ Viète (`Alg.QuadraticDiscriminant` & `Alg.VieteEngine`):** Với đa thức bậc 2 $A(m)x^2 + B(m)x + C(m)$, xuất chính xác đa thức $\Delta(m) = B^2 - 4AC$, $\Delta'(m)$, tổng $S(m) = -B/A$, tích $P(m) = C/A$, và bộ chuyển đổi mọi đa thức đối xứng cơ bản ($x_1^2 + x_2^2 = S^2 - 2P$, $(x_1 - x_2)^2 = S^2 - 4P$, $x_1^3 + x_2^3 = S^3 - 3SP$) thành phân thức theo $m$.
  - **Nhận diện Suy biến Bậc (Degree Degeneracy Analyzer):** Kiểm tra hệ số bậc cao nhất $C_d(m)$. Nếu $m$ đã gán và $C_d(m) = 0$, tự động hạ bậc. Nếu $m$ chưa gán và $C_d(m)$ phụ thuộc $m$, tách thành danh sách trường hợp: Trường hợp suy biến ($C_d(m) = 0$, giải tìm các giá trị $m_0$ cụ thể và thế vào đa thức) và Trường hợp không suy biến ($C_d(m) \neq 0$).
- [x] **1.4.4. Kiểm thử đơn vị `test-symbolic.lvt`:**
  - Kiểm chứng đạo hàm 30 hàm số sơ cấp tại 5 điểm thử ngẫu nhiên so với công thức giải tích viết tay (sai số $\le 10^{-12}$).
  - Kiểm chứng chia $\frac{x^2+1}{x-1}$ ra thương $x+1$, dư $2$; $\gcd(x^2-1, x-1) = x-1$.
  - Kiểm chứng biệt thức thu gọn $\Delta'$ của $x^2 - 2mx + m + 2$ ra đúng đa thức $m^2 - m - 2$; kiểm chứng $mx^2 - 2mx + 1$ tách đúng 2 trường hợp $m = 0$ và $m \neq 0$.

### Bước 1.5: Xây dựng `Core.Evaluator` (`olympcalc-evaluator.sty` — Tầng `L2`)
- [x] **1.5.1. Bộ Định giá Điểm & Đạo hàm:**
  - Viết `\__olympcalc_eval_at:nnN { <name> } { <x_val> } \l_res_fp`: định giá AST của đối tượng tại $x$, trả `undefined` nếu ngoài miền xác định hoặc chia 0 / căn âm / log âm.
  - Viết `\__olympcalc_eval_deriv_at:nnnN { <name> } { <order: 1|2> } { <x_val> } \l_res_fp`: lấy AST đạo hàm từ cache của `ObjectStore` (nếu chưa có thì gọi `Core.Symbolic` tạo rồi cất vào cache) và định giá.
  - **Dự phòng Sai phân Hữu hạn Trung tâm Bậc 4 (`Calc.FDM4`):** Dùng cho các đối tượng không có AST giải tích:
    $$f'(x) \approx \frac{-f(x+2h_1) + 8f(x+h_1) - 8f(x-h_1) + f(x-2h_1)}{12h_1}, \quad h_1 = \text{fdm\_step\_1} \cdot \max(1, |x|)$$
    $$f''(x) \approx \frac{-f(x+2h_2) + 16f(x+h_2) - 30f(x) + 16f(x-h_2) - f(x-2h_2)}{12h_2^2}, \quad h_2 = \text{fdm\_step\_2} \cdot \max(1, |x|)$$
  - Viết bộ định giá hàm 2 biến $F(x, y)$ và bộ lấy mẫu đều cơ bản trên đoạn $[a, b]$.
- [x] **1.5.2. Kiểm thử đơn vị `test-evaluator.lvt`:**
  - Định giá $f'(x)$ và $f''(x)$ của $x^3 - 3x$ và $\sin x$: nhánh AST đạt sai số $\le 10^{-12}$, nhánh ép dùng FDM4 đạt sai số $\le 10^{-7}$.

---

## 2. GIAI ĐOẠN 2 — KHẢO SÁT HÀM SỐ CHUẨN TOÁN 12 (`L3` – `L6` ĐỢT 1)

> **Mục tiêu Giai đoạn 2:** Hoàn thiện bộ giải nghiệm lai, bộ phân tích miền xác định/giới hạn/tiệm cận, 4 đơn vị phân tích cốt lõi (`Variation`, `Tangent`, `Parametric`, `Linear`), bộ lấy mẫu thích nghi ngắt nhánh và công bố đợt 1 của API (10 Payloads).

### Bước 2.1: Xây dựng `Core.Solver` (`olympcalc-solver.sty` — Tầng `L3`)
- [x] **2.1.1. Nhánh Giải Chính xác cho Đa thức (`Exact Polynomial Solver`):**
  - Bậc 1 ($ax + b = 0$) và bậc 2 ($ax^2 + bx + c = 0$): tính nghiệm bằng `Rat` và căn thức chính xác (lưu cả giá trị `fp` lẫn chuỗi `display` dạng $\frac{-b \pm \sqrt{\Delta}}{2a}$).
  - Đa thức bậc $\ge 3$ hệ số hữu tỉ: dùng định lý nghiệm hữu tỉ (thử các ước của hệ số tự do chia ước hệ số cao nhất) kết hợp sơ đồ Horner để tách nghiệm hữu tỉ chính xác trước khi chuyển phần dư sang giải số trị.
- [x] **2.1.2. Nhánh Giải Số trị Lai (`Calc.HybridRootFinder`: Bracket $\rightarrow$ Brent $\rightarrow$ Newton):**
  - Chia miền tìm kiếm thành lưới con (tách tại các điểm kỳ dị đã biết).
  - Trên mỗi khoảng đổi dấu $[a_k, b_k]$ ($F(a_k) \cdot F(b_k) < 0$): chạy thuật toán **Brent** để thu hẹp khoảng cách nghiệm xuống $10^{-6}$, sau đó chạy 1–2 bước **Newton-Raphson** ($x_{n+1} = x_n - F(x_n)/F'(x_n)$) để đánh bóng nghiệm đạt `tol_root = 1e-9`. Giới hạn cứng `max_iter = 30`.
- [x] **2.1.3. Phát hiện Nghiệm Bội Chẵn & Phân loại tính chẵn lẻ của bội nghiệm:**
  - Tại các khoảng không đổi dấu nhưng $|F(x)|$ tiến gần 0: giải phương trình $F'(x) = 0$ để tìm điểm cực trị chạm trục hoành; nếu $|F(x^*)| < \text{tol\_zero}$ thì ghi nhận nghiệm $x^*$.
  - Gắn cờ `multiplicity_parity = odd` (nếu $F$ đổi dấu qua $x^*$) hoặc `even` (nếu $F$ không đổi dấu qua $x^*$), sau đó sắp xếp tăng dần và khử trùng theo `tol_equal`.
- [x] **2.1.4. Kiểm thử đơn vị `test-solver.lvt`:**
  - Kiểm chứng nghiệm của phương trình bậc 3 có 3 nghiệm phân biệt; phương trình $(x-1)^2(x+2) = 0$ trả về $x = -2$ (`odd`) và $x = 1$ (`even`); phương trình $\cos x = 2$ kết thúc an toàn trong $\le 30$ vòng lặp.

### Bước 2.2: Xây dựng `Core.DomainLimit` (`olympcalc-domain.sty` — Tầng `L3`)
- [x] **2.2.1. Trích xuất Ràng buộc & Giải Tập Xác định:**
  - Quét cây AST thu thập mọi mẫu số $Q_i(x) \neq 0$, biểu thức dưới căn bậc chẵn $R_j(x) \ge 0$, biểu thức trong lôgarit $L_k(x) > 0$, và đối số $\tan u(x), \cot u(x)$.
  - Gọi `Core.Solver` tìm nghiệm của từng biểu thức biên, xét dấu trên các khoảng phân hoạch để hợp thành danh sách khoảng xác định kèm cờ đóng/mở đầu mút (`min_closed`, `max_closed`).
- [x] **2.2.2. Tính Giới hạn Một phía, Giới hạn tại $\pm\infty$ & Phân loại Điểm Kỳ dị:**
  - Với hàm phân thức (`rational`): dùng `Alg.RootCancellation` của `Core.Symbolic` để khử nhân tử chung $(x - x_0)^k$. Nếu sau khi khử, mẫu số khác 0 tại $x_0$ $\rightarrow$ phân loại `removable` (điểm gián đoạn khử được) và tính giới hạn hữu hạn; nếu mẫu vẫn bằng 0 $\rightarrow$ phân loại `infinite` (`pole` — tiệm cận đứng) và xác định dấu $\pm\infty$ hai phía trái/phải.
  - Với hàm tổng quát tại $x_0$: tính dãy $f(x_0 \pm 10^{-5}), f(x_0 \pm 10^{-7}), f(x_0 \pm 10^{-9})$ để phân loại `continuous`, `removable`, `jump`, `infinite`.
  - Kiểm tra đạo hàm trái/phải tại các điểm liên tục nhưng $f'(x)$ không xác định: nếu $f'(x_0^-) \cdot f'(x_0^+) < 0$ và tiến ra $\pm\infty$ $\rightarrow$ `cusp` (điểm lùi, ví dụ $x^{2/3}$); nếu cùng dấu $\pm\infty$ $\rightarrow$ `vertical_tangent` (tiếp tuyến đứng, ví dụ $x^{1/3}$).
  - Tính giới hạn tại $+\infty$ và $-\infty$ **hoàn toàn độc lập** (để bắt đúng hai tiệm cận ngang khác nhau của hàm chứa $\sqrt{a x^2 + bx + c}$).
- [x] **2.2.3. Bộ Nhận diện Tiệm cận Toàn diện (`Calc.AsymptoteDetector`):**
  - Xuất danh sách tiệm cận đứng ($x = x_0$, hướng trái/phải), tiệm cận ngang ($y = y_0$, phía `plus` / `minus` / `both`), và tiệm cận xiên ($y = ax + b$: dùng chia đa thức `Alg.PolyDivision` cho hàm phân thức hoặc tính $a = \lim_{x\to\pm\infty} \frac{f(x)}{x}$, $b = \lim_{x\to\pm\infty} [f(x) - ax]$).
- [x] **2.2.4. Kiểm thử đơn vị `test-domain.lvt`:**
  - Kiểm chứng $y = \frac{x-1}{x^2-4x+3}$ có đúng 1 tiệm cận đứng $x = 3$ và điểm `removable` tại $x = 1$; $y = \frac{2x+1}{\sqrt{x^2-3x+2}}$ có 2 tiệm cận ngang $y = 2$ (`plus`) và $y = -2$ (`minus`); $y = \frac{x^2+1}{x-1}$ có tiệm cận xiên $y = x + 1$; $y = x^{2/3}$ nhận nhãn `cusp` tại $x = 0$.

### Bước 2.3: Xây dựng 4 Đơn vị Phân tích Đợt 1 (`L4`)
- [x] **2.3.1. `Analysis.Variation` (`olympcalc-analysis-variation.sty`):**
  - Giải $f'(x) = 0$ qua `Core.Solver` và hợp với các điểm kỳ dị của $f, f'$ từ `Core.DomainLimit`.
  - Lấy điểm thử giữa mỗi khoảng xác định để xác định dấu `fprime_sign` ($\pm 1, 0$) và `monotonicity`.
  - Phân loại từng nút: `local_maximum` ($+$ sang $-$), `local_minimum` ($-$ sang $+$), `stationary_non_extremum` (không đổi dấu, ví dụ $x^3$ tại $0$).
  - Khi bật cờ `with_concavity`: giải thêm $f''(x) = 0$, tìm điểm uốn (`is_inflection = true`) và xét dấu $f''(x)$ (`concave_up` / `concave_down`).
- [x] **2.3.2. `Analysis.Tangent` (`olympcalc-analysis-tangent.sty`):**
  - Xử lý 3 chế độ: (1) `at = x0` $\rightarrow$ tính trực tiếp $k = f'(x_0), y_0 = f(x_0)$; (2) `slope = k` $\rightarrow$ gọi `Core.Solver` giải $f'(x) - k = 0$; (3) `through = {xA, yA}` $\rightarrow$ gọi `Core.Solver` giải phương trình hoành độ tiếp điểm $f(x) - f'(x)(x - x_A) - y_A = 0$.
- [x] **2.3.3. `Analysis.Parametric` (`olympcalc-analysis-parametric.sty`):**
  - Thu thập toàn bộ giá trị mốc $y$ từ bảng biến thiên: giá trị cực trị (`extremum_value`), tiệm cận ngang (`horizontal_asymptote`), giới hạn biên hữu hạn (`boundary_limit`), và giá trị tại đầu mút đóng (`endpoint_value`).
  - Sắp xếp các mốc $y_1 < y_2 < \dots < y_p$ tạo phân hoạch phổ thực $(-\infty, y_1), \{y_1\}, (y_1, y_2), \dots$
  - Trên mỗi khoảng mở và tại từng mốc điểm, quét qua các nhánh đơn điệu của bảng biến thiên để đếm chính xác số nghiệm đơn (`single`) và nghiệm kép tiếp xúc (`tangent_double`), đồng thời quy đổi về tham số $m$ nếu vế phải có dạng bậc nhất $\alpha m + \beta$.
- [x] **2.3.4. `Analysis.Linear` (`olympcalc-analysis-linear.sty`):**
  - So sánh hai đối tượng `linear` bằng số học `Rat`: xuất `intersecting`, `parallel`, `coincident`, cờ `perpendicular` ($a_1 a_2 = -1$) và tọa độ giao điểm chính xác.
  - Tìm giao điểm hai hàm bất kỳ $f, g$ bằng cách giải $f(x) - g(x) = 0$; sinh dữ liệu bảng giá trị theo `x_list` hoặc `from`/`to`/`step`.
- [x] **2.3.5. Kiểm thử đơn vị `test-analysis-batch1.lvt`:**
  - Kiểm chứng đầy đủ các ca kiểm thử ở Mục 2.3 của lộ trình kiến trúc ($x^3$, 3 bài toán tiếp tuyến trên $x^3-3x$, phổ nghiệm $x^3-3x=m$, hàm nhất biến có mốc tiệm cận ngang `attained = false`, hai đường thẳng hệ số góc $1/3$).

### Bước 2.4: Xây dựng `Core.Exporter` & API Đợt 1 (`L5` – `L6`)
- [x] **2.4.1. Bộ Lấy mẫu Thích nghi & Ngắt nhánh Đồ thị trong `Core.Evaluator` / `Core.Exporter`:**
  - Chia miền vẽ thành các nhánh liên tục dựa trên danh sách `pole` và `jump` từ `Core.DomainLimit`.
  - Trên mỗi nhánh, thực thi lấy mẫu thích nghi theo độ cong $|\Delta^2 y|$ và cắt theo cửa sổ `y_clip`, gắn nhãn đầu mút nhánh `end_left` / `end_right` $\in$ {`finite`, `open_hole`, `to_plus_infinity`, `to_minus_infinity`}.
- [x] **2.4.2. Đóng gói 10 Payloads Đợt 1 & Bộ Kiểm tra Schema (`Schema Validator`):**
  - Hoàn thiện bộ đóng gói cho: `VariationTablePayload`, `CurvePathPayload`, `AsymptotePayload`, `SpecialPointsPayload`, `DomainPayload`, `ValueTablePayload`, `ParametricSpectrumPayload`, `TangentPayload`, `LinePairPayload`, `FunctionSummaryPayload`.
  - Viết các hàm truy cập công khai `\olympcalc_payload_get:NnN`, `\olympcalc_payload_get_fp:NnN`, `\olympcalc_payload_map_records:Nnn`.
- [x] **2.4.3. Mở cổng API L6 Đợt 1 & Kiểm thử `test-exporter-batch1.lvt`:**
  - Khai báo giao diện `l3keys` cho `\olympcalc_function_new:n`, `\olympcalc_function_set_params:nn`, `\olympcalc_function_delete:n` và 10 lệnh `\olympcalc_get_*` tương ứng. Kiểm tra 100% payload xuất ra hợp lệ schema v2.

---

## 3. GIAI ĐOẠN 3 — TÍCH PHÂN, TỐI ƯU, BIẾN ĐỔI, HÀM HỢP & ĐIỀU KIỆN THAM SỐ (`L3` – `L6` ĐỢT 2)

> **Mục tiêu Giai đoạn 3:** Xây dựng bộ tính tích phân cầu phương, giải bài toán tối ưu thực tiễn, đối tượng hàm trị tuyệt đối/hàm hợp, các công thức đóng cho cực trị và bộ giải điều kiện tham số dạng ký hiệu `Analysis.ParamCondition`.

### Bước 3.1: Xây dựng `Core.Integrator` — Phần Cầu phương (`olympcalc-integrator.sty` — Tầng `L3`)
- [x] **3.1.1. Tích phân Đa thức Chính xác & Simpson Thích nghi:**
  - Nếu hàm thuộc lớp `polynomial`: tính nguyên hàm chính xác trên `Rat` và trả kết quả đúng tuyệt đối.
  - Trường hợp tổng quát: tự động tách đoạn $[a, b]$ tại các điểm kỳ dị/điểm gãy nằm trong $(a, b)$, sau đó áp dụng thuật toán **Adaptive Simpson** (hoặc **Gauss-Kronrod G7-K15** trên nhân Lua) với dung sai $10^{-9}$.
- [x] **3.1.2. Kiểm thử đơn vị `test-integrator-quad.lvt`:**
  - Kiểm chứng $\int_0^\pi \sin x\,dx = 2$ và $\int_0^1 x^2\,dx = \frac{1}{3}$ (hiển thị `\frac{1}{3}`, sai số số thực $\le 10^{-9}$).

### Bước 3.2: Xây dựng `Analysis.Measure` & `Analysis.Optimum` (`L4`)
- [x] **3.2.1. `Analysis.Measure` (`olympcalc-analysis-measure.sty`):**
  - **Diện tích phẳng (`get_area`):** Tìm toàn bộ nghiệm $r_1 < r_2 < \dots < r_k$ của $f(x) - g(x) = 0$ trong $(a, b)$; tính $\sum_i \left|\int_{r_i}^{r_{i+1}} (f(x) - g(x))\,dx\right|$; xuất đa giác khép kín (biên trên nối biên dưới ngược chiều) cho từng miền con vào `RegionPayload`.
  - **Thể tích khối tròn xoay & Thiết diện (`get_solid`):** Hỗ trợ phương pháp Đĩa / Vòng đệm quanh trục ngang $y = k$ ($V = \pi \int_a^b \left| [R(x)]^2 - [r(x)]^2 \right| dx$), phương pháp Vỏ trụ quanh trục đứng $x = h$ ($V = 2\pi \int_a^b |x - h| \cdot |f(x) - g(x)|\,dx$), và thiết diện $S(x)$; xuất dữ liệu không gian của các lát cắt đại diện vào `SolidPayload`.
  - **Độ dài cung & Diện tích mặt (`get_arc_length`):** Tính $L = \int_a^b \sqrt{1 + [f'(x)]^2}\,dx$ và $S = 2\pi \int_a^b |f(x)|\sqrt{1 + [f'(x)]^2}\,dx$ vào `ArcPayload`.
- [x] **3.2.2. `Analysis.Optimum` (`olympcalc-analysis-optimum.sty`):**
  - Tìm GTLN/GTNN trên đoạn đóng $[a, b]$ (so sánh $f(a), f(b)$ và các điểm tới hạn trong $(a, b)$) hoặc trên khoảng mở $(a, b)$ (so sánh thêm giới hạn một phía tại $a^+, b^-$; xác định rõ cờ `attained = true | false`).
- [x] **3.2.3. Kiểm thử đơn vị `test-measure-optimum.lvt`:**
  - Kiểm chứng diện tích miền phẳng cắt nhau qua nhiều nhịp; bài toán tối ưu thể tích hộp không nắp $V(x) = x(W-2x)(L-2x)$ và khoảng cách ngắn nhất từ $A(1;0)$ đến parabol $y = x^2$.

### Bước 3.3: Mở rộng Đối tượng `transform`, `composite` & `Analysis.Transform` (`L1`, `L4`)
- [x] **3.3.1. Đăng ký `kind = transform` và `kind = composite` trong `Core.ObjectStore`:**
  - `transform`: nhận đối tượng gốc `of` và toán tử `op = abs_y | abs_x`.
  - `composite`: nhận `outer = f` và `inner = u` ($g(x) = f(u(x))$); đạo hàm tính theo quy tắc dây chuyền $u'(x) \cdot f'(u(x))$.
- [x] **3.3.2. Thực thi `Analysis.Transform` (`olympcalc-analysis-transform.sty`):**
  - Với `abs_y` ($|f(x)|$): lấy các điểm cực trị của $f$ cộng với các nghiệm **bội lẻ** (`multiplicity_parity = odd`) của $f(x) = 0$ làm điểm gãy (`cusp` với `fprime_state = undefined`), áp dụng công thức đếm cực trị $N = a + b$.
  - Với `abs_x` ($f(|x|)$): lấy nhánh $x > 0$ của $f$, đối xứng gương qua trục tung $Oy$, kiểm tra điểm gãy tại $x = 0$ nếu $f'(0^+) \neq 0$.
  - Với `composite` ($f(u(x)) = m$): thực thi đường ống tương giao 2 lớp — Lớp 1 dùng `Analysis.Parametric` trên $f$ để tìm các nghiệm $u_1, u_2, \dots, u_k$; Lớp 2 giải tiếp $u(x) = u_i$ để tổng hợp nghiệm và cực trị.
- [x] **3.3.3. Kiểm thử đơn vị `test-transform-composite.lvt`:**
  - Kiểm chứng $|x^3 - 3x|$ có đúng $2 + 3 = 5$ điểm cực trị; $|x - 1|^2(x+2)$ chỉ cộng thêm nghiệm bội lẻ $x = -2$; đếm nghiệm của $f(x^2 - 2x) = m$ khớp hoàn toàn với giải trực tiếp.

### Bước 3.4: Công thức Đóng trong `Core.Symbolic` & Bộ giải `Analysis.ParamCondition` (`L2`, `L4`)
- [x] **3.4.1. Bổ sung Công thức Đóng trên `PolyM` vào `Core.Symbolic`:**
  - Phương trình đường thẳng đi qua hai điểm cực trị của hàm bậc ba (lấy phần dư của phép chia $f(x)$ cho $f'(x)$).
  - Các điều kiện hình học của 3 điểm cực trị hàm trùng phương $y = ax^4 + bx^2 + c$ ($ab < 0$): tam giác vuông cân ($b^3 + 8a = 0$), tam giác đều ($b^3 + 24a = 0$), công thức diện tích $S_0$, bán kính ngoại tiếp, góc ở đỉnh.
- [x] **3.4.2. Xây dựng Bộ giải Bất phương trình Đa thức/Phân thức Một ẩn $m$ (`1D Sign-Table Solver`):**
  - Nhận một hệ các quan hệ $\{ R_i(m) \mathrel{\square_i} 0 \}$ ($\square_i \in \{=, \neq, >, \ge, <, \le\}$) trong một trường hợp (`case`).
  - Tìm toàn bộ nghiệm thực của tử và mẫu các $R_i(m)$ qua `Core.Solver` (giữ dạng chính xác `Rat` / căn bậc hai nếu bậc $\le 2$ hoặc nghiệm hữu tỉ, gắn cờ `exact = true | false`).
  - Xét dấu và thực hiện phép **Giao (Intersection)** các khoảng nghiệm trong cùng một `case`, sau đó thực hiện phép **Hợp (Union)** giữa các `case` để thu được tập nghiệm tối giản cuối cùng.
- [x] **3.4.3. Xây dựng Bộ dịch Điều kiện (`Condition Translators`) trong `Analysis.ParamCondition`:**
  - Cài đặt đầy đủ 11 mẫu điều kiện trong bảng §2.9.1 của Blueprint: `monotone_on_R`, `monotone_on_domain`, `monotone_on_interval` (nhất biến, bậc ba, và cô lập tham số $m \ge \max(-A/B)$ hoặc $m \le \min(-A/B)$ thông qua `Analysis.Optimum`), `extrema_count`, `extrema_position`, `extrema_relation` (theo $S, P$), `extrema_triangle`, `vertical_asymptote_count` (xét cả nghiệm mẫu trùng nghiệm tử), và `asymptote_rectangle_area`.
  - Mọi điều kiện hoặc họ hàm nằm ngoài bảng đều trả về `status = { unsupported }`.
- [x] **3.4.4. Mở cổng Exporter & API Đợt 2 (`test-param-condition.lvt`):**
  - Đóng gói `ParamConditionPayload`, `RegionPayload`, `SolidPayload`, `ArcPayload`, `OptimumPayload`.
  - Chạy toàn bộ 6 bài kiểm thử chuẩn ở Mục 3.6 của Blueprint (đếm 2 tiệm cận đứng $\iff m \in (-\infty;-1)\cup(2;3)\cup(3;+\infty)$, đồng biến trên $\mathbb{R}$ có suy biến $m=0 \iff m \in [0;1]$, tam giác cực trị vuông cân $\iff m = 1$, hàm nhất biến đồng biến trên $(1;+\infty) \iff m < 0$, và ca `unsupported`).

---

## 4. GIAI ĐOẠN 4 — MỞ RỘNG CHUẨN QUỐC TẾ (AP / IB / A-LEVELS) VÀ ĐƯỜNG CONIC (`L1` – `L6` ĐỢT 3)

> **Mục tiêu Giai đoạn 4:** Hoàn thiện các đối tượng hàm phi biểu thức (`spline`, `piecewise_linear`, `accumulation`), bài toán động học $s-v-a$, khai triển Taylor bậc $\le 15$ bằng chuỗi lũy thừa cắt cụt, phương pháp số (Riemann, Euler, trường hướng) và 3 đường Conic.

### Bước 4.1: Đối tượng `spline`, `piecewise_linear`, `accumulation` (`L1` – `L3`)
- [x] **4.1.1. Nội suy Hermite Bậc 3 (`kind = spline`) & Đa tuyến (`kind = piecewise_linear`):**
  - Từ danh sách nút $(x_k, y_k, m_k)$, dựng đa thức Hermite bậc 3 trên từng đoạn $[x_k, x_{k+1}]$ bảo đảm liên tục $C^1$.
  - Từ danh sách đỉnh $(x_k, y_k)$, dựng hàm bậc nhất từng đoạn; đạo hàm hằng số trên từng khoảng mở và `undefined` tại các đỉnh gãy.
- [x] **4.1.2. Hàm Tích lũy $f(x) = y_0 + \int_{x_0}^x g(t)\,dt$ (`kind = accumulation`):**
  - Trong `Core.Integrator`, tiền tính toán bảng tích lũy tại các nút lưới để định giá $f(x)$ nhanh; gắn trực tiếp $f'(x) = g(x)$ và $f''(x) = g'(x)$ để `Analysis.Variation` đọc ngay cực trị của $f$ từ nghiệm của $g$ và điểm uốn của $f$ từ cực trị của $g$.
- [x] **4.1.3. Kiểm thử đơn vị `test-spline-accumulation.lvt`:**
  - Cho đồ thị gấp khúc của $f'$ và $f(0) = 2$: kiểm chứng giá trị $f(x)$ tại mọi đỉnh, cực trị của $f$ và điểm uốn của $f$.

### Bước 4.2: Xây dựng `Analysis.Kinematics` (`olympcalc-analysis-kinematics.sty` — Tầng `L4`)
- [x] **4.2.1. Phân tích Chuyển động Học ($s - v - a$):**
  - Từ đối tượng vị trí $s(t)$, tự động dẫn xuất vận tốc $v(t) = s'(t)$ và gia tốc $a(t) = s''(t)$.
  - Tìm thời điểm hạt đổi chiều chuyển động (nghiệm bội lẻ của $v(t) = 0$), tính độ dịch chuyển $\Delta s = s(t_2) - s(t_1)$ và tổng quãng đường $D = \int_{t_1}^{t_2} |v(t)|\,dt$.
  - Phân hoạch miền thời gian theo nghiệm của $v(t)$ và $a(t)$, xét dấu tích $v(t) \cdot a(t)$ để gắn nhãn `speeding_up` ($v \cdot a > 0$) hoặc `slowing_down` ($v \cdot a < 0$).
- [x] **4.2.2. Kiểm thử đơn vị `test-kinematics.lvt`:**
  - Kiểm chứng hạt chuyển động đổi chiều có $D > |\Delta s|$ và các khoảng tăng/giảm tốc khớp chính xác với dấu của $v \cdot a$.

### Bước 4.3: Số học Chuỗi Lũy thừa Cắt cụt & `Analysis.Series` (`L2`, `L4`)
- [x] **4.3.1. Lan truyền Chuỗi Lũy thừa Cắt cụt Bậc $n \le 15$ trong `Core.Symbolic`:**
  - Thay vì đạo hàm hình thức lặp 15 lần, biểu diễn mỗi nút AST quanh tâm $x_0$ dưới dạng mảng hệ số chuỗi $P(t) = \sum_{k=0}^n c_k t^k$ ($t = x - x_0$).
  - Cài đặt các phép toán chuỗi bậc $\le 15$: cộng, trừ, nhân Cauchy, chia chuỗi ($c_0 \neq 0$), lũy thừa, và hợp chuỗi $\sin(P(t)), \cos(P(t)), \exp(P(t)), \ln(1 + P(t))$ (với $P(0) = 0$).
- [x] **4.3.2. `Analysis.Series` (`olympcalc-analysis-series.sty`):**
  - Xuất đa thức Taylor/Maclaurin $P_n(x)$ và tính chặn sai số Lagrange $R_n \le \frac{M}{(n+1)!} r^{n+1}$ trên $[x_0 - r, x_0 + r]$, trong đó $M = \max |f^{(n+1)}(x)|$ được ước lượng từ hệ số bậc $n+1$ của chuỗi cắt cụt trên lưới điểm trong đoạn.
- [x] **4.3.3. Kiểm thử đơn vị `test-series.lvt`:**
  - Kiểm chứng hệ số Maclaurin đến bậc 15 của $\sin x, e^x, \frac{1}{1-x}$ khớp hoàn toàn với phân số chính xác `Rat`.

### Bước 4.4: Tổng Riemann, Phương trình Vi phân Euler, Trường hướng & Đường Conic (`L3`, `L4`)
- [x] **4.4.1. `Analysis.Numerics` (`olympcalc-analysis-numerics.sty`):**
  - Thực thi tổng Riemann (`left`, `right`, `midpoint`, `trapezoid`) với $n$ khoảng chia đều; xuất tọa độ 4 đỉnh của từng hình chữ nhật/hình thang và tự động suy diễn `estimate_bias = overestimate | underestimate | exact | mixed` dựa trên tính đơn điệu (cho `left`/`right`) hoặc tính lồi/lõm (cho `midpoint`/`trapezoid`).
  - Thực thi lược đồ Euler $y_{k+1} = y_k + h F(x_k, y_k)$ và sinh lưới trường hướng $(x_i, y_j, \text{slope} = F(x_i, y_j))$.
- [x] **4.4.2. `Analysis.Conic` (`olympcalc-analysis-conic.sty`):**
  - Xử lý 3 loại `type = ellipse | hyperbola | parabola` với tâm $(x_C, y_C)$ và tham số chuẩn tắc $a, b$ (hoặc $p$): tính tiêu cự $c$, tọa độ tiêu điểm $F_1, F_2$, tâm sai $e$, phương trình đường chuẩn, đỉnh, trục, tiệm cận của Hypebol, và sinh nhánh tọa độ tham số hóa.
- [x] **4.4.3. Mở cổng Exporter & API Đợt 3 (`test-global-conic.lvt`):**
  - Đóng gói `KinematicsPayload`, `TaylorPayload`, `RiemannPayload`, `ODEPayload`, `ConicPayload` và nâng cấp `CurvePathPayload` hỗ trợ xuất nhiều đường cong đồng bộ (`f` kèm `P1, P3, P5` hoặc `s, v, a`).

---

## 5. GIAI ĐOẠN 5 — TẦNG DRIVER, KIỂM THỬ TOÀN DIỆN & ĐÓNG GÓI TDS

> **Mục tiêu Giai đoạn 5:** Hoàn thiện lớp bảo vệ API L6, xây dựng 4 Driver tham chiếu ngoài lõi, chạy bộ kiểm thử hồi quy 55 bài toán thực tế, đo kiểm tải hiệu năng và đóng gói theo chuẩn TeX Directory Structure (TDS).

### Bước 5.1: Hoàn thiện Lớp Bảo vệ API (Guardrails) & Tài liệu Kỹ thuật
- [x] **5.1.1. Cài đặt hệ thống thông báo lỗi & cảnh báo chuẩn `l3msg`:**
  - Bắt và báo lỗi tường minh cho các vi phạm: gọi đối tượng chưa khởi tạo; truyền sai `kind` vào lệnh phân tích; khoảng `[from, to]` suy biến; gọi hàm số trị khi tham số chưa được gán giá trị; gọi `get_param_condition` khi có $> 1$ tham số tự do; hàm tuần hoàn (`trig`) không khai báo miền khảo sát hữu hạn.
  - Khi bộ giải chạm `max_iter = 30`, phát cảnh báo `\msg_warning:nn` và ghi `converged = { false }` vào payload để tài liệu vẫn biên dịch thông suốt.
- [x] **5.1.2. Biên soạn `docs/olympcalc-developer-reference.tex`:**
  - Đặc tả đầy đủ 17 Payloads, bảng khóa `l3keys` của toàn bộ các lệnh L6, và hướng dẫn viết Driver cho bên thứ ba.

### Bước 5.2: Xây dựng 4 Driver Tham chiếu Ngoài Lõi (`drivers/`)
- [x] **5.2.1. `olympcalc-tikz-driver.sty`:**
  - Tiêu thụ `CurvePathPayload`, `RegionPayload`, `RiemannPayload`, `ODEPayload`, `SpecialPointsPayload` để dựng đường cong `\draw plot coordinates`, tô miền tích phân, vẽ các khối chữ nhật Riemann và lưới trường hướng.
- [x] **5.2.2. `olympcalc-tkztab-driver.sty`:**
  - Tiêu thụ `VariationTablePayload` và ánh xạ sang cú pháp `\tkzTabInit`, `\tkzTabLine`, `\tkzTabVar` theo đúng bảng quy tắc ở §4.2 của Blueprint (tự động xử lý `z`, `d`, `D`, `+ / y`, `- / y`, `h`, `H` và phân tầng độ cao `Export.HeightLevels`).
- [x] **5.2.3. `olympcalc-projection-driver.sty` & `olympcalc-json-driver.sty`:**
  - Chuyển dữ liệu không gian trong `SolidPayload` qua phép chiếu xiên/trực giao thành đường bao và các elip thiết diện 2D; xuất toàn bộ 17 loại payload ra định dạng JSON chuẩn phục vụ trình dựng hình trên Web.

### Bước 5.3: Chiến dịch Kiểm thử Hồi quy End-to-End & Đo Tải Hiệu năng
- [x] **5.3.1. Bộ đề kiểm thử thực chiến (55 bài toán):**
  - `tests/e2e-vn-survey.lvt`: 20 bài khảo sát và vẽ đồ thị hàm số chuẩn đề thi THPT Quốc gia.
  - `tests/e2e-vn-param.lvt`: 15 bài toán chứa tham số $m$ phủ kín 11 loại điều kiện trong bảng §2.9.1, đối chiếu từng khoảng nghiệm với đáp án chính thức.
  - `tests/e2e-global-ap-ib.lvt`: 10 bài toán chuẩn AP Calculus BC / IB Math HL (khôi phục hàm từ đồ thị $f'$, động học $s-v-a$, tổng Riemann, chuỗi Taylor + sai số Lagrange, thể tích vỏ trụ/vòng đệm).
  - `tests/e2e-gdpt-8-11.lvt`: 10 bài toán GDPT 2018 Lớp 8–11 (bảng giá trị, vị trí tương đối hai đường thẳng, giới hạn một phía/vô cực, xét tính liên tục, 3 đường conic).
- [x] **5.3.2. Kiểm thử Chéo Engine (`l3fp` vs. `Lua`) & Kiểm thử Tải (Benchmark 50 Objects):**
  - Chạy toàn bộ 55 bài toán trên cả hai chế độ `backend = l3fp` và `backend = lua`, xác nhận kết quả trùng khớp trong dung sai.
  - Chạy kịch bản tải 50 đối tượng hàm số trên cùng một tài liệu: tối ưu hóa bộ nhớ đệm và vòng lặp để đạt thời gian biên dịch $< 1{,}0\,\text{s}$ trên nhân Lua cho tác vụ khảo sát cơ bản, đồng thời lập bảng định mức thời gian thực tế cho nhân `l3fp`.
- [x] **5.3.3. Đóng gói Chuẩn TDS (`l3build release`):**
  - Xuất cây thư mục chuẩn `tex/latex/olympcalc/`, `doc/latex/olympcalc/`, `source/latex/olympcalc/` sẵn sàng tích hợp vào hệ sinh thái `vnolympiad` và phát hành CTAN.
