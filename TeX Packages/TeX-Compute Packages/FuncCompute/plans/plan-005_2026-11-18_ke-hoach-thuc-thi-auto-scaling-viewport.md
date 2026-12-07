# Kế Hoạch Thực Thi Kỹ Thuật: Auto-Scaling Viewport & Nice Ticks Engine (`plan-005`)

- **Mã kế hoạch:** `plan-005`
- **Tên tệp lưu trữ:** `plans/plan-005_2026-11-18_ke-hoach-thuc-thi-auto-scaling-viewport.md`
- **Tài liệu kiến trúc gốc:** [rev-006_2026-11-18_danh-gia-va-de-xuat-co-che-auto-scaling-viewport.md](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/FuncCompute/reviews/rev-006_2026-11-18_danh-gia-va-de-xuat-co-che-auto-scaling-viewport.md)
- **Ngày lập kế hoạch:** 2026-11-18
- **Tính chất tài liệu:** Engineering Runbook — thiết kế chi tiết đến cấp độ module/hàm `expl3`, đảm bảo 100% khả thi trên `l3fp` (không phụ thuộc Lua) và tương thích ngược tuyệt đối.

---

## 1. Tóm tắt Mục tiêu & Chiến lược Triển khai (Executive Summary)

### 1.1. Mục tiêu
Giải quyết dứt điểm 4 nỗi đau cấu trúc đã chỉ ra trong `rev-006`:
1. **Vi phạm Single Source of Truth (SSOT):** Chấm dứt việc phải nhập `range` và `y_clip` 2 lần ở Khối 1 và Khối 3.
2. **Ước lượng thủ công biên tung độ (Manual Y-Bounds):** Tự động dò `[ymin, ymax]` an toàn từ dữ liệu thực tế.
3. **Biến dạng tỷ lệ không gian (Aspect Ratio Distortion):** Chống méo chấm tròn, mũi tên, nét vẽ khi $X$ và $Y$ lệch nhau nhiều bậc độ lớn, đồng thời triệt tiêu lỗi `! Dimension too large`.
4. **Phân bổ vạch chia & nhãn lượng giác thủ công:** Sinh lưới đẹp tự động theo Heckbert (1990) và hỗ trợ chế độ chia theo bội số $\pi$.

### 1.2. Chiến lược Kiến trúc
Tách biệt hoàn toàn **Không gian Dữ liệu (Toán học)** và **Không gian Vật lý (TikZ `cm`)** thông qua đối tượng trung gian **Viewport State**:
- Mọi tính toán dò biên, cắt đoạn thẳng (Liang-Barsky), cắt biên `y_clip` và tính bước vạch chia đều thực hiện trên miền số thực `l3fp` trong không gian toán học gốc.
- Chỉ ở bước xuất tọa độ sang TikZ, hệ thống mới ánh xạ tuyến tính $(x, y) \mapsto (\tilde{x}, \tilde{y}) \in [0, W] \times [0, H]$ (đơn vị `cm`).
- **Tương thích ngược:** Khi Viewport State ở trạng thái tắt (`\l__fastcalc_vp_active_bool = false`), mọi lệnh driver cũ (`\FastCalcTikzCurves`, `\FastCalcTikzSpecialPoints`, ...) giữ nguyên hành vi xuất tọa độ thô như trước.

### 1.3. Lộ trình 3 Phase
- **Phase 1:** Xây dựng Động cơ Dò Biên Đa nguồn & Ánh xạ Vật lý (`drivers/fastcalc-viewport.code.tex`).
- **Phase 2:** Hoàn thiện Thuật toán Nice Ticks (Thập phân & Lượng giác rút gọn $\gcd$) (`drivers/fastcalc-viewport.code.tex`).
- **Phase 3:** Tích hợp hoàn chỉnh Lớp Giao diện Một Chạm `\FastCalcPlot` (`drivers/fastcalc-tikz-driver.sty`).

---

## 2. Phase 1: Xây dựng Động cơ Dò Biên Tự động & Ánh xạ Vật lý (Auto-Bounding & Mapping Core)

**Mục tiêu:** Đọc dữ liệu từ các payload đầu vào, xác định khung biên toán học hợp lý `[xmin, xmax] x [ymin, ymax]` và ánh xạ an toàn sang khung vật lý $W \times H$ (`cm`).

**Tệp chịu trách nhiệm:** `drivers/fastcalc-viewport.code.tex` (và móc nối tọa độ tại `drivers/fastcalc-tikz-driver.sty`).

### Task 1.1: Trạng thái Viewport (Viewport State Definition)
Định nghĩa bộ biến trạng thái cục bộ cho Viewport bằng `expl3`:
- **Biên toán học thực tế:** `\l__fastcalc_vp_xmin_fp`, `\l__fastcalc_vp_xmax_fp`, `\l__fastcalc_vp_ymin_fp`, `\l__fastcalc_vp_ymax_fp`.
- **Biên người dùng ép cứng & cờ kiểm soát:** `\l__fastcalc_vp_uxmin_fp`..`uymax_fp` kèm `\l__fastcalc_vp_has_xmin_bool`..`has_ymax_bool` (để không bao giờ ghi đè giá trị người dùng đã chỉ định tường minh).
- **Kích thước vật lý & trạng thái kích hoạt:** `\l__fastcalc_vp_w_fp` (mặc định `8`), `\l__fastcalc_vp_h_fp` (mặc định `6`), `\l__fastcalc_vp_ypad_fp` (mặc định `0.1`), `\l__fastcalc_vp_active_bool`.
- **Hàm reset & chuyển đơn vị:**
  - `\fastcalc_vp_reset:` — khôi phục toàn bộ trạng thái về mặc định sau khi kết thúc một đồ thị, tránh rò rỉ sang hình vẽ tiếp theo.
  - `\__fastcalc_vp_dim_to_cm:nN #1#2` — chuẩn hóa mọi đơn vị TeX (`10cm`, `80mm`, `0.8\linewidth`) sang số thực `cm` bằng `\dim_to_decimal_in_unit:nn`.

### Task 1.2: Thuật toán Dò Biên Đa nguồn (Multi-Source Bounding)
Triển khai quy trình dò biên trên `l3fp`:
- **`\fastcalc_vp_scan_curve:N <payload>`:** Duyệt `curves -> branches -> points`, cập nhật `\l__fastcalc_vp_dxmin_fp`, `dxmax_fp`, `dymin_fp`, `dymax_fp`.
- **`\fastcalc_vp_scan_special_points:N <payload>`:** Quét bổ sung tung độ từ `extrema` và `inflections` (trong giới hạn `|y| <= y_clip`) để đảm bảo đỉnh cực trị nhọn không bị hụt nếu bước lấy mẫu rời rạc bỏ sót.
- **Tại sao xử lý `y_clip` ở mức Toán học ưu việt hơn cắt ở TikZ path?**
  Vì việc cắt `y_clip` kèm nội suy giao điểm tuyến tính ngay tại `Core.Exporter` (`src/fastcalc-exporter.sty`) giúp các nhánh tiến ra tiệm cận đứng chạm đúng biên $\pm y_{\text{clip}}$ và không truyền tọa độ khổng lồ ($10^8$) vào bộ máy PGF (vốn dễ gây lỗi tràn số `Dimension too large` trước khi `\clip` của TikZ kịp có tác dụng).
- **Chống suy biến & Đệm biên (`\fastcalc_vp_finalize:`):**
  - Nếu `rymax - rymin < 1e-12` (hàm hằng), mở rộng $\pm 0.5$ quanh giá trị hằng.
  - Cộng trừ phần đệm `ypad * (rymax - rymin)` vào biên dưới/trên khi người dùng không khóa `ymin`/`ymax`.

### Task 1.3: Hàm Ánh xạ Vật lý (Physical Mapping Functions)
Định nghĩa các hàm ánh xạ khả triển (expandable) trên `l3fp`:
- **`\fastcalc_vp_x_cm:n #1`:** Trả về thập phân `\fp_to_decimal:n { ((#1) - xmin) / max(xmax - xmin, 1e-9) * W }`.
- **`\fastcalc_vp_y_cm:n #1`:** Trả về thập phân `\fp_to_decimal:n { ((#1) - ymin) / max(ymax - ymin, 1e-9) * H }`.
- **Móc nối trong `drivers/fastcalc-tikz-driver.sty`:** Định nghĩa `\__fastcalc_tk_mapx:n` và `\__fastcalc_tk_mapy:n` kiểm tra `\l__fastcalc_vp_active_bool` để rẽ nhánh giữa ánh xạ `cm` và tọa độ thô, bảo toàn 100% tương thích ngược.

---

## 3. Phase 2: Thuật toán Sinh Vạch Chia Tối ưu & Định dạng (Nice Ticks & Formatting)

**Mục tiêu:** Tự động sinh vị trí lưới và nhãn trục chuẩn mực cho cả thang đo thập phân lẫn thang đo lượng giác.

**Tệp chịu trách nhiệm:** `drivers/fastcalc-viewport.code.tex`.

### Task 2.1: Chế độ Thập phân (Heckbert Algorithm)
- **Chữ ký hàm:** `\__fastcalc_vp_nice_axis:nnnNNN {raw_min}{raw_max}{target_ticks}\out_min_fp\out_max_fp\out_step_fp`.
- **Logic trên `l3fp`:**
  1. Tính bước thô $\Delta_{\text{raw}} = (\text{raw\_max} - \text{raw\_min}) / \max(N - 1, 1)$.
  2. Tính $k = \lfloor \ln(\Delta_{\text{raw}}) / \ln(10) + 10^{-12} \rfloor$, đặt $p = 10^k$, và chuẩn hóa tỷ số vào tập $\{1, 2, 2.5, 5, 10\} \times p$.
  3. Làm tròn biên ngoài về bội số của $\Delta$ (nếu không bị user override).
- **Triệt tiêu nhiễu số thực (`\__fastcalc_vp_build_ticks:NNNn`):**
  - Tính chỉ số nguyên đầu và cuối: $i_{\min} = \lceil \text{min}/\Delta - 10^{-9} \rceil$, $i_{\max} = \lfloor \text{max}/\Delta + 10^{-9} \rfloor$.
  - Tính từng vạch bằng phép nhân trực tiếp $t_i = i \cdot \Delta$ (không cộng dồn). Nếu $|t_i| < 10^{-10}$, ép về `0` để không bao giờ in ra `-0` hoặc `1.11e-16`.

### Task 2.2: Chế độ Lượng giác (`ticks=pi` / `x_mode=pi`)
- **Hàm chọn bước (`\__fastcalc_vp_nice_pi_axis:nnnNNN`):** Quy đổi khoảng dữ liệu theo đơn vị $\pi$ và chọn bước chia thuộc $\{\frac{\pi}{4}, \frac{\pi}{2}, \pi, 2\pi, 4\pi\}$.
- **Hàm định dạng nhãn tổng quát (`\__fastcalc_vp_format_pi:nN #1#2`):**
  1. Quy đổi giá trị vạch $t_i$ về tử số nguyên trên mẫu $d = 4$: $n = \text{round}(t_i / (\pi / 4))$.
  2. Tính ước chung lớn nhất $g = \text{int\_gcd:nn} \{ \text{abs}(n) , 4 \}$, rút gọn $p = n / g$ và $q = 4 / g$.
  3. Quy tắc hiển thị:
     - $p = 0 \to \$0\$$
     - $q = 1$: in $\$\pi\$, $\$-\pi\$$ (khi $|p|=1$) hoặc $\$p\pi\$$
     - $q > 1$: in $\$\frac{\pi}{q}\$, $\$-\frac{\pi}{q}\$$ (khi $|p|=1$) hoặc $\$\pm\frac{|p|\pi}{q}\$$ (ví dụ $-\frac{3\pi}{2}$).

---

## 4. Phase 3: Hoàn thiện Lớp Giao diện Một Chạm (`\FastCalcPlot`)

**Mục tiêu:** Cung cấp API 1 lệnh duy nhất, nối khép kín từ khai báo hàm đến hình TikZ hoàn chỉnh.

**Tệp chịu trách nhiệm:** `drivers/fastcalc-tikz-driver.sty`.

### Task 3.1: Khai báo Bộ Tùy chọn (`l3keys`)
Thiết kế `\keys_define:nn { fastcalc / plot }` hỗ trợ:
- **Dữ liệu trực tiếp hoặc payload:** `func`, `range`, `samples`, `y_clip`; hoặc `curves`, `secondary`, `asymptotes`, `points`, `tangents`, `region`, `riemann`.
- **Cấu hình trục & Viewport:** `width`, `height`, `xmin`, `xmax`, `ymin`, `ymax`, `xticks`, `yticks`, `ticks` (hỗ trợ cả alias `x_mode`), `ypad`, `axis style`, `grid`, `xlabel`, `ylabel` (chuyển tiếp qua `unknown` bằng `\keys_set:ne`).
- **Hiển thị & Theme:** `theme` (mặc định `modern_flat`), `title`, `labels`, `zeros`, `inflections`, `tangent dot`.

### Task 3.2: Lắp ráp Pipeline `\FastCalcPlot` (`\fastcalc_plot:n`)
Luồng thực thi tuần tự, cách ly hoàn toàn trạng thái:
1. **Reset & Parse:** Gọi `\fastcalc_vp_reset:`, đặt mặc định plot, phân tích `l3keys`.
2. **Nạp / Tính dữ liệu:** Nếu có `func` và chưa có `curves`, tự động gọi `\fastcalc_get_curve_path:eN`, `\fastcalc_get_special_points:eN`, `\fastcalc_get_asymptotes:eN`.
3. **Auto-Bounding & Nice Ticks:** Quét `curves` (và `points` nếu có) $\to$ gọi `\fastcalc_vp_finalize:`.
4. **Mở môi trường TikZ:** Kiểm tra tên theme qua `\prop_if_in:NVF \g__fastcalc_themes_prop` (fallback `modern_flat` nếu sai), mở `\begin{tikzpicture}[fc theme=<theme>]`.
5. **Vẽ các lớp theo thứ tự Z-order:** Lưới & trục (`\fastcalc_vp_draw_axes:`) $\to$ miền (`region`/`riemann`) $\to$ tiệm cận (`asymptotes`) $\to$ đường cong chính/phụ $\to$ tiếp tuyến $\to$ điểm đặc biệt & nhãn tự tránh đè $\to$ tiêu đề (`title`).
6. **Đóng & Dọn dẹp:** `\end{tikzpicture}` $\to$ `\fastcalc_vp_reset:`.

---

## 5. Kế hoạch Kiểm thử & Nghiệm thu (Test Plan & Definition of Done)

### 5.1. Kiểm thử Chống Méo hình (Aspect Ratio Test)
- Vẽ $y = x^3 - 300x$ trên `range={-20, 20}`, `y_clip=3000` trong khung `width=8cm, height=6cm`.
- **Tiêu chí đạt:** Tọa độ vật lý nằm trọn trong `[0, 8] x [0, 6]`, chấm tròn cực trị (`circle [radius=1.5pt]`) và mũi tên trục giữ nguyên hình dạng đẳng hướng, không bị kéo dẹt.

### 5.2. Kiểm thử An toàn Số học (Numerical Safety Test)
- Kiểm thử hàm có biên độ cực nhỏ ($y = 10^{-6}\sin x$) và biên độ cực lớn ($y = 10^7 x$ hoặc $x^3 - 300x$).
- **Tiêu chí đạt:** Không phát sinh lỗi `! Dimension too large` trên cả 3 engine (`pdftex`, `xetex`, `luatex`); nhãn trục không xuất hiện `-0` hay nhiễu `1e-16`.

### 5.3. Kiểm thử Chế độ Lượng giác (`ticks=pi` / `x_mode=pi`)
- Kiểm thử `\__fastcalc_vp_format_pi:nN` với các giá trị $\pm \frac{\pi}{4}, \pm \frac{\pi}{2}, \pm \frac{3\pi}{2}, \pm \pi, \pm 2\pi, \pm 3\pi$.
- **Tiêu chí đạt:** Nhãn hiển thị đúng dạng phân số rút gọn bằng `\int_gcd:nn`.

### 5.4. Kiểm thử Hồi quy (`l3build`)
- Bổ sung các ca kiểm thử vào `testfiles/test-drivers.lvt` và đồng bộ `testfiles/test-drivers.tlg` qua `l3build save test-drivers`.
- **Definition of Done:**
  1. `l3build check` vượt qua **100%** các bài test trên cả 3 engine (`pdftex`, `xetex`, `luatex`).
  2. `texlua scripts/lint-src.lua` báo `LINT: src/ clean`.
  3. Các ví dụ `example-002_..._v2.tex` và `example-004_..._v2.tex` biên dịch sạch (`EXIT: 0`).
