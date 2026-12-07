# Đặc tả Chuẩn hóa Driver Vẽ Hình & Hệ thống Theme Toàn Dự án (`design-015`)

> **Mã tài liệu:** `design-015` · **Ngày ban hành:** 2026-12-02 · **Trạng thái:** Hiệu lực toàn dự án
> **Phạm vi:** Toàn bộ 9 gói `*Compute` (`FuncCompute`, `GeoCompute`, `GraphCompute`, `LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `StatCompute`, `TrigCompute`).
> **Cơ sở & Tài liệu liên quan:**
> - [rev-015_2026-12-02_danh-gia-driver-ve-va-co-che-theme.md](../reviews/rev-015_2026-12-02_danh-gia-driver-ve-va-co-che-theme.md) — Báo cáo rà soát toàn diện 9 driver vẽ & danh mục theme hiện có
> - [design-000_2026-12-02_package-structure-rules.md](./design-000_2026-12-02_package-structure-rules.md) — Quy chuẩn cấu trúc gói (`src/` vs `drivers/`)
> - [design-013_2026-12-02_chuan-hoa-quy-uoc-dat-ten-lenh-toan-du-an.md](./design-013_2026-12-02_chuan-hoa-quy-uoc-dat-ten-lenh-toan-du-an.md) — Quy ước đặt tên lệnh chuẩn (`\<Pfx>Draw*`, `\<Pfx>Theme`, `\<Pfx>DefineTheme`)
> - [design-014_2026-12-02_chuan-hoa-vi-du-thuc-te-va-quy-chuan-examples.md](./design-014_2026-12-02_chuan-hoa-vi-du-thuc-te-va-quy-chuan-examples.md) — Quy chuẩn ví dụ thực tế

---

## 1. Mục tiêu & Nguyên tắc Thiết kế

Đặc tả này thống nhất toàn bộ tầng đồ họa TikZ và hệ thống theme của 9 gói `*Compute` nhằm đạt 4 mục tiêu:
1. **Tương thích tuyệt đối với mọi bộ thiết kế sách (`.cls`):** Không gây xung đột `Option clash` với `xcolor`/`tikz`, và cho phép mỗi `.cls` tự động đồng bộ bảng màu/phong cách cho tất cả 9 gói chỉ tại một nơi.
2. **Kiến trúc tách rời sạch sẽ (`L1`):** Lõi tính toán (`src/`) nhẹ, không phụ thuộc TikZ; driver vẽ (`drivers/`) được nạp theo nhu cầu.
3. **Đồng nhất bộ theme & cơ chế kế thừa:** Mọi gói cùng hỗ trợ bộ 4 theme cốt lõi + theme cầu nối `class-sync`, cùng một chữ ký `\<Pfx>DefineTheme` và phạm vi `local` nhất quán.
4. **Bảo toàn tương thích ngược:** Giữ alias chuyển tiếp cho các tên theme và khóa cũ để không làm gãy `l3build` và ví dụ hiện hành.

---

## 2. Kiến trúc Driver Vẽ & Cơ chế Nạp Phương án L1

### 2.1. Chính sách Nạp gói Phương án L1 (Tách rời mặc định + Bật gọn bằng Option)
- **Mặc định (`nodraw`):** Khi gọi `\usepackage{<pkg>}`, gói **chỉ nạp lõi tính toán** trong `src/`, tuyệt đối không nạp `tikz`, `xcolor`, hay `pgfplots`.
- **Nạp nhanh qua Package Options:** Mọi gói chính (`fastcalc`, `fastgeo`, `fastgraph`, `lpcompute`, `fastprob`, `fastseq`, `fastset`, `faststats`, `fasttrig`) đều hỗ trợ thống nhất 4 tùy chọn:
  - `\usepackage[draw]{<pkg>}` — Nạp lõi + driver vẽ TikZ (`<pkg>-tikz-driver.sty` / `fastgeo-draw.sty` / `fastplots.sty`).
  - `\usepackage[table]{<pkg>}` — Nạp lõi + driver bảng biểu (nếu gói có tách `*-table-driver.sty`).
  - `\usepackage[all]{<pkg>}` — Nạp lõi + driver vẽ + driver bảng biểu (và `tkz-tab` nếu có).
  - `\usepackage[nodraw]{<pkg>}` — Tường minh tắt nạp driver vẽ (giá trị mặc định).
- **Nạp rời truyền thống vẫn hoạt động an toàn:** Người dùng hoặc `.cls` có thể viết `\usepackage{<pkg>}` rồi `\usepackage{<pkg>-tikz-driver}` sau khi `.cls` đã cấu hình xong `xcolor`/`tikz`.
- **Guard chống nạp trùng (Bắt buộc):** Mọi tệp trong `src/` và `drivers/` phải có guard chống nạp lại (`\@ifpackageloaded{...}` hoặc `\ProvidesExplPackage` chuẩn, không dùng `\input` trần tạo biến toàn cục lặp lại), giải quyết triệt để lỗi trùng biến như khi nạp cả `faststats` và `fastplots`.

### 2.2. Cấu trúc Tệp Chuẩn trong `drivers/`
Mỗi gói có driver vẽ phải tổ chức tối thiểu 2 tệp rõ trách nhiệm:
- `drivers/<pkg>-tikz-themes.code.tex`: Chỉ chứa `l3prop` theme registry, định nghĩa các semantic tokens, 4 theme cốt lõi, theme `class-sync`, và các alias tương thích ngược.
- `drivers/<pkg>-tikz-driver.sty`: Nạp `<pkg>-tikz-themes.code.tex`, cung cấp các lệnh vẽ `\<Pfx>Draw*` và tích hợp `l3keys`.

### 2.3. Hợp đồng `tikzpicture` & Quy ước Khóa `l3keys`
- **Tự bọc `tikzpicture`:** Các lệnh vẽ cấp cao (`\CalcDraw`, `\GraphDraw`, `\LinAlgDraw*`, `\ProbDraw*`, `\SeqDraw*`, `\FinDraw*`, `\SetDraw*`, `\StatDraw*`, `\TrigDrawWave`, `\TrigDrawUnitCircle`, `\TrigDrawTriangle`, `\TrigDrawModel`) tự mở/đóng môi trường `tikzpicture` theo mặc định, và nên hỗ trợ khóa `standalone=true|false` khi cần ghép nhiều hình trong một `tikzpicture`.
- **Lệnh lắp ghép hình học sơ cấp:** Nhóm lệnh vẽ từng đối tượng của `GeoCompute` (`\GeoDrawPoint`, `\GeoDrawSegment`, `\GeoDrawCircle`, `\GeoDrawPolygon`, ...) giữ cơ chế chạy bên trong môi trường `tikzpicture` của người dùng.
- **Quy ước khóa `l3keys`:** Toàn bộ khóa mới phải dùng **`kebab-case`** (`show-grid`, `line-width`, `x-range`, `y-clip`, `show-quartiles`, `bw-mode`). Các khóa cũ dạng `snake_case` (`x_range`, `y_clip`) hoặc có khoảng trắng (`show quartiles`) được giữ dưới dạng alias tương thích.

---

## 3. Bộ 4 Theme Chuẩn Cốt lõi + Theme Cầu nối `class-sync`

### 3.1. Chuẩn hóa Định danh (`kebab-case` + Tự động chuẩn hóa `_` → `-`)
Mọi lệnh `\<Pfx>Theme{<tên>}`, `\<Pfx>DefineTheme{<tên>}`, và khóa `[theme=<tên>]` đều thực hiện bước chuẩn hóa chuỗi đầu vào (`\tl_replace_all:Nnn \l_tmpa_tl { _ } { - }` và chuyển chữ thường), nhờ đó **`sgk_vietnam` và `sgk-vietnam` (tương tự `cornell_pastel` và `cornell-pastel`) được hiểu là một**.

### 3.2. Danh sách 5 Theme Bắt buộc ở Cả 9 Gói

| Tên chuẩn (`kebab-case`) | Alias tương thích | Bảng màu Semantic gợi ý (HEX) | Đặc tính & Mục đích sử dụng |
|---|---|---|---|
| `sgk-vietnam` *(mặc định khi chưa có `.cls`)* | `sgk_vietnam`, `textbook`, `default`, `book` | `canvas=#FFFFFF`, `ink=#111827`, `primary=#1D4ED8`, `secondary=#DC2626`, `accent=#0F766E`, `muted=#64748B`, `grid=#E2E8F0` | Nét rõ, tương phản chuẩn sách giáo khoa GDPT 2018; trục tọa độ mũi tên latex chuẩn Việt Nam. |
| `cornell-pastel` | `cornell_pastel`, `cornell` | `canvas=#FFFDF7`, `ink=#1E293B`, `primary=#2563EB`, `secondary=#0F766E`, `accent=#B45309`, `highlight=#FEF08A`, `grid=#FDE68A` | Nền giấy kem dịu mắt, bo góc nhẹ, màu pastel hài hòa theo phong cách ghi chú Cornell. |
| `handwriting-sketch` | `handwriting-ink`, `handdrawn_sketch`, `handdrawn-sketch` | `canvas=#FEFCF3`, `ink=#1E3A8A`, `primary=#1D4ED8`, `secondary=#DC2626`, `accent=#B45309`, `grid=#CBD5E1` | Nét mực xanh/đỏ trên nền giấy kẻ ô nhẹ (`grid` chấm/mảnh), tạo cảm giác phác thảo viết tay tự nhiên. |
| `chalkboard-edu` | — | `canvas=#1B4332`, `ink=#F8FAFC`, `primary=#FDE047`, `secondary=#F9A8D4`, `accent=#67E8F9`, `muted=#A7F3D0`, `grid=#2D6A4F` | Nền xanh bảng phấn lớp học, nét phấn trắng/vàng/hồng/lơ nổi bật, dùng cho minh họa bảng lớp/slide. |
| `class-sync` *(tự động kích hoạt khi `.cls` có token)* | `auto`, `inherit` | Đọc động từ bộ token `tc*` của `.cls` (xem Mục 4); nếu `.cls` chưa khai báo thì tự lùi về `sgk-vietnam` | Đồng bộ 100% màu sắc, độ dày nét và chế độ đen-trắng theo bộ thiết kế sách `.cls`. |

### 3.3. Chính sách Alias Chuyển tiếp cho Các Theme Cũ Khác
Để các file kiểm thử `l3build` và ví dụ cũ tiếp tục biên dịch sạch trong giai đoạn chuyển tiếp, mỗi gói giữ ánh xạ alias ở tầng registry:
- `exam-bw`, `sgk_bw`, `sgk-bw`, `classicbw`, `exam` → ánh xạ về `sgk-vietnam` kèm bật `bw-mode=true` (nét đơn sắc đen-trắng + pattern gạch chéo).
- `modern-color`, `modern_flat`, `modern-flat` → `sgk-vietnam` hoặc bảng màu hiện đại tương đương.
- `beamer-slide`, `beamer`, `slide` → `sgk-vietnam` với `line-width=thick`.
- `blueprint-dark`, `blueprint_dark`, `blueprint`, `obsidian` → `chalkboard-edu` (hoặc giữ bảng màu tối tương thích cũ nếu `testfiles` so `.tlg`).

---

## 4. Giao thức Cầu nối `.cls` ↔ 9 Gói `*Compute` (`class-sync` Protocol)

### 4.1. Bộ Layer 1 Semantic Tokens Chuẩn (Dùng chung cho cả 9 gói)
Một bộ thiết kế sách (`.cls`) chỉ cần định nghĩa các màu và cờ chuẩn có tiền tố `tc` (khớp với `tc-example.sty`):

| Token chuẩn | Loại | Ý nghĩa ngữ nghĩa | Giá trị lùi mặc định (`sgk-vietnam`) |
|---|---|---|---|
| `tcCanvas` | Màu | Màu nền khung vẽ | `#FFFFFF` |
| `tcInk` | Màu | Màu chữ, viền, nhãn chính | `#111827` |
| `tcPrimary` | Màu | Đường/đối tượng/cột dữ liệu chính | `#1D4ED8` |
| `tcSecondary` | Màu | Đường/đối tượng phụ thứ hai | `#DC2626` |
| `tcAccent` | Màu | Điểm đặc biệt, đường tiệm cận, điểm nhấn | `#0F766E` |
| `tcHighlight` | Màu | Vùng tô miền nghiệm, tích phân, vùng chọn | `#93C5FD` |
| `tcMuted` | Màu | Nhãn phụ, đường gióng, chú thích mờ | `#64748B` |
| `tcAxis` | Màu | Trục tọa độ | `#1E293B` |
| `tcGrid` | Màu | Lưới tọa độ nền | `#E2E8F0` |
| `\tcClassBWMode` | Macro/Flag (`true`/`false`) | Bật chế độ in đen trắng dùng pattern gạch chéo | `false` |
| `\tcClassLineWidth` | Kích thước | Độ dày nét vẽ chuẩn của sách | `0.9pt` |
| `\tcClassLabelFont` | Font macro | Kiểu chữ nhãn trên hình vẽ | `\small\sffamily` |

### 4.2. Thứ tự Ưu tiên Giải quyết Theme (Precedence Order)
Khi một lệnh vẽ `\<Pfx>Draw*` thực thi, driver xác định theme theo thứ tự ưu tiên từ cao xuống thấp:
1. **Ghi đè cục bộ ngay tại lệnh vẽ:** `\<Pfx>Draw*{...}[theme=chalkboard-edu]`.
2. **Chọn theme theo phạm vi nhóm TeX:** `\<Pfx>Theme{cornell-pastel}` (chỉ có hiệu lực trong nhóm `{...}` hiện tại, trừ khi gọi `\<Pfx>Theme*{...}`).
3. **Cầu nối `.cls` (`class-sync`):** Nếu chưa bị ghi đè bởi bước 1–2 và `.cls` đã khai báo cờ `\tcClassThemeActive` (hoặc tồn tại màu `tcPrimary`), tự động dùng `class-sync`.
4. **Mặc định an toàn:** Nếu không có `.cls` tùy chỉnh, tự động dùng `sgk-vietnam`.

### 4.3. Mẫu Tích hợp trong Một Bộ Thiết kế Sách (`.cls`)
```latex
% Trong file my-math-book.cls (hoặc olympiad-book.cls)
\RequirePackage{xcolor}
\definecolor{tcCanvas}{HTML}{FFFDF7}
\definecolor{tcInk}{HTML}{1E293B}
\definecolor{tcPrimary}{HTML}{1E3A8A}
\definecolor{tcSecondary}{HTML}{BE123C}
\definecolor{tcAccent}{HTML}{0F766E}
\definecolor{tcHighlight}{HTML}{BFDBFE}
\definecolor{tcMuted}{HTML}{64748B}
\definecolor{tcAxis}{HTML}{334155}
\definecolor{tcGrid}{HTML}{E2E8F0}
\newcommand{\tcClassBWMode}{false}
\newcommand{\tcClassLineWidth}{1.0pt}
\newcommand{\tcClassLabelFont}{\small\sffamily}
\newcommand{\tcClassThemeActive}{true}

% Sau đó tác giả chương sách chỉ cần nạp các gói cần vẽ:
% \usepackage[draw]{fastcalc}
% \usepackage[draw]{fastgeo}
% Toàn bộ hình vẽ sẽ tự động mang đúng bảng màu của my-math-book.cls!
```

---

## 5. Hợp đồng API Tạo & Quản lý Theme Thống nhất

### 5.1. Hai Lệnh Giao tiếp Chuẩn trên Cả 9 Gói
1. **Chọn theme:**
   - `\<Pfx>Theme{<tên>}`: Đổi theme **cục bộ (local)** trong nhóm TeX hiện tại; tự phục hồi theme trước đó khi thoát `{...}` hoặc môi trường.
   - `\<Pfx>Theme*{<tên>}`: Đổi theme **toàn cục (global)** cho phần còn lại của tài liệu.
2. **Tạo / Kế thừa theme mới (Registry `l3prop` thật sự):**
   - Cú pháp chuẩn thống nhất cho cả 9 gói:
     ```latex
     \<Pfx>DefineTheme{<tên-mới>}[<theme-gốc>]{<danh-sách key=value>}
     ```
   - `<theme-gốc>` mặc định là `sgk-vietnam` nếu bỏ qua đối số tùy chọn `[...]`.
   - Khi đăng ký, theme mới được lưu trực tiếp vào `l3prop` registry của gói và **dùng được ngay** trong `\<Pfx>Theme{<tên-mới>}` lẫn `[theme=<tên-mới>]` của mọi lệnh vẽ `\<Pfx>Draw*` (khắc phục hoàn toàn lỗi `\*DefineTheme` chỉ là alias của `DefineStyle` ở `GraphCompute`, `SeqCompute`, `TrigCompute`).
   - Hỗ trợ cả **Layer 1 Semantic Keys** (chung 9 gói: `canvas`, `ink`, `primary`, `secondary`, `accent`, `highlight`, `muted`, `axis`, `grid`, `bw-mode`, `line-width`, `font-size`) và **Layer 2 Domain Keys** riêng của từng gói (ví dụ `vertex-fill` ở `Graph`, `bar-pattern` ở `Stat`, `region-fill` ở `LinAlg`/`Set`).

### 5.2. Đồng bộ Chế độ Đen-Trắng (`bw-mode`) & `tkz-tab`
- Khi `bw-mode=true` (từ theme hoặc từ `\tcClassBWMode` của `.cls`), các gói có tô miền/cột (`Func`, `LinAlg`, `Prob`, `Set`, `Stat`) tự động chuyển sang nét đơn sắc + pattern gạch chéo (`north east lines`, `crosshatch`, `dots`...) để in ấn rõ nét.
- Tại `FuncCompute`, lệnh `\CalcTheme{<tên>}` (hoặc `class-sync`) phải tự động đồng bộ luôn màu/nét cho `\CalcTkzTabTheme` (vẫn giữ `\CalcTkzTabTheme{<tên>}` để ghi đè riêng bảng biến thiên khi cần).

---

## 6. Lộ trình Triển khai & Tiêu chí Nghiệm thu

Việc chuyển mã nguồn thực tế của 9 gói theo `design-015` được chia thành 4 chặng kiểm soát rủi ro (cập nhật dần `testfiles/` và `examples/` tương ứng):

| Chặng | Nội dung triển khai | Tiêu chí nghiệm thu |
|---|---|---|
| **T1 — Hạ tầng L1 & Guard nạp gói** | Thêm options `[draw]` / `[nodraw]` / `[table]` / `[all]` (mặc định `nodraw`) và guard chống nạp trùng cho cả 9 gói; sửa lỗi `faststats` + `fastplots`; cập nhật `testfiles/` và `examples/` gọi `[draw]` khi cần. | `l3build check` và `qa/qa.py` 3 engine pass trên 9/9 gói. |
| **T2 — Thống nhất `l3prop` Registry & 4+1 Theme** | Chuẩn hóa `<pkg>-tikz-themes.code.tex` trên cả 9 gói với `sgk-vietnam`, `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, `class-sync` + alias tương thích cũ. | Cả 9 gói đều hỗ trợ `\<Pfx>Theme` (local), `\<Pfx>Theme*` (global) và `\<Pfx>DefineTheme{m}[O{}]{m}`. |
| **T3 — Kích hoạt Cầu nối `.cls` (`class-sync`)** | Nối Layer 1 Semantic Tokens (`tcCanvas`..`tcGrid`, `\tcClassBWMode`, `\tcClassLineWidth`, `\tcClassLabelFont`) và đồng bộ `\CalcTkzTabTheme` theo `\CalcTheme`. | Tạo 1 test `.cls` mẫu dùng chung 9 gói, đổi bảng màu `.cls` thấy cả 9 gói đổi theo. |
| **T4 — Chuẩn hóa Khóa `kebab-case` & Tài liệu API** | Chuyển khóa `snake_case`/khoảng trắng sang `kebab-case` (giữ alias cũ), cập nhật `api/*-user-api.md`, `api/*-developer-api.md` và `CHANGELOG.md`. | `python gate/check.py` → `EXIT=0` trên cả 9/9 gói. |
