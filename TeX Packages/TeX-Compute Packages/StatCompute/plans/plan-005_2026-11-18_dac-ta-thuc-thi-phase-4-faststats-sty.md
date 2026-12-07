# BẢN ĐẶC TẢ THỰC THI CHI TIẾT — PHASE 4 (SPRINT 4)

## Phân phối Xác suất (Chuyên đề Toán 12), Chuỗi Thời gian & Thống kê Đa biến (Nhóm 3 + Module 2 Nhóm 5 & 6)

### I. MỤC TIÊU & PHẠM VI CỦA PHASE 4

Kế thừa toàn bộ kiến trúc của Phase 1, Phase 2 và Phase 3, Phase 4 mở rộng năng lực của `fastStats.sty` sang 3 mảng kiến thức trọng tâm: **Biến ngẫu nhiên rời rạc & Phân phối xác suất lý thuyết (Chuyên đề Toán 12)**, **Chuỗi thời gian đơn/đa chuỗi (Tiểu học – THPT)**, và **Thống kê hai chiều: Tương quan – Hồi quy tuyến tính & Bảng chéo** $R \times C$ **(Xác suất có điều kiện, Công thức Bayes, Kiểm định** $\chi^2$**)**.

Phạm vi công việc của Phase 4 bao gồm:

1. **Nâng cấp `core/faststats-math.code.tex`:**

   * Hàm tính tổ hợp $C_n^k$ (`\__faststats_binom_fp:nn`) an toàn số học trên `l3fp` (chống tràn số giai thừa khi $n > 20$).

   * Hàm tách bộ ba `<x>/<y>/<w>` an toàn với phân số bọc ngoặc (`\__faststats_split_triplet:nNNN`) phục vụ `BivariateWeighted`.

   * Mở rộng hàm `\faststats_rebuild_cache:n {<id>}` để xử lý trọn vẹn 5 kiểu dữ liệu mới: `rv`, `series`, `multiseries`, `bivariate`, và `contingency`.

2. **Tạo mới `module1/faststats-m1-probmult.code.tex`:**

   * Cài đặt đầy đủ **17 Constructors của Nhóm 3** (5 lệnh biến ngẫu nhiên tùy chỉnh `RV`, 5 lệnh phân phối xác suất tham số kinh điển, 3 lệnh chuỗi thời gian `Series`/`MultiSeries`, và 4 lệnh dữ liệu hai chiều `Bivariate`/`Contingency`).

3. **Mở rộng `module2/faststats-m2-getters.code.tex` *(Nhóm 5 & Nhóm 6)*:**

   * Cài đặt **9 Expandable Getters của Nhóm 5** (Kỳ vọng, Phương sai, Độ lệch chuẩn của biến ngẫu nhiên và 6 hàm truy vấn xác suất biến cố `ProbEq`, `ProbLe`, `ProbLt`, `ProbGe`, `ProbGt`, `ProbBetween`).

   * Cài đặt **22 Expandable Getters của Nhóm 6** (13 lệnh Tương quan & Hồi quy tuyến tính cho `bivariate`, 6 lệnh Bảng chéo & $\chi^2$ cho `contingency`, và 3 lệnh Tăng trưởng & $\text{CAGR}$ cho `series`).

4. **Tạo mới `tests/test-suite-04-phase4.tex`:**

   * Bộ kiểm thử tự động kiểm tra toàn bộ 17 Constructors Nhóm 3 và 31 Getters mới đối chiếu với đáp số chuẩn Chuyên đề Toán 12.

### II. QUY TẮC SỐNG CÒN CHO AI KHI VIẾT CODE PHASE 4 (MANDATORY RULES)

1. **Tương thích Ngược Tuyệt đối với Phase 1 – 3:**

   * Giữ nguyên mọi hàm và biến đã định nghĩa ở các Phase trước.

   * Cập nhật `fastStats.sty` để nạp thêm `module1/faststats-m1-probmult.code.tex` ngay sau `faststats-m1-grouped.code.tex`.

2. **Chống Tràn số khi Tính Tổ hợp** $C_n^k$ **trong `l3fp`:**

   * Tuyệt đối KHÔNG tính $C_n^k$ bằng công thức giai thừa `fact(n) / (fact(k) * fact(n-k))` vì `fact(n)` sẽ gây lỗi tràn số học (`fp-overflow`) hoặc mất độ chính xác ngay khi $n > 20$. Bắt buộc phải cài đặt công thức tích lặp rút gọn theo $\min(k, n-k)$ được chỉ định ở Bước 1.1 bên dưới.

3. **Dung sai Chuẩn hóa Xác suất (`rv`):**

   * Tổng xác suất $\sum_{i=1}^k p_i$ của biến ngẫu nhiên rời rạc được kiểm tra với ngưỡng `tolerance` đọc từ `meta_prop[tolerance]` (mặc định `1e-9`). Nếu $\left|\sum p_i - 1\right| > \text{tolerance}$, phát cảnh báo `\msg_warning:nnnn { faststats } { rv-sum-mismatch } {<id>} {<sum>}` nhưng **không làm dừng quá trình biên dịch** và **không tự ý chia chuẩn hóa lại** (để hỗ trợ cả các phân phối cắt cụt `overflow_mode=drop`).

4. **Quy ước Lưu Ma trận Bảng chéo (`contingency`):**

   * Ma trận tần số kích thước $R \times C$ được lưu trải phẳng theo hàng (row-major) trong `\g__faststats_<id>_matrix_fp_seq` (1-based index). Phần tử tại hàng $i \in [1, R]$, cột $j \in [1, C]$ nằm ở vị trí chỉ số:
     

     $$
     \text{idx}(i, j) = (i - 1) \cdot C + j
     $$

### III. ĐẶC TẢ CHI TIẾT TỪNG FILE TRONG PHASE 4

#### FILE 1: Nâng cấp `core/faststats-math.code.tex` (Tổ hợp An toàn & Cache Đa biến)

##### Bước 1.1: Hàm Tính Tổ hợp $C_n^k$ An toàn Số học (`\__faststats_binom_fp:nn`)

* **Chữ ký hàm:** `\cs_new:Npn \__faststats_binom_fp:nn #1#2` (★ EXPANDABLE, trả về biểu thức `fp` hoặc giá trị `fp`)

* **Logic thực thi:**

  1. Cho hai số nguyên $n = \int_eval:n {#1}$ và $k = \int_eval:n {#2}$.

  2. Nếu $k < 0$ hoặc $k > n$, trả về `0`.

  3. Nếu $k = 0$ hoặc $k = n$, trả về `1`.

  4. Đặt $m = \int_min:nn { k } { n - k }$.

  5. Tính tích lặp từ $j = 1$ đến $m$:
     

     $$
     C_n^k = \fp_eval:n { 1 \int_step_function:nnnN {1} {1} {m} \__faststats_binom_step:n }
     $$

     
     trong đó mỗi bước nhân thêm `* (n - j + 1) / j`. Cách này giữ mọi phép nhân chia trung gian ở quy mô nhỏ, tính chính xác tuyệt đối cho cả $n = 100$.

##### Bước 1.2: Bộ tách Bộ ba `<x>/<y>/<w>` An toàn với Phân số (`\__faststats_split_triplet:nNNN`)

Phục vụ lệnh `\StatCreateBivariateWeighted{id=..., data={160/50/3, {3/2}/{5/4}/2}}`:

* **Chữ ký hàm:** `\__faststats_split_triplet:nNNN {<item>} \l_x_tl \l_y_tl \l_w_tl`

* **Logic thực thi:**

  1. Dùng `\seq_set_split:Nnn \l__faststats_tmpa_seq { / } {#1}`.

  2. Kiểm tra `\seq_count:N \l__faststats_tmpa_seq`:

     * Nếu `< 3`: Gọi `\msg_error:nnn { faststats } { malformed-triplet } {#1}`.

     * Nếu `> 3`: Gọi `\msg_error:nnn { faststats } { ambiguous-slash } {#1}`.

     * Nếu `= 3`: Gán `#2`, `#3`, `#4` lần lượt là phần tử thứ 1, 2, 3 của `\l__faststats_tmpa_seq`.

##### Bước 1.3: Mở rộng `\faststats_rebuild_cache:n {<id>}` cho 5 Kiểu Dữ liệu Mới

Trong hàm `\faststats_rebuild_cache:n {<id>}`, kiểm tra `\faststats_get_type:n {#1}` và xử lý cụ thể cho từng nhánh:

* **Nhánh 1 — `type = rv` (Biến ngẫu nhiên rời rạc):**

  1. Tính `cum_weights_fp_seq` ($F(x_i) = \sum_{j=1}^i p_j$) và tổng xác suất $S = \sum_{i=1}^k p_i$.

  2. Sao chép nguyên vẹn `weights_fp_seq` sang `rel_weights_fp_seq` (vì trọng số đã là xác suất $p_i$). Ghi `n_total -> S` (hoặc `1`) vào `meta_prop`, `n -> S` và `k -> k` vào `metrics_prop`.

  3. Tính kỳ vọng $E(X) = \sum_{i=1}^k x_i p_i$ (lưu vào cả khóa `mean` và `expected`).

  4. Tính $\text{sum\_x} = E(X)$, $\text{sum\_x\_sq} = \sum x_i^2 p_i$, và phương sai $V(X) = \sum_{i=1}^k (x_i - E(X))^2 p_i$ (lưu vào cả khóa `var_pop`, `sum_dev_sq` và `variance`).

  5. Tính độ lệch chuẩn $\sigma(X) = \sqrt{V(X)}$ (lưu vào cả khóa `sd_pop` và `stddev`). Nếu $E(X) \ne 0$, lưu `cv_pop = stddev / abs(expected)`.

  6. Tính `mad` $= \sum |x_i - E(X)| p_i$, `skewness` và `kurtosis` (nếu $V(X) > 0$).

  7. Tính `min` $= x_1$, `max` $= x_k$, `range` $= x_k - x_1$.

  8. Tính `median`: tìm giá trị $x_m$ đầu tiên có $F(x_m) \ge 0.5 - 10^{-12}$.

  9. Tính `mode`, `modal_class`, `max_freq`: tìm các giá trị $x_i$ đạt xác suất lớn nhất $p_{\max}$.

* **Nhánh 2 — `type = series` (Chuỗi thời gian đơn):**

  1. Đặt $k = \seq_count:c { g__faststats_#1_weights_fp_seq }$. Trong `series`, `weights_fp_seq` lưu các tung độ $y_1, y_2, \dots, y_k$.

  2. Tính tổng $\sum y_i$, tích lũy `cum_weights_fp_seq` và tỷ trọng `rel_weights_fp_seq` (nếu mọi $y_i \ge 0$ và $\sum y_i > 0$).

  3. Coi các tung độ $y_1 \dots y_k$ như một mẫu gồm $k$ quan sát có trọng số bằng $1$:

     * Lưu `n -> k`, `k -> k` vào `metrics_prop` và `n_total -> k` vào `meta_prop`.

     * Tính trung bình tung độ $\bar{y} = \frac{1}{k}\sum_{i=1}^k y_i$ lưu vào `mean`, tổng $\sum y_i$ vào `sum_x`, $\sum y_i^2$ vào `sum_x_sq`, $SS = \sum (y_i - \bar{y})^2$ vào `sum_dev_sq`.

     * Tính `var_pop` $= SS/k$, `sd_pop`, `var_sample` $= SS/(k-1)$ (nếu $k > 1$), `sd_sample`, `min` $= \min y_i$, `max` $= \max y_i$, `range` $= \max y_i - \min y_i$.

     * Nếu mọi $y_i > 0$, tính `geo_mean` và `harmonic_mean`.

     * Nếu $k \ge 2$ và $y_1 > 0, y_k > 0$: tính tốc độ tăng trưởng kép trung bình:
       

       $$
       \text{cagr} = \fp_eval:n { (y_k / y_1) ^ (1 / (k - 1)) - 1 }
       $$

       
       và lưu vào `metrics_prop[cagr]`.

* **Nhánh 3 — `type = multiseries` (Đa chuỗi):**

  * Chỉ lưu `k` \$= \\seq_count:c { g__faststats\_#1_labels_seq }`vào`metrics_prop\[k\]\`.

* **Nhánh 4 — `type = bivariate` (Dữ liệu hai biến** $(x_i, y_i)$ **có trọng số** $w_i$**):**

  1. Duyệt $i = 1 \dots k$ với $x_i = \text{values}[i]$, $y_i = \text{y\_values}[i]$, $w_i = \text{weights}[i]$:

     * Tính tổng trọng số $N = \sum_{i=1}^k w_i$. Lưu `n_total -> N` vào `meta_prop` và `n -> N`, `k -> k` vào `metrics_prop`.

     * Tính trung bình có trọng số:
       

       $$
       \bar{x} = \frac{1}{N}\sum_{i=1}^k w_i x_i, \qquad \bar{y} = \frac{1}{N}\sum_{i=1}^k w_i y_i
       $$

       
       Lưu vào `metrics_prop[mean_x]` và `metrics_prop[mean_y]`.

  2. Duyệt lượt 2 ($i = 1 \dots k$) với $dx_i = x_i - \bar{x}$ và $dy_i = y_i - \bar{y}$:

     * Tính các tổng bình phương và tích chéo:
       

       $$
       S_{xx} = \sum_{i=1}^k w_i dx_i^2, \qquad S_{yy} = \sum_{i=1}^k w_i dy_i^2, \qquad S_{xy} = \sum_{i=1}^k w_i dx_i dy_i
       $$

     * Lưu phương sai và độ lệch chuẩn của $X$ và $Y$:

       * Tổng thể: `var_x_pop` $= S_{xx}/N$, `sd_x_pop` $= \sqrt{S_{xx}/N}$, `var_y_pop` $= S_{yy}/N$, `sd_y_pop` $= \sqrt{S_{yy}/N}$.

       * Mẫu hiệu chỉnh (khi $N > 1$): `var_x` $= S_{xx}/(N-1)$, `sd_x` $= \sqrt{\text{var\_x}}$, `var_y` $= S_{yy}/(N-1)$, `sd_y` $= \sqrt{\text{var\_y}}$.

     * Lưu hiệp phương sai:

       * `cov_pop` $= S_{xy} / N$

       * `cov_sample` $= S_{xy} / (N - 1)$ (khi $N > 1$)

     * Hệ số tương quan Pearson $r$ và hệ số xác định $R^2$:

       * Nếu $S_{xx} > 0$ và $S_{yy} > 0$:
         

         $$
         r = \fp_eval:n { S_{xy} / sqrt(S_{xx} * S_{yy}) }, \qquad R^2 = \fp_eval:n { r * r }
         $$

         
         Lưu vào `metrics_prop[pearson_r]` và `metrics_prop[r_squared]`.

     * Hệ số đường hồi quy tuyến tính $\hat{y} = ax + b$:

       * Nếu $S_{xx} > 0$:
         

         $$
         a = \fp_eval:n { S_{xy} / S_{xx} }, \qquad b = \fp_eval:n { \bar{y} - a * \bar{x} }
         $$

         
         Lưu vào `metrics_prop[reg_slope]` và `metrics_prop[reg_intercept]`.

* **Nhánh 5 — `type = contingency` (Bảng chéo** $R \times C$**):**

  1. Đọc $R = \text{meta\_prop[rows]}$ và $C = \text{meta\_prop[cols]}$.

  2. Tính tổng từng hàng $R_i = \sum_{j=1}^C n_{ij}$ ($i = 1 \dots R$) và lưu vào `metrics_prop[row_total_<i>]`.

  3. Tính tổng từng cột $C_j = \sum_{i=1}^R n_{ij}$ ($j = 1 \dots C$) và lưu vào `metrics_prop[col_total_<j>]`.

  4. Tính tổng toàn bảng $N = \sum_{i=1}^R R_i$. Nếu $N \le 0$, bắn lỗi `faststats/zero-total-weight`. Lưu `n_total -> N` vào `meta_prop` và `n -> N` vào `metrics_prop`.

  5. Tính thống kê $\chi^2$ và hệ số Cramer's $V$:

     * Khởi tạo $\chi^2 = 0$ và cờ `\l__faststats_valid_chi_bool = true`.

     * Duyệt $i = 1 \dots R$ và $j = 1 \dots C$:

       * Tính tần số kỳ vọng $E_{ij} = \fp_eval:n { (R_i * C_j) / N }$. Lưu vào `metrics_prop[expected_<i>_<j>]`.

       * Nếu $E_{ij} > 0$: cộng dồn $\frac{(n_{ij} - E_{ij})^2}{E_{ij}}$ vào $\chi^2$; nếu $E_{ij} = 0$, đặt `\l__faststats_valid_chi_bool = false`.

     * Nếu hợp lệ, lưu `chi_square -> \chi^2` vào `metrics_prop`.

     * Đặt $m_{\text{dim}} = \min(R - 1, C - 1)$. Nếu $m_{\text{dim}} \ge 1$ và $N > 0$:
       

       $$
       V = \fp_eval:n { sqrt( \chi^2 / (N * m_{\text{dim}}) ) }
       $$

       
       Lưu vào `metrics_prop[cramers_v]`.

#### FILE 2: `module1/faststats-m1-probmult.code.tex` (17 Constructors Nhóm 3)

##### Bước 2.1: Định nghĩa Bộ khóa `l3keys` cho Nhóm 3 (`faststats / create_probmult`)

Khai báo bộ khóa dùng chung cho các Constructor Nhóm 3:

* `id .tl_set:N = \l__faststats_id_tl`

* `data .tl_set:N = \l__faststats_data_tl`

* `values .tl_set:N = \l__faststats_values_tl`

* `probs .tl_set:N = \l__faststats_probs_tl`

* `labels .tl_set:N = \l__faststats_labels_tl`

* `series .tl_set:N = \l__faststats_series_tl`

* `x .tl_set:N = \l__faststats_x_tl`

* `y .tl_set:N = \l__faststats_y_tl`

* `rows .tl_set:N = \l__faststats_rows_tl`

* `cols .tl_set:N = \l__faststats_cols_tl`

* `n .tl_set:N = \l__faststats_n_tl`

* `N .tl_set:N = \l__faststats_N_cap_tl`

* `K .tl_set:N = \l__faststats_K_cap_tl`

* `p .tl_set:N = \l__faststats_p_tl`

* `a .tl_set:N = \l__faststats_a_tl`

* `b .tl_set:N = \l__faststats_b_tl`

* `step .tl_set:N = \l__faststats_step_tl` (mặc định `1`)

* `max_trials .tl_set:N = \l__faststats_max_trials_tl`

* `overflow_mode .tl_set:N = \l__faststats_overflow_mode_tl` (mặc định `absorb`)

##### Bước 2.2: Đặc tả Logic Chi tiết 17 Constructors Nhóm 3

###### A. Phân nhóm 3A — Biến ngẫu nhiên Rời rạc Tùy chỉnh (5 Constructors)

1. **`\StatCreateRV{id=<id>, data={<x1/p1, x2/p2, ...>}}`**:

   * **`expl3`:** `\faststats_create_rv:nn {<id>} {<clist_pairs>}`

   * **Logic:**

     * Kiểm tra `<clist_pairs>` không rỗng. Khởi tạo `\__faststats_init_dataset:nn {#1} {rv}`. Đặt `meta_prop[is_normalized] = true`.

     * Duyệt từng phần tử, tách `x_i/p_i` bằng `\__faststats_split_pair:nNN`.

     * Đánh giá $x_i$ và $p_i$ qua `\__faststats_eval_fp:nN` (hỗ trợ `{1/6}` và `%`).

     * Kiểm tra $0 \le p_i \le 1 + 10^{-12}$ (nếu $p_i < 0$ hoặc $p_i > 1 + 10^{-12}$, bắn lỗi `faststats/invalid-probability`).

     * Gọi `\__faststats_sort_and_merge_pairs:NNN` để sắp xếp tăng dần theo $x_i$ và cộng dồn $p_i$ nếu trùng $x_i$.

     * Kiểm tra tổng xác suất $S = \sum p_i$: nếu $\left|S - 1\right| > \text{tolerance}$, phát cảnh báo `\msg_warning:nnnn { faststats } { rv-sum-mismatch } {#1} {S}`.

     * Gọi `\faststats_rebuild_cache:n {#1}`.

2. **`\StatCreateRVLists{id=<id>, values={<x1, ...>}, probs={<p1, ...>}}`**:

   * **`expl3`:** `\faststats_create_rv_lists:nnn {<id>} {<clist_values>} {<clist_probs>}`

   * **Logic:** Kiểm tra 2 danh sách không rỗng và có cùng độ dài $k$. Đánh giá từng phần tử $x_i$ và $p_i$ (lưu ý: ở đây $p_i$ tách riêng nên người dùng gõ `1/6, 2/6` không cần bọc `{1/6}` vẫn đánh giá được trực tiếp qua `\__faststats_eval_fp:nN`!). Kiểm tra $p_i \in [0, 1]$, sắp xếp, gom trùng, kiểm tra tổng $\approx 1$ và gọi `\faststats_rebuild_cache:n {#1}`.

3. **`\StatCreateRVTable{id=<id>, data={<x1, ..., xk; p1, ..., pk>}}`**:

   * **`expl3`:** `\faststats_create_rv_table:nn {<id>} {<table_tl>}`

   * **Logic:** Tách theo dấu `;` bằng `\seq_set_split:Nnn \l__faststats_tmpa_seq { ; } {#2}`. Nếu số hàng khác `2`, bắn lỗi `faststats/malformed-table`. Chuyển tiếp sang `\faststats_create_rv_lists:nnn`.

4. **`\StatCreateRVAutoLast{id=<id>, data={<x1/p1, ..., xj/*, ...>}}`**:

   * **`expl3`:** `\faststats_create_rv_auto_last:nn {<id>} {<clist_pairs_with_placeholder>}`

   * **Logic:**

     * Duyệt qua từng cặp `x_i/p_i`: đếm số lần phần tử xác suất là `*` hoặc `?`.

     * Nếu số lượng dấu `*`/`?` khác `1` (bằng 0 hoặc $\ge 2$), bắn lỗi `\msg_error:nnn { faststats } { missing-placeholder-count } {#1}` và dừng.

     * Tính tổng các xác suất đã biết $S_{\text{known}} = \sum_{i \ne j} p_i$ (kiểm tra từng $p_i \in [0, 1]$).

     * Tính xác suất khuyết: $p_{\text{missing}} = \fp_eval:n { 1 - S_{\text{known}} }$.

     * Nếu $p_{\text{missing}} < -10^{-12}$, bắn lỗi `\msg_error:nnnn { faststats } { invalid-probability } {#1} { p_{\text{missing}} }` (do tổng các xác suất đã biết vượt quá 1). Nếu $-10^{-12} \le p_{\text{missing}} < 0$, gán $p_{\text{missing}} = 0$.

     * Thay thế ô `*`/`?` bằng $p_{\text{missing}}$, nạp vào dataset `type = rv`, lưu `meta_prop[inferred_prob] = p_missing` và gọi `\faststats_rebuild_cache:n {#1}`.

5. **`\StatCreateRVCumDist{id=<id>, data={<x1/F1, x2/F2, ..., xk/Fk>}}`**:

   * **`expl3`:** `\faststats_create_rv_cum_dist:nn {<id>} {<clist_pairs>}`

   * **Logic:** Tách từng cặp `(x_i, F_i)` và sắp xếp tăng dần theo $x_i$. Kiểm tra $0 \le F_1 \le F_2 \le \dots \le F_k \le 1 + 10^{-9}$ (nếu giảm $\rightarrow$ `faststats/non-monotonic-cumfreq`; nếu $> 1 \rightarrow$ `faststats/invalid-probability`). Nếu $|F_k - 1| > 10^{-9}$, cảnh báo `rv-sum-mismatch`. Khôi phục $p_1 = F_1$ và $p_i = \max(0, F_i - F_{i-1})$ ($i \ge 2$), lưu vào dataset `type = rv` và gọi `\faststats_rebuild_cache:n {#1}`.

###### B. Phân nhóm 3B — Phân phối Xác suất Lý thuyết Kinh điển (5 Constructors)

 6. **`\StatCreateBinomial{id=<id>, n=<int>, p=<fp>}`**:

    * **`expl3`:** `\faststats_create_binomial:nnn {<id>} {<n_int>} {<p_fp>}`

    * **Logic:**

      * Kiểm tra $n$ là số nguyên dương ($n \ge 1$) và $p \in [0, 1]$ (nếu sai bắn lỗi `faststats/invalid-domain`).

      * Khởi tạo `\__faststats_init_dataset:nn {#1} {rv}`.

      * Duyệt $k = 0, 1, \dots, n$:

        * Tính $p_k = \fp_eval:n { (\__faststats_binom_fp:nn {n} {k}) * (p ^ k) * ((1 - p) ^ (n - k)) }$. *(Lưu ý trong `l3fp`: `0^0` bằng `1`, nhưng để an toàn tuyệt đối khi* $p=0$ *hoặc* $p=1$*, xử lý riêng nhánh* $p=0 \Rightarrow p_0=1$ *và* $p=1 \Rightarrow p_n=1$*)*.

        * Đẩy $k$ vào `values_fp_seq` và `labels_seq`, đẩy $p_k$ vào `weights_fp_seq`.

      * Ghi `meta_prop[distribution] = binomial`, gọi `\faststats_rebuild_cache:n {#1}`.

 7. **`\StatCreateBernoulli{id=<id>, p=<fp>}`**:

    * **`expl3`:** `\faststats_create_bernoulli:nn {<id>} {<p_fp>}`

    * **Logic:** Kiểm tra $p \in [0, 1]$ (sai $\rightarrow$ `faststats/invalid-probability`). Gọi `\faststats_create_binomial:nnn {#1} {1} {#2}` và đặt `meta_prop[distribution] = bernoulli`.

 8. **`\StatCreateHypergeometric{id=<id>, N=<int>, K=<int>, n=<int>}`**:

    * **`expl3`:** `\faststats_create_hypergeometric:nnnn {<id>} {<N_int>} {<K_int>} {<n_int>}`

    * **Logic:**

      * Kiểm tra $N, K, n$ là các số nguyên thỏa mãn $N \ge 1$, $0 \le K \le N$, $1 \le n \le N$ (sai $\rightarrow$ bắn lỗi `faststats/invalid-domain`).

      * Khởi tạo `type = rv`. Đặt $x_{\min} = \max(0, n + K - N)$ và $x_{\max} = \min(n, K)$.

      * Tính mẫu số chung $\text{denom} = \__faststats_binom_fp:nn {N} {n}$.

      * Duyệt $x = x_{\min}, \dots, x_{\max}$:

        * Tính $p_x = \fp_eval:n { (\__faststats_binom_fp:nn {K} {x}) * (\__faststats_binom_fp:nn {N - K} {n - x}) / \text{denom} }$.

        * Đẩy $x$ vào `values_fp_seq`, `labels_seq` và $p_x$ vào `weights_fp_seq`.

      * Ghi `meta_prop[distribution] = hypergeometric`, gọi `\faststats_rebuild_cache:n {#1}`.

 9. **`\StatCreateDiscreteUniform{id=<id>, a=<fp>, b=<fp>, step=<fp>}`**:

    * **`expl3`:** `\faststats_create_discrete_uniform:nnnn {<id>} {<a_fp>} {<b_fp>} {<step_fp>}`

    * **Logic:** Đánh giá $a, b, s = \text{step}$ (mặc định $s = 1$). Kiểm tra $a \le b$ và $s > 0$ (sai $\rightarrow$ `faststats/invalid-domain`). Sinh các giá trị $x_i = a + (i-1)s \le b + 10^{-12}$ (tổng cộng $k$ giá trị). Gán xác suất đồng đều $p_i = \fp_eval:n { 1 / k }$ cho mọi phần tử (`type = rv`), gọi `\faststats_rebuild_cache:n {#1}`.

10. **`\StatCreateGeometricTruncated{id=<id>, p=<fp>, max_trials=<int>, overflow_mode=<absorb|drop>}`**:

    * **`expl3`:** `\faststats_create_geometric_truncated:nnnn {<id>} {<p_fp>} {<m_int>} {<overflow_mode_tl>}`

    * **Logic:**

      * Kiểm tra $p \in (0, 1]$ và $m = \text{max\_trials} \ge 1$ nguyên (sai $\rightarrow$ `faststats/invalid-domain`).

      * Kiểm tra `overflow_mode` thuộc `{absorb, drop}` (mặc định `absorb`; nếu khác báo lỗi `invalid-option`).

      * Với $k = 1, \dots, m - 1$: tính $p_k = \fp_eval:n { ((1 - p) ^ (k - 1)) * p }$.

      * Tại mốc cuối $k = m$:

        * Nếu `overflow_mode = absorb`: $p_m = \fp_eval:n { ((1 - p) ^ (m - 1)) * p + ((1 - p) ^ m) } = \fp_eval:n { (1 - p) ^ (m - 1) }$.

        * Nếu `overflow_mode = drop`: $p_m = \fp_eval:n { ((1 - p) ^ (m - 1)) * p }$, và nếu $(1-p)^m > 10^{-9}$ thì phát cảnh báo `faststats/rv-sum-mismatch`.

      * Ghi vào dataset `type = rv` và gọi `\faststats_rebuild_cache:n {#1}`.

###### C. Phân nhóm 3C — Chuỗi Thời gian & Đa Chuỗi (3 Constructors)

11. **`\StatCreateSeries{id=<id>, data={<t1/y1, t2/y2, ..., tk/yk>}}`**:

    * **`expl3`:** `\faststats_create_series:nn {<id>} {<clist_pairs>}`

    * **Logic:**

      * Khởi tạo `\__faststats_init_dataset:nn {#1} {series}`.

      * Duyệt từng cặp `<t_i>/<y_i>`, tách bằng `\__faststats_split_pair:nNN`.

      * Nếu `<t_i>` rỗng $\rightarrow$ báo lỗi `faststats/empty-label`. Đánh giá $y_i$ thành `fp`.

      * Giữ nguyên thứ tự khai báo ($i = 1 \dots k$): đẩy `<t_i>` vào `labels_seq`, chỉ số $i$ vào `values_fp_seq`, và $y_i$ vào `weights_fp_seq`.

      * Gọi `\faststats_rebuild_cache:n {#1}`.

12. **`\StatCreateSeriesLists{id=<id>, labels={<t1, ...>}, values={<y1, ...>}}`**:

    * **`expl3`:** `\faststats_create_series_lists:nnn {<id>} {<clist_labels>} {<clist_values>}`

    * **Logic:** Kiểm tra 2 danh sách không rỗng và cùng độ dài $k$. Ghép và xử lý giống hệt `\StatCreateSeries`.

13. **`\StatCreateMultiSeries{id=<id>, labels={<t1, ..., tk>}, series={<s1={y11,...}, s2={y21,...}>}}`**:

    * **`expl3`:** `\faststats_create_multi_series:nnn {<id>} {<clist_labels>} {<kv_series>}`

    * **Logic:**

      * Kiểm tra `<clist_labels>` và `<kv_series>` không rỗng. Khởi tạo `\__faststats_init_dataset:nn {#1} {multiseries}`.

      * Đưa `<clist_labels>` vào `g__faststats_#1_labels_seq`, đặt $k = \seq_count:c { g__faststats_#1_labels_seq }$.

      * Dùng `\keyval_parse:NNn` (hoặc tách theo dấu `,` ở cấp ngoài cùng rồi tách theo `=`) trên `<kv_series>` để lấy từng cặp `<series_name> = {<y_clist>}`:

        * Kiểm tra số phần tử của `<y_clist>` phải bằng đúng $k$ (nếu khác bắn lỗi `faststats/length-mismatch`).

        * Đánh giá từng phần tử trong `<y_clist>` qua `\__faststats_eval_fp:nN` và lưu chuỗi `clist` đã chuẩn hóa vào `g__faststats_#1_series_prop` với khóa `<series_name>`.

        * Thu thập `<series_name>` vào danh sách tên chuỗi.

      * Ghi `series_names` và `series_count` vào `g__faststats_#1_meta_prop`, gọi `\faststats_rebuild_cache:n {#1}`.

###### D. Phân nhóm 3D — Dữ liệu Hai chiều, Tương quan & Bảng Chéo (4 Constructors)

14. **`\StatCreateBivariate{id=<id>, data={<x1/y1, x2/y2, ..., xk/yk>}}`**:

    * **`expl3`:** `\faststats_create_bivariate:nn {<id>} {<clist_pairs>}`

    * **Logic:**

      * Đưa `<clist_pairs>` vào `seq`, kiểm tra số cặp $k \ge 2$ (nếu $k < 2$, bắn lỗi `faststats/insufficient-points`).

      * Khởi tạo `\__faststats_init_dataset:nn {#1} {bivariate}`.

      * Với mỗi cặp `x_i/y_i`: tách bằng `\__faststats_split_pair:nNN`, đánh giá $x_i, y_i$ thành `fp`.

      * Đẩy $x_i$ vào `values_fp_seq`, $y_i$ vào `g__faststats_#1_y_values_fp_seq`, `1` vào `weights_fp_seq`, và nhãn `(x_i, y_i)` vào `labels_seq`.

      * Đặt `meta_prop[is_weighted] = false`, gọi `\faststats_rebuild_cache:n {#1}`.

15. **`\StatCreateBivariateLists{id=<id>, x={<x1, ...>}, y={<y1, ...>}}`**:

    * **`expl3`:** `\faststats_create_bivariate_lists:nnn {<id>} {<clist_x>} {<clist_y>}`

    * **Logic:** Kiểm tra 2 danh sách có cùng độ dài $k$ (sai $\rightarrow$ `faststats/length-mismatch`) và $k \ge 2$ (sai $\rightarrow$ `faststats/insufficient-points`). Điền vào `values_fp_seq`, `y_values_fp_seq`, trọng số `1` vào `weights_fp_seq` (`type = bivariate`) và gọi `\faststats_rebuild_cache:n {#1}`.

16. **`\StatCreateBivariateWeighted{id=<id>, data={<x1/y1/n1, x2/y2/n2, ...>}}`**:

    * **`expl3`:** `\faststats_create_bivariate_weighted:nn {<id>} {<clist_triplets>}`

    * **Logic:**

      * Khởi tạo `type = bivariate`. Duyệt từng bộ ba `x_i/y_i/n_i`, tách bằng `\__faststats_split_triplet:nNNN`.

      * Đánh giá $x_i, y_i, n_i$. Kiểm tra $n_i \ge 0$ (nếu âm bắn lỗi `faststats/negative-weight`).

      * Kiểm tra tổng trọng số $\sum n_i > 1$ (nếu $\le 1$ bắn lỗi `faststats/insufficient-points`).

      * Đẩy $x_i$ vào `values_fp_seq`, $y_i$ vào `y_values_fp_seq`, $n_i$ vào `weights_fp_seq`, đặt `meta_prop[is_weighted] = true` và gọi `\faststats_rebuild_cache:n {#1}`.

17. **`\StatCreateContingency{id=<id>, rows={<r1, ..., rR>}, cols={<c1, ..., cC>}, data={<row1_clist; row2_clist; ...>}}`**:

    * **`expl3`:** `\faststats_create_contingency:nnnn {<id>} {<clist_rows>} {<clist_cols>} {<matrix_rows_tl>}`

    * **Logic:**

      * Kiểm tra `<clist_rows>`, `<clist_cols>`, `<matrix_rows_tl>` không rỗng. Khởi tạo `\__faststats_init_dataset:nn {#1} {contingency}`.

      * Đưa `<clist_rows>` vào `g__faststats_#1_row_labels_seq` (độ dài $R$) và `<clist_cols>` vào `g__faststats_#1_col_labels_seq` (độ dài $C$). Kiểm tra không có nhãn rỗng.

      * Tách `<matrix_rows_tl>` theo dấu `;` thành các hàng (bỏ qua phần tử rỗng cuối nếu có dấu `;` thừa ở cuối).

      * Kiểm tra số hàng thực tế phải bằng đúng $R$ (nếu khác bắn lỗi `faststats/matrix-dim-mismatch`).

      * Với mỗi hàng $i = 1 \dots R$: đưa chuỗi hàng thành `clist`, kiểm tra số cột phải bằng đúng $C$ (nếu khác bắn lỗi `faststats/matrix-dim-mismatch`).

      * Đánh giá từng ô $n_{ij}$ thành `fp`, kiểm tra $n_{ij} \ge 0$ (nếu âm bắn lỗi `faststats/negative-weight`), đẩy nối tiếp (row-major) vào `g__faststats_#1_matrix_fp_seq`.

      * Ghi `rows -> R`, `cols -> C` vào `meta_prop`, rồi gọi `\faststats_rebuild_cache:n {#1}`.

#### FILE 3: Mở rộng `module2/faststats-m2-getters.code.tex` (31 Getters Nhóm 5 & Nhóm 6)

Tất cả các Getter dưới đây đều phải **★ EXPANDABLE** (`\NewExpandableDocumentCommand`) và sử dụng `\__faststats_kv_extract:nnn` cùng `\__faststats_format_fp:nnn` đã viết ở Phase 1–2.

##### Bước 3.1: Nhóm 5 — Xác suất Biến ngẫu nhiên Rời rạc (9 Getters)

1. **`\StatExpected{id=<id>, round=<int>}`** $\leftrightarrow$ `\faststats_get_expected:nn` / `:nnN`:

   * Đọc khóa `mean` (hoặc `expected`) từ `metrics_prop` và làm tròn qua `\__faststats_format_fp:nnn`.

2. **`\StatVariance{id=<id>, round=<int>}`** $\leftrightarrow$ `\faststats_get_variance:nn` / `:nnN`:

   * Đọc khóa `var_pop` từ `metrics_prop` và làm tròn.

3. **`\StatStdDev{id=<id>, round=<int>}`** $\leftrightarrow$ `\faststats_get_stddev:nn` / `:nnN`:

   * Đọc khóa `sd_pop` từ `metrics_prop` và làm tròn.

4. **6 Hàm Truy vấn Xác suất Biến cố trên Phân phối Rời rạc (`rv`, hỗ trợ tương thích cả `freq`, `raw` qua `rel_weights_fp_seq`):**

   * Để tính xác suất một cách thuần mở rộng (expandable), AI viết một hàm đệ quy đuôi duyệt qua $i = 1 \dots k$ trên `g__faststats_#1_values_fp_seq` ($x_i$) và `g__faststats_#1_rel_weights_fp_seq` ($p_i$):

     * **`\StatProbEq{id=<id>, x=<fp>, round=<int>}`** (`\faststats_get_prob_eq:nnn {<id>} {<x>} {<round>}` / `:nnnN`):
       Cộng tổng các $p_i$ thỏa mãn `abs(x_i - (<x>)) < 1e-12`.

     * **`\StatProbLe{id=<id>, x=<fp>, round=<int>}`** (`\faststats_get_prob_le:nnn` / `:nnnN`):
       Cộng tổng các $p_i$ thỏa mãn `x_i <= (<x>) + 1e-12`.

     * **`\StatProbLt{id=<id>, x=<fp>, round=<int>}`** (`\faststats_get_prob_lt:nnn` / `:nnnN`):
       Cộng tổng các $p_i$ thỏa mãn `x_i < (<x>) - 1e-12`.

     * **`\StatProbGe{id=<id>, x=<fp>, round=<int>}`** (`\faststats_get_prob_ge:nnn` / `:nnnN`):
       Cộng tổng các $p_i$ thỏa mãn `x_i >= (<x>) - 1e-12`.

     * **`\StatProbGt{id=<id>, x=<fp>, round=<int>}`** (`\faststats_get_prob_gt:nnn` / `:nnnN`):
       Cộng tổng các $p_i$ thỏa mãn `x_i > (<x>) + 1e-12`.

     * **`\StatProbBetween{id=<id>, a=<fp>, b=<fp>, round=<int>}`** (`\faststats_get_prob_between:nnnn {<id>} {<a>} {<b>} {<round>}` / `:nnnnN`):
       Cộng tổng các $p_i$ thỏa mãn `x_i >= (<a>) - 1e-12` VÀ `x_i <= (<b>) + 1e-12`.

##### Bước 3.2: Nhóm 6 — Thống kê Hai chiều, Bảng chéo & Chuỗi Thời gian (22 Getters)

###### A. Dữ liệu Hai biến & Hồi quy Tuyến tính (`type = bivariate` — 13 Getters):

 1. `\StatMeanX{id=<id>, round=<int>}` $\rightarrow$ đọc khóa `mean_x`.

 2. `\StatMeanY{id=<id>, round=<int>}` $\rightarrow$ đọc khóa `mean_y`.

 3. `\StatVarX{id=<id>, round=<int>}` $\rightarrow$ đọc khóa `var_x` (hỗ trợ tùy chọn `mode=pop` đọc `var_x_pop`).

 4. `\StatVarY{id=<id>, round=<int>}` $\rightarrow$ đọc khóa `var_y` (hỗ trợ `mode=pop` đọc `var_y_pop`).

 5. `\StatSDX{id=<id>, round=<int>}` $\rightarrow$ đọc khóa `sd_x` (hỗ trợ `mode=pop` đọc `sd_x_pop`).

 6. `\StatSDY{id=<id>, round=<int>}` $\rightarrow$ đọc khóa `sd_y` (hỗ trợ `mode=pop` đọc `sd_y_pop`).

 7. `\StatCovPop{id=<id>, round=<int>}` $\rightarrow$ đọc khóa `cov_pop`.

 8. `\StatCovSample{id=<id>, round=<int>}` $\rightarrow$ đọc khóa `cov_sample`.

 9. `\StatPearsonR{id=<id>, round=<int>}` $\rightarrow$ đọc khóa `pearson_r`.

10. `\StatRSquared{id=<id>, round=<int>}` $\rightarrow$ đọc khóa `r_squared`.

11. `\StatRegSlope{id=<id>, round=<int>}` $\rightarrow$ đọc khóa `reg_slope`.

12. `\StatRegIntercept{id=<id>, round=<int>}` $\rightarrow$ đọc khóa `reg_intercept`.

13. **`\StatPredictY{id=<id>, x=<fp>, round=<int>}`** (`\faststats_get_predict_y:nnn {<id>} {<x0>} {<round>}` / `:nnnN`):

    * Tính expandable từ giá trị raw của `reg_slope` ($a$) và `reg_intercept` ($b$):
      

      $$
      \hat{y}(x_0) = \fp_eval:n { (\prop_item:cn {g__faststats_#1_metrics_prop} {reg_slope}) * (#2) + (\prop_item:cn {g__faststats_#1_metrics_prop} {reg_intercept}) }
      $$

      
      rồi đưa qua `\__faststats_format_fp:nnn {#1} {#3}`.

###### B. Bảng Chéo 2 Chiều (`type = contingency` — 6 Getters):

14. **`\StatRowTotal{id=<id>, row=<i>, round=<int>}`** (`\faststats_get_row_total:nnn {<id>} {<i>} {<round>}` / `:nnnN`):

    * Đọc khóa `row_total_<i>` từ `metrics_prop` và làm tròn.

15. **`\StatColTotal{id=<id>, col=<j>, round=<int>}`** (`\faststats_get_col_total:nnn {<id>} {<j>} {<round>}` / `:nnnN`):

    * Đọc khóa `col_total_<j>` từ `metrics_prop` và làm tròn.

16. **`\StatCellAt{id=<id>, row=<i>, col=<j>, round=<int>}`** (`\faststats_get_cell_at:nnnn {<id>} {<i>} {<j>} {<round>}` / `:nnnnN`):

    * Lấy $C = \prop_item:cn {g__faststats_#1_meta_prop} {cols}$, tính chỉ số phẳng $\text{idx} = \int_eval:n { (#2 - 1) * C + #3 }$, đọc `\seq_item:cn { g__faststats_#1_matrix_fp_seq } { \text{idx} }` và làm tròn.

17. **`\StatExpectedCellAt{id=<id>, row=<i>, col=<j>, round=<int>}`** (`\faststats_get_expected_cell_at:nnnn` / `:nnnnN`):

    * Đọc khóa `expected_<i>_<j>` từ `metrics_prop` và làm tròn.

18. **`\StatChiSquare{id=<id>, round=<int>}`** (`\faststats_get_chi_square:nn` / `:nnN`) $\rightarrow$ đọc khóa `chi_square`.

19. **`\StatCramersV{id=<id>, round=<int>}`** (`\faststats_get_cramers_v:nn` / `:nnN`) $\rightarrow$ đọc khóa `cramers_v`.

###### C. Chuỗi Thời gian (`type = series` — 3 Getters):

20. **`\StatGrowthAbs{id=<id>, from=<i1>, to=<i2>, round=<int>}`** (`\faststats_get_growth_abs:nnnn {<id>} {<i1>} {<i2>} {<round>}` / `:nnnnN`):

    * Lấy $y_{i_1} = \seq_item:cn {g__faststats_#1_weights_fp_seq} {#2}$ và $y_{i_2} = \seq_item:cn {g__faststats_#1_weights_fp_seq} {#3}$.

    * Tính $\Delta y = \fp_eval:n { y_{i_2} - y_{i_1} }$ rồi làm tròn.

21. **`\StatGrowthRate{id=<id>, from=<i1>, to=<i2>, round=<int>}`** (`\faststats_get_growth_rate:nnnn` / `:nnnnN`):

    * Tính tốc độ tăng trưởng tương đối $g = \fp_eval:n { (y_{i_2} - y_{i_1}) / y_{i_1} }$ rồi làm tròn.

22. **`\StatCAGR{id=<id>, round=<int>}`** (`\faststats_get_cagr:nn` / `:nnN`) $\rightarrow$ đọc khóa `cagr` từ `metrics_prop`.

### IV. BỘ KIỂM THỬ NGHIỆM THU PHASE 4 (`tests/test-suite-04-phase4.tex`)

AI phải tạo kèm file `tests/test-suite-04-phase4.tex` thực hiện **6 kịch bản kiểm thử tự động** sau:

1. **Test 1 — Biến ngẫu nhiên rời rạc & Tìm xác suất khuyết `\StatCreateRVAutoLast` (Chuyên đề Toán 12):**

   * Nạp `\StatCreateRVAutoLast{id=rv_auto, data={0/0.1, 1/0.35, 2/*, 3/0.25}}`.

   * Kiểm tra: xác suất tại $X=2$ được tự động bù đúng bằng `\StatProbEq{id=rv_auto, x=2}` $= 0.3$.

   * Kiểm tra kỳ vọng $E(X) = 0\times 0.1 + 1\times 0.35 + 2\times 0.3 + 3\times 0.25 = 1.70$.

   * Kiểm tra phương sai $V(X) = (0^2\times 0.1 + 1^2\times 0.35 + 4\times 0.3 + 9\times 0.25) - 1.7^2 = 3.8 - 2.89 = 0.91$.

   * Kiểm tra `\StatProbBetween{id=rv_auto, a=1, b=2}` $= 0.65$ và `\StatProbGe{id=rv_auto, x=2}` $= 0.55$.

2. **Test 2 — Phân phối Nhị thức** $B(n, p)$ **& Phân phối Siêu bội** $H(N, K, n)$**:**

   * Nạp `\StatCreateBinomial{id=binom, n=5, p=0.8}`.

   * Kiểm tra công thức lý thuyết: `\StatExpected{binom}` $= np = 4$, `\StatVariance{binom}` $= np(1-p) = 0.8$, và `\StatProbEq{id=binom, x=5}` $= 0.8^5 = 0.32768$.

   * Nạp `\StatCreateHypergeometric{id=hyper, N=10, K=4, n=3}` (lấy 3 bi từ 10 bi có 4 bi đỏ).

   * Kiểm tra $E(X) = n \frac{K}{N} = 3 \times 0.4 = 1.2$, và $P(X=2) = \frac{C_4^2 C_6^1}{C_{10}^3} = \frac{6 \times 6}{120} = 0.3$.

3. **Test 3 — Tương quan Pearson & Đường hồi quy tuyến tính (`\StatCreateBivariate`):**

   * Nạp `\StatCreateBivariate{id=reg, data={1/2, 2/4, 3/5, 4/4, 5/5}}` ($k = 5$).

   * Ta có $\bar{x} = 3$, $\bar{y} = 4$, $S_{xx} = 10$, $S_{yy} = 6$, $S_{xy} = 6$.

   * Kiểm tra: `\StatMeanX{reg}` $= 3$, `\StatMeanY{reg}` $= 4$, `\StatRegSlope{reg}` $= a = 6/10 = 0.6$, `\StatRegIntercept{reg}` $= b = 4 - 0.6\times 3 = 2.2$, `\StatRSquared{reg}` $= R^2 = 36 / (10 \times 6) = 0.6$, và dự đoán `\StatPredictY{id=reg, x=6}` $= 0.6\times 6 + 2.2 = 5.8$.

4. **Test 4 — Bảng chéo 2 chiều** $R \times C$ **& Kiểm định** $\chi^2$ **(`\StatCreateContingency`):**

   * Nạp `\StatCreateContingency{id=ct, rows={Nam, Nu}, cols={Dat, Truot}, data={18, 2; 12, 8}}` ($N = 40$).

   * Kiểm tra: `\StatRowTotal{id=ct, row=1}` $= 20$, `\StatColTotal{id=ct, col=1}` $= 30$, `\StatCellAt{id=ct, row=2, col=2}` $= 8$.

   * Tần số kỳ vọng ô $(1, 1)$: `\StatExpectedCellAt{id=ct, row=1, col=1}` $= \frac{20 \times 30}{40} = 15$.

   * Kiểm tra $\chi^2 = \frac{(18-15)^2}{15} + \frac{(2-5)^2}{5} + \frac{(12-15)^2}{15} + \frac{(8-5)^2}{5} = 0.6 + 1.8 + 0.6 + 1.8 = 4.8$, và Cramer's $V = \sqrt{4.8 / 40} = \sqrt{0.12} \approx 0.3464$.

5. **Test 5 — Chuỗi Thời gian & Tăng trưởng (`\StatCreateSeries` & `\StatCreateMultiSeries`):**

   * Nạp `\StatCreateSeries{id=dt, data={2022/100, 2023/120, 2024/144}}` ($k = 3$).

   * Kiểm tra: `\StatGrowthAbs{id=dt, from=1, to=2}` $= 20$, `\StatGrowthRate{id=dt, from=1, to=2}` $= 0.2$, và `\StatCAGR{dt}` $= (144/100)^{1/2} - 1 = 0.2$.

6. **Test 6 — Kiểm tra Không Rò rỉ Khoảng trắng (Zero Spurious Spaces Test):**

   * Đặt toàn bộ 17 lệnh Constructor của Nhóm 3 vào giữa `A` và `B` trong `\sbox0{A...B}` và xác nhận `\wd0 = \wd2`.

### V. DANH SÁCH KIỂM TRA (CHECKLIST) TRƯỚC KHI AI TRẢ KẾT QUẢ PHASE 4

* \[ \] **Đầy đủ 17 Constructors Nhóm 3:** Hoạt động đúng với giao diện `key=value` ở tầng Document và chữ ký positional ở tầng `expl3`.

* \[ \] **Đầy đủ 31 Getters Nhóm 5 & Nhóm 6:** Tất cả đều dùng `\NewExpandableDocumentCommand`, nhúng được trực tiếp vào `\fp_eval:n{...}` và `\edef`.

* \[ \] **Hàm tổ hợp `\__faststats_binom_fp:nn` chống tràn số:** Tính được chính xác $C_{50}^{25}$ mà không gặp lỗi giai thừa của `l3fp`.

* \[ \] **Tự động tìm xác suất khuyết trong `\StatCreateRVAutoLast`:** Chấp nhận ký hiệu `*` hoặc `?` ở bất kỳ vị trí nào trong danh sách.

* \[ \] **Zero Spurious Spaces:** Vượt qua bài kiểm tra `\wd0 = \wd2`.