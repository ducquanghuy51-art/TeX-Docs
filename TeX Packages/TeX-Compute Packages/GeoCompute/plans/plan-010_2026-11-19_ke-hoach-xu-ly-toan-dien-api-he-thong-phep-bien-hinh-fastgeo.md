# KẾ HOẠCH THỰC THI KỸ THUẬT TOÀN DIỆN (`plan-001`)
## Xử lý Dứt điểm Lỗi Hệ thống Phép Biến hình, Chuẩn hóa Kiến trúc `expl3` & Đồng bộ Tài liệu API (`fastgeo` v2.4.1 $\to$ v2.5.0)

- **Mã kế hoạch:** `plan-001`
- **Ngày lập:** `2026-11-19`
- **Tài liệu gốc đối chiếu:** `reviews/rev-001_2026-11-19_ra-soat-api-dung-hinh-va-bien-hinh.md`
- **Phạm vi mã nguồn:** `src/fastgeo-transform.code.tex`, `src/fastgeo-point.code.tex`, `src/fastgeo-core.code.tex`, `src/fastgeo-solve.code.tex`
- **Phạm vi tài liệu & kiểm thử:** `api/api-001_fastgeo-developer-reference.md`, `api/api-002_fastgeo-user-reference.md`, `tests/`, `qa/qa.py`, `CHANGELOG.md`
- **Cam kết tương thích ngược:** $100\%$ tương thích với các cú pháp hợp lệ của `fastgeo` v2.4.0; không làm gãy bộ kiểm thử hiện hành trên `pdfLaTeX`, `XeLaTeX` và `LuaLaTeX`.

---

## 1. Tóm tắt Điều hành & Chiến lược Phát hành (Executive Strategy)

Dựa trên kết quả kiểm toán của `rev-001`, kế hoạch xử lý toàn bộ **7 lỗi/lỗ hổng mã nguồn (BUG-01 đến BUG-07)**, **6 sai lệch tài liệu `api-002`** và **4 điểm dễ gây nhầm lẫn về DX** được chia làm **2 đợt phát hành rõ ràng** để vừa vá nhanh các lỗi nghiêm trọng, vừa nâng cấp kiến trúc an toàn:

| Giai đoạn | Mục tiêu phiên bản | Trọng tâm kỹ thuật | Các hạng mục xử lý từ `rev-001` |
|---|---|---|---|
| **Phase 1 (P0)** | `v2.4.1` *(Patch)* | Vá triệt để 5 lỗi thực thi nghiêm trọng & trung bình trong `fastgeo-transform.code.tex` | `BUG-01`, `BUG-02`, `BUG-03`, `BUG-04`, `BUG-05`, `BUG-07.2` |
| **Phase 2 (P1)** | `v2.4.1` *(Patch)* | Hiệu đính 100% sai lệch & bổ sung hộp phân biệt DX trong tài liệu API | 6 mục sai lệch `api-002` + 4 ghi chú phân biệt DX |
| **Phase 3 (P2)** | `v2.5.0` *(Minor)* | Làm sạch bộ nhớ (chống rò rỉ registry), hoàn thiện đối xứng API & dọn dead code | `BUG-06`, `BUG-07.1` (`\GeoSpiral`), `BUG-07.3` (dead code) |
| **Phase 4 (QA)** | `v2.4.1` & `v2.5.0` | Xây dựng bộ kiểm thử hồi quy đa engine & xác minh bất biến hệ thống | 15 Test Cases (`TC-01` $\to$ `TC-15`) qua `qa/qa.py` |

---

## 2. Phase 1 (P0) — Vá Lỗi Cốt lõi trong `src/fastgeo-transform.code.tex`

> **Nguyên tắc kỹ thuật:** Mọi thay đổi trong Phase 1 tập trung vào tính **xác thực kiểu dữ liệu tường minh (Strict Type Dispatch)**, **chống xung đột khóa (Key Collision Guard)**, và **dừng sớm an toàn (Fail-Fast Guard)** mà không thay đổi chữ ký của bất kỳ lệnh công khai nào.

### Task 1.1 — Thay thế Duck-Typing bằng Tra cứu Kiểu Chính xác (Xử lý `BUG-03`)
- **Tệp & vị trí:** `src/fastgeo-transform.code.tex:72–81` (`\__fastgeo_xf_detect:`).
- **Vấn đề gốc:** Kiểm tra sự tồn tại của thuộc tính `r` và `a` làm nhận diện nhầm `triangle`/`arc`/`sector` thành `circle`, `conic` thành `line`, và `scalar`/`vector`/`polygon` thành `point`.
- **Giải pháp kỹ thuật chi tiết:**
  1. Thay thế hoàn toàn logic duck-typing trong `\__fastgeo_xf_detect:` bằng hàm tra cứu kiểu chính xác của lõi `\__fastgeo_get_type:n` (đã có sẵn trong `src/fastgeo-core.code.tex`).
  2. Ánh xạ chuẩn hóa bằng `\str_case:enF`:
     ```latex
     \cs_new_protected:Npn \__fastgeo_xf_detect:
       {
         \str_case:enF { \__fastgeo_get_type:n { \l__fastgeo_xf_obj_tl } }
           {
             { point }  { \tl_set:Nn \l__fastgeo_xf_kind_tl { point } }
             { line2d } { \tl_set:Nn \l__fastgeo_xf_kind_tl { line } }
             { line3d } { \tl_set:Nn \l__fastgeo_xf_kind_tl { line3d } }
             { circle } { \tl_set:Nn \l__fastgeo_xf_kind_tl { circle } }
             { sphere } { \tl_set:Nn \l__fastgeo_xf_kind_tl { sphere } }
           }
           {
             \tl_set:Nn \l__fastgeo_xf_kind_tl { unsupported }
           }
       }
     ```
  3. Tại điểm điều phối (`\__fastgeo_xf_run:nn` và `\__fastgeo_xf_invert:nn`):
     - Nếu `kind` là `line3d` hoặc `sphere`: phát cảnh báo tường minh (3D `line`/`sphere` chưa hỗ trợ cho phép biến hình phẳng) và dừng sớm, không ghi kết quả rác.
     - Nếu `kind` là `unsupported` (bao gồm `triangle`, `conic`, `arc`, `sector`, `plane`, `scalar`, `vector`, `polygon` hoặc ID chưa tồn tại): phát thông báo `wrong-type` / `unknown-object` (kèm tên kiểu thực tế từ `\__fastgeo_get_type:n`) và dừng sớm.

### Task 1.2 — Giải quyết Xung đột Khóa `line=` & Ưu tiên Âm thầm (Xử lý `BUG-01` & `BUG-07.2`)
- **Tệp & vị trí:** `src/fastgeo-transform.code.tex:38–46, 84–109` (`\__fastgeo_xf_find:n`), đối chiếu `src/fastgeo-solve.code.tex:2073–2078`.
- **Vấn đề gốc:**
  1. `\GeoGlideReflection{id=P', point=P, line=Axis, vector={2,0}}` bị nuốt `line=Axis` làm đối tượng đích và ghi đè `point=P`.
  2. Truyền đồng thời 2 khóa đối tượng (vd `point=P, circle=C`) không phát cảnh báo mà âm thầm chọn khóa đứng sau.
- **Giải pháp kỹ thuật chi tiết:**
  1. Mở rộng `\__fastgeo_xf_find:nn {#1} {#2}` (nhận thêm tên phép biến hình `#1` để xử lý ngoại lệ tương thích cho `glide-reflection`).
  2. Đếm chính xác số lượng khóa mục tiêu không rỗng trong tập `{point, line, circle, object}` bằng bộ đếm cục bộ `\l__fastgeo_xf_cnt_int`.
  3. **Xử lý riêng cho `glide-reflection` (tương thích ngược an toàn):**
     - Nếu `#1 = glide-reflection` và đồng thời có `point=` (không rỗng) + `line=` (không rỗng), trong khi `circle=` và `object=` đều rỗng:
       - Phát cảnh báo deprecation tường minh: *"`line=` as reflection axis in `\GeoGlideReflection` is deprecated; use `across=` or `axis=` instead."*
       - Giữ đối tượng cần biến hình là `point` (`obj = \l__fastgeo_xf_point_tl`, `kind = point`), đồng thời đẩy `across = \l__fastgeo_xf_line_tl` vào danh sách khóa chuyển tiếp `\l__fastgeo_xf_rest_tl`.
  4. **Xử lý chung cho mọi trường hợp còn lại khi `\l__fastgeo_xf_cnt_int > 1`:**
     - Phát thông báo `several-modes` / `conflicting-keys` tường minh (liệt kê các khóa bị trùng) thay vì ghi đè âm thầm, sau đó dừng sớm hoặc ưu tiên có kiểm soát theo chính sách `on-error`.
  5. **Xác thực kiểu tường minh khi người dùng chỉ định `point=`, `line=`, `circle=`:**
     - Nếu người dùng viết `line=K` (nhưng `K` thực chất là `circle`), kiểm tra chéo với `\__fastgeo_get_type:n` để bắt lỗi ngay từ đầu.

### Task 1.3 — Vá Nhánh `object=<point>` & Ràng buộc `dim = 2` trong `\GeoInversion` (Xử lý `BUG-02` & `BUG-04`)
- **Tệp & vị trí:** `src/fastgeo-transform.code.tex:265–290` (`\__fastgeo_xf_invert:nn`).
- **Vấn đề gốc:**
  1. `\GeoInversion{id=P', object=P, circle=K}` không dịch `object=P` thành `point=P` trước khi gọi `\GeoSolve{type=inversion, ...}`, dẫn tới lỗi biến đổi nhầm chính đường tròn nghịch đảo `K`.
  2. Không kiểm tra `dim = 2` cho đối tượng bị nghịch đảo (`obj`) và đường tròn nghịch đảo (`circle`), khiến `sphere` hoặc `plane` bị tính sai theo công thức 2D.
- **Giải pháp kỹ thuật chi tiết:**
  1. **Sửa nhánh `point` (`BUG-02`):**
     ```latex
     \tl_if_eq:NnTF \l__fastgeo_xf_kind_tl { point }
       {
         \tl_if_empty:NTF \l__fastgeo_xf_object_tl
           { \GeoSolve { type = inversion , #2 } }
           {
             \use:x
               {
                 \exp_not:N \GeoSolve
                   {
                     type = inversion ,
                     point = \exp_not:V \l__fastgeo_xf_object_tl ,
                     \exp_not:V \l__fastgeo_xf_rest_tl
                   }
               }
           }
       }
     ```
     *(Lưu ý: đảm bảo `id=` và `circle=` được giữ lại nguyên vẹn trong phần khóa chuyển tiếp khi tách `object=` ra khỏi `#2`).*
  2. **Bổ sung kiểm tra `dim = 2` (`BUG-04`):**
     - Trước khi gọi `\__fastgeo_xf_inv_line:` hoặc `\__fastgeo_xf_inv_circle:`, kiểm tra:
       - Đối tượng đích `\l__fastgeo_xf_obj_tl` phải có kiểu `line2d` hoặc `circle` (và `dim = 2`).
       - Đường tròn nghịch đảo `\l__fastgeo_xf_circle_tl` (nếu dùng `circle=`) phải tồn tại và có kiểu `circle` với `dim = 2` (từ chối `sphere` với thông báo rõ ràng rằng nghịch đảo `line`/`circle` chỉ hỗ trợ trong mặt phẳng 2D; nghịch đảo điểm 3D qua mặt cầu đi theo nhánh `point` + `sphere=`).

### Task 1.4 — Chặn Ghi Đối tượng ID Rỗng trong `\__fastgeo_xf_move:n` (Xử lý `BUG-05`)
- **Tệp & vị trí:** `src/fastgeo-transform.code.tex:149–172`.
- **Giải pháp kỹ thuật chi tiết:**
  - Chuyển đổi `\tl_if_empty:NT \l__fastgeo_xf_id_tl { ... }` thành `\tl_if_empty:NTF \l__fastgeo_xf_id_tl { \__fastgeo_issue:nnn { missing-id } { ... } { } } { <khối tính toán và lưu kết quả> }`.
  - Đảm bảo hành vi đồng nhất $100\%$ với `\__fastgeo_xf_invert:nn:279–281`: khi thiếu `id=`, chỉ phát 1 thông báo lỗi và thoát sạch, tuyệt đối không tạo đối tượng rỗng `{}`.

---

## 3. Phase 2 (P1) — Hiệu đính Tài liệu & Nâng cấp DX (`api/api-002` & `api/api-001`)

### Task 2.1 — Sửa Chính xác 6 Điểm Sai lệch trong `api/api-002_fastgeo-user-reference.md`

| Mục | Vị trí hiện tại | Hành động hiệu đính cụ thể |
|---|---|---|
| **D1** | `\GeoReflection` (dòng `2776`) | Mở rộng khối **Cú pháp** đủ 4 dạng: `point=<P>`, `line=<L>`, `circle=<K>`, `object=<id>`. Ghi rõ hỗ trợ cả `across=<L\|O\|Pl>` lẫn `center=<O>` (đối xứng tâm) và chú thích đồng nghĩa $100\%$ với `\GeoPointReflection`. |
| **D2** | `\GeoGlideReflection` (dòng `2909–2910`, `2925`) | Bổ sung dòng cú pháp `\GeoGlideReflection{id=<L'>, line=<L>, across=<M>, vector={<dx>,<dy>}}`; sửa **Kết quả** thành `point, line hoặc circle.`; thêm hộp cảnh báo: **luôn dùng `across=` hoặc `axis=` làm trục phản xạ, không dùng `line=`**. |
| **D3** | `\GeoTranslation` (dòng `2701`) | Sửa dòng **Kết quả** từ `point.` thành `point, line hoặc circle.` |
| **D4** | `\GeoHomothety` (dòng `2874`) | Sửa dòng **Kết quả** từ `point.` thành `point, line hoặc circle.` |
| **D5** | `\GeoInversion` (dòng `2979`) | Sửa dòng **Kết quả** từ `point.` thành `point, line hoặc circle.` (và sau khi hoàn tất Task 1.3, xác nhận `object=<id>` hoạt động cho cả 3 loại `point`, `line`, `circle`). |
| **D6** | `\GeoRotation` (dòng `2741`) | Viết lại mô tả rõ ràng: `\GeoRotation` **hỗ trợ đầy đủ quay điểm 3D với `axis=`** (chuyển tiếp thẳng sang `\GeoPoint{type=rotation}`); chỉ giới hạn 2D đối với `line=` và `circle=`. |

### Task 2.2 — Bổ sung 4 Hộp Ghi chú Phân biệt Nhanh (DX Disambiguation Callouts)
Chèn trực tiếp vào các mục tương ứng trong `api/api-002_fastgeo-user-reference.md` (và tổng hợp vào Phụ lục B — *Bảng Quy ước Dễ nhầm lẫn*):
1. **Dựng đường vuông góc:** `\GeoPerpendicularLineFromPoints{id=..., through=P, perpendicular-to={A,B}}` *(bắt buộc 2 điểm)* **vs.** `\GeoLine{id=..., point=P, perp-to=L}` *(nhận object `line` 2D hoặc `plane` 3D)*.
2. **Tâm ngoại tiếp & Đường tròn ngoại tiếp:** `\GeoCircumcenterFromPoints{id=O, of={A,B,C}, radius=R}` *(luôn lưu điểm tâm vào `id=O`; `radius=R` là scalar tùy chọn)* **vs.** `\GeoCircle{id=C, through={A,B,C}}` *(lưu trọn bộ đối tượng đường tròn `C.cx`, `C.cy`, `C.r`)*.
3. **Tọa độ tỉ cự tam giác & Tâm tỉ cự $n$ điểm:** `\GeoPointBarycentric` *(đúng 3 đỉnh – 3 trọng số)* **vs.** `\GeoPoint{id=G, type=barycenter, of={A,B,C,D}, weights={1,2,3,4}}` *($n \ge 1$ điểm, 2D/3D)*.
4. **Bộ ba lệnh đối xứng:** `\GeoReflection` $\equiv$ `\GeoPointReflection` *(đa hình: điểm, đường thẳng, đường tròn)* **vs.** `\GeoPointReflect` *(legacy chỉ dành cho điểm, hỗ trợ thêm cú pháp vị trí `{P'}{P}{L}`)*.

### Task 2.3 — Đồng bộ `api/api-001_fastgeo-developer-reference.md`
- Cập nhật mô tả cơ chế nhận diện kiểu trong tầng biến hình (từ duck-typing sang `\__fastgeo_get_type:n`), chính sách chống xung đột khóa và hợp đồng không rò rỉ đối tượng tạm trong registry.

---

## 4. Phase 3 (P2) — Nâng cấp Kiến trúc & Hoàn thiện cho `v2.5.0`

### Task 3.1 — Loại bỏ Hoàn toàn Rò rỉ Đối tượng Tạm `__fg_xf_*` (Xử lý `BUG-06`)
- **Tệp & vị trí:** `src/fastgeo-transform.code.tex:115, 155–164` và `src/fastgeo-core.code.tex:246–248`.
- **Vấn đề gốc:** Quá trình biến hình `line`/`circle` tạo 4 điểm trung gian `__fg_xf_p1`, `__fg_xf_p2`, `__fg_xf_q1`, `__fg_xf_q2` và đăng ký chúng vào `\g_fastgeo_objects_seq`, làm ô nhiễm danh sách đối tượng của người dùng.
- **Giải pháp kỹ thuật tối ưu (Zero-Pollution Ephemeral Pattern):**
  - **Phương án ưu tiên (Sạch nhất & tái sử dụng Scope GC có sẵn):**
    1. Trong `\__fastgeo_xf_move:n` và `\__fastgeo_xf_inv_line:` / `\__fastgeo_xf_inv_circle:`, bọc toàn bộ bước tạo điểm tạm `__fg_xf_p1/p2/q1/q2` trong cặp `\GeoScopeBegin ... \GeoScopeEnd`.
    2. Trước khi gọi `\GeoScopeEnd`, sao chép kết quả tọa độ ảnh cuối cùng (2 điểm ảnh $(x_1', y_1'), (x_2', y_2')$ cho đường thẳng, hoặc tâm $(c_x', c_y')$ và bán kính $r'$ cho đường tròn) vào các thanh ghi cục bộ `\l__fastgeo_xf_out_*_fp`.
    3. Gọi `\GeoScopeEnd` $\to$ toàn bộ 4 điểm tạm `__fg_xf_*` bị thu hồi sạch khỏi `\g_fastgeo_objects_seq`, cờ `seen` và cache `prop` theo cơ chế LIFO $O(1)$.
    4. Sau `\GeoScopeEnd`, lưu đối tượng đích `\l__fastgeo_xf_id_tl` từ các thanh ghi cục bộ `\l__fastgeo_xf_out_*_fp`.
  - **Ưu điểm:** Không cần sửa chữ ký `\__fastgeo_save_point:nnnnn`, không phá vỡ bất kỳ module nào khác, đảm bảo bất biến: **biến hình 1 đối tượng chỉ tăng `\g__fastgeo_obj_total_int` lên đúng $+1$** (hoặc $0$ nếu ghi đè ID cũ).

### Task 3.2 — Bổ sung Lệnh `\GeoSpiral` cho Bộ Biến hình Phẳng (Xử lý `BUG-07.1`)
- **Tệp & vị trí:** `src/fastgeo-transform.code.tex`, `api/api-002_fastgeo-user-reference.md`.
- **Thiết kế API công khai:**
  ```latex
  \GeoSpiral{id=<P'>, point=<P>,  center=<O>, angle=<deg>, ratio=<k>}
  \GeoSpiral{id=<L'>, line=<L>,   center=<O>, angle=<deg>, ratio=<k>}
  \GeoSpiral{id=<K'>, circle=<K>, center=<O>, angle=<deg>, ratio=<k>}
  \GeoSpiral{id=<X'>, object=<X>, center=<O>, angle=<deg>, ratio=<k>}
  ```
- **Thiết kế cài đặt nội bộ (`expl3`):**
  1. Khai báo `\NewDocumentCommand \GeoSpiral { m } { \__fastgeo_xf_run:nn { spiral } {#1} }`.
  2. Nhánh `point`: chuyển tiếp thẳng sang `\GeoPoint{ type = spiral, ... }` (đã tồn tại tại `src/fastgeo-point.code.tex:1562`).
  3. Nhánh `line`: dùng chung cơ chế biến hình 2 điểm mẫu qua `type = spiral` rồi dựng đường thẳng qua 2 điểm ảnh.
  4. Nhánh `circle`: biến hình tâm $O_1 \mapsto O_1'$ qua `type = spiral`, bán kính mới $r' = |k| \cdot r$ (kiểm tra $k \ne 0$, nếu $k = 0$ phát cảnh báo `degenerate` giống `\GeoHomothety`).

### Task 3.3 — Dọn dẹp Dead Code `{spiral-center}` (Xử lý `BUG-07.3`)
- **Tệp & vị trí:** `src/fastgeo-point.code.tex:2284` và `2382`.
- **Hành động:**
  1. Đối chiếu logic giữa `\__fastgeo_pt_execute_spiral_center:` (gọi ở dòng `2284`) và `\__fastgeo_solve_spiral_center_pt:` (gọi ở dòng `2382`).
  2. Giữ lại nhánh chính xác và đầy đủ hơn tại dòng `2284`, xóa bỏ nhánh trùng lặp không bao giờ chạy tại dòng `2382` (và dọn hàm thừa nếu không còn lệnh nào khác gọi tới).

---

## 5. Phase 4 — Ma trận Kiểm thử Hồi quy & Xác minh Đa Engine (`tests/` & `qa/qa.py`)

Mỗi hạng mục sửa lỗi bắt buộc phải đi kèm ít nhất 1 ca kiểm thử tự động trong bộ `tests/`, chạy thông qua `python qa/qa.py run` trên cả **3 engine (`pdfLaTeX`, `XeLaTeX`, `LuaLaTeX`)**:

| Mã Test | Liên kết Bug/Task | Kịch bản kiểm thử cụ thể | Kết quả kỳ vọng (Assertion) |
|---|---|---|---|
| **TC-01** | `BUG-03` / Task 1.1 | Truyền `object=T` (`triangle`), `object=Arc` (`arc`), `object=Sec` (`sector`), `object=E` (`conic`), `object=S` (`scalar`) vào `\GeoTranslation` và `\GeoInversion` | Phát cảnh báo `wrong-type`, không tạo nhầm `circle`/`line`/`point`, không văng lỗi TeX. |
| **TC-02** | `BUG-03` / Task 1.1 | Truyền `object=L3` (`line3d`) và `object=Sph` (`sphere`) vào `\GeoRotation`, `\GeoReflection` | Phát cảnh báo giới hạn 2D rõ ràng, trả trạng thái không xác định an toàn. |
| **TC-03** | `BUG-01` / Task 1.2 | `\GeoGlideReflection{id=P1, point=P, line=Axis, vector={2,0}}` | Phát cảnh báo deprecation; tọa độ `P1` khớp $100\%$ với khi dùng `across=Axis`. |
| **TC-04** | `BUG-01` / Task 1.2 | `\GeoGlideReflection{id=L1, line=L, across=Axis, vector={2,0}}` | Biến hình đường thẳng `L` chính xác (kiểm chứng bằng 2 điểm trên `L`). |
| **TC-05** | `BUG-07.2` / Task 1.2 | `\GeoTranslation{id=X, point=P, circle=K, vector={1,1}}` | Phát cảnh báo xung đột khóa (`several-modes`), không ghi đè âm thầm. |
| **TC-06** | `BUG-02` / Task 1.3 | `\GeoInversion{id=P1, object=P, circle=K}` | Trả về đúng điểm ảnh nghịch đảo `P1` (trùng khớp `\GeoInversion{id=P2, point=P, circle=K}`), không biến đổi `K`. |
| **TC-07** | `BUG-04` / Task 1.3 | `\GeoInversion{id=X, object=Sph, circle=K}` và `\GeoInversion{id=Y, line=L, circle=Sph}` | Phát cảnh báo yêu cầu 2D (`dim=2`), dừng sớm an toàn. |
| **TC-08** | `BUG-04` / Task 1.3 | `\GeoInversion{id=P3d, point=P3, sphere=Sph}` | Nhánh điểm 3D qua mặt cầu vẫn hoạt động chính xác $100\%$ (không bị chặn nhầm). |
| **TC-09** | `BUG-05` / Task 1.4 | `\GeoTranslation{line=L, vector={1,2}}` (cố tình thiếu `id=`) | Phát cảnh báo `missing-id`, thoát sớm, không tạo đối tượng rỗng `{}`. |
| **TC-10** | `BUG-06` / Task 3.1 | Đọc `\g__fastgeo_obj_total_int` trước và sau khi chạy `\GeoRotation` / `\GeoInversion` trên `line` và `circle` | Tổng số đối tượng tăng đúng $+1$; không tồn tại `__fg_xf_p1/p2/q1/q2` trong registry. |
| **TC-11** | `BUG-07.1` / Task 3.2 | `\GeoSpiral` trên `point`, `line`, `circle`, `object` với `angle=60, ratio=2` và `ratio=0` | Tâm, bán kính $r'=2r$, phương trình đường thẳng chính xác; `ratio=0` phát `degenerate`. |
| **TC-12** | `BUG-07.3` / Task 3.3 | `\GeoSpiralCenter` và `\GeoPoint{type=spiral-center, ...}` sau khi xóa nhánh dead code | Kết quả tọa độ không đổi, $0$ cảnh báo. |
| **TC-13** | DX / Mục 2.1–2.3 | Biên dịch lại toàn bộ ví dụ mới bổ sung trong `api-002` (`\GeoReflection`, `\GeoGlideReflection`, `\GeoRotation` 3D, `\GeoPoint{type=barycenter}`) | Biên dịch sạch $0$ lỗi trên cả 3 engine. |

---

## 6. Quy trình Thực thi & Tiêu chí Nghiệm thu (Execution Runbook & Definition of Done)

### Thứ tự thực hiện khuyến nghị
1. **Tạo nhánh cô lập:** `git checkout -b fix/rev-001-transform-audit`
2. **Triển khai Phase 1 (`v2.4.1`):** Sửa `src/fastgeo-transform.code.tex` theo đúng thứ tự `Task 1.1` $\to$ `Task 1.4` $\to$ `Task 1.2` $\to$ `Task 1.3`. Chạy `python qa/qa.py run` ngay sau mỗi Task.
3. **Triển khai Phase 2 (`v2.4.1`):** Hiệu đính `api/api-002_fastgeo-user-reference.md` và `api/api-001_fastgeo-developer-reference.md` theo `Task 2.1` $\to$ `Task 2.3`.
4. **Bổ sung Test `TC-01` $\to$ `TC-09` & `TC-13`:** Xác nhận đạt $100\%$ Pass trên cả 3 engine, cập nhật `CHANGELOG.md` mục `2.4.1`.
5. **Triển khai Phase 3 (`v2.5.0`):** Thực hiện `Task 3.1` (Zero-Pollution Scope GC), `Task 3.2` (`\GeoSpiral`), `Task 3.3` (xóa dead code), bổ sung `TC-10` $\to$ `TC-12` và cập nhật tài liệu `api-002` cho `\GeoSpiral`.

### Tiêu chí Nghiệm thu Cuối cùng (Definition of Done)
- [ ] Toàn bộ **7/7 lỗi mã nguồn (`BUG-01` $\to$ `BUG-07`)** đã được xử lý triệt để, không còn bất kỳ workaround tạm thời nào.
- [ ] Toàn bộ **6/6 sai lệch tài liệu** và **4 ghi chú phân biệt DX** đã được cập nhật chính xác vào `api/api-002_fastgeo-user-reference.md`.
- [ ] `python qa/qa.py run` đạt **100% PASS** (bao gồm toàn bộ $2437+$ kiểm tra cũ và $13$ nhóm kiểm tra mới `TC-01` $\to$ `TC-13`) trên cả `pdfLaTeX`, `XeLaTeX` và `LuaLaTeX`.
- [ ] Bất biến bộ nhớ được xác minh: không có bất kỳ đối tượng nội bộ `__fg_xf_*` nào rò rỉ vào sổ đăng ký toàn cục.
- [ ] `CHANGELOG.md` và mã phiên bản (`\GeoVersion`) được đồng bộ nhất quán.