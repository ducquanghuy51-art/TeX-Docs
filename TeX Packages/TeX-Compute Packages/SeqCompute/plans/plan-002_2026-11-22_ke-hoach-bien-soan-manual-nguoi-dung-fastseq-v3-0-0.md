# KẾ HOẠCH BIÊN SOẠN BỘ TÀI LIỆU HƯỚNG DẪN SỬ DỤNG (`plan-009`)

## Xây Dựng Bộ Manual Người Dùng Toàn Diện Cho Gói LaTeX `fastseq` (`v3.0.0`)

* **Mã kế hoạch:** `plan-009`
* **Ngày lập:** `2026-11-22`
* **Tài liệu nguồn đối chiếu (SSOT):** `fastseq-api-reference.md` (`fastseq` `v3.0.0`, phát hành `2026-11-22`)
* **Thư mục đầu ra mục tiêu:** `manuals/`
* **Quy tắc đặt tên bắt buộc:** `manuals/manual-<STT>_2026-11-22_<noi-dung>.md` (kèm tệp điều hướng tổng `manuals/README.md`)
* **Độ phủ cam kết:** $100\%$ **bề mặt API người dùng** — đầy đủ $40 / 40$ **lệnh LaTeX2e** ($21$ lệnh tính toán/truy xuất + $19$ lệnh driver), $19$ **loại Payload (`kind`)**, $5$ **chủ đề TikZ (`preset`)**, $16$ **màu RGB dựng sẵn**, $15$ **macro bảo vệ**, $20$ **mã lỗi `l3msg`** và toàn bộ các bẫy cú pháp thực tế (`rate=6\%`, ngoặc `{...}`, Lazy Cache).

---

## MỤC LỤC KẾ HOẠCH

1. [Triết lý Biên soạn & Chuẩn Mực Trình bày Sư phạm](#phan-1)
2. [Kiến trúc Bộ 8 Tập Manual & Quy ước Đặt tên Tệp](#phan-2)
3. [Ma trận Độ phủ $100\%$ Toàn bộ $40$ Lệnh Công khai](#phan-3)
4. [Đề cương Chi tiết Từng Tập Manual (`manual-01` đến `manual-08`)](#phan-4)
5. [Khuôn mẫu Bắt buộc Cho Mỗi Lệnh & Mỗi Ví dụ MWE](#phan-5)
6. [Quy trình Kiểm chứng Kỹ thuật & Biên dịch Đa Engine (`QA Gate`)](#phan-6)
7. [Lộ trình Thực thi Theo Sprint & Tiêu chí Nghiệm thu (`DoD`)](#phan-7)

---

<a id="phan-1"></a>
## Phần 1: Triết lý Biên soạn & Chuẩn Mực Trình bày Sư phạm

Tài liệu `fastseq-api-reference.md` được biên soạn theo phong cách từ điển kỹ thuật kiêm đặc tả `expl3` dành cho nhà phát triển. Ngược lại, bộ tài liệu trong thư mục `manuals/` phục vụ trực tiếp **người dùng cuối** (giáo viên Toán THPT, học sinh chuyên Toán, tác giả sách/đề thi LaTeX) dựa trên **5 nguyên tắc cốt lõi**:

1. **Tường lửa Khán giả Tuyệt đối (Zero `expl3` Noise):**
   * Tuyệt đối **không** đưa hàm nội bộ (`\fastseq_*`, `\__fastseq_*`), chữ ký `:nn`/`:nnN`, hay thuật ngữ `tl`/`prop`/`AST` vào thân bài hướng dẫn.
   * Mọi cơ chế kỹ thuật quan trọng (*Fail-Before-Commit*, *Lazy Cache*, *Dual-Entry*, *Smart Context*, *Z-Order 5 lớp*) được giải thích bằng ngôn ngữ trực quan gắn liền với thao tác soạn thảo thực tế.
2. **Học Theo Cấp độ Tăng tiến (Progressive Disclosure — Dùng được ngay sau 60 giây):**
   * Mỗi lệnh mở đầu bằng **1–2 dòng cú pháp ngắn nhất** giải quyết được ngay $80\%$ nhu cầu phổ thông, sau đó mới mở rộng sang bảng khóa tùy chọn và các chế độ nâng cao (giải hệ `given`, giải ngược `target`, `head-tail`, `step=beamer`).
   * Người đọc có thể đi thẳng vào đúng chuyên đề cần soạn (Toán 11 Cấp số/Giới hạn, Chuyên đề 10.1 Quy nạp, Chuyên đề 12.3 Tài chính, hay Khảo thí THPT 2025+) mà không phải đọc toàn bộ cả bộ sách.
3. **Mọi Lệnh Đều Có Ví dụ Tự chạy (Copy–Paste Ready MWE):**
   * $100\%$ trong số $40$ lệnh đều có ít nhất $1$ ví dụ LaTeX biên dịch độc lập hoàn chỉnh (`\documentclass` đến `\end{document}`), kèm **kết quả PDF dự kiến** chính xác từng con số và preamble tương thích 3 engine (`pdflatex` dùng `T5`, `xelatex`/`lualatex` dùng `fontspec`).
4. **Cảnh báo Sớm Các Bẫy Đặc thù của `fastseq` (Proactive Pitfall Callouts):**
   * Đặt hộp cảnh báo (`> [!WARNING]`, `> [!TIP]`) ngay tại đúng lệnh phát sinh bẫy:
     * Bắt buộc thoát dấu phần trăm **`rate=6\%`** (hoặc dùng thập phân `rate=0.06`), tuyệt đối không viết `rate=6%` vì `%` sẽ biến phần còn lại của dòng thành chú thích LaTeX!
     * Bắt buộc bọc `{...}` quanh giá trị có dấu phẩy: `value={0,(36)}`, `rows={head-tail:4,2}`, `given={u_3=7, u_8=22}`, `range={0, 7}`.
     * Phân biệt rạch ròi `\SeqVal{id.prop}` (cú pháp `#1` thuần mở rộng, không nhận `[]`, **không** tự làm ấm Lazy Cache) với `\SeqPrint` / `\SeqGet` (Dual-Entry, **tự động** làm ấm Lazy Cache).
     * Lưu ý $15$ macro bị `\SeqGet` cấm ghi đè và cơ chế `unit-scale=1e6` khi dùng `\SeqFormatShortAnswer` với tiền tệ hàng trăm triệu VNĐ.
5. **Trung thực $100\%$ Với Bản Phát hành `v3.0.0` (Zero Hallucination):**
   * Phản ánh chính xác các chi tiết triển khai thực tế của `fastseq-api-reference.md`: gói không nhận tùy chọn trong `\usepackage[...]{fastseq}`; phép biến đổi `\SeqTransform` dùng đúng tập `op` thực tế (`even`, `odd`, `shift`, `add`, `sub`, `mul`, `map`); `\SeqTikzSet` hỗ trợ khóa `sketch` (nét viết tay), `bg=` và `dark-theme=`.

---

<a id="phan-2"></a>
## Phần 2: Kiến trúc Bộ 8 Tập Manual & Quy ước Đặt tên Tệp

Bộ tài liệu gồm **01 tệp Mục lục Điều hướng Tổng (`manuals/README.md`)** và **08 tập Manual chuyên đề** đặt tên chuẩn theo quy ước `manual-<STT>_2026-11-22_<noi-dung>.md`:

```text
manuals/
├── README.md                                                                   # Bản đồ 8 tập manual, lộ trình đọc theo đối tượng & chỉ mục tra nhanh 40 lệnh
├── manual-01_2026-11-22_khoi-dong-nhanh-va-quy-tac-su-dung.md                  # Tập 1: Cài đặt, 3 mẫu Preamble, Bài thực hành 60 giây & 6 Quy tắc vàng
├── manual-02_2026-11-22_cap-so-cong-cap-so-nhan-tong-va-truy-xuat.md           # Tập 2: 9 lệnh — Cấp số (AP, GP, Check, RepeatDecimal), Tổng/Chỉ số & 3 lệnh Truy xuất
├── manual-03_2026-11-22_day-so-truy-hoi-sai-phan-gioi-han-va-quy-nap.md        # Tập 3: 6 lệnh — Dãy tổng quát, Truy hồi, Sai phân, Biến đổi, Giới hạn 6 dạng & Quy nạp 10.1
├── manual-04_2026-11-22_toan-tai-chinh-chuyen-de-12-3.md                       # Tập 4: 6 lệnh — Lãi đơn, Lãi kép & Lạm phát, Gửi góp, Vay trả góp, Quỹ rút & So sánh
├── manual-05_2026-11-22_bang-bieu-loi-giai-sgk-va-khao-thi-thpt-2025.md        # Tập 5: 9 lệnh — 6 lệnh Bảng/Lời giải SGK + 3 lệnh Khảo thí THPT 2025+
├── manual-06_2026-11-22_do-hoa-tikz-theme-va-truc-quan-hoa-day-so.md           # Tập 6: 6 lệnh — Theme 3 tầng (5 Preset, 16 màu, sketch) & 4 lệnh vẽ Dãy số / Bóng nảy
├── manual-07_2026-11-22_do-hoa-tikz-tai-chinh-va-tich-hop-nang-cao.md          # Tập 7: 4 lệnh — 3 lệnh biểu đồ Tài chính, Xuất tọa độ & Tích hợp TikZ thuần
└── manual-08_2026-11-22_xu-ly-loi-bay-thuong-gap-va-tra-cuu-nhanh.md           # Tập 8: 20 Mã lỗi l3msg, 10 Bẫy phổ biến, Sổ tay 19 Payload & 4 Kịch bản Tổng hợp
```

### Lộ trình Đọc Nhanh Theo Vai trò (Đưa vào `manuals/README.md`)

| Vai trò Người dùng | Lộ trình Đọc Đề xuất |
| :--- | :--- |
| **Giáo viên Toán 11 (Cấp số, Dãy số & Giới hạn)** | `manual-01` $\to$ `manual-02` $\to$ `manual-03` $\to$ `manual-05` $\to$ `manual-06` |
| **Giáo viên Dạy Chuyên đề 10.1 (Quy nạp) & 12.3 (Tài chính)** | `manual-01` $\to$ `manual-03` (mục Quy nạp) $\to$ `manual-04` $\to$ `manual-05` $\to$ `manual-07` |
| **Giáo viên Soạn Đề thi THPT 2025+ (Phần II & III)** | `manual-01` $\to$ `manual-02` (mục Truy xuất) $\to$ `manual-05` (mục Khảo thí) $\to$ `manual-08` |
| **Tác giả Slide Beamer & Sách Chuyên khảo** | `manual-01` $\to$ `manual-06` (Theme 3 tầng, `step=beamer`, `sketch`) $\to$ `manual-07` $\to$ `manual-08` |

---

<a id="phan-3"></a>
## Phần 3: Ma trận Độ phủ $100\%$ Toàn bộ $40$ Lệnh Công khai

Bảng dưới đây khóa chặt phân bổ $40 / 40$ lệnh công khai vào đúng $6$ tập chuyên môn (`manual-02` đến `manual-07`), bảo đảm $0$ **lệnh bỏ sót** và $0$ **trùng lặp rời rạc**:

| Tập Manual | Số lệnh | Danh sách Lệnh Phủ Toàn diện | Chuyên đề / Thành phần Kèm theo |
| :--- | :---: | :--- | :--- |
| **`manual-01`** | *(Nền tảng)* | *(Bài thực hành 60 giây với `\SeqFormula`, `\SeqLimit`, `\SeqPrint`, `\SeqTikzPlot`)* | 3 mẫu Preamble (`pdflatex`/`xelatex`/`lualatex`), nạp gói thuần `expl3`, 6 quy tắc vàng (`\%`, `{...}`, Lazy Cache, Fail-Before-Commit) |
| **`manual-02`** | **9** | `\SeqAP`, `\SeqGP`, `\SeqCheck`, `\SeqRepeatDecimal`, `\SeqFindIndex`, `\SeqSum`, `\SeqVal`, `\SeqPrint`, `\SeqGet` | Giải hệ `given`, xen $k$ số, chọn `sign`, tìm tham số $m$ (`QuadRad`), tổng Faulhaber/telescoping, $8$ kiểu `fmt`, $15$ macro bảo vệ |
| **`manual-03`** | **6** | `\SeqFormula`, `\SeqRecurrence`, `\SeqDiff`, `\SeqTransform`, `\SeqLimit`, `\SeqInduction` | Khảo sát đơn điệu/bị chặn, truy hồi bậc 1–2/phân tuyến tính ($\Delta=0$), nội suy Newton, $7$ phép `op`, $6$ dạng giới hạn THPT + $N_0(\varepsilon)$, $4$ dạng quy nạp |
| **`manual-04`** | **6** | `\FinSimple`, `\FinCompound`, `\FinSavings`, `\FinLoan`, `\FinAnnuity`, `\FinCompare` | Lãi kép rời rạc & liên tục ($Pe^{rt}$), EAR, sức mua lạm phát, gửi góp đầu/cuối kỳ, vay EMI vs Gốc đều ($B_N=0$), bài toán ngược & NPV |
| **`manual-05`** | **9** | `\SeqPrintTermsTable`, `\SeqExplainProgression`, `\SeqExplainLimit`, `\SeqPrintInduction`, `\FinPrintSchedule`, `\FinExplainPlan`, `\SeqBuildTrueFalse`, `\SeqPrintTrueFalseItems`, `\SeqFormatShortAnswer` | Tự chia bảng $>10$ cột, tam giác sai phân, lịch trả nợ `{head-tail:h,t}` & `longtable`, 4 mức `NB`/`TH`/`VD`/`VDC`, chế độ `student` ẩn tuyệt đối, 4 ô ký tự + `unit-scale` |
| **`manual-06`** | **6** | `\SeqTikzSet`, `\SeqTikzDefineStyle`, `\SeqTikzPlot`, `\SeqTikzCobweb`, `\SeqTikzPartialSums`, `\SeqTikzGeometric` | $5$ Preset (`sgk-vietnam`..`blueprint-dark`), $16$ màu RGB, `bg=` & `dark-theme=` & `sketch=true`, dải $\varepsilon$, Beamer fallback, Cobweb 80 điểm, $3$ mô hình CSN hình học |
| **`manual-07`** | **4** | `\FinTikzCashFlow`, `\FinTikzBreakdown`, `\FinTikzCompare`, `\SeqTikzExportCoords` | Trục dòng tiền $0\dots N$, cột chồng Gốc+Lãi (`pattern` đen trắng), so sánh 3 chỉ số (`payment`/`cum-interest`/`balance`), Smart Context & ghép TikZ thuần |
| **`manual-08`** | *(Tổng hợp)* | *(Đối chiếu toàn bộ $40$ lệnh)* | Từ điển $20$ mã lỗi `l3msg` (Sai $\to$ Đúng), Checklist $10$ bẫy phổ biến, Sổ tay $19$ loại Payload (`kind`), $4$ kịch bản End-to-End |
| **TỔNG CỘNG** | **$40 / 40$** | **Độ phủ $100\%$ lệnh công khai `fastseq` `v3.0.0`** | **Độ phủ $100\%$ Preset, Màu RGB, Payload & Mã lỗi** |

---

<a id="phan-4"></a>
## Phần 4: Đề cương Chi tiết Từng Tập Manual (`manual-01` đến `manual-08`)

### Tập 1 — `manuals/manual-01_2026-11-22_khoi-dong-nhanh-va-quy-tac-su-dung.md`
* **Mục tiêu:** Giúp người dùng biên dịch thành công tài liệu đầu tiên trong $5$ phút và tránh toàn bộ các lỗi nhập môn phổ biến nhất.
* **Nội dung chi tiết:**
  1. **Giới thiệu nhanh `fastseq` `v3.0.0`:** Thuần TeX (`expl3`), tính số nguyên lớn không tràn ($2^{64}-1$, $50!$), không cần `--shell-escape`, không có tùy chọn trong `\usepackage{fastseq}`.
  2. **Chọn Engine & 3 Mẫu Preamble Copy–Paste:**
     * Mẫu 1: `LuaLaTeX` / `XeLaTeX` (`fontspec`, khuyến nghị cho tiếng Việt Unicode).
     * Mẫu 2: Đa engine tự động (`iftex` + `\usepackage[T5]{fontenc}` cho `pdfLaTeX`).
     * Mẫu 3: Khởi tạo kèm cấu hình giao diện TikZ dùng chung (`\SeqTikzDefineStyle`).
  3. **Bài thực hành 60 giây đầu tiên:** Khai báo dãy $u_n = \frac{3n-2}{n+1}$ $\to$ tính giới hạn kèm $\varepsilon = 0{,}4$ $\to$ in lời giải SGK $\to$ vẽ đồ thị $(n, u_n)$ có dải băng $\varepsilon$.
  4. **Sáu quy tắc vàng để dùng `fastseq` không bao giờ lỗi:**
     * *Quy tắc 1 — Dual-Entry:* `\SeqAP{c1}[u1=1, d=3]` tương đương `\SeqAP[id=c1, u1=1, d=3]`.
     * *Quy tắc 2 — Luôn thoát dấu phần trăm `\%`:* Viết `rate=6\%` (hoặc `rate=0.06`), **cấm** viết `rate=6%`.
     * *Quy tắc 3 — Luôn bọc `{...}` quanh giá trị chứa dấu phẩy:* `value={0,(36)}`, `rows={head-tail:4,2}`, `given={u_3=7, u_8=22}`, `range={0, 7}`.
     * *Quy tắc 4 — Tính bất biến & Fail-Before-Commit:* ID hợp lệ `[a-zA-Z0-9_-]+` (khác `na`, `all`); không ghi đè ID cũ; lệnh lỗi sẽ không tạo ID rác.
     * *Quy tắc 5 — Hiểu đúng `\SeqVal` vs `\SeqPrint`/`\SeqGet`:* `\SeqVal{id.prop}` không có `[]` và không tự kích hoạt Lazy Cache; `\SeqPrint`/`\SeqGet` tự động tính lười.
     * *Quy tắc 6 — Smart Context của TikZ:* Đứng độc lập tự mở `tikzpicture`, đặt trong `tikzpicture` có sẵn tự mở `scope`.

### Tập 2 — `manuals/manual-02_2026-11-22_cap-so-cong-cap-so-nhan-tong-va-truy-xuat.md`
* **Mục tiêu:** Làm chủ $6$ lệnh Cấp số & Tổng và $3$ lệnh Truy xuất dữ liệu dùng xuyên suốt cả gói.
* **Nội dung chi tiết:**
  1. **Phần A — Cấp số cộng & Cấp số nhân (`\SeqAP`, `\SeqGP`):**
     * $3$ cách khởi tạo: trực tiếp `(u1, d/q)`, giải hệ 2 phương trình (`given={u_3=7, u_8=22}` hoặc `{u_3+u_5=20, S_6=57}`), và xen $k$ số (`insert=5, between={2, 20}`).
     * Cấp số nhân lùi vô hạn (`is_convergent`, `infinite_sum`, `bouncing_distance`), xử lý căn bậc chẵn bằng `sign=positive|negative` (tránh lỗi `ambiguous-gp-sign`), tính $S_{64} = 2^{64}-1$ không tràn số.
  2. **Phần B — Kiểm định, Tìm tham số $m$ & Đổi số tuần hoàn (`\SeqCheck`, `\SeqRepeatDecimal`):**
     * Kiểm tra dãy số cụ thể (`type=auto|ap|gp`, đọc `first_fail_index`) và giải phương trình tham số $m$ (`param=m`, kể cả nghiệm vô tỉ căn thức).
     * Đổi số thập phân tuần hoàn dương & âm (`value={0,(36)}`, `value={-2,1(45)}`) sang phân số tối giản `BigRat`.
  3. **Phần C — Bài toán ngược & Tổng hữu hạn (`\SeqFindIndex`, `\SeqSum`):**
     * Tìm chỉ số $n$ thỏa `cond={S_n >= 100}` hay `u_n = 298` (`max-n=10000`, đọc `found`, `n`, `term_at_n`, `sum_at_n`).
     * Tính tổng từ dãy có sẵn (`of=<seq>`) hoặc biểu thức (`expr={1/(k*(k+1))}`), bật `closed-form=true` cho Faulhaber, tổng sai phân (telescoping) và CSC$\times$CSN; xử lý biên `from > to` trả `0`.
  4. **Phần D — Bộ Ba Truy xuất Dot-Notation (`\SeqVal`, `\SeqPrint`, `\SeqGet`):**
     * Bảng so sánh trực diện $3$ lệnh.
     * `\SeqVal`: dùng trong `\fpeval`, `\inteval`, `\edef` và cảnh báo Lazy Cache.
     * `\SeqPrint`: hướng dẫn đủ $8$ định dạng `fmt` (`auto`, `frac`, `dec`, `surd`, `money`, `percent`, `list`, `raw`), `decimals`, `decimal-mark=comma|dot` và `unit-scale=1e6`.
     * `\SeqGet`: lưu biến cục bộ `into=\myVal` và danh sách $15$ macro hệ thống bị cấm ghi đè.

### Tập 3 — `manuals/manual-03_2026-11-22_day-so-truy-hoi-sai-phan-gioi-han-va-quy-nap.md`
* **Mục tiêu:** Làm chủ $6$ lệnh trọng tâm của phần Dãy số tổng quát, Giới hạn (Toán 11) và Quy nạp (Chuyên đề 10.1).
* **Nội dung chi tiết:**
  1. **Dãy cho bởi công thức tổng quát (`\SeqFormula`):** Cú pháp biểu thức (phân thức, căn thức, lũy thừa, `(-1)^n`, `sin`, `cos`), `start-index=0|1`, đọc kết quả khảo sát `monotonicity`, `boundedness`, `lower_bound`, `upper_bound`.
  2. **Dãy truy hồi (`\SeqRecurrence`):** Truy hồi bậc $1$ ($p u_n + r$), bậc $2$ (Fibonacci và trường hợp nghiệm đặc trưng kép $\Delta=0$ cho $(A+Bn)r^n$), phân tuyến tính (cảnh báo `division-by-zero`), bật `closed-form=true`, đọc `char_roots`, `fixed_point`.
  3. **Bảng sai phân & Nội suy đa thức (`\SeqDiff`):** Từ `terms={1,4,9,16,25}` hoặc `of=<seq>`, chỉnh `count`, `max-order`, đọc `order`, `poly_degree`, `formula` và ô `delta.<k>.<i>`.
  4. **Biến đổi & Tách dãy con (`\SeqTransform`):** Minh họa đầy đủ $7$ phép `op` thực tế trong mã nguồn (`even`, `odd`, `shift` với `shift-by=`, `add`, `sub`, `mul`, `map`).
  5. **Giới hạn dãy số 6 dạng & Mốc $N_0(\varepsilon)$ (`\SeqLimit`):** Chạy trên dãy có sẵn `{<seq>}` hoặc biểu thức trực tiếp `[expr={...}]`; minh họa đủ $6$ dạng (`rational`, `radical-conjugate`, `exponential`, `telescoping-sum`, `squeeze`, `recurrence-weierstrass`), các trạng thái `finite`/`plus-inf`/`minus-inf`/`divergent`, và giải tìm `n0` & `first_n_in_band` theo `epsilon=`.
  6. **Chứng minh Quy nạp Toán học (`\SeqInduction`):** Minh họa đủ $4$ dạng `type=sum|div|ineq|strong`, tùy chỉnh `base`, `rel`, `divisor`, `k-symbol`, `verify-up-to`.

### Tập 4 — `manuals/manual-04_2026-11-22_toan-tai-chinh-chuyen-de-12-3.md`
* **Mục tiêu:** Làm chủ trọn bộ $6$ lệnh Toán Tài chính ứng dụng Chuyên đề 12.3 (cả bài toán xuôi lẫn bài toán ngược).
* **Nội dung chi tiết:**
  1. **Quy ước chung của nhóm `\Fin*`:** Thoát `\%` cho lãi suất (`rate=6\%`), `rate-unit=yearly|monthly`, đơn vị tiền tệ (`currency=VND|USD`), làm tròn (`round-to=1|1000|0.01`), cách kích hoạt **bài toán ngược** bằng khóa `target=`.
  2. **Lãi đơn (`\FinSimple`):** Tính xuôi $A = P(1+rt)$ và giải ngược $P, r, t$.
  3. **Lãi kép & Lạm phát (`\FinCompound`):** $5$ kỳ ghép lãi (`yearly`, `semiannual`, `quarterly`, `monthly`, `continuous` cho $Pe^{rt}$), đọc lãi suất hiệu dụng `effective_rate` (EAR), sức mua thực `real_value` với `inflation=3\%`, giải ngược số kỳ làm tròn lên.
  4. **Gửi tiết kiệm định kỳ (`\FinSavings`):** Phân biệt `timing=begin` (đầu kỳ chuẩn SGK VN) và `timing=end` (cuối kỳ), vốn ban đầu `initial=`, giải ngược mức gửi `deposit` hoặc số tháng tối thiểu `periods` (minh họa ngưỡng sát biên $S_{19} < 100\text{tr} \le S_{20} \Rightarrow 20$ tháng).
  5. **Vay trả góp ngân hàng (`\FinLoan`):** So sánh `method=equal-payment` (EMI) và `method=equal-principal` (gốc đều – lãi giảm dần); giải thích cơ chế kỳ cuối tự điều chỉnh để `row.<N>.end = 0`; giải ngược khi truyền `payment=` (và cảnh báo `unsolvable-system` khi `payment <= P*r`).
  6. **Quỹ rút tiền định kỳ (`\FinAnnuity`) & So sánh phương án (`\FinCompare`):** Tính `max_periods` (trả `inf` nếu $W \le Pr$), tính hiện giá NPV khi ẩn `principal`, và so sánh 2 gói vay/tiết kiệm đọc `interest_diff`, `final_diff`, `better_plan`.

### Tập 5 — `manuals/manual-05_2026-11-22_bang-bieu-loi-giai-sgk-va-khao-thi-thpt-2025.md`
* **Mục tiêu:** Hướng dẫn giáo viên xuất nhanh bảng biểu, lời giải tự luận chuẩn SGK và bộ câu hỏi Khảo thí THPT 2025+ chỉ bằng 1–2 dòng lệnh.
* **Nội dung chi tiết:**
  1. **Bảng số hạng & Tam giác sai phân (`\SeqPrintTermsTable`):** `orientation=horizontal|vertical` (tự tách nhiều bảng khi $>10$ cột), `show-sum=true`, `fmt=frac|dec`, và tự nhận diện đối tượng `diff` để tô đậm hàng sai phân hằng.
  2. **Ba lệnh lời giải tự luận Dãy số (`\SeqExplainProgression`, `\SeqExplainLimit`, `\SeqPrintInduction`):** So sánh `style=textbook` vs `compact`, tùy chọn `show-system`, `show-monotone`, `show-epsilon`.
  3. **Lịch trả nợ & Phân tích tài chính (`\FinPrintSchedule`, `\FinExplainPlan`):**
     * Bảng 6 cột chuẩn ngân hàng, chế độ rút gọn `rows={head-tail:4,2}` *(nhấn mạnh bọc `{...}`!)* cho khoản vay 36–360 tháng, chia đơn vị `unit-scale=1e6`, ngắt trang tự động `page-breaks=true` (`longtable`).
     * Xuất bài giải phân tích tài chính kèm công thức và điều chỉnh lạm phát (`show-formula`, `show-inflation`).
  4. **Hệ thống Khảo thí THPT 2025+ (`\SeqBuildTrueFalse`, `\SeqPrintTrueFalseItems`, `\SeqFormatShortAnswer`):**
     * Sinh bộ $4$ ý `NB`/`TH`/`VD`/`VDC` tái lập theo `seed` cho cả Dãy số lẫn Tài chính.
     * In đề học sinh (`mode=student` — khẳng định luôn ẩn đáp án/mức độ kể cả khi ghi `show-levels=true`), in đáp án (`mode=key`) và lời giải (`mode=solution`) với `layout=1col|2col`.
     * Chuẩn hóa Trả lời ngắn $\le 4$ ô: quy đổi `unit-scale=1e6` (vd `133.822.558` $\to$ `134`), `decimals=auto|0..3`, `decimal-mark=comma|dot`, lưu vào `into=\macro` (bảo toàn giá trị cũ của `\macro` nếu xảy ra `short-answer-overflow`).

### Tập 6 — `manuals/manual-06_2026-11-22_do-hoa-tikz-theme-va-truc-quan-hoa-day-so.md`
* **Mục tiêu:** Làm chủ hệ thống Theme Engine 3 tầng và $4$ lệnh vẽ đồ họa cho Dãy số, Giới hạn, Truy hồi và Cấp số nhân hình học.
* **Nội dung chi tiết:**
  1. **Hệ thống Theme 3 Tầng (`\SeqTikzSet`, `\SeqTikzDefineStyle`):**
     * Bảng so sánh $5$ Preset (`sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`).
     * Bảng $16$ màu RGB dựng sẵn (`fgPrimary`..`fgYellow`, bao gồm `fgChalkBg` cho bảng xanh phấn!).
     * Hướng dẫn dùng khóa `bg=` (tự đồng bộ màu `halo`), `dark-theme=true` và khóa **`sketch=true`** tạo phong cách vẽ tay Handwriting ngay bằng 1 cờ duy nhất!
  2. **Đồ thị điểm rời rạc & Dải hội tụ $\varepsilon$ (`\SeqTikzPlot`):** Chỉnh `from`, `count`, `limit=`, `show-limit-line`, `show-epsilon-band=true`, `connect-dots`, và trình chiếu `step=beamer` (tự hạ cấp an toàn trên lớp `article`).
  3. **Biểu đồ mạng nhện Cobweb (`\SeqTikzCobweb`):** Vẽ $y=x$, $y=f(x)$ (80 điểm mẫu), đường gấp khúc mũi tên (`show-arrows=true`) và điểm bất động (`show-fixed-point=true`) cho dãy truy hồi.
  4. **Tổng riêng phần (`\SeqTikzPartialSums`):** Cột $S_1 \dots S_k$ tiến dần tới đường tiệm cận `show-infinite-line=true`.
  5. **Mô hình hình học CSN lùi vô hạn (`\SeqTikzGeometric`):** Trình diễn trọn bộ $3$ chế độ chuẩn SGK Toán 11 — `mode=bouncing-ball` (quả bóng nảy), `mode=nested-square` (hình vuông lồng nhau) và `mode=nested-triangle` (tam giác đều nội tiếp).

### Tập 7 — `manuals/manual-07_2026-11-22_do-hoa-tikz-tai-chinh-va-tich-hop-nang-cao.md`
* **Mục tiêu:** Làm chủ $3$ biểu đồ tài chính chuyên nghiệp Chuyên đề 12.3 và kỹ thuật ghép lớp TikZ thuần qua `\SeqTikzExportCoords`.
* **Nội dung chi tiết:**
  1. **Sơ đồ Trục thời gian Dòng tiền (`\FinTikzCashFlow`):** Tùy chỉnh `max-periods=6`, `unit-scale=1e6`, `unit-label={tr.đ}`, `width=9.5cm`.
  2. **Biểu đồ Cột chồng Gốc / Lãi & Đường Dư nợ (`\FinTikzBreakdown`):** Giải thích cơ chế Auto-Scaling chống tràn `! Dimension too large` với vốn hàng trăm triệu đồng, đường dư nợ `show-balance-line=true`, và chế độ in photocopy `theme=exam-bw` tự dùng họa tiết gạch chéo `pattern=north east lines` phân biệt Gốc vs Lãi.
  3. **Biểu đồ So sánh 2 Phương án Tài chính (`\FinTikzCompare`):** Minh họa cả $3$ chỉ số `metric=payment`, `cum-interest` và `balance`.
  4. **Xuất Tọa độ & Tích hợp TikZ thuần (`\SeqTikzExportCoords` & Smart Context):** Cách đặt `\SeqTikzPlot` / `\FinTikzBreakdown` bên trong `\begin{tikzpicture}...\end{tikzpicture}` (tự mở `scope`) rồi dùng `\SeqTikzExportCoords{A}[prefix=pt-, count=10, width=..., height=...]` để vẽ thêm mũi tên, khoanh vùng chú thích bằng `\draw`/`\node` khớp tọa độ $100\%$.

### Tập 8 — `manuals/manual-08_2026-11-22_xu-ly-loi-bay-thuong-gap-va-tra-cuu-nhanh.md`
* **Mục tiêu:** Sổ tay giải cứu tức thì khi biên dịch lỗi và tài liệu tra cứu tổng hợp cuối cùng.
* **Nội dung chi tiết:**
  1. **Từ điển $20$ Mã lỗi `l3msg` Cho Người Dùng:** Phân thành $4$ nhóm (Định danh & Khóa; Số học & Cấu trúc Dãy; Toán Tài chính; Khảo thí & Đồ họa) — mỗi lỗi ghi rõ **Thông báo gốc** $\to$ **Nguyên nhân** $\to$ **Đoạn mã Sai vs Đoạn mã Sửa Đúng**.
  2. **Checklist $10$ Bẫy Phổ biến & Mẹo Thực hành Chuẩn:** Mở rộng từ Mục 8 của `fastseq-api-reference.md` (nhấn mạnh `rate=6\%`, ngoặc `{...}`, `\SeqVal` vs Lazy Cache, tiếng Việt trên `pdflatex` vs `xelatex`/`lualatex`, `head-tail`, bảo vệ 15 macro, kiểm tra `is_convergent` trước khi vẽ `SeqTikzGeometric`).
  3. **Sổ tay Thuộc tính Nhanh Cho $19$ Loại Đối tượng (`kind`):** Bảng gọn nhẹ lọc ra đúng các trường `<id>.<prop>` người dùng cần đọc qua `\SeqVal`/`\SeqPrint`/`\SeqGet`.
  4. **4 Kịch bản Thực chiến Tổng hợp (End-to-End Recipes):**
     * *Kịch bản A (Toán 11 — Cấp số & Tổng):* Giải hệ CSC, xen số, tìm $m$, đổi `0,(36)` và tổng sai phân.
     * *Kịch bản B (Toán 11 & CĐ 10.1 — Giới hạn, Truy hồi & Quy nạp):* Dãy phân thức + đồ thị dải $\varepsilon$ + lời giải SGK + Cobweb + chứng minh quy nạp 3 bước.
     * *Kịch bản C (CĐ 12.3 & Đề thi THPT 2025+):* Vay 120 triệu EMI vs Gốc đều + lịch trả nợ + biểu đồ cột chồng `exam-bw` + 4 ý Đúng/Sai + Trả lời ngắn 4 ô (`unit-scale=1e6`).
     * *Kịch bản D (Bài giảng Beamer & Quả bóng nảy):* Slide trình chiếu `\SeqTikzPlot[step=beamer]` kết hợp `\SeqTikzGeometric[mode=bouncing-ball]` trên phong cách `sketch=true`.

---

<a id="phan-5"></a>
## Phần 5: Khuôn mẫu Bắt buộc Cho Mỗi Lệnh & Mỗi Ví dụ MWE

Mọi lệnh được trình bày trong `manual-02` đến `manual-07` **bắt buộc** tuân theo cấu trúc $6$ phần nhất quán để người đọc dễ lướt và tra cứu trong $5$ giây:

1. **Tiêu đề & Mục đích 1 câu:** Tên lệnh + mô tả tác vụ cốt lõi + nhãn phân loại cú pháp (*Dual-Entry* hay *Chỉ nhận `{id}` / `[...]`*).
2. **Cú pháp chuẩn:** 1 dòng tối giản dùng ngay + 1 khối đầy đủ các khóa hay dùng.
3. **Bảng Khóa Tham số (`Keys`) Dễ hiểu:** Cột `Khóa` | `Giá trị nhận` | `Mặc định` | `Giải thích thực tế cho người dùng` (in đậm các khóa **bắt buộc**).
4. **Thuộc tính hay dùng nhất sau khi chạy:** Liệt kê $4$–$8$ đường dẫn `<id>.<prop>` thiết thực nhất (dẫn chiếu sang `manual-08` để xem bảng đầy đủ).
5. **Ví dụ Tự chạy (Copy–Paste MWE) & Kết quả PDF Dự kiến:** Tài liệu LaTeX hoàn chỉnh, dùng chuẩn `rate=6\%` và preamble tương thích 3 engine, kèm kết quả số học đối chiếu chính xác.
6. **Hộp Mẹo / Cảnh báo (`> [!TIP]` / `> [!WARNING]`):** Chốt nhanh bẫy liên quan trực tiếp đến lệnh đó.

---

<a id="phan-6"></a>
## Phần 6: Quy trình Kiểm chứng Kỹ thuật & Biên dịch Đa Engine (`QA Gate`)

Trước khi hoàn tất từng Sprint, bắt buộc chạy đủ $4$ cổng kiểm định:

1. **Kiểm toán Độ phủ ($100\%$ Coverage Audit):**
   * Đối chiếu toàn bộ lệnh trong `manual-02`..`manual-07` với Bảng $2.1$ và Bảng $2.3$ của `fastseq-api-reference.md`: bắt buộc đạt $40 / 40$ **lệnh**, $19 / 19$ **loại Payload**, $5 / 5$ **preset**, $16 / 16$ **màu RGB**, $15 / 15$ **macro bảo vệ** và $20 / 20$ **mã lỗi `l3msg`**.
2. **Kiểm toán Chống Lệch chuẩn (`Spec-Sync Audit`):**
   * Xác minh tuyệt đối **không** dùng `rate=6%` chưa thoát dấu `\`; mọi giá trị có dấu phẩy đều bọc `{...}`; `\SeqTransform` dùng đúng `op` (`even`, `odd`, `shift`, `add`, `sub`, `mul`, `map`); `\SeqVal` không truyền `[...]`; không bịa package option trong `\usepackage{fastseq}`.
3. **Biên dịch Thử Toàn bộ Ví dụ MWE trên 3 Engine (`Multi-Engine Compile Check`):**
   * Trích xuất toàn bộ khối ```` ```latex ```` tự chạy trong cả $8$ tập manual và biên dịch thực tế bằng `pdflatex`, `xelatex` và `lualatex` cùng mã nguồn `fastseq v3.0.0`.
   * Yêu cầu: $0$ lỗi biên dịch, $0$ `Package fastseq Error` ngoài ý muốn (trừ các mẫu minh họa lỗi có chủ đích trong `manual-08`), và toàn bộ con số dự kiến (vd. `133.822.558`, `115.436.514`, `20.528.269`, `20` tháng, `40` m, `-118/55`) khớp $100\%$ kết quả biên dịch thật.
4. **Kiểm tra Liên kết & Định dạng (`Link & Formatting Audit`):**
   * Mọi liên kết neo `#anchor` giữa `manuals/README.md` và $8$ tập manual hoạt động chính xác; toàn bộ công thức toán dùng chuẩn LaTeX `$ ... $` / `$$ ... $$`; sạch bóng thuật ngữ nội bộ `expl3`.

---

<a id="phan-7"></a>
## Phần 7: Lộ trình Thực thi Theo Sprint & Tiêu chí Nghiệm thu (`DoD`)

### 7.1. Lộ trình Thực thi 4 Sprint Cuốn chiếu

| Sprint | Sản phẩm Bàn giao trong `manuals/` | Số lệnh phủ | Mốc Kiểm tra (Checkpoint) |
| :--- | :--- | :---: | :--- |
| **Sprint 1 — Nền tảng, Cấp số & Truy xuất** | `manuals/README.md` (khung), `manual-01_2026-11-22_...md`, `manual-02_2026-11-22_...md` | $9 / 40$ | Biên dịch sạch mọi MWE Tập 1 & 2 trên 3 engine; xác minh đủ 8 kiểu `fmt`, 15 macro cấm, `ambiguous-gp-sign` và `value={-2,1(45)}`. |
| **Sprint 2 — Dãy số, Quy nạp & Tài chính 12.3** | `manual-03_2026-11-22_...md`, `manual-04_2026-11-22_...md` | $+12 \to 21 / 40$ | Biên dịch sạch mọi MWE Tập 3 & 4; khớp chính xác `limCan=2`, `rec1` ($L=6$), `sqDiff` ($n^2$), `tk1` (`133.822.558`), `sav1` (`20` tháng), `vayDeu` (`row.6.end=0`). |
| **Sprint 3 — Bảng biểu, Đề thi & Đồ họa TikZ** | `manual-05_2026-11-22_...md`, `manual-06_2026-11-22_...md`, `manual-07_2026-11-22_...md` | $+19 \to 40 / 40$ | Biên dịch sạch mọi MWE bảng (`{head-tail:4,2}`), đề thi 4 ô (`student` không lộ đáp án) và 10 lệnh TikZ (đủ 5 preset, `sketch=true`, `exam-bw` pattern, Beamer fallback). |
| **Sprint 4 — Xử lý lỗi, Tra cứu & QA Tổng** | `manual-08_2026-11-22_...md`, hoàn thiện `manuals/README.md`, chạy 4 bước QA Gate | $40 / 40$ ($100\%$) | Đủ 20 mã lỗi `l3msg`, 19 Payload, 4 Kịch bản End-to-End biên dịch 0 lỗi trên cả 3 engine TeX. |

### 7.2. Tiêu chí Nghiệm thu Cuối cùng (`Definition of Done`)

* [ ] Toàn bộ $8$ tệp manual trong `manuals/` tuân thủ chính xác quy tắc đặt tên `manual-<STT>_2026-11-22_<noi-dung>.md` cùng tệp điều hướng `manuals/README.md`.
* [ ] Đạt độ phủ $40 / 40$ **lệnh công khai ($100\%$)**, $19 / 19$ **loại Payload**, $5 / 5$ **preset TikZ**, $16 / 16$ **màu RGB**, $15 / 15$ **macro bảo vệ** và $20 / 20$ **mã lỗi `l3msg`**.
* [ ] Không chứa ký hiệu hay hàm nội bộ `expl3` gây rối mắt cho người dùng cuối.
* [ ] $100\%$ ví dụ MWE tự chạy trong cả $8$ tập manual tuân thủ quy ước `rate=6\%` và `{...}`, biên dịch $0$ lỗi trên `pdflatex`, `xelatex`, `lualatex` và có kết quả khớp hoàn toàn với `fastseq v3.0.0`.
* [ ] Mọi liên kết chéo, mục lục 2 cấp và định dạng bảng biểu hiển thị sạch đẹp, dễ hiểu và dễ tra cứu.