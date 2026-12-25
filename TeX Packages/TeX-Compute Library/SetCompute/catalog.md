# Kiểm kê `SetCompute`

Nguồn đầu vào:
- `docs/plans/plan-010/legacy-set.md` (51 lệnh cũ)
- Mã nguồn gói cũ: `TeX Packages/TeX-Compute Packages/SetCompute/`
- Lưu ý plan-010 §6.3: Tiền tố `Logic` gộp vào `Set`. Venn, Karnaugh, trục số, Hasse là hàm vẽ.

---

## Đối tượng

### 1. `Finite`
Nghĩa: Tập hữu hạn và các phép toán tập hợp (hợp, giao, hiệu, bù, tích Đề-các, tập lũy thừa, tập trung gian).
Khóa nhập: `sets` (list<text>, bắt buộc), `universe` (text), `op` (choice)
Trường: `elements` (list<text>), `size` (int), `is-empty` (bool), `is-subset` (bool), `pairs` (list<text>), `power-count` (int)
Vẽ: có; vẽ tích Đề-các và biểu đồ Hasse (`\SetDrawCartesian`, `\SetDrawHasse`).
Lệnh cũ gộp vào: `\SetFinite`, `\SetBetween`, `\SetCartesian`, `\SetPowerSet`, `\SetDrawCartesian`, `\SetDrawHasse`.

### 2. `RealSet`
Nghĩa: Tập con của $\mathbb{R}$ (khoảng, đoạn, nửa khoảng, bất phương trình, quan hệ và tham số).
Khóa nhập: `expr` (text, bắt buộc), `param` (text), `op` (choice)
Trường: `normalized` (text), `kind` (text), `lower` (rat), `upper` (rat), `is-empty` (bool), `is-bounded` (bool), `contains` (bool)
Vẽ: có; vẽ trục số, so sánh nhiều đường và sơ đồ hệ thống số (`\SetDrawNumberLine`, `\SetDrawCompareLines`, `\SetDrawNumberHierarchy`).
Lệnh cũ gộp vào: `\SetReal`, `\SetRelation`, `\SetEval`, `\SetFromIneq`, `\SetParamInterval`, `\SetParamCondition`, `\SetDrawNumberLine`, `\SetDrawCompareLines`, `\SetDrawNumberHierarchy`.

### 3. `Venn`
Nghĩa: Biểu đồ Venn và đếm phần tử 2–3 tập hợp.
Khóa nhập: `sets` (list<int>, bắt buộc), `universe` (int)
Trường: `universe` (int), `union` (int), `neither` (int), `regions` (list<int>)
Vẽ: có (`\SetDrawVenn`).
Lệnh cũ gộp vào: `\SetVenn`, `\SetVennCount`, `\SetDrawVenn`.

### 4. `Logic`
Nghĩa: Mệnh đề logic, biến đổi tương đương, lượng từ và điều kiện.
Khóa nhập: `expr` (text, bắt buộc), `vars` (list<text>), `op` (choice)
Trường: `result` (text), `is-tautology` (bool), `is-contradiction` (bool), `is-equiv` (bool), `truth-values` (list<bool>)
Vẽ: không.
Lệnh cũ gộp vào: `\LogicCondition`, `\LogicEquiv`, `\LogicExpr`, `\LogicQuantifier`, `\LogicTransform`.

### 5. `Karnaugh`
Nghĩa: Rút gọn hàm Boole bằng bìa Karnaugh (2–4 biến).
Khóa nhập: `minterms` (list<int>, bắt buộc), `vars` (list<text>)
Trường: `simplified` (text), `implicants` (list<text>), `literal-count` (int)
Vẽ: có (`\LogicDrawKarnaugh`).
Lệnh cũ gộp vào: `\LogicKarnaugh`, `\LogicDrawKarnaugh`.

---

## Bảng đối chiếu toàn bộ 51 lệnh cũ

| Lệnh cũ | Kết luận | Ghi chú |
| :--- | :--- | :--- |
| `\LogicCondition` | `Logic` (Define/Solve) | Tiền tố `Logic` gộp vào `Set` |
| `\LogicDrawKarnaugh` | `Karnaugh` (Draw) | Dùng `tc_draw_*` |
| `\LogicEquiv` | `Logic` (Solve) | Trường `is-equiv` |
| `\LogicExplain` | bỏ | lời giải, đề thi |
| `\LogicExpr` | `Logic` (Define/Solve) | Biểu thức mệnh đề |
| `\LogicKarnaugh` | `Karnaugh` (Define/Solve) | Bìa Karnaugh |
| `\LogicPrintTruthTable` | bỏ | bảng trình bày (giá trị ở `Logic.truth-values`) |
| `\LogicQuantifier` | `Logic` (Solve) | Mệnh đề lượng từ |
| `\LogicTransform` | `Logic` (Solve `op`) | Biến đổi logic |
| `\SetBetween` | `Finite` (Solve) | Tập trung gian |
| `\SetBuildTrueFalse` | bỏ | lời giải, đề thi |
| `\SetCartesian` | `Finite` (Solve `op`) | Tích Đề-các |
| `\SetClearWorkspace` | lõi | Lệnh chung `Clear` |
| `\SetDefineTheme` | lõi | Theme chung `tccore` |
| `\SetDrawCartesian` | `Finite` (Draw) | Dùng `tc_draw_*` |
| `\SetDrawCompareLines` | `RealSet` (Draw) | Dùng `tc_draw_*` |
| `\SetDrawHasse` | `Finite` (Draw) | Dùng `tc_draw_*` |
| `\SetDrawNumberHierarchy` | `RealSet` (Draw) | Dùng `tc_draw_*` |
| `\SetDrawNumberLine` | `RealSet` (Draw) | Dùng `tc_draw_*` |
| `\SetDrawVenn` | `Venn` (Draw) | Dùng `tc_draw_*` |
| `\SetEval` | `RealSet` (Solve) | Đánh giá thuộc tập |
| `\SetExportCoords` | lõi/export | Hoãn tới R5 nếu cần |
| `\SetFinite` | `Finite` (Define/Solve) | Tập hữu hạn |
| `\SetFormatShortAnswer` | bỏ | lời giải, đề thi |
| `\SetFromIneq` | `RealSet` (Define/Solve) | Từ bất phương trình |
| `\SetGet` | lõi | Lệnh chung `Val` |
| `\SetParamCondition` | `RealSet` (Solve) | Điều kiện tham số |
| `\SetParamInterval` | `RealSet` (Solve) | Khoảng chứa tham số |
| `\SetPowerSet` | `Finite` (Solve `op`) | Tập lũy thừa |
| `\SetPrint` | lõi | Lệnh chung `Print` |
| `\SetPrintBetween` | bỏ | trình bày bảng/chữ |
| `\SetPrintElements` | bỏ | trình bày bảng/chữ |
| `\SetPrintSteps` | bỏ | lời giải, đề thi |
| `\SetPrintTrueFalseItems` | bỏ | lời giải, đề thi |
| `\SetPrintVennReport` | bỏ | lời giải, đề thi |
| `\SetReal` | `RealSet` (Define/Solve) | Tập con của $\mathbb{R}$ |
| `\SetRelation` | `RealSet` (Solve) | Quan hệ bao hàm/bằng |
| `\SetRequireVersion` | bỏ | phiên bản do lõi quản lý |
| `\SetScopeBegin` | lõi | Lệnh chung `Scope` |
| `\SetScopeEnd` | lõi | Lệnh chung `Scope` |
| `\SetSetup` | lõi | Lệnh chung `Setup` |
| `\SetSetupPop` | lõi | Lệnh chung `Scope` |
| `\SetSetupPush` | lõi | Lệnh chung `Scope` |
| `\SetTheme` | lõi | Theme chung `tccore` |
| `\SetThemeStyle` | lõi | Theme chung `tccore` |
| `\SetVal` | lõi | Lệnh chung `Val` |
| `\SetValStrict` | lõi | Lệnh chung `Val` |
| `\SetVenn` | `Venn` (Define/Solve) | Biểu đồ Venn |
| `\SetVennCount` | `Venn` (Solve) | Đếm phần tử Venn |
| `\SetVersion` | bỏ | phiên bản do lõi quản lý |
| `\SetVersionDate` | bỏ | phiên bản do lõi quản lý |
