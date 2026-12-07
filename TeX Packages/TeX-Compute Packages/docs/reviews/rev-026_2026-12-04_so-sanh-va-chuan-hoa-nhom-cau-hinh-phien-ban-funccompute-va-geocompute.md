# So sánh, Đối chiếu Nhóm 1 (`Cấu hình, Phiên bản & Phạm vi`) giữa `FuncCompute` & `GeoCompute` và Kế hoạch Chuẩn hóa

> **Mã tài liệu:** `rev-026` · **Ngày:** `2026-12-04`  
> **Phạm vi đối chiếu:**  
> - `FuncCompute`: [fastcalc.sty](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/FuncCompute/src/fastcalc.sty), [fastcalc-kernel.sty](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/FuncCompute/src/fastcalc-kernel.sty#L296-L314), [fastcalc-api.sty](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/FuncCompute/src/fastcalc-api.sty#L851-L966), [fastcalc-store.sty](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/FuncCompute/src/fastcalc-store.sty#L320-L345), [fastcalc-user.sty](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/FuncCompute/src/fastcalc-user.sty#L190-L225)  
> - `GeoCompute`: [fastgeo-core.code.tex](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/GeoCompute/src/fastgeo-core.code.tex#L1-L28), [fastgeo-core.code.tex](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/GeoCompute/src/fastgeo-core.code.tex#L640-L656), [fastgeo-point.code.tex](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/GeoCompute/src/fastgeo-point.code.tex#L51-L249)  
> **Danh mục đối chiếu trên `TeXAtlas`:** [sync-compute-libraries.mjs](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/TeXAtlas/scripts/sync-compute-libraries.mjs#L15-L65)

---

## 1. Bức tranh Tổng thể Nhóm 1

| Thư viện | Tên nhóm trên `TeXAtlas` | Số lệnh | Danh sách lệnh |
|---|---|---:|---|
| **`GeoCompute`** (`fastgeo`) | `1. Cấu hình, Phiên bản & Phạm vi` | **10** | `\GeoVersion`, `\GeoVersionDate`, `\GeoRequireVersion`, `\GeoSetup`, `\GeoSetupPush`, `\GeoSetupPop`, `\GeoSetSeed`, `\GeoClearWorkspace`, `\GeoScopeBegin`, `\GeoScopeEnd` *(kèm môi trường `GeoScope`)* |
| **`FuncCompute`** (`fastcalc`) | `1. Cấu hình & Quản lý Đối tượng` | **8** | `\CalcSetup`, `\CalcSet`, `\CalcSetLocale`, `\CalcQuiet`, `\CalcLoud`, `\CalcSetParams`, `\CalcDeleteFunction`, `\CalcClear` |

---

## 2. Bảng Đối chiếu Chi tiết Theo Chức năng

| Nhóm con chức năng | `GeoCompute` (`fastgeo`) | `FuncCompute` (`fastcalc`) | Đánh giá & Độ lệch |
|---|---|---|---|
| **2.1. Phiên bản & Kiểm tra tương thích** | - `\GeoVersion` (`\NewExpandableDocumentCommand { }`, trả về `2.4.0`)<br>- `\GeoVersionDate` (`\NewExpandableDocumentCommand { }`, trả về `2026/11/12`)<br>- `\GeoRequireVersion { m }` (so sánh `major.minor.patch`, báo lỗi `version-too-old` nếu cũ hơn)<br>*(Nguồn đơn từ `src/VERSION` qua `assemble.lua`)* | **Chưa có lệnh nào.** Chỉ có dòng `\ProvidesExplPackage{fastcalc}{2026-11-17}{0.1.0}` trong `fastcalc.sty`. | **Lệch hoàn toàn:** `FuncCompute` thiếu bộ 3 lệnh tra cứu và ràng buộc phiên bản. |
| **2.2. Cấu hình tổng thể (`Setup`)** | - `\GeoSetup { m }` nhận **12 khóa** `l3keys` (`fastgeo / setup`): `seed`, `on-error` (`warning\|error\|silent`), `overwrite` (`allow\|warn\|error`), `prefix`, `legacy-zero`, `tol`, `compat` (`2.1\|2.2\|2.3`), `preamble-commands`, `snap-zero`, `themes`, `assert-legacy`, `surd-search`, `triangle-objects`. | - `\CalcSetup` và `\CalcSet` là **hai lệnh trùng hệt nhau** (cùng gọi `\__fastcalc_user_call:Nn \fastcalc_set:n {#1}`).<br>- `\keys_define:nn { fastcalc }` hiện chỉ có **1 khóa duy nhất**: `backend={l3fp\|lua}`! | **Phân mảnh & trùng lặp ở `FuncCompute`:** có 2 tên lệnh (`Setup`/`Set`) nhưng chỉ nhận 1 khóa `backend`; các cấu hình khác lại bị tách ra thành lệnh riêng. |
| **2.3. Chế độ báo lỗi (`Error Mode`)** | Tích hợp trực tiếp trong `\GeoSetup`: `on-error = warning \| error \| silent`. | Tách thành 2 lệnh riêng không tham số: `\CalcQuiet` (`error -> warning`) và `\CalcLoud` (`error -> default`); chưa hỗ trợ `silent`. | Cần đưa khóa `on-error={error,warning,silent}` vào `\CalcSetup` (có thể giữ `\CalcQuiet`/`\CalcLoud` làm alias tiện lợi hoặc deprecated). |
| **2.4. Ngôn ngữ / Locale & Số học** | Không có locale (chỉ có `tol`, `snap-zero`, `surd-search` trong `\GeoSetup`). | Tách thành lệnh riêng `\CalcSetLocale { m }` (gán toàn cục `\g_fastcalc_locale_tl`). | Nên hỗ trợ thêm khóa `locale=...` trong `\CalcSetup` để cấu hình tập trung một chỗ. |
| **2.5. Ngữ cảnh tạm thời (`Setup Stack`)** | - `\GeoSetupPush` / `\GeoSetupPop`: lưu/khôi phục 9 trạng thái cấu hình toàn cục (được `geofigure` gọi tự động trước/sau mỗi hình). | **Chưa có.** Cấu hình `backend`, `locale`, `CalcQuiet` thay đổi toàn cục và không có cơ chế push/pop tự khôi phục. | Thiếu cơ chế cô lập cấu hình theo từng môi trường/ví dụ. |
| **2.6. Hạt giống ngẫu nhiên (`Seed`)** | - `\GeoSetSeed { m }` (và khóa `seed=...` trong `\GeoSetup`). | Không áp dụng (tính toán giải tích tất định). | Đặc thù của `GeoCompute` (vẽ/sinh điểm ngẫu nhiên). |
| **2.7. Phạm vi đối tượng (`Scope`)** | - `\GeoScopeBegin`, `\GeoScopeEnd`, môi trường `GeoScope`: lưu chỉ số `g__fastgeo_obj_total_int` vào stack và xóa các đối tượng sinh ra bên trong khi kết thúc phạm vi. | **Chưa có.** Mọi hàm/payload đều sống toàn cục cho đến khi bị xóa tường minh. | Cần thiết nếu muốn cô lập các bài toán/câu hỏi trắc nghiệm độc lập trong cùng tài liệu lớn. |
| **2.8. Dọn dẹp đối tượng & Workspace** | - `\GeoClearWorkspace { }`: xóa sạch toàn bộ đối tượng đã đăng ký (`\__fastgeo_forget_to:n { 0 }`). | - `\CalcDeleteFunction { m }` (`#1` — 1 tên hàm)<br>- `\CalcClear { m }` (`#1` — danh sách `clist` tên đối tượng)<br>*(Cả hai đều gọi cùng `\__fastcalc_store_delete:n`, không có lệnh xóa toàn bộ workspace không cần liệt kê tên).* | **Chồng chéo ở `FuncCompute`:** `\CalcDeleteFunction{f}` là trường hợp riêng của `\CalcClear{f}`, trong khi lại thiếu `\CalcClearWorkspace` (hoặc `\CalcClear*`). |
| **2.9. Cập nhật tham số đối tượng** | Không tách lệnh riêng (khởi tạo hoặc cập nhật qua đối tượng mới). | `\CalcSetParams { m m }` (`\CalcSetParams{f}{m=2, a=1/3}`) cập nhật tham số cho hàm đã khai báo. | **Đặt sai nhóm:** `\CalcSetParams` thao tác lên 1 đối tượng hàm cụ thể (nên thuộc **Nhóm 2: Khai báo & Quản lý Hàm số**), không phải cấu hình hệ thống. |
| **2.10. Chữ ký khai báo lệnh (`expl3`)** | **100% dùng `\NewDocumentCommand` / `\NewExpandableDocumentCommand`.** | **6/8 lệnh vẫn dùng `\cs_new_protected:Npn` thô** (`\CalcSet`, `\CalcSetup`, `\CalcSetParams`, `\CalcDeleteFunction`, `\CalcQuiet`, `\CalcLoud`), chỉ `\CalcSetLocale` và `\CalcClear` dùng `\NewDocumentCommand`. | **Vi phạm quy chuẩn `design-016`:** thiếu lớp bảo vệ đối số của `xparse`/`ltcmd` và không nhất quán với `GeoCompute`. |

---

## 3. Tổng hợp 5 Vấn đề Trọng tâm Cần Chuẩn hóa

1. **Thiếu hệ thống Phiên bản ở `FuncCompute`:** Chưa có `\CalcVersion`, `\CalcVersionDate`, `\CalcRequireVersion`.
2. **Trùng lặp và phân mảnh cấu hình ở `FuncCompute`:** `\CalcSetup` và `\CalcSet` trùng nhau hoàn toàn nhưng chỉ chứa đúng 1 khóa `backend`; `locale` và `on-error` bị tách rời ra ngoài.
3. **Khai báo macro thô (`\cs_new_protected:Npn`) ở `FuncCompute`:** 6 lệnh Nhóm 1 chưa dùng `\NewDocumentCommand` theo chuẩn `design-016`.
4. **Chồng chéo lệnh xóa và thiếu xóa toàn cục ở `FuncCompute`:** `\CalcDeleteFunction{f}` trùng chức năng với `\CalcClear{f}`, đồng thời chưa có `\CalcClearWorkspace` (và `Scope`).
5. **Phân nhóm chưa đồng nhất:** `\CalcSetParams` đang nằm lẫn trong Nhóm 1 của `FuncCompute` thay vì Nhóm 2.

---

## 4. Đề xuất Kế hoạch Chuẩn hóa Giữa Hai Thư viện

### Giai đoạn 1 (Ưu tiên cao — Đồng bộ API & Cú pháp `expl3`)
1. **Chuẩn hóa chữ ký `expl3` cho `FuncCompute` (`src/fastcalc-user.sty`):**
   - Chuyển toàn bộ `\CalcSetup`, `\CalcSet`, `\CalcSetParams`, `\CalcDeleteFunction`, `\CalcQuiet`, `\CalcLoud` từ `\cs_new_protected:Npn` sang `\NewDocumentCommand` (`{ m }`, `{ m m }`, `{ }`).
2. **Bổ sung bộ 3 lệnh Phiên bản cho `FuncCompute` (`src/fastcalc.sty` hoặc `src/fastcalc-user.sty`):**
   - `\CalcVersion` (`\NewExpandableDocumentCommand { }`)
   - `\CalcVersionDate` (`\NewExpandableDocumentCommand { }`)
   - `\CalcRequireVersion { m }` (dùng cùng thuật toán so sánh `major * 10^6 + minor * 10^3 + patch` và thông báo `l3msg` `version-too-old` như `GeoCompute`).
3. **Tập trung hóa `\CalcSetup { m }` (`src/fastcalc-kernel.sty` / `src/fastcalc-api.sty`):**
   - Mở rộng `keys_define:nn { fastcalc }` (hoặc `fastcalc / setup`) để nhận thêm:
     - `on-error .choices:nn = { error, warning, silent }` (hỗ trợ đủ 3 mức như `\GeoSetup`, ánh xạ qua `\msg_redirect_module:nnn`).
     - `locale .code:n = { \fastcalc_set_locale:n {#1} }` (đồng bộ với `\CalcSetLocale`).
     - `backend .choices:nn = { l3fp, lua }` (giữ nguyên hành vi fallback sang `l3fp` khi không chạy LuaTeX).
   - Giữ `\CalcQuiet`, `\CalcLoud`, `\CalcSetLocale` làm lệnh tiện ích tương thích (hoặc ghi chú alias), và lên lộ trình xử lý trùng lặp giữa `\CalcSet` với `\CalcSetup` (chọn `\CalcSetup` làm chuẩn chính giống `\GeoSetup`).

### Giai đoạn 2 (Quản lý Phạm vi & Dọn dẹp Workspace)
1. **Bổ sung `\CalcClearWorkspace { }` cho `FuncCompute`:**
   - Duyệt `\g__fastcalc_registry_seq` để xóa sạch toàn bộ đối tượng đã đăng ký (tương đương `\GeoClearWorkspace`), tách biệt rõ với `\CalcClear { m }` (xóa theo danh sách ID).
   - Hợp nhất/đánh dấu deprecated cho `\CalcDeleteFunction` (vì `\CalcClear{f}` đã đảm nhiệm trọn vẹn).
2. **Bổ sung `\CalcSetupPush` / `\CalcSetupPop` (và cân nhắc `\CalcScopeBegin` / `\CalcScopeEnd`):**
   - Lưu/khôi phục `backend`, `locale`, `on-error` để các môi trường vẽ/kiểm thử không làm rò rỉ cấu hình toàn cục sang phần sau của tài liệu.

### Giai đoạn 3 (Đồng bộ Tài liệu, Kiểm thử & `TeXAtlas`)
1. **Phân loại lại trên `TeXAtlas` (`sync-compute-libraries.mjs`):**
   - Chuyển `\CalcSetParams` từ Nhóm `1. Cấu hình...` sang Nhóm `2. Khai báo Hàm số & Đường cong`.
   - Đổi tên Nhóm 1 của `FuncCompute` thành `1. Cấu hình, Phiên bản & Phạm vi` đồng nhất với `GeoCompute`.
2. **Cập nhật Kiểm thử & Gate:**
   - Bổ sung test trong `FuncCompute/testfiles/` cho `\CalcVersion`, `\CalcVersionDate`, `\CalcRequireVersion`, `\CalcSetup{on-error=..., locale=...}`, `\CalcClearWorkspace`, `\CalcSetupPush`/`Pop`.
   - Chạy `gate/check.py`, `qa/lint_dag.py`, `l3build check` (3 engine) và `TeXAtlas/scripts/verify-renders.mjs` để xác nhận 100% pass.
