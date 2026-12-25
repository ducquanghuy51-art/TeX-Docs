# Kiểm kê `StatCompute`

Nguồn đầu vào: `docs/plans/plan-010/legacy-stat.md` (195 lệnh cũ).
Lưu ý plan-010 §6.3: 195 lệnh cũ phần lớn là biến thể và getter -> gộp thành khóa `form`/`op` hoặc trường. `fastplots` thành hàm vẽ dùng `\tc_draw_*`.

## Đối tượng

### 1. `Dataset`
Nghĩa: Mẫu dữ liệu rời rạc/định tính, biến đổi (sắp xếp, lọc, chuẩn hóa) và thống kê mô tả (trung bình, trung vị, mốt, phân vị, phương sai, ngoại lai).
Khóa nhập: `data` (list<real>, bắt buộc), `weights` (list<real>), `form` (choice), `op` (choice)
Trường: `n` (int), `mean` (real), `median` (real), `modes` (list<real>), `variance` (real), `sd` (real), `cv` (real), `quartiles` (list<real>), `outliers` (list<real>)
Vẽ: có (histogram, pie, scatter, ogive, step-cdf).

### 2. `Grouped`
Nghĩa: Mẫu dữ liệu ghép nhóm (khoảng lớp, tần số, mật độ, trung bình/trung vị/mốt/phân vị nhóm).
Khóa nhập: `bins` (list<text>, bắt buộc), `freqs` (list<real>, bắt buộc)
Trường: `n` (int), `midpoints` (list<real>), `widths` (list<real>), `mean` (real), `median` (real), `modal-class` (text), `variance` (real), `sd` (real)
Vẽ: có (histogram, polygon, ogive).

### 3. `Contingency`
Nghĩa: Bảng chéo, phân tích 2 biến, hiệp phương sai, tương quan và hồi quy tuyến tính.
Khóa nhập: `x` (list<real>), `y` (list<real>), `counts` (list<list<int>>)
Trường: `total` (int), `row-totals` (list<int>), `col-totals` (list<int>), `mean-x` (real), `mean-y` (real), `sd-x` (real), `sd-y` (real), `corr` (real), `slope` (real), `intercept` (real)
Vẽ: có (scatter + regression line).

### 4. `RV`
Nghĩa: Biến ngẫu nhiên rời rạc và phân phối chuẩn (Bernoulli, nhị thức, hình học, siêu bội, đều rời rạc).
Khóa nhập: `kind` (choice), `x` (list<real>), `p` (list<real>), `n` (int), `prob` (real)
Trường: `mean` (real), `variance` (real), `sd` (real), `cdf` (list<real>), `query-prob` (real)
Vẽ: có (step-cdf, bar).

## Bảng đối chiếu toàn bộ 195 lệnh cũ

| Lệnh cũ | Kết luận | Ghi chú |
| :--- | :--- | :--- |
| `\StatAppend` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatAssertCompatibleF` | `lõi` | lệnh chung tccore |
| `\StatAssertCompatibleT` | `lõi` | lệnh chung tccore |
| `\StatAssertCompatibleTF` | `lõi` | lệnh chung tccore |
| `\StatBinWidthAt` | `Grouped` | dữ liệu ghép nhóm |
| `\StatCV` | `Dataset (Solve)` | thống kê mô tả / phân vị |
| `\StatCellAt` | `Contingency` | bảng chéo / 2 biến / hồi quy |
| `\StatCenter` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatClearWorkspace` | `lõi` | lệnh chung tccore |
| `\StatClone` | `lõi` | lệnh chung tccore |
| `\StatColTotal` | `Contingency` | bảng chéo / 2 biến / hồi quy |
| `\StatConcatSeries` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatConditionalSlice` | `Contingency` | bảng chéo / 2 biến / hồi quy |
| `\StatConvolutionRV` | `RV` | biến ngẫu nhiên rời rạc |
| `\StatCopyMeta` | `lõi` | lệnh chung tccore |
| `\StatCountDatasets` | `lõi` | lệnh chung tccore |
| `\StatCreateBernoulli` | `RV` | biến ngẫu nhiên rời rạc |
| `\StatCreateBinomial` | `RV` | biến ngẫu nhiên rời rạc |
| `\StatCreateBivariate` | `Contingency` | bảng chéo / 2 biến / hồi quy |
| `\StatCreateBivariateLists` | `Contingency` | bảng chéo / 2 biến / hồi quy |
| `\StatCreateBivariateWeighted` | `Contingency` | bảng chéo / 2 biến / hồi quy |
| `\StatCreateCategorical` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatCreateCategoricalLists` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatCreateCategoricalRaw` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatCreateContingency` | `Contingency` | bảng chéo / 2 biến / hồi quy |
| `\StatCreateCumFreq` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatCreateCumRelFreq` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatCreateDiscreteUniform` | `RV` | biến ngẫu nhiên rời rạc |
| `\StatCreateFreq` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatCreateFreqFromTally` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatCreateFreqLists` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatCreateFreqTable` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatCreateGeometricTruncated` | `RV` | biến ngẫu nhiên rời rạc |
| `\StatCreateGrouped` | `Grouped` | dữ liệu ghép nhóm |
| `\StatCreateGroupedBounds` | `Grouped` | dữ liệu ghép nhóm |
| `\StatCreateGroupedCumFreq` | `Grouped` | dữ liệu ghép nhóm |
| `\StatCreateGroupedCumFreqUpper` | `Grouped` | dữ liệu ghép nhóm |
| `\StatCreateGroupedDensity` | `Grouped` | dữ liệu ghép nhóm |
| `\StatCreateGroupedFromDiscreteBins` | `Grouped` | dữ liệu ghép nhóm |
| `\StatCreateGroupedLists` | `Grouped` | dữ liệu ghép nhóm |
| `\StatCreateGroupedMidpoints` | `Grouped` | dữ liệu ghép nhóm |
| `\StatCreateGroupedMidpointsLists` | `Grouped` | dữ liệu ghép nhóm |
| `\StatCreateGroupedRelFreq` | `Grouped` | dữ liệu ghép nhóm |
| `\StatCreateGroupedRelFreqLists` | `Grouped` | dữ liệu ghép nhóm |
| `\StatCreateGroupedTable` | `Grouped` | dữ liệu ghép nhóm |
| `\StatCreateGroupedUniform` | `Grouped` | dữ liệu ghép nhóm |
| `\StatCreateHypergeometric` | `RV` | biến ngẫu nhiên rời rạc |
| `\StatCreateMultiSeries` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatCreateRV` | `RV` | biến ngẫu nhiên rời rạc |
| `\StatCreateRVAutoLast` | `RV` | biến ngẫu nhiên rời rạc |
| `\StatCreateRVCumDist` | `RV` | biến ngẫu nhiên rời rạc |
| `\StatCreateRVLists` | `RV` | biến ngẫu nhiên rời rạc |
| `\StatCreateRVTable` | `RV` | biến ngẫu nhiên rời rạc |
| `\StatCreateRaw` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatCreateRawMatrix` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatCreateRawRange` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatCreateRawRepeat` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatCreateRawUnsorted` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatCreateRelFreq` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatCreateRelFreqLists` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatCreateSeries` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatCreateSeriesLists` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatCumFreqAt` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatCumFreqOf` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatDebugDump` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatDecile` | `Dataset (Solve)` | thống kê mô tả / phân vị |
| `\StatDefineTheme` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatDelete` | `lõi` | lệnh chung tccore |
| `\StatDeleteMany` | `lõi` | lệnh chung tccore |
| `\StatDensityAt` | `Grouped` | dữ liệu ghép nhóm |
| `\StatDiscretize` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatExpandToRaw` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatExpectedCellAt` | `Contingency` | bảng chéo / 2 biến / hồi quy |
| `\StatExportBoxSummary` | `lõi/export` | hoãn tới R5 nếu cần |
| `\StatExportContingencyMatrix` | `Contingency` | bảng chéo / 2 biến / hồi quy |
| `\StatExportCoords` | `lõi/export` | hoãn tới R5 nếu cần |
| `\StatExportDelimited` | `lõi/export` | hoãn tới R5 nếu cần |
| `\StatExportForPlotEngine` | `lõi/export` | hoãn tới R5 nếu cần |
| `\StatExportFreqPolygon` | `lõi/export` | hoãn tới R5 nếu cần |
| `\StatExportHistRects` | `lõi/export` | hoãn tới R5 nếu cần |
| `\StatExportOgiveCoords` | `lõi/export` | hoãn tới R5 nếu cần |
| `\StatExportPieAngles` | `lõi/export` | hoãn tới R5 nếu cần |
| `\StatExportRegressionSegment` | `lõi/export` | hoãn tới R5 nếu cần |
| `\StatExportScatterCoords` | `lõi/export` | hoãn tới R5 nếu cần |
| `\StatExportStepCDF` | `lõi/export` | hoãn tới R5 nếu cần |
| `\StatExportSymbolicSteps` | `bỏ` | lời giải / phiên bản / đề thi |
| `\StatExportTickSpecs` | `lõi/export` | hoãn tới R5 nếu cần |
| `\StatExprMean` | `Dataset (Solve)` | thống kê mô tả / phân vị |
| `\StatExprMedian` | `Dataset (Solve)` | thống kê mô tả / phân vị |
| `\StatExprQuartile` | `Dataset (Solve)` | thống kê mô tả / phân vị |
| `\StatExprVarPop` | `Dataset (Solve)` | thống kê mô tả / phân vị |
| `\StatExtractAxis` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatExtractSeries` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatFilter` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatFreqAt` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatFreqOf` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatGet` | `lõi` | lệnh chung tccore |
| `\StatGetMeta` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatGetMetrics` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatGetRaw` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatGetType` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatGroupCount` | `Grouped` | dữ liệu ghép nhóm |
| `\StatGroupQuantiles` | `Grouped` | dữ liệu ghép nhóm |
| `\StatGroupRaw` | `Grouped` | dữ liệu ghép nhóm |
| `\StatGrowthAbs` | `Dataset (Solve)` | thống kê mô tả / phân vị |
| `\StatGrowthRate` | `Dataset (Solve)` | thống kê mô tả / phân vị |
| `\StatHasMetaF` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatHasMetaT` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatHasMetaTF` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatIfExistF` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatIfExistT` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatIfExistTF` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatIfTypeF` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatIfTypeT` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatIfTypeTF` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatInitEmpty` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatIsValidF` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatIsValidT` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatIsValidTF` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatLabelAt` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatListDatasets` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatLowerAt` | `Grouped` | dữ liệu ghép nhóm |
| `\StatMapBivariate` | `Contingency` | bảng chéo / 2 biến / hồi quy |
| `\StatMapCells` | `Contingency` | bảng chéo / 2 biến / hồi quy |
| `\StatMapHistRects` | `Dataset (Draw)` | dùng tc_draw_* |
| `\StatMapMultiSeries` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatMapPieSlices` | `Dataset (Draw)` | dùng tc_draw_* |
| `\StatMapRows` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatMapStepCDF` | `Dataset (Draw)` | dùng tc_draw_* |
| `\StatMarginalize` | `Contingency` | bảng chéo / 2 biến / hồi quy |
| `\StatMerge` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatModalClass` | `Grouped` | dữ liệu ghép nhóm |
| `\StatMode` | `Dataset (Solve)` | thống kê mô tả / phân vị |
| `\StatNormalizeWeights` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatOutlierBounds` | `Dataset (Solve)` | thống kê mô tả / phân vị |
| `\StatOutlierCount` | `Dataset (Solve)` | thống kê mô tả / phân vị |
| `\StatOutliers` | `Dataset (Solve)` | thống kê mô tả / phân vị |
| `\StatPercentAt` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatPercentile` | `Dataset (Solve)` | thống kê mô tả / phân vị |
| `\StatPlotCoords` | `Dataset (Draw)` | dùng tc_draw_* |
| `\StatPlotHistogram` | `Dataset (Draw)` | dùng tc_draw_* |
| `\StatPlotOgive` | `Dataset (Draw)` | dùng tc_draw_* |
| `\StatPlotPie` | `Dataset (Draw)` | dùng tc_draw_* |
| `\StatPlotScatter` | `Dataset (Draw)` | dùng tc_draw_* |
| `\StatPlotStepCDF` | `Dataset (Draw)` | dùng tc_draw_* |
| `\StatPredictY` | `Contingency` | bảng chéo / 2 biến / hồi quy |
| `\StatPrint` | `lõi` | lệnh chung tccore |
| `\StatProbBetween` | `RV` | biến ngẫu nhiên rời rạc |
| `\StatProbEq` | `RV` | biến ngẫu nhiên rời rạc |
| `\StatProbGe` | `RV` | biến ngẫu nhiên rời rạc |
| `\StatProbGt` | `RV` | biến ngẫu nhiên rời rạc |
| `\StatProbLe` | `RV` | biến ngẫu nhiên rời rạc |
| `\StatProbLt` | `RV` | biến ngẫu nhiên rời rạc |
| `\StatPurgePrefix` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatQuartile` | `Dataset (Solve)` | thống kê mô tả / phân vị |
| `\StatRebin` | `Grouped` | dữ liệu ghép nhóm |
| `\StatRebuildCache` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatRelFreqAt` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatRemoveMeta` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatRename` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatRequireVersion` | `bỏ` | lời giải / phiên bản / đề thi |
| `\StatResetAll` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatRowTotal` | `Contingency` | bảng chéo / 2 biến / hồi quy |
| `\StatSDX` | `Contingency` | bảng chéo / 2 biến / hồi quy |
| `\StatSDY` | `Contingency` | bảng chéo / 2 biến / hồi quy |
| `\StatScaleMinMax` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatScopeBegin` | `lõi` | lệnh chung tccore |
| `\StatScopeEnd` | `lõi` | lệnh chung tccore |
| `\StatSerialize` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatSetDefaultMeta` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatSetMeta` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatSetup` | `lõi` | lệnh chung tccore |
| `\StatSetupPop` | `lõi` | lệnh chung tccore |
| `\StatSetupPush` | `lõi` | lệnh chung tccore |
| `\StatSlice` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatSort` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatStandardize` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatTheme` | `lõi` | lệnh chung tccore |
| `\StatThemeStyle` | `lõi` | lệnh chung tccore |
| `\StatTopK` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatTransformLinear` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatTransformMap` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatTrimOutliers` | `Dataset (Solve)` | thống kê mô tả / phân vị |
| `\StatTrimPercent` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatTrimmedMean` | `Dataset (Solve)` | thống kê mô tả / phân vị |
| `\StatUpperAt` | `Grouped` | dữ liệu ghép nhóm |
| `\StatVal` | `lõi` | lệnh chung tccore |
| `\StatValAt` | `Dataset` | dữ liệu rời rạc & biến đổi |
| `\StatValStrict` | `lõi` | lệnh chung tccore |
| `\StatValidate` | `lõi` | quản lý đối tượng / theme chung tccore |
| `\StatVarX` | `Contingency` | bảng chéo / 2 biến / hồi quy |
| `\StatVarY` | `Contingency` | bảng chéo / 2 biến / hồi quy |
| `\StatVersion` | `bỏ` | lời giải / phiên bản / đề thi |
| `\StatVersionDate` | `bỏ` | lời giải / phiên bản / đề thi |
| `\StatZipBivariate` | `Contingency` | bảng chéo / 2 biến / hồi quy |
