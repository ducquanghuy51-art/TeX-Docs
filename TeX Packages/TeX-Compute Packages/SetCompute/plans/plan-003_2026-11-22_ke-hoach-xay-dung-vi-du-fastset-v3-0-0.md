# KẾ HOẠCH XÂY DỰNG BỘ VÍ DỤ ĐỒ HỌA ĐA PHONG CÁCH (`plan-012`)

## Bộ Thư Mục Ví Dụ Trực Quan Hóa Toàn Diện Cho Gói LaTeX `fastset` (`v3.0.0`)

* **Mã kế hoạch:** `plan-012`
* **Ngày lập:** `2026-11-22`
* **Tài liệu nguồn đối chiếu (SSOT):** Bộ tài liệu `manuals/manual-01` $\to$ `manual-08` (`fastset` `v3.0.0`)
* **Thư mục đầu ra mục tiêu:** `examples/`
* **Quy tắc đặt tên thư mục & tệp bắt buộc:**
  * Thư mục từng ví dụ: `examples/example-<STT>_2026-11-22_<noi-dung>/`
  * Tệp nguồn & PDF tương ứng bên trong: `example-<STT>_2026-11-22_<noi-dung>.tex` $\to$ biên dịch thành `example-<STT>_2026-11-22_<noi-dung>.pdf`
* **Cam kết độ phủ:** $100\%$ năng lực vẽ hình của `fastset v3.0.0` ($10 / 10$ lệnh TikZ, $5 / 5$ preset nền tảng, $11 / 11$ màu công khai `fs*`, Z-Order 5 lớp, Smart Context với `bg=none`, thang `rank` vs `linear`, ngoặc `vn` vs `dot`, so le nhãn, Tháp tập số $\mathbb{N}^* \subset \mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$, Biểu đồ Ven 2–3 tập có tô miền `shade`, Hasse, Lưới Đề-các, Bìa Karnaugh nhóm cuốn $4$ góc, `\SetTikzExportCoords` và trình chiếu Beamer `step=beamer`) trên $8$ **phong cách mỹ thuật riêng biệt** (bắt buộc có **phong cách Handwriting / Phác thảo Vở ghi**).

---

## MỤC LỤC KẾ HOẠCH

1. [Kiến trúc Thư mục & Quy chuẩn Đặt tên trong `examples/`](#phan-1)
2. [Thiết kế Trình bày Song song: Hình vẽ + Mã `fastSet` + Mã TikZ](#phan-2)
3. [Ma trận $8$ Bộ Ví dụ Phủ $100\%$ Khả năng Vẽ & $8$ Phong cách Mỹ thuật](#phan-3)
4. [Thiết kế Kỹ thuật Phong cách Handwriting & Các Style Tùy biến](#phan-4)
5. [Đề cương Chi tiết Từng Thư mục Ví dụ (`example-01` $\to$ `example-08`)](#phan-5)
6. [Quy trình Biên dịch PDF Tự động & Cổng Kiểm định Chất lượng (`QA Gate`)](#phan-6)
7. [Lộ trình Thực thi Theo Sprint & Tiêu chí Nghiệm thu (`DoD`)](#phan-7)

---

<a id="phan-1"></a>
## Phần 1: Kiến trúc Thư mục & Quy chuẩn Đặt tên trong `examples/`

Mỗi ví dụ được cô lập trong một thư mục con riêng theo đúng quy tắc `example-<STT>_2026-11-22_<noi-dung>/` để người dùng có thể sao chép độc lập từng thư mục, xem ngay tệp `.pdf` kết quả và biên dịch lại chỉ bằng một lệnh duy nhất.

```text
examples/
├── README.md                                                                       # Danh mục tổng 8 ví dụ, bản đồ phong cách & hướng dẫn biên dịch 1 lệnh
├── build_examples.py                                                               # Script tự động biên dịch 8 thư mục sang PDF, kiểm log 0 lỗi & dọn rác .aux/.log
├── common/
│   └── fset-example-showcase.sty                                                   # Gói trình bày dùng chung (Thẻ 3 tầng Hình + Mã fastSet + Mã TikZ, style Handwriting/Chalkboard/Parchment/Infographic + bảng literate UTF-8 tiếng Việt)
├── example-01_2026-11-22_he-thong-5-theme-11-mau-va-tuy-bien-3-tang/
│   ├── example-01_2026-11-22_he-thong-5-theme-11-mau-va-tuy-bien-3-tang.tex
│   └── example-01_2026-11-22_he-thong-5-theme-11-mau-va-tuy-bien-3-tang.pdf
├── example-02_2026-11-22_phong-cach-handwriting-phac-thao-vo-ghi/
│   ├── example-02_2026-11-22_phong-cach-handwriting-phac-thao-vo-ghi.tex
│   └── example-02_2026-11-22_phong-cach-handwriting-phac-thao-vo-ghi.pdf
├── example-03_2026-11-22_truc-so-thuc-khoang-bpt-va-tham-so-m/
│   ├── example-03_2026-11-22_truc-so-thuc-khoang-bpt-va-tham-so-m.tex
│   └── example-03_2026-11-22_truc-so-thuc-khoang-bpt-va-tham-so-m.pdf
├── example-04_2026-11-22_so-sanh-nhieu-truc-so-va-thap-tap-so/
│   ├── example-04_2026-11-22_so-sanh-nhieu-truc-so-va-thap-tap-so.tex
│   └── example-04_2026-11-22_so-sanh-nhieu-truc-so-va-thap-tap-so.pdf
├── example-05_2026-11-22_bieu-do-ven-2-3-tap-va-to-mien-logic/
│   ├── example-05_2026-11-22_bieu-do-ven-2-3-tap-va-to-mien-logic.tex
│   └── example-05_2026-11-22_bieu-do-ven-2-3-tap-va-to-mien-logic.pdf
├── example-06_2026-11-22_bieu-do-hasse-luoi-de-cac-va-quan-he/
│   ├── example-06_2026-11-22_bieu-do-hasse-luoi-de-cac-va-quan-he.tex
│   └── example-06_2026-11-22_bieu-do-hasse-luoi-de-cac-va-quan-he.pdf
├── example-07_2026-11-22_bia-karnaugh-va-tich-hop-tikz-export-coords/
│   ├── example-07_2026-11-22_bia-karnaugh-va-tich-hop-tikz-export-coords.tex
│   └── example-07_2026-11-22_bia-karnaugh-va-tich-hop-tikz-export-coords.pdf
└── example-08_2026-11-22_trinh-chieu-tung-buoc-va-slide-beamer/
    ├── example-08_2026-11-22_trinh-chieu-tung-buoc-va-slide-beamer.tex
    └── example-08_2026-11-22_trinh-chieu-tung-buoc-va-slide-beamer.pdf
```

> **Cam kết tự độc lập của mã minh họa:** Gói `fset-example-showcase.sty` chỉ tạo khung hiển thị trang mẫu; toàn bộ các đoạn mã `fastSet` và mã TikZ in trong các hộp code **phải là mã thuần chuẩn xác**, người dùng chỉ cần sao chép thẳng sang tài liệu có `\usepackage{fastset}` là chạy ngay không lỗi.

---

<a id="phan-2"></a>
## Phần 2: Thiết kế Trình bày Song song: Hình vẽ + Mã `fastSet` + Mã TikZ

Mỗi mục trình diễn trong cả $8$ tệp PDF được dàn trang theo **Thẻ Trưng bày 3 Tầng (Three-Pane Visual Showcase Card)** xây dựng bằng `tcolorbox` (`listings`, `skins`, `breakable`) — **tuyệt đối không dùng `minted` / `--shell-escape`**:

```text
┌────────────────────────────────────────────────────────────────────────────┐
│ [Thẻ #k] Tiêu đề minh họa  •  Phong cách: <Tên phong cách>                 │
├────────────────────────────────────────────────────────────────────────────┤
│  1. KẾT QUẢ HIỂN THỊ THỰC TẾ (Rendered Figure)                             │
│     [ Trục số / Tháp tập số / Ven / Hasse / Đề-các / Karnaugh từ fastSet ] │
├─────────────────────────────────────┬──────────────────────────────────────┤
│  2. MÃ NGUỒN fastSet                │  3. MÃ TIKZ TÙY BIẾN / CẤU TRÚC LÕI  │
│  (Khai báo \Set*/\Logic* và gọi     │  (Định nghĩa \SetTikzThemeDefine,    │
│   lệnh vẽ \SetTikz*/\LogicTikz*...) │   lớp decoration viết tay, lệnh      │
│                                     │   \draw/\node dùng \SetTikzExport    │
│                                     │   Coords, hoặc giải phẫu Z-Order)    │
└─────────────────────────────────────┴──────────────────────────────────────┘
```

### Bốn Chuẩn Mực Trình Bày Bắt Buộc

1. **Tô màu cú pháp phân biệt 3 tầng mã:** Cấu hình `listings` tô tách biệt:
   * Lệnh `fastSet` (`\Set*`, `\Logic*`): màu xanh dương đậm.
   * Tên khóa `kebab-case` (`scale-mode`, `bracket-style`, `stagger-labels`, `show-discard`, `shade`, `step`): màu tím/cam nổi bật.
   * Lệnh & khóa TikZ thuần (`\draw`, `\fill`, `\node`, `decorate`, `random steps`, `even odd rule`, `clip`, `fsPrimary`..`fsHighlight`): màu xanh cổ vịt.
2. **An toàn $100\%$ Tiếng Việt Có Dấu Trong Hộp Mã (`literate=`):** Tích hợp đầy đủ bảng ánh xạ `literate=` UTF-8 tiếng Việt (thường & hoa) trong `fset-example-showcase.sty` để mọi dòng chú thích `% ...` và chuỗi nhãn tiếng Việt trong hộp code sắc nét, không bị đảo hay vỡ chữ.
3. **Hiển thị Đủ Cả 2 Mặt Của TikZ:**
   * *Mã TikZ tùy biến của người dùng:* Cách định nghĩa theme con bằng `\SetTikzThemeDefine`, cách bọc nét vẽ tay `decorations.pathmorphing`, và cách lồng `\SetTikzNumberLine` (`bg=none`) + `\SetTikzExportCoords` vào `tikzpicture` để dùng tọa độ `(r_ep1)`, `(r_ep2)` vẽ chú thích bằng TikZ thuần.
   * *Giải phẫu Mã TikZ Lõi (Under-the-Hood Peek):* Có thẻ bóc tách trực quan **5 lớp Z-Order** của `fastset` (Lớp 1: nền & gạch bỏ `///` $\to$ Lớp 2: đường gióng dọc $\to$ Lớp 3: trục/vòng Ven/cạnh Hasse $\to$ Lớp 4: ngoặc `[ ] ( )` / chấm $\bullet, \circ$ / khung Karnaugh $\to$ Lớp 5: nhãn có `halo`).
4. **Chống Tràn Lề & Khớp Tuyệt đối Đơn vị Khóa:** Khổ giấy `A4` (`geometry`, lề `1.8cm`), `breaklines=true`, kiểm soát `Overfull \hbox` $\le 10\text{pt}$. Đặc biệt giữ đúng quy ước thực tế của `fastset v3.0.0`: các khóa kích thước (`width = 10`, `row-gap = 1.1`, `radius = 1.45`, `xgap = 1.6`, `ygap = 1.1`, `step = 0.85`, `cell = 0.9`) truyền **số thực không ghi hậu tố `cm`**.

---

<a id="phan-3"></a>
## Phần 3: Ma trận $8$ Bộ Ví dụ Phủ $100\%$ Khả năng Vẽ & $8$ Phong cách Mỹ thuật

| STT | Thư mục Ví dụ (`examples/...`) | Phong cách Mỹ thuật Đặc trưng | Lệnh `fastSet` & TikZ Trọng tâm | Nội dung Minh họa |
| :---: | :--- | :--- | :--- | :--- |
| **01** | `example-01_2026-11-22_he-thong-5-theme-11-mau-va-tuy-bien-3-tang` | **Multi-Theme Matrix** (Đối chiếu cả $5$ Preset + $11$ màu `fs*`) | `\SetTikzThemeDefine`, `\SetTikzThemeUse`, `\SetTikzNumberLine`, `\SetTikzVenn` | Cùng một tập hợp vẽ trên đủ $5$ preset (`sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`), bảng $11$ màu `fsPrimary`..`fsHighlight`, và cơ chế kế thừa `parent=` + `bg=none` không dính nền cha. |
| **02** | `example-02_2026-11-22_phong-cach-handwriting-phac-thao-vo-ghi` | **Handwriting / Vở ghi Bút mực** *(BẮT BUỘC — giấy vở ô ly + mực bút bi + nét `random steps`)* | `\SetTikzThemeDefine`, `\SetTikzNumberLine`, `\SetTikzCompareLines`, `\SetTikzVenn`, `\SetTikzNumberHierarchy` | Phác thảo bút mực trên nền trang vở kẻ ô ly kèm lề đỏ, vệt bút nhớ vàng đánh dấu đầu mút quan trọng, nét vẽ tay rung nhẹ bằng `decorations.pathmorphing`, font chữ viết tay có đủ tiếng Việt không ô vuông `□`. |
| **03** | `example-03_2026-11-22_truc-so-thuc-khoang-bpt-va-tham-so-m` | **Editorial Modern** (`modern-color`) | `\SetReal`, `\SetFromIneq`, `\SetParamInterval`, `\SetParamCondition`, `\SetTikzNumberLine`, `\SetPrintSteps` | Trình diễn mọi chế độ của `\SetTikzNumberLine`: `scale-mode=rank` vs `linear` (ca mút lệch $-100, 2, 5/2, 50$), `bracket-style=vn` vs `dot`, `stagger-labels`, `show-discard`, BPT phân thức mút mở, nghiệm tham số $m$ và giải phẫu Z-Order 5 lớp. |
| **04** | `example-04_2026-11-22_so-sanh-nhieu-truc-so-va-thap-tap-so` | **SGK Việt Nam Chuẩn mực** (`sgk-vietnam`) | `\SetReal`, `\SetEval`, `\SetFromIneq`, `\SetTikzCompareLines`, `\SetTikzNumberHierarchy` | Vẽ chồng $3$ và $4$ trục số gióng dọc qua các đầu mút cho giao ($A \cap B$), hợp ($A \cup B$), hiệu ($A \setminus B$), phần bù ($C_{\mathbb{R}} A$) và sơ đồ bao hàm $\mathbb{N}^* \subset \mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$ chấm đúng vị trí các số mẫu. |
| **05** | `example-05_2026-11-22_bieu-do-ven-2-3-tap-va-to-mien-logic` | **Infographic Vivid + Exam B&W** (`infographic-vivid` & `exam-bw`) | `\SetVenn`, `\SetVennCount` (`exact` & `bounds`), `\SetTikzVenn`, `\SetPrintVennReport` | Ven 2 tập từ phần tử thực tế và Ven 3 tập 45 học sinh lớp 10A; trình diễn tô miền logic `shade` cho nhiều biểu thức (`A \cap B`, `(T \cup L) \setminus H`, `\neg(A \cup B)`), đối chiếu bản màu Infographic với bản in photocopy `exam-bw`. |
| **06** | `example-06_2026-11-22_bieu-do-hasse-luoi-de-cac-va-quan-he` | **Vintage Parchment / Chuyên khảo Cổ điển** (`parchment-classic`) | `\SetFinite`, `\SetPowerSet`, `\SetBetween`, `\SetCartesian`, `\SetTikzHasse`, `\SetTikzCartesian`, `\SetPrintBetween` | Biểu đồ Hasse phân cấp lực lượng cho tập lũy thừa $\mathcal{P}(\{1,2,3\})$ và cho tập trung gian $A \subseteq X \subseteq B$; lưới tọa độ Đề-các $A \times B$ tô nổi quan hệ `a < b`, `a <= b` (thứ tự bộ phận) và `(a+b) mod 2 = 0` (tương đương). |
| **07** | `example-07_2026-11-22_bia-karnaugh-va-tich-hop-tikz-export-coords` | **Chalkboard Bảng đen Phấn trắng** (`chalkboard-edu`) + **Academic Monograph** (`academic-mono`) | `\LogicKarnaugh`, `\LogicTikzKarnaugh`, `\SetTikzExportCoords`, `\SetTikzNumberLine` (`bg=none`), `\LogicPrintTruthTable` | Bìa Karnaugh $2, 3, 4$ biến kèm ca kinh điển **nhóm cuốn $4$ góc** `{0,2,8,10}` ($\overline{B}\overline{D}$); kỹ thuật Smart Context nhúng `\SetTikzNumberLine{R1}[bg=none]` + `\SetTikzExportCoords{R1}[prefix=r_, width=10]` vẽ mũi tên chú thích đầu mút `(r_ep1), (r_ep2)` bằng TikZ thuần. |
| **08** | `example-08_2026-11-22_trinh-chieu-tung-buoc-va-slide-beamer` | **Slide Trình chiếu 16:9** (`beamer-slide` trên `\documentclass[aspectratio=169]{beamer}`) | `\SetTikzCompareLines[step=beamer]`, `\SetTikzVenn`, `\SetTikzNumberHierarchy`, `\LogicTikzKarnaugh`, `\SetBuildTrueFalse`, `\SetPrintTrueFalseItems` | Bộ slide PDF đa trang chuẩn 16:9: trình chiếu lũy tiến từng trục số bằng `step=beamer` (`\only<k->`), slide Ven 3 tập, slide Tháp tập số, slide Bìa Karnaugh & câu hỏi Đúng/Sai THPT 2025+ (`student` vs `teacher`). |

---

<a id="phan-4"></a>
## Phần 4: Thiết kế Kỹ thuật Phong cách Handwriting & Các Style Tùy biến

### 4.1. Công thức Kỹ thuật cho Phong cách **Handwriting (`handwriting-sketch`)**

Vì `fastset-tikz-driver.sty` chưa tích hợp cờ `sketch=true` sẵn như `fastseq`, chúng ta sẽ kết hợp **theme con định nghĩa bằng `\SetTikzThemeDefine`** với **lớp bọc TikZ `decorations.pathmorphing`** (vận dụng trực tiếp cơ chế Smart Context `bg=none` của `fastset`!) để biến mọi hình vẽ của `fastset` thành bản phác thảo bút mực chân thực trên vở ô ly:

1. **Định nghĩa Bảng màu Mực Bút bi & Vở Ô ly trong `fset-example-showcase.sty`:**
   * `fsetPaperCream` (`RGB 254,252,243`): nền giấy vở ấm mắt.
   * `fsetPaperGrid` (`RGB 203,213,225`): lưới ô ly `5mm` vẽ trên lớp nền `on background layer`.
   * `fsetMarginRed` (`RGB 244,114,182`): đường lề đỏ bên trái trang vở.
   * `fsetInkBlue` (`RGB 29,78,216`): mực bút bi xanh Thiên Long.
   * `fsetInkRed` (`RGB 220,38,38`): bút bi đỏ tô miền giữ lại / đáp án.
   * `fsetHighlighter` (`RGB 254,240,138`): vệt bút nhớ vàng đánh dấu đầu mút hoặc vùng giao.
2. **Đăng ký Theme con chính thống bằng `\SetTikzThemeDefine`:**
   ```latex
   \SetTikzThemeDefine{handwriting-ink}[
     parent    = sgk-vietnam,
     bg        = none,
     primary   = {fsetInkBlue},
     secondary = {fsetInkBlue!70},
     accent    = {fsetInkRed},
     text      = {fsetInkBlue!90!black}
   ]
   ```
3. **Áp dụng Nét Vẽ tay Tự nhiên Qua Smart Context + `decorations.pathmorphing`:**
   * Nạp `\usetikzlibrary{decorations.pathmorphing, backgrounds, shadows.blur}`.
   * Bọc lệnh vẽ `fastSet` trong một `tikzpicture` có `every path/.append style={decorate, decoration={random steps, segment length=3.5pt, amplitude=0.45pt}, line cap=round, line join=round}` kết hợp nền giấy ô ly ở `on background layer` (tắt `decorate` cho riêng lớp lưới giấy nền và hộp chữ để văn bản vẫn thẳng đẹp, chỉ nét trục/vòng Ven/ngoặc có độ rung tự nhiên của tay vẽ!).
4. **Zero-Tofu Vietnamese Font Fallback (Tuyệt đối Không Ô Vuông `□`):**
   * Tự động kiểm tra font viết tay hỗ trợ đầy đủ dấu tiếng Việt Unicode (`Patrick Hand`, `Mali`, `Playpen Sans`, `Segoe Script`); nếu máy không cài sẵn, tự chuyển mượt sang phông nghiêng Unicode chuẩn (`\itshape` của `DejaVu Serif` / `Latin Modern Roman`), đảm bảo $0$ lỗi `Missing character` tiếng Việt.

### 4.2. Công thức Cho $4$ Phong cách Mở rộng Khác

* **`chalkboard-edu` (`example-07`):**
  ```latex
  \SetTikzThemeDefine{chalkboard-edu}[
    parent     = blueprint-dark,
    bg         = none,
    dark-theme = true,
    primary    = {white!92},
    secondary  = {cyan!60!white},
    accent     = {yellow!75!white},
    text       = {white!95}
  ]
  ```
  *(Đặt trong khung bảng xanh phấn `#1A3A2A` viền gỗ nâu của `tcolorbox`.)*
* **`parchment-classic` (`example-06`):** Nền giấy da `#FDF6E3`, khung viền đôi (`double`), `primary={brown!60!black}`, `accent={teal!75!black}`.
* **`infographic-vivid` (`example-05`):** Thẻ bo góc `6pt` đổ bóng mềm `blur shadow`, màu tương phản cao (`blue!75!black`, `orange!85!black`, `teal!75!black`), đặt song song đối chiếu với `exam-bw`.
* **`academic-mono` (`example-07`):** Nền trắng thuần, `primary={black!85}`, `accent={purple!75!black}`, nét mảnh sắc nét chuẩn bài báo toán học.

---

<a id="phan-5"></a>
## Phần 5: Đề cương Chi tiết Từng Thư mục Ví dụ (`example-01` $\to$ `example-08`)

### `example-01_2026-11-22_he-thong-5-theme-11-mau-va-tuy-bien-3-tang`
* **Phong cách:** *Multi-Theme Matrix*.
* **Nội dung 3 thẻ:**
  * Thẻ 1: Cùng một tập $A = [-2; 3) \cup [5; +\infty)$ vẽ đối chiếu trên trọn bộ $5$ preset (`sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`) + $1$ theme con `chalkboard-edu` (`parent=blueprint-dark, bg=none`) chứng minh nền trong suốt không đè khung cha.
  * Thẻ 2: Bảng trực quan toàn bộ $11$ màu công khai (`fsPrimary`, `fsSecondary`, `fsAccent`, `fsKeep`, `fsDiscard`, `fsGrid`, `fsText`, `fsBg`, `fsShadeA`, `fsShadeB`, `fsHighlight`) và cách gọi trong TikZ thuần.
  * Thẻ 3: Minh họa hiệu lực toàn cục của `\SetTikzThemeUse{...}` so với ghi đè cục bộ `theme=...` trên từng lệnh vẽ.

### `example-02_2026-11-22_phong-cach-handwriting-phac-thao-vo-ghi` *(Trọng tâm Handwriting)*
* **Phong cách:** **Handwriting / Vở ghi Bút mực** (`handwriting-ink` + `random steps` + vở ô ly lề đỏ).
* **Nội dung 4 thẻ:**
  * Thẻ 1: Phác thảo trục số thực của tập nghiệm BPT $\frac{x-1}{x+2} \ge 0$ kết hợp vệt bút nhớ vàng đánh dấu đầu mút mở $-2$ và đầu mút đóng $1$ qua `\SetTikzExportCoords` — hiển thị **đầy đủ đoạn mã TikZ tạo phong cách Handwriting** để người dùng copy ngay.
  * Thẻ 2: Phác thảo chồng $3$ trục số $A, B, A \cap B$ (`\SetTikzCompareLines`) trên vở nháp.
  * Thẻ 3: Phác thảo Biểu đồ Ven 2 tập có tô nét bút chì chéo cho miền $A \setminus B$ (`\SetTikzVenn`).
  * Thẻ 4: Phác thảo Tháp tập số $\mathbb{N}^* \subset \mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$ (`\SetTikzNumberHierarchy`) kèm các số mẫu viết tay.

### `example-03_2026-11-22_truc-so-thuc-khoang-bpt-va-tham-so-m`
* **Phong cách:** *Editorial Modern* (`modern-color`).
* **Nội dung 3 thẻ:**
  * Thẻ 1: So sánh `scale-mode=rank` (giãn đều đẹp mắt cho $[-100; 2) \cup (5/2; 50]$) vs `scale-mode=linear`; đối chiếu `bracket-style=vn` (`[ ] ( )`) vs `dot` ($\bullet, \circ$); bật/tắt `stagger-labels` và `show-discard`.
  * Thẻ 2: Trục số thực từ các bài toán trọng tâm Toán 10: BPT bậc $2$ ($x^2 - 5x + 6 \le 0$), BPT phân thức mút mở, tập đầu mút căn thức $[\sqrt{2}; \frac{3}{2})$, và tập nghiệm tham số $m$ từ `\SetParamCondition` (`Am \subset B`, `length(Am \cap B) = 1`) kèm `\SetPrintSteps`.
  * Thẻ 3: Thẻ "Giải phẫu Z-Order 5 Lớp" trình bày trực quan thứ tự $5$ lớp vẽ trục số của `fastset`.

### `example-04_2026-11-22_so-sanh-nhieu-truc-so-va-thap-tap-so`
* **Phong cách:** *SGK Việt Nam Chuẩn mực* (`sgk-vietnam`).
* **Nội dung 3 thẻ:**
  * Thẻ 1: Chồng $3$ trục số `\SetTikzCompareLines{A, B, AB}` minh họa phép Giao $A \cap B$ và Hiệu $A \setminus B$ (với ca biên $[-2; 5] \setminus (1; 5] = [-2; 1]$ đổi mút mở sang đóng!).
  * Thẻ 2: Chồng $4$ trục số minh họa đồng thời $A, B, A \cup B$ và phần bù $C_{\mathbb{R}}(A \cup B)$ với `row-gap = 1.15`.
  * Thẻ 3: Tháp bao hàm hệ thống tập số `\SetTikzNumberHierarchy[samples={3, 0, -2, 1/2, sqrt(2)}, width=9.5]` tự động đặt từng số vào đúng miền tập số chuẩn SGK Toán 10.

### `example-05_2026-11-22_bieu-do-ven-2-3-tap-va-to-mien-logic`
* **Phong cách:** *Infographic Vivid* (`infographic-vivid`) đối chiếu với *Exam B&W* (`exam-bw`).
* **Nội dung 3 thẻ:**
  * Thẻ 1: Biểu đồ Ven 2 tập từ phần tử thực tế (`\SetVenn`) với 3 cách tô miền `shade={A \cap B}`, `shade={A \setminus B}`, `shade={\neg(A \cup B)}`.
  * Thẻ 2: Bài toán 45 học sinh lớp 10A 3 môn Toán–Lý–Hóa (`\SetVennCount[mode=exact]`) vẽ song song bản màu `infographic-vivid` và bản in photocopy `exam-bw` với `shade={(T \cup L) \setminus H}`, kèm bảng lời giải `\SetPrintVennReport`.
  * Thẻ 3: Bài toán cực trị Fréchet (`\SetVennCount[mode=bounds]`) kèm minh họa trực quan 2 trạng thái cực tiểu và cực đại giao.

### `example-06_2026-11-22_bieu-do-hasse-luoi-de-cac-va-quan-he`
* **Phong cách:** *Vintage Parchment* (`parchment-classic`).
* **Nội dung 3 thẻ:**
  * Thẻ 1: Biểu đồ Hasse `\SetTikzHasse` cho tập lũy thừa $\mathcal{P}(\{1, 2, 3\})$ ($8$ tập con xếp $4$ tầng lực lượng, `xgap=1.6, ygap=1.1`).
  * Thẻ 2: Biểu đồ Hasse cho bài toán tìm tập $X$ thỏa $A \subseteq X \subseteq B$ (`\SetBetween`) đi kèm lời giải `\SetPrintBetween`.
  * Thẻ 3: Hai lưới Đề-các `\SetTikzCartesian` (`step=0.9`) đối chiếu quan hệ thứ tự bộ phận `relation={a <= b}` và quan hệ tương đương `relation={(a+b) mod 2 = 0}` kèm hiển thị đủ $6$ cờ kiểm định.

### `example-07_2026-11-22_bia-karnaugh-va-tich-hop-tikz-export-coords`
* **Phong cách:** Kết hợp *Chalkboard Bảng đen Phấn trắng* (`chalkboard-edu`) và *Academic Monograph* (`academic-mono`).
* **Nội dung 3 thẻ:**
  * Thẻ 1: Phòng trưng bày Bìa Karnaugh `\LogicTikzKarnaugh` cho $2$ biến, $3$ biến và đặc biệt $4$ biến với **nhóm cuốn $4$ góc** `minterms={0, 2, 8, 10}` ($\overline{B}\overline{D}$) trên bảng xanh phấn `chalkboard-edu`, kèm bảng chân trị `\LogicPrintTruthTable[labels=ds]`.
  * Thẻ 2: Kỹ thuật Smart Context + `\SetTikzExportCoords{R1}[prefix=r_, width=10]` trên phong cách `academic-mono`: vẽ trục số với `bg=none` trong `tikzpicture`, lấy tọa độ `(r_ep1), (r_ep2)` để vẽ mũi tên chỉ rõ *Mút đóng*, *Mút mở*, và dấu ngoặc nhọn `brace` đo độ dài khoảng bằng TikZ thuần!
  * Thẻ 3: Kết hợp `\SetTikzNumberLine` của tập chân trị $T_P, T_Q$ từ `\LogicCondition` với mũi tên minh họa phần tử phản ví dụ `counterexample_qp` bằng TikZ thuần.

### `example-08_2026-11-22_trinh-chieu-tung-buoc-va-slide-beamer`
* **Phong cách:** *Slide Trình chiếu 16:9* (`beamer-slide` trên `\documentclass[aspectratio=169]{beamer}`).
* **Nội dung 5 khung Slide (xuất PDF nhiều trang trình chiếu thực tế):**
  * Frame 1: Slide bìa chủ đề *Tập hợp, Trục số thực & Logic Mệnh đề với `fastset v3.0.0`*.
  * Frame 2 (tự tách nhiều trang overlay): `\SetTikzCompareLines{A, B, AB}[theme=beamer-slide, step=beamer, width=10]` trình diễn lần lượt trục $A \to$ trục $B \to$ kết quả $A \cap B$ không giật khung.
  * Frame 3: Slide Tháp hệ thống tập số (`\SetTikzNumberHierarchy`) và Biểu đồ Ven 3 tập (`\SetTikzVenn`).
  * Frame 4: Slide Bảng chân trị (`\LogicPrintTruthTable`) song song Bìa Karnaugh (`\LogicTikzKarnaugh`).
  * Frame 5: Slide Câu hỏi Đúng/Sai THPT 2025+ (`\SetPrintTrueFalseItems[mode=student, layout=2col]` $\to$ slide sau lộ `mode=teacher`) kèm mã nguồn Beamer.

---

<a id="phan-6"></a>
## Phần 6: Quy trình Biên dịch PDF Tự động & Cổng Kiểm định Chất lượng (`QA Gate`)

### 6.1. Script Tự động hóa `examples/build_examples.py`

Script Python thuần (không cần thư viện ngoài) thực hiện đồng bộ $4$ bước cho toàn bộ $8$ thư mục:
1. Thiết lập `TEXINPUTS` trỏ về `src/`, `drivers/` và `examples/common/`.
2. Biên dịch từng tệp `.tex` thành `.pdf` ngay bên trong thư mục của nó bằng `lualatex -interaction=nonstopmode -halt-on-error` (chạy $2$ lượt với `example-08` Beamer để ổn định overlay và số trang).
3. Phân tích tệp `.log` kiểm tra tự động:
   * $0$ lỗi TeX / LaTeX (`! `).
   * $0$ lỗi gói `fastset` (`Package fastset Error`).
   * $0$ cảnh báo thiếu ký tự tiếng Việt (`Missing character: There is no ...`).
   * $0$ cảnh báo `Overfull \hbox` vượt ngưỡng `10pt`.
4. Dọn sạch tệp phụ trợ (`.aux`, `.log`, `.nav`, `.out`, `.snm`, `.toc`, `.vrb`) sau khi đạt chuẩn, chỉ giữ lại cặp `.tex` và `.pdf` gọn gàng trong mỗi thư mục.

### 6.2. Checklist 7 Chốt chặn Chống Lỗi Đặc thù của `fastset v3.0.0` (Từ `manual-08`)

* [ ] Mọi `\SetPrint{...}` đặt giữa văn bản thường đều được bọc trong chế độ toán `$\SetPrint{...}$`.
* [ ] Mọi ID trong cùng $1$ tệp `.tex` đều là **duy nhất** và **không trùng** $5$ từ khóa cấm `R`, `Z`, `N`, `Q`, `empty`.
* [ ] Khoảng thực luôn dùng dấu `;` (`[1/2; 3/2)`), còn danh sách phần tử/biến/đếm Ven dùng dấu `,` và bọc trọn trong `{...}`.
* [ ] Mọi khóa kích thước TikZ truyền số thực thuần theo đúng hợp đồng `fastset v3.0.0` (`width = 10`, `row-gap = 1.1`, `radius = 1.45`, `xgap = 1.6`, `ygap = 1.1`, `step = 0.85`, `cell = 0.9`).
* [ ] Khi lồng `\SetTikzNumberLine` + `\SetTikzExportCoords` bên trong `tikzpicture`, luôn đặt `bg = none` và truyền **cùng `width`** cho cả hai lệnh.
* [ ] Kiểm tra trực quan PDF `example-02` xác nhận **không có ô vuông `□` tiếng Việt**, nét vẽ tay `random steps` sắc nét và chữ nhãn không bị méo.
* [ ] Kiểm tra trực quan PDF `example-01..08` xác nhận chữ tiếng Việt trong hộp mã `listings` không bị vỡ, Z-Order 5 lớp giữ sạch mọi nhãn có `halo`, và nhóm cuốn $4$ góc Karnaugh ở `example-07` hiển thị đủ $4$ góc bo tròn.

---

<a id="phan-7"></a>
## Phần 7: Lộ trình Thực thi Theo Sprint & Tiêu chí Nghiệm thu (`DoD`)

### 7.1. Lộ trình Thực thi 4 Sprint Cuốn chiếu

| Sprint | Hạng mục Bàn giao | Số PDF biên dịch | Mốc Kiểm tra (Checkpoint) |
| :--- | :--- | :---: | :--- |
| **Sprint 1 — Hạ tầng, Theme & Handwriting** | `examples/common/fset-example-showcase.sty` (Thẻ 3 tầng, bảng `literate` UTF-8, `handwriting-ink`, `chalkboard-edu`, `parchment-classic`, `infographic-vivid`, `academic-mono`), `examples/build_examples.py`, `example-01`, `example-02` | $2 / 8$ | Cả 2 PDF biên dịch `0` lỗi, `0` `Missing character`; kiểm tra trực quan 5 preset, 11 màu `fs*`, trang vở ô ly & nét vẽ tay `random steps`. |
| **Sprint 2 — Trục số thực, So sánh trục & Tháp tập số** | `example-03`, `example-04` | $+2 \to 4 / 8$ | Đủ `rank` vs `linear`, `vn` vs `dot`, `stagger-labels`, BPT phân thức, tham số $m$, chồng $3$–$4$ trục gióng dọc và Tháp tập số $\mathbb{N}^* \subset \dots \subset \mathbb{R}$. |
| **Sprint 3 — Ven 2–3 Tập, Hasse & Lưới Đề-các** | `example-05`, `example-06` | $+2 \to 6 / 8$ | Tô đúng mọi biểu thức `shade` trên Ven 2–3 tập (cả màu & `exam-bw`); Hasse cho $\mathcal{P}(S)$ & `\SetBetween`; Đề-các tô nổi `relation`. |
| **Sprint 4 — Karnaugh, ExportCoords, Beamer & Tổng kiểm** | `example-07`, `example-08`, `examples/README.md`, chạy tổng kiểm `build_examples.py` | $8 / 8$ | Nhóm cuốn $4$ góc Karnaugh đẹp; `(r_ep1)/(r_ep2)` khớp $100\%$; Beamer 16:9 mượt không giật khung; $8/8$ PDF PASS toàn bộ QA Gate. |

### 7.2. Tiêu chí Nghiệm thu Cuối cùng (`Definition of Done`)

* [ ] Toàn bộ $8$ thư mục trong `examples/` đặt tên chính xác theo quy tắc `example-<STT>_2026-11-22_<noi-dung>/`, mỗi thư mục chứa đủ cặp `.tex` và `.pdf` đã biên dịch thành công.
* [ ] Đạt độ phủ $100\%$ **khả năng vẽ hình của `fastset v3.0.0`** ($10/10$ lệnh TikZ, $5/5$ preset, $11/11$ màu `fs*`, `bg=none`, Z-Order 5 lớp, `rank`/`linear`, `vn`/`dot`, Tháp tập số, Ven 2–3 tập, Hasse, Đề-các, Karnaugh nhóm cuốn $4$ góc, `\SetTikzExportCoords` và Beamer overlay).
* [ ] Mỗi ví dụ thể hiện một phong cách đồ họa riêng biệt, trong đó `example-02` tái hiện chân thực **phong cách Handwriting** (giấy vở ô ly, lề đỏ, mực bút bi xanh/đỏ, bút nhớ vàng, nét `random steps` và font tiếng Việt an toàn không ô vuông `□`).
* [ ] Mọi PDF trình bày trực quan **Hình vẽ thực tế + Mã nguồn `fastSet` + Mã TikZ tùy biến/cấu trúc** hoàn toàn không cần `--shell-escape`, chữ tiếng Việt trong hộp code sắc nét không bị vỡ.
* [ ] Chạy `python examples/build_examples.py` đạt **8/8 PASS** với `0` lỗi TeX, `0` lỗi `fastset`, `0` `Missing character` và `0` `Overfull \hbox` $> 10\text{pt}$.