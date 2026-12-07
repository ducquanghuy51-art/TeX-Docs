# KẾ HOẠCH XÂY DỰNG BỘ VÍ DỤ ĐỒ HỌA ĐA PHONG CÁCH (`plan-010`)

## Bộ Thư Mục Ví Dụ Trực Quan Hóa Toàn Diện Cho Gói LaTeX `fastseq` (`v3.0.0`)

* **Mã kế hoạch:** `plan-010`
* **Ngày lập:** `2026-11-22`
* **Tài liệu nguồn đối chiếu (SSOT):** Bộ tài liệu `manuals/manual-01` $\to$ `manual-08` (`fastseq` `v3.0.0`)
* **Thư mục đầu ra mục tiêu:** `examples/`
* **Quy tắc đặt tên thư mục & tệp bắt buộc:**
  * Thư mục từng ví dụ: `examples/example-<STT>_2026-11-22_<noi-dung>/`
  * Tệp nguồn & PDF tương ứng bên trong: `example-<STT>_2026-11-22_<noi-dung>.tex` $\to$ biên dịch ra `example-<STT>_2026-11-22_<noi-dung>.pdf`
* **Cam kết độ phủ:** $100\%$ năng lực đồ họa của `fastseq v3.0.0` (`10 / 10` lệnh TikZ, `5 / 5` preset dựng sẵn, `16 / 16` màu RGB chuẩn, khóa `bg=`, `dark-theme=`, `sketch=true`, `3 / 3` mô hình hình học CSN, `3 / 3` chỉ số so sánh tài chính, Auto-Scaling vốn hàng trăm triệu VNĐ, Smart Context + `\SeqTikzExportCoords`, và trình chiếu Beamer `step=beamer`) trên $8$ **phong cách mỹ thuật khác nhau** (bắt buộc có **phong cách Handwriting / Vở ghi Bút mực**).

---

## MỤC LỤC KẾ HOẠCH

1. [Kiến trúc Thư mục & Quy chuẩn Đặt tên trong `examples/`](#phan-1)
2. [Thiết kế Trình bày Song song: Hình vẽ + Mã `fastSeq` + Mã TikZ](#phan-2)
3. [Ma trận $8$ Bộ Ví dụ Phủ $100\%$ Khả năng Vẽ & $8$ Phong cách Mỹ thuật](#phan-3)
4. [Thiết kế Kỹ thuật Phong cách Handwriting (`sketch=true`) & Các Style Mở rộng](#phan-4)
5. [Đề cương Chi tiết Từng Thư mục Ví dụ (`example-01` $\to$ `example-08`)](#phan-5)
6. [Quy trình Biên dịch PDF Tự động & Cổng Kiểm định Chất lượng (`QA Gate`)](#phan-6)
7. [Lộ trình Thực thi Theo 4 Sprint & Tiêu chí Nghiệm thu (`DoD`)](#phan-7)

---

<a id="phan-1"></a>
## Phần 1: Kiến trúc Thư mục & Quy chuẩn Đặt tên trong `examples/`

Mỗi ví dụ được đóng gói trong một thư mục con riêng theo quy ước `example-<STT>_2026-11-22_<noi-dung>/`, vừa dễ quản lý, vừa giúp người dùng sao chép riêng từng thư mục về biên dịch độc lập thành PDF mà không lẫn tệp phụ trợ.

```text
examples/
├── README.md                                                                       # Danh mục tổng 8 ví dụ, bản đồ phong cách & hướng dẫn biên dịch 1 lệnh
├── build_examples.py                                                               # Script tự động biên dịch 8 thư mục sang PDF, kiểm log 0 lỗi & dọn rác .aux/.log
├── common/
│   └── fs-example-showcase.sty                                                     # Gói trình bày dùng chung (Thẻ 3 tầng Hình + Mã fastSeq + Mã TikZ, style Handwriting/Chalkboard/Parchment/Infographic + bảng literate UTF-8 tiếng Việt)
├── example-01_2026-11-22_he-thong-5-theme-16-mau-va-tuy-bien-3-tang/
│   ├── example-01_2026-11-22_he-thong-5-theme-16-mau-va-tuy-bien-3-tang.tex
│   └── example-01_2026-11-22_he-thong-5-theme-16-mau-va-tuy-bien-3-tang.pdf
├── example-02_2026-11-22_phong-cach-handwriting-phac-thao-vo-ghi/
│   ├── example-02_2026-11-22_phong-cach-handwriting-phac-thao-vo-ghi.tex
│   └── example-02_2026-11-22_phong-cach-handwriting-phac-thao-vo-ghi.pdf
├── example-03_2026-11-22_do-thi-day-so-gioi-han-va-dai-hoi-tu-epsilon/
│   ├── example-03_2026-11-22_do-thi-day-so-gioi-han-va-dai-hoi-tu-epsilon.tex
│   └── example-03_2026-11-22_do-thi-day-so-gioi-han-va-dai-hoi-tu-epsilon.pdf
├── example-04_2026-11-22_bieu-do-mang-nhen-cobweb-va-day-truy-hoi/
│   ├── example-04_2026-11-22_bieu-do-mang-nhen-cobweb-va-day-truy-hoi.tex
│   └── example-04_2026-11-22_bieu-do-mang-nhen-cobweb-va-day-truy-hoi.pdf
├── example-05_2026-11-22_tong-rieng-phan-va-hinh-hoc-csn-lui-vo-han/
│   ├── example-05_2026-11-22_tong-rieng-phan-va-hinh-hoc-csn-lui-vo-han.tex
│   └── example-05_2026-11-22_tong-rieng-phan-va-hinh-hoc-csn-lui-vo-han.pdf
├── example-06_2026-11-22_bieu-do-tai-chinh-dong-tien-goc-lai-va-so-sanh/
│   ├── example-06_2026-11-22_bieu-do-tai-chinh-dong-tien-goc-lai-va-so-sanh.tex
│   └── example-06_2026-11-22_bieu-do-tai-chinh-dong-tien-goc-lai-va-so-sanh.pdf
├── example-07_2026-11-22_tich-hop-tikz-thuan-smart-context-va-xuat-toa-do/
│   ├── example-07_2026-11-22_tich-hop-tikz-thuan-smart-context-va-xuat-toa-do.tex
│   └── example-07_2026-11-22_tich-hop-tikz-thuan-smart-context-va-xuat-toa-do.pdf
└── example-08_2026-11-22_trinh-chieu-tung-buoc-va-slide-beamer/
    ├── example-08_2026-11-22_trinh-chieu-tung-buoc-va-slide-beamer.tex
    └── example-08_2026-11-22_trinh-chieu-tung-buoc-va-slide-beamer.pdf
```

> **Cam kết tự độc lập của mã minh họa:** Gói `fs-example-showcase.sty` chỉ phụ trách khung trình bày đẹp mắt của trang ví dụ; toàn bộ đoạn mã `fastSeq` và mã TikZ in bên trong các hộp code **phải là mã chuẩn nguyên bản** mà người dùng chỉ cần copy–paste sang tài liệu `\usepackage{fastseq}` của mình là chạy được ngay.

---

<a id="phan-2"></a>
## Phần 2: Thiết kế Trình bày Song song: Hình vẽ + Mã `fastSeq` + Mã TikZ

Mỗi mục minh họa trong $8$ tệp PDF được trình bày theo **Thẻ Trưng bày 3 Tầng (Three-Pane Visual Showcase Card)** xây dựng bằng `tcolorbox` (`listings`, `skins`, `breakable`) — **tuyệt đối không dùng `minted` / `--shell-escape`**:

```text
┌────────────────────────────────────────────────────────────────────────────┐
│ [Thẻ #k] Tiêu đề minh họa  •  Phong cách: <Tên phong cách>                 │
├────────────────────────────────────────────────────────────────────────────┤
│  1. KẾT QUẢ HIỂN THỊ THỰC TẾ (Rendered Figure)                             │
│     [ Biểu đồ / Đồ thị / Mô hình hình học / Biểu đồ tài chính từ fastSeq ] │
├─────────────────────────────────────┬──────────────────────────────────────┤
│  2. MÃ NGUỒN fastSeq                │  3. MÃ TIKZ TÙY BIẾN / CẤU TRÚC LÕI  │
│  (Khai báo \Seq*/\Fin* và gọi lệnh  │  (Định nghĩa \SeqTikzDefineStyle,    │
│   vẽ \SeqTikz* / \FinTikz*...)      │   khóa *-style={...}, lệnh \draw/    │
│                                     │   \node TikZ thuần, hoặc giải phẫu   │
│                                     │   Z-Order 5 lớp mà fastSeq phát ra)  │
└─────────────────────────────────────┴──────────────────────────────────────┘
```

### Bốn Chuẩn Mực Trình Bày Bắt Buộc (Rút kinh nghiệm từ Kiểm định Thực tế)

1. **Tô màu cú pháp phân biệt 3 lớp:** Trong `listings`, tô riêng từ khóa `\Seq*` / `\Fin*` (xanh dương đậm `fgPrimary`), tên khóa `kebab-case` (tím/cam `fgIndigo`/`fgAmber`), và lệnh TikZ (`\draw`, `\fill`, `\node`, `decorate`, `random steps`, `pattern`, `Stealth` màu xanh teal `fgSecondary`).
2. **Bảo vệ $100\%$ Tiếng Việt Có Dấu Trong Hộp Mã (`listings` UTF-8 `literate=`):** Nạp bảng ánh xạ `literate=` đầy đủ $134$ ký tự chữ cái tiếng Việt UTF-8 (thường & hoa) ngay trong `fs-example-showcase.sty` để các dòng chú thích `% ...` và chuỗi nhãn `{Trả đều EMI, Gốc đều}` hiển thị sắc nét tuyệt đối, **không bị vỡ/đảo chữ** trên `lualatex`/`xelatex`.
3. **Hiển thị Đủ Cả 2 Góc độ TikZ:**
   * *Mã TikZ tùy biến người dùng:* Cách truyền `point-style={...}`, `limit-style={...}`, `bar-style={...}`, `bg=...`, `sketch=true`, và cách dùng `\SeqTikzExportCoords` kết hợp `\draw`, `\fill`, `\node` TikZ thuần.
   * *Giải phẫu Mã TikZ Lõi (Under-the-Hood Peek):* Có thẻ giải thích tường minh $5$ lớp Z-Order (`Lớp 1: bg & băng ε` $\to$ `Lớp 2: lưới & trục Nice Numbers` $\to$ `Lớp 3: cột/đường/y=L` $\to$ `Lớp 4: chấm điểm` $\to$ `Lớp 5: nhãn có halo`) giúp người dùng hiểu vì sao chữ không bao giờ bị nét đè.
4. **Chống Tràn Lề Tuyệt Đối:** Khổ giấy `A4` (`geometry`, lề `1.8cm`), hộp mã bật `breaklines=true`, cỡ chữ `\footnotesize\ttfamily`, kiểm soát `Overfull \hbox` $\le 10\text{pt}$.

---

<a id="phan-3"></a>
## Phần 3: Ma trận $8$ Bộ Ví dụ Phủ $100\%$ Khả năng Vẽ & $8$ Phong cách Mỹ thuật

| STT | Thư mục Ví dụ (`examples/...`) | Phong cách Mỹ thuật Đặc trưng | Lệnh `fastSeq` & TikZ Trọng tâm | Nội dung Minh họa |
| :---: | :--- | :--- | :--- | :--- |
| **01** | `example-01_2026-11-22_he-thong-5-theme-16-mau-va-tuy-bien-3-tang` | **Multi-Theme Matrix** (Đối chiếu đủ $5$ Preset + $16$ màu RGB) | `\SeqTikzSet`, `\SeqTikzDefineStyle`, `\SeqTikzPlot`, `\SeqFormula`, `\SeqLimit` | So sánh cùng một đồ thị trên $5$ preset (`sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`), bảng $16$ màu RGB chuẩn, cơ chế ghi đè `bg=` / `dark-theme=` và tự khôi phục khi thoát nhóm `{...}`. |
| **02** | `example-02_2026-11-22_phong-cach-handwriting-phac-thao-vo-ghi` | **Handwriting / Vở ghi Bút mực** *(BẮT BUỘC — `sketch=true` + giấy vở ô ly + bút nhớ)* | `\SeqTikzDefineStyle`, `\SeqTikzSet`, `\SeqTikzPlot`, `\SeqTikzCobweb`, `\SeqTikzGeometric`, `\FinTikzCashFlow` | Kết hợp khóa `sketch=true` có sẵn của `fastseq` với trang vở ô ly nền kem, đường lề đỏ, mực bút bi xanh/đỏ, bút nhớ vàng và phông chữ viết tay có đủ dấu tiếng Việt; phác thảo đồ thị dãy số, Cobweb, quả bóng nảy và trục dòng tiền. |
| **03** | `example-03_2026-11-22_do-thi-day-so-gioi-han-va-dai-hoi-tu-epsilon` | **Editorial Modern** (`modern-color` trên nền `fgBgLight`) | `\SeqFormula`, `\SeqLimit`, `\SeqTransform`, `\SeqTikzPlot`, `\SeqPrintTermsTable`, `\SeqExplainLimit` | Trình diễn mọi tùy chọn của `\SeqTikzPlot`: dãy tăng bị chặn có dải $\varepsilon$ và mốc $N_0$, dãy đan dấu `(-1)^n/n` với `connect-dots=true`, dãy phân kỳ, tách dãy con chẵn/lẻ bằng `\SeqTransform`, và giải phẫu Z-Order 5 lớp. |
| **04** | `example-04_2026-11-22_bieu-do-mang-nhen-cobweb-va-day-truy-hoi` | **Chalkboard Bảng đen Phấn màu** (`chalkboard-edu`: `preset=blueprint-dark, bg=fgChalkBg, dark-theme=true`) | `\SeqRecurrence`, `\SeqTikzCobweb` | Trình diễn toàn diện `\SeqTikzCobweb`: truy hồi bậc 1 hội tụ bậc thang ($u_{n+1} = \frac{1}{2}u_n + 3$), truy hồi hội tụ xoắn ốc ($u_{n+1} = -\frac{3}{5}u_n + 4$), truy hồi phân tuyến tính, `show-arrows`, `show-fixed-point`, `range={...}`. |
| **05** | `example-05_2026-11-22_tong-rieng-phan-va-hinh-hoc-csn-lui-vo-han` | **Vintage Parchment / Chuyên khảo Cổ điển** (`parchment-classic`: nền kem cổ, khung viền đôi, mực nâu & xanh cổ vịt) | `\SeqGP`, `\SeqSum`, `\SeqTikzPartialSums`, `\SeqTikzGeometric` | Biểu đồ cột `\SeqTikzPartialSums` với $S_\infty$ và trọn bộ $3/3$ chế độ của `\SeqTikzGeometric`: quả bóng nảy `bouncing-ball` ($h_0=10, q=3/5 \Rightarrow 40\text{m}$), hình vuông nội tiếp `nested-square`, và tam giác đều nội tiếp `nested-triangle`. |
| **06** | `example-06_2026-11-22_bieu-do-tai-chinh-dong-tien-goc-lai-va-so-sanh` | **Corporate Infographic + Exam B&W** (`infographic-vivid` & `exam-bw`) | `\FinCompound`, `\FinSavings`, `\FinLoan`, `\FinCompare`, `\FinTikzCashFlow`, `\FinTikzBreakdown`, `\FinTikzCompare`, `\FinPrintSchedule` | Trọn bộ $3$ lệnh đồ họa tài chính: trục dòng tiền `500` triệu VNĐ chống tràn kích thước, cột chồng Gốc + Lãi + đường dư nợ trên cả `modern-color` và `exam-bw` (`pattern=north east lines`), và so sánh EMI vs Gốc đều qua đủ $3$ `metric` (`payment`, `cum-interest`, `balance`). |
| **07** | `example-07_2026-11-22_tich-hop-tikz-thuan-smart-context-va-xuat-toa-do` | **Academic Monograph / Springer** (`academic-mono`: tối giản, sắc nét) | `\SeqTikzExportCoords`, `\SeqTikzPlot`, `\SeqTikzPartialSums`, `\FinTikzBreakdown` | Minh họa Smart Context (tự chuyển sang `scope` khi nằm trong `tikzpicture`), xuất tọa độ `prefix=pt` khớp $100\%$ sau Auto-Scaling, vẽ mũi tên cong, khoanh vùng miền hội tụ, nối 2 biểu đồ cạnh nhau bằng TikZ thuần. |
| **08** | `example-08_2026-11-22_trinh-chieu-tung-buoc-va-slide-beamer` | **Slide Trình chiếu Hiện đại** (`beamer-slide` trên `\documentclass[aspectratio=169]{beamer}`) | `\SeqTikzPlot[step=beamer]`, `\SeqTikzCobweb`, `\SeqTikzGeometric`, `\FinTikzBreakdown`, `\SeqBuildTrueFalse` | Bộ slide bài giảng PDF đa trang chuẩn 16:9: trình diễn từng bước hội tụ dãy số với `step=beamer` (hộp bao cố định không giật khung), slide mạng nhện Cobweb, slide Quả bóng nảy & slide Vay trả góp kèm câu hỏi Đúng/Sai THPT 2025+. |

---

<a id="phan-4"></a>
## Phần 4: Thiết kế Kỹ thuật Phong cách Handwriting (`sketch=true`) & Các Style Mở rộng

### 4.1. Công thức Kỹ thuật cho Phong cách **Handwriting (`handwriting-sketch`)**

Khác với nhiều gói phải giả lập toàn bộ từ ngoài, `fastseq v3.0.0` hỗ trợ sẵn khóa **`sketch=true`** trong `\SeqTikzDefineStyle` và `\SeqTikzSet` (nhờ thư viện `decorations.pathmorphing` đã nạp sẵn trong `fastseq-tikz-driver.sty`). Gói `examples/common/fs-example-showcase.sty` sẽ nâng tầm phong cách này thành trải nghiệm **trang vở học sinh Việt Nam sống động**:

1. **Bảng màu Mực Bút bi & Giấy vở Ô ly:**
   * `fsPaperCream` (`RGB 254,252,243`): nền giấy vở ấm mắt.
   * `fsPaperGrid` (`RGB 203,213,225`): lưới ô ly mờ kích thước `5mm` vẽ trên lớp nền `on background layer`.
   * `fsMarginRed` (`RGB 244,114,182`): đường kẻ lề đỏ bên trái trang vở.
   * `fsInkBlue` (`RGB 29,78,216`): mực bút bi xanh cho điểm, đường nối và trục.
   * `fsInkRed` (`RGB 220,38,38`): mực bút bi đỏ cho đường tiệm cận $y=L$, mũi tên Cobweb và đáp số.
   * `fsHighlightYellow` (`RGB 254,240,138`): vệt bút nhớ vàng đánh dấu mốc $N_0$ hoặc điểm bất động $(L, L)$.

2. **Đăng ký trực tiếp bằng API chính thống `\SeqTikzDefineStyle`:**
   ```latex
   \SeqTikzDefineStyle{handwriting-sketch}[
     preset      = sgk-vietnam,
     bg          = fsPaperCream,
     sketch      = true,
     point-size  = 2.1pt,
     line-width  = 1.05pt,
     point-style = {draw=fsInkBlue, fill=fsInkBlue},
     limit-style = {draw=fsInkRed, dashed, line width=1.15pt},
     bar-style   = {draw=fsInkBlue, fill=fsInkBlue!18}
   ]
   ```

3. **Zero-Tofu Vietnamese Font Fallback (Tuyệt đối Không Ô Vuông `□`):**
   * Rút kinh nghiệm trực tiếp từ lỗi font thiếu dấu tiếng Việt ở bộ ví dụ trước: chỉ kích hoạt font viết tay hệ thống khi tồn tại font **hỗ trợ đầy đủ Unicode tiếng Việt** (`Patrick Hand`, `Mali`, `Playpen Sans`, `Segoe Script`); nếu máy chủ biên dịch không có các font này, **tự động chuyển sang phông nghiêng Unicode đầy đủ** (`\itshape` của `DejaVu Serif` hoặc `Latin Modern Roman`), đảm bảo $0$ ô vuông `□` trên mọi câu tiêu đề và chú thích tiếng Việt!

### 4.2. Công thức Cho $4$ Phong cách Mở rộng Khác

* **`chalkboard-edu` (`example-04`):** Kế thừa trực tiếp từ `blueprint-dark` và dùng màu dựng sẵn `fgChalkBg` (`RGB 26,58,42`):
  ```latex
  \SeqTikzDefineStyle{chalkboard-edu}[
    preset     = blueprint-dark,
    bg         = fgChalkBg,
    dark-theme = true,
    sketch     = true
  ]
  ```
  *(Đặt trong khung bảng viền gỗ nâu nhẹ của `tcolorbox` để tạo cảm giác bảng lớp học sinh động.)*
* **`parchment-classic` (`example-05`):** Nền giấy da `#FDF6E3`, khung viền đôi (`double`), `point-style={draw=brown!70!black}`, `limit-style={draw=teal!70!black, dashed}`.
* **`infographic-vivid` (`example-06`):** Nền sáng `fgBgLight`, thẻ bo góc đổ bóng nhẹ, cột màu tương phản cao `fgIndigo` + `fgAmber` + `fgSecondary`, kết hợp đối chiếu trực tiếp với `exam-bw` (`pattern=north east lines`).
* **`academic-mono` (`example-07`):** Nền trắng thuần, nét mảnh `line-width=0.75pt`, màu than chì `#1F2937` và điểm nhấn đỏ đô `#881337` chuẩn bài báo toán học.

---

<a id="phan-5"></a>
## Phần 5: Đề cương Chi tiết Từng Thư mục Ví dụ (`example-01` $\to$ `example-08`)

### `example-01_2026-11-22_he-thong-5-theme-16-mau-va-tuy-bien-3-tang`
* **Phong cách:** *Multi-Theme Matrix*.
* **Nội dung 3 thẻ:**
  * Thẻ 1: Cùng một dãy số $u_n = \frac{3n-2}{n+1}$ (`\SeqTikzPlot`) vẽ đối chiếu trên trọn bộ $5$ preset (`sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`) + $1$ style kế thừa `chalkboard-edu` (chứng minh `bg=fgChalkBg` ghi đè sạch nền cha và tự đồng bộ `halo`).
  * Thẻ 2: Bảng trực quan toàn bộ $16$ màu RGB dựng sẵn (`fgPrimary` $\to$ `fgYellow`) kèm mã dùng trong `bg=` và TikZ thuần.
  * Thẻ 3: Minh họa phạm vi cục bộ của `\SeqTikzSet` bên trong ngoặc nhọn `{ ... }` — trước nhóm (`sgk-vietnam`) $\to$ trong nhóm (`modern-color` + `bar-style` tùy biến) $\to$ sau nhóm (tự khôi phục).

### `example-02_2026-11-22_phong-cach-handwriting-phac-thao-vo-ghi` *(Trọng tâm Handwriting)*
* **Phong cách:** **Handwriting / Vở ghi Bút mực** (`handwriting-sketch` trên giấy vở kẻ ô ly + lề đỏ).
* **Nội dung 4 thẻ:**
  * Thẻ 1: Phác thảo đồ thị dãy số hội tụ $u_n = \frac{3n-2}{n+1}$ kèm dải băng $\varepsilon = 0{,}4$, vệt bút nhớ vàng đánh dấu mốc $n = 12$ bằng `\SeqTikzExportCoords` + TikZ thuần — hiển thị đầy đủ mã `\SeqTikzDefineStyle{handwriting-sketch}[...]` để người dùng copy ngay.
  * Thẻ 2: Phác thảo biểu đồ mạng nhện Cobweb cho $u_{n+1} = \frac{1}{2}u_n + 3$ ($u_1 = 2$) tiến về điểm bất động $(6, 6)$ trên vở nháp.
  * Thẻ 3: Phác thảo bài toán thực tế Quả bóng nảy (`bouncing-ball`, $h_0 = 10\text{m}, q = \frac{3}{5}$) bằng mực xanh/đỏ kèm đáp số $S = 40\text{ m}$.
  * Thẻ 4: Phác thảo trục thời gian dòng tiền `\FinTikzCashFlow` của khoản gửi góp / vay vốn trên giấy ô ly.

### `example-03_2026-11-22_do-thi-day-so-gioi-han-va-dai-hoi-tu-epsilon`
* **Phong cách:** *Editorial Modern* (`modern-color`).
* **Nội dung 3 thẻ:**
  * Thẻ 1: Dãy phân thức tăng bị chặn $u_n = \frac{3n-2}{n+1}$ với `show-limit-line=true`, `show-epsilon-band=true` và lời giải `\SeqExplainLimit` + bảng `\SeqPrintTermsTable`.
  * Thẻ 2: Dãy đan dấu hội tụ $u_n = \frac{(-1)^n}{n}$ (`connect-dots=true`) đặt cạnh 2 dãy con chẵn/lẻ tách bằng `\SeqTransform[op=even]` và `op=odd`.
  * Thẻ 3: Thẻ "Giải phẫu Z-Order 5 Lớp" minh họa rõ thứ tự vẽ 5 lớp của `fastseq` (băng $\varepsilon$ ở Lớp 1, lưới ở Lớp 2, đường $y=L$ ở Lớp 3, chấm điểm ở Lớp 4, nhãn có `halo` ở Lớp 5).

### `example-04_2026-11-22_bieu-do-mang-nhen-cobweb-va-day-truy-hoi`
* **Phong cách:** *Chalkboard Bảng đen Phấn màu* (`chalkboard-edu`).
* **Nội dung 3 thẻ:**
  * Thẻ 1: Truy hồi bậc 1 hội tụ đơn điệu kiểu bậc thang ($u_1 = 2, u_{n+1} = \frac{1}{2}u_n + 3$, `range={0, 7}`, `steps=5`, $L = 6$).
  * Thẻ 2: Truy hồi bậc 1 hội tụ dao động kiểu xoắn ốc ($u_1 = 1, u_{n+1} = -\frac{3}{5}u_n + 4$, `range={0, 5}`, `steps=7`, $L = 2{,}5$).
  * Thẻ 3: Truy hồi phân tuyến tính ($u_1 = 1, u_{n+1} = \frac{2u_n + 3}{u_n + 2}$, `range={0, 3}`, `show-arrows=true`, `show-fixed-point=true`).

### `example-05_2026-11-22_tong-rieng-phan-va-hinh-hoc-csn-lui-vo-han`
* **Phong cách:** *Vintage Parchment* (`parchment-classic`).
* **Nội dung 3 thẻ:**
  * Thẻ 1: Biểu đồ cột tổng riêng phần `\SeqTikzPartialSums` cho CSN $u_1 = 16, q = \frac{1}{2}$ (`count=7`, `show-infinite-line=true`, `show-values=true`, $S_\infty = 32$) và tổng sai phân $\sum \frac{1}{k(k+1)}$.
  * Thẻ 2: Mô hình Quả bóng nảy `\SeqTikzGeometric{Bong}[mode=bouncing-ball, steps=5, show-labels=true]` kèm công thức $S = u_1 \frac{1+q}{1-q} = 40\text{ m}$.
  * Thẻ 3: So sánh song song hai mô hình đa giác nội tiếp liên tiếp: `mode=nested-square` ($5$ hình vuông xoay $45^\circ$) và `mode=nested-triangle` ($4$ tam giác đều nội tiếp).

### `example-06_2026-11-22_bieu-do-tai-chinh-dong-tien-goc-lai-va-so-sanh`
* **Phong cách:** *Corporate Infographic* (`infographic-vivid`) kết hợp đối chiếu bản in đề thi *Exam B&W* (`exam-bw`).
* **Nội dung 3 thẻ:**
  * Thẻ 1: Trục thời gian dòng tiền `\FinTikzCashFlow` cho khoản vay `500.000.000` VNĐ (`rate=0.75\%`, `months=6`, `unit-scale=1e6`, `unit-label={tr.đ}`) kèm giải thích cơ chế Auto-Scaling chống `! Dimension too large`.
  * Thẻ 2: Biểu đồ cột chồng Gốc + Lãi + Đường dư nợ `\FinTikzBreakdown` của khoản vay `120.000.000` VNĐ (`months=6`) đặt song song giữa bản màu `modern-color` và bản in photocopy `exam-bw` (họa tiết gạch chéo `north east lines`) kèm bảng `\FinPrintSchedule`.
  * Thẻ 3: Biểu đồ so sánh `\FinTikzCompare` giữa Trả đều EMI và Gốc đều qua đủ $3$ chỉ số `metric=payment`, `metric=cum-interest`, `metric=balance` kèm đoạn tóm tắt `\FinExplainPlan`.

### `example-07_2026-11-22_tich-hop-tikz-thuan-smart-context-va-xuat-toa-do`
* **Phong cách:** *Academic Monograph / Springer* (`academic-mono`).
* **Nội dung 3 thẻ:**
  * Thẻ 1: Smart Context + `\SeqTikzExportCoords{dayA}[prefix=pt, count=8, width=7.5cm, height=4.4cm]` — vẽ mũi tên cong chú thích điểm đầu `pt1`, khoanh tròn điểm `pt8`, kẻ đoạn thẳng đo độ lệch $|u_3 - L|$ bằng lệnh TikZ thuần khớp tọa độ từng milimet.
  * Thẻ 2: Ghép 2 biểu đồ `fastSeq` đặt cạnh nhau trong cùng 1 môi trường `tikzpicture` bằng `scope[xshift=...]` kèm mũi tên biến đổi giữa dãy gốc `dayA` và dãy con chẵn `dayChan`.
  * Thẻ 3: Chồng chú thích nghiệp vụ tài chính (đánh dấu kỳ trả lãi cao nhất, chú giải điểm hòa gốc) lên `\FinTikzBreakdown` bằng Smart Context.

### `example-08_2026-11-22_trinh-chieu-tung-buoc-va-slide-beamer`
* **Phong cách:** *Slide Trình chiếu Hiện đại* (`beamer-slide` trên `\documentclass[aspectratio=169]{beamer}`).
* **Nội dung 5 khung Slide (xuất thành PDF nhiều trang trình chiếu thực tế):**
  * Frame 1: Slide bìa chủ đề *Dãy số, Giới hạn & Toán Tài chính với `fastseq v3.0.0`*.
  * Frame 2 (nhiều trang overlay tự động): `\SeqTikzPlot{dayA}[theme=beamer-slide, count=10, limit=limA, show-epsilon-band=true, step=beamer]` chứng minh hộp bao cố định không giật slide.
  * Frame 3: Slide Mạng nhện Cobweb (`\SeqTikzCobweb`) + công thức truy hồi bên cột phải (`columns`).
  * Frame 4: Slide Quả bóng nảy (`\SeqTikzGeometric[mode=bouncing-ball]`) + cột tổng riêng phần (`\SeqTikzPartialSums`).
  * Frame 5: Slide Bài tập Vay trả góp 120 triệu (`\FinTikzBreakdown`) + 2 cột Đúng/Sai THPT 2025+ (`\SeqPrintTrueFalseItems[mode=student, layout=2col]`) + mã nguồn cấu hình Beamer.

---

<a id="phan-6"></a>
## Phần 6: Quy trình Biên dịch PDF Tự động & Cổng Kiểm định Chất lượng (`QA Gate`)

### 6.1. Script Tự động hóa `examples/build_examples.py`

Script Python thuần (không cần thư viện ngoài) thực hiện đồng bộ $4$ bước cho toàn bộ $8$ thư mục:
1. Thiết lập biến môi trường `TEXINPUTS` trỏ về `src/`, `drivers/` và `examples/common/`.
2. Biên dịch từng tệp `.tex` sang `.pdf` ngay trong thư mục của nó bằng `lualatex -interaction=nonstopmode -halt-on-error` (chạy $2$ lượt cho `example-08` Beamer để ổn định số trang & vị trí overlay).
3. Phân tích tệp `.log` kiểm tra tự động:
   * $0$ lỗi TeX / LaTeX (`! `).
   * $0$ lỗi gói `fastseq` (`Package fastseq Error`).
   * $0$ cảnh báo thiếu ký tự tiếng Việt (`Missing character: There is no ...`).
   * $0$ cảnh báo `Overfull \hbox` vượt ngưỡng `10pt`.
4. Dọn sạch tệp tạm (`.aux`, `.log`, `.nav`, `.out`, `.snm`, `.toc`, `.vrb`) sau khi vượt qua kiểm tra, chỉ giữ lại cặp `.tex` và `.pdf` sạch đẹp trong từng thư mục ví dụ.

### 6.2. Checklist 7 Chốt chặn Chống Lỗi Đặc thù của `fastseq` (Từ `manual-08`)

* [ ] Mọi lãi suất và lạm phát đều thoát dấu phần trăm chuẩn **`rate=6\%`**, **`inflation=3\%`**, **`rate=0.75\%`** (tuyệt đối không có `rate=6%`).
* [ ] Mọi giá trị chứa dấu phẩy đều bọc `{...}`: `range={0, 7}`, `rows={head-tail:4,2}`, `value={0,(36)}`, `given={u_3=7, u_8=22}`, `labels={Trả đều EMI, Gốc đều}`.
* [ ] Mọi ID khai báo trong cùng một tệp `.tex` là duy nhất $100\%$ (không trùng lặp gây `duplicate-id`).
* [ ] Mọi `\SeqGP` dùng trong `\SeqTikzGeometric` đều thỏa điều kiện hội tụ $0 < q < 1$ (`is_convergent=true`).
* [ ] Khi ghép `\SeqTikzPlot` + `\SeqTikzExportCoords`, truyền **cùng `count`, `width`, `height`** cho cả hai lệnh.
* [ ] Kiểm tra trực quan PDF `example-02` xác nhận **không có ô vuông `□` tiếng Việt** và nét viết tay `sketch=true` hiển thị mượt mà trên nền vở ô ly.
* [ ] Kiểm tra trực quan PDF `example-01..08` xác nhận **không có chữ tiếng Việt bị vỡ** trong các hộp mã `listings`, và Z-Order 5 lớp giữ mọi nhãn số liệu sạch sẽ không bị đường nét cắt ngang.

---

<a id="phan-7"></a>
## Phần 7: Lộ trình Thực thi Theo 4 Sprint & Tiêu chí Nghiệm thu (`DoD`)

### 7.1. Lộ trình Thực thi 4 Sprint Cuốn chiếu

| Sprint | Hạng mục Bàn giao | Số PDF biên dịch | Mốc Kiểm tra (Checkpoint) |
| :--- | :--- | :---: | :--- |
| **Sprint 1 — Hạ tầng, Theme & Handwriting** | `examples/common/fs-example-showcase.sty` (Thẻ 3 tầng, bảng `literate` UTF-8, `handwriting-sketch`, `chalkboard-edu`, `parchment-classic`, `infographic-vivid`, `academic-mono`), `examples/build_examples.py`, `example-01`, `example-02` | $2 / 8$ | Cả 2 PDF biên dịch `0` lỗi, `0` `Missing character`; kiểm tra trực quan giấy vở ô ly, nét `sketch=true` và 16 màu RGB. |
| **Sprint 2 — Dãy số, Giới hạn & Truy hồi Cobweb** | `example-03`, `example-04` | $+2 \to 4 / 8$ | Đủ đồ thị dải $\varepsilon$, dãy đan dấu, dãy con, Z-Order 5 lớp và 3 dạng Cobweb trên bảng xanh phấn `fgChalkBg`. |
| **Sprint 3 — Hình học CSN & Tài chính CĐ 12.3** | `example-05`, `example-06` | $+2 \to 6 / 8$ | Đủ 3 mô hình `\SeqTikzGeometric` + `\SeqTikzPartialSums`; đủ 3 biểu đồ tài chính (`500` triệu VNĐ không tràn, `exam-bw` pattern gạch chéo, đủ 3 `metric`). |
| **Sprint 4 — Ghép TikZ Thuần, Beamer & Tổng kiểm** | `example-07`, `example-08`, `examples/README.md`, chạy tổng kiểm `build_examples.py` | $8 / 8$ | `\SeqTikzExportCoords` khớp tuyệt đối; PDF Beamer 16:9 không giật khung; $8/8$ PDF PASS toàn bộ QA Gate. |

### 7.2. Tiêu chí Nghiệm thu Cuối cùng (`Definition of Done`)

* [ ] Toàn bộ $8$ thư mục trong `examples/` đặt tên chính xác theo quy tắc `example-<STT>_2026-11-22_<noi-dung>/`, mỗi thư mục chứa đủ cặp `.tex` và `.pdf` đã biên dịch thành công.
* [ ] Đạt độ phủ $100\%$ **khả năng vẽ hình của `fastseq v3.0.0`** ($10/10$ lệnh TikZ, $5/5$ preset, $16/16$ màu RGB, `bg=`, `dark-theme=`, `sketch=true`, $3/3$ mô hình hình học CSN, $3/3$ chỉ số so sánh tài chính, Smart Context và Beamer overlay).
* [ ] Mỗi ví dụ thể hiện một phong cách đồ họa riêng biệt, trong đó `example-02` tái hiện sắc nét **phong cách Handwriting** trên giấy vở ô ly với mực bút bi xanh/đỏ, bút nhớ vàng và font tiếng Việt an toàn không lỗi `□`.
* [ ] Mọi PDF trình bày trực quan **Hình vẽ thực tế + Mã nguồn `fastSeq` + Mã TikZ tùy biến/cấu trúc** hoàn toàn không cần `--shell-escape`, chữ tiếng Việt trong hộp code sắc nét không bị vỡ.
* [ ] Chạy `python examples/build_examples.py` đạt **8/8 PASS** với `0` lỗi TeX, `0` lỗi `fastseq`, `0` `Missing character` và `0` `Overfull \hbox` $> 10\text{pt}$.