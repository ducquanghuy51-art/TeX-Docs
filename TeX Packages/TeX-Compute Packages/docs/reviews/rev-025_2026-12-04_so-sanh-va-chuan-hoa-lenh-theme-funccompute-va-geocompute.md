# So sánh, Đối chiếu Hệ thống Lệnh Theme giữa `FuncCompute` & `GeoCompute` và Hướng Chuẩn hóa

> **Mã tài liệu:** `rev-025` · **Ngày:** `2026-12-04`  
> **Phạm vi đối chiếu:**  
> - `FuncCompute`: [fastcalc-themes.code.tex](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/FuncCompute/drivers/fastcalc-themes.code.tex), [fastcalc-tkztab-driver.sty](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/FuncCompute/drivers/fastcalc-tkztab-driver.sty#L261-L266)  
> - `GeoCompute`: [geodraw-theme.code.tex](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/GeoCompute/drivers/geodraw-theme.code.tex), [fastgeo-extra.code.tex](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/GeoCompute/src/fastgeo-extra.code.tex)  
> **Quy chuẩn tham chiếu:** `design-015`, `design-016` (`.agents/rules/api-syntax-and-theme-standards.md`)

---

## 1. Bảng Đối chiếu Chi tiết Lệnh & Kiến trúc Theme

| Tiêu chí | `FuncCompute` (`fastcalc`) | `GeoCompute` (`fastgeo`) | Nhận xét & Độ lệch |
|---|---|---|---|
| **Số lệnh Theme công khai** | **3 lệnh:** `\CalcTheme`, `\CalcDefineTheme`, `\CalcTkzTabTheme` | **4 lệnh:** `\GeoTheme`, `\GeoDefineTheme`, `\GeoThemeStyle`, `\GeoActivatePrintStyles` *(deprecated)* | Mỗi gói có thêm 1–2 lệnh đặc thù/cũ ngoài 2 lệnh cốt lõi. |
| **Kích hoạt Theme** | `\CalcTheme { s m }` (cục bộ / `*` toàn cục) | `\GeoTheme { s m }` (cục bộ / `*` toàn cục) | **Khớp 100%** về chữ ký `{ s m }` và hành vi `*`. |
| **Định nghĩa Theme mới** | `\CalcDefineTheme { m O{sgk-vietnam} m }` | `\GeoDefineTheme { m o m }` | `FuncCompute` dùng `O{sgk-vietnam}` (chuẩn `design-016`); `GeoCompute` vẫn dùng `o` + `\IfNoValueTF`. |
| **Kế thừa `[<base>]` trong `DefineTheme`** | **Lỗi logic tiềm ẩn:** `\CalcDefineTheme` (dòng 340–345) chỉ ghi nhận `#2` vào `prop` (`#1.base`) mà gọi `\fastcalc_define_theme:nn {#1} {#3}` (không gọi `fastcalc_define_theme_with_base:nnn`) → **chưa kế thừa thật** từ `[<base>]`! | **Kế thừa thật sự:** `\GeoDefineTheme` chèn `parent = \l_tmpb_tl` và sao chép toàn bộ `Role` + `Element` của theme cha vào theme con. | `GeoCompute` làm đúng cơ chế kế thừa; `FuncCompute` cần nối lại vào `fastcalc_define_theme_with_base:nnn`. |
| **Cơ chế lưu trữ & tra cứu** | Dựa trên `/tikz/fc_themes/<name>/.style` (`\tikzset`), lưu trực tiếp 9 slot (`fc canvas`, `fc grid`, `fc axis`, `fc curve primary/secondary`, `fc asymptote`, `fc point`, `fc region`, `fc label`). | **Kiến trúc 3 tầng `O(1)` expandable** trong `expl3`: `Role` (`6` vai trò: `primary`, `secondary`, `auxiliary`, `accent`, `hidden`, `locus`) → `Element` (`27` phần tử: `canvas`, `grid`, `axes`, `point`, `segment`, ...) → Local Override. | `GeoCompute` ưu việt hơn về kiến trúc (tách `Role` khỏi `Element`, tra cứu expandable bằng `\GeoThemeStyle`), nhưng `FuncCompute` gọn nhẹ với TikZ. |
| **Bộ 4+1 Theme chuẩn (`design-015`)** | **Có đủ định nghĩa thật:** `sgk-vietnam`, `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, `class-sync` (kèm `modern_flat`, `sgk_bw`, `blueprint_dark`, `academic_serif`). | **Thiếu định nghĩa thật:** chỉ định nghĩa `default`, `exam`, `textbook`, `slide`, `blueprint`. Hàm `\__geodraw_std_norm_theme:nN` chỉ chuẩn hóa tên (`cornell` → `cornell-pastel`, `auto` → `class-sync`), **nhưng chưa định nghĩa các theme đó** → gọi `\GeoTheme{sgk-vietnam}` hay `class-sync` sẽ báo cảnh báo `theme-unknown`! | **Lệch nghiêm trọng ở `GeoCompute`:** thiếu định nghĩa cho đúng bộ 4+1 theme chuẩn `design-015`. |
| **Cầu nối `.cls` (`class-sync`)** | **Đầy đủ:** khai báo fallback `\providecolor{tcCanvas}`..`tcGrid`, `\tcClassBWMode`, `\tcClassLineWidth`, `\tcClassLabelFont` và hook `begindocument` tự kích hoạt `class-sync` nếu `\tcClassThemeActive` = `true`. | **Chưa có:** chưa khai báo token `tcCanvas`..`tcGrid` và chưa có hook `begindocument` trong `geodraw-theme.code.tex`. | Cần bổ sung nguyên khối cầu nối `.cls` sang `GeoCompute`. |
| **Lệnh đặc thù / cũ** | `\CalcTkzTabTheme { m }` (chỉ đặt `\g__fastcalc_tkz_theme_tl` toàn cục, không chuẩn hóa `_` → `-` ở tham số truyền vào; dù `\CalcTheme` tự đồng bộ sang `\g__fastcalc_tkz_theme_tl`). | `\GeoThemeStyle { m }` (expandable: trả về chuỗi TikZ của 1 phần tử/vai trò); `\GeoActivatePrintStyles` (deprecated, ghi Info nhắc chuyển sang `\GeoTheme{exam}`). | Cần thu gọn/chuẩn hóa để đồng nhất 2 gói. |

---

## 2. Tổng hợp Các Điểm Cần Sửa & Chuẩn hóa Ngay

1. **`GeoCompute` thiếu định nghĩa 4+1 theme chuẩn `design-015` và cầu nối `.cls`:**
   - Gọi `\GeoTheme{sgk-vietnam}`, `\GeoTheme{cornell-pastel}`, `\GeoTheme{handwriting-sketch}`, `\GeoTheme{chalkboard-edu}` hoặc `\GeoTheme{class-sync}` trên `GeoCompute` hiện tại đều thất bại (`theme-unknown`).
2. **`FuncCompute` hỏng kế thừa `[<base>]` trong `\CalcDefineTheme`:**
   - Trong [fastcalc-themes.code.tex](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/FuncCompute/drivers/fastcalc-themes.code.tex#L320-L345), hàm `\fastcalc_define_theme_with_base:nnn` đã viết sẵn nhưng `\CalcDefineTheme` lại gọi `\fastcalc_define_theme:nn {#1} {#3}`, khiến `[<base>]` bị bỏ qua khi render TikZ.
3. **Chênh lệch chữ ký `\DefineTheme` và lệnh phụ:**
   - `GeoDefineTheme { m o m }` cần nâng lên `{ m O{sgk-vietnam} m }` giống `CalcDefineTheme`.
   - `\CalcTkzTabTheme` nên đi qua `\__fastcalc_std_norm_theme:nN` (chuẩn `kebab-case`) hoặc gộp làm tùy chọn của `\CalcTheme`; `\GeoActivatePrintStyles` nên lên lộ trình gỡ bỏ tương tự đợt xóa alias cũ.

---

## 3. Đề xuất Chuẩn Theme Thống nhất Cho Toàn Dự án (`FuncCompute` ↔ `GeoCompute`)

### 3.1. Bộ API Theme Chuẩn Chung (2 Lệnh Cốt lõi + 1 Lệnh Đọc Tùy chọn)

| Lệnh chuẩn | Chữ ký `expl3` | Hành vi chuẩn |
|---|---|---|
| `\<Pfx>Theme` | `{ s m }` | Kích hoạt theme **cục bộ** (không `*`) hoặc **toàn cục** (có `*`); tự chuẩn hóa `_` → `-` và alias phổ biến; ở `FuncCompute` tự đồng bộ luôn theme cho `tkz-tab`. |
| `\<Pfx>DefineTheme` | `{ m O{sgk-vietnam} m }` | Định nghĩa theme mới `<tên>`, kế thừa đầy đủ mọi slot/role từ `[<cơ-sở>]` (mặc định `sgk-vietnam`) rồi ghi đè `<khóa>`. |
| `\<Pfx>ThemeStyle` *(tùy chọn)* | `\NewExpandableDocumentCommand { m }` | Trả về chuỗi TikZ của 1 slot/role hiện hành (hữu ích khi người dùng vẽ bổ sung bằng `\draw[\GeoThemeStyle{primary}] ...`). |

### 3.2. Bộ Khóa & Preset Thống nhất giữa 2 Gói
1. **5 Tên Theme Bắt buộc (4+1 `design-015`):**
   - `sgk-vietnam` (mặc định chuẩn sách giáo khoa/đề thi)
   - `cornell-pastel` (nền kem nhẹ, ghi chú học tập)
   - `handwriting-sketch` (nét mực vẽ tay)
   - `chalkboard-edu` (nền bảng xanh, chữ phấn vàng/trắng)
   - `class-sync` (đọc động `tcCanvas`, `tcInk`, `tcPrimary`, `tcSecondary`, `tcAccent`, `tcHighlight`, `tcMuted`, `tcAxis`, `tcGrid`, `\tcClassBWMode`, `\tcClassLineWidth`, `\tcClassLabelFont` từ `.cls`)
   - Giữ `default`, `exam`, `textbook`, `slide`, `blueprint` của `GeoCompute` và ánh xạ tương ứng (`textbook` → `sgk-vietnam`, `blueprint` → alias của `blueprint` / `chalkboard-edu`...).
2. **Đặt tên Slot Khóa Thống nhất (`kebab-case`):**
   - Dùng chung bộ khóa cốt lõi giữa 2 gói khi định nghĩa theme trong `\<Pfx>DefineTheme`: `canvas`, `grid`, `axis` (hoặc `axes`), `primary`, `secondary`, `auxiliary`, `accent`, `point`, `fill` (hoặc `region`), `label`.

### 3.3. Lộ trình Triển khai Khuyến nghị (2 Bước)
- **Bước 1 (Sửa lỗi ngay, không phá tương thích):**
  1. Trong `FuncCompute/drivers/fastcalc-themes.code.tex`: nối `\CalcDefineTheme` sang `\fastcalc_define_theme_with_base:nnn {#1} {#2} {#3}` để `[<base>]` hoạt động đúng; chuẩn hóa `\CalcTkzTabTheme` qua `\__fastcalc_std_norm_theme:nN`.
  2. Trong `GeoCompute/drivers/geodraw-theme.code.tex`: đổi `\GeoDefineTheme` sang `{ m O{sgk-vietnam} m }`, định nghĩa đầy đủ 5 theme chuẩn `sgk-vietnam`, `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, `class-sync` (kèm `\providecolor{tcCanvas..tcGrid}` và hook `begindocument`).
- **Bước 2 (Kiểm chứng chéo):**
  - Chạy `l3build check` (gồm `*-900-contract-syntax-theme.lvt`) trên cả `FuncCompute` và `GeoCompute` + `verify-renders.mjs` trên `TeXAtlas`.
