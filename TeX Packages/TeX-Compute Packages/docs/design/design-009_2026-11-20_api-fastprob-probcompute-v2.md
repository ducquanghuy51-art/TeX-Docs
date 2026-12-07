# `fastProb` (v2.0) — Đặc Tả API & Cẩm Nang Toàn Diện Tổ Hợp, Xác Suất & Biến Ngẫu Nhiên LaTeX

> **Thẻ Tóm Tắt Nhanh (Executive Card)** · Phiên bản đặc tả: `v2.0 (Master Specification)` · `schema_version = 2` · `20/11/2026`
>
> * **Định danh gói:** `fastprob` (Lõi số học `BigInt` / `BigRat` thuần `expl3` không tràn số) $\cdot$ tự động tích hợp `fastprob-table-driver` (bảng phân bố, bảng $2 \times 2$, lời giải tự luận, khảo thí 2025+) và `fastprob-tikz-driver` (Sơ đồ cây, Biểu đồ Ven, Biểu đồ cột PMF, Hàm bậc thang CDF, Lưới không gian mẫu & Theme Engine 3 tầng độc lập).
> * **Phạm vi bao phủ (38 lệnh chuẩn hóa):** Trọn vẹn **Đại số Tổ hợp & Nhị thức Newton** (Lớp 10, Chuyên đề 10.1 & Olympic), **Đại số Biến cố & Biểu đồ Ven** (Lớp 11), **Xác suất có điều kiện, Sơ đồ cây đa tầng, Toàn phần, Bayes & Bảng chéo $r \times c$** (Lớp 12), **Biến ngẫu nhiên rời rạc & 5 Phân bố kinh điển** (Chuyên đề 12.1), và **Khảo thí Quốc gia THPT 2025+** (Phần II Đúng/Sai & Phần III Trả lời ngắn $\le 4$ ô).
> * **Triết lý thiết kế:** **100% Targeted/Pure Key-Value (`kebab-case`)** $\cdot$ **Một ID đối tượng bất biến (Lazy Auto-Analyze)** $\cdot$ **Truy xuất Dot-Notation** $\cdot$ **Độc lập hoàn toàn (Zero External Package Dependency)**.

**Ví dụ 6 dòng chạy trọn vẹn từ khai báo cây xác suất đến lời giải Bayes & sơ đồ cây TikZ:**

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastprob}
\begin{document}
\ProbTree{XN}[
  branches = { A/0.02 -> { B/0.98, nB/auto }, nA/auto -> { B/0.05, nB/auto } },
  labels   = { A={Bệnh ($A$)}, nA={Khỏe ($\overline{A}$)}, B={Dương tính ($B$)}, nB={Âm tính ($\overline{B}$)} }
]
\ProbBayes{XN}[ hypothesis=A, evidence=B, into=bs1 ]
\ProbTikzDrawTree{XN}[ highlight=bs1, show-joint=true ]
\ProbExplainBayes{bs1}
\end{document}
```

---

## MỤC LỤC ĐIỀU HƯỚNG 2 CẤP

* [Phần 1. Khởi động trong 60 giây & Bản đồ Toàn cảnh](#phan-1)
  * [1.1. Quy tắc cú pháp, Định danh & Hợp đồng lỗi](#muc-1-1)
  * [1.2. Sơ đồ luồng làm việc thống nhất](#muc-1-2)
  * [1.3. Chọn nhanh lệnh theo 14 tình huống sư phạm & đề thi](#muc-1-3)
  * [1.4. Master Cheat Sheet — Bảng tra cứu toàn bộ 38 lệnh](#muc-1-4)
* [Phần 2. Từ điển API Người dùng Toàn diện (8 Nhóm chức năng)](#phan-2)
  * [2.1. Nhóm 1 — Đại số Tổ hợp, Nhị thức Newton, Bao hàm–Loại trừ & Mô hình Hộp bi (5 lệnh)](#nhom-1)
  * [2.2. Nhóm 2 — Đại số Biến cố & Biểu đồ Ven 2–3 Tập (2 lệnh)](#nhom-2)
  * [2.3. Nhóm 3 — Sơ đồ Cây Đa tầng, Xác suất Toàn phần & Công thức Bayes (3 lệnh)](#nhom-3)
  * [2.4. Nhóm 4 — Bảng Thống kê Chéo $r \times c$ & Cầu nối Bảng–Cây (2 lệnh)](#nhom-4)
  * [2.5. Nhóm 5 — Biến Ngẫu nhiên Rời rạc & Các Phân bố Kinh điển (6 lệnh)](#nhom-5)
  * [2.6. Nhóm 6 — Truy xuất Thuộc tính Dot-Notation & Lược đồ Dữ liệu (3 lệnh)](#nhom-6)
  * [2.7. Nhóm 7 — Trình bày Sư phạm SGK, Lời giải Tự luận & Khảo thí THPT 2025+ (8 lệnh)](#nhom-7)
  * [2.8. Nhóm 8 — Động cơ Đồ họa TikZ Độc lập & Theme Engine 3 Tầng (9 lệnh)](#nhom-8)
* [Phần 3. Bộ 4 Kịch bản Thực chiến Hoàn chỉnh (Có Bảng Đối chiếu Kết quả)](#phan-3)
  * [3.1. Kịch bản 1 — Xét nghiệm Y khoa: Cây Bayes, Lời giải SGK & Khảo thí THPT 2025+](#mwe-1)
  * [3.2. Kịch bản 2 — Mô hình Hộp bi (Siêu bội $H(10,6,3)$), Biến Ngẫu nhiên & Đồ thị PMF/CDF](#mwe-2)
  * [3.3. Kịch bản 3 — Đại số Tổ hợp BigInt, Nhị thức Newton & Biểu đồ Ven 2 Biến cố](#mwe-3)
  * [3.4. Kịch bản 4 — Phân bố Nhị thức $B(5; 0{,}4)$, Bảng $2 \times 2$ & Lưới Không gian mẫu Xúc xắc](#mwe-4)
* [Phần 4. Đặc tả Kiến trúc & Triển khai Lõi (Dành cho Maintainer)](#phan-4)
  * [4.1. Kiến trúc 7 lớp (7-Layer DAG) & Động cơ Số học `BigInt`/`BigRat`](#muc-4-1)
  * [4.2. Cấu trúc Dữ liệu Nội bộ, Thuật toán Cốt lõi & Schema Lời giải](#muc-4-2)
  * [4.3. Bảng Ánh xạ Đầy đủ 38 Lệnh Người dùng $\leftrightarrow$ Hàm Lõi `expl3`](#muc-4-3)
  * [4.4. Lộ trình Triển khai 5 Pha, Tiêu chí Nghiệm thu & Chuyển đổi từ v1.0](#muc-4-4)

---

<a id="phan-1"></a>
## Phần 1. Khởi động trong 60 giây & Bản đồ Toàn cảnh

<a id="muc-1-1"></a>
### 1.1. Quy tắc cú pháp, Định danh & Hợp đồng lỗi

1. **Một chuẩn cú pháp duy nhất (Dual-Entry Key-Value, 100% `kebab-case`):**
   * Mọi lệnh thao tác trên đối tượng đều hỗ trợ song song hai dạng tương đương 100%:
     * *Targeted Key-Value (khuyên dùng):* `\ProbCmd{<id>}[ key-1 = val-1, key-2 = val-2 ]`
     * *Pure Key-Value:* `\ProbCmd[ id = <id>, key-1 = val-1, key-2 = val-2 ]`
   * Với lệnh truy xuất (`\ProbVal`, `\ProbPrint`, `\ProbGet`), đối tượng đích là đường dẫn `{id.prop}` hoặc `[id=id.prop]`. Các lệnh cấu hình toàn cục (`\ProbTikzSet[...]`) chỉ nhận `[...]`.
   * Có thể bỏ hoàn toàn ngoặc vuông `[...]` khi dùng toàn bộ giá trị mặc định. Danh sách chứa dấu phẩy phải bọc trong ngoặc nhọn `{...}`. Không dùng các đối số vị trí chồng chéo `{...}{...}{...}` hay ngoặc vuông treo cuối `[\macro]`.

2. **Một ID đối tượng bất biến & Phân tích lười (Single Object ID & Lazy Auto-Analyze):**
   * Khai báo mô hình một lần duy nhất (`\ProbTree{XN}`, `\ProbTable{T}`, `\ProbEvents{EV}`, `\ProbRV{X}`, `\ProbUrn{U}`). Không còn bước trung gian bắt buộc phải sinh "ID payload phụ" mới được in bảng hay vẽ hình.
   * Mọi đại lượng nền (xác suất lá, tổng hàng/cột, kỳ vọng $E(X)$, phương sai $V(X)$, độ lệch chuẩn $\sigma(X)$, kiểm tra độc lập) tự động tính theo nhu cầu và lưu đệm ngay bên trong đối tượng.
   * Các phép suy luận phái sinh (tính Bayes cho giả thuyết cụ thể, biến đổi $Y = aX + b$, sinh đề Đúng/Sai) nhận trực tiếp ID gốc và ghi kết quả mới qua khóa bắt buộc `into = <res-id>`.

3. **Số học Chính xác Tuyệt đối, Định danh & Hợp đồng Lỗi:**
   * **Zero Overflow (`BigInt` / `BigRat`):** Mọi giai thừa $n!$ ($n \le 200$), tổ hợp $C_n^k$, xác suất nhánh, xác suất toàn phần, Bayes, $E(X)$ và $V(X)$ đều tính trên phân số tối giản `p/q` độ dài tùy ý ($q > 0, \gcd(|p|, q) = 1$). Đầu vào xác suất chấp nhận cả phân số (`3/5`), thập phân hữu hạn (`0.6`), phần trăm (`60%`) và từ khóa bù tự động `auto` ($1 - \sum p_i$).
   * **Quy ước Định danh:** ID đối tượng, biến cố, nhãn nhánh tuân theo `[A-Za-z][A-Za-z0-9_-]*` (phân biệt hoa–thường), dùng chung sổ đăng ký toàn phiên. Nhãn hiển thị có dấu tiếng Việt hoặc ký hiệu toán (như `$\overline{A}$`) khai báo qua khóa `labels = {...}`.
   * **Fail-Before-Commit:** Trùng ID, truyền đồng thời ID vị trí và `id=`, tổng xác suất khác $1$ (khi không có `auto`), xác suất âm hoặc $> 1$, khóa lạ đều báo lỗi và **dừng trước khi ghi sổ đăng ký**. Kết luận toán học hợp lệ (ví dụ không tồn tại số hạng chứa $x^m$, biến cố điều kiện có $P(B) = 0$) được lưu kèm mã `status` tường minh.

---

<a id="muc-1-2"></a>
### 1.2. Sơ đồ luồng làm việc thống nhất

```mermaid
flowchart LR
    Init["1. KHỞI TẠO MÔ HÌNH<br/>Tổ hợp: \ProbCount, \ProbNewton, \ProbUrn<br/>Biến cố: \ProbEvents<br/>Xác suất 12: \ProbTree, \ProbTable<br/>BNN: \ProbRV, \ProbBinomial, \ProbHypergeom"] --> Cache["2. LƯU ĐỆM LƯỜI (BigRat)<br/>Tự tính xác suất lá, tổng biên,<br/>E(X), V(X), độ lệch chuẩn, CDF"]
    Cache --> Derive["3. SUY LUẬN & BIẾN ĐỔI<br/>\ProbTotalProb, \ProbBayes<br/>\ProbEventQuery, \ProbTableToTree<br/>\ProbRVTransform"]
    Cache --> Out1["4. TRUY XUẤT, SƯ PHẠM & ĐỀ THI<br/>\ProbVal, \ProbPrint, \ProbGet<br/>Bảng phân bố, Bảng 2x2, Lời giải Bayes<br/>Đúng/Sai & Trả lời ngắn 2025+"]
    Derive --> Out1
    Init --> Out2["5. ĐỒ HỌA TIKZ & THEME 3 TẦNG<br/>Sơ đồ cây, Biểu đồ Ven 2-3 tập,<br/>Cột PMF, Bậc thang CDF,<br/>Lưới không gian mẫu, Tam giác Pascal"]
    Derive --> Out2
```

---

<a id="muc-1-3"></a>
### 1.3. Chọn nhanh lệnh theo 14 tình huống sư phạm & đề thi

| # | Nhu cầu thực tế của Giáo viên khi soạn giáo án / đề thi | Tổ hợp Lệnh Khuyên Dùng | Nhóm |
|---:|---|---|---|
| 1 | Tính số tổ hợp lớn ($C_{52}^5$, $20!$, hoán vị không điểm cố định $D_n$, chia kẹo Euler) | `\ProbCount{c1}[op=comb, n=52, k=5]` $\to$ `\ProbPrint{c1.value}` | 1 & 6 |
| 2 | Khai triển Nhị thức Newton & tìm số hạng chứa $x^m$ / không chứa $x$ | `\ProbNewton{nw}[expr={(2x - 3/x^2)^6}, find-power=0]` $\to$ `\ProbPrintNewton{nw}` | 1 & 7 |
| 3 | Giải bài toán Đếm theo Nguyên lý Bao hàm – Loại trừ (2, 3 hoặc $k$ tập) | `\ProbIncExc{ie}[sets={A:40, B:35, C:30, A&B:12, ...}]` | 1 |
| 4 | Giải bài toán Hộp bi (rút có hoàn lại / không hoàn lại) & tính xác suất cổ điển | `\ProbUrn{u1}[items={red:6, blue:4}, draw=3, event={red>=2}]` | 1 |
| 5 | Giải bài toán Biến cố (hợp, giao, hiệu, độc lập) & vẽ Biểu đồ Ven 2–3 tập | `\ProbEvents{ev}[p-a=0.6, p-b=0.5, p-ab=0.3]` $\to$ `\ProbTikzDrawVenn{ev}` | 2 & 8 |
| 6 | Dựng Sơ đồ cây xác suất 2–3 tầng, tính Xác suất toàn phần & Công thức Bayes | `\ProbTree{T}[...]` $\to$ `\ProbBayes{T}[...]` $\to$ `\ProbExplainBayes{bs}` | 3 & 7 |
| 7 | Phân tích Bảng thống kê $2 \times 2$ (y khoa, kiểm định) & chuyển đổi sang sơ đồ cây | `\ProbTable{tb}[counts={{38,2},{12,148}}]` $\to$ `\ProbTableToTree{tb}[into=T]` | 4 |
| 8 | Lập bảng Biến ngẫu nhiên rời rạc có 1 ô khuyết `auto`, tính $E(X), V(X), \sigma(X)$ | `\ProbRV{X}[dist={0/0.1, 1/0.3, 2/auto, 3/0.2}]` $\to$ `\ProbPrintRVTable{X}` | 5 & 7 |
| 9 | Khảo sát Phân bố Nhị thức $B(n,p)$ hoặc Siêu bội $H(N,K,n)$ & vẽ biểu đồ cột + CDF | `\ProbBinomial{X}[n=5, p=0.4]` $\to$ `\ProbTikzDrawDistribution{X}` | 5 & 8 |
| 10 | Tính kỳ vọng, phương sai của biến đổi tuyến tính $Y = aX + b$ hoặc tổng $X + Y$ | `\ProbRVTransform{X}[linear={2,-3}, into=Y]` | 5 |
| 11 | Vẽ lưới không gian mẫu $6 \times 6$ (tung 2 xúc xắc) tô sáng các kết quả thuận lợi | `\ProbTikzDrawSampleSpace[x={1..6}, y={1..6}, event={x+y>=9}]` | 8 |
| 12 | Vẽ Tam giác Pascal minh họa công thức $C_n^k$ & đẳng thức gậy khúc côn cầu | `\ProbTikzDrawPascal[rows=6, highlight-hockey={2,5}]` | 8 |
| 13 | Trình chiếu lũy tiến từng tầng Sơ đồ cây hoặc từng bước bảng phân bố trên Beamer | `\ProbTikzDrawTree{T}[theme=beamer-slide, step=beamer]` | 8 |
| 14 | Tự động sinh Câu Đúng/Sai 4 mức (Phần II) & Đáp án Trả lời ngắn $\le 4$ ô (Phần III) | `\ProbBuildTrueFalse{T}[result=bs, into=tf]` $\to$ `\ProbFormatShortAnswer{bs.posterior}` | 7 |

---

<a id="muc-1-4"></a>
### 1.4. Master Cheat Sheet — Bảng tra cứu toàn bộ 38 lệnh

| Nhóm | Lệnh API | Cú pháp chuẩn hóa (Targeted Key-Value) | Công dụng tóm tắt |
| :--- | :--- | :--- | :--- |
| **1. Tổ hợp** | [`\ProbCount`](#cmd-probcount) | `\ProbCount{c}[op=comb \| perm \| fact \| ..., n=52, k=5]` | Tính chính xác `BigInt`: $n!, A_n^k, C_n^k, \overline{C}_n^k$, đa thức, $D_n$, Stirling, Catalan. |
| *(5 lệnh)* | [`\ProbNewton`](#cmd-probnewton) | `\ProbNewton{nw}[expr={(2x-3/x^2)^6}, find-power=0]` | Khai triển Nhị thức Newton, tìm số hạng chứa $x^m$ & hệ số lớn nhất. |
| | [`\ProbIncExc`](#cmd-probincexc) | `\ProbIncExc{ie}[sets={A:40, B:35, A&B:12}]` | Đếm lực lượng hợp/bù theo Nguyên lý Bao hàm – Loại trừ (2–4 tập). |
| | [`\ProbClassical`](#cmd-probclassical) | `\ProbClassical{cl}[favorable={...}, omega={...}]` | Tính xác suất cổ điển $P(A) = n(A)/n(\Omega)$ rút gọn chính xác `BigRat`. |
| | [`\ProbUrn`](#cmd-proburn) | `\ProbUrn{u}[items={red:6, blue:4}, draw=3, event={red>=2}]` | Mô hình Hộp bi kinh điển (có/không hoàn lại, tự tính $n(\Omega), n(A), P(A)$). |
| **2. Biến cố** | [`\ProbEvents`](#cmd-probevents) | `\ProbEvents{ev}[count=2 \| 3, p-a=0.6, p-b=0.5, p-ab=0.3]` | Giải hệ 4 hoặc 8 miền nguyên tử Ven cho 2–3 biến cố trên `BigRat`. |
| *(2 lệnh)* | [`\ProbEventQuery`](#cmd-probeventquery) | `\ProbEventQuery{ev}[expr={A or B}, given={...}, into=q]` | Tính xác suất biểu thức logic biến cố bất kỳ & kiểm tra độc lập/xung khắc. |
| **3. Cây &** | [`\ProbTree`](#cmd-probtree) | `\ProbTree{T}[branches={A/0.6->{B/0.95, nB/auto}, ...}]` | Khai báo sơ đồ cây đa tầng ($k \ge 2$), tự tính phần bù `auto` & lá đồng thời. |
| **Bayes** | [`\ProbTotalProb`](#cmd-probtotalprob) | `\ProbTotalProb{T}[event=B, into=tp]` | Tính xác suất toàn phần $P(B)$ từ mọi nhánh thuận lợi của cây `T`. |
| *(3 lệnh)* | [`\ProbBayes`](#cmd-probbayes) | `\ProbBayes{T}[hypothesis=A, evidence=B, into=bs]` | Tính xác suất hậu nghiệm $P(A \mid B)$ & tùy chọn dựng cây Bayes đảo ngược. |
| **4. Bảng chéo** | [`\ProbTable`](#cmd-probtable) | `\ProbTable{tb}[counts={{38,2},{12,148}}, row-labels={...}]` | Phân tích bảng tần số/xác suất $r \times c$ (biên, có điều kiện, độc lập, y khoa). |
| *(2 lệnh)* | [`\ProbTableToTree`](#cmd-probtabletotree) | `\ProbTableToTree{tb}[order=row-first \| col-first, into=T]` | Chuyển đổi trực tiếp bảng $2 \times 2$ thành đối tượng `\ProbTree`. |
| **5. BNN &** | [`\ProbRV`](#cmd-probrv) | `\ProbRV{X}[var=X, dist={0/0.1, 1/0.3, 2/auto, 3/0.2}]` | Biến ngẫu nhiên rời rạc tổng quát (tự giải `auto`, tính $E, V, \sigma$, CDF, mode). |
| **Phân bố** | [`\ProbBinomial`](#cmd-probbinomial) | `\ProbBinomial{X}[n=10, p=0.25]` | Phân bố Nhị thức $X \sim B(n, p)$ (và Bernoulli khi $n=1$). |
| *(6 lệnh)* | [`\ProbHypergeom`](#cmd-probhypergeom) | `\ProbHypergeom{X}[pop=10, success=6, draw=3]` | Phân bố Siêu bội $X \sim H(N, K, n)$ (rút mẫu không hoàn lại). |
| | [`\ProbGeometric`](#cmd-probgeometric) | `\ProbGeometric{X}[p=0.2, max-k=10]` | Phân bố Hình học $X \sim G(p)$ (số phép thử đến lần thành công đầu tiên). |
| | [`\ProbPoisson`](#cmd-probpoisson) | `\ProbPoisson{X}[lambda=3, max-k=12]` | Phân bố Poisson $X \sim P(\lambda)$ (đếm biến cố hiếm). |
| | [`\ProbRVTransform`](#cmd-probrvtransform) | `\ProbRVTransform{X}[linear={2,-3}, into=Y]` | Biến đổi $Y = aX + b$, tổng 2 BNN độc lập $X + Y$ & chặn Markov/Chebyshev. |
| **6. Truy xuất** | [`\ProbVal`](#cmd-probval) | `\ProbVal{id.prop}` | Đọc giá trị thô (Fully Expandable trong `\edef`, `\fpeval`, TikZ). |
| *(3 lệnh)* | [`\ProbPrint`](#cmd-probprint) | `\ProbPrint{id.prop}[fmt=auto \| frac \| dec \| percent \| surd]` | In giá trị theo định dạng toán học chuẩn SGK. |
| | [`\ProbGet`](#cmd-probget) | `\ProbGet{id.prop}[into=\macro]` | Gán bản sao giá trị thô vào macro cục bộ để tái sử dụng. |
| **7. Sư phạm** | [`\ProbPrintNewton`](#cmd-probprintnewton) | `\ProbPrintNewton{nw}[mode=expansion \| find-term \| both]` | In khai triển Nhị thức Newton & lời giải bước tìm hệ số chứa $x^m$. |
| **& Khảo thí** | [`\ProbPrintTreeTable`](#cmd-probprinttreetable) | `\ProbPrintTreeTable{T}[show-formula=true]` | In bảng tổng hợp các nhánh, xác suất có điều kiện & xác suất tích tại lá. |
| *(8 lệnh)* | [`\ProbExplainBayes`](#cmd-probexplainbayes) | `\ProbExplainBayes{bs}[style=textbook \| compact]` | Sinh lời giải tiếng Việt chi tiết chuẩn SGK 12 cho Toàn phần & Bayes. |
| | [`\ProbPrintTable`](#cmd-probprinttable) | `\ProbPrintTable{tb}[show-totals=true, mode=count \| prob]` | In bảng thống kê $2 \times 2$ / $r \times c$ kèm cột Tổng, hàng Tổng & tỉ lệ. |
| | [`\ProbPrintRVTable`](#cmd-probprintrvtable) | `\ProbPrintRVTable{X}[show-cdf=false, show-moments=true]` | In bảng phân bố xác suất 2–3 hàng & bước tính $E(X), V(X), \sigma(X)$. |
| | [`\ProbBuildTrueFalse`](#cmd-probbuildtruefalse) | `\ProbBuildTrueFalse{id}[result=bs, seed=0, into=tf]` | Sinh 4 mệnh đề Đúng/Sai THPT 2025+ (`NB`, `TH`, `VD`, `VDC`) có kiểm chứng. |
| | [`\ProbPrintTrueFalseItems`](#cmd-probprinttruefalseitems) | `\ProbPrintTrueFalseItems{tf}[mode=student \| key \| solution]` | In 4 ý a)–d) cho bản đề học sinh, bảng đáp án hoặc bản lời giải giáo viên. |
| | [`\ProbFormatShortAnswer`](#cmd-probformatshortanswer) | `\ProbFormatShortAnswer{id.prop}[decimals=2, decimal-mark=comma]` | Chuẩn hóa đáp án số vào tối đa 4 ô ký tự (kiểm tra chặt tràn ô). |
| **8. Đồ họa** | [`\ProbTikzSet`](#cmd-probtikzset) | `\ProbTikzSet[theme=sgk-vietnam, ...]` | Đặt chủ đề và các ghi đè style TikZ cho phạm vi nhóm TeX hiện hành. |
| **TikZ** | [`\ProbTikzDefineStyle`](#cmd-probtikzdefinestyle) | `\ProbTikzDefineStyle{Name}[preset=exam-bw, ...]` | Đăng ký kiểu vẽ cá nhân có tên dựa trên Theme Engine 3 tầng. |
| *(9 lệnh)* | [`\ProbTikzDrawTree`](#cmd-probtikzdrawtree) | `\ProbTikzDrawTree{T}[highlight=bs, show-joint=true, step=all]` | Vẽ sơ đồ cây đa tầng ngang/dọc tự động tránh chồng chữ & Beamer overlay. |
| | [`\ProbTikzDrawVenn`](#cmd-probtikzdrawvenn) | `\ProbTikzDrawVenn{ev}[shade={A and not B}, show-probs=true]` | Vẽ biểu đồ Ven 2–3 tập tự tô miền biểu thức biến cố & điền số liệu. |
| | [`\ProbTikzDrawDistribution`](#cmd-probtikzdrawdistribution) | `\ProbTikzDrawDistribution{X}[show-mean=true, highlight={2..3}]` | Vẽ biểu đồ cột PMF, đường đứng kỳ vọng $\mu$, dải $\pm \sigma$ & vùng tô xác suất. |
| | [`\ProbTikzDrawCDF`](#cmd-probtikzdrawcdf) | `\ProbTikzDrawCDF{X}[width=7cm, show-jumps=true]` | Vẽ đồ thị hàm phân bố tích lũy bậc thang $F(x)$ (chấm đặc/rỗng chuẩn giải tích). |
| | [`\ProbTikzDrawSampleSpace`](#cmd-probtikzdrawsamplespace) | `\ProbTikzDrawSampleSpace[x={1..6}, y={1..6}, event={x+y>=9}]` | Vẽ lưới không gian mẫu 2 chiều (xúc xắc, cặp số) tô nổi các ô thuận lợi. |
| | [`\ProbTikzDrawPascal`](#cmd-probtikzdrawpascal) | `\ProbTikzDrawPascal[rows=6, highlight-hockey={2,5}]` | Vẽ Tam giác Pascal $C_n^k$ kèm tô sáng đường đi & đẳng thức tổ hợp. |
| | [`\ProbTikzExportCoords`](#cmd-probtikzexportcoords) | `\ProbTikzExportCoords{id}[prefix=p]` | Xuất tọa độ nút cây / tâm Ven / đỉnh cột sang `\coordinate` TikZ thuần. |

---

<a id="phan-2"></a>
## Phần 2. Từ điển API Người dùng Toàn diện (8 Nhóm chức năng)

---

<a id="nhom-1"></a>
### 2.1. Nhóm 1 — Đại số Tổ hợp, Nhị thức Newton, Bao hàm–Loại trừ & Mô hình Hộp bi (5 lệnh)

<a id="cmd-probcount"></a>
#### 1. `\ProbCount` — Tính toán Đại số Tổ hợp Chính xác `BigInt`
* **Mục đích:** Tính chính xác các đại lượng đếm tổ hợp cỡ lớn ($n \le 200$) không bao giờ gặp lỗi tràn 32-bit của TeX.
* **Cú pháp chuẩn:**
  ```latex
  \ProbCount{<id>}[ op = <operation>, n = <int>, k = <int>, <keys> ]
  \ProbCount[ op = <operation>, n = <int>, k = <int>, print = true ] % Chế độ in nhanh tại chỗ
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID | — | Tên lưu kết quả (nếu bỏ qua và bật `print=true`, in thẳng số ra văn bản). |
| `op` | `fact`, `perm`, `comb`, `comb-rep`, `multinomial`, `derangement`, `stirling2`, `catalan` | Bắt buộc | Phép đếm: giai thừa $n!$, chỉnh hợp $A_n^k$, tổ hợp $C_n^k$, tổ hợp lặp $\overline{C}_n^k = C_{n+k-1}^k$ (chia kẹo Euler), hệ số đa thức $\frac{n!}{k_1!\cdots k_m!}$, hoán vị không điểm cố định $D_n$, số Stirling loại 2 $S(n,k)$, số Catalan $C_n$. |
| `n`, `k` | Số nguyên $\ge 0$ | — | Các tham số kích thước ($0 \le k \le n$ cho `perm`, `comb`, `stirling2`). |
| `parts` | Danh sách nguyên `{k1,...,km}` | — | Bộ chỉ số cho `op = multinomial` (yêu cầu $\sum k_i = n$). |
| `sep` | `none`, `thin`, `dot` | `none` | Dấu phân tách hàng nghìn khi in (`thin`: `2\,598\,960`, `dot`: `2.598.960`). |
| `print` | Boolean | `false` (`true` nếu không có `id`) | In trực tiếp kết quả ngay tại vị trí gọi. |

* **Ví dụ ngắn:**
  ```latex
  \ProbCount{poker}[op=comb, n=52, k=5]
  Số cách chọn 5 lá bài: $\ProbPrint{poker.value}$ (công thức: $\ProbPrint{poker.formula}$).
  \ProbCount[op=derangement, n=6, print=true] % In ngay 265
  ```

---

<a id="cmd-probnewton"></a>
#### 2. `\ProbNewton` — Khai triển Nhị thức Newton & Tìm số hạng chứa $x^m$
* **Mục đích:** Khai triển đầy đủ $(ax^p + bx^q)^n$ (hỗ trợ số mũ âm/phân số của $x$ và hai biến $x, y$), tự động giải tìm số hạng chứa $x^m$, số hạng không chứa $x$ và hệ số lớn nhất.
* **Cú pháp chuẩn:**
  ```latex
  \ProbNewton{<id>}[ expr = { (2*x - 3/x^2)^6 }, find-power = 0, <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID | Bắt buộc | Tên lưu kết quả khai triển. |
| `expr` | Biểu thức `(u + v)^n` | Bắt buộc | Biểu thức nhị thức với hệ số hữu tỉ và $n \in \mathbb{N}$ ($n \le 40$). |
| `var` | Tên biến | `x` | Biến mục tiêu khi tìm bậc $x^m$. |
| `find-power` | Số hữu tỉ | — | Số mũ mục tiêu $m$ cần tìm (đặt `0` để tìm số hạng không chứa $x$). |
| `find-max-coeff` | Boolean | `false` | Tìm chỉ số $k^*$ và giá trị hệ số (hoặc trị tuyệt đối hệ số) lớn nhất. |
| `order` | `desc`, `asc` | `desc` | Sắp xếp khai triển theo số mũ giảm dần hay tăng dần của $k$. |

* **Ví dụ ngắn:**
  ```latex
  \ProbNewton{nw1}[expr={(2*x - 3/x^2)^6}, find-power=0]
  Số hạng không chứa $x$ ứng với $k = \ProbVal{nw1.found_k}$ là $\ProbPrint{nw1.found_term}$.
  ```

---

<a id="cmd-probincexc"></a>
#### 3. `\ProbIncExc` — Nguyên lý Bao hàm – Loại trừ (Inclusion–Exclusion)
* **Mục đích:** Tính chính xác lực lượng của hợp $|A_1 \cup \dots \cup A_m|$, phần bù (không thuộc tập nào trong không gian $U$) và phần chỉ thuộc đúng $r$ tập cho $m \in \{2, 3, 4\}$.
* **Cú pháp chuẩn:**
  ```latex
  \ProbIncExc{<id>}[ universe = <N>, sets = { A:40, B:35, C:30, A&B:12, B&C:10, A&C:8, A&B&C:4 } ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID | Bắt buộc | Tên lưu kết quả bao hàm–loại trừ. |
| `universe` | Số nguyên dương | — | Lực lượng tập vũ trụ $|U|$ (cần nếu tính phần bù hoặc xác suất). |
| `sets` | Danh sách `key:val` | Bắt buộc | Lực lượng từng tập đơn và các giao (`A&B`, `A&B&C`...). |

* **Ví dụ ngắn:**
  ```latex
  \ProbIncExc{ie1}[universe=100, sets={A:40, B:35, A&B:12}]
  Số phần tử thuộc ít nhất 1 tập: $\ProbVal{ie1.union}$; không thuộc tập nào: $\ProbVal{ie1.neither}$.
  ```

---

<a id="cmd-probclassical"></a>
#### 4. `\ProbClassical` — Xác suất Cổ điển $P(A) = \frac{n(A)}{n(\Omega)}$
* **Mục đích:** Tính xác suất cổ điển chính xác từ hai biểu thức tổ hợp (`favorable` và `omega`) chứa `C(n,k)`, `A(n,k)`, `P(n)` hoặc phép toán số nguyên lớn, tự động rút gọn phân số tối giản `BigRat`.
* **Cú pháp chuẩn:**
  ```latex
  \ProbClassical{<id>}[ favorable = { C(6,2)*C(4,1) + C(6,3) }, omega = { C(10,3) } ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID | Bắt buộc | Tên lưu kết quả xác suất cổ điển. |
| `favorable` | Biểu thức `BigInt` | Bắt buộc | Biểu thức đếm $n(A)$ (hỗ trợ `+`, `-`, `*`, `^`, `C(n,k)`, `A(n,k)`, `P(n)`). |
| `omega` | Biểu thức `BigInt` | Bắt buộc | Biểu thức đếm không gian mẫu $n(\Omega) > 0$. |
| `complement` | Boolean | `false` | Tính thêm biến cố đối $n(\overline{A}) = n(\Omega) - n(A)$ và $P(\overline{A})$. |

* **Ví dụ ngắn:**
  ```latex
  \ProbClassical{cl1}[favorable={C(6,2)*C(4,1) + C(6,3)}, omega={C(10,3)}]
  $P(A) = \frac{\ProbVal{cl1.n_a}}{\ProbVal{cl1.n_omega}} = \ProbPrint{cl1.prob}$.
  ```

---

<a id="cmd-proburn"></a>
#### 5. `\ProbUrn` — Mô hình Hộp bi / Rút mẫu Kinh điển
* **Mục đích:** Tự động hóa bài toán rút bi/sản phẩm phổ biến nhất trong đề thi THPT: nhận số lượng từng loại vật thể, số lượng rút, chế độ có/không hoàn lại và điều kiện biến cố để tính ngay $n(\Omega), n(A), P(A)$ (và sinh trực tiếp BNN Siêu bội/Nhị thức tương ứng).
* **Cú pháp chuẩn:**
  ```latex
  \ProbUrn{<id>}[ items = { red:6, blue:4 }, draw = 3, replace = false, event = { red >= 2 } ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID | Bắt buộc | Tên mô hình hộp bi. |
| `items` | Danh sách `tên:số_lượng` | Bắt buộc | Thành phần trong hộp (hỗ trợ $2$ đến $5$ loại màu/nhóm). |
| `draw` | Số nguyên dương | Bắt buộc | Số vật thể rút ra. |
| `replace` | Boolean | `false` | `false`: rút đồng thời / không hoàn lại; `true`: rút lần lượt có hoàn lại. |
| `ordered` | Boolean | `false` | Tính thứ tự rút (mặc định `false` khi rút đồng thời, `true` khi `replace=true`). |
| `event` | Điều kiện logic | — | Điều kiện biến cố thuận lợi, ví dụ `{red >= 2}`, `{red = 2 and blue = 1}`, `{all-same}`, `{all-different}`. |

* **Ví dụ ngắn:**
  ```latex
  \ProbUrn{HopBi}[items={red:6, blue:4}, draw=3, replace=false, event={red >= 2}]
  $n(\Omega) = \ProbVal{HopBi.n_omega}$, $n(A) = \ProbVal{HopBi.n_a}$, $P(A) = \ProbPrint{HopBi.prob}$.
  ```

---

<a id="nhom-2"></a>
### 2.2. Nhóm 2 — Đại số Biến cố & Biểu đồ Ven 2–3 Tập (2 lệnh)

<a id="cmd-probevents"></a>
#### 1. `\ProbEvents` — Khai báo & Giải hệ Miền Nguyên tử Biến cố (2 hoặc 3 tập)
* **Mục đích:** Từ một tập dữ kiện bất kỳ đủ xác định (ví dụ $P(A), P(B), P(A \cup B)$ hoặc $P(A), P(B \mid A)$ hoặc cờ `independent=true`), tự động giải chính xác trên `BigRat` xác suất của toàn bộ $4$ (hoặc $8$) miền nguyên tử Ven và kiểm tra tính nhất quán toán học.
* **Cú pháp chuẩn:**
  ```latex
  \ProbEvents{<id>}[ count = 2 | 3, p-a = <val>, p-b = <val>, <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID | Bắt buộc | Tên hệ biến cố. |
| `count` | `2`, `3` | `2` | Số biến cố ($A, B$ hoặc $A, B, C$). |
| `p-a`, `p-b`, `p-c` | Số `BigRat` / `%` | — | Xác suất đơn $P(A), P(B), P(C)$. |
| `p-ab`, `p-bc`, `p-ac`, `p-abc` | Số `BigRat` / `%` | — | Xác suất giao $P(A \cap B)$, ..., $P(A \cap B \cap C)$. |
| `p-a-union-b`, `p-union` | Số `BigRat` / `%` | — | Xác suất hợp $P(A \cup B)$ hoặc $P(A \cup B \cup C)$. |
| `p-a-given-b`, `p-b-given-a` | Số `BigRat` / `%` | — | Xác suất có điều kiện $P(A \mid B)$ hoặc $P(B \mid A)$. |
| `independent` | Boolean | `false` | Khai báo các biến cố độc lập toàn phần ($P(A \cap B) = P(A)P(B)$...). |
| `mutually-exclusive` | Boolean | `false` | Khai báo các biến cố đôi một xung khắc ($P(A \cap B) = 0$...). |
| `labels` | Ánh xạ nhãn | `{A=$A$, B=$B$, C=$C$}` | Nhãn hiển thị trên Biểu đồ Ven. |

* **Ví dụ ngắn:**
  ```latex
  \ProbEvents{EV1}[count=2, p-a=0.6, p-b=0.5, p-ab=0.3]
  $P(A \cup B) = \ProbPrint{EV1.p_union}$; độc lập: \ProbPrint{EV1.is_independent}.
  ```

---

<a id="cmd-probeventquery"></a>
#### 2. `\ProbEventQuery` — Truy vấn Xác suất Biểu thức Biến cố Tùy ý
* **Mục đích:** Tính xác suất của một biểu thức đại số biến cố bất kỳ (có hoặc không có điều kiện `given=`) trên hệ `\ProbEvents` đã giải.
* **Cú pháp chuẩn:**
  ```latex
  \ProbEventQuery{<ev-id>}[ expr = { A and not B }, given = { A or B }, into = <q-id> ]
  ```
* **Bảng Tham số (`l3keys`):** `id` (tên hệ biến cố), `expr` (biểu thức dùng `A, B, C`, `and`, `or`, `not`, `xor`, ngoặc tròn `(...)`), `given` (biểu thức điều kiện tùy chọn), `into` (ID lưu kết quả `prob`, `formula`, `regions`).
* **Ví dụ ngắn:**
  ```latex
  \ProbEventQuery{EV1}[expr={A and not B}, given={A or B}, into=qAB]
  $P(A \setminus B \mid A \cup B) = \ProbPrint{qAB.prob}$.
  ```

---

<a id="nhom-3"></a>
### 2.3. Nhóm 3 — Sơ đồ Cây Đa tầng, Xác suất Toàn phần & Công thức Bayes (3 lệnh)

<a id="cmd-probtree"></a>
#### 1. `\ProbTree` — Khai báo Sơ đồ Cây Xác suất Đa tầng (2, 3, ... tầng)
* **Mục đích:** Mô hình hóa phép thử nhiều giai đoạn bằng cú pháp phân nhánh lồng nhau trực quan, tự động điền xác suất phần bù `auto` tại mọi tầng, tự động tính xác suất đồng thời tại mọi lá và tọa độ dàn trang cây 2D.
* **Cú pháp chuẩn:**
  ```latex
  \ProbTree{<id>}[ branches = { <spec> }, labels = {...}, <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID | Bắt buộc | Tên đối tượng cây xác suất. |
| `branches` | Cây phân nhánh lồng nhau | Bắt buộc | Dạng `Node/p -> { Child1/p1, Child2/auto }` (cho phép lồng tùy ý 2, 3, 4 tầng; mỗi nhóm anh em có tối đa 1 nhãn `auto` tự tính $1 - \sum p_i$). |
| `labels` | Ánh xạ `{node={nhãn}}` | ID nút | Nhãn hiển thị tiếng Việt hoặc công thức toán cho từng nút. |
| `root-label` | Chuỗi LaTeX | Trống | Nhãn đặt tại nút gốc cây (nếu cần). |

* **Ví dụ ngắn:**
  ```latex
  \ProbTree{LoHang}[
    branches = { A1/0.6 -> { B/0.95, nB/auto }, A2/auto -> { B/0.85, nB/auto } },
    labels   = { A1={Lô I ($A_1$)}, A2={Lô II ($A_2$)}, B={Đạt ($B$)}, nB={Lỗi ($\overline{B}$)} }
  ]
  ```

---

<a id="cmd-probtotalprob"></a>
#### 2. `\ProbTotalProb` — Công thức Xác suất Toàn phần
* **Mục đích:** Cộng gộp xác suất tất cả các đường đi từ gốc đến các lá thỏa mãn biến cố mục tiêu `event=` (ví dụ $B$) và lưu toàn bộ số hạng trung gian để in lời giải tự động.
* **Cú pháp chuẩn:**
  ```latex
  \ProbTotalProb{<tree-id>}[ event = <node-or-expr>, into = <tp-id> ]
  ```
* **Bảng Tham số (`l3keys`):** `id` (ID cây), `event` (tên nút lá mục tiêu như `B` hoặc danh sách đường đi), `into` (ID lưu kết quả `prob`, `complement`, `matching_leaves`, `formula_sym`, `formula_num`).
* **Ví dụ ngắn:**
  ```latex
  \ProbTotalProb{LoHang}[event=B, into=tpB]
  $P(B) = \ProbPrint{tpB.prob}$ ($\ProbPrint[fmt=percent]{tpB.prob}$).
  ```

---

<a id="cmd-probbayes"></a>
#### 3. `\ProbBayes` — Công thức Bayes & Cây Đảo ngược (Inverted Bayes Tree)
* **Mục đích:** Tính xác suất hậu nghiệm $P(H \mid E) = \frac{P(H \cap E)}{P(E)}$ chính xác trên `BigRat`, hỗ trợ tính đồng thời phân bố hậu nghiệm cho toàn bộ các giả thuyết $A_1, \dots, A_m$ và tùy chọn dựng cây đảo ngược (đảo tầng $E$ lên trước $H$).
* **Cú pháp chuẩn:**
  ```latex
  \ProbBayes{<tree-id>}[ hypothesis = <H>, evidence = <E>, invert-into = <inv-tree>, into = <bs-id> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID cây | Bắt buộc | Cây xác suất nguồn (hoặc bảng $2 \times 2$ từ `\ProbTable`). |
| `hypothesis` | ID nút / `all` | Bắt buộc | Giả thuyết cần suy luận ngược (vd `A1`, hoặc `all` tính toàn bộ hậu nghiệm). |
| `evidence` | ID nút lá | Bắt buộc | Biến cố điều kiện đã xảy ra (vd `B`). |
| `invert-into` | ID cây mới | — | Nếu chỉ định, tự động tạo cây Bayes đảo ngược có tầng 1 là `{B, nB}` và tầng 2 là `{A1, A2, ...}`. |
| `into` | ID kết quả | Bắt buộc | Lưu `posterior`, `numerator`, `denominator`, `formula_sym`, `formula_num`. |

* **Ví dụ ngắn:**
  ```latex
  \ProbBayes{LoHang}[hypothesis=A1, evidence=B, into=bsA1]
  $P(A_1 \mid B) = \ProbPrint{bsA1.posterior}$.
  ```

---

<a id="nhom-4"></a>
### 2.4. Nhóm 4 — Bảng Thống kê Chéo $r \times c$ & Cầu nối Bảng–Cây (2 lệnh)

<a id="cmd-probtable"></a>
#### 1. `\ProbTable` — Phân tích Bảng Thống kê Tần số / Xác suất $r \times c$ (Trọng tâm $2 \times 2$)
* **Mục đích:** Nhập ma trận tần số (hoặc xác suất đồng thời) kích thước $r \times c$ (mặc định $2 \times 2$), tự động tính biên hàng, biên cột, cỡ mẫu $N$, mọi xác suất có điều kiện $P(R_i \mid C_j)$ và $P(C_j \mid R_i)$, kiểm định tính độc lập và các chỉ số xét nghiệm y khoa (`sensitivity`, `specificity`, `ppv`, `npv`).
* **Cú pháp chuẩn:**
  ```latex
  \ProbTable{<id>}[
    counts     = { {38, 2}, {12, 148} },
    rows       = { A, nA },
    cols       = { B, nB },
    row-labels = { {Bệnh ($A$)}, {Không bệnh ($\overline{A}$)} },
    col-labels = { {Dương tính ($B$)}, {Âm tính ($\overline{B}$)} }
  ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID | Bắt buộc | Tên bảng thống kê. |
| `counts` | Ma trận số nguyên $\ge 0$ | — | Ma trận tần số các ô (dùng 1 trong `counts` hoặc `probs`). |
| `probs` | Ma trận `BigRat` | — | Ma trận xác suất đồng thời có tổng bằng $1$. |
| `rows`, `cols` | Danh sách ID | `{R1,R2,...}`, `{C1,C2,...}` | Tên định danh ngắn của hàng/cột để truy xuất `tb.p_cond.A.B`. |
| `row-labels`, `col-labels` | Danh sách nhãn TeX | Theo `rows`/`cols` | Nhãn tiếng Việt/toán hiển thị khi in bảng. |

* **Ví dụ ngắn:**
  ```latex
  \ProbTable{KiemDinh}[counts={{38,2},{12,148}}, rows={A,nA}, cols={B,nB}]
  $P(A \mid B) = \ProbPrint{KiemDinh.p_cond.A.B}$; độc lập: \ProbPrint{KiemDinh.is_independent}.
  ```

---

<a id="cmd-probtabletotree"></a>
#### 2. `\ProbTableToTree` — Chuyển đổi Bảng $r \times c$ thành Sơ đồ Cây Xác suất
* **Mục đích:** Tạo cầu nối liền mạch giữa hai cách biểu diễn SGK Lớp 12: tự động chuyển bảng chéo `tb` thành đối tượng `\ProbTree` 2 tầng để vẽ cây minh họa trực tiếp.
* **Cú pháp chuẩn:** `\ProbTableToTree{<table-id>}[ order = row-first | col-first, into = <tree-id> ]`
* **Bảng Tham số (`l3keys`):** `id` (ID bảng nguồn), `order` (`row-first` lấy hàng làm tầng 1 và cột làm tầng 2; `col-first` ngược lại), `into` (ID cây mới được đăng ký).
* **Ví dụ ngắn:**
  ```latex
  \ProbTableToTree{KiemDinh}[order=row-first, into=CayKD]
  \ProbTikzDrawTree{CayKD}[show-joint=true]
  ```

---

<a id="nhom-5"></a>
### 2.5. Nhóm 5 — Biến Ngẫu nhiên Rời rạc & Các Phân bố Kinh điển (6 lệnh)

<a id="cmd-probrv"></a>
#### 1. `\ProbRV` — Biến Ngẫu nhiên Rời rạc Tổng quát
* **Mục đích:** Khai báo biến ngẫu nhiên rời rạc $X$ từ bảng phân bố $\{(x_i, p_i)\}$ (hỗ trợ tự giải 1 xác suất khuyết `auto` từ $\sum p_i = 1$), tự động tính chính xác $E(X), E(X^2), V(X), \sigma(X)$, mốt (`mode`), trung vị (`median`) và hàm phân bố tích lũy $F(x)$.
* **Cú pháp chuẩn:**
  ```latex
  \ProbRV{<id>}[ var = X, dist = { 0/0.1, 1/0.3, 2/auto, 3/0.2 } ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID | Bắt buộc | Tên đối tượng biến ngẫu nhiên. |
| `var` | Ký hiệu toán | `X` | Tên biến hiển thị trên bảng phân bố và đồ thị. |
| `dist` | Danh sách `x_i / p_i` | Bắt buộc | Tập giá trị hữu tỉ $x_i$ và xác suất $p_i$ (cho phép tối đa 1 ô ghi `auto`). |

* **Ví dụ ngắn:**
  ```latex
  \ProbRV{X1}[var=X, dist={0/0.1, 1/0.3, 2/auto, 3/0.2}]
  $E(X) = \ProbPrint{X1.mean}$, $V(X) = \ProbPrint{X1.var}$, $\sigma(X) = \ProbPrint[fmt=dec]{X1.sd}$.
  ```

---

<a id="cmd-probbinomial"></a>
#### 2. `\ProbBinomial` — Phân bố Nhị thức $X \sim B(n, p)$ & Bernoulli
* **Mục đích:** Khởi tạo phân bố Nhị thức $P(X = k) = C_n^k p^k (1-p)^{n-k}$ ($k = 0, \dots, n$) với $E(X) = np$, $V(X) = np(1-p)$ tính chính xác trên `BigRat` (tự động là phân bố Bernoulli khi $n = 1$).
* **Cú pháp chuẩn:** `\ProbBinomial{<id>}[ n = <int>, p = <BigRat>, var = X ]`
* **Bảng Tham số (`l3keys`):** `id`, `n` (số phép thử độc lập $n \ge 1$), `p` (xác suất thành công $0 \le p \le 1$, nhận phân số/thập phân/`%`), `var` (mặc định `X`).
* **Ví dụ ngắn:** `\ProbBinomial{B5}[n=5, p=0.4]` $\to$ `\ProbPrint{B5.pmf.2}` cho $\frac{216}{625}$.

---

<a id="cmd-probhypergeom"></a>
#### 3. `\ProbHypergeom` — Phân bố Siêu bội $X \sim H(N, K, n)$
* **Mục đích:** Mô hình hóa chính xác bài toán rút $n$ vật không hoàn lại từ tổng thể $N$ vật có $K$ vật đạt chuẩn: $P(X = k) = \frac{C_K^k C_{N-K}^{n-k}}{C_N^n}$, với $E(X) = n\frac{K}{N}$ và $V(X) = n\frac{K}{N}\frac{N-K}{N}\frac{N-n}{N-1}$.
* **Cú pháp chuẩn:** `\ProbHypergeom{<id>}[ pop = <N>, success = <K>, draw = <n>, var = X ]`
* **Bảng Tham số (`l3keys`):** `id`, `pop` (cỡ tổng thể $N \ge 1$), `success` (số phần tử thành công $0 \le K \le N$), `draw` (cỡ mẫu rút $1 \le n \le N$), `var` (mặc định `X`).
* **Ví dụ ngắn:** `\ProbHypergeom{H1}[pop=10, success=6, draw=3]` $\to$ $E(X) = \frac{9}{5}$, $V(X) = \frac{14}{25}$.

---

<a id="cmd-probgeometric"></a>
#### 4. `\ProbGeometric` — Phân bố Hình học $X \sim G(p)$
* **Mục đích:** Mô hình hóa số phép thử độc lập đến khi đạt thành công đầu tiên: $P(X = k) = (1-p)^{k-1} p$ ($k = 1, 2, \dots$), với $E(X) = \frac{1}{p}$ và $V(X) = \frac{1-p}{p^2}$.
* **Cú pháp chuẩn:** `\ProbGeometric{<id>}[ p = <BigRat>, max-k = 10, var = X ]`
* **Bảng Tham số (`l3keys`):** `id`, `p` ($0 < p \le 1$), `max-k` (ngưỡng $k$ hiển thị khi lập bảng hoặc vẽ cột, mặc định `10`; công thức lý thuyết $E(X), V(X)$ và $P(X \le k)$ vẫn tính chính xác tuyệt đối), `var`.

---

<a id="cmd-probpoisson"></a>
#### 5. `\ProbPoisson` — Phân bố Poisson $X \sim P(\lambda)$
* **Mục đích:** Mô hình hóa số sự kiện xảy ra trong một đơn vị thời gian/không gian với cường độ trung bình $\lambda > 0$: $P(X = k) = \frac{e^{-\lambda}\lambda^k}{k!}$, $E(X) = V(X) = \lambda$.
* **Cú pháp chuẩn:** `\ProbPoisson{<id>}[ lambda = <val>, max-k = 12, precision = 6, var = X ]`
* **Bảng Tham số (`l3keys`):** `id`, `lambda` ($\lambda > 0$), `max-k` (số hạng vẽ/bảng), `precision` (số chữ số thập phân tính $e^{-\lambda}$ bằng `l3fp`), `var`.

---

<a id="cmd-probrvtransform"></a>
#### 6. `\ProbRVTransform` — Biến đổi $Y = aX + b$, Tổng BNN Độc lập & Chặn Markov/Chebyshev
* **Mục đích:** Tạo biến ngẫu nhiên mới từ biến đổi tuyến tính $Y = aX + b$ (kiểm chứng $E(aX+b) = aE(X)+b$, $V(aX+b) = a^2 V(X)$), tổng hai BNN độc lập $Z = X + Y$ (tích chập chính xác), hoặc tính cận bất đẳng thức **Markov** và **Chebyshev**.
* **Cú pháp chuẩn:**
  ```latex
  \ProbRVTransform{<rv-id>}[ linear = {<a>, <b>}, var = Y, into = <new-rv> ]
  \ProbRVTransform[ sum = {<X>, <Y>}, var = Z, into = <new-rv> ]
  \ProbRVTransform{<rv-id>}[ chebyshev-k = <k>, into = <bound-id> ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `linear` (`{a, b}` cho $aX+b$), `sum` (`{X, Y}` cho tổng hai BNN độc lập), `markov-a` (cận $P(X \ge a) \le E(X)/a$ cho $X \ge 0$), `chebyshev-k` (cận $P(|X - \mu| \ge k\sigma) \le 1/k^2$), `var`, `into`.

---

<a id="nhom-6"></a>
### 2.6. Nhóm 6 — Truy xuất Thuộc tính Dot-Notation & Lược đồ Dữ liệu (3 lệnh)

<a id="cmd-probval"></a>
<a id="cmd-probprint"></a>
<a id="cmd-probget"></a>
#### Bộ Ba Truy Xuất Chuẩn Duy Nhất
* **`\ProbVal{id.prop}`** (hoặc `\ProbVal[id=id.prop]`): Đọc giá trị thô **mở rộng hoàn toàn (Fully Expandable)** dùng trực tiếp trong `\edef`, `\fpeval` hoặc tọa độ TikZ. Chỉ đọc giá trị đã sẵn sàng trong bộ đệm; nếu thiếu trả `na`.
* **`\ProbPrint{id.prop}[ fmt = auto | frac | dec | percent | mixed | surd | raw, decimals = 4, decimal-mark = comma | dot ]`**: Tự tính dữ liệu lazy và in định dạng toán học chuẩn SGK (`frac`: $\frac{2}{7}$; `dec`: $0{,}2857$; `percent`: $28{,}57\%$; `surd`: $\frac{\sqrt{14}}{5}$ cho độ lệch chuẩn $\sigma$).
* **`\ProbGet{id.prop}[ into = \macro ]`**: Tự tính dữ liệu lazy và gán bản sao giá trị thô vào macro cục bộ `\macro`.

#### Bảng Tra Cứu Toàn Diện Thuộc Tính (`Property Schema`, `schema_version = 2`)

> **Thuộc tính chung:** Mọi đối tượng đều có `kind`, `schema_version` (`2`) và `status`.

| Đối tượng (`kind`) | Thuộc tính Dot-Notation (`<id>.<property>`) | Ý nghĩa giá trị trả về |
| :--- | :--- | :--- |
| **`count`** | `op`, `value`, `formula` | Kết quả nguyên `BigInt` và chuỗi ký hiệu công thức ($C_{52}^5$, $D_6$...). |
| **`newton`** | `n`, `term_count`, `expansion`, `term.<k>`, `coeff.<k>`, `found`, `found_k`, `found_term`, `found_coeff`, `max_coeff_k`, `max_coeff` | Toàn bộ khai triển, từng số hạng thứ $k$, kết quả dò $x^m$ và hệ số lớn nhất. |
| **`inc-exc`** | `union`, `neither`, `exactly.<r>`, `at_least.<r>`, `prob_union`, `prob_neither` | Lực lượng hợp, phần bù, đúng $r$ tập và xác suất tương ứng (khi có `universe`). |
| **`classical` / `urn`** | `n_omega`, `n_a`, `prob`, `complement_prob`, `formula_omega`, `formula_a` | Số phần tử không gian mẫu, biến cố thuận lợi và xác suất tối giản `BigRat`. |
| **`events` / `event-query`** | `p_a`, `p_b`, `p_c`, `p_ab`, `p_union`, `p_only_a`, `p_only_b`, `p_neither`, `p_a_given_b`, `p_b_given_a`, `is_independent`, `is_exclusive`, `prob` | Toàn bộ xác suất miền nguyên tử Ven, xác suất điều kiện và kiểm định độc lập. |
| **`tree`** | `depth`, `leaf_count`, `p_leaf.<path>`, `p_edge.<from>.<to>` | Độ sâu cây, số lá, xác suất đồng thời tại từng lá và xác suất từng nhánh. |
| **`total-prob` / `bayes`** | `prob`, `complement`, `numerator`, `denominator`, `posterior`, `posterior.<H>`, `formula_sym`, `formula_num` | Xác suất toàn phần $P(B)$, hậu nghiệm $P(H \mid E)$ và biểu thức thế số đầy đủ. |
| **`table`** | `total`, `cell.<r>.<c>`, `row_sum.<r>`, `col_sum.<c>`, `p_row.<r>`, `p_col.<c>`, `p_joint.<r>.<c>`, `p_cond.<r>.<c>`, `is_independent`, `sensitivity`, `specificity`, `ppv`, `npv` | Toàn bộ biên, xác suất đồng thời, xác suất có điều kiện và chỉ số y khoa cho bảng $2 \times 2$. |
| **`rv` / `binomial` / `hypergeom` / `geometric` / `poisson`** | `mean`, `ex2`, `var`, `sd`, `mode`, `median`, `pmf.<k>`, `cdf.<k>`, `prob_range.<a>.<b>`, `prob_ge.<k>`, `prob_gt.<k>`, `missing_prob` | Kỳ vọng $E(X)$, $E(X^2)$, phương sai $V(X)$, độ lệch chuẩn $\sigma(X)$, PMF $P(X=k)$, CDF $P(X \le k)$ và xác suất trên khoảng. |
| **`true-false`** | `source_id`, `result_id`, `seed`, `item_count`, `item.<i>.level`, `item.<i>.template`, `item.<i>.answer` | Bộ 4 mệnh đề Đúng/Sai THPT 2025+ ($i = 1, \dots, 4$). |

---

<a id="nhom-7"></a>
### 2.7. Nhóm 7 — Trình bày Sư phạm SGK, Lời giải Tự luận & Khảo thí THPT 2025+ (8 lệnh)

<a id="cmd-probprintnewton"></a>
#### 1. `\ProbPrintNewton` — In khai triển & Lời giải tìm số hạng Nhị thức Newton
* **Cú pháp:** `\ProbPrintNewton{<nw-id>}[ mode = expansion | find-term | both, show-general-term = true ]`
* **Hành vi:** Chế độ `find-term` tự động in đầy đủ 3 bước chuẩn SGK: (1) Viết số hạng tổng quát $T_{k+1} = C_n^k a^{n-k} b^k x^{\dots}$; (2) Giải phương trình số mũ tìm $k$; (3) Kết luận hệ số và số hạng (hoặc kết luận không tồn tại nếu $k \notin \{0, \dots, n\}$).

---

<a id="cmd-probprinttreetable"></a>
#### 2. `\ProbPrintTreeTable` — Bảng tổng hợp nhánh và xác suất đồng thời tại lá
* **Cú pháp:** `\ProbPrintTreeTable{<tree-id>}[ highlight = <tp-or-bs>, show-formula = true, fmt = frac | dec ]`
* **Hành vi:** Liệt kê toàn bộ các đường đi từ gốc đến lá, phép nhân xác suất trên từng nhánh, xác suất tích $P(\text{lá})$ và dòng tổng kiểm chứng $\sum P(\text{lá}) = 1$.

---

<a id="cmd-probexplainbayes"></a>
#### 3. `\ProbExplainBayes` — Lời giải tự luận tiếng Việt chuẩn SGK 12 cho Toàn phần & Bayes
* **Cú pháp:** `\ProbExplainBayes{<tp-or-bs-id>}[ style = textbook | compact, fmt = auto | frac | dec, show-total-step = true ]`
* **Hành vi:** Tự động xuất lời giải hoàn chỉnh gồm: bước gọi biến cố theo `labels`, bước tính xác suất toàn phần $P(B) = \sum P(A_i)P(B \mid A_i)$ (có thế số và rút gọn), và bước áp dụng công thức Bayes $P(A_k \mid B) = \frac{P(A_k)P(B \mid A_k)}{P(B)}$ kèm kết quả phân số tối giản và xấp xỉ thập phân/phần trăm.

---

<a id="cmd-probprinttable"></a>
#### 4. `\ProbPrintTable` — In bảng thống kê $2 \times 2$ / $r \times c$ hoàn chỉnh
* **Cú pháp:** `\ProbPrintTable{<table-id>}[ mode = count | prob | percent, show-totals = true, style = textbook | compact ]`
* **Hành vi:** Tự động thêm cột **Tổng** và hàng **Tổng** (kèm cỡ mẫu $N$ hoặc tổng $1$), hỗ trợ tô sáng ô đang xét trong lời giải xác suất có điều kiện.

---

<a id="cmd-probprintrvtable"></a>
#### 5. `\ProbPrintRVTable` — In bảng phân bố xác suất & Bước tính Kỳ vọng, Phương sai
* **Cú pháp:** `\ProbPrintRVTable{<rv-id>}[ orientation = horizontal | vertical, show-cdf = false, show-moments = true, fmt = frac | dec ]`
* **Hành vi:** Dựng bảng chuẩn SGK 2 hàng ($X$ và $P(X = x_i)$), tùy chọn thêm hàng tích lũy $F(x_i) = P(X \le x_i)$ và khung trình bày bước thế số tính $E(X)$, $V(X)$, $\sigma(X)$.

---

<a id="cmd-probbuildtruefalse"></a>
<a id="cmd-probprinttruefalseitems"></a>
<a id="cmd-probformatshortanswer"></a>
#### 6–8. Bộ 3 Lệnh Khảo thí Đề thi Tốt nghiệp THPT 2025+
* **`\ProbBuildTrueFalse{<source-id>}[ result = <res-id>, seed = 0, into = <tf-id> ]`:**
  * Tự động sinh đúng **4 mệnh đề Đúng/Sai** phân hóa 4 mức nội bộ `NB` $\to$ `TH` $\to$ `VD` $\to$ `VDC`, kiểm chứng 100% bằng `BigRat` (chọn xác định qua `(seed + i - 1) mod k` để tái lập hoàn toàn):
    * *NB:* Xác suất đơn $P(A)$, phần bù $P(\overline{A})$, cỡ không gian mẫu $n(\Omega)$ hoặc số lượng trong 1 ô bảng $2 \times 2$.
    * *TH:* Xác suất tích $P(A \cap B)$, xác suất có điều kiện trực tiếp $P(B \mid A)$, tìm ô khuyết `auto` hoặc tính $P(X = k)$.
    * *VD:* Xác suất toàn phần $P(B)$, kỳ vọng $E(X)$, xác suất hợp $P(A \cup B)$ hoặc kiểm định tính độc lập.
    * *VDC:* Xác suất hậu nghiệm Bayes $P(A \mid B)$, phương sai $V(X)$ / độ lệch chuẩn $\sigma(X)$, xác suất khoảng $P(X \ge k)$ hoặc biến đổi $Y = aX + b$.
* **`\ProbPrintTrueFalseItems{<tf-id>}[ mode = student | key | solution, layout = 1col | 2col, show-levels = false ]`:**
  * Chế độ `student` in a)–d) và ẩn tuyệt đối đáp án, chứng cứ và nhãn mức độ; `key` in bảng Đúng/Sai; `solution` in đầy đủ lập luận.
* **`\ProbFormatShortAnswer{<id>.<prop>}[ decimals = auto | 0..3, decimal-mark = comma | dot, into = \macro ]`** *(hoặc `[ value = <BigRat>, ... ]`):*
  * Chuẩn hóa kết quả số vào **tối đa 4 ô ký tự** phiếu thi THPT 2025+ (tính cả dấu `-` và dấu phẩy `,`). Làm tròn nửa đơn vị ra xa $0$, chuẩn hóa `-0` thành `0`; báo lỗi ngay nếu vượt 4 ô hoặc thập phân vô hạn trong chế độ `auto`.

---

<a id="nhom-8"></a>
### 2.8. Nhóm 8 — Động cơ Đồ họa TikZ Độc lập & Theme Engine 3 Tầng (9 lệnh)

Driver `fastprob-tikz-driver` được nạp sẵn cùng `\usepackage{fastprob}`, **độc lập 100%** (chỉ dùng PGF/TikZ, không phụ thuộc gói ngoài). Mọi lệnh vẽ hỗ trợ **Smart Context** (`context = auto | standalone | embedded`): tự mở/đóng `tikzpicture` khi đứng ngoài và mở `scope` khi đứng bên trong `tikzpicture`.

#### Kiến trúc Style 3 Tầng & 5 Chủ đề Dựng sẵn (`theme` / `preset`)

$$\text{Mặc định nội bộ} \longrightarrow \textbf{Tầng 1: Preset / Theme (Role Styles)} \longrightarrow \textbf{Tầng 2: Kiểu có tên \& \texttt{\textbackslash ProbTikzSet}} \longrightarrow \textbf{Tầng 3: Ghi đè cục bộ tại lệnh vẽ}$$

| Chủ đề (`preset`) | Nền (`canvas`) | Nhánh / Cột / Vòng chính (`primary`) | Tô sáng lời giải (`highlight`) | Nhãn xác suất (`label`) |
| :--- | :--- | :--- | :--- | :--- |
| `sgk-vietnam` *(mặc định)* | Trắng | Nét đen/xanh đậm `0.9pt`, cột xanh dịu | Đỏ đậm `1.5pt` / tô nổi bật | Nền trắng che nét (`halo`) |
| `exam-bw` | Trắng | Đen tuyền sắc nét, cột & Ven dùng họa tiết gạch (`pattern`) không bết mực | Nét đôi `double` hoặc nét đậm `1.8pt` đen | Chữ nhỏ đậm, nền trắng |
| `modern-color` | Kem nhạt `#FAFBFD` | Indigo / Slate tinh tế | Cam Amber / Xanh Teal tương phản cao | Bo góc nhẹ, nền đồng `canvas` |
| `beamer-slide` | Trong suốt | Nét dày `1.3pt`, chữ lớn dễ đọc từ xa | Đỏ tươi `2.0pt`, giữ hộp bao cố định qua overlay | Phông `\normalsize\bfseries` |
| `blueprint-dark` | Xanh đậm `#0F172A` | Trắng / Cyan sáng | Vàng phát sáng `#FACC15` | Chữ trắng, nền trùng `#0F172A` |

---

<a id="cmd-probtikzset"></a>
<a id="cmd-probtikzdefinestyle"></a>
#### 1–2. `\ProbTikzSet` & `\ProbTikzDefineStyle` — Cấu hình & Định nghĩa Theme Cá nhân
* **Cú pháp:**
  ```latex
  \ProbTikzSet[ theme = sgk-vietnam, node-style = {...}, edge-style = {...}, highlight-style = {...}, bar-style = {...} ]
  \ProbTikzDefineStyle{DeThiTHPT}[ preset = exam-bw, highlight-style = {line width=1.4pt, black} ]
  ```

---

<a id="cmd-probtikzdrawtree"></a>
#### 3. `\ProbTikzDrawTree` — Vẽ Sơ đồ Cây Xác suất Đa tầng Tự động
* **Cú pháp chuẩn:** `\ProbTikzDrawTree{<tree-id>}[ <keys> ]`
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu / Giá trị | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `theme`, `context` | Preset/style, `auto`/`standalone`/`embedded` | Hiện hành, `auto` | Chủ đề và ngữ cảnh TikZ. |
| `orientation` | `right`, `down` | `right` | Chiều phát triển cây từ trái sang phải (`right`, chuẩn SGK 12) hoặc từ trên xuống (`down`). |
| `level-sep`, `sibling-sep` | Độ dài TeX | `2.8cm`, `1.0cm` | Khoảng cách giữa các tầng và giữa các lá liền kề. |
| `prob-fmt` | `auto`, `frac`, `dec`, `percent` | `auto` | Định dạng nhãn xác suất đặt trên nhánh (tự nghiêng `sloped` + `halo` tránh đè nét). |
| `show-joint` | Boolean | `true` | Hiển thị cột xác suất tích $P(A_i \cap B)$ thẳng hàng ở bên phải các lá. |
| `highlight` | ID `<tp-id>` / `<bs-id>` | — | Tô nổi bật các nhánh thuận lợi của Xác suất toàn phần (và nhấn mạnh riêng nhánh tử số của Bayes). |
| `step`, `overlay-from` | `all`, `beamer`, số tầng $0..d$ | `all`, `1` | Hiển thị lũy tiến từng tầng cây (giữ hộp bao ổn định trên Beamer). |

---

<a id="cmd-probtikzdrawvenn"></a>
#### 4. `\ProbTikzDrawVenn` — Vẽ Biểu đồ Ven 2 Tập & 3 Tập Tự động Tô miền
* **Cú pháp chuẩn:** `\ProbTikzDrawVenn{<ev-id>}[ shade = {<expr>}, show-probs = true, <keys> ]`
* **Bảng Tham số (`l3keys`):** `theme`, `context`, `width` (mặc định `6.5cm`), `shade` (biểu thức biến cố cần tô màu/họa tiết như `{A and not B}` hoặc `{A or B}`), `show-probs` (tự điền xác suất từng miền nguyên tử vào đúng tâm miền), `prob-fmt` (`auto`/`frac`/`dec`/`percent`), `show-universe` (vẽ khung hình chữ nhật $\Omega$, mặc định `true`).

---

<a id="cmd-probtikzdrawdistribution"></a>
#### 5. `\ProbTikzDrawDistribution` — Vẽ Biểu đồ Cột PMF Biến Ngẫu nhiên
* **Cú pháp chuẩn:** `\ProbTikzDrawDistribution{<rv-id>}[ width = 7cm, height = 4.5cm, show-mean = true, <keys> ]`
* **Bảng Tham số (`l3keys`):** `theme`, `context`, `width`, `height`, `bar-width` (mặc định `auto`), `show-values` (ghi xác suất trên đỉnh cột, mặc định `true`), `show-mean` (kẻ đường đứng nét đứt tại $\mu = E(X)$), `show-sd-band` (tô băng mờ $[\mu - \sigma, \mu + \sigma]$), `highlight` (miền giá trị cần tô nổi bật, ví dụ `{2..3}` cho $P(X \ge 2)$), `prob-fmt`.

---

<a id="cmd-probtikzdrawcdf"></a>
#### 6. `\ProbTikzDrawCDF` — Vẽ Đồ thị Hàm Phân bố Tích lũy Bậc thang $F(x)$
* **Cú pháp chuẩn:** `\ProbTikzDrawCDF{<rv-id>}[ width = 7cm, height = 4.2cm, show-jumps = true, <keys> ]`
* **Bảng Tham số (`l3keys`):** `theme`, `context`, `width`, `height`, `show-jumps` (vẽ vạch gióng nét đứt tại điểm nhảy kèm chấm tròn đặc tại đầu trái đóng và chấm rỗng tại đầu phải mở — chuẩn giải tích), `show-values`.

---

<a id="cmd-probtikzdrawsamplespace"></a>
#### 7. `\ProbTikzDrawSampleSpace` — Vẽ Lưới Không gian mẫu 2 Chiều (Xúc xắc, Cặp số)
* **Cú pháp chuẩn:** `\ProbTikzDrawSampleSpace[ x = {1..6}, y = {1..6}, event = {x + y >= 9}, <keys> ]`
* **Bảng Tham số (`l3keys`):** `x`, `y` (tập giá trị trục ngang/dọc), `x-label`, `y-label`, `event` (điều kiện tô sáng các ô thuận lợi), `cell-size` (mặc định `7mm`), `cell-content` (`pair` dạng `(1,2)` | `sum` | `dot` | `none`), `show-count` (ghi chú $n(A)/n(\Omega)$ dưới hình), `theme`, `context`.

---

<a id="cmd-probtikzdrawpascal"></a>
#### 8. `\ProbTikzDrawPascal` — Vẽ Tam giác Pascal $C_n^k$
* **Cú pháp chuẩn:** `\ProbTikzDrawPascal[ rows = 6, mode = value | symbol, highlight-hockey = {2, 5}, <keys> ]`
* **Bảng Tham số (`l3keys`):** `rows` (số hàng từ $0$ đến $n$, tối đa `10`), `mode` (`value` in số nguyên, `symbol` in $C_n^k$), `highlight-row` (tô hàng $n$), `highlight-hockey` (`{k, m}` tô nổi đẳng thức gậy khúc côn cầu $\sum_{i=k}^{m} C_i^k = C_{m+1}^{k+1}$), `theme`, `context`.

---

<a id="cmd-probtikzexportcoords"></a>
#### 9. `\ProbTikzExportCoords` — Xuất Tọa độ sang Native TikZ
* **Cú pháp:** `\ProbTikzExportCoords{<id>}[ prefix = {} ]`
* **Hành vi:** Xuất tọa độ các nút cây, tâm hình tròn Ven hoặc đỉnh cột phân bố thành `\coordinate (<prefix><name>)` bên trong `tikzpicture` để giáo viên tự do vẽ thêm mũi tên hoặc chú thích.

---

<a id="phan-3"></a>
## Phần 3. Bộ 4 Kịch bản Thực chiến Hoàn chỉnh (Có Bảng Đối chiếu Kết quả)

Tất cả ví dụ dưới đây đều **độc lập 100%** (chỉ cần `\usepackage{fastprob}`, dùng `LuaLaTeX`/`XeLaTeX` với `fontspec` cho tiếng Việt Unicode). Các giá trị đối chiếu kèm theo là kết quả kiểm chứng chuẩn (golden fixtures).

<a id="mwe-1"></a>
### 3.1. Kịch bản 1 — Xét nghiệm Y khoa: Cây Bayes, Lời giải SGK & Khảo thí THPT 2025+

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastprob}
\begin{document}
\section*{Bài toán 1: Xác suất toàn phần & Công thức Bayes (Toán 12)}

% 1. Khai báo sơ đồ cây 1 lần duy nhất (tự tính phần bù qua auto)
\ProbTree{XN}[
  branches = { A/0.02 -> { B/0.98, nB/auto }, nA/auto -> { B/0.05, nB/auto } },
  labels   = { A={Mắc bệnh ($A$)}, nA={Không bệnh ($\overline{A}$)},
               B={Dương tính ($B$)}, nB={Âm tính ($\overline{B}$)} }
]

% 2. Tính xác suất toàn phần P(B) và xác suất hậu nghiệm P(A | B)
\ProbTotalProb{XN}[event=B, into=tpB]
\ProbBayes{XN}[hypothesis=A, evidence=B, into=bsA]

% 3. Vẽ sơ đồ cây tự động tô sáng nhánh Bayes
\ProbTikzDrawTree{XN}[theme=modern-color, highlight=bsA, show-joint=true, prob-fmt=dec]

% 4. Lời giải tự luận chuẩn SGK 12
\ProbExplainBayes{bsA}[style=textbook]

% 5. Tự động sinh câu hỏi Khảo thí THPT 2025+ (Phần II & Phần III)
\ProbBuildTrueFalse{XN}[result=bsA, seed=5, into=tfXN]
\section*{Phần II — Trắc nghiệm Đúng/Sai}
\ProbPrintTrueFalseItems{tfXN}[mode=student, layout=2col]

\section*{Đáp án Giáo viên}
\ProbPrintTrueFalseItems{tfXN}[mode=solution, show-levels=true]
Trả lời ngắn (làm tròn đến hàng phần trăm):
\fbox{\textbf{\ProbFormatShortAnswer{bsA.posterior}[decimals=2, decimal-mark=comma]}}.
\end{document}
```

**Bảng đối chiếu kết quả chuẩn:**

| Đại lượng | Giá trị chính xác (`BigRat`) | Giá trị thập phân / Phần III |
| :--- | :---: | :---: |
| $P(A \cap B)$ | $\dfrac{49}{2500}$ | $0{,}0196$ |
| $P(\overline{A} \cap B)$ | $\dfrac{49}{1000}$ | $0{,}049$ |
| Xác suất toàn phần $P(B)$ | $\dfrac{343}{5000}$ | $0{,}0686$ |
| Xác suất hậu nghiệm $P(A \mid B)$ | $\dfrac{2}{7}$ | $0{,}2857\dots \to$ **`0,29`** (4 ô) |

---

<a id="mwe-2"></a>
### 3.2. Kịch bản 2 — Mô hình Hộp bi (Siêu bội $H(10, 6, 3)$), Biến Ngẫu nhiên & Đồ thị PMF/CDF

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastprob}
\begin{document}
\section*{Bài toán 2: Rút 3 bi không hoàn lại từ hộp 6 bi đỏ, 4 bi xanh}

% 1. Tính nhanh xác suất biến cố "có ít nhất 2 bi đỏ" bằng mô hình Hộp bi
\ProbUrn{HopBi}[items={red:6, blue:4}, draw=3, replace=false, event={red >= 2}]
Không gian mẫu $n(\Omega) = \ProbVal{HopBi.n_omega}$,
$n(A) = \ProbVal{HopBi.n_a}$, $P(A) = \ProbPrint{HopBi.prob}$.

% 2. Khảo sát toàn bộ BNN X = "số bi đỏ rút được" ~ H(10, 6, 3)
\ProbHypergeom{X}[pop=10, success=6, draw=3, var=X]
\ProbPrintRVTable{X}[show-cdf=true, show-moments=true, fmt=frac]

% 3. Vẽ biểu đồ cột PMF (tô sáng X >= 2) và đồ thị bậc thang CDF
\ProbTikzDrawDistribution{X}[theme=sgk-vietnam, highlight={2..3}, show-mean=true]
\ProbTikzDrawCDF{X}[theme=sgk-vietnam, show-jumps=true]

% 4. Biến đổi tuyến tính Y = 10X - 5 (tiền thưởng theo số bi đỏ)
\ProbRVTransform{X}[linear={10,-5}, var=Y, into=Y]
Tiền thưởng kỳ vọng: $E(Y) = \ProbPrint{Y.mean}$, phương sai $V(Y) = \ProbPrint{Y.var}$.
\end{document}
```

**Bảng đối chiếu kết quả chuẩn:** $n(\Omega) = 120$, $n(A) = 80$, $P(X \ge 2) = \frac{2}{3}$ $\cdot$ Phân bố $X$: $P(0)=\frac{1}{30}, P(1)=\frac{3}{10}, P(2)=\frac{1}{2}, P(3)=\frac{1}{6}$ $\cdot$ $E(X) = \frac{9}{5} = 1{,}8$, $V(X) = \frac{14}{25} = 0{,}56$, $\sigma(X) = \frac{\sqrt{14}}{5} \approx 0{,}7483$ $\cdot$ $E(Y) = 13$, $V(Y) = 56$.

---

<a id="mwe-3"></a>
### 3.3. Kịch bản 3 — Đại số Tổ hợp BigInt, Nhị thức Newton & Biểu đồ Ven 2 Biến cố

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastprob}
\begin{document}
% 1. Tổ hợp số nguyên lớn không tràn 32-bit
\ProbCount{c52}[op=comb, n=52, k=5, sep=thin]
\ProbCount{f20}[op=fact, n=20]
$C_{52}^5 = \ProbPrint{c52.value}$, $20! = \ProbVal{f20.value}$.

% 2. Khai triển Nhị thức Newton & tìm số hạng không chứa x
\ProbNewton{nw6}[expr={(2*x - 3/x^2)^6}, find-power=0]
\ProbPrintNewton{nw6}[mode=both]

% 3. Đại số Biến cố & Biểu đồ Ven trên theme in đề đen trắng exam-bw
\ProbEvents{EV}[count=2, p-a=0.6, p-b=0.5, p-ab=0.3]
\ProbEventQuery{EV}[expr={A and not B}, into=qOnlyA]
\ProbTikzDrawVenn{EV}[theme=exam-bw, shade={A and not B}, show-probs=true]
$P(A \setminus B) = \ProbPrint{qOnlyA.prob}$; $A$ và $B$ độc lập: \ProbPrint{EV.is_independent}.
\end{document}
```

**Bảng đối chiếu kết quả chuẩn:** $C_{52}^5 = 2\,598\,960$, $20! = 2432902008176640000$ $\cdot$ Số hạng không chứa $x$ trong $(2x - 3/x^2)^6$ ứng với $k = 2$: $C_6^2 \cdot 2^4 \cdot (-3)^2 = 2160$ $\cdot$ Ven: $P(A \setminus B) = \frac{3}{10} = 0{,}3$, $P(B \setminus A) = 0{,}2$, $P(\overline{A} \cap \overline{B}) = 0{,}2$, độc lập = `true`.

---

<a id="mwe-4"></a>
### 3.4. Kịch bản 4 — Phân bố Nhị thức $B(5; 0{,}4)$, Bảng $2 \times 2$ & Lưới Không gian mẫu Xúc xắc

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastprob}
\begin{document}
% 1. Phân bố Nhị thức B(5, 0.4)
\ProbBinomial{B5}[n=5, p=0.4]
$P(X = 2) = \ProbPrint{B5.pmf.2} = \ProbPrint[fmt=dec]{B5.pmf.2}$;
$E(X) = \ProbPrint{B5.mean}$, $V(X) = \ProbPrint{B5.var}$.

% 2. Bảng thống kê 2x2 chuyển thẳng sang Sơ đồ cây
\ProbTable{TB}[
  counts     = {{38, 2}, {12, 148}},
  rows       = {A, nA}, cols = {B, nB},
  row-labels = {{Bệnh ($A$)}, {Khỏe ($\overline{A}$)}},
  col-labels = {{Dương tính ($B$)}, {Âm tính ($\overline{B}$)}}
]
\ProbPrintTable{TB}[show-totals=true]
Độ nhạy: $\ProbPrint[fmt=percent]{TB.sensitivity}$, giá trị tiên đoán dương (PPV): $\ProbPrint{TB.ppv}$.

% 3. Lưới không gian mẫu tung 2 con xúc xắc cân đối
\ProbTikzDrawSampleSpace[
  theme=modern-color, x={1..6}, y={1..6},
  event={x + y >= 9}, cell-content=pair, show-count=true
]
\end{document}
```

**Bảng đối chiếu kết quả chuẩn:** $B(5; 0{,}4)$: $P(X=2) = \frac{216}{625} = 0{,}3456$, $E(X) = 2$, $V(X) = \frac{6}{5} = 1{,}2$ $\cdot$ Bảng `TB`: $N = 200$, độ nhạy $P(B \mid A) = \frac{38}{40} = 95\%$, PPV $P(A \mid B) = \frac{38}{50} = \frac{19}{25}$ $\cdot$ Xúc xắc: $n(\Omega) = 36$, $n(A) = 10$, $P(A) = \frac{5}{18}$.

---

<a id="phan-4"></a>
## Phần 4. Đặc tả Kiến trúc & Triển khai Lõi (Dành cho Maintainer)

<a id="muc-4-1"></a>
### 4.1. Kiến trúc 7 lớp (7-Layer DAG) & Động cơ Số học `BigInt`/`BigRat`

Phụ thuộc luôn đi một chiều từ trên xuống; lõi tính toán `src/` (L0–L5) hoàn toàn sạch chuỗi tiếng Việt và sạch mã PGF/TikZ.

| Tầng | Trách nhiệm cốt lõi | Phụ thuộc |
| :--- | :--- | :--- |
| **L0 · Kernel** | Số nguyên lớn `BigInt` (cơ số $10^4$), GCD Euclid lớn, phân số `BigRat` (`p/q`), rút gọn căn thức bậc hai `Surd`, thẻ `na` | TeX, `expl3` |
| **L1 · Parser** | Dual-entry `l3keys` dispatcher, phân tích cây lồng nhau `A/p -> {...}`, biểu thức nhị thức, biểu thức logic biến cố, cú pháp xác suất `%`/thập phân/`auto` | L0 |
| **L2 · Object Store** | Sổ đăng ký ID toàn cục (`prop` $\to$ handle), lưu trữ bất biến và bộ đệm lazy theo nhóm thuộc tính | L0 |
| **L3 · Data Services** | Động cơ khai triển Newton, bộ dàn trang cây 2D chống chồng chữ (`TreeLayout`), bộ tính mô-men ($E, V, \sigma$, CDF) | L0, L2 |
| **L4 · Solver Engines** | 6 bộ giải độc lập: `Combinatorics`, `EventsVenn`, `TreeAndBayes`, `ContingencyTable`, `DiscreteDistributions`, `ExamVerifier` | L0, L2, L3 |
| **L5 · Data Contract** | Kiểm tra kiểu, truy vấn Dot-Notation (`schema_version=2`), xuất bản ghi thuần túy không chứa mã trình bày | L2, L3, L4 |
| **L6 · Frontend & Drivers** | 38 lệnh LaTeX2e `\Prob...`, driver bảng/lời giải tiếng Việt, khảo thí THPT 2025+, driver TikZ & Beamer overlay | L1, L5 |

* **Động cơ `BigInt` / `BigRat`:** Biểu diễn số nguyên lớn bằng danh sách khối 4 chữ số thập phân (cơ số $B = 10^4$, nên tích hai khối cộng nhớ tối đa $10^8 \ll 2^{31}-1$, tuyệt đối an toàn trong `\int_eval:n` trên cả `pdfLaTeX`, `XeLaTeX` và `LuaLaTeX`; tự động ủy quyền cho Lua `BigInt` khi phát hiện `LuaLaTeX` để tăng tốc). Phân số `p/q` luôn chuẩn hóa $q > 0, \gcd(|p|, q) = 1$; chuyển thập phân hữu hạn và phần trăm sang phân số chính xác trước khi tính.
* **Rút gọn căn thức cho độ lệch chuẩn $\sigma(X)$:** Với $V(X) = \frac{p}{q}$ tối giản, phân tích thừa số chính phương lớn nhất của $p \cdot q$ (trong giới hạn nguyên tiêu chuẩn) để xuất $\sigma(X) = \frac{a\sqrt{b}}{c}$ khi chọn `fmt = surd`.

---

<a id="muc-4-2"></a>
### 4.2. Cấu trúc Dữ liệu Nội bộ, Thuật toán Cốt lõi & Schema Lời giải

* **Giải hệ Ven (`EventsVenn`):** 2 biến cố tương ứng $4$ ẩn nguyên tử $(p_{00}, p_{01}, p_{10}, p_{11})$ thỏa tổng bằng $1$; 3 biến cố tương ứng $8$ ẩn nguyên tử. Mỗi khóa đầu vào sinh 1 phương trình tuyến tính trên $\mathbb{Q}$ (riêng điều kiện $P(A \mid B) = r$ tuyến tính hóa thành $P(A \cap B) - r P(B) = 0$). Giải bằng khử Gauss chính xác trên `BigRat`; kiểm tra mọi ẩn nguyên tử thuộc $[0, 1]$, nếu vô nghiệm hoặc âm thì báo lỗi trước khi ghi sổ đăng ký.
* **Cây Đa tầng (`TreeAndBayes`):** Lưu cây dưới dạng danh sách nút có `parent`, `depth`, `edge_prob` (`BigRat`), `joint_prob` (`BigRat`). `Core.TreeLayout` gán tọa độ lá cách đều theo `sibling-sep`, sau đó tính tọa độ nút cha bằng trung bình cộng tọa độ con để cây cân đối tuyệt đối ở mọi độ sâu $d \ge 2$.
* **Cây Bayes Đảo ngược (`invert-into`):** Gom nhóm xác suất đồng thời tại các lá theo sự kiện `evidence` ($E$ và $\overline{E}$), chuẩn hóa lại phân nhánh tầng 2 thành $P(H_i \mid E)$ và $P(H_i \mid \overline{E})$, đăng ký thành đối tượng `tree` chuẩn để dùng ngay với `\ProbTikzDrawTree`.
* **Mô hình Hộp bi (`Urn`):** Tự động sinh tổ hợp đếm cho từng cấu hình $(k_1, \dots, k_r)$ thỏa $\sum k_i = \text{draw}$ và bộ lọc `event`: nhân $C_{n_i}^{k_i}$ (không hoàn lại) hoặc hệ số đa thức nhân lũy thừa $n_i^{k_i}$ (có hoàn lại).
* **Schema Dữ liệu Trình bày:** Mọi bản ghi lời giải Bayes (`formula_sym`, `formula_num`), lời giải tìm số hạng Newton (`general_term`, `power_eq`, `found_k`), và câu hỏi Đúng/Sai (`item.<i>.{level, template, params, answer}`) đều lưu dạng dữ liệu cấu trúc thuần ở L5; tầng L6 mới ghép câu văn tiếng Việt.

---

<a id="muc-4-3"></a>
### 4.3. Bảng Ánh xạ Đầy đủ 38 Lệnh Người dùng $\leftrightarrow$ Hàm Lõi `expl3`

| Nhóm | Lệnh Công khai (`LaTeX2e`) | Entry Point Lõi (`expl3`) | Module Nguồn |
| :--- | :--- | :--- | :--- |
| **1. Tổ hợp** | `\ProbCount` | `\fastprob_comb_count:nn` | `fastprob-comb.sty` |
| | `\ProbNewton` | `\fastprob_newton_run:nn` | `fastprob-newton.sty` |
| | `\ProbIncExc` | `\fastprob_incexc_run:nn` | `fastprob-comb.sty` |
| | `\ProbClassical` | `\fastprob_classical_run:nn` | `fastprob-comb.sty` |
| | `\ProbUrn` | `\fastprob_urn_run:nn` | `fastprob-urn.sty` |
| **2. Biến cố** | `\ProbEvents` | `\fastprob_events_new:nn` | `fastprob-events.sty` |
| | `\ProbEventQuery` | `\fastprob_events_query:nn` | `fastprob-events.sty` |
| **3. Cây &** | `\ProbTree` | `\fastprob_tree_new:nn` | `fastprob-tree.sty` |
| **Bayes** | `\ProbTotalProb` | `\fastprob_tree_total_prob:nn` | `fastprob-tree.sty` |
| | `\ProbBayes` | `\fastprob_tree_bayes:nn` | `fastprob-tree.sty` |
| **4. Bảng chéo** | `\ProbTable` | `\fastprob_table_new:nn` | `fastprob-contingency.sty` |
| | `\ProbTableToTree` | `\fastprob_table_to_tree:nn` | `fastprob-contingency.sty` |
| **5. BNN &** | `\ProbRV` | `\fastprob_rv_new:nn` | `fastprob-rv.sty` |
| **Phân bố** | `\ProbBinomial` | `\fastprob_rv_binomial:nn` | `fastprob-rv.sty` |
| | `\ProbHypergeom` | `\fastprob_rv_hypergeom:nn` | `fastprob-rv.sty` |
| | `\ProbGeometric` | `\fastprob_rv_geometric:nn` | `fastprob-rv.sty` |
| | `\ProbPoisson` | `\fastprob_rv_poisson:nn` | `fastprob-rv.sty` |
| | `\ProbRVTransform` | `\fastprob_rv_transform:nn` | `fastprob-rv.sty` |
| **6. Truy xuất** | `\ProbVal` | `\fastprob_query_value:n` | `fastprob-access.sty` |
| | `\ProbPrint` | `\fastprob_query_print:nn` | `fastprob-access.sty` |
| | `\ProbGet` | `\fastprob_query_get:nn` | `fastprob-access.sty` |
| **7. Sư phạm** | `\ProbPrintNewton` | `\fastprob_print_newton:nn` | `fastprob-table-driver.sty` |
| **& Khảo thí** | `\ProbPrintTreeTable` | `\fastprob_print_tree_table:nn` | `fastprob-table-driver.sty` |
| | `\ProbExplainBayes` | `\fastprob_explain_bayes:nn` | `fastprob-table-driver.sty` |
| | `\ProbPrintTable` | `\fastprob_print_contingency:nn` | `fastprob-table-driver.sty` |
| | `\ProbPrintRVTable` | `\fastprob_print_rv_table:nn` | `fastprob-table-driver.sty` |
| | `\ProbBuildTrueFalse` | `\fastprob_exam_build_tf:nn` | `fastprob-exam.sty` |
| | `\ProbPrintTrueFalseItems` | `\fastprob_exam_print_tf:nn` | `fastprob-exam.sty` |
| | `\ProbFormatShortAnswer` | `\fastprob_exam_short_answer:nn` | `fastprob-exam.sty` |
| **8. Đồ họa** | `\ProbTikzSet` | `\fastprob_tikz_set:n` | `fastprob-tikz-driver.sty` |
| **TikZ** | `\ProbTikzDefineStyle` | `\fastprob_tikz_style_define:nn` | `fastprob-tikz-driver.sty` |
| | `\ProbTikzDrawTree` | `\fastprob_tikz_draw_tree:nn` | `fastprob-tikz-driver.sty` |
| | `\ProbTikzDrawVenn` | `\fastprob_tikz_draw_venn:nn` | `fastprob-tikz-driver.sty` |
| | `\ProbTikzDrawDistribution` | `\fastprob_tikz_draw_dist:nn` | `fastprob-tikz-driver.sty` |
| | `\ProbTikzDrawCDF` | `\fastprob_tikz_draw_cdf:nn` | `fastprob-tikz-driver.sty` |
| | `\ProbTikzDrawSampleSpace` | `\fastprob_tikz_draw_space:nn` | `fastprob-tikz-driver.sty` |
| | `\ProbTikzDrawPascal` | `\fastprob_tikz_draw_pascal:nn` | `fastprob-tikz-driver.sty` |
| | `\ProbTikzExportCoords` | `\fastprob_tikz_export_coords:nn` | `fastprob-tikz-driver.sty` |

---

<a id="muc-4-4"></a>
### 4.4. Lộ trình Triển khai 5 Pha, Tiêu chí Nghiệm thu & Chuyển đổi từ v1.0

| Pha | Hạng mục triển khai | Điều kiện nghiệm thu bắt buộc (Definition of Done) |
| :--- | :--- | :--- |
| **Pha 1 · Lõi BigInt/BigRat & Tổ hợp** | Kernel `BigInt` cơ số $10^4$, `BigRat`, `Surd`, Dual-Entry Parser, Registry, Nhóm 1 (`Count`, `Newton`, `IncExc`, `Classical`, `Urn`) & Bộ ba truy xuất. | Kiểm chứng $C_{52}^5 = 2\,598\,960$, $50!$, $D_6 = 265$, tìm số hạng không chứa $x$ trong $(2x - 3/x^2)^6$ ($2160$), mô hình hộp bi $H(10,6,3)$ đạt $0$ lỗi tràn số trên cả 3 engine TeX. |
| **Pha 2 · Biến cố, Cây Bayes & Bảng chéo** | Nhóm 2 (`Events`, `EventQuery`), Nhóm 3 (`Tree`, `TotalProb`, `Bayes` + cây đảo ngược), Nhóm 4 (`Table`, `TableToTree`). | Hệ Ven 2–3 tập giải đúng mọi cấu hình hợp lệ và từ chối dữ liệu mâu thuẫn; cây 2–3 tầng tự bù `auto`; xác minh $P(B)=\frac{343}{5000}$ và $P(A\mid B)=\frac{2}{7}$ tại Kịch bản 1. |
| **Pha 3 · BNN & 5 Phân bố Kinh điển** | Nhóm 5 (`RV`, `Binomial`, `Hypergeom`, `Geometric`, `Poisson`, `RVTransform`). | Kiểm chứng giải ô `auto`, đối chiếu $E(X), V(X), \sigma(X)$ giữa định nghĩa tổng trực tiếp và công thức giải tích cho $B(n,p)$ và $H(N,K,n)$, kiểm tra $E(aX+b), V(aX+b)$ và tích chập $X + Y$. |
| **Pha 4 · Sư phạm & Khảo thí THPT 2025+** | Nhóm 7 (5 lệnh in bảng/lời giải SGK + 3 lệnh khảo thí THPT 2025+). | Bản `student` không lộ đáp án/mức độ; `ShortAnswer` chặn chính xác chuỗi $> 4$ ô và chuẩn hóa `-0` $\to$ `0`; lời giải Bayes & Newton khớp văn phong SGK GDPT 2018. |
| **Pha 5 · Đồ họa TikZ & Theme 3 Tầng** | Nhóm 8 (9 lệnh TikZ, 5 Preset Theme, Smart Context, Beamer overlay) & Kiểm thử hồi quy đa engine (`LuaLaTeX`, `XeLaTeX`, `pdfLaTeX`). | Biên dịch $0$ lỗi 100% 4 Kịch bản Phần 3; nhãn nhánh cây không chồng chữ; biểu đồ Ven tô đúng mọi biểu thức logic; CDF vẽ đúng chấm đặc/rỗng; `exam-bw` dùng họa tiết sắc nét khi in đen trắng. |

**Ghi chú chuyển đổi từ bản nháp v1.0:** Thống nhất toàn bộ lệnh sang chuẩn 100% Targeted/Pure Key-Value (xóa bỏ đối số vị trí nhiều ngoặc nhọn và ngoặc vuông treo cuối `[\macro]`); hợp nhất `\ProbNewTree` + `\ProbAnalyzeTree` thành một ID duy nhất `\ProbTree` (tương tự cho `\ProbTable` và `\ProbRV`); thay thế họ getter riêng lẻ bằng Bộ ba Dot-Notation (`\ProbVal`, `\ProbPrint`, `\ProbGet`); bổ sung đầy đủ mô hình Hộp bi, Phân bố Siêu bội/Hình học/Poisson, Đại số Biến cố & Biểu đồ Ven, Khảo thí THPT 2025+ và Theme Engine 3 tầng độc lập (gỡ bỏ hoàn toàn phụ thuộc vào `cornellnote`).