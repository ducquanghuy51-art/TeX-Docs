# TẬP 4: PHƯƠNG TRÌNH, THAM SỐ $m$, BẤT PHƯƠNG TRÌNH & ĐẠI SỐ HỌ NGHIỆM

Tập tài liệu này cung cấp hướng dẫn toàn diện cho 7 lệnh giải phương trình và xử lý họ nghiệm của `fasttrig`:
* **Phần A — Phương Trình, Biện Luận Tham Số & BPT (3 lệnh):** `\TrigSolveEq`, `\TrigParamEq`, `\TrigSolveIneq`.
* **Phần B — Đại Số Họ Nghiệm Trên Đường Tròn (4 lệnh):** `\TrigRootSet`, `\TrigCombineRoots`, `\TrigExcludeRoots`, `\TrigFilterDomain`.

---

## Phần A: Phương Trình, Biện Luận Tham Số & Bất Phương Trình

<a id="cmd-trigsolveeq"></a>
### 1. `\TrigSolveEq` — Giải Phương Trình Lượng Giác & Tự Động Xử Lý ĐKXĐ

* **Công dụng:** Tự động giải các dạng phương trình lượng giác SGK: phương trình lượng giác cơ bản ($\sin x = m, \cos x = m, \tan x = m$), phương trình bậc nhất đối với $\sin$ và $\cos$ ($a\sin x + b\cos x = c$), phương trình quy về bậc hai ($a f^2(x) + b f(x) + c = 0$) và phương trình chứa ẩn ở mẫu số (tự động phát hiện và loại trừ nghiệm vi phạm ĐKXĐ).
* **Cách gọi:** Hỗ trợ 2 cách viết (Dual-Entry).

#### Cú pháp chuẩn
```latex
% Phương trình cơ bản:
\TrigSolveEq{pt1}[expr={sin(x) = 1/2}, var=x]

% Phương trình bậc nhất đối với sin và cos:
\TrigSolveEq{pt2}[expr={sin(x) + sqrt(3)*cos(x) = 1}, var=x]

% Phương trình bậc hai:
\TrigSolveEq{pt3}[expr={2*sin(x)^2 - sin(x) = 0}, var=x]
```

#### Bảng Khóa Tham Số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`expr`** | Biểu thức phương trình | *(bắt buộc)* | Chuỗi phương trình có chứa dấu bằng `=` (ví dụ: `expr={sin(x) = 1/2}`). |
| `var` | Ký hiệu biến số | `x` | Ký hiệu ẩn số của phương trình. |
| `k-symbol` | Tên biến nguyên | `k` | Ký hiệu chữ cái đại diện cho số nguyên chu kỳ ($k \in \mathbb{Z}$). |
| `unit` | `rad`, `deg` | `rad` | Đơn vị của họ nghiệm hiển thị. |
| `auto-domain` | `true`, `false` | `false` | Tự động phân tích và loại bỏ các nghiệm làm triệt tiêu mẫu số. |

#### Thuộc tính hay dùng nhất sau khi chạy
* `<id>.status`: Trạng thái nghiệm (`solved` là có nghiệm giải được, `no-solution` là vô nghiệm).
* `<id>.family_count`: Số lượng họ nghiệm tìm được.
* `<id>.point_count`: Số điểm biểu diễn phân biệt của toàn bộ các họ nghiệm trên đường tròn lượng giác đơn vị.
* `<id>.excluded_count`: Số điểm nghiệm bị loại bỏ do vi phạm điều kiện xác định mẫu số.

#### Ví dụ Tự chạy (Copy–Paste Ready)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

% 1. Phương trình cơ bản sin(x) = 1/2
\TrigSolveEq{ptA}[expr={sin(x) = 1/2}, var=x]

% 2. Phương trình bậc hai: 2*sin(x)^2 - sin(x) = 0
\TrigSolveEq{ptB}[expr={2*sin(x)^2 - sin(x) = 0}, var=x]

\begin{enumerate}
  \item Giải phương trình $\sin x = \frac{1}{2}$:
  \begin{itemize}
    \item Trạng thái giải: \textbf{\TrigVal{ptA.status}}.
    \item Số họ nghiệm: \TrigVal{ptA.family_count} họ.
    \item Số điểm biểu diễn trên đường tròn: \TrigVal{ptA.point_count} điểm.
  \end{itemize}

  \item Giải phương trình $2\sin^2 x - \sin x = 0$:
  \begin{itemize}
    \item Số điểm biểu diễn trên đường tròn: \TrigVal{ptB.point_count} điểm.
  \end{itemize}
\end{enumerate}

\end{document}
```
> **Kết quả PDF dự kiến:**
> 1. Phương trình $\sin x = \frac{1}{2}$: Trạng thái **solved**, gồm 2 họ nghiệm ($x = \frac{\pi}{6} + k2\pi$ và $x = \frac{5\pi}{6} + k2\pi$), biểu diễn bởi **2 điểm** trên đường tròn.
> 2. Phương trình $2\sin^2 x - \sin x = 0$: Biểu diễn bởi **4 điểm** trên đường tròn (ứng với $\sin x = 0$ và $\sin x = \frac{1}{2}$).

> [!TIP]
> Nếu vế phải phương trình vượt quá miền giá trị (ví dụ `expr={sin(x) = 2}`), lệnh tự động gán `<id>.status` thành `no-solution` mà không gây lỗi biên dịch.

---

<a id="cmd-trigparameq"></a>
### 2. `\TrigParamEq` — Biện Luận Phương Trình Chứa Tham Số $m$

* **Công dụng:** Tự động biện luận điều kiện của tham số $m$ để phương trình lượng giác có nghiệm, vô nghiệm, hoặc có đúng $k$ nghiệm trên đoạn $[a, b]$, đếm số lượng giá trị nguyên của $m$ và tính tổng các giá trị nguyên đó.
* **Cách gọi:** Hỗ trợ 2 cách viết (Dual-Entry).

#### Cú pháp chuẩn
```latex
% Tìm m để phương trình bậc nhất sin/cos có nghiệm:
\TrigParamEq{pm1}[expr={sin(x) + sqrt(3)*cos(x) = m}, param=m, cond={has-solution}]

% Tìm m để phương trình sin(x) = m có đúng 2 nghiệm trên [0, pi]:
\TrigParamEq{pm2}[expr={sin(x) = m}, param=m, cond={roots-count=2}, interval={[0, pi]}]
```

#### Bảng Khóa Tham Số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`expr`** | Biểu thức phương trình chứa $m$ | *(bắt buộc)* | Phương trình có chứa tham số (ví dụ: `expr={sin(x) + sqrt(3)*cos(x) = m}`). |
| `param` | Tên biến tham số | `m` | Ký hiệu tham số cần biện luận. |
| `cond` | `has-solution`, `no-solution`, `roots-count=k` | `has-solution` | Điều kiện bài toán yêu cầu: `has-solution` (có nghiệm), `no-solution` (vô nghiệm), hoặc số nghiệm cụ thể trên đoạn. |
| `interval` | Đoạn hoặc khoảng | *(trống)* | Miền khảo sát biến số $x$ khi đề bài yêu cầu số nghiệm trên đoạn. |

#### Thuộc tính hay dùng nhất sau khi chạy
* `<id>.m_set_tex`: Tập giá trị hợp lệ của tham số $m$ định dạng theo chuẩn SGK, ví dụ: `[-2; 2]` hoặc `[0; 1)`.
* `<id>.integer_count`: Số lượng giá trị nguyên của tham số $m$ thỏa mãn.
* `<id>.integer_sum`: Tổng các giá trị nguyên của tham số $m$.

#### Ví dụ Tự chạy (Copy–Paste Ready)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

% 1. Tìm m để phương trình sin(x) + sqrt(3)*cos(x) = m có nghiệm
\TrigParamEq{p1}[expr={sin(x) + sqrt(3)*cos(x) = m}, param=m, cond={has-solution}]

% 2. Tìm m để phương trình sin(x) = m có đúng 2 nghiệm trên [0, pi]
\TrigParamEq{p2}[expr={sin(x) = m}, param=m, cond={roots-count=2}, interval={[0, pi]}]

\begin{enumerate}
  \item Để phương trình $\sin x + \sqrt{3}\cos x = m$ có nghiệm:
  \begin{itemize}
    \item Tập giá trị của $m$ là: $m \in \TrigVal{p1.m_set_tex}$.
    \item Số giá trị nguyên của $m$: \textbf{\TrigVal{p1.integer_count}} giá trị (tổng là \TrigVal{p1.integer_sum}).
  \end{itemize}

  \item Để phương trình $\sin x = m$ có đúng 2 nghiệm trên đoạn $[0; \pi]$:
  \begin{itemize}
    \item Điều kiện của tham số: $m \in \TrigVal{p2.m_set_tex}$.
    \item Số giá trị nguyên của $m$: \textbf{\TrigVal{p2.integer_count}} giá trị ($m = 0$).
  \end{itemize}
\end{enumerate}

\end{document}
```
> **Kết quả PDF dự kiến:**
> 1. Phương trình có nghiệm khi $a^2 + b^2 \ge m^2 \iff 1 + 3 \ge m^2 \iff m \in [-2;\, 2]$. Có đúng **5 giá trị nguyên** ($m \in \{-2, -1, 0, 1, 2\}$) với tổng bằng $0$.
> 2. Phương trình $\sin x = m$ có đúng 2 nghiệm trên $[0; \pi]$ khi $m \in [0;\, 1)$. Có đúng **1 giá trị nguyên** là $m = 0$.

---

<a id="cmd-trigsolveineq"></a>
### 3. `\TrigSolveIneq` — Giải Bất Phương Trình Lượng Giác Cơ Bản

* **Công dụng:** Tự động giải bất phương trình lượng giác cơ bản ($\sin x > m, \sin x \ge m, \cos x < m, \dots$), xác định các cung mở/đóng nghiệm trên vòng tròn chính $[0, 2\pi)$ và chu kỳ cộng thêm $k2\pi$.
* **Cách gọi:** Hỗ trợ 2 cách viết (Dual-Entry).

#### Cú pháp chuẩn
```latex
% Giải bất phương trình sin(x) > 1/2:
\TrigSolveIneq{bpt1}[expr={ sin(x) > 1/2 }, var=x]

% Giải bất phương trình cos(x) <= 0:
\TrigSolveIneq{bpt2}[expr={ cos(x) <= 0 }, var=x]
```

#### Bảng Khóa Tham Số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`expr`** | Biểu thức bất phương trình | *(bắt buộc)* | Bất phương trình chứa các dấu `>`, `>=`, `<`, `<=` (ví dụ: `expr={ sin(x) > 1/2 }`). |
| `var` | Ký hiệu biến số | `x` | Tên ẩn số. |
| `k-symbol` | Tên biến nguyên | `k` | Ký hiệu chữ cái đại diện cho số nguyên chu kỳ ($k$). |
| `unit` | `rad`, `deg` | `rad` | Đơn vị đo của cung nghiệm. |

#### Thuộc tính hay dùng nhất sau khi chạy
* `<id>.status`: Trạng thái (`solved` là có nghiệm, `no-solution` là vô nghiệm, `all-real` là nghiệm đúng với mọi $x$).
* `<id>.arc_count`: Số lượng cung nghiệm rời nhau trên vòng tròn $[0, 2\pi)$.
* `<id>.arc.1.lo_open`, `<id>.arc.1.hi_open`: Nhận `true` nếu mút dưới / mút trên là khoảng mở (dấu ngặt `>`), `false` nếu là đoạn đóng (dấu $\ge$).

#### Ví dụ Tự chạy (Copy–Paste Ready)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

% Giải bất phương trình sin(x) > 1/2
\TrigSolveIneq{iq1}[expr={ sin(x) > 1/2 }, var=x]

% Giải bất phương trình cos(x) <= 0
\TrigSolveIneq{iq2}[expr={ cos(x) <= 0 }, var=x]

\begin{itemize}
  \item Bất phương trình $\sin x > \frac{1}{2}$:
    Trạng thái: \textbf{\TrigVal{iq1.status}} (gồm \TrigVal{iq1.arc_count} cung mở trên vòng tròn).
  \item Bất phương trình $\cos x \le 0$:
    Trạng thái: \textbf{\TrigVal{iq2.status}} (cung đóng với mút dưới đóng: \TrigVal{iq2.arc.1.lo_open}).
\end{itemize}

\end{document}
```
> **Kết quả PDF dự kiến:**
> * $\sin x > \frac{1}{2}$: Trạng thái **solved**, gồm 1 cung nghiệm trên vòng tròn ứng với khoảng $\left(\frac{\pi}{6} + k2\pi;\, \frac{5\pi}{6} + k2\pi\right)$.
> * $\cos x \le 0$: Trạng thái **solved**, cung nghiệm là đoạn $\left[\frac{\pi}{2} + k2\pi;\, \frac{3\pi}{2} + k2\pi\right]$.

---

## Phần B: Đại Số Họ Nghiệm Trên Đường Tròn

<a id="cmd-trigrootset"></a>
### 4. `\TrigRootSet` — Khai Báo & Quản Lý Tập Họ Nghiệm Thủ Công

* **Công dụng:** Khai báo thủ công một hoặc nhiều họ nghiệm dạng $\alpha + k\Delta$ ($k \in \mathbb{Z}$), tự động tính toán số điểm biểu diễn phân biệt trên đường tròn lượng giác đơn vị.
* **Cách gọi:** Hỗ trợ 2 cách viết (Dual-Entry).

#### Cú pháp chuẩn
```latex
\TrigRootSet{s1}[families={ pi/4 + k*pi }]
\TrigRootSet{s2}[families={ pi/6 + k*2*pi, 5*pi/6 + k*2*pi }, var=x]
```

#### Bảng Khóa Tham Số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`families`** | Danh sách họ nghiệm | *(bắt buộc)* | Các họ nghiệm phân cách nhau bởi dấu phẩy (ví dụ: `families={ pi/4 + k*pi }`). |
| `var` | Ký hiệu biến | `x` | Tên biến số. |
| `k-symbol` | Tên biến nguyên | `k` | Ký hiệu số nguyên chu kỳ. |
| `prefer-pm` | `true`, `false` | `false` | Ưu tiên gom các cặp họ nghiệm đối xứng thành $\pm \alpha + k2\pi$. |

#### Thuộc tính hay dùng nhất sau khi chạy
* `<id>.point_count`: Tổng số điểm biểu diễn hình học phân biệt trên đường tròn lượng giác.
* `<id>.status`: Trạng thái (`solved`).

#### Ví dụ Tự chạy (Copy–Paste Ready)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

% Khai báo họ nghiệm x = pi/4 + k*pi
\TrigRootSet{rs1}[families={ pi/4 + k*pi }]

Họ nghiệm $x = \frac{\pi}{4} + k\pi$ ($k \in \mathbb{Z}$):
\begin{itemize}
  \item Trạng thái: \TrigVal{rs1.status}.
  \item Số điểm biểu diễn phân biệt trên đường tròn: \textbf{\TrigVal{rs1.point_count}} điểm.
\end{itemize}

\end{document}
```
> **Kết quả PDF dự kiến:**
> * Họ nghiệm $x = \frac{\pi}{4} + k\pi$ có chu kỳ $\pi$, ứng với $\frac{2\pi}{\pi} =$ **2 điểm** đối xứng nhau qua gốc tọa độ trên đường tròn.

---

<a id="cmd-trigcombineroots"></a>
### 5. `\TrigCombineRoots` — Gộp Thông Minh Các Họ Nghiệm Cách Đều

* **Công dụng:** Tự động hợp các điểm biểu diễn của nhiều họ nghiệm trên đường tròn lượng giác. Nếu các điểm này tạo thành một đa giác đều cách đều nhau, thuật toán tự động gộp chúng thành **1 họ nghiệm tối giản duy nhất** có bước nhảy nhỏ hơn.
* **Cách gọi:** Hỗ trợ 2 cách viết (Dual-Entry).

#### Cú pháp chuẩn
```latex
\TrigCombineRoots{comb1}[families={ pi/6 + k*pi, 5*pi/6 + k*pi, pi/2 + k*pi }, var=x]
```

#### Bảng Khóa Tham Số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`families`** | Danh sách các họ nghiệm | *(bắt buộc)* | Các họ nghiệm cần kiểm tra để gộp lại. |
| `source` | Tên đối tượng nguồn | *(trống)* | Kế thừa họ nghiệm từ một phương trình đã giải trước đó. |
| `into` | Tên đối tượng mới | *(trống)* | Định danh đối tượng lưu trữ kết quả sau khi gộp. |
| `var` | Tên biến số | `x` | Ký hiệu biến số. |

#### Thuộc tính hay dùng nhất sau khi chạy
* `<id>.family_count`: Số lượng họ nghiệm sau khi gộp (bằng $1$ nếu gộp thành công).
* `<id>.point_count`: Tổng số điểm biểu diễn phân biệt trên đường tròn.
* `<id>.family.1`: Công thức của họ nghiệm thứ nhất sau khi gộp dạng mã LaTeX toán học.

#### Ví dụ Tự chạy (Copy–Paste Ready)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

% Gộp 3 họ nghiệm: x = pi/6 + k*pi, x = 5*pi/6 + k*pi, x = pi/2 + k*pi
\TrigCombineRoots{comb1}[families={ pi/6 + k*pi, 5*pi/6 + k*pi, pi/2 + k*pi }, var=x]

Xét tập hợp 3 họ nghiệm:
$x = \frac{\pi}{6} + k\pi$, $x = \frac{5\pi}{6} + k\pi$, và $x = \frac{\pi}{2} + k\pi$.
\begin{itemize}
  \item Tổng số điểm biểu diễn trên đường tròn: \textbf{\TrigVal{comb1.point_count}} điểm (tạo thành lục giác đều).
  \item Số họ nghiệm sau khi gộp: \textbf{\TrigVal{comb1.family_count}} họ.
  \item Họ nghiệm tối giản thu được: $x = \TrigVal{comb1.family.1}$ ($k \in \mathbb{Z}$).
\end{itemize}

\end{document}
```
> **Kết quả PDF dự kiến:**
> * Tổng số điểm biểu diễn: **6 điểm** cách đều nhau các khoảng $\frac{\pi}{3}$.
> * Số họ nghiệm sau khi gộp: **1 họ**.
> * Họ nghiệm tối giản thu được: $x = \frac{\pi}{6} + k\frac{\pi}{3}$.

---

<a id="cmd-trigexcluderoots"></a>
### 6. `\TrigExcludeRoots` — Loại Bỏ Nghiệm Vi Phạm Điều Kiện Xác Định

* **Công dụng:** Thực hiện phép trừ tập hợp các điểm trên đường tròn lượng giác: loại bỏ các điểm nghiệm của phương trình trùng với nghiệm của điều kiện xác định mẫu số (ví dụ giải $\cos 3x = 0$ với điều kiện $\cos x \ne 0$).
* **Cách gọi:** Hỗ trợ 2 cách viết (Dual-Entry).

#### Cú pháp chuẩn
```latex
\TrigExcludeRoots{ptGoc}[exclude={cos(x) = 0}, into=nghiemNhan]
```

#### Bảng Khóa Tham Số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`exclude`** | Biểu thức điều kiện cần loại | *(bắt buộc)* | Phương trình hoặc họ nghiệm vi phạm ĐKXĐ cần loại trừ. |
| `into` | Tên đối tượng nhận | *(bắt buộc)* | Định danh đối tượng mới chứa tập nghiệm đã được thanh lọc. |
| `prefer-pm` | `true`, `false` | `false` | Ưu tiên gom cặp đối xứng $\pm$. |

#### Thuộc tính hay dùng nhất sau khi chạy
* `<id>.accepted_count`: Số điểm nghiệm hợp lệ được giữ lại.
* `<id>.excluded_count`: Số điểm nghiệm bị loại bỏ do vi phạm điều kiện.
* `<id>.family_count`: Số họ nghiệm đại diện cho các điểm hợp lệ còn lại.

#### Ví dụ Tự chạy (Copy–Paste Ready)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

% 1. Giải phương trình tử số: cos(3x) = 0
\TrigSolveEq{tuSo}[expr={cos(3*x) = 0}, var=x]

% 2. Loại trừ các nghiệm làm mẫu số triệt tiêu: cos(x) = 0
\TrigExcludeRoots{tuSo}[exclude={cos(x) = 0}, into=nghiemCuoi]

Giải phương trình $\frac{\cos(3x)}{\cos x} = 0$:
\begin{itemize}
  \item Phương trình tử số $\cos(3x) = 0$ có: \TrigVal{tuSo.point_count} điểm biểu diễn.
  \item Số điểm nghiệm bị loại do $\cos x = 0$: \textbf{\TrigVal{nghiemCuoi.excluded_count}} điểm.
  \item Số điểm nghiệm thỏa mãn ĐKXĐ còn lại: \textbf{\TrigVal{nghiemCuoi.accepted_count}} điểm.
  \item Số họ nghiệm hợp lệ sau khi gộp: \TrigVal{nghiemCuoi.family_count} họ.
\end{itemize}

\end{document}
```
> **Kết quả PDF dự kiến:**
> * Tử số $\cos(3x) = 0$ có **6 điểm** biểu diễn trên đường tròn ($x = \frac{\pi}{6} + k\frac{\pi}{3}$).
> * Điều kiện $\cos x = 0$ ứng với 2 điểm ($x = \frac{\pi}{2} + k\pi$) bị loại bỏ: **2 điểm**.
> * Số điểm nghiệm nhận: $6 - 2 =$ **4 điểm**.
> * Số họ nghiệm hợp lệ: **1 họ** (tạo thành hình vuông trên đường tròn).

---

<a id="cmd-trigfilterdomain"></a>
### 7. `\TrigFilterDomain` — Lọc Nghiệm Cụ Thể Trên Đoạn & Tính Tổng Nghiệm

* **Công dụng:** Tự động giải bất phương trình kẹp nghiệm nguyên $a \le \alpha + k\Delta \le b$ để tìm toàn bộ các nghiệm số cụ thể rơi vào đoạn đóng $[a, b]$ hoặc khoảng mở $(a, b)$, đếm số nghiệm và tính chính xác tổng giải tích của các nghiệm đó.
* **Cách gọi:** Hỗ trợ 2 cách viết (Dual-Entry).

#### Cú pháp chuẩn
```latex
% Lọc nghiệm trên đoạn đóng [0, 2*pi]:
\TrigFilterDomain{objNghiem}[interval={[0, 2*pi]}, into=nghiemDoan]

% Lọc nghiệm trên khoảng mở (0, 2*pi):
\TrigFilterDomain{objNghiem}[interval={(0, 2*pi)}, into=nghiemKhoang]
```

#### Bảng Khóa Tham Số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`interval`** | `[a, b]` hoặc `(a, b)` | *(bắt buộc)* | Miền số học cần lọc nghiệm. Hỗ trợ cả ngoặc vuông `[...]` (lấy biên) và ngoặc tròn `(...)` (bỏ biên). |
| `into` | Tên đối tượng nhận | *(bắt buộc)* | Định danh đối tượng mới chứa danh sách các nghiệm cụ thể. |

#### Thuộc tính hay dùng nhất sau khi chạy
* `<id>.count`: Tổng số lượng nghiệm số cụ thể rơi vào miền.
* `<id>.sum`: Tổng giá trị giải tích chính xác của toàn bộ các nghiệm (ví dụ: `4\pi`).
* `<id>.sum_pi_coeff`: Hệ số nguyên/hữu tỉ đi kèm $\pi$ của tổng nghiệm.

#### Ví dụ Tự chạy (Copy–Paste Ready)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

% 1. Giải phương trình sin(x) = 0
\TrigSolveEq{sinZ}[expr={sin(x) = 0}, var=x]

% 2. Lọc nghiệm trên đoạn đóng [0, 2pi] (lấy cả 2 đầu mút 0 và 2pi)
\TrigFilterDomain{sinZ}[interval={[0, 2*pi]}, into=sinDong]

% 3. Lọc nghiệm trên khoảng mở (0, 2pi) (loại bỏ 2 đầu mút 0 và 2pi)
\TrigFilterDomain{sinZ}[interval={(0, 2*pi)}, into=sinMo]

Tìm nghiệm của phương trình $\sin x = 0$:
\begin{itemize}
  \item Số nghiệm thuộc đoạn đóng $[0; 2\pi]$: \textbf{\TrigVal{sinDong.count}} nghiệm (gồm $0, \pi, 2\pi$).
  \item Tổng các nghiệm trên $[0; 2\pi]$: $S = \TrigVal{sinDong.sum}$.
  \item Số nghiệm thuộc khoảng mở $(0; 2\pi)$: \textbf{\TrigVal{sinMo.count}} nghiệm (chỉ có $\pi$).
\end{itemize}

\end{document}
```
> **Kết quả PDF dự kiến:**
> * Số nghiệm thuộc đoạn $[0; 2\pi]$: **3 nghiệm** ($x \in \{0, \pi, 2\pi\}$).
> * Tổng các nghiệm trên $[0; 2\pi]$: $S = 4\pi$.
> * Số nghiệm thuộc khoảng mở $(0; 2\pi)$: **1 nghiệm** ($x = \pi$).

---
*Tiếp theo: Mời bạn xem [Tập 5: Bảng Biểu, Lời Giải Sư Phạm & Khảo Thí THPT 2025+](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-05_2026-11-23_bang-bieu-loi-giai-sgk-va-khao-thi-thpt-2025.md).*
