# Đánh giá `TrigCompute` đối chiếu với `AGENTS.md` và Quy chuẩn `TeXAtlas`

- **Ngày đánh giá:** `2026-12-04`
- **Phạm vi:** Gói `TrigCompute/` (`fasttrig.sty`) và dữ liệu đồng bộ trên `TeXAtlas` (`TeXAtlas/src/data/libraries/trigCompute.ts`)
- **Tham chiếu chuẩn:**
  - `AGENTS.md` (Mục 3, 5, 7, 8, 9)
  - `.agents/rules/compute-package-standards.md`, `api-syntax-and-theme-standards.md`, `testing-standards.md`, `texatlas-and-compute-sync-standards.md`

---

## 1. Tóm tắt Điều hành (Executive Summary)

`TrigCompute` đã hoàn thiện cấu trúc nền, phân tầng và chuẩn Theme: `gate/check.py` pass `43/43` lệnh, `qa/lint_dag.py` pass (`16 modules checked, 0 violations`), `l3build check` pass `9/9` (trên 3 engine), toàn bộ lệnh công khai dùng `\NewDocumentCommand` / `\NewExpandableDocumentCommand`, hệ thống Theme đã quy về đúng 3 lệnh chuẩn (`\TrigTheme`, `\TrigDefineTheme`, `\TrigThemeStyle`), và **không còn lệnh `*Tikz*` hay Cornell dư thừa**.

Đối chiếu với **`AGENTS.md` Mục 8 & Mục 9**, `TrigCompute` còn **3 khoảng trống cuối cùng** (tương tự lộ trình đã hoàn tất trên 8 gói còn lại):

1. **Thiếu 100% Nhóm 1 (`Cấu hình, Phiên bản & Phạm vi` — `AGENTS.md` §9.1):** Chưa có `\TrigVersion`, `\TrigVersionDate`, `\TrigRequireVersion`, `\TrigSetup`, `\TrigSetupPush`, `\TrigSetupPop`, `\TrigClearWorkspace`, `\TrigScopeBegin`, `\TrigScopeEnd`, môi trường `TrigScope`.
2. **Thiếu `\TrigValStrict` (`AGENTS.md` §9.2):** `src/fasttrig-access.sty` mới có `\TrigVal`, `\TrigPrint`, `\TrigGet`.
3. **Chưa chuẩn hóa trên `TeXAtlas` (`AGENTS.md` Mục 8):**
   - Chưa có cấu hình trong `TAXONOMY_BY_PKG` của `TeXAtlas/scripts/sync-compute-libraries.mjs`, khiến `43` lệnh bị gom thô vào 2 nhóm mặc định (`Driver Trình bày & Vẽ (TikZ / Bảng)` và `Lệnh Tính toán & Xử lý`).
   - Chưa có `TeXAtlas/scripts/mwe-registry/trigCompute.mjs`, dẫn tới kiểm thử `--strict` thất bại **`39/43` lệnh (`passed=4 | failed=39`)**.

---

## 2. Kết quả Kiểm chứng Tự động Hiện tại

| Công cụ kiểm chứng | Kết quả quan sát | Trạng thái |
| :--- | :--- | :--- |
| `python TrigCompute/gate/check.py` | `API check passed: TrigCompute (3/3 skeleton, 8+6 canonical structure, 43/43 commands, naming OK, 0 broken links)` & `Gate check passed: TrigCompute` | **Đạt (`exit 0`)** |
| `python TrigCompute/qa/lint_dag.py` | `DAG LINT PASSED: 16 modules checked, 0 violations.` | **Đạt (`exit 0`)** |
| `l3build check` (`TrigCompute/`) | `9/9` tests (`fasttrig-000`..`901`) — `All checks passed` | **Đạt (`exit 0`)** *(cần thêm `902`)* |
| `node TeXAtlas/scripts/verify-renders.mjs trig-compute --strict` | `[trig-compute:strict] total=43 \| passed=4 \| failed=39` | **Không đạt (`exit 1`)** |

---

## 3. Đánh giá Chi tiết theo từng Mục `AGENTS.md`

### 3.1. Cấu trúc gói & Tách tầng (`AGENTS.md` Mục 3) — **Đạt**
- Đầy đủ tệp gốc chuẩn, `16` mô-đun `src/*.sty` và `4` tệp `drivers/fasttrig-*`. `qa/lint_dag.py` 0 vi phạm.

### 3.2. Nhóm 1: Cấu hình, Phiên bản & Phạm vi (`AGENTS.md` Mục 9.1) — **Chưa đạt**
- Toàn bộ `43` lệnh công khai dùng `\NewDocumentCommand` / `\NewExpandableDocumentCommand`.
- Thiếu toàn bộ 9 lệnh + 1 môi trường của Nhóm 1 (`\TrigVersion`, `\TrigVersionDate`, `\TrigRequireVersion`, `\TrigSetup`, `\TrigSetupPush`, `\TrigSetupPop`, `\TrigClearWorkspace`, `\TrigScopeBegin`, `\TrigScopeEnd`, `TrigScope`).

### 3.3. Truy xuất Giá trị (`AGENTS.md` Mục 9.2) — **Đạt một phần**
- `src/fasttrig-access.sty` đã có `\TrigVal { m }` (`\NewExpandableDocumentCommand`), `\TrigPrint { m O{} }`, `\TrigGet { m O{} }`.
- **Thiếu `\TrigValStrict { m }`**.

### 3.4. Hệ thống Theme (`AGENTS.md` Mục 9.3) — **Đạt**
- Đã dọn sạch `\TrigTikzSet`, `\TrigTikzDefineStyle`, `\TrigDrawSet` và toàn bộ alias `*Tikz*`; hiện chỉ còn đúng 3 lệnh chuẩn `\TrigTheme`, `\TrigDefineTheme { m O{sgk-vietnam} m }`, `\TrigThemeStyle { m }`.

### 3.5. Quy chuẩn `TeXAtlas` (`AGENTS.md` Mục 8) — **Chưa đạt**
- Chưa phân nhóm trong `TAXONOMY_BY_PKG` (`43` lệnh rơi về 2 nhóm thô).
- Chưa có `mwe-registry/trigCompute.mjs`, dẫn tới `39/43` lệnh lỗi `[COMPILE_ERROR]: txt=""`.

---

## 4. Đề xuất Lộ trình Chuẩn hóa `TrigCompute` (3 Giai đoạn)

| Giai đoạn | Hạng mục công việc | Tiêu chuẩn nghiệm thu |
| :--- | :--- | :--- |
| **GĐ 1: Chuẩn hóa lõi `TrigCompute` (`AGENTS.md` §9)** | 1. Bổ sung Nhóm 1 (`\TrigVersion`, `\TrigVersionDate`, `\TrigRequireVersion`, `\TrigSetup`, `\TrigSetupPush`, `\TrigSetupPop`, `\TrigClearWorkspace`, `\TrigScopeBegin`, `\TrigScopeEnd`, `TrigScope`).<br>2. Bổ sung `\TrigValStrict { m }` tuân thủ `on-error`.<br>3. Cập nhật `api/*.md`, `CHANGELOG.md`, thêm `fasttrig-902-group1-and-valstrict.lvt`. | `gate/check.py` exit `0`, `lint_dag.py` exit `0`, `l3build check` pass 100%. |
| **GĐ 2: Chuẩn hóa `TeXAtlas` Taxonomy (`AGENTS.md` §8)** | Thêm `trig-compute` vào `TAXONOMY_BY_PKG` chia `53` lệnh thành 8 nhóm khoa học (Cấu hình/Phạm vi; Góc & Biến đổi Lượng giác; Phương trình/Bất phương trình/Tham số; Cực trị/Sóng/Tam giác/Mô hình; Truy xuất Giá trị; Bảng/Lời giải/Đề thi THPT; Vẽ TikZ Vòng tròn/Sóng/Tam giác/Tọa độ; Hệ thống Theme). | Không còn 2 nhóm thô. |
| **GĐ 3: Tạo MWE Registry & Nghiệm thu `--strict`** | Tạo `TeXAtlas/scripts/mwe-registry/trigCompute.mjs` bao phủ 100% lệnh `trig-compute`. | `sync-compute-libraries.mjs` + `lint` + `build` + `verify-renders.mjs trig-compute --strict` đạt **`failed=0`**. |
