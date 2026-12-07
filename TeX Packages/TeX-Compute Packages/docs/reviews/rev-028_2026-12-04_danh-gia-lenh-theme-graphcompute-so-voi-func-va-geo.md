# Đánh giá & Giải thích các Lệnh Khác Biệt ở Mục Theme trong `GraphCompute` so với `FuncCompute` và `GeoCompute`

- **Ngày đánh giá:** `2026-12-04`
- **Phạm vi:** So sánh nhóm `Hệ thống Theme` giữa 3 gói: `FuncCompute` (`fastcalc.sty`), `GeoCompute` (`fastgeo.sty`) và `GraphCompute` (`fastgraph.sty`) — cả ở mã nguồn `drivers/` lẫn phân nhóm hiển thị trên `TeXAtlas`.

---

## 1. Bảng So sánh Trực diện 3 Gói

| Thành phần | `FuncCompute` (`14. Hệ thống Theme`) | `GeoCompute` (`21. Hệ thống Theme`) | `GraphCompute` (`14. Hệ thống Theme & Kiểu hiển thị`) |
| :--- | :--- | :--- | :--- |
| **Bộ 3 lệnh Theme chuẩn (`design-015` & `AGENTS.md` §9.3)** | `\CalcTheme { s m }`<br>`\CalcDefineTheme { m O{sgk-vietnam} m }`<br>`\CalcThemeStyle { m }` | `\GeoTheme { s m }`<br>`\GeoDefineTheme { m O{default} m }`<br>`\GeoThemeStyle { m }` | `\GraphTheme { s m }`<br>`\GraphDefineTheme { m O{sgk-vietnam} m }`<br>`\GraphThemeStyle { m }` |
| **Các lệnh khác trong mục Theme** | `\CalcTkzTabTheme { m }` *(lệnh riêng cho driver bảng biến thiên `tkz-tab`)* | *(Không có lệnh thừa/legacy)* | `\GraphDrawSet` *(alias của `\GraphTikzSet`)*<br>`\GraphTikzSet { O{} }` *(legacy Tier 2)*<br>`\GraphTikzDefineStyle { m O{} }` *(legacy)* |
| **Tổng số lệnh mục Theme** | **4** | **3** | **6** |

---

## 2. Giải thích Chi tiết 3 Lệnh Khác Biệt của `GraphCompute`

Trong `GraphCompute/drivers/fastgraph-tikz-themes.code.tex`, ngoài bộ 3 lệnh chuẩn (`\GraphTheme`, `\GraphDefineTheme`, `\GraphThemeStyle`), còn tồn tại **3 lệnh khác** là `\GraphTikzSet`, `\GraphDrawSet`, và `\GraphTikzDefineStyle`. Nguyên nhân lịch sử và bản chất kỹ thuật của từng lệnh như sau:

### 2.1. `\GraphTikzSet { O{} }` — Lệnh cấu hình TikZ Tier 2 (giai đoạn v2.0 trước `design-015`)
- **Bản chất:** Đây là lệnh gốc của `fastgraph` để cấu hình theo nhóm TeX (Tier 2), nhận các khóa `theme`, `vertex-style`, `edge-style`, `highlight-style`, `weight-style`, `bridge-style`, `canvas-style`, `bg`.
- **Điểm khác với `FuncCompute`/`GeoCompute`:**
  - Trên `FuncCompute` và `GeoCompute`, việc chuyển theme và tùy biến style cục bộ được gom vào `\CalcTheme` / `\GeoTheme` (chọn theme) và `\CalcDefineTheme` / `\GeoDefineTheme` (định nghĩa biến thể từ theme gốc), không tách một lệnh `*TikzSet` riêng.
  - Ở `GraphCompute`, `\GraphTheme` hiện tại thực chất gọi lại `\GraphTikzSet[theme=#2]` (khi không có `*`), nhưng `\GraphTikzSet` lại vừa chứa khóa `theme=` (trùng chức năng với `\GraphTheme`) vừa chứa 7 khóa `*-style`/`bg` (chỉnh cục bộ không cần đặt tên theme mới).
- **Mức độ sử dụng hiện tại:** Xuất hiện `27` lần trong `GraphCompute/` (`drivers: 9`, `testfiles: 3`, `api: 15`).

### 2.2. `\GraphDrawSet` — Alias đổi tên theo chuẩn tiền tố `design-013`
- **Bản chất:** Được khai báo bằng `\NewCommandCopy \GraphDrawSet \GraphTikzSet` (dòng 636 của `fastgraph-tikz-themes.code.tex`).
- **Vì sao xuất hiện:** Trong đợt chuẩn hóa tiền tố `design-013` (Phương án A), toàn bộ các lệnh có chữ `Tikz` (`\GraphTikzDraw*`, `\GraphTikzSet`) được tạo bản sao chuẩn hóa thành `\GraphDraw*` / `\GraphDrawSet` để che bớt tên backend `Tikz` khỏi giao diện người dùng.
- **Điểm bất nhất:** Kết quả là cùng một chức năng Tier 2 lại có **2 lệnh song song** (`\GraphDrawSet` và `\GraphTikzSet`) cùng hiển thị trên `TeXAtlas`, trong khi `GeoCompute` và `FuncCompute` hoàn toàn không có cặp `*DrawSet` / `*TikzSet` nào.
- **Mức độ sử dụng hiện tại:** Chỉ có `2` lần xuất hiện (`drivers: 1`, `api: 1`), gần như không dùng trong `testfiles/` hay `examples/`.

### 2.3. `\GraphTikzDefineStyle { m O{} }` — Lệnh tiền thân của `\GraphDefineTheme`
- **Bản chất:** Khai báo style toàn cục có tên (kế thừa từ `preset=...` + các khóa `vertex-style`, `edge-style`, ..., `bg`), lưu vào `\g__fastgraph_tikz_styles_prop`.
- **Quan hệ với `\GraphDefineTheme`:** `\GraphDefineTheme { m O{sgk-vietnam} m }` hiện chỉ là lớp bọc gọi `\GraphTikzDefineStyle{#1}[preset={#2}, #3]`.
- **Vì sao khác `FuncCompute`/`GeoCompute`:**
  - Trên `FuncCompute` và `GeoCompute`, chỉ có **1 lệnh duy nhất** cho người dùng là `\CalcDefineTheme` / `\GeoDefineTheme`.
  - Trên `GraphCompute`, `\GraphTikzDefineStyle` là lệnh v2.0 cũ (lúc `GraphDefineTheme` chưa có trong `design-015`), và hiện cả 2 cùng tồn tại trong API công khai.
- **Mức độ sử dụng hiện tại:** Xuất hiện `28` lần (`drivers: 5`, `testfiles: 4`, `examples: 5`, `api: 14`).

---

## 3. Đánh giá Tổng hợp

1. **Về mặt chức năng:**
   - `\GraphTikzDefineStyle` **trùng 100% chức năng** với `\GraphDefineTheme` (chỉ khác cú pháp cũ `{ m O{} }` so với `{ m O{sgk-vietnam} m }`). Việc để cả 2 lệnh công khai trong cùng mục Theme gây nhiễu cho người dùng khi tra cứu trên `TeXAtlas`.
   - `\GraphTikzSet` và `\GraphDrawSet` là **1 cặp trùng lặp nhau**, trong đó phần `theme=` của chúng lại **trùng tiếp với `\GraphTheme`**. Tuy nhiên, 7 khóa override nhanh (`vertex-style=...`, `edge-style=...`, `bg=...` trong phạm vi một nhóm TeX mà không cần đặt tên theme mới) vẫn đang được dùng trong một số test/driver.
2. **Về tính đối xứng giữa các gói (`AGENTS.md` Mục 9.3):**
   - `GeoCompute` (đã dọn bỏ `\GeoActivatePrintStyles`) và `FuncCompute` (chỉ thêm `\CalcTkzTabTheme` cho driver bảng biến thiên đặc thù) đều rất gọn.
   - `GraphCompute` còn giữ nguyên bộ 3 lệnh legacy (`\GraphTikzSet`, `\GraphDrawSet`, `\GraphTikzDefineStyle`) khiến mục Theme phình lên 6 lệnh (gấp đôi `GeoCompute`).

---

## 4. Đề xuất Phương án Xử lý Tiếp theo

Có **2 phương án** tùy theo mức độ muốn tương thích ngược hay làm sạch triệt để:

### Phương án A — Khuyến nghị (Làm sạch chuẩn đối xứng, giữ tương thích nội bộ an toàn)
1. **Hạ cấp `\GraphTikzDefineStyle` thành lệnh nội bộ hoặc alias deprecated (không đưa lên API công khai mới):**
   - Chuyển phần thân xử lý `fastgraph_tikz_style_define:nn` làm hàm `expl3` thuần nội bộ cho `\GraphDefineTheme`.
   - Có thể giữ `\GraphTikzDefineStyle` như alias tương thích ngược (ghi chú `[Deprecated]` hoặc chuyển các ví dụ `examples/`, `testfiles/` sang `\GraphDefineTheme`), rồi **loại khỏi danh mục công khai `TeXAtlas`** (hoặc gom vào nhóm phụ/ghi chú deprecated như đã xử lý các lệnh cũ ở `GeoCompute`).
2. **Hợp nhất `\GraphTikzSet` + `\GraphDrawSet`:**
   - Nếu vẫn muốn giữ khả năng chỉnh nhanh `vertex-style`/`edge-style` theo nhóm TeX không cần đặt tên theme: chỉ giữ **1 tên chuẩn duy nhất là `\GraphDrawSet`** (hoặc tích hợp làm tùy chọn `O{}` của `\GraphTheme`, tương tự `GraphTheme{<name>}[vertex-style=...]`), và đưa `\GraphTikzSet` về trạng thái alias tương thích ẩn khỏi UI chính của `TeXAtlas`.
   - Khi đó, mục `14. Hệ thống Theme` của `GraphCompute` trên `TeXAtlas` chỉ còn đúng **3 lệnh chuẩn** (`\GraphTheme`, `\GraphDefineTheme`, `\GraphThemeStyle`) — đối xứng **100%** với `GeoCompute` (hoặc tối đa **4 lệnh** nếu giữ `\GraphDrawSet` cho override nhanh Tier 2).

### Phương án B — Dọn triệt để (Phá vỡ tương thích cũ nếu xác định nâng bản `v2.1.0`)
1. Cập nhật `4` tệp `testfiles/` và `5` chỗ trong `examples/` từ `\GraphTikzDefineStyle` → `\GraphDefineTheme` và `\GraphTikzSet` → `\GraphTheme` (hoặc `\GraphDrawSet`).
2. Xóa bỏ hoàn toàn `\GraphTikzDefineStyle`, `\GraphTikzSet` (và `\GraphDrawSet` nếu chuyển override sang `\GraphTheme`), cập nhật `api/*.md`, `CHANGELOG.md`, `TeXAtlas/scripts/sync-compute-libraries.mjs`, `TeXAtlas/scripts/mwe-registry/graphCompute.mjs`.
3. Chạy lại `gate/check.py`, `lint_dag.py`, `l3build check`, `sync-compute-libraries.mjs`, và `verify-renders.mjs graph-compute --strict`.

> **Khuyến nghị triển khai:** Chọn **Phương án A** (chuyển `testfiles/` + `examples/` sang `\GraphDefineTheme` / `\GraphTheme`, giữ alias `\GraphTikz*` ở tầng tương thích nhưng tách khỏi danh sách lệnh chuẩn của mục Theme trên `TeXAtlas`), để vừa đạt độ sạch đối xứng 100% với `GeoCompute` & `FuncCompute`, vừa không làm gãy tài liệu LaTeX cũ của người dùng.
