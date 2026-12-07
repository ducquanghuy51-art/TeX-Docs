# KẾ HOẠCH XÂY DỰNG BỘ VÍ DỤ ĐỒ HỌA ĐA PHONG CÁCH (`plan-014`)

## Bộ Thư Mục Ví Dụ Trực Quan Hóa Toàn Diện Cho Gói LaTeX `fasttrig` (`v3.0.0`)

* **Mã kế hoạch:** `plan-014`
* **Ngày lập:** `2026-11-23`
* **Tài liệu nguồn đối chiếu (SSOT):** Bộ tài liệu `manuals/README.md` và `manuals/manual-01` $\to$ `manual-08` (`fasttrig` `v3.0.0`, phát hành `2026-11-23`)
* **Thư mục đầu ra mục tiêu:** `examples/`
* **Quy tắc đặt tên thư mục & tệp bắt buộc:**
  * Thư mục từng ví dụ: `examples/example-<STT>_2026-11-23_<noi-dung>/`
  * Tệp nguồn & PDF tương ứng bên trong: `example-<STT>_2026-11-23_<noi-dung>.tex` $\to$ biên dịch thành `example-<STT>_2026-11-23_<noi-dung>.pdf`
* **Cam kết độ phủ:** $100\%$ năng lực đồ họa của `fasttrig v3.0.0` ($11 / 11$ lệnh TikZ, $5 / 5$ preset nền tảng, $5 / 5$ lớp PGF Z-order `ftbg` $\to$ `ftlabels`, $11 / 11$ màu chuẩn `ft*`, đường tròn lượng giác trọn gói & ghép lớp, cung xoắn ốc Archimedes $> 2\pi$, trục tiếp tuyến $\tan/\cot$, thuật toán chống đè nhãn, đồ thị sóng $\pi$-ticks có ngắt nhánh tiệm cận đứng, tam giác tỉ lệ chuẩn kèm đường cao & ngoại tiếp, mô hình thực tế Ferris & Đo chiều cao tháp, xuất tọa độ `\TrigTikzExportCoords` cho $3$ loại đối tượng và trình chiếu Beamer `step=beamer`) trên $9$ **phong cách mỹ thuật khác nhau** (bắt buộc có **phong cách Handwriting / Phác thảo Vở ghi**).

---

## MỤC LỤC KẾ HOẠCH

1. [Kiến trúc Thư mục & Quy chuẩn Đặt tên trong `examples/`](#phan-1)
2. [Thiết kế Trình bày Song song: Hình vẽ + Mã `fastTrig` + Mã TikZ](#phan-2)
3. [Ma trận $9$ Bộ Ví dụ Phủ $100\%$ Khả năng Vẽ & $9$ Phong cách Mỹ thuật](#phan-3)
4. [Thiết kế Kỹ thuật Phong cách Handwriting & Các Style Tùy biến](#phan-4)
5. [Đề cương Chi tiết Từng Thư mục Ví dụ (`example-01` $\to$ `example-09`)](#phan-5)
6. [Quy trình Biên dịch PDF Tự động & Cổng Kiểm định Chất lượng (`QA Gate`)](#phan-6)
7. [Lộ trình Thực thi Theo 4 Sprint & Tiêu chí Nghiệm thu (`DoD`)](#phan-7)

---

<a id="phan-1"></a>
## Phần 1: Kiến trúc Thư mục & Quy chuẩn Đặt tên trong `examples/`

Mỗi ví dụ được đóng gói độc lập trong một thư mục con riêng tuân thủ nghiêm ngặt quy tắc `example-<STT>_2026-11-23_<noi-dung>/`, giúp người dùng có thể sao chép riêng từng thư mục về máy, xem ngay tệp `.pdf` kết quả và tự biên dịch lại dễ dàng.

```
examples/
├── README.md                                                                       # Danh mục tổng 9 ví dụ, bản đồ phong cách & hướng dẫn biên dịch 1 lệnh
├── build_examples.py                                                               # Script tự động biên dịch 9 thư mục sang PDF, kiểm log 0 lỗi & dọn rác .aux/.log
├── common/
│   └── ft-example-showcase.sty                                                     # Gói trình bày dùng chung (Thẻ 3 tầng Hình + Mã fastTrig + Mã TikZ, style Handwriting/Chalkboard/Parchment/Infographic + bảng literate UTF-8 tiếng Việt)
├── example-01_2026-11-23_he-thong-5-theme-11-mau-va-style-tuy-bien/
│   ├── example-01_2026-11-23_he-thong-5-theme-11-mau-va-style-tuy-bien.tex
│   └── example-01_2026-11-23_he-thong-5-theme-11-mau-va-style-tuy-bien.pdf
├── example-02_2026-11-23_phong-cach-handwriting-phac-thao-vo-ghi/
│   ├── example-02_2026-11-23_phong-cach-handwriting-phac-thao-vo-ghi.tex
│   └── example-02_2026-11-23_phong-cach-handwriting-phac-thao-vo-ghi.pdf
├── example-03_2026-11-23_duong-tron-luong-giac-nghiem-dkxd-va-bpt/
│   ├── example-03_2026-11-23_duong-tron-luong-giac-nghiem-dkxd-va-bpt.tex
│   └── example-03_2026-11-23_duong-tron-luong-giac-nghiem-dkxd-va-bpt.pdf
├── example-04_2026-11-23_ghep-lop-duong-tron-cung-xoan-oc-va-truc-cat/
│   ├── example-04_2026-11-23_ghep-lop-duong-tron-cung-xoan-oc-va-truc-cat.tex
│   └── example-04_2026-11-23_ghep-lop-duong-tron-cung-xoan-oc-va-truc-cat.pdf
├── example-05_2026-11-23_do-thi-ham-song-chia-pi-tuong-giao-va-tiem-can/
│   ├── example-05_2026-11-23_do-thi-ham-song-chia-pi-tuong-giao-va-tiem-can.tex
│   └── example-05_2026-11-23_do-thi-ham-song-chia-pi-tuong-giao-va-tiem-can.pdf
├── example-06_2026-11-23_hinh-hoc-tam-giac-duong-cao-va-ngoai-tiep/
│   ├── example-06_2026-11-23_hinh-hoc-tam-giac-duong-cao-va-ngoai-tiep.tex
│   └── example-06_2026-11-23_hinh-hoc-tam-giac-duong-cao-va-ngoai-tiep.pdf
├── example-07_2026-11-23_mo-hinh-thuc-te-vong-quay-ferris-va-do-thap/
│   ├── example-07_2026-11-23_mo-hinh-thuc-te-vong-quay-ferris-va-do-thap.tex
│   └── example-07_2026-11-23_mo-hinh-thuc-te-vong-quay-ferris-va-do-thap.pdf
├── example-08_2026-11-23_xuat-toa-do-tikz-va-ve-thu-cong-nang-cao/
│   ├── example-08_2026-11-23_xuat-toa-do-tikz-va-ve-thu-cong-nang-cao.tex
│   └── example-08_2026-11-23_xuat-toa-do-tikz-va-ve-thu-cong-nang-cao.pdf
└── example-09_2026-11-23_trinh-chieu-tung-buoc-va-slide-beamer/
    ├── example-09_2026-11-23_trinh-chieu-tung-buoc-va-slide-beamer.tex
    └── example-09_2026-11-23_trinh-chieu-tung-buoc-va-slide-beamer.pdf
```

> **Quy tắc tự độc lập của mã minh họa:** Gói `ft-example-showcase.sty` chỉ tạo khung thẻ trình bày đẹp cho tài liệu mẫu; toàn bộ mã `fastTrig` và mã TikZ in trong các hộp code **phải là mã chuẩn nguyên bản** để người dùng sao chép trực tiếp sang tài liệu có `\usepackage{fasttrig}` là biên dịch chạy ngay không cần macro ẩn.

---

<a id="phan-2"></a>
## Phần 2: Thiết kế Trình bày Song song: Hình vẽ + Mã `fastTrig` + Mã TikZ

Để các tệp PDF sau khi biên dịch vừa trực quan đẹp mắt vừa đóng vai trò giáo trình tự học hiệu quả, mọi mục minh họa trong $9$ tệp PDF đều được dàn trang theo **Thẻ Trưng bày 3 Tầng (Three-Pane Visual Showcase Card)** xây dựng bằng `tcolorbox` (`listings`, `skins`, `breakable`) — **tuyệt đối không dùng `minted` / `--shell-escape`**:

```
┌────────────────────────────────────────────────────────────────────────────┐
│ [Thẻ #k] Tiêu đề minh họa  •  Phong cách: <Tên phong cách>                 │
├────────────────────────────────────────────────────────────────────────────┤
│  1. KẾT QUẢ HIỂN THỊ THỰC TẾ (Rendered Figure)                             │
│     [ Đường tròn lượng giác / Đồ thị sóng / Tam giác / Mô hình thực tế ]   │
├─────────────────────────────────────┬──────────────────────────────────────┤
│  2. MÃ NGUỒN fastTrig               │  3. MÃ TIKZ TÙY BIẾN / CẤU TRÚC LÕI  │
│  (Khai báo \TrigAngle, \TrigSolveEq,│  (Định nghĩa \TrigTikzDefineStyle,   │
│   \TrigWave, \TrigTriangle... và    │   nét vẽ tay random steps, lệnh      │
│   gọi lệnh vẽ \TrigTikz*...)        │   \draw/\fill/\node dùng tọa độ xuất │
│                                     │   hoặc giải phẫu 5 lớp PGF Z-Order)  │
└─────────────────────────────────────┴──────────────────────────────────────┘
```

### Bốn Chuẩn Mực Trình Bày Bắt Buộc

1. **Tô màu cú pháp phân biệt 3 tầng mã:** Cấu hình `listings` tách màu trực quan:
   * Lệnh `fastTrig` (`\Trig*`): màu xanh dương đậm (`ftBlue`).
   * Tên khóa `kebab-case` (`connect-polygon`, `show-excluded`, `tangent-axes`, `spiral`, `x-tick`, `intersect`, `show-circumcircle`, `show-target`): màu tím/cam (`ftPurple`/`ftOrange`).
   * Lệnh & khóa TikZ thuần (`\draw`, `\fill`, `\node`, `\coordinate`, `decorate`, `random steps`, `Stealth`, `ftBlue`..`ftBlueprintBg`): màu xanh lá/lơ (`ftGreen`/`ftCyan`).
2. **An toàn $100\%$ Tiếng Việt Có Dấu Trong Hộp Mã (`literate=`):** Tích hợp bảng `literate=` đầy đủ toàn bộ ký tự tiếng Việt UTF-8 (thường & hoa) ngay trong `ft-example-showcase.sty` để mọi dòng chú thích `% ...` và văn bản trong khối code hiển thị chuẩn xác, **không bị đảo hay vỡ chữ**.
3. **Hiển thị Đủ Cả 2 Mặt Của TikZ:**
   * *Mã TikZ tùy biến của người dùng:* Cách định nghĩa theme mới bằng `\TrigTikzDefineStyle`, cách ghép $4$ lệnh rời trong `tikzpicture` (`BaseCircle` + `DirectedArc` + `AxisLine` + `PlotPoints`), cách tạo nét vẽ tay `decorations.pathmorphing`, và cách dùng `\TrigTikzExportCoords` vẽ thêm trung tuyến, dây cung và nhãn bằng TikZ thuần.
   * *Giải phẫu Mã TikZ Lõi (Under-the-Hood Peek):* Có thẻ giải thích rõ **5 lớp PGF Z-Order** (`ftbg` $\to$ `ftgrid` $\to$ `ftmain` $\to$ `ftpoints` $\to$ `ftlabels`) giúp người đọc hiểu vì sao nhãn góc không bao giờ bị đường tròn hay tia nối cắt ngang.
4. **Chống Tràn Lề Tuyệt Đối:** Khổ giấy `A4` (`geometry`, lề `1.8cm`), hộp mã bật `breaklines=true`, cỡ chữ `\footnotesize\ttfamily`, kiểm soát `Overfull \hbox` $\le 10\text{pt}$.

---

<a id="phan-3"></a>
## Phần 3: Ma trận $9$ Bộ Ví dụ Phủ $100\%$ Khả năng Vẽ & $9$ Phong cách Mỹ thuật

| STT | Thư mục Ví dụ (`examples/...`) | Phong cách Mỹ thuật Đặc trưng | Lệnh `fastTrig` & TikZ Trọng tâm | Nội dung Minh họa |
| :-: | :--- | :--- | :--- | :--- |
| **01** | `example-01_2026-11-23_he-thong-5-theme-11-mau-va-style-tuy-bien` | **Multi-Theme Matrix** (Đối chiếu đủ $5$ Preset + $11$ màu `ft*`) | `\TrigTikzSet`, `\TrigTikzDefineStyle`, `\TrigTikzUnitCircle`, `\TrigSolveEq` | Vẽ cùng một tập nghiệm trên đủ $5$ preset (`sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`), bảng $11$ màu chuẩn `ftBlue`..`ftBlueprintBg` và tạo $2$ style cá nhân (`tim-vang`, `xanh-ngoc`). |
| **02** | `example-02_2026-11-23_phong-cach-handwriting-phac-thao-vo-ghi` | **Handwriting / Vở ghi Bút mực** *(BẮT BUỘC — giấy vở ô ly + lề đỏ + mực bút bi + nét `random steps`)* | `\TrigTikzDefineStyle`, `\TrigTikzUnitCircle`, `\TrigTikzDrawWave`, `\TrigTikzDrawTriangle`, `\TrigTikzDrawModel` | Phác thảo bút mực xanh/đỏ + bút nhớ vàng trên trang vở ô ly nền kem có đường lề đỏ: đường tròn nghiệm phương trình, đồ thị sóng sin, tam giác $b=8, c=5, A=60^\circ$ và sơ đồ đo chiều cao tháp viết tay. |
| **03** | `example-03_2026-11-23_duong-tron-luong-giac-nghiem-dkxd-va-bpt` | **Editorial Modern** (`modern-color`) | `\TrigAngle`, `\TrigSolveEq`, `\TrigExcludeRoots`, `\TrigSolveIneq`, `\TrigTikzUnitCircle`, `\TrigExplainEq` | Biểu diễn góc $150^\circ$ có đường gióng `show-projections`, phương trình $\frac{\cos 3x}{\cos x}=0$ có dấu $\times$ loại ĐKXĐ + nối đa giác `connect-polygon`, cung nghiệm mở/đóng BPT $\sin x > \frac{1}{2}$ & $\cos x \le 0$, và giải phẫu $5$ lớp PGF Z-Order. |
| **04** | `example-04_2026-11-23_ghep-lop-duong-tron-cung-xoan-oc-va-truc-cat` | **Blueprint Dark Kỹ thuật** (`blueprint-dark`) | `\TrigTikzBaseCircle`, `\TrigTikzDirectedArc`, `\TrigTikzAxisLine`, `\TrigTikzPlotPoints` | Trọn bộ $4$ lệnh ghép lớp trong `tikzpicture`: nền đường tròn có góc phần tư + trục tiếp tuyến `tangent-axes=both` ($\tan, \cot$), cung **xoắn ốc Archimedes** góc lớn $\frac{13\pi}{6}$ (`spiral=auto`), đường cắt $y=\frac{1}{2}$ và $x=-\frac{\sqrt{2}}{2}$, và chấm điểm nghiệm đối xứng. |
| **05** | `example-05_2026-11-23_do-thi-ham-song-chia-pi-tuong-giao-va-tiem-can` | **SGK Việt Nam Chuẩn mực** (`sgk-vietnam`) | `\TrigWave`, `\TrigTikzDrawWave`, `\TrigPrintSignTable` | Trình diễn toàn diện `\TrigTikzDrawWave`: sóng điều hòa $y = 2\sin(x + \frac{\pi}{3})$ với `x-tick=pi/2`, đường tương giao `intersect=sqrt(2)` + `show-roots=true`, tô miền BPT `shade-ineq=above/below`, và đồ thị hàm gián đoạn $\tan x$, $\cot x$ **tự động ngắt nhánh tiệm cận đứng** đi kèm bảng biến thiên `\TrigPrintSignTable`. |
| **06** | `example-06_2026-11-23_hinh-hoc-tam-giac-duong-cao-va-ngoai-tiep` | **Vintage Parchment / Chuyên khảo Cổ điển** (`parchment-classic`) | `\TrigTriangle`, `\TrigTikzDrawTriangle`, `\TrigPrintTriangleReport` | Vẽ tam giác tỉ lệ chính xác cho $4$ trường hợp: SAS ($b=8, c=5, A=60^\circ$) có đường cao `show-altitude=A` và đường tròn ngoại tiếp `show-circumcircle=true`; tam giác vuông `right-at=C`; và so sánh $2$ nhánh SSA (`branch=acute` vs `branch=obtuse`) kèm báo cáo 19 yếu tố. |
| **07** | `example-07_2026-11-23_mo-hinh-thuc-te-vong-quay-ferris-va-do-thap` | **Corporate Infographic** (`infographic-vivid`) đối chiếu **Exam B&W** (`exam-bw`) | `\TrigModel`, `\TrigTikzDrawModel`, `\TrigExplainExtrema`, `\TrigBuildTrueFalse`, `\TrigPrintTrueFalseItems`, `\TrigFormatShortAnswer` | Trọn bộ $2$ sơ đồ thực tế GDPT 2018: Bánh xe Ferris ($R=25, h_c=28, T=120$, `show-target=true` tại $40{,}5\text{m} \Rightarrow t_1=40\text{s}$) và Đo chiều cao tháp $2$ góc nâng $30^\circ, 45^\circ$ (`show-annotations=true`), đối chiếu bản màu Infographic với bản in đề thi photocopy `exam-bw` + câu hỏi THPT 2025+. |
| **08** | `example-08_2026-11-23_xuat-toa-do-tikz-va-ve-thu-cong-nang-cao` | **Academic Monograph / Springer** (`academic-mono`) + **Chalkboard Bảng đen Phấn trắng** (`chalkboard-edu`) | `\TrigTikzExportCoords`, `\TrigTikzBaseCircle`, `\TrigTriangle`, `\TrigSolveEq`, `\TrigAngle` | Minh họa trọn bộ $3$ loại đối tượng của `\TrigTikzExportCoords`: (1) Tam giác (`gA, gB, gC`) kẻ thêm trung tuyến $AM$ và đường trung bình bằng `calc` + TikZ thuần; (2) Nghiệm PT (`rP1, rP2`) kẻ dây cung và ghi chú bán kính; (3) Góc lượng giác (`aP`) vẽ mũi tên vectơ đơn vị & hình chiếu tùy biến trên bảng xanh phấn. |
| **09** | `example-09_2026-11-23_trinh-chieu-tung-buoc-va-slide-beamer` | **Slide Trình chiếu 16:9** (`beamer-slide` trên `\documentclass[aspectratio=169]{beamer}`) | `\TrigTikzUnitCircle[step=beamer]`, `\TrigTikzDrawWave`, `\TrigTikzDrawTriangle`, `\TrigTikzDrawModel`, `\TrigPrintTrueFalseItems` | Bộ slide bài giảng PDF nhiều trang chuẩn 16:9: trình chiếu lũy tiến đường tròn nghiệm có ĐKXĐ qua `step=beamer` (`\only<1>`, `\only<2>`, ...), slide đồ thị sóng $\pi$-ticks, slide tam giác + vòng quay Ferris và slide câu hỏi Đúng/Sai THPT 2025+. |

---

<a id="phan-4"></a>
## Phần 4: Thiết kế Kỹ thuật Phong cách Handwriting & Các Style Tùy biến

### 4.1. Công thức Kỹ thuật cho Phong cách **Handwriting (`handwriting-sketch`)**

Để biến các hình vẽ lượng giác sắc nét của `fasttrig` thành bản phác thảo bút mực trên trang vở ô ly sống động mà **100% tương thích và không làm hỏng chữ nhãn**, gói `examples/common/ft-example-showcase.sty` sẽ kết hợp 4 kỹ thuật sau:

1. **Bảng màu Vở Ô ly & Mực Bút bi Học sinh Việt Nam:**
   * `ftPaperCream` (`RGB 254,252,243`): nền giấy vở ấm mắt.
   * `ftPaperGrid` (`RGB 203,213,225`): lưới ô ly `5mm` vẽ trên lớp nền `on background layer`.
   * `ftMarginRed` (`RGB 244,114,182`): đường kẻ lề đỏ bên trái trang vở.
   * `ftInkBlue` (`RGB 29,78,216`): mực bút bi xanh cho đường tròn, sóng sin, cạnh tam giác và nhãn.
   * `ftInkRed` (`RGB 220,38,38`): mực bút bi đỏ cho điểm nghiệm, đường cắt, dấu $\times$ loại ĐKXĐ và đường cao.
   * `ftInkGreen` (`RGB 21,128,61`): bút mực xanh lá cho đa giác nối nghiệm / cung định hướng.
   * `ftHighlighter` (`RGB 254,240,138`): vệt bút nhớ vàng tô nhẹ điểm đặc biệt hoặc kết quả cuối.

2. **Đăng ký Style chính thống bằng `\TrigTikzDefineStyle`:**
   ```latex
   \TrigTikzDefineStyle{handwriting-ink}[
     preset        = sgk-vietnam,
     bg            = none,
     circle-color  = ftInkBlue,
     accept-color  = ftInkRed,
     exclude-color = ftInkRed!65,
     arc-color     = ftInkGreen,
     wave-color    = ftInkBlue,
     label-color   = ftInkBlue!90!black
   ]
   ```

3. **Áp dụng Nét Vẽ tay Tự nhiên Qua `decorations.pathmorphing` + `context=inline`:**
   * Nạp `\usetikzlibrary{decorations.pathmorphing, backgrounds, calc, shadows.blur}`.
   * Định nghĩa môi trường `ftHandNotebook` bọc bên ngoài hình vẽ:
     * Vẽ nền giấy ô ly `ftPaperCream` + lưới `ftPaperGrid` + lề đỏ `ftMarginRed` ở lớp nền (`on background layer`, tắt `decorate` để dòng kẻ ô ly thẳng tắp như giấy thật).
     * Áp dụng `every path/.append style={decorate, decoration={random steps, segment length=3.2pt, amplitude=0.42pt}, line cap=round, line join=round}` cho riêng phần hình vẽ đặt bên trong với `theme=handwriting-ink, context=inline` (tắt `decorate` trên `every node` để nhãn toán học $\frac{\pi}{6}$, $150^\circ$ luôn sắc nét, không bị méo).

4. **Zero-Tofu Vietnamese Font Fallback (Tuyệt đối Không Ô Vuông `□`):**
   * Rút kinh nghiệm trực tiếp từ các lỗi thiếu glyph tiếng Việt: chỉ kích hoạt font viết tay hệ thống khi tồn tại font **hỗ trợ đầy đủ Unicode tiếng Việt** (`Patrick Hand`, `Mali`, `Playpen Sans`, `Segoe Script`); nếu máy biên dịch không cài các font này, **tự động fallback mượt về phông nghiêng Unicode chuẩn** (`\itshape` của `DejaVu Serif` / `Latin Modern Roman`), đảm bảo $0$ cảnh báo `Missing character` và $0$ ô vuông `□` trên PDF!

### 4.2. Công thức Cho $4$ Phong cách Mở rộng Khác

* **`chalkboard-edu` (`example-08`):**
  ```latex
  \TrigTikzDefineStyle{chalkboard-edu}[
    preset        = blueprint-dark,
    bg            = none,
    circle-color  = white!92,
    accept-color  = ftGold,
    exclude-color = red!55!white,
    arc-color     = ftCyan!80!white,
    wave-color    = white!95,
    label-color   = white!95
  ]
  ```
  *(Đặt trong khung bảng xanh phấn `#1A3A2A` viền gỗ nâu của `tcolorbox`.)*
* **`parchment-classic` (`example-06`):** Nền giấy da `#FDF6E3`, khung viền đôi (`double`), `circle-color=brown!65!black`, `accept-color=teal!75!black`, `arc-color=orange!80!black`.
* **`infographic-vivid` (`example-07`):** Thẻ bo góc `6pt` đổ bóng mềm `blur shadow`, phối màu bão hòa cao (`ftBlue`, `ftOrange`, `ftCyan`, `ftGreen`), đặt song song đối chiếu bản in photocopy `exam-bw`.
* **`academic-mono` (`example-08`):** Nền trắng thuần, `circle-color=ftDarkInk`, `accept-color=ftPurple`, nét mảnh tinh tế chuẩn tạp chí / sách Springer.

---

<a id="phan-5"></a>
## Phần 5: Đề cương Chi tiết Từng Thư mục Ví dụ (`example-01` $\to$ `example-09`)

### `example-01_2026-11-23_he-thong-5-theme-11-mau-va-style-tuy-bien`
* **Phong cách:** *Multi-Theme Matrix*.
* **Nội dung 3 thẻ:**
  * Thẻ 1: Cùng một phương trình $\cos 2x = 0$ vẽ đối chiếu trên trọn bộ $5$ preset gốc (`sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`) + $1$ style tự định nghĩa `tim-vang` (`\TrigTikzDefineStyle`).
  * Thẻ 2: Bảng trực quan toàn bộ $11$ màu RGB dựng sẵn (`ftBlue`, `ftRed`, `ftGreen`, `ftOrange`, `ftPurple`, `ftCyan`, `ftGold`, `ftGray`, `ftLightGray`, `ftDarkInk`, `ftBlueprintBg`) kèm mã dùng trong TikZ thuần.
  * Thẻ 3: Minh họa chuyển đổi toàn cục bằng `\TrigTikzSet[theme=..., radius=...]` và cơ chế ghi đè cục bộ `theme=...` trên từng lệnh vẽ.

### `example-02_2026-11-23_phong-cach-handwriting-phac-thao-vo-ghi` *(Trọng tâm Handwriting)*
* **Phong cách:** **Handwriting / Vở ghi Bút mực** (`handwriting-ink` + `random steps` + vở ô ly lề đỏ).
* **Nội dung 4 thẻ:**
  * Thẻ 1: Phác thảo đường tròn nghiệm của $\frac{\cos 3x}{\cos x} = 0$ (dấu $\times$ loại $\cos x = 0$, nối đa giác 4 điểm) kèm vệt bút nhớ vàng đánh dấu góc phần tư I qua `\TrigTikzExportCoords` — hiển thị **đầy đủ đoạn mã TikZ tạo phong cách Handwriting** để người dùng sao chép trực tiếp.
  * Thẻ 2: Phác thảo đồ thị sóng điều hòa $y = 2\sin(x + \frac{\pi}{3})$ trên giấy ô ly kèm đường cắt $y = \sqrt{2}$.
  * Thẻ 3: Phác thảo hình học tam giác $b=8, c=5, \widehat{A}=60^\circ$ kèm đường cao $h_a$ và nhãn căn thức viết tay.
  * Thẻ 4: Phác thảo sơ đồ bài toán thực tế đo chiều cao tháp với $2$ góc nâng $30^\circ, 45^\circ$ trên vở nháp.

### `example-03_2026-11-23_duong-tron-luong-giac-nghiem-dkxd-va-bpt`
* **Phong cách:** *Editorial Modern* (`modern-color`).
* **Nội dung 3 thẻ:**
  * Thẻ 1: Biểu diễn góc lượng giác $150^\circ$ (`\TrigAngle`) có `show-projections=true`, `quadrants=true`, `show-special-ticks=true` và giải thích `\TrigExplainAngle`.
  * Thẻ 2: Biểu diễn phương trình có ĐKXĐ (`\TrigSolveEq` + `\TrigExcludeRoots` cho $\frac{\cos 3x}{\cos x} = 0$) với `show-excluded=true`, `connect-polygon=true`, kèm ví dụ $12$ điểm ngọn minh họa thuật toán tự động đẩy nhãn chống đè (*Angular Repulsion*).
  * Thẻ 3: So sánh trực quan bất phương trình lượng giác $\sin x > \frac{1}{2}$ (cung mở — chấm rỗng) vs $\cos x \le 0$ (cung đóng — chấm đặc) cùng thẻ **Giải phẫu 5 Lớp PGF Z-Order** (`ftbg` $\to$ `ftlabels`).

### `example-04_2026-11-23_ghep-lop-duong-tron-cung-xoan-oc-va-truc-cat`
* **Phong cách:** *Blueprint Dark Kỹ thuật* (`blueprint-dark`).
* **Nội dung 3 thẻ:**
  * Thẻ 1: Ghép $2$ lớp `\TrigTikzBaseCircle[quadrants=true, tangent-axes=both]` + `\TrigTikzDirectedArc[start=0, end={13*pi/6}, spiral=auto]` minh họa đường **xoắn ốc Archimedes** cho góc lớn hơn $2\pi$ và trục tiếp tuyến $\tan, \cot$.
  * Thẻ 2: Minh họa phương pháp giải phương trình bằng giao điểm: `\TrigTikzBaseCircle` + `\TrigTikzAxisLine[func=sin, value=1/2]` + `\TrigTikzPlotPoints` (đặt song song với trường hợp `func=cos, value=-1/2`).
  * Thẻ 3: Ghép trọn bộ $4$ lệnh lớp trong cùng 1 `tikzpicture` kết hợp nhãn chú thích TikZ thuần trên nền xanh kỹ thuật `ftBlueprintBg`.

### `example-05_2026-11-23_do-thi-ham-song-chia-pi-tuong-giao-va-tiem-can`
* **Phong cách:** *SGK Việt Nam Chuẩn mực* (`sgk-vietnam`).
* **Nội dung 3 thẻ:**
  * Thẻ 1: Sóng điều hòa $y = 2\sin(x + \frac{\pi}{3})$ trên $[-\pi; \pi]$ với `x-tick=pi/2`, `intersect=sqrt(2)`, `show-roots=true` đi kèm bảng biến thiên `\TrigPrintSignTable`.
  * Thẻ 2: Minh họa tô miền bất phương trình trực tiếp trên đồ thị sóng (`shade-ineq=above` và `shade-ineq=below`) kèm lời giải `\TrigExplainEq`.
  * Thẻ 3: Đồ thị hàm số gián đoạn $y = \tan x$ và $y = \cot x$ trên $[-\pi; \pi]$ trình diễn cơ chế **ngắt nhánh hoàn hảo không bị vạch nối xiên** và đường tiệm cận đứng nét đứt (`show-asymptotes=true`).

### `example-06_2026-11-23_hinh-hoc-tam-giac-duong-cao-va-ngoai-tiep`
* **Phong cách:** *Vintage Parchment / Chuyên khảo Cổ điển* (`parchment-classic`).
* **Nội dung 3 thẻ:**
  * Thẻ 1: Tam giác SAS kinh điển ($b=8, c=5, \widehat{A}=60^\circ \Rightarrow a=7, S=10\sqrt{3}, R=\frac{7\sqrt{3}}{3}$) với `show-sides=true`, `show-angles=true`, `show-altitude=A`, `show-circumcircle=true` đi kèm báo cáo `\TrigPrintTriangleReport`.
  * Thẻ 2: Tam giác vuông `right-at=C` ($a=6, b=8$) với `show-altitude=all` và tam giác thường SSS ($a=5, b=6, c=7$).
  * Thẻ 3: Đối chiếu trực quan $2$ nghiệm hình của trường hợp SSA mơ hồ (`a=5, b=8, A=30deg`) giữa `branch=acute` (góc nhọn) và `branch=obtuse` (góc tù).

### `example-07_2026-11-23_mo-hinh-thuc-te-vong-quay-ferris-va-do-thap`
* **Phong cách:** *Corporate Infographic* (`infographic-vivid`) đối chiếu *Exam B&W* (`exam-bw`).
* **Nội dung 3 thẻ:**
  * Thẻ 1: Mô hình Vòng quay Ferris ($R=25\text{m}, h_c=28\text{m}, T=120\text{s}$, `start-pos=bottom`, `target-height=40.5`, $t_1 = 40\text{s}$) với `\TrigTikzDrawModel[show-target=true]` + lời giải `\TrigExplainExtrema`.
  * Thẻ 2: Mô hình Đo chiều cao tháp $2$ góc nâng ($d=50\text{m}, \alpha_1=30^\circ, \alpha_2=45^\circ \Rightarrow h = 25 + 25\sqrt{3}\text{ m}$) đặt song song bản màu Infographic với bản in đề thi photocopy `exam-bw`.
  * Thẻ 3: Tích hợp trọn vẹn Khảo thí THPT 2025+ ngay từ mô hình thực tế: 4 ý Đúng/Sai (`\TrigBuildTrueFalse` + `\TrigPrintTrueFalseItems[mode=student]` & `mode=key`) và đáp án Trả lời ngắn 4 ô (`\TrigFormatShortAnswer`).

### `example-08_2026-11-23_xuat-toa-do-tikz-va-ve-thu-cong-nang-cao`
* **Phong cách:** Kết hợp *Academic Monograph / Springer* (`academic-mono`) và *Chalkboard Bảng đen Phấn trắng* (`chalkboard-edu`).
* **Nội dung 3 thẻ:**
  * Thẻ 1 (*Academic Mono* — Tam giác): `\TrigTikzExportCoords{tamGiac}[prefix=g, width=6cm]` $\to$ dùng `(gA), (gB), (gC)` kết hợp thư viện `calc` tính trung điểm `$(gB)!0.5!(gC)$` để vẽ trung tuyến $AM$, đường trung bình $MN$ và tô bóng diện tích bằng TikZ thuần.
  * Thẻ 2 (*Academic Mono* — Phương trình): `\TrigTikzBaseCircle` + `\TrigTikzExportCoords{pt}[prefix=r, radius=2.3cm]` $\to$ dùng `(rP1), (rP2), ...` nối dây cung, đo khoảng cách giữa 2 nghiệm và vẽ cung chú thích bằng TikZ thuần.
  * Thẻ 3 (*Chalkboard Edu* — Góc lượng giác): `\TrigTikzBaseCircle` + `\TrigTikzExportCoords{goc}[prefix=a, radius=2.3cm]` $\to$ vẽ vectơ bán kính $\overrightarrow{OM}$, tam giác vuông hình chiếu và hộp ghi tọa độ $(\cos\alpha; \sin\alpha)$ trên bảng xanh phấn.

### `example-09_2026-11-23_trinh-chieu-tung-buoc-va-slide-beamer`
* **Phong cách:** *Slide Trình chiếu 16:9* (`beamer-slide` trên `\documentclass[aspectratio=169]{beamer}`).
* **Nội dung 5 khung Slide (biên dịch thành PDF nhiều trang trình chiếu thực tế):**
  * Frame 1: Slide bìa bài giảng *Lượng giác, Đồ thị Sóng & Hệ thức lượng với `fasttrig v3.0.0`*.
  * Frame 2 (nhiều trang overlay tự động): `\TrigTikzUnitCircle{nghiemThoa}[theme=beamer-slide, step=beamer, connect-polygon=true, show-excluded=true]` trình chiếu lũy tiến từng bước không giật khung.
  * Frame 3: Slide Đồ thị sóng $y = 2\sin(x+\frac{\pi}{3})$ + bảng biến thiên `\TrigPrintSignTable` đặt 2 cột.
  * Frame 4: Slide Giải tam giác (`\TrigTikzDrawTriangle`) đặt cạnh Vòng quay Ferris (`\TrigTikzDrawModel`).
  * Frame 5: Slide Câu hỏi Đúng/Sai THPT 2025+ (overlay 1 hiện `mode=student`, overlay 2 hiện `mode=key`) kèm mã nguồn Beamer mẫu.

---

<a id="phan-6"></a>
## Phần 6: Quy trình Biên dịch PDF Tự động & Cổng Kiểm định Chất lượng (`QA Gate`)

### 6.1. Script Tự động hóa `examples/build_examples.py`

Script Python thuần (không cần thư viện ngoài) thực hiện đồng bộ $4$ bước cho toàn bộ $9$ thư mục:
1. Thiết lập `TEXINPUTS` trỏ về `src/`, `drivers/` và `examples/common/`.
2. Biên dịch từng tệp `.tex` thành `.pdf` ngay bên trong thư mục của nó bằng `lualatex -interaction=nonstopmode -halt-on-error` (chạy $2$ lượt với `example-09` Beamer để ổn định overlay và số trang).
3. Phân tích tệp `.log` kiểm tra tự động:
   * $0$ lỗi TeX / LaTeX (`! `).
   * $0$ lỗi gói `fasttrig` (`Package fasttrig Error`).
   * $0$ cảnh báo thiếu ký tự tiếng Việt (`Missing character: There is no ...`).
   * $0$ cảnh báo `Overfull \hbox` vượt ngưỡng `10pt`.
4. Dọn sạch các tệp phụ trợ (`.aux`, `.log`, `.nav`, `.out`, `.snm`, `.toc`, `.vrb`) sau khi vượt qua kiểm tra, chỉ giữ lại cặp `.tex` và `.pdf` sạch đẹp trong từng thư mục ví dụ.

### 6.2. Checklist 7 Chốt chặn Chống Lỗi Đặc thù của `fasttrig v3.0.0` (Từ `manual-08`)

* [ ] **ID bất biến & không trùng lặp:** Mọi tên ID trong cùng $1$ tệp `.tex` là duy nhất $100\%$ (không tái sử dụng ID gây `duplicate-id`), ưu tiên dùng dấu gạch nối (`pt-1`, `goc-A`) thay vì dấu gạch dưới `_`.
* [ ] **Bọc `{...}` quanh dấu phẩy & ngoặc vuông:** Mọi `interval={[0, 2*pi]}`, `range={-pi, pi}`, `angles={0, pi/6, ...}`, `families={...}`, `expr={...}` đều được bọc trong `{...}`.
* [ ] **Đặt đúng ngữ cảnh cho lệnh ghép lớp & xuất tọa độ:** `\TrigTikzExportCoords`, `\TrigTikzDirectedArc`, `\TrigTikzAxisLine`, `\TrigTikzPlotPoints` luôn đặt bên trong `\begin{tikzpicture}...\end{tikzpicture}` với cùng `radius`/`width`.
* [ ] **Nạp đủ thư viện hỗ trợ:** Nạp `\usepackage{amsmath,amssymb}` và `\usetikzlibrary{calc, decorations.pathmorphing, backgrounds}` ở `ft-example-showcase.sty` để các ví dụ `$(gB)!0.5!(gC)$` và nét viết tay biên dịch sạch.
* [ ] **Kiểm tra trực quan `example-02` (Handwriting):** Xác nhận $0$ ô vuông `□` tiếng Việt, nền vở ô ly thẳng sắc nét, nét vẽ tay `random steps` tự nhiên và nhãn toán không bị méo.
* [ ] **Kiểm tra trực quan `example-04` & `example-05`:** Xác nhận cung xoắn ốc $\frac{13\pi}{6}$ mượt mà; đồ thị $\tan x$ & $\cot x$ ngắt nhánh sạch tại $\pm\frac{\pi}{2}$ không có vạch nối xiên rác.
* [ ] **Kiểm tra trực quan tiếng Việt trong hộp mã `listings`:** Không có dòng comment hay chuỗi tiếng Việt nào bị vỡ/đảo chữ trên toàn bộ $9/9$ PDF.

---

<a id="phan-7"></a>
## Phần 7: Lộ trình Thực thi Theo 4 Sprint & Tiêu chí Nghiệm thu (`DoD`)

### 7.1. Lộ trình Thực thi 4 Sprint Cuốn chiếu

| Sprint | Hạng mục Bàn giao | Số PDF biên dịch | Mốc Kiểm tra (Checkpoint) |
| :--- | :--- | :-: | :--- |
| **Sprint 1 — Hạ tầng, Theme & Handwriting** | `examples/common/ft-example-showcase.sty` (Thẻ 3 tầng, bảng `literate` UTF-8, `handwriting-ink`, `chalkboard-edu`, `parchment-classic`, `infographic-vivid`, `academic-mono`), `examples/build_examples.py`, `example-01`, `example-02` | $2 / 9$ | Cả 2 PDF biên dịch `0` lỗi, `0` `Missing character`; kiểm tra trực quan $5$ preset, $11$ màu `ft*`, trang vở ô ly & nét vẽ tay `random steps`. |
| **Sprint 2 — Đường tròn Lượng giác & Đồ thị Sóng** | `example-03`, `example-04`, `example-05` | $+3 \to 5 / 9$ | Đủ đường tròn ĐKXĐ ($\times$), cung BPT, ghép 4 lớp, xoắn ốc $\frac{13\pi}{6}$, trục $\tan/\cot$, đồ thị sóng `intersect`, `shade-ineq` và ngắt tiệm cận $\tan x$. |
| **Sprint 3 — Tam giác & Mô hình Thực tế** | `example-06`, `example-07` | $+2 \to 7 / 9$ | Đủ tam giác SAS/vuông/SSA 2 nhánh (đường cao & ngoại tiếp); đủ Ferris ($40\text{s}$) & Tháp $2$ góc nâng trên cả Infographic và `exam-bw` + THPT 2025+. |
| **Sprint 4 — Xuất Tọa độ, Beamer & Tổng kiểm** | `example-08`, `example-09`, `examples/README.md`, chạy tổng kiểm `build_examples.py` | $9 / 9$ | Đủ $3$ loại `\TrigTikzExportCoords` (tam giác, nghiệm, góc) khớp tuyệt đối; Beamer 16:9 mượt không giật khung; $9/9$ PDF PASS toàn bộ QA Gate. |

### 7.2. Tiêu chí Nghiệm thu Cuối cùng (`Definition of Done`)

* [ ] Toàn bộ $9$ thư mục trong `examples/` đặt tên chính xác theo quy tắc `example-<STT>_2026-11-23_<noi-dung>/`, mỗi thư mục chứa đủ cặp `.tex` và `.pdf` đã biên dịch thành công.
* [ ] Đạt độ phủ $100\%$ **khả năng vẽ hình của `fasttrig v3.0.0`** ($11/11$ lệnh TikZ, $5/5$ preset, $5/5$ lớp PGF Z-order, $11/11$ màu `ft*`, xoắn ốc Archimedes, trục $\tan/\cot$, ngắt tiệm cận $\tan/\cot$, tam giác đủ đường cao/ngoại tiếp, Ferris & Tháp, xuất tọa độ $3$ loại đối tượng và Beamer overlay).
* [ ] Mỗi ví dụ thể hiện một phong cách mỹ thuật riêng biệt, trong đó `example-02` tái hiện chân thực **phong cách Handwriting** (giấy vở ô ly, lề đỏ, mực bút bi xanh/đỏ, bút nhớ vàng, nét `random steps` và font tiếng Việt an toàn không ô vuông `□`).
* [ ] Mọi PDF trình bày song song rõ ràng **Hình vẽ thực tế + Mã nguồn `fastTrig` + Mã TikZ tùy biến/cấu trúc** hoàn toàn không cần `--shell-escape`, chữ tiếng Việt trong hộp code sắc nét không bị vỡ.
* [ ] Chạy `python examples/build_examples.py` đạt **9/9 PASS** với `0` lỗi TeX, `0` lỗi `fasttrig`, `0` `Missing character` và `0` `Overfull \hbox` $> 10\text{pt}$.