# Kế hoạch Thực thi Kỹ thuật Toàn diện: Xây dựng Lại Hệ thống Vẽ Hình & Theme Engine Thế hệ Mới (`fastgeo-draw v2.0` / `fastgeo v3.0`)

- **Mã kế hoạch:** `plan-013`
- **Ngày lập:** `2026-11-19`
- **Đặc tả nguồn chân lý (SSOT):** `api/api-003_fastgeo-draw-theme-api.md` (`API-003`)
- **Phạm vi tác động:** `src/fastgeo-core.code.tex`, `src/fastgeo-solve.code.tex`, `src/fastgeo-draw.code.tex` (giải thể), `src/fastgeo-extra.code.tex`, `src-draw/*.code.tex` (kiến trúc module mới), `fastgeo-draw.sty` (`v2.0`), `tools/assemble_draw.lua`, `qa/`, `testfiles/`, `examples/`
- **Nguyên tắc tối thượng:** **Zero Legacy Baggage** (Clean-Slate 100%, không giữ bí danh/lệnh lỗi thời), **Strict Backend Contract** (`qa/lint_frontend.py` = 0 lỗi), **Zero-NaN Contract**, và **100% Độ phủ theo `API-003`**.

---

## Phần 1: Kiến trúc Tổng thể, Phân rã Module & Danh mục Dọn sạch Di sản

### 1.1. Bản đồ Cấu trúc Tệp Mục tiêu (Modular Build cho `fastgeo-draw.sty`)

Để tránh lặp lại tình trạng file đơn khối khó bảo trì, `fastgeo-draw.sty` (`v2.0`) được chia thành **7 module nguồn** trong `src-draw/` (liệt kê thứ tự trong `src-draw/PARTS`) và lắp ráp tự động thành một tệp phân phối duy nhất `fastgeo-draw.sty` qua `texlua tools/assemble_draw.lua`:

| # | Tệp nguồn (`src-draw/`) | Trách nhiệm cốt lõi |
|---:|---|---|
| 1 | `geodraw-core.code.tex` | Kiểm tra phiên bản `\GeoRequireVersion`, `l3msg` (10 mã), parser `\keys_set_known:nnN` thống nhất (`<TikZ-opts>` + 6 cờ vai trò), chuẩn hóa đơn vị giấy TeX, `Zero-NaN` guards, môi trường `geofigure`. |
| 2 | `geodraw-theme.code.tex` | Theme Engine 3 tầng (`prop`/`tl`), 6 Roles, 22 Elements `kebab-case`, thuật toán phân giải 5 bước expandable `\GeoThemeStyle`, `\GeoDefineTheme`, `\GeoTheme`, 5 Preset (`default`, `exam`, `textbook`, `slide`, `blueprint`). |
| 3 | `geodraw-viewport.code.tex` | `\GeoViewport` (2D & 3D chiếu, `aspect=`, lọc ngoại lai trung vị, tách hộp hình học vs `\clip` + `label-margin`), thuật toán cắt **Liang–Barsky** thuần `l3fp` (đường thẳng & tia), `\GeoGrid` (2D $Oxy$ / ô ly / mốc `pi` & 3D $Oxyz$). |
| 4 | `geodraw-2d.code.tex` | 11 lệnh vẽ 2D chuyên biệt (`\GeoDrawPoint`, `\GeoDrawSegment`, `\GeoDrawRay`, `\GeoDrawLine`, `\GeoDrawVector`, `\GeoDrawCircle`, `\GeoDrawArc`, `\GeoDrawSector`, `\GeoDrawPolygon`, `\GeoDrawConic`, `\GeoDrawLocus`), tự đăng ký nét vào danh sách `auto-avoid`. |
| 5 | `geodraw-3d.code.tex` | Cầu nối chiếu 3D có cache (`.u`, `.v`, `.w`), `\GeoDrawPlane` (góc tên mặt phẳng `$(\alpha)$` chuẩn SGK), `\GeoDrawSphere` (xích đạo thấy/khuất, giao tuyến `cut-by=`), `\GeoDrawSolid` (`faces=` tự tách cạnh khuất + `highlight-face=` + `cylinder`/`cone`). |
| 6 | `geodraw-marks.code.tex` | Bộ đánh dấu đơn vị giấy thực: `\GeoMarkRightAngle`, `\GeoMarkAngle`, `\GeoMarkEqual`, `\GeoMarkParallel`, `\GeoMarkLength` (`brace`/`dimension`), và hệ thống gán nhãn thống nhất `\GeoDrawLabel` (điểm + đường/đường tròn, `halo=true`, `auto-avoid`). |
| 7 | `geodraw-dispatch.code.tex` | Bộ điều phối đa hình một chạm `\GeoDraw` (định tuyến 100% kiểu từ `\GeoTypeOf` sang renderer 2D/3D). |

### 1.2. Sơ đồ Phụ thuộc Kiến trúc

```mermaid
flowchart TB
    CORE["fastgeo.sty (Backend Pure expl3)<br/>Public Contract ONLY: \GeoVal*, \GeoTypeOf, \GeoIfType,<br/>\GeoIfDefined, \GeoExportTikZ, \GeoScope*, \GeoSetup*, \GeoIfThemesOn"]
    CORE --> M1["1. geodraw-core<br/>Keys, Units, Zero-NaN, geofigure"]
    M1 --> M2["2. geodraw-theme<br/>3-Tier Engine & 5 Presets"]
    M1 --> M3["3. geodraw-viewport<br/>Viewport, Liang-Barsky, Grid 2D/3D"]
    M2 --> M4["4. geodraw-2d<br/>11 Renderers + auto-avoid registry"]
    M3 --> M4
    M2 --> M5["5. geodraw-3d<br/>3D Bridge, Plane, Sphere, Solid"]
    M3 --> M5
    M4 --> M6["6. geodraw-marks<br/>5 GeoMark* + Unified GeoDrawLabel"]
    M5 --> M6
    M4 --> M7["7. geodraw-dispatch<br/>\GeoDraw Polymorphic Router"]
    M5 --> M7
```

### 1.3. Danh mục Dọn sạch Di sản (Clean-Slate Removal List)

Toàn bộ các thành phần dưới đây sẽ bị **gỡ bỏ hoàn toàn** khỏi codebase `v3.0` / `fastgeo-draw v2.0`:

| Thành phần cũ | Vị trí hiện tại | Lý do xóa bỏ | Thay thế trong `API-003` |
|---|---|---|---|
| Nhóm 9.1 vẽ/đánh dấu trong lõi | `src/fastgeo-draw.code.tex` (`\GeoDrawLine`, `\GeoMarkRightAngle`, `\GeoMarkAngle`, `\GeoMarkEqualSegments`, `\GeoAutoClip`, `\GeoAutoLabel`, `\GeoActivateLayers`, `\GeoIfClipActive`, `\GeoClipVal`) | Chia cắt 2 frontend, lặp code, tên lệnh gây bẫy (`\GeoDrawLine{A,B}`). | Di dời & tái thiết kế trọn vẹn vào `src-draw/` (`fastgeo-draw.sty` `v2.0`). Giữ riêng `\GeoPrintLegend` (bảng dữ liệu text) ở `fastgeo-export.code.tex` nếu tách khỏi vẽ. |
| `\GeoActivatePrintStyles` | `src/fastgeo-extra.code.tex:2416–2439` | Di sản lỗi thời, gây bẫy silent no-op khi `themes=true`. | Xóa bỏ; dùng `\GeoTheme{exam}`. |
| `\GeoLocusPlot` (cũ) | `src/fastgeo-extra.code.tex` | Tên không đồng bộ chuẩn `\GeoDraw*`, thiếu `jump-threshold`/`show-direction`. | Thay bằng `\GeoDrawLocus` trong `geodraw-2d`. |
| `fastgeo-draw.sty` `v0.2.0` cũ | `fastgeo-draw.sty` (file đơn khối 1,022 dòng) | Thay bằng bản lắp ráp từ 7 module `src-draw/`. | `fastgeo-draw.sty` `v2.0`. |
| Khóa `style=`, `overshoot=`, `snake_case`, tên phần tử có dấu cách | Các họ `fastgeo/mark *`, `fastgeo/auto *`, `geodraw` | Gây "tâm thần phân liệt cú pháp". | `<TikZ-opts>` trực tiếp + 100% `kebab-case`. |
| `\GeoDrawStraight`, `\GeoDrawTriangle`, `\GeoAutoLabel`, `\GeoAutoClip`, `\GeoMarkEqualSegments` | `fastgeo-draw.sty` & `src/fastgeo-draw.code.tex` | Hợp nhất & đặt lại tên tự nhiên hơn. | `\GeoDrawLine`, `\GeoDrawPolygon{T}`, `\GeoDrawLabel`, `\GeoViewport`, `\GeoMarkEqual`. |

### 1.4. Bảng Đối chiếu Độ phủ 100% (`API-003` $\to$ Phase & Module)

| Nhóm `API-003` | Lệnh / Môi trường | Module đích | Phase / Task |
|---|---|---|---|
| **Nhóm 1 (3)** | `geofigure` | `geodraw-core` | Phase 1 — Task 1.3 |
| | `\GeoViewport`, `\GeoGrid` | `geodraw-viewport` | Phase 3 — Task 3.1, 3.3 |
| **Nhóm 2 (12)** | `\GeoDrawPoint`, `\GeoDrawSegment`, `\GeoDrawRay`, `\GeoDrawLine`, `\GeoDrawVector`, `\GeoDrawCircle`, `\GeoDrawArc`, `\GeoDrawSector`, `\GeoDrawPolygon`, `\GeoDrawConic`, `\GeoDrawLocus` | `geodraw-2d` | Phase 4 — Task 4.1..4.11 |
| | `\GeoDraw` | `geodraw-dispatch` | Phase 4 — Task 4.12 |
| **Nhóm 3 (3)** | `\GeoDrawPlane`, `\GeoDrawSphere`, `\GeoDrawSolid` | `geodraw-3d` | Phase 5 — Task 5.1..5.4 |
| **Nhóm 4 (6)** | `\GeoMarkRightAngle`, `\GeoMarkAngle`, `\GeoMarkEqual`, `\GeoMarkParallel`, `\GeoMarkLength`, `\GeoDrawLabel` | `geodraw-marks` | Phase 6 — Task 6.1, 6.2 |
| **Nhóm 5 (3)** | `\GeoDefineTheme`, `\GeoTheme`, `\GeoThemeStyle` | `geodraw-theme` | Phase 2 — Task 2.1, 2.2 |

---

## Phần 2: Phase 1 — Hợp đồng Backend Tối thiểu & Hạ tầng Lõi Frontend

### Task 1.1: Rà soát & Hoàn thiện Public Backend Contract (`src/fastgeo-*.code.tex`)

1. **Đã có sẵn trong `fastgeo` `v2.4.0` (dùng trực tiếp, không sửa):**
   - Vòng đời & cấu hình: `\GeoVersion`, `\GeoRequireVersion`, `\GeoScopeBegin`, `\GeoScopeEnd`, `\GeoSetupPush`, `\GeoSetupPop`, `\GeoIfThemesOn`.
   - Kiểm tra kiểu & `nan`: `\GeoIfDefined{<id>}{<T>}{<F>}`, `\GeoTypeOf{<id>}`, `\GeoIfType{<id>}{<clist>}{<T>}{<F>}`.
   - Đọc số học: `\GeoVal{<id>.<attr>}`, `\GeoValP{<id>.<attr>}`, `\GeoNum{<expr>}`.
   - Chiếu 3D: `\GeoExportTikZ[projection=..., view=..., axes=...]{<ids>}` + thanh ghi `<id>.u`, `<id>.v`, `<id>.w`.
   - Thuộc tính ổn định hiện có: `point`/`vector` (`dim,x,y,z`), `line2d` (`x0,y0,ux,uy`), `line3d` (`x0,y0,z0,ux,uy,uz`), `plane` (`a,b,c,d,x0,y0,z0,unx,uny,unz`), `circle`/`sphere` (`cx,cy,cz,r`), `triangle` (`<id>_A..C`), `conic` (`cx,cy,a,b,theta,<id>_focus`), `arc` (`cx,cy,r,start_angle,end_angle`), `sector`/`segment`/`annulus` (`sub_type,cx,cy,r,r_inner,start_angle,end_angle`).
2. **Bổ sung tối thiểu vào Backend (`src/fastgeo-solve.code.tex` & `src/fastgeo-extra.code.tex`):**
   - **Nhánh `\GeoSolve{type=plane-sphere-intersect, plane=<P>, sphere=<S>, id=<C>}`:** Trả tâm đường tròn giao tuyến `C_center` (`point` 3D), bán kính `r_cut` (`scalar`), pháp tuyến `(unx, uny, unz)` và 2 vector trực chuẩn trên mặt phẳng giao tuyến để `\GeoDrawSphere[cut-by=...]` vẽ chính xác elip giao tuyến 3D. (Nếu $d > R$, lưu `nan` kèm 1 cảnh báo `degenerate` hoặc flag yên lặng).
   - **Hàm kiểm tra khoảng cách không cảnh báo `\GeoDistanceVal{<A>}{<B>}` *(Expandable)*:** Trả về chuỗi số khoảng cách Euclid 2D/3D (hoặc `nan` nếu chưa định nghĩa) để `\GeoMarkLength[label=auto]` dùng trực tiếp trong `expl3` mà không sinh text thừa.

### Task 1.2: Hạ tầng Lõi `src-draw/geodraw-core.code.tex`

1. **Bộ Parser `l3keys` thống nhất (`\__geodraw_parse_opts:nn #1 #2`):**
   - `#1`: tên họ khóa riêng của lệnh (vd `geodraw/point`, `geodraw/segment`, `geodraw/viewport`, `geodraw/mark-angle`...) hoặc `geodraw/common`.
   - Mọi họ khóa con kế thừa chung 6 cờ vai trò hạng nhất (đều dạng `.code:n`):
     - `primary`, `secondary`, `auxiliary`, `accent`, `hidden`, `locus` $\to$ gán `\l__geodraw_role_tl`.
     - `role .tl_set:N = \l__geodraw_role_tl`.
   - Thuật toán:
     1. Reset biến cục bộ về mặc định lệnh.
     2. Gọi `\keys_set_known:nnN { #1 } {#2} \l__geodraw_rest_tl`.
     3. Toàn bộ token không thuộc khóa lệnh (vd `red, thick, densely dashed, fill=blue!10`) nằm nguyên vẹn trong `\l__geodraw_rest_tl` để nối thẳng vào tùy chọn `[...]` của `\draw`/`\fill`/`\node`.
2. **Bộ Chuẩn hóa Đơn vị Giấy TeX (`\__geodraw_parse_paper_dim:nnN #1 #2 #3`):**
   - `#1`: chuỗi đầu vào từ người dùng (vd `2.5mm`, `2`, `1.4pt`).
   - `#2`: đơn vị mặc định khi là số trần (`pt` cho chấm điểm/nét, `mm` cho nhãn/dấu góc/vạch chia).
   - `#3`: `tl` đích chứa chuỗi chuẩn có đơn vị TeX (dùng regex `\regex_match:nnTF { (mm|cm|pt|in|bp|ex|em) \Z } {#1}`).
3. **Danh mục 10 mã `l3msg` chuẩn của module `fastgeo-draw`:**
   - `backend-too-old`, `undefined`, `nan-object`, `count`, `wrong-kind`, `not-plane`, `not-3d`, `theme-exists`, `theme-unknown`, `theme-element`.
   - Mọi hàm guard (`\__geodraw_require:nn`, `\__geodraw_require_type:nnnn`, `\__geodraw_require_dim:nnn`) đặt `\l__geodraw_ok_bool = false` khi lỗi, phát tối đa 1 cảnh báo/lần gọi và **không bao giờ đẩy `nan` vào TikZ**.

### Task 1.3: Môi trường `geofigure` (`src-draw/geodraw-core.code.tex`)

- **Họ khóa `geodraw/figure`:** `theme`, `canvas`, `canvas-padding`, `projection`, `view`, `axes`, `layers`, `fit-width`, `fit-height`, `baseline`.
- **Luồng thực thi đầu môi trường:**
  1. `\GeoSetupPush` $\to$ `\GeoScopeBegin` $\to$ phân tích `geodraw/figure` vào `\l__geodraw_figrest_tl`.
  2. Nếu `layers=true`: gọi `\__geodraw_declare_layers:` + `\pgfsetlayers{geo-fill,geo-grid,main,geo-main,geo-nodes}` cục bộ.
  3. Giải quyết màu nền `canvas`: nếu người dùng truyền `canvas=...` thì dùng giá trị đó; ngược lại đọc `\GeoThemeStyle{canvas}`. Nếu khác `none`, nối `show background rectangle, background rectangle/.style={fill=<color>, rounded corners=2pt}, inner frame sep=<canvas-padding>` vào `\l__geodraw_figrest_tl`.
  4. Nếu `baseline=` khác rỗng, nối `baseline=<val>` vào `\l__geodraw_figrest_tl`.
  5. Reset `\l__geodraw_drawn_lines_clist`, `\l__geodraw_drawn_circs_clist`, `\l__geodraw_drawn_segs_clist`, `\l__geodraw_clip_active_bool = false`, và cache chiếu 3D `\prop_clear:N \l__geodraw_proj_done_prop`.
  6. Mở `\tikzpicture [ \l__geodraw_figrest_tl ]`.
- **Cuối môi trường:** `\endtikzpicture` $\to$ `\GeoScopeEnd` $\to$ `\GeoSetupPop`.

---

## Phần 3: Phase 2 — Theme Engine 3 Tầng & Bộ Preset Xuất bản (`src-draw/geodraw-theme.code.tex`)

### Task 2.1: Kiến trúc Dữ liệu & Thuật toán Phân giải 5 Bước (Expandable)

1. **Cấu trúc lưu trữ toàn cục:**
   - Tập hợp phần tử hợp lệ `\c__geodraw_roles_clist = {primary, secondary, auxiliary, accent, hidden, locus}` (6 roles).
   - Tập hợp 22 elements `\c__geodraw_elements_clist`: `canvas, grid, axes, point, aux-point, locus-point, point-label, label-halo, segment, line, ray, vector, circle, arc, polygon, plane, sphere, fill, locus-plot, angle-mark, right-angle-mark, equal-tick, parallel-mark, dimension, plane-label, leader` *(26 tên khóa chuẩn, gồm 9 nét hình học + 17 phần tử chuyên biệt; kiểm tra lại tổng bảng Phần 4.2 của `API-003` và ánh xạ 1-1 không sót tên nào!)*.
   - Bảng ánh xạ Role chủ quản `\__geodraw_element_default_role:n #1` *(expandable)*: trả `primary` cho 9 nét `{segment, line, ray, vector, circle, arc, polygon, plane, sphere}`, trả `locus` cho `locus-plot`, trả rỗng cho phần tử khác.
   - Lưu trữ giá trị tại token list `\g__geodraw_th/<theme>/<key>_tl` (và `\g__geodraw_th/<theme>/defined_tl`, `\g__geodraw_th/<theme>/builtin_tl`).
2. **Thuật toán phân giải 5 bước thuần Expandable (`\__geodraw_resolve_draw_style:nn #1 #2` với `#1` = element, `#2` = explicit role):**
   ```text
   1. Nếu #2 != rỗng: trả \__geodraw_style:n {#2} (Explicit Role; nếu là `hidden` thì tra `hidden`)
   2. Ngược lại gọi \__geodraw_style:n {#1}:
      a. Nếu \GeoIfThemesOn là false -> tra `default/#1`
      b. Nếu g__geodraw_th/<cur_theme>/<#1>_tl tồn tại -> trả giá trị đó (Element Default)
      c. Nếu <cur_theme> != default VÀ \__geodraw_element_default_role:n {#1} != rỗng (<R>):
         nếu g__geodraw_th/<cur_theme>/<R>_tl tồn tại -> trả giá trị <R> (Role Fallback)
      d. Cuối cùng trả g__geodraw_th/default/<#1>_tl (Default Theme Fallback)
   ```
   - Chú ý: Để `\GeoThemeStyle{<key>}` hoạt động **expandable** trong `\tikzset`, toàn bộ bước (2a–2d) chỉ dùng `\cs_if_exist:cTF` và `\exp_not:v` (không đặt biến tạm `\tl_set`).

### Task 2.2: Cài đặt 5 Preset Chuẩn

- Cài đặt đầy đủ 5 preset (`default`, `exam`, `textbook`, `slide`, `blueprint`) đúng 100% thông số ở Bảng 4.3 của `API-003`.
- Đánh dấu `builtin_tl` cho 4 preset `{exam, textbook, slide, blueprint}` để người dùng hoặc gói mở rộng có thể gọi `\GeoDefineTheme{exam}{...}` ghi đè sạch 1 lần mà không phát cảnh báo `theme-exists`.
- Khóa `inherits=<parent>` trong `\GeoDefineTheme`: sao chép các key chưa ghi đè từ `<parent>` vào `<name>` ngay lúc định nghĩa để runtime lookup luôn đạt $O(1)$.

---

## Phần 4: Phase 3 — Động cơ Khung nhìn (`\GeoViewport`), Cắt Liang–Barsky & Hệ trục (`\GeoGrid`)

### Task 3.1: `\GeoViewport` (`src-draw/geodraw-viewport.code.tex`)

1. **Quét Bounding Box Đa kiểu (`\__geodraw_vp_collect:n #1`):**
   - Duyệt từng ID trong `#1`, đọc `\GeoTypeOf{<id>}`:
     - `point` (`dim=2`): lấy `(x, y)`. Nếu `dim=3` và đang ở chế độ `projection=`: gọi `\__geodraw_ensure_projected:n {<id>}`, lấy `(u, v)`.
     - `circle`: lấy 4 cực `(cx \pm r, cy \pm r)`.
     - `triangle`: lấy 3 đỉnh `<id>_A`, `<id>_B`, `<id>_C` (tự động realize nếu cần).
     - `conic`: với `ellipse` lấy `(cx \pm max(a,b), cy \pm max(a,b))`; với `hyperbola`/`parabola` lấy `(cx, cy)` và `<id>_focus`.
     - `arc`/`sector`: lấy `(cx \pm r, cy \pm r)`.
   - Bỏ qua mọi tọa độ `nan`. Nếu danh sách hợp lệ rỗng $\to$ hộp dự phòng `[-5, 5] x [-5, 5]`.
2. **Lọc Ngoại lai Trung vị (`outlier-factor > 0`):**
   - Khi số điểm thu thập $\ge 3$: tính trung vị tọa độ $(m_x, m_y)$, tính khoảng cách $d_i = \sqrt{(x_i - m_x)^2 + (y_i - m_y)^2}$, tìm trung vị $d_{\text{med}}$.
   - Loại các điểm có $d_i > \text{outlier-factor} \cdot d_{\text{med}}$ khỏi tính `xmin..ymax`. Nếu `outlier-arrows=true`, tính giao điểm tia từ tâm hộp tới điểm ngoại lai với biên hộp để vẽ mũi tên.
3. **Tách Hộp Hình học vs Hộp `\clip` & Khóa Tỉ lệ `aspect=`:**
   - Cộng `padding-x`, `padding-y` để ra **Hộp Hình học** `[gxmin, gxmax] x [gymin, gymax]`. Lưu vào `\l__geodraw_vp_xmin_fp..ymax_fp` và bật `\l__geodraw_clip_active_bool = true`.
   - Tính hệ số co giãn từ `fit-width` / `fit-height` (nếu có trên `\GeoViewport` hoặc kế thừa từ `geofigure`):
     - `aspect=equal`: $u_x = u_y = \min(W_{\text{fit}}/\Delta x, H_{\text{fit}}/\Delta y)$.
     - `aspect=auto`: $u_x = W_{\text{fit}}/\Delta x$, $u_y = H_{\text{fit}}/\Delta y$.
     - Gán `\tikzset{x=<ux>pt, y=<uy>pt}` và lưu `\l__geodraw_unit_x_fp`, `\l__geodraw_unit_y_fp` (mặc định `28.45274` pt/đơn vị).
   - Nới riêng hộp `\clip` bằng `label-margin` (mặc định `6mm` = `17.00787pt`):
     $$\Delta_x = \frac{\text{margin}_{\text{pt}}}{u_x}, \quad \Delta_y = \frac{\text{margin}_{\text{pt}}}{u_y}$$
     Xuất `\clip (gxmin - \Delta_x, gymin - \Delta_y) rectangle (gxmax + \Delta_x, gymax + \Delta_y);`.
   - Nếu `draw=true`, vẽ khung chữ nhật đúng bằng **Hộp Hình học** `[gxmin, gxmax] x [gymin, gymax]` (không dùng hộp nới nhãn).

### Task 3.2: Thuật toán Cắt Đoạn Liang–Barsky Thuần `l3fp`

- **Hàm `\__geodraw_clip_segment:nnnnNN #1 #2 #3 #4 #5 #6`:** Nhận điểm gốc $(x_0, y_0)$ và vector hướng $(u_x, u_y)$, khoảng tham số ban đầu $[t_{\min}, t_{\max}]$:
  - Với `\GeoDrawLine`: khởi tạo $[t_{\min}, t_{\max}] = [-10^9, 10^9]$.
  - Với `\GeoDrawRay`: khởi tạo $[t_{\min}, t_{\max}] = [0, 10^9]$ (tia chỉ đi về phía $t \ge 0$!).
- **4 bất phương trình biên hộp `[gxmin, gxmax] x [gymin, gymax]`** ($p_k t \le q_k$):
  1. $p_1 = -u_x,\ q_1 = x_0 - x_{\min}$
  2. $p_2 = u_x,\ q_2 = x_{\max} - x_0$
  3. $p_3 = -u_y,\ q_3 = y_0 - y_{\min}$
  4. $p_4 = u_y,\ q_4 = y_{\max} - y_0$
- **Xử lý biên:** Nếu $|p_k| < 10^{-12}$ (song song cạnh hộp) và $q_k < 0$ $\to$ nằm hoàn toàn ngoài hộp (`\l__geodraw_clip_ok_bool = false`, bỏ qua không vẽ). Nếu sau 4 bước $t_{\min} > t_{\max}$ $\to$ không cắt hộp (bỏ qua êm ái). Ngược lại trả hai đầu mút $A = P_0 + t_{\min}\vec{u}$, $B = P_0 + t_{\max}\vec{u}$.

### Task 3.3: `\GeoGrid` (2D $Oxy$ & 3D $Oxyz$)

1. **Chế độ 2D (`axes-3d=false`):**
   - Đọc phạm vi từ `\l__geodraw_vp_*_fp` (fallback `[-4, 4]`).
   - Nếu `grid=true`: vẽ lưới bằng `\draw[\GeoThemeStyle{grid}]` (nếu `subgrid=true`, vẽ thêm lưới bước `step/2` nhạt hơn 50%).
   - Nếu `axes=true`: vẽ trục $Ox, Oy$ bằng `\GeoThemeStyle{axes}` kèm `x-label`, `y-label`, `origin-label` (đặt `below left` cách gốc `1.5mm`).
   - Nếu `x-ticks=pi`: lặp $k \in \mathbb{Z}$ trong phạm vi chia bước $\pi/2$ (`1.5707963`), tự định dạng nhãn $-\pi, -\frac{\pi}{2}, \frac{\pi}{2}, \pi, \dots$.
2. **Chế độ 3D (`axes-3d=true` hoặc `projection=` đang bật):**
   - Tạo tạm 4 điểm 3D trong `\GeoScopeBegin..\GeoScopeEnd` (`O=(0,0,0)`, `X=(xmax,0,0)`, `Y=(0,ymax,0)`, `Z=(0,0,zmax)`), chiếu qua `\GeoExportTikZ`, vẽ 3 tia mũi tên chuẩn SGK kèm nhãn `x-label`, `y-label`, `z-label`, `origin-label`.
3. Khi `layers=true`: bọc lưới trong `geo-grid`.

---

## Phần 5: Phase 4 — Bộ Lệnh Vẽ 2D Chuyên biệt & Lệnh Đa hình `\GeoDraw`

### Task 4.1–4.11: 11 Renderer 2D (`src-draw/geodraw-2d.code.tex`)

1. **`\GeoDrawPoint`:** Hỗ trợ `shape=dot|hollow|cross|diamond`, `size=` (mặc định `1.4pt`), `label=true` (nếu bật, gọi trực tiếp `\GeoDrawLabel` sau khi vẽ chấm), và `layers=true` $\to$ `geo-nodes`.
2. **`\GeoDrawSegment`:** Tách danh sách theo `;` (`\seq_set_split:Nnn \l_tmpa_seq { ; } {#2}`), mỗi cụm phải có đúng 2 điểm. Hỗ trợ `extend`, `extend-start`, `extend-end` (chỉ áp dụng khi độ dài đoạn $> 10^{-12}$, chống chia cho `0`). Nếu `label=` khác rỗng, xuất `node[midway, <label-pos>, sloped?] {<label>}` trên đường nối.
3. **`\GeoDrawRay`:** Tách theo `;`, mỗi cụm 2 điểm $(A, B)$. Nếu `length=auto` và viewport hoạt động $\to$ gọi Liang–Barsky với $[0, 10^9]$; ngược lại dùng độ dài `length` (mặc định `8`). Hỗ trợ `label=` tại `end` hoặc `mid`.
4. **`\GeoDrawLine`:** Chỉ nhận object `line2d` (hoặc `line3d` khi 3D). Tự động đăng ký vào `\l__geodraw_drawn_lines_clist`. Khi cắt Liang–Barsky thành công và có `label=`, đặt nhãn tại đầu `end`/`start` lùi vào trong `2mm` theo hướng đường thẳng và lệch pháp tuyến `2.5mm`.
5. **`\GeoDrawVector`:** Nhận 1 object (`point`/`vector`) vẽ từ `(0,0)` tới `(x,y)` hoặc 2 điểm `{A, B}`, luôn gắn `->` và tùy chọn `label=`.
6. **`\GeoDrawCircle`:** Kiểm tra `\GeoIfType{#1}{circle}` và `dim=2`. Tự đăng ký vào `\l__geodraw_drawn_circs_clist`. Hỗ trợ `show-center=true`, `show-radius=<deg>` + `radius-label=`, và `pattern=` (tô `\fill[pattern=..., pattern color=...]`).
7. **`\GeoDrawArc`:** Đọc `cx, cy, r, start_angle, end_angle`; hỗ trợ `label=` đặt tại điểm giữa góc `(start_angle + end_angle)/2`.
8. **`\GeoDrawSector`:** Kiểm tra `sector, segment, annulus`. Dùng `\__geodraw_on_layer:nn { geo-fill }`, hỗ trợ cả `fill=`/`fill-opacity=` lẫn `pattern=` đen trắng.
9. **`\GeoDrawPolygon`:** Nếu truyền 1 ID có `\GeoTypeOf = triangle`, tự động đọc `<id>_A, <id>_B, <id>_C`; ngược lại cần $\ge 3$ điểm. Hỗ trợ `show-vertices=true` và `pattern=`.
10. **`\GeoDrawConic`:**
    - `ellipse`: `ellipse[x radius=a, y radius=b]` xoay `theta` tại `(cx, cy)`.
    - `hyperbola`: vẽ 2 nhánh `(\pm a cosh(t), b sinh(t))`. Nếu `show-asymptotes=true`, vẽ 2 đường tiệm cận qua `(cx, cy)` với góc `theta \pm atan2(b, a)` (cắt theo `\GeoViewport` nếu có!).
    - `parabola`: tính $p = 2\|F - V\|$, vẽ `(t^2/(2p), t)`. Nếu `show-directrix=true`, vẽ đường chuẩn vuông góc trục tại $x' = -p/2$.
    - Chung: `show-foci=true` (chấm `aux-point` tại 2 tiêu điểm $F_1, F_2$ tính từ $c = \sqrt{a^2 \pm b^2}$), `show-axes=true`.
11. **`\GeoDrawLocus`:** Mở `\GeoScopeBegin` mỗi bước `i = 0..steps`, lưu tọa độ điểm `point=` vào sequence. Khi `jump-threshold > 0`, nếu $\|P_i - P_{i-1}\| > \text{threshold}$ hoặc gặp `nan` $\to$ kết thúc đường dẫn hiện tại và mở đường dẫn mới (không nối thẳng qua tiệm cận!). Hỗ trợ `show-direction=true` gắn mũi tên tại trung điểm nhánh chính.

### Task 4.12: Bộ Điều phối Đa hình `\GeoDraw` (`src-draw/geodraw-dispatch.code.tex`)

```text
\GeoTypeOf{id}:
  point                     -> \GeoDrawPoint[#1]{id}
  line2d | line3d           -> \GeoDrawLine[#1]{id}
  circle                    -> \GeoDrawCircle[#1]{id}
  sphere                    -> \GeoDrawSphere[#1]{id}
  plane                     -> \GeoDrawPlane[#1]{id}
  arc                       -> \GeoDrawArc[#1]{id}
  triangle                  -> \GeoDrawPolygon[#1]{id}
  ellipse|hyperbola|parabola-> \GeoDrawConic[#1]{id}
  sector|segment|annulus    -> \GeoDrawSector[#1]{id}
  khác / rỗng               -> cảnh báo wrong-kind / undefined
```

---

## Phần 6: Phase 5 — Động cơ Vẽ Hình học Không gian 3D (`src-draw/geodraw-3d.code.tex`)

### Task 5.1: Cầu nối Chiếu 3D Có Cache (`\__geodraw_get_xy:nNN`)

- Khi `\l__geodraw_threed_bool = false`: đọc trực tiếp `\GeoValP{#1.x}`, `\GeoValP{#1.y}` (nếu `dim != 2`, phát `not-plane`).
- Khi `\l__geodraw_threed_bool = true`:
  - Kiểm tra `\prop_if_in:NnF \l__geodraw_proj_done_prop {#1}`: nếu chưa chiếu trong lần mở `geofigure` này, gọi `\GeoExportTikZ[projection=..., view=..., axes=...]{#1}` và đánh dấu vào `proj_done_prop` (tránh gọi lại nhiều lần cho cùng 1 điểm!).
  - Đọc `\GeoValP{#1.u}`, `\GeoValP{#1.v}` (và `.w` khi tính chiều sâu camera).

### Task 5.2: `\GeoDrawPlane` (Kèm Ký hiệu Góc $(\alpha)$ Chuẩn SGK)

- **Chế độ `through={A,B,C(,D)}`:** Chiếu các điểm 3D; nếu có 3 điểm $A, B, C$, tự tính đỉnh thứ 4 $D = A + C - B$ để khép hình bình hành.
- **Chế độ mặc định (không có `through=`):** Từ pháp tuyến đơn vị $\mathbf{n} = (\text{unx}, \text{uny}, \text{unz})$, chọn vector phụ $\mathbf{t}$ không song song $\mathbf{n}$, tính cặp cơ sở trực chuẩn mặt phẳng $\mathbf{e}_1 = \frac{\mathbf{n} \times \mathbf{t}}{\|\mathbf{n} \times \mathbf{t}\|}$, $\mathbf{e}_2 = \mathbf{n} \times \mathbf{e}_1$, tạo 4 đỉnh quanh `center` cạnh `size`, chiếu tạm qua `\GeoExportTikZ`.
- **Vẽ ký hiệu tên mặt phẳng `label=$(\alpha)$` ở góc `label-corner` (`sw` mặc định):** Tại đỉnh góc tương ứng $V_0$ với hai vector cạnh màn hình $\vec{u}, \vec{v}$ hướng vào trong, tính điểm lùi vào trong theo $\vec{u}, \vec{v}$ một đoạn `6mm` để vẽ 2 vạch góc song song hai cạnh biên và đặt node chữ ở giữa!

### Task 5.3: `\GeoDrawSphere`

- Chiếu tâm cầu `(cx, cy, cz)` sang `(u_c, v_c)`. Vẽ đường tròn ngoại tiếp bán kính biểu kiến `r` bằng `primary` (hoặc `shade` nếu bật).
- Nếu `equator=true`: vẽ elip ngang bán trục $(r, r\sin(\text{tilt}))$: nửa cung $0^\circ..180^\circ$ (phía sau) vẽ bằng `hidden`, nửa cung $180^\circ..360^\circ$ (phía trước) vẽ bằng `secondary`.
- Nếu `cut-by=<plane>` khác rỗng: gọi giải giao tuyến (hoặc tính hình chiếu tâm cầu lên mặt phẳng từ `a,b,c,d`), nếu $d < R$ thì chiếu các điểm mẫu trên đường tròn giao tuyến và tách nét trước/sau theo `w` (`.w < w_center` $\to$ `hidden`).

### Task 5.4: `\GeoDrawSolid` (`faces=` & `cylinder` / `cone`)

1. **Chế độ `polyhedron` (`faces={{F1},{F2},...}`):**
   - Chiếu toàn bộ đỉnh xuất hiện trong các mặt.
   - Với mỗi mặt $F_k = \{P_1, P_2, P_3, \dots\}$: tính tích có hướng trên màn hình của 2 cạnh đầu tiên $\Delta_z = (u_2 - u_1)(v_3 - v_1) - (v_2 - v_1)(u_3 - u_1)$ (sau khi xác định hướng camera theo tích vô hướng pháp tuyến 3D với tia nhìn từ `view=`). Đánh dấu mặt $F_k$ là `visible` nếu hướng về camera.
   - Tập hợp tất cả các cạnh vô hướng $(A, B)$: nếu có **ít nhất 1** mặt chứa $(A, B)$ là `visible` $\to$ vẽ cạnh bằng `primary`; ngược lại mọi mặt chứa $(A, B)$ đều quay ra sau $\to$ vẽ cạnh bằng `hidden` (nét đứt)!
   - Nếu `highlight-face=` khác rỗng: tô màu nổi bật đa giác thiết diện ở tầng `geo-fill` (hoặc vẽ nét `accent`).
2. **Chế độ `shape=cylinder | cone`:** Chiếu `center` và `top`/`apex`, vẽ đáy elip (tỉ lệ nén trục phụ theo góc `elevation` của `view=`, nửa sau `hidden`), 2 đường sinh tiếp xúc hai bên, và đường cao `show-axis=true` bằng nét `hidden`.

---

## Phần 7: Phase 6 — Đánh dấu Hình học & Gán nhãn Thông minh (`src-draw/geodraw-marks.code.tex`)

### Task 7.1: Bộ 5 Lệnh `\GeoMark*` Độc lập `scale=` / `fit-width=`

- **Công thức quy đổi Đơn vị Giấy $\to$ Tọa độ Thực (Paper-to-Coord Scale Sync):**
  - Với mọi hình có `fit-width`/`fit-height` (hoặc `scale=`), đơn vị màn hình hiện hành của trục $x, y$ đã được lưu trong `\l__geodraw_unit_x_fp`, `\l__geodraw_unit_y_fp` (pt/đơn vị tọa độ; hoặc đọc trực tiếp từ `\pgf@xx`, `\pgf@yy` của PGF nếu người dùng tự truyền `scale=` trên `geofigure`!).
  - **Đọc trực tiếp vector đơn vị PGF (`\pgf@xx`, `\pgf@yy`):** Giải pháp chuẩn xác nhất trong TikZ là đọc `\fp_set:Nn \l_tmpa_fp { \dim_to_fp:n { \the\pgf@xx } }` ngay lúc thực thi lệnh `\GeoMark*`. Khi đó:
    $$\text{coord\_size} = \frac{\text{paper\_size\_pt}}{\|\mathbf{e}_{\text{PGF}}\|_{\text{pt}}}$$
    Nhờ đọc trực tiếp `\pgf@xx`, `\GeoMarkRightAngle[size=2.5mm]` luôn có đúng cạnh `2.5mm` trên giấy ngay cả khi người dùng viết `\begin{geofigure}[scale=0.45]` hay `\GeoViewport[fit-width=7cm]`!
- **Chi tiết 5 lệnh:**
  1. `\GeoMarkRightAngle`: `mark=square` (vẽ 2 đoạn vuông góc từ $B + s\hat{u} + s\hat{v}$) hoặc `mark=dot` (cung $90^\circ$ + chấm tròn bán kính `0.5pt` ở giữa). Hỗ trợ `fill=`.
  2. `\GeoMarkAngle`: Vẽ `arcs` cung đồng tâm cách nhau `gap`, hỗ trợ `ticks` vạch chéo giữa cung, `reflex=true` (đảo chiều cung nếu $\Delta\theta < 180^\circ$), `directed=true` (`->`), `fill=`, và `label=` tại `eccentricity * radius`.
  3. `\GeoMarkEqual`: 4 kiểu `mark=tick|cross|circle|wave`, lặp `ticks` lần với bước `gap`, hỗ trợ `tilt=` (độ).
  4. `\GeoMarkParallel`: Vẽ `arrows` (`1..3`) đầu mũi tên `>` tại vị trí `pos` dọc theo từng cặp đoạn $(A,B), (C,D)$.
  5. `\GeoMarkLength`: `style=dimension` (vẽ 2 vạch gióng vuông góc dài `offset + 1.5mm` + đường `<->` cách cạnh `offset` về phía `side=left|right`) hoặc `style=brace` (dùng TikZ `decorations.pathreplacing`). Khi `label=auto`, đọc `\GeoDistanceVal{A}{B}`.

### Task 7.2: `\GeoDrawLabel` Thống nhất

1. **Tự động phát hiện chế độ:** Nếu truyền `pos=` hoặc `text=` $\to$ mặc định `mode=manual`; ngược lại `mode=auto`.
2. **Hỗ trợ cả Điểm & Đối tượng Hình học:**
   - Với `point`: chạy thuật toán lực đẩy (tâm cụm điểm hoặc tâm `\GeoViewport` nếu chỉ có 1 điểm) + né toàn bộ đường thẳng/đường tròn trong `\l__geodraw_drawn_lines_clist` / `\l__geodraw_drawn_circs_clist` (khi `auto-avoid=true`) + `avoid=`, kết hợp khử trùng góc cặp điểm gần nhau ($< 0.8\text{ cm}$), rồi xuất dịch chuyển Canvas `+(dx_pt pt, dy_pt pt)`.
   - Với `line2d`: đặt nhãn ở đầu `end` lùi vào `3mm` bên trong `\GeoViewport` và lệch pháp tuyến `2.5mm`.
   - Với `circle`: quét 8 hướng chuẩn ($0^\circ, 45^\circ, \dots$) trên đường tròn, chọn điểm ít gần đường thẳng/điểm khác nhất.
3. **Nền che nét (`halo=true`):** Gắn thêm style `\GeoThemeStyle{label-halo}` vào `node` chứa nhãn (đối với `blueprint`, `label-halo` tự động có `fill=#0F172A`, giúp chữ trắng không bị nét trắng gạch ngang!).
4. **Định dạng thông minh & `labels={...}`:** Tra map `labels={...}` trước; nếu không có mới chạy `\__geodraw_format_node_label:nN` (`A'` $\to A^{\prime}$, `H_a` $\to H_a$).

---

## Phần 8: Chiến lược Kiểm thử Đa Engine, Lộ trình Sprint & Tiêu chí Nghiệm thu

### 8.1. Ma trận 20 Bộ Kiểm thử Tự động (`testfiles/` & `qa/`)

| # | Mã Test | Phạm vi kiểm chứng | Công cụ |
|---:|---|---|---|
| 1 | `qa/lint_frontend.py` | 0 biến/hàm `\__fastgeo_*` hay `\g__fastgeo_*` trong toàn bộ `src-draw/*.code.tex` & `fastgeo-draw.sty`. | Python lint |
| 2 | `qa/lint_messages.py` | 100% mã `l3msg` khai báo khớp với nơi gọi trên cả `fastgeo.sty` và `fastgeo-draw.sty`. | Python lint |
| 3 | `qa/lint_variables.py` & `lint_conditionals.py` | 0 biến chưa khai báo / chưa dùng, 0 nhánh điều kiện lỗi. | Python lint |
| 4 | `draw2-01-core-keys` | Parser `kebab-case`, truyền `<TikZ-opts>` trực tiếp, 6 cờ vai trò hạng nhất, đơn vị giấy TeX. | `l3build` (3 engines) |
| 5 | `draw2-02-zero-nan` | Stress test truyền `nan`, ID không tồn tại, 2 điểm trùng nhau, sai kiểu vào **toàn bộ 25 lệnh** $\to$ 0 lỗi TikZ. | `l3build` (3 engines) |
| 6 | `draw2-03-geofigure` | Cô lập scope/setup, `canvas=` nền tối, `layers=true`, `baseline=`. | `l3build` (3 engines) |
| 7 | `draw2-04-theme-3tier` | Kế thừa `inherits=`, đổi `primary` lan truyền xuống `segment`/`circle`, `\GeoThemeStyle` expandable, ghi đè sạch preset. | `l3build` + `qa/test_theme_v2.py` |
| 8 | `draw2-05-presets-visual` | Biên dịch & kiểm tra log/SVG cả 5 preset: `default`, `exam`, `textbook`, `slide`, `blueprint`. | Python + `pdftocairo` |
| 9 | `draw2-06-viewport-clip` | `\GeoViewport` `aspect=equal|auto`, `fit-width`, `outlier-factor`/`arrows`, tách hộp hình học vs `label-margin`. | `l3build` (3 engines) |
| 10 | `draw2-07-liang-barsky` | Cắt `\GeoDrawLine` và `\GeoDrawRay` song song biên, ngoài biên, cắt chéo 4 cạnh hộp. | `l3build` (3 engines) |
| 11 | `draw2-08-grid-2d-3d` | `\GeoGrid` 2D (`grid=false`, `subgrid=true`, `x-ticks=pi`) và 3D $Oxyz$. | `l3build` (3 engines) |
| 12 | `draw2-09-primitives-2d` | `\GeoDrawPoint` (`shape=`, `label=true`), `\GeoDrawSegment` (nhiều đoạn `;`, `sloped`), `\GeoDrawVector`, `\GeoDrawCircle` (`show-center`, `show-radius`), `\GeoDrawArc`, `\GeoDrawPolygon`. | `l3build` (3 engines) |
| 13 | `draw2-10-sector-pattern` | `\GeoDrawSector` 3 nhánh (`sector`/`segment`/`annulus`), `pattern=north east lines`, tầng `geo-fill`. | `l3build` (3 engines) |
| 14 | `draw2-11-conic-pedagogy` | `\GeoDrawConic` (`ellipse`, `hyperbola` 2 nhánh, `parabola`, `show-foci`, `show-asymptotes`, `show-directrix`, `show-axes`). | `l3build` (3 engines) |
| 15 | `draw2-12-locus` | `\GeoDrawLocus` với `jump-threshold`, điểm `nan` giữa chừng, `show-direction`. | `l3build` (3 engines) |
| 16 | `draw2-13-dispatch` | `\GeoDraw` đa hình cho 100% các kiểu 2D/3D trong 1 danh sách hỗn hợp. | `l3build` (3 engines) |
| 17 | `draw2-14-3d-plane-sphere` | `\GeoDrawPlane` (`through=`, góc `$(\alpha)$`) và `\GeoDrawSphere` (xích đạo thấy/khuất, `cut-by=`). | `l3build` (3 engines) |
| 18 | `draw2-15-3d-solid` | `\GeoDrawSolid` tự tách cạnh khuất trên chóp/lăng trụ, `highlight-face`, `shape=cylinder|cone`. | `l3build` (3 engines) |
| 19 | `draw2-16-marks-paper-units` | 5 lệnh `\GeoMark*` giữ đúng kích thước giấy ở `scale=0.4` vs `scale=1.5` (đọc `\pgf@xx`), gồm `mark=dot`, `reflex`, `ticks`, `arrows`, `brace`/`dimension`. | `l3build` + SVG check |
| 20 | `draw2-17-labels-unified` | `\GeoDrawLabel` tự né nét `auto-avoid`, nhãn cho `line2d`/`circle`, `labels={...}`, `halo=true`, `leader=true`. | `l3build` (3 engines) |

### 8.2. Lộ trình Thực thi Theo 7 Sprint (Atomic Commits)

1. **Sprint 1 — Backend Contract & Dọn Di sản:** Bổ sung `plane-sphere-intersect` + `\GeoDistanceVal` ở backend; gỡ bỏ `src/fastgeo-draw.code.tex`, `\GeoActivatePrintStyles`, `\GeoLocusPlot` cũ; thiết lập `src-draw/PARTS` & `tools/assemble_draw.lua`; chạy `lint_frontend` + `l3build check` phần lõi toán học.
2. **Sprint 2 — Core & Theme Engine (`geodraw-core` + `geodraw-theme`):** Xây dựng parser thống nhất, đơn vị giấy, `Zero-NaN`, `geofigure` (`canvas`, `layers`), hệ thống Theme 3 tầng + 5 Preset; chạy test `draw2-01..05`.
3. **Sprint 3 — Viewport, Liang–Barsky & Grid (`geodraw-viewport`):** Cài đặt `\GeoViewport`, thuật toán cắt đường thẳng/tia, và `\GeoGrid` 2D/3D; chạy test `draw2-06..08`.
4. **Sprint 4 — Toàn bộ 2D & Đa hình (`geodraw-2d` + `geodraw-dispatch`):** Cài đặt 11 lệnh 2D + `\GeoDraw`; chạy test `draw2-09..13`.
5. **Sprint 5 — Động cơ 3D (`geodraw-3d`):** Cài đặt cầu nối 3D có cache, `\GeoDrawPlane`, `\GeoDrawSphere`, `\GeoDrawSolid`; chạy test `draw2-14..15`.
6. **Sprint 6 — Đánh dấu & Nhãn Thông minh (`geodraw-marks`):** Cài đặt 5 lệnh `\GeoMark*` theo `\pgf@xx` và `\GeoDrawLabel` hợp nhất; chạy test `draw2-16..17`.
7. **Sprint 7 — Ví dụ Thực chiến, Tài liệu & Nghiệm thu Toàn hệ thống:** Tạo 3 ví dụ End-to-End trong `examples/`, cập nhật đồng bộ `api/api-001_fastgeo-developer-reference.md`, `api/api-002_fastgeo-user-reference.md` và `manuals/`; chạy toàn bộ 20 bộ test trên **cả 3 engine (`pdftex`, `xetex`, `luatex`)**.

### 8.3. Bảng Checkpoints Nghiệm thu (`CP-01` $\to$ `CP-12`)

| Checkpoint | Tiêu chí Pass / Fail định lượng |
|---|---|
| `CP-01` | `texlua tools/assemble.lua --check` & `texlua tools/assemble_draw.lua --check` trả exit code `0`. |
| `CP-02` | `python qa/lint_frontend.py` báo `0 private name(s) used` trên toàn bộ `src-draw/` và `fastgeo-draw.sty`. |
| `CP-03` | `python qa/lint_messages.py` & `qa/lint_variables.py` báo `0` lỗi/cảnh báo biến hoặc message chưa khai báo. |
| `CP-04` | 100% lệnh/khóa dùng `kebab-case`; grep `style\s*=` hoặc `_` trong tên khóa người dùng của `src-draw/` trả `0` kết quả. |
| `CP-05` | Toàn bộ test `Zero-NaN` (`draw2-02`) biên dịch `0` lỗi TikZ khi nhận `nan`, điểm trùng, hoặc ID thiếu. |
| `CP-06` | Test Theme 3 tầng chứng minh: đổi `primary` tự lan truyền sang 9 nét hình học; `blueprint` tự tô nền `#0F172A`. |
| `CP-07` | `\GeoViewport[label-margin=6mm]` giữ nguyên tọa độ cắt Liang–Barsky của `\GeoDrawLine` trong khi nới `\clip` đúng `6mm`. |
| `CP-08` | `\GeoDrawConic` vẽ đủ 2 nhánh Hypebol, tiệm cận và tiêu điểm; `\GeoDrawLocus` ngắt nhánh sạch tại điểm nhảy/vô cực. |
| `CP-09` | `\GeoDrawSolid` tự tách đúng cạnh thấy (`primary`) vs cạnh khuất (`hidden`) trên hình chóp; `\GeoDrawPlane` vẽ góc `$(\alpha)$`. |
| `CP-10` | `\GeoMarkRightAngle` & `\GeoMarkLength` giữ sai số kích thước trên giấy $< 1\%$ khi thay đổi `scale=0.4` và `scale=1.5`. |
| `CP-11` | `l3build check` đạt **100% PASS trên cả 3 engine (`pdftex`, `xetex`, `luatex`)**. |
| `CP-12` | 3 ví dụ End-to-End (Olympiad `exam`, Hyperbol `textbook`, Không gian 3D `blueprint`) biên dịch sạch 0 lỗi, `api-001`/`api-002`/`manuals/` đồng bộ 100%. |
