# BÁO CÁO PHÂN TÍCH CHUYÊN SÂU: HỆ THỐNG DẠNG TOÁN VI TÍCH PHÂN & GIẢI TÍCH QUỐC TẾ (AP CALCULUS BC, IB MATH AA HL, CAMBRIDGE A-LEVELS)
**Mã tài liệu:** `REV-002_2026-11-17_GLOBAL_FUNCTION_TYPOLOGY`  
**Vai trò:** Principal International Mathematics Curriculum Expert, Advanced TeX Systems Architect & STEM Education Analyst  
**Mục tiêu:** Khảo sát toàn diện hệ thống bài toán Giải tích & Hàm số trong các chương trình tú tài quốc tế chuẩn mực; phân tích sự tương phản với chương trình Việt Nam và đặc tả kỹ thuật kiến trúc cho Backend tính toán TeX (`expl3`/Lua).

---

## TỔNG QUAN SO SÁNH: GIẢI TÍCH VIỆT NAM (VN) VS. GIẢI TÍCH QUỐC TẾ (AP/IB/A-LEVELS)

Sự khác biệt cốt lõi giữa chương trình Việt Nam (THPT Quốc gia / Chuyên toán) và các chương trình chuẩn quốc tế định hình trực tiếp yêu cầu thiết kế backend:

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        SO SÁNH TRIẾT LÝ TOÁN HỌC & GIẢI TÍCH                           │
├───────────────────────────────────────────┬────────────────────────────────────────────┤
│   CHƯƠNG TRÌNH VIỆT NAM (THPT QUỐC GIA)   │     QUỐC TẾ (AP CALCULUS BC, IB AA HL)     │
├───────────────────────────────────────────┼────────────────────────────────────────────┤
│ • Tập trung đại số hóa tham số m:         │ • Tập trung giải tích ứng dụng & mô hình:  │
│   (Viète, cô lập m, tam giác cực trị)     │   (Tối ưu hóa hình học, động học, tốc độ) │
│ • Luôn cho trước công thức giải tích f(x) │ • Phác họa đồ thị định tính (Conceptual):  │
│   (Đa thức bậc 3, 4, hữu tỉ bậc 1/1, 2/1) │   (Cho trước đồ thị f', vẽ đồ thị f)      │
│ • Bảng biến thiên 3 hàng làm trung tâm    │ • Giải tích số & Xấp xỉ chuỗi vô hạn:      │
│ • Tích phân thuần túy: Diện tích & Thể    │   (Euler method, Riemann sums, Taylor)     │
│   tích cơ bản quanh trục Ox               │ • Khối tròn xoay nâng cao (Disk/Washer/    │
│                                           │   Shell) & Đồ thị tham số / Tọa độ cực     │
└───────────────────────────────────────────┴────────────────────────────────────────────┘
```

Để backend đạt chuẩn toàn cầu, hệ thống không chỉ giải quyết các bài toán đại số tham số cục bộ mà phải hỗ trợ **Giải tích Khái niệm (Conceptual Calculus)**, **Mô hình hóa Động lực học (Dynamic Modeling)**, và **Tính toán Số trị Xấp xỉ (Numerical Approximation Engines)**.

---

## 1. CURVE SKETCHING & ANALYTICAL PROPERTIES (PHÂN TÍCH & PHÁC HỌA ĐỒ THỊ ĐỊNH TÍNH)

### 1.1. Bài toán Phác họa Đồ thị từ Đạo hàm (Graphing from $f'(x)$ and $f''(x)$)
Trong đề thi AP Calculus và IB Math AA HL, học sinh thường xuyên gặp dạng bài:
> *"Cho đồ thị của hàm số $y = f'(x)$ trên đoạn $[-4; 4]$ (không cho công thức giải tích tường minh). Biết $f(0) = 2$. Hãy xác định các khoảng đồng biến/nghịch biến, tìm điểm uốn, xét tính lồi/lõm và phác họa đồ thị hàm số gốc $f(x)$."*

```
   Đồ thị Đạo hàm f'(x)                    Đồ thị Hàm gốc Phục dựng f(x)
          ▲                                             ▲
          │      +                                      │       / (Concave Up)
    ──────┼───────▲────────► x                   ───────┼──────● (Point of Inflection)
          │\     / \                                    │     /
          │ \   /   \ -                                 │    / (Concave Down)
          ▼  ▼-      ▼                                  ▼   ▼
```

#### Các thuộc tính giải tích cần chuyển hóa sang thuật toán:
1. **Dấu của $f'(x)$ $\iff$ Chiều biến thiên của $f(x)$:**
   - $f'(x) > 0 \iff f(x)$ tăng (increasing).
   - $f'(x) < 0 \iff f(x)$ giảm (decreasing).
   - $f'(x) = 0$ và đổi dấu $\iff$ Điểm cực trị địa phương (First Derivative Test).
2. **Chiều biến thiên của $f'(x)$ $\iff$ Độ lồi/lõm (Concavity) của $f(x)$:**
   - $f'(x)$ tăng $\iff f''(x) > 0 \iff$ Đồ thị $f(x)$ lõm lên (Concave Up).
   - $f'(x)$ giảm $\iff f''(x) < 0 \iff$ Đồ thị $f(x)$ lõm xuống (Concave Down).
   - Điểm cực trị của $f'(x)$ $\iff f''(x) = 0$ và đổi dấu $\iff$ **Điểm uốn (Point of Inflection)** của $f(x)$.
3. **Phục dựng giá trị tích phân (Definite Integral Accumulation):**
   $$f(x) = f(x_0) + \int_{x_0}^x f'(t)\,dt$$
   Giá trị hàm số tại các điểm then chốt chính là diện tích đại số (signed area) dưới đường cong $f'(t)$.

#### Yêu cầu Kiến trúc Kỹ thuật Backend:
- **Bộ nội suy Spline Hermite Khối (Cubic Hermite Spline Engine):** Cho phép người dùng khai báo hàm số "khái niệm" không cần biểu thức giải tích, chỉ cần danh sách điểm mốc $(x_i, y_i)$ và đạo hàm tương ứng $m_i = f'(x_i)$.
- **Lõi Tích phân Tích lũy (Accumulation Function Solver):** Nhận đầu vào là chuỗi đoạn thẳng (piecewise linear) hoặc spline bậc thấp của $f'(x)$, tự động tính tích phân từng đoạn để sinh ra luồng tọa độ trơn của $f(x)$.
- **Điểm gãy và Tiệm cận đứng vô hạn (Cusps & Vertical Tangents):** Dò quét các điểm mà $f'(x) \to \pm\infty$ nhưng hàm vẫn liên tục (như $f(x) = x^{1/3}$ hoặc $x^{2/3}$) để render đúng tiếp tuyến đứng.

---

## 2. APPLIED CALCULUS & MODELING (GIẢI TÍCH ỨNG DỤNG & MÔ HÌNH HÓA)

### 2.1. Bài toán Tối ưu hóa Thực tế (Applied Optimization)
Khác với việc tìm GTLN/GTNN trên hàm thuần túy, các bài toán quốc tế gắn liền với mô hình hình học và vật lý:
1. **Bài toán Hộp mở (Open-top Box):** Cắt 4 góc hình vuông cạnh $x$ từ tấm bìa $W \times L$ để thể tích $V(x) = x(W - 2x)(L - 2x)$ đạt cực đại.
2. **Hình trụ/Nón nội tiếp hình cầu:** Tối ưu hóa thể tích hình trụ bán kính $r$, chiều cao $h$ nội tiếp hình cầu bán kính $R$: $r^2 + (h/2)^2 = R^2$.
3. **Khoảng cách ngắn nhất:** Tìm điểm trên parabol $y = x^2$ gần nhất với điểm $A(1; 0)$: Tối ưu hóa $D(x) = (x - 1)^2 + (x^2 - 0)^2$.

```
               MÔ HÌNH TỐI ƯU HÓA HÌNH HỌC ĐỘNG (DYNAMIC BINDING)
   
     Tầng Giải tích Số (Calculus)             Tầng Hình học 2D (Geometry)
   ┌─────────────────────────────┐           ┌─────────────────────────────┐
   │ Tìm x* để V'(x*) = 0        │──────────►│ Vẽ tấm bìa kích thước W x L │
   │ Tính V_max = V(x*)          │           │ Cắt 4 góc kích thước x*     │
   └─────────────────────────────┘           └─────────────────────────────┘
```

#### Yêu cầu Kiến trúc Kỹ thuật Backend:
- **Dynamic Geometric Binding:** Backend phải xuất tọa độ điểm cực trị dưới dạng biến tham số (`\l_olympcalc_opt_x_fp`, `\l_olympcalc_opt_y_fp`) để các gói hình học (như `fastgeo` hoặc `tikz`) có thể trực tiếp vẽ hình minh họa tương ứng với cấu hình tối ưu.

---

### 2.2. Động học Giải tích ($s - v - a$ Kinematics Graphs)
Đây là chủ đề bắt buộc trong AP Physics C, AP Calculus và Cambridge Mechanics (M1):
- Vị trí: $s(t)$
- Vận tốc: $v(t) = s'(t) = \frac{ds}{dt}$
- Gia tốc: $a(t) = v'(t) = s''(t) = \frac{d^2s}{dt^2}$
- Độ dịch chuyển (Displacement): $\Delta s = \int_{t_1}^{t_2} v(t)\,dt = s(t_2) - s(t_1)$.
- Tổng quãng đường đi được (Total Distance Traveled):
  $$S_{\text{total}} = \int_{t_1}^{t_2} |v(t)|\,dt$$
- Phân tích chuyển động nhanh dần / chậm dần (Speeding up vs. Slowing down):
  - Chuyển động nhanh dần khi $v(t)$ và $a(t)$ **cùng dấu**: $v(t) \cdot a(t) > 0$.
  - Chuyển động chậm dần khi $v(t)$ và $a(t)$ **trái dấu**: $v(t) \cdot a(t) < 0$.

```
      TẬP HỢP ĐỒ THỊ ĐỒNG BỘ THỜI GIAN (3-STACK SYNCHRONIZED GRAPHS)
   
   s(t) ▲
        │        ╭───╮
        └────────┴───┴──────► t
   v(t) ▲
        │     +  ╭───╮
   ─────┼────────┴───┴──────► t
        │  -
   a(t) ▲
   ─────┼─────────────▲─────► t
        │             │
        ▲             ▲
        │             └────── v(t)*a(t) > 0 (Speeding up)
        └──────────────────── v(t)*a(t) < 0 (Slowing down)
```

#### Yêu cầu Kiến trúc Kỹ thuật Backend:
- **Kinematics Synchronizer Engine:** Nhận hàm vị trí $s(t)$, tự động sinh đồng thời 3 luồng tọa độ cho $s(t), v(t), a(t)$ với chung trục hoành $t$.
- **Interval Sign-Product Analyzer:** Phân tích và gán nhãn các khoảng thời gian chuyển động nhanh dần/chậm dần phục vụ tô màu đồ thị (Highlighting intervals).

---

## 3. ADVANCED INTEGRATION & INFINITE SERIES (TÍCH PHÂN NÂNG CAO & CHUỖI)

### 3.1. Thể tích Khối Tròn xoay (Solids of Revolution) & Chiều dài Cung

Chương trình AP Calculus BC và Cambridge Further Maths yêu cầu trực quan hóa các phương pháp quay miền phẳng quanh trục bất kỳ:

#### A. Các phương pháp quay quanh trục:
1. **Phương pháp Đĩa (Disk Method):** Quay quanh trục $Ox$ hoặc $y = k$:
   $$V = \pi \int_a^b [R(x)]^2\,dx$$
2. **Phương pháp Vòng đệm (Washer Method):** Quay miền nằm giữa 2 đường cong quanh trục $y = k$:
   $$V = \pi \int_a^b \left( [R_{\text{outer}}(x)]^2 - [R_{\text{inner}}(x)]^2 \right)\,dx$$
3. **Phương pháp Vỏ trụ (Cylindrical Shell Method):** Quay quanh trục $Oy$ hoặc $x = h$:
   $$V = 2\pi \int_a^b (\text{bán kính})(\text{chiều cao})\,dx = 2\pi \int_a^b (x - h) \cdot (f(x) - g(x))\,dx$$

#### B. Độ dài Cung (Arc Length) & Diện tích Mặt tròn xoay:
$$L = \int_a^b \sqrt{1 + [f'(x)]^2}\,dx, \quad S_{\text{surface}} = 2\pi \int_a^b f(x) \sqrt{1 + [f'(x)]^2}\,dx$$

```
              HÌNH CHIẾU PHỐI CẢNH 3D KHỐI TRÒN XOAY (PSEUDO-3D EXPORT)
   
                     z (Trục quay)
                     ▲
                     │      ╭────────╮ (Mặt ellipse trên)
                     │     │          │
                     │    │   f(x)     │ (Đường sinh cong)
                     │     │          │
                     │      ╰────────╯ (Mặt ellipse dưới)
                     └────────────────► x
```

#### Yêu cầu Kiến trúc Kỹ thuật Backend:
- **Pseudo-3D Projection Exporter:** Xuất mảng tọa độ 2D của hình chiếu trục đo (Axonometric / Oblique projection) cho:
  - Đường bao bên ngoài (Contour outlines).
  - Các lát cắt elip đại diện (Representative Disks / Shells) tại các điểm mẫu $x_k \in [a, b]$.

---

### 3.2. Chuỗi Taylor & Maclaurin (Taylor & Maclaurin Polynomial Approximations)
Nội dung cốt lõi của AP Calculus BC (Topic 10) và IB Math AA HL:
- Đa thức Taylor bậc $n$ quanh điểm $x_0$:
  $$P_n(x) = \sum_{k=0}^n \frac{f^{(k)}(x_0)}{k!} (x - x_0)^k = f(x_0) + f'(x_0)(x - x_0) + \frac{f''(x_0)}{2!}(x - x_0)^2 + \dots + \frac{f^{(n)}(x_0)}{n!}(x - x_0)^n$$
- Bán kính hội tụ $R$ và khoảng hội tụ (Interval of Convergence).
- Đánh giá sai số phần dư Lagrange (Lagrange Error Bound):
  $$|R_n(x)| \le \frac{M}{(n+1)!} |x - x_0|^{n+1} \quad \text{với } M = \max |f^{(n+1)}(c)|$$

```
                   SỰ HỘI TỤ CỦA CHUỖI TAYLOR CHO HÀM sin(x)
   
        y ▲                                P_1(x) = x (Đường thẳng)
          │                                P_3(x) = x - x^3/6 (Bậc 3)
          │            ╭──────╮            P_5(x) = x - x^3/6 + x^5/120
    ──────┼───────────╭┴──────┴╮─────────► x
          │          │  sin(x)  │
          │    ╰─────╯          ╰─────
          ▼
```

#### Yêu cầu Kiến trúc Kỹ thuật Backend:
- **Động cơ Sinh Đa thức Taylor Tự động:** Nhận hàm số $f(x)$ và bậc $n$, tự động tính đạo hàm cấp cao $f^{(k)}(x_0)$ và sinh ra biểu thức giải tích của đa thức $P_n(x)$.
- **Bộ xuất Luồng Đa tầng (Multi-curve Stream):** Xuất đồng thời các luồng tọa độ cho $f(x)$ và $P_1(x), P_3(x), P_5(x), \dots$ để hiển thị trực quan mức độ xấp xỉ hội tụ.

---

### 3.3. Phương pháp Số trị: Tổng Riemann & Phương pháp Euler

#### A. Tổng Riemann (Riemann Sums for Numerical Integration)
1. **Left Riemann Sum ($L_n$):** $\sum_{i=0}^{n-1} f(x_i) \Delta x$.
2. **Right Riemann Sum ($R_n$):** $\sum_{i=1}^n f(x_i) \Delta x$.
3. **Midpoint Rule ($M_n$):** $\sum_{i=0}^{n-1} f\left(\frac{x_i + x_{i+1}}{2}\right) \Delta x$.
4. **Trapezoidal Rule ($T_n$):** $\sum_{i=0}^{n-1} \frac{f(x_i) + f(x_{i+1})}{2} \Delta x = \frac{L_n + R_n}{2}$.
- **Quy tắc ước lượng thừa/thiếu (Overestimate vs. Underestimate):**
  - Nếu $f$ tăng: $L_n < \int f < R_n$.
  - Nếu $f$ lõm lên ($f'' > 0$): $T_n > \int f$ và $M_n < \int f$.

```
     HÌNH CHỮ NHẬT TRÁI (LEFT SUM)        HÌNH THANG XẤP XỈ (TRAPEZOIDAL)
        y ▲                                   y ▲
          │   ┌───┐                             │   /───\
          │ ┌─┘   │                             │  /     \
          │ │     │                             │ /       \
        ──┴─┴─────┴─────► x                   ──┴─┴───────┴─────► x
```

#### B. Phương pháp Euler giải Phương trình Vi phân (Euler's Method for ODEs)
Cho $\frac{dy}{dx} = F(x, y)$ với giá trị ban đầu $y(x_0) = y_0$, bước nhảy $h$:
$$x_{n+1} = x_n + h, \quad y_{n+1} = y_n + h \cdot F(x_n, y_n)$$
- **Trường Hướng Tiếp tuyến (Slope / Direction Fields):** Tạo lưới điểm $(x_i, y_j)$, tại mỗi điểm tính hệ số góc $m_{i,j} = F(x_i, y_j)$ và vẽ đoạn thẳng ngắn có độ dài $\delta$ mang hướng đó.

---

## 4. GLOBAL BACKEND CAPABILITY CHECKLIST (MA TRẬN YÊU CẦU KỸ THUẬT TOÀN CẦU)

Dưới đây là bảng ma trận các tính năng giải tích quốc tế bắt buộc backend phải cài đặt:

### Nhóm 1: Phác họa Đồ thị Khái niệm & Nội suy (Conceptual Graphing & Splines)
- [ ] **[Global.HermiteSpline]:** Động cơ nội suy Spline Hermite bậc 3: Cho phép người dùng xác định hàm số chỉ qua tập điểm $(x_k, y_k)$ và đạo hàm $(m_k)$, tự động sinh đường cong mượt liên tục $C^1$.
- [ ] **[Global.AccumulationSolver]:** Động cơ tích lũy diện tích giải tích: Nhận đồ thị rời rạc của $f'(x)$ và giá trị ban đầu $f(x_0) = y_0$, tự động tính $f(x) = y_0 + \int_{x_0}^x f'(t)\,dt$ để sinh tọa độ hàm gốc.
- [ ] **[Global.InflectionTracker]:** Thuật toán dò tìm điểm uốn: Tự động phát hiện các điểm $f''(x) = 0$ đổi dấu hoặc các điểm cực trị của $f'(x)$, gắn cờ trạng thái `point_of_inflection`.
- [ ] **[Global.ConcavityClassifier]:** Bộ phân loại độ lồi/lõm: Phân chia miền xác định thành các khoảng `concave_up` ($f'' > 0$) và `concave_down` ($f'' < 0$).

### Nhóm 2: Động lực học, Động học & Tối ưu hóa (Kinematics & Modeling)
- [ ] **[Global.KinematicsStack]:** Bộ tạo luồng 3 tầng đồng bộ thời gian: Tự động tính toán và đồng bộ luồng tọa độ cho Bộ ba Vị trí $s(t)$, Vận tốc $v(t) = s'(t)$, và Gia tốc $a(t) = v'(t)$.
- [ ] **[Global.TotalDistanceIntegral]:** Động cơ tính tổng quãng đường chuyển động: Tự động tính tích phân hàm trị tuyệt đối $S = \int_{t_1}^{t_2} |v(t)|\,dt$ bằng cách tự động chia khoảng tại các thời điểm đổi chiều $v(t) = 0$.
- [ ] **[Global.SpeedingStatusAnalyzer]:** Bộ phân tích trạng thái chuyển động: Đánh giá tích $v(t) \cdot a(t)$ trên từng khoảng thời gian để phân định chính xác `speeding_up` ($v \cdot a > 0$) hoặc `slowing_down` ($v \cdot a < 0$).
- [ ] **[Global.DynamicGeometryBinding]:** Cơ chế liên kết biến tọa độ tối ưu hóa ($x^*, y^*, V_{\max}$) với các gói đồ họa 2D.

### Nhóm 3: Khối Tròn xoay & Tích phân Nâng cao (Solids of Revolution & Line Integrals)
- [ ] **[Global.DiskMethodVolume]:** Tự động tính tích phân thể tích khối tròn xoay quanh trục ngang $y = k$ hoặc trục đứng $x = h$ theo phương pháp Đĩa/Vòng đệm.
- [ ] **[Global.ShellMethodVolume]:** Tự động tính thể tích khối tròn xoay theo phương pháp Vỏ trụ (Cylindrical Shells).
- [ ] **[Global.ArcLengthIntegral]:** Động cơ tính độ dài cung cong $L = \int_a^b \sqrt{1 + [f'(x)]^2}\,dx$ bằng số trị Romberg / Gauss-Legendre.
- [ ] **[Global.SolidProjectionExport]:** Bộ xuất hình chiếu trục đo 2D cho khối tròn xoay: Tạo đường sinh bao quanh và mảng tọa độ các đĩa elip đại diện.

### Nhóm 4: Xấp xỉ Số học & Chuỗi Vô hạn (Taylor Series & Numerical Approximations)
- [ ] **[Global.TaylorGenerator]:** Động cơ sinh đa thức Taylor/Maclaurin: Tự động tính các hệ số $a_k = \frac{f^{(k)}(x_0)}{k!}$ đến bậc $n \le 15$, sinh luồng tọa độ so sánh giữa hàm thực và đa thức xấp xỉ.
- [ ] **[Global.LagrangeErrorEvaluator]:** Tính toán chặn trên sai số phần dư Lagrange trên khoảng hội tụ $[x_0 - r; x_0 + r]$.
- [ ] **[Global.RiemannSumsEngine]:** Bộ tính toán và xuất dữ liệu Tổng Riemann:
  - Chia đoạn $[a, b]$ thành $n$ phần bằng nhau.
  - Hỗ trợ các phương pháp: Left, Right, Midpoint, Trapezoidal.
  - Xuất mảng hình chữ nhật/hình thang: Mỗi phần tử gồm 4 đỉnh tọa độ $\{ (x_1, y_1), (x_2, y_2), (x_3, y_3), (x_4, y_4) \}$ để frontend render trực tiếp.
  - Phân tích trạng thái ước lượng thừa/thiếu (`overestimate` / `underestimate`).
- [ ] **[Global.EulerODESolver]:** Bộ giải phương trình vi phân cấp 1 bằng phương pháp Euler: Nhận đạo hàm $y' = F(x, y)$, điểm đầu $(x_0, y_0)$ và bước nhảy $h$, xuất chuỗi điểm xấp xỉ quỹ đạo nghiệm.
- [ ] **[Global.SlopeFieldEngine]:** Động cơ sinh Trường hướng tiếp tuyến: Tạo lưới điểm $(x_i, y_j)$, tính $m = F(x_i, y_j)$ và xuất mảng đoạn thẳng định hướng $\{ (x_{start}, y_{start}) \to (x_{end}, y_{end}) \}$.
