# KIẾN TRÚC HỆ THỐNG TÍNH TOÁN GIẢI TÍCH & PHÂN TÍCH HÀM SỐ (CALCULUS BACKEND) — PHIÊN BẢN 2

**Định danh hệ thống:** `FuncCompute` / `olympcalc`
**Phiên bản tài liệu:** v2 (2026-11-17)
**Thay thế:** `design/design-001_2026-11-17_architecture-blueprint.md` (v1 — giữ nguyên để đối chiếu)
**Nguồn yêu cầu:**

| Mã | Tệp | Phạm vi |
| :--- | :--- | :--- |
| `rev-001` | `reviews/rev-001_2026-11-17_vietnamese-function-typology.md` | Dạng toán hàm số Toán 12 & đề thi THPT Quốc gia |
| `rev-002` | `reviews/rev-002_2026-11-17_global-function-typology.md` | AP Calculus BC, IB Math AA HL, Cambridge A-Levels |
| `rev-003` | `reviews/rev-003_2026-11-17_curriculum-function-mapping.md` | Chương trình GDPT 2018 (Thông tư 32/2018/TT-BGDĐT), Lớp 8–12 |

**Nguyên tắc tối thượng (không đổi so với v1):** Strict Separation of Concerns — backend chỉ sinh dữ liệu toán học; `tikz`, `pgfplots`, `tkz-tab` là các lớp tiêu thụ độc lập qua Payload Contracts.

---

## 0. TÓM TẮT THAY ĐỔI SO VỚI v1

Ba bản review cho thấy v1 (4 module, thuần số trị) không đủ cho phần lớn dạng toán được yêu cầu. Các thay đổi kiến trúc chính:

| # | v1 | v2 | Lý do (nguồn) |
| :--- | :--- | :--- | :--- |
| 1 | Thuần số trị: mọi đạo hàm đều qua sai phân FDM | **Lai Symbolic + Numerical**: thêm `Core.Symbolic` (đạo hàm hình thức, đại số đa thức, số hữu tỉ chính xác); FDM chỉ còn là phương án dự phòng | rev-003 §3.1; rev-001 Nhóm 1 (`Alg.*`); rev-002 Taylor bậc ≤ 15 |
| 2 | `Core.Parser` giữ cả AST lẫn registry và cache | Tách `Core.ObjectStore` khỏi `Core.Parser` | rev-003 §3.2 (`Core.ObjectStore`); vi phạm SRP trong v1 |
| 3 | Chỉ có hàm một biến cho bởi biểu thức | Nhiều **loại đối tượng**: `expr`, `spline`, `accumulation`, `transform`, `composite`, `conic`; biểu thức hỗ trợ tham số và hai biến $F(x,y)$ | rev-002 §1.1, §3.3; rev-001 §1.1.B.4, §3.1.C; rev-003 Dạng 3 |
| 4 | Giới hạn/tiệm cận nằm trong `Core.Solver` | Module riêng `Core.DomainLimit` (điều kiện xác định, giới hạn, liên tục, tiệm cận) | rev-003 §3.2; rev-001 §2.1 |
| 5 | Không có tích phân | Thêm `Core.Integrator` (cầu phương, tích lũy, Riemann, Euler, trường hướng) | rev-002 §3; rev-003 Dạng 6 |
| 6 | 3 payload | Danh mục 17 payload có `schema_version`, tự chứa (không trỏ tới tên biến) | cả ba review |
| 7 | Bảng biến thiên thiếu giới hạn một phía, nút $\pm\infty$, khoảng không xác định | `VariationTablePayload` v2 đủ dữ liệu cho BBT 3 hàng chuẩn Việt Nam | rev-001 §2.2; rev-003 §2.3 |
| 8 | Chuỗi phụ thuộc tuyến tính 4 tầng | Đồ thị phụ thuộc phân tầng (DAG) 7 tầng, các đơn vị phân tích cùng tầng không phụ thuộc nhau | hệ quả của #1–#5 |
| 9 | Bộ giải Bisection + Newton | Bracket → **Brent** → Newton (đánh bóng), Watchdog ≤ 30 vòng; đa thức bậc ≤ 2 giải chính xác | rev-003 §3.1; rev-001 `Calc.HybridRootFinder` |
| 10 | Lộ trình 3 giai đoạn | Lộ trình 5 giai đoạn, API mở dần theo từng giai đoạn | khối lượng tính năng tăng |
| 11 | Tham số $m$ chỉ xuất hiện ở vế phải $f(x) = m$ | **Giải điều kiện theo tham số dạng ký hiệu**: đa thức hai biến $(x, m)$ trong `Core.Symbolic` + đơn vị `Analysis.ParamCondition` trả về tập nghiệm $m$ chính xác | rev-001 §1.1.B, §1.2, §2.1.C |

### Các điểm mâu thuẫn giữa review và cách v2 xử lý

1. **`Export.TkzTabCompatibility` (rev-001) và `Solid Projection` (rev-002) đòi backend sinh dữ liệu gắn với giao diện.** Điều này trái nguyên tắc SoC. v2 đặt cả hai ở **tầng Driver** (ngoài lõi): lõi xuất dữ liệu ngữ nghĩa (`local_maximum`, `pole`, bán kính thiết diện), driver ánh xạ sang `+ / y`, `D`, `\tkzTabVar`, hoặc elip hình chiếu.
2. **Ký hiệu hiển thị trong payload** (`+H`, `||`, `gach_cheo` trong rev-001). v2 dùng enum ngữ nghĩa; bảng ánh xạ sang ký hiệu `tkz-tab` nằm ở §4.2.
3. **Sai số đạo hàm số trị:** v1 yêu cầu $\le 10^{-6}$, rev-001 yêu cầu $\le 10^{-7}$. v2 lấy $10^{-7}$ và sửa bước sai phân (xem §2.5) vì với $h = 10^{-5}$ của v1, sai số làm tròn của $f''$ vào cỡ $\varepsilon/h^2 \approx 10^{-6}$ — không đạt được ngưỡng này.
4. **Tên lệnh khởi tạo:** rev-003 dùng `\olympcalc_func_new:n`, v1 dùng `\olympcalc_function_new:n`. v2 giữ tên của v1.
5. **Taylor bậc ≤ 15 (rev-002) bằng đạo hàm hình thức lặp** sẽ làm biểu thức phình theo cấp số nhân. v2 tính hệ số Taylor bằng **số học chuỗi lũy thừa cắt cụt** trên AST (§2.4), không lặp đạo hàm.
6. **Bài toán "tìm $m$ để…" (rev-001 §1.1.B, §1.2, §2.1.C)** đòi giải điều kiện theo tham số nằm trong hệ số. v2 **đưa vào phạm vi** nhưng không dựng CAS tổng quát: mọi dạng toán được quy về một hệ đẳng thức/bất đẳng thức **đa thức một ẩn $m$**, giải bằng bảng xét dấu (§2.4, §2.9 `ParamCondition`). Các giới hạn của cách tiếp cận này nêu ở §7.

---

## 1. KIẾN TRÚC TỔNG THỂ

```
 L6  ┌──────────────────────────────────────────────────────────────────────────┐
     │  Integration API — olympcalc-api.sty (l3keys)                            │
     └────────────────────────────────────┬─────────────────────────────────────┘
 L5  ┌────────────────────────────────────▼─────────────────────────────────────┐
     │  Core.Exporter — đóng gói Payload chuẩn hóa, có schema_version           │
     └────────────────────────────────────┬─────────────────────────────────────┘
 L4  ┌────────────────────────────────────▼─────────────────────────────────────┐
     │  Core.Analysis.* — các đơn vị phân tích độc lập với nhau                 │
     │  Variation │ Optimum │ Tangent │ Parametric │ Transform │ Linear         │
     │  Measure   │ Kinematics │ Series │ Numerics │ Conic │ ParamCondition     │
     └───────┬──────────────────┬──────────────────────┬────────────────────────┘
 L3  ┌───────▼───────┐  ┌───────▼──────────┐  ┌────────▼─────────┐
     │  Core.Solver  │  │ Core.DomainLimit │  │ Core.Integrator  │
     └───────┬───────┘  └───────┬──────────┘  └────────┬─────────┘
 L2  ┌───────▼──────────────────▼──────┐  ┌────────────▼─────────────────────────┐
     │  Core.Evaluator                 │◄─┤  Core.Symbolic                       │
     │  (định giá, lấy mẫu, FDM)       │  │  (đạo hàm hình thức, đa thức, chuỗi) │
     └───────┬─────────────────────────┘  └────────────┬─────────────────────────┘
 L1  ┌───────▼─────────────────────────┐  ┌────────────▼─────────────────────────┐
     │  Core.ObjectStore               │◄─┤  Core.Parser                         │
     │  (registry, cache, vòng đời)    │  │  (lexing, AST, phân loại hàm)        │
     └───────┬─────────────────────────┘  └────────────┬─────────────────────────┘
 L0  ┌───────▼───────────────────────────────────────────▼───────────────────────┐
     │  Core.Kernel — số học dấu phẩy động, số hữu tỉ chính xác, dung sai       │
     └──────────────────────────────────────────────────────────────────────────┘

 Ngoài lõi (tiêu thụ Payload qua API L6, không được lõi biết tới):
     Driver.TikZ │ Driver.TkzTab │ Driver.Projection │ Driver.JSON
```

**Quy tắc phụ thuộc bất biến**

- Module ở tầng $L_k$ chỉ được gọi module ở tầng $L_j$ với $j < k$, hoặc module cùng tầng theo đúng mũi tên vẽ ngang trong sơ đồ (`Parser → ObjectStore`, `Symbolic → Evaluator` là hai ngoại lệ duy nhất).
- Các đơn vị `Core.Analysis.*` **không gọi lẫn nhau**. Khi một đơn vị cần kết quả của đơn vị khác (ví dụ `Parametric` cần danh sách cực trị), nó đọc từ cache của `Core.ObjectStore`; nếu chưa có, `Core.Exporter` điều phối thứ tự tính.
- Không module lõi nào chứa từ khóa của `tikz`, `tkz-tab`, `pgfplots`, mã màu hay kích thước hiển thị.
- Driver chỉ dùng lệnh công khai `\olympcalc_...`; không dùng lệnh `\__olympcalc_...`.

---

## 2. ĐẶC TẢ MODULE LÕI

### 2.1. `Core.Kernel` (`olympcalc-kernel`) — L0

- **Trách nhiệm:** Trừu tượng hóa số học để các tầng trên không phụ thuộc engine.
- **Phạm vi:**
  - Số thực: bao bọc `l3fp`. Khi chạy LuaLaTeX có thể chuyển sang nhân Lua (`backend = lua`) cho các vòng lặp nặng (lấy mẫu, cầu phương); kết quả hai nhân phải khớp trong dung sai cấu hình.
  - Số hữu tỉ chính xác `Rat` (tử/mẫu nguyên, tự rút gọn): cộng, trừ, nhân, chia, so sánh. Phục vụ hệ số góc, hệ số đa thức, Viète (rev-003 §3.1).
  - Giá trị mở rộng: `+infinity`, `-infinity`, `undefined` là các hằng hạng nhất, mọi module phải truyền qua chứ không báo lỗi.
  - Bảng dung sai tập trung: `tol_root`, `tol_zero`, `tol_equal`, `fdm_step_1`, `fdm_step_2`, `max_iter = 30`.
- **Ranh giới:** Không biết khái niệm "hàm số".

### 2.2. `Core.Parser` (`olympcalc-parser`) — L1

- **Trách nhiệm:** Biến chuỗi biểu thức thành AST đã kiểm tra hợp lệ và phân loại.
- **Phạm vi:**
  - Toán tử: `+ - * / ^`, dấu âm một ngôi, ngoặc, nhân ngầm định (`2x`).
  - Hàm sơ cấp theo rev-003 Mục III.4.b: `sqrt`, căn bậc $n$, $x^\alpha$, `sin cos tan cot`, `exp`, `a^x`, `ln`, `log` cơ số bất kỳ, `abs`.
  - Biến: một biến độc lập (mặc định `x`, đổi qua khóa `var`), biến thứ hai cho $F(x,y)$ của phương trình vi phân, và danh sách **tham số** khai báo qua khóa `params` (ví dụ `m`).
  - **Phân loại hàm** gắn vào AST: `linear`, `polynomial`, `rational`, `algebraic` (có căn), `trig`, `exp_log`, `mixed`. Nhãn này quyết định đường xử lý symbolic hay numerical ở các tầng trên.
  - Báo lỗi cú pháp có vị trí ký tự.
- **Ranh giới:** Không lưu trữ, không tính giá trị, không đạo hàm.

### 2.3. `Core.ObjectStore` (`olympcalc-store`) — L1

- **Trách nhiệm:** Vòng đời đối tượng và bộ nhớ đệm (tách từ `Core.Parser` của v1).
- **Loại đối tượng (`kind`):**

| `kind` | Định nghĩa bởi | Đạo hàm | Nguồn yêu cầu |
| :--- | :--- | :--- | :--- |
| `expr` | Biểu thức giải tích | Symbolic | v1, rev-003 |
| `spline` | Các mốc $(x_k, y_k, m_k)$, nội suy Hermite bậc 3, liên tục $C^1$ | Đạo hàm đa thức từng đoạn | rev-002 `Global.HermiteSpline` |
| `piecewise_linear` | Các đỉnh $(x_k, y_k)$ — thường dùng cho đồ thị $f'$ cho trước | Từng đoạn, không xác định tại đỉnh | rev-002 §1.1 |
| `accumulation` | Đối tượng nguồn $g$ và điều kiện đầu $f(x_0) = y_0$: $f(x) = y_0 + \int_{x_0}^{x} g$ | Chính là $g$ | rev-002 `Global.AccumulationSolver` |
| `transform` | Đối tượng nguồn và toán tử `abs_y` / `abs_x` | Theo nguồn, kèm điểm gãy | rev-001 `Trans.AbsY`, `Trans.AbsX` |
| `composite` | Hai đối tượng $f$, $u$: $g = f \circ u$ | Quy tắc dây chuyền $u'(x)\,f'(u(x))$ | rev-001 §1.1.B.4, §3.1.B |
| `conic` | Loại và tham số chuẩn tắc của Elip / Hypebol / Parabol | Không áp dụng (không phải hàm số) | rev-003 Lớp 10 |

- **Tham số:** Đối tượng `expr` có tham số ở một trong hai trạng thái. *Đã gán* (`\olympcalc_function_set_params:nn`): dùng được với mọi lệnh. *Chưa gán* (họ hàm $f(x; m)$): chỉ dùng được với `Analysis.ParamCondition`; các lệnh số trị báo lỗi rõ ràng.
- **Cache:** Mỗi thuộc tính dẫn xuất (AST đạo hàm cấp 1, cấp 2, mảng hệ số, miền xác định, nghiệm, điểm tới hạn, tiệm cận…) được tính lười và lưu theo khóa. Thay đổi biểu thức, miền khảo sát hoặc **giá trị tham số** làm vô hiệu toàn bộ cache của đối tượng và của mọi đối tượng dẫn xuất từ nó (`transform`, `composite`, `accumulation`). ObjectStore giữ danh sách phụ thuộc ngược để lan truyền việc này.
- **Ranh giới:** Không tự tính thuộc tính nào; chỉ cất và trả.

### 2.4. `Core.Symbolic` (`olympcalc-symbolic`) — L2 *(mới)*

- **Trách nhiệm:** Mọi thao tác chính xác trên AST và trên đa thức.
- **Phạm vi:**
  - **Đạo hàm hình thức** cho mọi nút AST ở §2.2, kèm rút gọn nhẹ (gộp hằng, bỏ `0 +`, `1 *`). Kết quả là AST mới, dùng cho cả tính toán lẫn trình bày lời giải (rev-003 §3.1).
  - **Trích xuất đa thức:** từ AST loại `polynomial` / `rational` ra mảng hệ số `Rat` của tử $P(x)$ và mẫu $Q(x)$.
  - **Đại số đa thức:** cộng, nhân, chia có dư (`Alg.PolyDivision`), ƯCLN (`Alg.RootCancellation` — khử nghiệm chung của tử và mẫu), biệt thức và dấu hệ số bậc hai (`Alg.QuadraticDiscriminant`), tổng–tích nghiệm và các biểu thức đối xứng $x_1^2 + x_2^2$, $(x_1 - x_2)^2$ (`Alg.VieteEngine`).
  - **Đa thức có hệ số phụ thuộc tham số (`PolyM`):** hệ số của $x^k$ là một đa thức một biến $m$ với hệ số `Rat`. Đây là kiểu hệ số **duy nhất** của tầng đa thức — đa thức không tham số là trường hợp hệ số bậc 0 theo $m$ — nên chia đa thức, biệt thức, Viète, đạo hàm theo $x$ đều chạy chung một mã. Phép chia cho hệ số chứa $m$ cho kết quả dạng phân thức theo $m$ (cặp tử/mẫu `PolyM`), kèm điều kiện mẫu $\neq 0$.
  - **Nhận diện suy biến bậc:** khi tham số đã gán, hệ số cao nhất bằng 0 thì hạ bậc và phân loại lại. Khi tham số chưa gán, trả về danh sách **trường hợp**: mỗi trường hợp gồm điều kiện trên $m$ (ví dụ $a(m) = 0$, $a(m) \neq 0$) và đa thức tương ứng (rev-001 §1.1.B.1).
  - **Chuỗi lũy thừa cắt cụt:** lan truyền hệ số Taylor đến bậc $n \le 15$ qua AST bằng các quy tắc nhân/chia/hợp chuỗi. Cho ra $a_k = f^{(k)}(x_0)/k!$ mà không cần dựng AST của $f^{(k)}$.
  - **Công thức đóng theo họ hàm:** đường thẳng qua hai cực trị của hàm bậc ba (phần dư của $f : f'$); tam giác cực trị của hàm trùng phương (vuông cân $b^3 + 8a = 0$, đều $b^3 + 24a = 0$, diện tích, góc, bán kính ngoại tiếp — rev-001 §1.2.B); tiệm cận xiên của phân thức bậc 2/1 (thương của phép chia).
- **Ranh giới:** Không lặp số trị, không dò nghiệm. Đối tượng không có AST (`spline`, `piecewise_linear`) không đi qua module này.

### 2.5. `Core.Evaluator` (`olympcalc-evaluator`) — L2

- **Trách nhiệm:** Định giá và lấy mẫu; phi trạng thái.
- **Phạm vi:**
  - $f(x)$ cho mọi `kind`; trả `undefined` ngoài miền xác định thay vì lỗi.
  - $f'(x)$, $f''(x)$: ưu tiên định giá AST đạo hàm từ `Core.Symbolic`. **Dự phòng FDM** trung tâm bậc 4 chỉ dùng khi không có AST, với bước riêng cho từng cấp: `fdm_step_1` $\approx 10^{-3}$ cho $f'$, `fdm_step_2` $\approx 10^{-2}$ cho $f''$ (cân bằng sai số cắt cụt $O(h^4)$ và sai số làm tròn $\varepsilon/h$, $\varepsilon/h^2$ trên số 16 chữ số), nhân với $\max(1, |x|)$.
  - Định giá $F(x, y)$ hai biến.
  - Lấy mẫu đều và **lấy mẫu thích nghi** theo độ cong (sai phân bậc hai của ba điểm liên tiếp), có trần số điểm; nhận danh sách điểm ngắt từ bên ngoài để tách nhánh.
- **Ranh giới:** Không phán đoán nghiệm, tiệm cận hay mục đích của luồng tọa độ.

### 2.6. `Core.Solver` (`olympcalc-solver`) — L3

- **Trách nhiệm:** Giải phương trình một ẩn $F(x) = 0$ trên một miền.
- **Phạm vi:**
  - Đa thức bậc 1, 2: nghiệm chính xác qua `Rat` và biệt thức; nghiệm hữu tỉ của đa thức bậc cao hơn qua thử ước rồi hạ bậc.
  - Tổng quát: quét khoanh vùng trên lưới (tách tại điểm kỳ dị) → Brent trên khoảng đổi dấu → một đến hai bước Newton để đánh bóng. Dừng cứng sau `max_iter = 30`.
  - **Nghiệm bội chẵn** (không đổi dấu): dò qua nghiệm của $F'$ rồi kiểm tra $|F| <$ `tol_zero`. Mỗi nghiệm trả kèm cờ `multiplicity_parity` ∈ {`odd`, `even`} — cần cho định lý đếm cực trị của $|f|$ và cho tiếp điểm.
  - Khử trùng nghiệm theo `tol_equal`; sắp tăng dần.
- **Ranh giới:** Không biết $F$ là gì (hàm gốc, đạo hàm, hiệu hai hàm hay phương trình tiếp xúc). Việc dựng $F$ thuộc tầng L4.

### 2.7. `Core.DomainLimit` (`olympcalc-domain`) — L3 *(mới)*

- **Trách nhiệm:** Tập xác định, giới hạn, liên tục, tiệm cận.
- **Phạm vi:**
  - Quét AST thu ràng buộc: mẫu $\neq 0$, biểu thức dưới căn bậc chẵn $\ge 0$, đối số lôgarit $> 0$, `tan`/`cot`. Giải ràng buộc bằng `Core.Solver`, trả về hợp các khoảng với cờ đóng/mở từng đầu mút.
  - Giới hạn một phía tại $x_0$: với hàm hữu tỉ suy từ mảng hệ số sau khi khử nhân tử chung; còn lại dùng dãy $x_0 \pm \epsilon$ ($\epsilon = 10^{-5}, 10^{-7}, 10^{-9}$) và kiểm tra xu hướng hội tụ / phân kỳ.
  - Giới hạn tại vô cực, **tính riêng cho $+\infty$ và $-\infty$** (bắt buộc với hàm căn thức có hai tiệm cận ngang khác nhau — rev-001 §2.1.D): hữu tỉ so bậc; còn lại ngoại suy trên dãy $x = \pm 10^k$.
  - Phân loại từng điểm đặc biệt: `continuous`, `removable`, `jump`, `infinite`, `cusp`, `vertical_tangent` (hai loại cuối: hàm liên tục nhưng $f' \to \pm\infty$, ví dụ $x^{1/3}$, $x^{2/3}$ — rev-002 §1.1).
  - Tiệm cận: đứng (kèm hướng $\pm\infty$ mỗi phía), ngang, xiên — mỗi đường ghi rõ áp dụng cho phía `plus`, `minus` hay `both`.
- **Ranh giới:** Không xét đạo hàm bằng 0, không lập bảng.

### 2.8. `Core.Integrator` (`olympcalc-integrator`) — L3 *(mới)*

- **Trách nhiệm:** Tích phân xác định và các sơ đồ số trị liên quan.
- **Phạm vi:**
  - Cầu phương: Simpson thích nghi làm mặc định, Gauss–Kronrod 7–15 khi dùng nhân Lua. Tự tách đoạn tại các điểm ngắt được truyền vào. Đa thức và `spline` tích phân chính xác theo hệ số.
  - Hàm tích lũy: sinh bảng $(x_i, \int_{x_0}^{x_i} g)$ một lượt để `accumulation` định giá nhanh.
  - Tổng Riemann: `left`, `right`, `midpoint`, `trapezoid` với $n$ khoảng đều; trả tổng và hình học từng ô.
  - Euler cho $y' = F(x, y)$, $y(x_0) = y_0$, bước $h$: dãy điểm $(x_n, y_n)$.
  - Trường hướng: lưới $(x_i, y_j)$ với hệ số góc $F(x_i, y_j)$; `undefined` nếu không xác định.
- **Ranh giới:** Không tự tìm giao điểm hay điểm đổi dấu — nhận chúng như đầu vào.

### 2.9. `Core.Analysis.*` (`olympcalc-analysis-*`) — L4

Mỗi đơn vị là một tệp riêng, kiểm thử riêng, chỉ dùng L0–L3.

| Đơn vị | Trách nhiệm | Đáp ứng |
| :--- | :--- | :--- |
| `Variation` | Điểm tới hạn ($f' = 0$ hoặc $f'$ không xác định); phân loại cực đại / cực tiểu / điểm dừng không cực trị theo đổi dấu $f'$; dấu $f'$ trên từng khoảng bằng điểm thử; điểm uốn và khoảng lồi/lõm theo dấu $f''$ | rev-001 `Calc.CriticalPointsExtractor`, `Calc.InflectionPointFinder`; rev-002 `Global.InflectionTracker`, `Global.ConcavityClassifier`; rev-003 `Core.DerivativeAndExtrema` |
| `Optimum` | GTLN/GTNN toàn cục trên đoạn $[a,b]$ (so sánh đầu mút và điểm tới hạn) hoặc trên khoảng mở (dùng thêm giới hạn tại đầu mút, ghi rõ đạt được hay không) | rev-001 §1.1.B.3; rev-003 Practical Optimization; rev-002 §2.1 |
| `Tangent` | Tại điểm $x_0$; theo hệ số góc $k$ (giải $f'(x) = k$); qua điểm ngoài $A$ (giải $f(x) - f'(x)(x - x_A) - y_A = 0$) | rev-001 `Tangent.Solver` |
| `Parametric` | Phân hoạch phổ $f(x) = m$: mốc gồm giá trị cực trị, tiệm cận ngang, giới hạn hữu hạn tại biên và tại cực; đếm nghiệm trên từng khoảng và tại từng mốc; hỗ trợ vế phải bậc nhất $\alpha m + \beta$ | rev-001 `Param.SpectrumPartition`, §3.1.A |
| `Transform` | Dựng lại tô-pô cho `abs_y`, `abs_x`; đếm cực trị của $\lvert f\rvert$ theo $N = a + b$ ($b$ chỉ tính nghiệm bội lẻ); đường ống tương giao hai lớp cho `composite`: giải $f(u) = m$ rồi $u(x) = u_i$ | rev-001 §1.2.C, §3.1.B, §3.1.C |
| `Linear` | Hai đường thẳng: `intersecting`, `parallel`, `coincident`, cờ `perpendicular`; giao điểm bằng `Rat`. Giao điểm tổng quát $f \cap g$ qua $h = f - g$; bảng giá trị | rev-003 `Core.IntersectionAndSlope`, Value Table |
| `Measure` | Diện tích giữa hai đồ thị (tự tách tại giao điểm trong $(a,b)$); thể tích tròn xoay quanh $y = k$ (đĩa, vòng đệm) và quanh $x = h$ (vỏ trụ); thể tích theo thiết diện $S(x)$; độ dài cung; diện tích mặt tròn xoay | rev-003 `Core.IntegralMeasure`; rev-002 Nhóm 3 |
| `Kinematics` | Bộ ba $s, v, a$ trên chung lưới $t$; thời điểm đổi chiều; độ dịch chuyển; tổng quãng đường $\int \lvert v\rvert$; khoảng `speeding_up` / `slowing_down` theo dấu $v \cdot a$ | rev-002 Nhóm 2 |
| `Series` | Đa thức Taylor/Maclaurin bậc $n \le 15$; chặn sai số Lagrange trên $[x_0 - r, x_0 + r]$ (cần $\max \lvert f^{(n+1)}\rvert$, lấy bằng chuỗi cắt cụt tại lưới điểm) | rev-002 `Global.TaylorGenerator`, `Global.LagrangeErrorEvaluator` |
| `Numerics` | Tổng Riemann kèm phán đoán `overestimate` / `underestimate` từ tính đơn điệu và lồi/lõm; quỹ đạo Euler; trường hướng | rev-002 §3.3 |
| `Conic` | Từ tham số chuẩn tắc suy ra tiêu điểm, tâm sai, đường chuẩn, đỉnh, trục, tiệm cận của Hypebol; tham số hóa để lấy mẫu | rev-003 Conic Sections |
| `ParamCondition` | Tìm tập giá trị $m$ thỏa một điều kiện đặt lên họ hàm $f(x; m)$ — chi tiết ở §2.9.1 | rev-001 §1.1.B, §1.2.A–B, §2.1.A, §2.1.C |

#### 2.9.1. `Analysis.ParamCondition` — giải điều kiện theo tham số

Đường ống ba bước, giống cách trình bày lời giải trong sách giáo khoa:

1. **Dịch điều kiện** (theo họ hàm và loại điều kiện) thành một hoặc nhiều *trường hợp*; mỗi trường hợp là một hệ các quan hệ $R_i(m) \mathrel{\square} 0$ với $\square \in \{=, \neq, >, \ge, <, \le\}$ và $R_i$ là đa thức hoặc phân thức theo $m$. Việc dựng $R_i$ (biệt thức, $S$, $P$, hệ số cao nhất, giá trị mẫu tại nghiệm tử…) do `Core.Symbolic` thực hiện trên `PolyM`.
2. **Giải từng quan hệ** bằng bảng xét dấu một biến: tìm nghiệm của tử và mẫu theo $m$ qua `Core.Solver` (chính xác với bậc ≤ 2 và nghiệm hữu tỉ, số trị với phần còn lại), xét dấu trên từng khoảng bằng điểm thử.
3. **Giao** các quan hệ trong một trường hợp, **hợp** các trường hợp → tập nghiệm là hợp các khoảng và điểm rời, đầu mút mang cờ đóng/mở và cờ `exact`.

Các loại điều kiện được hỗ trợ:

| `condition` | Họ hàm | Hệ quan hệ sinh ra |
| :--- | :--- | :--- |
| `monotone_on_R` (`increasing` / `decreasing`) | Bậc ba | $a > 0$ (hoặc $< 0$) và $\Delta'_{y'} \le 0$; cộng trường hợp suy biến $a = 0$ xét riêng |
| `monotone_on_domain` | Nhất biến, bậc 2/1 | Dấu của $ad - bc$; hoặc dấu tử số của $y'$ |
| `monotone_on_interval` | Nhất biến | Dấu $ad - bc$ và cực $-\frac{d}{c}$ nằm ngoài khoảng |
| `monotone_on_interval` | Bậc ba ($y'$ bậc hai) | So sánh nghiệm của $y'$ với đầu mút qua $\Delta$, $S$, $a \cdot y'(\alpha)$ |
| `monotone_on_interval` | Bất kỳ, $f'$ **bậc nhất theo $m$**: $f' = A(x) + m\,B(x)$, $B$ không đổi dấu trên khoảng | Cô lập tham số: $m \ge \max(-A/B)$ hoặc $m \le \min(-A/B)$; giá trị max/min lấy từ `Analysis.Optimum` trên đối tượng phụ $h = -A/B$ |
| `extrema_count` | Bậc ba, trùng phương, bậc 2/1 | $\Delta'_{y'} > 0$ hoặc $\le 0$; $ab < 0$ hoặc $\ge 0$ |
| `extrema_position` (`opposite_sides`, `both_positive`, `both_negative`, so với một mốc $\alpha$) | $y'$ bậc hai | $\Delta > 0$ kèm điều kiện dấu trên $S$, $P$ |
| `extrema_relation` | $y'$ bậc hai | $\Delta > 0$ và một hệ thức theo `S`, `P` do người dùng viết (ví dụ `S^2 - 2*P = 3`); có sẵn các tên tắt `sum_squares`, `abs_diff` |
| `extrema_triangle` (`right_isosceles`, `equilateral`, `area`, `angle`) | Trùng phương | $ab < 0$ và công thức đóng tương ứng ($b^3 + 8a = 0$, $b^3 + 24a = 0$, …) |
| `vertical_asymptote_count` | Phân thức, mẫu bậc ≤ 2 | Số nghiệm của mẫu ($\Delta$) và điều kiện mẫu khác 0 tại nghiệm của tử |
| `asymptote_rectangle_area` | Nhất biến | $\left\lvert \frac{d}{c} \cdot \frac{a}{c} \right\rvert = S_0$ |

Đơn vị này trả về cả **danh sách quan hệ trung gian** (không chỉ tập nghiệm cuối), để tầng trình bày có thể in từng bước lời giải. Điều kiện hoặc họ hàm không có trong bảng trả về trạng thái `unsupported` — không ước lượng bằng quét số trị.

### 2.10. `Core.Exporter` (`olympcalc-exporter`) — L5

- **Trách nhiệm:** Điều phối các đơn vị phân tích cần thiết cho một yêu cầu, rồi đóng gói thành payload.
- **Phạm vi:** Sắp thứ tự tô-pô các mốc; ghép giá trị, giới hạn và dấu; sinh chuỗi hiển thị chính xác (`x_display`) từ `Rat` hoặc căn bậc hai khi có, ngược lại làm tròn theo khóa `precision`; kiểm tra schema trước khi trả.
- **Ranh giới:** Không tự làm toán — nếu thiếu dữ liệu thì gọi L4/L3, không tính lại tại chỗ.

---

## 3. PAYLOAD CONTRACTS

### 3.1. Quy ước chung

- Mỗi payload là **một `prop` duy nhất, tự chứa**. Trường dạng danh sách là chuỗi các bản ghi `{ key = {value}, ... }` ngăn bởi dấu phẩy, đọc bằng `\clist_map_inline:nn` + `\keys_set:nn` hoặc bằng các hàm truy cập công khai. v1 lưu *tên* của các `seq` bên trong `prop`; cách đó bị bỏ vì payload hỏng khi biến được trỏ tới bị ghi đè hoặc ra khỏi nhóm.
- Mọi payload có `schema = { <tên> }` và `schema_version = { 2 }`.
- Giá trị số luôn đi theo cặp `*_val` (số máy đọc) và `*_display` (chuỗi toán học chính xác nếu có). Các giá trị đặc biệt: `+infinity`, `-infinity`, `undefined`.
- Enum dùng từ tiếng Anh ngữ nghĩa, không dùng ký hiệu hiển thị.
- Payload bất biến theo nghĩa: lõi không sửa payload sau khi trả; lần gọi sau sinh payload mới.

### 3.2. `VariationTablePayload` (v2)

```latex
schema = { variation_table },  schema_version = { 2 },
func   = { f },
nodes  = {
  { index = 1, x_val = { -infinity }, x_display = { -\infty },
    node_type = { infinite_boundary },
    limit_right_val = { -infinity } },
  { index = 2, x_val = { -1.0 }, x_display = { -1 },
    node_type = { local_maximum },
    fprime_state = { zero },
    f_val = { 2.0 }, f_display = { 2 },
    continuity = { continuous } },
  { index = 3, x_val = { 1.0 }, x_display = { 1 },
    node_type = { pole },
    fprime_state = { undefined },
    f_val = { undefined },
    limit_left_val = { -infinity }, limit_right_val = { +infinity },
    continuity = { infinite } },
  ...
},
intervals = {
  { left = 1, right = 2, is_defined = { true },
    fprime_sign = { +1 }, monotonicity = { strictly_increasing },
    concavity = { concave_down } },
  ...
}
```

| Trường | Giá trị |
| :--- | :--- |
| `node_type` | `infinite_boundary`, `domain_boundary_closed`, `domain_boundary_open`, `local_maximum`, `local_minimum`, `stationary_non_extremum`, `pole`, `removable`, `jump`, `cusp`, `vertical_tangent`, `user_split` |
| `fprime_state` | `zero`, `nonzero`, `undefined` |
| `continuity` | `continuous`, `removable`, `jump`, `infinite` |
| `limit_left_val`, `limit_right_val` | Có mặt khi `f_val` là `undefined` hoặc nút là biên; đủ để dựng hai nhánh hai bên tiệm cận đứng |
| `is_defined` | `false` cho khoảng nằm ngoài tập xác định (driver vẽ gạch chéo) |
| `monotonicity` | `strictly_increasing`, `strictly_decreasing`, `constant` |
| `concavity` | `concave_up`, `concave_down`, `none` — chỉ có khi yêu cầu `with_concavity`; khi đó điểm uốn được thêm làm nút `user_split` kèm `is_inflection = { true }` |

Điểm uốn không làm đổi dấu $f'$ nên mặc định **không** xuất hiện trong BBT 3 hàng.

### 3.3. `CurvePathPayload` (v2)

```latex
schema = { curve_path }, schema_version = { 2 },
curves = {
  { id = { f }, role = { primary },
    branches = {
      { x_min = { -5 }, x_max = { 1 },
        end_left = { finite }, end_right = { to_minus_infinity },
        points = { {-5.000000}{-0.200000} {-4.900000}{-0.204081} ... } },
      { ... }
    } },
  { id = { P3 }, role = { taylor }, branches = { ... } }
}
```

- Một payload chứa **nhiều đường** trên cùng lưới hoành độ khi cần: $f$ cùng $P_1, P_3, P_5$; bộ ba $s, v, a$.
- `end_left` / `end_right` ∈ {`finite`, `open_hole`, `to_plus_infinity`, `to_minus_infinity`}: driver biết cách kết thúc nét mà không phải đoán.
- Nhánh bị cắt theo cửa sổ `y_clip` nếu được yêu cầu, để tọa độ không vượt giới hạn kích thước của TeX.

### 3.4. `ParametricSpectrumPayload` (v2)

Giữ cấu trúc bản ghi `interval` / `point` của v1, bổ sung:

- `boundary_kind` cho bản ghi `point`: `extremum_value`, `horizontal_asymptote`, `boundary_limit`, `endpoint_value`.
- `attained` ∈ {`true`, `false`}: mức $m$ bằng tiệm cận ngang hoặc bằng giới hạn tại biên mở không sinh nghiệm tại nhánh đó.
- `details` mỗi nghiệm: `branch`, `type` ∈ {`single`, `tangent_double`}.
- `rhs = { alpha, beta }` khi phương trình là $f(x) = \alpha m + \beta$; các mốc đã được quy đổi về $m$.

### 3.5. Các payload còn lại

| Payload | Nội dung chính |
| :--- | :--- |
| `SpecialPointsPayload` | Giao với $Oy$, nghiệm (kèm `multiplicity_parity`), cực trị, điểm uốn, giao điểm với hàm khác |
| `AsymptotePayload` | Danh sách `vertical` ($x_0$, hướng trái/phải), `horizontal` ($y_0$, phía), `oblique` ($a$, $b$, phía); tâm đối xứng nếu có |
| `DomainPayload` | Hợp các khoảng với cờ đóng/mở; danh sách điểm loại trừ và phân loại |
| `ValueTablePayload` | Cặp $(x_i, f(x_i))$ dạng chính xác và thập phân |
| `FunctionSummaryPayload` | Loại hàm, tập xác định, chẵn/lẻ, chu kỳ, khoảng đơn điệu, biểu thức $f'$ dạng chuỗi |
| `TangentPayload` | Danh sách tiếp tuyến: tiếp điểm, hệ số góc, hệ số tự do; `count` |
| `OptimumPayload` | `max_val`, `max_at`, `min_val`, `min_at`, `attained` |
| `LinePairPayload` | `relation`, `perpendicular`, giao điểm |
| `RegionPayload` | Giá trị diện tích; danh sách miền con, mỗi miền là một đa giác khép kín và dấu của $f - g$ |
| `SolidPayload` | Thể tích, phương pháp, trục quay; đường sinh; danh sách thiết diện đại diện (vị trí, bán kính trong/ngoài, hoặc bán kính và chiều cao vỏ trụ) — **dữ liệu không gian, chưa chiếu** |
| `ArcPayload` | Độ dài cung; diện tích mặt tròn xoay nếu yêu cầu |
| `KinematicsPayload` | Thời điểm đổi chiều, độ dịch chuyển, tổng quãng đường, danh sách khoảng với trạng thái; đường cong đi kèm qua `CurvePathPayload` |
| `TaylorPayload` | Tâm, bậc, mảng hệ số, chuỗi hiển thị của $P_n$, chặn sai số Lagrange |
| `RiemannPayload` | Phương pháp, $n$, tổng, giá trị tích phân tham chiếu, `estimate_bias`, danh sách ô (4 đỉnh mỗi ô) |
| `ODEPayload` | Dãy điểm Euler; và/hoặc lưới trường hướng (điểm, hệ số góc) |
| `ConicPayload` | Loại, tâm, tiêu điểm, tâm sai, đường chuẩn, đỉnh, bán trục, tiệm cận; đường cong đi kèm qua `CurvePathPayload` |
| `ParamConditionPayload` | Xem §3.6 |

### 3.6. `ParamConditionPayload`

```latex
schema = { param_condition }, schema_version = { 2 },
func = { f }, param = { m }, condition = { vertical_asymptote_count },
status = { solved },                      % solved | empty | all_reals | unsupported
cases = {
  { when = { always },
    relations = {
      { expr_display = { m^2 - m - 2 }, relation = { > }, origin = { discriminant_of_denominator } },
      { expr_display = { 3 - m },       relation = { != }, origin = { denominator_at_numerator_root } }
    } }
},
solution = {
  { type = { interval }, min_val = { -infinity }, max_val = { -1.0 }, max_display = { -1 },
    min_closed = { false }, max_closed = { false }, exact = { true } },
  { type = { interval }, min_val = { 2.0 }, min_display = { 2 }, max_val = { 3.0 }, max_display = { 3 },
    min_closed = { false }, max_closed = { false }, exact = { true } },
  { type = { interval }, min_val = { 3.0 }, min_display = { 3 }, max_val = { +infinity },
    min_closed = { false }, max_closed = { false }, exact = { true } }
}
```

- `cases.when` ghi điều kiện phân nhánh (`always`, hoặc một quan hệ như $a(m) = 0$) để trình bày lời giải có xét trường hợp.
- `origin` là enum ngữ nghĩa cho biết quan hệ đến từ đâu; driver trình bày tự chọn lời dẫn.
- `exact = { false }` khi đầu mút là nghiệm số trị của đa thức bậc ≥ 3 theo $m$ không có nghiệm hữu tỉ; khi đó `*_display` là số thập phân làm tròn.

---

## 4. INTEGRATION API (L6)

### 4.1. Hợp đồng lệnh công khai

Mọi lệnh truy vấn có dạng `\olympcalc_get_<tên>:nN { <keys> } <biến prop nhận payload>`.

| Lệnh | Khóa chính | Payload |
| :--- | :--- | :--- |
| `\olympcalc_function_new:n` | `name`, `expr`, `var`, `params`, `domain` | — |
| `\olympcalc_spline_new:n` | `name`, `knots` (bộ ba $x, y, m$) | — |
| `\olympcalc_polyline_new:n` | `name`, `vertices` | — |
| `\olympcalc_accumulation_new:n` | `name`, `of`, `x0`, `y0` | — |
| `\olympcalc_transform_new:n` | `name`, `of`, `op` (`abs_y` / `abs_x`) | — |
| `\olympcalc_composite_new:n` | `name`, `outer`, `inner` | — |
| `\olympcalc_conic_new:n` | `name`, `type`, `a`, `b`, `p`, `center` | — |
| `\olympcalc_function_set_params:nn` | tên, danh sách `m = <giá trị>` | — (vô hiệu cache) |
| `\olympcalc_function_delete:n` | tên | — |
| `\olympcalc_get_domain:nN` | `func` | `DomainPayload` |
| `\olympcalc_get_value_table:nN` | `func`, `x_list` hoặc `from`/`to`/`step` | `ValueTablePayload` |
| `\olympcalc_get_summary:nN` | `func` | `FunctionSummaryPayload` |
| `\olympcalc_get_curve_path:nN` | `func` (một hoặc nhiều), `range`, `samples`, `adaptive`, `y_clip` | `CurvePathPayload` |
| `\olympcalc_get_special_points:nN` | `func`, `range`, `with` | `SpecialPointsPayload` |
| `\olympcalc_get_asymptotes:nN` | `func` | `AsymptotePayload` |
| `\olympcalc_get_variation_table:nN` | `func`, `domain_crop`, `with_concavity` | `VariationTablePayload` |
| `\olympcalc_get_optimum:nN` | `func`, `on`, `closed` | `OptimumPayload` |
| `\olympcalc_get_tangents:nN` | `func`, và một trong `at`, `slope`, `through` | `TangentPayload` |
| `\olympcalc_get_parametric_analysis:nN` | `func`, `rhs` | `ParametricSpectrumPayload` |
| `\olympcalc_query_solutions_at:nnN` | `func`, giá trị $m$ | số nguyên |
| `\olympcalc_get_param_condition:nN` | `func`, `param`, `condition`, và các khóa riêng của điều kiện (`direction`, `on`, `count`, `relation`, `shape`, `value`) | `ParamConditionPayload` |
| `\olympcalc_get_intersections:nN` | `func`, `with`, `range` | `SpecialPointsPayload` |
| `\olympcalc_get_line_relation:nN` | `first`, `second` | `LinePairPayload` |
| `\olympcalc_get_area:nN` | `upper`, `lower`, `from`, `to` | `RegionPayload` |
| `\olympcalc_get_solid:nN` | `outer`, `inner`, `axis`, `method`, `from`, `to`, `sections` | `SolidPayload` |
| `\olympcalc_get_arc_length:nN` | `func`, `from`, `to`, `surface` | `ArcPayload` |
| `\olympcalc_get_kinematics:nN` | `position`, `from`, `to` | `KinematicsPayload` |
| `\olympcalc_get_taylor:nN` | `func`, `at`, `order`, `radius` | `TaylorPayload` |
| `\olympcalc_get_riemann:nN` | `func`, `from`, `to`, `n`, `method` | `RiemannPayload` |
| `\olympcalc_get_ode:nN` | `rhs`, `x0`, `y0`, `step`, `steps`, `grid` | `ODEPayload` |
| `\olympcalc_get_conic:nN` | `conic` | `ConicPayload` |

**Hàm truy cập payload** (để driver và gói hình học không phải tự phân tích cấu trúc):

- `\olympcalc_payload_get:NnN <payload> { <trường> } <tl>`
- `\olympcalc_payload_get_fp:NnN <payload> { <trường> } <fp>` — đây là cơ chế **Dynamic Geometry Binding** của rev-002: gói hình học lấy $x^*$, $V_{\max}$ vào biến `fp` của chính nó, thay cho các biến toàn cục cố định kiểu `\l_olympcalc_opt_x_fp`.
- `\olympcalc_payload_map_records:Nnn <payload> { <trường danh sách> } { <mã, #1 là bản ghi> }`

**Lớp bảo vệ:** đối tượng chưa khai báo; sai `kind` cho lệnh (ví dụ `get_tangents` trên `conic`); miền suy biến; tham số chưa gán giá trị khi gọi lệnh số trị; nhiều hơn một tham số chưa gán khi gọi `get_param_condition`; bộ giải chạm `max_iter` (cảnh báo, kèm cờ `converged = { false }` trong payload thay vì dừng biên dịch).

### 4.2. Tầng Driver (ngoài lõi)

| Driver | Đọc | Sinh |
| :--- | :--- | :--- |
| `olympcalc-tikz-driver` | `CurvePathPayload`, `RegionPayload`, `RiemannPayload`, `ODEPayload`, `SpecialPointsPayload` | `\draw plot coordinates`, miền tô, ô Riemann, đoạn trường hướng |
| `olympcalc-tkztab-driver` | `VariationTablePayload` | `\tkzTabInit`, `\tkzTabLine`, `\tkzTabVar` (đáp ứng `Export.TkzTabCompatibility`, `Export.HeightLevels` của rev-001) |
| `olympcalc-projection-driver` | `SolidPayload` + tham số phép chiếu | Đường bao và elip thiết diện 2D (đáp ứng `Global.SolidProjectionExport`) |
| `olympcalc-json-driver` | Mọi payload | Tệp JSON cho web renderer |

Ánh xạ của `olympcalc-tkztab-driver` (thuộc driver, **không** thuộc lõi):

| Dữ liệu payload | Hàng $f'(x)$ | Hàng $f(x)$ |
| :--- | :--- | :--- |
| `fprime_state = zero` | `z` | — |
| `fprime_state = undefined`, `continuity = infinite` | `d` | `D` với hai giá trị từ `limit_left_val`, `limit_right_val` |
| `fprime_state = undefined`, `continuity = continuous` (điểm gãy) | `d` | vị trí theo giá trị |
| `node_type = user_split`, hàm xác định | `t` | `R` |
| `fprime_sign = +1` / `-1` | `+` / `-` | — |
| `node_type = local_maximum` / `local_minimum` | — | `+ / y` / `- / y` |
| `limit_*_val = ±infinity` | — | `+ / $+\infty$`, `- / $-\infty$` |
| `is_defined = false` | `h` | `H` |

Mẫu wrapper ở §3.3 của v1 vẫn đúng về nguyên tắc; chỉ thay cách đọc dữ liệu bằng các hàm truy cập payload ở §4.1.

---

## 5. MA TRẬN TRUY VẾT YÊU CẦU

### 5.1. rev-001 — Chương trình Việt Nam

| Yêu cầu | Module | Giai đoạn |
| :--- | :--- | :--- |
| `Alg.PolyDivision` | `Core.Symbolic` | 1 |
| `Alg.VieteEngine` | `Core.Symbolic` | 1 |
| `Alg.RootCancellation` | `Core.Symbolic` → `Core.DomainLimit` | 1, 2 |
| `Alg.QuadraticDiscriminant` | `Core.Symbolic` | 1 |
| `Calc.FDM4` | `Core.Evaluator` (dự phòng) | 1 |
| `Calc.HybridRootFinder` | `Core.Solver` | 2 |
| `Calc.CriticalPointsExtractor` | `Analysis.Variation` | 2 |
| `Calc.InflectionPointFinder` | `Analysis.Variation` | 2 |
| `Calc.AsymptoteDetector` | `Core.DomainLimit` | 2 |
| `Trans.AbsY`, `Trans.AbsX` | `ObjectStore` (`transform`) + `Analysis.Transform` | 3 |
| `Param.SpectrumPartition` | `Analysis.Parametric` | 2 |
| `Tangent.Solver` | `Analysis.Tangent` | 2 |
| `Export.TopologyNodes`, `Export.SignSequence` | `Core.Exporter` | 2 |
| `Export.HeightLevels`, `Export.TkzTabCompatibility` | `olympcalc-tkztab-driver` | 5 |
| Hàm hợp, tương giao hai lớp (§1.1.B.4, §3.1.B) | `ObjectStore` (`composite`) + `Analysis.Transform` | 3 |
| Cô lập tham số: max/min trên đoạn (§1.1.B.3) | `Analysis.Optimum` | 3 |
| Tam giác cực trị, đường thẳng qua hai cực trị (§1.2) | `Core.Symbolic` (công thức đóng) | 3 |
| Điều kiện theo $m$ dạng ký hiệu (§1.1.B.1–3, §1.2.A–B, §2.1.A, §2.1.C) | `Core.Symbolic` (`PolyM`) + `Analysis.ParamCondition` | 1, 3 |

### 5.2. rev-002 — Chương trình quốc tế

| Yêu cầu | Module | Giai đoạn |
| :--- | :--- | :--- |
| `Global.HermiteSpline` | `ObjectStore` (`spline`) + `Core.Evaluator` | 4 |
| `Global.AccumulationSolver` | `ObjectStore` (`accumulation`) + `Core.Integrator` | 4 |
| `Global.InflectionTracker`, `Global.ConcavityClassifier` | `Analysis.Variation` | 2 |
| Điểm gãy, tiếp tuyến đứng | `Core.DomainLimit` | 2 |
| `Global.KinematicsStack`, `Global.TotalDistanceIntegral`, `Global.SpeedingStatusAnalyzer` | `Analysis.Kinematics` | 4 |
| `Global.DynamicGeometryBinding` | `Analysis.Optimum` + hàm truy cập payload | 3 |
| `Global.DiskMethodVolume`, `Global.ShellMethodVolume`, `Global.ArcLengthIntegral` | `Analysis.Measure` | 3 |
| `Global.SolidProjectionExport` | `SolidPayload` + `olympcalc-projection-driver` | 3, 5 |
| `Global.TaylorGenerator`, `Global.LagrangeErrorEvaluator` | `Core.Symbolic` (chuỗi cắt cụt) + `Analysis.Series` | 4 |
| `Global.RiemannSumsEngine`, `Global.EulerODESolver`, `Global.SlopeFieldEngine` | `Core.Integrator` + `Analysis.Numerics` | 4 |

### 5.3. rev-003 — GDPT 2018

| Yêu cầu | Module | Giai đoạn |
| :--- | :--- | :--- |
| Stateful Function Object Instantiation | `Core.ObjectStore` | 1 |
| Elementary Transcendental & Algebraic AST Parser | `Core.Parser` | 1 |
| Rational Domain & Singularity Detector | `Core.DomainLimit` | 2 |
| Automated Value Table Generator | `Analysis.Linear` | 2 |
| Linear Slope & Relative Position Analyzer | `Analysis.Linear` | 2 |
| Limit & Continuity Evaluation Engine | `Core.DomainLimit` | 2 |
| Symbolic & Numerical Derivative Engine | `Core.Symbolic` + `Core.Evaluator` | 1 |
| Variation & Sign Table Payload Exporter | `Analysis.Variation` + `Core.Exporter` | 2 |
| Practical Optimization Solver | `Analysis.Optimum` | 3 |
| Adaptive Curve Sampler with Discontinuity Splitting | `Core.Evaluator` + `Core.Exporter` | 2 |
| Planar Area Integration & Region Boundary Exporter | `Analysis.Measure` | 3 |
| Solid of Revolution Volume & Cross-Section Exporter | `Analysis.Measure` | 3 |
| Conic Sections Parametric Backend | `Analysis.Conic` | 4 |

---

## 6. LỘ TRÌNH PHÁT TRIỂN

Mỗi module có bộ kiểm thử đơn vị `l3build` riêng và phải xanh trước khi module phụ thuộc vào nó được bắt đầu. API (L6) mở dần: mỗi giai đoạn công bố các lệnh `\olympcalc_get_...` tương ứng với phần lõi vừa hoàn thành.

### Giai đoạn 1 — Nền tảng: Kernel, Parser, ObjectStore, Symbolic, Evaluator

- [ ] **1.1 `Core.Kernel`:** bao bọc `l3fp`; kiểu `Rat`; hằng `±infinity`, `undefined`; bảng dung sai.
  - **Test:** số học `Rat` (rút gọn, dấu, chia 0); lan truyền `undefined`.
- [ ] **1.2 `Core.Parser`:** tokenizer; phân tích theo độ ưu tiên; nhân ngầm định; `params`; biến thứ hai; phân loại hàm; báo lỗi có vị trí.
  - **Test:** 50 biểu thức đại số, lượng giác, mũ, lôgarit (kế thừa Unit Test 1.1 của v1) + 15 biểu thức sai cú pháp phải bị từ chối đúng vị trí.
- [ ] **1.3 `Core.ObjectStore`:** registry; `kind = expr`; cache lười; vô hiệu hóa lan truyền theo phụ thuộc ngược; xóa đối tượng.
  - **Test:** đổi `domain` / tham số làm rỗng cache của đối tượng và của đối tượng dẫn xuất.
- [ ] **1.4 `Core.Symbolic`:** đạo hàm hình thức + rút gọn; trích hệ số kiểu `PolyM` ngay từ đầu (không làm bản hệ số `Rat` thuần rồi nâng cấp sau); chia đa thức; ƯCLN; biệt thức; Viète; nhận diện suy biến bậc cho cả hai trạng thái tham số.
  - **Test:** đạo hàm của 30 hàm so với đáp án viết tay (so bằng định giá tại 5 điểm); $\frac{x^2+1}{x-1}$ cho thương $x + 1$, dư $2$; $\gcd(x^2 - 1,\, x - 1) = x - 1$; biệt thức thu gọn của $x^2 - 2mx + m + 2$ là $m^2 - m - 2$; $mx^2 - 2mx + 1$ sinh hai trường hợp $m = 0$ và $m \neq 0$.
- [ ] **1.5 `Core.Evaluator`:** định giá điểm; định giá đạo hàm qua AST; FDM dự phòng với bước theo cấp; lấy mẫu đều.
  - **Test:** $f'$, $f''$ của $x^3 - 3x$ và $\sin x$: qua AST sai số $\le 10^{-12}$; qua FDM sai số $\le 10^{-7}$.

### Giai đoạn 2 — Khảo sát hàm số chuẩn Toán 12

- [ ] **2.1 `Core.Solver`:** bậc 1–2 chính xác; nghiệm hữu tỉ; Bracket → Brent → Newton; nghiệm bội chẵn; Watchdog.
  - **Test:** bậc ba có 3 nghiệm phân biệt; $(x-1)^2(x+2)$ trả nghiệm 1 với `even`; hàm không có nghiệm kết thúc trong `max_iter`.
- [ ] **2.2 `Core.DomainLimit`:** ràng buộc miền; giới hạn một phía và tại $\pm\infty$ riêng từng phía; phân loại gián đoạn; ba loại tiệm cận; khử nghiệm chung.
  - **Test:** $\frac{x-1}{x^2-4x+3}$ có đúng 1 tiệm cận đứng ($x = 3$) và điểm khử được tại $x = 1$; $\frac{2x+1}{\sqrt{x^2-3x+2}}$ có hai tiệm cận ngang $y = \pm 2$; tiệm cận xiên của $\frac{x^2+1}{x-1}$ là $y = x + 1$; $x^{2/3}$ được gắn `cusp` tại 0.
- [ ] **2.3 `Analysis.Variation`, `Analysis.Tangent`, `Analysis.Parametric`, `Analysis.Linear`.**
  - **Test:** $x^3$ cho `stationary_non_extremum` tại 0; ba loại tiếp tuyến trên $y = x^3 - 3x$; phổ nghiệm của $x^3 - 3x = m$ là 1 / 2 / 3 / 2 / 1; phổ của hàm nhất biến có mốc `horizontal_asymptote` với `attained = false`; hai đường thẳng hệ số $\frac{1}{3}$ được nhận là song song.
- [ ] **2.4 `Core.Exporter` (đợt 1):** `VariationTablePayload`, `CurvePathPayload` (lấy mẫu thích nghi, tách nhánh, `y_clip`), `AsymptotePayload`, `SpecialPointsPayload`, `DomainPayload`, `ValueTablePayload`, `ParametricSpectrumPayload`, `TangentPayload`, `LinePairPayload`, `FunctionSummaryPayload`; hàm truy cập payload; kiểm tra schema.
  - **Test:** mọi payload qua bộ kiểm schema; không trường bắt buộc nào rỗng.
- [ ] **2.5 API đợt 1** cho các payload trên.

### Giai đoạn 3 — Tích phân, tối ưu, biến đổi và hàm hợp

- [ ] **3.1 `Core.Integrator` (cầu phương):** Simpson thích nghi; tách tại điểm ngắt; tích phân chính xác cho đa thức.
  - **Test:** $\int_0^\pi \sin x = 2$, $\int_0^1 x^2 = \frac{1}{3}$ với sai số $\le 10^{-9}$.
- [ ] **3.2 `Analysis.Measure`:** diện tích giữa hai đồ thị; đĩa / vòng đệm / vỏ trụ; thiết diện $S(x)$; độ dài cung; diện tích mặt.
- [ ] **3.3 `Analysis.Optimum`:** đoạn đóng và khoảng mở.
  - **Test:** bài hộp không nắp $V(x) = x(W - 2x)(L - 2x)$; khoảng cách ngắn nhất từ $A(1; 0)$ tới $y = x^2$.
- [ ] **3.4 `kind = transform`, `kind = composite` + `Analysis.Transform`.**
  - **Test:** số cực trị của $|x^3 - 3x|$ bằng $2 + 3 = 5$; $f(|x|)$ có điểm gãy tại 0 khi $f'(0) \neq 0$; đếm nghiệm $f(u(x)) = m$ khớp với giải trực tiếp.
- [ ] **3.5 Công thức đóng trong `Core.Symbolic`:** đường thẳng qua hai cực trị; tam giác cực trị trùng phương — viết trên `PolyM` để dùng được cả khi tham số chưa gán.
- [ ] **3.6 `Analysis.ParamCondition`:** bảng xét dấu một biến $m$; giao/hợp tập nghiệm; bộ dịch cho từng loại điều kiện ở §2.9.1; trạng thái `unsupported`.
  - **Test:**
    - $y = \frac{x-1}{x^2 - 2mx + m + 2}$ có đúng 2 tiệm cận đứng $\iff m \in (-\infty; -1) \cup (2; 3) \cup (3; +\infty)$.
    - $y = \frac{1}{3}x^3 - mx^2 + (m+2)x$ đồng biến trên $\mathbb{R} \iff m \in [-1; 2]$.
    - $y = \frac{m}{3}x^3 - mx^2 + x$ đồng biến trên $\mathbb{R} \iff m \in [0; 1]$ (phải xét riêng $m = 0$).
    - $y = x^4 - 2mx^2 + 1$ có ba cực trị tạo tam giác vuông cân $\iff m = 1$.
    - $y = \frac{x + m}{x - m}$ đồng biến trên $(1; +\infty) \iff m < 0$ (hệ $-2m > 0$ và cực $x = m \le 1$).
    - Điều kiện ngoài bảng trả `unsupported`, không trả tập nghiệm.
- [ ] **3.7 Exporter & API đợt 2:** `RegionPayload`, `SolidPayload`, `ArcPayload`, `OptimumPayload`, `ParamConditionPayload`.

### Giai đoạn 4 — Mở rộng chuẩn quốc tế và conic

- [ ] **4.1 `kind = spline`, `piecewise_linear`, `accumulation`** + bảng tích lũy trong `Core.Integrator`.
  - **Test:** từ đồ thị gấp khúc của $f'$ và $f(0) = 2$, dựng lại $f$ đúng tại mọi đỉnh; điểm uốn của $f$ trùng cực trị của $f'$.
- [ ] **4.2 `Analysis.Kinematics`.**
  - **Test:** tổng quãng đường khác độ dịch chuyển khi $v$ đổi dấu; khoảng nhanh dần/chậm dần đúng theo dấu $v \cdot a$.
- [ ] **4.3 Chuỗi cắt cụt trong `Core.Symbolic` + `Analysis.Series`.**
  - **Test:** hệ số Maclaurin của $\sin x$, $e^x$, $\frac{1}{1-x}$ đến bậc 15 khớp giá trị chính xác.
- [ ] **4.4 Riemann, Euler, trường hướng** trong `Core.Integrator` + `Analysis.Numerics`.
  - **Test:** $T_n = \frac{L_n + R_n}{2}$; hàm tăng cho $L_n$ là `underestimate`; Euler cho $y' = y$ khớp $(1 + h)^n$.
- [ ] **4.5 `kind = conic` + `Analysis.Conic`.**
- [ ] **4.6 Exporter & API đợt 3:** `KinematicsPayload`, `TaylorPayload`, `RiemannPayload`, `ODEPayload`, `ConicPayload`; `CurvePathPayload` nhiều đường.

### Giai đoạn 5 — Driver, kiểm thử toàn diện, đóng gói

- [ ] **5.1 Lớp bảo vệ API** hoàn chỉnh; tài liệu Developer Reference.
- [ ] **5.2 Driver tham chiếu:** `tikz`, `tkztab`, `projection`, `json`.
- [ ] **5.3 Hồi quy end-to-end:**
  - [ ] 20 bài khảo sát hàm số chuẩn đề thi THPT Quốc gia (kế thừa v1).
  - [ ] 15 bài "tìm $m$ để…" phủ đủ các loại điều kiện ở §2.9.1, đối chiếu đáp án đề thi.
  - [ ] 10 bài chuẩn AP / IB (đồ thị từ $f'$, động học, Riemann, Taylor, khối tròn xoay).
  - [ ] 10 bài GDPT Lớp 8–11 (bảng giá trị, hai đường thẳng, giới hạn, liên tục, conic).
  - [ ] Kiểm thử chéo hai nhân số học (`l3fp` và Lua) trên cùng bộ đề.
- [ ] **5.4 Kiểm thử tải:** 50 đối tượng hàm số trên một tài liệu. Ngưỡng $< 1{,}0\,\text{s}$ của v1 được giữ làm mục tiêu cho **khảo sát cơ bản** (bảng biến thiên + đường cong) với nhân Lua; ngưỡng cho nhân `l3fp` và cho các tác vụ cầu phương sẽ được đặt sau khi có số đo thực tế ở cuối Giai đoạn 2 và 3.
- [ ] **5.5 Đóng gói TDS.**

---

## 7. GIỚI HẠN PHẠM VI & VẤN ĐỀ CÒN MỞ

1. **Giới hạn của `Analysis.ParamCondition`.** Bộ giải điều kiện theo tham số nằm trong phạm vi v2 nhưng có biên rõ ràng:
   - **Một tham số** chưa gán tại mỗi lần gọi; các tham số khác phải được gán giá trị trước.
   - Tham số phải xuất hiện **dạng đa thức** trong hệ số của một hàm đa thức hoặc phân thức theo $x$. Tham số nằm trong đối số của hàm siêu việt ($\sin(mx)$, $e^{mx}$, $\ln(x + m)$) không được hỗ trợ, trừ đường cô lập tham số khi $f'$ bậc nhất theo $m$.
   - Chỉ các họ hàm và loại điều kiện liệt kê ở §2.9.1. Bổ sung loại mới là viết thêm một bộ dịch, không đụng tới bộ giải.
   - Đầu mút tập nghiệm chính xác khi quan hệ theo $m$ có bậc ≤ 2 hoặc có nghiệm hữu tỉ; còn lại là số thập phân và được đánh dấu `exact = false`.
   - Hệ thức cực trị không đối xứng theo $x_1, x_2$ (ví dụ $x_1 = 2x_2$) chưa hỗ trợ; cần khử thêm một ẩn ngoài $S$, $P$.
   - Bài toán tham số trên hàm hợp và hàm trị tuyệt đối (đếm cực trị của $\lvert f(x) + m \rvert$, $f(u(x)) = m$ có đúng $k$ nghiệm) đi qua `Analysis.Parametric` / `Analysis.Transform` khi $m$ tách được về một vế; không tách được thì ngoài phạm vi.
2. **Nhân số học Lua** là tùy chọn tăng tốc, không phải điều kiện bắt buộc: mọi tính năng phải chạy được trên pdfLaTeX/XeLaTeX với `l3fp`. Chưa có số đo để biết các tác vụ nặng (Taylor bậc 15, Gauss–Kronrod, trường hướng lưới dày) có chấp nhận được trên `l3fp` hay không.
3. **Mức rút gọn biểu thức của `Core.Symbolic`** chỉ đủ để tính toán đúng. Chuỗi $f'(x)$ xuất ra cho "trình bày lời giải" (rev-003) có thể chưa ở dạng đẹp như lời giải viết tay; chuẩn hóa hiển thị cho đa thức và phân thức được ưu tiên, các lớp hàm khác để sau.
4. **Hàm tuần hoàn** (lượng giác) có vô hạn điểm tới hạn: mọi phân tích L4 bắt buộc có miền khảo sát hữu hạn; nếu người dùng không khai báo, API báo lỗi thay vì tự chọn miền.
5. **Dò nghiệm bằng quét lưới** có thể bỏ sót hai nghiệm nằm rất sát nhau trong cùng một ô lưới. Mật độ lưới là khóa cấu hình; đa thức và phân thức không bị ảnh hưởng nhờ đường xử lý chính xác.
6. **Tối ưu hóa có ràng buộc hình học** (trụ nội tiếp cầu — rev-002 §2.1): người dùng tự khử ràng buộc để đưa về hàm một biến; backend không giải hệ ràng buộc.
