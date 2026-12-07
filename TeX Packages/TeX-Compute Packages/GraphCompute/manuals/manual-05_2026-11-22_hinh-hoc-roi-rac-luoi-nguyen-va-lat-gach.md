# Tập 5 — Hình học Rời rạc, Lưới Nguyên & Lát gạch

[Quay lại Mục lục](README.md) | [Trước: Tập 4 — Thuật toán Nâng cao](manual-04_2026-11-22_thuat-toan-do-thi-nang-cao-va-olympic.md)

Tập tài liệu này hướng dẫn **5 lệnh cầu nối** giữa Lý thuyết Đồ thị và Hình học Tổ hợp, Đa giác nguyên trên lưới $\mathbb{Z}^2$, Số học Farey / Stern–Brocot / Frobenius và Bài toán Lát gạch bàn cờ khuyết ô.

---

<a id="graphfrompoints"></a>
## 1. `\GraphFromPoints` — Dựng Đồ thị Hình học từ Tập Điểm Phẳng

- **Công dụng:** Nhận vào một tập điểm 2D có tọa độ hữu tỉ hoặc thập phân và tự động nối cạnh theo 5 quy tắc hình học (`diameter`, `unit-distance`, `threshold`, `convex-hull`, `triangulation`). Đối tượng sinh ra là một **đồ thị hoàn chỉnh** có tọa độ được ghim sẵn.
- **Loại cú pháp:** *Dual-Entry*.

### Cú pháp chuẩn

```latex
\GraphFromPoints{Pts}[points={A/(0,0), B/(3,0), C/(0,4), D/(3,4)}, mode=diameter]
\GraphFromPoints{Unit}[points={P1/(0,0), P2/(1,0), P3/(1/2, 866/1000)}, mode=unit-distance, tol=1/100]
```

### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| **`points`** | `{P1/(x1,y1), P2/(x2,y2), ...}` | *(bắt buộc)* | Danh sách điểm kèm tọa độ `(x,y)` (hỗ trợ số nguyên, phân số `3/2`, thập phân). |
| `mode` | `diameter` \| `unit-distance` \| `threshold` \| `convex-hull` \| `triangulation` | `diameter` | Quy tắc nối cạnh giữa các điểm. |
| `threshold` | Số không âm | `1` | Ngưỡng khoảng cách $d(P_i, P_j) \le \text{threshold}$ cho `mode=threshold`. |
| `tol` | Số không âm | `0` | Sai số cho phép khi kiểm tra khoảng cách đơn vị (`unit-distance`) hoặc ngưỡng. |
| `labels` | `{P1=$...$, ...}` | *(dùng tên điểm)* | Nhãn hiển thị tùy biến. |

### Thuộc tính hay dùng sau khi chạy

Vì đối tượng tạo ra là một đồ thị đầy đủ, bạn dùng trực tiếp `<id>.vertex_count`, `<id>.edge_count`, `<id>.deg.<P>`, hoặc truyền thẳng `<id>` vào các thuật toán và `\GraphTikzDraw`.

### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphFromPoints{Rect}[
  points = {A/(0,0), B/(4,0), C/(4,3), D/(0,3)},
  mode   = diameter
]
\GraphFromPoints{Near}[
  points    = {A/(0,0), B/(2,0), C/(5,0), D/(0,3)},
  mode      = threshold,
  threshold = 3
]

Số cặp đường kính của hình chữ nhật: \GraphVal{Rect.edge_count} cạnh.

Số cặp điểm có khoảng cách $\le 3$ trong \texttt{Near}: \GraphVal{Near.edge_count} cạnh.

\end{document}
```

**Kết quả PDF dự kiến:**
- Số cặp đường kính của hình chữ nhật: `2` cạnh ($AC$ và $BD$ có cùng độ dài lớn nhất $5$).
- Số cặp điểm có khoảng cách $\le 3$ trong `Near`: `3` cạnh ($AB, BC, AD$).

---

<a id="graphconvexhull"></a>
## 2. `\GraphConvexHull` — Bao lồi 2D, Thước kẹp Xoay, Vòng tròn Jung, Lune & Reuleaux

- **Công dụng:** Tìm bao lồi của tập điểm phẳng (Graham Scan hoặc Jarvis March), tính diện tích/chu vi bao lồi, đường kính tập điểm bằng Rotating Calipers, đồng thời tính vòng tròn bao nhỏ nhất Jung, miền Lune và tam giác Reuleaux.
- **Loại cú pháp:** *Dual-Entry*.

### Cú pháp chuẩn

```latex
\GraphConvexHull{CH}[points={A/(0,0), B/(4,0), C/(4,3), D/(0,3), E/(2,1)}, algorithm=graham, jung=true]
```

### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| **`points`** | `{P1/(x1,y1), ...}` | *(bắt buộc)* | Tập điểm 2D đầu vào. |
| `algorithm` | `graham` \| `jarvis` | `graham` | Chọn thuật toán Graham Scan hoặc Jarvis March. |
| `calipers` | `true` \| `false` | `true` | Tìm cặp đối cực (antipodal) và đường kính $D, D^2$. |
| `jung` | `true` \| `false` | `false` | Tính tâm, bán kính vòng tròn bao nhỏ nhất và cận Jung $D/\sqrt{3}$. |
| `lune` | `true` \| `false` | `false` | Tính hai tâm và bán kính miền trăng khuyết Lune. |
| `reuleaux` | `true` \| `false` | `false` | Tính diện tích và chu vi tam giác Reuleaux ứng với đường kính $D$. |
| `trace` | `true` \| `false` | `false` | Ghi nhật ký các bước đẩy/rút ngăn xếp bao lồi và cặp thước kẹp. |

### Thuộc tính hay dùng sau khi chạy

- `<id>.hull_vertices`, `<id>.hull_count`: Danh sách đỉnh trên bao lồi và số đỉnh bao lồi.
- `<id>.area`, `<id>.perimeter`: Diện tích và chu vi bao lồi.
- `<id>.diameter`, `<id>.diameter_sq`, `<id>.diameter_pair`: Đường kính $D$, $D^2$ và cặp điểm tạo đường kính.
- `<id>.jung_center`, `<id>.jung_radius`, `<id>.jung_bound`: Tâm, bán kính vòng tròn Jung và cận trên $D/\sqrt{3}$.
- `<id>.reuleaux_area`, `<id>.reuleaux_perimeter`: Diện tích và chu vi tam giác Reuleaux.

### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

% Đặt các đỉnh bao lồi A, B, C, D lên trước điểm nội địa E
\GraphConvexHull{CH}[
  points   = {A/(0,0), B/(4,0), C/(4,3), D/(0,3), E/(2,1)},
  calipers = true,
  jung     = true,
  reuleaux = true
]

Đỉnh bao lồi (\GraphVal{CH.hull_count} đỉnh): \GraphPrint{CH.hull_vertices}[fmt=list].

Diện tích: \GraphVal{CH.area}; bình phương đường kính $D^2 = \GraphVal{CH.diameter_sq}$
($D = \GraphVal{CH.diameter}$).

Tâm vòng tròn Jung: \GraphVal{CH.jung_center}, bán kính $R = \GraphVal{CH.jung_radius}$.

\end{document}
```

**Kết quả PDF dự kiến:**
- Đỉnh bao lồi (`4` đỉnh): $\{A, B, C, D\}$.
- Diện tích: `12`; bình phương đường kính $D^2 = 25$ ($D = 5$).
- Tâm vòng tròn Jung: `(2,1.5)`, bán kính $R = 2.5$.

> [!WARNING]
> **Lưu ý hạn chế của `calipers=true` trong `v2.0.0`:** Nếu tập điểm của bạn có cặp cạnh đối song song (ví dụ hình chữ nhật hoặc hình bình hành) **và** trong danh sách `points` có điểm nằm bên trong đứng xen trước đỉnh bao lồi cuối cùng, phép quét thước kẹp xoay `calipers=true` có thể gặp lỗi khi biên dịch. **Cách khắc phục rất đơn giản:** luôn xếp các đỉnh bao lồi lên đầu danh sách `points` (như ví dụ trên), hoặc tắt `calipers=false` nếu chỉ cần tính bao lồi.

---

<a id="graphlatticepolygon"></a>
## 3. `\GraphLatticePolygon` — Đa giác Nguyên $\mathbb{Z}^2$, Định lý Pick & Đa thức Ehrhart

- **Công dụng:** Từ danh sách tọa độ nguyên của một đa giác đơn, tính diện tích $S$ (Shoelace), số điểm nguyên trên biên $B$, số điểm nguyên bên trong $I$ (kiểm nghiệm Định lý Pick $S = I + \frac{B}{2} - 1$), đa thức Ehrhart $L_P(t)$ và kiểm tra Định lý Minkowski.
- **Loại cú pháp:** *Dual-Entry*.

### Cú pháp chuẩn

```latex
\GraphLatticePolygon{Poly}[vertices={(0,0), (4,0), (4,3), (0,3)}]
\GraphLatticePolygon{Sym}[vertices={(-2,-1), (2,-1), (2,1), (-2,1)}, minkowski-check=true]
```

### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| **`vertices`** | `{(x1,y1), (x2,y2), ...}` | *(bắt buộc)* | Danh sách tọa độ nguyên liên tiếp theo vòng đa giác (tối thiểu 3 đỉnh; không cần đặt tên đỉnh). |
| `ehrhart` | `true` \| `false` | `true` | Tính đa thức Ehrhart $L_P(t)$ và $L_{\text{int}}(t)$. |
| `list-points` | `true` \| `false` | `true` | Liệt kê cụ thể danh sách tọa độ điểm biên và điểm trong (khi khung bao đủ nhỏ). |
| `minkowski-check` | `true` \| `false` | `false` | Kiểm tra Định lý điểm nguyên Minkowski cho miền lồi đối xứng tâm ($S \ge 4$). |

### Thuộc tính hay dùng sau khi chạy

- `<id>.area`: Diện tích đa giác $S$.
- `<id>.boundary`, `<id>.interior`: Số điểm nguyên trên biên ($B$) và bên trong ($I$).
- `<id>.ehrhart`, `<id>.ehrhart_interior`: Đa thức Ehrhart $L_P(t)$ và $L_{\text{int}}(t)$.
- `<id>.boundary_points`, `<id>.interior_points`: Danh sách các tọa độ nguyên trên biên và bên trong.
- `<id>.minkowski_holds`, `<id>.minkowski_point`: Kết quả kiểm tra Minkowski và tọa độ một điểm nguyên khác gốc $O$.

### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

% Hình chữ nhật 4 x 3 trên lưới nguyên
\GraphLatticePolygon{PickRect}[
  vertices        = {(0,0), (4,0), (4,3), (0,3)},
  ehrhart         = true,
  minkowski-check = false
]

Diện tích Pick: $S = \GraphVal{PickRect.area}$,
điểm biên $B = \GraphVal{PickRect.boundary}$,
điểm trong $I = \GraphVal{PickRect.interior}$.

Đa thức Ehrhart: $L_P(t) = \GraphPrint{PickRect.ehrhart}$.

\end{document}
```

**Kết quả PDF dự kiến:**
- Diện tích Pick: $S = 12$, điểm biên $B = 14$, điểm trong $I = 6$ (khớp $6 + \frac{14}{2} - 1 = 12$).
- Đa thức Ehrhart: $L_P(t) = 12t^2 + 7t + 1$.

> [!TIP]
> Chức năng liệt kê chi tiết toàn bộ điểm nguyên (`list-points=true`) hoạt động cho các đa giác có chu vi điểm biên $\le 2000$ và số điểm trong $\le 4000$. Với các đa giác khổng lồ vượt ngưỡng này, các chỉ số $S, B, I$ và đa thức Ehrhart vẫn được tính chính xác bình thường.

---

<a id="graphfarey"></a>
## 4. `\GraphFarey` — Dãy Farey, Cây Stern–Brocot & Đồng xu Frobenius

- **Công dụng:** Cung cấp 3 công cụ số học rời rạc trong cùng một lệnh (chọn **đúng 1** chế độ mỗi lần gọi):
  1. Sinh dãy phân số Farey $F_n$ (`order=n`).
  2. Dựng cây phân số Stern–Brocot độ sâu $d$ (`stern-brocot-depth=d`, vẽ được thẳng bằng `\GraphTikzDrawTree`).
  3. Giải bài toán đồng xu Frobenius $ax + by$ với $\gcd(a,b) = 1$ (`frobenius={a,b}`).
- **Loại cú pháp:** *Dual-Entry*.

### Cú pháp chuẩn

```latex
\GraphFarey{F5}[order=5]
\GraphFarey{SB3}[stern-brocot-depth=3]
\GraphFarey{McNug}[frobenius={6,11}]
```

### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| `order` | Số nguyên $n \ge 1$ | *(chưa bật)* | Sinh dãy Farey $F_n$ gồm mọi phân số tối giản trong $[0,1]$ có mẫu $\le n$. |
| `stern-brocot-depth` | Số nguyên $d \ge 0$ | *(chưa bật)* | Sinh cây Stern–Brocot độ sâu $d$ (tạo sẵn cả cấu trúc cây để vẽ). |
| `frobenius` | `{a, b}` ($a,b \ge 1$) | *(chưa bật)* | Tính số Frobenius $g(a,b) = ab - a - b$ và số lượng giá trị không biểu diễn được (khi $\gcd(a,b)=1$). |

### Thuộc tính hay dùng sau khi chạy

- `<id>.mode`, `<id>.count`, `<id>.sequence`: Chế độ chạy, số lượng phần tử và danh sách phân số (với Farey / Stern–Brocot).
- `<id>.frobenius_number`, `<id>.missing_count`: Số lớn nhất không biểu diễn được $g(a,b)$ và tổng số nguyên dương không biểu diễn được $\frac{(a-1)(b-1)}{2}$.

### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

% 1. Dãy Farey bậc 4
\GraphFarey{F4}[order=4]
Dãy Farey $F_4$ (\GraphVal{F4.count} phân số): \GraphVal{F4.sequence}.

% 2. Bài toán đồng xu Frobenius g(6, 11)
\GraphFarey{McNug}[frobenius={6,11}]
Với $a=6, b=11$: số lớn nhất không biểu diễn được là
$g(6,11) = \GraphVal{McNug.frobenius_number}$,
có tất cả \GraphVal{McNug.missing_count} số nguyên dương không biểu diễn được.

\end{document}
```

**Kết quả PDF dự kiến:**
- Dãy Farey $F_4$ (`7` phân số): `0/1,1/4,1/3,1/2,2/3,3/4,1/1`.
- Với $a=6, b=11$: số lớn nhất không biểu diễn được là $g(6,11) = 49$, có tất cả `25` số nguyên dương không biểu diễn được.

> [!WARNING]
> **Ba chế độ loại trừ lẫn nhau:** Trong một lệnh `\GraphFarey`, bạn chỉ được truyền **đúng 1** trong 3 khóa `order`, `stern-brocot-depth`, hoặc `frobenius`. Với `frobenius={a,b}`, nhớ bọc `{...}` quanh cặp số.

---

<a id="graphgridtile"></a>
## 5. `\GraphGridTile` — Lát gạch Bàn cờ Khuyết Ô & Bất biến Phân tích

- **Công dụng:** Phân tích khả năng lát kín một bàn cờ $m \times n$ bị khuyết các ô `holes` bằng gạch thanh $1 \times 2$, $1 \times k$, hoặc `L-tromino` bằng cả phương pháp bất biến (tô màu Caro, căn đơn vị phức) lẫn thuật toán cặp ghép hai phía để tìm phép lát cụ thể hoặc chứng nhân Hall.
- **Loại cú pháp:** *Dual-Entry*.

### Cú pháp chuẩn

```latex
\GraphGridTile{B4}[rows=4, cols=4, holes={(1,1),(4,4)}, tile=1x2]
\GraphGridTile{B6}[rows=6, cols=6, holes={(1,1),(6,6),(2,3)}, tile=1x3, invariant=complex-roots]
```

### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| **`rows`** | Số nguyên dương $m$ | *(bắt buộc)* | Số hàng của bàn cờ. |
| **`cols`** | Số nguyên dương $n$ | *(bắt buộc)* | Số cột của bàn cờ. |
| `holes` | `{(r1,c1), (r2,c2), ...}` | *(rỗng)* | Danh sách các ô bị đục bỏ (chỉ số hàng/cột tính từ 1; nhớ bọc `{...}`). |
| `tile` | `1x2` \| `1x<k>` \| `L-tromino` | `1x2` | Loại gạch dùng để lát bàn cờ. |
| `invariant` | `auto` \| `chessboard` \| `complex-roots` \| `none` | `auto` | Phương pháp bất biến kiểm tra điều kiện cần. |
| `solve` | `true` \| `false` | `true` | Với gạch `1x2`, chạy cặp ghép tìm phép lát cụ thể nếu bất biến chưa loại trừ được. |

### Thuộc tính hay dùng sau khi chạy

- `<id>.cell_count`: Số ô còn lại cần lát.
- `<id>.tileable`: Có lát được không (`true`, `false`, hoặc `unknown` nếu là thanh $1\times k$ / `L-tromino` vượt qua kiểm tra bất biến nhưng không dùng bộ giải cặp ghép).
- `<id>.reason`: Lý do kết luận (`ok`, `area-not-divisible`, `chessboard-imbalance`, `complex-invariant-failed`, `hall-bottleneck`, `invariants-passed`).
- `<id>.black_count`, `<id>.white_count`: Số ô đen và số ô trắng trên bàn cờ Caro.
- `<id>.tiling_edges`, `<id>.hall_witness`: Phép lát cụ thể (nếu lát được) hoặc chứng nhân Hall (nếu bị tắc).

### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

% Bài toán kinh điển: bàn cờ 4x4 bị cắt 2 góc chéo (1,1) và (4,4)
\GraphGridTile{B4}[
  rows      = 4,
  cols      = 4,
  holes     = {(1,1), (4,4)},
  tile      = 1x2,
  invariant = chessboard
]

Số ô còn lại: \GraphVal{B4.cell_count}
(ô đen: \GraphVal{B4.black_count}, ô trắng: \GraphVal{B4.white_count}).

Lát được bằng domino $1\times 2$? \GraphPrint{B4.tileable}
(lý do: \texttt{\GraphVal{B4.reason}}).

\end{document}
```

**Kết quả PDF dự kiến:**
- Số ô còn lại: `14` (ô đen: `6`, ô trắng: `8`).
- Lát được bằng domino $1\times 2$? `No` (lý do: `chessboard-imbalance`).

> [!TIP]
> Kết quả từ `\GraphGridTile` có thể đưa thẳng vào `\GraphPrintProofBox{B4}` (ở Tập 6) để sinh ngay hộp chứng minh bất khả thi bằng bất biến Caro, hoặc vẽ trực quan bằng `\GraphTikzDrawGrid{B4}` (ở Tập 7).
