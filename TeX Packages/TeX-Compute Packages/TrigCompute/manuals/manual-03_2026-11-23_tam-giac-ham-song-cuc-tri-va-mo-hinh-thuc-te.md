# TẬP 3: GIẢI TAM GIÁC, HÀM SÓNG, CỰC TRỊ & MÔ HÌNH THỰC TẾ

Tập tài liệu này cung cấp hướng dẫn chi tiết cho 4 lệnh chuyên sâu của `fasttrig`:
* **`\TrigTriangle`:** Giải toàn diện tam giác phẳng (tự động tính 19 yếu tố hình học).
* **`\TrigWave`:** Khảo sát hàm sóng tuần hoàn và dao động điều hòa $y = A\cos(\omega x + \varphi) + C$.
* **`\TrigExtrema`:** Tìm giá trị lớn nhất (GTLN), giá trị nhỏ nhất (GTNN) và tập giá trị trên đoạn.
* **`\TrigModel`:** Mô hình hóa các bài toán thực tế (Vòng quay đu quay Ferris, Đo chiều cao tháp, Dao động điều hòa).

---

<a id="cmd-trigtriangle"></a>
### 1. `\TrigTriangle` — Giải Tam Giác Phẳng Toàn Diện & Tự Động

* **Công dụng:** Tự động phát hiện và giải quyết 5 trường hợp giải tam giác phẳng SGK (cạnh-cạnh-cạnh SSS, cạnh-góc-cạnh SAS, góc-cạnh-góc ASA/AAS, tam giác vuông, và cạnh-cạnh-góc SSA có phân nhánh nhọn/tù), tính toán trọn bộ 19 đại lượng hình học dưới dạng căn thức phân số chính xác hoặc số thực.
* **Cách gọi:** Hỗ trợ 2 cách viết (Dual-Entry).

#### Cú pháp chuẩn
```latex
% Trường hợp biết 2 cạnh và góc xen giữa (SAS):
\TrigTriangle{t1}[b=8, c=5, A=60deg]

% Trường hợp tam giác vuông tại đỉnh C:
\TrigTriangle{t2}[a=3, b=4, right-at=C]

% Trường hợp SSA (biết 2 cạnh và 1 góc đối diện):
\TrigTriangle{t3}[a=5, b=8, A=30deg, branch=acute]
```

#### Bảng Khóa Tham Số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| `a`, `b`, `c` | Số thực $> 0$ | *(trống)* | Độ dài các cạnh đối diện tương ứng với các đỉnh $A, B, C$. |
| `A`, `B`, `C` | Số đo kèm đuôi `deg` | *(trống)* | Số đo góc tại các đỉnh $A, B, C$ (ví dụ: `A=60deg` hoặc `C=90deg`). |
| `right-at` | `A`, `B`, `C` | *(trống)* | Khai báo nhanh góc vuông tại đỉnh đã chỉ định (tương đương gán góc đó bằng $90^\circ$). |
| `branch` | `acute`, `obtuse` | `acute` | Lựa chọn nghiệm góc nhọn (`acute`) hoặc góc tù (`obtuse`) khi rơi vào trường hợp SSA có 2 nghiệm. |
| `vertices` | Danh sách 3 đỉnh | `A,B,C` | Đổi tên 3 đỉnh tam giác (ví dụ: `vertices={M,N,P}`). |

#### Thuộc tính hay dùng nhất sau khi chạy
* `<id>.a`, `<id>.b`, `<id>.c`: Độ dài 3 cạnh (dạng căn thức hoặc số nguyên).
* `<id>.A`, `<id>.B`, `<id>.C`: Số đo 3 góc tính theo độ.
* `<id>.area`: Diện tích tam giác $S$ (dạng căn thức phân số tối giản).
* `<id>.perimeter`: Chu vi tam giác $2p$.
* `<id>.semi_perimeter`: Nửa chu vi $p$.
* `<id>.R`: Bán kính đường tròn ngoại tiếp $R = \frac{abc}{4S}$.
* `<id>.r`: Bán kính đường tròn nội tiếp $r = \frac{S}{p}$.
* `<id>.ha`, `<id>.hb`, `<id>.hc`: Độ dài 3 đường cao xuất phát từ $A, B, C$.
* `<id>.ma`, `<id>.mb`, `<id>.mc`: Độ dài 3 đường trung tuyến.
* `<id>.la`, `<id>.lb`, `<id>.lc`: Độ dài 3 đường phân giác trong.
* `<id>.is_right`: Nhận `true` nếu là tam giác vuông.
* `<id>.has_two_solutions`: Nhận `true` nếu rơi vào trường hợp SSA có 2 khả năng hình học.

#### Ví dụ Tự chạy (Copy–Paste Ready)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

% Giải tam giác khi biết b = 8, c = 5 và góc A = 60 độ
\TrigTriangle{ABC}[b=8, c=5, A=60deg]

Cho tam giác $ABC$ có $b = 8$, $c = 5$ và góc $A = 60^\circ$:
\begin{itemize}
  \item Độ dài cạnh $a$: $a = \TrigVal{ABC.a}$.
  \item Diện tích tam giác: $S = \TrigVal{ABC.area}\text{ (đvdt)}$.
  \item Bán kính đường tròn ngoại tiếp: $R = \TrigVal{ABC.R}$.
  \item Bán kính đường tròn nội tiếp: $r = \TrigVal{ABC.r}$.
  \item Độ dài đường cao hạ từ $A$: $h_a = \TrigVal{ABC.ha}$.
  \item Độ dài đường trung tuyến hạ từ $A$: $m_a = \TrigVal{ABC.ma}$.
\end{itemize}

\end{document}
```
> **Kết quả PDF dự kiến:**
> * Độ dài cạnh $a$: $7$.
> * Diện tích tam giác: $10\sqrt{3}\text{ (đvdt)}$.
> * Bán kính đường tròn ngoại tiếp: $\frac{7\sqrt{3}}{3}$.
> * Bán kính đường tròn nội tiếp: $\sqrt{3}$.
> * Độ dài đường cao hạ từ $A$: $h_a = \frac{20\sqrt{3}}{7}$.
> * Độ dài đường trung tuyến hạ từ $A$: $m_a = \frac{\sqrt{129}}{2}$.

> [!WARNING]
> Nếu dữ liệu 3 cạnh nhập vào vi phạm bất đẳng thức tam giác (ví dụ `a=2, b=3, c=6` có $a+b < c$), gói sẽ kích hoạt thông báo lỗi `invalid-triangle-data` và dừng tiến trình tính toán để báo cho tác giả.

---

<a id="cmd-trigwave"></a>
### 2. `\TrigWave` — Khảo Sát Hàm Sóng & Dao Động Điều Hòa

* **Công dụng:** Tự động phân tích biểu thức dao động điều hòa dạng $y = A\sin(\omega x + \varphi) + C$ hoặc $y = A\cos(\omega x + \varphi) + C$, bóc tách biên độ $A$, tần số góc $\omega$, chu kỳ $T$, pha ban đầu $\varphi$, độ dời trục đối xứng, mốc cực đại/cực tiểu và tính chẵn lẻ.
* **Cách gọi:** Hỗ trợ 2 cách viết (Dual-Entry).

#### Cú pháp chuẩn
```latex
% Khảo sát sóng điều hòa theo biến x:
\TrigWave{w1}[expr={ 2*sin(2*x - pi/3) + 1 }, var=x]

% Khảo sát hàm số lượng giác cơ bản:
\TrigWave{w2}[expr={ tan(x) }, var=x]
```

#### Bảng Khóa Tham Số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`expr`** | Biểu thức hàm số lượng giác | *(bắt buộc)* | Toàn bộ chuỗi hàm số (ví dụ: `expr={ 3*cos(2*pi*t - pi/6) + 2 }`). |
| `var` | Ký hiệu biến số | `x` | Tên biến số xuất hiện trong biểu thức (ví dụ: `x` hoặc `t`). |

#### Thuộc tính hay dùng nhất sau khi chạy
* `<id>.func`: Tên hàm lượng giác chủ đạo (`sin`, `cos`, `tan`, `cot`).
* `<id>.amplitude`: Biên độ dao động $A$ ($A > 0$).
* `<id>.period`: Chu kỳ tuần hoàn $T = \frac{2\pi}{\omega}$ (dạng phân số có $\pi$).
* `<id>.y_min`, `<id>.y_max`: Giá trị cực tiểu và cực đại của dao động ($C \pm A$).
* `<id>.parity`: Tính chẵn lẻ (`even` là chẵn, `odd` là lẻ, `neither` là không chẵn không lẻ).

#### Ví dụ Tự chạy (Copy–Paste Ready)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

% Khảo sát phương trình dao động y = 2*sin(2x - pi/3) + 1
\TrigWave{wave1}[expr={ 2*sin(2*x - pi/3) + 1 }, var=x]

Khảo sát hàm sóng $y = 2\sin\left(2x - \frac{\pi}{3}\right) + 1$:
\begin{itemize}
  \item Biên độ dao động: $A = \TrigPrint{wave1.amplitude}$.
  \item Chu kỳ tuần hoàn: $T = \TrigPrint{wave1.period}$.
  \item Giá trị nhỏ nhất: $y_{\min} = \TrigPrint{wave1.y_min}$.
  \item Giá trị lớn nhất: $y_{\max} = \TrigPrint{wave1.y_max}$.
  \item Tập giá trị của hàm số: $[\TrigPrint{wave1.y_min};\, \TrigPrint{wave1.y_max}]$.
\end{itemize}

\end{document}
```
> **Kết quả PDF dự kiến:**
> * Biên độ dao động: $A = 2$.
> * Chu kỳ tuần hoàn: $T = \pi$.
> * Giá trị nhỏ nhất: $y_{\min} = -1$.
> * Giá trị lớn nhất: $y_{\max} = 3$.
> * Tập giá trị của hàm số: $[-1;\, 3]$.

---

<a id="cmd-trigextrema"></a>
### 3. `\TrigExtrema` — Tìm Giá Trị Lớn Nhất & Giá Trị Nhỏ Nhất Trên Đoạn

* **Công dụng:** Tự động tìm giá trị lớn nhất (GTLN, Max), giá trị nhỏ nhất (GTNN, Min) và đoạn giá trị của hàm lượng giác bậc nhất, bậc hai hoặc phân thức hữu tỉ trên toàn bộ tập xác định $\mathbb{R}$ hoặc trên một đoạn giới hạn $[a, b]$.
* **Cách gọi:** Hỗ trợ 2 cách viết (Dual-Entry).

#### Cú pháp chuẩn
```latex
% Tìm cực trị của phân thức lượng giác trên R:
\TrigExtrema{ex1}[expr={(sin(x) + 2*cos(x) + 1)/(sin(x) + cos(x) + 2)}, var=x]

% Tìm cực trị của hàm bậc hai trên đoạn [0, pi/3]:
\TrigExtrema{ex2}[expr={ 2*sin(x)^2 - 2*sin(x) + 3 }, domain={[0, pi/3]}]
```

#### Bảng Khóa Tham Số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`expr`** | Biểu thức hàm số | *(bắt buộc)* | Chuỗi biểu thức hàm số lượng giác cần tìm GTLN, GTNN. |
| `var` | Ký hiệu biến số | `x` | Tên biến số lượng giác. |
| `domain` | Đoạn số học `[a, b]` | *(toàn bộ R)* | Giới hạn đoạn đóng cần khảo sát (ví dụ: `domain={[0, pi/3]}`). |

#### Thuộc tính hay dùng nhất sau khi chạy
* `<id>.max`: Giá trị lớn nhất tìm được (dạng số hoặc căn thức).
* `<id>.min`: Giá trị nhỏ nhất tìm được.
* `<id>.range_tex`: Tập giá trị hoàn chỉnh định dạng theo chuẩn SGK, ví dụ: `[-2; 1]`.

#### Ví dụ Tự chạy (Copy–Paste Ready)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

% 1. Tìm cực trị của phân thức lượng giác trên toàn R
\TrigExtrema{exP}[expr={(sin(x) + 2*cos(x) + 1)/(sin(x) + cos(x) + 2)}, var=x]

% 2. Tìm cực trị của tam thức bậc hai trên đoạn [0, pi/3]
\TrigExtrema{exQ}[expr={ 2*sin(x)^2 - 2*sin(x) + 3 }, domain={[0, pi/3]}]

\begin{enumerate}
  \item Xét hàm số $y = \frac{\sin x + 2\cos x + 1}{\sin x + \cos x + 2}$ trên $\mathbb{R}$:
  \begin{itemize}
    \item Giá trị lớn nhất: $\max y = \TrigPrint{exP.max}$.
    \item Giá trị nhỏ nhất: $\min y = \TrigPrint{exP.min}$.
    \item Tập giá trị của hàm số là: $\TrigPrint{exP.range_tex}$.
  \end{itemize}

  \item Xét hàm số $f(x) = 2\sin^2 x - 2\sin x + 3$ trên đoạn $\left[0; \frac{\pi}{3}\right]$:
  \begin{itemize}
    \item Giá trị lớn nhất: $\max f(x) = \TrigPrint{exQ.max}$.
    \item Giá trị nhỏ nhất: $\min f(x) = \TrigPrint{exQ.min}$.
  \end{itemize}
\end{enumerate}

\end{document}
```
> **Kết quả PDF dự kiến:**
> 1. Phân thức lượng giác trên $\mathbb{R}$: $\max y = 1$, $\min y = -2$, tập giá trị $[-2;\, 1]$.
> 2. Tam thức trên đoạn $\left[0; \frac{\pi}{3}\right]$: $\max f(x) = 3$ (đạt được tại $x = 0$), $\min f(x) = 2.5$ (đạt được khi $\sin x = \frac{1}{2}$, tức $x = \frac{\pi}{6}$).

> [!WARNING]
> Nếu biểu thức phân thức có mẫu số có thể triệt tiêu bằng $0$ trên tập khảo sát (ví dụ `expr={(sin(x)+1)/(sin(x)+cos(x)+1)}`), gói sẽ kích hoạt cảnh báo lỗi `zero-denominator-extrema` và dừng xử lý để tránh chia cho $0$.

---

<a id="cmd-trigmodel"></a>
### 4. `\TrigModel` — Mô Hình Hóa Bài Toán Lượng Giác Thực Tế

* **Công dụng:** Tự động giải toán mô hình thực tế xuất hiện trong SGK Toán 10 & 11 mới:
  * **Vòng quay đu quay Ferris (`ferris-wheel`):** Tính độ cao cabin theo thời gian, thời điểm đầu tiên đạt độ cao mục tiêu, độ cao cao nhất/thấp nhất.
  * **Đo chiều cao tháp (`tower-height`):** Đo gián tiếp chiều cao tháp qua khoảng cách chân đo $d$ và 2 góc nâng $\alpha_1, \alpha_2$ kèm chiều cao mắt ngắm.
  * **Dao động điều hòa (`harmonic`):** Khớp hàm lượng giác thực nghiệm từ chu kỳ và biên độ.
* **Cách gọi:** Hỗ trợ 2 cách viết (Dual-Entry).

#### Cú pháp chuẩn
```latex
% Mô hình vòng quay đu quay Ferris:
\TrigModel{m1}[type=ferris-wheel, radius=25, center-height=28, period=120, start-pos=bottom, target-height=40.5]

% Mô hình đo chiều cao tháp bằng 2 góc nâng:
\TrigModel{m2}[type=tower-height, base-dist=50, angle1=30deg, angle2=45deg, eye-height=0]
```

#### Bảng Khóa Tham Số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`type`** | `ferris-wheel`, `tower-height`, `harmonic` | *(bắt buộc)* | Kịch bản bài toán thực tế cần mô hình hóa. |
| `radius` / `amplitude` | Số thực $> 0$ | `0` | Bán kính vòng quay đu quay hoặc biên độ dao động. |
| `center-height` / `shift` | Số thực | `0` | Độ cao tâm trục quay so với mặt đất hoặc độ dời vị trí cân bằng. |
| `period` | Số thực $> 0$ | `0` | Thời gian đi hết 1 vòng quay (giây hoặc phút). |
| `start-pos` | `bottom`, `top` | `bottom` | Vị trí cabin lúc hành khách bắt đầu bấm giờ ($t=0$). |
| `target-height` | Số thực | `0` | Độ cao mục tiêu cần tính thời gian chạm tới. |
| `base-dist` | Số thực $> 0$ | `0` | Khoảng cách giữa 2 điểm quan sát khi đo chiều cao tháp ($d$). |
| `angle1`, `angle2` | Góc kèm đuôi `deg` | `0deg` | 2 góc nâng quan sát đỉnh tháp từ 2 vị trí đo. |
| `eye-height` | Số thực $\ge 0$ | `0` | Chiều cao của giác kế hoặc tầm mắt người ngắm. |

#### Thuộc tính hay dùng nhất sau khi chạy
* `<id>.first_time`: Thời điểm đầu tiên $t > 0$ đạt độ cao mục tiêu `target-height`.
* `<id>.max_val`, `<id>.min_val`: Độ cao lớn nhất và nhỏ nhất của cabin so với mặt đất.
* `<id>.height`: Chiều cao giải tích chính xác tính được của tháp trong bài toán giác kế.

#### Ví dụ Tự chạy (Copy–Paste Ready)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

% 1. Bài toán đu quay Ferris
\TrigModel{Ferris}[
  type=ferris-wheel,
  radius=25,
  center-height=28,
  period=120,
  start-pos=bottom,
  target-height=40.5
]

% 2. Bài toán đo chiều cao tháp
\TrigModel{Thap}[
  type=tower-height,
  base-dist=50,
  angle1=30deg,
  angle2=45deg,
  eye-height=0
]

\begin{enumerate}
  \item \textbf{Bài toán Đu quay Ferris:}
  Một vòng đu quay có bán kính $25\text{ m}$, trục quay cách mặt đất $28\text{ m}$, quay đều 1 vòng hết $120\text{ giây}$. Hành khách bước vào cabin tại vị trí thấp nhất ($t=0$).
  \begin{itemize}
    \item Độ cao thấp nhất của cabin: $\TrigPrint{Ferris.min_val}\text{ m}$.
    \item Độ cao cao nhất của cabin: $\TrigPrint{Ferris.max_val}\text{ m}$.
    \item Thời điểm đầu tiên cabin đạt độ cao $40.5\text{ m}$: $t = \TrigPrint{Ferris.first_time}\text{ giây}$.
  \end{itemize}

  \item \textbf{Bài toán Đo chiều cao tháp:}
  Từ hai điểm trên mặt đất cách nhau $50\text{ m}$, người ta đo được góc nâng lên đỉnh tháp lần lượt là $30^\circ$ và $45^\circ$.
  \begin{itemize}
    \item Chiều cao giải tích của tháp là: $h = \TrigVal{Thap.height}\text{ m}$.
  \end{itemize}
\end{enumerate}

\end{document}
```
> **Kết quả PDF dự kiến:**
> 1. Đu quay Ferris: Độ cao thấp nhất là $28 - 25 = 3\text{ m}$; độ cao cao nhất là $28 + 25 = 53\text{ m}$; thời điểm đầu tiên đạt $40.5\text{ m}$ là sau đúng $40\text{ giây}$.
> 2. Chiều cao tháp: $h = 25 + 25\sqrt{3}\text{ m} \approx 68.3\text{ m}$.

---
*Tiếp theo: Mời bạn xem [Tập 4: Phương Trình, Biện Luận Tham Số, BPT & Đại Số Họ Nghiệm](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-04_2026-11-23_phuong-trinh-tham-so-bat-phuong-trinh-va-ho-nghiem.md).*
