# Lệnh của `SetCompute` cũ (51 lệnh)

Sinh bởi `inventory.py`; không sửa tay. Cột *Xử lý*: BỎ, LÕI (lệnh chung),
N5 (Draw), N8 (Export), N2, N3, TRƯỜNG, XÉT (bảng hay phép tính), TÍNH (tách Define/Solve, mục 4.3).

| Lệnh cũ | Tệp | Chữ ký | Xử lý | Lý do |
| :--- | :--- | :--- | :--- | :--- |
| `\LogicCondition` | `src/fastset-condition.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LogicDrawKarnaugh` | `drivers/fastset-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\LogicEquiv` | `src/fastset-logic.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LogicExplain` | `drivers/fastset-table-driver.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\LogicExpr` | `src/fastset-logic.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LogicKarnaugh` | `src/fastset-karnaugh.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LogicPrintTruthTable` | `drivers/fastset-table-driver.sty` | `` | XÉT | bảng: bỏ, trừ khi là phép tính (ví dụ ma trận) |
| `\LogicQuantifier` | `src/fastset-quantifier.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\LogicTransform` | `src/fastset-logic.sty` | `` | N3 | Solve<Đối tượng>; các biến thể thành khóa `method` hoặc `op` |
| `\SetBetween` | `src/fastset-finite.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\SetBuildTrueFalse` | `drivers/fastset-exam.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\SetCartesian` | `src/fastset-finite.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\SetClearWorkspace` | `src/fastset-store.sty` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\SetDefineTheme` | `drivers/fastset-tikz-themes.code.tex` | `` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\SetDrawCartesian` | `drivers/fastset-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\SetDrawCompareLines` | `drivers/fastset-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\SetDrawHasse` | `drivers/fastset-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\SetDrawNumberHierarchy` | `drivers/fastset-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\SetDrawNumberLine` | `drivers/fastset-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\SetDrawVenn` | `drivers/fastset-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\SetEval` | `src/fastset-real.sty` | `` | N3 | Solve<Đối tượng>; các biến thể thành khóa `method` hoặc `op` |
| `\SetExportCoords` | `drivers/fastset-tikz-driver.sty` | `` | N8 | giữ: Export<Đối tượng> |
| `\SetFinite` | `src/fastset-finite.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\SetFormatShortAnswer` | `drivers/fastset-exam.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\SetFromIneq` | `src/fastset-ineq.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\SetGet` | `src/fastset-access.sty` | `` | LÕI | lệnh chung do lõi sinh |
| `\SetParamCondition` | `src/fastset-param.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\SetParamInterval` | `src/fastset-param.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\SetPowerSet` | `src/fastset-finite.sty` | `` | LÕI | lệnh chung (Clear, Setup, Show) hoặc khóa chung |
| `\SetPrint` | `src/fastset-access.sty` | `` | LÕI | lệnh chung do lõi sinh |
| `\SetPrintBetween` | `drivers/fastset-table-driver.sty` | `` | BỎ | trình bày dạng bảng, chữ: không còn trong thư viện |
| `\SetPrintElements` | `drivers/fastset-table-driver.sty` | `` | BỎ | trình bày dạng bảng, chữ: không còn trong thư viện |
| `\SetPrintSteps` | `drivers/fastset-table-driver.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\SetPrintTrueFalseItems` | `drivers/fastset-exam.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\SetPrintVennReport` | `drivers/fastset-table-driver.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\SetReal` | `src/fastset-real.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\SetRelation` | `src/fastset-real.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\SetRequireVersion` | `src/fastset-kernel.sty` | `{ m }` | BỎ | phiên bản do lõi quản lý |
| `\SetScopeBegin` | `src/fastset-store.sty` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\SetScopeEnd` | `src/fastset-store.sty` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\SetSetup` | `src/fastset-kernel.sty` | `{ m }` | LÕI | lệnh chung do lõi sinh |
| `\SetSetupPop` | `src/fastset-kernel.sty` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\SetSetupPush` | `src/fastset-kernel.sty` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\SetTheme` | `drivers/fastset-tikz-themes.code.tex` | `{ s m }` | LÕI | theme chung của lõi |
| `\SetThemeStyle` | `drivers/fastset-tikz-themes.code.tex` | `{ m }` | LÕI | theme chung của lõi |
| `\SetVal` | `src/fastset-access.sty` | `{ m }` | LÕI | lệnh chung do lõi sinh |
| `\SetValStrict` | `src/fastset-access.sty` | `{ m }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\SetVenn` | `src/fastset-venn.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\SetVennCount` | `src/fastset-venn.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\SetVersion` | `src/fastset-kernel.sty` | `{ }` | BỎ | phiên bản do lõi quản lý |
| `\SetVersionDate` | `src/fastset-kernel.sty` | `{ }` | BỎ | phiên bản do lõi quản lý |

Tổng: BỎ 11, LÕI 13, N2 1, N3 2, N5 7, N8 1, TÍNH 15, XÉT 1
