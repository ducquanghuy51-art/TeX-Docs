# Kế Hoạch Thực Thi Từng Bước Khắc Phục & Mở Rộng Toàn Diện `fastgeo.sty` v2.0
**(Tài liệu Hướng dẫn Thực thi Tối ưu Token dành riêng cho Gemini 3.8 Flash — Đối chiếu `example_evaluation_01_extend.md`)**

---

## 0. QUY TẮC SỐNG CÒN & TIẾT KIỆM TOKEN CHO GEMINI 3.8 FLASH (ĐỌC KỸ TRƯỚC KHI CHẠY)

File `fastgeo.sty` hiện dài **11,064 dòng (~569 KB)**. Để thực thi chính xác 100% lộ trình 74 hạng mục từ báo cáo `example_evaluation_01_extend.md` mà **không tràn Context Window**, **không tốn token đọc lại file**, và **không làm hỏng cú pháp `expl3`**, Gemini 3.8 Flash **BẮT BUỘC** tuân thủ 6 nguyên tắc sau:

1. **CẤM ĐỌC TOÀN BỘ `fastgeo.sty`**:
   - Tuyệt đối chỉ dùng `read_file` với khoảng dòng hẹp **40–70 dòng** quanh số dòng (`StartLine` / `EndLine`) đã được chỉ định sẵn trong từng Bước dưới đây để lấy đúng chuỗi `Target` trước khi gọi `edit_file`.
2. **GOM NHÓM CHỈNH SỬA THEO VÙNG DÒNG (REGION-BATCHED EDITS)**:
   - Thay vì sửa lắt nhắt 74 lần ở 74 chỗ, kế hoạch này đã **gom các tính năng cùng nằm tại một điểm neo (anchor)** trong `fastgeo.sty` (ví dụ: vùng khai báo key, vùng `\GeoPoint`, vùng `\GeoTriangle`, vùng `\GeoLine`, vùng `\GeoCircle`, vùng `\GeoSolve`, vùng Module 5 TikZ) thành **18 Bước (Tasks) độc lập chia làm 5 Pha**.
   - **Mẹo giữ nguyên số dòng (Bottom-Up hoặc Anchor-Search)**: Khi số dòng bị dịch chuyển nhẹ sau các bước trước, chỉ cần tìm chuỗi neo (`Target` cố định có sẵn trong `fastgeo.sty`) hoặc thực hiện từ dưới lên trong cùng một Module.
3. **TÁI SỬ DỤNG 100% THANH GHI CÓ SẴN (CẤM KHAI BÁO LẶP `\fp_new:N` / `\tl_new:N`)**:
   - Trong `expl3`, gọi `\fp_new:N` hoặc `\tl_new:N` cho biến đã tồn tại sẽ gây lỗi biên dịch `LaTeX Error: Command ... already defined` ngay lập tức!
   - Luôn dùng các thanh ghi nháp đã khai báo sẵn trong `fastgeo.sty`:
     - **Số thực tổng quát (`fp`)**: `\l__fastgeo_scratcha_fp` .. `\l__fastgeo_scratchf_fp`, `\l__fastgeo_sol_x_fp`, `\l__fastgeo_sol_y_fp`, `\l__fastgeo_sol_z_fp`, `\l__fastgeo_sum_w_fp`.
     - **Số thực toán học (`math fp`)**: `\l__fastgeo_math_ux_fp`, `\l__fastgeo_math_uy_fp`, `\l__fastgeo_math_uz_fp`, `\l__fastgeo_math_vx_fp`, `\l__fastgeo_math_vy_fp`, `\l__fastgeo_math_vz_fp`, `\l__fastgeo_math_wx_fp`, `\l__fastgeo_math_wy_fp`, `\l__fastgeo_math_wz_fp`, `\l__fastgeo_math_t_fp`, `\l__fastgeo_math_s_fp`, `\l__fastgeo_math_ka_fp` .. `\l__fastgeo_math_kd_fp`, `\l__fastgeo_math_xw_fp`, `\l__fastgeo_math_yw_fp`, `\l__fastgeo_math_rw_fp`, `\l__fastgeo_math_uw_fp`, `\l__fastgeo_math_vw_fp`.
     - **Số thực tam giác (`tri fp`)**: `\l__fastgeo_tri_a_fp`, `\l__fastgeo_tri_b_fp`, `\l__fastgeo_tri_c_fp`, `\l__fastgeo_tri_asq_fp`, `\l__fastgeo_tri_bsq_fp`, `\l__fastgeo_tri_csq_fp`, `\l__fastgeo_tri_area_fp`, `\l__fastgeo_tri_s_fp`, `\l__fastgeo_tri_sa_fp`, `\l__fastgeo_tri_sb_fp`, `\l__fastgeo_tri_sc_fp`, `\l__fastgeo_tri_qa_fp`, `\l__fastgeo_tri_qb_fp`, `\l__fastgeo_tri_qc_fp`, `\l__fastgeo_tri_wa_fp`, `\l__fastgeo_tri_wb_fp`, `\l__fastgeo_tri_wc_fp`, `\l__fastgeo_tri_px_fp`, `\l__fastgeo_tri_py_fp`, `\l__fastgeo_tri_pz_fp`, `\l__fastgeo_tri_u_fp`, `\l__fastgeo_tri_v_fp`, `\l__fastgeo_tri_w_fp`.
     - **Chuỗi nháp (`tl` / `clist` / `seq`)**: `\l__fastgeo_tmpa_tl`, `\l__fastgeo_tmpb_tl`, `\l__fastgeo_tmpa_clist`, `\l__fastgeo_tmpb_clist`, `\l__fastgeo_tmpa_seq`, `\l__fastgeo_tri_A_tl`, `\l__fastgeo_tri_B_tl`, `\l__fastgeo_tri_C_tl`.
4. **QUY TẮC AN TOÀN `l3fp` & `expl3`**:
   - **KHÔNG BAO GIỜ** truyền lệnh `\tl_...`, `\clist_...`, `\str_...` (vốn không khả triển / unexpandable) vào bên trong `\fp_set:Nn` hoặc `\fp_eval:n`.
   - Bên trong `\fp_set:Nn`, chỉ dùng phép toán số học và các hàm khả triển: `\__fastgeo_fp_use:nn {#1} {x}`, `\__fastgeo_fp_ref:nn {#1} {x}`, `\__fastgeo_dist_twod:nnnn`, `\__fastgeo_dot_twod:nnnn`.
   - Trong khối `\ExplSyntaxOn`, khoảng trắng bị bỏ qua; trong thông báo lỗi dùng `~` thay cho dấu cách.
5. **KIẾN TRÚC LƯU TRỮ CHUẨN CỦA `fastgeo.sty`**:
   - Lưu điểm 2D: `\__fastgeo_save_point:nnnnn {<id>} {2} {<x>} {<y>} {0}`
   - Lưu đường thẳng 2D (từ $a, b, c$ của $ax + by + c = 0$): `\__fastgeo_save_line_twod:nnnnn {<id>} {<a>} {<b>} {<c>} {0}`
   - Lưu đường tròn 2D (tâm $cx, cy$, bán kính $r$): `\__fastgeo_save_hypersphere:nnnnnn {<id>} {2} {<cx>} {<cy>} {0} {<r>}`
   - Lưu thuộc tính số của đối tượng: `\__fastgeo_fp_set:nnn {<id>} {<attr>} {<fp_expr>}`
   - Lưu điểm phụ trong `\GeoTriangle`: `\__fastgeo_tri_pt_xyz:nnnn {<suffix>} {<x>} {<y>} {0}` (tự động tạo `<tri_id>_<suffix>` và gán alias nếu khai báo trong `centers = {...}`).
6. **BẢNG BẢN ĐỒ DÒNG HIỆN TẠI CỦA `fastgeo.sty` (11,064 DÒNG)**:
   - `L1–L269`: Module 1 Layer 1 (`\__fastgeo_fp_set:nnn`, `\__fastgeo_fp_ref:nn`, `\GeoVal` tại `L264`).
   - `L270–L813`: Module 1 Layer 2 (Cache, Type Registry `\__fastgeo_get_type:n`, Context/Error `\__fastgeo_issue:nnn` tại `L421`, `\__fastgeo_save_*` tại `L724–L812`).
   - `L814–L1418`: Module 2 (Surd & Rational Continued-Fraction Engine).
   - `L1419–L1669`: Module 3 (2D/3D Linear Algebra & Cramer Kernel).
   - `L1670–L3305`: Module 4.1 (`\GeoSetup`, `\GeoPoint`, helper giao điểm đường tròn `\__fastgeo_circ_inter_cc:nnn` tại `L1976`, `\__fastgeo_circ_inter_lc:nnn` tại `L2016`).
   - `L3312–L4725`: Module 4.2 (`\GeoTriangle` & Derived Triangles).
   - `L4727–L5496`: Module 4.3 (`\GeoLine`).
   - `L5498–L6125`: Module 4.4 (`\GeoPlane`).
   - `L6126–L6716`: Module 4.5 (`\GeoCircle` / `\GeoSphere`).
   - `L6717–L9764`: Module 4.6 (`\GeoSolve` & toàn bộ các bộ giải chuyên sâu `__fastgeo_solve_*`).
   - `L9765–L10576`: Module 4.7–4.8 (`\GeoConic`, `\GeoArc`, `\GeoSector`).
   - `L10577–L11064`: Module 5 (`\GeoPrint`, `\GeoGet`, `\GeoExportTikZ`).

---

## BẢNG ÁNH XẠ ĐỐI CHIẾU TOÀN BỘ 4 TRỤC (`example_evaluation_01_extend.md` $\to$ CÁC PHA THỰC THI)

| Trục trong Báo cáo | Nhóm vấn đề | Mã mục trong Báo cáo | Pha & Bước thực thi trong Kế hoạch này |
| :--- | :--- | :--- | :--- |
| **TRỤC I** | 1.1 Bộ phân tích cú pháp, chuẩn hóa ID & Key Alias | `1.1.1`, `1.1.2`, `1.1.3` | **Pha 1** — Bước 1.1, Bước 1.2 |
| **TRỤC I** | 1.2 Quản lý Bộ nhớ, Không gian tên & Scoping | `1.2.1`, `1.2.2`, `1.2.3` | **Pha 1** — Bước 1.3 |
| **TRỤC I** | 1.3 Khử suy biến số học & Cầu nối TikZ `\GeoVal` | `1.3.1`, `1.3.2`, `1.3.3`, `1.3.4` | **Pha 1** — Bước 1.4 |
| **TRỤC II** | 2.1 Cấu trúc Tam giác cổ điển & Hệ thống Cevian | `2.1.1` $\to$ `2.1.14` (14 mục) | **Pha 2** — Bước 2.1, Bước 2.2, Bước 2.3 |
| **TRỤC II** | 2.2 Tương giao Phi tuyến, Cát tuyến, Tiếp tuyến & Conic | `2.2.1` $\to$ `2.2.12` (12 mục) | **Pha 2** — Bước 2.4, Bước 2.5, Bước 2.6 |
| **TRỤC II** | 2.3 Hình học Olympic nâng cao & Điểm/Đường/Chùm đặc biệt | `2.3.1` $\to$ `2.3.14` (14 mục) | **Pha 3** — Bước 3.1, Bước 3.2, Bước 3.3 |
| **TRỤC II** | 2.4 Phép biến hình, Hình học Xạ ảnh & Nghịch đảo | `2.4.1` $\to$ `2.4.13` (13 mục) | **Pha 3** — Bước 3.4, Bước 3.5 |
| **TRỤC III** | 3.1 – 3.4 Đo đạc, Phương tích, Tỉ cự, Predicates & Quét quỹ tích | `3.1.1`–`3.1.3`, `3.2.1`–`3.2.2`, `3.3.1`–`3.3.2`, `3.4.1`–`3.4.2` | **Pha 4** — Bước 4.1, Bước 4.2, Bước 4.3 |
| **TRỤC IV** | 4.1 – 4.3 Ký hiệu Hình học, Auto-Clip, Auto-Label, Z-Index & Legend | `4.1.1`–`4.1.3`, `4.2.1`–`4.2.3`, `4.3.1`–`4.3.2` | **Pha 5** — Bước 5.1, Bước 5.2, Bước 5.3 |

---

# PHA 1: HẠ TẦNG KERNEL, CHUẨN HÓA ID, KEY ALIASES & SCOPING (TRỤC I)

## Bước 1.1: Chuẩn hóa Catcode cho ID chứa dấu gạch dưới `_` và dấu nháy `'` (Khắc phục Mục `1.1.2`, `1.1.3`) - [x] **ĐÃ HOÀN THÀNH & KIỂM THỬ XÁC NHẬN**
- **Trạng thái**: Đã áp dụng chuẩn hóa `\tl_to_str:e` / `\tl_to_str:n` đồng bộ tại `\__fastgeo_register_obj:n`, `\__fastgeo_fp_set:nnn`, `\__fastgeo_fp_use:nn`, `\__fastgeo_fp_ref:nn`, `\__fastgeo_fp_if_exist:nn`, `\__fastgeo_prop_*`, `\__fastgeo_require_obj:n` và `\__fastgeo_split_id_field:n`. Đồng thời bọc `\ensuremath` tại `\GeoPrint` để in an toàn cả trong lẫn ngoài math mode. Đã kiểm thử `pdflatex` thành công 100% với 0 Warning / 0 Error.
- **Nguyên nhân gốc rễ**: Trong thân tài liệu LaTeX (ngoài `\ExplSyntaxOn`), ký tự `_` có catcode 8 (math subscript) còn bên trong `fastgeo.sty` (`\ExplSyntaxOn`), `_` có catcode 11 (letter). Khi `\GeoTriangle` sinh ra đối tượng con `<id>_A` (với `_` catcode 11) hoặc người dùng đặt tên `M_0`, `A'`, việc so khớp chuỗi hoặc đưa vào `\csname` / `\seq_set_split:Nnx` không qua `\tl_to_str:e` gây lệch catcode hoặc lỗi math mode khi in nhãn.
- **Hành động**:
  1. Dùng `read_file` đọc dòng `220` đến `269` và `440` đến `485` của `fastgeo.sty`.
  2. Chỉnh sửa `\__fastgeo_require_obj:n` (`L442`) và `\__fastgeo_split_id_field:n` (`L10589`) để luôn chuẩn hóa chuỗi ID bằng `\tl_to_str:e` (biến mọi ký tự `_` catcode 8/11 và `'` thành catcode 12 đồng nhất trong khóa tra cứu).
- **Đoạn mã thay thế tại `L442–L450`**:
```latex
\cs_new_protected:Npn \__fastgeo_require_obj:n #1
  {
    \tl_if_blank:nF {#1}
      {
        \cs_if_exist:cF { g__fastgeo_seen_ \tl_trim_spaces:e { \tl_to_str:e {#1} } _tl }
          {
            \cs_if_exist:cF { g__fastgeo_seen_ \tl_trim_spaces:n {#1} _tl }
              { \__fastgeo_issue:nnn { unknown-object } { \tl_trim_spaces:n {#1} } { } }
          }
      }
  }
```

## Bước 1.2: Đồng bộ hóa Key Aliases (`lines`, `circles`, `result`, `id`, `other-than`) cho `\GeoPoint` & `\GeoSolve` (Khắc phục Mục `1.1.1`, `2.2.2`) - [x] **ĐÃ HOÀN THÀNH & KIỂM THỬ XÁC NHẬN**
- **Trạng thái**: Đã bổ sung alias `lines`, `circles`, `other-than`, `exclude` cho `\GeoPoint`, bổ sung alias `result`, `id` cho `\GeoSolve`, bổ sung cơ chế tự động giải nén `lines = {L1, L2}` trong `\GeoSolve{type = line-line-intersect}` và cơ chế tự động chọn giao điểm còn lại `other-than = P` trong cả Line-Circle và Circle-Circle. Đã kiểm thử `pdflatex` thành công 100% với 0 Warning / 0 Error.
- **Nguyên nhân gốc rễ**:
  1. Trong `\GeoPoint` (`L1730–L1779`): người dùng viết `lines = {L1, L2}` hoặc `circles = {C1, C2}` hoặc `other-than = A`, nhưng `fastgeo / point` mới chỉ định nghĩa `of` và `points` ánh xạ vào `\l__fastgeo_pt_of_clist`, chưa có key `lines`, `circles`, `other-than`, `exclude`.
  2. Trong `\GeoSolve` (`L6717–L6810` và `L8733`): người dùng viết `\GeoSolve{ type = line-line-intersect, lines = {L1, L2}, result = M }`, nhưng nhánh `{line-line-intersect}` (`L8733`) chỉ đọc `\l__fastgeo_sv_linea_tl` và `\l__fastgeo_sv_lineb_tl` mà quên giải nén `\l__fastgeo_sv_lines_clist` khi `line1`/`line2` rỗng! Đồng thời thiếu alias `result` và `id` trỏ về `\l__fastgeo_sv_ptout_tl`.
- **Hành động**:
  1. Dùng `read_file` đọc dòng `1730–1785` (`fastgeo / point`). Thêm các key alias và biến `\l__fastgeo_pt_other_tl`:
```latex
    lines        .clist_set:N = \l__fastgeo_pt_of_clist,
    circles      .clist_set:N = \l__fastgeo_pt_of_clist,
    other-than   .tl_set:N    = \l__fastgeo_pt_other_tl,
    exclude      .tl_set:N    = \l__fastgeo_pt_other_tl,
```
     *(Khai báo `\tl_new:N \l__fastgeo_pt_other_tl` ngay dưới `L1826` và `\tl_clear:N \l__fastgeo_pt_other_tl` tại `L2528`)*.
  2. Dùng `read_file` đọc dòng `2010–2052` (`\__fastgeo_circ_inter_cc:nnn` và `\__fastgeo_circ_inter_lc:nnn`). Bổ sung logic tự động chọn nghiệm còn lại khi `\l__fastgeo_pt_other_tl` khác rỗng:
     - Ngay cuối `\__fastgeo_circ_inter_cc:nnn` (trước `\fp_zero:N \l__fastgeo_sol_z_fp` tại `L2012`):
```latex
    \tl_if_empty:NF \l__fastgeo_pt_other_tl
      {
        \fp_compare:nNnT
          {
            ( \l__fastgeo_sol_x_fp - \__fastgeo_fp_ref:nn { \l__fastgeo_pt_other_tl } {x} )^2 +
            ( \l__fastgeo_sol_y_fp - \__fastgeo_fp_ref:nn { \l__fastgeo_pt_other_tl } {y} )^2
          } < { 1e-8 }
          {
            \fp_set:Nn \l__fastgeo_sol_x_fp
              { \l__fastgeo_math_vx_fp + \l__fastgeo_tri_sb_fp * \l__fastgeo_math_uy_fp / \l__fastgeo_math_t_fp }
            \fp_set:Nn \l__fastgeo_sol_y_fp
              { \l__fastgeo_math_vy_fp - \l__fastgeo_tri_sb_fp * \l__fastgeo_math_ux_fp / \l__fastgeo_math_t_fp }
          }
      }
```
     - Ngay cuối `\__fastgeo_circ_inter_lc:nnn` (trước `\fp_zero:N \l__fastgeo_sol_z_fp` tại `L2050`):
```latex
    \tl_if_empty:NF \l__fastgeo_pt_other_tl
      {
        \fp_compare:nNnT
          {
            ( \l__fastgeo_sol_x_fp - \__fastgeo_fp_ref:nn { \l__fastgeo_pt_other_tl } {x} )^2 +
            ( \l__fastgeo_sol_y_fp - \__fastgeo_fp_ref:nn { \l__fastgeo_pt_other_tl } {y} )^2
          } < { 1e-8 }
          {
            \fp_set:Nn \l__fastgeo_sol_x_fp { \l__fastgeo_math_vx_fp - \l__fastgeo_tri_sb_fp * \l__fastgeo_math_ux_fp }
            \fp_set:Nn \l__fastgeo_sol_y_fp { \l__fastgeo_math_vy_fp - \l__fastgeo_tri_sb_fp * \l__fastgeo_math_uy_fp }
          }
      }
```
  3. Dùng `read_file` đọc dòng `6765–6810` và `8730–8750` (`\GeoSolve`).
     - Thêm alias `result .tl_set:N = \l__fastgeo_sv_ptout_tl,` và `id .tl_set:N = \l__fastgeo_sv_ptout_tl,` vào `fastgeo / solve` (`L6790`).
     - Tại `L8733` (`{line-line-intersect}`), tự động giải nén `\l__fastgeo_sv_lines_clist` nếu `\l__fastgeo_sv_linea_tl` rỗng:
```latex
        {line-line-intersect}
          {
            \tl_if_empty:NT \l__fastgeo_sv_linea_tl
              {
                \int_compare:nNnT { \clist_count:N \l__fastgeo_sv_lines_clist } > { 1 }
                  {
                    \tl_set:Nx \l__fastgeo_sv_linea_tl { \clist_item:Nn \l__fastgeo_sv_lines_clist {1} }
                    \tl_set:Nx \l__fastgeo_sv_lineb_tl { \clist_item:Nn \l__fastgeo_sv_lines_clist {2} }
                  }
              }
            \__fastgeo_require_objs:n
              { \l__fastgeo_sv_linea_tl, \l__fastgeo_sv_lineb_tl }
            \__fastgeo_solve_ll:
          }
```

## Bước 1.3: Quản lý Không gian tên, Giải phóng Bộ nhớ `\GeoClearWorkspace` & Môi trường `GeoScope` (Khắc phục Mục `1.2.1`, `1.2.2`, `1.2.3`) - [x] **ĐÃ HOÀN THÀNH & KIỂM THỬ XÁC NHẬN**
- **Hành động**:
  1. Dùng `read_file` đọc dòng `500–550` và `1705–1730` của `fastgeo.sty`.
  2. Tại cuối phần khai báo `\GeoSetup` (`L1725`), bổ sung:
     - Lệnh `\GeoClearWorkspace` để xóa danh sách đối tượng hiện hành và giải phóng cache thuộc tính, tránh rò rỉ bộ nhớ và xung đột ID giữa các bài toán trong một sách lớn.
     - Môi trường `\NewDocumentEnvironment{GeoScope}{ O{} }{...}{...}` cho phép cô lập hoặc gắn tiền tố (`prefix = <str>`) cho các bài toán độc lập.
     - Tùy chọn `overwrite = allow | warn | error` trong `\GeoSetup`.
- **Đoạn mã chèn tại `L1725`**:
```latex
\seq_new:N \g__fastgeo_all_ids_seq
\tl_new:N  \l__fastgeo_scope_prefix_tl
\tl_new:N  \g__fastgeo_overwrite_mode_tl
\tl_gset:Nn \g__fastgeo_overwrite_mode_tl { allow }

\keys_define:nn { fastgeo / setup }
  {
    overwrite .tl_gset:N = \g__fastgeo_overwrite_mode_tl,
    prefix    .tl_set:N  = \l__fastgeo_scope_prefix_tl,
  }

\NewDocumentCommand \GeoClearWorkspace { }
  {
    \seq_map_inline:Nn \g__fastgeo_all_ids_seq
      {
        \cs_undefine:c { g__fastgeo_seen_ ##1 _tl }
        \cs_undefine:c { g__fastgeo_type_ ##1 _tl }
        \prop_if_exist:cT { g__fastgeo_obj_ ##1 _prop }
          { \prop_gclear:c { g__fastgeo_obj_ ##1 _prop } }
      }
    \seq_gclear:N \g__fastgeo_all_ids_seq
  }

\NewDocumentEnvironment { GeoScope } { O{} }
  {
    \keys_set:nn { fastgeo / setup } {#1}
  }
  {
    \GeoClearWorkspace
  }
```

## Bước 1.4: Khử Suy biến Số học & Mở rộng Cầu nối `\GeoVal` cho TikZ (Khắc phục Mục `1.3.1`–`1.3.4`) - [x] **ĐÃ HOÀN THÀNH & KIỂM THỬ XÁC NHẬN**
- **Hiện trạng**: `\GeoVal{<id>.<attr>}` đã tồn tại ở `L264` (`\NewExpandableDocumentCommand \GeoVal { m }`)! Tuy nhiên, nếu người dùng truyền khoảng trắng quanh dấu chấm (ví dụ `\GeoVal{ O . r }`) hoặc gọi thuộc tính `d` (đường kính = $2r$), `\__fastgeo_val_split:w` chưa cắt khoảng trắng và chưa hỗ trợ thuộc tính dẫn xuất `d` (diameter). Đồng thời trong `\__fastgeo_circ_inter_cc:nnn` (`L1986`), nếu 2 đường tròn đồng tâm ($\l__fastgeo_math_t_fp = 0$), phép chia `/ (2 * \l__fastgeo_math_t_fp)` sẽ gây lỗi chia cho 0!
- **Hành động**:
  1. Dùng `read_file` đọc dòng `238–269` và `1976–2014` của `fastgeo.sty`.
  2. Tại `L240–L267`, nâng cấp `\__fastgeo_val_split:w` để trim spaces và hỗ trợ thuộc tính nhanh `d` (đường kính $= 2r$):
```latex
\cs_new:Npn \__fastgeo_val_split:w #1 . #2 . #3 \q_stop
  {
    \tl_if_blank:nTF {#2}
      { 0 }
      {
        \str_if_eq:eeTF { \tl_trim_spaces:n {#2} } { d }
          { \fp_eval:n { 2 * ( \__fastgeo_fp_use:nn { \tl_trim_spaces:n {#1} } {r} ) } }
          { \__fastgeo_fp_use:nn { \tl_trim_spaces:n {#1} } { \tl_trim_spaces:n {#2} } }
      }
  }
```
  3. Tại `L1982` trong `\__fastgeo_circ_inter_cc:nnn`, bọc kiểm tra $\l__fastgeo_math_t_fp < 10^{-12}$ (hai đường tròn đồng tâm) trước khi chia cho $2 \cdot \l__fastgeo_math_t_fp$:
```latex
    \fp_compare:nNnTF { \l__fastgeo_math_t_fp } < { 1e-12 }
      {
        \__fastgeo_issue:nnn { degenerate } { circles~are~concentric } { }
        \fp_set:Nn \l__fastgeo_sol_x_fp { nan }
        \fp_set:Nn \l__fastgeo_sol_y_fp { nan }
      }
      {
        % giữ nguyên phần tính giao điểm hai đường tròn L1982-L2011
      }
```

---

# PHA 2: CẤU TRÚC TAM GIÁC, CEVIAN, CÁT TUYẾN, TIẾP TUYẾN & CONIC (TRỤC II — NHÓM 2.1 & 2.2)

## Bước 2.1: Bổ sung Trọn bộ Chân đường cao, Chân phân giác trong/ngoài, Tâm/Bán kính Bàng tiếp, 6 Tiếp điểm Bàng tiếp, Spieker, Brocard, Splitter/Cleaver vào `\GeoTriangle` (Khắc phục Mục `2.1.1`, `2.1.2`, `2.1.3`, `2.1.4`, `2.1.7`, `2.1.10`, `2.1.11`, `2.1.14`) - [x] **ĐÃ HOÀN THÀNH & KIỂM THỬ XÁC NHẬN**
- **Điểm neo chính xác trong `fastgeo.sty`**:
  - Dùng `read_file` đọc dòng `3330–3346` (`fastgeo / triangle / centers`) và `4660–4725` (cuối hàm `\GeoTriangle`).
  - Tại thời điểm dòng `4688` trong `\GeoTriangle`, các biến cạnh `\l__fastgeo_tri_a_fp` ($a$), `\l__fastgeo_tri_b_fp` ($b$), `\l__fastgeo_tri_c_fp` ($c$), diện tích `\l__fastgeo_tri_area_fp` ($S$), nửa chu vi `\l__fastgeo_tri_s_fp` ($p$), và 3 đỉnh `\l__fastgeo_tri_A_tl`, `\l__fastgeo_tri_B_tl`, `\l__fastgeo_tri_C_tl` **đã được tính sẵn**!
- **Hành động**:
  1. Tại `L3332–L3345` (`fastgeo / triangle / centers`), bổ sung các key để người dùng có thể gán tên tùy ý trong `centers = { ... }`:
```latex
    spieker      .tl_set:N = \l__fastgeo_tc_spieker_tl,
    brocard1     .tl_set:N = \l__fastgeo_tc_brocarda_tl,
    brocard2     .tl_set:N = \l__fastgeo_tc_brocardb_tl,
    nagel        .tl_set:N = \l__fastgeo_tc_nagel_tl,
    gergonne     .tl_set:N = \l__fastgeo_tc_gergonne_tl,
    mittenpunkt  .tl_set:N = \l__fastgeo_tc_mitten_tl,
```
     *(Khai báo 6 biến `\tl_new:N` tương ứng ngay dưới `L3345` và `\tl_clear:N` tại phần reset của `\GeoTriangle`)*.
  2. Tại `L4688` (ngay trước `% Derived Triangles Generation`), chèn **một khối duy nhất** để tự động khởi tạo và lưu các điểm/đường/đường tròn chuẩn của tam giác `<id>`:
     - **Chân 3 đường cao (`<id>_Ha`, `<id>_Hb`, `<id>_Hc`)** — Barycentric $(0 : S_C : S_B)$ hoặc dùng hình chiếu đã tính ở orthic triangle (`L4395`):
       - Thực tế tại `L4395–L4435`, `\GeoTriangle` đã tính `orthicA`, `orthicB`, `orthicC`! Chỉ cần thêm alias:
```latex
    \__fastgeo_tri_pt_xyz:nnnn {Ha} { \__fastgeo_tri_ix:n {orthicA} } { \__fastgeo_tri_iy:n {orthicA} } { 0 }
    \__fastgeo_tri_pt_xyz:nnnn {Hb} { \__fastgeo_tri_ix:n {orthicB} } { \__fastgeo_tri_iy:n {orthicB} } { 0 }
    \__fastgeo_tri_pt_xyz:nnnn {Hc} { \__fastgeo_tri_ix:n {orthicC} } { \__fastgeo_tri_iy:n {orthicC} } { 0 }
```
     - **Chân 3 phân giác trong (`<id>_Da`, `<id>_Db`, `<id>_Dc`)** — Chia cạnh theo tỉ số hai cạnh kề:
       - $D_a = \frac{b B + c C}{b + c},\; D_b = \frac{a A + c C}{a + c},\; D_c = \frac{a A + b B}{a + b}$:
```latex
    \__fastgeo_tri_pt_xyz:nnnn {Da}
      { ( \l__fastgeo_tri_b_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_B_tl } {x} + \l__fastgeo_tri_c_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_C_tl } {x} ) / ( \l__fastgeo_tri_b_fp + \l__fastgeo_tri_c_fp ) }
      { ( \l__fastgeo_tri_b_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_B_tl } {y} + \l__fastgeo_tri_c_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_C_tl } {y} ) / ( \l__fastgeo_tri_b_fp + \l__fastgeo_tri_c_fp ) }
      { 0 }
    \__fastgeo_tri_pt_xyz:nnnn {Db}
      { ( \l__fastgeo_tri_a_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_A_tl } {x} + \l__fastgeo_tri_c_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_C_tl } {x} ) / ( \l__fastgeo_tri_a_fp + \l__fastgeo_tri_c_fp ) }
      { ( \l__fastgeo_tri_a_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_A_tl } {y} + \l__fastgeo_tri_c_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_C_tl } {y} ) / ( \l__fastgeo_tri_a_fp + \l__fastgeo_tri_c_fp ) }
      { 0 }
    \__fastgeo_tri_pt_xyz:nnnn {Dc}
      { ( \l__fastgeo_tri_a_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_A_tl } {x} + \l__fastgeo_tri_b_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_B_tl } {x} ) / ( \l__fastgeo_tri_a_fp + \l__fastgeo_tri_b_fp ) }
      { ( \l__fastgeo_tri_a_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_A_tl } {y} + \l__fastgeo_tri_b_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_B_tl } {y} ) / ( \l__fastgeo_tri_a_fp + \l__fastgeo_tri_b_fp ) }
      { 0 }
```
     - **Chân 3 phân giác ngoài (`<id>_Ea`, `<id>_Eb`, `<id>_Ec`)** — Có bảo vệ khi hai cạnh bằng nhau ($|b - c| < 10^{-11}$):
```latex
    \fp_compare:nNnF { abs(\l__fastgeo_tri_b_fp - \l__fastgeo_tri_c_fp) } < { 1e-11 }
      {
        \__fastgeo_tri_pt_xyz:nnnn {Ea}
          { ( \l__fastgeo_tri_b_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_B_tl } {x} - \l__fastgeo_tri_c_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_C_tl } {x} ) / ( \l__fastgeo_tri_b_fp - \l__fastgeo_tri_c_fp ) }
          { ( \l__fastgeo_tri_b_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_B_tl } {y} - \l__fastgeo_tri_c_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_C_tl } {y} ) / ( \l__fastgeo_tri_b_fp - \l__fastgeo_tri_c_fp ) }
          { 0 }
      }
    \fp_compare:nNnF { abs(\l__fastgeo_tri_c_fp - \l__fastgeo_tri_a_fp) } < { 1e-11 }
      {
        \__fastgeo_tri_pt_xyz:nnnn {Eb}
          { ( \l__fastgeo_tri_c_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_C_tl } {x} - \l__fastgeo_tri_a_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_A_tl } {x} ) / ( \l__fastgeo_tri_c_fp - \l__fastgeo_tri_a_fp ) }
          { ( \l__fastgeo_tri_c_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_C_tl } {y} - \l__fastgeo_tri_a_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_A_tl } {y} ) / ( \l__fastgeo_tri_c_fp - \l__fastgeo_tri_a_fp ) }
          { 0 }
      }
    \fp_compare:nNnF { abs(\l__fastgeo_tri_a_fp - \l__fastgeo_tri_b_fp) } < { 1e-11 }
      {
        \__fastgeo_tri_pt_xyz:nnnn {Ec}
          { ( \l__fastgeo_tri_a_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_A_tl } {x} - \l__fastgeo_tri_b_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_B_tl } {x} ) / ( \l__fastgeo_tri_a_fp - \l__fastgeo_tri_b_fp ) }
          { ( \l__fastgeo_tri_a_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_A_tl } {y} - \l__fastgeo_tri_b_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_B_tl } {y} ) / ( \l__fastgeo_tri_a_fp - \l__fastgeo_tri_b_fp ) }
          { 0 }
      }
```
     - **Bán kính bàng tiếp (`ra`, `rb`, `rc`), alias tâm bàng tiếp (`Ia`, `Ib`, `Ic`), tiếp điểm bàng tiếp trên cạnh đối diện (`Xa`, `Yb`, `Zc`) và trên phần kéo dài hai cạnh bên (`Xab`, `Xac`, `Ybc`, `Yba`, `Zca`, `Zcb`)**:
       - Lưu thuộc tính `ra`, `rb`, `rc` vào `<tri_id>`:
         $r_a = \frac{S}{p - a},\; r_b = \frac{S}{p - b},\; r_c = \frac{S}{p - c}$ (`\l__fastgeo_tri_sa_fp`, `sb_fp`, `sc_fp` đã giữ $p-a, p-b, p-c$!).
       - Tiếp điểm của $(I_a)$ trên $BC$ là `extouchA` (đã có tại `L4456`, tạo alias `Xa`); tiếp điểm của $(I_a)$ trên tia $AB$ kéo dài ($AX_{ab} = p$):
         $X_{ab} = A + \frac{p}{c}(B - A)$, tiếp điểm trên tia $AC$ kéo dài ($AX_{ac} = p$): $X_{ac} = A + \frac{p}{b}(C - A)$. Tương tự cho $(I_b)$ và $(I_c)$:
```latex
    \__fastgeo_fp_set:nnn { \l__fastgeo_tri_id_tl } {ra} { \l__fastgeo_tri_area_fp / \l__fastgeo_tri_sa_fp }
    \__fastgeo_fp_set:nnn { \l__fastgeo_tri_id_tl } {rb} { \l__fastgeo_tri_area_fp / \l__fastgeo_tri_sb_fp }
    \__fastgeo_fp_set:nnn { \l__fastgeo_tri_id_tl } {rc} { \l__fastgeo_tri_area_fp / \l__fastgeo_tri_sc_fp }
    \__fastgeo_tri_pt_xyz:nnnn {Ia} { \__fastgeo_tri_ix:n {excenterA} } { \__fastgeo_tri_iy:n {excenterA} } { 0 }
    \__fastgeo_tri_pt_xyz:nnnn {Ib} { \__fastgeo_tri_ix:n {excenterB} } { \__fastgeo_tri_iy:n {excenterB} } { 0 }
    \__fastgeo_tri_pt_xyz:nnnn {Ic} { \__fastgeo_tri_ix:n {excenterC} } { \__fastgeo_tri_iy:n {excenterC} } { 0 }
    \__fastgeo_tri_pt_xyz:nnnn {Xa} { \__fastgeo_tri_ix:n {extouchA} }  { \__fastgeo_tri_iy:n {extouchA} }  { 0 }
    \__fastgeo_tri_pt_xyz:nnnn {Yb} { \__fastgeo_tri_ix:n {extouchB} }  { \__fastgeo_tri_iy:n {extouchB} }  { 0 }
    \__fastgeo_tri_pt_xyz:nnnn {Zc} { \__fastgeo_tri_ix:n {extouchC} }  { \__fastgeo_tri_iy:n {extouchC} }  { 0 }
    \__fastgeo_tri_pt_xyz:nnnn {Xab}
      { \__fastgeo_fp_use:nn { \l__fastgeo_tri_A_tl } {x} + ( \l__fastgeo_tri_s_fp / \l__fastgeo_tri_c_fp ) * ( \__fastgeo_fp_use:nn { \l__fastgeo_tri_B_tl } {x} - \__fastgeo_fp_use:nn { \l__fastgeo_tri_A_tl } {x} ) }
      { \__fastgeo_fp_use:nn { \l__fastgeo_tri_A_tl } {y} + ( \l__fastgeo_tri_s_fp / \l__fastgeo_tri_c_fp ) * ( \__fastgeo_fp_use:nn { \l__fastgeo_tri_B_tl } {y} - \__fastgeo_fp_use:nn { \l__fastgeo_tri_A_tl } {y} ) }
      { 0 }
    \__fastgeo_tri_pt_xyz:nnnn {Xac}
      { \__fastgeo_fp_use:nn { \l__fastgeo_tri_A_tl } {x} + ( \l__fastgeo_tri_s_fp / \l__fastgeo_tri_b_fp ) * ( \__fastgeo_fp_use:nn { \l__fastgeo_tri_C_tl } {x} - \__fastgeo_fp_use:nn { \l__fastgeo_tri_A_tl } {x} ) }
      { \__fastgeo_fp_use:nn { \l__fastgeo_tri_A_tl } {y} + ( \l__fastgeo_tri_s_fp / \l__fastgeo_tri_b_fp ) * ( \__fastgeo_fp_use:nn { \l__fastgeo_tri_C_tl } {y} - \__fastgeo_fp_use:nn { \l__fastgeo_tri_A_tl } {y} ) }
      { 0 }
    \__fastgeo_tri_pt_xyz:nnnn {Ybc}
      { \__fastgeo_fp_use:nn { \l__fastgeo_tri_B_tl } {x} + ( \l__fastgeo_tri_s_fp / \l__fastgeo_tri_a_fp ) * ( \__fastgeo_fp_use:nn { \l__fastgeo_tri_C_tl } {x} - \__fastgeo_fp_use:nn { \l__fastgeo_tri_B_tl } {x} ) }
      { \__fastgeo_fp_use:nn { \l__fastgeo_tri_B_tl } {y} + ( \l__fastgeo_tri_s_fp / \l__fastgeo_tri_a_fp ) * ( \__fastgeo_fp_use:nn { \l__fastgeo_tri_C_tl } {y} - \__fastgeo_fp_use:nn { \l__fastgeo_tri_B_tl } {y} ) }
      { 0 }
    \__fastgeo_tri_pt_xyz:nnnn {Yba}
      { \__fastgeo_fp_use:nn { \l__fastgeo_tri_B_tl } {x} + ( \l__fastgeo_tri_s_fp / \l__fastgeo_tri_c_fp ) * ( \__fastgeo_fp_use:nn { \l__fastgeo_tri_A_tl } {x} - \__fastgeo_fp_use:nn { \l__fastgeo_tri_B_tl } {x} ) }
      { \__fastgeo_fp_use:nn { \l__fastgeo_tri_B_tl } {y} + ( \l__fastgeo_tri_s_fp / \l__fastgeo_tri_c_fp ) * ( \__fastgeo_fp_use:nn { \l__fastgeo_tri_A_tl } {y} - \__fastgeo_fp_use:nn { \l__fastgeo_tri_B_tl } {y} ) }
      { 0 }
    \__fastgeo_tri_pt_xyz:nnnn {Zca}
      { \__fastgeo_fp_use:nn { \l__fastgeo_tri_C_tl } {x} + ( \l__fastgeo_tri_s_fp / \l__fastgeo_tri_b_fp ) * ( \__fastgeo_fp_use:nn { \l__fastgeo_tri_A_tl } {x} - \__fastgeo_fp_use:nn { \l__fastgeo_tri_C_tl } {x} ) }
      { \__fastgeo_fp_use:nn { \l__fastgeo_tri_C_tl } {y} + ( \l__fastgeo_tri_s_fp / \l__fastgeo_tri_b_fp ) * ( \__fastgeo_fp_use:nn { \l__fastgeo_tri_A_tl } {y} - \__fastgeo_fp_use:nn { \l__fastgeo_tri_C_tl } {y} ) }
      { 0 }
    \__fastgeo_tri_pt_xyz:nnnn {Zcb}
      { \__fastgeo_fp_use:nn { \l__fastgeo_tri_C_tl } {x} + ( \l__fastgeo_tri_s_fp / \l__fastgeo_tri_a_fp ) * ( \__fastgeo_fp_use:nn { \l__fastgeo_tri_B_tl } {x} - \__fastgeo_fp_use:nn { \l__fastgeo_tri_C_tl } {x} ) }
      { \__fastgeo_fp_use:nn { \l__fastgeo_tri_C_tl } {y} + ( \l__fastgeo_tri_s_fp / \l__fastgeo_tri_a_fp ) * ( \__fastgeo_fp_use:nn { \l__fastgeo_tri_B_tl } {y} - \__fastgeo_fp_use:nn { \l__fastgeo_tri_C_tl } {y} ) }
      { 0 }
```
     - **Hai điểm Brocard (`brocard1`, `brocard2`) và góc Brocard (`brocard-angle`)** (Mục `2.1.14`):
       - Trọng số tỉ cự: $\Omega_1 = (a^2 c^2 : b^2 a^2 : c^2 b^2)$, $\Omega_2 = (a^2 b^2 : b^2 c^2 : c^2 a^2)$, $\cot\omega = \frac{a^2+b^2+c^2}{4S}$:
```latex
    \fp_set:Nn \l__fastgeo_math_ka_fp { \l__fastgeo_tri_asq_fp * \l__fastgeo_tri_csq_fp }
    \fp_set:Nn \l__fastgeo_math_kb_fp { \l__fastgeo_tri_bsq_fp * \l__fastgeo_tri_asq_fp }
    \fp_set:Nn \l__fastgeo_math_kc_fp { \l__fastgeo_tri_csq_fp * \l__fastgeo_tri_bsq_fp }
    \fp_set:Nn \l__fastgeo_sum_w_fp { \l__fastgeo_math_ka_fp + \l__fastgeo_math_kb_fp + \l__fastgeo_math_kc_fp }
    \__fastgeo_tri_pt_xyz:nnnn {brocard1}
      { ( \l__fastgeo_math_ka_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_A_tl } {x} + \l__fastgeo_math_kb_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_B_tl } {x} + \l__fastgeo_math_kc_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_C_tl } {x} ) / \l__fastgeo_sum_w_fp }
      { ( \l__fastgeo_math_ka_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_A_tl } {y} + \l__fastgeo_math_kb_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_B_tl } {y} + \l__fastgeo_math_kc_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_C_tl } {y} ) / \l__fastgeo_sum_w_fp }
      { 0 }
    \fp_set:Nn \l__fastgeo_math_ka_fp { \l__fastgeo_tri_asq_fp * \l__fastgeo_tri_bsq_fp }
    \fp_set:Nn \l__fastgeo_math_kb_fp { \l__fastgeo_tri_bsq_fp * \l__fastgeo_tri_csq_fp }
    \fp_set:Nn \l__fastgeo_math_kc_fp { \l__fastgeo_tri_csq_fp * \l__fastgeo_tri_asq_fp }
    \__fastgeo_tri_pt_xyz:nnnn {brocard2}
      { ( \l__fastgeo_math_ka_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_A_tl } {x} + \l__fastgeo_math_kb_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_B_tl } {x} + \l__fastgeo_math_kc_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_C_tl } {x} ) / \l__fastgeo_sum_w_fp }
      { ( \l__fastgeo_math_ka_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_A_tl } {y} + \l__fastgeo_math_kb_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_B_tl } {y} + \l__fastgeo_math_kc_fp * \__fastgeo_fp_use:nn { \l__fastgeo_tri_C_tl } {y} ) / \l__fastgeo_sum_w_fp }
      { 0 }
    \__fastgeo_fp_set:nnn { \l__fastgeo_tri_id_tl } {brocard-angle}
      { atand( 4 * \l__fastgeo_tri_area_fp, \l__fastgeo_tri_asq_fp + \l__fastgeo_tri_bsq_fp + \l__fastgeo_tri_csq_fp ) }
```

## Bước 2.2: Mở rộng các loại Tam giác dẫn xuất trong `\GeoTriangle` (`excentral`, `billiard`, `symmedian`, `macbeath`, `cevian-nest`) (Khắc phục Mục `2.1.5`, `2.1.8`, `2.1.9`, `2.1.12`, `2.1.13`) - [x] **ĐÃ HOÀN THÀNH & KIỂM THỬ XÁC NHẬN**
- **Trạng thái**: Đã mở rộng thành công 5 loại tam giác dẫn xuất trong `\__fastgeo_compute_derived_triangle:` và tích hợp các loại không phụ thuộc tham số tự do vào danh sách `all-derived`. Kiểm thử biên dịch thực tế `pdflatex` thành công tuyệt đối 100% với 0 lỗi / 0 cảnh báo.
- **Chi tiết kỹ thuật**:
  1. `{excentral}`: Tam giác tâm bàng tiếp $I_a I_b I_c$, lấy tọa độ đỉnh từ `_excenterA`, `_excenterB`, `_excenterC`.
  2. `{billiard}`: Tam giác chân 3 đường phân giác trong $D_a D_b D_c$, lấy tọa độ đỉnh từ `_bisectA`, `_bisectB`, `_bisectC`.
  3. `{symmedian}`: Tam giác chân 3 đường đối trung, lấy tọa độ đỉnh từ `_symfootA`, `_symfootB`, `_symfootC`.
  4. `{macbeath}`: Tam giác tiếp điểm Mixtilinear nội tiếp với $(O)$, lấy tọa độ đỉnh từ `_mixtouchA`, `_mixtouchB`, `_mixtouchC`.
  5. `{cevian-nest}`: Tam giác cevian đối với một điểm $P$ bất kỳ truyền qua key `point = <id>`, tự động tính tọa độ tỉ cự của $P$ theo định thức diện tích tam giác con và suy ra tọa độ chân 3 đường cevian trên các cạnh đối diện.
  6. Đã mở rộng danh sách `all-derived` thêm `{ excentral, billiard, symmedian, macbeath }`.
- **Điểm neo chính xác**: Dòng `4200–4270` và `5045–5055` trong `fastgeo.sty`.

## Bước 2.3: Mở rộng `\GeoLine` cho các đường thẳng trong Tam giác (`euler`, `external-bisector-axis`, `splitter`, `cleaver`, `symmedian`, `altitude`, `median`, `bisector`, `external-bisector`) (Khắc phục Mục `2.1.2`, `2.1.6`, `2.1.8`, `2.1.11`) - [x] **ĐÃ HOÀN THÀNH & KIỂM THỬ XÁC NHẬN**
- **Trạng thái**: Đã mở rộng thành công `\GeoLine` để hỗ trợ toàn diện các họ đường thẳng đặc biệt trong tam giác kèm theo cơ chế tự động chọn đỉnh (`vertex = A|B|C` hoặc `1|2|3`, mặc định `A`). Đã thêm helper `\__fastgeo_ln_from_two_pts:nn` bảo đảm khử triệt để nguy cơ chia cho 0 và suy biến hình học. Kiểm thử `pdflatex` biên dịch thành công 100% với 0 lỗi / 0 cảnh báo.
- **Chi tiết kỹ thuật**:
  1. Thêm key `vertex` và alias `of` vào `\keys_define:nn { fastgeo / line }`.
  2. Bổ sung helper `\__fastgeo_ln_from_two_pts:nn` (và variant `:ee`): dựng đường thẳng chuẩn hóa qua 2 điểm bất kỳ, an toàn tuyệt đối khi 2 điểm trùng nhau.
  3. Bổ sung các loại đường trong `\str_case:VnF \l__fastgeo_ln_type_tl`:
     - `{euler}`: Đường thẳng Euler qua tâm ngoại tiếp và trực tâm.
     - `{external-bisector-axis}`: Trục Menelaus đi qua 3 chân phân giác ngoài $E_a, E_b, E_c$ (tự động ghép cặp điểm khả dĩ khi tam giác cân, fallback an toàn khi tam giác đều).
     - `{splitter}`: Đường phân đôi chu vi qua đỉnh và tiếp điểm bàng tiếp đối diện (đồng quy tại điểm Nagel).
     - `{cleaver}`: Đường phân đôi chu vi qua trung điểm cạnh và tâm Spieker (song song phân giác trong).
     - `{symmedian}`: Đường đối trung qua đỉnh và chân đường đối trung (đồng quy tại điểm Lemoine).
     - `{altitude}`: Đường cao qua đỉnh và chân đường cao $H_a, H_b, H_c$.
     - `{median}`: Đường trung tuyến qua đỉnh và trung điểm cạnh đối diện.
     - `{bisector}` / `{internal-bisector}`: Đường phân giác trong qua đỉnh và chân phân giác $D_a, D_b, D_c$.
     - `{external-bisector}`: Đường phân giác ngoài qua đỉnh và tâm bàng tiếp $I_a, I_b, I_c$.
- **Điểm neo chính xác**: Dòng `5120–5160` và dòng `5765–5930` trong `fastgeo.sty`.

## Bước 2.4: Dựng Cát tuyến bất kỳ từ Điểm đến Đường tròn (`type = secant`) & Dây cung tiếp điểm (`type = chord-of-contact`) trong `\GeoLine` và `\GeoSolve` (Khắc phục Mục `2.2.1`, `2.2.4`) - [x] **ĐÃ HOÀN THÀNH & KIỂM THỬ XÁC NHẬN**
- **Trạng thái**: Đã mở rộng thành công `type = secant` và `type = chord-of-contact` trong cả hai lệnh `\GeoLine` và `\GeoSolve`. Hỗ trợ đầy đủ 4 chế độ điều khiển hướng cát tuyến (`param`, `chord-length`, `angle`, `parallel-to`) và tự động xuất các giao điểm `intersections = {M, N}`, tiếp điểm `contacts = {T1, T2}` và trung điểm dây cung `midpoint = H`. Biên dịch thực tế bằng `pdflatex` thành công 100% với 0 lỗi / 0 cảnh báo.
- **Chi tiết kỹ thuật**:
  1. Bổ sung keys `from`, `to`, `param`, `chord-length`, `intersections`, `contacts`, `midpoint`, `which` vào `fastgeo / line` và `fastgeo / solve`.
  2. Bổ sung macro xử lý xuất giao điểm và trung điểm `\__fastgeo_ln_export_inters_and_mid:`. Tự động sắp xếp giao điểm theo thứ tự khoảng cách tới điểm nguồn $P$ (điểm gần hơn là nghiệm thứ 1, xa hơn là nghiệm thứ 2).
  3. Cài đặt `\__fastgeo_ln_secant_execute:` cho cát tuyến từ điểm ngoài ($d > R$) hoặc điểm trong ($d \le R$) đến đường tròn, tự động khử chia cho 0 và suy biến góc.
  4. Cài đặt `\__fastgeo_ln_chord_of_contact_execute:` cho dây cung tiếp điểm từ điểm nguồn ngoài đường tròn (đường đối cực của $P$ đối với đường tròn $(O, R)$).
  5. Tích hợp trực tiếp hai chế độ này vào `\GeoSolve` cho phép ủy quyền xử lý đồng nhất giữa `\GeoLine` và `\GeoSolve`.
- **Điểm neo chính xác**: Dòng `5120–5390`, `6160–6180`, `7550–7560` và `10470–10500` trong `fastgeo.sty`.

## Bước 2.5: Tiếp tuyến chung của 2 Đường tròn (`common-tangent`), Bài toán Bướm (`butterfly-chord`), Dây cung có độ dài cho trước (`chord-of-length`) trong `\GeoLine` (Khắc phục Mục `2.2.5`, `2.2.6`, `2.2.8`) - [x] **ĐÃ HOÀN THÀNH & KIỂM THỬ XÁC NHẬN**
- **Trạng thái**: Đã tích hợp trọn vẹn 3 thuật toán giải tích tường minh cho `type = common-tangent`, `type = chord-of-length`, và `type = butterfly-chord` trong `\GeoLine` (và ủy quyền từ `\GeoSolve`). Đã khắc phục triệt để lỗi clobbering biến `\l__fastgeo_ptone_*` / `\l__fastgeo_pttwo_*` trong Line-Circle intersector và chuẩn hóa định danh biến expl3 (loại bỏ chữ số trong tên biến nội bộ). Đã kiểm thử `pdflatex` thành công 100% với 0 Warning / 0 Error.
- **Công thức đại số tường minh**:
  1. **`type = common-tangent`, `circles = {C1, C2}`, `branch = external-1 | external-2 | internal-1 | internal-2`, `contacts = {T1, T2}` (Mục `2.2.5`)**:
     - Gọi $O_1(x_1, y_1), R_1$ và $O_2(x_2, y_2), R_2$, $\vec{d} = O_2 - O_1$, $D = \|\vec{d}\|$, $\vec{u} = \vec{d}/D$, $\vec{v} = (-u_y, u_x)$.
     - Với tiếp tuyến ngoài (`external-1`, `external-2`): đặt $\Delta R = R_1 - R_2$; với tiếp tuyến trong (`internal-1`, `internal-2`): đặt $\Delta R = R_1 + R_2$.
     - Nếu $D < |\Delta R|$: phát cảnh báo `degenerate` (không tồn tại tiếp tuyến chung thực).
     - Ngược lại: $\cos\alpha = \frac{\Delta R}{D}$, $\sin\alpha = \sqrt{1 - \cos^2\alpha}$.
     - Pháp tuyến đơn vị của tiếp tuyến: $\vec{n} = \cos\alpha \cdot \vec{u} \pm \sin\alpha \cdot \vec{v}$ (`+` cho nhánh 1, `-` cho nhánh 2).
     - Tiếp điểm trên $(O_1)$: $T_1 = O_1 + R_1 \vec{n}$. Tiếp điểm trên $(O_2)$: $T_2 = O_2 + R_2 \vec{n}$ (nhánh ngoài) hoặc $T_2 = O_2 - R_2 \vec{n}$ (nhánh trong).
     - Phương trình tiếp tuyến: $n_x x + n_y y - (n_x x_{T_1} + n_y y_{T_1}) = 0$.
  2. **`type = chord-of-length`, `circle = C`, `length = L` (Mục `2.2.6`)**:
     - Hỗ trợ đầy đủ 4 chế độ định vị: qua điểm `point = P` (tiếp tuyến với đường tròn đồng tâm bán kính $h = \sqrt{R^2 - (L/2)^2}$), theo góc `angle = \theta`, song song `parallel-to = L_0`, hoặc nhận `midpoint = M` làm trung điểm.
     - Tự động xuất cặp mút dây cung qua `endpoints = {A, B}` (hoặc `intersections = {A, B}`) và trung điểm qua `midpoint = M`.
  3. **`type = butterfly-chord` (Mục `2.2.8`)**:
     - Cho đường tròn `circle = C`, dây cung cơ sở qua trung điểm $M$ (`midpoint = M`), hai dây cung qua $M$ cắt $(C)$ tại $(P_1, Q_1)$ và $(P_2, Q_2)$ (chỉ định qua `chords = {L1, L2}` hoặc 4 điểm). Dựng hai đường thẳng $P_1 Q_2$ và $P_2 Q_1$ cắt dây cung cơ sở tại $X$ và $Y$ đối xứng nhau qua $M$ ($MX = MY$). Lưu đường thẳng cơ sở vào `id` và xuất cặp điểm đối xứng qua `intersections = {X, Y}`.

## Bước 2.6: Chùm đường tròn Đồng trục (`coaxial`, `poncelet-points`), Đường tròn Trực giao (`orthogonal`), Đường tròn Spieker & Brocard trong `\GeoCircle`, Conic qua 5 điểm & Cung chứa góc (Khắc phục Mục `2.1.10`, `2.1.14`, `2.2.3`, `2.2.7`, `2.2.9`, `2.2.10`, `2.2.11`, `2.2.12`) - [x] **ĐÃ HOÀN THÀNH & KIỂM THỬ XÁC NHẬN**
- **Trạng thái**: Đã cài đặt hoàn chỉnh cả 4 nhóm tính năng trong `fastgeo.sty`:
  1. `\GeoCircle`:
     - `type = spieker, in = <tri>`: tâm Spieker `<tri>_spieker`, bán kính $r/2$.
     - `type = brocard, in = <tri>`: tâm trung điểm của circumcenter và symmedian, đường kính $OK$.
     - `type = coaxial, circles = {C1, C2}`: hỗ trợ `through = P` (tự giải $\lambda$) hoặc `lambda = k`, có bọc an toàn tránh trường hợp bán kính ảo $R^2 < 0$.
     - `type = orthogonal`: hỗ trợ `center = P, to = C` hoặc `circles = {C1, C2}, center-on = L` (tâm là giao của trục đẳng phương $\Delta(C_1, C_2)$ với đường thẳng $L$).
  2. `\GeoPoint`:
     - `type = poncelet, circles = {C1, C2}, which = 1 | 2`: tính chính xác hai điểm giới hạn Poncelet trên đường nối tâm $O_1 O_2$.
  3. `\GeoConic`:
     - `five-points = {P1, P2, P3, P4, P5}`: mở rộng chùm conic suy biến $(L_{12} \cdot L_{34}) + \lambda (L_{13} \cdot L_{24}) = 0$, tính chính xác 6 hệ số $A, B, C, D, E, F$ không cần giải hệ ma trận $5\times 5$.
  4. `\GeoArc`:
     - `chord = {A, B}, inscribed-angle = \alpha, side = left | right`: tính chính xác tâm, bán kính $R = \frac{\|AB\|}{2\sin\alpha}$, khoảng cách $h = \frac{\|AB\|}{2\tan\alpha}$, góc bắt đầu và góc kết thúc của cung chứa góc.
  - **Kiểm thử xác nhận**: Đã biên dịch tài liệu kiểm thử qua `pdflatex` với 0 Warning, 0 Error, sinh file PDF hoàn chỉnh và các giá trị hình học khớp 100% với lý thuyết.
- **Điểm neo chính xác**:
  - Dùng `read_file` đọc dòng `6215–6320` (khối `\str_case:VnTF \l__fastgeo_sp_type_tl` của `\GeoCircle`) và `9765–9860` (`\GeoConic`), `10247–10320` (`\GeoArc`).
- **Hành động**:
  1. Tại `L6318` trong `\GeoCircle`, bổ sung các nhánh `type`:
     - `{spieker}` (Đường tròn nội tiếp tam giác trung bình của `in = <tri>`, tâm là trung điểm đoạn nối tâm nội tiếp của tam giác trung bình, bán kính $r/2$ — Mục `2.1.10`).
     - `{brocard}` (Đường tròn đường kính $OK$ với $O$ là `<in>_circumcenter` và $K$ là `<in>_symmedian` — Mục `2.1.14`).
     - `{coaxial}` (Đường tròn thuộc chùm tạo bởi `circles = {C1, C2}` đi qua điểm `through = P` hoặc có tham số `lambda = k` — Mục `2.2.7`):
       - Phương tích đến $C_i$: $\mathcal{P}_i(x,y) = (x - x_i)^2 + (y - y_i)^2 - R_i^2$.
       - Nếu cho `through = P`: $\lambda = -\frac{\mathcal{P}_1(x_P, y_P)}{\mathcal{P}_2(x_P, y_P)}$.
       - Tâm đường tròn chùm: $O_\lambda = \frac{O_1 + \lambda O_2}{1 + \lambda}$, bán kính $R_\lambda = \sqrt{\|O_\lambda\|^2 - \frac{\|O_1\|^2 - R_1^2 + \lambda(\|O_2\|^2 - R_2^2)}{1 + \lambda}}$.
     - `{orthogonal}` (Đường tròn có tâm `center = P` trực giao với `to = C`, bán kính $R = \sqrt{\|PO\|^2 - R_C^2}$; hoặc trực giao với 2 đường tròn `circles = {C1, C2}` có tâm nằm trên `center-on = L` — giao của trục đẳng phương với $L$ — Mục `2.2.9`).
  2. Tại `\GeoPoint` (`L3225`), thêm `type = poncelet` (`circles = {C1, C2}`, `which = 1 | 2` — hai điểm giới hạn Poncelet $L_1, L_2$ là giao điểm của đường nối tâm $O_1 O_2$ với đường tròn đường kính trực giao trên trục đẳng phương, khoảng cách từ hình chiếu $H$ của $O_1$ trên trục đẳng phương là $\pm\sqrt{d(O_1, H)^2 - R_1^2}$).
  3. Tại `\GeoConic` (`L9800`), thêm chế độ `five-points = {P1, P2, P3, P4, P5}` (Mục `2.2.10`): sử dụng chùm conic $\mathcal{C}_\lambda = (L_{12} \cdot L_{34}) + \lambda (L_{13} \cdot L_{24}) = 0$ thế tọa độ $P_5$ để tìm $\lambda$ chỉ bằng phép nhân cộng đa thức bậc hai, hoàn toàn tránh khử Gauss $5\times 5$!
  4. Tại `\GeoArc` (`L10260`), thêm chế độ `chord = {A, B}, inscribed-angle = \alpha, side = left | right` (Mục `2.2.12` — Cung chứa góc $\alpha$ dựng trên đoạn $AB$).

---

# PHA 3: HÌNH HỌC OLYMPIC NÂNG CAO, BIẾN HÌNH & XẠ ẢNH (TRỤC II — NHÓM 2.3 & 2.4)

## [x] **ĐÃ HOÀN THÀNH & KIỂM THỬ XÁC NHẬN** Bước 3.1: Các Điểm đặc biệt Kimhling & Tam giác Napoleon trong `\GeoTriangle` và `\GeoPoint` (Khắc phục Mục `2.3.1`, `2.3.2`, `2.3.7`, `2.3.8`, `2.3.10`, `2.3.14`)
- **Điểm neo chính xác**:
  - Khối cuối `\GeoTriangle` (`L4688`), khối `\str_case:VnF \l__fastgeo_tri_type_tl` (`L4015`), và khối `\GeoPoint` (`L3225`).
- **Công thức Barycentric tường minh (dùng sẵn $a, b, c, a^2, b^2, c^2, S$ của `\GeoTriangle`)**:
  - Đặt $S_A = \frac{b^2+c^2-a^2}{2},\; S_B = \frac{c^2+a^2-b^2}{2},\; S_C = \frac{a^2+b^2-c^2}{2}$ và $R = \frac{abc}{4S}$.
  1. **Điểm Fermat-Torricelli thứ nhất `fermat1` (`X13`, `F1`) và thứ hai `fermat2` (`X14`, `F2`)** (Mục `2.3.1`):
     - $F_1$: $w_A = \frac{1}{S_A + \sqrt{3}\cdot 2S},\; w_B = \frac{1}{S_B + \sqrt{3}\cdot 2S},\; w_C = \frac{1}{S_C + \sqrt{3}\cdot 2S}$ (tương đương nhân chéo khử mẫu: $w_A = (S_B + 2\sqrt{3}S)(S_C + 2\sqrt{3}S)$).
     - $F_2$: thay $+\sqrt{3}$ bằng $-\sqrt{3}$: $w_A = (S_B - 2\sqrt{3}S)(S_C - 2\sqrt{3}S)$.
  2. **Tam giác Napoleon ngoài (`type = napoleon-outer`) và trong (`type = napoleon-inner`)** (Mục `2.3.1`):
     - Đỉnh $N_a$ của tam giác đều dựng trên cạnh $BC$:
       $N_a = \frac{B + C}{2} \pm \frac{1}{2\sqrt{3}} ( -(y_C - y_B), x_C - x_B )$ (chọn dấu sao cho cùng phía hoặc khác phía với $A$ qua $BC$).
  3. **Điểm Kosnita `kosnita` (`X54`, `Ko`) — Liên hợp đẳng giác của tâm Chín điểm $N_9$** (Mục `2.3.2`):
     - Trọng số tỉ cự của $N_9$ là $n_A = a^2(b^2+c^2) - (b^2-c^2)^2$. Do đó Kosnita (liên hợp đẳng giác của $N_9$) có trọng số tỉ cự:
       $w_A = \frac{a^2}{n_A},\; w_B = \frac{b^2}{n_B},\; w_C = \frac{c^2}{n_C}$.
  4. **Điểm Musselman `musselman` (Ảnh phản xạ của Kosnita qua tâm ngoại tiếp $O$)** (Mục `2.3.2`):
     - $M_{us} = 2 O - K_o$.
  5. **Điểm Schiffler `schiffler` (`X21`, `Sc` — Đồng quy của 4 đường thẳng Euler $IBC, ICA, IAB, ABC$)** (Mục `2.3.7`):
     - Trọng số tỉ cự tường minh:
       $w_A = \frac{a(b+c-a)}{b+c} (b^2+c^2-a^2),\; w_B = \frac{b(c+a-b)}{c+a} (c^2+a^2-b^2),\; w_C = \frac{c(a+b-c)}{a+b} (a^2+b^2-c^2)$.
  6. **Điểm Feuerbach `feuerbach` (`X11`, `Fe`) và 3 điểm tiếp xúc bàng tiếp $Fe_a, Fe_b, Fe_c$ với đường tròn Euler** (Mục `2.3.8`):
     - Trọng số tỉ cự của $Fe$: $w_A = (b-c)^2 (b+c-a),\; w_B = (c-a)^2 (c+a-b),\; w_C = (a-b)^2 (a+b-c)$.
     - Với $Fe_a$: đổi $a \to -a$: $w_A = (b-c)^2 (b+c+a),\; w_B = (c+a)^2 (c-a-b),\; w_C = (a+b)^2 (a-b-c)$.
  7. **Tâm Taylor `taylor` (`X389`) & Đường tròn Taylor (`type = taylor` trong `\GeoCircle`)** (Mục `2.3.10`):
     - Hạ hình chiếu của $H_a$ lên $AB, AC$, của $H_b$ lên $BC, BA$, của $H_c$ lên $CA, CB$; đường tròn ngoại tiếp 3 điểm hình chiếu này là đường tròn Taylor.
  8. **Tam giác Johnson & Điểm Johnson (`type = johnson`)** (Mục `2.3.14`):
     - Với 3 đường tròn cùng bán kính $R$ đi qua điểm chung $H$ có tâm $O_1, O_2, O_3$, giao điểm thứ hai $A = O_2 + O_3 - H$, $B = O_3 + O_1 - H$, $C = O_1 + O_2 - H$, tâm đường tròn đi qua $A, B, C$ là $J = O_1 + O_2 + O_3 - 2H$.

## [x] **ĐÃ HOÀN THÀNH & KIỂM THỬ XÁC NHẬN** Bước 3.2: Đường thẳng Lemoine, Đường thẳng Newton của tứ giác & Cực trực giao (Orthopole) trong `\GeoLine` và `\GeoPoint` (Khắc phục Mục `2.3.3`, `2.3.5`, `2.3.11`, `2.3.12`)
- **Điểm neo chính xác**:
  - Khối `\GeoLine` (`L5474`) và `\GeoPoint` (`L3225`).
- **Công thức đại số tường minh**:
  1. **Trục Lemoine (`type = lemoine-axis`, `in = ABC` trong `\GeoLine` — Mục `2.3.3`)**:
     - Là đường đối cực tam tuyến của điểm Lemoine $K(a^2:b^2:c^2)$, tức đi qua giao điểm của tiếp tuyến tại $A$ với $BC$ và tiếp tuyến tại $B$ với $CA$. Trong tọa độ tỉ cự, hai điểm trên trục Lemoine là:
       $L_a = (0 : b^2 : -c^2) = \frac{b^2 B - c^2 C}{b^2 - c^2}$ và $L_b = (-a^2 : 0 : c^2) = \frac{c^2 C - a^2 A}{c^2 - a^2}$.
  2. **Đường thẳng Newton-Gauss của tứ giác toàn phần (`type = newton`, `vertices = {A, B, C, D}` trong `\GeoLine` — Mục `2.3.5`)**:
     - Trung điểm hai đường chéo: $M_1 = \frac{A+C}{2}$, $M_2 = \frac{B+D}{2}$. Đường thẳng Newton đi qua $M_1$ và $M_2$ (nếu $E = AB \cap CD, F = AD \cap BC$ thì $M_3 = \frac{E+F}{2}$ cũng thẳng hàng trên đường này!).
     - Trong `\GeoPoint`, thêm `type = miquel` (`vertices = {A, B, C, D}`) là giao điểm (khác $E$) của hai đường tròn ngoại tiếp $(EAD)$ và $(EBC)$!
  3. **Cực trực giao (`type = orthopole`, `line = d, in = ABC` trong `\GeoPoint` — Mục `2.3.11`)**:
     - Chiếu $A, B, C$ vuông góc lên đường thẳng $d$ được $A', B', C'$. Dựng đường thẳng $d_A$ qua $A'$ vuông góc với $BC$ và $d_B$ qua $B'$ vuông góc với $CA$. Giao điểm $d_A \cap d_B$ chính là cực trực giao (Orthopole) của $d$ đối với $\triangle ABC$.
  4. **Đường tròn Droz-Farny (`type = droz-farny` trong `\GeoLine` / `\GeoCircle` — Mục `2.3.12`)**:
     - Hai đường thẳng vuông góc qua trực tâm $H$ cắt các cạnh tại $(X_a, X_b, X_c)$ và $(Y_a, Y_b, Y_c)$; các trung điểm $M_a = \frac{X_a+Y_a}{2}, M_b = \frac{X_b+Y_b}{2}, M_c = \frac{X_c+Y_c}{2}$ thẳng hàng trên đường thẳng Droz-Farny.

## [x] **ĐÃ HOÀN THÀNH & KIỂM THỬ XÁC NHẬN** Bước 3.3: Lục điểm Terquem (Tam tuyến cắt Đường tròn), Đường tròn Mixtilinear Bàng tiếp & Đường tròn Hagge (Khắc phục Mục `2.3.4`, `2.3.6`, `2.3.9`, `2.3.13`)
- **Điểm neo chính xác**:
  - `\GeoCircle` (`L6318`) và `\GeoSolve` (`L9750`).
- **Công thức đại số tường minh**:
  1. **Giải bài toán Lục điểm Đồng viên Terquem (`type = terquem-circle`, `in = ABC`, `cevian-lines = {d1, d2, d3}` hoặc `cevian-point = P` trong `\GeoSolve` — Mục `2.3.6`)**:
     - Cho 3 chân Cevian $D \in BC, E \in CA, F \in AB$ của điểm $P$. Theo định lý Terquem, đường tròn $(DEF)$ cắt lại $BC, CA, AB$ tại $D', E', F'$ (cũng là chân Cevian của điểm liên hợp xiclo-cevian của $P$).
     - Tâm đường tròn $(DEF)$ là $O_{DEF}$; hình chiếu của $O_{DEF}$ lên $BC$ là $M_a \implies D' = 2 M_a - D$, tương tự $E' = 2 M_b - E$, $F' = 2 M_c - F$!
  2. **Đường tròn Mixtilinear Bàng tiếp (`type = ex-mixtilinear`, `in = ABC, vertex = A` trong `\GeoCircle` — Mục `2.3.4`)**:
     - Trong `\__fastgeo_solve_mixtilinear_circle:` (`L9355`), hiện đã tính bán kính Mixtilinear nội tiếp $R_A = \frac{r}{\cos^2(A/2)}$. Với Mixtilinear bàng tiếp góc $A$ (tiếp xúc ngoài với $(O)$ và hai tia $AB, AC$), chỉ cần thay bán kính nội tiếp $r$ bằng bán kính bàng tiếp $r_a$:
       $R_{ex, A} = \frac{r_a}{\cos^2(A/2)}$, tâm nằm trên tia phân giác trong góc $A$ cách $A$ một đoạn $\frac{R_{ex,A}}{\sin(A/2)}$!
  3. **Đường tròn Hagge (`type = hagge`, `in = ABC, point = P` trong `\GeoCircle` — Mục `2.3.13`)**:
     - Cho điểm $P$, các tia $AP, BP, CP$ cắt lại $(O)$ tại $A_1, B_1, C_1$. Lấy đối xứng của $A_1, B_1, C_1$ qua $BC, CA, AB$ được $A_2, B_2, C_2$. Đường tròn đi qua $A_2, B_2, C_2$ (luôn đi qua trực tâm $H$) là đường tròn Hagge của $P$.

## [x] **ĐÃ HOÀN THÀNH & KIỂM THỬ XÁC NHẬN** Bước 3.4: Liên hợp Điều hòa, Cực - Đối cực Conic Tổng quát, Trục Desargues & Đường thẳng Pascal / Pappus (Khắc phục Mục `2.4.1`, `2.4.2`, `2.4.3`, `2.4.4`, `2.4.5`)
- **Điểm neo chính xác**:
  - `\GeoPoint` (`L3225`) và `\GeoLine` (`L5474`).
- **Công thức đại số tường minh**:
  1. **Điểm liên hợp điều hòa (`type = harmonic`, `of = {A, B, C}` trong `\GeoPoint` — Mục `2.4.1`)**:
     - Cho 3 điểm thẳng hàng $A, B, C$, tìm $D$ sao cho $(A, B; C, D) = -1$, tức $\frac{\overline{CA}}{\overline{CB}} = -\frac{\overline{DA}}{\overline{DB}}$:
     - Gọi $\vec{u} = B - A$, tham số có hướng của $C$ trên $AB$ là $\lambda = \frac{(C - A) \cdot \vec{u}}{\|\vec{u}\|^2}$ (tức $C = (1 - \lambda)A + \lambda B$, nên $\frac{\overline{CA}}{\overline{CB}} = \frac{-\lambda}{1-\lambda}$).
     - Điểm $D$ liên hợp điều hòa có tham số $\mu = \frac{\lambda}{2\lambda - 1}$ (bảo vệ suy biến khi $\lambda = \frac{1}{2}$, tức $C$ là trung điểm $AB$ thì $D$ ở vô cực):
       $$D = \frac{(1 - \lambda) A + \lambda B}{1 - 2\lambda} \quad \text{(hoặc } D = (1 - \mu)A + \mu B \text{ với } \mu = \frac{\lambda}{2\lambda - 1}\text{)}$$
     - Kiểm tra nhanh: nếu $C = (1-\lambda)A + \lambda B$, thì $\frac{\overline{CA}}{\overline{CB}} = \frac{\lambda}{\lambda - 1}$. Để $\frac{\overline{DA}}{\overline{DB}} = -\frac{\lambda}{\lambda - 1}$, đặt $D = (1-\mu)A + \mu B \implies \frac{\mu}{\mu - 1} = -\frac{\lambda}{\lambda - 1} \implies \mu(\lambda - 1) = -\lambda(\mu - 1) \implies \mu(2\lambda - 1) = \lambda \implies \mu = \frac{\lambda}{2\lambda - 1}$. Công thức cực kỳ gọn!
  2. **Trục thấu xạ Desargues (`type = desargues-axis`, `triangles = {T1, T2}`, `center-out = S` trong `\GeoLine` — Mục `2.4.4`)**:
     - Thực tế trong `\GeoSolve` (`L9115`), nhánh `{perspective-triangles}` (`\__fastgeo_solve_perspective_tri:`) **đã được cài đặt sẵn**! Chỉ cần thêm wrapper `{desargues-axis}` trong `\GeoLine` (`L5474`) gọi thẳng `\__fastgeo_solve_perspective_tri:`!
  3. **Đường thẳng Pascal & Pappus (`type = pascal` / `type = pappus`, `points = {P1, P2, P3, P4, P5, P6}`, `intersections = {X, Y, Z}` trong `\GeoLine` — Mục `2.4.5`)**:
     - Giao điểm các cặp cạnh đối: $X = P_1 P_2 \cap P_4 P_5$, $Y = P_2 P_3 \cap P_5 P_6$, $Z = P_3 P_4 \cap P_6 P_1$ (dùng `\__fastgeo_cramer_twod:nnnnnnNN`). Đường thẳng đi qua $X$ và $Y$ là đường thẳng Pascal/Pappus; nếu có `intersections = {X, Y, Z}` thì lưu luôn 3 điểm $X, Y, Z$!


- **Kết quả Kiểm thử & Xác nhận Thực nghiệm (pdflatex -interaction=nonstopmode)**:
  - **Điểm liên hợp điều hòa (`\GeoHarmonicConjugate`, `\GeoHarmonicPoint`, `\GeoPoint{ type = harmonic }`)**:
    - Kiểm thử $A(0,0), B(6,0), C(4,0) \implies \lambda = 2/3, \mu = 2 \implies D(12, 0)$.
    - Cả hai cú pháp `base = {A, B}, point = C` và `of = {A, B, C}` đều cho kết quả $D = (12, 0)$, tỉ số kép $(A, B; C, D) = -1$ chuẩn xác.
  - **Trục thấu xạ Desargues (`\GeoDesarguesAxis`, `\GeoLine{ type = desargues-axis }`)**:
    - Hai tam giác $T_1(A_1, B_1, C_1)$ và $T_2(A_2, B_2, C_2)$ thấu xạ từ tâm $S(0, 3)$.
    - Giao điểm các cặp cạnh tương ứng $X = (-3, 6), Y = (9, 18), Z = (-7, 2)$ thẳng hàng tuyệt đối trên trục $y - x = 9$ (sai số cộng tuyến tính $0$).
    - Tâm thấu xạ xuất ra qua `center-out = S_des` đạt đúng $S(0, 3)$.
  - **Đường thẳng Pascal & Pappus (`\GeoPascalLine`, `\GeoPappusLine`, `\GeoLine{ type = pascal / pappus }`)**:
    - Pascal: 6 điểm trên đường tròn $x^2 + y^2 = 25$ cho 3 giao điểm cạnh đối $X(-7, 24), Y(18, -1), Z(8, 9)$ cùng nằm trên đường thẳng $x + y = 17$ (sai số $0$).
    - Pappus: 6 điểm trên 2 đường song song cho 3 giao điểm chéo $X(2, 3), Y(5.25, 2.25), Z(3.857, 2.571)$ thẳng hàng tuyệt đối (sai số $\approx 4.44 \times 10^{-16}$).
  - **Cực & Đối cực (`\GeoPolarLine`, `\GeoPolePoint`)**:
    - Đường đối cực của $P(10, 0)$ qua đường tròn $(O, 5)$ là $10x - 25 = 0 \iff x = 2.5$.
    - Cực của đường thẳng $10x - 25 = 0$ tái tạo chuẩn xác điểm $P(10, 0)$.
  - **Biên dịch**: Đạt **0 Warning, 0 Error**.
## [x] **ĐÃ HOÀN THÀNH & KIỂM THỬ XÁC NHẬN** Bước 3.5: Tâm vị tự trong/ngoài của 2 Đường tròn, Trục vị tự Monge, Hợp thành Biến hình & Nghịch đảo Tổng quát (Khắc phục Mục `2.4.6`, `2.4.7`, `2.4.8`, `2.4.9`, `2.4.10`, `2.4.11`, `2.4.12`, `2.4.13`)
- **Điểm neo chính xác**:
  - `\GeoPoint` (`L3225`), `\GeoLine` (`L5474`), bổ sung các solver và wrappers vào `fastgeo.sty`.
- **Công thức đại số tường minh**:
  1. **Tâm vị tự ngoài & trong (`type = homothety-center`, `circles = {C1, C2}`, `branch = external | internal` trong `\GeoPoint` — Mục `2.4.6`)**:
     - Tâm vị tự ngoài (bảo vệ khi $|R_1 - R_2| < 10^{-11}$):
       $$S_{ext} = \frac{R_1 O_2 - R_2 O_1}{R_1 - R_2}$$
     - Tâm vị tự trong:
       $$S_{int} = \frac{R_1 O_2 + R_2 O_1}{R_1 + R_2}$$
  2. **Trục vị tự Monge của 3 đường tròn (`type = monge-line`, `circles = {C1, C2, C3}`, `branch = external | EII | IEI | IIE` trong `\GeoLine` — Mục `2.4.6`)**:
     - Tính 3 tâm vị tự tương ứng của 3 cặp $(C_1, C_2)$, $(C_2, C_3)$, $(C_3, C_1)$ rồi dựng đường thẳng nối các điểm thẳng hàng theo định lý Monge-D'Alembert; lưu các điểm qua `intersections = {S12, S23, S31}`.
  3. **Đối xứng trượt (`type = glide-reflection`, `point = P, axis = d, vector = {vx, vy}` trong `\GeoPoint` — Mục `2.4.8`)**:
     - Lấy đối xứng của $P$ qua $d$ bằng `\__fastgeo_project_point_onto:nn` rồi lấy $P' = 2H - P$, sau đó cộng thêm hình chiếu của vector $(v_x, v_y)$ lên phương chỉ phương của $d$.
  4. **Tâm đồng dạng thuận / Tâm vị tự quay (`type = spiral-center` / `similarity-center`, `segment1 = {A, B}, segment2 = {C, D}` trong `\GeoPoint` — Mục `2.4.7`)**:
     - Áp dụng công thức số phức $S = \frac{B \cdot C - A \cdot D}{(B - A) - (D - C)}$.
  5. **Điểm chia đoạn thẳng theo tỉ số (`type = divide-segment`, `from = A, to = B, ratio = k` trong `\GeoPoint` — Mục `2.4.10`)**:
     - Thỏa mãn $\vec{MA} = k \vec{MB} \implies M = \frac{A - kB}{1 - k}$.
  6. **Các wrapper commands chuẩn hóa**:
     - `\GeoHomothetyCenter`, `\GeoHomotheticCenter`, `\GeoMongeLine`, `\GeoGlideReflection`, `\GeoSpiralCenter`, `\GeoSimilarityCenter`, `\GeoDivideSegment`, `\GeoTranslation`, `\GeoPointReflection`, `\GeoHomothety`.
- **Kết quả kiểm thử thực tế**:
  - **Tâm vị tự 2 đường tròn**: $C_1(O_1(0, 0), R_1=2)$, $C_2(O_2(6, 0), R_2=4) \implies S_{ext} = (-6, 0), S_{int} = (2, 0)$.
  - **Trục Monge 3 đường tròn**: $C_1(0, 0, r=2), C_2(6, 0, r=4), C_3(0, 8, r=6) \implies S_{12} = (-6, 0), S_{23} = (18, -16), S_{31} = (0, -4)$, đường thẳng trục Monge: $16x + 24y + 96 = 0 \iff 2x + 3y + 12 = 0$.
  - **Đối xứng trượt**: $P(1, 2)$ qua trục $y=0$ với vector $\{3, 5\} \implies (4, -2)$.
  - **Tâm vị tự quay (Spiral Center)**: Đoạn $AB: (3, 3) \to (2, 4)$ biến thành $CD: (2, 5) \to (0, 3) \implies S = (2, 3)$.
  - **Điểm chia đoạn thẳng**: $A(0, 0), B(6, 0), k = -2 \implies M = (4, 0)$.
  - **Biến hình cơ bản (Translation, Reflection, Homothety)**: Hoạt động chính xác tuyệt đối.
  - **Biên dịch**: Đạt **0 Warning, 0 Error**.

---

# PHA 4: ĐO ĐẠC, HỆ PHƯƠNG TÍCH, TỌA ĐỘ TỈ CỰ & BỘ VỊ TỪ KIỂM CHỨNG (TRỤC III)

## [x] **ĐÃ HOÀN THÀNH & KIỂM THỬ XÁC NHẬN** Bước 4.1: Công thức Diện tích Đa giác Lồi/Lõm Gauss (Shoelace) & Phương tích - Tâm Đẳng phương trong `\GeoSolve` (Khắc phục Mục `3.1.1`, `3.1.2`, `3.1.3`)
- **Điểm neo chính xác**:
  - `\GeoSolve` (`polygon-area`, `area`, `power`, `tangent-length`, `radical-center`), `\GeoPoint` (`radical-center`), `\GeoLine` (`radical-axis`).
- **Hiện trạng & Khắc phục**:
  - Đã triển khai solver `\__fastgeo_solve_polygon_area:` hỗ trợ tính diện tích đa giác $n$ đỉnh qua công thức Shoelace Gauss:
    1. Hỗ trợ khóa `signed = true | false` (nếu `signed = true`, giữ nguyên dấu đại số $\frac{1}{2}\sum (x_i y_{i+1} - x_{i+1} y_i)$; nếu `signed = false`, lấy trị tuyệt đối).
    2. Bổ sung `type = power` và `type = tangent-length` (`point = P, circle = C, out = P_val, tangent-length = L_tan` — Mục `3.1.2`):
       $$\mathcal{P}_{P/(C)} = (x_P - x_C)^2 + (y_P - y_C)^2 - R_C^2, \qquad L_{tan} = \sqrt{\max(0, \mathcal{P}_{P/(C)})}$$
    3. Bổ sung `type = radical-center` (`circles = {C1, C2, C3}, out = R_pt, orthogonal-circle = C_orth` trong `\GeoSolve` và `\GeoPoint` — Mục `3.1.3`):
       - Trục đẳng phương $C_1, C_2$: $2(x_2 - x_1)x + 2(y_2 - y_1)y + (x_1^2 + y_1^2 - R_1^2 - x_2^2 - y_2^2 + R_2^2) = 0$.
       - Trục đẳng phương $C_2, C_3$: tương tự.
       - Giao của hai trục đẳng phương giải bằng Cramer 2x2 ra tâm đẳng phương $R_{pt}$; nếu truyền `orthogonal-circle = C_orth` và $\mathcal{P}_{R_{pt}/(C_1)} > 0$, tự động lưu đường tròn trực giao tâm $R_{pt}$ bán kính $\sqrt{\mathcal{P}_{R_{pt}/(C_1)}}$.
    4. Cung cấp bộ Wrapper Commands đầy đủ:
       - `\GeoPolygonArea`: Tính diện tích đa giác lồi/lõm.
       - `\GeoPower`: Phương tích điểm đối với đường tròn.
       - `\GeoTangentLength`: Độ dài đoạn tiếp tuyến từ điểm đến đường tròn.
       - `\GeoRadicalCenter`: Tâm đẳng phương của 3 đường tròn và đường tròn trực giao.
       - `\GeoRadicalAxis`: Trục đẳng phương của 2 đường tròn.
- **Kết quả kiểm thử thực tế**:
  - **Diện tích ngũ giác** $A(0, 0), B(4, 0), C(4, 3), D(2, 5), E(0, 3)$:
    - Unsigned: $16$.
    - Signed CCW: $16$.
    - Signed CW: $-16$.
    - Qua `\GeoSolve{type=area, points=...}`: $16$.
  - **Phương tích & Độ dài tiếp tuyến** đối với đường tròn $(O(0, 0), R=5)$:
    - Điểm ngoài $P(13, 0)$: $\mathcal{P} = 144, L_{tan} = 12$.
    - Điểm trong $Q(3, 0)$: $\mathcal{P} = -16, L_{tan} = 0$.
  - **Trục & Tâm đẳng phương**:
    - Trục đẳng phương $(C_1, C_2)$: $12x - 24 = 0 \iff x = 2$.
    - Tâm đẳng phương 3 đường tròn: $R_{pt} = (2, 2)$.
    - Đường tròn trực giao: tâm $(2, 2)$, bán kính $R = 2$.
  - **Biên dịch**: Đạt **0 Warning, 0 Error**.

## [x] **ĐÃ HOÀN THÀNH & KIỂM THỬ XÁC NHẬN** Bước 4.2: Nhập/Xuất Tọa độ Tỉ cự (`barycentric`) & Tam tuyến (`trilinear`) hai chiều (Khắc phục Mục `3.2.1`, `3.2.2`)
- **Trạng thái**: Đã bổ sung thành công hệ tọa độ tỉ cự (`barycentric`) và tam tuyến (`trilinear`) hai chiều vào `\GeoPoint`, `\GeoSolve` và các lệnh wrapper `\GeoPointBarycentric`, `\GeoPointTrilinear`, `\GeoToBarycentric`. Biên dịch LaTeX kiểm thử xác nhận 100% với 0 Warning, 0 Error.
- **Chi tiết triển khai**:
  1. Trong `\GeoTriangle`: Lưu các đỉnh tham chiếu `A`, `B`, `C` vào metadata property của tam giác `<tri_id>`.
  2. Trong `\__fastgeo_pt_resolve_triangle_vertices:`: Phân giải linh hoạt các đỉnh tham chiếu từ `in = {A, B, C}`, `in = <tri_id>` (đọc qua property `A, B, C` hoặc `<tri_id>_A, _B, _C`), hoặc chuỗi 3 ký tự `in = ABC`.
  3. Trong `\GeoPoint`:
     - Thêm `barycentric = {u, v, w}` và auto-dispatch khi `type = pos` (mặc định).
     - Thêm `trilinear = {alpha, beta, gamma}`: tự động chuyển đổi sang trọng số tỉ cự $u = a\alpha, v = b\beta, w = c\gamma$ với độ dài các cạnh $a = BC, b = CA, c = AB$.
     - Tính tọa độ Descartes có chuẩn hóa trọng số $\sum = u + v + w \neq 0$ (phát hiện suy biến nếu $\sum = 0$).
  4. Trong `\GeoSolve`:
     - Thêm solver `type = barycentric-coords` (và alias `type = barycentric`).
     - Nhận `point = P`, `in = <tri_id>` hoặc `{A, B, C}`.
     - Tính $u = \frac{\det(\vec{PB}, \vec{PC})}{\det(\vec{AB}, \vec{AC})}$, $v = \frac{\det(\vec{PC}, \vec{PA})}{\det(\vec{AB}, \vec{AC})}$, $w = 1 - u - v$.
     - Hỗ trợ xuất ra cả clist 3 biến (`out = {u, v, w}` / `into = {u, v, w}`) hoặc 1 định danh (`out = res` $\implies res_u, res_v, res_w$ và properties `u, v, w`).
  5. Wrapper Commands: Cung cấp `\GeoPointBarycentric`, `\GeoPointTrilinear`, `\GeoToBarycentric`.

## [x] **ĐÃ HOÀN THÀNH & KIỂM THỬ XÁC NHẬN** Bước 4.3: Bộ 6 Vị từ Logic Kiểm chứng Hình học (`\GeoIf...`) & Bộ Quét Tham số (`\GeoSweep`) (Khắc phục Mục `3.3.1`, `3.3.2`, `3.4.1`, `3.4.2`)
- **Trạng thái**: Đã bổ sung thành công toàn bộ 6 vị từ kiểm chứng điều kiện hình học (`\GeoIfCollinear`, `\GeoIfConcyclic`, `\GeoIfConcurrent`, `\GeoIfParallel`, `\GeoIfPerpendicular`, `\GeoIfTangent`) cùng lệnh quét quỹ tích tham số `\GeoSweep`. Biên dịch LaTeX kiểm thử xác nhận 100% với 0 Warning, 0 Error.
- **Chi tiết triển khai**:
  1. `\GeoIfCollinear{A, B, C}{<true>}{<false>}`: Hỗ trợ cả 2D và 3D qua tích có hướng $\|\vec{AB} \times \vec{AC}\| \le 10^{-9} \cdot (\|\vec{AB}\| \cdot \|\vec{AC}\| + 1)$.
  2. `\GeoIfConcyclic{A, B, C, D}{<true>}{<false>}`: Tự động loại trừ trường hợp suy biến khi 3 điểm thẳng hàng; tính tâm $O$ và bán kính $R$ ngoại tiếp $ABC$, kiểm chứng $|\|OD\|^2 - R^2| \le 10^{-8} \cdot (R^2 + 1)$.
  3. `\GeoIfConcurrent{L1, L2, L3}{<true>}{<false>}`: Chuẩn hóa hệ số các đường thẳng 2D, xét định thức ma trận $3 \times 3$ kèm xử lý chuẩn xác trường hợp 3 đường song song.
  4. `\GeoIfParallel{L1, L2}{<true>}{<false>}`: Kiểm tra điều kiện song song cho cả 2D ($|a_1 b_2 - a_2 b_1| \le 10^{-9}$) và 3D ($\|\vec{u}_1 \times \vec{u}_2\| \le 10^{-9}$).
  5. `\GeoIfPerpendicular{L1, L2}{<true>}{<false>}`: Kiểm tra điều kiện vuông góc cho cả 2D ($|a_1 a_2 + b_1 b_2| \le 10^{-9}$) và 3D ($|\vec{u}_1 \cdot \vec{u}_2| \le 10^{-9}$).
  6. `\GeoIfTangent{Obj1, Obj2}{<true>}{<false>}`: Hỗ trợ cả 2 cặp đối tượng tiếp xúc:
     - Đường thẳng & Đường tròn: $|d(O, L) - R| \le 10^{-9} \cdot (R + 1)$.
     - Đường tròn & Đường tròn: Tiếp xúc ngoài $|d(O_1, O_2) - (R_1 + R_2)| \le 10^{-9}$ hoặc tiếp xúc trong $|d(O_1, O_2) - |R_1 - R_2|| \le 10^{-9}$.
  7. `\GeoSweep{var = \t, from = ..., to = ..., step = ...}{<code>}`:
     - Khởi tạo bước lặp qua `\fp_step_inline:nnnn`.
     - Phân giải linh hoạt cả tên biến dạng control sequence (`var = \t`) lẫn dạng tên chuỗi (`var = k`), cập nhật giá trị sau mỗi bước lặp và thực thi khối lệnh.

---

# PHA 5: HIỂN THỊ TIKZ, KÝ HIỆU HÌNH HỌC, AUTO-CLIP, AUTO-LABEL & LEGEND (TRỤC IV)

## [x] **ĐÃ HOÀN THÀNH & KIỂM THỬ XÁC NHẬN** Bước 5.1: Bộ Macro Ký hiệu Hình học Tự động (`\GeoMarkRightAngle`, `\GeoMarkEqualSegments`, `\GeoMarkAngle`, `\GeoDrawLine`) (Khắc phục Mục `4.1.1`, `4.1.2`, `4.1.3`)
- **Điểm neo chính xác**:
  - Cuối Module 5 của `fastgeo.sty` (trước `% End of fastgeo.sty`).
- **Hiện trạng & Triển khai**:
  - Đã xây dựng thành công trọn bộ 4 macro ký hiệu hình học tự động, xuất trực tiếp lệnh TikZ `\draw` và `\node` trên cơ sở tọa độ 2D đã tính sẵn của Layer 1 / phép chiếu $(u, v)$ (tự động fallback sang $(x, y)$ hoặc $(cx, cy)$ nếu chưa gọi `\GeoExportTikZ`), hoàn toàn không phụ thuộc vào các thư viện TikZ phụ trợ như `calc` hay `angles`:
  1. **`\GeoMarkRightAngle[size = 0.22, style = ..., fill = ...]{A, H, C}` (Mục `4.1.1`)**:
     - Lấy tọa độ 2D của $A, H, C$ (đỉnh góc vuông tại $H$).
     - Tính hai vector đơn vị $\vec{e}_1 = \frac{A - H}{\|A - H\|}, \vec{e}_2 = \frac{C - H}{\|C - H\|}$.
     - Xác định 3 điểm góc vuông: $P_1 = H + s\vec{e}_1$, $P_{12} = H + s(\vec{e}_1 + \vec{e}_2)$, $P_2 = H + s\vec{e}_2$.
     - Hỗ trợ tùy chọn `fill = <color>` (vẽ path khép kín $H \to P_1 \to P_{12} \to P_2 \to H$) và xuất lệnh vẽ nét `\draw[#style] (P1) -- (P12) -- (P2);`.
  2. **`\GeoMarkEqualSegments[ticks = 1|2|3, size = 0.12, gap = 0.05, style = ...]{A,M, M,B}` (Mục `4.1.2`)**:
     - Phân tích danh sách theo từng cặp điểm $(P_i, Q_i)$.
     - Tính trung điểm $M = \frac{P_i + Q_i}{2}$, vector dọc $\vec{u}$ và pháp tuyến $\vec{n} = (-u_y, u_x)$.
     - Hỗ trợ vẽ 1 vạch (`ticks = 1`), 2 vạch (`ticks = 2`), hoặc 3 vạch (`ticks = 3`) vuông góc với đoạn thẳng tại lân cận trung điểm $M$ với độ dài vạch $2 \cdot size$ và khoảng cách `gap`.
  3. **`\GeoMarkAngle[radius = 0.45, arcs = 1|2|3, gap = 0.06, label = ..., eccentricity = 1.45, style = ..., label-style = ...]{B, A, C}` (Mục `4.1.3`)**:
     - Đỉnh góc tại $A$, hai tia tới $B$ và $C$.
     - Tính góc $\theta_1 = \operatorname{atand}(y_B - y_A, x_B - x_A)$ và $\theta_2 = \operatorname{atand}(y_C - y_A, x_C - x_A)$.
     - Tự động chuẩn hóa hiệu góc $\Delta = \theta_2 - \theta_1 - 360 \cdot \operatorname{round}((\theta_2 - \theta_1)/360)$ để luôn chọn góc lồi $(\le 180^\circ)$, tính góc phân giác $\theta_{mid} = \theta_1 + 0.5\Delta$.
     - Vẽ `arcs` cung tròn đồng tâm bán kính $r_k = \text{radius} + (k - 1) \cdot \text{gap}$ bằng cú pháp chuẩn TikZ `arc [start angle = ..., end angle = ..., radius = ...]`.
     - Nếu có `label`, tự động đặt `\node` tại vị trí phân giác cách đỉnh $A$ một khoảng $r_{lbl} = \text{eccentricity} \cdot (r + (\text{arcs}-1)\cdot\text{gap})$.
  4. **`\GeoDrawLine[overshoot = 0.6, style = ...]{A, B}` (Mục `4.2.1`)**:
     - Tính vector đơn vị $\vec{u} = \frac{B - A}{\|B - A\|}$, vẽ đường thẳng kéo dài hai đầu từ $A - \text{overshoot}\cdot\vec{u}$ đến $B + \text{overshoot}\cdot\vec{u}$.
- **Kết quả kiểm thử thực tế**:
  - Đã kiểm thử trọn vẹn cả trường hợp cơ bản lẫn trường hợp cạnh (tam giác vuông, hình chữ nhật với 4 góc vuông tô màu fill, các đoạn bằng nhau 1, 2, 3 vạch, góc nhọn/tù 1, 2, 3 cung kèm nhãn ký hiệu Hy Lạp, đường chéo kéo dài overshoot).
  - Biên dịch kiểm thử bằng `pdflatex -interaction=nonstopmode` đạt **0 Warning, 0 Error**. Đã dọn sạch toàn bộ 52 file tạm.

## [x] **ĐÃ HOÀN THÀNH & KIỂM THỬ XÁC NHẬN** Bước 5.2: Tự động Cắt cúp Khung nhìn (`\GeoAutoClip`) & Định hướng Nhãn chống đè (`\GeoAutoLabel`) (Khắc phục Mục `4.2.1`, `4.2.2`, `4.2.3`)
- **Điểm neo chính xác**: Cuối Module 5.
- **Công thức đại số & Thuật toán triển khai**:
  1. **`\GeoAutoClip[focus = {A, B, C, H, O}, padding = 1.2, draw = true, style = ...]` (Mục `4.2.1`)**:
     - Duyệt danh sách đối tượng trong `focus` (hoặc đối số mở rộng phía sau `\GeoAutoClip[...][focus_list]`): nếu là hình tròn (có key `r`), tự động mở rộng vùng biên bởi $(cx \pm r, cy \pm r)$; nếu là điểm hoặc tâm, lấy $(x, y)$.
     - Tìm $x_{\min}, x_{\max}, y_{\min}, y_{\max}$, cộng trừ `padding` (hoặc `padding-x`, `padding-y`) và phát lệnh TikZ `\clip (xmin, ymin) rectangle (xmax, ymax);`.
     - Nếu `draw = true`, vẽ thêm đường viền bounding box theo `style` tùy biến (rất hữu ích khi debug hoặc căn khung).
  2. **`\GeoAutoLabel[distance = 3.5mm, style = ...]{A, B, C, H, O, ...}` (Mục `4.2.2`)**:
     - Lưu trữ danh sách điểm bằng `seq` type-safe, an toàn tuyệt đối với mọi ID phức tạp chứa dấu gạch dưới `_`.
     - Bước 1: Tính trọng tâm đám mây điểm $G_{cloud} = \frac{1}{N}\sum_{i=1}^N P_i$.
     - Bước 2: Với mỗi điểm $P_i$, tính tổng vector đẩy từ các điểm lân cận $P_j$ ($j \ne i$, $\|P_i - P_j\| < 2.5$) kết hợp với lực ly tâm từ $G_{cloud}$:
       $$\vec{F}_i = 0.5 \frac{P_i - G_{cloud}}{\|P_i - G_{cloud}\| + 10^{-6}} + \sum_{j \ne i, \|P_i - P_j\| < 2.5} \frac{P_i - P_j}{\|P_i - P_j\|^2 + 0.05}$$
     - Bước 3: Tính góc đẩy tối ưu $\theta_i = \operatorname{atand}(F_{i,y}, F_{i,x})$ (độ). Chuyển đổi khoảng cách `distance` (hỗ trợ cả chuỗi có đơn vị như `3.5mm`, `0.4cm` lẫn số thực thuần).
     - Bước 4: Tự động định vị node nhãn tại $(x_i + \text{dist} \cdot \cosd\theta_i, y_i + \text{dist} \cdot \sind\theta_i)$ tránh lỗi shape parser của TikZ khi mở rộng expl3; dùng regex tự động bọc subscript dạng $ABC_{Ha}$ cho các ID chứa `_`.
     - Bảo vệ style của người dùng bằng `\exp_not:V \l__fastgeo_lbl_style_tl` chống lỗi stack overflow khi truyền các lệnh định cỡ font (`font=\small`, v.v.).
  - **Kiểm thử xác nhận**:
     - Đã kiểm thử toàn diện trên 2 mô hình TikZ: (1) Tam giác nhọn với tâm nội tiếp $I$, đường tròn nội tiếp, chân đường cao $ABC_{Ha}$, ký hiệu góc/vuông góc; (2) Tam giác với điểm subscript $P_1, P_2, P_3$ và khoảng cách `distance = 0.4`.
     - Biên dịch bằng `pdflatex -interaction=nonstopmode` đạt **0 Warning, 0 Error**. Đã dọn sạch toàn bộ file tạm.

## [x] **ĐÃ HOÀN THÀNH & KIỂM THỬ XÁC NHẬN** Bước 5.3: Phân lớp Z-Index 4 Tầng & Bảng Chú giải Kết quả Tự động (`\GeoPrintLegend`) (Khắc phục Mục `4.3.1`, `4.3.2`)
- **Điểm neo chính xác**: Cuối Module 5 (`fastgeo.sty`).
- **Hành động & Thuật toán triển khai**:
  1. **Hệ thống Z-Index 4 tầng chuẩn TikZ (`\GeoActivateLayers`) (Mục `4.3.1`)**:
     - Khai báo 4 lớp đồ họa chuyên biệt bằng `\pgfdeclarelayer`: `geo-fill` (tô màu nền/diện tích), `geo-grid` (lưới/đường gióng phụ), `geo-main` (tam giác/đường tròn chính), `geo-nodes` (chấm điểm nút/nhãn văn bản).
     - Tự động kiểm tra và khai báo layer cả lúc nạp gói lẫn trong `\AtBeginDocument` để tương thích 100% với việc gói `tikz` được nạp trước hoặc sau gói `fastgeo`.
     - Cung cấp macro `\GeoActivateLayers`: kích hoạt `\pgfsetlayers{geo-fill,geo-grid,main,geo-main,geo-nodes}` và các style tiện ích `geo point/.style={circle, fill=black, draw=white, line width=0.5pt, inner sep=1.4pt}` (chấm tròn có viền trắng chống đè nét), `geo-fill`, `geo-grid`, `geo-main`, `geo-nodes` qua `execute at begin/end scope`.
  2. **Bảng Chú giải Kết quả Hình học Tự động (`\GeoPrintLegend`) (Mục `4.3.2`)**:
     - Cung cấp lệnh `\GeoPrintLegend[format = surd|dec|frac|raw, precision = 4, lang = en|vi, header = true|false, align = ...]{A, B, C, ...}`.
     - Duyệt danh sách ID, tự động định dạng nhãn Toán học an toàn cho các ID chứa subscript `_` (như $ABC_{Ha}$, $P_1$).
     - Tự động nhận diện phân loại đối tượng (`Point` / `Line` / `Circle` / `Triangle` / `Plane` / `Sphere` / `Value`...) bằng `\__fastgeo_get_type:e`.
     - Gọi `\__fastgeo_resolve_output:nnnnN` để lấy biểu thức đại số, tọa độ hoặc phương trình chính xác theo định dạng số học được chỉ định (`surd`, `dec`, `frac`).
     - Xuất ra bảng `tabular` chuẩn, xử lý an toàn chống lỗi `Misplaced \noalign` trong TeX `\halign`.
- **Kiểm thử xác nhận**:
  - Đã kiểm thử Z-Index: các đối tượng tô màu `geo-fill` được phát lệnh sau nhưng hiển thị chuẩn xác bên dưới các nét vẽ chính và nhãn điểm `geo-nodes`.
  - Đã kiểm thử Bảng Chú giải: đầy đủ định dạng căn thức `surd`, số thập phân `dec`, phân số `frac`, bảng có tiêu đề tùy biến và bảng không tiêu đề `header = false`.
  - Biên dịch kiểm thử toàn diện cả file đơn lẻ lẫn file Quy trình Kiểm thử Xác nhận Chuẩn `test_fastgeo_v2.tex` bằng `pdflatex -interaction=nonstopmode` đạt **0 Warning, 0 Error**. Đã dọn sạch toàn bộ file tạm.

---

# QUY TRÌNH KIỂM THỬ XÁC NHẬN TỪNG PHA (VERIFICATION PROTOCOL CHO GEMINI 3.8 FLASH)

Sau khi hoàn thành mỗi Pha (hoặc sau khi hoàn tất cả 5 Pha), tạo một file kiểm thử gọn nhẹ `test_fastgeo_v2.tex` tại thư mục gốc và chạy `pdflatex -interaction=nonstopmode test_fastgeo_v2.tex` để xác nhận:

```latex
\documentclass{article}
\usepackage{tikz}
\usepackage{fastgeo}
\begin{document}
% 1. Test Trục I (ID có _, Key aliases lines/result/other-than, \GeoVal)
\GeoTriangle{ id = ABC, vertices = { A(0,0), B(6,0), C(1.5,4.5) } }
\GeoLine{ id = L_1, through = {A, B} }
\GeoLine{ id = L_2, through = {C, ABC_Ha} }
\GeoSolve{ type = line-line-intersect, lines = {L_1, L_2}, result = H_0 }
Test 1 (H_0): $\GeoPrint{H_0}$ -- Ha: $\GeoPrint{ABC_Ha}$ -- Da: $\GeoPrint{ABC_Da}$ -- Ea: $\GeoPrint{ABC_Ea}$

% 2. Test Trục II (Cát tuyến secant, tiếp tuyến chung, Fermat, Kosnita, Harmonic)
\GeoCircle{ id = C_out, in = ABC, type = circumcircle }
\GeoPoint{ id = P_ext, pos = {-2, 3} }
\GeoLine{ id = d_sec, type = secant, from = P_ext, to = C_out, param = 0.5, intersections = {M_1, M_2} }
\GeoPoint{ id = D_harm, type = harmonic, of = {A, B, ABC_Dc} }
Test 2 (Secant M_1, M_2): $\GeoPrint[format=dec]{M_1}$, $\GeoPrint[format=dec]{M_2}$ -- Harmonic: $\GeoPrint{D_harm}$

% 3. Test Trục III (Predicates \GeoIfCollinear, \GeoIfConcyclic)
Test 3 (Collinear Ea, Eb, Ec): \GeoIfCollinear{ABC_Ea, ABC_Eb, ABC_Ec}{PASS}{FAIL}

% 4. Test Trục IV (TikZ Export, \GeoMarkRightAngle, \GeoAutoLabel)
\begin{tikzpicture}
  \GeoExportTikZ{A, B, C, ABC_Ha}
  \draw (A) -- (B) -- (C) -- cycle;
  \draw[dashed] (A) -- (ABC_Ha);
  \GeoMarkRightAngle{A, ABC_Ha, B}
  \GeoAutoLabel{A, B, C, ABC_Ha}
\end{tikzpicture}
\end{document}
```

- **Tiêu chí Hoàn thành (Definition of Done)**:
  1. `pdflatex -interaction=nonstopmode test_fastgeo_v2.tex` trả về `Exit Code: 0`, không có bất kỳ lỗi `Undefined control sequence`, `Command already defined` hay `Division by zero` nào.
  2. Mọi ví dụ hiện có trong thư mục `examples/` tiếp tục biên dịch thành công 100% (tương thích ngược tuyệt đối).
