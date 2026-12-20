# Changelog — fastlinalg

Định dạng theo [Keep a Changelog](https://keepachangelog.com/).

## [Unreleased]

## [3.0.0-alpha.5] - 2026-12-19

### Changed (review-010)

- The drawing commands are now `\LPDrawRegion`, `\LPDrawSystem`, `\LPDrawStep`, `\LPDrawParamLine`, `\LPDrawObjective`, `\LPDrawLattice`, `\LPTestPoint` and `\LPExportCoords`. The `\LinAlg*` names remain as aliases.


### Removed
- Removed `api/`, `manuals/` and `examples/`; the gate no longer checks them.

### Changed
- The `table` option is now on by default, as in the other packages (it loads nothing extra).
- Package dates are written `YYYY-MM-DD`.
- QA tooling is shared: `gate/check.py` and the `qa/` entry points call `../tools/`, with per-package settings in `qa/config.py`. The gate also checks date format, key naming and the `table` default.

### Fixed
- `qa/` documents brought up to the current API: `\LinAlgDraw*`, `\LinAlgExportCoords` and `\LinAlgTestPoint` replace the removed `\LPTikz*` names, `\LPDefineTheme` replaces named styles, and `\LPGet` takes `{id}[into=]`. Picture defaults formerly set by `\LPTikzSet`/`\LPTikzCornellSetup` are set through a QA-only alias (`\QADefaults`). The documents also load the drawing driver with `[draw]` (the default is `nodraw`), and the runner's per-document time limit is 300 s: `phase2` alone takes over 60 s.
- `build.lua` now unpacks and installs the runtime files in `drivers/`, which `src/` loads; a clean install no longer lacks them.

### Added
- Chuẩn hóa đối xứng Nhóm 1 theo `AGENTS.md` Mục 9: bổ sung `\LPVersion`, `\LPVersionDate`, `\LPRequireVersion`, `\LPSetup`, `\LPSetupPush`, `\LPSetupPop`, `\LPClearWorkspace`, `\LPScopeBegin`, `\LPScopeEnd`, môi trường `LPScope`, `\LPValStrict`, `\LPThemeStyle`, chuẩn hóa `\LPDefineTheme` sang `{ m O{sgk-vietnam} m }`, loại bỏ 6 lệnh Theme/Style cũ & alias dư (`\LPTikzSet`, `\LPTikzDefineStyle`, `\LinAlgDrawSet`, `\LinAlgTikzDefineStyle`, `\LinAlgTheme`, `\LinAlgDefineTheme`) và cặp Cornell rời (`\LPTikzCornellSetup`, `\LinAlgCornellSetup`) để quy về đúng 3 lệnh Theme chuẩn (`\LPTheme`, `\LPDefineTheme`, `\LPThemeStyle`), và thêm kiểm thử `fastlinalg-902-group1-and-valstrict.lvt`.
- Thêm ví dụ đầu tiên chuẩn `design-014` (`examples/example-01_2026-12-02_toi-uu-tuyen-tinh-thpt-qg-2026/`) giải và vẽ miền nghiệm bài toán tối ưu tuyến tính chuẩn Phần III THPT QG 2026 (pass `pdflatex`, `xelatex`, `lualatex`).
- Regression test suite standardized to `design-017` (`T-Full`): added `900`/`901` contract & `[nodraw]` guard tests and expanded `testfiles/*.lvt` to >=85% public command coverage across `pdftex`, `xetex`, and `luatex`.
- Thêm ví dụ thực tế chuẩn `design-014` (`examples/example-18_2026-12-02_pha-tron-dinh-duong-he-phuong-trinh/`) dùng khuôn mẫu `tc-example.sty` và bộ lệnh chuẩn `design-013` (pass `pdflatex`, `xelatex`, `lualatex`).

### Changed
- Chuẩn hóa cú pháp lệnh theo `design-016` (C1): loại bỏ toàn bộ 21 lệnh argspec `g` sang `{ m O{} }` (bao gồm sửa `\LPPrint{m O{frac}}`), đồng bộ `api/*.md`.
- Triển khai Chặng T4 (`design-015`): đồng bộ tài liệu API người dùng & phát triển cho cơ chế nạp L1, bộ 4+1 theme chuẩn, cầu nối `.cls` (`class-sync`).
- Triển khai Chặng T3 (`design-015`): kích hoạt cầu nối `.cls` (`class-sync`) đọc động Layer 1 Semantic Tokens (`tcCanvas`..`tcGrid`, `\tcClassBWMode`, `\tcClassLineWidth`, `\tcClassLabelFont`) qua hook `begindocument`.
- Triển khai Chặng T2 (`design-015`): thống nhất bộ 4+1 theme chuẩn (`sgk-vietnam`, `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, `class-sync`), chuẩn hóa `_` → `-`, nâng cấp `\<Pfx>Theme` (cục bộ) / `\<Pfx>Theme*` (toàn cục) và `\<Pfx>DefineTheme{<tên>}[<base>]{<keys>}`.
- Triển khai Chặng T1 (`design-015`): áp dụng cơ chế nạp driver Phương án L1 (mặc định `nodraw`, bật nhanh qua `[draw]`/`[table]`/`[all]`) kèm guard chống nạp trùng và cập nhật các `testfiles/`/`tests/`/`examples/` liên quan.
- Thực hiện Giai đoạn N3 (`design-013`): mở rộng `qa/check_api.py` kiểm tra tự động tiền tố chuẩn (`ALLOWED_PREFIXES`), quy ước `PascalCase` và chặn rò rỉ macro nội bộ/ngoài phạm vi.
- Thực hiện Giai đoạn N2 (`design-013`): hoàn thiện bộ alias chuẩn `\LinAlg*` cho toàn bộ lệnh khởi tạo, giải, truy xuất (`\LinAlgVal`/`Print`/`Get`) và sư phạm (`drivers/lpcompute-pedagogy.code.tex`), cập nhật `api/fastlinalg-user-api.md`.
- Thực hiện Giai đoạn N1 (`design-013` Phương án A): thêm bộ alias `\LinAlgTheme`, `\LinAlgDefineTheme`, `\LinAlgDrawSet`, `\LinAlgDraw*` và `\LinAlgExportCoords` trong `drivers/lpcompute-tikz.code.tex`, cập nhật `api/fastlinalg-user-api.md`.
- Chuẩn hóa `api/fastlinalg-developer-api.md` về khung 6 mục Dev chuẩn (`H1`, Metadata, `## Mục lục`, neo `#dev-1..6`) và mở rộng `qa/check_api.py` (Đợt C3).
- Tái cấu trúc `api/fastlinalg-user-api.md` theo khung 8 mục Đợt C1, bổ sung mục `## 6.` còn thiếu và bảo toàn các neo `#...` cũ.
- Chuẩn hóa thư mục `api/` về đúng bộ khung 3 tệp thống nhất (`README.md`, `fastlinalg-user-api.md`, `fastlinalg-developer-api.md`) và cập nhật `qa/check_api.py`.
- Bổ sung `qa/check_api.py` và tích hợp kiểm tra độ phủ `api/` + liên kết tương đối vào `gate/check.py` (Đợt P2 theo `design-012`).
- Chuẩn hóa `api/api-002_lpcompute-user-reference.md` theo khung 8 mục `design-012`, bổ sung catalog 24 mã `l3msg` và chỉ dẫn `fastlinalg.sty`/`lpcompute.sty` (Đợt P1 theo `design-012`).
- Chuẩn hóa `api/README.md`, bổ sung mục liên kết API và cập nhật đường dẫn `docs/` trong `README.md` (Đợt P0 theo `design-012`).
- Chuẩn hóa cấu trúc thư mục theo kế hoạch `plans/plan-001_2026-11-28_standardization-v1-phases-0-to-8.md` (Giai đoạn 1: bổ sung tệp gốc bắt buộc).