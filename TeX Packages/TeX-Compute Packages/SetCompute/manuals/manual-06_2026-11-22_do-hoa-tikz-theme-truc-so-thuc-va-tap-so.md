# Tập 6 — Đồ họa TikZ: Theme 3 Tầng, Trục Số thực & Tháp Tập số

**Mục tiêu:** Làm chủ hệ thống **Theme Engine 3 tầng**, nguyên tắc **Z-Order 5 lớp** và **5 lệnh** đồ họa TikZ cho trục số thực, so sánh nhiều trục số (có fallback Beamer) và tháp bao hàm tập số.

---

## Mục lục Tập 6
1. [Kiến trúc Z-Order 5 Lớp & Theme Engine (`\SetTikzThemeDefine`, `\SetTikzThemeUse`)](#1-theme-engine)
2. [Vẽ Trục số thực đơn (`\SetTikzNumberLine`)](#2-numline)
3. [So sánh 2–4 Trục số Gióng dọc (`\SetTikzCompareLines`)](#3-comparelines)
4. [Tháp Bao hàm Hệ thống Tập số (`\SetTikzNumberHierarchy`)](#4-hierarchy)

---

<a id="1-theme-engine"></a>
## 1. Kiến trúc Z-Order 5 Lớp & Theme Engine

Mọi hình vẽ TikZ của `fastset` luôn tuân thủ thứ tự chồng lớp **Z-Order 5 Lớp bất biến**:
1. **Lớp 1:** Nền `bg` & vùng gạch chéo bỏ đi `///` / vùng tô Ven.
2. **Lớp 2:** Đường gióng dọc nét đứt & lưới tọa độ.
3. **Lớp 3:** Trục số chính, đoạn giữ lại in đậm, đường viền vòng Ven / cạnh Hasse.
4. **Lớp 4:** Ngoặc `[ ] ( )` hoặc chấm `● ○`, nút đồ thị, khung bo Karnaugh.
5. **Lớp 5:** Nhãn đầu mút, số miền Ven & chú thích có nền `halo` trùng `bg`.

### 1.1. Bảng 5 Preset tích hợp & 11 Màu công khai `fs*`
- **5 Preset sẵn có:** `sgk-vietnam` (mặc định), `exam-bw` (đen trắng in đề thi), `modern-color`, `beamer-slide`, `blueprint-dark` (`dark-theme=true`, nền xanh đậm).
- **11 Tên màu RGB chuẩn:** `fsPrimary`, `fsSecondary`, `fsAccent`, `fsKeep`, `fsDiscard`, `fsGrid`, `fsText`, `fsBg`, `fsShadeA`, `fsShadeB`, `fsHighlight`.

### 1.2. `\SetTikzThemeDefine` & `\SetTikzThemeUse` — Định nghĩa & Kích hoạt Theme
Cho phép tạo theme con kế thừa từ một preset cha nhưng tùy biến riêng nền (`bg=none` hoặc màu mới) mà không làm dính nền của preset cha.

**Cú pháp chuẩn:**
```latex
\SetTikzThemeDefine{<tên theme>}[ parent = <preset>, bg = <màu|none>, dark-theme = true|false, primary = <màu> ]
\SetTikzThemeUse{<tên theme>}
```

**Bảng Khóa Tham số (`Keys` của `\SetTikzThemeDefine`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| `parent` | Tên preset cha | `sgk-vietnam` | Theme cha để kế thừa bảng màu. |
| `bg` | Tên màu hoặc `none` | *(theo `parent`)* | Đặt `bg = none` để nền trong suốt khi nhúng vào khung sẵn. |
| `dark-theme` | `true` \| `false` | `false` | Bật chế độ nền tối. |
| `primary`, `secondary`, `accent`, `text` | Màu TikZ/xcolor | *(theo `parent`)* | Ghi đè từng vai trò màu cụ thể. |

**Ví dụ Tự chạy (MWE) về Theme 3 tầng & Smart Context:**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\SetReal{A}[ expr = { [-2; 3) } ]
\SetTikzThemeDefine{chalkboard}[ parent = blueprint-dark, bg = none, primary = {green!60!white} ]

\begin{document}
\par\noindent Preset \texttt{sgk-vietnam}: \SetTikzNumberLine{A}[ theme = sgk-vietnam ]
\par\medskip\noindent Preset \texttt{exam-bw}: \SetTikzNumberLine{A}[ theme = exam-bw ]
\par\medskip\noindent Preset \texttt{blueprint-dark}: \SetTikzNumberLine{A}[ theme = blueprint-dark ]
\par\medskip\noindent Theme con \texttt{chalkboard} (\texttt{bg=none}): \SetTikzNumberLine{A}[ theme = chalkboard ]
\end{document}
```

---

<a id="2-numline"></a>
## 2. `\SetTikzNumberLine` — Vẽ Trục số thực đơn *(Dual-Entry)*
Ánh xạ tập thực lên trục số theo thang `rank` (giãn đều mọi đầu mút vào $[0.14W, 0.86W]$) hoặc `linear`, vẽ phần bỏ đi gạch chéo `///`, đoạn giữ lại đậm và tự động so le nhãn đầu mút.

**Cú pháp chuẩn:**
```latex
\SetTikzNumberLine{<id>}
\SetTikzNumberLine{<id>}[ scale-mode = rank|linear, bracket-style = vn|dot, stagger-labels = true, width = 10 ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | ID `real-set` hoặc `param-cond` | *(bắt buộc)* | Tập số thực cần biểu diễn trên trục số. |
| `scale-mode` | `rank` \| `linear` | `rank` | `rank` chống dính nhãn khi các mút cách rất xa nhau (VD: $-100, 2, 5/2, 50$). |
| `bracket-style` | `vn` \| `dot` | `vn` | `vn` vẽ ngoặc vuông/tròn `[ ] ( )` chuẩn SGK; `dot` vẽ chấm `● ○`. |
| `stagger-labels` | `true` \| `false` | `true` | Tự động đẩy nhãn so le 2 tầng nếu hai đầu mút đứng quá gần nhau. |
| `show-discard` | `true` \| `false` | `true` | Gạch chéo `///` phần bù bị loại bỏ. |
| `width` | Số thực (cm) | `10` | Chiều rộng trục số. |
| `theme`, `bg` | Tên theme / màu \| `none` | *(theo global)* | Ghi đè theme cục bộ cho riêng hình này. |

**Ví dụ Tự chạy (MWE):**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

% Các mút cách rất lệch nhau: -100, 2, 5/2, 50 -> rank giãn đều cực đẹp!
\SetReal{A}[ expr = { [-100; 2) \cup (5/2; 50] } ]

\begin{document}
\par\noindent Ngoặc Việt Nam (`rank`): \SetTikzNumberLine{A}[ scale-mode = rank, bracket-style = vn ]
\par\medskip\noindent Chấm tròn (`dot`): \SetTikzNumberLine{A}[ bracket-style = dot ]
\end{document}
```

---

<a id="3-comparelines"></a>
## 3. `\SetTikzCompareLines` — So sánh 2–4 Trục số Gióng dọc
Gom toàn bộ đầu mút của $2..4$ tập lên **cùng một thang `rank` chung**, vẽ đường gióng dọc nét đứt xuyên qua các dòng để học sinh nhìn ngay được giao, hợp, hiệu.

**Cú pháp chuẩn:**
```latex
\SetTikzCompareLines{<id1, id2, ...>}[ width = 10, row-gap = 1.1, step = none|beamer ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** (hoặc `{id1, id2, ...}`) | Danh sách 2–4 ID `real-set` | *(bắt buộc)* | Các tập cần vẽ chồng gióng thẳng hàng. |
| `bracket-style` | `vn` \| `dot` | `vn` | Kiểu đầu mút trên tất cả các dòng. |
| `step` | `none` \| `beamer` | `none` | `beamer`: xuất từng dòng theo overlay `\only<k->` (tự hạ cấp mượt trên `article`). |
| `width` | Số thực (cm) | `10` | Chiều rộng trục số. |
| `row-gap` | Số thực (cm) | `1.1` | Khoảng cách đứng giữa các trục số. |
| `theme`, `bg` | Tên theme / màu \| `none` | *(theo global)* | Ghi đè theme cục bộ. |

**Ví dụ Tự chạy (MWE — chạy an toàn `step=beamer` ngay trên `article`):**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\SetReal{A}[ expr = { [-3; 2) } ]
\SetReal{B}[ expr = { [0; 5] } ]
\SetEval{AB}[ expr = { A \cap B }, label = {A \cap B} ]

\begin{document}
\SetTikzCompareLines{A, B, AB}[ step = beamer, width = 10 ]
\end{document}
```

---

<a id="4-hierarchy"></a>
## 4. `\SetTikzNumberHierarchy` — Tháp Bao hàm Hệ thống Tập số
Vẽ 5 hình chữ nhật bo góc lồng nhau $\mathbb{N}^* \subset \mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$, tự động phân loại và chấm nhãn từng số trong danh sách `samples`.

**Cú pháp chuẩn:**
```latex
\SetTikzNumberHierarchy[ samples = { 3, 0, -2, 1/2, sqrt(2) }, width = 9 ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| `samples` | Danh sách số mẫu | `3, 0, -2, 1/2, sqrt(2)` | Các số cần tự động phân loại vào đúng vùng $\mathbb{N}^*$, $\mathbb{N}$, $\mathbb{Z}$, $\mathbb{Q}$, $\mathbb{R}$. |
| `width` | Số thực (cm) | `9` | Chiều rộng khung $\mathbb{R}$ ngoài cùng. |
| `theme`, `bg` | Tên theme / màu \| `none` | *(theo global)* | Ghi đè theme cục bộ. |

**Ví dụ Tự chạy (MWE):**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\begin{document}
\SetTikzNumberHierarchy[ samples = { 3, 0, -2, 1/2, sqrt(2) } ]
\end{document}
```
