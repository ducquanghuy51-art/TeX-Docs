# BẢN ĐẶC TẢ THỰC THI CHI TIẾT — PHASE 6 (SPRINT 6)

## Tầng Xuất Dữ liệu Trung gian (IR Export Layer), Bộ lặp Cấu trúc & Tích hợp Liên Module (Mục 2.3)

### I. MỤC TIÊU & PHẠM VI CỦA PHASE 6

Kế thừa toàn bộ 5 Phase trước (đã hoàn thiện 72 APIs của Module 1 và hơn 60 Expandable Getters của Module 2), **Phase 6** là mảnh ghép cuối cùng để hoàn tất 100% gói backend **`fastStats.sty`**. Phase 6 xây dựng **Tầng Xuất Dữ liệu Trung gian (Intermediate Representation — IR Export & Iterator Layer)** gồm **18 APIs** đóng vai trò cầu nối thuần dữ liệu sang mọi gói giao diện (`vnthpt.sty`, `cornellnote.sty`, `tabular`, `nicematrix`, `pgfplots`, `TikZ`, và `2D/3D Graph Engine`).

Phạm vi công việc của Phase 6 bao gồm:

1. **Nâng cấp `core/faststats-math.code.tex` *(Các hàm Helper Thuần Mở rộng cho Tầng IR)*:**
   * Hàm bọc ngoặc bảo vệ nhãn (`\__faststats_escape_ir_label:n {<label>}`) tự động bọc `{<label>}` khi nhãn chứa dấu `,` hoặc `/` để không làm vỡ cấu trúc `clist` hay bản ghi `a/b/c`.
   * Các hàm đệ quy đuôi thuần mở rộng (expandable tail-recursion) phục vụ việc nối chuỗi tọa độ `(x_i, y_i)`, tính tổng tích lũy góc quạt tròn $\alpha_i$, và tìm giá trị râu (whiskers) của biểu đồ hộp theo hàng rào Tukey.
2. **Tạo mới `module2/faststats-m2-irexport.code.tex`:**
   * **Phân nhóm 2.3A (4 Bộ lặp Cấu trúc — Structural Iterators):** `\StatMapRows`, `\StatMapCells`, `\StatMapMultiSeries`, `\StatMapBivariate`.
   * **Phân nhóm 2.3B (5 Bộ xuất Tọa độ & Đường cong — ★ EXPANDABLE):** `\StatExportCoords`, `\StatExportHistRects`, `\StatExportOgiveCoords`, `\StatExportFreqPolygon`, `\StatExportStepCDF`.
   * **Phân nhóm 2.3C (4 Bộ xuất Biểu đồ Chuyên biệt — ★ EXPANDABLE):** `\StatExportBoxSummary`, `\StatExportPieAngles`, `\StatExportScatterCoords`, `\StatExportRegressionSegment`.
   * **Phân nhóm 2.3D (3 Bộ xuất Bảng & Ma trận — ★ EXPANDABLE):** `\StatExportDelimited`, `\StatExportSymbolicSteps` *(đồng bộ và hoàn thiện từ Phase 3)*, `\StatExportContingencyMatrix`.
   * **Phân nhóm 2.3E (2 Cầu nối Tích hợp Đồ thị — ★ EXPANDABLE):** `\StatExportForPlotEngine`, `\StatExportTickSpecs`.
3. **Tạo mới `tests/test-suite-06-phase6.tex`:**
   * Bộ kiểm thử nghiệm thu toàn diện kiểm tra cả 18 lệnh IR, thử nghiệm dựng bảng `tabular` thực tế bằng `\StatMapRows`, kiểm tra khả năng mở rộng trong `\edef` của toàn bộ 14 lệnh `\StatExport...`, và kiểm tra không rò rỉ khoảng trắng.

---

### II. QUY TẮC SỐNG CÒN CHO AI KHI VIẾT CODE PHASE 6 (MANDATORY RULES)

1. **100% Presentation-Agnostic (Thuần Dữ liệu Trung gian):**
   * Tuyệt đối KHÔNG xuất các lệnh giao diện như `\begin{tabular}`, `\hline`, `\draw`, `\addplot`, `\node`, màu sắc hay định dạng font trong bất kỳ hàm nào của `fastStats.sty` (ngoại trừ `\frac` và `\cdot` khi người dùng chủ động yêu cầu `format=latex` trong `\StatExportSymbolicSteps`).
2. **Làm chủ Cơ chế Callback `#1..#8` trong các Bộ lặp `\StatMap...`:**
   * Trong `expl3`, khi người dùng truyền `<callback_code>` có chứa `#1, #2, ..., #8` (ví dụ: `\StatMapRows{id=diem_thi}{#2 & #3 & #4 \\}`), bạn **không được** dùng biến tạm cố định toàn cục nếu muốn an toàn khi lồng nhau, mà phải định nghĩa một hàm phụ trợ tạm thời ngay trước vòng lặp bằng `\cs_set:Npn \__faststats_map_row_cb:nnnnnnnn #1#2#3#4#5#6#7#8 {<callback_code>}`, sau đó ở mỗi bước lặp $i = 1 \dots k$ gọi `\__faststats_map_row_cb:eeeeeeee` với 8 giá trị đã trích xuất!
   * Đặc biệt lưu ý: Khi gọi `\StatMapRows` bên trong môi trường `tabular` của LaTeX, mỗi ô trong `tabular` là một group riêng (`{...}`). Nếu bạn dùng `\cs_set:Npn` hoặc biến cục bộ `\l_...` để đếm vòng lặp bên trong `tabular`, giá trị biến sẽ bị mất ngay khi qua dấu `&` sang cột tiếp theo!
   * **Giải pháp bắt buộc cho mọi `\StatMap...`:** Phải **tích lũy toàn bộ kết quả của tất cả các dòng vào một biến token list duy nhất** (`\l__faststats_map_out_tl`) TRƯỚC khi kết thúc hàm, rồi mới phát (emit) `\tl_use:N \l__faststats_map_out_tl` ra luồng biên dịch ở dòng cuối cùng! Nhờ vậy, khi `\tl_use:N` bung ra trong `tabular`, toàn bộ các dấu `&` và `\\` được nạp liền mạch mà không làm hỏng group của `tabular`.
3. **Strict Expandability cho toàn bộ 14 lệnh `\StatExport...`:**
   * Mọi lệnh `\StatExport...` ở tầng Document đều phải khai báo bằng `\NewExpandableDocumentCommand` và tầng `expl3` bằng `\cs_new:Npn` (cùng bản gán biến `\cs_new_protected:Npn ...:N`).
   * Để nối danh sách các phần tử từ $i = 1$ đến $k$ một cách thuần mở rộng (expandable), sử dụng `\int_step_function:nnnN {1} {1} {k} \__faststats_..._step:n` kết hợp truyền tham số qua hàm trung gian (không dùng `\tl_put_right:Nn`!).

---

### III. ĐẶC TẢ CHI TIẾT TỪNG FILE TRONG PHASE 6

---

#### FILE 1: Nâng cấp `core/faststats-math.code.tex` (Hàm Helper Mở rộng cho IR)

##### Bước 1.1: Hàm Bọc Ngoặc Nhãn An toàn (`\__faststats_escape_ir_label:n`)
Khi xuất nhãn phân loại vào cấu trúc `start/end/span/percent/label` hoặc `{pos/label}`, nếu nhãn chứa dấu `/` hoặc dấu `,` (ví dụ: `Khá/Giỏi`, `Tốt, Xuất sắc`), bộ parser ở tầng frontend sẽ cắt nhầm.
* **Chữ ký hàm:** `\cs_new:Npn \__faststats_escape_ir_label:n #1` (★ EXPANDABLE)
* **Logic thực thi:**
  * Dùng `\tl_if_in:nnTF {#1} {/}` và `\tl_if_in:nnTF {#1} {,}`:
    * Nếu `#1` có chứa `/` HOẶC `,`: trả về `{{#1}}` (bọc thêm cặp ngoặc nhọn bảo vệ).
    * Ngược lại: trả về `{#1}`.

##### Bước 1.2: Hàm Lấy Giá trị $Y$ tại Chỉ số $i$ theo `<y_metric>` (`\__faststats_get_y_metric_at:nnnn`)
Nhiều lệnh IR (`\StatExportCoords`, `\StatExportHistRects`, `\StatExportFreqPolygon`) đều cần lấy giá trị trục tung tại chỉ số $i \in [1, k]$ theo khóa `y=<y_metric>`.
* **Chữ ký hàm:** `\cs_new:Npn \__faststats_get_y_metric_at:nnnn #1#2#3#4` (★ EXPANDABLE)
  * `#1`: `<id>`, `#2`: chỉ số $i$, `#3`: `<y_metric>`, `#4`: `<round>`.
* **Logic thực thi (dùng `\str_case:nnF {#3}`):**
  * `freq`: gọi `\faststats_get_freq_at:nnn {#1} {#2} {#4}` ($n_i$).
  * `rel`: gọi `\faststats_get_rel_freq_at:nnn {#1} {#2} {#4}` ($f_i$).
  * `percent`: gọi `\faststats_get_percent_at:nnn {#1} {#2} {#4}` ($100 f_i$).
  * `cum`: gọi `\faststats_get_cum_freq_at:nnn {#1} {#2} {#4}` ($cf_i$).
  * `cum_rel`: tính `\__faststats_format_fp:nnn {#1} {#4} { (\seq_item:cn {g__faststats_#1_cum_weights_fp_seq} {#2}) / (\prop_item:cn {g__faststats_#1_meta_prop} {n_total}) }` ($cf_i / N$).
  * `cum_percent`: tính `\__faststats_format_fp:nnn {#1} {#4} { 100 * (\seq_item:cn {g__faststats_#1_cum_weights_fp_seq} {#2}) / (\prop_item:cn {g__faststats_#1_meta_prop} {n_total}) }` ($100 cf_i / N$).
  * `density`: gọi `\faststats_get_density_at:nnn {#1} {#2} {#4}` ($n_i / h_i$).

---

#### FILE 2: `module2/faststats-m2-irexport.code.tex` (18 APIs Tầng Xuất Dữ liệu Trung gian)

Cập nhật `fastStats.sty` để nạp `\file_input:n { module2/faststats-m2-irexport.code.tex }` ở dòng cuối cùng.

---

##### Phân nhóm 2.3A: Bộ lặp Duyệt Cấu trúc (4 Structural Iterators — Protected & Tabular-Safe)

1. **`\StatMapRows{id=<id>, round=<int>}{<callback_code>}`** (hỗ trợ shorthand `\StatMapRows{<id>}{<callback_code>}`):
   * **`expl3` Signature:** `\faststats_map_rows:nnn {<id>} {<round>} {<callback_code>}`
   * **Kiểu hỗ trợ:** `raw`, `freq`, `grouped`, `rv`, `categorical`, `series` (nếu gọi trên `multiseries`, `bivariate`, `contingency` thì bắn lỗi `faststats/incompatible-type`).
   * **Logic thực thi an toàn cho `tabular`:**
     1. Kiểm tra `<id>` tồn tại và thuộc kiểu hỗ trợ.
     2. Định nghĩa hàm nhận 8 tham số:
        `\cs_set:Npn \__faststats_map_rows_cb:nnnnnnnn ##1##2##3##4##5##6##7##8 {#3}`
     3. Làm rỗng `\tl_clear:N \l__faststats_map_out_tl`.
     4. Lấy số phần tử $k = \faststats_get_group_count:n {#1}$ và kiểm tra xem `type` có phải là `grouped` không.
     5. Chạy `\int_step_inline:nn {k}` (với chỉ số bước lặp `##1`):
        * Chuẩn bị 8 giá trị đã định dạng theo `<round>` (`#2`):
          * Tham số 1: `##1` (chỉ số $i$)
          * Tham số 2: `\faststats_get_label_at:nn {#1} {##1}` (`label`)
          * Tham số 3: `\faststats_get_val_at:nnn {#1} {##1} {#2}` ($x_i$ hoặc $c_i$)
          * Tham số 4: `\faststats_get_freq_at:nnn {#1} {##1} {#2}` ($n_i, p_i, y_i$)
          * Tham số 5: `\faststats_get_rel_freq_at:nnn {#1} {##1} {#2}` ($f_i$)
          * Tham số 6: `\faststats_get_cum_freq_at:nnn {#1} {##1} {#2}` ($cf_i$)
          * Tham số 7: nếu là `grouped` thì lấy `\faststats_get_lower_at:nnn {#1} {##1} {#2}`, ngược lại để rỗng `{}`.
          * Tham số 8: nếu là `grouped` thì lấy `\faststats_get_upper_at:nnn {#1} {##1} {#2}`, ngược lại để rỗng `{}`.
        * Mở rộng 8 giá trị trên và nối kết quả của `\__faststats_map_rows_cb:nnnnnnnn` vào `\l__faststats_map_out_tl` (dùng `\tl_put_right:Nx` hoặc `\exp_args:NNx \tl_put_right:Nn` sao cho chỉ mở rộng 8 giá trị dữ liệu mà không làm vỡ các lệnh LaTeX không mở rộng được bên trong `<callback_code>`!).
          * *Mẹo kỹ thuật chuẩn `expl3`:* Dùng helper `\cs_generate_variant:Nn \__faststats_append_row_call:Nnnnnnnnn { Neeeeeeee }` trong đó `\cs_new_protected:Npn \__faststats_append_row_call:Nnnnnnnnn #1#2#3#4#5#6#7#8#9 { \tl_put_right:Nn #1 { \__faststats_map_rows_cb:nnnnnnnn {#2}{#3}{#4}{#5}{#6}{#7}{#8}{#9} } }`. Khi đó `\tl_use:N \l__faststats_map_out_tl` sẽ thực thi `<callback_code>` hoàn toàn bên ngoài vòng lặp!
     6. Cuối hàm, gọi `\tl_use:N \l__faststats_map_out_tl`.

2. **`\StatMapCells{id=<contingency_id>, round=<int>}{<callback_code>}`**:
   * **`expl3` Signature:** `\faststats_map_cells:nnn {<id>} {<round>} {<callback_code>}`
   * **Kiểu hỗ trợ:** `contingency`.
   * **Logic thực thi:**
     * Định nghĩa `\cs_set:Npn \__faststats_map_cells_cb:nnnnnnn ##1##2##3##4##5##6##7 {#3}`.
     * Đọc $R = \prop_item:cn {g__faststats_#1_meta_prop} {rows}$, $C = \prop_item:cn {g__faststats_#1_meta_prop} {cols}$, $N = \prop_item:cn {g__faststats_#1_meta_prop} {n_total}$.
     * Chạy 2 vòng lặp `\int_step_inline:nn {R}` (hàng `##1`) và `\int_step_inline:nn {C}` (cột `##2`):
       * Truyền 7 tham số vào `\l__faststats_map_out_tl`:
         * `#1`: chỉ số hàng $i$
         * `#2`: chỉ số cột $j$
         * `#3`: nhãn hàng $r_i$ (`\seq_item:cn {g__faststats_<id>_row_labels_seq} {i}`)
         * `#4`: nhãn cột $c_j$ (`\seq_item:cn {g__faststats_<id>_col_labels_seq} {j}`)
         * `#5`: tần số quan sát $n_{ij}$ (`\faststats_get_cell_at:nnnn {<id>} {i} {j} {<round>}`)
         * `#6`: tần số kỳ vọng $E_{ij}$ (`\faststats_get_expected_cell_at:nnnn {<id>} {i} {j} {<round>}`)
         * `#7`: tỷ lệ toàn bảng $\frac{n_{ij}}{N}$ đã làm tròn theo `<round>`.
     * Cuối hàm, xuất `\tl_use:N \l__faststats_map_out_tl`.

3. **`\StatMapMultiSeries{id=<multiseries_id>, round=<int>}{<callback_code>}`**:
   * **`expl3` Signature:** `\faststats_map_multiseries:nnn {<id>} {<round>} {<callback_code>}`
   * **Kiểu hỗ trợ:** `multiseries`.
   * **Logic thực thi:**
     * Định nghĩa `\cs_set:Npn \__faststats_map_ms_cb:nnnn ##1##2##3##4 {#3}`.
     * Lấy danh sách tên chuỗi từ `meta_prop[series_names]`. Duyệt qua từng chuỗi thứ $m = 1 \dots M$ có tên `<s_name>`:
       * Lấy `clist` giá trị của `<s_name>` từ `g__faststats_#1_series_prop`.
       * Tạo danh sách `clist` đã làm tròn theo `<round>` (tham số `#3`) và chuỗi tọa độ `(1, y_1) (2, y_2) ... (k, y_k)` (tham số `#4`).
       * Đưa `#1` ($m$), `#2` (`<s_name>`), `#3` (`clist`), `#4` (`coords`) vào `\l__faststats_map_out_tl`.
     * Cuối hàm, xuất `\tl_use:N \l__faststats_map_out_tl`.

4. **`\StatMapBivariate{id=<bivariate_id>, round=<int>}{<callback_code>}`**:
   * **`expl3` Signature:** `\faststats_map_bivariate:nnn {<id>} {<round>} {<callback_code>}`
   * **Kiểu hỗ trợ:** `bivariate`.
   * **Logic thực thi:**
     * Định nghĩa `\cs_set:Npn \__faststats_map_biv_cb:nnnnnn ##1##2##3##4##5##6 {#3}`.
     * Lấy hệ số hồi quy raw $a = \text{reg\_slope}$ và $b = \text{reg\_intercept}$ từ `metrics_prop`.
     * Duyệt $i = 1 \dots k$:
       * Lấy $x_i = \text{values}[i]$, $y_i = \text{y\_values}[i]$, $w_i = \text{weights}[i]$.
       * Tính giá trị dự đoán $\hat{y}_i = \fp_eval:n { a * x_i + b }$ và phần dư $e_i = \fp_eval:n { y_i - \hat{y}_i }$.
       * Định dạng $x_i, y_i, w_i, \hat{y}_i, e_i$ qua `\__faststats_format_fp:nnn` và truyền 6 tham số (`i`, `x_i`, `y_i`, `w_i`, `y_hat_i`, `e_i`) vào `\l__faststats_map_out_tl`.
     * Cuối hàm, xuất `\tl_use:N \l__faststats_map_out_tl`.

---

##### Phân nhóm 2.3B: Xuất Tọa độ & Đường cong Biểu đồ (5 Expandable Exports)

5. **`\StatExportCoords{id=<id>, y=<y_metric>, x=<x_mode>, round=<int>}` (★ EXPANDABLE)**:
   * **`expl3` Signature:** `\faststats_export_coords:nnnn {<id>} {<y_metric>} {<x_mode>} {<round>}` (★ EXPANDABLE) và `:nnnnN`.
   * **Tham số mặc định:** Nếu `y` rỗng $\rightarrow$ `freq`; nếu `x` rỗng $\rightarrow$ `value`.
   * **Logic thực thi:**
     * Với mỗi $i = 1 \dots k$:
       * Xác định hoành độ $X_i$ theo `<x_mode>`:
         * `value`: lấy `\faststats_get_val_at:nnn {#1} {i} {#4}` ($x_i$ hoặc $c_i$).
         * `index`: lấy `i`.
         * `lower`: lấy `\faststats_get_lower_at:nnn {#1} {i} {#4}` ($a_i$).
         * `upper`: lấy `\faststats_get_upper_at:nnn {#1} {i} {#4}` ($a_{i+1}$).
       * Xác định tung độ $Y_i$ bằng `\__faststats_get_y_metric_at:nnnn {#1} {i} {#2} {#4}`.
       * Xuất cặp `(X_i, Y_i)`; giữa hai cặp liên tiếp cách nhau đúng 1 khoảng trắng (`~`).
   * **Đầu ra mẫu:** `(4.5, 3) (5.5, 8) (6.5, 15) (7.5, 12) (8.5, 7) (9.5, 5)`

6. **`\StatExportHistRects{id=<grouped_id>, y=<y_metric>, round=<int>}` (★ EXPANDABLE)**:
   * **`expl3` Signature:** `\faststats_export_hist_rects:nnn {<id>} {<y_metric>} {<round>}` (★ EXPANDABLE) và `:nnnN`.
   * **Tham số mặc định:** Nếu `y` rỗng $\rightarrow$ `freq` (hỗ trợ `freq`, `rel`, `percent`, `density`).
   * **Logic thực thi:**
     * Duyệt $i = 1 \dots k$ trên dataset `grouped`:
     * Lấy $a_i = \faststats_get_lower_at:nnn {#1} {i} {#3}$, $b_i = \faststats_get_upper_at:nnn {#1} {i} {#3}$, và chiều cao cột $h_i = \__faststats_get_y_metric_at:nnnn {#1} {i} {#2} {#3}$.
     * Nối thành danh sách `clist` phân cách bởi `, `: `a_1/b_1/h_1, a_2/b_2/h_2, ..., a_k/b_k/h_k`.
   * **Đầu ra mẫu:** `0/10/0.5, 10/30/1.2, 30/60/0.4`

7. **`\StatExportOgiveCoords{id=<grouped_id>, y=<freq|rel|percent>, round=<int>}` (★ EXPANDABLE)**:
   * **`expl3` Signature:** `\faststats_export_ogive_coords:nnn {<id>} {<y_metric>} {<round>}` (★ EXPANDABLE) và `:nnnN`.
   * **Tham số mặc định:** Nếu `y` rỗng $\rightarrow$ `freq`.
   * **Logic thực thi:**
     * Ánh xạ `<y_metric>`: nếu `freq` dùng `cum`; nếu `rel` dùng `cum_rel`; nếu `percent` dùng `cum_percent`.
     * Điểm neo đầu tiên luôn là `(\faststats_get_lower_at:nnn {#1} {1} {#3}, 0)`.
     * Tiếp theo duyệt $i = 1 \dots k$: nối thêm `~(\faststats_get_upper_at:nnn {#1} {i} {#3}, <cum_y_i>)`.
   * **Đầu ra mẫu:** `(150, 0) (155, 4) (160, 14) (165, 30) (170, 40)`

8. **`\StatExportFreqPolygon{id=<grouped_id>, y=<y_metric>, round=<int>}` (★ EXPANDABLE)**:
   * **`expl3` Signature:** `\faststats_export_freq_polygon:nnn {<id>} {<y_metric>} {<round>}` (★ EXPANDABLE) và `:nnnN`.
   * **Logic thực thi:**
     * Tính hoành độ điểm neo trái: $x_0 = \__faststats_format_fp:nnn {#1} {#3} { (\seq_item:cn {g__faststats_#1_values_fp_seq} {1}) - (\seq_item:cn {g__faststats_#1_upper_fp_seq} {1} - \seq_item:cn {g__faststats_#1_lower_fp_seq} {1}) / 2 }$.
     * Tính hoành độ điểm neo phải: $x_{k+1} = \__faststats_format_fp:nnn {#1} {#3} { (\seq_item:cn {g__faststats_#1_values_fp_seq} {k}) + (\seq_item:cn {g__faststats_#1_upper_fp_seq} {k} - \seq_item:cn {g__faststats_#1_lower_fp_seq} {k}) / 2 }$.
     * Xuất chuỗi: `(x_0, 0)~\faststats_export_coords:nnnn {#1} {#2} {value} {#3}~(x_{k+1}, 0)`.
   * **Đầu ra mẫu:** `(3.5, 0) (4.5, 3) (5.5, 8) (6.5, 15) (7.5, 12) (8.5, 7) (9.5, 5) (10.5, 0)`

9. **`\StatExportStepCDF{id=<rv_or_freq_id>, round=<int>}` (★ EXPANDABLE)**:
   * **`expl3` Signature:** `\faststats_export_step_cdf:nn {<id>} {<round>}` (★ EXPANDABLE) và `:nnN`.
   * **Logic thực thi:**
     * Xuất đoạn đầu tiên: `-inf/\faststats_get_val_at:nnn {#1} {1} {#2}/0`.
     * Với $i = 1 \dots k - 1$: nối thêm `, \faststats_get_val_at:nnn {#1} {i} {#2}/\faststats_get_val_at:nnn {#1} {i+1} {#2}/\faststats_get_y_metric_at:nnnn {#1} {i} {cum_rel} {#2}`.
     * Nối đoạn cuối cùng: `, \faststats_get_val_at:nnn {#1} {k} {#2}/+inf/1`.
   * **Đầu ra mẫu:** `-inf/1/0, 1/2/0.2, 2/3/0.55, 3/4/0.85, 4/+inf/1`

---

##### Phân nhóm 2.3C: Xuất Dữ liệu Biểu đồ Chuyên biệt (4 Expandable Exports)

10. **`\StatExportBoxSummary{id=<id>, mode=<tukey|minmax>, round=<int>}` (★ EXPANDABLE)**:
    * **`expl3` Signature:** `\faststats_export_box_summary:nnn {<id>} {<whisker_mode>} {<round>}` (★ EXPANDABLE) và `:nnnN`.
    * **Logic thực thi:**
      * Nếu `type = grouped` hoặc `<whisker_mode>` là `minmax`:
        * Râu dưới là `\StatMin` (`min`) và râu trên là `\StatMax` (`max`).
      * Nếu `type` là `raw` hoặc `freq` và `<whisker_mode>` là `tukey` (mặc định):
        * Lấy hàng rào dưới $L = \text{lower\_fence}$ và hàng rào trên $U = \text{upper\_fence}$ từ `metrics_prop`.
        * Duyệt expandable trên `values_fp_seq`: tìm giá trị $x_i$ nhỏ nhất thỏa mãn $x_i \ge L - 10^{-12}$ làm `min_whisker`, và tìm giá trị $x_i$ lớn nhất thỏa mãn $x_i \le U + 10^{-12}$ làm `max_whisker`.
      * Trả về chuỗi 5 số phân cách bởi `, `: `<min_whisker>, <Q1>, <Q2>, <Q3>, <max_whisker>` (đã làm tròn theo `<round>`).
    * **Đầu ra mẫu:** `6, 6.5, 8, 8.5, 10`

11. **`\StatExportPieAngles{id=<id>, start=<angle_fp>, round=<int>}` (★ EXPANDABLE)**:
    * **`expl3` Signature:** `\faststats_export_pie_angles:nnn {<id>} {<start_angle_fp>} {<round>}` (★ EXPANDABLE) và `:nnnN`.
    * **Tham số mặc định:** Nếu `start` rỗng $\rightarrow$ `90` (hoặc `0` nếu người dùng truyền `start=0`).
    * **Logic thực thi:**
      * Với mỗi phần tử $i = 1 \dots k$:
        * Tính góc bắt đầu dựa trên tần số tích lũy trước đó ($cf_0 = 0$):
          $\theta_{\text{start}, i} = \__faststats_format_fp:nnn {#1} {#3} { (#2) + 360 * (cf_{i-1} / N) }$.
        * Tính góc kết thúc:
          $\theta_{\text{end}, i} = \__faststats_format_fp:nnn {#1} {#3} { (#2) + 360 * (cf_i / N) }$.
        * Tính góc ở tâm (span):
          $\alpha_i = \__faststats_format_fp:nnn {#1} {#3} { 360 * f_i }$.
        * Tính phần trăm: $p_i = \faststats_get_percent_at:nnn {#1} {i} {#3}$.
        * Nhãn đã bọc bảo vệ: $L_i = \__faststats_escape_ir_label:n { \faststats_get_label_at:nn {#1} {i} }$.
        * Xuất bản ghi: `\theta_{\text{start}, i}/\theta_{\text{end}, i}/\alpha_i/p_i/L_i` (các bản ghi cách nhau bởi `, `).
    * **Đầu ra mẫu:** `90/198/108/30/Tốt, 198/360/162/45/Khá, 360/432/72/20/Đạt, 432/450/18/5/Chưa đạt`

12. **`\StatExportScatterCoords{id=<bivariate_id>, round=<int>}` (★ EXPANDABLE)**:
    * **`expl3` Signature:** `\faststats_export_scatter_coords:nn {<id>} {<round>}` (★ EXPANDABLE) và `:nnN`.
    * **Logic thực thi:**
      * Duyệt $i = 1 \dots k$ trên dataset `bivariate`: lấy $x_i$ từ `values_fp_seq[i]` và $y_i$ từ `y_values_fp_seq[i]` (định dạng qua `\__faststats_format_fp:nnn {#1} {#2}`), xuất `(x_1, y_1) (x_2, y_2) ... (x_k, y_k)`.

13. **`\StatExportRegressionSegment{id=<bivariate_id>, xmin=<fp>, xmax=<fp>, round=<int>}` (★ EXPANDABLE)**:
    * **`expl3` Signature:** `\faststats_export_regression_segment:nnnn {<id>} {<xmin_fp>} {<xmax_fp>} {<round>}` (★ EXPANDABLE) và `:nnnnN`.
    * **Logic thực thi:**
      * Nếu `<xmin_fp>` rỗng, tìm $\min_i x_i$ trên `values_fp_seq`; nếu `<xmax_fp>` rỗng, tìm $\max_i x_i$ trên `values_fp_seq`.
      * Tính tung độ đầu mút trái $\hat{y}_{\text{start}} = \faststats_get_predict_y:nnn {#1} {<x_start>} {#4}$ và tung độ đầu mút phải $\hat{y}_{\text{end}} = \faststats_get_predict_y:nnn {#1} {<x_end>} {#4}$.
      * Định dạng $x_{\text{start}}, x_{\text{end}}$ theo `<round>` và xuất: `(x_start, y_hat_start) (x_end, y_hat_end)`.
    * **Đầu ra mẫu:** `(1, 2.8) (5, 5.2)`

---

##### Phân nhóm 2.3D: Xuất Cấu trúc Bảng & Ma trận (3 Expandable Exports)

14. **`\StatExportDelimited{id=<id>, col_sep={<col_sep>}, row_sep={<row_sep>}, fields={<fields_clist>}, round=<int>}` (★ EXPANDABLE)**:
    * **`expl3` Signature:** `\faststats_export_delimited:nnnnn {<id>} {<col_sep>} {<row_sep>} {<fields_clist>} {<round>}` (★ EXPANDABLE) và `:nnnnnN`.
    * **Tham số mặc định:** Nếu `col_sep` rỗng $\rightarrow$ `, `; nếu `row_sep` rỗng $\rightarrow$ `; `; nếu `fields` rỗng $\rightarrow$ `label, value, weight`.
    * **Logic thực thi:**
      * Duyệt từng dòng $i = 1 \dots k$ (giữa hai dòng chèn `<row_sep>`).
      * Trong mỗi dòng $i$, duyệt từng tên trường `<f>` trong `<fields_clist>` (giữa hai trường chèn `<col_sep>`):
        * `index` $\rightarrow i$
        * `label` $\rightarrow \faststats_get_label_at:nn {#1} {i}$
        * `value` $\rightarrow \faststats_get_val_at:nnn {#1} {i} {#5}$
        * `weight` $\rightarrow \faststats_get_freq_at:nnn {#1} {i} {#5}$
        * `rel_freq` $\rightarrow \faststats_get_rel_freq_at:nnn {#1} {i} {#5}$
        * `percent` $\rightarrow \faststats_get_percent_at:nnn {#1} {i} {#5}$
        * `cum_freq` $\rightarrow \faststats_get_cum_freq_at:nnn {#1} {i} {#5}$
        * `lower` $\rightarrow \faststats_get_lower_at:nnn {#1} {i} {#5}$
        * `upper` $\rightarrow \faststats_get_upper_at:nnn {#1} {i} {#5}$
        * `density` $\rightarrow \faststats_get_density_at:nnn {#1} {i} {#5}$

15. **`\StatExportSymbolicSteps{id=<id>, key=<metric_key>, format=<raw|latex>, round=<int>}` (★ EXPANDABLE)**:
    * *(Đã cài đặt ở Phase 3 — trong Phase 6 kiểm tra lại đảm bảo hỗ trợ đầy đủ 8 khóa `mean`, `var_pop`, `var_sample`, `median`, `q1`, `q2`, `q3`, `mode` ở cả hai định dạng `raw` và `latex`).*

16. **`\StatExportContingencyMatrix{id=<contingency_id>, include_margins=<bool>, round=<int>}` (★ EXPANDABLE)**:
    * **`expl3` Signature:** `\faststats_export_contingency_matrix:nnn {<id>} {<margins_bool>} {<round>}` (★ EXPANDABLE) và `:nnnN`.
    * **Logic thực thi:**
      * Đọc $R$ và $C$ từ `meta_prop`.
      * Với mỗi hàng $i = 1 \dots R$: xuất $n_{i, 1}, n_{i, 2}, \dots, n_{i, C}$ (đã làm tròn); nếu `<margins_bool>` là `true`, nối thêm `, \faststats_get_row_total:nnn {#1} {i} {#3}` ở cuối hàng $i$. Giữa các hàng phân cách bởi `; `.
      * Nếu `<margins_bool>` là `true`: sau hàng $R$, nối thêm một hàng tổng cột `; C_1, C_2, ..., C_C, N`.
    * **Đầu ra mẫu (`include_margins=true`):** `18, 2, 20; 12, 8, 20; 30, 10, 40`

---

##### Phân nhóm 2.3E: Cầu nối Tích hợp Liên Module (2 Cross-Backend Interoperability Hooks — ★ EXPANDABLE)

17. **`\StatExportTickSpecs{id=<id>, mode=<tick_mode>, round=<int>}` (★ EXPANDABLE)**:
    * **`expl3` Signature:** `\faststats_export_tick_specs:nnn {<id>} {<tick_mode>} {<round>}` (★ EXPANDABLE) và `:nnnN`.
    * **Logic thực thi:**
      * Nếu `<tick_mode>` rỗng, tự động chọn theo `type`:
        * `grouped` $\rightarrow$ `bounds`
        * `categorical`, `series`, `multiseries` $\rightarrow$ `categories`
        * `raw`, `freq`, `rv` $\rightarrow$ `values`
      * Xuất danh sách `clist` dạng `pos_1/label_1, pos_2/label_2, ...` (nhãn bọc qua `\__faststats_escape_ir_label:n`):
        * `bounds`: xuất $k+1$ mốc ranh giới `a_1/a_1, a_2/a_2, ..., a_{k+1}/a_{k+1}`.
        * `centers` hoặc `values`: xuất $k$ vị trí `x_1/x_1, x_2/x_2, ..., x_k/x_k` (với `grouped` là trung điểm $c_i/c_i$).
        * `categories`: xuất $k$ vị trí `1/label_1, 2/label_2, ..., k/label_k`.

18. **`\StatExportForPlotEngine{id=<id>, kind=<plot_kind>, round=<int>}` (★ EXPANDABLE)**:
    * **`expl3` Signature:** `\faststats_export_for_plot_engine:nnn {<id>} {<plot_kind>} {<round>}` (★ EXPANDABLE) và `:nnnN`.
    * **Mục đích:** Đóng gói một chuỗi `key=value` duy nhất chứa đầy đủ biên tọa độ và dữ liệu hình học để truyền thẳng sang **2D/3D Graph Engine**.
    * **Logic thực thi theo `<plot_kind>`:**
      * `histogram` (yêu cầu `grouped`):
        `xmin=\StatMin{...}, xmax=\StatMax{...}, ymin=0, ymax=\StatMaxFreq{...}, data={\StatExportHistRects{id=#1, y=freq, round=#3}}, ticks={\StatExportTickSpecs{id=#1, mode=bounds, round=#3}}`
      * `ogive` (yêu cầu `grouped`):
        `xmin=\StatMin{...}, xmax=\StatMax{...}, ymin=0, ymax=\StatN{...}, data={\StatExportOgiveCoords{id=#1, y=freq, round=#3}}, ticks={\StatExportTickSpecs{id=#1, mode=bounds, round=#3}}`
      * `polygon` (yêu cầu `grouped`):
        `xmin=\StatMin{...}, xmax=\StatMax{...}, ymin=0, ymax=\StatMaxFreq{...}, data={\StatExportFreqPolygon{id=#1, y=freq, round=#3}}, ticks={\StatExportTickSpecs{id=#1, mode=centers, round=#3}}`
      * `bar` hoặc `line`:
        `xmin=1, xmax=\StatGroupCount{...}, ymin=0, ymax=\StatMaxFreq{...}, data={\StatExportCoords{id=#1, y=freq, x=index, round=#3}}, ticks={\StatExportTickSpecs{id=#1, mode=categories, round=#3}}`
      * `pie`:
        `data={\StatExportPieAngles{id=#1, start=90, round=#3}}`
      * `boxplot`:
        `xmin=\StatMin{...}, xmax=\StatMax{...}, data={\StatExportBoxSummary{id=#1, mode=tukey, round=#3}}, outliers={\StatOutliers{id=#1, round=#3}}`
      * `scatter` (yêu cầu `bivariate`):
        `data={\StatExportScatterCoords{id=#1, round=#3}}, regression={\StatExportRegressionSegment{id=#1, round=#3}}`
      * `step_cdf`:
        `xmin=\StatMin{...}, xmax=\StatMax{...}, ymin=0, ymax=1, data={\StatExportStepCDF{id=#1, round=#3}}`

---

### IV. BỘ KIỂM THỬ NGHIỆM THU TOÀN DIỆN PHASE 6 (`tests/test-suite-06-phase6.tex`)

AI phải tạo kèm file `tests/test-suite-06-phase6.tex` thực hiện **6 kịch bản kiểm thử tự động** sau:

1. **Test 1 — Dựng Bảng `tabular` Thực tế bằng `\StatMapRows` và `\StatMapBivariate`:**
   * Nạp dataset `diem_thi` (`[4;5)/3, [5;6)/8, [6;7)/15, [7;8)/12, [8;9)/7, [9;10]/5`).
   * Dựng trực tiếp một bảng `\begin{tabular}{|c|c|c|c|c|}` sử dụng `\StatMapRows{id=diem_thi, round=2}{#1 & #2 & #3 & #4 & #6 \\ \hline}` để chứng minh `\StatMapRows` hoạt động hoàn hảo bên trong `tabular` mà không gặp lỗi mất biến qua dấu `&`.
2. **Test 2 — Kiểm tra Chuỗi Tọa độ & Đường cong (`Coords`, `HistRects`, `OgiveCoords`, `FreqPolygon`, `StepCDF`):**
   * Dùng `\edef` bắt kết quả của cả 5 lệnh và so khớp chính xác từng ký tự bằng `\AssertStatStrEqual`:
     * `\StatExportOgiveCoords{id=diem_thi, y=freq}` khớp đúng `(4, 0) (5, 3) (6, 11) (7, 26) (8, 38) (9, 45) (10, 50)`.
     * `\StatExportHistRects{id=diem_thi, y=freq}` khớp đúng `4/5/3, 5/6/8, 6/7/15, 7/8/12, 8/9/7, 9/10/5`.
3. **Test 3 — Kiểm tra Biểu đồ Hộp (`BoxSummary`) & Góc Quạt tròn (`PieAngles`):**
   * Trên mẫu `toan10` (`2, 6, 7, 7, 8, 8, 8, 9, 10` có điểm ngoại lệ là `2`), kiểm tra `\StatExportBoxSummary{id=toan10, mode=tukey}` trả về đúng `6, 6.5, 8, 8.5, 10` (râu dưới dừng ở `6` chứ không kéo xuống điểm ngoại lệ `2`!).
   * Kiểm tra `\StatExportBoxSummary{id=toan10, mode=minmax}` trả về `2, 6.5, 8, 8.5, 10`.
   * Kiểm tra `\StatExportPieAngles{id=hoc_luc, start=0}` cộng dồn góc kết thúc của phần tử cuối bằng đúng `360`.
4. **Test 4 — Kiểm tra Tán xạ, Đoạn thẳng Hồi quy & Ma trận Bảng chéo:**
   * Kiểm tra `\StatExportRegressionSegment{id=reg, round=2}` trả về `(1, 2.8) (5, 5.2)`.
   * Kiểm tra `\StatExportContingencyMatrix{id=ct, include_margins=true}` trả về `18, 2, 20; 12, 8, 20; 30, 10, 40`.
5. **Test 5 — Kiểm tra Cầu nối `\StatExportForPlotEngine` & `\StatExportTickSpecs`:**
   * Mở rộng `\edef\plotBundle{\StatExportForPlotEngine{id=diem_thi, kind=histogram, round=2}}` và xác nhận chuỗi kết quả chứa đầy đủ `xmin=4, xmax=10, ymin=0, ymax=15, data={...}, ticks={...}`.
6. **Test 6 — Kiểm tra Không Rò rỉ Khoảng trắng (Zero Spurious Spaces Test):**
   * Kiểm tra toàn bộ các lệnh trong Phase 6 không sinh khoảng trắng thừa.

---

### V. DANH SÁCH KIỂM TRA (CHECKLIST) TRƯỚC KHI AI TRẢ KẾT QUẢ PHASE 6

- [ ] **Đầy đủ 18 APIs của Mục 2.3:** 4 Bộ lặp `\StatMap...` và 14 Bộ xuất `\StatExport...` hoạt động đúng với giao diện `key=value` (kèm shorthand `{<id>}`) ở tầng Document và chữ ký positional ở tầng `expl3`.
- [ ] **Tabular-Safe Iterators:** Cả 4 lệnh `\StatMapRows`, `\StatMapCells`, `\StatMapMultiSeries`, `\StatMapBivariate` đều tích lũy chuỗi đầu ra vào biến trước khi phát ra ngoài, chạy mượt mà bên trong môi trường `tabular` / `nicematrix`.
- [ ] **100% Expandable Exporters:** Toàn bộ 14 lệnh `\StatExport...` đều dùng `\NewExpandableDocumentCommand` và chạy thành công bên trong `\edef\myVar{...}`.
- [ ] **Tukey Whiskers Chính xác:** `\StatExportBoxSummary` ở chế độ `tukey` loại bỏ đúng các điểm ngoại lệ khỏi hai đầu râu.
- [ ] **Thoát Nhãn Đặc biệt:** Nhãn có dấu `,` hoặc `/` được bọc `{...}` an toàn khi xuất qua `PieAngles` và `TickSpecs`.
- [ ] **Zero Spurious Spaces:** Vượt qua bài kiểm tra `\wd0 = \wd2`.