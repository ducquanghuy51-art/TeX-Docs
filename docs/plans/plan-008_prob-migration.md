# Plan 008: Chuyển `ProbCompute` sang `TeX-Compute Library` (bước 5, gói thứ nhất)

> Ngày: 2026-12-21. Trạng thái: **thay bởi [plan-010](plan-010_rebuild.md)**. Theo plan-006 (năm pha A–E, cổng G1–G7) và plan-007 (lõi dùng chung đã xong: `expr`, `eval`, vai trò theme, công thức đo). Mẫu: plan-004.

## 1. Gói cũ (đã khảo sát)

`TeX Packages/TeX-Compute Packages/ProbCompute/`, gói `fastprob` 2.1.0, tiền tố `Prob`.

| Phần | Cỡ (dòng) | Số phận |
| :--- | ---: | :--- |
| Hạ tầng: `kernel-bigint` 246, `kernel-rat` 191, `fastprob-bigint.lua` 91, `parser` 464, `store` 118, `msg` 93 | 1.203 | Bỏ: dùng `tccore` (`bigint`, `rat`, `lua`, `number`, `parse`, `store`, `msg`). Chỉ giữ phần phân tích đặc thù (mục 2, `parse`) |
| Tính toán: `comb` 166, `newton` 153, `urn` 144, `incexc` 112, `events` 305, `tree` 309, `contingency` 268, `distributions` 202, `rv` 163, `rv-transform` 170, `solver` 162 | 2.154 | Chuyển thuật toán sang các module `solve-*` |
| `access` 306 (`Get`, `Print`, `Val`, lệnh chung) | 306 | Bỏ phần lõi đã sinh; giữ phần riêng của gói |
| Driver: `exam` 202, `table-driver` 442 | 644 | Bỏ (thư viện không còn driver `explain`, 2026-12-21) |
| Driver: `tikz-driver` 888, `tikz-tree` 617, `tikz-chart` 291, `tikz-layouts` 190, `tikz-theme` 306, `tikz-cornell` 71 | 2.363 | Viết lại thành driver `draw` theo vai trò theme (mục 2.1); `tikz-theme` bỏ vì theme ở lõi |
| `testfiles/` | 10 tệp `.lvt` | Làm chuẩn so sánh (T8) |

Điểm cần biết:

- Lệnh cũ có dạng `\ProbX{id}[khóa=giá trị]`: một lệnh vừa định nghĩa vừa giải. Mã định nghĩa 45 lệnh `\NewDocumentCommand` (kế hoạch ban đầu ghi 24 lệnh tính, in và vẽ; phần còn lại là cấu hình, `Get`, `Print`).
- Gói cũ nạp driver theo tùy chọn (`draw`, `nodraw`, `table`, `all`); gói mới chỉ có `draw`.
- Gói cũ giữ nguyên tới bước 7 (quyết định ngày 2026-12-21). Cấm đồng bộ gói mới vào `~/.fasttex/packages/`.

## 2. Gói mới

`TeX Packages/TeX-Compute Library/ProbCompute/`, gói `fastprob`, tiền tố `Prob`.

| Module | Nội dung | Dùng từ lõi |
| :--- | :--- | :--- |
| `msg`, `parse`, `store` | Thông báo riêng của gói; đọc `C(6,2)*C(4,1)`, danh sách `red:6,blue:4`, điều kiện sự kiện `red>=2`; đối tượng | `msg`, `parse`, `store`, `command` |
| `solve-comb` | Hoán vị, chỉnh hợp, tổ hợp (kể cả lặp), phân bố hộp | `bigint` |
| `solve-newton` | Khai triển nhị thức và `(2x-3/x^2)^6`: số hạng, hệ số lớn nhất, số hạng chứa lũy thừa | `rat`, `expr` (đọc), `bigint` |
| `solve-urn`, `solve-classical` | Xác suất cổ điển, bình hộp (có và không hoàn lại) | `rat` |
| `solve-events` | Sự kiện, xác suất điều kiện, độc lập, bao hàm loại trừ | `rat` |
| `solve-tree` | Cây xác suất, xác suất toàn phần, Bayes | `rat` |
| `solve-contingency` | Bảng hai chiều (đếm, tần suất, kỳ vọng) | `rat` |
| `solve-distribution` | Nhị thức, siêu bội, hình học, Poisson: P(X=k), P(X≤k), kỳ vọng, phương sai | `rat`, `eval` (cho Poisson và tổng) |
| `solve-rv` | Biến ngẫu nhiên rời rạc, bảng phân bố, kỳ vọng, phương sai, biến đổi `aX+b` | `rat` |
| driver `draw` | Cây, Venn, biểu đồ phân bố, hàm phân phối, không gian mẫu, tam giác Pascal | theme, vai trò `tree.*`, `venn.*`, `chart.*` |

### 2.1 Chuyển driver cũ sang hai driver

| Tệp cũ | Về đâu | Ghi chú |
| :--- | :--- | :--- |
| `exam`, `table-driver` | Bỏ | Không còn driver `explain` |
| `tikz-tree`, `tikz-driver` (cây, Venn, không gian mẫu, Pascal) | `draw` | Vai trò `tree.node`, `tree.edge`, `tree.label`, `venn.set`, `venn.universe` |
| `tikz-chart` | `draw` | `chart.bar`, `chart.series.k` (bảng màu tuần hoàn) |
| `tikz-layouts` | `draw` | Bố cục hình (kích thước, nhãn) theo token `layout.*` |
| `tikz-theme` | bỏ | Theme ở lõi |
| `tikz-cornell` | **cần quyết định** (mục 6, Q2) | Bố cục vở Cornell 71 dòng |

## 3. Tên lệnh

Theo plan-003, 6.1 và 6.5: một đối số `khóa = giá trị`, tên `\Prob<Động từ><Đối tượng>`. Lệnh cũ vừa định nghĩa vừa giải nên tách như `LinAlg`.

| Lệnh cũ | Lệnh mới | Nhóm |
| :--- | :--- | :--- |
| `\ProbCount` | `\ProbDefineCount`, `\ProbSolveCount` | N2, N3 |
| `\ProbClassical` | `\ProbDefineClassical`, `\ProbSolveClassical` | N2, N3 |
| `\ProbNewton` | `\ProbDefineNewton`, `\ProbSolveNewton` | N2, N3 |
| `\ProbUrn` | `\ProbDefineUrn`, `\ProbSolveUrn` | N2, N3 |
| `\ProbEvents`, `\ProbEventQuery` | `\ProbDefineEvents`, `\ProbSolveEvents` (truy vấn là khóa `query`) | N2, N3 |
| `\ProbIncExc` | `\ProbSolveIncExc` (khóa `events=`) | N3 |
| `\ProbTree`, `\ProbTotalProb`, `\ProbBayes`, `\ProbTableToTree` | `\ProbDefineTree`, `\ProbSolveTree` (khóa `ask=total` hoặc `bayes`), `\ProbDefineTree{from=table}` | N2, N3 |
| `\ProbTable` | `\ProbDefineTable`, `\ProbSolveTable` | N2, N3 |
| `\ProbBinomial`, `\ProbHypergeom`, `\ProbGeometric`, `\ProbPoisson` | `\ProbDefineDistribution{kind=...}`, `\ProbSolveDistribution` | N2, N3 |
| `\ProbRV`, `\ProbRVTransform` | `\ProbDefineRV`, `\ProbSolveRV` (khóa `transform=`) | N2, N3 |
| `\ProbBuildTrueFalse`, `\ProbPrintTrueFalseItems`, `\ProbFormatShortAnswer` | Bỏ (đề thi không còn nơi trong thư viện) | |
| `\ProbPrintNewton`, `\ProbPrintTreeTable`, `\ProbPrintTable`, `\ProbPrintRVTable` | Bỏ (bảng thuộc driver `explain` đã gỡ) | |
| `\ProbExplainBayes` | Bỏ | |
| `\ProbDrawTree`, `\ProbDrawVenn`, `\ProbDrawDistribution`, `\ProbDrawCDF`, `\ProbDrawSampleSpace`, `\ProbDrawPascal` | giữ tên | N5 |
| `\ProbExportCoords` | `\ProbDrawCoords` | N5 |
| `\ProbVal`, `\ProbGet`, `\ProbPrint`, `\ProbSetup`, `\ProbScope`, `\ProbClear` | lệnh chung do lõi sinh | |
| `\ProbTheme`, `\ProbDefineTheme` | `\TCTheme`, `\TCDefineTheme` | N6 |
| `\ProbValStrict`, `\ProbRequireVersion`, `\ProbScopeBegin/End`, `\ProbSetupPush/Pop`, `\ProbClearWorkspace` | bỏ | |

Không giữ tương thích ngược (plan-003, nguyên tắc 1). Bảng này gộp các lệnh tính (`Count`, `Classical`, `Newton`, `Urn`, `Events`, `Tree`, `Table`, `Distribution`, `RV`) thành 9 cặp Define/Solve; chi tiết khóa chốt ở đợt đầu của từng module.

## 4. Các đợt

Mỗi đợt kết thúc bằng test `.lvt`, push và Actions xanh. Pha A–E của plan-006 ứng với: A là mục 1–3 này, B đợt 8a–8d, C đợt 8e–8f, D–E đợt 8g.

| Đợt | Việc | Cổng |
| :--- | :--- | :--- |
| 8a | Khung gói, `msg`, `parse`, `store`; lệnh `\ProbDefine...`; `bench/load.tex`, `load-drivers.tex` sinh sẵn | G5, G2 phần đã có |
| 8b | `solve-comb`, `solve-newton`, `solve-classical`, `solve-urn`, oracle Python (`math.comb`, `Fraction`) | G1 |
| 8c | `solve-events`, `solve-tree`, `solve-contingency` | G1 |
| 8d | `solve-distribution`, `solve-rv`; vòng lặp nặng (tổng, hàm phân phối) qua `tccore-eval` | G1, G3 |
| 8e | ~~`access`, driver `explain`~~: hủy (2026-12-21). Đợt 8e nay là phần của 8f | |
| 8f | Driver `draw` (có thể tách hai đợt: cây và Venn; biểu đồ và còn lại), thêm vai trò theme còn thiếu nếu cần | G7, T7, T9, so ảnh |
| 8g | So với gói cũ (T8), đo G2 và G3, `solve.tex` và mốc G4, tài liệu, sửa plan theo vấp váp | G1–G7 |

## 5. Đối chiếu với gói cũ (T8)

Công cụ: `tools/legacy/prob.py` (hồ sơ mới, theo khung của 5.0a). Mỗi loại bài từ 100 ca ngẫu nhiên, cùng đầu vào cho hai gói, so từng trường.

| Hạng mục | Trường được so |
| :--- | :--- |
| Tổ hợp (hoán vị, chỉnh hợp, tổ hợp) | giá trị (số lớn) |
| Xác suất cổ điển | `prob` (phân số) |
| Nhị thức Newton | số số hạng, hệ số, số hạng chứa lũy thừa, hệ số lớn nhất |
| Bình hộp | `prob` |
| Sự kiện, bao hàm loại trừ | xác suất từng sự kiện, điều kiện, độc lập |
| Cây, toàn phần, Bayes | các xác suất nhánh, toàn phần, hậu nghiệm |
| Bảng hai chiều | tần suất, kỳ vọng |
| Phân phối (4 loại) | P(X=k), P(X≤k) (phân số hoặc 8 chữ số với Poisson), kỳ vọng, phương sai |
| Biến ngẫu nhiên | bảng phân bố, kỳ vọng, phương sai, biến đổi |

Gói cũ có thể dừng giữa chừng khi một tài liệu chứa quá nhiều ca (gặp ở LinAlg), nên giữ chạy theo lô.

## 6. Cần bạn duyệt

| # | Quyết định | Đề xuất |
| :--- | :--- | :--- |
| Q1 | Tách lệnh cũ thành cặp `Define`/`Solve` như LinAlg, gộp các lệnh tính thành 9 cặp (mục 3) | Duyệt; chi tiết khóa chốt khi viết từng module |
| Q2 | `tikz-cornell` (bố cục vở Cornell 71 dòng) | Bỏ khỏi `draw`: không liên quan tới xác suất, và bố cục trang không thuộc hai driver. Nếu cần, đưa vào theme `cornell-pastel` đã có ở lõi |
| Q3 | Poisson dùng `e^(-λ)`: kết quả là số thực, không là phân số | Giữ số thực 8 chữ số thập phân, so với gói cũ ở mức đó; các phân bố còn lại giữ phân số chính xác |
| Q4 | Thứ tự đợt: tính toán (8b–8d) trước, driver sau (8e–8f) | Duyệt |

## 7. Rủi ro

| Rủi ro | Giảm thiểu |
| :--- | :--- |
| Gói cũ có ngữ nghĩa ngầm trong `events` (305 dòng) và `tree` (309 dòng), khó thấy qua tên lệnh | Pha A kiểm kê từng lệnh và khóa trước khi viết (đợt 8a), đối chiếu bằng test cũ |
| Hệ số nhị thức và tổ hợp rất lớn: gói cũ có Lua, gói mới dùng `bigint` của lõi | Oracle Python với số tới 60 chữ số; đo G3 so với gói cũ có Lua |
| Vẽ cây và Venn là phần lớn nhất (2.363 dòng cũ) | Ảnh chuẩn so trên Actions, như LinAlg (`images.py`) |
| Poisson và hàm phân phối lặp nhiều bước trên pdfTeX | Dùng `tccore-eval` (Lua trên LuaTeX, cảnh báo `slow-loop` ở nơi khác); đo ở 8d |
| Ba tệp driver cũ (`exam`, `table-driver`, `tikz-theme`) vẫn cần cho gói cũ tới bước 7 | Không xóa; chỉ gói mới không dùng |

## 8. Kết quả

### 8a. Khung gói, đọc giá trị, các lệnh Define (2026-12-21)

Đã làm: gói `fastprob` trong `TeX Packages/TeX-Compute Library/ProbCompute` với module `msg`, `parse`, `store` và chín lệnh `\ProbDefine…` (`Count`, `Classical`, `Newton`, `Urn`, `Events`, `Tree`, `Table`, `Distribution`, `RV`); oracle `tools/oracles/fastprob.py` (200 ca: xác suất, tổng phần đa thức, cây, biến ngẫu nhiên); 6 tệp test, đạt trên pdfTeX, XeTeX, LuaTeX; tài liệu dựng không còn Overfull hay Warning.

Khác với kế hoạch:

- Luật tên module (S4) chỉ cho `msg`, `parse`, `store`, `solve-*`, `access`, `export`. Mỗi lệnh Define nằm trong module của bài giải sau này: `solve-events`, `solve-tree`, `solve-contingency`, `solve-distribution`, `solve-rv`; `Count`, `Classical`, `Newton`, `Urn` nằm trong `store`. Lệnh `\ProbSolve…` sẽ thêm vào cùng các module đó.
- Tên khóa đổi để mỗi tên có một nghĩa: nhãn của biến cố là `names`, nhánh sau của cây là `children`. Khóa `p-a-union-b` của gói cũ bỏ, dùng `p-union`; cần đối chiếu ở đợt 8c.
- `\ProbDefineTree{from=…}` (dựng cây từ bảng) hoãn tới 8c, vì cần bảng đã giải.
- Biểu thức đếm và biểu thức Newton mới kiểm hình dạng (ký tự, ngoặc, toán tử đầu/cuối); tính giá trị ở 8b.
- Bình: 2 đến 5 loại; `ordered` mặc định `true` khi lấy có hoàn lại, `false` khi không hoàn lại (như gói cũ).
- `solve.tex` hiện chỉ gọi các lệnh Define; mốc G4 lấy sau khi có lệnh giải (8d).
- Test `define-01` mang tên cũ của module đã tách; để nguyên, đổi tên khi thêm test của từng `solve-*`.

Bài học expl3 thêm: `\str_set:Nn` không khai triển biến tl (dùng `\str_set:Ne`); `\int_compare:nNn` không nhận `<=` (dùng `\int_compare:n`); `\regex_match_p:nV` không tồn tại (đặt kết quả vào biến bool); `\seq_if_in:Nn` so từng ký tự kể cả mã loại, nên tên từ chuỗi phải cùng loại; dòng mã dài hơn khoảng 74 ký tự sau khi `@@` mở rộng gây Overfull trong tài liệu.

### 8b. Đếm, Newton, xác suất cổ điển, bình (2026-12-21)

Đã làm: bốn module `solve-comb`, `solve-newton`, `solve-classical`, `solve-urn` với các lệnh `\ProbSolveCount`, `\ProbSolveNewton`, `\ProbSolveClassical`, `\ProbSolveUrn`; bốn test `solve-*-01` đạt trên ba engine; oracle mỗi module (so với `math`, `Fraction`, vét cạn bằng `itertools`); tài liệu sạch Overfull và Warning. Viết song song bằng subagent (model sonnet), mỗi agent trong một bản sao riêng của thư viện (worktree không dùng được trên Windows vì đường dẫn quá dài trong `TeX-Style Packages/Book`); `solve-classical` và `solve-urn` chờ `solve-comb`.

Trường kết quả (ghi thêm vào đối tượng, lệnh lỗi không ghi gì):

| Lệnh | Trường |
| :--- | :--- |
| Count | `value`, `formula` |
| Classical | `n_a`, `n_omega`, `prob`; thêm `complement_count`, `complement_prob` nếu `complement=true` (`prob` vẫn là thuận lợi/mẫu, như gói cũ) |
| Newton | `n`, `term_count`, `coeff.i`, `power.i`; `other`, `power2.i` nếu có chữ thứ hai; `found`, `found_index`, `found_coeff`; `max_coeff`, `max_coeff_index`, `max_coeff_power` |
| Urn | `n_a`, `n_omega`, `prob`, `complement_count`, `complement_prob` |

Khác gói cũ (cần ánh xạ ở 8g): Newton đổi `coeff.k` thành `coeff.i`, `found_k` thành `found_index`, `max_coeff_k` thành `max_coeff_index` (đếm theo thứ tự in ra) và bỏ các trường chữ `general_term`, `power_eq`, `term.k`, `expansion`, `found_ks`, `found_term`; Classical và Urn bỏ `formula_a`, `formula_omega`.

Giới hạn: `solve-newton` nhận đúng hai số hạng, n từ 1 đến 200, không số thập phân, không ngoặc lồng (ca nặng như `(-6/5*x^4-3*x)^170` với `find-max-coeff` mất khoảng 18 giây); `solve-urn` đếm theo từng tổ hợp số quả mỗi loại nên chậm với lượt lấy rất dài có hoàn lại trên 5 loại; tên loại không được là `and`, `or`, `not`; đối số của `C`, `A`, `P`, `!` từ 0 đến 200, số mũ từ 0 đến 1000.

Bài học thêm: mỗi tên thông báo phải xuất hiện trong test (ghi một dòng chú thích đầu tệp); thông báo không được chứa tên lệnh người dùng (luật A4).

### 8c. Biến cố, bao hàm loại trừ, cây, bảng (2026-12-21)

Đã làm: bốn lệnh giải `\ProbSolveEvents`, `\ProbSolveIncExc`, `\ProbSolveTree`, `\ProbSolveTable` (module `solve-events`, `solve-incexc` mới, `solve-tree`, `solve-contingency`); mỗi module có test `solve-*-01` đạt trên ba engine và oracle riêng; tài liệu sạch. Viết bằng bốn subagent song song như 8b.

Quyết định: dựng cây từ bảng bằng `\ProbSolveTable{into=...}` thay cho `from=` ở plan; `p-a-union-b` vẫn bỏ (dùng `p-union`).

Điểm cần nhớ:
- Khóa `into` của lõi có kiểu macro, nên viết `into=\res` và đối tượng mới có id `res` (chỉ chữ cái). Muốn viết `into=res` phải đổi kiểu khóa trong `core/src/tccore-setup.dtx` (ảnh hưởng mọi gói); chưa làm.
- Events: giải hệ tuyến tính trên 4 hoặc 8 vùng bằng Gauss–Jordan chính xác; dữ liệu không xác định hết các vùng thì báo `events-underdetermined` và không ghi gì (gói cũ ghi phần tính được). Trường dùng gạch nối: `p-union`, `p-only-a`, `p-neither`, `p-not-a`, `is-independent`, `region.xy`; truy vấn ghi `prob`, `regions`.
- IncExc: 2 đến 4 tập, phải nêu đủ giao; trường `union`, `exactly.k`, `at_least.k`, và với `universe` thêm `neither`, `prob_neither`, `prob_union`; tên tập chỉ chữ, số, gạch ngang.
- Tree: `ask=total` ghi `term.i`, `prob`, `complement`; `ask=bayes` ghi `denominator`, `numerator`, `posterior`, `prob`, `numerator.<A>`, `posterior.<A>`; cây hai mức.
- Table: ghi `total`, `row.i.sum`, `col.j.sum`, `row.i.p`, `col.j.p`, `joint.i.j`, `cond_row.i.j`, `cond_col.i.j`, `independent`; cây từ bảng theo `first=row|col`.

### 8d. Phân phối và biến ngẫu nhiên (2026-12-21)

Đã làm: `\ProbSolveDistribution{id,at}` và `\ProbSolveRV{id,linear,sum,markov-a,chebyshev-k,into}`; test `solve-distribution-01` và `solve-rv-01` đạt trên ba engine, oracle riêng, tài liệu sạch; `bench/solve.tex` nay gọi các lệnh Solve (mỗi loại một lệnh, lặp 5 lần): biên dịch được, 5 giây trên pdfTeX và 8 giây trên LuaTeX ở máy này. Mốc G4 do job `perf` trên Actions tự dựng lại từ nhánh gốc (không cần ghi vào `baseline.json`). Viết bằng hai subagent song song.

Phân phối: nhị thức, siêu bội, hình học giữ phân số chính xác; Poisson là số thực 8 chữ số, `λ` và `e^-λ` tính bằng `\tc_expr_fp:nnN`, phần còn lại bằng truy hồi `\fp_eval:n` (`tc_expr_sum` không dùng được vì biểu thức lõi không có giai thừa). Trường: `pmf.k`, `cdf.k`, `support`, `mass`, `median`, `mode`, `mean`, `variance`, `tail` (hình học và Poisson), với `at` thêm `pmf_at`, `cdf_at`, `sf_at`; `precision` của Poisson bị bỏ qua. `var` cũ (phương sai) đổi thành `variance` vì `var` là tên biến.

Tốc độ (LuaTeX, trừ khi ghi khác): Poisson λ=50, max-k=200: 4,5 s (pdfTeX 2,5 s); hình học max-k=200: 6,2 s (pdfTeX 16,6 s); nhị thức n=40: 4,8 s, n=80: 9,2 s (pdfTeX hơn 100 s), n=200 hơn 100 s; siêu bội pop=60, draw=20: 4,3 s (pdfTeX 10,2 s), pop=500 không xong sau 3 phút. Chi phí nằm ở ước chung lớn của số nguyên 60 đến 100 chữ số trong lõi, không ở vòng lặp của gói: bảng chính xác cỡ lớn không dùng được trên pdfTeX và XeTeX.

Biến ngẫu nhiên: không có phép biến đổi thì ghi `mean`, `mean_square`, `variance`, `sd`, `median`, `modes`, `mode.j`, `cdf.i`; `linear=a,b` ghi `linear_mean`, `linear_variance`; `sum=m` (1..50) ghi `sum_m`, `sum_mean`, `sum_variance`; `markov-a`, `chebyshev-k` ghi `markov_*`, `chebyshev_*` (`bound`, `actual`, `prob`, `method`, `holds`); `into=\res` cần đúng một phép biến đổi và tạo đối tượng mới. Chưa có: bảng của tổng m bản sao, dạng `sum=id1,id2` của gói cũ. `\ProbDefineRV` không gộp giá trị lặp nên mode và median sai nếu có giá trị lặp.

Lỗi nhỏ còn lại: `\@@_positive:nnN` báo `bad-value` hai lần khi chữ không phải số (ví dụ `chebyshev-k=a`); sửa sẽ đổi mọi `.tlg` có dùng nó, để dành.

Phụ thuộc: `solve-distribution` dùng `\@@_choose:nnN` của `solve-comb`, đã khai báo trong `package.toml`.

## 9. Đợt 8e: hủy (2026-12-21)

Kế hoạch 8e ban đầu (driver `explain` với bảng, lời giải cây và đề đúng sai) đã bị hủy. Lý do và quyết định:

- Người dùng chỉ ra rằng LinAlg không có lệnh đề thi, và plan-006 nói đề thi phải dùng chung một cài đặt ở lõi, thử ở `SeqCompute` trước. Kế hoạch 8e đã bỏ qua điều đó và bảng lệnh 8a (viết từ tên lệnh gói cũ) đã được chép sang mà không đối chiếu.
- Quyết định cuối: **thư viện chỉ giữ driver `draw`**. Driver `explain` bị gỡ khỏi `LinAlgCompute` (lệnh `\LPTable...`, `\LPExplain...`, tùy chọn, tệp driver, test, khóa `brackets`, `model`, thông báo `casio-size`), khỏi lõi (vai trò `table*`, `explain*`, token `layout.explain-fill` và nhóm `palette.*`, tùy chọn `explain`), khỏi công cụ kiểm (`check.py`, `images.py`, mẫu `SampleCompute`) và khỏi các plan.
- Việc đã làm cho 8e (module `access`, khung `explain`, ba tệp driver, ba agent) bị bỏ, không chép về cây chính.
- Các lệnh bảng, lời giải và đề thi của `ProbCompute` không còn kế hoạch. Nếu cần lại, đề xuất bằng văn bản và chờ duyệt (plan-006, mục 2.1).
- Đợt kế tiếp là 8f: driver `draw` (cây, Venn, biểu đồ, hàm phân phối, không gian mẫu, tam giác Pascal).
