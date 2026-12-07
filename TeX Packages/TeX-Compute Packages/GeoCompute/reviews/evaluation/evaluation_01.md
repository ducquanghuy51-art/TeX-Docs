# Đánh Giá Chi Tiết, Trung Thực & Khách Quan Gói `fastgeo.sty` (Phiên bản 2.0)

- **Đối tượng đánh giá:** [`fastgeo.sty`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty) (10.848 dòng mã nguồn `expl3`, ~557 KB) cùng bộ tài liệu [`fastgeo-manual.tex`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo-manual.tex) và các tệp kiểm thử trong workspace.
- **Ngày đánh giá:** 07/11/2026
- **Phương pháp:** Kiểm toán tĩnh toàn bộ 10.848 dòng mã nguồn theo từng module (Module 1 $\to$ Module 5), đối chiếu công thức giải tích, kiểm tra luồng thực thi `expl3`, phân tích vùng nhớ thanh ghi TeX và đối chiếu với tài liệu đặc tả.

---

## 1. Tổng Quan & Định Vị Gói `fastgeo.sty`

Trong hệ sinh thái LaTeX phục vụ vẽ hình và tính toán hình học giải tích (đặc biệt cho giáo dục phổ thông, đề thi THPT Quốc gia, HSG/Olympic và tài liệu đại học), các công cụ hiện hữu thường rơi vào hai thái cực:
1. **`tkz-euclide` / `pgfmath` thuần TeX:** Cú pháp thân thiện nhưng bị giới hạn cứng bởi thanh ghi kích thước của TeX (`< 16384pt`), độ chính xác rất thấp ($\sim 10^{-3} - 10^{-4}$), dễ tràn số (`Dimension too large`) khi dựng tâm tỉ cự, đường tròn Apollonius, nghịch đảo hoặc tọa độ 3D.
2. **`luageo` / `tkz-elements` (LuaLaTeX) hoặc Python/SymPy (`--shell-escape`):** Độ chính xác cao nhưng ép buộc người dùng phải chuyển sang `lualatex` hoặc bật `--shell-escape`, gây trở ngại lớn khi tích hợp vào các hệ thống biên dịch sẵn có dùng `pdflatex` hoặc `xelatex`.

**`fastgeo.sty` (v2.0)** chọn một vị thế kỹ thuật rất rõ ràng và thông minh: **Engine tính toán hình học giải tích 2D & 3D thuần LaTeX3 (`expl3` + `l3fp` IEEE 754 `decimal64`) với độ chính xác 16 chữ số có nghĩa, hoàn toàn độc lập với trình biên dịch (`pdflatex`, `xelatex`, `lualatex`) và không cần `--shell-escape`.**

Cấu trúc gói gồm 5 Module rõ rệt:
- **Module 1 (Dòng 1–805):** Kiến trúc lưu trữ kép (Layer 1 `l3fp` + Layer 2 `l3prop` & Lazy Cache), hệ thống ngăn xếp ngữ cảnh lỗi (`\l__fastgeo_ctx_seq`).
- **Module 2 (Dòng 807–1380):** Bộ tái tạo phân số liên분수 (Continued Fractions), căn thức bậc hai (Surd Reconstructor) và bộ chuẩn hóa phương trình đại số.
- **Module 3 (Dòng 1382–1631):** Nhân đại số tuyến tính 2D/3D (tích vô hướng, tích có hướng, định thức $3\times 3$, giải hệ Cramer $2\times 2$ và $3\times 3$).
- **Module 4 (Dòng 1633–10366):** Giao diện lệnh Key-Value (`\GeoSetup`, `\GeoSetSeed`, `\GeoPoint`, `\GeoVector`, `\GeoTriangle`, `\GeoLine`, `\GeoPlane`, `\GeoCircle`, `\GeoSphere`, `\GeoSolve`, `\GeoConic`, `\GeoEllipse`, `\GeoHyperbola`, `\GeoParabola`, `\GeoArc`, `\GeoSector`).
- **Module 5 (Dòng 10367–10848):** Truy xuất dữ liệu (`\GeoVal`, `\GeoPrint`, `\GeoGet`) và xuất tọa độ chiếu 2D/3D sang TikZ (`\GeoExportTikZ`).

---

## 2. Các Điểm Làm Được (Ưu Điểm Nổi Bật)

### 2.1. Kiến trúc Lưu trữ Kép (Dual-Layer) & Cơ chế Trì hoãn Định dạng (Lazy Cache)
- **Tách biệt hoàn toàn tính toán số thực và định dạng hiển thị:**
  - **Layer 1 ([`fastgeo.sty#L202-L265`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L202-L265)):** Mỗi thuộc tính số của đối tượng `<id>` được lưu vào một thanh ghi toàn cục `\g_fastgeo_obj_<id>_<attr>_fp`.
  - **Tối ưu hóa truyền token (`\__fastgeo_fp_ref:nn` tại [`fastgeo.sty#L228-L230`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L228-L230)):** Thay vì dùng `\fp_use:c` (xuất chuỗi thập phân 16 chữ số rồi bắt `l3fp` phân tích cú pháp lại từ đầu), gói truyền trực tiếp tên biến `\use:c { g_fastgeo_obj_#1_#2_fp }` vào biểu thức `l3fp`. Đây là cách viết `expl3` chuẩn mực, giúp tăng tốc độ tính toán dây chuyền.
  - **Cơ chế Lazy Formatting ([`fastgeo.sty#L314-L350`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L314-L350)):** Thuật toán phân số liên tục và dò căn thức ($\sqrt{2}, \sqrt{3}, \dots$) tốn nhiều chu kỳ CPU của TeX. Việc dùng `\__fastgeo_cache_defer:nnN` để hoãn bước định dạng chuỗi sang Layer 2 (`g_fastgeo_str_<id>_prop`) cho tới khi người dùng thực sự gọi `\GeoPrint` hoặc `\GeoGet` là một quyết định kiến trúc rất đáng khen.

### 2.2. Hàm truy xuất khả triển `\GeoVal` (Fully Expandable Accessor)
- Lệnh [`\GeoVal`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L238-L265) được định nghĩa bằng `\NewExpandableDocumentCommand` và xử lý tách chuỗi `<id>.<attr>` hoàn toàn bằng hàm khả triển (`\__fastgeo_val_split:w`).
- Nhờ đó, người dùng có thể nhúng trực tiếp `\GeoVal{A.x}`, `\GeoVal{O.r}`, `\GeoVal{ABC.area}` vào bên trong `\fp_eval:n{...}`, tọa độ TikZ `(\GeoVal{A.x}, \GeoVal{A.y})`, hoặc tham số của `pgfplots` mà không cần tạo macro trung gian qua `\GeoGet`.

### 2.3. Tính đa hình 2D/3D tự nhiên và thống nhất
- Gói tự động suy luận số chiều (`dim = 2` hoặc `dim = 3`) thông qua số lượng phần tử tọa độ hoặc chiều của các đối tượng tham chiếu ([`\__fastgeo_infer_dim_from_clist:n`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L510-L534)).
- Nhiều phép dựng hình phức tạp hoạt động mượt mà trong cả không gian 3D mà không cần đổi tên lệnh:
  - **Tam giác trong không gian 3D ([`fastgeo.sty#L3900-L4035`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L3900-L4035)):** Tính đúng diện tích bằng $\frac{1}{2}\|\overrightarrow{AB}\times\overrightarrow{AC}\|$, tâm ngoại tiếp 3D qua tọa độ tỉ cự trên mặt phẳng $(ABC)$, trực tâm 3D qua hệ thức Sylvester trên mặt phẳng chứa tam giác, tâm nội tiếp và các tâm bàng tiếp 3D.
  - **Phép quay 3D quanh trục bất kỳ ([`fastgeo.sty#L2432-L2507`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L2432-L2507)):** Cài đặt đầy đủ công thức quay Rodrigues tổng quát quanh một đường thẳng 3D.
  - **Hình học giải tích không gian Oxyz:** Mặt phẳng (`\GeoPlane`), mặt cầu (`\GeoSphere` ngoại tiếp tứ diện, nội tiếp tứ diện, tiếp xúc mặt phẳng), khoảng cách chéo nhau giữa hai đường thẳng 3D, hình chiếu vuông góc và điểm đối xứng qua mặt phẳng/đường thẳng 3D.

### 2.4. Kho tính năng Hình học Phẳng, Hình học Olympic & Cổ điển cực kỳ đồ sộ
Hiếm có gói LaTeX nào tích hợp sẵn bề rộng kiến thức hình học phẳng và không gian lớn như `fastgeo.sty`:
- **Hơn 30 tâm tam giác (Kimberling Centers):** Ngoài $G, I, O, H, N$, gói tính sẵn Gergonne ($X_7$), Nagel ($X_8$), Spieker ($X_{10}$), Mittenpunkt ($X_9$), Feuerbach ($X_{11}$), Fermat-Torricelli ($X_{13}, X_{14}$), Isodynamic ($X_{15}, X_{16}$), de Longchamps ($X_{20}$), Bevan ($X_{40}$), Symmedian/Lemoine ($X_6$), hai điểm Brocard, tâm Soddy trong/ngoài, các điểm Apollonius, điểm Euler $E_a, E_b, E_c$, chân đường cao, chân phân giác...
- **27 đường tròn và trục đặc biệt của tam giác:** Đường tròn Euler, đường tròn nội/ngoại/bàng tiếp, 3 đường tròn Mixtilinear nội tiếp (`mixtilinearA/B/C`) và 3 đường tròn Mixtilinear bàng tiếp (`exmixtilinearA/B/C`), đường tròn Lemoine thứ nhất (6 điểm) và thứ hai (Cosine), đường tròn Conway, đường tròn Orthocentroidal, đường tròn Brocard, đường tròn Taylor, đường tròn Spieker, đường tròn Bevan, đường tròn Apollonius, đường tròn Soddy; đường thẳng Euler, trục Lemoine, trục trực tâm (Orthic axis), đường thẳng Gergonne, đường thẳng Simson và Steiner.
- **13 tam giác dẫn xuất (`\GeoTriangle` derived types):** `medial`, `orthic`, `intouch`, `extouch`, `tangential`, `euler`, `anticomplementary`, `excentral`, `pedal`, `antipedal`, `morley` (tam giác đều Morley dùng công thức lượng giác $\sin(\alpha/3)$), `polar`, `inversion`, `spiral`.
- **Các phép biến hình & cấu hình nâng cao:** Liên hợp đẳng giác (`isogonal`), liên hợp đẳng cự (`isotomic`), liên hợp cyclocevian (`cyclocevian`), cực và đối cực (`pole`, `polar`), phép nghịch đảo 2D/3D (`inversion`), phép vị tự quay (`spiral`, `spiral-center`), tâm vị tự trong/ngoài của hai đường tròn (`insimilicenter`, `exsimilicenter`), định lý Desargues (`perspector`, `perspectrix`), dây cung chung/trục đẳng phương (`radical-axis`), tiếp tuyến chung trong/ngoài của hai đường tròn (`common-external-tangents`, `common-internal-tangents`).
- **Bộ giải bài toán Apollonius (`\GeoSolve`):** Giải bài toán tiếp xúc Apollonius cho các cấu hình kinh điển `PPL`, `PLL`, `PPC`, `LLR`, `CCC`.

### 2.5. Bộ sinh điểm ngẫu nhiên bảo toàn độ đo (Measure-Preserving Random Generators)
- Thay vì lấy trung bình tổ hợp lồi ngây thơ (vốn làm điểm bị dồn về tâm), [`fastgeo.sty#L2906-L2956`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L2906-L2956) cài đặt đúng thuật toán lấy mẫu đều theo độ đo hình học:
  - Trên hình tròn (`in-disk`): dùng $r = R\sqrt{u}$ với $u \sim U(0,1)$.
  - Trên mặt cầu 3D (`on-sphere`): lấy $z \sim U(-R, R)$ và $\theta \sim U(0, 2\pi)$ (định lý Archimedes-Hat-Box).
  - Trong tam giác (`in-triangle`): dùng phép gấp hình bình hành khi $u + v > 1$.

### 2.6. Hệ thống chiếu 3D sang TikZ đa chế độ (`\GeoExportTikZ`)
- Hỗ trợ 5 phép chiếu chuẩn mực ([`fastgeo.sty#L10690-L10815`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L10690-L10815)): `ortho` (trực giao theo góc phương vị/cao độ), `isometric` (trục đo đều chuẩn với $\phi = \arcsin(1/\sqrt{3}) \approx 35.26438968^\circ$), `cabinet` (xiên hệ số $0.5$), `cavalier` (xiên hệ số $1.0$), và `perspective` (phối cảnh xuyên tâm tự động lấy trọng tâm đám mây điểm làm điểm nhìn `Look-At`).
- Có lưu lại chiều sâu camera `w` vào Layer 1 để phục vụ thuật toán xét nét khuất (Z-buffering / Painter's algorithm).

### 2.7. Cơ chế chuẩn hóa phương trình đại số & xử lý lỗi ngữ cảnh
- Bộ chuẩn hóa phương trình đường thẳng, mặt phẳng, đường tròn, mặt cầu ([`fastgeo.sty#L1064-L1378`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L1064-L1378)) tự động quy đồng mẫu số bằng BCNN (`LCM`), đổi dấu để hệ số dẫn đầu luôn dương, ẩn hệ số $\pm 1$, và bỏ qua các số hạng có hệ số bằng $0$, tạo ra chuỗi LaTeX rất tự nhiên (ví dụ `2x - y + 3 = 0` thay vì `1.0x + -0.5y + 1.5 = 0`).
- Hệ thống thông báo lỗi có ngữ cảnh `\__fastgeo_ctx_push:n` / `\__fastgeo_ctx_pop:` và cho phép cấu hình `on-error = warning | error | silent`, kèm cơ chế chặn bẫy `invalid_operation` của `l3fp` (`\__fastgeo_fp_quiet:`) để một phép chia cho $0$ ở bước trước không làm sập toàn bộ quá trình biên dịch của tài liệu.

---

## 3. Các Điểm Chưa Được (Lỗi Nghiêm Trọng, Hạn Chế Thuật Toán & Kiến Trúc)

Bên cạnh bề rộng tính năng ấn tượng, quá trình kiểm toán mã nguồn cho thấy `fastgeo.sty` hiện đang tồn tại **nhiều lỗi nghiêm trọng (Critical Bugs)** làm sai lệch kết quả toán học một cách âm thầm (silent data corruption) hoặc gây sập biên dịch (`! Missing number`, `Division by zero`), cùng các vấn đề lớn về hiệu năng và quản lý bộ nhớ.

---

### 3.1. Nhóm Lỗi Nghiêm Trọng (Critical Bugs — Làm sai kết quả hoặc hỏng lệnh)

#### (1) Lỗi dùng sai hàm `\tl_if_empty:NF` thay vì `\tl_if_empty:NTF` (14 vị trí) — Làm hỏng hoàn toàn `\GeoConic`, `\GeoEllipse`, `\GeoHyperbola`, `\GeoParabola`, `\GeoArc`, `\GeoSector`
Đây là lỗi cú pháp `expl3` nghiêm trọng nhất trong gói. Trong `expl3`:
- `\tl_if_empty:NTF <biến> { <nhánh True (rỗng)> } { <nhánh False (không rỗng)> }` nhận **3 đối số**.
- `\tl_if_empty:NF <biến> { <nhánh False (không rỗng)> }` chỉ nhận **2 đối số**.

Tuy nhiên, tại **14 vị trí** trong Module 4 (Section 4.7 và 4.8), tác giả lại truyền **3 đối số** cho `\tl_if_empty:NF` với ý đồ `{ <xử lý khi không rỗng> } { <giá trị mặc định khi rỗng> }`. Vì `\tl_if_empty:NF` chỉ tiêu thụ đối số thứ nhất, **khối lệnh thứ hai `{ <giá trị mặc định> }` nằm ngoài câu lệnh điều kiện và LUÔN LUÔN bị thực thi vô điều kiện**, ghi đè lên mọi giá trị người dùng vừa truyền vào!

Cụ thể:
- **Trong `\GeoConic` / `\GeoEllipse` / `\GeoHyperbola` / `\GeoParabola` ([`fastgeo.sty#L9810-L9837`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L9810-L9837)):**
  ```latex
  % Dòng 9820-9825:
  \tl_if_empty:NF \l__fastgeo_cn_a_tl
    { \fp_set:Nn \l__fastgeo_cn_a_fp { \l__fastgeo_cn_a_tl } }
    { \fp_set:Nn \l__fastgeo_cn_a_fp { 2 } } % <-- LUÔN CHẠY! Ghi đè a = 2!
  \tl_if_empty:NF \l__fastgeo_cn_b_tl
    { \fp_set:Nn \l__fastgeo_cn_b_fp { \l__fastgeo_cn_b_tl } }
    { \fp_set:Nn \l__fastgeo_cn_b_fp { 1 } } % <-- LUÔN CHẠY! Ghi đè b = 1!
  ```
  - **Hậu quả:** Mọi lệnh `\GeoEllipse{E}{center=O, a=4, b=3}` hoặc `\GeoConic{E}{type=ellipse, a=5, b=2}` đều **bị ép cứng thành `a = 2`, `b = 1`**! Tương tự, mọi Hyperbola (dòng 9832–9836) đều bị ép cứng thành **`a = 1`, `b = 1`**, và mọi Parabola (dòng 9810–9811) đều bị ép cứng thành **`p = 1`** bất kể người dùng truyền `a`, `b`, `p` bằng bao nhiêu!
  - Ngay trong tệp kiểm thử [`test_conics_regions.tex#L23`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/test_conics_regions.tex#L23), bài test gọi `\GeoEllipse{E1}{center=O, a=4, b=3, angle=30}` nhưng thực tế gói đã tính trên elip $a=2, b=1$.

- **Trong `\GeoArc` ([`fastgeo.sty#L10071-L10122`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L10071-L10122)):**
  - Dòng 10071: `\tl_if_empty:NF \l__fastgeo_arc_cir_tl { ... } { ... }` khiến khối thứ hai (dòng 10081–10095) luôn chạy ngay cả khi đã truyền `circle = C`.
  - Dòng 10091: `\tl_if_empty:NF \l__fastgeo_arc_r_tl { ... } { \fp_set:Nn \l__fastgeo_arc_r_fp { 1 } }` **luôn ghi đè bán kính cung tròn về `r = 1`**!
  - Dòng 10116 & 10119: **Luôn ghi đè `start-angle = 0` và `end-angle = 90`** bất kể người dùng truyền `start-angle`, `end-angle` hay `from`, `to`!

- **Trong `\GeoSector` ([`fastgeo.sty#L10227-L10280`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L10227-L10280)):**
  - Lặp lại y hệt lỗi trên tại 5 vị trí (dòng 10227, 10247, 10251, 10275, 10278): mọi hình quạt / hình vành khăn đều bị ghi đè thành **`r = 1`, `inner-radius = 0`, `start-angle = 0`, `end-angle = 360` (hoặc `90`)**!

---

#### (2) Lỗi Ô nhiễm Thanh ghi & Rò rỉ Trạng thái giữa các Lệnh (Stale State & Register Pollution)
- **Gọi hàm nội bộ của `\GeoSolve` từ `\GeoPoint`, `\GeoLine`, `\GeoCircle` mà không reset biến `\l__fastgeo_sv_*`:**
  - Khi người dùng gọi `\GeoSolve`, hàm `\__fastgeo_sv_reset:` ([`fastgeo.sty#L6619-L6657`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L6619-L6657)) được gọi để xóa trắng các biến `\l__fastgeo_sv_*`.
  - Nhưng khi người dùng gọi `\GeoPoint{P}{type=inversion, ...}` ([`fastgeo.sty#L2656`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L2656)), `\GeoPoint{P}{type=spiral, ...}` ([`fastgeo.sty#L2670`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L2670)), `\GeoLine{L}{type=inversion, ...}` ([`fastgeo.sty#L5102`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L5102)), hoặc `\GeoCircle{C}{type=inversion, ...}` ([`fastgeo.sty#L6041`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L6041)), gói chỉ gán một vài biến `\l__fastgeo_sv_*` rồi nhảy thẳng vào `\__fastgeo_solve_inversion_point:` / `\__fastgeo_solve_spiral_point:` **mà KHÔNG gọi `\__fastgeo_sv_reset:`**.
  - **Hậu quả:** Nếu trước đó trong tài liệu từng có một lệnh `\GeoSolve` đặt `wrt = C0`, `sphere = S0`, `circle-out = OldCir`, hoặc `center-out = OldCen`, các biến `\l__fastgeo_sv_wrt_tl`, `\l__fastgeo_sv_sphere_tl`, `\l__fastgeo_sv_cirout_tl` vẫn giữ nguyên giá trị cũ và làm sai lệch phép nghịch đảo ở các lệnh `\GeoPoint` / `\GeoLine` / `\GeoCircle` phía sau, thậm chí âm thầm ghi đè lên đối tượng cũ `OldCir`!

- **Quên gán chiều không gian `\l__fastgeo_dim_int` và `\l__fastgeo_sol_z_fp` trong 8 chế độ của `\GeoPoint`:**
  - Tại cuối hàm `\__fastgeo_pt_execute:` ([`fastgeo.sty#L3087-L3091`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L3087-L3091)), gói luôn thực hiện:
    ```latex
    \__fastgeo_save_point:Vnnnn \l__fastgeo_pt_id_tl
      { \l__fastgeo_sol_x_fp } { \l__fastgeo_sol_y_fp } { \l__fastgeo_sol_z_fp }
      { \int_use:N \l__fastgeo_dim_int }
    ```
  - Tuy nhiên, ở các nhánh `spiral`, `spiral-center` ([`fastgeo.sty#L2666-L2683`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L2666-L2683)) và `isogonal`, `isotomic`, `cyclocevian`, `pole`, `isodynamic1`, `isodynamic2` ([`fastgeo.sty#L2958-L3062`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L2958-L3062)), biến `\l__fastgeo_dim_int` **không hề được gán bằng `2`** (và riêng `spiral`, `spiral-center` cũng không xóa `\l__fastgeo_sol_z_fp` về `0`).
  - **Hậu quả:** Nếu trước đó người dùng vừa tạo một điểm 3D (khiến `\l__fastgeo_dim_int = 3` và `\l__fastgeo_sol_z_fp != 0`), thì điểm 2D tạo bởi `isogonal`, `pole`, `spiral`... ngay sau đó sẽ bị lưu nhầm thành điểm 3D (`dim = 3`) kèm cao độ `z` rác của điểm 3D trước đó!

- **Các khóa (keys) bị đứt dây hoặc bỏ quên trong `\GeoPoint` và `\GeoSolve`:**
  - Khóa `wrt` trong `\GeoPoint` ([`fastgeo.sty#L1709`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L1709)) lưu vào `\l__fastgeo_pt_in_tl`, nhưng nhánh `inversion` ([`fastgeo.sty#L2656-L2664`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L2656-L2664)) chỉ truyền `\l__fastgeo_pt_cir_tl` (`circle`), `\l__fastgeo_pt_cen_tl` (`center`), `\l__fastgeo_pt_r_tl` (`radius`) sang `\GeoSolve` mà **quên truyền `\l__fastgeo_pt_in_tl` sang `\l__fastgeo_sv_wrt_tl`**. Do đó, viết `\GeoPoint{P'}{type=inversion, point=P, wrt=C}` (cú pháp rất tự nhiên) sẽ làm `l3fp` sập ngay lập tức tại dòng 7958 do tính bình phương của chuỗi rỗng `()^2`!
  - Khóa `of-point` trong `\GeoPoint` ([`fastgeo.sty#L1710`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L1710) $\to$ `\l__fastgeo_pt_of_tl`) được khai báo nhưng **không bao giờ được reset và không được đọc ở bất kỳ đâu** trong `\__fastgeo_pt_execute:`.
  - Khóa `lines-out` trong `\GeoSolve` ([`fastgeo.sty#L6577`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L6577) $\to$ `\l__fastgeo_sv_linesout_clist`) được khai báo và reset nhưng **không có bất kỳ solver nào đọc biến này** (các solver tiếp tuyến chỉ đọc `tangent1`, `tangent2`, ...).

- **Lỗi cấu trúc khối điều kiện trong `\__fastgeo_build_hypersphere:nn` ([`fastgeo.sty#L6341-L6485`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L6341-L6485)):**
  - Tại dòng 6341, Mode 7 (`points={A,B}, center-on=L`, chỉ dành cho đường tròn 2D) **thiếu điều kiện kiểm tra `#1 = 2`** (số chiều bằng 2), trong khi Mode 10 (`points={A,B,C}, center-on=P` cho mặt cầu 3D tại dòng 6425) nằm phía sau.
  - Khi người dùng gọi `\GeoSphere{S}{points={A,B,C}, center-on=P}` (`#1 = 3`), Mode 7 sẽ kích hoạt nhầm trước Mode 10 (lấy 2 điểm đầu `A, B` và coi mặt phẳng `P` như đường thẳng 2D)!
  - Hơn nữa, dấu ngoặc đóng của `\tl_if_empty:NT \l__fastgeo_sp_type_tl` bị đặt nhầm tại dòng 6387 (ngay sau Mode 8), khiến Mode 9 và Mode 10 (dòng 6389–6485) nằm hoàn toàn bên ngoài câu lệnh bảo vệ `\tl_if_empty:NT \l__fastgeo_sp_type_tl`.

---

#### (3) Lỗi Sập Biên Dịch (`Division by zero` / `Missing number`) ở các Cấu hình Cơ bản
- **Tam giác đều (`a = b = c`) làm sập `\GeoTriangle` tại tâm `isodynamic2` ([`fastgeo.sty#L4508-L4526`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L4508-L4526)):**
  - Với tam giác đều cạnh $a$, diện tích $\Delta = \frac{\sqrt{3}}{4}a^2$, nên $4\Delta = \sqrt{3}a^2 = \sqrt{3}(b^2+c^2-a^2)$.
  - Ở `isodynamic2` ($X_{16}$), trọng số tỉ cự $w_A = a^2\bigl(4\Delta - \sqrt{3}(b^2+c^2-a^2)\bigr) = 0$, dẫn tới tổng trọng số `\l__fastgeo_sum_w_fp = 0`.
  - Khác với các tâm dùng hàm bọc `\__fastgeo_tri_pt_bary:nnnn` (có kiểm tra `abs(sum_w) < 1e-7`), `isodynamic2` tính trực tiếp `/ \l__fastgeo_sum_w_fp` tại dòng 4521–4523 mà không có bất kỳ lệnh kiểm tra mẫu số bằng $0$ nào!
  - Vì `isodynamic2` được tính **vô điều kiện** trong mọi lệnh `\GeoTriangle`, chỉ cần khai báo một tam giác đều có tọa độ chính xác là gói sẽ gặp phép chia `0/0`.

- **Tam giác vuông ($a^2 + b^2 = c^2$) làm sập tam giác dẫn xuất `tangential` và khóa `all-derived = true` ([`fastgeo.sty#L3482-L3520`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L3482-L3520)):**
  - Trong tam giác vuông tại $C$ (ví dụ tam giác $3-4-5$), tiếp tuyến của đường tròn ngoại tiếp tại $A$ và $B$ song song với nhau (vì $AB$ là đường kính). Khi đó tổng trọng số tỉ cự của đỉnh $C_t$ là $2a^2b^2 - c^2(a^2+b^2-c^2) = 2a^2b^2$ nhưng ở đỉnh $A_t$ và $B_t$, mẫu số đi qua biểu thức suy biến khi góc vuông và không có kiểm tra chia cho $0$ tại dòng 3490, 3500, 3510.

- **Lỗi sập TeX (`! Missing number, treated as zero`) khi định dạng giá trị `nan` hoặc `inf` ([`fastgeo.sty#L865`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L865)):**
  - Cơ chế `\__fastgeo_fp_quiet:` ([`fastgeo.sty#L387`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L387)) được thiết kế để khi có lỗi suy biến (như hai đường thẳng song song), `l3fp` không dừng biên dịch mà trả về `nan` vào Layer 1.
  - Tuy nhiên, khi người dùng gọi `\GeoPrint` hoặc `\GeoGet` trên đối tượng đó, hàm `\__fastgeo_format_number:nnnN` (dòng 842) không kiểm tra `\fp_if_nan:nTF` mà đẩy thẳng `nan` vào `\__fastgeo_cf_rational:nn` (dòng 865):
    ```latex
    \int_set:Nn \l__fastgeo_cf_a_int { \fp_eval:n { floor( \l__fastgeo_cf_rem_fp ) } }
    ```
  - Vì `\fp_eval:n { floor(nan) }` trả về chuỗi chữ `nan`, lệnh `\int_set:Nn` lập tức làm sập TeX với lỗi cấp thấp `! Missing number, treated as zero`!

- **Lỗi tràn số nguyên 31-bit của TeX (`! Arithmetic overflow`) trong Bộ tái tạo phân số & Chuẩn hóa phương trình ([`fastgeo.sty#L896`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L896), [`L1087`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L1087), [`L1182`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L1182)):**
  - Tại dòng 896 của `\__fastgeo_cf_rational:nn`:
    ```latex
    \int_compare:nNnTF { \l__fastgeo_cf_a_int * \l__fastgeo_cf_q_curr_int } > { 10000000 }
    ```
    Hàm chỉ kiểm tra mẫu số `a * q_curr > 10^7` mà **không kiểm tra tử số `a * p_curr`**. Khi số cần định dạng có trị tuyệt đối lớn (ví dụ $x > 215$, rất phổ biến khi tính diện tích, thể tích hoặc phương trình mặt cầu có bán kính lớn), tích `\l__fastgeo_cf_a_int * \l__fastgeo_cf_p_curr_int` tại dòng 901 sẽ vượt quá giới hạn số nguyên 31-bit của TeX ($2^{31}-1 = 2.147.483.647$) và gây lỗi `! Arithmetic overflow`.
  - Tương tự, tại dòng 1087 và 1182 (`\__fastgeo_normalize_quad:nnnn` và `\__fastgeo_normalize_linear:nnnn`), biến `\l__fastgeo_eq_lcm_int` tính BCNN của 4 mẫu số (mỗi mẫu số có thể lên tới $1000$ theo giới hạn `1000` ở dòng 1072). BCNN của 3 hoặc 4 số cỡ $500 \sim 1000$ dễ dàng vượt quá $2\times 10^9$, làm sập phép nhân `\int_eval:n { (\l__fastgeo_eq_lcm_int / gcd) * q }`! (Đáng lẽ phải tính trên `l3fp` thay vì `l3int`).

---

### 3.2. Nhóm Lỗi Logic Toán Học & Trường Hợp Suy Biến (Mathematical & Edge-Case Bugs)

#### (1) Hàng loạt lỗi toán học trong `\GeoConic` ([`fastgeo.sty#L9689-L10002`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L9689-L10002))
Ngoài lỗi `\tl_if_empty:NF` đã nêu ở mục 3.1.(1), bản thân phần giải tích của `\GeoConic` có 4 lỗi toán học nghiêm trọng:
1. **Conic cho bởi phương trình tổng quát $Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0$ bị sập khi là Parabol ($B^2 - 4AC = 0$):**
   - Tại dòng 9707–9721, khi $\Delta = B^2 - 4AC = 0$, gói gán `type = parabola`. Khi đó `w = 4AC - B^2 = 0`, nên nhánh tính tâm `(cx, cy)` bị bỏ qua (khiến `cx, cy` giữ giá trị rác của conic trước đó!).
   - Tiếp theo, tại dòng 9735, trị riêng thứ hai $v = \frac{1}{2}\bigl(A + C - \sqrt{(A-C)^2 + B^2}\bigr) = 0$ (do $B^2 = 4AC \implies (A-C)^2 + B^2 = (A+C)^2$).
   - Đến dòng 9744, gói thực hiện vô điều kiện:
     ```latex
     \fp_set:Nn \l__fastgeo_cn_a_fp { sqrt( abs( -\l__fastgeo_cn_F_fp / \l__fastgeo_cn_v_fp ) ) }
     ```
     Chia trực tiếp cho `v = 0`! Hơn nữa, tham số tiêu `p` không bao giờ được tính trong Nhánh 1, khiến phần tính tiêu điểm và đường chuẩn của Parabol ở dòng 9935–9954 hoàn toàn vô nghĩa.
2. **Góc nghiêng trục lớn $\theta$ của Conic xoay bị lệch $90^\circ$ ([`fastgeo.sty#L9727-L9746`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L9727-L9746)):**
   - Dòng 9727 tính $\theta = \frac{1}{2}\operatorname{atand}(B, A - C)$. Đây là góc của vectơ riêng ứng với trị riêng **lớn hơn** $u = \frac{1}{2}\bigl(A+C+\sqrt{(A-C)^2+B^2}\bigr)$.
   - Thế nhưng ở dòng 9744–9746, bán trục lớn $a$ lại được tính từ trị riêng **nhỏ hơn** $v$ ($a = \sqrt{|-F'/v|}$), còn bán trục nhỏ $b$ tính từ $u$ ($b = \sqrt{|-F'/u|}$)!
   - Hệ quả: Góc $\theta$ đang chỉ hướng của **trục nhỏ $b$** thay vì trục lớn $a$ (bị lệch $90^\circ$)! Thậm chí với elip chuẩn không xoay $\frac{x^2}{4} + \frac{y^2}{1} = 1$ ($A = 0.25, B = 0, C = 1 \implies A - C = -0.75 < 0$), công thức $\frac{1}{2}\operatorname{atand}(0, -0.75)$ trả về $\theta = 90^\circ$ thay vì $0^\circ$!
3. **Phương trình `eq` và `eq-canonical` của Conic bỏ qua góc xoay $\theta$ và in sai dấu âm ([`fastgeo.sty#L9974-L10002`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L9974-L10002)):**
   - Gói ghép chuỗi cứng `(x - cx)^2 / a^2 + (y - cy)^2 / b^2 = 1` bằng `round(..., 4)` mà:
     - Hoàn toàn **bỏ qua góc xoay $\theta \neq 0$** (dù elip xoay $30^\circ$ hay $45^\circ$, phương trình xuất ra vẫn là elip trục song song trục tọa độ!).
     - Không xử lý dấu khi `cx < 0` hoặc `cy < 0`, dẫn tới việc xuất ra chuỗi LaTeX lỗi như `\frac{(x - -2)^2}{4} + \frac{(y - 0)^2}{1} = 1`.
4. **Ba khóa đã công bố trong tài liệu nhưng chưa cài đặt ([`fastgeo.sty#L9682-L9687`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L9682-L9687)):**
   - Các khóa `focus`, `directrix`, `e` (dựng conic từ tiêu điểm, đường chuẩn và tâm sai) chỉ phát cảnh báo `ignored-key` (`not yet implemented in v2.0`).

#### (2) Lỗi Toán học trong `\GeoArc` và `\GeoSector`
1. **Điểm giữa cung (`<id>_mid`) bị đặt nhầm sang cung đối diện khi `end-angle < start-angle` ([`fastgeo.sty#L10146`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L10146), [`L10347`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L10347)):**
   - Khi cung đi qua mốc $0^\circ$ (ví dụ `start-angle = 300`, `end-angle = 60`), gói đã tính đúng góc quét `span = 120` (nhờ cộng $360^\circ$ ở dòng 10128).
   - Thế nhưng khi tính tọa độ điểm giữa cung `<id>_mid` (dòng 10146 và 10347), gói lại dùng công thức trung bình cộng ngây thơ:
     ```latex
     cosd( 0.5 * (\l__fastgeo_arc_start_fp + \l__fastgeo_arc_end_fp) )
     ```
     Với $300^\circ$ và $60^\circ$, trung bình cộng là $180^\circ$ (nằm trên cung lớn phía đối diện!) thay vì $\text{start} + 0.5 \times \text{span} = 300^\circ + 60^\circ = 360^\circ \equiv 0^\circ$!
2. **Chu vi hình vành khăn kín (`\GeoSector` với `span = 360`) bị cộng thừa $2(R - r_{\text{in}})$ ([`fastgeo.sty#L10317`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L10317)):**
   - Một hình vành khăn tròn đầy đủ ($360^\circ$) chỉ có hai biên tròn trong và ngoài, chu vi là $2\pi(R + r_{\text{in}})$. Công thức tại dòng 10317 luôn cộng thêm `2 * abs(r - rin)` (hai đoạn bán kính cắt) ngay cả khi góc quét bằng $360^\circ$.

#### (3) Lỗi Giao điểm Hai Đường Thẳng trong Không gian 3D ([`fastgeo.sty#L2822-L2869`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L2822-L2869))
- Khi gọi `\GeoPoint{M}{intersection={d1, d2}}` cho hai đường thẳng trong không gian 3D:
  1. Nếu $d_1 \parallel d_2$, mẫu số `\l__fastgeo_sc_fp` ($\|\vec{u}_1 \times \vec{u}_2\|^2$) bằng $0$. Dòng 2848–2858 chia trực tiếp cho `\l__fastgeo_sc_fp` mà **không có kiểm tra chia cho $0$**.
  2. Nếu $d_1$ và $d_2$ **chéo nhau (skew lines)** (không cắt nhau trong không gian 3D), gói **không hề kiểm tra khoảng cách giữa hai đường thẳng có bằng $0$ hay không**, mà âm thầm trả về trung điểm của đoạn vuông góc chung và coi đó là "giao điểm" mà không phát bất kỳ cảnh báo nào!

---

### 3.3. Nhóm Vấn Đề Hiệu Năng, Bộ Nhớ & Kiến Trúc Mã Nguồn

#### (1) Tính toán Vô điều kiện (Eager Evaluation) 88 đối tượng con trong mỗi lệnh `\GeoTriangle`
- Tại [`fastgeo.sty#L3900-L4564`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L3900-L4564), mỗi khi người dùng gọi `\GeoTriangle{ABC}{A, B, C}` (dù chỉ để lấy trọng tâm hay vẽ một tam giác cơ bản và không truyền `centers=...` hay `circles=...`), hàm `\__fastgeo_tri_execute:` **luôn luôn tính toán và lưu toàn bộ 61 đối tượng điểm nội bộ (`ABC_G`, `ABC_I`, ..., `ABC_soddyOuter`, `ABC_isodynamic2`) và 27 đối tượng đường tròn nội bộ (`ABC_circumcircle`, ..., `ABC_soddyInnerCircle`)**!
- **Chi phí bộ nhớ TeX (Hash Table / Control Sequences):**
  - Mỗi điểm lưu 6 thanh ghi `\fp` + 1 thanh ghi `\prop` + 1 macro pending = **8 control sequences**.
  - Mỗi đường tròn lưu 8 thanh ghi `\fp` + 1 thanh ghi `\prop` + 1 macro pending = **10 control sequences**.
  - Như vậy, **một lệnh `\GeoTriangle` đơn lẻ cấp phát mới khoảng ~760 biến toàn cục trong bộ nhớ TeX!**
  - Nếu người dùng bật `all-derived = true` (tạo 9 tam giác dẫn xuất, mỗi tam giác dẫn xuất lại chạy đệ quy `\GeoTriangle` và đẻ thêm 88 đối tượng con), **chỉ một dòng lệnh duy nhất sẽ cấp phát ~6.800 control sequences toàn cục** và thực hiện hàng chục ngàn phép tính dấu phẩy động! Trong một cuốn sách hoặc tài liệu gồm 50–100 bài toán hình học, điều này sẽ làm thời gian biên dịch chậm đi đáng kể và có nguy cơ chạm trần `hash_extra` / `save_size` của TeX.

#### (2) Mã lặp (Duplicate Code) & Ghi đè biến nội bộ trong `\GeoTriangle`
- **Tính toán trùng lặp 2 lần các điểm Apollonius:** Trong `\__fastgeo_tri_execute:`, ba điểm `apolloniusA`, `apolloniusB`, `apolloniusC` được tính và lưu tại [`fastgeo.sty#L4281-L4328`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L4281-L4328), rồi chỉ 110 dòng sau ([`fastgeo.sty#L4439-L4486`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L4439-L4486)), **đúng đoạn mã đó lại được copy-paste và chạy lại lần thứ hai**!
- **Ghi đè biến bình phương độ dài cạnh (`\l__fastgeo_tri_asq_fp`):** Tại dòng 4369, 4394, 4419 (khi tính đường tròn Mixtilinear bàng tiếp), tác giả tái sử dụng luôn các biến `\l__fastgeo_tri_asq_fp`, `\l__fastgeo_tri_bsq_fp`, `\l__fastgeo_tri_csq_fp` (vốn đang giữ $a^2, b^2, c^2$ của tam giác) để lưu bán kính Mixtilinear! Rất may là ở dòng 4439 phía dưới các đoạn mã dùng biến khác, nhưng nếu bất kỳ hàm nào ở cuối `\__fastgeo_tri_execute:` đọc lại `asq_fp`, giá trị $a^2$ đã bị hỏng.

#### (3) Lạm dụng biến toàn cục/nội bộ chéo Module & Mã chết (Dead Code)
- Các biến có tiền tố `\l__fastgeo_tri_*` (được khai báo trong Section 4.2 dành cho `\GeoTriangle` từ dòng 3170) lại bị mang đi dùng làm biến tạm ở khắp các module khác **hơn 1.300 lần** (`\l__fastgeo_tri_A_tl` dùng 286 lần, `\l__fastgeo_tri_B_tl` dùng 226 lần trong `\GeoPoint`, `\GeoLine`, `\GeoPlane`, `\GeoCircle`, `\GeoSolve`). Việc dùng chung biến tạm giữa các lệnh khiến các lệnh không có tính tái nhập (non-reentrant) khi lồng nhau.
- Bộ khóa `\keys_define:nn { fastgeo / triangle / centers }` ([`fastgeo.sty#L3155-L3168`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L3155-L3168)) và các biến `\l__fastgeo_tc_*_tl` ([`fastgeo.sty#L3838-L3846`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L3838-L3846)) là **mã chết (dead code)** từ phiên bản cũ, hoàn toàn không được gọi ở đâu.

#### (4) Bất nhất Phạm vi Toàn cục / Cục bộ (Global vs Local Scope) trong Lazy Cache ([`fastgeo.sty#L319-L350`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L319-L350))
- Khi đăng ký hàm định dạng trễ, `\__fastgeo_cache_defer:nnN` (dòng 322) dùng phép gán **toàn cục**:
  ```latex
  \cs_gset_eq:cN { __fastgeo_pending_#1:n } #3
  ```
- Nhưng khi thực thi và xóa cờ chờ trong `\__fastgeo_cache_force:n` (dòng 345), gói lại dùng phép hủy **cục bộ**:
  ```latex
  \cs_undefine:c { __fastgeo_pending_#1:n }
  ```
- **Hậu quả:** Nếu một đối tượng được tạo ở ngoài môi trường `tikzpicture`, nhưng lần gọi `\GeoPrint` hoặc `\GeoGet` đầu tiên diễn ra **bên trong** `\begin{tikzpicture}...\end{tikzpicture}` (hoặc bất kỳ nhóm cục bộ `{...}` nào), thì ngay khi kết thúc nhóm cục bộ đó, macro `__fastgeo_pending_<id>:n` sẽ sống dậy! Ở mỗi `tikzpicture` tiếp theo, bộ tái tạo phân số/căn thức sẽ phải chạy lại từ đầu. Cách sửa đúng là phải dùng `\cs_gundefine:c` (hoặc `\cs_gset_eq:cN { __fastgeo_pending_#1:n } \scan_stop:`).

#### (5) Thiếu cơ chế Dọn dẹp / Đặt lại Đối tượng (`\GeoReset` / `\GeoClear`)
- Danh sách `\g_fastgeo_objects_seq` ([`fastgeo.sty#L198`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L198)) hiện tại chỉ được ghi vào (`\__fastgeo_register_obj:n`) chứ **chưa bao giờ được đọc ra**.
- Khi định nghĩa lại một đối tượng trùng tên `<id>` nhưng khác kiểu (ví dụ bài toán 1 dùng `C` làm đường tròn `\GeoCircle{C}{...}` có thuộc tính `cx, cy, r`, sang bài toán 2 dùng `C` làm điểm `\GeoPoint{C}{...}` có thuộc tính `x, y`), hàm `\__fastgeo_register_obj:n` chỉ xóa bảng chuỗi Layer 2 (`\prop_gclear:c`) chứ **không xóa các thanh ghi `\fp` ở Layer 1 (`g_fastgeo_obj_C_cx_fp`)**.
- **Hậu quả trực tiếp tại `\GeoExportTikZ` ([`fastgeo.sty#L10671`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L10671)):**
  ```latex
  \__fastgeo_fp_if_exist:eeTF { \l__fastgeo_pr_id_tl } {cx}
    { ... lấy (cx, cy, cz) ... }
    { ... lấy (x, y, z) ... }
  ```
  Vì thanh ghi `g_fastgeo_obj_C_cx_fp` của bài toán 1 vẫn tồn tại trong bộ nhớ TeX, ở bài toán 2 lệnh `\GeoExportTikZ{A, B, C}` sẽ **xuất nhầm tâm đường tròn cũ `(cx, cy)` của bài toán 1 thay vì tọa độ điểm `C(x, y)` của bài toán 2**!

---

### 3.4. Nhóm Hạn Chế Về Thiết Kế API, Định Dạng Xuất & Khả Năng Mở Rộng

1. **Bộ tái tạo căn thức (Surd Reconstructor) quá hẹp ([`fastgeo.sty#L1016`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L1016)):**
   - Hiện tại gói chỉ dò các biểu thức đơn thức dạng $\frac{a\sqrt{b}}{c}$ với $b \in \{2, 3, 5, 6, 7, 10\}$.
   - **Hạn chế 1:** Các căn bậc hai nguyên tố rất phổ biến trong bài toán tọa độ nguyên như $\sqrt{11}, \sqrt{13}, \sqrt{14}, \sqrt{15}, \sqrt{17}, \sqrt{19}, \sqrt{21}, \sqrt{26}, \sqrt{30}$ (ví dụ khoảng cách từ $(0,0)$ đến $(2,3)$ là $\sqrt{13}$, đến $(1,4)$ là $\sqrt{17}$) hoàn toàn không được nhận diện và bị trả về số thập phân xấp xỉ! (Việc mở rộng danh sách số nguyên không chính phương $b \le 50$ hoặc phân tích thừa số nguyên tố của tử số bình phương $x^2 \approx p/q$ thực chất rất nhẹ và chính xác hơn nhiều so với vòng lặp dò từng giá trị $b$).
   - **Hạn chế 2:** Không nhận diện được căn thức hỗn hợp dạng $\frac{a + b\sqrt{d}}{c}$ (nghiệm phương trình bậc hai khi giao đường thẳng với đường tròn/mặt cầu, tỉ số vàng $\frac{1+\sqrt{5}}{2}$, $\sin 15^\circ = \frac{\sqrt{6}-\sqrt{2}}{4}$).
   - **Hạn chế 3:** Không nhận diện bội số hữu tỉ của $\pi$ ($\frac{a}{b}\pi$), khiến mọi diện tích/chu vi hình tròn, hình quạt, mặt cầu, elip luôn in ra số thập phân.

2. **Thiếu khai báo gói phụ thuộc `\RequirePackage{amsmath}`:**
   - Tại [`fastgeo.sty#L1312`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L1312), hàm định dạng phương trình đường thẳng 3D sinh ra môi trường `\begin{cases} ... \end{cases}`. Nếu tài liệu của người dùng chỉ nạp `\usepackage{fastgeo}` mà quên nạp `amsmath` hoặc `mathtools`, lệnh `\GeoPrint{d}[eq]` cho đường thẳng 3D sẽ báo lỗi `! LaTeX Error: Environment cases undefined`.

3. **Tùy chọn `format` và `precision` của `\GeoPrint` không có tác dụng với thuộc tính chuỗi (`eq`, `eq-canonical`):**
   - Trong `\GeoPrint[format=decimal, precision=2]{d}[eq]`, vì `eq` không phải là một thanh ghi `\fp` ở Layer 1 mà chỉ tồn tại trong Layer 2 (`g_fastgeo_str_<id>_prop`), gói luôn trả về chuỗi được định dạng cứng bằng `{surd}{4}` từ lúc khởi tạo.
   - Ngoài ra, `\GeoSetup` hiện mới chỉ có duy nhất 1 khóa là `on-error` ([`fastgeo.sty#L422`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L422)), chưa cho phép cấu hình toàn cục `format`, `precision`, dấu phân cách tọa độ (ví dụ `(1; 2; 3)` theo chuẩn sách giáo khoa Việt Nam thay vì `(1, 2, 3)`), hay ký hiệu nhân vectơ.

4. **Bất cập trong truy xuất tọa độ chiếu `u, v, w` sau `\GeoExportTikZ`:**
   - `\GeoExportTikZ` ([`fastgeo.sty#L10833-L10835`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L10833-L10835)) chỉ ghi `u`, `v`, `w` vào Layer 1 mà không cập nhật Layer 2, nên `\GeoVal{A.u}` hoạt động nhưng `\GeoPrint{A}[u]` hoặc `\GeoGet{\myU}{A}[u]` lại báo lỗi `unknown-attr`.

---

## 4. Bảng Tổng Hợp Đánh Giá & Lộ Trình Khuyến Nghị Cải Tiến

### 4.1. Bảng chấm điểm theo tiêu chí kỹ thuật (Thang điểm 10)

| Tiêu chí đánh giá | Điểm | Nhận xét tóm tắt |
| :--- | :---: | :--- |
| **1. Ý tưởng & Định vị Kiến trúc** | **9.5 / 10** | Giải quyết đúng bài toán cốt lõi của cộng đồng LaTeX: tính toán hình học chính xác cao (16 chữ số) mà không cần Lua hay `--shell-escape`. |
| **2. Bề rộng Tính năng Toán học (2D & 3D)** | **9.5 / 10** | Đồ sộ bậc nhất trong các gói LaTeX hiện nay: từ Oxyz phổ thông đến hình học Olympic (Kimberling, Mixtilinear, Apollonius, nghịch đảo, vị tự quay). |
| **3. Chất lượng & Độ tin cậy Mã nguồn (`expl3`)** | **5.5 / 10** | Bị kéo điểm mạnh bởi 14 lỗi `\tl_if_empty:NF` làm hỏng toàn bộ nhóm Conic/Arc/Sector, lỗi rò rỉ biến trạng thái giữa các lệnh, và lỗi chia cho $0$ ở trường hợp đặc biệt. |
| **4. Hiệu năng & Quản lý Bộ nhớ TeX** | **6.5 / 10** | Kiến trúc Lazy Cache rất tốt, nhưng bị phản tác dụng bởi việc `\GeoTriangle` tính toán vô điều kiện 88 đối tượng con (~760 biến toàn cục/tam giác) và lỗi `\cs_undefine:c` cục bộ. |
| **5. Khả năng Mở rộng & Thiết kế API** | **8.0 / 10** | Giao diện Key-Value trực quan, `\GeoVal` khả triển xuất sắc; cần bổ sung `\GeoReset`, mở rộng `\GeoSetup` và hoàn thiện các khóa còn bỏ trống. |
| **6. Tài liệu Hướng dẫn (`fastgeo-manual.tex`)** | **9.0 / 10** | Song ngữ Anh–Việt rất công phu (~300 KB), có Quickstart, Cheat Sheet và Ma trận kiểm định giải tích rõ ràng. |
| **ĐIỂM TỔNG THỂ HIỆN TẠI** | **7.8 / 10** | **Tiềm năng đạt 9.5/10** ngay sau khi vá các lỗi Critical Bugs ở Mục 3.1 và tối ưu hóa Lazy Evaluation cho `\GeoTriangle`. |

---

### 4.2. Lộ trình Khắc phục Ưu tiên (Actionable Roadmap)

#### Ưu tiên 1 — Vá ngay các lỗi Critical (Bắt buộc trước khi phát hành)
1. **Sửa toàn bộ 14 vị trí `\tl_if_empty:NF` thành `\tl_if_empty:NTF` (với nhánh rỗng và không rỗng đúng thứ tự)** tại [`fastgeo.sty#L9810-L9837`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L9810-L9837), [`L10071-L10122`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L10071-L10122), và [`L10227-L10280`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L10227-L10280).
2. **Gọi `\__fastgeo_sv_reset:`** ở đầu tất cả các nhánh trong `\GeoPoint`, `\GeoLine`, `\GeoCircle` có ủy quyền sang `\__fastgeo_solve_*`, đồng thời nối dây khóa `wrt` (`\l__fastgeo_pt_in_tl`) vào `\l__fastgeo_sv_wrt_tl` tại [`fastgeo.sty#L2656`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L2656).
3. **Khởi tạo `\int_set:Nn \l__fastgeo_dim_int { 2 }` và `\fp_zero:N \l__fastgeo_sol_z_fp`** cho toàn bộ các chế độ điểm 2D trong `\GeoPoint` (`isogonal`, `isotomic`, `cyclocevian`, `pole`, `isodynamic1`, `isodynamic2`, `spiral`, `spiral-center`).
4. **Thêm điều kiện `\int_compare:nNnT {#1} = { 2 }` cho Mode 7** và sửa vị trí dấu ngoặc đóng `\tl_if_empty:NT \l__fastgeo_sp_type_tl` trong `\__fastgeo_build_hypersphere:nn` ([`fastgeo.sty#L6341-L6485`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L6341-L6485)).
5. **Bổ sung kiểm tra `\fp_if_nan:nTF` và chống tràn số nguyên 31-bit** trong `\__fastgeo_format_number:nnnN`, `\__fastgeo_cf_rational:nn` ([`fastgeo.sty#L842-L905`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L842-L905)) và tính `LCM` bằng `l3fp` trong `\__fastgeo_normalize_quad:nnnn` ([`fastgeo.sty#L1087`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L1087)).

#### Ưu tiên 2 — Sửa các lỗi Giải tích & Trường hợp suy biến
1. **Trong `\GeoConic`:** Xử lý riêng nhánh Parabol ($B^2 - 4AC = 0$) khi phân tích phương trình tổng quát; sửa lại việc ghép cặp trị riêng $(u, v)$ với góc nghiêng trục lớn $\theta$; cập nhật bộ sinh phương trình `eq` có xét góc xoay $\theta$ và chuẩn hóa dấu.
2. **Trong `\GeoTriangle`:** Bọc `isodynamic2` ([`fastgeo.sty#L4508`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L4508)) và tam giác dẫn xuất `tangential` ([`fastgeo.sty#L3482`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L3482)) bằng kiểm tra suy biến `abs(sum_w) < 1e-7`; xóa đoạn mã tính lặp lần 2 của `apolloniusA/B/C` tại dòng 4439–4486; không ghi đè lên `\l__fastgeo_tri_asq_fp` ở dòng 4369.
3. **Trong `\GeoArc` & `\GeoSector`:** Sửa công thức điểm giữa cung thành `start_fp + 0.5 * span_fp`; bỏ cộng `2 * |R - r_in|` vào chu vi khi `span = 360`.
4. **Trong giao điểm hai đường thẳng 3D:** Kiểm tra $\vec{u}_1 \times \vec{u}_2 = \vec{0}$ (song song) và kiểm tra độ lệch chéo nhau (skew distance $> 10^{-7}$) để phát cảnh báo `degenerate` khi hai đường thẳng 3D chéo nhau.

#### Ưu tiên 3 — Tối ưu hóa Hiệu năng, Bộ nhớ & Hoàn thiện API
1. **Chuyển `\GeoTriangle` sang cơ chế tính theo yêu cầu (On-Demand / Lazy Triangle Centers):** Chỉ tính sẵn 5 tâm cơ bản ($G, I, O, H, N$) hoặc chỉ tính các tâm/đường tròn được liệt kê trong khóa `centers={...}`, `circles={...}`, hoặc khi được truy xuất qua `\GeoVal{ABC.X}` / `\GeoPrint`. Điều này sẽ giảm >80% lượng bộ nhớ và thời gian chạy của `\GeoTriangle`.
2. **Sửa `\cs_undefine:c` thành hủy toàn cục** tại [`fastgeo.sty#L345`](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GeoCompute/fastgeo.sty#L345).
3. **Bổ sung lệnh `\GeoReset` (hoặc xóa sạch các thuộc tính Layer 1 cũ khi tái định nghĩa `<id>`)** để tránh lỗi rò rỉ thuộc tính `cx` sang điểm trong `\GeoExportTikZ`.
4. **Nâng cấp thuật toán nhận diện căn thức:** Thay vì thử chia cho $\sqrt{b}$ với $b \in \{2,3,5,6,7,10\}$, chỉ cần dùng phân số liên tục trên **bình phương** $x^2 \approx \frac{P}{Q}$ (với $P, Q \le 10000$), sau đó rút gọn phần nguyên chính phương của $P \cdot Q$: thuật toán này chạy trong $O(1)$ (chỉ 1 lần chạy CF thay vì 6 lần!) và tự động nhận diện được **mọi căn thức đơn thức $\frac{a\sqrt{b}}{c}$ với bất kỳ $b$ nào** ($\sqrt{13}, \sqrt{17}, \sqrt{29}, \dots$).
5. **Thêm `\RequirePackage{amsmath}`** ở đầu gói và mở rộng `\GeoSetup` với các tùy chọn định dạng toàn cục (`format`, `precision`, `coord-sep`).
