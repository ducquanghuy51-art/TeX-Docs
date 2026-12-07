# KIẾN TRÚC HỆ THỐNG & ĐẶC TẢ API: `fastTrig` / `TrigCompute` (v1.0)

* **Định danh gói:** `fasttrig` (lõi tính toán) · `fasttrig-tikz-driver` / `fasttrig-table-driver` (tầng hiển thị)
* **Phiên bản đặc tả:** v1.0 (`2026-11-19`)
* **Căn cứ chương trình:** Chương trình GDPT 2018 Môn Toán — Lớp 9 (Tỉ số lượng giác góc nhọn), Lớp 10 (Giá trị lượng giác góc từ $0^\circ$ đến $180^\circ$, Hệ thức lượng), Lớp 11 (Góc & cung lượng giác, Công thức biến đổi lượng giác, Hàm số & Phương trình lượng giác cơ bản), và Công cụ dạy học Mục IV.2 (*Mô hình góc và cung lượng giác*).
* **Nguyên tắc tối thượng:**
  1. **Strict Separation of Concerns (SoC):** Lõi `fasttrig` chỉ thực hiện số học góc chính xác, giải phương trình, hợp/loại họ nghiệm trên đường tròn đơn vị $\mathbb{R} / 2\pi\mathbb{Z}$ và xuất dữ liệu dưới dạng **Self-Contained Payload (`prop`)**. Mọi lệnh vẽ đường tròn lượng giác TikZ, cung định hướng, điểm ngọn gạch chéo hay bảng giá trị đặc biệt đều nằm ở tầng Driver ngoài lõi.
  2. **Zero-Boilerplate Pedagogical API:** Cung cấp song song 2 giao diện: giao diện lập trình lõi `expl3` (`\fasttrig_...`) và giao diện người dùng LaTeX2e CamelCase (`\Trig...`) không dấu `_`, không `\ExplSyntaxOn`, dùng chuỗi ID định danh đối tượng và payload.
  3. **Exact Rational-Pi & Radical Arithmetic (`RatPi`):** Mọi góc đặc biệt đều lưu trữ dưới dạng bội hữu tỉ chính xác của $\pi$: $\alpha = \frac{p}{q}\pi + \theta_0$ (với $\gcd(|p|, q) = 1$) hoặc số đo độ nguyên/hữu tỉ $d^\circ$; giá trị lượng giác của các góc đặc biệt ($0, \frac{\pi}{6}, \frac{\pi}{4}, \frac{\pi}{3}, \frac{\pi}{2}, \dots$) xuất ra dưới dạng căn thức chính xác (như `-\frac{\sqrt{3}}{2}`), loại bỏ hoàn toàn sai số làm tròn dấu phẩy động.

---

## 1. KIẾN TRÚC PHÂN TẦNG (7-LAYER DAG ARCHITECTURE)

```
 L6  ┌──────────────────────────────────────────────────────────────────────────┐
     │  User-Facing LaTeX2e API (fasttrig-user.sty)                             │
     │  \TrigNewAngle, \TrigSolveEq, \TrigCombineRoots, \TrigFilterDomain, ...  │
     └────────────────────────────────────┬─────────────────────────────────────┘
 L5  ┌────────────────────────────────────▼─────────────────────────────────────┐
     │  Core.Expl3API & Core.Exporter (fasttrig-api.sty / exporter.sty)         │
     │  Đóng gói 6 loại Payload chuẩn hóa (schema_version = 1)                  │
     └────────────────────────────────────┬─────────────────────────────────────┘
 L4  ┌────────────────────────────────────▼─────────────────────────────────────┐
     │  Core.Solvers.* — Các bộ giải chuyên biệt độc lập                        │
     │  BasicEqSolver │ RootCombiner (Hợp/Loại nghiệm) │ DomainFilter (ĐKXĐ)    │
     └───────┬────────────────────────────┬───────────────────────────┬─────────┘
 L3  ┌───────▼──────────┐        ┌────────▼─────────┐        ┌────────▼─────────┐
     │ Core.UnitCircle  │        │ Core.ExactValues │        │ Core.Transforms  │
     │ (Điểm ngọn, cung)│        │ (Bảng sin/cos)   │        │ (Cung liên kết)  │
     └───────┬──────────┘        └────────┬─────────┘        └────────┬─────────┘
 L2  ┌───────▼────────────────────────────▼───────────────────────────▼─────────┐
     │  Core.ObjectStore (Registry & Cache cho Angle, RootFamily, Equation)     │
     └────────────────────────────────────┬─────────────────────────────────────┘
 L1  ┌────────────────────────────────────▼─────────────────────────────────────┐
     │  Core.Parser (Phân tích góc rad/độ, họ nghiệm alpha + k*2pi/n, PT cơ bản)│
     └────────────────────────────────────┬─────────────────────────────────────┘
 L0  ┌────────────────────────────────────▼─────────────────────────────────────┐
     │  Core.Kernel (Số học RatPi: p/q * pi, mod 2pi, GCD/LCM chu kỳ)           │
     └──────────────────────────────────────────────────────────────────────────┘

 Ngoài lõi (Drivers tiêu thụ Payload):
     fasttrig-tikz-driver (Đường tròn lượng giác) │ fasttrig-table-driver
```

---

## 2. ĐẶC TẢ CÁC MODULE LÕI (CORE MODULES)

### 2.1. `Core.Kernel` (Tầng `L0`) — Số học Góc Chính xác `RatPi` & Chu kỳ

* **Vấn đề kỹ thuật:** Trong lượng giác, việc so sánh hai điểm ngọn $M_1(\frac{7\pi}{6})$ và $M_2(-\frac{5\pi}{6})$, hay kiểm tra một họ nghiệm $x = \frac{\pi}{6} + k\frac{\pi}{3}$ có chứa điểm loại trừ $x = \frac{\pi}{2} + m\pi$ hay không, nếu dùng số thực dấu phẩy động (`l3fp`) sẽ gặp sai số làm tròn (ví dụ `0.5235987755982988` vs `0.5235987755982989`) dẫn đến **bỏ sót nghiệm trùng hoặc loại nhầm nghiệm**.
* **Giải pháp:**
  * **Kiểu dữ liệu `RatPi`:** Biểu diễn góc dạng $\alpha = \frac{p}{q}\pi + \delta$ với $p \in \mathbb{Z}, q \in \mathbb{N}^*, \gcd(|p|, q) = 1$, và $\delta \in \mathbb{R}$ là phần dư phi hữu tỉ (bằng `0` với mọi góc đặc biệt, hoặc giá trị $\arcsin m$ tính bằng `l3fp` khi $m$ không đặc biệt).
  * **Chuẩn hóa trên đường tròn định hướng (`Canonical Principal Angle`):**
    * Chuẩn hóa về $[0, 2\pi)$: $\frac{p \bmod (2q)}{q}\pi$ (dùng vẽ vị trí điểm ngọn và sắp xếp thứ tự ngược chiều kim đồng hồ).
    * Chuẩn hóa về $(-\pi, \pi]$: Góc lượng giác chính (dùng hiển thị nhãn góc chuẩn SGK Việt Nam, ví dụ $-\frac{\pi}{6}$ thay vì $\frac{11\pi}{6}$).
  * **Đại số Họ nghiệm (`RootFamily`):** Lưu trữ một họ nghiệm dưới dạng bộ ba $\mathcal{F} = (\alpha_0, T, \text{id})$ biểu diễn tập $\{ \alpha_0 + k T \mid k \in \mathbb{Z} \}$, trong đó chu kỳ $T = \frac{u}{v}\pi > 0$.

### 2.2. `Core.ExactValues` & `Core.Transforms` (Tầng `L3`) — Giá trị Lượng giác & Cung Liên Kết

Phục vụ trực tiếp **Lớp 10 & Lớp 11 (Bảng giá trị lượng giác & Cung liên kết)**:
* **Bảng tra cứu căn thức chính xác (`Exact Radical Lookup`):**
  * Tự động rút gọn mọi góc bội của $\frac{\pi}{12}$ ($15^\circ$), $\frac{\pi}{6}$ ($30^\circ$), $\frac{\pi}{4}$ ($45^\circ$), $\frac{\pi}{3}$ ($60^\circ$), $\frac{\pi}{2}$ ($90^\circ$) về góc nhọn quy chiếu $\theta \in [0, \frac{\pi}{2}]$ kèm dấu theo góc phần tư (I, II, III, IV).
  * Xuất đồng thời cả chuỗi LaTeX chính xác (`\frac{\sqrt{2}}{2}`, `-\frac{\sqrt{3}}{3}`, `\frac{\sqrt{6}-\sqrt{2}}{4}`, `undefined` cho $\tan \frac{\pi}{2}$) lẫn giá trị số thực `l3fp`.
* **Bộ biến đổi Cung liên kết (`Related Angle Reduction`):**
  * Tự động thu gọn các biểu thức chứa góc bù ($\pi - x$), phụ ($\frac{\pi}{2} - x$), đối ($-x$), hơn kém $\pi$ ($x + \pi$), hơn kém $\frac{\pi}{2}$ ($x + \frac{\pi}{2}$) để phục vụ lời giải tự động.

### 2.3. `Core.Solvers.RootCombiner` (Tầng `L4`) — Thuật toán Hợp nghiệm & Loại nghiệm

Đây là tính năng "đắt giá" nhất giải quyết bài toán khó nhất của học sinh và giáo viên khi soạn đề/lời giải Phương trình Lượng giác Lớp 11:
* **Thuật toán Hợp nghiệm (`Union / Merge Root Families`):**
  1. Nhận danh sách các họ nghiệm $\{ \mathcal{F}_i = (\alpha_i, T_i) \}$ với $T_i = \frac{u_i}{v_i}\pi$.
  2. Tính chu kỳ chung nhỏ nhất $L = \text{LCM}(T_1, T_2, \dots, T_m) = \frac{\text{LCM}(u_1 v_{\text{all}}/v_1, \dots)}{v_{\text{all}}}\pi$ (hoặc chiếu toàn bộ các điểm ngọn lên đường tròn chu kỳ $2\pi$).
  3. Sinh tập hợp tất cả các điểm ngọn phân biệt trong $[0, 2\pi)$ và sắp xếp tăng dần: $\theta_0 < \theta_1 < \dots < \theta_{N-1}$.
  4. Kiểm tra tính cách đều (Arithmetic Progression Check): Nếu $\theta_{j+1} - \theta_j = \Delta\theta = \frac{2\pi}{N}$ không đổi với mọi $j$, hệ thống **tự động gộp thành một họ nghiệm duy nhất** $x = \theta_0 + k\frac{2\pi}{N}$ (ví dụ: hợp $x = \frac{\pi}{6} + k\pi$, $x = \frac{5\pi}{6} + k\pi$, $x = \frac{\pi}{2} + k\pi$ thành đúng $x = \frac{\pi}{6} + k\frac{\pi}{3}$!).
  5. Nếu không cách đều toàn cục, tự động phân rã thành số lượng tối thiểu các họ nghiệm có chu kỳ lớn nhất (ví dụ gộp hai họ đối xứng qua gốc $O$ thành một họ chu kỳ $\pi$).
* **Thuật toán Loại nghiệm theo Điều kiện Xác định (`Domain Exclusion / Subtract`):**
  * Nhận tập nghiệm $\mathcal{S}$ và tập điều kiện loại trừ $\mathcal{E}$ (ví dụ $\sin x \neq 0 \iff x \neq k\pi$, hoặc $\cos 2x \neq 0 \iff x \neq \frac{\pi}{4} + k\frac{\pi}{2}$).
  * Khai triển trên chu kỳ chung $L$, đánh dấu từng điểm ngọn thuộc $\mathcal{E}$ với cờ `excluded = true` (kèm lý do loại trừ) và giữ lại các điểm thỏa mãn (`excluded = false`) để xuất cả tập nghiệm cuối cùng lẫn dữ liệu vẽ dấu gạch chéo đỏ lên đường tròn lượng giác!

### 2.4. `Core.Solvers.DomainFilter` (Tầng `L4`) — Tìm Nghiệm Thuộc Khoảng/Đoạn $[a, b]$

* Nhận một tập họ nghiệm và miền ràng buộc $x \in [a, b]$ hoặc $(a, b)$ (ví dụ: *"Tìm số nghiệm của phương trình thuộc đoạn $[0; 2\pi]$"* — dạng toán trắc nghiệm kinh điển trong đề thi THPT Quốc gia).
* Giải bất phương trình $a \le \alpha_0 + k T \le b$ tìm chính xác các giá trị nguyên $k \in [k_{\min}, k_{\max}]$, đếm tổng số nghiệm và liệt kê toàn bộ các nghiệm cụ thể $x_1, x_2, \dots, x_m$ theo thứ tự tăng dần.

---

## 3. DANH MỤC PAYLOAD CONTRACTS (`schema_version = 1`)

Mọi payload đều là một `prop` tự chứa, tuân thủ nghiêm ngặt quy ước dữ liệu thuần túy:

| Tên Payload (`schema`) | Nguồn sinh | Các trường dữ liệu cốt lõi |
| :--- | :--- | :--- |
| **`trig_angle`** | `\TrigAnalyzeAngle` | `rad_display`, `deg_display`, `principal_rad`, `quadrant` (`1..4` hoặc `axis`), `point_x`, `point_y`, `sin_val`, `sin_display`, `cos_val`, `cos_display`, `tan_val`, `tan_display`, `cot_val`, `cot_display`. |
| **`trig_equation`** | `\TrigSolveEq` | `eq_type` (`sin`/`cos`/`tan`/`cot`), `rhs_display`, `status` (`has_solutions` / `no_solution` / `identity`), `families` (danh sách `{index, alpha_display, period_display, formula_tex, symbol_k}`), `unit_points` (danh sách điểm ngọn trên $[0, 2\pi)$). |
| **`trig_roots`** | `\TrigCombineRoots` / `\TrigExcludeRoots` | `family_count`, `families` (họ nghiệm tối giản sau khi hợp/loại), `unit_points` (`{index, angle_rad, angle_display, x_val, y_val, status}` với `status` $\in$ `{accepted, excluded, merged}`), `excluded_points` (các điểm bị loại bởi ĐKXĐ). |
| **`trig_domain_roots`** | `\TrigFilterDomain` | `interval_display`, `count`, `roots` (`{index, k_val, x_val, x_display, deg_display}`). |
| **`trig_value_table`** | `\TrigValueTable` | `angles` (danh sách cột góc), `rows` (4 hàng `sin`, `cos`, `tan`, `cot` với giá trị chính xác). |

---

## 4. HỆ THỐNG API ĐỀ XUẤT (CHUẨN SƯ PHẠM & THÂN THIỆN NGƯỜI DÙNG)

Thiết kế API tuân thủ 2 tầng đồng bộ:
* **Tầng 1 (User-Facing LaTeX2e API — Dùng trực tiếp trong `\begin{document}`):** Tên lệnh CamelCase rõ nghĩa (`\Trig...`), không dấu `_`, không cần `\ExplSyntaxOn`.
* **Tầng 2 (Core `expl3` API — Dùng cho nhà phát triển gói):** Tên lệnh chuẩn `\fasttrig_<module>_<action>:<spec>`.

### 4.1. Nhóm Lệnh 1: Phân tích Góc, Giá trị Lượng giác & Bảng Giá trị (Lớp 9–11)

#### 1. Khai báo và phân tích một góc/cung lượng giác: `\TrigAnalyzeAngle`
* **Cú pháp người dùng:**
  ```latex
  \TrigAnalyzeAngle[unit = rad | deg]{<angle-expr>}{<payload-id>}
  ```
  *(Ví dụ: `\TrigAnalyzeAngle{-7pi/6}{goc1}` hoặc `\TrigAnalyzeAngle[unit=deg]{135}{goc2}`)*
* **Cú pháp `expl3`:** `\fasttrig_angle_analyze:nnN { <keys> } { <expr> } <prop>`
* **Lệnh trích xuất trực tiếp (Inline Accessors):**
  * `\TrigGetSin{<payload-id>}[\macro]`, `\TrigGetCos{<payload-id>}[\macro]`, `\TrigGetTan{<payload-id>}[\macro]`, `\TrigGetCot{<payload-id>}[\macro]`: In trực tiếp giá trị căn thức chính xác (ví dụ `-\frac{\sqrt{3}}{2}`) hoặc lưu vào `\macro`.
  * `\TrigGetQuadrant{<payload-id>}[\macro]`: Trả về góc phần tư (`I`, `II`, `III`, `IV`, hoặc `Ox`/`Oy`).
  * `\TrigToRad{<deg-expr>}` / `\TrigToDeg{<rad-expr>}`: Quy đổi trực tiếp giữa độ và radian dạng phân số $\pi$ tối giản ngay trong văn bản (ví dụ `\TrigToRad{150}` $\rightarrow$ `\frac{5\pi}{6}`).

#### 2. Sinh bảng giá trị lượng giác các góc đặc biệt: `\TrigPrintValueTable`
* **Cú pháp người dùng:**
  ```latex
  \TrigPrintValueTable[
    angles = {0, pi/6, pi/4, pi/3, pi/2, 2pi/3, 3pi/4, 5pi/6, pi},
    funcs = {sin, cos, tan, cot},
    show-deg = true
  ]
  ```
* **Chức năng:** Tự động dựng bảng giá trị lượng giác chuẩn sách giáo khoa với dòng độ, dòng radian và các dòng giá trị căn thức chính xác (tự điền ký hiệu không xác định `||` tại các điểm kỳ dị của $\tan, \cot$).

### 4.2. Nhóm Lệnh 2: Giải Phương trình, Hợp nghiệm & Loại nghiệm (Lớp 11)

#### 1. Giải phương trình lượng giác cơ bản: `\TrigSolveBasic`
* **Cú pháp người dùng:**
  ```latex
  \TrigSolveBasic[var = x, k = k]{ sin(2x - pi/3) = sqrt(3)/2 }{<payload-id>}
  ```
  *(Hỗ trợ cả dạng `sin(u) = sin(v)`, `cos(u) = cos(v)`, `tan(u) = m`, `cot(u) = m`, và góc không đặc biệt tự động xuất `\arcsin`)*
* **Cú pháp `expl3`:** `\fasttrig_eq_solve_basic:nnN { <keys> } { <equation> } <prop>`

#### 2. Hợp các họ nghiệm trên đường tròn lượng giác: `\TrigCombineRoots`
* **Cú pháp người dùng:**
  ```latex
  \TrigCombineRoots[var = x, k = k]{
    pi/6 + k*pi,
    5pi/6 + k*pi,
    pi/2 + k*pi
  }{<combined-payload-id>}
  ```
* **Cú pháp `expl3`:** `\fasttrig_roots_combine:nnN { <keys> } { <families_clist> } <prop>`
* **Chức năng:** Tự động chiếu các họ nghiệm lên đường tròn định hướng, phát hiện tính đối xứng/cách đều và gộp thành họ nghiệm tối giản nhất (`x = \frac{\pi}{6} + k\frac{\pi}{3}`).

#### 3. Loại nghiệm theo điều kiện xác định: `\TrigExcludeRoots`
* **Cú pháp người dùng:**
  ```latex
  \TrigExcludeRoots[var = x, k = k]{
    <roots-payload-id>
  }{
    k*pi,
    pi/2 + k*pi
  }{<final-payload-id>}
  ```
* **Cú pháp `expl3`:** `\fasttrig_roots_exclude:nnnN { <keys> } <src_prop> { <excluded_clist> } <dst_prop>`
* **Chức năng:** Loại bỏ các điểm ngọn vi phạm điều kiện xác định, cập nhật danh sách họ nghiệm thỏa mãn và giữ lại tọa độ các điểm bị loại để Driver TikZ đánh dấu gạch chéo.

#### 4. Lọc nghiệm thuộc khoảng/đoạn $[a, b]$: `\TrigFilterDomain`
* **Cú pháp người dùng:**
  ```latex
  \TrigFilterDomain[interval = {[0, 2pi]}]{<final-payload-id>}{<domain-payload-id>}
  ```
* **Các lệnh hiển thị kết quả phương trình:**
  * `\TrigPrintSolutions{<payload-id>}`: In công thức họ nghiệm chuẩn LaTeX (dùng dấu ngoặc vuông `[` khi có nhiều họ nghiệm).
  * `\TrigCountDomainRoots{<domain-payload-id>}[\macro]`: Trả về số lượng nghiệm trong đoạn (ví dụ `4`).
  * `\TrigPrintDomainRoots{<domain-payload-id>}`: Liệt kê chi tiết các nghiệm thỏa mãn trong đoạn theo thứ tự tăng dần: $x \in \left\{ \frac{\pi}{6};\; \frac{5\pi}{6};\; \frac{7\pi}{6};\; \frac{11\pi}{6} \right\}$.

### 4.3. Nhóm Lệnh 3: Driver Vẽ Đường Tròn Lượng Giác TikZ (`fasttrig-tikz-driver.sty`)

Giải phóng hoàn toàn giáo viên khỏi việc tính toán $\cos, \sin$ và đặt nhãn góc thủ công khi vẽ đường tròn lượng giác:

#### 1. Vẽ đường tròn lượng giác trọn gói: `\TrigTikzUnitCircle`
* **Cú pháp:**
  ```latex
  \TrigTikzUnitCircle[
    radius = 2.6cm,              % Bán kính đường tròn đơn vị
    axes = true,                 % Vẽ trục cos (Ox) và trục sin (Oy)
    axis-labels = {\cos x, \sin x}, % Nhãn trục chuẩn SGK mới
    quadrants = true,            % Hiển thị mờ số góc phần tư I, II, III, IV
    show-special-angles = false, % Bật/tắt các vạch chia góc đặc biệt 30, 45, 60 độ
    show-projections = true,     % Kẻ nét đứt gióng xuống trục cos và sin
    label-angles = true,         % Tự động đặt nhãn góc (vd: \frac{\pi}{6}) hướng ra ngoài tâm
    connect-polygon = true       % Nối các điểm ngọn thành đa giác đều minh họa tính đối xứng!
  ]{<payload-id>}
  ```

#### 2. Các lệnh vẽ thành phần rời (cho người dùng tùy biến sâu trong `tikzpicture`):
* `\TrigTikzBaseCircle[<opts>]{<radius>}`: Vẽ đường tròn đơn vị, gốc $O$, điểm gốc $A(1;0)$ và hai trục $\cos, \sin$.
* `\TrigTikzDirectedArc[<opts>]{<start-angle>}{<end-angle>}`: Vẽ **cung lượng giác có mũi tên định hướng** (chiều dương ngược chiều kim đồng hồ, chiều âm cùng chiều kim đồng hồ, hỗ trợ cả góc quay lớn hơn $2\pi$ dạng đường xoắn ốc minh họa số vòng quay!).
* `\TrigTikzPlotPoints[<opts>]{<payload-id>}`: Chấm tròn màu `cnAccent` cho các điểm nghiệm nhận (`accepted`) và tự động vẽ dấu gạch chéo `×` màu `cnWarn` cho các điểm bị loại (`excluded`).
* `\TrigTikzAxisLines[<opts>]{<func: sin|cos|tan|cot>}{<value>}`: Vẽ đường thẳng cắt đường tròn lượng giác (ví dụ đường thẳng ngang $y = \frac{1}{2}$ hoặc đường thẳng đứng $x = -\frac{\sqrt{2}}{2}$, hoặc trục $\tan$/$\cot$ tiếp tuyến tại $A(1;0)$ và $B(0;1)$).

---

## 5. VÍ DỤ THỰC TẾ MINH HỌA SỨC MẠNH API (END-TO-END WORKFLOW)

Dưới đây là một bài toán Phương trình Lượng giác Lớp 11 điển hình (có điều kiện xác định, hợp nghiệm, đếm nghiệm trên đoạn và minh họa trên đường tròn lượng giác) được xử lý tự động chỉ bằng **8 dòng lệnh**:

```latex
\documentclass{article}
\usepackage{cornellnote}
\usepackage{fasttrig}
\usepackage{fasttrig-tikz-driver}

\begin{document}

% 1. Giải phương trình cơ bản: sin(3x) = sin(x) => họ nghiệm x = k*pi và x = pi/4 + k*pi/2
\TrigCombineRoots[var = x, k = k]{
  k*pi,
  pi/4 + k*pi/2
}{hopNghiem}

% 2. Loại nghiệm vi phạm điều kiện xác định cos(x) != 0 (x != pi/2 + k*pi)
\TrigExcludeRoots[var = x, k = k]{hopNghiem}{
  pi/2 + k*pi
}{nghiemCuoi}

% 3. Lọc các nghiệm thuộc đoạn [0; 2pi]
\TrigFilterDomain[interval = {[0, 2pi]}]{nghiemCuoi}{nghiemDoan}

% 4. Xuất lời giải tự động và vẽ đường tròn lượng giác vào khung CornellGeoSplit
\CornellGeoSplit{
  \TrigTikzUnitCircle[
    radius = 2.4cm,
    show-projections = true,
    connect-polygon = true
  ]{nghiemCuoi}
}{
  \textbf{Lời giải chi tiết:}
  \begin{itemize}
    \item Sau khi hợp nghiệm và đối chiếu điều kiện xác định ($\times$ là các điểm bị loại), 
          phương trình có họ nghiệm:
          \[ \TrigPrintSolutions{nghiemCuoi} \]
    \item Trên đoạn $[0; 2\pi]$, phương trình có đúng \textbf{\TrigCountDomainRoots{nghiemDoan}} nghiệm là:
          \[ \TrigPrintDomainRoots{nghiemDoan} \]
  \end{itemize}
}

\end{document}
```

---

## 6. LỘ TRÌNH PHÁT TRIỂN & KIỂM THỬ (`fastTrig` v1.0)

* [ ] **Giai đoạn 1 — Lõi Số học Góc `RatPi` & Bảng Giá trị Căn thức (`L0`–`L3`):**
  * Cài đặt số học phân số của $\pi$, chuẩn hóa góc về $[0, 2\pi)$ và $(-\pi, \pi]$, cùng bảng giá trị lượng giác chính xác cho mọi bội của $\frac{\pi}{12}$.
  * *Test:* Kiểm chứng $\sin\left(-\frac{7\pi}{6}\right) = \frac{1}{2}$, $\tan\left(\frac{5\pi}{4}\right) = 1$, $\tan\left(\frac{\pi}{2}\right) = \text{undefined}$, và quy đổi độ $\leftrightarrow$ radian.
* [ ] **Giai đoạn 2 — Bộ giải PT Cơ bản & Thuật toán Hợp/Loại nghiệm (`L4`–`L5`):**
  * Cài đặt giải phương trình lượng giác cơ bản, thuật toán gộp họ nghiệm cách đều trên đường tròn đơn vị (`RootCombiner`), loại nghiệm theo ĐKXĐ (`DomainFilter`), và đếm nghiệm trên đoạn $[a, b]$.
  * *Test:* Kiểm chứng 20 bài toán hợp/loại nghiệm lượng giác kinh điển trong đề thi THPT Quốc gia (bao gồm các trường hợp 3 họ nghiệm gộp thành 1 họ chu kỳ $\frac{\pi}{3}$, và trường hợp loại nghiệm làm tách họ nghiệm).
* [ ] **Giai đoạn 3 — Giao diện Người dùng & Drivers (`L6` + `Drivers`):**
  * Hoàn thiện lớp bọc CamelCase `\Trig...`, driver bảng `\TrigPrintValueTable`, và driver TikZ `\TrigTikzUnitCircle` (hỗ trợ cung xoắn ốc định hướng, trục $\tan/\cot$, và tự động chuyển màu sang `classicbw` khi nhúng trong `cornellnote.sty`).