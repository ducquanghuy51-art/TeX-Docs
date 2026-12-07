# `fastprob` (`ProbCompute`) — Tài liệu API Người dùng (`User API`)

> **Gói:** `fastprob` (`ProbCompute`) · **Phiên bản:** `2.0.0` · **Cập nhật:** `2026-12-02`  
> **Phạm vi:** `52` lệnh công khai (`src/` + `drivers/`) · **Tài liệu phát triển:** [fastprob-developer-api.md](./fastprob-developer-api.md)

## Mục lục

1. [Tổng quan, Cài đặt & Cách nạp gói](#sec-1-overview)
2. [Bảng Tra cứu Nhanh (Master Quick-Reference Index)](#sec-2-index)
3. [Quy ước Cú pháp & Hệ thống Khóa `l3keys`](#sec-3-syntax-keys)
4. [Đặc tả Chi tiết Theo Nhóm Lệnh & Ví dụ (MWE)](#sec-4-commands)
5. [Hợp đồng Truy xuất Dữ liệu (`Val` · `Print` · `Get`)](#sec-5-access)
6. [Tầng Trình bày, Khảo thí & Đồ họa (`drivers/`)](#sec-6-drivers)
7. [Danh mục Mã Chẩn đoán (`l3msg`)](#sec-7-diagnostics)
8. [Bẫy Thường gặp, Giới hạn & Tương thích](#sec-8-pitfalls)

---

<a id="sec-1-overview"></a>
## 1. Tổng quan, Phiên bản & Kiến trúc Nạp gói

### 1.1 Cách nạp gói

```latex
\usepackage{fastprob}
```

Điểm vào `src/fastprob.sty` tự động nạp `xparse`, `tikz` (cùng thư viện `backgrounds`, `patterns`) và nạp phẳng toàn bộ **18 mô-đun `.code.tex` trong `src/`** cùng **8 mô-đun trình bày/đồ họa trong `drivers/`** (tương thích `pdflatex`, `xelatex`, `lualatex`; `fastprob-bigint.lua` dùng khi chạy LuaTeX hoặc làm lớp tham chiếu BigInt).

### 1.2 Phân tầng kiến trúc (`src/` ↔ `drivers/`)

| Tầng | Thư mục | Tệp thực tế | Vai trò |
|---|---|---|---|
| **Lõi & Hạ tầng** | `src/` | `fastprob.sty`, `fastprob-msg.code.tex`, `fastprob-kernel-bigint.code.tex`, `fastprob-kernel-rat.code.tex`, `fastprob-bigint.lua`, `fastprob-store.code.tex`, `fastprob-parser.code.tex`, `fastprob-solver.code.tex` | Thông báo `l3msg`, số học `BigInt`/`BigRat`, sổ đăng ký đối tượng, phân tích `l3keys` & bộ điều phối Fail-Before-Commit |
| **Chuyên đề Toán học** | `src/` | `fastprob-comb.code.tex`, `fastprob-newton.code.tex`, `fastprob-urn.code.tex`, `fastprob-incexc.code.tex`, `fastprob-events.code.tex`, `fastprob-tree.code.tex`, `fastprob-contingency.code.tex`, `fastprob-rv.code.tex`, `fastprob-distributions.code.tex`, `fastprob-rv-transform.code.tex` | Bộ giải tổ hợp, nhị thức Newton, hộp bi, bao hàm–loại trừ, biến cố, cây Bayes, bảng chéo, biến ngẫu nhiên & phân bố |
| **Truy xuất (L5)** | `src/` | `fastprob-access.code.tex` | Truy xuất dot-notation (`\ProbVal`, `\ProbGet`, `\ProbPrint`) |
| **Trình bày & Khảo thí** | `drivers/` | `fastprob-table-driver.code.tex`, `fastprob-exam.code.tex` | Lời giải sư phạm, bảng giá trị/phân bố và câu hỏi Đúng/Sai + trả lời ngắn THPT 2025 |
| **Đồ họa TikZ & Theme** | `drivers/` | `fastprob-tikz-driver.code.tex`, `fastprob-tikz-tree.code.tex`, `fastprob-tikz-chart.code.tex`, `fastprob-tikz-layouts.code.tex`, `fastprob-tikz-theme.code.tex`, `fastprob-tikz-cornell.code.tex` | Vẽ cây xác suất, Ven, PMF/CDF, không gian mẫu, tam giác Pascal, theme 3 tầng & adapter `cornellnote` |

---

> **Cơ chế nạp L1 (`design-015`):** Mặc định `\usepackage{fastprob}` chỉ nạp lõi tính toán (`nodraw`, không nạp TikZ). Bật driver vẽ nhanh qua `\usepackage[draw]{fastprob}` hoặc `\usepackage[all]{fastprob}` (hỗ trợ `[table]`, `[nodraw]`).

<a id="sec-2-index"></a>

### Quy chuẩn Cú pháp Lệnh (`design-016`)

- **Cú pháp đơn thức chuẩn (`{id}[keys]`):** `\Prob<Cmd>{<id>}[<key>=<val>, ...]` (chữ ký `{ m O{} }`; không lặp `id=` trong `[...]`).
- **Truy xuất giá trị & biến:** `\ProbVal{<id>.<prop>}` (expandable), `\ProbGet{<id>.<prop>}[into=\macro]`, `\ProbPrint{<id>.<prop>}[<opts>]`.
- **Quy ước khóa:** Toàn bộ khóa công khai dùng `kebab-case` (chữ thường, nối bằng dấu `-`).

## 2. Bảng Tra cứu Nhanh Toàn bộ API (52 Lệnh)

### 2.1 Tổ hợp, Xác suất Cổ điển, Nhị thức & Biến cố (`src/`)

| Lệnh | Chữ ký | Tệp nguồn | Chức năng |
|---|---|---|---|
| `\ProbCount` | `{id}[keys]` hoặc `[id=..., keys]` | `fastprob-comb.code.tex` | Giai thừa, chỉnh hợp, tổ hợp, lặp, hoán vị lặp, mất thứ tự, Stirling loại 2, Catalan |
| `\ProbClassical` | `{id}[keys]` | `fastprob-comb.code.tex` | Xác suất cổ điển $P(A) = n(A)/n(\Omega)$ và biến cố đối |
| `\ProbNewton` | `{id}[keys]` | `fastprob-newton.code.tex` | Khai triển nhị thức Newton $(a + b)^n$, số hạng tổng quát, hệ số theo lũy thừa, hệ số lớn nhất |
| `\ProbIncExc` | `{id}[keys]` | `fastprob-incexc.code.tex` | Nguyên lý bao hàm–loại trừ cho nhiều tập hợp |
| `\ProbUrn` | `{id}[keys]` | `fastprob-urn.code.tex` | Bài toán hộp bi (hoàn lại / không hoàn lại, có / không thứ tự) |
| `\ProbEvents` | `{id}[keys]` | `fastprob-events.code.tex` | Hệ 2–3 biến cố, xác suất hợp/giao/điều kiện, kiểm tra độc lập & xung khắc |
| `\ProbEventQuery` | `{id}[keys]` | `fastprob-events.code.tex` | Truy vấn biểu thức biến cố và xác suất có điều kiện từ đối tượng `\ProbEvents` |

### 2.2 Cây Xác suất, Bảng Chéo & Bayes (`src/`)

| Lệnh | Chữ ký | Tệp nguồn | Chức năng |
|---|---|---|---|
| `\ProbTree` | `{id}[keys]` | `fastprob-tree.code.tex` | Khai báo sơ đồ cây xác suất đa tầng (hỗ trợ `auto` tính phần bù) |
| `\ProbTotalProb` | `{id}[keys]` | `fastprob-tree.code.tex` | Tính xác suất toàn phần $P(B)$ từ cây `\ProbTree` |
| `\ProbTable` | `{id}[keys]` | `fastprob-contingency.code.tex` | Bảng thống kê chéo $r \times c$ từ số đếm (`counts`) hoặc xác suất (`probs`) |
| `\ProbTableToTree` | `{id}[keys]` | `fastprob-contingency.code.tex` | Chuyển đổi bảng chéo sang đối tượng cây xác suất theo thứ tự tầng |
| `\ProbBayes` | `{id}[keys]` | `fastprob-contingency.code.tex` | Tính xác suất hậu nghiệm Bayes & nghịch đảo bảng/cây |

### 2.3 Biến Ngẫu nhiên & Phân bố Xác suất (`src/`)

| Lệnh | Chữ ký | Tệp nguồn | Chức năng |
|---|---|---|---|
| `\ProbRV` | `{id}[keys]` | `fastprob-rv.code.tex` | Khai báo biến ngẫu nhiên rời rạc hữu hạn (tính $E(X), E(X^2), V(X), \sigma(X)$, mode, median) |
| `\ProbRVTransform` | `{id}[keys]` | `fastprob-rv-transform.code.tex` | Biến đổi tuyến tính $aX+b$, tổng 2 biến ngẫu nhiên độc lập, cận Markov & Chebyshev |
| `\ProbBinomial` | `{id}[keys]` | `fastprob-distributions.code.tex` | Phân bố nhị thức $B(n, p)$ |
| `\ProbHypergeom` | `{id}[keys]` | `fastprob-distributions.code.tex` | Phân bố siêu bội $H(N, K, n)$ |
| `\ProbGeometric` | `{id}[keys]` | `fastprob-distributions.code.tex` | Phân bố hình học $G(p)$ (cắt ngưỡng `max-k`) |
| `\ProbPoisson` | `{id}[keys]` | `fastprob-distributions.code.tex` | Phân bố Poisson $\text{Pois}(\lambda)$ (cắt ngưỡng `max-k`, độ chính xác `precision`) |

### 2.4 Truy xuất Dữ liệu L5 (`src/`)

| Lệnh | Chữ ký | Tệp nguồn | Chức năng |
|---|---|---|---|
| `\ProbVal` | `{id.prop}` | `fastprob-access.code.tex` | Expandable $O(1)$: trả về giá trị thô của thuộc tính `<id>.<prop>` |
| `\ProbGet` | `{id.prop}[keys]` | `fastprob-access.code.tex` | Gán giá trị `<id>.<prop>` (đã định dạng hoặc thô) vào macro đích `into=\macro` |
| `\ProbPrint` | `{id.prop}[keys]` | `fastprob-access.code.tex` | In trực tiếp `<id>.<prop>` theo `fmt`, `decimals`, `decimal-mark` |

### 2.5 Trình bày Sư phạm, Khảo thí & Đồ họa TikZ (`drivers/`)

| Lệnh | Chữ ký | Tệp nguồn | Chức năng |
|---|---|---|---|
| `\ProbBuildTrueFalse` | `{id}[keys]` | `drivers/fastprob-exam.code.tex` | Sinh bộ dữ liệu 4 mệnh đề Đúng/Sai từ kết quả bài toán đã giải |
| `\ProbFormatShortAnswer` | `{id}[keys]` | `drivers/fastprob-exam.code.tex` | Chuẩn hóa kết quả số cho ô trả lời ngắn (tối đa 4 ký tự, dấu `,`/`.`) |
| `\ProbPrintNewton` | `{id}[keys]` | `drivers/fastprob-table-driver.code.tex` | In khai triển Newton, số hạng tổng quát & lời giải tìm hệ số |
| `\ProbPrintTreeTable` | `{id}[keys]` | `drivers/fastprob-table-driver.code.tex` | In bảng liệt kê nhánh, xác suất lá & công thức từ `\ProbTree` |
| `\ProbExplainBayes` | `{id}[keys]` | `drivers/fastprob-table-driver.code.tex` | Trình bày lời giải chi tiết công thức xác suất toàn phần / Bayes |
| `\ProbPrintTable` | `{id}[keys]` | `drivers/fastprob-table-driver.code.tex` | In bảng thống kê chéo $r \times c$ kèm tổng hàng/cột |
| `\ProbPrintRVTable` | `{id}[keys]` | `drivers/fastprob-table-driver.code.tex` | In bảng phân bố xác suất, CDF & các đặc trưng $E(X), V(X), \sigma(X)$ |
| `\ProbPrintTrueFalseItems` | `{id}[keys]` | `drivers/fastprob-table-driver.code.tex` | Xuất danh sách 4 ý Đúng/Sai từ `\ProbBuildTrueFalse` |
| `\ProbDrawTree` | `{id}[keys]` | `drivers/fastprob-tikz-driver.code.tex` | Vẽ sơ đồ cây xác suất bằng TikZ |
| `\ProbDrawVenn` | `{id}[keys]` | `drivers/fastprob-tikz-driver.code.tex` | Vẽ biểu đồ Ven 2–3 tập hợp |
| `\ProbDrawDistribution` | `{id}[keys]` | `drivers/fastprob-tikz-driver.code.tex` | Vẽ biểu đồ cột hàm khối lượng xác suất (PMF) |
| `\ProbDrawCDF` | `{id}[keys]` | `drivers/fastprob-tikz-driver.code.tex` | Vẽ đồ thị hàm phân phối tích lũy (CDF) bậc thang |
| `\ProbDrawSampleSpace` | `[keys]` | `drivers/fastprob-tikz-driver.code.tex` | Vẽ lưới không gian mẫu $m \times n$ (ví dụ tung 2 xúc xắc) |
| `\ProbDrawPascal` | `[keys]` | `drivers/fastprob-tikz-driver.code.tex` | Vẽ tam giác Pascal (hỗ trợ tô sáng hàng / hockey-stick) |
| `\ProbExportCoords` | `{id}[keys]` | `drivers/fastprob-tikz-driver.code.tex` | Xuất tọa độ nút/đỉnh của sơ đồ ra macro PGF/TikZ |
| `\ProbDefineTheme` | `{name}[base]{keys}` | `drivers/fastprob-tikz-theme.code.tex` | Đăng ký theme màu sắc & bề mặt tùy chỉnh (`{ m O{sgk-vietnam} m }`) |
| `\ProbTheme` | `{name}` | `drivers/fastprob-tikz-theme.code.tex` | Kích hoạt theme đồ họa (`strict=true`) |
| `\ProbThemeStyle` | `{key}` | `drivers/fastprob-tikz-theme.code.tex` | Đọc thuần mở rộng style/giá trị đang hiệu lực của theme |
| `\ProbVersion` | `{}` | `src/fastprob-msg.code.tex` | Trả về chuỗi phiên bản gói hiện tại (`2.0.0`) |
| `\ProbVersionDate` | `{}` | `src/fastprob-msg.code.tex` | Trả về ngày phát hành phiên bản gói (`2026-11-20`) |
| `\ProbRequireVersion` | `{ver}` | `src/fastprob-msg.code.tex` | Kiểm tra phiên bản tối thiểu yêu cầu (`version-too-old`) |
| `\ProbSetup` | `{keys}` | `src/fastprob-msg.code.tex` | Cấu hình tập trung (`on-error`, `locale`, `strict`) |
| `\ProbSetupPush` | `{}` | `src/fastprob-msg.code.tex` | Lưu snapshot cấu hình `\ProbSetup` vào ngăn xếp |
| `\ProbSetupPop` | `{}` | `src/fastprob-msg.code.tex` | Khôi phục cấu hình `\ProbSetup` từ đỉnh ngăn xếp |
| `\ProbClearWorkspace` | `{}` | `src/fastprob-store.code.tex` | Xóa toàn bộ đối tượng đã đăng ký trong workspace hiện tại |
| `\ProbScopeBegin` | `{}` | `src/fastprob-store.code.tex` | Đánh dấu mốc bắt đầu phạm vi đối tượng cục bộ |
| `\ProbScopeEnd` | `{}` | `src/fastprob-store.code.tex` | Thu hồi các đối tượng tạo từ `\ProbScopeBegin` (và hỗ trợ môi trường `ProbScope`) |
| `\ProbValStrict` | `{id.prop}` | `src/fastprob-access.code.tex` | Đọc `<id>.<prop>` có kiểm tra tồn tại theo cấu hình `on-error` |

---

<a id="sec-3-syntax-keys"></a>
## 3. Quy ước Cú pháp & Hệ thống Khóa `l3keys`

### 3.1 Hai dạng cú pháp gọi lệnh

Mọi lệnh tính toán/khởi tạo (`g O{}`) chấp nhận cả hai dạng tương đương:
- **Targeted Key-Value (khuyên dùng):** `\ProbTree{XN}[ branches = {...}, labels = {...} ]`

*(Không truyền đồng thời `id` ở cả `{#1}` và `id=...` bên trong `[...]` để tránh lỗi `dual-target-conflict`.)*

### 3.2 Quy ước giá trị số học & Fail-Before-Commit

- **Số học chính xác (`BigInt` / `BigRat`):** Tính toán chính xác không tràn số nguyên lớn.
- **Biểu diễn xác suất đầu vào:** Chấp nhận phân số (`3/5`), số thập phân (`0.6`), phần trăm (`60%`) và từ khóa `auto` (tự suy ra phần bù $1 - \sum p_i$ khi chỉ thiếu 1 nhánh/giá trị).
- **Fail-Before-Commit:** Kiểm tra định danh (`[A-Za-z0-9_-]`), khóa bắt buộc, khóa lạ, miền giá trị và tổng xác suất $= 1$ trước khi ghi sổ đăng ký.

### 3.3 Bảng khóa cho các họ lệnh chính

| Module / Lệnh | Khóa được phép (`kebab-case`) |
|---|---|
| `\ProbCount` | `op` (`fact`, `perm`, `comb`, `comb-rep`, `multinomial`, `derangement`, `stirling2`, `catalan`), `n`, `k`, `parts`, `sep`, `print` |
| `\ProbClassical` | `favorable`, `omega`, `complement` |
| `\ProbNewton` | `expr`, `var`, `find-power`, `find-max-coeff`, `order` |
| `\ProbIncExc` | `sets`, `universe` |
| `\ProbUrn` | `items`, `draw`, `replace`, `ordered`, `event` |
| `\ProbEvents` | `count`, `p-a`, `p-b`, `p-c`, `p-ab`, `p-ac`, `p-bc`, `p-abc`, `p-union`, `p-a-union-b`, `p-a-given-b`, `p-b-given-a`, `independent`, `mutually-exclusive`, `labels` |
| `\ProbEventQuery` | `expr`, `given`, `into` |
| `\ProbTree` | `branches`, `labels`, `root-label` |
| `\ProbTotalProb` | `event`, `into` |
| `\ProbTable` | `counts`, `probs`, `rows`, `cols`, `row-labels`, `col-labels` |
| `\ProbTableToTree` | `order`, `into` |
| `\ProbBayes` | `hypothesis`, `evidence`, `invert-into`, `into` |
| `\ProbRV` | `var`, `dist` |
| `\ProbRVTransform` | `linear`, `sum`, `markov-a`, `chebyshev-k`, `var`, `into` |
| `\ProbBinomial` | `n`, `p`, `var` |
| `\ProbHypergeom` | `pop`, `success`, `draw`, `var` |
| `\ProbGeometric` | `p`, `max-k`, `var` |
| `\ProbPoisson` | `lambda`, `max-k`, `precision`, `var` |
| `\ProbBuildTrueFalse` | `result`, `seed`, `into` |
| `fastprob/access` (`\ProbGet`, `\ProbPrint`) | `id`, `into`, `fmt`, `decimals`, `decimal-mark` |
| `fastprob/short` (`\ProbFormatShortAnswer`) | `value`, `into`, `decimals`, `decimal-mark` |
| `fastprob/view` (`\ProbPrint*`, `\ProbExplainBayes`) | `mode`, `style`, `fmt`, `highlight`, `orientation`, `layout`, `show-general-term`, `show-formula`, `show-total-step`, `show-totals`, `show-cdf`, `show-moments`, `show-levels` |
| `drivers/fastprob-tikz-*` | `theme`, `preset`, `strict`, `print`, `surface`, `host-surface`, `background`, `context`, `width`, `height`, `max-width`, `prob-fmt`, `step`, `overlay-from`, `highlight`, `orientation`, `sibling-sep`, `level-sep`, `root`, `primary`, `show-joint`, `show-universe`, `show-probs`, `prefix`, `bar-width`, `export-coords`, `cell-content`, `x-label`, `y-label`, `show-count`, `rows`, `mode`, `highlight-row`, `highlight-hockey` |

---

<a id="sec-4-commands"></a>
## 4. Đặc tả Chi tiết Từng Nhóm Lệnh & Ví dụ Minh họa (MWE)

### 4.1 Tổ hợp, Nhị thức Newton & Biểu đồ Ven (MWE)

```latex
\documentclass{article}
\usepackage{fastprob}
\begin{document}
\ProbCount{c52}[op=comb, n=52, k=5, sep=thin]
\ProbNewton{nw6}[expr={(2*x - 3/x^2)^6}, find-power=0]
\ProbEvents{EV}[count=2, p-a=0.6, p-b=0.5, p-ab=0.3]
\ProbEventQuery{EV}[expr={A and not B}, into=qOnlyA]

$C_{52}^5 = \ProbPrint{c52.value}$, $P(A \setminus B) = \ProbPrint{qOnlyA.prob}$.
\ProbPrintNewton{nw6}[mode=both]
\ProbDrawVenn{EV}[theme=exam-bw, shade={A and not B}, show-probs=true]
\end{document}
```

### 4.2 Cây Xác suất, Bayes & Khảo thí THPT 2025+ (MWE)

```latex
\documentclass{article}
\usepackage{fastprob}
\begin{document}
\ProbTree{XN}[
  branches = { A/0.02 -> { B/0.98, nB/auto }, nA/auto -> { B/0.05, nB/auto } },
  labels   = { A={Mắc bệnh ($A$)}, nA={Không bệnh ($\overline{A}$)},
               B={Dương tính ($B$)}, nB={Âm tính ($\overline{B}$)} }
]
\ProbTotalProb{XN}[event=B, into=tpB]
\ProbBayes{XN}[hypothesis=A, evidence=B, into=bsA]

$P(B) = \ProbPrint{tpB.prob}$, $P(A\mid B) = \ProbPrint{bsA.posterior}$.
\ProbExplainBayes{bsA}[style=textbook]
\ProbBuildTrueFalse{XN}[result=bsA, seed=5, into=tfXN]
\ProbPrintTrueFalseItems{tfXN}[mode=solution, show-levels=true]
Đáp án ngắn: \fbox{\textbf{\ProbFormatShortAnswer{bsA.posterior}[decimals=2, decimal-mark=comma]}}.
\ProbDrawTree{XN}[theme=modern-color, highlight=bsA]
\end{document}
```

### 4.3 Hộp bi, Phân bố Siêu bội, Biến đổi Tuyến tính & Đồ thị PMF/CDF (MWE)

```latex
\documentclass{article}
\usepackage{fastprob}
\begin{document}
\ProbUrn{HopBi}[items={red:6, blue:4}, draw=3, replace=false, event={red >= 2}]
\ProbHypergeom{X}[pop=10, success=6, draw=3, var=X]
\ProbRVTransform{X}[linear={10,-5}, var=Y, into=Y]

$P(\text{đạt}) = \ProbPrint{HopBi.prob}$, $E(Y) = \ProbPrint{Y.mean}$, $V(Y) = \ProbPrint{Y.var}$.
\ProbPrintRVTable{X}[show-cdf=true, show-moments=true, fmt=frac]
\ProbDrawDistribution{X}[theme=sgk-vietnam, highlight={2..3}, show-mean=true]
\ProbDrawCDF{X}[theme=blueprint-dark, show-jumps=true]
\end{document}
```

### 4.4 Bảng chéo $r \times c$, Phân bố Nhị thức & Không gian mẫu (MWE)

```latex
\documentclass{article}
\usepackage{fastprob}
\begin{document}
\ProbBinomial{B5}[n=5, p=0.4]
\ProbTable{TB}[
  counts     = {{38, 2}, {12, 148}},
  row-labels = {Bệnh, Không bệnh},
  col-labels = {Dương tính, Âm tính}
]
\ProbPrintTable{TB}[show-totals=true]
$P(X=2) = \ProbPrint{B5.pmf.2}$, độ nhạy: $\ProbPrint[fmt=percent]{TB.sensitivity}$.
\ProbDrawSampleSpace[theme=exam-bw, x={1..6}, y={1..6}]
\end{document}
```

---

<a id="sec-5-access"></a>
## 5. Hợp đồng Truy xuất Dữ liệu (`L5 Access Contract` & Dot-Notation)

Mọi đối tượng sau khi giải được truy xuất qua `\ProbVal{id.prop}`, `\ProbGet{id.prop}[into=\var]` hoặc `\ProbPrint{id.prop}[fmt=...]`:

| Nhóm đối tượng | Các khóa `prop` chính |
|---|---|
| `count` / `classical` (`\ProbCount`, `\ProbClassical`) | `op`, `value`, `formula`, `formula_a`, `formula_omega`, `n_a`, `n_omega`, `prob`, `complement_count`, `complement_prob` |
| `newton` (`\ProbNewton`) | `expr`, `n`, `term_count`, `general_term`, `power_eq`, `term.<k>`, `coeff.<k>`, `found_k`, `found_term`, `found_coeff`, `found_ks`, `found`, `expansion`, `max_coeff_k`, `max_coeff` |
| `inc-exc` (`\ProbIncExc`) | `union`, `neither`, `universe`, `exactly.<k>`, `at_least.<k>`, `prob_neither`, `prob_union` |
| `events` (`\ProbEvents`, `\ProbEventQuery`) | `count`, `labels`, `p_a`, `p_b`, `p_c`, `p_neither`, `p_union`, `p_a_union_b`, `p_only_a`, `p_a_given_b`, `is_independent`, `is_exclusive`, `region.<r>`, `prob`, `formula` |
| `tree` / `total-prob` / `bayes` | `root_label`, `labels`, `depth`, `leaf_count`, `leaf_paths`, `first_nodes`, `p_node.<node>`, `p_leaf.<leaf>`, `p_edge.<u>.<v>`, `prob`, `complement`, `formula_sym`, `formula_num`, `denominator`, `numerator`, `numerator.<i>`, `hypothesis`, `hypotheses`, `status` |
| `table` (`\ProbTable`) | `total`, `rows`, `cols`, `is_independent`, `row_sum.<i>`, `col_sum.<j>`, `p_row.<i>`, `p_col.<j>`, `label_row.<i>`, `label_col.<j>`, `cell.<i>.<j>`, `p_joint.<i>.<j>` |
| `rv` / `distributions` / `rv-transform` | `variable`, `support`, `mode`, `median`, `mass`, `pmf.<k>`, `cdf.<k>`, `mean`, `ex2`, `var`, `sd`, `sd_surd`, `missing_prob`, `n`, `p`, `max_k`, `pop`, `success`, `draw`, `lambda`, `precision`, `approximate`, `source_id`, `method`, `bound`, `actual`, `prob`, `holds` |

---

<a id="sec-6-drivers"></a>
## 6. Giao diện Trình bày, Khảo thí & Đồ họa (`drivers/`)

- **Trình bày bảng & lời giải (`drivers/fastprob-table-driver.code.tex`):** `\ProbPrintNewton`, `\ProbPrintTreeTable`, `\ProbExplainBayes`, `\ProbPrintTable`, `\ProbPrintRVTable`, `\ProbPrintTrueFalseItems`.
- **Khảo thí THPT 2025+ (`drivers/fastprob-exam.code.tex`):**
  - `\ProbBuildTrueFalse{<tree_id>}[result=<res_id>, seed=<n>, into=<tf_id>]` tạo bộ 4 mệnh đề Đúng/Sai và in bằng `\ProbPrintTrueFalseItems{<tf_id>}`.
  - `\ProbFormatShortAnswer{<id.prop>}[decimals=..., decimal-mark=comma|dot]` *(hoặc `[value=..., into=\ans]`)* định dạng câu trả lời ngắn.
- **Đồ họa TikZ & Theme (`drivers/fastprob-tikz-*.code.tex`):**
  - Vẽ trực tiếp từ ID đối tượng đã đăng ký (`\ProbDrawTree`, `\ProbDrawVenn`, `\ProbDrawDistribution`, `\ProbDrawCDF`, `\ProbDrawSampleSpace`, `\ProbDrawPascal`, `\ProbExportCoords`).
  - Theme 3 tầng qua `\ProbTheme`, `\ProbDefineTheme`, `\ProbThemeStyle` (tự động thích ứng nền sáng/tối; hỗ trợ `cornell-pastel` và `class-sync` tự đồng bộ màu Cornell/L1).

---

### 6.4. Bảng Đồng bộ Lệnh Vẽ & Theme Chuẩn (`design-013` — Phương án A)
| Nhóm | Lệnh chuẩn mới (`\Prob*`) | Lệnh cũ tương thích |
|---|---|---|
| **Theme & Cấu hình** | `\ProbTheme`, `\ProbDefineTheme`, `\ProbThemeStyle` | — |
| **Vẽ & Xuất tọa độ** | `\ProbDrawTree`, `\ProbDrawVenn`, `\ProbDrawDistribution`, `\ProbDrawCDF`, `\ProbDrawSampleSpace`, `\ProbDrawPascal`, `\ProbExportCoords` | `\ProbDrawTree`, `\ProbDrawVenn`, `\ProbDrawDistribution`, `\ProbDrawCDF`, `\ProbDrawSampleSpace`, `\ProbDrawPascal`, `\ProbExportCoords` |

---

### Chuẩn Theme & Cầu nối `.cls` (`design-015`)
- **Bộ 4+1 Theme chuẩn (`kebab-case`, tự nhận `_` → `-`):** `sgk-vietnam` (mặc định), `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, và `class-sync`.
- **API thống nhất:** `\ProbTheme{<tên>}` (đổi cục bộ trong nhóm TeX), `\ProbTheme*{<tên>}` (đổi toàn cục), và `\ProbDefineTheme{<tên>}[<base>]{<keys>}` (kế thừa từ `<base>`, mặc định `sgk-vietnam`).
- **Cầu nối `.cls` (`class-sync`):** Khi bộ thiết kế sách `.cls` định nghĩa Layer 1 Semantic Tokens (`tcCanvas`, `tcInk`, `tcPrimary`, `tcSecondary`, `tcAccent`, `tcHighlight`, `tcMuted`, `tcAxis`, `tcGrid`, `\tcClassBWMode`, `\tcClassLineWidth`, `\tcClassLabelFont`) và đặt `\tcClassThemeActive`, gói tự động đồng bộ theo `.cls` tại `begindocument`.

<a id="sec-7-diagnostics"></a>
## 7. Danh mục Mã Chẩn đoán (`l3msg`)

### 7.1 Nhóm lỗi cốt lõi (`src/fastprob-msg.code.tex` — 22 mã)

| Nhóm | Mã thông báo (`module fastprob`) |
|---|---|
| **Định danh & Cú pháp** | `duplicate-id`, `invalid-id`, `missing-id`, `dual-target-conflict`, `unknown-id`, `unknown-key`, `missing-required-key` |
| **Miền giá trị & Số học** | `invalid-prob-range`, `prob-sum-not-one`, `multiple-auto-missing`, `inconsistent-venn-system`, `zero-evidence-prob`, `invalid-comb-domain`, `binomial-power-limit`, `invalid-number`, `division-by-zero`, `invalid-expression` |
| **Khảo thí & Đồ họa** | `short-answer-overflow`, `short-answer-nonterminating`, `insufficient-tf-candidates`, `tikz-invalid-context`, `theme-unknown` |

### 7.2 Nhóm thông báo tại `drivers/` (7 mã)

- `cornell-host`, `cornell-size` (`fastprob-tikz-cornell.code.tex`)
- `tikz-value`, `tikz-key`, `tikz-dark-host` (`fastprob-tikz-theme.code.tex`)
- `tree-size`, `tree-anchor` (`fastprob-tikz-tree.code.tex`)

---

<a id="sec-8-pitfalls"></a>
## 8. Bẫy Thường gặp, Giới hạn & Tương thích

1. **Giới hạn `Poisson` / `Geometric`:** Với phân bố có miền vô hạn đếm được, bắt buộc đặt hoặc kiểm soát `max-k` (mặc định tối đa `200` ở các phép đếm tự nhiên) để tránh cắt cụt ngoài ý muốn.
2. **Xung đột `dual-target-conflict`:** Không truyền ID đối tượng ở cả ngoặc nhọn `{id}` và khóa `id=...` trong cùng một lệnh.
3. **Cảnh báo `auto`:** Mỗi tập hợp nhánh/phân bố chỉ được chứa tối đa **1** giá trị `auto`; nếu có $\ge 2$ `auto` sẽ báo lỗi `multiple-auto-missing`.
4. **Dữ liệu `drivers/` vs `src/`:** Các lệnh vẽ và định dạng đề thi nằm ở `drivers/*.code.tex` (đã được `src/fastprob.sty` nạp tự động), không thuộc `src/`.
5. **Tương thích engine:** Đã kiểm thử cấu trúc trên `pdflatex`, `xelatex`, `lualatex`; khi dùng tiếng Việt với `pdflatex` cần nạp `\usepackage[T5]{fontenc}`.
