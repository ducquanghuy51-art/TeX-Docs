# Lệnh của `StatCompute` cũ (195 lệnh)

Sinh bởi `inventory.py`; không sửa tay. Cột *Xử lý*: BỎ, LÕI (lệnh chung),
N5 (Draw), N8 (Export), N2, N3, TRƯỜNG, XÉT (bảng hay phép tính), TÍNH (tách Define/Solve, mục 4.3).

| Lệnh cũ | Tệp | Chữ ký | Xử lý | Lý do |
| :--- | :--- | :--- | :--- | :--- |
| `\StatAppend` | `src/faststats-m1-transform.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatAssertCompatibleF` | `src/faststats-m1-lifecycle.code.tex` | `{ m m }` | LÕI | lệnh chung (Clear, Setup, Show) hoặc khóa chung |
| `\StatAssertCompatibleT` | `src/faststats-m1-lifecycle.code.tex` | `{ m m }` | LÕI | lệnh chung (Clear, Setup, Show) hoặc khóa chung |
| `\StatAssertCompatibleTF` | `src/faststats-m1-lifecycle.code.tex` | `{ m m m }` | LÕI | lệnh chung (Clear, Setup, Show) hoặc khóa chung |
| `\StatBinWidthAt` | `src/faststats-m2-getters.code.tex` | `{ m }` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\StatCV` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatCellAt` | `src/faststats-m2-getters.code.tex` | `{ m }` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\StatCenter` | `src/faststats-m1-transform.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatClearWorkspace` | `src/faststats-m1-lifecycle.code.tex` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\StatClone` | `src/faststats-m1-lifecycle.code.tex` | `{ m }` | LÕI | lệnh chung (Clear, Setup, Show) hoặc khóa chung |
| `\StatColTotal` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatConcatSeries` | `src/faststats-m1-transform.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatConditionalSlice` | `src/faststats-m1-transform.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatConvolutionRV` | `src/faststats-m1-transform.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatCopyMeta` | `src/faststats-m1-lifecycle.code.tex` | `{ m }` | LÕI | lệnh chung (Clear, Setup, Show) hoặc khóa chung |
| `\StatCountDatasets` | `src/faststats-m1-lifecycle.code.tex` | `{ }` | LÕI | lệnh chung (Clear, Setup, Show) hoặc khóa chung |
| `\StatCreateBernoulli` | `src/faststats-m1-probmult.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateBinomial` | `src/faststats-m1-probmult.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateBivariate` | `src/faststats-m1-probmult.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateBivariateLists` | `src/faststats-m1-probmult.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateBivariateWeighted` | `src/faststats-m1-probmult.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateCategorical` | `src/faststats-m1-discrete.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateCategoricalLists` | `src/faststats-m1-discrete.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateCategoricalRaw` | `src/faststats-m1-discrete.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateContingency` | `src/faststats-m1-probmult.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateCumFreq` | `src/faststats-m1-discrete.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateCumRelFreq` | `src/faststats-m1-discrete.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateDiscreteUniform` | `src/faststats-m1-probmult.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateFreq` | `src/faststats-m1-discrete.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateFreqFromTally` | `src/faststats-m1-discrete.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateFreqLists` | `src/faststats-m1-discrete.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateFreqTable` | `src/faststats-m1-discrete.code.tex` | `{ m }` | XÉT | bảng: bỏ, trừ khi là phép tính (ví dụ ma trận) |
| `\StatCreateGeometricTruncated` | `src/faststats-m1-probmult.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateGrouped` | `src/faststats-m1-grouped.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateGroupedBounds` | `src/faststats-m1-grouped.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateGroupedCumFreq` | `src/faststats-m1-grouped.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateGroupedCumFreqUpper` | `src/faststats-m1-grouped.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateGroupedDensity` | `src/faststats-m1-grouped.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateGroupedFromDiscreteBins` | `src/faststats-m1-grouped.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateGroupedLists` | `src/faststats-m1-grouped.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateGroupedMidpoints` | `src/faststats-m1-grouped.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateGroupedMidpointsLists` | `src/faststats-m1-grouped.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateGroupedRelFreq` | `src/faststats-m1-grouped.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateGroupedRelFreqLists` | `src/faststats-m1-grouped.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateGroupedTable` | `src/faststats-m1-grouped.code.tex` | `{ m }` | XÉT | bảng: bỏ, trừ khi là phép tính (ví dụ ma trận) |
| `\StatCreateGroupedUniform` | `src/faststats-m1-grouped.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateHypergeometric` | `src/faststats-m1-probmult.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateMultiSeries` | `src/faststats-m1-probmult.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateRV` | `src/faststats-m1-probmult.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateRVAutoLast` | `src/faststats-m1-probmult.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateRVCumDist` | `src/faststats-m1-probmult.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateRVLists` | `src/faststats-m1-probmult.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateRVTable` | `src/faststats-m1-probmult.code.tex` | `{ m }` | XÉT | bảng: bỏ, trừ khi là phép tính (ví dụ ma trận) |
| `\StatCreateRaw` | `src/faststats-m1-discrete.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateRawMatrix` | `src/faststats-m1-discrete.code.tex` | `{ m }` | XÉT | bảng: bỏ, trừ khi là phép tính (ví dụ ma trận) |
| `\StatCreateRawRange` | `src/faststats-m1-discrete.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateRawRepeat` | `src/faststats-m1-discrete.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateRawUnsorted` | `src/faststats-m1-discrete.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateRelFreq` | `src/faststats-m1-discrete.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateRelFreqLists` | `src/faststats-m1-discrete.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateSeries` | `src/faststats-m1-probmult.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCreateSeriesLists` | `src/faststats-m1-probmult.code.tex` | `{ m }` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatCumFreqAt` | `src/faststats-m2-getters.code.tex` | `{ m }` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\StatCumFreqOf` | `src/faststats-m2-getters.code.tex` | `{ m }` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\StatDebugDump` | `src/faststats-m1-lifecycle.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatDecile` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatDefineTheme` | `drivers/fastplots-themes.code.tex` | `` | N2 | Define<Đối tượng>; các biến thể thành khóa `form` |
| `\StatDelete` | `src/faststats-m1-lifecycle.code.tex` | `{ m }` | LÕI | lệnh chung (Clear, Setup, Show) hoặc khóa chung |
| `\StatDeleteMany` | `src/faststats-m1-lifecycle.code.tex` | `{ m }` | LÕI | lệnh chung (Clear, Setup, Show) hoặc khóa chung |
| `\StatDensityAt` | `src/faststats-m2-getters.code.tex` | `{ m }` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\StatDiscretize` | `src/faststats-m1-transform.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatExpandToRaw` | `src/faststats-m1-transform.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatExpectedCellAt` | `src/faststats-m2-getters.code.tex` | `{ m }` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\StatExportBoxSummary` | `src/faststats-m2-irexport.code.tex` | `{ m }` | N8 | giữ: Export<Đối tượng> |
| `\StatExportContingencyMatrix` | `src/faststats-m2-irexport.code.tex` | `{ m }` | XÉT | bảng: bỏ, trừ khi là phép tính (ví dụ ma trận) |
| `\StatExportCoords` | `src/faststats-m2-irexport.code.tex` | `{ m }` | N8 | giữ: Export<Đối tượng> |
| `\StatExportDelimited` | `src/faststats-m2-irexport.code.tex` | `{ m }` | N8 | giữ: Export<Đối tượng> |
| `\StatExportForPlotEngine` | `src/faststats-m2-irexport.code.tex` | `{ m }` | N8 | giữ: Export<Đối tượng> |
| `\StatExportFreqPolygon` | `src/faststats-m2-irexport.code.tex` | `{ m }` | N8 | giữ: Export<Đối tượng> |
| `\StatExportHistRects` | `src/faststats-m2-irexport.code.tex` | `{ m }` | N8 | giữ: Export<Đối tượng> |
| `\StatExportOgiveCoords` | `src/faststats-m2-irexport.code.tex` | `{ m }` | N8 | giữ: Export<Đối tượng> |
| `\StatExportPieAngles` | `src/faststats-m2-irexport.code.tex` | `{ m }` | N8 | giữ: Export<Đối tượng> |
| `\StatExportRegressionSegment` | `src/faststats-m2-irexport.code.tex` | `{ m }` | N8 | giữ: Export<Đối tượng> |
| `\StatExportScatterCoords` | `src/faststats-m2-irexport.code.tex` | `{ m }` | N8 | giữ: Export<Đối tượng> |
| `\StatExportStepCDF` | `src/faststats-m2-irexport.code.tex` | `{ m }` | N8 | giữ: Export<Đối tượng> |
| `\StatExportSymbolicSteps` | `src/faststats-m2-getters.code.tex` | `{ m }` | BỎ | lời giải, đề thi: không còn trong thư viện |
| `\StatExportTickSpecs` | `src/faststats-m2-irexport.code.tex` | `{ m }` | N8 | giữ: Export<Đối tượng> |
| `\StatExprMean` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatExprMedian` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatExprQuartile` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatExprVarPop` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatExtractAxis` | `src/faststats-m1-transform.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatExtractSeries` | `src/faststats-m1-transform.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatFilter` | `src/faststats-m1-transform.code.tex` | `{ m }` | N3 | Solve<Đối tượng>; các biến thể thành khóa `method` hoặc `op` |
| `\StatFreqAt` | `src/faststats-m2-getters.code.tex` | `{ m }` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\StatFreqOf` | `src/faststats-m2-getters.code.tex` | `{ m }` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\StatGet` | `src/faststats-m2-getters.code.tex` | `` | LÕI | lệnh chung do lõi sinh |
| `\StatGetMeta` | `src/faststats-m1-lifecycle.code.tex` | `{ m }` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\StatGetMetrics` | `src/faststats-m2-getters.code.tex` | `{ m }` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\StatGetRaw` | `src/faststats-m2-getters.code.tex` | `{ m }` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\StatGetType` | `src/faststats-m1-lifecycle.code.tex` | `{ m }` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\StatGroupCount` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatGroupQuantiles` | `src/faststats-m1-grouped.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatGroupRaw` | `src/faststats-m1-grouped.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatGrowthAbs` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatGrowthRate` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatHasMetaF` | `src/faststats-m1-lifecycle.code.tex` | `{ m m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatHasMetaT` | `src/faststats-m1-lifecycle.code.tex` | `{ m m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatHasMetaTF` | `src/faststats-m1-lifecycle.code.tex` | `{ m m m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatIfExistF` | `src/faststats-m1-lifecycle.code.tex` | `{ m m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatIfExistT` | `src/faststats-m1-lifecycle.code.tex` | `{ m m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatIfExistTF` | `src/faststats-m1-lifecycle.code.tex` | `{ m m m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatIfTypeF` | `src/faststats-m1-lifecycle.code.tex` | `{ m m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatIfTypeT` | `src/faststats-m1-lifecycle.code.tex` | `{ m m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatIfTypeTF` | `src/faststats-m1-lifecycle.code.tex` | `{ m m m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatInitEmpty` | `src/faststats-m1-lifecycle.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatIsValidF` | `src/faststats-m1-lifecycle.code.tex` | `{ m m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatIsValidT` | `src/faststats-m1-lifecycle.code.tex` | `{ m m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatIsValidTF` | `src/faststats-m1-lifecycle.code.tex` | `{ m m m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatLabelAt` | `src/faststats-m2-getters.code.tex` | `{ m }` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\StatListDatasets` | `src/faststats-m1-lifecycle.code.tex` | `{ }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatLowerAt` | `src/faststats-m2-getters.code.tex` | `{ m }` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\StatMapBivariate` | `src/faststats-m2-irexport.code.tex` | `{ m +m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatMapCells` | `src/faststats-m2-irexport.code.tex` | `{ m +m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatMapHistRects` | `drivers/fastplots-charts.code.tex` | `{ m +m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatMapMultiSeries` | `src/faststats-m2-irexport.code.tex` | `{ m +m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatMapPieSlices` | `drivers/fastplots-charts.code.tex` | `{ m +m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatMapRows` | `src/faststats-m2-irexport.code.tex` | `{ m +m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatMapStepCDF` | `drivers/fastplots-charts.code.tex` | `{ m +m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatMarginalize` | `src/faststats-m1-transform.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatMerge` | `src/faststats-m1-transform.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatModalClass` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatMode` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatNormalizeWeights` | `src/faststats-m1-transform.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatOutlierBounds` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatOutlierCount` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatOutliers` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatPercentAt` | `src/faststats-m2-getters.code.tex` | `{ m }` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\StatPercentile` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatPlotCoords` | `drivers/fastplots-charts.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatPlotHistogram` | `drivers/fastplots-charts.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatPlotOgive` | `drivers/fastplots-charts.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatPlotPie` | `drivers/fastplots-charts.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatPlotScatter` | `drivers/fastplots-charts.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatPlotStepCDF` | `drivers/fastplots-charts.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatPredictY` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatPrint` | `src/faststats-m2-getters.code.tex` | `` | LÕI | lệnh chung do lõi sinh |
| `\StatProbBetween` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatProbEq` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatProbGe` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatProbGt` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatProbLe` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatProbLt` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatPurgePrefix` | `src/faststats-m1-lifecycle.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatQuartile` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatRebin` | `src/faststats-m1-transform.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatRebuildCache` | `src/faststats-m1-lifecycle.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatRelFreqAt` | `src/faststats-m2-getters.code.tex` | `{ m }` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\StatRemoveMeta` | `src/faststats-m1-lifecycle.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatRename` | `src/faststats-m1-lifecycle.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatRequireVersion` | `src/faststats-kernel.code.tex` | `{ m }` | BỎ | phiên bản do lõi quản lý |
| `\StatResetAll` | `src/faststats-m1-lifecycle.code.tex` | `` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatRowTotal` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatSDX` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatSDY` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatScaleMinMax` | `src/faststats-m1-transform.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatScopeBegin` | `src/faststats-m1-lifecycle.code.tex` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\StatScopeEnd` | `src/faststats-m1-lifecycle.code.tex` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\StatSerialize` | `src/faststats-m1-lifecycle.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatSetDefaultMeta` | `src/faststats-m1-lifecycle.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatSetMeta` | `src/faststats-m1-lifecycle.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatSetup` | `src/faststats-kernel.code.tex` | `{ m }` | LÕI | lệnh chung do lõi sinh |
| `\StatSetupPop` | `src/faststats-kernel.code.tex` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\StatSetupPush` | `src/faststats-kernel.code.tex` | `{ }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\StatSlice` | `src/faststats-m1-transform.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatSort` | `src/faststats-m1-transform.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatStandardize` | `src/faststats-m1-transform.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatTheme` | `drivers/fastplots-themes.code.tex` | `{ s m }` | LÕI | theme chung của lõi |
| `\StatThemeStyle` | `drivers/fastplots-themes.code.tex` | `{ m }` | LÕI | theme chung của lõi |
| `\StatTopK` | `src/faststats-m1-transform.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatTransformLinear` | `src/faststats-m1-transform.code.tex` | `{ m }` | N3 | Solve<Đối tượng>; các biến thể thành khóa `method` hoặc `op` |
| `\StatTransformMap` | `src/faststats-m1-transform.code.tex` | `{ m }` | N3 | Solve<Đối tượng>; các biến thể thành khóa `method` hoặc `op` |
| `\StatTrimOutliers` | `src/faststats-m1-transform.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatTrimPercent` | `src/faststats-m1-transform.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatTrimmedMean` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatUpperAt` | `src/faststats-m2-getters.code.tex` | `{ m }` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\StatVal` | `src/faststats-m2-getters.code.tex` | `{ m }` | LÕI | lệnh chung do lõi sinh |
| `\StatValAt` | `src/faststats-m2-getters.code.tex` | `{ m }` | TRƯỜNG | thành trường của đối tượng, đọc bằng Val/Print |
| `\StatValStrict` | `src/faststats-m2-getters.code.tex` | `{ m }` | LÕI | thay bằng lệnh chung Scope, Setup, Clear, Val |
| `\StatValidate` | `src/faststats-m1-lifecycle.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatVarX` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatVarY` | `src/faststats-m2-getters.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |
| `\StatVersion` | `src/faststats-kernel.code.tex` | `{ }` | BỎ | phiên bản do lõi quản lý |
| `\StatVersionDate` | `src/faststats-kernel.code.tex` | `{ }` | BỎ | phiên bản do lõi quản lý |
| `\StatZipBivariate` | `src/faststats-m1-transform.code.tex` | `{ m }` | TÍNH | tách thành Define<Đối tượng> và Solve<Đối tượng> (mục 4.3) |

Tổng: BỎ 4, LÕI 20, N2 44, N3 3, N8 12, TRƯỜNG 18, TÍNH 89, XÉT 5
