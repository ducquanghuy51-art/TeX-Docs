# TẬP 2: GÓC LƯỢNG GIÁC, BIẾN ĐỔI ĐẲNG THỨC & TRUY XUẤT DỮ LIỆU

Tập tài liệu này cung cấp hướng dẫn chi tiết cho 9 lệnh nền tảng của `fasttrig`:
* **Phần A — Góc & Quy đổi (3 lệnh):** `\TrigAngle`, `\TrigFromValue`, `\TrigConvert`.
* **Phần B — Biến đổi & Kiểm chứng Đẳng thức (3 lệnh):** `\TrigReduce`, `\TrigIdentity`, `\TrigVerify`.
* **Phần C — Bộ Ba Truy xuất Dữ liệu (3 lệnh):** `\TrigVal`, `\TrigPrint`, `\TrigGet`.

---

## Phần A: Phân Tích Góc Lượng Giác & Quy Đổi Đơn Vị

<a id="cmd-trigangle"></a>
### 1. `\TrigAngle` — Phân Tích Góc Lượng Giác & Tính Toán Bốn Giá Trị Cơ Sở

* **Công dụng:** Khởi tạo một đối tượng góc lượng giác từ số đo độ hoặc radian, tự động chuẩn hóa về khoảng chính, xác định góc phần tư và tính toán chính xác 4 giá trị $\sin, \cos, \tan, \cot$ dưới dạng căn thức phân số SGK.
* **Cách gọi:** Hỗ trợ 2 cách viết (Dual-Entry).

#### Cú pháp chuẩn
```latex
% Cách viết tối giản (dùng ngay cho 80% tình huống):
\TrigAngle{alpha}[angle=150, unit=deg]

% Cách viết đầy đủ các khóa:
\TrigAngle{alpha}[angle=150, unit=deg, principal-range=symmetric]
% Hoặc dùng cách viết thuần khóa:
\TrigAngle[id=alpha, angle={5*pi/6}, unit=rad, principal-range=positive]
```

#### Bảng Khóa Tham Số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`angle`** | Số nguyên, số thực hoặc biểu thức $\pi$ | *(bắt buộc)* | Số đo góc cần phân tích (ví dụ: `150`, `-45`, `{3*pi/4}`). |
| `unit` | `auto`, `deg`, `rad` | `auto` | Đơn vị đo góc. Khi để `auto`, nếu chuỗi có chứa chữ `pi` hệ thống tự hiểu là radian, ngược lại là độ. |
| `principal-range` | `symmetric`, `positive` | `symmetric` | Miền quy chuẩn góc chính: `symmetric` quy về $(-\pi, \pi]$ (hoặc $(-180^\circ, 180^\circ]$); `positive` quy về $[0, 2\pi)$ (hoặc $[0, 360^\circ)$). |

#### Thuộc tính hay dùng nhất sau khi chạy
* `<id>.deg`: Số đo góc quy đổi theo độ kèm ký hiệu $^\circ$.
* `<id>.rad`: Biểu thức góc theo radian (phân số nhân $\pi$).
* `<id>.quadrant`: Góc phần tư hình học ($1, 2, 3, 4$ hoặc $0$ nếu nằm trên trục).
* `<id>.sin`: Giá trị $\sin$ dạng căn thức phân số chính xác.
* `<id>.cos`: Giá trị $\cos$ dạng căn thức phân số chính xác.
* `<id>.tan`: Giá trị $\tan$ dạng căn thức phân số (hoặc nhãn không xác định nếu góc kỳ dị).
* `<id>.cot`: Giá trị $\cot$ dạng căn thức phân số.

#### Ví dụ Tự chạy (Copy–Paste Ready)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

% Phân tích góc 150 độ
\TrigAngle{g1}[angle=150, unit=deg]

Góc lượng giác $\alpha = \TrigPrint{g1.deg}$ ($\alpha = \TrigPrint{g1.rad}\text{ rad}$):
\begin{itemize}
  \item Điểm ngọn thuộc góc phần tư: \textbf{thứ \TrigVal{g1.quadrant}}.
  \item $\sin \alpha = \TrigPrint{g1.sin}$.
  \item $\cos \alpha = \TrigPrint{g1.cos}$.
  \item $\tan \alpha = \TrigPrint{g1.tan}$.
  \item $\cot \alpha = \TrigPrint{g1.cot}$.
\end{itemize}

\end{document}
```
> **Kết quả PDF dự kiến:**
> * Góc lượng giác $\alpha = 150^\circ$ ($\alpha = \frac{5\pi}{6}\text{ rad}$).
> * Điểm ngọn thuộc góc phần tư: **thứ 2**.
> * $\sin \alpha = \frac{1}{2}$.
> * $\cos \alpha = -\frac{\sqrt{3}}{2}$.
> * $\tan \alpha = -\frac{\sqrt{3}}{3}$.
> * $\cot \alpha = -\sqrt{3}$.

> [!TIP]
> Hệ thống hỗ trợ tính toán chính xác tuyệt đối cho toàn bộ các góc đặc biệt là bội của $15^\circ$ (tức $\frac{\pi}{12}$), bao gồm $15^\circ$, $75^\circ$, $105^\circ$, v.v. Các giá trị như $\sin 15^\circ = \frac{\sqrt{6}-\sqrt{2}}{4}$ được hiển thị đẹp mắt theo chuẩn SGK.

---

<a id="cmd-trigfromvalue"></a>
### 2. `\TrigFromValue` — Suy Diễn Giá Trị Lượng Giác Từ Một Giá Trị Đã Biết

* **Công dụng:** Cho biết giá trị của 1 hàm lượng giác (ví dụ $\cos x = -\frac{3}{5}$) và góc phần tư của góc $x$, tự động áp dụng các hằng đẳng thức cơ bản để suy ra chính xác 3 giá trị lượng giác còn lại và góc lượng giác cơ sở.
* **Cách gọi:** Hỗ trợ 2 cách viết (Dual-Entry).

#### Cú pháp chuẩn
```latex
% Cách viết tối giản:
\TrigFromValue{gocX}[given={cos=-3/5}, quadrant=2]

% Cách viết đầy đủ các khóa:
\TrigFromValue{gocX}[given={sin=1/2}, quadrant=1, var=x, eval=exact]
```

#### Bảng Khóa Tham Số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`given`** | `func=val` | *(bắt buộc)* | Cặp hàm và giá trị đã cho (ví dụ: `given={cos=-3/5}`, `given={sin=1/3}`). |
| `quadrant` | `1`, `2`, `3`, `4` | `1` | Góc phần tư quy ước của góc để xác định chính xác dấu của căn thức. |
| `range` | Đoạn hoặc khoảng | *(trống)* | Khoảng giới hạn của biến (ví dụ: `range={(pi/2, pi)}`). |
| `var` | Tên biến | `x` | Tên biến số lượng giác hiển thị. |
| `eval` | `exact`, `numeric` | `exact` | Chế độ tính toán: `exact` giữ nguyên căn thức phân số tối giản; `numeric` cho ra số thập phân. |

#### Thuộc tính hay dùng nhất sau khi chạy
* `<id>.sin`, `<id>.cos`, `<id>.tan`, `<id>.cot`: 4 giá trị lượng giác sau khi suy diễn dấu.
* `<id>.quadrant`: Góc phần tư được chọn.
* `<id>.given_func`: Tên hàm lượng giác đã cho ban đầu.

#### Ví dụ Tự chạy (Copy–Paste Ready)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

% Cho biết cos(x) = -3/5 với x thuộc góc phần tư thứ II
\TrigFromValue{myA}[given={cos=-3/5}, quadrant=2]

Cho $\cos x = -\frac{3}{5}$ với $x$ thuộc góc phần tư thứ II. Ta có:
\begin{align*}
  \sin x &= \TrigPrint{myA.sin}, \\
  \tan x &= \TrigPrint{myA.tan}, \\
  \cot x &= \TrigPrint{myA.cot}.
\end{align*}

\end{document}
```
> **Kết quả PDF dự kiến:**
> * $\sin x = \frac{4}{5}$.
> * $\tan x = -\frac{4}{3}$.
> * $\cot x = -\frac{3}{4}$.

> [!WARNING]
> Nếu giá trị của `sin` hoặc `cos` nhập vào nằm ngoài đoạn $[-1, 1]$ (ví dụ `given={sin=2}`), gói sẽ phát thông báo lỗi `invalid-trig-value` và dừng biên dịch để tránh tính toán sai lệch.

---

<a id="cmd-trigconvert"></a>
### 3. `\TrigConvert` — Chuyển Đổi Đơn Vị Đo Góc (Độ, Radian, DMS)

* **Công dụng:** Chuyển đổi qua lại giữa số đo độ lục phân ($^\circ$), radian (dạng phân số có $\pi$) và độ-phút-giây (DMS). Có thể in trực tiếp ra tài liệu hoặc lưu vào đối tượng để dùng lại.
* **Cách gọi:** Hỗ trợ 2 cách viết (Dual-Entry). Nếu không truyền tên đối tượng, lệnh sẽ in thẳng kết quả ra tài liệu.

#### Cú pháp chuẩn
```latex
% In trực tiếp ra văn bản:
\TrigConvert[angle=45, to=rad]

% Lưu vào đối tượng mang tên c1 để dùng sau:
\TrigConvert{c1}[angle=45, to=rad]
```

#### Bảng Khóa Tham Số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`angle`** | Số đo góc hoặc chuỗi | *(bắt buộc)* | Góc đầu vào. Nếu có chữ `pi` hệ thống hiểu là radian; nếu là số thuần hệ thống hiểu là độ. |
| `to` | `rad`, `deg`, `dms` | `rad` | Đơn vị đo đích cần chuyển đổi sang. |
| `print` | `true`, `false` | Tự động | Bật/tắt việc in trực tiếp ra tài liệu (`true` khi không có ID). |
| `id` | Tên đối tượng | *(trống)* | Định danh lưu trữ kết quả. |

#### Thuộc tính hay dùng nhất sau khi chạy
* `<id>.deg`: Chuỗi số đo độ (kèm ký hiệu $^\circ$).
* `<id>.rad`: Chuỗi số đo radian (phân số tối giản có chứa $\pi$).
* `<id>.dms`: Chuỗi số đo độ, phút, giây dạng $D^\circ M' S''$.
* `<id>.result`: Chuỗi kết quả theo đúng đơn vị của khóa `to`.

#### Ví dụ Tự chạy (Copy–Paste Ready)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\begin{itemize}
  \item Đổi $45^\circ$ sang radian: $\TrigConvert[angle=45, to=rad]$.
  \item Đổi $\frac{2\pi}{3}$ sang độ: $\TrigConvert[angle={2*pi/3}, to=deg]$.
  \item Đổi $120.5^\circ$ sang độ-phút-giây: $\TrigConvert[angle=120.5, to=dms]$.
\end{itemize}

\end{document}
```
> **Kết quả PDF dự kiến:**
> * Đổi $45^\circ$ sang radian: $\frac{\pi}{4}$.
> * Đổi $\frac{2\pi}{3}$ sang độ: $120^\circ$.
> * Đổi $120.5^\circ$ sang độ-phút-giây: $120^\circ 30' 0''$.

---

## Phần B: Biến Đổi & Kiểm Chứng Đẳng Thức Lượng Giác

<a id="cmd-trigreduce"></a>
### 4. `\TrigReduce` — Rút Gọn Biểu Thức & Hạ Chu Kỳ Tuần Hoàn

* **Công dụng:** Tự động triệt tiêu các bội số nguyên của chu kỳ $2\pi$ hoặc $\pi$, áp dụng công thức cung hơn kém, phụ, bù, đối để đưa biểu thức lượng giác lớn về dạng góc nhọn góc phần tư I tối giản.
* **Cách gọi:** Hỗ trợ 2 cách viết (Dual-Entry).

#### Cú pháp chuẩn
```latex
\TrigReduce{red1}[expr={ sin(pi/2 + x) + cos(pi - x) }, var=x]
```

#### Bảng Khóa Tham Số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`expr`** | Biểu thức toán học | *(bắt buộc)* | Chuỗi biểu thức chứa các cung liên kết cần rút gọn (ví dụ: `expr={ sin(pi/2 + x) + cos(pi - x) }`). |
| `var` | Tên biến số | `x` | Ký hiệu biến số xuất hiện trong biểu thức. |

#### Thuộc tính hay dùng nhất sau khi chạy
* `<id>.result`: Biểu thức sau khi đã rút gọn chu kỳ và cung liên kết.
* `<id>.source`: Biểu thức gốc ban đầu.

#### Ví dụ Tự chạy (Copy–Paste Ready)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

% Rút gọn các biểu thức chứa cung liên kết
\TrigReduce{r1}[expr={ sin(pi/2 + x) + cos(pi - x) }, var=x]

Rút gọn biểu thức lượng giác:
$$ \sin\left(\frac{\pi}{2} + x\right) + \cos(\pi - x) = \TrigPrint{r1.result} $$

\end{document}
```
> **Kết quả PDF dự kiến:**
> * $\sin\left(\frac{\pi}{2} + x\right) + \cos(\pi - x) = 0$.

---

<a id="cmd-trigidentity"></a>
### 5. `\TrigIdentity` — Khai Triển & Biến Đổi Hằng Đẳng Thức Lượng Giác

* **Công dụng:** Tự động áp dụng các nhóm công thức lượng giác SGK: công thức biến đổi tích thành tổng, tổng thành tích, góc nhân đôi, hạ bậc, góc nhân ba.
* **Cách gọi:** Hỗ trợ 2 cách viết (Dual-Entry).

#### Cú pháp chuẩn
```latex
% Biến đổi tổ hợp tuyến tính a*sin(x) + b*cos(x) về dạng điều hòa:
\TrigIdentity{id1}[op=harmonic, expr={ sin(x) + sqrt(3)*cos(x) }]

% Biến đổi công thức hạ bậc:
\TrigIdentity{id2}[op=power-reduce, expr={ sin(x)^2 }]
```

#### Bảng Khóa Tham Số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`op`** | `harmonic`, `power-reduce` | `harmonic` | Tên nhóm công thức biến đổi cần áp dụng: `harmonic` đưa $a\sin x + b\cos x$ về dạng $R\sin(x+\varphi)$; `power-reduce` hạ bậc $\sin^2 x, \cos^2 x$. |
| **`expr`** | Biểu thức hàm số | *(bắt buộc)* | Biểu thức cần biến đổi. |
| `target` | `sin`, `cos` | `sin` | Hướng biến đổi ưu tiên khi đưa về dạng điều hòa. |

#### Thuộc tính hay dùng nhất sau khi chạy
* `<id>.result`: Biểu thức vế phải sau khi áp dụng công thức biến đổi.
* `<id>.amplitude`: Biên độ $R = \sqrt{a^2+b^2}$ trong biến đổi điều hòa.
* `<id>.phase`: Góc pha $\varphi$ dạng phân số có chứa $\pi$.

#### Ví dụ Tự chạy (Copy–Paste Ready)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

% Biến đổi điều hòa: sin(x) + sqrt(3)*cos(x)
\TrigIdentity{t1}[op=harmonic, expr={ sin(x) + sqrt(3)*cos(x) }]

% Biến đổi hạ bậc: sin(x)^2
\TrigIdentity{t2}[op=power-reduce, expr={ sin(x)^2 }]

Áp dụng công thức biến đổi lượng giác:
\begin{align*}
  \sin x + \sqrt{3}\cos x &= \TrigPrint{t1.result}, \\
  \sin^2 x &= \TrigPrint{t2.result}.
\end{align*}

\end{document}
```
> **Kết quả PDF dự kiến:**
> * $\sin x + \sqrt{3}\cos x = 2\sin\left(x + \frac{\pi}{3}\right)$.
> * $\sin^2 x = \frac{1 - \cos(2x)}{2}$.

---

<a id="cmd-trigverify"></a>
### 6. `\TrigVerify` — Kiểm Chứng Tính Đúng Đắn Của Đẳng Thức Lượng Giác

* **Công dụng:** Kiểm định một khẳng định đẳng thức toán học $LHS = RHS$ bằng thuật toán lấy mẫu ngẫu nhiên chính xác cao trên miền xác định hợp lệ (tự động loại bỏ các điểm kỳ dị của mẫu số).
* **Cách gọi:** Hỗ trợ 2 cách viết (Dual-Entry).

#### Cú pháp chuẩn
```latex
\TrigVerify{v1}[lhs={ sin(2*x)/(1 + cos(2*x)) }, rhs={ tan(x) }, var=x]
\TrigVerify{v2}[context=triangle, lhs={ sin(A) + sin(B) + sin(C) }, rhs={ 4*cos(A/2)*cos(B/2)*cos(C/2) }]
```

#### Bảng Khóa Tham Số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`lhs`** | Biểu thức vế trái | *(bắt buộc)* | Vế trái của đẳng thức cần kiểm tra. |
| **`rhs`** | Biểu thức vế phải | *(bắt buộc)* | Vế phải của đẳng thức cần kiểm tra. |
| `var` | Tên biến số | `x` | Biến số lượng giác dùng trong hai vế. |
| `context` | `triangle`, trống | *(trống)* | Ngữ cảnh kiểm tra: đặt `triangle` khi kiểm chứng hệ thức trong tam giác $A+B+C=\pi$. |

#### Thuộc tính hay dùng nhất sau khi chạy
* `<id>.holds`: Trả về chuỗi `true` nếu đẳng thức đúng, `false` nếu sai.

#### Ví dụ Tự chạy (Copy–Paste Ready)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

% Kiểm chứng đẳng thức đúng
\TrigVerify{chk1}[lhs={ sin(2*x)/(1 + cos(2*x)) }, rhs={ tan(x) }, var=x]

% Kiểm chứng khẳng định sai
\TrigVerify{chk2}[lhs={ sin(2*x) }, rhs={ 2*sin(x) }, var=x]

Kiểm chứng các khẳng định lượng giác:
\begin{itemize}
  \item Đẳng thức $\frac{\sin(2x)}{1 + \cos(2x)} = \tan x$: Kết quả là \textbf{\TrigVal{chk1.holds}} (Đúng).
  \item Đẳng thức $\sin(2x) = 2\sin x$: Kết quả là \textbf{\TrigVal{chk2.holds}} (Sai).
\end{itemize}

\end{document}
```
> **Kết quả PDF dự kiến:**
> * Đẳng thức $\frac{\sin(2x)}{1 + \cos(2x)} = \tan x$: Kết quả là **true** (Đúng).
> * Đẳng thức $\sin(2x) = 2\sin x$: Kết quả là **false** (Sai).

---

## Phần C: Bộ Ba Truy Xuất Dữ Liệu (`\TrigVal`, `\TrigPrint`, `\TrigGet`)

Sau khi khởi tạo bất kỳ đối tượng toán học nào trong `fasttrig`, toàn bộ dữ liệu đã tính toán được lưu trữ an toàn trong bộ nhớ. Bạn có 3 lệnh công khai chuyên biệt để trích xuất dữ liệu tùy theo ngữ cảnh:

| Tiêu Chí So Sánh | `\TrigVal` | `\TrigPrint` | `\TrigGet` |
| :--- | :--- | :--- | :--- |
| **Bản chất lệnh** | Lệnh mở rộng tức thì (Expandable) | Lệnh in ấn định dạng | Lệnh gán biến |
| **Đầu ra (Output)** | Số thực thô nguyên thủy (`0.5`, `-0.866`) | Mã LaTeX căn thức phân số (`\frac{1}{2}`) | Gán vào lệnh người dùng `\myMacro` |
| **Dùng trong `\fpeval` hoặc TikZ?** | **Rất tốt** (an toàn tuyệt đối) | Không nên dùng (chứa mã căn thức) | Dùng macro sau khi gán |
| **Tự động tính lười?** | Không (yêu cầu thuộc tính đã có sẵn) | Có (tự động tính nếu còn thiếu) | Có (tự động tính khi gán) |

---

<a id="cmd-trigval"></a>
### 7. `\TrigVal` — Truy Xuất Số Thực Nguyên Thủy (Mở Rộng Trực Tiếp)

* **Công dụng:** Trả về trực tiếp số thực thô của thuộc tính mà không bọc thêm bất kỳ định dạng nào. Lệnh an toàn để dùng trong các phép toán của TikZ, PGFPlots hoặc hàm tính `\fpeval{...}`.
* **Cách gọi:** Lệnh nhận đúng 1 tham số có dạng `\TrigVal{<id>.<ten_thuoc_tinh>}`.

#### Cú pháp chuẩn
```latex
\TrigVal{myAngle.sin_fp}
\TrigVal{myAngle.quadrant}
```

#### Ví dụ Tự chạy (Copy–Paste Ready)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\TrigAngle{A}[angle=60, unit=deg]

% Lấy giá trị sin thô (dạng số thực) để nhân đôi bằng \fpeval
Giá trị $\sin 60^\circ$ số thực: \TrigVal{A.sin_fp}.

Độ dài cạnh $c = 10 \cdot \sin 60^\circ$:
$c \approx \fpeval{round(10 * \TrigVal{A.sin_fp}, 3)}$.

\end{document}
```
> **Kết quả PDF dự kiến:**
> * Giá trị $\sin 60^\circ$ số thực: 0.8660254037844386...
> * Độ dài cạnh $c \approx 8.66$.

---

<a id="cmd-trigprint"></a>
### 8. `\TrigPrint` — In Giá Trị Toán Học Định Dạng Đẹp Mắt

* **Công dụng:** Truy xuất và hiển thị giá trị toán học của thuộc tính dưới dạng căn thức phân số chuẩn mực SGK. Tự động kích hoạt cơ chế hoàn tất tính toán nếu thuộc tính đó chưa được sinh ra trước đó.
* **Cách gọi:** Nhận tham số đối tượng và khóa tùy chọn định dạng `\TrigPrint{<id>.<ten_thuoc_tinh>}[<keys>]`.

#### Cú pháp chuẩn
```latex
% In dạng chuẩn mặc định (căn thức phân số tối giản SGK):
\TrigPrint{myAngle.sin}

% In dạng số đo radian / số đo độ:
\TrigPrint{myAngle.rad}
\TrigPrint{myAngle.deg}
```

#### Bảng Khóa Tham Số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| `fmt` | `exact`, `auto`, `raw`, `rad`, `deg`, `dms` | `auto` | Dạng thức hiển thị: `exact` / `auto` giữ căn thức phân số đẹp; `raw` xuất mã LaTeX thô; `deg` hiển thị số đo độ; `rad` hiển thị radian; `dms` hiển thị độ-phút-giây. |

#### Ví dụ Tự chạy (Copy–Paste Ready)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\TrigAngle{ang}[angle=45, unit=deg]

\begin{itemize}
  \item In chính xác căn thức: $\sin 45^\circ = \TrigPrint{ang.sin}$.
  \item In chính xác cosin: $\cos 45^\circ = \TrigPrint{ang.cos}$.
  \item In góc radian tương ứng: $\alpha = \TrigPrint{ang.rad}\text{ rad}$.
  \item Lấy số thập phân làm tròn 3 chữ số: $\sin 45^\circ \approx \fpeval{round(\TrigVal{ang.sin_fp}, 3)}$.
\end{itemize}

\end{document}
```
> **Kết quả PDF dự kiến:**
> * In chính xác căn thức: $\sin 45^\circ = \frac{\sqrt{2}}{2}$.
> * In chính xác cosin: $\cos 45^\circ = \frac{\sqrt{2}}{2}$.
> * In góc radian tương ứng: $\alpha = \frac{\pi}{4}\text{ rad}$.
> * Lấy số thập phân làm tròn 3 chữ số: $\sin 45^\circ \approx 0.707$.

---

<a id="cmd-trigget"></a>
### 9. `\TrigGet` — Lưu Giá Trị Vào Lệnh Tùy Chỉnh (Bảo Vệ Hệ Thống)

* **Công dụng:** Trích xuất giá trị của một thuộc tính và gán trực tiếp vào một lệnh LaTeX người dùng (ví dụ `\myKetQua`) để tái sử dụng nhiều lần mà không phải tính lại.
* **Cách gọi:** Hỗ trợ cú pháp truyền lệnh qua khóa `into=\macro`: `\TrigGet{<id>.<ten_thuoc_tinh>}[into=\macro]`.

#### Cú pháp chuẩn
```latex
\TrigGet{myAngle.sin}[into=\mySinVal]
```

#### Bảng Khóa Tham Số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`into`** | Tên lệnh dạng `\macro` | *(bắt buộc)* | Lệnh sẽ nhận và lưu trữ giá trị trích xuất được. |

#### Cơ Chế Bảo Vệ 15 Macro Hệ Thống Của LaTeX
Để ngăn ngừa tình trạng hỏng cấu trúc tài liệu do gán đè nhầm vào các lệnh cốt lõi, `\TrigGet` tự động kiểm tra và **tuyệt đối từ chối** gán vào 15 lệnh hệ thống sau:
`\def`, `\let`, `\edef`, `\gdef`, `\newcommand`, `\renewcommand`, `\begin`, `\end`, `\relax`, `\par`, `\item`, `\makeatletter`, `\makeatother`, `\protect`, `\usepackage`.
Nếu vi phạm, gói sẽ báo lỗi `protected-macro-target` và dừng biên dịch ngay lập tức.

#### Ví dụ Tự chạy (Copy–Paste Ready)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\TrigAngle{A}[angle=30, unit=deg]

% Gán giá trị sin của góc A vào lệnh \mySin
\TrigGet{A.sin}[into=\mySin]

Giá trị đã gán vào lệnh: $\mySin$.

% Lệnh này có thể tái sử dụng thoải mái trong các công thức toán khác:
$$ 2 \cdot \mySin + 1 = 2 \cdot \frac{1}{2} + 1 = 2 $$

\end{document}
```
> **Kết quả PDF dự kiến:**
> * Giá trị đã gán vào lệnh: $\frac{1}{2}$.
> * Biểu thức toán học hiển thị đầy đủ và chính xác.

---
*Tiếp theo: Mời bạn xem [Tập 3: Giải Tam Giác, Hàm Sóng, Cực Trị & Mô Hình Thực Tế](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-03_2026-11-23_tam-giac-ham-song-cuc-tri-va-mo-hinh-thuc-te.md).*
