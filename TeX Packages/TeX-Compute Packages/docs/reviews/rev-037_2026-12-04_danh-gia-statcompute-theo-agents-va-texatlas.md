# Đánh giá `StatCompute` đối chiếu với `AGENTS.md` và Quy chuẩn `TeXAtlas`

- **Ngày đánh giá:** `2026-12-04`
- **Phạm vi:** Gói `StatCompute/` (`faststats.sty` + `fastplots.sty`) và dữ liệu đồng bộ trên `TeXAtlas` (`TeXAtlas/src/data/libraries/statCompute.ts`)
- **Tham chiếu chuẩn:**
  - `AGENTS.md` (Mục 3, 5, 7, 8, 9)
  - `.agents/rules/compute-package-standards.md`, `api-syntax-and-theme-standards.md`, `testing-standards.md`, `texatlas-and-compute-sync-standards.md`

---

## 1. Tóm tắt Điều hành (Executive Summary)

`StatCompute` có quy mô lớn nhất trong nhóm thống kê (`196` lệnh công khai) với nền tảng kỹ thuật rất sạch: cấu trúc thư mục gốc đạt chuẩn, `gate/check.py` pass `196/196` lệnh, `qa/lint_dag.py` pass (`10 parts loaded, 10 on disk, 0 problem(s)`), `l3build check` pass `11/11` (trên 3 engine), hệ thống Theme đã được chuẩn hóa về đúng 3 lệnh (`\StatTheme`, `\StatDefineTheme`, `\StatThemeStyle`), và **không có lệnh `*Tikz*` hay `\cs_new_protected:Npn` công khai**.

Tuy nhiên, đối chiếu với **`AGENTS.md` Mục 8 & Mục 9**, `StatCompute` còn **3 khoảng trống chính**:

1. **Thiếu 100% Nhóm 1 (`Cấu hình, Phiên bản & Phạm vi` — `AGENTS.md` §9.1):** Chưa có `\StatVersion`, `\StatVersionDate`, `\StatRequireVersion`, `\StatSetup`, `\StatSetupPush`, `\StatSetupPop`, `\StatClearWorkspace`, `\StatScopeBegin`, `\StatScopeEnd`, môi trường `StatScope` (dù đã có `\StatConfig`, `\StatResetAll`, `\StatDelete`).
2. **Thiếu `\StatValStrict` (`AGENTS.md` §9.2):** Đã có `\StatVal`, `\StatPrint`, `\StatGet`, `\StatValAt`, `\StatGetRaw`, `\StatGetMetrics`, `\StatValidate`, nhưng chưa có `\StatValStrict { m }` tuân thủ chính sách `on-error`.
3. **Chưa chuẩn hóa trên `TeXAtlas` (`AGENTS.md` Mục 8):**
   - Chưa có cấu hình trong `TAXONOMY_BY_PKG` của `TeXAtlas/scripts/sync-compute-libraries.mjs`, khiến `196` lệnh bị gom thô vào 3 nhóm mặc định.
   - Chưa có `TeXAtlas/scripts/mwe-registry/statCompute.mjs` (và cần kiểm tra cấu hình preamble `stat-compute` trong `verify-renders.mjs`), dẫn tới **`[stat-compute:strict] total=196 | passed=0 | failed=196`**.

---

## 2. Kết quả Kiểm chứng Tự động Hiện tại

| Công cụ kiểm chứng | Kết quả quan sát | Trạng thái |
| :--- | :--- | :--- |
| `python StatCompute/gate/check.py` | `API check passed: StatCompute (3/3 skeleton, 8+6 canonical structure, 196/196 commands, naming OK, 0 broken links)` & `Gate check passed: StatCompute` | **Đạt (`exit 0`)** |
| `python StatCompute/qa/lint_dag.py` | `10 parts loaded, 10 on disk, 0 problem(s)` | **Đạt (`exit 0`)** |
| `l3build check` (`StatCompute/`) | `11/11` tests (`faststats-000`..`901`) — `All checks passed` | **Đạt (`exit 0`)** *(cần thêm `902`)* |
| `node TeXAtlas/scripts/verify-renders.mjs stat-compute --strict` | `[stat-compute:strict] total=196 \| passed=0 \| failed=196` | **Không đạt (`exit 1`)** |

---

## 3. Đánh giá Chi tiết theo từng Mục `AGENTS.md`

### 3.1. Cấu trúc gói & Tách tầng (`AGENTS.md` Mục 3) — **Đạt**
- Đầy đủ tệp gốc chuẩn và `10` mô-đun `src/*.code.tex` + `faststats.sty`, `4` tệp `drivers/fastplots*`.

### 3.2. Nhóm 1: Cấu hình, Phiên bản & Phạm vi (`AGENTS.md` Mục 9.1) — **Chưa đạt**
- Toàn bộ `196` lệnh công khai dùng `\NewDocumentCommand` / `\NewExpandableDocumentCommand` / `\NewCommandCopy`.
- Chưa có bộ lệnh chuẩn hóa đối xứng Nhóm 1 (`\StatVersion`, `\StatVersionDate`, `\StatRequireVersion`, `\StatSetup`, `\StatSetupPush`, `\StatSetupPop`, `\StatClearWorkspace`, `\StatScopeBegin`, `\StatScopeEnd`, `StatScope`).

### 3.3. Truy xuất Giá trị (`AGENTS.md` Mục 9.2) — **Đạt một phần**
- Có `\StatVal` (`\NewExpandableDocumentCommand`), `\StatPrint`, `\StatGet`.
- **Thiếu `\StatValStrict { m }`**.

### 3.4. Hệ thống Theme (`AGENTS.md` Mục 9.3) — **Đạt**
- Đã dọn sạch các lệnh `*PlotTheme*` / `FastPlot*` ở đợt trước; hiện chỉ còn đúng 3 lệnh chuẩn `\StatTheme`, `\StatDefineTheme { m O{sgk-vietnam} m }`, `\StatThemeStyle { m }`.

### 3.5. Quy chuẩn `TeXAtlas` (`AGENTS.md` Mục 8) — **Chưa đạt**
- Chưa phân nhóm trong `TAXONOMY_BY_PKG` (`196` lệnh rơi về 3 nhóm thô).
- Chưa có `mwe-registry/statCompute.mjs` và toàn bộ `196/196` lệnh đều lỗi khi chạy `verify-renders.mjs stat-compute --strict`.

---

## 4. Đề xuất Lộ trình Chuẩn hóa `StatCompute` (3 Giai đoạn)

| Giai đoạn | Hạng mục công việc | Tiêu chuẩn nghiệm thu |
| :--- | :--- | :--- |
| **GĐ 1: Chuẩn hóa lõi `StatCompute` (`AGENTS.md` §9)** | 1. Bổ sung Nhóm 1 (`\StatVersion`, `\StatVersionDate`, `\StatRequireVersion`, `\StatSetup`, `\StatSetupPush`, `\StatSetupPop`, `\StatClearWorkspace`, `\StatScopeBegin`, `\StatScopeEnd`, `StatScope`).<br>2. Bổ sung `\StatValStrict { m }` tuân thủ `on-error`.<br>3. Cập nhật `api/*.md`, `CHANGELOG.md`, thêm `faststats-902-group1-and-valstrict.lvt`. | `gate/check.py` exit `0`, `lint_dag.py` exit `0`, `l3build check` pass 100%. |
| **GĐ 2: Chuẩn hóa `TeXAtlas` Taxonomy (`AGENTS.md` §8)** | Thêm `stat-compute` vào `TAXONOMY_BY_PKG` chia `206` lệnh thành các nhóm khoa học (Cấu hình/Phạm vi; Khởi tạo Dữ liệu Rời rạc/Tần số; Dữ liệu Phân nhóm; Biến Ngẫu nhiên & Chuỗi 2 chiều; Biến đổi & Lọc dữ liệu; Truy xuất Chỉ số/Thống kê mô tả; Xác suất/Tương quan/Bảng chéo; Truy xuất/Validate/Vòng đời; Xuất IR/Map; Vẽ Biểu đồ `fastplots`; Hệ thống Theme). | Không còn 3 nhóm thô, phân tách rõ từng nhóm chức năng. |
| **GĐ 3: Tạo MWE Registry & Nghiệm thu `--strict`** | Kiểm tra cấu hình `stat-compute` trong `verify-renders.mjs` và tạo `TeXAtlas/scripts/mwe-registry/statCompute.mjs` bao phủ 100% lệnh `stat-compute`. | `sync-compute-libraries.mjs` + `lint` + `build` + `verify-renders.mjs stat-compute --strict` đạt **`failed=0`**. |
