# KẾ HOẠCH BIÊN SOẠN BỘ TÀI LIỆU HƯỚNG DẪN SỬ DỤNG (`plan-013`)

## Xây Dựng Bộ Manual Người Dùng Chuẩn Xuất Bản Cho Gói LaTeX `fasttrig` (`v3.0.0`)

* **Mã kế hoạch:** `plan-013`
* **Ngày lập:** `2026-11-23`
* **Tài liệu nguồn đầu vào:** `fasttrig-api-reference.md` (`fasttrig v3.0.0`, phát hành `2026-11-23`) + Mã nguồn thực tế trong `src/fasttrig-*.sty` & `drivers/fasttrig-*.sty`
* **Thư mục đầu ra mục tiêu:** `manuals/`
* **Quy tắc đặt tên tệp bắt buộc:** `manuals/manual-<STT>_2026-11-23_<noi-dung>.md` (kèm tệp điều hướng tổng `manuals/README.md`)
* **Mục tiêu chất lượng thực thi (Flash-to-Hydrogen Blueprint):** Mỗi pha được thiết kế thành **Quy trình Thao tác Chuẩn (SOP)** có danh sách kiểm tra nguyên tử, khuôn mẫu Markdown cố định, luật cấm viết tắt, bảng đối chiếu giải quyết mâu thuẫn tài liệu nguồn và cổng kiểm chứng biên dịch thật ngay sau từng pha — giúp mô hình thực thi nhẹ/tốc độ cao (như Gemini 3.8 Flash) đạt chất lượng đầu ra tương đương cấp cao nhất (*Hydrogen-grade*).
* **Độ phủ cam kết:** $100\%$ bề mặt API người dùng — trọn bộ **$42 / 42$ lệnh LaTeX2e**, **$13$ lược đồ Payload (`schema`)**, **$5$ chủ đề TikZ (`theme`)**, **$5$ lớp PGF**, **$11$ màu chuẩn (`ft*`)**, **$20$ mã chẩn đoán lỗi `l3msg`** và toàn bộ bẫy kỹ thuật thực tế.

---

## MỤC LỤC KẾ HOẠCH

1. [Cơ chế Đảm bảo Chất lượng Hydrogen cho Mô hình Thực thi (Execution Guardrails)](#phan-1)
2. [Kiến trúc Bộ 8 Tập Manual & Ma trận Độ phủ $100\%$ ($42/42$ Lệnh)](#phan-2)
3. [Khuôn mẫu Chuẩn Bắt buộc Cho Từng Lệnh & Từng Ví dụ MWE](#phan-3)
4. [Phase 0 — Kiểm toán Thực địa & Phân xử 16 Xung đột Trong Tài liệu Nguồn *(Bắt buộc chạy đầu tiên)*](#phase-0)
5. [Phase 1 — Dựng Cổng Điều hướng `README.md`, Tập 1 (Khởi động) & Tập 2 (Góc, Biến đổi, Truy xuất)](#phase-1)
6. [Phase 2 — Tập 3 (Tam giác, Sóng, Cực trị, Thực tế) & Tập 4 (Phương trình, Tham số, BPT, Họ nghiệm)](#phase-2)
7. [Phase 3 — Tập 5 (Bảng biểu, Lời giải SGK & Khảo thí THPT 2025+)](#phase-3)
8. [Phase 4 — Tập 6 (Theme & Đường tròn Lượng giác) & Tập 7 (Đồ thị Sóng, Tam giác, Mô hình, Tọa độ)](#phase-4)
9. [Phase 5 — Tập 8 (20 Mã lỗi, Bẫy Thường gặp, Sổ tay 13 Payload & 4 Kịch bản Tổng hợp)](#phase-5)
10. [Phase 6 — Cổng Kiểm định Tự động Toàn cục & Nghiệm thu Cuối cùng (`Final QA Gate`)](#phase-6)

---

<a id="phan-1"></a>
## Phần 1: Cơ chế Đảm bảo Chất lượng Hydrogen cho Mô hình Thực thi (Execution Guardrails)

Để tránh $4$ nguyên nhân kinh điển khiến các mô hình thực thi nhanh bị giảm chất lượng khi viết tài liệu dài (*trộn lẫn cú pháp mâu thuẫn*, *viết tắt/bỏ sót ở nửa sau*, *lọt thuật ngữ nội bộ `expl3`*, *ví dụ LaTeX không biên dịch được*), mọi pha trong kế hoạch này bắt buộc tuân thủ **5 Luật Thép**:

1. **Luật 1 — Mã nguồn thật là Trọng tài Tối thượng (Source-Code-First Tie-Breaker):**
   * Trong `fasttrig-api-reference.md` hiện tồn tại **$16$ điểm vênh** giữa **Mục 3** (`l3keys` Schemas) và **Mục 4** (Đặc tả chi tiết từng lệnh — xem danh sách tại [Phase 0](#phase-0)).
   * **Cấm tuyệt đối** việc đoán bừa hoặc chép cả hai kiểu khóa mâu thuẫn vào manual. Mọi tên khóa, giá trị mặc định và cú pháp trong `manuals/` phải lấy từ **Bảng Chân lý Đã Xác minh** sinh ra ở Phase 0 sau khi đọc trực tiếp `src/fasttrig-*.sty` và `drivers/fasttrig-*.sty`.
2. **Luật 2 — Tường lửa Khán giả Tuyệt đối (Zero `expl3` Leakage):**
   * Người đọc của `manuals/` là **giáo viên Toán THPT, học sinh, tác giả đề thi/sách**.
   * **Cấm tuyệt đối** xuất hiện trong nội dung `manuals/*.md` các chuỗi nội bộ sau: `\fasttrig_`, `\__fasttrig_`, `\l__fasttrig_`, `\g__fasttrig_`, `:nn`, `:nnN`, `:VVN`, `prop`, `tl`, `clist`, `xorshift32`, `\c_empty_tl`, `ltcmd`.
   * *Chuyển dịch ngôn ngữ:* Thay `clist` $\to$ *"danh sách cách nhau bởi dấu phẩy"*; thay `fp` $\to$ *"số thực"*; thay `prop` $\to$ *"dữ liệu đã lưu của đối tượng"*; thay `Lazy Cache Warming` $\to$ *"tự động tính khi cần"*.
3. **Luật 3 — Cấm Viết tắt & Cấm Cắt xén (Zero Lazy Compression):**
   * **Cấm tuyệt đối** các cụm từ trốn việc: *"tương tự lệnh trên"*, *"xem thêm trong tài liệu API"*, *"các khóa còn lại dễ hiểu"*, *"v.v."* thay cho danh sách khóa cụ thể.
   * Mỗi pha chỉ viết **tối đa $2$ tệp manual** để giữ toàn bộ ngữ cảnh ở trạng thái sắc nét nhất.
4. **Luật 4 — Biên dịch Thật Ngay Tại Chỗ (Compile-Every-MWE Rule):**
   * $100\%$ ví dụ MWE trong mỗi tập manual phải là tài liệu LaTeX độc lập chạy được ngay (`\documentclass` đến `\end{document}`), được trích xuất và **biên dịch kiểm chứng thực tế** trên máy trước khi chuyển sang pha kế tiếp.
   * Ghi kết quả PDF dự kiến khớp chính xác $100\%$ với kết quả biên dịch thật (không tự nhẩm sai phép tính căn thức hoặc số nghiệm).
5. **Luật 5 — Chuẩn Toán học LaTeX & Định dạng Thẩm mỹ:**
   * Mọi ký hiệu toán học trong văn bản Markdown phải viết bằng cú pháp LaTeX (`$\pi$`, `$\le$`, `$\ge$`, `$\pm$`, `$\times$`, `$\in$`, `$\mathbb{R}$`, `$^\circ$`, `$\to$`), tuyệt đối không trộn ký tự Unicode toán học rời rạc.

---

<a id="phan-2"></a>
## Phần 2: Kiến trúc Bộ 8 Tập Manual & Ma trận Độ phủ $100\%$ ($42/42$ Lệnh)

### 2.1. Cây Thư mục Đầu ra Trong `manuals/`

```text
manuals/
├── README.md                                                                       # Mục lục tổng, 4 lộ trình đọc & chỉ mục tra nhanh 42 lệnh
├── manual-01_2026-11-23_khoi-dong-nhanh-va-quy-tac-su-dung.md                      # Tập 1: Cài đặt, 3 mẫu Preamble, Bài tập 60s & 6 Quy tắc vàng
├── manual-02_2026-11-23_goc-luong-giac-bien-doi-dang-thuc-va-truy-xuat.md          # Tập 2: 9 lệnh — Góc, Biến đổi, Kiểm chứng đẳng thức & 3 lệnh Truy xuất
├── manual-03_2026-11-23_tam-giac-ham-song-cuc-tri-va-mo-hinh-thuc-te.md            # Tập 3: 4 lệnh — Giải tam giác, Hàm sóng, GTLN–GTNN & Mô hình thực tế
├── manual-04_2026-11-23_phuong-trinh-tham-so-bat-phuong-trinh-va-ho-nghiem.md      # Tập 4: 7 lệnh — PT, Tham số m, BPT & Đại số họ nghiệm trên đường tròn
├── manual-05_2026-11-23_bang-bieu-loi-giai-sgk-va-khao-thi-thpt-2025.md            # Tập 5: 11 lệnh — 8 lệnh Bảng/Lời giải SGK & 3 lệnh Khảo thí THPT 2025+
├── manual-06_2026-11-23_do-hoa-tikz-theme-va-duong-tron-luong-giac.md              # Tập 6: 7 lệnh — Theme, 5 lớp PGF, 11 màu & 5 lệnh Đường tròn lượng giác
├── manual-07_2026-11-23_do-hoa-tikz-do-thi-song-tam-giac-mo-hinh-va-toa-do.md      # Tập 7: 4 lệnh — Vẽ Sóng, Tam giác, Mô hình thực tế & Xuất tọa độ
└── manual-08_2026-11-23_xu-ly-loi-bay-thuong-gap-va-tra-cuu-nhanh.md               # Tập 8: 20 mã lỗi l3msg, 8 bẫy thực tế, 13 Payload & 4 Kịch bản End-to-End
```

### 2.2. Ma trận Phân bổ $42 / 42$ Lệnh Công khai (Zero Omission Lock)

| Tập Manual | Số lệnh | Danh sách Đích danh Các Lệnh Phải Có (Kiểm đếm Chính xác) | Phụ trợ Kèm theo |
| :--- | :---: | :--- | :--- |
| **`manual-01`** | *(Nền tảng)* | *(Ví dụ nhập môn kết hợp `\TrigSolveEq`, `\TrigExcludeRoots`, `\TrigFilterDomain`, `\TrigTikzUnitCircle`)* | 3 mẫu Preamble (`pdflatex` T5, `xelatex`/`lualatex`), 6 quy tắc vàng, cơ chế biên dịch đơn lượt |
| **`manual-02`** | **9** | `\TrigAngle`, `\TrigFromValue`, `\TrigReduce`, `\TrigConvert`, `\TrigIdentity`, `\TrigVerify`, `\TrigVal`, `\TrigPrint`, `\TrigGet` | Bảng góc đặc biệt bội $\frac{\pi}{12}$, 6 nhóm công thức, phân biệt `\TrigVal` vs `\TrigPrint`, 15 macro bị bảo vệ |
| **`manual-03`** | **4** | `\TrigTriangle`, `\TrigWave`, `\TrigExtrema`, `\TrigModel` | 5 trường hợp giải tam giác (gồm SSA 2 nhánh), 19 yếu tố tam giác, hàm sóng, GTLN–GTNN, mô hình thực tế |
| **`manual-04`** | **7** | `\TrigSolveEq`, `\TrigParamEq`, `\TrigSolveIneq`, `\TrigRootSet`, `\TrigCombineRoots`, `\TrigExcludeRoots`, `\TrigFilterDomain` | 6 dạng PT lượng giác, biện luận $m$, BPT cơ bản, đại số gộp/loại điểm ngọn trên $[0, 2\pi)$, lọc & tổng nghiệm |
| **`manual-05`** | **11** | `\TrigPrintValueTable`, `\TrigPrintSignTable`, `\TrigPrintTriangleReport`, `\TrigPrintSolutions`, `\TrigExplainEq`, `\TrigPrintDomainRoots`, `\TrigExplainAngle`, `\TrigExplainExtrema`, `\TrigBuildTrueFalse`, `\TrigPrintTrueFalseItems`, `\TrigFormatShortAnswer` | Bảng giá trị (`||`), bảng biến thiên, 6 lệnh lời giải SGK tiếng Việt, Đúng/Sai 4 mức `NB`–`VDC`, Trả lời ngắn $\le 4$ ô OMR |
| **`manual-06`** | **7** | `\TrigTikzSet`, `\TrigTikzDefineStyle`, `\TrigTikzBaseCircle`, `\TrigTikzDirectedArc`, `\TrigTikzPlotPoints`, `\TrigTikzAxisLine`, `\TrigTikzUnitCircle` | 5 Preset Theme, 5 lớp PGF (`ftbg` $\to$ `ftlabels`), 11 màu RGB `ft*`, cung xoắn ốc $> 2\pi$, trục $\tan/\cot$, Beamer overlay |
| **`manual-07`** | **4** | `\TrigTikzDrawWave`, `\TrigTikzDrawTriangle`, `\TrigTikzDrawModel`, `\TrigTikzExportCoords` | Đồ thị sóng chia vạch $\pi$ & ngắt tiệm cận, vẽ tam giác có đường cao/ngoại tiếp, mô hình thực tế, xuất `\coordinate` |
| **`manual-08`** | *(Tổng hợp)* | *(Đối chiếu đủ $42/42$ lệnh)* | Từ điển 20 mã lỗi `l3msg` (Sai $\to$ Sửa Đúng), 8 bẫy kỹ thuật, Sổ tay 13 Payload, 4 Kịch bản End-to-End |
| **TỔNG CỘNG** | **$42 / 42$** | **Độ phủ $100\%$ không bỏ sót bất kỳ lệnh nào** | **Độ phủ $100\%$ Theme, Màu, Payload & Mã lỗi** |

---

<a id="phan-3"></a>
## Phần 3: Khuôn mẫu Chuẩn Bắt buộc Cho Từng Lệnh & Từng Ví dụ MWE

Mọi lệnh trong `manual-02` đến `manual-07` **bắt buộc** viết đúng theo khung Markdown $6$ phần dưới đây (không đảo thứ tự, không bỏ phần):

```markdown
<a id="cmd-<ten-lenh-chu-thuong>"></a>
### <STT>. `\Trig<TenLenh>` — <Tiêu đề ngắn nêu đúng tác dụng>

* **Công dụng:** <Đúng 1–2 câu rõ ràng, nêu bài toán thực tế giải quyết được.>
* **Cách gọi:** <Ghi rõ: *Hỗ trợ 2 cách viết (Dual-Entry)*, hoặc *Chỉ nhận `[...]`*, hoặc *Mở rộng trực tiếp*>.

#### Cú pháp chuẩn
```latex
% Cách viết tối giản (dùng ngay cho 80% tình huống):
\Trig<TenLenh>{...}[...]

% Cách viết đầy đủ các khóa thường dùng:
\Trig<TenLenh>{...}[...]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :---: | :--- |
| **`<khóa bắt buộc>`** | ... | *(bắt buộc)* | ... |
| `<khóa tùy chọn>` | ... | `...` | ... |

#### Thuộc tính hay dùng nhất sau khi chạy
*(Bỏ qua mục này nếu là lệnh chỉ để in/vẽ không tạo đối tượng mới.)*
* `<id>.<prop1>`: ...
* `<id>.<prop2>`: ...

#### Ví dụ Tự chạy (Copy–Paste Ready)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}
  % Mã ví dụ hoàn chỉnh, có chú thích tiếng Việt rõ ràng
\end{document}
```
> **Kết quả PDF dự kiến:** <Ghi chính xác từng giá trị số/căn thức/hình vẽ đã đối chiếu sau khi biên dịch thử.>

> [!TIP] / > [!WARNING]
> <Mẹo dùng nhanh hoặc bẫy hay gặp gắn trực tiếp với lệnh này.>
```

---

<a id="phase-0"></a>
## Phase 0 — Kiểm toán Thực địa & Phân xử 16 Xung đột Trong Tài liệu Nguồn *(Bắt buộc chạy đầu tiên)*

> **Tại sao Phase 0 quyết định chất lượng Hydrogen?**
> Qua kiểm toán kỹ `fasttrig-api-reference.md`, **Mục 3** (`l3keys` Schemas) và **Mục 4** (Đặc tả chi tiết từng lệnh) đang có **$16$ điểm mâu thuẫn về tên khóa và chữ ký**. Nếu nhảy vào viết manual ngay, mô hình sẽ tạo ra các ví dụ MWE không thể biên dịch được.

### Bước thực thi (Step-by-Step SOP cho Gemini 3.8 Flash)
1. **Đọc trực tiếp mã nguồn thực tế** của gói trong workspace:
   * Mở lần lượt các tệp `src/fasttrig-*.sty` và `drivers/fasttrig-*.sty` (và `drivers/fasttrig-tikz-themes.code.tex`).
   * Tìm toàn bộ các khối `\keys_define:nn { fasttrig / ... }` và `\NewDocumentCommand` / `\NewExpandableDocumentCommand`.
2. **Phân xử dứt điểm toàn bộ $16$ cặp xung đột sau** và ghi kết quả thật vào bảng kiểm soát tạm (không lưu nháp vào `manuals/`, chỉ dùng làm chuẩn xác thực xuyên suốt Phase 1–6):

| # | Lệnh có xung đột trong `fasttrig-api-reference.md` | Mục 3 ghi | Mục 4 ghi | Hành động xác minh từ mã nguồn `.sty` |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `\TrigAngle` | `angle`, `unit`, `principal-range` | `deg`, `rad`, `exact`, `quadrant` | Kiểm tra `\keys_define:nn { fasttrig / angle }` trong `src/fasttrig-angle.sty` |
| 2 | `\TrigFromValue` | `given`, `quadrant`, `range`, `var`, `eval` | `func`, `val`, `quadrant`, `exact` | Kiểm tra `fasttrig / from-value` trong `src/fasttrig-angle.sty` |
| 3 | `\TrigReduce` | `expr`, `var` | `angle`, `period`, `target` | Kiểm tra `fasttrig / reduce` trong `src/fasttrig-transform.sty` |
| 4 | `\TrigConvert` | `angle`, `to`, `print` | `from`, `to`, `val`, `exact` | Kiểm tra `fasttrig / convert` trong `src/fasttrig-angle.sty` |
| 5 | `\TrigIdentity` | `op`, `expr`, `target` | `type`, `arg1`, `arg2`, `func` | Kiểm tra `fasttrig / identity` trong `src/fasttrig-transform.sty` |
| 6 | `\TrigVerify` | `lhs`, `rhs`, `var`, `context` | `lhs`, `rhs`, `samples`, `tolerance` | Kiểm tra `fasttrig / verify` trong `src/fasttrig-verify.sty` |
| 7 | `\TrigWave` | `expr`, `var` | `func`, `A`, `omega`, `phi`, `C` | Kiểm tra `fasttrig / wave` trong `src/fasttrig-wave.sty` |
| 8 | `\TrigModel` | `type=ferris-wheel\|tower-height\|harmonic`, `radius`, `base-dist` | `type=tide\|ferris-wheel\|temperature`, `min`, `max`, `peak-time` | Kiểm tra `fasttrig / model` trong `src/fasttrig-model.sty` |
| 9 | `\TrigSolveEq` | `expr`, `var`, `k-symbol`, `unit`, `auto-domain` | `type`, `func`, `val`, `expr`, `var`, `domain` | Kiểm tra `fasttrig / equation` trong `src/fasttrig-equation.sty` |
| 10 | `\TrigParamEq` | `expr`, `param`, `cond`, `interval` | `type`, `a`, `b`, `m-expr`, `condition` | Kiểm tra `fasttrig / param-eq` trong `src/fasttrig-param.sty` |
| 11 | `\TrigSolveIneq` | `expr`, `var`, `k-symbol`, `unit` | `func`, `op`, `val`, `period` | Kiểm tra `fasttrig / inequality` trong `src/fasttrig-inequality.sty` |
| 12 | `\TrigRootSet` & Nhóm 4 | `families`, `source`, `exclude`, `into`, `interval` | `base`, `step`, `sources`, `conditions`, `domain` | Kiểm tra `src/fasttrig-roots.sty` |
| 13 | `\TrigPrint` & `\TrigGet` | `fmt`, `decimals`, `decimal-mark` / `[into=\macro]` | `precision`, `format`, `unit` / `{\macro}[fallback=...]` | Kiểm tra `src/fasttrig-access.sty` |
| 14 | Nhóm `\TrigPrint*` (Table Driver) | `angles`, `funcs`, `show-deg`, `show-rad` | `angles`, `funcs`, `unit`, `style` | Kiểm tra `drivers/fasttrig-table-driver.sty` |
| 15 | Nhóm Khảo thí (`fasttrig-exam`) | `domain`, `seed`, `into` / `mode`, `layout`, `show-levels` / `decimals`, `decimal-mark`, `into` | `source`, `claims` / `show-answers`, `layout` / `precision`, `max-chars` | Kiểm tra `drivers/fasttrig-exam.sty` |
| 16 | Nhóm TikZ & Hành vi trùng ID | `\TrigTikzSet[...]`, 5 preset; ID bất biến (`immutable`) | `\TrigTikzSet{...}`, màu `ftBlue`..; cho phép ghi đè `duplicate-id` Warning | Kiểm tra `drivers/fasttrig-tikz-driver.sty`, `themes.code.tex` & `src/fasttrig-store.sty` |

### Cổng thoát Phase 0 (Exit Gate)
* [ ] Đã xác nhận chính xác từ mã nguồn `.sty`: chữ ký thật (`ltcmd`), danh sách khóa thật, giá trị mặc định thật, tên trường `<id>.<prop>` thật và hành vi thật khi trùng ID của toàn bộ $42$ lệnh.
* [ ] Chỉ chuyển sang Phase 1 khi đã có bảng chân lý $100\%$ thống nhất (không còn bất kỳ xung đột nào).

---

<a id="phase-1"></a>
## Phase 1 — Dựng Cổng Điều hướng `README.md`, Tập 1 (Khởi động) & Tập 2 (Góc, Biến đổi, Truy xuất)

### Sản phẩm Bàn giao (3 tệp)
1. `manuals/README.md` *(khung điều hướng hoàn chỉnh + bảng chỉ mục đủ 42 lệnh với neo `#cmd-...`)*
2. `manuals/manual-01_2026-11-23_khoi-dong-nhanh-va-quy-tac-su-dung.md`
3. `manuals/manual-02_2026-11-23_goc-luong-giac-bien-doi-dang-thuc-va-truy-xuat.md` *(phủ $9/42$ lệnh)*

### Quy trình Thực thi Từng bước (SOP)
1. **Viết `manuals/README.md`:**
   * Bảng giới thiệu $8$ tập manual kèm mô tả phạm vi lệnh và liên kết tương đối.
   * $4$ lộ trình đọc nhanh theo vai trò: (a) Giáo viên Toán 9–10 (Hệ thức lượng); (b) Giáo viên Toán 11 (Hàm số, PT, BPT lượng giác); (c) Giáo viên Soạn Đề thi THPT 2025+; (d) Tác giả Slide Beamer & Sách chuyên khảo.
   * Bảng tra cứu nhanh đủ $42$ lệnh (STT, Tên lệnh, Nhóm chức năng, Liên kết nhảy thẳng tới đúng Tập & neo `#cmd-...`).
2. **Viết `manual-01_2026-11-23_khoi-dong-nhanh-va-quy-tac-su-dung.md`:**
   * Mục 1: Giới thiệu `fasttrig v3.0.0` (thuần TeX, biên dịch 1 lượt *Single-Pass*, không cần `--shell-escape`, tương thích `pdflatex`/`xelatex`/`lualatex`, không cần tùy chọn khi `\usepackage{fasttrig}`).
   * Mục 2: $3$ mẫu Preamble Copy–Paste (`XeLaTeX`/`LuaLaTeX` dùng `fontspec`; Đa engine tự động với `iftex` + `T5`; Preamble có cấu hình theme TikZ mặc định).
   * Mục 3: Bài thực hành 60 giây hoàn chỉnh (1 bài toán ngắn giải phương trình/góc + in lời giải + vẽ đường tròn lượng giác).
   * Mục 4: **6 Quy tắc Vàng** dễ hiểu cho người mới:
     1. Cú pháp kép Dual-Entry (`\TrigCmd{id}[...]` vs `\TrigCmd[id=id, ...]`) và lỗi `conflicting-id`.
     2. Quy tắc đặt tên `id` (chỉ dùng chữ cái, số, `_`, `-`; xử lý trùng ID theo đúng kết quả kiểm toán Phase 0).
     3. Bọc `{...}` quanh biểu thức có dấu phẩy hoặc ngoặc vuông (như `interval={[0, 2*pi]}`, `angles={0, pi/6, ...}`).
     4. Phân biệt `\TrigVal` (dùng được trong `\fpeval`/TikZ, không tự tính lười) với `\TrigPrint` / `\TrigGet` (tự động tính lười).
     5. Luôn chỉ định miền hữu hạn khi đếm nghiệm hàm tuần hoàn.
     6. Lưu ý ký tự `_` trong văn bản thường và cách `fasttrig` bảo vệ $15$ macro hệ thống.
3. **Viết `manual-02_2026-11-23_goc-luong-giac-bien-doi-dang-thuc-va-truy-xuat.md`:**
   * Chia $3$ phần rõ ràng, áp dụng chuẩn Khuôn mẫu $6$ phần cho từng lệnh:
     * *Phần A — Góc & Quy đổi:* `\TrigAngle`, `\TrigFromValue`, `\TrigConvert`.
     * *Phần B — Biến đổi & Kiểm chứng Đẳng thức:* `\TrigReduce`, `\TrigIdentity`, `\TrigVerify`.
     * *Phần C — Bộ Ba Truy xuất Dữ liệu:* Bảng so sánh trực diện $3$ lệnh + chi tiết `\TrigVal`, `\TrigPrint`, `\TrigGet` (liệt kê rõ các macro hệ thống bị cấm ghi đè).

### Cổng thoát Phase 1 (Exit Gate)
* [ ] Trích xuất và biên dịch thành công $100\%$ các MWE trong `manual-01` và `manual-02` (`0` lỗi TeX, `0` lỗi `fasttrig`).
* [ ] Chạy kiểm tra từ khóa cấm `expl3` trên cả 3 tệp $\to$ `0` kết quả rò rỉ.
* [ ] Kiểm tra kết quả số học trong MWE khớp $100\%$ với PDF biên dịch thật.

---

<a id="phase-2"></a>
## Phase 2 — Tập 3 (Tam giác, Sóng, Cực trị, Thực tế) & Tập 4 (Phương trình, Tham số, BPT, Họ nghiệm)

### Sản phẩm Bàn giao (2 tệp)
1. `manuals/manual-03_2026-11-23_tam-giac-ham-song-cuc-tri-va-mo-hinh-thuc-te.md` *(phủ $+4 \to 13/42$ lệnh)*
2. `manuals/manual-04_2026-11-23_phuong-trinh-tham-so-bat-phuong-trinh-va-ho-nghiem.md` *(phủ $+7 \to 20/42$ lệnh)*

### Quy trình Thực thi Từng bước (SOP)
1. **Viết `manual-03_2026-11-23_tam-giac-ham-song-cuc-tri-va-mo-hinh-thuc-te.md`:**
   * **`\TrigTriangle`:** Hướng dẫn rõ cả $5$ dạng dữ kiện (SSS, SAS, ASA/AAS, Tam giác vuông, và SSA 2 nhánh kèm cảnh báo `ambiguous-ssa-triangle`); bảng tra nhanh các thuộc tính hình học ($a, b, c, A, B, C, S, R, r, h_a, m_a, \dots$).
   * **`\TrigWave`:** Hướng dẫn khảo sát hàm điều hòa, đọc chu kỳ $T$, biên độ, tập giá trị, tiệm cận đứng (với $\tan/\cot$) và mốc cực trị.
   * **`\TrigExtrema`:** Minh họa ít nhất $2$ ví dụ: hàm bậc nhất $a\sin x + b\cos x + c$ và hàm bậc hai / phân thức trên $\mathbb{R}$ hoặc đoạn $[a, b]$ (kèm cảnh báo `zero-denominator-extrema`).
   * **`\TrigModel`:** Minh họa đầy đủ các chế độ thực tế được hỗ trợ thật trong `src/fasttrig-model.sty` (Vòng quay Ferris, Đo chiều cao tháp 2 góc nâng, Thủy triều / Dao động điều hòa).
2. **Viết `manual-04_2026-11-23_phuong-trinh-tham-so-bat-phuong-trinh-va-ho-nghiem.md`:**
   * *Phần A — Giải PT, Tham số & BPT:*
     * **`\TrigSolveEq`:** Minh họa từ phương trình cơ bản đến bậc nhất $a\sin x + b\cos x = c$, bậc hai và tự động loại ĐKXĐ (`auto-domain`).
     * **`\TrigParamEq`:** Minh họa tìm $m$ để phương trình có nghiệm, vô nghiệm và đếm đúng $k$ nghiệm trên đoạn $[a, b]$.
     * **`\TrigSolveIneq`:** Minh họa giải BPT cơ bản (như $\sin x > \frac{1}{2}$ hoặc $\sin x \ge \frac{1}{2}$) và cách đọc cung mở/đóng trên $[0, 2\pi)$.
   * *Phần B — Đại số Họ nghiệm trên Đường tròn:*
     * **`\TrigRootSet`:** Khai báo thủ công họ nghiệm $x = \alpha + kT$.
     * **`\TrigCombineRoots`:** Minh họa phép gộp thông minh nhiều họ nghiệm cách đều thành 1 họ tối giản duy nhất (ví dụ gộp $\frac{\pi}{6}+k\pi$, $\frac{5\pi}{6}+k\pi$, $\frac{\pi}{2}+k\pi$ thành $\frac{\pi}{6}+k\frac{\pi}{3}$).
     * **`\TrigExcludeRoots`:** Minh họa loại nghiệm vi phạm ĐKXĐ mẫu số và giữ lại tọa độ điểm loại để vẽ dấu $\times$.
     * **`\TrigFilterDomain`:** Minh họa phân biệt biên đóng `[0, 2*pi]` vs biên mở `(0, 2*pi)`, đếm số nghiệm và tính tổng các nghiệm.

### Cổng thoát Phase 2 (Exit Gate)
* [ ] Trích xuất và biên dịch thành công $100\%$ mọi MWE trong `manual-03` và `manual-04` (`0` lỗi).
* [ ] Xác minh các trường hợp biên trong MWE (tam giác $(5, 7, 8)$ góc $60^\circ$, gộp họ nghiệm, lọc đóng vs mở) cho đúng đáp số thực tế.
* [ ] Kiểm tra rò rỉ từ khóa `expl3` $\to$ `0`.

---

<a id="phase-3"></a>
## Phase 3 — Tập 5 (Bảng biểu, Lời giải SGK & Khảo thí THPT 2025+)

### Sản phẩm Bàn giao (1 tệp chuyên sâu)
* `manuals/manual-05_2026-11-23_bang-bieu-loi-giai-sgk-va-khao-thi-thpt-2025.md` *(phủ $+11 \to 31/42$ lệnh)*

### Quy trình Thực thi Từng bước (SOP)
1. **Phần A — Bảng Tra cứu & Bảng Biến thiên ($2$ lệnh):**
   * **`\TrigPrintValueTable`:** Hướng dẫn tùy chỉnh danh sách góc `angles`, danh sách hàm `funcs`, hàng độ/radian và cách hiển thị ký hiệu kỳ dị `||` tại $\tan 90^\circ, \cot 0^\circ$.
   * **`\TrigPrintSignTable`:** Minh họa lập bảng biến thiên / xét dấu cho hàm sóng trên 1 chu kỳ, hiển thị cực trị và đường tiệm cận `||`.
2. **Phần B — Sáu Lệnh Xuất Lời giải Tự luận SGK ($6$ lệnh):**
   * **`\TrigPrintTriangleReport`**, **`\TrigPrintSolutions`**, **`\TrigExplainEq`**, **`\TrigPrintDomainRoots`**, **`\TrigExplainAngle`**, **`\TrigExplainExtrema`**.
   * Với mỗi lệnh, chỉ rõ **loại đối tượng đầu vào hợp lệ** (để người dùng không gặp lỗi `wrong-object-kind`) và kèm ví dụ chạy đầy đủ từ khởi tạo đối tượng đến xuất lời giải.
3. **Phần C — Bộ Động cơ Khảo thí THPT 2025+ ($3$ lệnh):**
   * **`\TrigBuildTrueFalse`:** Giải thích rõ cách sinh 4 ý Đúng/Sai chuẩn định dạng THPT 2025+ (dùng đúng cú pháp đã xác minh ở Phase 0), cách tái lập đề bằng `seed` (hoặc truyền `claims`).
   * **`\TrigPrintTrueFalseItems`:** Minh họa đối chiếu giữa bản đề học sinh (ẩn đáp án) và bản giáo viên (kèm đáp án, mức độ `NB`–`VDC` và lời giải), bố cục 1 cột vs 2 cột.
   * **`\TrigFormatShortAnswer`:** Giải thích quy tắc làm tròn nửa-xa-không (*Half-Away-From-Zero*), loại bỏ `-0`, dấu phẩy `,` vs chấm `.`, giới hạn tối đa **$4$ ký tự** trên phiếu OMR và cách xử lý khi gặp `short-answer-overflow`.

### Cổng thoát Phase 3 (Exit Gate)
* [ ] Đủ $11/11$ lệnh đều có bảng khóa đầy đủ và MWE biên dịch thành công `0` lỗi (đặc biệt kiểm tra không thiếu `\usepackage{amsmath}` hay `booktabs` nếu có dùng).
* [ ] Xác minh bản đề học sinh của `\TrigPrintTrueFalseItems` không làm lộ đáp án trên PDF biên dịch thử.
* [ ] Kiểm tra rò rỉ từ khóa `expl3` $\to$ `0`.

---

<a id="phase-4"></a>
## Phase 4 — Tập 6 (Theme & Đường tròn Lượng giác) & Tập 7 (Đồ thị Sóng, Tam giác, Mô hình, Tọa độ)

### Sản phẩm Bàn giao (2 tệp)
1. `manuals/manual-06_2026-11-23_do-hoa-tikz-theme-va-duong-tron-luong-giac.md` *(phủ $+7 \to 38/42$ lệnh)*
2. `manuals/manual-07_2026-11-23_do-hoa-tikz-do-thi-song-tam-giac-mo-hinh-va-toa-do.md` *(phủ $+4 \to 42/42$ lệnh)*

### Quy trình Thực thi Từng bước (SOP)
1. **Viết `manual-06_2026-11-23_do-hoa-tikz-theme-va-duong-tron-luong-giac.md`:**
   * **Mở đầu trực quan:** Giới thiệu ngắn gọn **5 lớp hiển thị PGF** (`ftbg` $\to$ `ftgrid` $\to$ `ftmain` $\to$ `ftpoints` $\to$ `ftlabels` giúp chữ không bị nét đè), **5 Preset Theme** (`sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`) và **bảng 11 màu công khai `ft*`** (`ftBlue`..`ftBlueprintBg`).
   * *Phần A — Cấu hình Theme ($2$ lệnh):* **`\TrigTikzSet`** và **`\TrigTikzDefineStyle`** (kèm ví dụ tạo style cá nhân và dùng `exam-bw` in photocopy đen trắng).
   * *Phần B — Vẽ Đường tròn Lượng giác Trọn gói & Ghép lớp ($5$ lệnh):*
     * **`\TrigTikzUnitCircle`:** Lệnh vẽ chính mạnh nhất — minh họa vẽ nghiệm phương trình kèm dấu $\times$ cho ĐKXĐ, nối đa giác đối xứng, đường gióng $\sin/\cos$, trục $\tan/\cot$, cung BPT và trình chiếu `step=beamer`.
     * **4 lệnh ghép lớp trong `tikzpicture`:** **`\TrigTikzBaseCircle`**, **`\TrigTikzDirectedArc`** (minh họa cung xoắn ốc khi góc $> 2\pi$), **`\TrigTikzPlotPoints`** (giải thích tính năng tự đẩy nhãn chống đè khi điểm gần nhau), **`\TrigTikzAxisLine`** (vẽ đường cắt $y=m, x=m$).
2. **Viết `manual-07_2026-11-23_do-hoa-tikz-do-thi-song-tam-giac-mo-hinh-va-toa-do.md`:**
   * **`\TrigTikzDrawWave`:** Minh họa vẽ sóng $\sin/\cos$ chia vạch bội phân số $\pi$, vẽ đường cắt `intersect=m` gióng xuống $Ox$, và vẽ hàm $\tan/\cot$ tự động ngắt nhánh kèm tiệm cận đứng nét đứt.
   * **`\TrigTikzDrawTriangle`:** Minh họa dựng tam giác tỉ lệ chuẩn kèm đường cao (`show-altitude` / `show-heights`), đường tròn ngoại tiếp (`show-circumcircle`) và nội tiếp (nếu hỗ trợ ở Phase 0).
   * **`\TrigTikzDrawModel`:** Minh họa sơ đồ trực quan bài toán thực tế (Vòng quay Ferris / Đo chiều cao tháp / Đồ thị thủy triều theo đúng cấu hình Phase 0).
   * **`\TrigTikzExportCoords`:** Hướng dẫn từng bước xuất tọa độ `\coordinate` kèm `prefix=` vào trong `tikzpicture` có sẵn rồi dùng `\draw` và `\node` TikZ thuần vẽ thêm chú thích, mũi tên hoặc cung phụ tùy biến.

### Cổng thoát Phase 4 (Exit Gate)
* [ ] Toàn bộ $11/11$ lệnh đồ họa TikZ có MWE biên dịch thành công ra PDF không lỗi `! Dimension too large` hay `Undefined control sequence`.
* [ ] Đã kiểm tra nhất quán $100\%$ cú pháp ngoặc (`[...]` vs `{...}`) với kết quả Phase 0.
* [ ] Kiểm tra rò rỉ từ khóa `expl3` $\to$ `0`.

---

<a id="phase-5"></a>
## Phase 5 — Tập 8 (20 Mã lỗi, Bẫy Thường gặp, Sổ tay 13 Payload & 4 Kịch bản Tổng hợp)

### Sản phẩm Bàn giao (1 tệp tổng hợp)
* `manuals/manual-08_2026-11-23_xu-ly-loi-bay-thuong-gap-va-tra-cuu-nhanh.md`

### Quy trình Thực thi Từng bước (SOP)
1. **Mục 1 — Từ điển $20$ Mã lỗi `l3msg` Cho Người dùng:**
   * Chia $20$ mã lỗi trong Mục 7 của `fasttrig-api-reference.md` thành $4$ nhóm dễ tra cứu:
     * *Nhóm 1 — Định danh & Khóa ($7$ mã):* `conflicting-id`, `missing-id`, `invalid-id`, `duplicate-id`, `unknown-id`, `wrong-object-kind`, `unknown-key`, `missing-required-key`, `incompatible-option`.
     * *Nhóm 2 — Góc, Giá trị & Tam giác ($5$ mã):* `invalid-angle-syntax`, `invalid-trig-value`, `undefined-trig-value`, `invalid-triangle-data`, `ambiguous-ssa-triangle`.
     * *Nhóm 3 — Cực trị, Phương trình & Khoảng ($3$ mã):* `zero-denominator-extrema`, `invalid-eq-syntax`, `invalid-interval-syntax`.
     * *Nhóm 4 — Khảo thí & Bảo vệ Macro ($3$ mã):* `insufficient-tf-candidates`, `short-answer-overflow`, `protected-macro-target`.
   * *Bắt buộc cho mỗi mã lỗi:* Bảng $4$ cột (`Mã lỗi & Mức độ` | `Khi nào gặp?` | `Đoạn mã Sai` | `Cách sửa Đúng`).
2. **Mục 2 — Checklist $8$ Bẫy Thực tế & Mẹo Thực hành Chuẩn:**
   * Tổng hợp trực quan các lưu ý ở Mục 8 của `fasttrig-api-reference.md`: ký tự `_` ngoài math mode, chỉ định đoạn hữu hạn khi đếm nghiệm hàm tuần hoàn, `\TrigVal` không tự làm ấm Lazy Cache, hành vi ghi đè/bất biến ID (theo Phase 0), biên dịch đơn lượt, tương thích tiếng Việt `pdflatex` vs `xelatex`/`lualatex`, bọc `{...}` quanh dấu phẩy, và bảo vệ 15 macro hệ thống.
3. **Mục 3 — Sổ tay Thuộc tính Nhanh Cho $13$ Loại Payload:**
   * Bảng rút gọn các trường `<id>.<prop>` người dùng thực sự cần đọc (chỉ giữ tên trường đã xác minh ở Phase 0) cho đủ $13$ schema: `angle`, `from-value`, `reduce`, `convert`, `identity`, `verify`, `triangle`, `wave`, `extrema`, `model`, `equation`/`roots`, `domain-roots`, `true-false`.
4. **Mục 4 — $4$ Kịch bản Thực chiến Tổng hợp (End-to-End Recipes):**
   * *Kịch bản A (Toán 11 — Phương trình có ĐKXĐ & Khảo thí THPT 2025+):* Giải PT $\to$ loại ĐKXĐ $\to$ lọc $[0, 2\pi]$ $\to$ vẽ đường tròn `exam-bw` $\to$ in lời giải + 4 ý Đúng/Sai + Trả lời ngắn 4 ô.
   * *Kịch bản B (Toán 11 — Hàm sóng, Bảng biến thiên & Bất phương trình):* Khảo sát sóng $\to$ in bảng biến thiên $\to$ vẽ đồ thị sóng $\pi$-ticks có đường cắt $y=m$ $\to$ vẽ cung BPT.
   * *Kịch bản C (Toán 10 — Giải tam giác & Ứng dụng Thực tế):* Giải tam giác $\to$ báo cáo 19 yếu tố $\to$ vẽ tam giác có đường cao/ngoại tiếp + bài toán mô hình thực tế kèm đồ thị.
   * *Kịch bản D (Chuyên đề & Tùy biến TikZ):* Tìm GTLN–GTNN $\to$ kiểm chứng đẳng thức $\to$ xuất tọa độ `\TrigTikzExportCoords` vẽ chú thích TikZ thuần.

### Cổng thoát Phase 5 (Exit Gate)
* [ ] Đủ $20/20$ mã lỗi có cặp ví dụ Sai $\to$ Đúng; đủ $13/13$ loại Payload.
* [ ] Cả $4$ Kịch bản End-to-End biên dịch thực tế thành công `0` lỗi trên `pdflatex` và `lualatex`.

---

<a id="phase-6"></a>
## Phase 6 — Cổng Kiểm định Tự động Toàn cục & Nghiệm thu Cuối cùng (`Final QA Gate`)

Đây là bước bắt buộc giúp đảm bảo thành phẩm do Gemini 3.8 Flash thực hiện đạt độ hoàn thiện chuẩn Hydrogen trước khi bàn giao:

### 6.1. Bốn Lệnh Kiểm toán Tự động (Chạy trên Terminal / Python Script)
1. **Kiểm toán Độ phủ $42/42$ Lệnh (`Coverage Audit`):** Quét toàn bộ `manuals/manual-02..07*.md` và đối chiếu với danh sách $42$ lệnh ở Bảng 2.2 — xác nhận đủ $42/42$ đề mục lệnh, đủ $42/42$ liên kết neo trong `manuals/README.md`, không có liên kết gãy.
2. **Kiểm toán Tường lửa Khán giả (`Zero-expl3 Audit`):** Quét regex trên toàn bộ `manuals/*.md` tìm `\fasttrig_`, `\__fasttrig_`, `\l__fasttrig_`, `\g__fasttrig_`, `:nn`, `:nN`, `clist`, `xorshift32`, `\c_empty_tl` — yêu cầu trả về **đúng $0$ kết quả**.
3. **Kiểm toán Định dạng Toán học (`Math-Notation Audit`):** Rà soát không có ký tự toán Unicode rời rạc (như `π`, `≤`, `≥`, `×`, `∈`, `ℝ`, `±`, `→`) nằm ngoài khối verbatim/code — tất cả đều dùng chuẩn LaTeX `$...$`.
4. **Biên dịch Hồi quy Toàn bộ MWE Đa Engine (`Full MWE Regression`):** Trích xuất toàn bộ khối ```` ```latex ```` hoàn chỉnh (`\documentclass`) trong cả $8$ tệp manual và biên dịch thử nghiệm trên cả **`pdflatex`**, **`xelatex`** và **`lualatex`** — yêu cầu **$100\%$ PASS** (`0` lỗi TeX, `0` lỗi `fasttrig` ngoài ý muốn).

### 6.2. Bảng Checkpoints Nghiệm thu Cuối cùng (`Definition of Done`)

* [ ] **CP-01:** Hoàn tất Phase 0 — $100\%$ trong $16$ điểm vênh của `fasttrig-api-reference.md` đã được phân xử theo đúng mã nguồn thật `src/*.sty` & `drivers/*.sty`.
* [ ] **CP-02:** Tất cả $8$ tệp manual trong `manuals/` tuân thủ đúng quy ước `manual-<STT>_2026-11-23_<noi-dung>.md` cùng `manuals/README.md`.
* [ ] **CP-03:** Phủ $100\%$ toàn bộ **$42 / 42$ lệnh công khai**, **$13 / 13$ Payload**, **$5$ Preset Theme**, **$5$ lớp PGF**, **$11$ màu `ft*`** và **$20 / 20$ mã lỗi `l3msg`**.
* [ ] **CP-04:** Mỗi lệnh đều tuân thủ trọn vẹn Khuôn mẫu $6$ phần, không viết tắt hay lược bỏ khóa, sạch hoàn toàn thuật ngữ `expl3`.
* [ ] **CP-05:** $100\%$ ví dụ MWE tự chạy và $4$ kịch bản End-to-End biên dịch `0` lỗi trên cả $3$ engine TeX, với kết quả PDF dự kiến khớp tuyệt đối thực tế.
* [ ] **CP-06:** Tất cả liên kết chéo và mục lục hoạt động chuẩn xác, văn phong tiếng Việt sư phạm tự nhiên, rõ ràng và dễ sử dụng.