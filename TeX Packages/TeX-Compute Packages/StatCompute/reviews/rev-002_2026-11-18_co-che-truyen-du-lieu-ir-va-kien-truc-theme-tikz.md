# BÁO CÁO NGHIÊN CỨU & THIẾT KẾ KIẾN TRÚC
## Cơ chế Truyền dữ liệu IR (`fastStats.sty` $\to$ `TikZ`) & Kiến trúc Theme Engine Đa phong cách

- **Mã tài liệu:** `rev_02_2026-11-18`
- **Ngày lập:** `2026-11-18`
- **Tài liệu & Mã nguồn đối chiếu:**
  - `module2/faststats-m2-irexport.code.tex` (Dòng 1–919)
  - `core/faststats-math.code.tex` (Dòng 1265–1317)
  - `api/api-008_2026-11-18_module2-3-ir-export-layer.md`
  - Bộ ví dụ thực chiến `examples/ex_01_*` đến `examples/ex_14_*`

---

## PHẦN 1: KIỂM TOÁN CƠ CHẾ TRUYỀN DỮ LIỆU TỪ `fastStats.sty` SANG `TikZ` (DATA PIPELINE REVIEW)

Qua kiểm toán toàn bộ mã nguồn `faststats-m2-irexport.code.tex` và kiểm chứng biên dịch thực tế trên 14 bộ Showcase (`ex_01`–`ex_14`), dữ liệu từ backend `fastStats.sty` được đưa vào môi trường `tikzpicture` qua **5 luồng truyền dữ liệu (Data Bridging Mechanisms)** sau:

### 1. Luồng 1 — Callback Iterator (`\StatMapRows`, `\StatMapCells`, `\StatMapMultiSeries`, `\StatMapBivariate`)
- **Cơ chế hoạt động:**
  - Các lệnh `\StatMap...` là lệnh **Protected** (`\NewDocumentCommand`), định nghĩa một callback tạm thời (ví dụ `\__faststats_map_rows_cb:nnnnnnnn`), lặp qua cấu trúc dữ liệu `1..k` và tích lũy toàn bộ thân lặp đã mở rộng vào token list `\l__faststats_map_out_tl` trước khi xuất ra một lần bằng `\tl_use:N`.
  - `\StatMapRows` bơm trực tiếp **8 tham số** (`#1=index`, `#2=label`, `#3=value/midpoint`, `#4=weight/freq`, `#5=rel_freq`, `#6=cum_freq`, `#7=lower`, `#8=upper`).
- **Ưu điểm kỹ thuật:**
  1. **Zero-Reparsing:** Không phải phân tích lại chuỗi văn bản ở phía `TikZ`; truy cập đồng thời cả nhãn, tần số, tần số tích lũy và hai đầu mút lớp (`#7, #8`) trong một lần vẽ `\filldraw (#7,0) rectangle (#8,#4);`.
  2. **An toàn trong `tabular`:** Cơ chế gom vào `\l__faststats_map_out_tl` giúp dấu `&` và kết thúc dòng không bị kẹt qua nhóm TeX.
- **Nhược điểm & Bẫy thực tế đã phát hiện:**
  1. **Không Expandable:** Không thể đặt `\StatMapRows` bên trong `\edef`, `\expanded`, hoặc `\pgfmathsetmacro`.
  2. **Phạm vi nhóm (Grouping Scope) trong `TikZ`:** Mỗi lệnh `\filldraw` hay `\node` độc lập hoạt động bình thường, nhưng nếu người dùng đặt `\def` hoặc `\pgfmathsetmacro` cục bộ trong thân callback để truyền trạng thái từ bước `i` sang bước `i+1` (như cộng dồn góc hoặc đổi màu theo chỉ số) thì giá trị sẽ bị mất hoặc ghi đè tùy ngữ cảnh nhóm TeX của `TikZ`.
  3. **Bẫy `\\` nhìn trước `[` trong `tabular`:** Khi `#2` là nhãn khoảng ghép nhóm như `[0; 10)`, việc kết thúc dòng bằng `\\` khiến `tabular` hiểu nhầm `[10; 20)` của dòng kế tiếp là tham số tùy chọn `\\[<dimen>]` và báo lỗi `Illegal unit of measure`. Phải bọc `$#2$` hoặc dùng `\tabularnewline`.

### 2. Luồng 2 — Slash-Delimited Records (`\StatExportHistRects`, `\StatExportPieAngles`, `\StatExportStepCDF`, `\StatExportTickSpecs`) + `\foreach`
- **Cơ chế hoạt động (đối chiếu mã nguồn thực tế):**
  - `\StatExportHistRects` xuất chuỗi `a_1/b_1/h_1, a_2/b_2/h_2, ...` (ví dụ `0/10/10, 10/30/30`).
  - `\StatExportPieAngles` (dòng 485–525 `irexport`) xuất 5 trường mỗi cung: `start/end/span/percent/label` (ví dụ `90/180/90/25/Giỏi, ...`).
  - `\StatExportStepCDF` xuất các đoạn bậc thang `a/b/F(x)` với hai đầu mút vô cực `-inf` và `+inf` (ví dụ `-inf/1/0, 1/2/0.2, 2/3/0.7, 3/+inf/1`).
  - `\StatExportTickSpecs` xuất danh sách phân cách dấu phẩy (cho `bounds`, `centers`, `values`) hoặc `i/label` (cho `categories`).
- **Cơ chế thoát ký tự đặc biệt (`\__faststats_escape_ir_label:n`):**
  - Định nghĩa tại `core/faststats-math.code.tex` (dòng 1276–1286), sử dụng hai bộ quét expandable `\__faststats_scan_slash:w` và `\__faststats_scan_comma:w`. Nếu nhãn chứa `/` hoặc `,`, hàm tự động bọc `{#1}` để bộ tách của `pgffor` (`\foreach \a/\b/\s/\p/\lbl`) không tách nhầm vào bên trong nhãn.
- **Đánh giá tương thích & Bẫy thực tế với `pgffor` (`\foreach`):**
  1. **Bắt buộc mở rộng trước:** `\foreach \a/\b/\h in {\StatExportHistRects{...}}` sẽ thất bại vì `pgffor` tách dấu `,` trước khi mở rộng macro bên trong `{...}`. Bắt buộc dùng `\edef\myList{\StatExportHistRects{...}} \foreach \a/\b/\h in \myList`.
  2. **Xử lý `-inf` / `+inf` ở `\StatExportStepCDF`:** Chuỗi `-inf` và `+inf` không phải tọa độ hợp lệ trong `TikZ`. Frontend phải ánh xạ `-inf` $\to$ `xmin_view` và `+inf` $\to$ `xmax_view` (ví dụ qua `\ifx\xa\minf`).
  3. **Lưu ý giữa tài liệu đặc tả và mã nguồn:** Trong `api_08`/`manual_14` có chỗ minh họa `{a, b, h}`, nhưng mã nguồn thực tế (`irexport.code.tex`) xuất chuẩn **`a/b/h`** (slash-delimited) — dạng này thực tế **tối ưu hơn nhiều** cho `\foreach \a/\b/\h` của `TikZ` vì không cần bóc ngoặc lồng nhau.

### 3. Luồng 3 — Coordinate Tuples (`\StatExportCoords`, `\StatExportOgiveCoords`, `\StatExportFreqPolygon`, `\StatExportScatterCoords`, `\StatExportRegressionSegment`)
- **Cơ chế hoạt động:** Xuất chuỗi tọa độ chuẩn `(x1, y1) (x2, y2) ...` (phân cách bằng dấu cách), 100% Expandable.
- **Đánh giá kỹ thuật:**
  - Tương thích trực tiếp với `\addplot coordinates { \StatExportCoords{...} };` của `pgfplots` (vì `pgfplots` tự mở rộng phần thân `coordinates`).
  - Với `TikZ` thuần (`\draw plot coordinates { ... };`), bộ phân tích `plot coordinates` **không mở rộng** macro bên trong ngoặc nhọn. Do đó bắt buộc phải dùng `\expanded{\noexpand\draw ... plot coordinates { \StatExportCoords{...} };}` (đã kiểm chứng chạy sạch trên `ex_14`).

### 4. Luồng 4 — Summary List (`\StatExportBoxSummary` & `\StatOutliers`)
- **Cơ chế hoạt động:**
  - `\StatExportBoxSummary` xuất danh sách 5 số thực `wl, q1, q2, q3, wh` (cách nhau bởi `,~`).
  - `\StatOutliers` xuất danh sách các giá trị ngoại lai (nếu có) bọc trong dấu ngoặc tròn `(v1, v2)` để phục vụ in văn bản.
- **Đánh giá kỹ thuật & Bẫy thực tế:**
  - Với `\StatExportBoxSummary`, có thể đọc từng phần tử bằng `\clist_item:nn` hoặc giải nén nhanh qua `\StatMin`, `\StatQuartile`, `\StatMedian`, `\StatMax`.
  - Với `\StatOutliers` (đã phát hiện ở `ex_08`), vì kết quả có cặp ngoặc `(...)` bao ngoài, khi đưa trực tiếp vào `\foreach \v in \myoutliers` của `TikZ` sẽ gây lỗi `Giving up on this path` do tọa độ biến thành `((1, 0.28)`. Cần bóc cặp ngoặc `(` và `)` ở tầng cầu nối (như helper `\SetOutliersList`) hoặc bổ sung khóa `bare=true` / getter `\StatExportOutlierCoords` không bọc ngoặc.

### 5. Luồng 5 — Cross-Backend Bundle (`\StatExportForPlotEngine`)
- **Đánh giá cấu trúc hiện tại (`irexport.code.tex` dòng 833–908):**
  - Hiện hỗ trợ 8 loại `kind`: `histogram`, `ogive`, `polygon`, `bar`, `line`, `pie`, `boxplot`, `scatter`, `step_cdf`.
  - Trả về chuỗi `key=value` dạng: `xmin=..., xmax=..., ymin=0, ymax=..., data={...}, ticks={...}`.
- **Kiểm toán khả năng Auto-Scaling trên khổ giấy A4 trong `TikZ` thuần:**
  - **Kết luận: CHƯA ĐỦ cho mọi loại biểu đồ.** Các khoảng trống cụ thể gồm:
    1. **`scatter` thiếu hoàn toàn `xmin, xmax, ymin, ymax`:** Hiện tại nhánh `{ scatter }` (dòng 893–897) chỉ xuất `data={...}, regression={...}`. Frontend không biết miền giá trị để tính `xscale`, `yscale`.
    2. **`boxplot` thiếu `ymin, ymax` (hoặc biên bao gồm cả `outliers`):** Hiện `{ boxplot }` xuất `xmin, xmax, data, outliers`, nhưng nếu không có biên chuẩn hóa, râu và điểm ngoại lai dễ bị vẽ sát mép khung.
    3. **Thiếu tham số hình học đầu ra (Viewport Normalization):** Khi `x` nằm trong `[0, 1000]` (điểm SAT/doanh thu) hoặc `[2020, 2025]` (năm), và `y` nằm trong `[0, 0.05]` (mật độ) hoặc `[0, 5000]`, người dùng hiện tại phải tự nhẩm `x=0.14cm, y=0.045cm` bằng tay để hình không tràn khổ A4 hoặc co rúm lại.
- **Đề xuất nâng cấp cơ chế Auto-Scaling (Coordinate Normalization):**
  - Bổ sung một lệnh/tầng tính toán `Viewport` ở phía Frontend Plot Engine (hoặc mở rộng `\StatExportForPlotEngine` thêm tham số `width=<cm>, height=<cm>`):
    - Tính `dx = max(xmax - xmin, 1e-9)`, `dy = max(ymax - ymin, 1e-9)`.
    - Tính hệ số co giãn tự động bằng `l3fp`:
      $$\text{xscale} = \frac{W_{\text{target}}}{\text{dx}}, \qquad \text{yscale} = \frac{H_{\text{target}}}{\text{dy}}$$
      trong đó $W_{\text{target}}, H_{\text{target}}$ mặc định là `10cm` $\times$ `5.5cm` (an toàn cho mọi cột văn bản A4 và hộp `minipage`).
    - Tính bước chia lưới "đẹp" (`nice_step`) theo bội của $1, 2, 5 \times 10^k$ để vạch trục `Oy` không bị lẻ thập phân.

---

## PHẦN 2: PHÂN TÁCH HÌNH HỌC & THẨM MỸ — ĐỊNH NGHĨA 5 PHONG CÁCH `TikZ` (MULTI-STYLE TAXONOMY)

Nguyên tắc cốt lõi: **Geometry Skeleton** (tọa độ, hình chữ nhật `(a,0) rectangle (b,h)`, cung quạt `arc(a:b:r)`, đường gấp khúc `plot coordinates`) là **bất biến** theo dữ liệu IR từ `fastStats.sty`. Toàn bộ phần nhìn bên ngoài được điều khiển độc lập qua **Visual Styling Layer**.

### Bảng Đặc tả 5 Phong cách Kinh điển

| Thành phần | 1. `sgk_bw` (Đề thi / Photocopy Đen trắng) | 2. `modern_flat` (Sách Chuyên đề / Infographic) | 3. `cornell_pastel` (Sổ tay `cornellnote.sty`) | 4. `blueprint_dark` (Slide Nền tối / Kỹ thuật) | 5. `handdrawn_sketch` (Phác thảo Bút chì / Bảng phấn) |
|---|---|---|---|---|---|
| **Thư viện TikZ cần nạp** | `patterns, patterns.meta` | *(Cơ bản TikZ)* | `shadows.blur` (hoặc `shadows`) | *(Cơ bản TikZ)* | `decorations.pathmorphing` |
| **Canvas (`stat plot canvas`)** | Nền trắng tinh, không viền (`fill=none, draw=none`) | Nền trắng/xám rất nhạt (`#F8FAFC`), bo góc `4pt` | Nền kem nhạt (`#FFFDF7`), viền mảnh pastel, đổ bóng nhẹ | Nền xanh đậm (`#0F172A`) hoặc than (`#18181B`), bo góc `4pt` | Nền giấy ngà (`#FAF8F2`), viền phác tay |
| **Lưới (`stat grid`)** | Không lưới hoặc nét chấm cực mảnh (`dotted, black!35`) | Lưới ngang nét đứt mảnh (`dashed, gray!25`) | Lưới ngang/dọc cực mờ (`black!10`) | Lưới kỹ thuật `cyan!20!white, opacity=0.35` | Lưới mờ nét không đều nhẹ |
| **Trục (`stat axis`)** | `->, >=stealth, line width=0.8pt, black` | `->, >=latex, line width=0.7pt, slate!70` | `->, >=stealth, line width=0.7pt, brown!60!black` | `->, >=stealth, line width=0.8pt, cyan!70` | `->, decorate, decoration={random steps, segment length=4pt, amplitude=0.4pt}` |
| **Cột / Quạt (`stat bar`, `stat pie slice`)** | Nền trắng + họa tiết tuần hoàn (`Lines[angle=45]`, `Dots`, `Grid`, `Lines[angle=-45]`), viền đen `0.8pt` | Phẳng hiện đại, `rounded corners=2pt`, không viền (`draw=none`), `fill opacity=0.88`, bảng màu Indigo/Teal/Amber/Rose/Emerald | Tông Pastel dịu (`#93C5FD`, `#FCA5A5`, `#86EFAC`, `#FDE68A`, `#C4B5FD`), viền đậm hơn cùng tông, `drop shadow` nhẹ | Tương phản cao / Neon (`#38BDF8`, `#FB923C`, `#4ADE80`, `#F472B6`, `#A78BFA`), `fill opacity=0.85`, viền phát sáng mảnh | Màu chì nhạt (`fill opacity=0.45`), viền `decorate, random steps` mô phỏng nét bút |
| **Đường & Điểm (`stat line`, `stat point`)** | Đường đen `1.1pt` (nét liền/đứt/chấm gạch), marker hình học đặc/rỗng | Đường màu `1.4pt`, `line join=round`, marker tròn có viền trắng | Đường màu ấm `1.2pt`, marker bo tròn mềm | Đường neon `1.4pt` phát sáng trên nền tối, marker sáng | Đường phác tay `decorate` |
| **Nhãn (`stat value label`, `stat tick label`)** | Đen tuyền, sắc nét, không nền che | Chữ xám đậm `#334155`, nhãn giá trị in đậm cùng màu cột | Font thanh thoát, màu nâu/xám trầm | Chữ trắng/cyan sáng `#E2E8F0` | Chữ nghiêng nhẹ hoặc font sans/hand |

---

## PHẦN 3: KIẾN TRÚC "STYLE ENGINE" — PLUG-AND-PLAY THEME ARCHITECTURE

Để người dùng chỉ cần khai báo một lần và chuyển đổi tức thì bằng `\StatUseTikZTheme{<name>}` hoặc `[stat theme=<name>]`, kiến trúc **Declarative TikZ Theme Engine** được thiết kế dựa trên 4 trụ cột kết hợp giữa `pgfkeys`/`\tikzset` và `expl3`:

### 1. Hệ thống Semantic Style Slots (Các "Ổ cắm Phong cách" Ngữ nghĩa)
Mọi macro vẽ đồ thị (ví dụ `\StatPlotHistogram`, `\StatPlotPie`, `\StatPlotBox`, `\StatPlotOgive`) **tuyệt đối không viết cứng màu sắc hay nét vẽ**, mà chỉ gắn tên slot ngữ nghĩa chuẩn:

```latex
\tikzset{
  % 1. Khung nền & Lưới & Trục
  stat plot canvas/.style = {},
  stat grid/.style        = {dashed, gray!25},
  stat axis/.style        = {->, >=stealth, line width=0.75pt, black!80},
  % 2. Phần tử hình học có chỉ số (#1 = 1, 2, ..., k)
  stat bar/.style         = {draw=black, fill=blue!30},
  stat pie slice/.style   = {draw=white, thick, fill=blue!30},
  stat line/.style        = {thick, blue!70!black},
  stat point/.style       = {fill=blue!70!black, draw=white, line width=0.5pt},
  % 3. Thành phần Box Plot
  stat box/.style         = {fill=blue!20, draw=black, line width=0.7pt},
  stat median line/.style = {red, line width=1.1pt},
  stat whisker/.style     = {black, line width=0.65pt},
  % 4. Nhãn số liệu & Nhãn trục
  stat value label/.style = {above, font=\scriptsize},
  stat tick label/.style  = {font=\scriptsize}
}
```

### 2. Cơ chế Bảng màu & Họa tiết Tuần hoàn (Cyclic Color & Pattern Palettes)
Để biểu đồ có $k$ cột hay $k$ miếng quạt tròn bất kỳ ($k$ có thể vượt quá độ dài bảng màu $N$) luôn tự phối màu/họa tiết không lỗi tràn chỉ số:
- Tại tầng `expl3`, mỗi theme lưu một `seq` màu `g__faststats_theme_<name>_colors_seq` và một `seq` họa tiết `g__faststats_theme_<name>_patterns_seq`.
- Hàm tra cứu tuần hoàn O(1):
  $$\text{idx}(i) = \big((i - 1) \bmod N\big) + 1$$
  viết bằng `expl3`: `\int_eval:n { \int_mod:nn { #1 - 1 } { \seq_count:c { ... } } + 1 }`.
- Khi `stat bar/.style={...}` được gọi với tham số `#1`, style tự động gọi `\StatThemeColor{#1}` (và `\StatThemePattern{#1}` nếu theme bật chế độ `patterns`). Với `sgk_bw`, danh sách `colors` là `{white}` còn `patterns` là `{north east lines, dots, crosshatch, north west lines, horizontal lines}`.

### 3. API Định nghĩa & Chuyển đổi Phong cách (`\StatDefineTikZTheme` & `\StatUseTikZTheme`)
Thiết kế bộ khóa `l3keys` dưới không gian tên `faststats / theme` để người dùng định nghĩa theme mới chỉ trong 5 dòng:

```latex
% Chuyển đổi toàn cục (từ vị trí này trở đi mọi hình đều theo theme)
\StatUseTikZTheme{modern_flat}

% Hoặc chuyển đổi cục bộ cho đúng 1 hình TikZ
\begin{tikzpicture}[stat theme=sgk_bw]
  ...
\end{tikzpicture}

% Định nghĩa Theme mới chỉ trong 5 dòng cấu hình
\StatDefineTikZTheme{my_custom_theme}{
  palette   = {Teal, Coral, Amber, Indigo, Emerald},
  patterns  = {}, % để trống nếu dùng tô màu đặc; điền danh sách nếu dùng gạch chéo B&W
  bar_style = {rounded corners=1.5pt, fill opacity=0.85, draw=none},
  grid      = {dashed, black!15},
  axis      = {->, >=latex, thick, black!80},
  shadow    = true,
  dark_bg   = false
}
```

**Cơ chế thực thi bên dưới của `\StatDefineTikZTheme` và `stat theme=<name>`:**
1. `\StatDefineTikZTheme{#1}{#2}` phân tích `#2` qua `\keys_set:nn { faststats / theme } {#2}`, lưu bảng màu/pattern vào `seq` toàn cục theo tên `#1`, và **sinh động** một TikZ style `faststats/theme/#1/.style={...}` thiết lập lại toàn bộ các Semantic Style Slots (`stat bar/.style`, `stat grid/.style`, `stat axis/.style`...).
2. Khóa TikZ `stat theme/.style={faststats/theme/#1}` cho phép gắn trực tiếp vào `\begin{tikzpicture}[stat theme=...]`, tận dụng cơ chế scoping tự nhiên của `tikzpicture` (ra khỏi `tikzpicture` tự động trả về theme toàn cục trước đó!).
3. `\StatUseTikZTheme{#1}` chỉ đơn giản gọi `\tikzset{stat theme=#1}` ở phạm vi hiện hành.

### 4. Minh họa Kiến trúc Tách lớp End-to-End (1 Tập Dữ liệu $\to$ 2 Hình thái Khác biệt)
Đoạn mã minh họa cùng một dataset `diem_toan` từ `fastStats.sty`, không đổi một ký tự dữ liệu nào, chỉ đổi `stat theme=...`:

```latex
% 1. Khởi tạo dữ liệu một lần duy nhất ở Backend
\StatCreateFreq{id=diem_toan, data={5/4, 6/8, 7/14, 8/10, 9/4}}

% 2. Vẽ theo chuẩn Đề thi Photocopy Đen trắng (sgk_bw)
\begin{tikzpicture}[stat theme=sgk_bw, x=1.1cm, y=0.22cm]
  \draw[stat grid] (4.2,0) grid[xstep=1, ystep=4] (9.8,16);
  \draw[stat axis] (4.2,0) -- (9.8,0);
  \draw[stat axis] (4.2,0) -- (4.2,16.5);
  \StatMapRows{id=diem_toan}{
    \path[stat bar=#1] (#3-0.32, 0) rectangle (#3+0.32, #4);
    \node[stat value label] at (#3, #4) {#4};
    \node[stat tick label, below] at (#3, 0) {#2};
  }
\end{tikzpicture}

% 3. Vẽ lại đúng dữ liệu đó theo phong cách Sách Chuyên đề Hiện đại (modern_flat)
\begin{tikzpicture}[stat theme=modern_flat, x=1.1cm, y=0.22cm]
  \draw[stat grid] (4.2,0) grid[xstep=10, ystep=4] (9.8,16);
  \draw[stat axis] (4.2,0) -- (9.8,0);
  \draw[stat axis] (4.2,0) -- (4.2,16.5);
  \StatMapRows{id=diem_toan}{
    \path[stat bar=#1] (#3-0.32, 0) rectangle (#3+0.32, #4);
    \node[stat value label] at (#3, #4) {#4};
    \node[stat tick label, below] at (#3, 0) {#2};
  }
\end{tikzpicture}
```

### Lộ trình Triển khai Đề xuất (Roadmap)
1. **Bước 1 (Chuẩn hóa IR):** Bổ sung `xmin, xmax, ymin, ymax` cho `scatter` và `boxplot` trong `\StatExportForPlotEngine`; bổ sung khóa `bare=true` (hoặc `\StatExportOutlierCoords`) cho `\StatOutliers` để không phải bóc ngoặc `(...)` ở Frontend.
2. **Bước 2 (Module `faststats-tikz-themes.code.tex`):** Triển khai `\StatDefineTikZTheme`, `\StatUseTikZTheme`, khóa `stat theme` và 5 theme dựng sẵn (`sgk_bw`, `modern_flat`, `cornell_pastel`, `blueprint_dark`, `handdrawn_sketch`) cùng bảng màu/pattern tuần hoàn.
3. **Bước 3 (High-Level Plotters `fastPlots`):** Xây dựng các lệnh vẽ một chạm (`\StatPlotHistogram`, `\StatPlotPie`, `\StatPlotBox`, `\StatPlotOgive`, `\StatPlotScatter`) tích hợp **Auto-Scaling** (`width`, `height`) dựa trên `xmin/xmax/ymin/ymax` và Semantic Style Slots.
