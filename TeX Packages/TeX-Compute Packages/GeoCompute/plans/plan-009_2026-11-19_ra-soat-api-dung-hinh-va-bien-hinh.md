# Báo cáo Rà soát Kỹ thuật: API Dựng hình Cơ bản & Hệ thống Phép Biến hình (`fastgeo` v2.4.0)

- **Mã báo cáo:** `rev-001`
- **Ngày rà soát:** `2026-11-19`
- **Phiên bản mã nguồn đối chiếu:** `fastgeo.sty` v2.4.0 (`src/fastgeo-transform.code.tex`, `src/fastgeo-extra.code.tex`, `src/fastgeo-line.code.tex`, `src/fastgeo-point.code.tex`, `src/fastgeo-solve.code.tex`, `src/fastgeo-solve-main.code.tex`, `src/fastgeo-solve-coords.code.tex`, `src/fastgeo-core.code.tex`)
- **Tài liệu đối chiếu:** `api/api-002_fastgeo-user-reference.md`

---

## 1. Tóm tắt Điều hành (Executive Summary)

| # | Câu hỏi / Hạng mục rà soát | Kết luận theo mã nguồn thật | Nguyên nhân gây hiểu nhầm / Lỗi phát hiện |
|---|---|---|---|
| **1** | `\GeoPerpendicularLineFromPoints`: `perpendicular-to` có nhận object `line` không? | **KHÔNG.** Bắt buộc nhận danh sách đúng **2 điểm** `{A,B}`. | Thiết kế có chủ ý (đúng như tên `*FromPoints`). Muốn truyền object `line` (2D) hoặc `plane` (3D) phải dùng `\GeoLine{id=..., point=P, perp-to=L}`. |
| **2** | `\GeoCircumcenterFromPoints`: Chỉ lưu `radius`, không lưu `center`? | **KHÔNG ĐÚNG.** Lệnh **luôn lưu tâm ngoại tiếp** (kiểu `point`) vào `id=<O>` (hoặc đối số vị trí `#1`); `radius=<R>` chỉ là khóa **tùy chọn** để lưu thêm bán kính dạng `scalar`. | Tên lệnh tập trung vào `Circumcenter`, khóa lưu tâm là `id=` (không phải `center=`), còn khóa `radius=` xuất hiện tường minh trong cú pháp nên dễ nhìn lướt thành chỉ lưu bán kính. |
| **3** | `\GeoPointBarycentric`: Chỉ nhận 3 điểm – 3 trọng số? | **ĐÚNG.** Bắt buộc đúng **3 đỉnh tam giác** (`triangle=T` hoặc `in/of={A,B,C}`) và đúng **3 trọng số**. | Muốn tính tâm tỉ cự cho **$n$ điểm – $n$ trọng số** bất kỳ ($n \ge 1$, hỗ trợ cả 2D/3D) phải dùng `\GeoPoint{id=G, type=barycenter, of={A,B,C,D}, weights={1,2,3,4}}`. |
| **4** | `\GeoReflection` chỉ dành cho `point`? Khác gì `\GeoPointReflection`? | **KHÔNG.** `\GeoReflection` và `\GeoPointReflection` là **hai tên đồng nghĩa 100%**, đều hỗ trợ đủ `point`, `line`, `circle`, `object`. Riêng `\GeoPointReflect` (không có `-ion`) là lệnh legacy khác chỉ dành cho `point`. | **Lỗi tài liệu (`api-002`):** Khối cú pháp của `\GeoReflection` (dòng 2776) chỉ ghi 1 dòng ví dụ `point=`, thiếu `line=` và `circle=` như `\GeoRotation`/`\GeoTranslation`. |
| **5** | `\GeoGlideReflection` không dành cho `line`, chỉ cho `point` và `circle`? | **KHÔNG.** Mã nguồn hỗ trợ đầy đủ **`point`, `line`, `circle`, `object`** giống hệt 5 phép biến hình phẳng khác. | **2 vấn đề:** (1) **Lỗi tài liệu (`api-002`):** dòng 2909–2910 bỏ sót `line=` và dòng 2925 ghi `Kết quả: point.`; (2) **BUG mã nguồn:** xung đột khóa `line=` khi dùng `line=` làm trục phản xạ! |
| **6** | Rà soát tổng thể toàn bộ hệ thống phép biến hình | Phát hiện **7 lỗi / lỗ hổng kiến trúc trong mã nguồn** (3 mức Nghiêm trọng, 3 mức Trung bình, 1 mức Thấp) và **6 sai lệch trong tài liệu `api-002`**. | Chi tiết tại Mục 3 và Mục 4 bên dưới. |

---

## 2. Giải đáp Chi tiết 5 Câu hỏi Rà soát

### 2.1. `\GeoPerpendicularLineFromPoints` — Vì sao `perpendicular-to` chỉ nhận 2 điểm?

- **Bằng chứng mã nguồn:**
  - `src/fastgeo-extra.code.tex:395–408`: Khóa `perpendicular-to` trong họ `fastgeo/cons` được khai báo là `.clist_set:N = \l__fastgeo_cons_perp_clist`.
  - `src/fastgeo-extra.code.tex:476–488` (`\__fastgeo_kv_perp_line:nn`): Kiểm tra nghiêm ngặt độ dài danh sách phải bằng **2**:
    ```latex
    \__fastgeo_cons_need_list:Nnnn \l__fastgeo_cons_perp_clist
      { GeoPerpendicularLineFromPoints } { perpendicular-to } { 2 }
    ```
  - `src/fastgeo-extra.code.tex:118–131` (`\__fastgeo_cmd_perp_line:nnnn`): Đọc trực tiếp tọa độ `x`, `y` của 2 điểm `#3`, `#4` để tính vector chỉ phương $\vec{u} = (x_B - x_A, y_B - y_A)$ rồi lưu đường 2D có pháp tuyến $(u_x, u_y)$ đi qua điểm `#2`.
- **Kết luận:**
  - **Đúng:** `perpendicular-to` trong `\GeoPerpendicularLineFromPoints` **không** chấp nhận object `line`; nếu truyền `perpendicular-to=L` (chỉ có 1 phần tử), lệnh sẽ báo lỗi thiếu phần tử.
  - **Lệnh thay thế đúng khi đã có object `line` (hoặc `plane` 3D):** Dùng `\GeoLine` ở chế độ 5 (`src/fastgeo-line.code.tex:948–982`):
    ```latex
    % 2D: đường qua P vuông góc với object đường thẳng L
    \GeoLine{id=H, point=P, perp-to=L}

    % 3D: đường qua P vuông góc với object mặt phẳng Pl
    \GeoLine{id=N, point=P, perp-to=Pl}
    ```
- **Ghi chú thiết kế (DX):** Đúng là có sự không nhất quán nhỏ về tên khóa giữa hai lệnh (`perpendicular-to={<A>,<B>}` ở `\GeoPerpendicularLineFromPoints` so với `perp-to=<L>` ở `\GeoLine`). Tuy nhiên, việc `\GeoPerpendicularLineFromPoints` chỉ nhận 2 điểm là đúng với hậu tố `*FromPoints` của nó.

---

### 2.2. `\GeoCircumcenterFromPoints` — Lưu tâm (`center`) hay chỉ lưu bán kính (`radius`)?

- **Bằng chứng mã nguồn:**
  - `src/fastgeo-extra.code.tex:490–499` (`\__fastgeo_kv_circumcenter:nn`): Parse `id`, `of={A,B,C}`, và `radius` (tùy chọn), rồi gọi `\__fastgeo_cmd_circumcenter_dispatch:VVV \l__fastgeo_cons_id_tl \l__fastgeo_cons_radius_tl ...`.
  - `src/fastgeo-extra.code.tex:183–192` (`\__fastgeo_cmd_circumcenter:nnnnn`):
    ```latex
    % Dòng 183: LUÔN lưu tâm ngoại tiếp (point 2D) vào ID #1 (chính là id=<O>)
    \__fastgeo_save_point:nnnnn {#1} {2} { \l__fastgeo_sol_x_fp } { \l__fastgeo_sol_y_fp } {0}

    % Dòng 184–192: CHỈ khi có khóa radius=<R> (hoặc [<R>]) mới lưu thêm scalar bán kính
    \tl_if_novalue:nF {#2}
      {
        \tl_if_blank:nF {#2}
          {
            \fp_set:Nn \l__fastgeo_math_s_fp { sqrt(...) }
            \__fastgeo_save_scalar:nn {#2} { \l__fastgeo_math_s_fp }
          }
      }
    ```
- **Kết luận:**
  - `\GeoCircumcenterFromPoints` **LUÔN lưu tâm ngoại tiếp** dưới dạng đối tượng `point` 2D với tên định danh chính là `id=<O>` (truy cập bằng `O.x`, `O.y`).
  - Khóa `radius=<R>` là **tùy chọn**; nếu cung cấp, lệnh lưu thêm một đối tượng `scalar` riêng mang tên `<R>` (truy cập bằng `\GeoPrint{R}` hoặc `R.val`).
  - Nếu 3 điểm thẳng hàng, lệnh phát cảnh báo `degenerate` và lưu điểm `O` với tọa độ không xác định (`nan` hoặc `0` tùy chế độ), đồng thời **không** tạo scalar `radius`.
  - Nếu muốn dựng hẳn **đường tròn ngoại tiếp** (lưu cả `cx`, `cy`, `r` trong một đối tượng `circle` duy nhất), dùng `\GeoCircle{id=C, through={A,B,C}}`.

---

### 2.3. `\GeoPointBarycentric` — Có phải chỉ nhận 3 điểm và 3 trọng số?

- **Bằng chứng mã nguồn:**
  - `src/fastgeo-solve-coords.code.tex:590–593`:
    ```latex
    \NewDocumentCommand \GeoPointBarycentric { m }
      { \GeoPoint{ type = barycentric, #1 } }
    ```
  - `src/fastgeo-solve-coords.code.tex:346–369` (`\__fastgeo_solve_barycentric_pt:`):
    - Gọi `\__fastgeo_pt_resolve_triangle_vertices:` — chỉ lấy đúng 3 đỉnh `A`, `B`, `C` (từ `triangle=T` hoặc `in={A,B,C}` / `of={A,B,C}`).
    - Kiểm tra cứng số lượng trọng số phải bằng 3 (dòng 357):
      ```latex
      \int_compare:nNnTF { \clist_count:N \l__fastgeo_pt_bary_clist } = { 3 }
      ```
      Nếu khác 3 (ví dụ 2 hoặc 4 trọng số), lệnh báo lỗi `degenerate`: `type=barycentric needs three weights (barycentric={u,v,w} or weights={u,v,w})`.
    - Chấp nhận 3 tên khóa đồng nghĩa cho danh sách trọng số: `barycentric=`, `weights=`, hoặc `pos=`.
- **Kết luận:**
  - **Đúng:** `\GeoPointBarycentric` (và `\GeoPoint{type=barycentric}`) chỉ dùng cho **tọa độ tỉ cự trong tam giác** (đúng 3 đỉnh – 3 trọng số; hỗ trợ cả 2D và 3D).
  - **Muốn dựng tâm tỉ cự tổng quát cho $n$ điểm – $n$ trọng số ($n \ge 1$, 2D/3D):** Dùng `\GeoPoint{type=barycenter, ...}` (`src/fastgeo-point.code.tex:1425–1469`):
    ```latex
    \GeoPoint{id=G, type=barycenter, of={A,B,C,D}, weights={1,2,3,4}}
    ```
    Chế độ `type=barycenter` lặp qua toàn bộ danh sách `of={...}`, tự suy luận chiều 2D/3D, chấp nhận `barycentric=` làm đồng nghĩa của `weights=`, và nếu danh sách trọng số ngắn hơn số điểm thì tự điền trọng số mặc định bằng `1`.

---

### 2.4. `\GeoReflection` vs `\GeoPointReflection` vs `\GeoPointReflect` vs `\GeoRotation`/`\GeoTranslation`

- **Bằng chứng mã nguồn:**
  1. `src/fastgeo-transform.code.tex:295–306`:
     ```latex
     \NewDocumentCommand \GeoTranslation     { m } { \__fastgeo_xf_run:nn { translation }      {#1} }
     \NewDocumentCommand \GeoPointReflection { m } { \__fastgeo_xf_run:nn { reflection }       {#1} }
     \NewDocumentCommand \GeoReflection      { m } { \__fastgeo_xf_run:nn { reflection }       {#1} }
     \NewDocumentCommand \GeoHomothety       { m } { \__fastgeo_xf_run:nn { homothety }        {#1} }
     \NewDocumentCommand \GeoRotation        { m } { \__fastgeo_xf_run:nn { rotation }         {#1} }
     \NewDocumentCommand \GeoGlideReflection { m } { \__fastgeo_xf_run:nn { glide-reflection } {#1} }
     ```
  2. `src/fastgeo-extra.code.tex:597–605` (lệnh thứ ba rất dễ nhầm tên):
     ```latex
     \NewDocumentCommand \GeoPointReflect { O{} m }
       {
         \tl_if_in:nnTF {##2} { = }
           { \__fastgeo_kv_point_reflect:nn {##1} {##2} }
           { \__fastgeo_cmd_point_reflect:nnn {##2} }
       }
     ```
     Bên trong gọi `\GeoSolve{ type = reflect, point = ..., across = ..., point-out = ... }` (`src/fastgeo-extra.code.tex:113–116`).
- **Kết luận:**
  - `\GeoReflection` **KHÔNG** khác gì `\GeoPointReflection` — cả hai gọi cùng một thân hàm `\__fastgeo_xf_run:nn { reflection } {#1}`, và cùng chia sẻ cơ chế đa hình `point` / `line` / `circle` / `object` giống hệt `\GeoTranslation` và `\GeoRotation` (từ phiên bản 2.3).
  - Lý do tồn tại hai tên: `\GeoPointReflection` là tên cũ trước bản 2.3 (khi chỉ đối xứng được điểm); bản 2.3 mở rộng sang đường thẳng và đường tròn nên bổ sung tên đồng nghĩa ngắn gọn hơn là `\GeoReflection`.
  - Hỗ trợ cả **đối xứng tâm** (`center=<O>` hoặc `across=<O>`) lẫn **đối xứng trục** (`across=<L>`) lẫn **đối xứng mặt phẳng 3D** (chỉ cho điểm, `across=<Plane>`), vì `\__fastgeo_pt_execute_reflection:` (`src/fastgeo-point.code.tex:1908–1922`) chiếu điểm lên `across` (hoặc `center` nếu `across` rỗng) rồi tính $P' = 2H - P$.
  - **Cần phân biệt với lệnh thứ 3 là `\GeoPointReflect` (không có `-ion`):** Lệnh này thuộc gói macro dựng hình nhanh `fastgeo-extra`, chỉ dành cho **điểm** (hỗ trợ cả cú pháp vị trí `\GeoPointReflect{P'}{P}{L}` và key–value `id=, point=, across=`).
  - **Nguyên nhân gây hiểu nhầm trong tài liệu:** Ở `api/api-002_fastgeo-user-reference.md:2776`, khối **Cú pháp** của `\GeoReflection` chỉ liệt kê duy nhất 1 dòng `point=<P>`, bỏ sót 2 dòng `line=<L>` và `circle=<K>` (trong khi phần mô tả ở dòng 2779 và ví dụ ở dòng 2799 lại có dùng `circle=K`).

---

### 2.5. `\GeoGlideReflection` — Có dành cho `line` không?

- **Bằng chứng mã nguồn:**
  - `src/fastgeo-transform.code.tex:305–306`:
    ```latex
    \NewDocumentCommand \GeoGlideReflection { m }
      { \__fastgeo_xf_run:nn { glide-reflection } {#1} }
    ```
  - Khi truyền `line=<L1>` (hoặc `object=<L1>` với `L1` là `line2d`), `\__fastgeo_xf_run:nn` gọi `\__fastgeo_xf_run_plane:n { glide-reflection }` → `\__fastgeo_xf_move:n { glide-reflection }` (`lines 149–161`): lấy 2 điểm trên đường thẳng `L1`, biến hình từng điểm qua `\GeoPoint{type=glide-reflection, ...}`, rồi dựng đường thẳng ảnh đi qua 2 điểm ảnh đó.
- **Kết luận:**
  - **KHÔNG phải chỉ dành cho `point` và `circle`:** Mã nguồn `\GeoGlideReflection` **CÓ hỗ trợ đầy đủ `line=`** (miễn là trục phản xạ truyền qua `across=` hoặc `axis=`, ví dụ: `\GeoGlideReflection{id=L', line=L1, across=Axis, vector={2,0}}`).
  - **Nguyên nhân gây hiểu nhầm:**
    1. **Sai sót trong tài liệu (`api/api-002_fastgeo-user-reference.md`):** Khối Cú pháp (dòng 2909–2910) chỉ ghi `point=` và `circle=`, thiếu dòng `line=<L>`; và dòng 2925 ghi sai `**Kết quả:** point.` (thiếu `line` và `circle`).
    2. **BUG xung đột khóa `line=` nghiêm trọng trong mã nguồn** (xem **BUG-01** ở Mục 3.2 bên dưới): nếu người dùng truyền `line=<Axis>` làm trục phản xạ khi biến hình một điểm, `fastgeo-transform` sẽ hiểu nhầm `line=<Axis>` là *đối tượng đường thẳng cần biến hình*!

---

## 3. Rà soát Toàn diện Hệ thống các Phép Biến hình (Comprehensive Audit)

### 3.1. Bảng Ma trận Năng lực Thực tế (Đã kiểm chứng trên Mã nguồn)

| Lệnh / Cơ chế | File nguồn | Point 2D | Point 3D | Line 2D | Line 3D | Circle 2D | Sphere 3D | `object=` tự nhận dạng | Khóa tham số đặc thù |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `\GeoTranslation` | `fastgeo-transform:295` | Có | Có | Có | Không (cảnh báo) | Có | Không (cảnh báo) | Có | `vector={dx,dy[,dz]}` hoặc `vector=<V>` |
| `\GeoPointReflection` | `fastgeo-transform:297` | Có | Có | Có | Không (cảnh báo) | Có | Không (cảnh báo) | Có | `across=<O\|L\|Pl>` hoặc `center=<O>` |
| `\GeoReflection` | `fastgeo-transform:299` | Có | Có | Có | Không (cảnh báo) | Có | Không (cảnh báo) | Có | Đồng nghĩa 100% với `\GeoPointReflection` |
| `\GeoPointReflect` | `fastgeo-extra:599` | Có | Có | Không | Không | Không | Không | Không | Vị trí `{P'}{P}{L}` hoặc `id=, point=, across=` |
| `\GeoHomothety` | `fastgeo-transform:301` | Có | Có | Có | Không (cảnh báo) | Có | Không (cảnh báo) | Có | `center=<O>`, `ratio=<k>` |
| `\GeoRotation` | `fastgeo-transform:303` | Có | Có (`axis=`) | Có | Không (cảnh báo) | Có | Không (cảnh báo) | Có | `center=<O>` (mặc định `(0,0)`), `angle=<deg>`, `axis=` (3D point) |
| `\GeoGlideReflection` | `fastgeo-transform:305` | Có | Có | Có | Không (cảnh báo) | Có | Không (cảnh báo) | Có | `across=<L>` / `axis=<L>` (**tránh `line=`!**), `vector=` |
| `\GeoInversion` | `fastgeo-transform:307` | Có (`point=`) | Có (`point=`, `sphere=`) | Có | **BUG-04** | Có (`object=`) | **BUG-04** | **BUG-02** (lỗi với Point!) | `circle=<K>` là đường tròn nghịch đảo; đường tròn bị biến hình **bắt buộc** dùng `object=` |
| `\GeoPoint{type=spiral}` | `fastgeo-point:1562` | Có | Không | Không | Không | Không | Không | Không | `center=<O>`, `angle=<deg>`, `ratio=<k>` (chưa có lệnh `\GeoSpiral`) |

---

### 3.2. Danh sách 7 Lỗi & Lỗ hổng Kiến trúc Phát hiện trong Mã nguồn

#### [BUG-01 | Nghiêm trọng] Xung đột khóa `line=` trong `\GeoGlideReflection`
- **Vị trí:** `src/fastgeo-transform.code.tex:38–46`, `91–95` xung đột với `src/fastgeo-solve.code.tex:2073–2078`.
- **Cơ chế lỗi:**
  - Trong `\__fastgeo_solve_glide_reflection_pt:` (`fastgeo-solve.code.tex:2076`), khóa `line=` được hỗ trợ làm bí danh cho trục phản xạ (`across=` / `axis=` / `line=`).
  - Tuy nhiên, khi gọi qua `\GeoGlideReflection{id=P', point=P, line=Axis, vector={2,0}}`:
    1. `\keys_set_known:nnN { fastgeo/xf }` nuốt mất khóa `line=Axis` vào `\l__fastgeo_xf_line_tl` (không còn trong `\l__fastgeo_xf_rest_tl`).
    2. `\__fastgeo_xf_find:n { true }` chạy tuần tự: đặt `obj=P, kind=point` (dòng 88–89), rồi ngay lập tức **ghi đè** thành `obj=Axis, kind=line` (dòng 93–94)!
    3. Kết quả: thay vì biến hình điểm `P` qua trục `Axis`, lệnh tưởng người dùng muốn biến hình đường thẳng `Axis` với trục phản xạ **rỗng** → lỗi đối tượng không tồn tại / kết quả sai hoàn toàn!
- **Cách tránh tạm thời:** Luôn dùng `across=<Axis>` hoặc `axis=<Axis>`, tuyệt đối không dùng `line=` làm trục trong `\GeoGlideReflection`.

#### [BUG-02 | Nghiêm trọng] `\GeoInversion` hỏng khi truyền điểm qua khóa `object=<P>`
- **Vị trí:** `src/fastgeo-transform.code.tex:273–278` đối chiếu `src/fastgeo-solve.code.tex:47–97` và `src/fastgeo-solve-main.code.tex:497–522`.
- **Cơ chế lỗi:**
  - Trong `\__fastgeo_xf_run:nn` (6 lệnh kia, dòng 187–189), khi người dùng dùng `object=P` cho một điểm, code có bước dịch `object=P` thành `point=P` trước khi gọi `\GeoPoint`.
  - Nhưng trong `\__fastgeo_xf_invert:nn` (`fastgeo-transform.code.tex:273–274`):
    ```latex
    \tl_if_eq:NnTF \l__fastgeo_xf_kind_tl { point }
      { \GeoSolve { type = inversion , #2 } }
    ```
    Code **không hề** chuyển `object=P` thành `point=P`!
  - Trong khi đó, họ khóa `fastgeo/solve` (`fastgeo-solve.code.tex:47–97`) **không có khóa `object=`** → `object=P` bị bỏ qua/báo khóa lạ, `\l__fastgeo_sv_point_tl` rỗng, nên `\__fastgeo_geosolve_inversion:` (`fastgeo-solve-main.code.tex:503–514`) rơi vào nhánh `circle` và đem **chính đường tròn nghịch đảo `circle=<K>`** đi nghịch đảo!!
- **Hậu quả:** `\GeoInversion{id=P', object=P, circle=K}` (cú pháp được chính comment ở `fastgeo-transform.code.tex:4` khẳng định là hợp lệ) bị lỗi nặng và trả ra đối tượng sai bản chất.

#### [BUG-03 | Nghiêm trọng] Nhận diện kiểu đối tượng bằng duck-typing (`r`/`a`) trong `\__fastgeo_xf_detect:` gây nhận diện sai hàng loạt đối tượng
- **Vị trí:** `src/fastgeo-transform.code.tex:72–81` đối chiếu `src/fastgeo-core.code.tex:271–401`.
- **Cơ chế lỗi:**
  ```latex
  \cs_new_protected:Npn \__fastgeo_xf_detect:
    {
      \__fastgeo_fp_if_exist:enTF { \l__fastgeo_xf_obj_tl } { r }
        { \tl_set:Nn \l__fastgeo_xf_kind_tl { circle } }
        {
          \__fastgeo_fp_if_exist:enTF { \l__fastgeo_xf_obj_tl } { a }
            { \tl_set:Nn \l__fastgeo_xf_kind_tl { line } }
            { \tl_set:Nn \l__fastgeo_xf_kind_tl { point } }
        }
    }
  ```
  Trong `src/fastgeo-core.code.tex`, rất nhiều loại đối tượng **không phải** đường tròn/đường thẳng nhưng vẫn lưu thuộc tính `r` hoặc `a`:
  - `triangle` (`core:342, 351`) lưu cả `a` (cạnh $BC$) lẫn `r` (bán kính nội tiếp), và có `dim = 2` → truyền `object=T` (tam giác) bị nhận nhầm thành **`circle`** (vượt qua kiểm tra `dim = 2`, lấy tâm `cx=0, cy=0` và bán kính = bán kính nội tiếp của tam giác!).
  - `arc` (`core:386`) và `sector` (`core:401`) đều lưu `r` và `dim = 2` → bị biến thành một **đường tròn đầy đủ** (`circle`), mất góc đầu/cuối!
  - `conic` (`core:372`) lưu `a` (bán trục lớn) và `dim = 2` → bị nhận nhầm thành **`line`**, đọc `x0, y0, ux, uy` rỗng → phát sinh cảnh báo sai hoặc đường thẳng rác!
  - `scalar` / `vector` / `polygon` không có `r`, `a` → bị nhận nhầm thành `point`.
- **Nguyên nhân:** `fastgeo` đã có sẵn hàm tra cứu kiểu chính xác `\__fastgeo_get_type:n {#1}` (trả về `point`, `line2d`, `line3d`, `circle`, `sphere`, `triangle`, `conic`, `plane`, `arc`, `sector`, ...), nhưng `fastgeo-transform.code.tex` lại không dùng mà đi đoán bằng sự tồn tại của thuộc tính `r` và `a`.

#### [BUG-04 | Trung bình–Cao] `\GeoInversion` thiếu kiểm tra `dim = 2` cho đường thẳng và đường tròn
- **Vị trí:** `src/fastgeo-transform.code.tex:285–289` so với `lines 193–198`.
- **Cơ chế lỗi:**
  - 6 lệnh còn lại đi qua `\__fastgeo_xf_run_plane:n`, có kiểm tra `dim = 2` (dòng 195) và chặn `line3d`, `sphere`, `plane` với thông báo rõ ràng.
  - Ngược lại, `\__fastgeo_xf_invert:nn` gọi thẳng `\__fastgeo_xf_inv_line:` / `\__fastgeo_xf_inv_circle:` mà **không kiểm tra `dim = 2`** cho cả đối tượng bị nghịch đảo (`\l__fastgeo_xf_obj_tl`) lẫn đường tròn nghịch đảo (`\l__fastgeo_xf_circle_tl`).
  - Hậu quả: Nếu truyền `sphere` (có `r`, `dim=3`) hoặc `plane` (có `a`, `dim=3`) qua `object=`, hoặc truyền `sphere` vào `circle=`, lệnh âm thầm bỏ qua tọa độ `z` và tính theo công thức 2D sai lệch hoàn toàn.

#### [BUG-05 | Trung bình] Thiếu `id=` trong `\__fastgeo_xf_move:n` vẫn chạy tiếp và ghi đối tượng rỗng `{}`
- **Vị trí:** `src/fastgeo-transform.code.tex:149–172`.
- **Cơ chế lỗi:**
  ```latex
  \tl_if_empty:NT \l__fastgeo_xf_id_tl
    { \__fastgeo_issue:nnn { degenerate } { transformation~of~a~line~or~circle~needs~the~key~id } { } }
  \tl_if_eq:NnTF \l__fastgeo_xf_kind_tl { line } { ... } { ... }
  ```
  Khác với `\__fastgeo_xf_invert:nn` (dùng `\tl_if_empty:NTF` để dừng sớm ở dòng 279–281), `\__fastgeo_xf_move:n` chỉ dùng `\tl_if_empty:NT` để in cảnh báo rồi **vẫn chạy tiếp** phần tính toán và lưu kết quả vào ID rỗng `{}`.

#### [BUG-06 | Trung bình] Rò rỉ 4 đối tượng nội bộ `__fg_xf_p1`, `__fg_xf_p2`, `__fg_xf_q1`, `__fg_xf_q2` vào sổ đăng ký toàn cục
- **Vị trí:** `src/fastgeo-transform.code.tex:115, 155–164` → `src/fastgeo-core.code.tex:246–248`.
- **Cơ chế lỗi:**
  - Mỗi lần biến hình một `line` hoặc `circle`, `\__fastgeo_xf_image:nnnnn` tạo các điểm tạm `__fg_xf_p1`, `__fg_xf_p2`, `__fg_xf_q1`, `__fg_xf_q2` thông qua `\__fastgeo_save_point:nnnnn` và `\GeoPoint`.
  - Các hàm này gọi `\__fastgeo_register_obj:n`, ghi thẳng 4 ID nội bộ vào danh sách đối tượng đã đăng ký của người dùng (ảnh hưởng đến các tiện ích liệt kê đối tượng, export JSON/TikZ toàn bộ scene, hoặc tính bounding box tự động nếu có).

#### [BUG-07 | Thấp–Trung bình] Thiếu đối xứng API, ưu tiên khóa âm thầm & dead code
1. **Không có lệnh `\GeoSpiral` cho phép vị tự quay:** Phép vị tự quay đã có sẵn cho điểm tại `\GeoPoint{type=spiral, ...}` (`src/fastgeo-point.code.tex:1562–1578`), và phép tìm tâm vị tự quay có `\GeoSpiralCenter` (`src/fastgeo-solve.code.tex:2273`), nhưng lại **không có** `\GeoSpiral` trong `fastgeo-transform.code.tex` để áp dụng cho `line` và `circle` (dù mặt toán học hoàn toàn tương tự `\GeoRotation` + `\GeoHomothety` với `scale = |ratio|`).
2. **Ưu tiên âm thầm trong `\__fastgeo_xf_find:n` (`fastgeo-transform.code.tex:84–109`):** Nếu người dùng vô tình truyền đồng thời 2 khóa đối tượng (ví dụ `point=P, circle=C`), lệnh không báo lỗi mà âm thầm lấy khóa đứng sau theo thứ tự `object` > `circle` > `line` > `point`.
3. **Dead code `{spiral-center}` trong `fastgeo-point.code.tex`:** Nhánh `{spiral-center}` xuất hiện 2 lần trong cùng một `\str_case` ở dòng `2284` (`\__fastgeo_pt_execute_spiral_center:`) và dòng `2382` (`\__fastgeo_solve_spiral_center_pt:`); nhánh thứ hai không bao giờ được thực thi.

---

## 4. Rà soát Sai lệch Tài liệu (`api/api-002_fastgeo-user-reference.md`)

Đối chiếu trực tiếp mã nguồn `fastgeo` v2.4.0 với tài liệu `api/api-002_fastgeo-user-reference.md`, phát hiện **6 điểm cần hiệu đính** để tránh gây hiểu nhầm cho người dùng:

| Vị trí trong `api-002` | Lệnh | Sai lệch hiện tại | Nội dung đúng cần sửa |
|---|---|---|---|
| Dòng `2776` | `\GeoReflection` | Khối **Cú pháp** chỉ có 1 dòng `point=<P>`. | Bổ sung đủ 4 dạng: `point=<P>`, `line=<L>`, `circle=<K>`, `object=<id>` (và ghi rõ hỗ trợ cả `center=<O>` cho đối xứng tâm). |
| Dòng `2909–2910`, `2925` | `\GeoGlideReflection` | Khối **Cú pháp** chỉ có `point=` và `circle=` (thiếu `line=`); dòng **Kết quả** ghi `point.`. | Thêm dòng `\GeoGlideReflection{id=<L'>, line=<L>, across=<M>, vector={<dx>,<dy>}}`, sửa **Kết quả** thành `point, line hoặc circle`, và thêm cảnh báo **không dùng `line=` làm trục phản xạ** (dùng `across=` hoặc `axis=`). |
| Dòng `2701` | `\GeoTranslation` | Dòng **Kết quả** ghi `point.` (thiếu `line`, `circle`). | Sửa thành `point, line hoặc circle.` |
| Dòng `2874` | `\GeoHomothety` | Dòng **Kết quả** ghi `point.` (thiếu `line`, `circle`). | Sửa thành `point, line hoặc circle.` |
| Dòng `2979` | `\GeoInversion` | Dòng **Kết quả** ghi `point.` (thiếu `line`, `circle`). | Sửa thành `point, line hoặc circle.` (và cảnh báo tạm thời không truyền điểm qua `object=` do BUG-02). |
| Dòng `2741` | `\GeoRotation` | Ghi *"Dạng 3D với `axis` là của `\GeoPoint`."* dễ hiểu nhầm là `\GeoRotation` không chạy được 3D cho điểm. | Làm rõ: `\GeoRotation` **vẫn hỗ trợ điểm 3D với `axis=`** (vì nhánh `point` chuyển tiếp thẳng sang `\GeoPoint{type=rotation}`); chỉ riêng `line=` và `circle=` bị giới hạn ở 2D. |

---

## 5. Đề xuất Kế hoạch Khắc phục (Ưu tiên P0 → P2)

### P0 — Sửa ngay trong mã nguồn (`src/fastgeo-transform.code.tex`)
1. **Thay `\__fastgeo_xf_detect:` bằng `\__fastgeo_get_type:n`** (khắc phục **BUG-03**):
   - Chỉ chấp nhận `point`, `line2d`, `circle` (và `line3d`/`sphere` để báo lỗi 3D tường minh); phát cảnh báo `degenerate` / `invalid-type` nếu nhận `triangle`, `conic`, `arc`, `sector`, `plane`, `scalar` thay vì tính sai âm thầm.
2. **Sửa `\__fastgeo_xf_invert:nn` cho nhánh `object=<point>`** (khắc phục **BUG-02**):
   - Khi `kind = point` và `\l__fastgeo_xf_object_tl` khác rỗng, truyền `point = \exp_not:V \l__fastgeo_xf_object_tl` vào `\GeoSolve{ type = inversion, ... }` (giống cách `\__fastgeo_xf_run:nn` đã làm ở dòng 189).
3. **Thêm kiểm tra `dim = 2` trong `\__fastgeo_xf_invert:nn`** (khắc phục **BUG-04**) cho cả `\l__fastgeo_xf_obj_tl` và `\l__fastgeo_xf_circle_tl`.
4. **Ngăn xung đột `line=` trong `\GeoGlideReflection`** (khắc phục **BUG-01**):
   - Hoặc cảnh báo tường minh khi truyền cả `point=` lẫn `line=` trong `\__fastgeo_xf_find:n` (tránh ghi đè âm thầm), hoặc chuẩn hóa tài liệu & deprecation khóa `line=` làm trục ở `glide-reflection` (chỉ dùng `across=` / `axis=`).

### P1 — Sửa sạch lỗi phụ & đồng bộ tài liệu
5. **Đổi `\tl_if_empty:NT` thành `\tl_if_empty:NTF` trong `\__fastgeo_xf_move:n`** (khắc phục **BUG-05**) để dừng sớm khi thiếu `id=`.
6. **Cập nhật 6 mục sai lệch trong `api/api-002_fastgeo-user-reference.md`** (Mục 4), bổ sung ghi chú phân biệt:
   - `\GeoPerpendicularLineFromPoints` vs `\GeoLine{perp-to=...}`
   - `\GeoPointBarycentric` (3 điểm) vs `\GeoPoint{type=barycenter}` ($n$ điểm)
   - `\GeoReflection` = `\GeoPointReflection` (point/line/circle) vs `\GeoPointReflect` (point-only legacy).

### P2 — Cải tiến kiến trúc cho phiên bản kế tiếp (v2.5)
7. **Loại bỏ rò rỉ đối tượng tạm `__fg_xf_*`** (khắc phục **BUG-06**) bằng hàm lưu nội bộ không gọi `\__fastgeo_register_obj:n` hoặc xóa khỏi registry sau khi xong.
8. **Bổ sung `\GeoSpiral`** cho `point` / `line` / `circle` để hoàn thiện bộ phép biến hình đồng dạng phẳng, và dọn nhánh dead code `{spiral-center}` ở `src/fastgeo-point.code.tex:2382`.
