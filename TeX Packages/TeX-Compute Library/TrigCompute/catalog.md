# Kiểm kê `TrigCompute`

Nguồn đầu vào:
- `docs/plans/plan-010/legacy-trig.md` (53 lệnh cũ)
- Mã nguồn gói cũ: `TeX Packages/TeX-Compute Packages/TrigCompute/`
- Lưu ý plan-010 §6.3: Góc đặc biệt $p/q \cdot \pi$ chính xác bằng `surd`; góc khác là `real`.

---

## Đối tượng

### 1. `Angle`
Nghĩa: Góc lượng giác (độ/radian), quy đổi, tìm góc từ giá trị lượng giác và xác minh đồng nhất thức.
Khóa nhập: `angle` (text, bắt buộc), `unit` (choice: deg, rad), `op` (choice)
Trường: `rad` (rat), `deg` (real), `sin` (surd), `cos` (surd), `tan` (surd), `cot` (surd), `quadrant` (int)
Vẽ: có; vẽ đường tròn đơn vị, cung định hướng, điểm trên đường tròn (`\TrigDrawUnitCircle`, `\TrigDrawBaseCircle`, `\TrigDrawDirectedArc`, `\TrigDrawPoints`, `\TrigDrawAxisLine`).
Lệnh cũ gộp vào: `\TrigAngle`, `\TrigConvert`, `\TrigFromValue`, `\TrigDrawUnitCircle`, `\TrigDrawBaseCircle`, `\TrigDrawDirectedArc`, `\TrigDrawPoints`, `\TrigDrawAxisLine`.

### 2. `Equation`
Nghĩa: Phương trình, bất phương trình lượng giác (có thể chứa tham số), gộp/loại/lọc nghiệm theo miền.
Khóa nhập: `eq` (text, bắt buộc), `domain` (text), `param` (text), `op` (choice)
Trường: `status` (text), `roots` (list<text>), `count` (int), `general` (text)
Vẽ: không.
Lệnh cũ gộp vào: `\TrigSolveEq`, `\TrigSolveIneq`, `\TrigParamEq`, `\TrigCombineRoots`, `\TrigExcludeRoots`, `\TrigFilterDomain`, `\TrigRootSet`.

### 3. `Transform`
Nghĩa: Đồng nhất thức lượng giác, rút gọn/hạ bậc và xác minh đẳng thức.
Khóa nhập: `expr` (text, bắt buộc), `op` (choice: simplify, reduce, verify)
Trường: `result` (text), `is-valid` (bool)
Vẽ: không.
Lệnh cũ gộp vào: `\TrigIdentity`, `\TrigReduce`, `\TrigVerify`.

### 4. `Wave`
Nghĩa: Hàm điều hòa/sóng $A\sin(\omega x + \varphi) + c$, cực trị và mô hình thực tế.
Khóa nhập: `expr` (text, bắt buộc), `domain` (text)
Trường: `amplitude` (real), `period` (real), `phase` (real), `min-val` (real), `max-val` (real)
Vẽ: có (`\TrigDrawWave`, `\TrigDrawModel`).
Lệnh cũ gộp vào: `\TrigWave`, `\TrigExtrema`, `\TrigModel`, `\TrigDrawWave`, `\TrigDrawModel`.

### 5. `Triangle`
Nghĩa: Giải tam giác (định lý sin, cosin, diện tích, bán kính $R, r$).
Khóa nhập: `sides` (list<real>), `angles` (list<real>)
Trường: `a` (real), `b` (real), `c` (real), `angle-a` (real), `angle-b` (real), `angle-c` (real), `area` (real), `circumradius` (real), `inradius` (real)
Vẽ: có (`\TrigDrawTriangle`).
Lệnh cũ gộp vào: `\TrigTriangle`, `\TrigDrawTriangle`.

---

## Bảng đối chiếu toàn bộ 53 lệnh cũ

| Lệnh cũ | Kết luận | Ghi chú |
| :--- | :--- | :--- |
| `\TrigAngle` | `Angle` (Define/Solve) | Góc đặc biệt dùng `surd` |
| `\TrigBuildTrueFalse` | bỏ | lời giải, đề thi |
| `\TrigClearWorkspace` | lõi | Lệnh chung `Clear` |
| `\TrigCombineRoots` | `Equation` (Solve `op`) | Gộp họ nghiệm |
| `\TrigConvert` | `Angle` (Solve `op`) | Đổi độ ↔ radian |
| `\TrigDefineTheme` | lõi | Theme chung `tccore` |
| `\TrigDrawAxisLine` | `Angle` (Draw) | Dùng `tc_draw_*` |
| `\TrigDrawBaseCircle` | `Angle` (Draw) | Dùng `tc_draw_*` |
| `\TrigDrawDirectedArc` | `Angle` (Draw) | Dùng `tc_draw_*` |
| `\TrigDrawModel` | `Wave` (Draw) | Dùng `tc_draw_*` |
| `\TrigDrawPoints` | `Angle` (Draw) | Dùng `tc_draw_*` |
| `\TrigDrawTriangle` | `Triangle` (Draw) | Dùng `tc_draw_*` |
| `\TrigDrawUnitCircle` | `Angle` (Draw) | Dùng `tc_draw_*` |
| `\TrigDrawWave` | `Wave` (Draw) | Dùng `tc_draw_*` |
| `\TrigExcludeRoots` | `Equation` (Solve `op`) | Loại nghiệm |
| `\TrigExplainAngle` | bỏ | lời giải, đề thi |
| `\TrigExplainEq` | bỏ | lời giải, đề thi |
| `\TrigExplainExtrema` | bỏ | lời giải, đề thi |
| `\TrigExportCoords` | lõi/export | Hoãn tới R5 nếu cần |
| `\TrigExtrema` | `Wave` (Solve) | Cực trị lượng giác |
| `\TrigFilterDomain` | `Equation` (Solve `op`) | Lọc nghiệm theo miền |
| `\TrigFormatShortAnswer` | bỏ | lời giải, đề thi |
| `\TrigFromValue` | `Angle` (Solve) | Tìm góc từ sin/cos/tan/cot |
| `\TrigGet` | lõi | Lệnh chung `Val` |
| `\TrigIdentity` | `Transform` (Define/Solve) | Đồng nhất thức |
| `\TrigModel` | `Wave` (Define/Solve) | Mô hình sóng thực tế |
| `\TrigParamEq` | `Equation` (Define/Solve) | PT có tham số |
| `\TrigPrint` | lõi | Lệnh chung `Print` |
| `\TrigPrintDomainRoots` | bỏ | trình bày bảng/chữ |
| `\TrigPrintSignTable` | bỏ | bảng trình bày |
| `\TrigPrintSolutions` | bỏ | trình bày bảng/chữ |
| `\TrigPrintTriangleReport` | bỏ | lời giải, đề thi |
| `\TrigPrintTrueFalseItems` | bỏ | lời giải, đề thi |
| `\TrigPrintValueTable` | bỏ | bảng trình bày |
| `\TrigReduce` | `Transform` (Solve `op`) | Rút gọn/hạ bậc |
| `\TrigRequireVersion` | bỏ | phiên bản do lõi quản lý |
| `\TrigRootSet` | `Equation` (Define/Solve) | Họ nghiệm |
| `\TrigScopeBegin` | lõi | Lệnh chung `Scope` |
| `\TrigScopeEnd` | lõi | Lệnh chung `Scope` |
| `\TrigSetup` | lõi | Lệnh chung `Setup` |
| `\TrigSetupPop` | lõi | Lệnh chung `Scope` |
| `\TrigSetupPush` | lõi | Lệnh chung `Scope` |
| `\TrigSolveEq` | `Equation` (Solve) | Giải PT lượng giác |
| `\TrigSolveIneq` | `Equation` (Solve) | Giải BPT lượng giác |
| `\TrigTheme` | lõi | Theme chung `tccore` |
| `\TrigThemeStyle` | lõi | Theme chung `tccore` |
| `\TrigTriangle` | `Triangle` (Define/Solve) | Giải tam giác |
| `\TrigVal` | lõi | Lệnh chung `Val` |
| `\TrigValStrict` | lõi | Lệnh chung `Val` |
| `\TrigVerify` | `Transform` (Solve `op`) | Xác minh đẳng thức |
| `\TrigVersion` | bỏ | phiên bản do lõi quản lý |
| `\TrigVersionDate` | bỏ | phiên bản do lõi quản lý |
| `\TrigWave` | `Wave` (Define/Solve) | Sóng điều hòa |
