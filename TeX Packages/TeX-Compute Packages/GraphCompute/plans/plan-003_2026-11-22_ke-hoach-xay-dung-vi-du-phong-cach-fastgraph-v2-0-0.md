# KẾ HOẠCH XÂY DỰNG BỘ VÍ DỤ ĐỒ HỌA ĐA PHONG CÁCH (`plan-004`)

## Bộ Thư Mục Ví Dụ Trực Quan Hóa Toàn Diện Cho Gói LaTeX `fastgraph` (`v2.0.0`)

* **Mã kế hoạch:** `plan-004`
* **Ngày lập:** `2026-11-22`
* **Tài liệu nguồn đối chiếu (SSOT):** `manuals/README.md` và `manuals/manual-01` $\to$ `manual-08` (`fastgraph` `v2.0.0`)
* **Thư mục đầu ra mục tiêu:** `examples/`
* **Quy tắc đặt tên thư mục & tệp bắt buộc:**
  * Thư mục từng ví dụ: `examples/example-<STT>_2026-11-22_<noi-dung>/`
  * Tệp nguồn & PDF tương ứng bên trong: `example-<STT>_2026-11-22_<noi-dung>.tex` $\to$ biên dịch ra `example-<STT>_2026-11-22_<noi-dung>.pdf`
* **Cam kết độ phủ:** $100\%$ năng lực đồ họa của `fastgraph` (`11 / 11` lệnh TikZ, `5 / 5` preset nền tảng, `11 / 11` màu RGB dựng sẵn, `11 / 11` họ đồ thị mẫu, `9` chế độ bố cục, `9` loại thuật toán tô sáng, `4` nguồn cây phân tầng, `5` lớp bao lồi hình học và `3` chế độ lưới/bàn cờ/Farey) trên **$10$ phong cách mỹ thuật khác nhau** (bắt buộc có **phong cách Handwriting / Phác thảo bút mực**).

---

## MỤC LỤC KẾ HOẠCH

1. [Kiến trúc Thư mục & Quy chuẩn Đặt tên trong `examples/`](#phan-1)
2. [Thiết kế Trình bày Song song: Hình vẽ + Mã `fastGraph` + Mã TikZ](#phan-2)
3. [Ma trận $10$ Bộ Ví dụ Phủ $100\%$ Khả năng Vẽ & $10$ Phong cách Mỹ thuật](#phan-3)
4. [Thiết kế Kỹ thuật Phong cách Handwriting & Các Style Tùy biến](#phan-4)
5. [Đề cương Chi tiết Từng Thư mục Ví dụ (`example-01` $\to$ `example-10`)](#phan-5)
6. [Quy trình Biên dịch PDF Tự động & Cổng Kiểm định Chất lượng (`QA Gate`)](#phan-6)
7. [Lộ trình Thực thi Theo Sprint & Tiêu chí Nghiệm thu (`DoD`)](#phan-7)

---

<a id="phan-1"></a>
## Phần 1: Kiến trúc Thư mục & Quy chuẩn Đặt tên trong `examples/`

Mỗi ví dụ được cô lập trong một thư mục con riêng theo đúng quy tắc `example-<STT>_2026-11-22_<noi-dung>`, giúp người dùng có thể sao chép riêng từng thư mục về máy và biên dịch độc lập ngay lập tức thành tệp `.pdf` mà không bị lẫn lộn tệp phụ trợ.

```
examples/
├── README.md                                                                    # Danh mục tổng 10 ví dụ, bản đồ phong cách, hướng dẫn biên dịch 1 lệnh
├── build_examples.py                                                            # Script tự động biên dịch 10 thư mục sang PDF, kiểm log 0 lỗi & dọn rác .aux/.log
├── common/
│   └── fg-example-showcase.sty                                                  # Gói trình bày dùng chung (khung side-by-side Hình + Mã fastGraph + Mã TikZ, style Handwriting/Chalkboard/Parchment...)
├── example-01_2026-11-22_ho-do-thi-mau-va-bo-cuc-tu-dong/
│   ├── example-01_2026-11-22_ho-do-thi-mau-va-bo-cuc-tu-dong.tex
│   └── example-01_2026-11-22_ho-do-thi-mau-va-bo-cuc-tu-dong.pdf
├── example-02_2026-11-22_phong-cach-handwriting-phac-thao-vo-ghi/
│   ├── example-02_2026-11-22_phong-cach-handwriting-phac-thao-vo-ghi.tex
│   └── example-02_2026-11-22_phong-cach-handwriting-phac-thao-vo-ghi.pdf
├── example-03_2026-11-22_he-thong-5-theme-va-tuy-bien-3-tang/
│   ├── example-03_2026-11-22_he-thong-5-theme-va-tuy-bien-3-tang.tex
│   └── example-03_2026-11-22_he-thong-5-theme-va-tuy-bien-3-tang.pdf
├── example-04_2026-11-22_da-do-thi-co-huong-trong-so-va-cau/
│   ├── example-04_2026-11-22_da-do-thi-co-huong-trong-so-va-cau.tex
│   └── example-04_2026-11-22_da-do-thi-co-huong-trong-so-va-cau.pdf
├── example-05_2026-11-22_to-sang-thuat-toan-chuyen-de-11-3/
│   ├── example-05_2026-11-22_to-sang-thuat-toan-chuyen-de-11-3.tex
│   └── example-05_2026-11-22_to-sang-thuat-toan-chuyen-de-11-3.pdf
├── example-06_2026-11-22_to-mau-dinh-ramsey-va-do-thi-olympic/
│   ├── example-06_2026-11-22_to-mau-dinh-ramsey-va-do-thi-olympic.tex
│   └── example-06_2026-11-22_to-mau-dinh-ramsey-va-do-thi-olympic.pdf
├── example-07_2026-11-22_ghep-lop-tikz-va-xuat-toa-do-tuy-bien/
│   ├── example-07_2026-11-22_ghep-lop-tikz-va-xuat-toa-do-tuy-bien.tex
│   └── example-07_2026-11-22_ghep-lop-tikz-va-xuat-toa-do-tuy-bien.pdf
├── example-08_2026-11-22_trinh-chieu-tung-buoc-va-slide-beamer/
│   ├── example-08_2026-11-22_trinh-chieu-tung-buoc-va-slide-beamer.tex
│   └── example-08_2026-11-22_trinh-chieu-tung-buoc-va-slide-beamer.pdf
├── example-09_2026-11-22_cay-phan-tang-va-hinh-hoc-bao-loi/
│   ├── example-09_2026-11-22_cay-phan-tang-va-hinh-hoc-bao-loi.tex
│   └── example-09_2026-11-22_cay-phan-tang-va-hinh-hoc-bao-loi.pdf
└── example-10_2026-11-22_ban-co-lat-gach-luoi-pick-va-farey/
    ├── example-10_2026-11-22_ban-co-lat-gach-luoi-pick-va-farey.tex
    └── example-10_2026-11-22_ban-co-lat-gach-luoi-pick-va-farey.pdf
```

> **Quy tắc tự độc lập của từng `.tex`:** Mỗi tệp `.tex` chỉ cần nạp `../../common/fg-example-showcase` (hoặc cấu hình `TEXINPUTS` trong `build_examples.py`) để dùng chung khung trình bày đẹp mắt, nhưng toàn bộ phần mã `fastGraph` và mã TikZ minh họa bên trong **phải tự chạy nguyên bản** khi người dùng copy–paste sang tài liệu của họ mà không cần bất kỳ macro ẩn nào.

---

<a id="phan-2"></a>
## Phần 2: Thiết kế Trình bày Song song: Hình vẽ + Mã `fastGraph` + Mã TikZ

Để tài liệu PDF sau khi biên dịch thực sự **dễ hiểu, dễ học và dễ áp dụng**, mỗi mục trình diễn trong cả $10$ tệp PDF sẽ được dàn trang theo **Mô hình Thẻ 3 Tầng (Three-Pane Visual Showcase Card)** xây dựng bằng `tcolorbox` kết hợp `listings` (**hoàn toàn không cần `--shell-escape`**):

```
┌────────────────────────────────────────────────────────────────────────────┐
│ [Thẻ Ví dụ #k] Tiêu đề tác vụ  •  Phong cách: <Tên phong cách>             │
├────────────────────────────────────────────────────────────────────────────┤
│  1. KẾT QUẢ HIỂN THỊ (Rendered Figure)                                     │
│     [ Hình vẽ đồ thị / cây / bao lồi / bàn cờ biên dịch trực tiếp ]        │
├─────────────────────────────────────┬──────────────────────────────────────┤
│  2. MÃ NGUỒN fastGraph              │  3. MÃ TIKZ TÙY BIẾN / MỞ RỘNG       │
│  (Khai báo đồ thị, chạy thuật toán  │  (Style 3 tầng, decoration viết tay, │
│   và gọi lệnh \GraphTikzDraw*...)   │   lớp \draw/\fill/\node TikZ thuần,  │
│                                     │   hoặc đoạn mã TikZ sinh ra)         │
└─────────────────────────────────────┴──────────────────────────────────────┘
```

### Ba Nguyên tắc Trình bày Mã nguồn Bắt buộc

1. **Không dùng `minted` (Zero `--shell-escape`):** Dùng `tcolorbox` (`\tcbuselibrary{listings, skins, breakable}`) với `listings` có tô màu từ khóa riêng cho lệnh `\Graph*` (màu xanh dương đậm), khóa `kebab-case` (màu tím/cam), và lệnh TikZ (`\draw`, `\fill`, `\node`, `decorate`, `random steps` màu xanh lục) để người đọc phân biệt ngay ranh giới giữa **`fastGraph`** và **TikZ**.
2. **Hiển thị Đủ Cả 2 Mặt Của TikZ:**
   * **Mặt 1 — Mã TikZ Người dùng Tùy biến (User TikZ Integration):** Hiển thị tường minh cách truyền khóa TikZ vào `*-style={...}`, cách định nghĩa phong cách bằng `\GraphTikzDefineStyle`, và cách dùng `(fgV-<v>)` + `\GraphTikzExportCoords` để chèn lệnh `\draw`, `\fill`, `\node` TikZ thuần.
   * **Mặt 2 — Mã TikZ Lõi Sinh ra (Generated TikZ Peek):** Trong ít nhất 1 thẻ "Giải phẫu Dưới nắp capo" ở mỗi nhóm chính (`example-01`, `example-02`, `example-07`), sử dụng hộp phụ trình bày cấu trúc lệnh TikZ thực tế mà `fastgraph` phát ra (neo `(fgV-<v>)`, đường dẫn `to[bend left=...]`, nhãn halo `fill=...`) để người dùng hiểu sâu cơ chế hoạt động và tự tin tùy biến.
3. **Chống tràn lề & An toàn tiếng Việt:**
   * Mọi tài liệu dùng khổ giấy `A4` (`geometry`, lề `1.8cm`), biên dịch mặc định bằng **`lualatex`** với `fontspec` hỗ trợ $100\%$ tiếng Việt Unicode (kèm nhánh `\ifPDFTeX` dự phòng).
   * Mã trong khối `listings` bật `breaklines=true`, cỡ chữ `\footnotesize\ttfamily` để tuyệt đối không xảy ra `Overfull \hbox`.

---

<a id="phan-3"></a>
## Phần 3: Ma trận $10$ Bộ Ví dụ Phủ $100\%$ Khả năng Vẽ & $10$ Phong cách Mỹ thuật

| STT | Thư mục Ví dụ (`examples/...`) | Phong cách Mỹ thuật Riêng biệt | Lệnh `fastgraph` Minh họa | Khả năng Đồ họa & TikZ Trọng tâm |
| :-: | :--- | :--- | :--- | :--- |
| **01** | `example-01_2026-11-22_ho-do-thi-mau-va-bo-cuc-tu-dong` | **Editorial Modern** (`modern-color` + thẻ nền `fgModernBg`) | `\GraphNew`, `\GraphTikzDraw` | Trình diễn đủ **$11/11$ `preset`** (`complete`, `cycle`, `path`, `wheel`, `bipartite`, `turan`, `regular`, `grid`, `petersen`, `windmill`, `tournament`) và **$9$ chế độ `layout`** (`auto`, `custom`, `circle`, `polygon`, `line`, `grid`, `bipartite`, `tree`, `planar`, `spring`). |
| **02** | `example-02_2026-11-22_phong-cach-handwriting-phac-thao-vo-ghi` | **Handwriting / Vở ghi Bút mực** *(BẮT BUỘC — custom `handwriting-sketch`)* | `\GraphTikzDefineStyle`, `\GraphTikzSet`, `\GraphTikzDraw`, `\GraphDijkstra`, `\GraphEuler`, `\GraphTikzDrawTree` | Nét vẽ tay run tự nhiên (`random steps`), nền giấy vở kẻ ô ly/dòng kẻ mờ, mực bút bi xanh + bút đỏ chấm bài + bút nhớ vàng, phông chữ viết tay; minh họa đồ thị, đường đi ngắn nhất, Euler và cây viết tay. |
| **03** | `example-03_2026-11-22_he-thong-5-theme-va-tuy-bien-3-tang` | **Multi-Theme Matrix** (Đối chiếu trực tiếp cả $5$ Preset gốc) | `\GraphTikzSet`, `\GraphTikzDefineStyle`, `\GraphTikzDraw`, `\GraphColoring`, `\GraphDijkstra` | Trình diễn $5/5$ preset (`sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`), $11$ màu RGB dựng sẵn, cơ chế kế thừa **3 tầng** (Preset $\to$ Group/Style $\to$ Local Override) và tự khôi phục khi thoát nhóm `{...}`. |
| **04** | `example-04_2026-11-22_da-do-thi-co-huong-trong-so-va-cau` | **Blueprint Kỹ thuật Nền tối** (`blueprint-dark` + lưới kỹ thuật mờ) | `\GraphNew` (`directed`, `multigraph`), `\GraphTikzDraw` (`edge-bend`, `show-weights`, `show-degrees`, `show-bridges`) | Cạnh có hướng mũi tên `Stealth`, cặp cung ngược chiều tự tách cong, đa cạnh song song, khuyên tại đỉnh, trọng số phân số kèm `halo`, hiển thị `d=<deg>`, cạnh cầu nét đứt `fgBlueBridge` và tự co giãn tọa độ lớn ($> 50$). |
| **05** | `example-05_2026-11-22_to-sang-thuat-toan-chuyen-de-11-3` | **SGK Việt Nam Chuẩn mực** (`sgk-vietnam` + bảng lời giải sạch) | `\GraphTraverse`, `\GraphDijkstra`, `\GraphFloydWarshall`, `\GraphEuler`, `\GraphHamilton`, `\GraphMST`, `\GraphTikzDraw`, `\GraphPrintTraceTable` | Tô sáng `highlight=` cho trọn bộ $6$ thuật toán CĐ 11.3: BFS/DFS, Dijkstra (`target=`), Floyd–Warshall (`source=`, `target=`), Euler + Chinese Postman (`number-euler-edges=true`, cạnh lặp `copy=2` nét đứt), TSP Hamilton, MST Kruskal/Prim. |
| **06** | `example-06_2026-11-22_to-mau-dinh-ramsey-va-do-thi-olympic` | **Đề thi In Đen trắng & Bảng đen Phấn trắng** (`exam-bw` + `chalkboard-edu`) | `\GraphMatching`, `\GraphFlow`, `\GraphColoring`, `\GraphExtremal`, `\GraphTournament`, `\GraphTikzDraw`, `\GraphPrintProofBox` | Palette $8$ màu đỉnh vs chế độ đơn sắc `exam-bw` (kiểu viền + badge `[1],[2]...`), tô màu 5-màu phẳng Kempe, clique đơn sắc Ramsey $K_6$, cặp ghép & chứng nhân Hall, luồng cực đại Menger, Max-Cut & Giải đấu Tournament. |
| **07** | `example-07_2026-11-22_ghep-lop-tikz-va-xuat-toa-do-tuy-bien` | **Academic Monograph / Springer** (`academic-mono` tinh gọn, sắc nét) | `\GraphTikzEdges`, `\GraphTikzHighlightPath`, `\GraphTikzVertices`, `\GraphTikzExportCoords`, `\GraphTikzDraw[context=embedded]` | Kỹ thuật ghép $3$ lớp độc lập trong `tikzpicture` đồng bộ `width`/`scale`, chèn nền khoanh cụm phía dưới cạnh, vẽ chú thích/cung cong/mũi tên TikZ thuần dựa trên `(fgV-<v>)` và `\GraphTikzExportCoords[prefix=pt-]`. |
| **08** | `example-08_2026-11-22_trinh-chieu-tung-buoc-va-slide-beamer` | **Slide Trình chiếu Hiện đại** (`beamer-slide` trên `\documentclass{beamer}` + bản minh họa tĩnh `step=a..b`) | `\GraphTikzDrawStep`, `\GraphTikzDraw[step=...]`, `\GraphDijkstra`, `\GraphMST` | Trình chiếu lũy tiến đa trang PDF thật bằng lớp `beamer` (`step=beamer`, `overlay-from=`, bounding box cố định không giật khung, hiện nhãn `(d, prev)` trên đỉnh Dijkstra), kèm 1 frame minh họa `step=1..3` đặt cạnh nhau. |
| **09** | `example-09_2026-11-22_cay-phan-tang-va-hinh-hoc-bao-loi` | **Vintage Parchment / Chuyên khảo Cổ điển** (`parchment-olympiad` — nền kem cổ, mực nâu đỏ & xanh cổ vịt) | `\GraphFromPrufer`, `\GraphFromPoints`, `\GraphConvexHull`, `\GraphFarey` (`stern-brocot`), `\GraphTikzDrawTree`, `\GraphTikzDrawHull` | Đủ $4$ nguồn cho `\GraphTikzDrawTree` (cây Prüfer `root=1`, cây duyệt BFS, cây khung MST, cây Stern–Brocot; cả `down` và `right`) + đủ $5$ lớp cho `\GraphTikzDrawHull` (`calipers`, `diameter`, `jung`, `lune`, `reuleaux`). |
| **10** | `example-10_2026-11-22_ban-co-lat-gach-luoi-pick-va-farey` | **Neon / Infographic Sáng tạo** (`infographic-vivid` — thẻ bo góc đổ bóng nhẹ, màu tương phản cao) | `\GraphGridTile`, `\GraphLatticePolygon`, `\GraphFarey` (`order=`), `\GraphTikzDrawGrid`, `\GraphPrintProofBox` | Đủ $3$ chế độ của `\GraphTikzDrawGrid`: bàn cờ khuyết ô lát gạch (`chessboard`, `diagonal-k`, `complex-roots` kèm $\zeta^r$ và `show-tiling=true`), đa giác nguyên Pick (`show-pick-points=true` tách biệt $B$ và $I$), và sơ đồ đường tròn Ford cho dãy Farey $F_5$. |

---

<a id="phan-4"></a>
## Phần 4: Thiết kế Kỹ thuật Phong cách Handwriting & Các Style Tùy biến

### 4.1. Công thức Kỹ thuật cho Phong cách **Handwriting (`handwriting-sketch`)**

Để phong cách viết tay trông **chân thực như bản phác thảo bút mực trên vở học sinh / bảng nháp của thầy giáo** mà vẫn biên dịch $100\%$ tự động trên mọi máy TeX (không bị lỗi thiếu font hệ thống), gói `examples/common/fg-example-showcase.sty` sẽ cài đặt chuẩn 4 thành phần:

1. **Nét vẽ tay tự nhiên bằng TikZ `decorations.pathmorphing`:**
   * Nạp `\usetikzlibrary{decorations.pathmorphing, backgrounds, calc, patterns, shadows.blur}`.
   * Tạo kiểu nét bút mực run nhẹ:
     ```latex
     \tikzset{
       fg hand line/.style={
         decorate,
         decoration={random steps, segment length=3.2pt, amplitude=0.55pt},
         line cap=round, line join=round
       },
       fg hand circle/.style={
         decorate,
         decoration={random steps, segment length=2.5pt, amplitude=0.45pt}
       }
     }
     ```
2. **Bảng màu Mực Bút bi & Bút nhớ (Stationery Ink Palette):**
   * `fgPaperCream` (`RGB 254,252,243`): màu giấy vở hơi ngà ấm.
   * `fgPaperRule` (`RGB 203,213,225`): màu đường kẻ ô ly / dòng kẻ vở mờ.
   * `fgInkBlue` (`RGB 29,78,216`): mực bút bi xanh Thiên Long.
   * `fgInkRed` (`RGB 220,38,38`): bút bi đỏ gạch chân / tô sáng đáp án.
   * `fgHighlighter` (`RGB 254,240,138`): bút nhớ vàng tô nhẹ điểm nhấn.
3. **Đăng ký trực tiếp qua API chính thống `\GraphTikzDefineStyle`:**
   ```latex
   \GraphTikzDefineStyle{handwriting-sketch}[
     preset          = sgk-vietnam,
     vertex-style    = {fg hand circle, draw=fgInkBlue, fill=fgPaperCream,
                        line width=1.05pt, minimum size=7.2mm, text=fgInkBlue,
                        font=\itshape\bfseries},
     edge-style      = {fg hand line, draw=fgInkBlue!85, line width=1.0pt},
     highlight-style = {fg hand line, draw=fgInkRed, line width=1.9pt},
     bridge-style    = {fg hand line, draw=orange!85!black, line width=1.3pt, dashed},
     weight-style    = {fill=fgPaperCream, text=fgInkRed!85!black,
                        inner sep=1.2pt, font=\footnotesize\itshape\bfseries}
   ]
   ```
4. **Nền giấy vở ô ly & Phông chữ Viết tay An toàn (Zero-Crash Font Fallback):**
   * Nền giấy ô ly được vẽ tự động trong lớp nền (`on background layer`) của môi trường khung trình diễn bằng lưới mảnh `fgPaperRule` kèm đường lề đỏ bên trái giống trang vở học sinh Việt Nam.
   * Với `lualatex`/`xelatex`: tự động kiểm tra tồn tại phông viết tay (`\IfFontExistsTF{Segoe Print}`, `Comic Neue`, `Bradley Hand`, `TeX Gyre Chorus`) và chuyển mượt về phông nghiêng thân thiện `\itshape` nếu máy chủ biên dịch tối giản không cài phông viết tay hệ thống — đảm bảo **không bao giờ gãy biên dịch**.

### 4.2. Công thức Cho $4$ Phong cách Mở rộng Khác

* **`chalkboard-edu` (Bảng đen Phấn trắng — dùng trong `example-06`):** Nền xanh bảng lớp `#1B4332`, viền khung gỗ nâu nhẹ, nét vẽ tay `fg hand line` màu phấn trắng (`white!92`), phấn vàng (`yellow!65`) cho tô sáng, phấn hồng (`pink!80`) cho nhãn trọng số.
* **`academic-mono` (Chuyên khảo Springer — dùng trong `example-07`):** Nét mảnh `0.7pt` màu đen xám `#1F2937`, đỉnh trắng nhỏ `6mm`, điểm nhấn màu đỏ đô `#881337`, phông toán học cổ điển.
* **`parchment-olympiad` (Giấy da Cổ điển — dùng trong `example-09`):** Nền `#FDF6E3`, khung viền đôi (`double`), mực nâu đậm `#431407`, tô sáng xanh cổ vịt `#0F766E` và vàng đồng `#B45309`.
* **`infographic-vivid` (Infographic Hiện đại — dùng trong `example-10`):** Thẻ bo góc `6pt` với đổ bóng mềm (`blur shadow`), bảng màu bão hòa rõ ràng (xanh ngọc `#0EA5E9`, tím `#8B5CF6`, cam san hô `#F97316`) tối ưu cho báo cáo kỹ thuật và bài giảng điện tử.

---

<a id="phan-5"></a>
## Phần 5: Đề cương Chi tiết Từng Thư mục Ví dụ (`example-01` $\to$ `example-10`)

### `example-01_2026-11-22_ho-do-thi-mau-va-bo-cuc-tu-dong`
* **Phong cách:** *Editorial Modern* (`modern-color`).
* **Nội dung trình diễn:**
  * Phần 1: Phòng trưng bày trọn bộ **$11$ `preset`** xếp lưới $3$ cột kèm mã `\GraphNew` (nhấn mạnh cú pháp ngoặc `{...}` cho `{bipartite:2,3}`, `{turan:7,3}`, `{regular:6,3}`).
  * Phần 2: So sánh **$6$ chế độ `layout`** (`circle`, `polygon`, `grid`, `bipartite`, `spring` với `seed=2026`, `custom` với tọa độ ghim `/(x,y)`).
  * Phần 3: Thẻ "Giải phẫu Mã" cho thấy đồng thời mã `fastGraph` ($3$ dòng) và cấu trúc lệnh TikZ mà `fastgraph` phát ra.

### `example-02_2026-11-22_phong-cach-handwriting-phac-thao-vo-ghi` *(Trọng tâm Handwriting)*
* **Phong cách:** **Handwriting / Vở ghi Bút mực** (`handwriting-sketch` trên giấy vở kẻ ô ly + đường lề đỏ).
* **Nội dung trình diễn:**
  * Minh họa chi tiết cách khai báo `\GraphTikzDefineStyle{handwriting-sketch}[...]` kết hợp `decorations.pathmorphing` (`random steps`) — hiển thị **đầy đủ đoạn mã TikZ định nghĩa style viết tay** để người dùng sao chép trực tiếp.
  * 4 hình vẽ thực chiến trong phong cách vở ghi:
    1. Phác thảo bài toán tìm đường đi ngắn nhất Dijkstra (mực xanh nền + bút đỏ tô đường đi tối ưu + bút nhớ vàng quanh đỉnh nguồn/đích bằng TikZ bổ sung).
    2. Phác thảo bài toán bảy cây cầu / Euler có đánh số bước `(1), (2), ...`.
    3. Phác thảo cây Prüfer vẽ tay bằng `\GraphTikzDrawTree`.
    4. Phác thảo bàn cờ khuyết ô $4 \times 4$ gạch chéo bút chì bằng `\GraphTikzDrawGrid`.

### `example-03_2026-11-22_he-thong-5-theme-va-tuy-bien-3-tang`
* **Phong cách:** *Multi-Theme Showcase* (trình diễn đủ $5$ preset gốc + $1$ style kế thừa).
* **Nội dung trình diễn:**
  * Cùng một đồ thị mẫu có trọng số, tô sáng và cạnh cầu được vẽ trên cả **$5$ preset**: `sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`.
  * Minh họa trực quan bảng màu **$11$ màu RGB dựng sẵn** (`fgModern*`, `fgBlue*`).
  * Minh họa cơ chế ghi đè **3 tầng**: Tầng 1 (`preset`) $\to$ Tầng 2 (`\GraphTikzSet` trong ngoặc nhọn `{...}` tự khôi phục khi thoát nhóm + `\GraphTikzDefineStyle`) $\to$ Tầng 3 (khóa `vertex-style`, `edge-style`, `highlight-style` ngay trên lệnh vẽ).

### `example-04_2026-11-22_da-do-thi-co-huong-trong-so-va-cau`
* **Phong cách:** *Blueprint Kỹ thuật Nền tối* (`blueprint-dark`).
* **Nội dung trình diễn:**
  * Đồ thị có hướng (`directed=true`) với cặp cung ngược chiều $A \leftrightarrow B$ tự tách góc cong (`edge-bend=auto` vs `edge-bend=30`).
  * Đa đồ thị (`multigraph=true`) gồm 3 cạnh song song và khuyên tại đỉnh (`A--A`).
  * Hiển thị trọng số phân số (`3/2`, `7/4`) với nền che nét `halo`, nhãn bậc ngoài đỉnh `show-degrees=true`, và làm nổi bật cạnh cầu `show-bridges=true` bằng màu `fgBlueBridge`.
  * Minh họa cơ chế tự tịnh tiến & co giãn khung nhìn an toàn cho đồ thị có tọa độ lớn (ví dụ `(100, 120)` đến `(180, 160)`).

### `example-05_2026-11-22_to-sang-thuat-toan-chuyen-de-11-3`
* **Phong cách:** *SGK Việt Nam Chuẩn mực* (`sgk-vietnam`).
* **Nội dung trình diễn:**
  * Bộ 6 thẻ trực quan hóa trọn vẹn 6 thuật toán Chuyên đề 11.3 kết hợp với `\GraphPrintTraceTable` / `\GraphExplainEuler`:
    1. Cây duyệt BFS vs DFS (`\GraphTraverse`).
    2. Đường đi ngắn nhất Dijkstra (`\GraphDijkstra` + `target=`).
    3. Đường đi mọi cặp có trọng số âm Floyd–Warshall (`\GraphFloydWarshall` + `source=`, `target=`).
    4. Bài toán Người đưa thư Trung Hoa trên $K_4$ (`\GraphEuler[chinese-postman=true]` + `number-euler-edges=true` tách nét đứt cho cạnh lặp `copy=2`).
    5. Hành trình người du lịch TSP (`\GraphHamilton[optimize=min-weight]`).
    6. Cây khung nhỏ nhất Kruskal vs lớn nhất Prim (`\GraphMST`).

### `example-06_2026-11-22_to-mau-dinh-ramsey-va-do-thi-olympic`
* **Phong cách:** Kết hợp *Đề thi Đen trắng* (`exam-bw`) và *Bảng đen Phấn trắng* (`chalkboard-edu`).
* **Nội dung trình diễn:**
  * Tô màu đỉnh đồ thị Petersen (`algorithm=exact`, $\chi = 3$): so sánh chế độ 8 màu rực rỡ (trên bảng đen phấn màu) với chế độ **đơn sắc in photocopy `exam-bw`** (kiểu viền khác nhau + badge `[1]`, `[2]`, `[3]`).
  * Định lý Ramsey $R(3,3) = 6$ (`mode=edge-ramsey`, tô sáng tam giác đơn sắc trên $K_6$).
  * Cặp ghép hai phía & tập chứng nhân vi phạm Hall (`\GraphMatching` + `\GraphPrintProofBox`).
  * Luồng cực đại Edmonds–Karp / Menger (`\GraphFlow`) và đồ thị cực trị Turán / Max-Cut (`\GraphExtremal`) + Giải đấu 5 đỉnh (`\GraphTournament`).

### `example-07_2026-11-22_ghep-lop-tikz-va-xuat-toa-do-tuy-bien`
* **Phong cách:** *Academic Monograph / Springer* (`academic-mono`).
* **Nội dung trình diễn:**
  * Minh họa chi tiết sức mạnh kết hợp `fastGraph` + **TikZ thuần** qua 4 lệnh: `\GraphTikzEdges`, `\GraphTikzHighlightPath`, `\GraphTikzVertices`, `\GraphTikzExportCoords`.
  * Kịch bản 1: Đặt 1 lớp nền tô vùng cụm đỉnh (dùng `$(pt-B)+(-0.6,0.6)$`) nằm **dưới** lớp cạnh, rồi chồng lớp cạnh $\to$ lớp tô sáng MST $\to$ lớp đỉnh $\to$ mũi tên chú thích gắn vào `(fgV-A.west)`.
  * Kịch bản 2: Nhúng 2 đồ thị cạnh nhau trong cùng 1 `tikzpicture` bằng `context=embedded` trong các `\begin{scope}[xshift=...]`.
  * Hiển thị đầy đủ cả mã `fastGraph` lẫn đoạn mã TikZ tùy biến kề bên để người đọc dễ dàng học kỹ thuật ghép lớp.

### `example-08_2026-11-22_trinh-chieu-tung-buoc-va-slide-beamer`
* **Phong cách:** *Slide Trình chiếu* (`beamer-slide` trên `\documentclass[aspectratio=169]{beamer}`).
* **Nội dung trình diễn:**
  * Slide 1: Bìa bài giảng minh họa theme `beamer-slide`.
  * Slide 2–6 (tự động sinh bằng `step=beamer`): Trình chiếu từng bước cố định đỉnh của thuật toán Dijkstra kèm nhãn `(d, prev)` trên đầu mỗi đỉnh và bounding box cố định không giật slide.
  * Slide 7–11: Trình chiếu từng bước kết nạp cạnh của thuật toán Kruskal MST (`step=beamer`).
  * Slide 12: Trình diễn dải bước tĩnh `step=1..3` đặt ngang trên 1 slide kèm mã nguồn `fastGraph` và cấu hình Beamer.

### `example-09_2026-11-22_cay-phan-tang-va-hinh-hoc-bao-loi`
* **Phong cách:** *Vintage Parchment / Chuyên khảo Cổ điển* (`parchment-olympiad`).
* **Nội dung trình diễn:**
  * Phần 1 — Trọn bộ $4$ nguồn dữ liệu của `\GraphTikzDrawTree`:
    1. Cây Prüfer (`\GraphFromPrufer[code={1,1,4}]`, `orientation=down`).
    2. Cây duyệt BFS (`\GraphTraverse`, `orientation=right`).
    3. Cây khung MST (`\GraphMST`).
    4. Cây phân số Stern–Brocot (`\GraphFarey[stern-brocot-depth=3]`).
  * Phần 2 — Trọn bộ $5$ lớp của `\GraphTikzDrawHull` trên tập điểm 2D (tuân thủ nghiêm ngặt quy tắc đặt các đỉnh bao lồi lên đầu danh sách `points` để tránh hạn chế `calipers=true` ở `v2.0.0`):
    1. Bao lồi + đường kính + cặp đường tựa song song (`show-calipers=true`, `show-diameter=true`).
    2. Vòng tròn phủ tối thiểu Jung (`show-jung=true`).
    3. Miền trăng khuyết Lune (`show-lune=true`) và Tam giác hằng đường kính Reuleaux (`show-reuleaux=true`, trên tam giác bao lồi $3$ đỉnh).

### `example-10_2026-11-22_ban-co-lat-gach-luoi-pick-va-farey`
* **Phong cách:** *Neon / Infographic Sáng tạo* (`infographic-vivid`).
* **Nội dung trình diễn:**
  * Trọn bộ $3$ chế độ của `\GraphTikzDrawGrid`:
    1. **Bàn cờ lát gạch (`\GraphGridTile`):** 3 biến thể — bàn cờ $4 \times 4$ khuyết 2 ô góc đen (`coloring=chessboard`, không lát được kèm `\GraphPrintProofBox`), bàn cờ $4 \times 4$ khuyết 2 ô khác màu (`show-tiling=true` vẽ thanh domino bo tròn), và bàn cờ $6 \times 6$ thanh $1 \times 3$ minh họa `coloring=complex-roots` (hiện nhãn $\zeta^r$ trong từng ô) + `coloring=diagonal-k`.
    2. **Đa giác nguyên Pick (`\GraphLatticePolygon`):** Lưới nguyên đánh dấu phân biệt điểm biên $B$ và điểm trong $I$ (`show-pick-points=true`) kèm công thức $S = I + \frac{B}{2} - 1$ và đa thức Ehrhart.
    3. **Sơ đồ đường tròn Ford (`\GraphFarey[order=5]`):** Trục $[0, 1]$ với các đường tròn Ford tiếp xúc nhau cho dãy Farey $F_5$.

---

<a id="phan-6"></a>
## Phần 6: Quy trình Biên dịch PDF Tự động & Cổng Kiểm định Chất lượng (`QA Gate`)

### 6.1. Script Tự động hóa `examples/build_examples.py`

Cung cấp script Python chuẩn (không cần thư viện ngoài) thực hiện đồng bộ $4$ bước cho cả $10$ thư mục:
1. Thiết lập `TEXINPUTS` trỏ về thư mục gốc chứa `src/`, `drivers/` và `examples/common/`.
2. Biên dịch từng `.tex` thành `.pdf` ngay bên trong thư mục của nó bằng `lualatex -interaction=nonstopmode -halt-on-error` (chạy $2$ lượt với `example-08` Beamer hoặc tài liệu có mục lục/tham chiếu để ổn định vị trí).
3. Phân tích tệp `.log` để kiểm tra:
   * $0$ lỗi TeX / LaTeX (`! `).
   * $0$ mã lỗi `fastgraph` (`Package fastgraph Error`).
   * $0$ cảnh báo `Overfull \hbox` vượt ngưỡng `10pt` (bảo đảm thẩm mỹ tuyệt đối, không tràn chữ hay tràn khung mã).
4. Dọn sạch các tệp trung gian (`.aux`, `.log`, `.nav`, `.out`, `.snm`, `.toc`) sau khi kiểm tra đạt, chỉ giữ lại cặp `.tex` và `.pdf` sạch sẽ trong từng thư mục ví dụ.

### 6.2. Checklist Bắt buộc Chống Lỗi từ `manual-08`

Trước khi chạy biên dịch, rà soát $100\%$ mã trong $10$ ví dụ theo $7$ chốt chặn:
* [ ] Mọi tên ID trong cùng 1 tệp `.tex` là **duy nhất tuyệt đối** (không tái sử dụng ID gây `duplicate-id`).
* [ ] Mọi giá trị chứa dấu phẩy đều bọc `{...}` (`preset={bipartite:2,3}`, `holes={(1,1),(4,4)}`, `edge-style={...}`).
* [ ] Tất cả $9$ lệnh vẽ TikZ dùng đúng cú pháp vị trí `{<id>}[...]`; `\GraphTikzSet[...]` không có `{}`.
* [ ] Mọi lệnh dùng `\GraphTikzDrawStep` đều bật `trace=true` trên thuật toán nguồn.
* [ ] Mọi hình ghép lớp (`\GraphTikzEdges` + `\GraphTikzHighlightPath` + `\GraphTikzVertices` + `\GraphTikzExportCoords`) truyền **cùng `width` và `scale`**.
* [ ] Mọi ví dụ `\GraphConvexHull[calipers=true]` đặt các đỉnh bao lồi lên đầu danh sách `points` (tránh hạn chế đã biết ở `v2.0.0`).
* [ ] Nạp `\usepackage{amsmath}` ở mọi tệp có in ma trận và không bọc `\[...\]` quanh `\GraphPrintMatrix`.

---

<a id="phan-7"></a>
## Phần 7: Lộ trình Thực thi Theo Sprint & Tiêu chí Nghiệm thu (`DoD`)

### 7.1. Lộ trình Thực thi 4 Sprint

| Sprint | Hạng mục Bàn giao | Số PDF biên dịch | Mốc Kiểm tra (Checkpoint) |
| :--- | :--- | :---: | :--- |
| **Sprint 1 — Hạ tầng & Handwriting** | `examples/common/fg-example-showcase.sty` (khung 3 tầng + phong cách `handwriting-sketch`, `chalkboard-edu`, `academic-mono`, `parchment-olympiad`, `infographic-vivid`), `examples/build_examples.py`, `example-01`, `example-02` | $2 / 10$ | Cả 2 PDF biên dịch sạch `0` lỗi; kiểm tra trực quan trang vở ô ly & nét vẽ tay `random steps` của `example-02`. |
| **Sprint 2 — Theme, Đa đồ thị & Thuật toán** | `example-03`, `example-04`, `example-05`, `example-06` | $+4 \to 6 / 10$ | Đủ $5$ preset + `chalkboard-edu`; đủ đa cạnh/khuyên/cầu/tọa độ lớn; đủ $9$ loại thuật toán tô sáng + `exam-bw` badges `[k]`. |
| **Sprint 3 — Ghép lớp TikZ & Beamer** | `example-07`, `example-08` | $+2 \to 8 / 10$ | Ghép lớp khớp $100\%$ tọa độ `(fgV-*)` và `\GraphTikzExportCoords`; file PDF Beamer `example-08` chuyển slide mượt không giật bounding box. |
| **Sprint 4 — Cây, Hình học, Lưới & Tổng kết** | `example-09`, `example-10`, `examples/README.md`, chạy tổng kiểm `build_examples.py` | $10 / 10$ | Đủ $4$ nguồn cây, $5$ lớp bao lồi, $3$ chế độ lưới; $10/10$ PDF đạt chuẩn thẩm mỹ, $0$ lỗi log, sạch tệp tạm. |

### 7.2. Tiêu chí Nghiệm thu Cuối cùng (`Definition of Done`)

* [ ] Toàn bộ $10$ thư mục ví dụ trong `examples/` đặt tên đúng quy tắc `example-<STT>_2026-11-22_<noi-dung>/`, mỗi thư mục chứa đủ tệp `.tex` và tệp `.pdf` đã biên dịch thành công.
* [ ] Đạt độ phủ **$100\%$ khả năng vẽ hình** của `fastgraph v2.0.0` ($11/11$ lệnh TikZ, $5/5$ preset, $11/11$ preset đồ thị, $9$ layout, $9$ loại tô sáng thuật toán, $4$ nguồn cây, $5$ lớp bao lồi, $3$ chế độ lưới).
* [ ] Mỗi ví dụ thể hiện một phong cách đồ họa đặc trưng, trong đó `example-02` tái hiện sống động **phong cách Handwriting** (nét vẽ tay `random steps`, giấy vở kẻ ô ly, mực bút bi xanh/đỏ & bút nhớ vàng).
* [ ] Mọi PDF hiển thị song song trực quan **Hình vẽ thực tế + Mã nguồn `fastGraph` + Mã TikZ tùy biến/mở rộng** mà không cần `--shell-escape`.
* [ ] Chạy `python examples/build_examples.py` báo **10/10 PASS** với `0` lỗi TeX, `0` lỗi `fastgraph` và không có `Overfull \hbox` gây tràn lề.