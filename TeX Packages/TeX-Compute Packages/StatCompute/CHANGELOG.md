# Changelog — faststats

Định dạng theo [Keep a Changelog](https://keepachangelog.com/).

## [Unreleased]

## [1.1.0] - 2026-12-19

### Changed (review-010)

- `decimals` added to the transform keys; `precision` remains as an alias.
- `\StatSetup{backend=...}` takes `fp` or `exact`, default `fp`; `l3fp` remains as an alias of `fp`.


### Removed
- Removed `api/`, `manuals/` and `examples/`; the gate no longer checks them.

### Changed
- The `table` option is now on by default, as in the other packages (it loads nothing extra).
- Package dates are written `YYYY-MM-DD`.
- QA tooling is shared: `gate/check.py` and the `qa/` entry points call `../tools/`, with per-package settings in `qa/config.py`. The gate also checks date format, key naming and the `table` default.

### Fixed
- `build.lua` now unpacks and installs the runtime files in `drivers/`, which `src/` loads; a clean install no longer lacks them.

### Added
### Added
- Chuẩn hóa đối xứng Giai đoạn 1 (`AGENTS.md` §9): bổ sung bộ lệnh Nhóm 1 (`\StatVersion`, `\StatVersionDate`, `\StatRequireVersion`, `\StatSetup`, `\StatSetupPush`, `\StatSetupPop`, `\StatClearWorkspace`, `\StatScopeBegin`, `\StatScopeEnd`, môi trường `StatScope`), lệnh `\StatValStrict`, và `\StatThemeStyle`.
- Bổ sung kiểm thử hồi quy `testfiles/faststats-902-group1-and-valstrict.lvt`.
- Regression test suite standardized to `design-017` (`T-Full`): added `900`/`901` contract & `[nodraw]` guard tests and expanded `testfiles/*.lvt` to >=85% public command coverage across `pdftex`, `xetex`, and `luatex`.
- Thêm ví dụ thực tế chuẩn `design-014` (`examples/example-16_2026-12-02_thong-ke-chieu-cao-hoc-sinh-thpt/`) dùng khuôn mẫu `tc-example.sty` và bộ lệnh chuẩn `design-013` (pass `pdflatex`, `xelatex`, `lualatex`).

### Changed
- Chuẩn hóa cú pháp lệnh & khóa theo `design-016` (C3): thêm 25 khóa `kebab-case`, hỗ trợ `{id}[keys]` và `[into=\macro]` cho `\StatPrint`/`\StatGet`/`\StatPlot*`, đồng bộ `api/*.md`.
- Triển khai Chặng T4 (`design-015`): đồng bộ tài liệu API người dùng & phát triển cho cơ chế nạp L1, bộ 4+1 theme chuẩn, cầu nối `.cls` (`class-sync`) và bổ sung alias khóa `kebab-case` chuẩn hóa.
- Triển khai Chặng T3 (`design-015`): kích hoạt cầu nối `.cls` (`class-sync`) đọc động Layer 1 Semantic Tokens (`tcCanvas`..`tcGrid`, `\tcClassBWMode`, `\tcClassLineWidth`, `\tcClassLabelFont`) qua hook `begindocument`.
- Triển khai Chặng T2 (`design-015`): thống nhất bộ 4+1 theme chuẩn (`sgk-vietnam`, `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, `class-sync`), chuẩn hóa `_` → `-`, nâng cấp `\<Pfx>Theme` (cục bộ) / `\<Pfx>Theme*` (toàn cục) và `\<Pfx>DefineTheme{<tên>}[<base>]{<keys>}`.
- Triển khai Chặng T1 (`design-015`): áp dụng cơ chế nạp driver Phương án L1 (mặc định `nodraw`, bật nhanh qua `[draw]`/`[table]`/`[all]`) kèm guard chống nạp trùng và cập nhật các `testfiles/`/`tests/`/`examples/` liên quan.
- Thực hiện Giai đoạn N3 (`design-013`): mở rộng `qa/check_api.py` kiểm tra tự động tiền tố chuẩn (`ALLOWED_PREFIXES`), quy ước `PascalCase` và chặn rò rỉ macro nội bộ/ngoài phạm vi.
- Thực hiện Giai đoạn N2 (`design-013`): bổ sung mặt tiền truy xuất thống nhất `\StatVal`, `\StatPrint`, `\StatGet` (dot-notation `{id.metric}`) trong `src/faststats-m2-getters.code.tex` và cập nhật `api/faststats-user-api.md`.
- Thực hiện Giai đoạn N1 (`design-013` Phương án A): ẩn `\FastPlotInternalSyncTheme` thành `\__fastplots_sync_theme:nn`, thêm `\StatTheme`, `\StatDefineTheme`, `\StatDraw*`, đánh dấu `[Deprecated]` cho `\FastPlot*` và cập nhật `api/faststats-user-api.md`.
- Nâng cấp `api/faststats-developer-api.md` về khung 6 mục Dev chuẩn (thêm `## Mục lục`, sơ đồ Mermaid DAG, bảng Độ phủ/QA) và mở rộng `qa/check_api.py` (Đợt C3).
- Tái cấu trúc `api/faststats-user-api.md` từ mẫu `Module 1/2` sang khung chuẩn 8 mục Đợt C2 (`H1`, khối Metadata, `## Mục lục`, neo `#sec-1-overview`..`#sec-8-pitfalls`) và bổ sung MWE đầy đủ cho các nhóm `4.1`–`4.6`, `5.2`–`5.3`, `6.`.
- Chuẩn hóa thư mục `api/` về đúng bộ khung 3 tệp thống nhất (`README.md`, `faststats-user-api.md`, `faststats-developer-api.md`) và cập nhật `qa/check_api.py`.
- Chuyển 6 helper `\fp@draw@*` sang chuẩn `expl3` (`\__fastplots_draw_...`), nạp phẳng `drivers/fastplots.sty`, thêm alias `\StatPlot*` cho theme, bổ sung `qa/check_api.py` và tích hợp `gate/check.py` (Đợt P2 theo `design-012`).
- Chuẩn hóa `api/api-009_2026-11-18_faststats-complete-api-reference.md` theo khung 8 mục (bổ sung `\Stat...F`, `drivers/fastplots.sty`, sửa đường dẫn `src/`) và tinh giản `api/api-001..008` khỏi `api/` (Đợt P1 theo `design-012`).
- Sửa 35 liên kết chết trong `api/api-001..008`, chuẩn hóa `api/README.md` và cập nhật `README.md` (Đợt P0 theo `design-012`).
- Chuẩn hóa cấu trúc thư mục theo kế hoạch `plans/plan-001_2026-11-28_standardization-v1-phases-0-to-8.md` (Giai đoạn 1: bổ sung tệp gốc bắt buộc).