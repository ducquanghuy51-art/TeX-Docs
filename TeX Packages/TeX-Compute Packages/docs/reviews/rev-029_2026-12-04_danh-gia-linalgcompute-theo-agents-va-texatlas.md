# Đánh giá `LinAlgCompute` đối chiếu với `AGENTS.md` và Quy chuẩn `TeXAtlas`

- **Ngày đánh giá:** `2026-12-04`
- **Phạm vi:** Gói `LinAlgCompute/` (`fastlinalg.sty`) và dữ liệu đồng bộ trên `TeXAtlas` (`TeXAtlas/src/data/libraries/linAlgCompute.ts`)
- **Tham chiếu chuẩn:**
  - `AGENTS.md` (Mục 3, 5, 7, 8, 9)
  - `.agents/rules/compute-package-standards.md`, `api-syntax-and-theme-standards.md`, `testing-standards.md`, `texatlas-and-compute-sync-standards.md`
  - Chuẩn đối xứng đã hoàn thiện trên `GeoCompute`, `FuncCompute` và `GraphCompute`

---

## 1. Tóm tắt Điều hành (Executive Summary)

`LinAlgCompute` có **nền tảng cấu trúc, tách tầng và cổng kiểm tra tĩnh đạt chuẩn**: thư mục gốc sạch sẽ, `gate/check.py` đạt `60/60` lệnh API, `qa/lint_dag.py` sạch, có cặp kiểm thử hợp đồng `900`/`901`, và 100% lệnh công khai dùng `\NewDocumentCommand` / `\NewExpandableDocumentCommand` / `\NewCommandCopy`.

Tuy nhiên, so với chuẩn mới nhất tại **`AGENTS.md` Mục 8 & Mục 9** (đã hoàn thiện trên `GeoCompute`, `FuncCompute`, và `GraphCompute`), `LinAlgCompute` đang tồn tại **5 khoảng trống lớn** (nhiều hơn đáng kể so với `GraphCompute` ở thời điểm kiểm tra):

1. **Thiếu 100% Nhóm 1 (`Cấu hình, Phiên bản & Phạm vi`):** Chưa có `\LPVersion`, `\LPVersionDate`, `\LPRequireVersion`, `\LPSetup`, `\LPSetupPush`, `\LPSetupPop`, `\LPScopeBegin`, `\LPScopeEnd`, môi trường `LPScope`, và `\LPClearWorkspace`.
2. **Thiếu `\LPValStrict` & còn nhánh parse `[id=...]` cũ ở `\LPVal`:** Trong `src/lpcompute-store.code.tex`, chưa có `\LPValStrict` (`AGENTS.md` §9.2), đồng thời `\LPVal` vẫn còn nhánh `\str_if_eq:nnTF{#1}{[}{\__lpcompute_val_keys:w}` cho cú pháp cũ.
3. **Hệ thống Theme chưa chuẩn hóa & phình to lệnh trùng lặp (`AGENTS.md` §9.3 & `design-016`):**
   - `\LPDefineTheme { m o }` trong `drivers/lpcompute-tikz.code.tex` vẫn dùng argspec `o` kèm `\peek_catcode:NTF \c_group_begin_token` (vi phạm `design-016`).
   - Thiếu `\LPThemeStyle { m }`.
   - Còn tồn tại nhiều lệnh Theme/Style cũ & song song: `\LPTikzSet`, `\LPTikzDefineStyle`, `\LPTikzCornellSetup` cùng bộ alias `\LinAlgDrawSet`, `\LinAlgTikzDefineStyle`, `\LinAlgCornellSetup`.
4. **Dư thừa bộ alias tiền tố kép (`\LP*` + `\LinAlg*`):** Theo `design-013`, tiền tố chuẩn của gói là `\LP*`; nhưng hiện có tới gần một nửa trong `60` lệnh công khai là alias `\LinAlg*` (`\LinAlgSolve`, `\LinAlgMatrix`, `\LinAlgVal`, `\LinAlgTheme`, ...), khiến API trên `TeXAtlas` bị lặp đôi.
5. **Chưa chuẩn hóa trên `TeXAtlas` (`AGENTS.md` Mục 8):**
   - Chưa có cấu hình trong `TAXONOMY_BY_PKG` của `TeXAtlas/scripts/sync-compute-libraries.mjs`, bị rơi về 3 nhóm thô (`Quy chuẩn Cú pháp Lệnh (design-016) (30)`, `Driver Trình bày & Vẽ (TikZ / Bảng) (21)`, `Lệnh Tính toán & Xử lý (9)`).
   - Chưa có `TeXAtlas/scripts/mwe-registry/linAlgCompute.mjs`, dẫn tới kiểm thử `--strict` thất bại **`50/60` lệnh (`passed=10 | failed=50`)**.

---

## 2. Kết quả Kiểm chứng Tự động Hiện tại

| Công cụ kiểm chứng | Kết quả quan sát | Trạng thái |
| :--- | :--- | :--- |
| `python LinAlgCompute/gate/check.py` | `API check passed: LinAlgCompute (3/3 skeleton, 8+6 canonical structure, 60/60 commands, naming OK, 0 broken links)` & `Gate check passed: LinAlgCompute` | **Đạt (`exit 0`)** |
| `python LinAlgCompute/qa/lint_dag.py` | `T12: LPCompute layer checks passed` | **Đạt (`exit 0`)** |
| `LinAlgCompute/testfiles/*.lvt` | Có `8` tệp `.lvt`, bao gồm cặp kiểm thử hợp đồng `900` và `901` | **Đạt tối thiểu** *(nên mở rộng thêm test Nhóm 1/ValStrict)* |
| `node TeXAtlas/scripts/verify-renders.mjs linalg-compute --strict` | `[linalg-compute:strict] total=60 \| passed=10 \| failed=50` | **Không đạt (`exit 1`)** |

---

## 3. Đánh giá Chi tiết theo từng Mục `AGENTS.md`

### 3.1. Cấu trúc gói & Tách tầng (`AGENTS.md` Mục 3) — **Đạt**
- Thư mục gốc `LinAlgCompute/` có đủ các tệp chuẩn (`.gitignore`, `AGENTS.md`, `build.lua`, `CHANGELOG.md`, `LICENSE`, `README.md`) và các thư mục chuẩn (`api/`, `build/`, `design/`, `drivers/`, `examples/`, `gate/`, `manuals/`, `plans/`, `qa/`, `reviews/`, `scripts/`, `support/`, `testfiles/`, `tests/`).
- `lint_dag.py` xác nhận tách tầng `src/` và `drivers/` sạch (`T12: LPCompute layer checks passed`).

### 3.2. Nhóm 1: Cấu hình, Phiên bản & Phạm vi (`AGENTS.md` Mục 9.1) — **Chưa đạt**
- **Điểm tốt:** Không còn lệnh công khai nào dùng `\cs_new_protected:Npn` thô (`Raw cs_new user cmds: []`).
- **Thiếu sót:** Thiếu toàn bộ bộ lệnh Nhóm 1:
  - Phiên bản: `\LPVersion`, `\LPVersionDate`, `\LPRequireVersion { m }`.
  - Cấu hình tập trung: `\LPSetup { m }`, `\LPSetupPush`, `\LPSetupPop`.
  - Phạm vi & Dọn workspace: `\LPScopeBegin`, `\LPScopeEnd`, môi trường `LPScope`, `\LPClearWorkspace`.

### 3.3. Truy xuất Giá trị (`AGENTS.md` Mục 9.2) — **Chưa đạt hoàn toàn**
- Trong `src/lpcompute-store.code.tex` hiện có `\LPVal { m }`, `\LPPrint { m O{frac} }`, `\LPGet { m O{} }` (cùng 3 alias `\LinAlgVal`, `\LinAlgPrint`, `\LinAlgGet`).
- **Thiếu `\LPValStrict { m }`** (kiểm tra tồn tại ID/trường và phát `l3msg` theo `on-error`).
- `\LPVal` vẫn giữ nhánh tương thích `\str_if_eq:nnTF{#1}{[}{\__lpcompute_val_keys:w}` (tức nhận `[id=...]`).

### 3.4. Hệ thống Theme & Cú pháp Lệnh (`AGENTS.md` Mục 5, 9.3, `design-015`, `design-016`) — **Chưa đạt**
- **Điểm đạt (`drivers/lpcompute-tikz.code.tex`):** Đã có đủ `4+1` theme chuẩn (`sgk-vietnam`, `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, `class-sync`) và cầu nối `.cls` (`tcCanvas`, hook `begindocument`).
- **Vi phạm & Thiếu sót:**
  - `\LPDefineTheme { m o }` vẫn dùng `o` + `\peek_catcode:NTF \c_group_begin_token` (**vi phạm `design-016`**); cần đổi về `{ m O{sgk-vietnam} m }`.
  - **Thiếu `\LPThemeStyle { m }`** (`\NewExpandableDocumentCommand`).
  - Mục Theme bị phân mảnh với nhiều lệnh cũ/alias song song: `\LPTikzSet`, `\LPTikzDefineStyle`, `\LPTikzCornellSetup`, `\LinAlgDrawSet`, `\LinAlgTikzDefineStyle`, `\LinAlgCornellSetup`. (Có thể áp dụng Phương án B như đã làm cho `GraphCompute` để quy về đúng 3 lệnh chuẩn `\LPTheme`, `\LPDefineTheme`, `\LPThemeStyle`).

### 3.5. Quy chuẩn `TeXAtlas` — Phân nhóm & Hiển thị MWE (`AGENTS.md` Mục 8) — **Chưa đạt**
1. **Phân nhóm trên `TeXAtlas`:**
   - Do chưa có trong `TAXONOMY_BY_PKG`, `linAlgCompute.ts` đang bị fallback thành 3 nhóm thô:
     - `Quy chuẩn Cú pháp Lệnh (design-016) (30)`
     - `Driver Trình bày & Vẽ (TikZ / Bảng) (21)`
     - `Lệnh Tính toán & Xử lý (9)`
   - Không có nhóm `1. Cấu hình, Phiên bản & Phạm vi`, không tách nhóm giải hệ / ma trận / quy hoạch tuyến tính / bảng sư phạm / vẽ TikZ theo đối tượng / hệ thống Theme.
2. **Kiểm thử render `--strict` (`50/60` lỗi):**
   - Chỉ `10/60` lệnh pass, tới **`50/60` lệnh lỗi `[COMPILE_ERROR]: txt=""`** (do chưa có `mwe-registry/linAlgCompute.mjs` nên hầu hết rơi vào MWE giữ chỗ hoặc trích đoạn lỗi ngữ cảnh từ `api/`).
   - Nếu thống nhất dọn luôn các alias thừa `\LinAlg*` (hoặc giữ tách rõ nếu cần tương thích) và xây dựng `mwe-registry/linAlgCompute.mjs`, độ sạch của `LinAlgCompute` sẽ nâng ngang bằng `GeoCompute`, `FuncCompute` và `GraphCompute`.

---

## 4. Đề xuất Lộ trình Chuẩn hóa `LinAlgCompute` (3 Giai đoạn)

| Giai đoạn | Hạng mục công việc | Tiêu chuẩn nghiệm thu |
| :--- | :--- | :--- |
| **GĐ 1: Chuẩn hóa lõi `LinAlgCompute` (`AGENTS.md` §9)** | 1. Bổ sung Nhóm 1: `\LPVersion`, `\LPVersionDate`, `\LPRequireVersion`, `\LPSetup`, `\LPSetupPush`, `\LPSetupPop`, `\LPScopeBegin`, `\LPScopeEnd`, `LPScope`, `\LPClearWorkspace`.<br>2. Bổ sung `\LPValStrict { m }` (kèm `on-error`).<br>3. Chuẩn hóa `\LPDefineTheme { m O{sgk-vietnam} m }` (bỏ `o` + `\peek_catcode`), bổ sung `\LPThemeStyle { m }`.<br>4. Dọn/quy hoạch rõ bộ lệnh Theme cũ (`\LPTikzSet`, `\LPTikzDefineStyle`, `\LPTikzCornellSetup` & alias `\LinAlg*`), cập nhật `api/*.md`, `CHANGELOG.md` và thêm test `lpcompute-902-group1-and-valstrict.lvt`. | `gate/check.py` exit `0`, `lint_dag.py` exit `0`, `l3build check` pass 100%. |
| **GĐ 2: Chuẩn hóa `TeXAtlas` Taxonomy (`AGENTS.md` §8)** | Thêm `linalg-compute` vào `TAXONOMY_BY_PKG` trong `TeXAtlas/scripts/sync-compute-libraries.mjs`: `1. Cấu hình, Phiên bản & Phạm vi`, các nhóm giải hệ phương trình/bất phương trình, ma trận, quy hoạch tuyến tính, cân bằng PTHH, truy xuất giá trị, driver bảng/sư phạm, driver vẽ TikZ tách theo đối tượng (Miền nghiệm/Hệ, Đường tham số/Mục tiêu/Lưới nguyên, Điểm thử/Tọa độ), và nhóm cuối `Hệ thống Theme`. | Không còn nhóm `Quy chuẩn Cú pháp Lệnh (design-016)`, toàn bộ tham số đầy đủ. |
| **GĐ 3: Tạo MWE Registry & Nghiệm thu `--strict`** | Tạo `TeXAtlas/scripts/mwe-registry/linAlgCompute.mjs` bao phủ 100% lệnh `linalg-compute` (đặc biệt khắc phục toàn bộ 50 lệnh lỗi hiện tại), bảo đảm đầu ra hiển thị thực sự. | `sync-compute-libraries.mjs` + `lint` + `build` + `verify-renders.mjs linalg-compute --strict` đạt **`failed=0`**. |
