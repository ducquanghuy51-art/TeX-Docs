# Lệnh của `SeqCompute` cũ (51 lệnh)

Sinh bởi `inventory.py`; không sửa tay. Cột *Xử lý*: BỎ, LÕI (lệnh chung),
N5 (Draw), N8 (Export), N2, N3, TRƯỜNG, XÉT (bảng hay phép tính), TÍNH (tách Define/Solve, mục 4.3).

| Lệnh cũ | Tệp | Chữ ký | Xử lý | Lý do |
| :--- | :--- | :--- | :--- | :--- |
| `\FinAnnuity` | `src/fastseq-finance.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\FinCompare` | `src/fastseq-finance.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\FinCompound` | `src/fastseq-finance.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\FinDrawBreakdown` | `drivers/fastseq-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\FinDrawCashFlow` | `drivers/fastseq-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\FinDrawCompare` | `drivers/fastseq-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\FinExplainPlan` | `drivers/fastseq-table-driver.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\FinLoan` | `src/fastseq-finance.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\FinPrintSchedule` | `drivers/fastseq-table-driver.sty` | `` | BỎ | trình bày dạng bảng, chữ: không còn trong thư viện |
| `\FinSavings` | `src/fastseq-finance.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\FinSimple` | `src/fastseq-finance.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\SeqAP` | `src/fastseq-prog.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\SeqBuildTrueFalse` | `drivers/fastseq-exam.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\SeqCheck` | `src/fastseq-prog.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\SeqClearWorkspace` | `src/fastseq-store.sty` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\SeqDefineTheme` | `drivers/fastseq-tikz-themes.code.tex` | `` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\SeqDiff` | `src/fastseq-diff.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\SeqDrawCobweb` | `drivers/fastseq-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\SeqDrawGeometric` | `drivers/fastseq-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\SeqDrawPartialSums` | `drivers/fastseq-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\SeqDrawPlot` | `drivers/fastseq-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\SeqExplainLimit` | `drivers/fastseq-table-driver.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\SeqExplainProgression` | `drivers/fastseq-table-driver.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\SeqExportCoords` | `drivers/fastseq-tikz-driver.sty` | `` | N8 | giữ: Export<Đối tượng> |
| `\SeqFindIndex` | `src/fastseq-sum.sty` | `` | N3 | Solve<Đối tượng>; các biến thể thành khóa `method` hoặc `op` |
| `\SeqFormatShortAnswer` | `drivers/fastseq-exam.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\SeqFormula` | `src/fastseq-general.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\SeqGP` | `src/fastseq-prog.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\SeqGet` | `src/fastseq-access.sty` | `` | LÕI | lệnh chung do lõi sinh |
| `\SeqInduction` | `src/fastseq-induction.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\SeqLimit` | `src/fastseq-limit.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\SeqPrint` | `src/fastseq-access.sty` | `` | LÕI | lệnh chung do lõi sinh |
| `\SeqPrintInduction` | `drivers/fastseq-table-driver.sty` | `` | BỎ | trình bày dạng bảng, chữ: không còn trong thư viện |
| `\SeqPrintTermsTable` | `drivers/fastseq-table-driver.sty` | `` | XÉT | bảng: bỏ, trừ khi là phép tính (ví dụ ma trận) |
| `\SeqPrintTrueFalseItems` | `drivers/fastseq-exam.sty` | `` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\SeqRecurrence` | `src/fastseq-recurrence.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\SeqRepeatDecimal` | `src/fastseq-prog.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\SeqRequireVersion` | `src/fastseq-kernel.sty` | `{ m }` | BỎ | phiên bản do lõi quản lý |
| `\SeqScopeBegin` | `src/fastseq-store.sty` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\SeqScopeEnd` | `src/fastseq-store.sty` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\SeqSetup` | `src/fastseq-kernel.sty` | `{ m }` | LÕI | lệnh chung do lõi sinh |
| `\SeqSetupPop` | `src/fastseq-kernel.sty` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\SeqSetupPush` | `src/fastseq-kernel.sty` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\SeqSum` | `src/fastseq-sum.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\SeqTheme` | `drivers/fastseq-tikz-themes.code.tex` | `{ s m }` | LÕI | theme chung của lõi |
| `\SeqThemeStyle` | `drivers/fastseq-tikz-themes.code.tex` | `{ m }` | LÕI | theme chung của lõi |
| `\SeqTransform` | `src/fastseq-diff.sty` | `` | N3 | Solve<Đối tượng>; các biến thể thành khóa `method` hoặc `op` |
| `\SeqVal` | `src/fastseq-access.sty` | `{ m }` | LÕI | lệnh chung do lõi sinh |
| `\SeqValStrict` | `src/fastseq-access.sty` | `{ m }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\SeqVersion` | `src/fastseq-kernel.sty` | `{ }` | BỎ | phiên bản do lõi quản lý |
| `\SeqVersionDate` | `src/fastseq-kernel.sty` | `{ }` | BỎ | phiên bản do lõi quản lý |

Tổng: BỎ 11, LÕI 12, N2 1, N3 2, N5 7, N8 1, TÍNH 16, XÉT 1
