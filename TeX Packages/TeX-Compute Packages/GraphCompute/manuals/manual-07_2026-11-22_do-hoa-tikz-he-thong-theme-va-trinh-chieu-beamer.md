# Tập 7 — Đồ họa TikZ, Hệ thống Theme & Trình chiếu Beamer

[Quay lại Mục lục](README.md) | [Trước: Tập 6 — Bảng, Lời giải & Đề thi](manual-06_2026-11-22_trinh-bay-bang-loi-giai-sgk-va-khao-thi-thpt-2025.md)

Tập tài liệu này hướng dẫn làm chủ toàn bộ **11 lệnh đồ họa TikZ** của `fastgraph`: từ vẽ đồ thị một chạm, hệ thống chủ đề 3 tầng (5 Preset + 11 màu dựng sẵn), kỹ thuật ghép lớp tùy biến, trình chiếu từng bước trên Beamer cho tới vẽ cây phân tầng, bao lồi hình học và bàn cờ lát gạch / lưới Pick / Farey.

> [!IMPORTANT]
> **Nhắc lại Quy tắc Cú pháp Nhóm TikZ:**
> - **9 lệnh vẽ** (`\GraphTikzDraw`, `\GraphTikzEdges`, `\GraphTikzHighlightPath`, `\GraphTikzVertices`, `\GraphTikzDrawStep`, `\GraphTikzDrawTree`, `\GraphTikzDrawHull`, `\GraphTikzDrawGrid`, `\GraphTikzExportCoords`) **bắt buộc** truyền tên đối tượng trong `{...}` ở vị trí đầu tiên: `\GraphTikzDraw{G}[...]`.
> - **`\GraphTikzSet`** chỉ nhận `[...]` (không có `{...}`).
> - **`\GraphTikzDefineStyle`** dùng cú pháp *Dual-Entry* (`\GraphTikzDefineStyle{<tên-mới>}[...]`).

---

## Phần A — Hệ thống Chủ đề (Theme Engine) 3 Tầng

Khi vẽ hình, mọi thuộc tính nét vẽ được kết hợp theo thứ tự ưu tiên từ thấp đến cao:
1. **Tầng 1 — 5 Preset nền tảng:** `sgk-vietnam` *(mặc định)*, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`.
2. **Tầng 2 — Cấu hình theo nhóm hoặc toàn tài liệu:** `\GraphTikzSet[...]` (chỉ có hiệu lực trong nhóm `{...}` hoặc môi trường hiện tại) hoặc `\GraphTikzDefineStyle{<tên>}[...]` (đăng ký dùng cho toàn tài liệu).
3. **Tầng 3 — Ghi đè cục bộ trên từng lệnh vẽ:** Các khóa `theme=`, `vertex-style=`, `edge-style=`, `highlight-style=`, `weight-style=`, `bridge-style=`, `canvas-style=` đặt trực tiếp trong `[...]` của lệnh vẽ.

### Bảng So sánh 5 Theme Preset & 11 Màu Dựng sẵn

| Theme ID | Đặc điểm trực quan | Ngữ cảnh khuyên dùng |
| :--- | :--- | :--- |
| `sgk-vietnam` *(mặc định)* | Nền trong suốt, viền đỉnh xanh đậm, tô sáng đỏ, cầu cam đứt nét | Sách giáo khoa, chuyên đề, tài liệu học tập |
| `exam-bw` | Đơn sắc đen trắng nét đậm; khi tô màu đỉnh tự chuyển thành **kiểu viền + nhãn `[1]`, `[2]`...** | Đề thi in photocopy đen trắng |
| `modern-color` | Nền `fgModernBg`, đỉnh `fgModernIndigo`, tô sáng `fgModernAmber`, cầu `fgModernTeal` | Tài liệu hiện đại, bài báo, web PDF |
| `beamer-slide` | Đỉnh lớn (`7.5mm`), nét dày, chữ lớn | Slide trình chiếu bài giảng `beamer` |
| `blueprint-dark` | Nền tối `fgBlueBg`, đỉnh `fgBlueCyan`, tô sáng vàng `fgBlueYellow`, cầu hồng `fgBlueBridge` | Slide nền tối, áp phích kỹ thuật |

**11 màu RGB dựng sẵn** có thể dùng trực tiếp trong các `*-style`:
`fgModernBg`, `fgModernIndigo`, `fgModernSlate`, `fgModernAmber`, `fgModernTeal`, `fgBlueBg`, `fgBlueNode`, `fgBlueCyan`, `fgBlueEdge`, `fgBlueYellow`, `fgBlueBridge`.

---

<a id="graphtikzset"></a>
### 1. `\GraphTikzSet` — Đổi Chủ đề & Style Trong Phạm vi Nhóm Hiện tại

- **Công dụng:** Thiết lập chủ đề mặc định hoặc bổ sung style ở Tầng 2; tự động khôi phục lại như cũ khi thoát khỏi nhóm TeX (`{...}` hoặc môi trường).
- **Loại cú pháp:** Chỉ nhận `[...]` (`\GraphTikzSet[...]`).

#### Cú pháp chuẩn

```latex
\GraphTikzSet[theme=modern-color]
\GraphTikzSet[theme=exam-bw, edge-style={line width=1.1pt}]
```

#### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| `theme` | Tên 1 trong 5 preset hoặc style tự định nghĩa | `sgk-vietnam` | Chọn chủ đề hiện hành trong nhóm TeX đang mở. |
| `vertex-style` | Thuộc tính TikZ node | *(rỗng)* | Nối thêm style cho mọi nút đỉnh. |
| `edge-style` | Thuộc tính TikZ draw | *(rỗng)* | Nối thêm style cho mọi cạnh thường. |
| `highlight-style` | Thuộc tính TikZ draw | *(rỗng)* | Nối thêm style cho đường tô sáng thuật toán. |
| `weight-style` | Thuộc tính TikZ node | *(rỗng)* | Nối thêm style cho nhãn trọng số / số bước Euler. |
| `bridge-style` | Thuộc tính TikZ draw | *(rỗng)* | Nối thêm style cho cạnh cầu. |
| `canvas-style` | Thuộc tính `tikzpicture`/`scope` | *(rỗng)* | Nối thêm tùy chọn cho khung vẽ. |

---

<a id="graphtikzdefinestyle"></a>
### 2. `\GraphTikzDefineStyle` — Đăng ký Chủ đề Riêng Toàn Tài liệu

- **Công dụng:** Tạo một tên chủ đề mới kế thừa từ một trong 5 preset nền tảng kèm các tùy biến cố định để tái sử dụng nhiều lần bằng `theme=<tên-mới>`.
- **Loại cú pháp:** *Dual-Entry* (`\GraphTikzDefineStyle{<tên-style>}[...]`).

#### Cú pháp chuẩn

```latex
\GraphTikzDefineStyle{DeThiToan}[
  preset          = exam-bw,
  vertex-style    = {minimum size=7mm},
  highlight-style = {line width=2.2pt}
]
```

#### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| `preset` | `sgk-vietnam` \| `exam-bw` \| `modern-color` \| `beamer-slide` \| `blueprint-dark` | `sgk-vietnam` | Preset nền tảng để kế thừa. |
| `vertex-style`, `edge-style`, `highlight-style`, `weight-style`, `bridge-style`, `canvas-style` | Thuộc tính TikZ | *(rỗng)* | Các tùy biến gắn cố định vào style mới. |

#### Ví dụ Tự chạy (MWE — 5 Theme & Style Tự định nghĩa)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\GraphTikzDefineStyle{MySGK}[
  preset          = sgk-vietnam,
  highlight-style = {draw=teal, line width=2pt}
]

\begin{document}

\GraphNew{C4}[preset=cycle:4]
\GraphColoring{C4}[mode=vertex, algorithm=exact, into=colC4]

% Lần lượt vẽ trên các theme khác nhau (exam-bw tự gắn [1], [2] lên đỉnh)
\GraphTikzDraw{C4}[theme=modern-color, width=3.5cm] \quad
\GraphTikzDraw{C4}[theme=exam-bw, coloring=colC4, width=3.5cm] \quad
\GraphTikzDraw{C4}[theme=blueprint-dark, width=3.5cm] \quad
\GraphTikzDraw{C4}[theme=MySGK, width=3.5cm]

\end{document}
```

**Kết quả PDF dự kiến:**
- 4 hình chu trình $C_4$ cạnh nhau: `modern-color` nền sáng hiện đại, `exam-bw` đen trắng kèm nhãn `[1]` / `[2]` phân biệt màu tô đỉnh, `blueprint-dark` nền xanh đậm chữ trắng, và `MySGK` kế thừa `sgk-vietnam`.

---

## Phần B — Vẽ Đồ thị Một chạm

<a id="graphtikzdraw"></a>
### 3. `\GraphTikzDraw` — Vẽ Trọn gói Đồ thị & Tô sáng Thuật toán

- **Công dụng:** Vẽ hoàn chỉnh một đồ thị chỉ với 1 dòng lệnh, tự động nhận biết đang nằm ngoài hay bên trong `tikzpicture` (`context=auto`), tự co giãn theo `width`, tách đa cạnh/cạnh ngược chiều, hiển thị trọng số (có nền che nét), bậc đỉnh, cạnh cầu và tô sáng kết quả của **9 loại thuật toán** + tô màu đỉnh.
- **Loại cú pháp:** Vị trí bắt buộc `{<graph-id>}` (`\GraphTikzDraw{<graph-id>}[...]`).

#### Cú pháp chuẩn

```latex
\GraphTikzDraw{G}
\GraphTikzDraw{G}[theme=modern-color, width=6cm, show-weights=true, highlight=sp1, target=D]
\GraphTikzDraw{G}[highlight=cpp1, number-euler-edges=true]
```

#### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| `theme` | Tên preset hoặc style tự định nghĩa | *(theo Tầng 2)* | Chọn chủ đề cho riêng hình này. |
| `context` | `auto` \| `standalone` \| `embedded` | `auto` | Tự bọc `tikzpicture` nếu đang ở ngoài (`standalone`) hoặc chỉ vẽ lớp bên trong `tikzpicture` có sẵn (`embedded`). |
| `width` | Độ dài TeX (vd `6cm`) hoặc `auto` | `auto` | Tự co giãn toàn đồ thị theo bề rộng mong muốn. |
| `scale` | Số thực | `1` | Hệ số nhân thêm tỷ lệ khung nhìn. |
| `vertex-size` | Độ dài TeX | *(theo theme)* | Ghi đè đường kính nút đỉnh. |
| `edge-bend` | `auto` hoặc số độ (vd `25`) | `auto` | Độ cong tách đa cạnh song song và cặp cung ngược chiều (`auto` = 22 độ). |
| `show-weights` | `true` \| `false` | `false` | In trọng số trên cạnh kèm nền che nét (`halo`). |
| `show-degrees` | `true` \| `false` | `false` | Ghi `d=<bậc>` ở phía ngoài mỗi đỉnh. |
| `show-bridges` | `true` \| `false` | `false` | Tự tìm và vẽ nổi bật các cạnh cầu (đồ thị vô hướng). |
| `highlight` | Tên đối tượng kết quả thuật toán | *(rỗng)* | Tô sáng kết quả (`traversal`, `dijkstra`, `floyd-warshall`, `euler`, `hamilton`, `mst`, `matching`, `flow`, `extremal`). |
| `source`, `target` | Tên đỉnh | *(rỗng)* | Chỉ định đỉnh đầu/cuối khi `highlight` là kết quả `dijkstra` hoặc `floyd-warshall`. |
| `coloring` | Tên kết quả `\GraphColoring` | *(rỗng)* | Tô màu đỉnh (hoặc viền + badge `[k]` ở `exam-bw`) hoặc clique đơn sắc Ramsey. |
| `number-euler-edges` | `true` \| `false` | `false` | Đánh số `(1), (2), ...` theo thứ tự bước Euler / Người đưa thư (cạnh đi lặp `copy=2` tự tách nét đứt). |
| `step` | `all` \| `beamer` \| `<số nguyên >= 0>` | `all` | Vẽ toàn bộ đường tô sáng, chỉ `k` cạnh đầu hoặc hiệu ứng Beamer. |
| `overlay-from` | Số nguyên dương | `1` | Slide Beamer bắt đầu khi `step=beamer`. |
| `*-style` | Chuỗi thuộc tính TikZ | *(rỗng)* | 6 khóa ghi đè Tầng 3 (`vertex-style`, `edge-style`, `highlight-style`, `weight-style`, `bridge-style`, `canvas-style`). |

#### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphNew{K4}[preset=complete:4]
\GraphEuler{K4}[chinese-postman=true, into=cppK4]

\begin{center}
  \GraphTikzDraw{K4}[
    theme              = modern-color,
    width              = 5.5cm,
    highlight          = cppK4,
    number-euler-edges = true,
    show-degrees       = true
  ]
\end{center}

\end{document}
```

**Kết quả PDF dự kiến:**
- Đồ thị $K_4$ vẽ theo theme `modern-color` rộng `5.5cm`, có nhãn `d=3` bên ngoài từng đỉnh, đường đi Người đưa thư được tô nổi bật và đánh số thứ tự `(1), (2), ...` (các cạnh lặp tách cung nét đứt).

---

## Phần C — Kỹ thuật Ghép Lớp Tùy biến (Layered Drawing)

Khi bạn muốn chèn thêm chú thích TikZ thuần, vòng tròn khoanh vùng hoặc mũi tên riêng vào giữa các lớp nét của đồ thị, hãy mở `\begin{tikzpicture}...\end{tikzpicture}` và gọi lần lượt 4 lệnh ghép lớp dưới đây.

> [!WARNING]
> **Quy tắc Đồng bộ Hệ tọa độ:** Các lệnh `\GraphTikzEdges`, `\GraphTikzHighlightPath`, `\GraphTikzVertices`, `\GraphTikzExportCoords` **không tự tạo `tikzpicture`**. Bạn phải đặt chúng bên trong `\begin{tikzpicture}...\end{tikzpicture}` và truyền **cùng giá trị `width` và `scale`** cho tất cả các lớp để mọi điểm neo `(fgV-<v>)` khớp 100%.

<a id="graphtikzedges"></a>
### 4. `\GraphTikzEdges` — Vẽ Riêng Lớp Cạnh

- **Công dụng:** Vẽ toàn bộ cạnh nền, nhãn trọng số, cạnh cầu và đặt sẵn các điểm neo ẩn `(fgV-<v>)` đúng kích thước đỉnh.
- **Loại cú pháp:** Vị trí `{<graph-id>}` (`\GraphTikzEdges{<graph-id>}[...]`).
- **Khóa chính:** `theme`, `width`, `scale`, `vertex-size`, `edge-bend`, `show-weights`, `show-bridges`, `edge-style`, `weight-style`, `bridge-style`.

<a id="graphtikzhighlightpath"></a>
### 5. `\GraphTikzHighlightPath` — Vẽ Riêng Lớp Đường đi / Cây Tô sáng

- **Công dụng:** Vẽ chồng lớp nét tô sáng từ kết quả thuật toán lên trên lớp cạnh nền.
- **Loại cú pháp:** Vị trí `{<graph-id>}` (`\GraphTikzHighlightPath{<graph-id>}[highlight=<res-id>, ...]`).
- **Khóa chính:** **`highlight`** *(bắt buộc)*, `source`, `target`, `number-euler-edges`, `step`, `overlay-from`, `theme`, `width`, `scale`, `vertex-size`, `edge-bend`, `highlight-style`, `weight-style`.

<a id="graphtikzvertices"></a>
### 6. `\GraphTikzVertices` — Vẽ Riêng Lớp Đỉnh Trên Cùng

- **Công dụng:** Vẽ các nút đỉnh đè lên đầu các cạnh (có hỗ trợ `coloring=` và `show-degrees`).
- **Loại cú pháp:** Vị trí `{<graph-id>}` (`\GraphTikzVertices{<graph-id>}[...]`).
- **Khóa chính:** `theme`, `width`, `scale`, `vertex-size`, `coloring`, `show-degrees`, `vertex-style`.

<a id="graphtikzexportcoords"></a>
### 7. `\GraphTikzExportCoords` — Xuất Tọa độ TikZ Đã Quy đổi Khung nhìn

- **Công dụng:** Sinh các `\coordinate (<prefix><v>)` ngay trong `tikzpicture` ứng với tọa độ thực tế sau khi đã tự động tịnh tiến và co giãn (kể cả khi tọa độ gốc $> 50$ bị tự động thu gọn).
- **Loại cú pháp:** Vị trí `{<graph-id>}` (`\GraphTikzExportCoords{<graph-id>}[...]`).
- **Khóa chính:** `prefix` (tiền tố tên tọa độ, mặc định rỗng), `width`, `scale`.

#### Ví dụ Tự chạy (MWE — Ghép 3 Lớp + Chú thích bằng Tọa độ Xuất)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphNew{G}[
  vertices = {A/(0,0), B/(2,1.5), C/(4,0), D/(2,-1.5)},
  edges    = {A--B/2, B--C/3, C--D/1, D--A/4, B--D/2}
]
\GraphMST{G}[algorithm=kruskal, into=mstG]

\begin{center}
\begin{tikzpicture}
  % 1. Xuất tọa độ với cùng width=5cm
  \GraphTikzExportCoords{G}[prefix=pt-, width=5cm]
  % 2. Vẽ vùng nền khoanh cụm B-D bằng TikZ thuần phía dưới cùng
  \fill[blue!8, rounded corners=8pt]
    ($(pt-B)+(-0.6,0.6)$) rectangle ($(pt-D)+(0.6,-0.6)$);
  % 3. Chồng lần lượt 3 lớp của fastgraph với cùng width=5cm
  \GraphTikzEdges{G}[width=5cm, show-weights=true]
  \GraphTikzHighlightPath{G}[width=5cm, highlight=mstG]
  \GraphTikzVertices{G}[width=5cm]
  % 4. Dùng điểm neo sẵn (fgV-A) để gắn ghi chú
  \node[left=4mm, font=\footnotesize\itshape] at (fgV-A.west) {Xuất phát};
\end{tikzpicture}
\end{center}

\end{document}
```

**Kết quả PDF dự kiến:**
- Vùng chữ nhật xanh nhạt nằm gọn dưới lớp cạnh và đỉnh quanh cặp `B--D`, cây khung nhỏ nhất được tô sáng nổi bật trên lớp cạnh, kèm chữ *Xuất phát* căn ngay bên trái đỉnh `A`.

---

## Phần D — Trình chiếu Lũy tiến & Beamer

<a id="graphtikzdrawstep"></a>
### 8. `\GraphTikzDrawStep` — Vẽ Từng bước Thuật toán & Slide Beamer

- **Công dụng:** Đọc nhật ký vết (yêu cầu thuật toán chạy trước có `trace=true`) để vẽ một bước cụ thể (`step=2`), một chuỗi khung (`step=1..3`), hoặc tự động phát chuỗi slide nối tiếp trên Beamer (`step=beamer`) với bounding box cố định không bị giật hình.
- **Loại cú pháp:** Vị trí `{<graph-id>}` (`\GraphTikzDrawStep{<graph-id>}[trace=<res-id>, ...]`).

#### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| **`trace`** | ID kết quả có `trace=true` | *(bắt buộc)* | Nguồn dữ liệu từng bước (`trace_count >= 1`). |
| `step` | `<k>` \| `<a>..<b>` \| `beamer` | `1` | Bước đơn, dải bước hoặc tự động tạo overlay Beamer. |
| `overlay-from` | Số nguyên dương | `1` | Slide bắt đầu bước 1 khi dùng `step=beamer`. |
| `show-labels` | `true` \| `false` | `true` | Hiện nhãn `(d, prev)` trên đầu đỉnh (Dijkstra) hoặc chú thích bước ở đáy hình (MST/BFS/DFS). |
| `theme`, `context`, `width`, `scale`, ... | Như `\GraphTikzDraw` | `context=auto` | Kế thừa cấu hình 3 tầng giống `\GraphTikzDraw`. |

#### Ví dụ Tự chạy (MWE — Hoạt động an toàn cả trên `article` lẫn `beamer`)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphNew{G}[
  vertices = {A/(0,0), B/(2,1.2), C/(2,-1.2), D/(4,0)},
  edges    = {A--B/2, A--C/5, B--C/1, B--D/6, C--D/2}
]
\GraphDijkstra{G}[start=A, end=D, trace=true, into=spG]

% 1. Vẽ riêng bước 2 và bước 3 cạnh nhau
\GraphTikzDrawStep{G}[trace=spG, step=2, width=4.2cm] \quad
% 2. Trên lớp article, step=beamer tự động hạ cấp an toàn về bước cuối!
\GraphTikzDrawStep{G}[trace=spG, step=beamer, width=4.2cm]

\end{document}
```

**Kết quả PDF dự kiến:**
- Hình trái vẽ trạng thái Dijkstra tại bước 2 kèm nhãn `(d, prev)` phía trên từng đỉnh.
- Hình phải chạy `step=beamer` trên `article` không hề báo lỗi, tự động hiển thị trạng thái hoàn chỉnh ở bước cuối cùng (khi chuyển sang `\documentclass{beamer}`, chính dòng này sẽ tự tách thành từng slide `\only`).

---

## Phần E — Ba Lệnh Vẽ Chuyên biệt

<a id="graphtikzdrawtree"></a>
### 9. `\GraphTikzDrawTree` — Vẽ Cây Phân tầng Cân đối

- **Công dụng:** Vẽ cây gọn gàng cân đối theo tầng từ trên xuống (`down`) hoặc từ trái sang phải (`right`) cho **4 nguồn dữ liệu**: đồ thị cây (`graph` / cây Prüfer), cây duyệt BFS/DFS (`traversal`), cây khung (`mst`) và cây phân số Stern–Brocot (`farey`).
- **Loại cú pháp:** Vị trí `{<id>}` (`\GraphTikzDrawTree{<id>}[...]`).

#### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| `root` | Tên đỉnh hoặc số nhãn (vd `2` ứng với `v2`) | *(tự chọn)* | Chọn đỉnh gốc của cây. |
| `orientation` | `down` \| `right` | `down` | Hướng phát triển cây từ trên xuống hay từ trái sang phải. |
| `level-sep` | Độ dài TeX | `1.2cm` | Khoảng cách giữa các tầng. |
| `sibling-sep` | Độ dài TeX | `1.0cm` | Khoảng cách ngang tối thiểu giữa các nhánh con. |
| `theme`, `context`, `vertex-size`, `*-style` | Như `\GraphTikzDraw` | `context=auto` | Cấu hình chủ đề và kiểu vẽ. |

#### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphFromPrufer{T1}[code={1,1,4}]
\GraphFarey{SB2}[stern-brocot-depth=2]

\GraphTikzDrawTree{T1}[root=1, orientation=down] \qquad
\GraphTikzDrawTree{SB2}[orientation=down, level-sep=1.1cm, sibling-sep=0.9cm]

\end{document}
```

**Kết quả PDF dự kiến:**
- Hình trái vẽ cây Prüfer 5 đỉnh với gốc là đỉnh `1`.
- Hình phải vẽ cây phân số Stern–Brocot độ sâu `2` (`1/1` ở gốc, nhánh trái `1/2`, nhánh phải `2/1`, ...).

---

<a id="graphtikzdrawhull"></a>
### 10. `\GraphTikzDrawHull` — Vẽ Bao lồi, Thước kẹp Xoay, Jung, Lune & Reuleaux

- **Công dụng:** Trực quan hóa kết quả của `\GraphConvexHull`: tập điểm, đa giác bao lồi, đoạn đường kính $D$, cặp đường tựa song song (Rotating Calipers), vòng tròn bao nhỏ nhất Jung, miền Lune và tam giác Reuleaux.
- **Loại cú pháp:** Vị trí `{<hull-id>}` (`\GraphTikzDrawHull{<hull-id>}[...]`).

#### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| `show-calipers` | `true` \| `false` | `true` | Vẽ hai đường tựa song song qua cặp đối cực đường kính. |
| `show-diameter` | `true` \| `false` | `true` | Vẽ đoạn nối cặp điểm đạt đường kính cực đại $D$. |
| `show-jung` | `true` \| `false` | `false` | Vẽ vòng tròn Jung (yêu cầu đối tượng gốc bật `jung=true`). |
| `show-lune` | `true` \| `false` | `false` | Vẽ hai cung giao miền Lune (yêu cầu bật `lune=true`). |
| `show-reuleaux` | `true` \| `false` | `false` | Vẽ 3 cung lồi tam giác Reuleaux (khi `hull_count=3` và bật `reuleaux=true`). |
| `theme`, `context`, `width`, `scale`, ... | Như `\GraphTikzDraw` | `context=auto` | Co giãn khung nhìn tự động. |

#### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphConvexHull{CH}[
  points   = {A/(0,0), B/(4,0), C/(2,3.46), D/(2,1)},
  calipers = true,
  jung     = true
]
\begin{center}
  \GraphTikzDrawHull{CH}[
    theme         = modern-color,
    width         = 5.5cm,
    show-calipers = true,
    show-diameter = true,
    show-jung     = true
  ]
\end{center}

\end{document}
```

**Kết quả PDF dự kiến:**
- Hình vẽ tập điểm `A, B, C, D`, đa giác bao lồi tam giác `ABC`, đoạn đường kính, hai đường tựa song song và vòng tròn Jung bao quanh tam giác.

---

<a id="graphtikzdrawgrid"></a>
### 11. `\GraphTikzDrawGrid` — Vẽ Bàn cờ Lát gạch, Lưới Pick & Đường tròn Ford

- **Công dụng:** Trực quan hóa **3 loại đối tượng hình học/số học**:
  1. Bàn cờ khuyết ô (`\GraphGridTile`): tô màu `chessboard`, `diagonal-k`, hoặc `complex-roots` (ghi nhãn $\zeta^r$) và vẽ các thanh gạch đã lát.
  2. Đa giác nguyên (`\GraphLatticePolygon`): vẽ lưới tọa độ nguyên kèm phân biệt điểm biên $B$ và điểm trong $I$.
  3. Dãy Farey (`\GraphFarey`): vẽ dãy phân số và các đường tròn Ford tiếp xúc nhau.
- **Loại cú pháp:** Vị trí `{<id>}` (`\GraphTikzDrawGrid{<id>}[...]`).

#### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| `cell-size` | Độ dài TeX | `7mm` | Kích thước mỗi ô vuông trên bàn cờ. |
| `coloring` | `none` \| `chessboard` \| `diagonal-k` \| `complex-roots` | `none` | Kiểu tô màu ô bàn cờ để minh họa phép chứng minh bất biến. |
| `show-tiling` | `true` \| `false` | `true` | Vẽ các thanh gạch bo tròn nếu bàn cờ lát được. |
| `show-pick-points` | `true` \| `false` | `true` | Đánh dấu phân biệt điểm biên $B$ và điểm trong $I$ trên đa giác Pick. |
| `theme`, `context`, `canvas-style` | Như `\GraphTikzDraw` | `context=auto` | Cấu hình ngữ cảnh và chủ đề. |

#### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphGridTile{B4}[rows=4, cols=4, holes={(1,1),(4,4)}, tile=1x2]
\GraphLatticePolygon{Poly}[vertices={(0,0),(4,0),(4,3),(0,3)}]
\GraphFarey{F4}[order=4]

\GraphTikzDrawGrid{B4}[coloring=chessboard, cell-size=6mm] \quad
\GraphTikzDrawGrid{Poly}[show-pick-points=true] \quad
\GraphTikzDrawGrid{F4}

\end{document}
```

**Kết quả PDF dự kiến:**
- 3 hình liên tiếp: bàn cờ $4\times 4$ tô Caro khuyết 2 ô góc đen `(1,1)` và `(4,4)`, hình chữ nhật $4\times 3$ trên lưới nguyên đánh dấu rõ điểm biên $B$ và điểm trong $I$, và sơ đồ các đường tròn Ford cho dãy Farey $F_4$.
