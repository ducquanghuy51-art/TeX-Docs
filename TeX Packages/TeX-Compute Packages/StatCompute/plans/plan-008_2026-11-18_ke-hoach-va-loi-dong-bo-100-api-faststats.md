# KẾ HOẠCH VÁ LỖI & ĐỒNG BỘ HÓA 100% API (`fastStats.sty` — Release 1.0)

- **Ngày lập kế hoạch:** 2026-11-18
- **Căn cứ kiểm toán:** [rev-001_2026-11-18_doi-chieu-api-thuc-te-va-ky-vong-faststats.md](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/StatCompute/reviews/rev-001_2026-11-18_doi-chieu-api-thuc-te-va-ky-vong-faststats.md) và bộ đặc tả `api/api_01..08.md`.
- **Mục tiêu:** Đưa tỷ lệ tuân thủ API từ **97.0% (191/197)** lên **100.0% (197/197)**, bổ sung bảo vệ biên toán học chống `fp/division-by-zero`, chuẩn hóa tùy chọn `anchor` cho `\StatExportFreqPolygon`, và bảo toàn **199/199 assertions PASS** hiện có.

---

## 1. Bảng Tóm tắt Các Thay đổi theo File (`File-by-File Modification Matrix`)

| File | Hạng mục Vá lỗi | Trạng thái Hiện tại | Hành động Thực thi |
|---|---|---|---|
| `module1/faststats-m1-lifecycle.code.tex` | Hạng mục 1.1: Alias `\StatConfig` | Đã có `\NewCommandCopy \StatConfig \StatSetMeta` (dòng 97) | Giữ nguyên & đưa vào `test-suite-07-remediation.tex` để kiểm chứng |
| `module1/faststats-m1-discrete.code.tex` | Hạng mục 2: Tên chuẩn `api_03` & Alias | Đã có `\StatCreateRawRepeat`, `\StatCreateRawRange`, `\StatCreateFreqFromTally`, `\StatCreateCumRelFreq`, `\StatCreateCategoricalRaw`, và hỗ trợ song song `values`/`data` ở dòng 80, 108 | Bổ sung 4 alias tương thích (`\StatCreateRepeat`, `\StatCreateRange`, `\StatCreateTally`, `\StatCreateVote`) và hỗ trợ `a=..., n=...` trong `\StatCreateRawRepeat` |
| `module2/faststats-m2-getters.code.tex` | Hạng mục 1.2 & Hạng mục 3: Wrapper `:nn` & Guard chia cho 0 | Thiếu `:nn`/`:nnN` cho `var_x`, `var_y`, `sd_x`, `sd_y`; thiếu guard mẫu số bằng 0 ở `GrowthRate` (dòng 1395) và `TrimmedMean` (dòng 382) | Bổ sung 4 cặp wrapper `:nn`/`:nnN`; thêm kiểm tra expandable trả về `NaN` và lỗi `l3msg` ở setter `:nnN`/`:nnnnN` |
| `module2/faststats-m2-irexport.code.tex` | Hạng mục 1.3 & Hạng mục 4: Wrapper `:nn` & `anchor` | Thiếu `:nn`/`:nnN` cho `ContingencyMatrix` (dòng 721); `FreqPolygon` (dòng 341) chỉ neo tại `[a_1, b_k]` | Bổ sung `:nn`/`:nnN` cho `ContingencyMatrix`; thêm khóa `anchor=bounds\|outer` (mặc định `bounds`) cho `\StatExportFreqPolygon` |
| `tests/test-suite-07-remediation.tex` | Hạng mục 5: Kiểm thử hồi quy & nghiệm thu | Chưa có | Tạo mới file kiểm thử toàn bộ các bản vá + `ZeroBox = 0pt` |

---

## 2. Đặc tả Mã nguồn Vá lỗi Chi tiết (`Exact Code Patches`)

### 2.1. `module1/faststats-m1-discrete.code.tex` — Alias & Hỗ trợ `a/n` cho `RawRepeat`

**Vị trí 1 — Dòng 153 (`\StatCreateRawRepeat`):** Hỗ trợ thêm cú pháp `a=<fp>, n=<int>` khi `data` rỗng, và tạo alias `\StatCreateRepeat`.

```latex
% --- Hiện tại (dòng 153-157) ---
\NewDocumentCommand \StatCreateRawRepeat { m }
  {
    \__faststats_parse_discrete_kv:n {#1}
    \faststats_create_raw_repeat:VV \l__faststats_id_tl \l__faststats_data_tl
  }

% --- Thay thế ---
\NewDocumentCommand \StatCreateRawRepeat { m }
  {
    \__faststats_parse_discrete_kv:n {#1}
    \tl_if_empty:NT \l__faststats_data_tl
      {
        \bool_if:nT { ! \tl_if_empty_p:N \l__faststats_a_tl && ! \tl_if_empty_p:N \l__faststats_n_tl }
          { \tl_set:Nx \l__faststats_data_tl { \l__faststats_n_tl * \l__faststats_a_tl } }
      }
    \faststats_create_raw_repeat:VV \l__faststats_id_tl \l__faststats_data_tl
  }
\NewCommandCopy \StatCreateRepeat \StatCreateRawRepeat
```

**Vị trí 2 — Dòng 203, 356, 743:** Bổ sung alias cho 3 lệnh còn lại:

```latex
\NewCommandCopy \StatCreateRange \StatCreateRawRange
\NewCommandCopy \StatCreateTally \StatCreateFreqFromTally
\NewCommandCopy \StatCreateVote  \StatCreateCategoricalRaw
```

---

### 2.2. `module2/faststats-m2-getters.code.tex` — Wrapper 2-đối-số & Bảo vệ Biên Toán học

#### A. Bổ sung 4 cặp Wrapper `:nn` / `:nnN` cho `VarX`, `VarY`, `SDX`, `SDY` (sau dòng 1300)

```latex
\cs_new:Npn \faststats_get_var_x:nn #1#2
  { \faststats_get_var_x:nnn {#1} { sample } {#2} }
\cs_new_protected:Npn \faststats_get_var_x:nnN #1#2#3
  { \faststats_get_var_x:nnnN {#1} { sample } {#2} #3 }

\cs_new:Npn \faststats_get_var_y:nn #1#2
  { \faststats_get_var_y:nnn {#1} { sample } {#2} }
\cs_new_protected:Npn \faststats_get_var_y:nnN #1#2#3
  { \faststats_get_var_y:nnnN {#1} { sample } {#2} #3 }

\cs_new:Npn \faststats_get_sd_x:nn #1#2
  { \faststats_get_sd_x:nnn {#1} { sample } {#2} }
\cs_new_protected:Npn \faststats_get_sd_x:nnN #1#2#3
  { \faststats_get_sd_x:nnnN {#1} { sample } {#2} #3 }

\cs_new:Npn \faststats_get_sd_y:nn #1#2
  { \faststats_get_sd_y:nnn {#1} { sample } {#2} }
\cs_new_protected:Npn \faststats_get_sd_y:nnN #1#2#3
  { \faststats_get_sd_y:nnnN {#1} { sample } {#2} #3 }
```

#### B. Bảo vệ Biên Toán học cho `\faststats_get_trimmed_mean:nnn` (dòng 382–399)

- Kiểm tra $\alpha \in [0, 0.5)$ và $N_{\text{rem}} = N - 2\lfloor \alpha N \rfloor \ge 1$ hoàn toàn **expandable**:
  - Bản expandable trả về `NaN` khi $\alpha < 0$, $\alpha \ge 0.5$, hoặc $N_{\text{rem}} \le 0$.
  - Bản setter `:nnnN` phát `\msg_error:nnnn { faststats } { invalid-domain } {#1} { alpha=#2 }` hoặc `insufficient-points` khi không hợp lệ.

```latex
\cs_new:Npn \faststats_get_trimmed_mean:nnn #1#2#3
  {
    \bool_if:nTF
      {
        \fp_compare_p:n { (#2) < 0 }
        || \fp_compare_p:n { (#2) >= 0.5 }
        || \fp_compare_p:n { \prop_item:cn { g__faststats_#1_metrics_prop } { n } - 2 * floor((#2) * \prop_item:cn { g__faststats_#1_metrics_prop } { n }) <= 0 }
      }
      { NaN }
      {
        \__faststats_format_fp:nnn {#1} {#3}
          {
            (
              \__faststats_trimmed_sum_exp:nnnn {#1}
                { \fp_to_int:n { floor((#2) * \prop_item:cn { g__faststats_#1_metrics_prop } { n }) + 1 } }
                { \fp_to_int:n { \prop_item:cn { g__faststats_#1_metrics_prop } { n } - floor((#2) * \prop_item:cn { g__faststats_#1_metrics_prop } { n }) } }
                { 0 }
            ) /
            (
              \prop_item:cn { g__faststats_#1_metrics_prop } { n }
              - 2 * floor((#2) * \prop_item:cn { g__faststats_#1_metrics_prop } { n })
            )
          }
      }
  }
\cs_new_protected:Npn \faststats_get_trimmed_mean:nnnN #1#2#3#4
  {
    \__faststats_assert_exists:nTF {#1}
      {
        \bool_if:nTF { \fp_compare_p:n { (#2) < 0 } || \fp_compare_p:n { (#2) >= 0.5 } }
          { \msg_error:nnnn { faststats } { invalid-domain } {#1} { alpha=#2 } \tl_set:Nn #4 { NaN } }
          {
            \fp_compare:nTF
              { \prop_item:cn { g__faststats_#1_metrics_prop } { n } - 2 * floor((#2) * \prop_item:cn { g__faststats_#1_metrics_prop } { n }) <= 0 }
              { \msg_error:nnn { faststats } { insufficient-points } {#1} \tl_set:Nn #4 { NaN } }
              { \tl_set:Nx #4 { \faststats_get_trimmed_mean:nnn {#1} {#2} {#3} } }
          }
      }
      { \tl_clear:N #4 }
  }
```

#### C. Bảo vệ Chia cho 0 trong `\faststats_get_growth_rate:nnnn` (dòng 1395–1409)

```latex
\cs_new:Npn \faststats_get_growth_rate:nnnn #1#2#3#4
  {
    \fp_compare:nNnTF { abs(\seq_item:cn { g__faststats_#1_weights_fp_seq } {#2}) } < { 1e-15 }
      { NaN }
      {
        \__faststats_format_fp:nnn {#1} {#4}
          {
            \fp_eval:n
              {
                (\seq_item:cn { g__faststats_#1_weights_fp_seq } {#3}
                  - \seq_item:cn { g__faststats_#1_weights_fp_seq } {#2})
                / \seq_item:cn { g__faststats_#1_weights_fp_seq } {#2}
              }
          }
      }
  }
\cs_new_protected:Npn \faststats_get_growth_rate:nnnnN #1#2#3#4#5
  {
    \__faststats_assert_exists:nTF {#1}
      {
        \fp_compare:nNnTF { abs(\seq_item:cn { g__faststats_#1_weights_fp_seq } {#2}) } < { 1e-15 }
          { \msg_error:nnn { faststats } { division-by-zero } { GrowthRate } \tl_set:Nn #5 { NaN } }
          { \tl_set:Nx #5 { \faststats_get_growth_rate:nnnn {#1} {#2} {#3} {#4} } }
      }
      { \tl_clear:N #5 }
  }
```

> **Ghi chú rà soát các mẫu số khác:** `HarmonicMean`, `QuartileCoeff`, `CV`, `CAGR` đều đã được bảo vệ trả về `NaN` trong `core/faststats-math.code.tex` khi mẫu số $= 0$ hoặc điều kiện miền không thỏa mãn.

---

### 2.3. `module2/faststats-m2-irexport.code.tex` — Wrapper `ContingencyMatrix:nn` & `anchor=bounds|outer` cho `FreqPolygon`

#### A. Bổ sung `\faststats_export_contingency_matrix:nn` & `:nnN` (sau dòng 735)

```latex
\cs_new:Npn \faststats_export_contingency_matrix:nn #1#2
  { \faststats_export_contingency_matrix:nnn {#1} {#2} { } }
\cs_new_protected:Npn \faststats_export_contingency_matrix:nnN #1#2#3
  { \faststats_export_contingency_matrix:nnnN {#1} {#2} { } #3 }
```

#### B. Hỗ trợ khóa `anchor=<bounds|outer>` trong `\StatExportFreqPolygon` (dòng 341–372)

- Giữ `\faststats_export_freq_polygon:nnn` (3 đối số) gọi sang `\faststats_export_freq_polygon:nnnn {#1} {#2} {#3} { bounds }` để tương thích 100% với `test-suite-06-phase6.tex`.
- Bổ sung `\faststats_export_freq_polygon:nnnn` nhận tham số thứ 4 `#4 = anchor`:
  - `bounds` (mặc định): neo tại $(c_1 - h_1/2, 0) = (a_1, 0)$ và $(c_k + h_k/2, 0) = (b_k, 0)$.
  - `outer`: neo tại $(a_1 - h_1/2, 0)$ và $(b_k + h_k/2, 0)$.

```latex
\cs_new:Npn \__faststats_export_polygon_aux:nnnnn #1#2#3#4#5
  {
    % #1=id, #2=y_metric, #3=round, #4=k, #5=anchor (bounds|outer)
    (\__faststats_format_fp:nnn {#1} {#3}
      {
        \str_if_eq:nnTF {#5} { outer }
          { (\seq_item:cn { g__faststats_#1_lower_fp_seq } { 1 }) - (\seq_item:cn { g__faststats_#1_upper_fp_seq } { 1 } - \seq_item:cn { g__faststats_#1_lower_fp_seq } { 1 }) / 2 }
          { (\seq_item:cn { g__faststats_#1_values_fp_seq } { 1 }) - (\seq_item:cn { g__faststats_#1_upper_fp_seq } { 1 } - \seq_item:cn { g__faststats_#1_lower_fp_seq } { 1 }) / 2 }
      },~0)
    \c_space_tl\faststats_export_coords:nnnn {#1} {#2} { value } {#3}
    \c_space_tl(\__faststats_format_fp:nnn {#1} {#3}
      {
        \str_if_eq:nnTF {#5} { outer }
          { (\seq_item:cn { g__faststats_#1_upper_fp_seq } {#4}) + (\seq_item:cn { g__faststats_#1_upper_fp_seq } {#4} - \seq_item:cn { g__faststats_#1_lower_fp_seq } {#4}) / 2 }
          { (\seq_item:cn { g__faststats_#1_values_fp_seq } {#4}) + (\seq_item:cn { g__faststats_#1_upper_fp_seq } {#4} - \seq_item:cn { g__faststats_#1_lower_fp_seq } {#4}) / 2 }
      },~0)
  }
\cs_generate_variant:Nn \__faststats_export_polygon_aux:nnnnn { nnnen }

\cs_new:Npn \faststats_export_freq_polygon:nnnn #1#2#3#4
  {
    \__faststats_export_polygon_aux:nnnen {#1}
      { \tl_if_blank:nTF {#2} { freq } { #2 } }
      {#3}
      { \faststats_get_group_count:n {#1} }
      { \tl_if_blank:nTF {#4} { bounds } { #4 } }
  }
\cs_new:Npn \faststats_export_freq_polygon:nnn #1#2#3
  { \faststats_export_freq_polygon:nnnn {#1} {#2} {#3} { bounds } }
\cs_new_protected:Npn \faststats_export_freq_polygon:nnnN #1#2#3#4
  { \__faststats_assert_exists:nTF {#1} { \tl_set:Nx #4 { \faststats_export_freq_polygon:nnn {#1} {#2} {#3} } } { \tl_clear:N #4 } }
\NewExpandableDocumentCommand \StatExportFreqPolygon { m }
  {
    \__faststats_exp_call_iiii:Neeee \faststats_export_freq_polygon:nnnn
      { \__faststats_kv_extract:nnn {#1} { id } { } }
      { \__faststats_kv_extract:nnn {#1} { y } { freq } }
      { \__faststats_kv_extract:nnn {#1} { round } { } }
      { \__faststats_kv_extract:nnn {#1} { anchor } { bounds } }
  }
```

---

## 3. Kịch bản Kiểm thử Nghiệm thu (`tests/test-suite-07-remediation.tex`)

Tạo file `tests/test-suite-07-remediation.tex` kiểm chứng toàn bộ các bản vá:
1. **Test 1 (Alias & Wrapper `expl3`):**
   - `\StatConfig{id=d_cfg, round=3}` hoạt động đồng nhất với `\StatSetMeta`.
   - Gọi trực tiếp `\faststats_get_var_x:nn`, `\faststats_get_var_y:nn`, `\faststats_get_sd_x:nn`, `\faststats_get_sd_y:nn` và `\faststats_export_contingency_matrix:nn` trong `\edef`.
2. **Test 2 (Tên chuẩn `api_03` & Alias Nhóm 1):**
   - `\StatCreateRepeat{id=rep_kv, a=5, n=4}` và `\StatCreateRawRepeat{id=rep_data, data={4*5}}`.
   - `\StatCreateRange`, `\StatCreateTally`, `\StatCreateVote` (kèm `\StatCreateCategoricalRaw` với `sort=freq_desc` và `sort=alpha`), `\StatCreateCumRelFreq`, và `values={...}` trên `\StatCreateRaw`.
3. **Test 3 (Biên Toán học & Chống Chia cho 0):**
   - `\StatCreateSeries{id=s_zero, data={2020/0, 2021/100}}` $\rightarrow$ `\edef\gr{\StatGrowthRate{id=s_zero, from=1, to=2}}` trả về `NaN` không crash.
   - `\edef\tm{\StatTrimmedMean{id=rep_kv, alpha=0.5}}` trả về `NaN` không crash.
4. **Test 4 (`FreqPolygon` `anchor=bounds|outer`):**
   - Kiểm tra `anchor=bounds` bắt đầu ở `(4, 0)` và `anchor=outer` bắt đầu ở `(3.5, 0)` trên `diem_thi`.
5. **Test 5 (Zero Spurious Spaces):**
   - Kiểm tra `\AssertZeroBox` đạt `0pt` cho toàn bộ các lệnh mới/alias.

### Quy trình Chạy Kiểm thử Toàn hệ thống
1. Áp dụng các bản vá vào `module1/faststats-m1-discrete.code.tex`, `module2/faststats-m2-getters.code.tex`, `module2/faststats-m2-irexport.code.tex`.
2. Tạo `tests/test-suite-07-remediation.tex`.
3. Chạy `pdflatex -interaction=nonstopmode -halt-on-error` lần lượt trên cả 7 bộ kiểm thử (`test-suite-01` đến `test-suite-07`).
4. Xác nhận **100% PASS** trên tất cả các suite và cập nhật bảng điểm trong `reviews/` lên **100.0% (197/197)**.
