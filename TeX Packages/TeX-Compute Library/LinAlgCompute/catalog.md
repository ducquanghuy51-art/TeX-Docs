# Kiểm kê `LinAlgCompute`

Nguồn đầu vào:
- `docs/plans/plan-010/legacy-linalg.md` (38 lệnh cũ)
- Mã tham khảo tại tag `compute-ref-2026-12-22`: `TeX Packages/TeX-Compute Library/LinAlgCompute/`
- Từ điển khóa chung: `TeX Packages/TeX-Compute Library/keys.toml`

Lưu ý kiến trúc (plan-010 §6.3):
- Chép thuật toán từ tag `compute-ref-2026-12-22`; chỉ đổi khung (đối tượng, giao dịch, `tc_draw`).
- Toàn bộ kết quả số của `LinAlgCompute` là **chính xác** (`int`, `rat`, `surd`, `point`); không dùng `real`.

---

## Tính năng hoãn tới R5

Ba tính năng sau được ghi nhận từ bước 4 cũ và **hoãn tới R5** (chưa triển khai trong vòng xây dựng này):

1. **Vẽ từng bước trong beamer**: hỗ trợ overlay/slide khi vẽ dần từng bất phương trình của miền nghiệm (`\LPDrawStep` với khung beamer).
2. **Chiếu đỉnh lên trục tọa độ**: tùy chọn `show-projections` vẽ nét đứt từ đỉnh xuống trục $Ox$, $Oy$.
3. **Hướng miền không bị chặn**: ký hiệu/mũi tên chỉ hướng mở rộng của miền nghiệm không bị chặn.

---

## Đối tượng `System`

Nghĩa: Hệ phương trình tuyến tính (có thể chứa một tham số tuyến tính).
Khóa nhập: `eq` (list<text>, bắt buộc), `vars` (list<text>), `param` (text)
Khóa giải: `method` (choice: gauss, cramer, inverse; mặc định gauss; không dùng khi có `param`)
Trường: `status` (text: unique, none, infinite, parametric), `rank` (int), `rank-augmented` (int), `det` (rat), `solution` (list<rat>), `cramer-dets` (list<rat>), `inverse` (list<list<rat>>), `free-vars` (list<text>), `general-solution` (list<expr>), `det-polys` (list<expr>), `generic-status` (text), `cases` (list<surd>)
Vẽ: có; đọc `eq`, `vars`, `param`, `values`, `window` (biểu diễn đường thẳng 2 ẩn; hệ tham số vẽ họ đường theo `values`)
Giới hạn: Căn bậc hai biệt thức có hơn 9 chữ số báo `limit-exceeded` (theo tag `fastlinalg-solve-param.dtx`)
Lệnh cũ gộp vào: `\LPSystem` (Define), `\LPSolve` (Solve hệ), `\LPDrawSystem` (Draw), `\LPDrawParamLine` (Draw với `values`)
Nguồn thuật toán: `src/fastlinalg-solve-system.dtx` dòng 1–521, `src/fastlinalg-solve-param.dtx` dòng 1–498, `drivers/fastlinalg-draw-figures.dtx` (phần System/ParamLine) (tag `compute-ref-2026-12-22`)

*(Đếm G4: 3 khóa nhập ≤ 10; 12 trường kết quả ≤ 12.)*

---

## Đối tượng `Matrix`

Nghĩa: Ma trận số hữu tỉ và các phép toán ma trận chính xác.
Khóa nhập: `entries` (text, bắt buộc khi tạo trực tiếp), `op` (choice: add, sub, mul, smul, power, transpose, inv), `left` (ref: mã `Matrix` thứ nhất), `right` (ref: mã `Matrix` thứ hai), `scalar` (rat), `power` (int, không âm)
Khóa giải: (không)
Trường: `rows` (int), `cols` (int), `entries` (list<list<rat>>), `rank` (int), `det` (rat), `trace` (rat)
Vẽ: không
Giới hạn: `power` không âm; `det` và `trace` chỉ có khi `rows = cols`; `inv` yêu cầu ma trận vuông khả nghịch
Lệnh cũ gộp vào: `\LPMatrix` (Define), `\LPSolve` (Solve ma trận khi áp dụng cho đối tượng ma trận)
Nguồn thuật toán: `src/fastlinalg-solve-matrix.dtx` dòng 1–425 (tag `compute-ref-2026-12-22`)

*(Đếm G4: 6 khóa nhập ≤ 10; 6 trường kết quả ≤ 12.)*

---

## Đối tượng `Region`

Nghĩa: Miền nghiệm trong mặt phẳng của hệ bất phương trình tuyến tính 2 ẩn.
Khóa nhập: `ineq` (list<text>, bắt buộc), `vars` (list<text>; mặc định `{x, y}`), `points` (list<point>; kiểm tra thuộc miền)
Khóa giải: (không)
Trường: `status` (text: empty, bounded, unbounded), `vertex-count` (int), `vertices` (list<point>), `vertex-names` (list<text>), `vertex-in` (list<bool>), `area` (rat), `lattice` (int), `points-inside` (list<bool>)
Vẽ: có; đọc `ineq`, `status`, `vertices`, `vertex-names`, `vertex-in`, `window`, `step`, `show` (choice: region, step, lattice)
Giới hạn: `lattice` chỉ tính khi miền `bounded` và bề rộng không quá 1000 đơn vị; ba tính năng vẽ từng bước trong beamer, chiếu đỉnh lên trục và hướng miền không bị chặn hoãn tới R5
Lệnh cũ gộp vào: `\LPIneqSystem` (Define), `\LPTestPoint` (Solve kiểm tra điểm), `\LPDrawRegion` (Draw), `\LPDrawStep` (Draw với `step`; beamer hoãn tới R5), `\LPDrawLattice` (Draw với `show = lattice`)
Nguồn thuật toán: `src/fastlinalg-solve-plane.dtx` dòng 1–316, `src/fastlinalg-solve-region.dtx` dòng 1–491, `drivers/fastlinalg-draw-figures.dtx` dòng 16–435 (phần Region/Step/Lattice) (tag `compute-ref-2026-12-22`)

*(Đếm G4: 3 khóa nhập ≤ 10; 8 trường kết quả ≤ 12.)*

---

## Đối tượng `Objective`

Nghĩa: Hàm mục tiêu tuyến tính và bài toán tối ưu trên một `Region`.
Khóa nhập: `expr` (text; biểu thức bậc nhất), `vars` (list<text>; mặc định `{x, y}`), `region` (ref: mã `Region`), `goal` (choice: max, min, both; mặc định both), `domain` (choice: real, integer; mặc định real)
Khóa giải: (không)
Trường: `coeffs` (list<rat>), `max-status` (text: attained, unattained, unbounded, infeasible), `max-value` (rat), `max-point` (point), `max-unique` (bool), `min-status` (text: attained, unattained, unbounded, infeasible), `min-value` (rat), `min-point` (point), `min-unique` (bool), `vertex-values` (list<rat>)
Vẽ: có; đọc `region`, `coeffs`, `max-point`, `min-point`, `window`
Giới hạn: `domain = integer` yêu cầu `region` bị chặn và bề rộng không quá 1000 đơn vị
Lệnh cũ gộp vào: `\LPObjective` (Define), `\LPOptimize` (Solve), `\LPDrawObjective` (Draw)
Nguồn thuật toán: `src/fastlinalg-solve-optimize.dtx` dòng 1–469, `drivers/fastlinalg-draw-figures.dtx` (phần Objective) (tag `compute-ref-2026-12-22`)

*(Đếm G4: 5 khóa nhập ≤ 10; 10 trường kết quả ≤ 12.)*

---

## Đối tượng `Reaction`

Nghĩa: Cân bằng phương trình phản ứng hóa học trung hòa điện bằng đại số tuyến tính.
Khóa nhập: `reaction` (text, bắt buộc; dạng `A + B -> C + D`)
Khóa giải: (không)
Trường: `status` (text: balanced, none, ambiguous), `reactants` (int), `products` (int), `species` (list<text>), `coefficients` (list<int>)
Vẽ: không
Giới hạn: Không đọc điện tích ion và tinh thể ngậm nước (hydrat)
Lệnh cũ gộp vào: `\LPBalanceChemEq` (Define + Solve)
Nguồn thuật toán: `src/fastlinalg-solve-reaction.dtx` dòng 1–302 (tag `compute-ref-2026-12-22`)

*(Đếm G4: 1 khóa nhập ≤ 10; 5 trường kết quả ≤ 12.)*

---

## Đối chiếu khóa với `keys.toml`

| Khóa | Trạng thái trong `keys.toml` | Xử lý |
| :--- | :--- | :--- |
| `id`, `from`, `into`, `decimals`, `form`, `locale`, `on-error`, `preset`, `theme`, `style`, `method`, `limit` | Đã có (`owner = "tccore"`) | Dùng lại đúng nghĩa (`method` mở rộng choices cho `System`: `gauss`, `cramer`, `inverse`) |
| `a`, `b` (trong tag `LinAlgCompute`) | Đã có (`owner = "fastsample"`, kiểu `rat`: "Số thứ nhất / thứ hai") | **Khác nghĩa** (trong `Matrix` là hai ma trận) → đổi tên thành `left`, `right` (`ref`) |
| `eq`, `ineq`, `expr`, `vars`, `param`, `entries`, `op`, `left`, `right`, `scalar`, `power`, `reaction`, `points`, `region`, `goal`, `domain`, `window`, `values`, `step`, `show` | Chưa có | Khóa mới của `fastlinalg` (không trùng tên) |

---

## Bảng kết luận (38 lệnh cũ)

| Lệnh cũ | Kết luận |
| :--- | :--- |
| `\LPBalanceChemEq` | Define + Solve `Reaction` |
| `\LPCasioSystemKeys` | bỏ: lời giải / hướng dẫn bấm phím Casio (sư phạm) |
| `\LPClearWorkspace` | lõi: `Clear` |
| `\LPDefineTheme` | lõi: `\TCTheme` |
| `\LPDrawLattice` | Draw `Region` (`show = lattice`) |
| `\LPDrawObjective` | Draw `Objective` |
| `\LPDrawParamLine` | Draw `System` (với `values`) |
| `\LPDrawRegion` | Draw `Region` |
| `\LPDrawStep` | Draw `Region` (`step = k`; vẽ từng bước trong beamer hoãn tới R5) |
| `\LPDrawSystem` | Draw `System` |
| `\LPExplainRegionSteps` | bỏ: lời giải, đề thi: không còn trong thư viện |
| `\LPExportCoords` | lõi: `Export` |
| `\LPGet` | lõi: `Val` / `Print` |
| `\LPIneqSystem` | Define `Region` |
| `\LPMatrix` | Define `Matrix` |
| `\LPObjective` | Define `Objective` |
| `\LPOptimize` | Solve `Objective` |
| `\LPPrint` | lõi: `Print` |
| `\LPPrintGaussSteps` | bỏ: lời giải, đề thi: không còn trong thư viện |
| `\LPPrintMatrix` | bỏ: bảng (in ma trận qua `Print` từ `Matrix.entries`) |
| `\LPPrintParamDiscussion` | bỏ: lời giải / bảng biện luận (kết quả ở `System.cases`, `System.generic-status`) |
| `\LPPrintVertexList` | bỏ: bảng (danh sách đỉnh ở `Region.vertices`) |
| `\LPPrintVertexTable` | bỏ: bảng (giá trị tại đỉnh ở `Objective.vertex-values`) |
| `\LPRequireVersion` | bỏ: phiên bản do lõi quản lý |
| `\LPScopeBegin` | lõi: `Scope` |
| `\LPScopeEnd` | lõi: `Scope` |
| `\LPSetup` | lõi: `Setup` |
| `\LPSetupPop` | lõi: `Setup` / `Scope` |
| `\LPSetupPush` | lõi: `Setup` / `Scope` |
| `\LPSolve` | Solve `System` (hoặc `Matrix`) |
| `\LPSystem` | Define `System` |
| `\LPTestPoint` | Solve `Region` (với khóa `points`) |
| `\LPTheme` | lõi: `\TCTheme` |
| `\LPThemeStyle` | lõi: `\TCStyle` |
| `\LPVal` | lõi: `Val` |
| `\LPValStrict` | lõi: `Val` |
| `\LPVersion` | bỏ: phiên bản do lõi quản lý |
| `\LPVersionDate` | bỏ: phiên bản do lõi quản lý |
