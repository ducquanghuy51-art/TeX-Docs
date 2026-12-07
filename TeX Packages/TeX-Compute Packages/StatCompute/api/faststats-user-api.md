# `faststats` (`StatCompute`) — Tài liệu API Người dùng (`User API`)

> **Gói:** `faststats` (`StatCompute`) · **Phiên bản:** `1.0.0-phase2` · **Cập nhật:** `2026-12-02`  
> **Phạm vi:** `203` lệnh công khai (`src/` + `drivers/fastplots.sty`) · **Tài liệu phát triển:** [faststats-developer-api.md](./faststats-developer-api.md)

## Mục lục

1. [Tổng quan, Cài đặt & Cách nạp gói](#sec-1-overview)
2. [Bảng Tra cứu Nhanh (Master Quick-Reference Index)](#sec-2-index)
3. [Quy ước Cú pháp & Hệ thống Khóa `l3keys`](#sec-3-syntax-keys)
4. [Đặc tả Chi tiết Theo Nhóm Lệnh & Ví dụ (MWE)](#sec-4-commands)
5. [Hợp đồng Truy xuất Dữ liệu (`Val` · `Print` · `Get` · `Iterators` · `IR`)](#sec-5-access)
6. [Tầng Trình bày, Khảo thí & Đồ họa (`drivers/fastplots.sty`)](#sec-6-drivers)
7. [Danh mục Mã Chẩn đoán (`l3msg`)](#sec-7-diagnostics)
8. [Bẫy Thường gặp, Giới hạn & Tương thích](#sec-8-pitfalls)

---

<a id="sec-1-overview"></a>
## 1. Tổng quan, Cài đặt & Cách nạp gói

`faststats` (`StatCompute`) là engine tính toán Thống kê và Xác suất thuần `LaTeX3/l3fp`, tách biệt hoàn toàn lớp tính toán lõi (`src/faststats.sty`) và lớp vẽ biểu đồ `TikZ` cấp cao (`drivers/fastplots.sty`). Trạng thái kiểm chứng gần nhất trên bộ test đạt **217/217 assertions PASS (0 FAIL)** qua 7 test suites (`test-suite-01` đến `test-suite-07`) trên `pdflatex`, `xelatex` và `lualatex`.

### 1.1. Nạp gói
```latex
% Chỉ dùng tính toán & truy xuất số liệu thống kê (headless):
\usepackage{faststats}

% Dùng thêm biểu đồ TikZ tự co giãn & hệ thống Theme (tự động nạp faststats/fastStats):
\usepackage{fastplots}
```

### 1.2. Hai tầng giao diện (Dual-Layer API)
1. **Tầng Document (`\Stat...`):** Nhận đối số key-value `{key=val, ...}`. Các lệnh 1 đối số định danh hỗ trợ **shorthand không cần `id=`** (ví dụ `\StatMean{diem}` tương đương `\StatMean{id=diem}`).
2. **Tầng Programmatic `expl3` (`\faststats_...`):**
   - Các hàm **truy vấn / getter / export / introspection** được khai báo bằng `\NewExpandableDocumentCommand` và `\cs_new:Npn` (thuần túy expandable — dùng trực tiếp trong `\edef`, `\tl_set:Nx`, `\fp_eval:n`, TikZ/PGFPlots `\addplot`).
   - Mỗi hàm expandable đều có biến thể **gán biến protected** tương ứng với hậu tố `N` (ví dụ `:nnN`, `:nnnN`) nhận thêm đối số cuối là biến `tl` (như `\l_tmpa_tl`) và kiểm tra tồn tại dataset trước khi gán.

### 1.3. 9 Kiểu dữ liệu cốt lõi (`type`)
| Kiểu (`type`) | Mô tả | Biến lưu trữ chính |
|---|---|---|
| `raw` | Mẫu số liệu rời rạc thô (mặc định tự sắp tăng, trừ `raw_unsorted`) | `values_fp_seq`, `weights_fp_seq` (=1), `cum_freq_fp_seq` |
| `freq` | Bảng tần số rời rạc `(x_i, n_i)` | `values_fp_seq`, `weights_fp_seq`, `cum_freq_fp_seq` |
| `grouped` | Mẫu số liệu ghép nhóm `[a_i; b_i)` với tần số `n_i` (chuẩn SGK Toán 11) | `lower_fp_seq`, `upper_fp_seq`, `midpoints_fp_seq`, `weights_fp_seq`, `cum_freq_fp_seq` |
| `rv` | Biến ngẫu nhiên rời rạc `(x_i, p_i)` với $\sum p_i = 1$ | `values_fp_seq`, `weights_fp_seq` ($p_i$), `cum_freq_fp_seq` ($F(x_i)$) |
| `categorical` | Dữ liệu định tính `(nhãn, tần số)` | `labels_seq`, `weights_fp_seq` |
| `series` | Chuỗi thời gian / chuỗi nhãn 1 chiều `(nhãn, giá trị)` | `labels_seq`, `values_fp_seq` |
| `multiseries` | Nhiều chuỗi song song chia sẻ trục nhãn chung | `labels_seq`, `series_prop` |
| `bivariate` | Mẫu 2 chiều $(x_i, y_i)$ (có thể có trọng số $w_i$) | `values_fp_seq` ($X$), `y_values_fp_seq` ($Y$), `weights_fp_seq` |
| `contingency` | Bảng chéo hai chiều $R \times C$ | `row_labels_seq`, `col_labels_seq`, `matrix_fp_seq` |

---

> **Cơ chế nạp L1 (`design-015`):** Mặc định `\usepackage{faststats}` chỉ nạp lõi tính toán (`nodraw`, không nạp TikZ). Bật driver vẽ nhanh qua `\usepackage[draw]{faststats}` hoặc `\usepackage[all]{faststats}` (hỗ trợ `[table]`, `[nodraw]`).

<a id="sec-2-index"></a>

### Quy chuẩn Cú pháp Lệnh (`design-016`)

- **Cú pháp đơn thức chuẩn (`{id}[keys]`):** `\Stat<Cmd>{<id>}[<key>=<val>, ...]` (chữ ký `{ m O{} }`; không lặp `id=` trong `[...]`).
- **Truy xuất giá trị & biến:** `\StatVal{<id>.<prop>}` (expandable), `\StatGet{<id>.<prop>}[into=\macro]`, `\StatPrint{<id>.<prop>}[<opts>]`.
- **Quy ước khóa:** Toàn bộ khóa công khai dùng `kebab-case` (chữ thường, nối bằng dấu `-`).

## 2. Bảng Tra cứu Nhanh (Master Quick-Reference Index)

Tổng hợp toàn bộ các lệnh công khai thuộc **Module 1** (khởi tạo, biến đổi, vòng đời), **Module 2** (truy vấn chỉ số, bộ lặp, xuất IR) và **Driver đồ họa `fastplots`**:

| Nhóm chức năng | Danh sách lệnh công khai & Alias | Mục tham chiếu |
|---|---|---|
| **0. Cấu hình, Phiên bản & Phạm vi** (`9` lệnh + `1` env) | `\StatVersion`, `\StatVersionDate`, `\StatRequireVersion`, `\StatSetup`, `\StatSetupPush`, `\StatSetupPop`, `\StatClearWorkspace`, `\StatScopeBegin`, `\StatScopeEnd`, `StatScope` | [4.5](#sec-4-5) |
| **M1.1 Rời rạc & Định danh** (`17` lệnh + `4` alias) | `\StatCreateRaw`, `\StatCreateRawUnsorted`, `\StatCreateRawMatrix`, `\StatCreateRawRange` *(alias `\StatCreateRange`)*, `\StatCreateRawRepeat` *(alias `\StatCreateRepeat`)*, `\StatCreateFreq`, `\StatCreateFreqLists`, `\StatCreateFreqTable`, `\StatCreateFreqSorted`, `\StatCreateFreqFromTally` *(alias `\StatCreateTally`)*, `\StatCreateRelFreq`, `\StatCreateRelFreqLists`, `\StatCreateCumFreq`, `\StatCreateCumRelFreq`, `\StatCreateCategorical`, `\StatCreateCategoricalLists`, `\StatCreateCategoricalRaw` *(alias `\StatCreateVote`)* | [4.1](#sec-4-1) |
| **M1.2 Ghép nhóm** (`15` lệnh) | `\StatCreateGrouped`, `\StatCreateGroupedLists`, `\StatCreateGroupedTable`, `\StatCreateGroupedMidpoints`, `\StatCreateGroupedMidpointsLists`, `\StatCreateGroupedUniform`, `\StatCreateGroupedBounds`, `\StatCreateGroupedFromDiscreteBins`, `\StatCreateGroupedRelFreq`, `\StatCreateGroupedRelFreqLists`, `\StatCreateGroupedCumFreq`, `\StatCreateGroupedCumFreqUpper`, `\StatCreateGroupedDensity`, `\StatGroupRaw`, `\StatGroupQuantiles` | [4.2](#sec-4-2) |
| **M1.3 BNN, Chuỗi & Đa chiều** (`17` lệnh) | `\StatCreateRV`, `\StatCreateRVLists`, `\StatCreateRVTable`, `\StatCreateRVAutoLast`, `\StatCreateRVCumDist`, `\StatCreateBinomial`, `\StatCreateBernoulli`, `\StatCreateHypergeometric`, `\StatCreateDiscreteUniform`, `\StatCreateGeometricTruncated`, `\StatCreateSeries`, `\StatCreateSeriesLists`, `\StatCreateMultiSeries`, `\StatCreateBivariate`, `\StatCreateBivariateLists`, `\StatCreateBivariateWeighted`, `\StatCreateContingency` | [4.3](#sec-4-3) |
| **M1.4 Biến đổi & Đại số** (`24` lệnh) | `\StatTransformLinear`, `\StatStandardize`, `\StatCenter`, `\StatScaleMinMax`, `\StatTransformMap`, `\StatNormalizeWeights`, `\StatFilter`, `\StatTrimOutliers`, `\StatTrimPercent`, `\StatSlice`, `\StatTopK`, `\StatMerge`, `\StatAppend`, `\StatConcatSeries`, `\StatZipBivariate`, `\StatConvolutionRV`, `\StatRebin`, `\StatDiscretize`, `\StatExpandToRaw`, `\StatSort`, `\StatExtractAxis`, `\StatExtractSeries`, `\StatMarginalize`, `\StatConditionalSlice` | [4.4](#sec-4-4) |
| **M1.5 Vòng đời & Registry** (`15` + `1` alias + `7` nhóm kiểm định) | `\StatInitEmpty`, `\StatSetMeta` *(alias `\StatConfig`)*, `\StatSetDefaultMeta`, `\StatRemoveMeta`, `\StatCopyMeta`, `\StatClone`, `\StatRename`, `\StatDelete`, `\StatDeleteMany`, `\StatPurgePrefix`, `\StatResetAll`, `\StatValidate`, `\StatRebuildCache`, `\StatDebugDump`, `\StatSerialize`; `\StatGetMeta`, `\StatHasMetaTF`/`T`/`F`, `\StatIfExistTF`/`T`/`F`, `\StatGetType`, `\StatIfTypeTF`/`T`/`F`, `\StatListDatasets`, `\StatCountDatasets`, `\StatIsValidTF`/`T`/`F`, `\StatAssertCompatibleTF`/`T`/`F` | [4.5](#sec-4-5) |
| **M2.1 Kích thước & Phần tử** (`14` lệnh) | `\StatN`, `\StatGroupCount`, `\StatValAt`, `\StatLabelAt`, `\StatFreqAt`, `\StatRelFreqAt`, `\StatPercentAt`, `\StatCumFreqAt`, `\StatFreqOf`, `\StatCumFreqOf`, `\StatLowerAt`, `\StatUpperAt`, `\StatBinWidthAt`, `\StatDensityAt` | [4.6](#sec-4-6) |
| **M2.2 Xu hướng Trung tâm & Vị trí** (`12` lệnh) | `\StatMean`, `\StatGeoMean`, `\StatHarmonicMean`, `\StatTrimmedMean`, `\StatMedian`, `\StatMode`, `\StatModalClass`, `\StatMaxFreq`, `\StatQuartile`, `\StatPercentile`, `\StatDecile`, `\StatGetRaw` | [4.6](#sec-4-6) |
| **M2.3 Phân tán, Ngoại lai & Hình dạng** (`22` lệnh) | `\StatMin`, `\StatMax`, `\StatRange`, `\StatIQR`, `\StatQuartileCoeff`, `\StatLowerFence`, `\StatUpperFence`, `\StatOutlierBounds`, `\StatOutliers`, `\StatOutlierCount`, `\StatSkewness`, `\StatKurtosis`, `\StatSumX`, `\StatSumXSq`, `\StatSumDevSq`, `\StatMAD`, `\StatVarPop`, `\StatSDPop`, `\StatVarSample`, `\StatSDSample`, `\StatSEM`, `\StatCV` | [4.6](#sec-4-6) |
| **M2.4 Xác suất BNN `rv`** (`9` lệnh) | `\StatExpected`, `\StatVariance`, `\StatStdDev`, `\StatProbEq`, `\StatProbLe`, `\StatProbLt`, `\StatProbGe`, `\StatProbGt`, `\StatProbBetween` | [4.6](#sec-4-6) |
| **M2.5 Tương quan & Hồi quy** (`13` lệnh) | `\StatMeanX`, `\StatMeanY`, `\StatVarX`, `\StatVarY`, `\StatSDX`, `\StatSDY`, `\StatCovPop`, `\StatCovSample`, `\StatPearsonR`, `\StatRSquared`, `\StatRegSlope`, `\StatRegIntercept`, `\StatPredictY` | [4.6](#sec-4-6) |
| **M2.6 Bảng chéo & Chuỗi Thời gian** (`9` lệnh) | `\StatRowTotal`, `\StatColTotal`, `\StatCellAt`, `\StatExpectedCellAt`, `\StatChiSquare`, `\StatCramersV`, `\StatGrowthAbs`, `\StatGrowthRate`, `\StatCAGR` | [4.6](#sec-4-6) |
| **M2.7 Lô, Biểu thức, Symbolic & Access** (`10` lệnh) | `\StatVal`, `\StatValStrict`, `\StatPrint`, `\StatGet`, `\StatGetMetrics`, `\StatExprMean`, `\StatExprVarPop`, `\StatExprMedian`, `\StatExprQuartile`, `\StatExportSymbolicSteps` | [4.6](#sec-4-6), [5.1](#sec-5-access) |
| **M2.8 Bộ lặp Cấu trúc** (`4` lệnh) | `\StatMapRows`, `\StatMapCells`, `\StatMapMultiSeries`, `\StatMapBivariate` | [5.2](#sec-5-2) |
| **M2.9 Xuất IR Trung gian** (`13` lệnh) | `\StatExportCoords`, `\StatExportHistRects`, `\StatExportOgiveCoords`, `\StatExportFreqPolygon`, `\StatExportStepCDF`, `\StatExportBoxSummary`, `\StatExportPieAngles`, `\StatExportScatterCoords`, `\StatExportRegressionSegment`, `\StatExportDelimited`, `\StatExportContingencyMatrix`, `\StatExportTickSpecs`, `\StatExportForPlotEngine` | [5.3](#sec-5-3) |
| **Đồ họa `fastplots.sty`** (`11` lệnh) | `\StatPlotHistogram`, `\StatPlotOgive`, `\StatPlotPie`, `\StatPlotScatter`, `\StatPlotStepCDF`, `\StatPlotCoords`, `\StatMapHistRects`, `\StatMapPieSlices`, `\StatMapStepCDF`, `\StatTheme`, `\StatDefineTheme`, `\StatThemeStyle` | [6](#sec-6-drivers) |

---

<a id="sec-3-syntax-keys"></a>
## 3. Quy ước Cú pháp & Hệ thống Khóa `l3keys`

### 3.1. Quy tắc cú pháp đầu vào đặc biệt
- **Đánh giá biểu thức `l3fp`:** Mọi giá trị số học đều đi qua `\fp_eval:n`, hỗ trợ `sqrt(2)`, `pi`, `1/3`, `sin(...)`.
- **Phân số làm giá trị trong cặp `x/w`:** Dùng ngoặc nhọn bọc phần giá trị để tránh nhập nhằng dấu `/`: `{1/2}/5`, `{3/4}/0.25`.
- **Nhân bản phần tử `N*x`:** Trong `raw` constructors hỗ trợ `3*5.5` (lặp `5.5` đúng `3` lần).
- **Ký hiệu khoảng ghép nhóm:** Hỗ trợ `[a;b)`, `[a;b]`, `[a,b)`, `a-b`, `a..b`. Khi `close-last=true` (mặc định `true`), điểm bằng `b_k` ở lớp cuối được tính vào lớp cuối `[a_k; b_k]`.
- **Shorthand:** Mọi getter/introspector chỉ nhận `id` và `round` đều hỗ trợ gọi tắt `\StatMean{diem}` thay cho `\StatMean{id=diem}`.

### 3.2. Cấu hình tính toán qua Metadata (`\StatSetMeta` / `\StatConfig` / `\StatSetDefaultMeta`)
| Khóa cấu hình | Giá trị hỗ trợ | Mặc định | Ý nghĩa |
|---|---|---|---|
| `quantile-method` | `legacy` \| `inclusive` \| `exclusive` | `legacy` | `legacy` theo chuẩn SGK Toán 10 VN; `inclusive`/`exclusive` tương thích Excel/R/SciPy |
| `mode` | `sample` \| `pop` | `sample` | Chế độ mặc định tính phương sai, độ lệch chuẩn và hệ số biến thiên |
| `round` | Số nguyên $\ge 0$ hoặc rỗng | *(rỗng)* | Số chữ số thập phân sau dấu phẩy; rỗng = giữ nguyên độ chính xác `l3fp` |
| `auto_compute` | `true` \| `false` | `true` | Tự động tính toán lại bộ nhớ đệm khi tạo hoặc đổi metadata |

---

<a id="sec-4-commands"></a>
## 4. Đặc tả Chi tiết Theo Nhóm Lệnh & Ví dụ (MWE)

<a id="sec-4-1"></a>
### 4.1. Khởi tạo Dữ liệu Rời rạc & Định danh (Module 1 — Nhóm 1: 17 lệnh + 4 alias)

File cài đặt: `src/faststats-m1-discrete.code.tex`.

| # | Lệnh Document (`\Stat...`) | Khóa hỗ trợ (`key=val`) | Hàm `expl3` | Ghi chú |
|---:|---|---|---|---|
| 1 | `\StatCreateRaw` | `id`, `values` \| `data` | `\faststats_create_raw:nn {#1:id} {#2:data}` | Tự động sắp tăng, hỗ trợ `N*x` & `l3fp` |
| 2 | `\StatCreateRawUnsorted` | `id`, `values` \| `data` | `\faststats_create_raw_unsorted:nn {#1:id} {#2:data}` | Giữ nguyên thứ tự gốc (`sorted=false`) |
| 3 | `\StatCreateRawMatrix` | `id`, `data` | `\faststats_create_raw_matrix:nn {#1:id} {#2:data}` | Nối nhiều hàng cách nhau bởi `;` |
| 4 | `\StatCreateRawRange` *(alias: `\StatCreateRange`)* | `id`, `a`, `b`, `step` (mặc định `1`) | `\faststats_create_raw_range:nnnn {#1:id} {#2:a} {#3:b} {#4:step}` | Giới hạn an toàn `10000` phần tử (`range-overflow`) |
| 5 | `\StatCreateRawRepeat` *(alias: `\StatCreateRepeat`)* | `id`, `data` (`n*x,...`) hoặc `a`, `n` | `\faststats_create_raw_repeat:nn {#1:id} {#2:spec}` | Hỗ trợ cả hai dạng `data` và `a, n` |
| 6 | `\StatCreateFreq` | `id`, `data` (`x1/w1, ...`) | `\faststats_create_freq:nn {#1:id} {#2:data}` | Hỗ trợ `{a/b}/w` |
| 7 | `\StatCreateFreqLists` | `id`, `values`, `weights` | `\faststats_create_freq_lists:nnn {#1:id} {#2:vals} {#3:wts}` | Kiểm tra `length-mismatch` |
| 8 | `\StatCreateFreqTable` | `id`, `data` (`x1,x2,...; n1,n2,...`) | `\faststats_create_freq_table:nn {#1:id} {#2:data}` | Bảng 2 hàng tách bằng `;` |
| 9 | `\StatCreateFreqSorted` | `id`, `data`, `sort` (`asc`\|`desc`) | — *(gọi `create_freq` + `sort`)* | Sắp xếp ngay khi tạo |
| 10 | `\StatCreateFreqFromTally` *(alias: `\StatCreateTally`)* | `id`, `data` (`x1: \|\|\|\|, ...`) | `\faststats_create_freq_from_tally:nn {#1:id} {#2:data}` | Hỗ trợ ký tự `|`, `/`, `\`, `I` |
| 11 | `\StatCreateRelFreq` | `id`, `data`, `n` | `\faststats_create_rel_freq:nnn {#1:id} {#2:data} {#3:n}` | Hỗ trợ `%` (vd `25%`), kiểm tra tổng $\approx 1$ |
| 12 | `\StatCreateRelFreqLists` | `id`, `values`, `rel-weights`, `n` | `\faststats_create_rel_freq_lists:nnnn {#1:id} {#2:vals} {#3:rel} {#4:n}` | Khớp song song 2 danh sách |
| 13 | `\StatCreateCumFreq` | `id`, `data` (`x1/F1, ...`) | `\faststats_create_cum_freq:nn {#1:id} {#2:data}` | Kiểm tra không giảm (`non-monotonic-cumfreq`) |
| 14 | `\StatCreateCumRelFreq` | `id`, `data`, `n` | `\faststats_create_cum_rel_freq:nnn {#1:id} {#2:data} {#3:n}` | Khôi phục tần số từ tần số tương đối tích lũy |
| 15 | `\StatCreateCategorical` | `id`, `data` (`nhan1/w1, ...`) | `\faststats_create_categorical:nn {#1:id} {#2:data}` | Giữ nguyên thứ tự nhãn; cấm nhãn rỗng |
| 16 | `\StatCreateCategoricalLists` | `id`, `labels`, `weights` | `\faststats_create_categorical_lists:nnn {#1:id} {#2:labels} {#3:wts}` | Khớp 2 danh sách nhãn & tần số |
| 17* | `\StatCreateCategoricalRaw` *(alias: `\StatCreateVote`)* | `id`, `items`, `sort` (`first`\|`freq_desc`\|`freq_asc`\|`alpha`) | `\faststats_create_categorical_raw:nnn {#1:id} {#2:items} {#3:sort}` | Tự động đếm phiếu và sắp theo `sort` |

*(Ghi chú: Nhóm 1 gồm 16 constructor chuẩn `api_03` + `\StatCreateCategoricalLists`, tổng 17 lệnh Document và 4 alias `\StatCreateRepeat`, `\StatCreateRange`, `\StatCreateTally`, `\StatCreateVote`).*

**Ví dụ tối thiểu (MWE 4.1):**
```latex
\documentclass{article}
\usepackage{faststats}
\begin{document}
\StatCreateRaw{id=diem_toan, values={7, 8.5, 2*9, 6.5, 10, 8}}
Cỡ mẫu: $n = \StatN{diem_toan}$, TB: $\bar{x} = \StatMean{id=diem_toan, round=2}$,
$M_e = \StatMedian{diem_toan}$, $Q_1 = \StatQuartile{id=diem_toan, r=1}$,
$Q_3 = \StatQuartile{id=diem_toan, r=3}$, $\Delta_Q = \StatIQR{diem_toan}$.
\end{document}
```

---

<a id="sec-4-2"></a>
### 4.2. Khởi tạo Dữ liệu Ghép nhóm (Module 1 — Nhóm 2: 15 lệnh)

File cài đặt: `src/faststats-m1-grouped.code.tex`.

| # | Lệnh Document (`\Stat...`) | Khóa hỗ trợ (`key=val`) | Hàm `expl3` | Ghi chú |
|---:|---|---|---|---|
| 1 | `\StatCreateGrouped` | `id`, `data` (`[a;b)/n, ...`) | `\faststats_create_grouped:nn {#1:id} {#2:data}` | Kiểm tra `invalid-interval`, `overlapping-bins`, `non-contiguous-bins` |
| 2 | `\StatCreateGroupedLists` | `id`, `intervals`, `weights` | `\faststats_create_grouped_lists:nnn {#1:id} {#2:ints} {#3:wts}` | Tách riêng danh sách khoảng & tần số |
| 3 | `\StatCreateGroupedTable` | `id`, `data` (`ints; wts`) | `\faststats_create_grouped_table:nn {#1:id} {#2:data}` | Bảng 2 hàng tách bằng `;` |
| 4 | `\StatCreateGroupedMidpoints` | `id`, `data` (`c1/n1, ...`), `width` | `\faststats_create_grouped_midpoints:nnn {#1:id} {#2:data} {#3:width}` | Suy luận khoảng đều từ giá trị đại diện $c_i$ |
| 5 | `\StatCreateGroupedMidpointsLists` | `id`, `midpoints`, `weights`, `width` | `\faststats_create_grouped_midpoints_lists:nnnn` | Phiên bản 2 danh sách của #4 |
| 6 | `\StatCreateGroupedUniform` | `id`, `start`, `width`, `weights`, `bins` | `\faststats_create_grouped_uniform:nnnnn` | Khoảng đều $a_i = \text{start} + (i-1)\cdot\text{width}$ |
| 7 | `\StatCreateGroupedBounds` | `id`, `bounds`, `weights`, `close-last` | `\faststats_create_grouped_bounds:nnnn` | Từ $k+1$ biên $[b_0, b_1, \dots, b_k]$ tạo $k$ nhóm |
| 8 | `\StatCreateGroupedFromDiscreteBins` | `id`, `data` (`1-5/3, 6-10/7`) | `\faststats_create_grouped_from_discrete_bins:nn` | Hiệu chỉnh liên tục $\pm 0.5$ thành `[0.5;5.5)` |
| 9 | `\StatCreateGroupedRelFreq` | `id`, `data`, `n` | `\faststats_create_grouped_rel_freq:nnn` | Từ tần số tương đối / `%` khôi phục tần số |
| 10 | `\StatCreateGroupedRelFreqLists` | `id`, `intervals`, `rel-weights`, `n` | `\faststats_create_grouped_rel_freq_lists:nnnn` | Phiên bản 2 danh sách của #9 |
| 11 | `\StatCreateGroupedCumFreq` | `id`, `data` (`[a;b)/F, ...`) | `\faststats_create_grouped_cum_freq:nn` | Từ tần số tích lũy khôi phục tần số từng nhóm |
| 12 | `\StatCreateGroupedCumFreqUpper` | `id`, `bounds`, `data` \| `weights` | `\faststats_create_grouped_cum_freq_upper:nnn` | Từ dạng `< b_i / F_i` |
| 13 | `\StatCreateGroupedDensity` | `id`, `data` (`[a;b)/d, ...`) | `\faststats_create_grouped_density:nn` | Khôi phục $n_i = d_i \cdot (b_i - a_i)$ |
| 14 | `\StatGroupRaw` | `new-id`, `src-id`, `rule` (`sturges`\|`scott`\|`fd`\|`sqrt`), `bins`, `start`, `width`, `close-last` \| `right-closed` | `\faststats_group_raw:nnn {#1:new} {#2:src} {#3:spec}` | Phân tổ mẫu `raw`/`freq` thành `grouped` |
| 15 | `\StatGroupQuantiles` | `new-id`, `src-id`, `q` (vd `4`, `10`), `close-last` | `\faststats_group_quantiles:nnn {#1:new} {#2:src} {#3:q}` | Phân tổ theo biên tứ/phân vị |

**Ví dụ tối thiểu (MWE 4.2):**
```latex
\documentclass{article}
\usepackage{faststats}
\begin{document}
\StatCreateGroupedUniform{id=chieucao, start=150, width=5, weights={3, 9, 15, 8, 5}}
Số nhóm: \StatGroupCount{chieucao}, cỡ mẫu $N = \StatN{chieucao}$,
$\bar{x} = \StatMean{id=chieucao, round=2}$,
$M_e = \StatMedian{id=chieucao, round=2}$,
$M_o = \StatMode{id=chieucao, round=2}$.
\end{document}
```

---

<a id="sec-4-3"></a>
### 4.3. Biến ngẫu nhiên, Chuỗi thời gian & Mẫu đa chiều (Module 1 — Nhóm 3: 17 lệnh)

File cài đặt: `src/faststats-m1-probmult.code.tex`.

| # | Lệnh Document (`\Stat...`) | Khóa hỗ trợ (`key=val`) | Hàm `expl3` | Ghi chú |
|---:|---|---|---|---|
| 1 | `\StatCreateRV` | `id`, `data` (`x1/p1, ...`) | `\faststats_create_rv:nn` | Kiểm tra $p_i \in [0,1]$ và $\sum p_i \approx 1$ |
| 2 | `\StatCreateRVLists` | `id`, `values`, `probs` | `\faststats_create_rv_lists:nnn` | Khớp 2 danh sách giá trị & xác suất |
| 3 | `\StatCreateRVTable` | `id`, `data` (`x...; p...`) | `\faststats_create_rv_table:nn` | Bảng 2 hàng tách bằng `;` |
| 4 | `\StatCreateRVAutoLast` | `id`, `data` (`x1/p1, ..., xk/?`) | `\faststats_create_rv_auto_last:nn` | Tự suy luận đúng 1 giá trị `? = 1 - \sum p_i` |
| 5 | `\StatCreateRVCumDist` | `id`, `data` (`x1/F1, ...`) | `\faststats_create_rv_cum_dist:nn` | Kiểm tra $F(x_k) \approx 1$ và đơn điệu không giảm |
| 6 | `\StatCreateBinomial` | `id`, `n`, `p` | `\faststats_create_binomial:nnn` | $X \sim B(n, p)$; tính tổ hợp chống tràn số |
| 7 | `\StatCreateBernoulli` | `id`, `p` | `\faststats_create_bernoulli:nn` | $X \sim \text{Bernoulli}(p)$ |
| 8 | `\StatCreateHypergeometric` | `id`, `N`/`n`, `K`/`a`, `n`/`b` | `\faststats_create_hypergeometric:nnnn` | Phân phối siêu bội $H(N, K, n)$ |
| 9 | `\StatCreateDiscreteUniform` | `id`, `a`, `b`, `step` (mặc định `1`) | `\faststats_create_discrete_uniform:nnnn` | Đều rời rạc trên $\{a, a+s, \dots, b\}$ |
| 10 | `\StatCreateGeometricTruncated` | `id`, `p`, `max-trials`, `overflow-mode` (`truncate`\|`lump_last`) | `\faststats_create_geometric_truncated:nnnn` | Hình học cụt đến `max-trials` phép thử |
| 11 | `\StatCreateSeries` | `id`, `data` (`lbl1/v1, ...`) | `\faststats_create_series:nn` | Chuỗi thời gian / nhãn 1 chiều |
| 12 | `\StatCreateSeriesLists` | `id`, `labels`, `values` | `\faststats_create_series_lists:nnn` | Phiên bản 2 danh sách của #11 |
| 13 | `\StatCreateMultiSeries` | `id`, `labels`, `series` (`{Ten1: v1,...; Ten2: u1,...}`) | `\faststats_create_multi_series:nnn` | Nhiều chuỗi chia sẻ trục nhãn chung |
| 14 | `\StatCreateBivariate` | `id`, `data` (`(x1;y1), ...` hoặc `x1/y1, ...`) | `\faststats_create_bivariate:nn` | Mẫu 2 chiều $(X, Y)$ |
| 15 | `\StatCreateBivariateLists` | `id`, `x`, `y` | `\faststats_create_bivariate_lists:nnn` | Khớp 2 danh sách $X$ và $Y$ |
| 16 | `\StatCreateBivariateWeighted` | `id`, `data` (`(x1;y1)/w1, ...`) | `\faststats_create_bivariate_weighted:nn` | Mẫu 2 chiều có trọng số |
| 17 | `\StatCreateContingency` | `id`, `rows`, `cols`, `data` (`r1c1, r1c2; r2c1, r2c2`) | `\faststats_create_contingency:nnnn` | Kiểm tra kích thước $R \times C$ |

**Ví dụ tối thiểu (MWE 4.3):**
```latex
\documentclass{article}
\usepackage{faststats}
\begin{document}
\StatCreateRV{id=ban_sung, data={0/0.1, 1/0.3, 2/0.4, 3/0.2}}
$E(X) = \StatExpected{ban_sung}$, $V(X) = \StatVariance{ban_sung}$,
$P(X \ge 2) = \StatProbGe{id=ban_sung, x=2}$.

\StatCreateContingency{id=bang_yt, rows={Nam, Nữ}, cols={Đạt, Chưa đạt}, data={36, 4; 44, 16}}
Nam (hàng 1): \StatRowTotal{id=bang_yt, row=1}; Đạt (cột 1): \StatColTotal{id=bang_yt, col=1}.
\end{document}
```

---

<a id="sec-4-4"></a>
### 4.4. Biến đổi & Phép toán Đại số trên Dataset (Module 1 — Nhóm 4: 24 lệnh)

File cài đặt: `src/faststats-m1-transform.code.tex`. Mọi lệnh biến đổi đều hỗ trợ an toàn `new-id == src-id` (tính trên biến tạm trước khi commit).

| # | Lệnh Document (`\Stat...`) | Khóa hỗ trợ (`key=val`) | Hàm `expl3` |
|---:|---|---|---|
| 1 | `\StatTransformLinear` | `new-id`, `src-id`, `a`, `b`, `axis` (`x`\|`y`\|`both`) | `\faststats_transform_linear:nnnn` |
| 2 | `\StatStandardize` | `new-id`, `src-id`, `mode` (`sample`\|`pop`) | `\faststats_standardize:nnn` |
| 3 | `\StatCenter` | `new-id`, `src-id` | `\faststats_center:nn` |
| 4 | `\StatScaleMinMax` | `new-id`, `src-id`, `min` (0), `max` (1) | `\faststats_scale_minmax:nnnn` |
| 5 | `\StatTransformMap` | `new-id`, `src-id`, `expr` (dùng `#1` hoặc `x`) | `\faststats_transform_map:nnn` |
| 6 | `\StatNormalizeWeights` | `new-id`, `src-id`, `target` (mặc định `1`) | `\faststats_normalize_weights:nnn` |
| 7 | `\StatFilter` | `new-id`, `src-id`, `where` / `expr`, `min`, `max` | `\faststats_filter:nnnn` |
| 8 | `\StatTrimOutliers` | `new-id`, `src-id`, `method` (`iqr`\|`zscore`), `threshold` | `\faststats_trim_outliers:nnnn` |
| 9 | `\StatTrimPercent` | `new-id`, `src-id`, `alpha` | `\faststats_trim_percent:nnn` |
| 10 | `\StatSlice` | `new-id`, `src-id`, `start`, `end`, `min`, `max` | `\faststats_slice:nnnnnn` |
| 11 | `\StatTopK` | `new-id`, `src-id`, `k`, `mode` (`top`\|`bottom`), `by` (`val`\|`freq`) | `\faststats_top_k:nnnn` |
| 12 | `\StatMerge` | `new-id`, `ids` (`{id1, id2, ...}`) | `\faststats_merge:nn` |
| 13 | `\StatAppend` | `new-id`, `src-id` \| `id`, `items` \| `data` | `\faststats_append:nn` |
| 14 | `\StatConcatSeries` | `new-id`, `ids` (`{id1, id2, ...}`) | `\faststats_concat_series:nn` |
| 15 | `\StatZipBivariate` | `new-id`, `x-id`, `y-id` | `\faststats_zip_bivariate:nnn` |
| 16 | `\StatConvolutionRV` | `new-id`, `id1`, `id2` | `\faststats_convolution_rv:nnn` |
| 17 | `\StatRebin` | `new-id`, `src-id`, `spec` / `bins` | `\faststats_rebin:nnn` |
| 18 | `\StatDiscretize` | `new-id`, `src-id`, `mode` (`midpoints`\|`lower`\|`upper`) | `\faststats_discretize:nnn` |
| 19 | `\StatExpandToRaw` | `new-id`, `src-id` | `\faststats_expand_to_raw:nn` |
| 20 | `\StatSort` | `new-id`, `src-id`, `by` (`val`\|`freq`\|`label`), `mode` (`asc`\|`desc`) | `\faststats_sort:nnn` |
| 21 | `\StatExtractAxis` | `new-id`, `src-id`, `axis` (`x`\|`y`) | `\faststats_extract_axis:nnn` |
| 22 | `\StatExtractSeries` | `new-id`, `src-id`, `series` (tên chuỗi) | `\faststats_extract_series:nnn` |
| 23 | `\StatMarginalize` | `new-id`, `src-id`, `dim` (`row`\|`col`) | `\faststats_marginalize:nnn` |
| 24 | `\StatConditionalSlice` | `new-id`, `src-id`, `dim` (`row`\|`col`), `at` (tên nhãn), `normalize` (`true`\|`false`) | `\faststats_conditional_slice:nnnnn` |

**Ví dụ tối thiểu (MWE 4.4):**
```latex
\documentclass{article}
\usepackage{faststats}
\begin{document}
\StatCreateRaw{id=goc, values={4, 5, 6, 7, 8}}
\StatTransformLinear{new-id=moi, src-id=goc, a=2, b=1}
Gốc: $\bar{x} = \StatMean{goc}$, $s = \StatSDSample{id=goc, round=2}$;
Sau $2x+1$: $\bar{y} = \StatMean{moi}$, $s_y = \StatSDSample{id=moi, round=2}$.
\end{document}
```

---

<a id="sec-4-5"></a>
### 4.5. Vòng đời, Metadata, Kiểm định & Registry (Module 1 — Nhóm 5: 22 nhóm lệnh)

File cài đặt: `src/faststats-m1-lifecycle.code.tex`.

#### 4.5.1. Nhóm Protected Commands (Lifecycle & Mutation — 15 lệnh + 1 alias)
| # | Lệnh Document | Khóa hỗ trợ | Hàm `expl3` |
|---:|---|---|---|
| 1 | `\StatInitEmpty` | `id`, `type` | `\faststats_init_empty:nn` |
| 2 | `\StatSetMeta` *(alias: `\StatConfig`)* | `id` (hoặc shorthand) + cặp `key=val` | `\faststats_set_meta:nn` |
| 3 | `\StatSetDefaultMeta` | `key=val` toàn cục | `\faststats_set_default_meta:n` |
| 4 | `\StatRemoveMeta` | `id`, `keys` | `\faststats_remove_meta:nn` |
| 5 | `\StatCopyMeta` | `target-id`, `src-id`, `keys` | `\faststats_copy_meta:nnn` |
| 6 | `\StatClone` | `new-id`, `src-id` | `\faststats_clone:nn` |
| 7 | `\StatRename` | `old-id`, `new-id`, `force` | `\faststats_rename:nnn` |
| 8 | `\StatDelete` | `id` (hoặc shorthand) | `\faststats_delete:n` |
| 9 | `\StatDeleteMany` | `ids` | `\faststats_delete_many:n` |
| 10 | `\StatPurgePrefix` | `prefix` | `\faststats_purge_prefix:n` |
| 11 | `\StatResetAll` | `[mode=soft\|hard]` (tùy chọn) | `\faststats_reset_all:n` |
| 12 | `\StatValidate` | `id`, `mode` | `\faststats_validate:nn` |
| 13 | `\StatRebuildCache` | `id` (hoặc shorthand) | `\faststats_rebuild_cache:n` |
| 14 | `\StatDebugDump` | `id`, `mode` (`log`\|`inline`) | `\faststats_debug_dump:nn` |
| 15 | `\StatSerialize` | `id` (hoặc shorthand) | `\faststats_serialize:n`, `\faststats_serialize:nN` |

#### 4.5.2. Nhóm Expandable Introspection & Predicates (7 nhóm lệnh)
| # | Lệnh Expandable | Hàm `expl3` (Expandable / Setter) | Ghi chú |
|---:|---|---|---|
| 16 | `\StatGetMeta{id=..., key=..., default=...}` | `\faststats_get_meta:nnn` / `:nnnN` | Đọc meta dataset hoặc mặc định toàn cục |
| 17 | `\StatHasMetaTF{id}{key}{T}{F}`, `\StatHasMetaF{id}{F}` *(và `T`)* | — *(expandable)* | Kiểm tra khóa meta tồn tại |
| 18 | `\StatIfExistTF{id}{T}{F}`, `\StatIfExistF{id}{F}` *(và `T`)* | — *(expandable)* | Kiểm tra dataset tồn tại |
| 19 | `\StatGetType{id}` | `\faststats_get_type:n` / `:nN` | Trả về tên `type` (vd `grouped`) |
| 20 | `\StatIfTypeTF{id}{type}{T}{F}`, `\StatIfTypeF{id}{F}` *(và `T`)* | — *(expandable)* | Kiểm tra kiểu dữ liệu |
| 21 | `\StatListDatasets` / `\StatCountDatasets` | `\faststats_list_datasets:` / `:N`, `\faststats_count_datasets:` / `:N` | Liệt kê / đếm sổ đăng ký |
| 22 | `\StatIsValidTF{id}{T}{F}`, `\StatIsValidF{id}{F}`, `\StatAssertCompatibleTF{id1,id2}{op}{T}{F}`, `\StatAssertCompatibleF{id1}{F}` | — *(expandable)* | Kiểm tra hợp lệ / tương thích phép toán (`merge`, `zip`, `conv`, `bivariate`) |

**Ví dụ tối thiểu (MWE 4.5):**
```latex
\documentclass{article}
\usepackage{faststats}
\begin{document}
\StatInitEmpty{id=khungmau, type=raw}
Tồn tại: \StatIfExistTF{khungmau}{Có}{Không},
Kiểu: \StatGetType{khungmau}, Cỡ mẫu ban đầu: \StatN{khungmau}.

\StatCreateRaw{id=luong, values={1, 2, 3, 4, 5, 6}}
Mặc định (`legacy`): $Q_1 = \StatQuartile{id=luong, r=1}$.
\StatConfig{id=luong, quantile-method=inclusive, unit=triệu đồng, round=2}
Sau đổi meta (`inclusive`): $Q_1 = \StatQuartile{id=luong, r=1}$ (\StatGetMeta{id=luong, key=unit}).
\end{document}
```

---

<a id="sec-4-6"></a>
### 4.6. Truy vấn Chỉ số Thống kê & Xác suất (Module 2 — Nhóm 2.1–2.7: 85 lệnh)

File cài đặt: `src/faststats-m2-getters.code.tex`. Hầu hết các getter dưới đây đều là lệnh **Expandable** (`\NewExpandableDocumentCommand` + `\cs_new:Npn`) và có biến thể gán biến `:...N`.

#### 4.6.1. Kích thước, Tần số & Truy xuất Phần tử (14 Getters)
| # | Lệnh Document | Khóa hỗ trợ (`key=val`) | Hàm `expl3` (Expandable / Setter) | Ghi chú |
|---:|---|---|---|---|
| 1 | `\StatN` | `id`, `round` | `\faststats_get_n:nn` / `:nnN` | Tổng cỡ mẫu $N = \sum w_i$ (hoặc $\sum p_i = 1$) |
| 2 | `\StatGroupCount` | `id` | `\faststats_get_group_count:n` / `:nN` | Số phần tử/nhóm phân biệt $k$ |
| 3 | `\StatValAt` | `id`, `index`, `round` | `\faststats_get_val_at:nnn` / `:nnnN` | Giá trị $x_i$ (hoặc trung điểm $c_i$) tại vị trí `index` (1-based) |
| 4 | `\StatLabelAt` | `id`, `index` | `\faststats_get_label_at:nn` / `:nnN` | Nhãn chuỗi tại `index` (`categorical`, `series`, `grouped`) |
| 5 | `\StatFreqAt` | `id`, `index`, `round` | `\faststats_get_freq_at:nnn` / `:nnnN` | Tần số / trọng số $n_i$ tại `index` |
| 6 | `\StatRelFreqAt` | `id`, `index`, `round` | `\faststats_get_rel_freq_at:nnn` / `:nnnN` | Tần số tương đối $f_i = n_i / N$ |
| 7 | `\StatPercentAt` | `id`, `index`, `round` | `\faststats_get_percent_at:nnn` / `:nnnN` | Tỷ lệ phần trăm $100 \cdot n_i / N$ |
| 8 | `\StatCumFreqAt` | `id`, `index`, `round` | `\faststats_get_cum_freq_at:nnn` / `:nnnN` | Tần số tích lũy $F_i = \sum_{j \le i} n_j$ |
| 9 | `\StatFreqOf` | `id`, `x`, `round` | `\faststats_get_freq_of:nnn` / `:nnnN` | Tra cứu ngược tần số của giá trị `x` (trả `0` nếu không có) |
| 10 | `\StatCumFreqOf` | `id`, `x`, `round` | `\faststats_get_cum_freq_of:nnn` / `:nnnN` | Tổng tần số của các phần tử $\le x$ |
| 11 | `\StatLowerAt` | `id`, `index`, `round` | `\faststats_get_lower_at:nnn` / `:nnnN` | Đầu mút trái $a_i$ của lớp thứ `index` (`grouped`) |
| 12 | `\StatUpperAt` | `id`, `index`, `round` | `\faststats_get_upper_at:nnn` / `:nnnN` | Đầu mút phải $b_i$ của lớp thứ `index` (`grouped`) |
| 13 | `\StatBinWidthAt` | `id`, `index`, `round` | `\faststats_get_bin_width_at:nnn` / `:nnnN` | Độ rộng lớp $h_i = b_i - a_i$ (`grouped`) |
| 14 | `\StatDensityAt` | `id`, `index`, `round` | `\faststats_get_density_at:nnn` / `:nnnN` | Mật độ tần số $d_i = n_i / h_i$ (`grouped`) |

#### 4.6.2. Thước đo Xu hướng Trung tâm & Vị trí (12 Getters)
| # | Lệnh Document | Khóa hỗ trợ (`key=val`) | Hàm `expl3` (Expandable / Setter) | Ghi chú |
|---:|---|---|---|---|
| 1 | `\StatMean` | `id`, `round` | `\faststats_get_mean:nn` / `:nnN` | Số trung bình cộng $\bar{x}$ |
| 2 | `\StatGeoMean` | `id`, `round` | `\faststats_get_geo_mean:nn` / `:nnN` | Trung bình nhân (trả `NaN` nếu có $x_i \le 0$) |
| 3 | `\StatHarmonicMean` | `id`, `round` | `\faststats_get_harmonic_mean:nn` / `:nnN` | Trung bình điều hòa (trả `NaN` nếu có $x_i \le 0$) |
| 4 | `\StatTrimmedMean` | `id`, `alpha`, `round` | `\faststats_get_trimmed_mean:nnn` / `:nnnN` | TB cắt tỉa $\alpha \in [0, 0.5)$ (trả `NaN` nếu cắt hết/sai miền) |
| 5 | `\StatMedian` | `id`, `round` | `\faststats_get_median:nn` / `:nnN` | Trung vị $M_e$ (nội suy SGK Toán 11 nếu `grouped`) |
| 6 | `\StatMode` | `id`, `round` | `\faststats_get_mode:nn` / `:nnN` | Mốt $M_o$ (danh sách clist nếu đa mốt rời rạc; nội suy SGK nếu `grouped`) |
| 7 | `\StatModalClass` | `id` | `\faststats_get_modal_class:n` / `:nN` | Chuỗi khoảng lớp chứa mốt `[a_m; b_m)` (`grouped`) |
| 8 | `\StatMaxFreq` | `id`, `round` | `\faststats_get_max_freq:nn` / `:nnN` | Tần số lớn nhất $\max n_i$ |
| 9 | `\StatQuartile` | `id`, `r` (`1\|2\|3`), `round` | `\faststats_get_quartile:nnn` / `:nnnN` | Tứ phân vị $Q_r$ (theo `quantile-method=legacy\|inclusive\|exclusive`) |
| 10 | `\StatPercentile` | `id`, `p` (`0..100`), `round` | `\faststats_get_percentile:nnn` / `:nnnN` | Bách phân vị thứ $p$ |
| 11 | `\StatDecile` | `id`, `d` (`1..9`), `round` | `\faststats_get_decile:nnn` / `:nnnN` | Thập phân vị thứ $d$ ($D_d = P_{10d}$) |
| 12 | `\StatGetRaw` | `id`, `key` | `\faststats_get_raw:nn` / `:nnN` | Truy xuất giá trị thô trong `metrics_prop` bỏ qua `round` |

#### 4.6.3. Thước đo Độ phân tán, Ngoại lai & Hình dạng Phân phối (22 Getters)
| # | Lệnh Document | Khóa hỗ trợ (`key=val`) | Hàm `expl3` (Expandable / Setter) | Ghi chú |
|---:|---|---|---|---|
| 1 | `\StatMin` | `id`, `round` | `\faststats_get_min:nn` / `:nnN` | Giá trị nhỏ nhất $\min x_i$ (hoặc $a_1$) |
| 2 | `\StatMax` | `id`, `round` | `\faststats_get_max:nn` / `:nnN` | Giá trị lớn nhất $\max x_i$ (hoặc $b_k$) |
| 3 | `\StatRange` | `id`, `round` | `\faststats_get_range:nn` / `:nnN` | Khoảng biến thiên $R = \max - \min$ |
| 4 | `\StatIQR` | `id`, `round` | `\faststats_get_iqr:nn` / `:nnN` | Khoảng tứ phân vị $\Delta_Q = Q_3 - Q_1$ |
| 5 | `\StatQuartileCoeff` | `id`, `round` | `\faststats_get_quartile_coeff:nn` / `:nnN` | Hệ số tứ phân vị $(Q_3 - Q_1)/(Q_3 + Q_1)$ |
| 6 | `\StatLowerFence` | `id`, `round` | `\faststats_get_lower_fence:nn` / `:nnN` | Ngưỡng ngoại lai dưới $Q_1 - 1.5\,\text{IQR}$ |
| 7 | `\StatUpperFence` | `id`, `round` | `\faststats_get_upper_fence:nn` / `:nnN` | Ngưỡng ngoại lai trên $Q_3 + 1.5\,\text{IQR}$ |
| 8 | `\StatOutlierBounds` | `id`, `round` | `\faststats_get_outlier_bounds:nn` / `:nnN` | Cặp `{lower_fence, upper_fence}` |
| 9 | `\StatOutliers` | `id`, `round` | `\faststats_get_outliers:nn` / `:nnN` | Danh sách `clist` các giá trị ngoại lai (rỗng nếu không có) |
| 10 | `\StatOutlierCount` | `id` | `\faststats_get_outlier_count:n` / `:nN` | Số lượng giá trị ngoại lai |
| 11 | `\StatSkewness` | `id`, `round` | `\faststats_get_skewness:nn` / `:nnN` | Hệ số bất đối xứng (Skewness) |
| 12 | `\StatKurtosis` | `id`, `round` | `\faststats_get_kurtosis:nn` / `:nnN` | Độ nhọn dư (Excess Kurtosis) |
| 13 | `\StatSumX` | `id`, `round` | `\faststats_get_sum_x:nn` / `:nnN` | Tổng $\sum n_i x_i$ |
| 14 | `\StatSumXSq` | `id`, `round` | `\faststats_get_sum_x_sq:nn` / `:nnN` | Tổng bình phương $\sum n_i x_i^2$ |
| 15 | `\StatSumDevSq` | `id`, `round` | `\faststats_get_sum_dev_sq:nn` / `:nnN` | Tổng bình phương độ lệch $\sum n_i (x_i - \bar{x})^2$ |
| 16 | `\StatMAD` | `id`, `round` | `\faststats_get_mad:nn` / `:nnN` | Độ lệch tuyệt đối trung bình $\frac{1}{N}\sum n_i |x_i - \bar{x}|$ |
| 17 | `\StatVarPop` | `id`, `round` | `\faststats_get_var_pop:nn` / `:nnN` | Phương sai tổng thể $\sigma^2$ (chia $N$) |
| 18 | `\StatSDPop` | `id`, `round` | `\faststats_get_sd_pop:nn` / `:nnN` | Độ lệch chuẩn tổng thể $\sigma = \sqrt{\sigma^2}$ |
| 19 | `\StatVarSample` | `id`, `round` | `\faststats_get_var_sample:nn` / `:nnN` | Phương sai mẫu hiệu chỉnh $s^2$ (chia $N-1$) |
| 20 | `\StatSDSample` | `id`, `round` | `\faststats_get_sd_sample:nn` / `:nnN` | Độ lệch chuẩn mẫu $s = \sqrt{s^2}$ |
| 21 | `\StatSEM` | `id`, `round` | `\faststats_get_sem:nn` / `:nnN` | Sai số chuẩn $\text{SEM} = s / \sqrt{N}$ |
| 22 | `\StatCV` | `id`, `mode` (`sample`\|`pop`), `round` | `\faststats_get_cv:nnn` / `:nnnN` | Hệ số biến thiên $\text{SD}/|\bar{x}|$ (trả `NaN` khi $\bar{x}=0$) |

#### 4.6.4. Xác suất Biến ngẫu nhiên Rời rạc (`type = rv`, 9 Getters)
| # | Lệnh Document | Khóa hỗ trợ (`key=val`) | Hàm `expl3` (Expandable / Setter) | Ghi chú |
|---:|---|---|---|---|
| 1 | `\StatExpected` | `id`, `round` | `\faststats_get_expected:nn` / `:nnN` | Kỳ vọng toán $E(X)$ |
| 2 | `\StatVariance` | `id`, `round` | `\faststats_get_variance:nn` / `:nnN` | Phương sai $V(X)$ |
| 3 | `\StatStdDev` | `id`, `round` | `\faststats_get_stddev:nn` / `:nnN` | Độ lệch chuẩn $\sigma(X)$ |
| 4 | `\StatProbEq` | `id`, `x`, `round` | `\faststats_get_prob_eq:nnn` / `:nnnN` | $P(X = x)$ |
| 5 | `\StatProbLe` | `id`, `x`, `round` | `\faststats_get_prob_le:nnn` / `:nnnN` | $P(X \le x)$ |
| 6 | `\StatProbLt` | `id`, `x`, `round` | `\faststats_get_prob_lt:nnn` / `:nnnN` | $P(X < x)$ |
| 7 | `\StatProbGe` | `id`, `x`, `round` | `\faststats_get_prob_ge:nnn` / `:nnnN` | $P(X \ge x)$ |
| 8 | `\StatProbGt` | `id`, `x`, `round` | `\faststats_get_prob_gt:nnn` / `:nnnN` | $P(X > x)$ |
| 9 | `\StatProbBetween` | `id`, `a`, `b`, `round` | `\faststats_get_prob_between:nnnn` / `:nnnnN` | $P(a \le X \le b)$ |

#### 4.6.5. Tương quan & Hồi quy Tuyến tính 2 Chiều (`type = bivariate`, 13 Getters)
| # | Lệnh Document | Khóa hỗ trợ (`key=val`) | Hàm `expl3` (Expandable / Setter) | Ghi chú |
|---:|---|---|---|---|
| 1 | `\StatMeanX` | `id`, `round` | `\faststats_get_mean_x:nn` / `:nnN` | Trung bình trục $X$: $\bar{x}$ |
| 2 | `\StatMeanY` | `id`, `round` | `\faststats_get_mean_y:nn` / `:nnN` | Trung bình trục $Y$: $\bar{y}$ |
| 3 | `\StatVarX` | `id`, `mode` (`sample`\|`pop`), `round` | `\faststats_get_var_x:nnn` / `:nnnN` & `:nn` / `:nnN` | Phương sai của $X$ (`:nn` mặc định `sample`) |
| 4 | `\StatVarY` | `id`, `mode` (`sample`\|`pop`), `round` | `\faststats_get_var_y:nnn` / `:nnnN` & `:nn` / `:nnN` | Phương sai của $Y$ (`:nn` mặc định `sample`) |
| 5 | `\StatSDX` | `id`, `mode` (`sample`\|`pop`), `round` | `\faststats_get_sd_x:nnn` / `:nnnN` & `:nn` / `:nnN` | Độ lệch chuẩn của $X$ (`:nn` mặc định `sample`) |
| 6 | `\StatSDY` | `id`, `mode` (`sample`\|`pop`), `round` | `\faststats_get_sd_y:nnn` / `:nnnN` & `:nn` / `:nnN` | Độ lệch chuẩn của $Y$ (`:nn` mặc định `sample`) |
| 7 | `\StatCovPop` | `id`, `round` | `\faststats_get_cov_pop:nn` / `:nnN` | Hiệp phương sai tổng thể $\text{Cov}_{\text{pop}}(X,Y)$ |
| 8 | `\StatCovSample` | `id`, `round` | `\faststats_get_cov_sample:nn` / `:nnN` | Hiệp phương sai mẫu $\text{Cov}(X,Y)$ |
| 9 | `\StatPearsonR` | `id`, `round` | `\faststats_get_pearson_r:nn` / `:nnN` | Hệ số tương quan tuyến tính Pearson $r \in [-1, 1]$ |
| 10 | `\StatRSquared` | `id`, `round` | `\faststats_get_r_squared:nn` / `:nnN` | Hệ số xác định $R^2 = r^2$ |
| 11 | `\StatRegSlope` | `id`, `round` | `\faststats_get_reg_slope:nn` / `:nnN` | Hệ số góc đường hồi quy $\hat{y} = ax + b$ |
| 12 | `\StatRegIntercept` | `id`, `round` | `\faststats_get_reg_intercept:nn` / `:nnN` | Hệ số tự do $b$ của đường hồi quy |
| 13 | `\StatPredictY` | `id`, `x`, `round` | `\faststats_get_predict_y:nnn` / `:nnnN` | Giá trị dự báo $\hat{y}(x) = ax + b$ |

#### 4.6.6. Bảng chéo & Chuỗi Thời gian (`contingency` & `series`, 9 Getters)
| # | Lệnh Document | Khóa hỗ trợ (`key=val`) | Hàm `expl3` (Expandable / Setter) | Ghi chú |
|---:|---|---|---|---|
| 1 | `\StatRowTotal` | `id`, `row`, `round` | `\faststats_get_row_total:nnn` / `:nnnN` | Tổng biên hàng `row` (`contingency`) |
| 2 | `\StatColTotal` | `id`, `col`, `round` | `\faststats_get_col_total:nnn` / `:nnnN` | Tổng biên cột `col` (`contingency`) |
| 3 | `\StatCellAt` | `id`, `row`, `col`, `round` | `\faststats_get_cell_at:nnnn` / `:nnnnN` | Tần số quan sát tại ô `(row, col)` |
| 4 | `\StatExpectedCellAt` | `id`, `row`, `col`, `round` | `\faststats_get_expected_cell_at:nnnn` / `:nnnnN` | Tần số kỳ vọng $E_{ij} = \frac{R_i \cdot C_j}{N}$ |
| 5 | `\StatChiSquare` | `id`, `round` | `\faststats_get_chi_square:nn` / `:nnN` | Thống kê kiểm định độc lập $\chi^2$ |
| 6 | `\StatCramersV` | `id`, `round` | `\faststats_get_cramers_v:nn` / `:nnN` | Hệ số liên hợp Cramér's $V \in [0, 1]$ |
| 7 | `\StatGrowthAbs` | `id`, `from`, `to`, `round` | `\faststats_get_growth_abs:nnnn` / `:nnnnN` | Mức tăng tuyệt đối $v_{\text{to}} - v_{\text{from}}$ (`series`) |
| 8 | `\StatGrowthRate` | `id`, `from`, `to`, `round` | `\faststats_get_growth_rate:nnnn` / `:nnnnN` | Tốc độ tăng `%` (trả `NaN` nếu $v_{\text{from}} = 0$) |
| 9 | `\StatCAGR` | `id`, `round` | `\faststats_get_cagr:nn` / `:nnN` | Tăng trưởng kép bình quân năm `%` |

#### 4.6.7. Truy xuất Lô, Biểu thức Inline & Symbolic Steps (6 Lệnh)
| # | Lệnh Document | Khóa hỗ trợ (`key=val`) | Hàm `expl3` | Ghi chú |
|---:|---|---|---|---|
| 1 | `\StatGetMetrics` | `id`, `keys` (`clist`), `round` | `\faststats_get_metrics:nnn` | Trả về `clist` giá trị nhiều chỉ số cùng lúc |
| 2 | `\StatExprMean` | `id` | `\faststats_expr_mean:n` | Chuỗi toán học `\frac{x_1+\dots}{N}` chưa rút gọn |
| 3 | `\StatExprVarPop` | `id` | `\faststats_expr_var_pop:n` | Chuỗi biểu thức thế số phương sai tổng thể |
| 4 | `\StatExprMedian` | `id` | `\faststats_expr_median:n` | Chuỗi biểu thức nội suy trung vị |
| 5 | `\StatExprQuartile` | `id`, `r` (`1\|2\|3`), `q` | `\faststats_expr_quartile:nn` | Chuỗi biểu thức nội suy tứ phân vị $Q_r$ |
| 6 | `\StatExportSymbolicSteps` | `id`, `key`, `format`, `round` | `\faststats_export_symbolic_steps:nnnn` / `:nnnnN` | Xuất bước thế số LaTeX chi tiết (`mean`, `var_pop`, `median`, `q1`..`q3`) |

**Ví dụ tối thiểu (MWE 4.6 — Getters, Hồi quy & Truy xuất lô):**
```latex
\documentclass{article}
\usepackage{faststats}
\begin{document}
\StatCreateRaw{id=diem_lop, values={5, 6, 7, 8, 9, 10}}
Tóm tắt ($n, \bar{x}, M_e, \sigma$):
\StatGetMetrics{id=diem_lop, keys={n, mean, median, sd_pop}, round=2}.

\StatCreateBivariate{id=xy2, data={1/3, 2/5, 3/7, 4/9}}
Trọng tâm $G(\StatMeanX{xy2}; \StatMeanY{xy2})$,
hệ số góc $a = \StatRegSlope{xy2}$, dự báo tại $x=5$: $\StatPredictY{id=xy2, x=5}$.
\end{document}
```

---

<a id="sec-5-access"></a>
## 5. Hợp đồng Truy xuất Dữ liệu (`Val` · `Print` · `Get` · `Iterators` · `IR`)

File cài đặt: `src/faststats-m2-irexport.code.tex` (**17 lệnh**: 4 Iterators + 13 IR Exports, kết hợp với `\StatExportSymbolicSteps` ở mục `4.6.7` tạo thành 18 API xuất/lặp).

### 5.1. Nguyên tắc Expandable vs Protected Setter (`:...N`)
- **Mọi getter đơn trị (`4.6.1`–`4.6.6`) và 13 lệnh IR Export (`5.3`)** đều là **Expandable**, có thể nhúng thẳng vào `\edef`, `\tl_set:Nx` hoặc `coordinates { \StatExportCoords{...} }`.
- **Truy xuất lô & thô:** Dùng `\StatGetMetrics{id=..., keys={...}, round=...}` để đọc nhiều chỉ số một lần dưới dạng `clist`, hoặc `\StatGetRaw{id=..., key=...}` để bỏ qua `round`.
- **Bộ lặp cấu trúc (`5.2`)** dùng `\NewDocumentCommand` (Protected) và nhận `<body>` chứa tham số `#1`, `#2`, ... tùy theo kiểu dataset.

### 5.1.1. Mặt tiền Truy xuất Thống nhất (`Val` · `Print` · `Get`, `design-013` N2)
| Lệnh chuẩn | Cú pháp | Hành vi |
|---|---|---|
| `\StatVal` | `\StatVal{<id>.<metric>}` | *(Expandable)* Đọc trực tiếp giá trị thô trong `metrics_prop` (vd `\StatVal{diem.mean}`). |
| `\StatPrint` | `\StatPrint[round=<n>]{<id>.<metric>}` | In giá trị chỉ số đã định dạng theo `round` (hoặc metadata mặc định của dataset). |
| `\StatGet` | `\StatGet[round=<n>]{<id>.<metric>}{\macro}` | Gán giá trị đã định dạng vào `\macro` để tái sử dụng trong văn bản/TikZ. |

<a id="sec-5-2"></a>
### 5.2. Bộ lặp Duyệt Cấu trúc (4 Structural Iterators — Protected)
| # | Lệnh Document | Cú pháp & Khóa | Hàm `expl3` | Tham số truyền vào `<body>` |
|---:|---|---|---|---|
| 1 | `\StatMapRows` | `\StatMapRows{id=..., round=...}{<body>}` | `\faststats_map_rows:nnn` | `#1` (index), `#2` (nhãn/khoảng/giá trị), `#3` (tần số/giá trị), `#4` (tần suất/`%`/phụ) |
| 2 | `\StatMapCells` | `\StatMapCells{id=..., round=...}{<body>}` | `\faststats_map_cells:nnn` | `#1` (row idx), `#2` (col idx), `#3` (row lbl), `#4` (col lbl), `#5` (giá trị) |
| 3 | `\StatMapMultiSeries` | `\StatMapMultiSeries{id=..., round=...}{<body>}` | `\faststats_map_multiseries:nnn` | `#1` (index chuỗi), `#2` (tên chuỗi), `#3` (`clist` giá trị) |
| 4 | `\StatMapBivariate` | `\StatMapBivariate{id=..., round=...}{<body>}` | `\faststats_map_bivariate:nnn` | `#1` (index), `#2` ($x_i$), `#3` ($y_i$), `#4` ($w_i$) |

**Ví dụ tối thiểu (MWE 5.2):**
```latex
\documentclass{article}
\usepackage{faststats}
\begin{document}
\StatCreateGroupedUniform{id=bang_g, start=0, width=10, weights={4, 12, 16, 8}}
\begin{tabular}{cccc}
\hline
Khoảng & Tần số & Trung điểm & Tích lũy \\
\hline
\StatMapRows{id=bang_g, round=1}{$#2$ & #3 & #4 & #6 \tabularnewline}
\hline
\end{tabular}
\end{document}
```

<a id="sec-5-3"></a>
### 5.3. Xuất Tầng Trung gian IR (13 IR Exports — Expandable)
Mọi lệnh dưới đây đều có biến thể setter `:...N`.

| # | Lệnh Document | Khóa hỗ trợ (`key=val`) | Hàm `expl3` (Expandable / Setter) | Đầu ra IR |
|---:|---|---|---|---|
| 1 | `\StatExportCoords` | `id`, `y` (`freq`\|`rel_freq`\|`percent`\|`density`\|`cum_freq`), `x` (`val`\|`mid`), `round` | `\faststats_export_coords:nnnn` / `:nnnnN` | Chuỗi `(x1,y1) (x2,y2) ...` |
| 2 | `\StatExportHistRects` | `id`, `y` (`freq`\|`density`\|`rel_freq`), `round` | `\faststats_export_hist_rects:nnn` / `:nnnN` | Danh sách `{a_i, b_i, y_i}` cho Histogram |
| 3 | `\StatExportOgiveCoords` | `id`, `y` (`cum_freq`\|`cum_rel_freq`\|`cum_percent`), `round` | `\faststats_export_ogive_coords:nnn` / `:nnnN` | Tọa độ đường cong tích lũy `(b_i, F_i)` |
| 4 | `\StatExportFreqPolygon` | `id`, `y` (`freq`\|`density`\|`rel_freq`), `anchor` (`bounds`\|`outer`), `round` | `\faststats_export_freq_polygon:nnnn` / `:nnn` / `:nnnN` | Tọa độ đa giác tần số có neo 2 đầu |
| 5 | `\StatExportStepCDF` | `id`, `round` | `\faststats_export_step_cdf:nn` / `:nnN` | Các đoạn bậc thang hàm phân phối $F(x)$ |
| 6 | `\StatExportBoxSummary` | `id`, `mode` (`tukey`\|`minmax`), `round` | `\faststats_export_box_summary:nnn` / `:nnnN` | Bộ 5 số tóm tắt `{min/lf, Q1, Q2, Q3, max/uf}` |
| 7 | `\StatExportPieAngles` | `id`, `start`, `round` | `\faststats_export_pie_angles:nnn` / `:nnnN` | Danh sách cung `{nhãn, góc_đầu, góc_cuối, %}` |
| 8 | `\StatExportScatterCoords` | `id`, `round` | `\faststats_export_scatter_coords:nn` / `:nnN` | Chuỗi tọa độ `(x_i, y_i)` biểu đồ tán xạ |
| 9 | `\StatExportRegressionSegment` | `id`, `xmin`, `xmax`, `round` | `\faststats_export_regression_segment:nnnn` / `:nnnnN` | Đoạn thẳng hồi quy `(xmin, y1) (xmax, y2)` |
| 10 | `\StatExportDelimited` | `id`, `col_sep`, `row_sep`, `fields`, `round` | `\faststats_export_delimited:nnnnn` / `:nnnnnN` | Chuỗi bảng phân cách tùy biến (LaTeX/CSV) |
| 11 | `\StatExportContingencyMatrix` | `id`, `include_margins`, `round` | `\faststats_export_contingency_matrix:nnn` / `:nn` / `:nnN` | Ma trận bảng chéo $R \times C$ |
| 12 | `\StatExportTickSpecs` | `id`, `mode` (`edges`\|`midpoints`\|`labels`), `round` | `\faststats_export_tick_specs:nnn` / `:nnnN` | Danh sách vị trí vạch chia & nhãn trục |
| 13 | `\StatExportForPlotEngine` | `id`, `kind` (`hist`\|`ogive`\|`box`\|`pie`\|`scatter`), `round` | `\faststats_export_for_plot_engine:nnn` / `:nnnN` | Gói tham số `key=value` cho gói vẽ đồ thị |

**Ví dụ tối thiểu (MWE 5.3):**
```latex
\documentclass{article}
\usepackage{faststats}
\begin{document}
\StatCreateFreq{id=ex_c, data={5/4, 6/8, 7/12}}
Tọa độ tần số: \texttt{\StatExportCoords{id=ex_c, y=freq}}.\\
Tọa độ phần trăm: \texttt{\StatExportCoords{id=ex_c, y=percent, round=1}}.
\end{document}
```

---

<a id="sec-6-drivers"></a>
## 6. Tầng Trình bày, Khảo thí & Đồ họa (`drivers/fastplots.sty`)

Đặc tả kiến trúc chi tiết xem tại [design-002_2026-11-18_fastplots-frontend-api-specification.md](../design/design-002_2026-11-18_fastplots-frontend-api-specification.md). Gói `drivers/fastplots.sty` tiêu thụ trực tiếp IR từ `src/faststats-m2-irexport.code.tex` qua 3 phân hệ: `fastplots-autoscale.code.tex`, `fastplots-themes.code.tex`, và `fastplots-charts.code.tex`.

### 6.1. Bảng Lệnh Biểu đồ, Bộ lặp & Theme
| Nhóm | Lệnh (`drivers/fastplots*.code.tex`) | Khóa chính (`fastplots / chart` & `fastplots / axis`) | Chức năng |
|---|---|---|---|
| **Vẽ biểu đồ cấp cao** | `\StatPlotHistogram`, `\StatPlotOgive`, `\StatPlotPie`, `\StatPlotScatter`, `\StatPlotStepCDF`, `\StatPlotCoords` | `theme`, `y`, `width`, `height`, `xlabel`, `ylabel`, `title`, `show values`, `polygon`, `show quartiles`, `show points`, `regression`, `show eq`, `show jumps`, `radius`, `donut`, `start angle`, `label mode`, `legend`, `round` | Vẽ trực tiếp Histogram, Ogive, Biểu đồ tròn/Donut, Tán xạ + hồi quy, Step-CDF và tọa độ tổng quát |
| **Bộ lặp & ánh xạ vẽ** | `\StatMapHistRects`, `\StatMapPieSlices`, `\StatMapStepCDF` | `id`, `y`, `start`, `round` (`fastplots / map`) | Duyệt từng phần tử IR để tùy biến hình vẽ TikZ |
| **Quản lý Theme** | ``\StatTheme`, `\StatDefineTheme`, `\StatThemeStyle` | `canvas`, `palette`, `bar style`, `axis` (`fastplots / theme_def`) | Chọn, định nghĩa, truy xuất màu/pattern theo theme và đồng bộ canvas (5 theme dựng sẵn gồm `sgk_bw`, `modern_flat`, `cornell_pastel`, `blueprint_dark`, `handdrawn_sketch`) |

> **Ghi chú hội tụ (P2):** 6 helper nội bộ trước đây (`\fp@draw@...`) đã được chuyển sang chuẩn `expl3` (`\__fastplots_draw_...`), không còn lộ ký tự `@` ra lớp người dùng.

### 6.2. Ví dụ tối thiểu (MWE 6 — Vẽ Histogram & Ogive tự động)
```latex
\documentclass{article}
\usepackage{fastplots}
\begin{document}
\StatCreateGroupedUniform{id=diem_thi, start=0, width=2, weights={4, 10, 16, 8, 2}}
\StatPlotHistogram[theme=sgk_bw, polygon=true, width=7.2cm, height=4.2cm,
  xlabel={Điểm}, ylabel={Tần số}]{diem_thi}
\StatPlotOgive[theme=modern_flat, show quartiles=true, width=10cm, height=4.2cm,
  xlabel={Điểm thi}, ylabel={Tần số tích lũy}]{diem_thi}
\end{document}
```

---

### 6.3. Bảng Đồng bộ Lệnh Vẽ & Theme Chuẩn (`design-013` — Phương án A)
| Nhóm | Lệnh chuẩn mới (`\Stat*`) | Lệnh cũ tương thích |
|---|---|---|
| **Theme** | `\StatTheme`, `\StatDefineTheme`, `\StatThemeStyle` | *(Đã loại bỏ `\StatPlot*`, `\FastPlot*`)* |
| **Vẽ biểu đồ** | `\StatDrawHistogram`, `\StatDrawOgive`, `\StatDrawPie`, `\StatDrawScatter`, `\StatDrawStepCDF`, `\StatDrawCoords` | `\StatPlotHistogram`, `\StatPlotOgive`, `\StatPlotPie`, `\StatPlotScatter`, `\StatPlotStepCDF`, `\StatPlotCoords` |

---

### Chuẩn Theme & Cầu nối `.cls` (`design-015`)
- **Bộ 4+1 Theme chuẩn (`kebab-case`, tự nhận `_` → `-`):** `sgk-vietnam` (mặc định), `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, và `class-sync`.
- **API thống nhất:** `\StatTheme{<tên>}` (đổi cục bộ trong nhóm TeX), `\StatTheme*{<tên>}` (đổi toàn cục), và `\StatDefineTheme{<tên>}[<base>]{<keys>}` (kế thừa từ `<base>`, mặc định `sgk-vietnam`).
- **Cầu nối `.cls` (`class-sync`):** Khi bộ thiết kế sách `.cls` định nghĩa Layer 1 Semantic Tokens (`tcCanvas`, `tcInk`, `tcPrimary`, `tcSecondary`, `tcAccent`, `tcHighlight`, `tcMuted`, `tcAxis`, `tcGrid`, `\tcClassBWMode`, `\tcClassLineWidth`, `\tcClassLabelFont`) và đặt `\tcClassThemeActive`, gói tự động đồng bộ theo `.cls` tại `begindocument`.
- **Khóa `kebab-case` chuẩn hóa (giữ alias cũ):** `canvas-bg`, `bar-style`, `line-style`, `show-values`, `show-quartiles`, `show-points`, `show-eq`, `show-jumps`, `start-angle`, `label-mode`.

<a id="sec-7-diagnostics"></a>
## 7. Danh mục Mã Chẩn đoán (`l3msg`)

### 7.1. 50 mã thuộc module `faststats` (`src/faststats-kernel.code.tex`)
- **Nhóm Tồn tại & Cấu trúc Đầu vào (11):** `dataset-not-found`, `dataset-already-exists`, `empty-input`, `invalid-fp`, `malformed-pair`, `malformed-triplet`, `ambiguous-slash`, `malformed-table`, `length-mismatch`, `empty-label`, `missing-required-key`.
- **Nhóm Trọng số & Xác suất (7):** `negative-weight`, `zero-total-weight`, `non-monotonic-cumfreq`, `invalid-probability`, `rv-sum-mismatch`, `relfreq-sum-mismatch`, `non-integer-weight`.
- **Nhóm Khoảng Ghép nhóm & Biên (9):** `invalid-interval`, `overlapping-bins`, `non-contiguous-bins`, `cannot-infer-width`, `bounds-count-mismatch`, `non-increasing-bounds`, `zero-iqr-fd`, `duplicate-quantile-edges`, `bin-mismatch`.
- **Nhóm Tương thích, Meta & Khởi tạo (7):** `incompatible-type`, `unknown-meta-key`, `invalid-option`, `integrity-check-failed`, `invalid-repeat-count`, `invalid-step`, `range-overflow`.
- **Nhóm Toán học & Kiểm đếm / Lọc / Chuỗi / Ma trận (16):** `invalid-tally-char`, `division-by-zero`, `multimodal-grouped`, `missing-placeholder-count`, `invalid-domain`, `insufficient-points`, `matrix-dim-mismatch`, `degenerate-scale`, `zero-variance`, `zero-range`, `empty-after-filter`, `invalid-slice-range`, `duplicate-series-label`, `rebin-count-mismatch`, `series-not-found`, `label-not-found`.

### 7.2. 7 mã thuộc module `fastplots` (`drivers/fastplots.sty`)
- `dataset-not-found`, `empty-dataset`, `incompatible-type`, `invalid-bounds`, `invalid-donut-ratio`, `degenerate-regression`, `unknown-theme`.

---

<a id="sec-8-pitfalls"></a>
## 8. Bẫy Thường gặp, Giới hạn & Tương thích

### 8.1. Lưu ý sử dụng & Giới hạn kỹ thuật
1. **Giới hạn `range-overflow`:** `\StatCreateRawRange` giới hạn tối đa `10000` phần tử để bảo vệ bộ nhớ TeX.
2. **Phân số trong cặp `x/w`:** Khi `x` là phân số, phải bọc ngoặc nhọn phần giá trị (ví dụ `{1/2}/5`) để tránh lỗi tách dấu `/` (`ambiguous-slash`).
3. **Biến thiên `quantile-method`:** Mặc định là `legacy` (chuẩn SGK Toán 10 VN); khi đối chiếu với Excel/R/SciPy hãy đặt `quantile-method=inclusive` hoặc `exclusive` qua `\StatSetMeta` / `\StatSetDefaultMeta`.
4. **Cẩn trọng trên Windows NTFS:** Tệp chính là `src/faststats.sty`; trên Windows vẫn nạp được với `\usepackage{fastStats}`, nhưng nên viết `\usepackage{faststats}` chữ thường để tương thích Linux/macOS/CTAN.
5. **Tương thích engine:** Đã kiểm thử trên `pdflatex`, `xelatex`, `lualatex`.

### 8.2. Xác nhận Độ phủ Tài liệu Người dùng
| Hạng mục | Phạm vi | Trạng thái |
|---|---|---|
| Lệnh công khai (`qa/check_api.py`) | `203/203` định nghĩa `\New*DocumentCommand` / `\NewCommandCopy` (`src/` + `drivers/`) + 85 Getters & `\StatVal`/`\StatPrint`/`\StatGet` | ✅ 100% |
| Ví dụ thực hành (MWE) | Đầy đủ MWE cho các nhóm `4.1`–`4.6`, `5.2`–`5.3` và `6.` | ✅ Đầy đủ |
| Mã chẩn đoán (`l3msg`) | `50` mã `faststats` + `7` mã `fastplots` | ✅ 100% |
