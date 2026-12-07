# KẾ HOẠCH TRIỂN KHAI KỸ THUẬT CHI TIẾT: `fastPlots` (v0.1.0-alpha)
## Lớp Frontend Đồ họa Zero-Boilerplate (Auto-Scaling + Theme Engine) cho `fastStats.sty`

- **Mã kế hoạch:** `plan_09_2026-11-18`
- **Ngày lập:** `2026-11-18`
- **Tài liệu đặc tả nguồn:** `design/design-002_2026-11-18_fastplots-frontend-api-specification.md`
- **Mã nguồn đối chiếu (Ground-Truth):**
  - `fastStats.sty` (v1.0.0-phase2)
  - `core/faststats-kernel.code.tex` (Dòng 57–76, 117–324)
  - `core/faststats-math.code.tex` (Dòng 262–537, 1240–1317)
  - `module2/faststats-m2-getters.code.tex` (Dòng 1–28, 92–472, 1228–1235)
  - `module2/faststats-m2-irexport.code.tex` (Dòng 1–919)
  - `examples/ex_15_theme_engine_tikz/ex_15_2026-11-18_showcase_5_phong_cach_theme_tikz.tex`

---

## PHẦN 1: KIỂM TOÁN TƯƠNG THÍCH & HỢP ĐỒNG GIAO TIẾP (`fastStats` $\leftrightarrow$ `fastPlots`)

### 1.1. Đối soát Tên Biến Nội bộ (`fastStats` Ground-Truth)
Qua kiểm tra trực tiếp `core/faststats-kernel.code.tex` (dòng 57–76), toàn bộ cấu trúc dữ liệu của một dataset `<id>` được lưu ở phạm vi toàn cục (`g__faststats_<id>_...`):

| Tên biến đặc tả (`api_10`) | Tên biến thực tế trong `faststats-kernel.code.tex` | Kiểu `expl3` | Trạng thái & Lưu ý cho `fastPlots` |
|---|---|---|---|
| `g__faststats_<id>_type_tl` | `g__faststats_#1_type_tl` (dòng 57) | `tl` | **Khớp 100%.** Chứa `raw`, `freq`, `grouped`, `rv`, `categorical`, `bivariate`, `multiseries`, `contingency`, `series`. |
| `g__faststats_<id>_labels_seq` | `g__faststats_#1_labels_seq` (dòng 60) | `seq` | **Khớp 100%.** Dùng trực tiếp cho nhãn `Pie` và `grouped` mà không bị escape làm hỏng LaTeX. |
| `g__faststats_<id>_lower_fp_seq` | `g__faststats_#1_lower_fp_seq` (dòng 61) | `seq` | **Khớp 100%.** Chỉ có dữ liệu với `type = grouped`. |
| `g__faststats_<id>_upper_fp_seq` | `g__faststats_#1_upper_fp_seq` (dòng 62) | `seq` | **Khớp 100%.** Chỉ có dữ liệu với `type = grouped`. |
| `g__faststats_<id>_values_fp_seq` | `g__faststats_#1_values_fp_seq` (dòng 63) | `seq` | **Khớp 100%.** Chứa $x_i$ cho `raw`, `freq`, `rv`, `bivariate` và trung điểm $c_i$ cho `grouped`. |
| `g__faststats_<id>_y_values_fp_seq` | `g__faststats_#1_y_values_fp_seq` (dòng 72) | `seq` | **Khớp 100%.** Chỉ có dữ liệu với `type = bivariate`. |
| `g__faststats_<id>_weights_fp_seq` | `g__faststats_#1_weights_fp_seq` (dòng 64) | `seq` | **Khớp 100%.** Chứa tần số $n_i$ hoặc xác suất $p_i$ (`rv`). |
| `g__faststats_<id>_cum_weights_fp_seq` | `g__faststats_#1_cum_weights_fp_seq` (dòng 65) | `seq` | **Khớp 100%.** Chứa tần số tích lũy $C_i$ hoặc $F_i$ (`rv`). |
| `g__faststats_<id>_rel_weights_fp_seq` | `g__faststats_#1_rel_weights_fp_seq` (dòng 66) | `seq` | **Khớp 100%.** Chứa $n_i / N$. |
| `g__faststats_<id>_meta_prop` | `g__faststats_#1_meta_prop` (dòng 68) | `prop` | **Khớp 100%.** Khóa `n_total` lưu tổng $N$ cho mọi loại 1D/categorical/rv. |
| `g__faststats_<id>_metrics_prop` | `g__faststats_#1_metrics_prop` (dòng 69) | `prop` | **Khớp, nhưng cần lưu ý:** `bivariate` **KHÔNG** lưu `min_x, max_x, min_y, max_y` trong `metrics_prop` (chỉ có `mean_x, mean_y, pearson_r, reg_slope, reg_intercept`). Do đó `fastPlots` phải quét `values_fp_seq` và `y_values_fp_seq` để dò biên `Scatter`. |

### 1.2. Đối soát Chữ ký Hàm Nội bộ (`module2/*.code.tex`)

| Hàm `fastStats` dự kiến gọi | Chữ ký thực tế đã xác minh | Ghi chú & Adapter nội bộ `\__fastplots_...` |
|---|---|---|
| `\__faststats_assert_exists:nTF` | `kernel.code.tex:117` (`#1: id`, `#2: T`, `#3: F`) | Dùng thay cho kiểm tra thủ công `\tl_if_exist:cTF`; nếu `F`, phát `\msg_error:nnn { fastplots } { dataset-not-found } {#1}`. |
| `\faststats_get_group_count:n` | `getters.code.tex:95` (expandable) | Trả về số nhóm/điểm $k$. |
| `\faststats_get_density_at:nnn` | `getters.code.tex:342` (`#1: id, #2: i, #3: round`) | **Truyền `#3 = -1`** để lấy full 16 chữ số `l3fp` (đã xác minh tại `getters.code.tex:21-26`). |
| `\faststats_get_rel_freq_at:nnn` | `getters.code.tex:145` (`#1: id, #2: i, #3: round`) | Truyền `#3 = -1` để lấy giá trị thô cho Auto-Scaling. |
| `\faststats_get_quartile:nnnN` | `getters.code.tex:472` (`#1: id, #2: r, #3: round, #4: tl`) | Truyền `#3 = -1` để vẽ đường gióng `show quartiles=true` chính xác tuyệt đối. |
| `\faststats_export_hist_rects:nnnN` | `irexport.code.tex:290` (`#1: id, #2: y_mode, #3: round, #4: tl`) | Lưu ý: `y_mode` của `fastStats` là `freq` \| `rel` \| `density` (không phải `relfreq`). Cần adapter ánh xạ `relfreq` $\to$ `rel`! |
| `\faststats_export_ogive_coords:nnnN` | `irexport.code.tex:330` (`#1: id, #2: y_mode, #3: round, #4: tl`) | Tương tự: ánh xạ `relfreq` $\to$ `rel` trước khi gọi. |
| `\faststats_export_pie_angles:nnnN` | `irexport.code.tex:523` (`#1: id, #2: start, #3: round, #4: tl`) | Trả về `start/end/span/pct/label, ...` (nhãn đã thoát `/` và `,`). |
| `\faststats_export_scatter_coords:nnN` | `irexport.code.tex:549` (`#1: id, #2: round, #3: tl`) | Dùng cho `\StatPlotCoords`; trong `\StatPlotScatter` nên đọc trực tiếp `values_fp_seq` & `y_values_fp_seq` để ánh xạ sang `cm` bằng `l3fp`. |
| `\faststats_export_step_cdf:nnN` | `irexport.code.tex:401` (`#1: id, #2: round, #3: tl`) | Trả về `-inf/x1/0, x1/x2/F1, ...`; với `\StatPlotStepCDF` ta đọc trực tiếp `values_fp_seq` & `cum_weights_fp_seq` để vẽ chính xác đầu mút đặc/rỗng. |

### 1.3. Chiến lược Quản lý Thư viện `TikZ` & Không gian tên (`catcode` Safety)
1. **Nạp thư viện `TikZ` tại preamble của `fastplots.sty`:**
   - Gọi `\RequirePackage{tikz}` và `\usetikzlibrary{arrows.meta, calc, patterns, patterns.meta, shadows, decorations.pathmorphing, backgrounds}` **trước** hoặc ngoài phạm vi thay đổi catcode bất thường (`\ProvidesExplPackage` giữ `:` làm letter và `_` làm letter, nên phải gọi `\usetikzlibrary{...}` hoặc `\tikzset{...}` thông qua `\ExplSyntaxOff ... \ExplSyntaxOn` nếu chứa `:` trong key TikZ như `>=stealth`, `patterns.meta`, hoặc dùng `\use:n` / wrapper an toàn).
   - **Quy tắc vàng:** Mọi khối `\tikzset{...}` định nghĩa Semantic Style Slots cố định trong `fastplots-themes.code.tex` phải đặt **bên ngoài** `\ExplSyntaxOn` (dùng `\ExplSyntaxOff` tạm thời hoặc ở đầu/cuối file) để dấu hai chấm `:` trong `arc (a:b:r)` và dấu gạch dưới `_` trong tên theme (`sgk_bw`, `modern_flat`) giữ nguyên catcode chuẩn của LaTeX2e/TikZ!
   - Khi sinh style động từ `expl3` (trong `\FastPlotDefineTheme`), dùng `\char_generate:nn { `\_ } { 12 }` hoặc `\tl_to_str:n` cho tên theme có dấu `_`, và `\use:x` kết hợp `\exp_not:N` cho các macro `TikZ`.

---

## PHẦN 2: THIẾT KẾ CHI TIẾT TỪNG MÔ-ĐUN (MODULE-BY-MODULE BLUEPRINT)

### 2.1. `api/fastplots.sty` (Entry-Point)
- **Quy trình khởi tạo:**
  1. `\NeedsTeXFormat{LaTeX2e}[2022-06-01]` và `\ProvidesExplPackage{fastplots}{2026/11/18}{0.1.0-alpha}{...}`.
  2. Kiểm tra `\@ifpackageloaded{fastStats}{}{\RequirePackage{fastStats}}`.
  3. Nạp `tikz` và 7 thư viện `TikZ` cần thiết (đặt ngoài `\ExplSyntaxOn` hoặc tạm ngắt bằng `\ExplSyntaxOff ... \ExplSyntaxOn` để tránh lỗi catcode khi `pgf` đọc file thư viện).
  4. Định nghĩa `\__fastplots_load_module:n #1` kiểm tra `\file_if_exist:nTF { api/#1 } { \input{api/#1} } { \input{#1} }` để chạy được cả khi biên dịch ở thư mục gốc lẫn bên trong `api/`.
  5. Nạp tuần tự theo DAG (không phụ thuộc vòng):
     `fastplots-autoscale.code.tex` $\to$ `fastplots-themes.code.tex` $\to$ `fastplots-charts.code.tex`.

### 2.2. `api/fastplots-autoscale.code.tex`
- **Biến trạng thái (`\l__fastplots_*`):**
  - `\fp`: `xmin_fp`, `xmax_fp`, `ymin_fp`, `ymax_fp`, `xstep_fp`, `ystep_fp`, `width_cm_fp`, `height_cm_fp`, `ypad_fp`, `user_xmin_fp`, `user_xmax_fp`, `user_ymin_fp`, `user_ymax_fp`.
  - `\bool`: `has_xmin_bool`, `has_xmax_bool`, `has_ymin_bool`, `has_ymax_bool`, `grid_bool`.
  - `\int`: `xticks_target_int`, `yticks_target_int`.
  - `\tl`: `axis_style_tl`, `title_tl`, `xlabel_tl`, `ylabel_tl`.
  - `\seq`: `xticks_seq`, `yticks_seq`.
- **Hệ thống khóa `l3keys` (`fastplots / axis`):**
  - `width` (`10cm`), `height` (`5.5cm`), `xmin`, `xmax`, `ymin`, `ymax`, `xticks` (`5`), `yticks` (`5`), `ypad` (`0.12`), `axis style` (`box` | `arrow` | `none`, mặc định `box`), `grid` (`true`), `xlabel`, `ylabel`, `title`.
- **Chữ ký hàm cốt lõi:**
  - `\__fastplots_scan_seq_minmax:NNN #1#2#3`: Quét `fp_seq` (`#1`) tìm `min_fp` (`#2`) và `max_fp` (`#3`) bằng `\fp_min:nn` / `\fp_max:nn`.
  - `\__fastplots_dim_to_cm:nN #1#2`: Chuyển `10cm` / `80mm` / `10` sang số thực `cm` vào `fp` (`#2`).
  - `\__fastplots_compute_nice_axis:nnnNNN #1#2#3#4#5#6`: Thuật toán Heckbert bằng `l3fp`:
    ```text
    IF (dmax - dmin) < 1e-12 THEN dmin := dmin - 0.5; dmax := dmax + 0.5
    raw_step := (dmax - dmin) / max(target_ticks - 1, 1)
    k := floor(ln(raw_step) / ln(10) + 1e-12)
    mag := 10^k ; norm := raw_step / mag
    nice_norm := {1 if <1.2; 2 if <2.2; 2.5 if <3.5; 5 if <6.5; 10 otherwise}
    step := nice_norm * mag
    nice_min := floor(dmin / step + 1e-9) * step
    nice_max := ceil(dmax / step - 1e-9) * step
    ```
  - `\__fastplots_format_tick_label:nnN #1#2#3`: Chuẩn hóa `|v| < 1e-11*|step|` thành `$0$`; làm tròn `round(v, max(0, 3 - k))`; nếu `|v| >= 100000` chuyển sang `$a \cdot 10^p$` (bỏ `a` nếu `a=1`).
  - `\__fastplots_x_cm:n #1` và `\__fastplots_y_cm:n #1` (Expandable): Quy đổi tọa độ dữ liệu sang `cm` trong `[0, W_cm]` và `[0, H_cm]` với `round(..., 5)`.
  - `\__fastplots_draw_axes:`: Vẽ lưới (`stat grid`), khung (`box`/`arrow`/`none`), vạch chia & nhãn. Với `axis style=arrow`, nếu trục `Ox` và `Oy` cắt nhau tại `(x0_cm, y0_cm)` bên trong khung, tự động bỏ qua nhãn số `0` bị trùng tại giao điểm và đặt một nhãn `$O$` lệch góc dưới-trái `below left=2pt`.

### 2.3. `api/fastplots-themes.code.tex`
- **Cấu trúc lưu trữ:**
  - `\tl_new:N \g__fastplots_current_theme_tl` (mặc định `modern_flat`).
  - `\seq_gclear_new:c { g__fastplots_palette_<name>_seq }` và `{ g__fastplots_patterns_<name>_seq }`.
  - Hàm tra cứu tuần hoàn expandable: `\FastPlotThemeColor{#1}{#2}` và `\FastPlotThemePattern{#1}{#2}` dùng `\int_mod:nn { #2 - 1 } { \seq_count:c {...} } + 1`.
- **5 Theme dựng sẵn (đồng bộ `ex_15` + `academic_serif`):**
  1. `sgk_bw`: Nền trắng, pattern tuần hoàn (`north east lines, dots, crosshatch, north west lines, horizontal lines`), viền đen `0.8pt`, nhãn nền trắng `inner sep=1pt`.
  2. `modern_flat`: Nền `#F8FAFC`, `rounded corners=4pt`, bảng màu `{flatindigo, flatteal, flatamber, flatrose, flatemerald}`, cột `rounded corners=2pt, draw=none, fill opacity=0.88`, lưới `dashed, gray!30`.
  3. `cornell_pastel`: Nền `#FFFDF7`, bảng màu `{pastelblue, pastelrose, pastelgreen, pastelamber, pastelviolet}`, `drop shadow`, viền nâu trầm.
  4. `blueprint_dark`: Nền `#0F172A`, viền `#38BDF8`, lưới `bpcyan!22`, bảng màu neon `{bpcyan, bporange, bpgreen, bppink, bpviolet}`, chữ trắng/cyan sáng.
  5. `academic_serif`: Nền trắng tinh, viền mảnh `black!35`, bảng màu `{acadnavy (#1B365D), acadburgundy (#881337), acadochre (#B45309), acadforest (#14532D), acadslate (#475569)}`, cột viền `black!75, line width=0.5pt`, font nhãn `\rmfamily\scriptsize`.
- **API Công khai:**
  - `\FastPlotSetTheme{#1}`: Kiểm tra tồn tại `stat_themes/#1` (nếu không có, phát warning `unknown-theme` và rơi về `modern_flat`), đặt `\g__fastplots_current_theme_tl`.
  - `\FastPlotDefineTheme{#1}{#2}`: Parse `l3keys` (`canvas`, `palette`, `patterns`, `bar style`, `line style`, `grid`, `axis`, `shadow`, `font`) và sinh động style `/tikz/stat_themes/#1/.style={...}`.

### 2.4. `api/fastplots-charts.code.tex`
- **Luồng thực thi chuẩn 5 bước cho mọi lệnh `\StatPlot<Type>[#1]{#2}`:**
  `[1. \__faststats_assert_exists:nTF & kiểm tra type_tl]` $\to$ `[2. Reset mặc định & \keys_set:nn]` $\to$ `[3. Tính Auto-Bounds + ypad + Nice Ticks]` $\to$ `[4. Mở tikzpicture[stat theme=...] & \__fastplots_draw_axes:]` $\to$ `[5. Vẽ hình học dữ liệu (cm) & đóng tikzpicture]`.
- **Giải pháp hình học đặc thù cho 5 biểu đồ:**
  1. **`\StatPlotHistogram`:**
     - Hỗ trợ `grouped` (lấy `lower_fp_seq[i]`, `upper_fp_seq[i]`) và `freq` (tính `min_dx` giữa các `values_fp_seq` liên tiếp, vẽ cột `[x_i - 0.3*min_dx, x_i + 0.3*min_dx]`).
     - Tính $y_i$ theo `y=freq|relfreq|density` bằng `\faststats_get_..._at:nnn {#1} {i} {-1}`.
     - Nếu `polygon=true`, nối các điểm `(X_cm(mid_i), Y_cm(y_i))` bằng `stat line` và neo về hai đầu biên.
  2. **`\StatPlotOgive`:**
     - Neo `(X_cm(a_1), Y_cm(0))` nối qua `(X_cm(b_i), Y_cm(cum_i))`.
     - Nếu `show quartiles=true`, gọi `\faststats_get_quartile:nnnN {#1} {1/2/3} {-1}` lấy $Q_1, Q_2, Q_3$, vẽ đường gióng nét đứt từ `(0, Y_cm(r*N/4))` tới `(X_cm(Q_r), Y_cm(r*N/4))` rồi xuống `(X_cm(Q_r), 0)` kèm nhãn `$Q_r$`.
  3. **`\StatPlotPie`:**
     - Duyệt `1..k` tính góc `a_i`, `b_i`, `span_i`, `pct_i`.
     - **Chống đè nhãn góc hẹp (`label mode=auto`):** Nếu `span_i >= 15°`, đặt nhãn bên trong tại bán kính `0.62*R`. Nếu `span_i < 15°`, kiểm tra góc giữa `mid_angle` thuộc nửa phải (`cos >= 0`) hay nửa trái (`cos < 0`), đẩy nhãn ra bán kính `1.28*R` (với khoảng cách dọc tối thiểu giữa hai nhãn kề nhau) và vẽ leader line gãy khúc 2 đoạn từ `0.95*R` $\to$ `1.15*R` $\to$ điểm neo nhãn!
     - Nếu `donut > 0`, vẽ `\fill[fill=\g__fastplots_canvas_bg_tl] (0,0) circle (\donut * R)` để lỗ tròn luôn trùng khít màu nền theme (kể cả nền tối `#0F172A` của `blueprint_dark`).
  4. **`\StatPlotScatter`:**
     - Quét `values_fp_seq` và `y_values_fp_seq` tìm biên; nếu `regression=true` và $\text{Var}(X) > 0$, tính giao điểm đoạn thẳng $\hat{y} = ax + b$ với hình chữ nhật `[nice_xmin, nice_xmax] x [nice_ymin, nice_ymax]` (thuật toán Liang–Barsky / kẹp cận $x, y$) để **đường hồi quy không bao giờ đâm xuyên ra ngoài khung vẽ**!
  5. **`\StatPlotStepCDF`:**
     - Sắp xếp / duyệt `values_fp_seq` ($x_1 < \dots < x_k$) và `cum_weights_fp_seq` / `n_total`.
     - Vẽ tia ngang đầu tiên `(X_cm(nice_xmin), Y_cm(0)) -- (X_cm(x_1), Y_cm(0))` và tia cuối `(X_cm(x_k), Y_cm(1)) -- (X_cm(nice_xmax), Y_cm(1))`.
     - Vẽ theo đúng thứ tự lớp: (1) đường đứt đứng nếu `show jumps=true` $\to$ (2) các đoạn ngang `stat line` $\to$ (3) **chấm tròn rỗng** (`fill=\g__fastplots_canvas_bg_tl, draw=...`) tại $(x_i, F_{i-1})$ $\to$ (4) **chấm tròn đặc** (`stat point`) tại $(x_i, F_i)$ để không bị đường trục/nét ngang cắt ngang tâm chấm rỗng.
- **4 Lệnh Cầu nối Cấp thấp (`Escape Hatch`):**
  - `\StatPlotCoords[tikz_opts]{ir_expr}`: `\tl_set:Nx \l_tmpa_tl {#2}` + `\exp_args:Nnx \draw [#1] plot coordinates { \l_tmpa_tl };`.
  - `\StatMapHistRects`, `\StatMapPieSlices`, `\StatMapStepCDF`: Xây dựng theo đúng mô hình `\StatMapRows` (tích lũy vào `\l__fastplots_map_out_tl` rồi `\tl_use:N`, hoàn toàn miễn nhiễm lỗi `pgffor`).

---

## PHẦN 3: MA TRẬN TÍCH HỢP LỖI & BIÊN (EDGE CASES & DEFENSIVE PROGRAMMING)

| Tình huống biên / Nguy cơ TeX | Cơ chế phòng vệ bắt buộc trong `fastPlots` |
|---|---|
| Dữ liệu 1 phần tử ($k=1$) hoặc hằng số ($\min = \max$) | Tự động nới biên $[d - 0.5, d + 0.5]$ trong `\__fastplots_compute_nice_axis:nnnNNN` để mẫu số $x_{\max} - x_{\min}$ không bao giờ bằng `0`. |
| Dữ liệu âm toàn phần hoặc băng qua `0` | Với `axis style=arrow`, tự động đặt trục `Ox`/`Oy` đi qua tọa độ thực `(X_cm(0), Y_cm(0))` nếu `0` nằm trong miền, hoặc kẹp về biên khung `0` nếu không chứa `0`. |
| Giá trị cực nhỏ ($10^{-4}$) hoặc cực lớn ($10^7$) | Mọi phép chia/nhân quy đổi sang `cm` thực hiện trong `l3fp` trước khi đưa vào `TikZ`, triệt tiêu hoàn toàn lỗi `Dimension too large` của thanh ghi `dim`. |
| Nhãn tiếng Việt có dấu hoặc ký tự `%`, `_`, `&` | Không dùng `\edef` lên nhãn người dùng; đọc trực tiếp từ `labels_seq` hoặc đặt trong `\exp_not:n` / `\tl_set:Nx` bảo vệ token. |
| Xung đột `catcode` của `:` và `_` giữa `expl3` và `TikZ` | Mọi `\tikzset` tĩnh và thư viện `TikZ` nạp ở chế độ LaTeX2e (`\ExplSyntaxOff`); macro nội bộ gọi `\draw` tránh dùng `:` trực tiếp trừ bên trong `\str_if_eq` hoặc dùng hàm helper đã đóng gói ngoài `ExplSyntaxOn`. |
| Rò rỉ biến khi lồng trong `tcolorbox` / `minipage` | Toàn bộ biến `l__fastplots_*` dùng biến cục bộ (hoặc reset tường minh ở đầu bước 2); theme cục bộ chỉ áp dụng qua option `[stat theme=...]` của `tikzpicture`. |

---

## PHẦN 4: KẾ HOẠCH TRIỂN KHAI THEO GIAI ĐOẠN (PHASED EXECUTION ROADMAP)

1. **Phase 1 — Foundation & Auto-Scaling Core (`api/fastplots.sty` + `api/fastplots-autoscale.code.tex`):**
   - Triển khai nạp gói, Heckbert Nice Ticks (`l3fp`), hàm quy đổi `cm`, và bộ vẽ trục `box`/`arrow`/`none`.
   - *Kiểm thử độc lập:* Chạy thử nghiệm dải số $10^{-4}$, âm, và $10^7$ kiểm tra không tràn `dim` và nhãn tick sạch.
2. **Phase 2 — Theme Engine (`api/fastplots-themes.code.tex`):**
   - Triển khai bảng màu/pattern tuần hoàn, 5 theme dựng sẵn, `\FastPlotSetTheme` và `\FastPlotDefineTheme`.
   - *Kiểm thử độc lập:* Chuyển đổi qua lại 5 theme liên tiếp kiểm tra không rò rỉ style.
3. **Phase 3 — Chart Renderers & Escape Hatches (`api/fastplots-charts.code.tex`):**
   - Triển khai tuần tự: `\StatPlotHistogram` $\to$ `\StatPlotOgive` $\to$ `\StatPlotStepCDF` $\to$ `\StatPlotScatter` $\to$ `\StatPlotPie` $\to$ 4 lệnh cầu nối (`\StatPlotCoords`, `\StatMapHistRects`, `\StatMapPieSlices`, `\StatMapStepCDF`).
4. **Phase 4 — Integration & Stress Test Suite (`api/test_fastplots_showcase.tex`):**
   - Biên dịch kiểm thử toàn diện dưới cả `pdflatex` và `lualatex` (2 pass), kiểm tra log đạt 0 lỗi và 0 `Overfull \hbox`.

---

## PHẦN 5: BỘ TIÊU CHÍ NGHIỆM THU & KỊCH BẢN KIỂM THỬ (TEST PLAN MATRIX)

| Mã Test | Loại dữ liệu đầu vào | Lệnh kiểm thử | Kết quả hình học & Log kỳ vọng |
|---|---|---|---|
| **TC-01** | `grouped` độ rộng không đều (`bounds={0,10,30,40}`) | `\StatPlotHistogram[theme=sgk_bw, y=density, polygon=true]{...}` | Cột chiều cao theo mật độ, họa tiết gạch chéo đen trắng phân biệt rõ, đa giác tần số nối đúng đỉnh, 0 lỗi. |
| **TC-02** | `grouped` dữ liệu siêu nhỏ (`bounds={0.002, 0.004, 0.006, 0.008}`) | `\StatPlotHistogram[theme=modern_flat]{...}` | Nice ticks hiển thị sạch (`0.002`, `0.004`, ...), không lỗi `Dimension too large` hay nhiễu thập phân. |
| **TC-03** | `bivariate` dữ liệu siêu lớn ($10^6$–$5\times 10^6$) | `\StatPlotScatter[theme=blueprint_dark, regression=true]{...}` | Trục hiển thị dạng $a\cdot 10^6$, đường hồi quy cắt gọn trong khung nền tối `#0F172A`, không tràn trang. |
| **TC-04** | `bivariate` có giá trị âm & băng qua 0 | `\StatPlotScatter[theme=academic_serif, axis style=arrow]{...}` | Trục $Ox, Oy$ giao nhau tại $(0,0)$ thực, có mũi tên chuẩn SGK, không trùng nhãn `0`. |
| **TC-05** | `grouped` | `\StatPlotOgive[theme=modern_flat, show quartiles=true]{...}` | Đường Ogive bắt đầu từ $(a_1, 0)$, 3 đường gióng $Q_1, Q_2, Q_3$ khớp chính xác giá trị `\StatQuartile`. |
| **TC-06** | `categorical` có 1 mục chiếm $< 5\%$ (`2/100`) | `\StatPlotPie[theme=cornell_pastel, donut=0.45, label mode=auto]{...}` | Lỗ donut trùng màu nền `#FFFDF7`, nhãn lát hẹp tự đẩy ra ngoài kèm leader line không đè chữ. |
| **TC-07** | `rv` rời rạc 3–4 giá trị | `\StatPlotStepCDF[theme=academic_serif, axis style=arrow]{...}` | Hai tia vô cực kéo sát biên khung, chấm đặc ở đầu trái và chấm rỗng che nét ngang ở đầu phải. |
| **TC-08** | `id` không tồn tại hoặc sai kiểu (`categorical` vào Histogram) | `\StatPlotHistogram{khong_ton_tai}` | Phát thông báo lỗi chuẩn `fastplots` (`dataset-not-found` / `incompatible-type`), không sập vòng lặp vô hạn. |
| **TC-09** | Biên dịch đa engine | Chạy `pdflatex` và `lualatex` (2 pass) trên `test_fastplots_showcase.tex` | Cả 2 engine xuất PDF sạch, **0 errors**, **0 `Overfull \hbox`**, tiếng Việt UTF-8 hiển thị chuẩn. |
