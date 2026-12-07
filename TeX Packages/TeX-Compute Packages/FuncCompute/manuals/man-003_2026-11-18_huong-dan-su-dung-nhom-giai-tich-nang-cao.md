# Hướng Dẫn Sử Dụng Chi Tiết Nhóm Lệnh 3: Ứng Dụng Giải Tích & Trực Quan Hóa Tích Phân (`man-003`)

- **Mã tài liệu:** `man-003`
- **Phạm vi:** Nhóm 3 (`3.1` $\to$ `3.5`) — Tích phân hình phẳng, Khối tròn xoay, Độ dài cung, Tham số, Conic, Riemann, ODE/RK4, Pháp tuyến, Diện tích mặt tròn xoay & Trọng tâm
- **Tài liệu tham chiếu API:** [fastcalc-user-api.md](../api/fastcalc-user-api.md) | [fastcalc-developer-api.md](../api/fastcalc-developer-api.md)
- **Đối tượng:** Giáo viên và tác giả giáo trình Giải tích 12 / Giải tích Đại học cần tính toán và minh họa ngay miền diện tích, tổng Riemann, phương trình vi phân trên nền Viewport & Theme Engine.

---

## 1. Mục tiêu Bài học (Learning Objectives)

Sau khi hoàn thành tài liệu này, bạn sẽ làm chủ được:

1. **Bài toán Tích phân & Tô miền tự động:** Tính diện tích hình phẳng (`\FastCalcGetArea`) và vẽ trực tiếp bằng `\FastCalcPlot{region=...}` hoặc kết hợp `\FastCalcViewportFit` + `\FastCalcTikzRegion` (tự động tách nhiều miền con khi hai đường cong cắt nhau).
2. **Xấp xỉ Riemann & Đa thức Taylor:** Minh họa các ô hình chữ nhật/hình thang (`\FastCalcGetRiemann` $\to$ `\FastCalcTikzRiemann`) với tỷ lệ khung hình chuẩn `width` $\times$ `height` không bị méo.
3. **Phương trình Vi phân (Euler & RK4):** Giải số bằng `\FastCalcGetODE` hoặc `\FastCalcGetODERungeKutta` và vẽ ngay trường hướng + đường nghiệm qua `\FastCalcTikzODE`.
4. **Ứng dụng hình học & tham số nâng cao:** Biện luận nghiệm theo tham số $m$ (`\FastCalcGetParametricAnalysis`, `\FastCalcGetParamCondition`), khảo sát Conic, tính pháp tuyến, trọng tâm miền phẳng và diện tích mặt tròn xoay.

---

## 2. Sơ đồ Tư duy (Mental Model)

Dữ liệu giải tích nâng cao đi theo luồng hai nhánh song song: **Trích xuất số liệu** (để in đáp số) và **Đẩy thẳng vào Viewport/Theme** (để vẽ hình):

```text
                        ┌──► \FastCalcGet{id}{area} / \FastCalcGetFP{...}  (In đáp số)
  \FastCalcGetArea ─────┤
  \FastCalcGetRiemann ──┼──► \FastCalcPlot{funcs=..., region=ar, theme=...} (Vẽ 1 chạm)
  \FastCalcGetODE ──────┤
                        └──► \FastCalcViewportFit + \FastCalcTikzRegion / Riemann / ODE (Tùy biến)
```

---

## 3. Các Bài Thực Hành (Step-by-Step Recipes)

### Bài học 1: Tích Phân Diện Tích & Tô Miền (`\FastCalcTikzRegion`)

#### Bài thực hành 1.1: Diện tích hình phẳng giới hạn bởi hai đường cong cắt nhau

- **Đề bài / Tình huống:** Tính diện tích hình phẳng giới hạn bởi $f(x) = x^2$ và $g(x) = x + 2$ trên $[-1.5, 2.5]$, sau đó vẽ hai đồ thị và tô bóng phần miền khép kín bằng `\FastCalcPlot` với theme `modern_flat`.
- **Mã nguồn hoàn chỉnh (MWE):**

```latex
\documentclass[border=6pt]{standalone}
\usepackage[utf8]{inputenc}
\usepackage{fastcalc-tikz-driver}

\begin{document}
\FastCalcNewFunction{name=f, expr={x^2}}
\FastCalcNewFunction{name=g, expr={x + 2}}

% Tính diện tích & tọa độ các miền khép kín
\FastCalcGetArea{upper=g, lower=f, from=-1, to=2}{ar}

\begin{minipage}{9cm}
Diện tích hình phẳng trên $[-1; 2]$ là: $S = \FastCalcGet{ar}{area}$ (đvdt).

\medskip
\FastCalcPlot{
  funcs={f, g},
  region=ar,
  range={-1.8, 2.8},
  theme=modern_flat,
  width=8cm, height=5.5cm,
  legend={north west},
  title={Miền hình phẳng giữa $y = x^2$ và $y = x + 2$}
}
\end{minipage}
\end{document}
```

- **Giải phẫu Mã nguồn:**
  - `\FastCalcGetArea{upper=g, lower=f, from=-1, to=2}{ar}`: Tính giá trị tích phân $\int_{-1}^{2} |g(x) - f(x)|\,dx$ (lưu ở trường `area`) đồng thời tạo sẵn đa giác khép kín `regions`.
  - `region=ar` trong `\FastCalcPlot`: Tự động tô màu miền `ar` bằng slot `fc region` của theme `modern_flat` nằm **bên dưới** lớp đường cong để không che nét vẽ.

---

### Bài học 2: Tổng Riemann & Xấp Xỉ Tích Phân (`\FastCalcTikzRiemann`)

#### Bài thực hành 2.1: Vẽ 8 ô hình thang xấp xỉ $\int_{0}^{2} (x^2 + 1)\,dx$ trên nền Viewport

- **Đề bài / Tình huống:** Tính tổng Riemann theo phương pháp hình thang (`trapezoid`) với $n = 8$ trên $[0, 2]$ cho $f(x) = x^2 + 1$, in giá trị xấp xỉ và vẽ các hình thang trên Viewport với theme `cornell_pastel`.
- **Mã nguồn hoàn chỉnh (MWE):**

```latex
\documentclass[border=6pt]{standalone}
\usepackage[utf8]{inputenc}
\usepackage{fastcalc-tikz-driver}

\begin{document}
\FastCalcNewFunction{name=f, expr={x^2 + 1}}
\FastCalcGetCurvePath{func=f, range={-0.3, 2.3}, samples=80}{cp}
\FastCalcGetRiemann{func=f, from=0, to=2, n=8, method=trapezoid}{riem}

\begin{minipage}{9cm}
Tổng Riemann (hình thang, $n=8$): $\approx \FastCalcGet{riem}{sum}$.

\medskip
\FastCalcViewportFit{cp}[width=8cm, height=5.5cm, ypad=0.12]
\begin{tikzpicture}[fc theme=cornell_pastel]
  \FastCalcViewportDrawAxes
  \FastCalcTikzRiemann{riem}{fc region, draw=orange!80!black}
  \FastCalcTikzCurves{cp}{fc curve primary}
\end{tikzpicture}
\end{minipage}
\end{document}
```

- **Giải phẫu Mã nguồn:**
  - `method=trapezoid`: Hỗ trợ 4 chế độ `left`, `right`, `midpoint`, `trapezoid`.
  - `\FastCalcViewportFit{cp}[...]` + `[fc theme=cornell_pastel]`: Đảm bảo các ô hình thang và đường cong khớp chính xác tuyệt đối trên hệ tọa độ `1cm` đẳng hướng.

---

### Bài học 3: Phương Trình Vi Phân (Trường Hướng & Nghiệm Euler/RK4)

#### Bài thực hành 3.1: Vẽ trường hướng & đường cong nghiệm cho $y' = x - y$

- **Đề bài / Tình huống:** Giải bài toán giá trị ban đầu $y' = x - y$, $y(0) = 1$ trên $[0, 3]$, vẽ lưới trường hướng tiếp tuyến và đường nghiệm bằng `\FastCalcTikzODE` trong theme `blueprint_dark`.
- **Mã nguồn hoàn chỉnh (MWE):**

```latex
\documentclass[border=6pt]{standalone}
\usepackage[utf8]{inputenc}
\usepackage{fastcalc-tikz-driver}

\begin{document}
\FastCalcNewFunction{name=rhs, expr={x - y}}
\FastCalcGetODE{
  func=rhs, x0=0, y0=1,
  step=0.1, steps=30,
  range={0, 3},
  field={-1, 3, 12, 10}
}{ode1}

% Tính thêm giá trị chính xác cao bằng Runge-Kutta bậc 4
\FastCalcGetODERungeKutta{rhs={x - y}, x0=0, y0=1, to=3, steps=30}{rk4}

\begin{minipage}{9cm}
Giá trị cuối $y(3)$ theo RK4: $\FastCalcGet{rk4}{y_end}$.

\medskip
\FastCalcViewportSetup{
  width=8cm, height=5.5cm,
  xmin=-0.2, xmax=3.2, ymin=-1, ymax=3,
  xticks=6, yticks=5
}
\begin{tikzpicture}[fc theme=blueprint_dark]
  \FastCalcViewportDrawAxes
  \FastCalcTikzODE{ode1}{fc curve primary}{fc asymptote}
\end{tikzpicture}
\end{minipage}
\end{document}
```

- **Giải phẫu Mã nguồn:**
  - `field={-1, 3, 12, 10}`: Sinh lưới trường hướng $12 \times 10$ trong khoảng $y \in [-1, 3]$.
  - `\FastCalcGetODERungeKutta`: Cho sai số $O(h^4)$ vượt trội so với Euler bậc 1 khi cần trích xuất giá trị số `y_end` chính xác cao.
  - `\FastCalcTikzODE{ode1}{fc curve primary}{fc asymptote}`: Gắn trực tiếp hai semantic slots của theme `blueprint_dark` cho đường nghiệm và lưới trường hướng.

---

## 4. Cẩm nang Xử lý Lỗi (Troubleshooting)

| Triệu chứng / Lỗi thường gặp | Nguyên nhân gốc rễ | Cách khắc phục chuẩn |
| :--- | :--- | :--- |
| **Vẽ miền `\FastCalcTikzRegion` bị lệch khỏi đường cong `\FastCalcTikzCurves`** | Quên gọi `\FastCalcViewportFit` hoặc gọi `Setup` với khung khác sau khi vẽ một phần. | Đặt `\FastCalcViewportFit` / `\FastCalcViewportSetup` **trước** `\begin{tikzpicture}`, giữ nguyên trong suốt hình vẽ đó. |
| **Không tìm thấy nghiệm tham số trong `\FastCalcGetParametricAnalysis`** | Không chỉ định `range` hoặc viết nhầm tên biến tham số. | Đảm bảo hàm đã khai báo `params={m=...}` và truyền `range={a, b}` đủ rộng. |
| **Nghiệm Euler bị trôi xa nghiệm đúng khi bước nhảy `step` lớn** | Phương pháp Euler bậc 1 tích lũy sai số $O(h)$. | Giảm `step` (tăng `steps`), hoặc dùng `\FastCalcGetODERungeKutta` khi cần tính chính xác cao. |
| **Gọi `\FastCalcGetSurfaceArea` / `\FastCalcGetCentroid` báo hàm âm** | Công thức diện tích mặt tròn xoay giả sử $f(x) \ge 0$ trên $[a, b]$. | Kiểm tra dấu của $f(x)$ trên $[a, b]$ hoặc lấy trị tuyệt đối qua `\FastCalcNewTransform{..., op=abs}`. |
