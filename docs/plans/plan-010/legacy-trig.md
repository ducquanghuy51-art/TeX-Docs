# Lệnh của `TrigCompute` cũ (53 lệnh)

Sinh bởi `inventory.py`; không sửa tay. Cột *Xử lý*: BỎ, LÕI (lệnh chung),
N5 (Draw), N8 (Export), N2, N3, TRƯỜNG, XÉT (bảng hay phép tính), TÍNH (tách Define/Solve, mục 4.3).

| Lệnh cũ | Tệp | Chữ ký | Xử lý | Lý do |
| :--- | :--- | :--- | :--- | :--- |
| `\TrigAngle` | `src/fasttrig-angle.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\TrigBuildTrueFalse` | `drivers/fasttrig-exam.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\TrigClearWorkspace` | `src/fasttrig-store.sty` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\TrigCombineRoots` | `src/fasttrig-roots.sty` | `` | N3 | Solve<Đối tượng>; các biến thể thành khóa `method` hoặc `op` |
| `\TrigConvert` | `src/fasttrig-angle.sty` | `` | N3 | Solve<Đối tượng>; các biến thể thành khóa `method` hoặc `op` |
| `\TrigDefineTheme` | `drivers/fasttrig-tikz-themes.code.tex` | `` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\TrigDrawAxisLine` | `drivers/fasttrig-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\TrigDrawBaseCircle` | `drivers/fasttrig-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\TrigDrawDirectedArc` | `drivers/fasttrig-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\TrigDrawModel` | `drivers/fasttrig-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\TrigDrawPoints` | `drivers/fasttrig-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\TrigDrawTriangle` | `drivers/fasttrig-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\TrigDrawUnitCircle` | `drivers/fasttrig-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\TrigDrawWave` | `drivers/fasttrig-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\TrigExcludeRoots` | `src/fasttrig-roots.sty` | `` | N3 | Solve<Đối tượng>; các biến thể thành khóa `method` hoặc `op` |
| `\TrigExplainAngle` | `drivers/fasttrig-table-driver.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\TrigExplainEq` | `drivers/fasttrig-table-driver.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\TrigExplainExtrema` | `drivers/fasttrig-table-driver.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\TrigExportCoords` | `drivers/fasttrig-tikz-driver.sty` | `` | N8 | giữ: Export<Đối tượng> |
| `\TrigExtrema` | `src/fasttrig-extrema.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\TrigFilterDomain` | `src/fasttrig-roots.sty` | `` | N3 | Solve<Đối tượng>; các biến thể thành khóa `method` hoặc `op` |
| `\TrigFormatShortAnswer` | `drivers/fasttrig-exam.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\TrigFromValue` | `src/fasttrig-angle.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\TrigGet` | `src/fasttrig-access.sty` | `` | LÕI | lệnh chung do lõi sinh |
| `\TrigIdentity` | `src/fasttrig-transform.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\TrigModel` | `src/fasttrig-model.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\TrigParamEq` | `src/fasttrig-param.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\TrigPrint` | `src/fasttrig-access.sty` | `` | LÕI | lệnh chung do lõi sinh |
| `\TrigPrintDomainRoots` | `drivers/fasttrig-table-driver.sty` | `` | BỎ | trình bày dạng bảng, chữ: không còn trong thư viện |
| `\TrigPrintSignTable` | `drivers/fasttrig-table-driver.sty` | `` | XÉT | bảng: bỏ, trừ khi là phép tính (ví dụ ma trận) |
| `\TrigPrintSolutions` | `drivers/fasttrig-table-driver.sty` | `` | BỎ | trình bày dạng bảng, chữ: không còn trong thư viện |
| `\TrigPrintTriangleReport` | `drivers/fasttrig-table-driver.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\TrigPrintTrueFalseItems` | `drivers/fasttrig-exam.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\TrigPrintValueTable` | `drivers/fasttrig-table-driver.sty` | `` | XÉT | bảng: bỏ, trừ khi là phép tính (ví dụ ma trận) |
| `\TrigReduce` | `src/fasttrig-transform.sty` | `` | N3 | Solve<Đối tượng>; các biến thể thành khóa `method` hoặc `op` |
| `\TrigRequireVersion` | `src/fasttrig-kernel.sty` | `{ m }` | BỎ | phiên bản do lõi quản lý |
| `\TrigRootSet` | `src/fasttrig-roots.sty` | `` | LÕI | lệnh chung (Clear, Setup, Show) hoặc khóa chung |
| `\TrigScopeBegin` | `src/fasttrig-store.sty` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\TrigScopeEnd` | `src/fasttrig-store.sty` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\TrigSetup` | `src/fasttrig-kernel.sty` | `{ m }` | LÕI | lệnh chung do lõi sinh |
| `\TrigSetupPop` | `src/fasttrig-kernel.sty` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\TrigSetupPush` | `src/fasttrig-kernel.sty` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\TrigSolveEq` | `src/fasttrig-equation.sty` | `` | N3 | Solve<Đối tượng>; các biến thể thành khóa `method` hoặc `op` |
| `\TrigSolveIneq` | `src/fasttrig-inequality.sty` | `` | N3 | Solve<Đối tượng>; các biến thể thành khóa `method` hoặc `op` |
| `\TrigTheme` | `drivers/fasttrig-tikz-themes.code.tex` | `{ s m }` | LÕI | theme chung của lõi |
| `\TrigThemeStyle` | `drivers/fasttrig-tikz-themes.code.tex` | `{ m }` | LÕI | theme chung của lõi |
| `\TrigTriangle` | `src/fasttrig-triangle.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\TrigVal` | `src/fasttrig-access.sty` | `{ m }` | LÕI | lệnh chung do lõi sinh |
| `\TrigValStrict` | `src/fasttrig-access.sty` | `{ m }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\TrigVerify` | `src/fasttrig-verify.sty` | `` | N3 | Solve<Đối tượng>; các biến thể thành khóa `method` hoặc `op` |
| `\TrigVersion` | `src/fasttrig-kernel.sty` | `{ }` | BỎ | phiên bản do lõi quản lý |
| `\TrigVersionDate` | `src/fasttrig-kernel.sty` | `{ }` | BỎ | phiên bản do lõi quản lý |
| `\TrigWave` | `src/fasttrig-wave.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |

Tổng: BỎ 12, LÕI 13, N2 1, N3 8, N5 8, N8 1, TÍNH 8, XÉT 2
