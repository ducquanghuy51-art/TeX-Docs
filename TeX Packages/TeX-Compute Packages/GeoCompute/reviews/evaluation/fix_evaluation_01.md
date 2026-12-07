# Kế Hoạch Thực Thi Sửa Lỗi `fastgeo.sty` (Dành cho Agent Thực Thi — Gemini 3.8 Flash)

- **File mục tiêu cần sửa:** [`fastgeo.sty`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty)
- **Tài liệu tham chiếu:** [`evaluation/evaluation_01.md`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/evaluation/evaluation_01.md)
- **Mục đích tài liệu này:** Hướng dẫn từng bước rõ ràng, có vị trí dòng, tên biến có sẵn và logic thay thế cụ thể để **Gemini 3.8 Flash** thực hiện sửa lỗi tuần tự, an toàn, không làm vỡ cú pháp `expl3` và không tự ý sinh biến chưa khai báo.

---

## Quy Tắc An Toàn Bắt Buộc Khi Sửa `fastgeo.sty` (Đọc kỹ trước khi sửa)

1. **Làm việc theo từng Task nhỏ:** Đọc khoảng 30–50 dòng quanh vị trí được chỉ định trước khi dùng công cụ `edit_file` (hoặc `replace_file_content`). Không sửa nhiều vùng cách xa nhau trong cùng 1 lần gọi lệnh.
2. **Không tự tạo biến mới nếu chưa khai báo:** Trong `expl3`, mọi biến `\l__fastgeo_*_fp`, `\l__fastgeo_*_tl`, `\l__fastgeo_*_int` phải được khai báo bằng `\fp_new:N`, `\tl_new:N`, `\int_new:N`. Bản kế hoạch dưới đây **chỉ sử dụng các biến đã được khai báo sẵn** trong `fastgeo.sty` (trừ khi có chỉ dẫn thêm dòng khai báo rõ ràng).
3. **Cẩn thận chữ ký hàm điều kiện `expl3`:**
   - `\tl_if_empty:NTF \biến { <nhánh RỖNG> } { <nhánh KHÔNG RỖNG> }` (3 đối số — chú ý nhánh True là khi biến **rỗng**!).
   - `\tl_if_empty:NF \biến { <nhánh KHÔNG RỖNG> }` (2 đối số).
   - `\tl_if_empty:NT \biến { <nhánh RỖNG> }` (2 đối số).
4. **Kiểm tra cân bằng dấu ngoặc nhọn `{ }`:** Sau mỗi lần sửa, đếm kỹ số lượng dấu `{` và `}` trong khối lệnh vừa sửa.

---

## PHA 1 (Ưu Tiên 1): Vá Các Lỗi Nghiêm Trọng Làm Sai Kết Quả & Sập Biên Dịch

### Task 1.1: Sửa 14 lỗi dùng sai `\tl_if_empty:NF` trong `\GeoConic`, `\GeoArc`, `\GeoSector`
- **Bản chất lỗi:** Tác giả viết `\tl_if_empty:NF \biến { <gán từ biến> } { <gán mặc định> }`. Vì `:NF` chỉ nhận 1 nhánh False, nhánh `{ <gán mặc định> }` ở sau luôn chạy vô điều kiện và ghi đè giá trị mặc định lên giá trị của người dùng.
- **Cách sửa chung:** Đổi `\tl_if_empty:NF` thành `\tl_if_empty:NTF` và **đảo nhánh mặc định lên trước (nhánh True = khi rỗng), nhánh gán từ biến xuống sau (nhánh False = khi không rỗng)**:
  ```latex
  % MẪU ĐÚNG:
  \tl_if_empty:NTF \biến_tl
    { <gán giá trị mặc định khi rỗng> }
    { <gán giá trị từ \biến_tl khi không rỗng> }
  ```
- **Danh sách 14 vị trí chính xác cần sửa:**
  1. **Trong `\__fastgeo_conic_execute:` ([`fastgeo.sty#L9810-L9837`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L9810-L9837)) — 5 vị trí:**
     - **Dòng 9810–9812** (`\l__fastgeo_cn_p_tl` của `parabola`): Đổi thành `\tl_if_empty:NTF \l__fastgeo_cn_p_tl { \fp_set:Nn \l__fastgeo_cn_p_fp { 1 } } { \fp_set:Nn \l__fastgeo_cn_p_fp { \l__fastgeo_cn_p_tl } }`.
     - **Dòng 9820–9822** (`\l__fastgeo_cn_a_tl` của `hyperbola`): Đổi thành `\tl_if_empty:NTF \l__fastgeo_cn_a_tl { \fp_set:Nn \l__fastgeo_cn_a_fp { 1 } } { \fp_set:Nn \l__fastgeo_cn_a_fp { \l__fastgeo_cn_a_tl } }`.
     - **Dòng 9823–9825** (`\l__fastgeo_cn_b_tl` của `hyperbola`): Đổi thành `\tl_if_empty:NTF \l__fastgeo_cn_b_tl { \fp_set:Nn \l__fastgeo_cn_b_fp { 1 } } { \fp_set:Nn \l__fastgeo_cn_b_fp { \l__fastgeo_cn_b_tl } }`.
     - **Dòng 9832–9834** (`\l__fastgeo_cn_a_tl` của `ellipse`): Đổi thành `\tl_if_empty:NTF \l__fastgeo_cn_a_tl { \fp_set:Nn \l__fastgeo_cn_a_fp { 2 } } { \fp_set:Nn \l__fastgeo_cn_a_fp { \l__fastgeo_cn_a_tl } }`.
     - **Dòng 9835–9837** (`\l__fastgeo_cn_b_tl` của `ellipse`): Đổi thành `\tl_if_empty:NTF \l__fastgeo_cn_b_tl { \fp_set:Nn \l__fastgeo_cn_b_fp { 1 } } { \fp_set:Nn \l__fastgeo_cn_b_fp { \l__fastgeo_cn_b_tl } }`.
  2. **Trong `\__fastgeo_arc_execute:` ([`fastgeo.sty#L10071-L10122`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L10071-L10122)) — 4 vị trí:**
     - **Dòng 10071–10094** (`\l__fastgeo_arc_circle_tl`): Đổi `\tl_if_empty:NF \l__fastgeo_arc_circle_tl` ở dòng 10071 thành `\tl_if_empty:NTF \l__fastgeo_arc_circle_tl` và **đảo chỗ** khối `{ \tl_if_empty:NF \l__fastgeo_arc_center_tl ... }` (khi không truyền `circle`) lên làm nhánh thứ nhất, khối `{ \fp_set:Nn \l__fastgeo_arc_cx_fp ... }` (khi có truyền `circle`) xuống làm nhánh thứ hai.
     - **Dòng 10091–10093** (`\l__fastgeo_arc_r_tl`): Đổi thành `\tl_if_empty:NTF \l__fastgeo_arc_r_tl { \fp_set:Nn \l__fastgeo_arc_r_fp { 1 } } { \fp_set:Nn \l__fastgeo_arc_r_fp { \l__fastgeo_arc_r_tl } }`.
     - **Dòng 10116–10118** (`\l__fastgeo_arc_start_tl`): Đổi thành `\tl_if_empty:NTF \l__fastgeo_arc_start_tl { \fp_zero:N \l__fastgeo_arc_start_fp } { \fp_set:Nn \l__fastgeo_arc_start_fp { \l__fastgeo_arc_start_tl } }`.
     - **Dòng 10119–10121** (`\l__fastgeo_arc_end_tl`): Đổi thành `\tl_if_empty:NTF \l__fastgeo_arc_end_tl { \fp_set:Nn \l__fastgeo_arc_end_fp { 90 } } { \fp_set:Nn \l__fastgeo_arc_end_fp { \l__fastgeo_arc_end_tl } }`.
  3. **Trong `\__fastgeo_sector_execute:` ([`fastgeo.sty#L10227-L10285`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L10227-L10285)) — 5 vị trí:**
     - **Dòng 10227–10250** (`\l__fastgeo_sec_circle_tl`): Đổi `\tl_if_empty:NF \l__fastgeo_sec_circle_tl` thành `\tl_if_empty:NTF \l__fastgeo_sec_circle_tl` và đảo 2 khối `{...}` giống hệt như ở `\GeoArc`.
     - **Dòng 10247–10249** (`\l__fastgeo_sec_r_tl`): Đổi thành `\tl_if_empty:NTF \l__fastgeo_sec_r_tl { \fp_set:Nn \l__fastgeo_sec_r_fp { 1 } } { \fp_set:Nn \l__fastgeo_sec_r_fp { \l__fastgeo_sec_r_tl } }`.
     - **Dòng 10251–10253** (`\l__fastgeo_sec_rin_tl`): Đổi thành `\tl_if_empty:NTF \l__fastgeo_sec_rin_tl { \fp_zero:N \l__fastgeo_sec_rin_fp } { \fp_set:Nn \l__fastgeo_sec_rin_fp { \l__fastgeo_sec_rin_tl } }`.
     - **Dòng 10275–10277** (`\l__fastgeo_sec_start_tl`): Đổi thành `\tl_if_empty:NTF \l__fastgeo_sec_start_tl { \fp_zero:N \l__fastgeo_sec_start_fp } { \fp_set:Nn \l__fastgeo_sec_start_fp { \l__fastgeo_sec_start_tl } }`.
     - **Dòng 10278–10284** (`\l__fastgeo_sec_end_tl`): Đổi thành `\tl_if_empty:NTF \l__fastgeo_sec_end_tl` và đưa khối mặc định `annulus -> 360 / 90` lên nhánh 1, khối `{ \fp_set:Nn \l__fastgeo_sec_end_fp { \l__fastgeo_sec_end_tl } }` xuống nhánh 2.

---

### Task 1.2: Reset trạng thái `\GeoSolve` (`\__fastgeo_sv_reset:`) và nối dây khóa `wrt` / `of-point`
- **Bản chất lỗi:** Khi `\GeoPoint`, `\GeoLine`, `\GeoCircle` gọi trực tiếp các hàm `\__fastgeo_solve_*`, các biến `\l__fastgeo_sv_*` từ lần gọi trước không được xóa trắng, gây rò rỉ dữ liệu cũ. Ngoài ra trong `\GeoPoint`, khóa `wrt` (lưu ở `\l__fastgeo_pt_in_tl`) và `of-point` (lưu ở `\l__fastgeo_pt_of_tl`) bị bỏ quên.
- **Cách sửa chi tiết:**
  1. **Tại `\__fastgeo_pt_reset:` ([`fastgeo.sty#L1758`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L1758)):**
     - Ngay dưới dòng `\tl_clear:N \l__fastgeo_pt_point_tl`, thêm dòng:
       `\tl_clear:N \l__fastgeo_pt_of_tl`
     - Tại đầu hàm `\__fastgeo_pt_execute:` (khoảng dòng 1795, ngay sau `\keys_set:nn { fastgeo / point } {#1}`), thêm đoạn đồng bộ `of-point` vào `point`:
       ```latex
       \tl_if_empty:NT \l__fastgeo_pt_point_tl
         { \tl_set_eq:NN \l__fastgeo_pt_point_tl \l__fastgeo_pt_of_tl }
       ```
  2. **Tại nhánh `inversion`, `spiral`, `spiral-center` của `\GeoPoint` ([`fastgeo.sty#L2654-L2683`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L2654-L2683)):**
     - Ở đầu mỗi nhánh `{inversion}`, `{spiral}`, `{spiral-center}`, gọi `\__fastgeo_sv_reset:`.
     - Trong nhánh `{inversion}` (dòng 2659), bổ sung truyền `\l__fastgeo_pt_in_tl` (tức là khóa `wrt` / `in`) và `\l__fastgeo_pt_sphere_tl` sang solver, đồng thời đọc lại kết quả `(x, y, z)` sau khi giải:
       ```latex
       {inversion}
         {
           \__fastgeo_sv_reset:
           \tl_set_eq:NN \l__fastgeo_sv_point_tl  \l__fastgeo_pt_point_tl
           \tl_if_empty:NT \l__fastgeo_sv_point_tl
             { \tl_set:Nx \l__fastgeo_sv_point_tl { \clist_item:Nn \l__fastgeo_pt_of_clist {1} } }
           \tl_set_eq:NN \l__fastgeo_sv_circle_tl \l__fastgeo_pt_circle_tl
           \tl_set_eq:NN \l__fastgeo_sv_wrt_tl    \l__fastgeo_pt_in_tl
           \tl_set_eq:NN \l__fastgeo_sv_sphere_tl \l__fastgeo_pt_sphere_tl
           \tl_set_eq:NN \l__fastgeo_sv_center_tl \l__fastgeo_pt_center_tl
           \tl_set_eq:NN \l__fastgeo_sv_radius_tl \l__fastgeo_pt_radius_tl
           \tl_set_eq:NN \l__fastgeo_sv_power_tl  \l__fastgeo_pt_power_tl
           \tl_set_eq:NN \l__fastgeo_sv_ptout_tl  \l__fastgeo_pt_id_tl
           \__fastgeo_solve_inversion_point:
         }
       ```
     - Trong nhánh `{spiral}` (dòng 2666) và `{spiral-center}` (dòng 2677): Thêm `\__fastgeo_sv_reset:` ở dòng đầu tiên, và thêm `\int_set:Nn \l__fastgeo_dim_int { 2 }` cùng `\fp_zero:N \l__fastgeo_sol_z_fp` ở cuối mỗi nhánh.
  3. **Tại các nhánh `isogonal`, `isotomic`, `cyclocevian`, `pole`, `isodynamic1`, `isodynamic2` của `\GeoPoint` ([`fastgeo.sty#L2958-L3062`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L2958-L3062)):**
     - Ở cả 6 nhánh này, ngay trước dòng `\fp_set:Nn \l__fastgeo_sol_x_fp ...`, thêm:
       `\int_set:Nn \l__fastgeo_dim_int { 2 }`
       (Để tránh việc `\l__fastgeo_dim_int` giữ giá trị `3` từ một lệnh 3D trước đó).
  4. **Tại `\GeoLine` ([`fastgeo.sty#L5280-L5310`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L5280-L5310)) và `\GeoCircle` ([`fastgeo.sty#L6053-L6154`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L6053-L6154)):**
     - Thêm lệnh `\__fastgeo_sv_reset:` vào dòng đầu tiên bên trong nhánh `{inversion}` (dòng 5280) và `{spiral}` (dòng 5303) của `\GeoLine`.
     - Thêm lệnh `\__fastgeo_sv_reset:` vào dòng đầu tiên bên trong块 `\tl_if_empty:NF \l__fastgeo_sp_type_tl` (ngay tại dòng 6050) của `\__fastgeo_build_hypersphere:nn` (nhờ đó mọi nhánh `mixtilinear`, `apollonius`, `tangent`, `inversion`, `spiral` của đường tròn đều được reset sạch sẽ).

---

### Task 1.3: Sửa lỗi thiếu kiểm tra chiều `#1 = 2` và đặt sai dấu ngoặc đóng trong `\__fastgeo_build_hypersphere:nn`
- **Vị trí:** [`fastgeo.sty#L6340-L6486`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L6340-L6486).
- **Bản chất lỗi:**
  1. Mode 7 (dòng 6341: `points = {A, B}, center-on = L`) chỉ dành cho đường tròn 2D (`#1 = 2` và khi có truyền `center-on`), nhưng hiện chỉ kiểm tra `\clist_if_empty:NF \l__fastgeo_sp_pts_clist`. Khi gọi `\GeoSphere` (`#1 = 3`) với `points = {A, B, C}, center-on = P` (Mode 10 ở dòng 6425), Mode 7 sẽ chạy nhầm!
  2. Dấu `}` đóng của khối `\tl_if_empty:NT \l__fastgeo_sp_type_tl` (mở ở dòng 6159) bị đặt nhầm ở dòng 6387 (ngay sau Mode 8) thay vì ở dòng 6485 (sau Mode 10).
- **Cách sửa chi tiết:**
  1. Tại **Mode 7 (dòng 6341)**: Bọc nội dung bên trong `\clist_if_empty:NF \l__fastgeo_sp_pts_clist` bằng điều kiện kiểm tra `#1 = 2` và `\l__fastgeo_sp_con_tl` không rỗng:
     ```latex
     % Mode 7: points = {A, B}, center-on = L (2D circle through A, B with center on line L)
     \clist_if_empty:NF \l__fastgeo_sp_pts_clist
       {
         \int_compare:nNnT {#1} = { 2 }
           {
             \tl_if_empty:NF \l__fastgeo_sp_con_tl
               {
                 % ... giữ nguyên phần tính toán từ dòng 6343 đến 6374 ...
               }
           }
       }
     ```
  2. **Xóa dấu `}` dư ở dòng 6387** (ngay sau Mode 8) và **thêm dấu `}` đó vào sau Mode 10 (tại dòng 6485**, ngay trước `% Populate aliases cx, cy, cz, r` hoặc `\__fastgeo_ctx_pop:`).

---

### Task 1.4: Chống sập biên dịch do `nan`/`inf` và Tràn số nguyên 31-bit trong Module 2
- **Vị trí:** [`fastgeo.sty#L854-L924`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L854-L924), [`L956-L1041`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L956-L1041), và [`L1084-L1190`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L1084-L1190).
- **Cách sửa chi tiết:**
  1. **Chặn `nan` và số quá lớn trong `\__fastgeo_format_number:nnnN` (dòng 956):**
     Ngay sau dòng 958 (`\fp_set:Nn \l__fastgeo_fmt_val_fp {#1}`), kiểm tra nếu giá trị là `nan` hoặc `abs(...) > 1e14` thì gán chuỗi `\text{undefined}` và thoát sớm, không cho đi vào `floor(...)`:
     ```latex
     \fp_set:Nn \l__fastgeo_fmt_val_fp {#1}
     \bool_lazy_or:nnTF
       { \fp_if_nan_p:n { \l__fastgeo_fmt_val_fp } }
       { \fp_compare_p:nNn { abs(\l__fastgeo_fmt_val_fp) } > { 1e14 } }
       { \tl_set:Nn #4 { \text{undefined} } }
       {
         % ... giữ nguyên khối \str_case:nnF {#2} hiện tại (từ dòng 959 đến 1040) ...
       }
     ```
  2. **Chống tràn tử số nguyên 31-bit trong `\__fastgeo_cf_rational:nn` (dòng 896):**
     Tại dòng 896, hiện tại chỉ kiểm tra `\l__fastgeo_cf_a_int * \l__fastgeo_cf_q_curr_int > 10000000`. Khi số đầu vào $> 215$, tử số `p_curr` lớn hơn mẫu số `q_curr` khiến phép nhân `\l__fastgeo_cf_a_int * \l__fastgeo_cf_p_curr_int` tại dòng 901 bị tràn số nguyên TeX (`> 2147483647`).
     - **Sửa dòng 896** thành kiểm tra bằng `l3fp` cho cả `p_curr` và `q_curr` (vì `l3fp` không bị tràn ở $2\times 10^9$):
       ```latex
       \fp_compare:nNnTF
         {
           max(
             \l__fastgeo_cf_a_int * \l__fastgeo_cf_p_curr_int,
             \l__fastgeo_cf_a_int * \l__fastgeo_cf_q_curr_int
           )
         } > { 100000000 }
       ```
       Và đồng thời kiểm tra điều kiện mẫu số không vượt quá `#2` (tham số `max denominator` truyền vào hàm): thêm kiểm tra `\int_compare:nNnTF { \l__fastgeo_cf_q_next_int } > {#2} { \int_set:Nn \l__fastgeo_cf_step_int { 100 } } { ... }` trước khi cập nhật `p_curr, q_curr`.
  3. **Chống tràn số nguyên trong `\__fastgeo_update_lcm:n` (dòng 1084–1089):**
     Khi quy đồng 4 phân số có mẫu số tới $1000$, BCNN có thể vượt $2^{31}-1$.
     - **Sửa hàm `\__fastgeo_update_lcm:n` (dòng 1084–1089):** Trước khi nhân, kiểm tra bằng `\fp_compare:nNnTF`:
       ```latex
       \cs_new_protected:Npn \__fastgeo_update_lcm:n #1
         {
           \__fastgeo_int_gcd:nnN { \l__fastgeo_eq_lcm_int } {#1} \l__fastgeo_eq_tmp_int
           \fp_compare:nNnTF
             { ( \l__fastgeo_eq_lcm_int / \l__fastgeo_eq_tmp_int ) * (#1) } > { 100000000 }
             { \bool_set_false:N \l__fastgeo_eq_all_rat_bool }
             {
               \int_set:Nn \l__fastgeo_eq_lcm_int
                 { ( \l__fastgeo_eq_lcm_int / \l__fastgeo_eq_tmp_int ) * (#1) }
             }
         }
       ```
     - Và tại dòng 1179 (cùng vùng tương tự trong `\__fastgeo_normalize_linear:nnnn` ở khoảng dòng 1245), thêm điều kiện `&& \fp_compare_p:nNn { abs(##1) } < { 100000000 }` trước khi ép kiểu sang `\int_set:Nn \l__fastgeo_eq_gcd_int { \fp_eval:n { round(abs(##1), 0) } }`.

---

## PHA 2 (Ưu Tiên 2): Sửa Các Lỗi Toán Học Giải Tích & Trường Hợp Suy Biến

### Task 2.1: Sửa lỗi Tam giác Đều (`isodynamic2`), Tam giác Vuông (`tangential`) và Mã lặp trong `\GeoTriangle`
- **Vị trí:** [`fastgeo.sty#L3482-L3520`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L3482-L3520) và [`L4365-L4526`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L4365-L4526).
- **Cách sửa chi tiết:**
  1. **Sửa lỗi chia `0/0` ở tâm `isodynamic2` khi tam giác đều ([`fastgeo.sty#L4508-L4526`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L4508-L4526)):**
     - Thay vì tự tính `\l__fastgeo_sum_w_fp` và gọi `\__fastgeo_tri_pt_xyz:nnnn` (không có bảo vệ chia cho $0$), hãy thay toàn bộ đoạn dòng 4508–4526 bằng lời gọi hàm bọc có sẵn `\__fastgeo_tri_pt_bary:nnnn` (giống hệt cách `isodynamic1` đang làm ở dòng 4488–4506!), hoặc nếu `abs(\l__fastgeo_sum_w_fp) < 1e-9` (tam giác đều) thì gán tọa độ bằng trọng tâm `G` (`\l__fastgeo_tri_gx_fp`, `\l__fastgeo_tri_gy_fp`, `\l__fastgeo_tri_gz_fp`):
       ```latex
       % 30. 2nd Isodynamic Point (X16)
       \fp_set:Nn \l__fastgeo_wa_fp
         { \l__fastgeo_tri_asq_fp * ( 4 * \l__fastgeo_tri_area_fp - sqrt(3) * (\l__fastgeo_tri_bsq_fp + \l__fastgeo_tri_csq_fp - \l__fastgeo_tri_asq_fp) ) }
       \fp_set:Nn \l__fastgeo_wb_fp
         { \l__fastgeo_tri_bsq_fp * ( 4 * \l__fastgeo_tri_area_fp - sqrt(3) * (\l__fastgeo_tri_csq_fp + \l__fastgeo_tri_asq_fp - \l__fastgeo_tri_bsq_fp) ) }
       \fp_set:Nn \l__fastgeo_wc_fp
         { \l__fastgeo_tri_csq_fp * ( 4 * \l__fastgeo_tri_area_fp - sqrt(3) * (\l__fastgeo_tri_asq_fp + \l__fastgeo_tri_bsq_fp - \l__fastgeo_tri_bsq_fp * 0 - \l__fastgeo_tri_csq_fp) ) }
       ```
       *(Lưu ý: kiểm tra đúng công thức `wc_fp`: `\l__fastgeo_tri_csq_fp * ( 4 * \l__fastgeo_tri_area_fp - sqrt(3) * (\l__fastgeo_tri_asq_fp + \l__fastgeo_tri_bsq_fp - \l__fastgeo_tri_csq_fp) )`)*, sau đó kiểm tra:
       ```latex
       \fp_set:Nn \l__fastgeo_sum_w_fp { \l__fastgeo_wa_fp + \l__fastgeo_wb_fp + \l__fastgeo_wc_fp }
       \fp_compare:nNnTF { abs(\l__fastgeo_sum_w_fp) } < { 1e-7 }
         {
           \__fastgeo_tri_pt_xyz:nnnn {isodynamic2}
             { \l__fastgeo_tri_gx_fp } { \l__fastgeo_tri_gy_fp } { \l__fastgeo_tri_gz_fp }
         }
         {
           \__fastgeo_tri_pt_xyz:nnnn {isodynamic2}
             { ( \l__fastgeo_wa_fp * \l__fastgeo_tri_ax_fp + \l__fastgeo_wb_fp * \l__fastgeo_tri_bx_fp + \l__fastgeo_wc_fp * \l__fastgeo_tri_cx_fp ) / \l__fastgeo_sum_w_fp }
             { ( \l__fastgeo_wa_fp * \l__fastgeo_tri_ay_fp + \l__fastgeo_wb_fp * \l__fastgeo_tri_by_fp + \l__fastgeo_wc_fp * \l__fastgeo_tri_cy_fp ) / \l__fastgeo_sum_w_fp }
             { ( \l__fastgeo_wa_fp * \l__fastgeo_tri_az_fp + \l__fastgeo_wb_fp * \l__fastgeo_tri_bz_fp + \l__fastgeo_wc_fp * \l__fastgeo_tri_cz_fp ) / \l__fastgeo_sum_w_fp }
         }
       ```
  2. **Không ghi đè lên `\l__fastgeo_tri_asq_fp`, `bsq_fp`, `csq_fp` và xóa đoạn tính lặp `apolloniusA/B/C` ([`fastgeo.sty#L4369-L4486`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L4369-L4486)):**
     - Tại dòng 4369, 4373 (`exmixtilinearA`), dòng 4394, 4398 (`exmixtilinearB`), và dòng 4419, 4423 (`exmixtilinearC`): Đổi biến lưu bán kính tạm từ `\l__fastgeo_tri_asq_fp`, `\l__fastgeo_tri_bsq_fp`, `\l__fastgeo_tri_csq_fp` sang biến tạm `\l__fastgeo_math_t_fp` (đã có sẵn). Nhờ đó biến `asq_fp, bsq_fp, csq_fp` ($a^2, b^2, c^2$) không bị mất giá trị!
     - **Xóa toàn bộ đoạn mã bị copy-paste lặp lần 2** của `apolloniusA`, `apolloniusB`, `apolloniusC` tại **dòng 4439–4486** (vì chúng đã được tính và lưu y hệt ở dòng 4281–4328!).
  3. **Bảo vệ chia cho $0$ ở tam giác dẫn xuất `tangential` khi tam giác vuông ([`fastgeo.sty#L3482-L3520`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L3482-L3520)):**
     - Tại 3 chỗ chia cho `\l__fastgeo_sum_w_fp` (dòng 3490–3494, 3500–3504, 3510–3514), bọc trong `\fp_compare:nNnTF { abs(\l__fastgeo_sum_w_fp) } < { 1e-7 }`: nếu suy biến (tam giác vuông) thì phát cảnh báo `\__fastgeo_issue:nnn { degenerate } { tangential~triangle~undefined~for~right~triangle } {}` và gán đỉnh đó trùng với đỉnh gốc $A, B, C$ thay vì chia cho $0$.

---

### Task 2.2: Sửa lỗi Toán học & Phương trình trong `\GeoConic`
- **Vị trí:** [`fastgeo.sty#L9700-L9747`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L9700-L9747) và [`L9974-L10002`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L9974-L10002).
- **Cách sửa chi tiết:**
  1. **Sửa góc nghiêng $\theta$ và cặp bán trục $(a, b)$ cho Ellipse / Hyperbola từ phương trình tổng quát (dòng 9719–9747):**
     - Với phương trình $Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0$, đặt:
       $$\theta_0 = \frac{1}{2}\operatorname{atand}(B, A - C)$$
       Khi xoay hệ trục một góc $\theta_0$, các hệ số bậc hai theo trục mới $(x', y')$ là:
       - $\lambda_1 = A\cos^2\theta_0 + B\sin\theta_0\cos\theta_0 + C\sin^2\theta_0$
       - $\lambda_2 = A\sin^2\theta_0 - B\sin\theta_0\cos\theta_0 + C\cos^2\theta_0$
       Và hằng số tự do tại tâm $(c_x, c_y)$ là $F' = F + \frac{1}{2}(Dc_x + Ec_y)$. Phương trình chính tắc có dạng $\lambda_1 x'^2 + \lambda_2 y'^2 = -F'$, tức là $\frac{x'^2}{-F'/\lambda_1} + \frac{y'^2}{-F'/\lambda_2} = 1$.
     - **Chỉ dẫn cụ thể cho dòng 9719–9747:**
       - Nếu là `parabola` (`abs(\l__fastgeo_w_fp) < 1e-9`):
         - Xử lý trường hợp Parabol chuẩn (không chia cho `v = 0`):
           - Nếu `abs(C) > 1e-9` và `abs(A) < 1e-9` (dạng $Cy^2 + Dx + Ey + F = 0$, trục ngang):
             $c_y = -\frac{E}{2C}$, $c_x = \frac{E^2/(4C) - F}{D}$, $p = \left|\frac{D}{2C}\right|$, và nếu $-D/C \ge 0$ thì $\theta = 0$ ngược lại $\theta = 180$.
           - Nếu `abs(A) > 1e-9` và `abs(C) < 1e-9` (dạng $Ax^2 + Dx + Ey + F = 0$, trục đứng):
             $c_x = -\frac{D}{2A}$, $c_y = \frac{D^2/(4A) - F}{E}$, $p = \left|\frac{E}{2A}\right|$, và nếu $-E/A \ge 0$ thì $\theta = 90$ ngược lại $\theta = -90$.
       - Nếu là `ellipse` hoặc `hyperbola` (`abs(\l__fastgeo_w_fp) >= 1e-9`):
         - Tính $\theta = \frac{1}{2}\operatorname{atand}(B, A - C)$ (luôn dùng `0.5 * atand(\l__fastgeo_cn_B_fp, \l__fastgeo_cn_A_fp - \l__fastgeo_cn_C_fp)`).
         - Tính $\lambda_1$ (lưu vào `\l__fastgeo_math_u_fp`) và $\lambda_2$ (lưu vào `\l__fastgeo_math_v_fp`) theo công thức lượng giác ở trên:
           ```latex
           \fp_set:Nn \l__fastgeo_math_u_fp
             { \l__fastgeo_cn_A_fp * (cosd(\l__fastgeo_cn_theta_fp))^2 + \l__fastgeo_cn_B_fp * sind(\l__fastgeo_cn_theta_fp) * cosd(\l__fastgeo_cn_theta_fp) + \l__fastgeo_cn_C_fp * (sind(\l__fastgeo_cn_theta_fp))^2 }
           \fp_set:Nn \l__fastgeo_math_v_fp
             { \l__fastgeo_cn_A_fp * (sind(\l__fastgeo_cn_theta_fp))^2 - \l__fastgeo_cn_B_fp * sind(\l__fastgeo_cn_theta_fp) * cosd(\l__fastgeo_cn_theta_fp) + \l__fastgeo_cn_C_fp * (cosd(\l__fastgeo_cn_theta_fp))^2 }
           ```
         - Tính $q_1 = -F' / \lambda_1$ và $q_2 = -F' / \lambda_2$.
         - **Với `ellipse`:** Nếu $q_1 < q_2$, nghĩa là trục lớn nằm dọc theo trục $y'$, ta hoán đổi $q_1 \leftrightarrow q_2$ và cộng thêm $90^\circ$ vào `\l__fastgeo_cn_theta_fp`. Sau đó đặt $a = \sqrt{|q_1|}, b = \sqrt{|q_2|}$.
         - **Với `hyperbola`:** Trục thực là trục có $q_i > 0$. Nếu $q_1 < 0$ và $q_2 > 0$, ta hoán đổi $q_1 \leftrightarrow q_2$ và cộng thêm $90^\circ$ vào `\l__fastgeo_cn_theta_fp`. Sau đó đặt $a = \sqrt{|q_1|}, b = \sqrt{|q_2|}$.
  2. **Sửa chuỗi phương trình Conic ([`fastgeo.sty#L9974-L10002`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L9974-L10002)):**
     - Tạo một hàm phụ ngắn để định dạng biểu thức dịch chuyển `(x - cx)` hoặc `(y - cy)` sao cho:
       - Nếu `abs(cx) < 1e-9` $\to$ xuất `x^2` (hoặc `x`).
       - Nếu `cx > 0` $\to$ xuất `(x - <cx>)^2`.
       - Nếu `cx < 0` $\to$ xuất `(x + <|cx|>)^2` (tuyệt đối không để xuất `x - -2`).
     - Dùng `\__fastgeo_format_number:nnnN` với chế độ `{surd}{4}` cho $a^2, b^2, 2p$ thay vì `round(..., 4)` thô.

---

### Task 2.3: Sửa lỗi Điểm giữa cung (`_mid`), Chu vi Vành khăn (`annulus`) và Giao điểm 2 đường thẳng 3D
1. **Điểm giữa cung trong `\GeoArc` ([`fastgeo.sty#L10146-L10149`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L10146-L10149)) và `\GeoSector` ([`fastgeo.sty#L10346-L10350`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L10346-L10350)):**
   - Thay `0.5 * (\l__fastgeo_arc_start_fp + \l__fastgeo_arc_end_fp)` bằng:
     `\l__fastgeo_arc_start_fp + 0.5 * \l__fastgeo_arc_span_fp`
   - Tương tự ở `\GeoSector` (dòng 10348–10349), thay `0.5 * (\l__fastgeo_sec_start_fp + \l__fastgeo_sec_end_fp)` bằng:
     `\l__fastgeo_sec_start_fp + 0.5 * \l__fastgeo_sec_span_fp`
2. **Chu vi hình vành khăn (`annulus`) khi góc quét bằng $360^\circ$ ([`fastgeo.sty#L10314-L10318`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L10314-L10318)):**
   - Sửa công thức `\l__fastgeo_sec_peri_fp` trong nhánh `{annulus}`:
     ```latex
     \fp_set:Nn \l__fastgeo_sec_peri_fp
       {
         (\l__fastgeo_sec_r_fp + \l__fastgeo_sec_rin_fp) * \l__fastgeo_sec_span_fp * pi / 180 +
         ( abs(\l__fastgeo_sec_span_fp - 360) < 1e-7 ? 0 : 2 * abs(\l__fastgeo_sec_r_fp - \l__fastgeo_sec_rin_fp) )
       }
     ```
3. **Giao điểm 2 đường thẳng 3D ([`fastgeo.sty#L2845-L2869`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L2845-L2869)):**
   - Sau dòng 2846 (`\fp_set:Nn \l__fastgeo_tri_sc_fp ...`), kiểm tra `\fp_compare:nNnTF { abs(\l__fastgeo_tri_sc_fp) } < { 1e-11 }`:
     - Nếu `< 1e-11` (hai đường thẳng 3D song song): phát cảnh báo `\__fastgeo_issue:nnn { degenerate } { 3D~lines~are~parallel } {}` và đặt tọa độ bằng `nan` (dùng `\__fastgeo_fp_quiet:`).
     - Nếu `>= 1e-11`: sau khi tính `t_fp` và `s_fp`, tính khoảng cách bình phương giữa hai điểm gần nhất trên hai đường thẳng. Nếu khoảng cách $> 10^{-6}$ (hai đường thẳng chéo nhau — skew lines), phát cảnh báo `\__fastgeo_issue:nnn { degenerate } { 3D~lines~are~skew~and~do~not~intersect } {}` (nhưng vẫn giữ tọa độ trung điểm đoạn vuông góc chung để không làm hỏng hình vẽ).

---

## PHA 3 (Ưu Tiên 3): Tối Ưu Hóa Bộ Nhớ, Phạm Vi Biến & Hoàn Thiện Hệ Thống

### Task 3.1: Sửa lỗi phạm vi hủy hàm Pending trong `\__fastgeo_cache_force:n` và thêm `\RequirePackage{amsmath}`
1. **Tại [`fastgeo.sty#L17`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L17) (đầu file):**
   - Ngay sau `\ProvidesExplPackage ...`, thêm dòng:
     `\RequirePackage{amsmath}`
     (Vì môi trường `\begin{cases}...\end{cases}` được sử dụng ở dòng 1312).
2. **Tại [`fastgeo.sty#L341-L349`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L341-L349) (`\__fastgeo_cache_force:n`):**
   - Vấn đề: `\cs_undefine:c` chỉ có tác dụng cục bộ (local), nên khi gọi bên trong `\begin{tikzpicture}`, hàm pending vẫn tồn tại sau khi đóng môi trường. Trong `expl3` không nên dùng `\cs_undefine:c` cho biến đã gán toàn cục bằng `\cs_gset_eq:cN`.
   - **Cách sửa chuẩn `expl3`:** Thay vì kiểm tra `\cs_if_exist:cT`, ta gán toàn cục về `\scan_stop:` sau khi chạy xong và kiểm tra không tương đương `\scan_stop:`:
     ```latex
     \cs_new_protected:Npn \__fastgeo_cache_force:n #1
       {
         \cs_if_exist:cT { __fastgeo_pending_ #1 :n }
           {
             \cs_if_eq:cNF { __fastgeo_pending_ #1 :n } \scan_stop:
               {
                 \prop_set_eq:Nc \l__fastgeo_lazy_prop { g_fastgeo_str_ #1 _prop }
                 \use:c { __fastgeo_pending_ #1 :n } {#1}
                 \cs_gset_eq:cN { __fastgeo_pending_ #1 :n } \scan_stop:
                 \prop_map_inline:Nn \l__fastgeo_lazy_prop
                   { \prop_gput:cnn { g_fastgeo_str_ #1 _prop } {##1} {##2} }
               }
           }
       }
     ```

---

### Task 3.2: Sửa lỗi rò rỉ thuộc tính `cx` trong `\GeoExportTikZ` khi tái sử dụng tên đối tượng
- **Vị trí:** [`fastgeo.sty#L10670-L10681`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L10670-L10681) và [`L76-L91`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L76-L91).
- **Bản chất lỗi:** `\GeoExportTikZ` kiểm tra `\__fastgeo_fp_if_exist:eeTF { \l__fastgeo_pr_id_tl } {cx}` để phân biệt đường tròn/mặt cầu với điểm. Nếu tên `C` từng là đường tròn rồi sau đó được định nghĩa lại thành điểm (`\GeoPoint{C}{...}`), biến `g_fastgeo_obj_C_cx_fp` vẫn tồn tại nên `\GeoExportTikZ` lấy nhầm `(cx, cy)` cũ!
- **Cách sửa đơn giản và triệt để nhất:**
  - Tại [`fastgeo.sty#L10671`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L10671): Thay vì kiểm tra sự tồn tại của thanh ghi `cx`, hãy kiểm tra xem đối tượng có phải là `point` hay `vector` không (hoặc kiểm tra thanh ghi `cx` chỉ khi kiểu đối tượng là `circle`/`sphere`/`conic`/`arc`/`sector`), hoặc đơn giản hơn: trong `\__fastgeo_store_point_fp:nnnnn` (dòng 76), nếu `g_fastgeo_obj_#1_cx_fp` tồn tại thì đặt nó bằng `nan`, và tại dòng 10671 kiểm tra thêm `!\fp_if_nan_p:n { \__fastgeo_fp_ref:ee { \l__fastgeo_pr_id_tl } {cx} }`:
    ```latex
    % Trong \__fastgeo_store_point_fp:nnnnn (dòng 80):
    \__fastgeo_fp_if_exist:nnT {#1} {cx}
      { \__fastgeo_fp_set:nnn {#1} {cx} { nan } }
    ```
    Và tại dòng 10671 của `\GeoExportTikZ`:
    ```latex
    \bool_lazy_and:nnTF
      { \__fastgeo_fp_if_exist_p:ee { \l__fastgeo_pr_id_tl } {cx} }
      { !\fp_if_nan_p:n { \__fastgeo_fp_ref:ee { \l__fastgeo_pr_id_tl } {cx} } }
      {
        \fp_set:Nn \l__fastgeo_tk_x_fp { \__fastgeo_fp_ref:ee { \l__fastgeo_pr_id_tl } {cx} }
        \fp_set:Nn \l__fastgeo_tk_y_fp { \__fastgeo_fp_ref:ee { \l__fastgeo_pr_id_tl } {cy} }
        \fp_set:Nn \l__fastgeo_tk_z_fp { \__fastgeo_fp_ref:ee { \l__fastgeo_pr_id_tl } {cz} }
      }
      {
        \fp_set:Nn \l__fastgeo_tk_x_fp { \__fastgeo_fp_ref:ee { \l__fastgeo_pr_id_tl } {x} }
        \fp_set:Nn \l__fastgeo_tk_y_fp { \__fastgeo_fp_ref:ee { \l__fastgeo_pr_id_tl } {y} }
        \fp_set:Nn \l__fastgeo_tk_z_fp { \__fastgeo_fp_ref:ee { \l__fastgeo_pr_id_tl } {z} }
      }
    ```

---

### Task 3.3: Nâng cấp Bộ nhận diện Căn thức (Surd Reconstructor) tại [`fastgeo.sty#L952-L1039`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L952-L1039)
- **Bản chất hạn chế:** Hiện tại dòng 952 và 1016 chỉ dò `b \in {2, 3, 5, 6, 7, 10}`, bỏ sót các căn rất phổ biến như $\sqrt{11}, \sqrt{13}, \sqrt{14}, \sqrt{15}, \sqrt{17}, \sqrt{19}, \sqrt{21}, \sqrt{22}, \sqrt{23}, \sqrt{26}, \sqrt{29}, \sqrt{30}, \sqrt{31}, \sqrt{33}, \sqrt{34}, \sqrt{35}, \sqrt{37}, \sqrt{38}, \sqrt{39}, \sqrt{41}, \sqrt{42}, \sqrt{43}, \sqrt{46}, \sqrt{47}, \sqrt{51}$.
- **Cách nâng cấp an toàn, nhanh ($O(1)$) không cần vòng lặp dò từng căn:**
  - Nếu một số dương $x$ có dạng $\frac{a\sqrt{b}}{c}$ (với $b$ là số nguyên không chia hết cho số chính phương $>1$), thì bình phương của nó là số hữu tỉ:
    $$x^2 = \frac{P}{Q}, \quad \gcd(P, Q) = 1$$
    Khi đó:
    $$\frac{\sqrt{P}}{\sqrt{Q}} = \frac{\sqrt{P \cdot Q}}{Q}$$
  - Tuy nhiên, để giữ sự đơn giản tuyệt đối cho Gemini 3.8 Flash và không phải viết hàm phân tích thừa số nguyên tố trong `expl3`:
    - Mở rộng danh sách hằng số ở dòng 952 và 1016 thành các số nguyên không chính phương thông dụng nhất trong hình học tọa độ:
      `{ 2, 3, 5, 6, 7, 10, 11, 13, 14, 15, 17, 19, 21, 22, 23, 26, 29, 30, 33, 34, 35, 37, 41 }`
    - Nhưng **thêm bộ lọc nhanh trước vòng lặp**: Gọi `\__fastgeo_cf_rational:nn { (\l__fastgeo_fmt_val_fp)^2 } { 2500 }` trước!
      - Nếu $x^2$ **không phải** là số hữu tỉ ($\l__fastgeo_cf_found_bool = \text{false}$), thì chắc chắn $x$ không thể có dạng $\frac{a\sqrt{b}}{c}$ với bất kỳ $b$ nguyên nào $\to$ **bỏ qua luôn vòng lặp dò căn thức**, nhảy thẳng tới làm tròn số thập phân!
      - Cách này vừa giúp nhận diện được toàn bộ 24 căn thức phổ biến ($\sqrt{13}, \sqrt{17}, \dots$), vừa làm tốc độ định dạng đối với các số thực bất kỳ **nhanh gấp 5 lần** so với hiện tại (chỉ chạy CF 1 lần trên $x^2$ thay vì chạy 6 lần chia cho $\sqrt{b}$!).

---

## PHA 4: Quy Trình Kiểm Thử Xác Nhận Sau Khi Sửa (Verification Checklist)

Sau khi hoàn tất cả 3 Pha trên, Agent thực thi cần chạy kiểm thử trên các file `.tex` có sẵn trong thư mục gốc để xác nhận không có lỗi cú pháp `expl3` và các kết quả toán học đã chính xác:

1. **Chạy kiểm thử Conic, Arc & Sector:**
   - Biên dịch `pdflatex -interaction=nonstopmode test_conics_regions.tex`
   - Kiểm tra kết quả:
     - `E1` (`a=4, b=3, angle=30`): bán trục lớn phải in ra `4`, bán trục nhỏ `3` (trước đây bị in sai thành `2` và `1`).
     - `H1` (`a=3, b=4`): bán trục thực phải in ra `3`, bán trục ảo `4` (trước đây bị in sai thành `1` và `1`).
     - `P1` (`p=2`): tham số tiêu phải in ra `2` (trước đây bị in sai thành `1`).
     - `Arc1` (`radius=5, start-angle=30, end-angle=150`): bán kính phải là `5`, góc quét `120` (trước đây bị in sai thành `r=1, span=90`).
2. **Chạy kiểm thử Tam giác dẫn xuất, Phép biến hình Olympic & Bộ giải Apollonius:**
   - Biên dịch lần lượt:
     - `pdflatex -interaction=nonstopmode test_derived_triangles.tex`
     - `pdflatex -interaction=nonstopmode test_olympic_transforms.tex`
     - `pdflatex -interaction=nonstopmode test_apollonius_solvers.tex`
     - `pdflatex -interaction=nonstopmode test_advanced_transformations.tex`
     - `pdflatex -interaction=nonstopmode test_random_generators.tex`
   - Đảm bảo tất cả các lệnh kết thúc với `Output written on ... (0 errors)` và không có lỗi `! Missing number` hay `! Arithmetic overflow`.
