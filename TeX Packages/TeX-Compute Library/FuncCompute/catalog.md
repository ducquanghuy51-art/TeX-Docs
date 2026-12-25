# Kiểm kê `FuncCompute`

Nguồn đầu vào:
- `docs/plans/plan-010/legacy-func.md` (97 lệnh cũ)
- Mã nguồn gói cũ: `TeX Packages/TeX-Compute Packages/FuncCompute/`
- Lưu ý plan-010 §6.3: Biểu thức dùng `tccore-expr`; nếu cần biến nhiều chữ hoặc `log(b,x)`, bổ sung thẻ R2 lõi trước.

---

## Đối tượng

### 1. `Function`
Nghĩa: Hàm số một biến (đa thức, phân thức, mũ, log, lượng giác, hợp, từng đoạn/piecewise, biến đổi đồ thị, giá trị và điểm đặc biệt).
Khóa nhập: `expr` (expr, bắt buộc), `form` (choice: explicit, piecewise, composite, transform), `domain` (text), `param` (text)
Trường: `value` (real), `domain` (text), `symmetry` (text), `inverse` (text), `continuity` (text), `differentiability` (text), `roots` (list<real>), `extrema` (list<point>), `asymptotes` (list<text>), `param-condition` (text)
Vẽ: có (`\CalcDraw`, `\CalcDrawAxes`, `\CalcDrawCurves`, `\CalcDrawAsymptotes`, `\CalcDrawEndpoints`, `\CalcDrawLabelPoints`, `\CalcDrawProjections`, `\CalcDrawSpecialPoints`, `\CalcDrawSubplots`, `\CalcDrawTangents`).
Lệnh cũ gộp vào: `\CalcNewFunction`, `\CalcNewPiecewise`, `\CalcAddBranch`, `\CalcNewComposite`, `\CalcNewTransform`, `\CalcGetDomain`, `\CalcGetSymmetry`, `\CalcGetInverse`, `\CalcGetContinuity`, `\CalcGetDifferentiability`, `\CalcGetSpecialPoints`, `\CalcGetAsymptotes`, `\CalcGetSummary`, `\CalcGetParamCondition`, `\CalcQuerySolutionsAt`, `\CalcGetFP`, `\CalcViewport`, `\CalcViewportFit`.

### 2. `Calculus`
Nghĩa: Giải tích: giới hạn, đạo hàm, tiếp tuyến/pháp tuyến, khai triển Taylor, độ lõm, tích phân (diện tích, độ dài cung, trọng tâm, thể tích/diện tích tròn xoay, tổng Riemann), cực trị, chuyển động học.
Khóa nhập: `func` (text, bắt buộc), `op` (choice: limit, deriv, tangent, normal, taylor, concavity, area, arc-length, centroid, surface-area, solid, riemann, optimum, kinematics, accumulation), `at` (real), `from` (real), `to` (real), `order` (int)
Trường: `result` (real), `expr` (text), `points` (list<point>), `line` (text), `inflections` (list<point>)
Vẽ: có (`\CalcDrawRegion`, `\CalcDrawRiemann`, `\CalcDrawSolid`, `\CalcDrawSurface`).
Lệnh cũ gộp vào: `\CalcGetLimit`, `\CalcGetTangents`, `\CalcGetNormal`, `\CalcGetTaylor`, `\CalcGetConcavity`, `\CalcGetArea`, `\CalcGetArcLength`, `\CalcGetCentroid`, `\CalcGetSurfaceArea`, `\CalcGetSolid`, `\CalcGetRiemann`, `\CalcGetOptimum`, `\CalcGetKinematics`, `\CalcNewAccumulation`, `\CalcDrawRegion`, `\CalcDrawRiemann`, `\CalcDrawSolid`, `\CalcDrawSurface`.

### 3. `Curve`
Nghĩa: Đường cong dạng tham số, tọa độ cực, hàm ẩn, conic, gấp khúc/spline và giao điểm.
Khóa nhập: `form` (choice: parametric, polar, implicit, conic, polyline, spline), `eq` (text, bắt buộc), `x-expr` (expr), `y-expr` (expr), `t-range` (text)
Trường: `path` (list<point>), `conic-type` (text), `intersections` (list<point>), `line-relation` (text), `analysis` (text)
Vẽ: có (`\CalcDrawCurves`).
Lệnh cũ gộp vào: `\CalcNewParametric`, `\CalcNewPolar`, `\CalcNewImplicit`, `\CalcNewConic`, `\CalcNewPolyline`, `\CalcNewSpline`, `\CalcGetConic`, `\CalcGetCurvePath`, `\CalcGetCurveIntersections`, `\CalcGetLineRelation`, `\CalcGetParametricAnalysis`.

### 4. `ODE`
Nghĩa: Phương trình vi phân thường (giải xấp xỉ/Runge-Kutta).
Khóa nhập: `eq` (text, bắt buộc), `init` (point), `from` (real), `to` (real), `step` (real)
Trường: `points` (list<point>), `final-value` (real), `status` (text)
Vẽ: có (`\CalcDrawODE`).
Lệnh cũ gộp vào: `\CalcGetODE`, `\CalcGetODERungeKutta`, `\CalcDrawODE`.

---

## Bảng đối chiếu toàn bộ 97 lệnh cũ

| Lệnh cũ | Kết luận | Ghi chú |
| :--- | :--- | :--- |
| `\CalcAddBranch` | `Function` (`form = piecewise`) | Thêm nhánh |
| `\CalcClear` | lõi | Lệnh chung `Clear` |
| `\CalcClearWorkspace` | lõi | Lệnh chung `Clear` |
| `\CalcCountRecords` | lõi | Lệnh chung của store |
| `\CalcDefineTheme` | lõi | Theme chung `tccore` |
| `\CalcDeleteFunction` | lõi | Lệnh chung `Clear` |
| `\CalcDraw` | `Function` (Draw) | Dùng `tc_draw_*` |
| `\CalcDrawAsymptotes` | `Function` (Draw) | Dùng `tc_draw_*` |
| `\CalcDrawAxes` | `Function` (Draw) | Dùng `tc_draw_*` |
| `\CalcDrawCurves` | `Curve` (Draw) | Dùng `tc_draw_*` |
| `\CalcDrawEndpoints` | `Function` (Draw) | Dùng `tc_draw_*` |
| `\CalcDrawLabelPoints` | `Function` (Draw) | Dùng `tc_draw_*` |
| `\CalcDrawODE` | `ODE` (Draw) | Dùng `tc_draw_*` |
| `\CalcDrawProjections` | `Function` (Draw) | Dùng `tc_draw_*` |
| `\CalcDrawRegion` | `Calculus` (Draw) | Dùng `tc_draw_*` |
| `\CalcDrawRiemann` | `Calculus` (Draw) | Dùng `tc_draw_*` |
| `\CalcDrawSolid` | `Calculus` (Draw) | Dùng `tc_draw_*` |
| `\CalcDrawSpecialPoints` | `Function` (Draw) | Dùng `tc_draw_*` |
| `\CalcDrawSubplots` | `Function` (Draw) | Dùng `tc_draw_*` |
| `\CalcDrawSurface` | `Calculus` (Draw) | Dùng `tc_draw_*` |
| `\CalcDrawTangents` | `Function` (Draw) | Dùng `tc_draw_*` |
| `\CalcExportCoords` | lõi/export | Hoãn tới R5 nếu cần |
| `\CalcExportTable` | bỏ | bảng trình bày |
| `\CalcField` | lõi | Lệnh chung `Val` |
| `\CalcFormatNumber` | lõi | Lệnh chung `Print` |
| `\CalcGet` | lõi | Lệnh chung `Val` |
| `\CalcGetArcLength` | `Calculus` (trường `result`) | `op = arc-length` |
| `\CalcGetArea` | `Calculus` (trường `result`) | `op = area` |
| `\CalcGetAsymptotes` | `Function` (trường `asymptotes`) |  |
| `\CalcGetCentroid` | `Calculus` (trường `points`) | `op = centroid` |
| `\CalcGetConcavity` | `Calculus` (trường `inflections`) | `op = concavity` |
| `\CalcGetConic` | `Curve` (trường `conic-type`) |  |
| `\CalcGetContinuity` | `Function` (trường `continuity`) |  |
| `\CalcGetCurveIntersections` | `Curve` (trường `intersections`) |  |
| `\CalcGetCurvePath` | `Curve` (trường `path`) |  |
| `\CalcGetDifferentiability` | `Function` (trường `differentiability`) |  |
| `\CalcGetDomain` | `Function` (trường `domain`) |  |
| `\CalcGetFP` | `Function` (trường `value`) |  |
| `\CalcGetInverse` | `Function` (trường `inverse`) |  |
| `\CalcGetKinematics` | `Calculus` (trường `result`) | `op = kinematics` |
| `\CalcGetLimit` | `Calculus` (trường `result`) | `op = limit` |
| `\CalcGetLineRelation` | `Curve` (trường `line-relation`) |  |
| `\CalcGetNormal` | `Calculus` (trường `line`) | `op = normal` |
| `\CalcGetODE` | `ODE` (Define/Solve) |  |
| `\CalcGetODERungeKutta` | `ODE` (Solve) |  |
| `\CalcGetOptimum` | `Calculus` (trường `result`) | `op = optimum` |
| `\CalcGetParamCondition` | `Function` (trường `param-condition`) |  |
| `\CalcGetParametricAnalysis` | `Curve` (trường `analysis`) |  |
| `\CalcGetRiemann` | `Calculus` (trường `result`) | `op = riemann` |
| `\CalcGetSolid` | `Calculus` (trường `result`) | `op = solid` |
| `\CalcGetSpecialPoints` | `Function` (trường `extrema`) |  |
| `\CalcGetSummary` | `Function` (trường) | Tổng hợp trường |
| `\CalcGetSurfaceArea` | `Calculus` (trường `result`) | `op = surface-area` |
| `\CalcGetSymmetry` | `Function` (trường `symmetry`) |  |
| `\CalcGetTangents` | `Calculus` (trường `line`) | `op = tangent` |
| `\CalcGetTaylor` | `Calculus` (trường `expr`) | `op = taylor` |
| `\CalcGetValueTable` | bỏ | bảng trình bày |
| `\CalcGetVariationTable` | bỏ | bảng trình bày |
| `\CalcJsonEncode` | lõi/export | Hoãn tới R5 |
| `\CalcJsonExportAll` | lõi/export | Hoãn tới R5 |
| `\CalcLegend` | lõi | Theme chung `tccore` |
| `\CalcLoud` | lõi | Lệnh chung `Setup` |
| `\CalcNewAccumulation` | `Calculus` (`op = accumulation`) |  |
| `\CalcNewComposite` | `Function` (`form = composite`) |  |
| `\CalcNewConic` | `Curve` (`form = conic`) |  |
| `\CalcNewFunction` | `Function` (`form = explicit`) |  |
| `\CalcNewImplicit` | `Curve` (`form = implicit`) |  |
| `\CalcNewParametric` | `Curve` (`form = parametric`) |  |
| `\CalcNewPiecewise` | `Function` (`form = piecewise`) |  |
| `\CalcNewPolar` | `Curve` (`form = polar`) |  |
| `\CalcNewPolyline` | `Curve` (`form = polyline`) |  |
| `\CalcNewSpline` | `Curve` (`form = spline`) |  |
| `\CalcNewTransform` | `Function` (`form = transform`) |  |
| `\CalcPrint` | lõi | Lệnh chung `Print` |
| `\CalcPrintPiecewise` | bỏ | trình bày bảng/chữ |
| `\CalcQuerySolutionsAt` | `Function` (trường `roots`) |  |
| `\CalcQuiet` | lõi | Lệnh chung `Setup` |
| `\CalcRecordGet` | lõi | Lệnh chung `Val` |
| `\CalcRequireVersion` | bỏ | phiên bản do lõi quản lý |
| `\CalcScopeBegin` | lõi | Lệnh chung `Scope` |
| `\CalcScopeEnd` | lõi | Lệnh chung `Scope` |
| `\CalcSet` | lõi | Lệnh chung `Setup` |
| `\CalcSetLocale` | lõi | Lệnh chung `Setup` |
| `\CalcSetParams` | lõi | Lệnh chung `Setup` |
| `\CalcSetup` | lõi | Lệnh chung `Setup` |
| `\CalcSetupPop` | lõi | Lệnh chung `Scope` |
| `\CalcSetupPush` | lõi | Lệnh chung `Scope` |
| `\CalcTheme` | lõi | Theme chung `tccore` |
| `\CalcThemeStyle` | lõi | Theme chung `tccore` |
| `\CalcTkzTab` | bỏ/hoãn | bảng biến thiên (hoãn tới R5) |
| `\CalcTkzTabSign` | bỏ/hoãn | bảng xét dấu (hoãn tới R5) |
| `\CalcVal` | lõi | Lệnh chung `Val` |
| `\CalcValStrict` | lõi | Lệnh chung `Val` |
| `\CalcVersion` | bỏ | phiên bản do lõi quản lý |
| `\CalcVersionDate` | bỏ | phiên bản do lõi quản lý |
| `\CalcViewport` | lõi/draw | Cửa sổ `window` chung |
| `\CalcViewportFit` | lõi/draw | Tự động `window` |
