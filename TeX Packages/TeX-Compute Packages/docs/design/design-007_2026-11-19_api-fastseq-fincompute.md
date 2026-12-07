# KIẾN TRÚC HỆ THỐNG & ĐẶC TẢ API: `fastSeq` / `FinCompute` (v1.0)

* **Định danh gói:** `fastseq` (lõi tính toán) · `fastseq-tikz-driver` / `fastseq-table-driver` (tầng hiển thị)
* **Phiên bản đặc tả:** v1.0 (`2026-11-19`)
* **Căn cứ chương trình:** Chương trình GDPT 2018 Môn Toán — Lớp 11 (Dãy số hữu hạn, dãy số vô hạn, dãy số tăng/giảm, dãy số bị chặn; Cấp số cộng: số hạng tổng quát $u_n$, tổng $n$ số hạng đầu $S_n$; Cấp số nhân: số hạng tổng quát $u_n$, tổng $n$ số hạng đầu $S_n$, tổng của cấp số nhân lùi vô hạn $S = \frac{u_1}{1-q}$; Giới hạn của dãy số), Chuyên đề 10.1 (*Phương pháp quy nạp toán học*), và Chuyên đề 12.3 (*Ứng dụng toán học trong một số vấn đề liên quan đến tài chính*: Lãi đơn, lãi kép, gửi tiết kiệm định kỳ, vay trả góp dư nợ giảm dần, tính ảnh hưởng của lạm phát).
* **Nguyên tắc tối thượng:**
  1. **Strict Separation of Concerns (SoC):** Lõi `fastseq` chỉ thực hiện tính toán đại số dãy số, phân tích hội tụ/đơn điệu và mô phỏng dòng tiền tài chính, đóng gói kết quả dưới dạng **Self-Contained Payload (`prop`)**. Mọi lệnh vẽ đồ thị rời rạc $(n, u_n)$ trong TikZ, biểu đồ dòng tiền (Cash Flow Timeline) hay dựng bảng lịch trả nợ ngân hàng đều nằm ở tầng Driver ngoài lõi.
  2. **Zero-Boilerplate Pedagogical API:** Cung cấp song song 2 giao diện: giao diện lập trình lõi `expl3` (`\fastseq_...`) và giao diện người dùng LaTeX2e CamelCase (`\Seq...` / `\Fin...`) không dấu `_`, không `\ExplSyntaxOn`, dùng chuỗi ID định danh đối tượng và payload.
  3. **Exact Rational & Arbitrary-Precision Arithmetic (`BigRat` + `fp`):** Mọi số hạng và tổng $S_n$ của cấp số cộng, cấp số nhân (như bài toán hạt thóc trên bàn cờ vua $2^{64}-1$) đều được tính trên **số hữu tỉ chính xác độ dài tùy ý (`BigRat`)**, không bao giờ tràn số 32-bit của TeX; đồng thời bài toán tài chính hỗ trợ làm tròn tiền tệ chuẩn xác (VNĐ, USD) theo từng kỳ thanh toán.

---

## 1. KIẾN TRÚC PHÂN TẦNG (7-LAYER DAG ARCHITECTURE)

```
 L6  ┌──────────────────────────────────────────────────────────────────────────┐
     │  User-Facing LaTeX2e API (fastseq-user.sty)                              │
     │  \SeqNewAP, \SeqNewGP, \SeqNewRecurrence, \SeqAnalyze, \SeqLimit,        │
     │  \FinCompound, \FinSavings, \FinLoan, \SeqTikzPlot, \FinPrintSchedule    │
     └────────────────────────────────────┬─────────────────────────────────────┘
 L5  ┌────────────────────────────────────▼─────────────────────────────────────┐
     │  Core.Expl3API & Core.Exporter (fastseq-api.sty / exporter.sty)          │
     │  Đóng gói 6 loại Payload chuẩn hóa (schema_version = 1)                  │
     └────────────────────────────────────┬─────────────────────────────────────┘
 L4  ┌────────────────────────────────────▼─────────────────────────────────────┐
     │  Core.Solvers.* — Các bộ giải chuyên biệt độc lập                        │
     │  AP_GP_Solver │ RecurrenceEngine │ MonotoneBounded │ FinancialCashFlow   │
     └───────┬────────────────────────────┬───────────────────────────┬─────────┘
 L3  ┌───────▼──────────┐        ┌────────▼─────────┐        ┌────────▼─────────┐
     │ Core.ClosedForm  │        │ Core.SeqLimit    │        │ Core.Amortization│
     │ (Tìm u_n, S_n    │        │ (Giới hạn dãy,   │        │ (Lịch trả nợ,    │
     │  tổng quát)      │        │  CSN lùi vô hạn) │        │  lãi thực tế)    │
     └───────┬──────────┘        └────────┬─────────┘        └────────┬─────────┘
 L2  ┌───────▼────────────────────────────▼───────────────────────────▼─────────┐
     │  Core.ObjectStore (Registry & Lazy Cache cho Sequence & FinancePlan)     │
     └────────────────────────────────────┬─────────────────────────────────────┘
 L1  ┌────────────────────────────────────▼─────────────────────────────────────┐
     │  Core.Parser (Phân tích u_n = (2n+1)/(n+3), u_{n+1} = 2u_n + 3, 6.5%/năm)│
     └────────────────────────────────────┬─────────────────────────────────────┘
 L0  ┌────────────────────────────────────▼─────────────────────────────────────┐
     │  Core.Kernel (BigInt/BigRat chống tràn 32-bit, Lũy thừa nhanh, Làm tròn) │
     └──────────────────────────────────────────────────────────────────────────┘

 Ngoài lõi (Drivers tiêu thụ Payload):
     fastseq-tikz-driver (Đồ thị điểm (n, u_n), Dòng tiền) │ fastseq-table-driver
```

---

## 2. ĐẶC TẢ CÁC MODULE LÕI (CORE MODULES)

### 2.1. `Core.Kernel` (Tầng `L0`) — Số học Lũy thừa Lớn `BigRat` & Làm tròn Tài chính

* **Vấn đề kỹ thuật:** Trong các bài toán Cấp số nhân Lớp 11 (ví dụ $u_1 = 3, q = 2$, tìm $u_{40}$ hoặc $S_{40} = 3(2^{40}-1) = 3.298.534.883.325$) và bài toán lãi kép ngân hàng trong Chuyên đề 12.3 ($P(1+r)^{360}$ cho khoản vay mua nhà 30 năm), số nguyên vượt xa $2^{31}-1$ và lũy thừa nhiều lần bằng vòng lặp thô sẽ gây tích lũy sai số.
* **Giải pháp:**
  * **Kiểu `BigRat` (`p/q`) với Lũy thừa Nhị phân (`Exponentiation by Squaring`):** Tính chính xác $(p/q)^n$ trong $O(\log n)$ bước, xuất song song chuỗi phân số tối giản `*_display` (ví dụ `\frac{1023}{512}`) và giá trị thập phân 16 chữ số `*_val`.
  * **Bộ định dạng Tiền tệ Sư phạm (`Currency Formatter`):** Tự động ngắt nhóm hàng nghìn chuẩn Việt Nam (`125.450.000` đồng hoặc `125,450,000`), hỗ trợ tùy chọn làm tròn đến hàng đơn vị đồng, hàng nghìn đồng hoặc 2 chữ số thập phân.

### 2.2. `Core.Solvers.AP_GP_Solver` & `ClosedForm` (Tầng `L3`–`L4`) — Cấp số cộng & Cấp số nhân

Phục vụ trực tiếp **Toán 11 (Cấp số cộng & Cấp số nhân)**:
* **Chế độ Khởi tạo Đa dạng (Flexible Parameter Deduction):**
  * Người dùng có thể khởi tạo Cấp số cộng (CSC) hoặc Cấp số nhân (CSN) không chỉ từ $(u_1, d)$ hay $(u_1, q)$, mà còn từ **hai số hạng bất kỳ** $(u_k, u_m)$ hoặc **hệ phương trình** (ví dụ: biết $u_3 + u_5 = 20$ và $S_6 = 57$)! Hệ thống tự động giải tìm $(u_1, d)$ hoặc $(u_1, q)$ trên trường số hữu tỉ `BigRat`.
* **Tính toán Toàn diện:**
  * Công thức số hạng tổng quát $u_n$ dưới dạng biểu thức đại số rút gọn theo $n$ (ví dụ: $u_n = 3n - 2$ hoặc $u_n = 2 \cdot 3^{n-1}$).
  * Giá trị chính xác của số hạng thứ $k$ bất kỳ ($u_k$) và tổng $k$ số hạng đầu tiên ($S_k$).
  * **Bài toán Ngược (Inverse Index Lookup):** Cho giá trị $M$, tự động giải tìm chỉ số $n$ sao cho $u_n = M$ hoặc $S_n = M$ (kiểm tra xem $M$ có phải là một số hạng của dãy hay không, xuất lời giải tìm $n$ chi tiết).
  * **Tổng Cấp số nhân lùi vô hạn:** Khi $\vert{}q\vert{} < 1$, tự động tính chính xác $S = \frac{u_1}{1 - q}$ dạng phân số tối giản (ứng dụng đổi số thập phân vô hạn tuần hoàn như $0,(36) = \frac{4}{11}$ ra phân số!).

### 2.3. `Core.Solvers.RecurrenceEngine` & `MonotoneBounded` (Tầng `L4`) — Dãy Truy hồi & Khảo sát Dãy số

Phục vụ trực tiếp **Toán 11 (Dãy số, Tính đơn điệu, Bị chặn, Giới hạn dãy số)** và **Chuyên đề 10.1 (Quy nạp toán học)**:
* **Động cơ Dãy số Tổng quát & Truy hồi (`Recurrence Engine`):**
  * Hỗ trợ 3 cách cho dãy số trong chương trình:
    1. **Công thức tổng quát:** $u_n = \frac{2n - 1}{n + 2}$.
    2. **Hệ thức truy hồi tuyến tính bậc 1:** $u_1 = a,\; u_{n+1} = p u_n + r$ (tự động tìm luôn công thức số hạng tổng quát $u_n$ bằng phương pháp dãy phụ!).
    3. **Hệ thức truy hồi tuyến tính bậc 2:** $u_1 = a,\; u_2 = b,\; u_{n+2} = p u_{n+1} + q u_n$ (ví dụ dãy Fibonacci).
* **Khảo sát Tính đơn điệu, Bị chặn & Giới hạn (`Monotone, Bounded & Limit Analyzer`):**
  * Kiểm tra và kết luận tính đơn điệu: `increasing` (tăng), `decreasing` (giảm), `constant` (không đổi), hoặc `non_monotone` (đan dấu / không đơn điệu).
  * Xác định cận dưới $m$ và cận trên $M$ ($m \le u_n \le M$), kết luận tính bị chặn (`bounded`, `bounded_below`, `bounded_above`, `unbounded`).
  * Tính giới hạn $\lim_{n \to +\infty} u_n$ (hữu hạn $L$, $+\infty$, $-\infty$, hoặc không tồn tại) và tìm chỉ số $N_0$ nhỏ nhất sao cho $\vert{}u_n - L\vert{} < \varepsilon$ với mọi $n > N_0$ (minh họa trực quan định nghĩa giới hạn dãy số!).

### 2.4. `Core.Solvers.FinancialCashFlow` (Tầng `L4`) — Toán Tài chính Chuyên đề 12.3

Phục vụ trực tiếp **Chuyên đề 12.3 (Ứng dụng toán học trong tài chính, lãi suất, vay nợ và lạm phát)**:
* **4 Mô hình Tài chính Thực tiễn Chuẩn:**
  1. **Lãi đơn & Lãi kép (`Compound Interest`):** Vốn gốc $P$, lãi suất $r$ theo kỳ ghép lãi (`yearly` / `quarterly` / `monthly`), số kỳ $N$: tính số tiền nhận được $A_N = P(1+r)^N$, tổng tiền lãi, và **giá trị thực tế sau khi trừ lạm phát** $g$:
     $$A_{\text{real}} = \frac{P(1+r)^N}{(1+g)^N}$$
  2. **Gửi tiết kiệm định kỳ / Tích lũy đầu kỳ hoặc cuối kỳ (`Annuity Savings`):** Mỗi tháng/kỳ gửi đều đặn số tiền $M$, tính tổng số dư sau $N$ kỳ $S_N = M(1+r)\frac{(1+r)^N - 1}{r}$ và bài toán ngược: *"Cần gửi mỗi tháng bao nhiêu tiền để sau $N$ năm có được số tiền $S$?"*.
  3. **Vay trả góp đều hàng tháng (`Equal-Payment Loan / EMI`):** Vay vốn $P$, lãi suất $r$/kỳ, trả đều số tiền $X = P \frac{r(1+r)^N}{(1+r)^N - 1}$ mỗi kỳ; xuất **bảng lịch trả nợ chi tiết từng kỳ** gồm: Số dư đầu kỳ, Tiền lãi phải trả, Tiền gốc trả được, Tổng trả kỳ đó, và Số dư cuối kỳ.
  4. **Vay trả gốc đều — Lãi giảm dần (`Equal-Principal Loan`):** Mỗi kỳ trả gốc cố định $P/N$ cộng lãi tính trên dư nợ thực tế đầu kỳ.

---

## 3. DANH MỤC PAYLOAD CONTRACTS (`schema_version = 1`)

Mọi payload đều là một `prop` tự chứa, tuân thủ nghiêm ngặt quy ước dữ liệu thuần túy:

| Tên Payload (`schema`) | Nguồn sinh | Các trường dữ liệu cốt lõi |
| :--- | :--- | :--- |
| **`seq_progression`** | `\SeqAnalyze` (CSC/CSN) | `prog_type` (`AP` \| `GP`), `u1_val`, `u1_display`, `step_val`, `step_display` ($d$ hoặc $q$), `general_term_tex`, `sum_formula_tex`, `is_infinite_convergent`, `infinite_sum_display`, `terms` (danh sách `{n, val, display, partial_sum_display}`). |
| **`seq_general`** | `\SeqAnalyze` (Tổng quát/Truy hồi) | `monotonicity` (`increasing` \| `decreasing` \| `non_monotone`), `boundedness` (`bounded` \| `bounded_below` \| `bounded_above` \| `unbounded`), `lower_bound`, `upper_bound`, `limit_status` (`finite` \| `plus_inf` \| `minus_inf` \| `divergent`), `limit_display`, `limit_val`, `closed_form_tex`, `terms` (`{n, val, display}`). |
| **`seq_lookup`** | `\SeqFindIndex` | `target_type` (`term` \| `sum`), `target_display`, `found` (`true` \| `false`), `index_n`, `solution_steps_tex`. |
| **`fin_summary`** | `\FinCompound` / `\FinSavings` / `\FinLoan` | `plan_type`, `principal_display`, `rate_per_period_tex`, `periods`, `periodic_payment_display`, `final_amount_display`, `total_interest_display`, `real_value_after_inflation_display`, `schedule` (danh sách `{period, begin_bal, interest, principal_paid, payment, end_bal}`). |

---

## 4. HỆ THỐNG API ĐỀ XUẤT (CHUẨN SƯ PHẠM & THÂN THIỆN NGƯỜI DÙNG)

Thiết kế API tuân thủ 2 tầng đồng bộ:
* **Tầng 1 (User-Facing LaTeX2e API — Dùng trực tiếp trong `\begin{document}`):** Tên lệnh CamelCase rõ nghĩa (`\Seq...` / `\Fin...`), không dấu `_`, không cần `\ExplSyntaxOn`.
* **Tầng 2 (Core `expl3` API — Dùng cho nhà phát triển gói):** Tên lệnh chuẩn `\fastseq_<module>_<action>:<spec>`.

### 4.1. Nhóm Lệnh 1: Cấp số cộng & Cấp số nhân (Lớp 11)

#### 1. Khai báo Cấp số cộng (`\SeqNewAP`) & Cấp số nhân (`\SeqNewGP`):
* **Cú pháp người dùng (Hỗ trợ cả khởi tạo trực tiếp lẫn suy luận từ 2 dữ kiện):**
  ```latex
  % Cách 1: Cho biết u1 và công sai d (hoặc công bội q)
  \SeqNewAP[u1 = 3, d = -2]{csc1}
  \SeqNewGP[u1 = 4, q = 1/3]{csn1}

  % Cách 2: Cho biết hai số hạng bất kỳ (tự động giải tìm u1 và d/q!)
  \SeqNewAP[given = { u_3 = 7, u_8 = 22 }]{csc2}
  \SeqNewGP[given = { u_2 = 6, u_5 = 48 }]{csn2}
  ```
* **Cú pháp `expl3`:** `\fastseq_ap_new:nn { <id> } { <keys> }` và `\fastseq_gp_new:nn { <id> } { <keys> }`

#### 2. Phân tích & Truy xuất Giá trị Chính xác:
* `\SeqAnalyze[terms = 8]{<seq-id>}{<payload-id>}`: Tính 8 số hạng đầu, tổng riêng phần, công thức tổng quát và tổng vô hạn (nếu $\vert{}q\vert{} < 1$).
* **Các lệnh trích xuất trực tiếp (Inline Accessors):**
  * `\SeqGetTerm{<seq-id>}{<n>}[\macro]`: In chính xác số hạng $u_n$ dạng phân số/số nguyên (ví dụ `\SeqGetTerm{csn1}{5}` $\rightarrow$ `\frac{4}{81}`).
  * `\SeqGetSum{<seq-id>}{<n>}[\macro]`: In chính xác tổng $S_n = u_1 + u_2 + \dots + u_n$.
  * `\SeqGetInfiniteSum{<seq-id>}[\macro]`: In tổng của cấp số nhân lùi vô hạn $S = \frac{u_1}{1-q}$ (ví dụ `\SeqGetInfiniteSum{csn1}` $\rightarrow$ `6`).
  * `\SeqGetGeneralFormula{<payload-id>}[\macro]`: In công thức số hạng tổng quát rút gọn, ví dụ `u_n = 3n - 2`.
  * `\SeqFindIndex[target = term | sum]{<seq-id>}{<value>}{<lookup-payload-id>}`: Tìm chỉ số $n$ thỏa mãn $u_n = \text{value}$ hoặc $S_n = \text{value}$.

### 4.2. Nhóm Lệnh 2: Dãy số Tổng quát, Truy hồi & Giới hạn Dãy số (Lớp 11)

#### 1. Khai báo dãy số cho bởi công thức tổng quát hoặc hệ thức truy hồi:
* **Công thức tổng quát (`\SeqNewFormula`):**
  ```latex
  \SeqNewFormula[var = n]{day1}{ (2n - 1)/(n + 3) }
  ```
* **Hệ thức truy hồi (`\SeqNewRecurrence`):**
  ```latex
  % Truy hồi bậc 1: u_1 = 2, u_{n+1} = 3u_n - 4
  \SeqNewRecurrence[init = {2}]{dayTruyHoi}{ 3*u_{n} - 4 }

  % Truy hồi bậc 2 (Fibonacci): u_1 = 1, u_2 = 1, u_{n+2} = u_{n+1} + u_n
  \SeqNewRecurrence[init = {1, 1}]{fibo}{ u_{n+1} + u_{n} }
  ```
* **Phân tích khảo sát dãy số (`\SeqAnalyze`):**
  * `\SeqGetMonotone{<payload-id>}[\macro]`: Trả về nhận xét tiếng Việt (*"Dãy số tăng"*, *"Dãy số giảm"*, hoặc *"Dãy số không đơn điệu"*).
  * `\SeqGetBounded{<payload-id>}[\macro]`: Trả về nhận xét tính bị chặn (*"Dãy số bị chặn trên và bị chặn dưới"*).
  * `\SeqGetLimit{<payload-id>}[\macro]`: In kết quả giới hạn $\lim_{n \to +\infty} u_n$ dạng phân số/vô cực chính xác (ví dụ `2`).
  * `\SeqPrintTermsTable[count = 6]{<payload-id>}`: In bảng liệt kê giá trị $n$ và $u_n$ cho 6 số hạng đầu.

### 4.3. Nhóm Lệnh 3: Toán Tài chính — Lãi kép, Gửi góp & Trả góp (Chuyên đề 12.3)

#### 1. Bài toán Lãi kép & Lạm phát (`\FinCompound`):
* **Cú pháp người dùng:**
  ```latex
  \FinCompound[
    principal = 100000000,       % Vốn gốc 100 triệu đồng
    rate = 6.8%,                 % Lãi suất 6.8%/năm
    compounding = yearly,        % yearly | quarterly | monthly
    years = 5,                   % Thời gian gửi 5 năm
    inflation = 3.2%             % (Tùy chọn) Tỉ lệ lạm phát để tính sức mua thực tế
  ]{<fin-payload-id>}
  ```

#### 2. Bài toán Gửi tiết kiệm định kỳ hàng tháng (`\FinSavings`):
* **Cú pháp người dùng:**
  ```latex
  \FinSavings[
    deposit = 5000000,           % Gửi đều 5 triệu/tháng
    rate = 0.5%,                 % Lãi suất 0.5%/tháng (hoặc 6%/năm với rate-unit = yearly)
    months = 36,                 % Kỳ hạn 36 tháng
    timing = begin               % begin (đầu kỳ - chuẩn SGK VN) | end (cuối kỳ)
  ]{<fin-payload-id>}
  ```

#### 3. Bài toán Vay trả góp ngân hàng (`\FinLoan`):
* **Cú pháp người dùng:**
  ```latex
  \FinLoan[
    principal = 500000000,       % Vay 500 triệu đồng
    rate = 0.8%,                 % Lãi suất 0.8%/tháng
    months = 12,                 % Thời hạn vay 12 tháng
    method = equal-payment       % equal-payment (trả đều hàng tháng) | equal-principal (gốc đều)
  ]{<loan-payload-id>}
  ```
* **Các lệnh trích xuất & bảng lịch trả nợ:**
  * `\FinGetFinalAmount{<fin-payload-id>}[\macro]`: Tổng số tiền nhận được cuối kỳ (đã định dạng dấu chấm phân cách hàng nghìn).
  * `\FinGetPayment{<loan-payload-id>}[\macro]`: Số tiền phải trả cố định mỗi tháng.
  * `\FinGetTotalInterest{<fin-payload-id>}[\macro]`: Tổng tiền lãi sinh ra hoặc phải trả.
  * `\FinGetRealValue{<fin-payload-id>}[\macro]`: Giá trị thực tế quy đổi sau khi tính đến lạm phát.
  * `\FinPrintSchedule[max-rows = 12]{<loan-payload-id>}`: Tự động xuất **Bảng kê chi tiết dòng tiền / Lịch trả nợ ngân hàng từng kỳ** chuẩn Chuyên đề 12.3.

### 4.4. Nhóm Lệnh 4: Driver Vẽ Biểu Đồ Dãy Số & Dòng Tiền TikZ (`fastseq-tikz-driver.sty`)

#### 1. Vẽ Đồ thị Chấm Rời Rạc $(n, u_n)$ Minh họa Hội tụ Dãy số (`\SeqTikzPlot`):
* **Cú pháp:**
  ```latex
  \SeqTikzPlot[
    width = 6.8cm, height = 4.5cm,
    count = 12,                  % Số lượng điểm (n, u_n) hiển thị trên đồ thị
    show-limit-line = true,      % Kẻ đường tiệm cận ngang nét đứt màu cnWarn tại y = L
    show-epsilon-band = 0.15,    % (Tùy chọn) Tô dải băng (L - \varepsilon, L + \varepsilon) minh họa định nghĩa giới hạn!
    connect-dots = false         % Nối mờ các điểm rời rạc hoặc giữ chấm tròn độc lập
  ]{<seq-payload-id>}
  ```

#### 2. Vẽ Sơ đồ Trục Thời gian Dòng tiền Tài chính (`\FinTikzCashFlow`):
* **Cú pháp:**
  ```latex
  \FinTikzCashFlow[
    width = 9.0cm,
    show-periods = 6             % Hiển thị mốc kỳ 0, 1, 2, ..., k và mũi tên dòng tiền vào/ra
  ]{<fin-payload-id>}
  ```

---

## 5. VÍ DỤ THỰC TẾ MINH HỌA SỨC MẠNH API (END-TO-END WORKFLOW)

Dưới đây là 2 bài toán thực chiến (Khảo sát dãy số & Giới hạn Lớp 11 + Bài toán Vay trả góp Chuyên đề 12.3) được giải và vẽ hình hoàn toàn tự động:

```latex
\documentclass{article}
\usepackage{cornellnote}
\usepackage{fastseq}
\usepackage{fastseq-tikz-driver}
\usepackage{fastseq-table-driver}

\begin{document}

% === VÍ DỤ 1: DÃY SỐ & GIỚI HẠN (TOÁN 11) ===
\SeqNewFormula[var = n]{daySoA}{ (3n - 2)/(n + 1) }
\SeqAnalyze[terms = 10]{daySoA}{kqDayA}

\CornellGeoSplit{
  \SeqTikzPlot[
    width = 6.2cm, height = 4.2cm,
    count = 10,
    show-limit-line = true,
    show-epsilon-band = 0.4
  ]{kqDayA}
}{
  \textbf{Khảo sát dãy số $u_n = \dfrac{3n-2}{n+1}$:}
  \begin{itemize}
    \item Tính đơn điệu: \textbf{\SeqGetMonotone{kqDayA}}.
    \item Tính bị chặn: \textbf{\SeqGetBounded{kqDayA}}.
    \item Giới hạn của dãy số: $\lim_{n\to+\infty} u_n = \mathbf{\SeqGetLimit{kqDayA}}$.
  \end{itemize}
}

% === VÍ DỤ 2: BÀI TOÁN VAY TRẢ GÓP (CHUYÊN ĐỀ 12.3) ===
\FinLoan[
  principal = 120000000,
  rate = 0.75%,
  months = 6,
  method = equal-payment
]{khoanVay1}

\textbf{Lịch trả nợ khoản vay 120.000.000 đồng trong 6 tháng (lãi suất $0{,}75\%$/tháng):}

Số tiền phải trả đều mỗi tháng là \textbf{\FinGetPayment{khoanVay1} đồng}; 
tổng tiền lãi phải trả là \textbf{\FinGetTotalInterest{khoanVay1} đồng}.

\FinPrintSchedule{khoanVay1}

\end{document}
```

---

## 6. LỘ TRÌNH PHÁT TRIỂN & KIỂM THỬ (`fastSeq` v1.0)

* [ ] **Giai đoạn 1 — Lõi Số học `BigRat` & Động cơ CSC / CSN (`L0`–`L4`):**
  * Cài đặt lũy thừa nhị phân trên `BigRat` (chống tràn số 32-bit), bộ giải suy luận $(u_1, d)$ hoặc $(u_1, q)$ từ 2 số hạng bất kỳ, công thức tổng $S_n$ và tổng cấp số nhân lùi vô hạn.
  * *Test:* Kiểm chứng $S_{50}$ của CSN $u_1=1, q=2$, đổi $0,(27) = \frac{3}{11}$ qua cấp số nhân lùi vô hạn, và bài toán tìm chỉ số $n$ ngược.
* [ ] **Giai đoạn 2 — Bộ giải Dãy truy hồi, Đơn điệu & Giới hạn Dãy số (`L3`–`L4`):**
  * Cài đặt tính dãy truy hồi bậc 1 và bậc 2, tự động tìm công thức tổng quát của dãy truy hồi tuyến tính bậc 1, phân tích tính tăng/giảm, bị chặn và giới hạn $\lim u_n$.
  * *Test:* Kiểm chứng trên 15 dãy số chuẩn SGK Toán 11 (dãy phân thức hữu tỉ, dãy chứa $(-1)^n$, dãy căn thức $\sqrt{n^2+n}-n$, và dãy Fibonacci).
* [ ] **Giai đoạn 3 — Động cơ Tài chính Chuyên đề 12.3 & Drivers (`L4`–`L6` + `Drivers`):**
  * Cài đặt 4 mô hình tài chính (`Compound`, `Savings`, `Loan equal-payment`, `Loan equal-principal`), quy đổi lạm phát, driver bảng lịch trả nợ (`\FinPrintSchedule`) và driver TikZ (`\SeqTikzPlot` tương thích `classicbw` của `cornellnote.sty`).