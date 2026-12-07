# Hướng Dẫn Sử Dụng Chi Tiết Nhóm Lệnh 2: Khảo Sát Hàm Số & Giải Tích Cơ Bản (`man-002`)

- **Mã tài liệu:** `man-002`
- **Phạm vi:** Nhóm 2 (`2.1` $\to$ `2.5`) — Tập xác định, Tiệm cận, Điểm đặc biệt, Bảng biến thiên, Tiếp tuyến, Cực trị, Giới hạn, Liên tục, Khả vi, Độ cong & Giao 2 đồ thị
- **Tài liệu tham chiếu API:** [fastcalc-user-api.md](../api/fastcalc-user-api.md) | [fastcalc-developer-api.md](../api/fastcalc-developer-api.md)
- **Đối tượng:** Giáo viên và tác giả đề thi Toán THPT/Đại học muốn thực hiện trọn vẹn quy trình khảo sát hàm số tự động và trực quan hóa ngay kết quả.

---

## 1. Mục tiêu Bài học (Learning Objectives)

Sau khi hoàn thành tài liệu này, bạn sẽ thành thạo:

1. **Khảo sát giải tích tự động:** Tìm tập xác định (`\FastCalcGetDomain`), tiệm cận (`\FastCalcGetAsymptotes`), điểm đặc biệt (`\FastCalcGetSpecialPoints`) và GTLN/GTNN trên đoạn (`\FastCalcGetOptimum`).
2. **Phân tích nâng cao cho hàm sơ cấp & `piecewise`:** Tính giới hạn một phía/vô cực (`\FastCalcGetLimit`), kiểm tra tính liên tục (`\FastCalcGetContinuity`) và tính khả vi (`\FastCalcGetDifferentiability`), xét tính chẵn/lẻ/tuần hoàn (`\FastCalcGetSymmetry`) và tìm giao điểm 2 đồ thị (`\FastCalcGetCurveIntersections`).
3. **Kết nối thẳng sang Đồ thị & Bảng biến thiên:** Đẩy dữ liệu khảo sát trực tiếp vào `\FastCalcPlot` (với Viewport & Theme Engine) và `\FastCalcTkzTab` mà không phải vẽ hay nhập tay lại bất kỳ tọa độ nào.

---

## 2. Sơ đồ Tư duy (Mental Model)

Thay vì tự tính tay rồi gõ lại con số vào TikZ hay `tkz-tab`, `fastCalc` vận hành theo mô hình **Tính toán $\to$ Gói kết quả (`<id>`) $\to$ Trực quan hóa khai báo**:

```text
                        ┌──► \FastCalcGetVariationTable ──► \FastCalcTkzTab{vt}
                        │
  \FastCalcNewFunction ─┼──► \FastCalcGetAsymptotes / Tangents / SpecialPoints
                        │         │
                        │         ▼ (Tự động hoặc truyền payload vào)
                        └──► \FastCalcPlot{func=..., theme=..., ...}
```

> **Lưu ý quan trọng:** Không dùng `\FastCalcMapRecords` để vẽ tiệm cận hay tiếp tuyến thủ công! Hãy truyền thẳng `asymptotes=<id>` hoặc `tangents=<id>` vào `\FastCalcPlot`, hoặc dùng `\FastCalcTikzAsymptotes` / `\FastCalcTikzTangents` trong `tikzpicture`.

---

## 3. Các Bài Thực Hành (Step-by-Step Recipes)

### Bài học 1: Khảo sát Toàn diện Hàm Phân Thức (Số liệu + BBT + Đồ thị)

#### Bài thực hành 1.1: Quy trình 3 trong 1 cho hàm $y = \dfrac{x^2 - 2x + 2}{x - 1}$

- **Đề bài / Tình huống:** Khảo sát hàm số $y = \dfrac{x^2 - 2x + 2}{x - 1}$: lấy tập xác định, phương trình các đường tiệm cận, cực trị, xuất Bảng biến thiên tự động và vẽ đồ thị chuẩn Theme `modern_flat`.
- **Mã nguồn hoàn chỉnh (MWE):**

```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastcalc-tikz-driver}
\usepackage{fastcalc-tkztab-driver}

\begin{document}
\FastCalcSetTheme{modern_flat}

% 1. Khai báo hàm số
\FastCalcNewFunction{name=f, expr={(x^2 - 2*x + 2)/(x - 1)}}

% 2. Tính toán các gói khảo sát
\FastCalcGetDomain{func=f}{dom}
\FastCalcGetAsymptotes{func=f}{as}
\FastCalcGetOptimum{func=f, range={1.5, 4}, closed=true}{opt}
\FastCalcGetVariationTable{func=f}{vt}

\noindent\textbf{Tập xác định:} $\FastCalcGet{dom}{domain_tex}$. \\
\textbf{GTLN trên $[1.5; 4]$:} $\FastCalcGet{opt}{max_val}$ tại $x = \FastCalcGet{opt}{max_x}$.

\begin{center}
  \FastCalcTkzTab{vt}
\end{center}

\begin{center}
  \FastCalcPlot{
    func=f, range={-2, 4}, y_clip=7,
    theme=modern_flat, width=8.5cm, height=6cm,
    xmin=-2, xmax=4, ymin=-4, ymax=7,
    labels=true, projections=true,
    title={Đồ thị $y = \dfrac{x^2 - 2x + 2}{x - 1}$}
  }
\end{center}
\end{document}
```

- **Giải phẫu Mã nguồn:**
  - `\FastCalcGetDomain{func=f}{dom}` & `\FastCalcGet{dom}{domain_tex}`: Tự động xuất chuỗi LaTeX tập xác định $\mathbb{R} \setminus \{1\}$.
  - `\FastCalcTkzTab{vt}`: Nhận trực tiếp `<id>` từ `\FastCalcGetVariationTable` và dựng toàn bộ bảng $x$, $y'$, $y$ với dấu và mũi tên chuẩn SGK.
  - `\FastCalcPlot{func=f, ..., projections=true}`: Tự động lấy tiệm cận đứng, tiệm cận xiên, cực trị, đường gióng cực trị và vẽ trong Viewport đẳng hướng `8.5cm x 6cm`.

---

### Bài học 2: Tiếp Tuyến, Tương Giao & Điểm Đặc Biệt

#### Bài thực hành 2.1: Tìm tiếp tuyến đi qua điểm & vẽ ngay bằng `\FastCalcPlot`

- **Đề bài / Tình huống:** Cho đồ thị $(C): y = x^3 - 3x$. Tìm tất cả tiếp tuyến của $(C)$ đi qua điểm $A(0; 2)$ trong khoảng $[-2.5, 2.5]$, in số lượng tiếp tuyến tìm được và vẽ cả $(C)$ lẫn các tiếp tuyến đó.
- **Mã nguồn hoàn chỉnh (MWE):**

```latex
\documentclass[border=6pt]{standalone}
\usepackage[utf8]{inputenc}
\usepackage{fastcalc-tikz-driver}

\begin{document}
\FastCalcNewFunction{name=c, expr={x^3 - 3*x}}
\FastCalcGetTangents{func=c, through={0, 2}, range={-2.5, 2.5}}{tg}

\begin{minipage}{10cm}
Số tiếp tuyến đi qua $A(0; 2)$ tìm được: \FastCalcGet{tg}{count}.

\medskip
\FastCalcPlot{
  func=c, range={-2.5, 2.5},
  tangents=tg, tangent dot=true,
  theme=academic_serif,
  width=8cm, height=5.8cm,
  labels=true,
  title={Tiếp tuyến của $y = x^3 - 3x$ đi qua $A(0; 2)$}
}
\end{minipage}
\end{document}
```

- **Giải phẫu Mã nguồn:**
  - `\FastCalcGetTangents{func=c, through={0, 2}, range={-2.5, 2.5}}{tg}`: Giải phương trình tiếp tuyến đi qua điểm cho trước trên khoảng `range`.
  - `tangents=tg, tangent dot=true`: Chuyển thẳng payload `tg` vào `\FastCalcPlot`; đường tiếp tuyến được cắt gọn theo khung Viewport bằng thuật toán Liang-Barsky và tự động chấm tiếp điểm.

---

### Bài học 3: Giới Hạn, Liên Tục, Khả Vi & Giao 2 Đồ Thị (`2.5`)

#### Bài thực hành 3.1: Kiểm tra liên tục & khả vi của hàm nhiều công thức

- **Đề bài / Tình huống:** Xét hàm số $p(x) = \begin{cases} x^2 & \text{khi } x < 1 \\ 2x - 1 & \text{khi } x \ge 1 \end{cases}$. Hãy tính giới hạn trái/phải tại $x = 1$, kiểm tra tính liên tục và khả vi tại điểm nối, đồng thời tìm giao điểm của $p(x)$ với đường thẳng $d(x) = x + 1$ trên $[-2, 3]$.
- **Mã nguồn hoàn chỉnh (MWE):**

```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastcalc-tikz-driver}

\begin{document}
\FastCalcNewPiecewise{
  name=p,
  branches={
    {cond={x < 1}, expr={x^2}},
    {cond={x >= 1}, expr={2*x - 1}}
  }
}
\FastCalcNewFunction{name=d, expr={x + 1}}

\FastCalcGetLimit{func=p, at=1, dir=-}{limL}
\FastCalcGetContinuity{func=p}{cont}
\FastCalcGetDifferentiability{func=p}{diff}
\FastCalcGetCurveIntersections{f1=p, f2=d, range={-2, 3}}{inter}

\noindent Giới hạn trái tại $1$: $\FastCalcGet{limL}{value}$ \\
Liên tục tại mọi điểm nối: \FastCalcGet{cont}{is_continuous} \\
Khả vi tại mọi điểm nối: \FastCalcGet{diff}{is_differentiable} \\
Số giao điểm của $p(x)$ và $d(x)$: \FastCalcCountRecords{inter}{points}

\begin{center}
  \FastCalcPlot{
    funcs={p, d}, range={-2, 3},
    endpoints=true, legend={north west},
    theme=sgk_bw, width=8cm, height=5.5cm,
    title={Hàm nối trơn $p(x)$ và đường thẳng $d(x)$}
  }
\end{center}
\end{document}
```

- **Giải phẫu Mã nguồn:**
  - `\FastCalcGetLimit{func=p, at=1, dir=-}{limL}`: Tính giới hạn một phía (`-`, `+`, hoặc `both`).
  - `\FastCalcGetContinuity` & `\FastCalcGetDifferentiability`: Tự động quét toàn bộ các điểm nối `pw_junctions` của đối tượng `piecewise`.
  - `\FastCalcPlot{funcs={p, d}, ..., theme=sgk_bw}`: Vẽ ngay hai đồ thị bằng phong cách đen trắng chuẩn đề thi/SGK.

---

## 4. Cẩm nang Xử lý Lỗi (Troubleshooting)

| Triệu chứng / Lỗi thường gặp | Nguyên nhân gốc rễ | Cách khắc phục chuẩn |
| :--- | :--- | :--- |
| **`\FastCalcGetSpecialPoints` hoặc `\FastCalcGetCurveIntersections` báo thiếu `range`** | Hàm tuần hoàn (`sin`, `cos`, `tan`) hoặc phương trình giao có thể có vô số nghiệm trên $\mathbb{R}$. | Luôn truyền `range={a, b}` hữu hạn khi khảo sát nghiệm/cực trị/giao điểm của hàm lượng giác hoặc hàm tổng quát. |
| **Hàm `y = (x^2-1)/(x-1)` không hiện tiệm cận đứng $x = 1$** | Tại $x = 1$ tử và mẫu triệt tiêu tạo thành **điểm gián đoạn bỏ được** (lỗ hổng), giới hạn hữu hạn bằng $2$ chứ không ra vô cực. | Kiểm tra thêm `\FastCalcGetDomain` hoặc `\FastCalcGetLimit{func=f, at=1, dir=both}` để xác nhận giới hạn hữu hạn. |
| **Tiếp tuyến tìm bằng `through={xA, yA}` trả về `count = 0`** | Khoảng quét `range` quá hẹp không chứa hoành độ tiếp điểm $x_0$, hoặc điểm $A$ nằm trong vùng lõm không kẻ được tiếp tuyến. | Mở rộng `range={-10, 10}` để quét rộng hơn. |
| **Nhầm lẫn giữa `\FastCalcGetOptimum` và cực trị địa phương** | `GetOptimum` tìm GTLN/GTNN toàn cục trên đoạn $[a, b]$ (kể cả hai đầu mút $f(a), f(b)$ nếu `closed=true`), còn `GetSpecialPoints` chỉ tìm cực trị địa phương bên trong $(a, b)$. | Dùng đúng lệnh cho đúng mục đích bài toán. |
