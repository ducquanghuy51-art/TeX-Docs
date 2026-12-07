# `fastSeq` (v2.0) — Đặc Tả API & Cẩm Nang Toàn Diện Dãy Số, Giới Hạn, Quy Nạp & Toán Tài Chính LaTeX

> **Thẻ Tóm Tắt Nhanh (Executive Card)** · Phiên bản đặc tả: `v2.0 (Master Specification)` · `schema_version = 2` · `20/11/2026`
>
> * **Định danh gói:** `fastseq` (Lõi số học `BigInt`/`BigRat` chống tràn + lũy thừa nhị phân + tài chính chuẩn tiền tệ thuần `expl3`) $\cdot$ tự động tích hợp `fastseq-table-driver` (bảng số hạng, lịch trả nợ ngân hàng, lời giải quy nạp/giới hạn/tài chính, khảo thí 2025+) và `fastseq-tikz-driver` (Đồ thị rời rạc $(n, u_n)$, Dải hội tụ $\varepsilon$, Biểu đồ mạng nhện Cobweb, Sơ đồ dòng tiền, Biểu đồ cột chồng gốc/lãi & Theme Engine 3 tầng độc lập).
> * **Phạm vi bao phủ (36 lệnh chuẩn hóa):** Trọn vẹn **Quy nạp Toán học** (Chuyên đề 10.1), **Dãy số, Cấp số cộng, Cấp số nhân, Dãy truy hồi & Giới hạn dãy số** (Toán 11 GDPT 2018 & Chuyên Toán), **Ứng dụng Toán học trong Tài chính** (Chuyên đề 12.3: Lãi đơn, Lãi kép rời rạc & liên tục, Lạm phát, Gửi góp, Vay trả góp đều/gốc đều, Rút tiền định kỳ, So sánh phương án), và **Khảo thí Quốc gia THPT 2025+** (Phần II Đúng/Sai & Phần III Trả lời ngắn $\le 4$ ô).
> * **Triết lý thiết kế:** **100% Targeted/Pure Key-Value (`kebab-case`)** $\cdot$ **Một ID đối tượng bất biến (Lazy Auto-Analyze)** $\cdot$ **Truy xuất Dot-Notation** $\cdot$ **Độc lập hoàn toàn (Zero External Package Dependency)**.

**Ví dụ 6 dòng chạy trọn vẹn từ khai báo dãy số đến khảo sát giới hạn, vẽ đồ thị dải $\varepsilon$ và xuất lời giải:**

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastseq}
\begin{document}
\SeqFormula{A}[var=n, expr={(3*n - 2)/(n + 1)}]
\SeqLimit{A}[epsilon=0.4, into=limA]
\SeqTikzPlot{A}[theme=modern-color, count=10, limit=limA, show-epsilon-band=true]
\SeqExplainLimit{limA}[style=textbook]
\end{document}
```

---

## MỤC LỤC ĐIỀU HƯỚNG 2 CẤP

- [Phần 1. Khởi động trong 60 giây & Bản đồ Toàn cảnh](#phan-1)
  - [1.1. Quy tắc cú pháp, Định danh & Hợp đồng lỗi](#muc-1-1)
  - [1.2. Sơ đồ luồng làm việc thống nhất](#muc-1-2)
  - [1.3. Chọn nhanh lệnh theo 14 tình huống sư phạm & đề thi](#muc-1-3)
  - [1.4. Master Cheat Sheet — Bảng tra cứu toàn bộ 36 lệnh](#muc-1-4)
- [Phần 2. Từ điển API Người dùng Toàn diện (6 Nhóm chức năng)](#phan-2)
  - [2.1. Nhóm 1 — Cấp số cộng, Cấp số nhân, Số tuần hoàn & Tổng dãy (5 lệnh)](#nhom-1)
  - [2.2. Nhóm 2 — Dãy số Tổng quát, Truy hồi, Giới hạn & Quy nạp Toán học (4 lệnh)](#nhom-2)
  - [2.3. Nhóm 3 — Toán Tài chính Ứng dụng — Chuyên đề 12.3 (6 lệnh)](#nhom-3)
  - [2.4. Nhóm 4 — Truy xuất Thuộc tính Dot-Notation & Lược đồ Dữ liệu (3 lệnh)](#nhom-4)
  - [2.5. Nhóm 5 — Trình bày Sư phạm SGK, Lịch trả nợ & Khảo thí THPT 2025+ (9 lệnh)](#nhom-5)
  - [2.6. Nhóm 6 — Động cơ Đồ họa TikZ Độc lập & Theme Engine 3 Tầng (9 lệnh)](#nhom-6)
- [Phần 3. Bộ 4 Kịch bản Thực chiến Hoàn chỉnh (Có Bảng Đối chiếu Kết quả)](#phan-3)
  - [3.1. Kịch bản 1 — Khảo sát Dãy số, Giới hạn dải $\varepsilon$ & Khảo thí THPT 2025+](#mwe-1)
  - [3.2. Kịch bản 2 — Cấp số cộng/nhân, Đổi số tuần hoàn, Truy hồi & Biểu đồ Cobweb](#mwe-2)
  - [3.3. Kịch bản 3 — Vay trả góp 120 triệu: So sánh Trả đều vs Gốc đều & Lịch trả nợ](#mwe-3)
  - [3.4. Kịch bản 4 — Lãi kép & Lạm phát, Bài toán ngược tìm số tháng $N$ & Quy nạp 10.1](#mwe-4)
- [Phần 4. Đặc tả Kiến trúc & Triển khai Lõi (Dành cho Maintainer)](#phan-4)
  - [4.1. Kiến trúc 7 lớp (7-Layer DAG) & Động cơ Số học `BigRat` / Tiền tệ](#muc-4-1)
  - [4.2. Cấu trúc Dữ liệu Nội bộ, Giải Truy hồi & Thuật toán Tài chính Ngược](#muc-4-2)
  - [4.3. Bảng Ánh xạ Đầy đủ 36 Lệnh Người dùng $\leftrightarrow$ Hàm Lõi `expl3`](#muc-4-3)
  - [4.4. Lộ trình Triển khai 5 Pha, Tiêu chí Nghiệm thu & Chuyển đổi từ v1.0](#muc-4-4)

---

<a id="phan-1"></a>
## Phần 1. Khởi động trong 60 giây & Bản đồ Toàn cảnh

<a id="muc-1-1"></a>
### 1.1. Quy tắc cú pháp, Định danh & Hợp đồng lỗi

1. **Một chuẩn cú pháp duy nhất (Dual-Entry Key-Value, 100% `kebab-case`):**
   - Mọi lệnh thao tác đối tượng đều hỗ trợ song song hai dạng tương đương 100%:
     - *Targeted Key-Value (khuyên dùng):* `\SeqCmd{<id>}[ key-1 = val-1, key-2 = val-2 ]` (và `\FinCmd{<id>}[ ... ]` cho phân hệ Tài chính).
     - *Pure Key-Value:* `\SeqCmd[ id = <id>, key-1 = val-1, key-2 = val-2 ]`.
   - Với lệnh truy xuất (`\SeqVal`, `\SeqPrint`, `\SeqGet`), đối tượng đích là đường dẫn `{id.prop}` hoặc `[id=id.prop]` — dùng chung thống nhất cho cả đối tượng dãy số (`\Seq*`) lẫn đối tượng tài chính (`\Fin*`).
   - Có thể bỏ hoàn toàn ngoặc vuông `[...]` khi dùng mọi giá trị mặc định. Danh sách có dấu phẩy phải bọc trong `{...}`. Xóa bỏ hoàn toàn đối số vị trí nhiều ngoặc nhọn `{...}{...}` và ngoặc vuông treo cuối `[\macro]`.

2. **Một ID đối tượng bất biến & Phân tích lười (Single Object ID & Lazy Cache):**
   - Khai báo dãy số hoặc phương án tài chính **một lần duy nhất** (`\SeqAP{csc1}`, `\SeqFormula{dayA}`, `\FinLoan{vay1}`). Không còn bước trung gian bắt buộc gọi `\SeqAnalyze{dayA}{kqDayA}` tạo thêm ID phụ mới được in hay vẽ.
   - Mọi đại lượng nền (số hạng $u_n$, tổng riêng phần $S_n$, công thức tổng quát, tính đơn điệu, bị chặn, giới hạn, tiền trả định kỳ, tổng lãi, lịch trả nợ) được tính theo nhu cầu và lưu đệm ngay trong đối tượng gốc.
   - Các truy vấn/so sánh phái sinh (tìm chỉ số ngược, tìm mốc $N_0(\varepsilon)$, so sánh 2 phương án tài chính, sinh câu Đúng/Sai) nhận trực tiếp ID gốc và ghi kết quả mới qua khóa bắt buộc `into = <res-id>`.

3. **Số học Chính xác `BigRat`, Chuẩn Tiền tệ & Hợp đồng Lỗi:**
   - **Zero Overflow (`BigInt` / `BigRat`):** Mọi số hạng và tổng $S_n$ của cấp số cộng, cấp số nhân (kể cả $2^{64} - 1$), dãy truy hồi và tổng vô hạn đều tính trên phân số hữu tỉ tối giản độ dài tùy ý (`p/q`, $q > 0, \gcd(|p|, q) = 1$) kết hợp lũy thừa nhị phân $O(\log n)$.
   - **Tài chính chính xác từng kỳ:** Hỗ trợ nhập lãi suất dạng phần trăm (`6.8%`, `0.75%`), phân số hoặc thập phân; tự động quy đổi lãi suất theo kỳ ghép lãi (`yearly`/`semiannual`/`quarterly`/`monthly`/`continuous`); hỗ trợ tùy chọn làm tròn tiền tệ chuẩn Việt Nam (`120.000.000` VNĐ) với kỳ cuối tự điều chỉnh chênh lệch làm tròn để dư nợ cuối kỳ bằng đúng `0`.
   - **Fail-Before-Commit:** ID tuân theo `[A-Za-z][A-Za-z0-9_-]*`, dùng chung một sổ đăng ký toàn phiên. Trùng ID, khóa lạ, thiếu khóa bắt buộc, dữ kiện tài chính âm/vô nghiệm đều báo lỗi và **dừng trước khi ghi sổ đăng ký**. Kết luận toán học hợp lệ như CSN không hội tụ (`divergent`), không tồn tại chỉ số nguyên $n$ (`not-found`), hay dãy không đơn điệu (`non-monotone`) là dữ liệu hợp lệ lưu kèm mã `status`.

---

<a id="muc-1-2"></a>
### 1.2. Sơ đồ luồng làm việc thống nhất

```mermaid
flowchart LR
    Init["1. KHỞI TẠO ĐỐI TƯỢNG<br/>Cấp số: \SeqAP, \SeqGP, \SeqRepeatDecimal<br/>Dãy & Quy nạp: \SeqFormula, \SeqRecurrence, \SeqInduction<br/>Tài chính 12.3: \FinSimple, \FinCompound,<br/>\FinSavings, \FinLoan, \FinAnnuity"] --> Cache["2. LƯU ĐỆM LƯỜI & PHÁI SINH<br/>BigRat / Lũy thừa nhanh / Lịch trả nợ<br/>\SeqFindIndex, \SeqSum, \SeqLimit<br/>\FinCompare"]
    Cache --> Out1["3. TRUY XUẤT, SƯ PHẠM & ĐỀ THI<br/>\SeqVal, \SeqPrint, \SeqGet<br/>Bảng số hạng, Lịch trả nợ, Lời giải SGK<br/>Quy nạp 3 bước & Khảo thí THPT 2025+"]
    Init --> Out2["4. ĐỒ HỌA TIKZ & THEME 3 TẦNG<br/>Đồ thị rời rạc (n, u_n) & Dải epsilon<br/>Biểu đồ mạng nhện Cobweb, Cột S_n<br/>Trục dòng tiền & Cột chồng Gốc/Lãi"]
    Cache --> Out2
```

---

<a id="muc-1-3"></a>
### 1.3. Chọn nhanh lệnh theo 14 tình huống sư phạm & đề thi

| # | Nhu cầu thực tế của Giáo viên khi soạn giáo án / đề thi | Tổ hợp Lệnh Khuyên Dùng | Nhóm |
|---:|---|---|---|
| 1 | Giải bài toán Cấp số cộng / Cấp số nhân từ $(u_1, d/q)$ hoặc từ hệ 2 dữ kiện $(u_k, u_m, S_p)$ | `\SeqAP{c1}[given={u_3=7, u_8=22}]` $\to$ `\SeqExplainProgression{c1}` | 1 & 5 |
| 2 | Đổi số thập phân vô hạn tuần hoàn (như $0,(36)$, $2,1(45)$) sang phân số bằng CSN lùi vô hạn | `\SeqRepeatDecimal{r1}[value={0,(36)}]` $\to$ `\SeqExplainProgression{r1}` | 1 & 5 |
| 3 | Tìm chỉ số $n$ ngược sao cho $u_n = M$, $u_n > M$, $S_n = M$ hoặc $S_n \ge M$ | `\SeqFindIndex{c1}[cond={S_n >= 100}, into=idx1]` | 1 |
| 4 | Tính chính xác tổng dãy hữu hạn $\sum_{k=a}^b u_k$ hoặc tổng lũy thừa $\sum k^2, \sum k^3$ | `\SeqSum{s1}[expr={k^2 + 2*k}, from=1, to=20]` | 1 |
| 5 | Khảo sát dãy phân thức/căn thức $u_n = f(n)$: đơn điệu, bị chặn, giới hạn & tìm mốc $N_0(\varepsilon)$ | `\SeqFormula{A}[expr={(3*n-2)/(n+1)}]` $\to$ `\SeqLimit{A}[epsilon=0.4, into=limA]` | 2 |
| 6 | Giải dãy truy hồi bậc 1 ($pu_n+r$), bậc 2 (Fibonacci) hoặc phân tuyến tính & vẽ mạng nhện Cobweb | `\SeqRecurrence{R}[init={2}, expr={1/2*u_n + 3}]` $\to$ `\SeqTikzCobweb{R}` | 2 & 6 |
| 7 | Kiểm chứng & xuất lời giải mẫu **Quy nạp Toán học** 3 bước chuẩn Chuyên đề 10.1 | `\SeqInduction{ind1}[type=sum, lhs={k^2}, rhs={n*(n+1)*(2*n+1)/6}]` | 2 & 5 |
| 8 | Tính Lãi đơn, Lãi kép rời rạc/liên tục ($Pe^{rt}$) và giá trị sức mua thực tế sau lạm phát | `\FinCompound{tk1}[principal=100000000, rate=6%, years=5, inflation=3%]` | 3 |
| 9 | Giải bài toán Gửi tiết kiệm định kỳ (xuôi tìm $S_N$, ngược tìm mức gửi $M$ hay số tháng $N$) | `\FinSavings{sav1}[deposit=5000000, rate=0.5%, target=100000000]` | 3 |
| 10 | Lập bảng lịch trả nợ Vay trả góp đều (EMI) hoặc Gốc đều – Lãi giảm dần chuẩn Chuyên đề 12.3 | `\FinLoan{vay1}[principal=120000000, rate=0.75%, months=6]` $\to$ `\FinPrintSchedule{vay1}` | 3 & 5 |
| 11 | Giải bài toán Rút tiền định kỳ hàng tháng (quỹ học bổng / hưu trí) và giá trị hiện tại NPV | `\FinAnnuity{quy1}[principal=500000000, rate=0.6%, withdraw=6000000]` | 3 |
| 12 | So sánh 2 phương án vay (Trả đều vs Gốc đều) kèm biểu đồ trực quan tổng lãi và dư nợ | `\FinCompare{cmp}[first=vay1, second=vay2]` $\to$ `\FinTikzCompare{cmp}` | 3 & 6 |
| 13 | Vẽ đồ thị rời rạc $(n, u_n)$ có dải $\varepsilon$, sơ đồ trục dòng tiền hoặc cột chồng gốc/lãi | `\SeqTikzPlot`, `\FinTikzCashFlow`, `\FinTikzBreakdown` | 6 |
| 14 | Tự động sinh Câu Đúng/Sai 4 mức (Phần II) & Đáp án Trả lời ngắn $\le 4$ ô (Phần III THPT 2025+) | `\SeqBuildTrueFalse{vay1}[into=tf1]` $\to$ `\SeqFormatShortAnswer{sav1.periods}` | 5 |

---

<a id="muc-1-4"></a>
### 1.4. Master Cheat Sheet — Bảng tra cứu toàn bộ 36 lệnh

| Nhóm | Lệnh API | Cú pháp chuẩn hóa (Targeted Key-Value) | Công dụng tóm tắt |
| :--- | :--- | :--- | :--- |
| **1. Cấp số** | [`\SeqAP`](#cmd-seqap) | `\SeqAP{c}[u1=3, d=-2]` \| `[given={u_3=7, u_8=22}]` | Khai báo & giải Cấp số cộng (từ $u_1, d$ hoặc hệ 2 điều kiện). |
| **& Tổng** | [`\SeqGP`](#cmd-seqgp) | `\SeqGP{g}[u1=4, q=1/3]` \| `[given={u_2=6, u_5=48}]` | Khai báo & giải Cấp số nhân (tự tính tổng lùi vô hạn khi $\lvert q\rvert < 1$). |
| *(5 lệnh)* | [`\SeqRepeatDecimal`](#cmd-seqrepeatdecimal) | `\SeqRepeatDecimal{r}[value={0,(36)}]` | Đổi số thập phân vô hạn tuần hoàn ra phân số tối giản qua CSN lùi vô hạn. |
| | [`\SeqFindIndex`](#cmd-seqfindindex) | `\SeqFindIndex{c}[cond={u_n = 100} \| {S_n >= 500}, into=idx]` | Bài toán ngược: tìm chính xác chỉ số nguyên $n$ thỏa điều kiện $u_n$ hoặc $S_n$. |
| | [`\SeqSum`](#cmd-seqsum) | `\SeqSum{s}[of=c \| expr={k^2}, from=1, to=20]` | Tính tổng hữu hạn chính xác $\sum_{k=a}^b u_k$ (hỗ trợ sai phân / lũy thừa). |
| **2. Dãy số,** | [`\SeqFormula`](#cmd-seqformula) | `\SeqFormula{A}[var=n, expr={(3*n-2)/(n+1)}]` | Khai báo dãy tổng quát $u_n = f(n)$ (tự khảo sát đơn điệu, bị chặn, giới hạn). |
| **Truy hồi** | [`\SeqRecurrence`](#cmd-seqrecurrence) | `\SeqRecurrence{R}[init={2}, expr={1/2*u_n + 3}]` | Dãy truy hồi bậc 1, bậc 2 (Fibonacci) & phân tuyến tính (tự tìm công thức kín). |
| **& Quy nạp** | [`\SeqLimit`](#cmd-seqlimit) | `\SeqLimit{A}[epsilon=0.4, into=lim]` | Phân tích giới hạn $\lim u_n$ và tìm chỉ số $N_0(\varepsilon)$ thỏa $\lvert u_n - L\rvert < \varepsilon$. |
| *(4 lệnh)* | [`\SeqInduction`](#cmd-seqinduction) | `\SeqInduction{ind}[type=sum \| div \| ineq, ...]` | Kiểm chứng & dựng khung chứng minh **Quy nạp toán học** (Chuyên đề 10.1). |
| **3. Toán** | [`\FinSimple`](#cmd-finsimple) | `\FinSimple{f}[principal=1e8, rate=6%, years=3]` | Bài toán Lãi đơn (xuôi tìm $A$, ngược tìm $P, r, t$). |
| **Tài chính** | [`\FinCompound`](#cmd-fincompound) | `\FinCompound{f}[principal=..., rate=6%, years=5, inflation=3%]` | Lãi kép rời rạc & liên tục ($Pe^{rt}$), sức mua thực tế & tìm ngược $P, r, N$. |
| **CĐ 12.3** | [`\FinSavings`](#cmd-finsavings) | `\FinSavings{f}[deposit=5e6, rate=0.5%, months=36, timing=begin]` | Gửi góp định kỳ đầu/cuối kỳ (hỗ trợ tìm ngược mức gửi $M$ hoặc số kỳ $N$). |
| *(6 lệnh)* | [`\FinLoan`](#cmd-finloan) | `\FinLoan{f}[principal=1.2e8, rate=0.75%, months=6, method=...]` | Vay trả góp đều (EMI) hoặc gốc đều – lãi giảm dần kèm lịch trả nợ chi tiết. |
| | [`\FinAnnuity`](#cmd-finannuity) | `\FinAnnuity{f}[principal=5e8, rate=0.6%, withdraw=6e6]` | Rút tiền định kỳ (quỹ hưu trí / học bổng), tính số kỳ cạn quỹ & hiện giá NPV. |
| | [`\FinCompare`](#cmd-fincompare) | `\FinCompare{cmp}[first=f1, second=f2]` | Đối chiếu chênh lệch tổng lãi, tiền trả kỳ đầu/cuối giữa 2 phương án tài chính. |
| **4. Truy xuất** | [`\SeqVal`](#cmd-seqval) | `\SeqVal{id.prop}` | Đọc giá trị thô (Fully Expandable trong `\edef`, `\fpeval`, TikZ). |
| *(3 lệnh)* | [`\SeqPrint`](#cmd-seqprint) | `\SeqPrint{id.prop}[fmt=auto \| frac \| dec \| money \| percent]` | In giá trị định dạng toán học hoặc tiền tệ chuẩn Việt Nam (`120.000.000`). |
| | [`\SeqGet`](#cmd-seqget) | `\SeqGet{id.prop}[into=\macro]` | Gán bản sao giá trị thô vào macro cục bộ để tái sử dụng. |
| **5. Sư phạm** | [`\SeqPrintTermsTable`](#cmd-seqprinttermstable) | `\SeqPrintTermsTable{A}[from=1, to=8, show-sum=true]` | In bảng giá trị $(n, u_n, S_n)$ chuẩn SGK Toán 11. |
| **& Khảo thí** | [`\SeqExplainProgression`](#cmd-seqexplainprogression) | `\SeqExplainProgression{c \| r}[style=textbook \| compact]` | Xuất lời giải tự luận CSC/CSN, tìm chỉ số $n$ và đổi số thập phân tuần hoàn. |
| *(9 lệnh)* | [`\SeqExplainLimit`](#cmd-seqexplainlimit) | `\SeqExplainLimit{A \| lim}[style=textbook \| compact]` | Xuất lời giải khảo sát tính đơn điệu, bị chặn, giới hạn và mốc $N_0(\varepsilon)$. |
| | [`\SeqPrintInduction`](#cmd-seqprintinduction) | `\SeqPrintInduction{ind}[style=textbook \| compact]` | In đầy đủ 3 bước chứng minh Quy nạp toán học chuẩn Chuyên đề 10.1. |
| | [`\FinPrintSchedule`](#cmd-finprintschedule) | `\FinPrintSchedule{f}[rows=all \| head-tail:4,2, page-breaks=false]` | Dựng bảng lịch trả nợ / tích lũy từng kỳ chuẩn Chuyên đề 12.3. |
| | [`\FinExplainPlan`](#cmd-finexplainplan) | `\FinExplainPlan{f \| cmp}[style=textbook \| compact]` | Xuất lời giải tự luận tài chính kèm công thức gốc, thế số & lạm phát. |
| | [`\SeqBuildTrueFalse`](#cmd-seqbuildtruefalse) | `\SeqBuildTrueFalse{src}[seed=0, into=tf]` | Sinh 4 mệnh đề Đúng/Sai THPT 2025+ (`NB`, `TH`, `VD`, `VDC`) có kiểm chứng. |
| | [`\SeqPrintTrueFalseItems`](#cmd-seqprinttruefalseitems) | `\SeqPrintTrueFalseItems{tf}[mode=student \| key \| solution]` | In 4 ý a)–d) cho bản đề học sinh, bảng đáp án hoặc bản lời giải giáo viên. |
| | [`\SeqFormatShortAnswer`](#cmd-seqformatshortanswer) | `\SeqFormatShortAnswer{id.prop}[unit-scale=1e6, decimals=1]` | Chuẩn hóa đáp án số vào tối đa 4 ô ký tự (hỗ trợ quy đổi triệu/tỷ đồng). |
| **6. Đồ họa** | [`\SeqTikzSet`](#cmd-seqtikzset) | `\SeqTikzSet[theme=sgk-vietnam, width=7.5cm, ...]` | Đặt chủ đề và ghi đè style TikZ cho phạm vi nhóm TeX hiện hành. |
| **TikZ** | [`\SeqTikzDefineStyle`](#cmd-seqtikzdefinestyle) | `\SeqTikzDefineStyle{Name}[preset=exam-bw, ...]` | Đăng ký kiểu vẽ cá nhân có tên dựa trên Theme Engine 3 tầng. |
| *(9 lệnh)* | [`\SeqTikzPlot`](#cmd-seqtikzplot) | `\SeqTikzPlot{A}[count=12, limit=lim, show-epsilon-band=true]` | Vẽ đồ thị điểm rời rạc $(n, u_n)$, đường giới hạn $y=L$ & dải băng $\varepsilon$. |
| | [`\SeqTikzCobweb`](#cmd-seqtikzcobweb) | `\SeqTikzCobweb{R}[steps=6, range={0, 7}]` | Vẽ biểu đồ mạng nhện Cobweb cho dãy truy hồi $u_{n+1} = f(u_n)$ cắt $y = x$. |
| | [`\SeqTikzPartialSums`](#cmd-seqtikzpartialsums) | `\SeqTikzPartialSums{g}[count=8, show-infinite-line=true]` | Vẽ biểu đồ cột / bậc thang tổng riêng phần $S_n$ hội tụ về $S_\infty$. |
| | [`\FinTikzCashFlow`](#cmd-fintikzcashflow) | `\FinTikzCashFlow{f}[max-periods=6, width=9cm]` | Vẽ sơ đồ trục thời gian dòng tiền vào/ra qua các kỳ $0, 1, \dots, N$. |
| | [`\FinTikzBreakdown`](#cmd-fintikzbreakdown) | `\FinTikzBreakdown{vay}[show-balance-line=true]` | Vẽ biểu đồ cột chồng (Gốc trả + Lãi trả từng kỳ) kèm đường dư nợ giảm dần. |
| | [`\FinTikzCompare`](#cmd-fintikzcompare) | `\FinTikzCompare{cmp}[metric=balance \| cum-interest]` | Vẽ đồ thị so sánh 2 đường cong tài sản / dư nợ / lãi tích lũy từ `\FinCompare`. |
| | [`\SeqTikzExportCoords`](#cmd-seqtikzexportcoords) | `\SeqTikzExportCoords{id}[prefix=p]` | Xuất tọa độ $(n, u_n)$ hoặc điểm kỳ dòng tiền sang `\coordinate` TikZ thuần. |

---

<a id="phan-2"></a>
## Phần 2. Từ điển API Người dùng Toàn diện (6 Nhóm chức năng)

---

<a id="nhom-1"></a>
### 2.1. Nhóm 1 — Cấp số cộng, Cấp số nhân, Số tuần hoàn & Tổng dãy (5 lệnh)

<a id="cmd-seqap"></a>
#### 1. `\SeqAP` — Khai báo & Giải Cấp số cộng (Arithmetic Progression)
* **Mục đích:** Khởi tạo cấp số cộng từ $(u_1, d)$ trực tiếp hoặc tự động giải tìm $(u_1, d)$ từ hệ 2 phương trình tuyến tính theo $u_k$ và $S_m$, tính mọi $u_n$, $S_n$ chính xác trên `BigRat`.
* **Cú pháp chuẩn:**
  ```latex
  \SeqAP{<id>}[ u1 = <rat>, d = <rat> ]
  \SeqAP{<id>}[ given = { u_3 = 7, u_8 = 22 } ]
  \SeqAP{<id>}[ given = { u_3 + u_5 = 20, S_6 = 57 } ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID | Bắt buộc trong dạng khóa | Thay vị trí `{<id>}`. |
| `u1`, `d` | Số hữu tỉ `BigRat` | — | Số hạng đầu $u_1$ và công sai $d$. |
| `given` | Danh sách 2 đẳng thức | — | Tự động giải tìm $(u_1, d)$ từ 2 số hạng hoặc 2 tổ hợp tuyến tính của $u_k, S_m$. |
| `name` | Ký hiệu dãy | `u` | Tên chữ cái của dãy (vd `a` để in $a_n = 3n - 2$). |

* **Ví dụ ngắn:**
  ```latex
  \SeqAP{csc1}[given={u_3 = 7, u_8 = 22}]
  $u_1 = \SeqPrint{csc1.u1}$, $d = \SeqPrint{csc1.d}$, $u_n = \SeqPrint{csc1.formula}$, $S_{10} = \SeqPrint{csc1.sum.10}$.
  ```

---

<a id="cmd-seqgp"></a>
#### 2. `\SeqGP` — Khai báo & Giải Cấp số nhân (Geometric Progression)
* **Mục đích:** Khởi tạo cấp số nhân từ $(u_1, q)$ hoặc giải từ 2 dữ kiện $(u_k, u_m)$, tự động tính $u_n, S_n$ bằng lũy thừa nhị phân `BigRat` (chống tràn 32-bit) và tổng cấp số nhân lùi vô hạn $S = \frac{u_1}{1-q}$ khi $\lvert q\rvert < 1$.
* **Cú pháp chuẩn:**
  ```latex
  \SeqGP{<id>}[ u1 = <rat>, q = <rat> ]
  \SeqGP{<id>}[ given = { u_2 = 6, u_5 = 48 }, sign = positive | negative ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `u1`, `q` (công bội $q \neq 0$), `given` (2 dữ kiện xác định $u_1, q$), `sign` (`positive` | `negative` — chọn dấu của $q$ khi phương trình $q^{2k} = c$ có 2 nghiệm đối nhau), `name` (mặc định `u`).
* **Ví dụ ngắn:**
  ```latex
  \SeqGP{csn1}[u1=4, q=1/3]
  $u_5 = \SeqPrint{csn1.term.5}$, tổng vô hạn $S = \SeqPrint{csn1.infinite_sum}$.
  ```

---

<a id="cmd-seqrepeatdecimal"></a>
#### 3. `\SeqRepeatDecimal` — Đổi Số Thập phân Vô hạn Tuần hoàn sang Phân số
* **Mục đích:** Biểu diễn số thập phân vô hạn tuần hoàn (ví dụ `0,(36)` hoặc `2,1(45)`) dưới dạng tổng cấp số nhân lùi vô hạn, rút gọn chính xác thành phân số tối giản `BigRat` kèm từng bước biến đổi cho SGK Lớp 11.
* **Cú pháp chuẩn:** `\SeqRepeatDecimal{<id>}[ value = { 0,(36) } ]`
* **Bảng Tham số (`l3keys`):** `id`, `value` (chuỗi số có chu kỳ trong ngoặc tròn `(...)`, nhận cả dấu phẩy `,` và chấm `.`).
* **Ví dụ ngắn:**
  ```latex
  \SeqRepeatDecimal{rd1}[value={0,(36)}]
  $0,(36) = \SeqPrint{rd1.fraction}$ (với $u_1 = \SeqPrint{rd1.u1}, q = \SeqPrint{rd1.q}$).
  ```

---

<a id="cmd-seqfindindex"></a>
#### 4. `\SeqFindIndex` — Bài toán Ngược Tìm Chỉ số $n$
* **Mục đích:** Từ một dãy số hoặc cấp số đã khai báo, giải tìm chính xác chỉ số nguyên dương $n$ thỏa mãn đẳng thức hoặc bất đẳng thức theo $u_n$ hay $S_n$.
* **Cú pháp chuẩn:**
  ```latex
  \SeqFindIndex{<seq-id>}[ cond = { u_n = 298 } | { S_n >= 1000 }, max-n = 10000, into = <idx-id> ]
  ```
* **Bảng Tham số (`l3keys`):** `id` (ID dãy nguồn), `cond` (biểu thức so sánh `=`, `>`, `>=`, `<`, `<=` đối với `u_n` hoặc `S_n`), `max-n` (ngưỡng tìm kiếm cho dãy tổng quát/truy hồi, mặc định `10000`; CSC/CSN giải giải tích trực tiếp không cần quét), `into` (ID kết quả lưu `found`, `n`, `term_at_n`, `sum_at_n`).

---

<a id="cmd-seqsum"></a>
#### 5. `\SeqSum` — Tính Tổng Hữu hạn Chính xác $\sum_{k=a}^b u_k$
* **Mục đích:** Tính chính xác tổng một đoạn số hạng từ chỉ số `from` đến `to` của một dãy đã khai báo hoặc của một biểu thức tổng quát $f(k)$ trên `BigRat`.
* **Cú pháp chuẩn:**
  ```latex
  \SeqSum{<id>}[ of = <seq-id>, from = 5, to = 15 ]
  \SeqSum{<id>}[ var = k, expr = { 1/(k*(k+1)) }, from = 1, to = 99 ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `of` (ID dãy có sẵn) *hoặc* `expr` + `var` (mặc định `k`), `from` (cận dưới nguyên), `to` (cận trên nguyên).

---

<a id="nhom-2"></a>
### 2.2. Nhóm 2 — Dãy số Tổng quát, Truy hồi, Giới hạn & Quy nạp Toán học (4 lệnh)

<a id="cmd-seqformula"></a>
#### 1. `\SeqFormula` — Khai báo & Khảo sát Dãy số Cho bởi Công thức Tổng quát
* **Mục đích:** Khai báo dãy $u_n = f(n)$ (phân thức hữu tỉ, đa thức, căn thức, lũy thừa, đan dấu $(-1)^n$), tự động tính mọi số hạng, khảo sát tính đơn điệu, tính bị chặn và giới hạn $\lim_{n\to+\infty} u_n$.
* **Cú pháp chuẩn:**
  ```latex
  \SeqFormula{<id>}[ var = n, expr = { (3*n - 2)/(n + 1) }, start-index = 1 ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `expr` (biểu thức đại số/căn thức/lũy thừa theo `var`), `var` (mặc định `n`), `start-index` (chỉ số bắt đầu `1` hoặc `0`, mặc định `1`), `name` (mặc định `u`).

---

<a id="cmd-seqrecurrence"></a>
#### 2. `\SeqRecurrence` — Dãy Truy hồi (Bậc 1, Bậc 2, Phân tuyến tính) & Tự tìm Công thức Kín
* **Mục đích:** Khai báo dãy truy hồi tổng quát; tự động giải tìm **công thức số hạng tổng quát $u_n$** (closed form) cho truy hồi tuyến tính bậc 1 ($u_{n+1} = p u_n + r$), bậc 2 hệ số hằng ($u_{n+2} = p u_{n+1} + q u_n$ qua phương trình đặc trưng) và truy hồi phân tuyến tính ($u_{n+1} = \frac{au_n + b}{cu_n + d}$), đồng thời kiểm tra điểm bất động & giới hạn.
* **Cú pháp chuẩn:**
  ```latex
  % Bậc 1 tuyến tính: u_1 = 2, u_{n+1} = (1/2)*u_n + 3
  \SeqRecurrence{R1}[ init = {2}, expr = { (1/2)*u_n + 3 } ]
  % Bậc 2 (Fibonacci): u_1 = 1, u_2 = 1, u_{n+2} = u_{n+1} + u_n
  \SeqRecurrence{Fib}[ init = {1, 1}, expr = { u_{n+1} + u_n } ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `init` (danh sách giá trị đầu $\{u_1\}$ hoặc $\{u_1, u_2, \dots\}$), `expr` (biểu thức truy hồi dùng `u_n`, `u_{n+1}`, `n`), `closed-form` (Boolean, mặc định `true` — tự giải công thức tổng quát nếu thuộc lớp giải được), `name` (mặc định `u`).

---

<a id="cmd-seqlimit"></a>
#### 3. `\SeqLimit` — Phân tích Giới hạn Dãy số & Tìm Mốc $N_0(\varepsilon)$
* **Mục đích:** Tính chính xác $\lim_{n\to+\infty} u_n$ (hữu hạn $L$, $+\infty$, $-\infty$ hoặc phân kỳ `divergent`), lưu bước biến đổi chia cho lũy thừa bậc cao nhất và tìm **chỉ số $N_0$ nhỏ nhất** sao cho $\lvert u_n - L\rvert < \varepsilon$ với mọi $n > N_0$ (minh họa định nghĩa giới hạn dãy số).
* **Cú pháp chuẩn:**
  ```latex
  \SeqLimit{<seq-id>}[ epsilon = 0.4, into = <lim-id> ]
  \SeqLimit[ expr = { sqrt(n^2 + 3*n) - n }, var = n, into = <lim-id> ]
  ```
* **Bảng Tham số (`l3keys`):** `id` (dãy có sẵn) *hoặc* `expr` + `var`, `epsilon` (số dương $\varepsilon > 0$ tùy chọn để giải tìm $N_0$), `into` (ID lưu kết quả `limit`, `limit_status`, `n0`, `first_n_in_band`).

---

<a id="cmd-seqinduction"></a>
#### 4. `\SeqInduction` — Kiểm chứng & Lập Lời giải Quy nạp Toán học (Chuyên đề 10.1)
* **Mục đích:** Hỗ trợ dạy học Phương pháp Quy nạp Toán học: tự động kiểm tra mệnh đề cơ sở $n = n_0$, kiểm chứng đại số bước quy nạp $n = k \Rightarrow n = k+1$ cho 3 dạng kinh điển trong SGK (**đẳng thức tổng**, **chia hết**, **bất đẳng thức**), sẵn sàng xuất lời giải mẫu 3 bước qua `\SeqPrintInduction`.
* **Cú pháp chuẩn:**
  ```latex
  \SeqInduction{ind1}[ type = sum, var = k, lhs = { k^2 }, rhs = { n*(n+1)*(2*n+1)/6 }, base = 1 ]
  \SeqInduction{ind2}[ type = div, expr = { 7^n - 1 }, divisor = 6, base = 1 ]
  \SeqInduction{ind3}[ type = ineq, lhs = { 2^n }, rel = >, rhs = { 2*n + 1 }, base = 3 ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `type` (`sum` | `div` | `ineq`), `base` (giá trị cơ sở $n_0$, mặc định `1`), `lhs`/`rhs`/`rel` (cho `sum`/`ineq`), `expr`/`divisor` (cho `div`), `k-symbol` (mặc định `k`), `verify-up-to` (kiểm chứng số bổ sung đến $n = 20$).

---

<a id="nhom-3"></a>
### 2.3. Nhóm 3 — Toán Tài chính Ứng dụng — Chuyên đề 12.3 (6 lệnh)

> **Quy ước chung cho Nhóm 3 (`\Fin*`):** Mọi lệnh tài chính tự động nhận diện **bài toán xuôi** (cho đủ tham số đầu vào để tính số tiền cuối/kỳ trả) lẫn **bài toán ngược** (khi truyền `target = <số tiền>` và để trống đúng 1 tham số cần tìm như `months`, `years`, `deposit` hoặc `principal`!). Mặc định định dạng tiền tệ `VNĐ` với dấu chấm phân cách hàng nghìn (`120.000.000`), tùy chỉnh qua `currency = VND | USD | million` và `round-to = 1 | 1000 | 0.01`.

<a id="cmd-finsimple"></a>
#### 1. `\FinSimple` — Lãi đơn (Simple Interest)
* **Mục đích:** Tính tiền lãi $I = P r t$, số tiền cuối kỳ $A = P(1 + rt)$ hoặc giải ngược tìm $P, r, t$.
* **Cú pháp chuẩn:** `\FinSimple{<id>}[ principal = 100000000, rate = 6%, years = 3, currency = VND ]`
* **Bảng Tham số (`l3keys`):** `id`, `principal` ($P$), `rate` ($r$ theo năm, hỗ trợ `%`), `years` / `months` ($t$), `target` (nếu giải ngược), `currency`, `round-to`.

---

<a id="cmd-fincompound"></a>
#### 2. `\FinCompound` — Lãi kép Rời rạc, Lãi kép Liên tục ($Pe^{rt}$) & Lạm phát
* **Mục đích:** Tính giá trị tương lai $A_N = P(1+r)^N$ (hoặc $P e^{rt}$ khi `compounding=continuous`), tổng lãi, lãi suất hiệu dụng năm (EAR), **giá trị sức mua thực tế sau lạm phát** $A_{\text{real}} = \frac{A_N}{(1+g)^t}$, và giải bài toán ngược (ví dụ: *"gửi ít nhất bao nhiêu năm để tiền tăng gấp đôi?"*).
* **Cú pháp chuẩn:**
  ```latex
  \FinCompound{<id>}[
    principal   = 100000000,
    rate        = 6%,
    compounding = yearly | semiannual | quarterly | monthly | continuous,
    years       = 5,
    inflation   = 3%
  ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `principal`, `rate` (lãi suất danh nghĩa theo `rate-unit`, mặc định `yearly`), `rate-unit` (`yearly` | `quarterly` | `monthly`), `compounding` (`yearly`, `semiannual`, `quarterly`, `monthly`, `continuous`), `years` / `periods`, `inflation` (tỉ lệ lạm phát năm, mặc định `0%`), `target` (số tiền mục tiêu cho bài toán ngược), `currency`, `round-to`.

---

<a id="cmd-finsavings"></a>
#### 3. `\FinSavings` — Gửi Tiết kiệm Định kỳ (Tích lũy Đầu kỳ / Cuối kỳ)
* **Mục đích:** Tính tổng tiền tích lũy sau $N$ kỳ gửi đều $M$ đồng (chuẩn đầu kỳ SGK: $S_N = M(1+r)\frac{(1+r)^N - 1}{r}$ hoặc cuối kỳ), hỗ trợ bài toán ngược tìm **số kỳ tối thiểu $N$** (làm tròn lên $\lceil N \rceil$) hoặc **mức gửi đều $M$** để đạt mục tiêu `target=`.
* **Cú pháp chuẩn:**
  ```latex
  % Bài toán xuôi:
  \FinSavings{sav1}[ deposit = 5000000, rate = 0.5%, rate-unit = monthly, months = 36, timing = begin ]
  % Bài toán ngược tìm số tháng tối thiểu để có 100 triệu:
  \FinSavings{sav2}[ deposit = 5000000, rate = 0.5%, rate-unit = monthly, target = 100000000, timing = begin ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `deposit` ($M$), `initial` (số tiền có sẵn ban đầu, mặc định `0`), `rate`, `rate-unit` (`monthly` | `quarterly` | `yearly`), `months` / `periods`, `timing` (`begin` — gửi đầu kỳ chuẩn SGK VN | `end` — gửi cuối kỳ), `target` (mục tiêu giải ngược), `inflation`, `currency`, `round-to`.

---

<a id="cmd-finloan"></a>
#### 4. `\FinLoan` — Vay Trả góp Ngân hàng (Trả đều EMI & Gốc đều – Lãi giảm dần)
* **Mục đích:** Tính khoản trả định kỳ $X$, tổng lãi phải trả, tổng số tiền trả, và lập **bảng lịch trả nợ chi tiết từng kỳ** (dư nợ đầu kỳ, lãi kỳ, gốc trả, tổng trả, dư nợ cuối kỳ) cho cả 2 phương thức vay phổ biến nhất tại ngân hàng Việt Nam; hỗ trợ giải ngược tìm số kỳ trả hết nợ $N$ khi biết khả năng trả hàng tháng `payment=`.
* **Cú pháp chuẩn:**
  ```latex
  \FinLoan{<id>}[
    principal = 120000000,
    rate      = 0.75%,
    rate-unit = monthly,
    months    = 6,
    method    = equal-payment | equal-principal
  ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `principal` (số tiền vay $P$), `rate`, `rate-unit` (`monthly` | `yearly`), `months` / `periods`, `payment` (mức trả mỗi kỳ khi giải ngược tìm số tháng $N$), `method` (`equal-payment` — trả đều hàng tháng EMI | `equal-principal` — gốc cố định $P/N$, lãi giảm dần), `currency`, `round-to`.

---

<a id="cmd-finannuity"></a>
#### 5. `\FinAnnuity` — Quỹ Rút tiền Định kỳ & Giá trị Hiện tại (Annuity Payout / NPV)
* **Mục đích:** Giải bài toán ngược với gửi góp rất hay gặp trong đề thi THPT: có sẵn số vốn $P$ trong ngân hàng (lãi suất $r$/kỳ), mỗi kỳ rút đều ra $W$ đồng (học bổng, hưu trí) — tính số dư sau $N$ kỳ, **số kỳ tối đa trước khi hết quỹ**, khoản rút tối đa mỗi tháng để dùng đúng $N$ năm, hoặc số vốn hiện tại $P$ (NPV) cần gửi ban đầu.
* **Cú pháp chuẩn:**
  ```latex
  \FinAnnuity{<id>}[ principal = 500000000, rate = 0.6%, rate-unit = monthly, withdraw = 6000000, timing = end ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `principal` ($P$), `rate`, `rate-unit`, `withdraw` ($W$), `months` / `periods`, `timing` (`end` | `begin`), `currency`, `round-to`.

---

<a id="cmd-fincompare"></a>
#### 6. `\FinCompare` — So sánh Trực tiếp 2 Phương án Tài chính
* **Mục đích:** Đối chiếu hai phương án tài chính đã khai báo (`\FinLoan` trả đều vs gốc đều, hoặc `\FinCompound` 2 kỳ ghép lãi, hoặc 2 ngân hàng): tính chính xác chênh lệch tổng lãi, chênh lệch giá trị cuối kỳ và xác định phương án có lợi hơn.
* **Cú pháp chuẩn:** `\FinCompare{<cmp-id>}[ first = <fin1>, second = <fin2>, labels = {Trả đều, Gốc đều} ]`
* **Bảng Tham số (`l3keys`):** `id`, `first`, `second`, `labels` (tên hiển thị 2 phương án khi vẽ và báo cáo).

---

<a id="nhom-4"></a>
### 2.4. Nhóm 4 — Truy xuất Thuộc tính Dot-Notation & Lược đồ Dữ liệu (3 lệnh)

<a id="cmd-seqval"></a>
<a id="cmd-seqprint"></a>
<a id="cmd-seqget"></a>
#### Bộ Ba Truy Xuất Chuẩn Duy Nhất (Dùng chung cho cả `\Seq*` và `\Fin*`)
* **`\SeqVal{id.prop}`** (hoặc `\SeqVal[id=id.prop]`): Đọc giá trị thô **mở rộng hoàn toàn (Fully Expandable)** dùng trong `\edef`, `\fpeval` hoặc tọa độ TikZ. Nếu thiếu trả `na`.
* **`\SeqPrint{id.prop}[ fmt = auto | frac | dec | money | percent | raw, decimals = 2, unit-scale = 1 ]`**: Tự tính dữ liệu lazy và in định dạng chuẩn SGK (`frac`: $\frac{4}{81}$; `dec`: $0{,}05$; `money`: `20.528.269`; `percent`: `6,8%`; `unit-scale=1e6` quy đổi ra đơn vị triệu đồng).
* **`\SeqGet{id.prop}[ into = \macro ]`**: Tự tính dữ liệu lazy và gán bản sao giá trị thô vào macro cục bộ `\macro`.

#### Bảng Tra Cứu Toàn Diện Thuộc Tính (`Property Schema`, `schema_version = 2`)

> **Thuộc tính chung:** Mọi đối tượng đều có `kind`, `schema_version` (`2`) và `status`.

| Đối tượng (`kind`) | Thuộc tính Dot-Notation (`<id>.<property>`) | Ý nghĩa giá trị trả về |
| :--- | :--- | :--- |
| **`ap` / `gp`** | `u1`, `d` / `q`, `formula`, `sum_formula`, `term.<n>`, `sum.<n>`, `is_convergent`, `infinite_sum`, `monotonicity` | Tham số gốc, công thức $u_n, S_n$, số hạng/tổng thứ $n$ (`BigRat`) & tổng lùi vô hạn. |
| **`repeat-decimal`** | `raw`, `u1`, `q`, `fraction`, `numerator`, `denominator` | Chuỗi tuần hoàn gốc, tham số CSN tương ứng và phân số tối giản. |
| **`find-index` / `sum`** | `found`, `n`, `term_at_n`, `sum_at_n`, `value`, `from`, `to`, `formula` | Chỉ số $n$ tìm được (bài toán ngược) hoặc giá trị tổng hữu hạn `BigRat`. |
| **`formula` / `recurrence`** | `term.<n>`, `sum.<n>`, `closed_form`, `char_roots`, `fixed_point`, `monotonicity`, `monotone_tex`, `boundedness`, `bounded_tex`, `lower_bound`, `upper_bound`, `limit`, `limit_status` | Số hạng, công thức tổng quát, nghiệm phương trình đặc trưng, điểm bất động, tính đơn điệu/bị chặn và giới hạn. |
| **`limit`** | `limit`, `limit_status` (`finite`/`plus-inf`/`minus-inf`/`divergent`), `epsilon`, `n0`, `first_n_in_band` | Kết quả giới hạn và mốc $N_0(\varepsilon)$ thỏa $\lvert u_n - L\rvert < \varepsilon$. |
| **`induction`** | `type`, `base`, `base_ok`, `step_verified`, `base_lhs`, `base_rhs` | Kết quả kiểm chứng bước cơ sở và bước quy nạp (Chuyên đề 10.1). |
| **`fin-simple` / `fin-compound`** | `principal`, `rate`, `effective_rate`, `periods`, `final_amount`, `total_interest`, `real_value`, `solved_var`, `solved_value` | Vốn, lãi suất hiệu dụng EAR, tiền cuối kỳ, tổng lãi, giá trị thực sau lạm phát & ẩn giải ngược. |
| **`fin-savings` / `fin-loan` / `fin-annuity`** | `principal`, `deposit` / `payment` / `withdraw`, `periods`, `final_amount`, `total_paid`, `total_interest`, `first_payment`, `last_payment`, `max_periods`, `row.<k>.begin`, `row.<k>.interest`, `row.<k>.principal`, `row.<k>.payment`, `row.<k>.end` | Toàn bộ chỉ số tài chính và truy cập từng ô của dòng thứ $k$ trong lịch dòng tiền / lịch trả nợ. |
| **`fin-compare`** | `interest_diff`, `final_diff`, `better_plan`, `summary_tex` | Chênh lệch tổng lãi / số dư cuối kỳ và tên phương án tối ưu hơn. |
| **`true-false`** | `source_id`, `seed`, `item_count`, `item.<i>.level`, `item.<i>.template`, `item.<i>.answer` | Bộ 4 mệnh đề Đúng/Sai THPT 2025+ ($i = 1, \dots, 4$). |

---

<a id="nhom-5"></a>
### 2.5. Nhóm 5 — Trình bày Sư phạm SGK, Lịch trả nợ & Khảo thí THPT 2025+ (9 lệnh)

<a id="cmd-seqprinttermstable"></a>
#### 1. `\SeqPrintTermsTable` — Bảng Giá trị Số hạng $(n, u_n, S_n)$
* **Cú pháp:** `\SeqPrintTermsTable{<seq-id>}[ from = 1, to = 8, show-sum = false, orientation = horizontal | vertical, fmt = frac | dec ]`
* **Hành vi:** Dựng bảng liệt kê các số hạng đầu (hoặc đoạn từ `from` đến `to`), tùy chọn thêm hàng/cột tổng riêng phần $S_n$.

<a id="cmd-seqexplainprogression"></a>
#### 2. `\SeqExplainProgression` — Lời giải Tự luận CSC / CSN & Đổi Số tuần hoàn
* **Cú pháp:** `\SeqExplainProgression{<ap | gp | rd | idx-id>}[ style = textbook | compact, show-system = true ]`
* **Hành vi:** Tự động viết lời giải giải hệ tìm $(u_1, d/q)$, suy ra công thức tổng quát $u_n, S_n$, giải bài toán ngược tìm $n$, hoặc trình bày bước tách chu kỳ CSN lùi vô hạn cho `\SeqRepeatDecimal`.

<a id="cmd-seqexplainlimit"></a>
#### 3. `\SeqExplainLimit` — Lời giải Khảo sát Đơn điệu, Bị chặn & Giới hạn Dãy số
* **Cú pháp:** `\SeqExplainLimit{<seq-or-lim-id>}[ style = textbook | compact, show-monotone = true, show-epsilon = auto ]`
* **Hành vi:** Xuất lập luận xét hiệu $u_{n+1} - u_n$ (hoặc tỉ số $u_{n+1}/u_n$), đánh giá cận trên/dưới, chia tử và mẫu cho lũy thừa bậc cao nhất của $n$ để tính $\lim u_n$, và giải bất phương trình tìm $N_0(\varepsilon)$ nếu có.

<a id="cmd-seqprintinduction"></a>
#### 4. `\SeqPrintInduction` — Xuất Lời giải Chứng minh Quy nạp 3 Bước (Chuyên đề 10.1)
* **Cú pháp:** `\SeqPrintInduction{<ind-id>}[ style = textbook | compact ]`
* **Hành vi:** Trình bày chuẩn 3 bước SGK: **Bước 1 (Cơ sở)** kiểm tra tại $n = n_0$; **Bước 2 (Giả thiết quy nạp)** giả sử đúng với $n = k \ge n_0$; **Bước 3 (Bước quy nạp)** biến đổi chứng minh đúng với $n = k + 1$ và kết luận theo nguyên lý quy nạp.

<a id="cmd-finprintschedule"></a>
#### 5. `\FinPrintSchedule` — Bảng Lịch Trả nợ / Lịch Tích lũy Ngân hàng Chuẩn Chuyên đề 12.3
* **Cú pháp:** `\FinPrintSchedule{<fin-id>}[ rows = all | head-tail:4,2, show-totals = true, unit-scale = 1, page-breaks = false ]`
* **Hành vi:** Dựng bảng 6 cột chuẩn tài chính (**Kỳ | Dư nợ đầu kỳ | Tiền lãi | Tiền gốc trả | Tổng thanh toán | Dư nợ cuối kỳ**), kèm dòng **Tổng cộng**. Với khoản vay dài hạn (36–360 tháng), `rows = head-tail:4,2` tự động in 4 kỳ đầu, dòng rút gọn `...` và 2 kỳ cuối để không tràn trang!

<a id="cmd-finexplainplan"></a>
#### 6. `\FinExplainPlan` — Lời giải Tự luận Tài chính & Báo cáo So sánh
* **Cú pháp:** `\FinExplainPlan{<fin-or-cmp-id>}[ style = textbook | compact, show-formula = true, show-inflation = auto ]`
* **Hành vi:** Xuất lời giải tự luận chuẩn Chuyên đề 12.3 gồm công thức tài chính tổng quát, bước thay số cụ thể, giá trị thực tế sau lạm phát (nếu có) và nhận xét so sánh kinh tế.

<a id="cmd-seqbuildtruefalse"></a>
<a id="cmd-seqprinttruefalseitems"></a>
<a id="cmd-seqformatshortanswer"></a>
#### 7–9. Bộ 3 Lệnh Khảo thí Đề thi Tốt nghiệp THPT 2025+
* **`\SeqBuildTrueFalse{<src-id>}[ seed = 0, into = <tf-id> ]`:**
  - Sinh đúng **4 mệnh đề Đúng/Sai** phân hóa 4 mức nội bộ `NB` $\to$ `TH` $\to$ `VD` $\to$ `VDC`, kiểm chứng 100% bằng số học chính xác (chọn xác định qua `(seed + i - 1) mod k`):
    - *NB:* Giá trị số hạng $u_k$, công sai $d$ / công bội $q$, lãi suất theo kỳ hoặc tiền lãi tháng đầu tiên.
    - *TH:* Công thức tổng quát $u_n$, tính đơn điệu/bị chặn, số dư sau kỳ 1–2 hoặc kiểm tra một số $M$ có thuộc dãy không.
    - *VD:* Tổng $S_n$, giới hạn $\lim u_n$, tổng lãi phải trả toàn kỳ hoặc tiền trả đều EMI hàng tháng.
    - *VDC:* Tìm chỉ số $n$ ngược / mốc $N_0(\varepsilon)$, bài toán ngược tìm số tháng $N$ gửi góp/trả nợ, sức mua sau lạm phát hoặc so sánh 2 phương án tài chính.
* **`\SeqPrintTrueFalseItems{<tf-id>}[ mode = student | key | solution, layout = 1col | 2col, show-levels = false ]`:**
  - Chế độ `student` in a)–d) và ẩn tuyệt đối đáp án, chứng cứ và nhãn mức độ; `key` in bảng Đúng/Sai; `solution` in đầy đủ lập luận.
* **`\SeqFormatShortAnswer{<id>.<prop>}[ unit-scale = 1 | 1e6 | 1e9, decimals = auto | 0..3, decimal-mark = comma | dot, into = \macro ]`:**
  - Chuẩn hóa kết quả vào **tối đa 4 ô ký tự** phiếu thi THPT 2025+ (hỗ trợ `unit-scale=1e6` để đổi `133.822.558` đồng thành `133,8` hoặc `134` triệu đồng vừa khít 4 ô!). Báo lỗi ngay nếu vượt 4 ô.

---

<a id="nhom-6"></a>
### 2.6. Nhóm 6 — Động cơ Đồ họa TikZ Độc lập & Theme Engine 3 Tầng (9 lệnh)

Driver `fastseq-tikz-driver` được nạp sẵn cùng `\usepackage{fastseq}`, **độc lập 100%** (chỉ dùng PGF/TikZ, không phụ thuộc `cornellnote` hay gói ngoài). Mọi lệnh vẽ chính hỗ trợ **Smart Context** (`context = auto | standalone | embedded`) và **Auto-Scaling vật lý (`width` $\times$ `height`)** không bao giờ gây lỗi `! Dimension too large` ngay cả khi số tiền lên tới hàng trăm triệu đồng!

#### Kiến trúc Style 3 Tầng & 5 Chủ đề Dựng sẵn (`theme` / `preset`)
$$\text{Mặc định nội bộ} \longrightarrow \textbf{Tầng 1: Preset / Theme (Role Styles)} \longrightarrow \textbf{Tầng 2: Kiểu có tên \& \texttt{\textbackslash SeqTikzSet}} \longrightarrow \textbf{Tầng 3: Ghi đè cục bộ tại lệnh vẽ}$$

| Chủ đề (`preset`) | Nền (`canvas`) | Chấm điểm / Cột gốc (`primary`) | Giới hạn / Dải $\varepsilon$ / Lãi (`accent`) | Lưới & Nhãn (`grid` / `label`) |
| :--- | :--- | :--- | :--- | :--- |
| `sgk-vietnam` *(mặc định)* | Trắng | Chấm xanh đậm, cột gốc xanh Slate | Đường $y=L$ nét đứt đỏ, băng $\varepsilon$ hồng nhạt | Lưới mờ mảnh, chữ đen có `halo` |
| `exam-bw` | Trắng | Chấm đen đặc, cột gốc xám đậm | Đường $y=L$ nét đứt đậm đen, cột lãi gạch chéo `pattern` | Tối ưu in photocopy không bết mực |
| `modern-color` | Kem nhạt `#FAFBFD` | Indigo / Teal sắc nét | Cam Amber nổi bật, băng $\varepsilon$ vàng dịu | Lưới mỏng Slate, nhãn đồng `canvas` |
| `beamer-slide` | Trong suốt | Chấm to `2.6pt`, nét `1.3pt`, chữ lớn | Đỏ tươi `1.8pt`, giữ ổn định khung hình qua overlay | Phông `\normalsize\bfseries` |
| `blueprint-dark` | Xanh đậm `#0F172A` | Trắng / Cyan sáng | Vàng phát sáng `#FACC15` / Hồng Neon | Chữ trắng, nền trùng `#0F172A` |

<a id="cmd-seqtikzset"></a>
<a id="cmd-seqtikzdefinestyle"></a>
#### 1–2. `\SeqTikzSet` & `\SeqTikzDefineStyle` — Cấu hình & Định nghĩa Theme Cá nhân
* **Cú pháp:**
  ```latex
  \SeqTikzSet[ theme = sgk-vietnam, width = 7.5cm, height = 4.6cm ]
  \SeqTikzDefineStyle{BaoCaoTaiChinh}[ preset = modern-color, width = 8.5cm ]
  ```

<a id="cmd-seqtikzplot"></a>
#### 3. `\SeqTikzPlot` — Đồ thị Chấm Rời Rạc $(n, u_n)$ & Minh họa Hội tụ Dải $\varepsilon$
* **Cú pháp chuẩn:** `\SeqTikzPlot{<seq-id>}[ <keys> ]`
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu / Giá trị | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `theme`, `context` | Preset/style, `auto`/`standalone`/`embedded` | Hiện hành, `auto` | Chủ đề 3 tầng và ngữ cảnh TikZ. |
| `width`, `height` | Độ dài TeX | `7.5cm`, `4.6cm` | Kích thước vật lý khung biểu đồ (tự co giãn Nice Ticks chống tràn). |
| `from`, `count` | Số nguyên dương | `1`, `12` | Vẽ các điểm $(n, u_n)$ bắt đầu từ `from` với `count` điểm. |
| `connect-dots` | Boolean | `false` | Nối mảnh các điểm liên tiếp (hữu ích cho dãy đan dấu) hoặc giữ chấm rời rạc. |
| `limit` | ID `<lim-id>` | — | Liên kết với kết quả `\SeqLimit` để kẻ đường tiệm cận $y=L$ và đánh dấu mốc $N_0$. |
| `show-limit-line` | Boolean | `auto` | Kẻ đường ngang nét đứt tại $y = L$ kèm nhãn $y = L$. |
| `show-epsilon-band` | Boolean / Số dương | `false` | Tô băng mờ $(L-\varepsilon, L+\varepsilon)$ và kẻ đường đứng tại mốc $n = N_0$ (hoặc chấm đổi màu các điểm nằm trong băng!). |
| `step`, `overlay-from` | `all`, `beamer`, số nguyên | `all`, `1` | Trình chiếu lũy tiến từng điểm hoặc từng lớp trên Beamer. |

<a id="cmd-seqtikzcobweb"></a>
#### 4. `\SeqTikzCobweb` — Biểu đồ Mạng Nhện (Cobweb Diagram) cho Dãy Truy hồi $u_{n+1} = f(u_n)$
* **Mục đích:** Vẽ đồng thời đường phân giác $y = x$, đồ thị hàm lặp $y = f(x)$ và đường gấp khúc bậc thang / xoắn ốc $(u_1, 0) \to (u_1, u_2) \to (u_2, u_2) \to (u_2, u_3) \to \dots$ hội tụ về điểm bất động $L$ — trực quan hóa siêu đẳng cho dãy truy hồi Lớp 11 và Chuyên Toán!
* **Cú pháp chuẩn:**
  ```latex
  \SeqTikzCobweb{<rec-id>}[ steps = 6, range = {0, 7}, width = 6.5cm, show-arrows = true, theme = modern-color ]
  ```

<a id="cmd-seqtikzpartialsums"></a>
#### 5. `\SeqTikzPartialSums` — Biểu đồ Cột / Bậc thang Tổng Riêng phần $S_n$
* **Mục đích:** Vẽ chuỗi cột giá trị $S_1, S_2, \dots, S_k$ tiến dần tới đường giới hạn $S_\infty = \frac{u_1}{1-q}$ (minh họa trực giác cực tốt cho cấp số nhân lùi vô hạn và chuỗi hội tụ).
* **Cú pháp:** `\SeqTikzPartialSums{<seq-id>}[ count = 8, show-infinite-line = true, show-values = true, width = 7.5cm ]`

<a id="cmd-fintikzcashflow"></a>
#### 6. `\FinTikzCashFlow` — Sơ đồ Trục Thời gian Dòng tiền Tài chính
* **Mục đích:** Vẽ trục thời gian đánh mốc kỳ $0, 1, 2, \dots, N$ kèm mũi tên đi xuống (dòng tiền chi ra/gửi vào) và mũi tên đi lên (dòng tiền thu về/vay nhận) cùng nhãn số tiền chuẩn Chuyên đề 12.3.
* **Cú pháp:** `\FinTikzCashFlow{<fin-id>}[ max-periods = 6, unit-scale = 1e6, unit-label = {tr.đ}, width = 9.5cm, theme = sgk-vietnam ]`

<a id="cmd-fintikzbreakdown"></a>
#### 7. `\FinTikzBreakdown` — Biểu đồ Cột chồng Gốc / Lãi & Đường Dư nợ Giảm dần
* **Mục đích:** Vẽ biểu đồ trực quan phân tích khoản vay `\FinLoan`: mỗi kỳ là một cột chồng gồm **Phần trả gốc** (bên dưới) + **Phần trả lãi** (bên trên), kèm tùy chọn đường cong trục phụ thể hiện **Dư nợ cuối kỳ giảm dần về $0$**.
* **Cú pháp:** `\FinTikzBreakdown{<loan-id>}[ width = 8.5cm, height = 5cm, unit-scale = 1e6, show-balance-line = true, theme = modern-color ]`

<a id="cmd-fintikzcompare"></a>
#### 8. `\FinTikzCompare` — Biểu đồ So sánh 2 Phương án Tài chính
* **Mục đích:** Vẽ chồng hai đường cong (hoặc cột nhóm) từ `\FinCompare` theo trục thời gian để so sánh trực quan tổng tiền lãi tích lũy, số tiền trả từng kỳ hoặc số dư cuối kỳ.
* **Cú pháp:** `\FinTikzCompare{<cmp-id>}[ metric = payment | cum-interest | balance, width = 8.5cm, height = 4.8cm ]`

<a id="cmd-seqtikzexportcoords"></a>
#### 9. `\SeqTikzExportCoords` — Xuất Tọa độ sang Native TikZ
* **Cú pháp:** `\SeqTikzExportCoords{<id>}[ prefix = {}, count = 10 ]`
* **Hành vi:** Xuất các điểm $(n, u_n)$ hoặc các mốc kỳ tài chính sang `\coordinate (<prefix><k>)` trong môi trường `tikzpicture` hiện hành.

---

<a id="phan-3"></a>
## Phần 3. Bộ 4 Kịch bản Thực chiến Hoàn chỉnh (Có Bảng Đối chiếu Kết quả)

Tất cả ví dụ dưới đây đều **độc lập 100%** (chỉ cần `\usepackage{fastseq}`, dùng `LuaLaTeX`/`XeLaTeX` với `fontspec` cho tiếng Việt Unicode). Các bảng đối chiếu đi kèm là giá trị kiểm chuẩn (golden fixtures).

<a id="mwe-1"></a>
### 3.1. Kịch bản 1 — Khảo sát Dãy số, Giới hạn dải $\varepsilon$ & Khảo thí THPT 2025+

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastseq}
\begin{document}
\section*{Bài toán 1: Khảo sát và tính giới hạn dãy số $u_n = \dfrac{3n - 2}{n + 1}$ (Toán 11)}

% 1. Khai báo dãy 1 lần duy nhất & phân tích mốc hội tụ với epsilon = 0.4
\SeqFormula{dayA}[var=n, expr={(3*n - 2)/(n + 1)}]
\SeqLimit{dayA}[epsilon=0.4, into=limA]

% 2. Vẽ đồ thị rời rạc (n, u_n) kèm đường tiệm cận y = 3 và dải (2.6; 3.4)
\SeqTikzPlot{dayA}[
  theme             = modern-color,
  count             = 15,
  limit             = limA,
  show-limit-line   = true,
  show-epsilon-band = true
]

% 3. Bảng 6 số hạng đầu & lời giải tự luận chi tiết chuẩn SGK 11
\SeqPrintTermsTable{dayA}[from=1, to=6, fmt=frac]
\SeqExplainLimit{limA}[style=textbook]

% 4. Tự động sinh câu hỏi Khảo thí THPT 2025+ (Phần II & Phần III)
\SeqBuildTrueFalse{dayA}[seed=4, into=tfA]
\section*{Phần II — Trắc nghiệm Đúng/Sai}
\SeqPrintTrueFalseItems{tfA}[mode=student, layout=2col]

\section*{Đáp án Giáo viên}
\SeqPrintTrueFalseItems{tfA}[mode=solution, show-levels=true]
Số tự nhiên $n$ nhỏ nhất để $\lvert u_n - 3\rvert < 0{,}4$ (Phần III):
\fbox{\textbf{\SeqFormatShortAnswer{limA.first_n_in_band}}}.
\end{document}
```

**Bảng đối chiếu kết quả chuẩn:**
- 5 số hạng đầu: $u_1 = \frac{1}{2}, u_2 = \frac{4}{3}, u_3 = \frac{7}{4}, u_4 = 2, u_5 = \frac{13}{6}$.
- Hiệu $u_{n+1} - u_n = \frac{5}{(n+1)(n+2)} > 0 \implies$ **Dãy số tăng**; bị chặn: $\frac{1}{2} \le u_n < 3$.
- Giới hạn $\lim_{n\to+\infty} u_n = 3$.
- $\lvert u_n - 3\rvert = \frac{5}{n+1} < 0{,}4 \iff n + 1 > 12{,}5 \iff n \ge 12 \implies$ **`first_n_in_band = 12`** ($N_0 = 11$).

---

<a id="mwe-2"></a>
### 3.2. Kịch bản 2 — Cấp số cộng/nhân, Đổi số tuần hoàn, Truy hồi & Biểu đồ Cobweb

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastseq}
\begin{document}
% 1. Suy luận Cấp số cộng từ 2 số hạng bất kỳ
\SeqAP{csc}[given={u_3 = 7, u_8 = 22}]
\SeqExplainProgression{csc}[style=textbook]
Tổng 10 số hạng đầu: $S_{10} = \SeqPrint{csc.sum.10}$.

% 2. Đổi số thập phân vô hạn tuần hoàn 0,(36) ra phân số bằng CSN lùi vô hạn
\SeqRepeatDecimal{rd}[value={0,(36)}]
\SeqExplainProgression{rd}[style=compact]

% 3. Dãy truy hồi bậc 1: u_1 = 2, u_{n+1} = (1/2)u_n + 3 & vẽ biểu đồ Cobweb
\SeqRecurrence{rec1}[init={2}, expr={(1/2)*u_n + 3}]
Công thức tổng quát: $u_n = \SeqPrint{rec1.closed_form}$; giới hạn: $\lim u_n = \SeqPrint{rec1.limit}$.
\SeqTikzCobweb{rec1}[theme=sgk-vietnam, steps=5, range={0, 7}, show-arrows=true]
\end{document}
```

**Bảng đối chiếu kết quả chuẩn:**
- `csc`: $u_1 = 1$, $d = 3$, $u_n = 3n - 2$, $S_{10} = 145$.
- `rd`: $u_1 = \frac{36}{100}$, $q = \frac{1}{100}$, kết quả $\frac{4}{11}$.
- `rec1`: $u_1 = 2, u_2 = 4, u_3 = 5, u_4 = \frac{11}{2}, u_5 = \frac{23}{4}$; công thức tổng quát $u_n = 6 - \frac{4}{2^{n-1}}$; điểm bất động & giới hạn $L = 6$.

---

<a id="mwe-3"></a>
### 3.3. Kịch bản 3 — Vay trả góp 120 triệu: So sánh Trả đều vs Gốc đều & Lịch trả nợ

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastseq}
\begin{document}
\section*{Bài toán 3: Vay 120.000.000 VNĐ trong 6 tháng, lãi suất $0{,}75\%$/tháng (Chuyên đề 12.3)}

% 1. Phương án 1: Trả góp đều hàng tháng (EMI)
\FinLoan{vayDeu}[principal=120000000, rate=0.75%, rate-unit=monthly, months=6, method=equal-payment]
% 2. Phương án 2: Trả gốc đều, lãi tính trên dư nợ giảm dần
\FinLoan{vayGoc}[principal=120000000, rate=0.75%, rate-unit=monthly, months=6, method=equal-principal]
% 3. So sánh 2 phương án
\FinCompare{ssVay}[first=vayDeu, second=vayGoc, labels={Trả đều EMI, Gốc đều}]

\noindent
Phương án trả đều: mỗi tháng trả \textbf{\SeqPrint[fmt=money]{vayDeu.payment} VNĐ},
tổng lãi \textbf{\SeqPrint[fmt=money]{vayDeu.total_interest} VNĐ}.\\
Phương án gốc đều: tổng lãi \textbf{\SeqPrint[fmt=money]{vayGoc.total_interest} VNĐ}
(tiết kiệm hơn \textbf{\SeqPrint[fmt=money]{ssVay.interest_diff} VNĐ}).

% 4. Bảng lịch trả nợ chi tiết & Biểu đồ cột chồng Gốc/Lãi
\FinPrintSchedule{vayDeu}[show-totals=true]
\FinTikzBreakdown{vayDeu}[theme=modern-color, unit-scale=1e6, show-balance-line=true]
\FinTikzCompare{ssVay}[theme=exam-bw, metric=payment]
\end{document}
```

**Bảng đối chiếu kết quả chuẩn:**
- `vayDeu` (EMI): trả đều mỗi tháng $\approx 20.528.269$ VNĐ; tổng tiền trả $\approx 123.169.614$ VNĐ; tổng lãi $\approx 3.169.614$ VNĐ.
- `vayGoc` (Gốc đều $20.000.000$/tháng): tiền lãi lần lượt là $900.000; 750.000; 600.000; 450.000; 300.000; 150.000 \implies$ tổng lãi chính xác $= 3.150.000$ VNĐ.
- Chênh lệch tiết kiệm: $\approx 19.614$ VNĐ (`better_plan = vayGoc`).

---

<a id="mwe-4"></a>
### 3.4. Kịch bản 4 — Lãi kép & Lạm phát, Bài toán ngược tìm số tháng $N$ & Quy nạp 10.1

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastseq}
\begin{document}
% 1. Lãi kép 100 triệu trong 5 năm (6%/năm) kèm lạm phát 3%/năm
\FinCompound{tietKiem}[principal=100000000, rate=6%, compounding=yearly, years=5, inflation=3%]
\FinExplainPlan{tietKiem}[style=textbook]
Giá trị cuối kỳ (triệu đồng, làm tròn hàng đơn vị — Phần III):
\fbox{\textbf{\SeqFormatShortAnswer{tietKiem.final_amount}[unit-scale=1e6, decimals=0]}}.

% 2. Bài toán ngược: Gửi đều 5 triệu đầu mỗi tháng (0.5%/tháng), sau ít nhất mấy tháng đủ 100 triệu?
\FinSavings{tichLuy}[deposit=5000000, rate=0.5%, rate-unit=monthly, target=100000000, timing=begin]
Cần ít nhất \textbf{\SeqVal{tichLuy.periods} tháng} để đạt mục tiêu 100 triệu đồng!
\FinTikzCashFlow{tichLuy}[theme=sgk-vietnam, max-periods=6, unit-scale=1e6, unit-label={tr.đ}]

% 3. Chứng minh Quy nạp Toán học 3 bước (Chuyên đề 10.1)
\SeqInduction{quyNap}[type=sum, var=k, lhs={k^2}, rhs={n*(n+1)*(2*n+1)/6}, base=1]
\SeqPrintInduction{quyNap}[style=textbook]
\end{document}
```

**Bảng đối chiếu kết quả chuẩn:**
- `tietKiem`: $A_5 = 100 \times (1{,}06)^5 \approx 133.822.558$ VNĐ (`134` triệu đồng); sức mua thực tế sau lạm phát $3\%$: $A_{\text{real}} = \frac{100(1{,}06)^5}{(1{,}03)^5} \approx 115.436.514$ VNĐ.
- `tichLuy`: $5(1{,}005)\frac{1{,}005^N - 1}{0{,}005} \ge 100 \iff N \ge 19{,}019 \implies$ ít nhất **`20` tháng** ($S_{19} \approx 99.896.000 < 100$ triệu; $S_{20} \approx 105.420.000 \ge 100$ triệu).
- `quyNap`: Kiểm chứng đúng cơ sở $n = 1$ ($1 = 1$) và bước quy nạp $k \to k + 1$.

---

<a id="phan-4"></a>
## Phần 4. Đặc tả Kiến trúc & Triển khai Lõi (Dành cho Maintainer)

<a id="muc-4-1"></a>
### 4.1. Kiến trúc 7 lớp (7-Layer DAG) & Động cơ Số học `BigRat` / Tiền tệ

Phụ thuộc luôn đi một chiều từ trên xuống; lõi `src/` (L0–L5) hoàn toàn sạch chuỗi tiếng Việt và sạch mã PGF/TikZ.

| Tầng | Trách nhiệm cốt lõi | Phụ thuộc |
| :--- | :--- | :--- |
| **L0 · Kernel** | Số nguyên lớn `BigInt` cơ số $10^4$, phân số hữu tỉ `BigRat` (`p/q`), lũy thừa nhị phân $O(\log n)$, làm tròn tiền tệ chuẩn `CurrencyRound`, `l3fp` cho $\ln$/$e^x$ | TeX, `expl3` |
| **L1 · Parser** | Dual-entry `l3keys` dispatcher, phân tích biểu thức $f(n)$, hệ thức truy hồi, số tuần hoàn `a,b(c)`, lãi suất `%` và phương trình `given={...}` | L0 |
| **L2 · Object Store** | Sổ đăng ký ID toàn cục (`prop` $\to$ handle), cấu trúc bất biến và bộ đệm lazy theo nhóm thuộc tính | L0 |
| **L3 · Data Services** | Bộ giải công thức kín (`ClosedForm`), bộ tính giới hạn & $N_0(\varepsilon)$, động cơ lịch dòng tiền (`Amortization`), bộ định dạng tiền tệ | L0, L2 |
| **L4 · Solver Engines** | 6 bộ giải độc lập: `ProgressionSolver` (AP/GP), `RecurrenceAndLimit`, `InductionVerifier`, `FinancialEngine` (5 mô hình + Compare), `InverseSolver`, `ExamVerifier` | L0, L2, L3 |
| **L5 · Data Contract** | Kiểm tra kiểu, truy vấn Dot-Notation (`schema_version=2`), xuất bản ghi thuần túy cho tầng hiển thị | L2, L3, L4 |
| **L6 · Frontend & Drivers** | 36 lệnh LaTeX2e (`\Seq...` / `\Fin...`), bảng số hạng, lịch trả nợ, lời giải SGK, khảo thí THPT 2025+, TikZ (Plot, Cobweb, CashFlow, Breakdown) | L1, L5 |

---

<a id="muc-4-2"></a>
### 4.2. Cấu trúc Dữ liệu Nội bộ, Giải Truy hồi & Thuật toán Tài chính Ngược

* **Tự động Tìm Công thức Kín cho Dãy Truy hồi (`ClosedForm`):**
  - *Bậc 1 tuyến tính $u_{n+1} = p u_n + r$:* Nếu $p = 1$ chuyển về CSC ($d = r$); nếu $p \neq 1$, tính điểm bất động $L = \frac{r}{1-p}$ trên `BigRat` và đưa về $u_n = L + (u_1 - L)p^{n-1}$.
  - *Bậc 2 tuyến tính $u_{n+2} = p u_{n+1} + q u_n$:* Giải phương trình đặc trưng $\lambda^2 - p\lambda - q = 0$; xử lý 3 nhánh: 2 nghiệm hữu tỉ phân biệt ($A r_1^n + B r_2^n$), nghiệm kép ($(A + Bn)r^n$), hoặc 2 nghiệm căn thức thực (dạng Binet rút gọn trên `Radical`).
  - *Phân tuyến tính $u_{n+1} = \frac{au_n + b}{cu_n + d}$:* Tính điểm bất động và phép đổi biến nghịch đảo/tỉ số $v_n = \frac{u_n - \alpha}{u_n - \beta}$ để đưa về CSN hoặc CSC.
* **Thuật toán Tài chính Ngược (`InverseSolver`):**
  - Tìm $N$ (số kỳ tối thiểu): Dùng công thức logarit trực tiếp trên `l3fp` ($N_{\text{raw}} = \frac{\ln(\dots)}{\ln(1+r)}$), sau đó **kiểm chứng lại bằng mô phỏng thực tế** tại $\lfloor N_{\text{raw}} \rfloor$ và $\lceil N_{\text{raw}} \rceil$ để chống sai số biên làm tròn.
  - Tìm $r$ (lãi suất hiệu dụng/ẩn): Dùng phương pháp Newton–Raphson kết hợp chia đôi bảo vệ (bracketed Newton) đạt hội tụ $< 10^{-12}$ trong $\le 12$ vòng lặp trên `l3fp`.
* **Chống Tràn Kích thước Đồ họa Tài chính (`Physical Auto-Scaling`):**
  - Toàn bộ biểu đồ `\SeqTikzPlot`, `\FinTikzBreakdown`, `\FinTikzCompare` quy đổi dữ liệu tài chính (hàng trăm triệu VNĐ) sang tọa độ giấy `cm` trong `l3fp` trước khi phát sinh mã TikZ, kết hợp bộ chia vạch Nice Numbers (`{1, 2, 2.5, 5} \times 10^k`) để tuyệt đối không bao giờ gặp lỗi `! Dimension too large`.

---

<a id="muc-4-3"></a>
### 4.3. Bảng Ánh xạ Đầy đủ 36 Lệnh Người dùng $\leftrightarrow$ Hàm Lõi `expl3`

| Nhóm | Lệnh Công khai (`LaTeX2e`) | Entry Point Lõi (`expl3`) | Module Nguồn |
| :--- | :--- | :--- | :--- |
| **1. Cấp số** | `\SeqAP` | `\fastseq_ap_new:nn` | `fastseq-prog.sty` |
| **& Tổng** | `\SeqGP` | `\fastseq_gp_new:nn` | `fastseq-prog.sty` |
| | `\SeqRepeatDecimal` | `\fastseq_repeat_decimal:nn` | `fastseq-prog.sty` |
| | `\SeqFindIndex` | `\fastseq_find_index:nn` | `fastseq-prog.sty` |
| | `\SeqSum` | `\fastseq_sum_run:nn` | `fastseq-prog.sty` |
| **2. Dãy số,** | `\SeqFormula` | `\fastseq_formula_new:nn` | `fastseq-general.sty` |
| **Truy hồi** | `\SeqRecurrence` | `\fastseq_recurrence_new:nn` | `fastseq-recurrence.sty` |
| **& Quy nạp** | `\SeqLimit` | `\fastseq_limit_analyze:nn` | `fastseq-limit.sty` |
| | `\SeqInduction` | `\fastseq_induction_new:nn` | `fastseq-induction.sty` |
| **3. Tài chính** | `\FinSimple` | `\fastseq_fin_simple:nn` | `fastseq-finance.sty` |
| **CĐ 12.3** | `\FinCompound` | `\fastseq_fin_compound:nn` | `fastseq-finance.sty` |
| | `\FinSavings` | `\fastseq_fin_savings:nn` | `fastseq-finance.sty` |
| | `\FinLoan` | `\fastseq_fin_loan:nn` | `fastseq-finance.sty` |
| | `\FinAnnuity` | `\fastseq_fin_annuity:nn` | `fastseq-finance.sty` |
| | `\FinCompare` | `\fastseq_fin_compare:nn` | `fastseq-finance.sty` |
| **4. Truy xuất** | `\SeqVal` | `\fastseq_query_value:n` | `fastseq-access.sty` |
| | `\SeqPrint` | `\fastseq_query_print:nn` | `fastseq-access.sty` |
| | `\SeqGet` | `\fastseq_query_get:nn` | `fastseq-access.sty` |
| **5. Sư phạm** | `\SeqPrintTermsTable` | `\fastseq_print_terms_table:nn` | `fastseq-table-driver.sty` |
| **& Khảo thí** | `\SeqExplainProgression` | `\fastseq_explain_progression:nn` | `fastseq-table-driver.sty` |
| | `\SeqExplainLimit` | `\fastseq_explain_limit:nn` | `fastseq-table-driver.sty` |
| | `\SeqPrintInduction` | `\fastseq_print_induction:nn` | `fastseq-table-driver.sty` |
| | `\FinPrintSchedule` | `\fastseq_fin_print_schedule:nn` | `fastseq-table-driver.sty` |
| | `\FinExplainPlan` | `\fastseq_fin_explain_plan:nn` | `fastseq-table-driver.sty` |
| | `\SeqBuildTrueFalse` | `\fastseq_exam_build_tf:nn` | `fastseq-exam.sty` |
| | `\SeqPrintTrueFalseItems` | `\fastseq_exam_print_tf:nn` | `fastseq-exam.sty` |
| | `\SeqFormatShortAnswer` | `\fastseq_exam_short_answer:nn` | `fastseq-exam.sty` |
| **6. Đồ họa** | `\SeqTikzSet` | `\fastseq_tikz_set:n` | `fastseq-tikz-driver.sty` |
| **TikZ** | `\SeqTikzDefineStyle` | `\fastseq_tikz_style_define:nn` | `fastseq-tikz-driver.sty` |
| | `\SeqTikzPlot` | `\fastseq_tikz_plot:nn` | `fastseq-tikz-driver.sty` |
| | `\SeqTikzCobweb` | `\fastseq_tikz_cobweb:nn` | `fastseq-tikz-driver.sty` |
| | `\SeqTikzPartialSums` | `\fastseq_tikz_partial_sums:nn` | `fastseq-tikz-driver.sty` |
| | `\FinTikzCashFlow` | `\fastseq_tikz_cashflow:nn` | `fastseq-tikz-driver.sty` |
| | `\FinTikzBreakdown` | `\fastseq_tikz_breakdown:nn` | `fastseq-tikz-driver.sty` |
| | `\FinTikzCompare` | `\fastseq_tikz_compare:nn` | `fastseq-tikz-driver.sty` |
| | `\SeqTikzExportCoords` | `\fastseq_tikz_export_coords:nn` | `fastseq-tikz-driver.sty` |

---

<a id="muc-4-4"></a>
### 4.4. Lộ trình Triển khai 5 Pha, Tiêu chí Nghiệm thu & Chuyển đổi từ v1.0

| Pha | Hạng mục triển khai | Điều kiện nghiệm thu bắt buộc (Definition of Done) |
| :--- | :--- | :--- |
| **Pha 1 · Lõi `BigRat` & Cấp số** | Kernel `BigInt`/`BigRat`, lũy thừa nhị phân, Dual-Entry Parser, Registry, Nhóm 1 (`SeqAP`, `SeqGP`, `SeqRepeatDecimal`, `SeqFindIndex`, `SeqSum`) & Bộ ba truy xuất. | Kiểm chứng $S_{64} = 2^{64}-1$ không tràn 32-bit; giải đúng hệ 2 dữ kiện CSC/CSN; đổi $0,(36) = \frac{4}{11}$; bài toán ngược tìm $n$ chính xác. |
| **Pha 2 · Dãy số, Truy hồi, Giới hạn & Quy nạp** | Nhóm 2 (`SeqFormula`, `SeqRecurrence`, `SeqLimit`, `SeqInduction`). | Tự động tìm công thức kín cho $u_{n+1} = \frac{1}{2}u_n + 3$ ($6 - 4/2^{n-1}$) và Fibonacci; tính đúng $\lim \frac{3n-2}{n+1} = 3$, mốc $n \ge 12$ cho $\varepsilon = 0{,}4$; kiểm chứng quy nạp 3 dạng. |
| **Pha 3 · Động cơ Tài chính CĐ 12.3** | Nhóm 3 (`FinSimple`, `FinCompound`, `FinSavings`, `FinLoan`, `FinAnnuity`, `FinCompare`). | Kiểm chứng khớp từng đồng tại Kịch bản 3 (EMI $20.528.269$ vs Gốc đều tiết kiệm $19.614$ VNĐ) và Kịch bản 4 (lãi kép lạm phát $115.436.514$ VNĐ, bài toán ngược đúng `20` tháng); kỳ cuối dư nợ bằng đúng `0`. |
| **Pha 4 · Sư phạm & Khảo thí THPT 2025+** | Nhóm 5 (6 lệnh bảng/lời giải SGK + 3 lệnh khảo thí THPT 2025+). | Bảng lịch trả nợ `head-tail` rút gọn mượt cho 360 kỳ; bản `student` không lộ đáp án; `ShortAnswer` hỗ trợ `unit-scale=1e6` chặn chặt 4 ô. |
| **Pha 5 · Đồ họa TikZ & Theme 3 Tầng** | Nhóm 6 (9 lệnh TikZ, 5 Preset Theme, Auto-Scaling chống tràn, Smart Context, Beamer overlay) & hồi quy đa engine (`LuaLaTeX`, `XeLaTeX`, `pdfLaTeX`). | Biên dịch $0$ lỗi 100% 4 Kịch bản Phần 3; dải băng $\varepsilon$ và Cobweb chính xác; biểu đồ cột chồng gốc/lãi không văng `! Dimension too large` với vốn hàng trăm triệu; `exam-bw` dùng họa tiết sắc nét. |

**Ghi chú chuyển đổi từ bản nháp v1.0:** Thống nhất toàn bộ lệnh sang chuẩn 100% Targeted/Pure Key-Value (xóa bỏ đối số vị trí nhiều ngoặc nhọn và ngoặc vuông treo cuối `[\macro]`); hợp nhất `\SeqNew*` + `\SeqAnalyze` thành một ID đối tượng duy nhất (`\SeqAP`, `\SeqGP`, `\SeqFormula`, `\SeqRecurrence`); thay thế họ getter riêng lẻ (`\SeqGetTerm`, `\FinGetPayment`...) bằng Bộ ba Dot-Notation thống nhất (`\SeqVal`, `\SeqPrint`, `\SeqGet`); bổ sung trọn vẹn Quy nạp Toán học (10.1), Đổi số tuần hoàn, Lãi đơn, Lãi kép liên tục, Quỹ rút tiền định kỳ, Bài toán tài chính ngược, So sánh phương án, Biểu đồ Cobweb, Cột chồng Gốc/Lãi, Khảo thí THPT 2025+ và Theme Engine 3 tầng độc lập (gỡ bỏ hoàn toàn phụ thuộc `cornellnote`).