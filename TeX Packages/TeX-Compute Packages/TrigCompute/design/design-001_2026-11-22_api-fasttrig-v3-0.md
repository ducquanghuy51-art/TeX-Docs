# `fastTrig` (v3.0) — Đặc Tả API & Cẩm Nang Toàn Diện Lượng Giác, Hệ Thức Lượng & Ứng Dụng Thực Tế LaTeX

> **Thẻ Tóm Tắt Nhanh (Executive Card)** · Phiên bản đặc tả: `v3.0 (Master Specification)` · `schema_version = 3` · `22/11/2026`
>
> * **Định danh gói:** `fasttrig` (Lõi số học góc chính xác `RatPi` & căn thức đại số `Radical` thuần `expl3` — không cần `--shell-escape`, không phụ thuộc Lua) $\cdot$ tự động tích hợp `fasttrig-table-driver` (bảng giá trị đặc biệt, bảng biến thiên, lời giải tự luận SGK), `fasttrig-exam` (Khảo thí THPT 2025+) và `fasttrig-tikz-driver` (Đồ họa TikZ chuẩn Z-Order 5 lớp & Theme Engine 3 tầng độc lập).
> * **Phạm vi bao phủ toàn diện THPT & Chuyên Toán (42 lệnh chuẩn hóa):**
>   * **Lớp 9 & Lớp 10 GDPT 2018:** Tỉ số lượng giác góc nhọn, Giá trị lượng giác góc $0^\circ$ đến $180^\circ$, **Hệ thức lượng tam giác** (Cosin, Sin, Heron, $S, R, r, h_a, m_a$, SSA 2 nhánh) và **Bài toán đo đạc thực địa** (đo chiều cao tháp 2 góc nâng, góc phương vị).
>   * **Lớp 11 GDPT 2018 & Chuyên Toán:** Góc & cung lượng giác (xoắn ốc $> 2\pi$), cung liên kết, công thức biến đổi, kiểm chứng đẳng thức lượng giác ($A+B+C=\pi$), khảo sát hàm sóng & bảng biến thiên, **GTLN–GTNN hàm lượng giác** (bậc nhất, bậc hai, phân thức $\frac{a\sin+b\cos+c}{d\sin+e\cos+f}$, đối xứng), **Phương trình lượng giác** (cơ bản, bậc nhất, bậc hai, đẳng cấp, đối xứng), **Phương trình chứa tham số $m$** (đếm đúng $k$ nghiệm trên $[a,b]$), Bất phương trình lượng giác, Hợp/Loại họ nghiệm trên đường tròn đơn vị, và **Mô hình thực tế điều hòa** (Vòng quay Ferris, Thủy triều, Dao động).
>   * **Khảo thí THPT 2025+:** Tự động sinh 4 mệnh đề Đúng/Sai (`NB`, `TH`, `VD`, `VDC`) có kiểm chứng toán học & Chuẩn hóa Trả lời ngắn $\le 4$ ô ký tự.
> * **Triết lý thiết kế:** **100% Dual-Entry Key-Value (`kebab-case`)** $\cdot$ **Một ID đối tượng bất biến (Lazy Auto-Analyze)** $\cdot$ **Truy xuất Dot-Notation** $\cdot$ **Zero External Package Dependency**.

**Ví dụ 6 dòng chạy trọn vẹn từ giải phương trình lượng giác có ĐKXĐ đến hình vẽ đường tròn & lời giải:**

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fasttrig}
\begin{document}
\TrigSolveEq{eq1}[expr={cos(3*x) = 0}, var=x]
\TrigExcludeRoots{eq1}[exclude={cos(x) = 0}, into=sol1]
\TrigFilterDomain{sol1}[interval={[0, 2*pi]}, into=dom1]
\TrigTikzUnitCircle{sol1}[theme=modern-color, connect-polygon=true, show-projections=true]
\TrigExplainEq{sol1}[domain=dom1]
\end{document}
```

---

## MỤC LỤC ĐIỀU HƯỚNG 2 CẤP

* [Phần 1. Khởi động trong 60 giây & Bản đồ Toàn cảnh](#phan-1)
  * [1.1. Ba Quy tắc Vàng của Cú pháp & Hợp đồng An toàn](#muc-1-1)
  * [1.2. Sơ đồ Luồng Tư duy Lượng giác & Hệ thức lượng](#muc-1-2)
  * [1.3. Chọn nhanh Lệnh theo 18 Tình huống THPT & Chuyên Toán](#muc-1-3)
  * [1.4. Master Cheat Sheet — Bảng Tra cứu Toàn bộ 42 Lệnh](#muc-1-4)
* [Phần 2. Từ điển API Người dùng Toàn diện (7 Nhóm chức năng)](#phan-2)
  * [2.1. Nhóm 1 — Góc Lượng giác, Giá trị Căn thức, Biến đổi & Kiểm chứng Đẳng thức (6 lệnh)](#nhom-1)
  * [2.2. Nhóm 2 — Hệ thức Lượng Tam giác, Hàm Sóng, GTLN–GTNN & Mô hình Thực tế (4 lệnh)](#nhom-2)
  * [2.3. Nhóm 3 — Giải Phương trình, Tham số $m$, Bất phương trình & Họ nghiệm (4 lệnh)](#nhom-3)
  * [2.4. Nhóm 4 — Đại số Họ nghiệm trên Đường tròn $\mathbb{R}/2\pi\mathbb{Z}$ (3 lệnh)](#nhom-4)
  * [2.5. Nhóm 5 — Hệ thống Truy xuất Dot-Notation & Lược đồ Thuộc tính (3 lệnh)](#nhom-5)
  * [2.6. Nhóm 6 — Trình bày Sư phạm SGK, Bảng Biến thiên & Khảo thí THPT 2025+ (11 lệnh)](#nhom-6)
  * [2.7. Nhóm 7 — Động cơ Đồ họa TikZ Chuẩn Z-Order 5 Lớp & Theme 3 Tầng (11 lệnh)](#nhom-7)
* [Phần 3. Bộ 5 Kịch bản Thực chiến Hoàn chỉnh (Có Bảng Đối chiếu Chuẩn)](#phan-3)
  * [3.1. Kịch bản 1 — Phương trình có ĐKXĐ, Hợp/Loại nghiệm, Tổng nghiệm & Khảo thí 2025+](#mwe-1)
  * [3.2. Kịch bản 2 — Phương trình chứa Tham số $m$, Bất phương trình & Đồ thị sóng $\pi$-ticks](#mwe-2)
  * [3.3. Kịch bản 3 — Tìm GTLN–GTNN Hàm Phân thức Lượng giác & Kiểm chứng Đẳng thức](#mwe-3)
  * [3.4. Kịch bản 4 — Hệ thức lượng Tam giác (Lớp 10) & Bài toán Đo chiều cao Tháp 2 Góc nâng](#mwe-4)
  * [3.5. Kịch bản 5 — Bài toán Thực tế Vòng quay Ferris (GDPT 2018) & Bảng Giá trị Đặc biệt](#mwe-5)
* [Phần 4. Đặc tả Kiến trúc & Triển khai Lõi (Dành cho Maintainer)](#phan-4)
  * [4.1. Kiến trúc 7 lớp (7-Layer DAG) & Động cơ Số học `RatPi` / `Radical`](#muc-4-1)
  * [4.2. Thuật toán Cốt lõi: Hợp/Loại nghiệm, Tham số $m$, GTLN–GTNN & Chống Va chạm Nhãn](#muc-4-2)
  * [4.3. Bảng Ánh xạ Đầy đủ 42 Lệnh Người dùng $\leftrightarrow$ Hàm Lõi `expl3`](#muc-4-3)
  * [4.4. Quy ước Dễ nhầm lẫn (Gotchas) & Danh mục Chẩn đoán Lỗi (`l3msg`)](#muc-4-4)

---

<a id="phan-1"></a>
## Phần 1. Khởi động trong 60 giây & Bản đồ Toàn cảnh

<a id="muc-1-1"></a>
### 1.1. Ba Quy tắc Vàng của Cú pháp & Hợp đồng An toàn

1. **Một chuẩn cú pháp duy nhất — Dual-Entry Key-Value (`100% kebab-case`):**
   * Mọi lệnh tính toán, truy vấn và trình bày bảng/đề thi đều hỗ trợ song song hai dạng tương đương $100\%$:
     * *Targeted Key-Value (khuyên dùng):* `\TrigCmd{<id>}[ key-1 = val-1, key-2 = val-2 ]`
     * *Pure Key-Value:* `\TrigCmd[ id = <id>, key-1 = val-1, key-2 = val-2 ]`
   * *Ngoại lệ gọn nhẹ cho nhóm TikZ:* Các lệnh vẽ gắn đối tượng (`\TrigTikzUnitCircle`, `\TrigTikzPlotPoints`, `\TrigTikzDrawWave`, `\TrigTikzDrawTriangle`, `\TrigTikzDrawModel`, `\TrigTikzExportCoords`) luôn đặt ID đối tượng trong ngoặc nhọn đầu tiên `{<id>}[...]`; các lệnh vẽ nền/cấu hình không gắn ID (`\TrigTikzSet`, `\TrigTikzBaseCircle`, `\TrigTikzDirectedArc`, `\TrigTikzAxisLine`) chỉ nhận `[...]`.
   * Có thể bỏ hoàn toàn ngoặc vuông `[...]` khi dùng mọi giá trị mặc định. Giá trị có chứa dấu phẩy (như `families={...}`, `interval={[0, 2*pi]}`, `angles={0, pi/6, pi/4}`) **bắt buộc bọc trong `{...}`**.

2. **Một ID Đối tượng Bất biến & Lưu đệm Lười (Single Object ID & Lazy Auto-Analyze):**
   * Khai báo đối tượng **một lần duy nhất** (`\TrigAngle{a1}`, `\TrigSolveEq{eq1}`, `\TrigTriangle{T1}`, `\TrigWave{W1}`, `\TrigExtrema{ex1}`, `\TrigModel{fw1}`). Mọi đại lượng phái sinh (góc phần tư, 4 GTLG căn thức, điểm ngọn trên $[0, 2\pi)$, bán kính $R, r$, GTLN/GTNN) được tự động tính và lưu đệm ngay trong đối tượng gốc.
   * Mọi đối tượng đều **bất biến** (không ghi đè ID cũ). Các kết quả biến đổi tiếp nối (hợp nghiệm, loại ĐKXĐ, lọc đoạn $[a,b]$, sinh câu Đúng/Sai) được lưu vào ID mới qua khóa bắt buộc `into = <res-id>`.

3. **Số học Chính xác `RatPi` / `Radical`, Định danh & Fail-Before-Commit:**
   * **Zero Drift trên đường tròn đơn vị:** Mọi góc đặc biệt lưu dưới dạng $\alpha = \frac{p}{q}\pi$ tối giản ($q > 0, \gcd(|p|, q) = 1$). So sánh trùng điểm ngọn ($\alpha_1 \equiv \alpha_2 \pmod{2\pi}$), hợp họ nghiệm và loại ĐKXĐ chạy **100% trên phân số nguyên chính xác**, loại bỏ hoàn toàn sai số dấu phẩy động.
   * **Căn thức chính xác (`Radical`):** Mọi bội của $\frac{\pi}{12}$ ($15^\circ$), biểu thức $\sqrt{1 - r^2}$, độ dài/diện tích tam giác và GTLN/GTNN hàm lượng giác xuất dạng căn thức tối giản (như $\frac{\sqrt{6}-\sqrt{2}}{4}$, $\frac{7\sqrt{3}}{3}$, $1 \pm \sqrt{5}$).
   * **Định danh & An toàn Giao dịch:** ID khớp `[A-Za-z][A-Za-z0-9_-]*` (không trùng 8 từ khóa cấm `na`, `inf`, `-inf`, `true`, `false`, `auto`, `all`, `none`). Lỗi đầu vào (trùng ID, sai khóa, $|\sin| > 1$, tam giác vi phạm bất đẳng thức tam giác) dừng trước khi ghi sổ đăng ký (**Fail-Before-Commit**). Phương trình vô nghiệm (`no-solution`), đồng nhất thức (`identity`) hay $\tan\frac{\pi}{2}$ (`undefined`) là dữ liệu hợp lệ lưu kèm mã `status`.

---

<a id="muc-1-2"></a>
### 1.2. Sơ đồ Luồng Tư duy Lượng giác & Hệ thức lượng

```mermaid
flowchart LR
    Init["1. KHỞI TẠO & PHÂN TÍCH<br/>Góc & Công thức: \TrigAngle, \TrigFromValue, \TrigReduce, \TrigIdentity, \TrigVerify<br/>Tam giác & Thực tế: \TrigTriangle, \TrigModel<br/>Hàm & PT/BPT: \TrigWave, \TrigExtrema, \TrigSolveEq, \TrigParamEq, \TrigSolveIneq"] --> Alg["2. ĐẠI SỐ HỌ NGHIỆM (RatPi)<br/>\TrigRootSet, \TrigCombineRoots<br/>\TrigExcludeRoots (Loại ĐKXĐ)<br/>\TrigFilterDomain (Đếm & Tổng nghiệm)"]
    Init --> Out1["3. TRUY XUẤT, SƯ PHẠM & ĐỀ THI<br/>\TrigVal, \TrigPrint, \TrigGet<br/>Bảng GTLG, Bảng biến thiên, Lời giải SGK<br/>Đúng/Sai & Trả lời ngắn 2025+"]
    Alg --> Out1
    Init --> Out2["4. ĐỒ HỌA TIKZ (Z-ORDER 5 LỚP)<br/>Đường tròn lượng giác & Xoắn ốc,<br/>Đồ thị sóng pi-ticks, Tam giác,<br/>Mô hình Vòng quay Ferris & Tháp 2 góc nâng"]
    Alg --> Out2
```

---

<a id="muc-1-3"></a>
### 1.3. Chọn nhanh Lệnh theo 18 Tình huống THPT & Chuyên Toán

| # | Nhu cầu thực tế của Giáo viên / Học sinh THPT | Tổ hợp Lệnh Khuyên Dùng | Nhóm |
|---:|---|---|---|
| 1 | Phân tích góc lượng giác (rad/độ), quy đổi độ $\leftrightarrow$ rad $\leftrightarrow$ DMS và tính 4 GTLG căn thức | `\TrigAngle{g1}[angle={-7*pi/6}]` ; `\TrigConvert[angle={150deg}, to=rad, print=true]` | 1 |
| 2 | Biết 1 tỉ số ($\sin\alpha = 3/5$, $\alpha \in (\frac{\pi}{2}, \pi)$), tính 3 GTLG còn lại & biểu thức $\sin 2\alpha$ | `\TrigFromValue{v1}[given={sin=3/5}, range={(pi/2, pi)}, eval={sin(2*a)}]` | 1 |
| 3 | Thu gọn biểu thức cung liên kết (đối, bù, phụ, hơn kém $\pi, \frac{\pi}{2}$) kèm giải thích từng bước | `\TrigReduce{r1}[expr={sin(pi/2 + x) + cos(pi - x)}]` $\to$ `\TrigExplainAngle{r1}` | 1 & 6 |
| 4 | Biến đổi công thức (cộng, nhân đôi, hạ bậc, tích $\leftrightarrow$ tổng) & đưa $a\sin x + b\cos x \to R\sin(x+\varphi)$ | `\TrigIdentity{h1}[op=harmonic, expr={sin(x) + sqrt(3)*cos(x)}]` | 1 |
| 5 | **Kiểm chứng đẳng thức lượng giác** (kể cả trong tam giác $A+B+C=\pi$) & tìm phản ví dụ nếu sai | `\TrigVerify{vf1}[lhs={sin(2*x)/(1+cos(2*x))}, rhs={tan(x)}]` | 1 |
| 6 | Giải tam giác (Lớp 9–10: Cosin, Sin, Heron, $S, R, r, h_a, m_a$, SSA 2 nhánh), in lời giải & vẽ hình | `\TrigTriangle{T1}[b=8, c=5, A=60deg]` $\to$ `\TrigTikzDrawTriangle{T1}` | 2 & 7 |
| 7 | Khảo sát hàm sóng $A\operatorname{trig}(\omega x+\varphi)+d$, lập **bảng biến thiên** & vẽ đồ thị $\pi$-ticks | `\TrigWave{W1}[expr={2*sin(x + pi/3)}]` $\to$ `\TrigPrintSignTable{W1}` | 2 & 6 |
| 8 | **Tìm GTLN – GTNN** của $a\sin+b\cos+c$, bậc hai, hay phân thức $\frac{\sin x + 2\cos x + 1}{\sin x + \cos x + 2}$ | `\TrigExtrema{ex1}[expr={(sin(x)+2*cos(x)+1)/(sin(x)+cos(x)+2)}]` $\to$ `\TrigExplainExtrema{ex1}` | 2 & 6 |
| 9 | Giải & vẽ **Bài toán Thực tế GDPT 2018**: Vòng quay Ferris, Dao động điều hòa, Đo chiều cao tháp | `\TrigModel{fw}[type=ferris-wheel, radius=25, center-height=28, period=120]` $\to$ `\TrigTikzDrawModel{fw}` | 2 & 7 |
| 10 | Giải PT lượng giác đa dạng (cơ bản, bậc nhất, bậc hai, đẳng cấp, đối xứng, tích) | `\TrigSolveEq{eq1}[expr={2*sin(x)^2 - 3*sin(x) + 1 = 0}]` | 3 |
| 11 | Giải **PT lượng giác chứa tham số $m$** (có nghiệm, vô nghiệm, có đúng $k$ nghiệm trên $[a,b]$) | `\TrigParamEq{pm1}[expr={sin(x) + sqrt(3)*cos(x) = m}, cond={roots-count=2}, interval={[0, 2*pi]}]` | 3 |
| 12 | Giải Bất phương trình lượng giác cơ bản & tô đậm cung mở/đóng trên đường tròn đơn vị | `\TrigSolveIneq{iq1}[expr={sin(x) > 1/2}]` $\to$ `\TrigTikzUnitCircle{iq1}` | 3 & 7 |
| 13 | Hợp nhiều họ nghiệm trên đường tròn đơn vị thành dạng tối giản nhất | `\TrigCombineRoots{c1}[families={pi/6+k*pi, 5*pi/6+k*pi, pi/2+k*pi}]` | 4 |
| 14 | Loại nghiệm vi phạm ĐKXĐ & đánh dấu dấu gạch chéo $\times$ đỏ trực quan trên đường tròn | `\TrigExcludeRoots{eq1}[exclude={cos(x)=0}, into=sol1]` $\to$ `\TrigTikzUnitCircle{sol1}` | 4 & 7 |
| 15 | Đếm số nghiệm, liệt kê, tìm nghiệm dương nhỏ nhất & tính **tổng các nghiệm** trên $[a,b]$ | `\TrigFilterDomain{sol1}[interval={[0, 2*pi]}, into=dom1]` $\to$ `\TrigPrintDomainRoots{dom1}` | 4 & 6 |
| 16 | In bảng giá trị lượng giác các góc đặc biệt chuẩn SGK (độ, rad & ký hiệu `||` kỳ dị) | `\TrigPrintValueTable[angles={0, pi/6, pi/4, pi/3, pi/2, pi}]` | 6 |
| 17 | Vẽ cung lượng giác xoắn ốc $> 2\pi$, trục tiếp tuyến $\tan/\cot$ & trình chiếu Beamer | `\TrigTikzDirectedArc[start=0, end={13*pi/6}, spiral=true]` | 7 |
| 18 | Sinh **Câu Đúng/Sai 4 mức (Phần II)** & **Trả lời ngắn $\le 4$ ô (Phần III THPT 2025+)** | `\TrigBuildTrueFalse{sol1}[domain=dom1, into=tf1]` $\to$ `\TrigFormatShortAnswer{dom1.count}` | 6 |

---

<a id="muc-1-4"></a>
### 1.4. Master Cheat Sheet — Bảng Tra cứu Toàn bộ 42 Lệnh

| Nhóm | Lệnh API | Cú pháp chuẩn hóa | Công dụng tóm tắt |
| :--- | :--- | :--- | :--- |
| **1. Góc, Giá** | [`\TrigAngle`](#cmd-trigangle) | `\TrigAngle{a}[angle={-7*pi/6}, unit=auto \| rad \| deg]` | Phân tích góc lượng giác, góc chính $(-\pi,\pi]$ & $[0,2\pi)$, 4 GTLG căn thức. |
| **trị & Biến đổi** | [`\TrigFromValue`](#cmd-trigfromvalue) | `\TrigFromValue{v}[given={sin=3/5}, range={(pi/2,pi)}, eval={...}]` | Tính chính xác 3 GTLG còn lại & biểu thức từ 1 tỉ số + góc phần tư/khoảng. |
| *(6 lệnh)* | [`\TrigReduce`](#cmd-trigreduce) | `\TrigReduce{r}[expr={sin(pi/2+x) + cos(pi-x)}]` | Rút gọn biểu thức cung liên kết (đối, bù, phụ, hơn kém $\pi, \frac{\pi}{2}$). |
| | [`\TrigConvert`](#cmd-trigconvert) | `\TrigConvert[angle={150deg}, to=rad \| deg \| dms, print=true]` | Quy đổi trực tiếp độ $\leftrightarrow$ radian phân số $\pi$ $\leftrightarrow$ độ–phút–giây (DMS). |
| | [`\TrigIdentity`](#cmd-trigidentity) | `\TrigIdentity{id}[op=harmonic \| product-to-sum \| ..., expr={...}]` | Công thức cộng, nhân đôi, hạ bậc, tích $\leftrightarrow$ tổng & $R\sin(x+\varphi)$. |
| | [`\TrigVerify`](#cmd-trigverify) | `\TrigVerify{vf}[lhs={...}, rhs={...}, context=general \| triangle]` | Kiểm chứng đẳng thức lượng giác & đẳng thức tam giác $A+B+C=\pi$. |
| **2. Tam giác,** | [`\TrigTriangle`](#cmd-trigtriangle) | `\TrigTriangle{T}[b=8, c=5, A=60deg, branch=acute \| obtuse]` | Giải tam giác vuông/thường (Cosin, Sin, Heron, $S, R, r, h_a, m_a$, SSA). |
| **Sóng, Cực trị** | [`\TrigWave`](#cmd-trigwave) | `\TrigWave{W}[expr={2*sin(2*x - pi/3) + 1}]` | Khảo sát hàm sóng (biên độ, chu kỳ $T$, TXĐ, TGT, chẵn/lẻ, tiệm cận). |
| **& Thực tế** | [`\TrigExtrema`](#cmd-trigextrema) | `\TrigExtrema{ex}[expr={...}, domain=R \| {[a,b]}]` | Tìm GTLN–GTNN hàm lượng giác (bậc nhất, bậc hai, phân thức, đối xứng) & điểm đạt. |
| *(4 lệnh)* | [`\TrigModel`](#cmd-trigmodel) | `\TrigModel{m}[type=ferris-wheel \| tower-height \| harmonic, ...]` | Bài toán thực tế GDPT 2018 (Vòng quay Ferris, Đo chiều cao tháp 2 góc nâng...). |
| **3. Phương** | [`\TrigSolveEq`](#cmd-trigsolveeq) | `\TrigSolveEq{eq}[expr={...}, var=x, auto-domain=true]` | Giải PT lượng giác (cơ bản, bậc nhất, bậc hai, đẳng cấp, đối xứng, tích). |
| **trình, Tham** | [`\TrigParamEq`](#cmd-trigparameq) | `\TrigParamEq{pm}[expr={...}, param=m, cond={...}, interval={...}]` | Giải điều kiện tham số $m$ (có nghiệm, vô nghiệm, đúng $k$ nghiệm trên $[a,b]$). |
| **số & BPT** | [`\TrigSolveIneq`](#cmd-trigsolveineq) | `\TrigSolveIneq{iq}[expr={sin(x) > 1/2}, var=x]` | Giải BPT lượng giác cơ bản, xuất cung nghiệm mở/đóng trên $[0, 2\pi)$. |
| *(4 lệnh)* | [`\TrigRootSet`](#cmd-trigrootset) | `\TrigRootSet{rs}[families={pi/6+k*pi, 5*pi/6+k*pi}, var=x]` | Khai báo trực tiếp tập các họ nghiệm $\alpha_i + k T_i$ để hợp/loại/vẽ. |
| **4. Đại số** | [`\TrigCombineRoots`](#cmd-trigcombineroots) | `\TrigCombineRoots{c}[source={eq1,eq2} \| families={...}]` | Hợp nhiều họ nghiệm trên $\mathbb{R}/2\pi\mathbb{Z}$ thành số họ tối giản nhất. |
| **Họ nghiệm** | [`\TrigExcludeRoots`](#cmd-trigexcluderoots) | `\TrigExcludeRoots{src}[exclude={cos(x)=0}, into=dst]` | Loại nghiệm vi phạm ĐKXĐ, tách điểm nhận (`accepted`) & loại (`excluded`). |
| *(3 lệnh)* | [`\TrigFilterDomain`](#cmd-trigfilterdomain) | `\TrigFilterDomain{src}[interval={[0, 2*pi]}, into=dom]` | Lọc, đếm, tìm min/max, nghiệm dương nhỏ nhất & tổng nghiệm trên đoạn/khoảng. |
| **5. Truy xuất** | [`\TrigVal`](#cmd-trigval) | `\TrigVal{id.prop}` \| `\TrigVal[id=id.prop]` | Đọc thô $O(1)$ mở rộng hoàn toàn (trong `\edef`, `\inteval`, `\fpeval`). |
| *(3 lệnh)* | [`\TrigPrint`](#cmd-trigprint) | `\TrigPrint{id.prop}[fmt=auto \| exact \| dec \| rad \| deg \| dms]` | Tự làm ấm Lazy Cache & in chuẩn SGK (căn thức, phân số $\pi$, độ). |
| | [`\TrigGet`](#cmd-trigget) | `\TrigGet{id.prop}[into=\macro]` | Tự làm ấm Lazy Cache & gán cục bộ giá trị thô vào macro người dùng. |
| **6. Sư phạm** | [`\TrigPrintValueTable`](#cmd-trigprintvaluetable) | `\TrigPrintValueTable[angles={...}, funcs={sin,cos,tan,cot}]` | Bảng giá trị góc đặc biệt chuẩn SGK (hàng độ, hàng radian & dấu `||`). |
| **& Khảo thí** | [`\TrigPrintTriangleReport`](#cmd-trigprinttrianglereport) | `\TrigPrintTriangleReport{T}[show-steps=true, show-table=true]` | Lời giải hệ thức lượng & bảng tổng hợp cạnh, góc, $S, R, r, h_a, m_a$. |
| *(11 lệnh)* | [`\TrigPrintSolutions`](#cmd-trigprintsolutions) | `\TrigPrintSolutions{sol}[style=cases \| set, k-symbol=k]` | Công thức họ nghiệm chuẩn SGK (dấu ngoặc vuông `[` khi nhiều họ). |
| | [`\TrigExplainEq`](#cmd-trigexplaineq) | `\TrigExplainEq{sol \| pm}[domain=dom, style=textbook \| compact]` | Lời giải tự luận tiếng Việt cho PT lượng giác, ĐKXĐ & tham số $m$. |
| | [`\TrigPrintDomainRoots`](#cmd-trigprintdomainroots) | `\TrigPrintDomainRoots{dom}[show-k-ineq=true, show-sum=true]` | Bước giải $k \in \mathbb{Z}$, liệt kê nghiệm tăng dần & tổng các nghiệm. |
| | [`\TrigExplainAngle`](#cmd-trigexplainangle) | `\TrigExplainAngle{a \| v \| r \| vf}[style=textbook \| compact]` | Lời giải thu gọn góc, cung liên kết, từ 1 tỉ số & kiểm chứng đẳng thức. |
| | [`\TrigExplainExtrema`](#cmd-trigexplainextrema) | `\TrigExplainExtrema{ex \| m}[style=textbook \| compact]` | Lời giải tự luận tìm GTLN–GTNN & bài toán thực tế GDPT 2018. |
| | [`\TrigPrintSignTable`](#cmd-trigprintsigntable) | `\TrigPrintSignTable{W}[range={0, 2*pi}, show-extrema=true]` | Bảng biến thiên / xét dấu hàm lượng giác trên 1 chu kỳ hoặc $[a, b]$. |
| | [`\TrigBuildTrueFalse`](#cmd-trigbuildtruefalse) | `\TrigBuildTrueFalse{src}[domain=dom, seed=0, into=tf]` | Sinh 4 mệnh đề Đúng/Sai THPT 2025+ (`NB`, `TH`, `VD`, `VDC`) có kiểm chứng. |
| | [`\TrigPrintTrueFalseItems`](#cmd-trigprinttruefalseitems) | `\TrigPrintTrueFalseItems{tf}[mode=student \| key \| solution]` | In 4 ý a)–d) cho bản đề học sinh, bảng đáp án hoặc bản lời giải giáo viên. |
| | [`\TrigFormatShortAnswer`](#cmd-trigformatshortanswer) | `\TrigFormatShortAnswer{id.prop}[decimals=auto, decimal-mark=comma]` | Chuẩn hóa đáp án số vào tối đa 4 ô ký tự (kiểm tra chặt tràn ô). |
| **7. Đồ họa** | [`\TrigTikzSet`](#cmd-trigtikzset) | `\TrigTikzSet[theme=sgk-vietnam, bg=..., radius=2.5cm]` | Cấu hình Theme & ghi đè Tầng 2 theo nhóm TeX cục bộ. |
| **TikZ** | [`\TrigTikzDefineStyle`](#cmd-trigtikzdefinestyle) | `\TrigTikzDefineStyle{Name}[preset=exam-bw, bg=..., ...]` | Đăng ký kiểu vẽ cá nhân toàn tài liệu (hỗ trợ `bg=`, `dark-theme=`, viết tay). |
| *(11 lệnh)* | [`\TrigTikzUnitCircle`](#cmd-trigtikzunitcircle) | `\TrigTikzUnitCircle{id}[show-projections=true, connect-polygon=true]` | Đường tròn lượng giác trọn gói (góc, nghiệm, ĐKXĐ $\times$, BPT, Beamer). |
| | [`\TrigTikzBaseCircle`](#cmd-trigtikzbasecircle) | `\TrigTikzBaseCircle[radius=2.5cm, axes=true, tangent-axes=none]` | Lớp nền đường tròn đơn vị, gốc $O$, $A(1;0)$, trục $\cos/\sin$ & $\tan/\cot$. |
| | [`\TrigTikzDirectedArc`](#cmd-trigtikzdirectedarc) | `\TrigTikzDirectedArc[start=0, end={13*pi/6}, spiral=auto]` | Cung lượng giác mũi tên định hướng & đường xoắn ốc cho góc $> 2\pi$. |
| | [`\TrigTikzPlotPoints`](#cmd-trigtikzplotpoints) | `\TrigTikzPlotPoints{sol}[show-excluded=true, label-angles=auto]` | Lớp điểm ngọn nhận (chấm đặc) & loại ($\times$) kèm nhãn chống va chạm. |
| | [`\TrigTikzAxisLine`](#cmd-trigtikzaxisline) | `\TrigTikzAxisLine[func=sin \| cos \| tan \| cot, value=1/2]` | Đường cắt $y=m$, $x=m$ hoặc tia cắt trục tiếp tuyến $\tan/\cot$. |
| | [`\TrigTikzDrawWave`](#cmd-trigtikzdrawwave) | `\TrigTikzDrawWave{W}[range={-pi, 2*pi}, intersect=sqrt(2)]` | Đồ thị sóng chia vạch phân số $\pi$, tiệm cận $\tan/\cot$ & đường cắt $y=m$. |
| | [`\TrigTikzDrawTriangle`](#cmd-trigtikzdrawtriangle) | `\TrigTikzDrawTriangle{T}[show-angles=true, show-circumcircle=false]` | Hình tam giác hệ thức lượng kèm góc vuông, cung góc, đường cao, ngoại tiếp. |
| | [`\TrigTikzDrawModel`](#cmd-trigtikzdrawmodel) | `\TrigTikzDrawModel{m}[width=8cm, show-annotations=true]` | Sơ đồ trực quan bài toán thực tế (Vòng quay Ferris, Tháp 2 góc nâng...). |
| | [`\TrigTikzExportCoords`](#cmd-trigtikzexportcoords) | `\TrigTikzExportCoords{id}[prefix=m]` | Xuất tọa độ điểm ngọn / đỉnh tam giác sang `\coordinate` TikZ thuần. |

---

<a id="phan-2"></a>
## Phần 2. Từ điển API Người dùng Toàn diện (7 Nhóm chức năng)

<a id="nhom-1"></a>
### 2.1. Nhóm 1 — Góc Lượng giác, Giá trị Căn thức, Biến đổi & Kiểm chứng Đẳng thức (6 lệnh)

<a id="cmd-trigangle"></a>
#### 1. `\TrigAngle` — Phân tích Góc / Cung Lượng giác
* **Cú pháp:** `\TrigAngle{<id>}[ angle = {-7*pi/6}, unit = auto | rad | deg, principal-range = symmetric | positive ]`
* **Chức năng:** Chuẩn hóa góc về $(-\pi, \pi]$ (`symmetric`, chuẩn SGK) và $[0, 2\pi)$ (`positive`), tính số vòng quay, góc phần tư (`I`..`IV` hoặc `Ox`/`Oy`), tọa độ $M(\cos\alpha; \sin\alpha)$ và 4 GTLG căn thức chính xác cho mọi bội của $\frac{\pi}{12}$.

<a id="cmd-trigfromvalue"></a>
#### 2. `\TrigFromValue` — Tính GTLG từ 1 Tỉ số & Góc phần tư / Khoảng
* **Cú pháp:** `\TrigFromValue{<id>}[ given = {sin = 3/5}, quadrant = 2 | range = {(pi/2, pi)}, var = a, eval = {sin(2*a)} ]`
* **Chức năng:** Từ 1 trong 4 tỉ số (`sin`, `cos`, `tan`, `cot`) và miền xác định dấu, tính chính xác 3 tỉ số còn lại trên `Radical` và đánh giá biểu thức `eval=` (hỗ trợ góc nhân đôi, góc cộng/trừ $\frac{\pi}{6}, \frac{\pi}{4}, \frac{\pi}{3}$, phân thức đẳng cấp).

<a id="cmd-trigreduce"></a>
#### 3. `\TrigReduce` — Rút gọn Biểu thức Cung Liên Kết
* **Cú pháp:** `\TrigReduce{<id>}[ expr = { sin(pi/2 + x) + cos(pi - x) - tan(3*pi - x) }, var = x ]`

<a id="cmd-trigconvert"></a>
#### 4. `\TrigConvert` — Quy đổi Độ $\leftrightarrow$ Radian $\pi$ $\leftrightarrow$ Độ–Phút–Giây (DMS)
* **Cú pháp:** `\TrigConvert[ angle = {150deg}, to = rad | deg | dms, print = true ]` *(hoặc `\TrigConvert{<id>}[...]`)*

<a id="cmd-trigidentity"></a>
#### 5. `\TrigIdentity` — Công thức Biến đổi Lượng giác & Thu gọn Điều hòa
* **Cú pháp:** `\TrigIdentity{<id>}[ op = harmonic | product-to-sum | sum-to-product | addition | double-angle | power-reduce, expr = {...}, target = sin | cos ]`

<a id="cmd-trigverify"></a>
#### 6. `\TrigVerify` — Kiểm chứng Đẳng thức Lượng giác & Đẳng thức Tam giác
* **Mục đích:** Xác minh hai biểu thức lượng giác có đồng nhất trên miền xác định hay không (cả trên tổng quát $\mathbb{R}$ lẫn dưới ràng buộc góc tam giác $A + B + C = \pi$), xuất danh sách ĐKXĐ và tự động tìm **góc phản ví dụ** cụ thể nếu hai vế không bằng nhau!
* **Cú pháp chuẩn:**
  ```latex
  \TrigVerify{vf1}[ lhs = { sin(2*x)/(1 + cos(2*x)) }, rhs = { tan(x) }, var = x ]
  \TrigVerify{vf2}[ context = triangle, lhs = { sin(A) + sin(B) + sin(C) },
                    rhs = { 4*cos(A/2)*cos(B/2)*cos(C/2) } ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `lhs`, `rhs`, `var` (`x`), `context` (`general` | `triangle` với $A, B, C > 0, A+B+C=\pi$).

---

<a id="nhom-2"></a>
### 2.2. Nhóm 2 — Hệ thức Lượng Tam giác, Hàm Sóng, GTLN–GTNN & Mô hình Thực tế (4 lệnh)

<a id="cmd-trigtriangle"></a>
#### 1. `\TrigTriangle` — Giải Tam giác (Lớp 9–10)
* **Cú pháp:** `\TrigTriangle{<id>}[ a=..., b=8, c=5, A=60deg, right-at=..., branch = acute | obtuse, vertices = {A,B,C} ]`
* **Chức năng:** Giải trọn vẹn CCC, CGC, GCG, SSA (2 nhánh `acute`/`obtuse`) và tam giác vuông (`right-at=`); tính chính xác $a, b, c, \widehat{A}, \widehat{B}, \widehat{C}, p, S, R, r, h_a, h_b, h_c, m_a, m_b, m_c$ trên `Radical` và `l3fp`.

<a id="cmd-trigwave"></a>
#### 2. `\TrigWave` — Khảo sát Hàm số Lượng giác $y = A\operatorname{trig}(\omega x + \varphi) + d$
* **Cú pháp:** `\TrigWave{<id>}[ expr = { 2*sin(2*x - pi/3) + 1 }, var = x ]`
* **Chức năng:** Tính biên độ $|A|$, chu kỳ cơ sở $T$, TXĐ (tiệm cận đứng cho $\tan/\cot$), TGT, tính chẵn/lẻ, khoảng đồng biến/nghịch biến trên 1 chu kỳ và các điểm cực đại/cực tiểu.

<a id="cmd-trigextrema"></a>
#### 3. `\TrigExtrema` — Tìm Giá trị Lớn nhất – Giá trị Nhỏ nhất (GTLN / GTNN) Hàm Lượng giác
* **Mục đích:** Giải chính xác GTLN ($M$) và GTNN ($m$) kèm họ điểm đạt cực trị cho 4 lớp hàm lượng giác kinh điển nhất trong chương trình Toán 11 & luyện thi Đại học:
  1. Dạng bậc nhất: $y = a\sin u + b\cos u + c$ ($\max/\min = c \pm \sqrt{a^2+b^2}$).
  2. Dạng bậc hai theo 1 GTLG: $y = a\sin^2 x + b\sin x + c$ (hoặc $\cos x$, dùng bảng biến thiên parabol trên $[-1, 1]$ hoặc trên tập giá trị của đoạn $[a,b]$).
  3. **Dạng phân thức:** $y = \frac{a\sin x + b\cos x + c}{d\sin x + e\cos x + f}$ (với mẫu không triệt tiêu: quy về bất phương trình $(a - yd)^2 + (b - ye)^2 \ge (yf - c)^2$ giải chính xác bằng `Radical`!).
  4. Dạng đối xứng theo $t = \sin x \pm \cos x \in [-\sqrt{2}, \sqrt{2}]$.
* **Cú pháp chuẩn:**
  ```latex
  \TrigExtrema{ex1}[ expr = { (sin(x) + 2*cos(x) + 1)/(sin(x) + cos(x) + 2) }, var = x ]
  \TrigExtrema{ex2}[ expr = { 2*sin(x)^2 - 2*sin(x) + 3 }, domain = {[0, pi/3]} ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `expr`, `var` (`x`), `domain` (`R` hoặc khoảng/đoạn `{[a, b]}`).

<a id="cmd-trigmodel"></a>
#### 4. `\TrigModel` — Bài toán Thực tế Lượng giác Chuẩn GDPT 2018
* **Mục đích:** Tự động hóa giải và dựng sơ đồ cho 3 mô hình ứng dụng thực tế trọng tâm trong cả 3 bộ SGK mới:
  1. `type = ferris-wheel`: Vòng quay Mặt Trời bán kính $R$, tâm cao $h_c$, chu kỳ quay $T$, pha ban đầu $\varphi_0$ $\to$ lập phương trình độ cao $h(t)$, tìm $h(t_0)$, và tìm các thời điểm đạt độ cao `target-height`.
  2. `type = tower-height`: Đo chiều cao tháp/núi không tới được chân bằng 2 góc nâng $\alpha, \beta$ tại hai điểm $A, B$ thẳng hàng cách nhau `base-dist` $= d$ (tính chính xác $h = \frac{d}{\cot\alpha - \cot\beta}$ kèm khoảng cách từ chân tháp).
  3. `type = harmonic`: Dao động điều hòa / Thủy triều $y(t) = A\cos(\omega t + \varphi) + d$ $\to$ tìm thời điểm đạt mực nước cực đại/cực tiểu hoặc vượt ngưỡng `target-val` trong 1 ngày $[0; 24]$.
* **Cú pháp chuẩn:**
  ```latex
  \TrigModel{Thap}[ type = tower-height, base-dist = 50, angle1 = 30deg, angle2 = 45deg, eye-height = 1.6 ]
  \TrigModel{VongQuay}[ type = ferris-wheel, radius = 25, center-height = 28, period = 120, target-height = 40.5 ]
  ```

---

<a id="nhom-3"></a>
### 2.3. Nhóm 3 — Giải Phương trình, Tham số $m$, Bất phương trình & Họ nghiệm (4 lệnh)

<a id="cmd-trigsolveeq"></a>
#### 1. `\TrigSolveEq` — Giải Phương trình Lượng giác Đa dạng (Lớp 11)
* **Cú pháp:** `\TrigSolveEq{<id>}[ expr = {<equation>}, var = x, k-symbol = k, unit = rad | deg, auto-domain = true ]`
* **Các dạng hỗ trợ:** Cơ bản (`sin/cos/tan/cot(u)=m`, `sin(u)=sin(v)`...), bậc nhất $a\sin u + b\cos u = c$, bậc hai $a t^2 + b t + c = 0$, đẳng cấp bậc hai $a\sin^2 u + b\sin u\cos u + c\cos^2 u = d$, đối xứng $\sin u \pm \cos u$, phương trình tích $(f_1)(f_2) = 0$. Tự động phát hiện và loại ĐKXĐ mẫu số của $\tan u, \cot u$ khi `auto-domain=true`.

<a id="cmd-trigparameq"></a>
#### 2. `\TrigParamEq` — Giải Phương trình Lượng giác chứa Tham số $m$
* **Mục đích:** Giải chính xác tập giá trị của tham số $m$ (kế thừa chuẩn biểu diễn khoảng đóng/mở từ `Rat`/`Radical`) thỏa mãn yêu cầu: có nghiệm (`has-solution`), vô nghiệm (`no-solution`), hoặc **có đúng $k$ nghiệm trên đoạn/khoảng $[a, b]$** (`roots-count = k` — phân tích dựa trên bảng biến thiên số lần cắt của $t = \sin u$ / $\cos u$ trên $[a, b]$!).
* **Cú pháp chuẩn:**
  ```latex
  \TrigParamEq{pm1}[
    expr     = { sin(x) + sqrt(3)*cos(x) = m },
    param    = m,
    cond     = { has-solution } | { roots-count = 2 },
    interval = {[0, 2*pi]}
  ]
  ```
* **Bảng Tham số (`l3keys`):** `id`, `expr` (hỗ trợ `sin/cos(u)=m`, `a*sin(u)+b*cos(u)=m`, bậc hai theo $\sin/\cos$ với hệ số tự do tuyến tính theo `m`), `param` (`m`), `cond` (`has-solution` | `no-solution` | `roots-count = k` | `roots-count >= k`), `interval` (mặc định `R`).

<a id="cmd-trigsolveineq"></a>
#### 3. `\TrigSolveIneq` — Giải Bất phương trình Lượng giác Cơ bản
* **Cú pháp:** `\TrigSolveIneq{<id>}[ expr = { sin(x) > 1/2 }, var = x, k-symbol = k, unit = rad | deg ]`

<a id="cmd-trigrootset"></a>
#### 4. `\TrigRootSet` — Khai báo Trực tiếp Tập Họ Nghiệm
* **Cú pháp:** `\TrigRootSet{<id>}[ families = { pi/6 + k*pi, 5*pi/6 + k*pi }, var = x, k-symbol = k ]`

---

<a id="nhom-4"></a>
### 2.4. Nhóm 4 — Đại số Họ nghiệm trên Đường tròn $\mathbb{R}/2\pi\mathbb{Z}$ (3 lệnh)

<a id="cmd-trigcombineroots"></a>
<a id="cmd-trigexcluderoots"></a>
<a id="cmd-trigfilterdomain"></a>
* **`\TrigCombineRoots{<new-id>}[ source = {eq1, eq2} | families = {...}, var = x, k-symbol = k, prefer-pm = true ]`**: Chiếu lên chu kỳ chung $\text{LCM}(2\pi, T_i)$, phát hiện tính cách đều/đối xứng để gộp thành số họ nghiệm tối thiểu nhất.
* **`\TrigExcludeRoots{<src-id>}[ exclude = {cos(x) = 0, pi/2 + k*pi}, into = <dst-id>, prefer-pm = true ]`**: Loại ĐKXĐ bằng số học `RatPi` chính xác, giữ nguyên tọa độ điểm `excluded` để vẽ dấu $\times$.
* **`\TrigFilterDomain{<src-id>}[ interval = {[0, 2*pi]}, into = <dom-id> ]`**: Xử lý cả 4 loại biên đóng/mở `[a,b]`, `(a,b)`, `[a,b)`, `(a,b]`; đếm số nghiệm, liệt kê tăng dần, tìm min/max, nghiệm dương nhỏ nhất và tính tổng các nghiệm chính xác dạng $\frac{p}{q}\pi$.

---

<a id="nhom-5"></a>
### 2.5. Nhóm 5 — Hệ thống Truy xuất Dot-Notation & Lược đồ Thuộc tính (3 lệnh)

<a id="cmd-trigval"></a>
<a id="cmd-trigprint"></a>
<a id="cmd-trigget"></a>
* **`\TrigVal{id.prop}`** *(hoặc `\TrigVal[id=id.prop]`)*: Đọc thô $O(1)$ mở rộng hoàn toàn (không tự làm ấm Lazy Cache; trả `na` nếu thiếu).
* **`\TrigPrint{id.prop}[ fmt = auto | exact | dec | rad | deg | dms | raw, decimals = 4, decimal-mark = comma | dot ]`**: Tự làm ấm Lazy Cache và in định dạng chuẩn SGK.
* **`\TrigGet{id.prop}[ into = \macro ]`**: Tự làm ấm Lazy Cache và gán cục bộ vào macro đích (bảo vệ 15 macro hệ thống).

#### Bảng Tra Cứu Toàn Diện Thuộc Tính (`Property Schema`, `schema_version = 3`)

| Đối tượng (`kind`) | Thuộc tính Dot-Notation (`<id>.<property>`) | Ý nghĩa giá trị trả về |
| :--- | :--- | :--- |
| **`angle`** | `rad`, `deg`, `dms`, `principal_rad`, `principal_pos`, `quadrant`, `x`, `y`, `sin`, `cos`, `tan`, `cot`, `turns` | Góc gốc, góc chính, góc phần tư, tọa độ điểm ngọn, 4 GTLG căn thức & số vòng quay. |
| **`from-value`** | `sin`, `cos`, `tan`, `cot`, `quadrant`, `eval_value` | Bộ 4 GTLG chính xác từ 1 tỉ số & giá trị biểu thức `eval=`. |
| **`reduce` / `identity` / `verify`** | `source`, `result`, `amplitude`, `phase`, `holds`, `domain_cond`, `counterexample` | Kết quả rút gọn/điều hòa, tính đúng của đẳng thức và góc phản ví dụ nếu sai. |
| **`triangle`** | `a`, `b`, `c`, `A`, `B`, `C`, `perimeter`, `semiperimeter`, `area`, `R`, `r`, `ha`, `hb`, `hc`, `ma`, `mb`, `mc`, `is_right`, `type` | Toàn bộ cạnh, góc, diện tích, bán kính ngoại/nội tiếp, đường cao, trung tuyến. |
| **`wave`** | `func`, `amplitude`, `omega`, `phase`, `shift`, `period`, `y_min`, `y_max`, `parity`, `asymptotes` | Tham số sóng, chu kỳ cơ sở $T$, TGT, tính chẵn/lẻ & họ tiệm cận đứng. |
| **`extrema`** | `max`, `min`, `max_at`, `min_at`, `max_at_first`, `min_at_first`, `range_tex` | GTLN, GTNN (dạng `Radical`), họ điểm đạt cực trị & đoạn tập giá trị $[m; M]$. |
| **`model`** | `type`, `formula`, `height`, `distance`, `target_times`, `first_time`, `max_val`, `min_val` | Công thức mô hình thực tế, chiều cao tháp hoặc các thời điểm đạt ngưỡng. |
| **`equation` / `roots`** | `var`, `family_count`, `family.<i>`, `point_count`, `accepted_count`, `excluded_count`, `point.<i>.angle/status`, `excluded_angles` | Số họ nghiệm, từng họ nghiệm, điểm ngọn nhận & loại trên $[0, 2\pi)$. |
| **`param-eq`** | `param`, `m_set_tex`, `integer_count`, `integers`, `integer_sum` | Tập giá trị tham số $m$ (chuẩn khoảng đóng/mở) cùng số lượng/tổng giá trị nguyên $m$. |
| **`inequality` / `domain-roots`** | `arc_count`, `arcs_principal`, `general_solution`, `interval`, `count`, `roots`, `min`, `max`, `min_positive`, `sum`, `sum_pi_coeff` | Cung nghiệm BPT, số lượng/danh sách/tổng nghiệm trên đoạn $[a,b]$. |
| **`true-false`** | `source_id`, `domain_id`, `seed`, `item_count`, `item.<i>.level/template/answer` | Bộ 4 mệnh đề Đúng/Sai THPT 2025+ ($i = 1, \dots, 4$). |

---

<a id="nhom-6"></a>
### 2.6. Nhóm 6 — Trình bày Sư phạm SGK, Bảng Biến thiên & Khảo thí THPT 2025+ (11 lệnh)

<a id="cmd-trigprintvaluetable"></a>
<a id="cmd-trigprinttrianglereport"></a>
<a id="cmd-trigprintsolutions"></a>
<a id="cmd-trigexplaineq"></a>
<a id="cmd-trigprintdomainroots"></a>
<a id="cmd-trigexplainangle"></a>
<a id="cmd-trigexplainextrema"></a>
<a id="cmd-trigprintsigntable"></a>
<a id="cmd-trigbuildtruefalse"></a>
<a id="cmd-trigprinttruefalseitems"></a>
<a id="cmd-trigformatshortanswer"></a>
* **Bảng & Lời giải Chuẩn SGK (8 lệnh):**
  1. `\TrigPrintValueTable[ angles = {...}, funcs = {sin,cos,tan,cot}, show-deg = true, show-rad = true ]` — tự điền `||` tại điểm kỳ dị.
  2. `\TrigPrintTriangleReport{<tri-id>}[ show-steps = true, show-table = true, fmt = exact | dec ]`.
  3. `\TrigPrintSolutions{<sol-id>}[ style = cases | set, k-symbol = k ]` — tự dùng ngoặc vuông `[` khi có $\ge 2$ họ nghiệm.
  4. `\TrigExplainEq{<sol | pm-id>}[ domain = <dom-id>, style = textbook | compact, show-excluded = true ]`.
  5. `\TrigPrintDomainRoots{<dom-id>}[ show-k-ineq = true, show-sum = true, sep = semicolon | comma ]`.
  6. `\TrigExplainAngle{<a | v | r | vf-id>}[ style = textbook | compact ]`.
  7. `\TrigExplainExtrema{<ex | m-id>}[ style = textbook | compact ]` — trình bày rõ phép đặt ẩn phụ / điều kiện $A^2 + B^2 \ge C^2$ (phân thức) hoặc lời giải thực tế Ferris/tháp.
  8. `\TrigPrintSignTable{<wave-id>}[ range = {0, 2*pi}, show-extrema = true, show-asymptotes = true ]` — dựng bảng biến thiên ($x$, mũi tên tăng/giảm, giá trị cực đại/cực tiểu, vạch đôi `||` tại tiệm cận đứng của $\tan/\cot$).
* **Khảo thí THPT 2025+ (3 lệnh):**
  9. `\TrigBuildTrueFalse{<src-id>}[ domain = <dom-id>, seed = 0, into = <tf-id> ]` — 4 mức `NB`–`TH`–`VD`–`VDC`, kiểm chứng $100\%$ trên `RatPi`/`Radical`.
  10. `\TrigPrintTrueFalseItems{<tf-id>}[ mode = student | key | solution, layout = 1col | 2col, show-levels = false ]`.
  11. `\TrigFormatShortAnswer{<id>.<prop>}[ decimals = auto | 0..3, decimal-mark = comma | dot, into = \macro ]` — làm tròn nửa ra xa $0$ trên `BigInt`, chặn chặt $> 4$ ô ký tự.

---

<a id="nhom-7"></a>
### 2.7. Nhóm 7 — Động cơ Đồ họa TikZ Chuẩn Z-Order 5 Lớp & Theme 3 Tầng (11 lệnh)

Driver `fasttrig-tikz-driver` tuân thủ **4 bảo chứng thẩm mỹ xuất bản**:
1. **Z-Order 5 Lớp Bất biến:** `Lớp 1 (Canvas/Fill/Miền BPT)` $\to$ `Lớp 2 (Lưới, Trục & Đường gióng)` $\to$ `Lớp 3 (Đường tròn / Đồ thị sóng / Đa giác nội tiếp / Đường cắt)` $\to$ `Lớp 4 (Điểm ngọn nhận ●, điểm loại × & cung mũi tên)` $\to$ `Lớp 5 (Nhãn góc, Giá trị căn thức & Chú thích có Halo trùng bg)`. Tuyệt đối không còn nét vẽ cắt nát chữ số!
2. **Thuật toán Né Nhãn Thông minh (Angular Repulsion):** Nếu 2 điểm ngọn trên đường tròn cách nhau $< 15^\circ$, tự động đẩy lệch góc đặt nhãn về 2 phía kèm vạch dẫn mảnh (`leader`); nhãn đường cắt $y=m$ đặt ở khoảng trống ngoài đường tròn.
3. **Theme Engine 3 Tầng Có `bg=` & `dark-theme=`:** Đủ 5 preset (`sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`) + 11 màu RGB; theme con ghi đè tự do `bg=` và hỗ trợ nét vẽ tay `handwriting-sketch`.
4. **Cố định Khung hình Beamer:** `step = beamer` đặt sẵn `\useasboundingbox` kèm đệm đáy an toàn và tự hạ cấp mượt về bước cuối khi biên dịch trên lớp `article`.

<a id="cmd-trigtikzset"></a>
<a id="cmd-trigtikzdefinestyle"></a>
<a id="cmd-trigtikzunitcircle"></a>
<a id="cmd-trigtikzbasecircle"></a>
<a id="cmd-trigtikzdirectedarc"></a>
<a id="cmd-trigtikzplotpoints"></a>
<a id="cmd-trigtikzaxisline"></a>
<a id="cmd-trigtikzdrawwave"></a>
<a id="cmd-trigtikzdrawtriangle"></a>
<a id="cmd-trigtikzdrawmodel"></a>
<a id="cmd-trigtikzexportcoords"></a>
* **Cấu hình Theme (2 lệnh):** `\TrigTikzSet[ theme=..., bg=..., radius=2.5cm, ... ]`, `\TrigTikzDefineStyle{<name>}[ preset=..., bg=..., dark-theme=..., ... ]`.
* **Đường tròn Lượng giác & Lớp ghép rời (5 lệnh):**
  * `\TrigTikzUnitCircle{<id>}[ radius=2.5cm, axes=true, axis-labels={\cos x,\sin x}, quadrants=false, tangent-axes=none|tan|cot|both, show-special-ticks=false, show-projections=false, label-angles=auto|rad|deg|none, show-excluded=true, connect-polygon=false, show-arc=auto, step=all|beamer|<k>, theme=..., context=auto ]`
  * `\TrigTikzBaseCircle[...]`, `\TrigTikzDirectedArc[ start=0, end={13*pi/6}, spiral=auto, ... ]`, `\TrigTikzPlotPoints{<sol>}[...]`, `\TrigTikzAxisLine[ func=sin|cos|tan|cot, value=1/2, ... ]`.
* **Sóng, Tam giác, Mô hình Thực tế & Tọa độ (4 lệnh):**
  * `\TrigTikzDrawWave{<wave-id>}[ range={-pi, 2*pi}, x-tick=pi/2, width=9cm, height=4.5cm, intersect=..., shade-ineq=..., show-roots=true, show-asymptotes=true, theme=... ]`
  * `\TrigTikzDrawTriangle{<tri-id>}[ width=6cm, show-sides=true, show-angles=true, show-altitude=none|A|B|C, show-circumcircle=false, theme=... ]`
  * **`\TrigTikzDrawModel{<model-id>}[ width=8cm, show-annotations=true, show-target=true, theme=... ]`**: Tự vẽ hình minh họa thực tế cực đẹp cho **Bánh xe Ferris** (vòng tròn, trụ đỡ, cabin tại vị trí cực trị & vị trí $h_0$) hoặc **Đo chiều cao tháp** (tháp, mặt đất, 2 vị trí quan sát $A, B$ kèm 2 cung góc nâng $\alpha, \beta$ và đoạn đáy $d$)!
  * `\TrigTikzExportCoords{<id>}[ prefix=m ]`.

---

<a id="phan-3"></a>
## Phần 3. Bộ 5 Kịch bản Thực chiến Hoàn chỉnh (Có Bảng Đối chiếu Chuẩn)

<a id="mwe-1"></a>
### 3.1. Kịch bản 1 — Phương trình có ĐKXĐ, Hợp/Loại nghiệm, Tổng nghiệm & Khảo thí 2025+

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fasttrig}
\begin{document}
\section*{Bài toán 1: Giải $\dfrac{\cos 3x}{\cos x} = 0$ & Đếm nghiệm trên $[0; 2\pi]$}

\TrigSolveEq{tuSo}[expr={cos(3*x) = 0}, var=x]
\TrigExcludeRoots{tuSo}[exclude={cos(x) = 0}, into=nghiemCuoi]
\TrigFilterDomain{nghiemCuoi}[interval={[0, 2*pi]}, into=nghiemDoan]

\TrigTikzUnitCircle{nghiemCuoi}[
  theme=modern-color, radius=2.6cm,
  show-excluded=true, show-projections=true, connect-polygon=true
]
\TrigExplainEq{nghiemCuoi}[domain=nghiemDoan, style=textbook]
\TrigPrintDomainRoots{nghiemDoan}[show-k-ineq=true, show-sum=true]

\TrigBuildTrueFalse{nghiemCuoi}[domain=nghiemDoan, seed=3, into=tf1]
\TrigPrintTrueFalseItems{tf1}[mode=student, layout=2col]
\TrigPrintTrueFalseItems{tf1}[mode=solution, show-levels=true]
Số nghiệm trên $[0; 2\pi]$ (Phần III): \fbox{\textbf{\TrigFormatShortAnswer{nghiemDoan.count}}}.
\end{document}
```
**Đối chiếu chuẩn:** Tử số $x = \frac{\pi}{6} + k\frac{\pi}{3}$ ($6$ điểm); loại $\frac{\pi}{2}, \frac{3\pi}{2}$ ($\times$ đỏ); họ cuối $x = \pm\frac{\pi}{6} + k\pi$; trên $[0; 2\pi]$ có **$4$ nghiệm** $\left\{\frac{\pi}{6}; \frac{5\pi}{6}; \frac{7\pi}{6}; \frac{11\pi}{6}\right\}$, tổng $= 4\pi$.

---

<a id="mwe-2"></a>
### 3.2. Kịch bản 2 — Phương trình chứa Tham số $m$, Bất phương trình & Đồ thị sóng $\pi$-ticks

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fasttrig}
\begin{document}
\section*{Bài toán 2: Tham số $m$, Đồ thị Sóng $\pi$-ticks & Bất phương trình}

\TrigParamEq{pm1}[expr={sin(x) + sqrt(3)*cos(x) = m}, param=m, cond={has-solution}]
\TrigWave{W1}[expr={2*sin(x + pi/3)}]
\TrigPrintSignTable{W1}[range={-pi, pi}, show-extrema=true]
\TrigExplainEq{pm1}[style=textbook]

\TrigTikzDrawWave{W1}[
  theme=sgk-vietnam, range={-pi, pi}, x-tick=pi/2,
  width=9.5cm, height=4.2cm, intersect=sqrt(2), show-roots=true
]
\TrigSolveIneq{iq1}[expr={sin(x) > 1/2}, var=x]
\TrigTikzUnitCircle{iq1}[theme=exam-bw, show-arc=true, show-projections=true]
\end{document}
```
**Đối chiếu chuẩn:** `pm1`: có nghiệm $\iff m \in [-2; 2]$ ($5$ giá trị nguyên $\{-2,-1,0,1,2\}$) $\cdot$ Cắt $y = \sqrt{2}$ trên $[-\pi, \pi]$ tại $x \in \left\{-\frac{\pi}{12}; \frac{5\pi}{12}\right\}$ $\cdot$ $\sin x > \frac{1}{2} \iff x \in \left(\frac{\pi}{6}; \frac{5\pi}{6}\right)$ trên $[0, 2\pi)$.

---

<a id="mwe-3"></a>
### 3.3. Kịch bản 3 — Tìm GTLN–GTNN Hàm Phân thức Lượng giác & Kiểm chứng Đẳng thức

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fasttrig}
\begin{document}
\section*{Bài toán 3: GTLN–GTNN Hàm Phân thức & Kiểm chứng Đẳng thức}

\TrigExtrema{exP}[expr={(sin(x) + 2*cos(x) + 1)/(sin(x) + cos(x) + 2)}, var=x]
\TrigExplainExtrema{exP}[style=textbook]
GTLN $M = \TrigPrint{exP.max}$, GTNN $m = \TrigPrint{exP.min}$.

\TrigVerify{vfTri}[
  context = triangle,
  lhs     = { sin(A) + sin(B) + sin(C) },
  rhs     = { 4*cos(A/2)*cos(B/2)*cos(C/2) }
]
Đẳng thức trong tam giác đúng? \TrigPrint{vfTri.holds}.
\end{document}
```
**Đối chiếu chuẩn:** $y = \frac{\sin x + 2\cos x + 1}{\sin x + \cos x + 2} \iff (y-1)\sin x + (y-2)\cos x = 1 - 2y \implies (y-1)^2 + (y-2)^2 \ge (1-2y)^2 \iff 2y^2 + 2y - 4 \le 0 \iff -2 \le y \le 1$ ($M = 1, m = -2$) $\cdot$ `vfTri.holds = true`.

---

<a id="mwe-4"></a>
### 3.4. Kịch bản 4 — Hệ thức lượng Tam giác (Lớp 10) & Đo chiều cao Tháp 2 Góc nâng

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fasttrig}
\begin{document}
\section*{Bài toán 4: Hệ thức lượng Tam giác & Ứng dụng Đo đạc Thực tế}

\TrigTriangle{TamGiac}[b=8, c=5, A=60deg]
\TrigTikzDrawTriangle{TamGiac}[width=6.2cm, show-altitude=A, show-circumcircle=true]
\TrigPrintTriangleReport{TamGiac}[show-steps=true, fmt=exact]

\TrigModel{Thap}[type=tower-height, base-dist=50, angle1=30deg, angle2=45deg, eye-height=0]
\TrigTikzDrawModel{Thap}[width=7.8cm, theme=modern-color, show-annotations=true]
\TrigExplainExtrema{Thap}[style=textbook]
Chiều cao tháp chính xác: $h = \TrigPrint{Thap.height}\text{ m}$ ($\approx \TrigPrint[fmt=dec, decimals=1]{Thap.height}\text{ m}$).
\end{document}
```
**Đối chiếu chuẩn:** Tam giác: $a = 7, S = 10\sqrt{3}, R = \frac{7\sqrt{3}}{3}, r = \sqrt{3}, h_a = \frac{20\sqrt{3}}{7}, m_a = \frac{\sqrt{129}}{2}$ $\cdot$ Tháp: $h = \frac{50}{\sqrt{3} - 1} = 25(\sqrt{3} + 1) \approx 68{,}3\text{ m}$.

---

<a id="mwe-5"></a>
### 3.5. Kịch bản 5 — Bài toán Thực tế Vòng quay Ferris (GDPT 2018) & Bảng GTLG

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fasttrig}
\begin{document}
\section*{Bài toán 5: Vòng quay Mặt Trời (Toán 11 GDPT 2018)}

\TrigModel{Ferris}[
  type = ferris-wheel, radius = 25, center-height = 28,
  period = 120, start-pos = bottom, target-height = 40.5
]
\TrigTikzDrawModel{Ferris}[width=6.8cm, theme=sgk-vietnam, show-target=true]
\TrigExplainExtrema{Ferris}[style=textbook]
Thời điểm đầu tiên cabin đạt độ cao $40{,}5\text{ m}$:
$t_1 = \TrigPrint{Ferris.first_time}\text{ giây}$ (Phần III: \fbox{\textbf{\TrigFormatShortAnswer{Ferris.first_time}}}).

\TrigPrintValueTable[angles={0, pi/6, pi/4, pi/3, pi/2, pi}, funcs={sin,cos,tan,cot}, show-deg=true]
\end{document}
```
**Đối chiếu chuẩn:** $h(t) = 28 - 25\cos\left(\frac{\pi}{60}t\right)$; $h(t) = 40{,}5 \iff \cos\left(\frac{\pi}{60}t\right) = -\frac{1}{2} \implies t_1 = 40\text{ giây}$ (vừa khít 2 ô Phần III!).

---

<a id="phan-4"></a>
## Phần 4. Đặc tả Kiến trúc & Triển khai Lõi (Dành cho Maintainer)

<a id="muc-4-1"></a>
### 4.1. Kiến trúc 7 lớp (7-Layer DAG) & Động cơ Số học `RatPi` / `Radical`

| Tầng | Trách nhiệm cốt lõi | Phụ thuộc |
| :--- | :--- | :--- |
| **L0 · Kernel** | `BigInt` ($10^4$), `Rat` (`p/q`), `RatPi` ($\frac{p}{q}\pi + \delta$), `Radical` ($\frac{a + b\sqrt{c} + d\sqrt{e}}{f}$ cho bội $\frac{\pi}{12}$), $\gcd/\text{lcm}$ chu kỳ, PRNG, 20 `l3msg` | TeX, `expl3` |
| **L1 · Parser** | Dual-entry `l3keys` dispatcher, parser góc (`rad`/`deg`/`dms`), PT/BPT lượng giác, họ nghiệm, khoảng biên đóng/mở | L0 |
| **L2 · Object Store** | Sổ đăng ký ID toàn cục (`l3prop`), Atomic Commit (`Fail-Before-Commit`), `internal_uid`, bộ đệm Lazy Cache | L0 |
| **L3 · Data Services** | Bảng căn thức chính xác bội $\frac{\pi}{12}$, động cơ cung liên kết, chuẩn hóa đường tròn, bộ lấy mẫu sóng $\pi$-ticks | L0, L2 |
| **L4 · Solver Engines** | 7 bộ giải độc lập: `AngleAndIdentity`, `VerifyIdentity`, `TriangleAndModel`, `WaveAndExtrema`, `EquationAndParam`, `InequalitySolver`, `RootAlgebra` | L0, L2, L3 |
| **L5 · Data Contract** | Kiểm tra kiểu, truy vấn Dot-Notation (`schema_version=3`), xuất bản ghi cấu trúc thuần | L2, L3, L4 |
| **L6 · Frontend & Drivers** | 42 lệnh LaTeX2e (`\Trig...`), `fasttrig-table-driver`, `fasttrig-exam`, `fasttrig-tikz-driver` (Z-Order 5 lớp & Theme 3 tầng) | L1, L5 |

<a id="muc-4-2"></a>
### 4.2. Thuật toán Cốt lõi: Hợp/Loại nghiệm, Tham số $m$, GTLN–GTNN & Chống Va chạm Nhãn

* **Hợp & Loại Họ nghiệm (`RootAlgebra`):** Quy mọi họ nghiệm $\alpha_i + k T_i$ về chu kỳ chung $L = \text{LCM}(2\pi, T_i)$ trên phân số nguyên chính xác; trích xuất phân phủ tối thiểu bằng cấp số cộng vòng tròn (ưu tiên gộp thành 1 họ $\theta_0 + k\frac{2\pi}{N}$, sau đó chu kỳ $\pi$, rồi ghép đối xứng $\pm\alpha + kT$); đánh dấu `excluded` cho mọi điểm nằm trong tập loại trừ và chạy lại `RootCombiner` trên tập `accepted`.
* **Giải GTLN–GTNN Phân thức (`WaveAndExtrema`):** Với $y = \frac{a\sin x + b\cos x + c}{d\sin x + e\cos x + f}$ (kiểm tra $d^2 + e^2 < f^2$ để mẫu luôn khác $0$), biến đổi chính xác sang bất phương trình bậc 2 theo $y$: $(d^2 + e^2 - f^2)y^2 + 2(cf - ad - be)y + (a^2 + b^2 - c^2) \ge 0$ và giải hai nghiệm chính xác trên `Rat`/`Radical`.
* **Giải Tham số $m$ trên Đoạn $[a, b]$ (`EquationAndParam`):** Khi `cond={roots-count=k}` trên $[a, b]$, tính tập giá trị & số bội quét của hàm $g(x) = \sin(\omega x + \varphi)$ (hoặc $\cos$) trên $[a, b]$ bằng cách quét các cực trị địa phương $\frac{\pi}{2} + j\pi \in [a, b]$ và hai đầu mút $g(a), g(b)$, phân hoạch trục tung thành các khoảng có số nghiệm hằng định $0, 1, 2, \dots$ rồi kết luận tập giá trị $m$ chính xác (kể cả đầu mút đóng/mở!).
* **Chống Va chạm Nhãn Đường tròn (Angular Repulsion):** Sắp xếp toàn bộ điểm ngọn theo góc tăng dần trên $[0, 2\pi)$; nếu $\theta_{i+1} - \theta_i < 15^\circ$, đẩy nhãn ra hai góc lệch $\theta_i - \delta, \theta_{i+1} + \delta$ kèm vạch dẫn mảnh `leader`, và luôn đặt toàn bộ nhãn ở Lớp 5 trên cùng với `halo` trùng `bg`.

<a id="muc-4-3"></a>
### 4.3. Bảng Ánh xạ Đầy đủ 42 Lệnh Người dùng $\leftrightarrow$ Hàm Lõi `expl3`

| Nhóm | Lệnh Công khai (`LaTeX2e`) | Entry Point Lõi (`expl3`) | Module Nguồn |
| :--- | :--- | :--- | :--- |
| **1. Góc &** | `\TrigAngle` / `\TrigFromValue` | `\fasttrig_angle_new:nn`, `_from_value:nn` | `fasttrig-angle.sty` |
| **Biến đổi** | `\TrigReduce` / `\TrigConvert` | `\fasttrig_reduce_run:nn`, `\fasttrig_angle_convert:nn` | `fasttrig-transform.sty`, `angle` |
| | `\TrigIdentity` / `\TrigVerify` | `\fasttrig_identity_run:nn`, `\fasttrig_verify_run:nn` | `fasttrig-transform.sty`, `verify` |
| **2. Tam giác,** | `\TrigTriangle` / `\TrigWave` | `\fasttrig_triangle_solve:nn`, `\fasttrig_wave_new:nn` | `fasttrig-triangle.sty`, `wave` |
| **Cực trị & TT** | `\TrigExtrema` / `\TrigModel` | `\fasttrig_extrema_solve:nn`, `\fasttrig_model_run:nn` | `fasttrig-extrema.sty`, `model` |
| **3. PT, Tham** | `\TrigSolveEq` / `\TrigParamEq` | `\fasttrig_eq_solve:nn`, `\fasttrig_param_eq_solve:nn` | `fasttrig-equation.sty`, `param` |
| **số & BPT** | `\TrigSolveIneq` / `\TrigRootSet` | `\fasttrig_ineq_solve:nn`, `\fasttrig_roots_new:nn` | `fasttrig-inequality.sty`, `roots` |
| **4. Họ nghiệm** | `\TrigCombineRoots` / `_Exclude` / `_Filter` | `\fasttrig_roots_combine:nn`, `_exclude:nn`, `_filter:nn` | `fasttrig-roots.sty` |
| **5. Truy xuất** | `\TrigVal` / `\TrigPrint` / `\TrigGet` | `\fasttrig_query_value:n`, `_print:nn`, `_get:nn` | `fasttrig-access.sty` |
| **6. Sư phạm** | `\TrigPrintValueTable` / `_TriangleReport` | `\fasttrig_table_values:n`, `\fasttrig_print_triangle:nn` | `fasttrig-table-driver.sty` |
| **& Khảo thí** | `\TrigPrintSolutions` / `\TrigExplainEq` | `\fasttrig_print_solutions:nn`, `\fasttrig_explain_eq:nn` | `fasttrig-table-driver.sty` |
| | `\TrigPrintDomainRoots` / `\TrigExplainAngle` | `\fasttrig_print_domain_roots:nn`, `_explain_angle:nn` | `fasttrig-table-driver.sty` |
| | `\TrigExplainExtrema` / `\TrigPrintSignTable` | `\fasttrig_explain_extrema:nn`, `_print_sign_table:nn` | `fasttrig-table-driver.sty` |
| | `\TrigBuildTrueFalse` / `_Print...` / `_ShortAnswer` | `\fasttrig_exam_build_tf:nn`, `_print_tf:nn`, `_short:nn` | `fasttrig-exam.sty` |
| **7. Đồ họa** | `\TrigTikzSet` / `\TrigTikzDefineStyle` | `\fasttrig_tikz_set:n`, `_style_define:nn` | `fasttrig-tikz-themes.code.tex` |
| **TikZ** | `\TrigTikzUnitCircle` / `\TrigTikzBaseCircle` | `\fasttrig_tikz_unit_circle:nn`, `_base_circle:n` | `fasttrig-tikz-driver.sty` |
| | `\TrigTikzDirectedArc` / `\TrigTikzPlotPoints` | `\fasttrig_tikz_directed_arc:n`, `_plot_points:nn` | `fasttrig-tikz-driver.sty` |
| | `\TrigTikzAxisLine` / `\TrigTikzDrawWave` | `\fasttrig_tikz_axis_line:n`, `_draw_wave:nn` | `fasttrig-tikz-driver.sty` |
| | `\TrigTikzDrawTriangle` / `\TrigTikzDrawModel` | `\fasttrig_tikz_draw_triangle:nn`, `_draw_model:nn` | `fasttrig-tikz-driver.sty` |
| | `\TrigTikzExportCoords` | `\fasttrig_tikz_export_coords:nn` | `fasttrig-tikz-driver.sty` |

<a id="muc-4-4"></a>
### 4.4. Quy ước Dễ nhầm lẫn (Gotchas) & Danh mục Chẩn đoán Lỗi (`l3msg`)

* **Gotchas cần nhớ:** (1) Bọc `{...}` quanh mọi giá trị chứa dấu phẩy (`interval={[0, 2*pi]}`, `families={...}`, `angles={...}`); (2) Với trường hợp SSA của `\TrigTriangle` có 2 tam giác nghiệm, mặc định lấy `branch=acute` (truyền `branch=obtuse` cho nhánh góc tù); (3) `\TrigVal` không tự làm ấm Lazy Cache; (4) `auto-domain=true` trong `\TrigSolveEq` tự loại nghiệm làm $\tan/\cot$ không xác định.
* **Mã lỗi chuẩn `l3msg` (20 mã):** `conflicting-id`, `missing-id`, `invalid-id`, `duplicate-id`, `unknown-id`, `wrong-object-kind`, `unknown-key`, `missing-required-key`, `incompatible-option`, `invalid-angle-syntax`, `invalid-trig-value`, `undefined-trig-value`, `invalid-triangle-data`, `ambiguous-ssa-triangle`, `zero-denominator-extrema`, `invalid-eq-syntax`, `invalid-interval-syntax`, `insufficient-tf-candidates`, `short-answer-overflow`, `protected-macro-target`.