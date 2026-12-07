# Toàn tập Phép Tính toán Dãy số, Tài chính và Danh mục Lệnh `SeqCompute` (`fastseq.sty`)

- **Ngày tạo:** `2026-12-06`
- **Nguồn dữ liệu:** Trích xuất trực tiếp từ `SeqCompute/src/` và `TeXAtlas/src/data/libraries/seqCompute.ts`
- **Quy mô:** **62 lệnh công khai** thuộc **9 nhóm chuyên đề** (gồm tiền tố `\Seq*` và `\Fin*`).

---

## Phần I — Bảng tra nhanh các Phép tính toán Dãy số & Tài chính

| Bài toán / Nhu cầu tính toán | Lệnh chuẩn trong `SeqCompute` | Khả năng nổi bật (có thể bạn chưa biết) |
| :--- | :--- | :--- |
| **Dãy số tổng quát $u_n = f(n)$** | `\SeqFormula` | Tự động khảo sát tính đơn điệu (tăng/giảm) và bị chặn |
| **Cấp số cộng (CSC)** | `\SeqAP` | Khởi tạo từ $(u_1, d)$, hệ 2 điều kiện `given`, hoặc chèn $k$ số hạng giữa 2 số (`insert`/`between`) |
| **Cấp số nhân (CSN) & tổng vô hạn** | `\SeqGP` | Xử lý dấu (`sign`), tổng CSN lùi vô hạn (`infinite_sum`) và bài toán bóng nảy (`bouncing_distance`) |
| **Kiểm tra CSC/CSN & tìm tham số $m$** | `\SeqCheck` | Kiểm chứng dãy là CSC/CSN hoặc giải phương trình tìm tham số $m$ để lập thành CSC/CSN |
| **Dãy truy hồi tuyến tính & phi tuyến** | `\SeqRecurrence` | Giải phương trình đặc trưng, tìm công thức số hạng tổng quát dạng kín, tính các số hạng chính xác `BigRat` |
| **Sai phân hữu hạn & nội suy đa thức Newton** | `\SeqDiff` | Lập bảng sai phân hữu hạn $\Delta^k u_i$ và tự động suy ra công thức đa thức nội suy Newton |
| **Biến đổi dãy số** | `\SeqTransform` | Tạo dãy mới: tách chỉ số chẵn/lẻ (`even`, `odd`), dịch chỉ số (`shift`), cộng (`add`), nhân (`mul`), ánh xạ (`map`) |
| **Đổi số thập phân vô hạn tuần hoàn** | `\SeqRepeatDecimal` | Quy đổi chính xác sang phân số tối giản `BigRat` (ví dụ $0.(36) \to \frac{4}{11}$) |
| **Tính tổng hữu hạn chính xác (`BigRat`)** | `\SeqSum` | Hỗ trợ công thức Faulhaber ($\sum k^p$), tổng sai phân rút gọn (telescoping), và tổng tích **CSC $\times$ CSN** |
| **Giải ngược tìm chỉ số $n$** | `\SeqFindIndex` | Tìm chỉ số $n$ nhỏ nhất thỏa điều kiện bất đẳng thức trên $u_n$ hoặc tổng $S_n$ |
| **Giới hạn dãy số (6 dạng THPT) & mốc hội tụ** | `\SeqLimit` | Tính $\lim u_n$ theo 6 dạng chuẩn THPT và tìm mốc hội tụ $N_0(\varepsilon)$ |
| **Chứng minh quy nạp toán học** | `\SeqInduction`, `\SeqPrintInduction` | Kiểm chứng quy nạp (`sum`, `div`, `ineq`, `strong`) và xuất khung chứng minh 3 bước chuẩn Chuyên đề 10.1 |
| **Lãi đơn & lãi kép (rời rạc / liên tục)** | `\FinSimple`, `\FinCompound` | Tính lãi kép rời rạc & liên tục ($Pe^{rt}$), lãi suất thực hiệu dụng **EAR**, sức mua lạm phát & giải ngược tìm $P, r, t$ |
| **Gửi tiết kiệm định kỳ** | `\FinSavings` | Đầu kỳ / cuối kỳ, giải ngược mức gửi định kỳ hoặc số tháng cần thiết |
| **Vay trả nợ & lịch trả nợ chi tiết** | `\FinLoan`, `\FinPrintSchedule` | Hỗ trợ trả góp đều (`equal-payment`) & gốc đều (`equal-principal`), kỳ cuối $B_N=0$, xuất bảng 6 cột |
| **Quỹ rút tiền định kỳ (Annuity) & NPV** | `\FinAnnuity` | Tính quỹ rút định kỳ, số kỳ tối đa đến khi cạn quỹ và hiện giá thuần **NPV** |
| **So sánh 2 phương án tài chính** | `\FinCompare`, `\FinExplainPlan` | Đối chiếu tổng lãi, số dư cuối kỳ, tìm phương án tối ưu & sinh bài phân tích tiếng Việt |
| **Trực quan hóa TikZ nâng cao** | `\SeqDrawCobweb`, `\SeqDrawGeometric`, `\FinDrawBreakdown` | Vẽ biểu đồ mạng nhện (Cobweb), mô hình hình học CSN (bóng nảy, hình vuông/tam giác lồng nhau), cột chồng Gốc + Lãi |

---

## Phần II — Danh mục Toàn bộ 9 Nhóm Lệnh Công khai của `SeqCompute`

### 1. Cấu hình, Phiên bản & Phạm vi (9 lệnh)

- **\SeqVersion** — `\SeqVersion`: Trả về chuỗi phiên bản gói hiện tại (3.0.0).
- **\SeqVersionDate** — `\SeqVersionDate`: Trả về ngày phát hành phiên bản gói (2026-11-22).
- **\SeqRequireVersion** — `\SeqRequireVersion{<id/arg>}`: Kiểm tra phiên bản tối thiểu, phát lỗi version-too-old nếu cũ hơn.
  - *Tham số:* `{<id/arg>}`
- **\SeqSetup** — `\SeqSetup{<id/arg>}`: Thiết lập cấu hình toàn cục (on-error, locale, backend).
  - *Tham số:* `{<id/arg>}`
- **\SeqSetupPush** — `\SeqSetupPush`: Lưu trạng thái cấu hình \SeqSetup hiện tại lên ngăn xếp.
- **\SeqSetupPop** — `\SeqSetupPop`: Khôi phục trạng thái cấu hình \SeqSetup từ đỉnh ngăn xếp.
- **\SeqClearWorkspace** — `\SeqClearWorkspace`: Xóa toàn bộ đối tượng đã đăng ký trong phiên làm việc hiện tại.
- **\SeqScopeBegin** — `\SeqScopeBegin`: Mở phạm vi đối tượng cục bộ (đánh dấu số lượng đối tượng hiện có).
- **\SeqScopeEnd** — `\SeqScopeEnd`: Đóng phạm vi và dọn các đối tượng được tạo kể từ \SeqScopeBegin.

### 2. Cấp số, Dãy số, Truy hồi & Quy nạp (9 lệnh)

- **\SeqDiff** — `\SeqDiff{<id/arg>}`: Lập bảng sai phân hữu hạn $\Delta^k u_i$ và nội suy đa thức Newton.
  - *Tham số:* `{<id/arg>}`
- **\SeqTransform** — `\SeqTransform{<id/arg>}`: Tạo dãy mới bằng phép biến đổi (even, odd, shift, add, mul, map).
  - *Tham số:* `{<id/arg>}`
- **\SeqFormula** — `\SeqFormula{<id/arg>}`: Khởi tạo dãy số từ công thức tổng quát $u_n = f(n)$ và phân tích đơn điệu/bị chặn.
  - *Tham số:* `{<id/arg>}`
- **\SeqInduction** — `\SeqInduction{<id/arg>}`: Kiểm chứng chứng minh quy nạp (sum, div, ineq, strong).
  - *Tham số:* `{<id/arg>}`
- **\SeqAP** — `\SeqAP{<id/arg>}`: Khởi tạo cấp số cộng từ (u1,d), given hoặc insert/between.
  - *Tham số:* `{<id/arg>}`
- **\SeqGP** — `\SeqGP{<id/arg>}`: Khởi tạo cấp số nhân, xử lý sign, infinite_sum, bouncing_distance.
  - *Tham số:* `{<id/arg>}`
- **\SeqCheck** — `\SeqCheck{<id/arg>}`: Kiểm tra dãy là CSC/CSN hoặc giải phương trình tìm tham số m.
  - *Tham số:* `{<id/arg>}`
- **\SeqRepeatDecimal** — `\SeqRepeatDecimal{<id/arg>}`: Đổi số thập phân vô hạn tuần hoàn sang phân số tối giản BigRat.
  - *Tham số:* `{<id/arg>}`
- **\SeqRecurrence** — `\SeqRecurrence{<id/arg>}`: Khởi tạo dãy truy hồi tuyến tính/phi tuyến, tìm nghiệm đặc trưng & công thức kín.
  - *Tham số:* `{<id/arg>}`

### 3. Tổng, Chỉ số & Giới hạn Dãy số (3 lệnh)

- **\SeqLimit** — `\SeqLimit{<id/arg>}`: Tính giới hạn 6 dạng THPT và tìm mốc hội tụ $N_0(\varepsilon)$.
  - *Tham số:* `{<id/arg>}`
- **\SeqFindIndex** — `\SeqFindIndex{<id/arg>}`: Giải ngược tìm chỉ số n nhỏ nhất thỏa điều kiện u_n hoặc S_n.
  - *Tham số:* `{<id/arg>}`
- **\SeqSum** — `\SeqSum{<id/arg>}`: Tính tổng hữu hạn chính xác BigRat (Faulhaber, telescoping, CSC$\times$CSN).
  - *Tham số:* `{<id/arg>}`

### 4. Toán Tài chính (Lãi, Tiết kiệm & Vay trả nợ) (12 lệnh)

- **\FinSimple** — `\FinSimple{<id/arg>}`: Tính lãi đơn $A = P(1+rt)$ và giải ngược $P, r, t$.
  - *Tham số:* `{<id/arg>}`
- **\FinCompound** — `\FinCompound{<id/arg>}`: Tính lãi kép rời rạc/liên tục ($Pe^{rt}$), EAR, sức mua lạm phát & giải ngược.
  - *Tham số:* `{<id/arg>}`
- **\FinSavings** — `\FinSavings{<id/arg>}`: Giải gửi tiết kiệm định kỳ đầu/cuối kỳ và giải ngược mức gửi/số tháng.
  - *Tham số:* `{<id/arg>}`
- **\FinLoan** — `\FinLoan{<id/arg>}`: Lập lịch trả nợ vay (equal-payment / equal-principal), kỳ cuối $B_N=0$.
  - *Tham số:* `{<id/arg>}`
- **\FinAnnuity** — `\FinAnnuity{<id/arg>}`: Tính quỹ rút tiền định kỳ, số kỳ tối đa cạn quỹ & hiện giá NPV.
  - *Tham số:* `{<id/arg>}`
- **\FinCompare** — `\FinCompare{<id/arg>}`: Đối chiếu chênh lệch tổng lãi, số dư cuối kỳ & phương án tối ưu giữa 2 gói.
  - *Tham số:* `{<id/arg>}`
- **\SeqFinSimple** — `\SeqFinSimple{<id/arg>}`: Lệnh công khai thuộc src/fastseq-finance.sty (fastseq.sty).
  - *Tham số:* `{<id/arg>}`
- **\SeqFinCompound** — `\SeqFinCompound{<id/arg>}`: Lệnh công khai thuộc src/fastseq-finance.sty (fastseq.sty).
  - *Tham số:* `{<id/arg>}`
- **\SeqFinSavings** — `\SeqFinSavings{<id/arg>}`: Lệnh công khai thuộc src/fastseq-finance.sty (fastseq.sty).
  - *Tham số:* `{<id/arg>}`
- **\SeqFinLoan** — `\SeqFinLoan{<id/arg>}`: Lệnh công khai thuộc src/fastseq-finance.sty (fastseq.sty).
  - *Tham số:* `{<id/arg>}`
- **\SeqFinAnnuity** — `\SeqFinAnnuity{<id/arg>}`: Lệnh công khai thuộc src/fastseq-finance.sty (fastseq.sty).
  - *Tham số:* `{<id/arg>}`
- **\SeqFinCompare** — `\SeqFinCompare{<id/arg>}`: Lệnh công khai thuộc src/fastseq-finance.sty (fastseq.sty).
  - *Tham số:* `{<id/arg>}`

### 5. Truy xuất Giá trị & Payload (4 lệnh)

- **\SeqVal** — `\SeqVal{<id/arg>}`: Trả thô giá trị thuộc tính $O(1)$ mở rộng hoàn toàn (không kích hoạt Lazy Cache).
  - *Tham số:* `{<id/arg>}`
- **\SeqValStrict** — `\SeqValStrict{<id/arg>}`: Truy xuất thuộc tính (kích hoạt Lazy Cache) và phát lỗi l3msg nếu thiếu id hoặc trường.
  - *Tham số:* `{<id/arg>}`
- **\SeqPrint** — `\SeqPrint{<id/arg>}`: Kích hoạt Lazy Cache và in giá trị theo định dạng frac/dec/surd/money/percent.
  - *Tham số:* `{<id/arg>}`
- **\SeqGet** — `\SeqGet{<id/arg>}`: Kích hoạt Lazy Cache và gán giá trị thô cục bộ vào \macro (chặn 15 macro bảo vệ).
  - *Tham số:* `{<id/arg>}`

### 6. Bảng biểu, Lời giải & Đề thi THPT (11 lệnh)

- **\SeqBuildTrueFalse** — `\SeqBuildTrueFalse{<id/arg>}`: Sinh bộ 4 mệnh đề Đúng/Sai THPT 2025+ (NB/TH/VD/VDC) theo seed.
  - *Tham số:* `{<id/arg>}`
- **\SeqPrintTrueFalseItems** — `\SeqPrintTrueFalseItems{<id/arg>}`: In 4 mệnh đề theo chế độ student / key / solution, 1col / 2col.
  - *Tham số:* `{<id/arg>}`
- **\SeqFormatShortAnswer** — `\SeqFormatShortAnswer{<id/arg>}`: Làm tròn Half-Away-From-Zero, kiểm tra $\le 4$ ký tự cho phần III THPT.
  - *Tham số:* `{<id/arg>}`
- **\SeqPrintTermsTable** — `\SeqPrintTermsTable{<id/arg>}`: In bảng số hạng ngang/dọc (tự tách $>10$ cột) hoặc tam giác sai phân.
  - *Tham số:* `{<id/arg>}`
- **\SeqExplainProgression** — `\SeqExplainProgression{<id/arg>}`: Sinh lời giải tự luận tiếng Việt chuẩn SGK cho cấp số & chỉ số.
  - *Tham số:* `{<id/arg>}`
- **\SeqExplainLimit** — `\SeqExplainLimit{<id/arg>}`: Sinh lời giải giới hạn theo 6 dạng THPT kèm đơn điệu & mốc $N_0(\varepsilon)$.
  - *Tham số:* `{<id/arg>}`
- **\SeqPrintInduction** — `\SeqPrintInduction{<id/arg>}`: Xuất khung chứng minh quy nạp 3 bước Chuyên đề 10.1.
  - *Tham số:* `{<id/arg>}`
- **\FinPrintSchedule** — `\FinPrintSchedule{<id/arg>}`: In bảng lịch trả nợ 6 cột, hỗ trợ head-tail:h,t và longtable.
  - *Tham số:* `{<id/arg>}`
- **\FinExplainPlan** — `\FinExplainPlan{<id/arg>}`: Sinh đoạn phân tích tài chính & so sánh phương án tiếng Việt.
  - *Tham số:* `{<id/arg>}`
- **\SeqFinPrintSchedule** — `\SeqFinPrintSchedule{<id/arg>}`: Lệnh công khai thuộc drivers/fastseq-table-driver.sty (fastseq.sty).
  - *Tham số:* `{<id/arg>}`
- **\SeqFinExplainPlan** — `\SeqFinExplainPlan{<id/arg>}`: Lệnh công khai thuộc drivers/fastseq-table-driver.sty (fastseq.sty).
  - *Tham số:* `{<id/arg>}`

### 7. Vẽ TikZ — Dãy số & Xuất Tọa độ (5 lệnh)

- **\SeqDrawPlot** — `\SeqDrawPlot{<id/arg>}`: Vẽ đồ thị rời rạc $(n, u_n)$, đường $y=L$, băng $\varepsilon$, hỗ trợ step=beamer.
  - *Tham số:* `{<id/arg>}`
- **\SeqDrawCobweb** — `\SeqDrawCobweb{<id/arg>}`: Vẽ biểu đồ mạng nhện $y=x$, $y=f(x)$ (80 điểm mẫu) & điểm bất động.
  - *Tham số:* `{<id/arg>}`
- **\SeqDrawPartialSums** — `\SeqDrawPartialSums{<id/arg>}`: Vẽ biểu đồ cột tổng riêng phần $S_n$ và đường tiệm cận $S_\infty$.
  - *Tham số:* `{<id/arg>}`
- **\SeqDrawGeometric** — `\SeqDrawGeometric{<id/arg>}`: Vẽ mô hình hình học CSN (bouncing-ball, nested-square, nested-triangle).
  - *Tham số:* `{<id/arg>}`
- **\SeqExportCoords** — `\SeqExportCoords{<id/arg>}`: Xuất tọa độ đã co giãn thành \coordinate ( ) trong tikzpicture.
  - *Tham số:* `{<id/arg>}`

### 8. Vẽ TikZ — Toán Tài chính (6 lệnh)

- **\FinDrawCashFlow** — `\FinDrawCashFlow{<id/arg>}`: Vẽ trục thời gian dòng tiền kỳ $0 \dots N$.
  - *Tham số:* `{<id/arg>}`
- **\FinDrawBreakdown** — `\FinDrawBreakdown{<id/arg>}`: Vẽ cột chồng Gốc + Lãi (hỗ trợ pattern đen trắng) kèm đường dư nợ.
  - *Tham số:* `{<id/arg>}`
- **\FinDrawCompare** — `\FinDrawCompare{<id/arg>}`: Vẽ biểu đồ cột đối chiếu 2 phương án tài chính.
  - *Tham số:* `{<id/arg>}`
- **\SeqFinDrawCashFlow** — `\SeqFinDrawCashFlow{<id/arg>}`: Lệnh công khai thuộc drivers/fastseq-tikz-driver.sty (fastseq.sty).
  - *Tham số:* `{<id/arg>}`
- **\SeqFinDrawBreakdown** — `\SeqFinDrawBreakdown{<id/arg>}`: Lệnh công khai thuộc drivers/fastseq-tikz-driver.sty (fastseq.sty).
  - *Tham số:* `{<id/arg>}`
- **\SeqFinDrawCompare** — `\SeqFinDrawCompare{<id/arg>}`: Lệnh công khai thuộc drivers/fastseq-tikz-driver.sty (fastseq.sty).
  - *Tham số:* `{<id/arg>}`

### 9. Hệ thống Theme (3 lệnh)

- **\SeqDefineTheme** — `\SeqDefineTheme{<id/arg>}`: Định nghĩa theme mới kế thừa (mặc định sgk-vietnam) và ghi đè .
  - *Tham số:* `{<id/arg>}`
- **\SeqTheme** — `\SeqTheme*{<id/arg>}`: Áp dụng theme cục bộ (\SeqTheme) hoặc toàn cục (\SeqTheme*).
  - *Tham số:* `*`, `{<id/arg>}`
- **\SeqThemeStyle** — `\SeqThemeStyle{<id/arg>}`: Truy xuất giá trị tham số style hiện hành (bg, fg, primary, line-width...).
  - *Tham số:* `{<id/arg>}`
