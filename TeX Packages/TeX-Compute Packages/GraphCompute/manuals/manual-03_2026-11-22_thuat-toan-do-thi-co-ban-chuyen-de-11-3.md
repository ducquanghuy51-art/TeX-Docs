# Tập 3 — Thuật toán Đồ thị Cơ bản (Chuyên đề 11.3)

[Quay lại Mục lục](README.md) | [Trước: Tập 2 — Khởi tạo & Truy xuất](manual-02_2026-11-22_khoi-tao-bien-doi-phan-tich-va-truy-xuat-do-thi.md)

Tập tài liệu này hướng dẫn trọn bộ **6 lệnh thuật toán đồ thị cơ bản** bám sát Chuyên đề 11.3 GDPT 2018: duyệt BFS/DFS, đường đi ngắn nhất (Dijkstra & Floyd–Warshall), chu trình/đường đi Euler & Người đưa thư Trung Hoa, chu trình/đường đi Hamilton & TSP, và cây khung cực tiểu/cực đại (Kruskal & Prim).

---

<a id="graphtraverse"></a>
## 1. `\GraphTraverse` — Duyệt Đồ thị Theo Chiều rộng (BFS) & Chiều sâu (DFS)

- **Công dụng:** Duyệt đồ thị từ một đỉnh xuất phát theo chiều rộng (`bfs`) hoặc chiều sâu (`dfs`), xuất thứ tự thăm, cây duyệt, độ sâu từng đỉnh và phát hiện chu trình.
- **Loại cú pháp:** *Dual-Entry* (`\GraphTraverse{<graph-id>}[...]` hoặc `\GraphTraverse[id=<graph-id>, ...]`).

### Cú pháp chuẩn

```latex
\GraphTraverse{G}[method=bfs, start=A, into=tr1]
\GraphTraverse{G}[method=dfs, start=A, scope=all, trace=true, into=tr2]
```

### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| **`into`** | Tên định danh mới | *(bắt buộc)* | Tên đối tượng lưu kết quả duyệt. |
| `method` | `bfs` \| `dfs` | `bfs` | Thuật toán duyệt theo chiều rộng (`bfs`) hoặc chiều sâu (`dfs`). |
| `start` | Tên đỉnh trong đồ thị | *(đỉnh đầu tiên)* | Đỉnh xuất phát quá trình duyệt. |
| `scope` | `component` \| `all` | `component` | Chỉ duyệt thành phần liên thông chứa `start` (`component`) hoặc duyệt toàn bộ mọi đỉnh (`all`). |
| `trace` | `true` \| `false` | `false` | Bật `true` để ghi nhật ký từng bước cho bảng vết hoặc trình chiếu. |

### Thuộc tính hay dùng sau khi chạy

- `<into>.order`: Thứ tự các đỉnh được thăm.
- `<into>.tree_edges`: Danh sách cạnh thuộc cây duyệt (hoặc rừng duyệt khi `scope=all`).
- `<into>.depth.<v>`: Độ sâu của đỉnh `<v>` trong cây duyệt (`inf` nếu không tới được).
- `<into>.parent.<v>`: Đỉnh cha của `<v>` trong cây duyệt (`na` nếu là gốc).
- `<into>.has_cycle`: Đồ thị có chứa chu trình hay không (`true` / `false`).

### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphNew{G}[
  vertices = {A, B, C, D, E},
  edges    = {A--B, A--C, B--D, C--D, D--E}
]
\GraphTraverse{G}[method=bfs, start=A, into=bfsG]
\GraphTraverse{G}[method=dfs, start=A, into=dfsG]

Thứ tự BFS từ $A$: \GraphPrint{bfsG.order}[fmt=path].

Thứ tự DFS từ $A$: \GraphPrint{dfsG.order}[fmt=path].

Độ sâu đỉnh $E$ theo BFS: \GraphVal{bfsG.depth.E}; có chu trình? \GraphPrint{bfsG.has_cycle}.

\end{document}
```

**Kết quả PDF dự kiến:**
- Thứ tự BFS từ $A$: $A \to B \to C \to D \to E$.
- Thứ tự DFS từ $A$: $A \to B \to D \to C \to E$.
- Độ sâu đỉnh $E$ theo BFS: `3`; có chu trình? `Yes`.

---

<a id="graphdijkstra"></a>
## 2. `\GraphDijkstra` — Đường đi Ngắn nhất Từ Một Nguồn

- **Công dụng:** Tìm đường đi ngắn nhất từ đỉnh xuất phát `start` đến một đỉnh `end` cụ thể (hoặc tới mọi đỉnh trong đồ thị) bằng thuật toán Dijkstra.
- **Loại cú pháp:** *Dual-Entry*.

### Cú pháp chuẩn

```latex
\GraphDijkstra{G}[start=A, into=spAll]
\GraphDijkstra{G}[start=A, end=E, trace=true, into=spAE]
```

### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| **`start`** | Tên đỉnh trong đồ thị | *(bắt buộc)* | Đỉnh xuất phát. |
| **`into`** | Tên định danh mới | *(bắt buộc)* | Tên đối tượng lưu kết quả Dijkstra. |
| `end` | Tên đỉnh đích | *(bỏ trống — tính tới mọi đỉnh)* | Đỉnh đích riêng cho thuộc tính `distance`, `path`, `reachable`. |
| `trace` | `true` \| `false` | `false` | Ghi bảng khoảng cách qua từng bước cố định đỉnh (cần nếu xuất `\GraphPrintTraceTable`). |

### Thuộc tính hay dùng sau khi chạy

- `<into>.distance`, `<into>.path`, `<into>.reachable`: Khoảng cách, lộ trình và khả năng đi tới `end` (khi có `end=`).
- `<into>.dist.<v>`, `<into>.path_to.<v>`, `<into>.prev.<v>`: Khoảng cách, đường đi và đỉnh trước của mọi đỉnh `<v>` bất kỳ.
- `<into>.status`: Trạng thái (`ok` hoặc `unreachable`).

### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphNew{W}[
  vertices = {A, B, C, D, E},
  edges    = {A--B/4, A--C/2, B--C/1, B--D/5, C--D/8, C--E/10, D--E/2}
]
\GraphDijkstra{W}[start=A, end=E, into=spW]

Độ dài ngắn nhất từ $A$ đến $E$: \GraphPrint{spW.distance},
theo đường đi: $\GraphPrint{spW.path}[fmt=path]$.

Khoảng cách từ $A$ tới $D$: \GraphVal{spW.dist.D}
(lộ trình: $\GraphPrint{spW.path_to.D}[fmt=path]$).

\end{document}
```

**Kết quả PDF dự kiến:**
- Độ dài ngắn nhất từ $A$ đến $E$: $10$, theo đường đi: $A \to C \to B \to D \to E$.
- Khoảng cách từ $A$ tới $D$: `8` (lộ trình: $A \to C \to B \to D$).

> [!WARNING]
> **Không dùng trọng số âm với Dijkstra:** Nếu đồ thị có cạnh trọng số âm, `\GraphDijkstra` sẽ báo lỗi ngay. Trong trường hợp có trọng số âm, hãy chuyển sang dùng `\GraphFloydWarshall`.

---

<a id="graphfloydwarshall"></a>
## 3. `\GraphFloydWarshall` — Đường đi Ngắn nhất Mọi Cặp Đỉnh

- **Công dụng:** Tính ma trận khoảng cách ngắn nhất giữa mọi cặp đỉnh (hỗ trợ cả trọng số âm), phát hiện chu trình âm, đồng thời tìm đường kính, bán kính và các đỉnh tâm của đồ thị.
- **Loại cú pháp:** *Dual-Entry*.

### Cú pháp chuẩn

```latex
\GraphFloydWarshall{G}[into=fw1]
\GraphFloydWarshall{G}[trace=true, into=fw2]
```

### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| **`into`** | Tên định danh mới | *(bắt buộc)* | Tên đối tượng lưu kết quả Floyd–Warshall. |
| `trace` | `true` \| `false` | `false` | Lưu lại ma trận khoảng cách tại từng bước đỉnh trung gian $k$. |

### Thuộc tính hay dùng sau khi chạy

- `<into>.distance_matrix`: Ma trận khoảng cách mọi cặp đỉnh (`\GraphPrint{fw1.distance_matrix}`).
- `<into>.dist.<u>.<v>`, `<into>.path.<u>.<v>`: Khoảng cách và đường đi ngắn nhất từ `u` đến `v`.
- `<into>.has_negative_cycle`: Có tồn tại chu trình tổng trọng số âm không (`true` / `false`).
- `<into>.diameter`, `<into>.radius`, `<into>.centers`: Đường kính, bán kính và tập đỉnh tâm đồ thị.

### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{amsmath} % Cần cho hiển thị ma trận
\usepackage{fastgraph}

\begin{document}

\GraphNew{N}[
  directed = true,
  vertices = {A, B, C, D},
  edges    = {A->B/3, A->C/8, B->C/-2, C->D/4, D->A/2}
]
\GraphFloydWarshall{N}[into=fwN]

Có chu trình âm? \GraphPrint{fwN.has_negative_cycle}.
Khoảng cách ngắn nhất $A \to D$: \GraphVal{fwN.dist.A.D}
(đường đi: $\GraphPrint{fwN.path.A.D}[fmt=path]$).

Đường kính: \GraphVal{fwN.diameter}; tâm đồ thị: \GraphPrint{fwN.centers}[fmt=list].

Ma trận khoảng cách: \GraphPrint{fwN.distance_matrix}.

\end{document}
```

**Kết quả PDF dự kiến:**
- Có chu trình âm? `No`. Khoảng cách ngắn nhất $A \to D$: `5` (đường đi: $A \to B \to C \to D$).
- Đường kính: `7`; tâm đồ thị: $\{C, D\}$ (hoặc tập đỉnh tâm tương ứng).

---

<a id="grapheuler"></a>
## 4. `\GraphEuler` — Chu trình / Đường đi Euler & Người Đưa thư Trung Hoa

- **Công dụng:** Kiểm tra và tìm chu trình Euler hoặc đường đi Euler (theo Hierholzer hoặc Fleury), đồng thời giải bài toán **Người đưa thư Trung Hoa (Chinese Postman)** bằng cách ghép cặp các đỉnh bậc lẻ để lặp cạnh tối ưu khi đồ thị chưa Euler.
- **Loại cú pháp:** *Dual-Entry*.

### Cú pháp chuẩn

```latex
\GraphEuler{G}[into=eu1]
\GraphEuler{K4}[chinese-postman=true, trace=true, into=cppK4]
```

### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| **`into`** | Tên định danh mới | *(bắt buộc)* | Tên đối tượng lưu kết quả Euler / Người đưa thư. |
| `start` | Tên đỉnh | *(đỉnh bậc lẻ đầu hoặc đỉnh 1)* | Đỉnh bắt đầu hành trình. |
| `algorithm` | `hierholzer` \| `fleury` | `hierholzer` | Thuật toán dựng hành trình (`fleury` chỉ áp dụng cho đồ thị vô hướng). |
| `chinese-postman` | `true` \| `false` | `false` | Bật `true` để tự động ghép cặp đỉnh bậc lẻ và tìm hành trình khép kín ngắn nhất qua mọi cạnh (đồ thị vô hướng trọng số không âm). |
| `odd-limit` | Số nguyên dương | `16` | Số đỉnh bậc lẻ tối đa cho bộ ghép cặp Người đưa thư Trung Hoa. |
| `trace` | `true` \| `false` | `false` | Ghi vết thực thi thuật toán. |

### Thuộc tính hay dùng sau khi chạy

- `<into>.status`: `euler-circuit`, `euler-path`, hoặc `non-eulerian`.
- `<into>.odd_count`, `<into>.odd_vertices`: Số đỉnh bậc lẻ và danh sách các đỉnh bậc lẻ.
- `<into>.path`, `<into>.edge_ids`: Dãy đỉnh và dãy cạnh của hành trình tìm được.
- `<into>.base_weight`, `<into>.extra_weight`, `<into>.weight`: Tổng trọng số gốc, tổng trọng số cạnh phải đi lặp lại và tổng độ dài hành trình Người đưa thư.
- `<into>.duplicate_edges`: Danh sách các cạnh phải đi qua 2 lần (`chinese-postman=true`).

### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

% K4 có 4 đỉnh bậc 3 -> không có chu trình Euler, giải Người đưa thư Trung Hoa
\GraphNew{K4}[preset=complete:4]
\GraphEuler{K4}[chinese-postman=true, into=cppK4]

Trạng thái gốc: \texttt{\GraphVal{cppK4.status}} (số đỉnh bậc lẻ: \GraphVal{cppK4.odd_count}).

Trạng thái Người đưa thư: \texttt{\GraphVal{cppK4.postman_status}}.

Tổng trọng số gốc: \GraphVal{cppK4.base_weight};
trọng số cộng thêm: \GraphVal{cppK4.extra_weight};
tổng độ dài hành trình: \GraphVal{cppK4.weight}.

Cạnh đi lặp: \GraphPrint{cppK4.duplicate_edges}[fmt=list].

\end{document}
```

**Kết quả PDF dự kiến:**
- Trạng thái gốc: `non-eulerian` (số đỉnh bậc lẻ: `4`).
- Trạng thái Người đưa thư: `optimal`.
- Tổng trọng số gốc: `6`; trọng số cộng thêm: `2`; tổng độ dài hành trình: `8`.
- Cạnh đi lặp: tập gồm 2 cạnh rời nhau (ví dụ $\{e_1, e_6\}$).

---

<a id="graphhamilton"></a>
## 5. `\GraphHamilton` — Chu trình / Đường đi Hamilton & Bài toán Người Du lịch (TSP)

- **Công dụng:** Kiểm tra hai điều kiện đủ kinh điển (Định lý **Dirac** và **Ore**), tìm chu trình Hamilton, đường đi Hamilton, đường đi sơ cấp dài nhất hoặc hành trình TSP tổng trọng số nhỏ nhất / lớn nhất.
- **Loại cú pháp:** *Dual-Entry*.

### Cú pháp chuẩn

```latex
\GraphHamilton{G}[type=circuit, into=ham1]
\GraphHamilton{G}[type=circuit, optimize=min-weight, trace=true, into=tsp1]
```

### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| **`into`** | Tên định danh mới | *(bắt buộc)* | Tên đối tượng lưu kết quả Hamilton / TSP. |
| `type` | `circuit` \| `path` \| `longest-path` | `circuit` | Tìm chu trình Hamilton, đường đi Hamilton hoặc đường đi sơ cấp dài nhất. |
| `start` | Tên đỉnh | *(tùy chọn)* | Cố định đỉnh xuất phát nếu cần. |
| `optimize` | `none` \| `min-weight` \| `max-weight` | `none` | Dừng ở nghiệm đầu (`none`), hoặc tối ưu trọng số nhỏ nhất/lớn nhất (TSP). |
| `check-criteria` | `true` \| `false` | `true` | Kiểm tra điều kiện đủ Dirac ($\delta \ge n/2$) và Ore ($\deg(u)+\deg(v) \ge n$). |
| `vertex-limit` | Số nguyên dương | `12` | Số đỉnh tối đa cho thuật toán quay lui chính xác. |
| `search-limit` | Số nguyên dương | `200000` | Giới hạn số trạng thái tìm kiếm tối đa trước khi dừng (`limit-exceeded`). |
| `trace` | `true` \| `false` | `false` | Ghi vết thử và quay lui. |

### Thuộc tính hay dùng sau khi chạy

- `<into>.status`: `found`, `not-found`, hoặc `limit-exceeded`.
- `<into>.satisfies_dirac`, `<into>.satisfies_ore`: Kết quả kiểm tra điều kiện Dirac và Ore (`true` / `false`).
- `<into>.path`, `<into>.weight`, `<into>.optimal`: Đường đi/chu trình tìm được, tổng trọng số và cờ đã tối ưu toàn cục hay chưa.
- `<into>.longest_length`: Độ dài đường đi dài nhất (khi `type=longest-path`).

### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphNew{City}[
  vertices = {A, B, C, D},
  edges    = {A--B/10, A--C/15, A--D/20, B--C/35, B--D/25, C--D/30}
]
\GraphHamilton{City}[type=circuit, optimize=min-weight, into=tspCity]

Thỏa Dirac? \GraphPrint{tspCity.satisfies_dirac};
thỏa Ore? \GraphPrint{tspCity.satisfies_ore}.

Hành trình TSP tối ưu: $\GraphPrint{tspCity.path}[fmt=path]$
với tổng chi phí \GraphVal{tspCity.weight}.

\end{document}
```

**Kết quả PDF dự kiến:**
- Thỏa Dirac? `Yes`; thỏa Ore? `Yes`.
- Hành trình TSP tối ưu: $A \to B \to D \to C \to A$ (hoặc chiều ngược lại) với tổng chi phí `80`.

> [!TIP]
> Với đồ thị $n > 12$ đỉnh, bạn nhớ tăng `vertex-limit` nếu thực sự cần giải chính xác, và luôn kiểm tra `<into>.status` xem có bị chạm ngưỡng `limit-exceeded` hay không.

---

<a id="graphmst"></a>
## 6. `\GraphMST` — Cây khung & Rừng khung Nhỏ nhất / Lớn nhất

- **Công dụng:** Tìm cây khung (hoặc rừng khung nếu đồ thị không liên thông) có tổng trọng số cực tiểu (`min`) hoặc cực đại (`max`) bằng thuật toán **Kruskal** hoặc **Prim**.
- **Loại cú pháp:** *Dual-Entry*.

### Cú pháp chuẩn

```latex
\GraphMST{G}[algorithm=kruskal, into=mst1]
\GraphMST{G}[algorithm=prim, start=A, mode=max, trace=true, into=mst2]
```

### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| **`into`** | Tên định danh mới | *(bắt buộc)* | Tên đối tượng lưu kết quả cây khung. |
| `algorithm` | `kruskal` \| `prim` | `kruskal` | Chọn thuật toán `kruskal` hoặc `prim`. |
| `start` | Tên đỉnh | *(đỉnh đầu tiên)* | Đỉnh gốc khởi đầu cho thuật toán Prim. |
| `mode` | `min` \| `max` | `min` | Tìm cây khung nhỏ nhất (`min`) hoặc lớn nhất (`max`). |
| `forest` | `true` \| `false` | `false` | Bật `true` để cho phép tìm rừng khung khi đồ thị không liên thông. |
| `trace` | `true` \| `false` | `false` | Ghi vết chọn/loại từng cạnh cho bảng vết hoặc trình chiếu. |

### Thuộc tính hay dùng sau khi chạy

- `<into>.status`: `tree` (liên thông, đủ cây khung), `forest` (rừng khung), `disconnected` (không liên thông khi `forest=false`), hoặc `empty`.
- `<into>.weight`: Tổng trọng số của cây/rừng khung tìm được.
- `<into>.edge_ids`: Danh sách các cạnh được chọn vào cây khung.
- `<into>.component_count`: Số thành phần liên thông.

### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphNew{Net}[
  vertices = {A, B, C, D, E},
  edges    = {A--B/2, A--C/3, B--C/1, B--D/4, C--D/5, C--E/6, D--E/2}
]
\GraphMST{Net}[algorithm=kruskal, mode=min, into=mstMin]
\GraphMST{Net}[algorithm=prim, start=A, mode=max, into=mstMax]

Trạng thái: \texttt{\GraphVal{mstMin.status}}.
Tổng trọng số cây khung nhỏ nhất (Kruskal): \GraphVal{mstMin.weight},
các cạnh chọn: \GraphPrint{mstMin.edge_ids}[fmt=list].

Tổng trọng số cây khung lớn nhất (Prim): \GraphVal{mstMax.weight}.

\end{document}
```

**Kết quả PDF dự kiến:**
- Trạng thái: `tree`. Tổng trọng số cây khung nhỏ nhất (Kruskal): `9`, các cạnh chọn: $\{e_3, e_1, e_7, e_4\}$.
- Tổng trọng số cây khung lớn nhất (Prim): `17`.
