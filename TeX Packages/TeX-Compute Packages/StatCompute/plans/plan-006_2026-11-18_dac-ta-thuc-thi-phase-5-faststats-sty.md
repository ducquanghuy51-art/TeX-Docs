# BẢN ĐẶC TẢ THỰC THI CHI TIẾT — PHASE 5 (SPRINT 5)

## Hệ thống Toán tử Biến đổi, Đại số, Lọc, Tổ hợp & Chiếu Dữ liệu Đa biến (Nhóm 4)

### I. MỤC TIÊU & PHẠM VI CỦA PHASE 5

Kế thừa toàn bộ kiến trúc của Phase 1 – Phase 4 (đã có đầy đủ 48 Constructors cho 9 kiểu dữ liệu `type` và hơn 60 Expandable Getters), Phase 5 tập trung xây dựng **24 Toán tử Biến đổi & Đại số Tập dữ liệu (Module 1 — Nhóm 4)**. Đây là tầng cho phép người soạn đề thực hiện các phép biến đổi tuyến tính $Y = aX + b$, chuẩn hóa Z-score, lọc phần tử theo điều kiện, loại bỏ điểm ngoại lệ, gộp mẫu của nhiều lớp học, tính tích chập tổng hai biến ngẫu nhiên độc lập $Z = X + Y$, gộp lớp ghép nhóm (`Rebin`), và trích xuất phân phối biên / phân phối có điều kiện từ bảng chéo 2 chiều.

Phạm vi công việc của Phase 5 bao gồm:

1. **Nâng cấp `core/faststats-math.code.tex`:**
   * Cơ chế **Staging & Atomic Commit (`__faststats_stage_*`)** đảm bảo an toàn tuyệt đối khi biến đổi tại chỗ (`new_id` trùng `src_id`).
   * Bộ thay thế biến ngữ cảnh biểu thức (`x`, `val`, `weight`, `rel_weight`, `cum_weight`, `lower`, `upper`, `index`) an toàn bằng `l3regex` phục vụ `\StatTransformMap` và `\StatFilter`.
   * Chính sách chuẩn hóa xác suất sau biến đổi (`\__faststats_apply_rv_policy:nn {<id>} {<normalize_bool>}`).

2. **Tạo mới `module1/faststats-m1-transform.code.tex`:**
   * Cài đặt đầy đủ **24 Operations của Nhóm 4** chia theo 5 phân nhóm (4A: Đại số & Hàm số; 4B: Lọc, Ngoại lệ & Cắt lát; 4C: Tổ hợp & Tích chập Đa Dataset; 4D: Chuyển đổi Cấu trúc & Sắp xếp; 4E: Chiếu Dữ liệu Đa biến & Bảng chéo).

3. **Tạo mới `tests/test-suite-05-phase5.tex`:**
   * Bộ kiểm thử tự động kiểm tra toàn bộ 24 phép biến đổi, kiểm tra an toàn ghi đè `new_id = src_id`, kiểm tra ma trận tương thích kiểu dữ liệu và kiểm tra không rò rỉ khoảng trắng.

---

### II. QUY TẮC SỐNG CÒN CHO AI KHI VIẾT CODE PHASE 5 (MANDATORY RULES)

1. **Tương thích Ngược Tuyệt đối với Phase 1 – 4:**
   * Giữ nguyên mọi hàm và biến đã có. Cập nhật `fastStats.sty` để nạp thêm `module1/faststats-m1-transform.code.tex` ngay sau `faststats-m1-probmult.code.tex`.

2. **Quy tắc Bất biến Nguyên tử khi `new_id == src_id` (Atomic In-Place Safety):**
   * Người dùng rất thường xuyên viết `\StatTransformLinear{new_id=diem_thi, src_id=diem_thi, a=10, b=0}` hoặc `\StatFilter{new_id=d1, src_id=d1, where={val >= 5}}`.
   * Do đó, **tuyệt đối KHÔNG được gọi `\__faststats_init_dataset:nn {<new_id>} {<type>}` ở đầu hàm biến đổi trước khi đọc xong dữ liệu từ `<src_id>`** (vì làm vậy sẽ xóa sạch dữ liệu của `<src_id>` ngay lập tức!).
   * **Quy trình bắt buộc cho cả 23 lệnh nhận `new_id` và `src_id`:**
     1. Kiểm tra `<src_id>` tồn tại và kiểm tra `type` của `<src_id>` có được phép thực hiện phép toán hay không.
     2. Đọc từ `<src_id>` và tính toán toàn bộ kết quả mới vào **các biến staging cục bộ** (`\l__faststats_stage_labels_seq`, `\l__faststats_stage_values_fp_seq`, `\l__faststats_stage_weights_fp_seq`, `\l__faststats_stage_lower_fp_seq`, `\l__faststats_stage_upper_fp_seq`...).
     3. Nếu mọi kiểm tra hợp lệ thành công (ví dụ sau khi lọc vẫn còn $\ge 1$ phần tử), mới gọi `\__faststats_commit_stage:nnn {<new_id>} {<src_id>} {<target_type>}` để khởi tạo `<new_id>`, kế thừa metadata mô tả từ `<src_id>`, chép toàn bộ các biến `stage` vào biến toàn cục của `<new_id>`, rồi gọi `\faststats_rebuild_cache:n {<new_id>}`.

3. **Bảo toàn Nhãn Khoảng lớp khi Đảo chiều (`a < 0` trong `TransformLinear`):**
   * Khi biến đổi tuyến tính $Y = aX + b$ với $a < 0$ trên mẫu ghép nhóm (`grouped`), cận dưới mới là $a \cdot \text{upper}_i + b$ và cận trên mới là $a \cdot \text{lower}_i + b$, đồng thời thứ tự các lớp bị đảo ngược (lớp cuối trở thành lớp đầu). Gọi lại `\__faststats_commit_bins_to_dataset:n` để tự động sắp xếp lại tăng dần theo cận dưới mới!

---

### III. ĐẶC TẢ CHI TIẾT TỪNG FILE TRONG PHASE 5

---

#### FILE 1: Nâng cấp `core/faststats-math.code.tex` (Staging, Regex Evaluator & RV Policy)

##### Bước 1.1: Hệ thống Biến Staging & Hàm Commit Nguyên tử (`\__faststats_commit_stage:nnn`)

Khai báo các biến staging cục bộ ở đầu phần nâng cấp:
* `\seq_new:N \l__faststats_stage_labels_seq`
* `\seq_new:N \l__faststats_stage_lower_fp_seq`
* `\seq_new:N \l__faststats_stage_upper_fp_seq`
* `\seq_new:N \l__faststats_stage_values_fp_seq`
* `\seq_new:N \l__faststats_stage_weights_fp_seq`
* `\seq_new:N \l__faststats_stage_y_values_fp_seq`
* `\prop_new:N \l__faststats_stage_series_prop`

Cài đặt 2 hàm quản lý staging:
1. **`\__faststats_clear_stage:`**: Làm rỗng toàn bộ 7 biến staging trên.
2. **`\__faststats_commit_stage:nnn {<new_id>} {<src_id>} {<target_type>}`**:
   * Lưu tạm `g__faststats_#2_meta_prop` vào `\l__faststats_tmpa_prop` (nếu `#2` không rỗng).
   * Gọi `\__faststats_init_dataset:nn {#1} {#3}`.
   * Nếu `#2` không rỗng, sao chép các khóa cấu hình và mô tả (`round`, `quantile_method`, `var_mode`, `tolerance`, `title`, `unit`, `x_label`, `y_label`) từ `\l__faststats_tmpa_prop` sang `g__faststats_#1_meta_prop`.
   * Dùng `\seq_gset_eq:cN` và `\prop_gset_eq:cN` chép dữ liệu từ các biến `\l__faststats_stage_*` sang biến toàn cục `g__faststats_#1_*`.
   * Gọi `\faststats_rebuild_cache:n {#1}`.

##### Bước 1.2: Bộ Đánh giá Biểu thức Có Biến Ngữ cảnh (`\__faststats_eval_expr_with_vars:nnN`)

Phục vụ `\StatTransformMap` (dùng biến `x`) và `\StatFilter` (dùng các biến `val`, `weight`, `rel_weight`, `cum_weight`, `lower`, `upper`, `index`, `x`):
* **Vấn đề kỹ thuật:** Nếu dùng `\tl_replace_all:Nnn` thông thường để thay chữ `x` bằng giá trị số, nó sẽ làm hỏng các hàm toán học của `l3fp` có chứa chữ `x` như `exp(...)` hoặc `max(...)`!
* **Giải pháp bắt buộc bằng `l3regex`:**
  * Dùng ranh giới từ `\b` trong `l3regex` (`\regex_replace_all:nnN`) để chỉ thay thế đúng tên biến độc lập:
    * Trong `\StatTransformMap`: thay `\b x \b` bằng `(<val_fp>)`.
    * Trong `\StatFilter`: lần lượt thay `\b rel_weight \b` $\rightarrow$ `(<f_i>)`, `\b cum_weight \b` $\rightarrow$ `(<cf_i>)`, `\b weight \b` $\rightarrow$ `(<w_i>)`, `\b lower \b` $\rightarrow$ `(<a_i>)`, `\b upper \b` $\rightarrow$ `(<b_i>)`, `\b index \b` $\rightarrow$ `(<i>)`, và `\b (?:val|x) \b` $\rightarrow$ `(<x_i>)`.
  * Sau khi thay thế, đưa chuỗi biểu thức vào `\__faststats_eval_fp:nN` (hoặc `\fp_eval:n`) để tính kết quả.

##### Bước 1.3: Chính sách Chuẩn hóa Xác suất Sau Biến đổi (`\__faststats_apply_rv_policy:nn`)

Khi một dataset có `type = rv` vừa đi qua phép lọc (`Filter`, `Slice`, `TopK`), tổng trọng số $S = \sum p_i$ có thể nhỏ hơn $1$:
* **Chữ ký hàm:** `\__faststats_apply_rv_policy:nn {<id>} {<normalize_bool>}`
* **Logic thực thi:**
  1. Kiểm tra nếu `\faststats_get_type:n {#1}` là `rv`:
  2. Lấy tổng $S = \prop_item:cn { g__faststats_#1_meta_prop } { n_total }$ và `tol` $= \faststats_get_meta:nnn {#1} {tolerance} {1e-9}$.
  3. Nếu `<normalize_bool>` là `true`:
     * Nếu $S \le 0$, bắn lỗi `faststats/zero-total-weight`.
     * Duyệt `weights_fp_seq`, chia từng $p_i$ cho $S$: $p'_i = \fp_eval:n { p_i / S }$, cập nhật lại `weights_fp_seq`, đặt `meta_prop[is_normalized] = true` và gọi `\faststats_rebuild_cache:n {#1}`.
  4. Nếu `<normalize_bool>` là `false` (mặc định):
     * Nếu $\fp_compare:nNnTF { abs(S - 1) } > { tol }$, đặt `meta_prop[is_normalized] = false` và phát cảnh báo `\msg_warning:nnnn { faststats } { rv-sum-mismatch } {#1} {S}`.

---

#### FILE 2: `module1/faststats-m1-transform.code.tex` (24 Operations Nhóm 4)

##### Bước 2.1: Định nghĩa Bộ khóa `l3keys` cho Nhóm 4 (`faststats / transform`)

Khai báo bộ khóa dùng chung cho toàn bộ 24 lệnh biến đổi:
* `id .tl_set:N = \l__faststats_id_tl`
* `new_id .tl_set:N = \l__faststats_new_id_tl`
* `src_id .tl_set:N = \l__faststats_src_id_tl`
* `id1 .tl_set:N = \l__faststats_id_one_tl`
* `id2 .tl_set:N = \l__faststats_id_two_tl`
* `x_id .tl_set:N = \l__faststats_x_id_tl`
* `y_id .tl_set:N = \l__faststats_y_id_tl`
* `ids .tl_set:N = \l__faststats_ids_tl`
* `items .tl_set:N = \l__faststats_items_tl`
* `spec .tl_set:N = \l__faststats_spec_tl`
* `a .tl_set:N = \l__faststats_a_tl`
* `b .tl_set:N = \l__faststats_b_tl`
* `min .tl_set:N = \l__faststats_min_tl` (mặc định `0`)
* `max .tl_set:N = \l__faststats_max_tl` (mặc định `1`)
* `target .tl_set:N = \l__faststats_target_tl` (mặc định `1`)
* `expr .tl_set:N = \l__faststats_expr_tl`
* `where .tl_set:N = \l__faststats_where_tl`
* `mode .tl_set:N = \l__faststats_mode_tl`
* `method .tl_set:N = \l__faststats_method_tl` (mặc định `iqr`)
* `threshold .tl_set:N = \l__faststats_threshold_tl`
* `alpha .tl_set:N = \l__faststats_alpha_tl`
* `start .tl_set:N = \l__faststats_start_tl`
* `end .tl_set:N = \l__faststats_end_tl`
* `k .tl_set:N = \l__faststats_k_tl`
* `precision .tl_set:N = \l__faststats_precision_tl`
* `by .tl_set:N = \l__faststats_by_tl`
* `axis .tl_set:N = \l__faststats_axis_tl`
* `series .tl_set:N = \l__faststats_series_tl`
* `dim .tl_set:N = \l__faststats_dim_tl`
* `at .tl_set:N = \l__faststats_at_tl`
* `normalize .bool_set:N = \l__faststats_normalize_bool` (mặc định `false`)

---

##### Bước 2.2: Đặc tả Logic Chi tiết 24 Operations Nhóm 4

###### A. Phân nhóm 4A — Phép biến đổi Đại số & Hàm số (6 Operations)

1. **`\StatTransformLinear{new_id=<new_id>, src_id=<src_id>, a=<fp>, b=<fp>}`**:
   * **`expl3`:** `\faststats_transform_linear:nnnn {<new_id>} {<src_id>} {<a_fp>} {<b_fp>}`
   * **Kiểu hỗ trợ:** `raw`, `freq`, `grouped`, `rv`, `series`, `bivariate` (các kiểu khác bắn lỗi `faststats/incompatible-type`).
   * **Logic:**
     * Đánh giá $a = \fp_eval:n {#3}$ và $b = \fp_eval:n {#4}$.
     * Nếu $a = 0$: phát cảnh báo `\msg_warning:nnn { faststats } { degenerate-scale } {#1}`.
     * Xét theo `type` của `<src_id>`:
       * **`raw`, `freq`, `rv`:** Nếu $a = 0$ và `type = grouped` thì báo lỗi `invalid-interval`. Với mỗi $i = 1 \dots k$, tính $x'_i = \fp_eval:n { a * x_i + b }$, giữ nguyên $w_i$. Đưa qua `\__faststats_sort_and_merge_pairs:NNN` (tự động đảo thứ tự nếu $a < 0$ và gom thành 1 điểm $b$ nếu $a = 0$), commit vào `<new_id>` và gọi `\faststats_rebuild_cache:n {#1}`.
       * **`grouped`:** Kiểm tra $a \ne 0$ (nếu $a = 0$ bắn lỗi `invalid-interval`). Với mỗi lớp $i = 1 \dots k$:
         * Nếu $a > 0$: $\text{lower}'_i = a \cdot \text{lower}_i + b$, $\text{upper}'_i = a \cdot \text{upper}_i + b$.
         * Nếu $a < 0$: hoán đổi cận dưới và cận trên: $\text{lower}'_i = a \cdot \text{upper}_i + b$, $\text{upper}'_i = a \cdot \text{lower}_i + b$.
         * Đẩy vào `\l__faststats_bins_seq`, khởi tạo `<new_id>` (`grouped`), gọi `\__faststats_commit_bins_to_dataset:n {#1}` (hàm này tự động sắp xếp lại các lớp theo $\text{lower}'_i$ tăng dần!) và `\faststats_rebuild_cache:n {#1}`.
       * **`series`:** Giữ nguyên `labels_seq` và `values_fp_seq`, biến đổi từng tung độ $y'_i = \fp_eval:n { a * y_i + b }$ trong `weights_fp_seq`.
       * **`bivariate`:** Biến đổi trục $X$: $x'_i = \fp_eval:n { a * x_i + b }$, giữ nguyên `y_values_fp_seq` và `weights_fp_seq`.

2. **`\StatStandardize{new_id=<new_id>, src_id=<src_id>, mode=<pop|sample>}`**:
   * **`expl3`:** `\faststats_standardize:nnn {<new_id>} {<src_id>} {<mode_tl>}`
   * **Kiểu hỗ trợ:** `raw`, `freq`, `grouped`, `rv`, `series`.
   * **Logic:**
     * Xác định `mode`: nếu `#3` rỗng, mặc định là `pop` khi `type = rv`, và là `sample` cho các `type` còn lại.
     * Lấy $\bar{x} = \prop_item:cn {g__faststats_#2_metrics_prop} {mean}$ và độ lệch chuẩn $s$ (đọc `sd_pop` nếu `mode=pop`, đọc `sd_sample` nếu `mode=sample`).
     * Kiểm tra $s > 0$ (nếu $s = 0$ hoặc `NaN`, bắn lỗi `faststats/zero-variance`).
     * Gọi thẳng `\faststats_transform_linear:nnnn {#1} {#2} { 1 / (s) } { -(\bar{x}) / (s) }`.

3. **`\StatCenter{new_id=<new_id>, src_id=<src_id>}`**:
   * **`expl3`:** `\faststats_center:nn {<new_id>} {<src_id>}`
   * **Kiểu hỗ trợ:** `raw`, `freq`, `grouped`, `rv`, `series`.
   * **Logic:** Lấy $\bar{x}$ từ `metrics_prop[mean]` của `<src_id>`, gọi `\faststats_transform_linear:nnnn {#1} {#2} { 1 } { -(\bar{x}) }`.

4. **`\StatScaleMinMax{new_id=<new_id>, src_id=<src_id>, min=<u_fp>, max=<v_fp>}`**:
   * **`expl3`:** `\faststats_scale_minmax:nnnn {<new_id>} {<src_id>} {<u_fp>} {<v_fp>}`
   * **Kiểu hỗ trợ:** `raw`, `freq`, `grouped`, `rv`, `series`.
   * **Logic:**
     * Đánh giá $u = \fp_eval:n {#3}$ (mặc định `0`) và $v = \fp_eval:n {#4}$ (mặc định `1`). Nếu $u \ge v$, bắn lỗi `faststats/invalid-domain`.
     * Lấy $x_{\min}, x_{\max}$ và $R = x_{\max} - x_{\min}$ từ `metrics_prop` của `<src_id>`. Nếu $R \le 0$, bắn lỗi `faststats/zero-range`.
     * Đặt hệ số $a = \fp_eval:n { (v - u) / R }$ và $b = \fp_eval:n { u - a * x_{\min} }$.
     * Gọi `\faststats_transform_linear:nnnn {#1} {#2} {a} {b}`.

5. **`\StatTransformMap{new_id=<new_id>, src_id=<src_id>, expr={<fp_expr>}}`**:
   * **`expl3`:** `\faststats_transform_map:nnn {<new_id>} {<src_id>} {<fp_expr_tl>}`
   * **Kiểu hỗ trợ:** `raw`, `freq`, `rv` (các kiểu khác bắn lỗi `faststats/incompatible-type`).
   * **Logic:**
     * Duyệt $i = 1 \dots k$ trên `<src_id>`: lấy $x_i = \text{values}[i]$, $w_i = \text{weights}[i]$.
     * Thay thế biến `\b x \b` trong `<fp_expr_tl>` bằng `(<x_i>)` (theo Bước 1.2) và đánh giá thành $y_i$.
     * Đưa danh sách các cặp $(y_i, w_i)$ qua `\__faststats_sort_and_merge_pairs:NNN` (tự động sắp xếp tăng dần theo $y_i$ và cộng dồn trọng số các điểm có cùng ảnh $y_i$), lưu vào `<new_id>` (giữ nguyên `type` của `<src_id>`) và gọi `\faststats_rebuild_cache:n {#1}`.

6. **`\StatNormalizeWeights{new_id=<new_id>, src_id=<src_id>, target=<fp>}`**:
   * **`expl3`:** `\faststats_normalize_weights:nnn {<new_id>} {<src_id>} {<target_fp>}`
   * **Kiểu hỗ trợ:** `raw`, `freq`, `grouped`, `rv`, `categorical`, `series`.
   * **Logic:**
     * Đánh giá $T = \fp_eval:n {#3}$ (mặc định `1`). Nếu $T \le 0$, bắn lỗi `faststats/invalid-domain`.
     * Lấy tổng trọng số hiện tại $N = \prop_item:cn {g__faststats_#2_meta_prop} {n_total}$. Nếu $N \le 0$, bắn lỗi `faststats/zero-total-weight`.
     * Sao chép `<src_id>` sang `<new_id>` (nếu `type` của `<src_id>` là `raw` thì chuyển `type` của `<new_id>` thành `freq`).
     * Nhân mỗi phần tử trong `weights_fp_seq` với $T / N$: $w'_i = \fp_eval:n { w_i * T / N }$.
     * Đặt `meta_prop[is_normalized] = true` và gọi `\faststats_rebuild_cache:n {#1}`.

---

###### B. Phân nhóm 4B — Lọc, Loại bỏ Ngoại lệ & Cắt lát (5 Operations)

7. **`\StatFilter{new_id=<new_id>, src_id=<src_id>, where={<condition_expr>}, normalize=<bool>}`**:
   * **`expl3`:** `\faststats_filter:nnnn {<new_id>} {<src_id>} {<cond_expr_tl>} {<normalize_bool>}`
   * **Kiểu hỗ trợ:** `raw`, `freq`, `grouped`, `rv`, `categorical`, `series`, `bivariate` (không hỗ trợ `multiseries`, `contingency`).
   * **Logic:**
     * Làm rỗng các biến staging `\l__faststats_clear_stage:`.
     * Duyệt $i = 1 \dots k$ trên `<src_id>`:
       * Thay các biến ngữ cảnh `val`, `x`, `weight`, `rel_weight`, `cum_weight`, `lower`, `upper`, `index` trong `<cond_expr_tl>` bằng giá trị tương ứng tại dòng $i$ (theo Bước 1.2).
       * Đánh giá điều kiện bằng `\fp_compare:nNnTF { \fp_eval:n { <replaced_expr> } } != { 0 }`:
       * Nếu **Đúng** (thỏa điều kiện): đẩy dòng $i$ (`label`, `value`, `weight`, và `lower`/`upper` nếu `grouped`, hoặc `y_value` nếu `bivariate`) vào các biến staging.
     * Sau vòng lặp, kiểm tra `\seq_if_empty:NTF \l__faststats_stage_values_fp_seq`:
       * Nếu rỗng (không có phần tử nào thỏa mãn): bắn lỗi `\msg_error:nnn { faststats } { empty-after-filter } {#1}` và dừng (dữ liệu gốc của `<src_id>` vẫn nguyên vẹn!).
     * Nếu là `categorical` hoặc `series`, đánh lại chỉ số `stage_values_fp_seq` từ $1 \dots k_{\text{new}}$.
     * Gọi `\__faststats_commit_stage:nnn {#1} {#2} { \faststats_get_type:n {#2} }`.
     * Gọi `\__faststats_apply_rv_policy:nn {#1} {#4}`.

8. **`\StatTrimOutliers{new_id=<new_id>, src_id=<src_id>, method=<iqr|zscore>, threshold=<fp>}`**:
   * **`expl3`:** `\faststats_trim_outliers:nnnn {<new_id>} {<src_id>} {<method_tl>} {<threshold_fp>}`
   * **Kiểu hỗ trợ:** `raw`, `freq`, `series`.
   * **Logic:**
     * Kiểm tra `<method_tl>` thuộc `{iqr, zscore}` (mặc định `iqr` nếu rỗng; nếu khác báo lỗi `invalid-option`).
     * **Nếu `method = iqr`:**
       * Hệ số ngưỡng $k_{\text{th}} = \text{threshold}$ (mặc định `1.5` nếu rỗng; nếu $\le 0$ báo lỗi `invalid-domain`).
       * Lấy $Q_1, Q_3, \Delta_Q$ từ `metrics_prop` của `<src_id>`.
       * Đặt $L = \fp_eval:n { Q_1 - k_{\text{th}} * \Delta_Q }$ và $U = \fp_eval:n { Q_3 + k_{\text{th}} * \Delta_Q }$.
       * Gọi `\faststats_filter:nnnn {#1} {#2} { val >= L && val <= U } { false }` (với `series`, lọc theo `weight >= L && weight <= U`).
     * **Nếu `method = zscore`:**
       * Hệ số ngưỡng $k_{\text{th}} = \text{threshold}$ (mặc định `3` nếu rỗng).
       * Lấy $\bar{x}$ và $s = \text{sd\_sample}$ từ `metrics_prop`. Nếu $s \le 0$, bắn lỗi `zero-variance`.
       * Đặt $L = \fp_eval:n { \bar{x} - k_{\text{th}} * s }$ và $U = \fp_eval:n { \bar{x} + k_{\text{th}} * s }$.
       * Gọi `\faststats_filter:nnnn {#1} {#2} { val >= L && val <= U } { false }`.

9. **`\StatTrimPercent{new_id=<new_id>, src_id=<src_id>, alpha=<fp>}`**:
   * **`expl3`:** `\faststats_trim_percent:nnn {<new_id>} {<src_id>} {<alpha_fp>}`
   * **Kiểu hỗ trợ:** `raw`, `freq`.
   * **Logic:**
     * Đánh giá $\alpha$ qua `\__faststats_eval_fp:nN` (hỗ trợ cả `10%` $\rightarrow$ `0.1` lẫn `0.1`).
     * Kiểm tra $0 \le \alpha < 0.5$ (nếu sai bắn lỗi `faststats/invalid-domain`).
     * Lấy cỡ mẫu $N$, tính số lượng quan sát cần cắt ở mỗi đầu: $m = \fp_eval:n { floor( \alpha * N ) }$.
     * Nếu $N - 2m < 1$, bắn lỗi `faststats/insufficient-points`.
     * Nếu $m = 0$, chỉ cần `\faststats_clone:nn {#1} {#2}` và thoát.
     * Nếu $m > 0$: trên danh sách các cặp $(x_i, w_i)$ đã sắp xếp tăng dần của `<src_id>`, trừ dần trọng số ở đầu trái cho đủ tổng bằng $m$, và trừ dần trọng số ở đầu phải cho đủ tổng bằng $m$; giữ lại các phần tử ở giữa có trọng số còn lại $> 0$, commit vào `<new_id>` và gọi `\faststats_rebuild_cache:n {#1}`.

10. **`\StatSlice{new_id=<new_id>, src_id=<src_id>, start=<fp>, end=<fp>, mode=<index|value>, normalize=<bool>}`**:
    * **`expl3`:** `\faststats_slice:nnnnnn {<new_id>} {<src_id>} {<start_fp>} {<end_fp>} {<mode_tl>} {<normalize_bool>}`
    * **Kiểu hỗ trợ:** Tất cả trừ `contingency`.
    * **Logic:**
      * Đánh giá $s = \text{start}$ và $e = \text{end}$. Nếu $s > e$, bắn lỗi `faststats/invalid-slice-range`.
      * Kiểm tra `mode` thuộc `{index, value}` (mặc định `index`).
      * **Nếu `type = multiseries` (chỉ hỗ trợ `mode = index`):**
        * Kiểm tra $1 \le s \le e \le k$ nguyên. Trích xuất các nhãn từ vị trí $s$ đến $e$ trong `labels_seq`, và trong từng chuỗi của `series_prop` cũng trích xuất đúng các phần tử từ vị trí $s$ đến $e$.
      * **Với các `type` còn lại:**
        * Nếu `mode = index`: kiểm tra $1 \le s \le e \le k$, gọi `\faststats_filter:nnnn {#1} {#2} { index >= s && index <= e } {#6}`.
        * Nếu `mode = value`: gọi `\faststats_filter:nnnn {#1} {#2} { val >= s && val <= e } {#6}`.

11. **`\StatTopK{new_id=<new_id>, src_id=<src_id>, k=<int>, mode=<highest|lowest|most_freq|least_freq>}`**:
    * **`expl3`:** `\faststats_top_k:nnnn {<new_id>} {<src_id>} {<k_int>} {<mode_tl>}`
    * **Kiểu hỗ trợ:** `raw`, `freq`, `grouped`, `rv`, `categorical`, `series`, `bivariate`.
    * **Logic:**
      * Kiểm tra $1 \le k_{\text{top}} \le \text{GroupCount}$ nguyên (sai $\rightarrow$ `faststats/invalid-domain`).
      * Xác định `mode` mặc định: nếu `type` là `categorical` hoặc `series`, mặc định `most_freq`; các `type` khác mặc định `highest`.
      * Tạo danh sách các bản ghi dòng $i = 1 \dots k$ của `<src_id>`, sắp xếp theo tiêu chí:
        * `highest`: `val` giảm dần.
        * `lowest`: `val` tăng dần.
        * `most_freq`: `weight` giảm dần (nếu bằng nhau giữ thứ tự gốc).
        * `least_freq`: `weight` tăng dần.
      * Lấy đúng $k_{\text{top}}$ bản ghi đầu tiên. (Nếu `type` là `raw`, `freq`, `grouped`, `rv`, sắp xếp lại $k_{\text{top}}$ bản ghi đó theo `val` tăng dần để bảo toàn hợp đồng thứ tự). Commit vào `<new_id>` và gọi `\__faststats_apply_rv_policy:nn {#1} {false}`.

---

###### C. Phân nhóm 4C — Tổ hợp, Nối & Phép toán Tập hợp Nhiều Dataset (5 Operations)

12. **`\StatMerge{new_id=<new_id>, ids={<id1, id2, ...>}}`**:
    * **`expl3`:** `\faststats_merge:nn {<new_id>} {<clist_ids>}`
    * **Kiểu hỗ trợ:** `raw`, `freq`, `grouped`, `categorical`.
    * **Logic:**
      * Đưa `<clist_ids>` vào `seq`, kiểm tra có ít nhất 2 ID (nếu $< 2$ bắn lỗi `empty-input`).
      * Kiểm tra mọi ID trong danh sách đều tồn tại và có cùng `type` với ID đầu tiên (nếu khác `type` hoặc thuộc loại không hỗ trợ, bắn lỗi `faststats/incompatible-type`).
      * **Nếu `type` là `raw` hoặc `freq`:** Gom toàn bộ các cặp $(x_i, w_i)$ của tất cả các ID vào chung 2 danh sách tạm, gọi `\__faststats_sort_and_merge_pairs:NNN` (tự động cộng dồn tần số các giá trị trùng nhau), lưu vào `<new_id>` và gọi `\faststats_rebuild_cache:n {#1}`.
      * **Nếu `type` là `grouped`:** Kiểm tra mọi ID phải có cùng số lớp $k$ và khớp từng cận dưới `lower_fp_seq[i]`, cận trên `upper_fp_seq[i]` (nếu lệch bất kỳ cận nào $> 10^{-12}$, bắn lỗi `faststats/bin-mismatch`). Cộng dồn `weights_fp_seq[i]` của tất cả các ID theo từng lớp $i = 1 \dots k$, lưu vào `<new_id>` và gọi `\faststats_rebuild_cache:n {#1}`.
      * **Nếu `type` là `categorical`:** Duyệt tuần tự qua các ID, cộng dồn tần số cho các nhãn trùng tên (giữ thứ tự xuất hiện đầu tiên), lưu vào `<new_id>` và gọi `\faststats_rebuild_cache:n {#1}`.

13. **`\StatAppend{id=<id>, items={<items_clist>}}`**:
    * **`expl3`:** `\faststats_append:nn {<id>} {<clist_items>}`
    * **Kiểu hỗ trợ:** `raw`, `freq`, `grouped`, `categorical`, `series`, `bivariate`.
    * **Logic:**
      * Kiểm tra `<id>` tồn tại và `<clist_items>` không rỗng.
      * Tùy theo `type` của `<id>`:
        * `raw`: Nếu `meta_prop[sorted]` là `false` (`RawUnsorted`), đánh giá từng số trong `<clist_items>` và đẩy nối tiếp vào cuối `values_fp_seq`, `labels_seq` với trọng số `1`. Nếu `sorted = true`, gom các cặp hiện có cùng các số mới (trọng số `1`) qua `\__faststats_sort_and_merge_pairs:NNN`.
        * `freq`: Tách từng cặp `x/n` trong `<clist_items>`, gom cùng dữ liệu hiện có của `<id>` qua `\__faststats_sort_and_merge_pairs:NNN`.
        * `grouped`: Phân giải từng khoảng `[a;b)/n` trong `<clist_items>`, gom cùng các lớp hiện có của `<id>` và gọi `\__faststats_commit_bins_to_dataset:n {#1}`.
        * `categorical`: Tách từng cặp `label/n`, nếu `label` đã có trong `<id>` thì cộng dồn tần số, nếu chưa có thì nối vào cuối.
        * `series`: Tách từng cặp `t/y`, nối vào cuối `labels_seq` và `weights_fp_seq`, cập nhật `values_fp_seq` ($1 \dots k_{\text{new}}$).
        * `bivariate`: Tách từng cặp `x/y` (hoặc bộ ba `x/y/n` nếu `is_weighted = true`), nối vào cuối `values_fp_seq`, `y_values_fp_seq`, `weights_fp_seq`.
      * Gọi `\faststats_rebuild_cache:n {#1}`.

14. **`\StatConcatSeries{new_id=<new_id>, ids={<id1, id2, ...>}}`**:
    * **`expl3`:** `\faststats_concat_series:nn {<new_id>} {<clist_ids>}`
    * **Kiểu hỗ trợ:** `series`.
    * **Logic:**
      * Kiểm tra mọi ID trong `<clist_ids>` đều tồn tại và có `type = series` (sai $\rightarrow$ `faststats/incompatible-type`).
      * Duyệt tuần tự từng ID và từng phần tử trong ID đó:
        * Nếu nhãn thời gian `label` đã xuất hiện trước đó trong danh sách nối, phát cảnh báo `\msg_warning:nnn { faststats } { duplicate-series-label } {#1}`.
        * Nối tiếp `label` vào `\l__faststats_stage_labels_seq`, tung độ $y_i$ vào `\l__faststats_stage_weights_fp_seq`, và chỉ số tăng dần $1, 2, \dots, K_{\text{total}}$ vào `\l__faststats_stage_values_fp_seq`.
      * Commit vào `<new_id>` (`type = series`).

15. **`\StatZipBivariate{new_id=<new_id>, x_id=<x_id>, y_id=<y_id>}`**:
    * **`expl3`:** `\faststats_zip_bivariate:nnn {<new_id>} {<x_id>} {<y_id>}`
    * **Kiểu hỗ trợ:** `<x_id>` và `<y_id>` phải thuộc `{raw, series}`.
    * **Logic:**
      * Kiểm tra `<x_id>` và `<y_id>` tồn tại và thuộc `{raw, series}` (sai $\rightarrow$ `incompatible-type`).
      * Trích xuất danh sách các quan sát $X$ từ `<x_id>` (nếu `<x_id>` là `series`, lấy từ `weights_fp_seq`; nếu là `raw` đã gom trùng, bung từng giá trị $x_i$ theo bội số nguyên $w_i$, hoặc lấy trực tiếp `values_fp_seq` nếu `w_i = 1`). Làm tương tự để lấy danh sách các quan sát $Y$ từ `<y_id>`.
      * Kiểm tra độ dài của hai danh sách phải bằng nhau ($k_X = k_Y = k$, nếu lệch bắn lỗi `faststats/length-mismatch`) và $k \ge 2$ (nếu $< 2$ bắn lỗi `faststats/insufficient-points`).
      * Ghép từng cặp $(x_i, y_i)$ với trọng số `1` vào biến staging và commit vào `<new_id>` (`type = bivariate`).

16. **`\StatConvolutionRV{new_id=<new_id>, id1=<rv_id1>, id2=<rv_id2>}`**:
    * **`expl3`:** `\faststats_convolution_rv:nnn {<new_id>} {<rv1_id>} {<rv2_id>}`
    * **Kiểu hỗ trợ:** `rv`.
    * **Logic:**
      * Kiểm tra cả `<rv1_id>` và `<rv2_id>` tồn tại và đều có `type = rv` (sai $\rightarrow$ `faststats/incompatible-type`).
      * Làm rỗng 2 danh sách tạm `\l__faststats_conv_val_seq` và `\l__faststats_conv_wt_seq`.
      * Chạy 2 vòng lặp lồng nhau: với mỗi $i = 1 \dots k_1$ của `<rv1_id>` ($x_i, p_i$) và mỗi $j = 1 \dots k_2$ của `<rv2_id>` ($y_j, q_j$):
        * Tính tổng giá trị: $z = \fp_eval:n { x_i + y_j }$.
        * Tính tích xác suất: $r = \fp_eval:n { p_i * q_j }$.
        * Đẩy $z$ vào `\l__faststats_conv_val_seq` và $r$ vào `\l__faststats_conv_wt_seq`.
      * Khởi tạo `<new_id>` (`type = rv`), gọi `\__faststats_sort_and_merge_pairs:NNN \l__faststats_conv_val_seq \l__faststats_conv_wt_seq {#1}` (hàm này tự động sắp xếp các giá trị $z$ tăng dần và cộng dồn toàn bộ xác suất $p_i q_j$ của các cặp có cùng tổng $z$!), rồi gọi `\faststats_rebuild_cache:n {#1}`.

---

###### D. Phân nhóm 4D — Chuyển đổi Cấu trúc & Mức độ Chi tiết (4 Operations)

17. **`\StatRebin{new_id=<new_id>, src_id=<src_id>, spec={<spec_clist>}}`**:
    * **`expl3`:** `\faststats_rebin:nnn {<new_id>} {<src_id>} {<spec_clist>}`
    * **Kiểu hỗ trợ:** `grouped`.
    * **Logic:**
      * Kiểm tra `<src_id>` có `type = grouped` (sai $\rightarrow$ `faststats/incompatible-type`).
      * Lấy tổng số lớp hiện tại $k = \seq_count:c { g__faststats_#2_values_fp_seq }$.
      * Duyệt `<spec_clist>` (gồm các số nguyên dương $g_1, g_2, \dots, g_m$): kiểm tra mỗi $g_r \ge 1$ và tổng $\sum_{r=1}^m g_r = k$ (nếu tổng khác $k$, bắn lỗi `faststats/rebin-count-mismatch`).
      * Duyệt từng cụm $g_r$ lớp liên tiếp từ chỉ số `idx_start` đến `idx_end = idx_start + g_r - 1`:
        * Cận dưới của lớp gộp mới lấy từ `lower_fp_seq[idx_start]`.
        * Cận trên của lớp gộp mới lấy từ `upper_fp_seq[idx_end]`.
        * Tần số của lớp gộp mới bằng tổng $\sum_{j=\text{idx\_start}}^{\text{idx\_end}} \text{weights}[j]$.
      * Commit các lớp mới vào `<new_id>` (`type = grouped`) qua `\__faststats_commit_bins_to_dataset:n {#1}` và `\faststats_rebuild_cache:n {#1}`.

18. **`\StatDiscretize{new_id=<new_id>, src_id=<src_id>, precision=<int>}`**:
    * **`expl3`:** `\faststats_discretize:nnn {<new_id>} {<src_id>} {<precision_tl>}`
    * **Kiểu hỗ trợ:** `grouped`, `raw`, `freq`, `rv`.
    * **Logic:**
      * Xác định `target_type`: nếu `<src_id>` là `grouped` thì `target_type` là `freq`; các kiểu `raw`, `freq`, `rv` giữ nguyên `type`.
      * Duyệt $i = 1 \dots k$ trên `<src_id>`: lấy $x_i = \text{values}[i]$ (với `grouped`, đây chính là giá trị đại diện $c_i$) và $w_i = \text{weights}[i]$.
      * Nếu `<precision_tl>` không rỗng: kiểm tra là số nguyên $d \ge 0$, làm tròn $x'_i = \fp_eval:n { round(x_i, d) }$; nếu rỗng giữ nguyên $x'_i = x_i$.
      * Đưa các cặp $(x'_i, w_i)$ qua `\__faststats_sort_and_merge_pairs:NNN` (tự động gom tần số các giá trị trùng nhau sau khi làm tròn), lưu vào `<new_id>` với `target_type` và gọi `\faststats_rebuild_cache:n {#1}`.

19. **`\StatExpandToRaw{new_id=<new_id>, src_id=<src_id>}`**:
    * **`expl3`:** `\faststats_expand_to_raw:nn {<new_id>} {<src_id>}`
    * **Kiểu hỗ trợ:** `freq` (hoặc `raw`).
    * **Logic:**
      * Kiểm tra `<src_id>` thuộc `{freq, raw}` (sai $\rightarrow$ `faststats/incompatible-type`).
      * Duyệt $i = 1 \dots k$: kiểm tra mỗi trọng số $w_i$ phải là một số nguyên không âm ($\fp_compare:nNnTF { w_i } = { floor(w_i) }$ và $w_i \ge 0$; nếu có $w_i$ lẻ thập phân, bắn lỗi `faststats/non-integer-weight`).
      * Lặp `\int_step_inline:nn { \fp_to_int:n {w_i} }` để đẩy $x_i$ vào `\l__faststats_stage_values_fp_seq`, `\l__faststats_stage_labels_seq` và `1` vào `\l__faststats_stage_weights_fp_seq`.
      * Commit vào `<new_id>` với `type = raw`, đặt `meta_prop[sorted] = false` (để giữ nguyên danh sách $N$ phần tử đã bung rời rạc) và gọi `\faststats_rebuild_cache:n {#1}`.

20. **`\StatSort{new_id=<new_id>, src_id=<src_id>, by=<val_asc|val_desc|freq_asc|freq_desc|label_asc>}`**:
    * **`expl3`:** `\faststats_sort:nnn {<new_id>} {<src_id>} {<sort_key_tl>}`
    * **Kiểu hỗ trợ:** `raw`, `freq`, `rv`, `categorical`, `series`, `bivariate`.
    * **Logic:**
      * Kiểm tra `<sort_key_tl>` thuộc `{val_asc, val_desc, freq_asc, freq_desc, label_asc}` (sai $\rightarrow$ `faststats/invalid-option`).
      * Đóng gói từng dòng $i = 1 \dots k$ của `<src_id>` thành bản ghi `{<label>}{<val>}{<weight>}{<y_val>}`.
      * Dùng `\seq_sort:Nn` sắp xếp theo khóa `<sort_key_tl>`:
        * `val_asc` / `val_desc`: so sánh `<val>` bằng `\fp_compare:nNnTF`.
        * `freq_asc` / `freq_desc`: so sánh `<weight>` bằng `\fp_compare:nNnTF`.
        * `label_asc`: so sánh `<label>` bằng `\str_compare:nNnTF`.
      * Nếu `type` là `categorical` hoặc `series`, đánh lại `values_fp_seq` thành $1, 2, \dots, k$ theo thứ tự mới. Nếu `type` là `raw` hoặc `freq` và sắp xếp khác `val_asc`, đặt `meta_prop[sorted] = false`.
      * Commit vào `<new_id>` và gọi `\faststats_rebuild_cache:n {#1}`.

---

###### E. Phân nhóm 4E — Trích xuất Chiều & Chiếu Dữ liệu Đa biến (4 Operations)

21. **`\StatExtractAxis{new_id=<new_id>, src_id=<bivariate_id>, axis=<x|y>}`**:
    * **`expl3`:** `\faststats_extract_axis:nnn {<new_id>} {<src_id>} {<axis_tl>}`
    * **Kiểu hỗ trợ:** `bivariate`.
    * **Logic:**
      * Kiểm tra `<src_id>` có `type = bivariate` (sai $\rightarrow$ `incompatible-type`).
      * Kiểm tra `<axis_tl>` là `x` hoặc `y` (sai $\rightarrow$ `invalid-option`).
      * Lấy danh sách giá trị từ `values_fp_seq` (nếu `axis = x`) hoặc từ `y_values_fp_seq` (nếu `axis = y`), kết hợp với `weights_fp_seq` của `<src_id>`.
      * Khởi tạo `<new_id>` với `type = freq`, đưa qua `\__faststats_sort_and_merge_pairs:NNN` và gọi `\faststats_rebuild_cache:n {#1}`.

22. **`\StatExtractSeries{new_id=<new_id>, src_id=<multiseries_id>, series=<series_name>}`**:
    * **`expl3`:** `\faststats_extract_series:nnn {<new_id>} {<src_id>} {<series_name_tl>}`
    * **Kiểu hỗ trợ:** `multiseries`.
    * **Logic:**
      * Kiểm tra `<src_id>` có `type = multiseries` (sai $\rightarrow$ `incompatible-type`).
      * Kiểm tra `<series_name_tl>` có trong `g__faststats_#2_series_prop` (nếu không có, bắn lỗi `\msg_error:nnnn { faststats } { series-not-found } {#2} {#3}`).
      * Lấy `clist` giá trị của chuỗi `<series_name_tl>` kết hợp với `labels_seq` của `<src_id>`, gọi `\faststats_create_series_lists:nnn {#1} {<labels>} {<values>}`.

23. **`\StatMarginalize{new_id=<new_id>, src_id=<contingency_id>, dim=<row|col>}`**:
    * **`expl3`:** `\faststats_marginalize:nnn {<new_id>} {<src_id>} {<dim_tl>}`
    * **Kiểu hỗ trợ:** `contingency`.
    * **Logic:**
      * Kiểm tra `<src_id>` có `type = contingency` (sai $\rightarrow$ `incompatible-type`).
      * Kiểm tra `<dim_tl>` thuộc `{row, col}` (sai $\rightarrow$ `invalid-option`).
      * **Nếu `dim = row` (Phân phối biên theo hàng):**
        * Lấy $R$ nhãn từ `row_labels_seq` và $R$ tổng hàng $R_i = \prop_item:cn {g__faststats_#2_metrics_prop} {row_total_<i>}$.
        * Tạo dataset `<new_id>` (`type = categorical`) từ danh sách nhãn hàng và trọng số $R_1 \dots R_R$.
      * **Nếu `dim = col` (Phân phối biên theo cột):**
        * Lấy $C$ nhãn từ `col_labels_seq` và $C$ tổng cột $C_j = \prop_item:cn {g__faststats_#2_metrics_prop} {col_total_<j>}$.
        * Tạo dataset `<new_id>` (`type = categorical`) từ danh sách nhãn cột và trọng số $C_1 \dots C_C$.

24. **`\StatConditionalSlice{new_id=<new_id>, src_id=<contingency_id>, dim=<row|col>, at=<label_or_index>, normalize=<bool>}`**:
    * **`expl3`:** `\faststats_conditional_slice:nnnnn {<new_id>} {<src_id>} {<dim_tl>} {<selector_tl>} {<normalize_bool>}`
    * **Kiểu hỗ trợ:** `contingency`.
    * **Logic:**
      * Kiểm tra `<src_id>` có `type = contingency` và `<dim_tl>` thuộc `{row, col}`.
      * **Xác định chỉ số hàng $i_0$ (nếu `dim = row`) hoặc cột $j_0$ (nếu `dim = col`) từ `<selector_tl>`:**
        * Đầu tiên, duyệt `row_labels_seq` (hoặc `col_labels_seq`) tìm vị trí có nhãn khớp chính xác với `<selector_tl>`.
        * Nếu không khớp nhãn nào, kiểm tra xem `<selector_tl>` có phải là số nguyên hợp lệ nằm trong $[1, R]$ (hoặc $[1, C]$) không. Nếu vẫn không hợp lệ, bắn lỗi `\msg_error:nnnn { faststats } { label-not-found } {#2} {#4}`.
      * **Trích xuất lát cắt:**
        * Nếu `dim = row` tại hàng $i_0$: lấy $C$ nhãn từ `col_labels_seq` và $C$ ô tần số $n_{i_0, 1}, \dots, n_{i_0, C}$.
        * Nếu `dim = col` tại cột $j_0$: lấy $R$ nhãn từ `row_labels_seq` và $R$ ô tần số $n_{1, j_0}, \dots, n_{R, j_0}$.
      * Khởi tạo `<new_id>` (`type = categorical`) với các nhãn và tần số vừa trích xuất.
      * Nếu `<normalize_bool>` là `true`, gọi `\faststats_normalize_weights:nnn {#1} {#1} {1}` để quy đổi toàn bộ trọng số thành xác suất có điều kiện $P(\cdot \mid \text{condition})$.

---

### IV. BỘ KIỂM THỬ NGHIỆM THU PHASE 5 (`tests/test-suite-05-phase5.tex`)

AI phải tạo kèm file `tests/test-suite-05-phase5.tex` thực hiện **6 kịch bản kiểm thử tự động** sau:

1. **Test 1 — Biến đổi Tuyến tính $Y = aX + b$ ($a < 0$), Quy tâm, Z-score & In-Place Safety:**
   * Nạp `\StatCreateGrouped{id=g1, data={[4;6)/5, [6;8)/15, [8;10]/5}}` ($\bar{x} = 7$).
   * Thực hiện biến đổi tại chỗ (`new_id = src_id`) với hệ số âm $a = -2, b = 20$:
     `\StatTransformLinear{new_id=g1, src_id=g1, a=-2, b=20}`.
   * Kiểm tra: các khoảng lớp tự động đảo chiều và sắp xếp lại thành `[0; 4), [4; 8), [8; 12]`, và trung bình mới bằng đúng $-2 \times 7 + 20 = 6$.
   * Kiểm tra `\StatStandardize{new_id=g_z, src_id=g1, mode=pop}` cho `\StatMean{g_z}` $= 0$ và `\StatSDPop{g_z}` $= 1$.

2. **Test 2 — Ánh xạ Hàm Phi tuyến `\StatTransformMap` & Tích chập `\StatConvolutionRV`:**
   * Nạp biến ngẫu nhiên $X \in \{-1, 0, 1\}$ với xác suất $\{0.2, 0.5, 0.3\}$.
   * Gọi `\StatTransformMap{new_id=rv_sq, src_id=X, expr={x^2}}` $\rightarrow$ kiểm tra $-1$ và $1$ tự động gộp vào $Y = 1$ với xác suất $0.2 + 0.3 = 0.5$, và $E(X^2) = 0.5$.
   * Tạo 2 xúc xắc cân đối `xx1`, `xx2` bằng `\StatCreateDiscreteUniform{id=xx1, a=1, b=6}` và tính tổng `\StatConvolutionRV{new_id=tong_xx, id1=xx1, id2=xx2}`.
   * Kiểm tra: `\StatGroupCount{tong_xx}` $= 11$ (từ $2$ đến $12$), `\StatExpected{tong_xx}` $= 7$, và `\StatProbEq{id=tong_xx, x=7}` $= 6/36 \approx 0.1667$.

3. **Test 3 — Lọc Dữ liệu `\StatFilter` (Bảo vệ hàm `exp`), `\StatTrimOutliers` & `\StatTrimPercent`:**
   * Trên mẫu `toan10` (`2, 6, 7, 7, 8, 8, 8, 9, 10`), gọi `\StatTrimOutliers{new_id=toan10_clean, src_id=toan10, method=iqr, threshold=1.5}` $\rightarrow$ điểm ngoại lệ `2` bị loại bỏ, cỡ mẫu còn `8`.
   * Kiểm tra `\StatFilter` với biểu thức chứa hàm `exp(val) > exp(7)` chạy chính xác mà không làm hỏng từ khóa `exp`.

4. **Test 4 — Gộp Dataset `\StatMerge`, Gộp lớp `\StatRebin` & Rời rạc hóa `\StatDiscretize`:**
   * Gộp 2 lớp `lopA` và `lopB` bằng `\StatMerge` và kiểm tra cỡ mẫu bằng tổng $N_A + N_B$.
   * Gọi `\StatRebin{new_id=diem_gop, src_id=diem_thi, spec={2, 2, 2}}` trên mẫu 6 lớp `[4;5)..[9;10]` $\rightarrow$ thu được 3 lớp `[4;6), [6;8), [8;10]` với tần số cộng dồn đúng.

5. **Test 5 — Chiếu Dữ liệu Đa biến (`\StatExtractAxis`, `\StatMarginalize`, `\StatConditionalSlice`):**
   * Từ bảng chéo `ct` (`Nam/Nu` $\times$ `Dat/Truot`: `18, 2; 12, 8`), gọi `\StatMarginalize{new_id=m_row, src_id=ct, dim=row}` $\rightarrow$ kiểm tra tần số của `Nam` và `Nu` đều bằng `20`.
   * Gọi `\StatConditionalSlice{new_id=cond_nam, src_id=ct, dim=row, at=Nam, normalize=true}` $\rightarrow$ kiểm tra xác suất có điều kiện $P(\text{Dat} \mid \text{Nam}) = 18/20 = 0.9$.

6. **Test 6 — Kiểm tra Không Rò rỉ Khoảng trắng (Zero Spurious Spaces Test):**
   * Đặt toàn bộ 24 lệnh của Nhóm 4 vào giữa `A` và `B` trong `\sbox0{A...B}` và xác nhận `\wd0 = \wd2`.

---

### V. DANH SÁCH KIỂM TRA (CHECKLIST) TRƯỚC KHI AI TRẢ KẾT QUẢ PHASE 5

- [ ] **Đầy đủ 24 Operations Nhóm 4:** Hoạt động đúng với giao diện `key=value` ở tầng Document và chữ ký positional ở tầng `expl3`.
- [ ] **An toàn Tuyệt đối khi `new_id == src_id`:** Mọi phép biến đổi đều đi qua biến staging trước khi ghi đè vào `<new_id>`.
- [ ] **Regex Thay thế Biến An toàn:** Thay biến `x` hoặc `val` bằng `\b x \b` không làm hỏng tên hàm `exp`, `max` của `l3fp`.
- [ ] **Chính sách Xác suất `rv`:** Hỗ trợ đầy đủ cờ `normalize=true|false` sau khi lọc hoặc cắt lát.
- [ ] **Zero Spurious Spaces:** Vượt qua bài kiểm tra `\wd0 = \wd2`.