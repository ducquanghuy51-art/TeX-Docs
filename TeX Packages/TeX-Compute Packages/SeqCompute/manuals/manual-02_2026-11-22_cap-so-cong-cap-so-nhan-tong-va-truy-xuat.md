# Tập 2: Cấp số cộng, Cấp số nhân, Tổng & Truy xuất Dữ liệu

[← Tập 1: Khởi động nhanh](manual-01_2026-11-22_khoi-dong-nhanh-va-quy-tac-su-dung.md) · [Mục lục Tổng](README.md) · [Tập 3: Dãy số, Giới hạn & Quy nạp →](manual-03_2026-11-22_day-so-truy-hoi-sai-phan-gioi-han-va-quy-nap.md)

---

## Phần A — Cấp số cộng & Cấp số nhân (`\SeqAP`, `\SeqGP`)

### 1. `\SeqAP` — Khởi tạo & Tính toán Cấp số cộng

* **Mục đích:** Khai báo một cấp số cộng từ $(u_1, d)$, từ hệ 2 phương trình `given`, hoặc từ bài toán xen $k$ số vào giữa hai số cho trước. *(Cú pháp: Dual-Entry)*

#### Cú pháp chuẩn
```latex
\SeqAP{csc1}[u1=2, d=3]

% Đầy đủ các chế độ:
\SeqAP{csc2}[given={u_3 = 7, u_8 = 22}, name=u]
\SeqAP{xen5}[insert=5, between={2, 20}]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| **`id`** | Tên định danh | *(từ `{id}`)* | **Bắt buộc** (truyền trong `{...}` hoặc `id=...`). |
| `u1` | Số nguyên, phân số, thập phân | *(rỗng)* | Số hạng đầu $u_1$ (dùng cùng `d`). |
| `d` | Số nguyên, phân số, thập phân | *(rỗng)* | Công sai $d$ (dùng cùng `u1`). |
| `given` | `{pt1, pt2}` | *(rỗng)* | Hệ 2 phương trình tuyến tính theo $u_k, S_m$ (bắt buộc bọc `{...}`). |
| `insert` | Số nguyên dương $k$ | *(rỗng)* | Số lượng số cần xen vào giữa hai đầu mút `between`. |
| `between` | `{a, b}` | *(rỗng)* | Hai số đầu và cuối khi dùng `insert` (bắt buộc bọc `{...}`). |
| `name` | Chữ cái đơn | `u` | Tên ký hiệu số hạng trong `given` (mặc định viết `u_3`, `u_8`). |

#### Thuộc tính hay dùng nhất
* `id.u1`, `id.d`: Giá trị số hạng đầu và công sai.
* `id.term.<n>`, `id.sum.<n>`: Số hạng thứ $n$ ($u_n$) và tổng $n$ số hạng đầu ($S_n$).
* `id.formula`, `id.sum_formula`: Biểu thức LaTeX của $u_n$ và $S_n$.
* `id.inserted_terms`: Danh sách $k$ số được xen vào (khi dùng `insert`/`between`).
* `id.monotonicity`: Tính đơn điệu (`increasing`, `decreasing`, `constant`).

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
\SeqAP{csc1}[given={u_3 = 7, u_8 = 22}]
\SeqAP{xen5}[insert=5, between={2, 20}]

Số hạng đầu $u_1 = \SeqPrint{csc1.u1}$, công sai $d = \SeqPrint{csc1.d}$,
tổng 10 số hạng đầu $S_{10} = \SeqPrint{csc1.sum.10}$.

Năm số xen vào giữa $2$ và $20$: $\SeqPrint{xen5.inserted_terms}[fmt=list]$.
\end{document}
```
> **Kết quả PDF dự kiến:** `csc1` cho $u_1 = 1$, $d = 3$, $S_{10} = 145$; `xen5` cho danh sách $5, 8, 11, 14, 17$ (với $d = 3$).

> [!TIP]
> Trong `given`, bạn có thể kết hợp cả số hạng lẫn tổng riêng phần, ví dụ `given={u_3 + u_5 = 20, S_6 = 57}`. Nếu hệ vô nghiệm (như `u_3 = 7, u_3 = 8`), gói sẽ báo lỗi `unsolvable-system` và không lưu đối tượng.

---

### 2. `\SeqGP` — Khởi tạo & Tính toán Cấp số nhân

* **Mục đích:** Khai báo cấp số nhân, tính số hạng/tổng cực lớn không tràn số, xử lý cấp số nhân lùi vô hạn và bài toán quả bóng nảy. *(Cú pháp: Dual-Entry)*

#### Cú pháp chuẩn
```latex
\SeqGP{csn1}[u1=4, q=1/2]

% Đầy đủ các khóa hay dùng:
\SeqGP{csn2}[given={u_2 = 4, u_4 = 16}, sign=positive]
\SeqGP{xen3}[insert=3, between={2, 32}, sign=positive]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| **`id`** | Tên định danh | *(từ `{id}`)* | **Bắt buộc** (truyền trong `{...}` hoặc `id=...`). |
| `u1` | Số hoặc phân số | *(rỗng)* | Số hạng đầu $u_1$ (dùng cùng `q`). |
| `q` | Số hoặc phân số | *(rỗng)* | Công bội $q$ (dùng cùng `u1`). |
| `given` | `{pt1, pt2}` | *(rỗng)* | Hệ 2 dữ kiện dạng `u_k = ...` (bắt buộc bọc `{...}`). |
| `insert`, `between` | Số nguyên $k$, `{a, b}` | *(rỗng)* | Xen $k$ số vào giữa $a$ và $b$ lập thành CSN. |
| `sign` | `positive` \| `negative` | *(rỗng)* | Chọn dấu của $q$ khi giải phương trình mũ chẵn (vd. $q^2 = 4$). |
| `name` | Chữ cái đơn | `u` | Tên ký hiệu số hạng trong `given`. |

#### Thuộc tính hay dùng nhất
* `id.u1`, `id.q`: Số hạng đầu và công bội.
* `id.term.<n>`, `id.sum.<n>`: Số hạng $u_n$ và tổng $S_n$ chính xác từng chữ số.
* `id.is_convergent`, `id.infinite_sum`: `true`/`false` và tổng lùi vô hạn $S = \frac{u_1}{1-q}$ (trả `na` nếu $|q| \ge 1$).
* `id.bouncing_distance`: Tổng quãng đường quả bóng nảy $u_1 \frac{1+q}{1-q}$ (khi $0 < q < 1$).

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
% 1. Bài toán bàn cờ vua: S_64 = 2^64 - 1 (tính chính xác không tràn số)
\SeqGP{banco}[u1=1, q=2]
Tổng số hạt thóc trên 64 ô: $S_{64} = \SeqPrint{banco.sum.64}[fmt=raw]$.

% 2. CSN mũ chẵn chọn dấu âm & CSN lùi vô hạn quả bóng nảy
\SeqGP{csnAm}[given={u_2 = 4, u_4 = 16}, sign=negative]
\SeqGP{bong}[u1=10, q=3/5]

Công bội chọn dấu âm: $q = \SeqPrint{csnAm.q}$;
quãng đường bóng nảy: $S = \SeqPrint{bong.bouncing_distance}\text{ m}$.
\end{document}
```
> **Kết quả PDF dự kiến:** `banco.sum.64` $= 18446744073709551615$, `csnAm.q` $= -2$, `bong.bouncing_distance` $= 40\text{ m}$.

> [!WARNING]
> Khi dùng `given={u_2 = 4, u_4 = 16}` hoặc xen số bậc chẵn mà không truyền `sign=positive` hay `sign=negative`, gói sẽ chủ động dừng và báo lỗi `ambiguous-gp-sign` để tránh trả kết quả mơ hồ.

---

## Phần B — Kiểm định, Tìm tham số $m$ & Đổi số tuần hoàn (`\SeqCheck`, `\SeqRepeatDecimal`)

### 3. `\SeqCheck` — Kiểm tra CSC/CSN & Giải tìm tham số $m$

* **Mục đích:** Kiểm tra một dãy số cụ thể có phải là CSC/CSN hay không, hoặc giải phương trình tìm tham số $m$ (kể cả nghiệm vô tỉ căn thức). *(Cú pháp: Dual-Entry)*

#### Cú pháp chuẩn
```latex
\SeqCheck{ck1}[type=auto, terms={2, 5, 8, 11}]
\SeqCheck{timM}[type=gp, param=m, terms={m, m+1, 2*m+3}]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| **`id`** | Tên định danh | *(từ `{id}`)* | **Bắt buộc**. |
| `type` | `auto` \| `ap` \| `gp` | `auto` | Loại cấp số cần kiểm tra hoặc lập phương trình. |
| **`terms`** | `{t1, t2, ...}` | *(bắt buộc)* | Danh sách từ 3 số hạng trở lên (bọc trong `{...}`). |
| `param` | Tên biến (vd. `m`) | *(rỗng)* | Khai báo tên tham số cần giải khi `terms` chứa ẩn. |

#### Thuộc tính hay dùng nhất
* `id.is_ap`, `id.is_gp`, `id.detected_type`: Kết quả nhận dạng (`true`/`false`, `ap`/`gp`/`none`).
* `id.step`, `id.first_fail_index`: Công sai/công bội tìm được, hoặc chỉ số đầu tiên vi phạm quy luật.
* `id.solutions`, `id.solution_count`: Tập nghiệm tham số $m$ (định dạng chính xác phân số/căn thức) và số lượng nghiệm.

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
\SeqCheck{ck1}[type=auto, terms={2, 5, 8, 11}]
\SeqCheck{timM}[type=gp, param=m, terms={m, m+1, 2*m+3}]

Dãy \texttt{ck1} là \texttt{\SeqVal{ck1.detected_type}} với bước nhảy $d = \SeqPrint{ck1.step}$.

Nghiệm $m$ để $m, m+1, 2m+3$ lập thành CSN: $\SeqPrint{timM.solutions}[fmt=list]$.
\end{document}
```
> **Kết quả PDF dự kiến:** `ck1` nhận dạng `ap` với $d = 3$; `timM` giải $m(2m+3) = (m+1)^2 \Leftrightarrow m^2 + m - 1 = 0$ cho nghiệm chính xác $\frac{-1 + \sqrt{5}}{2}, \frac{-1 - \sqrt{5}}{2}$.

---

### 4. `\SeqRepeatDecimal` — Đổi Số Thập phân Tuần hoàn sang Phân số

* **Mục đích:** Quy đổi số thập phân vô hạn tuần hoàn (âm hoặc dương) thành phân số tối giản chính xác bằng công thức tổng CSN lùi vô hạn. *(Cú pháp: Dual-Entry)*

#### Cú pháp chuẩn
```latex
\SeqRepeatDecimal{rd1}[value={0,(36)}]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| **`id`** | Tên định danh | *(từ `{id}`)* | **Bắt buộc**. |
| **`value`** | `{chuỗi số}` | *(bắt buộc)* | Số tuần hoàn dùng dấu `,` hoặc `.` và ngoặc `(...)`, **bắt buộc bọc `{...}`**. |

#### Thuộc tính hay dùng nhất
* `id.raw`: Chuỗi số ban đầu.
* `id.u1`, `id.q`: Tham số CSN lùi vô hạn tương ứng với phần tuần hoàn.
* `id.fraction`, `id.numerator`, `id.denominator`: Phân số tối giản, tử số và mẫu số.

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
\SeqRepeatDecimal{rd1}[value={0,(36)}]
\SeqRepeatDecimal{rd2}[value={-2,1(45)}]

Ta có $0,(36) = \SeqPrint{rd1.fraction}[fmt=frac]$ và
$-2,1(45) = \SeqPrint{rd2.fraction}[fmt=frac]$.
\end{document}
```
> **Kết quả PDF dự kiến:** $0,(36) = \frac{4}{11}$ và $-2,1(45) = -\frac{118}{55}$.

> [!WARNING]
> Luôn bọc `value={-2,1(45)}` trong cặp dấu `{...}`. Nếu viết `value=-2,1(45)`, dấu phẩy thập phân `,` sẽ bị hiểu nhầm là dấu tách khóa tùy chọn và gây lỗi `unknown-key`.

---

## Phần C — Tìm chỉ số & Tổng hữu hạn (`\SeqFindIndex`, `\SeqSum`)

### 5. `\SeqFindIndex` — Giải Ngược Tìm Chỉ số $n$

* **Mục đích:** Tìm chỉ số nguyên dương $n$ nhỏ nhất của một dãy số đã khai báo sao cho $u_n$ hoặc $S_n$ thỏa mãn điều kiện phương trình/bất đẳng thức. *(Cú pháp: Dual-Entry)*

#### Cú pháp chuẩn
```latex
\SeqFindIndex{ap1}[cond={S_n >= 100}, into=idx1]
\SeqFindIndex[id=ap1, cond={u_n = 298}, max-n=5000, into=idx2]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| **`id`** | ID dãy nguồn | *(từ `{seq}`)* | **Bắt buộc** (tên dãy đã khai báo trước đó). |
| **`cond`** | `{biểu thức so sánh}` | *(bắt buộc)* | Điều kiện dùng `u_n` hoặc `S_n` với `=`, `>=`, `>`, `<=`, `<`. |
| `max-n` | Số nguyên dương | `10000` | Giới hạn chỉ số tối đa khi quét tìm. |
| **`into`** | Tên định danh đích | *(bắt buộc)* | Tên đối tượng mới dùng để lưu kết quả tìm được. |

#### Thuộc tính hay dùng nhất
* `into.found`: `true` nếu tìm thấy trong `max-n`, ngược lại `false`.
* `into.n`: Chỉ số $n$ nhỏ nhất thỏa mãn (`na` nếu không tìm thấy).
* `into.term_at_n`, `into.sum_at_n`: Giá trị $u_n$ và $S_n$ tại chỉ số tìm được.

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
\SeqAP{ap1}[u1=1, d=3]
\SeqFindIndex{ap1}[cond={S_n >= 100}, into=idx1]

Chỉ số nhỏ nhất để $S_n \ge 100$ là $n = \SeqVal{idx1.n}$
(khi đó $u_n = \SeqPrint{idx1.term_at_n}$, $S_n = \SeqPrint{idx1.sum_at_n}$).
\end{document}
```
> **Kết quả PDF dự kiến:** $n = 9$ (vì $S_8 = 92 < 100 \le S_9 = 117$, $u_9 = 25$).

---

### 6. `\SeqSum` — Tính Tổng Hữu hạn & Công thức Rút gọn

* **Mục đích:** Tính tổng hữu hạn chính xác $\sum_{k=\text{from}}^{\text{to}} u_k$ theo dãy có sẵn hoặc biểu thức tổng quát, hỗ trợ rút gọn công thức đóng. *(Cú pháp: Dual-Entry)*

#### Cú pháp chuẩn
```latex
\SeqSum{s1}[expr={k^2}, var=k, from=1, to=10]
\SeqSum{tele}[var=k, expr={1/(k*(k+1))}, from=1, to=99, closed-form=true]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| **`id`** | Tên định danh | *(từ `{id}`)* | **Bắt buộc**. |
| `of` | ID dãy nguồn | *(rỗng)* | Lấy số hạng từ dãy có sẵn (thay cho `expr`). |
| `expr` | `{biểu thức}` | *(rỗng)* | Biểu thức số hạng theo biến `var` (khi không dùng `of`). |
| `var` | Tên biến | `k` | Biến chạy của tổng. |
| `from`, `to` | Số nguyên | `from=1`, `to=10` | Cận dưới và cận trên của tổng (nếu `from > to`, kết quả là `0`). |
| `closed-form` | `true` \| `false` | `false` | Bật tìm công thức đóng (Faulhaber, tổng sai phân telescoping, CSC$\times$CSN). |

#### Thuộc tính hay dùng nhất
* `id.value`: Giá trị tổng chính xác.
* `id.closed_form`: Công thức rút gọn theo $n$ (nếu `closed-form=true`).
* `id.sum_type`: Dạng tổng nhận diện được (`faulhaber`, `telescoping`, `ap-gp`, `direct`).
* `id.from`, `id.to`: Cận tính tổng.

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
\SeqSum{tele}[var=k, expr={1/(k*(k+1))}, from=1, to=99, closed-form=true]
\SeqSum{rong}[var=k, expr={k}, from=5, to=2]

Tổng sai phân: $\sum_{k=1}^{99} \frac{1}{k(k+1)} = \SeqPrint{tele.value}[fmt=frac]$
(công thức tổng quát: $S_n = \SeqPrint{tele.closed_form}$).
Tổng rỗng (`from > to`): $\SeqVal{rong.value}$.
\end{document}
```
> **Kết quả PDF dự kiến:** Tổng sai phân bằng $\frac{99}{100}$ (công thức tổng quát $\frac{n}{n+1}$); tổng rỗng bằng `0`.

---

## Phần D — Bộ Ba Truy xuất Dot-Notation (`\SeqVal`, `\SeqPrint`, `\SeqGet`)

Bảng đối chiếu nhanh giúp bạn chọn đúng lệnh truy xuất trong mọi tình huống:

| Tiêu chí | `\SeqVal{id.prop}` | `\SeqPrint{id.prop}[...]` | `\SeqGet{id.prop}[into=\macro]` |
|---|---|---|---|
| **Mục đích** | Lấy chuỗi thô đưa vào phép tính / TikZ | In đẹp ra tài liệu (phân số, tiền, %) | Lưu vào macro LaTeX cục bộ |
| **Kích hoạt Lazy Cache?** | **Không** | **Có** (tự tính nếu thiếu) | **Có** (tự tính nếu thiếu) |
| **Nhận cặp `[...]`?** | **Không** (chỉ nhận `{id.prop}`) | Có (Dual-Entry) | Có (Dual-Entry) |
| **Dùng trong `\fpeval` / `\edef`?** | **Có** | Không | Không |

### 7. `\SeqVal` — Đọc Thô Thuần Mở rộng ($O(1)$)

* **Mục đích:** Đọc nhanh giá trị thô của một thuộc tính có sẵn để truyền trực tiếp vào `\fpeval`, `\inteval` hoặc tọa độ TikZ. *(Chỉ nhận 1 đối số `{id.prop}`)*

#### Cú pháp chuẩn
```latex
\SeqVal{<id>.<prop>}
```

#### Thuộc tính & Giá trị biên
* Trả về chuỗi thô đã lưu (ví dụ `133822558`, `20`, `true`).
* Trả về `na` nếu `<id>` không tồn tại hoặc thuộc tính tính lười chưa từng được kích hoạt.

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
\FinCompound{tk1}[principal=100000000, rate=6\%, years=5]
Giá trị thô: \SeqVal{tk1.final_amount};
quy đổi sang triệu đồng bằng \texttt{\textbackslash fpeval}:
\fpeval{round(\SeqVal{tk1.final_amount} / 1e6, 2)} triệu.
ID chưa khai báo trả về: \SeqVal{khong_ton_tai.u1}.
\end{document}
```
> **Kết quả PDF dự kiến:** `133822558`, `133.82` triệu, và `na`.

> [!WARNING]
> `\SeqVal` **không** nhận cặp tùy chọn `[...]` và **không** tự kích hoạt Lazy Cache. Nếu bạn cần đọc `ap1.term.50` mà chưa từng gọi `\SeqPrint{ap1.term.50}` hay `\SeqGet{ap1.term.50}`, hãy dùng `\SeqGet` trước rồi dùng macro kết quả.

---

### 8. `\SeqPrint` — In Định dạng Toán học, Tiền tệ & Phần trăm

* **Mục đích:** Tự động kích hoạt Lazy Cache (nếu cần) và định dạng giá trị theo 8 kiểu trình bày chuẩn SGK và tài chính. *(Cú pháp: Dual-Entry)*

#### Cú pháp chuẩn
```latex
\SeqPrint{<id>.<prop>}
\SeqPrint{<id>.<prop>}[fmt=money, unit-scale=1e6, decimals=2, decimal-mark=comma]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| **`id`** | `<id>.<prop>` | *(từ `{...}`)* | **Bắt buộc** (đường dẫn dạng `id.prop`). |
| `fmt` | `auto` \| `frac` \| `dec` \| `surd` \| `money` \| `percent` \| `list` \| `raw` | `auto` | Kiểu định dạng đầu ra (xem minh họa 8 kiểu ở MWE bên dưới). |
| `decimals` | Số nguyên $\ge 0$ | `2` (`0` với `money`) | Số chữ số thập phân khi dùng `dec`, `money` hoặc `percent`. |
| `decimal-mark` | `dot` \| `comma` | `dot` | Dấu phân cách thập phân (`.`) hoặc (`,`). |
| `unit-scale` | Số thực dương (vd. `1e6`) | `1` | Chia giá trị cho hệ số tỉ lệ trước khi in (vd. đổi VNĐ sang triệu đồng). |

#### Ví dụ Tự chạy (MWE) — Đầy đủ 8 kiểu `fmt`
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
\SeqRepeatDecimal{rd}[value={0,(36)}]
\SeqCheck{rad}[type=gp, param=m, terms={m, m+1, 2*m+3}]
\SeqAP{xen}[insert=3, between={2, 14}]
\FinCompound{tk1}[principal=100000000, rate=6\%, years=5]

\begin{itemize}
  \item \texttt{auto}: $\SeqPrint{rd.fraction}[fmt=auto]$
  \item \texttt{frac}: $\SeqPrint{rd.fraction}[fmt=frac]$
  \item \texttt{dec}: $\SeqPrint{rd.fraction}[fmt=dec, decimals=3, decimal-mark=comma]$
  \item \texttt{surd}: $\SeqPrint{rad.solutions}[fmt=surd]$
  \item \texttt{money}: \SeqPrint{tk1.final_amount}[fmt=money] VNĐ
        (\SeqPrint{tk1.final_amount}[fmt=money, decimals=2, decimal-mark=comma, unit-scale=1e6] triệu)
  \item \texttt{percent}: \SeqPrint{tk1.effective_rate}[fmt=percent, decimals=2]
  \item \texttt{list}: $\SeqPrint{xen.inserted_terms}[fmt=list]$
  \item \texttt{raw}: \texttt{\SeqPrint{tk1.final_amount}[fmt=raw]}
\end{itemize}
\end{document}
```
> **Kết quả PDF dự kiến:** Hiển thị lần lượt $\frac{4}{11}$, $\frac{4}{11}$, `0,364`, $\frac{-1+\sqrt{5}}{2}, \frac{-1-\sqrt{5}}{2}$, `133.822.558 VNĐ (133,82 triệu)`, `6.00%`, `5, 8, 11`, và `133822558`.

---

### 9. `\SeqGet` — Lưu Thuộc tính Vào Macro Cục bộ

* **Mục đích:** Kích hoạt Lazy Cache (nếu cần) và gán giá trị thô vào một macro LaTeX cục bộ theo nhóm hiện hành để tái sử dụng nhiều lần. *(Cú pháp: Dual-Entry)*

#### Cú pháp chuẩn
```latex
\SeqGet{<id>.<prop>}[into=\myMacro]
\SeqGet[id=<id>.<prop>, into=\myMacro]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| **`id`** | `<id>.<prop>` | *(từ `{...}`)* | **Bắt buộc**. |
| **`into`** | Tên macro `\ten` | *(bắt buộc)* | Macro nhận giá trị thô (chỉ có hiệu lực trong nhóm TeX hiện tại). |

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
\SeqAP{ap1}[u1=3, d=4]
\SeqGet{ap1.term.25}[into=\soHangHaiLam]
Số hạng thứ 25 là $\soHangHaiLam$.
\end{document}
```
> **Kết quả PDF dự kiến:** `Số hạng thứ 25 là 99.`

> [!WARNING]
> Để bảo vệ hệ thống TeX không bị phá hỏng, `\SeqGet` từ chối ghi đè **15 macro hệ thống được bảo vệ** sau (và sẽ phát lỗi `protected-macro-target`):
> `\def`, `\edef`, `\gdef`, `\xdef`, `\let`, `\box`, `\begin`, `\end`, `\document`, `\section`, `\SeqVal`, `\SeqPrint`, `\SeqGet`, `\SeqAP`, `\SeqFormatShortAnswer`.
