# Tập 3: Dãy số Tổng quát, Truy hồi, Sai phân, Giới hạn & Quy nạp 10.1

[← Tập 2: Cấp số, Tổng & Truy xuất](manual-02_2026-11-22_cap-so-cong-cap-so-nhan-tong-va-truy-xuat.md) · [Mục lục Tổng](README.md) · [Tập 4: Toán Tài chính CĐ 12.3 →](manual-04_2026-11-22_toan-tai-chinh-chuyen-de-12-3.md)

---

## 1. `\SeqFormula` — Dãy số Cho bởi Công thức Tổng quát

* **Mục đích:** Khai báo dãy số $u_n = f(n)$ và tự động khảo sát tính đơn điệu, tính bị chặn (cận trên/cận dưới) cũng như giới hạn. *(Cú pháp: Dual-Entry)*

#### Cú pháp chuẩn
```latex
\SeqFormula{dayA}[expr={(3*n - 2)/(n + 1)}]

% Đầy đủ các khóa hay dùng:
\SeqFormula{dayB}[var=n, expr={(-1)^n / n^2}, start-index=1, name=u]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| **`id`** | Tên định danh | *(từ `{id}`)* | **Bắt buộc** (truyền trong `{...}` hoặc `id=...`). |
| **`expr`** | `{biểu thức}` | *(bắt buộc)* | Công thức $u_n$ hỗ trợ `+ - * / ^`, `sqrt(...)`, `sin(...)`, `cos(...)`, `(-1)^n`. |
| `var` | Tên biến | `n` | Biến chỉ số trong biểu thức `expr`. |
| `start-index` | Số nguyên | `1` | Chỉ số bắt đầu của dãy (thường là `1` hoặc `0`). |
| `name` | Chữ cái đơn | `u` | Tên ký hiệu đại diện cho số hạng khi in lời giải. |

#### Thuộc tính hay dùng nhất
* `id.term.<n>`, `id.sum.<n>`: Số hạng $u_n$ và tổng riêng phần $S_n$.
* `id.monotonicity`: `increasing` (tăng), `decreasing` (giảm), `constant` (không đổi) hoặc `non-monotone`.
* `id.boundedness`, `id.lower_bound`, `id.upper_bound`: Trạng thái bị chặn (`bounded`, `bounded-below`, `bounded-above`, `unbounded`) và các cận.
* `id.limit`, `id.limit_status`: Giá trị giới hạn và trạng thái hội tụ.

#### Ví dụ Tự chạy (MWE)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{fastseq}

\begin{document}
\SeqFormula{dayA}[var=n, expr={(3*n - 2)/(n + 1)}]

Số hạng thứ 4: $u_4 = \SeqPrint{dayA.term.4}[fmt=frac]$;
tính đơn điệu: \texttt{\SeqPrint{dayA.monotonicity}};
bị chặn: \texttt{\SeqPrint{dayA.boundedness}}
(từ $\SeqPrint{dayA.lower_bound}$ đến $\SeqPrint{dayA.upper_bound}$).
\end{document}
```
> **Kết quả PDF dự kiến:** $u_4 = 2$, đơn điệu `increasing`, bị chặn `bounded` từ $\frac{1}{2}$ đến $3$.

> [!TIP]
> Nhờ cơ chế *Lazy Cache*, các thuộc tính `monotonicity` hay `boundedness` chỉ được tính khi bạn gọi `\SeqPrint` hoặc `\SeqGet` lần đầu, giúp tài liệu có hàng chục dãy số vẫn biên dịch rất nhanh.

---

## 2. `\SeqRecurrence` — Dãy Truy hồi Tuyến tính & Phân tuyến tính

* **Mục đích:** Khai báo dãy truy hồi bậc 1, bậc 2 (kể cả nghiệm đặc trưng kép $\Delta = 0$) hoặc phân tuyến tính, tìm điểm bất động $L = f(L)$ và công thức số hạng tổng quát. *(Cú pháp: Dual-Entry)*

#### Cú pháp chuẩn
```latex
\SeqRecurrence{rec1}[init={2}, expr={(1/2)*u_n + 3}]

% Đầy đủ các khóa hay dùng:
\SeqRecurrence{fib}[init={1, 1}, expr={u_{n-1} + u_{n-2}}, closed-form=true]
\SeqRecurrence{kep}[init={1, 4}, expr={4*u_{n-1} - 4*u_{n-2}}, closed-form=true]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| **`id`** | Tên định danh | *(từ `{id}`)* | **Bắt buộc**. |
| **`init`** | `{a1}` hoặc `{a1, a2}` | *(bắt buộc)* | Danh sách giá trị ban đầu $u_1$ (bậc 1) hoặc $u_1, u_2$ (bậc 2). |
| **`expr`** | `{biểu thức}` | *(bắt buộc)* | Hệ thức truy hồi dùng `u_n` (hoặc `u_{n-1}`, `u_{n-2}` cho bậc 2). |
| `closed-form` | `true` \| `false` | `false` | Bật giải phương trình đặc trưng tìm công thức kín (với $\Delta=0$ xuất $(A+Bn)r^n$). |
| `name` | Chữ cái đơn | `u` | Tên ký hiệu số hạng (mặc định `u`). |

#### Thuộc tính hay dùng nhất
* `id.term.<n>`, `id.sum.<n>`: Số hạng $u_n$ và tổng $S_n$ chính xác.
* `id.fixed_point`: Điểm bất động $L$ thỏa $L = f(L)$ (với truy hồi bậc 1).
* `id.char_roots`: Nghiệm phương trình đặc trưng (với truy hồi bậc 2).
* `id.closed_form`: Công thức tổng quát của $u_n$ (khi bật `closed-form=true`).

#### Ví dụ Tự chạy (MWE)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{fastseq}

\begin{document}
\SeqRecurrence{rec1}[init={2}, expr={(1/2)*u_n + 3}]
\SeqRecurrence{kep}[init={1, 4}, expr={4*u_{n-1} - 4*u_{n-2}}, closed-form=true]

Dãy \texttt{rec1} có $u_4 = \SeqPrint{rec1.term.4}[fmt=frac]$ và
điểm bất động $L = \SeqPrint{rec1.fixed_point}$.

Dãy \texttt{kep} (nghiệm kép $r = 2$) có công thức: $u_n = \SeqPrint{kep.closed_form}$.
\end{document}
```
> **Kết quả PDF dự kiến:** `rec1` có $u_4 = \frac{11}{2}$ và điểm bất động $L = 6$; `kep` có công thức dạng $(A + Bn) \cdot 2^n$.

> [!WARNING]
> Đối với dãy truy hồi phân tuyến tính dạng $u_{n+1} = \frac{a u_n + b}{c u_n + d}$, nếu tại bước lặp $k$ nào đó xảy ra $u_k = -d/c$, gói sẽ dừng an toàn và báo lỗi `division-by-zero` kèm chỉ số bước vi phạm.

---

## 3. `\SeqDiff` — Bảng Sai phân Hữu hạn & Nội suy Đa thức

* **Mục đích:** Lập bảng sai phân nhiều tầng $\Delta^k u_i$, tự nhận diện bậc sai phân hằng và khôi phục công thức đa thức nội suy Newton của dãy số. *(Cú pháp: Dual-Entry)*

#### Cú pháp chuẩn
```latex
\SeqDiff{sqDiff}[terms={1, 4, 9, 16, 25}, max-order=3]
\SeqDiff{dfSeq}[of=dayA, count=6, max-order=4]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| **`id`** | Tên định danh | *(từ `{id}`)* | **Bắt buộc**. |
| `terms` | `{t1, t2, ...}` | *(rỗng)* | Nhập trực tiếp danh sách số hạng đầu (bọc trong `{...}`). |
| `of` | ID dãy nguồn | *(rỗng)* | Lấy tự động `count` số hạng đầu từ dãy đã có (thay cho `terms`). |
| `count` | Số nguyên dương | `8` | Số lượng số hạng lấy mẫu khi dùng `of=<seq>`. |
| `max-order` | Số nguyên dương | `5` | Bậc sai phân tối đa cần tính. |
| `start-index` | Số nguyên | `1` | Chỉ số của số hạng đầu tiên. |

#### Thuộc tính hay dùng nhất
* `id.order`: Bậc $k$ nhỏ nhất có sai phân $\Delta^k u_i$ là hằng số (`na` nếu không phải đa thức).
* `id.is_polynomial`, `id.poly_degree`: `true`/`false` và bậc đa thức nội suy.
* `id.formula`: Công thức đa thức $u_n$ khôi phục được.
* `id.delta.<k>.<i>`: Giá trị sai phân bậc $k$ tại cột $i$ ($k = 0$ là $u_i$).

#### Ví dụ Tự chạy (MWE)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{fastseq}

\begin{document}
\SeqDiff{sqDiff}[terms={1, 4, 9, 16, 25}, max-order=3]

Bậc sai phân hằng: $\SeqVal{sqDiff.order}$,
sai phân bậc 2 tại cột 1: $\Delta^2 u_1 = \SeqPrint{sqDiff.delta.2.1}$,
công thức nội suy: $u_n = \SeqPrint{sqDiff.formula}$.
\end{document}
```
> **Kết quả PDF dự kiến:** Bậc sai phân hằng là `2`, $\Delta^2 u_1 = 2$, công thức nội suy $u_n = n^2$.

---

## 4. `\SeqTransform` — Biến đổi & Tách Dãy con

* **Mục đích:** Tạo đối tượng dãy số mới từ các dãy hiện có bằng 7 phép toán: tách chẵn/lẻ, tịnh tiến chỉ số, cộng/trừ/nhân hai dãy, hoặc ánh xạ biểu thức. *(Cú pháp: Dual-Entry)*

#### Cú pháp chuẩn
```latex
\SeqTransform{dayA}[op=even, into=dayChan]
\SeqTransform{dayA}[op=shift, shift-by=2, into=dayDich]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| **`id`** | ID dãy nguồn | *(từ `{seq}`)* | **Bắt buộc** với các phép biến đổi 1 dãy (`even`, `odd`, `shift`, `map`). |
| **`op`** | `even` \| `odd` \| `shift` \| `add` \| `sub` \| `mul` \| `map` | *(bắt buộc)* | Phép biến đổi: $u_{2n}$, $u_{2n-1}$, $u_{n+k}$, $a_n \pm b_n$, $a_n \cdot b_n$, hoặc $f(u_n)$. |
| `shift-by` | Số nguyên $k$ | `1` | Độ dịch chỉ số $k$ khi `op=shift`. |
| `first`, `second` | ID 2 dãy nguồn | *(rỗng)* | Hai dãy đầu vào cho phép `op=add|sub|mul`. |
| `expr` | `{biểu thức}` | *(rỗng)* | Biểu thức biến đổi theo `u_n` khi `op=map` (vd. `{2*u_n + 1}`). |
| **`into`** | Tên định danh đích | *(bắt buộc)* | Tên dãy mới được tạo ra. |

#### Thuộc tính hay dùng nhất
* `into.term.<n>`, `into.sum.<n>`: Số hạng và tổng của dãy sau biến đổi.
* `into.monotonicity`, `into.boundedness`, `into.limit`: Khảo sát tương tự `\SeqFormula`.

#### Ví dụ Tự chạy (MWE)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{fastseq}

\begin{document}
\SeqFormula{dayA}[var=n, expr={2*n + 1}]
\SeqTransform{dayA}[op=even, into=dayChan]
\SeqTransform{dayA}[op=map, expr={u_n^2}, into=dayBinhPhuong]

Với $u_n = 2n+1$: $u_{2\cdot 3} = \SeqPrint{dayChan.term.3}$,
và $u_2^2 = \SeqPrint{dayBinhPhuong.term.2}$.
\end{document}
```
> **Kết quả PDF dự kiến:** $u_6 = 13$ và $u_2^2 = 25$.

---

## 5. `\SeqLimit` — Tính Giới hạn 6 Dạng THPT & Tìm Mốc $N_0(\varepsilon)$

* **Mục đích:** Tính giới hạn của dãy số đã khai báo hoặc biểu thức trực tiếp theo đủ 6 dạng chuẩn Toán 11, đồng thời giải bất phương trình $|u_n - L| < \varepsilon$. *(Cú pháp: Dual-Entry)*

#### Cú pháp chuẩn
```latex
\SeqLimit{dayA}[epsilon=0.4, into=limA]
\SeqLimit[expr={sqrt(n^2 + 4*n) - n}, var=n, into=limCan]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| `id` | ID dãy có sẵn | *(rỗng)* | Truyền `{seq}` nếu muốn tính giới hạn của dãy đã khai báo. |
| `expr` | `{biểu thức}` | *(rỗng)* | Truyền biểu thức trực tiếp theo `var` (khi không truyền `{seq}`). |
| `var` | Tên biến | `n` | Biến tiến ra $+\infty$ trong `expr`. |
| `epsilon` | Số thực dương | *(rỗng)* | Bán kính lân cận $\varepsilon > 0$ để giải tìm `n0` và `first_n_in_band`. |
| `method` | `auto` \| tên dạng | `auto` | Tự nhận diện trong 6 dạng: `rational`, `radical-conjugate`, `exponential`, `telescoping-sum`, `squeeze`, `recurrence-weierstrass`. |
| **`into`** | Tên định danh đích | *(tùy trường hợp)* | Tên đối tượng giới hạn mới (nên luôn chỉ định `into=...`). |

#### Thuộc tính hay dùng nhất
* `into.limit`, `into.limit_status`: Giá trị $L$ và trạng thái (`finite`, `plus-inf`, `minus-inf`, `divergent`).
* `into.limit_form`: Dạng vô định/phương pháp đã nhận diện.
* `into.n0`, `into.first_n_in_band`: Mốc $N_0(\varepsilon)$ và chỉ số đầu tiên $N_0 + 1$ lọt vào băng $(L-\varepsilon, L+\varepsilon)$ (nếu đúng ngay từ $n=1$ thì `n0 = 0`, `first_n_in_band = 1`).

#### Ví dụ Tự chạy (MWE)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{fastseq}

\begin{document}
\SeqFormula{dayA}[var=n, expr={(3*n - 2)/(n + 1)}]
\SeqLimit{dayA}[epsilon=0.4, into=limA]
\SeqLimit[expr={sqrt(n^2 + 4*n) - n}, var=n, into=limCan]
\SeqLimit[expr={(-1)^n}, var=n, into=limDanDau]

$\lim \frac{3n-2}{n+1} = \SeqPrint{limA.limit}$ (từ $n = \SeqVal{limA.first_n_in_band}$);
$\lim (\sqrt{n^2+4n}-n) = \SeqPrint{limCan.limit}$;
dãy $(-1)^n$ có trạng thái \texttt{\SeqVal{limDanDau.limit_status}}.
\end{document}
```
> **Kết quả PDF dự kiến:** `limA` $= 3$ (`first_n_in_band = 12`), `limCan` $= 2$, `limDanDau` trả trạng thái `divergent`.

---

## 6. `\SeqInduction` — Kiểm chứng Chứng minh Quy nạp (Chuyên đề 10.1)

* **Mục đích:** Kiểm tra chính xác bước cơ sở tại $n = n_0$ và xác minh bước quy nạp đại số/số học cho 4 dạng bài toán Chuyên đề 10.1. *(Cú pháp: Dual-Entry)*

#### Cú pháp chuẩn
```latex
\SeqInduction{indSq}[type=sum, var=k, lhs={k^2}, rhs={n*(n+1)*(2*n+1)/6}, base=1]
\SeqInduction{indDiv}[type=div, expr={4^n + 15*n - 1}, divisor=9, base=1]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| **`id`** | Tên định danh | *(từ `{id}`)* | **Bắt buộc**. |
| `type` | `sum` \| `div` \| `ineq` \| `strong` | `sum` | Đẳng thức tổng (`sum`), chia hết (`div`), bất đẳng thức (`ineq`), quy nạp mạnh (`strong`). |
| `base` | Số nguyên $n_0$ | `1` | Giá trị cơ sở bắt đầu kiểm tra. |
| `var` | Tên biến chạy | `n` | Biến trong tổng (`k` khi `type=sum`) hoặc trong biểu thức. |
| `lhs`, `rhs` | `{biểu thức}` | *(rỗng)* | Số hạng tổng quát vế trái (`lhs`) và công thức vế phải (`rhs`). |
| `rel` | `>=` \| `>` \| `<=` \| `<` | `>=` | Dấu bất đẳng thức khi `type=ineq`. |
| `expr`, `divisor` | `{biểu thức}`, số nguyên | *(rỗng)* | Biểu thức cần chứng minh chia hết cho `divisor` khi `type=div`. |
| `k-symbol` | Tên ký hiệu | `k` | Ký hiệu bước giả thiết quy nạp ($n = k$). |
| `verify-up-to` | Số nguyên dương | `10` | Kiểm chứng bổ sung trên số học chính xác từ `base` đến ngưỡng này. |

#### Thuộc tính hay dùng nhất
* `id.base`, `id.base_ok`: Giá trị $n_0$ và kết quả kiểm tra bước cơ sở (`true`/`false`).
* `id.base_lhs`, `id.base_rhs`: Giá trị chính xác hai vế tại $n = n_0$.
* `id.step_verified`: Kết quả xác minh bước quy nạp (`true`/`false`).

#### Ví dụ Tự chạy (MWE)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{fastseq}

\begin{document}
\SeqInduction{indSq}[type=sum, var=k, lhs={k^2}, rhs={n*(n+1)*(2*n+1)/6}, base=1]
\SeqInduction{indDiv}[type=div, expr={4^n + 15*n - 1}, divisor=9, base=1]

Tổng bình phương tại $n=1$: VT $= \SeqPrint{indSq.base_lhs}$, VP $= \SeqPrint{indSq.base_rhs}$,
kiểm chứng quy nạp: \texttt{\SeqVal{indSq.step_verified}}.

Bài toán chia hết cho 9: cơ sở \texttt{\SeqVal{indDiv.base_ok}},
bước quy nạp \texttt{\SeqVal{indDiv.step_verified}}.
\end{document}
```
> **Kết quả PDF dự kiến:** Cả hai bài toán đều cho `base_ok = true` và `step_verified = true`.
