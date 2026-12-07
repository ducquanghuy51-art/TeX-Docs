# KẾ HOẠCH THỰC THI KỸ THUẬT TOÀN DIỆN (`plan-006`)

## Xây Dựng Hệ Sinh Thái `fastSeq` v3.0 — Dãy Số THPT, Chuyên Toán, Quy Nạp 10.1, Tài Chính 12.3 & Đồ Họa TikZ Chuẩn Xuất Bản (`expl3`)

* **Mã kế hoạch:** `plan-006`
* **Ngày lập:** `2026-11-22`
* **Tài liệu đặc tả nguồn (SSOT):** `design/design_07_2026-11-22_api_fastseq_v3_master.md` (`fastSeq` v3.0, `schema_version = 3`)
* **Tên gói & Module `expl3`:** `fastseq.sty` · tiền tố lệnh người dùng `\Seq...` & `\Fin...` · module nội bộ `fastseq`
* **Chế độ triển khai:** **Greenfield / Clean-Slate Architecture** — xây dựng sạch thuần `expl3` (Zero Lua Runtime, Zero `--shell-escape`, Zero External Package Dependency).
* **Phạm vi bao phủ:** $100\%$ — Toàn bộ **40 lệnh công khai**, **12 lược đồ Payload**, **7 bộ giải chuyên biệt**, **5 Theme Preset (hỗ trợ `bg=` & `dark-theme=`)**, **Z-Order 5 lớp**, **20 mã lỗi `l3msg`** và **4 kịch bản MWE đối chiếu chuẩn**.

---

## MỤC LỤC KẾ HOẠCH

1. [Kiến trúc Tổng thể, Cây Module & Ma trận Bao phủ 100%](#phan-1)
2. [Phase 1 — Hạ tầng Số học `BigInt`/`BigRat`/`Surd`/`QuadRad`, Parser & Store (`L0`–`L2`, `L5`)](#phan-2)
3. [Phase 2 — Cấp số, Kiểm định Tham số $m$, Tổng Sai phân & Dãy số / Truy hồi / Giới hạn / Quy nạp (`L3`–`L4` Phần A)](#phan-3)
4. [Phase 3 — Động cơ Toán Tài chính Chuyên đề 12.3 & Bài toán Ngược (`L3`–`L4` Phần B)](#phan-4)
5. [Phase 4 — Driver Bảng biểu, Lời giải Tự luận SGK & Khảo thí THPT 2025+ (`L6 Text`)](#phan-5)
6. [Phase 5 — Driver Đồ họa TikZ Chuẩn Z-Order 5 Lớp & Theme 3 Tầng (`L6 Graphics`)](#phan-6)
7. [Ma trận 20 Ca Biên & Bộ 28 Kịch bản Kiểm thử Đa Engine (`qa/`)](#phan-7)
8. [Lộ trình Thực thi Theo 6 Sprint Nguyên tử & Tiêu chí Nghiệm thu (`DoD`)](#phan-8)

---

<a id="phan-1"></a>
## Phần 1: Kiến trúc Tổng thể, Cây Module & Ma trận Bao phủ 100%

### 1.1. Cây Cấu trúc Tệp Mục tiêu (Modular File Tree)

Mã nguồn tách sạch thành tầng lõi thuần tính toán (`src/`, tuyệt đối không chứa mã TikZ, màu sắc hay văn bản tiếng Việt) và tầng trình bày (`drivers/`), sẵn sàng kiểm thử tự động bằng `l3build`:

```
fastseq/
├── src/
│   ├── fastseq.sty                        # [L6] Entry wrapper hợp nhất L0-L5 + 3 drivers (không có preamble options)
│   ├── fastseq-kernel.sty                 # [L0] BigInt (10^4), BigRat, lũy thừa nhị phân, Surd, QuadRad, PRNG, 20 l3msg
│   ├── fastseq-parser.sty                 # [L1] Dual-Entry l3keys dispatcher, parser f(n), truy hồi, given, tuần hoàn, %
│   ├── fastseq-store.sty                  # [L2] Global l3prop registry, Atomic Commit, internal_uid, Lazy Cache
│   ├── fastseq-prog.sty                   # [L4] \SeqAP, \SeqGP (gồm giải hệ & xen k số), \SeqCheck (tìm m), \SeqRepeatDecimal
│   ├── fastseq-sum.sty                    # [L4] \SeqFindIndex (ngược) & \SeqSum (Faulhaber, telescoping, CSC x CSN)
│   ├── fastseq-general.sty                # [L4] \SeqFormula (khảo sát đơn điệu, bị chặn, cận trên/dưới)
│   ├── fastseq-recurrence.sty             # [L3-L4] \SeqRecurrence (bậc 1 thuần/không thuần, bậc 2 đặc trưng, phân tuyến tính)
│   ├── fastseq-diff.sty                   # [L4] \SeqDiff (tam giác sai phân & nội suy Newton) & \SeqTransform (chẵn/lẻ/dịch/ghép)
│   ├── fastseq-limit.sty                  # [L3-L4] \SeqLimit (6 dạng THPT: phân thức, liên hợp, mũ, tổng, kẹp, Weierstrass + N_0)
│   ├── fastseq-induction.sty              # [L4] \SeqInduction (tổng, chia hết, bất đẳng thức, quy nạp mạnh)
│   ├── fastseq-finance.sty                # [L3-L4] 6 lệnh \Fin* (Simple, Compound, Savings, Loan, Annuity, Compare + giải ngược)
│   └── fastseq-access.sty                 # [L5] \SeqVal (expandable), \SeqPrint, \SeqGet & Data Contract v3
├── drivers/
│   ├── fastseq-table-driver.sty           # [L6] 6 lệnh in bảng, tam giác sai phân, lịch trả nợ & lời giải tự luận SGK
│   ├── fastseq-exam.sty                   # [L6] 3 lệnh khảo thí THPT 2025+ (True/False 4 mức & ShortAnswer <= 4 ô)
│   ├── fastseq-tikz-themes.code.tex       # [L6] 5 Preset Theme (hỗ trợ bg=, dark-theme=, handwriting) & 11 màu RGB
│   └── fastseq-tikz-driver.sty            # [L6] Z-Order 5 lớp, Smart Context, Auto-Scaling & 10 lệnh TikZ
├── tests/                                 # 28 bộ kiểm thử tự động (T-01 -> T-28) chạy qua l3build
├── examples/                              # 4 kịch bản MWE chuẩn (3.1 -> 3.4) & showcase đa phong cách
└── qa/                                    # Runner đa engine (pdfLaTeX, XeLaTeX, LuaLaTeX) & lint_dag.py
```

### 1.2. Ma trận Kiểm soát Độ phủ $100\%$ (`40 / 40` Lệnh Công khai)

| Nhóm | Số lệnh | Danh sách Lệnh | Module Nguồn | Sprint |
| :--- | :---: | :--- | :--- | :---: |
| **1. Cấp số & Tổng** | 6 | `\SeqAP`, `\SeqGP`, `\SeqCheck`, `\SeqRepeatDecimal`, `\SeqFindIndex`, `\SeqSum` | `prog`, `sum` | Sprint 2 |
| **2. Dãy, Truy hồi, Giới hạn & Quy nạp** | 6 | `\SeqFormula`, `\SeqRecurrence`, `\SeqDiff`, `\SeqTransform`, `\SeqLimit`, `\SeqInduction` | `general`, `recurrence`, `diff`, `limit`, `induction` | Sprint 3 |
| **3. Tài chính CĐ 12.3** | 6 | `\FinSimple`, `\FinCompound`, `\FinSavings`, `\FinLoan`, `\FinAnnuity`, `\FinCompare` | `finance` | Sprint 4 |
| **4. Truy xuất** | 3 | `\SeqVal`, `\SeqPrint`, `\SeqGet` | `access` | Sprint 1 |
| **5. Sư phạm & Đề thi** | 9 | `\SeqPrintTermsTable`, `\SeqExplainProgression`, `\SeqExplainLimit`, `\SeqPrintInduction`, `\FinPrintSchedule`, `\FinExplainPlan`, `\SeqBuildTrueFalse`, `\SeqPrintTrueFalseItems`, `\SeqFormatShortAnswer` | `table-driver`, `exam` | Sprint 5 |
| **6. Đồ họa TikZ** | 10 | `\SeqTikzSet`, `\SeqTikzDefineStyle`, `\SeqTikzPlot`, `\SeqTikzCobweb`, `\SeqTikzPartialSums`, `\SeqTikzGeometric`, `\FinTikzCashFlow`, `\FinTikzBreakdown`, `\FinTikzCompare`, `\SeqTikzExportCoords` | `tikz-themes`, `tikz-driver` | Sprint 6 |
| **TỔNG CỘNG** | **40** | **100% bám sát SSOT `design_07_2026-11-22_api_fastseq_v3_master.md`** | **17 tệp nguồn** | **6 Sprint** |

---

<a id="phan-2"></a>
## Phần 2: Phase 1 — Hạ tầng Số học `BigInt`/`BigRat`/`Surd`/`QuadRad`, Parser & Store (`L0`–`L2`, `L5`)

### Task 1.1 — Kernel Số học Chính xác (`src/fastseq-kernel.sty`)
* **`BigInt` cơ số $10^4$:** Lưu `{<sign>}{<c_k>,...,<c_0>}`, hỗ trợ `+`, `-`, `*`, `divmod`, `gcd`, `cmp` và lũy thừa nhị phân `\fastseq_bigint_pow:nn` ($O(\log n)$) không tràn với $2^{64}-1$ hay $50!$.
* **`BigRat` (`p/q` tối giản):** Rút gọn chéo trước nhân, rút gọn mẫu qua GCD trước cộng; hỗ trợ lũy thừa nguyên (cả mũ âm khi $p \ne 0$) và bộ làm tròn tiền tệ / thập phân chính xác trên số nguyên lớn **Half-Away-From-Zero** (`\fastseq_rat_round:nnN`), chuẩn hóa `-0` $\to$ `0`.
* **`Surd` & `QuadRad`:**
  * `QuadRad` lưu `{<a_rat>}{<b_rat>}{<d_int>}` biểu diễn $a + b\sqrt{d}$ ($d$ square-free) để giải chính xác nghiệm phương trình bậc 2 trong `\SeqCheck` (tìm $m$ lập CSC/CSN), nghiệm đặc trưng truy hồi bậc 2 (Fibonacci: $\frac{1 \pm \sqrt{5}}{2}$) và điểm bất động phân tuyến tính.
  * Hàm phân tích thừa số chính phương cho tích $\le 10^{12}$ (vượt ngưỡng fallback an toàn sang thập phân `l3fp`).
* **PRNG & 20 thông báo `l3msg`:** LCG MINSTD đồng nhất 3 engine cho `\SeqBuildTrueFalse`; đăng ký trọn bộ 20 mã lỗi `l3msg` chuẩn hóa.

### Task 1.2 — Parser & Dual-Entry `l3keys` Dispatcher (`src/fastseq-parser.sty`)
* **Dual-Entry Dispatcher (`\fastseq_dispatch_target_keys:nnnN`):** Thống nhất 2 dạng gọi `\Cmd{id}[keys]` và `\Cmd[id=id, keys]`; phát lỗi `conflicting-id` nếu trùng đích; xác thực regex `[A-Za-z][A-Za-z0-9_-]*` và chặn 8 từ khóa cấm.
* **5 Bộ Parser Chuyên biệt:**
  1. *Parser biểu thức đại số $f(n)$ & truy hồi:* Chuyển biểu thức infix (`(3*n-2)/(n+1)`, `sqrt(n^2+4*n)-n`, `2*3^n`, `(-1)^n/n`, `u_{n+1} + u_n`) thành AST lưu gọn trong `tl` để đánh giá chính xác trên `BigRat` hoặc `l3fp` và nhận diện dạng đại số.
  2. *Parser `given={...}` cho CSC/CSN:* Tách 2 đẳng thức tuyến tính theo $(u_1, d)$ (CSC) hoặc theo $u_1 q^{k-1}$ (CSN).
  3. *Parser số thập phân tuần hoàn:* Tách phần nguyên $I$, phần thập phân không tuần hoàn $A$ (độ dài $l_1$), và phần chu kỳ $B$ trong `(...)` (độ dài $l_2$), hỗ trợ cả dấu `,` và `.`.
  4. *Parser điều kiện `cond={u_n >= M}` / `{S_n = M}`:* Tách vế trái (`u_n` | `S_n`), toán tử quan hệ (`=`, `<`, `<=`, `>`, `>=`) và giá trị đích `BigRat`.
  5. *Parser tiền tệ & lãi suất:* Nhận số nguyên lớn, ký hiệu khoa học (`1e8`, `1.2e8`), phần trăm (`0.75%` $\to \frac{3}{400}$) và phân số.

### Task 1.3 — Store Nguyên tử, Lazy Cache & Bộ Ba Truy xuất (`fastseq-store.sty`, `fastseq-access.sty`)
* **Store (`Fail-Before-Commit`):** Mở vùng nháp `\l__fastseq_scratch_prop`, chỉ `commit` khi không có lỗi, gắn `schema_version=3` và `internal_uid`.
* **Bộ Ba Truy xuất:**
  * `\SeqVal`: `\NewExpandableDocumentCommand` tra cứu $O(1)$ trực tiếp không làm ấm Lazy Cache (trả `na` khi thiếu).
  * `\SeqPrint`: Tự kích hoạt nhóm lazy cần thiết, hỗ trợ `auto`, `frac`, `dec`, `surd`, `money` (tự động chèn dấu chấm ngăn hàng nghìn chuẩn VN), `percent`, `list`, `raw` và `unit-scale`.
  * `\SeqGet`: Gán cục bộ vào macro đích; bảo vệ 15 tên macro hệ thống (`def`, `edef`, `gdef`, `xdef`, `let`, `box`, `begin`, `end`, `document`, `section`, `SeqVal`, `SeqPrint`, `SeqGet`, `SeqAP`, `SeqFormatShortAnswer`).

---

<a id="phan-3"></a>
## Phần 3: Phase 2 — Cấp số, Kiểm định Tham số, Tổng & Dãy số / Truy hồi / Giới hạn / Quy nạp (`L3`–`L4` Phần A)

### Task 2.1 — Bộ Giải Cấp số & Tìm Tham số (`src/fastseq-prog.sty`)
* **`\SeqAP`:**
  * Từ `given={eq1, eq2}`: quy mọi $u_k = u_1 + (k-1)d$ và $S_m = m u_1 + \frac{m(m-1)}{2} d$, giải hệ $2 \times 2$ trên `BigRat` bằng định thức Cramer chính xác; nếu $\Delta = 0$ báo `unsolvable-system`.
  * Từ `insert=k, between={a,b}`: tính $d = \frac{b-a}{k+1}$, sinh danh sách `inserted_terms` $= \{a+d, \dots, a+kd\}$.
* **`\SeqGP`:**
  * Từ `given={u_k=A, u_m=B}`: tính $q^{m-k} = B/A$; nếu $m-k$ chẵn và $B/A < 0$ báo `unsolvable-system`; nếu $m-k$ chẵn và $B/A > 0$ lấy căn chính xác trên `BigRat`/`QuadRad` theo dấu `sign=positive|negative`.
  * Nếu $|q| < 1$: bật `is_convergent=true`, tính `infinite_sum` $= \frac{u_1}{1-q}$ và `bouncing_distance` $= u_1 \frac{1+q}{1-q}$ (cho mô hình quả bóng nảy!).
* **`\SeqCheck`:**
  * Không có `param`: kiểm tra hiệu liên tiếp (CSC) và tỉ số liên tiếp (CSN) trên `BigRat`; ghi `first_fail_index` nếu không thỏa.
  * Có `param=m`: rút gọn phương trình $u_1(m) + u_3(m) - 2u_2(m) = 0$ (CSC) hoặc $u_1(m)u_3(m) - u_2(m)^2 = 0$ (CSN) thành đa thức bậc $\le 2$ theo $m$, giải chính xác trên `BigRat`/`QuadRad` và loại các nghiệm làm $q=0$ nếu là CSN (khi cần).
* **`\SeqRepeatDecimal`:** Áp dụng trực tiếp $u_1 = \frac{B}{10^{l_1+l_2}}, q = \frac{1}{10^{l_2}}$, tính tổng $I + \frac{A}{10^{l_1}} + \frac{u_1}{1-q}$ rút gọn tối giản trên `BigRat`.

### Task 2.2 — Tìm Chỉ số Ngược & Tổng Rút gọn (`src/fastseq-sum.sty`)
* **`\SeqFindIndex`:**
  * Với CSC: $u_n = M$ giải phương trình bậc 1 trên `BigRat`; $S_n \ge M$ giải bất phương trình bậc 2 theo $n$ bằng $\Delta$ chính xác.
  * Với CSN: giải logarit trên `l3fp` kết hợp xác minh trực tiếp tại $\lfloor n \rfloor, \lceil n \rceil$ trên `BigRat` để đảm bảo $100\%$ không sai lệch biên.
  * Với dãy tổng quát/truy hồi: lặp có chặn `max-n` kiểm tra từng bước.
* **`\SeqSum`:** Tính tổng số chính xác trên `BigRat`; khi `closed-form=true`, chạy bộ khớp mẫu nhận diện: (a) đa thức bậc $\le 3$ (Faulhaber); (b) phân thức tách sai phân $\frac{c}{(ak+b)(ak+b+ra)}$; (c) tích $(ak+b)q^k$ (nhân $1-q$); xuất cả giá trị số lẫn chuỗi LaTeX công thức $S_n$.

### Task 2.3 — Dãy Tổng quát, Truy hồi, Sai phân & Biến đổi (`general`, `recurrence`, `diff`)
* **`\SeqFormula`:** Đánh giá chính xác $u_1 \dots u_N$; khảo sát tính đơn điệu bằng cách kiểm tra dấu $u_{n+1} - u_n$ đại số (cho phân thức bậc 1/1 dạng $\frac{an+b}{cn+d}$: dấu quyết định bởi $ad - bc$!) kết hợp kiểm tra mẫu trên $n=1\dots 30$ và điểm tiệm cận; tìm cận dưới `lower_bound` và cận trên `upper_bound`.
* **`\SeqRecurrence`:** Cài đặt 4 nhánh giải công thức kín:
  1. $u_{n+1} = p u_n + r$ và $p u_n + an + b$ / $p u_n + c \alpha^n$ (hệ số bất định trên `BigRat`).
  2. $u_{n+2} = p u_{n+1} + q u_n$ (phương trình $\lambda^2 - p\lambda - q = 0$ trên `BigRat`/`QuadRad`, giải hệ 2 ẩn tìm $A, B$ từ $u_1, u_2$).
  3. Phân tuyến tính $u_{n+1} = \frac{au_n+b}{cu_n+d}$ (giải điểm bất động $\alpha, \beta$, đưa về CSN/CSC phụ).
  4. Tổng quát $u_{n+1} = f(u_n)$: lặp chính xác + lưu điểm bất động cho Cobweb.
* **`\SeqDiff`:** Dựng tam giác sai phân bậc $1 \dots \texttt{max-order}$ trên `BigRat`; nếu hàng bậc $r$ có toàn bộ phần tử bằng hằng số $C \ne 0$, xây dựng trực tiếp đa thức Newton:
  $$u_n = \sum_{j=0}^{r} \Delta^j u_{n_0} \binom{n - n_0}{j}$$
  và rút gọn thành dạng chuẩn $c_r n^r + \dots + c_0$.
* **`\SeqTransform`:** Tạo đối tượng `transform` ánh xạ động `term.<n>` từ dãy gốc (`subseq-even`: $u_{2n}$, `subseq-odd`: $u_{2n-1}$, `shift`: $u_{n+k}$, `partial-sums`: $S_n$, `diff`: $u_{n+1}-u_n$, `combine`: biểu thức 2 dãy).

### Task 2.4 — Bộ giải Giới hạn 6 Dạng & Quy nạp 10.1 (`limit`, `induction`)
* **`\SeqLimit`:** Cài đặt bộ phân loại `limit_form` gồm 6 nhánh:
  1. `rational`: so sánh bậc tử $p$ và bậc mẫu $q$ ($\deg P < \deg Q \to 0$; $\deg P = \deg Q \to \frac{a_p}{b_q}$; $\deg P > \deg Q \to \pm\infty$).
  2. `radical-conjugate`: nhận diện $\sqrt{an^2+bn+c} - \sqrt{an^2+dn+e}$ hoặc $\sqrt{an^2+bn+c} - \sqrt{a}n \to \frac{b-d}{2\sqrt{a}}$.
  3. `exponential`: chia tử mẫu cho cơ số $M = \max_i |\alpha_i|$.
  4. `telescoping-sum`: ủy quyền sang `\SeqSum[closed-form=true]` rồi lấy giới hạn $S_n$.
  5. `squeeze`: nhận diện $\frac{(-1)^n}{n^k}$, $\frac{\sin(\dots)}{n^k}$, $\frac{\cos(\dots)}{n^k} \to 0$.
  6. `recurrence-weierstrass`: kiểm tra đơn điệu + bị chặn, giải $L = f(L)$ thuộc miền đơn điệu.
  * Khi có `epsilon`: giải bất phương trình $|u_n - L| < \varepsilon$ (giải tích cho phân thức bậc 1/1 và CSN; quét bảo vệ kết hợp kiểm chứng cho dạng tổng quát) để xuất `n0` và `first_n_in_band = n0 + 1`.
* **`\SeqInduction`:** Kiểm tra chính xác bước cơ sở tại $n = n_0$ trên `BigRat`; với `sum`, kiểm chứng đại số $R(k) + \text{lhs}(k+1) \equiv R(k+1)$ bằng phép trừ đa thức chính xác; với `div`, xác minh hiệu $f(k+1) - \alpha f(k)$ chia hết cho `divisor`; chạy thêm kiểm chứng số từ $n_0$ đến `verify-up-to`.

---

<a id="phan-4"></a>
## Phần 4: Phase 3 — Động cơ Toán Tài chính Chuyên đề 12.3 & Bài toán Ngược (`L3`–`L4` Phần B)

### Task 3.1 — Cài đặt 6 Mô hình Tài chính (`src/fastseq-finance.sty`)
* **Quy chuẩn hóa kỳ lãi suất:** Tự động quy đổi lãi suất danh nghĩa sang lãi suất thực mỗi kỳ $r_p$ dựa trên `rate-unit` và `compounding` (`yearly`: $m=1$, `semiannual`: $m=2$, `quarterly`: $m=4$, `monthly`: $m=12$, `continuous`: dùng $e^{rt}$ trên `l3fp`).
* **Lãi đơn & Lãi kép (`\FinSimple`, `\FinCompound`):**
  * Tính `effective_rate` $= (1 + r/m)^m - 1$ (hoặc $e^r - 1$), `final_amount`, `total_interest`, và `real_value` $= A_N / (1+g)^t$ khi có `inflation`.
  * Giải ngược khi có `target`: giải $P$, $r$ hoặc $N$ (số kỳ tối thiểu làm tròn lên $\lceil N \rceil$ có xác minh lại).
* **Gửi tiết kiệm định kỳ (`\FinSavings`):**
  * Tính $S_N$ cho cả `timing=begin` ($M(1+r)\frac{(1+r)^N-1}{r} + P_0(1+r)^N$) và `timing=end` ($M\frac{(1+r)^N-1}{r} + P_0(1+r)^N$).
  * Bài toán ngược tìm số tháng $N$ (xác minh $S_{N-1} < \text{target} \le S_N$) hoặc mức gửi $M$.
* **Vay trả góp (`\FinLoan`) & Lịch trả nợ từng kỳ:**
  * `method=equal-payment`: tính khoản trả đều $X = \text{round}\left(P \frac{r(1+r)^N}{(1+r)^N - 1}\right)$; chạy vòng lặp mô phỏng $k = 1 \dots N$ tính lãi $I_k = \text{round}(B_{k-1} \cdot r)$, gốc $G_k = X - I_k$, dư cuối $B_k = B_{k-1} - G_k$. **Tại kỳ cuối $k = N$:** đặt $G_N = B_{N-1}$, $X_N = G_N + I_N$, $B_N = 0$ để tổng gốc trả khớp $100\%$ vốn vay $P$ (không sót vài đồng lẻ!).
  * `method=equal-principal`: gốc cố định $G_k = \text{round}(P/N)$ (kỳ cuối điều chỉnh phần dư), $I_k = \text{round}(B_{k-1} \cdot r)$, $X_k = G_k + I_k$.
  * Bài toán ngược khi truyền `payment=X`: kiểm tra $X > P \cdot r$ (nếu không báo `unsolvable-system` vì tiền trả không đủ trả lãi!), giải tìm số tháng $N$ trả hết nợ.
* **Quỹ rút tiền định kỳ (`\FinAnnuity`) & So sánh (`\FinCompare`):**
  * Tính số kỳ tối đa trước khi hết quỹ (khi $W > P \cdot r$), số dư sau $N$ kỳ, hoặc hiện giá $P = W \frac{1 - (1+r)^{-N}}{r}$.
  * `\FinCompare`: đối chiếu 2 đối tượng tài chính, tính `interest_diff`, `final_diff`, xác định `better_plan` (tổng lãi nhỏ hơn đối với khoản vay; số dư cuối lớn hơn đối với tiết kiệm).

---

<a id="phan-5"></a>
## Phần 5: Phase 4 — Driver Bảng biểu, Lời giải Tự luận SGK & Khảo thí THPT 2025+ (`L6 Text`)

### Task 4.1 — Sáu Lệnh Bảng & Lời giải Tự luận (`drivers/fastseq-table-driver.sty`)
* **`\SeqPrintTermsTable`:** Hỗ trợ `horizontal` (tự tách dải nếu $> 10$ cột) và `vertical`; riêng với `kind=diff`, tự dựng bảng sai phân nhiều hàng ($n, u_n, \Delta u_n, \Delta^2 u_n, \dots$) và tô đậm hàng sai phân hằng.
* **`\SeqExplainProgression`:** Sinh văn bản tiếng Việt chuẩn SGK cho 5 đối tượng: `ap`/`gp` (lập hệ 2 phương trình $\to$ tìm $u_1, d/q$ $\to$ công thức $u_n, S_n$; hoặc công thức xen $k$ số), `seq-check` (giải phương trình tìm $m$), `repeat-decimal` (tách chu kỳ CSN lùi vô hạn), `find-index` (giải tìm $n$).
* **`\SeqExplainLimit`:** Đọc `limit_form` từ `L5` để sinh lời giải khớp từng dạng (chia cho $n^k$, nhân liên hợp, chia cho cơ số lớn nhất, kẹp hai đầu, Weierstrass) + đoạn giải tìm $N_0(\varepsilon)$.
* **`\SeqPrintInduction`:** Sinh khung 3 bước mẫu mực Chuyên đề 10.1 (*Bước 1: Kiểm tra cơ sở $n = n_0$ $\to$ Bước 2: Giả thiết quy nạp $n = k$ $\to$ Bước 3: Chứng minh đúng với $n = k+1$ & Kết luận*).
* **`\FinPrintSchedule` & `\FinExplainPlan`:** Bảng 6 cột chuẩn tài chính, hỗ trợ rút gọn `rows=head-tail:4,2` chèn dòng `$\vdots$` cho khoản vay 36–360 tháng, hỗ trợ `unit-scale=1e6` và `page-breaks=true`.

### Task 4.2 — Bộ Động cơ Khảo thí THPT 2025+ (`drivers/fastseq-exam.sty`)
* **`\SeqBuildTrueFalse`:**
  * Kho ứng viên 4 mức độ (`NB`, `TH`, `VD`, `VDC`) cho cả phân hệ Dãy số (`ap`, `gp`, `formula`, `recurrence`, `limit`, `diff`) lẫn phân hệ Tài chính (`fin-compound`, `fin-savings`, `fin-loan`, `fin-compare`).
  * Kiểm chứng kép mọi biến thể đúng/sai trên số học chính xác `BigRat`, chọn tất định qua `(seed + i - 1) mod k_i`.
* **`\SeqPrintTrueFalseItems`:** Bản `student` ẩn tuyệt đối đáp án, mức độ và giải thích; hỗ trợ `1col` và `2col` (`0.47\textwidth`).
* **`\SeqFormatShortAnswer`:** Chia giá trị cho `unit-scale` (mặc định `1`, hỗ trợ `1e6`, `1e9`), làm tròn Half-Away-From-Zero trên `BigInt`, kiểm tra độ dài $\le 4$ ký tự (kể cả `-` và `,`/`.`), phát lỗi `short-answer-overflow` và giữ nguyên macro đích nếu vượt 4 ô.

---

<a id="phan-6"></a>
## Phần 6: Phase 5 — Driver Đồ họa TikZ Chuẩn Z-Order 5 Lớp & Theme 3 Tầng (`L6 Graphics`)

### Task 5.1 — Kiến trúc Theme Engine 3 Tầng & Z-Order 5 Lớp (`fastseq-tikz-themes.code.tex`, `driver.sty`)
* **Theme 3 tầng mở rộng linh hoạt:**
  * Cài đặt 5 preset (`sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`) + 11 màu RGB chuẩn.
  * Hỗ trợ khóa `bg = <color|none>` và `dark-theme = true|false` trong `\SeqTikzDefineStyle` và `\SeqTikzSet` để theme con (như `chalkboard` hay `handwriting-sketch`) ghi đè tự do nền mà không bị dính nền preset cha.
* **Z-Order 5 Lớp Bất biến & Smart Context:**
  * `Lớp 1 (Canvas/Băng ε/Vùng tô)` $\to$ `Lớp 2 (Lưới & Trục Nice Numbers)` $\to$ `Lớp 3 (Đường nối/Cột/Đường $y=L$)` $\to$ `Lớp 4 (Điểm chấm rời rạc)` $\to$ `Lớp 5 (Nhãn số liệu & Chú thích có Halo trùng bg)`.
  * Smart Context dùng `\ifpgfpicture` tự chọn `tikzpicture` vs `scope`; co giãn toàn bộ tọa độ sang `cm` trên `l3fp` trước khi phát lệnh TikZ (triệt tiêu $100\%$ lỗi tràn kích thước với số tiền hàng trăm triệu).

### Task 5.2 — Chi tiết Triển khai 8 Lệnh Vẽ Chuyên biệt
1. **`\SeqTikzPlot`:** Vẽ chấm $(n, u_n)$, đường $y=L$, băng mờ $(L-\varepsilon, L+\varepsilon)$, vạch đứng mốc $n = N_0$, đổi màu nổi bật các chấm rơi vào trong băng; hỗ trợ `step=beamer` với `\useasboundingbox` cố định (tự hạ cấp an toàn về bước cuối trên `article`).
2. **`\SeqTikzCobweb`:** Vẽ trục, đường phân giác $y=x$, đường cong $y=f(x)$ (lấy mẫu 80 điểm trên `range`), đường gấp khúc Cobweb có mũi tên `Stealth` ở giữa mỗi đoạn ngang/dọc, và chấm nổi bật điểm bất động $(L, L)$.
3. **`\SeqTikzPartialSums`:** Biểu đồ cột/bậc thang $S_1 \dots S_k$ kèm đường ngang tiệm cận $y = S_\infty$ và nhãn trên đỉnh cột không đè nét.
4. **`\SeqTikzGeometric`:**
   * `bouncing-ball`: vẽ mặt đất, đường rơi thẳng đứng $h_0$, chuỗi cung parabol nảy cao dần giảm $q h_0, q^2 h_0, \dots$ kèm mũi tên chiều chuyển động và nhãn độ cao từng đỉnh.
   * `nested-square` / `nested-triangle`: xoay góc $45^\circ$ (hình vuông) hoặc $60^\circ$ (tam giác đều) với hệ số co $\frac{\sqrt{2}}{2}$ / $\frac{1}{2}$ lặp `steps` lần, tô xen kẽ độ mờ tăng dần rất trực quan.
5. **`\FinTikzCashFlow`:** Trục thời gian $0 \dots N$ (tự rút gọn `...` ở giữa khi $N > \texttt{max-periods}$), mũi tên xuống (chi/gửi) và lên (thu/vay) có nhãn căn tránh va chạm.
6. **`\FinTikzBreakdown` & `\FinTikzCompare`:** Cột chồng Gốc + Lãi (dùng họa tiết `pattern` khi `exam-bw` để in đen trắng sắc nét), tùy chọn trục phụ bên phải vẽ đường cong dư nợ giảm dần về `0`; biểu đồ so sánh 2 đường/cột nhóm kèm chú giải gọn gàng.
7. **`\SeqTikzExportCoords`:** Xuất `\coordinate (<prefix><k>)` sau co giãn đồng bộ tuyệt đối với hình vẽ.

---

<a id="phan-7"></a>
## Phần 7: Ma trận 20 Ca Biên & Bộ 28 Kịch bản Kiểm thử Đa Engine (`qa/`)

### 7.1. Ma trận 20 Tình huống Biên Bắt buộc Kiểm soát

| # | Tình huống biên / suy biến | Tầng | Hành vi chính xác yêu cầu |
|---:|---|:---:|---|
| 1 | Tổng CSN bàn cờ vua $S_{64} = 2^{64} - 1 = 18446744073709551615$ | `L0` | `BigInt` tính chính xác từng chữ số, `0` lỗi `Arithmetic overflow`. |
| 2 | CSC/CSN truyền `given={u_3=7, u_3=8}` (hệ vô nghiệm) | `L4` | Phát lỗi `unsolvable-system`, không ghi sổ đăng ký (`Fail-Before-Commit`). |
| 3 | CSN truyền `given={u_2=4, u_4=16}` (mũ chẵn 2 dấu $q=\pm 2$) | `L4` | Chọn đúng dấu theo `sign=positive|negative`, không trả kết quả mơ hồ. |
| 4 | CSN có $|q| \ge 1$ khi hỏi `infinite_sum` | `L4` | `is_convergent=false`, `infinite_sum=na` (không tính sai $\frac{u_1}{1-q}$!). |
| 5 | `\SeqCheck` tìm $m$ cho 3 số lập CSN ra phương trình có nghiệm vô tỉ | `L4` | Xuất nghiệm chính xác dạng `QuadRad` ($a \pm b\sqrt{d}$), không xấp xỉ sai. |
| 6 | Số tuần hoàn âm hoặc có phần không tuần hoàn dài `-2,1(45)` | `L1`/`L4` | Rút gọn đúng phân số âm tối giản `BigRat`. |
| 7 | `\SeqSum` nhận cận `from > to` | `L4` | Trả tổng rỗng `0`, không lặp vô hạn. |
| 8 | Dãy truy hồi bậc 2 có nghiệm đặc trưng kép ($\Delta = 0$) | `L4` | Tự chuyển công thức kín sang dạng $(A + Bn)r^n$. |
| 9 | Dãy truy hồi phân tuyến tính có mẫu triệt tiêu tại một bước $u_k = -d/c$ | `L4` | Phát lỗi `division-by-zero` rõ ràng tại chỉ số bước $k$. |
| 10 | Giới hạn phân thức có bậc tử $>$ bậc mẫu (ví dụ $\frac{-2n^3+1}{n^2+5}$) | `L4` | Xác định đúng dấu $-\infty$ (`minus-inf`). |
| 11 | Giới hạn dãy đan dấu $(-1)^n$ hoặc $\cos(n\pi)$ | `L4` | Kết luận chính xác `limit_status=divergent`, `limit=na`. |
| 12 | Mốc $N_0(\varepsilon)$ khi $|u_n - L| < \varepsilon$ đúng ngay từ $n=1$ | `L4` | Trả `n0 = 0`, `first_n_in_band = 1`. |
| 13 | Vay trả góp với kỳ hạn lớn ($N = 360$ tháng) & làm tròn từng kỳ | `L4` | Kỳ cuối tự điều chỉnh để `row.360.end = 0`, tổng gốc trả $= P$. |
| 14 | Bài toán ngược `\FinLoan` khi mức trả $X \le P \cdot r$ (không đủ trả lãi) | `L4` | Phát lỗi `unsolvable-system`, không treo vòng lặp vô hạn. |
| 15 | `\FinSavings` bài toán ngược tại biên sát ngưỡng ($S_{19} < 100\text{tr} \le S_{20}$) | `L4` | Trả chính xác `20` tháng (không làm tròn sai xuống `19`). |
| 16 | `\SeqVal{id.khong_ton_tai}` bên trong `\edef` / `\fpeval` | `L5` | Mở rộng sạch thành `na`, không gãy biên dịch. |
| 17 | `\SeqFormatShortAnswer` với số $133.822.558$ (không chia `unit-scale`) | `L6` | Phát lỗi `short-answer-overflow`, giữ nguyên macro đích; khi đặt `unit-scale=1e6, decimals=0` trả `134`. |
| 18 | `\SeqTikzPlot` / `\FinTikzBreakdown` với dữ liệu $500.000.000$ VNĐ | `L6` | Auto-Scaling trên `l3fp` + Nice Numbers, `0` lỗi `! Dimension too large`. |
| 19 | `\SeqTikzPlot[step=beamer]` biên dịch trên `\documentclass{article}` | `L6` | Tự hạ cấp mượt về khung trạng thái cuối, `0` lỗi `\only undefined`. |
| 20 | Ghi đè `bg=fgChalkBg` trên style kế thừa `blueprint-dark` | `L6` | Nền hình và `halo` nhãn chuyển sang `fgChalkBg` đồng bộ $100\%$. |

### 7.2. Ma trận 28 Bộ Kiểm thử Tự động (`tests/T-01` $\to$ `T-28` qua `l3build`)
Chạy tự động trên **3 engine: `pdfLaTeX`, `XeLaTeX`, `LuaLaTeX`**:
* **Nhóm A — Lõi & Truy xuất (`T-01`–`T-05`):** `BigInt` ($2^{64}-1$, $50!$), `BigRat`/`Surd`/`QuadRad`, Dual-Entry `l3keys` & Atomic Commit, `\SeqVal`/`\SeqPrint`/`\SeqGet`, và `qa/lint_dag.py` (`0` vi phạm DAG).
* **Nhóm B — Cấp số & Tổng (`T-06`–`T-10`):** `\SeqAP` (hệ & xen $k$ số), `\SeqGP` (mũ chẵn 2 dấu, lùi vô hạn, `bouncing_distance`), `\SeqCheck` (tìm $m$ bậc 2), `\SeqRepeatDecimal` (`0,(36)`, `-2,1(45)`), `\SeqFindIndex` & `\SeqSum` (Faulhaber, telescoping, CSC$\times$CSN).
* **Nhóm C — Dãy số, Truy hồi, Sai phân, Giới hạn & Quy nạp (`T-11`–`T-16`):** `\SeqFormula` (đơn điệu, bị chặn), `\SeqRecurrence` (bậc 1 không thuần, Fibonacci, phân tuyến tính), `\SeqDiff` (nội suy bậc 2/3), `\SeqTransform` (chẵn/lẻ/dịch/tổng), `\SeqLimit` (đủ 6 dạng THPT + $N_0(\varepsilon)$), `\SeqInduction` (4 dạng).
* **Nhóm D — Tài chính CĐ 12.3 (`T-17`–`T-20`):** `\FinSimple` & `\FinCompound` (rời rạc, liên tục, lạm phát, giải ngược), `\FinSavings` (đầu/cuối kỳ, ngược `20` tháng), `\FinLoan` (EMI vs Gốc đều, $N=6$ & $N=360$ dư cuối $=0$), `\FinAnnuity` & `\FinCompare`.
* **Nhóm E — Sư phạm, Khảo thí 2025+ & Đồ họa TikZ (`T-21`–`T-28`):** Bảng số hạng & tam giác sai phân (`T-21`), Lời giải CSC/Giới hạn/Quy nạp/Lịch trả nợ (`T-22`), Đúng/Sai THPT 4 mức & Trả lời ngắn 4 ô (`T-23`), Z-Order 5 lớp & Theme 3 tầng với `bg=` (`T-24`), `\SeqTikzPlot` + `\SeqTikzCobweb` + `\SeqTikzPartialSums` + Beamer fallback (`T-25`), `\SeqTikzGeometric` (bóng nảy, hình vuông, tam giác) (`T-26`), `\FinTikzCashFlow` + `\FinTikzBreakdown` + `\FinTikzCompare` + `\SeqTikzExportCoords` (`T-27`), và biên dịch hoàn chỉnh **4 Kịch bản MWE Phần 3** (`T-28`).

---

<a id="phan-8"></a>
## Phần 8: Lộ trình Thực thi Theo 6 Sprint Nguyên tử & Tiêu chí Nghiệm thu (`DoD`)

### 8.1. Lộ trình 6 Sprint Nguyên tử

| Sprint | Trọng tâm kỹ thuật | Tệp sản phẩm chính | Bộ Test nghiệm thu |
| :--- | :--- | :--- | :--- |
| **Sprint 1** | **Lõi `L0`–`L2`, `L5`:** `BigInt`/`BigRat`/`Surd`/`QuadRad`, 20 `l3msg`, Dual-Entry Parser, Store Atomic Commit, `\SeqVal`/`\SeqPrint`/`\SeqGet` | `kernel`, `parser`, `store`, `access` | `T-01`–`T-05` |
| **Sprint 2** | **Cấp số & Tổng (`L4`):** `\SeqAP`, `\SeqGP`, `\SeqCheck` (tìm $m$), `\SeqRepeatDecimal`, `\SeqFindIndex`, `\SeqSum` | `prog`, `sum` | `T-06`–`T-10` |
| **Sprint 3** | **Dãy số, Truy hồi, Sai phân, Giới hạn & Quy nạp (`L3`–`L4`):** `\SeqFormula`, `\SeqRecurrence`, `\SeqDiff`, `\SeqTransform`, `\SeqLimit` (6 dạng), `\SeqInduction` | `general`, `recurrence`, `diff`, `limit`, `induction` | `T-11`–`T-16` |
| **Sprint 4** | **Toán Tài chính CĐ 12.3 (`L3`–`L4`):** 6 lệnh `\Fin*`, mô phỏng trả nợ kỳ cuối $=0$ & giải ngược $N/M/r$ | `finance` | `T-17`–`T-20` |
| **Sprint 5** | **Sư phạm SGK & Khảo thí THPT 2025+ (`L6 Text`):** 6 lệnh bảng/lời giải tiếng Việt + 3 lệnh khảo thí | `table-driver`, `exam` | `T-21`–`T-23` |
| **Sprint 6** | **Đồ họa TikZ Z-Order 5 Lớp, Theme 3 Tầng & 4 Golden MWEs (`L6 Graphics`):** 10 lệnh TikZ, 5 Preset (`bg=`, `dark-theme=`), hồi quy 3 engine | `tikz-themes`, `tikz-driver`, `examples/` | `T-24`–`T-28` (`100% PASS`) |

### 8.2. Bảng Checkpoints Nghiệm thu Cuối cùng (Definition of Done)

* [ ] **CP-01:** `100%` **40/40 lệnh công khai** và toàn bộ khóa `l3keys` khớp chính xác 1-1 với `design/design_07_2026-11-22_api_fastseq_v3_master.md`.
* [ ] **CP-02:** `qa/lint_dag.py` xác nhận `0` vi phạm phân tầng 7 lớp DAG (lõi `src/` sạch TikZ, sạch màu, sạch văn bản tiếng Việt) và `0` phụ thuộc ngoài.
* [ ] **CP-03:** `BigInt`/`BigRat`/`QuadRad` vượt qua bài test $2^{64}-1$, nghiệm $m$ bậc 2 và Fibonacci công thức Binet không lỗi tràn trên cả 3 engine.
* [ ] **CP-04:** Bộ giải giới hạn xử lý đúng đủ 6 dạng THPT (phân thức, liên hợp, mũ, tổng sai phân, kẹp, Weierstrass) và xác định chính xác mốc `first_n_in_band`.
* [ ] **CP-05:** Toàn bộ 6 lệnh tài chính CĐ 12.3 khớp từng đồng với Kịch bản 3.4 (EMI vs Gốc đều, lạm phát, gửi góp ngược `20` tháng, dư nợ kỳ cuối $= 0$).
* [ ] **CP-06:** Bộ Khảo thí THPT 2025+ tái lập $100\%$ theo `seed`, bản `student` không rò rỉ đáp án, và `\SeqFormatShortAnswer` chặn chặt chuỗi $> 4$ ký tự.
* [ ] **CP-07:** Driver TikZ tuân thủ tuyệt đối Z-Order 5 lớp (không đường nét nào cắt ngang nhãn số), hỗ trợ `bg=` trên theme con, vẽ đẹp cả `\SeqTikzGeometric` (bóng nảy, đa giác nội tiếp), `\SeqTikzCobweb`, `\FinTikzBreakdown` và Beamer không giật khung.
* [ ] **CP-08:** Toàn bộ 28 bộ test (`T-01`–`T-28`) và 4 Kịch bản MWE Phần 3 đạt **100% PASS** trên `pdfLaTeX`, `XeLaTeX` và `LuaLaTeX`, đồng bộ tài liệu `api/` và `manuals/` trước khi gắn thẻ `v3.0.0`.