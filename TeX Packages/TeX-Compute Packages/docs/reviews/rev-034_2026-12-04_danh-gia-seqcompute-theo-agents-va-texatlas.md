# Đánh giá `SeqCompute` đối chiếu với `AGENTS.md` và Quy chuẩn `TeXAtlas`

- **Ngày đánh giá:** `2026-12-04`
- **Phạm vi:** Gói `SeqCompute/` (`fastseq.sty`) và dữ liệu đồng bộ trên `TeXAtlas` (`TeXAtlas/src/data/libraries/seqCompute.ts`)
- **Tham chiếu chuẩn:**
  - `AGENTS.md` (Mục 3, 5, 7, 8, 9)
  - `.agents/rules/compute-package-standards.md`, `api-syntax-and-theme-standards.md`, `testing-standards.md`, `texatlas-and-compute-sync-standards.md`
  - Chuẩn đối xứng đã hoàn thiện trên `GeoCompute`, `FuncCompute`, `GraphCompute`, `LinAlgCompute`, `ProbCompute`

---

## 1. Tóm tắt Điều hành (Executive Summary)

`SeqCompute` có **nền tảng kỹ thuật và tách tầng sạch sẽ**: cấu trúc thư mục gốc đạt chuẩn, `gate/check.py` pass `62/62` lệnh API, `qa/lint_dag.py` pass (`T-05 DAG & Purity lint PASSED`), có `9` tệp `.lvt` (bao gồm cặp kiểm thử hợp đồng `900` & `901`), không có lệnh người dùng dùng `\cs_new_protected:Npn` thô, `\SeqVal` đã hỗ trợ mở rộng động (`:ee`), và **không có lệnh Cornell công khai dư thừa**.

Tuy nhiên, đối chiếu với chuẩn hiện hành tại **`AGENTS.md` Mục 8 & Mục 9**, `SeqCompute` vẫn còn **4 khoảng trống cần chuẩn hóa**:

1. **Thiếu 100% Nhóm 1 (`Cấu hình, Phiên bản & Phạm vi` — `AGENTS.md` §9.1):** Chưa có `\SeqVersion`, `\SeqVersionDate`, `\SeqRequireVersion`, `\SeqSetup`, `\SeqSetupPush`, `\SeqSetupPop`, `\SeqClearWorkspace`, `\SeqScopeBegin`, `\SeqScopeEnd`, môi trường `SeqScope`.
2. **Thiếu `\SeqValStrict` (`AGENTS.md` §9.2):** `src/fastseq-access.sty` mới có `\SeqVal`, `\SeqPrint`, `\SeqGet`.
3. **Hệ thống Theme chưa chuẩn hóa (`AGENTS.md` §9.3 & `design-016`):**
   - `\SeqDefineTheme { m o }` trong `drivers/fastseq-tikz-themes.code.tex` vẫn dùng argspec `o` + `\peek_catcode:NTF \c_group_begin_token` (**vi phạm `design-016`**); cần đổi về `{ m O{sgk-vietnam} m }`.
   - Thiếu `\SeqThemeStyle { m }`.
   - Còn giữ 3 lệnh Theme/Style cũ & song song: `\SeqTikzSet`, `\SeqDrawSet`, `\SeqTikzDefineStyle` (nên dọn theo Phương án B như `GraphCompute`, `LinAlgCompute`, `ProbCompute`).
4. **Chưa chuẩn hóa trên `TeXAtlas` (`AGENTS.md` Mục 8):**
   - Chưa có cấu hình trong `TAXONOMY_BY_PKG` của `TeXAtlas/scripts/sync-compute-libraries.mjs`, bị rơi về 2 nhóm thô: `Driver Trình bày & Vẽ (TikZ / Bảng) (35)` và `Lệnh Tính toán & Xử lý (27)`.
   - Chưa có `TeXAtlas/scripts/mwe-registry/seqCompute.mjs`, dẫn tới kiểm thử `--strict` thất bại **`40/62` lệnh (`passed=22 | failed=40`)**.

---

## 2. Kết quả Kiểm chứng Tự động Hiện tại

| Công cụ kiểm chứng | Kết quả quan sát | Trạng thái |
| :--- | :--- | :--- |
| `python SeqCompute/gate/check.py` | `API check passed: SeqCompute (3/3 skeleton, 8+6 canonical structure, 62/62 commands, naming OK, 0 broken links)` & `Gate check passed: SeqCompute` | **Đạt (`exit 0`)** |
| `python SeqCompute/qa/lint_dag.py` | `T-05 DAG & Purity lint PASSED (13 files checked, 0 violations)` | **Đạt (`exit 0`)** |
| `SeqCompute/testfiles/*.lvt` | Có `9` tệp `.lvt`, gồm `900` và `901` | **Đạt tối thiểu** *(cần thêm `902` cho Nhóm 1/ValStrict)* |
| `node TeXAtlas/scripts/verify-renders.mjs seq-compute --strict` | `[seq-compute:strict] total=62 \| passed=22 \| failed=40` | **Không đạt (`exit 1`)** |

---

## 3. Đánh giá Chi tiết theo từng Mục `AGENTS.md`

### 3.1. Cấu trúc gói & Tách tầng (`AGENTS.md` Mục 3) — **Đạt**
- Đầy đủ tệp quản trị gốc (`.gitignore`, `AGENTS.md`, `build.lua`, `CHANGELOG.md`, `LICENSE`, `README.md`) và các thư mục chuẩn.
- `qa/lint_dag.py` xác nhận 13 tệp sạch, 0 vi phạm phân tầng.

### 3.2. Nhóm 1: Cấu hình, Phiên bản & Phạm vi (`AGENTS.md` Mục 9.1) — **Chưa đạt**
- **Điểm tốt:** Toàn bộ `62` lệnh công khai đều dùng `\NewDocumentCommand` / `\NewExpandableDocumentCommand` / `\NewCommandCopy`.
- **Thiếu sót:** Thiếu toàn bộ 9 lệnh + 1 môi trường của Nhóm 1 (`\SeqVersion`, `\SeqVersionDate`, `\SeqRequireVersion`, `\SeqSetup`, `\SeqSetupPush`, `\SeqSetupPop`, `\SeqClearWorkspace`, `\SeqScopeBegin`, `\SeqScopeEnd`, `SeqScope`).

### 3.3. Truy xuất Giá trị (`AGENTS.md` Mục 9.2) — **Đạt một phần**
- `src/fastseq-access.sty` đã có `\SeqVal { m }` dùng `\fastseq_store_get_raw:ee` mở rộng động sau `\tl_trim_spaces:n`.
- **Thiếu `\SeqValStrict { m }`** (kiểm tra tồn tại ID/thuộc tính và phát thông báo theo cấu hình `on-error`).

### 3.4. Hệ thống Theme & Cú pháp Lệnh (`AGENTS.md` Mục 5, 9.3, `design-015`, `design-016`) — **Chưa đạt**
- **Điểm đạt (`drivers/fastseq-tikz-themes.code.tex`):** Có đủ `4+1` theme chuẩn (`sgk-vietnam`, `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, `class-sync`), cầu nối `.cls` (`tcCanvas`, hook `begindocument`), và **không có lệnh Cornell công khai dư thừa**.
- **Vi phạm & Thiếu sót:**
  - `\SeqDefineTheme { m o }` vẫn dùng `o` + `\peek_catcode:NTF \c_group_begin_token` (**vi phạm `design-016`**).
  - **Thiếu `\SeqThemeStyle { m }`**.
  - Còn 3 lệnh Theme/Style cũ & song song: `\SeqTikzSet`, `\SeqDrawSet`, `\SeqTikzDefineStyle`.

### 3.5. Quy chuẩn `TeXAtlas` — Phân nhóm & Hiển thị MWE (`AGENTS.md` Mục 8) — **Chưa đạt**
- Chưa có trong `TAXONOMY_BY_PKG`, bị rơi về 2 nhóm thô (`Driver Trình bày & Vẽ (TikZ / Bảng) (35)` và `Lệnh Tính toán & Xử lý (27)`).
- Chưa có `mwe-registry/seqCompute.mjs`, khiến `40/62` lệnh lỗi `[COMPILE_ERROR]: txt=""` (tập trung ở nhóm tài chính `\Fin*`/`\SeqFin*`, giới hạn `\SeqLimit`, bảng/sư phạm/đề thi và vẽ TikZ).

---

## 4. Đề xuất Lộ trình Chuẩn hóa `SeqCompute` (3 Giai đoạn)

| Giai đoạn | Hạng mục công việc | Tiêu chuẩn nghiệm thu |
| :--- | :--- | :--- |
| **GĐ 1: Chuẩn hóa lõi `SeqCompute` (`AGENTS.md` §9)** | 1. Bổ sung Nhóm 1 (`\SeqVersion`, `\SeqVersionDate`, `\SeqRequireVersion`, `\SeqSetup`, `\SeqSetupPush`, `\SeqSetupPop`, `\SeqClearWorkspace`, `\SeqScopeBegin`, `\SeqScopeEnd`, `SeqScope`).<br>2. Bổ sung `\SeqValStrict { m }`.<br>3. Chuẩn hóa `\SeqDefineTheme { m O{sgk-vietnam} m }` (bỏ `o` + `\peek_catcode`), bổ sung `\SeqThemeStyle { m }`, và dọn bỏ `\SeqTikzSet`, `\SeqDrawSet`, `\SeqTikzDefineStyle` (chuyển thành hàm `expl3` nội bộ) để quy về đúng 3 lệnh Theme chuẩn.<br>4. Cập nhật `api/*.md`, `CHANGELOG.md`, thêm `fastseq-902-group1-and-valstrict.lvt`. | `gate/check.py` exit `0`, `lint_dag.py` exit `0`, `l3build check` pass 100%. |
| **GĐ 2: Chuẩn hóa `TeXAtlas` Taxonomy (`AGENTS.md` §8)** | Thêm `seq-compute` vào `TAXONOMY_BY_PKG`: `1. Cấu hình, Phiên bản & Phạm vi`, Dãy số/CSC/CSN/Truy hồi/Quy nạp, Giới hạn/Tổng chuỗi, Toán Tài chính (`\Fin*` / `\SeqFin*`), Truy xuất giá trị, Bảng biểu/Lời giải/Đề thi THPT, Vẽ TikZ Dãy số (Plot/Cobweb/Tổng riêng/Hình học/Tọa độ), Vẽ TikZ Tài chính (Dòng tiền/Phân rã/So sánh), và `Hệ thống Theme`. | Không còn 2 nhóm thô, phân tách rõ `\Seq*` và `\Fin*`. |
| **GĐ 3: Tạo MWE Registry & Nghiệm thu `--strict`** | Tạo `TeXAtlas/scripts/mwe-registry/seqCompute.mjs` bao phủ 100% lệnh `seq-compute` (khắc phục toàn bộ 40 lệnh lỗi hiện tại). | `sync-compute-libraries.mjs` + `lint` + `build` + `verify-renders.mjs seq-compute --strict` đạt **`failed=0`**. |
