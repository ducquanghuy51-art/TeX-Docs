# KIẾN TRÚC HỆ THỐNG & ĐẶC TẢ API: `fastProb` / `ProbCompute` (v1.0)

* **Định danh gói:** `fastprob` (lõi tính toán) · `fastprob-tikz-driver` / `fastprob-table-driver` (tầng hiển thị)
* **Phiên bản đặc tả:** v1.0 (`2026-11-19`)
* **Căn cứ chương trình:** Chương trình GDPT 2018 Môn Toán — Lớp 10 (Đại số tổ hợp: Quy tắc cộng, Quy tắc nhân, Hoán vị $P_n$, Chỉnh hợp $A_n^k$, Tổ hợp $C_n^k$, Khai triển Nhị thức Newton; Xác suất cổ điển, Sơ đồ hình cây), Lớp 11 (Biến cố hợp, Biến cố giao, Biến cố độc lập, Công thức cộng & nhân xác suất), Lớp 12 (Xác suất có điều kiện $P(A\mid B)$, Công thức xác suất toàn phần, Công thức Bayes, Bảng thống kê $2 \times 2$), và Chuyên đề 12.1 (Biến ngẫu nhiên rời rạc, Kỳ vọng $E(X)$, Phương sai $V(X)$, Độ lệch chuẩn $\sigma(X)$, Phân bố Bernoulli & Phân bố Nhị thức $B(n,p)$).
* **Nguyên tắc tối thượng:**
  1. **Strict Separation of Concerns (SoC):** Lõi `fastprob` chỉ thực hiện số học tổ hợp chính xác, giải cây xác suất, tính phân bố rời rạc và xuất dữ liệu dưới dạng **Self-Contained Payload (`prop`)**. Mọi lệnh dàn trang sơ đồ cây TikZ (`Probability Tree`), biểu đồ Ven, bảng phân bố xác suất hay bảng thống kê $2\times 2$ đều nằm ở tầng Driver ngoài lõi.
  2. **Zero-Boilerplate Pedagogical API:** Cung cấp song song 2 giao diện: giao diện lập trình lõi `expl3` (`\fastprob_...`) và giao diện người dùng LaTeX2e CamelCase (`\Prob...`) không dấu `_`, không `\ExplSyntaxOn`, dùng chuỗi ID định danh đối tượng và payload.
  3. **Arbitrary-Precision BigInt & Rational Arithmetic (`BigRat`):** Khắc phục triệt để giới hạn số nguyên 32-bit ($2^{31}-1$) của TeX. Mọi giai thừa $n!$ ($n \le 200$), tổ hợp $C_n^k$, xác suất cổ điển $P(A) = \frac{n(A)}{n(\Omega)}$ và kỳ vọng $E(X)$ đều tính trên **số hữu tỉ chính xác độ dài tùy ý** (`p/q` tối giản), không bao giờ tràn số hay mất độ chính xác.

---

## 1. KIẾN TRÚC PHÂN TẦNG (7-LAYER DAG ARCHITECTURE)

```
 L6  ┌──────────────────────────────────────────────────────────────────────────┐
     │  User-Facing LaTeX2e API (fastprob-user.sty)                             │
     │  \ProbPerm, \ProbComb, \ProbNewTree, \ProbBayes, \ProbNewRV, \ProbBinom  │
     └────────────────────────────────────┬─────────────────────────────────────┘
 L5  ┌────────────────────────────────────▼─────────────────────────────────────┐
     │  Core.Expl3API & Core.Exporter (fastprob-api.sty / exporter.sty)         │
     │  Đóng gói 6 loại Payload chuẩn hóa (schema_version = 1)                  │
     └────────────────────────────────────┬─────────────────────────────────────┘
 L4  ┌────────────────────────────────────▼─────────────────────────────────────┐
     │  Core.Solvers.* — Các bộ giải chuyên biệt độc lập                        │
     │  Combinatorics │ TreeAndBayes │ Contingency2x2 │ DiscreteRV & Binomial   │
     └───────┬────────────────────────────┬───────────────────────────┬─────────┘
 L3  ┌───────▼──────────┐        ┌────────▼─────────┐        ┌────────▼─────────┐
     │ Core.NewtonBinom │        │ Core.TreeLayout  │        │ Core.Moments     │
     │ (Khai triển mũ)  │        │ (Tọa độ cây 2D)  │        │ (E(X), V(X), σ)  │
     └───────┬──────────┘        └────────┬─────────┘        └────────┬─────────┘
 L2  ┌───────▼────────────────────────────▼───────────────────────────▼─────────┐
     │  Core.ObjectStore (Registry & Lazy Cache cho Tree, Table2x2, RandomVar)  │
     └────────────────────────────────────┬─────────────────────────────────────┘
 L1  ┌────────────────────────────────────▼─────────────────────────────────────┐
     │  Core.Parser (Phân tích cây phân nhánh, xác suất phân số/thập phân)      │
     └────────────────────────────────────┬─────────────────────────────────────┘
 L0  ┌────────────────────────────────────▼─────────────────────────────────────┐
     │  Core.Kernel (BigInt: cộng/trừ/nhân/chia số nguyên lớn & BigRat p/q)     │
     └──────────────────────────────────────────────────────────────────────────┘

 Ngoài lõi (Drivers tiêu thụ Payload):
     fastprob-tikz-driver (Sơ đồ cây, Biểu đồ cột) │ fastprob-table-driver
```

---

## 2. ĐẶC TẢ CÁC MODULE LÕI (CORE MODULES)

### 2.1. `Core.Kernel` (Tầng `L0`) — Số học Số nguyên lớn `BigInt` & Phân số `BigRat`

* **Vấn đề kỹ thuật:** Trong bài toán Tổ hợp & Xác suất THPT (ví dụ chọn 5 thẻ từ bộ bài 52 lá: $C_{52}^5 = 2.598.960$, hoặc chọn 10 người từ 40 người: $C_{40}^{10} = 847.660.528$, hoặc $15! = 1.307.674.368.000$), bộ đếm nguyên chuẩn của TeX (`\int_eval:n`) sẽ **nổ lỗi `Arithmetic overflow`** ngay từ $13!$ hoặc $C_{35}^{17}$.
* **Giải pháp:**
  * **Kiểu `BigInt`:** Lưu trữ số nguyên theo từng khối (chunk) 4 chữ số thập phân (cơ số $10^4$), hỗ trợ cộng, trừ, nhân, chia lấy thương/dư và thuật toán Euclid tìm $\gcd(A, B)$ cho số có hàng trăm chữ số (hoặc tự động chuyển sang Lua `BigInt` khi biên dịch trên LuaLaTeX).
  * **Kiểu `BigRat` (`p/q`):** Lưu phân số tối giản với tử số và mẫu số là `BigInt`. Xuất song song `*_display` (phân số LaTeX `\frac{125}{396}` hoặc số nguyên) và `*_val` (giá trị thập phân làm tròn chuẩn `l3fp`).

### 2.2. `Core.Solvers.Combinatorics` & `Core.NewtonBinom` (Tầng `L3`–`L4`)

Phục vụ trực tiếp **Đại số tổ hợp (Lớp 10)** và **Chuyên đề 10.1 (Nhị thức Newton)**:
* **Các hàm tổ hợp cơ bản:** Tính chính xác $n!$, $A_n^k = \frac{n!}{(n-k)!}$, $C_n^k = \frac{n!}{k!(n-k)!}$, tổ hợp lặp $\overline{C}_n^k = C_{n+k-1}^k$, và hệ số đa thức.
* **Động cơ Khai triển Nhị thức Newton $(ax + by)^n$:**
  * Sinh toàn bộ $n + 1$ số hạng với hệ số chính xác `BigRat`, rút gọn lũy thừa của $x$ và $y$ (hỗ trợ cả số mũ phân số/âm như $\left(x^2 + \frac{2}{x}\right)^6$).
  * **Tìm số hạng chứa $x^m$ / số hạng không chứa $x$:** Tự động giải phương trình bậc nhất theo chỉ số $k$ ($0 \le k \le n, k \in \mathbb{Z}$), trả về bước lập luận tìm $k$, hệ số $C_n^k a^{n-k} b^k$ và toàn bộ số hạng đó.

### 2.3. `Core.Solvers.TreeAndBayes` & `Core.TreeLayout` (Tầng `L3`–`L4`) — Sơ đồ Cây & Công thức Bayes

Phục vụ trực tiếp **Xác suất có điều kiện, Công thức xác suất toàn phần và Công thức Bayes (Lớp 12)**:
* **Mô hình hóa Cây Xác suất Đa tầng (Multi-Stage Probability Tree):**
  * Nhận cấu trúc phân nhánh dạng lồng nhau: Tầng 1 phân hoạch không gian mẫu thành các biến cố xung khắc $A_1, A_2, \dots, A_m$ (tự động tính nhánh bù $P(\overline{A}) = 1 - P(A)$ nếu người dùng bỏ trống xác suất nhánh cuối!); Tầng 2 phân nhánh theo xác suất có điều kiện $P(B \mid A_i)$ và $P(\overline{B} \mid A_i)$.
  * **Tự động tính xác suất tại mỗi lá (Joint Probability):** $P(A_i \cap B) = P(A_i) \cdot P(B \mid A_i)$ trên phân số chính xác `BigRat`.
  * **Công thức Xác suất Toàn phần:** Tự động cộng xác suất tất cả các lá dẫn tới biến cố $B$:
    $$P(B) = \sum_{i=1}^m P(A_i) P(B \mid A_i)$$
  * **Công thức Bayes (Suy luận ngược):** Tính chính xác xác suất hậu nghiệm $P(A_k \mid B) = \frac{P(A_k) P(B \mid A_k)}{P(B)}$ kèm đầy đủ biểu thức trung gian để xuất lời giải tự động.
* **Thuật toán Dàn trang Cây 2D (`Core.TreeLayout`):**
  * Tự động tính tọa độ $(x_v, y_v)$ cho mọi nút gốc, nút trung gian và nút lá sao cho khoảng cách dọc giữa các lá đều nhau, không bao giờ xảy ra hiện tượng nhãn xác suất trên các nhánh đè lên nhau.

### 2.4. `Core.Solvers.DiscreteRV` & `Contingency2x2` (Tầng `L4`) — Biến Ngẫu Nhiên Rời Rạc & Bảng $2 \times 2$

Phục vụ trực tiếp **Lớp 12 (Bảng dữ liệu thống kê $2 \times 2$)** và **Chuyên đề 12.1 (Biến ngẫu nhiên rời rạc)**:
* **Phân tích Bảng Thống kê $2 \times 2$ (`Contingency2x2`):**
  * Nhận ma trận tần số 4 ô $(n_{AB}, n_{A\overline{B}}, n_{\overline{A}B}, n_{\overline{A}\overline{B}})$ (bài toán xét nghiệm y khoa dương tính giả/âm tính giả, kiểm tra chất lượng sản phẩm).
  * Tự động tính tổng hàng, tổng cột, cỡ mẫu $N$, toàn bộ xác suất biên $P(A), P(B)$, xác suất đồng thời $P(A \cap B)$, xác suất có điều kiện $P(A \mid B), P(B \mid A)$ và kiểm tra tính độc lập của hai biến cố ($P(A \cap B) \stackrel{?}{=} P(A)P(B)$).
* **Động cơ Biến ngẫu nhiên rời rạc $X$ & Phân bố Nhị thức $B(n, p)$:**
  * Từ bảng phân bố $\{ (x_1, p_1), \dots, (x_m, p_m) \}$ (hỗ trợ cả trường hợp có 1 xác suất khuyết $p_k$ tự động giải từ $\sum p_i = 1$) hoặc từ tham số nhị thức $(n, p)$:
  * Tính chính xác trên `BigRat`:
    * Kỳ vọng: $\mu = E(X) = \sum_{i=1}^m x_i p_i$ (và $np$ cho nhị thức).
    * Phương sai: $V(X) = \sum_{i=1}^m (x_i - \mu)^2 p_i = \sum_{i=1}^m x_i^2 p_i - \mu^2$ (và $np(1-p)$ cho nhị thức).
    * Độ lệch chuẩn: $\sigma(X) = \sqrt{V(X)}$ (xuất cả dạng căn thức rút gọn lẫn số thập phân).
    * Xác suất tích lũy: $P(X = k)$, $P(X \le k)$, $P(a \le X \le b)$.

---

## 3. DANH MỤC PAYLOAD CONTRACTS (`schema_version = 1`)

Mọi payload đều là một `prop` tự chứa, tương thích với hệ sinh thái `cornellnote` và `olympcalc`:

| Tên Payload (`schema`) | Nguồn sinh | Các trường dữ liệu cốt lõi |
| :--- | :--- | :--- |
| **`prob_tree`** | `\ProbAnalyzeTree` | `total_prob_B_val`, `total_prob_B_display`, `total_prob_notB_display`, `nodes` (`{id, level, label_tex, x_cm, y_cm}`), `edges` (`{from, to, prob_display, prob_val, is_target_B}`), `leaves` (`{id, path_labels, joint_prob_display, joint_prob_val, target_B}`). |
| **`prob_bayes`** | `\ProbBayes` | `target_event`, `condition_event`, `numerator_display`, `denominator_display`, `posterior_val`, `posterior_display`, `formula_tex` (công thức thế số đầy đủ). |
| **`prob_table2x2`** | `\ProbAnalyzeTable2x2` | `row_labels`, `col_labels`, `counts` (4 ô + tổng hàng/cột + tổng $N$), `p_A`, `p_B`, `p_AB`, `p_A_given_B`, `p_B_given_A`, `is_independent`. |
| **`prob_rv`** | `\ProbAnalyzeRV` / `\ProbBinomial` | `dist_type` (`empirical` \| `binomial`), `n`, `p_display`, `mean_val`, `mean_display`, `var_val`, `var_display`, `sd_val`, `sd_display`, `mode_vals`, `table` (`{x_display, p_val, p_display, cdf_display}`). |
| **`prob_newton`** | `\ProbNewtonExpand` | `expr_tex`, `n`, `expansion_tex` (khai triển đầy đủ), `terms` (`{k, coeff_display, power_x, term_tex}`), `found_term_tex` (khi tìm số hạng chứa $x^m$). |

---

## 4. HỆ THỐNG API ĐỀ XUẤT (CHUẨN SƯ PHẠM & THÂN THIỆN NGƯỜI DÙNG)

Thiết kế API tuân thủ 2 tầng đồng bộ:
* **Tầng 1 (User-Facing LaTeX2e API — Dùng trực tiếp trong `\begin{document}`):** Tên lệnh CamelCase rõ nghĩa (`\Prob...`), không dấu `_`, không cần `\ExplSyntaxOn`.
* **Tầng 2 (Core `expl3` API — Dùng cho nhà phát triển gói):** Tên lệnh chuẩn `\fastprob_<module>_<action>:<spec>`.

### 4.1. Nhóm Lệnh 1: Đại số Tổ hợp & Nhị thức Newton (Lớp 10 & Chuyên đề 10.1)

#### 1. Tính trực tiếp Giai thừa, Chỉnh hợp, Tổ hợp (Inline `BigInt`):
* `\ProbFact{<n>}[\macro]`: Tính chính xác $n!$ (ví dụ `\ProbFact{20}` $\rightarrow$ `2432902008176640000`).
* `\ProbPerm{<n>}{<k>}[\macro]`: Tính chính xác $A_n^k$.
* `\ProbComb{<n>}{<k>}[\macro]`: Tính chính xác $C_n^k$ (ví dụ `\ProbComb{52}{5}` $\rightarrow$ `2598960`).

#### 2. Khai triển & Tìm số hạng trong Nhị thức Newton: `\ProbNewton`
* **Cú pháp người dùng:**
  ```latex
  \ProbNewton[find-power = 4]{ (2x - 3/x^2)^7 }{<payload-id>}
  ```
* **Cú pháp `expl3`:** `\fastprob_newton_expand:nnN { <keys> } { <expr> } <prop>`
* **Các lệnh hiển thị kết quả:**
  * `\ProbPrintNewtonExpansion{<payload-id>}`: In toàn bộ khai triển $\sum_{k=0}^n C_n^k a^{n-k} b^k x^{\dots}$ đã rút gọn đẹp mắt.
  * `\ProbGetNewtonTerm{<payload-id>}[\macro]`: In số hạng thỏa mãn `find-power` (ví dụ: `-15120x^4`), hoặc báo `"Không tồn tại"` nếu $k$ không nguyên.

### 4.2. Nhóm Lệnh 2: Sơ đồ Cây Xác suất, Công thức Toàn phần & Bayes (Lớp 10–12)

#### 1. Khai báo Sơ đồ Cây Xác suất: `\ProbNewTree`
* **Cú pháp người dùng (Cú pháp lồng nhau trực quan):**
  ```latex
  \ProbNewTree[target = B]{<tree-id>}{
    { A_1 / "Lô I"  / 0.6 }{ B / 0.95 , \overline{B} / auto },
    { A_2 / "Lô II" / auto }{ B / 0.85 , \overline{B} / auto }
  }
  ```
  *(Từ khóa `auto` tự động tính xác suất phần bù $1 - \sum p_i$ trên chính xác `BigRat` — giáo viên không cần tự trừ nhẩm!)*
* **Cú pháp `expl3`:** `\fastprob_tree_new:nnn { <id> } { <keys> } { <branches_spec> }`

#### 2. Phân tích Cây, Tính Xác suất Toàn phần & Công thức Bayes:
* `\ProbAnalyzeTree{<tree-id>}{<tree-payload-id>}`: Tính xác suất mọi nhánh, mọi lá $P(A_i \cap B)$, xác suất toàn phần $P(B)$ và tọa độ dàn trang cây 2D.
* `\ProbBayes{<tree-id>}{<hypothesis: A_1>}{<evidence: B>}{<bayes-payload-id>}`: Tính xác suất hậu nghiệm $P(A_1 \mid B)$ theo công thức Bayes.
* **Các lệnh trích xuất & trình bày lời giải tự động:**
  * `\ProbGetTotalProb{<tree-payload-id>}[\macro]`: In $P(B)$ dưới dạng phân số tối giản (ví dụ `\frac{91}{100}`).
  * `\ProbGetPosterior{<bayes-payload-id>}[\macro]`: In $P(A_1 \mid B)$ (ví dụ `\frac{57}{91}`).
  * `\ProbPrintBayesFormula{<bayes-payload-id>}`: Tự động xuất công thức Bayes kèm bước thay số chi tiết chuẩn SGK Lớp 12:
    $$P(A_1 \mid B) = \frac{P(A_1)P(B \mid A_1)}{P(A_1)P(B \mid A_1) + P(A_2)P(B \mid A_2)} = \frac{0{,}6 \cdot 0{,}95}{0{,}6 \cdot 0{,}95 + 0{,}4 \cdot 0{,}85} = \frac{57}{91}$$

### 4.3. Nhóm Lệnh 3: Bảng Thống kê $2 \times 2$ & Biến Ngẫu Nhiên Rời Rạc (Lớp 12 & Chuyên đề 12.1)

#### 1. Phân tích Bảng Dữ liệu $2 \times 2$: `\ProbAnalyzeTable2x2`
* **Cú pháp người dùng:**
  ```latex
  \ProbAnalyzeTable2x2[
    row-labels = {Bệnh (A), Không bệnh (\overline{A})},
    col-labels = {Dương tính (B), Âm tính (\overline{B})}
  ]{ 38, 2 ; 12, 148 }{<table-payload-id>}
  ```
* **Các lệnh trích xuất:**
  * `\ProbGetCondProb{<table-payload-id>}{A|B}[\macro]` hoặc `{B|A}`: Trả về ngay xác suất có điều kiện từ bảng tần số (ví dụ `P(A \mid B) = \frac{38}{50} = \frac{19}{25}`).
  * `\ProbPrintTable2x2{<table-payload-id>}`: In bảng thống kê $2 \times 2$ hoàn chỉnh có thêm cột Tổng và hàng Tổng.

#### 2. Biến Ngẫu Nhiên Rời Rạc & Phân bố Nhị thức $B(n, p)$:
* **Khai báo biến ngẫu nhiên rời rạc tổng quát:**
  ```latex
  \ProbAnalyzeRV[var = X]{
    0 / 0.1,
    1 / 0.3,
    2 / auto,
    3 / 0.2
  }{<rv-payload-id>}
  ```
  *(Tự động giải $p(X=2) = 1 - (0.1 + 0.3 + 0.2) = 0.4$)*
* **Khai báo phân bố Nhị thức $X \sim B(n, p)$:**
  ```latex
  \ProbBinomial[n = 10, p = 0.25]{<binom-payload-id>}
  ```
* **Các lệnh trích xuất & hiển thị:**
  * `\ProbGetMean{<rv-payload-id>}[\macro]`: Kỳ vọng $E(X)$.
  * `\ProbGetVariance{<rv-payload-id>}[\macro]`: Phương sai $V(X)$.
  * `\ProbGetStdDev{<rv-payload-id>}[\macro]`: Độ lệch chuẩn $\sigma(X)$.
  * `\ProbGetProbAt{<rv-payload-id>}{<k-or-range>}[\macro]`: Tính $P(X = k)$ hoặc $P(2 \le X \le 5)$.
  * `\ProbPrintRVTable{<rv-payload-id>}`: Tự động dựng bảng phân bố xác suất 2 hàng ($X$ và $P(X = x_i)$) chuẩn sách giáo khoa.

### 4.4. Nhóm Lệnh 4: Driver Vẽ Sơ Đồ Cây & Biểu Đồ Phân Bố TikZ (`fastprob-tikz-driver.sty`)

#### 1. Vẽ Sơ đồ Cây Xác suất Tự động: `\ProbTikzDrawTree`
* **Cú pháp:**
  ```latex
  \ProbTikzDrawTree[
    level-sep = 3.2cm,           % Khoảng cách ngang giữa các tầng phân nhánh
    sibling-sep = 1.1cm,         % Khoảng cách dọc tối thiểu giữa các lá
    show-joint-prob = true,      % Hiển thị cột xác suất tích P(A_i \cap B) ở bên phải mỗi lá
    highlight-target = true,     % Tô màu nổi bật (cnAccent) các nhánh dẫn tới biến cố mục tiêu B
    prob-style = fraction        % Hiển thị xác suất trên nhánh dạng phân số (fraction) hay thập phân (decimal)
  ]{<tree-payload-id>}
  ```

#### 2. Vẽ Biểu đồ Cột Phân bố Xác suất: `\ProbTikzDrawDistribution`
* **Cú pháp:**
  ```latex
  \ProbTikzDrawDistribution[
    width = 6.5cm, height = 4.2cm,
    bar-color = cnAccent,
    show-mean-line = true,       % Kẻ đường thẳng đứng nét đứt tại vị trí kỳ vọng \mu = E(X)
    show-values = true           % Ghi giá trị xác suất trên đỉnh mỗi cột
  ]{<rv-payload-id>}
  ```

---

## 5. VÍ DỤ THỰC TẾ MINH HỌA SỨC MẠNH API (END-TO-END WORKFLOW)

Dưới đây là một bài toán Xác suất Toàn phần & Công thức Bayes chuẩn đề thi THPT Quốc gia (Lớp 12) được giải, trình bày công thức và vẽ sơ đồ cây tự động chỉ bằng **8 dòng lệnh**:

```latex
\documentclass{article}
\usepackage{cornellnote}
\usepackage{fastprob}
\usepackage{fastprob-tikz-driver}
\usepackage{fastprob-table-driver}

\begin{document}

% 1. Khai báo cây xác suất (tự động tính xác suất phần bù qua từ khóa auto)
\ProbNewTree[target = B]{xetNghiem}{
  { A / "Bệnh (A)" / 0.02 }{ B / 0.98 , \overline{B} / auto },
  { \overline{A} / "Khỏe (\overline{A})" / auto }{ B / 0.05 , \overline{B} / auto }
}

% 2. Tính xác suất toàn phần P(B) và xác suất hậu nghiệm P(A | B) theo Bayes
\ProbAnalyzeTree{xetNghiem}{cayXN}
\ProbBayes{xetNghiem}{A}{B}{bayesXN}

% 3. Xuất lời giải tự động và vẽ sơ đồ cây vào khung CornellGeoSplit
\CornellGeoSplit{
  \ProbTikzDrawTree[
    level-sep = 2.6cm,
    show-joint-prob = true,
    highlight-target = true
  ]{cayXN}
}{
  \textbf{Lời giải chi tiết:}
  \begin{itemize}
    \item Tỉ lệ người có kết quả xét nghiệm dương tính ($B$) là:
          \[ P(B) = \ProbGetTotalProb{cayXN} \]
    \item Xác suất người đó thực sự mắc bệnh khi dương tính là:
          \[ \ProbPrintBayesFormula{bayesXN} \]
  \end{itemize}
}

\end{document}
```

---

## 6. LỘ TRÌNH PHÁT TRIỂN & KIỂM THỬ (`fastProb` v1.0)

* [ ] **Giai đoạn 1 — Lõi Số học `BigInt` / `BigRat` & Tổ hợp (`L0`–`L4`):**
  * Cài đặt số học số nguyên lớn cơ số $10^4$ (chống tràn 32-bit của TeX), thuật toán Euclid rút gọn phân số lớn, tính $P_n, A_n^k, C_n^k$ và khai triển Nhị thức Newton.
  * *Test:* Kiểm chứng $C_{52}^5 = 2.598.960$, $25!$, và tìm số hạng không chứa $x$ trong khai triển $\left(x^2 + \frac{1}{x^3}\right)^{15}$ không gặp lỗi `Arithmetic overflow`.
* [ ] **Giai đoạn 2 — Bộ giải Cây Xác suất, Công thức Bayes & Bảng $2 \times 2$ (`L4`–`L5`):**
  * Cài đặt bộ phân tích cú pháp cây đa tầng, tự động điền xác suất phần bù `auto`, tính xác suất toàn phần và Bayes trên `BigRat`, cùng thuật toán dàn trang tọa độ cây 2D chống chồng chữ.
  * *Test:* Kiểm chứng trên 15 bài toán xác suất có điều kiện, bảng $2\times 2$ và công thức Bayes trong SGK Toán 12 (Kết nối tri thức, Chân trời sáng tạo, Cánh diều).
* [ ] **Giai đoạn 3 — Động cơ Biến Ngẫu Nhiên Rời Rạc, Nhị thức & Drivers (`L4`–`L6` + `Drivers`):**
  * Cài đặt tính toán $E(X), V(X), \sigma(X)$, phân bố Nhị thức $B(n, p)$, driver bảng phân bố (`\ProbPrintRVTable`) và driver TikZ (`\ProbTikzDrawTree`, `\ProbTikzDrawDistribution` tương thích `classicbw` của `cornellnote.sty`).