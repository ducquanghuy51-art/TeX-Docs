# Báo cáo 006 — Đánh giá Chuyên sâu Cơ chế Dựng Trục Tọa độ & Đề xuất Giải pháp Auto-Scaling Viewport (`rev-006`)

- **Mã báo cáo:** `rev-006`
- **Ngày lập:** 2026-11-18
- **Phạm vi phân tích:** Cơ chế dựng khung nhìn (Viewport), dò biên (Auto-Bounding), sinh vạch chia (Nice Ticks) và ánh xạ kích thước vật lý cho `fastcalc-tikz-driver`.
- **Mục tiêu cốt lõi:** Người dùng chỉ cần khai báo `width` (ví dụ `8cm`) và miền khảo sát `range={xmin, xmax}`; toàn bộ phần dò biên $Y$, chia lưới đẹp, định dạng nhãn và chống méo hình được thực thi hoàn toàn trên lõi **LaTeX3 (`l3fp`)**.

---

## Phần 1: Giải phẫu Thực trạng & Các Nỗi đau của Cơ chế Hiện tại (Pain Points)

Khi người dùng tự dựng hệ trục tọa độ và lưới trong `KHỐI 3` bằng các lệnh TikZ thuần (`\draw[fc grid] ...`, `\draw[fc axis] ...`, `scale=...`, `xscale=...`, `yscale=...`) như trong các ví dụ thế hệ đầu (`example-002` v1), 4 vấn đề cấu trúc nghiêm trọng xuất hiện:

### 1.1. Vấn đề 1 — Vi phạm Nguồn Chân lý Duy nhất (SSOT Violation)
Miền khảo sát `range={a, b}` và ngưỡng cắt `y_clip=...` được khai báo tại **Khối 1** (`\FastCalcGetCurvePath`), nhưng khi sang **Khối 3**, người dùng lại phải tự nhập lại các con số biên ấy vào `\draw[fc grid] (xmin, ymin) grid (xmax, ymax)` và hai đường trục `\draw[fc axis]`.
- Khi giáo viên chỉ sửa `range={-2.2, 2.2}` thành `range={-3, 3}` ở Khối 1 mà quên sửa 4 tọa độ lưới/trục ở Khối 3, đường cong bị tràn ra ngoài khung lưới hoặc trục bị hụt ngắn.
- Đây là hệ quả tất yếu của việc thiếu một đối tượng **Viewport State** làm cầu nối giữa dữ liệu toán học và khung dựng hình TikZ.

### 1.2. Vấn đề 2 — Ước lượng Thủ công Biên Tung độ (Manual Y-Bounds)
Lõi `fastCalc` nhận đầu vào `range={xmin, xmax}`, nhưng biên độ theo trục $Oy$ phụ thuộc vào biểu thức $f(x)$ (và các tham số $m$).
- Với mỗi bài toán, người dùng phải tự nhẩm cực đại/cực tiểu hoặc biên dịch thử nhiều lần rồi sửa tay `ymin`, `ymax`.
- Khi thay đổi tham số $m$ (ví dụ $y = x^3 - 3mx$) hoặc thay đổi `range`, biên $Y$ thay đổi rất mạnh khiến lưới cố định trở nên quá chật (đồ thị đâm xuyên ra ngoài) hoặc quá rộng (đồ thị co cụm thành một vạch nhỏ).

### 1.3. Vấn đề 3 — Biến dạng Tỷ lệ Không gian (Aspect Ratio Distortion)
Trong TikZ, tọa độ mặc định có đơn vị `1cm`. Khi đồ thị có độ lệch biên độ lớn giữa hai trục — điển hình như $y = x^3 - 300x$ với $x \in [-20, 20]$ và $y \in [-2000, 2000]$ — nếu vẽ trực tiếp vào TikZ sẽ gặp ngay lỗi **`! Dimension too large`** của TeX (do giới hạn $16383\text{pt} \approx 575\text{cm}$).
Nếu người dùng khắc phục bằng `xscale=0.2, yscale=0.0015` trong `\begin{tikzpicture}[...]`, phép biến đổi affine này áp dụng lên **hệ tọa độ PGF**:
- Tùy vào thứ tự áp dụng hoặc các node/path không dùng `transform shape`, các chấm tròn cực trị, mũi tên trục (`>=Stealth`), nét vẽ dày, và đặc biệt là các trang trí đường cong (`random steps` ở theme `handdrawn_sketch`) dễ bị méo dẹt hoặc sai lệch bước sóng.
- Cách duy nhất để giữ **tính đẳng hướng tuyệt đối** của các nét vẽ TikZ là **không bao giờ thu phóng hệ tọa độ PGF bằng `xscale != yscale`**, mà ánh xạ tọa độ dữ liệu sang đơn vị `cm` trước khi đưa vào TikZ.

### 1.4. Vấn đề 4 — Đặt Vạch chia & Nhãn Lượng giác Thủ công (Tick Placement)
`\draw[... ] (xmin, ymin) grid (xmax, ymax)` của TikZ chỉ kẻ ô vuông đơn vị `step=1cm`.
- Khi biên độ $Y$ lên tới $2000$, lưới `step=1` sinh ra 4000 đường kẻ ngang gây treo hoặc đen đặc trang PDF.
- Khi biên độ nhỏ ($10^{-3}$) hoặc là hàm lượng giác cần chia trục hoành theo bội số $\pi$ ($\pm \frac{\pi}{2}, \pm \pi, \pm \frac{3\pi}{2}$), người dùng buộc phải tự viết vòng lặp `\foreach \x/\lbl in {...}` rất dài dòng và dễ sai lệch vị trí.

---

## Phần 2: Đề xuất Cơ chế Dò Biên Tự động (Auto-Bounding Algorithm)

Khi biết trước `[xmin, xmax]` (từ `range` hoặc khóa `xmin`/`xmax`), thuật toán dò biên tự động xác định `[ymin, ymax]` trên `l3fp` theo 3 bước:

### 2.1. Quét Dữ liệu Đa nguồn (Multi-Source Scanning)
Thay vì chỉ quét một nguồn, bộ dò biên thu thập dữ liệu theo thứ tự ưu tiên:
1. **Điểm mẫu trên đường cong (`CurvePathPayload`):** Duyệt qua mọi `curves -> branches -> points` để tìm $y_{\min}^{\text{data}}, y_{\max}^{\text{data}}$ và $x_{\min}^{\text{data}}, x_{\max}^{\text{data}}$.
2. **Điểm đặc biệt (`SpecialPointsPayload`):** Nếu có gói `SpecialPoints`, bổ sung tung độ của `extrema` và `inflections` vào tập quét để đảm bảo đỉnh cực trị không bao giờ bị mất do bước lấy mẫu rời rạc.
3. **Điểm kỳ dị & Giới hạn cắt (`y_clip`):**
   - Các giá trị `undefined` tại cực (poles) đã được `Core.Exporter` tách nhánh và loại bỏ khỏi `points`.
   - Mọi điểm vượt quá ngưỡng `y_clip` đã được nội suy cắt chính xác tại biên $\pm y_{\text{clip}}$. Nhờ vậy, khi hàm có tiệm cận đứng (ví dụ $y = \frac{2x-1}{x-1}$), `raw_ymax` tự động bị chặn an toàn bởi:
     $$\text{raw\_ymin} = \max(y_{\min}^{\text{data}}, -y_{\text{clip}}), \qquad \text{raw\_ymax} = \min(y_{\max}^{\text{data}}, +y_{\text{clip}})$$

### 2.2. Xử lý Trường hợp Suy biến & Hệ số Đệm (Padding)
- **Trường hợp hàm hằng** ($\text{raw\_ymax} - \text{raw\_ymin} < 10^{-12}$): Tự động mở rộng đối xứng $[\text{raw\_ymin} - 0.5,\; \text{raw\_ymax} + 0.5]$ để tránh chia cho $0$ ở bước ánh xạ.
- **Hệ số đệm `ypad`** (mặc định `0.10`, tức $10\%$):
  $$\Delta y = \text{raw\_ymax} - \text{raw\_ymin}, \qquad y_{\min}' = \text{raw\_ymin} - \text{ypad} \cdot \Delta y, \qquad y_{\max}' = \text{raw\_ymax} + \text{ypad} \cdot \Delta y$$
  Phần đệm này giúp nhãn tọa độ cực trị (`above` / `below`) không bao giờ đụng sát viền canvas.
- **Quyền ghi đè tường minh:** Nếu người dùng chỉ định rõ `ymin` hoặc `ymax`, giá trị do người dùng chọn luôn được ưu tiên giữ nguyên.

---

## Phần 3: Đề xuất Thuật toán Sinh Vạch Chia Tối ưu (Nice Ticks Generation)

Thuật toán dựa trên **Heckbert (1990)**, thực thi hoàn toàn bằng số học dấu phẩy động `l3fp` mà không cần Lua hay công cụ ngoài.

### 3.1. Chế độ Thập phân (Decimal Mode)
Cho khoảng dữ liệu $[a, b]$ và số vạch chia mục tiêu $N$ (mặc định $N = 5$):
1. Tính bước thô: $\Delta_{\text{raw}} = \dfrac{b - a}{\max(N - 1, 1)}$.
2. Tìm bậc độ lớn: $k = \lfloor \log_{10}(\Delta_{\text{raw}}) + 10^{-12} \rfloor$, đặt $p = 10^k$, và chuẩn hóa $m = \Delta_{\text{raw}} / p \in [1, 10)$.
3. Ánh xạ $m$ vào tập số đẹp $\{1, 2, 2.5, 5, 10\}$:
   $$\Delta = \begin{cases} 1 \cdot p & \text{nếu } m < 1.2 \\ 2 \cdot p & \text{nếu } 1.2 \le m < 2.2 \\ 2.5 \cdot p & \text{nếu } 2.2 \le m < 3.5 \\ 5 \cdot p & \text{nếu } 3.5 \le m < 6.5 \\ 10 \cdot p & \text{nếu } m \ge 6.5 \end{cases}$$
4. Làm tròn biên ngoài (nếu không bị người dùng khóa cứng):
   $$\text{nice\_min} = \lfloor a / \Delta + 10^{-9} \rfloor \cdot \Delta, \qquad \text{nice\_max} = \lceil b / \Delta - 10^{-9} \rceil \cdot \Delta$$
5. **Sinh danh sách vạch chia không trôi sai số:** Dùng vòng lặp chỉ số nguyên $i \in \big[\lceil \text{nice\_min}/\Delta - 10^{-9} \rceil,\; \lfloor \text{nice\_max}/\Delta + 10^{-9} \rfloor\big]$ và tính $t_i = i \cdot \Delta$ (thay vì cộng dồn `t += step`). Nếu $|t_i| < 10^{-10}$, ép về `0` để triệt tiêu hoàn toàn lỗi hiển thị `-0` hoặc `1e-16`.

### 3.2. Chế độ Lượng giác (Trig Mode — `ticks=pi` / `x_mode=pi`)
Khi vẽ hàm lượng giác ($\sin, \cos, \tan$), bước chia thập phân $1, 2, 5$ làm mất tính trực quan tại các điểm cực trị và giao điểm trục hoành.
1. Tính bước thô theo đơn vị $\pi$: $r = \dfrac{b - a}{\max(N - 1, 1) \cdot \pi}$.
2. Chuẩn hóa bước chia $\Delta_\pi$ về tập bội số chuẩn của $\pi$: $\big\{\frac{\pi}{4}, \frac{\pi}{2}, \pi, 2\pi, 4\pi\big\}$.
3. **Định dạng nhãn phân số tối giản (`l3int` + `l3fp`):**
   Với mỗi vạch $t_i$, tính tử số nguyên $n = \text{round}\!\left(\frac{t_i}{\pi / 4}\right)$ (hoặc mẫu số chung $d = 4$):
   - Rút gọn phân số $\frac{n}{4}$ bằng $\gcd(|n|, 4)$:
     - Nếu $n = 0 \to 0$
     - Nếu mẫu rút gọn $q = 1$: in $\pm \pi$ (khi $|p| = 1$) hoặc $p\pi$
     - Nếu $q > 1$: in $\pm \dfrac{|p|\pi}{q}$ (lược số $1$ khi $|p| = 1$, ví dụ $-\frac{\pi}{2}$, $\frac{3\pi}{2}$).

---

## Phần 4: Đề xuất Cơ chế Ánh xạ Kích thước Vật lý (Physical Coordinate Transformation)

### 4.1. Công thức Ánh xạ Tuyến tính (Linear Viewport Mapping)
Cho khung nhìn toán học $[x_{\min}, x_{\max}] \times [y_{\min}, y_{\max}]$ và kích thước vật lý mong muốn $W \times H$ (đơn vị `cm`, quy đổi từ mọi đơn vị TeX qua `\dim_to_decimal_in_unit:nn { <dim> } { 1cm }`):
$$\tilde{x}(x) = \frac{x - x_{\min}}{x_{\max} - x_{\min}} \cdot W, \qquad \tilde{y}(y) = \frac{y - y_{\min}}{y_{\max} - y_{\min}} \cdot H$$
Với mọi điểm $(x, y)$ nằm trong viewport, $(\tilde{x}, \tilde{y}) \in [0, W] \times [0, H]$ tính bằng `cm`.

### 4.2. So sánh `l3fp` Mapping vs `\tikzset{x=..., y=...}`

| Tiêu chí kỹ thuật | Phương án A: Ánh xạ bằng `l3fp` (`\fastcalc_vp_x_cm:n`, `\fastcalc_vp_y_cm:n`) | Phương án B: Dùng `\tikzset{x=<dx>cm, y=<dy>cm}` của TikZ |
| :--- | :--- | :--- |
| **Chống lỗi `Dimension too large`** | **Tuyệt đối an toàn.** Tọa độ truyền cho TikZ luôn nằm trong `[0, W] x [0, H]` cm (ví dụ `0..8cm`), bất kể dữ liệu gốc là $10^{-6}$ hay $10^9$. | **Dễ tràn số.** Nếu $y = 2000$ và TikZ dùng toán học fixed-point nội bộ trong một số phép tính path/intersection, nguy cơ vượt $16383\text{pt}$ vẫn tồn tại. |
| **Bảo toàn hình học Marker / Arrow / Decoration** | **Đẳng hướng 100%.** Hệ tọa độ TikZ giữ nguyên `1cm x 1cm`. Chấm tròn `circle [radius=1.5pt]`, mũi tên, và `random steps` không bao giờ biến dạng. | Đòi hỏi phải cô lập cẩn thận `shift` và tránh `transform shape`; dễ phát sinh lỗi khi lồng `scope` hoặc vẽ decoration theo hệ trục không đẳng hướng. |
| **Cắt biên Liang-Barsky** | Thực hiện cắt trong không gian toán học gốc trên `l3fp`, sau đó ánh xạ 2 đầu mút sang `cm`. | Phải cắt trong không gian đã co giãn hoặc tự đổi công thức hệ số góc. |
| **Tốc độ biên dịch** | `l3fp` tính nhanh trên từng tọa độ trước khi đưa vào luồng token TikZ; giữ được `pdftex`/`xetex`/`luatex` đồng nhất. | Nhanh tương đương nhưng kém linh hoạt khi tích hợp `axis style=box/center`. |

**Kết luận kiến trúc:** **Phương án A (ánh xạ trên `l3fp`)** là giải pháp tối ưu nhất cho `fastCalc`, vừa triệt tiêu hoàn toàn `Dimension too large`, vừa đảm bảo hình tròn không bao giờ bị méo dẹt trên mọi tỷ lệ $X/Y$.

---

## Phần 5: API Người dùng Đề xuất & Minh họa Code

### 5.1. Bộ Tham số Cấu hình Trục & Lệnh Một chạm (`\FastCalcPlot`)
Các khóa cốt lõi cho hệ trục và viewport:
- `width=<dim>` (mặc định `8cm`), `height=<dim>` (mặc định `6cm`)
- `xmin=<num>`, `xmax=<num>`, `ymin=<num>`, `ymax=<num>` (tùy chọn ghi đè)
- `xticks=<int>`, `yticks=<int>` (số vạch chia mục tiêu, mặc định `5`)
- `ticks=auto | pi | none` (hoặc `x_mode=pi`)
- `ypad=<float>` (mặc định `0.1`)
- `axis style=center | box`, `grid=true | false`, `xlabel=...`, `ylabel=...`
- `theme=<tên>` (mặc định `modern_flat`)

### 5.2. Minh họa So sánh "Trước" và "Sau" (Ví dụ $y = x^3 - 300x$)

**Trước (Vẽ thủ công — dễ tràn `Dimension too large` hoặc méo hình, ~15 dòng):**
```latex
\FastCalcNewFunction{name=f, expr={x^3 - 300*x}}
\FastCalcGetCurvePath{func=f, range={-20, 20}, samples=80, y_clip=3000}{cp}
\FastCalcGetSpecialPoints{func=f}{sp}
\begin{tikzpicture}[xscale=0.2, yscale=0.0015]
  \draw[help lines, step=10] (-20,-2000) grid (20,2000); % Sai step theo Y!
  \draw[->] (-21,0) -- (21,0) node[right] {$x$};
  \draw[->] (0,-2100) -- (0,2100) node[above] {$y$};
  \FastCalcTikzCurves{cp}{very thick, blue}
  \FastCalcTikzSpecialPoints{sp}{red}
\end{tikzpicture}
```

**Sau (Tự động Auto-Scaling Viewport + Nice Ticks + Physical Mapping — 4 dòng):**
```latex
\FastCalcNewFunction{name=f, expr={x^3 - 300*x}}
\FastCalcPlot{
  func=f, range={-20, 20}, y_clip=3000,
  width=8cm, height=6cm, theme=modern_flat
}
```
Với 4 dòng khai báo trên, `l3fp` tự động: (1) quét ra biên `[-20, 20] x [-2000, 2000]`, (2) thêm đệm `ypad=10%`, (3) chia vạch đẹp `xticks` theo `10` và `yticks` theo `1000`, (4) ánh xạ toàn bộ tọa độ sang khung `8cm x 6cm` đẳng hướng nên đồ thị sắc nét và chấm cực trị tròn tuyệt đối.

---

> **Ghi chú đối chiếu hiện trạng mã nguồn:** Phần lớn kiến trúc đề xuất trong báo cáo này (Viewport Auto-Scanning, Heckbert Nice Ticks, `ticks=pi`, Physical Mapping `cm`, và `\FastCalcPlot`) đã được hiện thực bước đầu trong [fastcalc-viewport.code.tex](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/FuncCompute/drivers/fastcalc-viewport.code.tex) và [fastcalc-tikz-driver.sty](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/FuncCompute/drivers/fastcalc-tikz-driver.sty). Các điểm có thể tinh chỉnh thêm ở vòng lặp kế tiếp là: (a) bổ sung quét cực trị từ `SpecialPointsPayload` vào `\fastcalc_vp_scan_curve:N` khi có cực trị nhọn nằm giữa hai điểm lấy mẫu, và (b) dùng rút gọn $\gcd(|n|, 4)$ tổng quát trong `\__fastcalc_vp_format_pi:nN` cho mọi bội số $\pi$ lớn.
