# Tập 7 — Đồ họa TikZ: Biểu đồ Ven, Hasse, Đề-các, Karnaugh & Xuất Tọa độ

**Mục tiêu:** Làm chủ **5 lệnh** đồ họa TikZ chuyên biệt cho biểu đồ Ven có tô miền logic, biểu đồ Hasse tập con, lưới tích Đề-các, bìa Karnaugh kèm nhóm cuốn 4 góc và kỹ thuật xuất tọa độ tích hợp TikZ thuần.

---

## Mục lục Tập 7
1. [Biểu đồ Ven 2–3 Tập & Tô miền Logic (`\SetTikzVenn`)](#1-tikzvenn)
2. [Biểu đồ Hasse Tập con (`\SetTikzHasse`)](#2-tikzhasse)
3. [Lưới Tích Đề-các & Quan hệ (`\SetTikzCartesian`)](#3-tikzcart)
4. [Bìa Karnaugh & Nhóm cuốn 4 góc (`\LogicTikzKarnaugh`)](#4-tikzkmap)
5. [Xuất Tọa độ & Smart Context (`\SetTikzExportCoords`)](#5-tikzexport)

---

<a id="1-tikzvenn"></a>
## 1. `\SetTikzVenn` — Vẽ Biểu đồ Ven 2–3 Tập & Tô miền biểu thức logic *(Dual-Entry)*
Vẽ biểu đồ Ven cho 2 hoặc 3 tập từ đối tượng `venn`, tự động tô sáng miền thỏa mãn biểu thức logic `shade` bằng `\clip` + `even odd rule` và ghi số lượng từng miền với `halo` sạch.

**Cú pháp chuẩn:**
```latex
\SetTikzVenn{<venn id>}[ shade = { <biểu thức tập hợp> }, show-counts = true, radius = 1.45 ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | ID đối tượng `venn` | *(bắt buộc)* | Đối tượng tạo bởi `\SetVenn` hoặc `\SetVennCount`. |
| `shade` | Biểu thức logic/tập hợp | *(không tô)* | Hỗ trợ `\cup`, `\cap`, `\setminus`, `\neg`, ngoặc `(...)`, VD: `(T \cup L) \setminus H`. |
| `show-counts` | `true` \| `false` | `true` | Hiển thị số lượng phần tử vào đúng tâm hình học từng miền (kèm halo). |
| `radius` | Số thực (cm) | `1.45` | Bán kính mỗi vòng tròn tập hợp. |
| `theme`, `bg` | Tên theme / màu \| `none` | *(theo global)* | Ghi đè theme cục bộ. |

**Ví dụ Tự chạy (MWE):**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\SetVennCount{V3}[ mode = exact, universe = 45, sets = { T, L, H },
  counts = { T:25, L:22, H:18, T&L:10, T&H:8, L&H:6, T&L&H:3 } ]

\begin{document}
Miền $(T \cup L) \setminus H$:\\
\SetTikzVenn{V3}[ shade = { (T \cup L) \setminus H }, show-counts = true ]
\end{document}
```

---

<a id="2-tikzhasse"></a>
## 2. `\SetTikzHasse` — Vẽ Biểu đồ Hasse Tập con *(Dual-Entry)*
Tự động phân tầng các tập con theo lực lượng $|S|$ từ dưới lên trên và chỉ nối các cạnh phủ tối thiểu $S \subset T$ với $|T| = |S| + 1$.

**Cú pháp chuẩn:**
```latex
\SetTikzHasse{<power-set hoặc between id>}[ xgap = 1.6, ygap = 1.1 ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | ID của `power-set` hoặc `between` | *(bắt buộc)* | Đối tượng chứa danh sách `subsets`. |
| `xgap` | Số thực (cm) | `1.6` | Khoảng cách ngang giữa các nút cùng tầng. |
| `ygap` | Số thực (cm) | `1.1` | Khoảng cách đứng giữa hai tầng lực lượng liên tiếp. |
| `theme`, `bg` | Tên theme / màu \| `none` | *(theo global)* | Ghi đè theme cục bộ. |

**Ví dụ Tự chạy (MWE):**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\SetFinite{S}[ elements = { 1, 2, 3 } ]
\SetPowerSet{PS}[ of = S ]

\begin{document}
\SetTikzHasse{PS}[ xgap = 1.6, ygap = 1.1 ]
\end{document}
```

---

<a id="3-tikzcart"></a>
## 3. `\SetTikzCartesian` — Vẽ Lưới Tích Đề-các $A \times B$ *(Dual-Entry)*
Vẽ lưới tọa độ Đề-các $A \times B$ và tô nổi bật màu `fsHighlight` cho tất cả các cặp $(a; b)$ thỏa mãn `relation`.

**Cú pháp chuẩn:**
```latex
\SetTikzCartesian{<cartesian id>}[ step = 0.85 ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | ID đối tượng `cartesian` | *(bắt buộc)* | Đối tượng tạo bởi `\SetCartesian`. |
| `step` | Số thực (cm) | `0.85` | Bước lưới giữa hai vạch tọa độ. |
| `theme`, `bg` | Tên theme / màu \| `none` | *(theo global)* | Ghi đè theme cục bộ. |

**Ví dụ Tự chạy (MWE):**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\SetFinite{D1}[ elements = { 1, 2, 3 } ]
\SetFinite{D2}[ elements = { 2, 4 } ]
\SetCartesian{C}[ first = D1, second = D2, relation = { a < b } ]

\begin{document}
\SetTikzCartesian{C}[ step = 0.9 ]
\end{document}
```

---

<a id="4-tikzkmap"></a>
## 4. `\LogicTikzKarnaugh` — Vẽ Bìa Karnaugh & Nhóm tối thiểu *(Dual-Entry)*
Vẽ lưới mã Gray (`00`, `01`, `11`, `10`) cho hàm 2–4 biến, điền giá trị `1`/`0` và vẽ khung bo tròn các nhóm tối thiểu (tự động vẽ đủ 4 góc bo tròn khi gặp nhóm cuốn 4 góc!).

**Cú pháp chuẩn:**
```latex
\LogicTikzKarnaugh{<karnaugh id>}[ cell = 0.85 ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | ID của `logic-karnaugh` | *(bắt buộc)* | Đối tượng tạo bởi `\LogicKarnaugh`. |
| `cell` | Số thực (cm) | `0.85` | Kích thước cạnh mỗi ô trong bìa Karnaugh. |
| `theme`, `bg` | Tên theme / màu \| `none` | *(theo global)* | Ghi đè theme cục bộ. |

**Ví dụ Tự chạy (MWE):**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\LogicKarnaugh{K4}[ vars = { A, B, C, D }, minterms = { 0, 2, 8, 10 } ]

\begin{document}
Rút gọn: $\SetPrint{K4}$ \quad \LogicTikzKarnaugh{K4}[ cell = 0.9 ]
\end{document}
```

---

<a id="5-tikzexport"></a>
## 5. `\SetTikzExportCoords` — Xuất tọa độ TikZ để chú thích tùy biến *(Dual-Entry)*
Xuất các neo tọa độ `\coordinate (<prefix>ep<k>)` tại các đầu mút của một đối tượng `real-set` bên trong môi trường `tikzpicture` để người dùng vẽ thêm mũi tên hoặc chú thích tự do bằng TikZ thuần.

**Cú pháp chuẩn:**
```latex
\SetTikzExportCoords{<real-set id>}[ prefix = fs_, width = 10 ]
```

**Bảng Khóa Tham số (`Keys`):**

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`id`** | ID đối tượng `real-set` | *(bắt buộc)* | Tập số thực cần xuất tọa độ các đầu mút. |
| `prefix` | Tiền tố tên tọa độ | `fs_` | Tạo các điểm `(<prefix>ep1)`, `(<prefix>ep2)`, ... |
| `width` | Số thực (cm) | `10` | Phải khớp với `width` của `\SetTikzNumberLine` đi kèm. |

**Ví dụ Tự chạy (MWE — Kết hợp Smart Context & `\SetTikzExportCoords`):**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi
\usepackage{amsmath,amssymb}
\usepackage{fastset}

\SetReal{R1}[ expr = { [1; 4) } ]

\begin{document}
\begin{tikzpicture}
  \SetTikzNumberLine{R1}[ bg = none, width = 10 ]
  \SetTikzExportCoords{R1}[ prefix = r_, width = 10 ]
  \draw[fsHighlight, ->, thick] (r_ep1) -- ++(0, 0.55) node[above] {Mút đóng};
  \draw[fsAccent, ->, thick] (r_ep2) -- ++(0, 0.55) node[above] {Mút mở};
\end{tikzpicture}
\end{document}
```

> [!TIP]
> Khi đặt `\SetTikzNumberLine{R1}` bên trong `\begin{tikzpicture} ... \end{tikzpicture}`, luôn truyền `bg = none` và giữ `width` đồng nhất với `\SetTikzExportCoords` để các tọa độ khớp chính xác tuyệt đối.
