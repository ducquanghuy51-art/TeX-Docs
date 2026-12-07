# Tập 2 — Khởi tạo, Biến đổi, Phân tích & Truy xuất Đồ thị

[Quay lại Mục lục](README.md) | [Trước: Tập 1 — Khởi động Nhanh](manual-01_2026-11-22_khoi-dong-nhanh-va-quy-tac-su-dung.md)

Tập tài liệu này hướng dẫn chi tiết **8 lệnh nền tảng** của `fastgraph`: từ tạo đồ thị mới, biến đổi cấu trúc, giải mã cây Prüfer, phân tích tính chất & đại số ma trận cho đến 3 cách đọc và in kết quả ra tài liệu LaTeX.

---

## Phần A — Khởi tạo Đồ thị

<a id="graphnew"></a>
### 1. `\GraphNew` — Khởi tạo Đối tượng Đồ thị

- **Công dụng:** Tạo một đối tượng đồ thị mới từ tập đỉnh/cạnh, ma trận kề, ma trận trọng số hoặc 11 họ đồ thị chuẩn có sẵn, đồng thời tự động tính bậc đỉnh và sắp xếp tọa độ vẽ.
- **Loại cú pháp:** *Dual-Entry* (`\GraphNew{<id>}[...]` hoặc `\GraphNew[id=<id>, ...]`).

#### Cú pháp chuẩn

```latex
% Cách 1: Gọn nhanh
\GraphNew{G1}[preset=cycle:5]

% Cách 2: Đầy đủ với tọa độ, trọng số và nhãn LaTeX
\GraphNew[
  id       = G2,
  directed = true,
  vertices = {A/(0,0), B/(2,1.5), C/(4,0)},
  edges    = {A->B/3/2, B->C/5, A->C/7/4:red},
  labels   = {A=$s$, B=$v$, C=$t$}
]
```

#### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| `id` | Tên định danh hợp lệ | *(bắt buộc nếu không đặt trong `{...}`)* | Tên dùng để gọi lại đồ thị về sau. |
| `vertices` | `{v1, v2/(x,y), ...}` | *(tự suy ra)* | Khai báo tập đỉnh; gắn `/(x,y)` để ghim cố định tọa độ đỉnh khi vẽ. |
| `edges` | `{u--v, u--v/w, u->v/w:color, ...}` | *(rỗng)* | Danh sách cạnh vô hướng (`--`) hoặc có hướng (`->`), kèm trọng số `w` (số nguyên, phân số `p/q`, thập phân) và màu tùy chọn sau `:`. |
| `adj-matrix` | `{{r11,r12,...},{r21,...}}` | *(rỗng)* | Tạo đồ thị từ ma trận kề (`0`/`1`, hoặc bội cạnh khi `multigraph=true`). |
| `weight-matrix` | `{{w11,w12,...},{w21,...}}` | *(rỗng)* | Tạo đồ thị từ ma trận trọng số (`inf` nghĩa là không có cạnh; số `0` tạo cạnh trọng số `0`). |
| `preset` | Tên mẫu chuẩn (xem bảng 11 mẫu bên dưới) | *(rỗng)* | Tạo nhanh 11 họ đồ thị kinh điển. |
| `labels` | `{v1=$...$, v2=$...$}` | *(dùng chính tên đỉnh)* | Nhãn hiển thị toán học/tiếng Việt khi in hoặc vẽ hình. |
| `directed` | `true` \| `false` | `false` | Chọn đồ thị có hướng (`true`) hay vô hướng (`false`). |
| `multigraph` | `true` \| `false` | `false` | Cho phép (`true`) hoặc cấm (`false`) khuyên tại đỉnh và cạnh song song. |
| `layout` | `auto` \| `custom` \| `circle` \| `polygon` \| `line` \| `grid` \| `bipartite` \| `tree` \| `planar` \| `spring` | `auto` | Thuật toán tự sắp xếp tọa độ cho các đỉnh chưa ghim `/(x,y)`. |
| `radius` | Số thực | `2.5` | Bán kính vòng tròn cho các bố cục tròn (`circle`, `polygon`, `wheel`, `petersen`, `planar`, `windmill`). |
| `spacing` | Số thực | `1.5` | Khoảng cách giữa các đỉnh/hàng/tầng cho `grid`, `bipartite`, `tree`, `line`. |
| `seed` | Số nguyên | `2026` | Hạt giống cố định cho bố cục lực `spring` (giúp hình không bị nhảy mỗi lần biên dịch). |

#### Bảng 11 Mẫu Đồ thị Chuẩn (`preset`)

| Mẫu `preset` | Ý nghĩa toán học | Đỉnh sinh tự động & Ghi chú |
| :--- | :--- | :--- |
| `complete:n` | Đồ thị đầy đủ $K_n$ ($n \ge 1$) | `v1..vn` |
| `cycle:n` | Chu trình $C_n$ ($n \ge 3$) | `v1..vn` |
| `path:n` | Đường đi $P_n$ ($n \ge 1$) | `v1..vn` |
| `wheel:n` | Đồ thị bánh xe $W_n$ ($n \ge 4$) | Vành `v1..v(n-1)`, tâm `vn` |
| `{bipartite:m,n}` | Đồ thị hai phía đầy đủ $K_{m,n}$ ($m,n \ge 1$) | Hai phía `u1..um` và `v1..vn` *(nhớ bọc `{...}`)* |
| `{turan:n,r}` | Đồ thị Turán $T(n,r)$ ($n \ge r \ge 2$) | `v1..vn` chia thành $r$ lớp *(nhớ bọc `{...}`)* |
| `{regular:n,k}` | Đồ thị chính quy bậc $k$ ($0 \le k < n$, $nk$ chẵn) | `v1..vn` *(nhớ bọc `{...}`)* |
| `grid:<r>x<c>` | Lưới ô vuông $r \times c$ ($r,c \ge 1$) | `r1c1..r<r>c<c>` |
| `petersen` | Đồ thị Petersen (10 đỉnh, 15 cạnh) | Vòng ngoài `v1..v5`, sao trong `u1..u5` |
| `windmill:k` | Đồ thị cối xay gió $Wd(3,k)$ ($k \ge 1$) | Tâm `c` và $k$ tam giác `c--ui--vi--c` |
| `tournament:n` | Giải đấu có hướng $n$ đỉnh ($n \ge 3$) | `v1..vn`, tự động bật `directed=true` |

#### Quy tắc Bố cục (`layout`)

- `auto` *(mặc định)*: Tự chọn theo cấu trúc — nếu mọi đỉnh đều đã ghim `/(x,y)` $\to$ `custom`; nếu là `grid`/`bipartite`/`path` $\to$ bố cục tương ứng; nếu là cây vô hướng ($n > 2$) $\to$ `tree`; nếu là đồ thị hai phía $\to$ `bipartite`; nếu $n > 10$ $\to$ `spring`; các trường hợp còn lại $\to$ `circle`.
- Các chế độ tường minh: `custom` (giữ nguyên tọa độ ghim), `circle`, `polygon`, `line`, `grid`, `bipartite`, `tree`, `planar`, `spring`.

#### Thuộc tính hay dùng sau khi chạy

- `<id>.vertex_count`, `<id>.edge_count`: Số đỉnh $n$ và số cạnh $m$.
- `<id>.vertices`, `<id>.odd_vertices`: Danh sách tất cả đỉnh và danh sách đỉnh bậc lẻ.
- `<id>.deg.<v>`, `<id>.in_deg.<v>`, `<id>.out_deg.<v>`: Bậc của đỉnh `<v>`.
- `<id>.min_deg`, `<id>.max_deg`, `<id>.avg_deg`, `<id>.degree_sum`: Bậc nhỏ nhất, lớn nhất, trung bình và tổng bậc.
- `<id>.handshake_ok`: Kiểm tra Định lý Bắt tay (`true`).

#### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

% Tạo nhanh 3 đồ thị mẫu bằng preset và ma trận trọng số
\GraphNew{K23}[preset={bipartite:2,3}]
\GraphNew{Pet}[preset=petersen]
\GraphNew{M}[
  directed = false,
  vertices = {A, B, C},
  weight-matrix = {{inf, 4, inf}, {4, inf, 5/2}, {inf, 5/2, inf}}
]

$K_{2,3}$ có \GraphVal{K23.vertex_count} đỉnh và \GraphVal{K23.edge_count} cạnh.

Petersen có bậc lớn nhất $\Delta = \GraphVal{Pet.max_deg}$, tổng bậc $= \GraphVal{Pet.degree_sum}$.

Đồ thị $M$ có bậc trung bình $\bar{d} = \GraphPrint{M.avg_deg}$ (làm tròn: \GraphPrint{M.avg_deg}[fmt=dec]).

\end{document}
```

**Kết quả PDF dự kiến:**
- $K_{2,3}$ có 5 đỉnh và 6 cạnh.
- Petersen có bậc lớn nhất $\Delta = 3$, tổng bậc $= 30$.
- Đồ thị $M$ có bậc trung bình $\bar{d} = \frac{4}{3}$ (làm tròn: $1.3333$).

> [!WARNING]
> **Không trộn lẫn nguồn cấu trúc:** Mỗi lệnh `\GraphNew` chỉ nhận **tối đa 1 nguồn** trong 4 khóa `edges`, `adj-matrix`, `weight-matrix`, `preset`. Nếu khai báo từ 2 nguồn trở lên, gói sẽ báo lỗi ngay lập tức. Với ma trận vô hướng (`directed=false`), ma trận bắt buộc phải đối xứng qua đường chéo chính.

---

## Phần B — Biến đổi Đồ thị & Giải mã Cây Prüfer

<a id="graphtransform"></a>
### 2. `\GraphTransform` — Biến đổi Cấu trúc Đồ thị

- **Công dụng:** Tạo một **đồ thị mới** từ đồ thị có sẵn bằng 8 phép toán cấu trúc (phần bù, đồ thị con cảm sinh, xóa đỉnh/cạnh, chia đôi cạnh, co cạnh, bao đóng Bondy–Chvátal, đồ thị đối ngẫu phẳng). Đồ thị gốc luôn được giữ nguyên vẹn.
- **Loại cú pháp:** *Dual-Entry* (`\GraphTransform{<id-gốc>}[...]` hoặc `\GraphTransform[id=<id-gốc>, ...]`).

#### Cú pháp chuẩn

```latex
\GraphTransform{G1}[op=complement, into=G1bar]
\GraphTransform{G1}[op=induced, vertices={v1,v2,v3}, into=G1sub]
```

#### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| **`op`** | `complement` \| `induced` \| `remove-vertices` \| `remove-edges` \| `subdivide` \| `contract` \| `closure` \| `dual` | *(bắt buộc)* | Phép biến đổi cần thực hiện. |
| **`into`** | Tên định danh mới | *(bắt buộc)* | Tên đồ thị kết quả sẽ được tạo ra. |
| `vertices` | `{v1, v2, ...}` | *(rỗng)* | Tập đỉnh giữ lại (`induced`) hoặc bị xóa (`remove-vertices`). |
| `edges` | `{e1, e2, ...}` | *(rỗng)* | Danh sách ID cạnh nội bộ (`e1`, `e2`, ...) cho `remove-edges`, `subdivide` (nếu bỏ trống sẽ chia đôi **mọi** cạnh), hoặc `contract`. |

#### Ý nghĩa 8 phép biến đổi (`op`)

1. `complement`: Phần bù $\bar{G}$ (nối mọi cặp đỉnh chưa có cạnh trong đồ thị đơn vô hướng).
2. `induced`: Đồ thị con cảm sinh $G[S]$ giữ lại các đỉnh trong `vertices` và các cạnh nối giữa chúng.
3. `remove-vertices`: Xóa bỏ các đỉnh trong `vertices` và các cạnh liên thuộc.
4. `remove-edges`: Xóa các cạnh có ID `e1, e2, ...` liệt kê trong `edges`.
5. `subdivide`: Chia đôi từng cạnh `e<k>` (hoặc mọi cạnh nếu `edges` rỗng) bằng cách chèn đỉnh bậc 2 tên `sub_e<k>` ở giữa.
6. `contract`: Co các cạnh trong `edges` bằng cách gộp hai đầu mút thành một đỉnh, bỏ khuyên và gom cạnh song song.
7. `closure`: Bao đóng Bondy–Chvátal (lần lượt thêm cạnh nối cặp đỉnh không kề có $\deg(u)+\deg(v) \ge n$ cho đến khi không thêm được nữa).
8. `dual`: Đồ thị đối ngẫu phẳng (kiểm tra điều kiện Euler sơ bộ $m \le 3n-6$ khi $n \ge 3$, rồi tạo các đỉnh mặt `f1..f<F>`).

#### Thuộc tính hay dùng sau khi chạy

Đồ thị `into` là một đồ thị hoàn chỉnh nên có đầy đủ mọi thuộc tính như `\GraphNew`: `<into>.vertex_count`, `<into>.edge_count`, `<into>.vertices`, `<into>.deg.<v>`, `<into>.degree_sum`.

#### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphNew{C5}[preset=cycle:5]
% 1. Phần bù của C5 có 5 đỉnh và 5 cạnh
\GraphTransform{C5}[op=complement, into=C5bar]
% 2. Xóa đỉnh v1 khỏi C5 -> còn đường đi P4 (4 đỉnh, 3 cạnh)
\GraphTransform{C5}[op=remove-vertices, vertices={v1}, into=P4sub]
% 3. Chia đôi cạnh e1 -> thêm 1 đỉnh sub_e1 và 1 cạnh
\GraphTransform{C5}[op=subdivide, edges={e1}, into=C5div]

$\overline{C_5}$: \GraphVal{C5bar.vertex_count} đỉnh, \GraphVal{C5bar.edge_count} cạnh.

$C_5 \setminus \{v_1\}$: \GraphVal{P4sub.vertex_count} đỉnh, \GraphVal{P4sub.edge_count} cạnh.

Chia đôi $e_1$: \GraphVal{C5div.vertex_count} đỉnh, \GraphVal{C5div.edge_count} cạnh.

\end{document}
```

**Kết quả PDF dự kiến:**
- $\overline{C_5}$: 5 đỉnh, 5 cạnh.
- $C_5 \setminus \{v_1\}$: 4 đỉnh, 3 cạnh.
- Chia đôi $e_1$: 6 đỉnh, 6 cạnh.

> [!TIP]
> Nếu bạn muốn kiểm tra `closure` (bao đóng đồ thị) để xét điều kiện Hamilton, hãy tạo một đồ thị gần đầy đủ rồi dùng `op=closure` — đồ thị kết quả thường trở thành $K_n$ nếu tổng bậc các cặp đỉnh đủ lớn.

---

<a id="graphfromprufer"></a>
### 3. `\GraphFromPrufer` — Giải mã Dãy Prüfer thành Cây

- **Công dụng:** Từ một dãy mã Prüfer độ dài $n-2$, dựng lại cây có nhãn $n$ đỉnh duy nhất tương ứng (kèm tùy chọn ghi lại vết từng bước nối lá để giảng dạy hoặc kiểm tra).
- **Loại cú pháp:** *Dual-Entry* (`\GraphFromPrufer{<tree-id>}[...]` hoặc `\GraphFromPrufer[id=<tree-id>, ...]`).

#### Cú pháp chuẩn

```latex
\GraphFromPrufer{T1}[code={1,1,4}]
\GraphFromPrufer{T2}[code={1,1,4}, label-prefix=u, trace=true, trace-into=T2trace]
```

#### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| **`code`** | `{c1,c2,...}` ($1 \le c_i \le n$) | *(bắt buộc)* | Dãy Prüfer độ dài $k = n-2$. Truyền `code={}` để tạo cây $K_2$ gồm 2 đỉnh. |
| `label-prefix` | Chuỗi tiền tố hợp lệ | `v` | Tiền tố đặt tên đỉnh nội bộ (`v1..vn`; nhãn hiển thị mặc định là `$1$..$n$`). |
| `trace` | `true` \| `false` | `false` | Ghi nhật ký từng bước tìm lá nhỏ nhất và nối cạnh. |
| `trace-into` | Tên định danh mới | `<tree-id>_trace` | Tên đối tượng riêng lưu vết giải mã khi muốn đọc lại các bước. |

#### Thuộc tính hay dùng sau khi chạy

- `<tree-id>.vertex_count`, `<tree-id>.edge_count`, `<tree-id>.prufer_code`: Số đỉnh, số cạnh và mã Prüfer đã lưu.
- `<trace-id>.trace_count`: Tổng số bước giải mã.
- `<trace-id>.trace.<i>.leaf`, `<trace-id>.trace.<i>.neighbor`: Lá được chọn và đỉnh nối ở bước thứ `i`.

#### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphFromPrufer{T1}[code={1,1,4}, trace=true, trace-into=T1trace]

Cây $T_1$ có \GraphVal{T1.vertex_count} đỉnh, \GraphVal{T1.edge_count} cạnh,
mã Prüfer: \GraphVal{T1.prufer_code}.

Bước 1: nối lá \GraphVal{T1trace.trace.1.leaf} với \GraphVal{T1trace.trace.1.neighbor}.

\end{document}
```

**Kết quả PDF dự kiến:**
- Cây $T_1$ có 5 đỉnh, 4 cạnh, mã Prüfer: `1,1,4`.
- Bước 1: nối lá `v2` với `v1`.

> [!WARNING]
> Nếu dãy `code` có độ dài $k$, số đỉnh của cây là $n = k + 2$. Mọi phần tử trong `code` bắt buộc nằm trong đoạn $[1, n]$; nếu vượt quá $n$ hoặc nhỏ hơn $1$, gói sẽ báo lỗi ngay lập tức.

---

## Phần C — Phân tích Cấu trúc & Đại số Đồ thị

<a id="graphanalyze"></a>
### 4. `\GraphAnalyze` — Phân tích Chỉ số Đồ thị & Kiểm tra Dãy bậc Havel–Hakimi

Lệnh `\GraphAnalyze` hoạt động theo **2 chế độ riêng biệt**:
- **Chế độ 1:** Tính toán trước các nhóm chỉ số nâng cao cho một đồ thị đã tạo (giúp `\GraphVal` đọc được ngay mà không trả về `na`).
- **Chế độ 2:** Kiểm tra xem một dãy số nguyên bất kỳ có phải là **dãy bậc của một đồ thị đơn** hay không bằng thuật toán **Havel–Hakimi** (không cần tạo đồ thị trước).
- **Loại cú pháp:** *Dual-Entry*.

#### Cú pháp chuẩn

```latex
% Chế độ 1: Phân tích một đồ thị đã có
\GraphAnalyze{G1}
\GraphAnalyze{G1}[fields={connectivity, kirchhoff, planar}]

% Chế độ 2: Kiểm định dãy bậc Havel-Hakimi (không truyền id đồ thị)
\GraphAnalyze[degree-sequence={3,3,2,2,2}, into=hh1]
```

#### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| `fields` | `all` hoặc danh sách từ 9 nhóm bên dưới | `all` | *(Chế độ 1)* Chọn các nhóm chỉ số cần tính và lưu vào bộ nhớ đệm của đồ thị. |
| `degree-sequence` | `{d1,d2,...}` | *(rỗng)* | *(Chế độ 2)* Dãy số nguyên cần kiểm tra tính biểu diễn đồ thị đơn. Không dùng chung với ID đồ thị nguồn. |
| `into` | Tên định danh mới | *(bắt buộc ở Chế độ 2)* | *(Chế độ 2)* Tên đối tượng lưu kết quả kiểm tra và các bước rút gọn Havel–Hakimi. |

#### Bảng 9 Nhóm Chỉ số trong `fields` (Chế độ 1)

| Nhóm | Các chỉ số được tính sẵn sau khi chạy |
| :--- | :--- |
| `degrees` | Bậc đỉnh, bậc vào/ra, $\min/\max/\text{avg}$, `odd_vertices` *(đã tính sẵn khi `\GraphNew`)*. |
| `connectivity` | `is_connected`, `component_count`, `component.<i>`, `is_strongly_connected`, `strong_component_count`. |
| `matrices` | `adj_matrix`, `weight_matrix`, `inc_matrix`, từng ô `adj.<u>.<v>`, `weight.<u>.<v>`. |
| `bipartite` | `is_bipartite`, `bipartition.<v>` (`1` hoặc `2`), `odd_cycle` (nếu không hai phía). |
| `tree` | `is_tree` (`true` nếu liên thông, vô hướng, không đa cạnh và $m = n - 1$). |
| `cuts` | `bridges` (cạnh cầu), `articulation_points` (đỉnh khớp), `kappa`, `lambda`. |
| `planar` | `is_planar`, `faces_count`, `kuratowski_witness` (`K5` hoặc `K3,3` nếu không phẳng). |
| `kirchhoff` | `spanning_trees` — số cây khung chính xác tính bằng Định lý Ma trận–Cây Kirchhoff. |
| `prufer` | `prufer_code` (nếu đồ thị là cây, ngược lại là `na`). |

#### Thuộc tính hay dùng sau khi chạy

- **Chế độ 1:** Đọc trực tiếp trên ID đồ thị gốc, ví dụ `<id>.spanning_trees`, `<id>.is_bipartite`, `<id>.is_planar`, `<id>.bridges`, `<id>.articulation_points`.
- **Chế độ 2:** Đọc trên `<into>`, gồm `<into>.is_graphical`, `<into>.status` (`graphical` hoặc `not-graphical`), `<into>.reduction_count`, `<into>.reduction.1`, `<into>.reduction.2`...

#### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

% Chế độ 1: Tính số cây khung của K4 (theo công thức Cayley: 4^2 = 16) và số mặt phẳng
\GraphNew{K4}[preset=complete:4]
\GraphAnalyze{K4}[fields={kirchhoff, planar}]
Số cây khung của $K_4$: \GraphVal{K4.spanning_trees};
tính phẳng: \GraphPrint{K4.is_planar}; số mặt: \GraphVal{K4.faces_count}.

\medskip
% Chế độ 2: Kiểm tra dãy bậc (3,3,2,2,2) bằng Havel-Hakimi
\GraphAnalyze[degree-sequence={3,3,2,2,2}, into=hh1]
Dãy $(3,3,2,2,2)$ có phải dãy bậc đồ thị đơn không? \GraphPrint{hh1.is_graphical}
(Bước rút gọn 1: \texttt{\GraphVal{hh1.reduction.1}}).

\end{document}
```

**Kết quả PDF dự kiến:**
- Số cây khung của $K_4$: 16; tính phẳng: Yes; số mặt: 4.
- Dãy $(3,3,2,2,2)$ có phải dãy bậc đồ thị đơn không? Yes (Bước rút gọn 1: `2,1,1,2 -> 2,2,1,1`).

> [!WARNING]
> **Hai chế độ không trộn lẫn:** Khi dùng `degree-sequence={...}`, tuyệt đối **không** truyền tên một đồ thị vào đầu lệnh `\GraphAnalyze{G}[degree-sequence=...]`, và bắt buộc phải có `into=<tên-mới>`.

---

<a id="graphalgebra"></a>
### 5. `\GraphAlgebra` — Đại số Ma trận Kề, Tam giác & Phổ Riêng

- **Công dụng:** Tính lũy thừa ma trận kề $A^k$ (dùng số nguyên lớn chính xác), ma trận Laplacian $L = D - A$, đếm số tam giác, kiểm tra Định lý Tình bạn (Friendship Graph) và ước lượng trị riêng lớn nhất/nhỏ nhất ($\lambda_{\max}, \lambda_{\min}$).
- **Loại cú pháp:** *Dual-Entry*.

#### Cú pháp chuẩn

```latex
\GraphAlgebra{G1}[power=3, spectrum=true, into=alg1]
```

#### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| **`into`** | Tên định danh mới | *(bắt buộc)* | Tên đối tượng lưu kết quả đại số. |
| `power` | Số nguyên dương $k \ge 1$ | `2` | Bậc lũy thừa của ma trận kề $A^k$ cần tính. |
| `spectrum` | `true` \| `false` | `false` | Bật `true` để tính phổ trị riêng (`lambda_max`, `lambda_min`, `spectrum`) bằng phép xoay Jacobi. |
| `laplacian` | `true` \| `false` | `true` | Tùy chọn khai báo tính Laplacian (mặc định luôn có trong kết quả). |
| `incidence` | `true` \| `false` | `false` | Đánh dấu thông tin liên thuộc. |
| `count-triangles` | `true` \| `false` | `true` | Tùy chọn khai báo đếm số tam giác (mặc định luôn tính sẵn). |
| `check-friendship` | `true` \| `false` | `false` | Tùy chọn khai báo kiểm tra đồ thị tình bạn (mặc định luôn tính sẵn). |

> [!TIP]
> Trong `v2.0.0`, các chỉ số `power_matrix`, `laplacian_matrix`, `triangles`, `trace_A2`, `trace_A3`, `corners_k12` và `is_friendship` luôn được tính sẵn mỗi lần gọi `\GraphAlgebra`. Chỉ riêng phép tính trị riêng khá nặng nên được điều khiển bởi khóa `spectrum=true`.

#### Thuộc tính hay dùng sau khi chạy

- `<into>.power_matrix`, `<into>.laplacian_matrix`: Ma trận $A^k$ và ma trận Laplacian $L$.
- `<into>.power_entry.<u>.<v>`: Số đường đi độ dài $k$ từ đỉnh `u` đến đỉnh `v` (chính là phần tử hàng `u`, cột `v` của $A^k$).
- `<into>.triangles`, `<into>.trace_A2`, `<into>.trace_A3`, `<into>.corners_k12`: Số tam giác, vết của $A^2, A^3$ và tổng $\sum \binom{\deg(v)}{2}$.
- `<into>.is_friendship`: Kiểm tra đồ thị tình bạn ($n \ge 3$ và mọi cặp đỉnh phân biệt có đúng 1 bạn chung).
- `<into>.lambda_max`, `<into>.lambda_min`, `<into>.spectrum`: Trị riêng lớn nhất, nhỏ nhất và dãy trị riêng (làm tròn 4 chữ số thập phân khi `spectrum=true`, ngược lại là `na`).

#### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{amsmath} % Cần cho hiển thị ma trận pmatrix
\usepackage{fastgraph}

\begin{document}

% Đồ thị cối xay gió 2 cánh (2 tam giác chung tâm c) -> Đồ thị tình bạn F_2
\GraphNew{W2}[preset=windmill:2]
\GraphAlgebra{W2}[power=2, spectrum=true, into=algW2]

Số tam giác: \GraphVal{algW2.triangles};
là đồ thị tình bạn? \GraphPrint{algW2.is_friendship};
$\lambda_{\max} = \GraphVal{algW2.lambda_max}$.

Ma trận Laplacian: \GraphPrint{algW2.laplacian_matrix}.

\end{document}
```

**Kết quả PDF dự kiến:**
- Số tam giác: `2`; là đồ thị tình bạn? `Yes`; $\lambda_{\max} = 2.5616$.
- Ma trận Laplacian: in ma trận $5 \times 5$ dạng `\begin{pmatrix}...\end{pmatrix}` trong ngoặc tròn.

---

## Phần D — Truy xuất & Định dạng Kết quả

<a id="graphval"></a>
### 6. `\GraphVal` — Đọc Nhanh Giá trị Thô (Dùng được trong Phép tính)

- **Công dụng:** Trích xuất tức thời chuỗi giá trị thô của một thuộc tính `<id>.<prop>` để in hoặc đưa thẳng vào các phép tính như `\inteval{...}`, `\fpeval{...}` hay điều kiện `\ifnum`.
- **Loại cú pháp:** Mở rộng trực tiếp (`\GraphVal{<id>.<prop>}` hoặc `\GraphVal[id=<id>.<prop>]`).

#### Cú pháp chuẩn

```latex
\GraphVal{G1.edge_count}
\GraphVal[id=G1.edge_count]
\inteval{\GraphVal{G1.edge_count} * 2}
```

#### Bảng Khóa Tham số

| Khóa / Đối số | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| `<id>.<prop>` *(hoặc `id=...`)* | Đường dẫn thuộc tính có dấu chấm | *(bắt buộc)* | Tên đối tượng và tên thuộc tính cần đọc (ví dụ `G1.deg.v1`, `sp1.dist.D`). |

#### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphNew{C4}[preset=cycle:4]
Số cạnh của $C_4$: \GraphVal{C4.edge_count}.
Nhân đôi bằng \texttt{inteval}: \inteval{\GraphVal[id=C4.edge_count] * 2}.

Trước khi gọi \texttt{\textbackslash GraphAnalyze}: \GraphVal{C4.spanning_trees}.
\GraphAnalyze{C4}[fields=kirchhoff]
Sau khi gọi \texttt{\textbackslash GraphAnalyze}: \GraphVal{C4.spanning_trees}.

\end{document}
```

**Kết quả PDF dự kiến:**
- Số cạnh của $C_4$: `4`. Nhân đôi bằng `inteval`: `8`.
- Trước khi gọi `\GraphAnalyze`: `na`. Sau khi gọi `\GraphAnalyze`: `4`.

> [!WARNING]
> **Không tự động làm ấm Lazy Cache:** `\GraphVal` đọc trực tiếp dữ liệu đang có sẵn trong bộ nhớ mà không tự chạy phân tích thêm. Nếu bạn hỏi một chỉ số Lazy Cache (như `spanning_trees`, `is_bipartite`, `is_planar`) trước khi chạy `\GraphAnalyze`, `\GraphVal` sẽ trả về `na` mà không báo lỗi.

---

<a id="graphprint"></a>
### 7. `\GraphPrint` — Định dạng Đẹp & Tự động Làm ấm Dữ liệu

- **Công dụng:** Đọc thuộc tính `<id>.<prop>`, **tự động tính bổ sung** các nhóm Lazy Cache nếu chưa có, rồi định dạng đẹp mắt (thành phân số $\frac{p}{q}$, đường đi $A \to B \to C$, tập hợp $\{...\}$, ma trận, hay `Yes`/`No`) trước khi in ra tài liệu.
- **Loại cú pháp:** *Dual-Entry* (`\GraphPrint{<id>.<prop>}[...]` hoặc `\GraphPrint[id=<id>.<prop>, ...]`).

#### Cú pháp chuẩn

```latex
\GraphPrint{G1.avg_deg}
\GraphPrint{G1.avg_deg}[fmt=dec]
\GraphPrint[id=G1.adj_matrix, fmt=matrix]
```

#### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| `id` | `<id>.<prop>` | *(bắt buộc nếu không đặt trong `{...}`)* | Đường dẫn thuộc tính cần in. |
| `fmt` | `auto` \| `raw` \| `math` \| `frac` \| `dec` \| `path` \| `list` \| `matrix` \| `bool` | `auto` | Chế độ định dạng đầu ra (9 kiểu). |

#### Bảng 9 Chế độ Định dạng (`fmt`)

| Giá trị `fmt` | Cách hiển thị ra PDF | Ví dụ minh họa |
| :--- | :--- | :--- |
| `auto` | Tự đoán theo loại thuộc tính (Logic $\to$ `bool`, Đường đi $\to$ `path`, Ma trận $\to$ `matrix`, Tập hợp $\to$ `list`, Phân số $\to$ `frac`, còn lại $\to$ `math`) | `true` $\to$ `Yes`; `3/2` $\to \frac{3}{2}$ |
| `raw` | Giữ nguyên chuỗi thô không bọc công thức toán | `3/2`, `v1,v2,v3` |
| `math` | Bọc trong chế độ toán (`inf` $\to \infty$, `-inf` $\to -\infty$, `na` $\to$ `---`) | $\infty$, $5$ |
| `frac` | Đổi `p/q` và `-p/q` thành phân số LaTeX `\frac{p}{q}` / `-\frac{p}{q}` | `-5/2` $\to -\frac{5}{2}$ |
| `dec` | Đổi phân số/số thực sang thập phân làm tròn 4 chữ số | `4/3` $\to 1.3333$ |
| `path` | Nối các đỉnh bằng mũi tên `\to`, tự động thay bằng `label.<v>` nếu có | $A \to B \to C$ |
| `list` | Bọc danh sách thành tập hợp `\{...\}` (rỗng hoặc `na` $\to \varnothing$) | $\{v_1, v_2, v_3\}$ |
| `matrix` | Định dạng ma trận dạng `\begin{pmatrix}...\end{pmatrix}` (`inf` $\to \infty$) | $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ |
| `bool` | Đổi `true`/`false` thành `Yes`/`No` | `true` $\to$ `Yes` |

#### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{amsmath} % Bắt buộc khi dùng fmt=matrix hoặc in ma trận
\usepackage{fastgraph}

\begin{document}

\GraphNew{P3}[
  vertices = {A, B, C},
  edges    = {A--B, B--C},
  labels   = {A=x_1, B=x_2, C=x_3}
]
\GraphDijkstra{P3}[start=A, end=C, into=spP3]

1. Ma trận kề (\texttt{auto} $\to$ \texttt{matrix}): \GraphPrint{P3.adj_matrix}

2. Đường đi (\texttt{path}): $\GraphPrint{spP3.path_to.C}[fmt=path]$

3. Bậc trung bình (\texttt{frac} vs \texttt{dec} vs \texttt{raw}):
\GraphPrint{P3.avg_deg}[fmt=frac],
\GraphPrint{P3.avg_deg}[fmt=dec],
\texttt{\GraphPrint{P3.avg_deg}[fmt=raw]}

4. Liên thông (\texttt{bool}): \GraphPrint{P3.is_connected}[fmt=bool]

5. Danh sách đỉnh (\texttt{list}): \GraphPrint{P3.vertices}[fmt=list]

6. Giá trị toán (\texttt{math}): \GraphPrint{P3.edge_count}[fmt=math]

\end{document}
```

**Kết quả PDF dự kiến:**
- Mục 1 tự động kích hoạt tính ma trận và in ra $\begin{pmatrix}0&1&0\\1&0&1\\0&1&0\end{pmatrix}$.
- Mục 2 thay nhãn LaTeX và in $x_1 \to x_2 \to x_3$.
- Mục 3 in $\frac{4}{3}$, $1.3333$, `4/3`.
- Mục 4 in `Yes`; mục 5 in $\{A, B, C\}$; mục 6 in $2$.

> [!WARNING]
> Khi in ma trận bằng `\GraphPrint` (chế độ `fmt=matrix` hoặc `fmt=auto` với các trường `*_matrix`), nhớ nạp `\usepackage{amsmath}` trong phần Preamble để môi trường `pmatrix` hoạt động bình thường.

---

<a id="graphget"></a>
### 8. `\GraphGet` — Lưu Thuộc tính vào Macro Riêng

- **Công dụng:** Sao chép giá trị thô của `<id>.<prop>` (có tự động làm ấm Lazy Cache giống `\GraphPrint`) vào một macro do bạn tự đặt qua `into=\tenbien`, giúp tái sử dụng nhiều lần hoặc kiểm tra điều kiện trong tài liệu.
- **Loại cú pháp:** *Dual-Entry* (`\GraphGet{<id>.<prop>}[into=\...]` hoặc `\GraphGet[id=<id>.<prop>, into=\...]`).

#### Cú pháp chuẩn

```latex
\GraphGet{K3.spanning_trees}[into=\tauKthree]
\GraphGet[id=K3.vertices, into=\myVerts]
```

#### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| `id` | `<id>.<prop>` | *(bắt buộc nếu không đặt trong `{...}`)* | Đường dẫn thuộc tính cần lấy giá trị. |
| **`into`** | Tên macro bắt đầu bằng `\` (ví dụ `\ans`) | *(bắt buộc)* | Macro đích nhận giá trị (phạm vi nhóm TeX hiện tại). |

#### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphNew{K3}[preset=complete:3]
% Tự động tính Kirchhoff rồi lưu số cây khung (= 3) vào \tauKthree
\GraphGet{K3.spanning_trees}[into=\tauKthree]
\GraphGet[id=K3.vertices, into=\dsDinh]

Số cây khung của $K_3$ là \tauKthree. Tập đỉnh thô: \texttt{\dsDinh}.

\end{document}
```

**Kết quả PDF dự kiến:**
- Số cây khung của $K_3$ là 3. Tập đỉnh thô: `v1,v2,v3`.

> [!WARNING]
> **Danh sách 14 tên macro được bảo vệ:** Để tránh làm hỏng nhân LaTeX hoặc chính gói `fastgraph`, `into=` tuyệt đối **không** được đặt trùng 14 tên sau:
> `\def`, `\edef`, `\gdef`, `\xdef`, `\let`, `\box`, `\begin`, `\end`, `\document`, `\section`, `\GraphVal`, `\GraphNew`, `\GraphPrint`, `\GraphGet`.
> Hãy luôn dùng tên mang ngữ nghĩa riêng như `\tauKthree`, `\kqDuongDi`, `\tapDinh`...

---

## Tổng kết & Bước tiếp theo

Bạn đã nắm trọn bộ **8 lệnh nền tảng** của `fastgraph`: tạo đồ thị (`\GraphNew`), biến đổi (`\GraphTransform`), giải mã cây (`\GraphFromPrufer`), phân tích & kiểm định dãy bậc (`\GraphAnalyze`), tính đại số (`\GraphAlgebra`), và 3 lệnh trích xuất (`\GraphVal`, `\GraphPrint`, `\GraphGet`).

- Quay lại [Mục lục Bộ Tài liệu](README.md) để chọn chuyên đề thuật toán hoặc trình bày tiếp theo.
