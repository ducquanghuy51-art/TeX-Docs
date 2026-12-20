# Changelog — fastprob

Định dạng theo [Keep a Changelog](https://keepachangelog.com/).

## [Unreleased]

## [2.1.0] - 2026-12-19

### Removed
- Removed `api/`, `manuals/` and `examples/`; the gate no longer checks them.

### Fixed
- `build.lua` now unpacks and installs the runtime files in `drivers/`, which `src/` loads; a clean install no longer lacks them.
- `\ProbFormatShortAnswer{}[value=...]` no longer raises `dual-target-conflict`: an empty id now means "no id", so `value=` works as documented.
- Outdated tests updated to the current syntax: `sum=` of `\ProbRVTransform` takes an empty id and `into=` (`phase3`); `phase5-theme` loads `[draw]`, uses `\ProbDefineTheme{name}[base]{keys}` and no longer calls the removed `\ProbCornellPanel`.
- The LuaTeX big-integer branch now finds `fastprob-bigint.lua` after installation (it looked for `src/fastprob-bigint.lua`).

### Changed
- QA tooling is shared: `gate/check.py`, `qa/check_api.py` and `qa/lint_dag.py` call `../tools/`, with per-package settings in `qa/config.py`. The gate also checks date format, key naming and the `table` default.
- Internal names moved from `__fp_` (the prefix of the LaTeX kernel module l3fp) to `__fastprob_`. Public commands are unchanged; code that called internal `__fp_` names of this package must use the new prefix.

### Added
- Chuẩn hóa đối xứng Nhóm 1 theo `AGENTS.md` Mục 9: sửa `qa/lint_dag.py` nhận đủ 6 module `tikz-*`, bổ sung `\ProbVersion`, `\ProbVersionDate`, `\ProbRequireVersion`, `\ProbSetup`, `\ProbSetupPush`, `\ProbSetupPop`, `\ProbClearWorkspace`, `\ProbScopeBegin`, `\ProbScopeEnd`, môi trường `ProbScope`, `\ProbValStrict`, `\ProbThemeStyle`, chuẩn hóa `\ProbDefineTheme` sang `{ m O{sgk-vietnam} m }`, loại bỏ 3 lệnh Theme/Style cũ (`\ProbTikzSet`, `\ProbDrawSet`, `\ProbTikzDefineStyle`) và 4 lệnh Cornell rời (`\ProbCornellStyle`, `\ProbCornellPanel`, `\ProbCornellPad`, `\ProbCornellSplit`; chuyển tích hợp màu Cornell vào Theme `cornell-pastel`/`class-sync`), và thêm kiểm thử `fastprob-902-group1-and-valstrict.lvt`.
- Regression test suite standardized to `design-017` (`T-Full`): added `900`/`901` contract & `[nodraw]` guard tests and expanded `testfiles/*.lvt` to >=85% public command coverage across `pdftex`, `xetex`, and `luatex`.
- Thêm ví dụ thực tế chuẩn `design-014` (`examples/example-09_2026-12-02_kiem-dinh-chat-luong-lo-hang-sieu-boi/`) dùng khuôn mẫu `tc-example.sty` và bộ lệnh chuẩn `design-013` (pass `pdflatex`, `xelatex`, `lualatex`).

### Changed
- Chuẩn hóa cú pháp lệnh theo `design-016` (C1): loại bỏ toàn bộ 22 lệnh argspec `g` sang `{ m O{} }`, rút gọn `\ProbPrint`, đồng bộ `api/*.md`.
- Triển khai Chặng T4 (`design-015`): đồng bộ tài liệu API người dùng & phát triển cho cơ chế nạp L1, bộ 4+1 theme chuẩn, cầu nối `.cls` (`class-sync`).
- Triển khai Chặng T3 (`design-015`): kích hoạt cầu nối `.cls` (`class-sync`) đọc động Layer 1 Semantic Tokens (`tcCanvas`..`tcGrid`, `\tcClassBWMode`, `\tcClassLineWidth`, `\tcClassLabelFont`) qua hook `begindocument`.
- Triển khai Chặng T2 (`design-015`): thống nhất bộ 4+1 theme chuẩn (`sgk-vietnam`, `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, `class-sync`), chuẩn hóa `_` → `-`, nâng cấp `\<Pfx>Theme` (cục bộ) / `\<Pfx>Theme*` (toàn cục) và `\<Pfx>DefineTheme{<tên>}[<base>]{<keys>}`.
- Triển khai Chặng T1 (`design-015`): áp dụng cơ chế nạp driver Phương án L1 (mặc định `nodraw`, bật nhanh qua `[draw]`/`[table]`/`[all]`) kèm guard chống nạp trùng và cập nhật các `testfiles/`/`tests/`/`examples/` liên quan.
- Thực hiện Giai đoạn N3 (`design-013`): mở rộng `qa/check_api.py` kiểm tra tự động tiền tố chuẩn (`ALLOWED_PREFIXES`), quy ước `PascalCase` và chặn rò rỉ macro nội bộ/ngoài phạm vi.
- Thực hiện Giai đoạn N1 (`design-013` Phương án A): thêm `\ProbDrawSet`, `\ProbDraw*` và `\ProbExportCoords` trong `drivers/fastprob-tikz-driver.code.tex`, cập nhật `api/fastprob-user-api.md`.
- Nâng cấp `api/fastprob-developer-api.md` về khung 6 mục Dev chuẩn (thêm `## Mục lục`, sơ đồ Mermaid DAG, bảng Độ phủ/QA) và mở rộng `qa/check_api.py` (Đợt C3).
- Chuẩn hóa `api/fastprob-user-api.md` theo khung 8 mục Đợt C1, sửa cú pháp `into=`/`{bsA.posterior}` và bổ sung MWE đầy đủ cho nhóm `4.1`–`4.4`.
- Chuẩn hóa thư mục `api/` về đúng bộ khung 3 tệp thống nhất (`README.md`, `fastprob-user-api.md`, `fastprob-developer-api.md`) và cập nhật `qa/check_api.py`.
- Bổ sung `qa/check_api.py` và tích hợp kiểm tra độ phủ `api/` + liên kết tương đối vào `gate/check.py` (Đợt P2 theo `design-012`).
- Viết lại đầy đủ `api/fastprob-api-reference.md` theo khung 8 mục chuẩn (44/44 lệnh `src/` & `drivers/`), chuẩn hóa `api/README.md` và cập nhật `README.md` (Đợt P0 theo `design-012`).
- Chuẩn hóa cấu trúc thư mục theo kế hoạch `plans/plan-001_2026-11-28_standardization-v1-phases-0-to-8.md` (Giai đoạn 1: bổ sung tệp gốc bắt buộc).