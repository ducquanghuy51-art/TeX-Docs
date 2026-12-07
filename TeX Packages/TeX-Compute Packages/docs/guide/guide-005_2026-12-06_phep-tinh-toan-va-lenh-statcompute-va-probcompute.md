# Toàn tập Phép Tính toán & Danh mục Lệnh `StatCompute` (`faststats.sty`) và `ProbCompute` (`fastprob.sty`)

- **Ngày tạo:** `2026-12-06`
- **Nguồn dữ liệu:** Trích xuất trực tiếp từ `StatCompute/src/`, `ProbCompute/src/` và `TeXAtlas/src/data/libraries/{statCompute,probCompute}.ts`
- **Quy mô:** **`StatCompute` (206 lệnh / 10 nhóm)** + **`ProbCompute` (49 lệnh / 10 nhóm)** = **255 lệnh công khai**.

---

## Phần I — Bảng tra nhanh các Phép tính toán Nổi bật (Có thể bạn chưa biết)

### A. `StatCompute` (`faststats.sty` + `fastplots.sty`)

| Nhóm bài toán | Lệnh tiêu biểu | Khả năng nổi bật |
| :--- | :--- | :--- |
| **Khởi tạo dữ liệu rời rạc & kiểm đếm** | `\StatCreateRaw`, `\StatCreateFreq`, `\StatCreateFreqFromTally`, `\StatCreateRelFreq`, `\StatCreateCumFreq`, `\StatCreateVote` | Hỗ trợ dữ liệu thô, lặp `3*8`, bảng kiểm đếm gạch (`||`), tần số tương đối `%`, tích lũy, dữ liệu định danh/bầu chọn |
| **Dữ liệu ghép nhóm (Lớp ghép nhóm SGK mới)** | `\StatCreateGrouped`, `\StatCreateGroupedMidpoints`, `\StatCreateGroupedDensity`, `\StatGroupRaw`, `\StatGroupQuantiles` | Tự động gom dữ liệu thô thành lớp ghép nhóm, tính mật độ tần số, biên lớp, độ rộng lớp |
| **Biến đổi, chuẩn hóa & đại số dữ liệu** | `\StatTransformLinear`, `\StatStandardize`, `\StatScaleMinMax`, `\StatTrimOutliers`, `\StatConvolutionRV`, `\StatMerge` | Chuẩn hóa Z-score, Min-Max, lọc/cắt ngoại lai (IQR/Trim), gộp/nối chuỗi, **phép chập tổng 2 biến ngẫu nhiên** (`\StatConvolutionRV`) |
| **Thống kê mô tả, ngoại lai & phân vị** | `\StatTrimmedMean`, `\StatMode`, `\StatModalClass`, `\StatQuartile`, `\StatPercentile`, `\StatDecile`, `\StatOutliers`, `\StatCV` | Trung bình cắt, mốt/nhóm chứa mốt, tứ phân vị, bách phân vị, thập phân vị, phát hiện giá trị ngoại lai, hệ số biến thiên **CV** |
| **Biểu thức đại số từng bước (Sư phạm)** | `\StatExprMean`, `\StatExprVarPop`, `\StatExprMedian`, `\StatExprQuartile`, `\StatExportSymbolicSteps` | Sinh biểu thức công thức thế số cụ thể để in lời giải chi tiết |
| **Biến ngẫu nhiên & phân phối trong thống kê** | `\StatCreateRV`, `\StatCreateRVAutoLast`, `\StatCreateBinomial`, `\StatCreateHypergeometric`, `\StatProbBetween` | Tự điền xác suất còn thiếu (`?`), tính $P(X=k)$, $P(a \le X \le b)$, kỳ vọng, phương sai |
| **Tương quan, hồi quy 2 chiều, bảng chéo & chuỗi thời gian** | `\StatCreateBivariate`, `\StatVarX`, `\StatSDX`, `\StatPredictY`, `\StatCreateContingency`, `\StatExpectedCellAt`, `\StatGrowthAbs`, `\StatGrowthRate` | Hồi quy tuyến tính dự báo $\hat{y}$, bảng chéo Contingency kèm tần số kỳ vọng, tốc độ tăng trưởng chuỗi thời gian |
| **Xuất IR & vẽ biểu đồ `fastplots`** | `\StatPlotHistogram`, `\StatPlotOgive`, `\StatPlotPie`, `\StatPlotScatter`, `\StatPlotStepCDF`, `\StatExportForPlotEngine` | Histogram, Ogive, biểu đồ tròn, phân tán, Step-CDF, Box summary |

### B. `ProbCompute` (`fastprob.sty`)

| Nhóm bài toán | Lệnh tiêu biểu | Khả năng nổi bật |
| :--- | :--- | :--- |
| **Tổ hợp, chọn mẫu & bài toán hộp bi** | `\ProbCount`, `\ProbClassical`, `\ProbUrn` | Hoán vị, chỉnh hợp, tổ hợp, xác suất cổ điển, mô hình rút bi có/không hoàn lại (`\ProbUrn`) |
| **Khai triển Nhị thức Newton & Tam giác Pascal** | `\ProbNewton`, `\ProbPrintNewton`, `\ProbDrawPascal` | Khai triển tổng quát, tìm hệ số/số hạng chứa $x^k$, vẽ tam giác Pascal TikZ |
| **Biến cố & công thức Bao hàm – Loại trừ** | `\ProbEvents`, `\ProbEventQuery`, `\ProbIncExc` | Hợp/giao/bù biến cố, kiểm tra độc lập/xung khắc, công thức cộng mở rộng |
| **Bảng chéo 2×2, Cây xác suất, Xác suất toàn phần & Bayes** | `\ProbTable`, `\ProbTableToTree`, `\ProbTree`, `\ProbTotalProb`, `\ProbBayes`, `\ProbExplainBayes` | Chuyển đổi qua lại giữa bảng 2×2 và cây xác suất, tính $P(B)$ toàn phần, $P(A_i\mid B)$ và xuất lời giải Bayes tiếng Việt |
| **Phân phối xác suất rời rạc & biến đổi** | `\ProbBinomial`, `\ProbHypergeom`, `\ProbGeometric`, `\ProbPoisson`, `\ProbRV`, `\ProbRVTransform` | Nhị thức, Siêu bội, Hình học, Poisson, bảng phân bố tổng quát & biến đổi $Y = aX + b$ |
| **Đề thi THPT 2025+ & trực quan hóa** | `\ProbBuildTrueFalse`, `\ProbFormatShortAnswer`, `\ProbDrawVenn`, `\ProbDrawDistribution`, `\ProbDrawCDF` | Đúng/Sai 4 ý, OMR 4 ký tự, biểu đồ Venn, đồ thị PMF & hàm phân phối tích lũy CDF |

---

## Phần II — Danh mục Toàn bộ 10 Nhóm Lệnh Công khai của `StatCompute` (206 lệnh)

### 1. Cấu hình, Phiên bản & Phạm vi (9 lệnh)

- **\StatVersion** — `\StatVersion`: 0. Cấu hình, Phiên bản & Phạm vi (9 lệnh + 1 env)
- **\StatVersionDate** — `\StatVersionDate`: 0. Cấu hình, Phiên bản & Phạm vi (9 lệnh + 1 env)
- **\StatRequireVersion** — `\StatRequireVersion{<id/arg>}`: 0. Cấu hình, Phiên bản & Phạm vi (9 lệnh + 1 env)
- **\StatSetup** — `\StatSetup{<id/arg>}`: 0. Cấu hình, Phiên bản & Phạm vi (9 lệnh + 1 env)
- **\StatSetupPush** — `\StatSetupPush`: 0. Cấu hình, Phiên bản & Phạm vi (9 lệnh + 1 env)
- **\StatSetupPop** — `\StatSetupPop`: 0. Cấu hình, Phiên bản & Phạm vi (9 lệnh + 1 env)
- **\StatClearWorkspace** — `\StatClearWorkspace`: 0. Cấu hình, Phiên bản & Phạm vi (9 lệnh + 1 env)
- **\StatScopeBegin** — `\StatScopeBegin`: 0. Cấu hình, Phiên bản & Phạm vi (9 lệnh + 1 env)
- **\StatScopeEnd** — `\StatScopeEnd`: 0. Cấu hình, Phiên bản & Phạm vi (9 lệnh + 1 env)

### 2. Khởi tạo Dữ liệu Rời rạc & Định danh (20 lệnh)

- **\StatCreateRaw** — `\StatCreateRaw{<id/arg>}`: M1.1 Rời rạc & Định danh (17 lệnh + 4 alias)
- **\StatCreateRawUnsorted** — `\StatCreateRawUnsorted{<id/arg>}`: M1.1 Rời rạc & Định danh (17 lệnh + 4 alias)
- **\StatCreateRawRepeat** — `\StatCreateRawRepeat{<id/arg>}`: M1.1 Rời rạc & Định danh (17 lệnh + 4 alias)
- **\StatCreateRepeat** — `\StatCreateRepeat{<id/arg>}`: M1.1 Rời rạc & Định danh (17 lệnh + 4 alias)
- **\StatCreateRawRange** — `\StatCreateRawRange{<id/arg>}`: M1.1 Rời rạc & Định danh (17 lệnh + 4 alias)
- **\StatCreateRange** — `\StatCreateRange{<id/arg>}`: M1.1 Rời rạc & Định danh (17 lệnh + 4 alias)
- **\StatCreateRawMatrix** — `\StatCreateRawMatrix{<id/arg>}`: M1.1 Rời rạc & Định danh (17 lệnh + 4 alias)
- **\StatCreateFreq** — `\StatCreateFreq{<id/arg>}`: M1.1 Rời rạc & Định danh (17 lệnh + 4 alias)
- **\StatCreateFreqLists** — `\StatCreateFreqLists{<id/arg>}`: M1.1 Rời rạc & Định danh (17 lệnh + 4 alias)
- **\StatCreateFreqTable** — `\StatCreateFreqTable{<id/arg>}`: M1.1 Rời rạc & Định danh (17 lệnh + 4 alias)
- **\StatCreateFreqFromTally** — `\StatCreateFreqFromTally{<id/arg>}`: M1.1 Rời rạc & Định danh (17 lệnh + 4 alias)
- **\StatCreateTally** — `\StatCreateTally{<id/arg>}`: M1.1 Rời rạc & Định danh (17 lệnh + 4 alias)
- **\StatCreateRelFreq** — `\StatCreateRelFreq{<id/arg>}`: M1.1 Rời rạc & Định danh (17 lệnh + 4 alias)
- **\StatCreateRelFreqLists** — `\StatCreateRelFreqLists{<id/arg>}`: M1.1 Rời rạc & Định danh (17 lệnh + 4 alias)
- **\StatCreateCumFreq** — `\StatCreateCumFreq{<id/arg>}`: M1.1 Rời rạc & Định danh (17 lệnh + 4 alias)
- **\StatCreateCumRelFreq** — `\StatCreateCumRelFreq{<id/arg>}`: M1.1 Rời rạc & Định danh (17 lệnh + 4 alias)
- **\StatCreateCategorical** — `\StatCreateCategorical{<id/arg>}`: M1.1 Rời rạc & Định danh (17 lệnh + 4 alias)
- **\StatCreateCategoricalLists** — `\StatCreateCategoricalLists{<id/arg>}`: M1.1 Rời rạc & Định danh (17 lệnh + 4 alias)
- **\StatCreateCategoricalRaw** — `\StatCreateCategoricalRaw{<id/arg>}`: M1.1 Rời rạc & Định danh (17 lệnh + 4 alias)
- **\StatCreateVote** — `\StatCreateVote{<id/arg>}`: M1.1 Rời rạc & Định danh (17 lệnh + 4 alias)

### 3. Khởi tạo Dữ liệu Ghép nhóm (15 lệnh)

- **\StatCreateGrouped** — `\StatCreateGrouped{<id/arg>}`: M1.2 Ghép nhóm (15 lệnh)
- **\StatCreateGroupedLists** — `\StatCreateGroupedLists{<id/arg>}`: M1.2 Ghép nhóm (15 lệnh)
- **\StatCreateGroupedTable** — `\StatCreateGroupedTable{<id/arg>}`: M1.2 Ghép nhóm (15 lệnh)
- **\StatCreateGroupedMidpoints** — `\StatCreateGroupedMidpoints{<id/arg>}`: M1.2 Ghép nhóm (15 lệnh)
- **\StatCreateGroupedMidpointsLists** — `\StatCreateGroupedMidpointsLists{<id/arg>}`: M1.2 Ghép nhóm (15 lệnh)
- **\StatCreateGroupedUniform** — `\StatCreateGroupedUniform{<id/arg>}`: M1.2 Ghép nhóm (15 lệnh)
- **\StatCreateGroupedBounds** — `\StatCreateGroupedBounds{<id/arg>}`: M1.2 Ghép nhóm (15 lệnh)
- **\StatCreateGroupedFromDiscreteBins** — `\StatCreateGroupedFromDiscreteBins{<id/arg>}`: M1.2 Ghép nhóm (15 lệnh)
- **\StatCreateGroupedRelFreq** — `\StatCreateGroupedRelFreq{<id/arg>}`: M1.2 Ghép nhóm (15 lệnh)
- **\StatCreateGroupedRelFreqLists** — `\StatCreateGroupedRelFreqLists{<id/arg>}`: M1.2 Ghép nhóm (15 lệnh)
- **\StatCreateGroupedCumFreq** — `\StatCreateGroupedCumFreq{<id/arg>}`: M1.2 Ghép nhóm (15 lệnh)
- **\StatCreateGroupedCumFreqUpper** — `\StatCreateGroupedCumFreqUpper{<id/arg>}`: M1.2 Ghép nhóm (15 lệnh)
- **\StatCreateGroupedDensity** — `\StatCreateGroupedDensity{<id/arg>}`: M1.2 Ghép nhóm (15 lệnh)
- **\StatGroupRaw** — `\StatGroupRaw{<id/arg>}`: M1.2 Ghép nhóm (15 lệnh)
- **\StatGroupQuantiles** — `\StatGroupQuantiles{<id/arg>}`: M1.2 Ghép nhóm (15 lệnh)

### 4. Biến Ngẫu nhiên, Chuỗi Thời gian & Đa chiều (17 lệnh)

- **\StatCreateRV** — `\StatCreateRV{<id/arg>}`: M1.3 BNN, Chuỗi & Đa chiều (17 lệnh)
- **\StatCreateRVLists** — `\StatCreateRVLists{<id/arg>}`: M1.3 BNN, Chuỗi & Đa chiều (17 lệnh)
- **\StatCreateRVTable** — `\StatCreateRVTable{<id/arg>}`: M1.3 BNN, Chuỗi & Đa chiều (17 lệnh)
- **\StatCreateRVAutoLast** — `\StatCreateRVAutoLast{<id/arg>}`: M1.3 BNN, Chuỗi & Đa chiều (17 lệnh)
- **\StatCreateRVCumDist** — `\StatCreateRVCumDist{<id/arg>}`: M1.3 BNN, Chuỗi & Đa chiều (17 lệnh)
- **\StatCreateBinomial** — `\StatCreateBinomial{<id/arg>}`: M1.3 BNN, Chuỗi & Đa chiều (17 lệnh)
- **\StatCreateBernoulli** — `\StatCreateBernoulli{<id/arg>}`: M1.3 BNN, Chuỗi & Đa chiều (17 lệnh)
- **\StatCreateHypergeometric** — `\StatCreateHypergeometric{<id/arg>}`: M1.3 BNN, Chuỗi & Đa chiều (17 lệnh)
- **\StatCreateDiscreteUniform** — `\StatCreateDiscreteUniform{<id/arg>}`: M1.3 BNN, Chuỗi & Đa chiều (17 lệnh)
- **\StatCreateGeometricTruncated** — `\StatCreateGeometricTruncated{<id/arg>}`: M1.3 BNN, Chuỗi & Đa chiều (17 lệnh)
- **\StatCreateSeries** — `\StatCreateSeries{<id/arg>}`: M1.3 BNN, Chuỗi & Đa chiều (17 lệnh)
- **\StatCreateSeriesLists** — `\StatCreateSeriesLists{<id/arg>}`: M1.3 BNN, Chuỗi & Đa chiều (17 lệnh)
- **\StatCreateMultiSeries** — `\StatCreateMultiSeries{<id/arg>}`: M1.3 BNN, Chuỗi & Đa chiều (17 lệnh)
- **\StatCreateBivariate** — `\StatCreateBivariate{<id/arg>}`: M1.3 BNN, Chuỗi & Đa chiều (17 lệnh)
- **\StatCreateBivariateLists** — `\StatCreateBivariateLists{<id/arg>}`: M1.3 BNN, Chuỗi & Đa chiều (17 lệnh)
- **\StatCreateBivariateWeighted** — `\StatCreateBivariateWeighted{<id/arg>}`: M1.3 BNN, Chuỗi & Đa chiều (17 lệnh)
- **\StatCreateContingency** — `\StatCreateContingency{<id/arg>}`: M1.3 BNN, Chuỗi & Đa chiều (17 lệnh)

### 5. Biến đổi, Lọc, Gộp & Đại số Dữ liệu (24 lệnh)

- **\StatTransformLinear** — `\StatTransformLinear{<id/arg>}`: M1.4 Biến đổi & Đại số (24 lệnh)
- **\StatStandardize** — `\StatStandardize{<id/arg>}`: M1.4 Biến đổi & Đại số (24 lệnh)
- **\StatCenter** — `\StatCenter{<id/arg>}`: M1.4 Biến đổi & Đại số (24 lệnh)
- **\StatScaleMinMax** — `\StatScaleMinMax{<id/arg>}`: M1.4 Biến đổi & Đại số (24 lệnh)
- **\StatTransformMap** — `\StatTransformMap{<id/arg>}`: M1.4 Biến đổi & Đại số (24 lệnh)
- **\StatNormalizeWeights** — `\StatNormalizeWeights{<id/arg>}`: M1.4 Biến đổi & Đại số (24 lệnh)
- **\StatFilter** — `\StatFilter{<id/arg>}`: M1.4 Biến đổi & Đại số (24 lệnh)
- **\StatTrimOutliers** — `\StatTrimOutliers{<id/arg>}`: M1.4 Biến đổi & Đại số (24 lệnh)
- **\StatTrimPercent** — `\StatTrimPercent{<id/arg>}`: M1.4 Biến đổi & Đại số (24 lệnh)
- **\StatSlice** — `\StatSlice{<id/arg>}`: M1.4 Biến đổi & Đại số (24 lệnh)
- **\StatTopK** — `\StatTopK{<id/arg>}`: M1.4 Biến đổi & Đại số (24 lệnh)
- **\StatMerge** — `\StatMerge{<id/arg>}`: M1.4 Biến đổi & Đại số (24 lệnh)
- **\StatAppend** — `\StatAppend{<id/arg>}`: M1.4 Biến đổi & Đại số (24 lệnh)
- **\StatConcatSeries** — `\StatConcatSeries{<id/arg>}`: M1.4 Biến đổi & Đại số (24 lệnh)
- **\StatZipBivariate** — `\StatZipBivariate{<id/arg>}`: M1.4 Biến đổi & Đại số (24 lệnh)
- **\StatConvolutionRV** — `\StatConvolutionRV{<id/arg>}`: M1.4 Biến đổi & Đại số (24 lệnh)
- **\StatRebin** — `\StatRebin{<id/arg>}`: M1.4 Biến đổi & Đại số (24 lệnh)
- **\StatDiscretize** — `\StatDiscretize{<id/arg>}`: M1.4 Biến đổi & Đại số (24 lệnh)
- **\StatExpandToRaw** — `\StatExpandToRaw{<id/arg>}`: M1.4 Biến đổi & Đại số (24 lệnh)
- **\StatSort** — `\StatSort{<id/arg>}`: M1.4 Biến đổi & Đại số (24 lệnh)
- **\StatExtractAxis** — `\StatExtractAxis{<id/arg>}`: M1.4 Biến đổi & Đại số (24 lệnh)
- **\StatExtractSeries** — `\StatExtractSeries{<id/arg>}`: M1.4 Biến đổi & Đại số (24 lệnh)
- **\StatMarginalize** — `\StatMarginalize{<id/arg>}`: M1.4 Biến đổi & Đại số (24 lệnh)
- **\StatConditionalSlice** — `\StatConditionalSlice{<id/arg>}`: M1.4 Biến đổi & Đại số (24 lệnh)

### 6. Vòng đời Dataset, Siêu dữ liệu & Kiểm định (35 lệnh)

- **\StatInitEmpty** — `\StatInitEmpty{<id/arg>}`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)
- **\StatSetMeta** — `\StatSetMeta{<id/arg>}`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)
- **\StatConfig** — `\StatConfig{<id/arg>}`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)
- **\StatSetDefaultMeta** — `\StatSetDefaultMeta{<id/arg>}`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)
- **\StatGetMeta** — `\StatGetMeta{<id/arg>}`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)
- **\StatHasMetaTF** — `\StatHasMetaTF{<id/arg>}{<arg2>}{<arg3>}`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)
- **\StatHasMetaT** — `\StatHasMetaT{<id/arg>}{<arg2>}`: Lệnh công khai thuộc src/faststats-m1-lifecycle.code.tex (faststats.sty).
- **\StatHasMetaF** — `\StatHasMetaF{<id/arg>}{<arg2>}`: Kiểm tra khóa meta tồn tại
- **\StatRemoveMeta** — `\StatRemoveMeta{<id/arg>}`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)
- **\StatCopyMeta** — `\StatCopyMeta{<id/arg>}`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)
- **\StatClone** — `\StatClone{<id/arg>}`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)
- **\StatRename** — `\StatRename{<id/arg>}`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)
- **\StatDelete** — `\StatDelete{<id/arg>}`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)
- **\StatDeleteMany** — `\StatDeleteMany{<id/arg>}`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)
- **\StatPurgePrefix** — `\StatPurgePrefix{<id/arg>}`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)
- **\StatResetAll** — `\StatResetAll`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)
- **\StatIfExistTF** — `\StatIfExistTF{<id/arg>}{<arg2>}{<arg3>}`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)
- **\StatIfExistT** — `\StatIfExistT{<id/arg>}{<arg2>}`: Lệnh công khai thuộc src/faststats-m1-lifecycle.code.tex (faststats.sty).
- **\StatIfExistF** — `\StatIfExistF{<id/arg>}{<arg2>}`: Kiểm tra dataset tồn tại
- **\StatGetType** — `\StatGetType{<id/arg>}`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)
- **\StatIfTypeTF** — `\StatIfTypeTF{<id/arg>}{<arg2>}{<arg3>}`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)
- **\StatIfTypeT** — `\StatIfTypeT{<id/arg>}{<arg2>}`: Lệnh công khai thuộc src/faststats-m1-lifecycle.code.tex (faststats.sty).
- **\StatIfTypeF** — `\StatIfTypeF{<id/arg>}{<arg2>}`: Kiểm tra kiểu dữ liệu
- **\StatListDatasets** — `\StatListDatasets`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)
- **\StatCountDatasets** — `\StatCountDatasets`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)
- **\StatValidate** — `\StatValidate{<id/arg>}`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)
- **\StatIsValidTF** — `\StatIsValidTF{<id/arg>}{<arg2>}{<arg3>}`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)
- **\StatIsValidT** — `\StatIsValidT{<id/arg>}{<arg2>}`: Lệnh công khai thuộc src/faststats-m1-lifecycle.code.tex (faststats.sty).
- **\StatIsValidF** — `\StatIsValidF{<id/arg>}{<arg2>}`: Kiểm tra hợp lệ / tương thích phép toán (merge, zip, conv, bivariate)
- **\StatAssertCompatibleTF** — `\StatAssertCompatibleTF{<id/arg>}{<arg2>}{<arg3>}`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)
- **\StatAssertCompatibleT** — `\StatAssertCompatibleT{<id/arg>}{<arg2>}`: Lệnh công khai thuộc src/faststats-m1-lifecycle.code.tex (faststats.sty).
- **\StatAssertCompatibleF** — `\StatAssertCompatibleF{<id/arg>}{<arg2>}`: Kiểm tra hợp lệ / tương thích phép toán (merge, zip, conv, bivariate)
- **\StatRebuildCache** — `\StatRebuildCache{<id/arg>}`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)
- **\StatDebugDump** — `\StatDebugDump{<id/arg>}`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)
- **\StatSerialize** — `\StatSerialize{<id/arg>}`: M1.5 Vòng đời & Registry (15 + 1 alias + 7 nhóm kiểm định)

### 7. Thống kê Mô tả, Xác suất & Hồi quy (47 lệnh)

- **\StatGroupCount** — `\StatGroupCount{<id/arg>}`: M2.1 Kích thước & Phần tử (14 lệnh)
- **\StatValAt** — `\StatValAt{<id/arg>}`: M2.1 Kích thước & Phần tử (14 lệnh)
- **\StatLabelAt** — `\StatLabelAt{<id/arg>}`: M2.1 Kích thước & Phần tử (14 lệnh)
- **\StatFreqAt** — `\StatFreqAt{<id/arg>}`: M2.1 Kích thước & Phần tử (14 lệnh)
- **\StatRelFreqAt** — `\StatRelFreqAt{<id/arg>}`: M2.1 Kích thước & Phần tử (14 lệnh)
- **\StatPercentAt** — `\StatPercentAt{<id/arg>}`: M2.1 Kích thước & Phần tử (14 lệnh)
- **\StatCumFreqAt** — `\StatCumFreqAt{<id/arg>}`: M2.1 Kích thước & Phần tử (14 lệnh)
- **\StatFreqOf** — `\StatFreqOf{<id/arg>}`: M2.1 Kích thước & Phần tử (14 lệnh)
- **\StatCumFreqOf** — `\StatCumFreqOf{<id/arg>}`: M2.1 Kích thước & Phần tử (14 lệnh)
- **\StatLowerAt** — `\StatLowerAt{<id/arg>}`: M2.1 Kích thước & Phần tử (14 lệnh)
- **\StatUpperAt** — `\StatUpperAt{<id/arg>}`: M2.1 Kích thước & Phần tử (14 lệnh)
- **\StatBinWidthAt** — `\StatBinWidthAt{<id/arg>}`: M2.1 Kích thước & Phần tử (14 lệnh)
- **\StatDensityAt** — `\StatDensityAt{<id/arg>}`: M2.1 Kích thước & Phần tử (14 lệnh)
- **\StatTrimmedMean** — `\StatTrimmedMean{<id/arg>}`: M2.2 Xu hướng Trung tâm & Vị trí (12 lệnh)
- **\StatMode** — `\StatMode{<id/arg>}`: M2.2 Xu hướng Trung tâm & Vị trí (12 lệnh)
- **\StatModalClass** — `\StatModalClass{<id/arg>}`: M2.2 Xu hướng Trung tâm & Vị trí (12 lệnh)
- **\StatQuartile** — `\StatQuartile{<id/arg>}`: M2.2 Xu hướng Trung tâm & Vị trí (12 lệnh)
- **\StatPercentile** — `\StatPercentile{<id/arg>}`: M2.2 Xu hướng Trung tâm & Vị trí (12 lệnh)
- **\StatDecile** — `\StatDecile{<id/arg>}`: M2.2 Xu hướng Trung tâm & Vị trí (12 lệnh)
- **\StatOutlierBounds** — `\StatOutlierBounds{<id/arg>}`: M2.3 Phân tán, Ngoại lai & Hình dạng (22 lệnh)
- **\StatOutliers** — `\StatOutliers{<id/arg>}`: M2.3 Phân tán, Ngoại lai & Hình dạng (22 lệnh)
- **\StatOutlierCount** — `\StatOutlierCount{<id/arg>}`: M2.3 Phân tán, Ngoại lai & Hình dạng (22 lệnh)
- **\StatCV** — `\StatCV{<id/arg>}`: M2.3 Phân tán, Ngoại lai & Hình dạng (22 lệnh)
- **\StatGetRaw** — `\StatGetRaw{<id/arg>}`: M2.2 Xu hướng Trung tâm & Vị trí (12 lệnh)
- **\StatGetMetrics** — `\StatGetMetrics{<id/arg>}`: M2.7 Lô, Biểu thức, Symbolic & Access (10 lệnh)
- **\StatExprMean** — `\StatExprMean{<id/arg>}`: M2.7 Lô, Biểu thức, Symbolic & Access (10 lệnh)
- **\StatExprVarPop** — `\StatExprVarPop{<id/arg>}`: M2.7 Lô, Biểu thức, Symbolic & Access (10 lệnh)
- **\StatExprMedian** — `\StatExprMedian{<id/arg>}`: M2.7 Lô, Biểu thức, Symbolic & Access (10 lệnh)
- **\StatExprQuartile** — `\StatExprQuartile{<id/arg>}`: M2.7 Lô, Biểu thức, Symbolic & Access (10 lệnh)
- **\StatExportSymbolicSteps** — `\StatExportSymbolicSteps{<id/arg>}`: M2.7 Lô, Biểu thức, Symbolic & Access (10 lệnh)
- **\StatProbEq** — `\StatProbEq{<id/arg>}`: M2.4 Xác suất BNN rv (9 lệnh)
- **\StatProbLe** — `\StatProbLe{<id/arg>}`: M2.4 Xác suất BNN rv (9 lệnh)
- **\StatProbLt** — `\StatProbLt{<id/arg>}`: M2.4 Xác suất BNN rv (9 lệnh)
- **\StatProbGe** — `\StatProbGe{<id/arg>}`: M2.4 Xác suất BNN rv (9 lệnh)
- **\StatProbGt** — `\StatProbGt{<id/arg>}`: M2.4 Xác suất BNN rv (9 lệnh)
- **\StatProbBetween** — `\StatProbBetween{<id/arg>}`: M2.4 Xác suất BNN rv (9 lệnh)
- **\StatVarX** — `\StatVarX{<id/arg>}`: M2.5 Tương quan & Hồi quy (13 lệnh)
- **\StatVarY** — `\StatVarY{<id/arg>}`: M2.5 Tương quan & Hồi quy (13 lệnh)
- **\StatSDX** — `\StatSDX{<id/arg>}`: M2.5 Tương quan & Hồi quy (13 lệnh)
- **\StatSDY** — `\StatSDY{<id/arg>}`: M2.5 Tương quan & Hồi quy (13 lệnh)
- **\StatPredictY** — `\StatPredictY{<id/arg>}`: M2.5 Tương quan & Hồi quy (13 lệnh)
- **\StatRowTotal** — `\StatRowTotal{<id/arg>}`: M2.6 Bảng chéo & Chuỗi Thời gian (9 lệnh)
- **\StatColTotal** — `\StatColTotal{<id/arg>}`: M2.6 Bảng chéo & Chuỗi Thời gian (9 lệnh)
- **\StatCellAt** — `\StatCellAt{<id/arg>}`: M2.6 Bảng chéo & Chuỗi Thời gian (9 lệnh)
- **\StatExpectedCellAt** — `\StatExpectedCellAt{<id/arg>}`: M2.6 Bảng chéo & Chuỗi Thời gian (9 lệnh)
- **\StatGrowthAbs** — `\StatGrowthAbs{<id/arg>}`: M2.6 Bảng chéo & Chuỗi Thời gian (9 lệnh)
- **\StatGrowthRate** — `\StatGrowthRate{<id/arg>}`: M2.6 Bảng chéo & Chuỗi Thời gian (9 lệnh)

### 8. Truy xuất Giá trị, Bộ lặp & Xuất IR (21 lệnh)

- **\StatVal** — `\StatVal{<id/arg>}`: M2.7 Lô, Biểu thức, Symbolic & Access (10 lệnh)
- **\StatValStrict** — `\StatValStrict{<id/arg>}`: M2.7 Lô, Biểu thức, Symbolic & Access (10 lệnh)
- **\StatPrint** — `\StatPrint`: M2.7 Lô, Biểu thức, Symbolic & Access (10 lệnh)
- **\StatGet** — `\StatGet`: M2.7 Lô, Biểu thức, Symbolic & Access (10 lệnh)
- **\StatMapRows** — `\StatMapRows{<id/arg>}{<arg2>}`: M2.8 Bộ lặp Cấu trúc (4 lệnh)
- **\StatMapCells** — `\StatMapCells{<id/arg>}{<arg2>}`: M2.8 Bộ lặp Cấu trúc (4 lệnh)
- **\StatMapMultiSeries** — `\StatMapMultiSeries{<id/arg>}{<arg2>}`: M2.8 Bộ lặp Cấu trúc (4 lệnh)
- **\StatMapBivariate** — `\StatMapBivariate{<id/arg>}{<arg2>}`: M2.8 Bộ lặp Cấu trúc (4 lệnh)
- **\StatExportCoords** — `\StatExportCoords{<id/arg>}`: M2.9 Xuất IR Trung gian (13 lệnh)
- **\StatExportHistRects** — `\StatExportHistRects{<id/arg>}`: M2.9 Xuất IR Trung gian (13 lệnh)
- **\StatExportOgiveCoords** — `\StatExportOgiveCoords{<id/arg>}`: M2.9 Xuất IR Trung gian (13 lệnh)
- **\StatExportFreqPolygon** — `\StatExportFreqPolygon{<id/arg>}`: M2.9 Xuất IR Trung gian (13 lệnh)
- **\StatExportStepCDF** — `\StatExportStepCDF{<id/arg>}`: M2.9 Xuất IR Trung gian (13 lệnh)
- **\StatExportBoxSummary** — `\StatExportBoxSummary{<id/arg>}`: M2.9 Xuất IR Trung gian (13 lệnh)
- **\StatExportPieAngles** — `\StatExportPieAngles{<id/arg>}`: M2.9 Xuất IR Trung gian (13 lệnh)
- **\StatExportScatterCoords** — `\StatExportScatterCoords{<id/arg>}`: M2.9 Xuất IR Trung gian (13 lệnh)
- **\StatExportRegressionSegment** — `\StatExportRegressionSegment{<id/arg>}`: M2.9 Xuất IR Trung gian (13 lệnh)
- **\StatExportDelimited** — `\StatExportDelimited{<id/arg>}`: M2.9 Xuất IR Trung gian (13 lệnh)
- **\StatExportContingencyMatrix** — `\StatExportContingencyMatrix{<id/arg>}`: M2.9 Xuất IR Trung gian (13 lệnh)
- **\StatExportTickSpecs** — `\StatExportTickSpecs{<id/arg>}`: M2.9 Xuất IR Trung gian (13 lệnh)
- **\StatExportForPlotEngine** — `\StatExportForPlotEngine{<id/arg>}`: M2.9 Xuất IR Trung gian (13 lệnh)

### 9. Vẽ Biểu đồ Thống kê (fastplots) (15 lệnh)

- **\StatPlotHistogram** — `\StatPlotHistogram`: Đồ họa fastplots.sty (11 lệnh)
- **\StatPlotOgive** — `\StatPlotOgive`: Đồ họa fastplots.sty (11 lệnh)
- **\StatPlotPie** — `\StatPlotPie`: Đồ họa fastplots.sty (11 lệnh)
- **\StatPlotScatter** — `\StatPlotScatter`: Đồ họa fastplots.sty (11 lệnh)
- **\StatPlotStepCDF** — `\StatPlotStepCDF`: Đồ họa fastplots.sty (11 lệnh)
- **\StatPlotCoords** — `\StatPlotCoords`: Đồ họa fastplots.sty (11 lệnh)
- **\StatMapHistRects** — `\StatMapHistRects{<id/arg>}{<arg2>}`: Đồ họa fastplots.sty (11 lệnh)
- **\StatMapPieSlices** — `\StatMapPieSlices{<id/arg>}{<arg2>}`: Đồ họa fastplots.sty (11 lệnh)
- **\StatMapStepCDF** — `\StatMapStepCDF{<id/arg>}{<arg2>}`: Đồ họa fastplots.sty (11 lệnh)
- **\StatDrawHistogram** — `\StatDrawHistogram`: Vẽ biểu đồ
- **\StatDrawOgive** — `\StatDrawOgive`: Vẽ biểu đồ
- **\StatDrawPie** — `\StatDrawPie`: Vẽ biểu đồ
- **\StatDrawScatter** — `\StatDrawScatter`: Vẽ biểu đồ
- **\StatDrawStepCDF** — `\StatDrawStepCDF`: Vẽ biểu đồ
- **\StatDrawCoords** — `\StatDrawCoords`: Vẽ biểu đồ

### 10. Hệ thống Theme (3 lệnh)

- **\StatTheme** — `\StatTheme*{<id/arg>}`: Đồ họa fastplots.sty (11 lệnh)
- **\StatDefineTheme** — `\StatDefineTheme{<id/arg>}`: Đồ họa fastplots.sty (11 lệnh)
- **\StatThemeStyle** — `\StatThemeStyle{<id/arg>}`: Đồ họa fastplots.sty (11 lệnh)

---

## Phần III — Danh mục Toàn bộ 10 Nhóm Lệnh Công khai của `ProbCompute` (49 lệnh)

### 1. Cấu hình, Phiên bản & Phạm vi (9 lệnh)

- **\ProbVersion** — `\ProbVersion`: Trả về chuỗi phiên bản gói hiện tại (2.0.0)
- **\ProbVersionDate** — `\ProbVersionDate`: Trả về ngày phát hành phiên bản gói (2026-11-20)
- **\ProbRequireVersion** — `\ProbRequireVersion{<id/arg>}`: Kiểm tra phiên bản tối thiểu yêu cầu (version-too-old)
  - *Tham số:* `{<id/arg>}`
- **\ProbSetup** — `\ProbSetup{<id/arg>}`: Cấu hình tập trung (on-error, locale, strict)
  - *Tham số:* `{<id/arg>}`
- **\ProbSetupPush** — `\ProbSetupPush`: Lưu snapshot cấu hình \ProbSetup vào ngăn xếp
- **\ProbSetupPop** — `\ProbSetupPop`: Khôi phục cấu hình \ProbSetup từ đỉnh ngăn xếp
- **\ProbClearWorkspace** — `\ProbClearWorkspace`: Xóa toàn bộ đối tượng đã đăng ký trong workspace hiện tại
- **\ProbScopeBegin** — `\ProbScopeBegin`: Đánh dấu mốc bắt đầu phạm vi đối tượng cục bộ
- **\ProbScopeEnd** — `\ProbScopeEnd`: Thu hồi các đối tượng tạo từ \ProbScopeBegin (và hỗ trợ môi trường ProbScope)

### 2. Tổ hợp, Xác suất Cổ điển & Nhị thức Newton (4 lệnh)

- **\ProbCount** — `\ProbCount{<id/arg>}`: Giai thừa, chỉnh hợp, tổ hợp, lặp, hoán vị lặp, mất thứ tự, Stirling loại 2, Catalan
  - *Tham số:* `{<id/arg>}`
- **\ProbClassical** — `\ProbClassical{<id/arg>}`: Xác suất cổ điển $P(A) = n(A)/n(\Omega)$ và biến cố đối
  - *Tham số:* `{<id/arg>}`
- **\ProbNewton** — `\ProbNewton{<id/arg>}`: Khai triển nhị thức Newton $(a + b)^n$, số hạng tổng quát, hệ số theo lũy thừa, hệ số lớn nhất
  - *Tham số:* `{<id/arg>}`
- **\ProbUrn** — `\ProbUrn{<id/arg>}`: Bài toán hộp bi (hoàn lại / không hoàn lại, có / không thứ tự)
  - *Tham số:* `{<id/arg>}`

### 3. Biến cố, Bao hàm–Loại trừ & Không gian mẫu (3 lệnh)

- **\ProbEvents** — `\ProbEvents{<id/arg>}`: Hệ 2–3 biến cố, xác suất hợp/giao/điều kiện, kiểm tra độc lập & xung khắc
  - *Tham số:* `{<id/arg>}`
- **\ProbEventQuery** — `\ProbEventQuery{<id/arg>}`: Truy vấn biểu thức biến cố và xác suất có điều kiện từ đối tượng \ProbEvents
  - *Tham số:* `{<id/arg>}`
- **\ProbIncExc** — `\ProbIncExc{<id/arg>}`: Nguyên lý bao hàm–loại trừ cho nhiều tập hợp
  - *Tham số:* `{<id/arg>}`

### 4. Cây Xác suất, Bảng Chéo & Công thức Bayes (5 lệnh)

- **\ProbTable** — `\ProbTable{<id/arg>}`: Bảng thống kê chéo $r \times c$ từ số đếm (counts) hoặc xác suất (probs)
  - *Tham số:* `{<id/arg>}`
- **\ProbTableToTree** — `\ProbTableToTree{<id/arg>}`: Chuyển đổi bảng chéo sang đối tượng cây xác suất theo thứ tự tầng
  - *Tham số:* `{<id/arg>}`
- **\ProbBayes** — `\ProbBayes{<id/arg>}`: Tính xác suất hậu nghiệm Bayes & nghịch đảo bảng/cây
  - *Tham số:* `{<id/arg>}`
- **\ProbTree** — `\ProbTree{<id/arg>}`: Khai báo sơ đồ cây xác suất đa tầng (hỗ trợ auto tính phần bù)
  - *Tham số:* `{<id/arg>}`
- **\ProbTotalProb** — `\ProbTotalProb{<id/arg>}`: Tính xác suất toàn phần $P(B)$ từ cây \ProbTree
  - *Tham số:* `{<id/arg>}`

### 5. Biến Ngẫu nhiên & Phân bố Xác suất (6 lệnh)

- **\ProbBinomial** — `\ProbBinomial{<id/arg>}`: Phân bố nhị thức $B(n, p)$
  - *Tham số:* `{<id/arg>}`
- **\ProbHypergeom** — `\ProbHypergeom{<id/arg>}`: Phân bố siêu bội $H(N, K, n)$
  - *Tham số:* `{<id/arg>}`
- **\ProbGeometric** — `\ProbGeometric{<id/arg>}`: Phân bố hình học $G(p)$ (cắt ngưỡng max-k)
  - *Tham số:* `{<id/arg>}`
- **\ProbPoisson** — `\ProbPoisson{<id/arg>}`: Phân bố Poisson $\text{Pois}(\lambda)$ (cắt ngưỡng max-k, độ chính xác precision)
  - *Tham số:* `{<id/arg>}`
- **\ProbRVTransform** — `\ProbRVTransform{<id/arg>}`: Biến đổi tuyến tính $aX+b$, tổng 2 biến ngẫu nhiên độc lập, cận Markov & Chebyshev
  - *Tham số:* `{<id/arg>}`
- **\ProbRV** — `\ProbRV{<id/arg>}`: Khai báo biến ngẫu nhiên rời rạc hữu hạn (tính $E(X), E(X^2), V(X), \sigma(X)$, mode, median)
  - *Tham số:* `{<id/arg>}`

### 6. Truy xuất Giá trị & Biến (4 lệnh)

- **\ProbVal** — `\ProbVal{<id/arg>}`: Truy xuất dot-notation (\ProbVal, \ProbGet, \ProbPrint)
  - *Tham số:* `{<id/arg>}`
- **\ProbValStrict** — `\ProbValStrict{<id/arg>}`: Đọc . có kiểm tra tồn tại theo cấu hình on-error
  - *Tham số:* `{<id/arg>}`
- **\ProbGet** — `\ProbGet{<id/arg>}`: Truy xuất dot-notation (\ProbVal, \ProbGet, \ProbPrint)
  - *Tham số:* `{<id/arg>}`
- **\ProbPrint** — `\ProbPrint{<id/arg>}`: Truy xuất dot-notation (\ProbVal, \ProbGet, \ProbPrint)
  - *Tham số:* `{<id/arg>}`

### 7. Bảng biểu, Lời giải & Đề thi THPT 2025+ (8 lệnh)

- **\ProbBuildTrueFalse** — `\ProbBuildTrueFalse{<id/arg>}`: Sinh bộ dữ liệu 4 mệnh đề Đúng/Sai từ kết quả bài toán đã giải
  - *Tham số:* `{<id/arg>}`
- **\ProbFormatShortAnswer** — `\ProbFormatShortAnswer{<id/arg>}`: Chuẩn hóa kết quả số cho ô trả lời ngắn (tối đa 4 ký tự, dấu ,/.)
  - *Tham số:* `{<id/arg>}`
- **\ProbPrintNewton** — `\ProbPrintNewton{<id/arg>}`: In khai triển Newton, số hạng tổng quát & lời giải tìm hệ số
  - *Tham số:* `{<id/arg>}`
- **\ProbPrintTreeTable** — `\ProbPrintTreeTable{<id/arg>}`: In bảng liệt kê nhánh, xác suất lá & công thức từ \ProbTree
  - *Tham số:* `{<id/arg>}`
- **\ProbExplainBayes** — `\ProbExplainBayes{<id/arg>}`: Trình bày lời giải chi tiết công thức xác suất toàn phần / Bayes
  - *Tham số:* `{<id/arg>}`
- **\ProbPrintTable** — `\ProbPrintTable{<id/arg>}`: In bảng thống kê chéo $r \times c$ kèm tổng hàng/cột
  - *Tham số:* `{<id/arg>}`
- **\ProbPrintRVTable** — `\ProbPrintRVTable{<id/arg>}`: In bảng phân bố xác suất, CDF & các đặc trưng $E(X), V(X), \sigma(X)$
  - *Tham số:* `{<id/arg>}`
- **\ProbPrintTrueFalseItems** — `\ProbPrintTrueFalseItems{<id/arg>}`: Xuất danh sách 4 ý Đúng/Sai từ \ProbBuildTrueFalse
  - *Tham số:* `{<id/arg>}`

### 8. Vẽ TikZ — Sơ đồ Cây, Biểu đồ Ven & Không gian mẫu (4 lệnh)

- **\ProbDrawTree** — `\ProbDrawTree{<id/arg>}`: Vẽ sơ đồ cây xác suất bằng TikZ
  - *Tham số:* `{<id/arg>}`
- **\ProbDrawVenn** — `\ProbDrawVenn{<id/arg>}`: Vẽ biểu đồ Ven 2–3 tập hợp
  - *Tham số:* `{<id/arg>}`
- **\ProbDrawSampleSpace** — `\ProbDrawSampleSpace`: Vẽ lưới không gian mẫu $m \times n$ (ví dụ tung 2 xúc xắc)
- **\ProbDrawPascal** — `\ProbDrawPascal`: Vẽ tam giác Pascal (hỗ trợ tô sáng hàng / hockey-stick)

### 9. Vẽ TikZ — Phân bố PMF, CDF & Xuất Tọa độ (3 lệnh)

- **\ProbDrawDistribution** — `\ProbDrawDistribution{<id/arg>}`: Vẽ biểu đồ cột hàm khối lượng xác suất (PMF)
  - *Tham số:* `{<id/arg>}`
- **\ProbDrawCDF** — `\ProbDrawCDF{<id/arg>}`: Vẽ đồ thị hàm phân phối tích lũy (CDF) bậc thang
  - *Tham số:* `{<id/arg>}`
- **\ProbExportCoords** — `\ProbExportCoords{<id/arg>}`: Xuất tọa độ nút/đỉnh của sơ đồ ra macro PGF/TikZ
  - *Tham số:* `{<id/arg>}`

### 10. Hệ thống Theme (3 lệnh)

- **\ProbDefineTheme** — `\ProbDefineTheme{<id/arg>}`: Đăng ký theme màu sắc & bề mặt tùy chỉnh ({ m O{sgk-vietnam} m })
  - *Tham số:* `{<id/arg>}`
- **\ProbThemeStyle** — `\ProbThemeStyle{<id/arg>}`: Đọc thuần mở rộng style/giá trị đang hiệu lực của theme
  - *Tham số:* `{<id/arg>}`
- **\ProbTheme** — `\ProbTheme*{<id/arg>}`: Kích hoạt theme đồ họa (strict=true)
  - *Tham số:* `*`, `{<id/arg>}`
