# Lệnh của `LinAlgCompute` cũ (38 lệnh)

Sinh bởi `inventory.py`; không sửa tay. Cột *Xử lý*: BỎ, LÕI (lệnh chung),
N5 (Draw), N8 (Export), N2, N3, TRƯỜNG, XÉT (bảng hay phép tính), TÍNH (tách Define/Solve, mục 4.3).

| Lệnh cũ | Tệp | Chữ ký | Xử lý | Lý do |
| :--- | :--- | :--- | :--- | :--- |
| `\LPBalanceChemEq` | `drivers/lpcompute-pedagogy.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LPCasioSystemKeys` | `drivers/lpcompute-pedagogy.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LPClearWorkspace` | `src/lpcompute-store.code.tex` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\LPDefineTheme` | `drivers/lpcompute-tikz.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LPDrawLattice` | `drivers/lpcompute-tikz.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LPDrawObjective` | `drivers/lpcompute-tikz.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LPDrawParamLine` | `drivers/lpcompute-tikz.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LPDrawRegion` | `drivers/lpcompute-tikz.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LPDrawStep` | `drivers/lpcompute-tikz.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LPDrawSystem` | `drivers/lpcompute-tikz.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LPExplainRegionSteps` | `drivers/lpcompute-pedagogy.code.tex` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\LPExportCoords` | `drivers/lpcompute-tikz.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LPGet` | `src/lpcompute-store.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LPIneqSystem` | `src/lpcompute-store.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LPMatrix` | `src/lpcompute-store.code.tex` | `` | XÉT | bảng: bỏ, trừ khi là phép tính (ví dụ ma trận) |
| `\LPObjective` | `src/lpcompute-store.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LPOptimize` | `src/lpcompute-store.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LPPrint` | `src/lpcompute-store.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LPPrintGaussSteps` | `drivers/lpcompute-pedagogy.code.tex` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\LPPrintMatrix` | `drivers/lpcompute-pedagogy.code.tex` | `` | XÉT | bảng: bỏ, trừ khi là phép tính (ví dụ ma trận) |
| `\LPPrintParamDiscussion` | `drivers/lpcompute-pedagogy.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LPPrintVertexList` | `drivers/lpcompute-pedagogy.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LPPrintVertexTable` | `drivers/lpcompute-pedagogy.code.tex` | `` | XÉT | bảng: bỏ, trừ khi là phép tính (ví dụ ma trận) |
| `\LPRequireVersion` | `src/lpcompute-msg.code.tex` | `{ m }` | BỎ | phiên bản do lõi quản lý |
| `\LPScopeBegin` | `src/lpcompute-store.code.tex` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\LPScopeEnd` | `src/lpcompute-store.code.tex` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\LPSetup` | `src/lpcompute-msg.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LPSetupPop` | `src/lpcompute-msg.code.tex` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\LPSetupPush` | `src/lpcompute-msg.code.tex` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\LPSolve` | `src/lpcompute-store.code.tex` | `{m}` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LPSystem` | `src/lpcompute-store.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LPTestPoint` | `drivers/lpcompute-tikz.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LPTheme` | `drivers/lpcompute-tikz.code.tex` | `{ s m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LPThemeStyle` | `drivers/lpcompute-tikz.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LPVal` | `src/lpcompute-store.code.tex` | `{m}` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LPValStrict` | `src/lpcompute-store.code.tex` | `{ m }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\LPVersion` | `src/lpcompute-msg.code.tex` | `{ }` | BỎ | phiên bản do lõi quản lý |
| `\LPVersionDate` | `src/lpcompute-msg.code.tex` | `{ }` | BỎ | phiên bản do lõi quản lý |

Tổng: BỎ 5, LÕI 6, TÍNH 24, XÉT 3
