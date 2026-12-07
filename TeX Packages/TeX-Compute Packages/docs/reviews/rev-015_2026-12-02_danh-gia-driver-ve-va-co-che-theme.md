# Báo cáo Rà soát Toàn diện: Driver Vẽ Hình & Cơ chế Tạo Theme trên 9 Gói `*Compute`

> **Mã tài liệu:** `rev-015` · **Ngày rà soát:** 2026-12-02 · **Phạm vi:** `FuncCompute`, `GeoCompute`, `GraphCompute`, `LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `StatCompute`, `TrigCompute`
> **Mục tiêu:** Đánh giá chi tiết kiến trúc driver đồ họa TikZ, cơ chế khai báo/chuyển đổi/kế thừa theme hiện tại, đồng thời **liệt kê đầy đủ 100% các theme đang tồn tại** trong mã nguồn (`drivers/` và `examples/common/`) để người dùng trực tiếp lựa chọn trước khi ban hành đặc tả chuẩn hóa chính thức (`design-015`).

---

## 1. Tổng quan & Ma trận Kiến trúc 9 Driver Vẽ Hiện tại

Toàn bộ 9 gói `*Compute` đều xây dựng tầng vẽ trên **100% TikZ thuần** (không phụ thuộc `pgfplots`), giúp biên dịch nhanh và tương thích cả 3 engine (`pdflatex`, `xelatex`, `lualatex`). Tuy nhiên, kiến trúc driver và cơ chế theme giữa các gói đang phân mảnh rõ rệt:

| Gói | Tệp driver vẽ & theme chính | Tự nạp cùng gói chính? | Tự bọc `tikzpicture`? | Kiểu khóa `l3keys` | Lệnh theme chính (`design-013`) | Số lệnh vẽ (`Draw`/`Plot`) |
|---|---|---|---|---|---|---|
| **FuncCompute** | `drivers/fastcalc-tikz-driver.sty`, `drivers/fastcalc-themes.code.tex`, `drivers/fastcalc-tkztab-driver.sty` | Không (nạp rời) | Hỗn hợp (`\CalcDraw` có, lệnh vẽ thành phần không) | `snake_case` (`x_range`, `y_clip`) | `\CalcTheme`, `\CalcDefineTheme`, `\CalcTkzTabTheme` | 19 |
| **GeoCompute** | `drivers/fastgeo-draw.sty`, `drivers/geodraw-{core,dispatch,theme,viewport,marks,2d,3d}.code.tex` | Không (nạp rời) | Không (người dùng tự bọc) | `kebab-case` (`show-labels`, `line-width`) | `\GeoTheme`, `\GeoDefineTheme` | 17 |
| **GraphCompute** | `drivers/fastgraph-tikz-driver.sty`, `drivers/fastgraph-tikz-themes.code.tex` | **Có** (`fastgraph.sty`) | **Có** | `kebab-case` (`show-weights`, `edge-bend`) | `\GraphTheme`, `\GraphDefineTheme` *(alias `DefineStyle`)* | 14 |
| **LinAlgCompute** | `drivers/lpcompute-tikz.code.tex` (2.498 dòng, gộp chung trong 1 tệp) | **Có** (`lpcompute.sty`) | **Có** | `kebab-case` (`hatch-style`, `all-vertices`) | `\LinAlgTheme`, `\LinAlgDefineTheme` | 13 |
| **ProbCompute** | `drivers/fastprob-tikz-{driver,theme,chart,tree,cornell,layouts}.code.tex` | **Có** (`fastprob.sty`) | **Có** | `kebab-case` (`show-mean`, `show-jumps`) | `\ProbTheme`, `\ProbDefineTheme` | 13 |
| **SeqCompute** | `drivers/fastseq-tikz-driver.sty`, `drivers/fastseq-tikz-themes.code.tex` | Không (nạp rời) | **Có** | `kebab-case` | `\SeqTheme`, `\SeqDefineTheme` *(alias `DefineStyle`)* | 9 |
| **SetCompute** | `drivers/fastset-tikz-driver.sty`, `drivers/fastset-tikz-themes.code.tex` | Không (nạp rời) | **Có** | `kebab-case` | `\SetTheme`, `\SetDefineTheme` | 7 |
| **StatCompute** | `drivers/fastplots.sty`, `drivers/fastplots-{themes,charts,autoscale}.code.tex` | Không *(nạp cả `faststats` + `fastplots` bị lỗi trùng biến)* | **Có** | Hỗn hợp + khoảng trắng (`show quartiles`) | `\StatTheme`, `\StatDefineTheme` *(+ `\StatPlot*`)* | 13 |
| **TrigCompute** | `drivers/fasttrig-tikz-driver.sty`, `drivers/fasttrig-tikz-themes.code.tex` | **Có** (`fasttrig.sty`) | Hỗn hợp (`\TrigDrawTriangle` cần tự bọc) | `kebab-case` (`show-sides`, `show-angles`) | `\TrigTheme`, `\TrigDefineTheme` *(alias `DefineStyle`)* | 13 |

### Ghi nhận sự cố kỹ thuật thực tế ở tầng nạp gói
1. **`StatCompute` xung đột khi nạp kép:** `fastplots.sty` tự nạp `faststats` bên trong nhưng thiếu guard bảo vệ; nếu người dùng viết `\usepackage{faststats}\usepackage{fastplots}` sẽ lỗi ngay `! LaTeX Error: Control sequence \g__faststats_registry_seq already defined.`
2. **`FuncCompute` tách theme bảng biến thiên:** `\CalcTheme` điều khiển đồ thị TikZ (`fastcalc-themes.code.tex`), trong khi `\CalcTkzTabTheme` đứng riêng ở `fastcalc-tkztab-driver.sty` với biến toàn cục riêng (`\g__fastcalc_tkz_theme_tl` mặc định `sgk_bw`), không đồng bộ tự động khi đổi `\CalcTheme`.

---

## 2. Danh mục Đầy đủ Toàn bộ Các Theme Đang Tồn tại

### 2.1. Theme lõi trong `drivers/` (theo từng gói)

| Gói | Nguồn khai báo | Danh sách tên theme nguyên gốc đang có | Ghi chú kỹ thuật |
|---|---|---|---|
| **FuncCompute** | `drivers/fastcalc-themes.code.tex` (247L) | `sgk_bw`, `modern_flat`, `cornell_pastel`, `blueprint_dark`, `academic_serif`, `handdrawn_sketch` *(6 theme)* | Dùng TikZ style namespace `fc_themes/<name>/.style`; biến `tkz-tab` mặc định `sgk_bw`. |
| **GeoCompute** | `drivers/geodraw-theme.code.tex` (312L) | `default`, `exam`, `textbook`, `slide`, `blueprint` *(5 theme)* | Lưu trong `prop` registry với role styles (`segment`, `line`, `ray`, `circle`, ...), hỗ trợ kế thừa. |
| **GraphCompute** | `drivers/fastgraph-tikz-themes.code.tex` (538L) | `sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark` *(5 theme)* | Hard-code trong `\str_case`; `\GraphDefineTheme` chỉ là alias của `DefineStyle` nên không tạo được theme mới. |
| **LinAlgCompute** | `drivers/lpcompute-tikz.code.tex` (2.498L) | **Lớp chuẩn mới:** `sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `default`<br>**Lớp preset cũ:** `textbook`, `cornell`, `obsidian`, `classicbw` *(9 tên)* | Hỗ trợ kế thừa (`O{}`), nhưng gộp chung 2 lớp tên cũ/mới trong một tệp lớn 2.498 dòng. |
| **ProbCompute** | `drivers/fastprob-tikz-theme.code.tex` (232L) & `fastprob-tikz-driver.code.tex` (897L) | **Lớp chuẩn mới:** `sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`<br>**Lớp preset cũ:** `textbook`, `classicbw`, `obsidian`, `beamer` *(9 tên)* | Tồn tại song song hai hệ thống tên (`exam-bw` vs `classicbw`, `blueprint-dark` vs `obsidian`, `beamer-slide` vs `beamer`). |
| **SeqCompute** | `drivers/fastseq-tikz-themes.code.tex` (171L) | `sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark` *(5 theme)* | Hard-code trong `\str_case`; `\SeqDefineTheme` chỉ là alias của `DefineStyle`. |
| **SetCompute** | `drivers/fastset-tikz-themes.code.tex` (210L) | `sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark` *(5 theme)* | Có registry và hỗ trợ kế thừa trong `SetTikzThemeDefine`. |
| **StatCompute** | `drivers/fastplots-themes.code.tex` (342L) | `sgk_bw`, `modern_flat`, `cornell_pastel`, `blueprint_dark`, `academic_serif` *(5 theme)* | Có thêm `\StatPlotThemeColor`, `\StatPlotThemePattern` (hỗ trợ gạch chéo in đen trắng rất tốt). |
| **TrigCompute** | `drivers/fasttrig-tikz-themes.code.tex` (252L) | `sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark` *(5 theme)* | Hard-code trong `\str_case`; `\TrigDefineTheme` chỉ là alias của `DefineStyle`. |

### 2.2. Theme nghệ thuật / trình bày bổ sung trong `examples/common/`

Ngoài `drivers/`, 5 gói đã tự phát triển thêm các bộ style/theme mở rộng trong `examples/common/`:

| Gói | Tệp trong `examples/common/` | Các style / theme bổ sung đang có |
|---|---|---|
| **GeoCompute** | `fastgeo-theme-book.sty`, `fastgeo-theme-exam.sty`, `TEMPLATE-theme.sty` | `book`, `exam`, `template` |
| **GraphCompute** | `fg-example-showcase.sty` (386L) | `handwriting-sketch`, `chalkboard-edu`, `academic-mono`, `parchment-olympiad`, `infographic-vivid` |
| **SeqCompute** | `fs-example-showcase.sty` (256L) | `handwriting-sketch`, `chalkboard-edu`, `academic-mono`, `parchment-classic`, `infographic-vivid` |
| **SetCompute** | `fset-example-showcase.sty` (231L) | `handwriting-ink`, `chalkboard-edu`, `academic-mono`, `parchment-classic`, `infographic-vivid` |
| **TrigCompute** | `ft-example-showcase.sty` (172L) | `handwriting-ink`, `chalkboard-edu`, `academic-mono`, `parchment-classic`, `infographic-vivid` |

### 2.3. Bảng Gom nhóm Toàn bộ Theme Hiện có theo 11 Phong cách Thị giác (Để Người dùng Chọn)

Tổng hợp từ cả `drivers/` và `examples/common/`, toàn bộ các theme hiện tại quy về **11 phong cách thị giác độc lập** sau:

| STT | Phong cách (Archetype) | Các tên đang dùng rải rác ở 9 gói | Mô tả thị giác & Mục đích sử dụng |
|---:|---|---|---|
| 1 | **SGK Việt Nam** | `sgk-vietnam`, `textbook`, `default`, `book` | Nét rõ, bảng màu xanh–đỏ sư phạm quen thuộc theo chuẩn SGK GDPT 2018. |
| 2 | **Đề thi Đen trắng** | `exam-bw`, `sgk_bw`, `classicbw`, `exam` | Đơn sắc đen–trắng–xám, dùng nét đứt/gạch chéo (pattern) để in laser/photocopy rõ nét. |
| 3 | **Hiện đại Đa sắc** | `modern-color`, `modern_flat` | Màu sắc phẳng hiện đại (Slate/Blue/Teal/Amber), phù hợp tài liệu số, sách màu, web PDF. |
| 4 | **Trình chiếu Slide** | `beamer-slide`, `beamer`, `slide` | Nét dày, chữ to, độ tương phản cao tối ưu cho máy chiếu / Beamer. |
| 5 | **Bản vẽ Kỹ thuật Nền tối** | `blueprint-dark`, `blueprint_dark`, `blueprint`, `obsidian` | Nền tối (xanh đậm hoặc đen than), nét sáng (cyan/vàng/trắng) cho slide tối hoặc dark-mode. |
| 6 | **Ghi chú Cornell Pastel** | `cornell_pastel`, `cornell` | Nền kem nhẹ (`#FFFDF7`), màu pastel dịu mắt kiểu sổ tay Cornell. |
| 7 | **Chuyên khảo Học thuật** | `academic_serif`, `academic-mono` | Phong cách sách chuyên khảo / bài báo khoa học trang nhã, trung tính (đỏ rượu/xám than). |
| 8 | **Phác thảo Viết tay** | `handdrawn_sketch`, `handwriting-sketch`, `handwriting-ink` | Nét mực xanh/đỏ trên nền giấy kẻ ô hoặc giấy kem, tạo cảm giác vẽ tay tự nhiên. |
| 9 | **Bảng Phấn Lớp học** | `chalkboard-edu` | Nền xanh bảng lớp, nét phấn trắng/vàng/hồng phục vụ minh họa sư phạm sinh động. |
| 10 | **Giấy Da Cổ điển** | `parchment-classic`, `parchment-olympiad` | Nền vàng ngà cổ điển, chữ nâu gụ & viền vàng đồng cho tuyển tập Olympic/chuyên đề. |
| 11 | **Infographic Rực rỡ** | `infographic-vivid` | Bảng màu tương phản mạnh, rực rỡ cho poster, báo cáo trực quan. |

---

## 3. Phân tích Chuyên sâu 5 Đứt gãy Kiến trúc Hiện tại

1. **Bốn cơ chế lưu trữ nội bộ không tương thích nhau:**
   - *Kiểu 1 (`\tikzset` namespace):* `FuncCompute` (`fc_themes/<name>/.style`) và `StatCompute` (`stat_themes/<name>/.style`).
   - *Kiểu 2 (`l3prop` registry + kế thừa):* `GeoCompute`, `SetCompute`, `LinAlgCompute`.
   - *Kiểu 3 (`\str_case` hard-code):* `GraphCompute`, `SeqCompute`, `TrigCompute`.
   - *Kiểu 4 (Preset + Palette hai tầng):* `ProbCompute` (`\str_case` trộn lẫn tên mới/cũ).
2. **Lỗ hổng `\*DefineTheme` là alias của `DefineStyle` ở 3 gói (`Graph`, `Seq`, `Trig`):**
   - Trong `GraphCompute`, `SeqCompute`, `TrigCompute`, lệnh `\GraphDefineTheme`, `\SeqDefineTheme`, `\TrigDefineTheme` thực chất trỏ vào `*TikzDefineStyle` (định nghĩa style TikZ cục bộ cho từng đối tượng), **không đăng ký được một theme hoàn chỉnh vào danh sách `theme=<tên-mới>`**.
3. **Thiếu chữ ký thống nhất & thiếu kế thừa (`base`) ở 6/9 gói:**
   - Hiện tồn tại 3 chữ ký khác nhau: `{ m m }` (`Func`, `Geo`, `Set`, `Stat`), `{ m O{} }` (`LinAlg`, `Prob`), và `DefineStyle` (`Graph`, `Seq`, `Trig`).
   - Chỉ `Geo`, `LinAlg`, `Set` cho phép kế thừa từ theme có sẵn; 6 gói còn lại bắt người dùng khai báo lại từ đầu nếu chỉ muốn chỉnh 1–2 màu.
4. **Phạm vi tác dụng (`local` vs `global`) thiếu nhất quán:**
   - `Geo`, `Graph`, `Seq` đổi theme **cục bộ** (tự phục hồi khi ra khỏi `{...}`), còn `Func`, `LinAlg`, `Prob`, `Stat`, `Trig` gán **toàn cục**, dễ làm rò rỉ style sang hình kế tiếp trong cùng tài liệu.
5. **Bất đồng bộ hợp đồng `tikzpicture`, cách nạp và đặt tên khóa:**
   - Người dùng không đoán trước được gói nào tự nạp driver (`Graph`, `LinAlg`, `Prob`, `Trig`), gói nào phải nạp riêng (`Func`, `Geo`, `Seq`, `Set`, `Stat`), và lệnh nào tự mở `tikzpicture` hay bắt tự bọc ngoài (`Geo`, `\TrigDrawTriangle`).
   - Khóa tùy chọn vẫn còn `snake_case` (`FuncCompute`) và có khoảng trắng (`show quartiles` ở `StatCompute`).

---

## 4. Điểm mạnh Đáng kế thừa khi Chuẩn hóa

- **Thuần TikZ đa engine:** Không phụ thuộc `pgfplots`, bảo đảm độ ổn định cao trên `pdflatex`, `xelatex`, `lualatex`.
- **Chế độ đen trắng bằng Pattern của `StatCompute`:** Cơ chế `\StatPlotThemePattern` tự động đổi màu tô đặc sang gạch chéo khi ở chế độ in đề thi đen trắng — rất nên chuẩn hóa thành tính năng chung cho các gói có tô miền (`Func`, `LinAlg`, `Prob`, `Set`, `Stat`).
- **Kiến trúc `prop` registry + kế thừa của `GeoCompute`/`SetCompute`/`LinAlgCompute`:** Tách biệt được token ngữ nghĩa (`ink`, `canvas`, `primary`, `accent`...) khỏi lệnh vẽ TikZ cụ thể.

---

## 5. Phiếu Chốt Quyết định cho Bước Chuẩn hóa Chính thức (`design-015`)

Trước khi soạn thảo đặc tả chính thức `design-015` và triển khai mã nguồn, bạn chỉ cần chốt 4 điểm sau từ các bảng trên:

1. **Chọn bộ Theme chuẩn toàn dự án (từ 11 phong cách ở Mục 2.3):**
   - *Bộ lõi (Core — bắt buộc cả 9 gói đều có sẵn trong `drivers/`):* Bạn muốn chọn những theme nào? *(Gợi ý mặc định: 5 theme `sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`; hoặc bổ sung thêm `academic-serif`, `cornell-pastel`...)*
   - *Bộ mở rộng (Extended — tùy chọn hoặc đặt trong module theme mở rộng):* Có giữ thêm các theme nghệ thuật (`handwriting-sketch`, `chalkboard-edu`, `parchment-classic`, `infographic-vivid`) trong `drivers/` hay để ở tầng showcase?
2. **Chữ ký `\<Pfx>DefineTheme` và Phạm vi `\<Pfx>Theme`:**
   - Đề xuất: `\<Pfx>DefineTheme{<tên>}[<base>]{<key=val>}` (kế thừa từ `<base>`, mặc định `sgk-vietnam`) và `\<Pfx>Theme{<tên>}` đổi **cục bộ** theo nhóm TeX (kèm `\<Pfx>Theme*{<tên>}` cho toàn cục).
3. **Bộ Semantic Tokens chuẩn dùng chung cả 9 gói:**
   - Lớp chung (Layer 1): `canvas`, `ink`, `primary`, `secondary`, `accent`, `highlight`, `muted`, `axis`, `grid`, `line-width`, `font-size`, `bw-mode`.
4. **Hợp đồng nạp driver & `tikzpicture`:**
   - Gỡ lỗi xung đột nạp kép của `StatCompute` (`faststats` + `fastplots`), đồng bộ `\CalcTkzTabTheme` theo `\CalcTheme`, và chuẩn hóa khóa `l3keys` sang `kebab-case` (giữ alias cũ).
