# BÁO CÁO PHÂN TÍCH CHUYÊN SÂU: HỆ THỐNG DẠNG TOÁN HÀM SỐ & GIẢI TÍCH TRONG CHƯƠNG TRÌNH TOÁN 12 & ĐỀ THI THPT QUỐC GIA
**Mã tài liệu:** `REV-001_2026-11-17_VIETNAMESE_FUNCTION_TYPOLOGY`  
**Vai trò:** Principal Mathematics Curriculum Expert, Vietnamese High School Exam Analyst & Technical Requirements Lead  
**Mục đích:** Khảo sát, phân loại toàn diện và định hình các yêu cầu tính toán đại số/giải tích phục vụ thiết kế backend tính toán (`expl3`/Lua) cho hệ sinh thái gói LaTeX chuẩn sư phạm Việt Nam.

---

## TỔNG QUAN SƯ PHẠM & BỐI CẢNH TOÁN HỌC VIỆT NAM

Chủ đề "Khảo sát và Vẽ đồ thị Hàm số" cùng các bài toán liên quan (Ứng dụng Đạo hàm) chiếm tỷ trọng từ **20% đến 25%** (khoảng 10-12 câu trên 50 câu) trong đề thi Tốt nghiệp THPT Quốc gia môn Toán, đồng thời là nội dung trọng tâm trong các kỳ thi Đánh giá năng lực (ĐHQG Hà Nội, ĐHQG TP.HCM, ĐH Bách Khoa) và Học sinh giỏi (HSG) các cấp.

Đặc trưng cốt lõi của chương trình Việt Nam là sự kết hợp chặt chẽ giữa:
1. **Khảo sát giải tích định tính:** Lập Bảng biến thiên (BBT) 3 hàng chuẩn mực, phân định tính đơn điệu, cực trị, điểm uốn, tiệm cận.
2. **Đại số hóa tham số $m$:** Sử dụng định lý dấu tam thức bậc hai, định lý Viète, bất đẳng thức, và phương pháp cô lập tham số kết hợp khảo sát hàm số ($m \ge \max f(x)$ hoặc $m \le \min f(x)$).
3. **Hình học giải tích trong đồ thị:** Tương giao đường thẳng - đường cong, quỹ tích điểm cực trị, tam giác cực trị, tiếp tuyến đi qua điểm hoặc có hệ số góc cho trước.
4. **Hàm hợp $y = f(u(x))$ và hàm chứa dấu giá trị tuyệt đối $y = |f(x)|, y = f(|x|)$:** Phân tích tương giao và cực trị thông qua kỹ thuật ghép trục (tọa độ biến thiên trung gian) và phép tịnh tiến/đối xứng đồ thị.

---

## 1. MONOTONICITY & EXTREMA (ĐƠN ĐIỆU & CỰC TRỊ)

### 1.1. Khảo sát Tính Đơn điệu (Monotonicity Topology)

#### A. Các họ hàm chuẩn tắc
1. **Hàm đa thức bậc ba:** $y = ax^3 + bx^2 + cx + d$ ($a \ne 0$).  
   Đạo hàm: $y' = 3ax^2 + 2bx + c$. Biệt thức $\Delta'_{y'} = b^2 - 3ac$.
2. **Hàm đa thức bậc bốn trùng phương:** $y = ax^4 + bx^2 + c$ ($a \ne 0$).  
   Đạo hàm: $y' = 4ax^3 + 2bx = 2x(2ax^2 + b)$.
3. **Hàm phân thức bậc nhất / bậc nhất (nhất biến):** $y = \frac{ax+b}{cx+d}$ ($c \ne 0, ad - bc \ne 0$).  
   Tập xác định: $D = \mathbb{R} \setminus \{-\frac{d}{c}\}$. Đạo hàm: $y' = \frac{ad - bc}{(cx+d)^2}$.
4. **Hàm phân thức bậc hai / bậc nhất:** $y = \frac{ax^2+bx+c}{dx+e}$ ($a \ne 0, d \ne 0$, tử không chia hết cho mẫu).

#### B. Các dạng toán chứa tham số $m$ về tính đơn điệu
1. **Hàm số đơn điệu trên toàn bộ $\mathbb{R}$ (Chủ yếu áp dụng cho hàm bậc 3):**
   - Điều kiện đồng biến trên $\mathbb{R}$: $\begin{cases} a > 0 \\ \Delta'_{y'} = b^2 - 3ac \le 0 \end{cases}$ (nếu hệ số $a$ chứa tham số, bắt buộc phải xét riêng trường hợp $a = 0$).
   - Điều kiện nghịch biến trên $\mathbb{R}$: $\begin{cases} a < 0 \\ \Delta'_{y'} = b^2 - 3ac \le 0 \end{cases}$.
   - *Yêu cầu Backend:* Bộ tính toán hệ số đại số phải tự động nhận diện bậc của phương trình đạo hàm khi tham số $m$ làm triệt tiêu hệ số cao nhất.

2. **Hàm nhất biến đơn điệu trên khoảng mở:**
   - Đề bài: "Tìm $m$ để hàm số $y = \frac{ax+b}{cx+d}$ đồng biến trên khoảng $(-\infty; \alpha)$ hoặc $(\alpha; +\infty)$".
   - Điều kiện toán học:
     $$\begin{cases} ad - bc > 0 \\ -\frac{d}{c} \notin (-\infty; \alpha) \end{cases} \iff \begin{cases} ad - bc > 0 \\ -\frac{d}{c} \ge \alpha \end{cases}$$
   - *Yêu cầu Backend:* Lõi kiểm tra miền xác định (Domain Singularity Filter) phải đối chiếu điểm kỳ dị $-\frac{d}{c}$ với khoảng con được yêu cầu.

3. **Hàm số đơn điệu trên khoảng hữu hạn $[u; v]$ bằng phương pháp cô lập tham số:**
   - Dạng bài: Tìm $m$ để $f'(x; m) \ge 0, \forall x \in [u; v] \iff g(m) \ge h(x), \forall x \in [u; v] \iff g(m) \ge \max_{x \in [u; v]} h(x)$.
   - *Yêu cầu Backend:* Tự động tìm GTLN/GTNN ($\max/\min$) của hàm biểu thức đại diện $h(x)$ trên đoạn đóng $[u; v]$ để chặn giá trị của tham số $m$.

4. **Đơn điệu của hàm hợp $g(x) = f(u(x))$:**
   - Đạo hàm: $g'(x) = u'(x) \cdot f'(u(x))$. Dấu của $g'(x)$ là tích của hai nhân tử.
   - Dạng toán đồ thị/bảng biến thiên của $f'(x)$: Học sinh phải quan sát các khoảng làm cho $f'(u) > 0$ kết hợp với dấu của $u'(x)$.
   - *Yêu cầu Backend:* Phương thức ghép hàm số trị (Chain Rule Composite Evaluation) để lấy mẫu dấu của tích $u'(x) \cdot f'(u(x))$.

---

### 1.2. Khảo sát Cực trị (Local Extrema)

#### A. Hàm bậc ba $y = ax^3 + bx^2 + cx + d$ ($a \ne 0$)
- Điều kiện có 2 điểm cực trị: Phương trình $y' = 3ax^2 + 2bx + c = 0$ có 2 nghiệm phân biệt $\iff \Delta'_{y'} = b^2 - 3ac > 0$.
- Điều kiện không có cực trị: $\Delta'_{y'} \le 0$ (hàm số luôn đơn điệu trên $\mathbb{R}$).
- **Hệ thức Viète trên 2 điểm cực trị $x_1, x_2$:**
  $$x_1 + x_2 = -\frac{2b}{3a}, \quad x_1 x_2 = \frac{c}{3a}$$
  Các bài toán điển hình trong đề thi:
  - Cực trị thỏa mãn hệ thức đối xứng: $x_1^2 + x_2^2 = k \iff (x_1+x_2)^2 - 2x_1 x_2 = k$.
  - Cực trị nằm về hai phía trục tung: $x_1 x_2 < 0 \iff 3ac < 0 \iff ac < 0$.
  - Cực trị nằm cùng phía bên phải trục tung (dương): $\begin{cases} \Delta' > 0 \\ S > 0 \\ P > 0 \end{cases}$.
  - Khoảng cách giữa 2 điểm cực trị theo phương ngang: $|x_1 - x_2| = \frac{\sqrt{\Delta_{y'}}}{|3a|} = d$.
- **Đường thẳng đi qua 2 điểm cực trị:**
  Thực hiện phép chia đa thức $f(x)$ cho $y'$:
  $$f(x) = y'(x) \cdot \left(\frac{1}{3}x + \frac{b}{9a}\right) + \left(\frac{2c}{3} - \frac{2b^2}{9a}\right)x + \left(d - \frac{bc}{9a}\right)$$
  Tại các điểm cực trị $x_1, x_2$, vì $y'(x_1) = y'(x_2) = 0$, nên đường thẳng nối 2 cực trị có phương trình bậc nhất:
  $$y = \Delta(x) = \left(\frac{2c}{3} - \frac{2b^2}{9a}\right)x + \left(d - \frac{bc}{9a}\right)$$
  - *Yêu cầu Backend:* Thuật toán chia đa thức (Polynomial Long Division) trích xuất chính xác phần dư $R(x)$ biểu diễn phương trình đường thẳng cực trị.

#### B. Hàm bậc bốn trùng phương $y = ax^4 + bx^2 + c$ ($a \ne 0$)
- Đạo hàm: $y' = 4ax^3 + 2bx = 2x(2ax^2 + b)$.
  - Hàm có đúng 1 điểm cực trị $\iff ab \ge 0$ (tại $x = 0$).
  - Hàm có 3 điểm cực trị $\iff ab < 0$ (tại $x_0 = 0$, $x_{1,2} = \pm \sqrt{-\frac{b}{2a}}$).
- **Hình học của tam giác tạo bởi 3 điểm cực trị:**
  Tọa độ: $A(0; c)$, $B\left(-\sqrt{-\frac{b}{2a}}; c - \frac{b^2}{4a}\right)$, $C\left(\sqrt{-\frac{b}{2a}}; c - \frac{b^2}{4a}\right)$.
  Tam giác $ABC$ luôn cân tại $A$.
  - Tam giác $ABC$ vuông cân $\iff b^3 + 8a = 0$.
  - Tam giác $ABC$ đều $\iff b^3 + 24a = 0$.
  - Tam giác $ABC$ có góc $\widehat{BAC} = \alpha \iff \cos\alpha = \frac{b^3 + 8a}{b^3 - 8a}$.
  - Diện tích tam giác $S = \sqrt{-\frac{b^5}{32a^3}}$.
  - Bán kính đường tròn ngoại tiếp $R = \frac{b^3 - 8a}{8ab}$.
  - *Yêu cầu Backend:* Lõi tính toán đại số đặc thù giải trực tiếp các điều kiện hình học này mà không cần tính xấp xỉ số trị.

#### C. Cực trị hàm trị tuyệt đối $g(x) = |f(x)|$
- **Định lý then chốt:** Số điểm cực trị của hàm số $g(x) = |f(x)|$ bằng:
  $$N_{\text{ext}}(|f|) = a + b$$
  Trong đó:
  - $a$: Số điểm cực trị của hàm số gốc $f(x)$ (số nghiệm của $f'(x) = 0$ đổi dấu).
  - $b$: Số nghiệm đơn hoặc nghiệm bội lẻ của phương trình hoành độ giao điểm $f(x) = 0$.
- *Yêu cầu Backend:* Phải phân tích độc lập phổ nghiệm của $f'(x)=0$ và $f(x)=0$ để tính toán nhanh số điểm cực trị của hàm trị tuyệt đối.

---

## 2. ASYMPTOTES & VARIATION TABLES (TIỆM CẬN & BẢNG BIẾN THIÊN)

### 2.1. Phân loại Tiệm cận trong Chương trình Việt Nam

```
                                  PHÂN HỆ TIỆM CẬN
                                         │
         ┌───────────────────────────────┼───────────────────────────────┐
         ▼                               ▼                               ▼
   TIỆM CẬN ĐỨNG                   TIỆM CẬN NGANG                  TIỆM CẬN XIÊN
  x = x_0 (Pole)                  y = y_0 (Limit)               y = ax + b (Slant)
         │                               │                               │
  • Phân thức bậc 1/1             • Bậc tử ≤ Bậc mẫu              • Bậc tử = Bậc mẫu + 1
  • Phân thức bậc 2/1             • Căn thức chứa x → ±∞          • Chia đa thức hữu tỉ
  • Nghiệm mẫu không bị           • Khảo sát 2 nhánh              • Phép tiệm cận số học
    triệt tiêu bởi nghiệm tử        độc lập tại ±∞                  x → ±∞
```

#### A. Hàm phân thức bậc nhất / bậc nhất: $y = \frac{ax+b}{cx+d}$ ($c \ne 0, ad - bc \ne 0$)
- Tiệm cận đứng: $x = -\frac{d}{c}$ (nghiệm duy nhất của mẫu).
- Tiệm cận ngang: $y = \frac{a}{c}$ (giới hạn khi $x \to \pm\infty$).
- Giao điểm hai đường tiệm cận: $I\left(-\frac{d}{c}; \frac{a}{c}\right)$ là tâm đối xứng của đồ thị.
- Bài toán tham số: "Tìm $m$ để tiệm cận đứng, tiệm cận ngang cùng hai trục tọa độ tạo thành hình chữ nhật có diện tích bằng $S_0$".

#### B. Hàm phân thức bậc hai / bậc nhất: $y = \frac{ax^2+bx+c}{dx+e}$ ($a \ne 0, d \ne 0$)
- Tiệm cận đứng: $x = -\frac{e}{d}$ (với điều kiện $a\left(-\frac{e}{d}\right)^2 + b\left(-\frac{e}{d}\right) + c \ne 0$).
- Tiệm cận xiên: Thực hiện phép chia đa thức:
  $$y = Ax + B + \frac{R}{dx+e} \implies \text{TCX: } y = Ax + B \quad (A = \frac{a}{d}, B = \frac{b}{d} - \frac{ae}{d^2})$$
- Tâm đối xứng: Giao điểm $I$ của tiệm cận đứng $x = -\frac{e}{d}$ và tiệm cận xiên $y = Ax + B$.

#### C. Dạng toán chứa tham số: Xác định số đường tiệm cận
- Bài toán kinh điển: "Tìm $m$ để đồ thị hàm số $y = \frac{x - 1}{x^2 - 2mx + m + 2}$ có đúng 2 tiệm cận đứng".
  - Yêu cầu toán học: Mẫu số $Q(x) = x^2 - 2mx + m + 2 = 0$ phải có 2 nghiệm phân biệt khác 1 (nghiệm của tử số):
    $$\begin{cases} \Delta' = m^2 - m - 2 > 0 \\ Q(1) = 1^2 - 2m(1) + m + 2 \ne 0 \end{cases} \iff \begin{cases} m \in (-\infty; -1) \cup (2; +\infty) \\ 3 - m \ne 0 \iff m \ne 3 \end{cases}$$
  - *Yêu cầu Backend:* Động cơ phân tích tiệm cận phải có cơ chế **Root Cancellation Check** (Khử nghiệm chung giữa tử và mẫu), không thể chỉ xét nghiệm mẫu đơn thuần.

#### D. Hàm căn thức có tiệm cận ngang bất đối xứng
- Ví dụ: $y = \frac{2x + 1}{\sqrt{x^2 - 3x + 2}}$.
  - Khi $x \to +\infty$: $\sqrt{x^2} = x \implies \lim_{x \to +\infty} y = 2 \implies y = 2$ là TCN.
  - Khi $x \to -\infty$: $\sqrt{x^2} = -x \implies \lim_{x \to -\infty} y = -2 \implies y = -2$ là TCN.
  - Đồ thị có 2 tiệm cận ngang phân biệt.
  - *Yêu cầu Backend:* Bộ giải giới hạn số trị bắt buộc phải đánh giá độc lập hai hướng $x \to +\infty$ và $x \to -\infty$.

---

### 2.2. Chuẩn hóa Bảng Biến Thiên 3 Hàng (Vietnamese 3-Row Variation Table)

Quy chuẩn bảng biến thiên sư phạm Việt Nam bao gồm cấu trúc bảng 3 hàng và các quy tắc hiển thị nghiêm ngặt:

```
  x     │ -\infty         x_1          x_0 (pole)          x_2         +\infty
────────┼─────────────────────────────────────────────────────────────────────
  f'(x) │          +       0      -        ║         -      0     +
────────┼──────────────────────────────────╫──────────────────────────────────
        │                 y_1              ║                           +\infty
  f(x)  │                                  ║             /       /
        │        /                 \       ║           y_2
        │ -\infty                   -\infty║ +\infty
```

#### Quy chuẩn Topology của Payload mà Backend phải xuất:
1. **Hàng 1 ($x$):**
   - Danh sách tăng dần các mốc: `-\infty`, các điểm cực trị ($x_1, x_2$), các điểm gián đoạn/tiệm cận đứng ($x_0$), các biên tập xác định, `+\infty`.
2. **Hàng 2 ($f'(x)$):**
   - Ký hiệu tại các nút: `0` (nghiệm đơn/bội của đạo hàm), `||` (đạo hàm không xác định hoặc không liên tục), `|` (điểm phân chia nhưng hàm vẫn xác định).
   - Ký hiệu trên các khoảng: `+` (đồng biến), `-` (nghịch biến).
3. **Hàng 3 ($f(x)$):**
   - Giá trị tại nút: Cực đại (`+H`), Cực tiểu (`-H`), Giới hạn vô cực (`+\infty`, `-\infty`).
   - Ký hiệu tiệm cận đứng tại nút: `||` chia đôi 2 nhánh: giá trị tiến về vô cực bên trái và giá trị tiến về vô cực bên phải.
   - Khoảng xác định: Nếu hàm không xác định trên khoảng $(a; b)$, hàng 3 phải chứa cờ `gach_cheo` (hatch pattern).

---

## 3. GRAPH INTERSECTIONS & ROOTS (TƯƠNG GIAO ĐỒ THỊ & BIỆN LUẬN NGHIỆM)

### 3.1. Các Dạng Toán Tương Giao Điển Hình

#### A. Tương giao với đường thẳng di động $y = m$
- Bài toán: "Cho bảng biến thiên của hàm số $f(x)$. Biện luận theo $m$ số nghiệm thực của phương trình $f(x) = m$ hoặc $f(x) - 2m + 1 = 0$".
- Cơ sở hình học: Số nghiệm của phương trình bằng số giao điểm giữa đồ thị $(C): y = f(x)$ và đường thẳng nằm ngang $d: y = m$.
- Phân tích ranh giới: Ranh giới số nghiệm luôn thay đổi tại các mức năng lượng cực trị ($y_{\text{CĐ}}, y_{\text{CT}}$), các tiệm cận ngang ($y_{\text{TCN}}$), và các điểm dừng biên.

#### B. Tương giao hàm hợp: $f(u(x)) = m$ hoặc $f(u(x)) = g(m)$
- Kỹ thuật giải sư phạm: Phương pháp Đổi biến số (Ghép trục)
  1. Khảo sát hàm lõi $u = u(x)$ trên miền $D_x$, tìm miền giá trị $D_u$ và số nghiệm $x$ ứng với mỗi giá trị $u$.
  2. Từ BBT của $f(u)$, xác định các nghiệm $u_1, u_2, \dots, u_k$ thỏa mãn $f(u) = m$.
  3. Giải các phương trình cơ bản: $u(x) = u_i$ để đếm tổng số nghiệm $x$.
- *Yêu cầu Backend:* Động cơ cần hỗ trợ cơ chế giải tương giao hai lớp (Nested Intersection Pipeline): Giải trên biến trung gian $u$, sau đó ánh xạ ngược lại biến $x$.

#### C. Tương giao hàm chứa dấu giá trị tuyệt đối: $|f(x)| = m$ và $f(|x|) = m$
- Đồ thị $y = |f(x)|$: Giữ nguyên phần đồ thị phía trên trục hoành ($y \ge 0$), lấy đối xứng phần đồ thị phía dưới trục hoành qua trục hoành và bỏ phần dưới.
- Đồ thị $y = f(|x|)$: Đồ thị là hàm số chẵn (đối xứng qua trục tung $Oy$). Giữ nguyên phần đồ thị bên phải trục tung ($x \ge 0$), bỏ phần bên trái và lấy đối xứng phần bên phải qua trục $Oy$.
- *Yêu cầu Backend:* Cung cấp toán tử biến đổi tô-pô (Topology Transformation Operators): `abs_y` và `abs_x` để tự động suy biến lại mảng nút của BBT.

---

### 3.2. Bài Toán Tiếp Tuyến của Đồ Thị Hàm Số

Tiếp tuyến là bài toán vi tích phân quan trọng hàng đầu trong chương trình Toán 12:

| Loại Tiếp Tuyến | Dữ Kiện Đầu Vào | Phương Pháp Giải Số Học / Đại Số | Thuật Toán Backend Cần Đáp Ứng |
| :--- | :--- | :--- | :--- |
| **Loại 1: Tiếp tuyến tại điểm** | Điểm $M(x_0; y_0) \in (C)$ | $k = f'(x_0)$; $y = k(x - x_0) + y_0$ | Đánh giá trực tiếp đạo hàm $f'(x_0)$ qua FDM bậc 4. |
| **Loại 2: Tiếp tuyến theo hệ số góc** | Hệ số góc $k$ cho trước (song song $y = kx+b$ hoặc vuông góc $y = -\frac{1}{k}x+c$) | Giải phương trình $f'(x_0) = k$ tìm hoành độ tiếp điểm $x_0$. | Áp dụng Bộ giải nghiệm `Core.Solver` trên hàm mục tiêu $F(x) = f'(x) - k = 0$. |
| **Loại 3: Tiếp tuyến đi qua điểm ngoài** | Điểm $A(x_A; y_A) \notin (C)$ | Hệ điều kiện tiếp xúc: $\begin{cases} f(x) = k(x - x_A) + y_A \\ f'(x) = k \end{cases} \implies f(x) - f'(x)(x - x_A) - y_A = 0$ | Giải phương trình phi tuyến theo biến $x$: $H(x) = f(x) - f'(x)(x - x_A) - y_A = 0$. Mỗi nghiệm là một tiếp tuyến. |

---

## 4. BACKEND CAPABILITY CHECKLIST (MA TRẬN YÊU CẦU BACKEND)

Dựa trên phân tích sư phạm chi tiết ở trên, dưới đây là ma trận các tính năng giải tích và đại số bắt buộc backend phải cài đặt:

### Nhóm 1: Đại số & Phân tích Đa thức (Algebraic Engines)
- [ ] **[Alg.PolyDivision]:** Động cơ chia đa thức (Polynomial Long Division) trích xuất thương $Q(x)$ và dư $R(x)$ cho các hàm phân thức, dùng để:
  - Tự động tìm phương trình đường thẳng đi qua 2 điểm cực trị của hàm bậc ba ($y = R(x)$).
  - Tự động tìm phương trình tiệm cận xiên của hàm phân thức bậc hai/bậc nhất ($y = Q(x)$).
- [ ] **[Alg.VieteEngine]:** Động cơ phân tích hệ thức Viète cho phương trình bậc hai ($y' = 0$): tự động tính $S = x_1 + x_2$, $P = x_1 x_2$, biệt thức $\Delta$, và tính giá trị các biểu thức đối xứng ($x_1^2 + x_2^2$, $(x_1 - x_2)^2$) dưới dạng số thực hoặc biểu thức đại số.
- [ ] **[Alg.RootCancellation]:** Động cơ kiểm tra triệt tiêu nghiệm (Rational Pole Cancellation): Phân tích nhân tử chung giữa tử số $P(x)$ và mẫu số $Q(x)$ để loại bỏ các điểm gián đoạn khử được (Removable Singularity), đảm bảo không nhận diện nhầm tiệm cận đứng.
- [ ] **[Alg.QuadraticDiscriminant]:** Phân tích biệt thức $\Delta$ và dấu hệ số $a$ của tam thức bậc hai phục vụ tự động kiểm tra điều kiện đồng biến/nghịch biến trên $\mathbb{R}$.

### Nhóm 2: Giải tích Số trị & Điểm Đặc biệt (Calculus & Singularity Solvers)
- [ ] **[Calc.FDM4]:** Động cơ vi phân số trị bậc 4 (4-point Central Finite Difference) tính $f'(x)$ và $f''(x)$ với sai số $\le 10^{-7}$ tại các điểm khả vi.
- [ ] **[Calc.HybridRootFinder]:** Bộ tìm nghiệm lai kết hợp Bracket Search $\to$ Bisection $\to$ Newton-Raphson, hỗ trợ tìm nghiệm đơn, nghiệm bội và dừng an toàn với cơ chế Watchdog $\le 30$ vòng lặp.
- [ ] **[Calc.CriticalPointsExtractor]:** Tự động giải $f'(x) = 0$ trên toàn miền xác định, phân loại cực đại địa phương ($f'' < 0$ hoặc đổi dấu $+ \to -$) và cực tiểu địa phương ($f'' > 0$ hoặc đổi dấu $- \to +$).
- [ ] **[Calc.InflectionPointFinder]:** Tự động giải $f''(x) = 0$ đổi dấu để tìm điểm uốn của đồ thị hàm số bậc ba.
- [ ] **[Calc.AsymptoteDetector]:**
  - Tự động tìm tiệm cận đứng bằng cách dò nghiệm mẫu số $Q(x) = 0$ kết hợp kiểm tra khử nghiệm.
  - Tự động tính giới hạn hai phía $x \to x_0^+$ và $x \to x_0^-$ trả về $+\infty$ hoặc $-\infty$.
  - Tự động tìm tiệm cận ngang bằng cách đánh giá giới hạn số trị tại $x = \pm 10^5, \pm 10^6$.
  - Tự động tìm hệ số tiệm cận xiên: $a = \lim_{x \to \pm\infty} \frac{f(x)}{x}$, $b = \lim_{x \to \pm\infty} [f(x) - ax]$.

### Nhóm 3: Biến đổi Đồ thị & Biện luận Nghiệm (Transformations & Parametric Spectrum)
- [ ] **[Trans.AbsY]:** Phép biến đổi tô-pô đồ thị hàm trị tuyệt đối toàn phần $y = |f(x)|$:
  - Cắt đồ thị tại các nghiệm $f(x) = 0$.
  - Lấy đối xứng các giá trị âm $y < 0$ thành $-y > 0$.
  - Tự động cập nhật số điểm cực trị $N = a + b$.
- [ ] **[Trans.AbsX]:** Phép biến đổi tô-pô đồ thị hàm trị tuyệt đối biến số $y = f(|x|)$:
  - Loại bỏ toàn bộ nhánh hoành độ âm $x < 0$.
  - Lấy đối xứng nhánh $x > 0$ qua trục tung $Oy$.
  - Thêm điểm kỳ dị tại $x = 0$ nếu $f'(0) \ne 0$.
- [ ] **[Param.SpectrumPartition]:** Động cơ phân hoạch phổ tham số $f(x) = m$:
  - Sắp xếp tăng dần tập giá trị $\{-\infty, y_1, y_2, \dots, y_k, +\infty\}$ tại các mốc cực trị và tiệm cận ngang.
  - Tự động xác định số nghiệm thực $N(m)$ trên từng khoảng mở $(y_i; y_{i+1})$.
  - Tự động xác định số nghiệm và số tiếp điểm (nghiệm kép) tại chính xác các mốc $m = y_i$.
  - Xuất ra payload phục vụ in kết luận biện luận tự động.
- [ ] **[Tangent.Solver]:** Động cơ tính tiếp tuyến:
  - Tiếp tuyến tại điểm $x_0$: xuất hệ số góc $k$ và phương trình $y = ax + b$.
  - Tiếp tuyến theo hệ số góc $k$: tìm tất cả hoành độ tiếp điểm thỏa mãn $f'(x) = k$.
  - Tiếp tuyến đi qua điểm ngoài $A(x_A; y_A)$: giải phương trình tiếp xúc tìm số lượng tiếp tuyến kẻ được từ $A$.

### Nhóm 4: Đóng gói Payload Bảng Biến Thiên Sư phạm (Pedagogical Table Exporter)
- [ ] **[Export.TopologyNodes]:** Chuẩn hóa danh sách mốc hoành độ $X_{\text{nodes}}$ bao gồm cực trị, tiệm cận đứng, và điểm biên.
- [ ] **[Export.SignSequence]:** Tự động xác định dấu đạo hàm trên từng khoảng bằng phương pháp thử điểm đại diện (Test-Point Sign Sampling).
- [ ] **[Export.HeightLevels]:** Gán nhãn cao độ tương đối cho hàng $f(x)$: `+H` (cực đại), `-H` (cực tiểu), `+\infty`, `-\infty`, `||` để frontend dễ dàng sinh mũi tên tăng/giảm đẹp mắt.
- [ ] **[Export.TkzTabCompatibility]:** Cung cấp bộ adapter sinh dữ liệu sẵn sàng nạp trực tiếp vào `\tkzTabInit`, `\tkzTabLine`, `\tkzTabVar` của gói `tkz-tab`.
