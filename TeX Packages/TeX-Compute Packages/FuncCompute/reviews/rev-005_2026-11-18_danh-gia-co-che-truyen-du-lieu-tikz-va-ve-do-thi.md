# Báo cáo 005 — Kiểm Toán Kiến Trúc Truyền Dữ Liệu `fastCalc` $\to$ `TikZ` & Công Thái Học Vẽ Đồ Thị (`rev-005`)

- **Mã tài liệu:** `rev-005`
- **Tên tệp lưu trữ:** `reviews/rev-005_2026-11-18_danh-gia-co-che-truyen-du-lieu-tikz-va-ve-do-thi.md`
- **Ngày thực hiện:** 2026-11-18
- **Vai trò Thực thi:** Principal `expl3` Systems Architect, `TikZ` Scientific Graphics Lead & API Ergonomics Designer
- **Chế độ thực thi:** 100% Read-Only Architectural & Ergonomic Review (không chỉnh sửa mã nguồn `.sty`, `.lua`, `.tex` hiện có)
- **Đối tượng kiểm toán:**
  - `drivers/fastcalc-tikz-driver.sty`, `src/fastcalc-exporter*.sty`, `src/fastcalc-user.sty`
  - `examples/example-002/example-002_2026-11-18_fastcalc-function-gallery-showcase.tex`
  - `examples/example-004/example-004_2026-11-18_fastcalc-theme-engine-showcase.tex`
- **Hệ thống đối chuẩn (Benchmark):** Dự án anh em `StatCompute` (`reviews/rev_03_*`, `api/api_10_*`, `api/fastplots-autoscale.code.tex`, `api/fastplots-themes.code.tex`, `api/fastplots-charts.code.tex`)

---

## Tóm tắt Điều hành (Executive Summary)

Qua kiểm toán trực tiếp mã nguồn và đối chiếu thực nghiệm trên `example-002` và `example-004`, tầng truyền dữ liệu giữa lõi `fastCalc` và `TikZ` **đã giải quyết tốt bài toán cô lập Backend/Frontend ở mức dữ liệu thô** (nhờ các hàm dựng hình cơ bản như `\FastCalcTikzCurves`, `\FastCalcTikzRegion`, `\FastCalcTikzRiemann`, `\FastCalcTikzODE`, `\FastCalcTikzSpecialPoints`).

Tuy nhiên, đứng ở góc độ **công thái học người dùng (API Ergonomics)** và **đồ họa khoa học chuẩn xuất bản**, quy trình vẽ đồ thị hàm số hiện tại đang bộc lộ **4 khoảng trống kiến trúc lớn**:
1. **Thiếu các lệnh render chuyên biệt cho thành phần giải tích thứ cấp** (Tiệm cận, Tiếp tuyến, Nhãn điểm cực trị/uốn), khiến người dùng phải viết 6–15 dòng boilerplate `\FastCalcMapRecords` + `\FastCalcRecordGet*` lặp đi lặp lại.
2. **Vi phạm nguyên tắc Single Source of Truth** giữa khối tính toán (`range`, `y_clip`) và khối dựng hình (`grid`, `axis`, `domain`), đồng thời **tiệm cận xiên/tiếp tuyến không được cắt theo khung nhìn (viewport clipping)**.
3. **Chưa có động cơ Auto-Scaling & Ánh xạ kích thước vật lý (`width`/`height`):** Khi hàm có biên độ tung độ lớn (như $y = x^3 - 300x$), việc chỉnh `xscale != yscale` làm méo hình tròn điểm chấm (`1.5pt`), méo đầu mũi tên và méo chữ; chưa có thuật toán chia vạch "số đẹp" (`Nice Ticks`, kể cả bội số của $\pi$).
4. **Theme Engine mới dừng ở mức cục bộ trong ví dụ (`example-004`)**, chưa được đóng gói thành API chuẩn của `fastcalc-tikz-driver`.

---

## Phần 1: Giải phẫu Cơ chế Truyền Dữ liệu Hiện tại (`fastCalc` $\to$ `TikZ`)

### 1.1. Kiến trúc luồng dữ liệu trong `drivers/fastcalc-tikz-driver.sty`
Hiện tại, dữ liệu đi từ lõi tính toán (`Core.Exporter`) ra `TikZ` qua 2 đường:
- **Đường 1 (Driver Primitive Pipeline — Sạch, không cần `\edef` phía người dùng):**
  Các hàm `\fastcalc_tikz_curves:Nn`, `\fastcalc_tikz_region:Nn`, `\fastcalc_tikz_riemann:Nn`, `\fastcalc_tikz_ode:Nnn`, `\fastcalc_tikz_special_points:Nn` đọc payload qua `\fastcalc_payload_map_records:Nnn`, chuyển chuỗi `{x}{y}...` sang `(x,y) ` bằng `\fastcalc_tikz_coordinates:nN` (dùng `\fp_to_decimal:n` để triệt tiêu ký hiệu khoa học `1e-17`), rồi dùng `\exp_args:NNV \__fastcalc_tk_dr:Nn \draw \l__fastcalc_tk_opts_tl ...` để mở rộng tùy chọn trước khi nạp vào TikZ.
- **Đường 2 (Manual Record Iteration — Rơi lại vào lập trình thủ công):**
  Mọi thành phần chưa có hàm driver riêng (`asymptotes`, `tangents`, `extrema` labels, `conic` foci/branches) đều buộc người dùng gọi `\FastCalcMapRecords` + `\FastCalcRecordGet*` từ `src/fastcalc-user.sty`.

### 1.2. Đánh giá Kỹ thuật Chi tiết

| Khía cạnh | Điểm đạt được | Điểm nghẽn & Rủi ro tiềm ẩn |
| :--- | :--- | :--- |
| **An toàn số thực cho TikZ** | `\fp_to_decimal:n` loại bỏ hoàn toàn `1e-17` gây lỗi `Dimension too large` trong PGF/TikZ. | Nếu người dùng tự lấy tọa độ qua `\FastCalcRecordGet*` (thay vì `\FastCalcGetFP*`) cho số rất nhỏ, vẫn có rủi ro dính ký hiệu khoa học. |
| **Hiệu năng & Token Safety** | Chuỗi phẳng `{x}{y}...` duyệt nhanh qua `\tl_map_function:nN` một lượt ($O(N)$), không tốn bộ nhớ `seq` lồng nhau khi vẽ. | Ở `example-004`, việc gọi `\FastCalcMapRecords` bên trong `\newcommand{\fcRenderCmp}[1]` gây xung đột tham số `#1` vs `##1` (nếu viết `#1` sẽ đọc nhầm đối số theme thay vì bản ghi!). |
| **Rủi ro biến toàn cục (`*`)** | Dấu `*` trong `\FastCalcRecordGet*{#1}{x_val}[\ex]` giúp macro thoát khỏi nhóm của `\FastCalcMapRecords` để truyền vào TikZ `\draw`/`\node`. | Gây **ô nhiễm không gian tên toàn cục**: các macro ngắn như `\ex`, `\ey`, `\vx`, `\oa`, `\ob`, `\tk`, `\tb` ghi đè lẫn nhau nếu người dùng tái sử dụng tên biến giữa nhiều hình vẽ. |
| **Catcode & Ký tự đặc biệt** | `l3str` trong `fastcalc_record_get` tách chuỗi an toàn. | Khi truyền chuỗi có dấu `_` (như tên theme `sgk_bw`, `blueprint_dark`) vào `\texttt{#1}` của TikZ `\node`, LaTeX báo lỗi `! Missing $ inserted` nếu thiếu `\detokenize{#1}`. |
| **Ranh giới `plot coordinates` vs `smooth`, điểm gãy & `y_clip`** | `\FastCalcTikzCurves` dùng `plot coordinates` (nối đoạn thẳng giữa các điểm lấy mẫu thích nghi), nên tại điểm gãy không khả vi (`|x^3 - 3x|`) hay hai đầu nhánh tiệm cận đứng **không bị vọt cong giả (overshoot)**. | 1) Nếu người dùng tự thêm `smooth` vào tùy chọn `<opts>`, thuật toán Catmull-Rom của TikZ sẽ uốn cong sai lệch qua điểm gãy của `abs_y` và vểnh đuôi tại điểm cắt `y_clip`.<br>2) `y_clip` hiện lọc bỏ các điểm có $\lvert y \rvert > y_{\text{clip}}$ mà **không nội suy chính xác giao điểm** với đường ngang $y = \pm y_{\text{clip}}$, làm nhánh đồ thị dừng hơi hụt trước mép khung lưới khi mật độ `samples` thưa. |

---

## Phần 2: Phê bình Quy trình Vẽ Đồ thị Hàm số Hiện tại (Audit qua `example-002` & `example-004`)

Đếm thực tế trên `example-002` và `example-004` cho thấy khối `KHỐI 3 · DỰNG HÌNH TIKZ` trung bình dài **15–25 dòng** cho một đồ thị hàm số chuẩn, trong đó **hơn 70% là mã boilerplate lặp lại**:

### 2.1. Bốn nhóm thao tác thủ công gây quá tải người dùng
1. **Vẽ hệ trục, lưới và chia vạch thủ công:**
   - Ở `example-002`, người dùng phải gõ lại ở cả 8 mục: `\draw[fc grid] (-2.5,-2.5) grid (2.5,4.5);`, `\draw[fc axis] (-2.6,0) -- (2.7,0)...`, tự thử-sai `scale=0.75` (Mục 1), `0.85` (Mục 2), `0.65` (Mục 3), `0.95` (Mục 5), `0.72` (Mục 7), và tự vẽ tay vạch $-\pi, \pi$ ở Mục 6.
2. **Vẽ tiệm cận & đường phụ trợ thủ công:**
   - Để vẽ tiệm cận đứng/ngang/xiên (`example-002` Mục 3 & 4), người dùng phải viết 8–10 dòng `\FastCalcMapRecords{as3}{vertical}{...}`, `\FastCalcMapRecords{as4}{oblique}{...}` và tự gán cứng `(-3,\hy) -- (5,\hy)` hay `domain=-3:5`. Nếu tiệm cận xiên là $y = 2x + 3$ trên đoạn $x \in [-3; 5]$, đường vẽ sẽ đâm vọt lên $y = 13$ phá hỏng hoàn toàn khung lưới `[-4; 6]`!
3. **Vẽ tiếp tuyến thủ công:**
   - Ở `example-004` Mục 3.1, người dùng phải tự lặp `tgb1` lấy `\tk`, `\tb` rồi gọi `\draw[fc tangent, domain=-2.2:2.2] plot (\x, {\tk*\x + \tb});` — vừa dài dòng vừa không có cơ chế tự cắt đường tiếp tuyến theo khung tung độ `[ymin, ymax]`.
4. **Đặt nhãn tọa độ & nguy cơ đè nét vẽ (Label Collision):**
   - Người dùng phải tự đoán hướng đặt nhãn (`above right`, `right`, `above left`) và tự cộng offset tay (`\ex+0.12,\ey`, `\ey+0.08`) cho từng điểm cực trị, điểm uốn, tâm đối xứng $I$. Với đồ thị có nhiều cực trị gần nhau, nhãn dễ đè lên nhánh đồ thị hoặc đè lên đường tiệm cận.

### 2.2. Ba vấn đề kiến trúc ẩn (Hidden Pitfalls)
1. **Méo hình khi tỉ lệ trục $X \neq Y$ (`xscale != yscale`):**
   - Nếu vẽ hàm có biên độ tung độ lớn như $y = x^3 - 300x$ trên $[-10; 10]$ ($y \in [-2000; 2000]$), `scale` đồng nhất là bất khả thi. Nếu dùng `xscale=0.4, yscale=0.002` của TikZ, mọi hình tròn `\fill circle (1.5pt)` trong `\FastCalcTikzSpecialPoints` bị bẹp thành vệt ngang, đầu mũi tên `Stealth` biến dạng và biến thiên góc tiếp tuyến sai lệch trực giác.
2. **Lệch pha giữa `Theme Engine` mẫu (`example-004`) và gói thực tế:**
   - Toàn bộ 6 theme (`sgk_bw`, `modern_flat`, `cornell_pastel`, `blueprint_dark`, `academic_serif`, `handdrawn_sketch`) hiện chỉ nằm trong `example-004`. Người dùng cài gói `fastcalc-tikz-driver` ở tài liệu riêng **chưa thể gọi** `fc theme=blueprint_dark` hay `\FastCalcSetTheme`.
3. **Vi phạm Single Source of Truth (SSOT) giữa Khối 1 và Khối 3:**
   - Người dùng nhập `range={-3, 5}, y_clip=5.5` ở `KHỐI 1`, rồi lại phải lặp lại `(-3,-4) grid (5,6)` và `domain=-3:5` ở `KHỐI 3`. Nếu đổi miền khảo sát ở Khối 1 mà quên sửa Khối 3, khung lưới và đường tiệm cận sẽ lệch khỏi đường cong ngay lập tức.

---

## Phần 3: Đối chuẩn Kiến trúc với `StatCompute` (`fastPlots` + `Auto-Scaling` + `Theme Engine`)

| Tiêu chí Kiến trúc | `fastCalc` hiện tại (`FuncCompute`) | `StatCompute` (`fastPlots` Frontend) | Đánh giá & Bài học chuyển giao |
| :--- | :--- | :--- | :--- |
| **Truyền dữ liệu IR $\to$ TikZ** | Rất tốt cho 5 primitive (`Curves`, `Region`, `Riemann`, `ODE`, `SpecialPoints`); nhưng thiếu primitive cho `Asymptotes`, `Tangents`, `Labels`. | `rev_03` đã giải quyết triệt để boilerplate bằng tầng IR chuyên biệt + bộ lặp sạch + plotters không cần người dùng tự viết `\edef`/vòng lặp. | `fastCalc` cần bổ sung ngay các primitive còn thiếu để người dùng **không bao giờ phải tự viết vòng lặp `\FastCalcMapRecords`** cho các tác vụ đồ thị chuẩn. |
| **Auto-Scaling & Không méo hình** | Dùng `scale=...` đồng nhất trong `tikzpicture`; người dùng tự tính tọa độ lưới và tự đoán hệ số thu phóng. | `fastplots-autoscale.code.tex` có `\__fastplots_compute_nice_axis:nnnNNN` (thuật toán `1, 2, 5` $\times 10^k$) và **ánh xạ tọa độ vật lý** `\__fastplots_x_cm:n`, `\__fastplots_y_cm:n` theo `width`/`height` (`cm`). | **Khoảng trống lớn nhất của `fastCalc`**. Chuyển sang hệ tọa độ vật lý `width`/`height` sẽ triệt tiêu hoàn toàn lỗi méo chấm tròn/mũi tên khi $Y \gg X$, đồng thời hỗ trợ chia vạch bội số của $\pi$ cho lượng giác. |
| **Theme Engine** | 6 theme mới chỉ định nghĩa cục bộ trong `example-004`. | `fastplots-themes.code.tex` đóng gói sẵn trong gói với 5+ theme, semantic slots, `\FastPlotSetTheme` và `\FastPlotDefineTheme`. | Cần đưa thẳng 6 theme (`sgk_bw` $\to$ `handdrawn_sketch`) vào `fastcalc-themes.code.tex` / `fastcalc-tikz-driver.sty`. |
| **High-Level One-Liner API** | Chưa có lệnh vẽ đồ thị trọn gói; mọi đồ thị đều cần 15–25 dòng TikZ thủ công (khác hẳn `\FastCalcTkzTab` đã là 1-liner cho BBT). | `api_10` cung cấp bộ lệnh một chạm cho mọi biểu đồ thống kê, kết hợp tùy biến sâu qua `l3keys`. | `fastCalc` cần `\FastCalcPlot{...}` (1–4 dòng) ngang tầm về độ tiện lợi với `\FastCalcTkzTab`, vẫn giữ 100% lệnh cấp thấp làm escape hatch. |

---

## Phần 4: Đề xuất Kiến trúc Nâng cấp Toàn diện cho `fastCalc` (Target Architecture)

Kiến trúc mục tiêu giữ **tương thích ngược 100%** với toàn bộ 56 lệnh hiện tại và bổ sung 4 tầng nâng cấp ngay trong `drivers/` (không làm phá vỡ quy tắc *Strict Backend Separation* trong `src/`):

### Tầng 1: Bổ sung 3 Driver Render Chuyên biệt Còn thiếu (`fastcalc-tikz-driver.sty`)
1. **`\FastCalcTikzAsymptotes{<id_as>}[<opts>]`:**
   - Đọc danh sách `vertical`, `horizontal`, `oblique` và `center_x`/`center_y` từ `AsymptotePayload`.
   - Tự động thực thi **thuật toán cắt đoạn thẳng theo khung chữ nhật (Liang-Barsky / Cohen-Sutherland Clipping)** theo `[xmin, xmax] \times [ymin, ymax]` của viewport hiện hành — đảm bảo tiệm cận xiên $y = ax + b$ (như $y = 2x + 3$) **không bao giờ** đâm xuyên ra ngoài khung lưới dọc!
2. **`\FastCalcTikzTangents{<id_tg>}[<opts>]`:**
   - Đọc `tangents` (`x_val`, `y_val`, `slope_val`, `intercept_val`), tự động cắt đường tiếp tuyến theo viewport và chấm tròn tiếp điểm $(x_0; y_0)$.
3. **`\FastCalcTikzLabelPoints{<id_sp>}{<extrema|zeros|inflections>}[<opts>]`:**
   - Tự động gắn nhãn `(\x_display; \y_display)` kèm phân tích hướng lồi/lõm thông minh: nếu `kind = local_maximum` tự đặt `above`, nếu `local_minimum` tự đặt `below`, nếu trên trục $Ox$ đặt `below right`, sử dụng slot `fc label` để tự đồng bộ màu nền tối/sáng.

### Tầng 2: Auto-Scaling & Viewport Engine (`fastcalc-viewport.code.tex` trên `l3fp`)
- **Single Source of Truth:** Ghi nhận tự động `xmin`, `xmax` từ `CurvePathPayload`/`DomainPayload`, quét `min(y)` / `max(y)` từ các điểm đặc biệt và các nhánh đã cắt bởi `y_clip`.
- **Nice Ticks Generator:**
  - Chế độ thập phân: chọn bước chia trong `{1, 2, 2.5, 5} \times 10^k` sao cho có $4$–$8$ vạch mỗi trục.
  - Chế độ lượng giác (`ticks=pi`): tự động chọn bước chia theo $\frac{\pi}{4}, \frac{\pi}{2}, \pi$ và định dạng nhãn dạng `-\pi`, `-\frac{\pi}{2}`, `\frac{\pi}{2}`, `\pi`.
- **Physical Coordinate Transform (`width`, `height`):**
  - Mọi tọa độ dữ liệu $(x, y)$ được quy đổi sang đơn vị vật lý $(\tilde{x}, \tilde{y}) \in [0, W] \times [0, H]$ (`cm`) bằng `l3fp` trước khi vẽ đường cong/điểm — bảo đảm điểm tròn luôn tròn đều $1.5\text{pt}$, mũi tên chuẩn tỉ lệ và không bao giờ tràn trang kể cả với hàm $y = x^3 - 300x$.

### Tầng 3: Built-in Theme Engine (`fastcalc-themes.code.tex`)
- Đóng gói sẵn 9 semantic slots (`fc canvas`, `fc grid`, `fc axis`, `fc curve primary`, `fc curve secondary`, `fc asymptote`, `fc point`, `fc region`, `fc label`) và **6 themes dựng sẵn** (`sgk_bw`, `modern_flat`, `cornell_pastel`, `blueprint_dark`, `academic_serif`, `handdrawn_sketch`).
- Cung cấp 2 lệnh cấu hình công khai:
  - `\FastCalcSetTheme{<tên theme>}` (áp dụng mặc định cho mọi đồ thị phía sau).
  - `\FastCalcDefineTheme{<tên mới>}{<ghi đè slot>}` (cho phép tác giả tự tạo theme trường/nhà xuất bản).

### Tầng 4: Lệnh Vẽ Đồ thị Một chạm (`\FastCalcPlot`)
```latex
\FastCalcPlot{
  func        = f,
  range       = {-2.5, 4.5},
  y_clip      = 5,
  width       = 8cm,
  height      = 6cm,
  theme       = blueprint_dark,
  asymptotes  = true,
  extrema     = true,
  labels      = true
}
```
- Bên dưới, `\FastCalcPlot` tự động điều phối: tính `CurvePath` + `Asymptotes` + `SpecialPoints` $\to$ chạy `Viewport` tính khung nhìn & vạch chia $\to$ mở `tikzpicture[fc theme=...]` $\to$ vẽ lưới, trục, vạch chia, đường tiệm cận cắt khung, đường cong, điểm đặc biệt và nhãn thông minh!
- Người dùng nâng cao vẫn có thể dùng `\FastCalcTikzCurves`, `\FastCalcTikzAsymptotes`... để chèn thêm các nét vẽ TikZ tùy chỉnh tự do.

---

## Phần 5: Minh họa So sánh Code "Trước" và "Sau" Cải tiến

Xét bài toán vẽ đồ thị hàm phân thức bậc 2/1 $y = \dfrac{x^2 - x + 1}{x - 1}$ kèm lưới, trục tọa độ, tiệm cận đứng, tiệm cận xiên, 2 điểm cực trị và nhãn tọa độ trên nền theme `blueprint_dark`:

### Cách hiện tại (~27 dòng, lặp `range`, tự canh `scale`, tự viết 3 vòng lặp)
```latex
\FastCalcNewFunction{name=fb2, expr={(x^2 - x + 1)/(x - 1)}}
\FastCalcGetCurvePath{func=fb2, range={-2.5, 4.5}, samples=100, y_clip=5}{cpb2}
\FastCalcGetAsymptotes{func=fb2}{asb2}
\FastCalcGetSpecialPoints{func=fb2}{spb2}

\begin{tikzpicture}[fc theme=blueprint_dark, scale=0.7]
  \draw[fc grid] (-2.5,-4.5) grid (4.5,5);
  \draw[fc axis] (-2.7,0) -- (4.8,0) node[fc label, right] {$x$};
  \draw[fc axis] (0,-4.7) -- (0,5.3) node[fc label, above] {$y$};
  \FastCalcMapRecords{asb2}{vertical}{%
    \FastCalcRecordGet*{#1}{x_val}[\vx]%
    \draw[fc asymptote] (\vx,-4.5) -- (\vx,5) node[fc label, above] {$x=\vx$};%
  }
  \FastCalcMapRecords{asb2}{oblique}{%
    \FastCalcRecordGet*{#1}{a_val}[\oa]%
    \FastCalcRecordGet*{#1}{b_val}[\ob]%
    \draw[fc asymptote, domain=-2.5:4.5] plot (\x, {\oa*\x + \ob});%
  }
  \FastCalcTikzCurves{cpb2}{fc curve primary}
  \FastCalcTikzSpecialPoints{spb2}{fc point}
  \FastCalcMapRecords{spb2}{extrema}{%
    \FastCalcRecordGet*{#1}{x_val}[\ex]%
    \FastCalcRecordGet*{#1}{y_val}[\ey]%
    \FastCalcRecordGet*{#1}{x_display}[\exd]%
    \FastCalcRecordGet*{#1}{y_display}[\eyd]%
    \node[fc label, right] at (\ex+0.12,\ey) {$(\exd;\eyd)$};%
  }
\end{tikzpicture}
```

### Sau khi nâng cấp Kiến trúc 4 Tầng (chỉ còn 4 dòng khai báo ngữ nghĩa)
```latex
\FastCalcNewFunction{name=fb2, expr={(x^2 - x + 1)/(x - 1)}}
\FastCalcPlot{
  func=fb2, range={-2.5, 4.5}, y_clip=5, width=8cm, height=6.5cm,
  theme=blueprint_dark, asymptotes=true, extrema=true, labels=true
}
```
*(Giảm **85% số dòng code**, loại bỏ 100% biến tạm toàn cục, không bao giờ tràn tiệm cận hay méo hình).*

---

## Phần 6: Lộ trình Triển khai Đề xuất (Prioritized Roadmap)

| Ưu tiên | Hạng mục Nâng cấp | Phạm vi Tệp | Độ phức tạp | Tiêu chí Bảo toàn `l3build` |
| :---: | :--- | :--- | :---: | :--- |
| **P0 (Làm ngay)** | Đóng gói **Built-in Theme Engine** (`fastcalc-themes.code.tex`) với 9 semantic slots & 6 theme chuẩn + `\FastCalcSetTheme` / `\FastCalcDefineTheme`. | `drivers/fastcalc-themes.code.tex`, `drivers/fastcalc-tikz-driver.sty` | Thấp | Chỉ thêm key trong `/tikz/fc_*`; 0 ảnh hưởng tới 29 bài test hiện tại. |
| **P0 (Làm ngay)** | Bổ sung **`\FastCalcTikzAsymptotes`**, **`\FastCalcTikzTangents`**, **`\FastCalcTikzLabelPoints`** kèm bộ cắt đoạn thẳng theo khung chữ nhật (`Liang-Barsky` trong `l3fp`). | `drivers/fastcalc-tikz-driver.sty` | Trung bình | Các lệnh cũ giữ nguyên signature; bổ sung test mới trong `test-drivers.lvt`. |
| **P1 (Giá trị cao)** | Xây dựng **`fastcalc-viewport.code.tex`**: Auto-Scaling từ dữ liệu, thuật toán Nice Ticks (hỗ trợ `ticks=pi`), và ánh xạ tọa độ vật lý `width`/`height` chống méo hình. | `drivers/fastcalc-viewport.code.tex` | Cao | Chạy hoàn toàn ở tầng Driver ngoài `src/`, không vi phạm `lint-src.lua`. |
| **P1 (Giá trị cao)** | Nâng cấp **`y_clip` nội suy biên chính xác** trong `Core.Evaluator` / `Core.Exporter` khi nhánh tiệm cận đứng cắt ngang $y = \pm y_{\text{clip}}$. | `src/fastcalc-evaluator.sty` / `exporter` | Trung bình | Kiểm tra chéo `.tlg` của `test-exporter-batch1` và `e2e-vn-survey`. |
| **P2 (Hoàn thiện DX)** | Xây dựng lệnh một chạm **`\FastCalcPlot{...}`** tích hợp Viewport + Theme + Curves + Asymptotes + Tangents + Labels + Region. | `drivers/fastcalc-tikz-driver.sty` (hoặc `fastcalc-plot.sty`) | Trung bình | Thêm bộ test hồi quy trực quan cho 8 loại hàm số kinh điển. |
