# REV-018 — Đánh giá Toàn diện Lỗi Hiển thị `FuncCompute` trên Giao diện `TeXAtlas` & Giải pháp Xử lý Triệt để

- **Ngày đánh giá:** 2026-12-04
- **Phạm vi kiểm tra:** Toàn bộ `149` lệnh công khai (`scope: 'public'`) của gói `FuncCompute` (`fastcalc.sty`) trong `TeXAtlas/src/data/libraries/funcCompute.ts`, kiểm chứng biên dịch thực tế qua endpoint `POST /api/compile-latex` (`TeXAtlas/vite.config.ts` + TeX Live 2025 `pdflatex` + `pdfcrop` + `pdftoppm`).

---

## 1. Kết quả Kiểm thử Toàn diện (`149/149` lệnh công khai)

| Trạng thái biên dịch | Số lượng | Tỷ lệ |
| :--- | :---: | :---: |
| Biên dịch & xuất ảnh thành công (`ok: true`, có nội dung PDF) | **21** | **14,1%** |
| Biên dịch thành công nhưng 0 trang PDF (`emptyOutput: true`) | **0** | **0,0%** |
| Lỗi biên dịch / lỗi xuất ảnh (`ok: false`) | **128** | **85,9%** |
| **Tổng cộng** | **149** | **100%** |

> [!WARNING]
> Tỷ lệ lỗi hiện tại ở mục `05. Kết quả hiển thị` của `FuncCompute` lên tới **85,9%** (`128/149` lệnh). Nguyên nhân chính không nằm ở lõi tính toán `fastcalc` (vốn đã pass `l3build check` 100% ở đợt `design-017`), mà nằm ở **3 tầng**: (1) cách trích xuất/sinh `exampleCode` trong `sync-compute-libraries.mjs`, (2) thiếu ngữ cảnh & thiếu nạp driver phụ ở `vite.config.ts`, và (3) cách xử lý PDF 0 trang.

---

## 2. Phân tích Nguyên nhân Gốc rễ (`128` lỗi)

| STT | Nhóm nguyên nhân gốc rễ | Số lệnh lỗi | Tỷ lệ trong 128 lỗi | Cơ chế gây lỗi cụ thể |
| :---: | :--- | :---: | :---: | :--- |
| 1 | **Ví dụ tổng hợp giả `{obj1}` / `{val}` (`syntheticFallback`)** | **51** | **39,8%** | Khi `api/fastcalc-user-api.md` không có khối `latex` khớp trực tiếp, `sync-compute-libraries.mjs` tự sinh chuỗi giả như `\CalcGetODE{obj1}` hoặc `\CalcNewFunction{obj1}[val]`. `l3keys` báo `key 'fastcalc/wiii/obj1' is unknown`, `No payload with id`, hoặc `Function obj1 is not defined`. |
| 2 | **Lọt placeholder tiếng Việt có dấu cách (`<tên hàm>`, `<id Area>`, ...)** | **31** | **24,2%** | Bộ lọc trong `sync-compute-libraries.mjs` dùng regex `/<[a-zA-Z0-9_\|-]+>/` chỉ bắt được placeholder ASCII không dấu cách. Các khối mẫu cú pháp trong `fastcalc-user-api.md` chứa `<tên hàm>`, `<id SpecialPoints>`, `<khóa viewport>`, `<danh sách khóa>` vẫn lọt vào `exampleCode` và làm `pdflatex` lỗi khi biên dịch. |
| 3 | **Mảnh ví dụ rời thiếu ngữ cảnh khởi tạo hoặc thiếu `tikzpicture`** | **18** | **14,1%** | Nhiều khối ```` ```latex ```` trong `fastcalc-user-api.md` là đoạn trích minh họa giả định đã khai báo trước `\CalcNewFunction{f}[...]`, `\CalcNewPiecewise{pw}[...]`, `\CalcNewSpline{spfn}[...]` hoặc viết `\draw` / `\CalcDrawCurves` mà không bọc trong `\begin{tikzpicture}...\end{tikzpicture}`. |
| 4 | **`pdftoppm` thất bại trên PDF 0 trang (lệnh không xuất chữ/hình)** | **14** | **10,9%** | Các lệnh chỉ tạo/cấu hình đối tượng trong bộ nhớ (ví dụ `\CalcNewConic`, `\CalcGetODE`, `\CalcGetParamCondition`, `\CalcQuiet`, `\CalcLoud`) khiến `pdflatex` kết thúc với `No pages of output`. Tuy nhiên `vite.config.ts` vẫn gọi `pdftoppm` khi không có trang PDF hợp lệ (hoặc `doc.pdf` rỗng), gây lỗi `Command failed: pdftoppm -png -r 200 -singlefile doc.pdf out`. |
| 5 | **Thiếu nạp driver phụ (`json`, `projection`, `3d`) khi dùng `[all]`** | **2** *(+ trong nhóm 1)* | **1,6%** | Trong `FuncCompute/src/fastcalc.sty`, tùy chọn `[all]` chỉ nạp `fastcalc-tikz-driver` và `fastcalc-tkztab-driver`, **chưa nạp** `fastcalc-json-driver.sty` (`\CalcJsonEncode`, `\CalcJsonExportAll`) và `fastcalc-projection-driver.sty` (`\CalcProjectionBuild`, ...), dẫn tới `Undefined control sequence`. |
| 6 | **Lỗi cú pháp trích xuất / không tương thích khóa độc lập** | **12** | **9,4%** | Một số khối trích có cú pháp chưa đóng môi trường, gọi macro nội bộ (`\fastcalc_tikz_legend`), hoặc truyền giá trị khóa không khớp kiểu (ví dụ `with-concavity` nhận boolean nhưng nhận giá trị khác). |

---

## 3. Đề xuất Giải pháp Xử lý Triệt để (3 Tầng)

### Giải pháp 1 — Xây dựng kho ví dụ chạy được chuẩn (MWE Registry) cho `TeXAtlas` (Triệt tiêu nhóm 1, 2, 3, 6)
1. **Sửa bộ lọc placeholder trong `TeXAtlas/scripts/sync-compute-libraries.mjs`:**
   - Mở rộng regex phát hiện placeholder sang `/<[^>\n]{1,40}>/` (bắt cả ký tự Unicode, khoảng trắng và dấu phẩy như `<tên1, tên2>`, `<id Area>`), đồng thời loại bỏ hoàn toàn các khối chứa `\fastcalc_` nội bộ hoặc môi trường chưa đóng.
2. **Tạo tầng nguồn ví dụ MWE tự lập (Self-Contained MWE) từ `testfiles/*.lvt` & bộ MWE chuẩn:**
   - Thay vì phụ thuộc vào các mảnh trích rời trong `api/*-user-api.md` hoặc fallback `{obj1}`, xây dựng cơ chế lấy/biên soạn **MWE tự lập hoàn chỉnh** cho từng lệnh:
     - Mọi MWE đều **tự khai báo đầy đủ đầu vào** (hàm `f`, `g`, hàm piecewise `pw`, spline `sp`, đối tượng `cp`, `opt`, ...) ngay trong đoạn mã ví dụ.
     - Mọi MWE đều **có đầu ra hiển thị rõ ràng** (in kết quả bằng `\CalcVal` / `\CalcPrint` / `\CalcExportTable` / `\CalcTkzTab` hoặc vẽ bằng `\CalcDraw` trong `tikzpicture`) để người dùng thấy kết quả trực quan ngay ở mục `05`.
     - Với các lệnh vẽ thành phần TikZ (`\CalcDrawCurves`, `\CalcDrawAsymptotes`, `\CalcDrawTangents`, `\CalcDrawEndpoints`, `\CalcDrawProjections`, `\CalcLegend`, ...), tự động bọc trong `\begin{tikzpicture}...\end{tikzpicture}` kèm `\CalcViewportSetup` / `\CalcDrawAxes`.
   - Áp dụng đồng bộ cơ chế này cho **cả 9 gói `*Compute`** (không chỉ `FuncCompute`) để tránh lặp lại lỗi tương tự ở `GeoCompute`, `GraphCompute`, `LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `StatCompute`, `TrigCompute`.

### Giải pháp 2 — Nâng cấp Endpoint Biên dịch `TeXAtlas/vite.config.ts` (Triệt tiêu nhóm 4 & 5)
1. **Xử lý chuẩn PDF 0 trang:**
   - Kiểm tra nội dung `doc.log` có chứa `No pages of output` hoặc kiểm tra `pdfinfo doc.pdf` (`Pages: 0`) trước khi gọi `pdfcrop` / `pdftoppm`; trả về `{ ok: true, emptyOutput: true, message: ... }` thay vì ném lỗi `pdftoppm`.
2. **Nạp đầy đủ các driver của `FuncCompute` trong preamble biên dịch:**
   - Khi biên dịch cho `func-compute`, bên cạnh `\usepackage[all]{fastcalc}`, nạp thêm `fastcalc-json-driver` và `fastcalc-projection-driver` (tương tự cho các driver phụ ở các gói khác nếu `[all]` chưa bao gồm), bảo đảm 100% lệnh công khai không bị `Undefined control sequence`.
3. **Bổ sung chế độ kiểm định tự động (Batch Verification Gate) cho `TeXAtlas`:**
   - Thêm script `TeXAtlas/scripts/verify-renders.mjs` chạy biên dịch kiểm tra toàn bộ MWE của từng gói và xuất báo cáo PASS/FAIL (`0` lỗi trước khi chốt).

### Giải pháp 3 — Chuẩn hóa dài hạn ở gói `FuncCompute` (Khuyến nghị)
- Trong `FuncCompute/src/fastcalc.sty`, xem xét để tùy chọn `[all]` (hoặc thêm tùy chọn `[drivers]`) nạp đầy đủ cả `fastcalc-json-driver` và `fastcalc-projection-driver` để nhất quán với kỳ vọng của người dùng khi khai báo `\usepackage[all]{fastcalc}`.
- Rà soát và hoàn thiện các khối ```` ```latex ```` trong `FuncCompute/api/fastcalc-user-api.md` để mỗi ví dụ minh họa có thể chạy độc lập khi người dùng sao chép trực tiếp.

---

## 4. Kết luận & Khuyến nghị Hành động Tiếp theo

- **Nguyên nhân cốt lõi** khiến nhiều lệnh `FuncCompute` báo lỗi hiển thị trên `TeXAtlas` là do `sync-compute-libraries.mjs` sinh ví dụ giả `{obj1}` (`51` lệnh) và trích nhầm các mảnh tài liệu chứa placeholder tiếng Việt (`31` lệnh) hoặc thiếu ngữ cảnh khai báo (`18` lệnh), cộng với việc `vite.config.ts` chưa xử lý PDF 0 trang (`14` lệnh) và chưa nạp `json`/`projection` driver (`2+` lệnh).
- **Đề xuất thực thi ngay:** Triển khai đồng thời **Giải pháp 1 + Giải pháp 2** (nâng cấp `vite.config.ts` + xây dựng kho MWE tự lập cho 149/149 lệnh `FuncCompute` và chạy `verify-renders.mjs` xác nhận đạt **149/149 PASS, 0 lỗi**), sau đó mở rộng sang 8 gói `*Compute` còn lại.
