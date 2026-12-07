# `fastTrig` (v2.0) — Đặc Tả API & Cẩm Nang Toàn Diện Lượng Giác & Hệ Thức Lượng LaTeX

> **Thẻ Tóm Tắt Nhanh (Executive Card)** · Phiên bản đặc tả: `v2.0 (Master Specification)` · `schema_version = 2` · `20/11/2026`
>
> * **Định danh gói:** `fasttrig` (Lõi số học góc chính xác `RatPi` & căn thức `Radical` thuần `expl3`) $\cdot$ tự động tích hợp `fasttrig-table-driver` (bảng giá trị đặc biệt, lời giải tự luận SGK, khảo thí 2025+) và `fasttrig-tikz-driver` (Đường tròn lượng giác, Cung xoắn ốc, Đồ thị sóng $\pi$-ticks, Hình tam giác & Theme Engine 3 tầng độc lập).
>
> * **Phạm vi bao phủ (35 lệnh chuẩn hóa):** Trọn vẹn **Tỉ số lượng giác & Hệ thức lượng tam giác** (Lớp 9–10), **Góc – Cung lượng giác & Công thức biến đổi** (Lớp 11), **Hàm số, Phương trình & Bất phương trình lượng giác** (cơ bản, bậc nhất $a\sin x + b\cos x = c$, bậc hai, đẳng cấp, hợp/loại nghiệm trên đường tròn đơn vị, lọc & tính tổng nghiệm trên đoạn), và **Khảo thí Quốc gia THPT 2025+** (Phần II Đúng/Sai & Phần III Trả lời ngắn $\le 4$ ô).
>
> * **Triết lý thiết kế:** **100% Targeted/Pure Key-Value (`kebab-case`)** $\cdot$ **Một ID đối tượng bất biến (Lazy Auto-Analyze)** $\cdot$ **Truy xuất Dot-Notation** $\cdot$ **Độc lập hoàn toàn (Zero External Package Dependency)**.

**Ví dụ 6 dòng chạy trọn vẹn từ giải phương trình lượng giác có ĐKXĐ đến hình vẽ đường tròn & lời giải:**

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fasttrig}
\begin{document}
\TrigSolveEq{eq1}[expr={cos(3*x) = 0}, var=x]
\TrigExcludeRoots{eq1}[exclude={pi/2 + k*pi}, into=sol1]
\TrigFilterDomain{sol1}[interval={[0, 2*pi]}, into=dom1]
\TrigTikzUnitCircle{sol1}[theme=modern-color, connect-polygon=true, show-projections=true]
\TrigExplainEq{sol1}[domain=dom1]
\end{document}
```

---

## MỤC LỤC ĐIỀU HƯỚNG 2 CẤP

* [Phần 1. Khởi động trong 60 giây & Bản đồ Toàn cảnh](#phan-1)
  * [1.1. Quy tắc cú pháp, Định danh & Hợp đồng lỗi](#muc-1-1)
  * [1.2. Sơ đồ luồng làm việc thống nhất](#muc-1-2)
  * [1.3. Chọn nhanh lệnh theo 14 tình huống sư phạm & đề thi](#muc-1-3)
  * [1.4. Master Cheat Sheet — Bảng tra cứu toàn bộ 35 lệnh](#muc-1-4)
* [Phần 2. Từ điển API Người dùng Toàn diện (7 Nhóm chức năng)](#phan-2)
  * [2.1. Nhóm 1 — Góc Lượng giác, Quy đổi & Giá trị Căn thức Chính xác (4 lệnh)](#nhom-1)
  * [2.2. Nhóm 2 — Công thức Biến đổi, Hệ thức Lượng Tam giác & Hàm số Sóng (3 lệnh)](#nhom-2)
  * [2.3. Nhóm 3 — Giải Phương trình, Bất phương trình & Khai báo Họ nghiệm (3 lệnh)](#nhom-3)
  * [2.4. Nhóm 4 — Đại số Họ nghiệm: Hợp nghiệm, Loại ĐKXĐ & Lọc trên Miền (3 lệnh)](#nhom-4)
  * [2.5. Nhóm 5 — Truy xuất Thuộc tính Dot-Notation & Lược đồ Dữ liệu (3 lệnh)](#nhom-5)
  * [2.6. Nhóm 6 — Trình bày Sư phạm SGK, Lời giải Tự luận & Khảo thí THPT 2025+ (9 lệnh)](#nhom-6)
  * [2.7. Nhóm 7 — Động cơ Đồ họa TikZ Độc lập & Theme Engine 3 Tầng (10 lệnh)](#nhom-7)
* [Phần 3. Bộ 4 Kịch bản Thực chiến Hoàn chỉnh (Có Bảng Đối chiếu Kết quả)](#phan-3)
  * [3.1. Kịch bản 1 — Phương trình có ĐKXĐ, Hợp/Loại nghiệm, Tổng nghiệm & Khảo thí THPT 2025+](#mwe-1)
  * [3.2. Kịch bản 2 — Phương trình $a\sin x + b\cos x = c$, Bất phương trình & Đồ thị sóng $\pi$-ticks](#mwe-2)
  * [3.3. Kịch bản 3 — Tính giá trị từ 1 tỉ số lượng giác, Cung liên kết & Bảng giá trị đặc biệt](#mwe-3)
  * [3.4. Kịch bản 4 — Hệ thức lượng Tam giác (Lớp 10): Định lý Cosin, Sin, Heron & Hình vẽ](#mwe-4)
* [Phần 4. Đặc tả Kiến trúc & Triển khai Lõi (Dành cho Maintainer)](#phan-4)
  * [4.1. Kiến trúc 7 lớp (7-Layer DAG) & Động cơ Số học `RatPi` / `Radical`](#muc-4-1)
  * [4.2. Cấu trúc Dữ liệu Nội bộ, Thuật toán Hợp/Loại nghiệm & Dàn nhãn Đường tròn](#muc-4-2)
  * [4.3. Bảng Ánh xạ Đầy đủ 35 Lệnh Người dùng $\leftrightarrow$ Hàm Lõi `expl3`](#muc-4-3)
  * [4.4. Lộ trình Triển khai 5 Pha, Tiêu chí Nghiệm thu & Chuyển đổi từ v1.0](#muc-4-4)

---

<a id="phan-1"></a>
## Phần 1. Khởi động trong 60 giây & Bản đồ Toàn cảnh

<a id="muc-1-1"></a>
### 1.1. Quy tắc cú pháp, Định danh & Hợp đồng lỗi

1. **Một chuẩn cú pháp duy nhất (Dual-Entry Key-Value, 100% `kebab-case`):**
   * Mọi lệnh thao tác trên đối tượng đều hỗ trợ song song hai dạng tương đương 100%:
     * *Targeted Key-Value (khuyên dùng):* `\TrigCmd{<id>}[ key-1 = val-1, key-2 = val-2 ]`
     * *Pure Key-Value:* `\TrigCmd[ id = <id>, key-1 = val-1, key-2 = val-2 ]`
   * Với lệnh truy xuất (`\TrigVal`, `\TrigPrint`, `\TrigGet`), đích là đường dẫn thuộc tính `{id.prop}` hoặc `[id=id.prop]`. Các lệnh cấu hình toàn cục (`\TrigTikzSet[...]`) chỉ nhận `[...]`.
   * Có thể bỏ hoàn toàn cặp ngoặc vuông `[...]` khi dùng mọi giá trị mặc định. Danh sách chứa dấu phẩy phải bọc trong ngoặc nhọn `{...}`. Tuyệt đối không dùng đối số vị trí chồng chéo `{...}{...}{...}` hay ngoặc vuông treo cuối `[\macro]`.

2. **Một ID đối tượng bất biến & Phân tích lười (Single Object ID & Lazy Cache):**
   * Khai báo đối tượng một lần duy nhất (`\TrigAngle{a1}`, `\TrigSolveEq{eq1}`, `\TrigTriangle{T1}`, `\TrigWave{W1}`). Mọi thuộc tính phái sinh (góc phần tư, giá trị căn thức, điểm ngọn trên $[0, 2\pi)$, diện tích, bán kính $R, r$) được tự động tính theo nhu cầu và lưu đệm ngay bên trong đối tượng.
   * Các phép biến đổi tiếp nối (hợp nghiệm, loại ĐKXĐ, lọc trên đoạn $[a,b]$, sinh câu hỏi Đúng/Sai) nhận trực tiếp ID nguồn và lưu kết quả mới qua khóa bắt buộc `into = <res-id>`.

3. **Số học Chính xác `RatPi` / `Radical`, Định danh & Hợp đồng Lỗi:**
   * **Zero Drift trên đường tròn đơn vị:** Mọi góc đặc biệt lưu dưới dạng $\alpha = \frac{p}{q}\pi$ tối giản ($q > 0, \gcd(|p|, q) = 1$). So sánh trùng điểm ngọn ($\alpha_1 \equiv \alpha_2 \pmod{2\pi}$), hợp họ nghiệm và loại ĐKXĐ thực hiện **hoàn toàn bằng số học phân số nguyên chính xác**, loại bỏ 100% lỗi mất nghiệm hay loại nhầm nghiệm do sai số dấu phẩy động.
   * **Căn thức chính xác (`Radical`):** Mọi bội của $\frac{\pi}{12}$ ($15^\circ$) và mọi tam giác có dữ kiện hữu tỉ/căn bậc hai tự động xuất biểu thức căn thức rút gọn chính xác (như $-\frac{\sqrt{3}}{2}$, $\frac{\sqrt{6}-\sqrt{2}}{4}$, $\frac{7\sqrt{3}}{3}$).
   * **Quy ước Định danh & Lỗi (Fail-Before-Commit):** ID tuân theo `[A-Za-z][A-Za-z0-9_-]*` (phân biệt hoa–thường), dùng chung sổ đăng ký trong phiên biên dịch. Trùng ID, khóa lạ, thiếu khóa bắt buộc hoặc dữ kiện tam giác vi phạm bất đẳng thức tam giác đều báo lỗi và **dừng trước khi ghi sổ đăng ký**. Kết luận toán học hợp lệ như phương trình vô nghiệm (`no-solution`), nghiệm đúng mọi $x$ (`identity`), hoặc giá trị không xác định (`undefined` tại $\tan\frac{\pi}{2}$) được lưu kèm mã `status` tường minh.

<a id="muc-1-2"></a>
### 1.2. Sơ đồ luồng làm việc thống nhất

```mermaid
flowchart LR
    Init["1. KHỞI TẠO & PHÂN TÍCH<br/>Góc: \TrigAngle, \TrigFromValue, \TrigReduce<br/>Công thức & Tam giác: \TrigIdentity, \TrigTriangle<br/>Hàm & PT/BPT: \TrigWave, \TrigSolveEq, \TrigSolveIneq"] --> Alg["2. ĐẠI SỐ HỌ NGHIỆM (RatPi)<br/>\TrigCombineRoots (Hợp nghiệm)<br/>\TrigExcludeRoots (Loại ĐKXĐ)<br/>\TrigFilterDomain (Lọc trên [a,b])"]
    Init --> Out1["3. TRUY XUẤT, SƯ PHẠM & ĐỀ THI<br/>\TrigVal, \TrigPrint, \TrigGet<br/>Bảng giá trị, Lời giải PT/Tam giác<br/>Đúng/Sai & Trả lời ngắn 2025+"]
    Alg --> Out1
    Init --> Out2["4. ĐỒ HỌA TIKZ & THEME 3 TẦNG<br/>\TrigTikzUnitCircle (Điểm, Cung, Xoắn ốc)<br/>\TrigTikzDrawWave (Lưới bội pi)<br/>\TrigTikzDrawTriangle (Hệ thức lượng)"]
    Alg --> Out2
```

<a id="muc-1-3"></a>
### 1.3. Chọn nhanh lệnh theo 14 tình huống sư phạm & đề thi

| \# | Nhu cầu thực tế của Giáo viên khi soạn giáo án / đề thi | Tổ hợp Lệnh Khuyên Dùng | Nhóm |
| ---: | :--- | :--- | :---: |
| 1 | Phân tích một góc lượng giác (rad/độ), quy đổi độ $\leftrightarrow$ rad và tính $\sin, \cos, \tan, \cot$ chính xác | `\TrigAngle{g1}[angle={-7*pi/6}]` $\to$ `\TrigPrint{g1.sin}` | 1 & 5 |
| 2 | Biết 1 giá trị lượng giác (vd $\sin\alpha = 3/5$, $\alpha \in (\frac{\pi}{2}, \pi)$), tính các giá trị còn lại & biểu thức | `\TrigFromValue{v1}[given={sin=3/5}, quadrant=2, eval={sin(2*a)}]` | 1 |
| 3 | Rút gọn biểu thức cung liên kết (bù, phụ, đối, hơn kém $\pi$, hơn kém $\frac{\pi}{2}$) kèm giải thích | `\TrigReduce{r1}[expr={sin(pi/2 + x) - cos(pi - x)}]` $\to$ `\TrigExplainAngle{r1}` | 1 & 6 |
| 4 | In bảng giá trị lượng giác các góc đặc biệt chuẩn SGK (có cả độ, radian & dấu `||` kỳ dị) | `\TrigPrintValueTable[angles={0, pi/6, pi/4, pi/3, pi/2, pi}]` | 6 |
| 5 | Biến đổi công thức (cộng, nhân đôi, hạ bậc, tích $\leftrightarrow$ tổng) & đưa $a\sin x + b\cos x$ về dạng $R\sin(x+\varphi)$ | `\TrigIdentity{id1}[op=harmonic, expr={sin(x) + sqrt(3)*cos(x)}]` | 2 |
| 6 | Giải tam giác (Lớp 9–10: Cosin, Sin, Heron, $R, r, h_a, m_a$), in lời giải & vẽ hình tam giác | `\TrigTriangle{T1}[b=8, c=5, A=60deg]` $\to$ `\TrigTikzDrawTriangle{T1}` | 2 & 7 |
| 7 | Khảo sát hàm sóng $y = A\sin(\omega x + \varphi) + d$ và vẽ đồ thị có trục chia vạch bội phân số $\pi$ | `\TrigWave{W1}[expr={2*sin(x + pi/3)}]` $\to$ `\TrigTikzDrawWave{W1}` | 2 & 7 |
| 8 | Giải phương trình lượng giác (cơ bản, bậc nhất $a\sin+b\cos=c$, bậc hai, đẳng cấp) | `\TrigSolveEq{eq1}[expr={sin(x) + sqrt(3)*cos(x) = sqrt(2)}]` | 3 |
| 9 | Hợp nhiều họ nghiệm trên đường tròn thành dạng tối giản nhất (phát hiện điểm ngọn cách đều) | `\TrigCombineRoots{c1}[families={pi/6+k*pi, 5*pi/6+k*pi, pi/2+k*pi}]` | 4 |
| 10 | Loại nghiệm vi phạm ĐKXĐ & đánh dấu dấu gạch chéo $\times$ đỏ trực quan trên đường tròn | `\TrigExcludeRoots{eq1}[exclude={pi/2+k*pi}, into=sol1]` $\to$ `\TrigTikzUnitCircle{sol1}` | 4 & 7 |
| 11 | Đếm số nghiệm, liệt kê và tính **tổng các nghiệm** thuộc đoạn $[a, b]$ | `\TrigFilterDomain{sol1}[interval={[0, 2*pi]}, into=dom1]` $\to$ `\TrigPrint{dom1.sum}` | 4 & 5 |
| 12 | Giải bất phương trình lượng giác cơ bản & tô đậm cung nghiệm mở/đóng trên đường tròn | `\TrigSolveIneq{iq1}[expr={sin(x) > 1/2}]` $\to$ `\TrigTikzUnitCircle{iq1}` | 3 & 7 |
| 13 | Vẽ cung lượng giác xoắn ốc minh họa góc quay lớn hơn $2\pi$ hoặc trục tiếp tuyến $\tan/\cot$ | `\TrigTikzDirectedArc[start=0, end={13*pi/6}, spiral=true]` | 7 |
| 14 | Tự động sinh Câu Đúng/Sai 4 mức (Phần II) & Đáp án Trả lời ngắn $\le 4$ ô (Phần III) | `\TrigBuildTrueFalse{sol1}[domain=dom1, into=tf1]` $\to$ `\TrigFormatShortAnswer{dom1.count}` | 6 |

<a id="muc-1-4"></a>
### 1.4. Master Cheat Sheet — Bảng tra cứu toàn bộ 35 lệnh

| Nhóm | Lệnh API | Cú pháp chuẩn hóa (Targeted Key-Value) | Công dụng tóm tắt |
| :--- | :--- | :--- | :--- |
| **1. Góc &** | [`\TrigAngle`](#cmd-trigangle) | `\TrigAngle{a}[angle={-7*pi/6}, unit=rad \| deg]` | Phân tích góc lượng giác, chuẩn hóa $(-\pi,\pi]$ & $[0,2\pi)$, tính 4 GTLG căn thức. |
| **Giá trị** | [`\TrigFromValue`](#cmd-trigfromvalue) | `\TrigFromValue{v}[given={sin=3/5}, quadrant=2, eval={...}]` | Biết 1 GTLG + góc phần tư/khoảng, tính chính xác 3 GTLG còn lại & biểu thức. |
| *(4 lệnh)* | [`\TrigReduce`](#cmd-trigreduce) | `\TrigReduce{r}[expr={sin(pi/2+x) + cos(pi-x)}]` | Rút gọn biểu thức cung liên kết (đối, bù, phụ, hơn kém $\pi, \frac{\pi}{2}$). |
| | [`\TrigConvert`](#cmd-trigconvert) | `\TrigConvert[angle={150deg}, to=rad \| deg \| dms, print=true]` | Quy đổi trực tiếp độ $\leftrightarrow$ radian phân số $\pi$ $\leftrightarrow$ độ–phút–giây (DMS). |
| **2. Công thức,** | [`\TrigIdentity`](#cmd-trigidentity) | `\TrigIdentity{id}[op=harmonic \| product-to-sum \| ..., expr={...}]` | Áp dụng công thức cộng, nhân đôi, hạ bậc, tích $\leftrightarrow$ tổng & $R\sin(x+\varphi)$. |
| **Tam giác &** | [`\TrigTriangle`](#cmd-trigtriangle) | `\TrigTriangle{T}[a=..., b=8, c=5, A=60deg]` | Giải tam giác vuông/thường (Cosin, Sin, Heron, $S, R, r, h_a, m_a$). |
| **Sóng** *(3 lệnh)* | [`\TrigWave`](#cmd-trigwave) | `\TrigWave{W}[expr={2*sin(2*x - pi/3) + 1}]` | Khảo sát hàm sóng lượng giác (biên độ, chu kỳ $T$, TXĐ, TGT, chẵn/lẻ, cực trị). |
| **3. Phương** | [`\TrigSolveEq`](#cmd-trigsolveeq) | `\TrigSolveEq{eq}[expr={sin(2*x-pi/3)=sqrt(3)/2}, var=x]` | Giải PT lượng giác (cơ bản, bậc nhất, bậc hai, đẳng cấp, đối xứng). |
| **trình & BPT** | [`\TrigSolveIneq`](#cmd-trigsolveineq) | `\TrigSolveIneq{iq}[expr={sin(x) > 1/2}, var=x]` | Giải bất phương trình lượng giác cơ bản, xuất cung nghiệm mở/đóng. |
| *(3 lệnh)* | [`\TrigRootSet`](#cmd-trigrootset) | `\TrigRootSet{rs}[families={pi/6+k*pi, 5*pi/6+k*pi}, var=x]` | Khai báo trực tiếp tập các họ nghiệm $\alpha_i + k T_i$ để hợp/loại/vẽ. |
| **4. Đại số** | [`\TrigCombineRoots`](#cmd-trigcombineroots) | `\TrigCombineRoots{c}[source={rs1,rs2} \| families={...}]` | Hợp nhiều họ nghiệm trên $\mathbb{R}/2\pi\mathbb{Z}$ thành số họ tối giản nhất. |
| **Họ nghiệm** | [`\TrigExcludeRoots`](#cmd-trigexcluderoots) | `\TrigExcludeRoots{src}[exclude={pi/2+k*pi}, into=dst]` | Loại nghiệm vi phạm ĐKXĐ, tách điểm nhận (`accepted`) & loại (`excluded`). |
| *(3 lệnh)* | [`\TrigFilterDomain`](#cmd-trigfilterdomain) | `\TrigFilterDomain{src}[interval={[0, 2*pi]}, into=dom]` | Lọc nghiệm trên đoạn/khoảng: đếm số nghiệm, liệt kê, tính tổng/min/max. |
| **5. Truy xuất** | [`\TrigVal`](#cmd-trigval) | `\TrigVal{id.prop}` | Đọc giá trị thô (Fully Expandable trong `\edef`, `\fpeval`, TikZ). |
| *(3 lệnh)* | [`\TrigPrint`](#cmd-trigprint) | `\TrigPrint{id.prop}[fmt=auto \| exact \| dec \| rad \| deg]` | In giá trị định dạng toán học chuẩn SGK (căn thức, phân số $\pi$, độ). |
| | [`\TrigGet`](#cmd-trigget) | `\TrigGet{id.prop}[into=\macro]` | Gán bản sao giá trị thô vào macro cục bộ để tái sử dụng. |
| **6. Sư phạm** | [`\TrigPrintValueTable`](#cmd-trigprintvaluetable) | `\TrigPrintValueTable[angles={...}, funcs={sin,cos,tan,cot}]` | In bảng giá trị lượng giác các góc đặc biệt (độ + rad + `||` kỳ dị). |
| **& Khảo thí** | [`\TrigPrintTriangleReport`](#cmd-trigprinttrianglereport) | `\TrigPrintTriangleReport{T}[show-steps=true]` | In lời giải hệ thức lượng & bảng tổng hợp cạnh, góc, $S, R, r$. |
| *(9 lệnh)* | [`\TrigPrintSolutions`](#cmd-trigprintsolutions) | `\TrigPrintSolutions{sol}[style=cases \| set, k-symbol=k]` | In công thức họ nghiệm chuẩn SGK (dấu ngoặc vuông `[` khi nhiều họ). |
| | [`\TrigExplainEq`](#cmd-trigexplaineq) | `\TrigExplainEq{sol}[domain=dom, style=textbook \| compact]` | Sinh lời giải tự luận tiếng Việt từng bước cho PT lượng giác & ĐKXĐ. |
| | [`\TrigPrintDomainRoots`](#cmd-trigprintdomainroots) | `\TrigPrintDomainRoots{dom}[show-k-ineq=true, show-sum=true]` | In bước giải tìm $k \in \mathbb{Z}$, liệt kê nghiệm và tổng nghiệm trên đoạn. |
| | [`\TrigExplainAngle`](#cmd-trigexplainangle) | `\TrigExplainAngle{a \| v \| r}[style=textbook \| compact]` | In bước thu gọn góc, cung liên kết hoặc tính các GTLG từ 1 tỉ số. |
| | [`\TrigBuildTrueFalse`](#cmd-trigbuildtruefalse) | `\TrigBuildTrueFalse{src}[domain=dom, seed=0, into=tf]` | Sinh 4 mệnh đề Đúng/Sai THPT 2025+ (`NB`, `TH`, `VD`, `VDC`) có kiểm chứng. |
| | [`\TrigPrintTrueFalseItems`](#cmd-trigprinttruefalseitems) | `\TrigPrintTrueFalseItems{tf}[mode=student \| key \| solution]` | In 4 ý a)–d) cho bản đề học sinh, bảng đáp án hoặc bản lời giải giáo viên. |
| | [`\TrigFormatShortAnswer`](#cmd-trigformatshortanswer) | `\TrigFormatShortAnswer{id.prop}[decimals=auto, decimal-mark=comma]` | Chuẩn hóa đáp án số vào tối đa 4 ô ký tự (kiểm tra chặt tràn ô). |
| **7. Đồ họa** | [`\TrigTikzSet`](#cmd-trigtikzset) | `\TrigTikzSet[theme=sgk-vietnam, radius=2.5cm, ...]` | Đặt chủ đề và ghi đè style TikZ cho phạm vi nhóm TeX hiện hành. |
| **TikZ** | [`\TrigTikzDefineStyle`](#cmd-trigtikzdefinestyle) | `\TrigTikzDefineStyle{Name}[preset=exam-bw, ...]` | Đăng ký kiểu vẽ cá nhân có tên dựa trên Theme Engine 3 tầng. |
| *(10 lệnh)* | [`\TrigTikzUnitCircle`](#cmd-trigtikzunitcircle) | `\TrigTikzUnitCircle{id}[show-projections=true, connect-polygon=true]` | Vẽ trọn gói đường tròn lượng giác (góc, nghiệm, ĐKXĐ $\times$, cung BPT, Beamer). |
| | [`\TrigTikzBaseCircle`](#cmd-trigtikzbasecircle) | `\TrigTikzBaseCircle[radius=2.5cm, axes=true, quadrants=true]` | Vẽ lớp nền đường tròn đơn vị, gốc $O$, $A(1;0)$ và trục $\cos, \sin$. |
| | [`\TrigTikzDirectedArc`](#cmd-trigtikzdirectedarc) | `\TrigTikzDirectedArc[start=0, end={13*pi/6}, spiral=true]` | Vẽ cung lượng giác có mũi tên định hướng (hỗ trợ xoắn ốc $> 2\pi$). |
| | [`\TrigTikzPlotPoints`](#cmd-trigtikzplotpoints) | `\TrigTikzPlotPoints{sol}[show-excluded=true, label-angles=true]` | Vẽ lớp điểm ngọn nghiệm nhận (chấm đặc) & loại (dấu $\times$) kèm nhãn né nhau. |
| | [`\TrigTikzAxisLine`](#cmd-trigtikzaxisline) | `\TrigTikzAxisLine[func=sin \| cos \| tan \| cot, value=1/2]` | Vẽ đường cắt $y=m$, $x=m$ hoặc trục tiếp tuyến $\tan/\cot$ trên đường tròn. |
| | [`\TrigTikzDrawWave`](#cmd-trigtikzdrawwave) | `\TrigTikzDrawWave{W}[range={-pi, 2*pi}, intersect=sqrt(2)]` | Vẽ đồ thị sóng lượng giác trên hệ trục chia vạch bội phân số của $\pi$. |
| | [`\TrigTikzDrawTriangle`](#cmd-trigtikzdrawtriangle) | `\TrigTikzDrawTriangle{T}[show-angles=true, show-circumcircle=false]` | Vẽ hình tam giác hệ thức lượng kèm số đo cạnh, góc, góc vuông, đường cao. |
| | [`\TrigTikzExportCoords`](#cmd-trigtikzexportcoords) | `\TrigTikzExportCoords{id}[prefix=m]` | Xuất tọa độ điểm ngọn hoặc đỉnh tam giác sang `\coordinate` TikZ thuần. |

---

<a id="phan-2"></a>
## Phần 2. Từ điển API Người dùng Toàn diện (7 Nhóm chức năng)

---

<a id="nhom-1"></a>
### 2.1. Nhóm 1 — Góc Lượng giác, Quy đổi & Giá trị Căn thức Chính xác (4 lệnh)

<a id="cmd-trigangle"></a>
#### 1. `\TrigAngle` — Khai báo & Phân tích Góc / Cung Lượng giác
* **Mục đích:** Phân tích một góc cho bằng radian hoặc độ: chuẩn hóa về góc chính trong $[0, 2\pi)$ và $(-\pi, \pi]$, xác định góc phần tư, tọa độ điểm ngọn $M(\cos\alpha; \sin\alpha)$ và tính chính xác 4 giá trị lượng giác.
* **Cú pháp chuẩn:**
  ```latex
  \TrigAngle{<id>}[ angle = {<expr>}, unit = auto | rad | deg ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID | Bắt buộc trong dạng khóa | Thay vị trí `{<id>}`. |
| `angle` | Biểu thức `RatPi` hoặc độ | Bắt buộc | Ví dụ `{-7*pi/6}`, `{135deg}`, `{420}` (khi `unit=deg`). |
| `unit` | `auto`, `rad`, `deg` | `auto` | `auto` nhận diện hậu tố `deg` là độ và chứa `pi` (hoặc số thuần) là radian. |
| `principal-range` | `symmetric`, `positive` | `symmetric` | Chọn dạng chuẩn hiển thị chính: `symmetric` là $(-\pi, \pi]$ (chuẩn SGK), `positive` là $[0, 2\pi)$. |

* **Ví dụ ngắn:**
  ```latex
  \TrigAngle{g1}[angle={-7*pi/6}]
  Góc chính: $\TrigPrint{g1.principal_rad}$, $\sin = \TrigPrint{g1.sin}$, $\cos = \TrigPrint{g1.cos}$.
  ```

---

<a id="cmd-trigfromvalue"></a>
#### 2. `\TrigFromValue` — Tính Giá trị Lượng giác từ 1 Tỉ số & Góc Phần tư
* **Mục đích:** Giải trọn vẹn dạng toán kinh điển Lớp 10–11: cho trước 1 giá trị lượng giác (như $\sin\alpha = \frac{3}{5}$) và góc phần tư (hoặc khoảng góc), tự động tính chính xác $\sin\alpha, \cos\alpha, \tan\alpha, \cot\alpha$ cùng giá trị biểu thức tùy ý (`eval=`) trên số học căn thức `Radical`.
* **Cú pháp chuẩn:**
  ```latex
  \TrigFromValue{<id>}[ given = {sin = 3/5}, quadrant = 2, eval = {sin(2*a)} ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID | Bắt buộc trong dạng khóa | Thay vị trí `{<id>}`. |
| `given` | `{func = val}` | Bắt buộc | Một trong `sin`, `cos`, `tan`, `cot` kèm giá trị hữu tỉ/căn thức (kiểm tra $|\sin|, |\cos| \le 1$). |
| `quadrant` | `1`, `2`, `3`, `4` | — | Góc phần tư chứa điểm ngọn (dùng `quadrant=` hoặc `range=`). |
| `range` | Khoảng góc `{ (a, b) }` | — | Ví dụ `{(pi/2, pi)}` hoặc `{(90deg, 180deg)}`; tự động suy ra dấu của các GTLG. |
| `var` | Ký hiệu góc | `a` | Tên biến góc dùng trong biểu thức `eval=`. |
| `eval` | Biểu thức lượng giác | — | Biểu thức cần tính giá trị chính xác, ví dụ `{sin(2*a)}`, `{cos(a + pi/3)}`, `{(2*sin(a)-cos(a))/(sin(a)+3*cos(a))}`. |

* **Ví dụ ngắn:**
  ```latex
  \TrigFromValue{v1}[given={sin=3/5}, range={(pi/2, pi)}, eval={sin(2*a)}]
  $\cos\alpha = \TrigPrint{v1.cos}$, $\sin 2\alpha = \TrigPrint{v1.eval_value}$.
  ```

---

<a id="cmd-trigreduce"></a>
#### 3. `\TrigReduce` — Rút gọn Biểu thức Cung Liên Kết
* **Mục đích:** Tự động rút gọn góc chứa các phép biến đổi cung liên kết (đối $-x$, bù $\pi - x$, phụ $\frac{\pi}{2} - x$, hơn kém $\pi$, hơn kém $\frac{\pi}{2}$ và bội $k\pi$) về góc chuẩn $x$, lưu lại từng bước chuyển đổi cho `\TrigExplainAngle`.
* **Cú pháp chuẩn:**
  ```latex
  \TrigReduce{<id>}[ expr = { sin(pi/2 + x) + cos(pi - x) - tan(3*pi - x) }, var = x ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `expr` (tổ hợp tuyến tính các hàm lượng giác có đối số dạng $\frac{p}{2}\pi \pm x$), `var` (mặc định `x`).
* **Ví dụ ngắn:**
  ```latex
  \TrigReduce{r1}[expr={sin(pi/2 + x) + cos(pi - x)}]
  Kết quả thu gọn: $\TrigPrint{r1.result}$. % In ra: 0
  ```

---

<a id="cmd-trigconvert"></a>
#### 4. `\TrigConvert` — Quy đổi Trực tiếp Độ $\leftrightarrow$ Radian $\leftrightarrow$ Độ–Phút–Giây (DMS)
* **Mục đích:** Quy đổi chính xác giữa số đo độ, phân số tối giản của $\pi$ (radian) và dạng độ–phút–giây ($^\circ \, ' \, ''$) ngay trong văn bản hoặc lưu vào đối tượng.
* **Cú pháp chuẩn:**
  ```latex
  \TrigConvert[ angle = {150deg}, to = rad, print = true ]
  \TrigConvert{<id>}[ angle = {5*pi/12}, to = deg | dms ]
  ```
* **Bảng Tham số (`l3keys`):** `id` (tùy chọn), `angle` (góc nguồn), `to` (`rad`, `deg`, `dms`), `print` (`false`, tự động `true` khi bỏ `id`).
* **Ví dụ ngắn:**
  ```latex
  $150^\circ = \TrigConvert[angle={150deg}, to=rad, print=true]$,
  $\frac{5\pi}{12} = \TrigConvert[angle={5*pi/12}, to=deg, print=true]$.
  ```

---

<a id="nhom-2"></a>
### 2.2. Nhóm 2 — Công thức Biến đổi, Hệ thức Lượng Tam giác & Hàm số Sóng (3 lệnh)

<a id="cmd-trigidentity"></a>
#### 1. `\TrigIdentity` — Công thức Biến đổi Lượng giác & Dạng Điều hòa $R\sin(x+\varphi)$
* **Mục đích:** Thực thi chính xác các phép biến đổi công thức trọng tâm Lớp 11: thu gọn $a\sin u + b\cos u$ thành $R\sin(u+\varphi)$ hoặc $R\cos(u-\psi)$, biến đổi tích thành tổng, tổng thành tích, công thức cộng, nhân đôi và hạ bậc.
* **Cú pháp chuẩn:**
  ```latex
  \TrigIdentity{<id>}[ op = harmonic | product-to-sum | sum-to-product | double-angle | power-reduce | addition, expr = {...} ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID | Bắt buộc | Tên lưu kết quả biến đổi. |
| `op` | Từ khóa | Bắt buộc | `harmonic` ($a\sin u + b\cos u \to R\sin(u+\varphi)$), `product-to-sum`, `sum-to-product`, `addition`, `double-angle`, `power-reduce`. |
| `expr` | Biểu thức lượng giác | Bắt buộc | Biểu thức nguồn cần biến đổi. |
| `target` | `sin`, `cos` | `sin` | Dạng mục tiêu $R\sin(u+\varphi)$ hay $R\cos(u-\psi)$ khi `op=harmonic`. |

* **Ví dụ ngắn:**
  ```latex
  \TrigIdentity{h1}[op=harmonic, target=sin, expr={sin(x) + sqrt(3)*cos(x)}]
  Biến đổi: $\TrigPrint{h1.result}$ (biên độ $R = \TrigPrint{h1.amplitude}$, pha $\varphi = \TrigPrint{h1.phase}$).
  ```

---

<a id="cmd-trigtriangle"></a>
#### 2. `\TrigTriangle` — Giải Tam giác Vuông (Lớp 9) & Hệ thức Lượng Tam giác (Lớp 10)
* **Mục đích:** Giải hoàn chỉnh mọi tam giác từ 3 dữ kiện hợp lệ (CCC, CGC, GCG, hoặc tam giác vuông có 2 dữ kiện) bằng Định lý Cosin, Định lý Sin và công thức Heron: tính toàn bộ $a, b, c, \widehat{A}, \widehat{B}, \widehat{C}$, diện tích $S$, bán kính ngoại tiếp $R$, nội tiếp $r$, 3 đường cao $h_a, h_b, h_c$ và 3 trung tuyến $m_a, m_b, m_c$.
* **Cú pháp chuẩn:**
  ```latex
  \TrigTriangle{<id>}[ a = <val>, b = <val>, c = <val>, A = <ang>, B = <ang>, C = <ang>, <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID | Bắt buộc | Tên đối tượng tam giác. |
| `a`, `b`, `c` | Số thực dương / căn thức | — | Độ dài 3 cạnh $BC, CA, AB$. |
| `A`, `B`, `C` | Góc (độ hoặc rad) | — | Số đo 3 góc trong tam giác (tổng $< 180^\circ$). |
| `right-at` | `A`, `B`, `C` | — | Khai báo nhanh tam giác vuông tại đỉnh chỉ định (đặt ngay góc đó bằng $90^\circ$). |
| `branch` | `acute`, `obtuse` | `acute` | Chọn nhánh nghiệm trong trường hợp mơ hồ Cạnh–Cạnh–Góc (SSA). |
| `vertices` | `{X, Y, Z}` | `{A, B, C}` | Tùy chỉnh tên 3 đỉnh hiển thị trên báo cáo và hình vẽ. |

* **Ví dụ ngắn:**
  ```latex
  \TrigTriangle{T1}[b=8, c=5, A=60deg]
  Cạnh $a = \TrigPrint{T1.a}$, diện tích $S = \TrigPrint{T1.area}$, bán kính $R = \TrigPrint{T1.R}$.
  ```

---

<a id="cmd-trigwave"></a>
#### 3. `\TrigWave` — Khảo sát Hàm số Lượng giác $y = A\operatorname{trig}(\omega x + \varphi) + d$
* **Mục đích:** Phân tích toàn diện một hàm lượng giác cơ bản hoặc hợp dạng điều hòa: tập xác định (kèm tiệm cận đứng nếu là $\tan/\cot$), tập giá trị $[\min, \max]$, chu kỳ tuần hoàn cơ sở $T$, tính chẵn/lẻ, các điểm cực đại/cực tiểu và giao điểm trục tọa độ.
* **Cú pháp chuẩn:**
  ```latex
  \TrigWave{<id>}[ expr = { 2*sin(2*x - pi/3) + 1 }, var = x ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `expr` (hàm dạng $A\sin(\omega x + \varphi) + d$, $\cos$, $\tan$, $\cot$), `var` (mặc định `x`).
* **Ví dụ ngắn:**
  ```latex
  \TrigWave{W1}[expr={2*sin(x + pi/3)}]
  Chu kỳ $T = \TrigPrint{W1.period}$, tập giá trị $[\TrigPrint{W1.y_min}; \TrigPrint{W1.y_max}]$.
  ```

---

<a id="nhom-3"></a>
### 2.3. Nhóm 3 — Giải Phương trình, Bất phương trình & Khai báo Họ nghiệm (3 lệnh)

<a id="cmd-trigsolveeq"></a>
#### 1. `\TrigSolveEq` — Bộ giải Phương trình Lượng giác Đa dạng (Lớp 11)
* **Mục đích:** Tự động nhận diện dạng phương trình lượng giác (cơ bản, bậc nhất $a\sin u + b\cos u = c$, bậc hai theo 1 GTLG, đẳng cấp bậc hai, đối xứng $\sin u \pm \cos u$), giải chính xác trên `RatPi`, sinh danh sách họ nghiệm tối giản, các điểm ngọn trên $[0, 2\pi)$ và các bước giải tự luận.
* **Cú pháp chuẩn:**
  ```latex
  \TrigSolveEq{<id>}[ expr = {<equation>}, var = x, k-symbol = k, <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID | Bắt buộc | Tên kết quả phương trình. |
| `expr` | Chuỗi phương trình | Bắt buộc | Hỗ trợ: `sin(u)=m`, `cos(u)=m`, `tan(u)=m`, `cot(u)=m`, `sin(u)=sin(v)`, `a*sin(u)+b*cos(u)=c`, `a*sin(u)^2+b*sin(u)+c=0`, `a*sin(u)^2+b*sin(u)*cos(u)+c*cos(u)^2=d`. |
| `var` | Tên biến | `x` | Biến ẩn số trong phương trình. |
| `k-symbol` | Ký hiệu nguyên | `k` | Ký hiệu tham số nguyên ($k \in \mathbb{Z}$) khi in công thức nghiệm. |
| `unit` | `rad`, `deg` | `rad` | Xuất công thức họ nghiệm theo radian ($\pi$) hay độ ($360^\circ$). |
| `auto-domain` | Boolean | `true` | Tự động phát hiện ĐKXĐ mẫu số của $\tan u$ ($\cos u \neq 0$) và $\cot u$ ($\sin u \neq 0$) để loại nghiệm ngoại lai. |

* **Ví dụ ngắn:**
  ```latex
  \TrigSolveEq{eq1}[expr={sin(x) + sqrt(3)*cos(x) = sqrt(2)}, var=x]
  \TrigPrintSolutions{eq1}
  ```

---

<a id="cmd-trigsolveineq"></a>
#### 2. `\TrigSolveIneq` — Giải Bất phương trình Lượng giác Cơ bản
* **Mục đích:** Giải bất phương trình lượng giác dạng $\sin u \gtrless m$, $\cos u \gtrless m$, $\tan u \gtrless m$, $\cot u \gtrless m$ ($\ge, \le, >, <$), trả về danh sách các cung nghiệm mở/đóng trên $[0, 2\pi)$ và công thức tổng quát theo $k \in \mathbb{Z}$, sẵn sàng để tô đậm trực tiếp lên đường tròn lượng giác.
* **Cú pháp chuẩn:**
  ```latex
  \TrigSolveIneq{<id>}[ expr = { sin(x) > 1/2 }, var = x, k-symbol = k ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `expr` (bất phương trình chứa `<`, `<=`, `>`, `>=`), `var` (mặc định `x`), `k-symbol` (mặc định `k`), `unit` (`rad` | `deg`).
* **Ví dụ ngắn:**
  ```latex
  \TrigSolveIneq{iq1}[expr={sin(x) > 1/2}]
  Tập nghiệm trên $[0, 2\pi)$: $\TrigPrint{iq1.arcs_principal}$.
  ```

---

<a id="cmd-trigrootset"></a>
#### 3. `\TrigRootSet` — Khai báo Trực tiếp Tập Họ Nghiệm Tùy ý
* **Mục đích:** Cho phép giáo viên nhập thủ công một hoặc nhiều họ nghiệm dạng $\alpha_i + k T_i$ (không cần đi qua `\TrigSolveEq`) để thực hiện hợp nghiệm, loại ĐKXĐ, lọc trên đoạn hoặc biểu diễn trực tiếp lên đường tròn lượng giác.
* **Cú pháp chuẩn:**
  ```latex
  \TrigRootSet{<id>}[ families = { pi/6 + k*pi, 5*pi/6 + k*pi, pi/2 + k*pi }, var = x ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `families` (danh sách họ nghiệm $\alpha + k T$), `var` (mặc định `x`), `k-symbol` (mặc định `k`), `unit` (`rad` | `deg`).

---

<a id="nhom-4"></a>
### 2.4. Nhóm 4 — Đại số Họ nghiệm: Hợp nghiệm, Loại ĐKXĐ & Lọc trên Miền (3 lệnh)

<a id="cmd-trigcombineroots"></a>
#### 1. `\TrigCombineRoots` — Hợp nhiều Họ nghiệm Thành Dạng Tối giản
* **Mục đích:** Chiếu toàn bộ các họ nghiệm lên đường tròn chu kỳ chung $\text{LCM}(T_i, 2\pi)$, loại bỏ trùng lặp, phát hiện tính cách đều / đối xứng tâm để gộp thành **số lượng họ nghiệm tối thiểu nhất**.
* **Cú pháp chuẩn:**
  ```latex
  \TrigCombineRoots{<new-id>}[ source = {eq1, eq2} ]
  \TrigCombineRoots{<new-id>}[ families = { pi/6 + k*pi, 5*pi/6 + k*pi, pi/2 + k*pi } ]
  ```
* **Bảng Tham số (`l3keys`):** `id` (tên tập nghiệm mới), `source` (danh sách ID nghiệm có sẵn) *hoặc* `families` (danh sách họ nghiệm literal), `var` (`x`), `k-symbol` (`k`), `prefer-pm` (Boolean, mặc định `true` — gộp cặp đối xứng $\pm\alpha + kT$ gọn đẹp khi phù hợp).
* **Ví dụ ngắn:**
  ```latex
  \TrigCombineRoots{hop1}[families={pi/6+k*pi, 5*pi/6+k*pi, pi/2+k*pi}]
  % Tự động gộp 3 họ trên thành 1 họ duy nhất: x = \frac{\pi}{6} + k\frac{\pi}{3}
  ```

---

<a id="cmd-trigexcluderoots"></a>
#### 2. `\TrigExcludeRoots` — Loại Nghiệm Vi phạm Điều kiện Xác định (ĐKXĐ)
* **Mục đích:** Trừ tập điều kiện loại trừ ra khỏi tập nghiệm nguồn bằng số học `RatPi` chính xác, đánh dấu trạng thái từng điểm ngọn (`accepted` vs `excluded`) và tái cấu trúc tập nghiệm cuối cùng thành số họ nghiệm tối giản nhất.
* **Cú pháp chuẩn:**
  ```latex
  \TrigExcludeRoots{<src-id>}[ exclude = { pi/2 + k*pi, k*pi }, into = <dst-id> ]
  ```
* **Bảng Tham số (`l3keys`):** `id` (ID tập nghiệm nguồn), `exclude` (danh sách họ điều kiện bị loại hoặc điều kiện dạng `{cos(x)=0, sin(2*x)=0}`), `into` (ID kết quả sau loại nghiệm), `prefer-pm` (`true`).
* **Ví dụ ngắn:**
  ```latex
  \TrigExcludeRoots{hop1}[exclude={cos(x) = 0}, into=sol1]
  ```

---

<a id="cmd-trigfilterdomain"></a>
#### 3. `\TrigFilterDomain` — Lọc, Đếm & Tính Tổng Nghiệm trên Khoảng / Đoạn
* **Mục đích:** Giải chính xác bất phương trình $a \le \alpha_0 + k T \le b$ (với cả 4 loại biên đóng/mở `[a,b]`, `(a,b)`, `[a,b)`, `(a,b]`), đếm tổng số nghiệm, sắp xếp nghiệm tăng dần, tính **tổng các nghiệm**, tìm nghiệm nhỏ nhất/lớn nhất và nghiệm dương nhỏ nhất.
* **Cú pháp chuẩn:**
  ```latex
  \TrigFilterDomain{<src-id>}[ interval = {[0, 2*pi]}, into = <dom-id> ]
  ```
* **Bảng Tham số (`l3keys`):** `id` (ID tập nghiệm nguồn), `interval` (khoảng/đoạn biên đóng mở dạng `{[0, 2*pi]}` hoặc `{(-pi, pi)}`), `into` (ID kết quả lọc miền).
* **Ví dụ ngắn:**
  ```latex
  \TrigFilterDomain{sol1}[interval={[0, 2*pi]}, into=dom1]
  Số nghiệm: $\TrigVal{dom1.count}$, tổng các nghiệm: $\TrigPrint{dom1.sum}$.
  ```

---

<a id="nhom-5"></a>
### 2.5. Nhóm 5 — Truy xuất Thuộc tính Dot-Notation & Lược đồ Dữ liệu (3 lệnh)

<a id="cmd-trigval"></a>
<a id="cmd-trigprint"></a>
<a id="cmd-trigget"></a>
#### Bộ Ba Truy Xuất Chuẩn Duy Nhất
* **`\TrigVal{id.prop}`** (hoặc `\TrigVal[id=id.prop]`): Đọc giá trị thô **mở rộng hoàn toàn (Fully Expandable)** dùng trực tiếp trong `\edef`, `\fpeval` hoặc tọa độ TikZ. Nếu thiếu trả `na`.
* **`\TrigPrint{id.prop}[ fmt = auto | exact | dec | rad | deg | dms | raw, decimals = 4, decimal-mark = comma | dot ]`**: Tự tính dữ liệu lazy và in định dạng toán học chuẩn SGK (`exact`: căn thức $-\frac{\sqrt{3}}{2}$ và phân số $\frac{5\pi}{6}$; `dec`: $0{,}8660$; `deg`: $150^\circ$; `dms`: $53^\circ 7' 48''$).
* **`\TrigGet{id.prop}[ into = \macro ]`**: Tự tính dữ liệu lazy và gán bản sao giá trị thô vào macro cục bộ `\macro`.

#### Bảng Tra Cứu Toàn Diện Thuộc Tính (`Property Schema`, `schema_version = 2`)

> **Thuộc tính chung:** Mọi đối tượng đều có `kind`, `schema_version` (`2`) và `status`.

| Đối tượng (`kind`) | Thuộc tính Dot-Notation (`<id>.<property>`) | Ý nghĩa giá trị trả về |
| :--- | :--- | :--- |
| **`angle`** | `rad`, `deg`, `dms`, `principal_rad`, `principal_pos`, `quadrant`, `x`, `y`, `sin`, `cos`, `tan`, `cot`, `turns` | Góc gốc, góc chính $(-\pi,\pi]$ & $[0,2\pi)$, góc phần tư (`I`..`IV`/`Ox`/`Oy`), 4 GTLG & số vòng quay. |
| **`from-value`** | `sin`, `cos`, `tan`, `cot`, `quadrant`, `eval_value` | Bộ 4 GTLG chính xác từ 1 tỉ số & giá trị biểu thức `eval=`. |
| **`reduce` / `identity`** | `source`, `result`, `step_count`, `amplitude`, `phase` | Biểu thức nguồn, kết quả rút gọn/biến đổi, số bước, biên độ $R$ & pha $\varphi$ (`harmonic`). |
| **`triangle`** | `a`, `b`, `c`, `A`, `B`, `C`, `perimeter`, `semiperimeter`, `area`, `R`, `r`, `ha`, `hb`, `hc`, `ma`, `mb`, `mc`, `is_right`, `type` | Toàn bộ cạnh, góc, chu vi, diện tích, bán kính $R, r$, đường cao, trung tuyến & phân loại tam giác. |
| **`wave`** | `func`, `amplitude`, `omega`, `phase`, `shift`, `period`, `y_min`, `y_max`, `parity`, `asymptotes` | Tham số sóng $A, \omega, \varphi, d$, chu kỳ $T$, tập giá trị, tính chẵn/lẻ & tiệm cận đứng. |
| **`equation` / `roots`** | `var`, `family_count`, `family.<i>`, `point_count`, `accepted_count`, `excluded_count`, `point.<i>.angle`, `point.<i>.status`, `excluded_angles` | Số họ nghiệm, từng họ nghiệm thứ $i$, danh sách điểm ngọn nhận & bị loại trên $[0, 2\pi)$. |
| **`inequality`** | `var`, `arc_count`, `arcs_principal`, `general_solution` | Số cung nghiệm, danh sách cung mở/đóng trên $[0, 2\pi)$ và tập nghiệm tổng quát. |
| **`domain-roots`** | `interval`, `count`, `roots`, `root.<i>`, `min`, `max`, `min_positive`, `max_negative`, `sum`, `sum_pi_coeff` | Số lượng nghiệm, danh sách tăng dần, min/max, nghiệm dương nhỏ nhất & tổng các nghiệm. |
| **`true-false`** | `source_id`, `domain_id`, `seed`, `item_count`, `item.<i>.level`, `item.<i>.template`, `item.<i>.answer` | Bộ 4 mệnh đề Đúng/Sai THPT 2025+ ($i = 1, \dots, 4$). |

---

<a id="nhom-6"></a>
### 2.6. Nhóm 6 — Trình bày Sư phạm SGK, Lời giải Tự luận & Khảo thí THPT 2025+ (9 lệnh)

<a id="cmd-trigprintvaluetable"></a>
#### 1. `\TrigPrintValueTable` — Bảng Giá trị Lượng giác Các Góc Đặc biệt
* **Cú pháp:** `\TrigPrintValueTable[ angles = {0, pi/6, pi/4, pi/3, pi/2, 2*pi/3, 3*pi/4, 5*pi/6, pi}, funcs = {sin, cos, tan, cot}, show-deg = true, show-rad = true, style = textbook | compact ]`
* **Hành vi:** Tự động dựng bảng chuẩn SGK gồm hàng độ, hàng radian và 4 hàng giá trị căn thức chính xác; tự động điền ký hiệu không xác định `||` tại các góc kỳ dị của $\tan, \cot$.

<a id="cmd-trigprinttrianglereport"></a>
#### 2. `\TrigPrintTriangleReport` — Lời giải & Bảng Tổng hợp Hệ thức Lượng Tam giác
* **Cú pháp:** `\TrigPrintTriangleReport{<tri-id>}[ show-steps = true, show-table = true, fmt = exact | dec ]`
* **Hành vi:** Xuất trình tự áp dụng Định lý Cosin, Định lý Sin, công thức Heron có thế số chi tiết kèm bảng tóm tắt cạnh, góc, $S, R, r, h_a, m_a$.

<a id="cmd-trigprintsolutions"></a>
#### 3. `\TrigPrintSolutions` — In Công thức Họ Nghiệm Chuẩn SGK
* **Cú pháp:** `\TrigPrintSolutions{<sol-id>}[ style = cases | set, k-symbol = k, show-domain-note = true ]`
* **Hành vi:** Tự động dùng ngoặc vuông tuyển $\left[\begin{array}{l} \dots \\ \dots \end{array}\right.$ kèm chú thích $(k \in \mathbb{Z})$ khi có $\ge 2$ họ nghiệm, hoặc in gọn 1 dòng khi đã hợp thành 1 họ duy nhất. Với `\TrigSolveIneq`, in chuẩn dạng tập hợp các khoảng mở/đóng.

<a id="cmd-trigexplaineq"></a>
#### 4. `\TrigExplainEq` — Lời giải Tự luận Tiếng Việt Phương trình Lượng giác
* **Cú pháp:** `\TrigExplainEq{<sol-id>}[ domain = <dom-id>, style = textbook | compact, show-excluded = true ]`
* **Hành vi:** Trình bày bài giải đầy đủ chuẩn SGK 11: (1) Điều kiện xác định (nếu có); (2) Biến đổi đưa về phương trình cơ bản & giải họ nghiệm; (3) Đối chiếu ĐKXĐ / hợp nghiệm trên đường tròn lượng giác; (4) Kết luận họ nghiệm cuối cùng (và phần lọc nghiệm trên đoạn nếu truyền `domain=`).

<a id="cmd-trigprintdomainroots"></a>
#### 5. `\TrigPrintDomainRoots` — Bảng Giải $k \in \mathbb{Z}$ & Liệt kê Nghiệm trên Đoạn
* **Cú pháp:** `\TrigPrintDomainRoots{<dom-id>}[ show-k-ineq = true, show-sum = true, sep = semicolon | comma ]`
* **Hành vi:** Tự động trình bày bước chặn $a \le \alpha_0 + kT \le b \iff k_{\min} \le k \le k_{\max}$, liệt kê tập nghiệm tăng dần $x \in \left\{\frac{\pi}{6}; \frac{5\pi}{6}; \dots\right\}$ và tính tổng các nghiệm.

<a id="cmd-trigexplainangle"></a>
#### 6. `\TrigExplainAngle` — Lời giải Thu gọn Góc, Cung Liên Kết & Biểu thức Từ 1 Tỉ số
* **Cú pháp:** `\TrigExplainAngle{<a | v | r-id>}[ style = textbook | compact ]`
* **Hành vi:** Xuất lập luận xác định dấu theo góc phần tư ($\sin^2\alpha + \cos^2\alpha = 1$), phân tách bội $2\pi$ hoặc các bước biến đổi cung liên kết.

<a id="cmd-trigbuildtruefalse"></a>
<a id="cmd-trigprinttruefalseitems"></a>
<a id="cmd-trigformatshortanswer"></a>
#### 7–9. Bộ 3 Lệnh Khảo thí Đề thi Tốt nghiệp THPT 2025+
* **`\TrigBuildTrueFalse{<src-id>}[ domain = <dom-id>, seed = 0, into = <tf-id> ]`:**
  * Sinh đúng **4 mệnh đề Đúng/Sai** phân hóa 4 mức nội bộ `NB` $\to$ `TH` $\to$ `VD` $\to$ `VDC`, kiểm chứng 100% trên `RatPi`/`Radical` (chọn xác định qua `(seed + i - 1) mod k` để tái lập hoàn toàn):
    * *NB:* Tập xác định, tập giá trị, chu kỳ $T$, dấu GTLG tại góc phần tư hoặc kiểm tra 1 giá trị $x_0$ có là nghiệm không.
    * *TH:* Số điểm biểu diễn họ nghiệm trên đường tròn lượng giác, công thức họ nghiệm cơ bản hoặc điều kiện có nghiệm của $a\sin x + b\cos x = c$.
    * *VD:* Số nghiệm thuộc khoảng/đoạn $[a, b]$, nghiệm dương nhỏ nhất, hoặc tính diện tích/bán kính $R$ của tam giác.
    * *VDC:* Tổng tất cả các nghiệm trên đoạn $[a, b]$ (sau khi đối chiếu ĐKXĐ), hoặc cực trị/tham số trên đoạn.
* **`\TrigPrintTrueFalseItems{<tf-id>}[ mode = student | key | solution, layout = 1col | 2col, show-levels = false ]`:**
  * Chế độ `student` in a)–d) và ẩn tuyệt đối đáp án, chứng cứ và nhãn mức độ; `key` in bảng Đúng/Sai; `solution` in đầy đủ lập luận.
* **`\TrigFormatShortAnswer{<id>.<prop>}[ decimals = auto | 0..3, decimal-mark = comma | dot, into = \macro ]`** *(hoặc `[ value = <expr>, ... ]`):*
  * Chuẩn hóa giá trị số (số nghiệm, hệ số $\pi$ của tổng nghiệm, giá trị gần đúng) vào **tối đa 4 ô ký tự** phiếu thi THPT 2025+ (tính cả dấu `-` và dấu phẩy `,`), báo lỗi nếu vượt 4 ô.

---

<a id="nhom-7"></a>
### 2.7. Nhóm 7 — Động cơ Đồ họa TikZ Độc lập & Theme Engine 3 Tầng (10 lệnh)

Driver `fasttrig-tikz-driver` được nạp sẵn cùng `\usepackage{fasttrig}`, **độc lập 100%** (chỉ dùng PGF/TikZ, không phụ thuộc `cornellnote` hay bất kỳ gói lớp tài liệu ngoài nào). Mọi lệnh vẽ chính hỗ trợ **Smart Context** (`context = auto | standalone | embedded`): tự mở/đóng `tikzpicture` khi đứng ngoài và mở `scope` khi đứng bên trong `tikzpicture`.

#### Kiến trúc Style 3 Tầng & 5 Chủ đề Dựng sẵn (`theme` / `preset`)

$$\text{Mặc định nội bộ} \longrightarrow \textbf{Tầng 1: Preset / Theme (Role Styles)} \longrightarrow \textbf{Tầng 2: Kiểu có tên \& \texttt{\textbackslash TrigTikzSet}} \longrightarrow \textbf{Tầng 3: Ghi đè cục bộ tại lệnh vẽ}$$

| Chủ đề (`preset`) | Nền (`canvas`) | Đường tròn & Trục (`primary`) | Nghiệm nhận (`accepted`) & Cung BPT | Nghiệm loại (`excluded`) & Đường gióng |
| :--- | :--- | :--- | :--- | :--- |
| `sgk-vietnam` *(mặc định)* | Trắng | Nét đen/xanh đậm `0.9pt` | Chấm xanh/đỏ đặc `2.2pt`, cung đậm `1.8pt` | Dấu $\times$ đỏ đậm, nét gióng đứt xám |
| `exam-bw` | Trắng | Đen tuyền sắc nét, không bết khi in photocopy | Chấm đen đặc, cung nét đôi `double` đen | Dấu $\times$ đen sắc nét, gióng nét chấm |
| `modern-color` | Kem nhạt `#FAFBFD` | Trục Slate, đường tròn Indigo mảnh | Chấm Teal/Amber, đa giác tô mờ 12% | Dấu $\times$ đỏ Rose, nhãn nền đồng `canvas` |
| `beamer-slide` | Trong suốt | Nét dày `1.3pt`, phông chữ lớn dễ đọc | Chấm lớn `2.8pt`, cung `2.2pt`, hộp bao cố định | Dấu $\times$ dày `1.6pt` tương phản cao |
| `blueprint-dark` | Xanh đậm `#0F172A` | Trắng / Cyan sáng | Vàng phát sáng `#FACC15` | Hồng Neon `#F472B6`, nhãn nền trùng `#0F172A` |

<a id="cmd-trigtikzset"></a>
<a id="cmd-trigtikzdefinestyle"></a>
#### 1–2. `\TrigTikzSet` & `\TrigTikzDefineStyle` — Cấu hình & Định nghĩa Theme Cá nhân
* **Cú pháp:**
  ```latex
  \TrigTikzSet[ theme = sgk-vietnam, radius = 2.5cm, circle-style = {...}, accepted-style = {...}, excluded-style = {...} ]
  \TrigTikzDefineStyle{DeThiTHPT}[ preset = exam-bw, accepted-style = {fill=black, draw=black} ]
  ```

<a id="cmd-trigtikzunitcircle"></a>
#### 3. `\TrigTikzUnitCircle` — Vẽ Trọn gói Đường tròn Lượng giác (Smart Context)
* **Mục đích:** Trực quan hóa toàn diện bất kỳ đối tượng nào từ Nhóm 1, 3, 4 (`angle`, `equation`, `roots`, `inequality`, `domain-roots`) trên đường tròn lượng giác với thuật toán đặt nhãn góc chống va chạm tự động.
* **Cú pháp chuẩn:** `\TrigTikzUnitCircle{<id>}[ <keys> ]`
* **Bảng Tham số (`l3keys`):**

| Nhóm | Tên khóa | Kiểu / Giá trị | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- | :--- |
| **Ngữ cảnh & Theme** | `theme`, `context` | Preset/style, `auto`/`standalone`/`embedded` | Hiện hành, `auto` | Chủ đề 3 tầng và ngữ cảnh TikZ. |
| | `radius` | Độ dài TeX dương | `2.5cm` | Bán kính đường tròn đơn vị trên giấy in. |
| **Nền & Trục** | `axes` | Boolean | `true` | Vẽ trục $\cos$ ($Ox$) và trục $\sin$ ($Oy$) kèm mũi tên. |
| | `axis-labels` | `{x_lbl, y_lbl}` | `{\cos x, \sin x}` | Nhãn hai trục tọa độ. |
| | `quadrants` | Boolean | `false` | Hiển thị mờ ký hiệu góc phần tư I, II, III, IV. |
| | `tangent-axes` | `none`, `tan`, `cot`, `both` | `none` | Vẽ thêm trục tiếp tuyến $\tan$ (tại $A(1;0)$) và/hoặc $\cot$ (tại $B(0;1)$). |
| | `show-special-ticks` | Boolean | `false` | Hiện vạch chia mờ các mốc $30^\circ, 45^\circ, 60^\circ$. |
| **Điểm, Cung & Đối xứng** | `show-projections` | Boolean | `false` | Kẻ đường gióng nét đứt vuông góc xuống hai trục kèm nhãn giá trị căn thức. |
| | `label-angles` | `auto`, `rad`, `deg`, `none` | `auto` | Đặt nhãn góc hướng tâm ra ngoài (tự tách góc nếu 2 điểm quá gần nhau). |
| | `show-excluded` | Boolean | `true` | Vẽ dấu gạch chéo $\times$ tại các điểm ngọn bị loại bởi ĐKXĐ. |
| | `connect-polygon` | Boolean | `false` | Nối các điểm ngọn hợp lệ thành đa giác (làm nổi bật tính đối xứng / cách đều). |
| | `show-arc` | Boolean | `auto` | Tự vẽ cung định hướng cho `\TrigAngle` (xoắn ốc nếu $|\alpha| > 2\pi$) hoặc tô cung mở/đóng (chấm rỗng/đặc) cho `\TrigSolveIneq`. |
| **Trình chiếu** | `step`, `overlay-from` | `all`, `beamer`, số nguyên $\ge 0$ | `all`, `1` | Trình diễn lũy tiến trên Beamer (bước 1: nghiệm gốc $\to$ bước 2: gạch ĐKXĐ $\to$ bước 3: nối đa giác). |

<a id="cmd-trigtikzbasecircle"></a>
<a id="cmd-trigtikzdirectedarc"></a>
<a id="cmd-trigtikzplotpoints"></a>
<a id="cmd-trigtikzaxisline"></a>
#### 4–7. Bộ 4 Lệnh Ghép Lớp Chuyên sâu (`embedded` trong `tikzpicture`)
Cho phép giáo viên ghép chồng tự do các thành phần trên cùng đường tròn đơn vị cùng bán kính:
* **`\TrigTikzBaseCircle[ radius = 2.5cm, axes = true, axis-labels = {\cos x, \sin x}, quadrants = false, tangent-axes = none ]`**
* **`\TrigTikzDirectedArc[ start = 0, end = {13*pi/6}, radius = 0.7cm, spiral = auto, label = {...}, arc-style = {...} ]`** — Vẽ cung lượng giác có mũi tên định hướng (tự động biến thành đường xoắn ốc Archimedes mượt mà khi $|\text{end} - \text{start}| > 2\pi$ để minh họa số vòng quay!).
* **`\TrigTikzPlotPoints{<sol-id>}[ show-excluded = true, label-angles = rad, connect-polygon = false ]`**
* **`\TrigTikzAxisLine[ func = sin | cos | tan | cot, value = 1/2, show-intersections = true, line-style = {...} ]`** — Vẽ đường thẳng cắt đường tròn ($y = m$, $x = m$, hoặc đường từ tâm $O$ cắt trục tiếp tuyến $\tan/\cot$ tại điểm có tung/hoành độ bằng $m$).

<a id="cmd-trigtikzdrawwave"></a>
#### 8. `\TrigTikzDrawWave` — Vẽ Đồ thị Hàm Sóng Lượng giác Trên Hệ Trục $\pi$-Ticks
* **Mục đích:** Vẽ chính xác đồ thị hàm từ `\TrigWave` (hỗ trợ cả $\tan/\cot$ tự động ngắt nhánh và kẻ tiệm cận đứng nét đứt), chia vạch trục hoành theo **bội phân số tối giản của $\pi$** ($-\pi, -\frac{\pi}{2}, 0, \frac{\pi}{2}, \pi, \frac{3\pi}{2}, 2\pi$) và kẻ đường ngang $y = m$ minh họa trực quan nghiệm của phương trình/bất phương trình trên đoạn $[a,b]$.
* **Cú pháp chuẩn:**
  ```latex
  \TrigTikzDrawWave{<wave-id>}[
    range      = {-pi, 2*pi},
    x-tick     = pi/2,
    width      = 9cm,
    height     = 4.5cm,
    intersect  = sqrt(2),
    show-roots = true,
    theme      = modern-color
  ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `range` (miền $x$ theo bội $\pi$), `y-range` (`auto` hoặc `{ymin, ymax}`), `x-tick` (`auto`, `pi/6`, `pi/4`, `pi/3`, `pi/2`, `pi`), `width`, `height`, `grid` (Boolean, mặc định `true`), `intersect` (vẽ đường ngang $y = m$ kèm chấm giao điểm và gióng xuống $Ox$), `shade-ineq` (`>` / `<` tô miền phía trên/dưới đường cắt), `show-asymptotes` (`true` cho $\tan/\cot$), `theme`, `context`.

<a id="cmd-trigtikzdrawtriangle"></a>
#### 9. `\TrigTikzDrawTriangle` — Vẽ Hình Tam giác Hệ thức Lượng (Lớp 9–10)
* **Mục đích:** Tự động tính tọa độ chuẩn hóa của tam giác đã giải bằng `\TrigTriangle` (đáy nằm ngang, tỉ lệ chính xác tuyệt đối) và vẽ kèm ký hiệu góc vuông, cung góc, nhãn cạnh, đường cao hoặc đường tròn ngoại tiếp.
* **Cú pháp chuẩn:**
  ```latex
  \TrigTikzDrawTriangle{<tri-id>}[
    width             = 6cm,
    show-sides        = true,
    show-angles       = true,
    show-altitude     = none | A | B | C,
    show-circumcircle = false,
    theme             = sgk-vietnam
  ]
  ```

<a id="cmd-trigtikzexportcoords"></a>
#### 10. `\TrigTikzExportCoords` — Xuất Tọa độ sang Native TikZ
* **Cú pháp:** `\TrigTikzExportCoords{<id>}[ prefix = {} ]`
* **Hành vi:** Xuất các điểm ngọn trên đường tròn (`M1, M2, ...`) hoặc 3 đỉnh tam giác (`A, B, C, O, I`) thành `\coordinate` TikZ thuần trong môi trường `tikzpicture` hiện hành.

---

<a id="phan-3"></a>
## Phần 3. Bộ 4 Kịch bản Thực chiến Hoàn chỉnh (Có Bảng Đối chiếu Kết quả)

Tất cả các khối mã dưới đây đều **độc lập 100%** (chỉ cần `\usepackage{fasttrig}`, dùng `LuaLaTeX`/`XeLaTeX` với `fontspec` cho tiếng Việt Unicode). Các bảng đối chiếu đi kèm là giá trị kiểm chuẩn (golden fixtures).

<a id="mwe-1"></a>
### 3.1. Kịch bản 1 — Phương trình có ĐKXĐ, Hợp/Loại nghiệm, Tổng nghiệm & Khảo thí THPT 2025+

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fasttrig}
\begin{document}
\section*{Bài toán 1: Giải phương trình $\dfrac{\cos 3x}{\cos x} = 0$ và đếm nghiệm trên $[0; 2\pi]$}

% 1. Giải PT tử số cos(3x) = 0, sau đó loại ĐKXĐ cos(x) = 0 và lọc trên [0, 2pi]
\TrigSolveEq{tuSo}[expr={cos(3*x) = 0}, var=x]
\TrigExcludeRoots{tuSo}[exclude={cos(x) = 0}, into=nghiemCuoi]
\TrigFilterDomain{nghiemCuoi}[interval={[0, 2*pi]}, into=nghiemDoan]

% 2. Minh họa trực quan trên đường tròn lượng giác (tự mở/đóng tikzpicture)
\TrigTikzUnitCircle{nghiemCuoi}[
  theme            = modern-color,
  radius           = 2.6cm,
  show-excluded    = true,
  show-projections = true,
  connect-polygon  = true
]

% 3. Lời giải tự luận chi tiết & bảng tìm k nguyên chuẩn SGK 11
\TrigExplainEq{nghiemCuoi}[domain=nghiemDoan, style=textbook]
\TrigPrintDomainRoots{nghiemDoan}[show-k-ineq=true, show-sum=true]

% 4. Tự động sinh câu hỏi Khảo thí THPT 2025+ (Phần II & Phần III)
\TrigBuildTrueFalse{nghiemCuoi}[domain=nghiemDoan, seed=3, into=tf1]
\section*{Phần II — Trắc nghiệm Đúng/Sai}
\TrigPrintTrueFalseItems{tf1}[mode=student, layout=2col]

\section*{Đáp án Giáo viên}
\TrigPrintTrueFalseItems{tf1}[mode=solution, show-levels=true]
Số nghiệm trên $[0; 2\pi]$ (Phần III): \fbox{\textbf{\TrigFormatShortAnswer{nghiemDoan.count}}}.
\end{document}
```

**Bảng đối chiếu kết quả chuẩn:**

| Đại lượng | Giá trị đối chiếu chính xác (`RatPi`) |
| :--- | :--- |
| Họ nghiệm tử số $\cos 3x = 0$ | $x = \frac{\pi}{6} + k\frac{\pi}{3}$ ($6$ điểm ngọn trên $[0, 2\pi)$) |
| Điểm bị loại bởi ĐKXĐ $\cos x \neq 0$ | $\frac{\pi}{2}, \frac{3\pi}{2}$ (đánh dấu $\times$ đỏ) |
| Họ nghiệm cuối tối giản | $x = \pm \frac{\pi}{6} + k\pi$ ($k \in \mathbb{Z}$, $4$ điểm ngọn tạo hình chữ nhật) |
| Tập nghiệm trên $[0; 2\pi]$ | $\left\{\frac{\pi}{6}; \frac{5\pi}{6}; \frac{7\pi}{6}; \frac{11\pi}{6}\right\}$ (số nghiệm $= 4$, tổng nghiệm $= 4\pi$) |

---

<a id="mwe-2"></a>
### 3.2. Kịch bản 2 — Phương trình $a\sin x + b\cos x = c$, Bất phương trình & Đồ thị sóng $\pi$-ticks

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fasttrig}
\begin{document}
\section*{Bài toán 2: Phương trình bậc nhất theo $\sin x, \cos x$ & Bất phương trình}

% 1. Thu gọn điều hòa & giải phương trình sin(x) + sqrt(3)*cos(x) = sqrt(2)
\TrigIdentity{harm}[op=harmonic, target=sin, expr={sin(x) + sqrt(3)*cos(x)}]
\TrigSolveEq{eqH}[expr={sin(x) + sqrt(3)*cos(x) = sqrt(2)}, var=x]
\TrigWave{W1}[expr={2*sin(x + pi/3)}]

Thu gọn: $\sin x + \sqrt{3}\cos x = \TrigPrint{harm.result}$.
Họ nghiệm: \TrigPrintSolutions{eqH}.

% 2. Vẽ đồ thị sóng trên [-pi, pi] kèm đường cắt y = sqrt(2)
\TrigTikzDrawWave{W1}[
  theme      = sgk-vietnam,
  range      = {-pi, pi},
  x-tick     = pi/2,
  width      = 9.5cm,
  height     = 4.2cm,
  intersect  = sqrt(2),
  show-roots = true
]

% 3. Giải bất phương trình sin(x) > 1/2 & tô đậm cung mở trên đường tròn
\TrigSolveIneq{iq1}[expr={sin(x) > 1/2}, var=x]
\TrigTikzUnitCircle{iq1}[theme=exam-bw, show-arc=true, show-projections=true]
Tập nghiệm bất phương trình: $\TrigPrintSolutions{iq1}$.
\end{document}
```

**Bảng đối chiếu kết quả chuẩn:** Dạng điều hòa: $2\sin\left(x + \frac{\pi}{3}\right)$ ($R = 2, \varphi = \frac{\pi}{3}$) $\cdot$ Họ nghiệm: $x = -\frac{\pi}{12} + k2\pi$ và $x = \frac{5\pi}{12} + k2\pi$ $\cdot$ Giao điểm trên $[-\pi, \pi]$: $x \in \left\{-\frac{\pi}{12}; \frac{5\pi}{12}\right\}$ $\cdot$ Bất phương trình $\sin x > \frac{1}{2}$: cung mở $\left(\frac{\pi}{6}; \frac{5\pi}{6}\right)$ trên $[0, 2\pi)$.

---

<a id="mwe-3"></a>
### 3.3. Kịch bản 3 — Tính giá trị từ 1 tỉ số, Cung liên kết & Bảng giá trị đặc biệt

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fasttrig}
\begin{document}
% 1. Biết sin(a) = 3/5 và pi/2 < a < pi, tính cos(a), tan(a), sin(2a)
\TrigFromValue{valA}[given={sin=3/5}, range={(pi/2, pi)}, eval={sin(2*a)}]
\TrigExplainAngle{valA}[style=textbook]
Kết quả: $\cos\alpha = \TrigPrint{valA.cos}$, $\tan\alpha = \TrigPrint{valA.tan}$,
$\sin 2\alpha = \TrigPrint{valA.eval_value}$.

% 2. Phân tích góc -7pi/6 và vẽ cung định hướng
\TrigAngle{g1}[angle={-7*pi/6}]
\TrigTikzUnitCircle{g1}[theme=modern-color, show-arc=true, show-projections=true]

% 3. Bảng giá trị lượng giác góc đặc biệt chuẩn SGK
\TrigPrintValueTable[
  angles   = {0, pi/6, pi/4, pi/3, pi/2, 2*pi/3, 3*pi/4, 5*pi/6, pi},
  funcs    = {sin, cos, tan, cot},
  show-deg = true
]
\end{document}
```

**Bảng đối chiếu kết quả chuẩn:** $\cos\alpha = -\frac{4}{5}$, $\tan\alpha = -\frac{3}{4}$, $\cot\alpha = -\frac{4}{3}$, $\sin 2\alpha = -\frac{24}{25}$ $\cdot$ Góc $-\frac{7\pi}{6}$ có góc chính $\frac{5\pi}{6}$ (góc phần tư II), $\sin = \frac{1}{2}$, $\cos = -\frac{\sqrt{3}}{2}$, $\tan = -\frac{\sqrt{3}}{3}$.

---

<a id="mwe-4"></a>
### 3.4. Kịch bản 4 — Hệ thức lượng Tam giác (Lớp 10): Định lý Cosin, Sin, Heron & Hình vẽ

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fasttrig}
\begin{document}
\section*{Bài toán 4: Giải tam giác $ABC$ biết $b = 8$, $c = 5$, $\widehat{A} = 60^\circ$}

\TrigTriangle{TamGiac}[b=8, c=5, A=60deg]
\TrigTikzDrawTriangle{TamGiac}[
  theme             = sgk-vietnam,
  width             = 6.5cm,
  show-sides        = true,
  show-angles       = true,
  show-altitude     = A,
  show-circumcircle = true
]
\TrigPrintTriangleReport{TamGiac}[show-steps=true, show-table=true, fmt=exact]
\end{document}
```

**Bảng đối chiếu kết quả chuẩn:** $a = 7$ $\cdot$ $p = 10$ $\cdot$ $S = 10\sqrt{3}$ $\cdot$ $R = \frac{7\sqrt{3}}{3}$ $\cdot$ $r = \sqrt{3}$ $\cdot$ $h_a = \frac{20\sqrt{3}}{7}$ $\cdot$ $m_a = \frac{\sqrt{129}}{2}$.

---

<a id="phan-4"></a>
## Phần 4. Đặc tả Kiến trúc & Triển khai Lõi (Dành cho Maintainer)

<a id="muc-4-1"></a>
### 4.1. Kiến trúc 7 lớp (7-Layer DAG) & Động cơ Số học `RatPi` / `Radical`

Phụ thuộc đi một chiều tuyệt đối từ trên xuống; lõi `src/` (L0–L5) không chứa bất kỳ chuỗi tiếng Việt hay mã PGF/TikZ nào.

| Tầng | Trách nhiệm cốt lõi | Phụ thuộc |
| :--- | :--- | :--- |
| **L0 · Kernel** | Số hữu tỉ tối giản `Rat`, kiểu góc chính xác `RatPi` ($\frac{p}{q}\pi + \delta$), số căn bậc hai tối giản `Radical` ($\frac{a + b\sqrt{c}}{d}$), $\gcd/\text{lcm}$ chu kỳ | TeX, `expl3` |
| **L1 · Parser** | Dual-entry `l3keys` dispatcher, phân tích biểu thức góc (`rad`/`deg`/`dms`), phương trình/bất phương trình lượng giác, họ nghiệm & khoảng biên đóng/mở | L0 |
| **L2 · Object Store** | Sổ đăng ký ID toàn cục (`prop` $\to$ handle), cấu trúc bất biến và bộ đệm lazy theo nhóm thuộc tính | L0 |
| **L3 · Data Services** | Bảng căn thức chính xác bội $\frac{\pi}{12}$, động cơ cung liên kết, chuẩn hóa tọa độ đường tròn đơn vị và bộ lấy mẫu đồ thị sóng $\pi$-ticks | L0, L2 |
| **L4 · Solver Engines** | 6 bộ giải độc lập: `AngleAndIdentity`, `TriangleLaws`, `EquationSolver`, `InequalitySolver`, `RootAlgebra` (Combine/Exclude/Filter), `ExamVerifier` | L0, L2, L3 |
| **L5 · Data Contract** | Kiểm tra kiểu, truy vấn Dot-Notation (`schema_version=2`), xuất bản ghi thuần túy cho tầng hiển thị | L2, L3, L4 |
| **L6 · Frontend & Drivers** | 35 lệnh LaTeX2e `\Trig...`, driver bảng/lời giải tiếng Việt, khảo thí THPT 2025+, driver TikZ (UnitCircle, Wave, Triangle) & Beamer overlay | L1, L5 |

* **Kiểu `RatPi` & Chuẩn hóa Chu kỳ:** Mọi góc lưu bộ bốn $(p, q, \delta, \text{exact\_bool})$ biểu diễn $\frac{p}{q}\pi + \delta$. Khi $\text{exact\_bool}=\text{true}$ ($\delta = 0$), phép cộng/trừ/nhân/chia góc và lấy dư modulo $2\pi$ ($p \bmod 2q$) chạy hoàn toàn trên số nguyên chính xác — không bao giờ làm sai lệch bài toán so sánh trùng điểm ngọn.
* **Kiểu `Radical` (Căn thức Chính xác):** Hỗ trợ biểu diễn và rút gọn căn bậc hai chính xác cho mọi giá trị lượng giác của bội $\frac{\pi}{12}$ (kể cả $\frac{\sqrt{6}\pm\sqrt{2}}{4}$ và $2\pm\sqrt{3}$), cũng như $\sqrt{1 - r^2}$ trong `\TrigFromValue` và $S, R, r, h_a, m_a$ trong `\TrigTriangle`.

<a id="muc-4-2"></a>
### 4.2. Cấu trúc Dữ liệu Nội bộ, Thuật toán Hợp/Loại nghiệm & Dàn nhãn Đường tròn

* **Thuật toán Hợp nghiệm Tối thiểu (`RootCombiner`):**
  1. Quy mọi họ nghiệm hữu tỉ $\mathcal{F}_i = (\alpha_i, T_i)$ về chu kỳ chung $L = \text{LCM}(2\pi, T_1, \dots, T_m)$ (trên thực tế đa số chia hết $2\pi$ nên chiếu trực tiếp lên $[0, 2\pi)$).
  2. Khai triển thành tập các điểm ngọn phân biệt đã sắp xếp tăng dần $\theta_0 < \theta_1 < \dots < \theta_{N-1}$ (bỏ trùng bằng so sánh phân số $(p_1, q_1) = (p_2, q_2)$).
  3. **Tìm phân phủ tối thiểu bằng cấp số cộng trên vòng tròn:**
     * Trước tiên kiểm tra toàn bộ $N$ điểm có tạo cấp số cộng bước $\frac{2\pi}{N}$ không $\implies$ gộp thành **1 họ duy nhất** $x = \theta_0 + k\frac{2\pi}{N}$.
     * Nếu không, trích xuất tham lam theo thứ tự độ lớn chu kỳ nhỏ nhất (số điểm nhiều nhất: $N/2$, bước $\frac{\pi}{2}$, bước $\pi$ — đối xứng qua gốc $O$, rồi mới đến các điểm đơn chu kỳ $2\pi$).
     * Cuối cùng, nếu `prefer-pm=true`, ghép các cặp đối xứng qua trục $Ox$ ($\alpha$ và $-\alpha$ có cùng chu kỳ $T$) thành dạng $\pm\alpha + kT$.
* **Thuật toán Loại ĐKXĐ (`RootExcluder`):**
  * Khai triển tập loại trừ $\mathcal{E}$ lên cùng mẫu số chung với tập nghiệm $\mathcal{S}$ trên chu kỳ $L$.
  * Đánh dấu từng điểm $\theta \in \mathcal{S}$: nếu $\theta \in \mathcal{E}$ gán `status = excluded`, ngược lại `status = accepted`.
  * Chạy lại `RootCombiner` riêng trên tập con các điểm `accepted` để thu được biểu diễn họ nghiệm cuối tối giản nhất, đồng thời bảo toàn nguyên vẹn tọa độ các điểm `excluded` để `\TrigTikzUnitCircle` vẽ dấu $\times$.
* **Lọc & Tính Tổng Nghiệm trên Đoạn (`DomainFilter`):**
  * Với mỗi họ $\alpha_0 + kT$, tính cận nguyên $k_{\min} = \lceil \frac{a - \alpha_0}{T} \rceil$ (tăng thêm $1$ nếu đầu mút $a$ mở và đẳng thức xảy ra) và $k_{\max} = \lfloor \frac{b - \alpha_0}{T} \rfloor$ (giảm $1$ nếu đầu mút $b$ mở và đẳng thức xảy ra).
  * Tổng các nghiệm tính chính xác bằng công thức tổng cấp số cộng trên `RatPi`, cho kết quả chính xác dạng $\frac{p}{q}\pi$ (ví dụ $4\pi$).
* **Thuật toán Chống Va chạm Nhãn trên Đường tròn (`Label Repulsion`):**
  * Mặc định mỗi nhãn góc đặt tại góc $\theta_i$ ở bán kính $R + 4.5\text{mm}$. Nếu hai điểm ngọn liền kề cách nhau $< 15^\circ$, đẩy lệch nhẹ góc đặt nhãn của 2 điểm về hai phía ngược nhau và nối bằng vạch dẫn ngắn mảnh (`leader`), bảo đảm 100% nhãn sắc nét không đè chữ.

<a id="muc-4-3"></a>
### 4.3. Bảng Ánh xạ Đầy đủ 35 Lệnh Người dùng $\leftrightarrow$ Hàm Lõi `expl3`

| Nhóm | Lệnh Công khai (`LaTeX2e`) | Entry Point Lõi (`expl3`) | Module Nguồn |
| :--- | :--- | :--- | :--- |
| **1. Góc &** | `\TrigAngle` | `\fasttrig_angle_new:nn` | `fasttrig-angle.sty` |
| **Giá trị** | `\TrigFromValue` | `\fasttrig_angle_from_value:nn` | `fasttrig-angle.sty` |
| | `\TrigReduce` | `\fasttrig_reduce_run:nn` | `fasttrig-transform.sty` |
| | `\TrigConvert` | `\fasttrig_angle_convert:nn` | `fasttrig-angle.sty` |
| **2. Công thức,** | `\TrigIdentity` | `\fasttrig_identity_run:nn` | `fasttrig-transform.sty` |
| **Tam giác &** | `\TrigTriangle` | `\fasttrig_triangle_solve:nn` | `fasttrig-triangle.sty` |
| **Sóng** | `\TrigWave` | `\fasttrig_wave_new:nn` | `fasttrig-wave.sty` |
| **3. PT & BPT** | `\TrigSolveEq` | `\fasttrig_eq_solve:nn` | `fasttrig-equation.sty` |
| | `\TrigSolveIneq` | `\fasttrig_ineq_solve:nn` | `fasttrig-inequality.sty` |
| | `\TrigRootSet` | `\fasttrig_roots_new:nn` | `fasttrig-roots.sty` |
| **4. Đại số** | `\TrigCombineRoots` | `\fasttrig_roots_combine:nn` | `fasttrig-roots.sty` |
| **Họ nghiệm** | `\TrigExcludeRoots` | `\fasttrig_roots_exclude:nn` | `fasttrig-roots.sty` |
| | `\TrigFilterDomain` | `\fasttrig_roots_filter:nn` | `fasttrig-roots.sty` |
| **5. Truy xuất** | `\TrigVal` | `\fasttrig_query_value:n` | `fasttrig-access.sty` |
| | `\TrigPrint` | `\fasttrig_query_print:nn` | `fasttrig-access.sty` |
| | `\TrigGet` | `\fasttrig_query_get:nn` | `fasttrig-access.sty` |
| **6. Sư phạm** | `\TrigPrintValueTable` | `\fasttrig_table_values:n` | `fasttrig-table-driver.sty` |
| **& Khảo thí** | `\TrigPrintTriangleReport` | `\fasttrig_print_triangle:nn` | `fasttrig-table-driver.sty` |
| | `\TrigPrintSolutions` | `\fasttrig_print_solutions:nn` | `fasttrig-table-driver.sty` |
| | `\TrigExplainEq` | `\fasttrig_explain_eq:nn` | `fasttrig-table-driver.sty` |
| | `\TrigPrintDomainRoots` | `\fasttrig_print_domain_roots:nn` | `fasttrig-table-driver.sty` |
| | `\TrigExplainAngle` | `\fasttrig_explain_angle:nn` | `fasttrig-table-driver.sty` |
| | `\TrigBuildTrueFalse` | `\fasttrig_exam_build_tf:nn` | `fasttrig-exam.sty` |
| | `\TrigPrintTrueFalseItems` | `\fasttrig_exam_print_tf:nn` | `fasttrig-exam.sty` |
| | `\TrigFormatShortAnswer` | `\fasttrig_exam_short_answer:nn` | `fasttrig-exam.sty` |
| **7. Đồ họa** | `\TrigTikzSet` | `\fasttrig_tikz_set:n` | `fasttrig-tikz-driver.sty` |
| **TikZ** | `\TrigTikzDefineStyle` | `\fasttrig_tikz_style_define:nn` | `fasttrig-tikz-driver.sty` |
| | `\TrigTikzUnitCircle` | `\fasttrig_tikz_unit_circle:nn` | `fasttrig-tikz-driver.sty` |
| | `\TrigTikzBaseCircle` | `\fasttrig_tikz_base_circle:n` | `fasttrig-tikz-driver.sty` |
| | `\TrigTikzDirectedArc` | `\fasttrig_tikz_directed_arc:n` | `fasttrig-tikz-driver.sty` |
| | `\TrigTikzPlotPoints` | `\fasttrig_tikz_plot_points:nn` | `fasttrig-tikz-driver.sty` |
| | `\TrigTikzAxisLine` | `\fasttrig_tikz_axis_line:n` | `fasttrig-tikz-driver.sty` |
| | `\TrigTikzDrawWave` | `\fasttrig_tikz_draw_wave:nn` | `fasttrig-tikz-driver.sty` |
| | `\TrigTikzDrawTriangle` | `\fasttrig_tikz_draw_triangle:nn` | `fasttrig-tikz-driver.sty` |
| | `\TrigTikzExportCoords` | `\fasttrig_tikz_export_coords:nn` | `fasttrig-tikz-driver.sty` |

<a id="muc-4-4"></a>
### 4.4. Lộ trình Triển khai 5 Pha, Tiêu chí Nghiệm thu & Chuyển đổi từ v1.0

| Pha | Hạng mục triển khai | Điều kiện nghiệm thu bắt buộc (Definition of Done) |
| :--- | :--- | :--- |
| **Pha 1 · Lõi `RatPi`/`Radical` & Góc** | Kernel `RatPi`, `Radical`, Dual-Entry Parser, Registry, Nhóm 1 (`Angle`, `FromValue`, `Reduce`, `Convert`) & Bộ ba truy xuất. | Kiểm chứng tất cả bội $\frac{\pi}{12}$ trên 4 góc phần tư, $\sin\left(-\frac{7\pi}{6}\right)=\frac{1}{2}$, $\tan\frac{\pi}{2}=\text{undefined}$, quy đổi độ $\leftrightarrow$ rad $\leftrightarrow$ DMS và `\TrigFromValue` tại Kịch bản 3. |
| **Pha 2 · Công thức, Tam giác & Sóng** | Nhóm 2 (`Identity`, `Triangle`, `Wave`). | Xác minh thu gọn $a\sin x + b\cos x = R\sin(x+\varphi)$, giải tam giác $(5,7,8)$ với $\widehat{A}=60^\circ$ ($S=10\sqrt{3}, R=\frac{7\sqrt{3}}{3}$), trường hợp SSA 2 nhánh, và khảo sát chu kỳ/tiệm cận của $\tan/\cot$. |
| **Pha 3 · PT, BPT & Đại số Họ nghiệm** | Nhóm 3 (`SolveEq`, `SolveIneq`, `RootSet`) & Nhóm 4 (`CombineRoots`, `ExcludeRoots`, `FilterDomain`). | Kiểm chứng gộp 3 họ nghiệm thành $x = \frac{\pi}{6} + k\frac{\pi}{3}$, loại ĐKXĐ tách lại thành $\pm\frac{\pi}{6} + k\pi$, biên đóng/mở `[0,2pi]` vs `(0,2pi)`, tổng nghiệm $= 4\pi$ và bất phương trình $\sin x > \frac{1}{2}$. |
| **Pha 4 · Sư phạm & Khảo thí THPT 2025+** | Nhóm 6 (6 lệnh bảng/lời giải SGK + 3 lệnh khảo thí THPT 2025+). | Bản `student` không lộ đáp án/mức độ; `ShortAnswer` chặn chính xác chuỗi $> 4$ ô; bảng giá trị điền đúng `||`; lời giải PT & tam giác chuẩn văn phong GDPT 2018. |
| **Pha 5 · Đồ họa TikZ & Theme 3 Tầng** | Nhóm 7 (10 lệnh TikZ, 5 Preset Theme, Smart Context, Beamer overlay) & kiểm thử hồi quy đa engine (`LuaLaTeX`, `XeLaTeX`, `pdfLaTeX`). | Biên dịch $0$ lỗi 100% 4 Kịch bản Phần 3; cung xoắn ốc $> 2\pi$ mượt mà; nhãn điểm ngọn gần nhau tự tách không đè chữ; đồ thị sóng chia vạch phân số $\pi$ và vẽ đúng tiệm cận đứng của $\tan/\cot$. |

**Ghi chú chuyển đổi từ bản nháp v1.0:** Thống nhất toàn bộ lệnh sang chuẩn 100% Targeted/Pure Key-Value (xóa bỏ đối số vị trí nhiều ngoặc nhọn và ngoặc vuông treo cuối `[\macro]`); thay thế họ getter riêng (`\TrigGetSin`, `\TrigCountDomainRoots`...) bằng Bộ ba Dot-Notation (`\TrigVal`, `\TrigPrint`, `\TrigGet`); nâng cấp `\TrigSolveBasic` thành `\TrigSolveEq` đa dạng và bổ sung `\TrigSolveIneq`, `\TrigFromValue`, `\TrigIdentity`, `\TrigTriangle`, `\TrigWave`, bộ Khảo thí THPT 2025+, đồ thị sóng `\TrigTikzDrawWave`, hình tam giác `\TrigTikzDrawTriangle` và Theme Engine 3 tầng độc lập (gỡ bỏ hoàn toàn phụ thuộc vào `cornellnote`).