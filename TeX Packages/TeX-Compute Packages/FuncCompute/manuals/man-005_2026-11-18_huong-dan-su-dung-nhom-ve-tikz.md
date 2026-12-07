# Hướng Dẫn Sử Dụng Chi Tiết Nhóm Lệnh 5: Đồ Họa `TikZ`, Viewport & Theme Engine (`man-005`)

- **Mã tài liệu:** `man-005`
- **Phạm vi:** Nhóm 5 (`5.1` $\to$ `5.5`) — Gói `fastcalc-tikz-driver` (tự động nạp `fastcalc-viewport.code.tex` và `fastcalc-themes.code.tex`)
- **Tài liệu tham chiếu API:** [fastcalc-user-api.md](../api/fastcalc-user-api.md) | [fastcalc-developer-api.md](../api/fastcalc-developer-api.md)
- **Đối tượng:** Giáo viên Toán/Vật lý, tác giả giáo trình và người soạn đề thi muốn tạo đồ thị chuẩn xuất bản chỉ với vài dòng khai báo, không cần viết vòng lặp hay tự canh hệ trục thủ công.

---

## 1. Mục tiêu Bài học (Learning Objectives)

Sau khi hoàn thành tài liệu này, bạn sẽ làm chủ được toàn bộ quy trình trực quan hóa hiện đại của `fastCalc`:

1. **Loại bỏ hoàn toàn tư duy vẽ thủ công:** Không còn tự vẽ mũi tên trục `\draw[->]`, không còn dò dẫm `xscale`/`yscale`, và không bao giờ phải viết vòng lặp `\FastCalcMapRecords` để vẽ tiệm cận hay tiếp tuyến.
2. **Làm chủ Auto-Scaling Viewport:** Biết cách ánh xạ chính xác miền toán học $[x_{\min}, x_{\max}] \times [y_{\min}, y_{\max}]$ vào khung vật lý `width` $\times$ `height` (đơn vị `cm`) với hệ vạch chia đẹp (**Heckbert's Nice Ticks** hoặc chế độ lượng giác `ticks=pi`).
3. **Vẽ đồ thị một chạm với `\FastCalcPlot`:** Tạo ra đồ thị hoàn chỉnh (đường cong, tiệm cận, cực trị, lưới tọa độ, nhãn, chú giải) chỉ trong **4 dòng cấu hình khai báo**.
4. **Áp dụng & tùy biến Theme Engine:** Chuyển đổi tức thì giữa 6 phong cách đồ họa dựng sẵn (`sgk_bw`, `modern_flat`, `cornell_pastel`, `blueprint_dark`, `academic_serif`, `handdrawn_sketch`) hoặc tự định nghĩa bảng màu riêng qua `\FastCalcDefineTheme`.
5. **Phối ghép tầng thấp (Custom Primitives):** Kết hợp `\FastCalcViewportSetup` / `\FastCalcViewportFit` với các lệnh nguyên thủy (`\FastCalcTikzCurves`, `\FastCalcTikzAsymptotes`, `\FastCalcTikzTangents`, `\FastCalcTikzLabelPoints`, `\FastCalcTikzEndpoints`, `\FastCalcTikzProjections`) khi cần trình bày các bài toán chuyên sâu.

---

## 2. Sơ đồ Tư duy (Mental Model)

Kiến trúc đồ họa mới của `fastCalc` tách bạch tuyệt đối **Dữ liệu Toán học**, **Không gian Khung nhìn (Viewport)** và **Thẩm mỹ Hiển thị (Theme Engine)**:

```text
  [1. Khởi tạo & Tính toán]        [2. Viewport Engine]           [3. Theme Engine]           [4. TikZ Output]
  ─────────────────────────        ────────────────────           ─────────────────           ────────────────
  \FastCalcNewFunction             Quét biên dữ liệu              9 Semantic Slots:           Lưới & Trục (Nice Ticks)
  \FastCalcNewPiecewise     ───►   width x height (1cm đẳng hướng) ───► fc canvas, fc grid   ───► Đường cong tách nhánh
  \FastCalcGetCurvePath            Heckbert Nice Ticks / pi       fc axis, fc curve...        Tiệm cận (Liang-Barsky)
  \FastCalcGetAsymptotes           ypad (đệm) & y_clip (nội suy)  6 Theme chuẩn / Custom      Nhãn, Tiếp tuyến, Đầu mút
```

> **Nguyên tắc vàng (Declarative First):**
> - **90% trường hợp:** Hãy dùng trực tiếp **`\FastCalcPlot{...}`** — lệnh này tự động chạy trọn vẹn cả 4 bước trên và tự dọn dẹp trạng thái Viewport khi kết thúc.
> - **10% trường hợp tùy biến sâu:** Dùng **`\FastCalcViewportFit`** (hoặc **`\FastCalcViewportSetup`**) ở ngoài hoặc đầu `tikzpicture`, gọi **`\FastCalcViewportDrawAxes`**, rồi xếp chồng các lệnh Primitive bên trong `tikzpicture` gắn khóa `[fc theme=...]`.

---

## 3. Các Bài Thực Hành (Step-by-Step Recipes)

### Bài học 1: Cuộc Cách Mạng Viewport & Auto-Scaling

#### Tại sao phải từ bỏ `xscale != yscale` của TikZ?
Ở cách làm cũ, khi vẽ hàm có biên độ tung độ lớn (ví dụ $x \in [-2, 2]$ nhưng $y \in [-20, 40]$), người dùng thường ép `[xscale=1.5, yscale=0.1]` trong `tikzpicture`. Hậu quả là:
- Mũi tên trục bị bẹp hoặc kéo dài dị dạng.
- Các điểm tròn (`circle`) biến thành hình elip méo mó.
- Nét vẽ dày không đều theo phương ngang và phương đứng.

**Giải pháp của `fastCalc`:** Hệ tọa độ TikZ luôn giữ **đẳng hướng chuẩn `1cm`**. Động cơ Viewport tự động tính toán phép biến đổi tuyến tính từ tọa độ toán học $(x, y) \in [x_{\min}, x_{\max}] \times [y_{\min}, y_{\max}]$ sang tọa độ vật lý $(X, Y) \in [0, W] \times [0, H]$ (tính bằng `cm`). Bạn chỉ cần chỉ định **`width`** (ví dụ `8cm`) và **`height`** (hoặc để `height=auto` để hệ thống tự suy ra tỷ lệ đẹp trong khoảng $[0.45W, 1.15W]$).

#### Bài thực hành 1.1: Tự động cân khung & chia vạch lượng giác (`ticks=pi`)

- **Đề bài / Tình huống:** Vẽ đồ thị hàm lượng giác $f(x) = 2\sin(2x) + \cos(x)$ trên đoạn $[-\pi, \pi]$ với vạch chia trục hoành hiển thị dưới dạng phân số $\pi$ rút gọn (như $-\pi$, $-\frac{\pi}{2}$, $\frac{\pi}{2}$, $\pi$) và tự động đệm thêm khoảng trống trên/dưới để đồ thị không chạm mép khung.
- **Mã nguồn hoàn chỉnh (MWE):**

```latex
\documentclass[border=6pt]{standalone}
\usepackage[utf8]{inputenc}
\usepackage{fastcalc-tikz-driver}

\begin{document}
\FastCalcSetTheme{academic_serif}

\FastCalcNewFunction{name=trig, expr={2*sin(2*x) + cos(x)}}
\FastCalcPlot{
  func=trig,
  range={-3.14159265, 3.14159265},
  samples=120,
  width=9cm,
  height=5.5cm,
  ticks=pi,
  ypad=0.15,
  xticks=5,
  yticks=5,
  title={Đồ thị $y = 2\sin(2x) + \cos(x)$ trên $[-\pi, \pi]$}
}
\end{document}
```

- **Giải phẫu Mã nguồn:**
  - `\FastCalcSetTheme{academic_serif}`: Thiết lập phong cách học thuật trang nhã cho toàn bộ tài liệu (hoặc có thể truyền thẳng `theme=academic_serif` vào `\FastCalcPlot`).
  - `width=9cm, height=5.5cm`: Quy định kích thước vật lý cố định của khung đồ thị mà **không làm méo** đầu mũi tên hay điểm chấm tròn.
  - `ticks=pi` *(alias `x_mode=pi`)*: Kích hoạt bộ chia vạch lượng giác, tự động chọn bước chia bội số của $\frac{\pi}{4}, \frac{\pi}{2}, \pi$ và rút gọn phân số bằng $\gcd$.
  - `ypad=0.15`: Tự động nới thêm $15\%$ chiều cao ở biên trên và biên dưới so với giá trị $\min/\max$ thực tế của hàm, giúp cực đại/cực tiểu và nhãn tọa độ có không gian thở.

---

### Bài học 2: Sức Mạnh Của Lệnh Một Chạm `\FastCalcPlot` (Best Practice)

Đây là cách tiếp cận chuẩn mực nhất khi làm việc với `fastCalc`: bạn chỉ cần **khai báo ý định** (muốn vẽ hàm nào, trên miền nào, dùng theme gì), toàn bộ việc tìm tiệm cận, nội suy điểm cắt khung `y_clip`, tìm cực trị, chọn hướng neo nhãn tránh đè nét và cân chỉnh trục tọa độ đều diễn ra tự động.

#### Bài thực hành 2.1: Đồ thị hàm phân thức có tiệm cận xiên chỉ với 4 dòng

- **Đề bài / Tình huống:** Khảo sát và vẽ hoàn chỉnh đồ thị hàm số $y = \dfrac{x^2 - x + 1}{x - 1}$ trên $[-3, 5]$, hiển thị đầy đủ tiệm cận đứng $x = 1$, tiệm cận xiên $y = x$, các điểm cực trị kèm nhãn tọa độ, hệ lưới và nền tối chuyên nghiệp.
- **Mã nguồn hoàn chỉnh (MWE):**

```latex
\documentclass[border=6pt]{standalone}
\usepackage[utf8]{inputenc}
\usepackage{fastcalc-tikz-driver}

\begin{document}
\FastCalcNewFunction{name=f, expr={(x^2 - x + 1)/(x - 1)}}

\FastCalcPlot{
  func=f, range={-3, 5}, y_clip=6,
  theme=blueprint_dark, width=8.5cm, height=6.5cm,
  xmin=-3, xmax=5, ymin=-5, ymax=7,
  labels=true, title={$y = \dfrac{x^2 - x + 1}{x - 1}$}
}
\end{document}
```

- **Giải phẫu Mã nguồn:**
  - `func=f, range={-3, 5}, y_clip=6`: Kích hoạt pipeline tự tính của `\FastCalcPlot`. Khi đồ thị tiến ra vô cực tại tiệm cận đứng $x = 1$, cơ chế nội suy biên `y_clip=6` tự động cắt gọn hai nhánh tại đúng độ cao $\pm 6$ mà không nối đường thẳng xuyên qua tiệm cận.
  - `theme=blueprint_dark`: Áp dụng bảng màu bản thiết kế nền xanh đậm (`fc canvas`, `fc grid`, `fc curve primary`, `fc asymptote`, `fc point`, `fc label` đều tự động đồng bộ độ tương phản).
  - `xmin=-3, xmax=5, ymin=-5, ymax=7`: Ghim khung nhìn toán học mong muốn; tiệm cận đứng và tiệm cận xiên được tự động cắt gọn đúng theo hộp biên này bằng thuật toán **Liang-Barsky**.
  - `labels=true`: Tự động gắn nhãn tọa độ cho các điểm cực trị (cực đại đặt `above`, cực tiểu đặt `below`).

#### Bài thực hành 2.2: Vẽ đa đồ thị kèm chú giải & lưới nhiều hình (`\FastCalcPlotSubplots`)

- **Đề bài / Tình huống:** So sánh hai đồ thị $f_1(x) = x^2 - 1$ và $f_2(x) = 2x + 1$ trên cùng một khung (có chú giải góc `north west`), đồng thời đặt cạnh một đồ thị hàm nhiều công thức (`piecewise`) có đầu mút đóng/mở trong bố cục 2 cột.
- **Mã nguồn hoàn chỉnh (MWE):**

```latex
\documentclass[border=6pt]{standalone}
\usepackage[utf8]{inputenc}
\usepackage{fastcalc-tikz-driver}

\begin{document}
\FastCalcSetTheme{modern_flat}

\FastCalcNewFunction{name=f1, expr={x^2 - 1}}
\FastCalcNewFunction{name=f2, expr={2*x + 1}}
\FastCalcNewPiecewise{
  name=pw,
  branches={
    {cond={x < 1}, expr={x^2}},
    {cond={x >= 1}, expr={2 - x}}
  }
}

\FastCalcPlotSubplots[cols=2]{
  {\FastCalcPlot{
    funcs={f1, f2}, range={-2.5, 3.5},
    width=6.5cm, height=5cm,
    legend={north west},
    title={Tương giao hai đồ thị}
  }}
  {\FastCalcPlot{
    func=pw, range={-2, 3.5},
    width=6.5cm, height=5cm,
    endpoints=true,
    title={Hàm nhiều công thức (Đầu mút đóng/mở)}
  }}
}
\end{document}
```

- **Giải phẫu Mã nguồn:**
  - `funcs={f1, f2}`: Tự động gộp biên dữ liệu của cả hai hàm để cân Viewport chung, tự xoay vòng màu theo `fc curve primary` và `fc curve secondary` của theme `modern_flat`.
  - `legend={north west}`: Sinh hộp chú giải tại góc trên-trái theo đúng màu sắc của từng đường cong.
  - `endpoints=true`: Đọc siêu dữ liệu `left_marker`/`right_marker` (`open`/`closed`) từ đối tượng `piecewise` để tự động vẽ chấm tròn đặc tại $x=1$ nhánh phải ($x \ge 1$) và vòng tròn rỗng tại $x=1$ nhánh trái ($x < 1$).

> **Mẹo chọn nhanh 6 Theme chuẩn:**
> - `sgk_bw`: Đen trắng chuẩn in ấn sách giáo khoa / đề thi photo.
> - `modern_flat`: Sắc nét, phẳng hiện đại (mặc định).
> - `cornell_pastel`: Dịu mắt, phù hợp slide bài giảng.
> - `blueprint_dark`: Nền xanh đậm kỹ thuật, nổi bật khi trình chiếu.
> - `academic_serif`: Tông màu trầm ấm kiểu tạp chí khoa học.
> - `handdrawn_sketch`: Phong cách phác thảo tay mềm mại.

---

### Bài học 3: Vẽ Tùy Biến (Custom Drawing) Với Các Lệnh Primitive Mới

Khi bạn cần kiểm soát chính xác thứ tự xếp lớp (ví dụ: vẽ thêm tiếp tuyến tại một điểm cụ thể, đường gióng cực trị chuẩn SGK, hoặc tùy chỉnh màu sắc từng thành phần riêng lẻ), hãy kết hợp **Viewport Primitives** với **Geometric Helpers** bên trong `tikzpicture`.

#### Bài thực hành 3.1: Phối hợp Viewport + Tiệm cận + Tiếp tuyến + Đường gióng & Nhãn điểm

- **Đề bài / Tình huống:** Vẽ đồ thị hàm bậc ba $f(x) = x^3 - 3x + 1$ trên $[-2.5, 2.5]$ theo phong cách tự định nghĩa (`my_exam`), kèm đường gióng vuông góc từ các điểm cực trị xuống hai trục, tiếp tuyến tại $x_0 = 2$ (có chấm tiếp điểm), và nhãn tọa độ cực trị.
- **Mã nguồn hoàn chỉnh (MWE):**

```latex
\documentclass[border=6pt]{standalone}
\usepackage[utf8]{inputenc}
\usepackage{fastcalc-tikz-driver}

\begin{document}
% 1. Định nghĩa Theme tùy chỉnh dựa trên Semantic Slots
\FastCalcDefineTheme{my_exam}{
  grid = {dotted, gray!35},
  axis = {->, >=stealth, thick, black},
  curve primary = {very thick, blue!75!black},
  curve secondary = {thick, dashed, orange!85!black},
  point = {red!80!black},
  label = {font=\scriptsize, black}
}

% 2. Tính toán trước các gói dữ liệu toán học
\FastCalcNewFunction{name=g, expr={x^3 - 3*x + 1}}
\FastCalcGetCurvePath{func=g, range={-2.5, 2.5}, samples=100, y_clip=12}{cp}
\FastCalcGetSpecialPoints{func=g, range={-2.5, 2.5}}{sp}
\FastCalcGetTangents{func=g, at=2}{tg}

% 3. Khớp Viewport tự động từ CurvePath & vẽ từng lớp
\FastCalcViewportFit{cp}[width=8.5cm, height=6.5cm, ypad=0.1, xticks=6, yticks=6]

\begin{tikzpicture}[fc theme=my_exam]
  \FastCalcViewportDrawAxes
  \FastCalcTikzProjections{sp}{dashed, gray!70}
  \FastCalcTikzCurves{cp}{fc curve primary}
  \FastCalcTikzTangents{tg}[dot=true]{fc curve secondary}
  \FastCalcTikzSpecialPoints{sp}{fc point}
  \FastCalcTikzLabelPoints{sp}[extrema=true, zeros=false]{fc label}
\end{tikzpicture}
\end{document}
```

- **Giải phẫu Mã nguồn:**
  - `\FastCalcDefineTheme{my_exam}{...}`: Đăng ký bộ phong cách riêng, chỉ cần ghi đè các semantic slots cần thay đổi (`grid`, `curve primary`, `curve secondary`, `point`, `label`), các slot còn lại kế thừa mặc định.
  - `\FastCalcViewportFit{cp}[...]`: Đọc biên thực tế của đường cong `cp`, tính trước hệ số quy đổi `cm` và danh sách Nice Ticks trước khi mở `tikzpicture`.
  - `[fc theme=my_exam]`: Áp dụng theme ngay trên phạm vi của `tikzpicture` này.
  - `\FastCalcViewportDrawAxes`: Vẽ lưới `fc grid`, trục `fc axis` và nhãn số trục `fc label` theo Viewport vừa khớp.
  - `\FastCalcTikzProjections{sp}{...}`: Vẽ đường gióng nét đứt vuông góc từ cực đại $(-1, 3)$ và cực tiểu $(1, -1)$ xuống hai trục tọa độ — không cần đọc từng tọa độ ra nữa.
  - `\FastCalcTikzTangents{tg}[dot=true]{fc curve secondary}`: Tự động cắt đoạn thẳng tiếp tuyến vừa khít khung Viewport hiện hành và chấm tròn tại tiếp điểm $(2, 3)$ nhờ `dot=true`.
  - `\FastCalcTikzLabelPoints{sp}[extrema=true, zeros=false]{fc label}`: Tự động đặt nhãn tọa độ `(-1, 3)` lên trên (`above`) và `(1, -1)` xuống dưới (`below`) để tránh cắt ngang đường cong.

#### Bài thực hành 3.2: Tích hợp `Asymptotes` cắt khung Liang-Barsky (khi không dùng `\FastCalcPlot`)

- **Đề bài / Tình huống:** Vẽ đồ thị hàm phân thức $h(x) = \dfrac{2x - 1}{x + 1}$ cùng tiệm cận đứng và tiệm cận ngang bằng các lệnh Primitive, tận dụng cắt khung tự động Liang-Barsky và hệ thống theme `cornell_pastel`.
- **Mã nguồn hoàn chỉnh (MWE):**

```latex
\documentclass[border=6pt]{standalone}
\usepackage[utf8]{inputenc}
\usepackage{fastcalc-tikz-driver}

\begin{document}
\FastCalcNewFunction{name=h, expr={(2*x - 1)/(x + 1)}}
\FastCalcGetCurvePath{func=h, range={-4.5, 2.5}, samples=120, y_clip=6}{cp_h}
\FastCalcGetAsymptotes{func=h}{as_h}
\FastCalcGetSpecialPoints{func=h, range={-4.5, 2.5}}{sp_h}

\FastCalcViewportSetup{
  width=8cm, height=6cm,
  xmin=-4.5, xmax=2.5, ymin=-4, ymax=7,
  xticks=7, yticks=6
}

\begin{tikzpicture}[fc theme=cornell_pastel]
  \FastCalcViewportDrawAxes
  \FastCalcTikzAsymptotes{as_h}{fc asymptote}
  \FastCalcTikzCurves{cp_h}{fc curve primary}
  \FastCalcTikzSpecialPoints{sp_h}{fc point}
  \FastCalcTikzLabelPoints{sp_h}[zeros=true, extrema=false]{fc label}
\end{tikzpicture}
\end{document}
```

- **Giải phẫu Mã nguồn:**
  - `\FastCalcViewportSetup{...}`: Dùng khi bạn muốn **ấn định trước** khung nhìn cố định `[-4.5, 2.5] x [-4, 7]` thay vì quét tự động bằng `Fit`.
  - `\FastCalcTikzAsymptotes{as_h}{fc asymptote}`: Tự động kế thừa khung Viewport đang bật (`xmin=-4.5, xmax=2.5, ymin=-4, ymax=7`) và cắt gọn các đường tiệm cận ($x = -1$, $y = 2$) bằng thuật toán **Liang-Barsky** rồi vẽ theo slot `fc asymptote`.

> **Lưu ý về các lệnh Primitive khác:** Đối với bài toán tô miền tích phân (`\FastCalcTikzRegion`), ô chữ nhật/hình thang Riemann (`\FastCalcTikzRiemann`) và trường hướng phương trình vi phân (`\FastCalcTikzODE`), bạn cũng đặt chúng bên trong `tikzpicture` sau `\FastCalcViewportDrawAxes` để hưởng trọn vẹn phép ánh xạ tọa độ của Viewport (xem chi tiết tại `man-003`).

---

## 4. Cẩm nang Xử lý Lỗi (Troubleshooting)

| Triệu chứng / Lỗi thường gặp | Nguyên nhân gốc rễ | Cách khắc phục chuẩn |
| :--- | :--- | :--- |
| **Đồ thị hàm phân thức bị nén dẹt thành một đường ngang sát trục $Ox$** | Khi gọi `\FastCalcViewportFit{cp}` hoặc `\FastCalcPlot`, `y_clip` đặt quá lớn (mặc định `100` ở `GetCurvePath`) khiến một điểm gần tiệm cận vọt lên $y = 95$, kéo khung $Y$ giãn ra $[-100, 100]$. | Luôn đặt `y_clip` hợp lý (ví dụ `y_clip=6` hoặc `8`) trong `\FastCalcPlot` / `\FastCalcGetCurvePath`, hoặc ấn định `ymin=..., ymax=...`. |
| **Cực đại / cực tiểu hoặc nhãn tọa độ bị cắt cụt ở mép trên/dưới** | Đặt `ypad=0` khi auto-scale làm giá trị $\max/\min$ chạm sát viền khung. | Giữ `ypad=0.1` (mặc định) hoặc tăng lên `ypad=0.15` để tạo khoảng đệm $10\%\text{--}15\%$. |
| **Lỗi biên dịch hoặc không thấy nét vẽ khi gọi `\FastCalcTikzCurves`, `\FastCalcTikzAsymptotes`, `\FastCalcViewportDrawAxes`** | Gọi các lệnh Primitive ở bên ngoài môi trường `\begin{tikzpicture} ... \end{tikzpicture}`, hoặc ngược lại bọc `\FastCalcPlot` bên trong một `tikzpicture` khác. | Mọi lệnh Primitive & `\FastCalcViewportDrawAxes` phải nằm **trong** `tikzpicture`. Riêng `\FastCalcPlot` và `\FastCalcPlotSubplots` tự mở `tikzpicture` nên phải đặt **ngoài** `tikzpicture`. |
| **Chấm tròn cực trị bị méo thành hình bầu dục, mũi tên trục bị dẹt** | Người dùng truyền thủ công `[xscale=..., yscale=...]` của TikZ vào `tikzpicture`. | **Xóa bỏ** `xscale`/`yscale`. Chỉ truyền `width=<kích thước>` và `height=<kích thước>` vào `\FastCalcPlot` hoặc `\FastCalcViewportSetup`/`Fit`. |
| **Cảnh báo `Unknown theme` và đồ thị tự chuyển sang màu xanh phẳng** | Viết sai tên theme trong `theme=...`, `fc theme=...` hoặc `\FastCalcSetTheme{...}`. | Kiểm tra lại chính tả 6 theme chuẩn (`sgk_bw`, `modern_flat`, `cornell_pastel`, `blueprint_dark`, `academic_serif`, `handdrawn_sketch`) hoặc đảm bảo đã gọi `\FastCalcDefineTheme` trước khi dùng. |
| **Hàm $\sin(x), \cos(x)$ báo lỗi thiếu miền hoặc không hiện điểm đặc biệt** | Hàm tuần hoàn có vô số nghiệm/cực trị nên `fastCalc` yêu cầu khoảng khảo sát hữu hạn. | Luôn truyền `range={a, b}` (ví dụ `range={-3.14159, 3.14159}`) và bật `ticks=pi` để trục hoành chia theo bội số $\pi$. |
