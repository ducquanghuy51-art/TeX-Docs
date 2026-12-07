# Đánh giá & Giải thích các Lệnh Khác Biệt ở Mục Theme trong `LinAlgCompute` so với `FuncCompute`, `GeoCompute`, `GraphCompute`

- **Ngày đánh giá:** `2026-12-04`
- **Phạm vi:** So sánh mục `Hệ thống Theme` giữa 4 gói đã đồng bộ trên `TeXAtlas`: `FuncCompute`, `GeoCompute`, `GraphCompute` (đã dọn sạch theo Phương án B) và `LinAlgCompute`.

---

## 1. Bảng So sánh Trực diện 4 Gói

| Thành phần | `FuncCompute` | `GeoCompute` | `GraphCompute` | `LinAlgCompute` |
| :--- | :--- | :--- | :--- | :--- |
| **Bộ 3 lệnh Theme chuẩn (`AGENTS.md` §9.3)** | `\CalcTheme`<br>`\CalcDefineTheme`<br>`\CalcThemeStyle` | `\GeoTheme`<br>`\GeoDefineTheme`<br>`\GeoThemeStyle` | `\GraphTheme`<br>`\GraphDefineTheme`<br>`\GraphThemeStyle` | `\LPTheme`<br>`\LPDefineTheme`<br>`\LPThemeStyle` |
| **Lệnh khác / đặc thù** | `\CalcTkzTabTheme` *(riêng cho `tkz-tab`)* | *(Không có)* | *(Không có — đã dọn sạch)* | **6 lệnh khác biệt:**<br>• Legacy: `\LPTikzSet`, `\LPTikzDefineStyle`<br>• Alias `\LinAlg*`: `\LinAlgTheme`, `\LinAlgDefineTheme`, `\LinAlgDrawSet`, `\LinAlgTikzDefineStyle` |
| **Tổng số lệnh mục Theme** | **4** | **3** | **3** | **9** *(gấp 3 lần `GeoCompute`/`GraphCompute`)* |

---

## 2. Giải thích Chi tiết 6 Lệnh Khác Biệt trong `LinAlgCompute`

Toàn bộ các lệnh Theme của `LinAlgCompute` nằm trong [lpcompute-tikz.code.tex](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/LinAlgCompute/drivers/lpcompute-tikz.code.tex). Sự phình to lên **9 lệnh** xuất phát từ **2 lớp chồng lấn lịch sử** (chồng lấn nhiều hơn cả `GraphCompute` trước khi dọn):

### 2.1. Lớp 1 — Hai lệnh cấu hình TikZ cũ từ trước `design-015`
1. **`\LPTikzSet { O{} }`** (`total=12`: `drivers:3`, `testfiles:1`, `examples:1`, `api:7`):
   - Là lệnh cấu hình mặc định theo nhóm TeX của `lpcompute-tikz` (đặt `theme=`, `width=`, `grid=`, `line-style=`, ...).
   - **Lý do khác:** Trên `GeoCompute`, `GraphCompute`, `FuncCompute`, việc chọn theme được chuẩn hóa vào `\<Pfx>Theme`. Hiện `\LPTikzSet` vẫn đang được gọi bên trong `\LPTikzCornellSetup` (`drivers:1`), `fastlinalg-004-tikz-region-obj.lvt` (`testfiles:1`, chỉ dùng `width=6cm`) và `example-01` (`examples:1`, chỉ dùng `width=8.5cm`).
2. **`\LPTikzDefineStyle { m O{} }`** (`total=10`: `drivers:2`, `testfiles:1`, `api:7`):
   - Là lệnh lưu một mẫu style TikZ đặt tên riêng (`preset=...`, `grid=...`, `exclude-mode=...`).
   - **Lý do khác:** Trùng chức năng trực tiếp với `\LPDefineTheme { m O{sgk-vietnam} m }` (thậm chí giữ cú pháp cũ `m O{}` chứ không phải `{ m O{sgk-vietnam} m }`). Hiện chỉ còn dùng `1` lần trong `fastlinalg-004-tikz-region-obj.lvt` (`\LPTikzDefineStyle{mono}[preset=exam-bw,grid=true]`).

### 2.2. Lớp 2 — Bốn alias `\LinAlg*` sinh ra từ `design-013` (tiền tố kép `\LP*` ↔ `\LinAlg*`)
Theo `design-013`, tiền tố chuẩn của `LinAlgCompute` là `\LP*` (giống `\Calc*`, `\Geo*`, `\Graph*`). Tuy nhiên ở các đợt N1/N2 trước đây, gói đã tạo thêm bộ alias `\LinAlg*` bằng `\NewCommandCopy`, khiến mục Theme bị nhân đôi:
3. **`\LinAlgTheme`** (`-> \LPTheme`, `total=6`: `drivers:1`, `api:5`) — **không có mặt trong `testfiles/` hay `examples/`**.
4. **`\LinAlgDefineTheme`** (`-> \LPDefineTheme`, `total=4`: `drivers:1`, `api:3`) — **không có mặt trong `testfiles/` hay `examples/`**.
5. **`\LinAlgDrawSet`** (`-> \LPTikzSet`, `total=2`: `drivers:1`, `api:1`) — alias của lệnh legacy `\LPTikzSet`, **chưa từng được dùng trong bất kỳ `testfiles/` hay `examples/` nào**.
6. **`\LinAlgTikzDefineStyle`** (`-> \LPTikzDefineStyle`, `total=2`: `drivers:1`, `api:1`) — alias của lệnh legacy `\LPTikzDefineStyle`, **chưa từng được dùng trong bất kỳ `testfiles/` hay `examples/` nào**.

*(Ghi chú liên quan: Nhóm 8 còn có cặp `\LPTikzCornellSetup` (`total=9`) và `\LinAlgCornellSetup` (`total=2`), dùng để đặt `theme=cornell` + kích thước khung trong Cornell; bên trong `\LPTikzCornellSetup` gọi `\LPTikzSet[theme=cornell, width=..., max-width=..., max-height=..., aspect-ratio=auto]`.)*

---

## 3. Đánh giá Tổng hợp

- **Mức độ phụ thuộc rất thấp:** Trong `testfiles/` và `examples/`, 4 alias `\LinAlgTheme`, `\LinAlgDefineTheme`, `\LinAlgDrawSet`, `\LinAlgTikzDefineStyle` **có 0 lần sử dụng**; `\LPTikzDefineStyle` chỉ dùng **1 lần** (`testfiles`); `\LPTikzSet` chỉ dùng **1 lần** trong `testfiles` (`width=6cm`) và **1 lần** trong `examples` (`width=8.5cm`).
- **Tác động lên `TeXAtlas`:** Để cả 9 lệnh trong mục Theme tạo cảm giác rườm rà và trùng lặp chức năng (người dùng thấy cùng lúc `\LPTheme` + `\LinAlgTheme`, `\LPDefineTheme` + `\LinAlgDefineTheme` + `\LPTikzDefineStyle` + `\LinAlgTikzDefineStyle`, `\LPTikzSet` + `\LinAlgDrawSet`), phá vỡ tính nhất quán với bộ **3 lệnh chuẩn** của `GeoCompute` & `GraphCompute`.

---

## 4. Đề xuất Phương án Xử lý Tiếp theo

### Phương án A — Tinh gọn hiển thị trên `TeXAtlas`, giữ tương thích mã nguồn
- Giữ nguyên các lệnh cũ/alias trong `lpcompute-tikz.code.tex` để không phá vỡ file cũ nào.
- Nhưng trên `TeXAtlas` (`sync-compute-libraries.mjs`), đưa `\LPTheme`, `\LPDefineTheme`, `\LPThemeStyle` làm 3 lệnh chính của nhóm Theme (hoặc tách các alias `\LinAlg*` sang nhóm phụ/ẩn bớt lệnh trùng).
- **Nhược điểm:** `LinAlgCompute` vẫn giữ code dư thừa trong `drivers/` và `api/` chưa đồng nhất hoàn toàn với `GraphCompute`.

### Phương án B — Dọn triệt để mục Theme về đúng 3 lệnh chuẩn (Khuyến nghị, đồng bộ với `GraphCompute`)
Do mức độ phụ thuộc ở `testfiles/` và `examples/` cực nhỏ (chỉ 3 dòng!), có thể làm sạch hoàn toàn theo 4 bước:
1. **Chuyển cấu hình nội bộ của `\LPTikzSet` sang hàm `expl3` `\__lpcompute_tikz_set:n` (hoặc giữ `\LPSetup` / tham số cục bộ trên lệnh vẽ):**
   - Trong `testfiles/fastlinalg-004-tikz-region-obj.lvt`: đổi `\LPTikzSet[width=6cm]` thành `width=6cm` cục bộ hoặc giữ hàm nội bộ cho `\LPTikzCornellSetup` gọi `\__lpcompute_tikz_set:n`, đổi `\LPTikzDefineStyle{mono}[preset=exam-bw,grid=true]` sang `\LPDefineTheme{mono}[exam-bw]{grid=true}`.
   - Trong `examples/example-01`: chuyển `\LPTikzSet[width=8.5cm]` sang tùy chọn `width=8.5cm` trực tiếp ở lệnh vẽ hoặc `\LPSetup`.
2. **Xóa bỏ 6 lệnh khác biệt khỏi phần công khai của `drivers/lpcompute-tikz.code.tex`:** `\LPTikzSet`, `\LPTikzDefineStyle`, `\LinAlgDrawSet`, `\LinAlgTikzDefineStyle`, `\LinAlgTheme`, `\LinAlgDefineTheme`. *(Hoặc nếu vẫn muốn giữ bộ alias `\LinAlg*` cho thống nhất với các nhóm khác thì chỉ xóa 4 lệnh legacy `\LPTikzSet`, `\LPTikzDefineStyle`, `\LinAlgDrawSet`, `\LinAlgTikzDefineStyle` — còn lại `\LPTheme`, `\LPDefineTheme`, `\LPThemeStyle` + `\LinAlgTheme`, `\LinAlgDefineTheme`, `\LinAlgThemeStyle`).*
3. **Cập nhật `api/README.md`, `api/fastlinalg-user-api.md`, `CHANGELOG.md`** để `gate/check.py` tiếp tục pass 100%.
4. **Đồng bộ `TeXAtlas`:** Cập nhật `LINALG_COMPUTE_TAXONOMY` & `mwe-registry/linAlgCompute.mjs`, chạy lại `sync-compute-libraries.mjs`, `verify-renders.mjs linalg-compute --strict` (`failed=0`), `l3build check`, `lint` và `build`.
