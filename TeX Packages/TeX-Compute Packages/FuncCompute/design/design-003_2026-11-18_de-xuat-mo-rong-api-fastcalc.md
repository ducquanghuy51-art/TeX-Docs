# Đề Xuất Hệ Thống API Mở Rộng Toàn Diện cho `fastCalc` (`design-003`, trước đây là `api/api-003`)

- **Mã tài liệu:** `api-003`
- **Ngày lập:** 2026-11-18
- **Tham chiếu hiện trạng:** [fastcalc-developer-api.md](../api/fastcalc-developer-api.md) & [fastcalc-user-api.md](../api/fastcalc-user-api.md)
- **Mục tiêu:** Đưa `fastCalc` từ một thư viện giải tích + vẽ hình mạnh thành một **Hệ sinh thái Toán học STEM & Xuất bản LaTeX toàn diện**, chuẩn mực ngang tầm `pgfplots` / `Mathematica` về công thái học API nhưng nhẹ, thuần `expl3`/`Lua` và tối ưu cho giáo dục phổ thông lẫn đại học.

---

## Tổng Quan Lộ Trình API Đề Xuất Theo 7 Nhóm

| Nhóm | Trọng tâm nâng cấp | Số API đề xuất | Mức ưu tiên chủ đạo |
| :--- | :--- | :---: | :---: |
| **1. Cấu hình & Khởi tạo** | Hàm nhiều công thức (`piecewise`), tham số, tọa độ cực, đường ẩn, Locale | 7 | P0 – P1 |
| **2. Khảo sát & Giải tích Cơ bản** | Giới hạn, liên tục/khả vi điểm nối, lồi/lõm, đối xứng, giao 2 đồ thị | 7 | P0 – P1 |
| **3. Giải tích Nâng cao & Ứng dụng** | Pháp tuyến, diện tích mặt tròn xoay, trọng tâm, ODE RK4 | 5 | P1 – P2 |
| **4. Đọc, Lọc & Định dạng Dữ liệu** | Định dạng biểu thức/số theo Locale, lọc/sắp xếp, xuất bảng `tabular` | 4 | P0 – P1 |
| **5. Trực quan hóa `TikZ`** | Đa hàm `funcs={...}`, chấm đặc/rỗng đầu mút nhánh, Legend, Đường gióng | 6 | P0 |
| **6. Bảng Biến Thiên (`tkz-tab`)** | Bảng xét dấu 2 dòng, BBT hàm nhiều công thức, BBT 4 dòng ($f''$), Theme | 4 | P0 – P1 |
| **7. Chiếu 3D & Xuất Dữ liệu** | Vẽ khối tròn xoay một chạm `\FastCalcTikzSolid3D`, mặt $z=f(x,y)$ | 3 | P1 – P2 |

---

## Nhóm 1: Cấu hình Toàn cục & Khởi tạo Đối tượng Toán học

**Hiện trạng:** Đã mạnh về hàm hiện $y=f(x)$, biến đổi (`abs_y`, `abs_x`, `shift`), hàm hợp, từng khúc (`piecewise`), nội suy (`spline`) và Conic. Tuy nhiên còn thiếu đối tượng đường cong tham số/cực/ẩn và cấu hình bản địa hóa (Locale).

### Các API đề xuất `[ĐỀ XUẤT]`

| Lệnh LaTeX2e / `expl3` | Chức năng & Tham số chính | Ưu tiên |
| :--- | :--- | :---: |
| `\FastCalcSetLocale{vi\|en}`<br>`\fastcalc_set_locale:n` | Chuẩn hóa định dạng toàn tài liệu: dấu thập phân (`,` vs `.`), ký hiệu khoảng (`]a;b[` vs `(a,b)`), ngôn ngữ nhãn BBT/cảnh báo. | **P0** |
| `\FastCalcNewPiecewise{...}`<br>`\fastcalc_piecewise_new:n` | Khai báo **hàm nhiều công thức** theo từng miền điều kiện: `name=..., branches={{cond={x < 0}, expr={x^2}}, {cond={x >= 0}, expr={2*x+1}}}` (hỗ trợ `<, <=, >, >=, ==, !=`, `domain={...}`, và `otherwise`). | **P0** |
| `\FastCalcAddBranch{...}`<br>`\fastcalc_piecewise_add_branch:n` | Bổ sung thêm một nhánh điều kiện + công thức vào đối tượng `piecewise` đã khai báo. | **P0** |
| `\FastCalcNewParametric{...}`<br>`\fastcalc_parametric_new:n` | Khai báo đường cong tham số $(x(t), y(t))$: `name=..., x={...}, y={...}, t_range={a, b}`. | **P1** |
| `\FastCalcNewPolar{...}`<br>`\fastcalc_polar_new:n` | Khai báo đường cong tọa độ cực $r = f(\theta)$: `name=..., r={...}, theta_range={0, 2*pi}`. | **P1** |
| `\FastCalcNewImplicit{...}`<br>`\fastcalc_implicit_new:n` | Khai báo đường cong ẩn $F(x, y) = 0$: `name=..., eq={x^3 + y^3 - 3*x*y}` (dùng Marching Squares trên Lua/`l3fp`). | **P2** |
| `\FastCalcClear{<tên1, tên2>}`<br>`\fastcalc_clear_objects:n` | Giải phóng bộ nhớ đối tượng và payload khi biên dịch sách/tuyển tập đề thi hàng trăm trang. | **P1** |

**Ví dụ đề xuất:**
```latex
\FastCalcSetLocale{vi}
\FastCalcNewParametric{name=cycloid, x={t - sin(t)}, y={1 - cos(t)}, t_range={0, 4*pi}}
\FastCalcPlot{parametric=cycloid, width=10cm, theme=modern_flat}
```

---

## Nhóm 2: Khảo sát Hàm số & Giải tích Cơ bản

**Hiện trạng:** Đã có tập xác định, tiệm cận, cực trị/nghiệm/uốn, bảng biến thiên, tiếp tuyến, giao với đường thẳng. Còn thiếu tính giới hạn trực tiếp, xét tính lồi lõm, tính chẵn/lẻ/tuần hoàn và giao điểm hai đồ thị tổng quát.

### Các API đề xuất `[ĐỀ XUẤT]`

| Lệnh LaTeX2e / `expl3` | Chức năng & Tham số chính | Ưu tiên |
| :--- | :--- | :---: |
| `\FastCalcGetLimit{...}{<id>}`<br>`\fastcalc_get_limit:nN` | Tính $\lim_{x \to x_0^\pm} f(x)$ hoặc $\lim_{x \to \pm\infty} f(x)$: `func=..., at=..., dir=+ \| - \| both`. Trả về `val`, `display` (`+\infty`, `2/3`...). | **P0** |
| `\FastCalcGetContinuity{...}{<id>}`<br>`\fastcalc_get_continuity:nN` | Kiểm tra **tính liên tục** tại các điểm nối nhánh (junction points) của hàm nhiều công thức: so sánh giới hạn trái, giới hạn phải, $f(x_k)$ và phân loại (`continuous` \| `removable` \| `jump` \| `infinite`). | **P0** |
| `\FastCalcGetDifferentiability{...}{<id>}`<br>`\fastcalc_get_differentiability:nN` | Tính đạo hàm trái $f'_-(x_k)$ và đạo hàm phải $f'_+(x_k)$ tại các điểm chuyển công thức để phát hiện điểm gãy và cực trị tại biên miền. | **P0** |
| `\FastCalcGetConcavity{...}{<id>}`<br>`\fastcalc_get_concavity:nN` | Phân tích dấu $f''(x)$ trên miền: trả về danh sách `intervals` (lồi/lõm) và `inflections`. | **P1** |
| `\FastCalcGetSymmetry{...}{<id>}`<br>`\fastcalc_get_symmetry:nN` | Nhận diện tự động tính chẵn/lẻ (`even`/`odd`/`none`), trục đối xứng $x = a$, tâm đối xứng $I(a;b)$ và chu kỳ tuần hoàn $T$. | **P1** |
| `\FastCalcGetCurveIntersections{...}{<id>}`<br>`\fastcalc_get_curve_intersections:nN` | Tìm toàn bộ giao điểm giữa hai hàm bất kỳ `f1=..., f2=..., range={a, b}` (mở rộng của `GetLineIntersections`). | **P0** |
| `\FastCalcGetInverse{...}{<id>}`<br>`\fastcalc_get_inverse:nN` | Kiểm tra đơn điệu trên `range`, trả về thông tin hàm ngược $f^{-1}$ (cặp điểm đối xứng qua $y=x$). | **P2** |

---

## Nhóm 3: Giải tích Nâng cao, Hình học & Ứng dụng

**Hiện trạng:** Đã có diện tích, thể tích, độ dài cung, động học, Taylor, Riemann, Euler ODE, biện luận tham số và Conic. Có thể nâng tầm cho bậc THPT chuyên và Đại học (AP/IB/Giải tích 1–2).

### Các API đề xuất `[ĐỀ XUẤT]`

| Lệnh LaTeX2e / `expl3` | Chức năng & Tham số chính | Ưu tiên |
| :--- | :--- | :---: |
| `\FastCalcGetNormal{...}{<id>}`<br>`\fastcalc_get_normal:nN` | Tìm phương trình **pháp tuyến** (vuông góc tiếp tuyến) tại `at={...}` hoặc song song/vuông góc đường thẳng cho trước. | **P0** |
| `\FastCalcGetSurfaceArea{...}{<id>}`<br>`\fastcalc_get_surface_area:nN` | Tính diện tích xung quanh mặt tròn xoay khi quay quanh $Ox$ hoặc $Oy$: `func=..., axis={y=0}, from=..., to=...`. | **P1** |
| `\FastCalcGetCentroid{...}{<id>}`<br>`\fastcalc_get_centroid:nN` | Tính tọa độ trọng tâm $(\bar{x}, \bar{y})$ và mô-men quán tính của miền phẳng giới hạn bởi `upper`, `lower` trên `[from, to]`. | **P2** |
| `\FastCalcGetODERungeKutta{...}{<id>}`<br>`\fastcalc_get_ode_rk4:nN` | Giải phương trình vi phân bằng **RK4 bậc 4** (chính xác vượt trội so với Euler hiện tại) và hỗ trợ hệ ODE 2 biến. | **P1** |
| `\FastCalcGetParametricTable{...}{<id>}`<br>`\fastcalc_get_param_table:nN` | Tổng hợp bảng biện luận theo tham số $m$ (các mốc $m$ tới hạn $\to$ số nghiệm / số cực trị) để in lời giải tự động. | **P1** |

---

## Nhóm 4: Đọc Kết quả, Truy vấn & Định dạng Dữ liệu

**Hiện trạng:** Đã có `\FastCalcGet`, `\FastCalcMapRecords`, `\FastCalcField`. Khi soạn đề/lời giải, giáo viên thường phải tự viết mã LaTeX để lọc bản ghi hoặc dựng bảng giá trị `tabular`.

### Các API đề xuất `[ĐỀ XUẤT]`

| Lệnh LaTeX2e / `expl3` | Chức năng & Tham số chính | Ưu tiên |
| :--- | :--- | :---: |
| `\FastCalcExportTable{<id>}{<list>}[<opts>]`<br>`\fastcalc_export_table:Nnn` | Tự động dựng bảng `tabular`/`booktabs` từ `ValueTable` hoặc `SpecialPoints` (`cols={x_display, y_display}`, `orientation=horizontal\|vertical`). | **P0** |
| `\FastCalcPrintPiecewise{<func>}`<br>`\fastcalc_print_piecewise:n` | Tự động xuất công thức hàm nhiều nhánh ra LaTeX chuẩn dạng `\begin{cases} ... \end{cases}` kèm điều kiện miền. | **P0** |
| `\FastCalcFilterRecords{<id>}{<list>}{<cond>}{<new_id>}` | Lọc các bản ghi thỏa điều kiện (ví dụ `kind == local_maximum` hoặc `x_val > 0`) ngay tại tầng user. | **P1** |
| `\FastCalcSortRecords{<id>}{<list>}{<key>}{asc\|desc}` | Sắp xếp danh sách bản ghi theo trường số học bất kỳ. | **P1** |
| `\FastCalcFormatNumber[<opts>]{<val>}` | Định dạng số thực sang LaTeX chuẩn mực: `digits=2`, `style=fraction\|decimal\|sci`, tự động nhận dạng $\pi$ hoặc $\sqrt{\cdot}$. | **P0** |

---

## Nhóm 5: Trực quan hóa Đồ thị `TikZ` (`fastcalc-tikz-driver`)

**Hiện trạng:** Đã có bước nhảy vọt với Theme Engine (`fastcalc-themes`), Viewport & Nice Ticks (`fastcalc-viewport`), 3 primitives mới và `\FastCalcPlot`. Để đạt đẳng cấp xuất bản sách giáo khoa & tạp chí khoa học, cần bổ sung:

### Các API đề xuất `[ĐỀ XUẤT]`

| Lệnh LaTeX2e / `expl3` | Chức năng & Tham số chính | Ưu tiên |
| :--- | :--- | :---: |
| **`funcs={f1, f2, ...}`** trong `\FastCalcPlot` | Vẽ **nhiều hàm số cùng lúc** trên một Viewport, tự động gộp biên chung, tuần hoàn bảng màu của Theme và gắn nhãn phân biệt. | **P0** |
| `\FastCalcTikzEndpoints{<cp_id>}[<opts>]{<tikz>}`<br>`\fastcalc_tikz_endpoints:Nnn` | Tự động vẽ **chấm tròn đặc** (mút đóng `<=, >=, ==`) và **vòng tròn rỗng** (mút mở `<, >`) tại các điểm chuyển nhánh của hàm nhiều công thức (tích hợp khóa `endpoints=true` trong `\FastCalcPlot`). | **P0** |
| `\FastCalcTikzProjections{<sp_id>}[<opts>]`<br>`\fastcalc_tikz_projections:Nnn` | Tự động vẽ **đường gióng nét đứt vuông góc** từ các điểm cực trị/đặc biệt xuống trục $Ox, Oy$ kèm giá trị `x_display`, `y_display` trên hai trục (chuẩn SGK Việt Nam!). | **P0** |
| `\FastCalcTikzLegend[<opts>]` (hoặc `legend=top right` trong `\FastCalcPlot`) | Sinh hộp chú giải (Legend) tự động đồng bộ màu sắc, kiểu nét từ Semantic Slots của Theme đang chọn. | **P0** |
| `\FastCalcTikzFillBetween{...}` | Tô miền kẹp giữa 2 hàm (`f1`, `f2`) ngay trong `\FastCalcPlot` mà không cần gọi riêng `\FastCalcGetArea`. | **P1** |
| `\FastCalcPlotSubplots{cols=2, ...}{...}` | Sắp xếp nhiều `\FastCalcPlot` thành lưới $(m \times n)$ đồng bộ kích thước, font chữ và theme. | **P2** |

**Ví dụ đề xuất (Chuẩn đồ thị SGK Việt Nam với đường gióng cực trị & đa hàm):**
```latex
\FastCalcPlot{
  funcs={f1, f2}, range={-2, 3},
  projections=true, legend=north west,
  theme=sgk_bw, width=8cm
}
```

---

## Nhóm 6: Bảng Biến Thiên Tự động (`fastcalc-tkztab-driver`)

**Hiện trạng:** `\FastCalcTkzTab` hoạt động ổn định, nhưng chưa chia sẻ Theme Engine với `fastcalc-tikz-driver`, chưa có chế độ Bảng xét dấu rút gọn (lớp 10) và BBT mở rộng có $f''(x)$.

### Các API đề xuất `[ĐỀ XUẤT]`

| Lệnh LaTeX2e / `expl3` | Chức năng & Tham số chính | Ưu tiên |
| :--- | :--- | :---: |
| `\FastCalcTkzTabSetTheme{<theme>}` | Áp dụng bảng màu của Theme Engine (`sgk_bw`, `modern_flat`, `cornell_pastel`, `blueprint_dark`) trực tiếp lên nền, mũi tên và nhãn của `tkz-tab`. | **P0** |
| `\FastCalcTkzTabSign{<id>}[<opts>]`<br>`\fastcalc_tkztab_sign:Nn` | Dựng **Bảng xét dấu** 2 dòng ($x$ và $f(x)$) chuyên dùng cho bài toán xét dấu nhị thức, tam thức bậc 2 và bất phương trình lớp 10. | **P0** |
| `\FastCalcTkzTabConcavity{<vt_id>}{<conc_id>}` | Dựng **Bảng biến thiên mở rộng 4 dòng** ($x \mid f'(x) \mid f''(x) \mid f(x)$) kèm nhận xét khoảng lồi/lõm. | **P1** |
| `\FastCalcTkzTabHighlight{<id>}[...]` | Tô màu nhấn mạnh cực đại/cực tiểu hoặc vùng đồng biến/nghịch biến trên BBT phục vụ bài giảng trình chiếu. | **P1** |

---

## Nhóm 7: Hình học Chiếu 3D & Xuất Dữ liệu JSON

**Hiện trạng:** `fastcalc-projection-driver` mới xuất chuỗi tọa độ elip & đường bao thô (buộc người dùng tự viết `\FastCalcProjectionMapEllipses`), chưa có lệnh vẽ khối 3D một chạm.

### Các API đề xuất `[ĐỀ XUẤT]`

| Lệnh LaTeX2e / `expl3` | Chức năng & Tham số chính | Ưu tiên |
| :--- | :--- | :---: |
| `\FastCalcTikzSolid3D{<solid_id>}[<opts>]`<br>`\fastcalc_tikz_solid_3d:Nnn` | **Lệnh vẽ khối tròn xoay 3D một chạm:** tự động dựng trục quay, đường sinh bao, các lát cắt elip (phân biệt nét liền mặt trước / nét đứt khuất mặt sau), tô bóng theo Theme. | **P0** |
| `\FastCalcPlot3DSurface{expr={...}, ...}` | Vẽ mặt cong $z = f(x, y)$ ở phép chiếu trục đo (isometric/oblique) với lưới tọa độ 3D. | **P2** |
| `\FastCalcJsonExportAll{<file.json>}` | Xuất toàn bộ định nghĩa hàm + payload của tài liệu thành một gói JSON chuẩn hóa để nhúng sang GeoGebra, Desmos hoặc web tương tác. | **P1** |

**Ví dụ đề xuất:**
```latex
\FastCalcGetSolid{outer=f, inner=g, axis={y=0}, from=0, to=2}{sol}
\FastCalcTikzSolid3D{sol}[azimuth=40, elevation=25, theme=modern_flat, width=7cm]
```

---

## Tổng Kết Lộ Trình Ưu Tiên Khuyến Nghị

1. **Đợt 1 (Quick Wins & Chuẩn hóa Giáo dục VN — P0):** `\FastCalcNewPiecewise`, `\FastCalcGetContinuity`, `\FastCalcGetDifferentiability`, `\FastCalcTikzEndpoints`, `\FastCalcPrintPiecewise`, `\FastCalcTikzProjections`, `funcs={...}` + `legend` trong `\FastCalcPlot`, `\FastCalcTkzTabSign`, `\FastCalcTkzTabSetTheme`, `\FastCalcTikzSolid3D`, `\FastCalcGetLimit`, `\FastCalcGetNormal`, `\FastCalcGetCurveIntersections`, `\FastCalcExportTable`, `\FastCalcSetLocale`.
2. **Đợt 2 (Mở rộng Giải tích & Tọa độ Mới — P1):** `\FastCalcNewParametric`, `\FastCalcNewPolar`, `\FastCalcGetConcavity`, `\FastCalcGetSymmetry`, `\FastCalcGetSurfaceArea`, `\FastCalcGetODERungeKutta`, `\FastCalcFilterRecords`/`SortRecords`.
3. **Đợt 3 (Nâng cao & Tương tác 3D/Implicit — P2):** `\FastCalcNewImplicit`, `\FastCalcPlot3DSurface`, `\FastCalcPlotSubplots`, `\FastCalcGetCentroid`.

---

## Phụ Lục A: Kiến Trúc Toàn Diện Cho Hàm Nhiều Công Thức (`Piecewise`)

Để hàm nhiều công thức hoạt động đồng bộ từ khâu khai báo đến khảo sát và vẽ hình:

1. **Tầng Core (`fastcalc-parser` / `fastcalc-store` / `fastcalc-evaluator`):**
   - Lưu danh sách nhánh có thứ tự `{ (domain_interval, left_closed, right_closed, expr_ast) }`.
   - Khi định giá $f(x)$, dò nhánh khớp đầu tiên; trả về `undefined` nếu $x$ không thuộc nhánh nào.
   - Đạo hàm biểu tượng $f'(x)$ tự động áp dụng theo từng nhánh, đồng thời đánh dấu các điểm nối $x_k$ là điểm khả nghi mất khả vi / mất liên tục.
2. **Tầng Exporter (`CurvePathPayload` & `VariationTablePayload`):**
   - `CurvePathPayload` tách riêng `branches` tại mỗi điểm nối $x_k$ (kèm metadata `left_marker: closed|open|none` và `right_marker: closed|open|none`) để TikZ **không nối ngang** qua bước nhảy gián đoạn.
   - `VariationTablePayload` chèn cột tại $x_k$: hiển thị `||` trên dòng $f'(x)$ nếu $f'_-(x_k) \neq f'_+(x_k)$, và tách hai giới hạn trái/phải ở dòng $f(x)$ nếu $f(x_k^-) \neq f(x_k^+)$.
3. **Ví dụ luồng làm việc hoàn chỉnh (từ khai báo đến BBT & Đồ thị):**
   ```latex
   \FastCalcNewPiecewise{
     name = f,
     branches = {
       { cond = {x < 0},       expr = {x^2 + 1} },
       { cond = {0 <= x <= 2}, expr = {2*x - 1} },
       { cond = {x > 2},       expr = {4/x}     }
     }
   }
   \FastCalcPrintPiecewise{f}
   \FastCalcGetContinuity{func=f}{cont}
   \FastCalcGetVariationTable{func=f}{vt}
   \FastCalcTkzTab{vt}
   \FastCalcPlot{func=f, range={-2.5, 4.5}, endpoints=true, theme=modern_flat, width=8.5cm}
   ```
