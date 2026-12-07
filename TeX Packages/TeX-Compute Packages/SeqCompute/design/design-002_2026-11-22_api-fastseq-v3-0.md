# `fastSeq` (v3.0) — Đặc Tả API & Cẩm Nang Toàn Diện Dãy Số, Giới Hạn, Quy Nạp & Toán Tài Chính LaTeX

> **Thẻ Tóm Tắt Nhanh (Executive Card)** · Phiên bản đặc tả: `v3.0 (Master Specification)` · `schema_version = 3` · `22/11/2026`
>
> * **Định danh gói:** `fastseq` (Lõi số học chính xác `BigInt`/`BigRat`/`Surd`/`QuadRad` thuần `expl3`, không cần `--shell-escape`, không phụ thuộc Lua) $\cdot$ tự động tích hợp `fastseq-table-driver` (bảng số hạng, bảng sai phân, lịch trả nợ, lời giải tự luận SGK), `fastseq-exam` (Khảo thí THPT 2025+) và `fastseq-tikz-driver` (Đồ họa TikZ chuẩn Z-Order 5 lớp & Theme Engine 3 tầng độc lập).
> * **Phạm vi bao phủ toàn diện THPT & Chuyên Toán (40 lệnh chuẩn hóa):**
>   * **Toán 11 GDPT 2018:** Dãy số (đơn điệu, bị chặn), Cấp số cộng, Cấp số nhân, Xen $k$ số, Tìm tham số $m$ lập CSC/CSN, Tổng hữu hạn & Tổng sai phân, Cấp số nhân lùi vô hạn, Đổi số thập phân tuần hoàn, Ứng dụng hình học (quả bóng nảy, đa giác nội tiếp), và **6 dạng Giới hạn dãy số** kèm định nghĩa $\varepsilon - N_0$.
>   * **Bồi dưỡng HSG & Chuyên Toán:** Dãy truy hồi bậc 1 ($p u_n + f(n)$), bậc 2 (phương trình đặc trưng), phân tuyến tính ($\frac{au_n+b}{cu_n+d}$), Bảng sai phân bậc $k$ & nội suy đa thức (CSC bậc cao), Dãy con chẵn/lẻ, Định lý Weierstrass & Nguyên lý Kẹp.
>   * **Chuyên đề 10.1:** Chứng minh Quy nạp Toán học 3 bước (tổng, chia hết, bất đẳng thức, quy nạp mạnh).
>   * **Chuyên đề 12.3:** Toán Tài chính (Lãi đơn, Lãi kép rời rạc/liên tục, Lạm phát, Gửi góp đầu/cuối kỳ, Vay trả góp EMI & Gốc đều, Quỹ rút tiền định kỳ / NPV, Bài toán ngược & So sánh phương án).
>   * **Khảo thí THPT 2025+:** Tự động sinh 4 ý Đúng/Sai (`NB`, `TH`, `VD`, `VDC`) có kiểm chứng toán học & Chuẩn hóa Trả lời ngắn $\le 4$ ô ký tự.
> * **Triết lý thiết kế:** **100% Dual-Entry Key-Value (`kebab-case`)** $\cdot$ **Một ID đối tượng bất biến (Lazy Auto-Analyze)** $\cdot$ **Truy xuất Dot-Notation** $\cdot$ **Zero External Package Dependency**.

**Ví dụ 6 dòng chạy trọn vẹn từ khai báo dãy số đến khảo sát giới hạn, vẽ đồ thị dải $\varepsilon$ và lời giải SGK:**

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastseq}
\begin{document}
\SeqFormula{A}[var=n, expr={(3*n - 2)/(n + 1)}]
\SeqLimit{A}[epsilon=0.4, into=limA]
\SeqTikzPlot{A}[theme=modern-color, count=12, limit=limA, show-epsilon-band=true]
\SeqExplainLimit{limA}[style=textbook]
\end{document}
```

---

## MỤC LỤC ĐIỀU HƯỚNG 2 CẤP

* [Phần 1. Khởi động trong 60 giây & Bản đồ Toàn cảnh](#phan-1)
  * [1.1. Ba Quy tắc Vàng của Cú pháp & Hợp đồng An toàn](#muc-1-1)
  * [1.2. Sơ đồ Luồng Tư duy Dãy số & Tài chính](#muc-1-2)
  * [1.3. Chọn nhanh Lệnh theo 18 Tình huống THPT & Chuyên Toán](#muc-1-3)
  * [1.4. Master Cheat Sheet — Bảng Tra cứu Toàn bộ 40 Lệnh](#muc-1-4)
* [Phần 2. Từ điển API Người dùng Toàn diện (6 Nhóm chức năng)](#phan-2)
  * [2.1. Nhóm 1 — Cấp số cộng, Cấp số nhân, Kiểm định Tham số & Tổng dãy (6 lệnh)](#nhom-1)
  * [2.2. Nhóm 2 — Dãy Tổng quát, Truy hồi, Sai phân, Biến đổi, Giới hạn & Quy nạp (6 lệnh)](#nhom-2)
  * [2.3. Nhóm 3 — Toán Tài chính Ứng dụng — Chuyên đề 12.3 (6 lệnh)](#nhom-3)
  * [2.4. Nhóm 4 — Hệ thống Truy xuất Dot-Notation & Lược đồ Thuộc tính (3 lệnh)](#nhom-4)
  * [2.5. Nhóm 5 — Trình bày Sư phạm SGK, Lịch trả nợ & Khảo thí THPT 2025+ (9 lệnh)](#nhom-5)
  * [2.6. Nhóm 6 — Động cơ Đồ họa TikZ Chuẩn Z-Order 5 Lớp & Theme 3 Tầng (10 lệnh)](#nhom-6)
* [Phần 3. Bộ 4 Kịch bản Thực chiến Hoàn chỉnh (Có Bảng Đối chiếu Chuẩn)](#phan-3)
  * [3.1. Kịch bản 1 — CSC/CSN, Xen số, Tìm tham số $m$, Số tuần hoàn & Tổng sai phân](#mwe-1)
  * [3.2. Kịch bản 2 — Giới hạn 6 dạng, Dải $\varepsilon$, Truy hồi Cobweb, Sai phân & Quy nạp 10.1](#mwe-2)
  * [3.3. Kịch bản 3 — Ứng dụng Hình học CSN lùi vô hạn: Quả bóng nảy & Hình vuông nội tiếp](#mwe-3)
  * [3.4. Kịch bản 4 — Chuyên đề 12.3 Tài chính: Vay trả góp, Lạm phát & Khảo thí THPT 2025+](#mwe-4)
* [Phần 4. Đặc tả Kiến trúc & Triển khai Lõi (Dành cho Maintainer)](#phan-4)
  * [4.1. Kiến trúc 7 lớp (7-Layer DAG) & Động cơ Số học `BigRat` / `Surd` / `QuadRad`](#muc-4-1)
  * [4.2. Thuật toán Cốt lõi: Truy hồi, Giới hạn 6 dạng, Sai phân & Tài chính Ngược](#muc-4-2)
  * [4.3. Bảng Ánh xạ Đầy đủ 40 Lệnh Người dùng $\leftrightarrow$ Hàm Lõi `expl3`](#muc-4-3)
  * [4.4. Quy ước Dễ nhầm lẫn (Gotchas) & Danh mục Chẩn đoán Lỗi (`l3msg`)](#muc-4-4)

---

<a id="phan-1"></a>
## Phần 1. Khởi động trong 60 giây & Bản đồ Toàn cảnh

<a id="muc-1-1"></a>
### 1.1. Ba Quy tắc Vàng của Cú pháp & Hợp đồng An toàn

1. **Một chuẩn cú pháp duy nhất — Dual-Entry Key-Value (`100% kebab-case`):**
   * Mọi lệnh tính toán, truy vấn và trình bày bảng/đề thi đều hỗ trợ song song hai dạng tương đương $100\%$:
     * *Targeted Key-Value (khuyên dùng):* `\SeqCmd{<id>}[ key-1 = val-1, key-2 = val-2 ]` (hoặc `\FinCmd{<id>}[ ... ]` cho phân hệ Tài chính).
     * *Pure Key-Value:* `\SeqCmd[ id = <id>, key-1 = val-1, key-2 = val-2 ]`.
   * *Ngoại lệ gọn nhẹ cho nhóm TikZ:* $8$ lệnh vẽ hình (`\SeqTikzPlot`, `\SeqTikzCobweb`, `\SeqTikzPartialSums`, `\SeqTikzGeometric`, `\FinTikzCashFlow`, `\FinTikzBreakdown`, `\FinTikzCompare`, `\SeqTikzExportCoords`) luôn đặt ID đối tượng trong ngoặc nhọn đầu tiên `{<id>}[...]`; riêng `\SeqTikzSet[...]` chỉ nhận ngoặc vuông.
   * Có thể bỏ hoàn toàn ngoặc vuông `[...]` khi dùng mọi giá trị mặc định. Giá trị có chứa dấu phẩy (như `given={u_3=7, u_8=22}`, `terms={1,4,9,16}`) **bắt buộc bọc trong `{...}`**.

2. **Một ID Đối tượng Bất biến & Lưu đệm Lười (Single Object ID & Lazy Auto-Analyze):**
   * Khai báo dãy số hoặc phương án tài chính **một lần duy nhất** (`\SeqAP{csc1}`, `\SeqFormula{dayA}`, `\FinLoan{vay1}`). Mọi đại lượng (số hạng $u_n$, tổng $S_n$, đơn điệu, bị chặn, giới hạn, lịch trả nợ) tự động tính theo nhu cầu và lưu đệm ngay bên trong đối tượng gốc.
   * Mọi đối tượng đều **bất biến** (không ghi đè ID cũ). Các kết quả phái sinh (tìm chỉ số ngược, tính giới hạn kèm $\varepsilon$, so sánh 2 phương án vay, sinh câu Đúng/Sai) được lưu vào một ID mới qua khóa bắt buộc `into = <res-id>`.

3. **Số học Chính xác Tuyệt đối, Định danh & Fail-Before-Commit:**
   * **Zero Overflow (`BigInt` / `BigRat` / `Surd` / `QuadRad`):** Mọi số hạng và tổng cấp số (kể cả bài toán bàn cờ vua $S_{64} = 2^{64}-1$), công thức nghiệm đặc trưng căn thức và tổng sai phân đều tính chính xác tuyệt đối — không bao giờ gặp lỗi tràn 32-bit của TeX.
   * **Chuẩn hóa Tiền tệ:** Hỗ trợ nhập lãi suất phần trăm (`6.8%`, `0.75%`), phân số hoặc thập phân; kỳ cuối lịch trả nợ tự điều chỉnh chênh lệch làm tròn để dư nợ cuối bằng đúng `0`.
   * **Định danh & An toàn Giao dịch:** ID khớp `[A-Za-z][A-Za-z0-9_-]*` (không trùng 8 từ khóa cấm `na`, `inf`, `-inf`, `true`, `false`, `auto`, `all`, `none`). Lỗi đầu vào (trùng ID, sai khóa, hệ vô nghiệm khi khởi tạo CSC/CSN, lãi suất âm) dừng trước khi ghi sổ đăng ký (**Fail-Before-Commit**). Kết luận toán học hợp lệ (`divergent`, `not-found`, `non-monotone`) được lưu kèm mã `status` tường minh.

---

<a id="muc-1-2"></a>
### 1.2. Sơ đồ Luồng Tư duy Dãy số & Tài chính

```mermaid
flowchart LR
    Init["1. KHỞI TẠO ĐỐI TƯỢNG<br/>Cấp số: \SeqAP, \SeqGP, \SeqCheck, \SeqRepeatDecimal<br/>Dãy & Quy nạp: \SeqFormula, \SeqRecurrence, \SeqDiff, \SeqInduction<br/>Tài chính 12.3: \FinSimple, \FinCompound, \FinSavings, \FinLoan, \FinAnnuity"] --> Derive["2. PHÁI SINH & PHÂN TÍCH<br/>BigRat / Lũy thừa nhanh / Lịch trả nợ<br/>\SeqFindIndex, \SeqSum, \SeqTransform<br/>\SeqLimit, \FinCompare"]
    Derive --> Out1["3. TRUY XUẤT, SƯ PHẠM & ĐỀ THI<br/>\SeqVal, \SeqPrint, \SeqGet<br/>Bảng số hạng/sai phân, Lịch trả nợ, Lời giải SGK<br/>Quy nạp 3 bước & Khảo thí THPT 2025+"]
    Init --> Out2["4. ĐỒ HỌA TIKZ (Z-ORDER 5 LỚP)<br/>Đồ thị (n, u_n) & Dải epsilon, Cobweb,<br/>Tổng riêng S_n, Bóng nảy / Đa giác nội tiếp,<br/>Trục dòng tiền & Cột chồng Gốc/Lãi"]
    Derive --> Out2
```

---

<a id="muc-1-3"></a>
### 1.3. Chọn nhanh Lệnh theo 18 Tình huống THPT & Chuyên Toán

| # | Nhu cầu thực tế của Giáo viên / Học sinh THPT | Tổ hợp Lệnh Khuyên Dùng | Nhóm |
|---:|---|---|---|
| 1 | Khai báo CSC/CSN từ $(u_1, d/q)$, từ hệ 2 dữ kiện $(u_k, u_m, S_p)$ hoặc **xen $k$ số giữa $a$ và $b$** | `\SeqAP{c1}[insert={5, between={2,20}}]` $\to$ `\SeqExplainProgression{c1}` | 1 & 5 |
| 2 | Kiểm tra dãy có phải CSC/CSN không & **tìm tham số $m$ để 3 số lập thành CSC/CSN** | `\SeqCheck{ck1}[type=ap, param=m, terms={m-1, 2*m+1, m^2+3}]` | 1 |
| 3 | Đổi số thập phân vô hạn tuần hoàn ($0,(36)$, $2,1(45)$) sang phân số bằng CSN lùi vô hạn | `\SeqRepeatDecimal{r1}[value={0,(36)}]` $\to$ `\SeqExplainProgression{r1}` | 1 & 5 |
| 4 | Giải bài toán ngược: tìm $n$ sao cho $u_n = M$, $u_n > M$, $S_n = M$ hoặc $S_n \ge M$ | `\SeqFindIndex{c1}[cond={S_n >= 100}, into=idx1]` | 1 |
| 5 | Tính tổng hữu hạn & rút gọn **tổng sai phân** $\sum \frac{1}{k(k+1)}$, tổng lũy thừa, tổng CSC$\times$CSN | `\SeqSum{s1}[expr={1/(k*(k+1))}, from=1, to=99, closed-form=true]` | 1 |
| 6 | Khảo sát dãy tổng quát $u_n = f(n)$: tăng/giảm, bị chặn trên/dưới, cận & bảng số hạng | `\SeqFormula{A}[expr={(3*n-2)/(n+1)}]` $\to$ `\SeqPrintTermsTable{A}` | 2 & 5 |
| 7 | Giải giới hạn dãy số đủ **6 dạng THPT** (phân thức, liên hợp căn, mũ, tổng, kẹp, truy hồi) & mốc $N_0(\varepsilon)$ | `\SeqLimit{A}[epsilon=0.4, into=limA]` $\to$ `\SeqExplainLimit{limA}` | 2 & 5 |
| 8 | Giải dãy truy hồi bậc 1 ($p u_n + f(n)$), bậc 2 (Fibonacci), phân tuyến tính & vẽ **Cobweb** | `\SeqRecurrence{R}[init={2}, expr={1/2*u_n + 3}]` $\to$ `\SeqTikzCobweb{R}` | 2 & 6 |
| 9 | Lập **bảng sai phân bậc $k$** ($\Delta u_n, \Delta^2 u_n$) & nội suy công thức CSC bậc cao | `\SeqDiff{df1}[terms={1,4,9,16,25}]` $\to$ `\SeqPrintTermsTable{df1}` | 2 & 5 |
| 10 | Tách **dãy con chẵn/lẻ** ($u_{2n}, u_{2n-1}$), dịch chỉ số hoặc tạo dãy tổng riêng phần $S_n$ | `\SeqTransform{A}[op=subseq-even, into=A_even]` | 2 |
| 11 | Kiểm chứng & in lời giải mẫu **Quy nạp Toán học 3 bước** (Chuyên đề 10.1) | `\SeqInduction{ind1}[type=sum, lhs={k^2}, rhs={n*(n+1)*(2*n+1)/6}]` | 2 & 5 |
| 12 | Minh họa bài toán thực tế CSN lùi vô hạn: **quả bóng nảy** & **dãy hình vuông/tam giác nội tiếp** | `\SeqGP{ball}[u1=10, q=3/5]` $\to$ `\SeqTikzGeometric{ball}[mode=bouncing-ball]` | 1 & 6 |
| 13 | Tính Lãi đơn, Lãi kép rời rạc/liên tục ($Pe^{rt}$), EAR & sức mua sau lạm phát | `\FinCompound{tk1}[principal=100000000, rate=6%, years=5, inflation=3%]` | 3 |
| 14 | Giải Gửi tiết kiệm định kỳ (xuôi tìm $S_N$, ngược tìm mức gửi $M$ hoặc số tháng $N$) | `\FinSavings{sav1}[deposit=5000000, rate=0.5%, target=100000000]` | 3 |
| 15 | Lập lịch trả nợ **Vay trả góp đều (EMI)** hoặc **Gốc đều – Lãi giảm dần** (Chuyên đề 12.3) | `\FinLoan{vay1}[principal=120000000, rate=0.75%, months=6]` $\to$ `\FinPrintSchedule{vay1}` | 3 & 5 |
| 16 | Giải bài toán Quỹ rút tiền định kỳ (học bổng/hưu trí) & Hiện giá NPV | `\FinAnnuity{quy1}[principal=500000000, rate=0.6%, withdraw=6000000]` | 3 |
| 17 | So sánh 2 phương án tài chính kèm biểu đồ trực quan tiền trả / tổng lãi / dư nợ | `\FinCompare{cmp}[first=vay1, second=vay2]` $\to$ `\FinTikzCompare{cmp}` | 3 & 6 |
| 18 | Sinh **Câu Đúng/Sai 4 mức (Phần II)** & **Đáp án Trả lời ngắn $\le 4$ ô (Phần III THPT 2025+)** | `\SeqBuildTrueFalse{vay1}[into=tf1]` $\to$ `\SeqFormatShortAnswer{tk1.final_amount}[unit-scale=1e6, decimals=0]` | 5 |

---

<a id="muc-1-4"></a>
### 1.4. Master Cheat Sheet — Bảng Tra cứu Toàn bộ 40 Lệnh

| Nhóm | Lệnh API | Cú pháp chuẩn hóa | Công dụng tóm tắt |
| :--- | :--- | :--- | :--- |
| **1. Cấp số &** | [`\SeqAP`](#cmd-seqap) | `\SeqAP{c}[u1=1, d=3]` \| `[given={...}]` \| `[insert={k, between={a,b}}]` | CSC: khai báo trực tiếp, giải hệ 2 dữ kiện hoặc xen $k$ số giữa $a, b$. |
| **Tổng** | [`\SeqGP`](#cmd-seqgp) | `\SeqGP{g}[u1=4, q=1/3]` \| `[given={...}]` \| `[insert={k, between={a,b}}]` | CSN: lũy thừa nhị phân `BigRat`, giải hệ, xen $k$ số & tổng lùi vô hạn. |
| *(6 lệnh)* | [`\SeqCheck`](#cmd-seqcheck) | `\SeqCheck{ck}[type=ap \| gp, terms={...}, param=m]` | Kiểm tra CSC/CSN hoặc giải tìm tham số $m$ để 3 số lập thành CSC/CSN. |
| | [`\SeqRepeatDecimal`](#cmd-seqrepeatdecimal) | `\SeqRepeatDecimal{r}[value={0,(36)}]` | Đổi số thập phân vô hạn tuần hoàn ra phân số tối giản qua CSN lùi vô hạn. |
| | [`\SeqFindIndex`](#cmd-seqfindindex) | `\SeqFindIndex{c}[cond={u_n = 100} \| {S_n >= 500}, into=idx]` | Giải bài toán ngược tìm chỉ số $n$ cho $u_n$ hoặc $S_n$. |
| | [`\SeqSum`](#cmd-seqsum) | `\SeqSum{s}[of=c \| expr={...}, from=1, to=99, closed-form=true]` | Tính tổng hữu hạn `BigRat` & rút gọn công thức tổng sai phân/đa thức/CSC$\times$CSN. |
| **2. Dãy số,** | [`\SeqFormula`](#cmd-seqformula) | `\SeqFormula{A}[var=n, expr={(3*n-2)/(n+1)}]` | Dãy tổng quát $u_n = f(n)$ (tự khảo sát đơn điệu, bị chặn, cận & giới hạn). |
| **Truy hồi,** | [`\SeqRecurrence`](#cmd-seqrecurrence) | `\SeqRecurrence{R}[init={2}, expr={(1/2)*u_n + 3}]` | Truy hồi bậc 1 ($p u_n+f(n)$), bậc 2, phân tuyến tính; tự tìm công thức kín. |
| **Sai phân &** | [`\SeqDiff`](#cmd-seqdiff) | `\SeqDiff{df}[terms={1,4,9,16,25}, max-order=3]` | Lập bảng sai phân $\Delta^k u_n$ & nội suy công thức đa thức (CSC bậc cao). |
| **Quy nạp** | [`\SeqTransform`](#cmd-seqtransform) | `\SeqTransform{A}[op=subseq-even \| shift \| partial-sums \| combine, into=B]` | Tạo dãy con chẵn/lẻ, dãy dịch, dãy tổng $S_n$ hoặc tổ hợp 2 dãy. |
| *(6 lệnh)* | [`\SeqLimit`](#cmd-seqlimit) | `\SeqLimit{A}[epsilon=0.4, into=lim]` \| `[expr={...}, into=lim]` | Giải giới hạn 6 dạng THPT, phương pháp chuẩn SGK & tìm mốc $N_0(\varepsilon)$. |
| | [`\SeqInduction`](#cmd-seqinduction) | `\SeqInduction{ind}[type=sum \| div \| ineq \| strong, ..., base=1]` | Kiểm chứng & dựng dàn ý chứng minh Quy nạp 3 bước (Chuyên đề 10.1). |
| **3. Toán** | [`\FinSimple`](#cmd-finsimple) | `\FinSimple{f}[principal=1e8, rate=6%, years=3]` | Lãi đơn (hỗ trợ cả bài toán xuôi & giải ngược $P, r, t$). |
| **Tài chính** | [`\FinCompound`](#cmd-fincompound) | `\FinCompound{f}[principal=..., rate=6%, years=5, inflation=3%]` | Lãi kép rời rạc & liên tục ($Pe^{rt}$), EAR, sức mua lạm phát & giải ngược. |
| **CĐ 12.3** | [`\FinSavings`](#cmd-finsavings) | `\FinSavings{f}[deposit=5e6, rate=0.5%, months=36, timing=begin]` | Gửi góp định kỳ đầu/cuối kỳ (xuôi tìm $S_N$, ngược tìm $M$ hoặc $N$). |
| *(6 lệnh)* | [`\FinLoan`](#cmd-finloan) | `\FinLoan{f}[principal=1.2e8, rate=0.75%, months=6, method=...]` | Vay trả góp đều (EMI) & Gốc đều – Lãi giảm dần kèm lịch trả nợ chi tiết. |
| | [`\FinAnnuity`](#cmd-finannuity) | `\FinAnnuity{f}[principal=5e8, rate=0.6%, withdraw=6e6]` | Quỹ rút tiền định kỳ (học bổng/hưu trí), số kỳ cạn quỹ & hiện giá NPV. |
| | [`\FinCompare`](#cmd-fincompare) | `\FinCompare{cmp}[first=f1, second=f2, labels={...}]` | Đối chiếu chênh lệch tổng lãi, dòng tiền & kết luận phương án tối ưu. |
| **4. Truy xuất** | [`\SeqVal`](#cmd-seqval) | `\SeqVal{id.prop}` \| `\SeqVal[id=id.prop]` | Đọc giá trị thô $O(1)$ mở rộng hoàn toàn (trong `\edef`, `\fpeval`, TikZ). |
| *(3 lệnh)* | [`\SeqPrint`](#cmd-seqprint) | `\SeqPrint{id.prop}[fmt=auto \| frac \| dec \| surd \| money \| percent]` | Tự làm ấm Lazy Cache & in giá trị định dạng toán học / tiền tệ chuẩn SGK. |
| | [`\SeqGet`](#cmd-seqget) | `\SeqGet{id.prop}[into=\macro]` | Tự làm ấm Lazy Cache & gán cục bộ giá trị thô vào macro người dùng. |
| **5. Sư phạm** | [`\SeqPrintTermsTable`](#cmd-seqprinttermstable) | `\SeqPrintTermsTable{A}[from=1, to=8, show-sum=true]` | Bảng giá trị $(n, u_n, S_n)$ hoặc bảng tam giác sai phân $\Delta^k u_n$. |
| **& Khảo thí** | [`\SeqExplainProgression`](#cmd-seqexplainprogression) | `\SeqExplainProgression{c \| ck \| r \| idx}[style=textbook]` | Lời giải tự luận tiếng Việt cho CSC/CSN, xen số, tìm $m$, tuần hoàn & ngược. |
| *(9 lệnh)* | [`\SeqExplainLimit`](#cmd-seqexplainlimit) | `\SeqExplainLimit{A \| lim}[style=textbook, show-monotone=true]` | Lời giải tự luận khảo sát đơn điệu, bị chặn, tính $\lim u_n$ & tìm $N_0(\varepsilon)$. |
| | [`\SeqPrintInduction`](#cmd-seqprintinduction) | `\SeqPrintInduction{ind}[style=textbook \| compact]` | Xuất bài chứng minh Quy nạp Toán học 3 bước chuẩn Chuyên đề 10.1. |
| | [`\FinPrintSchedule`](#cmd-finprintschedule) | `\FinPrintSchedule{f}[rows=all \| head-tail:4,2, page-breaks=false]` | Bảng lịch trả nợ / tích lũy 6 cột chuẩn ngân hàng kèm dòng tổng. |
| | [`\FinExplainPlan`](#cmd-finexplainplan) | `\FinExplainPlan{f \| cmp}[style=textbook, show-formula=true]` | Lời giải tự luận tài chính Chuyên đề 12.3 (công thức, thay số, lạm phát). |
| | [`\SeqBuildTrueFalse`](#cmd-seqbuildtruefalse) | `\SeqBuildTrueFalse{src}[seed=0, into=tf]` | Sinh 4 mệnh đề Đúng/Sai THPT 2025+ (`NB`, `TH`, `VD`, `VDC`) có kiểm chứng. |
| | [`\SeqPrintTrueFalseItems`](#cmd-seqprinttruefalseitems) | `\SeqPrintTrueFalseItems{tf}[mode=student \| key \| solution, layout=2col]` | In 4 ý a)–d) cho bản đề học sinh, bảng đáp án hoặc bản lời giải giáo viên. |
| | [`\SeqFormatShortAnswer`](#cmd-seqformatshortanswer) | `\SeqFormatShortAnswer{id.prop}[unit-scale=1e6, decimals=0]` | Chuẩn hóa đáp án số vào tối đa 4 ô ký tự (kiểm tra chặt tràn ô). |
| **6. Đồ họa** | [`\SeqTikzSet`](#cmd-seqtikzset) | `\SeqTikzSet[theme=sgk-vietnam, bg=..., width=7.5cm]` | Cấu hình Theme & ghi đè Tầng 2 theo nhóm TeX cục bộ. |
| **TikZ** | [`\SeqTikzDefineStyle`](#cmd-seqtikzdefinestyle) | `\SeqTikzDefineStyle{Name}[preset=exam-bw, bg=..., ...]` | Đăng ký kiểu vẽ cá nhân toàn tài liệu (hỗ trợ nền `bg=` & `handwriting`). |
| *(10 lệnh)* | [`\SeqTikzPlot`](#cmd-seqtikzplot) | `\SeqTikzPlot{A}[count=12, limit=lim, show-epsilon-band=true]` | Đồ thị rời rạc $(n, u_n)$, đường tiệm cận $y=L$, dải $\varepsilon$, mốc $N_0$ & Beamer. |
| | [`\SeqTikzCobweb`](#cmd-seqtikzcobweb) | `\SeqTikzCobweb{R}[steps=6, range={0, 7}, show-arrows=true]` | Biểu đồ mạng nhện Cobweb cho dãy truy hồi $u_{n+1} = f(u_n)$ cắt $y = x$. |
| | [`\SeqTikzPartialSums`](#cmd-seqtikzpartialsums) | `\SeqTikzPartialSums{g}[count=8, show-infinite-line=true]` | Biểu đồ cột / bậc thang tổng riêng phần $S_n$ hội tụ về $S_\infty$. |
| | [`\SeqTikzGeometric`](#cmd-seqtikzgeometric) | `\SeqTikzGeometric{g}[mode=bouncing-ball \| nested-square \| nested-triangle]` | Minh họa hình học CSN lùi vô hạn chuẩn SGK Toán 11 (bóng nảy, đa giác lồng). |
| | [`\FinTikzCashFlow`](#cmd-fintikzcashflow) | `\FinTikzCashFlow{f}[max-periods=6, unit-scale=1e6]` | Sơ đồ trục thời gian dòng tiền vào/ra chuẩn Chuyên đề 12.3. |
| | [`\FinTikzBreakdown`](#cmd-fintikzbreakdown) | `\FinTikzBreakdown{vay}[unit-scale=1e6, show-balance-line=true]` | Biểu đồ cột chồng Gốc trả + Lãi trả từng kỳ kèm đường dư nợ giảm dần. |
| | [`\FinTikzCompare`](#cmd-fintikzcompare) | `\FinTikzCompare{cmp}[metric=payment \| cum-interest \| balance]` | Biểu đồ so sánh trực quan 2 phương án tài chính theo kỳ. |
| | [`\SeqTikzExportCoords`](#cmd-seqtikzexportcoords) | `\SeqTikzExportCoords{id}[prefix=p, count=10]` | Xuất tọa độ $(n, u_n)$ hoặc mốc kỳ tài chính sang `\coordinate` TikZ thuần. |

---

<a id="phan-2"></a>
## Phần 2. Từ điển API Người dùng Toàn diện (6 Nhóm chức năng)

<a id="nhom-1"></a>
### 2.1. Nhóm 1 — Cấp số cộng, Cấp số nhân, Kiểm định Tham số & Tổng dãy (6 lệnh)

<a id="cmd-seqap"></a>
#### 1. `\SeqAP` — Khai báo, Giải Hệ & Xen số cho Cấp số cộng (Arithmetic Progression)
* **Mục đích:** Tạo cấp số cộng từ $(u_1, d)$, tự động giải tìm $(u_1, d)$ từ hệ 2 phương trình theo $u_k, S_m$, hoặc giải bài toán **xen $k$ số giữa $a$ và $b$** để lập thành cấp số cộng.
* **Cú pháp chuẩn:**
  ```latex
  \SeqAP{<id>}[ u1 = <rat>, d = <rat> ]
  \SeqAP{<id>}[ given = { u_3 = 7, u_8 = 22 } ]
  \SeqAP{<id>}[ given = { u_3 + u_5 = 20, S_6 = 57 } ]
  \SeqAP{<id>}[ insert = 5, between = {2, 20} ]
  ```
* **Bảng Tham số (`l3keys`):**

| Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID | Bắt buộc | Tên đối tượng cấp số cộng. |
| `u1`, `d` | `BigRat` | — | Chế độ 1: Số hạng đầu $u_1$ và công sai $d$. |
| `given` | Danh sách 2 đẳng thức | — | Chế độ 2: Giải tuyến tính $(u_1, d)$ trên `BigRat` từ 2 hệ thức của $u_k, S_m$. |
| `insert`, `between` | Số nguyên $k \ge 1$, `{a, b}` | — | Chế độ 3: Xen $k$ số giữa $a$ và $b$ ($u_1 = a, u_{k+2} = b \Rightarrow d = \frac{b-a}{k+1}$), lưu danh sách `inserted_terms`. |
| `name` | Chữ cái | `u` | Ký hiệu tên dãy khi in công thức ($u_n$, $a_n$, ...). |

* **Ví dụ ngắn:**
  ```latex
  \SeqAP{xen1}[insert=5, between={2, 20}]
  Năm số xen vào giữa $2$ và $20$: $\SeqPrint{xen1.inserted_terms}$ (công sai $d = \SeqPrint{xen1.d}$).
  ```

---

<a id="cmd-seqgp"></a>
#### 2. `\SeqGP` — Khai báo, Giải Hệ, Xen số & Tổng vô hạn cho Cấp số nhân (Geometric Progression)
* **Mục đích:** Tạo cấp số nhân từ $(u_1, q)$, giải từ 2 dữ kiện $(u_k, u_m, S_p)$ hoặc xen $k$ số giữa $a$ và $b$; tính $u_n, S_n$ bằng lũy thừa nhị phân `BigRat` và tổng CSN lùi vô hạn $S = \frac{u_1}{1-q}$ khi $|q| < 1$.
* **Cú pháp chuẩn:**
  ```latex
  \SeqGP{<id>}[ u1 = 4, q = 1/3 ]
  \SeqGP{<id>}[ given = { u_2 = 6, u_5 = 48 }, sign = positive | negative ]
  \SeqGP{<id>}[ insert = 3, between = {2, 162}, sign = positive ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `u1`, `q` ($q \ne 0$), `given`, `insert` & `between`, `sign` (`positive` | `negative` — chọn nhánh dấu của $q$ khi $q^{2m} = c$ có 2 nghiệm đối nhau), `name` (mặc định `u`).
* **Ví dụ ngắn:**
  ```latex
  \SeqGP{csn1}[u1=4, q=1/3]
  $u_5 = \SeqPrint{csn1.term.5}$, tổng vô hạn $S = \SeqPrint{csn1.infinite_sum}$. % 4/81 và 6
  ```

---

<a id="cmd-seqcheck"></a>
#### 3. `\SeqCheck` — Kiểm định CSC/CSN & Tìm Tham số $m$ Lập CSC/CSN
* **Mục đích:** Giải trọn vẹn hai dạng toán kinh điển trong đề kiểm tra Toán 11:
  1. Kiểm tra một danh sách số cụ thể có lập thành CSC hoặc CSN hay không (trả về $d$/$q$ hoặc chỉ số vi phạm đầu tiên).
  2. Cho 3 biểu thức chứa tham số $m$ (bậc $\le 2$, ví dụ `m-1, 2*m+1, m^2+3`), tự động giải phương trình $u_1 + u_3 = 2u_2$ (CSC) hoặc $u_1 u_3 = u_2^2$ (CSN) trên `BigRat`/`QuadRad` tìm mọi giá trị thực của $m$.
* **Cú pháp chuẩn:**
  ```latex
  \SeqCheck{ck1}[ type = ap | gp | auto, terms = {2, 5, 8, 11} ]
  \SeqCheck{ck2}[ type = ap | gp, param = m, terms = {m - 1, 2*m + 1, m^2 + 3} ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `type` (`ap` | `gp` | `auto`), `terms` (danh sách $\ge 3$ số hoặc 3 biểu thức theo `param`), `param` (tên tham số cần giải, tùy chọn).
* **Ví dụ ngắn:**
  ```latex
  \SeqCheck{timM}[type=ap, param=m, terms={m - 1, 2*m + 1, m^2 + 3}]
  Giá trị $m$ thỏa mãn: $m \in \SeqPrint{timM.solutions}$. % {0; 3}
  ```

---

<a id="cmd-seqrepeatdecimal"></a>
#### 4. `\SeqRepeatDecimal` — Đổi Số Thập phân Vô hạn Tuần hoàn sang Phân số
* **Mục đích:** Biểu diễn số thập phân vô hạn tuần hoàn (`0,(36)`, `2,1(45)`, `-1,(2)`) dưới dạng tổng CSN lùi vô hạn và rút gọn thành phân số tối giản `BigRat`.
* **Cú pháp chuẩn:** `\SeqRepeatDecimal{<id>}[ value = { 0,(36) } ]`
* **Bảng Tham số (`l3keys`):** `id`, `value` (chuỗi số có chu kỳ trong ngoặc `(...)`, hỗ trợ cả `,` và `.`).

---

<a id="cmd-seqfindindex"></a>
#### 5. `\SeqFindIndex` — Bài toán Ngược Tìm Chỉ số $n$
* **Mục đích:** Giải tìm chỉ số nguyên dương $n$ (nhỏ nhất thỏa bất đẳng thức hoặc chính xác cho đẳng thức) đối với $u_n$ hoặc $S_n$ của bất kỳ dãy nào.
* **Cú pháp chuẩn:** `\SeqFindIndex{<seq-id>}[ cond = { u_n = 298 } | { S_n >= 1000 }, max-n = 10000, into = <idx-id> ]`
* **Bảng Tham số (`l3keys`):** `id`, `cond` (so sánh `=`, `<`, `<=`, `>`, `>=` trên `u_n` hoặc `S_n`), `max-n` (ngưỡng duyệt cho dãy tổng quát/truy hồi, mặc định `10000`; CSC/CSN giải giải tích trực tiếp), `into`.

---

<a id="cmd-seqsum"></a>
#### 6. `\SeqSum` — Tổng Hữu hạn Chính xác & Nhận diện Công thức Rút gọn (Telescoping / CSC$\times$CSN)
* **Mục đích:** Tính chính xác tổng $\sum_{k=a}^b u_k$ trên `BigRat`; khi bật `closed-form=true`, tự động nhận diện và xuất công thức rút gọn theo $n$ cho 3 lớp tổng quan trọng nhất của THPT & HSG: tổng đa thức ($\sum k, \sum k^2, \sum k^3$), tổng sai phân phân thức ($\sum \frac{c}{(ak+b)(ak+b+a)}$) và tổng tích CSC$\times$CSN ($\sum (ak+b)q^k$).
* **Cú pháp chuẩn:**
  ```latex
  \SeqSum{s1}[ of = csc1, from = 5, to = 15 ]
  \SeqSum{s2}[ var = k, expr = { 1/(k*(k+1)) }, from = 1, to = 99, closed-form = true ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `of` (ID dãy có sẵn) *hoặc* `expr` + `var` (mặc định `k`), `from`, `to`, `closed-form` (Boolean, mặc định `false`).

---

<a id="nhom-2"></a>
### 2.2. Nhóm 2 — Dãy Tổng quát, Truy hồi, Sai phân, Biến đổi, Giới hạn & Quy nạp (6 lệnh)

<a id="cmd-seqformula"></a>
#### 1. `\SeqFormula` — Dãy cho bởi Công thức Tổng quát $u_n = f(n)$
* **Mục đích:** Khai báo dãy tổng quát (phân thức hữu tỉ, đa thức, căn thức bậc 2/3, lũy thừa mũ, đan dấu $(-1)^n$, lượng giác bị chặn), tự động khảo sát tính đơn điệu, tính bị chặn, cận trên/dưới và giới hạn.
* **Cú pháp chuẩn:** `\SeqFormula{<id>}[ var = n, expr = { (3*n - 2)/(n + 1) }, start-index = 1 ]`
* **Bảng Tham số (`l3keys`):** `id`, `expr`, `var` (mặc định `n`), `start-index` (`1` hoặc `0`, mặc định `1`), `name` (`u`).

---

<a id="cmd-seqrecurrence"></a>
#### 2. `\SeqRecurrence` — Dãy Truy hồi Tổng quát & Tự tìm Công thức Kín
* **Mục đích:** Khai báo dãy truy hồi và tự động tìm **công thức số hạng tổng quát** (`closed_form`), phương trình đặc trưng, điểm bất động và khảo sát hội tụ theo Weierstrass cho 4 lớp truy hồi quan trọng nhất:
  1. Tuyến tính bậc 1: $u_{n+1} = p u_n + r$ và không thuần nhất $u_{n+1} = p u_n + a n + b$ hoặc $p u_n + c \alpha^n$.
  2. Tuyến tính bậc 2 hệ số hằng: $u_{n+2} = p u_{n+1} + q u_n$ (đủ nhánh nghiệm hữu tỉ phân biệt, nghiệm kép, nghiệm căn thức `QuadRad` như Fibonacci).
  3. Phân tuyến tính (Möbius): $u_{n+1} = \frac{a u_n + b}{c u_n + d}$.
  4. Truy hồi phi tuyến tổng quát $u_{n+1} = f(u_n)$ (tính chính xác số hạng, kiểm tra đơn điệu & điểm bất động để vẽ Cobweb).
* **Cú pháp chuẩn:**
  ```latex
  \SeqRecurrence{R1}[ init = {2}, expr = { (1/2)*u_n + 3 } ]
  \SeqRecurrence{Fib}[ init = {1, 1}, expr = { u_{n+1} + u_n } ]
  \SeqRecurrence{Mob}[ init = {1}, expr = { (2*u_n + 3)/(u_n + 2) } ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `init` (danh sách giá trị đầu $\{u_1\}$ hoặc $\{u_1, u_2\}$), `expr` (biểu thức dùng `u_n`, `u_{n+1}`, `n`), `closed-form` (`true`), `name` (`u`).

---

<a id="cmd-seqdiff"></a>
#### 3. `\SeqDiff` — Bảng Sai phân Bậc $k$ ($\Delta^k u_n$) & Nội suy Cấp số cộng Bậc cao
* **Mục đích:** Từ một danh sách các số hạng đầu (hoặc một đối tượng dãy), xây dựng tam giác sai phân tiến $\Delta^1 u_n = u_{n+1} - u_n$, $\Delta^2 u_n$, $\Delta^3 u_n$; nếu sai phân bậc $r$ là hằng số khác $0$, tự động nội suy chính xác **công thức đa thức bậc $r$** theo $n$ bằng công thức Newton!
* **Cú pháp chuẩn:** `\SeqDiff{<id>}[ terms = {1, 4, 9, 16, 25}, max-order = 3 ]` *(hoặc `[ of = <seq-id>, count = 6 ]`)*
* **Bảng Tham số (`l3keys`):** `id`, `terms` *hoặc* `of` + `count`, `max-order` (bậc sai phân tối đa, mặc định `3`), `start-index` (`1`).

---

<a id="cmd-seqtransform"></a>
#### 4. `\SeqTransform` — Tạo Dãy Con, Dãy Dịch & Phép toán trên Dãy số
* **Mục đích:** Tạo đối tượng dãy mới bất biến từ dãy sẵn có: tách **dãy con chỉ số chẵn** ($u_{2n}$) hoặc **lẻ** ($u_{2n-1}$) — kỹ thuật then chốt khi chứng minh dãy phân kỳ hoặc xét giới hạn dãy truy hồi dao động; dịch chỉ số ($u_{n+k}$); tạo dãy tổng riêng phần ($S_n$); hoặc ghép hai dãy ($a u_n + b v_n$, $u_n \cdot v_n$, $u_n / v_n$).
* **Cú pháp chuẩn:**
  ```latex
  \SeqTransform{A}[ op = subseq-even | subseq-odd | shift | partial-sums | diff, shift-by = 1, into = B ]
  \SeqTransform[ op = combine, first = A, second = B, expr = { 2*u_n - v_n }, into = C ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `op` (`subseq-even`, `subseq-odd`, `shift`, `partial-sums`, `diff`, `combine`), `shift-by`, `first`, `second`, `expr`, `into`.

---

<a id="cmd-seqlimit"></a>
#### 5. `\SeqLimit` — Bộ giải Giới hạn Dãy số (6 Dạng THPT) & Mốc Hội tụ $N_0(\varepsilon)$
* **Mục đích:** Tự động phân loại và giải chính xác $\lim_{n\to+\infty} u_n$ trên cả 6 dạng trọng tâm Toán 11 (phân thức hữu tỉ, liên hợp căn thức, lũy thừa mũ, tổng dãy, nguyên lý kẹp cho $\sin n / n$ & $(-1)^n / n$, và truy hồi đơn điệu bị chặn Weierstrass), đồng thời tìm mốc nguyên $N_0(\varepsilon)$ thỏa $|u_n - L| < \varepsilon \ \forall n > N_0$.
* **Cú pháp chuẩn:**
  ```latex
  \SeqLimit{<seq-id>}[ epsilon = 0.4, into = <lim-id> ]
  \SeqLimit[ expr = { sqrt(n^2 + 4*n) - n }, var = n, into = <lim-id> ]
  ```
* **Bảng Tham số (`l3keys`):** `id` *hoặc* `expr` + `var`, `epsilon` (số dương $\varepsilon > 0$ tùy chọn), `method` (`auto` | `divide-max-power` | `conjugate` | `squeeze` | `weierstrass`), `into`.

---

<a id="cmd-seqinduction"></a>
#### 6. `\SeqInduction` — Chứng minh Quy nạp Toán học (Chuyên đề 10.1)
* **Mục đích:** Kiểm chứng bước cơ sở $n = n_0$, kiểm chứng đại số bước quy nạp $n = k \Rightarrow n = k + 1$ và chuẩn bị cấu trúc bài chứng minh 3 bước chuẩn SGK cho 4 dạng: đẳng thức tổng (`sum`), chia hết (`div`), bất đẳng thức (`ineq`) và quy nạp mạnh cho dãy truy hồi bậc 2 (`strong`).
* **Cú pháp chuẩn:**
  ```latex
  \SeqInduction{ind1}[ type = sum, var = k, lhs = { k^2 }, rhs = { n*(n+1)*(2*n+1)/6 }, base = 1 ]
  \SeqInduction{ind2}[ type = div, expr = { 7^n - 1 }, divisor = 6, base = 1 ]
  \SeqInduction{ind3}[ type = ineq, lhs = { 2^n }, rel = >, rhs = { 2*n + 1 }, base = 3 ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `type` (`sum` | `div` | `ineq` | `strong`), `base` ($n_0$, mặc định `1`), `var`, `lhs`/`rhs`/`rel`, `expr`/`divisor`, `k-symbol` (`k`), `verify-up-to` (`20`).

---

<a id="nhom-3"></a>
### 2.3. Nhóm 3 — Toán Tài chính Ứng dụng — Chuyên đề 12.3 (6 lệnh)

> **Quy ước chung cho Nhóm 3 (`\Fin*`):** Mỗi lệnh tự nhận diện **bài toán xuôi** (đủ tham số đầu vào) và **bài toán ngược** (khi truyền `target = <số tiền>` và để trống đúng 1 ẩn cần tìm như `months`, `years`, `deposit`, `principal`, `rate`). Mặc định định dạng tiền tệ `VNĐ` với dấu chấm phân cách hàng nghìn (`120.000.000`), tùy chỉnh qua `currency = VND | USD | million` và `round-to = 1 | 1000 | 0.01`.

<a id="cmd-finsimple"></a>
#### 1. `\FinSimple` — Lãi đơn ($A = P(1 + rt)$)
* **Cú pháp:** `\FinSimple{<id>}[ principal = 100000000, rate = 6%, years = 3, currency = VND ]`
* **Khóa chính:** `id`, `principal`, `rate`, `years` / `months`, `target` (giải ngược), `currency`, `round-to`.

<a id="cmd-fincompound"></a>
#### 2. `\FinCompound` — Lãi kép Rời rạc, Liên tục ($P e^{rt}$) & Sức mua Lạm phát
* **Cú pháp:** `\FinCompound{<id>}[ principal = 100000000, rate = 6%, compounding = yearly | semiannual | quarterly | monthly | continuous, years = 5, inflation = 3% ]`
* **Khóa chính:** `id`, `principal`, `rate`, `rate-unit` (`yearly` | `quarterly` | `monthly`), `compounding`, `years` / `periods`, `inflation` (`0%`), `target`, `currency`, `round-to`.

<a id="cmd-finsavings"></a>
#### 3. `\FinSavings` — Gửi Tiết kiệm Định kỳ (Đầu kỳ / Cuối kỳ)
* **Cú pháp:**
  ```latex
  \FinSavings{sav1}[ deposit = 5000000, rate = 0.5%, rate-unit = monthly, months = 36, timing = begin ]
  \FinSavings{sav2}[ deposit = 5000000, rate = 0.5%, rate-unit = monthly, target = 100000000, timing = begin ]
  ```
* **Khóa chính:** `id`, `deposit`, `initial` (`0`), `rate`, `rate-unit`, `months` / `periods`, `timing` (`begin` chuẩn SGK VN | `end`), `target`, `inflation`, `currency`, `round-to`.

<a id="cmd-finloan"></a>
#### 4. `\FinLoan` — Vay Trả góp Ngân hàng (Trả đều EMI & Gốc đều – Lãi giảm dần)
* **Cú pháp:** `\FinLoan{<id>}[ principal = 120000000, rate = 0.75%, rate-unit = monthly, months = 6, method = equal-payment | equal-principal ]`
* **Khóa chính:** `id`, `principal`, `rate`, `rate-unit`, `months` / `periods`, `payment` (giải ngược tìm $N$), `method`, `currency`, `round-to`.

<a id="cmd-finannuity"></a>
#### 5. `\FinAnnuity` — Quỹ Rút tiền Định kỳ & Hiện giá NPV
* **Cú pháp:** `\FinAnnuity{<id>}[ principal = 500000000, rate = 0.6%, rate-unit = monthly, withdraw = 6000000, timing = end ]`
* **Khóa chính:** `id`, `principal`, `rate`, `rate-unit`, `withdraw`, `months` / `periods`, `timing` (`end` | `begin`), `currency`, `round-to`.

<a id="cmd-fincompare"></a>
#### 6. `\FinCompare` — So sánh 2 Phương án Tài chính
* **Cú pháp:** `\FinCompare{<cmp-id>}[ first = <fin1>, second = <fin2>, labels = {Trả đều EMI, Gốc đều} ]`
* **Khóa chính:** `id`, `first`, `second`, `labels`.

---

<a id="nhom-4"></a>
### 2.4. Nhóm 4 — Hệ thống Truy xuất Dot-Notation & Lược đồ Thuộc tính (3 lệnh)

<a id="cmd-seqval"></a>
<a id="cmd-seqprint"></a>
<a id="cmd-seqget"></a>
#### Bộ Ba Truy Xuất Chuẩn Duy Nhất (Dùng chung cho cả `\Seq*` và `\Fin*`)
* **`\SeqVal{id.prop}`** *(hoặc `\SeqVal[id=id.prop]`)*: Đọc thô $O(1)$ **mở rộng hoàn toàn (Fully Expandable)** dùng trong `\edef`, `\inteval`, `\fpeval` hoặc tọa độ TikZ. Không tự kích hoạt Lazy Cache; trả `na` nếu thiếu.
* **`\SeqPrint{id.prop}[ fmt = auto | frac | dec | surd | money | percent | list | raw, decimals = 2, decimal-mark = comma | dot, unit-scale = 1 ]`**: Tự động làm ấm Lazy Cache và in định dạng toán học / tiền tệ chuẩn SGK (`frac`: $\frac{4}{11}$; `surd`: $\frac{\sqrt{5}}{2}$; `money`: `20.528.269`; `unit-scale=1e6` đổi sang triệu đồng).
* **`\SeqGet{id.prop}[ into = \macro ]`**: Tự làm ấm Lazy Cache và gán cục bộ giá trị thô vào `\macro` theo nhóm TeX hiện hành (từ chối ghi đè 15 macro hệ thống được bảo vệ).

#### Bảng Tra Cứu Toàn Diện Thuộc Tính (`Property Schema`, `schema_version = 3`)

> **Thuộc tính chung:** Mọi đối tượng đều có `kind`, `schema_version` (`3`), `internal_uid` và `status`.

| Đối tượng (`kind`) | Thuộc tính Dot-Notation (`<id>.<property>`) | Ý nghĩa giá trị trả về |
| :--- | :--- | :--- |
| **`ap` / `gp`** | `u1`, `d` / `q`, `formula`, `sum_formula`, `term.<n>`, `sum.<n>`, `inserted_terms`, `is_convergent`, `infinite_sum`, `monotonicity` | Tham số gốc, công thức $u_n, S_n$, số hạng/tổng thứ $n$ (`BigRat`), các số xen vào & tổng lùi vô hạn. |
| **`seq-check`** | `is_ap`, `is_gp`, `detected_type`, `step`, `solutions`, `solution_count`, `first_fail_index` | Kết quả kiểm tra CSC/CSN, tập nghiệm tham số $m$ chính xác và vị trí vi phạm đầu tiên. |
| **`repeat-decimal`** | `raw`, `u1`, `q`, `fraction`, `numerator`, `denominator` | Chuỗi tuần hoàn gốc, tham số CSN tương ứng và phân số tối giản. |
| **`find-index` / `sum`** | `found`, `n`, `term_at_n`, `sum_at_n`, `value`, `from`, `to`, `closed_form`, `sum_type` | Chỉ số $n$ tìm được (bài toán ngược) hoặc giá trị tổng `BigRat` + công thức rút gọn theo $n$. |
| **`formula` / `recurrence` / `transform`** | `term.<n>`, `sum.<n>`, `closed_form`, `char_roots`, `fixed_point`, `monotonicity`, `monotone_tex`, `boundedness`, `bounded_tex`, `lower_bound`, `upper_bound`, `limit`, `limit_status` | Số hạng, công thức kín, nghiệm đặc trưng, điểm bất động, tính đơn điệu/bị chặn và giới hạn. |
| **`diff`** | `order`, `is_polynomial`, `poly_degree`, `formula`, `delta.<k>.<i>` | Bậc sai phân hằng, bậc đa thức nội suy, công thức đa thức $u_n$ và ô bảng sai phân $\Delta^k u_i$. |
| **`limit`** | `limit`, `limit_status` (`finite`/`plus-inf`/`minus-inf`/`divergent`), `limit_form`, `epsilon`, `n0`, `first_n_in_band` | Kết quả giới hạn, dạng vô định đã nhận diện và mốc $N_0(\varepsilon)$ thỏa $|u_n - L| < \varepsilon$. |
| **`induction`** | `type`, `base`, `base_ok`, `step_verified`, `base_lhs`, `base_rhs` | Kết quả kiểm chứng bước cơ sở và bước quy nạp (Chuyên đề 10.1). |
| **`fin-simple` / `fin-compound`** | `principal`, `rate`, `effective_rate`, `periods`, `final_amount`, `total_interest`, `real_value`, `solved_var`, `solved_value` | Vốn, EAR, số tiền cuối kỳ, tổng lãi, giá trị sức mua thực sau lạm phát & ẩn giải ngược. |
| **`fin-savings` / `fin-loan` / `fin-annuity`** | `principal`, `deposit` / `payment` / `withdraw`, `periods`, `final_amount`, `total_paid`, `total_interest`, `first_payment`, `last_payment`, `max_periods`, `row.<k>.begin/interest/principal/payment/end` | Toàn bộ chỉ số tài chính và từng ô của kỳ thứ $k$ trong lịch trả nợ / dòng tiền. |
| **`fin-compare`** | `interest_diff`, `final_diff`, `better_plan`, `summary_tex` | Chênh lệch tổng lãi / số dư cuối kỳ và tên phương án tối ưu hơn. |
| **`true-false`** | `source_id`, `seed`, `item_count`, `item.<i>.level`, `item.<i>.template`, `item.<i>.answer` | Bộ 4 mệnh đề Đúng/Sai THPT 2025+ ($i = 1, \dots, 4$). |

---

<a id="nhom-5"></a>
### 2.5. Nhóm 5 — Trình bày Sư phạm SGK, Lịch trả nợ & Khảo thí THPT 2025+ (9 lệnh)

<a id="cmd-seqprinttermstable"></a>
#### 1. `\SeqPrintTermsTable` — Bảng Số hạng $(n, u_n, S_n)$ & Tam giác Sai phân
* **Cú pháp:** `\SeqPrintTermsTable{<seq-or-diff-id>}[ from = 1, to = 8, show-sum = false, orientation = horizontal | vertical, fmt = frac | dec ]`
* **Hành vi:** Với dãy thường, in bảng $(n, u_n)$ kèm tùy chọn hàng/cột $S_n$; với `\SeqDiff`, tự động in bảng sai phân nhiều tầng ($u_n, \Delta u_n, \Delta^2 u_n, \dots$) nổi bật dòng hằng số!

<a id="cmd-seqexplainprogression"></a>
#### 2. `\SeqExplainProgression` — Lời giải Tự luận CSC / CSN, Xen số, Tìm $m$ & Số tuần hoàn
* **Cú pháp:** `\SeqExplainProgression{<ap | gp | ck | rd | idx-id>}[ style = textbook | compact, show-system = true ]`
* **Hành vi:** Xuất đầy đủ bước lập hệ phương trình tìm $(u_1, d/q)$, giải tìm $m$ cho 3 số lập CSC/CSN, tách chu kỳ đổi số tuần hoàn hoặc giải ngược tìm chỉ số $n$.

<a id="cmd-seqexplainlimit"></a>
#### 3. `\SeqExplainLimit` — Lời giải Khảo sát Đơn điệu, Bị chặn & Tính Giới hạn 6 Dạng
* **Cú pháp:** `\SeqExplainLimit{<seq-or-lim-id>}[ style = textbook | compact, show-monotone = true, show-epsilon = auto ]`
* **Hành vi:** Chọn đúng mẫu lời giải SGK tương ứng với dạng giới hạn (chia cho $n^k$ bậc cao nhất, nhân biểu thức liên hợp, chia cho cơ số lớn nhất, kẹp hai đầu hoặc giải phương trình điểm bất động $L = f(L)$), kèm bước giải $|u_n - L| < \varepsilon$ nếu có.

<a id="cmd-seqprintinduction"></a>
#### 4. `\SeqPrintInduction` — Xuất Chứng minh Quy nạp 3 Bước (Chuyên đề 10.1)
* **Cú pháp:** `\SeqPrintInduction{<ind-id>}[ style = textbook | compact ]`

<a id="cmd-finprintschedule"></a>
#### 5. `\FinPrintSchedule` — Bảng Lịch Trả nợ / Lịch Tích lũy Chuẩn Chuyên đề 12.3
* **Cú pháp:** `\FinPrintSchedule{<fin-id>}[ rows = all | head-tail:4,2, show-totals = true, unit-scale = 1, page-breaks = false ]`

<a id="cmd-finexplainplan"></a>
#### 6. `\FinExplainPlan` — Lời giải Tự luận Tài chính & Báo cáo So sánh
* **Cú pháp:** `\FinExplainPlan{<fin-or-cmp-id>}[ style = textbook | compact, show-formula = true, show-inflation = auto ]`

<a id="cmd-seqbuildtruefalse"></a>
<a id="cmd-seqprinttruefalseitems"></a>
<a id="cmd-seqformatshortanswer"></a>
#### 7–9. Bộ 3 Lệnh Khảo thí Đề thi Tốt nghiệp THPT 2025+
* **`\SeqBuildTrueFalse{<src-id>}[ seed = 0, into = <tf-id> ]`:** Sinh đúng 4 mệnh đề phân hóa `NB` $\to$ `TH` $\to$ `VD` $\to$ `VDC`, kiểm chứng $100\%$ bằng số học chính xác và chọn tất định qua `(seed + i - 1) mod k`.
* **`\SeqPrintTrueFalseItems{<tf-id>}[ mode = student | key | solution, layout = 1col | 2col, show-levels = false ]`:** Chế độ `student` ẩn tuyệt đối đáp án, chứng cứ và nhãn mức độ.
* **`\SeqFormatShortAnswer{<id>.<prop>}[ unit-scale = 1 | 1e6 | 1e9, decimals = auto | 0..3, decimal-mark = comma | dot, into = \macro ]`:** Làm tròn nửa ra xa $0$ trên `BigInt`, chuẩn hóa `-0` $\to$ `0`, chặn chặt chuỗi vượt quá $4$ ô ký tự.

---

<a id="nhom-6"></a>
### 2.6. Nhóm 6 — Động cơ Đồ họa TikZ Chuẩn Z-Order 5 Lớp & Theme 3 Tầng (10 lệnh)

Driver `fastseq-tikz-driver` được thiết kế chuẩn mực từ đầu với **4 bảo chứng thẩm mỹ** (rút kinh nghiệm thực tế từ hệ sinh thái `fastGraph`):
1. **Z-Order 5 Lớp Bất biến:** `Lớp 1 (Canvas/Fill/Băng ε)` $\to$ `Lớp 2 (Lưới & Trục tọa độ)` $\to$ `Lớp 3 (Đường nối / Cột / Đường giới hạn)` $\to$ `Lớp 4 (Điểm chấm rời rạc)` $\to$ `Lớp 5 (Nhãn số liệu & Chú thích có Halo)`. Không bao giờ xảy ra hiện tượng đường nét cắt ngang chữ số!
2. **Smart Context & Physical Auto-Scaling:** Tự nhận diện `\ifpgfpicture` để mở `tikzpicture` (`standalone`) hoặc `scope` (`embedded`); quy đổi toàn bộ dữ liệu tiền tệ hàng trăm triệu VNĐ sang tọa độ giấy `cm` trên `l3fp` kèm bước vạch **Nice Numbers** ($\{1, 2, 2.5, 5\} \times 10^k$), triệt tiêu $100\%$ lỗi `! Dimension too large`.
3. **Theme Engine 3 Tầng Có `bg=` & `dark-theme=`:** Cho phép theme con ghi đè tự do màu nền `bg=` (không bị khóa cứng nền preset cha), tự động đổi bảng màu tương phản cao khi `dark-theme=true`, và hỗ trợ sẵn phong cách viết tay (`handwriting-sketch`) qua `decorations.pathmorphing`.
4. **Hộp bao Cố định cho Beamer:** Chế độ `step = beamer` đặt sẵn `\useasboundingbox` kèm đệm đáy an toàn để slide không bao giờ bị giật khung hay cắt chân chữ chú thích, và tự hạ cấp mượt về bước cuối khi biên dịch trên lớp `article`.

#### Bảng 5 Chủ đề Dựng sẵn (`preset`)

| Preset | Nền (`bg`) | Điểm / Cột chính (`primary`) | Giới hạn / Lãi / Điểm nhấn (`accent`) | Bối cảnh khuyên dùng |
| :--- | :--- | :--- | :--- | :--- |
| `sgk-vietnam` *(mặc định)* | `none` (trắng) | Chấm xanh đậm, cột gốc xanh Slate | Đường $y=L$ nét đứt đỏ, băng $\varepsilon$ hồng nhạt | SGK & Giáo án Toán 11 |
| `exam-bw` | `none` (trắng) | Chấm đen đặc, cột gốc xám đậm | Đường $y=L$ đứt đậm đen, cột lãi gạch chéo `pattern` | Đề thi in photocopy đen trắng |
| `modern-color` | `#FAFBFD` | Indigo / Teal sắc nét | Cam Amber nổi bật, băng $\varepsilon$ vàng dịu | Chuyên đề màu hiện đại |
| `beamer-slide` | `none` | Chấm to `2.6pt`, nét `1.3pt`, chữ đậm | Đỏ tươi `1.8pt`, hộp bao cố định qua overlay | Slide bài giảng Beamer |
| `blueprint-dark` | `#0F172A` *(ghi đè được qua `bg=`)* | Trắng / Cyan sáng (`dark-theme=true`) | Vàng `#FACC15` / Hồng Neon, `halo` trùng `bg` | Video bài giảng nền tối |

<a id="cmd-seqtikzset"></a>
<a id="cmd-seqtikzdefinestyle"></a>
#### 1–2. `\SeqTikzSet` & `\SeqTikzDefineStyle`
* `\SeqTikzSet[ theme = <name>, bg = <color|none>, width = 7.5cm, height = 4.6cm, point-style = {...}, limit-style = {...}, bar-style = {...} ]` (cục bộ theo nhóm TeX).
* `\SeqTikzDefineStyle{<name>}[ preset = <preset>, bg = <color>, dark-theme = true|false, ... ]` (toàn tài liệu).

<a id="cmd-seqtikzplot"></a>
#### 3. `\SeqTikzPlot` — Đồ thị Điểm Rời rạc $(n, u_n)$ & Dải Hội tụ $\varepsilon$
* **Cú pháp:** `\SeqTikzPlot{<seq-id>}[ count = 12, from = 1, limit = <lim-id>, show-limit-line = auto, show-epsilon-band = false, connect-dots = false, step = all | beamer | <k>, theme = ..., width = 7.5cm, height = 4.6cm ]`

<a id="cmd-seqtikzcobweb"></a>
#### 4. `\SeqTikzCobweb` — Biểu đồ Mạng nhện (Cobweb Diagram) cho Dãy Truy hồi
* **Cú pháp:** `\SeqTikzCobweb{<rec-id>}[ steps = 6, range = {0, 7}, show-arrows = true, show-fixed-point = true, width = 6.5cm, theme = ... ]`

<a id="cmd-seqtikzpartialsums"></a>
#### 5. `\SeqTikzPartialSums` — Biểu đồ Cột / Bậc thang Tổng Riêng phần $S_n$
* **Cú pháp:** `\SeqTikzPartialSums{<seq-id>}[ count = 8, show-infinite-line = true, show-values = true, width = 7.5cm, height = 4.5cm ]`

<a id="cmd-seqtikzgeometric"></a>
#### 6. `\SeqTikzGeometric` — Trực quan hóa Ứng dụng Hình học CSN Lùi Vô hạn (SGK Toán 11)
* **Mục đích:** Vẽ trực tiếp 3 mô hình hình học kinh điển của CSN lùi vô hạn từ đối tượng `\SeqGP` (với $0 < q < 1$):
  * `mode = bouncing-ball`: Quả bóng rơi từ độ cao $h_0 = u_1$ và nảy liên tiếp $q h_0, q^2 h_0, \dots$ kèm các đường cong parabol và nhãn độ cao từng nhịp.
  * `mode = nested-square`: Dãy hình vuông lồng nhau (đỉnh hình sau là trung điểm cạnh hình trước, tỷ số diện tích $q = 1/2$).
  * `mode = nested-triangle`: Dãy tam giác đều nội tiếp liên tiếp (tỷ số diện tích $q = 1/4$).
* **Cú pháp:** `\SeqTikzGeometric{<gp-id>}[ mode = bouncing-ball | nested-square | nested-triangle, steps = 5, show-labels = true, width = 8cm, theme = ... ]`

<a id="cmd-fintikzcashflow"></a>
<a id="cmd-fintikzbreakdown"></a>
<a id="cmd-fintikzcompare"></a>
<a id="cmd-seqtikzexportcoords"></a>
#### 7–10. Nhóm Đồ họa Tài chính & Xuất Tọa độ
* **`\FinTikzCashFlow{<fin-id>}[ max-periods = 6, unit-scale = 1e6, unit-label = {tr.đ}, width = 9.5cm, theme = ... ]`**: Trục thời gian kỳ $0 \dots N$ với mũi tên vào/ra.
* **`\FinTikzBreakdown{<loan-id>}[ width = 8.5cm, height = 5cm, unit-scale = 1e6, show-balance-line = true, theme = ... ]`**: Cột chồng Gốc trả + Lãi trả từng kỳ kèm đường dư nợ giảm dần.
* **`\FinTikzCompare{<cmp-id>}[ metric = payment | cum-interest | balance, width = 8.5cm, height = 4.8cm, theme = ... ]`**: Biểu đồ so sánh 2 phương án tài chính.
* **`\SeqTikzExportCoords{<id>}[ prefix = {}, count = 10, width = ..., height = ... ]`**: Xuất tọa độ đã co giãn thành `\coordinate (<prefix><k>)` bên trong `tikzpicture`.

---

<a id="phan-3"></a>
## Phần 3. Bộ 4 Kịch bản Thực chiến Hoàn chỉnh (Có Bảng Đối chiếu Chuẩn)

Tất cả ví dụ dưới đây đều **độc lập $100\%$** (chỉ cần `\usepackage{fastseq}` và `\usepackage{fontspec}` trên `LuaLaTeX`/`XeLaTeX`, hoặc `\usepackage[T5]{fontenc}` trên `pdfLaTeX`).

<a id="mwe-1"></a>
### 3.1. Kịch bản 1 — CSC/CSN, Xen số, Tìm tham số $m$, Số tuần hoàn & Tổng sai phân

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastseq}
\begin{document}
\section*{Bài toán 1: Cấp số cộng, Cấp số nhân & Tổng sai phân (Toán 11)}

% 1. Giải hệ 2 dữ kiện CSC & bài toán xen 5 số giữa 2 và 20
\SeqAP{csc1}[given={u_3 = 7, u_8 = 22}]
\SeqAP{xen5}[insert=5, between={2, 20}]
\SeqExplainProgression{csc1}[style=textbook]
Năm số xen vào giữa $2$ và $20$: $\SeqPrint{xen5.inserted_terms}$.

% 2. Tìm tham số m để 3 số (m-1), (2m+1), (m^2+3) lập thành CSC
\SeqCheck{timM}[type=ap, param=m, terms={m - 1, 2*m + 1, m^2 + 3}]
\SeqExplainProgression{timM}[style=compact]

% 3. Đổi số thập phân vô hạn tuần hoàn 0,(36) sang phân số & tính tổng sai phân
\SeqRepeatDecimal{rd36}[value={0,(36)}]
\SeqSum{tele}[var=k, expr={1/(k*(k+1))}, from=1, to=99, closed-form=true]
Ta có $0,(36) = \SeqPrint{rd36.fraction}$ và
$\displaystyle\sum_{k=1}^{99} \frac{1}{k(k+1)} = \SeqPrint{tele.value}$
(công thức tổng quát: $S_n = \SeqPrint{tele.closed_form}$).
\end{document}
```

**Bảng đối chiếu kết quả chuẩn:** `csc1`: $u_1 = 1, d = 3, u_n = 3n-2, S_{10} = 145$ $\cdot$ `xen5`: $\{5; 8; 11; 14; 17\}$ ($d=3$) $\cdot$ `timM`: $m \in \{0; 3\}$ $\cdot$ `rd36`: $\frac{4}{11}$ $\cdot$ `tele`: $\frac{99}{100}$ ($S_n = \frac{n}{n+1}$).

---

<a id="mwe-2"></a>
### 3.2. Kịch bản 2 — Giới hạn 6 dạng, Dải $\varepsilon$, Truy hồi Cobweb, Sai phân & Quy nạp 10.1

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastseq}
\begin{document}
\section*{Bài toán 2: Giới hạn, Truy hồi Cobweb, Sai phân & Quy nạp}

% 1. Dãy phân thức & giới hạn với dải epsilon = 0.4 + giới hạn căn liên hợp
\SeqFormula{dayA}[var=n, expr={(3*n - 2)/(n + 1)}]
\SeqLimit{dayA}[epsilon=0.4, into=limA]
\SeqLimit[expr={sqrt(n^2 + 4*n) - n}, var=n, into=limCan]
\SeqTikzPlot{dayA}[theme=modern-color, count=14, limit=limA, show-epsilon-band=true]
\SeqExplainLimit{limA}[style=textbook]
Giới hạn căn thức: $\lim (\sqrt{n^2+4n}-n) = \SeqPrint{limCan.limit}$.

% 2. Truy hồi bậc 1 + Cobweb + Bảng sai phân bậc 2
\SeqRecurrence{rec1}[init={2}, expr={(1/2)*u_n + 3}]
\SeqTikzCobweb{rec1}[theme=sgk-vietnam, steps=5, range={0, 7}]
\SeqDiff{sqDiff}[terms={1, 4, 9, 16, 25}, max-order=3]
\SeqPrintTermsTable{sqDiff}
Công thức đa thức nội suy: $u_n = \SeqPrint{sqDiff.formula}$.

% 3. Chứng minh Quy nạp 3 bước (Chuyên đề 10.1)
\SeqInduction{indSq}[type=sum, var=k, lhs={k^2}, rhs={n*(n+1)*(2*n+1)/6}, base=1]
\SeqPrintInduction{indSq}[style=textbook]
\end{document}
```

**Bảng đối chiếu kết quả chuẩn:** `limA`: $\lim u_n = 3$, tăng, bị chặn $\frac{1}{2} \le u_n < 3$, `first_n_in_band = 12` $\cdot$ `limCan`: $\lim = 2$ $\cdot$ `rec1`: $u_n = 6 - \frac{4}{2^{n-1}}$, điểm bất động $L = 6$ $\cdot$ `sqDiff`: $\Delta^2 = 2$ hằng $\Rightarrow u_n = n^2$.

---

<a id="mwe-3"></a>
### 3.3. Kịch bản 3 — Ứng dụng Hình học CSN Lùi Vô hạn: Quả bóng nảy & Hình vuông Nội tiếp

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastseq}
\begin{document}
\section*{Bài toán 3: Ứng dụng Thực tế của Cấp số nhân Lùi Vô hạn}

% 1. Quả bóng thả từ độ cao 10m, mỗi lần nảy lên bằng 3/5 độ cao cũ
\SeqGP{Bong}[u1=10, q=3/5]
\SeqTikzGeometric{Bong}[mode=bouncing-ball, steps=5, width=8.5cm, theme=modern-color]
Tổng quãng đường quả bóng đi được cho đến khi dừng hẳn:
$S = h_0 \cdot \frac{1+q}{1-q} = \SeqPrint{Bong.bouncing_distance}\text{ m}$.

% 2. Dãy hình vuông nội tiếp (cạnh đầu a_1 = 4, diện tích S_1 = 16, q = 1/2)
\SeqGP{HinhVuong}[u1=16, q=1/2]
\SeqTikzGeometric{HinhVuong}[mode=nested-square, steps=5, width=5.5cm, theme=sgk-vietnam]
\SeqTikzPartialSums{HinhVuong}[count=6, show-infinite-line=true, width=6.5cm]
Tổng diện tích tất cả các hình vuông: $S_\infty = \SeqPrint{HinhVuong.infinite_sum}$.
\end{document}
```

**Bảng đối chiếu kết quả chuẩn:** Quả bóng nảy: $h_0 = 10, q = \frac{3}{5} \Rightarrow S = 40\text{ m}$ $\cdot$ Dãy hình vuông nội tiếp: $S_1 = 16, q = \frac{1}{2} \Rightarrow S_\infty = 32$.

---

<a id="mwe-4"></a>
### 3.4. Kịch bản 4 — Chuyên đề 12.3 Tài chính: Vay Trả góp, Lạm phát & Khảo thí THPT 2025+

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastseq}
\begin{document}
\section*{Bài toán 4: Vay 120.000.000 VNĐ trong 6 tháng (0,75\%/tháng) & Khảo thí 2025+}

\FinLoan{vayDeu}[principal=120000000, rate=0.75%, rate-unit=monthly, months=6, method=equal-payment]
\FinLoan{vayGoc}[principal=120000000, rate=0.75%, rate-unit=monthly, months=6, method=equal-principal]
\FinCompare{ssVay}[first=vayDeu, second=vayGoc, labels={Trả đều EMI, Gốc đều}]

\FinPrintSchedule{vayDeu}[show-totals=true]
\FinTikzBreakdown{vayDeu}[theme=modern-color, unit-scale=1e6, show-balance-line=true]
\FinTikzCompare{ssVay}[theme=exam-bw, metric=payment]

% Lãi kép 100 triệu (6%/năm, 5 năm) kèm lạm phát 3%/năm & Gửi góp ngược tìm số tháng
\FinCompound{tk1}[principal=100000000, rate=6%, years=5, inflation=3%]
\FinSavings{sav1}[deposit=5000000, rate=0.5%, rate-unit=monthly, target=100000000, timing=begin]

\SeqBuildTrueFalse{vayDeu}[seed=2026, into=tfFin]
\SeqPrintTrueFalseItems{tfFin}[mode=student, layout=2col]
\SeqPrintTrueFalseItems{tfFin}[mode=solution, show-levels=true]

Đáp án Phần III — Số tiền cuối kỳ của \texttt{tk1} (triệu đồng):
\fbox{\textbf{\SeqFormatShortAnswer{tk1.final_amount}[unit-scale=1e6, decimals=0]}} ;
Số tháng gửi góp tối thiểu:
\fbox{\textbf{\SeqFormatShortAnswer{sav1.periods}}}.
\end{document}
```

**Bảng đối chiếu kết quả chuẩn:** `vayDeu` (EMI): trả đều $\approx 20.528.269$ VNĐ/tháng, tổng lãi $\approx 3.169.614$ VNĐ $\cdot$ `vayGoc` (Gốc đều): tổng lãi chính xác $3.150.000$ VNĐ (tiết kiệm $\approx 19.614$ VNĐ) $\cdot$ `tk1`: $133.822.558$ VNĐ (`134` triệu), sức mua thực $115.436.514$ VNĐ $\cdot$ `sav1`: tối thiểu `20` tháng.

---

<a id="phan-4"></a>
## Phần 4. Đặc tả Kiến trúc & Triển khai Lõi (Dành cho Maintainer)

<a id="muc-4-1"></a>
### 4.1. Kiến trúc 7 lớp (7-Layer DAG) & Động cơ Số học `BigRat` / `Surd` / `QuadRad`

| Tầng | Trách nhiệm cốt lõi | Phụ thuộc |
| :--- | :--- | :--- |
| **L0 · Kernel** | `BigInt` cơ số $10^4$, GCD lớn, `BigRat` (`p/q`), lũy thừa nhị phân $O(\log n)$, `Surd` ($\frac{a\sqrt{b}}{c}$), `QuadRad` ($a + b\sqrt{d}$), làm tròn half-away-from-zero, PRNG tất định | TeX, `expl3` |
| **L1 · Parser** | Dual-entry `l3keys` dispatcher, parser biểu thức $f(n)$ & truy hồi, parser `given={...}`, số tuần hoàn `a,b(c)`, lãi suất `%` | L0 |
| **L2 · Object Store** | Sổ đăng ký ID toàn cục (`l3prop`), Atomic Commit (Fail-Before-Commit), `internal_uid`, bộ đệm Lazy Cache | L0 |
| **L3 · Data Services** | Động cơ `ClosedForm` (truy hồi bậc 1, 2, phân tuyến tính), `DiffEngine` (sai phân Newton), `LimitClassifier` (6 dạng), `Amortization` (lịch dòng tiền) | L0, L2 |
| **L4 · Solver Engines** | 7 bộ giải độc lập: `Progressions`, `CheckParam`, `SumsAndTelescoping`, `RecurrenceAndDiff`, `LimitEngine`, `InductionVerifier`, `FinanceEngine` | L0, L2, L3 |
| **L5 · Data Contract** | Kiểm tra kiểu, truy vấn Dot-Notation (`schema_version=3`), xuất bản ghi cấu trúc thuần (không chứa tiếng Việt/TikZ) | L2, L3, L4 |
| **L6 · Frontend & Drivers** | 40 lệnh LaTeX2e (`\Seq...`/`\Fin...`), `fastseq-table-driver`, `fastseq-exam` (THPT 2025+), `fastseq-tikz-driver` (Z-Order 5 lớp & Theme 3 tầng) | L1, L5 |

<a id="muc-4-2"></a>
### 4.2. Thuật toán Cốt lõi: Truy hồi, Giới hạn 6 dạng, Sai phân & Tài chính Ngược

* **Nhận diện & Rút gọn Tổng (`SumsAndTelescoping`):**
  1. Đa thức bậc $\le 3$ theo $k$: dùng trực tiếp công thức Faulhaber chính xác trên `BigRat` ($\sum k, \sum k^2, \sum k^3$).
  2. Phân thức $\frac{c}{(ak+b)(ak+b+ra)}$ ($r \in \{1, 2, 3\}$): tách thành $\frac{c}{ra}\left(\frac{1}{ak+b} - \frac{1}{ak+b+ra}\right)$ và khử liên tiếp để xuất công thức kín $S_n$.
  3. Tích CSC$\times$CSN $\sum (ak+b)q^k$: nhân $(1-q)S_n$ để rút gọn về tổng CSN chính xác.
* **Giải Truy hồi Đa lớp (`RecurrenceEngine`):**
  * Bậc 1 không thuần nhất $u_{n+1} = p u_n + (an+b)$: giải hệ số bất định tìm nghiệm riêng $u_n^* = An + B$ (hoặc $An^2+Bn$ khi $p=1$) trên `BigRat`.
  * Bậc 2 $u_{n+2} = p u_{n+1} + q u_n$: tính $\Delta = p^2 + 4q$ trên `BigRat`, biểu diễn nghiệm đặc trưng bằng `BigRat` hoặc `QuadRad` để xuất công thức Binet chính xác (ví dụ Fibonacci).
  * Phân tuyến tính $u_{n+1} = \frac{au_n+b}{cu_n+d}$: giải phương trình điểm bất động $cx^2 + (d-a)x - b = 0$; khi có 2 nghiệm phân biệt $\alpha, \beta$ đặt $v_n = \frac{u_n - \alpha}{u_n - \beta}$ (CSN), khi nghiệm kép $\alpha$ đặt $v_n = \frac{1}{u_n - \alpha}$ (CSC).
* **Phân loại Giới hạn 6 Dạng THPT (`LimitEngine`):** Tự động phân tách AST của $f(n)$ thành: (1) phân thức đa thức $\to$ so sánh bậc tử/mẫu; (2) hiệu chứa căn $\sqrt{P(n)} - Q(n)$ $\to$ nhân liên hợp đại số; (3) phân thức lũy thừa mũ $\to$ chia cho cơ số lớn nhất; (4) tổng dãy $\to$ rút gọn trước rồi lấy giới hạn; (5) lượng giác/đan dấu chia đa thức $\to$ nguyên lý kẹp; (6) dãy truy hồi $\to$ kiểm tra đơn điệu & giải phương trình điểm bất động.
* **Thuật toán Tài chính Ngược (`FinanceEngine`):** Tìm $N$ bằng công thức logarit trên `l3fp` rồi kiểm định xác nhận trực tiếp tại $\lfloor N \rfloor$ và $\lceil N \rceil$ bằng mô phỏng dòng tiền thực tế để chống sai số làm tròn biên; tìm lãi suất $r$ bằng Newton–Raphson có kẹp khoảng (bracketed Newton) hội tụ $< 10^{-12}$ trong $\le 12$ bước.

<a id="muc-4-3"></a>
### 4.3. Bảng Ánh xạ Đầy đủ 40 Lệnh Người dùng $\leftrightarrow$ Hàm Lõi `expl3`

| Nhóm | Lệnh Công khai (`LaTeX2e`) | Entry Point Lõi (`expl3`) | Module Nguồn |
| :--- | :--- | :--- | :--- |
| **1. Cấp số &** | `\SeqAP` / `\SeqGP` | `\fastseq_ap_new:nn`, `\fastseq_gp_new:nn` | `fastseq-prog.sty` |
| **Tổng** | `\SeqCheck` / `\SeqRepeatDecimal` | `\fastseq_check_run:nn`, `\fastseq_repeat_decimal:nn` | `fastseq-prog.sty` |
| | `\SeqFindIndex` / `\SeqSum` | `\fastseq_find_index:nn`, `\fastseq_sum_run:nn` | `fastseq-sum.sty` |
| **2. Dãy số,** | `\SeqFormula` / `\SeqRecurrence` | `\fastseq_formula_new:nn`, `\fastseq_recurrence_new:nn` | `fastseq-general.sty`, `fastseq-recurrence.sty` |
| **Truy hồi &** | `\SeqDiff` / `\SeqTransform` | `\fastseq_diff_run:nn`, `\fastseq_transform_run:nn` | `fastseq-diff.sty` |
| **Quy nạp** | `\SeqLimit` / `\SeqInduction` | `\fastseq_limit_analyze:nn`, `\fastseq_induction_new:nn` | `fastseq-limit.sty`, `fastseq-induction.sty` |
| **3. Tài chính** | `\FinSimple` / `\FinCompound` | `\fastseq_fin_simple:nn`, `\fastseq_fin_compound:nn` | `fastseq-finance.sty` |
| **CĐ 12.3** | `\FinSavings` / `\FinLoan` | `\fastseq_fin_savings:nn`, `\fastseq_fin_loan:nn` | `fastseq-finance.sty` |
| | `\FinAnnuity` / `\FinCompare` | `\fastseq_fin_annuity:nn`, `\fastseq_fin_compare:nn` | `fastseq-finance.sty` |
| **4. Truy xuất** | `\SeqVal` / `\SeqPrint` / `\SeqGet` | `\fastseq_query_value:n`, `_print:nn`, `_get:nn` | `fastseq-access.sty` |
| **5. Sư phạm** | `\SeqPrintTermsTable` / `\SeqExplainProgression` | `\fastseq_print_terms_table:nn`, `_explain_progression:nn` | `fastseq-table-driver.sty` |
| **& Khảo thí** | `\SeqExplainLimit` / `\SeqPrintInduction` | `\fastseq_explain_limit:nn`, `_print_induction:nn` | `fastseq-table-driver.sty` |
| | `\FinPrintSchedule` / `\FinExplainPlan` | `\fastseq_fin_print_schedule:nn`, `_explain_plan:nn` | `fastseq-table-driver.sty` |
| | `\SeqBuildTrueFalse` / `_Print...` / `_ShortAnswer` | `\fastseq_exam_build_tf:nn`, `_print_tf:nn`, `_short_answer:nn` | `fastseq-exam.sty` |
| **6. Đồ họa** | `\SeqTikzSet` / `\SeqTikzDefineStyle` | `\fastseq_tikz_set:n`, `_style_define:nn` | `fastseq-tikz-themes.code.tex` |
| **TikZ** | `\SeqTikzPlot` / `\SeqTikzCobweb` | `\fastseq_tikz_plot:nn`, `_cobweb:nn` | `fastseq-tikz-driver.sty` |
| | `\SeqTikzPartialSums` / `\SeqTikzGeometric` | `\fastseq_tikz_partial_sums:nn`, `_geometric:nn` | `fastseq-tikz-driver.sty` |
| | `\FinTikzCashFlow` / `\FinTikzBreakdown` | `\fastseq_tikz_cashflow:nn`, `_breakdown:nn` | `fastseq-tikz-driver.sty` |
| | `\FinTikzCompare` / `\SeqTikzExportCoords` | `\fastseq_tikz_compare:nn`, `_export_coords:nn` | `fastseq-tikz-driver.sty` |

<a id="muc-4-4"></a>
### 4.4. Quy ước Dễ nhầm lẫn (Gotchas) & Danh mục Chẩn đoán Lỗi (`l3msg`)

* **Gotchas cần nhớ:** (1) Bọc `{...}` quanh mọi giá trị có dấu phẩy (`given={...}`, `terms={...}`, `between={2,20}`); (2) `\SeqVal` không tự warm Lazy Cache (dùng `\SeqPrint`/`\SeqGet` nếu cần auto-warm); (3) `\SeqFormatShortAnswer` cho bài toán tiền tệ hàng trăm triệu nên truyền `unit-scale=1e6, decimals=0` để vừa khung 4 ô; (4) 8 lệnh vẽ TikZ luôn đặt `{<id>}` ở đối số đầu.
* **Mã lỗi chuẩn `l3msg` (20 mã):** `conflicting-id`, `missing-id`, `invalid-id`, `duplicate-id`, `unknown-id`, `wrong-object-kind`, `unknown-key`, `missing-required-key`, `incompatible-option`, `invalid-number-format`, `division-by-zero`, `unsolvable-system`, `ambiguous-gp-sign`, `non-convergent-gp`, `invalid-recurrence-init`, `negative-finance-param`, `insufficient-tf-candidates`, `short-answer-overflow`, `protected-macro-target`, `tikz-invalid-context`.