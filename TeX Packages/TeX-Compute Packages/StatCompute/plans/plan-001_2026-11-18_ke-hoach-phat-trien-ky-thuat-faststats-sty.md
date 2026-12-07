# KẾ HOẠCH PHÁT TRIỂN KỸ THUẬT: GÓI BACKEND `fastStats.sty`

Dựa trên trọn bộ đặc tả API (với bước chuyển dịch kiến trúc sang **100% Key-Value User Interface** kết hợp `\keyval_parse:NNn` cho tầng expandable), dưới đây là **Kế hoạch Phát triển Kỹ thuật (Master Engineering Roadmap)** cho gói `fastStats.sty`. Kế hoạch được thiết kế theo hướng **Bottom-Up Modular Architecture** để bạn có thể phát triển, kiểm thử độc lập từng tầng và tích hợp thẳng vào `vnthpt.sty`, `cornellnote.sty` cũng như **2D/3D Graph Engine**.

---

## 1. Cấu trúc Phân tách Mã nguồn (Modular File Layout)

Với quy mô hơn **170+ API** (94 lệnh Module 1, 60+ Getters Module 2, 18 lệnh IR Export), bạn **không nên** nhồi toàn bộ vào một file `fastStats.sty` duy nhất dài 5.000 dòng. Hãy chia thư mục `StatCompute/` thành kiến trúc hạt nhân + sub-modules nạp qua `\input` (hoặc biên dịch gộp bằng script build khi phát hành):

```text
StatCompute/
├── fastStats.sty                      % Entry point: Khai báo gói, nạp các sub-module
├── core/
│   ├── faststats-kernel.code.tex      % Biến toàn cục, Registry, Core Data Schema, l3msg Catalog
│   ├── faststats-keyval.code.tex      % Bộ phân giải l3keys & Expandable \keyval_parse:NNn
│   └── faststats-math.code.tex        % Sắp xếp cặp seq, Welford moments, nội suy phân vị, C_n^k
├── module1/
│   ├── faststats-m1-discrete.code.tex % Nhóm 1: 16 Constructors (raw, freq, categorical)
│   ├── faststats-m1-grouped.code.tex  % Nhóm 2: 15 Constructors (grouped, binning, Ogive)
│   ├── faststats-m1-probmult.code.tex % Nhóm 3: 17 Constructors (rv, series, bivariate, contingency)
│   ├── faststats-m1-transform.code.tex% Nhóm 4: 24 Phép biến đổi & Đại số tập dữ liệu
│   └── faststats-m1-lifecycle.code.tex% Nhóm 5: 22 APIs Metadata, Registry, Validate, Serialize
├── module2/
│   ├── faststats-m2-getters.code.tex  % Module 2: 60+ Expandable Metric Getters & Symbolic Steps
│   └── faststats-m2-irexport.code.tex % Mục 2.3: 4 Bộ lặp Mappers & 14 Bộ xuất IR
└── tests/
    ├── test-harness.tex               % Khung kiểm thử tự động so khớp kết quả l3fp
    └── test-suite-01..07.tex          % Unit tests cho từng phân hệ
```

---

## 2. Giải quyết 4 Bài toán Kỹ thuật Hóc búa Nhất (`expl3` Deep-Dive)

Trước khi viết các hàm nghiệp vụ, bạn cần khóa chặt 4 cơ chế nền tảng sau trong thư mục `core/`:

### 2.1. Bộ phân giải Key-Value Khả mở rộng (`\keyval_parse:NNn`) cho Module 2 & IR
Vì mọi lệnh Getter (`\StatMean{id=diem_thi, round=2}` hoặc shorthand `\StatMean{diem_thi}`) đều phải **expandable 100%**, bạn **không thể** dùng `\keys_set:nn` (vốn dùng phép gán biến không mở rộng được).
* **Giải pháp cài đặt trong `faststats-keyval.code.tex`:**
  * Dùng primitive `\keyval_parse:NNn \__faststats_kv_shorthand:n \__faststats_kv_pair:nn {#1}` của LaTeX kernel.
  * Nếu người dùng truyền `{diem_thi}` (không có dấu `=`), hàm `\__faststats_kv_shorthand:n` tự động nhận `id = diem_thi`.
  * Gom các cặp `key=val` đã quét thành một danh sách tham số chuẩn hóa theo vị trí `{<id>}{<round>}{<extra_param>}` rồi chuyển tiếp (tail-call) thẳng vào hàm `expl3` nội bộ `\faststats_get_...:nnn`.

### 2.2. Cấp phát Biến Động & Quản trị Registry (`\g__faststats_<id>_*`)
* **Giải pháp cài đặt trong `faststats-kernel.code.tex`:**
  * Viết macro nội bộ `\__faststats_alloc_dataset:nn {<id>} {<type>}` dùng `\tl_gclear_new:c`, `\seq_gclear_new:c`, `\prop_gclear_new:c` để tạo tự động 10 biến cốt lõi (và các biến mở rộng nếu `type` là `bivariate`, `multiseries`, `contingency`).
  * Sử dụng song song `\g__faststats_registry_seq` (giữ thứ tự đăng ký để liệt kê/duyệt) và `\g__faststats_registry_prop` (kiểm tra sự tồn tại $O(1)$ dạng expandable trong `\StatIfExistTF`).

### 2.3. Eager-Compute Pipeline & Thuật toán Welford Một lượt (Single-Pass)
* Để các Getter expandable đạt tốc độ đọc $O(1)$ từ `\g__faststats_<id>_metrics_prop`, ngay ở bước cuối của mọi Constructor và Transformation, hãy gọi hàm kết thúc chung `\__faststats_finalize_dataset:n {<id>}`:
  1. Chuẩn hóa `cum_weights_fp_seq`, `rel_weights_fp_seq` và `meta_prop[n_total]`.
  2. Chạy một vòng lặp duy nhất qua `values_fp_seq` và `weights_fp_seq` bằng thuật toán **Welford có trọng số** để tính đồng thời: $\sum w_i x_i$, $\sum w_i x_i^2$, $\bar{x}$, $SS = \sum w_i(x_i-\bar{x})^2$, $\sigma^2, s^2, \sigma, s$, `min`, `max`, `range` và ghi thẳng vào `metrics_prop`.
  3. Chạy tiếp hàm tính phân vị mẫu (`median`, `q1`, `q3`, `iqr`, `lower_fence`, `upper_fence`, `mode`, `modal_class`) theo đúng nhánh `type` (`raw`/`freq` với `quantile_method` vs `grouped` nội suy tuyến tính) và lưu vào `metrics_prop`.

### 2.4. Bộ Phân tách An toàn Cặp `x/n` và Khoảng `[a;b)/n`
* **Tách dấu `/` ngoài cùng:** Không dùng `\seq_set_split:Nnn` thông thường nếu $x_i$ hoặc $p_i$ là phân số bọc ngoặc `{1/2}/5`. Hãy dùng `\seq_set_split:Nnn \l_tmpa_seq { / } {#1}` (vì `seq_set_split` của `expl3` tự động tôn trọng cặp ngoặc nhọn `{...}` và không cắt dấu `/` bên trong `{1/2}`). Nếu độ dài `\l_tmpa_seq` khác 2 (hoặc 3 với `BivariateWeighted`), ném ngay lỗi `faststats/ambiguous-slash` hoặc `faststats/malformed-pair`.

---

## 3. Lộ trình Triển khai 6 Giai đoạn (6-Sprint Implementation Roadmap)

### 🏁 Giai đoạn 1 (Sprint 1): Hạt nhân Hệ thống, Key-Value Engine & Lifecycle (Nhóm 5)
* **Mục tiêu:** Dựng xong khung xương sống để có thể tạo, xóa, kiểm tra và in trạng thái dataset.
* **Hạng mục code:**
  1. Khai báo toàn bộ 43 mã lỗi/cảnh báo trong `l3msg` Catalog (`faststats/dataset-not-found`, `faststats/invalid-fp`...).
  2. Cài đặt `Core Data Schema`, Registry và nhóm lệnh Vòng đời & Metadata: `\StatSetMeta`, `\StatSetDefaultMeta`, `\StatGetMeta`, `\StatClone`, `\StatDelete`, `\StatPurgePrefix`, `\StatResetAll`, `\StatIfExistTF`, `\StatGetType`.
  3. Viết ngay `\StatDebugDump{id=..., mode=log|inline}` để làm công cụ kiểm tra tự động cho mọi Sprint sau.
* **Cột mốc nghiệm thu (Milestone 1):** Tạo được một dataset rỗng, gán metadata, nhân bản, xóa theo prefix và dump log ra terminal không dính bất kỳ khoảng trắng thừa (spurious spaces) nào.

### 🏁 Giai đoạn 2 (Sprint 2): Dữ liệu Rời rạc (Nhóm 1) + Bộ Tính toán Đơn biến (Module 2)
* **Mục tiêu:** Xử lý trọn vẹn thống kê Toán 6 – 10 (mẫu số liệu không ghép nhóm & phân loại).
* **Hạng mục code:**
  1. Cài đặt hàm sắp xếp đồng bộ 2 danh sách `\__faststats_sort_paired_seqs:NN` và hàm gom trùng ngưỡng $|\Delta| < 10^{-12}$.
  2. Cài đặt 16 Constructors Nhóm 1 (`\StatCreateRaw`, `RawUnsorted`, `RawRepeat`, `RawRange`, `RawMatrix`, `Freq`, `FreqLists`, `FreqTable`, `FreqFromTally`, `RelFreq`, `CumFreq`, `Categorical`...).
  3. Cài đặt thuật toán tính tứ phân vị rời rạc hỗ trợ cả 3 chế độ: `legacy` (chuẩn SGK Toán 10 VN), `inclusive`, `exclusive`.
  4. Mở khóa các Expandable Getters Nhóm 1–4 của Module 2 (`\StatN`, `\StatMean`, `\StatMedian`, `\StatMode`, `\StatQuartile`, `\StatIQR`, `\StatOutliers`, `\StatVarPop`, `\StatSDSample`...).
* **Cột mốc nghiệm thu (Milestone 2):** Chạy bộ test 20 bài toán SGK Toán 10 (bao gồm cả tìm giá trị ngoại lệ và bảng $4 \times 10$), kết quả khớp 100% đáp án SGK.

### 🏁 Giai đoạn 3 (Sprint 3): Mẫu Số liệu Ghép nhóm (Nhóm 2) & Bước Thế số Lời giải
* **Mục tiêu:** Chinh phục hoàn toàn chương trình Toán 11 – 12 (Mẫu số liệu ghép nhóm) — phần có tần suất sử dụng cao nhất khi soạn đề thi THPT.
* **Hạng mục code:**
  1. Xây dựng bộ parser khoảng lớp `[a;b)`, `[a;b]`, `(a;b]` bằng `l3regex`, kiểm tra liên tục (`is_contiguous`), đồng đều (`is_uniform_width`) và hiệu chỉnh liên tục $\pm 0.5$.
  2. Cài đặt 15 Constructors Nhóm 2 (`\StatCreateGrouped`, `GroupedLists`, `GroupedTable`, `GroupedMidpoints`, `GroupedUniform`, `GroupedBounds`, `GroupedFromDiscreteBins`, `GroupedRelFreq`, `GroupedCumFreqUpper`, `GroupedDensity`, `\StatGroupRaw`, `\StatGroupQuantiles`).
  3. Cài đặt công thức nội suy Trung vị, Tứ phân vị $Q_{1,2,3}$, Mốt cho `type = grouped` và bộ lệnh xuất biểu thức thế số `\StatExpr...` / `\StatExportSymbolicSteps`.
* **Cột mốc nghiệm thu (Milestone 3):** Nhập 1 dòng `\StatCreateGrouped`, tự động xuất ra cả đáp số cuối cùng lẫn chuỗi công thức thế số LaTeX `\frac{...}{...}` cho lời giải trong `vnthpt.sty`.

### 🏁 Giai đoạn 4 (Sprint 4): Xác suất, Chuỗi & Đa biến (Nhóm 3 + Module 2 Nhóm 5 & 6)
* **Mục tiêu:** Phủ kín Chuyên đề Toán 12 (Biến ngẫu nhiên rời rạc) và Thống kê hai chiều / Hồi quy.
* **Hạng mục code:**
  1. Cài đặt hàm tính tổ hợp $C_n^k$ chống tràn số học trên `l3fp`.
  2. Cài đặt 17 Constructors Nhóm 3 (`\StatCreateRV`, `RVAutoLast` tự tìm xác suất `*`, `Binomial`, `Bernoulli`, `Hypergeometric`, `DiscreteUniform`, `GeometricTruncated`, `Series`, `MultiSeries`, `Bivariate`, `Contingency`).
  3. Cài đặt các Getter Xác suất (`\StatExpected`, `\StatVariance`, `\StatProbBetween`...), Tương quan & Hồi quy (`\StatPearsonR`, `\StatRegSlope`, `\StatRegIntercept`, `\StatPredictY`), Bảng chéo (`\StatChiSquare`, `\StatCramersV`) và Chuỗi (`\StatCAGR`).
* **Cột mốc nghiệm thu (Milestone 4):** Giải tự động các bài toán phân phối Nhị thức, Siêu bội, tìm tham số $p$ ẩn, hồi quy tuyến tính và bảng xác suất Bayes 2 chiều.

### 🏁 Giai đoạn 5 (Sprint 5): Hệ thống Toán tử Biến đổi Dữ liệu (Nhóm 4)
* **Mục tiêu:** Hoàn thiện 24 phép biến đổi đại số, lọc và tổ hợp không phá hủy.
* **Hạng mục code:**
  1. Xây dựng cơ chế **Atomic Commit** (tính trên biến tạm `\l__faststats_tmp_*` rồi mới ghi đè vào `<new_id>`) để hỗ trợ an toàn `<new_id> == <src_id>`.
  2. Cài đặt nhóm Đại số (`\StatTransformLinear` tự đảo cận khi $a<0$, `\StatStandardize`, `\StatCenter`, `\StatScaleMinMax`, `\StatTransformMap`, `\StatNormalizeWeights`).
  3. Cài đặt nhóm Lọc & Tổ hợp (`\StatFilter`, `\StatTrimOutliers`, `\StatSlice`, `\StatTopK`, `\StatMerge`, `\StatAppend`, `\StatConvolutionRV`, `\StatRebin`, `\StatDiscretize`, `\StatMarginalize`, `\StatConditionalSlice`).
* **Cột mốc nghiệm thu (Milestone 5):** Kiểm thử toàn bộ Ma trận Tương thích Chuyển đổi (24 lệnh $\times$ 9 `type`) và xác nhận hệ thống cảnh báo chuẩn hóa xác suất hoạt động chính xác.

### 🏁 Giai đoạn 6 (Sprint 6): Tầng Xuất Dữ liệu Trung gian (IR Layer) & Kết nối Ecosystem
* **Mục tiêu:** Hoàn thiện cầu nối dữ liệu sang các gói hiển thị (`vnthpt.sty`, `cornellnote.sty`, `2D/3D Graph Engine`).
* **Hạng mục code:**
  1. Cài đặt 4 Bộ lặp Cấu trúc (`\StatMapRows`, `\StatMapCells`, `\StatMapMultiSeries`, `\StatMapBivariate`) với cơ chế cô lập biến cục bộ và thoát ký tự đặc biệt `,` / `/` trong nhãn.
  2. Cài đặt 14 Bộ xuất IR expandable (`\StatExportCoords`, `\StatExportHistRects`, `\StatExportOgiveCoords`, `\StatExportFreqPolygon`, `\StatExportStepCDF`, `\StatExportBoxSummary`, `\StatExportPieAngles`, `\StatExportForPlotEngine`, `\StatExportTickSpecs`...).
  3. Viết các adapter mẫu (glue macros) trong `vnthpt.sty` và `cornellnote.sty` gọi trực tiếp tầng IR của `fastStats.sty`.
* **Cột mốc nghiệm thu (Milestone 6):** Biên dịch thành công một đề thi thử THPT đầy đủ có chứa bảng tần số ghép nhóm, biểu đồ Histogram, đường Ogive, biểu đồ quạt tròn và lời giải tự động hoàn toàn từ dữ liệu của `fastStats.sty`.

---

## 4. Chiến lược Kiểm thử & Đảm bảo Chất lượng (QA & Testing Strategy)

Để quá trình code bằng AI hoặc tự viết không sinh lỗi hồi quy (regression bugs), bạn nên áp dụng 3 quy tắc kiểm thử tự động ngay từ Sprint 1:

1. **Macro Kiểm thử Định lượng (`\AssertStatEqual`):**
   Viết một macro nhỏ trong `test-harness.tex` dùng `\fp_compare:nNnTF { abs((#1) - (#2)) } < { 1e-6 }` để tự động đối chiếu kết quả của các Getter expandable với đáp số chuẩn:
   ```latex
   \AssertStatEqual{\StatMean{id=diem_thi, round=2}}{6.94}
   \AssertStatEqual{\StatQuartile{id=diem_thi, r=1, round=2}}{6.10}
   ```
2. **Kiểm tra Rò rỉ Khoảng trắng (Spurious Spaces Check):**
   Bọc toàn bộ các lệnh `\StatCreate...`, `\StatSetMeta...`, `\StatTransform...` trong một `\hbox{A\StatCreateGrouped{...}B}` và kiểm tra kích thước hộp bằng đúng kích thước của `\hbox{AB}`. Nếu rộng hơn $\rightarrow$ có dòng code quên dấu `%` cuối dòng.
3. **Kiểm thử Chịu tải Bộ nhớ (Stress Test với `\StatPurgePrefix`):**
   Tạo vòng lặp `\int_step_inline:nn {500} { ... }` khởi tạo 500 bài toán thống kê liên tiếp và gọi `\StatPurgePrefix{prefix=q_}` sau mỗi bài để đảm bảo thời gian biên dịch phẳng ($O(1)$ per question) và không làm đầy bảng hash của TeX.