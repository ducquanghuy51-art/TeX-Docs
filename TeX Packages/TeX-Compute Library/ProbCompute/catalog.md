# Kiểm kê `ProbCompute` (thẻ `P-Prob-A`)

Tài liệu kiểm kê toàn bộ 49 lệnh của `ProbCompute` cũ (`docs/plans/plan-010/legacy-prob.md`) và ánh xạ sang 10 đối tượng của `ProbCompute` mới theo thủ tục Phụ lục E (`docs/plans/plan-010/E-catalog.md`).

> **Ghi chú đặc thù khi chuyển từ tag `compute-ref-2026-12-22` (mục §6.3):**
> 1. **Lỗi `\@@_positive:nnN` báo `bad-input` hai lần**: trong `src/fastprob-parse.dtx` dòng 159–167 của tag, `\@@_positive:nnN` gọi `\@@_number:nnN` trước; khi cú pháp sai, `\@@_number:nnN` đã báo lỗi và đặt `#3` thành `{0}{1}`, sau đó điều kiện `\int_compare:nNnT { \tl_head:N #3 } < { 1 }` tiếp tục kích hoạt và gọi `\@@_bad_value:nn` lần thứ hai. **Cần sửa ở thẻ O** (chỉ kiểm tra `<= 0` khi bước parse số thành công).
> 2. **Bảng nhị thức chính xác lớn chậm**: theo chú thích trong `src/fastprob-solve-distribution.dtx` dòng 48–52 của tag, bảng nhị thức chính xác với `n=40` mất vài giây, gần `n=200` có thể mất hàng phút trên engine không phải LuaTeX. Đặt `limits` mặc định theo số đo CI (đề xuất ban đầu `n ≤ 40`, nâng có chủ ý qua khóa `limit` lên tối đa `200`).
> 3. **Gom khóa `Events` theo G4**: trong tag `compute-ref-2026-12-22`, `ProbDefineEvents` có 14 khóa miền (`p-a`, `p-b`, `p-c`, `p-ab`, `p-ac`, `p-bc`, `p-abc`, `p-union`, `p-a-given-b`, `p-b-given-a`, ...), vượt trần 10 khóa nhập của G4. Catalog gom các xác suất cho trước vào một khóa `event-probs` (list<text>, dạng `A:1/2, B:1/3, A&B:1/6`).

---

## Đối tượng `Count`

Nghĩa: Phép đếm tổ hợp (giai thừa, chỉnh hợp, tổ hợp, tổ hợp lặp, đa thức, mất thứ tự, Stirling loại 2, Catalan).
Khóa nhập: `op` (choice: fact, perm, comb, comb-rep, multinomial, derangement, stirling2, catalan, bắt buộc), `n` (int), `k` (int), `parts` (list<int>)
Khóa giải: (không)
Trường: `value` (int)
Vẽ: không
Giới hạn: `n`, `k` không âm; với `perm`/`comb` yêu cầu `0 ≤ k ≤ n`. Giới hạn trên của `n` đặt theo số đo CI `bench` (nâng qua khóa `limit`).
Lệnh cũ gộp vào: `\ProbCount`
Nguồn thuật toán: tag `src/fastprob-solve-comb.dtx` (326 dòng); cũ `src/fastprob-comb.code.tex`

## Đối tượng `Newton`

Nghĩa: Khai triển nhị thức Newton, tìm hệ số theo lũy thừa và hệ số lớn nhất.
Khóa nhập: `expr` (text, bắt buộc), `var` (text, mặc định `x`), `find-power` (int), `find-max-coeff` (bool, mặc định `false`), `order` (choice: asc, desc, mặc định `desc`)
Khóa giải: (không)
Trường: `n` (int), `term-count` (int), `other` (text), `coeffs` (list<rat>), `powers` (list<int>), `powers2` (list<int>), `found` (bool), `found-index` (int), `found-coeff` (rat), `max-coeff` (rat), `max-coeff-index` (int), `max-coeff-power` (int)
Vẽ: có (tam giác Pascal); đọc `n`, `coeffs`
Giới hạn: số mũ `n` nguyên không âm; đặt trần mặc định theo số đo CI `bench` (nâng qua `limit`).
Lệnh cũ gộp vào: `\ProbNewton`, `\ProbDrawPascal` (Draw)
Nguồn thuật toán: tag `src/fastprob-solve-newton.dtx` (669 dòng); cũ `src/fastprob-newton.code.tex`, `drivers/fastprob-tikz-driver.code.tex` (dòng 777)

## Đối tượng `Classical`

Nghĩa: Xác suất cổ điển từ biểu thức đếm kết quả thuận lợi và không gian mẫu.
Khóa nhập: `favorable` (text, bắt buộc), `omega` (text, bắt buộc), `complement` (bool, mặc định `false`)
Khóa giải: (không)
Trường: `n-a` (int), `n-omega` (int), `prob` (rat), `complement-count` (int), `complement-prob` (rat)
Vẽ: có (không gian mẫu); đọc `n-a`, `n-omega`
Giới hạn: `n-omega > 0`, `0 ≤ n-a ≤ n-omega`.
Lệnh cũ gộp vào: `\ProbClassical`, `\ProbDrawSampleSpace` (Draw)
Nguồn thuật toán: tag `src/fastprob-solve-classical.dtx` (500 dòng); cũ `src/fastprob-comb.code.tex`, `drivers/fastprob-tikz-driver.code.tex` (dòng 628)

## Đối tượng `Urn`

Nghĩa: Bài toán rút bóng / chọn phần tử từ hộp theo nhiều loại, có hoặc không hoàn lại, có hoặc không thứ tự.
Khóa nhập: `items` (list<text>, bắt buộc; dạng `tên:số`), `draw` (int, bắt buộc), `replace` (bool, mặc định `false`), `ordered` (bool, mặc định `false`), `event` (text, bắt buộc)
Khóa giải: (không)
Trường: `n-a` (int), `n-omega` (int), `prob` (rat), `complement-count` (int), `complement-prob` (rat)
Vẽ: có (không gian mẫu); đọc `items`, `draw`, `n-a`, `n-omega`
Giới hạn: tổng số phần tử và `draw` tuân theo giới hạn đếm của `Count`.
Lệnh cũ gộp vào: `\ProbUrn`, `\ProbDrawSampleSpace` (Draw)
Nguồn thuật toán: tag `src/fastprob-solve-urn.dtx` (381 dòng); cũ `src/fastprob-urn.code.tex`

## Đối tượng `IncExc`

Nghĩa: Nguyên lý bao hàm – loại trừ trên các tập hữu hạn và tập nền.
Khóa nhập: `sets` (list<text>, bắt buộc; dạng `A:40, A&B:12`), `universe` (int)
Khóa giải: (không)
Trường: `universe` (int), `union` (int), `neither` (int), `prob-union` (rat), `prob-neither` (rat), `at-least` (list<int>), `exactly` (list<int>), `exactly-zero` (int)
Vẽ: có (biểu đồ Venn); đọc `sets`, `universe`, `union`, `neither`
Giới hạn: 2–3 tập hợp (theo giới hạn vẽ Venn và số vùng giao).
Lệnh cũ gộp vào: `\ProbIncExc`, `\ProbDrawVenn` (Draw)
Nguồn thuật toán: tag `src/fastprob-solve-incexc.dtx` (388 dòng); cũ `src/fastprob-incexc.code.tex`

## Đối tượng `Events`

Nghĩa: Hệ 2 hoặc 3 biến cố với các xác suất cho trước, kiểm tra độc lập/xung khắc và truy vấn biến cố hợp, giao, đối, có điều kiện.
Khóa nhập: `count` (int, mặc định `2`, miền 2–3), `names` (list<text>), `event-probs` (list<text>, bắt buộc; dạng `A:1/2, B:1/3, A&B:1/6`, hỗ trợ `A`, `B`, `C`, `A&B`, `A&C`, `B&C`, `A&B&C`, `union`, `A|B`, `B|A`), `independent` (bool, mặc định `false`), `mutually-exclusive` (bool, mặc định `false`)
Khóa giải: `query` (text), `given` (text)
Trường: `names` (list<text>), `regions` (int), `region-probs` (list<rat>), `is-independent` (bool), `is-exclusive` (bool), `p-union` (rat), `p-neither` (rat), `p-given` (rat), `query-prob` (rat), `query-regions` (list<text>)
Vẽ: có (biểu đồ Venn); đọc `names`, `region-probs`
Giới hạn: `count` ∈ {2, 3}. Các khóa xác suất được gom vào `event-probs` để tuân thủ G4 (≤ 10 khóa nhập).
Lệnh cũ gộp vào: `\ProbEvents`, `\ProbEventQuery` (Solve), `\ProbDrawVenn` (Draw)
Nguồn thuật toán: tag `src/fastprob-solve-events.dtx` (739 dòng); cũ `src/fastprob-events.code.tex`, `drivers/fastprob-tikz-driver.code.tex` (dòng 359)

## Đối tượng `Tree`

Nghĩa: Sơ đồ cây xác suất, tính xác suất toàn phần và xác suất hậu nghiệm Bayes.
Khóa nhập: `branches` (list<text>, bắt buộc; dạng `tên/xác-suất`), `children` (list<text>; dạng `cha/con/xác-suất`), `root-label` (text)
Khóa giải: `ask` (choice: total, bayes), `event` (text), `hypothesis` (text), `evidence` (text)
Trường: `prob` (rat), `complement` (rat), `numerator` (rat), `denominator` (rat), `posterior` (rat), `branch-names` (list<text>), `branch-probs` (list<rat>), `child-parents` (list<text>), `child-names` (list<text>), `child-probs` (list<rat>)
Vẽ: có (cây xác suất); đọc `root-label`, `branch-names`, `branch-probs`, `child-parents`, `child-names`, `child-probs`
Giới hạn: mỗi mức tổng xác suất phải bằng 1.
Lệnh cũ gộp vào: `\ProbTree`, `\ProbTotalProb` (Solve, `ask = total`), `\ProbBayes` (Solve, `ask = bayes`), `\ProbDrawTree` (Draw)
Nguồn thuật toán: tag `src/fastprob-solve-tree.dtx` (458 dòng); cũ `src/fastprob-tree.code.tex`, `drivers/fastprob-tikz-driver.code.tex` (dòng 213)

## Đối tượng `Table`

Nghĩa: Bảng chéo (bảng liên hợp) theo số lượng hoặc xác suất; kiểm tra độc lập hàng/cột và chuyển thành cây xác suất.
Khóa nhập: `counts` (text; các hàng cách nhau bởi `;`), `probs` (text; các hàng cách nhau bởi `;`), `rows` (list<text>), `cols` (list<text>), `row-labels` (list<text>), `col-labels` (list<text>)
Khóa giải: `first` (choice: row, col)
Trường: `nrows` (int), `ncols` (int), `total` (rat), `independent` (bool), `row-sums` (list<rat>), `col-sums` (list<rat>), `cells` (list<rat>), `branch-names` (list<text>), `branch-probs` (list<rat>)
Vẽ: không
Giới hạn: chỉ nhập một trong hai `counts` hoặc `probs`; với `probs` tổng phải bằng 1.
Lệnh cũ gộp vào: `\ProbTable`, `\ProbTableToTree` (Solve, `first`), `\ProbBayes` (trường hợp dùng từ bảng)
Nguồn thuật toán: tag `src/fastprob-solve-contingency.dtx` (449 dòng); cũ `src/fastprob-contingency.code.tex`

## Đối tượng `Distribution`

Nghĩa: Phân phối xác suất rời rạc chuẩn (nhị thức, siêu bội, hình học, Poisson).
Khóa nhập: `kind` (choice: binomial, hypergeom, geometric, poisson, bắt buộc), `n` (int), `p` (rat), `pop` (int), `success` (int), `draw` (int), `lambda` (rat), `max-k` (int), `var` (text, mặc định `X`)
Khóa giải: `at` (int)
Trường: `support` (list<int>), `pmf` (list<rat>), `cdf` (list<rat>), `mass` (rat), `tail` (rat), `mean` (rat), `variance` (rat), `median` (rat), `mode` (int), `pmf-at` (rat), `cdf-at` (rat), `sf-at` (rat)
Vẽ: có (biểu đồ phân phối và hàm phân phối `cdf`); đọc `support`, `pmf`, `cdf`, `var`
Giới hạn: `binomial` bảng chính xác lớn chậm (`n=40` mất vài giây, `n` gần `200` mất hàng phút trên non-LuaTeX); đề xuất đặt mặc định `n ≤ 40` (nâng qua `limit` tới `200`). `geometric` mặc định `max-k=10`, `poisson` mặc định `max-k=12` (trần nâng qua `limit` tới `200`). `hypergeom`: `pop ≤ 99999`, `0 ≤ success, draw ≤ pop`. Kiểu `pmf`/`cdf`/`pmf-at`/`cdf-at`/`sf-at`: chính xác (`rat`) cho `binomial`, `hypergeom`, `geometric`; dùng `real` cho `poisson` (chứa nhân tử vô tỉ $e^{-\lambda}$). Khóa `precision` cũ được thay bằng khóa chung `decimals` của lõi.
Lệnh cũ gộp vào: `\ProbBinomial` (`kind = binomial`), `\ProbHypergeom` (`kind = hypergeom`), `\ProbGeometric` (`kind = geometric`), `\ProbPoisson` (`kind = poisson`), `\ProbDrawDistribution` (Draw), `\ProbDrawCDF` (Draw)
Nguồn thuật toán: tag `src/fastprob-solve-distribution.dtx` (736 dòng); cũ `src/fastprob-distributions.code.tex`, `drivers/fastprob-tikz-driver.code.tex` (dòng 476, 478)

## Đối tượng `RV`

Nghĩa: Biến ngẫu nhiên rời rạc tổng quát, thống kê kỳ vọng/phương sai/trung vị/mốt, biến đổi tuyến tính, tổng bản sao độc lập và bất đẳng thức Markov/Chebyshev.
Khóa nhập: `dist` (list<text>, bắt buộc; dạng `x/p` hoặc `x/auto`), `var` (text, mặc định `X`)
Khóa giải: `linear` (text; `a, b` cho $aX+b$), `sum` (int; tổng $m$ bản độc lập cùng phân phối), `markov-a` (rat), `chebyshev-k` (rat)
Trường: `n` (int), `x` (list<rat>), `p` (list<rat>), `cdf` (list<rat>), `mean` (rat), `mean-square` (rat), `variance` (rat), `sd` (real), `median` (rat), `modes` (list<rat>)
Vẽ: có (biểu đồ phân phối và hàm phân phối `cdf`); đọc `x`, `p`, `cdf`, `var`
Giới hạn: tổng xác suất phải bằng 1; tối đa một giá trị `auto`. Trường `sd` dùng `real` khi phương sai không phải bình phương số hữu tỉ.
Lệnh cũ gộp vào: `\ProbRV`, `\ProbRVTransform` (Solve), `\ProbDrawDistribution` (Draw), `\ProbDrawCDF` (Draw)
Nguồn thuật toán: tag `src/fastprob-solve-rv.dtx` (609 dòng); cũ `src/fastprob-rv.code.tex`, `src/fastprob-rv-transform.code.tex`

---

## Đối chiếu khóa với `keys.toml`

- **Khóa dùng lại từ `keys.toml` (trùng nghĩa)**: `id`, `from`, `into`, `decimals` (thay cho `precision` cũ của `Distribution`), `locale`, `on-error`, `preset`, `theme`, `style`, `limit`.
- **Khóa tránh xung đột**: `form` trong `keys.toml` mang nghĩa *"Dạng trình bày khi in"* (`auto`, `fraction`, `mixed`, `decimal`, `percent`), không dùng lại cho nghĩa khác. `a`, `b` thuộc `fastsample`, không dùng trong `ProbCompute`.
- **Khóa mới của `ProbCompute`** (chưa có trong `keys.toml`, sẽ đăng ký ở thẻ D/P khi hợp nhất): `op`, `n`, `k`, `parts`, `favorable`, `omega`, `complement`, `expr`, `var`, `find-power`, `find-max-coeff`, `order`, `items`, `draw`, `replace`, `ordered`, `event`, `count`, `names`, `event-probs`, `independent`, `mutually-exclusive`, `query`, `given`, `sets`, `universe`, `branches`, `children`, `root-label`, `ask`, `hypothesis`, `evidence`, `counts`, `probs`, `rows`, `cols`, `row-labels`, `col-labels`, `first`, `kind`, `p`, `pop`, `success`, `lambda`, `max-k`, `at`, `dist`, `linear`, `sum`, `markov-a`, `chebyshev-k`.

---

## Bảng kết luận (49 lệnh)

| Lệnh cũ | Kết luận |
| :--- | :--- |
| `\ProbBayes` | Solve `Tree` (`ask = bayes`) hoặc `Table` |
| `\ProbBinomial` | Define `Distribution` (`kind = binomial`) |
| `\ProbBuildTrueFalse` | bỏ: lời giải, đề thi: không còn trong thư viện |
| `\ProbClassical` | Define `Classical` |
| `\ProbClearWorkspace` | lõi: `Clear` |
| `\ProbCount` | Define `Count` |
| `\ProbDefineTheme` | lõi: `\TCTheme` |
| `\ProbDrawCDF` | Draw `Distribution` / `RV` (dạng cdf) |
| `\ProbDrawDistribution` | Draw `Distribution` / `RV` |
| `\ProbDrawPascal` | Draw `Newton` |
| `\ProbDrawSampleSpace` | Draw `Classical` / `Urn` |
| `\ProbDrawTree` | Draw `Tree` |
| `\ProbDrawVenn` | Draw `Events` / `IncExc` |
| `\ProbEventQuery` | Solve `Events` (`query`, `given`) |
| `\ProbEvents` | Define `Events` |
| `\ProbExplainBayes` | bỏ: lời giải, đề thi: không còn trong thư viện |
| `\ProbExportCoords` | lõi: `Export` |
| `\ProbFormatShortAnswer` | bỏ: lời giải, đề thi: không còn trong thư viện |
| `\ProbGeometric` | Define `Distribution` (`kind = geometric`) |
| `\ProbGet` | lõi: `Get` |
| `\ProbHypergeom` | Define `Distribution` (`kind = hypergeom`) |
| `\ProbIncExc` | Define `IncExc` |
| `\ProbNewton` | Define `Newton` |
| `\ProbPoisson` | Define `Distribution` (`kind = poisson`) |
| `\ProbPrint` | lõi: `Print` |
| `\ProbPrintNewton` | bỏ: trình bày dạng bảng, chữ: không còn trong thư viện |
| `\ProbPrintRVTable` | bỏ: bảng |
| `\ProbPrintTable` | bỏ: bảng |
| `\ProbPrintTreeTable` | bỏ: bảng |
| `\ProbPrintTrueFalseItems` | bỏ: lời giải, đề thi: không còn trong thư viện |
| `\ProbRV` | Define `RV` |
| `\ProbRVTransform` | Solve `RV` (`linear`, `sum`, `markov-a`, `chebyshev-k`) |
| `\ProbRequireVersion` | bỏ: phiên bản do lõi quản lý |
| `\ProbScopeBegin` | lõi: `Scope` |
| `\ProbScopeEnd` | lõi: `Scope` |
| `\ProbSetup` | lõi: `Setup` |
| `\ProbSetupPop` | lõi: `Setup` |
| `\ProbSetupPush` | lõi: `Setup` |
| `\ProbTable` | Define `Table` |
| `\ProbTableToTree` | Solve `Table` (`first`) |
| `\ProbTheme` | lõi: `\TCTheme` |
| `\ProbThemeStyle` | lõi: `\TCTheme` |
| `\ProbTotalProb` | Solve `Tree` (`ask = total`) |
| `\ProbTree` | Define `Tree` |
| `\ProbUrn` | Define `Urn` |
| `\ProbVal` | lõi: `Val` |
| `\ProbValStrict` | lõi: `Val` |
| `\ProbVersion` | bỏ: phiên bản do lõi quản lý |
| `\ProbVersionDate` | bỏ: phiên bản do lõi quản lý |
