# Đánh giá `SetCompute` đối chiếu với `AGENTS.md` và Quy chuẩn `TeXAtlas`

- **Ngày đánh giá:** `2026-12-04`
- **Phạm vi:** Gói `SetCompute/` (`fastset.sty`) và dữ liệu đồng bộ trên `TeXAtlas` (`TeXAtlas/src/data/libraries/setCompute.ts`)
- **Tham chiếu chuẩn:**
  - `AGENTS.md` (Mục 3, 5, 7, 8, 9)
  - `.agents/rules/compute-package-standards.md`, `api-syntax-and-theme-standards.md`, `testing-standards.md`, `texatlas-and-compute-sync-standards.md`
  - Chuẩn đối xứng đã hoàn thiện trên `GeoCompute`, `FuncCompute`, `GraphCompute`, `LinAlgCompute`, `ProbCompute`, `SeqCompute`

---

## 1. Tóm tắt Điều hành (Executive Summary)

`SetCompute` có cấu trúc thư mục gốc đạt chuẩn, `gate/check.py` pass `59/59` lệnh API, có `9` tệp `.lvt` (bao gồm cặp kiểm thử hợp đồng `900` & `901`), toàn bộ `59` lệnh công khai đều dùng `\NewDocumentCommand` / `\NewExpandableDocumentCommand` / `\NewCommandCopy`, và **không có lệnh Cornell công khai dư thừa**.

Tuy nhiên, đối chiếu với chuẩn hiện hành tại **`AGENTS.md` Mục 3, 8 & 9**, `SetCompute` đang có **5 khoảng trống cần xử lý**:

1. **`qa/lint_dag.py` đang FAIL (`exit 1`):** `fastset.sty:53: forbidden external dependency 'fastset-tikz-driver'`.
2. **Thiếu 100% Nhóm 1 (`Cấu hình, Phiên bản & Phạm vi` — `AGENTS.md` §9.1):** Chưa có `\SetVersion`, `\SetVersionDate`, `\SetRequireVersion`, `\SetSetup`, `\SetSetupPush`, `\SetSetupPop`, `\SetClearWorkspace`, `\SetScopeBegin`, `\SetScopeEnd`, môi trường `SetScope`.
3. **Thiếu `\SetValStrict` (`AGENTS.md` §9.2):** `src/fastset-access.sty` mới có `\SetVal`, `\SetPrint`, `\SetGet`.
4. **Hệ thống Theme chưa chuẩn hóa (`AGENTS.md` §9.3 & `design-016`):**
   - `\SetDefineTheme { m o }` trong `drivers/fastset-tikz-themes.code.tex` vẫn dùng argspec `o` + `\peek_catcode` (**vi phạm `design-016`**); cần đổi về `{ m O{sgk-vietnam} m }`.
   - Thiếu `\SetThemeStyle { m }`.
   - Còn giữ 2 lệnh Theme cũ: `\SetTikzThemeDefine` và `\SetTikzThemeUse` (nên dọn theo Phương án B về đúng 3 lệnh chuẩn `\SetTheme`, `\SetDefineTheme`, `\SetThemeStyle`).
5. **Chưa chuẩn hóa trên `TeXAtlas` (`AGENTS.md` Mục 8):**
   - Chưa có cấu hình trong `TAXONOMY_BY_PKG` của `TeXAtlas/scripts/sync-compute-libraries.mjs`, bị rơi về 2 nhóm thô: `Driver Trình bày & Vẽ (TikZ / Bảng)` và `Lệnh Tính toán & Xử lý`.
   - Chưa có `TeXAtlas/scripts/mwe-registry/setCompute.mjs`, dẫn tới kiểm thử `--strict` thất bại **`35/59` lệnh (`passed=24 | failed=35`)**.

---

## 2. Kết quả Kiểm chứng Tự động Hiện tại

| Công cụ kiểm chứng | Kết quả quan sát | Trạng thái |
| :--- | :--- | :--- |
| `python SetCompute/gate/check.py` | `API check passed: SetCompute (3/3 skeleton, 8+6 canonical structure, 59/59 commands, naming OK, 0 broken links)` & `Gate check passed: SetCompute` | **Đạt (`exit 0`)** |
| `python SetCompute/qa/lint_dag.py` | `DAG / Cleanliness Lint FAILED: - fastset.sty:53: forbidden external dependency 'fastset-tikz-driver'` | **Không đạt (`exit 1`)** |
| `SetCompute/testfiles/*.lvt` | Có `9` tệp `.lvt`, gồm `900` và `901` | **Đạt tối thiểu** *(cần thêm `902` cho Nhóm 1/ValStrict)* |
| `node TeXAtlas/scripts/verify-renders.mjs set-compute --strict` | `[set-compute:strict] total=59 \| passed=24 \| failed=35` | **Không đạt (`exit 1`)** |

---

## 3. Đánh giá Chi tiết theo từng Mục `AGENTS.md`

### 3.1. Cấu trúc gói & Tách tầng (`AGENTS.md` Mục 3) — **Cần sửa `lint_dag.py` / `fastset.sty`**
- Gốc gói đầy đủ tệp quản trị chuẩn (`.gitignore`, `AGENTS.md`, `build.lua`, `CHANGELOG.md`, `LICENSE`, `README.md`) và các thư mục chuẩn.
- `qa/lint_dag.py` báo lỗi `fastset.sty:53: forbidden external dependency 'fastset-tikz-driver'` — cần kiểm tra quy tắc cho phép driver L6 trong `qa/lint_dag.py` (tương tự cơ chế L1 của `fastseq.sty`/`fastprob.sty`) để `lint_dag.py` pass `exit 0`.

### 3.2. Nhóm 1: Cấu hình, Phiên bản & Phạm vi (`AGENTS.md` Mục 9.1) — **Chưa đạt**
- **Điểm tốt:** Toàn bộ `59` lệnh công khai đều dùng `\NewDocumentCommand` / `\NewExpandableDocumentCommand` / `\NewCommandCopy`.
- **Thiếu sót:** Thiếu toàn bộ 9 lệnh + 1 môi trường của Nhóm 1 (`\SetVersion`, `\SetVersionDate`, `\SetRequireVersion`, `\SetSetup`, `\SetSetupPush`, `\SetSetupPop`, `\SetClearWorkspace`, `\SetScopeBegin`, `\SetScopeEnd`, `SetScope`).

### 3.3. Truy xuất Giá trị (`AGENTS.md` Mục 9.2) — **Đạt một phần**
- `src/fastset-access.sty` đã có `\SetVal { m }` (`\NewExpandableDocumentCommand`), `\SetPrint { m O{} }`, `\SetGet { m O{} }`.
- **Thiếu `\SetValStrict { m }`** (kiểm tra tồn tại ID/thuộc tính và phát thông báo theo cấu hình `on-error`).

### 3.4. Hệ thống Theme & Cú pháp Lệnh (`AGENTS.md` Mục 5, 9.3, `design-015`, `design-016`) — **Chưa đạt**
- **Điểm đạt (`drivers/fastset-tikz-themes.code.tex`):** Có `\SetTheme { s m }`, `\SetDefineTheme`, và **không có lệnh Cornell công khai dư thừa**.
- **Vi phạm & Thiếu sót:**
  - `\SetDefineTheme { m o }` vẫn dùng `o` + `\peek_catcode` (**vi phạm `design-016`**).
  - **Thiếu `\SetThemeStyle { m }`**.
  - Còn giữ 2 lệnh Theme cũ: `\SetTikzThemeDefine` (`drivers/fastset-tikz-themes.code.tex:249`) và `\SetTikzThemeUse` (`drivers/fastset-tikz-themes.code.tex:278`).

### 3.5. Quy chuẩn `TeXAtlas` — Phân nhóm & Hiển thị MWE (`AGENTS.md` Mục 8) — **Chưa đạt**
- Chưa có trong `TAXONOMY_BY_PKG`, bị rơi về 2 nhóm thô.
- Chưa có `mwe-registry/setCompute.mjs`, khiến **`35/59` lệnh lỗi `[COMPILE_ERROR]: txt=""`** (tập trung ở nhóm alias `\SetLogic*`, `\SetVenn`, `\SetGet`, bảng/sư phạm/đề thi `\SetPrint*`/`\LogicPrintTruthTable`/`\LogicExplain`/`\SetBuildTrueFalse`, và toàn bộ nhóm vẽ TikZ + `\SetDefineTheme`).

---

## 4. Đề xuất Lộ trình Chuẩn hóa `SetCompute` (3 Giai đoạn)

| Giai đoạn | Hạng mục công việc | Tiêu chuẩn nghiệm thu |
| :--- | :--- | :--- |
| **GĐ 1: Chuẩn hóa lõi `SetCompute` (`AGENTS.md` §3, §9)** | 1. Sửa vi phạm `qa/lint_dag.py` tại `fastset.sty:53`.<br>2. Bổ sung Nhóm 1 (`\SetVersion`, `\SetVersionDate`, `\SetRequireVersion`, `\SetSetup`, `\SetSetupPush`, `\SetSetupPop`, `\SetClearWorkspace`, `\SetScopeBegin`, `\SetScopeEnd`, `SetScope`).<br>3. Bổ sung `\SetValStrict { m }`.<br>4. Chuẩn hóa `\SetDefineTheme { m O{sgk-vietnam} m }` (bỏ `o` + `\peek_catcode`), bổ sung `\SetThemeStyle { m }`, và dọn bỏ `\SetTikzThemeDefine`, `\SetTikzThemeUse` (chuyển thành hàm `expl3` nội bộ) để quy về đúng 3 lệnh Theme chuẩn.<br>5. Cập nhật `api/*.md`, `CHANGELOG.md`, thêm `fastset-902-group1-and-valstrict.lvt`. | `gate/check.py` exit `0`, `lint_dag.py` exit `0`, `l3build check` pass 100%. |
| **GĐ 2: Chuẩn hóa `TeXAtlas` Taxonomy (`AGENTS.md` §8)** | Thêm `set-compute` vào `TAXONOMY_BY_PKG`: `1. Cấu hình, Phiên bản & Phạm vi`, Tập số thực & Bất phương trình, Tập hữu hạn & Phép đếm, Biểu đồ Venn, Logic Mệnh đề & Lượng từ (`\Logic*` / `\SetLogic*`), Truy xuất Giá trị, Bảng biểu/Lời giải/Đề thi THPT, Vẽ TikZ (Trục số/Venn/Hasse/Đề-các/Karnaugh/Tọa độ), và `Hệ thống Theme`. | Không còn 2 nhóm thô, phân tách rõ `\Set*` và `\Logic*`. |
| **GĐ 3: Tạo MWE Registry & Nghiệm thu `--strict`** | Tạo `TeXAtlas/scripts/mwe-registry/setCompute.mjs` bao phủ 100% lệnh `set-compute` (khắc phục toàn bộ 35 lệnh lỗi hiện tại). | `sync-compute-libraries.mjs` + `lint` + `build` + `verify-renders.mjs set-compute --strict` đạt **`failed=0`**. |
