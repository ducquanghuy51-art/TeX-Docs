# BẢN ĐẶC TẢ THỰC THI CHI TIẾT — PHASE 2 (SPRINT 2)

## Dữ liệu Rời rạc (Nhóm 1), Động cơ Toán học Lõi & Bộ Truy xuất Đơn biến (Module 2)

### I. MỤC TIÊU & PHẠM VI CỦA PHASE 2

Kế thừa toàn bộ khung xương sống của Phase 1 (`faststats-kernel.code.tex`, `faststats-keyval.code.tex`, `faststats-m1-lifecycle.code.tex`), Phase 2 tập trung xây dựng hoàn chỉnh hệ thống xử lý **Thống kê Đơn biến Rời rạc & Định tính (Toán 6 – Toán 10)**, bao gồm 3 file mã nguồn mới, 1 bản nâng cấp cho `\faststats_rebuild_cache:n`, và 1 file kiểm thử tự động:

1. `core/faststats-math.code.tex`: Động cơ toán học lõi (`l3fp`) gồm: đánh giá số học có hỗ trợ phần trăm `%`, tách cặp `x/w` an toàn với phân số `{a/b}/w`, sắp xếp đồng bộ 2 danh sách, gom trùng ngưỡng $10^{-12}$, thuật toán Welford có trọng số (single-pass moments), và thuật toán tính phân vị rời rạc theo 3 chế độ (`legacy` chuẩn SGK Toán 10 Việt Nam, `inclusive`, `exclusive`).
2. `module1/faststats-m1-discrete.code.tex`: Cài đặt đầy đủ **16 Constructors của Nhóm 1** (`raw`, `freq`, `categorical`) với giao diện người dùng 100% Key-Value và tầng `expl3` positional.
3. `module2/faststats-m2-getters.code.tex` *(Phần Đơn biến)*: Cài đặt cơ chế làm tròn động expandable và **38 Expandable Metric Getters** thuộc Nhóm 1, 2, 3, 4 và 7 của Module 2 (Kích thước, Tần số, Trung bình, Trung vị, Mốt, Tứ phân vị, Thập phân vị, Bách phân vị, Ngoại lệ Outliers, Phương sai, Độ lệch chuẩn, Skewness, Kurtosis, và Biểu thức thế số).
4. `tests/test-suite-02-phase2.tex`: Bộ kiểm thử tự động kiểm tra toàn bộ 16 Constructors và 38 Getters đối chiếu với đáp án chuẩn SGK Toán 10.

---

### II. QUY TẮC SỐNG CÒN CHO AI KHI VIẾT CODE PHASE 2 (MANDATORY RULES)

1. **Không phá vỡ Phase 1:** Giữ nguyên toàn bộ biến toàn cục và hàm đã viết ở Phase 1. Chỉ cập nhật file `fastStats.sty` để nạp thêm 3 file mới:
   ```latex
   \file_input:n { core/faststats-math.code.tex }
   \file_input:n { module1/faststats-m1-discrete.code.tex }
   \file_input:n { module2/faststats-m2-getters.code.tex }
   ```
2. **Định dạng lưu số trong `metrics_prop` và `*_fp_seq`:**
   * Mọi con số lưu trong `values_fp_seq`, `weights_fp_seq`, `cum_weights_fp_seq`, `rel_weights_fp_seq` và `metrics_prop` **bắt buộc** là kết quả của `\fp_eval:n {...}` ở độ chính xác tối đa (16 chữ số của `l3fp`), tuyệt đối KHÔNG làm tròn khi lưu vào cache.
   * Việc làm tròn chỉ được thực hiện ở bước cuối cùng khi hàm Getter trả kết quả ra ngoài thông qua hàm expandable `\__faststats_format_fp:nn {<id>} {<round_override>} {<raw_fp>}`.
3. **Tránh lỗi `fp` tràn số hoặc chia cho 0:**
   * Luôn kiểm tra mẫu số bằng `\fp_compare:nNnTF {<denom>} = {0}` trước khi chia. Nếu bằng `0`, ném lỗi `faststats/division-by-zero` hoặc `faststats/zero-variance` (ở tầng tính toán) hoặc trả về `NaN`/rỗng an toàn.
4. **Quy tắc Expandable Getter:**
   * Tất cả 38 lệnh Document Getter (`\StatN`, `\StatMean`, `\StatMedian`, `\StatQuartile`...) bắt buộc khai báo bằng `\NewExpandableDocumentCommand` và dùng bộ trích xuất `\__faststats_kv_extract:nnn` đã viết ở Phase 1.

---

### III. ĐẶC TẢ CHI TIẾT TỪNG FILE TRONG PHASE 2

---

#### FILE 1: `core/faststats-math.code.tex` (Động cơ Toán học & Thuật toán Lõi)

##### Bước 1.1: Bộ phân giải Số học & Tỷ lệ Phần trăm (`\__faststats_eval_fp:nN`)
Trong Nhóm 1, người dùng có thể nhập `25%`, `1/4`, `sqrt(2)`, `-3.5`. Tuy nhiên `\fp_eval:n` mặc định của `l3fp` không hiểu ký tự `%`.
* **Cài đặt hàm `\__faststats_eval_fp:nN {<raw_expr>} \l_out_fp` (Protected):**
  1. Xóa khoảng trắng hai đầu của `#1` vào `\l__faststats_tmpa_tl`. Nếu rỗng $\rightarrow$ báo lỗi `faststats/empty-input`.
  2. Kiểm tra xem ký tự cuối cùng của `\l__faststats_tmpa_tl` có phải là dấu `%` hay không (dùng `\tl_if_in:NnTF \l__faststats_tmpa_tl {%}` kết hợp `\regex_replace_once:nnN { \% \Z } { * 0.01 } \l__faststats_tmpa_tl`).
  3. Kiểm tra tính hợp lệ của biểu thức số học trước khi tính, rồi thực hiện `\fp_set:Nn #2 { \fp_eval:n { \l__faststats_tmpa_tl } }`.

##### Bước 1.2: Bộ tách Cặp `<first>/<second>` An toàn với Phân số (`\__faststats_split_pair:nNN`)
Khi người dùng nhập `{1/2}/5` hoặc `{3/4}/{1/8}`, dấu `/` bên trong `{...}` là phép chia phân số, còn dấu `/` ở ngoài là dấu tách cặp.
* **Cài đặt hàm `\__faststats_split_pair:nNN {<item>} \l_first_tl \l_second_tl`:**
  1. Dùng `\seq_set_split:Nnn \l__faststats_tmpa_seq { / } {#1}`. *(Lưu ý: `\seq_set_split:Nnn` của `expl3` tự động bảo vệ nội dung bên trong `{...}`, nên `{1/2}/5` sẽ được tách chính xác thành 2 phần tử `1/2` và `5`)*.
  2. Kiểm tra `\seq_count:N \l__faststats_tmpa_seq`:
     * Nếu `< 2`: Gọi `\msg_error:nnn { faststats } { malformed-pair } {#1}`.
     * Nếu `> 2`: Gọi `\msg_error:nnn { faststats } { ambiguous-slash } {#1}` (do người dùng viết `1/2/5` mà quên bọc `{1/2}/5`).
     * Nếu `= 2`: Gán `#2` là phần tử 1 (`\seq_item:Nn \l__faststats_tmpa_seq {1}`) và `#3` là phần tử 2 (`\seq_item:Nn \l__faststats_tmpa_seq {2}`).

##### Bước 1.3: Thuật toán Sắp xếp Đồng bộ & Gom trùng (`\__faststats_sort_and_merge:NNN`)
Dành cho dữ liệu định lượng (`raw` và `freq`): nhận vào một danh sách các cặp giá trị–trọng số chưa sắp xếp, trả về các `seq` đã sắp xếp tăng dần theo $x_i$ và đã cộng dồn trọng số $w_i$ nếu $|x_a - x_b| < 10^{-12}$.
* **Cài đặt hàm `\__faststats_sort_and_merge_pairs:NNN \l_in_val_seq \l_in_wt_seq {<id>}`:**
  1. Ghép từng cặp chỉ số $j = 1 \dots m$ thành phần tử dạng `{<val_fp>}{<wt_fp>}` lưu vào `\l__faststats_tmpa_seq`.
  2. Sắp xếp `\l__faststats_tmpa_seq` bằng `\seq_sort:Nn \l__faststats_tmpa_seq`:
     ```latex
     \seq_sort:Nn \l__faststats_tmpa_seq
       {
         \fp_compare:nNnTF { \use_i:nn ##1 } > { \use_i:nn ##2 }
           { \sort_return_swapped: }
           { \sort_return_same: }
       }
     ```
  3. **Gom trùng (Merge duplicates):** Duyệt qua `\l__faststats_tmpa_seq` đã sắp xếp:
     * Giữ biến `\l__faststats_curr_val_fp` và `\l__faststats_curr_wt_fp`.
     * Với phần tử tiếp theo `{v}{w}`: kiểm tra `\fp_compare:nNnTF { abs(v - \l__faststats_curr_val_fp) } < { 1e-12 }`:
       * Nếu **Đúng** (trùng giá trị): Cộng dồn `\fp_add:Nn \l__faststats_curr_wt_fp {w}`.
       * Nếu **Sai** (sang giá trị mới): Đẩy `\l__faststats_curr_val_fp` vào `g__faststats_#3_values_fp_seq` (và `labels_seq`), đẩy `\l__faststats_curr_wt_fp` vào `g__faststats_#3_weights_fp_seq`, rồi cập nhật `curr_val = v`, `curr_wt = w`.
     * Kết thúc vòng lặp, đẩy phần tử cuối cùng vào các `seq` toàn cục của `#3`.

##### Bước 1.4: Nâng cấp Toàn diện `\faststats_rebuild_cache:n {<id>}` (Eager-Compute Engine)
Hàm này được gọi tự động ở cuối mọi Constructor. AI phải cài đặt đầy đủ 4 bước tính toán sau vào `\faststats_rebuild_cache:n {<id>}`:

* **Bước 1.4.1 — Tính Tần số Tích lũy & Tương đối:**
  * Duyệt `g__faststats_#1_weights_fp_seq` ($i = 1 \dots k$, với $k = \seq_count:c {g__faststats_#1_values_fp_seq}$):
    * Cộng dồn $cf_i = cf_{i-1} + w_i$, đẩy vào `g__faststats_#1_cum_weights_fp_seq`.
  * Đặt tổng cỡ mẫu $N = cf_k$. Nếu $N \le 0$, bắn lỗi `faststats/zero-total-weight`.
  * Lưu `n_total -> N` vào `meta_prop`, `n -> N` và `k -> k` vào `metrics_prop`.
  * Duyệt lại $i = 1 \dots k$: tính $f_i = \fp_eval:n { w_i / N }$, đẩy vào `g__faststats_#1_rel_weights_fp_seq`.

* **Bước 1.4.2 — Tìm Mốt (`mode`, `modal_class`, `max_freq`) cho mọi `type` (`raw`, `freq`, `categorical`):**
  * Tìm trọng số lớn nhất $w_{\max} = \max_{1 \le i \le k} w_i$ và trọng số nhỏ nhất $w_{\min} = \min_{1 \le i \le k} w_i$. Lưu `max_freq -> w_max` vào `metrics_prop`.
  * Nếu $k > 1$ và $\fp_compare:nNnTF { abs(w_{\max} - w_{\min}) } < { 1e-12 }$ (tức mọi giá trị xuất hiện với tần số bằng nhau hoàn toàn):
    * Đặt `mode -> {}` (rỗng) và `modal_class -> {}` vào `metrics_prop`.
  * Ngược lại, duyệt $i = 1 \dots k$: mọi vị trí có $|w_i - w_{\max}| < 10^{-12}$ thì thu thập `labels_seq[i]` vào một `clist` tạm. Ghi `clist` này vào cả `metrics_prop[mode]` và `metrics_prop[modal_class]`.
  * **Lưu ý:** Nếu `type = categorical`, dừng quá trình tính toán tại đây (vì dữ liệu định tính không có trung bình, trung vị, phương sai).

* **Bước 1.4.3 — Tính các Mô-men, Trung bình, Phương sai, Skewness, Kurtosis (cho `raw`, `freq`):**
  * Duyệt $i = 1 \dots k$ với $x_i = \text{values}[i]$ và $w_i = \text{weights}[i]$:
    * Tính $\text{sum\_x} = \sum w_i x_i$, $\text{sum\_x\_sq} = \sum w_i x_i^2$, $\bar{x} = \text{sum\_x} / N$.
    * Kiểm tra nếu mọi $x_i > 0$: tính $\text{geo\_mean} = \exp\left(\frac{1}{N}\sum w_i \ln x_i\right)$. Nếu có $x_i \le 0$, lưu `geo_mean -> NaN`.
    * Kiểm tra nếu mọi $x_i \ne 0$ và $\sum (w_i / x_i) \ne 0$: tính $\text{harmonic\_mean} = \frac{N}{\sum (w_i / x_i)}$. Ngược lại lưu `harmonic_mean -> NaN`.
  * Duyệt lượt 2 ($i = 1 \dots k$) với $d_i = x_i - \bar{x}$:
    * Tính $\text{mad} = \frac{1}{N}\sum w_i |d_i|$.
    * Tính $SS = \text{sum\_dev\_sq} = \sum w_i d_i^2$, $M_3 = \sum w_i d_i^3$, $M_4 = \sum w_i d_i^4$.
    * Phương sai tổng thể: $\text{var\_pop} = SS / N$, $\text{sd\_pop} = \sqrt{\text{var\_pop}}$.
    * Phương sai mẫu hiệu chỉnh: Nếu $N > 1$, $\text{var\_sample} = SS / (N - 1)$, $\text{sd\_sample} = \sqrt{\text{var\_sample}}$, $\text{sem} = \text{sd\_sample} / \sqrt{N}$. Nếu $N \le 1$, lưu `var_sample -> NaN`, `sd_sample -> NaN`, `sem -> NaN`.
    * Hệ số biến thiên: Nếu $\bar{x} \ne 0$, lưu `cv_pop = sd_pop / abs(mean)` và `cv_sample = sd_sample / abs(mean)`.
    * Hình dạng: Nếu $\text{var\_pop} > 0$, tính $\text{skewness} = \frac{M_3 / N}{\text{var\_pop}^{1.5}}$ và $\text{kurtosis} = \frac{M_4 / N}{\text{var\_pop}^2} - 3$.
  * Tìm `min` $= \min_i x_i$, `max` $= \max_i x_i$, `range` $= \text{max} - \text{min}$. (Lưu ý: dùng vòng lặp tìm min/max thực tế để hỗ trợ cả `RawUnsorted`!).

* **Bước 1.4.4 — Thuật toán Tính Trung vị, Tứ phân vị & Ngoại lệ Chuẩn SGK Toán 10 (`raw`, `freq`):**
  * **Lưu ý cho `RawUnsorted`:** Để tính phân vị, nếu `meta_prop[sorted]` là `false`, phải copy `values_fp_seq` và `weights_fp_seq` ra biến tạm rồi sắp xếp tăng dần trước khi tìm vị trí phần tử!
  * **Hàm phụ trợ truy xuất phần tử thứ $p$ trên dãy đã bung $N$ phần tử (`\__faststats_get_order_stat:nnN {<id>} {<pos_fp>} \l_out_fp`):**
    * Cho vị trí thực $pos \in [1, N]$. Đặt $idx_1 = \lfloor pos \rfloor$, $idx_2 = \lceil pos \rceil$, $\gamma = pos - idx_1$.
    * Tìm giá trị $x_{(idx_1)}$ bằng cách duyệt `cum_weights_fp_seq`: tìm chỉ số nhóm $m$ đầu tiên có $cf_m \ge idx_1$, suy ra $x_{(idx_1)} = \text{values}[m]$. Tương tự tìm $x_{(idx_2)}$.
    * Nội suy: `#3 = x_{(idx_1)} + \gamma \cdot (x_{(idx_2)} - x_{(idx_1)})`.
  * **Tính Trung vị ($M_e = Q_2$) và Tứ phân vị ($Q_1, Q_3$) theo `meta_prop[quantile_method]`:**
    1. **Chế độ `legacy` (Mặc định — Chuẩn SGK Toán 10 Việt Nam khi $N$ nguyên $\ge 2$):**
       * Trung vị của một đoạn gồm $M$ phần tử bắt đầu từ vị trí dịch chuyển `offset` ($0$-based):
         * Nếu $M$ lẻ: lấy phần tử tại vị trí `offset + (M + 1) / 2`.
         * Nếu $M$ chẵn: lấy trung bình cộng của 2 phần tử tại `offset + M / 2` và `offset + M / 2 + 1`.
       * Áp dụng cho toàn mẫu ($M = N, \text{offset} = 0$) $\rightarrow$ thu được `median` ($Q_2$).
       * Chia đôi mẫu: đặt $M_{\text{half}} = \lfloor N / 2 \rfloor$.
         * Nửa dưới có $M_{\text{half}}$ phần tử, `offset = 0` $\rightarrow$ trung vị nửa dưới là `q1`.
         * Nửa trên có $M_{\text{half}}$ phần tử, `offset = N - M_{\text{half}}` $\rightarrow$ trung vị nửa trên là `q3`.
       * *(Trường hợp biên: nếu $N = 1$ hoặc $N$ không nguyên do quy đổi từ `RelFreq`, tự động chuyển sang công thức `inclusive` bên dưới).*
    2. **Chế độ `inclusive` (Type 7 / `PERCENTILE.INC`):**
       * Với $q \in \{0.25, 0.50, 0.75\}$: tính vị trí $pos = 1 + q(N - 1)$, gọi `\__faststats_get_order_stat:nnN` để lấy `q1`, `median` (`q2`), `q3`.
    3. **Chế độ `exclusive` (Type 6 / `PERCENTILE.EXC`):**
       * Với $q \in \{0.25, 0.50, 0.75\}$: tính vị trí $pos = \max(1, \min(N, q(N + 1)))$, gọi `\__faststats_get_order_stat:nnN` để lấy `q1`, `median` (`q2`), `q3`.
  * **Tính $\Delta_Q$ và Giá trị Ngoại lệ (Outliers):**
    * $\text{iqr} = Q_3 - Q_1$.
    * Nếu $Q_3 + Q_1 \ne 0$, $\text{quartile\_coeff} = (Q_3 - Q_1) / (Q_3 + Q_1)$.
    * Hàng rào: $\text{lower\_fence} = Q_1 - 1.5 \cdot \text{iqr}$, $\text{upper\_fence} = Q_3 + 1.5 \cdot \text{iqr}$.
    * Duyệt $i = 1 \dots k$: nếu $x_i < \text{lower\_fence}$ hoặc $x_i > \text{upper\_fence}$:
      * Cộng dồn $w_i$ vào `\l__faststats_outlier_count_fp`.
      * Đưa $x_i$ vào danh sách `outliers` (nếu $w_i$ là số nguyên dương $\ge 1$, lặp lại $x_i$ đúng $w_i$ lần trong `clist` để khớp định nghĩa quan sát ngoại lệ; nếu $w_i$ không nguyên, ghi 1 lần).
    * Lưu `iqr`, `quartile_coeff`, `lower_fence`, `upper_fence`, `outliers`, `outlier_count` vào `metrics_prop`.

---

#### FILE 2: `module1/faststats-m1-discrete.code.tex` (16 Constructors Nhóm 1)

Mọi Constructor dưới đây đều có:
* **Tầng Document (`\StatCreate...{#1}`):** Nhận danh sách `key=value` (dùng `\keys_set:nn` với bộ khóa riêng hoặc bộ khóa dùng chung `faststats / create`).
* **Tầng `expl3` (`\faststats_create_...:nn` / `:nnn` / `:nnnn`):** Nhận tham số vị trí, thực thi logic và kết thúc bằng lệnh gọi `\faststats_rebuild_cache:n {<id>}`.

##### Danh sách Khóa `l3keys` cho Constructors Nhóm 1 (`faststats / create_discrete`)
AI định nghĩa một bộ khóa thống nhất `faststats / create_discrete` gồm các khóa:
* `id .tl_set:N = \l__faststats_id_tl`
* `values .tl_set:N = \l__faststats_values_tl`
* `weights .tl_set:N = \l__faststats_weights_tl`
* `rel_weights .tl_set:N = \l__faststats_relweights_tl`
* `labels .tl_set:N = \l__faststats_labels_tl`
* `items .tl_set:N = \l__faststats_items_tl`
* `data .tl_set:N = \l__faststats_data_tl`
* `n .tl_set:N = \l__faststats_n_tl`
* `a .tl_set:N = \l__faststats_a_tl`
* `b .tl_set:N = \l__faststats_b_tl`
* `step .tl_set:N = \l__faststats_step_tl` (mặc định `1`)
* `sort .tl_set:N = \l__faststats_sort_tl` (mặc định `first`)

##### Đặc tả Logic 16 Constructors:

1. **`\StatCreateRaw{id=<id>, values={<x1, x2, ...>}}`** (hỗ trợ cả khóa `data={...}` làm alias cho `values`):
   * **`expl3`:** `\faststats_create_raw:nn {<id>} {<clist_values>}`
   * **Logic:** Kiểm tra `<clist_values>` không rỗng. Khởi tạo `\__faststats_init_dataset:nn {#1} {raw}`. Đặt `meta_prop[sorted] = true`. Đánh giá từng phần tử qua `\__faststats_eval_fp:nN` với trọng số `1`, gọi `\__faststats_sort_and_merge_pairs:NNN` rồi gọi `\faststats_rebuild_cache:n {#1}`.

2. **`\StatCreateRawUnsorted{id=<id>, values={<x1, x2, ...>}}`**:
   * **`expl3`:** `\faststats_create_raw_unsorted:nn {<id>} {<clist_values>}`
   * **Logic:** Khởi tạo `type = raw`, đặt `meta_prop[sorted] = false`. Duyệt `<clist_values>`, đánh giá `fp` từng phần tử, đẩy thẳng vào `values_fp_seq`, `labels_seq` và đẩy `1` vào `weights_fp_seq` (không sắp xếp, không gom trùng). Gọi `\faststats_rebuild_cache:n {#1}`.

3. **`\StatCreateRawRepeat{id=<id>, data={<n1*x1, x2, n3*x3, ...>}}`**:
   * **`expl3`:** `\faststats_create_raw_repeat:nn {<id>} {<clist_items>}`
   * **Logic:** Khởi tạo `type = raw`, `sorted = true`. Với mỗi phần tử trong `<clist_items>`, kiểm tra có dấu `*` ở cấp ngoài cùng không (dùng `\seq_set_split:Nnn \l__faststats_tmpa_seq { * } {##1}`):
     * Nếu có 2 phần (`<count>*<val>`): kiểm tra `<count>` là số nguyên dương $\ge 1$ (nếu sai hoặc $\le 0$, bắn lỗi `faststats/invalid-repeat-count`), đánh giá `<val>` thành `fp`, ghi cặp `(<val>, <count>)`.
     * Nếu chỉ có 1 phần (`<val>`): đánh giá `<val>` thành `fp`, ghi cặp `(<val>, 1)`.
     * Gọi `\__faststats_sort_and_merge_pairs:NNN` và `\faststats_rebuild_cache:n {#1}`.

4. **`\StatCreateRawRange{id=<id>, a=<fp>, b=<fp>, step=<fp>}`**:
   * **`expl3`:** `\faststats_create_raw_range:nnnn {<id>} {<a_fp>} {<b_fp>} {<step_fp>}`
   * **Logic:** Đánh giá $a, b, s = \text{step}$ (nếu `#4` rỗng thì $s = 1$). Kiểm tra: nếu $s = 0$ hoặc $(a < b \text{ và } s < 0)$ hoặc $(a > b \text{ và } s > 0)$, bắn lỗi `faststats/invalid-step`. Tính số phần tử dự kiến $m = \lfloor (b - a)/s \rfloor + 1$; nếu $m > 10000$, bắn lỗi `faststats/range-overflow`. Sinh các giá trị $x_i = a + (i-1)s$ với trọng số `1`, gọi `\__faststats_sort_and_merge_pairs:NNN` và `\faststats_rebuild_cache:n {#1}`.

5. **`\StatCreateRawMatrix{id=<id>, data={<row1_clist; row2_clist; ...>}}`**:
   * **`expl3`:** `\faststats_create_raw_matrix:nn {<id>} {<matrix_rows_tl>}`
   * **Logic:** Thay thế toàn bộ dấu `;` trong `<matrix_rows_tl>` bằng dấu `,` (dùng `\tl_replace_all:Nnn`), lọc bỏ các phần tử rỗng do dấu `;` cuối dòng, rồi chuyển thẳng vào `\faststats_create_raw:nn {#1} {<flattened_clist>}`.

6. **`\StatCreateFreq{id=<id>, data={<x1/n1, x2/n2, ...>}}`**:
   * **`expl3`:** `\faststats_create_freq:nn {<id>} {<clist_pairs>}`
   * **Logic:** Khởi tạo `type = freq`, `sorted = true`. Duyệt từng phần tử trong `<clist_pairs>`, tách bằng `\__faststats_split_pair:nNN {##1} \l_x_tl \l_n_tl`. Đánh giá $x_i$ và $n_i$. Nếu $n_i < 0$, bắn lỗi `faststats/negative-weight`. (Nếu $n_i = 0$ vẫn cho phép nạp hoặc giữ nguyên). Gọi `\__faststats_sort_and_merge_pairs:NNN` và `\faststats_rebuild_cache:n {#1}`.

7. **`\StatCreateFreqLists{id=<id>, values={<x1, ...>}, weights={<n1, ...>}}`**:
   * **`expl3`:** `\faststats_create_freq_lists:nnn {<id>} {<clist_values>} {<clist_weights>}`
   * **Logic:** Chuyển 2 `clist` thành 2 `seq`. Nếu độ dài khác nhau (hoặc bằng 0), bắn lỗi `faststats/length-mismatch` (hoặc `empty-input`). Đánh giá từng cặp $(x_i, n_i)$, kiểm tra $n_i \ge 0$, gọi `\__faststats_sort_and_merge_pairs:NNN` và `\faststats_rebuild_cache:n {#1}`.

8. **`\StatCreateFreqTable{id=<id>, data={<x1, ..., xk; n1, ..., nk>}}`**:
   * **`expl3`:** `\faststats_create_freq_table:nn {<id>} {<table_tl>}`
   * **Logic:** Dùng `\seq_set_split:Nnn \l__faststats_tmpa_seq { ; } {#2}`. Nếu số phần tử khác `2`, bắn lỗi `faststats/malformed-table`. Gọi `\faststats_create_freq_lists:nnn {#1} { \seq_item:Nn \l__faststats_tmpa_seq {1} } { \seq_item:Nn \l__faststats_tmpa_seq {2} }`.

9. **`\StatCreateFreqFromTally{id=<id>, data={<x1/tally1, x2/tally2, ...>}}`**:
   * **`expl3`:** `\faststats_create_freq_from_tally:nn {<id>} {<clist_tally_pairs>}`
   * **Logic:** Duyệt từng cặp, tách `x_i` và chuỗi `tally_i`. Trong `tally_i`, xóa mọi khoảng trắng. Kiểm tra xem `tally_i` có chứa ký tự nào ngoài `|`, `/`, `\`, `I` không (dùng `\regex_match:nnTF { \A [\|\/\\I]* \Z }`). Nếu có ký tự lạ $\rightarrow$ bắn lỗi `faststats/invalid-tally-char`. Đếm số ký tự bằng `\tl_count:N` làm tần số $n_i$. Sau đó sắp xếp, gom trùng và gọi `\faststats_rebuild_cache:n {#1}` với `type = freq`.

10. **`\StatCreateRelFreq{id=<id>, n=<N>, data={<x1/f1, x2/f2, ...>}}`**:
    * **`expl3`:** `\faststats_create_rel_freq:nnn {<id>} {<n_total_fp>} {<clist_pairs>}`
    * **Logic:** Nếu `<n_total_fp>` rỗng hoặc bằng `0`, đặt $N = 1$ và `is_normalized = true`; ngược lại đánh giá $N > 0$. Tách từng cặp `x_i/f_i`, đánh giá $f_i$ qua `\__faststats_eval_fp:nN` (hỗ trợ `25%` $\rightarrow$ `0.25`). Kiểm tra $0 \le f_i \le 1$ (sai $\rightarrow$ `faststats/invalid-probability`). Tính tổng $\sum f_i$: nếu $\left|\sum f_i - 1\right| > 10^{-6}$, phát cảnh báo `\msg_warning:nnnn { faststats } { relfreq-sum-mismatch } {#1} {<sum>}`. Quy đổi $n_i = f_i \cdot N$, sắp xếp, gom trùng (`type = freq`) và gọi `\faststats_rebuild_cache:n {#1}`.

11. **`\StatCreateRelFreqLists{id=<id>, n=<N>, values={<x1, ...>}, rel_weights={<f1, ...>}}`**:
    * **`expl3`:** `\faststats_create_rel_freq_lists:nnnn {<id>} {<n_total_fp>} {<clist_values>} {<clist_relfreqs>}`
    * **Logic:** Kiểm tra 2 danh sách cùng độ dài, ghép từng cặp `x_i/f_i` và xử lý giống hệt `\StatCreateRelFreq`.

12. **`\StatCreateCumFreq{id=<id>, data={<x1/cf1, x2/cf2, ...>}}`**:
    * **`expl3`:** `\faststats_create_cum_freq:nn {<id>} {<clist_pairs>}`
    * **Logic:** Tách từng cặp `(x_i, cf_i)`, sắp xếp tăng dần theo $x_i$ (không cộng dồn `cf_i`). Kiểm tra $cf_1 \ge 0$ và với mọi $i \ge 2$: $cf_i \ge cf_{i-1} - 10^{-12}$ (nếu vi phạm $\rightarrow$ bắn lỗi `faststats/non-monotonic-cumfreq`). Khôi phục $n_1 = cf_1$ và $n_i = \max(0, cf_i - cf_{i-1})$, ghi vào dataset `type = freq` và gọi `\faststats_rebuild_cache:n {#1}`.

13. **`\StatCreateCumRelFreq{id=<id>, n=<N>, data={<x1/crf1, x2/crf2, ...>}}`**:
    * **`expl3`:** `\faststats_create_cum_rel_freq:nnn {<id>} {<n_total_fp>} {<clist_pairs>}`
    * **Logic:** Xử lý `<N>` giống `\StatCreateRelFreq`. Tách và sắp xếp theo $x_i$. Đánh giá $crf_i$ (hỗ trợ `%`). Kiểm tra $0 \le crf_1 \le crf_2 \le \dots \le crf_k \le 1 + 10^{-6}$ (sai $\rightarrow$ `non-monotonic-cumfreq` hoặc `invalid-probability`). Nếu $|crf_k - 1| > 10^{-6}$, cảnh báo `relfreq-sum-mismatch`. Khôi phục $f_1 = crf_1$, $f_i = crf_i - crf_{i-1}$, tính $n_i = f_i \cdot N$ và gọi `\faststats_rebuild_cache:n {#1}`.

14. **`\StatCreateCategorical{id=<id>, data={<label1/n1, label2/n2, ...>}}`**:
    * **`expl3`:** `\faststats_create_categorical:nn {<id>} {<clist_pairs>}`
    * **Logic:** Khởi tạo `type = categorical`. Duyệt `<clist_pairs>`, tách `<label>` và `<n>`. Nếu `<label>` rỗng $\rightarrow$ báo lỗi `faststats/empty-label`. Nếu $n < 0 \rightarrow$ báo lỗi `faststats/negative-weight`. Nếu `<label>` đã xuất hiện trước đó, cộng dồn $n$ vào vị trí đầu tiên của `<label>`; nếu chưa, thêm mới vào cuối (giữ nguyên thứ tự xuất hiện). Sau khi gom xong $k$ nhãn, điền `1, 2, ..., k` vào `values_fp_seq`, điền nhãn vào `labels_seq`, tần số vào `weights_fp_seq` và gọi `\faststats_rebuild_cache:n {#1}`.

15. **`\StatCreateCategoricalLists{id=<id>, labels={<l1, ...>}, weights={<n1, ...>}}`**:
    * **`expl3`:** `\faststats_create_categorical_lists:nnn {<id>} {<clist_labels>} {<clist_weights>}`
    * **Logic:** Kiểm tra 2 danh sách cùng độ dài, ghép và xử lý giống hệt `\StatCreateCategorical`.

16. **`\StatCreateCategoricalRaw{id=<id>, items={<item1, item2, ...>}, sort=<first|freq_desc|freq_asc|alpha>}`**:
    * **`expl3`:** `\faststats_create_categorical_raw:nnn {<id>} {<clist_items>} {<sort_mode_tl>}`
    * **Logic:**
      * Kiểm tra `<clist_items>` không rỗng; nếu có phần tử rỗng giữa hai dấu phẩy (`A, , B`) $\rightarrow$ bắn lỗi `faststats/empty-label`.
      * Đếm tần số xuất hiện của từng nhãn duy nhất theo thứ tự xuất hiện lần đầu (`first`).
      * Kiểm tra `<sort_mode_tl>` (mặc định `first` nếu rỗng):
        * `first`: Giữ nguyên thứ tự xuất hiện lần đầu.
        * `freq_desc`: Sắp xếp các cặp `(label, freq)` theo `freq` giảm dần.
        * `freq_asc`: Sắp xếp theo `freq` tăng dần.
        * `alpha`: Sắp xếp theo thứ tự từ điển của `label` (dùng `\str_compare:nNnTF`).
        * Giá trị khác $\rightarrow$ bắn lỗi `faststats/invalid-option`.
      * Ghi vào `labels_seq`, `values_fp_seq` ($1 \dots k$), `weights_fp_seq` (`type = categorical`) và gọi `\faststats_rebuild_cache:n {#1}`.

---

#### FILE 3: `module2/faststats-m2-getters.code.tex` (Cơ chế Làm tròn & 38 Expandable Getters)

##### Bước 3.1: Hàm Làm tròn Động Khả mở rộng (`\__faststats_format_fp:nnn`)
* **Chữ ký:** `\__faststats_format_fp:nnn {<id>} {<round_override_tl>} {<raw_fp_val>}` (★ EXPANDABLE)
* **Logic thực thi:**
  1. Nếu `<raw_fp_val>` rỗng hoặc bằng `NaN`, trả về `<raw_fp_val>`.
  2. Xác định số chữ số làm tròn `<r>`:
     * Nếu `<round_override_tl>` khác rỗng $\rightarrow$ dùng `<round_override_tl>`.
     * Ngược lại $\rightarrow$ lấy `\faststats_get_meta:nnn {<id>} {round} {-1}`.
  3. Kiểm tra `\int_compare:nNnTF { <r> } < { 0 }`:
     * Nếu `< 0` (tức `-1`): trả về `\fp_eval:n { <raw_fp_val> }` (16 chữ số nguyên bản).
     * Nếu `\ge 0`: trả về `\fp_eval:n { round( <raw_fp_val>, <r> ) }`.

##### Bước 3.2: Macro Khung (Template) cho các Getter đọc trực tiếp từ `metrics_prop`
Để tránh lặp code và đảm bảo 100% tính đồng nhất, hầu hết các Getter đơn trị đọc từ `metrics_prop` đều tuân theo mẫu thiết kế 2 tầng sau:
```latex
% 1. Tầng expl3 Expandable: \faststats_get_<metric>:nn {<id>} {<round>}
\cs_new:Npn \faststats_get_<metric>:nn #1#2
  {
    \__faststats_format_fp:nnn {#1} {#2}
      { \prop_item:cn { g__faststats_#1_metrics_prop } { <metric_key> } }
  }
% 2. Tầng expl3 Gán biến: \faststats_get_<metric>:nnN {<id>} {<round>} \l_out_tl
\cs_new_protected:Npn \faststats_get_<metric>:nnN #1#2#3
  {
    \__faststats_assert_exists:nTF {#1}
      { \tl_set:Nx #3 { \faststats_get_<metric>:nn {#1} {#2} } }
      { \tl_clear:N #3 }
  }
% 3. Tầng Document Expandable (Key-Value & Shorthand): \Stat<Metric>{id=..., round=...}
\NewExpandableDocumentCommand \Stat<Metric> { m }
  {
    \faststats_get_<metric>:nn
      { \__faststats_kv_extract:nnn {#1} { id } { } }
      { \__faststats_kv_extract:nnn {#1} { round } { } }
  }
```

##### Bước 3.3: Danh mục 38 Getters cần cài đặt đầy đủ trong Phase 2

###### A. Nhóm 1 — Kích thước, Tần số & Truy xuất Phần tử (11 Getters)
1. `\StatN{id=<id>, round=<int>}` $\leftrightarrow$ `\faststats_get_n:nn` / `:nnN` (đọc khóa `n` từ `metrics_prop`).
2. `\StatGroupCount{id=<id>}` $\leftrightarrow$ `\faststats_get_group_count:n` / `:nN` (trả về `\seq_count:c { g__faststats_#1_values_fp_seq }`).
3. `\StatValAt{id=<id>, index=<i>, round=<int>}` $\leftrightarrow$ `\faststats_get_val_at:nnn {<id>} {<i>} {<round>}` / `:nnnN`:
   * Lấy `\seq_item:cn { g__faststats_#1_values_fp_seq } {#2}` rồi bọc qua `\__faststats_format_fp:nnn`.
4. `\StatLabelAt{id=<id>, index=<i>}` $\leftrightarrow$ `\faststats_get_label_at:nn {<id>} {<i>}` / `:nnN`:
   * Trả về `\seq_item:cn { g__faststats_#1_labels_seq } {#2}` (không làm tròn vì là chuỗi nhãn).
5. `\StatFreqAt{id=<id>, index=<i>, round=<int>}` $\leftrightarrow$ `\faststats_get_freq_at:nnn` / `:nnnN` (đọc `weights_fp_seq[i]`).
6. `\StatRelFreqAt{id=<id>, index=<i>, round=<int>}` $\leftrightarrow$ `\faststats_get_rel_freq_at:nnn` / `:nnnN` (đọc `rel_weights_fp_seq[i]`).
7. `\StatPercentAt{id=<id>, index=<i>, round=<int>}` $\leftrightarrow$ `\faststats_get_percent_at:nnn` / `:nnnN` (tính `100 * rel_weights_fp_seq[i]` rồi làm tròn).
8. `\StatCumFreqAt{id=<id>, index=<i>, round=<int>}` $\leftrightarrow$ `\faststats_get_cum_freq_at:nnn` / `:nnnN` (đọc `cum_weights_fp_seq[i]`).
9. `\StatFreqOf{id=<id>, x=<fp>, round=<int>}` $\leftrightarrow$ `\faststats_get_freq_of:nnn {<id>} {<x_fp>} {<round>}` / `:nnnN`:
   * Duyệt expandable từ $i = 1 \dots k$: cộng tổng các `weights_fp_seq[i]` tại những vị trí có `abs(values_fp_seq[i] - (<x_fp>)) < 1e-12` (trả về `0` nếu không khớp giá trị nào).
10. `\StatCumFreqOf{id=<id>, x=<fp>, round=<int>}` $\leftrightarrow$ `\faststats_get_cum_freq_of:nnn {<id>} {<x_fp>} {<round>}` / `:nnnN`:
    * Duyệt expandable từ $i = 1 \dots k$: cộng tổng các `weights_fp_seq[i]` tại những vị trí có `values_fp_seq[i] <= (<x_fp>) + 1e-12`.
11. *(Dự phòng cho Phase 3)*: Khai báo sẵn chữ ký `\StatLowerAt`, `\StatUpperAt`, `\StatBinWidthAt`, `\StatDensityAt` (hiện đọc từ `lower_fp_seq` / `upper_fp_seq`).

###### B. Nhóm 2 — Xu thế Trung tâm (7 Getters)
12. `\StatMean{id=<id>, round=<int>}` $\leftrightarrow$ `\faststats_get_mean:nn` / `:nnN` (khóa `mean`).
13. `\StatGeoMean{id=<id>, round=<int>}` $\leftrightarrow$ `\faststats_get_geo_mean:nn` / `:nnN` (khóa `geo_mean`).
14. `\StatHarmonicMean{id=<id>, round=<int>}` $\leftrightarrow$ `\faststats_get_harmonic_mean:nn` / `:nnN` (khóa `harmonic_mean`).
15. `\StatTrimmedMean{id=<id>, alpha=<fp>, round=<int>}` $\leftrightarrow$ `\faststats_get_trimmed_mean:nnn {<id>} {<alpha_fp>} {<round>}` / `:nnnN`:
    * Tính expandable: Đặt $m = \fp_eval:n { floor( (<alpha_fp>) * N ) }$. Duyệt qua các phần tử đã sắp xếp từ chỉ số quan sát $m + 1$ đến $N - m$, tính tổng chia cho $(N - 2m)$ rồi làm tròn.
16. `\StatMedian{id=<id>, round=<int>}` $\leftrightarrow$ `\faststats_get_median:nn` / `:nnN` (khóa `median`).
17. `\StatMode{id=<id>, round=<int>}` $\leftrightarrow$ `\faststats_get_mode:nn` / `:nnN` (đọc `metrics_prop[mode]`; nếu `type` là `raw`/`freq` và `round >= 0`, làm tròn từng phần tử trong `clist`).
18. `\StatModalClass{id=<id>}` $\leftrightarrow$ `\faststats_get_modal_class:n` / `:nN` và `\StatMaxFreq{id=<id>, round=<int>}` $\leftrightarrow$ `\faststats_get_max_freq:nn` / `:nnN`.

###### C. Nhóm 3 — Phân vị, Ngoại lệ & Hình dạng Phân phối (15 Getters)
19. `\StatQuartile{id=<id>, r=<1|2|3>, round=<int>}` $\leftrightarrow$ `\faststats_get_quartile:nnn {<id>} {<r>} {<round>}` / `:nnnN`:
    * Ánh xạ $r=1 \rightarrow \text{khóa } \texttt{q1}$, $r=2 \rightarrow \texttt{median}$, $r=3 \rightarrow \texttt{q3}$.
20. `\StatDecile{id=<id>, d=<1..9>, round=<int>}` $\leftrightarrow$ `\faststats_get_decile:nnn {<id>} {<d>} {<round>}` / `:nnnN`:
    * Chuyển tiếp sang `\faststats_get_percentile:nnn {#1} { (#2) * 10 } {#3}`.
21. `\StatPercentile{id=<id>, p=<fp>, round=<int>}` $\leftrightarrow$ `\faststats_get_percentile:nnn {<id>} {<p_fp>} {<round>}` / `:nnnN`:
    * Tính expandable theo công thức `inclusive` ($pos = 1 + \frac{p}{100}(N - 1)$) hoặc `exclusive` tùy theo `meta_prop[quantile_method]` bằng hàm tìm bậc thống kê expandable trên `cum_weights_fp_seq` và `values_fp_seq`.
22. `\StatMin{id=<id>, round=<int>}` $\leftrightarrow$ `\faststats_get_min:nn` / `:nnN` (khóa `min`).
23. `\StatMax{id=<id>, round=<int>}` $\leftrightarrow$ `\faststats_get_max:nn` / `:nnN` (khóa `max`).
24. `\StatRange{id=<id>, round=<int>}` $\leftrightarrow$ `\faststats_get_range:nn` / `:nnN` (khóa `range`).
25. `\StatIQR{id=<id>, round=<int>}` $\leftrightarrow$ `\faststats_get_iqr:nn` / `:nnN` (khóa `iqr`).
26. `\StatQuartileCoeff{id=<id>, round=<int>}` $\leftrightarrow$ `\faststats_get_quartile_coeff:nn` / `:nnN` (khóa `quartile_coeff`).
27. `\StatLowerFence{id=<id>, round=<int>}` $\leftrightarrow$ `\faststats_get_lower_fence:nn` / `:nnN` (khóa `lower_fence`).
28. `\StatUpperFence{id=<id>, round=<int>}` $\leftrightarrow$ `\faststats_get_upper_fence:nn` / `:nnN` (khóa `upper_fence`).
29. `\StatOutlierBounds{id=<id>, round=<int>}` $\leftrightarrow$ `\faststats_get_outlier_bounds:nn` / `:nnN` (trả về `{<LowerFence>, <UpperFence>}`).
30. `\StatOutliers{id=<id>, round=<int>}` $\leftrightarrow$ `\faststats_get_outliers:nn` / `:nnN` (khóa `outliers`).
31. `\StatOutlierCount{id=<id>}` $\leftrightarrow$ `\faststats_get_outlier_count:n` / `:nN` (khóa `outlier_count`).
32. `\StatSkewness{id=<id>, round=<int>}` $\leftrightarrow$ `\faststats_get_skewness:nn` / `:nnN` (khóa `skewness`).
33. `\StatKurtosis{id=<id>, round=<int>}` $\leftrightarrow$ `\faststats_get_kurtosis:nn` / `:nnN` (khóa `kurtosis`).

###### D. Nhóm 4 — Mức độ Phân tán & Sai số (10 Getters)
34. `\StatSumX{id=<id>, round=<int>}` (khóa `sum_x`), `\StatSumXSq{id=<id>, round=<int>}` (khóa `sum_x_sq`), `\StatSumDevSq{id=<id>, round=<int>}` (khóa `sum_dev_sq`), `\StatMAD{id=<id>, round=<int>}` (khóa `mad`).
35. `\StatVarPop{id=<id>, round=<int>}` (khóa `var_pop`), `\StatSDPop{id=<id>, round=<int>}` (khóa `sd_pop`).
36. `\StatVarSample{id=<id>, round=<int>}` (khóa `var_sample`), `\StatSDSample{id=<id>, round=<int>}` (khóa `sd_sample`).
37. `\StatCV{id=<id>, mode=<pop|sample>, round=<int>}` (mặc định `mode=sample` đọc `cv_sample`; nếu `mode=pop` đọc `cv_pop`), `\StatSEM{id=<id>, round=<int>}` (khóa `sem`).

###### E. Nhóm 7 — Truy xuất Nguyên bản, Truy xuất Lô & Biểu thức Thế số (4 Getters)
38. `\StatGetRaw{id=<id>, key=<metric_key>}` $\leftrightarrow$ `\faststats_get_raw:nn {<id>} {<key>}` / `:nnN`:
    * Đọc thẳng `\prop_item:cn { g__faststats_#1_metrics_prop } {#2}` không qua làm tròn.
    * `\StatGetMetrics{id=<id>, keys={<k1, k2, ...>}, round=<int>}`: Trả về `clist` các giá trị đã làm tròn tương ứng với từng khóa trong `keys`.
    * `\StatExprMean{id=<id>}` và `\StatExprVarPop{id=<id>}`: Xuất chuỗi biểu thức thế số thô `(x1*n1 + x2*n2 + ...)/N` và `(n1*(x1 - mean)^2 + ...)/N`.

---

### IV. BỘ KIỂM THỬ NGHIỆM THU PHASE 2 (`tests/test-suite-02-phase2.tex`)

AI phải tạo kèm file `tests/test-suite-02-phase2.tex` có định nghĩa macro kiểm thử tự động `\AssertStatFpEqual{<actual>}{<expected>}` và `\AssertStatStrEqual{<actual>}{<expected>}` để kiểm tra **6 kịch bản thực tế** sau:

1. **Test 1 — Mẫu số liệu thô & Tìm giá trị ngoại lệ (Chuẩn SGK Toán 10):**
   * Nạp `\StatCreateRaw{id=toan10, values={7, 8, 6, 8, 9, 7, 10, 8, 2}}` ($N = 9$, sắp xếp: `2, 6, 7, 7, 8, 8, 8, 9, 10`).
   * Kiểm tra: `\StatN{toan10}` $= 9$, `\StatGroupCount{toan10}` $= 6$, `\StatMedian{toan10}` $= 8$.
   * Theo chuẩn `legacy` SGK Toán 10: nửa dưới là `2, 6, 7, 7` $\Rightarrow Q_1 = 6.5$; nửa trên là `8, 8, 9, 10` $\Rightarrow Q_3 = 8.5$; $\Delta_Q = 2$.
   * Hàng rào dưới $L = 6.5 - 1.5 \times 2 = 3.5$, hàng rào trên $U = 8.5 + 1.5 \times 2 = 11.5$.
   * Kiểm tra `\StatOutliers{toan10}` trả về đúng `2` và `\StatOutlierCount{toan10}` trả về `1`.
2. **Test 2 — Kiểm tra Đa phương pháp Tứ phân vị (`legacy` vs `inclusive` vs `exclusive`):**
   * Trên cùng dataset `toan10`, đổi `\StatSetMeta{id=toan10, quantile_method=inclusive}` và kiểm tra $Q_1, Q_3$ thay đổi tức thì nhờ cơ chế tự động rebuild cache.
3. **Test 3 — Kiểm tra các Constructor đặc biệt (`RawRepeat`, `RawMatrix`, `FreqFromTally`, `RelFreq`, `CumFreq`):**
   * Tạo dataset bằng `\StatCreateRawRepeat{id=rep, data={2*6, 3*8, 7, 9, 10, 2}}` và đối chiếu `\StatMean{rep}`, `\StatVarSample{rep}` phải khớp chính xác 16 chữ số với `toan10`.
   * Kiểm tra `\StatCreateFreqFromTally{id=tally, data={38/|||, 39/|||||, 40/||}}` cho $\StatN{tally} = 10$ và $\StatMode{tally} = 39$.
   * Kiểm tra `\StatCreateRelFreq{id=rel, n=200, data={1/15%, 2/35%, 3/30%, 4/20%}}` cho $\StatN{rel} = 200$, $\StatFreqAt{id=rel, index=2} = 70$, $\StatMean{rel} = 2.55$.
4. **Test 4 — Kiểm tra Dữ liệu Phân loại & Sắp xếp (`\StatCreateCategoricalRaw`):**
   * Gọi `\StatCreateCategoricalRaw{id=vote, items={B, A, C, A, B, A, D}, sort=freq_desc}`.
   * Kiểm tra `\StatLabelAt{id=vote, index=1}` là `A`, `\StatFreqAt{id=vote, index=1}` là `3`, `\StatMode{vote}` là `A`.
5. **Test 5 — Kiểm tra Tính toán Nối tiếp trong `\fp_eval:n` (Strict Expandability Test):**
   * Thực thi `\edef\myZScore{\fp_eval:n { (10 - \StatGetRaw{id=toan10, key=mean}) / \StatGetRaw{id=toan10, key=sd_sample} }}` mà không xảy ra bất kỳ lỗi mở rộng nào.
6. **Test 6 — Kiểm tra Không Rò rỉ Khoảng trắng (Zero Spurious Spaces Test):**
   * Đặt cả 16 lệnh `\StatCreate...` giữa `A` và `B` trong `\sbox0{A...B}` và xác nhận `\wd0 = \wd2` (với `\sbox2{AB}`).

---

### V. DANH SÁCH KIỂM TRA (CHECKLIST) TRƯỚC KHI AI TRẢ KẾT QUẢ PHASE 2

- [ ] **Đầy đủ 16 Constructors Nhóm 1:** Tất cả đều hỗ trợ cú pháp `key=value` ở tầng Document và chữ ký positional ở tầng `expl3`.
- [ ] **Đầy đủ 38 Getters Module 2:** Tất cả đều dùng `\NewExpandableDocumentCommand`, hỗ trợ cả `{id=..., round=...}` lẫn shorthand `{<id>}`.
- [ ] **Xử lý chính xác Phân số & Phần trăm:** `{1/2}/5` và `25%` hoạt động trơn tru không báo lỗi.
- [ ] **Chuẩn Tứ phân vị SGK Toán 10 Việt Nam (`legacy`):** Chia đôi mẫu đúng quy tắc (không lấy trung vị vào hai nửa khi $N$ lẻ).
- [ ] **Tự động cập nhật Cache:** Khi gọi `\StatSetMeta{id=..., quantile_method=...}`, `\faststats_rebuild_cache:n` tự động tính lại phân vị mới.
- [ ] **Zero Spurious Spaces:** Mọi Constructor đều kết thúc dòng an toàn, vượt qua bài test `\wd0 = \wd2`.