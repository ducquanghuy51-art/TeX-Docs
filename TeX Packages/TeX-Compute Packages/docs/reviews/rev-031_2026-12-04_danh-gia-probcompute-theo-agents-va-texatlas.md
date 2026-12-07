# Đánh giá `ProbCompute` đối chiếu với `AGENTS.md` và Quy chuẩn `TeXAtlas`

- **Ngày đánh giá:** `2026-12-04`
- **Phạm vi:** Gói `ProbCompute/` (`fastprob.sty`) và dữ liệu đồng bộ trên `TeXAtlas` (`TeXAtlas/src/data/libraries/probCompute.ts`)
- **Tham chiếu chuẩn:**
  - `AGENTS.md` (Mục 3, 5, 7, 8, 9)
  - `.agents/rules/compute-package-standards.md`, `api-syntax-and-theme-standards.md`, `testing-standards.md`, `texatlas-and-compute-sync-standards.md`
  - Chuẩn đối xứng đã hoàn thiện trên `GeoCompute`, `FuncCompute`, `GraphCompute`, và `LinAlgCompute`

---

## 1. Tóm tắt Điều hành (Executive Summary)

`ProbCompute` có cấu trúc thư mục gốc gọn chuẩn, `gate/check.py` đạt `52/52` lệnh API, có `9` tệp `.lvt` (bao gồm cặp hợp đồng `900`/`901`), và 100% lệnh công khai dùng `\NewDocumentCommand` / `\NewExpandableDocumentCommand` / `\NewCommandCopy`.

Tuy nhiên, khi đối chiếu với **`AGENTS.md` (Mục 3, 5, 7, 8, 9)**, `ProbCompute` đang có **5 vấn đề cần xử lý**:

1. **`qa/lint_dag.py` đang FAIL (`exit 1`):** Báo `Unclassified loader modules: ['tikz-chart', 'tikz-cornell', 'tikz-driver', 'tikz-layouts', 'tikz-theme', 'tikz-tree']` — cần cập nhật khai báo phân loại các module TikZ trong `qa/lint_dag.py` để đạt `exit 0`.
2. **Thiếu 100% Nhóm 1 (`Cấu hình, Phiên bản & Phạm vi` — `AGENTS.md` §9.1):** Chưa có `\ProbVersion`, `\ProbVersionDate`, `\ProbRequireVersion`, `\ProbSetup`, `\ProbSetupPush`, `\ProbSetupPop`, `\ProbScopeBegin`, `\ProbScopeEnd`, môi trường `ProbScope`, và `\ProbClearWorkspace`.
3. **Truy xuất giá trị (`AGENTS.md` §9.2):** Thiếu `\ProbValStrict`, đồng thời `\ProbVal` trong `src/fastprob-access.code.tex` vẫn giữ nhánh parse `[id=...]` cũ (`\str_if_eq:nnTF{#1}{[}{\__fp_value_option:w}`).
4. **Hệ thống Theme chưa chuẩn hóa & còn lệnh trùng lặp (`AGENTS.md` §9.3 & `design-016`):**
   - `\ProbDefineTheme { m o }` trong `drivers/fastprob-tikz-theme.code.tex` vẫn dùng argspec `o` + `\peek_catcode:NTF \c_group_begin_token` (**vi phạm `design-016`**); cần chuẩn hóa về `{ m O{sgk-vietnam} m }`.
   - Thiếu `\ProbThemeStyle { m }`.
   - Còn tồn tại bộ lệnh Theme/Style cũ & song song: `\ProbTikzSet`, `\ProbDrawSet`, `\ProbTikzDefineStyle` (cùng cặp `*TikzDraw*` / `*Draw*` ở driver vẽ).
5. **Chưa chuẩn hóa trên `TeXAtlas` (`AGENTS.md` Mục 8):**
   - Chưa có cấu hình trong `TAXONOMY_BY_PKG` của `TeXAtlas/scripts/sync-compute-libraries.mjs`, bị rơi về 6 nhóm thô lấy từ tiêu đề tài liệu API (kể cả nhóm `Phân tầng kiến trúc (src/ ↔ drivers/) (3)` không phải nhóm tính năng người dùng).
   - Chưa có `TeXAtlas/scripts/mwe-registry/probCompute.mjs`, dẫn tới kiểm thử `--strict` thất bại **`32/52` lệnh (`passed=20 | failed=32`)**.

---

## 2. Kết quả Kiểm chứng Tự động Hiện tại

| Công cụ kiểm chứng | Kết quả quan sát | Trạng thái |
| :--- | :--- | :--- |
| `python ProbCompute/gate/check.py` | `API check passed: ProbCompute (3/3 skeleton, 8+6 canonical structure, 52/52 commands, naming OK, 0 broken links)` & `Gate check passed: ProbCompute` | **Đạt (`exit 0`)** |
| `python ProbCompute/qa/lint_dag.py` | `Unclassified loader modules: ['tikz-chart', 'tikz-cornell', 'tikz-driver', 'tikz-layouts', 'tikz-theme', 'tikz-tree']` | **Không đạt (`exit 1`)** |
| `ProbCompute/testfiles/*.lvt` | Có `9` tệp `.lvt`, gồm `900` và `901` | **Đạt tối thiểu** *(cần thêm `902` cho Nhóm 1/ValStrict)* |
| `node TeXAtlas/scripts/verify-renders.mjs prob-compute --strict` | `[prob-compute:strict] total=52 \| passed=20 \| failed=32` | **Không đạt (`exit 1`)** |

---

## 3. Đánh giá Chi tiết theo từng Mục `AGENTS.md`

### 3.1. Cấu trúc gói & `lint_dag.py` (`AGENTS.md` Mục 3) — **Cần sửa `lint_dag.py`**
- Thư mục gốc `ProbCompute/` đầy đủ các tệp chuẩn (`.gitignore`, `AGENTS.md`, `build.lua`, `CHANGELOG.md`, `LICENSE`, `README.md`) và các thư mục chuẩn (`api/`, `build/`, `design/`, `drivers/`, `examples/`, `gate/`, `manuals/`, `plans/`, `qa/`, `reviews/`, `scripts/`, `support/`, `testfiles/`, `tests/`).
- Tuy nhiên `python ProbCompute/qa/lint_dag.py` trả về `exit 1` vì danh sách module TikZ trong `drivers/` (`tikz-chart`, `tikz-cornell`, `tikz-driver`, `tikz-layouts`, `tikz-theme`, `tikz-tree`) chưa được phân loại trong script `lint_dag.py`.

### 3.2. Nhóm 1: Cấu hình, Phiên bản & Phạm vi (`AGENTS.md` Mục 9.1) — **Chưa đạt**
- **Điểm tốt:** Không có lệnh người dùng dùng `\cs_new_protected:Npn` thô (`Raw cs_new user cmds: []`).
- **Thiếu sót:** Thiếu toàn bộ 9 lệnh + 1 môi trường của Nhóm 1: `\ProbVersion`, `\ProbVersionDate`, `\ProbRequireVersion { m }`, `\ProbSetup { m }`, `\ProbSetupPush`, `\ProbSetupPop`, `\ProbClearWorkspace`, `\ProbScopeBegin`, `\ProbScopeEnd`, môi trường `ProbScope`.

### 3.3. Truy xuất Giá trị (`AGENTS.md` Mục 9.2) — **Chưa đạt hoàn toàn**
- `src/fastprob-access.code.tex` đã có `\ProbVal { m }`, `\ProbGet { m O{} }`, `\ProbPrint { m O{} }` (và `\ProbVal` đã trả về `na` khi thiếu ID/thuộc tính).
- **Thiếu `\ProbValStrict { m }`** (kiểm tra và phát thông báo theo `on-error`).
- `\ProbVal` vẫn giữ nhánh parse `[id=...]` cũ (`\__fp_value_option:w`).

### 3.4. Hệ thống Theme & Cú pháp Lệnh (`AGENTS.md` Mục 5, 9.3, `design-015`, `design-016`) — **Chưa đạt**
- **Điểm đạt (`drivers/fastprob-tikz-theme.code.tex`):** Có đủ `4+1` theme (`sgk-vietnam`, `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, `class-sync`) và cầu nối `.cls` (`tcCanvas`, hook `begindocument`).
- **Vi phạm & Thiếu sót:**
  - `\ProbDefineTheme { m o }` vẫn dùng `o` + `\peek_catcode:NTF \c_group_begin_token` (**vi phạm `design-016`**); cần chuẩn hóa về `{ m O{sgk-vietnam} m }`.
  - **Thiếu `\ProbThemeStyle { m }`** (`\NewExpandableDocumentCommand`).
  - Còn giữ `\ProbTikzSet`, `\ProbDrawSet`, `\ProbTikzDefineStyle` song song với `\ProbTheme`, `\ProbDefineTheme`.

### 3.5. Quy chuẩn `TeXAtlas` — Phân nhóm & Hiển thị MWE (`AGENTS.md` Mục 8) — **Chưa đạt**
1. **Phân nhóm trên `TeXAtlas`:** Chưa có trong `TAXONOMY_BY_PKG`, bị fallback thành 6 nhóm không chuẩn:
   - `Trình bày Sư phạm, Khảo thí & Đồ họa TikZ (drivers/) (23)`
   - `Driver Trình bày & Vẽ (TikZ / Bảng) (8)`
   - `Tổ hợp, Xác suất Cổ điển, Nhị thức & Biến cố (src/) (7)`
   - `Biến Ngẫu nhiên & Phân bố Xác suất (src/) (6)`
   - `Cây Xác suất, Bảng Chéo & Bayes (src/) (5)`
   - `Phân tầng kiến trúc (src/ ↔ drivers/) (3)`
2. **Kiểm thử render `--strict` (`32/52` lỗi):**
   - `32/52` lệnh fail `[COMPILE_ERROR]: txt=""` (gồm các lệnh bảng, đề thi, Cornell, vẽ TikZ và nhiều lệnh xác suất/phân bố chưa có MWE chuẩn tự chạy).

---

## 4. Đề xuất Lộ trình Chuẩn hóa `ProbCompute` (3 Giai đoạn)

| Giai đoạn | Hạng mục công việc | Tiêu chuẩn nghiệm thu |
| :--- | :--- | :--- |
| **GĐ 1: Sửa `lint_dag.py` & Chuẩn hóa lõi `ProbCompute` (`AGENTS.md` §9)** | 1. Cập nhật `qa/lint_dag.py` phân loại 6 module `tikz-*` để `lint_dag.py` đạt `exit 0`.<br>2. Bổ sung Nhóm 1: `\ProbVersion`, `\ProbVersionDate`, `\ProbRequireVersion`, `\ProbSetup`, `\ProbSetupPush`, `\ProbSetupPop`, `\ProbClearWorkspace`, `\ProbScopeBegin`, `\ProbScopeEnd`, `ProbScope`.<br>3. Bổ sung `\ProbValStrict { m }`.<br>4. Chuẩn hóa `\ProbDefineTheme { m O{sgk-vietnam} m }` (bỏ `o` + `\peek_catcode`), bổ sung `\ProbThemeStyle { m }`, và dọn/quy hoạch rõ `\ProbTikzSet`, `\ProbDrawSet`, `\ProbTikzDefineStyle`.<br>5. Cập nhật `api/*.md`, `CHANGELOG.md`, thêm `fastprob-902-group1-and-valstrict.lvt`. | `gate/check.py` exit `0`, `lint_dag.py` exit `0`, `l3build check` pass 100%. |
| **GĐ 2: Chuẩn hóa `TeXAtlas` Taxonomy (`AGENTS.md` §8)** | Thêm `prob-compute` vào `TAXONOMY_BY_PKG` trong `TeXAtlas/scripts/sync-compute-libraries.mjs`: `1. Cấu hình, Phiên bản & Phạm vi`, Tổ hợp & Xác suất cổ điển, Biến cố & Bao hàm-loại trừ, Cây xác suất/Bảng chéo/Bayes, Biến ngẫu nhiên & Phân bố xác suất, Truy xuất giá trị, Bảng biểu & Đề thi THPT, Vẽ TikZ tách theo đối tượng (Cây/Venn/Không gian mẫu, Phân bố/CDF/Pascal, Khung Cornell & Tọa độ), và nhóm cuối `Hệ thống Theme`. | Không còn nhóm `Phân tầng kiến trúc...` hay `(src/)`/`(drivers/)`. |
| **GĐ 3: Tạo MWE Registry & Nghiệm thu `--strict`** | Tạo `TeXAtlas/scripts/mwe-registry/probCompute.mjs` bao phủ 100% lệnh `prob-compute` (đặc biệt khắc phục toàn bộ 32 lệnh lỗi hiện tại). | `sync-compute-libraries.mjs` + `lint` + `build` + `verify-renders.mjs prob-compute --strict` đạt **`failed=0`**. |
