# Changelog — fastgraph

Định dạng theo [Keep a Changelog](https://keepachangelog.com/).

## [Unreleased]

## [2.1.0] - 2026-12-19

### Removed
- Removed `api/`, `manuals/` and `examples/`; the gate no longer checks them.

### Changed
- The modules in `src/` are now `fastgraph-*.code.tex`, loaded by `fastgraph.sty` with `\file_input:n`; dependencies are declared in `%% requires:` comments. A single module can no longer be loaded with `\usepackage`.
- QA tooling is shared: `gate/check.py` and the `qa/` entry points call `../tools/`, with per-package settings in `qa/config.py`. The gate also checks date format, key naming and the `table` default.

### Fixed
- `build.lua` now unpacks and installs the runtime files in `drivers/`, which `src/` loads; a clean install no longer lacks them.

### Added
- Chuẩn hóa đối xứng Nhóm 1 theo `AGENTS.md` Mục 9: bổ sung `\GraphVersion`, `\GraphVersionDate`, `\GraphRequireVersion`, `\GraphSetup`, `\GraphSetupPush`, `\GraphSetupPop`, `\GraphClearWorkspace`, `\GraphScopeBegin`, `\GraphScopeEnd`, môi trường `GraphScope`, `\GraphValStrict`, `\GraphThemeStyle`, chuẩn hóa `\GraphDefineTheme` sang `{ m O{sgk-vietnam} m }`, loại bỏ bộ lệnh cũ `\GraphTikzSet`, `\GraphTikzDefineStyle`, `\GraphDrawSet` để đối xứng hoàn toàn 3 lệnh Theme (`\GraphTheme`, `\GraphDefineTheme`, `\GraphThemeStyle`), và thêm kiểm thử `fastgraph-902-group1-and-valstrict.lvt`.
- Thêm ví dụ đầu tiên chuẩn `design-014` (`examples/example-01_2026-12-02_bai-2-vn-tst-2026-mang-san-bay-do-thi-bu/`) giải và kiểm chứng tự động Bài 2 Vietnam TST 2026 (pass `pdflatex`, `xelatex`, `lualatex`).
- Regression test suite standardized to `design-017` (`T-Full`): added `900`/`901` contract & `[nodraw]` guard tests and expanded `testfiles/*.lvt` to >=85% public command coverage across `pdftex`, `xetex`, and `luatex`.
- Thêm ví dụ thực tế chuẩn `design-014` (`examples/example-11_2026-12-02_mang-luoi-cap-quang-cay-khung-nho-nhat/`) dùng khuôn mẫu `tc-example.sty` và bộ lệnh chuẩn `design-013` (pass `pdflatex`, `xelatex`, `lualatex`).

### Changed
- Chuẩn hóa cú pháp lệnh theo `design-016` (C1): loại bỏ toàn bộ 32 lệnh argspec `g` sang `{ m O{} }` (`{id}[keys]`), chuyển `\GraphVal` sang `\NewExpandableDocumentCommand`, đồng bộ `api/*.md`.
- Triển khai Chặng T4 (`design-015`): đồng bộ tài liệu API người dùng & phát triển cho cơ chế nạp L1, bộ 4+1 theme chuẩn, cầu nối `.cls` (`class-sync`).
- Triển khai Chặng T3 (`design-015`): kích hoạt cầu nối `.cls` (`class-sync`) đọc động Layer 1 Semantic Tokens (`tcCanvas`..`tcGrid`, `\tcClassBWMode`, `\tcClassLineWidth`, `\tcClassLabelFont`) qua hook `begindocument`.
- Triển khai Chặng T2 (`design-015`): thống nhất bộ 4+1 theme chuẩn (`sgk-vietnam`, `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, `class-sync`), chuẩn hóa `_` → `-`, nâng cấp `\<Pfx>Theme` (cục bộ) / `\<Pfx>Theme*` (toàn cục) và `\<Pfx>DefineTheme{<tên>}[<base>]{<keys>}`.
- Triển khai Chặng T1 (`design-015`): áp dụng cơ chế nạp driver Phương án L1 (mặc định `nodraw`, bật nhanh qua `[draw]`/`[table]`/`[all]`) kèm guard chống nạp trùng và cập nhật các `testfiles/`/`tests/`/`examples/` liên quan.
- Thực hiện Giai đoạn N3 (`design-013`): mở rộng `qa/check_api.py` kiểm tra tự động tiền tố chuẩn (`ALLOWED_PREFIXES`), quy ước `PascalCase` và chặn rò rỉ macro nội bộ/ngoài phạm vi.
- Thực hiện Giai đoạn N1 (`design-013` Phương án A): thêm `\GraphTheme`, `\GraphDefineTheme`, `\GraphDrawSet`, `\GraphDraw*` và `\GraphExportCoords` trong `drivers/`, cập nhật `api/fastgraph-user-api.md`.
- Nâng cấp `api/fastgraph-developer-api.md` về khung 6 mục Dev chuẩn (thêm `## Mục lục`, sơ đồ Mermaid DAG, bảng Độ phủ/QA) và mở rộng `qa/check_api.py` (Đợt C3).
- Chuẩn hóa `api/fastgraph-user-api.md` theo khung 8 mục Đợt C1 (tiêu đề `H1`, khối Metadata, `## Mục lục`, neo `#sec-1-overview`..`#sec-8-pitfalls`).
- Chuẩn hóa thư mục `api/` về đúng bộ khung 3 tệp thống nhất (`README.md`, `fastgraph-user-api.md`, `fastgraph-developer-api.md`) và cập nhật `qa/check_api.py`.
- Bổ sung `qa/check_api.py` và tích hợp kiểm tra độ phủ `api/` + liên kết tương đối vào `gate/check.py` (Đợt P2 theo `design-012`).
- Chuẩn hóa `api/README.md`, bổ sung mục liên kết API và cập nhật đường dẫn `docs/` trong `README.md` (Đợt P0 theo `design-012`).
- Chuẩn hóa cấu trúc thư mục theo kế hoạch `plans/plan-001_2026-11-28_standardization-v1-phases-0-to-8.md` (Giai đoạn 1: bổ sung tệp gốc bắt buộc).