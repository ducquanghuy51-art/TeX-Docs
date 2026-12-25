# Kiểm kê `GraphCompute`

Nguồn đầu vào:
- `docs/plans/plan-010/legacy-graph.md` (54 lệnh cũ)
- Mã nguồn gói cũ: `TeX Packages/TeX-Compute Packages/GraphCompute/`
- Lưu ý plan-010 §6.3: Gói cũ có nhiều tệp `fastgraph-*.code.tex`; tách theo họ thuật toán.

---

## Đối tượng

### 1. `Graph`
Nghĩa: Định nghĩa đồ thị (có hướng/vô hướng, trọng số), phân tích bậc, liên thông, biến đổi và duyệt BFS/DFS.
Khóa nhập: `vertices` (list<text>), `edges` (list<text>), `directed` (bool), `op` (choice)
Trường: `num-v` (int), `num-e` (int), `degrees` (list<int>), `components` (int), `is-connected` (bool), `order` (list<text>)
Vẽ: có (`\GraphDraw`, `\GraphDrawVertices`, `\GraphDrawEdges`, `\GraphDrawStep`).
Lệnh cũ gộp vào: `\GraphNew`, `\GraphAnalyze`, `\GraphTransform`, `\GraphTraverse`, `\GraphAlgebra`, `\GraphTournament`, `\GraphExtremal`, `\GraphDraw`, `\GraphDrawVertices`, `\GraphDrawEdges`, `\GraphDrawStep`.

### 2. `Path`
Nghĩa: Đường đi ngắn nhất (Dijkstra, Floyd-Warshall), luồng cực đại (Flow) và cặp ghép (Matching).
Khóa nhập: `graph` (text, bắt buộc), `source` (text), `target` (text), `op` (choice: dijkstra, floyd, flow, matching)
Trường: `distance` (rat), `path` (list<text>), `max-flow` (rat), `matching-size` (int)
Vẽ: có (`\GraphDrawHighlightPath`).
Lệnh cũ gộp vào: `\GraphDijkstra`, `\GraphFloydWarshall`, `\GraphFlow`, `\GraphMatching`, `\GraphDrawHighlightPath`.

### 3. `Tree`
Nghĩa: Cây khung nhỏ nhất (MST), mã Prüfer, chu trình Euler/Hamilton và tô màu đồ thị.
Khóa nhập: `graph` (text), `prufer` (list<int>), `op` (choice: mst, prufer, euler, hamilton, coloring)
Trường: `weight` (rat), `edges` (list<text>), `has-euler` (bool), `has-hamilton` (bool), `cycle` (list<text>), `chromatic` (int), `colors` (list<int>)
Vẽ: có (`\GraphDrawTree`).
Lệnh cũ gộp vào: `\GraphMST`, `\GraphFromPrufer`, `\GraphEuler`, `\GraphHamilton`, `\GraphColoring`, `\GraphDrawTree`.

### 4. `Lattice`
Nghĩa: Đồ thị hình học/lưới: bao lồi, đồ thị từ điểm, đa giác lưới (Pick), dãy Farey, lát gạch lưới.
Khóa nhập: `points` (list<point>), `n` (int), `op` (choice: hull, from-points, polygon, farey, tile)
Trường: `hull` (list<point>), `area` (rat), `interior` (int), `boundary` (int), `count` (int)
Vẽ: có (`\GraphDrawHull`, `\GraphDrawGrid`).
Lệnh cũ gộp vào: `\GraphConvexHull`, `\GraphFromPoints`, `\GraphLatticePolygon`, `\GraphFarey`, `\GraphGridTile`, `\GraphDrawHull`, `\GraphDrawGrid`.

---

## Bảng đối chiếu toàn bộ 54 lệnh cũ

| Lệnh cũ | Kết luận | Ghi chú |
| :--- | :--- | :--- |
| `\GraphAlgebra` | `Graph` (Solve `op`) | Đại số đồ thị |
| `\GraphAnalyze` | `Graph` (Solve) | Bậc, liên thông |
| `\GraphBuildTrueFalse` | bỏ | lời giải, đề thi |
| `\GraphClearWorkspace` | lõi | Lệnh chung `Clear` |
| `\GraphColoring` | `Tree` (Solve `op`) | Tô màu đỉnh |
| `\GraphConvexHull` | `Lattice` (Solve `op`) | Bao lồi |
| `\GraphDefineTheme` | lõi | Theme chung `tccore` |
| `\GraphDijkstra` | `Path` (Solve `op`) | Đường đi ngắn nhất |
| `\GraphDraw` | `Graph` (Draw) | Dùng `tc_draw_*` |
| `\GraphDrawEdges` | `Graph` (Draw) | Dùng `tc_draw_*` |
| `\GraphDrawGrid` | `Lattice` (Draw) | Dùng `tc_draw_*` |
| `\GraphDrawHighlightPath` | `Path` (Draw) | Dùng `tc_draw_*` |
| `\GraphDrawHull` | `Lattice` (Draw) | Dùng `tc_draw_*` |
| `\GraphDrawStep` | `Graph` (Draw) | Dùng `tc_draw_*` |
| `\GraphDrawTree` | `Tree` (Draw) | Dùng `tc_draw_*` |
| `\GraphDrawVertices` | `Graph` (Draw) | Dùng `tc_draw_*` |
| `\GraphEuler` | `Tree` (Solve `op`) | Chu trình/đường đi Euler |
| `\GraphExplainEuler` | bỏ | lời giải, đề thi |
| `\GraphExportCoords` | lõi/export | Hoãn tới R5 nếu cần |
| `\GraphExtremal` | `Graph` (Solve `op`) | Đồ thị cực trị |
| `\GraphFarey` | `Lattice` (Solve `op`) | Dãy Farey |
| `\GraphFlow` | `Path` (Solve `op`) | Luồng cực đại |
| `\GraphFloydWarshall` | `Path` (Solve `op`) | Mọi cặp ngắn nhất |
| `\GraphFormatShortAnswer` | bỏ | lời giải, đề thi |
| `\GraphFromPoints` | `Lattice` (Solve `op`) | Dựng đồ thị từ điểm |
| `\GraphFromPrufer` | `Tree` (Solve `op`) | Dựng cây từ mã Prüfer |
| `\GraphGet` | lõi | Lệnh chung `Val` |
| `\GraphGridTile` | `Lattice` (Solve `op`) | Lát gạch lưới |
| `\GraphHamilton` | `Tree` (Solve `op`) | Chu trình Hamilton |
| `\GraphLatticePolygon` | `Lattice` (Solve `op`) | Đa giác lưới (Pick) |
| `\GraphMST` | `Tree` (Solve `op`) | Cây khung nhỏ nhất |
| `\GraphMatching` | `Path` (Solve `op`) | Cặp ghép cực đại |
| `\GraphNew` | `Graph` (Define) | Tạo đồ thị |
| `\GraphPrint` | lõi | Lệnh chung `Print` |
| `\GraphPrintDegreeTable` | bỏ | bảng trình bày (`Graph.degrees`) |
| `\GraphPrintMatrix` | bỏ | bảng trình bày |
| `\GraphPrintProofBox` | bỏ | lời giải, đề thi |
| `\GraphPrintTraceTable` | bỏ | lời giải, đề thi |
| `\GraphPrintTrueFalseItems` | bỏ | lời giải, đề thi |
| `\GraphRequireVersion` | bỏ | phiên bản do lõi quản lý |
| `\GraphScopeBegin` | lõi | Lệnh chung `Scope` |
| `\GraphScopeEnd` | lõi | Lệnh chung `Scope` |
| `\GraphSetup` | lõi | Lệnh chung `Setup` |
| `\GraphSetupPop` | lõi | Lệnh chung `Scope` |
| `\GraphSetupPush` | lõi | Lệnh chung `Scope` |
| `\GraphTheme` | lõi | Theme chung `tccore` |
| `\GraphThemeStyle` | lõi | Theme chung `tccore` |
| `\GraphTournament` | `Graph` (Solve `op`) | Đồ thị giải đấu |
| `\GraphTransform` | `Graph` (Solve `op`) | Biến đổi đồ thị |
| `\GraphTraverse` | `Graph` (Solve `op`) | Duyệt BFS/DFS |
| `\GraphVal` | lõi | Lệnh chung `Val` |
| `\GraphValStrict` | lõi | Lệnh chung `Val` |
| `\GraphVersion` | bỏ | phiên bản do lõi quản lý |
| `\GraphVersionDate` | bỏ | phiên bản do lõi quản lý |
