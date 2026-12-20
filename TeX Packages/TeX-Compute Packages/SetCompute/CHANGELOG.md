# Changelog — fastset

Định dạng theo [Keep a Changelog](https://keepachangelog.com/).

## [Unreleased]

## [3.1.0] - 2026-12-19

### Removed
- Removed `api/`, `manuals/` and `examples/`; the gate no longer checks them.

### Changed
- Package dates are written `YYYY-MM-DD`; `\SetVersionDate` returns that form.
- QA tooling is shared: `gate/check.py` and the `qa/` entry points call `../tools/`, with per-package settings in `qa/config.py`. The gate also checks date format, key naming and the `table` default.

### Fixed
- `tests/T-23-tikz-themes.tex` uses `\SetDefineTheme`; it still called the removed `\SetTikzThemeDefine`.
- `build.lua` now unpacks and installs the runtime files in `drivers/`, which `src/` loads; a clean install no longer lacks them.

### Added
### Added
- Chuẩn hóa đối xứng Giai đoạn 1 (`AGENTS.md` §9): bổ sung bộ lệnh Nhóm 1 (`\SetVersion`, `\SetVersionDate`, `\SetRequireVersion`, `\SetSetup`, `\SetSetupPush`, `\SetSetupPop`, `\SetClearWorkspace`, `\SetScopeBegin`, `\SetScopeEnd`, môi trường `SetScope`), lệnh `\SetValStrict`, và `\SetThemeStyle`; loại bỏ `\SetTikzThemeDefine`, `\SetTikzThemeUse`.
- Bổ sung kiểm thử hồi quy `testfiles/fastset-902-group1-and-valstrict.lvt`.
- Regression test suite standardized to `design-017` (`T-Full`): added `900`/`901` contract & `[nodraw]` guard tests and expanded `testfiles/*.lvt` to >=85% public command coverage across `pdftex`, `xetex`, and `luatex`.
- Thêm ví dụ thực tế chuẩn `design-014` (`examples/example-09_2026-12-02_khao-sat-cau-lac-bo-hoc-sinh-venn/`) dùng khuôn mẫu `tc-example.sty` và bộ lệnh chuẩn `design-013` (pass `pdflatex`, `xelatex`, `lualatex`).

### Changed
- Chuẩn hóa cú pháp lệnh theo `design-016` (C2): chuyển 37 lệnh `{ }` peek sang `{ m O{} }`, chuyển `\SetVal` sang `\NewExpandableDocumentCommand`, đồng bộ `api/*.md`.
- Triển khai Chặng T4 (`design-015`): đồng bộ tài liệu API người dùng & phát triển cho cơ chế nạp L1, bộ 4+1 theme chuẩn, cầu nối `.cls` (`class-sync`).
- Triển khai Chặng T3 (`design-015`): kích hoạt cầu nối `.cls` (`class-sync`) đọc động Layer 1 Semantic Tokens (`tcCanvas`..`tcGrid`, `\tcClassBWMode`, `\tcClassLineWidth`, `\tcClassLabelFont`) qua hook `begindocument`.
- Triển khai Chặng T2 (`design-015`): thống nhất bộ 4+1 theme chuẩn (`sgk-vietnam`, `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, `class-sync`), chuẩn hóa `_` → `-`, nâng cấp `\<Pfx>Theme` (cục bộ) / `\<Pfx>Theme*` (toàn cục) và `\<Pfx>DefineTheme{<tên>}[<base>]{<keys>}`.
- Triển khai Chặng T1 (`design-015`): áp dụng cơ chế nạp driver Phương án L1 (mặc định `nodraw`, bật nhanh qua `[draw]`/`[table]`/`[all]`) kèm guard chống nạp trùng và cập nhật các `testfiles/`/`tests/`/`examples/` liên quan.
- Thực hiện Giai đoạn N3 (`design-013`): mở rộng `qa/check_api.py` kiểm tra tự động tiền tố chuẩn (`ALLOWED_PREFIXES`), quy ước `PascalCase` và chặn rò rỉ macro nội bộ/ngoài phạm vi.
- Thực hiện Giai đoạn N1 (`design-013` Phương án A): chuyển `\mathbb`/`\varnothing` sang `\cs_new_protected:Npn`, thêm `\SetTheme`, `\SetDefineTheme`, `\SetDraw*`, `\LogicDrawKarnaugh` và `\SetExportCoords` trong `drivers/`, giữ nguyên `\Set*`/`\Logic*` và cập nhật `api/fastset-user-api.md`.
- Nâng cấp `api/fastset-developer-api.md` về khung 6 mục Dev chuẩn (thêm `## Mục lục`, sơ đồ Mermaid DAG, bảng Độ phủ/QA) và mở rộng `qa/check_api.py` (Đợt C3).
- Chuẩn hóa `api/fastset-user-api.md` theo khung 8 mục Đợt C1 và gộp phụ lục alias vào `### Phụ lục Mục 2` dưới `## 2.`.
- Chuẩn hóa thư mục `api/` về đúng bộ khung 3 tệp thống nhất (`README.md`, `fastset-user-api.md`, `fastset-developer-api.md`) và cập nhật `qa/check_api.py`.
- Thêm 9 alias tiền tố thống nhất `\SetLogic*`, cập nhật `api/fastset-api-reference.md`, bổ sung `qa/check_api.py` và tích hợp `gate/check.py` (Đợt P2 theo `design-012`).
- Sửa liên kết chết trong `api/fastset-api-reference.md`, chuẩn hóa `api/README.md` và cập nhật `README.md` (Đợt P0 theo `design-012`).
- Chuẩn hóa cấu trúc thư mục theo kế hoạch `plans/plan-001_2026-11-28_standardization-v1-phases-0-to-8.md` (Giai đoạn 1: bổ sung tệp gốc bắt buộc).