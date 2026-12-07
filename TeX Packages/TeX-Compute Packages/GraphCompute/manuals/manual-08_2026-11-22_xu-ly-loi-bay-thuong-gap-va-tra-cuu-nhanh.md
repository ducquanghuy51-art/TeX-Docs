# Tập 8 — Xử lý Lỗi, Bẫy Thường gặp & Tra cứu Nhanh

[Quay lại Mục lục](README.md) | [Trước: Tập 7 — Đồ họa TikZ & Beamer](manual-07_2026-11-22_do-hoa-tikz-he-thong-theme-va-trinh-chieu-beamer.md)

Tập tài liệu này là sổ tay giải cứu tức thì khi biên dịch gặp lỗi và bảng tra cứu nhanh cuối cùng cho toàn bộ gói `fastgraph` (`v2.0.0`):
1. **Từ điển 27 Mã lỗi** phân nhóm theo nguyên nhân kèm ví dụ sai/đúng.
2. **Checklist 13 Bẫy Thường gặp & Mẹo Thực hành Tốt**.
3. **Sổ tay Thuộc tính Nhanh cho 20 Loại Đối tượng (`kind`)**.
4. **4 Kịch bản Thực chiến Tổng hợp** sẵn sàng sao chép cho Đề thi THPT 2025+, Slide Beamer, Chuyên đề Olympic và Hình học Lưới.

---

<a id="tu-dien-27-ma-loi"></a>
## 1. Từ điển 27 Mã lỗi Cho Người Dùng

Mỗi thông báo lỗi của `fastgraph` đều hiển thị tên mã lỗi (ví dụ `unknown-key`) kèm dòng mô tả tiếng Anh trong log LaTeX. Dưới đây là toàn bộ **27 mã lỗi** chia thành 5 nhóm để bạn tra cứu và sửa trong vài giây.

### Nhóm A — Định danh (`id`) & Cú pháp Lệnh (5 lỗi)

| # | Mã lỗi & Thông báo bạn thấy | Nguyên nhân phổ biến | Ví dụ Sai $\to$ Sửa Đúng |
| :-: | :--- | :--- | :--- |
| 1 | `conflicting-id`<br>*received both positional ID and key `id=...`* | Truyền đồng thời cả `{id}` lẫn `id=...` trong `[...]`. | Sai: `\GraphNew{G}[id=G, preset=cycle:4]`<br>Đúng: `\GraphNew{G}[preset=cycle:4]` |
| 2 | `missing-id`<br>*requires a target ID* | Bỏ trống tên đối tượng (hoặc `\GraphFormatShortAnswer` thiếu cả `<id>.<prop>` lẫn `value=`). | Sai: `\GraphNew[preset=cycle:4]`<br>Đúng: `\GraphNew{G}[preset=cycle:4]` |
| 3 | `invalid-id`<br>*Identifier is invalid or is a reserved keyword* | Tên ID/đỉnh chứa dấu cách, dấu chấm, tiếng Việt, không bắt đầu bằng chữ cái, trùng 8 từ khóa cấm (`na`, `inf`, `-inf`, `true`, `false`, `auto`, `all`, `none`), hoặc `\GraphTikzDefineStyle` đặt trùng tên 1 trong 5 preset. | Sai: `\GraphNew{true}[preset=path:3]`<br>Đúng: `\GraphNew{G1}[preset=path:3]` |
| 4 | `duplicate-id`<br>*Identifier is already registered* | Tạo mới hoặc lưu `into=` trùng tên `id` đã tồn tại (mọi đối tượng đều bất biến). | Sai: `\GraphNew{G}[...]` gọi 2 lần<br>Đúng: Đổi tên mới `G2` |
| 5 | `unknown-id`<br>*Unknown object ID* | Tham chiếu tên đồ thị, kết quả hoặc tên theme chưa được tạo trước đó. | Sai: Gọi `\GraphPrint{G.edge_count}` trước `\GraphNew{G}`<br>Đúng: Khai báo `\GraphNew{G}` trước |

### Nhóm B — Khóa Tham số, Cấu trúc Đồ thị & Ma trận (9 lỗi)

| # | Mã lỗi & Thông báo bạn thấy | Nguyên nhân phổ biến | Ví dụ Sai $\to$ Sửa Đúng |
| :-: | :--- | :--- | :--- |
| 6 | `wrong-object-kind`<br>*Object has kind ..., but ... is required* | Truyền nhầm loại đối tượng (vd truyền kết quả `mst` vào `\GraphTransform`, hoặc `order` Farey vào `\GraphTikzDrawTree`). | Sai: `\GraphTikzDrawTree{F4}` (với `F4` là `order=4`)<br>Đúng: Dùng `stern-brocot-depth=` |
| 7 | `mismatched-result-graph`<br>*Result does not belong to graph* | Kết quả thuật toán (`highlight=` / `result=`) không khớp với đồ thị đang truyền vào. | Sai: `\GraphTikzDraw{G2}[highlight=spG1]`<br>Đúng: Chạy lại thuật toán trên `G2` |
| 8 | `unknown-key`<br>*Unknown key in module* | Gõ sai chính tả tên khóa hoặc truyền nhầm khóa (vd dùng `source=` cho `\GraphDijkstra`). | Sai: `\GraphDijkstra{G}[source=A, into=sp]`<br>Đúng: `\GraphDijkstra{G}[start=A, into=sp]` |
| 9 | `missing-required-key`<br>*is missing required key* | Thiếu khóa bắt buộc (`into=`, `op=`, `code=`, `start=`, `source=`, `sink=`, `points=`, `vertices=`, `rows=`, `cols=`, `highlight=`, `trace=`). | Sai: `\GraphMST{G}[algorithm=kruskal]`<br>Đúng: `\GraphMST{G}[algorithm=kruskal, into=m1]` |
| 10 | `multiple-graph-sources`<br>*specifies more than one structure source* | `\GraphNew` nhận từ 2 khóa nguồn trở lên trong `{edges, adj-matrix, weight-matrix, preset}`. | Sai: Truyền cả `preset=` và `edges=`<br>Đúng: Chỉ giữ 1 nguồn duy nhất |
| 11 | `invalid-edge-syntax`<br>*Invalid edge specification* | Cú pháp cạnh trong `edges=` hoặc `labels=` bị sai (thiếu đầu nút, sai phân cách trọng số/màu). | Sai: `edges={A-B}`<br>Đúng: `edges={A--B}` hoặc `edges={A->B/2}` |
| 12 | `multigraph-not-enabled`<br>*has loop or parallel edge with `multigraph=false`* | Có khuyên (`A--A`), cạnh song song, hoặc dùng `0` trên đường chéo `weight-matrix` khi `multigraph=false`. | Sai: `weight-matrix={{0,4},{4,0}}`<br>Đúng: `weight-matrix={{inf,4},{4,inf}}` hoặc bật `multigraph=true` |
| 13 | `invalid-matrix-shape`<br>*Invalid or asymmetric matrix* | Ma trận không vuông, lệch số đỉnh, không đối xứng khi `directed=false`, hoặc đa giác `< 3` đỉnh. | Sai: Ma trận vô hướng không đối xứng<br>Đúng: Sửa đối xứng hoặc đặt `directed=true` |
| 14 | `invalid-preset-spec`<br>*Invalid preset specification* | Sai tên preset, sai miền tham số (`cycle:2`, `{regular:5,3}`), hoặc quên bọc `{...}` quanh dấu phẩy. | Sai: `preset=bipartite:2,3`<br>Đúng: `preset={bipartite:2,3}` |

### Nhóm C — Kiểu số & Điều kiện Thuật toán (8 lỗi)

| # | Mã lỗi & Thông báo bạn thấy | Nguyên nhân phổ biến | Ví dụ Sai $\to$ Sửa Đúng |
| :-: | :--- | :--- | :--- |
| 15 | `invalid-number-format`<br>*Invalid rational or number format* | Chuỗi số không hợp lệ (vd mã Prüfer có số ngoài $[1, n]$, thiếu tọa độ trong `\GraphFromPoints`, `tol < 0`). | Sai: `\GraphFromPrufer{T}[code={1,9}]` ($n=4$)<br>Đúng: Các số thuộc $[1, 4]$ |
| 16 | `unknown-vertex`<br>*Vertex does not exist in graph* | `start`, `end`, `source`, `sink`, `left`, `right` chỉ tới đỉnh không có trong đồ thị. | Sai: `\GraphDijkstra{K4}[start=A, into=s]`<br>Đúng: Đỉnh của `complete:4` là `v1..v4` |
| 17 | `negative-weight-dijkstra`<br>*contains negative-weight edge* | `\GraphDijkstra` hoặc `\GraphEuler[chinese-postman=true]` gặp cạnh trọng số âm. | Sai: Chạy Dijkstra trên cạnh trọng số `-2`<br>Đúng: Dùng `\GraphFloydWarshall` |
| 18 | `negative-capacity`<br>*contains negative-capacity edge* | `\GraphFlow` gặp cạnh có sức chứa âm. | Sai: Cạnh có dung lượng `-5`<br>Đúng: Mọi dung lượng phải $\ge 0$ |
| 19 | `incompatible-algorithm-option`<br>*Incompatible option* | Tổ hợp khóa mâu thuẫn: dùng `degree-sequence`/`score-sequence` kèm ID đồ thị; `fleury`/`chinese-postman`/`MST` trên đồ thị có hướng; `source==sink`; `\GraphFarey` chọn $\ne 1$ chế độ; `holes` ngoài bàn cờ. | Sai: `\GraphAnalyze{G}[degree-sequence={2,2,2}, into=h]`<br>Đúng: `\GraphAnalyze[degree-sequence={2,2,2}, into=h]` |
| 20 | `not-bipartite`<br>*Graph is not bipartite* | `\GraphMatching` chạy trên đồ thị có chu trình lẻ hoặc phân hoạch `left`/`right` có cạnh nối cùng phía. | Sai: `\GraphMatching{K3}[into=m]`<br>Đúng: Chỉ dùng trên đồ thị hai phía |
| 21 | `not-tournament`<br>*Graph is not a valid tournament* | `\GraphTournament` nhận đồ thị thiếu hướng hoặc giữa 2 đỉnh có $0$ hay $\ge 2$ cung. | Sai: Chạy trên đồ thị vô hướng<br>Đúng: Dùng `preset=tournament:n` hoặc giải đấu đủ cung |
| 22 | `not-planar-operation`<br>*Graph is not planar* | `\GraphTransform[op=dual]` hoặc `\GraphColoring[mode=planar-5color]` gặp đồ thị không phẳng ($K_5$, Petersen...). | Sai: `\GraphColoring{Pet}[mode=planar-5color, into=c]`<br>Đúng: Dùng `mode=vertex` cho Petersen |

### Nhóm D — Truy xuất Giá trị & Macro (2 lỗi)

| # | Mã lỗi & Thông báo bạn thấy | Nguyên nhân phổ biến | Ví dụ Sai $\to$ Sửa Đúng |
| :-: | :--- | :--- | :--- |
| 23 | `invalid-property-path`<br>*Invalid dot-notation property path* | Đường dẫn ở `\GraphPrint`, `\GraphGet`, `\GraphFormatShortAnswer` thiếu dấu `.` hoặc sai tên trường. | Sai: `\GraphPrint{G_edge_count}`<br>Đúng: `\GraphPrint{G.edge_count}` |
| 24 | `protected-macro-target`<br>*Cannot overwrite protected control sequence* | `into=\macro` ở `\GraphGet` / `\GraphFormatShortAnswer` không phải 1 macro đơn hoặc trùng 15 tên hệ thống bị cấm. | Sai: `\GraphGet{G.edge_count}[into=\section]`<br>Đúng: `into=\soCanh` |

### Nhóm E — Bảng vết, Đề thi THPT & Đồ họa (3 lỗi)

| # | Mã lỗi & Thông báo bạn thấy | Nguyên nhân phổ biến | Ví dụ Sai $\to$ Sửa Đúng |
| :-: | :--- | :--- | :--- |
| 25 | `trace-not-enabled`<br>*Trace was not recorded for result* | Truyền kết quả không bật `trace=true` vào `\GraphPrintTraceTable` hoặc `\GraphTikzDrawStep`. | Sai: `\GraphDijkstra{G}[start=A, into=sp]` rồi in vết<br>Đúng: Thêm `trace=true` khi chạy solver |
| 26 | `insufficient-tf-candidates`<br>*Insufficient verified True/False candidates* | Không đủ 4 mức ứng viên Đúng/Sai hoặc gắn `result=` có trạng thái `limit-exceeded` / `heuristic-failed`. | Sai: Gắn `result=` bị quá giới hạn tìm kiếm<br>Đúng: Dùng đồ thị/kết quả đã giải trọn vẹn |
| 27 | `short-answer-overflow`<br>*cannot fit in the 4-cell short-answer box* | Kết quả dài $> 4$ ký tự, là `inf`/`-inf`/`na`, hoặc phân số tuần hoàn `1/3` khi `decimals=auto`. | Sai: `\GraphFormatShortAnswer[value=1/3]`<br>Đúng: `\GraphFormatShortAnswer[value=1/3, decimals=2]` |

---

<a id="checklist-13-bay"></a>
## 2. Checklist 13 Bẫy Thường gặp & Mẹo Thực hành Tốt

1. **Bọc `{...}` quanh giá trị chứa dấu phẩy:** Luôn viết `preset={bipartite:2,3}`, `preset={turan:7,3}`, `preset={regular:6,3}`, `holes={(1,1),(4,4)}`, `frobenius={6,11}`, `edge-style={draw=red, dashed}`.
2. **Phân biệt `\GraphVal` và `\GraphPrint`/`\GraphGet` về Lazy Cache:** `\GraphVal` đọc thô cực nhanh nhưng **không** tự tính nhóm Lazy Cache (sẽ trả về `na` nếu chưa tính). Hãy gọi `\GraphAnalyze{G}` trước hoặc dùng `\GraphPrint`/`\GraphGet`.
3. **Bật `trace=true` trước khi dùng bảng vết / trình chiếu:** Mọi thuật toán mặc định đặt `trace=false`. Luôn thêm `trace=true` nếu sau đó gọi `\GraphPrintTraceTable` hoặc `\GraphTikzDrawStep`.
4. **Cờ trong `\GraphAlgebra`:** Ngoài `spectrum` (mặc định `false` để điều khiển phép xoay Jacobi), các trường `power_matrix`, `laplacian_matrix`, `triangles`, `is_friendship` luôn được tính sẵn mỗi lần chạy.
5. **Phân số tuần hoàn trong `\GraphFormatShortAnswer`:** Chế độ `decimals=auto` chỉ xuất thập phân chính xác cho mẫu số dạng $2^a 5^b$. Với `1/3` hoặc `10/3`, hãy ghi rõ `decimals=2` (hoặc `1`, `0`).
6. **Không ghi đè ID và 15 macro hệ thống:** Mọi đối tượng đều bất biến; `into=\...` ở `\GraphGet`/`\GraphFormatShortAnswer` luôn gán cục bộ và cấm 15 tên hệ thống (`\def`, `\edef`, `\gdef`, `\xdef`, `\let`, `\box`, `\begin`, `\end`, `\document`, `\section`, `\GraphVal`, `\GraphNew`, `\GraphPrint`, `\GraphGet`, `\GraphFormatShortAnswer`).
7. **Đặt 4 lệnh ghép lớp TikZ bên trong `tikzpicture`:** `\GraphTikzEdges`, `\GraphTikzHighlightPath`, `\GraphTikzVertices`, `\GraphTikzExportCoords` phải nằm trong `\begin{tikzpicture}...\end{tikzpicture}` với **cùng `width` và `scale`**.
8. **Chạy `step=beamer` trên `article`:** Hoàn toàn an toàn — `\GraphTikzDrawStep[..., step=beamer]` tự hạ cấp mượt mà về vẽ khung cuối cùng khi biên dịch bằng lớp `article`.
9. **Nạp `amsmath` và không bọc `\[...\]` quanh `\GraphPrintMatrix`:** Luôn thêm `\usepackage{amsmath}` khi in ma trận (`\GraphPrintMatrix` hoặc `\GraphPrint{G.adj_matrix}`), và **không** đặt `\GraphPrintMatrix` bên trong `\[...\]` hay `$...$`.
10. **Ngưỡng tìm kiếm ở bài toán NP-khó & lưới nguyên:** `\GraphHamilton` giới hạn mặc định `vertex-limit=12`, `search-limit=200000`; `\GraphExtremal` dùng nhánh cận Max-Cut tới $n \le 16$; `\GraphLatticePolygon` liệt kê điểm khi biên $\le 2000$ và trong $\le 4000$. Luôn kiểm tra `<id>.status` trước khi đưa vào `\GraphBuildTrueFalse`.
11. **Tọa độ hình học lớn ($> 50$) khi vẽ TikZ:** Tọa độ có trị tuyệt đối $> 50$ sẽ được tự động tịnh tiến tâm và thu gọn khung nhìn. Nếu cần vẽ thêm nét TikZ thuần khớp với hình, hãy dùng `\GraphTikzExportCoords` thay vì tọa độ gốc.
12. **Tiếng Việt trên `pdflatex` vs `xelatex`/`lualatex`:** Toàn bộ nhân toán học chạy giống nhau 100% trên 3 engine, nhưng với `pdflatex` cần nạp `\usepackage[T5]{fontenc}` (hoặc mẫu `iftex` ở Tập 1) để hiển thị tiếng Việt có dấu từ `\GraphExplainEuler`, `\GraphPrintTraceTable`, `\GraphPrintProofBox` và `\GraphPrintTrueFalseItems`.
13. **Hạn chế của `\GraphConvexHull[calipers=true]` trong `v2.0.0`:** Nếu tập điểm có bao lồi chứa cặp cạnh đối song song (như hình chữ nhật) và có điểm nội địa đứng trước đỉnh bao lồi cuối, hãy xếp các đỉnh bao lồi lên đầu danh sách `points` hoặc đặt `calipers=false`.

---

<a id="so-tay-20-payload"></a>
## 3. Sổ tay Thuộc tính Nhanh Cho 20 Loại Đối tượng (`kind`)

Bảng dưới đây tổng hợp các thuộc tính `<id>.<prop>` người dùng hay đọc nhất qua `\GraphVal`, `\GraphPrint`, hoặc `\GraphGet`:

| STT | Loại đối tượng (`kind`) | Lệnh tạo | Thuộc tính hay dùng nhất (`<id>.<prop>`) |
| :-: | :--- | :--- | :--- |
| 1 | `graph` | `\GraphNew`, `\GraphTransform`, `\GraphFromPrufer`, `\GraphFromPoints` | `vertex_count`, `edge_count`, `vertices`, `odd_vertices`, `deg.<v>`, `min_deg`, `max_deg`, `avg_deg`, `degree_sum`, `handshake_ok`, `is_connected`, `component_count`, `adj_matrix`, `weight_matrix`, `is_bipartite`, `is_tree`, `bridges`, `articulation_points`, `is_planar`, `faces_count`, `spanning_trees`, `prufer_code` |
| 2 | `degree-sequence` | `\GraphAnalyze[degree-sequence=...]` | `is_graphical`, `status`, `reduction_count`, `reduction.<i>` |
| 3 | `algebra` | `\GraphAlgebra` | `power_matrix`, `power_entry.<u>.<v>`, `laplacian_matrix`, `triangles`, `trace_A2`, `trace_A3`, `corners_k12`, `is_friendship`, `lambda_max`, `lambda_min`, `spectrum` |
| 4 | `traversal` | `\GraphTraverse` | `status`, `method`, `order`, `tree_edges`, `has_cycle`, `depth.<v>`, `parent.<v>` |
| 5 | `dijkstra` | `\GraphDijkstra` | `status`, `distance`, `reachable`, `path`, `dist.<v>`, `path_to.<v>`, `prev.<v>` |
| 6 | `floyd-warshall` | `\GraphFloydWarshall` | `status`, `distance_matrix`, `has_negative_cycle`, `dist.<u>.<v>`, `path.<u>.<v>`, `diameter`, `radius`, `centers` |
| 7 | `euler` | `\GraphEuler` | `status`, `reason`, `odd_count`, `odd_vertices`, `path`, `edge_ids`, `postman_status`, `base_weight`, `extra_weight`, `weight`, `duplicate_edges` |
| 8 | `hamilton` | `\GraphHamilton` | `status`, `satisfies_dirac`, `satisfies_ore`, `path`, `weight`, `optimal`, `longest_length` |
| 9 | `mst` | `\GraphMST` | `status`, `weight`, `edge_ids`, `component_count` |
| 10 | `matching` | `\GraphMatching` | `size`, `matching_edges`, `vertex_cover`, `hall_satisfied`, `hall_witness`, `hall_neighbors`, `hall_defect` |
| 11 | `flow` | `\GraphFlow` | `max_flow`, `min_cut`, `path_count`, `disjoint_paths` |
| 12 | `coloring` | `\GraphColoring` | `status`, `optimal`, `color_count`, `color.<v>`, `has_monochromatic`, `mono_clique` |
| 13 | `extremal` | `\GraphExtremal` | `status`, `omega`, `max_clique`, `alpha`, `max_independent`, `is_forbidden_free`, `mantel_bound`, `turan_bound`, `max_cut_value` |
| 14 | `tournament` | `\GraphTournament` | `status`, `is_landau_valid`, `scores`, `redei_path`, `camion_circuit`, `kings`, `cyclic_triples`, `max_cyclic_triples` |
| 15 | `convex-hull` | `\GraphConvexHull` | `hull_vertices`, `hull_count`, `area`, `perimeter`, `diameter`, `diameter_sq`, `jung_center`, `jung_radius`, `reuleaux_area` |
| 16 | `lattice-polygon` | `\GraphLatticePolygon` | `area`, `boundary`, `interior`, `ehrhart`, `ehrhart_interior`, `minkowski_holds`, `minkowski_point` |
| 17 | `farey` | `\GraphFarey` | `mode`, `count`, `sequence`, `frobenius_number`, `missing_count`, `vertex_count` |
| 18 | `grid-tile` | `\GraphGridTile` | `cell_count`, `tileable`, `reason`, `black_count`, `white_count`, `tiling_edges`, `hall_witness` |
| 19 | `prufer` | `\GraphFromPrufer[trace-into=...]` | `trace_enabled`, `trace_count`, `trace.<i>.leaf`, `trace.<i>.neighbor` |
| 20 | `true-false` | `\GraphBuildTrueFalse` | `item_count`, `item.<k>.level`, `item.<k>.statement`, `item.<k>.answer`, `item.<k>.explanation` |

---

<a id="kich-ban-thuc-chien"></a>
## 4. Bốn Kịch bản Thực chiến Tổng hợp (End-to-End Recipes)

### Kịch bản A — Đề thi THPT 2025+ (Đồ thị + Dijkstra + Đúng/Sai 4 ý + Trả lời ngắn 4 ô)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphNew{Net}[
  vertices = {A/(0,0), B/(2,1.5), C/(2,-1.5), D/(4.5,0)},
  edges    = {A--B/3, A--C/6, B--C/2, B--D/5, C--D/1}
]
\GraphDijkstra{Net}[start=A, end=D, trace=true, into=spNet]
\GraphBuildTrueFalse{Net}[result=spNet, seed=2025, into=tfNet]

\textbf{Câu 1 (Đúng/Sai):} Cho đồ thị có trọng số như hình bên dưới.
\begin{center}
  \GraphTikzDraw{Net}[theme=exam-bw, width=5.5cm, show-weights=true]
\end{center}
\GraphPrintTrueFalseItems{tfNet}[mode=student, layout=1col]

\medskip
\textbf{Câu 2 (Trả lời ngắn):} Độ dài đường đi ngắn nhất từ $A$ đến $D$ là:
\fbox{\GraphFormatShortAnswer{spNet.distance}}

\medskip
\textbf{Hướng dẫn chấm (Giáo viên):}
\GraphPrintTrueFalseItems{tfNet}[mode=solution, layout=2col, show-levels=true]
\begin{center}
  \GraphPrintTraceTable{spNet}[detail=compact]
\end{center}

\end{document}
```

### Kịch bản B — Bài giảng Trình chiếu (`Beamer` / Hạ cấp `article`)

```latex
\documentclass{article} % Đổi thành beamer khi trình chiếu slide
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphNew{K4}[
  vertices = {A/(0,0), B/(3,0), C/(3,2.5), D/(0,2.5)},
  edges    = {A--B/2, B--C/4, C--D/1, D--A/3, A--C/5, B--D/2}
]
\GraphMST{K4}[algorithm=kruskal, trace=true, into=mstK4]

\begin{center}
  \GraphTikzDrawStep{K4}[
    theme        = beamer-slide,
    trace        = mstK4,
    step         = beamer,
    show-weights = true,
    width        = 6cm
  ]
\end{center}

\end{document}
```

### Kịch bản C — Chuyên đề Olympic (Cặp ghép Hai phía Vi phạm Hall + Hộp Chứng minh)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphNew{B}[
  layout   = bipartite,
  vertices = {u1/(0,2), u2/(0,1), u3/(0,0), v1/(3,2), v2/(3,1), v3/(3,0)},
  edges    = {u1--v1, u1--v2, u2--v1, u2--v2, u3--v1, u3--v2}
]
\GraphMatching{B}[left={u1,u2,u3}, right={v1,v2,v3}, verify-hall=true, into=matB]

\begin{center}
  \GraphTikzDraw{B}[theme=modern-color, highlight=matB, width=5.5cm]
\end{center}

\GraphPrintProofBox{matB}[style=olympiad, show-formula=true, lang=vi]

\end{document}
```

### Kịch bản D — Hình học Lưới Nguyên, Bàn cờ Khuyết ô & Cây Stern–Brocot

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphLatticePolygon{Pick}[vertices={(0,0),(4,0),(4,3),(0,3)}]
\GraphGridTile{B8}[rows=8, cols=8, holes={(1,1),(8,8)}, tile=1x2]
\GraphFarey{SB2}[stern-brocot-depth=2]

Diện tích Pick: $S = \GraphVal{Pick.area}$.
Bàn cờ $8\times 8$ khuyết 2 góc chéo lát được không? \GraphPrint{B8.tileable}.

\begin{center}
  \GraphTikzDrawGrid{Pick}[show-pick-points=true] \quad
  \GraphTikzDrawGrid{B8}[coloring=chessboard, cell-size=3.5mm] \quad
  \GraphTikzDrawTree{SB2}[orientation=down, level-sep=0.9cm, sibling-sep=0.8cm]
\end{center}

\end{document}
```
