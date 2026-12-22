# Lệnh của `GraphCompute` cũ (54 lệnh)

Sinh bởi `inventory.py`; không sửa tay. Cột *Xử lý*: BỎ, LÕI (lệnh chung),
N5 (Draw), N8 (Export), N2, N3, TRƯỜNG, XÉT (bảng hay phép tính), TÍNH (tách Define/Solve, mục 4.3).

| Lệnh cũ | Tệp | Chữ ký | Xử lý | Lý do |
| :--- | :--- | :--- | :--- | :--- |
| `\GraphAlgebra` | `src/fastgraph-algebra.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\GraphAnalyze` | `src/fastgraph-analyze.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\GraphBuildTrueFalse` | `drivers/fastgraph-exam.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\GraphClearWorkspace` | `src/fastgraph-store.code.tex` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\GraphColoring` | `src/fastgraph-algo-coloring.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\GraphConvexHull` | `src/fastgraph-geo.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\GraphDefineTheme` | `drivers/fastgraph-tikz-themes.code.tex` | `` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\GraphDijkstra` | `src/fastgraph-algo-path.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\GraphDraw` | `drivers/fastgraph-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\GraphDrawEdges` | `drivers/fastgraph-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\GraphDrawGrid` | `drivers/fastgraph-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\GraphDrawHighlightPath` | `drivers/fastgraph-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\GraphDrawHull` | `drivers/fastgraph-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\GraphDrawStep` | `drivers/fastgraph-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\GraphDrawTree` | `drivers/fastgraph-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\GraphDrawVertices` | `drivers/fastgraph-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\GraphEuler` | `src/fastgraph-algo-euler.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\GraphExplainEuler` | `drivers/fastgraph-table-driver.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\GraphExportCoords` | `drivers/fastgraph-tikz-driver.sty` | `` | N8 | giữ: Export<Đối tượng> |
| `\GraphExtremal` | `src/fastgraph-algo-extremal.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\GraphFarey` | `src/fastgraph-lattice.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\GraphFlow` | `src/fastgraph-algo-flow.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\GraphFloydWarshall` | `src/fastgraph-algo-path.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\GraphFormatShortAnswer` | `drivers/fastgraph-exam.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\GraphFromPoints` | `src/fastgraph-geo.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\GraphFromPrufer` | `src/fastgraph-tree.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\GraphGet` | `src/fastgraph-access.code.tex` | `` | LÕI | lệnh chung do lõi sinh |
| `\GraphGridTile` | `src/fastgraph-grid.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\GraphHamilton` | `src/fastgraph-algo-hamilton.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\GraphLatticePolygon` | `src/fastgraph-lattice.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\GraphMST` | `src/fastgraph-algo-mst.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\GraphMatching` | `src/fastgraph-algo-matching.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\GraphNew` | `src/fastgraph-core.code.tex` | `` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\GraphPrint` | `src/fastgraph-access.code.tex` | `` | LÕI | lệnh chung do lõi sinh |
| `\GraphPrintDegreeTable` | `drivers/fastgraph-table-driver.sty` | `` | XÉT | bảng: bỏ, trừ khi là phép tính (ví dụ ma trận) |
| `\GraphPrintMatrix` | `drivers/fastgraph-table-driver.sty` | `` | XÉT | bảng: bỏ, trừ khi là phép tính (ví dụ ma trận) |
| `\GraphPrintProofBox` | `drivers/fastgraph-table-driver.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\GraphPrintTraceTable` | `drivers/fastgraph-table-driver.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\GraphPrintTrueFalseItems` | `drivers/fastgraph-exam.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\GraphRequireVersion` | `src/fastgraph-kernel.code.tex` | `{ m }` | BỎ | phiên bản do lõi quản lý |
| `\GraphScopeBegin` | `src/fastgraph-store.code.tex` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\GraphScopeEnd` | `src/fastgraph-store.code.tex` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\GraphSetup` | `src/fastgraph-kernel.code.tex` | `{ m }` | LÕI | lệnh chung do lõi sinh |
| `\GraphSetupPop` | `src/fastgraph-kernel.code.tex` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\GraphSetupPush` | `src/fastgraph-kernel.code.tex` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\GraphTheme` | `drivers/fastgraph-tikz-themes.code.tex` | `{ s m }` | LÕI | theme chung của lõi |
| `\GraphThemeStyle` | `drivers/fastgraph-tikz-themes.code.tex` | `{ m }` | LÕI | theme chung của lõi |
| `\GraphTournament` | `src/fastgraph-algo-tournament.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\GraphTransform` | `src/fastgraph-core.code.tex` | `` | N3 | Solve<Đối tượng>; các biến thể thành khóa `method` hoặc `op` |
| `\GraphTraverse` | `src/fastgraph-algo-basic.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\GraphVal` | `src/fastgraph-access.code.tex` | `{ m }` | LÕI | lệnh chung do lõi sinh |
| `\GraphValStrict` | `src/fastgraph-access.code.tex` | `{ m }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\GraphVersion` | `src/fastgraph-kernel.code.tex` | `{ }` | BỎ | phiên bản do lõi quản lý |
| `\GraphVersionDate` | `src/fastgraph-kernel.code.tex` | `{ }` | BỎ | phiên bản do lõi quản lý |

Tổng: BỎ 9, LÕI 12, N2 2, N3 1, N5 8, N8 1, TÍNH 19, XÉT 2
