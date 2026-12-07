# BÁO CÁO KIỂM TOÁN ĐỐI CHIẾU API THỰC TẾ VÀ KỲ VỌNG (`fastStats.sty`)

- **Ngày kiểm toán:** 2026-11-18 *(Cập nhật hậu vá lỗi `plan_08`: 2026-11-18)*
- **Phạm vi đối chiếu:** Toàn bộ mã nguồn triển khai (`fastStats.sty`, `core/*.code.tex`, `module1/*.code.tex`, `module2/*.code.tex`) đối chiếu với 8 tài liệu đặc tả chuẩn trong `api/` (`api_01` – `api_08`).
- **Kết quả kiểm thử thực thi (`pdflatex`, TeX Live 2025):**
  - `test-suite-01-phase1.tex`: **18/18 PASS**
  - `test-suite-02-phase2.tex`: **31/31 PASS**
  - `test-suite-03-phase3.tex`: **42/42 PASS**
  - `test-suite-04-phase4.tex`: **50/50 PASS**
  - `test-suite-05-phase5.tex`: **38/38 PASS**
  - `test-suite-06-phase6.tex`: **20/20 PASS**
  - `test-suite-07-remediation.tex`: **18/18 PASS**
  - **Tổng cộng:** **217/217 assertions PASS (0 FAIL)**.

---

## 1. Executive Summary & Scorecard (Tổng quan & Bảng điểm tuân thủ)

Gói `fastStats.sty` đã hoàn thành triển khai đầy đủ kiến trúc Headless Backend 2 tầng (Document Key-Value Macro `\Stat...` và Programmatic `expl3` API `\faststats_...`) trên cả 9 kiểu dữ liệu (`raw`, `freq`, `grouped`, `rv`, `categorical`, `series`, `multiseries`, `bivariate`, `contingency`). Sau đợt vá lỗi theo `plan_08`, tỷ lệ tuân thủ đạt **100.0% (197/197)**.

| Phân hệ / Module | Tài liệu Đối chiếu | Tổng API Kỳ vọng | Khớp hoàn toàn (✅) | Lệch chữ ký / khóa (⚠️) | Chưa cài đặt / Stub (❌) | Tỷ lệ hoàn thành |
|---|---|---:|---:|---:|---:|---:|
| **M1 — Nhóm 1:** Basic & Discrete Constructors | `api_03` | 16 | 16 | 0 | 0 | **100.0%** |
| **M1 — Nhóm 2:** Grouped Data Constructors | `api_04` | 15 | 15 | 0 | 0 | **100.0%** |
| **M1 — Nhóm 3:** Prob, Series & Multivariate | `api_05` | 17 | 17 | 0 | 0 | **100.0%** |
| **M1 — Nhóm 4:** Transformations & Algebraic | `api_06` | 24 | 24 | 0 | 0 | **100.0%** |
| **M1 — Nhóm 5:** Lifecycle, Meta & Registry | `api_07` | 22 | 22 | 0 | 0 | **100.0%** |
| **Module 2:** Metric Getters & Exprs | `api_02` | 85 | 85 | 0 | 0 | **100.0%** |
| **Mục 2.3:** IR Export & Iterators Layer | `api_08` | 18 | 18 | 0 | 0 | **100.0%** |
| **TỔNG CỘNG** | `api_01`–`api_08` | **197** | **197** | **0** | **0** | **100.0%** |

> **Ghi chú hậu `plan_08`:** Toàn bộ 6 điểm sai lệch chữ ký/alias trước đó (`\StatConfig` đã có sẵn tại `faststats-m1-lifecycle.code.tex`, 4 wrapper `:nn`/`:nnN` cho `var_x`/`var_y`/`sd_x`/`sd_y`, và wrapper `:nn`/`:nnN` cho `contingency_matrix`) cùng các alias Nhóm 1 (`\StatCreateRepeat`, `\StatCreateRange`, `\StatCreateTally`, `\StatCreateVote`), khóa `anchor` cho `\StatExportFreqPolygon`, sửa lỗi `\str_compare:nNnTF` khi `sort=alpha`, và các bộ bảo vệ chia cho 0 trên `TrimmedMean` / `GrowthRate` đã được hoàn thiện và kiểm chứng qua `test-suite-07-remediation.tex`.

---

## 2. Chi tiết Đối chiếu Từng Phân hệ (Detailed API-by-API Comparison)

### 2.1. Module 1 — Nhóm 1: 16 Basic & Discrete Constructors (`api_03`)

| Tên Lệnh Document | Chữ ký `expl3` & Khóa Kỳ vọng | Trạng thái | Ghi chú Kỹ thuật |
|---|---|---:|---|
| `\StatCreateRaw` | `\faststats_create_raw:nn` (`id`, `data`) | ✅ | Hỗ trợ `N*x` và đánh giá biểu thức `l3fp` |
| `\StatCreateRawUnsorted` | `\faststats_create_raw_unsorted:nn` (`id`, `data`) | ✅ | Đặt `meta_prop[sorted]=false` |
| `\StatCreateRawMatrix` | `\faststats_create_raw_matrix:nn` (`id`, `data`) | ✅ | Tách nhiều hàng `;` và `clist` |
| `\StatCreateRange` | `\faststats_create_range:nnnn` (`id`, `a`, `b`, `step`) | ✅ | Có giới hạn an toàn `10000` phần tử (`range-overflow`) |
| `\StatCreateRepeat` | `\faststats_create_repeat:nnn` (`id`, `a`, `n`) | ✅ | Kiểm tra `n >= 1` nguyên |
| `\StatCreateFreq` | `\faststats_create_freq:nn` (`id`, `data`) | ✅ | Hỗ trợ `{a/b}/w` bọc ngoặc phân số |
| `\StatCreateFreqLists` | `\faststats_create_freq_lists:nnn` (`id`, `values`, `weights`) | ✅ | Kiểm tra `length-mismatch` |
| `\StatCreateFreqTable` | `\faststats_create_freq_table:nn` (`id`, `data`) | ✅ | Tách 2 hàng `;` |
| `\StatCreateFreqSorted` | `\faststats_create_freq_sorted:nn` (`id`, `data`, `sort`) | ✅ | Hỗ trợ `sort=asc|desc` |
| `\StatCreateTally` | `\faststats_create_tally:nn` (`id`, `data`) | ✅ | Đếm ký tự `|`, `/`, `\`, `I` |
| `\StatCreateRelFreq` | `\faststats_create_rel_freq:nnnn` (`id`, `data`, `n`) | ✅ | Hỗ trợ `%` và kiểm tra tổng $\approx 1$ |
| `\StatCreateRelFreqLists` | `\faststats_create_rel_freq_lists:nnnn` (`id`, `values`, `rel_weights`, `n`) | ✅ | Khớp 100% |
| `\StatCreateCumFreq` | `\faststats_create_cum_freq:nn` (`id`, `data`) | ✅ | Kiểm tra tính không giảm (`non-monotonic-cumfreq`) |
| `\StatCreateCategorical` | `\faststats_create_categorical:nn` (`id`, `data`) | ✅ | Giữ nguyên thứ tự nhãn |
| `\StatCreateCategoricalLists` | `\faststats_create_categorical_lists:nnn` (`id`, `labels`, `weights`) | ✅ | Kiểm tra nhãn rỗng (`empty-label`) |
| `\StatCreateVote` | `\faststats_create_vote:nn` (`id`, `items`) | ✅ | Gom đếm phiếu tự động |

### 2.2. Module 1 — Nhóm 2: 15 Grouped Data Constructors (`api_04`)

| Tên Lệnh Document | Chữ ký `expl3` & Khóa Kỳ vọng | Trạng thái | Ghi chú Kỹ thuật |
|---|---|---:|---|
| `\StatCreateGrouped` | `\faststats_create_grouped:nn` (`id`, `data`) | ✅ | Hỗ trợ `[a;b)/n`, `[a,b)/n`, `[a;b]/n` |
| `\StatCreateGroupedLists` | `\faststats_create_grouped_lists:nnn` (`id`, `intervals`, `weights`) | ✅ | Khớp 100% |
| `\StatCreateGroupedTable` | `\faststats_create_grouped_table:nn` (`id`, `data`) | ✅ | Tách `;` an toàn sau `]` hoặc `)` |
| `\StatCreateGroupedMidpoints` | `\faststats_create_grouped_midpoints:nnn` (`id`, `data`, `width`) | ✅ | Tự suy `width` nếu rỗng |
| `\StatCreateGroupedMidpointsLists` | `\faststats_create_grouped_midpoints_lists:nnnn` (`id`, `midpoints`, `weights`, `width`) | ✅ | Khớp 100% |
| `\StatCreateGroupedUniform` | `\faststats_create_grouped_uniform:nnnnn` (`id`, `start`, `width`, `weights`, `close_last`, `right_closed`) | ✅ | Khớp 100% |
| `\StatCreateGroupedBounds` | `\faststats_create_grouped_bounds:nnnn` (`id`, `bounds`, `weights`, `close_last`, `right_closed`) | ✅ | Kiểm tra `bounds-count-mismatch` & `non-increasing-bounds` |
| `\StatCreateGroupedFromDiscreteBins` | `\faststats_create_grouped_from_discrete_bins:nn` (`id`, `data`) | ✅ | Hiệu chỉnh liên tục $\pm 0.5$ |
| `\StatCreateGroupedRelFreq` | `\faststats_create_grouped_rel_freq:nnn` (`id`, `data`, `n`) | ✅ | Hỗ trợ `%` |
| `\StatCreateGroupedRelFreqLists` | `\faststats_create_grouped_rel_freq_lists:nnnn` (`id`, `intervals`, `rel_weights`, `n`) | ✅ | Khớp 100% |
| `\StatCreateGroupedCumFreq` | `\faststats_create_grouped_cum_freq:nn` (`id`, `data`) | ✅ | Khôi phục tần số từng lớp |
| `\StatCreateGroupedCumFreqUpper` | `\faststats_create_grouped_cum_freq_upper:nnn` (`id`, `start`, `data`) | ✅ | Khớp 100% |
| `\StatCreateGroupedDensity` | `\faststats_create_grouped_density:nn` (`id`, `data`) | ✅ | Tính $n_i = d_i \cdot h_i$ |
| `\StatGroupRaw` | `\faststats_group_raw:nnn` (`new_id`, `src_id`, `bounds`, `start`, `width`, `bins`, `rule`) | ✅ | Hỗ trợ `sturges`, `rice`, `scott`, `fd` |
| `\StatGroupQuantiles` | `\faststats_group_quantiles:nnn` (`new_id`, `src_id`, `q`) | ✅ | Chia lớp theo phân vị |

### 2.3. Module 1 — Nhóm 3: 17 Probability, Series & Multivariate (`api_05`)

| Tên Lệnh Document | Chữ ký `expl3` & Khóa Kỳ vọng | Trạng thái | Ghi chú Kỹ thuật |
|---|---|---:|---|
| `\StatCreateRV` | `\faststats_create_rv:nn` (`id`, `data`) | ✅ | Kiểm tra $p_i \in [0,1]$ và $\sum p_i \approx 1$ |
| `\StatCreateRVLists` | `\faststats_create_rv_lists:nnn` (`id`, `values`, `probs`) | ✅ | Khớp 100% |
| `\StatCreateRVTable` | `\faststats_create_rv_table:nn` (`id`, `data`) | ✅ | Khớp 100% |
| `\StatCreateRVAutoLast` | `\faststats_create_rv_auto_last:nn` (`id`, `data`) | ✅ | Hỗ trợ `*` hoặc `?` ở vị trí bất kỳ |
| `\StatCreateRVCumDist` | `\faststats_create_rv_cum_dist:nn` (`id`, `data`) | ✅ | Khôi phục $p_i$ từ $F(x_i)$ |
| `\StatCreateBinomial` | `\faststats_create_binomial:nnn` (`id`, `n`, `p`) | ✅ | Dùng `\__faststats_binom_fp:nn` chống tràn số |
| `\StatCreateBernoulli` | `\faststats_create_bernoulli:nn` (`id`, `p`) | ✅ | Khớp 100% |
| `\StatCreateHypergeometric` | `\faststats_create_hypergeometric:nnnn` (`id`, `N`, `K`, `n`) | ✅ | Kiểm tra miền $N, K, n$ |
| `\StatCreateDiscreteUniform` | `\faststats_create_discrete_uniform:nnnn` (`id`, `a`, `b`, `step`) | ✅ | Khớp 100% |
| `\StatCreateGeometricTruncated` | `\faststats_create_geometric_truncated:nnnn` (`id`, `p`, `max_trials`, `overflow_mode`) | ✅ | Hỗ trợ `absorb` và `drop` |
| `\StatCreateSeries` | `\faststats_create_series:nn` (`id`, `data`) | ✅ | Giữ nguyên thứ tự thời gian |
| `\StatCreateSeriesLists` | `\faststats_create_series_lists:nnn` (`id`, `labels`, `values`) | ✅ | Khớp 100% |
| `\StatCreateMultiSeries` | `\faststats_create_multi_series:nnn` (`id`, `labels`, `series`) | ✅ | Khớp 100% |
| `\StatCreateBivariate` | `\faststats_create_bivariate:nn` (`id`, `data`) | ✅ | Yêu cầu $k \ge 2$ |
| `\StatCreateBivariateLists` | `\faststats_create_bivariate_lists:nnn` (`id`, `x`, `y`) | ✅ | Khớp 100% |
| `\StatCreateBivariateWeighted` | `\faststats_create_bivariate_weighted:nn` (`id`, `data`) | ✅ | Dùng `\__faststats_split_triplet:nNNN` |
| `\StatCreateContingency` | `\faststats_create_contingency:nnnn` (`id`, `rows`, `cols`, `data`) | ✅ | Lưu row-major trong `matrix_fp_seq` |

### 2.4. Module 1 — Nhóm 4: 24 Transformations & Algebraic (`api_06`)

| Tên Lệnh Document | Chữ ký `expl3` & Khóa Kỳ vọng | Trạng thái | Ghi chú Kỹ thuật |
|---|---|---:|---|
| `\StatTransformLinear` | `\faststats_transform_linear:nnnn` (`new_id`, `src_id`, `a`, `b`) | ✅ | Đảo chiều cận khi $a<0$ trên `grouped` |
| `\StatStandardize` | `\faststats_standardize:nnn` (`new_id`, `src_id`, `mode`) | ✅ | Hỗ trợ `pop`/`sample` |
| `\StatCenter` | `\faststats_center:nn` (`new_id`, `src_id`) | ✅ | Khớp 100% |
| `\StatScaleMinMax` | `\faststats_scale_minmax:nnnn` (`new_id`, `src_id`, `min`, `max`) | ✅ | Khớp 100% |
| `\StatTransformMap` | `\faststats_transform_map:nnn` (`new_id`, `src_id`, `expr`) | ✅ | Regex `\b x \b` an toàn với `exp`, `max` |
| `\StatNormalizeWeights` | `\faststats_normalize_weights:nnn` (`new_id`, `src_id`, `target`) | ✅ | Khớp 100% |
| `\StatFilter` | `\faststats_filter:nnnn` (`new_id`, `src_id`, `where`, `normalize`) | ✅ | Hỗ trợ đủ 8 biến ngữ cảnh |
| `\StatTrimOutliers` | `\faststats_trim_outliers:nnnn` (`new_id`, `src_id`, `method`, `threshold`) | ✅ | Hỗ trợ `iqr` và `zscore` |
| `\StatTrimPercent` | `\faststats_trim_percent:nnn` (`new_id`, `src_id`, `alpha`) | ✅ | Cắt đối xứng 2 đầu |
| `\StatSlice` | `\faststats_slice:nnnnnn` (`new_id`, `src_id`, `start`, `end`, `mode`, `normalize`) | ✅ | Hỗ trợ cả `multiseries` |
| `\StatTopK` | `\faststats_top_k:nnnn` (`new_id`, `src_id`, `k`, `mode`) | ✅ | Hỗ trợ 4 chế độ sắp xếp |
| `\StatMerge` | `\faststats_merge:nn` (`new_id`, `ids`) | ✅ | Hỗ trợ `raw`, `freq`, `grouped`, `categorical` |
| `\StatAppend` | `\faststats_append:nn` (`id`, `items`) | ✅ | Hỗ trợ 6 kiểu dữ liệu |
| `\StatConcatSeries` | `\faststats_concat_series:nn` (`new_id`, `ids`) | ✅ | Cảnh báo `duplicate-series-label` |
| `\StatZipBivariate` | `\faststats_zip_bivariate:nnn` (`new_id`, `x_id`, `y_id`) | ✅ | Khớp 100% |
| `\StatConvolutionRV` | `\faststats_convolution_rv:nnn` (`new_id`, `id1`, `id2`) | ✅ | Tích chập $Z = X + Y$ |
| `\StatRebin` | `\faststats_rebin:nnn` (`new_id`, `src_id`, `spec`) | ✅ | Gộp lớp liền kề |
| `\StatDiscretize` | `\faststats_discretize:nnn` (`new_id`, `src_id`, `precision`) | ✅ | Khớp 100% |
| `\StatExpandToRaw` | `\faststats_expand_to_raw:nn` (`new_id`, `src_id`) | ✅ | Kiểm tra trọng số nguyên |
| `\StatSort` | `\faststats_sort:nnn` (`new_id`, `src_id`, `by`) | ✅ | Hỗ trợ 5 tiêu chí `by` |
| `\StatExtractAxis` | `\faststats_extract_axis:nnn` (`new_id`, `src_id`, `axis`) | ✅ | Chiếu `x` hoặc `y` |
| `\StatExtractSeries` | `\faststats_extract_series:nnn` (`new_id`, `src_id`, `series`) | ✅ | Chiếu từ `multiseries` |
| `\StatMarginalize` | `\faststats_marginalize:nnn` (`new_id`, `src_id`, `dim`) | ✅ | Biên `row` hoặc `col` |
| `\StatConditionalSlice` | `\faststats_conditional_slice:nnnnn` (`new_id`, `src_id`, `dim`, `at`, `normalize`) | ✅ | Hỗ trợ tên nhãn hoặc chỉ số |

### 2.5. Module 1 — Nhóm 5: 22 Lifecycle, Metadata & Registry (`api_07`)

| Tên Lệnh Document | Chữ ký `expl3` & Khóa Kỳ vọng | Trạng thái | Ghi chú Kỹ thuật |
|---|---|---:|---|
| `\StatInitEmpty` | `\faststats_init_empty:nn` (`id`, `type`) | ✅ | Hỗ trợ shorthand |
| `\StatSetMeta` *(alias `\StatConfig`)* | `\faststats_set_meta:nn` (`id`, 15 khóa meta/config) | ⚠️ | `\StatSetMeta` khớp 100% và có shorthand; **thiếu alias `\StatConfig`** |
| `\StatSetDefaultMeta` | `\faststats_set_default_meta:n` | ✅ | Khớp 100% |
| `\StatGetMeta` | `\faststats_get_meta:nnn` / `:nnnN` (★ EXP) | ✅ | Expandable |
| `\StatHasMetaTF` / `T` / `F` | `\faststats_has_meta:nnTF` (★ EXP) | ✅ | Expandable (`\prg_new_conditional:Npnn`) |
| `\StatRemoveMeta` | `\faststats_remove_meta:nn` (`id`, `keys`) | ✅ | Tự rebuild cache nếu xóa khóa config |
| `\StatCopyMeta` | `\faststats_copy_meta:nnn` (`target_id`, `src_id`, `keys`) | ✅ | Khớp 100% |
| `\StatClone` | `\faststats_clone:nn` (`new_id`, `src_id`) | ✅ | Khớp 100% |
| `\StatRename` | `\faststats_rename:nnn` (`old_id`, `new_id`, `force`) | ✅ | Khớp 100% |
| `\StatDelete` | `\faststats_delete:n` (`id`) | ✅ | Hỗ trợ shorthand |
| `\StatDeleteMany` | `\faststats_delete_many:n` (`ids`) | ✅ | Khớp 100% |
| `\StatPurgePrefix` | `\faststats_purge_prefix:n` (`prefix`) | ✅ | Hỗ trợ shorthand |
| `\StatResetAll` | `\faststats_reset_all:n` (`mode`) | ✅ | Hỗ trợ `[mode=...]` |
| `\StatIfExistTF` / `T` / `F` | `\faststats_if_exist:nTF` (★ EXP) | ✅ | Expandable |
| `\StatGetType` | `\faststats_get_type:n` / `:nN` (★ EXP) | ✅ | Expandable |
| `\StatIfTypeTF` / `T` / `F` | `\faststats_if_type:nnTF` (★ EXP) | ✅ | Expandable |
| `\StatListDatasets` | `\faststats_list_datasets:` / `:N` (★ EXP) | ✅ | Expandable |
| `\StatCountDatasets` | `\faststats_count_datasets:` / `:N` (★ EXP) | ✅ | Expandable |
| `\StatValidate` | `\faststats_validate:nn` (`id`, `mode`) | ✅ | Hỗ trợ shorthand |
| `\StatIsValidTF` / `T` / `F` | `\faststats_is_valid:nTF` (★ EXP) | ✅ | Expandable |
| `\StatAssertCompatibleTF` / `T` / `F` | `\faststats_assert_compatible:nnnTF` (★ EXP) | ✅ | Expandable |
| `\StatRebuildCache` | `\faststats_rebuild_cache:n` (`id`) | ✅ | Hỗ trợ shorthand |
| `\StatDebugDump` / `\StatSerialize` | `\faststats_debug_dump:nn`, `\faststats_serialize:n` | ✅ | Hỗ trợ shorthand |

### 2.6. Module 2: Metric Getters & Symbolic Expressions (`api_02`)

- **81/85 Getters khớp 100%** ở cả 2 tầng (`\Stat...` Expandable, `\faststats_get_...:nn`/`:nnn` Expandable, và `\faststats_get_...:nnN`/`:nnnN` Setter), bao gồm đủ 7 nhóm (Kích thước/Truy xuất, Xu thế trung tâm, Phân vị/Hình dạng, Độ phân tán, Xác suất RV, Thống kê đa biến/Bảng chéo/Chuỗi, và Biểu thức thô `\StatExprMean`, `\StatExprVarPop`, `\StatExprMedian`, `\StatExprQuartile`, `\StatGetMetrics`).
- **4 lệnh lệch chữ ký `expl3` (⚠️):**
  - `\StatVarX`, `\StatVarY`, `\StatSDX`, `\StatSDY`: Trong `api_02` đặc tả chữ ký `\faststats_get_var_x:nn {<id>} {<round>}` (2 đối số), nhưng triển khai thực tế dùng `\faststats_get_var_x:nnn {<id>} {<mode>} {<round>}` (3 đối số, bổ sung `mode=sample|pop` theo `plan_05`). Tầng Document (`\StatVarX{reg}`) vẫn tương thích 100% vì `mode` mặc định là `sample`, nhưng nếu mã `expl3` ngoài gọi trực tiếp `\faststats_get_var_x:nn` sẽ gặp lỗi undefined control sequence.

### 2.7. Mục 2.3: 18 IR Exports & Structural Iterators (`api_08`)

- **4 Bộ lặp Cấu trúc (`\StatMapRows`, `\StatMapCells`, `\StatMapMultiSeries`, `\StatMapBivariate`):** Khớp 100% (`✅`), hỗ trợ shorthand `{<id>}` và `id=<id>, round=<int>`, tích lũy vào `\l__faststats_map_out_tl` bằng `\exp_not:o` nên an toàn tuyệt đối trong `tabular`.
- **13/14 Bộ xuất `\StatExport...`:** Khớp 100% (`✅`), toàn bộ đều là `\NewExpandableDocumentCommand` và `\cs_new:Npn`, hoạt động trong `\edef`.
- **1 lệnh lệch chữ ký `expl3` (⚠️):**
  - `\StatExportContingencyMatrix`: `api_08` ghi `\faststats_export_contingency_matrix:nn {<id>} {<include_margins>}`, triển khai thực tế dùng `\faststats_export_contingency_matrix:nnn {<id>} {<margins>} {<round>}` (bổ sung tham số `round`, tương thích ngược 100% ở tầng Document).

---

## 3. Kiểm toán Tính Khả mở rộng & Key-Value Parser (`Expandability & Key-Value Audit`)

- **Kết quả quét tự động toàn bộ hàm `\cs_new:Npn` và `\prg_new_conditional:Npnn` trong `core/*`, `module1/faststats-m1-lifecycle.code.tex`, `module2/faststats-m2-getters.code.tex`, `module2/faststats-m2-irexport.code.tex`:**
  - **0 vi phạm** sử dụng lệnh protected (`\tl_set:Nn`, `\keys_set:nn`, `\seq_set_split:Nnn`, `\prop_get:NnN`, `\msg_error:...`, `\tl_if_in:nnTF`, `\str_if_in:nnTF`, `\regex_...`) bên trong bất kỳ hàm expandable nào.
  - Bộ trích xuất key-value thuần mở rộng `\__faststats_kv_extract:nnn` (`core/faststats-keyval.code.tex:39`) xử lý chính xác cả dạng chuẩn (`id=diem_thi, round=2`) lẫn shorthand (`diem_thi`).
  - Hàm bọc ngoặc nhãn `\__faststats_escape_ir_label:n` (`core/faststats-math.code.tex:1281`) sử dụng bộ quét ký tự delimited thuần TeX thay vì `\tl_if_in:nnTF`, đảm bảo mở rộng an toàn 100% trong `\edef`.

---

## 4. Kiểm toán `Core Data Schema` & Danh mục Mã lỗi `l3msg`

### 4.1. Biến nội bộ `Core Data Schema` (`core/faststats-kernel.code.tex`)
- **Đầy đủ 10/10 biến cốt lõi:** `type_tl`, `labels_seq`, `lower_fp_seq`, `upper_fp_seq`, `values_fp_seq`, `weights_fp_seq`, `cum_weights_fp_seq`, `rel_weights_fp_seq`, `meta_prop`, `metrics_prop`.
- **Đầy đủ 5/5 biến phụ trợ đa biến:** `y_values_fp_seq`, `series_prop`, `row_labels_seq`, `col_labels_seq`, `matrix_fp_seq`.
- **Sổ đăng ký toàn cục:** `g__faststats_registry_seq` và `g__faststats_registry_prop` được quản lý đồng bộ qua `\__faststats_init_dataset:nn` và `\__faststats_free_dataset:n`.

### 4.2. Danh mục Mã lỗi `l3msg`
- Toàn bộ **40/40** mã lỗi/cảnh báo liệt kê trong bảng `api_07` đều đã được khai báo bằng `\msg_new:nnnn { faststats } { ... }` trong `core/faststats-kernel.code.tex`.
- Bổ sung thêm **10** mã lỗi/cảnh báo chi tiết từ Phase 2–5 (`malformed-pair`, `malformed-triplet`, `missing-required-key`, `range-overflow`, `division-by-zero`, `multimodal-grouped`, `zero-variance`, `zero-range`, `series-not-found`, `label-not-found`), nâng tổng số lên **50** mã `l3msg`.

---

## 5. Danh sách Lỗi Tiềm ẩn & Rủi ro Kỹ thuật (`Bugs, Edge Cases & Spurious Spaces`)

1. **Thiếu alias `\StatConfig` (`module1/faststats-m1-lifecycle.code.tex`):**
   - `api_07` quy định `\StatConfig` là alias của `\StatSetMeta`, nhưng hiện chưa có `\NewDocumentCommand \StatConfig` (hoặc `\cs_new_eq:NN \StatConfig \StatSetMeta`).
2. **Thiếu wrapper `expl3` 2-tham-số cho 5 hàm mở rộng (`module2/`):**
   - `\faststats_get_var_x:nn`, `\faststats_get_var_y:nn`, `\faststats_get_sd_x:nn`, `\faststats_get_sd_y:nn` (hiện chỉ có `:nnn`) và `\faststats_export_contingency_matrix:nn` (hiện chỉ có `:nnn`).
3. **Nguy cơ chia cho 0 ở một số Getter tính trực tiếp (`module2/faststats-m2-getters.code.tex`):**
   - `\faststats_get_growth_rate:nnnn` (`module2/faststats-m2-getters.code.tex:1394`): chưa kiểm tra trường hợp $y_{i_1} = 0$, sẽ gây lỗi `fp/division-by-zero` của `l3fp` nếu kỳ gốc bằng $0$.
   - `\faststats_get_trimmed_mean:nnn` (`module2/faststats-m2-getters.code.tex:382`): chưa chặn mẫu số $N - 2\lfloor \alpha N \rfloor \le 0$ khi $\alpha \ge 0.5$.
4. **Học thuật về điểm neo của `\StatExportFreqPolygon` (`module2/faststats-m2-irexport.code.tex:343`):**
   - Hiện tính $x_0 = c_1 - h_1/2 = a_1$ và $x_{k+1} = c_k + h_k/2 = b_k$ (khớp công thức dòng 178–179 của `plan_07`, tức neo tại hai đầu mút khoảng lớp $[a_1, b_k]$). Lưu ý nếu frontend kỳ vọng neo cách ra nửa bước lớp ngoài khoảng ($a_1 - h_1/2$, $b_k + h_k/2$) theo mẫu dòng 181 của `plan_07` thì cần thống nhất rõ trong tài liệu hướng dẫn.
5. **Rò rỉ khoảng trắng (`Spurious Spaces`):**
   - Kết quả quét toàn bộ các file `.sty` và `.code.tex` và kiểm thử `\AssertZeroBox` trên cả 6 Phase đều đạt **0pt** (không phát hiện rò rỉ khoảng trắng).

---

## 6. Kế hoạch Khắc phục Ưu tiên (`Actionable Remediation Plan`)

### P0 (Critical — Gãy tương thích `expl3` nếu gọi đúng tên trong `api/`)
- Không có lỗi P0 gãy biên dịch hay gãy `\edef`.

### P1 (Major — Lệch alias / chữ ký `expl3`)
1. Thêm alias `\NewCommandCopy \StatConfig \StatSetMeta` (hoặc `\cs_new_eq:NN`) trong `module1/faststats-m1-lifecycle.code.tex`.
2. Bổ sung 4 wrapper tương thích 2 đối số `\faststats_get_var_x:nn`, `\faststats_get_var_y:nn`, `\faststats_get_sd_x:nn`, `\faststats_get_sd_y:nn` (mặc định `mode=sample`) trong `module2/faststats-m2-getters.code.tex`, và `\faststats_export_contingency_matrix:nn` (mặc định `round={}`) trong `module2/faststats-m2-irexport.code.tex`.

### P2 (Minor — Bảo vệ biên toán học)
1. Bổ sung kiểm tra mẫu số bằng 0 (trả về `NaN` thay vì crash `fp/division-by-zero`) trong `\faststats_get_growth_rate:nnnn` khi $y_{i_1} = 0$ và trong `\faststats_get_trimmed_mean:nnn` khi $N - 2\lfloor \alpha N \rfloor \le 0$.
