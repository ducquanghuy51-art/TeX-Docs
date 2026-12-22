# Lệnh của `FuncCompute` cũ (97 lệnh)

Sinh bởi `inventory.py`; không sửa tay. Cột *Xử lý*: BỎ, LÕI (lệnh chung),
N5 (Draw), N8 (Export), N2, N3, TRƯỜNG, XÉT (bảng hay phép tính), TÍNH (tách Define/Solve, mục 4.3).

| Lệnh cũ | Tệp | Chữ ký | Xử lý | Lý do |
| :--- | :--- | :--- | :--- | :--- |
| `\CalcAddBranch` | `src/fastcalc-user.sty` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\CalcClear` | `src/fastcalc-user.sty` | `{ m }` | LÕI | lệnh chung do lõi sinh |
| `\CalcClearWorkspace` | `src/fastcalc-user.sty` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\CalcCountRecords` | `src/fastcalc-user.sty` | `{ s m m !o }` | LÕI | lệnh chung (Clear, Setup, Show) hoặc khóa chung |
| `\CalcDefineTheme` | `drivers/fastcalc-themes.code.tex` | `` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\CalcDeleteFunction` | `src/fastcalc-user.sty` | `{ m }` | LÕI | lệnh chung (Clear, Setup, Show) hoặc khóa chung |
| `\CalcDraw` | `drivers/fastcalc-tikz-driver.sty` | `{ m }` | N5 | giữ: Draw<Đối tượng> |
| `\CalcDrawAsymptotes` | `drivers/fastcalc-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\CalcDrawAxes` | `drivers/fastcalc-viewport.code.tex` | `{ }` | N5 | giữ: Draw<Đối tượng> |
| `\CalcDrawCurves` | `drivers/fastcalc-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\CalcDrawEndpoints` | `drivers/fastcalc-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\CalcDrawLabelPoints` | `drivers/fastcalc-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\CalcDrawODE` | `drivers/fastcalc-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\CalcDrawProjections` | `drivers/fastcalc-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\CalcDrawRegion` | `drivers/fastcalc-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\CalcDrawRiemann` | `drivers/fastcalc-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\CalcDrawSolid` | `drivers/fastcalc-projection-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\CalcDrawSpecialPoints` | `drivers/fastcalc-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\CalcDrawSubplots` | `drivers/fastcalc-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\CalcDrawSurface` | `drivers/fastcalc-projection-driver.sty` | `{ m }` | N5 | giữ: Draw<Đối tượng> |
| `\CalcDrawTangents` | `drivers/fastcalc-tikz-driver.sty` | `` | N5 | giữ: Draw<Đối tượng> |
| `\CalcExportCoords` | `drivers/fastcalc-tikz-driver.sty` | `{ s m !o }` | N8 | giữ: Export<Đối tượng> |
| `\CalcExportTable` | `src/fastcalc-user.sty` | `` | XÉT | bảng: bỏ, trừ khi là phép tính (ví dụ ma trận) |
| `\CalcField` | `src/fastcalc-user.sty` | `{ s m !o }` | LÕI | lệnh chung (Clear, Setup, Show) hoặc khóa chung |
| `\CalcFormatNumber` | `src/fastcalc-user.sty` | `` | LÕI | lệnh chung (Clear, Setup, Show) hoặc khóa chung |
| `\CalcGet` | `src/fastcalc-user.sty` | `` | LÕI | lệnh chung do lõi sinh |
| `\CalcGetArcLength` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetArea` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetAsymptotes` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetCentroid` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetConcavity` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetConic` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetContinuity` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetCurveIntersections` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetCurvePath` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetDifferentiability` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetDomain` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetFP` | `src/fastcalc-user.sty` | `{ s m m !o }` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetInverse` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetKinematics` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetLimit` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetLineRelation` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetNormal` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetODE` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetODERungeKutta` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetOptimum` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetParamCondition` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetParametricAnalysis` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetRiemann` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetSolid` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetSpecialPoints` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetSummary` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetSurfaceArea` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetSymmetry` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetTangents` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetTaylor` | `src/fastcalc-user.sty` | `` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcGetValueTable` | `src/fastcalc-user.sty` | `` | XÉT | bảng: bỏ, trừ khi là phép tính (ví dụ ma trận) |
| `\CalcGetVariationTable` | `src/fastcalc-user.sty` | `` | XÉT | bảng: bỏ, trừ khi là phép tính (ví dụ ma trận) |
| `\CalcJsonEncode` | `drivers/fastcalc-json-driver.sty` | `{ s m !o }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\CalcJsonExportAll` | `drivers/fastcalc-json-driver.sty` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\CalcLegend` | `drivers/fastcalc-tikz-driver.sty` | `` | LÕI | theme chung của lõi |
| `\CalcLoud` | `src/fastcalc-user.sty` | `{ }` | LÕI | lệnh chung (Clear, Setup, Show) hoặc khóa chung |
| `\CalcNewAccumulation` | `src/fastcalc-user.sty` | `` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\CalcNewComposite` | `src/fastcalc-user.sty` | `` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\CalcNewConic` | `src/fastcalc-user.sty` | `` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\CalcNewFunction` | `src/fastcalc-user.sty` | `` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\CalcNewImplicit` | `src/fastcalc-user.sty` | `` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\CalcNewParametric` | `src/fastcalc-user.sty` | `` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\CalcNewPiecewise` | `src/fastcalc-user.sty` | `` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\CalcNewPolar` | `src/fastcalc-user.sty` | `` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\CalcNewPolyline` | `src/fastcalc-user.sty` | `` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\CalcNewSpline` | `src/fastcalc-user.sty` | `` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\CalcNewTransform` | `src/fastcalc-user.sty` | `` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\CalcPrint` | `src/fastcalc-user.sty` | `` | LÕI | lệnh chung do lõi sinh |
| `\CalcPrintPiecewise` | `src/fastcalc-user.sty` | `{ m }` | BỎ | trình bày dạng bảng, chữ: không còn trong thư viện |
| `\CalcQuerySolutionsAt` | `src/fastcalc-user.sty` | `{ s m m !o }` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\CalcQuiet` | `src/fastcalc-user.sty` | `{ }` | LÕI | lệnh chung (Clear, Setup, Show) hoặc khóa chung |
| `\CalcRecordGet` | `src/fastcalc-user.sty` | `{ s m m !o }` | LÕI | lệnh chung (Clear, Setup, Show) hoặc khóa chung |
| `\CalcRequireVersion` | `src/fastcalc-user.sty` | `{ m }` | BỎ | phiên bản do lõi quản lý |
| `\CalcScopeBegin` | `src/fastcalc-user.sty` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\CalcScopeEnd` | `src/fastcalc-user.sty` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\CalcSet` | `src/fastcalc-user.sty` | `{ m }` | LÕI | lệnh chung (Clear, Setup, Show) hoặc khóa chung |
| `\CalcSetLocale` | `src/fastcalc-user.sty` | `{ m }` | LÕI | lệnh chung (Clear, Setup, Show) hoặc khóa chung |
| `\CalcSetParams` | `src/fastcalc-user.sty` | `{ m m }` | LÕI | lệnh chung (Clear, Setup, Show) hoặc khóa chung |
| `\CalcSetup` | `src/fastcalc-user.sty` | `{ m }` | LÕI | lệnh chung do lõi sinh |
| `\CalcSetupPop` | `src/fastcalc-user.sty` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\CalcSetupPush` | `src/fastcalc-user.sty` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\CalcTheme` | `drivers/fastcalc-themes.code.tex` | `{ s m }` | LÕI | theme chung của lõi |
| `\CalcThemeStyle` | `drivers/fastcalc-themes.code.tex` | `{ m }` | LÕI | theme chung của lõi |
| `\CalcTkzTab` | `drivers/fastcalc-tkztab-driver.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\CalcTkzTabSign` | `drivers/fastcalc-tkztab-driver.sty` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\CalcVal` | `src/fastcalc-user.sty` | `{ m }` | LÕI | lệnh chung do lõi sinh |
| `\CalcValStrict` | `src/fastcalc-user.sty` | `{ m }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\CalcVersion` | `src/fastcalc-user.sty` | `{ }` | BỎ | phiên bản do lõi quản lý |
| `\CalcVersionDate` | `src/fastcalc-user.sty` | `{ }` | BỎ | phiên bản do lõi quản lý |
| `\CalcViewport` | `drivers/fastcalc-viewport.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\CalcViewportFit` | `drivers/fastcalc-viewport.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |

Tổng: BỎ 4, LÕI 24, N2 13, N5 15, N8 1, TRƯỜNG 31, TÍNH 6, XÉT 3
