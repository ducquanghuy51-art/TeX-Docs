# Tập 6: Đồ họa TikZ — Hệ thống Theme 3 Tầng & Trực quan hóa Dãy số

[← Tập 5: Bảng biểu & Khảo thí](manual-05_2026-11-22_bang-bieu-loi-giai-sgk-va-khao-thi-thpt-2025.md) · [Mục lục Tổng](README.md) · [Tập 7: Đồ họa TikZ Tài chính →](manual-07_2026-11-22_do-hoa-tikz-tai-chinh-va-tich-hop-nang-cao.md)

---

## Tổng quan Kiến trúc Z-Order 5 Lớp & Theme 3 Tầng

Mọi hình vẽ của `fastseq` đều tuân theo **5 lớp xếp chồng bất biến (Z-Order)**:
`Lớp 1 (Nền bg & Băng ε)` $\to$ `Lớp 2 (Lưới & Trục Nice Numbers)` $\to$ `Lớp 3 (Đường nối / Cột / Đường y=L)` $\to$ `Lớp 4 (Điểm chấm rời rạc)` $\to$ `Lớp 5 (Nhãn số liệu có viền Halo trùng màu nền)`. Nhờ vậy, không bao giờ xảy ra tình trạng đường nét cắt ngang chữ số!

### 5 Preset Dựng sẵn & 16 Màu RGB Chuẩn

| Preset | Nền (`bg`) | Điểm / Cột chính | Đường $y=L$ / Nhấn | Bối cảnh khuyên dùng |
|---|---|---|---|---|
| `sgk-vietnam` *(mặc định)* | `none` | `fgPrimary` | `fgAccent` | SGK & Giáo án Toán 11 |
| `exam-bw` | `none` | `black` | `black` (+ `pattern`) | Đề thi in photocopy đen trắng |
| `modern-color` | `fgBgLight` | `fgIndigo` | `fgAmber` | Chuyên đề màu hiện đại |
| `beamer-slide` | `none` | `fgPrimary` (chấm to `2.6pt`) | `fgAccent` (`1.3pt`) | Slide trình chiếu Beamer |
| `blueprint-dark` | `fgBgDark` | `fgCyan` (`dark-theme=true`) | `fgYellow` | Bài giảng nền tối |

**16 Màu RGB dựng sẵn dùng trực tiếp với `bg=` hoặc TikZ:**
`fgPrimary` `(30,64,175)`, `fgAccent` `(220,38,38)`, `fgSecondary` `(15,118,110)`, `fgMuted` `(100,116,139)`, `fgGrid` `(226,232,240)`, `fgBgLight` `(250,251,253)`, `fgBgDark` `(15,23,42)`, `fgBand` `(254,226,226)`, `fgHaloLight` `(255,255,255)`, `fgHaloDark` `(15,23,42)`, `fgTextDark` `(15,23,42)`, `fgChalkBg` `(26,58,42)` *(bảng xanh phấn)*, `fgIndigo` `(79,70,229)`, `fgAmber` `(217,119,6)`, `fgCyan` `(56,189,248)`, `fgYellow` `(250,204,21)`.

---

## Phần A — Cấu hình Theme 3 Tầng (`\SeqTikzSet`, `\SeqTikzDefineStyle`)

### 1. `\SeqTikzSet` — Thiết lập Giao diện Cục bộ

* **Mục đích:** Thay đổi tạm thời theme, màu nền `bg`, kích thước hoặc nét vẽ cho các biểu đồ trong nhóm LaTeX hiện tại. *(Cú pháp: Chỉ nhận `[...]`)*

#### Cú pháp chuẩn
```latex
\SeqTikzSet[theme=modern-color, width=8cm, height=5cm]
\SeqTikzSet[preset=blueprint-dark, bg=fgChalkBg, dark-theme=true, sketch=true]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| `theme` / `preset` | Tên preset hoặc style tự định nghĩa | `sgk-vietnam` | Nạp bộ màu và kích thước nét chuẩn của theme. |
| `bg` | Tên màu hoặc `none` | `none` | Màu nền khung vẽ; tự động đồng bộ màu `halo` của nhãn. |
| `dark-theme` | `true` \| `false` | `false` | Đổi chữ và trục sang màu trắng tương phản cao. |
| `sketch` | `true` \| `false` | `false` | Bật cờ phong cách vẽ tay Handwriting. |
| `width`, `height` | Kích thước (vd. `7.5cm`) | `7.5cm`, `4.6cm` | Kích thước vật lý khung đồ thị trên giấy. |
| `point-size`, `line-width` | Kích thước (vd. `2pt`) | `1.8pt`, `0.9pt` | Độ lớn chấm tròn và độ dày nét vẽ. |
| `point-style`, `limit-style`, `bar-style` | Chuỗi tùy chọn TikZ | *(rỗng)* | Tùy biến sâu thêm cho điểm, đường giới hạn và cột. |

#### Hiệu ứng & Phạm vi
Có hiệu lực cục bộ bên trong môi trường/nhóm `{...}` chứa nó; tự động đồng bộ `halo = bg` (hoặc `white` nếu `bg=none`).

#### Ví dụ Tự chạy (MWE)
*(Xem ví dụ kết hợp cùng `\SeqTikzDefineStyle` ở mục 2 ngay bên dưới.)*

---

### 2. `\SeqTikzDefineStyle` — Đăng ký Style Toàn Tài liệu

* **Mục đích:** Tạo một tên theme riêng dùng chung cho toàn bộ tài liệu (kế thừa một preset có sẵn rồi ghi đè `bg=`, `dark-theme=`, `sketch=`, ...). *(Cú pháp: Chỉ nhận `{name}[...]`)*

#### Cú pháp chuẩn
```latex
\SeqTikzDefineStyle{chalkboard}[preset=blueprint-dark, bg=fgChalkBg, sketch=true]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| **`<name>`** | Tên style mới | *(bắt buộc)* | Truyền trong `{...}` để dùng lại qua `theme=<name>`. |
| `preset`, `bg`, `dark-theme`, `sketch`, `width`, `height`, ... | Như `\SeqTikzSet` | *(theo `preset`)* | Các khóa ghi đè lên preset cha (màu `bg=` mới không bị dính nền cha). |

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

\SeqTikzDefineStyle{chalkboard}[preset=blueprint-dark, bg=fgChalkBg, sketch=true]

\begin{document}
\SeqFormula{dayA}[var=n, expr={(3*n - 2)/(n + 1)}]
\SeqLimit{dayA}[epsilon=0.4, into=limA]

{\SeqTikzSet[theme=chalkboard]
 \SeqTikzPlot{dayA}[count=10, limit=limA, show-epsilon-band=true]}
\end{document}
```
> **Kết quả PDF dự kiến:** Đồ thị nền bảng xanh phấn `fgChalkBg`, chữ trắng sắc nét và nhãn có viền `halo` trùng màu `fgChalkBg`.

> [!TIP]
> Khi kế thừa `blueprint-dark` để làm bảng phấn xanh `bg=fgChalkBg`, hệ thống tự động giữ lại `dark-theme=true` (chữ trắng, lưới sáng) nhưng thay cả nền lẫn `halo` sang `fgChalkBg`.

---

## Phần B — 4 Lệnh Vẽ Dãy số, Giới hạn, Truy hồi & CSN Hình học

### 3. `\SeqTikzPlot` — Đồ thị Điểm Rời rạc $(n, u_n)$ & Dải Hội tụ $\varepsilon$

* **Mục đích:** Vẽ đồ thị dãy số $(n, u_n)$, đường tiệm cận ngang $y = L$, vùng tô băng $\varepsilon = (L-\varepsilon, L+\varepsilon)$ và hỗ trợ hiệu ứng từng bước cho slide Beamer. *(Cú pháp: Chỉ nhận `{seq-id}[...]`)*

#### Cú pháp chuẩn
```latex
\SeqTikzPlot{dayA}[count=12, limit=limA, show-epsilon-band=true]
\SeqTikzPlot{dayA}[count=10, step=beamer, theme=beamer-slide]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| `from`, `count` | Số nguyên | `from=1`, `count=12` | Vẽ từ chỉ số `from` với `count` số hạng. |
| `limit` | ID đối tượng giới hạn | *(tự dò trên `seq`)* | Nguồn lấy giá trị $L$ và $\varepsilon$. |
| `show-limit-line` | `auto` \| `true` \| `false` | `auto` | Vẽ đường nét đứt $y = L$ khi giới hạn hữu hạn. |
| `show-epsilon-band` | `true` \| `false` | `false` | Tô dải màu $(L-\varepsilon, L+\varepsilon)$. |
| `connect-dots` | `true` \| `false` | `false` | Nối các điểm $(n, u_n)$ bằng đường gấp khúc. |
| `step` | `all` \| `beamer` | `all` | Chế độ từng bước trên lớp `beamer` (tự hạ cấp an toàn về bước cuối trên `article`). |
| `theme`, `bg`, `width`, `height` | Như `\SeqTikzSet` | *(theo cấu hình)* | Ghi đè cục bộ cho riêng hình này. |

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

% step=beamer tự hạ cấp mượt trên lớp article mà không báo lỗi
\SeqTikzPlot{dayA}[theme=modern-color, count=12, limit=limA, show-epsilon-band=true, connect-dots=true, step=beamer]
\end{document}
```
> **Kết quả PDF dự kiến:** Biểu đồ $12$ điểm nối nét, đường $y=3$ nét đứt cam, băng $\varepsilon$ vàng dịu, không lỗi trên `article`.

---

### 4. `\SeqTikzCobweb` — Biểu đồ Mạng nhện (Cobweb Diagram)

* **Mục đích:** Vẽ trực quan quá trình hội tụ của dãy truy hồi $u_{n+1} = f(u_n)$ gồm đường phân giác $y=x$, đường $y=f(x)$ (lấy mẫu 80 điểm), đường gấp khúc mũi tên và điểm bất động $(L, L)$. *(Cú pháp: Chỉ nhận `{rec-id}[...]`)*

#### Cú pháp chuẩn
```latex
\SeqTikzCobweb{rec1}[steps=5, range={0, 7}, theme=sgk-vietnam]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| `steps` | Số nguyên dương | `6` | Số bước mạng nhện cần vẽ. |
| `range` | `{xmin, xmax}` | `{0, 7}` | Miền trục hoành và trục tung (**bắt buộc bọc `{...}`**). |
| `show-arrows` | `true` \| `false` | `true` | Vẽ mũi tên chỉ hướng di chuyển ngang/dọc. |
| `show-fixed-point` | `true` \| `false` | `true` | Đánh dấu giao điểm $(L, L)$. |
| `width`, `theme`, `bg` | Kích thước, tên theme | `width=6.5cm` | Cạnh hình vuông đồ thị và chủ đề màu. |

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
\SeqTikzCobweb{rec1}[theme=sgk-vietnam, steps=5, range={0, 7}]
\end{document}
```
> **Kết quả PDF dự kiến:** Đồ thị vuông với $y=x$, $y=\frac{1}{2}x+3$, đường mạng nhện mũi tên đỏ tiến từ $u_1=2$ về điểm bất động $(6,6)$.

---

### 5. `\SeqTikzPartialSums` — Biểu đồ Cột Tổng Riêng phần $S_n$

* **Mục đích:** Vẽ biểu đồ cột các tổng riêng phần $S_1, S_2, \dots, S_k$ kèm đường tiệm cận ngang $y = S_\infty$ (nếu là CSN lùi vô hạn). *(Cú pháp: Chỉ nhận `{seq-id}[...]`)*

#### Cú pháp chuẩn
```latex
\SeqTikzPartialSums{HinhVuong}[count=6, show-infinite-line=true, width=6.5cm]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| `count` | Số nguyên dương | `8` | Số lượng cột $S_1 \dots S_k$. |
| `show-infinite-line` | `true` \| `false` | `true` | Vẽ đường nét đứt $y = S_\infty$ (khi dãy có `infinite_sum`). |
| `show-values` | `true` \| `false` | `true` | Ghi giá trị số trên đỉnh mỗi cột. |
| `width`, `height`, `theme`, `bg` | Kích thước, theme | `7.5cm`, `4.6cm` | Tùy chỉnh kích thước và màu sắc. |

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
\SeqGP{HinhVuong}[u1=16, q=1/2]
\SeqTikzPartialSums{HinhVuong}[count=6, show-infinite-line=true, width=7cm]
\end{document}
```
> **Kết quả PDF dự kiến:** 6 cột tổng $16, 24, 28, 30, 31, 31.5$ tiến sát đường ngang $S_\infty = 32$.

---

### 6. `\SeqTikzGeometric` — Trực quan hóa Hình học CSN Lùi Vô hạn

* **Mục đích:** Vẽ 3 mô hình hình học kinh điển trong SGK Toán 11 từ đối tượng `\SeqGP`: quả bóng nảy (`bouncing-ball`), hình vuông nội tiếp (`nested-square`) và tam giác đều nội tiếp (`nested-triangle`). *(Cú pháp: Chỉ nhận `{gp-id}[...]`)*

#### Cú pháp chuẩn
```latex
\SeqTikzGeometric{Bong}[mode=bouncing-ball, steps=5, width=8.5cm]
\SeqTikzGeometric{HinhVuong}[mode=nested-square, steps=5, width=5.5cm]
\SeqTikzGeometric{TamGiac}[mode=nested-triangle, steps=4, width=5.5cm]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| `mode` | `bouncing-ball` \| `nested-square` \| `nested-triangle` | `bouncing-ball` | Chọn 1 trong 3 mô hình hình học CSN. |
| `steps` | Số nguyên dương | `5` | Số nhịp nảy hoặc số hình lồng nhau. |
| `show-labels` | `true` \| `false` | `true` | Hiển thị nhãn độ cao $h_0, h_1, \dots$ cho `bouncing-ball`. |
| `width`, `theme`, `bg` | Kích thước, theme | `width=8cm` | Chiều rộng hình vẽ và chủ đề màu. |

#### Ví dụ Tự chạy (MWE) — Đầy đủ cả 3 mô hình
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
\SeqGP{Bong}[u1=10, q=3/5]
\SeqGP{HinhVuong}[u1=16, q=1/2]

\SeqTikzGeometric{Bong}[mode=bouncing-ball, steps=5, width=8.5cm, theme=modern-color]

\medskip
\SeqTikzGeometric{HinhVuong}[mode=nested-square, steps=5, width=5cm, theme=sgk-vietnam]
\quad
\SeqTikzGeometric{HinhVuong}[mode=nested-triangle, steps=4, width=5cm, theme=exam-bw]
\end{document}
```
> **Kết quả PDF dự kiến:** Hiển thị đủ 3 hình: quỹ đạo parabol quả bóng nảy $h_0=10$, dãy 5 hình vuông xoay $45^\circ$ lồng nhau, và dãy 4 tam giác đều nội tiếp.
