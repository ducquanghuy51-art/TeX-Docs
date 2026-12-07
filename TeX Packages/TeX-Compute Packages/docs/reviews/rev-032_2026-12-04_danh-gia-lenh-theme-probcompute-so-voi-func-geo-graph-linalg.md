# Đánh giá & Giải thích các Lệnh Khác Biệt ở Mục Theme trong `ProbCompute` so với `FuncCompute`, `GeoCompute`, `GraphCompute`, `LinAlgCompute`

- **Ngày đánh giá:** `2026-12-04`
- **Phạm vi:** So sánh mục `Hệ thống Theme` giữa 5 gói đã đồng bộ trên `TeXAtlas`: `FuncCompute`, `GeoCompute`, `GraphCompute`, `LinAlgCompute` (3 gói sau đã dọn sạch về đúng 3 lệnh Theme chuẩn) và `ProbCompute`.

---

## 1. Bảng So sánh Trực diện 5 Gói

| Thành phần | `FuncCompute` | `GeoCompute` | `GraphCompute` | `LinAlgCompute` | `ProbCompute` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Bộ 3 lệnh Theme chuẩn (`AGENTS.md` §9.3)** | `\CalcTheme`<br>`\CalcDefineTheme`<br>`\CalcThemeStyle` | `\GeoTheme`<br>`\GeoDefineTheme`<br>`\GeoThemeStyle` | `\GraphTheme`<br>`\GraphDefineTheme`<br>`\GraphThemeStyle` | `\LPTheme`<br>`\LPDefineTheme`<br>`\LPThemeStyle` | `\ProbTheme`<br>`\ProbDefineTheme`<br>`\ProbThemeStyle` |
| **Lệnh khác / đặc thù** | `\CalcTkzTabTheme` *(riêng cho `tkz-tab`)* | *(Không có)* | *(Không có)* | *(Không có)* | **3 lệnh khác biệt:**<br>• `\ProbTikzSet { O{} }`<br>• `\ProbDrawSet` *(alias của `\ProbTikzSet`)*<br>• `\ProbTikzDefineStyle { m O{} }` |
| **Tổng số lệnh mục Theme** | **4** | **3** | **3** | **3** | **6** *(gấp đôi chuẩn 3 lệnh)* |

---

## 2. Giải thích Chi tiết 3 Lệnh Khác Biệt trong `ProbCompute`

Ba lệnh khác biệt này phân bố tại [fastprob-tikz-driver.code.tex](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/ProbCompute/drivers/fastprob-tikz-driver.code.tex) và được gọi nội bộ từ [fastprob-tikz-theme.code.tex](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/ProbCompute/drivers/fastprob-tikz-theme.code.tex) / [fastprob-tikz-cornell.code.tex](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/ProbCompute/drivers/fastprob-tikz-cornell.code.tex):

### 2.1. `\ProbTikzSet { O{} }` (`total=11`: `drivers:6`, `testfiles:1`, `tests:1`, `api:3`)
- **Bản chất:** Lệnh cấu hình mặc định theo nhóm TeX của `fastprob-tikz-driver` (đặt `theme=`, `orientation=`, `max-width=`, `background=`, ...).
- **Quan hệ nội bộ:** Hiện đang được gọi bên trong `\ProbTheme` (`fastprob-tikz-theme.code.tex`) và `\ProbCornellPanel` / `\__fp_cornell_picture:n` (`fastprob-tikz-cornell.code.tex`).
- **Vì sao khác 4 gói kia:** Việc chọn theme đã có `\ProbTheme`, còn tùy chọn cục bộ như `orientation=down` hay `max-width=` thuộc về từng lệnh vẽ; `testfiles/fastprob-006-tikz-themes.lvt` chỉ gọi `\ProbTikzSet[orientation=down]` đúng `1` lần, `examples/` có `0` lần.

### 2.2. `\ProbDrawSet` (`total=3`: `drivers:1`, `api:2`)
- **Bản chất:** Là bản sao alias (`\NewCommandCopy \ProbDrawSet \ProbTikzSet`) tạo ở đợt `design-013` Phương án A.
- **Tình trạng thực tế:** **0 lần sử dụng** trong cả `testfiles/`, `tests/` lẫn `examples/`. Việc tồn tại song song cả `\ProbDrawSet` và `\ProbTikzSet` khiến 1 chức năng bị lặp 2 lệnh trên `TeXAtlas`.

### 2.3. `\ProbTikzDefineStyle { m O{} }` (`total=11`: `drivers:8`, `testfiles:1`, `tests:1`, `api:1`)
- **Bản chất:** Lệnh định nghĩa style toàn cục theo tên (`preset=...`, màu sắc/nét vẽ), lưu vào `\g__fp_tikz_styles_prop`.
- **Quan hệ nội bộ:** Cả `\ProbDefineTheme` lẫn phần khởi tạo 4 theme `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, `class-sync` trong `fastprob-tikz-theme.code.tex` đều đang gọi lại `\ProbTikzDefineStyle`.
- **Vì sao khác 4 gói kia:** Trùng 100% chức năng với `\ProbDefineTheme { m O{sgk-vietnam} m }`; trong `testfiles/fastprob-006-tikz-themes.lvt` chỉ dùng `1` lần (`\ProbTikzDefineStyle{custom}[preset=blueprint-dark]`), và `0` lần trong `examples/`.

---

## 3. Đề xuất Phương án Xử lý Tiếp theo

### Phương án A — Tinh gọn hiển thị trên `TeXAtlas`, giữ nguyên mã nguồn `drivers/`
- Giữ `\ProbTikzSet`, `\ProbDrawSet`, `\ProbTikzDefineStyle` trong `drivers/` để tương thích ngược, nhưng chỉ đưa 3 lệnh chuẩn (`\ProbTheme`, `\ProbDefineTheme`, `\ProbThemeStyle`) vào nhóm Theme trên `TeXAtlas`.
- **Hạn chế:** Mã nguồn và tài liệu `api/` của `ProbCompute` vẫn còn 3 lệnh trùng lặp so với `GraphCompute` và `LinAlgCompute`.

### Phương án B — Dọn triệt để về đúng 3 lệnh Theme chuẩn (Khuyến nghị, đồng bộ 100% với `GeoCompute`, `GraphCompute`, `LinAlgCompute`)
Vì **không có ví dụ `examples/` nào dùng** và `testfiles/` chỉ có đúng 2 dòng trong `fastprob-006-tikz-themes.lvt`, Phương án B rất an toàn và gọn:
1. **Chuyển `\ProbTikzSet` và `\ProbTikzDefineStyle` thành hàm `expl3` nội bộ** (`\__fp_tikz_set:n` và `\__fp_tikz_define_style:nn`) trong `drivers/fastprob-tikz-driver.code.tex`; cập nhật các lời gọi nội bộ ở `fastprob-tikz-theme.code.tex` và `fastprob-tikz-cornell.code.tex` sang 2 hàm `expl3` này (lưu ý tuân thủ `lint_dag.py`: tiền tố `\__fp_tikz_*` thuộc `VISUAL_PARTS`).
2. **Xóa bỏ 3 lệnh công khai `\ProbTikzSet`, `\ProbDrawSet`, `\ProbTikzDefineStyle`**, cập nhật `testfiles/fastprob-006-tikz-themes.lvt` và `tests/phase5.tex` sang `\ProbDefineTheme` / `\ProbTheme` / tham số cục bộ `orientation=down`.
3. **Cập nhật `api/README.md`, `api/fastprob-user-api.md`, `CHANGELOG.md`** (từ `63` về `60` lệnh).
4. **Cập nhật `TeXAtlas`** (`sync-compute-libraries.mjs` nhóm `10. Hệ thống Theme` chỉ còn `['ProbTheme', 'ProbDefineTheme', 'ProbThemeStyle']` và `mwe-registry/probCompute.mjs`), rồi chạy lại toàn bộ `gate/check.py`, `lint_dag.py`, `l3build check`, `sync-compute-libraries.mjs`, `verify-renders.mjs prob-compute --strict`, `lint` và `build`.
