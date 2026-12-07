# ĐẶC TẢ THIẾT KẾ API & KIẾN TRÚC HỆ THỐNG `fastPlots` (v0.1.0-alpha)
## Lớp Frontend Đồ họa "Một chạm" (Zero-Boilerplate) cho `fastStats.sty`

- **Phiên bản đặc tả:** `v0.1.0-alpha` (RFC / Architecture Blueprint)
- **Ngày lập:** `2026-11-18`
- **Gói Backend liên kết:** `fastStats.sty` (v1.0 Production)
- **Tài liệu tham chiếu:**
  - `reviews/rev-002_2026-11-18_co-che-truyen-du-lieu-ir-va-kien-truc-theme-tikz.md`
  - `reviews/rev-003_2026-11-18_phan-tich-edef-expanded-va-giai-phap-loai-bo-boilerplate.md`
  - `module2/faststats-m2-irexport.code.tex`

---

## 1. TỔNG QUAN KIẾN TRÚC & PHÂN RÃ MÔ-ĐUN (`api/`)

### 1.1. Sơ đồ Kiến trúc 4 Tầng
`fastPlots` đóng vai trò là lớp trình diễn (Presentation Layer) hoàn toàn tách biệt khỏi động cơ tính toán thống kê `fastStats.sty`, giúp người dùng chuyển từ dữ liệu thô sang biểu đồ chuẩn xuất bản chỉ với 1 dòng lệnh mà không cần `\edef`, `\expanded{\noexpand...}`, hay tự tính `xscale`/`yscale`.

```mermaid
flowchart TB
    subgraph L1["Tầng 1: Backend Dữ liệu & IR (fastStats.sty)"]
        FS["seq / prop / metrics_prop\n& module2/faststats-m2-irexport.code.tex"]
    end
    subgraph L2["Tầng 2: Auto-Scaling Engine (fastplots-autoscale.code.tex)"]
        AS["Auto-Bounds (xmin..ymax + ypad)\nHeckbert Nice Ticks (l3fp)\nPhysical cm Normalization"]
    end
    subgraph L3["Tầng 3: Theme Engine (fastplots-themes.code.tex)"]
        TH["Semantic TikZ Style Slots\nCyclic Palettes & Patterns\n5 Built-in Themes + Custom API"]
    end
    subgraph L4["Tầng 4: Public User API (fastplots-charts.code.tex & fastplots.sty)"]
        CH["\StatPlotHistogram | \StatPlotOgive | \StatPlotPie\n\StatPlotScatter | \StatPlotStepCDF\nEscape Hatch: \StatPlotCoords, \StatMapHistRects..."]
    end
    L1 -->|"Internal expl3 Contract\n(seq / prop / :nnnN)"| L2
    L2 -->|"Normalized cm coords\n& Nice tick seqs"| L4
    L3 -->|"stat theme=<name>\nSemantic slots"| L4
```

### 1.2. Cây thư mục dự kiến & Trách nhiệm đơn nhất (Single Responsibility)

```text
api/
├── fastplots.sty                    # Entry-point: nạp fastStats, TikZ libs & các submodule
├── fastplots-autoscale.code.tex     # Auto-Bounds, thuật toán Nice Ticks (l3fp), ánh xạ cm & vẽ trục
├── fastplots-themes.code.tex        # Registry Semantic Slots, Cyclic Palettes/Patterns, 5 Themes & API
└── fastplots-charts.code.tex        # Khai báo l3keys & hiện thực 5 High-Level Plotters + 4 Escape Hatches
```

| File dự kiến | Trách nhiệm đơn nhất (Single Responsibility) | Tiền tố `expl3` quy ước |
|---|---|---|
| `api/fastplots.sty` | Khởi tạo gói, nạp `fastStats` và các thư viện `TikZ` (`arrows.meta`, `calc`, `patterns`, `patterns.meta`, `shadows`, `decorations.pathmorphing`, `backgrounds`), nạp 3 submodule. | `\__fastplots_load_module:n` |
| `api/fastplots-autoscale.code.tex` | Dò biên tự động, chạy thuật toán Heckbert bằng `l3fp`, ánh xạ tọa độ dữ liệu sang đơn vị `cm` vật lý không méo nét vẽ, sinh lưới và trục (`box`/`arrow`/`none`). | `\l__fastplots_*_fp`, `\__fastplots_compute_nice_axis:nnnNNN`, `\__fastplots_x_cm:n` |
| `api/fastplots-themes.code.tex` | Quản lý bảng màu/họa tiết tuần hoàn (`\seq`), định nghĩa các Semantic TikZ Styles, cài đặt 5 theme dựng sẵn, cung cấp `\FastPlotSetTheme` và `\FastPlotDefineTheme`. | `\g__fastplots_palette_*_seq`, `\fastplots_set_theme:n`, `\fastplots_define_theme:nn` |
| `api/fastplots-charts.code.tex` | Phân tích tùy chọn `l3keys` cho từng biểu đồ, gọi Auto-Scale + Theme, xuất lệnh `TikZ` hoàn chỉnh cho 5 biểu đồ cấp cao và 4 lệnh cầu nối cấp thấp. | `\fastplots_plot_histogram:nn`, `\fastplots_plot_pie:nn`, ... |

### 1.3. Hợp đồng Giao tiếp Nội bộ (Internal Data Contract với `fastStats`)
Thay vì gọi Document Commands (`\StatExport...`) và phải bọc `\edef` / `\expanded`, `fastPlots` giao tiếp trực tiếp với bộ nhớ và hàm `expl3` của `fastStats.sty`:

| Thành phần `fastStats` (Nguồn) | Kiểu / Chữ ký `expl3` | Mục đích sử dụng trong `fastPlots` |
|---|---|---|
| `g__faststats_<id>_type_tl` | Token list toàn cục | Kiểm tra hợp lệ kiểu dữ liệu (`grouped`, `freq`, `raw`, `rv`, `categorical`, `bivariate`). |
| `g__faststats_<id>_meta_prop` | Property list (`n_total`) | Đọc tổng tần số $N$ cho biểu đồ quạt tròn và chuẩn hóa `relfreq`. |
| `g__faststats_<id>_metrics_prop` | Property list (`min`, `max`, `max_freq`, `n`, `reg_slope`, `reg_intercept`, `pearson_r`) | Đọc nhanh các tham số biên và hồi quy mà không cần tính lại. |
| `g__faststats_<id>_lower_fp_seq` / `upper_fp_seq` | Sequence số thực | Lấy cận trái/phải $[a_i, b_i)$ cho Histogram và Ogive. |
| `g__faststats_<id>_values_fp_seq` / `y_values_fp_seq` | Sequence số thực | Lấy hoành độ $x_i$ (và tung độ $y_i$ với `bivariate`, các mốc $x_i$ với `StepCDF`). |
| `g__faststats_<id>_weights_fp_seq` / `cum_weights_fp_seq` | Sequence số thực | Lấy tần số $n_i$ và tần số tích lũy $C_i$ (hoặc $F_i$ của `StepCDF`). |
| `g__faststats_<id>_labels_seq` | Sequence nhãn văn bản | Lấy nhãn gốc (không bị escape làm hỏng font chữ) cho `Pie` và chú thích. |
| `\faststats_get_group_count:n` | Expandable (`:n`) | Lấy số lượng nhóm/điểm $k$. |
| `\faststats_get_density_at:nnn` / `\faststats_get_rel_freq_at:nnn` | Expandable (`:nnn`, truyền `round=-1`) | Đọc mật độ tần số và tần suất chính xác 16 chữ số. |
| `\faststats_get_quartile:nnnN` | Protected (`:nnnN`) | Lấy $Q_1, Q_2, Q_3$ phục vụ tùy chọn `show quartiles=true` trên Ogive. |
| `\faststats_export_*_N` (`hist_rects`, `ogive_coords`, `pie_angles`, `scatter_coords`, `regression_segment`, `step_cdf`) | Protected setter (`:nnnN`, `:nnN`, `:nnnnN`) | Lưu an toàn chuỗi IR vào `\l__fastplots_ir_tl` dùng `\tl_set:Nx` bên trong, **loại bỏ hoàn toàn `\edef` ở phía người dùng**. |

---

## 2. ĐẶC TẢ AUTO-SCALING ENGINE

### 2.1. Cơ chế Dò biên Tự động (Auto-Bounds) & Đệm đỉnh (`ypad`)
Khi người dùng không truyền `xmin`, `xmax`, `ymin`, `ymax` thủ công, `fastplots-autoscale` tự động tính biên thô `(raw_xmin, raw_xmax, raw_ymin, raw_ymax)` theo loại biểu đồ:

| Loại biểu đồ | `raw_xmin` | `raw_xmax` | `raw_ymin` | `raw_ymax` (trước khi đệm `ypad`) |
|---|---|---|---|---|
| **Histogram** | `lower[1]` (với `grouped`) hoặc `min(x) - 0.5\delta` (`freq`) | `upper[k]` (với `grouped`) hoặc `max(x) + 0.5\delta` (`freq`) | `0` | $\max_{1 \le i \le k} y_i$ theo chế độ `y` (`freq` \| `relfreq` \| `density`) |
| **Ogive** | `lower[1]` | `upper[k]` | `0` | $N$ (nếu `y=freq`) hoặc `1` (nếu `y=relfreq`) |
| **Scatter** | $\min_{1 \le i \le k} x_i$ (quét `values_fp_seq`) | $\max_{1 \le i \le k} x_i$ | $\min_{1 \le i \le k} y_i$ (quét `y_values_fp_seq`) | $\max_{1 \le i \le k} y_i$ |
| **StepCDF** | $\min(x) - 0.15 \cdot (\max(x) - \min(x))$ | $\max(x) + 0.15 \cdot (\max(x) - \min(x))$ | `0` | `1` (mặc định, áp dụng `ypad` tùy chọn) |

- **Áp dụng đệm đỉnh (`ypad`):** Với mặc định `ypad = 0.12`, biên trên được nới rộng:
  $$\text{raw\_ymax}' = \text{raw\_ymax} + \text{ypad} \cdot (\text{raw\_ymax} - \text{raw\_ymin})$$
  để nhãn số trên đỉnh cột cao nhất hoặc điểm cao nhất không chạm vào mép trên của khung biểu đồ.

### 2.2. Thuật toán Sinh Vạch chia "Số đẹp" (Heckbert's Nice Tick Generator)
Toàn bộ thực hiện bằng `l3fp` ($\approx 16$ chữ số có nghĩa), xử lý chính xác từ biên độ $10^{-4}$ đến $10^7$:
1. Cho biên thô $[d_{\min}, d_{\max}]$ và số vạch mục tiêu $M$ (`xticks`/`yticks`, mặc định `5`). Nếu $d_{\max} - d_{\min} < 10^{-12}$, nới rộng thành $[d_{\min} - 0.5, d_{\max} + 0.5]$.
2. Tính bước nhảy thô: $s_{\text{raw}} = \dfrac{d_{\max} - d_{\min}}{\max(M - 1, 1)}$.
3. Tách lũy thừa cơ số 10: $k = \lfloor \log_{10}(s_{\text{raw}}) \rfloor$, $m = 10^k$, phần chuẩn hóa $f = s_{\text{raw}} / m \in [1, 10)$.
4. Chọn hệ số đẹp:
   $$f_{\text{nice}} = \begin{cases} 1 & \text{nếu } f < 1.2 \\ 2 & \text{nếu } 1.2 \le f < 2.2 \\ 2.5 & \text{nếu } 2.2 \le f < 3.5 \\ 5 & \text{nếu } 3.5 \le f < 6.5 \\ 10 & \text{nếu } f \ge 6.5 \end{cases} \qquad \Longrightarrow \quad \Delta = f_{\text{nice}} \cdot 10^k.$$
5. Làm tròn hai đầu mút khớp bội số của $\Delta$:
   $$\text{nice\_min} = \lfloor d_{\min}/\Delta + 10^{-9} \rfloor \cdot \Delta, \qquad \text{nice\_max} = \lceil d_{\max}/\Delta - 10^{-9} \rceil \cdot \Delta.$$
6. **Định dạng nhãn số học:**
   - Giá trị $|v| < 10^{-11}|\Delta|$ được chuẩn hóa thành `$0$` (loại bỏ hoàn toàn `-0`).
   - Số thập phân nhỏ (ví dụ `0.002`) được làm tròn theo `round(v, max(0, 3 - k))` để triệt tiêu nhiễu `0.0020000000000000005`.
   - Số có $|v| \ge 10^5$ được tự động định dạng theo dạng khoa học `$a \cdot 10^p$` hoặc `$10^p$` để không chồng chéo nhãn trên trục.

### 2.3. Ánh xạ Kích thước Vật lý (`width`, `height`) Không méo hình
Thay vì truyền `xscale=...` vào `TikZ` (dễ gây lỗi `Dimension too large` với $10^6$ hoặc mất độ chính xác với $10^{-3}$), `fastPlots` giữ cố định hệ trục `TikZ` ở đơn vị `1cm` (`x=1cm, y=1cm`) và ánh xạ mọi điểm $(x, y)$ qua hai hàm `l3fp`:
$$X_{\text{cm}}(x) = \frac{x - \text{nice\_min}_x}{\text{nice\_max}_x - \text{nice\_min}_x} \cdot W_{\text{cm}}, \qquad Y_{\text{cm}}(y) = \frac{y - \text{nice\_min}_y}{\text{nice\_max}_y - \text{nice\_min}_y} \cdot H_{\text{cm}}.$$
Nhờ đó:
- Mọi hình vẽ đều nằm gọn trong đúng kích thước vật lý `width x height` đã khai báo.
- Độ dày nét (`line width`), bán kính bo góc (`rounded corners`), cỡ chữ (`font`) và kích thước điểm (`mark size`) **không bao giờ bị kéo dãn hoặc bóp méo** khi tỉ lệ $X$ và $Y$ chênh lệch hàng triệu lần.

### 2.4. Bảng Đặc tả `l3keys` Chung của Hệ trục & Tỷ lệ

| Tên Key | Kiểu dữ liệu | Mặc định | Mô tả hành vi |
|---|---|---|---|
| `theme` | Tên theme | `modern_flat` | Chọn theme cục bộ chỉ cho biểu đồ hiện tại. |
| `width` | Dimension / Số (`cm`) | `10cm` | Chiều rộng vật lý vùng vẽ dữ liệu (không tính lề nhãn). |
| `height` | Dimension / Số (`cm`) | `5.5cm` | Chiều cao vật lý vùng vẽ dữ liệu. |
| `xmin`, `xmax` | Số thực (`fp`) | *(Tự động)* | Ghi đè biên trái/phải trục hoành. |
| `ymin`, `ymax` | Số thực (`fp`) | *(Tự động)* | Ghi đè biên dưới/trên trục tung. |
| `xticks`, `yticks` | Số nguyên $\ge 2$ | `5` | Số lượng vạch chia mục tiêu trên trục $Ox$ và $Oy$. |
| `ypad` | Số thực $\ge 0$ | `0.12` | Tỷ lệ khoảng đệm phía trên đỉnh dữ liệu cao nhất (12%). |
| `axis style` | `box` \| `arrow` \| `none` | `box` | `box`: khung kín 4 cạnh; `arrow`: trục mũi tên $Ox, Oy$ chuẩn SGK VN; `none`: ẩn trục. |
| `grid` | Boolean (`true`\|`false`) | `true` | Bật/tắt lưới tọa độ tại các vạch `xticks`, `yticks`. |
| `xlabel`, `ylabel` | Chuỗi văn bản/Toán | *(Rỗng)* | Nhãn chú thích trục hoành và trục tung. |
| `title` | Chuỗi văn bản | *(Rỗng)* | Tiêu đề đặt phía trên khung biểu đồ. |

---

## 3. ĐẶC TẢ THEME ENGINE

### 3.1. Hệ thống Semantic TikZ Styles
Mọi thành phần vẽ trong `fastplots-charts` chỉ tham chiếu tới các **Semantic Style Slots** sau (tuyệt đối không hardcode màu hay nét vẽ):

| Semantic Style Slot | Tham số | Thành phần áp dụng |
|---|---|---|
| `stat plot canvas` | — | Nền và viền ngoài toàn khung `tikzpicture` (qua `background rectangle`). |
| `stat grid` | — | Các đường lưới ngang/dọc. |
| `stat axis` / `stat axis box` | — | Trục mũi tên (`arrow`) hoặc khung hộp 4 cạnh (`box`). |
| `stat tick mark` | — | Đoạn vạch chia nhỏ trên trục. |
| `stat tick label` | — | Chữ số trên các vạch chia trục. |
| `stat axis label` | — | Nhãn tên trục `xlabel`, `ylabel`. |
| `stat title` | — | Tiêu đề chính của biểu đồ. |
| `stat bar=<idx>` | `#1`: Chỉ số $1..k$ | Cột thứ `#1` (tự động ánh xạ màu/pattern theo $\text{mod}(i-1, N)+1$). |
| `stat slice=<idx>` | `#1`: Chỉ số $1..k$ | Cung quạt tròn thứ `#1` trong Pie/Donut Chart. |
| `stat line` | — | Đường gấp khúc (Ogive, Polygon, Regression, StepCDF). |
| `stat area` | — | Vùng tô mờ dưới đường cong (nếu bật). |
| `stat point` | — | Điểm đánh dấu (Scatter, đỉnh Ogive, đầu mút StepCDF). |
| `stat value label` | — | Nhãn giá trị đặt trên đỉnh cột hoặc trong/ngoài miếng quạt. |
| `stat legend` | — | Hộp chú giải (Legend) cho biểu đồ nhiều thành phần. |

### 3.2. Danh mục 5 Theme Dựng sẵn (Built-in Themes)

| Tên Theme | Canvas (`stat plot canvas`) | Bảng màu / Họa tiết tuần hoàn (`palette` / `patterns`) | Lưới & Trục | Đặc trưng thẩm mỹ |
|---|---|---|---|---|
| `sgk_bw` | Trắng (`#FFFFFF`), viền mờ | Nền trắng + họa tiết tuần hoàn: `north east lines`, `dots`, `crosshatch`, `north west lines`, `horizontal lines` | Lưới `dotted, black!35`; trục đen `0.85pt` | Chuẩn in ấn photocopy đen trắng Đề thi & SGK VN. |
| `modern_flat` *(Mặc định)* | Xám nhạt (`#F8FAFC`), bo góc `4pt` | `#4F46E5` (Indigo), `#0D9488` (Teal), `#D97706` (Amber), `#E11D48` (Rose), `#059669` (Emerald) | Lưới `dashed, gray!30`; trục `#334155` | Cột phẳng bo góc `2pt`, không viền, hiện đại. |
| `cornell_pastel` | Kem ấm (`#FFFDF7`), đổ bóng nhẹ | `#93C5FD`, `#FCA5A5`, `#86EFAC`, `#FDE68A`, `#C4B5FD` | Lưới mảnh `black!10`; trục nâu trầm | Dịu mắt, có `drop shadow` nhẹ cho sổ tay Cornell. |
| `blueprint_dark` | Xanh tối (`#0F172A`), viền `#38BDF8` | `#38BDF8` (Cyan), `#FB923C` (Orange), `#4ADE80` (Green), `#F472B6` (Pink), `#A78BFA` (Violet) | Lưới `cyan!22`; trục cyan sáng; chữ trắng | Tương phản cao cho slide trình chiếu nền tối. |
| `academic_serif` | Trắng tinh, viền mảnh | `#1B365D` (Navy), `#881337` (Burgundy), `#B45309` (Ochre), `#14532D` (Forest), `#475569` (Slate) | Lưới `gray!25`; trục đen chuẩn tạp chí | Font serif trang trọng chuẩn bài báo khoa học. |

### 3.3. API Quản lý & Mở rộng Theme
- **Thiết lập toàn cục:** `\FastPlotSetTheme{<theme_name>}` — đổi theme mặc định cho toàn bộ biểu đồ xuất hiện sau lệnh này.
- **Ghi đè cục bộ:** Truyền `theme=<theme_name>` trong tùy chọn `[...]` của bất kỳ lệnh `\StatPlot...` nào.
- **Định nghĩa theme mới:**
  ```latex
  \FastPlotDefineTheme{my_journal}{
    canvas     = {fill=white, draw=black!20},
    palette    = {#1B365D, #B91C1C, #047857},
    bar style  = {draw=black!80, line width=0.5pt},
    grid       = {dotted, gray!40},
    axis       = {->, >=latex, black},
    shadow     = false
  }
  ```

---

## 4. ĐẶC TẢ CHI TIẾT PUBLIC USER API (HIGH-LEVEL PLOTTING COMMANDS)

### 4.1. `\StatPlotHistogram`
- **Cú pháp:** `\StatPlotHistogram[<options>]{<id>}`
- **Bảng tham số & Keys riêng** *(kế thừa toàn bộ keys ở Mục 2.4)*:

| Key riêng | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `y` | `freq` \| `relfreq` \| `density` | `freq` | Đại lượng biểu diễn trên trục tung (dùng `density` khi độ rộng lớp không đều). |
| `show values` | Boolean | `true` | Hiển thị giá trị số trên đỉnh mỗi cột. |
| `polygon` | Boolean | `false` | Vẽ chồng thêm đường đa giác tần số nối trung điểm đỉnh các cột. |

- **Hành vi đặc thù & Xử lý biên:** Chấp nhận `type = grouped` hoặc `type = freq` (với `freq`, tự động dựng cột đối xứng quanh $x_i$ với độ rộng $0.6\Delta x_{\min}$).
- **Ví dụ sử dụng:**
  ```latex
  \StatCreateGroupedBounds{id=tg, bounds={0, 10, 30, 40}, weights={10, 40, 15}}
  \StatPlotHistogram[theme=sgk_bw, y=density, polygon=true, xlabel={Thời gian (phút)}, ylabel={Mật độ}]{tg}
  ```

### 4.2. `\StatPlotOgive`
- **Cú pháp:** `\StatPlotOgive[<options>]{<id>}`
- **Bảng tham số & Keys riêng:**

| Key riêng | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `y` | `freq` \| `relfreq` | `freq` | Tần số tích lũy $C_i$ hoặc tần suất tích lũy $F_i \in [0, 1]$. |
| `show quartiles` | Boolean | `false` | Vẽ 3 đường gióng nét đứt vuông góc từ trục tung xuống $Q_1, Q_2, Q_3$ kèm nhãn. |
| `show points` | Boolean | `true` | Đánh dấu chấm tròn tại các mốc `(b_i, F_i)`. |

- **Hành vi đặc thù & Xử lý biên:** Chỉ chấp nhận `type = grouped` (bắt đầu từ điểm neo `(a_1, 0)`). Tự động tắt `ypad` dư thừa phía trên nếu `y=relfreq` (giữ `ymax=1` hoặc `1.05`).
- **Ví dụ sử dụng:**
  ```latex
  \StatPlotOgive[theme=modern_flat, show quartiles=true, title={Đường tần số tích lũy}]{tg}
  ```

### 4.3. `\StatPlotPie`
- **Cú pháp:** `\StatPlotPie[<options>]{<id>}`
- **Bảng tham số & Keys riêng:**

| Key riêng | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `radius` | Dimension / Số (`cm`) | `2.2cm` | Bán kính hình tròn ngoài. |
| `donut` | Số thực $\in [0, 0.85)$ | `0` | Tỷ lệ bán kính lỗ tròn ở giữa (`0` = Pie đặc; `0.45` = Donut Chart). |
| `start angle` | Số thực (độ) | `90` | Góc bắt đầu lát cắt đầu tiên (`90` = hướng 12 giờ). |
| `label mode` | `auto` \| `inside` \| `outside` | `auto` | `auto`: tự đẩy nhãn ra ngoài kèm đường dẫn leader line khi góc quạt $< 15^\circ$. |
| `legend` | `right` \| `bottom` \| `none` | `right` | Vị trí đặt hộp chú giải danh sách phân loại. |

- **Hành vi đặc thù & Xử lý biên:** Chấp nhận `categorical`, `freq`, `rv`. Tự động kiểm tra tổng trọng số $> 0$; khi `donut > 0`, vẽ vòng tròn trong trùng màu nền `stat plot canvas` của theme hiện tại.
- **Ví dụ sử dụng:**
  ```latex
  \StatCreateCategorical{id=xl, data={Giỏi/12, Khá/20, Đạt/6, Chưa đạt/2}}
  \StatPlotPie[theme=cornell_pastel, donut=0.45, label mode=auto, legend=right]{xl}
  ```

### 4.4. `\StatPlotScatter`
- **Cú pháp:** `\StatPlotScatter[<options>]{<id>}`
- **Bảng tham số & Keys riêng:**

| Key riêng | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `regression` | Boolean | `true` | Vẽ đường thẳng hồi quy tuyến tính $\hat{y} = ax + b$ qua miền $[x_{\min}, x_{\max}]$. |
| `show eq` | Boolean | `true` | Hiển thị phương trình $\hat{y} = ax + b$ và $r$ ở góc khung vẽ. |
| `round` | Số nguyên | `3` | Số chữ số làm tròn của $a, b, r$ trên nhãn phương trình. |

- **Hành vi đặc thù & Xử lý biên:** Chỉ chấp nhận `type = bivariate`. Nếu $\text{Var}(X) = 0$ (mô hình hồi quy suy biến), tự động bỏ qua đường hồi quy và phát cảnh báo nhẹ, vẫn vẽ bình thường đám mây điểm.
- **Ví dụ sử dụng:**
  ```latex
  \StatCreateBivariate{id=dt, data={1/2.2, 2/3.9, 3/6.1, 4/8.0}}
  \StatPlotScatter[theme=blueprint_dark, axis style=arrow, regression=true, show eq=true]{dt}
  ```

### 4.5. `\StatPlotStepCDF`
- **Cú pháp:** `\StatPlotStepCDF[<options>]{<id>}`
- **Bảng tham số & Keys riêng:**

| Key riêng | Kiểu | Mặc định | Mô tả |
|---|---|---|---|
| `show jumps` | Boolean | `true` | Vẽ đường đứt nét đứng nối các bước nhảy giữa các bậc. |
| `show values` | Boolean | `false` | Ghi giá trị $F(x_i)$ bên cạnh mỗi bậc thang. |

- **Hành vi đặc thù & Xử lý biên:** Chấp nhận `rv`, `freq`, `raw`. Tự động thay thế đầu mút $-\infty$ thành `nice_xmin` và $+\infty$ thành `nice_xmax`. Áp dụng đúng quy ước toán học: **chấm tròn đặc** tại đầu mút trái $(x_i, F_i)$ (vì $F(x)$ liên tục phải) và **chấm tròn rỗng** (nền trắng/nền canvas) tại đầu mút phải $(x_i, F_{i-1})$.
- **Ví dụ sử dụng:**
  ```latex
  \StatCreateRV{id=rv1, data={1/0.2, 2/0.5, 3/0.3}}
  \StatPlotStepCDF[theme=academic_serif, axis style=arrow, xlabel={$x$}, ylabel={$F(x)$}]{rv1}
  ```

### 4.6. Nhóm Lệnh Cầu nối Cấp thấp (Low-level Escape Hatch)
Dành cho người dùng muốn tự viết `TikZ` tùy biến nhưng vẫn **không phải viết `\edef` hay `\expanded`**:

| Lệnh cầu nối | Cú pháp | Chức năng & Tham số truyền vào `<body>` |
|---|---|---|
| `\StatPlotCoords` | `\StatPlotCoords[<tikz_opts>]{<ir_coords_expr>}` | Mở rộng `<ir_coords_expr>` (vd `\StatExportOgiveCoords{...}`) qua `\tl_set:Nx` rồi gọi `\draw[<tikz_opts>] plot coordinates {...};`. |
| `\StatMapHistRects` | `\StatMapHistRects{id=..., y=..., round=...}{<body>}` | Lặp trực tiếp qua các cột ghép nhóm: `#1=index`, `#2=a_i`, `#3=b_i`, `#4=height`. |
| `\StatMapPieSlices` | `\StatMapPieSlices{id=..., start=..., round=...}{<body>}` | Lặp trực tiếp qua từng cung quạt: `#1=index`, `#2=start`, `#3=end`, `#4=span`, `#5=pct`, `#6=label`. |
| `\StatMapStepCDF` | `\StatMapStepCDF{id=..., xmin=..., xmax=..., round=...}{<body>}` | Lặp trực tiếp qua từng bậc $F(x)$, tự thay `-inf`/`+inf` bằng `xmin`/`xmax`: `#1=index`, `#2=a_i`, `#3=b_i`, `#4=F_i`. |

---

## 5. XỬ LÝ NGOẠI LỆ, THÔNG BÁO LỖI & LỘ TRÌNH TRIỂN KHAI (ROADMAP)

### 5.1. Danh sách Mã lỗi & Cảnh báo Chuẩn `expl3` (`\msg_new:nnn { fastplots } ...`)

| Mã thông báo | Mức độ | Điều kiện kích hoạt | Thông điệp chuẩn |
|---|---|---|---|
| `dataset-not-found` | `error` | Dataset `<id>` chưa được khởi tạo bằng `fastStats`. | `Dataset '#1' does not exist. Create it with fastStats first.` |
| `empty-dataset` | `error` | Dataset `<id>` có $k = 0$ hoặc tổng trọng số $N \le 0$. | `Dataset '#1' is empty or has zero total weight.` |
| `incompatible-type` | `error` | Truyền sai kiểu dữ liệu (vd `categorical` vào `\StatPlotHistogram`). | `Command '#2' cannot plot dataset '#1' of type '#3'.` |
| `invalid-bounds` | `error` | Người dùng truyền thủ công `xmin >= xmax` hoặc `ymin >= ymax`. | `Invalid axis bounds on '#1': min (#2) must be less than max (#3).` |
| `invalid-donut-ratio` | `warning` | `donut` nằm ngoài $[0, 0.85)$; tự kẹp về giá trị hợp lệ. | `Donut ratio '#1' out of [0, 0.85); clamping.` |
| `degenerate-regression` | `warning` | `bivariate` có $\text{Var}(X) = 0$; bỏ qua vẽ đường hồi quy. | `Cannot draw regression line for '#1': Var(X) = 0.` |
| `unknown-theme` | `warning` | Tên theme chưa đăng ký; rơi về mặc định `modern_flat`. | `Unknown theme '#1'; falling back to 'modern_flat'.` |

### 5.2. Lộ trình Triển khai & Kiểm thử Bắt buộc

- **Milestone `v0.1.0-alpha` (Core MVP):**
  - Hoàn thiện 4 file trong `api/`, triển khai đầy đủ Heckbert Nice Ticks (`l3fp`), ánh xạ `cm`, 5 themes dựng sẵn, 5 High-Level Plotters và 4 Escape Hatch commands.
  - **Test Cases bắt buộc:** Biên dịch sạch (0 lỗi, 0 `Overfull \hbox`) dưới cả `pdflatex` và `lualatex` cho: (1) dữ liệu siêu nhỏ `[0.002; 0.009]`, (2) dữ liệu siêu lớn `[10^6; 5\times 10^6]`, (3) dữ liệu có giá trị âm, (4) đủ 5 themes, (5) Pie Chart có lát cắt hẹp $< 10^\circ$.
- **Milestone `v0.2.0` (Extended Charts & Multi-Series):**
  - Bổ sung `\StatPlotBox` (Boxplot + Outliers), `\StatPlotMultiLine` (`multiseries`), `\StatPlotGroupedBar` (cột kép từ `multiseries`), và hệ thống Legend tự động cho nhiều chuỗi.
- **Milestone `v1.0.0` (Production Release):**
  - Tối ưu hóa hiệu năng `l3fp`, tài liệu hướng dẫn người dùng cuối (`manuals/`) và bộ kiểm thử hồi quy tự động.
