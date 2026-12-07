# `fastgraph` (`GraphCompute`) — Tài liệu API Người dùng (`User API`)

> **Gói:** `fastgraph` (`GraphCompute`) · **Phiên bản:** `v2.0.0` · **Cập nhật:** `2026-12-02`  
> **Phạm vi:** `54` lệnh công khai (`src/` + `drivers/`) · Kiểm thử 3 engine (`pdflatex`, `xelatex`, `lualatex`) · **Tài liệu phát triển:** [fastgraph-developer-api.md](./fastgraph-developer-api.md)

## Mục lục

1. [Tổng quan, Cài đặt & Cách nạp gói](#sec-1-overview)
2. [Bảng Tra cứu Nhanh (Master Quick-Reference Index)](#sec-2-index)
3. [Quy ước Cú pháp & Hệ thống Khóa `l3keys`](#sec-3-syntax-keys)
4. [Đặc tả Chi tiết Theo Nhóm Lệnh & Ví dụ (MWE)](#sec-4-commands)
5. [Hợp đồng Truy xuất Dữ liệu (`Val` · `Print` · `Get`)](#sec-5-access)
6. [Tầng Trình bày, Khảo thí & Đồ họa (`drivers/`)](#sec-6-drivers)
7. [Danh mục Mã Chẩn đoán (`l3msg`)](#sec-7-diagnostics)
8. [Bẫy Thường gặp, Giới hạn & Tương thích](#sec-8-pitfalls)

---
<a id="sec-1-overview"></a>
## 1. Tổng quan & Kiến trúc Nạp gói (Package Overview & Loading Architecture)

### 1.1. Định danh gói, Engine hỗ trợ & Phụ thuộc

`fastgraph` là hệ thống tính toán lý thuyết đồ thị, tổ hợp, hình học rời rạc và trình bày sư phạm/trắc nghiệm hoàn toàn bằng thuần `expl3` (không dùng backend Lua hay tệp `.lua` runtime; không yêu cầu `--shell-escape`). Việc tách rời hoàn toàn lõi tính toán (`src/`) khỏi lớp trình bày (`drivers/`) cho phép chạy tính toán chính xác bằng số học `BigInt`/`BigRat` và xuất bảng, đề thi THPT 2025+ hoặc hình vẽ TikZ đồng nhất trên mọi engine LaTeX hiện đại.

| Thuộc tính kỹ thuật | Thông số chính thức xác minh từ mã nguồn |
| :--- | :--- |
| **Gói tổng hợp (L6 entry-point)** | `fastgraph` (`src/fastgraph.sty`, `2026-11-22`, `2.0.0`) |
| **Engine được hỗ trợ & kiểm định** | `pdflatex` (kèm `\usepackage[T5]{fontenc}` nếu dùng tiếng Việt T5), `xelatex` (khuyến nghị `fontspec` cho Unicode), `lualatex` (khuyến nghị `fontspec` cho Unicode) |
| **Backend Lua / phụ thuộc ngoài** | Không có (`lua/` không tồn tại; pure TeX/`expl3` 100%) |
| **Phụ thuộc bắt buộc khi nạp `\usepackage{fastgraph}`** | `expl3`, `xparse`, `amsmath`, `tikz` (nạp bên trong `fastgraph-tikz-driver.sty` kèm `\usetikzlibrary{arrows.meta,calc}`), `xcolor` (được `tikz` kéo theo tự động; dùng bởi `\definecolor` trong `fastgraph-tikz-themes.code.tex`) |
| **Phụ thuộc mềm / Tùy chọn ngữ cảnh** | `iftex` (nhận diện `\ifPDFTeX`), `fontspec` (Unicode XeLaTeX/LuaLaTeX), `beamer` (tính năng overlay `\only<...>` trong `step=beamer`; tự động fallback an toàn về chế độ thường khi biên dịch với lớp `article`) |
| **Tùy chọn gói trong `\usepackage[...]{fastgraph}`** | **Không có** (`fastgraph` không đăng ký preamble package option; cấu hình phạm vi tài liệu/nhóm thực hiện qua `\GraphTikzSet`, `\GraphTikzDefineStyle`, và `l3keys` trên từng lệnh) |

### 1.2. Kiến trúc Phân tầng DAG 7 lớp (`L0`–`L6`) & Quy tắc Nạp độc lập

Toàn bộ mã nguồn gồm **27 tệp** chia làm **23 module lõi trong `src/` (`L0`–`L6`)** và **4 tệp driver trong `drivers/` (`L6`)**, tuân thủ đồ thị phụ thuộc không chu trình (DAG) nghiêm ngặt: mọi module tại tầng $L_k$ chỉ được phép `\RequirePackage` các module thuộc $L_j$ ($j < k$) hoặc danh sách phụ thuộc cùng tầng được cấp phép. Toàn bộ `src/` tuyệt đối thuần ASCII, không chứa lệnh TikZ, lệnh tô màu (`xcolor`/`color`/`tcolorbox`) hay đơn vị vật lý TeX (`pt`, `mm`, `bp`, `in`, `em`, `ex`).

| Tầng | Tệp nguồn | Định danh gói (`\ProvidesExplPackage`) | Phiên bản / Ngày | Phụ thuộc trực tiếp (`\RequirePackage` / `\input`) |
| :---: | :--- | :--- | :---: | :--- |
| `L0` | `src/fastgraph-kernel.sty` | `fastgraph-kernel` | `2.0.0` (`2026-11-20`) | `expl3` |
| `L1` | `src/fastgraph-parser.sty` | `fastgraph-parser` | `2.0.0` (`2026-11-20`) | `expl3`, `xparse`, `fastgraph-kernel` |
| `L2` | `src/fastgraph-store.sty` | `fastgraph-store` | `2.0.0` (`2026-11-20`) | `expl3`, `fastgraph-kernel`, `fastgraph-parser` |
| `L3` | `src/fastgraph-services.sty` | `fastgraph-services` | `2.0.0` (`2026-11-20`) | `expl3`, `fastgraph-kernel`, `fastgraph-parser`, `fastgraph-store` |
| `L3` | `src/fastgraph-core.sty` | `fastgraph-core` | `2.0.0` (`2026-11-20`) | `expl3`, `xparse`, `fastgraph-kernel`, `fastgraph-parser`, `fastgraph-store`, `fastgraph-services` |
| `L3` | `src/fastgraph-tree.sty` | `fastgraph-tree` | `2.0.0` (`2026-11-20`) | `expl3`, `xparse`, `fastgraph-kernel`, `fastgraph-parser`, `fastgraph-store`, `fastgraph-services`, `fastgraph-core` |
| `L4` | `src/fastgraph-analyze.sty` | `fastgraph-analyze` | `2.0.0` (`2026-11-20`) | `expl3`, `xparse`, `fastgraph-kernel`, `fastgraph-parser`, `fastgraph-store`, `fastgraph-services`, `fastgraph-core`, `fastgraph-tree` |
| `L4` | `src/fastgraph-algebra.sty` | `fastgraph-algebra` | `2.0.0` (`2026-11-20`) | `expl3`, `xparse`, `fastgraph-kernel`, `fastgraph-parser`, `fastgraph-store`, `fastgraph-services`, `fastgraph-core`, `fastgraph-analyze` |
| `L4` | `src/fastgraph-algo-basic.sty` | `fastgraph-algo-basic` | `2.0.0` (`2026-11-20`) | `expl3`, `xparse`, `fastgraph-kernel`, `fastgraph-parser`, `fastgraph-store`, `fastgraph-services`, `fastgraph-core` |
| `L4` | `src/fastgraph-algo-path.sty` | `fastgraph-algo-path` | `2.0.0` (`2026-11-20`) | `expl3`, `xparse`, `fastgraph-kernel`, `fastgraph-parser`, `fastgraph-store`, `fastgraph-services`, `fastgraph-core` |
| `L4` | `src/fastgraph-algo-euler.sty` | `fastgraph-algo-euler` | `2.0.0` (`2026-11-20`) | `expl3`, `xparse`, `fastgraph-kernel`, `fastgraph-parser`, `fastgraph-store`, `fastgraph-services`, `fastgraph-core`, `fastgraph-analyze`, `fastgraph-algo-path` |
| `L4` | `src/fastgraph-algo-hamilton.sty` | `fastgraph-algo-hamilton` | `2.0.0` (`2026-11-20`) | `expl3`, `xparse`, `fastgraph-kernel`, `fastgraph-parser`, `fastgraph-store`, `fastgraph-services`, `fastgraph-core`, `fastgraph-analyze` |
| `L4` | `src/fastgraph-algo-mst.sty` | `fastgraph-algo-mst` | `2.0.0` (`2026-11-20`) | `expl3`, `xparse`, `fastgraph-kernel`, `fastgraph-parser`, `fastgraph-store`, `fastgraph-services`, `fastgraph-core`, `fastgraph-analyze` |
| `L4` | `src/fastgraph-algo-matching.sty` | `fastgraph-algo-matching` | `2.0.0` (`2026-11-20`) | `expl3`, `xparse`, `fastgraph-kernel`, `fastgraph-parser`, `fastgraph-store`, `fastgraph-services`, `fastgraph-core`, `fastgraph-analyze` |
| `L4` | `src/fastgraph-algo-flow.sty` | `fastgraph-algo-flow` | `2.0.0` (`2026-11-20`) | `expl3`, `xparse`, `fastgraph-kernel`, `fastgraph-parser`, `fastgraph-store`, `fastgraph-services`, `fastgraph-core` |
| `L4` | `src/fastgraph-algo-coloring.sty` | `fastgraph-algo-coloring` | `2.0.0` (`2026-11-20`) | `expl3`, `xparse`, `fastgraph-kernel`, `fastgraph-parser`, `fastgraph-store`, `fastgraph-services`, `fastgraph-core`, `fastgraph-analyze` |
| `L4` | `src/fastgraph-algo-extremal.sty` | `fastgraph-algo-extremal` | `2.0.0` (`2026-11-20`) | `expl3`, `xparse`, `fastgraph-kernel`, `fastgraph-parser`, `fastgraph-store`, `fastgraph-services`, `fastgraph-core`, `fastgraph-analyze` |
| `L4` | `src/fastgraph-algo-tournament.sty` | `fastgraph-algo-tournament` | `2.0.0` (`2026-11-20`) | `expl3`, `xparse`, `fastgraph-kernel`, `fastgraph-parser`, `fastgraph-store`, `fastgraph-services`, `fastgraph-core`, `fastgraph-analyze` |
| `L4` | `src/fastgraph-geo.sty` | `fastgraph-geo` | `2.0.0` (`2026-11-20`) | `expl3`, `xparse`, `fastgraph-kernel`, `fastgraph-parser`, `fastgraph-store`, `fastgraph-services`, `fastgraph-core` |
| `L4` | `src/fastgraph-grid.sty` | `fastgraph-grid` | `2.0.0` (`2026-11-20`) | `expl3`, `xparse`, `fastgraph-kernel`, `fastgraph-parser`, `fastgraph-store`, `fastgraph-services`, `fastgraph-core`, `fastgraph-algo-matching` |
| `L4` | `src/fastgraph-lattice.sty` | `fastgraph-lattice` | `2.0.0` (`2026-11-20`) | `expl3`, `xparse`, `fastgraph-kernel`, `fastgraph-parser`, `fastgraph-store`, `fastgraph-services`, `fastgraph-core` |
| `L5` | `src/fastgraph-access.sty` | `fastgraph-access` | `2.0.0` (`2026-11-20`) | `expl3`, `xparse`, `amsmath`, `fastgraph-kernel`, `fastgraph-parser`, `fastgraph-store`, `fastgraph-services`, `fastgraph-core`, `fastgraph-tree`, `fastgraph-analyze`, `fastgraph-algebra` |
| `L6` | `drivers/fastgraph-table-driver.sty` | `fastgraph-table-driver` | `2.0.0` (`2026-11-20`) | `expl3`, `xparse`, `amsmath`, `fastgraph-access` |
| `L6` | `drivers/fastgraph-exam.sty` | `fastgraph-exam` | `2.0.0` (`2026-11-20`) | `expl3`, `xparse`, `amsmath`, `fastgraph-access` |
| `L6` | `drivers/fastgraph-tikz-driver.sty` | `fastgraph-tikz-driver` | `2.0.0` (`2026-11-22`) | `expl3`, `xparse`, `amsmath`, `tikz` (`arrows.meta,calc`), `fastgraph-access`; `\input{fastgraph-tikz-themes.code.tex}` |
| `L6` | `drivers/fastgraph-tikz-themes.code.tex` | Module phụ trợ (nạp bởi `fastgraph-tikz-driver`) | `—` | Đọc bằng `\input` sau `tikz` trong `fastgraph-tikz-driver.sty` |
| `L6` | `src/fastgraph.sty` | `fastgraph` | `2.0.0` (`2026-11-22`) | Nạp hợp nhất toàn bộ 22 gói `L0`–`L5` và 3 driver `L6` (`fastgraph-table-driver`, `fastgraph-exam`, `fastgraph-tikz-driver`) |

> [!TIP]
> **Ràng buộc thứ tự nạp:** Người dùng thông thường chỉ cần `\usepackage{fastgraph}`. Khi biên dịch nhẹ không cần đồ họa TikZ, có thể nạp lẻ các gói thuật toán `L4` mong muốn kèm `fastgraph-table-driver` và/hoặc `fastgraph-exam` (chúng tự kéo `L0`–`L3` và `fastgraph-access`). Lưu ý: không gọi `\GraphDraw` / `\GraphPrintTraceTable` trên kết quả của một module thuật toán `L4` nếu module `L4` đó chưa được nạp.

### 1.3. Mẫu Preamble Chuẩn

**Mẫu 1 — Toàn gói (`LuaLaTeX` / `XeLaTeX` khuyến nghị cho tiếng Việt Unicode):**
```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastgraph}
\begin{document}
  ...
\end{document}
```

**Mẫu 2 — Tương thích đa engine (`pdflatex` + `xelatex` + `lualatex`):**
```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{fastgraph}
```

**Mẫu 3 — Nạp tối giản không TikZ (chỉ tính toán + bảng + câu hỏi THPT):**
```latex
\documentclass{article}
\usepackage{fastgraph-core}
\usepackage{fastgraph-algo-path}
\usepackage{fastgraph-table-driver}
\usepackage{fastgraph-exam}
```

### 1.4. Kiến trúc API Kép (Dual-Layer), Cơ chế Dual-Entry & Mô hình Payload

1. **Lớp hướng người dùng (`LaTeX2e` CamelCase `\Graph*`):** Gồm **43 lệnh**, phân thành hai nhóm cú pháp:
   - **32 lệnh Dual-Entry (`{ m O{} }`)** phân phối qua `\fastgraph_dispatch_target_keys:nnnN`: hỗ trợ đồng thời cú pháp vị trí `\GraphCmd{<id>}[<keys>]` và cú pháp hoàn toàn key-value `\GraphCmd{<id>}[<keys>]` (hoặc `\GraphCmd{<id>}` khi không cần tùy chọn). Riêng `\GraphPrintDegreeTable`, `\GraphPrintMatrix`, `\GraphPrintTraceTable`, `\GraphExplainEuler`, `\GraphPrintProofBox`, `\GraphBuildTrueFalse`, `\GraphPrintTrueFalseItems`, `\GraphFormatShortAnswer` cũng dùng `g o`; trong đó `\GraphPrint` / `\GraphVal` / `\GraphGet` / `\GraphFormatShortAnswer` chấp nhận đường dẫn chấm `<id>.<prop>` ở đối số mục tiêu.
   - **11 lệnh vị trí / cấu hình chuyên biệt:** `\GraphVal` (`#1` thuần mở rộng), `\GraphTikzSet` (`O{}`), và 9 lệnh vẽ TikZ (`m O{}`: bắt buộc truyền `<id>` trong `{...}`, tùy chọn `[...]` đi sau).
2. **Lớp lập trình `expl3` (`\fastgraph_*`):** Gồm **109 hàm/biến cố định danh công khai** (113 định nghĩa tính cả 2 macro capture guarded trùng lặp ở 3 driver) theo quy ước chữ thường gạch dưới: số học `BigInt`/`BigRat`, cấu trúc dữ liệu `Heap`/`DSU`/`PRNG`, quản lý giao dịch `Store`, bộ phân tích `Parser`, và các entrypoint `*_run:nn` đứng sau mỗi lệnh CamelCase.
3. **Mô hình dữ liệu Payload `schema_version = 2`:**
   - Mọi đối tượng (`graph`, kết quả thuật toán, hình học, lưới, cây Prüfer, bộ câu hỏi Đúng/Sai) được lưu trong `prop` toàn cục riêng biệt `\g__fastgraph_obj_<id>_prop` kèm thông tin `schema_version = 2`, `kind`, `internal_uid` (chuỗi số đếm duy nhất) và đăng ký trong `\g__fastgraph_registry_prop`.
   - **Bất biến & Giao dịch An toàn (Fail-Before-Commit):** Đối tượng đã commit không thể bị ghi đè (`duplicate-id`). Mọi quá trình dựng mới hoặc chạy thuật toán đều ghi vào bộ đệm tạm (`scratch prop`); nếu phát sinh bất kỳ lỗi xác thực hay vượt giới hạn, `\fastgraph_store_abort_scratch:` hủy giao dịch để không để lại đối tượng lỗi trong registry.
   - **Kiểm tra đồng bộ đồ thị (`UID Stale Guard`):** Các đối tượng kết quả lưu cả `graph_id` và `graph_uid`; `\fastgraph_store_verify_result_graph:nnN` bảo đảm kết quả khớp đúng đồ thị nguồn.
   - **Lazy Cache & Auto-Warming:** `fastgraph-core` chỉ tính ngay bậc đỉnh (`_lazy_degrees = true`). 8 nhóm phân tích tốn chi phí hơn (`connectivity`, `matrices`, `bipartite`, `tree`, `cuts`, `planar`, `kirchhoff`, `prufer`) chỉ được tính khi người dùng gọi `\GraphAnalyze{G}[fields=...]` hoặc truy vấn qua `\GraphPrint` / `\GraphGet` (hoặc được driver tự kích hoạt). Riêng `\GraphVal` là macro **thuần mở rộng** ($O(1)$) nên **không** kích hoạt Lazy Cache.

---

> **Cơ chế nạp L1 (`design-015`):** Mặc định `\usepackage{fastgraph}` chỉ nạp lõi tính toán (`nodraw`, không nạp TikZ). Bật driver vẽ nhanh qua `\usepackage[draw]{fastgraph}` hoặc `\usepackage[all]{fastgraph}` (hỗ trợ `[table]`, `[nodraw]`).

<a id="sec-2-index"></a>

### Quy chuẩn Cú pháp Lệnh (`design-016`)

- **Cú pháp đơn thức chuẩn (`{id}[keys]`):** `\Graph<Cmd>{<id>}[<key>=<val>, ...]` (chữ ký `{ m O{} }`; không lặp `id=` trong `[...]`).
- **Truy xuất giá trị & biến:** `\GraphVal{<id>.<prop>}` (expandable), `\GraphGet{<id>.<prop>}[into=\macro]`, `\GraphPrint{<id>.<prop>}[<opts>]`.
- **Quy ước khóa:** Toàn bộ khóa công khai dùng `kebab-case` (chữ thường, nối bằng dấu `-`).

## 2. Bảng Tra cứu Nhanh Toàn bộ API (Master Quick-Reference Index)

### Bảng 2.1 — Toàn bộ 43 Lệnh LaTeX2e Hướng Người Dùng

| STT | Lệnh LaTeX2e | Phân nhóm | Cú pháp (`ltcmd` / TeX) | Mục đích một dòng |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `\GraphNew` | Lõi / Khởi tạo | `{ m O{} }` | Tạo đối tượng đồ thị (`graph`) từ đỉnh/cạnh, ma trận, hoặc 11 preset kèm auto-layout 8 chế độ. |
| 2 | `\GraphTransform` | Lõi / Biến đổi | `{ m O{} }` | Sinh đồ thị bất biến mới qua phép biến đổi (`complement`, `induced`, `remove-*`, `subdivide`, `contract`, `closure`, `dual`). |
| 3 | `\GraphFromPrufer` | Lõi / Cây | `{ m O{} }` | Giải mã Mã Prüfer độ dài $n-2$ thành cây nhãn $n$ đỉnh và tạo đối tượng đồ thị + ánh xạ `prufer`. |
| 4 | `\GraphAnalyze` | Phân tích đồ thị | `{ m O{} }` | Tính trước và nạp bộ nhớ đệm các nhóm chỉ số phân tích cấu trúc đồ thị (`connectivity`, `planar`, `kirchhoff`, ...). |
| 5 | `\GraphAlgebra` | Đại số đồ thị | `{ m O{} }` | Tính lũy thừa ma trận kề $A^k$, vết đếm hình vuông $C_4$, số tam giác, phổ $\lambda_{\max}/\lambda_{\min}$ và Định lý Tình bạn. |
| 6 | `\GraphVal` | Truy vấn nhanh | `#1` (thuần mở rộng) | Đọc thô tức thời giá trị trường `<id>.<prop>` (hoặc `[id=<id>, prop=<p>]`) có thể mở rộng trong phép gán/toán. |
| 7 | `\GraphPrint` | Truy vấn & Định dạng | `{ m O{} }` | Truy xuất `<id>.<prop>` kèm tự động làm ấm Lazy Cache và định dạng xuất (`auto`, `path`, `list`, `matrix`, `bool`). |
| 8 | `\GraphGet` | Truy vấn vào biến | `{ m O{} }` | Lưu giá trị thô của `<id>.<prop>` (có auto-warm Lazy Cache) vào macro người dùng qua `into=\myvar`. |
| 9 | `\GraphTraverse` | Thuật toán cơ bản | `{ m O{} }` | Duyệt đồ thị theo BFS hoặc DFS trên thành phần liên thông hoặc toàn đồ thị, xuất cây duyệt và thứ tự thăm. |
| 10 | `\GraphDijkstra` | Đường đi ngắn nhất | `{ m O{} }` | Tìm đường đi ngắn nhất từ một đỉnh nguồn bằng Dijkstra (yêu cầu trọng số không âm) kèm vết từng bước. |
| 11 | `\GraphFloydWarshall` | Đường đi mọi cặp | `{ m O{} }` | Tìm khoảng cách mọi cặp đỉnh, phát hiện chu trình âm, tính đường kính/bán kính/tâm đồ thị. |
| 12 | `\GraphEuler` | Đường đi Euler / Postman | `{ m O{} }` | Tìm chu trình/đường đi Euler (Fleury/Hierholzer) và giải bài toán Người đưa thư Trung Hoa. |
| 13 | `\GraphHamilton` | Hamilton / TSP | `{ m O{} }` | Kiểm tra điều kiện Dirac/Ore và tìm chu trình/đường đi Hamilton, đường đi dài nhất hoặc TSP tối ưu. |
| 14 | `\GraphMST` | Cây khung nhỏ nhất | `{ m O{} }` | Tìm cây/rừng khung nhỏ nhất (Kruskal DSU / Prim Heap) theo chế độ `min` hoặc `max` kèm nhật ký bước. |
| 15 | `\GraphMatching` | Cặp ghép & Hall | `{ m O{} }` | Tìm cặp ghép cực đại đồ thị hai phía (Kuhn/Hopcroft–Karp), phủ đỉnh tối thiểu (König) và tập chứng nhân Hall. |
| 16 | `\GraphFlow` | Luồng cực đại / Menger | `{ m O{} }` | Tìm luồng cực đại Edmonds–Karp, lát cắt cực tiểu $S$-$T$ và phân rã đường đi rời nhau (Menger). |
| 17 | `\GraphColoring` | Tô màu & Ramsey | `{ m O{} }` | Giải tô màu đỉnh (`greedy`, `dsatur`, `exact`), tô 5-màu phẳng (Kempe) và tìm clique đơn sắc Ramsey. |
| 18 | `\GraphExtremal` | Cực trị đồ thị | `{ m O{} }` | Tìm clique lớn nhất $\omega(G)$, tập độc lập $\alpha(G)$, kiểm tra đồ thị con cấm (Turán/Zarankiewicz), Max-Cut. |
| 19 | `\GraphTournament` | Giải đấu | `{ m O{} }` | Kiểm định điều kiện Landau giải đấu, tìm đường Rédei, chu trình Camion, tập đỉnh King và số bộ ba nghịch lý. |
| 20 | `\GraphFromPoints` | Hình học rời rạc | `{ m O{} }` | Dựng đồ thị từ tập điểm mặt phẳng theo chế độ `diameter`, `unit-distance`, `convex-hull` hoặc `triangulation`. |
| 21 | `\GraphConvexHull` | Hình học tính toán | `{ m O{} }` | Tính bao lồi (Graham/Jarvis), Rotating Calipers (đường kính & cặp antipodal), vòng tròn Jung, Lune và Reuleaux. |
| 22 | `\GraphLatticePolygon` | Đa giác nguyên $\mathbb{Z}^2$ | `{ m O{} }` | Đếm điểm nguyên trong $I$ và trên biên $B$ (Định lý Pick), đa thức Ehrhart và kiểm tra Định lý Minkowski. |
| 23 | `\GraphFarey` | Số học Farey / Frobenius | `{ m O{} }` | Sinh dãy Farey $F_n$, dựng cây phân số Stern–Brocot hoặc giải bài toán đồng xu Frobenius $g(a,b)$. |
| 24 | `\GraphGridTile` | Lát gạch bàn cờ | `{ m O{} }` | Phân tích khả năng lát thanh $1\times k$ hoặc `L-tromino` bằng bất biến Caro/chéo/căn đơn vị phức và tìm phép lát cụ thể. |
| 25 | `\GraphPrintDegreeTable` | Driver Bảng / SGK | `{ m O{} }` | Xuất bảng liệt kê bậc đỉnh (bậc tổng hoặc bậc vào/ra) theo chiều ngang hoặc dọc kèm tổng kiểm tra Bắt tay. |
| 26 | `\GraphPrintMatrix` | Driver Bảng / SGK | `{ m O{} }` | Xuất ma trận kề, trọng số, liên thuộc, khoảng cách Floyd–Warshall hoặc $A^k$ dạng `amsmath` (`pmatrix`/`bmatrix`). |
| 27 | `\GraphPrintTraceTable` | Driver Bảng / SGK | `{ m O{} }` | Xuất bảng vết từng bước thuật toán (`dijkstra`, `floyd-warshall`, `mst`, `euler`, `matching`, `flow`, `traversal`, `hamilton`). |
| 28 | `\GraphExplainEuler` | Driver Bảng / SGK | `{ m O{} }` | Sinh bài giải văn xuôi sư phạm cho bài toán Euler / Người đưa thư Trung Hoa kèm chi tiết cạnh lặp. |
| 29 | `\GraphPrintProofBox` | Driver Bảng / SGK | `{ m O{} }` | Tạo hộp chứng minh toán học ngắn gọn cho bất khả thi/chứng nhân (`grid-tile`, `lattice-polygon`, `matching`, `extremal`, `graph`). |
| 30 | `\GraphBuildTrueFalse` | Driver Đề thi THPT | `{ m O{} }` | Sinh bộ 4 mệnh đề Đúng/Sai chuẩn hóa theo 4 mức độ THPT 2025+ (`B`, `H`, `VD`, `VDC`) có kiểm chứng toán học tự động. |
| 31 | `\GraphPrintTrueFalseItems` | Driver Đề thi THPT | `{ m O{} }` | In bộ câu hỏi Đúng/Sai (`mode=student` hoặc `solution`, `tabular`/`2col`/`inline`). |
| 32 | `\GraphFormatShortAnswer` | Driver Đề thi THPT | `{ m O{} }` | Chuẩn hóa và làm tròn kết quả thành chuỗi tối đa 4 ô ký tự chuẩn phiếu tô THPT 2025+ (kèm chặn tràn ô). |
| 33 | `\GraphTheme` | Driver TikZ / Theme | `{ s m }` | Chọn theme hiển thị (`\GraphTheme{<tên>}` cục bộ hoặc `\GraphTheme*{<tên>}` toàn cục). |
| 34 | `\GraphDefineTheme` | Driver TikZ / Theme | `{ m O{sgk-vietnam} m }` | Đăng ký theme tùy biến toàn cục kế thừa từ `<base>` (mặc định `sgk-vietnam`). |
| 35 | `\GraphDraw` | Driver TikZ / Vẽ | `{ m O{} }` | Vẽ trọn gói đồ thị với Smart Context, auto-scaling, tách đa cạnh/khuyên, tô sáng thuật toán, tô màu và Beamer. |
| 36 | `\GraphDrawEdges` | Driver TikZ / Lớp | `{ m O{} }` | Vẽ riêng lớp cạnh (kèm neo ẩn `fgV-*`, trọng số halo và cạnh cầu) bên trong `tikzpicture` tùy biến. |
| 37 | `\GraphDrawHighlightPath` | Driver TikZ / Lớp | `{ m O{} }` | Vẽ riêng lớp đường đi/cây/cặp ghép/luồng/clique tô sáng và đánh số Euler chồng lên lớp nền. |
| 38 | `\GraphDrawVertices` | Driver TikZ / Lớp | `{ m O{} }` | Vẽ riêng lớp nút đỉnh trên cùng kèm phân nhóm màu (`[k]` cho in B&W) và bậc đỉnh ngoài biên. |
| 39 | `\GraphDrawStep` | Driver TikZ / Bước | `{ m O{} }` | Vẽ lũy tiến từng bước (`step=k`, `a..b`, `beamer`) từ nhật ký vết thuật toán kèm nhãn `(d, prev)` hoặc tổng DSU. |
| 40 | `\GraphDrawTree` | Driver TikZ / Cây | `{ m O{} }` | Dựng cây phân tầng cân đối hai lượt cho `graph`, `traversal`, `mst` hoặc cây `farey` Stern–Brocot. |
| 41 | `\GraphDrawHull` | Driver TikZ / Hình học | `{ m O{} }` | Trực quan hóa đám mây điểm, bao lồi, đường kính $D$, thước kẹp xoay, vòng tròn Jung, Lune và Reuleaux. |
| 42 | `\GraphDrawGrid` | Driver TikZ / Lưới | `{ m O{} }` | Trực quan hóa bàn cờ lát gạch (`chessboard`, `diagonal-k`, `complex-roots`), đa giác Pick ($I,B$) hoặc chùm tia/số Farey. |
| 43 | `\GraphExportCoords` | Driver TikZ / Tiện ích | `{ m O{} }` | Xuất các tọa độ TikZ `\coordinate (<prefix><v>)` đã quy đổi khung nhìn để vẽ hình bổ sung thuần TikZ. |
| 44 | `\GraphVersion` | Nhóm 1 / Phiên bản | `{ }` (thuần mở rộng) | Trả về chuỗi phiên bản gói hiện tại (`2.0.0`). |
| 45 | `\GraphVersionDate` | Nhóm 1 / Phiên bản | `{ }` (thuần mở rộng) | Trả về ngày phát hành phiên bản gói (`2026-11-22`). |
| 46 | `\GraphRequireVersion` | Nhóm 1 / Phiên bản | `{ m }` | Kiểm tra phiên bản tối thiểu yêu cầu; báo lỗi `version-too-old` nếu gói cũ hơn. |
| 47 | `\GraphSetup` | Nhóm 1 / Cấu hình | `{ m }` | Cấu hình toàn cục/tập trung qua `l3keys` (`on-error`, `locale`, `strict`, `seed`). |
| 48 | `\GraphSetupPush` | Nhóm 1 / Cấu hình | `{ }` | Lưu snapshot cấu hình `\GraphSetup` hiện tại vào ngăn xếp. |
| 49 | `\GraphSetupPop` | Nhóm 1 / Cấu hình | `{ }` | Khôi phục cấu hình `\GraphSetup` từ đỉnh ngăn xếp. |
| 50 | `\GraphClearWorkspace` | Nhóm 1 / Phạm vi | `{ }` | Xóa toàn bộ đối tượng đã đăng ký trong workspace hiện tại và đặt lại bộ đếm UID. |
| 51 | `\GraphScopeBegin` | Nhóm 1 / Phạm vi | `{ }` | Đánh dấu mốc bắt đầu phạm vi đối tượng cục bộ. |
| 52 | `\GraphScopeEnd` | Nhóm 1 / Phạm vi | `{ }` | Thu hồi các đối tượng được tạo kể từ `\GraphScopeBegin` tương ứng. |
| 53 | `\GraphValStrict` | Truy vấn kiểm tra | `{ m }` | Đọc giá trị `<id>.<prop>` có kiểm tra tồn tại đối tượng/trường và tự động làm ấm Lazy Cache; báo thông báo theo `on-error` nếu sai. |
| 54 | `\GraphThemeStyle` | Driver TikZ / Theme | `{ m }` (thuần mở rộng) | Trả về chuỗi style TikZ đang hiệu lực cho phần tử (`vertex`, `edge`, `highlight`, `bridge`, `weight`, `canvas`, `bg`). |

---

### Bảng 2.2 — Toàn bộ 109 Hàm & Điều kiện Công khai Tầng `expl3`

*(Ghi chú: cột `Loại` ghi rõ `exp` cho hàm mở rộng được qua `\cs_new:Npn`, `prot` cho `\cs_new_protected:Npn`, và `cond` cho `\prg_new_conditional:Npnn`.)*

| Tầng | Tệp | Hàm / Điều kiện công khai | Loại | Tác dụng tóm tắt |
| :---: | :--- | :--- | :---: | :--- |
| `L0` | `fastgraph-kernel` | `\fastgraph_bigint_norm:n` | `exp` | Chuẩn hóa chuỗi BigInt (bỏ số 0 đầu, đưa `-0` về `0`). |
| `L0` | `fastgraph-kernel` | `\fastgraph_bigint_sign:n` | `exp` | Trả về dấu (`-1`, `0`, `1`) của chuỗi BigInt. |
| `L0` | `fastgraph-kernel` | `\fastgraph_bigint_abs:n` | `exp` | Trả về trị tuyệt đối của BigInt chuẩn hóa. |
| `L0` | `fastgraph-kernel` | `\fastgraph_bigint_neg:n` | `exp` | Đổi dấu BigInt chuẩn hóa. |
| `L0` | `fastgraph-kernel` | `\fastgraph_bigint_cmp:nn` | `exp` | So sánh hai BigInt có dấu (`-1`, `0`, `1`). |
| `L0` | `fastgraph-kernel` | `\fastgraph_bigint_add:nn` | `exp` | Cộng hai BigInt có dấu độ chính xác tùy ý. |
| `L0` | `fastgraph-kernel` | `\fastgraph_bigint_sub:nn` | `exp` | Trừ hai BigInt có dấu độ chính xác tùy ý. |
| `L0` | `fastgraph-kernel` | `\fastgraph_bigint_mul:nn` | `exp` | Nhân hai BigInt có dấu (fast-path 32-bit + nhân từng chữ số). |
| `L0` | `fastgraph-kernel` | `\fastgraph_bigint_udiv:nn` | `exp` | Chia lấy phần nguyên không dấu hai số tự nhiên BigInt. |
| `L0` | `fastgraph-kernel` | `\fastgraph_bigint_umod:nn` | `exp` | Chia lấy phần dư không dấu hai số tự nhiên BigInt. |
| `L0` | `fastgraph-kernel` | `\fastgraph_bigint_divmod:nnNN` | `prot` | Chia BigInt lưu thương vào `#3` (`tl`) và dư vào `#4` (`tl`). |
| `L0` | `fastgraph-kernel` | `\fastgraph_bigint_gcd:nn` | `exp` | Tính UCLN Euclid của hai BigInt. |
| `L0` | `fastgraph-kernel` | `\fastgraph_rat_norm:nn` | `exp` | Tối giản phân số $p/q$ thành `"p"`, `"p/q"` ($q>1$), hoặc `"na"` ($q=0$). |
| `L0` | `fastgraph-kernel` | `\fastgraph_rat_if_special:n` | `cond` | Kiểm tra giá trị BigRat có thuộc dạng đặc biệt (`na`, `inf`, `-inf`). |
| `L0` | `fastgraph-kernel` | `\fastgraph_rat_add:nn` | `exp` | Cộng hai số hữu tỉ chính xác BigRat (hỗ trợ `inf`, `-inf`, `na`). |
| `L0` | `fastgraph-kernel` | `\fastgraph_rat_neg:n` | `exp` | Đổi dấu một BigRat. |
| `L0` | `fastgraph-kernel` | `\fastgraph_rat_sub:nn` | `exp` | Trừ hai BigRat. |
| `L0` | `fastgraph-kernel` | `\fastgraph_rat_abs:n` | `exp` | Trị tuyệt đối của BigRat. |
| `L0` | `fastgraph-kernel` | `\fastgraph_rat_mul:nn` | `exp` | Nhân hai BigRat. |
| `L0` | `fastgraph-kernel` | `\fastgraph_rat_div:nn` | `exp` | Chia hai BigRat (chia cho `0` trả về `"na"`). |
| `L0` | `fastgraph-kernel` | `\fastgraph_rat_cmp:nn` | `exp` | So sánh hai BigRat (`-1`, `0`, `1`; trả `-2` nếu có `"na"`). |
| `L0` | `fastgraph-kernel` | `\fastgraph_rat_to_fp:n` | `exp` | Đổi BigRat sang biểu thức dấu phẩy động tương thích `l3fp`. |
| `L0` | `fastgraph-kernel` | `\fastgraph_rat_parse:nN` | `prot` | Phân tích chuỗi số nguyên, phân số, thập phân hữu hạn (`.` hoặc `,`), `inf`/`-inf`/`na` -> BigRat hoặc `"INVALID"`. |
| `L0` | `fastgraph-kernel` | `\fastgraph_linalg_det_rat:nN` | `prot` | Tính định thức ma trận vuông phần tử BigRat bằng khử Gauss chính xác -> `tl` `#2`. |
| `L0` | `fastgraph-kernel` | `\fastgraph_cyclotomic_reduce:nnNN` | `prot` | Rút gọn đa thức mô-đun $1+\omega+\dots+\omega^{k-1}$, lưu phần dư vào `#3` và kết quả chia hết vào bool `#4`. |
| `L0` | `fastgraph-kernel` | `\fastgraph_heap_clear:` | `prot` | Làm rỗng hàng đợi ưu tiên nhị phân min-heap dùng chung. |
| `L0` | `fastgraph-kernel` | `\fastgraph_heap_if_empty:` | `cond` | Kiểm tra min-heap có đang rỗng hay không (`p`, `T`, `F`, `TF`). |
| `L0` | `fastgraph-kernel` | `\fastgraph_heap_push:nnn` | `prot` | Đẩy cặp `(khóa BigRat #1, độ ưu tiên phụ #2, giá trị #3)` vào min-heap. |
| `L0` | `fastgraph-kernel` | `\fastgraph_heap_pop:NNN` | `prot` | Lấy phần tử nhỏ nhất ra khỏi min-heap vào 3 biến `tl` (`#1`, `#2`, `#3`). |
| `L0` | `fastgraph-kernel` | `\fastgraph_dsu_init:n` | `prot` | Khởi tạo Disjoint Set Union cho `1..#1` phần tử. |
| `L0` | `fastgraph-kernel` | `\fastgraph_dsu_find:nN` | `prot` | Tìm đại diện tập hợp (có nén đường) cho nút `#1` vào `int` `#2`. |
| `L0` | `fastgraph-kernel` | `\fastgraph_dsu_union:nnN` | `prot` | Hợp nhất hai tập chứa `#1` và `#2`; gán bool `#3` thành `true` nếu khác thành phần. |
| `L0` | `fastgraph-kernel` | `\fastgraph_dsu_format_sets:NN` | `prot` | Định dạng các thành phần DSU hiện tại thành chuỗi `{A,D}, {B,C}` từ `seq` đỉnh `#1` vào `tl` `#2`. |
| `L0` | `fastgraph-kernel` | `\fastgraph_prng_seed:n` | `prot` | Khởi tạo hạt giống PRNG tất định Xorshift/LCG từ số nguyên `#1`. |
| `L0` | `fastgraph-kernel` | `\fastgraph_prng_next_int:nnN` | `prot` | Sinh số nguyên giả ngẫu nhiên tiếp theo trong `[#1, #2]` vào `int` `#3`. |
| `L1` | `fastgraph-parser` | `\fastgraph_parser_validate_id:nN` | `prot` | Kiểm tra định danh hợp lệ `[A-Za-z][A-Za-z0-9_-]*` và không thuộc 8 từ khóa cấm. |
| `L1` | `fastgraph-parser` | `\fastgraph_parser_extract_id_key:nNN` | `prot` | Tách khóa `id=...` khỏi danh sách key-value `#1` -> `id` `#2` và phần còn lại `#3`. |
| `L1` | `fastgraph-parser` | `\fastgraph_dispatch_target_keys:nnnN` | `prot` | Bộ điều phối Dual-Entry chuẩn (`\Cmd{id}[keys]`) gọi hàm `#4:nn`. |
| `L1` | `fastgraph-parser` | `\fastgraph_parser_parse_vertices:nNN` | `prot` | Phân tích `vertices={A/(x,y), B, ...}` ghi vào `prop` `#2` kèm cờ thành công `#3`. |
| `L1` | `fastgraph-parser` | `\fastgraph_parser_parse_edges:nnNN` | `prot` | Phân tích `edges={A--B/w, u->v/w/c:red, ...}` theo siêu dữ liệu `{id}{dir}{multi}` vào `prop` `#3`. |
| `L1` | `fastgraph-parser` | `\fastgraph_parser_parse_matrix:nnnNN` | `prot` | Phân tích ma trận kề (`#2=adj`) hoặc trọng số (`#2=weight`) thành tập cạnh trong `prop` `#4`. |
| `L1` | `fastgraph-parser` | `\fastgraph_parser_parse_points:nNN` | `prot` | Phân tích tập điểm có tọa độ bắt buộc `A/(x,y)` (báo lỗi nếu thiếu tọa độ). |
| `L1` | `fastgraph-parser` | `\fastgraph_parser_parse_labels:nNN` | `prot` | Phân tích `labels={v=$...$, ...}` ghi đè trường `label.<v>` trong `prop` `#2`. |
| `L1` | `fastgraph-parser` | `\fastgraph_parser_parse_preset_spec:nNNN` | `prot` | Tách chuỗi preset (`complete:5`, `grid:2x3`, `bipartite:3,4`) thành tên `#2`, tham số `#3`, `#4`. |
| `L2` | `fastgraph-store` | `\fastgraph_store_get_scratch_handle:N` | `prot` | Trả về tên biến `prop` bộ đệm tạm `\l__fastgraph_scratch_prop` cho parser/service điền trực tiếp. |
| `L2` | `fastgraph-store` | `\fastgraph_store_if_exists:n` | `cond` | Kiểm tra đối tượng `#1` đã được commit trong registry hay chưa (`p`, `T`, `F`, `TF`). |
| `L2` | `fastgraph-store` | `\fastgraph_store_get_kind:n` | `exp` | Trả về `kind` của đối tượng `#1` (hoặc `na` nếu chưa tồn tại). |
| `L2` | `fastgraph-store` | `\fastgraph_store_begin_scratch:nN` | `prot` | Mở giao dịch mới cho ID `#1`: kiểm tra hợp lệ & chưa trùng, trả bool `#2`. |
| `L2` | `fastgraph-store` | `\fastgraph_store_scratch_put:nn` | `prot` | Ghi cặp khóa `#1 = #2` (expand `e`) vào `prop` tạm hiện hành. |
| `L2` | `fastgraph-store` | `\fastgraph_store_scratch_get:nN` | `prot` | Đọc khóa `#1` từ `prop` tạm vào `tl` `#2` (trả `na` nếu thiếu). |
| `L2` | `fastgraph-store` | `\fastgraph_store_abort_scratch:` | `prot` | Hủy bỏ giao dịch tạm và xóa sạch `\l__fastgraph_scratch_prop`. |
| `L2` | `fastgraph-store` | `\fastgraph_store_commit:nn` | `prot` | Chốt đối tượng `#1` với `kind=#2`, sinh `internal_uid`, đặt `schema_version=2`, lưu toàn cục. |
| `L2` | `fastgraph-store` | `\fastgraph_store_get_raw_expandable:nn` | `exp` | Đọc $O(1)$ thuần mở rộng khóa `#2` của đối tượng `#1` (hoặc `na`). |
| `L2` | `fastgraph-store` | `\fastgraph_store_get_prop:nnN` | `prot` | Đọc khóa `#2` từ đối tượng đã commit `#1` vào `tl` `#3` (mặc định `na`). |
| `L2` | `fastgraph-store` | `\fastgraph_store_put_committed:nnn` | `prot` | Ghi bổ sung/cập nhật khóa `#2 = #3` trên đối tượng `#1` (chỉ dùng cho Lazy Cache). |
| `L2` | `fastgraph-store` | `\fastgraph_store_verify_result_graph:nnN` | `prot` | Kiểm tra kết quả `#1` có đúng `graph_id` và `internal_uid` của đồ thị `#2` hay không (`bool` `#3`). |
| `L2` | `fastgraph-store` | `\fastgraph_store_delete:n` | `prot` | Xóa đối tượng `#1` khỏi registry và dọn `prop` toàn cục của nó. |
| `L3` | `fastgraph-services` | `\fastgraph_services_compute_degrees:N` | `prot` | Tính ngay bậc từng đỉnh, min/max/avg bậc, tổng bậc, `handshake_ok`, `odd_vertices` trên `prop` `#1`. |
| `L3` | `fastgraph-services` | `\fastgraph_services_apply_layout:nnnnN` | `prot` | Áp dụng bố cục (`#1=mode`, `#2=radius`, `#3=spacing`, `#4=seed`) cho mọi đỉnh chưa ghim trên `prop` `#5`. |
| `L3` | `fastgraph-services` | `\fastgraph_services_trace_init:nN` | `prot` | Khởi tạo siêu dữ liệu vết (`trace_enabled=#1`, `trace_count=0`) trên `prop` `#2`. |
| `L3` | `fastgraph-services` | `\fastgraph_services_trace_add:NnnN` | `prot` | Thêm bản ghi bước sự kiện `#2` kèm key-value `#3` vào `prop` `#1`, trả chỉ số bước vào `int` `#4`. |
| `L3` | `fastgraph-core` | `\fastgraph_graph_new:nn` | `prot` | Xử lý lõi tạo đồ thị cho `\GraphNew`. |
| `L3` | `fastgraph-core` | `\fastgraph_graph_transform:nn` | `prot` | Xử lý lõi biến đổi đồ thị bất biến cho `\GraphTransform`. |
| `L3` | `fastgraph-tree` | `\fastgraph_tree_from_prufer:nn` | `prot` | Xử lý lõi dựng cây từ Mã Prüfer cho `\GraphFromPrufer`. |
| `L3` | `fastgraph-tree` | `\fastgraph_tree_encode_prufer:nN` | `prot` | Mã hóa cây có nhãn `#1` sang chuỗi Mã Prüfer chuẩn vào `tl` `#2`. |
| `L4` | `fastgraph-analyze` | `\fastgraph_graph_analyze:nn` | `prot` | Xử lý lõi phân tích cấu trúc cho `\GraphAnalyze`. |
| `L4` | `fastgraph-analyze` | `\fastgraph_analyze_ensure_group:nn` | `prot` | Bộ điều phối Lazy Cache: đảm bảo nhóm `#2` của đồ thị `#1` đã được tính và lưu bộ đệm. |
| `L4` | `fastgraph-algebra` | `\fastgraph_algebra_run:nn` | `prot` | Xử lý lõi đại số đồ thị cho `\GraphAlgebra`. |
| `L4` | `fastgraph-algo-basic` | `\fastgraph_traverse_run:nn` | `prot` | Xử lý lõi BFS/DFS cho `\GraphTraverse`. |
| `L4` | `fastgraph-algo-path` | `\fastgraph_dijkstra_run:nn` | `prot` | Xử lý lõi đường đi ngắn nhất nguồn đơn cho `\GraphDijkstra`. |
| `L4` | `fastgraph-algo-path` | `\fastgraph_floyd_warshall_run:nn` | `prot` | Xử lý lõi mọi cặp đỉnh cho `\GraphFloydWarshall`. |
| `L4` | `fastgraph-algo-euler` | `\fastgraph_euler_run:nn` | `prot` | Xử lý lõi Euler/Chinese Postman cho `\GraphEuler`. |
| `L4` | `fastgraph-algo-hamilton` | `\fastgraph_hamilton_run:nn` | `prot` | Xử lý lõi Hamilton/TSP cho `\GraphHamilton`. |
| `L4` | `fastgraph-algo-mst` | `\fastgraph_mst_run:nn` | `prot` | Xử lý lõi cây khung Kruskal/Prim cho `\GraphMST`. |
| `L4` | `fastgraph-algo-matching` | `\fastgraph_matching_run:nn` | `prot` | Xử lý lõi cặp ghép hai phía & Hall cho `\GraphMatching`. |
| `L4` | `fastgraph-algo-flow` | `\fastgraph_flow_run:nn` | `prot` | Xử lý lõi luồng cực đại & Menger cho `\GraphFlow`. |
| `L4` | `fastgraph-algo-coloring` | `\fastgraph_coloring_run:nn` | `prot` | Xử lý lõi tô màu & Ramsey cho `\GraphColoring`. |
| `L4` | `fastgraph-algo-extremal` | `\fastgraph_extremal_run:nn` | `prot` | Xử lý lõi cực trị (clique, độc lập, Turán, max-cut) cho `\GraphExtremal`. |
| `L4` | `fastgraph-algo-tournament` | `\fastgraph_tournament_run:nn` | `prot` | Xử lý lõi giải đấu cho `\GraphTournament`. |
| `L4` | `fastgraph-geo` | `\fastgraph_geo_from_points:nn` | `prot` | Xử lý lõi dựng đồ thị hình học cho `\GraphFromPoints`. |
| `L4` | `fastgraph-geo` | `\fastgraph_geo_hull_run:nn` | `prot` | Xử lý lõi bao lồi/calipers/Jung/Lune/Reuleaux cho `\GraphConvexHull`. |
| `L4` | `fastgraph-lattice` | `\fastgraph_lattice_polygon_run:nn` | `prot` | Xử lý lõi Pick/Ehrhart/Minkowski cho `\GraphLatticePolygon`. |
| `L4` | `fastgraph-lattice` | `\fastgraph_lattice_farey_run:nn` | `prot` | Xử lý lõi Farey/Stern–Brocot/Frobenius cho `\GraphFarey`. |
| `L4` | `fastgraph-grid` | `\fastgraph_grid_tile_run:nn` | `prot` | Xử lý lõi bất biến & lát gạch bàn cờ cho `\GraphGridTile`. |
| `L5` | `fastgraph-access` | `\fastgraph_query_value:n` | `exp` | Xử lý lõi đọc thô thuần mở rộng cho `\GraphVal`. |
| `L5` | `fastgraph-access` | `\fastgraph_access_read_prop:nNN` | `prot` | Đọc thuộc tính có tự động làm ấm Lazy Cache dành cho driver `L6` (`#1=<id>.<prop>`, `#2=tl`, `#3=ok bool`). |
| `L5` | `fastgraph-access` | `\fastgraph_query_print:nn` | `prot` | Xử lý lõi định dạng & in cho `\GraphPrint`. |
| `L5` | `fastgraph-access` | `\fastgraph_query_get:nn` | `prot` | Xử lý lõi gán vào macro cho `\GraphGet`. |
| `L6` | `table / exam / tikz` | `\fastgraph_driver_capture_begin:` | `prot` | Bật chế độ bắt chuỗi token trình bày vào `\g_fastgraph_driver_capture_tl` phục vụ kiểm thử (định nghĩa có điều kiện ở cả 3 driver). |
| `L6` | `table / exam / tikz` | `\fastgraph_driver_capture_end:` | `prot` | Tắt chế độ bắt chuỗi của driver (định nghĩa có điều kiện ở cả 3 driver). |
| `L6` | `fastgraph-table-driver` | `\fastgraph_table_degrees:nn` | `prot` | Xử lý lõi xuất bảng bậc cho `\GraphPrintDegreeTable`. |
| `L6` | `fastgraph-table-driver` | `\fastgraph_table_matrix:nn` | `prot` | Xử lý lõi xuất ma trận cho `\GraphPrintMatrix`. |
| `L6` | `fastgraph-table-driver` | `\fastgraph_table_trace:nn` | `prot` | Xử lý lõi xuất bảng vết cho `\GraphPrintTraceTable`. |
| `L6` | `fastgraph-table-driver` | `\fastgraph_explain_euler:nn` | `prot` | Xử lý lõi lời giải Euler cho `\GraphExplainEuler`. |
| `L6` | `fastgraph-table-driver` | `\fastgraph_proof_box:nn` | `prot` | Xử lý lõi hộp chứng minh cho `\GraphPrintProofBox`. |
| `L6` | `fastgraph-exam` | `\fastgraph_exam_build_true_false:nn` | `prot` | Xử lý lõi sinh 4 mệnh đề Đúng/Sai cho `\GraphBuildTrueFalse`. |
| `L6` | `fastgraph-exam` | `\fastgraph_exam_print_true_false:nn` | `prot` | Xử lý lõi trình bày câu hỏi Đúng/Sai cho `\GraphPrintTrueFalseItems`. |
| `L6` | `fastgraph-exam` | `\fastgraph_exam_format_short_answer:nn` | `prot` | Xử lý lõi định dạng trả lời ngắn 4 ô cho `\GraphFormatShortAnswer`. |
| `L6` | `fastgraph-tikz-themes` | `\fastgraph_tikz_set:n` | `prot` | Xử lý lõi cấu hình theme/style theo nhóm cho `\GraphTikzSet`. |
| `L6` | `fastgraph-tikz-themes` | `\fastgraph_tikz_style_define:nn` | `prot` | Xử lý lõi đăng ký kiểu toàn tài liệu cho `\GraphTikzDefineStyle`. |
| `L6` | `fastgraph-tikz-driver` | `\fastgraph_tikz_draw:nn` | `prot` | Xử lý lõi dựng hình toàn diện cho `\GraphDraw`. |
| `L6` | `fastgraph-tikz-driver` | `\fastgraph_tikz_edges:nn` | `prot` | Xử lý lõi vẽ lớp cạnh cho `\GraphDrawEdges`. |
| `L6` | `fastgraph-tikz-driver` | `\fastgraph_tikz_highlight_path:nn` | `prot` | Xử lý lõi vẽ lớp tô sáng cho `\GraphDrawHighlightPath`. |
| `L6` | `fastgraph-tikz-driver` | `\fastgraph_tikz_vertices:nn` | `prot` | Xử lý lõi vẽ lớp đỉnh cho `\GraphDrawVertices`. |
| `L6` | `fastgraph-tikz-driver` | `\fastgraph_tikz_draw_step:nn` | `prot` | Xử lý lõi vẽ lũy tiến từng bước cho `\GraphDrawStep`. |
| `L6` | `fastgraph-tikz-driver` | `\fastgraph_tikz_draw_tree:nn` | `prot` | Xử lý lõi vẽ cây phân tầng cho `\GraphDrawTree`. |
| `L6` | `fastgraph-tikz-driver` | `\fastgraph_tikz_draw_hull:nn` | `prot` | Xử lý lõi vẽ bao lồi/Jung/Lune/Reuleaux cho `\GraphDrawHull`. |
| `L6` | `fastgraph-tikz-driver` | `\fastgraph_tikz_draw_grid:nn` | `prot` | Xử lý lõi vẽ bàn cờ/Pick/Farey cho `\GraphDrawGrid`. |
| `L6` | `fastgraph-tikz-driver` | `\fastgraph_tikz_export_coords:nn` | `prot` | Xử lý lõi xuất `\coordinate` TikZ cho `\GraphExportCoords`. |

---

### Bảng 2.3 — Toàn bộ 19 Lệnh Driver Trình bày (`L6`)

| Gói Driver | Lệnh | Đầu vào Payload hợp lệ (`kind`) | Mục đích một dòng |
| :--- | :--- | :--- | :--- |
| `fastgraph-table-driver` | `\GraphPrintDegreeTable` | `graph` | Bảng bậc đỉnh (`horizontal`/`vertical`) kèm dòng tổng kiểm chứng Bắt tay. |
| `fastgraph-table-driver` | `\GraphPrintMatrix` | `graph`, `floyd-warshall` (`type=dist`), `algebra` (`type=power`) | Ma trận Toán `pmatrix`/`bmatrix` (kề, trọng số, liên thuộc, khoảng cách, lũy thừa). |
| `fastgraph-table-driver` | `\GraphPrintTraceTable` | `dijkstra`, `floyd-warshall`, `mst`, `euler`, `matching`, `flow`, `traversal`, `hamilton` (có `trace=true`) | Bảng nhật ký thực thi thuật toán theo từng bước kèm làm nổi bật đỉnh/cạnh chốt. |
| `fastgraph-table-driver` | `\GraphExplainEuler` | `euler` | Diễn giải sư phạm từng bước kiểm tra bậc lẻ, chu trình/đường đi Euler và bù cạnh Postman. |
| `fastgraph-table-driver` | `\GraphPrintProofBox` | `grid-tile`, `lattice-polygon`, `matching`, `extremal`, `graph` | Khung chứng minh toán học cho bài toán bất biến bàn cờ, Pick, vi phạm Hall, Turán/Max-Cut, Euler/bipartite. |
| `fastgraph-exam` | `\GraphBuildTrueFalse` | `graph` (chỉ định `result=<res>` kèm kết quả `dijkstra`, `mst`, `euler`, `hamilton`, `analyze`, `matching`, `grid-tile`, `lattice-polygon`) | Sinh bộ 4 câu Đúng/Sai phân tầng nhận thức `B`–`H`–`VD`–`VDC` vào đối tượng `true-false`. |
| `fastgraph-exam` | `\GraphPrintTrueFalseItems` | `true-false` | Trình bày 4 ý Đúng/Sai a)–d) ở dạng đề học sinh hoặc đáp án + lời giải chi tiết. |
| `fastgraph-exam` | `\GraphFormatShortAnswer` | Giá trị bất kỳ hoặc đường dẫn `<id>.<prop>` | Định dạng số hữu tỉ thành tối đa 4 ô ký tự chuẩn phiếu trắc nghiệm trả lời ngắn THPT 2025+. |
| `fastgraph-tikz-driver` (`themes`) | `\GraphTikzSet` | *(không nhận Payload)* | Thiết lập theme và ghi đè Tầng 2 theo nhóm TeX hiện hành. |
| `fastgraph-tikz-driver` (`themes`) | `\GraphTikzDefineStyle` | *(không nhận Payload)* | Đăng ký style toàn tài liệu đặt tên riêng kế thừa từ preset có sẵn. |
| `fastgraph-tikz-driver` | `\GraphDraw` | `graph` (+ tùy chọn kết quả `highlight`, `coloring`) | Vẽ toàn bộ đồ thị với Smart Context, tách đa cạnh/khuyên, tô sáng, màu đỉnh và Beamer. |
| `fastgraph-tikz-driver` | `\GraphDrawEdges` | `graph` | Vẽ lớp neo ẩn `fgV-*` và cạnh nền (kèm trọng số halo & cầu) bên trong `tikzpicture`. |
| `fastgraph-tikz-driver` | `\GraphDrawHighlightPath` | `graph` + `highlight=<res>` (nhiều `kind` kết quả) | Vẽ lớp cạnh/bước tô sáng chồng khít lên tọa độ đồ thị đã dựng. |
| `fastgraph-tikz-driver` | `\GraphDrawVertices` | `graph` (+ tùy chọn `coloring`) | Vẽ lớp nút đỉnh, nhãn, tô màu B&W/RGB và bậc đỉnh ngoài biên. |
| `fastgraph-tikz-driver` | `\GraphDrawStep` | `graph` + `trace=<res>` (`dijkstra`, `mst`, `traversal`, `euler`, ...) | Vẽ từng khung bước, dải bước `a..b` hoặc overlay `beamer` giữ nguyên bounding box. |
| `fastgraph-tikz-driver` | `\GraphDrawTree` | `graph`, `traversal`, `mst`, `farey` (`mode=stern-brocot`) | Dựng cây phân tầng cân đối hướng xuống (`down`) hoặc sang phải (`right`). |
| `fastgraph-tikz-driver` | `\GraphDrawHull` | `convex-hull` | Vẽ tập điểm, bao lồi, đường kính, thước kẹp xoay, vòng tròn Jung, Lune và Reuleaux. |
| `fastgraph-tikz-driver` | `\GraphDrawGrid` | `grid-tile`, `lattice-polygon`, `farey` | Vẽ bàn cờ lát gạch, lưới điểm nguyên Pick ($I, B$), chùm tia Farey hoặc trục Frobenius. |
| `fastgraph-tikz-driver` | `\GraphExportCoords` | `graph`, `convex-hull` | Xuất tất cả vị trí đã quy đổi khung nhìn thành `\coordinate (<prefix><v>)`. |

---

<a id="sec-3-syntax-keys"></a>
## 3. Hệ thống Tùy chọn Gói & Khóa Cấu hình (`l3keys` Schemas)

### 3.1. Tùy chọn Nạp gói (Preamble Options)

Gói `fastgraph` (`src/fastgraph.sty`) và toàn bộ các gói thành phần `L0`–`L6` **không sử dụng tùy chọn khi nạp qua `\usepackage[...]{fastgraph}`**. Mọi cấu hình được tách rõ thành 5 nhóm `l3keys`:
1. Cấu hình style cục bộ theo nhóm TeX / toàn tài liệu (`fastgraph / tikz-set`, `fastgraph / tikz-define-style`);
2. Khởi tạo & biến đổi đối tượng (`new`, `transform`, `prufer`, `from-points`, `convex-hull`, `lattice-polygon`, `farey`, `grid-tile`);
3. Phân tích & Thuật toán (`analyze`, `algebra`, `traverse`, `dijkstra`, `floydwarshall`, `euler`, `hamilton`, `mst`, `matching`, `flow`, `coloring`, `extremal`, `tournament`);
4. Truy vấn & xuất biến (`print`, `get`);
5. Tùy chọn cục bộ trên các lệnh driver `L6` (`table-*`, `true-false`, `print-true-false`, `short-answer`, `tikz-*`).

Mọi module `l3keys` đều có nhánh `unknown` phát lỗi `fastgraph/unknown-key` khi gặp khóa sai chính tả. Các khóa `bool` trong `expl3` đều có `.default:n = true` — tức viết tên khóa trần (ví dụ `trace`, `directed`, `show-weights`) tương đương `<key>=true`.

---

### 3.2. Nhóm 1 — Cấu hình Theme & Kiểu TikZ Toàn cục / Theo nhóm

#### Module `fastgraph / tikz-set` (`\GraphTikzSet`) — *Phạm vi: nhóm TeX cục bộ (Tầng 2)*

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `theme` | ID preset hoặc kiểu đã đăng ký (`sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`, hoặc `<custom>`) | `sgk-vietnam` (lúc đầu) | Đổi chủ đề hiện hành trong nhóm TeX hiện tại; nếu đặt `theme` mới mà không chỉ định override tương ứng, reset override Tầng 2 cũ về rỗng. Lỗi `unknown-id` nếu không tồn tại. |
| `vertex-style` | Chuỗi thuộc tính TikZ node | *(không đổi / rỗng)* | Nối thêm style vào mọi nút đỉnh ở Tầng 2 trong nhóm hiện tại. |
| `edge-style` | Chuỗi thuộc tính TikZ draw | *(không đổi / rỗng)* | Nối thêm style vào mọi cạnh thường ở Tầng 2 trong nhóm hiện tại. |
| `highlight-style` | Chuỗi thuộc tính TikZ draw | *(không đổi / rỗng)* | Nối thêm style vào nét tô sáng kết quả thuật toán ở Tầng 2. |
| `weight-style` | Chuỗi thuộc tính TikZ node | *(không đổi / rỗng)* | Nối thêm style cho nhãn trọng số/bước đi trên cạnh ở Tầng 2. |
| `bridge-style` | Chuỗi thuộc tính TikZ draw | *(không đổi / rỗng)* | Nối thêm style cho cạnh cầu ở Tầng 2. |
| `canvas-style` | Chuỗi thuộc tính `tikzpicture`/`scope` | *(không đổi / rỗng)* | Nối thêm tùy chọn khung vẽ ở Tầng 2. |

#### Module `fastgraph / tikz-define-style` (`\GraphTikzDefineStyle`) — *Phạm vi: toàn tài liệu (`\g__*`)*

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `preset` | Một trong 5 preset dựng sẵn (`sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`) | `sgk-vietnam` | Xác định preset nền mà style mới kế thừa. Phát lỗi `invalid-preset-spec` nếu không phải tên preset hợp lệ. |
| `vertex-style` | Chuỗi thuộc tính TikZ node | *(rỗng)* | Thành phần style đỉnh nối thêm sau preset nền. |
| `edge-style` | Chuỗi thuộc tính TikZ draw | *(rỗng)* | Thành phần style cạnh nối thêm sau preset nền. |
| `highlight-style` | Chuỗi thuộc tính TikZ draw | *(rỗng)* | Thành phần style tô sáng nối thêm sau preset nền. |
| `weight-style` | Chuỗi thuộc tính TikZ node | *(rỗng)* | Thành phần style nhãn trọng số nối thêm sau preset nền. |
| `bridge-style` | Chuỗi thuộc tính TikZ draw | *(rỗng)* | Thành phần style cạnh cầu nối thêm sau preset nền. |
| `canvas-style` | Chuỗi thuộc tính `tikzpicture`/`scope` | *(rỗng)* | Thành phần tùy chọn canvas nối thêm sau preset nền. |

---

### 3.3. Nhóm 2 — Khởi tạo & Biến đổi Đối tượng (`L3` & `L4` Xây dựng)

#### Module `fastgraph / new` (`\GraphNew`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `vertices` | Danh sách `v` hoặc `v/(x,y)` | *(rỗng)* | Khai báo tập đỉnh; đỉnh kèm `/(x,y)` được đánh dấu `pinned.<v>=true` và giữ nguyên tọa độ khi chạy Auto-Layout. |
| `edges` | Danh sách `u--v`, `u--v/w`, `u->v/w/cap:color` | *(rỗng)* | Khai báo cạnh vô hướng (`--`) hoặc có hướng (`->`). Không dùng cùng `adj-matrix`, `weight-matrix`, `preset`. |
| `adj-matrix` | Ma trận `{{...},{...}}` số nguyên $\ge 0$ | *(rỗng)* | Dựng đồ thị từ ma trận kề; nếu là đồ thị vô hướng bắt buộc ma trận phải đối xứng. |
| `weight-matrix` | Ma trận `{{...},{...}}` số `BigRat` hoặc `inf` | *(rỗng)* | Dựng đồ thị có trọng số từ ma trận trọng số (`inf` biểu thị không có cạnh). |
| `preset` | `<name>` hoặc `<name>:<arg>` hoặc `{<name>:<a,b>}` | *(rỗng)* | Sinh đồ thị từ 11 mẫu kinh điển (`complete`, `cycle`, `path`, `wheel`, `bipartite`, `turan`, `regular`, `grid`, `petersen`, `windmill`, `tournament`). Dùng ngoặc `{...}` nếu có dấu `,`. |
| `labels` | Danh sách `<v>=<label>` | *(rỗng)* | Gán nhãn hiển thị tùy biến `label.<v>` cho từng đỉnh (mặc định là chính ID `<v>`). |
| `directed` | `bool` (`true` \| `false`) | `false` | Chọn đồ thị có hướng (`true`) hay vô hướng (`false`). |
| `multigraph` | `bool` (`true` \| `false`) | `false` | Cho phép (`true`) hoặc cấm (`false`, báo lỗi `multigraph-not-enabled`) khuyên và đa cạnh song song. |
| `layout` | `auto` \| `custom` \| `circle` \| `polygon` \| `grid` \| `bipartite` \| `tree` \| `planar` \| `spring` | `auto` | Chọn thuật toán Auto-Layout đặt tọa độ cho các đỉnh chưa ghim. |
| `radius` | Số thực `fp` | `2.5` | Bán kính vòng tròn cho bố cục `circle`/`polygon`/`wheel`/`petersen`/`planar`/`windmill`. |
| `spacing` | Số thực `fp` | `1.5` | Khoảng cách lưới/tầng/cột cho bố cục `grid`, `bipartite`, `tree`, `auto` (`path`). |
| `seed` | Số nguyên | `2026` | Hạt giống tất định cho bộ sinh bố cục lực `spring` và PRNG khi cần. |

#### Module `fastgraph / transform` (`\GraphTransform`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `op` | `complement` \| `induced` \| `remove-vertices` \| `remove-edges` \| `subdivide` \| `contract` \| `closure` \| `dual` | *(bắt buộc)* | Phép biến đổi bất biến từ đồ thị nguồn sang đồ thị mới. |
| `into` | ID đối tượng hợp lệ mới | *(bắt buộc)* | Định danh đồ thị kết quả sẽ được commit (`kind=graph`). |
| `vertices` | Danh sách ID đỉnh phân tách dấu `,` | *(rỗng)* | Tập đỉnh giữ lại (`induced`), xóa (`remove-vertices`), hoặc 2 đầu cạnh gộp (`contract` nếu không dùng `edges`). |
| `edges` | Danh sách ID cạnh `e1,e2,...` hoặc spec cạnh | *(rỗng)* | Cạnh cần xóa (`remove-edges`), chia đôi (`subdivide`), hoặc co cạnh (`contract`). |

#### Module `fastgraph / prufer` (`\GraphFromPrufer`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `code` | Danh sách số nguyên $1..n$ độ dài $n-2$ (hoặc `{}` cho cây $K_2$) | *(bắt buộc)* | Mã Prüfer đầu vào để dựng cây nhãn $n = \lvert\text{code}\rvert + 2$ đỉnh. |
| `label-prefix` | Chuỗi tiền tố ID đỉnh hợp lệ | `v` | Tiền tố tạo ID đỉnh nội bộ `<prefix>1..<prefix>n` (mặc định `v1..vn`, nhãn hiển thị `$1$..$n$`). |
| `trace` | `bool` (`true` \| `false`) | `false` | Ghi nhật ký giải mã từng bước (`pop-leaf`, `connect-last`) vào đối tượng kết quả `prufer`. |
| `trace-into` | ID đối tượng mới | `<tree-id>_trace` | ID riêng cho đối tượng `prufer` chứa `prufer_code`, vết giải mã và `graph_id` (tự sinh `<id>_trace` nếu bỏ trống). |

#### Module `fastgraph / from-points` (`\GraphFromPoints`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `points` | Danh sách `P/(x,y)` (tọa độ hữu tỉ hoặc thập phân hữu hạn) | *(bắt buộc)* | Tập điểm 2D có tọa độ bắt buộc (nếu thiếu tọa độ, báo `invalid-number-format`). |
| `mode` | `diameter` \| `unit-distance` \| `threshold` \| `convex-hull` \| `triangulation` | `diameter` | Luật nối cạnh giữa các điểm thành đồ thị. |
| `threshold` | Số `BigRat` không âm | `1` | Ngưỡng khoảng cách $d(P_i, P_j) \le \text{threshold}$ cho `mode=threshold`. |
| `tol` | Số `BigRat` không âm | `0` | Sai số cho phép khi kiểm tra $\lvert d^2 - 1\rvert$ (trong `unit-distance`) hoặc so sánh khoảng cách. |
| `labels` | Danh sách `<P>=<label>` | *(rỗng)* | Nhãn hiển thị tùy biến cho các điểm/đỉnh. |

#### Module `fastgraph / convex-hull` (`\GraphConvexHull`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `points` | Danh sách `P/(x,y)` | *(bắt buộc)* | Tập điểm 2D đầu vào cần tính bao lồi (`convex-hull`). |
| `algorithm` | `graham` \| `jarvis` | `graham` | Thuật toán bao lồi: Graham Scan $O(n\log n)$ hoặc Jarvis March (Gift Wrapping) $O(nh)$. |
| `calipers` | `bool` | `true` | Chạy Rotating Calipers $O(h)$ tìm cặp Antipodal và đường kính chính xác $D^2, D$. |
| `jung` | `bool` | `false` | Tính hình tròn bao nhỏ nhất Jung (tâm chính xác và bán kính $R$, kèm cận trên Jung $D/\sqrt{3}$). |
| `lune` | `bool` | `false` | Tính tâm $A, B$ và bán kính miền trăng khuyết Lune (tự kích hoạt calipers). |
| `reuleaux` | `bool` | `false` | Tính diện tích và chu vi tam giác Reuleaux ứng với đường kính $D$ (tự kích hoạt calipers). |
| `trace` | `bool` | `false` | Ghi vết `hull-push`, `hull-pop`, `caliper-pair`. |

#### Module `fastgraph / lattice-polygon` (`\GraphLatticePolygon`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `vertices` | Danh sách tọa độ nguyên `(x1,y1), (x2,y2), ...` | *(bắt buộc)* | Các đỉnh liên tiếp theo vòng đa giác đơn trên lưới nguyên $\mathbb{Z}^2$ (tối thiểu 3 đỉnh). |
| `ehrhart` | `bool` | `true` | Tính đa thức Ehrhart bậc 2 $L_P(t) = S t^2 + \frac{B}{2} t + 1$ và $L_{\text{int}}(t)$. |
| `list-points` | `bool` | `true` | Liệt kê cụ thể danh sách tọa độ điểm nguyên biên (`boundary_points`) và điểm trong (`interior_points`). |
| `minkowski-check` | `bool` | `false` | Kiểm định định lý điểm nguyên đối xứng tâm lồi Minkowski ($S \ge 4 \Rightarrow$ có điểm nguyên khác $O$ bên trong). |

#### Module `fastgraph / farey` (`\GraphFarey`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `order` | Số nguyên $n \ge 1$ | *(0 / chưa bật)* | Chế độ dãy Farey $F_n$: sinh toàn bộ phân số tối giản $p/q \in [0,1]$ với $q \le n$. *(Chọn đúng 1 trong 3 khóa chế độ).* |
| `stern-brocot-depth` | Số nguyên $d \ge 0$ | *(0 / chưa bật)* | Chế độ cây Stern–Brocot độ sâu $d$: sinh cả dãy phân số và cấu trúc đỉnh/cạnh đồ thị cây vẽ được bằng `\GraphDrawTree`. |
| `frobenius` | Cặp `{a, b}` gồm 2 số nguyên dương | *(rỗng / chưa bật)* | Chế độ bài toán đồng xu Frobenius $ax+by$: tính $g(a,b) = ab-a-b$ (nếu $\gcd(a,b)=1$) và số giá trị không biểu diễn được. |

#### Module `fastgraph / grid-tile` (`\GraphGridTile`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `rows` | Số nguyên dương | *(bắt buộc)* | Số hàng $m \ge 1$ của bàn cờ. |
| `cols` | Số nguyên dương | *(bắt buộc)* | Số cột $n \ge 1$ của bàn cờ. |
| `holes` | Danh sách ô khuyết `{(r1,c1), (r2,c2), ...}` | *(rỗng)* | Tập các ô bị đục bỏ (chỉ số 1-based). |
| `tile` | `1x2` \| `1x<k>` ($k \ge 2$) \| `L-tromino` | `1x2` | Hình dạng viên gạch cần lát. |
| `invariant` | `auto` \| `chessboard` \| `complex-roots` \| `none` | `auto` | Phương pháp bất biến kiểm tra điều kiện cần (`auto` dùng Caro cho `1x2` và căn đơn vị $\omega$ bậc $k$ cho `1x<k>`). |
| `solve` | `bool` | `true` | Nếu bất biến chưa loại trừ và là `1x2`, chạy cặp ghép hai phía tìm phép lát cụ thể `tiling_edges` hoặc chứng nhân Hall. |

---

### 3.4. Nhóm 3 — Phân tích Cấu trúc, Đại số & 11 Thuật toán Đồ thị (`L4`)

#### Module `fastgraph / analyze` (`\GraphAnalyze`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `fields` | `all` hoặc danh sách nhóm: `degrees`, `connectivity`, `matrices`, `bipartite`, `tree`, `cuts`, `planar`, `kirchhoff`, `prufer` | `all` | Chọn nhóm chỉ số Lazy Cache cần tính trên đồ thị mục tiêu (khi không truyền `degree-sequence`). |
| `degree-sequence` | Danh sách số nguyên không âm `{d1,d2,...}` | *(rỗng)* | Chế độ kiểm định dãy bậc đồ thị bằng thuật toán Havel–Hakimi (thay vì phân tích một đồ thị có sẵn). |
| `into` | ID đối tượng mới | *(rỗng / bắt buộc khi dùng `degree-sequence`)* | Tên đối tượng kết quả `degree-sequence` lưu các bước rút gọn Havel–Hakimi. |

#### Module `fastgraph / algebra` (`\GraphAlgebra`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `power` | Số nguyên không âm $k$ | `2` | Bậc lũy thừa ma trận kề $A^k$ cần tính chính xác bằng `BigInt`. |
| `laplacian` | `bool` | `true` | Xuất ma trận Laplacian $L = D - A$. |
| `incidence` | `bool` | `false` | Đánh dấu có bật thông tin liên thuộc. |
| `count-triangles` | `bool` | `true` | Đếm số tam giác vô hướng $\operatorname{tr}(A^3)/6$. |
| `check-friendship` | `bool` | `false` | Kiểm tra đồ thị có là Friendship Graph (mỗi cặp đỉnh có đúng 1 bạn chung) và định lý Tình bạn. |
| `spectrum` | `bool` | `false` | Ước lượng phổ $\lambda_{\max}, \lambda_{\min}$ (Rayleigh / lặp lũy thừa). |
| `into` | ID đối tượng mới | *(bắt buộc)* | Tên đối tượng kết quả `algebra`. |

#### Module `fastgraph / traverse` (`\GraphTraverse`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `method` | `bfs` \| `dfs` | `bfs` | Thuật toán duyệt theo chiều rộng (hàng đợi FIFO) hoặc theo chiều sâu (ngăn xếp LIFO). |
| `start` | ID đỉnh trong đồ thị | *(đỉnh thứ nhất `vertex.1`)* | Đỉnh xuất phát duyệt; lỗi `unknown-vertex` nếu không thuộc đồ thị. |
| `scope` | `component` \| `all` | `component` | Duyệt một thành phần liên thông chứa `start` hoặc tiếp tục duyệt mọi đỉnh chưa thăm. |
| `trace` | `bool` | `false` | Ghi vết từng bước (`visit`, `discover`, `backtrack`, ...). |
| `into` | ID đối tượng mới | *(bắt buộc)* | Tên đối tượng kết quả `traversal`. |

#### Module `fastgraph / dijkstra` (`\GraphDijkstra`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `start` | ID đỉnh nguồn | *(bắt buộc)* | Đỉnh xuất phát; đồ thị không được chứa cạnh trọng số âm (`negative-weight-dijkstra`). |
| `end` | ID đỉnh đích | *(rỗng — tính từ `start` tới mọi đỉnh)* | Đỉnh đích riêng cho `distance`, `path`, `edge_ids` (vẫn tính luôn `dist.<v>`, `edges_to.<v>`). |
| `trace` | `bool` | `false` | Ghi snapshot khoảng cách & đỉnh trước tại mọi bước cố định đỉnh (`init`, `settle`). |
| `into` | ID đối tượng mới | *(bắt buộc)* | Tên đối tượng kết quả `dijkstra`. |

#### Module `fastgraph / floydwarshall` (`\GraphFloydWarshall`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `trace` | `bool` | `false` | Ghi ma trận trung gian tại bước khởi tạo và mỗi bước pivot $k$. |
| `into` | ID đối tượng mới | *(bắt buộc)* | Tên đối tượng kết quả `floyd-warshall` (phát hiện chu trình âm, đường kính, bán kính, tâm). |

#### Module `fastgraph / euler` (`\GraphEuler`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `start` | ID đỉnh | *(đỉnh bậc lẻ đầu hoặc `vertex.1`)* | Đỉnh xuất phát lộ trình Euler / Người đưa thư Trung Hoa. |
| `algorithm` | `hierholzer` \| `fleury` | `hierholzer` | Thuật toán dựng hành trình Euler (`hierholzer` $O(m)$ hoặc `fleury` kiểm tra cầu từng bước). |
| `chinese-postman` | `bool` | `false` | Nếu `true` và đồ thị có đỉnh bậc lẻ (hiện chỉ hỗ trợ trên đồ thị vô hướng không âm), ghép cặp đường đi ngắn nhất để giải Người đưa thư Trung Hoa. |
| `odd-limit` | Số nguyên dương | `16` | Giới hạn số đỉnh bậc lẻ tối đa cho thuật toán ghép cặp DP/nhánh cận trong Chinese Postman. |
| `trace` | `bool` | `false` | Ghi vết thực thi thuật toán. |
| `into` | ID đối tượng mới | *(bắt buộc)* | Tên đối tượng kết quả `euler`. |

#### Module `fastgraph / hamilton` (`\GraphHamilton`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `type` | `circuit` \| `path` \| `longest-path` | `circuit` | Tìm chu trình Hamilton, đường đi Hamilton hoặc đường đi sơ cấp dài nhất. |
| `start` | ID đỉnh | *(tùy chọn)* | Cố định đỉnh bắt đầu nếu cung cấp. |
| `optimize` | `none` \| `min-weight` \| `max-weight` | `none` | Dừng ngay ở nghiệm đầu (`none`) hoặc tìm nghiệm tổng trọng số nhỏ nhất / lớn nhất (TSP). |
| `check-criteria` | `bool` | `true` | Kiểm tra đồng thời điều kiện đủ Dirac ($\delta \ge n/2$) và Ore ($\deg(u)+\deg(v) \ge n$). |
| `vertex-limit` | Số nguyên dương | `12` | Ngưỡng số đỉnh tối đa cho tìm kiếm chính xác quay lui. |
| `search-limit` | Số nguyên dương | `200000` | Ngân sách số trạng thái duyệt tối đa trước khi dừng với `status=limit-exceeded`. |
| `trace` | `bool` | `false` | Ghi vết mở rộng đường đi và quay lui. |
| `into` | ID đối tượng mới | *(bắt buộc)* | Tên đối tượng kết quả `hamilton`. |

#### Module `fastgraph / mst` (`\GraphMST`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `algorithm` | `kruskal` \| `prim` | `kruskal` | Sắp xếp cạnh dùng DSU (`kruskal`) hoặc mở rộng tập đỉnh dùng Min-Heap (`prim`). |
| `start` | ID đỉnh gốc (chủ yếu cho `prim`) | `vertex.1` | Đỉnh khởi đầu thuật toán Prim. |
| `forest` | `bool` | `false` | Cho phép (`true`) tìm rừng khung khi đồ thị không liên thông thay vì báo `unsolvable`. |
| `mode` | `min` \| `max` | `min` | Tìm cây khung nhỏ nhất (`min`) hoặc lớn nhất (`max`). |
| `trace` | `bool` | `false` | Ghi vết `accept`, `reject-cycle`, `reject-loop`, `reject-internal`, `root`. |
| `into` | ID đối tượng mới | *(bắt buộc)* | Tên đối tượng kết quả `mst`. |

#### Module `fastgraph / matching` (`\GraphMatching`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `left` | Danh sách đỉnh | *(tự suy từ 2-màu BFS)* | Tập đỉnh bên trái $X$ của đồ thị hai phía (nếu bỏ trống sẽ tự phân hoạch; báo `not-bipartite` nếu không hai phía). |
| `right` | Danh sách đỉnh | *(tự suy từ 2-màu BFS)* | Tập đỉnh bên phải $Y$ của đồ thị hai phía. |
| `verify-hall` | `bool` | `true` | Kiểm tra điều kiện Hall $\lvert N(S)\rvert \ge \lvert S\rvert$ và tìm tập chứng nhân vi phạm $S^*$ (`hall_witness`) nếu ghép không bão hòa $X$. |
| `vertex-cover` | `bool` | `true` | Tính phủ đỉnh cực tiểu bằng thuật toán định lý Kőnig. |
| `trace` | `bool` | `false` | Ghi nhật ký đường tăng luồng cặp ghép. |
| `into` | ID đối tượng mới | *(bắt buộc)* | Tên đối tượng kết quả `matching`. |

#### Module `fastgraph / flow` (`\GraphFlow`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `source` | ID đỉnh phát $s$ | *(bắt buộc)* | Đỉnh nguồn mạng luồng (yêu cầu sức chứa không âm; báo `negative-capacity` nếu âm). |
| `sink` | ID đỉnh thu $t$ | *(bắt buộc)* | Đỉnh đích mạng luồng (phải khác `source`). |
| `mode` | `max-flow` \| `edge-disjoint` \| `vertex-disjoint` | `max-flow` | Tính luồng cực đại Edmonds–Karp & lát cắt cực tiểu, hay số đường đi rời cạnh / rời đỉnh cực đại (Menger). |
| `trace` | `bool` | `false` | Ghi vết các đường tăng luồng BFS và lát cắt cực tiểu. |
| `into` | ID đối tượng mới | *(bắt buộc)* | Tên đối tượng kết quả `flow`. |

#### Module `fastgraph / coloring` (`\GraphColoring`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `mode` | `vertex` \| `planar-5color` \| `edge-ramsey` | `vertex` | Tô màu đỉnh chuẩn, tô 5-màu đồ thị phẳng bằng chuỗi Kempe (`planar-5color`), hoặc tìm clique đơn sắc Ramsey trên màu cạnh (`edge-ramsey`). |
| `algorithm` | `dsatur` \| `greedy` \| `exact` | `dsatur` | Thuật toán cho `mode=vertex` (`exact` tìm $\chi(G)$ chính xác bằng nhánh cận). |
| `max-colors` | Số nguyên dương | `0` *(không giới hạn / $\chi$)* | Ràng buộc số màu tối đa được phép dùng trong `mode=vertex`. |
| `ramsey-target` | Cặp `{s, t}` số nguyên | `{3 , 3}` | Cỡ clique cần tìm trong màu thứ nhất ($K_s$) hoặc màu thứ hai / phần bù ($K_t$) cho `mode=edge-ramsey`. |
| `search-limit` | Số nguyên dương | `200000` | Ngân sách bước tìm kiếm cho `exact`. |
| `trace` | `bool` | `false` | Ghi nhật ký tô màu từng đỉnh / hoán đổi chuỗi Kempe. |
| `into` | ID đối tượng mới | *(bắt buộc)* | Tên đối tượng kết quả `coloring`. |

#### Module `fastgraph / extremal` (`\GraphExtremal`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `forbidden` | `none` \| `C4` \| `K<r>` ($r \ge 2$, ví dụ `K3`, `K4`, `K5`) | `K3` | Kiểm tra đồ thị có chứa đồ thị con cấm hay không kèm cận cực trị Turán / Zarankiewicz / Mantel. |
| `clique` | `bool` | `true` | Tính số clique $\omega(G)$ (`max_clique`) và số độc lập $\alpha(G)$ (`max_independent`). |
| `max-cut` | `bool` | `false` | Tìm lát cắt lớn nhất (phân hoạch `max_cut_part1`, `max_cut_part2`, `max_cut_value`). |
| `search-limit` | Số nguyên dương | `200000` | Giới hạn số bước duyệt quay lui/nhánh cận. |
| `into` | ID đối tượng mới | *(bắt buộc)* | Tên đối tượng kết quả `extremal`. |

#### Module `fastgraph / tournament` (`\GraphTournament`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `score-sequence` | Danh sách số nguyên `{s1, s2, ...}` | *(rỗng — chạy trên đồ thị)* | Nếu truyền dãy điểm vào, kiểm định trực tiếp tiêu chuẩn Landau và dựng giải đấu thực hiện (thay cho đồ thị đầu vào). |
| `find-kings` | `bool` | `true` | Tìm tất cả các đỉnh Vua (`kings`, có đường đi độ dài $\le 2$ tới mọi đỉnh khác). |
| `redei-path` | `bool` | `true` | Tìm đường đi có hướng Hamilton theo Định lý Rédei. |
| `count-triples` | `bool` | `true` | Đếm số bộ ba nghịch lý (`cyclic_triples`) và công thức Moon cực đại $\lfloor\frac{n(n^2-1)}{24}\rfloor$. |
| `into` | ID đối tượng mới | *(bắt buộc)* | Tên đối tượng kết quả `tournament`. |

---

### 3.5. Nhóm 4 — Truy vấn & Gán Biến (`L5`)

#### Module `fastgraph / print` (`\GraphPrint`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `fmt` | `auto` \| `path` \| `list` \| `matrix` \| `bool` | `auto` | Quy định cách định dạng dữ liệu khi in ra tài liệu sau khi đã tự động làm ấm Lazy Cache. |

#### Module `fastgraph / get` (`\GraphGet`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `into` | Tên macro đích chưa được bảo vệ (ví dụ `\MyVal`) | *(bắt buộc)* | Gán nội dung thô (không thêm trang trí) của `<id>.<prop>` vào macro đích; báo `protected-macro-target` nếu trùng lệnh hệ thống. |

---

### 3.6. Nhóm 5 — Tùy chọn Cục bộ Các Gói Driver (`L6`)

#### A. Driver Bảng & Sư phạm (`drivers/fastgraph-table-driver.sty`)

##### Module `fastgraph / table-degrees` (`\GraphPrintDegreeTable`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `orientation` | `auto` \| `rows` \| `columns` | `auto` | Xếp đỉnh theo hàng ngang hay cột dọc (`auto`: ngang nếu $n \le 8$, dọc nếu $n > 8$). |
| `handshake` | `bool` | `true` | Kèm dòng công thức và giá trị kiểm chứng Định lý Bắt tay ($\sum \deg = 2\lvert E\rvert$). |
| `highlight-odd` | `bool` | `true` | Tô đậm các đỉnh có bậc lẻ (trên đồ thị vô hướng). |
| `style` | `textbook` \| `compact` | `textbook` | Kiểu trình bày bảng đầy đủ hay thu gọn. |

##### Module `fastgraph / table-matrix` (`\GraphPrintMatrix`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `type` | `adj` \| `weight` \| `inc` \| `laplacian` \| `dist` \| `power` | `adj` | Loại ma trận cần xuất (`dist` dùng cho kết quả `floyd-warshall`; `power` dùng cho kết quả `algebra`). |
| `delimiters` | `paren` \| `bracket` \| `table` | `paren` | Ngoặc tròn `pmatrix`, ngoặc vuông `bmatrix`, hoặc bảng `array` có đường kẻ. |
| `labels` | `bool` | `true` | Gắn tiêu đề tên đỉnh / tên cạnh xung quanh ma trận. |
| `inf-symbol` | Chuỗi toán học | `\infty` | Ký hiệu thay thế cho giá trị `inf` (cạnh không tồn tại ở ma trận trọng số/khoảng cách). |

##### Module `fastgraph / table-trace` (`\GraphPrintTraceTable`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `from` | Số nguyên $\ge 1$ | `1` | Bước bắt đầu in trong nhật ký vết. |
| `to` | Số nguyên | `0` *(tức đến bước cuối `trace_count`)* | Bước kết thúc in; nếu `0` thì lấy hết toàn bộ vết. |
| `detail` | `full` \| `compact` | `full` | Mức chi tiết các cột phụ (tập biên, tập DSU trước/sau, bộ lặp). |
| `style` | `textbook` \| `compact` | `textbook` | Bảng chuẩn SGK hay bảng gọn cho bài thi/slide. |
| `highlight-fixed` | `bool` | `true` | Gạch chân / đánh dấu hoa thị `*` ở bước đỉnh vừa cố định hoặc cạnh vừa kết nạp. |
| `page-breaks` | `bool` | `false` | Cho phép bảng dài tự ngắt trang thay vì gom vào một hộp `tabular`. |

##### Module `fastgraph / table-euler` (`\GraphExplainEuler`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `show-walk` | `bool` | `true` | Liệt kê chi tiết chuỗi cạnh/đỉnh của hành trình kết quả. |
| `show-postman` | `auto` \| `true` \| `false` | `auto` | Hiện bước giải bài toán Người đưa thư Trung Hoa khi có lặp cạnh (`auto` tự kiểm tra `postman_status`). |

##### Module `fastgraph / table-proof` (`\GraphPrintProofBox`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `style` | `textbook` \| `olympiad` | `textbook` | Phong cách hộp lập luận chuẩn SGK hay súc tích kiểu thi HSG/Olympic. |
| `show-formula` | `bool` | `true` | Kèm công thức định lý tổng quát (Pick, Hall, Turán, Caro, Euler). |
| `lang` | `vi` \| `en` | `vi` | Ngôn ngữ lời chứng minh (`vi`: tiếng Việt; `en`: tiếng Anh). |

#### B. Driver Đề thi THPT 2025+ (`drivers/fastgraph-exam.sty`)

##### Module `fastgraph / true-false` (`\GraphBuildTrueFalse`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `into` | ID đối tượng mới | *(bắt buộc)* | Định danh đối tượng `true-false` lưu 4 mệnh đề a)–d) sinh ra. |
| `result` | ID đối tượng kết quả (`dijkstra`, `mst`, `euler`, `hamilton`, `analyze`, `matching`, `grid-tile`, `lattice-polygon`, ...) | *(rỗng)* | Nguồn kết quả để sinh các ý Vận dụng / Vận dụng cao gắn với bài toán cụ thể. |
| `seed` | Số nguyên | `0` | Hạt giống chọn mẫu câu & đảo ý đúng/sai tất định. |

##### Module `fastgraph / print-true-false` (`\GraphPrintTrueFalseItems`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `mode` | `student` \| `key` \| `solution` | `student` | Chế độ đề bài cho học sinh (`student`), bảng đáp án nhanh (`key`), hoặc kèm đáp án **Đúng/Sai** và lời giải chi tiết (`solution`). |
| `layout` | `1col` \| `2col` | `1col` | Dàn trang dọc 1 cột hay bảng 2 cột cân xứng (`0.47\textwidth`). |
| `show-levels` | `bool` | `false` | Gắn thẻ mức độ `[NB]` / `[TH]` / `[VD]` / `[VDC]` đầu mỗi ý khi xuất `key`/`solution`. |

##### Module `fastgraph / short-answer` (`\GraphFormatShortAnswer`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `value` | Chuỗi `BigRat` hoặc thập phân | *(rỗng — đọc từ đối số vị trí `<id>.<prop>`)* | Cho phép truyền trực tiếp giá trị số để chuẩn hóa mà không cần tra từ Store. |
| `decimals` | `auto` \| `0` \| `1` \| `2` \| `3` | `auto` | Số chữ số sau dấu ngăn thập phân khi cần làm tròn số vô hạn tuần hoàn như `1/3` hoặc giới hạn chữ số lẻ. |
| `decimal-mark` | `comma` \| `dot` | `comma` | Dấu thập phân theo chuẩn Việt Nam (`,`) hoặc quốc tế (`.`). |
| `into` | Macro đích chưa bị bảo vệ | *(rỗng — in trực tiếp)* | Lưu chuỗi 1–4 ký tự vào macro người dùng thay vì in ra tài liệu. |

#### C. Driver Đồ họa TikZ (`drivers/fastgraph-tikz-driver.sty`)

##### Module `fastgraph / tikz-draw` (`\GraphDraw`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `theme` | ID preset hoặc custom style | *(kế thừa Tầng 2)* | Chọn chủ đề cho riêng lệnh gọi này (Tầng 3). |
| `context` | `auto` \| `standalone` \| `embedded` | `auto` | `auto` dùng `\ifpgfpicture` tự chọn `\begin{tikzpicture}` hay `\begin{scope}`. |
| `width` | Độ dài TeX hoặc `auto` | `auto` | Đồng co giãn tọa độ để tổng bề rộng đồ thị khớp khoảng `width`. |
| `scale` | Số thực `fp` | `1` | Hệ số nhân thêm lên tỷ lệ tọa độ khung nhìn. |
| `vertex-size` | Độ dài TeX | *(từ theme: `6.5mm`..`7.5mm`)* | Ghi đè đường kính nút đỉnh và điểm neo `fgV-<v>`. |
| `edge-bend` | `auto` hoặc góc thực (độ) | `auto` | Tách góc cong đối xứng cho đa cạnh song song & cặp cung ngược chiều; `auto` dùng bước `22` độ. |
| `show-weights` | `bool` | `false` | Hiển thị trọng số cạnh tại `pos=0.5` kèm nền che nét (`halo`). |
| `show-degrees` | `bool` | `false` | Ghi nhãn bậc `d=<val>` ở phía ngoài tâm trọng tâm tại mỗi đỉnh. |
| `show-bridges` | `bool` | `false` | Tự kích hoạt tính toán cạnh cầu (chỉ đồ thị vô hướng) và vẽ bằng `bridge-style`. |
| `highlight` | ID đối tượng kết quả | *(rỗng)* | Tô sáng cạnh/đỉnh kết quả của `traversal`, `euler`, `hamilton`, `dijkstra`, `floyd-warshall`, `mst`, `matching`, `flow`, `extremal`. |
| `source` | ID đỉnh | *(rỗng)* | Chỉ định đỉnh đầu cho kết quả `floyd-warshall`. |
| `target` | ID đỉnh | *(rỗng)* | Ghi đè đỉnh đích cho `dijkstra` (`edges_to.<target>`) hoặc `floyd-warshall`. |
| `coloring` | ID kết quả `coloring` | *(rỗng)* | Tô màu / họa tiết viền + badge `[c]` đỉnh (chế độ `exam-bw`) hoặc tô màu clique đơn sắc Ramsey. |
| `number-euler-edges` | `bool` | `false` | Đánh số thứ tự bước đi `(1), (2), ...` dọc hành trình Euler/Chinese Postman kèm tách cung nét đứt khi lặp (`copy=2`). |
| `step` | `all` \| `beamer` \| `<int >= 0>` | `all` | Vẽ toàn bộ đường tô sáng, chỉ tiền tố `k` cạnh đầu, hay chuỗi overlay Beamer giữ nguyên bounding box. |
| `overlay-from` | Số nguyên dương | `1` | Slide Beamer bắt đầu bước 1 khi `step=beamer`. |
| `vertex-style`, `edge-style`, `highlight-style`, `weight-style`, `bridge-style`, `canvas-style` | Chuỗi tùy chọn TikZ | *(kế thừa Tầng 2)* | 6 khóa ghi đè Tầng 3 nối thêm cuối cùng cho duy nhất lần gọi này. |

##### Module `fastgraph / tikz-edges` (`\GraphDrawEdges`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `theme` | ID preset hoặc custom style | *(Tầng 2)* | Chủ đề cục bộ để lấy `edge-style`, `weight-style`, `bridge-style`, `vertex-size`. |
| `width` | Độ dài TeX hoặc `auto` | `auto` | Bề rộng mục tiêu đồng bộ tọa độ với các lớp khác. |
| `scale` | Số thực | `1` | Hệ số tỷ lệ bổ sung. |
| `vertex-size` | Độ dài TeX | *(từ theme)* | Đường kính neo ẩn `fgV-<v>` để cắt đầu cạnh chính xác. |
| `edge-bend` | `auto` hoặc số độ | `auto` | Độ cong cho đa cạnh/cặp cung ngược chiều. |
| `show-weights` | `bool` | `false` | Vẽ nhãn trọng số kèm halo trên lớp cạnh. |
| `show-bridges` | `bool` | `false` | Đánh dấu cạnh cầu (đồ thị vô hướng). |
| `edge-style`, `weight-style`, `bridge-style` | Chuỗi TikZ | *(kế thừa)* | Ghi đè Tầng 3 cho 3 lớp nét này. |

##### Module `fastgraph / tikz-highlight` (`\GraphDrawHighlightPath`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `theme`, `width`, `scale`, `vertex-size`, `edge-bend` | Tương tự `tikz-edges` | *(như trên)* | Phải khớp `width`/`scale`/`edge-bend` với `\GraphDrawEdges` nếu dùng ghép lớp. |
| `highlight` | ID đối tượng kết quả | *(bắt buộc)* | Phát lỗi `missing-required-key` nếu bỏ trống. |
| `source`, `target` | ID đỉnh | *(rỗng)* | Đích Dijkstra / cặp đỉnh Floyd–Warshall. |
| `number-euler-edges` | `bool` | `false` | Đánh số `(1), (2), ...` và tách nét `copy=2`. |
| `step` | `all` \| `beamer` \| `<int >= 0>` | `all` | Tiền tố bước tô sáng hoặc overlay Beamer. |
| `overlay-from` | Số nguyên dương | `1` | Slide bắt đầu cho `step=beamer`. |
| `highlight-style`, `weight-style` | Chuỗi TikZ | *(kế thừa)* | Ghi đè Tầng 3 cho nét tô sáng và nhãn bước Euler. |

##### Module `fastgraph / tikz-vertices` (`\GraphDrawVertices`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `theme`, `width`, `scale`, `vertex-size` | Tương tự `tikz-draw` | *(như trên)* | Đồng bộ hệ tọa độ với lớp cạnh và lớp tô sáng. |
| `coloring` | ID kết quả `coloring` | *(rỗng)* | Tô nhóm màu/họa tiết viền + `[k]` lên các nút đỉnh. |
| `show-degrees` | `bool` | `false` | Hiển thị `d=<deg>` bên ngoài mỗi đỉnh. |
| `vertex-style` | Chuỗi TikZ | *(kế thừa)* | Ghi đè Tầng 3 cho nút đỉnh. |

##### Module `fastgraph / tikz-step` (`\GraphDrawStep`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `trace` | ID kết quả có `trace=true` | *(bắt buộc)* | Bắt buộc có `trace_count >= 1` (lỗi `trace-not-enabled` nếu không). |
| `step` | `<k>` \| `<a>..<b>` \| `beamer` | `1` | Vẽ 1 khung bước `k`, chuỗi các khung từ `a` tới `b`, hoặc chuỗi `\only` Beamer cố định bounding box. |
| `overlay-from` | Số nguyên dương | `1` | Slide bắt đầu cho bước 1 ở chế độ `beamer`. |
| `show-labels` | `bool` | `true` | Với Dijkstra vẽ `(d, prev)` trên đầu mỗi đỉnh; với MST/traversal vẽ chú thích đáy khung. |
| `theme`, `context`, `width`, `scale`, `vertex-size`, `edge-bend`, `show-weights`, `vertex-style`, `edge-style`, `highlight-style`, `weight-style`, `canvas-style` | Như `tikz-draw` | `context=auto`, `width=auto`, `scale=1`, `edge-bend=auto`, `show-weights=false` | Kế thừa 3 tầng y hệt `\GraphDraw`. |

##### Module `fastgraph / tikz-tree` (`\GraphDrawTree`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `root` | ID đỉnh hoặc chỉ số nhãn (như `2` khớp `v2`) | *(tự chọn)* | Tự động nhận diện `v<root>` hoặc nhãn `$<root>$` cho cây Prüfer; mặc định lấy gốc từ `roots` hoặc đỉnh đầu. |
| `orientation` | `down` \| `right` | `down` | Hướng phát triển cây: từ trên xuống dưới (`down`) hoặc từ trái sang phải (`right`). |
| `level-sep` | Độ dài TeX | `1.2cm` | Khoảng cách giữa hai tầng liên tiếp. |
| `sibling-sep` | Độ dài TeX | `1.0cm` | Đơn vị bề rộng giữa các cây con anh em. |
| `theme`, `context`, `vertex-size`, `vertex-style`, `edge-style`, `canvas-style` | Như `tikz-draw` | `context=auto` | Cấu hình ngữ cảnh và style 3 tầng. |

##### Module `fastgraph / tikz-hull` (`\GraphDrawHull`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `show-calipers` | `bool` | `true` | Vẽ hai đường tựa song song vuông góc đoạn đường kính qua cặp Antipodal cực đại. |
| `show-diameter` | `bool` | `true` | Vẽ đoạn nối cặp đường kính cực đại. |
| `show-jung` | `bool` | `false` | Vẽ vòng tròn phủ tối thiểu Jung và chấm tâm (chỉ hiện nếu đối tượng bật `jung=true`). |
| `show-lune` | `bool` | `false` | Vẽ hai cung giao của miền Lune bán kính $D$ tâm tại `lune_center_a/b` (cần `lune=true`). |
| `show-reuleaux` | `bool` | `false` | Vẽ 3 cung lồi Reuleaux khi `hull_count = 3`. |
| `context`, `theme`, `width`, `scale`, `vertex-size`, `vertex-style`, `edge-style`, `highlight-style`, `canvas-style` | Như `tikz-draw` | `context=auto` | Co giãn khung nhìn tự động trên tập điểm đầu vào. |

##### Module `fastgraph / tikz-grid` (`\GraphDrawGrid`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `cell-size` | Độ dài TeX | `7mm` | Kích thước mỗi ô vuông bàn cờ khi vẽ `grid-tile`. |
| `coloring` | `none` \| `chessboard` \| `diagonal-k` \| `complex-roots` | `none` | Kiểu tô màu ô bàn cờ (`complex-roots` ghi thêm nhãn $\zeta^r$ trong từng ô). |
| `show-tiling` | `bool` | `true` | Vẽ các thanh gạch bo tròn từ `tiling_edges` lên bàn cờ `grid-tile` lát được. |
| `show-pick-points` | `bool` | `true` | Đánh dấu phân biệt điểm nguyên biên $B$ và điểm trong $I$ cho `lattice-polygon`. |
| `context`, `theme`, `canvas-style` | Như `tikz-draw` | `context=auto` | Ngữ cảnh và chủ đề 3 tầng. |

##### Module `fastgraph / tikz-export` (`\GraphExportCoords`)

| Khóa | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- |
| `prefix` | Chuỗi tiền tố tên tọa độ | *(rỗng)* | Tiền tố đứng trước ID mỗi đỉnh khi phát `\coordinate (<prefix><v>) at (<x>,<y>);`. |
| `width` | Độ dài TeX hoặc `auto` | `auto` | Khớp đúng hệ số co giãn khung nhìn của hình vẽ cùng tham số `width`. |
| `scale` | Số thực `fp` | `1` | Khớp đúng hệ số phóng/thu cùng tham số `scale`. |

---

<a id="sec-4-commands"></a>
## 4. Đặc tả Chi tiết Từng Lệnh & Môi trường (Detailed Command & Environment Specifications)

Toàn bộ gói `fastgraph` (`v2.0.0`) cung cấp **43 lệnh LaTeX2e** và **0 môi trường** (mọi chức năng trình bày bảng, đề thi và đồ họa đều được thiết kế dưới dạng lệnh đơn hoặc lệnh trích xuất, ngoại trừ các biến thể vẽ đồ họa phát sinh `tikzpicture` nội tại). Các lệnh hỗ trợ cơ chế **Dual-Entry** đều chấp nhận song song dạng nhắm mục tiêu vị trí `\Cmd{<id>}[<keys>]` và dạng thuần khóa–giá trị `\Cmd{<id>}[<keys>]`.

### 4.1. Nhóm Khởi tạo, Biến đổi, Phân tích, Đại số & Truy vấn Cốt lõi (8 Lệnh)

#### `\GraphNew` — Khởi tạo Đối tượng Đồ thị (`kind = graph`)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphNew { m O{} }`
  - Cú pháp gọi:
    - `\GraphNew{<id>}[<khóa>]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<id>`: Mã định danh hợp lệ theo biểu thức `[A-Za-z][A-Za-z0-9_\-]*`, không thuộc 8 từ khóa cấm (`na`, `inf`, `-inf`, `true`, `false`, `auto`, `all`, `none`), chưa tồn tại trong registry.
  - Khóa cấu trúc (tối đa **1 nguồn** trong `{edges, adj-matrix, weight-matrix, preset}`):
    - `vertices={<v1>, <v2>/(x,y), ...}`: Khai báo tập đỉnh tường minh; cho phép ghim tọa độ thực hoặc phân số dạng `/(x,y)`.
    - `edges={<u--v/w:color>, <u->v/w>, ...}`: Danh sách cạnh; `--` hoặc `->`, trọng số tùy chọn sau dấu `/` đầu tiên (hỗ trợ số nguyên, phân số `p/q`, thập phân hữu hạn `-1.25`), màu tùy chọn sau `:` ở cuối mục.
    - `adj-matrix={{row1},{row2},...}`: Ma trận kề dạng clist lồng nhau (`0`/`1` hoặc bội cạnh khi `multigraph=true`; bắt buộc đối xứng nếu `directed=false`).
    - `weight-matrix={{row1},{row2},...}`: Ma trận trọng số (mỗi ô là `BigRat` hoặc `0`/`inf` chỉ báo không có cạnh; bắt buộc đối xứng nếu `directed=false`).
    - `preset=<spec>`: 11 họ đồ thị chuẩn (xem bảng chi tiết dưới đây).
  - Khóa thuộc tính & bố cục: `labels={v1=$...$, ...}`, `directed` (mặc định `false`), `multigraph` (mặc định `false`), `layout` (`auto | circle | polygon | line | grid | bipartite | tree | planar | spring | custom`), `radius` (`2.5`), `spacing` (`1.5`), `seed` (`2026`).
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Thực hiện theo giao dịch **Fail-Before-Commit**: mở vùng nháp (`scratch`), xác thực ID, kiểm tra tối đa 1 nguồn cấu trúc (nếu $>1$ báo `multiple-graph-sources`). Nếu dùng `edges` mà bỏ qua `vertices`, hệ thống tự thêm đỉnh theo thứ tự xuất hiện; nếu dùng `adj-matrix`/`weight-matrix` mà bỏ qua `vertices`, hệ thống tự sinh `v1..vn`.
  - Chi tiết **11 preset** hợp lệ:
    1. `complete:n` ($n \ge 1$): Đỉnh `v1..vn`, đồ thị đầy đủ $K_n$.
    2. `cycle:n` ($n \ge 3$): Đỉnh `v1..vn`, chu trình $C_n$.
    3. `path:n` ($n \ge 1$): Đỉnh `v1..vn`, đường đi $P_n$.
    4. `wheel:n` ($n \ge 4$): Vành `v1..v(n-1)`, tâm `vn` ($W_n$).
    5. `{bipartite:m,n}` ($m,n \ge 1$): Hai phía `u1..um` và `v1..vn` ($K_{m,n}$; **phải bọc ngoặc nhọn** vì có dấu phẩy).
    6. `{turan:n,r}` ($n \ge r \ge 2$): Đỉnh `v1..vn` chia $r$ lớp theo modulo $r$ ($T(n,r)$).
    7. `{regular:n,k}` ($0 \le k < n$, $nk$ chẵn): Đỉnh `v1..vn`, đồ thị circulant $k$-đều.
    8. `grid:<r>x<c>` ($r,c \ge 1$): Đỉnh `r1c1..r<r>c<c>`.
    9. `petersen`: Vòng ngoài `v1..v5`, sao trong `u1..u5`, nan `vi--ui`.
    10. `windmill:k` ($k \ge 1$): Tâm `c` và $k$ tam giác `c--ui--vi--c` ($Wd(3,k)$).
    11. `tournament:n` ($n \ge 3$): Đỉnh `v1..vn`, tự động ép `directed=true`, giải đấu có hướng (chính quy khi $n$ lẻ).
  - Sau khi phân tích cấu trúc và `labels`, `\GraphNew` tính **tức thì** toàn bộ chỉ số bậc (`deg.<v>`, `in_deg.<v>`, `out_deg.<v>`, `min_deg`, `max_deg`, `avg_deg`, `degree_sum`, `in_degree_sum`, `out_degree_sum`, `handshake_ok`, `odd_vertices`), giải bố cục `layout=auto` (nếu mọi đỉnh đều ghim $\to$ `custom`; nếu là preset `grid`/`bipartite`/`path` $\to$ bố cục tương ứng; các preset khác $\to$ `circle`; cây vô hướng $n>2 \to$ `tree`; đồ thị hai phía $\to$ `bipartite`; $n>10 \to$ `spring`; ngược lại $\to$ `circle`), khởi tạo 8 cờ `_lazy_*` còn lại bằng `false` (riêng `_lazy_degrees=true`), và chỉ gọi `\fastgraph_store_commit:nn{<id>}{graph}` khi mọi bước đều thành công.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
% Tạo K_{2,3} từ preset (lưu ý bọc ngoặc nhọn vì có dấu phẩy)
\GraphNew{K23}[preset={bipartite:2,3}]
% Tạo đồ thị có hướng trọng số phân số với tọa độ ghim và nhãn LaTeX
\GraphNew{Net}[
  directed = true,
  vertices = {A/(0,0), B/(2,1), C/(4,0)},
  edges    = {A->B/3/2, B->C/5, A->C/7/4:red},
  labels   = {A=$s$, B=$v$, C=$t$}
]
Số đỉnh K23: \GraphVal{K23.vertex_count}, tổng bậc Net: \GraphVal{Net.degree_sum}.
% Kết quả: Số đỉnh K23: 5, tổng bậc Net: 6.
\end{document}
```

---

#### `\GraphTransform` — Biến đổi Cấu trúc Đồ thị (`kind = graph`)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphTransform { m O{} }`
  - Cú pháp gọi: `\GraphTransform{<id-gốc>}[op=<phép>, into=<id-mới>, ...]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<id-gốc>`: ID đồ thị nguồn đã tồn tại với `kind=graph`.
  - `op` *(bắt buộc)*: `complement | induced | remove-vertices | remove-edges | subdivide | contract | closure | dual`.
  - `into` *(bắt buộc)*: ID đối tượng đồ thị kết quả (chưa được đăng ký trước).
  - `vertices={<v1>,...}`: Danh sách đỉnh dùng cho `induced` (tập giữ lại $S$) hoặc `remove-vertices` (tập bị loại $S$).
  - `edges={<e1>,...}`: Danh sách ID cạnh nội bộ (`e1, e2, ...`) dùng cho `remove-edges`, `subdivide` (nếu rỗng sẽ chia đôi **mọi** cạnh), hoặc `contract`.
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Sinh một đồ thị `kind=graph` hoàn toàn mới thông qua `\fastgraph_graph_new:ee` rồi cam kết dưới ID `into` (mọi đồ thị kết quả có `internal_uid` mới và chỉ số bậc tính lại):
    - `complement`: Tạo phần bù đơn vô hướng $\bar{G}$ giữa mọi cặp đỉnh khác nhau chưa nối cạnh trong $G$.
    - `induced`: Tạo đồ thị con cảm sinh $G[S]$; bảo toàn `directed`, giữ nguyên trọng số cạnh và bật `multigraph=true` để không rơi cạnh song song/khuyên.
    - `remove-vertices`: Lọc bỏ tập đỉnh trong `vertices` rồi ủy quyền lại cho `induced` trên $V \setminus S$.
    - `remove-edges`: Loại các cạnh có ID `e1, e2, ...` liệt kê trong `edges`; bảo toàn đỉnh, hướng, trọng số và `multigraph=true`.
    - `subdivide`: Với mỗi cạnh `e<k>` thuộc `edges` (hoặc tất cả cạnh nếu `edges` rỗng), thay thế cạnh `u--v` bằng đỉnh bậc 2 mới tên `sub_e<k>` nối `u--sub_e<k>` và `sub_e<k>--v`.
    - `contract`: Khởi tạo ánh xạ đồng nhất cho mọi đỉnh; lần lượt với từng cạnh `e` nối `u` và `v` trong `edges`, hợp nhất đại diện của `v` về đại diện của `u`, loại bỏ mọi khuyên sinh ra và gom đa cạnh song song thành đồ thị đơn vô hướng.
    - `closure`: Thực hiện bao đóng Bondy–Chvátal trên tập cạnh vô hướng đơn: lặp chừng nào còn cặp đỉnh không kề $(u,v)$ thỏa $\deg(u) + \deg(v) \ge n$ thì thêm cạnh `u--v`.
    - `dual`: Kiểm tra điều kiện Euler sơ bộ ($n \ge 3$ và $m > 3n - 6 \Rightarrow$ báo lỗi `not-planar-operation`); nếu đạt, sinh $F = \max(1, m - n + 2)$ đỉnh mặt `f1..f<F>` và $m$ cạnh nối giữa các mặt với `multigraph=true`.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{C5}[preset=cycle:5]
% Phần bù của C5 đẳng cấu với chính C5 (5 đỉnh, 5 cạnh)
\GraphTransform{C5}[op=complement, into=C5bar]
% Chia đôi cạnh e1 và e2 của C5 thành đường dẫn mới
\GraphTransform{C5}[op=subdivide, edges={e1,e2}, into=C5sub]
C5bar có \GraphVal{C5bar.edge_count} cạnh; C5sub có \GraphVal{C5sub.vertex_count} đỉnh.
% Kết quả: C5bar có 5 cạnh; C5sub có 7 đỉnh.
\end{document}
```

---

#### `\GraphFromPrufer` — Giải mã Dãy Prüfer thành Cây Có nhãn (`kind = graph` & tùy chọn `prufer`)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphFromPrufer { m O{} }`
  - Cú pháp gọi: `\GraphFromPrufer{<tree-id>}[code={<c_1,...,c_k>}, ...]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<tree-id>`: ID đồ thị cây mới sẽ được tạo.
  - `code={<c_1,...,c_k>}` *(bắt buộc)*: Danh sách số nguyên phân tách bởi dấu phẩy. Đặt $k$ là số phần tử và $n = k + 2$; mọi phần tử phải thỏa $1 \le c_i \le n$ (vi phạm phát sinh lỗi `invalid-number-format`). Có thể truyền `code={}` khi $n = 2$ (cây $K_2$ gồm 1 cạnh duy nhất).
  - `label-prefix=<str>`: Tiền tố tên đỉnh nội bộ (mặc định `v` $\to$ `v1..vn`; nếu truyền rỗng cũng rơi về `v`).
  - `trace=<bool>`: Bật/tắt ghi từng bước tìm lá nhỏ nhất và xóa cạnh (mặc định `false`).
  - `trace-into=<tid>`: Nếu khác rỗng, tạo thêm một Payload loại `prufer` lưu tại `<tid>`.
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Áp dụng thuật toán giải mã Prüfer chuẩn: khởi tạo bậc $d_i = 1 + \text{count}(i, \text{code})$ cho $i = 1\dots n$, sinh đỉnh `<prefix>1.. <prefix>n` kèm nhãn hiển thị `$1$..$n$`. Lần lượt qua $k$ phần tử của `code`, nối lá có chỉ số nhỏ nhất hiện có bậc $1$ với $c_i$, giảm bậc cả hai đầu; bước cuối nối 2 đỉnh còn lại có bậc $1$.
  - Tạo đối tượng `kind=graph` tại `<tree-id>` qua `\fastgraph_graph_new:ee` (gồm bố cục cây tự động), rồi ghi thêm trường `prufer_code` bằng `\fastgraph_store_put_committed:nne`.
  - Nếu `trace-into=<tid>` khác rỗng, cam kết thêm đối tượng `<tid>` với `kind=prufer`, chứa `trace_enabled`, `graph_uid` (khớp `internal_uid` của `<tree-id>`), và nếu `trace=true` thì chứa `trace_count` bản ghi tuần tự (`event = attach-leaf`, các khóa `leaf`, `neighbor`, `vertex`, `pair`, `dist_sq`).
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphFromPrufer{T1}[code={1,1,4}, trace=true, trace-into=T1trace]
Số đỉnh cây: \GraphVal{T1.vertex_count}, mã Prüfer: \GraphVal{T1.prufer_code},
lá bước 1: \GraphVal{T1trace.trace.1.leaf} nối tới \GraphVal{T1trace.trace.1.neighbor}.
% Kết quả: Số đỉnh cây: 5, mã Prüfer: 1,1,4, lá bước 1: v2 nối tới v1.
\end{document}
```

---

#### `\GraphAnalyze` — Làm ấm Bộ nhớ đệm Lười & Kiểm tra Dãy bậc Havel–Hakimi (`graph` hoặc `kind = degree-sequence`)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphAnalyze { m O{} }`
  - Chế độ 1 (làm ấm Lazy Cache trên đồ thị): `\GraphAnalyze{<id>}[fields={<nhóm>}]`
  - Chế độ 2 (Havel–Hakimi không cần ID đồ thị): `\GraphAnalyze[degree-sequence={<d1,d2,...>}, into=<seq-id>]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `fields={<clist>}`: Mặc định `all`. Các nhóm hợp lệ: `degrees`, `connectivity`, `matrices`, `bipartite`, `tree`, `cuts`, `planar`, `kirchhoff`, `prufer` (hoặc `all` để kích hoạt toàn bộ 9 nhóm).
  - `degree-sequence={<d1,d2,...>}`: Dãy số nguyên cần kiểm tra tính biểu diễn thành đồ thị đơn (graphicality) theo Havel–Hakimi. Khi bật khóa này, **không được** truyền kèm ID đồ thị nguồn (`incompatible-algorithm-option`).
  - `into=<seq-id>`: ID Payload đầu ra (`kind=degree-sequence`); bắt buộc ở Chế độ 2 và bị cấm ở Chế độ 1.
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - **Chế độ 1:** Ghi trực tiếp các khóa kết quả vào chính đối tượng `<id>` (`\fastgraph_store_put_committed:nnn`) và bật cờ `_lazy_<nhóm>=true`:
    - `degrees`: Đã có sẵn từ `\GraphNew`.
    - `connectivity`: Liên thông yếu (`is_connected`, `component_count`, `component.<i>`, `component_of.<v>`) bằng DSU và liên thông mạnh Kosaraju (`is_strongly_connected`, `strong_component_count`, `strong_component.<i>`, `strong_component_of.<v>`).
    - `matrices`: `adj_matrix`, `weight_matrix`, `inc_matrix`, cùng tra cứu từng ô `adj.<u>.<v>`, `weight.<u>.<v>`, `inc.<v>.e<i>`.
    - `bipartite`: Tô 2 màu BFS Kőnig; sinh `is_bipartite`, `bipartition.<v>` (`1`/`2` hoặc `na`), và `odd_cycle` (nếu không hai phía).
    - `tree`: Kiểm tra đồ thị đơn vô hướng liên thông có $n \ge 1, m = n - 1$ (`is_tree`).
    - `cuts`: Tìm cầu (`bridges`), đỉnh khớp (`articulation_points`), và ước lượng chỉ số liên thông `kappa`, `lambda` theo bất đẳng thức Whitney ($0$ nếu $c \ne 1$ hoặc $n=1$; $1$ nếu có khớp/cầu; $\min\deg$ nếu không có khớp/cầu).
    - `planar`: Sàng lọc bằng tiêu chí Euler ($m > 3n - 6 \Rightarrow$ `K5`; lưỡng phân $m > 2n - 4 \Rightarrow$ `K3,3`; đặc trị Petersen $n=10, m=15, \min\deg=\max\deg=3 \Rightarrow$ `K3,3`), ghi `is_planar`, `faces_count` ($m - n + c + 1$ hoặc `1` nếu rỗng), `kuratowski_witness`.
    - `kirchhoff`: Tính số cây khung $\tau(G)$ bằng định thức phần phụ đại số của ma trận Laplacian $\det(L_{nn})$ trên số hữu tỉ chính xác (`spanning_trees`).
    - `prufer`: Nếu `is_tree=true`, gọi `\fastgraph_tree_encode_prufer:nN` ghi `prufer_code`, ngược lại ghi `na`.
  - **Chế độ 2:** Kiểm tra tổng bậc chẵn, sắp xếp giảm dần và rút gọn từng bước theo Havel–Hakimi; cam kết `kind=degree-sequence` gồm `sequence`, `reduction_count`, `reduction.1..reduction.<k>`, `is_graphical` (`true|false`) và `status` (`graphical|not-graphical`).
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{K4}[preset=complete:4]
% Chế độ 1: Làm ấm Kirchhoff trên đồ thị K4 -> tau(K4) = 4^(4-2) = 16
\GraphAnalyze{K4}[fields={kirchhoff, planar}]
Số cây khung K4: \GraphVal{K4.spanning_trees}; số mặt phẳng: \GraphVal{K4.faces_count}.

% Chế độ 2: Kiểm tra dãy bậc (3,3,2,2,2) bằng Havel-Hakimi
\GraphAnalyze[degree-sequence={3,3,2,2,2}, into=hh1]
Dãy (3,3,2,2,2) có hợp lệ? \GraphPrint{hh1.is_graphical} (bước 1: \GraphVal{hh1.reduction.1}).
% Kết quả: 16; 4; Yes (2,1,1,2 -> 2,2,1,1).
\end{document}
```

---

#### `\GraphAlgebra` — Tính toán Đại số Ma trận & Phổ Riêng (`kind = algebra`)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphAlgebra { m O{} }`
  - Cú pháp gọi: `\GraphAlgebra{<graph-id>}[into=<alg-id>, ...]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<graph-id>`: Đồ thị nguồn (`kind=graph`).
  - `into=<alg-id>` *(bắt buộc)*: ID đối tượng kết quả (`kind=algebra`).
  - `power=<int>`: Lũy thừa ma trận kề $A^{\text{power}}$ cần tính ($\ge 1$, mặc định `2`).
  - `spectrum=<bool>`: Mặc định `false`. Khi `true`, chạy tối đa 35 vòng xoay Jacobi thực đối xứng để tính trị riêng `spectrum`, `lambda_max`, `lambda_min` (làm tròn 4 chữ số thập phân, xếp giảm dần).
  - `laplacian=<bool>` (mặc định `true`), `incidence=<bool>` (mặc định `false`), `count-triangles=<bool>` (mặc định `true`), `check-friendship=<bool>` (mặc định `false`): Các khóa giao diện được phân tích cú pháp trong `fastgraph / algebra`. *Lưu ý theo mã nguồn:* ngoài `spectrum`, các đại lượng `power_matrix`, `laplacian_matrix`, `triangles`, `trace_A2`, `trace_A3`, `corners_k12` và `is_friendship` luôn được tính tự động trong lần chạy.
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Tự động gọi `\fastgraph_analyze_ensure_group:nn{#1}{matrices}` trước khi đọc ma trận kề $A$ ($n \times n$) theo hệ số nguyên lớn (`BigInt`).
  - Tính chính xác bằng số nguyên lớn: $A^2$, $A^3$, $A^{\text{power}}$ (`power_matrix`, `power_entry.<i>.<j>`, và `power_entry.<u>.<v>`), `trace_A2`, `trace_A3`, số góc 2-cạnh `corners_k12` ($\sum_{v} \binom{\deg(v)}{2}$), số tam giác `triangles` ($\operatorname{Tr}(A^3)/6$ cho đồ thị vô hướng hoặc $\operatorname{Tr}(A^3)/3$ cho đồ thị có hướng), ma trận Laplacian `laplacian_matrix` ($L_{ii} = \deg(v_i) - 2A_{ii}$, $L_{ij} = -A_{ij}$), điều kiện đồ thị tình bạn `is_friendship` ($n \ge 3$ và $(A^2)_{ij} = 1\ \forall i \ne j$).
  - Khi `spectrum=false`, đặt `lambda_max=na`, `lambda_min=na`, `spectrum=na`.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph, amsmath}
\begin{document}
\GraphNew{W1}[preset=windmill:2] % Đồ thị tình bạn F2 (2 tam giác chung tâm c)
\GraphAlgebra{W1}[power=2, spectrum=true, into=algW1]
Số tam giác: \GraphVal{algW1.triangles}; đồ thị tình bạn? \GraphPrint{algW1.is_friendship};
$\lambda_{\max} = \GraphVal{algW1.lambda_max}$.
Ma trận Laplacian: \GraphPrint{algW1.laplacian_matrix}.
\end{document}
```

---

#### `\GraphVal` — Đọc Thuộc tính Thô Khả mở rộng hoàn toàn (Expandable)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `expl3` khả mở rộng hoàn toàn (`\cs_new:Npn \GraphVal #1`, **không dùng** `\NewDocumentCommand`).
  - Cú pháp hỗ trợ:
    - `\GraphVal{<id>.<prop>}`
    - `\GraphVal{<id>.<prop>}` *(khóa duy nhất được hỗ trợ trong dấu ngoặc vuông là `id=...`)*
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<id>`: ID đối tượng đã cam kết (`graph`, đối tượng thuật toán, hình học hoặc bảng chân trị).
  - `<prop>`: Tên trường dữ liệu bên trong đối tượng (có thể chứa dấu chấm phân cấp như `deg.v1`, `dist.s.t`, `trace.1.event`). Khoảng trắng hai đầu quanh `<id>` và `<prop>` được tự động cắt bỏ.
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Truy xuất $O(1)$ trực tiếp từ `\g__fastgraph_obj_<id>_prop` trong giai đoạn mở rộng macro (expandable), nên an toàn tuyệt đối bên trong `\edef`, `\inteval`, `\fpeval`, `\numexpr`, `\ifnum` hoặc làm đối số cho lệnh khác.
  - **Không tự động làm ấm Lazy Cache:** Nếu đối tượng chưa tồn tại, đường dẫn không có dấu chấm, hoặc thuộc tính lười chưa được làm ấm bởi `\GraphAnalyze` / `\GraphPrint` / `\GraphGet`, lệnh **không báo lỗi** mà trả về chuỗi chữ nguyên bản `na`.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{C4}[preset=cycle:4]
Số cạnh gốc: \GraphVal{C4.edge_count};
tăng gấp đôi trong \texttt{inteval}: \inteval{\GraphVal{C4.edge_count} * 2};
chưa warm lazy nên trả về: \GraphVal{C4.spanning_trees}.
\GraphAnalyze{C4}[fields=kirchhoff]
Sau khi warm: \GraphVal{C4.spanning_trees}.
% Kết quả: 4; 8; na. Sau khi warm: 4.
\end{document}
```

---

#### `\GraphPrint` — Định dạng & In Thuộc tính Ra Tài liệu (Tự động Làm ấm Lazy Cache)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphPrint { m O{} }`
  - Cú pháp gọi: `\GraphPrint{<id>.<prop>}[fmt=<kiểu>]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<id>.<prop>`: Đường dẫn thuộc tính hợp lệ. Nếu sai cú pháp không có `.` $\to$ `invalid-property-path`; nếu `<id>` không tồn tại $\to$ `unknown-id`.
  - `fmt=<mode>` (mặc định `auto`): Một trong 9 giá trị `auto | raw | math | frac | dec | path | list | matrix | bool`.
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Trước khi đọc giá trị, nếu `<id>` là `graph`, tự động kích hoạt Lazy Cache cho **20 khóa/tiền tố thuộc tính** (`is_connected`, `component_count`, `is_strongly_connected`, `strong_component_count`, `component*` $\to$ `connectivity`; `is_bipartite`, `odd_cycle`, `bipartition.*` $\to$ `bipartite`; `is_tree` $\to$ `tree`; `bridges`, `articulation_points`, `kappa`, `lambda` $\to$ `cuts`; `is_planar`, `faces_count`, `kuratowski_witness` $\to$ `planar`; `spanning_trees` $\to$ `kirchhoff`; `prufer_code` $\to$ `prufer`; `adj_matrix`, `weight_matrix`, `inc_matrix`, `adj.*`, `weight.*`, `inc.*` $\to$ `matrices`).
  - Quy tắc suy diễn khi `fmt=auto`:
    1. Giá trị là `true`/`false` $\to$ `bool` (`Yes`/`No`).
    2. Tên trường là `path`, `redei_path`, `camion_circuit`, `odd_cycle`, hoặc chứa `path_to.` / `path.` $\to$ `path` (nối bằng `\to`, ánh xạ qua `label.<v>` nếu có).
    3. Tên trường là `adj_matrix`, `weight_matrix`, `inc_matrix`, `laplacian_matrix`, `distance_matrix`, `power_matrix` $\to$ `matrix` (`\begin{pmatrix}...\end{pmatrix}`, đổi `inf`/`-inf` thành $\infty$/$-\infty$, rỗng/`na` thành $\varnothing$).
    4. Tên trường thuộc 14 khóa danh sách (`vertices`, `odd_vertices`, `centers`, `kings`, `bridges`, `articulation_points`, `hall_witness`, `hall_neighbors`, `min_cut`, `max_clique`, `max_independent`, `vertex_cover`, `hull_vertices`, `mono_clique`, `edges`, `edge_ids`, `tree_edges`, `matching_edges`, `duplicate_edges`, `tiling_edges`) $\to$ `list` (in tập `\{...\}` tách bởi `\,`, xử lý được cặp ngoặc `(u,v)` không bị tách nhầm, rỗng/`na` thành $\varnothing$).
    5. Tên trường là `ehrhart` hoặc `ehrhart_interior` $\to$ `math`.
    6. Giá trị chứa `/` $\to$ `frac` (chuyển `p/q` và `-p/q` thành `\frac{p}{q}` / `-\frac{p}{q}`), ngược lại $\to$ `math` (`inf` $\to \infty$, `-inf` $\to -\infty$, `na` $\to$ `---`).
  - Định dạng `dec`: Kiểm tra `inf`/`-inf`/`na`, nếu hữu hạn thì dùng `\fp_eval:n{round(\fastgraph_rat_to_fp:n{<val>}, 4)}`. Định dạng `raw`: xuất nguyên xi danh sách token gốc không bọc `\ensuremath`.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph, amsmath} % Cần amsmath cho \begin{pmatrix} của fmt=matrix
\begin{document}
\GraphNew{G}[vertices={A,B,C}, edges={A--B, B--C}, labels={A=$x_1$, B=$x_2$, C=$x_3$}]
Ma trận kề (tự warm \texttt{matrices}): \GraphPrint{G.adj_matrix};
trung bình bậc dạng phân số: \GraphPrint{G.avg_deg}
và dạng thập phân: \GraphPrint{G.avg_deg}[fmt=dec];
liên thông? \GraphPrint{G.is_connected}.
\end{document}
```

---

#### `\GraphGet` — Sao chép Giá trị Thuộc tính vào Macro Cục bộ

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphGet { m O{} }`
  - Cú pháp gọi: `\GraphGet{<id>.<prop>}[into=\<macro>]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<id>.<prop>`: Đường dẫn thuộc tính hợp lệ.
  - `into=\<macro>` *(bắt buộc)*: Phải là **đúng 1 token là control sequence** (nếu nhiều token hoặc không phải CS báo lỗi `protected-macro-target`).
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Cũng tự động kích hoạt Lazy Cache qua `\__fastgraph_acc_parse_path:nN` tương tự `\GraphPrint`.
  - Bảo vệ an toàn nhân TeX/LaTeX và API gói: từ chối ghi đè 14 tên bị cấm (`def`, `edef`, `gdef`, `xdef`, `let`, `box`, `begin`, `end`, `document`, `section`, `GraphVal`, `GraphNew`, `GraphPrint`, `GraphGet`).
  - Sao chép giá trị nguyên bản (raw) vào macro đích ở **phạm vi nhóm TeX hiện tại** bằng `\tl_set_eq:NN` (không gán toàn cục).
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{K3}[preset=complete:3]
\GraphGet{K3.spanning_trees}[into=\tauKthree] % Tự động warm kirchhoff (= 3)
Số cây khung: \tauKthree; tập đỉnh thô: \texttt{\myVerts}.
\end{document}
```

---

### 4.2. Đặc tả Tầng Lập trình `expl3` Công khai (Low-Level Programmatic APIs)

Mọi ký hiệu công khai ở tầng `expl3` đều nằm dưới không gian tên `\fastgraph_*`, dành cho tác giả gói mở rộng hoặc kịch bản kiểm thử dùng bên trong cặp `\ExplSyntaxOn ... \ExplSyntaxOff`. Toàn bộ **109 ký hiệu** được phân nhóm dưới đây; trong đó nhóm `L4` (16 hàm) và `L6` (19 hàm driver + 2 hàm capture) ánh xạ trực tiếp 1–1 với các lệnh người dùng trình bày ở Mục 4.3–4.5.

#### A. Tầng `L0` — Kernel Toán học Chính xác & Cấu trúc Dữ liệu (`src/fastgraph-kernel.sty`, 35 hàm)

| Phân nhóm | Hàm / Điều kiện Công khai | Tính mở rộng & Quy ước Tham số / Giá trị trả về |
| :--- | :--- | :--- |
| **BigInt** (12) | `\fastgraph_bigint_norm:n` | **Expandable:** Chuẩn hóa chuỗi số nguyên có dấu (bỏ số `0` đầu, `-0` $\to$ `0`). |
| | `\fastgraph_bigint_sign:n` | **Expandable:** Trả về `-1`, `0`, hoặc `1` (có biến thể nội bộ đã nạp sẵn cho `e`). |
| | `\fastgraph_bigint_abs:n` | **Expandable:** Giá trị tuyệt đối BigInt (cũng có biến thể `abs:e`). |
| | `\fastgraph_bigint_neg:n` | **Expandable:** Đảo dấu BigInt (cũng có biến thể `neg:e`). |
| | `\fastgraph_bigint_cmp:nn` | **Expandable:** So sánh `#1` và `#2`, trả về `-1`, `0`, `1` (có biến thể `cmp:ee`). |
| | `\fastgraph_bigint_add:nn` | **Expandable:** Cộng 2 BigInt bất kỳ độ dài (có biến thể `add:ne`, `add:ee`). |
| | `\fastgraph_bigint_sub:nn` | **Expandable:** Trừ `#1 - #2` trên BigInt. |
| | `\fastgraph_bigint_mul:nn` | **Expandable:** Nhân `#1 * #2` (đường nhanh 32-bit hoặc nhân chia đoạn, có `mul:ee`). |
| | `\fastgraph_bigint_udiv:nn` | **Expandable:** Thương nguyên không dấu `#1 / #2`. |
| | `\fastgraph_bigint_umod:nn` | **Expandable:** Số dư không dấu `#1 mod #2`. |
| | `\fastgraph_bigint_divmod:nnNN` | **Protected:** Chia `#1` cho `#2`, lưu thương vào `tl` `#3` và dư vào `tl` `#4`. |
| | `\fastgraph_bigint_gcd:nn` | **Expandable:** Ước chung lớn nhất $\gcd(\lvert\#1\rvert, \lvert\#2\rvert)$ theo Euclid. |
| **BigRat** (11) | `\fastgraph_rat_norm:nn` | **Expandable:** Chuẩn hóa `#1/#2` về `"p"`, `"p/q"` ($q>1$) hoặc `"na"` nếu `#2=0` (có `norm:ee`). |
| | `\fastgraph_rat_if_special:n` | **Expandable Conditional (`p,T,F,TF`):** Đúng nếu chuỗi là `inf`, `-inf`, `na` hoặc `INVALID`. |
| | `\fastgraph_rat_add:nn`, `sub:nn`, `mul:nn`, `div:nn` | **Expandable:** Bốn phép toán trên `BigRat` (hỗ trợ `inf`, `-inf`, chia `0` trả `"na"`; đều có biến thể `:ee`, riêng `add` có `:ne`). |
| | `\fastgraph_rat_neg:n`, `abs:n` | **Expandable:** Đảo dấu và trị tuyệt đối trên `BigRat`. |
| | `\fastgraph_rat_cmp:nn` | **Expandable:** So sánh với thứ tự $-\infty < \text{hữu hạn} < +\infty$; trả `-1, 0, 1` (trả `-2` nếu có `"na"`). |
| | `\fastgraph_rat_to_fp:n` | **Expandable:** Đổi `BigRat` hữu hạn thành biểu thức dấu phẩy động `l3fp`. |
| | `\fastgraph_rat_parse:nN` | **Protected:** Phân tích số nguyên, phân số `p/q`, thập phân hữu hạn (`-12.345` hoặc `-12,345`), `inf`, `-inf`, `na` vào `tl` `#2` (hoặc `"INVALID"`). |
| **Đại số & Đa thức** (2) | `\fastgraph_linalg_det_rat:nN` | **Protected:** Tính định thức ma trận $n \times n$ dạng `{{r11,r12,...},...}` các phần tử `BigRat` bằng khử Gauss chính xác; lưu kết quả vào `tl` `#2`. |
| | `\fastgraph_cyclotomic_reduce:nnNN` | **Protected:** Nhận chu kỳ `k` (`#1`) và danh sách `k` hệ số `{c_0,...,c_{k-1}}` (`#2`) của $P(\omega)$; kiểm tra tính chia hết cho $\Phi_k / (1+\omega+\dots+\omega^{k-1})$, xuất phần dư chuẩn hóa vào `tl` `#3` và boolean vào `#4`. |
| **Min-Heap** (4) | `\fastgraph_heap_clear:` | **Protected:** Xóa sạch heap nhị phân toàn mô-đun hiện tại. |
| | `\fastgraph_heap_if_empty:` | **Expandable Conditional (`p,T,F,TF`):** Đúng khi kích thước heap bằng `0`. |
| | `\fastgraph_heap_push:nnn` | **Protected:** Đẩy khóa kép `{#1 = BigRat weight, #2 = tie int, #3 = payload}` vào heap. |
| | `\fastgraph_heap_pop:NNN` | **Protected:** Lấy phần tử nhỏ nhất ra ba biến: `tl #1` (weight), `int #2` (tie), `tl #3` (payload). |
| **DSU** (4) | `\fastgraph_dsu_init:n` | **Protected:** Khởi tạo cấu trúc Disjoint-Set Union cho `#1` phần tử chỉ số `1..n`. |
| | `\fastgraph_dsu_find:nN` | **Protected:** Tìm đại diện của nút `#1` có nén đường dẫn, gán vào `int #2` (có `find:eN`). |
| | `\fastgraph_dsu_union:nnN` | **Protected:** Hợp nhất `#1` và `#2` (luôn chọn gốc có chỉ số nhỏ hơn để tất định); gán `bool #3 = true` nếu gộp 2 thành phần khác nhau. |
| | `\fastgraph_dsu_format_sets:NN` | **Protected:** Nhận `seq` tên đỉnh `#1`, xuất phân hoạch dạng `"{A,D}, {B,C}"` vào `tl #2`. |
| **PRNG** (2) | `\fastgraph_prng_seed:n` | **Protected:** Khởi hạt cho bộ sinh số giả ngẫu nhiên LCG MINSTD ($X_{t+1} = (48271 X_t + 1) \bmod 2147483647$, đồng nhất mọi engine). |
| | `\fastgraph_prng_next_int:nnN` | **Protected:** Sinh số nguyên ngẫu nhiên trong đoạn `[#1, #2]` lưu vào `int #3`. |

#### B. Tầng `L1` — Phân tích Cú pháp & Điều phối (`src/fastgraph-parser.sty`, 9 hàm)

| Hàm Công khai | Chữ ký & Nhiệm vụ |
| :--- | :--- |
| `\fastgraph_parser_validate_id:nN` | **Protected (có biến thể `:VN`):** Chuẩn hóa khoảng trắng ở `#1`, kiểm tra khớp `[A-Za-z][A-Za-z0-9_\-]*` và không thuộc 8 từ khóa cấm; đặt `bool #2`. |
| `\fastgraph_parser_extract_id_key:nNN` | **Protected:** Quét `clist #1` để tách khóa `id=<val>` vào `tl #2`, các khóa còn lại vào `tl #3` và đặt cờ nội bộ nếu có `id`. |
| `\fastgraph_dispatch_target_keys:nnnN` | **Protected:** Bộ điều phối Dual-Entry dùng chung bởi các lệnh `\NewDocumentCommand ... { m O{} }`: nhận `{CmdName}{#1-pos}{#2-opt}\handler:nn`, tự phân biệt dạng targeted, key-value `id=...`, và chế độ không có ID đối với `degree-sequence`/`score-sequence`/`value`. |
| `\fastgraph_parser_parse_vertices:nNN` | **Protected:** Phân tích danh sách `{A, B/(2,-3/2), ...}` thành `vertex_count`, `vertices`, `vertex.<i>`, `v_idx.<v>`, `coord.<v>.x/y`, `pinned.<v>`, `label.<v>` trong `prop #2`; đặt `bool #3`. |
| `\fastgraph_parser_parse_edges:nnNN` | **Protected (có `:VVNN`):** Phân tích danh sách cạnh `{A--B/w:color, ...}` với `#2 = {{<gid>}{<directed>}{<multigraph>}}`, tự thêm đỉnh thiếu nếu chưa khai báo `vertices`, kiểm tra quy tắc khuyên/song song, lưu vào `prop #3` và đặt `bool #4`. |
| `\fastgraph_parser_parse_matrix:nnnNN` | **Protected (có `:VnVNN`):** Phân tích ma trận `{rows}` ở `#1`, kiểu `{adj|weight}` ở `#2`, tham số `{{gid}{dir}{multi}}` ở `#3` thành tập cạnh trong `prop #4`; kiểm tra ma trận vuông và tính đối xứng nếu vô hướng. |
| `\fastgraph_parser_parse_points:nNN` | **Protected:** Phân tích danh sách điểm 2D có nhãn `{A/(0,0), B/(3/2,4), ...}` vào `prop #2` và đặt `bool #3`. |
| `\fastgraph_parser_parse_labels:nNN` | **Protected (có `:VNN`):** Phân tích `{v1=$x_1$, ...}` để ghi đè các khóa `label.<v>` trong `prop #2` và đặt `bool #3`. |
| `\fastgraph_parser_parse_preset_spec:nNNN` | **Protected:** Chuẩn hóa `:` (catcode 12 $\leftrightarrow$ 11) và tách đặc tả preset (`complete:5`, `bipartite:3,4`, `grid:2x3`, `petersen`) thành `name` (`#2`), `arg1` (`#3`), `arg2` (`#4`). |

#### C. Tầng `L1`/`L2` — Bộ lưu trữ Trạng thái & Dịch vụ Đồ thị (`src/fastgraph-store.sty`, 13 hàm; `src/fastgraph-services.sty`, 4 hàm)

| Gói | Hàm / Điều kiện Công khai | Nhiệm vụ & Giao thức Sử dụng |
| :--- | :--- | :--- |
| **Store** | `\fastgraph_store_get_scratch_handle:N` | **Protected:** Truyền biến token handle chứa `\l__fastgraph_scratch_prop` vào `#1` để các parser điền trực tiếp trong giao dịch. |
| | `\fastgraph_store_if_exists:n` | **Expandable Conditional (`p,T,F,TF`):** Đúng nếu ID `#1` đã đăng ký trong `\g__fastgraph_registry_prop`. |
| | `\fastgraph_store_get_kind:n` | **Expandable:** Trả về chuỗi `kind` của `#1` hoặc `na` nếu chưa tồn tại. |
| | `\fastgraph_store_begin_scratch:nN` | **Protected:** Bắt đầu giao dịch Fail-Before-Commit cho `<id> = #1`: xác thực ID, báo `duplicate-id` nếu đã tồn tại, xóa trắng vùng nháp, đặt `bool #2`. |
| | `\fastgraph_store_scratch_put:nn` | **Protected:** Ghi cặp `<key>=<value>` vào vùng nháp hiện tại (`prop_put:Nxx`). |
| | `\fastgraph_store_scratch_get:nN` | **Protected:** Đọc khóa `<key>` từ vùng nháp vào `tl #2` (trả `na` nếu chưa có). |
| | `\fastgraph_store_abort_scratch:` | **Protected:** Hủy bỏ sạch vùng nháp khi xác thực hoặc tính toán thất bại. |
| | `\fastgraph_store_commit:nn` | **Protected:** Tăng `\g__fastgraph_uid_int`, gán `kind=#2`, `schema_version=2`, `internal_uid`, mặc định `status=ok`, khởi tạo 9 cờ `_lazy_*=false` (nếu `kind=graph`), sao chép vào `\g__fastgraph_obj_<id>_prop`, đăng ký vào registry và xóa vùng nháp. |
| | `\fastgraph_store_get_raw_expandable:nn` | **Expandable:** Tra cứu thô $O(1)$ khóa `#2` trong đối tượng `#1`, trả `na` nếu thiếu. |
| | `\fastgraph_store_get_prop:nnN` | **Protected (có biến thể `:neN`, `:VnN`, `:VeN`, `:VVN`):** Đọc an toàn khóa `#2` từ `#1` vào `tl #3` (trả `na` nếu thiếu). |
| | `\fastgraph_store_put_committed:nnn` | **Protected (có `:nne`, `:nee`):** Ghi bổ sung vào đối tượng đã cam kết `#1` (dùng bởi cơ chế Lazy Cache và `\GraphFromPrufer`). |
| | `\fastgraph_store_verify_result_graph:nnN` | **Protected:** Kiểm tra đối tượng kết quả `#1` có đúng `graph_id = #2` và `graph_uid == internal_uid(#2)` hay không; nếu sai, báo `mismatched-result-graph` và đặt `bool #3 = false`. |
| | `\fastgraph_store_delete:n` | **Protected:** Gỡ bỏ đối tượng `#1` khỏi registry toàn cục và xóa sạch `\g__fastgraph_obj_<id>_prop`. |
| **Services** | `\fastgraph_services_compute_degrees:N` | **Protected:** Tính tức thì `deg.<v>`, `in_deg.<v>`, `out_deg.<v>`, `min_deg`, `max_deg`, `avg_deg`, `degree_sum`, `in_degree_sum`, `out_degree_sum`, `handshake_ok`, `odd_vertices` trên `prop #1` và đặt `_lazy_degrees=true`. |
| | `\fastgraph_services_apply_layout:nnnnN` | **Protected (có `:VVVeN`):** Phân giải `layout` (`#1`), `radius` (`#2`), `spacing` (`#3`), `seed` (`#4`) và ghi tọa độ `coord.<v>.x/y` (bỏ qua các đỉnh đã `pinned=true`) lên `prop #5`. |
| | `\fastgraph_services_trace_init:nN` | **Protected:** Ghi `trace_enabled=#1` (`true|false`) và `trace_count=0` vào `prop #2`. |
| | `\fastgraph_services_trace_add:NnnN` | **Protected (có biến thể `:NneN`, `:nnnN`, `:nneN`):** Tăng `trace_count` trên `prop #1`, ghi `trace.<i>.event=#2` và bung từng cặp `key=val` trong `clist #3` thành `trace.<i>.<key>`; trả chỉ số bước mới vào `int #4`. |

#### D. Tầng `L3`–`L5` — Điểm Vào Lập trình Cốt lõi (`core`, `analyze`, `algebra`, `tree`, `access`, 11 hàm)

| Hàm Công khai | Tệp Định nghĩa | Tác dụng & Đối ứng Lệnh Người dùng |
| :--- | :--- | :--- |
| `\fastgraph_graph_new:nn` | `src/fastgraph-core.sty` | Phần thực thi của `\GraphNew`: `#1 = <id>`, `#2 = <keys>`. |
| `\fastgraph_graph_transform:nn` | `src/fastgraph-core.sty` | Phần thực thi của `\GraphTransform`: `#1 = <graph-id>`, `#2 = <keys>`. |
| `\fastgraph_graph_analyze:nn` | `src/fastgraph-analyze.sty` | Phần thực thi của `\GraphAnalyze`: `#1 = <graph-id hoặc rỗng>`, `#2 = <keys>`. |
| `\fastgraph_analyze_ensure_group:nn` | `src/fastgraph-analyze.sty` | Chỉ chạy tính toán và ghi nhận nhóm lazy `#2` lên đồ thị `#1` nếu `_lazy_#2 != true`. |
| `\fastgraph_algebra_run:nn` | `src/fastgraph-algebra.sty` | Phần thực thi của `\GraphAlgebra`: `#1 = <graph-id>`, `#2 = <keys>`. |
| `\fastgraph_tree_from_prufer:nn` | `src/fastgraph-tree.sty` | Phần thực thi của `\GraphFromPrufer`: `#1 = <tree-id>`, `#2 = <keys>`. |
| `\fastgraph_tree_encode_prufer:nN` | `src/fastgraph-tree.sty` | Mã hóa cây có nhãn `#1` ($n \ge 3$) thành chuỗi chỉ số đỉnh 1-based vào `tl #2` (rỗng nếu $n < 3$). |
| `\fastgraph_query_value:n` | `src/fastgraph-access.sty` | **Expandable (có biến thể `:e`):** Tách `<id>.<prop>` và gọi `\fastgraph_store_get_raw_expandable:nn`; dùng bên trong `\GraphVal`. |
| `\fastgraph_access_read_prop:nNN` | `src/fastgraph-access.sty` | Bộ đọc chuẩn tầng `L5` dùng cho các driver `L6`: nhận `#1 = "<id>.<prop>"`, tự làm ấm Lazy Cache nếu cần, ghi giá trị vào `tl #2` và đặt `bool #3`. |
| `\fastgraph_query_print:nn` | `src/fastgraph-access.sty` | Phần thực thi của `\GraphPrint`: `#1 = "<id>.<prop>"`, `#2 = <print keys>`. |
| `\fastgraph_query_get:nn` | `src/fastgraph-access.sty` | Phần thực thi của `\GraphGet`: `#1 = "<id>.<prop>"`, `#2 = "into=\macro"`. |

> **Ghi chú về các hàm `expl3` tầng `L4` & `L6`:** 16 hàm solver ở tầng `L4` (`\fastgraph_traverse_run:nn`, `\fastgraph_dijkstra_run:nn`, `\fastgraph_floyd_warshall_run:nn`, `\fastgraph_euler_run:nn`, `\fastgraph_hamilton_run:nn`, `\fastgraph_mst_run:nn`, `\fastgraph_matching_run:nn`, `\fastgraph_flow_run:nn`, `\fastgraph_coloring_run:nn`, `\fastgraph_extremal_run:nn`, `\fastgraph_tournament_run:nn`, `\fastgraph_geo_from_points:nn`, `\fastgraph_geo_hull_run:nn`, `\fastgraph_lattice_polygon_run:nn`, `\fastgraph_lattice_farey_run:nn`, `\fastgraph_grid_tile_run:nn`), 19 hàm driver tầng `L6` (`\fastgraph_table_*`, `\fastgraph_explain_euler:nn`, `\fastgraph_proof_box:nn`, `\fastgraph_exam_*`, `\fastgraph_tikz_*`) và 2 hàm capture (`\fastgraph_driver_capture_begin:`, `\fastgraph_driver_capture_end:`) được đặc tả gắn liền trực tiếp với chữ ký và hành vi của từng lệnh tương ứng trong các Mục 4.3–4.5 ngay sau đây.

---

### 4.3. Nhóm Thuật toán Đồ thị (11 Lệnh)

Tất cả 11 lệnh dưới đây thuộc tầng `L4`, đều hỗ trợ **Dual-Entry** (`g o`), bảo vệ đầu ra theo giao dịch **Fail-Before-Commit**, lưu kèm `graph_id` và `graph_uid` (`internal_uid` của đồ thị gốc) để các driver trình bày kiểm tra đồng bộ phiên bản.

#### `\GraphTraverse` — Duyệt Đồ thị theo Bề rộng (BFS) / Bề sâu (DFS) (`kind = traversal`)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphTraverse { m O{} }` | Nội bộ: `\fastgraph_traverse_run:nn {<graph-id>} {<keys>}`
  - Cú pháp gọi: `\GraphTraverse{<id>}[into=<tid>, ...]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<id>`: Đồ thị nguồn (`kind=graph`, chấp nhận cả vô hướng và có hướng).
  - `into=<tid>` *(bắt buộc)*: ID Payload đầu ra.
  - `method=<mode>`: `bfs | dfs` (mặc định `bfs`).
  - `scope=<mode>`: `component | all` (mặc định `component`). Khi là `all`, tiếp tục khởi phát các cây mới từ các đỉnh chưa thăm còn lại theo thứ tự khai báo.
  - `start=<v>`: Đỉnh bắt đầu (tùy chọn; mặc định là đỉnh đầu tiên trong danh sách đỉnh của `<id>`).
  - `trace=<bool>`: Ghi vết từng bước khám phá đỉnh (mặc định `false`).
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Danh sách kề của mỗi đỉnh được sắp tất định theo thứ tự `(v_idx, e_idx)`.
  - Nếu đồ thị rỗng ($n=0$), trả `status=empty`, `order={}`, `roots={}`, `tree_edges={}`, `has_cycle=false`. Ngược lại trả `status=ok`, ghi `method`, `order` (thứ tự thăm), `roots` (danh sách gốc từng cây duyệt), `tree_edges` (tập ID cạnh cây duyệt), `has_cycle` (`true|false`), cùng với từng đỉnh `v`: `parent.<v>`, `parent_edge.<v>`, `depth.<v>` (`0` tại gốc, `inf` nếu không tới được).
  - Khi `trace=true`, ghi nhận sự kiện `discover` gồm `vertex`, `edge`, `frontier` (hàng đợi/ngăn xếp hiện tại) và `visited`.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{G}[vertices={A,B,C,D}, edges={A--B, A--C, B--D, C--D}]
\GraphTraverse{G}[method=bfs, start=A, scope=all, trace=true, into=trv1]
Thứ tự BFS: \GraphPrint{trv1.order}; độ sâu tới D: \GraphVal{trv1.depth.D};
có chu trình? \GraphPrint{trv1.has_cycle}.
\end{document}
```

---

#### `\GraphDijkstra` — Đường đi Ngắn nhất Một nguồn Trọng số Không âm (`kind = dijkstra`)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphDijkstra { m O{} }` | Nội bộ: `\fastgraph_dijkstra_run:nn {<graph-id>} {<keys>}`
  - Cú pháp gọi: `\GraphDijkstra{<id>}[start=<s>, into=<did>, ...]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<id>`: Đồ thị nguồn (`kind=graph`), mọi trọng số cạnh bắt buộc $\ge 0$ (gặp cạnh âm báo ngay `negative-weight-dijkstra`).
  - `start=<s>` *(bắt buộc)*: Đỉnh xuất phát hợp lệ trong `<id>`.
  - `end=<t>` *(tùy chọn)*: Đỉnh đích cần rút gọn truy vấn đơn đích.
  - `trace=<bool>`: Ghi bảng bước cố định đỉnh phục vụ in bảng vết (mặc định `false`).
  - `into=<did>` *(bắt buộc)*: ID Payload đầu ra.
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Sử dụng `fastgraph_heap` (Min-Heap chuẩn hóa bằng `BigRat`, phá hòa tất định theo `v_idx`), nới lỏng chặt khi `d_new < d_v` trên các cung/cạnh ra theo thứ tự khai báo.
  - Mọi đỉnh $v$ được ghi `dist.<v>` (`inf` nếu không tới được), `prev.<v>`, `prev_edge.<v>`, `path_to.<v>`, `edges_to.<v>`, cùng danh sách `settled_order`.
  - Nếu có `end=<t>`: `distance = dist.<t>`; nếu hữu hạn đặt `reachable=true`, `status=ok`, `path=path_to.<t>`, `edge_ids=edges_to.<t>`; nếu `inf` đặt `reachable=false`, `status=unreachable`, `path={}`, `edge_ids={}`. Nếu bỏ qua `end`, đặt `distance=na`, `reachable=true`, `status=ok`, `path={}`, `edge_ids={}`.
  - Khi `trace=true`, ghi sự kiện khởi tạo `init` (`fixed=na`) và mỗi bước cố định đỉnh `settle` (`fixed=<u>`) kèm toàn bộ ảnh chụp `distance.<v>` và `prev.<v>`.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{W}[directed=true, edges={S->A/4, S->B/1, B->A/2, A->T/1, B->T/5}]
\GraphDijkstra{W}[start=S, end=T, trace=true, into=sp1]
Khoảng cách ngắn nhất S $\to$ T: \GraphVal{sp1.distance};
đường đi: \GraphPrint{sp1.path}.
% Kết quả: 4; S -> B -> A -> T.
\end{document}
```

---

#### `\GraphFloydWarshall` — Đường đi Ngắn nhất Mọi cặp & Chu trình Âm (`kind = floyd-warshall`)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphFloydWarshall { m O{} }` | Nội bộ: `\fastgraph_floyd_warshall_run:nn {<graph-id>} {<keys>}`
  - Cú pháp gọi: `\GraphFloydWarshall{<id>}[into=<fid>, trace=<bool>]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<id>`: Đồ thị nguồn (`kind=graph`), hỗ trợ trọng số âm và đa cạnh (khởi tạo giữ cạnh trọng số nhỏ nhất theo thứ tự khai báo).
  - `into=<fid>` *(bắt buộc)*: ID Payload đầu ra.
  - `trace=<bool>`: Ghi trạng thái ma trận khoảng cách sau mỗi đỉnh trung gian `k` (mặc định `false`).
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Chạy $O(n^3)$ qua mọi trung gian $k$, sau đó quét đường chéo chính $d[z][z] < 0$: nếu phát hiện chu trình âm, lan truyền giá trị `-inf` cho mọi cặp đi qua $z$, đặt `has_negative_cycle=true`, `status=negative-cycle`, và `diameter=na`, `radius=na`, `centers={}`.
  - Nếu không có chu trình âm (`status=ok`), tính `distance_matrix`, từng ô `dist.<u>.<v>`, `path.<u>.<v>`, `edges.<u>.<v>`, cùng bán kính `radius`, đường kính `diameter` và danh sách tâm `centers` (các đỉnh có độ lệch tâm bằng `radius`).
  - Trace gồm `init`, từng bước `pivot` (`pivot=<v_k>, matrix={...}`) và `mark-negative-cycle` (nếu có).
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph, amsmath}
\begin{document}
\GraphNew{P4}[preset=path:4]
\GraphFloydWarshall{P4}[into=fw1]
Đường kính P4: \GraphVal{fw1.diameter}; bán kính: \GraphVal{fw1.radius};
tâm đồ thị: \GraphPrint{fw1.centers}.
Ma trận khoảng cách: \GraphPrint{fw1.distance_matrix}.
\end{document}
```

---

#### `\GraphEuler` — Chu trình / Đường đi Euler & Bài toán Người đưa thư Trung Hoa (`kind = euler`)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphEuler { m O{} }` | Nội bộ: `\fastgraph_euler_run:nn {<graph-id>} {<keys>}`
  - Cú pháp gọi: `\GraphEuler{<id>}[into=<eid>, ...]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<id>`: Đồ thị nguồn (`kind=graph`, cho phép đa cạnh và khuyên).
  - `into=<eid>` *(bắt buộc)*: ID Payload đầu ra.
  - `algorithm=<alg>`: `hierholzer | fleury` (mặc định `hierholzer`). Khóa `fleury` chỉ chấp nhận đồ thị vô hướng (`incompatible-algorithm-option` nếu đồ thị có hướng).
  - `start=<v>`: Đỉnh xuất phát ưu tiên (nếu có cạnh mà đỉnh `start` có bậc $0$ hoặc không hợp lệ theo tính chẵn/lẻ sẽ được kiểm tra chặt).
  - `chinese-postman=<bool>`: Giải bài toán Người đưa thư Trung Hoa (ghép cặp đỉnh bậc lẻ cực tiểu để nhân đôi đường đi ngắn nhất). Chỉ hỗ trợ đồ thị **vô hướng** + `algorithm=hierholzer` + trọng số cạnh không âm (mặc định `false`).
  - `odd-limit=<int>`: Giới hạn số đỉnh bậc lẻ tối đa cho bộ giải ghép cặp chính xác (mặc định `16`).
  - `trace=<bool>`: Ghi vết từng bước thuật toán (mặc định `false`).
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Phân loại đồ thị thành `status = euler-circuit | euler-path | non-eulerian` với nguyên nhân tường minh `reason = empty | trivial | disconnected | balanced | open-trail | degree-mismatch`. Ghi `odd_count`, `odd_vertices`, `start`, `end`, `path`, `edge_ids`, và chi tiết từng bước đi `walk_count` + `walk.<i>.from/to/edge/copy`.
  - Cụm Chinese Postman ghi `postman_status` (`na | disconnected | limit-exceeded | optimal`), `base_weight`, `extra_weight`, `weight`, `matching`, `duplicate_edges`.
  - Trace: `match` (cho Chinese Postman: `pair, cost, duplicated_edges`); `push`/`pop`/`finalize` (Hierholzer: `vertex, edge, copy, stack, walk`); `test-edge`/`take-edge` (Fleury: `vertex, edge, is_bridge, remaining_count, decision`).
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{K4}[preset=complete:4] % K4 có 4 đỉnh bậc lẻ (bậc 3) -> cần Chinese Postman
\GraphEuler{K4}[algorithm=hierholzer, chinese-postman=true, trace=true, into=eul1]
Trạng thái gốc: \GraphVal{eul1.status};
Chinese Postman: \GraphVal{eul1.postman_status}, tổng trọng số = \GraphVal{eul1.weight}.
\end{document}
```

---

#### `\GraphHamilton` — Chu trình / Đường đi Hamilton & TSP Nhánh Cận (`kind = hamilton`)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphHamilton { m O{} }` | Nội bộ: `\fastgraph_hamilton_run:nn {<graph-id>} {<keys>}`
  - Cú pháp gọi: `\GraphHamilton{<id>}[into=<hid>, ...]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<id>`: Đồ thị nguồn (`kind=graph`).
  - `into=<hid>` *(bắt buộc)*: ID Payload đầu ra.
  - `type=<t>`: `circuit | path | longest-path` (mặc định `circuit`).
  - `optimize=<opt>`: `none | min-weight | max-weight` (mặc định `none`). Dùng `min-weight`/`max-weight` để tối ưu tổng trọng số (TSP) hoặc `type=longest-path` cho đường đi sơ cấp dài nhất.
  - `check-criteria=<bool>`: Kiểm tra đồng thời điều kiện đủ Dirac và Ore (mặc định `true`).
  - `start=<v>`: Đỉnh bắt đầu cố định (tùy chọn).
  - `vertex-limit=<int>`: Ngưỡng số đỉnh tối đa cho tìm kiếm chính xác (mặc định `12`).
  - `search-limit=<int>`: Ngân sách trạng thái quay lui tối đa (mặc định `200000`).
  - `trace=<bool>`: Ghi vết `try`, `backtrack`, `solution` (mặc định `false`).
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Kiểm tra tự động hai điều kiện đủ cổ điển `satisfies_dirac` và `satisfies_ore`. Nếu $n > \text{vertex-limit}$ hoặc vượt quá `search-limit`, dừng ngay và trả `status=limit-exceeded`, `path={}`, `edge_ids={}`, `weight=na`, `optimal=false`, `longest_length=na`.
  - Ngược lại trả `status = found | not-found`, ghi `states_visited`, `optimal`, `weight`, `longest_length`, `path`, `edge_ids`.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{TSP}[vertices={A,B,C,D}, edges={A--B/2, B--C/3, C--D/1, D--A/4, A--C/5, B--D/2}]
\GraphHamilton{TSP}[type=circuit, optimize=min-weight, start=A, into=tsp1]
Trạng thái: \GraphVal{tsp1.status}; tổng trọng số nhỏ nhất: \GraphVal{tsp1.weight};
chu trình: \GraphPrint{tsp1.path}.
\end{document}
```

---

#### `\GraphMST` — Cây / Rừng Khung Cực tiểu hoặc Cực đại (`kind = mst`)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphMST { m O{} }` | Nội bộ: `\fastgraph_mst_run:nn {<graph-id>} {<keys>}`
  - Cú pháp gọi: `\GraphMST{<id>}[into=<mid>, ...]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<id>`: Đồ thị **vô hướng** (`kind=graph`). Đồ thị có hướng phát sinh lỗi `incompatible-algorithm-option`.
  - `into=<mid>` *(bắt buộc)*: ID Payload đầu ra.
  - `algorithm=<alg>`: `kruskal | prim` (mặc định `kruskal`).
  - `mode=<m>`: `min | max` (mặc định `min`).
  - `forest=<bool>`: Cho phép tìm rừng khung trên đồ thị không liên thông (mặc định `false`).
  - `start=<v>`: Đỉnh xuất phát cho Prim (chỉ hợp lệ khi `algorithm=prim`, ngược lại báo `incompatible-algorithm-option`).
  - `trace=<bool>`: Ghi vết từng cạnh xét (mặc định `false`).
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Kruskal dùng DSU và sắp cạnh theo trọng số `BigRat` (phá hòa theo thứ tự khai báo `e_idx`); Prim dùng Min-Heap mở rộng qua tất cả thành phần liên thông (tạo rừng khung nếu không liên thông).
  - Trả `status` trong `{empty, tree, forest, disconnected}`, `component_count`, `edge_ids`, `weight`.
  - Trace: Kruskal ghi `reject-loop`, `accept`, `reject-cycle` (`edge, weight, sets_before, sets, total`); Prim ghi `root`, `reject-internal`, `accept` (`edge, vertex, weight, selected, total`).
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{G}[vertices={A,B,C,D}, edges={A--B/1, B--C/3, C--D/2, D--A/4, A--C/2}]
\GraphMST{G}[algorithm=kruskal, mode=min, trace=true, into=mst1]
Trạng thái: \GraphVal{mst1.status}; tổng trọng số = \GraphVal{mst1.weight};
cạnh chọn: \GraphPrint{mst1.edge_ids}.
\end{document}
```

---

#### `\GraphMatching` — Cặp ghép Cực đại Hai phía, Phủ Đỉnh Kőnig & Chứng từ Hall (`kind = matching`)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphMatching { m O{} }` | Nội bộ: `\fastgraph_matching_run:nn {<graph-id>} {<keys>}`
  - Cú pháp gọi: `\GraphMatching{<id>}[into=<mid>, ...]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<id>`: Đồ thị nguồn (`kind=graph`) phải có cấu trúc hai phía (bipartite), nếu không báo lỗi `not-bipartite`.
  - `into=<mid>` *(bắt buộc)*: ID Payload đầu ra.
  - `left={<u1>,...}`, `right={<v1>,...}`: Chỉ định tường minh hai tập đỉnh phân hoạch $X$ và $Y$ (tùy chọn; nếu bỏ qua cả hai sẽ tự phân hoạch bằng nhóm lazy `bipartite`).
  - `verify-hall=<bool>`: Kiểm tra điều kiện Hall và trích xuất nhân chứng vi phạm $S^*$ (mặc định `true`).
  - `vertex-cover=<bool>`: Tính phủ đỉnh cực tiểu Kőnig (mặc định `true`).
  - `trace=<bool>`: Ghi vết đường tăng và tập vi phạm Hall (mặc định `false`).
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Tìm cặp ghép cực đại bằng đường tăng ngắn nhất BFS qua `X` và `Y`.
  - Xây dựng phủ đỉnh cực tiểu theo định lý Kőnig: $\text{VC} = (X \setminus Z_X) \cup Z_Y$ (với $Z$ là tập đỉnh đạt được qua đường xen kẽ từ các đỉnh chưa ghép của $X$) và kiểm tra điều kiện hôn nhân Hall trên $X$.
  - Trả `status=ok`, `size`, `matching_edges`, `vertex_cover`, `hall_satisfied` (`true|false`), `hall_witness` ($S^*$), `hall_neighbors` ($N(S^*)$), `hall_defect` ($\lvert S^*\rvert - \lvert N(S^*)\rvert$). Trace gồm `augment-path` và `hall-witness`.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{B}[preset={bipartite:3,3}]
\GraphMatching{B}[into=mat1]
Cặp ghép cực đại: \GraphVal{mat1.size}; thỏa điều kiện Hall? \GraphPrint{mat1.hall_satisfied};
phủ đỉnh Kőnig: \GraphPrint{mat1.vertex_cover}.
\end{document}
```

---

#### `\GraphFlow` — Luồng Cực đại Edmonds–Karp, Lát cắt Cực tiểu & Đường đi Độc lập Menger (`kind = flow`)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphFlow { m O{} }` | Nội bộ: `\fastgraph_flow_run:nn {<graph-id>} {<keys>}`
  - Cú pháp gọi: `\GraphFlow{<id>}[source=<s>, sink=<t>, into=<fid>, ...]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<id>`: Mạng nguồn (`kind=graph`), mọi trọng số cạnh dùng làm dung lượng và bắt buộc $\ge 0$ (`negative-capacity` nếu âm).
  - `source=<s>` *(bắt buộc)*, `sink=<t>` *(bắt buộc)*: Hai đỉnh khác nhau thuộc `<id>`.
  - `mode=<m>`: `max-flow | edge-disjoint | vertex-disjoint` (mặc định `max-flow`). Với `mode=vertex-disjoint`, thuật toán tách mọi đỉnh trung gian $v \notin \{s,t\}$ thành cung nội bộ $v_{\text{in}} \to v_{\text{out}}$ dung lượng `1` để tính số đường đi độc lập đỉnh theo định lý Menger và tập đỉnh cắt cực tiểu.
  - `trace=<bool>`: Ghi vết từng đường tăng và lát cắt cuối (mặc định `false`).
  - `into=<fid>` *(bắt buộc)*: ID Payload đầu ra.
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Chạy Edmonds–Karp trên đồ thị thặng dư theo số học hữu tỉ chính xác `BigRat`. Trích xuất tập đạt được $S_{\text{reach}}$ trên mạng thặng dư cuối cùng để thu được `min_cut` (các ID cạnh cắt trong chế độ `max-flow`/`edge-disjoint`, hoặc các đỉnh cắt cùng cạnh trực tiếp $s\to t$ nếu có trong chế độ `vertex-disjoint`), đồng thời phân rã luồng thành `path_count` đường đi trong `disjoint_paths` (phân cách giữa các đường bởi `;`).
  - Trace gồm `augment-path` và `min-cut` (các khóa `path, delta, matching_size, flow_total, witness_set`).
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{M}[directed=true, edges={S->A/5, S->B/4, A->B/2, A->T/3, B->T/6}]
\GraphFlow{M}[source=S, sink=T, mode=max-flow, trace=true, into=flw1]
Luồng cực đại = \GraphVal{flw1.max_flow}; lát cắt cực tiểu = \GraphPrint{flw1.min_cut}.
% Kết quả: 7; {e1, e2} hoặc lát cắt tương ứng S-t.
\end{document}
```

---

#### `\GraphColoring` — Tô màu Đỉnh, Tô 5 màu Đồ thị Phẳng (Kempe) & Ramsey Cạnh (`kind = coloring`)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphColoring { m O{} }` | Nội bộ: `\fastgraph_coloring_run:nn {<graph-id>} {<keys>}`
  - Cú pháp gọi: `\GraphColoring{<id>}[into=<cid>, ...]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<id>`: Đồ thị nguồn (`kind=graph`), xử lý trên đồ thị nền đơn vô hướng.
  - `into=<cid>` *(bắt buộc)*: ID Payload đầu ra.
  - `mode=<m>`: `vertex | planar-5color | edge-ramsey` (mặc định `vertex`).
  - `algorithm=<alg>`: `greedy | dsatur | exact` (mặc định `dsatur`; dùng trong `mode=vertex`). `exact` dùng nhánh cận Brown–Brelaz khởi đầu bởi cận trên DSATUR để tìm đúng sắc số $\chi(G)$.
  - `max-colors=<int>`: Ngưỡng số màu tối đa cho phép (tùy chọn).
  - `ramsey-target={s,t}`: Cặp bậc clique cần tìm cho màu 1 ($K_s$) và màu 2 ($K_t$) khi `mode=edge-ramsey` (mặc định `{3, 3}`).
  - `search-limit=<int>`: Giới hạn trạng thái nhánh cận (mặc định `200000`).
  - `trace=<bool>`: Ghi vết chọn đỉnh, gán màu, quay lui và hoán đổi dây chuyền Kempe (mặc định `false`).
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - `planar-5color`: Kiểm tra sơ bộ tính phẳng (nếu thất bại báo `not-planar-operation`), tìm thứ tự khử đỉnh bậc $\le 5$ và tô ngược; nếu đỉnh cần tô gặp đủ cả 5 màu quanh lân cận, thực thi hoán đổi dây chuyền Kempe (`kempe-swap`).
  - `edge-ramsey`: Phân chia 2 màu cạnh (nếu đồ thị có màu thứ 2 tường minh, màu 1 = màu đầu tiên, màu 2 = màu thứ hai; nếu không, màu 1 = tập cạnh của $G$, màu 2 = phần bù $\bar{G}$) và tìm $K_s$ ở màu 1 hoặc $K_t$ ở màu 2 (`has_monochromatic`, `mono_clique`).
  - Trả `status` trong `{colored, impossible, heuristic-failed, limit-exceeded, ok}`, `optimal`, `states_visited`, `color_count`, `color.<v>`. Trace ghi `assign`, `select`, `backtrack`, `kempe-swap` với `vertex, color, assignments, chain_colors, chain_vertices`.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{Pet}[preset=petersen]
\GraphColoring{Pet}[mode=vertex, algorithm=exact, into=col1]
Sắc số $\chi(\text{Petersen}) = \GraphVal{col1.color_count}$
(tối ưu? \GraphPrint{col1.optimal}).
% Kết quả: 3 (Yes).
\end{document}
```

---

#### `\GraphExtremal` — Đồ thị Cực trị: Clique, Tập Độc lập, Cấm $H$-con & Max-Cut (`kind = extremal`)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphExtremal { m O{} }` | Nội bộ: `\fastgraph_extremal_run:nn {<graph-id>} {<keys>}`
  - Cú pháp gọi: `\GraphExtremal{<id>}[into=<exid>, ...]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<id>`: Đồ thị nguồn (`kind=graph`).
  - `into=<exid>` *(bắt buộc)*: ID Payload đầu ra.
  - `forbidden=<spec>`: `none | C4 | K<r>` với $r \ge 2$ (mặc định `K3`). Nếu sai cú pháp hoặc $r<2$ báo `incompatible-algorithm-option`.
  - `clique=<bool>`: Bật/tắt tìm `omega`/`max_clique` và `alpha`/`max_independent` (mặc định `true`).
  - `max-cut=<bool>`: Bật/tắt giải bài toán lát cắt lớn nhất (mặc định `false`).
  - `search-limit=<int>`: Giới hạn số trạng thái tìm kiếm (mặc định `200000`).
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Tính theo cờ bật: số clique $\omega(G)$ (`omega`, `max_clique`), số độc lập $\alpha(G)$ (`alpha`, `max_independent`), kiểm tra đồ thị con cấm `forbidden` (`is_forbidden_free`, `forbidden_witness`), các cận lý thuyết (`mantel_bound` = $\lfloor n^2/4 \rfloor$, `turan_bound` khi `forbidden=K<r>`, `zarankiewicz_bound` khi `forbidden=C4`), và khi `max-cut=true` tính Max-Cut (`max_cut_value`, `max_cut_part1`, `max_cut_part2`: chạy nhánh cận chính xác khi $n \le 16$, chuyển sang tìm kiếm lật địa phương khi $n > 16$).
  - Trả `status = ok | limit-exceeded`.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{C5}[preset=cycle:5]
\GraphExtremal{C5}[forbidden=K3, max-cut=true, into=ext1]
$\omega(C_5)=\GraphVal{ext1.omega}$, $\alpha(C_5)=\GraphVal{ext1.alpha}$,
không chứa tam giác? \GraphPrint{ext1.is_forbidden_free},
Max-Cut = \GraphVal{ext1.max_cut_value}.
\end{document}
```

---

#### `\GraphTournament` — Đồ thị Giải đấu, Định lý Landau, Rédei, Camion & 2-Kings (`kind = tournament`)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphTournament { m O{} }` | Nội bộ: `\fastgraph_tournament_run:nn {<graph-id hoặc rỗng>} {<keys>}`
  - Chế độ 1 (kiểm tra dãy điểm theo Landau, **không có ID đồ thị**): `\GraphTournament[score-sequence={<s_1,...>}, into=<tid>]`
  - Chế độ 2 (phân tích đồ thị giải đấu): `\GraphTournament{<id>}[into=<tid>, ...]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `score-sequence={<s_1,...>}`: Dãy điểm số nguyên để kiểm tra điều kiện Landau (cấm truyền kèm ID đồ thị).
  - `find-kings=<bool>`: Tìm tất cả đỉnh 2-king (từ $u$ đi tới mọi $v$ trong $\le 2$ bước; mặc định `true`).
  - `count-triples=<bool>`: Đếm số bộ ba chu trình 3-cạnh và giá trị cực đại lý thuyết (mặc định `true`).
  - `redei-path=<bool>`: Xây dựng đường đi Hamilton Rédei (`redei_path`) và chu trình Hamilton Camion (`camion_circuit` khi liên thông mạnh và $n \ge 3$; mặc định `true`).
  - `into=<tid>` *(bắt buộc)*: ID Payload đầu ra.
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Ở Chế độ 1: kiểm tra điều kiện tổng tiền tố Landau $\sum_{i=1}^k s_{(i)} \ge \binom{k}{2}$ và $\sum s_i = \binom{n}{2}$, tính `cyclic_triples` từ công thức $\binom{n}{3} - \sum \binom{s_i}{2}$ và `max_cyclic_triples`; đặt `graph_id=na`, `graph_uid=na`, `redei_path=na`, `camion_circuit=na`, `kings={}`.
  - Ở Chế độ 2: xác minh tiên đề giải đấu giữa mọi cặp đỉnh khác nhau (có đúng 1 cung, vi phạm báo `not-tournament`), rồi xuất đầy đủ `scores`, `is_landau_valid`, `kings`, `cyclic_triples`, `max_cyclic_triples`, `redei_path`, `camion_circuit`. Giá trị `status` là `valid` hoặc `invalid`.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
% Chế độ 1: Kiểm tra dãy điểm Landau
\GraphTournament[score-sequence={2,2,1,1}, into=trnSeq]
Dãy (2,2,1,1) hợp lệ? \GraphPrint{trnSeq.is_landau_valid};
số bộ ba chu trình = \GraphVal{trnSeq.cyclic_triples}.

% Chế độ 2: Phân tích đồ thị giải đấu T5
\GraphNew{T5}[preset=tournament:5]
\GraphTournament{T5}[into=trnG]
Đường Rédei: \GraphPrint{trnG.redei_path}; 2-kings: \GraphPrint{trnG.kings}.
\end{document}
```

---

### 4.4. Nhóm Hình học Rời rạc, Lưới Nguyên & Lát gạch (5 Lệnh)

Nhóm lệnh này xây dựng trực tiếp các đối tượng độc lập bằng ID mục tiêu ở vị trí thứ nhất (`{<id>}` hoặc `id=<id>`) mà **không yêu cầu** khóa `into=`.

#### `\GraphFromPoints` — Tạo Đồ thị Hình học từ Tập Điểm Phẳng (`kind = graph`)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphFromPoints { m O{} }` | Nội bộ: `\fastgraph_geo_from_points:nn {<graph-id>} {<keys>}`
  - Cú pháp gọi: `\GraphFromPoints{<graph-id>}[points={<A/(x,y), ...>}, ...]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<graph-id>`: ID đồ thị mới cần tạo.
  - `points={<p1/(x1,y1), p2/(x2,y2), ...>}` *(bắt buộc)*: Tọa độ hỗ trợ số nguyên, phân số và thập phân `BigRat`.
  - `mode=<m>`: `diameter | unit-distance | threshold | convex-hull | triangulation` (mặc định `diameter`).
  - `threshold=<rat>`: Ngưỡng bán kính $R > 0$ cho chế độ `unit-distance` hoặc `threshold` (mặc định `1`).
  - `tol=<rat>`: Sai số bình phương khoảng cách $\ge 0$ (mặc định `0`).
  - `labels={<p1=$...$, ...>}`: Nhãn hiển thị tùy chỉnh cho đỉnh.
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Khởi tạo một đồ thị vô hướng không trọng số với `layout=custom` (tọa độ mỗi điểm tự động được ghim `pinned.<v>=true`):
    - `diameter`: Nối mọi cặp có $d^2 \in [d_{\max}^2 - \text{tol},\ d_{\max}^2 + \text{tol}]$.
    - `unit-distance`: Nối mọi cặp có $d^2 \in [\text{threshold}^2 - \text{tol},\ \text{threshold}^2 + \text{tol}]$.
    - `threshold`: Nối mọi cặp có $0 < d^2 \le \text{threshold}^2 + \text{tol}$.
    - `convex-hull`: Nối các cạnh dọc theo vành bao lồi ngược chiều kim đồng hồ.
    - `triangulation`: Quét tăng dần tạo tam giác hóa chính xác bằng định thức dấu `BigRat`.
  - Tính tức thì các chỉ số bậc và cam kết thành đối tượng `kind=graph` hoàn chỉnh (có thể truyền trực tiếp cho `\GraphAnalyze`, `\GraphColoring`, `\GraphDraw` và mọi lệnh giải thuật đồ thị khác).
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphFromPoints{TriPts}[
  points    = {A/(0,0), B/(2,0), C/(1,2), D/(1,1)},
  mode      = triangulation
]
Đồ thị tam giác hóa có \GraphVal{TriPts.edge_count} cạnh và \GraphVal{TriPts.vertex_count} đỉnh.
\end{document}
```

---

#### `\GraphConvexHull` — Bao lồi 2D, Rotating Calipers, Jung, Lune & Reuleaux (`kind = convex-hull`)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphConvexHull { m O{} }` | Nội bộ: `\fastgraph_geo_hull_run:nn {<hull-id>} {<keys>}`
  - Cú pháp gọi: `\GraphConvexHull{<hull-id>}[points={<...>}, ...]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<hull-id>`: ID Payload bao lồi sẽ được tạo.
  - `points={<p1/(x1,y1), ...>}` *(bắt buộc)*: Danh sách điểm 2D `BigRat`.
  - `algorithm=<alg>`: `graham | jarvis` (mặc định `graham`).
  - `calipers=<bool>`: Tính đường kính tập điểm & các cặp đối cực bằng Rotating Calipers $O(h)$ (mặc định `true`).
  - `jung=<bool>`: Tìm hình tròn bao nhỏ nhất $B(c, R)$ qua mọi bộ 2–3 điểm bao lồi và kiểm tra bất đẳng thức Jung (mặc định `false`).
  - `lune=<bool>`, `reuleaux=<bool>`: Tính hai tâm giao lune (`lune_center_a/b`, `lune_radius`) và chu vi/diện tích hình Reuleaux (`reuleaux_area`, `reuleaux_perimeter`) (mặc định `false`).
  - `trace=<bool>`: Ghi vết các bước Graham/Jarvis và Calipers (mặc định `false`).
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Tìm các đỉnh bao lồi xếp ngược chiều kim đồng hồ bắt đầu từ điểm thấp nhất theo $(y, x)$ (`hull_vertices`, `hull_count`, `point_count`, `point.<i>`).
  - Tính diện tích `area`, chu vi `perimeter`, và khi bật cờ tương ứng thì điền `diameter`, `diameter_sq`, `diameter_pair`, `antipodal_pairs`, cụm `jung_*`, `lune_*`, `reuleaux_*`. Khi `trace=true`, ghi nhận `hull-push`, `hull-pop`, `caliper-pair`.
  - *Lưu ý phiên bản `v2.0.0` (`src/fastgraph-geo.sty`):* Trong nhánh xử lý hai cạnh đối song song của Rotating Calipers (`calipers=true`), nếu một đỉnh đối cực có chỉ số đầu vào lớn hơn `hull_count` (ví dụ có điểm nằm trong đứng trước đỉnh bao lồi cuối), thanh ghi tạm dùng chung có thể bị ghi đè gây lỗi TeX `\__int_sep:` (xem thêm Mục 8).
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphConvexHull{CH}[
  points   = {A/(0,0), B/(4,0), C/(2,3), D/(2,1)},
  calipers = true,
  jung     = true
]
Bao lồi: \GraphPrint{CH.hull_vertices}; diện tích = \GraphVal{CH.area};
đường kính$^2$ = \GraphVal{CH.diameter_sq}; tâm Jung = (\GraphVal{CH.jung_center_x}, \GraphVal{CH.jung_center_y}).
\end{document}
```

---

#### `\GraphLatticePolygon` — Định lý Pick, Đa thức Ehrhart & Định lý Minkowski (`kind = lattice-polygon`)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphLatticePolygon { m O{} }` | Nội bộ: `\fastgraph_lattice_polygon_run:nn {<poly-id>} {<keys>}`
  - Cú pháp gọi: `\GraphLatticePolygon{<poly-id>}[vertices={(x1,y1), (x2,y2), ...}, ...]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<poly-id>`: ID Payload đa giác nguyên sẽ được tạo.
  - `vertices={(x1,y1), (x2,y2), ...}` *(bắt buộc)*: Danh sách đỉnh **tọa độ nguyên** theo thứ tự biên đa giác (không cần gán tên nhãn đỉnh; sai định dạng hoặc số lượng đỉnh $< 3$ báo lỗi `invalid-matrix-shape`).
  - `ehrhart=<bool>`: Tính đa thức Ehrhart $L_P(t) = S t^2 + \frac{B}{2}t + 1$ và $L_{P^\circ}(t)$ (mặc định `true`).
  - `list-points=<bool>`: Liệt kê tọa độ điểm nguyên trên biên (`boundary_points`, ngưỡng mỗi cạnh $g_k \le 2000$) và bên trong (`interior_points` bằng winding number nguyên khi hộp bao $\le 4000$; mặc định `true`).
  - `minkowski-check=<bool>`: Kiểm tra điều kiện định lý Minkowski (lồi, đối xứng tâm qua gốc $(0,0)$, $S \ge 4$; mặc định `false`).
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Tính chính xác bằng số nguyên: `area` (Shoelace), `boundary` ($B = \sum \gcd(\lvert\Delta x\rvert, \lvert\Delta y\rvert)$), `interior` ($I = (2S - B + 2)/2$), tọa độ từng đỉnh `v.<i>.x/y`, hộp bao `xmin..ymax`, đa thức `ehrhart`, `ehrhart_interior`, và chứng từ Minkowski `minkowski_holds`, `minkowski_point`.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphLatticePolygon{LP}[vertices={(0,0), (4,0), (4,3), (0,3)}, ehrhart=true]
Diện tích Pick $S = \GraphVal{LP.area}$, biên $B = \GraphVal{LP.boundary}$,
trong $I = \GraphVal{LP.interior}$, Ehrhart: $\GraphVal{LP.ehrhart}$.
% Kết quả: S = 12, B = 14, I = 6, Ehrhart: 12 t^2 + 7 t + 1.
\end{document}
```

---

#### `\GraphFarey` — Dãy Farey, Cây Stern–Brocot & Số Frobenius–Sylvester (`kind = farey`)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphFarey { m O{} }` | Nội bộ: `\fastgraph_lattice_farey_run:nn {<id>} {<keys>}`
  - Cú pháp gọi: `\GraphFarey{<id>}[<một-khóa-chế-độ>]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<id>`: ID Payload đầu ra.
  - Phải chọn **đúng 1** trong 3 khóa sau (bỏ trống hoặc truyền $>1$ báo `incompatible-algorithm-option`):
    - `order=<int>`: Sinh dãy phân số Farey $F_n$ trên $[0,1]$ với mẫu $\le n$.
    - `stern-brocot-depth=<int>` ($1 \le d \le 6$): Xây dựng cây nhị phân Stern–Brocot độ sâu $d$ cùng cấu trúc đỉnh/cạnh đồ thị để có thể vẽ trực tiếp bằng TikZ.
    - `frobenius={a,b}`: Cặp hai số nguyên dương nguyên tố cùng nhau $\ge 2$; tính bài toán đồng xu Frobenius–Sylvester.
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Khi dùng `order`: ghi `mode=order`, `order`, `sequence`, `count`.
  - Khi dùng `stern-brocot-depth`: ngoài `mode=stern-brocot`, `order`, `sequence`, `count`, còn sinh thêm các khóa chuẩn của cây đồ thị (`directed=false`, `vertex_count`, `edge_count`, `vertices`, `edges`, `vertex.<i>`, `v_idx.<v>`, `label.<v>`, `edge.e<i>.from/to/weight`, `tree_edges`) cho phép truyền thẳng vào `\GraphDrawTree`.
  - Khi dùng `frobenius={a,b}`: tính `frobenius_a`, `frobenius_b`, `frobenius_number` $= ab - a - b$, và `missing_count` $= \frac{(a-1)(b-1)}{2}$.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphFarey{F5}[order=5]
Dãy Farey $F_5$ có \GraphVal{F5.count} phân số: \texttt{\GraphVal{F5.sequence}}.

\GraphFarey{McNug}[frobenius={6,11}]
Số Frobenius $g(6,11) = \GraphVal{McNug.frobenius_number}$
(có \GraphVal{McNug.missing_count} số không biểu diễn được).
% Kết quả: g(6,11) = 49 (25 số).
\end{document}
```

---

#### `\GraphGridTile` — Lát gạch Bàn cờ Khuyết Ô (Bất biến & Cặp ghép) (`kind = grid-tile`)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphGridTile { m O{} }` | Nội bộ: `\fastgraph_grid_tile_run:nn {<board-id>} {<keys>}`
  - Cú pháp gọi: `\GraphGridTile{<board-id>}[rows=<r>, cols=<c>, ...]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<board-id>`: ID Payload bàn cờ (`kind=grid-tile`, truyền trực tiếp được cho `\GraphDrawGrid`).
  - `rows=<int>` *(bắt buộc, $>0$)*, `cols=<int>` *(bắt buộc, $>0$)*: Số hàng và số cột.
  - `holes={(r1,c1), (r2,c2), ...}`: Tọa độ 1-based của các ô khuyết (ngoài phạm vi $[1,\text{rows}]\times[1,\text{cols}]$ báo `incompatible-algorithm-option`). **Lưu ý bọc ngoặc nhọn** quanh toàn bộ danh sách để giữ nguyên các cặp tọa độ.
  - `tile=<spec>`: `1x<k>` (với $k \ge 2$, ví dụ `1x2`, `1x3`) hoặc `L-tromino` (mặc định `1x2`).
  - `invariant=<mode>`: `auto | chessboard | complex-roots | none` (mặc định `auto`).
  - `solve=<bool>`: Nếu `true` (mặc định) và `tile=1x2` vượt qua mọi bất biến, tự gọi thuật toán cặp ghép hai phía để tìm cách lát cụ thể hoặc nhân chứng không lát được.
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Thực hiện kiểm tra tuần tự khi `invariant != none`:
    1. Kiểm tra chia hết diện tích $\to$ `tileable=false`, `reason=area-not-divisible`.
    2. Bất biến tô 2 màu bàn cờ (khi `invariant=chessboard` hoặc `auto` + `1x2`) $\to$ `tileable=false`, `reason=chessboard-imbalance`.
    3. Bất biến vành cyclotomic rễ đơn vị trên cả đường chéo chính và đường chéo phụ cho thanh `1x<k>` $\to$ `tileable=false`, `reason=complex-invariant-failed`.
  - Nếu qua hết các bất biến: với `tile=1x2` và `solve=true`, chạy cặp ghép hai phía trên lưới ô sống sót để trả `tileable=true`, `reason=ok`, cùng `tiling_edges` hoặc `tileable=false`, `reason=hall-bottleneck`, cùng `hall_witness`; với thanh `1x<k>` ($k \ge 3$) hoặc `L-tromino` (hoặc `solve=false`), trả `tileable=unknown`, `reason=invariants-passed`. Luôn ghi kèm `black_count`, `white_count`, `complex_sum`, `cell_count`.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
% Bàn cờ 4x4 cắt 2 ô góc đối diện cùng màu (1,1) và (4,4)
\GraphGridTile{B4}[rows=4, cols=4, holes={(1,1),(4,4)}, tile=1x2]
Lát được? \GraphPrint{B4.tileable} — lý do: \texttt{\GraphVal{B4.reason}}
(đen=\GraphVal{B4.black_count}, trắng=\GraphVal{B4.white_count}).
% Kết quả: No — lý do: chessboard-imbalance (đen=6, trắng=8).
\end{document}
```

---

### 4.5. Nhóm Driver Trình bày, Đề thi & Đồ họa TikZ (19 Lệnh)

Nhóm lệnh tầng `L6` được tải tự động cùng `\usepackage{fastgraph}` hoặc nạp riêng lẻ từng driver. Mọi lệnh driver đều hỗ trợ cơ chế chuyển hướng vào `\g_fastgraph_driver_capture_tl` khi bật `\fastgraph_driver_capture_begin:` (phục vụ kiểm thử đơn vị và tích hợp công cụ ngoài).

#### 4.5.1. Driver Bảng & Sư phạm (`drivers/fastgraph-table-driver.sty`, 5 Lệnh)

##### `\GraphPrintDegreeTable` — Bảng Bậc Đỉnh & Kiểm chứng Định lý Bắt tay

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphPrintDegreeTable { m O{} }` | Nội bộ: `\fastgraph_table_degrees:nn {<graph-id>} {<keys>}`
  - Cú pháp gọi: `\GraphPrintDegreeTable{<id>}[<khóa>]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<id>`: Đối tượng đồ thị (`kind=graph`).
  - `orientation`: `auto | rows | columns` (mặc định `auto`: dùng hàng ngang nếu $n \le 8$, cột dọc nếu $n > 8$).
  - `handshake=<bool>`: Kèm dòng tổng kết kiểm chứng Định lý Bắt tay $\sum \deg(v) = 2\lvert E\rvert$ (mặc định `true`).
  - `highlight-odd=<bool>`: Tô đậm dạng `\textbf{d*}` cho các đỉnh bậc lẻ trên đồ thị vô hướng (mặc định `true`).
  - `style`: `textbook | compact` (mặc định `textbook`).
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Đọc trực tiếp chỉ số bậc đã tính sẵn từ `\GraphNew` (`deg.<v>`, `in_deg.<v>`, `out_deg.<v>`, `odd_vertices`, `degree_sum`, `in_degree_sum`, `out_degree_sum`) để dựng bảng `tabular` chuẩn với `\hline` (không đòi hỏi gói `booktabs`). Trên đồ thị có hướng sẽ xuất cả hai cột/hàng bậc vào (`in_deg`) và bậc ra (`out_deg`).
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{G}[vertices={A,B,C,D}, edges={A--B, B--C, C--D, A--C}]
\GraphPrintDegreeTable{G}[orientation=rows, highlight-odd=true, handshake=true]
\end{document}
```

---

##### `\GraphPrintMatrix` — In Ma trận Đồ thị (Kề, Trọng số, Liên thuộc, Laplacian, Khoảng cách, Lũy thừa)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphPrintMatrix { m O{} }` | Nội bộ: `\fastgraph_table_matrix:nn {<obj-id>} {<keys>}`
  - Cú pháp gọi: `\GraphPrintMatrix{<obj-id>}[<khóa>]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<obj-id>`: Tùy thuộc giá trị `type`:
    - `adj | weight | inc | laplacian`: nhận đối tượng `kind=graph` (tự động gọi Lazy Cache `matrices` nếu chưa tính).
    - `dist`: nhận đối tượng `kind=floyd-warshall` (`dist.<u>.<v>`).
    - `power`: nhận đối tượng `kind=algebra` (`power_entry.<u>.<v>`).
  - `type`: `adj | weight | inc | laplacian | dist | power` (mặc định `adj`).
  - `delimiters`: `paren | bracket | table` (mặc định `paren` dùng `\begin{pmatrix}`; `bracket` dùng `\begin{bmatrix}`; `table` xuất bảng `tabular`/`array`).
  - `labels=<bool>`: Hiển thị hàng/cột tiêu đề tên đỉnh hoặc ID cạnh (mặc định `true`).
  - `inf-symbol=<toks>`: Ký hiệu thay thế cho giá trị `inf` (mặc định `\infty`).
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Xuất ma trận toán học (tự động bọc math nội dòng `$ ... $` quanh ma trận/array đối với `delimiters=paren` và `delimiters=bracket` — **không** đặt trong `\[...\]` hoặc `$...$`) hoặc bảng có khung với `delimiters=table`. Với `laplacian`, tự tính phần tử đường chéo $L_{uu} = \sum_{w} A_{uw}$ và $L_{uv} = -A_{uv}$ từ dữ liệu kề của đồ thị nguồn.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph, amsmath} % Cần amsmath cho bracket/paren
\begin{document}
\GraphNew{G}[vertices={A,B,C}, edges={A--B/2, B--C/5}]
\GraphPrintMatrix{G}[type=weight, delimiters=bracket, inf-symbol=\infty]
\end{document}
```

---

##### `\GraphPrintTraceTable` — Bảng Vết Từng bước cho 9 Thuật toán Đồ thị

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphPrintTraceTable { m O{} }` | Nội bộ: `\fastgraph_table_trace:nn {<result-id>} {<keys>}`
  - Cú pháp gọi: `\GraphPrintTraceTable{<result-id>}[<khóa>]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<result-id>`: Đối tượng kết quả đã bật `trace=true` (`trace-not-enabled` nếu `trace_enabled != true`). Hỗ trợ **9 loại Payload**: `dijkstra`, `mst` (`prim` & `kruskal`), `euler` (`fleury` & `hierholzer`), `traversal`, `floyd-warshall`, `hamilton`, `coloring`, `matching`, `flow`.
  - `from=<int>` (mặc định `1`), `to=<int>` (mặc định `0` = toàn bộ đến `trace_count`).
  - `detail`: `full | compact` (mặc định `full`).
  - `style`: `textbook | compact` (mặc định `textbook`).
  - `highlight-fixed=<bool>`: Đánh dấu bước cố định đỉnh/kết nạp cạnh (mặc định `true`).
  - `page-breaks=<bool>`: Tách bảng thành các khối tối đa 20 dòng khi bảng rất dài (mặc định `false`).
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Tự động chọn bộ tiêu đề cột tiếng Việt chuẩn mực và định dạng nội dung từ các khóa `trace.<i>.*` tương ứng với `kind` (và `algorithm` đối với `mst`/`euler`). Với `dijkstra`, tự động kẻ cột riêng cho từng đỉnh thể hiện cặp `(dist, prev)` qua từng bước cố định.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{G}[vertices={S,A,B,T}, edges={S--A/3, S--B/1, B--A/1, A--T/2, B--T/6}]
\GraphDijkstra{G}[start=S, end=T, trace=true, into=dij1]
\GraphPrintTraceTable{dij1}[detail=full, highlight-fixed=true]
\end{document}
```

---

##### `\GraphExplainEuler` — Thuyết minh Sư phạm Kiểm tra & Tìm Hành trình Euler

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphExplainEuler { m O{} }` | Nội bộ: `\fastgraph_explain_euler:nn {<euler-id>} {<keys>}`
  - Cú pháp gọi: `\GraphExplainEuler{<euler-id>}[<khóa>]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<euler-id>`: Đối tượng kết quả có `kind=euler`.
  - `show-walk=<bool>`: In chi tiết chuỗi bước đi/cạnh của chu trình hoặc đường đi tìm được (mặc định `true`).
  - `show-postman`: `auto | true | false` (mặc định `auto`, tự hiển thị phần giải thích bài toán Người đưa thư Trung Hoa khi `postman_status != na`).
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Đọc `status`, `reason`, `odd_count`, `odd_vertices`, `path`, `edge_ids`, `matching`, `duplicate_edges`, `base_weight`, `extra_weight`, `weight` để sinh đoạn văn lập luận toán học rõ ràng (nêu định lý điều kiện cần và đủ Euler theo bậc chẵn/lẻ hoặc cân bằng vào/ra trên đồ thị có hướng, và kết luận cuối).
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{E}[vertices={A,B,C,D}, edges={A--B, B--C, C--D, D--A, A--C}]
\GraphEuler{E}[algorithm=hierholzer, into=eulRes]
\GraphExplainEuler{eulRes}[show-walk=true, show-postman=auto]
\end{document}
```

---

##### `\GraphPrintProofBox` — Hộp Chứng minh Định lý Đóng khung (`fbox` + `parbox`)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphPrintProofBox { m O{} }` | Nội bộ: `\fastgraph_proof_box:nn {<obj-id>} {<keys>}`
  - Cú pháp gọi: `\GraphPrintProofBox{<obj-id>}[<khóa>]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<obj-id>`: Chỉ chấp nhận **5 `kind`** sau (sai loại báo `wrong-object-kind`):
    1. `matching`: Chứng minh cực đại qua phủ đỉnh Kőnig hoặc bất khả thi qua tập chứng nhân vi phạm Hall $S^*$.
    2. `graph`: Chứng minh tính phẳng / phi phẳng bằng công thức Euler ($m \le 3n - 6$ hoặc $2n - 4$) và chứng nhân Kuratowski.
    3. `lattice-polygon`: Chứng minh diện tích theo Định lý Pick $S = I + \frac{B}{2} - 1$.
    4. `grid-tile`: Chứng minh bất khả thi/lát được qua chia hết diện tích, bất biến 2 màu bàn cờ hoặc tổng cyclotomic.
    5. `extremal`: Lập luận cận Mantel / Turán / Zarankiewicz cùng giá trị $\omega$, $\alpha$, Max-Cut.
  - `style`: `textbook | olympiad` (mặc định `textbook`).
  - `show-formula=<bool>`: Đính kèm công thức tổng quát của định lý (mặc định `true`).
  - `lang`: `vi | en` (mặc định `vi`).
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Xuất hộp lập luận gói trong `\fbox{\parbox{0.94\linewidth}{...}}`. Đầu hộp ghi **Lời giải.**/**Chứng minh.** (khi `lang=vi`) hoặc **Solution.**/**Proof.** (khi `lang=en`) tùy thuộc `style=textbook|olympiad`.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphLatticePolygon{Poly}[vertices={(0,0), (4,0), (4,3), (0,3)}]
\GraphPrintProofBox{Poly}[style=olympiad, show-formula=true, lang=en]
\end{document}
```

---

#### 4.5.2. Driver Đề thi THPT 2025+ (`drivers/fastgraph-exam.sty`, 3 Lệnh)

##### `\GraphBuildTrueFalse` — Bộ sinh 4 Mệnh đề Đúng/Sai Phân hóa 4 Mức (NB–TH–VD–VDC) (`kind = true-false`)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphBuildTrueFalse { m O{} }` | Nội bộ: `\fastgraph_exam_build_true_false:nn {<graph-id>} {<keys>}`
  - Cú pháp gọi: `\GraphBuildTrueFalse{<graph-id>}[into=<tf-id>, ...]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<graph-id>`: Đồ thị nguồn hợp lệ (`kind=graph`).
  - `into=<tf-id>` *(bắt buộc)*: ID đối tượng `kind=true-false` lưu 4 mệnh đề a)–d).
  - `result=<res-id>` *(tùy chọn)*: Kết quả thuật toán bổ trợ cho mức `VD`/`VDC`. Hệ thống gọi `\fastgraph_store_verify_result_graph:VVN` để bảo đảm `<res-id>` đúng là được sinh từ `<graph-id>` (riêng `lattice-polygon` và `grid-tile` với `graph_id=na` được phép gắn trực tiếp). Nếu `result` có trạng thái `limit-exceeded` hoặc `heuristic-failed`, từ chối ngay bằng lỗi `insufficient-tf-candidates`.
  - `seed=<int>`: Hạt giống chọn mẫu câu tất định bằng PRNG nội tại (mặc định `0`).
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Tự động làm ấm các nhóm Lazy Cache cần thiết trên `<graph-id>`, sinh ứng viên có chứng minh toán học kiểm chứng 100% ở 4 rổ độc lập (`NB`: `nb-vertex-edge`, `nb-vertex-degree`; `TH`: `th-handshake-odd`, `th-connectivity-bipartite`; `VD`: `vd-result-metric`, `vd-euler-criterion`, `vd-tree-criterion`; `VDC`: `vdc-result-optimality`, `vdc-kirchhoff`, `vdc-bridge-connectivity`).
  - Kiểm tra **Fail-Before-Commit**: cả 4 mức bắt buộc đều có ít nhất 1 ứng viên hợp lệ (`insufficient-tf-candidates` nếu thiếu), sau đó chọn ngẫu nhiên có kiểm soát theo `seed` và cam kết `item.1..4` (`level`, `template`, `statement`, `answer`, `explanation`), `item_count=4`, `graph_id`, `graph_uid`, `result_id`, `seed`, `status=ok`.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{G}[preset=cycle:5]
\GraphEuler{G}[into=eulG]
\GraphBuildTrueFalse{G}[result=eulG, seed=2025, into=tf1]
Mệnh đề a) ở mức: \GraphVal{tf1.item.1.level}, đáp án: \GraphVal{tf1.item.1.answer}.
\end{document}
```

---

##### `\GraphPrintTrueFalseItems` — Dàn trang 4 Ý Đúng/Sai THPT 2025+

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphPrintTrueFalseItems { m O{} }` | Nội bộ: `\fastgraph_exam_print_true_false:nn {<tf-id>} {<keys>}`
  - Cú pháp gọi: `\GraphPrintTrueFalseItems{<tf-id>}[<khóa>]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<tf-id>`: Đối tượng có `kind=true-false`.
  - `mode`: `student | key | solution` (mặc định `student`): chỉ in đề bài a)–d); in bảng đáp án ngắn kèm tùy chọn nhãn mức độ; hoặc in đáp án Đúng/Sai kèm lời giải chi tiết từng ý.
  - `layout`: `1col | 2col` (mặc định `1col`). Khi chọn `2col`, tự dựng bảng `\begin{tabular}{@{}p{0.47\textwidth}@{\hspace{0.04\textwidth}}p{0.47\textwidth}@{}}`.
  - `show-levels=<bool>`: Hiển thị nhãn mức độ (`[NB]`, `[TH]`, `[VD]`, `[VDC]`) trong `key`/`solution` (mặc định `false`).
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Đọc `item.1..4` từ `<tf-id>` và xuất văn bản LaTeX sạch tương thích với gói đề thi (`ex_test`, `exam`, `article`).
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{G}[preset=complete:4]
\GraphBuildTrueFalse{G}[seed=7, into=tfQ]
\GraphPrintTrueFalseItems{tfQ}[mode=key, layout=2col, show-levels=true]
\end{document}
```

---

##### `\GraphFormatShortAnswer` — Chuẩn hóa Giá trị Tô Phiếu Trả lời Ngắn $\le 4$ Ô (THPT 2025+)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphFormatShortAnswer { m O{} }` | Nội bộ: `\fastgraph_exam_format_short_answer:nn {<path hoặc rỗng>} {<keys>}`
  - Cú pháp gọi:
    - Đọc từ Store (tự động warm Lazy Cache): `\GraphFormatShortAnswer{<id>.<prop>}[<khóa>]`
    - Chuẩn hóa trực tiếp chuỗi số: `\GraphFormatShortAnswer[value=<BigRat/thập phân>, <khóa>]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - Nguồn dữ liệu (phải chọn **đúng 1** trong hai: đường dẫn `<id>.<prop>` hoặc `value=<val>`, nêu cả hai $\to$ `incompatible-algorithm-option`, thiếu cả hai $\to$ `missing-id`).
  - `decimals`: `auto | 0 | 1 | 2 | 3` (mặc định `auto`). Với `auto`: biểu diễn nguyên nếu mẫu là 1, biểu diễn thập phân chính xác nếu mẫu chỉ có ước nguyên tố 2 và 5 (trong độ dài tối đa), còn lại sẽ tràn 4 ô với phân số vô hạn tuần hoàn như `1/3` trừ khi đặt rõ `decimals=0..3`!
  - `decimal-mark`: `comma | dot` (mặc định `comma`, xuất dấu `,` chuẩn Việt Nam).
  - `into=\<macro>`: Tùy chọn lưu kết quả vào macro người dùng thay vì in ra (kiểm tra an toàn giống `\GraphGet`, cấm thêm `GraphFormatShortAnswer` nâng tổng danh sách cấm lên 15 tên).
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Làm tròn nửa ra xa số $0$ (half-away-from-zero) trên số học chính xác `BigRat`, kiểm tra tổng số ký tự (gồm cả dấu `-` và dấu thập phân) không vượt quá `4`. Khi dùng `decimals=1..3`, nếu chỉ vượt 4 ký tự do số `0` dư ở cuối phần thập phân thì tự động cắt gọn số `0` thừa; nếu vẫn $> 4$ ký tự (hoặc giá trị là `inf`/`-inf`/`na`) lập tức phát lỗi `short-answer-overflow`.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{P5}[preset=path:5]
% avg_deg = 8/5 = 1.6 -> in "1,6" (3 ký tự, vừa 4 ô THPT)
\GraphFormatShortAnswer{P5.avg_deg} ;
% 1/3 làm tròn 2 chữ số thập phân -> lưu "0,33" vào \ansVal
\GraphFormatShortAnswer[value=1/3, decimals=2, into=\ansVal]
Đáp án ngắn: \texttt{\ansVal}.
\end{document}
```

---

#### 4.5.3. Driver Đồ họa TikZ & Hệ thống Chủ đề (`drivers/fastgraph-tikz-driver.sty` & `drivers/fastgraph-tikz-themes.code.tex`, 11 Lệnh)

Toàn bộ lệnh vẽ đều dùng chuẩn mũi tên TikZ hiện đại `>={Stealth[...]}` (thay cho mũi tên `latex` cũ) và phân giải style qua hệ thống **3 tầng**: **Tier 1** (1 trong 5 theme dựng sẵn hoặc theme định nghĩa trước) $\to$ **Tier 2** (`\GraphTikzSet` theo nhóm TeX / `\GraphTikzDefineStyle`) $\to$ **Tier 3** (khóa cục bộ ngay trên lệnh vẽ).

##### `\GraphTikzSet` — Thiết lập Chủ đề & Style TikZ Cục bộ Nhóm TeX (Tầng 2)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphTikzSet { O{} }` | Nội bộ: `\fastgraph_tikz_set:n {<keys>}`
  - Cú pháp gọi: `\GraphTikzSet[<khóa>]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `theme=<name>`: ID của 1 trong 5 theme dựng sẵn (`sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`) hoặc ID style đã đăng ký bởi `\GraphTikzDefineStyle`. Tên không tồn tại phát lỗi `unknown-id`.
  - `vertex-style`, `edge-style`, `highlight-style`, `weight-style`, `bridge-style`, `canvas-style`: Chuỗi tùy chọn TikZ ghi đè Tầng 2 trên 6 vai trò tương ứng.
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Cập nhật thanh ghi chủ đề hiện hành trong phạm vi nhóm TeX đang mở (nếu dùng trong `{ \GraphTikzSet[...] ... }`, hiệu lực tự khôi phục khi thoát nhóm). Khác với các lệnh còn lại, chữ ký bắt đầu bằng một đối số tùy chọn `[...]` duy nhất (không có `{}`).
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{C4}[preset=cycle:4]
{\GraphTikzSet[theme=modern-color, vertex-style={fill=yellow!20}]
 \GraphDraw{C4}}
% Ra ngoài ngoặc nhọn, theme tự quay về sgk-vietnam mặc định.
\end{document}
```

---

##### `\GraphTikzDefineStyle` — Đăng ký Bộ Style Tùy chỉnh Toàn Tài liệu (Tầng 2)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphTikzDefineStyle { m O{} }` | Nội bộ: `\fastgraph_tikz_style_define:nn {<id>} {<keys>}`
  - Cú pháp gọi: `\GraphTikzDefineStyle{<style-id>}[<khóa>]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<style-id>`: Tên định danh hợp lệ, **không được trùng** tên 5 preset dựng sẵn (`invalid-id`).
  - `preset`: Theme cơ sở kế thừa trước khi nối thêm style (mặc định `sgk-vietnam`).
  - `vertex-style`, `edge-style`, `highlight-style`, `weight-style`, `bridge-style`, `canvas-style`: Chuỗi TikZ tùy biến cho style này.
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Lưu trữ toàn tài liệu vào property list `\g__fastgraph_tikz_styles_prop`, cho phép tham chiếu mọi nơi qua `theme=<style-id>`.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphTikzDefineStyle{myExam}[
  preset       = exam-bw,
  vertex-style = {minimum size=8mm},
  edge-style   = {line width=1.1pt}
]
\GraphNew{K3}[preset=complete:3]
\GraphDraw{K3}[theme=myExam]
\end{document}
```

---

##### `\GraphDraw` — Vẽ Toàn diện Đồ thị (Hỗ trợ Tự động `tikzpicture` hoặc `scope`)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphDraw { m O{} }` | Nội bộ: `\fastgraph_tikz_draw:nn {<graph-id>} {<keys>}`
  - Cú pháp gọi: `\GraphDraw{<graph-id>}[<khóa>]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<graph-id>`: Đối tượng đồ thị bắt buộc tồn tại (`kind=graph`).
  - Khung & Bố cục: `theme`, `context` (`auto | standalone | embedded`; `auto` kiểm tra `\ifpgfpicture` để quyết định mở `tikzpicture` mới hay `scope`), `width` (độ dài TeX hoặc `auto` tự co đồ thị span lớn về 12 cm), `scale` (mặc định `1`), `vertex-size`, `edge-bend` (mặc định `auto` tách cung $22^\circ$ cho đa cạnh/cặp cung ngược).
  - Lớp thông tin: `show-weights` (`false`), `show-degrees` (`false`), `show-bridges` (`false`), `highlight` (ID kết quả từ 9 họ thuật toán: `traversal`, `euler`, `hamilton`, `dijkstra`, `floyd-warshall`, `mst`, `matching`, `flow`, `extremal`), `source`, `target`, `coloring` (ID kết quả `coloring`), `number-euler-edges` (`false`), `step` (`all | beamer | <int >= 0>`), `overlay-from` (`1`).
  - Ghi đè Tầng 3: `vertex-style`, `edge-style`, `highlight-style`, `weight-style`, `bridge-style`, `canvas-style`.
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Chuẩn hóa tọa độ theo tâm trọng tâm bbox về khoảng cân đối; xuất neo ẩn `(fgV-<v>)`, lớp cạnh nền (có tách cầu và đa cạnh cong), lớp cạnh tô sáng (hỗ trợ đánh số Euler `(1),(2)...` tách nét `copy=2`), và cuối cùng là lớp đỉnh (kèm bảng màu 8 màu hoặc viền `exam-bw` + badge `[c]` nếu truyền `coloring=`). Nếu theme có màu nền (`modern-color`, `blueprint-dark`), tự phủ hình chữ nhật bo góc trước khi vẽ.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{G}[vertices={A,B,C,D}, edges={A--B/2, B--C/3, C--D/1, A--D/6, B--D/2}]
\GraphMST{G}[algorithm=kruskal, into=mstG]
\GraphDraw{G}[
  theme        = modern-color,
  show-weights = true,
  highlight    = mstG,
  width        = 7cm
]
\end{document}
```

---

##### `\GraphDrawEdges` — Xuất Lớp Cạnh Cơ bản Bên trong `tikzpicture` (Composable Layer)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphDrawEdges { m O{} }` | Nội bộ: `\fastgraph_tikz_edges:nn {<graph-id>} {<keys>}`
  - Cú pháp gọi *(bắt buộc đặt bên trong `\begin{tikzpicture}...\end{tikzpicture}`)*: `\GraphDrawEdges{<graph-id>}[<khóa>]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `theme`, `width`, `scale`, `vertex-size`, `edge-bend`, `show-weights`, `show-bridges`, `edge-style`, `weight-style`, `bridge-style`.
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Không mở `tikzpicture` riêng; tạo trước các nút neo kích thước đúng bằng `vertex-size` tại `(fgV-<v>)` rồi vẽ tất cả cạnh nền và trọng số/cầu để tác giả xếp chồng với `\GraphDrawHighlightPath` và `\GraphDrawVertices`.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{G}[preset=cycle:4]
\begin{tikzpicture}[>={Stealth[length=2.4mm]}]
  \GraphDrawEdges{G}[width=5cm, edge-style={gray!70}]
  \GraphDrawVertices{G}[width=5cm]
\end{tikzpicture}
\end{document}
```

---

##### `\GraphDrawHighlightPath` — Xuất Lớp Cạnh Tô sáng Đường đi / Kết quả Bên trong `tikzpicture`

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphDrawHighlightPath { m O{} }` | Nội bộ: `\fastgraph_tikz_highlight_path:nn {<graph-id>} {<keys>}`
  - Cú pháp gọi *(bên trong `tikzpicture`)*: `\GraphDrawHighlightPath{<graph-id>}[highlight=<res-id>, ...]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `highlight=<res-id>` *(bắt buộc; bỏ trống báo `missing-required-key`)*.
  - `theme`, `width`, `scale`, `vertex-size`, `edge-bend`, `source`, `target`, `number-euler-edges`, `step`, `overlay-from`, `highlight-style`, `weight-style`.
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Thiết lập neo `(fgV-<v>)` khớp đúng `width`/`scale` rồi vẽ đè lớp cạnh tô sáng của kết quả `highlight` (có hỗ trợ đánh số thứ tự hành trình Euler và cắt tiền tố `step`).
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{G}[vertices={S,A,B,T}, edges={S->A/1, A->T/2, S->B/5, B->T/1}, directed=true]
\GraphDijkstra{G}[start=S, end=T, into=d1]
\begin{tikzpicture}[>={Stealth[length=2.4mm]}]
  \GraphDrawEdges{G}[width=6cm]
  \GraphDrawHighlightPath{G}[width=6cm, highlight=d1, highlight-style={draw=red, line width=2pt}]
  \GraphDrawVertices{G}[width=6cm]
\end{tikzpicture}
\end{document}
```

---

##### `\GraphDrawVertices` — Xuất Lớp Đỉnh & Tô màu Đỉnh Bên trong `tikzpicture`

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphDrawVertices { m O{} }` | Nội bộ: `\fastgraph_tikz_vertices:nn {<graph-id>} {<keys>}`
  - Cú pháp gọi *(bên trong `tikzpicture`)*: `\GraphDrawVertices{<graph-id>}[<khóa>]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `theme`, `width`, `scale`, `vertex-size`, `coloring`, `show-degrees`, `vertex-style`.
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Vẽ các `\node[...] (fgV-<v>) at (x,y) {<label>};` trên lớp trên cùng (sau khi vẽ cạnh) để thân nút đỉnh che gọn đầu đoạn nối. Khi có `coloring=<cid>`, áp dụng palette 8 màu/nét theo theme và tự gắn nhãn `d=<deg>` nếu bật `show-degrees`.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{C5}[preset=cycle:5]
\GraphColoring{C5}[into=colC5]
\begin{tikzpicture}
  \GraphDrawEdges{C5}[width=5cm]
  \GraphDrawVertices{C5}[width=5cm, coloring=colC5, show-degrees=true]
\end{tikzpicture}
\end{document}
```

---

##### `\GraphDrawStep` — Diễn họa Từng bước Thuật toán (Static / Range / Beamer Overlay)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphDrawStep { m O{} }` | Nội bộ: `\fastgraph_tikz_draw_step:nn {<graph-id>} {<keys>}`
  - Cú pháp gọi: `\GraphDrawStep{<graph-id>}[trace=<res-id>, step=<spec>, ...]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<graph-id>`: Đồ thị gốc; `trace=<res-id>` *(bắt buộc)* phải thuộc đồ thị này và có `trace_enabled=true` (`trace-not-enabled` nếu không).
  - `step`: `<k>` (vẽ 1 khung tại bước $k$), `<a>..<b>` (chuỗi khung từ bước $a$ tới $b$ ngăn cách bởi `\hspace{0.5em}\allowbreak`), hoặc `beamer` (mặc định `1`). Ở chế độ `beamer`, nếu lệnh `\only` tồn tại thì sinh đủ `1..trace_count` khung `\only<slide>{...}` (bước cuối `<slide->`) với `\useasboundingbox` cố định chống giật khung; nếu chạy ngoài Beamer (như `article`), tự động hạ cấp an toàn về vẽ duy nhất bước cuối `trace_count`.
  - `overlay-from=<int>` (mặc định `1`), `show-labels=<bool>` (`true`: hiện `(d, prev)` phía trên đỉnh với Dijkstra hoặc dòng trạng thái với MST/Traversal), cộng đủ các khóa nền `theme`, `context`, `width`, `scale`, `vertex-size`, `edge-bend`, `show-weights`, `vertex-style`, `edge-style`, `highlight-style`, `weight-style`, `canvas-style`.
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Tái dựng trạng thái trực quan từng bước trực tiếp từ nhật ký `trace.<i>.*` đã lưu trong `<res-id>`.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{G}[vertices={A,B,C,D}, edges={A--B/2, B--C/1, A--C/4, C--D/3}]
\GraphMST{G}[algorithm=kruskal, trace=true, into=mstTr]
% Xuất bước 1 và bước 2 cạnh nhau dưới lớp article
\GraphDrawStep{G}[trace=mstTr, step=1..2, width=4.2cm]
\end{document}
```

---

##### `\GraphDrawTree` — Vẽ Cây Phân cấp Theo Tầng (Cây, Cây Duyệt, MST & Cây Stern–Brocot)

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphDrawTree { m O{} }` | Nội bộ: `\fastgraph_tikz_draw_tree:nn {<id>} {<keys>}`
  - Cú pháp gọi: `\GraphDrawTree{<id>}[<khóa>]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<id>`: Hỗ trợ **4 nguồn**: `graph` (cây thường hoặc tạo từ `\GraphFromPrufer`), `traversal` (dùng `tree_edges`), `mst` (dùng `edge_ids`), hoặc `farey` ở chế độ `stern-brocot` (`wrong-object-kind` nếu là Farey dạng `order`/`frobenius`).
  - `root=<v hoặc chỉ số>`: Gốc cây (với Prüfer có thể viết `root=2` để tự khớp `v2` hoặc nhãn `$2$`).
  - `orientation`: `down | right` (mặc định `down`).
  - `level-sep`: Khoảng cách giữa hai tầng (mặc định `1.2cm`).
  - `sibling-sep`: Khoảng cách ngang cơ sở giữa các lá/cây con (mặc định `1.0cm`).
  - `theme`, `context`, `vertex-size`, `vertex-style`, `edge-style`, `canvas-style`.
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Tự tính tọa độ đệ quy cân xứng không chồng lấn cho toàn bộ cây con theo số lá và chiều `down`/`right` mà không phụ thuộc `coord.<v>` của bố cục tròn/lò xo ban đầu.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphFromPrufer{T}[code={1,1,4}]
\GraphDrawTree{T}[root=1, orientation=down, level-sep=1.1cm]
\end{document}
```

---

##### `\GraphDrawHull` — Vẽ Bao lồi 2D, Cặp Đối cực Calipers, Vòng tròn Jung, Lune & Reuleaux

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphDrawHull { m O{} }` | Nội bộ: `\fastgraph_tikz_draw_hull:nn {<hull-id>} {<keys>}`
  - Cú pháp gọi: `\GraphDrawHull{<hull-id>}[<khóa>]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<hull-id>`: Bắt buộc có `kind=convex-hull` (tạo từ `\GraphConvexHull`).
  - `show-calipers` (`true`), `show-diameter` (`true`), `show-jung` (`false`), `show-lune` (`false`), `show-reuleaux` (`false`). Lưu ý: chỉ vẽ vòng tròn Jung / Lune / Reuleaux nếu `<hull-id>` đã tính sẵn trường tương ứng (`jung=true`, `lune=true`, `reuleaux=true`).
  - `context`, `theme`, `width`, `scale`, `vertex-size`, `vertex-style`, `edge-style`, `highlight-style`, `canvas-style`.
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Vẽ cả các điểm nội địa lẫn đa giác bao lồi, tô mờ nhẹ vùng lồi, vẽ hai đường thẳng tựa song song vuông góc cặp đường kính (`calipers`), vòng tròn nhỏ nhất Jung (`jung`), miền giao hai cung Lune (`lune`), và 3 cung Reuleaux khi `hull_count=3`.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphConvexHull{CH}[points={A/(0,0), B/(4,0), C/(2,3), D/(2,1)}, calipers=true, jung=true]
\GraphDrawHull{CH}[show-calipers=true, show-diameter=true, show-jung=true, width=6cm]
\end{document}
```

---

##### `\GraphDrawGrid` — Vẽ Bàn cờ Lát gạch, Đa giác Lưới Pick & Đường tròn Ford Farey

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphDrawGrid { m O{} }` | Nội bộ: `\fastgraph_tikz_draw_grid:nn {<id>} {<keys>}`
  - Cú pháp gọi: `\GraphDrawGrid{<id>}[<khóa>]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<id>`: Hỗ trợ **3 loại Payload**:
    1. `grid-tile`: Vẽ bàn cờ kích thước `cell-size` (mặc định `7mm`), bôi sẫm ô khuyết (`holes`), tô màu ô theo `coloring = none | chessboard | diagonal-k | complex-roots` (với `complex-roots` ghi nhãn lũy thừa $\zeta^r$ trong từng ô), và vẽ thanh gạch bo tròn từ `tiling_edges` khi `show-tiling=true`.
    2. `lattice-polygon`: Vẽ lưới nguyên nền, viền đa giác, và tô khác biệt tập điểm biên $B$ vs điểm trong $I$ khi `show-pick-points=true`.
    3. `farey`: Vẽ trục số thực $[0,1]$ cùng các đường tròn Ford tiếp xúc ứng với từng phân số $\frac{p}{q}$ trong $F_n$ tại tâm $(\frac{p}{q}, \frac{1}{2q^2})$ bán kính $\frac{1}{2q^2}$.
  - Các khóa khác: `context`, `theme`, `canvas-style`.
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Tự động chọn bộ dựng hình riêng cho từng loại `kind`; nếu truyền đối tượng khác 3 loại trên báo lỗi `wrong-object-kind`.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphGridTile{B}[rows=4, cols=4, holes={(1,1),(1,4)}, tile=1x2]
\GraphDrawGrid{B}[cell-size=6mm, coloring=chessboard, show-tiling=true]
\end{document}
```

---

##### `\GraphExportCoords` — Xuất Neo `\coordinate` Đồng bộ cho Vẽ Tay Bổ sung

- **Tên lệnh & Cú pháp (Signature & Syntax):**
  - Định nghĩa `ltcmd`: `\NewDocumentCommand \GraphExportCoords { m O{} }` | Nội bộ: `\fastgraph_tikz_export_coords:nn {<id>} {<keys>}`
  - Cú pháp gọi *(đặt bên trong `tikzpicture`)*: `\GraphExportCoords{<id>}[<khóa>]`
- **Tham số & Khóa cục bộ (Parameters & Keys):**
  - `<id>`: Hỗ trợ cả `graph` và `convex-hull` (`wrong-object-kind` với loại khác).
  - `prefix=<str>`: Tiền tố đứng trước ID đỉnh khi tạo tên tọa độ `\coordinate (<prefix><v>) at (<x>,<y>);` (mặc định rỗng).
  - `width`, `scale`: Phải đặt **y hệt** các giá trị đã truyền vào `\GraphDraw` / `\GraphDrawEdges` để hệ tọa độ đã chuẩn hóa trùng khớp tuyệt đối.
- **Tác dụng & Hành vi thực thi (Behavior, Side Effects & Payload Schema):**
  - Phát chuỗi lệnh `\coordinate` với tọa độ làm tròn 4 chữ số thập phân sau khi dịch chuyển tâm và nhân tỷ lệ khung nhìn, cho phép người dùng vẽ thêm chú thích, mũi tên cong hoặc vùng bao tùy ý trên hình TikZ sẵn có.
- **Ví dụ tối thiểu chạy được (MWE):**
```latex
\documentclass{article}
\usepackage{fastgraph}
\begin{document}
\GraphNew{K4}[preset=complete:4]
\begin{tikzpicture}
  \GraphDraw{K4}[context=embedded, width=5cm]
  \GraphExportCoords{K4}[prefix=pt-, width=5cm]
  \draw[blue, dashed] (pt-v1) to[bend left=25] node[above]{\tiny thêm chú thích} (pt-v3);
\end{tikzpicture}
\end{document}
```

---

<a id="sec-5-access"></a>
## 5. Đặc tả Cấu trúc Payload & Dữ liệu Trao đổi (Payload Schema Contracts)

Mọi đối tượng trong `fastgraph` đều được lưu trữ dưới dạng LaTeX3 Property List toàn cục (`\g__fastgraph_obj_<id>_prop`) và đăng ký loại đối tượng (`kind`) trong `\g__fastgraph_registry_prop`. Bộ truy vấn sử dụng ký hiệu đường dẫn dấu chấm `<id>.<key>`.

### 5.1. Hợp đồng Chung, Xác thực Chủ sở hữu & Giá trị Biên

| Thuộc tính / Quy ước | Giá trị & Quy tắc Hợp đồng |
| :--- | :--- |
| **Metadata bắt buộc (mọi `kind`)** | `schema_version = 2`; `kind = <tên-loại>`; `internal_uid = <số nguyên tăng dần>`; `status = <trạng-thái>` (mặc định `ok` nếu không bị ghi đè). |
| **Liên kết đồ thị gốc** | Đối tượng kết quả lưu `graph_id` (ID đồ thị gốc) và `graph_uid` (`internal_uid` của đồ thị gốc). Các lệnh như `\GraphBuildTrueFalse` và driver tô sáng kiểm tra cả hai qua `\fastgraph_store_verify_result_graph:nnN` để ngăn dùng nhầm kết quả cũ (`mismatched-result-graph`), ngoại trừ `lattice-polygon` và `grid-tile` (có `graph_id=na` hoặc không thuộc đồ thị). |
| **Giá trị biên chuẩn (Sentinels)** | `na` (chưa tính, không áp dụng, hoặc khóa/ID không tồn tại ở `\GraphVal`), `inf` ($+\infty$, cặp đỉnh không tới được hoặc ô vắng cạnh trong `weight_matrix`), `-inf` ($-\infty$, chịu ảnh hưởng chu trình âm trong Floyd–Warshall), `true` / `false` (giá trị chân trị). |
| **Hợp đồng Nhật ký Vết (Trace)** | Các solver có cờ `trace` luôn khởi tạo `trace_enabled = true \| false` và `trace_count = <N>`. Khi bật, mỗi bước `i = 1..N` lưu `trace.<i>.event` cùng các khóa đặc thù theo thuật toán. |
| **Định dạng Dữ liệu Phức hợp** | Ma trận: danh sách hàng bọc ngoặc kép lồng `{{a11,a12},{a21,a22}}`. Clist: danh sách phân tách dấu phẩy (`v1,v2,v3`). Bộ điểm/học phần: `(x1,y1),(x2,y2)`. Chuỗi phân tách nhiều đường đi (`disjoint_paths`): dấu `;`. |

---

### 5.2. Đặc tả Chi tiết Toàn bộ 20 Loại Payload (`kind`)

#### 1. `kind = graph` (`\GraphNew`, `\GraphTransform`, `\GraphFromPrufer`, `\GraphFromPoints`)
- **Cấu trúc cơ bản:** `directed` (`true|false`), `multigraph` (`true|false`), `weighted` (`true|false`), `layout`, `radius`, `spacing`, `seed`, `vertex_count`, `edge_count`, `vertices` (clist), `edges` (clist `e1,e2,...`). *(Nếu tạo từ preset còn lưu `_preset_name`, `_preset_a`, `_preset_b`.)*
- **Theo từng đỉnh `<v>` và chỉ số `<i> = 1..vertex_count`:** `vertex.<i>`, `v_idx.<v>`, `coord.<v>.x`, `coord.<v>.y`, `pinned.<v>` (`true|false`), `label.<v>`.
- **Theo từng cạnh `<e> = e1..e<m>`:** `edge.<e>.from`, `edge.<e>.to`, `edge.<e>.weight`, `edge.<e>.color`.
- **Chỉ số bậc tức thì (`_lazy_degrees = true`):** `deg.<v>`, `in_deg.<v>`, `out_deg.<v>`, `min_deg`, `max_deg`, `avg_deg`, `degree_sum`, `in_degree_sum`, `out_degree_sum`, `handshake_ok`, `odd_vertices`.
- **8 nhóm Lazy Cache (`_lazy_<nhóm> = false` lúc khởi tạo, chuyển thành `true` khi được làm ấm):**
  - `connectivity`: `is_connected`, `component_count`, `component.<i>`, `component_of.<v>`, `is_strongly_connected`, `strong_component_count`, `strong_component.<i>`, `strong_component_of.<v>`.
  - `matrices`: `adj_matrix`, `weight_matrix`, `inc_matrix`, `adj.<u>.<v>`, `weight.<u>.<v>`, `inc.<v>.<e>`.
  - `bipartite`: `is_bipartite`, `bipartition.<v>` (`1|2|na`), `odd_cycle`.
  - `tree`: `is_tree`.
  - `cuts`: `bridges`, `articulation_points`, `kappa`, `lambda`.
  - `planar`: `is_planar`, `faces_count`, `kuratowski_witness`.
  - `kirchhoff`: `spanning_trees`.
  - `prufer`: `prufer_code` (được ghi sẵn ngay nếu tạo bằng `\GraphFromPrufer`).

#### 2. `kind = degree-sequence` (`\GraphAnalyze[degree-sequence=..., into=...]`)
- **Trường:** `sequence`, `reduction_count`, `reduction.1` .. `reduction.<reduction_count>`, `is_graphical` (`true|false`), `status` (`graphical|not-graphical`).

#### 3. `kind = algebra` (`\GraphAlgebra`)
- **Trường:** `graph_id`, `graph_uid`, `power`, `power_matrix`, `power_entry.<i>.<j>`, `power_entry.<u>.<v>`, `trace_A2`, `trace_A3`, `corners_k12`, `triangles`, `laplacian_matrix`, `is_friendship` (`true|false`), `lambda_max`, `lambda_min`, `spectrum` (ba trường phổ đặt bằng `na` khi `spectrum=false`).

#### 4. `kind = traversal` (`\GraphTraverse`)
- **Trường:** `graph_id`, `graph_uid`, `method` (`bfs|dfs`), `status` (`ok|empty`), `order`, `roots`, `tree_edges`, `has_cycle` (`true|false`), `parent.<v>`, `parent_edge.<v>`, `depth.<v>` (`0` hoặc khoảng cách cây; `inf` nếu không tới được; `na` nếu không có cha).
- **Trace:** `event = discover`; khóa con `vertex`, `edge`, `frontier`, `visited`.

#### 5. `kind = dijkstra` (`\GraphDijkstra`)
- **Trường:** `graph_id`, `graph_uid`, `start`, `end` (`na` nếu bỏ qua), `status` (`ok|unreachable`), `distance`, `reachable` (`true|false`), `path`, `edge_ids`, `settled_order`, `dist.<v>`, `prev.<v>`, `prev_edge.<v>`, `path_to.<v>`, `edges_to.<v>`.
- **Trace:** `event = init | settle`; khóa con `fixed` (`na` ở `init`, ID đỉnh vừa cố định ở `settle`), `distance.<v>`, `prev.<v>` cho từng đỉnh.

#### 6. `kind = floyd-warshall` (`\GraphFloydWarshall`)
- **Trường:** `graph_id`, `graph_uid`, `status` (`ok|negative-cycle`), `distance_matrix`, `has_negative_cycle` (`true|false`), `dist.<u>.<v>`, `path.<u>.<v>`, `edges.<u>.<v>`, `diameter`, `radius`, `centers`.
- **Trace:** `event = init | pivot | mark-negative-cycle`; khóa con `pivot`, `matrix`.

#### 7. `kind = euler` (`\GraphEuler`)
- **Trường:** `graph_id`, `graph_uid`, `algorithm` (`hierholzer|fleury`), `status` (`euler-circuit|euler-path|non-eulerian`), `reason` (`empty|trivial|disconnected|balanced|open-trail|degree-mismatch`), `start`, `end`, `odd_count`, `odd_vertices`, `path`, `edge_ids`, `postman_status` (`na|disconnected|limit-exceeded|optimal`), `base_weight`, `extra_weight`, `weight`, `matching`, `duplicate_edges`, `walk_count`, `walk.<i>.edge`, `walk.<i>.copy`, `walk.<i>.from`, `walk.<i>.to`.
- **Trace:** `match` (`pair, cost, duplicated_edges`); Hierholzer: `push | pop | finalize` (`vertex, edge, copy, stack, walk`); Fleury: `test-edge | take-edge` (`vertex, edge, is_bridge, remaining_count, decision`).

#### 8. `kind = hamilton` (`\GraphHamilton`)
- **Trường:** `graph_id`, `graph_uid`, `type` (`cycle|path`), `optimize` (`none|min|max|longest`), `satisfies_dirac`, `satisfies_ore`, `states_visited`, `status` (`found|not-found|limit-exceeded`), `path`, `edge_ids`, `weight`, `optimal` (`true|false`), `longest_length`.
- **Trace:** `event = try | backtrack | solution`; khóa con `vertex`, `edge`, `path`, `weight`.

#### 9. `kind = mst` (`\GraphMST`)
- **Trường:** `graph_id`, `graph_uid`, `algorithm` (`kruskal|prim`), `component_count`, `status` (`empty|tree|forest|disconnected`), `edge_ids`, `weight`.
- **Trace:** Kruskal: `event = reject-loop | accept | reject-cycle` (`edge, weight, sets_before, sets, total`); Prim: `event = root | reject-internal | accept` (`edge, vertex, weight, selected, total`).

#### 10. `kind = matching` (`\GraphMatching`)
- **Trường:** `graph_id`, `graph_uid`, `status` (`ok`), `size`, `matching_edges`, `vertex_cover`, `hall_satisfied` (`true|false`), `hall_witness`, `hall_neighbors`, `hall_defect`.
- **Trace:** `event = augment-path | hall-witness`; khóa con `path`, `delta`, `matching_size`, `flow_total`, `witness_set`.

#### 11. `kind = flow` (`\GraphFlow`)
- **Trường:** `graph_id`, `graph_uid`, `status` (`ok`), `source`, `sink`, `mode` (`max-flow|edge-disjoint|vertex-disjoint`), `max_flow`, `min_cut`, `path_count`, `disjoint_paths`.
- **Trace:** `event = augment-path | min-cut`; khóa con `path`, `delta`, `matching_size`, `flow_total`, `witness_set`.

#### 12. `kind = coloring` (`\GraphColoring`)
- **Trường:** `graph_id`, `graph_uid`, `mode` (`vertex|planar-5color|edge-ramsey`), `algorithm`, `status` (`colored|impossible|heuristic-failed|limit-exceeded|ok`), `optimal`, `states_visited`, `has_monochromatic`, `mono_clique`, `color_count`, `color.<v>`.
- **Trace:** `event = assign | select | backtrack | kempe-swap`; khóa con `vertex`, `color`, `assignments`, `chain_colors`, `chain_vertices`.

#### 13. `kind = extremal` (`\GraphExtremal`)
- **Trường:** `graph_id`, `graph_uid`, `status` (`ok|limit-exceeded`), `omega`, `max_clique`, `alpha`, `max_independent`, `is_forbidden_free`, `forbidden_witness`, `mantel_bound`, `turan_bound`, `zarankiewicz_bound`, `max_cut_value`, `max_cut_part1`, `max_cut_part2`.

#### 14. `kind = tournament` (`\GraphTournament`)
- **Trường:** `graph_id` (`na` ở chế độ `score-sequence`), `graph_uid` (`na` ở chế độ `score-sequence`), `status` (`valid|invalid`), `scores`, `is_landau_valid`, `redei_path`, `camion_circuit`, `kings`, `cyclic_triples`, `max_cyclic_triples`.

#### 15. `kind = convex-hull` (`\GraphConvexHull`)
- **Trường:** `status` (`ok`), `algorithm` (`graham|jarvis`), `point_count`, `point.<i>`, `coord.<pt>.x`, `coord.<pt>.y`, `hull_vertices`, `hull_count`, `diameter`, `diameter_sq`, `diameter_pair`, `antipodal_pairs`, `area`, `perimeter`, `jung_center`, `jung_center_x`, `jung_center_y`, `jung_radius`, `jung_radius_sq`, `jung_bound`, `lune_center_a`, `lune_center_b`, `lune_radius`, `reuleaux_area`, `reuleaux_perimeter`.
- **Trace:** `event = hull-push | hull-pop | caliper-pair`; khóa con `leaf`, `neighbor`, `vertex`, `pair`, `dist_sq`.

#### 16. `kind = lattice-polygon` (`\GraphLatticePolygon`)
- **Trường:** `vertex_count`, `vertices`, `v.<i>.x`, `v.<i>.y`, `boundary`, `interior`, `area`, `boundary_points`, `interior_points`, `ehrhart`, `ehrhart_interior`, `minkowski_holds`, `minkowski_point`, `xmin`, `xmax`, `ymin`, `ymax`.

#### 17. `kind = farey` (`\GraphFarey`)
- **Trường chung:** `mode` (`order|stern-brocot|frobenius`), `order`, `sequence`, `count`, `frobenius_a`, `frobenius_b`, `frobenius_number`, `missing_count`, `tree_edges`.
- **Bổ sung riêng cho `mode = stern-brocot`:** `directed` (`false`), `vertex_count`, `edge_count`, `vertices`, `edges`, `vertex.<i>`, `v_idx.<v>`, `label.<v>`, `edge.<e>.from`, `edge.<e>.to`, `edge.<e>.weight`.

#### 18. `kind = grid-tile` (`\GraphGridTile`)
- **Trường:** `rows`, `cols`, `holes`, `tile`, `cell_count`, `tileable` (`true|false|unknown`), `reason` (`ok|invariants-passed|area-not-divisible|chessboard-imbalance|complex-invariant-failed|hall-bottleneck`), `black_count`, `white_count`, `complex_sum`, `tiling_edges`, `hall_witness`.

#### 19. `kind = prufer` (`\GraphFromPrufer` khi có `trace-into=`)
- **Trường:** `graph_uid`, `trace_enabled`, `trace_count`, cùng các bước `trace.<i>.*` (`event = attach-leaf`, khóa `leaf`, `neighbor`, `vertex`, `pair`, `dist_sq`). *(Cây đồ thị tạo ra có thêm `prufer_code` trên chính đối tượng `kind=graph`.)*

#### 20. `kind = true-false` (`\GraphBuildTrueFalse`)
- **Trường:** `graph_id`, `graph_uid`, `result_id` (`na` nếu không gắn), `seed`, `item_count` (`4`), `status` (`ok`), cùng với từng ý `k = 1..4`: `item.<k>.level` (`NB|TH|VD|VDC`), `item.<k>.template`, `item.<k>.statement`, `item.<k>.answer` (`true|false`), `item.<k>.explanation`.

---

<a id="sec-6-drivers"></a>
## 6. Điểm Tùy biến, Bảng màu, Style & Biến Trạng thái (Customization Hooks, Styling & Status Tokens)

### 6.1. Bảng 11 Màu RGB Định nghĩa Sẵn (`drivers/fastgraph-tikz-themes.code.tex`)

Tất cả các tên màu sau được đăng ký toàn cục qua `\definecolor` ngay khi nạp driver TikZ (có thể tái sử dụng tự do trong mã TikZ của người dùng):

| Tên màu LaTeX | Hệ màu | Giá trị RGB | Vai trò Trong Hệ thống Theme |
| :--- | :--- | :--- | :--- |
| `fgModernBg` | RGB | `250,251,253` | Màu nền bo góc và halo nhãn trọng số của `modern-color`. |
| `fgModernIndigo` | RGB | `67,56,202` | Viền đỉnh mặc định của `modern-color`. |
| `fgModernSlate` | RGB | `100,116,139` | Cạnh đồ thị thông thường của `modern-color`. |
| `fgModernAmber` | RGB | `217,119,6` | Cạnh đường đi/cặp ghép tô sáng của `modern-color`. |
| `fgModernTeal` | RGB | `13,148,136` | Cạnh cầu đứt nét của `modern-color`. |
| `fgBlueBg` | RGB | `15,23,42` | Màu nền tối và halo nhãn của `blueprint-dark`. |
| `fgBlueNode` | RGB | `30,41,59` | Màu tô lòng đỉnh của `blueprint-dark`. |
| `fgBlueCyan` | RGB | `56,189,248` | Viền đỉnh nổi bật của `blueprint-dark`. |
| `fgBlueEdge` | RGB | `148,163,184` | Cạnh nền của `blueprint-dark`. |
| `fgBlueYellow` | RGB | `250,204,21` | Nét tô sáng vàng rực của `blueprint-dark`. |
| `fgBlueBridge` | RGB | `244,114,182` | Nét hồng đứt nét cho cạnh cầu của `blueprint-dark`. |

---

### 6.2. Thông số Chi tiết 5 Theme Preset TikZ & Cơ chế Phân giải 3 Tầng

**Cơ chế phân giải 3 tầng (Resolution Cascade):** Khi bất kỳ lệnh vẽ TikZ nào chạy:
1. **Tầng 1 (Base Preset):** Nếu lệnh không truyền `theme=` cục bộ thì lấy theme hiện hành từ `\GraphTikzSet` (mặc định `sgk-vietnam`); nếu có truyền `theme=` thì nạp preset hoặc custom style tương ứng (`\GraphTikzDefineStyle`).
2. **Tầng 2 (Group/Named Style):** Nối thêm các tùy biến `*-style` từ `\GraphTikzSet` (trong phạm vi nhóm TeX đang mở) nếu tên theme cục bộ khớp theme nhóm hoặc không ghi đè tên theme.
3. **Tầng 3 (Local Override):** Nối thêm các khóa `vertex-style`, `edge-style`, `highlight-style`, `weight-style`, `bridge-style`, `canvas-style` truyền trực tiếp trong cặp `[...]` của lệnh vẽ.

| Theme ID | Nền (`bg`) / Cỡ đỉnh (`vsize`) | `canvas` | `vertex` | `edge` / `highlight` / `bridge` / `weight` |
| :--- | :--- | :--- | :--- | :--- |
| `sgk-vietnam` *(mặc định)* | `none` / `6.5mm` | `>={Stealth[length=2.4mm,width=1.6mm]}, font=\small` | `circle, draw=black!85!blue, fill=white, line width=0.9pt, minimum size=6.5mm, inner sep=1pt` | Edge: `draw=black!85!blue, line width=0.9pt`; Highlight: `draw=red!80!black, line width=1.6pt`; Bridge: `draw=orange!85!black, line width=1.2pt, densely dashed`; Weight: `fill=white, inner sep=1.2pt, font=\footnotesize` |
| `exam-bw` | `none` / `6.5mm` | `>={Stealth[length=2.4mm,width=1.6mm]}, font=\small\bfseries` | `circle, draw=black, fill=white, line width=1.0pt, minimum size=6.5mm, inner sep=1pt, font=\small\bfseries` | Edge: `draw=black, line width=0.85pt`; Highlight: `draw=black, line width=1.9pt`; Bridge: `draw=black, line width=1.2pt, dashed`; Weight: `fill=white, inner sep=1.2pt, font=\footnotesize\bfseries` |
| `modern-color` | `fgModernBg` / `6.8mm` | `>={Stealth[length=2.4mm,width=1.6mm]}, font=\small, rounded corners=3pt` | `circle, draw=fgModernIndigo, fill=white, line width=1.0pt, minimum size=6.8mm, inner sep=1pt` | Edge: `draw=fgModernSlate, line width=0.9pt`; Highlight: `draw=fgModernAmber, line width=1.8pt`; Bridge: `draw=fgModernTeal, line width=1.3pt, densely dashed`; Weight: `fill=fgModernBg, rounded corners=1.5pt, inner sep=1.5pt, font=\footnotesize` |
| `beamer-slide` | `none` / `7.5mm` | `>={Stealth[length=3.0mm,width=2.0mm]}, font=\normalsize\bfseries` | `circle, draw=blue!75!black, fill=blue!6, line width=1.3pt, minimum size=7.5mm, inner sep=1.5pt` | Edge: `draw=black!80, line width=1.3pt`; Highlight: `draw=red!90!black, line width=2.2pt`; Bridge: `draw=purple!85!black, line width=1.6pt, dashed`; Weight: `fill=white, inner sep=1.8pt, font=\normalsize\bfseries` |
| `blueprint-dark` | `fgBlueBg` / `6.8mm` | `>={Stealth[length=2.4mm,width=1.6mm]}, font=\small, text=white` | `circle, draw=fgBlueCyan, fill=fgBlueNode, text=white, line width=1.0pt, minimum size=6.8mm, inner sep=1pt` | Edge: `draw=fgBlueEdge, line width=0.95pt`; Highlight: `draw=fgBlueYellow, line width=1.9pt`; Bridge: `draw=fgBlueBridge, line width=1.3pt, dashed`; Weight: `fill=fgBlueBg, text=white, inner sep=1.5pt, font=\footnotesize` |

---

### 6.3. Palette 8 Màu Tô Đỉnh, Điểm Neo `fgV-<v>` & Co giãn Khung nhìn

- **Palette 8 màu theo modulo 8 (`color 1..8`):**
  - Chế độ màu thường: `1`=`fill=red!22`, `2`=`fill=blue!20`, `3`=`fill=green!22`, `4`=`fill=orange!25`, `5`=`fill=violet!20`, `6`=`fill=cyan!22`, `7`=`fill=yellow!30`, `8`=`fill=magenta!20`.
  - Chế độ đơn sắc (`exam-bw` đặt cờ đen trắng bật): thay tô màu bằng kiểu viền trắng phân biệt kết hợp badge số màu `[<c>]` gắn phía trên đỉnh (`1`=`solid, fill=white`, `2`=`dashed, fill=white`, `3`=`double, fill=white`, `4`=`dotted, fill=white`, `5`=`densely dashed, fill=white`, `6`=`dashdotted, fill=white`, `7`=`densely dotted, fill=white`, `8`=`double, dashed, fill=white`).
- **Điểm neo tọa độ chuẩn:** Mọi đỉnh `<v>` đều gắn node neo tên `(fgV-<v>)` kích thước đúng bằng `vertex-size`, giúp nối cạnh cắt chạm mép hình tròn sạch sẽ và có thể tái sử dụng trực tiếp bằng TikZ thuần hoặc `\GraphExportCoords`.
- **Chuẩn hóa tọa độ lớn & viewport:** Nếu `max(|xmin|,|xmax|,|ymin|,|ymax|) > 50`, tọa độ tự động tịnh tiến về trung điểm hình hộp bao để tránh tràn thanh ghi `Dimension too large` của TeX. Khi `width=auto` và khoảng biến thiên `span = max(span_x, span_y) > 14`, hệ số tỷ lệ tự thu về `12 / span`; khi đặt rõ `width=<dim>`, `scale_fp = max(0.0001, max(1.0, cm(width) - 1.2) / span_x)`, sau đó nhân thêm `scale`.

---

### 6.4. Hệ thống Thu Đầu ra Driver (`Capture Sink`) & Biến Nội bộ Bị Cấm

- **4 thành phần thu đầu ra driver công khai** (định nghĩa an toàn có điều kiện `\cs_if_exist:NF` trong cả 3 tệp driver `fastgraph-table-driver.sty`, `fastgraph-exam.sty`, `fastgraph-tikz-driver.sty`):
  - `\g_fastgraph_driver_capture_bool`: Cờ boolean toàn cục bật/tắt chế độ ghi vào vùng đệm thay vì in ra luồng TeX.
  - `\g_fastgraph_driver_capture_tl`: Biến token list toàn cục giữ mã LaTeX/TikZ thô được các driver phát sinh gần nhất.
  - `\fastgraph_driver_capture_begin:`: Xóa sạch `\g_fastgraph_driver_capture_tl` và bật `\bool_gset_true:N \g_fastgraph_driver_capture_bool`.
  - `\fastgraph_driver_capture_end:`: Tắt `\bool_gset_false:N \g_fastgraph_driver_capture_bool`.

> [!WARNING]
> **Cấm tuyệt đối truy cập ký hiệu nội bộ:** Người dùng và tác giả mở rộng **không được phép** gọi, đọc trực tiếp hoặc thay đổi các macro/biến bắt đầu bằng tiền tố nội bộ như `\__fastgraph_*`, `\l__fastgraph_*`, `\g__fastgraph_*` (bao gồm `\g__fastgraph_obj_<id>_prop`, `\g__fastgraph_registry_prop`, `\g__fastgraph_uid_int`, `\g__fastgraph_tikz_styles_prop`) hoặc `\c__fastgraph_*`. Những ký hiệu này không thuộc cam kết ổn định API và mọi thay đổi trực tiếp sẽ phá vỡ cơ chế **Fail-Before-Commit** và kiểm tra UID của bộ lưu trữ. Luôn tương tác thông qua `\GraphVal`, `\GraphPrint`, `\GraphGet`, hoặc các hàm công khai `\fastgraph_*`.

---

### 6.5. Bảng Đồng bộ Lệnh Vẽ & Theme Chuẩn (`design-013` — Phương án A)
| Nhóm | Lệnh chuẩn mới (`\Graph*`) | Lệnh cũ tương thích |
|---|---|---|
| **Theme & Cấu hình** | `\GraphTheme`, `\GraphDefineTheme`, `\GraphThemeStyle`, `\GraphSetup`, `\GraphSetupPush`, `\GraphSetupPop`, `\GraphVersion`, `\GraphVersionDate`, `\GraphRequireVersion`, `\GraphClearWorkspace`, `\GraphScopeBegin`, `\GraphScopeEnd` (và môi trường `GraphScope`) | — |
| **Truy xuất giá trị** | `\GraphVal`, `\GraphValStrict`, `\GraphGet`, `\GraphPrint` | — |
| **Vẽ & Xuất tọa độ** | `\GraphDraw`, `\GraphDrawEdges`, `\GraphDrawVertices`, `\GraphDrawHighlightPath`, `\GraphDrawStep`, `\GraphDrawTree`, `\GraphDrawHull`, `\GraphDrawGrid`, `\GraphExportCoords` | `\GraphDraw`, `\GraphDrawEdges`, `\GraphDrawVertices`, `\GraphDrawHighlightPath`, `\GraphDrawStep`, `\GraphDrawTree`, `\GraphDrawHull`, `\GraphDrawGrid`, `\GraphExportCoords` |

---

### Chuẩn Theme & Cầu nối `.cls` (`design-015`)
- **Bộ 4+1 Theme chuẩn (`kebab-case`, tự nhận `_` → `-`):** `sgk-vietnam` (mặc định), `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, và `class-sync`.
- **API thống nhất:** `\GraphTheme{<tên>}` (đổi cục bộ trong nhóm TeX), `\GraphTheme*{<tên>}` (đổi toàn cục), `\GraphDefineTheme{<tên>}[<base>]{<keys>}` (argspec `{ m O{sgk-vietnam} m }`, kế thừa từ `<base>`), và `\GraphThemeStyle{<element>}` (thuần mở rộng, trả về style TikZ của `vertex`, `edge`, `highlight`, `bridge`, `weight`, `canvas`, `bg`).
- **Cầu nối `.cls` (`class-sync`):** Khi bộ thiết kế sách `.cls` định nghĩa Layer 1 Semantic Tokens (`tcCanvas`, `tcInk`, `tcPrimary`, `tcSecondary`, `tcAccent`, `tcHighlight`, `tcMuted`, `tcAxis`, `tcGrid`, `\tcClassBWMode`, `\tcClassLineWidth`, `\tcClassLabelFont`) và đặt `\tcClassThemeActive`, gói tự động đồng bộ theo `.cls` tại `begindocument`.

<a id="sec-7-diagnostics"></a>
## 7. Thông báo Chẩn đoán & Xử lý Lỗi (`l3msg` Diagnostics)

Tất cả **27 thông báo** đều được khai báo trong module `fastgraph` tại `src/fastgraph-kernel.sty` ở mức độ **`error`** (`\msg_new:nnnn`). Nhờ thiết kế **Fail-Before-Commit**, khi phát sinh bất kỳ lỗi nào dưới đây trong lúc tạo mới đối tượng, vùng nháp bị hủy sạch và ID đích không bị đăng ký lỗi dở dang.

| # | Message ID | Mức độ | Thông điệp gốc & Mô-đun kích hoạt chính | Điều kiện kích hoạt & Cách khắc phục |
| :-: | :--- | :---: | :--- | :--- |
| 1 | `conflicting-id` | `error` | *Command `#1' received both positional ID `#2' and key `id=...'.* (`fastgraph-parser`) | Truyền đồng thời cả `{id}` ở vị trí thứ nhất lẫn `id=...` trong `[...]`. Chỉ chọn một trong hai dạng Dual-Entry. |
| 2 | `missing-id` | `error` | *Command `#1' requires a target ID (`{<id>}' or `[id=<id>, ...]').* (`fastgraph-parser`, `fastgraph-exam`) | Gọi lệnh yêu cầu ID mà bỏ trống cả vị trí 1 lẫn khóa `id=` (hoặc `GraphFormatShortAnswer` thiếu cả đường dẫn lẫn `value=`). Bổ sung ID mục tiêu hoặc `value=`. |
| 3 | `invalid-id` | `error` | *Identifier `#1' is invalid or is a reserved keyword.* (`fastgraph-store`, `fastgraph-tree`, `fastgraph-tikz-themes`) | Tên ID hoặc tên đỉnh chứa ký tự ngoài `[A-Za-z0-9_\-]`, không bắt đầu bằng chữ cái, trùng 8 từ khóa cấm (`na`, `inf`, `-inf`, `true`, `false`, `auto`, `all`, `none`), hoặc `\GraphTikzDefineStyle` đặt trùng 1 trong 5 tên theme dựng sẵn. |
| 4 | `duplicate-id` | `error` | *Identifier `#1' is already registered.* (`fastgraph-store`, `fastgraph-tree`) | Đối tượng trong `fastgraph` bất biến nên không được ghi đè ID đã tồn tại. Đổi sang một ID mới chưa từng đăng ký. |
| 5 | `unknown-id` | `error` | *Unknown object ID `#1' in command `#2'.* (`fastgraph-core`, `analyze`, `algebra`, 10 mô-đun `algo`, `table-driver`, `tikz-driver`, `tikz-themes`, `exam`) | Tham chiếu đối tượng hoặc tên theme chưa được tạo. Khai báo đối tượng trước khi truy vấn/chạy thuật toán/vẽ. |
| 6 | `wrong-object-kind` | `error` | *Object `#1' has kind `#2', but `#3' is required.* (`fastgraph-core`, `analyze`, `algebra`, 10 mô-đun `algo`, `table-driver`, `tikz-driver`, `exam`) | Truyền sai loại đối tượng (ví dụ truyền kết quả `mst` cho `\GraphNew`/`\GraphTransform`, hoặc truyền `farey` mode `order` vào `\GraphDrawTree`). Kiểm tra bảng `kind` đầu vào tương ứng. |
| 7 | `mismatched-result-graph` | `error` | *Result `#1' does not belong to graph `#2'.* (`fastgraph-store`, `fastgraph-exam`, `tikz-driver`) | `graph_id` hoặc `graph_uid` trong đối tượng kết quả không khớp đồ thị đang truyền (ví dụ dùng kết quả từ đồ thị khác). Chạy lại thuật toán trên đúng đồ thị hiện tại. |
| 8 | `unknown-key` | `error` | *Unknown key `#2' in module `fastgraph / #1'.* *(Mọi module `l3keys` có khóa `unknown`)* | Sai chính tả tên khóa kebab-case hoặc truyền nhầm khóa sang lệnh khác. Đối chiếu Mục 3 để dùng đúng tên khóa của module. |
| 9 | `missing-required-key` | `error` | *Command `#1' is missing required key `#2'.* *(Các module bắt buộc `into`, `op`, `code`, `start`, `source`, `sink`, `points`, `vertices`, `rows`, `cols`, `highlight`, `trace`)* | Thiếu khóa bắt buộc của lệnh đang gọi (như quên `into=` khi gọi solver, quên `trace=` trong `\GraphDrawStep`, quên `highlight=` trong `\GraphDrawHighlightPath`). |
| 10 | `multiple-graph-sources` | `error` | *Graph `#1' specifies more than one structure source.* (`fastgraph-core`) | `\GraphNew` nhận từ 2 khóa nguồn cấu trúc trở lên trong `{edges, adj-matrix, weight-matrix, preset}`. Chỉ giữ tối đa 1 khóa cấu trúc. |
| 11 | `invalid-edge-syntax` | `error` | *Invalid edge specification `#1'.* (`fastgraph-parser`, `fastgraph-geo`) | Cú pháp cạnh trong `edges=` hoặc `labels=` không hợp lệ (dùng `->` ở đồ thị vô hướng khi sai phân cách, thiếu đầu nút, hoặc định dạng trọng số/màu hỏng). Sửa về dạng `u--v/w:color` hoặc `u->v/w`. |
| 12 | `multigraph-not-enabled` | `error` | *Graph `#1' has loop or parallel edge `#2' with `multigraph=false'.* (`fastgraph-parser`) | Có khuyên (`u--u`) hoặc cạnh song song khi `multigraph=false` (mặc định). Bổ sung `multigraph=true` trong `\GraphNew` hoặc loại bỏ cạnh lặp. |
| 13 | `invalid-matrix-shape` | `error` | *Invalid or asymmetric matrix in graph `#1'.* (`fastgraph-parser`, `fastgraph-lattice`) | Ma trận không vuông, số chiều không khớp `vertex_count`, không đối xứng khi `directed=false`, hoặc `\GraphLatticePolygon` có $< 3$ đỉnh hay tọa độ không hợp lệ. |
| 14 | `invalid-preset-spec` | `error` | *Invalid preset specification `#1'.* (`fastgraph-core`) | Tên preset sai hoặc tham số nguyên vi phạm miền ràng buộc (như `cycle:2`, `wheel:3`, `{regular:5,3}` có $nk$ lẻ, `{turan:3,4}` có $n < r$, hay quên bọc ngoặc nhọn `{bipartite:2,3}`). |
| 15 | `invalid-number-format` | `error` | *Invalid rational or number format `#1'.* (`fastgraph-parser`, `tree`, `analyze`, `algebra`, `algo-tournament`, `geo`, `lattice`, `grid`) | Chuỗi không phân tích được sang số nguyên / `BigRat` hợp lệ (ví dụ phần tử ngoài `[1, k+2]` trong `\GraphFromPrufer`, phần tử không phải số nguyên trong Havel–Hakimi/Landau, `threshold <= 0` hoặc `tol < 0`). |
| 16 | `unknown-vertex` | `error` | *Vertex `#1' does not exist in graph `#2'.* (`algo-basic`, `algo-path`, `algo-mst`, `algo-euler`, `algo-hamilton`, `algo-matching`, `algo-flow`) | `start`, `end`, `source`, `sink`, `left`, hoặc `right` nhắc tới đỉnh không có trong tập đỉnh của đồ thị. Kiểm tra danh sách `<id>.vertices`. |
| 17 | `negative-weight-dijkstra` | `error` | *Graph `#1' contains negative-weight edge `#2'.* (`fastgraph-algo-path`, `fastgraph-algo-euler`) | `\GraphDijkstra` hoặc `\GraphEuler[chinese-postman=true]` gặp cạnh trọng số âm. Chuyển sang `\GraphFloydWarshall` nếu cần trọng số âm. |
| 18 | `negative-capacity` | `error` | *Graph `#1' contains negative-capacity edge `#2'.* (`fastgraph-algo-flow`) | `\GraphFlow` gặp cạnh có trọng số/dung lượng âm. Đảm bảo mọi dung lượng $\ge 0$. |
| 19 | `incompatible-algorithm-option` | `error` | *Incompatible option in `#1': #2.* *(Core, Analyze, hầu hết mô-đun Algo, Geo, Lattice, Grid, Exam)* | Tổ hợp khóa mâu thuẫn: dùng `degree-sequence`/`score-sequence` kèm ID đồ thị; dùng `algorithm=fleury` hoặc `chinese-postman=true` hoặc `GraphMST` trên đồ thị có hướng; `start` ở Kruskal; `source==sink`; không chọn đúng 1 chế độ ở `\GraphFarey`; `holes` ngoài bàn cờ ở `\GraphGridTile`; hoặc tham số enum ngoài tập hợp lệ (`decimals`, `decimal-mark`, `mode`, `layout`). |
| 20 | `not-bipartite` | `error` | *Graph `#1' is not bipartite.* (`fastgraph-algo-matching`) | `\GraphMatching` chạy trên đồ thị có chu trình lẻ hoặc phân hoạch `left`/`right` chứa cạnh cùng phía. |
| 21 | `not-tournament` | `error` | *Graph `#1' is not a valid tournament.* (`fastgraph-algo-tournament`) | Đồ thị đưa vào `\GraphTournament` thiếu hướng hoặc giữa hai đỉnh có $0$ hay $\ge 2$ cung nối. |
| 22 | `not-planar-operation` | `error` | *Graph `#1' is not planar in command `#2'.* (`fastgraph-core`, `fastgraph-algo-coloring`) | `\GraphTransform[op=dual]` hoặc `\GraphColoring[mode=planar-5color]` phát hiện đồ thị không thỏa điều kiện phẳng ($m > 3n - 6$ hoặc đồ thị Petersen). |
| 23 | `invalid-property-path` | `error` | *Invalid dot-notation property path `#1'.* (`fastgraph-access`) | Đường dẫn truyền cho `\GraphPrint`, `\GraphGet`, hoặc driver thiếu dấu chấm phân tách `<id>.<prop>` hoặc tên trường không tồn tại trong đối tượng. |
| 24 | `protected-macro-target` | `error` | *Cannot overwrite protected control sequence `#1'.* (`fastgraph-access`, `fastgraph-exam`) | Khóa `into=\macro` ở `\GraphGet` hoặc `\GraphFormatShortAnswer` không phải đúng 1 control sequence đơn, hoặc trùng tên macro được bảo vệ (`def`, `edef`, `gdef`, `xdef`, `let`, `box`, `begin`, `end`, `document`, `section`, `GraphVal`, `GraphNew`, `GraphPrint`, `GraphGet`, và `GraphFormatShortAnswer` trong Exam). |
| 25 | `trace-not-enabled` | `error` | *Trace was not recorded for result `#1'.* (`fastgraph-table-driver`, `fastgraph-tikz-driver`) | Truyền kết quả có `trace_enabled != true` (hoặc thiếu trace) vào `\GraphPrintTraceTable` / `\GraphDrawStep`. Bổ sung `trace=true` khi gọi solver. |
| 26 | `insufficient-tf-candidates` | `error` | *Insufficient verified True/False candidates for `#1' at level `#2'.* (`fastgraph-exam`) | Không đủ ứng viên đã kiểm chứng ở ít nhất 1 mức (`NB`, `TH`, `VD`, `VDC`) trong `\GraphBuildTrueFalse`, hoặc đối tượng `result` gắn kèm có trạng thái `limit-exceeded` / `heuristic-failed`. |
| 27 | `short-answer-overflow` | `error` | *Value `#1' (formatted as `#2') cannot fit in the 4-cell short-answer box.* (`fastgraph-exam`) | Giá trị sau khi định dạng vẫn $> 4$ ký tự (hoặc là `inf`/`-inf`/`na`, hoặc phân số vô hạn tuần hoàn như `1/3` khi `decimals=auto`). Dùng `decimals=0..3` thích hợp hoặc kiểm tra giá trị nguồn hữu hạn trong biên 4 ký tự. |

---

<a id="sec-8-pitfalls"></a>
## 8. Bẫy Thường gặp & Thực hành Chuẩn (Common Pitfalls & Best Practices)

1. **Quên bọc `{...}` quanh giá trị chứa dấu phẩy bên trong cặp `[...]`:** `l3keys` tách các cặp khóa–giá trị theo dấu phẩy ở cấp ngoài cùng. Mọi giá trị tự thân chứa dấu phẩy như `preset={bipartite:2,3}`, `preset={turan:7,3}`, `preset={regular:6,3}`, `holes={(1,1),(4,4)}`, `frobenius={6,11}` hoặc `edge-style={draw=red, dashed}` **bắt buộc phải bọc thêm ngoặc nhọn `{...}`**.
2. **Nhầm `\GraphVal` với `\GraphPrint` / `\GraphGet` về Lazy Cache:** `\GraphVal{G.is_planar}` hay `\GraphVal{G.spanning_trees}` khả mở rộng hoàn toàn nên **không** tự tính nhóm Lazy Cache; nếu chưa làm ấm trước sẽ trả về `na` âm thầm! Nếu muốn dùng `\GraphVal{G.spanning_trees}` bên trong `\fpeval`/`\inteval`, hãy gọi trước `\GraphAnalyze{G}[fields=kirchhoff]` (hoặc để `\GraphPrint`/`\GraphGet` tự warm trước đó).
3. **Quên bật `trace=true` khi dùng driver vết:** Mặc định ở mọi solver là `trace=false` nhằm tiết kiệm bộ nhớ token list và tốc độ biên dịch. Nếu truyền kết quả mặc định đó vào `\GraphPrintTraceTable` hoặc `\GraphDrawStep` sẽ lập tức gặp lỗi `trace-not-enabled`.
4. **Cờ boolean trong `\GraphAlgebra`:** Khác với tên gọi giao diện (`laplacian`, `incidence`, `count-triangles`, `check-friendship`), trong mã nguồn `v2.0.0` chỉ có khóa `spectrum` (mặc định `false`) điều khiển có chạy 35 vòng lặp Jacobi hay đặt `lambda_max`/`lambda_min`/`spectrum` thành `na`; các khóa còn lại luôn được tính cùng lần chạy `algebra`.
5. **Lỗi tràn 4 ô với phân số tuần hoàn ở `\GraphFormatShortAnswer`:** Khóa `decimals=auto` chỉ xuất thập phân chính xác đối với phân số có mẫu là tích lũy thừa của $2$ và $5$. Với `1/3` hay bậc trung bình `10/3`, chế độ `auto` kích hoạt `short-answer-overflow`; hãy chỉ định tường minh `decimals=2` (hoặc `1`, `0`) để làm tròn half-away-from-zero thành `"0,33"`.
6. **Ghi đè ID đối tượng & ghi đè macro hệ thống:** Mọi đối tượng lưu trong registry đều **bất biến** (`duplicate-id` nếu khai báo lại tên ID); đồng thời `into=\<macro>` trong `\GraphGet` và `\GraphFormatShortAnswer` luôn gán cục bộ bằng `\tl_set_eq:NN` và nghiêm cấm các tên nhân TeX/LaTeX/gói như `\def`, `\section`, `\GraphVal`. Hãy đặt tên macro đích riêng của người dùng (ví dụ `\fgAns`, `\fgValTau`).
7. **Nhầm phạm vi khối khi vẽ TikZ phân lớp:** Các lệnh `\GraphDrawEdges`, `\GraphDrawHighlightPath`, `\GraphDrawVertices`, `\GraphExportCoords` **không tự tạo `tikzpicture`**, mà phải đặt bên trong `\begin{tikzpicture}...\end{tikzpicture}` với cùng thông số `width` và `scale` giữa các lớp để mọi tọa độ neo `(fgV-<v>)` khớp 100%. Trong khi đó 5 lệnh `\GraphDraw*` dùng `context=auto` để tự bọc khi cần.
8. **Chạy `step=beamer` trong tài liệu `article`:** `\GraphDrawStep{G}[trace=T, step=beamer]` an toàn khi biên dịch dưới lớp `article` hay kiểm thử `l3build`: vì `\only` không tồn tại ngoài Beamer, driver tự hạ cấp mượt mà về vẽ khung trạng thái cuối `trace_count` thay vì văng lỗi undefined control sequence.
9. **Gói phụ & chế độ toán học khi dùng ma trận / TikZ:** Vì `fastgraph-access.sty` là tầng L5 thuần tính toán (không tự nạp `amsmath`), bất cứ khi nào gọi `\GraphPrint{G.adj_matrix}` (tự suy diễn `fmt=matrix` dùng `\begin{pmatrix}`) hoặc `\GraphPrintMatrix{G}[delimiters=bracket]`, hãy nạp `\usepackage{amsmath}` trong preamble. Lưu ý thêm rằng `\GraphPrintMatrix` tự động bọc `$ ... $` quanh ma trận (`paren`/`bracket`) nên **không** đặt bên trong `\[ ... \]` hoặc `$ ... $` (gây lỗi `! Display math should end with $$`). Tương tự, các theme đều phát mũi tên `>={Stealth[...]}`, được cung cấp sẵn khi `\usepackage{fastgraph}` hoặc `fastgraph-tikz-driver` tự gọi `\usetikzlibrary{arrows.meta,calc,positioning}`.
10. **Hạn mức tìm kiếm chính xác ở bài toán NP-khó & Lưới:** `\GraphHamilton` giới hạn mặc định `vertex-limit=12` và `search-limit=200000`; `\GraphExtremal` dùng nhánh cận chính xác Max-Cut chỉ đến $n \le 16$ rồi tự chuyển sang local search; `\GraphLatticePolygon` liệt kê tọa độ điểm biên/trong khi các cận $\le 2000$ / $\le 4000$. Đừng quên kiểm tra trường `<id>.status` (`limit-exceeded`) trước khi truyền `result=` vào `\GraphBuildTrueFalse`.
11. **Tọa độ hình học rất lớn khi vẽ TikZ:** Tọa độ có giá trị tuyệt đối $> 50$ sẽ được tự động tịnh tiến tâm và thu gọn về span 12 cm nếu `width=auto`. Nếu muốn chèn thêm nét TikZ tự do khớp hình đã tự co giãn đó, luôn dùng `\GraphExportCoords` ngay trong cùng `tikzpicture` thay vì dùng lại tọa độ thô ban đầu.
12. **Khác biệt Engine (`pdflatex` vs `xelatex`/`lualatex`) với Tiếng Việt:** Toàn bộ bộ giải toán và PRNG trong `fastgraph` dùng `expl3` thuần túy nên kết quả giống nhau 100% ở mọi engine. Tuy nhiên, `\GraphExplainEuler`, `\GraphPrintTraceTable`, `\GraphPrintProofBox[lang=vi]`, và `\GraphPrintTrueFalseItems` xuất văn bản UTF-8 tiếng Việt có dấu trực tiếp: với `pdflatex` cần nạp `\usepackage[utf8]{inputenc}` + `\usepackage[T5]{fontenc}` (hoặc `\usepackage[vietnamese]{babel}`), còn với `xelatex`/`lualatex` nên kết hợp `fontspec` chọn phông Unicode hỗ trợ đầy đủ tiếng Việt.
13. **Hạn chế đã biết của `fastgraph v2.0.0` ở `\GraphConvexHull` (`calipers=true`):** Trong `src/fastgraph-geo.sty`, hàm `\__fastgraph_ch_run_calipers:` dùng chung hai thanh ghi tạm `\l__fastgraph_geo_tmpa_int` và `\l__fastgraph_geo_tmpb_int` với `\__fastgraph_ch_record_antipodal:nn`. Nếu tập điểm tạo thành bao lồi có cặp cạnh đối song song (như hình chữ nhật) **và** có điểm nội địa đứng trước đỉnh bao lồi cuối khiến chỉ số điểm đối cực vượt `hull_count`, bước kiểm tra cạnh song song có thể gây lỗi TeX `\__int_sep:`. Khi gặp trường hợp này, hãy đặt các đỉnh bao lồi lên đầu danh sách `points` hoặc tắt `calipers=false`.
