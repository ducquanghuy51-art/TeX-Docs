# Đánh giá `GraphCompute` đối chiếu với `AGENTS.md` và Quy chuẩn `TeXAtlas`

- **Ngày đánh giá:** `2026-12-04`
- **Phạm vi:** Gói `GraphCompute/` (`fastgraph.sty` v2.0.0) và dữ liệu đồng bộ trên `TeXAtlas` (`TeXAtlas/src/data/libraries/graphCompute.ts`)
- **Tham chiếu chuẩn:**
  - `AGENTS.md` (Mục 3, 4, 5, 7, 8, 9)
  - `.agents/rules/compute-package-standards.md`, `api-syntax-and-theme-standards.md`, `testing-standards.md`, `texatlas-and-compute-sync-standards.md`
  - Chuẩn đối xứng đã hoàn thiện trên `GeoCompute` & `FuncCompute`

---

## 1. Tóm tắt Điều hành (Executive Summary)

`GraphCompute` có **nền tảng lõi và hạ tầng kiểm soát chất lượng rất tốt**: cấu trúc thư mục gốc sạch chuẩn, `gate/check.py` đạt `55/55` lệnh API, `qa/lint_dag.py` sạch cả `src/` lẫn `drivers/`, có `32` tệp kiểm thử hồi quy `l3build` (bao gồm cả cặp kiểm thử hợp đồng `900` và `901`), và **100% lệnh công khai đã dùng `\NewDocumentCommand` / `\NewExpandableDocumentCommand`**.

Tuy nhiên, khi đối chiếu với **chuẩn mới nhất tại `AGENTS.md` Mục 8 & Mục 9** (vừa được chuẩn hóa đồng bộ trên `GeoCompute` và `FuncCompute`), `GraphCompute` đang có **4 khoảng trống lớn**:

1. **Thiếu toàn bộ Nhóm 1 (`Cấu hình, Phiên bản & Phạm vi`):** Chưa có `\GraphVersion`, `\GraphVersionDate`, `\GraphRequireVersion`, `\GraphSetup`, `\GraphSetupPush` / `\GraphSetupPop`, `\GraphScopeBegin` / `\GraphScopeEnd` (`GraphScope`), và `\GraphClearWorkspace`.
2. **Thiếu `\GraphValStrict` và còn tồn dư cú pháp cũ trong tài liệu API:** `\GraphVal` đã mở rộng động (`:ee` + `\prop_item:cn`), nhưng chưa có `\GraphValStrict`; một số ví dụ trong tài liệu `api/` vẫn còn cú pháp cũ `\GraphNew[id=..., ...]` (vi phạm `design-016`).
3. **Hệ thống Theme chưa đối xứng hoàn toàn (`AGENTS.md` Mục 9.3 & `design-016`):** Đã có `4+1` theme và cầu nối `.cls` (`tcCanvas`, `tcInk`, `tcPrimary`, hook `begindocument`), nhưng `\GraphDefineTheme` vẫn dùng chữ ký `{ m o }` kèm `\peek_catcode:NTF` (vi phạm `design-016`) và thiếu `\GraphThemeStyle { m }`.
4. **Chưa chuẩn hóa trên `TeXAtlas` (`AGENTS.md` Mục 8):** Chưa có taxonomy riêng trong `TeXAtlas/scripts/sync-compute-libraries.mjs` (đang rơi về 3 nhóm thô kiểu `Bảng 2.1...`), chưa có `mwe-registry/graphCompute.mjs`, và kiểm thử render `--strict` đang lỗi **`19/55` lệnh (`failed=19`)**.

---

## 2. Kết quả Kiểm chứng Tự động Hiện tại

| Công cụ kiểm chứng | Kết quả quan sát | Trạng thái |
| :--- | :--- | :--- |
| `python GraphCompute/gate/check.py` | `API check passed: GraphCompute (3/3 skeleton, 8+6 canonical structure, 55/55 commands, naming OK, 0 broken links)` & `Gate check passed: GraphCompute` | **Đạt (`exit 0`)** |
| `python GraphCompute/qa/lint_dag.py` | `LINT-SRC: src/ clean`, `LINT-DRIVERS: drivers/ clean` | **Đạt (`exit 0`)** |
| `GraphCompute/testfiles/*.lvt` | Có 32 tệp `.lvt`, gồm `fastgraph-900-contract-syntax-theme.lvt` và `fastgraph-901-nodraw-guard.lvt` | **Có nền tảng tốt** |
| `node TeXAtlas/scripts/verify-renders.mjs graph-compute --strict` | `[graph-compute:strict] total=55 \| passed=36 \| failed=19` | **Không đạt (`exit 1`)** |

---

## 3. Đánh giá Chi tiết theo từng Mục `AGENTS.md`

### 3.1. Cấu trúc gói & Quy tắc Cấm (`AGENTS.md` Mục 3) — **Đạt**

- **Thư mục gốc `GraphCompute/`:** Đầy đủ tệp quản trị (`.gitignore`, `AGENTS.md`, `build.lua`, `CHANGELOG.md`, `LICENSE`, `README.md`) và các thư mục chuẩn (`api/`, `build/`, `design/`, `drivers/`, `examples/`, `gate/`, `manuals/`, `plans/`, `qa/`, `reviews/`, `scripts/`, `support/`, `testfiles/`, `tests/`). Không phát hiện thư mục ngoài chuẩn (`bench/`, `tools/`, `src-draw/`, `attic/`...).
- **Tách tầng `src/` và `drivers/`:** `lint_dag.py` xác nhận `src/ clean` và `drivers/ clean`.
- **Nạp tùy chọn gói (`src/fastgraph.sty`):** Hỗ trợ đầy đủ `[draw]`, `[nodraw]`, `[table]`, `[all]`, trong đó mặc định `table=true`, `draw=false`.

### 3.2. Nhóm 1: Cấu hình, Phiên bản & Phạm vi (`AGENTS.md` Mục 9.1) — **Chưa đạt**

- **Điểm tốt:** Toàn bộ `43` lệnh công khai trong `src/` & `drivers/*.sty` và `4` lệnh trong `drivers/fastgraph-tikz-themes.code.tex` đều khai báo bằng `\NewDocumentCommand` / `\NewExpandableDocumentCommand` (không còn `\cs_new_protected:Npn` thô cho lệnh người dùng).
- **Các lệnh còn thiếu so với chuẩn đối xứng `GeoCompute` / `FuncCompute`:**
  - **Phiên bản:** Thiếu `\GraphVersion`, `\GraphVersionDate` (`\NewExpandableDocumentCommand`), và `\GraphRequireVersion { m }` (kèm `l3msg` `version-too-old`).
  - **Cấu hình tập trung:** Thiếu `\GraphSetup { m }` (các khóa chuẩn như `on-error={error,warning,silent}`, `locale`, tùy chọn tính toán/hiển thị), `\GraphSetupPush`, `\GraphSetupPop`. Hiện chỉ có `\GraphDrawSet` / `\GraphTikzSet` (legacy) chuyên cho TikZ.
  - **Phạm vi & Dọn không gian tên:** Thiếu `\GraphScopeBegin`, `\GraphScopeEnd`, môi trường `GraphScope`, và `\GraphClearWorkspace`.

### 3.3. Truy xuất Giá trị & An toàn mở rộng `expl3` (`AGENTS.md` Mục 9.2) — **Đạt một phần**

- **Tệp `src/fastgraph-access.sty`:**
  - Đã có `\GraphVal { m }` (`\NewExpandableDocumentCommand`), `\GraphPrint { m O{} }`, `\GraphGet { m O{} }`.
  - `\GraphVal` dùng `\__fastgraph_acc_val_lookup:ee { \tl_trim_spaces:n {#1} } { ... }` gọi `\fastgraph_store_get_raw_expandable:nn` -> `\prop_item:cn { g__fastgraph_obj_#1_prop } {#2}` (đã mở rộng động khóa trước khi tra cứu `prop`).
- **Khoảng trống:**
  - **Thiếu `\GraphValStrict { m }`** (phát thông báo lỗi `l3msg` khi thiếu đối tượng hoặc sai tên trường, thay vì trả về `na` âm thầm như `\GraphVal`).

### 3.4. Hệ thống Theme & Cú pháp Lệnh (`AGENTS.md` Mục 5, Mục 9.3, `design-015`, `design-016`) — **Chưa đạt hoàn toàn**

- **Điểm đạt (`drivers/fastgraph-tikz-themes.code.tex`):**
  - Đủ `4+1` theme chuẩn `kebab-case`: `sgk-vietnam`, `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, `class-sync`.
  - Đã có cầu nối `.cls` (`\providecolor{tcCanvas}`, `tcInk`, `tcPrimary`, ...) và hook `begindocument`.
  - `\GraphTheme { s m }` đúng chữ ký `{ s m }`.
- **Vi phạm & Thiếu sót:**
  - `\GraphDefineTheme { m o }` (dòng 639–648) vẫn dùng argspec `o` và `\peek_catcode:NTF \c_group_begin_token` — **vi phạm trực tiếp `design-016`** (cấm `o` + peek thủ công). Cần chuẩn hóa về `{ m O{sgk-vietnam} m }` như `GeoCompute` / `FuncCompute`.
  - **Thiếu `\GraphThemeStyle { m }`** (`\NewExpandableDocumentCommand`).
  - Còn giữ tên lệnh legacy `\GraphTikzSet` / `\GraphTikzDefineStyle` song song với `\GraphDrawSet` / `\GraphDefineTheme`. Cần rà soát có giữ alias tương thích hay dọn theo lộ trình `CHANGELOG.md`.

### 3.5. Quy chuẩn `TeXAtlas` — Phân nhóm & Hiển thị MWE (`AGENTS.md` Mục 8) — **Chưa đạt**

1. **Phân nhóm trên `TeXAtlas` (`TeXAtlas/scripts/sync-compute-libraries.mjs`):**
   - `GraphCompute` **chưa có cấu hình trong `TAXONOMY_BY_PKG`**, nên `TeXAtlas/src/data/libraries/graphCompute.ts` đang bị fallback thành 3 nhóm thô lấy từ tiêu đề tài liệu API:
     1. `Bảng 2.1 — Toàn bộ 43 Lệnh LaTeX2e Hướng Người Dùng (41)`
     2. `Driver Trình bày & Vẽ (TikZ / Bảng) (12)`
     3. `Định danh gói, Engine hỗ trợ & Phụ thuộc (2)`
   - Vi phạm trực tiếp `AGENTS.md` Mục 8: Nhóm 1 không phải `1. Cấu hình, Phiên bản & Phạm vi`; chưa tách nhóm theo đối tượng (Khởi tạo & Sửa đồ thị / Phân tích & Thuộc tính / Cây & Duyệt / Đường đi ngắn nhất & Chu trình / Cây khung, Luồng & Cặp ghép / Tô màu, Cực trị & Giải đấu / Hình học rời rạc, Lưới & Tọa độ / Truy xuất & Bảng / Vẽ TikZ theo đối tượng / Hệ thống Theme).
2. **Kiểm thử render MWE `--strict` (`19/55` lỗi):**
   - Toàn bộ 19 lỗi đều có dạng `[COMPILE_ERROR]: txt=""`, rơi vào 2 nguyên nhân gốc:
     - **Chưa có `TeXAtlas/scripts/mwe-registry/graphCompute.mjs`:** Nhiều lệnh trình bày & vẽ (`\GraphDraw`, `\GraphDrawEdges`, `\GraphDrawVertices`, `\GraphDrawHighlightPath`, `\GraphDrawStep`, `\GraphDrawTree`, `\GraphDrawHull`, `\GraphDrawGrid`, `\GraphExportCoords`, `\GraphDefineTheme`, `\GraphTheme`, `\GraphFormatShortAnswer`) bị rơi vào MWE giữ chỗ `\GraphDraw{<id/arg>}` hoặc `\GraphTheme*{<id/arg>}`.
     - **Ví dụ trích từ `api/` dùng cú pháp cũ hoặc thiếu ngữ cảnh toán:** `\GraphNew`, `\GraphVal`, `\GraphPrint`, `\GraphGet`, `\GraphTournament`, `\GraphAnalyze` dùng lại đoạn ví dụ trong `api/` còn chứa cú pháp cũ `\GraphNew[id=Net, ...]` (không còn hợp lệ theo `{ m O{} }`), hoặc `\GraphPrintMatrix` sinh môi trường `bmatrix` ngoài chế độ toán `$...$`.
   - Danh sách đầy đủ **19 lệnh lỗi `--strict`**: `\GraphVal`, `\GraphPrint`, `\GraphGet`, `\GraphTournament`, `\GraphAnalyze`, `\GraphNew`, `\GraphFormatShortAnswer`, `\GraphPrintMatrix`, `\GraphDraw`, `\GraphDrawEdges`, `\GraphDrawVertices`, `\GraphDrawHighlightPath`, `\GraphDrawStep`, `\GraphDrawTree`, `\GraphDrawHull`, `\GraphDrawGrid`, `\GraphExportCoords`, `\GraphDefineTheme`, `\GraphTheme`.

---

## 4. Đề xuất Lộ trình Chuẩn hóa `GraphCompute` (3 Giai đoạn)

| Giai đoạn | Hạng mục công việc | Tiêu chuẩn nghiệm thu |
| :--- | :--- | :--- |
| **GĐ 1: Sửa lỗi `GraphCompute` lõi (`AGENTS.md` Mục 9)** | 1. Bổ sung Nhóm 1: `\GraphVersion`, `\GraphVersionDate`, `\GraphRequireVersion`, `\GraphSetup`, `\GraphSetupPush`, `\GraphSetupPop`, `\GraphScopeBegin`, `\GraphScopeEnd`, `GraphScope`, `\GraphClearWorkspace`.<br>2. Bổ sung `\GraphValStrict`.<br>3. Chuẩn hóa `\GraphDefineTheme { m O{sgk-vietnam} m }` (bỏ `o` + `\peek_catcode`), bổ sung `\GraphThemeStyle { m }`.<br>4. Cập nhật `testfiles/*.lvt` (thêm test cho Nhóm 1, `ValStrict`, `DefineTheme`, `ThemeStyle`) và dọn ví dụ cũ `[id=...]` trong `api/`. | `gate/check.py` exit `0`, `lint_dag.py` exit `0`, `l3build check` pass 100%. |
| **GĐ 2: Chuẩn hóa `TeXAtlas` Taxonomy (`AGENTS.md` Mục 8)** | Thêm `graph-compute` vào `TAXONOMY_BY_PKG` trong `TeXAtlas/scripts/sync-compute-libraries.mjs`: Nhóm 1 (`Cấu hình, Phiên bản & Phạm vi`), tách các nhóm tính toán/thuật toán rõ ràng, tách nhóm Vẽ TikZ theo đối tượng (Khung tổng hợp, Đỉnh/Cạnh/Đường đi, Cây/Bao lồi/Lưới & Xuất tọa độ), nhóm Bảng & Đề thi, và nhóm cuối `Hệ thống Theme`. | Không còn nhóm `Bảng 2.1...`, toàn bộ khóa tham số được liệt kê đầy đủ (không dùng `...`). |
| **GĐ 3: Tạo MWE Registry & Nghiệm thu `--strict`** | Tạo `TeXAtlas/scripts/mwe-registry/graphCompute.mjs` bao phủ 100% lệnh `graph-compute` (đặc biệt 19 lệnh lỗi + các lệnh Nhóm 1 & Theme mới), bảo đảm mọi `\GraphVal` / `\GraphPrint` / `\GraphPrintMatrix` / `\GraphDraw*` đều xuất kết quả thực tế (không `na`, không rỗng). | `sync-compute-libraries.mjs` + `npm run lint` + `npm run build` + `verify-renders.mjs graph-compute --strict` đạt **`failed=0`**. |
