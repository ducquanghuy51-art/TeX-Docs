# BẢN ĐẶC TẢ THỰC THI CHI TIẾT — PHASE 1 (SPRINT 1)
## Hạt nhân Hệ thống, Key-Value Engine & Quản lý Vòng đời (Nhóm 5)

### I. MỤC TIÊU & PHẠM VI CỦA PHASE 1
Xây dựng toàn bộ khung xương sống của `fastStats.sty`, bao gồm 4 file mã nguồn và 1 file kiểm thử:
1. `fastStats.sty`: File entry point khai báo gói và nạp các module.
2. `core/faststats-kernel.code.tex`: Khai báo biến toàn cục, Sổ đăng ký Registry, Cấp phát/Giải phóng `Core Data Schema` (10 biến cốt lõi + 5 biến mở rộng), và toàn bộ 43 mã thông báo `l3msg`.
3. `core/faststats-keyval.code.tex`: Bộ phân giải `l3keys` cho các lệnh không mở rộng và bộ phân giải thuần mở rộng (expandable) bằng `\keyval_parse:NNn` hỗ trợ cả cú pháp `id=<id>` lẫn shorthand `{<id>}`.
4. `module1/faststats-m1-lifecycle.code.tex`: Cài đặt đầy đủ **22 APIs của Nhóm 5** (Quản lý Metadata, Cấu hình mặc định, Nhân bản, Đổi tên, Xóa, Dọn dẹp theo Prefix, Kiểm định toàn vẹn, Debug Dump & Serialize).
5. `tests/test-suite-01-phase1.tex`: Bộ kiểm thử tự động kiểm tra kết quả, kiểm tra rò rỉ khoảng trắng (spurious spaces) và kiểm tra chịu tải bộ nhớ.

---

### II. QUY TẮC SỐNG CÒN CHO AI KHI VIẾT CODE `expl3` (MANDATORY RULES)
1. **Tuyệt đối không dùng gói đồ họa:** Không gọi `\RequirePackage` tới `tikz`, `pgfplots`, `nicematrix`, `xcolor`... Chỉ sử dụng nhân `expl3` và `xparse` (hoặc `ltcmd` có sẵn trong LaTeX2e hiện đại).
2. **Bảo vệ khoảng trắng trong môi trường thường:** Mọi định nghĩa nằm ngoài `\ExplSyntaxOn ... \ExplSyntaxOff` phải kết thúc dòng bằng dấu `%`. Bên trong `\ExplSyntaxOn`, khoảng trắng bị bỏ qua nhưng phải cực kỳ cẩn thận khi dùng `\iow_term:n` hoặc trả về token list để không chèn dấu cách thừa.
3. **Quy ước biến tạm nội bộ:** Khai báo tập biến tạm dùng chung cho toàn gói mang tiền tố `\l__faststats_tmpa_tl`, `\l__faststats_tmpb_tl`, `\l__faststats_tmpa_seq`, `\l__faststats_tmpa_prop`, `\l__faststats_tmpa_int`, `\l__faststats_tmpa_fp`, `\l__faststats_tmpa_bool` để không bao giờ ghi đè lên `\l_tmpa_tl` của các gói khác.
4. **Hàm mở rộng (Expandable Functions):** Mọi hàm đánh dấu `★ EXPANDABLE` bắt buộc phải định nghĩa bằng `\cs_new:Npn` (KHÔNG dùng `\cs_new_protected:Npn`) và `\NewExpandableDocumentCommand`. Bên trong hàm expandable tuyệt đối KHÔNG dùng `\tl_set:Nn`, `\prop_get:NnN`, `\keys_set:nn`. Phải dùng `\prop_item:Nn` (hoặc `\prop_item:cn`), `\seq_item:cn`, `\tl_if_empty:nTF`, `\str_case:nnF`, và `\keyval_parse:NNn`.

---

### III. ĐẶC TẢ CHI TIẾT TỪNG FILE TRONG PHASE 1

---

#### FILE 1: `fastStats.sty` (Entry Point)
* **Nhiệm vụ:** Khai báo gói chuẩn LaTeX3, nạp các file con theo thứ tự phụ thuộc.
* **Cấu trúc bắt buộc:**
```latex
\NeedsTeXFormat{LaTeX2e}[2022-06-01]
\ProvidesExplPackage{fastStats}{2026-11-18}{1.0.0-phase1}
  {Headless Statistical & Probability Calculation Engine (LaTeX3/l3fp)}

% Nạp các module cốt lõi của Phase 1
\file_input:n { core/faststats-kernel.code.tex }
\file_input:n { core/faststats-keyval.code.tex }
\file_input:n { module1/faststats-m1-lifecycle.code.tex }
```
*(Lưu ý cho AI: Nếu người dùng yêu cầu xuất 1 file `fastStats.sty` độc lập duy nhất để test ngay, hãy gộp trực tiếp nội dung của 3 file con bên dưới vào đúng vị trí `\file_input:n`).*

---

#### FILE 2: `core/faststats-kernel.code.tex` (Hạt nhân, Schema & `l3msg`)

##### Bước 2.1: Khai báo Biến Toàn cục & Biến Tạm Nội bộ
AI phải khai báo chính xác các biến sau ở đầu file:
1. **Sổ đăng ký Dataset (Global Registry):**
   * `\seq_new:N \g__faststats_registry_seq` — Lưu danh sách các `<id>` theo thứ tự khởi tạo.
   * `\prop_new:N \g__faststats_registry_prop` — Lưu khóa `<id> -> 1` để tra cứu sự tồn tại $O(1)$ dạng expandable bằng `\prop_if_in:NnTF \g__faststats_registry_prop {<id>}`.
2. **Từ điển Cấu hình Mặc định Toàn cục (Global Default Metadata):**
   * `\prop_new:N \g__faststats_default_meta_prop`
   * Khởi tạo ngay 4 giá trị built-in mặc định vào `\g__faststats_default_meta_prop`:
     * `round` $\rightarrow$ `-1`
     * `quantile_method` $\rightarrow$ `legacy`
     * `var_mode` $\rightarrow$ `sample`
     * `tolerance` $\rightarrow$ `1e-9`
3. **Tập biến tạm nội bộ:**
   * `tl`: `\l__faststats_tmpa_tl`, `\l__faststats_tmpb_tl`, `\l__faststats_tmpc_tl`, `\l__faststats_id_tl`, `\l__faststats_src_id_tl`, `\l__faststats_new_id_tl`, `\l__faststats_key_tl`, `\l__faststats_fallback_tl`, `\l__faststats_mode_tl`, `\l__faststats_prefix_tl`.
   * `seq`: `\l__faststats_tmpa_seq`, `\l__faststats_tmpb_seq`.
   * `clist`: `\l__faststats_tmpa_clist`, `\l__faststats_keys_clist`, `\l__faststats_ids_clist`, `\l__faststats_types_clist`.
   * `int`: `\l__faststats_tmpa_int`, `\l__faststats_tmpb_int`.
   * `fp`: `\l__faststats_tmpa_fp`, `\l__faststats_tmpb_fp`.
   * `bool`: `\l__faststats_tmpa_bool`, `\l__faststats_force_bool`, `\l__faststats_need_rebuild_bool`.

##### Bước 2.2: Cấp phát & Giải phóng Động 15 Biến của một Dataset `<id>`
Mỗi `<id>` có 10 biến cốt lõi và 5 biến mở rộng. AI phải cài đặt 2 hàm nội bộ sau:

1. **Hàm cấp phát / làm sạch `\__faststats_init_dataset:nn {<id>} {<type>}`:**
   * Sử dụng `\tl_gclear_new:c`, `\seq_gclear_new:c`, `\prop_gclear_new:c` cho 15 biến:
     * `g__faststats_#1_type_tl` (gán giá trị `#2` bằng `\tl_gset:cn { g__faststats_#1_type_tl } {#2}`)
     * `g__faststats_#1_labels_seq`
     * `g__faststats_#1_lower_fp_seq`
     * `g__faststats_#1_upper_fp_seq`
     * `g__faststats_#1_values_fp_seq`
     * `g__faststats_#1_weights_fp_seq`
     * `g__faststats_#1_cum_weights_fp_seq`
     * `g__faststats_#1_rel_weights_fp_seq`
     * `g__faststats_#1_meta_prop`
     * `g__faststats_#1_metrics_prop`
     * `g__faststats_#1_y_values_fp_seq` *(mở rộng cho `bivariate`)*
     * `g__faststats_#1_series_prop` *(mở rộng cho `multiseries`)*
     * `g__faststats_#1_row_labels_seq` *(mở rộng cho `contingency`)*
     * `g__faststats_#1_col_labels_seq` *(mở rộng cho `contingency`)*
     * `g__faststats_#1_matrix_fp_seq` *(mở rộng cho `contingency`)*
   * Sao chép cấu hình mặc định hiện tại từ `\g__faststats_default_meta_prop` vào `g__faststats_#1_meta_prop` (dùng `\prop_gset_eq:cN { g__faststats_#1_meta_prop } \g__faststats_default_meta_prop`).
   * Đặt thêm khóa nội bộ vào `meta_prop`: `n_total -> 0`, `is_normalized -> false`, `last_validated_ok -> true`.
   * Đăng ký `#1` vào Registry:
     * Nếu `#1` chưa có trong `\g__faststats_registry_prop`, thêm `#1` vào cuối `\g__faststats_registry_seq` và đặt `\prop_gput:Nnn \g__faststats_registry_prop {#1} {1}`.

2. **Hàm thu hồi bộ nhớ `\__faststats_free_dataset:n {<id>}`:**
   * Làm rỗng toàn bộ 15 biến trên của `#1` bằng `\tl_gclear:c`, `\seq_gclear:c`, `\prop_gclear:c`.
   * Xóa `#1` khỏi `\g__faststats_registry_prop` (`\prop_gremove:Nn`) và xóa khỏi `\g__faststats_registry_seq` (`\seq_gremove_all:Nn`).

3. **Hàm kiểm tra tồn tại bắt buộc `\__faststats_assert_exists:nTF {<id>} {<true>} {<false>}`:**
   * Kiểm tra `\prop_if_in:NnTF \g__faststats_registry_prop {#1}`. Nếu có, chạy `<true>`; nếu không, gọi `\msg_error:nnn { faststats } { dataset-not-found } {#1}` rồi chạy `<false>`.

##### Bước 2.3: Khai báo Đầy đủ Danh mục Thông báo `l3msg`
AI phải dùng `\msg_new:nnnn { faststats } {<msg-name>} {<text>} {<help>}` để khai báo sẵn các mã lỗi/cảnh báo cốt lõi sau (đảm bảo không thiếu bất kỳ mã nào khi gọi `\msg_error` hoặc `\msg_warning`):
* `dataset-not-found`: `"Dataset '#1' does not exist in registry."`
* `dataset-already-exists`: `"Dataset '#1' already exists. Use force=true to overwrite."`
* `empty-input`: `"Input for '#1' cannot be empty."`
* `invalid-fp`: `"Invalid floating-point expression '#1'."`
* `malformed-pair`: `"Malformed pair '#1'. Expected format 'x/w'."`
* `malformed-triplet`: `"Malformed triplet '#1'. Expected format 'x/y/w'."`
* `ambiguous-slash`: `"Ambiguous slash in '#1'. Wrap fractions in braces like '{1/2}/5'."`
* `malformed-table`: `"Malformed 2-row table in '#1'. Expected exactly one top-level ';'."`
* `length-mismatch`: `"Length mismatch in '#1' (#2 != #3)."`
* `negative-weight`: `"Negative weight/frequency '#2' in dataset '#1'."`
* `zero-total-weight`: `"Total weight/frequency in dataset '#1' must be > 0."`
* `non-monotonic-cumfreq`: `"Cumulative frequencies in '#1' must be non-decreasing."`
* `invalid-probability`: `"Probability/relative frequency '#2' in '#1' outside [0, 1]."`
* `rv-sum-mismatch`: `"Sum of probabilities in '#1' is #2 (differs from 1)."`
* `relfreq-sum-mismatch`: `"Sum of relative frequencies in '#1' is #2 (differs from 1)."`
* `empty-label`: `"Empty category/axis label in dataset '#1'."`
* `invalid-interval`: `"Invalid interval '#2' in dataset '#1'."`
* `overlapping-bins`: `"Overlapping intervals detected in dataset '#1'."`
* `non-contiguous-bins`: `"Gap detected between intervals in dataset '#1'."`
* `incompatible-type`: `"Operation '#2' does not support dataset '#1' of type '#3'."`
* `unknown-meta-key`: `"Unknown metadata key '#1' ignored."`
* `invalid-option`: `"Invalid option value '#2' for key '#1'."`
* `integrity-check-failed`: `"Integrity check failed on dataset '#1': #2."`
* `missing-required-key`: `"Required key '#1' is missing in command '#2'."`

---

#### FILE 3: `core/faststats-keyval.code.tex` (Bộ Phân giải Key-Value 2 Tầng)

##### Bước 3.1: Bộ Phân giải Mở rộng (Expandable Key-Value Parser) bằng `\keyval_parse:NNn`
Đây là trái tim giúp các lệnh như `\StatGetType{id=diem_thi}` hoặc shorthand `\StatGetType{diem_thi}`, `\StatGetMeta{id=diem_thi, key=unit, fallback=cm}` hoạt động bên trong `\edef` và `\fp_eval:n`.

AI phải cài đặt cơ chế **Expandable Key-Value Extractor** như sau:
1. Để trích xuất một khóa `<target_key>` (hoặc nhận shorthand làm khóa `id`) từ chuỗi `<kv_input>` một cách thuần mở rộng (không gán biến!), hãy cài đặt hàm:
   `\__faststats_kv_extract:nnn {<kv_input>} {<target_key>} {<default_val>}` (★ EXPANDABLE):
   * Sử dụng `\keyval_parse:NNn \__faststats_kv_scan_single:n \__faststats_kv_scan_pair:nn {<kv_input>}` để biến chuỗi `<kv_input>` thành danh sách các cặp chuẩn hóa `{id}{<val>}` (khi gặp shorthand không dấu `=`) và `{<key>}{<val>}` (khi gặp `key=val`).
   * Cụ thể:
     ```latex
     \cs_new:Npn \__faststats_kv_scan_single:n #1 { { id } {#1} }
     \cs_new:Npn \__faststats_kv_scan_pair:nn #1#2 { {#1} {#2} }
     ```
   * Sau đó dùng vòng đệ quy đuôi (tail-recursion) duyệt qua các cặp `{<k>}{<v>}` vừa sinh ra: nếu `\str_if_eq:nnTF {#1} {<target_key>}` đúng thì ghi nhận giá trị `<v>` mới nhất; khi duyệt hết danh sách thì trả về giá trị tìm được (hoặc `<default_val>` nếu không tìm thấy).
2. **Tại sao cách này siêu việt?**
   * Hoàn toàn **100% expandable** (chỉ dùng `\keyval_parse:NNn`, `\str_if_eq:nnTF` và đệ quy đuôi, không dùng bất kỳ phép gán `\tl_set:Nn` nào!).
   * Chấp nhận cả `\StatGetType{diem_thi}` lẫn `\StatGetType{id=diem_thi}`.
   * Chấp nhận thứ tự khóa bất kỳ: `\StatGetMeta{key=unit, id=diem_thi, fallback=cm}` hay `\StatGetMeta{id=diem_thi, key=unit}` đều lấy đúng `id`, `key`, `fallback`!

##### Bước 3.2: Bộ khóa `l3keys` cho Metadata & Cấu hình (`faststats / meta`)
Định nghĩa `\keys_define:nn { faststats / meta }` phục vụ `\StatSetMeta` và `\StatSetDefaultMeta`:
* **Khóa `id`:** `id .tl_set:N = \l__faststats_id_tl`.
* **11 Khóa mô tả (Descriptive Keys):** `title`, `subtitle`, `unit`, `x_label`, `y_label`, `x_unit`, `y_unit`, `source`, `author`, `grade_level`, `notes`.
  * Khi một khóa mô tả được truyền vào, đưa cặp `<key> -> <val>` vào một `prop` tạm `\l__faststats_meta_updates_prop`.
* **4 Khóa cấu hình tính toán (Computational Keys):**
  1. `round`: Kiểm tra `<val>` là số nguyên $\ge -1$. Nếu sai, gọi `\msg_error:nnnn { faststats } { invalid-option } { round } {#1}`. Nếu đúng, lưu vào `\l__faststats_meta_updates_prop` và bật cờ `\bool_set_true:N \l__faststats_need_rebuild_bool`.
  2. `quantile_method`: Chỉ nhận `legacy`, `inclusive`, hoặc `exclusive` (kiểm tra bằng `\str_case:nnF`). Nếu đúng, lưu và bật cờ `\l__faststats_need_rebuild_bool`; nếu sai, báo lỗi `invalid-option`.
  3. `var_mode`: Chỉ nhận `sample` hoặc `pop`. Nếu đúng, lưu và bật cờ `\l__faststats_need_rebuild_bool`; nếu sai, báo lỗi `invalid-option`.
  4. `tolerance`: Đánh giá bằng `\fp_eval:n {#1}`, kiểm tra $> 0$. Nếu đúng, lưu và bật cờ `\l__faststats_need_rebuild_bool`; nếu sai, báo lỗi `invalid-option`.
* **Khóa lạ (`unknown`):** Phát cảnh báo `\msg_warning:nnn { faststats } { unknown-meta-key } { \l_keys_key_str }`.

---

#### FILE 4: `module1/faststats-m1-lifecycle.code.tex` (22 APIs Nhóm 5 + Hàm Tạo Test Dataset)

> **Lưu ý đặc biệt cho Phase 1:** Để kiểm thử độc lập toàn bộ 22 lệnh của Nhóm 5 ngay trong Phase 1 (trước khi có các Constructor ở Phase 2), AI phải cài đặt sẵn hàm lõi `\faststats_rebuild_cache:n {<id>}` (ở Phase 1 hàm này tính lại `cum_weights_fp_seq`, `rel_weights_fp_seq` và `meta_prop[n_total]` từ `weights_fp_seq`) và một lệnh nội bộ hỗ trợ tạo nhanh dataset mẫu `\StatInitEmpty{id=<id>, type=<type>}` (gọi `\__faststats_init_dataset:nn`).

Dưới đây là đặc tả cài đặt từng lệnh trong **5 phân nhóm 5A – 5E**:

##### Phân nhóm 5A: Quản lý Siêu dữ liệu & Cấu hình Tính toán (6 APIs)

1. **`\StatSetMeta{id=<id>, <key=val, ...>}` (và alias `\StatConfig`):**
   * **`expl3` API:** `\faststats_set_meta:nn {<id>} {<kv_list>}`
   * **Logic thực thi:**
     * Ở tầng Document (`\StatSetMeta{#1}`): Parse `#1` qua `faststats / meta` để tách `id` (nếu phần tử đầu không có dấu `=`, hỗ trợ shorthand gán làm `id`) và gom các khóa còn lại vào `\l__faststats_meta_updates_prop`.
     * Kiểm tra `\l__faststats_id_tl` khác rỗng và tồn tại trong Registry (`\__faststats_assert_exists:nTF`).
     * Duyệt `\l__faststats_meta_updates_prop` và cập nhật vào `\g__faststats_<id>_meta_prop`.
     * Nếu `\l__faststats_need_rebuild_bool` là `true`, gọi `\faststats_rebuild_cache:n {<id>}`.
     * Tạo alias `\NewCommandCopy \StatConfig \StatSetMeta`.

2. **`\StatSetDefaultMeta{<key=val, ...>}`:**
   * **`expl3` API:** `\faststats_set_default_meta:n {<kv_list>}`
   * **Logic thực thi:** Parse `<kv_list>` qua `faststats / meta` và cập nhật các khóa hợp lệ vào `\g__faststats_default_meta_prop`.

3. **`\StatGetMeta{id=<id>, key=<key>, fallback=<val>}` (★ EXPANDABLE):**
   * **`expl3` API:**
     * Bản mở rộng: `\faststats_get_meta:nnn {<id>} {<key>} {<fallback_tl>}` (★ EXPANDABLE)
     * Bản gán biến: `\faststats_get_meta:nnnN {<id>} {<key>} {<fallback_tl>} \l_out_tl`
   * **Logic thực thi (Bản mở rộng):**
     * Dùng `\__faststats_kv_extract:nnn` trích xuất `id`, `key`, `fallback` (mặc định rỗng).
     * Kiểm tra `<id>` có trong `\g__faststats_registry_prop` bằng `\prop_if_in:NnTF`. Nếu không có $\rightarrow$ trả về `<fallback>`.
     * Nếu có `<id>`: Kiểm tra `<key>` có trong `g__faststats_<id>_meta_prop` bằng `\prop_if_in:cnTF`. Nếu có $\rightarrow$ trả về `\prop_item:cn { g__faststats_<id>_meta_prop } {<key>}`.
     * Nếu không có trong `meta_prop` của `<id>`: Kiểm tra trong `\g__faststats_default_meta_prop` bằng `\prop_if_in:NnTF`. Nếu có $\rightarrow$ trả về `\prop_item:Nn \g__faststats_default_meta_prop {<key>}`; nếu không $\rightarrow$ trả về `<fallback>`.

4. **`\StatHasMetaTF{id=<id>, key=<key>}{<true_code>}{<false_code>}` (★ EXPANDABLE, kèm `T`, `F`):**
   * **`expl3` API:** `\faststats_has_meta:nnTF {<id>} {<key>} {<true>} {<false>}` (kèm `:nnT`, `:nnF`, `\faststats_has_meta_p:nn`).
   * **Logic thực thi:** Trích xuất `id` và `key` bằng `\__faststats_kv_extract:nnn`. Kiểm tra `<id>` tồn tại trong `\g__faststats_registry_prop` VÀ `<key>` tồn tại trực tiếp trong `g__faststats_<id>_meta_prop` (dùng `\prop_if_in:cnTF`).

5. **`\StatRemoveMeta{id=<id>, keys={<keys_clist>}}`:**
   * **`expl3` API:** `\faststats_remove_meta:nn {<id>} {<clist_keys>}`
   * **Logic thực thi:** Kiểm tra `<id>` tồn tại. Duyệt từng `<k>` trong `<clist_keys>`, xóa khỏi `g__faststats_<id>_meta_prop` bằng `\prop_gremove:cn`. Nếu `<k>` thuộc `{round, quantile_method, var_mode, tolerance}`, khôi phục giá trị mặc định từ `\g__faststats_default_meta_prop` vào `g__faststats_<id>_meta_prop` và gọi `\faststats_rebuild_cache:n {<id>}`.

6. **`\StatCopyMeta{target_id=<target_id>, src_id=<src_id>, keys={<keys_clist>}}`:**
   * **`expl3` API:** `\faststats_copy_meta:nnn {<target_id>} {<src_id>} {<clist_keys>}`
   * **Logic thực thi:** Kiểm tra cả `<target_id>` và `<src_id>` tồn tại. Nếu `<keys_clist>` rỗng, sao chép mọi khóa từ `g__faststats_<src_id>_meta_prop` sang `g__faststats_<target_id>_meta_prop` **ngoại trừ** các khóa trạng thái nội bộ (`n_total`, `is_normalized`, `last_validated_ok`, `rows`, `cols`, `series_names`, `series_count`). Nếu `<keys_clist>` khác rỗng, chỉ chép các khóa được liệt kê (nếu tồn tại ở `<src_id>`). Gọi `\faststats_rebuild_cache:n {<target_id>}`.

---

##### Phân nhóm 5B: Quản lý Vòng đời & Sổ đăng ký Dataset (6 APIs)

7. **`\StatClone{new_id=<new_id>, src_id=<src_id>}`:**
   * **`expl3` API:** `\faststats_clone:nn {<new_id>} {<src_id>}`
   * **Logic thực thi:**
     * Kiểm tra `<src_id>` tồn tại. Nếu `<new_id>` trùng `<src_id>`, thoát ngay (no-op).
     * Lấy `type` của `<src_id>`, gọi `\__faststats_init_dataset:nn {<new_id>} {<type>}`.
     * Dùng `\seq_gset_eq:cc` và `\prop_gset_eq:cc` để sao chép sâu toàn bộ 14 biến (`labels_seq`, `lower_fp_seq`, `upper_fp_seq`, `values_fp_seq`, `weights_fp_seq`, `cum_weights_fp_seq`, `rel_weights_fp_seq`, `meta_prop`, `metrics_prop`, `y_values_fp_seq`, `series_prop`, `row_labels_seq`, `col_labels_seq`, `matrix_fp_seq`) từ `<src_id>` sang `<new_id>`.

8. **`\StatRename{old_id=<old_id>, new_id=<new_id>, force=<bool>}`:**
   * **`expl3` API:** `\faststats_rename:nnn {<old_id>} {<new_id>} {<force_bool>}`
   * **Logic thực thi:**
     * Kiểm tra `<old_id>` tồn tại. Nếu `<old_id>` trùng `<new_id>`, thoát ngay.
     * Kiểm tra `<new_id>` đã tồn tại chưa: nếu đã tồn tại và `force = false` (mặc định), bắn lỗi `\msg_error:nnn { faststats } { dataset-already-exists } {<new_id>}` và dừng.
     * Nếu hợp lệ: gọi `\faststats_clone:nn {<new_id>} {<old_id>}` rồi gọi `\__faststats_free_dataset:n {<old_id>}`.

9. **`\StatDelete{id=<id>}` (hỗ trợ shorthand `\StatDelete{<id>}`):**
   * **`expl3` API:** `\faststats_delete:n {<id>}`
   * **Logic thực thi:** Kiểm tra `<id>` trong `\g__faststats_registry_prop`. Nếu không tồn tại, phát cảnh báo `\msg_warning:nnn { faststats } { dataset-not-found } {#1}`; nếu tồn tại, gọi `\__faststats_free_dataset:n {#1}`.

10. **`\StatDeleteMany{ids={<id1, id2, ...>}}`:**
    * **`expl3` API:** `\faststats_delete_many:n {<clist_ids>}`
    * **Logic thực thi:** Dùng `\clist_map_inline:nn {#1} { \faststats_delete:n {##1} }`.

11. **`\StatPurgePrefix{prefix=<prefix>}` (hỗ trợ shorthand `\StatPurgePrefix{<prefix>}`):**
    * **`expl3` API:** `\faststats_purge_prefix:n {<prefix_tl>}`
    * **Logic thực thi:**
      * Nếu `<prefix_tl>` rỗng, bắn lỗi `\msg_error:nnn { faststats } { empty-input } { PurgePrefix }` và dừng.
      * Duyệt qua `\g__faststats_registry_seq`: với mỗi `<id>`, kiểm tra xem chuỗi `<id>` có bắt đầu bằng `<prefix_tl>` hay không (dùng `\str_range:nnn {<id>} {1} { \str_count:n {<prefix_tl>} }` so sánh bằng `\str_if_eq:eeTF` với `<prefix_tl>`). Nếu khớp, gọi `\__faststats_free_dataset:n {<id>}`.

12. **`\StatResetAll{mode=<keep_defaults|full>}` (cho phép gọi `\StatResetAll{}` rỗng mặc định `keep_defaults`):**
    * **`expl3` API:** `\faststats_reset_all:n {<mode_tl>}`
    * **Logic thực thi:**
      * Kiểm tra `<mode_tl>` thuộc `{keep_defaults, full}` (nếu rỗng gán `keep_defaults`; nếu khác báo lỗi `invalid-option`).
      * Duyệt `\g__faststats_registry_seq` và gọi `\__faststats_free_dataset:n` cho từng `<id>`, sau đó làm rỗng `\g__faststats_registry_seq` và `\g__faststats_registry_prop`.
      * Nếu `<mode_tl>` là `full`, làm rỗng `\g__faststats_default_meta_prop` và nạp lại 4 giá trị built-in mặc định (`round=-1`, `quantile_method=legacy`, `var_mode=sample`, `tolerance=1e-9`).

---

##### Phân nhóm 5C: Truy vấn Trạng thái & Điều hướng Luồng (4 nhóm API — ★ EXPANDABLE 100%)

13. **`\StatIfExistTF{id=<id>}{<true_code>}{<false_code>}` (kèm `\StatIfExistT`, `\StatIfExistF`, hỗ trợ shorthand `{<id>}`):**
    * **`expl3` API:** `\faststats_if_exist:nTF {<id>} {<true>} {<false>}` (kèm `:nT`, `:nF`, `\faststats_if_exist_p:n`) (★ EXPANDABLE).
    * **Logic thực thi:** Trích xuất `id` bằng `\__faststats_kv_extract:nnn {#1} {id} {}`, kiểm tra `\prop_if_in:peTF \g__faststats_registry_prop { <extracted_id> } {#2} {#3}`.

14. **`\StatGetType{id=<id>}` (hỗ trợ shorthand `\StatGetType{<id>}`) (★ EXPANDABLE):**
    * **`expl3` API:** `\faststats_get_type:n {<id>}` (★ EXPANDABLE) và `\faststats_get_type:nN {<id>} \l_out_tl`.
    * **Logic thực thi:** Nếu `<id>` có trong `\g__faststats_registry_prop`, mở rộng `\tl_use:c { g__faststats_<id>_type_tl }`; nếu không có, trả về rỗng (bản `:nN` thì bắn lỗi `dataset-not-found`).

15. **`\StatIfTypeTF{id=<id>, types={<expected_types_clist>}}{<true_code>}{<false_code>}` (kèm `T`, `F` — ★ EXPANDABLE):**
    * **`expl3` API:** `\faststats_if_type:nnTF {<id>} {<clist_types>} {<true>} {<false>}` (★ EXPANDABLE).
    * **Logic thực thi:** Kiểm tra `<id>` tồn tại VÀ duyệt từng phần tử trong `<clist_types>` bằng hàm expandable `\clist_map_function:nN` để so khớp với `g__faststats_<id>_type_tl`.

16. **`\StatListDatasets` & `\StatCountDatasets` (★ EXPANDABLE):**
    * **`expl3` API:** `\faststats_list_datasets:` (trả về `clist` phân cách bởi `, `) và `\faststats_count_datasets:` (trả về số nguyên `\seq_count:N \g__faststats_registry_seq`) (★ EXPANDABLE).
    * **Cú pháp Document:** `\StatListDatasets` và `\StatCountDatasets` (không nhận đối số).

---

##### Phân nhóm 5D: Kiểm định Toàn vẹn Dữ liệu & Ngữ nghĩa Toán học (4 APIs)

17. **`\StatValidate{id=<id>, mode=<strict|lenient>}`:**
    * **`expl3` API:** `\faststats_validate:nn {<id>} {<mode_tl>}`
    * **Logic thực thi:**
      * Kiểm tra `<id>` tồn tại. Mặc định `mode = strict`. Đặt cờ cục bộ `\l__faststats_valid_ok_bool = true`.
      * Thực hiện 5 bài kiểm tra theo `type` của `<id>`:
        1. **Đồng bộ độ dài `seq`:** Với `raw`, `freq`, `grouped`, `rv`, `categorical`, `series`: kiểm tra độ dài $k$ của `labels_seq`, `values_fp_seq`, `weights_fp_seq`, `cum_weights_fp_seq`, `rel_weights_fp_seq` phải bằng nhau. Riêng `grouped`: `lower_fp_seq` và `upper_fp_seq` cũng phải có độ dài $k$. Riêng `bivariate`: `y_values_fp_seq` phải có độ dài $k$. Riêng `contingency`: `matrix_fp_seq` phải có độ dài đúng bằng `rows * cols`.
        2. **Trọng số không âm & Tổng dương:** Nếu $k > 0$ (đã nạp dữ liệu), kiểm tra mọi $w_i \ge 0$ và tổng trọng số $N > 0$ (trừ `series` và `bivariate` cho phép $y_i$ âm).
        3. **Tính đơn điệu của `cum_weights_fp_seq`:** Kiểm tra $cf_i \ge cf_{i-1} - 10^{-12}$.
        4. **Kiểm tra khoảng `grouped`:** Với mọi $i$, $a_i < a_{i+1}$ và không chồng lấn ($a_i^{\text{upper}} \le a_{i+1}^{\text{lower}} + 10^{-12}$).
        5. **Kiểm tra xác suất `rv`:** Mọi $p_i \in [0, 1]$ và $\left|\sum p_i - 1\right| \le \text{tolerance}$.
      * Cập nhật `meta_prop[last_validated_ok]` thành `true` hoặc `false`. Nếu phát hiện lỗi: ở chế độ `strict` gọi `\msg_error:nnnn { faststats } { integrity-check-failed } {<id>} {<reason>}`; ở chế độ `lenient` gọi `\msg_warning:nnnn`.

18. **`\StatIsValidTF{id=<id>}{<true_code>}{<false_code>}` (★ EXPANDABLE, kèm `T`, `F`, hỗ trợ shorthand `{<id>}`):**
    * **`expl3` API:** `\faststats_is_valid:nTF {<id>} {<true>} {<false>}` (★ EXPANDABLE).
    * **Logic thực thi:** Kiểm tra `<id>` tồn tại VÀ khóa `last_validated_ok` trong `g__faststats_<id>_meta_prop` có giá trị bằng `true`.

19. **`\StatAssertCompatibleTF{id1=<id1>, id2=<id2>, op=<operation_type>}{<true_code>}{<false_code>}` (★ EXPANDABLE, kèm `T`, `F`):**
    * **`expl3` API:** `\faststats_assert_compatible:nnnTF {<id1>} {<id2>} {<op_tl>} {<true>} {<false>}` (★ EXPANDABLE).
    * **Logic thực thi:** Kiểm tra cả `<id1>` và `<id2>` tồn tại, sau đó xét `<op_tl>`:
      * `merge`: Cùng `type` và `type` thuộc `{raw, freq, grouped, categorical}`; nếu `grouped`, hai chuỗi `\seq_use:cn { g__faststats_<id>_lower_fp_seq } {,}` và `upper_fp_seq` phải giống hệt nhau.
      * `zip`: Cả hai có `type` thuộc `{raw, series}` và có cùng số lượng phần tử (`\seq_count:c` của `values_fp_seq` bằng nhau).
      * `compare_box`: Cả hai có `type` thuộc `{raw, freq, grouped}`.
      * `multiseries`: Cả hai có `type = series` và chuỗi `\seq_use:cn { g__faststats_<id>_labels_seq } {,}` giống hệt nhau.

20. **`\StatRebuildCache{id=<id>}` (hỗ trợ shorthand `\StatRebuildCache{<id>}`):**
    * **`expl3` API:** `\faststats_rebuild_cache:n {<id>}`
    * **Logic thực thi (trong Phase 1):**
      * Kiểm tra `<id>` tồn tại. Xóa trắng `g__faststats_<id>_metrics_prop`.
      * Nếu `weights_fp_seq` không rỗng: duyệt `weights_fp_seq` để tính lại `cum_weights_fp_seq`, tổng $N = \sum w_i$, ghi `n_total -> N` vào `meta_prop` và `n -> N` vào `metrics_prop`, đồng thời tính `rel_weights_fp_seq` ($f_i = w_i / N$ nếu $N > 0$). *(Đến Phase 2, hàm này sẽ được gắn thêm hook tính Welford moments và phân vị).*

---

##### Phân nhóm 5E: Gỡ lỗi, Kiểm thử Đơn vị & Xuất Bản chụp Trạng thái (2 APIs)

21. **`\StatDebugDump{id=<id>, mode=<log|inline>}` (hỗ trợ shorthand `\StatDebugDump{<id>}` mặc định `mode=log`):**
    * **`expl3` API:** `\faststats_debug_dump:nn {<id>} {<mode_tl>}`
    * **Logic thực thi:**
      * Kiểm tra `<id>` tồn tại. Kiểm tra `mode` thuộc `{log, inline}` (nếu sai báo lỗi `invalid-option`).
      * Tạo chuỗi thông tin tổng hợp chứa:
        * `ID: <id> | Type: <type> | Count(k): \seq_count:c {g__faststats_<id>_values_fp_seq}`
        * `Labels: [\seq_use:cn {g__faststats_<id>_labels_seq} {, }]`
        * `Values: [\seq_use:cn {g__faststats_<id>_values_fp_seq} {, }]`
        * `Weights: [\seq_use:cn {g__faststats_<id>_weights_fp_seq} {, }]`
        * `Meta: round=<round>, quantile_method=<qm>, var_mode=<vm>, tolerance=<tol>, title=<title>, unit=<unit>`
      * Nếu `mode=log`, xuất ra terminal/log bằng `\iow_term:x { ===~FASTSTATS~DUMP~[#1]~=== ... }`.
      * Nếu `mode=inline`, xuất trực tiếp chuỗi văn bản đó ra luồng tài liệu (văn bản thuần túy không chèn định dạng phức tạp) để file test có thể bắt và kiểm tra.

22. **`\StatSerialize{id=<id>}` (hỗ trợ shorthand `\StatSerialize{<id>}`):**
    * **`expl3` API:** `\faststats_serialize:n {<id>}` và `\faststats_serialize:nN {<id>} \l_out_tl`.
    * **Logic thực thi:**
      * Kiểm tra `<id>` tồn tại.
      * Tạo chuỗi lệnh tái tạo trạng thái của `<id>` (dạng chuỗi token dùng `\tl_to_str:n` hoặc giữ nguyên macro tên lệnh) gồm lệnh khởi tạo tương ứng với `type` hiện tại kèm lệnh `\StatSetMeta{id=<id>, round=..., quantile_method=..., var_mode=..., tolerance=...}` chứa các khóa trong `meta_prop`.

---

### IV. BỘ KIỂM THỬ NGHIỆM THU PHASE 1 (`tests/test-suite-01-phase1.tex`)

AI phải tạo kèm một file LaTeX hoàn chỉnh, biên dịch được ngay bằng `pdflatex` hoặc `lualatex`, thực hiện **5 bài kiểm thử tự động** sau:

1. **Test 1 — Kiểm tra Cấp phát, Registry & Expandable Introspection:**
   * Khởi tạo 3 dataset mẫu `d1` (`raw`), `d2` (`grouped`), `tmp_1` (`rv`) bằng `\StatInitEmpty`.
   * Kiểm tra `\StatCountDatasets` trả về `3`, `\StatListDatasets` trả về `d1, d2, tmp_1`.
   * Kiểm tra `\StatIfExistTF{d1}{PASS}{FAIL}` và `\StatIfExistTF{id=d2}{PASS}{FAIL}` đều ra `PASS`.
   * Kiểm tra `\StatGetType{d2}` ra `grouped` và `\StatIfTypeTF{id=d2, types={raw,grouped}}{PASS}{FAIL}` ra `PASS`.
2. **Test 2 — Kiểm tra Kế thừa Cấu hình & Metadata (`\StatSetDefaultMeta`, `\StatSetMeta`, `\StatGetMeta`, `\StatCopyMeta`, `\StatRemoveMeta`):**
   * Gọi `\StatSetDefaultMeta{round=3, quantile_method=inclusive}`.
   * Tạo `d3` mới, kiểm tra `\edef\testRound{\StatGetMeta{id=d3, key=round}}` phải bằng `3`.
   * Gọi `\StatSetMeta{id=d1, round=2, unit={cm}, title={Chiều cao}}`.
   * Gọi `\StatCopyMeta{target_id=d2, src_id=d1, keys={unit, round}}` và kiểm tra `\StatGetMeta{id=d2, key=unit}` bằng `cm`.
   * Gọi `\StatRemoveMeta{id=d2, keys={round}}` và kiểm tra `round` của `d2` quay về giá trị mặc định toàn cục `3`.
3. **Test 3 — Kiểm tra Nhân bản, Đổi tên & Dọn dẹp (`\StatClone`, `\StatRename`, `\StatPurgePrefix`, `\StatDeleteMany`, `\StatResetAll`):**
   * Nhân bản `d1` sang `d1_copy` bằng `\StatClone{new_id=d1_copy, src_id=d1}`, đổi tên `d1_copy` thành `tmp_2` bằng `\StatRename{old_id=d1_copy, new_id=tmp_2}`.
   * Gọi `\StatPurgePrefix{prefix=tmp_}` $\rightarrow$ kiểm tra cả `tmp_1` và `tmp_2` đều biến mất khỏi Registry (`\StatIfExistTF{tmp_1}{FAIL}{PASS}`).
4. **Test 4 — Kiểm tra Không Rò rỉ Khoảng trắng (Zero Spurious Spaces Test):**
   * Đo chiều rộng của hộp `\sbox0{A\StatSetDefaultMeta{round=2}\StatInitEmpty{id=sp_test, type=raw}\StatSetMeta{id=sp_test, round=4, unit=kg}\StatClone{new_id=sp_copy, src_id=sp_test}\StatDelete{id=sp_copy}\StatDelete{id=sp_test}B}` và so sánh với `\sbox2{AB}`.
   * Nếu `\dim_compare:nNnTF { \wd0 } = { \wd2 }` đúng $\rightarrow$ in `SPURIOUS SPACES TEST: PASS`; nếu lệch dù chỉ `0.0001pt` $\rightarrow$ báo lỗi biên dịch ngay!
5. **Test 5 — Kiểm tra Chịu tải Bộ nhớ (Stress Test 200 Vòng lặp):**
   * Chạy `\int_step_inline:nn {200} { \StatInitEmpty{id=q_#1, type=grouped} \StatSetMeta{id=q_#1, round=2} \StatPurgePrefix{prefix=q_} }` và xác nhận sau 200 vòng lặp `\StatCountDatasets` giữ nguyên không tăng.

---

### V. DANH SÁCH KIỂM TRA (CHECKLIST) TRƯỚC KHI AI TRẢ KẾT QUẢ PHASE 1
AI thực thi Phase 1 phải tự rà soát đủ 6 tiêu chí sau trước khi xuất code:
- [ ] **Không có hàm stub rỗng:** Tất cả 22 lệnh của Nhóm 5 đều được viết đầy đủ logic thực thi, không được để comment `% TODO`.
- [ ] **Đủ cả 2 tầng API:** Mỗi lệnh đều có cả lệnh người dùng `\Stat...` (Key-Value) và hàm `expl3` `\faststats_...` (Positional) đúng y hệt chữ ký trong tài liệu đặc tả.
- [ ] **Tính khả mở rộng (Expandability):** Các lệnh `\StatGetMeta`, `\StatHasMetaTF`, `\StatIfExistTF`, `\StatGetType`, `\StatIfTypeTF`, `\StatListDatasets`, `\StatCountDatasets`, `\StatIsValidTF`, `\StatAssertCompatibleTF` đều dùng `\NewExpandableDocumentCommand` và hoạt động trơn tru khi đặt trong `\edef\x{...}`.
- [ ] **Hỗ trợ Shorthand `{<id>}`:** Các lệnh nhận 1 tham số `id` như `\StatDelete{d1}`, `\StatGetType{d1}`, `\StatIfExistTF{d1}{T}{F}`, `\StatRebuildCache{d1}`, `\StatDebugDump{d1}` đều chạy được cả khi viết `{d1}` lẫn `{id=d1}`.
- [ ] **Không rò rỉ khoảng trắng:** Đã vượt qua bài kiểm tra `\wd0 = \wd2`.
- [ ] **Đã đính kèm đầy đủ mã nguồn của cả file `.sty` và file `test-suite-01-phase1.tex`.**