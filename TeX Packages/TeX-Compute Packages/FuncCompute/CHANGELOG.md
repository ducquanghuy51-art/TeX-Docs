# Changelog — fastcalc

Định dạng theo [Keep a Changelog](https://keepachangelog.com/).

## [Unreleased]

## [0.2.0] - 2026-12-19

### Changed (review-010)

- `decimals` is the key of `\CalcFormatNumber`; `digits` remains as an alias.
- New key `eval-engine={l3fp,lua}`; `backend={l3fp,lua}` remains as an alias.


### Removed
- Removed `api/`, `manuals/` and `examples/`; the gate no longer checks them.

### Changed
- QA tooling is shared: `gate/check.py` and the `qa/` entry points call `../tools/`, with per-package settings in `qa/config.py`. The gate also checks date format, key naming and the `table` default.

### Fixed
- `build.lua` now unpacks and installs the runtime files in `drivers/`, which `src/` loads; a clean install no longer lacks them.

### Added
- Bổ sung `\CalcValStrict{<id>.<field>}` (`src/fastcalc-user.sty`) đối xứng với `\GeoValStrict`, phát lỗi `user-unknown-payload`/`user-no-field` khi truy xuất trường không tồn tại.
- Bổ sung lệnh quản lý phạm vi và dọn dẹp workspace `\CalcSetupPush`, `\CalcSetupPop`, `\CalcClearWorkspace`, `\CalcScopeBegin`, `\CalcScopeEnd` và môi trường `CalcScope` (`src/fastcalc-store.sty`, `src/fastcalc-api.sty`, `src/fastcalc-user.sty`) đối xứng với `GeoCompute`.
- Bổ sung bộ 3 lệnh phiên bản chuẩn `\CalcVersion`, `\CalcVersionDate` (expandable) và `\CalcRequireVersion{<ver>}` (`src/fastcalc-user.sty`) đối xứng với `GeoCompute`.
- Bổ sung khóa `on-error={error,warning,silent}` (`src/fastcalc-kernel.sty`) và `locale` (`src/fastcalc-api.sty`) cho `\CalcSetup`.
- Bổ sung lệnh expandable `\CalcThemeStyle{<slot>}` (`drivers/fastcalc-themes.code.tex`) đối xứng với `\GeoThemeStyle` của `GeoCompute`, cùng alias slot chuẩn (`primary`, `secondary`, `axes`, `fill`).
- Thêm ví dụ chuẩn `design-014` (`examples/example-01_2026-12-02_giao-hai-do-thi-va-dien-tich-hinh-phang/`) minh họa tìm giao điểm 2 đồ thị và tính/tô bóng diện tích hình phẳng (pass `pdflatex`, `xelatex`, `lualatex`).
- Regression test suite standardized to `design-017` (`T-Full`): added `900`/`901` contract & `[nodraw]` guard tests and expanded `testfiles/*.lvt` to >=85% public command coverage across `pdftex`, `xetex`, and `luatex`.
- Thêm ví dụ thực tế chuẩn `design-014` (`examples/example-06_2026-12-02_toi-uu-loi-nhuan-san-xuat/`) dùng khuôn mẫu `tc-example.sty` và bộ lệnh chuẩn `design-013` (pass `pdflatex`, `xelatex`, `lualatex`).

### Fixed
- Sửa `\CalcVal` (`src/fastcalc-user.sty`) dùng `\prop_item:ce` để mở rộng tên trường đã cắt khoảng trắng thay vì tra cứu khóa nguyên văn, sửa `\CalcPrintPiecewise` gọi `\__fastcalc_tex:n`, và sửa `\__fastcalc_pw_parse_side:nnn` + `\clist_map_function:nN` (`src/fastcalc-store.sty`) để phân tích đúng biên khoảng và điểm nối của hàm từng khúc (`piecewise`).
- Chuẩn hóa khóa `theme` trong `\CalcDraw` (`drivers/fastcalc-tikz-driver.sty`) qua `\__fastcalc_std_norm_theme:nN` để nhận đúng các tên theme `kebab-case` (`cornell-pastel`, `sgk-vietnam`, `handwriting-sketch`, ...).
- Sửa `\CalcDefineTheme{<tên>}[<base>]{<keys>}` (`drivers/fastcalc-themes.code.tex`) để gọi `\fastcalc_define_theme_with_base:nnn` thực hiện kế thừa từ `<base>` (mặc định `sgk-vietnam`) và chuẩn hóa tên theme trong `\CalcTkzTabTheme` (`drivers/fastcalc-tkztab-driver.sty`).
- Định nghĩa `\__fastcalc_api_range:n` trong `src/fastcalc-api.sty` để khóa `range` hoạt động đúng trong `\CalcGetCurveIntersections` và các lệnh Wave 2/3.
- Sửa truyền cờ `\c_false_bool` cho `\__fastcalc_user_emit:nn` trong `\CalcGet{...}[into=...]` (`src/fastcalc-user.sty`).

### Removed
- Xóa toàn bộ alias tiền tố cũ (`\FastCalc*` và `\fastcalcTkzTab`) khỏi `src/`, `drivers/`, `api/`, `testfiles/`, `tests/`, và `qa/check_api.py`, chỉ giữ bộ 97 lệnh chuẩn `\Calc*` (`design-013`).

### Changed
- Chuẩn hóa chữ ký `expl3` cho 6 lệnh Nhóm 1 (`\CalcSet`, `\CalcSetup`, `\CalcSetParams`, `\CalcDeleteFunction`, `\CalcQuiet`, `\CalcLoud`) từ `\cs_new_protected:Npn` sang `\NewDocumentCommand` (`src/fastcalc-user.sty`).
- Chuẩn hóa toàn diện Mức 2 (`design-016`): chuyển 31 lệnh `\CalcGet*` và 10 lệnh `\CalcNew*` (`src/fastcalc-user.sty`) cùng `\CalcDrawCurves`/`Region`/`Riemann`/`SpecialPoints` (`drivers/fastcalc-tikz-driver.sty`) sang cú pháp đơn thức `{<id>}[<keys>]`; thay `\CalcDefineTheme { m o }` + `\peek_catcode` bằng `{ m O{sgk-vietnam} m }` (`drivers/fastcalc-themes.code.tex`); đồng bộ `testfiles/`, `tests/`, `examples/`, và `api/fastcalc-user-api.md`.
- Mở rộng tùy chọn `[all]` trong `src/fastcalc.sty` để nạp đầy đủ `fastcalc-tikz-driver`, `fastcalc-tkztab-driver`, `fastcalc-json-driver`, và `fastcalc-projection-driver`.
- Đồng bộ `api/fastcalc-user-api.md`, `api/fastcalc-developer-api.md`, và `api/README.md` về 97 lệnh chuẩn `\Calc*` (bỏ Mục 8.3 alias cũ).
- Chuẩn hóa cú pháp lệnh & khóa theo `design-016` (C3): thêm 10 khóa `kebab-case`, chuẩn hóa `\CalcNewFunction{<id>}[<keys>]`, `\CalcGet{...}[into=\macro]`, `\CalcPrint{...}[<opts>]`, đồng bộ `api/*.md`.
- Triển khai Chặng T4 (`design-015`): đồng bộ tài liệu API người dùng & phát triển cho cơ chế nạp L1, bộ 4+1 theme chuẩn, cầu nối `.cls` (`class-sync`) và bổ sung alias khóa `kebab-case` chuẩn hóa.
- Triển khai Chặng T3 (`design-015`): kích hoạt cầu nối `.cls` (`class-sync`) đọc động Layer 1 Semantic Tokens (`tcCanvas`..`tcGrid`, `\tcClassBWMode`, `\tcClassLineWidth`, `\tcClassLabelFont`) qua hook `begindocument` và tự động đồng bộ `\CalcTkzTabTheme` theo `\CalcTheme`.
- Triển khai Chặng T2 (`design-015`): thống nhất bộ 4+1 theme chuẩn (`sgk-vietnam`, `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, `class-sync`), chuẩn hóa `_` → `-`, nâng cấp `\<Pfx>Theme` (cục bộ) / `\<Pfx>Theme*` (toàn cục) và `\<Pfx>DefineTheme{<tên>}[<base>]{<keys>}`.
- Triển khai Chặng T1 (`design-015`): áp dụng cơ chế nạp driver Phương án L1 (mặc định `nodraw`, bật nhanh qua `[draw]`/`[table]`/`[all]`) kèm guard chống nạp trùng và cập nhật các `testfiles/`/`tests/`/`examples/` liên quan.
- Chuẩn hóa toàn bộ tài liệu người dùng (`api/fastcalc-user-api.md`) lấy tiền tố `\Calc*` làm chuẩn chính (Sections 1–7); gom toàn bộ alias tương thích `\FastCalc*` vào Mục 8.3 và bổ sung 5 alias TikZ `\CalcDrawCurves`, `\CalcDrawRegion`, `\CalcDrawRiemann`, `\CalcDrawSpecialPoints`, `\CalcDrawODE` trong `drivers/fastcalc-tikz-driver.sty` (tổng 149 lệnh công khai).
- Thực hiện Giai đoạn N3 (`design-013`): mở rộng `qa/check_api.py` kiểm tra tự động tiền tố chuẩn (`ALLOWED_PREFIXES`), quy ước `PascalCase` và chặn rò rỉ macro nội bộ/ngoài phạm vi.
- Thực hiện Giai đoạn N2 (`design-013`): bổ sung bộ alias chuẩn `\Calc*` toàn gói (`\CalcSetup`, `\CalcNew*`, `\CalcGet*`, `\CalcJson*`, `\CalcProjection*`), cầu nối `\CalcVal`/`\CalcPrint` (`\FastCalcVal`/`\FastCalcPrint`) và cập nhật `api/fastcalc-user-api.md`.
- Thực hiện Giai đoạn N1 (`design-013` Phương án A): thêm bộ alias `\Calc*` cho Theme/Vẽ/Viewport/`tkz-tab` (`\CalcTheme`, `\CalcDefineTheme`, `\CalcDraw*`, `\CalcViewport*`, `\CalcExportCoords`, `\CalcTkzTab*`), đánh dấu `[Deprecated]` cho `\fastcalcTkzTab` và cập nhật `api/fastcalc-user-api.md`.
- Mở rộng `qa/check_api.py` kiểm tra tự động khung `8` mục `User API`, `6` mục `Developer API`, `## Mục lục`, Mermaid DAG và neo nội bộ `#...` (Đợt C3).
- Chuẩn hóa `api/fastcalc-user-api.md` theo khung 8 mục Đợt C2 và viết lại `api/fastcalc-developer-api.md` theo khung 6 mục Dev chuẩn (tách bỏ phần User `## 7.`, bổ sung sơ đồ Mermaid DAG, kiến trúc `store`, hợp đồng L5/Driver và bảng Coverage/QA).
- Chuẩn hóa thư mục `api/` về đúng bộ khung 3 tệp thống nhất (`README.md`, `fastcalc-user-api.md`, `fastcalc-developer-api.md`) và cập nhật `qa/check_api.py`.
- Bổ sung `qa/check_api.py` và tích hợp kiểm tra độ phủ `api/` + liên kết tương đối vào `gate/check.py` (Đợt P2 theo `design-012`).
- Chuyển `api/api-003_*` thành `design/design-003_2026-11-18_de-xuat-mo-rong-api-fastcalc.md`, cập nhật liên kết ở `plans/plan-006_*` và `api/README.md` (Đợt P1 theo `design-012`).
- Chuẩn hóa bảng chỉ mục `api/README.md`, sửa liên kết chết trong `api/api-003_*` và bổ sung liên kết `api/README.md` trong `README.md` (Đợt P0 theo `design-012`).
- Chuẩn hóa cấu trúc thư mục theo kế hoạch `STANDARDIZATION-PLAN.md` (Giai đoạn 1: bổ sung tệp gốc bắt buộc).