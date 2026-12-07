# BẢN ĐẶC TẢ THỰC THI CHI TIẾT — PHASE 3 (SPRINT 3)

## Mẫu Số liệu Ghép nhóm (Nhóm 2), Nội suy Phân vị/Mốt Chuẩn SGK Toán 11–12 & Hệ thống Xuất Bước Thế số Lời giải

### I. MỤC TIÊU & PHẠM VI CỦA PHASE 3

Kế thừa toàn bộ hạt nhân của Phase 1 và động cơ rời rạc của Phase 2, Phase 3 tập trung giải quyết bài toán quan trọng nhất và có tần suất xuất hiện dày đặc nhất trong đề thi THPT tại Việt Nam: **Mẫu số liệu ghép nhóm (Chương trình Toán 9 mới, Toán 11 và Toán 12)**.

Phạm vi công việc của Phase 3 bao gồm:

1. **Nâng cấp `core/faststats-math.code.tex`:**
   * Bộ phân giải khoảng lớp bằng biểu thức chính quy (`l3regex`) hỗ trợ mọi tổ hợp ngoặc `[ ] ( )`, dấu phân cách `;` hoặc `,`, và biểu thức phân số ở đầu mút.
   * Thuật toán sắp xếp các khoảng lớp theo cận dưới $a_i$, kiểm tra tính liên tục (`is_contiguous`), tính đều đặn của bề rộng lớp (`is_uniform_width`) và phát hiện chồng lấn (`overlapping-bins`).
   * Mở rộng hàm `\faststats_rebuild_cache:n {<id>}` cho nhánh `type = grouped`: tính giá trị đại diện $c_i$, nội suy tuyến tính Trung vị ($M_e$), Tứ phân vị ($Q_1, Q_2, Q_3$), Bách phân vị ($P_p$), và Mốt ($M_o$) theo đúng chuẩn SGK Toán 11–12 Việt Nam.

2. **Tạo mới `module1/faststats-m1-grouped.code.tex`:**
   * Cài đặt đầy đủ **15 Constructors của Nhóm 2** (bao gồm nạp trực tiếp, nạp 2 danh sách, nạp từ trung điểm $c_i$, nạp khoảng đều, nạp theo mốc ranh giới, hiệu chỉnh liên tục $\pm 0.5$, nạp từ tần số tương đối/tích lũy/Ogive/mật độ, và 2 bộ phân nhóm tự động `\StatGroupRaw` + `\StatGroupQuantiles`).

3. **Hoàn thiện `module2/faststats-m2-getters.code.tex` *(Phần Ghép nhóm & Thế số)*:**
   * Kích hoạt đầy đủ 4 Getter chuyên biệt của mẫu ghép nhóm: `\StatLowerAt`, `\StatUpperAt`, `\StatBinWidthAt`, `\StatDensityAt`.
   * Nâng cấp `\StatFreqOf`, `\StatCumFreqOf`, `\StatPercentile` để hoạt động đa hình trên `type = grouped`.
   * Cài đặt đầy đủ các lệnh xuất biểu thức thế số chưa rút gọn: `\StatExprMean`, `\StatExprVarPop`, `\StatExprMedian`, `\StatExprQuartile` và `\StatExportSymbolicSteps` (hỗ trợ cả hai định dạng `raw` và `latex`).

4. **Tạo mới `tests/test-suite-03-phase3.tex`:**
   * Bộ kiểm thử tự động kiểm tra 15 Constructors ghép nhóm, đối chiếu kết quả nội suy $M_e, Q_1, Q_3, M_o, s^2$ với các bài tập chuẩn trong SGK Toán 11–12 và kiểm tra chuỗi LaTeX của bước thế số.

---

### II. QUY TẮC SỐNG CÒN CHO AI KHI VIẾT CODE PHASE 3 (MANDATORY RULES)

1. **Tương thích Ngược Tuyệt đối với Phase 1 & Phase 2:**
   * Không sửa đổi chữ ký các hàm đã có ở Phase 1 và Phase 2.
   * Cập nhật `fastStats.sty` để nạp thêm `module1/faststats-m1-grouped.code.tex` ngay sau `faststats-m1-discrete.code.tex`.

2. **Quy ước Nửa khoảng Chuẩn SGK Toán Việt Nam (`[a_i; a_{i+1})` và `[a_k; a_{k+1}]`):**
   * Trong SGK Toán Việt Nam, các nhóm đầu viết dạng `[a_i; a_{i+1})` ($a_i \le x < a_{i+1}$) và nhóm cuối cùng thường viết đóng `[a_k; a_{k+1}]` ($a_k \le x \le a_{k+1}$). Bộ parser phải chấp nhận sự thay đổi ngoặc phải ở nhóm cuối mà không báo lỗi.
   * Khi lưu vào `meta_prop`, lưu ngoặc trái của nhóm 1 vào `bracket_left`, ngoặc phải của nhóm 1 vào `bracket_right`, và lưu thêm khóa `last_bracket_right` (ngoặc phải của nhóm cuối $k$).

3. **Không làm tròn trung gian khi Nội suy:**
   * Trong công thức nội suy $Q_r = a_m + \frac{\frac{rN}{4} - cf_{m-1}}{n_m} \cdot h_m$, toàn bộ các đại lượng $a_m, N, cf_{m-1}, n_m, h_m$ phải lấy từ giá trị `fp` nguyên bản 16 chữ số. Chỉ làm tròn kết quả cuối cùng khi hiển thị qua Getter (hoặc làm tròn từng thành phần hiển thị khi tạo chuỗi `\StatExportSymbolicSteps`).

---

### III. ĐẶC TẢ CHI TIẾT TỪNG FILE TRONG PHASE 3

---

#### FILE 1: Nâng cấp `core/faststats-math.code.tex` (Parser Khoảng lớp & Nội suy Ghép nhóm)

##### Bước 1.1: Bộ Phân giải Chuỗi Khoảng Lớp (`\__faststats_parse_interval:nNNNNN`)

Cho một chuỗi khoảng lớp `<interval_str>` (ví dụ: `[150; 155)`, `[ 1/2 ; 3/2 ]`, `(10, 20]`). AI cần tách chuỗi này thành 4 thành phần: ngoặc trái (`[` hoặc `(`), biểu thức cận dưới $a_i$, biểu thức cận trên $b_i$, và ngoặc phải (`)` hoặc `]`).

* **Chữ ký hàm:**
  `\__faststats_parse_interval:nnNNNN {<id>} {<interval_str>} \l_br_left_tl \l_lower_fp \l_upper_fp \l_br_right_tl`
* **Logic thực thi từng bước:**
  1. Xóa khoảng trắng hai đầu của `<interval_str>` vào `\l__faststats_tmpa_tl`.
  2. Dùng `l3regex` kiểm tra và bóc tách bằng `\regex_extract_once:nnNTF`:
     * Biểu thức chính quy: `\A ([\[\(]) \s* ([^;,]+?) \s* [;,] \s* ([^;,]+?) \s* ([\]\)]) \Z`
     * Nếu **Không khớp**: Gọi `\msg_error:nnnn { faststats } { invalid-interval } {#1} {#2}` và dừng.
     * Nếu **Khớp**:
       * Nhóm con 1 (`\seq_item:Nn \l_match_seq {2}`) $\rightarrow$ gán vào `#3` (`\l_br_left_tl`).
       * Nhóm con 2 (`\seq_item:Nn \l_match_seq {3}`) $\rightarrow$ đánh giá qua `\__faststats_eval_fp:nN` vào `#4` (`\l_lower_fp`).
       * Nhóm con 3 (`\seq_item:Nn \l_match_seq {4}`) $\rightarrow$ đánh giá qua `\__faststats_eval_fp:nN` vào `#5` (`\l_upper_fp`).
       * Nhóm con 4 (`\seq_item:Nn \l_match_seq {5}`) $\rightarrow$ gán vào `#6` (`\l_br_right_tl`).
  3. **Kiểm tra điều kiện $a_i < b_i$:**
     * Dùng `\fp_compare:nNnTF { #4 } >= { #5 }`:
       * Nếu Đúng ($a_i \ge b_i$): Gọi `\msg_error:nnnn { faststats } { invalid-interval } {#1} {#2}`.

##### Bước 1.2: Thuật toán Sắp xếp, Kiểm tra Liên tục & Chuẩn hóa Lớp Ghép nhóm (`\__faststats_sort_and_validate_bins:n`)

Khi người dùng nhập danh sách các lớp chưa theo thứ tự (hoặc từ các Constructor khác nhau), hệ thống lưu tạm mỗi lớp thành một bản ghi 5 ngôi `{<lower_fp>}{<upper_fp>}{<weight_fp>}{<br_left>}{<br_right>}` trong `\l__faststats_bins_seq`.

* **Chữ ký hàm:** `\__faststats_commit_bins_to_dataset:n {<id>}`
* **Logic thực thi từng bước:**
  1. **Sắp xếp các lớp theo cận dưới `<lower_fp>` tăng dần:**
     * Dùng `\seq_sort:Nn \l__faststats_bins_seq`: so sánh phần tử thứ nhất (`<lower_fp>`) giữa hai bản ghi bằng `\fp_compare:nNnTF`. Nếu bằng nhau thì so sánh tiếp `<upper_fp>`.
  2. **Gộp các lớp trùng khít hoàn toàn (nếu có):**
     * Nếu hai bản ghi liên tiếp có cả `abs(lower1 - lower2) < 1e-12` VÀ `abs(upper1 - upper2) < 1e-12`, cộng dồn `<weight_fp>` của chúng thành 1 lớp duy nhất.
  3. **Kiểm tra Chồng lấn (Overlap), Khoảng hở (Gap) và Bề rộng đều (`is_uniform_width`):**
     * Khởi tạo cờ `\bool_set_true:N \l__faststats_contiguous_bool` và `\bool_set_true:N \l__faststats_uniform_bool`.
     * Đặt bề rộng chuẩn của lớp đầu tiên: $h_1 = \text{upper}_1 - \text{lower}_1$.
     * Duyệt từ lớp $i = 1$ đến $k$:
       * Với $i \ge 2$, so sánh cận trên của lớp trước ($\text{upper}_{i-1}$) với cận dưới của lớp hiện tại ($\text{lower}_i$):
         * **Nếu $\text{upper}_{i-1} > \text{lower}_i + 10^{-12}$ (Chồng lấn):**
           Bắn lỗi `\msg_error:nnn { faststats } { overlapping-bins } {#1}` và dừng.
         * **Nếu $\text{upper}_{i-1} < \text{lower}_i - 10^{-12}$ (Có khoảng hở):**
           Đặt `\bool_set_false:N \l__faststats_contiguous_bool` và phát cảnh báo `\msg_warning:nnn { faststats } { non-contiguous-bins } {#1}`.
       * Kiểm tra bề rộng lớp $h_i = \text{upper}_i - \text{lower}_i$:
         * Nếu $\left|h_i - h_1\right| > 10^{-9}$, đặt `\bool_set_false:N \l__faststats_uniform_bool`.
  4. **Điền vào `Core Data Schema` của `<id>`:**
     * Với mỗi lớp $i = 1 \dots k$:
       * Đẩy $\text{lower}_i$ vào `g__faststats_#1_lower_fp_seq`.
       * Đẩy $\text{upper}_i$ vào `g__faststats_#1_upper_fp_seq`.
       * Tính giá trị đại diện $c_i = \fp_eval:n { (\text{lower}_i + \text{upper}_i) / 2 }$, đẩy vào `g__faststats_#1_values_fp_seq`.
       * Đẩy $\text{weight}_i$ vào `g__faststats_#1_weights_fp_seq`.
       * Tạo chuỗi nhãn chuẩn hóa `<br_left><lower_i>; <upper_i><br_right>` (ví dụ `[4; 5)`), đẩy vào `g__faststats_#1_labels_seq`.
     * Ghi vào `g__faststats_#1_meta_prop`:
       * `is_contiguous` $\rightarrow$ `true` hoặc `false`.
       * `is_uniform_width` $\rightarrow$ `true` hoặc `false`.
       * `bracket_left` $\rightarrow$ `<br_left của lớp 1>`, `bracket_right` $\rightarrow$ `<br_right của lớp 1>`, `last_bracket_right` $\rightarrow$ `<br_right của lớp k>`.

##### Bước 1.3: Mở rộng `\faststats_rebuild_cache:n {<id>}` cho Nhánh `type = grouped`

Khi `\faststats_get_type:n {#1}` là `grouped`, hàm `\faststats_rebuild_cache:n {#1}` thực hiện:

1. **Tính Tần số tích lũy, Tương đối & Các Mô-men theo giá trị đại diện $c_i$:**
   * Chạy giống hệt Bước 1.4.1 và Bước 1.4.3 của Phase 2 (vì `values_fp_seq` đã chứa $c_i = \frac{a_i+a_{i+1}}{2}$, nên $\bar{x} = \frac{1}{N}\sum n_i c_i$, $\sigma^2 = \frac{1}{N}\sum n_i (c_i - \bar{x})^2$, $s^2 = \frac{1}{N-1}\sum n_i (c_i - \bar{x})^2$ tự động đúng tuyệt đối!).
   * **Lưu ý điểm khác biệt duy nhất ở Cực trị (`min`, `max`, `range`):**
     * Với `type = grouped`:
       * `min` $= a_1 = \seq_item:cn { g__faststats_#1_lower_fp_seq } {1}$ (cận dưới của nhóm đầu tiên).
       * `max` $= a_{k+1} = \seq_item:cn { g__faststats_#1_upper_fp_seq } {k}$ (cận trên của nhóm cuối cùng).
       * `range` $= a_{k+1} - a_1$.

2. **Hàm Nội suy Phân vị Ghép nhóm (`\__faststats_grouped_quantile:nnN {<id>} {<q_ratio_fp>} \l_out_fp`):**
   * Cho tỷ lệ $q \in (0, 1)$ (ví dụ $q = 0.25$ cho $Q_1$, $q = 0.50$ cho $M_e$, $q = 0.75$ cho $Q_3$):
   * Tính ngưỡng tần số tích lũy mục tiêu: $\text{target} = \fp_eval:n { (<q_ratio_fp>) * N }$.
   * Duyệt $i = 1 \dots k$ trên `g__faststats_#1_cum_weights_fp_seq` để tìm chỉ số nhóm $m$ **đầu tiên** thỏa mãn $cf_m \ge \text{target} - 10^{-12}$.
   * Lấy các thông số của nhóm $m$:
     * $a_m = \seq_item:cn { g__faststats_#1_lower_fp_seq } {m}$
     * $b_m = \seq_item:cn { g__faststats_#1_upper_fp_seq } {m}$
     * $h_m = \fp_eval:n { b_m - a_m }$
     * $n_m = \seq_item:cn { g__faststats_#1_weights_fp_seq } {m}$
     * $cf_{m-1}$: nếu $m = 1$ thì $cf_0 = 0$; nếu $m > 1$ thì lấy `\seq_item:cn { g__faststats_#1_cum_weights_fp_seq } { m - 1 }`.
   * Kiểm tra $n_m > 0$ (nếu $n_m = 0$, báo lỗi `faststats/division-by-zero`).
   * Tính công thức nội suy chuẩn SGK Toán 11:
     $$Q(q) = \fp_eval:n { a_m + ((\text{target} - cf_{m-1}) / n_m) * h_m }$$
   * Lưu các kết quả vào `metrics_prop`:
     * `q1` (với $q = 0.25$), `median` và `q2` (với $q = 0.50$), `q3` (với $q = 0.75$).
     * Đồng thời lưu luôn chỉ số nhóm chứa phân vị vào `metrics_prop`: `q1_bin_idx`, `median_bin_idx`, `q3_bin_idx` để phục vụ xuất bước thế số `\StatExportSymbolicSteps` cực nhanh!
     * Tính `iqr` $= Q_3 - Q_1$, `quartile_coeff` $= (Q_3 - Q_1)/(Q_3 + Q_1)$, `lower_fence` $= Q_1 - 1.5\Delta_Q$, `upper_fence` $= Q_3 + 1.5\Delta_Q$.

3. **Thuật toán Nội suy Mốt Ghép nhóm (`mode`, `modal_class`, `max_freq`):**
   * Duyệt `weights_fp_seq` để tìm tần số lớn nhất $n_{\max}$ và chỉ số nhóm đầu tiên $m$ đạt $n_m = n_{\max}$.
   * Đếm số lượng nhóm cùng đạt $n_{\max}$: nếu có từ 2 nhóm trở lên cùng đạt $n_{\max}$, phát cảnh báo `\msg_warning:nnn { faststats } { multimodal-grouped } {#1}` (nhưng vẫn tính theo nhóm đầu tiên $m$ đạt cực đại, và lưu danh sách nhãn các nhóm đạt cực đại vào `modal_class`). Nếu chỉ có 1 nhóm đạt cực đại, lưu `labels_seq[m]` vào `modal_class`.
   * Lấy thông số quanh nhóm $m$:
     * $a_m = \text{lower}[m]$, $h_m = \text{upper}[m] - \text{lower}[m]$, $n_m = \text{weights}[m]$.
     * $n_{m-1}$: nếu $m = 1$ thì $n_0 = 0$; nếu $m > 1$ thì lấy $\text{weights}[m-1]$.
     * $n_{m+1}$: nếu $m = k$ thì $n_{k+1} = 0$; nếu $m < k$ thì lấy $\text{weights}[m+1]$.
   * Đặt $\Delta_1 = n_m - n_{m-1}$ và $\Delta_2 = n_m - n_{m+1}$.
   * Nếu $\Delta_1 + \Delta_2 = 0$, đặt $M_o = a_m + h_m / 2$; ngược lại tính theo công thức chuẩn SGK Toán 11:
     $$M_o = \fp_eval:n { a_m + (\Delta_1 / (\Delta_1 + \Delta_2)) * h_m }$$
   * Lưu `mode -> M_o`, `mode_bin_idx -> m`, `max_freq -> n_max` vào `metrics_prop`.

---

#### FILE 2: `module1/faststats-m1-grouped.code.tex` (15 Constructors Nhóm 2)

##### Bước 2.1: Định nghĩa Bộ khóa `l3keys` cho Nhóm 2 (`faststats / create_grouped`)

Khai báo bộ khóa dùng chung cho các Constructor ghép nhóm:
* `id .tl_set:N = \l__faststats_id_tl`
* `new_id .tl_set:N = \l__faststats_new_id_tl`
* `src_id .tl_set:N = \l__faststats_src_id_tl`
* `data .tl_set:N = \l__faststats_data_tl`
* `intervals .tl_set:N = \l__faststats_intervals_tl`
* `midpoints .tl_set:N = \l__faststats_midpoints_tl`
* `bounds .tl_set:N = \l__faststats_bounds_tl`
* `weights .tl_set:N = \l__faststats_weights_tl`
* `rel_weights .tl_set:N = \l__faststats_relweights_tl`
* `start .tl_set:N = \l__faststats_start_tl`
* `width .tl_set:N = \l__faststats_width_tl`
* `bins .tl_set:N = \l__faststats_bins_tl`
* `rule .tl_set:N = \l__faststats_rule_tl` (mặc định `sturges`)
* `q .tl_set:N = \l__faststats_q_tl`
* `n .tl_set:N = \l__faststats_n_tl`
* `close_last .bool_set:N = \l__faststats_close_last_bool` (mặc định `true`)
* `right_closed .bool_set:N = \l__faststats_right_closed_bool` (mặc định `false`)

##### Bước 2.2: Đặc tả Logic Chi tiết 15 Constructors Nhóm 2

1. **`\StatCreateGrouped{id=<id>, data={<[a1;a2)/n1, [a2;a3)/n2, ...>}}`**:
   * **`expl3`:** `\faststats_create_grouped:nn {<id>} {<clist_intervals>}`
   * **Logic:**
     * Kiểm tra `<clist_intervals>` không rỗng. Khởi tạo `\__faststats_init_dataset:nn {#1} {grouped}`.
     * Làm rỗng `\l__faststats_bins_seq`.
     * Duyệt từng phần tử trong `<clist_intervals>`:
       * Tách cặp `<interval_str>/<weight_str>` bằng `\__faststats_split_pair:nNN`.
       * Phân giải `<interval_str>` bằng `\__faststats_parse_interval:nnNNNN {#1}`.
       * Đánh giá `<weight_str>` thành `\l__faststats_tmpa_fp`. Kiểm tra $\ge 0$ (nếu âm bắn lỗi `faststats/negative-weight`).
       * Đẩy bản ghi 5 ngôi `{<lower>}{<upper>}{<weight>}{<br_L>}{<br_R>}` vào `\l__faststats_bins_seq`.
     * Gọi `\__faststats_commit_bins_to_dataset:n {#1}` và `\faststats_rebuild_cache:n {#1}`.

2. **`\StatCreateGroupedLists{id=<id>, intervals={<[a1;a2), ...>}, weights={<n1, ...>}}`**:
   * **`expl3`:** `\faststats_create_grouped_lists:nnn {<id>} {<clist_intervals>} {<clist_weights>}`
   * **Logic:** Kiểm tra 2 `clist` không rỗng và có cùng độ dài $k$ (nếu lệch bắn lỗi `faststats/length-mismatch`). Ghép từng cặp `<interval_i>/<weight_i>` và chuyển vào logic của `\faststats_create_grouped:nn`.

3. **`\StatCreateGroupedTable{id=<id>, data={<[a1;a2), ..., [ak;ak+1); n1, ..., nk>}}`**:
   * **`expl3`:** `\faststats_create_grouped_table:nn {<id>} {<table_tl>}`
   * **Logic tách dấu `;` ngoài ngoặc `[...]` và `(...)`:**
     * Vì bên trong mỗi khoảng `[a;b)` đều có dấu `;`, **tuyệt đối không dùng `\seq_set_split:Nnn` thông thường theo dấu `;`!**
     * Cách xử lý chuẩn trong `expl3`: Dùng `l3regex` để thay thế duy nhất các dấu `;` nằm **bên trong** ngoặc vuông/tròn thành một token đánh dấu tạm thời (hoặc dùng regex tách tại dấu `;` theo sau khoảng đóng `[\]\)] \s* ;`):
       ```latex
       % Tìm dấu ';' ngăn cách giữa hàng khoảng lớp (kết thúc bởi ] hoặc )) và hàng tần số:
       \regex_split:nnNTF { (?: [\]\)] ) \K \s* ; \s* } {#2} \l__faststats_tmpa_seq
       ```
       *(Trong `l3regex`, `\K` giữ lại dấu `]` hoặc `)` ở phần trước và chỉ cắt tại dấu `;` ngay sau ngoặc đóng của lớp cuối cùng!)*.
     * Nếu `\seq_count:N \l__faststats_tmpa_seq` khác `2`, bắn lỗi `faststats/malformed-table`.
     * Gọi `\faststats_create_grouped_lists:nnn {#1} { \seq_item:Nn \l__faststats_tmpa_seq {1} } { \seq_item:Nn \l__faststats_tmpa_seq {2} }`.

4. **`\StatCreateGroupedMidpoints{id=<id>, data={<c1/n1, c2/n2, ...>}, width=<fp>}`**:
   * **`expl3`:** `\faststats_create_grouped_midpoints:nnn {<id>} {<clist_pairs>} {<width_fp>}`
   * **Logic:**
     * Tách từng cặp `(c_i, n_i)` và sắp xếp tăng dần theo $c_i$.
     * Xác định bề rộng lớp $h$:
       * Nếu `<width_fp>` khác rỗng: đánh giá $h = \fp_eval:n {<width_fp>}$. Nếu $h \le 0$, bắn lỗi `faststats/invalid-step`.
       * Nếu `<width_fp>` rỗng: kiểm tra số lớp $k \ge 2$ (nếu $k < 2$, bắn lỗi `faststats/cannot-infer-width`). Đặt $h = c_2 - c_1$. Duyệt kiểm tra mọi $i \in [2, k]$ phải thỏa mãn $|(c_i - c_{i-1}) - h| < 10^{-9}$; nếu có khoảng lệch, bắn lỗi `faststats/cannot-infer-width`.
     * Với mỗi $i = 1 \dots k$: tính $a_i = c_i - h/2$, $b_i = c_i + h/2$, gán ngoặc `[a_i; b_i)` (riêng lớp cuối $k$ gán `[a_k; b_k]`).
     * Ghi vào dataset `type = grouped` và gọi `\faststats_rebuild_cache:n {#1}`.

5. **`\StatCreateGroupedMidpointsLists{id=<id>, midpoints={<c1, ...>}, weights={<n1, ...>}, width=<fp>}`**:
   * **`expl3`:** `\faststats_create_grouped_midpoints_lists:nnnn {<id>} {<clist_midpoints>} {<clist_weights>} {<width_fp>}`
   * **Logic:** Kiểm tra 2 danh sách cùng độ dài, ghép cặp `c_i/n_i` và gọi `\faststats_create_grouped_midpoints:nnn`.

6. **`\StatCreateGroupedUniform{id=<id>, start=<a0>, width=<h>, weights={<n1, ...>}, close_last=<bool>, right_closed=<bool>}`**:
   * **`expl3`:** `\faststats_create_grouped_uniform:nnnnn {<id>} {<a0_fp>} {<step_fp>} {<clist_weights>} {<kv_options>}`
   * **Logic:**
     * Đánh giá $a_0$ và $h = \text{width}$. Nếu $h \le 0$, bắn lỗi `faststats/invalid-step`.
     * Với mỗi trọng số $n_i$ ($i = 1 \dots k$) trong `<clist_weights>`:
       * Tính $\text{lower}_i = a_0 + (i-1)h$, $\text{upper}_i = a_0 + ih$.
       * Xác định ngoặc: nếu `right_closed = true` thì dùng `(a_i; a_{i+1}]` (nếu `close_last = true` thì lớp 1 đóng `[a_1; a_2]`); nếu `right_closed = false` (mặc định) thì dùng `[a_i; a_{i+1})` và nếu `close_last = true` thì lớp cuối $k$ dùng `[a_k; a_{k+1}]`.
     * Gọi `\__faststats_commit_bins_to_dataset:n {#1}` và `\faststats_rebuild_cache:n {#1}`.

7. **`\StatCreateGroupedBounds{id=<id>, bounds={<a0, a1, ..., ak>}, weights={<n1, ..., nk>}, close_last=<bool>, right_closed=<bool>}`**:
   * **`expl3`:** `\faststats_create_grouped_bounds:nnnn {<id>} {<clist_bounds>} {<clist_weights>} {<kv_options>}`
   * **Logic:**
     * Đưa `<clist_bounds>` vào `\l__faststats_tmpa_seq` (độ dài $m$) và `<clist_weights>` vào `\l__faststats_tmpb_seq` (độ dài $k$).
     * Kiểm tra $k \ge 1$ và $m = k + 1$ (nếu sai bắn lỗi `faststats/bounds-count-mismatch`).
     * Đánh giá các mốc $a_0, a_1, \dots, a_k$ và kiểm tra tính tăng ngặt $a_0 < a_1 < \dots < a_k$ (nếu tồn tại $a_i \le a_{i-1}$, bắn lỗi `faststats/non-increasing-bounds`).
     * Tạo $k$ lớp từ cặp $(a_{i-1}, a_i)$ với tần số $n_i$, áp dụng quy tắc ngoặc `close_last` / `right_closed`, rồi gọi `\__faststats_commit_bins_to_dataset:n {#1}` và `\faststats_rebuild_cache:n {#1}`.

8. **`\StatCreateGroupedFromDiscreteBins{id=<id>, data={<l1-u1/n1, l2-u2/n2, ...>}}`**:
   * **`expl3`:** `\faststats_create_grouped_from_discrete_bins:nn {<id>} {<clist_discrete_bins>}`
   * **Logic:**
     * Duyệt từng phần tử, tách `<bin_str>/<n_i>`.
     * Hỗ trợ 2 kiểu viết `<bin_str>`: dạng `[l_i; u_i]` hoặc dạng gạch ngang `l_i - u_i` (dùng regex `\A \[? \s* ([+-]?\d+(?:\.\d+)?) \s* (?: - | ; | , ) \s* ([+-]?\d+(?:\.\d+)?) \s* \]? \Z`).
     * Kiểm tra $l_i \le u_i$ (nếu $l_i > u_i$ bắn lỗi `faststats/invalid-interval`).
     * Áp dụng hiệu chỉnh liên tục $\pm 0.5$: đặt $\text{lower}_i = l_i - 0.5$, $\text{upper}_i = u_i + 0.5$, ngoặc `[lower_i; upper_i)`.
     * Ghi `meta_prop[continuity_corrected] = true`, gọi `\__faststats_commit_bins_to_dataset:n {#1}` và `\faststats_rebuild_cache:n {#1}`.

9. **`\StatCreateGroupedRelFreq{id=<id>, n=<N>, data={<[a1;a2)/f1, ...>}}`**:
   * **`expl3`:** `\faststats_create_grouped_rel_freq:nnn {<id>} {<n_total_fp>} {<clist_intervals>}`
   * **Logic:** Xử lý cỡ mẫu $N$ (nếu rỗng/0 thì $N=1, \text{is\_normalized}=\text{true}$). Phân giải từng khoảng `[a_i; a_{i+1})` và đánh giá $f_i$ (hỗ trợ `%`). Kiểm tra $0 \le f_i \le 1$ và cảnh báo `relfreq-sum-mismatch` nếu $\left|\sum f_i - 1\right| > 10^{-6}$. Tính $n_i = f_i \cdot N$, lưu vào các lớp và gọi `\faststats_rebuild_cache:n {#1}`.

10. **`\StatCreateGroupedRelFreqLists{id=<id>, n=<N>, intervals={<[a1;a2), ...>}, rel_weights={<f1, ...>}}`**:
    * **`expl3`:** `\faststats_create_grouped_rel_freq_lists:nnnn {<id>} {<n_total_fp>} {<clist_intervals>} {<clist_relfreqs>}`
    * **Logic:** Kiểm tra độ dài 2 danh sách bằng nhau, ghép cặp và gọi `\faststats_create_grouped_rel_freq:nnn`.

11. **`\StatCreateGroupedCumFreq{id=<id>, data={<[a1;a2)/cf1, [a2;a3)/cf2, ...>}}`**:
    * **`expl3`:** `\faststats_create_grouped_cum_freq:nn {<id>} {<clist_intervals>}`
    * **Logic:** Phân giải các khoảng và sắp xếp tăng dần theo cận dưới $a_i$. Kiểm tra dãy $cf_i$ không giảm ($0 \le cf_1 \le cf_2 \le \dots \le cf_k$, nếu sai bắn lỗi `faststats/non-monotonic-cumfreq`). Khôi phục $n_1 = cf_1$ và $n_i = cf_i - cf_{i-1}$ ($i \ge 2$), rồi gọi `\__faststats_commit_bins_to_dataset:n {#1}` và `\faststats_rebuild_cache:n {#1}`.

12. **`\StatCreateGroupedCumFreqUpper{id=<id>, start=<a0>, data={<a1/cf1, a2/cf2, ..., ak/cfk>}}`**:
    * **`expl3`:** `\faststats_create_grouped_cum_freq_upper:nnn {<id>} {<a0_fp>} {<clist_upper_cum>}`
    * **Logic:** Đánh giá mốc đầu $a_0$. Tách các cặp `a_i/cf_i` ($i = 1 \dots k$). Kiểm tra $a_0 < a_1 < a_2 < \dots < a_k$ (sai $\rightarrow$ `non-increasing-bounds`) và $0 \le cf_1 \le \dots \le cf_k$ (sai $\rightarrow$ `non-monotonic-cumfreq`). Tạo $k$ lớp $[a_{i-1}; a_i)$ (lớp cuối $[a_{k-1}; a_k]$) với tần số $n_i = cf_i - cf_{i-1}$ ($cf_0 = 0$), rồi gọi `\faststats_rebuild_cache:n {#1}`.

13. **`\StatCreateGroupedDensity{id=<id>, data={<[a1;a2)/d1, [a2;a3)/d2, ...>}}`**:
    * **`expl3`:** `\faststats_create_grouped_density:nn {<id>} {<clist_density_intervals>}`
    * **Logic:** Phân giải từng khoảng `[a_i; a_{i+1})` và mật độ $d_i \ge 0$ (nếu $d_i < 0$ bắn lỗi `negative-weight`). Tính bề rộng $h_i = a_{i+1} - a_i$, khôi phục tần số tuyệt đối $n_i = d_i \cdot h_i$, rồi gọi `\__faststats_commit_bins_to_dataset:n {#1}` và `\faststats_rebuild_cache:n {#1}`.

14. **`\StatGroupRaw{new_id=<new_id>, src_id=<src_id>, start=<fp>, width=<fp>, bins=<int>, bounds={<...>}, rule=<sturges|scott|fd|rice>, right_closed=<bool>, close_last=<bool>}`**:
    * **`expl3`:** `\faststats_group_raw:nnn {<new_id>} {<src_id>} {<kv_options>}`
    * **Logic thực thi chi tiết:**
      1. Kiểm tra `<src_id>` tồn tại và có `type` là `raw` hoặc `freq` (nếu khác bắn lỗi `faststats/incompatible-type`).
      2. Nếu `<new_id>` trùng `<src_id>`, đọc toàn bộ dữ liệu của `<src_id>` ra các biến tạm trước khi khởi tạo lại `<new_id>`.
      3. Lấy $N, x_{\min}, x_{\max}, s = \text{sd\_sample}, \Delta_Q = \text{iqr}$ từ `metrics_prop` của `<src_id>`.
      4. **Xác định danh sách các mốc ranh giới $\{a_0, a_1, \dots, a_k\}$:**
         * **Trường hợp A (`bounds` được truyền vào):** Đánh giá các mốc trong `bounds` (kiểm tra tăng ngặt).
         * **Trường hợp B (`width` được truyền vào):** Đặt $a_0 = \text{start}$ (mặc định $x_{\min}$ nếu `start` rỗng). Kiểm tra $h = \text{width} > 0$. Tính số lớp $k = \max(1, \lceil (x_{\max} - a_0) / h \rceil)$ (nếu $x_{\max} = a_0 + k \cdot h$ và `close_last = false`, tăng $k$ thêm 1 để chứa $x_{\max}$). Sinh $a_i = a_0 + i \cdot h$.
         * **Trường hợp C (`bins` được truyền vào):** Đặt $k = \text{bins} \ge 1$, $a_0 = \text{start}$ (mặc định $x_{\min}$), $h = (x_{\max} - a_0) / k$ (nếu $x_{\max} = a_0$ thì đặt $h = 1$). Sinh $a_i = a_0 + i \cdot h$.
         * **Trường hợp D (Tự động theo `rule`):**
           * `sturges` (mặc định): $k = \max(1, \lceil 1 + \ln(N)/\ln(2) \rceil)$, $h = (x_{\max} - a_0)/k$.
           * `rice`: $k = \max(1, \lceil 2 \cdot N^{1/3} \rceil)$, $h = (x_{\max} - a_0)/k$.
           * `scott`: Nếu $s > 0$, $h = 3.49 \cdot s \cdot N^{-1/3}$, $k = \max(1, \lceil (x_{\max} - a_0)/h \rceil)$; nếu $s = 0$ fallback về `sturges`.
           * `fd`: Nếu $\Delta_Q > 0$, $h = 2 \cdot \Delta_Q \cdot N^{-1/3}$, $k = \max(1, \lceil (x_{\max} - a_0)/h \rceil)$; nếu $\Delta_Q = 0$, phát cảnh báo `faststats/zero-iqr-fd` và fallback về `sturges`.
      5. **Đếm tần số rơi vào từng lớp $i = 1 \dots k$:**
         * Duyệt qua từng cặp $(x_j, w_j)$ của `<src_id>`: kiểm tra điều kiện thuộc khoảng thứ $i$ (tôn trọng `right_closed` và `close_last`, với dung sai biên $10^{-12}$) và cộng dồn $w_j$ vào $n_i$.
      6. Khởi tạo `<new_id>` với `type = grouped`, ghi `meta_prop[binning_rule]` và `meta_prop[source_id] = <src_id>`, gọi `\__faststats_commit_bins_to_dataset:n {<new_id>}` và `\faststats_rebuild_cache:n {<new_id>}`.

15. **`\StatGroupQuantiles{new_id=<new_id>, src_id=<src_id>, q=<int>}`**:
    * **`expl3`:** `\faststats_group_quantiles:nnn {<new_id>} {<src_id>} {<q_int>}`
    * **Logic:**
      * Kiểm tra `<src_id>` thuộc `{raw, freq}` và $q \ge 2$ (sai $\rightarrow$ `invalid-domain`).
      * Tính các mốc phân vị $a_0 = x_{\min}$, $a_r = \text{Percentile}(100 \cdot r / q)$ với $r = 1 \dots q-1$, và $a_q = x_{\max}$.
      * Nếu có hai mốc liên tiếp trùng nhau ($|a_r - a_{r-1}| < 10^{-12}$), gộp mốc trùng và phát cảnh báo `faststats/duplicate-quantile-edges`.
      * Thực hiện đếm tần số rơi vào các khoảng $[a_{i-1}; a_i)$ (lớp cuối $[a_{k-1}; a_k]$) giống Bước 5 của `\StatGroupRaw`.

---

#### FILE 3: Hoàn thiện `module2/faststats-m2-getters.code.tex` (Getters Ghép nhóm & Bước Thế số)

##### Bước 3.1: Cài đặt 4 Getters Chuyên biệt của Mẫu Ghép nhóm

1. **`\StatLowerAt{id=<id>, index=<i>, round=<int>}`** $\leftrightarrow$ `\faststats_get_lower_at:nnn {<id>} {<i>} {<round>}` / `:nnnN`:
   * Lấy `\seq_item:cn { g__faststats_#1_lower_fp_seq } {#2}` và làm tròn qua `\__faststats_format_fp:nnn`.
2. **`\StatUpperAt{id=<id>, index=<i>, round=<int>}`** $\leftrightarrow$ `\faststats_get_upper_at:nnn {<id>} {<i>} {<round>}` / `:nnnN`:
   * Lấy `\seq_item:cn { g__faststats_#1_upper_fp_seq } {#2}` và làm tròn.
3. **`\StatBinWidthAt{id=<id>, index=<i>, round=<int>}`** $\leftrightarrow$ `\faststats_get_bin_width_at:nnn {<id>} {<i>} {<round>}` / `:nnnN`:
   * Tính `\fp_eval:n { \seq_item:cn { g__faststats_#1_upper_fp_seq } {#2} - \seq_item:cn { g__faststats_#1_lower_fp_seq } {#2} }` và làm tròn.
4. **`\StatDensityAt{id=<id>, index=<i>, round=<int>}`** $\leftrightarrow$ `\faststats_get_density_at:nnn {<id>} {<i>} {<round>}` / `:nnnN`:
   * Tính mật độ tần số $d_i = n_i / h_i$:
     `\fp_eval:n { \seq_item:cn { g__faststats_#1_weights_fp_seq } {#2} / ( \seq_item:cn { g__faststats_#1_upper_fp_seq } {#2} - \seq_item:cn { g__faststats_#1_lower_fp_seq } {#2} ) }` và làm tròn.

##### Bước 3.2: Nâng cấp Đa hình cho `\StatFreqOf`, `\StatCumFreqOf` và `\StatPercentile` trên `type = grouped`

* Trong `\faststats_get_freq_of:nnn {<id>} {<x_fp>} {<round>}` và `\faststats_get_cum_freq_of:nnn`:
  * Kiểm tra `\str_if_eq:eeTF { \faststats_get_type:n {#1} } { grouped }`:
    * Nếu là `grouped`: duyệt $i = 1 \dots k$, kiểm tra xem $x$ có nằm trong khoảng $[a_i, b_i)$ (hoặc $[a_k, b_k]$ ở lớp cuối) không; nếu thuộc lớp $i$, `\StatFreqOf` trả về $n_i$, còn `\StatCumFreqOf` trả về $cf_i$.
* Trong `\faststats_get_percentile:nnn {<id>} {<p_fp>} {<round>}`:
  * Nếu là `grouped`: gọi thuật toán nội suy tuyến tính expandable với $\text{target} = \frac{p}{100} N$, tìm lớp $m$ đầu tiên có $cf_m \ge \text{target}$ và trả về $a_m + \frac{\text{target} - cf_{m-1}}{n_m} \cdot h_m$.

##### Bước 3.3: Cài đặt Bộ Lệnh Xuất Biểu thức Thế số Lời giải (`\StatExpr...` & `\StatExportSymbolicSteps`)

Đây là tính năng cực kỳ đắt giá giúp tự động hóa việc gõ lời giải chi tiết trong `vnthpt.sty` và `cornellnote.sty`. Tất cả các hàm này đều phải **★ EXPANDABLE**!

1. **Hàm tổng quát `\StatExportSymbolicSteps{id=<id>, key=<metric_key>, format=<raw|latex>, round=<int>}`:**
   * **`expl3` API:** `\faststats_export_symbolic_steps:nnnn {<id>} {<metric_key>} {<format_tl>} {<round>}` (★ EXPANDABLE) và `:nnnnN`.
   * **Tham số mặc định:** `format = raw` (nếu rỗng), `round` lấy theo `meta_prop[round]` nếu không truyền.
   * **Quy tắc định dạng số thành phần:** Mọi con số đưa vào biểu thức thế số ($x_i, c_i, n_i, a_m, cf_{m-1}, h_m, \bar{x}$) đều được định dạng qua `\__faststats_format_fp:nnn {#1} {<round>}` để biểu thức in ra đẹp mắt, gọn gàng.
   * **Chi tiết mẫu chuỗi sinh ra theo từng `<metric_key>`:**
     * **Với `key = mean` (hoặc gọi `\StatExprMean{id=<id>, format=<raw|latex>, round=<int>}`):**
       * `format = raw`: `(c_1*n_1 + c_2*n_2 + ... + c_k*n_k)/N` (ví dụ: `(4.5*3 + 5.5*8 + 6.5*15 + 7.5*12 + 8.5*7 + 9.5*5)/50`).
       * `format = latex`: `\frac{c_1 \cdot n_1 + c_2 \cdot n_2 + \dots + c_k \cdot n_k}{N}` (lưu ý: nếu $c_i < 0$, tự động bọc `(-3.5)` trong ngoặc tròn).
     * **Với `key = var_pop` (hoặc gọi `\StatExprVarPop{...}`):**
       * `format = raw`: `(n_1*(c_1 - mean)^2 + ... + n_k*(c_k - mean)^2)/N`.
       * `format = latex`: `\frac{n_1(c_1 - \bar{x})^2 + \dots + n_k(c_k - \bar{x})^2}{N}` (đã thế giá trị số của $\bar{x}$).
     * **Với `key = var_sample`:**
       * Giống `var_pop` nhưng mẫu số thay bằng `N - 1` (ví dụ: `50 - 1`).
     * **Với `key = median` hoặc `q2` (hoặc gọi `\StatExprMedian{...}` — dành cho `grouped`):**
       * Lấy chỉ số nhóm $m = \texttt{median\_bin\_idx}$ từ `metrics_prop`.
       * Tính giá trị số của $\text{half\_N} = \fp_eval:n { N / 2 }$.
       * `format = raw`: `a_m + ((half_N - cf_{m-1})/n_m)*h_m` (ví dụ: `6 + ((25 - 11)/15)*1`).
       * `format = latex`: `a_m + \frac{\text{half\_N} - cf_{m-1}}{n_m} \cdot h_m` (ví dụ: `6 + \frac{25 - 11}{15} \cdot 1`).
     * **Với `key = q1` hoặc `key = q3` (hoặc gọi `\StatExprQuartile{id=<id>, r=<1|2|3>, ...}` — dành cho `grouped`):**
       * Lấy chỉ số nhóm $m$ từ `q1_bin_idx` (hoặc `q3_bin_idx`), đặt $\text{target} = \fp_eval:n { r * N / 4 }$.
       * `format = raw`: `a_m + ((target - cf_{m-1})/n_m)*h_m` (ví dụ: `6 + ((12.5 - 11)/15)*1`).
       * `format = latex`: `a_m + \frac{\text{target} - cf_{m-1}}{n_m} \cdot 1` (ví dụ: `6 + \frac{12.5 - 11}{15} \cdot 1`).
     * **Với `key = mode` (dành cho `grouped`):**
       * Lấy chỉ số nhóm $m = \texttt{mode\_bin\_idx}$, $n_{m-1}, n_m, n_{m+1}$.
       * `format = raw`: `a_m + ((n_m - n_{m-1})/((n_m - n_{m-1}) + (n_m - n_{m+1})))*h_m`.
       * `format = latex`: `a_m + \frac{(n_m - n_{m-1})}{(n_m - n_{m-1}) + (n_m - n_{m+1})} \cdot h_m`.

---

### IV. BỘ KIỂM THỬ NGHIỆM THU PHASE 3 (`tests/test-suite-03-phase3.tex`)

AI phải tạo kèm file `tests/test-suite-03-phase3.tex` thực hiện **6 kịch bản kiểm thử tự động** sau:

1. **Test 1 — Bài toán Mẫu số liệu ghép nhóm kinh điển (Chuẩn SGK Toán 11 & 12):**
   * Nạp `\StatCreateGrouped{id=diem_thi, data={[4;5)/3, [5;6)/8, [6;7)/15, [7;8)/12, [8;9)/7, [9;10]/5}}` và đặt `\StatSetMeta{id=diem_thi, round=2}`.
   * Kiểm tra tự động bằng `\AssertStatFpEqual`:
     * `\StatN{diem_thi}` $= 50$, `\StatGroupCount{diem_thi}` $= 6$.
     * Giá trị đại diện nhóm 1: `\StatValAt{id=diem_thi, index=1}` $= 4.5$.
     * Trung bình cộng: $\bar{x} = \frac{4.5\times 3 + 5.5\times 8 + 6.5\times 15 + 7.5\times 12 + 8.5\times 7 + 9.5\times 5}{50} = \frac{347}{50} = 6.94$.
     * Tứ phân vị thứ nhất $Q_1$ ($N/4 = 12.5$, rơi vào nhóm 3 là `[6;7)` có $cf_2 = 11, n_3 = 15, h_3 = 1$): $Q_1 = 6 + \frac{12.5 - 11}{15}\times 1 = 6.10$.
     * Trung vị $M_e$ ($N/2 = 25$, rơi vào nhóm 3 `[6;7)`): $M_e = 6 + \frac{25 - 11}{15}\times 1 = 6.9333... \rightarrow 6.93$.
     * Tứ phân vị thứ ba $Q_3$ ($3N/4 = 37.5$, rơi vào nhóm 4 `[7;8)` có $cf_3 = 26, n_4 = 12, h_4 = 1$): $Q_3 = 7 + \frac{37.5 - 26}{12}\times 1 = 7.9583... \rightarrow 7.96$.
     * Khoảng tứ phân vị $\Delta_Q = Q_3 - Q_1 = 7.958333... - 6.1 = 1.858333... \rightarrow 1.86$ *(chứng minh hệ thống trừ trên số raw 16 chữ số trước khi làm tròn!)*.
     * Mốt $M_o$ (nhóm 3 `[6;7)` có $n_3 = 15, n_2 = 8, n_4 = 12$): $M_o = 6 + \frac{15 - 8}{(15 - 8) + (15 - 12)}\times 1 = 6 + \frac{7}{10} = 6.70$.
2. **Test 2 — Kiểm tra `\StatCreateGroupedTable` (Tách dấu `;` ngoài ngoặc) & `GroupedMidpoints`:**
   * Nạp `\StatCreateGroupedTable{id=tbl, data={[0;10), [10;20), [20;30]; 5, 12, 8}}` và kiểm tra `\StatN{tbl}` $= 25$, `\StatLowerAt{id=tbl, index=2}` $= 10$.
   * Nạp `\StatCreateGroupedMidpoints{id=mid, data={5/5, 15/12, 25/8}}` (tự suy ra $h = 10$) và kiểm tra `\StatMean{mid}`, `\StatMedian{mid}` khớp hoàn toàn với `tbl`.
3. **Test 3 — Kiểm tra `GroupedDensity` (Lớp không đều) & `GroupedCumFreqUpper` (Ogive):**
   * Nạp `\StatCreateGroupedDensity{id=den, data={[0;10)/0.5, [10;30)/1.2, [30;60)/0.4}}` $\rightarrow$ tần số khôi phục là $5, 24, 12$ ($\StatN{den} = 41$), kiểm tra `\StatDensityAt{id=den, index=2}` $= 1.2$.
   * Nạp `\StatCreateGroupedCumFreqUpper{id=ogive, start=150, data={155/4, 160/14, 165/30, 170/40}}` $\rightarrow$ tần số khôi phục là $4, 10, 16, 10$.
4. **Test 4 — Kiểm tra Hiệu chỉnh liên tục $\pm 0.5$ (`GroupedFromDiscreteBins`) & Phân nhóm tự động (`\StatGroupRaw`):**
   * Nạp `\StatCreateGroupedFromDiscreteBins{id=disc, data={1-5/4, 6-10/12, 11-15/9}}` $\rightarrow$ kiểm tra `\StatLowerAt{id=disc, index=1}` $= 0.5$ và `\StatUpperAt{id=disc, index=1}` $= 5.5$.
   * Dùng `\StatGroupRaw{new_id=binned, src_id=toan10, start=2, width=3}` và kiểm tra tổng tần số bảo toàn bằng `9`.
5. **Test 5 — Kiểm tra Chuỗi Biểu thức Thế số (`\StatExportSymbolicSteps`):**
   * Kiểm tra `\edef\stepQOne{\StatExportSymbolicSteps{id=diem_thi, key=q1, format=raw, round=2}}` trả về chuỗi có giá trị `\fp_eval:n {\stepQOne}` bằng đúng `6.1`.
   * Hiển thị trực tiếp công thức `\[ Q_1 = \StatExportSymbolicSteps{id=diem_thi, key=q1, format=latex, round=2} = \StatQuartile{id=diem_thi, r=1} \]` trong tài liệu PDF kiểm thử.
6. **Test 6 — Kiểm tra Không Rò rỉ Khoảng trắng (Zero Spurious Spaces Test):**
   * Đặt toàn bộ 15 lệnh Constructor của Nhóm 2 vào giữa `A` và `B` trong `\sbox0{A...B}` và xác nhận `\wd0 = \wd2`.

---

### V. DANH SÁCH KIỂM TRA (CHECKLIST) TRƯỚC KHI AI TRẢ KẾT QUẢ PHASE 3

* \[ \] **Đầy đủ 15 Constructors Nhóm 2:** Hoạt động đúng với giao diện `key=value` ở tầng Document và chữ ký positional ở tầng `expl3`.
* \[ \] **Tách đúng dấu `;` trong `\StatCreateGroupedTable`:** Không bị cắt nhầm vào dấu `;` bên trong `[a_i; a_{i+1})`.
* \[ \] **Độ chính xác Nội suy:** $\Delta_Q = Q_3 - Q_1$ được tính từ giá trị `fp` 16 chữ số của $Q_3$ và $Q_1$ trước khi làm tròn.
* \[ \] **Hoàn thiện 4 Getters Ghép nhóm & 5 Lệnh Thế số:** `\StatLowerAt`, `\StatUpperAt`, `\StatBinWidthAt`, `\StatDensityAt` và `\StatExportSymbolicSteps` đều expandable 100%.
* \[ \] **Zero Spurious Spaces:** Vượt qua bài kiểm tra `\wd0 = \wd2`.