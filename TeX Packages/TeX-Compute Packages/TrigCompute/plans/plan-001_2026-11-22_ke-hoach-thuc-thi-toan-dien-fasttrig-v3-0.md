# KẾ HOẠCH THỰC THI KỸ THUẬT TOÀN DIỆN (`plan-008`)

## Xây Dựng Hệ Sinh Thái `fastTrig` v3.0 — Lượng Giác THPT Toàn Diện, Hệ Thức Lượng, GTLN–GTNN, Mô Hình Thực Tế & Đồ Họa TikZ Chuẩn Xuất Bản (`expl3`)

* **Mã kế hoạch:** `plan-008`
* **Ngày lập:** `2026-11-22`
* **Tài liệu đặc tả nguồn (SSOT):** `design/design_03_2026-11-22_api_fasttrig_v3_master.md` (`fastTrig` v3.0, `schema_version = 3`)
* **Tên gói & Module `expl3`:** `fasttrig.sty` · tiền tố lệnh người dùng `\Trig...` · module nội bộ `fasttrig`
* **Chế độ triển khai:** **Greenfield / Clean-Slate Architecture** — xây dựng sạch thuần `expl3` (Zero Lua Runtime, Zero `--shell-escape`, Zero External Package Dependency).
* **Phạm vi bao phủ:** $100\%$ — Toàn bộ **42 lệnh công khai**, **11 lược đồ Payload**, **7 bộ giải chuyên biệt**, **5 Theme Preset (hỗ trợ `bg=` & `dark-theme=`)**, **Z-Order 5 lớp**, **20 mã lỗi `l3msg`** và **5 kịch bản MWE đối chiếu chuẩn**.

---

## MỤC LỤC KẾ HOẠCH

1. [Kiến trúc Tổng thể, Cây Module & Ma trận Bao phủ 100%](#phan-1)
2. [Phase 1 — Hạ tầng Số học `RatPi`/`Radical`, Parser & Store (`L0`–`L2`, `L5`)](#phan-2)
3. [Phase 2 — Góc, Biến đổi, Đẳng thức, Tam giác, Sóng, GTLN–GTNN & Thực tế (`L3`–`L4` Phần A)](#phan-3)
4. [Phase 3 — Phương trình, Tham số $m$, Bất phương trình & Đại số Họ nghiệm (`L3`–`L4` Phần B)](#phan-4)
5. [Phase 4 — Driver Bảng biểu, Bảng Biến thiên, Lời giải SGK & Khảo thí THPT 2025+ (`L6 Text`)](#phan-5)
6. [Phase 5 — Driver Đồ họa TikZ Chuẩn Z-Order 5 Lớp & Theme 3 Tầng (`L6 Graphics`)](#phan-6)
7. [Ma trận 20 Ca Biên & Bộ 28 Kịch bản Kiểm thử Đa Engine (`qa/`)](#phan-7)
8. [Lộ trình Thực thi Theo 6 Sprint Nguyên tử & Tiêu chí Nghiệm thu (`DoD`)](#phan-8)

---

<a id="phan-1"></a>
## Phần 1: Kiến trúc Tổng thể, Cây Module & Ma trận Bao phủ 100%

### 1.1. Cây Cấu trúc Tệp Mục tiêu (Modular File Tree)

Mã nguồn tách rạch ròi giữa lõi tính toán thuần `expl3` (`src/`, sạch bóng TikZ, màu sắc và văn bản tiếng Việt) và tầng trình bày (`drivers/`), sẵn sàng kiểm thử tự động trên 3 engine bằng `l3build`:

```
fasttrig/
├── src/
│   ├── fasttrig.sty                       # [L6] Entry wrapper hợp nhất L0-L5 + 3 drivers (không có preamble options)
│   ├── fasttrig-kernel.sty                # [L0] BigInt (10^4), Rat, RatPi (p/q*pi + delta), Radical, GCD/LCM chu kỳ, PRNG, 20 l3msg
│   ├── fasttrig-parser.sty                # [L1] Dual-Entry l3keys dispatcher, parser góc (rad/deg/dms), PT/BPT, họ nghiệm, khoảng
│   ├── fasttrig-store.sty                 # [L2] Global l3prop registry, Atomic Commit, internal_uid, Lazy Cache
│   ├── fasttrig-angle.sty                 # [L3-L4] Bảng căn thức bội pi/12, \TrigAngle, \TrigFromValue, \TrigConvert
│   ├── fasttrig-transform.sty             # [L4] \TrigReduce (cung liên kết) & \TrigIdentity (6 nhóm công thức + điều hòa)
│   ├── fasttrig-verify.sty                # [L4] \TrigVerify (kiểm chứng đẳng thức trên R & tam giác A+B+C=pi + phản ví dụ)
│   ├── fasttrig-triangle.sty              # [L4] \TrigTriangle (Cosin, Sin, Heron, SSA 2 nhánh, S, R, r, ha, ma)
│   ├── fasttrig-wave.sty                  # [L3-L4] \TrigWave (khảo sát chu kỳ, TXĐ, TGT, chẵn/lẻ, tiệm cận, lấy mẫu sóng)
│   ├── fasttrig-extrema.sty               # [L4] \TrigExtrema (4 lớp GTLN-GTNN lượng giác gồm phân thức & trên đoạn [a,b])
│   ├── fasttrig-model.sty                 # [L4] \TrigModel (Vòng quay Ferris, Tháp 2 góc nâng, Dao động/Thủy triều)
│   ├── fasttrig-roots.sty                 # [L4] \TrigRootSet, \TrigCombineRoots, \TrigExcludeRoots, \TrigFilterDomain (tổng nghiệm)
│   ├── fasttrig-equation.sty              # [L4] \TrigSolveEq (6 dạng PT lượng giác + auto-domain tan/cot)
│   ├── fasttrig-param.sty                 # [L4] \TrigParamEq (tham số m: có/vô nghiệm & đếm đúng k nghiệm trên [a,b])
│   ├── fasttrig-inequality.sty            # [L4] \TrigSolveIneq (BPT cơ bản -> cung mở/đóng trên [0, 2pi))
│   └── fasttrig-access.sty                # [L5] \TrigVal (expandable), \TrigPrint, \TrigGet & Data Contract v3
├── drivers/
│   ├── fasttrig-table-driver.sty          # [L6] 8 lệnh bảng GTLG, bảng biến thiên, lời giải PT/Tam giác/GTLN/Mô hình
│   ├── fasttrig-exam.sty                  # [L6] 3 lệnh khảo thí THPT 2025+ (Đúng/Sai 4 mức & Trả lời ngắn <= 4 ô)
│   ├── fasttrig-tikz-themes.code.tex      # [L6] 5 Preset Theme (hỗ trợ bg=, dark-theme=, handwriting) & 11 màu RGB
│   └── fasttrig-tikz-driver.sty           # [L6] Z-Order 5 lớp, Angular Repulsion, Smart Context & 11 lệnh TikZ
├── tests/                                 # 28 bộ kiểm thử tự động (T-01 -> T-28) chạy qua l3build
├── examples/                              # 5 kịch bản MWE chuẩn (3.1 -> 3.5) & showcase đa phong cách
└── qa/                                    # Runner đa engine (pdfLaTeX, XeLaTeX, LuaLaTeX) & lint_dag.py
```

### 1.2. Ma trận Kiểm soát Độ phủ $100\%$ (`42 / 42` Lệnh Công khai)

| Nhóm | Số lệnh | Danh sách Lệnh | Module Nguồn | Sprint |
| :--- | :---: | :--- | :--- | :---: |
| **1. Góc & Biến đổi** | 6 | `\TrigAngle`, `\TrigFromValue`, `\TrigReduce`, `\TrigConvert`, `\TrigIdentity`, `\TrigVerify` | `angle`, `transform`, `verify` | Sprint 2 |
| **2. Tam giác, Sóng, Cực trị & Thực tế** | 4 | `\TrigTriangle`, `\TrigWave`, `\TrigExtrema`, `\TrigModel` | `triangle`, `wave`, `extrema`, `model` | Sprint 2 & 3 |
| **3. PT, Tham số & BPT** | 4 | `\TrigSolveEq`, `\TrigParamEq`, `\TrigSolveIneq`, `\TrigRootSet` | `equation`, `param`, `inequality`, `roots` | Sprint 3 & 4 |
| **4. Đại số Họ nghiệm** | 3 | `\TrigCombineRoots`, `\TrigExcludeRoots`, `\TrigFilterDomain` | `roots` | Sprint 3 |
| **5. Truy xuất** | 3 | `\TrigVal`, `\TrigPrint`, `\TrigGet` | `access` | Sprint 1 |
| **6. Sư phạm & Khảo thí** | 11 | `\TrigPrintValueTable`, `\TrigPrintTriangleReport`, `\TrigPrintSolutions`, `\TrigExplainEq`, `\TrigPrintDomainRoots`, `\TrigExplainAngle`, `\TrigExplainExtrema`, `\TrigPrintSignTable`, `\TrigBuildTrueFalse`, `\TrigPrintTrueFalseItems`, `\TrigFormatShortAnswer` | `table-driver`, `exam` | Sprint 5 |
| **7. Đồ họa TikZ** | 11 | `\TrigTikzSet`, `\TrigTikzDefineStyle`, `\TrigTikzUnitCircle`, `\TrigTikzBaseCircle`, `\TrigTikzDirectedArc`, `\TrigTikzPlotPoints`, `\TrigTikzAxisLine`, `\TrigTikzDrawWave`, `\TrigTikzDrawTriangle`, `\TrigTikzDrawModel`, `\TrigTikzExportCoords` | `tikz-themes`, `tikz-driver` | Sprint 6 |
| **TỔNG CỘNG** | **42** | **100% bám sát SSOT `design_03_2026-11-22_api_fasttrig_v3_master.md`** | **20 tệp nguồn** | **6 Sprint** |

---

<a id="phan-2"></a>
## Phần 2: Phase 1 — Hạ tầng Số học `RatPi`/`Radical`, Parser & Store (`L0`–`L2`, `L5`)

### Task 1.1 — Kernel Số học Góc Chính xác `RatPi` & Căn thức `Radical` (`src/fasttrig-kernel.sty`)
* **`RatPi` (`{p}{q}{delta}{exact_bool}`):**
  * Biểu diễn $\frac{p}{q}\pi + \delta$ với $q > 0, \gcd(|p|, q) = 1$. Khi `exact_bool = true` ($\delta = 0$), phép cộng/trừ/nhân/chia hữu tỉ, chuẩn hóa $[0, 2\pi)$ ($p \bmod 2q$), chuẩn hóa $(-\pi, \pi]$, so sánh trùng điểm ngọn và tính $\text{LCM}(T_1, \dots, T_m)$ chạy **100% trên số nguyên chính xác**.
  * Khi $\delta \ne 0$ (ví dụ $\arcsin \frac{1}{3}$), lưu song song biểu diễn ký hiệu `\arcsin\frac{1}{3}` và giá trị `l3fp` để vẽ và lọc nghiệm.
* **`Radical` (Căn thức Đại số):**
  * Hỗ trợ tổ hợp tuyến tính căn bậc hai $\frac{a + b\sqrt{2} + c\sqrt{3} + d\sqrt{6}}{k}$ (bao phủ $100\%$ bảng giá trị bội $\frac{\pi}{12}$ như $\frac{\sqrt{6}\pm\sqrt{2}}{4}$, $2\pm\sqrt{3}$) và dạng tổng quát $\frac{a + b\sqrt{D}}{k}$ ($D$ square-free) cho `\TrigFromValue`, `\TrigTriangle` và `\TrigExtrema`.
  * Bổ sung `BigInt` cơ số $10^4$ và làm tròn Half-Away-From-Zero cho `\TrigFormatShortAnswer`.
* **PRNG & 20 thông báo `l3msg`:** Đăng ký đủ 20 mã lỗi `l3msg` và bộ sinh LCG MINSTD tất định.

### Task 1.2 — Dual-Entry Parser & Bộ Phân tích Lượng giác (`src/fasttrig-parser.sty`)
* **Dual-Entry Dispatcher (`\fasttrig_dispatch_target_keys:nnnN`):** Thống nhất `\Cmd{id}[keys]` và `\Cmd[id=id, keys]`, phát lỗi `conflicting-id` nếu trùng đích, chặn 8 từ khóa cấm.
* **4 Bộ Parser Chuyên biệt:**
  1. *Parser Góc (`rad`/`deg`/`dms`):* Nhận `-7*pi/6`, `135deg`, `45d30m15s`, quy đổi chính xác sang `RatPi` (nhận diện $d^\circ = \frac{d}{180}\pi$).
  2. *Parser Họ nghiệm & Khoảng:* Tách `alpha + k*T` (hỗ trợ `pm`, `-alpha`, `k*2*pi`, `k*pi/3`) và 4 kiểu biên đóng/mở `[a,b]`, `(a,b)`, `[a,b)`, `(a,b]`.
  3. *Parser PT / BPT / Biểu thức Lượng giác:* Phân tích thành AST nhận diện 6 dạng PT, 4 dạng hàm GTLN–GTNN và các phép biến đổi cung liên kết.

### Task 1.3 — Store Nguyên tử, Lazy Cache & Bộ Ba Truy xuất (`fasttrig-store.sty`, `fasttrig-access.sty`)
* **Store (`Fail-Before-Commit`):** Vùng nháp `\l__fasttrig_scratch_prop`, chỉ `commit` khi hợp lệ, gán `schema_version=3` và `internal_uid`.
* **Bộ Ba Truy xuất:** `\TrigVal` (expandable $O(1)$, không tự warm, trả `na`), `\TrigPrint` (auto-warm + 7 chế độ `auto`/`exact`/`dec`/`rad`/`deg`/`dms`/`raw`), `\TrigGet` (auto-warm + gán cục bộ bảo vệ 15 macro hệ thống).

---

<a id="phan-3"></a>
## Phần 3: Phase 2 — Góc, Biến đổi, Đẳng thức, Tam giác, Sóng, GTLN–GTNN & Thực tế (`L3`–`L4` Phần A)

### Task 2.1 — Góc, Bảng Bội $\frac{\pi}{12}$, Cung Liên kết & Kiểm chứng Đẳng thức (`angle`, `transform`, `verify`)
* **`\TrigAngle` & `\TrigConvert`:** Tra cứu bảng căn thức chính xác cho $0, \frac{\pi}{12}, \frac{\pi}{6}, \frac{\pi}{4}, \frac{\pi}{3}, \frac{5\pi}{12}, \frac{\pi}{2}$ kết hợp bảng dấu 4 góc phần tư; trả `undefined` cho $\tan(\frac{\pi}{2}+k\pi)$ và $\cot(k\pi)$; đổi chính xác độ $\leftrightarrow$ rad $\leftrightarrow$ DMS.
* **`\TrigFromValue`:** Kiểm tra miền hợp lệ ($|\sin|, |\cos| \le 1$); tính chính xác $\cos\alpha = \pm\sqrt{1 - \sin^2\alpha}$ trên `Radical` theo dấu của `quadrant`/`range`; đánh giá biểu thức `eval=` bằng thay thế đại số chính xác.
* **`\TrigReduce` & `\TrigIdentity`:** Áp dụng quy tắc góc phụ/bù/đối/hơn kém $\pi, \frac{\pi}{2}$ trên AST; thực thi 6 nhóm công thức biến đổi (đặc biệt `harmonic`: $R = \sqrt{a^2+b^2}$ trên `Radical`, nhận diện pha đặc biệt $\varphi$ bội $\frac{\pi}{12}$).
* **`\TrigVerify`:** Đánh giá sai khác $|L(x) - R(x)|$ trên bộ 12 điểm kiểm định phi đặc biệt (tránh điểm kỳ dị mẫu số) bằng `l3fp` độ chính xác 16 chữ số (với `context=triangle` chọn bộ $(A,B,C)$ dương có tổng $\pi$), đồng thời ghi nhận phản ví dụ rõ ràng nếu sai và trích xuất ĐKXĐ mẫu số.

### Task 2.2 — Hệ thức Lượng Tam giác & Mô hình Thực tế GDPT 2018 (`triangle`, `model`)
* **`\TrigTriangle`:**
  * Xác thực đủ 3 dữ kiện hợp lệ (ít nhất 1 cạnh, tổng 2 góc $< 180^\circ$, thỏa bất đẳng thức tam giác).
  * Tự phân loại trường hợp (SSS, SAS, ASA/AAS, SSA, Tam giác vuông `right-at`); với SSA có 2 nghiệm, chọn góc đối cạnh thứ 2 theo `branch = acute | obtuse` (ghi chú cờ `has_two_solutions = true`).
  * Tính $S$ (Heron / $\frac{1}{2}bc\sin A$), $R = \frac{abc}{4S}$, $r = \frac{S}{p}$, $h_a = \frac{2S}{a}$, $m_a = \frac{1}{2}\sqrt{2(b^2+c^2)-a^2}$ trên `Radical` (nếu hữu tỉ/căn đẹp) và `l3fp`.
* **`\TrigModel`:**
  * `ferris-wheel`: lập $h(t) = h_c + R\sin(\frac{2\pi}{T}t + \varphi_0)$ (mặc định `start-pos=bottom` $\implies h(t) = h_c - R\cos(\frac{2\pi}{T}t)$), gọi `\TrigSolveEq` + `\TrigFilterDomain` trên $[0, T]$ tìm các thời điểm đạt `target-height`.
  * `tower-height`: kiểm tra $0^\circ < \alpha < \beta < 90^\circ$, tính $h = h_{\text{eye}} + \frac{d}{\cot\alpha - \cot\beta}$ trên `Radical` (vd $\alpha=30^\circ, \beta=45^\circ \implies 25(\sqrt{3}+1)$) và khoảng cách đến chân tháp.
  * `harmonic`: xử lý tương tự cho bài toán thủy triều/nhiệt độ trên $[0, 24]$.

### Task 2.3 — Hàm Sóng & Tìm GTLN–GTNN Hàm Lượng giác (`wave`, `extrema`)
* **`\TrigWave`:** Trích xuất $(A, \omega, \varphi, d)$, tính chu kỳ $T = \frac{2\pi}{|\omega|}$ (hoặc $\frac{\pi}{|\omega|}$ cho $\tan/\cot$), kiểm tra chẵn/lẻ, tính danh sách điểm cực đại/cực tiểu và tiệm cận đứng trên khoảng khảo sát để cấp cho `\TrigPrintSignTable` và `\TrigTikzDrawWave`.
* **`\TrigExtrema`:**
  * Lớp 1 ($a\sin u + b\cos u + c$): quy về $R\sin(u+\varphi) + c$ $\implies M/m = c \pm R$ (hoặc thu hẹp miền ảnh của $u+\varphi$ nếu `domain={[a,b]}`).
  * Lớp 2 (Bậc hai $a t^2 + b t + c$ với $t = \sin x$ hoặc $\cos x$): tìm tập giá trị $I_t \subseteq [-1, 1]$ trên `domain`, so sánh giá trị tại đỉnh parabol $-b/(2a)$ (nếu thuộc $I_t$) và 2 đầu mút của $I_t$.
  * Lớp 3 (Phân thức $\frac{a\sin x + b\cos x + c}{d\sin x + e\cos x + f}$): kiểm tra $d^2 + e^2 < f^2$ (nếu không báo `zero-denominator-extrema`), giải phương trình bậc 2 $(d^2+e^2-f^2)y^2 + 2(cf-ad-be)y + (a^2+b^2-c^2) = 0$ chính xác trên `Rat`/`Radical` và giải ngược điểm đạt $x^*$ bằng `\TrigSolveEq`.
  * Lớp 4 (Đối xứng theo $t = \sin x \pm \cos x$): quy về bậc hai trên $[-\sqrt{2}, \sqrt{2}]$.

---

<a id="phan-4"></a>
## Phần 4: Phase 3 — Phương trình, Tham số $m$, Bất phương trình & Đại số Họ nghiệm (`L3`–`L4` Phần B)

### Task 3.1 — Đại số Họ nghiệm Trên $\mathbb{R}/2\pi\mathbb{Z}$ (`src/fasttrig-roots.sty`)
* **`\TrigCombineRoots`:**
  1. Quy mọi họ $(\alpha_i, T_i)$ về chu kỳ chung $L = \text{LCM}(2\pi, T_1, \dots, T_m)$, sinh danh sách điểm phân biệt sắp tăng dần trên $[0, L)$.
  2. Kiểm tra cấp số cộng toàn cục (bước $L/N$) $\to$ gộp thành 1 họ duy nhất; ngược lại trích xuất tham lam từ chu kỳ nhỏ nhất (nhiều điểm nhất: $\pi/3, \pi/2, \pi, 2\pi$) và ghép cặp đối xứng $\pm\alpha + kT$ khi `prefer-pm=true`.
* **`\TrigExcludeRoots`:** Đánh dấu `excluded` cho mọi điểm thuộc tập điều kiện loại trừ (hỗ trợ cả họ literal lẫn biểu thức `cos(x)=0`, `sin(2*x)=0`), lưu riêng `excluded_angles` cho TikZ, và chạy lại `RootCombiner` chỉ trên các điểm `accepted`.
* **`\TrigFilterDomain`:** Tính $k_{\min} = \lceil\frac{a - \alpha_0}{T}\rceil$ và $k_{\max} = \lfloor\frac{b - \alpha_0}{T}\rfloor$ trên `RatPi` chính xác (điều chỉnh $\pm 1$ tại biên mở khi xảy ra đẳng thức!), sắp tăng dần, khử trùng, tìm `min`, `max`, `min_positive`, `max_negative`, tính `sum` chính xác dạng $\frac{p}{q}\pi$ và trích hệ số `sum_pi_coeff`.

### Task 3.2 — Phương trình, Tham số $m$ & Bất phương trình (`equation`, `param`, `inequality`)
* **`\TrigSolveEq`:**
  * Phân nhánh giải chính xác 6 dạng: cơ bản (4 hàm + so sánh cùng hàm), bậc nhất $a\sin u + b\cos u = c$ (chia cho $\sqrt{a^2+b^2}$), bậc hai theo 1 GTLG (giải $\Delta$ trên `Rat`/`Radical` và lọc $[-1, 1]$), đẳng cấp bậc hai (xét riêng $\cos u = 0$ rồi chia $\cos^2 u$), đối xứng theo $\sin u \pm \cos u$, và phương trình tích.
  * Khi `auto-domain=true`: tự động gom ĐKXĐ của $\tan, \cot$ (và mẫu số nếu có) rồi gọi `\TrigExcludeRoots` trước khi chốt kết quả.
* **`\TrigParamEq`:**
  * Dạng `has-solution` / `no-solution`: giải trực tiếp điều kiện $|m| \le R$ (bậc nhất) hoặc miền giá trị của bậc hai trên $[-1, 1]$.
  * Dạng `roots-count = k` trên `interval = {[a, b]}`: lấy mẫu toàn bộ điểm tới hạn (đầu mút $a, b$ và cực trị trong $(a, b)$ của $g(x)$), dựng phân hoạch trục $m$ thành các khoảng có bội cắt bằng $k$, trả về đối tượng khoảng thực chuẩn tắc (`m_set_tex`, `integer_count`, `integers`, `integer_sum`).
* **`\TrigSolveIneq`:** Giải $\sin u \gtrless m$, $\cos u \gtrless m$, $\tan u \gtrless m$, $\cot u \gtrless m$ trên $[0, 2\pi)$ (lưu cờ mở/đóng cho từng đầu cung để vẽ chấm rỗng/đặc chính xác trên đường tròn).

---

<a id="phan-5"></a>
## Phần 5: Phase 4 — Driver Bảng biểu, Bảng Biến thiên, Lời giải SGK & Khảo thí THPT 2025+ (`L6 Text`)

### Task 4.1 — Tám Lệnh Bảng & Lời giải Tự luận (`drivers/fasttrig-table-driver.sty`)
* `\TrigPrintValueTable`: Dựng bảng chuẩn SGK có hàng độ, hàng radian và ký hiệu `||` tại các góc kỳ dị $\tan/\cot$.
* `\TrigPrintSignTable`: Dựng bảng biến thiên 2–3 hàng ($x$, chiều mũi tên $\nearrow$/$\searrow$, giá trị cực đại/cực tiểu, vạch đôi `||` tại tiệm cận đứng của $\tan/\cot$) trên khoảng `range`.
* `\TrigPrintTriangleReport`, `\TrigPrintSolutions`, `\TrigExplainEq`, `\TrigPrintDomainRoots`, `\TrigExplainAngle`, `\TrigExplainExtrema`: Ghép lời giải tiếng Việt chuẩn văn phong 3 bộ SGK GDPT 2018 từ bản ghi cấu trúc `L5` (không nhúng logic tính toán trong driver!).

### Task 4.2 — Bộ Động cơ Khảo thí THPT 2025+ (`drivers/fasttrig-exam.sty`)
* **`\TrigBuildTrueFalse`:** Kho ứng viên 4 mức `NB`–`TH`–`VD`–`VDC` phủ toàn bộ mảng (PT có ĐKXĐ, Tham số $m$, GTLN–GTNN, Tam giác, Hàm sóng, Mô hình thực tế), kiểm chứng kép $100\%$ bằng `RatPi`/`Radical`, chọn tất định qua `(seed + i - 1) mod k_i`.
* **`\TrigPrintTrueFalseItems`:** Chế độ `student` ẩn tuyệt đối đáp án/mức độ; hỗ trợ `1col` và `2col`.
* **`\TrigFormatShortAnswer`:** Làm tròn nửa ra xa $0$ trên `BigInt`, chuẩn hóa `-0` $\to$ `0`, chặn chặt chuỗi $> 4$ ký tự (`short-answer-overflow`) và giữ nguyên macro đích khi lỗi.

---

<a id="phan-6"></a>
## Phần 6: Phase 5 — Driver Đồ họa TikZ Chuẩn Z-Order 5 Lớp & Theme 3 Tầng (`L6 Graphics`)

### Task 5.1 — Theme Engine 3 Tầng & Z-Order 5 Lớp (`fasttrig-tikz-themes.code.tex`, `driver.sty`)
* **Theme 3 tầng mở rộng linh hoạt:** 5 Preset (`sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`) + 11 màu RGB; hỗ trợ `bg = <color|none>` và `dark-theme = true|false` trên `\TrigTikzDefineStyle` / `\TrigTikzSet` (kể cả phong cách viết tay `handwriting-sketch`).
* **Z-Order 5 Lớp Bất biến & Smart Context:** `Lớp 1 (Canvas/Fill/Miền BPT)` $\to$ `Lớp 2 (Lưới, Trục, Đường gióng)` $\to$ `Lớp 3 (Đường tròn, Đồ thị sóng, Đa giác, Đường cắt)` $\to$ `Lớp 4 (Điểm ngọn ●, Loại ×, Cung mũi tên)` $\to$ `Lớp 5 (Nhãn góc, Giá trị căn thức có Halo trùng bg)`. Smart Context dùng `\ifpgfpicture`.

### Task 5.2 — Chi tiết Triển khai 9 Lệnh Vẽ Chuyên biệt
1. **`\TrigTikzUnitCircle` & 4 Lệnh Ghép Lớp (`BaseCircle`, `DirectedArc`, `PlotPoints`, `AxisLine`):**
   * `DirectedArc`: vẽ cung mũi tên `Stealth`; khi $|\Delta\theta| > 2\pi$, tự động lấy mẫu đường xoắn ốc Archimedes $r(\theta) = r_0 + \alpha\theta$ mịn màng!
   * `PlotPoints`: chạy **Angular Repulsion** khi hai điểm ngọn cách nhau $< 15^\circ$ (đẩy lệch nhãn + vẽ vạch dẫn `leader`); điểm `excluded` vẽ dấu $\times$ nét dày không bị đường tròn cắt đứt.
   * Hỗ trợ `step = beamer` (bước 1: đường tròn + nghiệm gốc $\to$ bước 2: gạch ĐKXĐ $\times$ $\to$ bước 3: nối đa giác đối xứng) với `\useasboundingbox` cố định và tự hạ cấp mượt trên `article`.
2. **`\TrigTikzDrawWave`:** Lấy mẫu chính xác trên `l3fp` (tự ngắt đường vẽ và kẻ tiệm cận đứng nét đứt tại mọi điểm kỳ dị $\tan/\cot$ tránh vạch nối dọc rác!); chia trục hoành bằng **bội phân số tối giản của $\pi$**; vẽ đường cắt ngang `intersect = m`, chấm giao điểm và gióng nét đứt xuống $Ox$.
3. **`\TrigTikzDrawTriangle`:** Chuẩn hóa tam giác đặt cạnh đáy nằm ngang vừa `width`, tự vẽ ký hiệu góc vuông (nếu `is_right`), cung góc, nhãn cạnh căn thức, đường cao (`show-altitude`) và đường tròn ngoại tiếp (`show-circumcircle`).
4. **`\TrigTikzDrawModel`:**
   * `ferris-wheel`: vẽ bánh xe tròn có nan hoa, khung trụ chữ A chạm đất, vị trí cabin thấp nhất, vị trí cabin đạt `target-height` kèm vạch gióng độ cao.
   * `tower-height`: vẽ mặt đất, biểu tượng tháp thẳng đứng, 2 điểm quan sát $A, B$, 2 tia ngắm kèm cung góc nâng $\alpha, \beta$ và đoạn đáy $d$.
5. **`\TrigTikzExportCoords`:** Phát `\coordinate (<prefix><name>)` đồng bộ hệ tọa độ đã co giãn.

---

<a id="phan-7"></a>
## Phần 7: Ma trận 20 Ca Biên & Bộ 28 Kịch bản Kiểm thử Đa Engine (`qa/`)

### 7.1. Ma trận 20 Tình huống Biên Bắt buộc Kiểm soát

| # | Tình huống biên / suy biến | Tầng | Hành vi chính xác yêu cầu |
|---:|---|---|---|
| 1 | Góc âm quay nhiều vòng $-\frac{25\pi}{6}$ hoặc $1125^\circ$ | `L0`/`L4` | Chuẩn hóa chính xác góc chính $-\frac{\pi}{6}$ và $\frac{\pi}{4}$, ghi đúng số vòng `turns`. |
| 2 | Góc kỳ dị $\tan(\frac{\pi}{2})$, $\cot(\pi)$, $\tan(-\frac{3\pi}{2})$ | `L4` | Trả `undefined` (không chia cho $0$); bảng giá trị in `||`. |
| 3 | Bội $\frac{\pi}{12}$ ($\sin 15^\circ, \cos 75^\circ, \tan 15^\circ$) | `L0`/`L3` | Xuất chính xác căn thức $\frac{\sqrt{6}-\sqrt{2}}{4}$ và $2 - \sqrt{3}$. |
| 4 | `\TrigFromValue` truyền $|\sin\alpha| = 3/2 > 1$ | `L1`/`L4` | Phát lỗi `invalid-trig-value`, dừng `Fail-Before-Commit`. |
| 5 | `\TrigTriangle` truyền 3 cạnh vi phạm BĐT tam giác $(2, 3, 6)$ | `L4` | Phát lỗi `invalid-triangle-data`, không ghi sổ đăng ký. |
| 6 | `\TrigTriangle` trường hợp SSA có 2 tam giác nghiệm | `L4` | Chọn chính xác nhánh theo `branch=acute|obtuse`, bật cờ `has_two_solutions=true`. |
| 7 | `\TrigExtrema` phân thức có mẫu có thể bằng $0$ ($d^2+e^2 \ge f^2$) | `L4` | Phát lỗi `zero-denominator-extrema`, không giải sai. |
| 8 | `\TrigSolveEq` phương trình vô nghiệm $\sin x = 2$ hoặc $\sin x + \cos x = 2$ | `L4` | Trả `status = no-solution`, `family_count = 0` (không báo lỗi crash). |
| 9 | `\TrigSolveEq` có ĐKXĐ loại sạch toàn bộ nghiệm ($\frac{\sin x}{\sin x} = 0$) | `L4` | Sau loại ĐKXĐ trả `status = no-solution`, giữ nguyên điểm bị loại cho TikZ. |
| 10 | Hợp 3 họ $\frac{\pi}{6}+k\pi$, $\frac{5\pi}{6}+k\pi$, $\frac{\pi}{2}+k\pi$ | `L4` | Gộp thành duy nhất 1 họ $x = \frac{\pi}{6} + k\frac{\pi}{3}$ (`family_count = 1`). |
| 11 | Lọc biên đóng `[0, 2*pi]` vs biên mở `(0, 2*pi)` cho $\sin x = 0$ | `L4` | `[0, 2*pi]` cho 3 nghiệm $\{0, \pi, 2\pi\}$; `(0, 2*pi)` chỉ cho 1 nghiệm $\{\pi\}$. |
| 12 | Góc không đặc biệt $\sin x = \frac{1}{3}$ | `L4` | Lưu chính xác dạng `\arcsin\frac{1}{3}` + giá trị `l3fp` để lọc đoạn & vẽ điểm. |
| 13 | `\TrigParamEq` tại điểm biên cực trị $m = \pm R$ (số nghiệm đổi từ $2$ sang $1$) | `L4` | Phân biệt chính xác đầu mút đóng/mở của tập nghiệm $m$. |
| 14 | `\TrigVerify` cho đẳng thức sai $\sin(x+y) = \sin x + \sin y$ | `L4` | Trả `holds = false` kèm cặp góc phản ví dụ cụ thể. |
| 15 | `\TrigVal{id.khong_ton_tai}` bên trong `\edef` / `\fpeval` | `L5` | Mở rộng sạch thành `na`, không gãy biên dịch. |
| 16 | `\TrigTikzDrawWave` cho $y = \tan x$ trên $[-\pi, \pi]$ | `L6` | Tự ngắt đường tại $\pm\frac{\pi}{2}$ và kẻ tiệm cận đứng nét đứt (không vẽ vạch nối dọc rác!). |
| 17 | Đường tròn có 12 điểm ngọn sát nhau (bội $\frac{\pi}{6}$) | `L6` | `Angular Repulsion` tự đẩy lệch nhãn kèm vạch dẫn, không đè chữ. |
| 18 | Cung định hướng $> 2\pi$ (ví dụ $0 \to \frac{13\pi}{6}$) | `L6` | Tự động chuyển thành đường xoắn ốc Archimedes mượt mà. |
| 19 | `\TrigTikzUnitCircle[step=beamer]` trên `\documentclass{article}` | `L6` | Tự hạ cấp mượt về khung cuối, `0` lỗi `\only undefined`. |
| 20 | `\TrigFormatShortAnswer` ra chuỗi $> 4$ ô (`-12,5`, `0,333`) | `L6` | Phát lỗi `short-answer-overflow`, giữ nguyên giá trị cũ của macro đích. |

### 7.2. Ma trận 28 Bộ Kiểm thử Tự động (`tests/T-01` $\to$ `T-28` qua `l3build`)

Chạy tự động trên **3 engine (`pdfLaTeX`, `XeLaTeX`, `LuaLaTeX`)**:
* **Nhóm A — Lõi & Truy xuất (`T-01`–`T-05`):** `RatPi` & chuẩn hóa chu kỳ (`T-01`), `Radical` bội $\frac{\pi}{12}$ (`T-02`), Dual-Entry Parser & 20 `l3msg` (`T-03`), Store Atomic Commit & `\TrigVal`/`\TrigPrint`/`\TrigGet` (`T-04`), `qa/lint_dag.py` (`0` vi phạm DAG) (`T-05`).
* **Nhóm B — Góc, Biến đổi, Đẳng thức, Tam giác & Thực tế (`T-06`–`T-11`):** `\TrigAngle` & `\TrigConvert` (`T-06`), `\TrigFromValue` (4 góc phần tư + `eval=`) (`T-07`), `\TrigReduce` & `\TrigIdentity` (6 nhóm + điều hòa) (`T-08`), `\TrigVerify` (tổng quát & tam giác $A+B+C=\pi$) (`T-09`), `\TrigTriangle` (SSS/SAS/ASA/SSA 2 nhánh/vuông) (`T-10`), `\TrigModel` (Ferris 40 giây, Tháp $25(\sqrt{3}+1)$) (`T-11`).
* **Nhóm C — Sóng, GTLN–GTNN, PT/BPT & Đại số Họ nghiệm (`T-12`–`T-18`):** `\TrigWave` (4 hàm + tiệm cận) (`T-12`), `\TrigExtrema` (4 lớp gồm phân thức $[-2, 1]$ & trên đoạn) (`T-13`), `\TrigCombineRoots` (gộp 3 họ $\to$ 1 họ) (`T-14`), `\TrigExcludeRoots` & `\TrigFilterDomain` (đóng/mở, tổng $= 4\pi$) (`T-15`), `\TrigSolveEq` (6 dạng PT + `auto-domain`) (`T-16`), `\TrigParamEq` (có nghiệm & đếm đúng $k$ nghiệm trên $[a,b]$) (`T-17`), `\TrigSolveIneq` (4 hàm, cung mở/đóng) (`T-18`).
* **Nhóm D — Sư phạm & Khảo thí THPT 2025+ (`T-19`–`T-21`):** Bảng giá trị đặc biệt (`||`) & Bảng biến thiên `\TrigPrintSignTable` (`T-19`), 6 lệnh lời giải tự luận SGK (`T-20`), Bộ Khảo thí THPT 2025+ Đúng/Sai & Trả lời ngắn 4 ô (`T-21`).
* **Nhóm E — Đồ họa TikZ Z-Order 5 Lớp & 5 Golden MWEs (`T-22`–`T-28`):** Z-Order 5 lớp & Theme 3 tầng có `bg=` (`T-22`), `\TrigTikzUnitCircle` + 4 lớp ghép + xoắn ốc $> 2\pi$ (`T-23`), Angular Repulsion (12 điểm ngọn) & Beamer fallback (`T-24`), `\TrigTikzDrawWave` ($\pi$-ticks + ngắt nhánh $\tan/\cot$ + đường cắt) (`T-25`), `\TrigTikzDrawTriangle` & `\TrigTikzDrawModel` (Ferris & Tháp) (`T-26`), `\TrigTikzExportCoords` (`T-27`), và biên dịch hoàn chỉnh **5 Kịch bản MWE Phần 3** (`T-28`).

---

<a id="phan-8"></a>
## Phần 8: Lộ trình Thực thi Theo 6 Sprint Nguyên tử & Tiêu chí Nghiệm thu (`DoD`)

### 8.1. Lộ trình 6 Sprint Nguyên tử

| Sprint | Trọng tâm kỹ thuật | Tệp sản phẩm chính | Bộ Test nghiệm thu |
| :--- | :--- | :--- | :--- |
| **Sprint 1** | **Lõi `L0`–`L2`, `L5`:** `RatPi`, `Radical`, `BigInt`, 20 `l3msg`, Dual-Entry Parser, Store Atomic Commit, `\TrigVal`/`\TrigPrint`/`\TrigGet` | `kernel`, `parser`, `store`, `access` | `T-01`–`T-05` |
| **Sprint 2** | **Góc, Biến đổi, Đẳng thức & Tam giác (`L3`–`L4`):** `\TrigAngle`, `\TrigFromValue`, `\TrigReduce`, `\TrigConvert`, `\TrigIdentity`, `\TrigVerify`, `\TrigTriangle` | `angle`, `transform`, `verify`, `triangle` | `T-06`–`T-10` |
| **Sprint 3** | **Sóng, GTLN–GTNN, Thực tế & Họ nghiệm (`L3`–`L4`):** `\TrigWave`, `\TrigExtrema`, `\TrigModel`, `\TrigRootSet`, `\TrigCombineRoots`, `\TrigExcludeRoots`, `\TrigFilterDomain` | `wave`, `extrema`, `model`, `roots` | `T-11`–`T-15` |
| **Sprint 4** | **Phương trình, Tham số $m$ & Bất phương trình (`L4`):** `\TrigSolveEq` (6 dạng), `\TrigParamEq`, `\TrigSolveIneq` | `equation`, `param`, `inequality` | `T-16`–`T-18` |
| **Sprint 5** | **Sư phạm SGK, Bảng Biến thiên & Khảo thí THPT 2025+ (`L6 Text`):** 8 lệnh bảng/lời giải tiếng Việt + 3 lệnh khảo thí | `table-driver`, `exam` | `T-19`–`T-21` |
| **Sprint 6** | **Đồ họa TikZ Z-Order 5 Lớp, Theme 3 Tầng & 5 Golden MWEs (`L6 Graphics`):** 11 lệnh TikZ (gồm Ferris & Tháp), 5 Preset (`bg=`, `dark-theme=`), hồi quy 3 engine | `tikz-themes`, `tikz-driver`, `examples/` | `T-22`–`T-28` (`100% PASS`) |

### 8.2. Bảng Checkpoints Nghiệm thu Cuối cùng (Definition of Done)

* [ ] **CP-01:** `100%` **42/42 lệnh công khai** và toàn bộ khóa `l3keys` khớp chính xác 1-1 với `design/design_03_2026-11-22_api_fasttrig_v3_master.md`.
* [ ] **CP-02:** `qa/lint_dag.py` xác nhận `0` vi phạm kiến trúc 7 lớp DAG (lõi `src/` sạch TikZ, sạch màu, sạch văn bản tiếng Việt) và `0` phụ thuộc ngoài.
* [ ] **CP-03:** `RatPi` & `Radical` vượt qua toàn bộ ca kiểm tra bội $\frac{\pi}{12}$, hợp 3 họ nghiệm $\to$ 1 họ duy nhất, loại ĐKXĐ và tổng nghiệm chính xác $4\pi$ không sai số dấu phẩy động.
* [ ] **CP-04:** `\TrigExtrema` giải đúng 4 lớp (kể cả phân thức $[-2, 1]$); `\TrigParamEq` giải đúng tập $m$ kể cả đếm đúng $k$ nghiệm trên đoạn $[a,b]$; `\TrigModel` khớp 100% bài Ferris ($40\text{ s}$) và Tháp ($25(\sqrt{3}+1)\text{ m}$).
* [ ] **CP-05:** `\TrigTriangle` xử lý đủ SSS, SAS, ASA, SSA 2 nhánh và tam giác vuông, khớp 100% Kịch bản 3.4 ($a=7, S=10\sqrt{3}, R=\frac{7\sqrt{3}}{3}$).
* [ ] **CP-06:** Bộ Khảo thí THPT 2025+ tái lập $100\%$ theo `seed`, bản `student` không rò rỉ đáp án, và `\TrigFormatShortAnswer` chặn chặt chuỗi $> 4$ ký tự.
* [ ] **CP-07:** Driver TikZ tuân thủ tuyệt đối Z-Order 5 lớp (không nét nào cắt nhãn), `Angular Repulsion` chống đè chữ cho 12 điểm ngọn, `DrawWave` ngắt nhánh tiệm cận $\tan/\cot$ sạch sẽ, hỗ trợ `bg=` trên theme con, và Beamer không giật khung.
* [ ] **CP-08:** Toàn bộ 28 bộ test (`T-01`–`T-28`) và 5 Kịch bản MWE Phần 3 đạt **100% PASS** trên `pdfLaTeX`, `XeLaTeX` và `LuaLaTeX`, đồng bộ tài liệu `api/` và `manuals/` trước khi gắn thẻ `v3.0.0`.