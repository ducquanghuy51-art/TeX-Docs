# Kiểm kê `SeqCompute`

Nguồn đầu vào:
- `docs/plans/plan-010/legacy-seq.md` (51 lệnh cũ)
- Mã nguồn gói cũ: `TeX Packages/TeX-Compute Packages/SeqCompute/`
- Lưu ý plan-010 §6.3: Tiền tố `Fin` gộp vào `Seq`. Quy nạp, lời giải từng bước bị bỏ.

---

## Đối tượng

### 1. `Progression`
Nghĩa: Cấp số cộng (AP), cấp số nhân (GP), kiểm tra cấp số và số thập phân tuần hoàn.
Khóa nhập: `kind` (choice: ap, gp), `first` (rat), `step` (rat), `ratio` (rat), `n` (int), `terms` (list<rat>)
Trường: `term-n` (rat), `sum-n` (rat), `is-ap` (bool), `is-gp` (bool), `common` (rat), `fraction` (rat)
Vẽ: có; vẽ đồ thị cấp số nhân và dãy số (`\SeqDrawGeometric`, `\SeqDrawPlot`).
Lệnh cũ gộp vào: `\SeqAP`, `\SeqGP`, `\SeqCheck`, `\SeqRepeatDecimal`, `\SeqDrawGeometric`, `\SeqDrawPlot`.

### 2. `Formula`
Nghĩa: Dãy số tổng quát $u_n = f(n)$, truy hồi tuyến tính, sai phân và giới hạn dãy.
Khóa nhập: `expr` (text), `init` (list<rat>), `n` (int), `op` (choice)
Trường: `terms` (list<rat>), `diffs` (list<rat>), `limit` (rat), `converges` (bool), `closed-form` (text)
Vẽ: có; vẽ mạng nhện cobweb (`\SeqDrawCobweb`).
Lệnh cũ gộp vào: `\SeqFormula`, `\SeqRecurrence`, `\SeqDiff`, `\SeqTransform`, `\SeqLimit`, `\SeqDrawCobweb`.

### 3. `Sum`
Nghĩa: Tính tổng riêng và tìm chỉ số thỏa điều kiện.
Khóa nhập: `expr` (text, bắt buộc), `from` (int), `to` (int), `target` (rat)
Trường: `total` (rat), `partials` (list<rat>), `found-index` (int)
Vẽ: có; vẽ tổng riêng (`\SeqDrawPartialSums`).
Lệnh cũ gộp vào: `\SeqSum`, `\SeqFindIndex`, `\SeqDrawPartialSums`.

### 4. `Finance`
Nghĩa: Toán tài chính (lãi đơn, lãi kép, gửi định kỳ/annuity, vay trả góp, tiết kiệm, so sánh phương án).
Khóa nhập: `kind` (choice: simple, compound, annuity, loan, savings, compare), `principal` (rat), `rate` (rat), `periods` (int), `payment` (rat)
Trường: `future-value` (rat), `present-value` (rat), `interest` (rat), `payment` (rat), `schedule` (list<rat>)
Vẽ: có; vẽ dòng tiền, phân rã gốc/lãi, so sánh (`\FinDrawCashFlow`, `\FinDrawBreakdown`, `\FinDrawCompare`).
Lệnh cũ gộp vào: `\FinSimple`, `\FinCompound`, `\FinAnnuity`, `\FinLoan`, `\FinSavings`, `\FinCompare`, `\FinDrawCashFlow`, `\FinDrawBreakdown`, `\FinDrawCompare`.

---

## Bảng đối chiếu toàn bộ 51 lệnh cũ

| Lệnh cũ | Kết luận | Ghi chú |
| :--- | :--- | :--- |
| `\FinAnnuity` | `Finance` (Define/Solve) | Tiền tố `Fin` gộp vào `Seq` |
| `\FinCompare` | `Finance` (Solve) | So sánh phương án |
| `\FinCompound` | `Finance` (Define/Solve) | Lãi kép |
| `\FinDrawBreakdown` | `Finance` (Draw) | Dùng `tc_draw_*` |
| `\FinDrawCashFlow` | `Finance` (Draw) | Dùng `tc_draw_*` |
| `\FinDrawCompare` | `Finance` (Draw) | Dùng `tc_draw_*` |
| `\FinExplainPlan` | bỏ | lời giải, đề thi |
| `\FinLoan` | `Finance` (Define/Solve) | Vay trả góp |
| `\FinPrintSchedule` | bỏ | trình bày bảng/chữ (`Finance.schedule`) |
| `\FinSavings` | `Finance` (Define/Solve) | Tiết kiệm định kỳ |
| `\FinSimple` | `Finance` (Define/Solve) | Lãi đơn |
| `\SeqAP` | `Progression` (Define/Solve) | Cấp số cộng |
| `\SeqBuildTrueFalse` | bỏ | lời giải, đề thi |
| `\SeqCheck` | `Progression` (Solve) | Kiểm tra AP/GP |
| `\SeqClearWorkspace` | lõi | Lệnh chung `Clear` |
| `\SeqDefineTheme` | lõi | Theme chung `tccore` |
| `\SeqDiff` | `Formula` (Solve `op`) | Sai phân |
| `\SeqDrawCobweb` | `Formula` (Draw) | Dùng `tc_draw_*` |
| `\SeqDrawGeometric` | `Progression` (Draw) | Dùng `tc_draw_*` |
| `\SeqDrawPartialSums` | `Sum` (Draw) | Dùng `tc_draw_*` |
| `\SeqDrawPlot` | `Progression` (Draw) | Dùng `tc_draw_*` |
| `\SeqExplainLimit` | bỏ | lời giải, đề thi |
| `\SeqExplainProgression` | bỏ | lời giải, đề thi |
| `\SeqExportCoords` | lõi/export | Hoãn tới R5 nếu cần |
| `\SeqFindIndex` | `Sum` (Solve) | Tìm chỉ số |
| `\SeqFormatShortAnswer` | bỏ | lời giải, đề thi |
| `\SeqFormula` | `Formula` (Define/Solve) | Công thức tổng quát |
| `\SeqGP` | `Progression` (Define/Solve) | Cấp số nhân |
| `\SeqGet` | lõi | Lệnh chung `Val` |
| `\SeqInduction` | bỏ | plan-010 §6.3: quy nạp bị bỏ |
| `\SeqLimit` | `Formula` (Solve) | Giới hạn dãy |
| `\SeqPrint` | lõi | Lệnh chung `Print` |
| `\SeqPrintInduction` | bỏ | trình bày bảng/chữ |
| `\SeqPrintTermsTable` | bỏ | bảng trình bày (`Formula.terms`) |
| `\SeqPrintTrueFalseItems` | bỏ | lời giải, đề thi |
| `\SeqRecurrence` | `Formula` (Define/Solve) | Dãy truy hồi |
| `\SeqRepeatDecimal` | `Progression` (Solve) | Thập phân tuần hoàn → phân số |
| `\SeqRequireVersion` | bỏ | phiên bản do lõi quản lý |
| `\SeqScopeBegin` | lõi | Lệnh chung `Scope` |
| `\SeqScopeEnd` | lõi | Lệnh chung `Scope` |
| `\SeqSetup` | lõi | Lệnh chung `Setup` |
| `\SeqSetupPop` | lõi | Lệnh chung `Scope` |
| `\SeqSetupPush` | lõi | Lệnh chung `Scope` |
| `\SeqSum` | `Sum` (Define/Solve) | Tổng riêng |
| `\SeqTheme` | lõi | Theme chung `tccore` |
| `\SeqThemeStyle` | lõi | Theme chung `tccore` |
| `\SeqTransform` | `Formula` (Solve `op`) | Biến đổi dãy |
| `\SeqVal` | lõi | Lệnh chung `Val` |
| `\SeqValStrict` | lõi | Lệnh chung `Val` |
| `\SeqVersion` | bỏ | phiên bản do lõi quản lý |
| `\SeqVersionDate` | bỏ | phiên bản do lõi quản lý |
