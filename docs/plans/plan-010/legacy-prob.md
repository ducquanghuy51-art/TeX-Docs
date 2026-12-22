# Lệnh của `ProbCompute` cũ (49 lệnh)

Sinh bởi `inventory.py`; không sửa tay. Cột *Xử lý*: BỎ, LÕI (lệnh chung),
N5 (Draw), N8 (Export), N2, N3, TRƯỜNG, XÉT (bảng hay phép tính), TÍNH (tách Define/Solve, mục 4.3).

| Lệnh cũ | Tệp | Chữ ký | Xử lý | Lý do |
| :--- | :--- | :--- | :--- | :--- |
| `\ProbBayes` | `src/fastprob-contingency.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\ProbBinomial` | `src/fastprob-distributions.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\ProbBuildTrueFalse` | `drivers/fastprob-exam.code.tex` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\ProbClassical` | `src/fastprob-comb.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\ProbClearWorkspace` | `src/fastprob-store.code.tex` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\ProbCount` | `src/fastprob-comb.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\ProbDefineTheme` | `drivers/fastprob-tikz-theme.code.tex` | `` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\ProbDrawCDF` | `drivers/fastprob-tikz-driver.code.tex` | `` | N5 | giữ: Draw<Đối tượng> |
| `\ProbDrawDistribution` | `drivers/fastprob-tikz-driver.code.tex` | `` | N5 | giữ: Draw<Đối tượng> |
| `\ProbDrawPascal` | `drivers/fastprob-tikz-driver.code.tex` | `` | N5 | giữ: Draw<Đối tượng> |
| `\ProbDrawSampleSpace` | `drivers/fastprob-tikz-driver.code.tex` | `` | N5 | giữ: Draw<Đối tượng> |
| `\ProbDrawTree` | `drivers/fastprob-tikz-driver.code.tex` | `` | N5 | giữ: Draw<Đối tượng> |
| `\ProbDrawVenn` | `drivers/fastprob-tikz-driver.code.tex` | `` | N5 | giữ: Draw<Đối tượng> |
| `\ProbEventQuery` | `src/fastprob-events.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\ProbEvents` | `src/fastprob-events.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\ProbExplainBayes` | `drivers/fastprob-table-driver.code.tex` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\ProbExportCoords` | `drivers/fastprob-tikz-driver.code.tex` | `` | N8 | giữ: Export<Đối tượng> |
| `\ProbFormatShortAnswer` | `drivers/fastprob-exam.code.tex` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\ProbGeometric` | `src/fastprob-distributions.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\ProbGet` | `src/fastprob-access.code.tex` | `` | LÕI | lệnh chung do lõi sinh |
| `\ProbHypergeom` | `src/fastprob-distributions.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\ProbIncExc` | `src/fastprob-incexc.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\ProbNewton` | `src/fastprob-newton.code.tex` | `` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\ProbPoisson` | `src/fastprob-distributions.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\ProbPrint` | `src/fastprob-access.code.tex` | `` | LÕI | lệnh chung do lõi sinh |
| `\ProbPrintNewton` | `drivers/fastprob-table-driver.code.tex` | `` | BỎ | trình bày dạng bảng, chữ: không còn trong thư viện |
| `\ProbPrintRVTable` | `drivers/fastprob-table-driver.code.tex` | `` | XÉT | bảng: bỏ, trừ khi là phép tính (ví dụ ma trận) |
| `\ProbPrintTable` | `drivers/fastprob-table-driver.code.tex` | `` | XÉT | bảng: bỏ, trừ khi là phép tính (ví dụ ma trận) |
| `\ProbPrintTreeTable` | `drivers/fastprob-table-driver.code.tex` | `` | XÉT | bảng: bỏ, trừ khi là phép tính (ví dụ ma trận) |
| `\ProbPrintTrueFalseItems` | `drivers/fastprob-table-driver.code.tex` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\ProbRV` | `src/fastprob-rv.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\ProbRVTransform` | `src/fastprob-rv-transform.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\ProbRequireVersion` | `src/fastprob-msg.code.tex` | `{ m }` | BỎ | phiên bản do lõi quản lý |
| `\ProbScopeBegin` | `src/fastprob-store.code.tex` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\ProbScopeEnd` | `src/fastprob-store.code.tex` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\ProbSetup` | `src/fastprob-msg.code.tex` | `{ m }` | LÕI | lệnh chung do lõi sinh |
| `\ProbSetupPop` | `src/fastprob-msg.code.tex` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\ProbSetupPush` | `src/fastprob-msg.code.tex` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\ProbTable` | `src/fastprob-contingency.code.tex` | `` | XÉT | bảng: bỏ, trừ khi là phép tính (ví dụ ma trận) |
| `\ProbTableToTree` | `src/fastprob-contingency.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\ProbTheme` | `drivers/fastprob-tikz-theme.code.tex` | `{s m}` | LÕI | theme chung của lõi |
| `\ProbThemeStyle` | `drivers/fastprob-tikz-theme.code.tex` | `{m}` | LÕI | theme chung của lõi |
| `\ProbTotalProb` | `src/fastprob-tree.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\ProbTree` | `src/fastprob-tree.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\ProbUrn` | `src/fastprob-urn.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\ProbVal` | `src/fastprob-access.code.tex` | `{m}` | LÕI | lệnh chung do lõi sinh |
| `\ProbValStrict` | `src/fastprob-access.code.tex` | `{ m }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\ProbVersion` | `src/fastprob-msg.code.tex` | `{ }` | BỎ | phiên bản do lõi quản lý |
| `\ProbVersionDate` | `src/fastprob-msg.code.tex` | `{ }` | BỎ | phiên bản do lõi quản lý |

Tổng: BỎ 8, LÕI 12, N2 2, N5 6, N8 1, TÍNH 16, XÉT 4
