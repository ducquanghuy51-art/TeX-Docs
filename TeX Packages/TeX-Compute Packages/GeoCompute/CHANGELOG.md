# Changelog

All visible changes to `fastgeo.sty` are listed here. Issue numbers (`DG-03 #n`) refer to
[`evaluation/evaluation_03_backend_strengths_weaknesses.md`](evaluation/evaluation_03_backend_strengths_weaknesses.md);
task numbers refer to [`evaluation/fix_evaluation_03_backend_strengths_weaknesses.md`](evaluation/fix_evaluation_03_backend_strengths_weaknesses.md).

The version is recorded once, in `src/VERSION` (now **2.4.0**, 2026/11/12); the assembler puts it in
`\ProvidesExplPackage`, and `\GeoVersion` / `\GeoVersionDate` print it in documents. Versions 1.0.0 (the old header)
and the 2.0 / 2.1 of the example names were never consistent; 2.2.0 is chosen because phases 2-5 changed defaults
(undefined results are `nan`, relative tolerances, lean triangles).

## [Unreleased]

## [2.5.0] - 2026-12-19

### Changed (review-010)

- `decimals` is the key for the number of decimals in `\GeoPrint`, `\GeoGet` and the legend; `precision` remains as an alias.


### Removed
- Removed `api/`, `manuals/` and `examples/`; the gate no longer checks them.

### Changed
- The `table` option is now on by default, as in the other packages (it loads nothing extra).
- Package dates are written `YYYY-MM-DD`; `\GeoVersionDate` returns that form.
- QA tooling is shared: `gate/check.py` and the `qa/` entry points call `../tools/`, with per-package settings in `qa/config.py`. The gate also checks date format, key naming and the `table` default.

### Fixed
- `build.lua` now unpacks and installs the runtime files in `drivers/`, which `src/` loads; a clean install no longer lacks them.

### Added
- Bổ sung đầy đủ 4+1 theme chuẩn `design-015` (`sgk-vietnam`, `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, `class-sync`) cùng cầu nối `.cls` (`tcCanvas..tcGrid`, hook `begindocument`) vào `drivers/geodraw-theme.code.tex` (đã lắp ráp `drivers/fastgeo-draw.sty`), và chuẩn hóa `\GeoDefineTheme` sang `{ m O{default} m }`.
- Thêm ví dụ đầu tiên chuẩn `design-014` (`examples/example-01_2026-12-02_bai-2-imo-2025-tiep-tuyen-duong-tron/`) mô phỏng và kiểm chứng Bài 2 IMO 2025 (pass `pdflatex`, `xelatex`, `lualatex`).

### Removed
- Xóa bỏ lệnh đã deprecated `\GeoActivatePrintStyles` khỏi `src/fastgeo-extra.code.tex` (đã lắp ráp lại `src/fastgeo.sty`), `testfiles/`, `tests/`, và `api/fastgeo-user-api.md` (dùng `\GeoTheme{exam}` thay thế).
- Xóa bỏ nhánh cú pháp vị trí đa ngoặc (`{M}{A}{B}`) của 8 lệnh dựng cốt lõi (`\GeoMidpoint`, `\GeoPointReflect`, `\GeoPerpendicularLineFromPoints`, `\GeoCircumcenterFromPoints`, `\GeoOrthocenter`, `\GeoAngleBisector`, `\GeoAngleBisectorEx`, `\GeoIncenterAndContacts`) trong `src/fastgeo-extra.code.tex`, chỉ giữ chuẩn key–value (`design-016`) và chuyển đổi toàn bộ `testfiles/`, `tests/`, `api/fastgeo-user-api.md`.
- Xóa alias cũ `\GeoExportTikZ` khỏi `src/fastgeo-export.code.tex` (đã lắp ráp lại `src/fastgeo.sty`), `drivers/`, `api/`, `testfiles/`, và `tests/`, chỉ giữ tên chuẩn `\GeoExportCoords` (`design-013`).

### Changed
- Regression test suite standardized to `design-017` (`T-Full`): added `900`/`901` contract & `[nodraw]` guard tests and expanded `testfiles/*.lvt` to >=85% public command coverage across `pdftex`, `xetex`, and `luatex`.
- Chuẩn hóa cú pháp lệnh & khóa theo `design-016` (C3): thêm 23 khóa `kebab-case`, loại bỏ `g` ở `\GeoDefineTheme{m o m}`, hỗ trợ `{id}[keys]` cho `\GeoGet`/`\GeoPrint`/`\GeoDraw`, đồng bộ `api/*.md`.
- Triển khai Chặng T4 (`design-015`): đồng bộ tài liệu API người dùng & phát triển cho cơ chế nạp L1, bộ 4+1 theme chuẩn, cầu nối `.cls` (`class-sync`).
- Triển khai Chặng T3 (`design-015`): kích hoạt cầu nối `.cls` (`class-sync`) đọc động Layer 1 Semantic Tokens (`tcCanvas`..`tcGrid`, `\tcClassBWMode`, `\tcClassLineWidth`, `\tcClassLabelFont`) qua hook `begindocument`.
- Triển khai Chặng T2 (`design-015`): thống nhất bộ 4+1 theme chuẩn (`sgk-vietnam`, `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, `class-sync`), chuẩn hóa `_` → `-`, nâng cấp `\<Pfx>Theme` (cục bộ) / `\<Pfx>Theme*` (toàn cục) và `\<Pfx>DefineTheme{<tên>}[<base>]{<keys>}`.
- Triển khai Chặng T1 (`design-015`): áp dụng cơ chế nạp driver Phương án L1 (mặc định `nodraw`, bật nhanh qua `[draw]`/`[table]`/`[all]`) kèm guard chống nạp trùng và cập nhật các `testfiles/`/`tests/`/`examples/` liên quan.
- Thực hiện Giai đoạn N3 (`design-013`): mở rộng `qa/check_api.py` kiểm tra tự động tiền tố chuẩn (`ALLOWED_PREFIXES`), quy ước `PascalCase` và chặn rò rỉ macro nội bộ/ngoài phạm vi.
- Thực hiện Giai đoạn N1 (`design-013` Phương án A): bổ sung alias `\GeoExportCoords` cho `\GeoExportTikZ` trong `src/fastgeo-export.code.tex`, lắp ráp lại `src/fastgeo.sty` và cập nhật `api/fastgeo-user-api.md`.
- Quy `api/fastgeo-user-api.md` từ 16 `H2` về 8 mục chuẩn (giữ nguyên toàn bộ bảng/MWE/neo cũ và `#keys-fastgeo-xf`), chuẩn hóa `api/fastgeo-developer-api.md` về 6 mục Dev và mở rộng `qa/check_api.py` (Đợt C3).
- Chuẩn hóa thư mục `api/` về đúng bộ khung 3 tệp thống nhất (`README.md`, `fastgeo-user-api.md`, `fastgeo-developer-api.md`) và cập nhật `qa/check_api.py`.
- Bổ sung `qa/check_api.py` và tích hợp kiểm tra độ phủ `api/` + liên kết tương đối vào `gate/check.py` (Đợt P2 theo `design-012`).
- Bổ sung 9 lệnh còn thiếu (`\GeoDistanceVal` và 8 lệnh `fastgeo-draw.sty`) vào `api/api-002_fastgeo-user-reference.md` (156/156) và phân tầng SSOT trong `api/README.md` (Đợt P1 theo `design-012`).
- Chuẩn hóa bảng chỉ mục `api/README.md` liệt kê đầy đủ 9 tài liệu tham chiếu và bổ sung liên kết `api/` trong `README.md` (Đợt P0 theo `design-012`).

## 2.4.0 (2026-11-12)

Style packages for figures, under the plan `plans/01_2026-11-12_0815_ke-hoach-frontend-styles.md` (phases 0-6; reports in `plans/`). `fastgeo.sty` is the **backend**; the new `fastgeo-draw.sty`
is a neutral drawing layer with themes; style packages (a book style, an exam style) are front ends. **A document that does not choose a theme looks exactly as before** (`UPGRADING.md`).
The way back for the drawing commands is `\GeoSetup{themes=false}`.

### Added
- Thêm ví dụ thực tế chuẩn `design-014` (`examples/example-46_2026-12-02_quy-hoach-tram-phat-song-tam-giac/`) dùng khuôn mẫu `tc-example.sty` và bộ lệnh chuẩn `design-013` (pass `pdflatex`, `xelatex`, `lualatex`).

- Phase 5 (plan `plans/01_..._ke-hoach-frontend-styles.md`): `examples/themes/` with two style packages (`fastgeo-theme-book.sty`, `fastgeo-theme-exam.sty`), a commented template (`TEMPLATE-theme.sty`) and the example `demo_two_styles.tex`
  (USAMO 2025 problem 4, one figure source, two themes). `qa/golden.py` copies the `.sty` files of an example and the files it reads from another example. Tests: `tests/draw/d06_two_themes.tex` (three packages, 0 warnings),
  `qa/test_theme_packages.py` (exam has only greys, load order, name collision, lint), golden of `demo_two_styles`.
- Phase 4 (plan `plans/01_..._ke-hoach-frontend-styles.md`): with `fastgeo-draw.sty` loaded, `\GeoDrawLine`, `\GeoMarkRightAngle` (style and fill), `\GeoMarkAngle`, `\GeoMarkEqualSegments`, `\GeoAutoLabel` (node style and leader),
  `\GeoLocusPlot` take their default style from the current theme (`\__fastgeo_style:nn`: the theme's, else the value written in the code), and `\GeoActivateLayers` / `\GeoActivatePrintStyles` leave the `geo point`, `geo primary`...
  styles to the theme. New key `\GeoSetup{themes=false}` (set by `compat=2.1` and `2.2`; saved by `\GeoSetupPush/Pop`) ignores themes. No change without a chosen theme: `qa/test_legacy_defaults.py` (the page of
  `tests/draw/d05_legacy_defaults.tex` against the SVG recorded before the change; one element at a time; themes off; the call wins).
- `fastgeo-draw.sty` 0.2.0, themes (plan `plans/01_..._ke-hoach-frontend-styles.md`, phase 3): `\GeoDefineTheme{name}{element=options, ..., inherits=parent}`, `\GeoTheme{name}`, `geofigure[theme=name]`, `\GeoThemeStyle{element}`; 20 elements; three tiers
  (the theme, its parent, theme `default`, which holds the values that `fastgeo.sty` writes in its own code); a name that exists, an unknown theme and an unknown element are one warning each; the TikZ styles `/geo/<theme>/<element>` exist; the older
  `geo primary`... styles follow the current theme. `fastgeo.sty`: the second, identical definition of `geo point` in `\GeoActivatePrintStyles` is removed (no change of behaviour). Tests: `qa/test_theme.py` (13 cases, 9 default
  values compared with `src/`), `tests/draw/d02_theme_define`, `qa/lint_styles.py` (a style is defined once).
- `fastgeo-draw.sty` 0.1.0 (plan `plans/01_..._ke-hoach-frontend-styles.md`, phase 2; a separate package, written by hand, uses only the public API): environment `geofigure` (a `tikzpicture` with its own object scope and
  its own `\GeoSetup` values), and the commands `\GeoDrawPoint`, `\GeoDrawSegment`, `\GeoDrawStraight` (a line *object*, which `\GeoDrawLine{L}` cannot draw), `\GeoDrawCircle`, `\GeoDrawArc`, `\GeoDrawPolygon`,
  `\GeoDrawLabel`; an object that is missing, undefined (nan) or of the wrong kind is one warning and is skipped, never an error. New in the backend: `\GeoSetupPush` / `\GeoSetupPop` (save and restore the
  `\GeoSetup` values, which are global even inside a TeX group). Tests: `qa/test_draw.py` (26 cases, path count through SVG), `tests/draw/d00*`, `d01_geofigure`, `c20_setup_push`. `docs/fastgeo-draw-reference.md`.
  `build.lua` ships both files. `qa/qa.py` counts `Package fastgeo-draw Warning` too.
- Backend for style packages (plan `plans/01_..._ke-hoach-frontend-styles.md`, phase 1): `\GeoIfDefined{id}{then}{else}` / `\GeoIfDefined{id.attr}{then}{else}` (the object exists and its numbers are
  finite; never warns; the test to make before writing a number into a `\draw`, where `nan` is a hard error) and `\GeoRequireVersion{2.3}` (one error when the loaded fastgeo is older). The
  contract between the backend and a style package is in `docs/api-conventions.md` ("Backend API": nine rules and the table of stable attributes of fourteen kinds of object), with the tests
  `qa/test_backend_api.py` (reads the table; 94 attributes), `tests/correctness/c18_ifdefined.tex`, `c19_require_version.tex` and the boundary lint `qa/lint_frontend.py` (a front end may not use
  `__fastgeo...`; `--self-test` checks the lint). No change of behaviour of any existing command.
- Phase 6 (plan `plans/01_..._ke-hoach-frontend-styles.md`): `qa/matrix_draw.py` (load matrix of `fastgeo-draw`: 6 document classes, 6 companion-package setups, the six loading orders of
  `fastgeo`/`fastgeo-draw`/`tikz`, the theme packages in both orders, `preamble-commands=true` before and after: 75 cells), `qa/test_preamble_vmo.py` (the two VMO examples that define wrapper commands
  themselves, with `preamble-commands=true` after and before their definitions), `qa/perf_draw.py` (cost of 100 figures), the `l3build` test `fastgeo-draw-001-theme`, `docs/compatibility.md` (what was
  tested for `fastgeo-draw`), Part V of the manual ("Writing a Style Package for fastgeo", `style-package.tex`), `l3build ctan` ships `fastgeo.sty` and `fastgeo-draw.sty`. `fastgeo-draw.sty` asks for
  `\GeoRequireVersion{2.4}`.

## 2.3.0 (2026-11-11)

Changes made after 2.2.0 under the plan `evaluation/example_evaluation/fix_example_evaluation_03.md` (phases 1-7; reports `phase_ex03_N_report.md`).
Read [`UPGRADING.md`](UPGRADING.md); the way back is `\GeoSetup{compat=2.2}` (or `2.1`).

### Fixed

- `\GeoAssertCollinear`, `\GeoAssertConcyclic`, `\GeoAssertConcurrent` examined only the first 3, 4 and 3 objects of the list and printed
  PASS whatever the others were; `\GeoAssertOrthogonal` and `\GeoAssertTangent` ignored a third object; too few objects gave PASS
  (EVAL-EXAMPLE-03 N1, N2, B2). Now every object is tested (largest error), and a wrong count gives one warning and FAIL.
  `\GeoSetup{compat=2.2}` / `assert-legacy=true` restores the old reading (with a warning). `compat` takes `2.1|2.2|2.3`.
### Added

- Key-value forms of the eight core construction commands (group 3 of `COMMANDS.md`; `\GeoMidpoint` had one already):
  `\GeoPointReflect{id=, point=, across=}`, `\GeoPerpendicularLineFromPoints{id=, through=, perpendicular-to={A,B}}`,
  `\GeoCircumcenterFromPoints{id=, of={A,B,C}, radius=}`, `\GeoOrthocenter{id=, of={A,B,C}}`,
  `\GeoAngleBisector{id=, vertex=, between={B,C}, foot=}`, `\GeoAngleBisectorEx{...}` (same keys),
  `\GeoIncenterAndContacts{id=, of={A,B,C}, contacts={Ta,Tb,Tc}, radius=}` (without `contacts` the touch points are `<id>_a`, `<id>_b`, `<id>_c`).
  The first argument containing an `=` selects the keys; the positional forms are unchanged. A missing key or a wrong number of items is
  one warning and an undefined (`nan`) result. Test `tests/correctness/c08_core_keyvalue.tex` compares both forms with an independent computation.
  Groups 4 and 5 of `COMMANDS.md` (famous lines/points, transformations) were already all key-value commands; their rows showed `{...}` and now show the real syntax.
  `COMMANDS.md` claimed that `\GeoTranslation`, `\GeoHomothety` and `\GeoInversion` transform lines and circles, which they did not (before this change `\GeoInversion{line=...}` was `nan`); now it is true:
- Section 13 of `COMMANDS.md` ("added in 2.3") is now a map that points to the section of each addition (sections 3-12 were brought up to date one by one); the header says 122 commands.
  `\GeoLine{through={A,A}}` and `\GeoLine{perp-bisector={A,A}}` (coinciding points) warned that the line is undefined but stored `0x + 0y + 0 = 0`; now the line is undefined (`nan`),
  like the other undefined results (`legacy-zero=true` keeps the zeros). `\GeoSolve{id=...}` on a solver with several results (`tangent-points`, `parallel-tangents`, `line-conic-intersect`) is a warning
  that says to use `points-out=` / `lines-out=` (it silently did nothing). Test `tests/correctness/c17_new_in_23.tex`.
- Group 12 of `COMMANDS.md` (`GeoCode`, `\GeoCodeRule`, `\GeoVerbatimSetup`): no code change. The table did not say that `\GeoVerbatimSetup` sets the fancyvrb defaults (line numbers
  included) for **all** later verbatim environments, nor that `GeoCode` needs fancyvrb loaded before `\begin{document}` (without it: "Environment GeoCode undefined"; a plain-verbatim fallback is
  impossible because LaTeX's scanner stops only at `\end{verbatim}`). Now stated. Test `tests/correctness/c16_code_display.tex`.
- The drawing helpers skip what is not defined (group 11 of `COMMANDS.md`). `\GeoDrawLine`, `\GeoMarkRightAngle`, `\GeoMarkAngle`, `\GeoMarkEqualSegments` with a wrong number of points did nothing
  without a word, and with a missing object drew at (0,0) (one warning); with an undefined coordinate (nan) TikZ stopped. `\GeoAutoLabel` and `\GeoAutoClip` stopped TeX with
  "Invalid operation fp_to_decimal(nan)" (or labelled a missing point "QmAissing") when a point was undefined. Now each case is one warning and the point or mark is skipped
  (the other pairs of `\GeoMarkEqualSegments` and the other points of `\GeoAutoLabel` / `\GeoAutoClip` are still processed). The table showed `{A}{B}{C}` for the marks (they take a list `{A,B,C}`)
  and `{<argument 2>}` placeholders in the API reference: both corrected. Test `tests/correctness/c15_draw_guards.tex`.
- `\GeoSweep`, `\GeoOptimize`, `\GeoLocusPlot` start every call from their defaults. Before, a key left out kept the value of the previous call (`\GeoSweep{var=\t, to=2}` after
  `\GeoSweep{var=\t, from=1, to=3}` ran from 1, not from 0; the same for `var`, `from`, `to`, `target` of `\GeoOptimize` and `var`, `from`, `to`, `point` of `\GeoLocusPlot`).
  A missing `to` is a warning and one value; a missing `target` of `\GeoOptimize` is a warning. `steps=n` (n intervals) and `step=h` (their size) are now understood by all three
  (`\GeoSweep` had only `step`, `\GeoOptimize` only `steps`). Group 10 of `COMMANDS.md` showed `{...}{...}` and now shows the real syntax. Test `tests/correctness/c14_sweep_optimize.tex`.
- `\GeoIfCollinear`, `\GeoIfConcyclic`, `\GeoIfConcurrent`, `\GeoIfParallel`, `\GeoIfPerpendicular`, `\GeoIfTangent` examine every object of the list and check how many they get,
  as the `\GeoAssert...` commands do since the first 2.3 changes. Before, `\GeoIfCollinear{A,B,C,D}` looked at A, B, C only (a wrong D still gave "true"), `\GeoIfConcyclic{P,Q,R,S,T}`
  at the first four, `\GeoIfConcurrent` at the first three, and `\GeoIfCollinear{A,B}` gave "true". Now each further object is tested with the first ones; a wrong count is one warning and
  the else branch. `\GeoSetup{compat=2.2}` / `assert-legacy=true` restores the old reading (with a warning). `\GeoIfInside{P,A,B,C}{..}{..}` (list form, like `\GeoAssertInside`) is accepted
  besides `{P}{A,B,C}`. Group 9 of `COMMANDS.md` showed the stale form `\GeoIfCollinear{A}{B}{C}{then}{else}`, which has not worked for a long time (the stray groups are typeset): corrected.
  Test `tests/correctness/c13_predicates_all.tex`.
- Group 8 of `COMMANDS.md` (measuring): `\GeoDistance`, `\GeoAngle`, `\GeoPolygonArea` and `\GeoPolygonSignedArea` already took keys and positional arguments and gave the same number either way;
  the table showed one form each and left out `\GeoCalc`, `\GeoValP`, `\GeoValCheck`, `\GeoValStrict`. Now it lists every form and these four. No code change.
  New test `tests/correctness/c12_measure_forms.tex` (all forms; plane, skew lines and directed angles in 3D, expected numbers computed in `qa/cases_correctness.py`).
- `\GeoSolve{..., id=<name>}` names the main result of **every** `type` (a number, a point, a line or a circle). Before, `id=` was a synonym of `point-out`,
  so for `distance`, `triangle-area`, `simson-line`, `polar-line`, `circle-tangent-ppl` and the other solvers whose result is not a point it silently did nothing
  (the object stayed undefined, `nan`); only `result=` worked. An explicit `point-out=`/`line-out=`/`circle-out=`/`out=` still wins over `id=`, and solvers with several results
  give `id=` to the first (the point). Group 7 of `COMMANDS.md` now lists all 62 `type`s with their keys (it listed 6). Test `tests/correctness/c11_solve_id.tex`.
- Group 6 of `COMMANDS.md` (radical axis, common tangents, power): all five commands already took keys, and `\GeoRadicalAxis`, `\GeoRadicalCenter`, `\GeoBitangents`
  also have positional forms; the table now shows the real syntax and `id=` as the output key (`out=`, `result=` keep working). New test `tests/correctness/c10_power_axis.tex`
  (every way of writing each command, common tangents checked by their distance from the centres).
  Fixed: `\GeoRadicalAxis` of two concentric circles warned but stored the line `0x + 0y + c = 0`; it is now an undefined line (`nan`), as the manual already said.
- The transformations of group 5 move lines and circles of the plane as well as points: `\GeoTranslation`, `\GeoHomothety`, `\GeoPointReflection`,
  `\GeoGlideReflection` with `line=<L>`, `circle=<K>` or `object=<id>` (and `id=` for the image); the image of a line passes through the images of two of its
  points, a circle keeps its radius (times `|ratio|` for a homothety). `\GeoInversion{id=, line=|object=, circle=K}`: a line not through the centre becomes a
  circle through it, a line through the centre is its own image, a circle through the centre becomes a line, any other circle a circle. New commands
  `\GeoRotation{id=, point|line|circle=, center=, angle=}` (before: `\GeoPoint{type=rotation}`, points only) and `\GeoReflection` (= `\GeoPointReflection`).
  Points are moved exactly as before. Objects of space give a warning and no image. Source: `src/fastgeo-transform.code.tex`; test `tests/correctness/c09_transformations.tex`
  (expected numbers computed independently in `qa/cases_correctness.py`).
  `COMMANDS.md` had the angle bisector's vertex and optional argument wrong (the vertex is the first point; the optional argument is the foot on `BC`, not a vector): corrected.
- Eight assertions, same options as the others (`tol=`, `status-out=`, `error-out=`, `print=`): `\GeoAssertParallel`, `\GeoAssertMidpoint`,
  `\GeoAssertEqualDistances` (pairs), `\GeoAssertBisector`, `\GeoAssertSupplementary`, `\GeoAssertPower`, `\GeoAssertEqualPower`,
  `\GeoAssertBetween` (EVAL-EXAMPLE-03 B6-B9, B11-B13). Every error is relative; a wrong count of objects is FAIL with a warning.
  Not added: a check that two broken lines have equal perimeters (B10), see the phase report.

- `\GeoSolve{type=reflect, line=L, across=M, line-out=L'}` reflects a line in a line; before, `line=` was ignored by `reflect` and the result was `nan`.

- The 18 IMO examples (2009-2026) compute their derived points with the package instead of typed coordinates (EVAL-EXAMPLE-03, phase 6 of the plan):
  each has `imo_YYYY_construction.tex`, `imo_YYYY_verify.tex` (assertions) and `imo_YYYY_figure.tex`, input by the document and printed verbatim in its
  source-code section. Tests: `qa/imo_oracle.py` (independent Python construction), `qa/cases_imo.py` (777 checks), `qa/imo_prose_check.py` (101 typed
  numbers of the text checked against the oracle; part of `qa.py run`). The documents are in the golden record.

- `\GeoAutoClip[fit-width=, fit-height=]` sets the unit of the picture so that the clipped box has that size (EVAL-EXAMPLE-03 D4);
  `[outlier-factor=f, outlier-arrows=true, outlier-style=]` leaves points farther than f times the median distance out of the box and points an arrow at them.
  Without the new keys nothing changes (tests `d35`, `d48_autoclip_fit`). Guide to print styles and layers (D3): manual Part IV, group "Figure layout",
  mini example 16.

- `\GeoSetup{snap-zero=true}` (default; `compat=2.2` gives false): a coordinate of a line-circle or circle-circle intersection below 1e-13 of the size of the figure is 0
  (EVAL-EXAMPLE-03 N8). `\GeoSetup{preamble-commands=true}` defines the eight construction wrappers in the preamble (C1); without it they are defined at
  `\begin{document}` only if the document has not defined them, as before. Tests `d46a_preamble_own`, `d46b_preamble_commands`, `d47_snap_zero`.

- New constructions (EVAL-EXAMPLE-03 A10, A13-A16, N3-N6, E2), all relative to the size of the figure, `nan` plus one warning when undefined:
  `\GeoSolve` types `tangent-points`, `arc-midpoint`, `segment-segment-intersect`, `segment-circle-intersect` (key `domain=segment|ray|line`),
  `parallel-tangents`, `isogonal-line`, `angle-copy`, `line-bisector`; `\GeoPoint` types `parallelogram`, `tangent-contact`;
  `\GeoIfInside`, `\GeoAssertInside`. Not added: tangents via `\GeoLine{tangents-from=}` (use `lines-out=` of `tangent-points`), a `domain` key on
  `line-line-intersect` (use `segment-segment-intersect`), the remaining utilities of A17 (see the phase report).

- Tests: `degenerate/d40_assert_arity` (every position of a wrong object, wrong counts), `d41_assert_compat`.

## 2.2.0 (2026-11-10, release candidate)

First release after the improvement plan of `evaluation/fix_evaluation_03_backend_strengths_weaknesses.md` (phases 0-10; the
sections below are the phases, newest first). Read [`UPGRADING.md`](UPGRADING.md) before upgrading; the one-line way back is
`\GeoSetup{compat=2.1}`.

## Phase 10 (release and quality assurance)

### Added

- `\GeoSetup{compat=2.1|2.2}`: `2.1` = `legacy-zero=true`, `triangle-objects=all`, `surd-search=false` (the behaviour that can be
  restored of the earlier releases); `2.2` = the defaults.
- `UPGRADING.md` (every visible change with its way back), `README.md`, `docs/compatibility.md`, `docs/acceptance.md`.
- `qa/matrix.py`: engine x document class x companion package matrix (51 cells, all pass); `qa/release_diff.py`: comparison with the
  output of the original package (52 of 55 documents identical in text and pixels, 3 differ on purpose); `qa/acceptance.py`: the 36
  numbered findings of the evaluation against the tests (33 fixed, 3 documented, 0 failing).
- `l3build ctan` builds `build/distrib/ctan/fastgeo-ctan.zip` (package, manual with its generated part, README, CHANGELOG, UPGRADING).

### Fixed

- **The Fermat points were wrong** (`<T>_fermat`, `<T>_fermat1`, `<T>_torricelli`, `<T>_fermat2`; found in phase 5): the weights used
  `S_A + sqrt(3) S` instead of `sqrt(3) S_A + S`. They now agree with the construction by equilateral triangles to 1e-15 (also for an angle
  above 120 degrees), and with the minimum of the sum of distances. Documents that used these centres change.
- **The perimeter of an ellipse is exact** (arithmetic-geometric mean; Ramanujan's approximation was off by 2e-11 for a:b = 5:3, 1.2e-5 for 10:1,
  2.4e-4 for 100:1). The suite has no registered known failure left.
- `test_random_generators.tex` Test 8 (loop variable typed `##1` at top level) read objects that never existed and passed only because missing
  objects read as 0; fixed.

## Phase 9 (documentation and coverage)

### Added

- **Part IV of the manual**: the 88 commands that were not documented (all 110 now are), with syntax, mathematical
  convention, output fields and known limits, and a "Limits and cautions" section. It is generated
  (`python tools/make_reference.py --write` -> `reference-commands.tex`) from `tools/reference_data.py` and the mini
  examples.
- **`examples/mini/`**: 14 small examples (at most 30 lines each), one per group of commands. Their expected values are written
  in `% expect:` comments by `qa/mini_oracle.py` from independent formulas; `qa.py run` compiles and checks them (170 checks).
- `tools/coverage.py` (`docs/coverage.md`): which command is in the manual, tested, used in an example; `qa.py run`
  fails if a command is missing from the manual or untested.
- QA case `manual/fastgeo-manual` (slow: `qa.py run --slow -k manual/ --engine xelatex`); the manual now compiles with
  0 errors and 0 warnings (it had 80 errors). It needs xelatex or lualatex (pdflatex fails on the Vietnamese listings, as before).
- `examples/README.md`: how to compile the examples in place (`TEXINPUTS`).

### Fixed

- **`\GeoVal{R\i.x}` was `nan` since phase 2** when the object name contains a macro (loops); fixed in `\GeoVal`, `\GeoValP`, `\GeoNum`.
- `\GeoAutoClip` looped forever without a focus list and ignored `[padding=...]`.
- `\GeoTangentLength` from a point inside the circle (was 0), the pole of a line through the centre (was `inf`) and the similitude
  centre of a pure translation (was the origin) are now `nan` with a warning.
- The Feuerbach example drew its medial and orthic triangles at the origin (`T_med_A` and `T_ort_A` do not exist; the names are
  `T_midA`, `T_footA`); fixed, golden re-recorded.
- The 19 examples loaded `\usepackage{../../fastgeo}`; they now say `\usepackage{fastgeo}`.

## Phase 8 (algebraic forms)

### Added

- **`format=surd` recognises `(a + b sqrt(n)) / d`** (task 8.1; DG-03 #29): `\frac{1+\sqrt{5}}{2}`, `3-\sqrt{2}`,
  `\frac{2-\sqrt{2}}{2}`, `3+2\sqrt{2}`, `\frac{2-\sqrt{3}}{2}`, and **`sqrt(m) +- sqrt(k)`** (`\sqrt{3}+\sqrt{2}`), with
  `d <= 12`, `n` in 23 squarefree values up to 41 and `|b| sqrt(n) <= 20`. Method: the fractional part of `d x` is
  looked up by binary search in a generated table of the 238 values `{b sqrt(n)}`; every hit is rebuilt from
  `(a, b, n, d)` and kept only if it agrees with `x` to 5e-12 (relative). Sweep of 400 random forms and 47 nested forms:
  all recognised (before: none); `pi`, `0.1234567`, `e`, `2^(1/3)` stay decimals.
- `\GeoSetup{surd-search=false}` switches the search off (default true). Cost of the search: about 15 ms for each
  value that is not recognised, none for values recognised earlier.
- `tools/gen_surd_table.py` (generates and checks the table), `qa/surd_sweep.py` (recall / false positives).

### Fixed

- **`format=frac` no longer prints an approximation as an exact fraction** (task 8.2; DG-03 #30): the tolerance is 1e-12
  (relative) instead of 1e-8, so `2 sqrt(3)` is `3.4641` (it was `\frac{18817}{5432}`) and `(2-sqrt(2))/2` is `0.2929`
  (it was `\frac{2378}{8119}`).

### Known

- `format=surd` keeps the 1e-8 tolerance for plain fractions and for `c sqrt(n)/d` (tightening it changed the
  output of `vmo_2021_geometry`, which types 8-digit values for fractions); about one random 12-digit decimal in 400 is
  therefore printed as a wrong fraction.
- One golden document changed: `descartes_soddy_circles` now prints exact radii `(10+8\sqrt{2})/7`-type forms
  (previously decimals `3.0448`, `0.1877`); re-recorded.

## Phase 7 (API ergonomics)

Conventions are collected in [`docs/api-conventions.md`](docs/api-conventions.md).

### Added

- **`\GeoValP{id.attr}`** (task 7.1; DG-03 #14, #32): the value of `\GeoVal` in parentheses, so that
  `\GeoValP{P.x}^2` is the square also when `P.x` is negative. `\GeoVal` is unchanged.
- **`\GeoMidpoint` takes keys** (task 7.3; DG-03 #8): `\GeoMidpoint{id=M, points={A,B}}` and
  `\GeoMidpoint[points={A,B}]{id=M}`, besides the positional `\GeoMidpoint{M}{A}{B}`.
- **`axes=xy-depth|x-horizontal`** for `\GeoExportTikZ` (task 7.5; DG-03 #16); the default is the old behaviour.
- **`\GeoPappusLine[<keys>]{A1,A2,A3 ; B1,B2,B3}`** (task 7.6; DG-03 #23) orders the Pascal hexagon itself.
- `result=<name>` of `\GeoSolve` now names the object of any solver (point, line, circle, number) (task 7.2).
- `docs/api-conventions.md`.

### Fixed

- **A zero is printed as `0`, never `-0`** (task 7.4; DG-03 #28), in `\GeoVal`, `\GeoCalc`, `\GeoNum`, `\GeoGet`,
  `\GeoPrint` (all formats, also when rounding gives -0), the TikZ coordinates and the diagnostic messages.
  Three XFAIL of the QA suite and two lines of the `fastgeo-008-phase4` log (`(-5, -0)`, `(1, -0)`) became `0`; one
  golden document (`test_apollonius_solvers`: "centre (-2, -0)" is now "(-2, 0)") was re-recorded.
- `type=barycenter` accepts `barycentric=` and `type=barycentric` accepts `weights=` (task 7.2; DG-03 #24). Before,
  `barycentric=` was ignored by `type=barycenter` (equal weights, no message) and `weights=` made
  `type=barycentric` fail with TeX errors. A barycentric point without exactly three weights now gives one warning
  and `nan`.

## Phase 6 (architecture and maintenance; no change of behaviour)


### Changed

- **`fastgeo.sty` is now generated** from 16 parts in `src/` (list: `src/PARTS`) by `texlua tools/assemble.lua`; the
  released package is still the single file `fastgeo.sty`. The split is a pure move: the concatenation of the parts was
  byte-identical to the previous `fastgeo.sty` before the notice and the version lines were added. `qa.py run` fails
  if the committed `fastgeo.sty` is not the assembly of `src/`.
- **Long functions cut** (task 6.5): 188 new functions (147 code blocks, 41 runs of statements) were moved out of the 16
  functions that were longer than 150 lines; the longest function went from 1,292 lines to 360 and the number of
  functions over 150 lines from 16 to 5 (see "Known limits"). The move was done by `tools/split_functions.py` and
  checked independently (`verify`: re-inlining every generated function reproduces the previous sources exactly).
  Compile time and results are unchanged (golden 60/60 identical, 975 checks, interleaved A/B ratios 0.97-1.01);
  the package loads 6,400 more pool characters (the new names).
- **Version 2.2.0** (task 6.3), single source `src/VERSION`; the manual prints it with `\GeoVersion`.
- Declared 19 variables that were used without declaration (they worked only because an assignment creates a
  variable): `\l__fastgeo_math_d_fp`, `_math_r_`, `_math_w_`, `_ptone_z_`, `_pttwo_z_`, `_sol_r_`, `_tri_wax_`.. `_tri_wcy_fp`,
  `_fmt_tmpd_tl`, `_fmt_tmpe_tl`, `_tmpa_tl`, `_pt_pos_clist`, `_sp_of_clist`, `_tmpa_bool`, `_tmpb_bool`.

### Added

- `\GeoVersion`, `\GeoVersionDate` (expandable).
- Tools: `tools/assemble.lua`, `tools/split_functions.py`; `qa/lint_variables.py` (declared once, none used undeclared, no
  function defined twice or called without a definition), `qa/function_lengths.py`; `qa.py run` now also runs the assembly
  check and the variable lint.
- Documents: `docs/STYLE.md` (layout, workflow, naming, rules), `docs/cleanup-candidates.md`.
- `.gitignore`: LaTeX by-products and backups.

### Not done

- Backup and build files that are already tracked (`fastgeo.sty.bak*`, 54 `.aux`, 54 `.log`, 58 `.pdf` ...) were **not
  removed**: the plan makes that the owner's decision; `docs/cleanup-candidates.md` lists them with the commands.
- Five functions are still longer than 150 lines (`\__fastgeo_build_hypersphere:nn` 360, `\GeoExportTikZ` 253,
  `\__fastgeo_tri_level_of:n` 201 (a table of data), `\GeoOptimize` 171, one generated function with 151): they use the
  parameters of their definition throughout, so their code cannot be moved without passing the arguments.
- The release is still not built with `docstrip`; the assembler replaces it.

## Phase 5 (speed and memory)


### Changed (behaviour you may notice)

- **`\GeoTriangle` is lean by default.** One `\GeoTriangle` used to create 112 internal objects `<id>_<name>` (640
  registers, about 30,000 characters of string pool, 0.3-1 s). It now always computes the numbers of the triangle itself
  (`T.area`, `T.R`, `T.r`, angles, altitudes, exradii ...) plus 36 objects (vertices, classical centres, feet, touch
  points: level 1), and builds the other 75 (advanced centres, circles, ...) **when they are asked for**: named in
  `centers=` / `lines=` / `circles=`, used as an argument of a command (`\GeoPoint{of=T_Ha}`), `\GeoRealize{T_Ha}`,
  or when the triangle itself is used as an argument (`in=T`, `of=T`). Interleaved A/B against the phase 4 package: 10 triangles
  6.4 s -> 1.6 s, 40 triangles 45.0 s -> 9.3 s (4.9 times), the Feuerbach example 12.7 s -> 2.8 s, 250 triangles with
  the same ids 293 s -> 93 s; pool characters per triangle 29,700 -> 9,100; capacity before the pool is exhausted
  about 175 -> 520 triangles with distinct ids (500 compile, 600 do not).
  **The one visible difference:** `\GeoVal{T_nagel...}` style reads of a level 2/4/5 sub-object that no command has used
  or requested give `nan` (they cannot be built from an expandable context). 28 of the 119 triangles of the repository's
  documents were completed on demand; the 60 golden outputs are identical. `\GeoSetup{triangle-objects=all}` (or
  `objects=all` for one triangle) restores the earlier behaviour exactly.
- `\GeoValCheck` / `\GeoValStrict` (not expandable) build a missing sub-object of a lean triangle before reading it.
- `\GeoScopeEnd` / `\GeoClearWorkspace` also forget the lean-triangle mark; `\GeoScopeBegin` records a number
  instead of copying the whole object list, and `\GeoScopeEnd` undoes only what was created inside the scope (it used to
  scan every object of the document for each scope).

### Added

- `\GeoTriangle[objects=core]`: only the numbers of the triangle (about 1,100 pool characters, 30 registers). With it
  the body of `\GeoOptimize` runs 40 times faster than before: benchmark B3 65.6 s -> 13.7 s (lean default, interleaved A/B)
  -> **1.7 s** (`objects=core`, one run), same optimum (t = pi/2 to 4e-9, area 4).
- `\GeoScopeEnd` no longer scans all objects: 400 scopes after 400 objects took 27.7 s, now 0.8 s.
- `\GeoRealize{<triangle>}`, `\GeoRealize{<triangle>_<name>}`; `\GeoSetup{triangle-objects=lean|all}`.
- Tooling: `bench/profile.py` (what a command creates and costs), `bench/ablate_triangle.py` (cost by section),
  `bench/count_realizations.py`, `qa/cases_perf.py`, `tests/perf/`, l3build `fastgeo-009-phase5`, `docs/perf-profile.md`,
  `docs/performance.md`, `docs/perf-results.md`.

### Upgrade notes

| Before | Now | Who is affected |
|---|---|---|
| `\GeoTriangle` built 112 objects | 36 (level 1), the rest on demand | Documents that read advanced sub-objects (`T_fermat`, `T_circumcircle`, `T_Ha` ...) with `\GeoVal` only: add `\GeoRealize{...}` or `centers=` |
| `\GeoClearWorkspace` / scopes: pool unchanged | unchanged (TeX cannot free names) | Reuse ids instead (docs/performance.md) |

### Known limits that remain

- The 75 objects of levels 2/4/5 still cost 0.4 s per triangle if they are all needed; the construction of each
  object was **not** made cheaper, only deferred.
- Level 1 is still 36 objects; a default of "core + vertices" would be faster but breaks more documents.
- `\GeoOptimize` itself is unchanged (grid + golden section; may miss maxima between grid points).
- Found while testing: `T_fermat` is **not** the Fermat point (it does not minimise the sum of distances); registered
  as an expected failure, not fixed in this phase.

## Phase 4 (algorithm fixes)

### Fixed

- **`circle-tangent-ppc` (circle through two points tangent to a circle) worked in no configuration** (DG-03 #33).
  Two causes: it called `atan2(...)`, which does not exist in l3fp (hence `nan` and a hard error), and its
  construction through the intersection V of the line AB with a radical axis fails whenever that axis is parallel
  to AB or does not exist (symmetric configurations, concentric auxiliary circle). It now solves one quadratic
  equation for the position of the centre on the perpendicular bisector of AB: every configuration with a solution
  works (two solutions, one solution when a point lies on the circle, none when one point is inside and the other
  outside: a message and `nan`). Solution 1 is the one whose centre is on the left of A -> B, as in the old
  construction for the configurations where it worked. Arguments of the wrong kind are reported.
- **`circle-tangent-ppl` with a line parallel to AB** gave `singular system` and r = 0 (DG-03 #31). That case now has
  its own formula (one solution; `solution=2` is undefined with a message; a line through A and B too). The branch
  for lines not parallel to AB is unchanged.
- **`type=monge` with `through=` returned 1e12 for the three centres of similitude** (DG-03 #17): a one-branch
  conditional with two groups (`\clist_if_empty:NT {..} {..} {..}`) ran the second group every time, so the circles were
  always replaced by an empty list. The same mistake in `type=chord-of-length` with `midpoint=` (the midpoint was
  ignored and a horizontal chord returned) is fixed too. `qa/lint_conditionals.py` finds this class of error and
  runs inside `qa.py run`; there are no more instances in the package.
- `type=newton` accepts **four lines** (the complete quadrilateral: the line through the midpoints of the diagonals
  joining opposite vertices); the same line as for the four vertices of the quadrilateral. A mixture of points and lines
  is reported (`wrong-type`) and undefined, as are parallel opposite sides.

### Added

- `\GeoSolve{type=common-perpendicular, line1=, line2=, foot1-out=, foot2-out=, mid-out=, dist-out=, perp-line-out=}`
  (name for the existing `skew-lines` solver, which stays; the new key `mid-out` saves the midpoint of the common
  perpendicular, the point that `\GeoPoint{type=intersection, skew=midpoint}` returns).
- `convention=pb-pa|pa-pb` for `apollonius-circle` through two points: `ratio=k` means |PB|/|PA| = k (default,
  unchanged) or |PA|/|PB| = k. For A = (0,0), B = (6,0), k = 2 the centres are (-2,0) and (8,0), both with r = 4.
- Tests `d04` (rewritten), `d07`-`d09` (known failures removed), `d28`-`d30`, l3build `fastgeo-008-phase4`;
  `qa/lint_conditionals.py`.

### Upgrade notes

| Before | Now | Who is affected |
|---|---|---|
| `type=newton` with four lines: `nan` and warnings (phase 2) | The Newton-Gauss line | Nobody relied on the `nan` |
| `circle-tangent-ppc`: always a hard error | Circles | Documents that avoided the command |
| `type=chord-of-length, midpoint=M`: horizontal chord | Chord with midpoint M | Documents that gave a midpoint |

### Known limits that remain

`circle-tangent-ppc`/`ppl` are 2D only. When a point of `ppc` lies on the circle there is one solution and `solution=2`
returns the same circle (the quadratic has a double root); this is documented, not flagged. A zero is still printed
as `-0` in some results (DG-03 #28), and the perimeter of elongated ellipses is Ramanujan's approximation; these
5 expected failures remain registered in `qa/`.

## Phase 3 (numerical robustness: relative tolerances)

### Fixed (objects of small size were wrongly called degenerate; DG-03 #1, #4, section 17.1)

All the failures that `tests/scale/` had registered as expected are gone (21 known failures removed from `qa/`).
Each fix replaces an absolute threshold by a comparison with a quantity built from the data:

- `\GeoTriangle`: the "collinear" guard and `R`, `r` compare the area with (largest side)^2 (a 3-4-5 triangle of size
  1e-7 had R = 0 and a spurious warning); the derived objects (mixtilinear touch points, orthic axis, external
  bisector feet, tangential triangle, isodynamic points) compare with the largest side; **the incentre and all other
  centres built from barycentric weights were replaced by the circumcentre for triangles of size 1e-9** (the weight
  sum was compared with an absolute 1e-7).
- `\GeoIfConcyclic` (and the weights test inside it): relative; four points on a circle of radius 1e-6 are concyclic.
- `\GeoIfConcurrent` **rewritten**: lines are normalised, and for every non-parallel pair the third line must pass
  through the intersection (distance compared with the lengths of the configuration). Parallel lines are concurrent
  only if they coincide, also when written with opposite orientation. The old test mixed units and reported
  non-concurrent lines as concurrent at size 1e-3.
- `\GeoIfTangent`: the absolute "+ 1" terms were removed (a circle of radius 1e-9 was tangent to a line at distance
  2e-9).
- `\GeoPlane{through=...}`: the plane through three points of size 1e-5 or less came out as a = b = c = 0 without a
  message; `normalize_quad` chooses its divisor relative to the largest coefficient and no longer rounds
  coefficients below 1e-3 as rationals. The "three points are collinear" and "two points coincide" guards of `\GeoPlane`,
  `\GeoLine{through=}`, `\GeoLine{perp-bisector=}` are relative.
- `type=inversion` (point, line, circle): singularities compared with the power of the inversion, not 1e-14 / 1e-11 / 1e-10.
- `\GeoConic`: the type (ellipse / hyperbola / parabola) from the discriminant is decided relative to B^2 + 4|AC|.

### Added

- `\GeoSetup{tol=<number>}` and the optional argument `\GeoIfCollinear[tol=1e-6]{...}{...}{...}` (also
  `\GeoIfParallel`, `\GeoIfPerpendicular`, `\GeoIfConcyclic`, `\GeoIfConcurrent`, `\GeoIfTangent`). Default 1e-9, which keeps
  the answers of phase 2 at size 1 (for `\GeoIfConcyclic` the squared-distance tolerance is 10 tol, i.e. 1e-8 as before).
- Internal `\__fastgeo_is_zero:nnnTF {value} {scale} {tol}` (true when |value| <= tol * scale; nan is never zero).
- Tooling: `docs/thresholds.md` (every numeric threshold, its dimension and status; regenerate with
  `python bench/make_threshold_inventory.py`), `docs/accuracy.md` (observed errors; `python qa/accuracy.py`),
  scale family 4 (`tests/scale/scale4_*`: conics, inversion, Soddy circles, circle intersections), `d26`,
  l3build test `fastgeo-007-phase3`.
- `tests/selftest/selftest.tex` provoked its deliberate error with `pos={1,}`, which phase 2 turned into a warning;
  it now uses a package error.

### Upgrade notes

| Before | Now | Who is affected |
|---|---|---|
| `\GeoIfConcurrent` accepted parallel lines only if the coefficients were equal up to the exact orientation, and compared with an absolute 1e-9 | Geometric test (see above) | Documents that relied on the old, wrong answers for lines far from the origin or of tiny size |
| `\GeoIfTangent` tolerance `1e-9 (r + 1)` | `tol * r` (relative) | Documents that called circles "tangent" with an error between 1e-9 and 1e-9 (r + 1) |
| The absolute tolerance of `\GeoIfConcyclic` was `1e-8 (R^2 + 1)` | `10 tol max(R^2, |OD|^2)` | Circles of radius far from 1 |

### Known limits that remain

`docs/thresholds.md` lists 140 sites: 44 are fixed (39 in this phase), 34 are kept on purpose (dimensionless
parameters, drawing and label heuristics, display of numbers) and **62 are still absolute**: 31 on a length (mostly 1e-12:
harmless below size 1e-12 only), **28 on an area-like quantity** (a 2x2 determinant of direction vectors against 1e-12, which
misfires for objects of size 1e-6 or less: Newton line, Lemoine axis, Droz-Farny line, orthopole, Miquel point, Pascal /
Desargues / Monge axes, radical centre, barycentric coordinates, `\GeoAssert*`, skew lines in `type=intersection`), 1 on a
length^4 (`\GeoAssertConcyclic`) and 2 dimensionless. Task 3.4 (input rescaling) was **not** done, as the plan
recommends. Display routines (`cf_rational`, equation text) still treat values below 1e-10 / 1e-11 as zero.

## Phase 2 (one error model: undefined values, messages, type checks)


### Changed (behaviour you may notice: see the upgrade notes)

- **Undefined results are `nan`, not 0** (DG-03 #6, #9, #10, #18, #20, #21, #25, #27, tasks 2.1-2.4). A quantity that
  cannot be determined is now *undefined*. `nan` is a normal l3fp value: it propagates through every later
  computation, every comparison with it is false, `\GeoVal` and `\GeoPrint` show it (`nan` / `undefined`), and
  `\GeoExportTikZ` exports a nan point as (0, 0) with a warning. It replaces the silent 0 in:
  - the 2x2 and 3x3 linear solvers (parallel lines, concurrent planes...), `\GeoCircumcenterFromPoints` with
    collinear points, weights that sum to 0 (`type=barycenter`, `barycentric`, `trilinear`), barycentric
    coordinates in a degenerate triangle, the area of a polygon with fewer than 3 vertices, an angle with a zero
    arm, the butterfly chord without its midpoint;
  - `\GeoVal` of an object that does not exist (never created, or removed by `\GeoScopeEnd` /
    `\GeoClearWorkspace`) or of an attribute it does not have;
  - the intersection of two skew 3D lines (it used to be an invented point, the mid-point of the common
    perpendicular).
  - **`\GeoSetup{legacy-zero=true}` restores the earlier behaviour in all of these places.**
- **Type checks** (DG-03 #20/#22, task 2.3): `type=newton` needs four points and `type=monge` three circles;
  `\GeoCircle{through=}` (2D, three points), `\GeoTriangle{points=}` and `type=desargues-axis` need points. Anything
  else is reported (`object 'lAB' is of kind 'line2d' (required: point)`) and the result is undefined, instead of
  garbage (`type=newton` with four lines used to give the line y = 0 without a word). A triangle with a non-point
  vertex gets `nan` sides, area, R and r (R and r of a triangle whose area is `nan` used to be stored as 0).
- **Predicates** `\GeoIfCollinear`, `\GeoIfParallel`, `\GeoIfPerpendicular`, `\GeoIfConcyclic`, `\GeoIfConcurrent`:
  with an undefined argument the answer is "false" and one warning is printed.
- **One message instead of four errors** for a coordinate list with the wrong number of entries
  (`\GeoPoint{pos={1,}}`: "key 'pos' needs 2 or 3 coordinates, but 1 were given").
- `\GeoCalc`, `\GeoNum` print through `\fp_to_tl:n`, so that an undefined argument gives `nan` instead of a spurious
  TeX error.
- Messages of `\GeoExportTikZ` name the object being exported (they used to name the previous one).

### Added

- `\GeoSetup{legacy-zero=true|false}` (default false).
- `\GeoValStrict{<id>.<attr>}` and `\GeoValCheck{<id>.<attr>}` (not expandable): like `\GeoVal`, but a missing
  object or attribute is reported according to `\GeoSetup{on-error=warning|error|silent}`.
- Key `skew=undefined|midpoint` for `\GeoPoint{type=intersection}` of two 3D lines (`midpoint` keeps the old result).
- Messages `unknown-attribute`, `wrong-type`, `bad-coordinates`; the wording of `unknown-object` follows the mode.
- Tooling: `tests/degenerate/d17`-`d25`, `qa/lint_messages.py` also guards `wrong-type` and the rest.

### Upgrade notes

| Before | Now | Who is affected |
|---|---|---|
| `\GeoVal{A.typo}` read 0 and drew a radius-0 circle | `nan`; TikZ stops with `Unknown function nancm` | Documents with a mistyped attribute (found: `examples/vmo_2016_geometry/vmo_2016_geometry_v2.0.tex`, where the circumcircle of the figure was never drawn) |
| A test that reads an object which does not exist passed vacuously | It fails | `test_random_generators.tex` Test 8 read objects named `BatchP##1` that never existed |
| Parallel lines, zero weights... gave (0,0) | `nan` | Documents that used the point anyway; set `legacy-zero=true` to keep the old result |
| `\GeoPoint{type=intersection}` of skew lines gave a point | `nan` | Use `skew=midpoint` for the old result |
| `\GeoVal{x}` after `\GeoScopeEnd` returned the old value | `nan` | Documents that read scope-local objects outside the scope |

### Known limits that remain

`\GeoScopeEnd` / `\GeoClearWorkspace` make the objects unreadable but still do not free their TeX memory (phase 5).
The kind of the arguments is checked only for `type=newton`, `type=monge`, `\GeoCircle{through=}` (2D), `\GeoTriangle`
and `type=desargues-axis` (the last one has no dedicated test); `type=miquel`, the 3D sphere `through=` and the other
constructions are not checked yet. `type=intersection` still decides "skew" with an absolute
threshold (squared distance 1e-6). `\GeoValStrict` cannot summarise problems at the end of the document (a
`\AtEndDocument` summary is impossible because `\GeoVal` is expandable and cannot count).

## Phase 1 (quick, high-leverage fixes)

### Fixed

- **Objects of small size were treated as degenerate** (DG-03 #1/#2/#21, section 17.1, task 1.1 and 1.2). The linear
  system solvers and several predicates compared a determinant with an absolute threshold, so a configuration scaled
  down to about 1e-5 or less was declared singular and its result silently set to 0. The tests are now *relative*:
  - 2x2 Cramer solver (`\__fastgeo_cramer_twod:nnnnnnNN`): `|det| <= 1e-12 (|a11 a22| + |a12 a21|)`.
    Used by about 25 constructions (line intersections, circle through three points, radical centre, ...).
  - 3x3 Cramer solver: `|det| <= 1e-12 |u||v||w|` (product of the row norms). Used by the sphere through four points and
    by the line of intersection of two planes.
  - `\GeoCircumcenterFromPoints` and `\GeoOrthocenter`: `|det| <= 1e-12 * 2 |AB||AC|`.
  - `\GeoIfCollinear`, `\GeoIfParallel`, `\GeoIfPerpendicular`: the tolerance `1e-9 (|u||v| + 1)` became `1e-9 |u||v|`
    (the "+ 1" made it an absolute 1e-9 for small vectors). The tolerance is now an angle of about 1e-9 rad.
  - For configurations of size around 1 (and for all 58 documents of this repository) the results are unchanged.
- **`Unknown message` errors** (DG-03 #35, task 1.3). `undefined-point` and `missing-key` were used but never declared
  with `\msg_new`, so reaching them gave a hard LaTeX error instead of the intended soft warning. Both are declared now.
  The documents `test_diag.tex` and `test_labels_ok.tex` of the repository now compile (they print 16 warnings caused
  by a `##1` typed in their own debug code).
- **`\GeoVal{<plane>.d}` returned 0** (DG-03 #5, task 1.4). `.d` was hard-wired to "diameter, 2 r". It now returns the
  stored attribute `d` when the object has one (a plane: `a x + b y + c z + d = 0`) and keeps meaning the diameter for
  circles and spheres. `.diam` and `.diameter` always mean 2 r.
- **`\GeoNum` did not evaluate expressions** (DG-03 #7, task 1.5). `\GeoNum{1+2}` returned 0 because the argument was
  taken as an object reference. `\GeoNum` now accepts both an object reference (`\GeoNum{T.R}`) and any l3fp expression
  (`\GeoNum{2*\GeoVal{T.R}}`).

### Added

- `\GeoCalc{<expression>}`: fully expandable l3fp evaluation. Write `(\GeoVal{x})^2` with parentheses when the value can
  be negative.
- Tooling (none of it is loaded by the package): `qa/lint_messages.py` checks that every message used by `fastgeo.sty`
  is declared; new test cases (`tests/scale/scale3d_*`, `tests/degenerate/d16_*`, extra checks in `d11`, `d12`);
  l3build test `testfiles/fastgeo-005-phase1.lvt`.

### Upgrade notes (behaviour you may notice)

| Before | Now | Who is affected |
|---|---|---|
| Small objects (size < ~1e-5) gave `(0,0)` and a "singular system" warning | Correct result, no warning | Documents that work in tiny units |
| `\GeoIfCollinear/Parallel/Perpendicular` answered "yes" (collinear / parallel / perpendicular) for any configuration whose size is below about 3e-5 | Answers by the angle (1e-9 rad) | Documents with objects of size below about 3e-5 |
| `\GeoVal{Plane.d}` returned 0 | Returns the constant term | Documents that read the `d` of a plane |
| `\GeoNum{<expression>}` returned 0 | Returns the value | Nobody should have relied on 0 |
| `Unknown message 'undefined-point'` / `'missing-key'` errors | Soft warnings | Documents that hit these messages |

### Known limits that remain (registered as expected failures in `qa/`)

Other absolute thresholds still exist (`\GeoTriangle` area guard, `\GeoIfConcyclic`, `\GeoIfConcurrent`,
`normalize_quad` used by `\GeoPlane`); they are part of phase 3. In particular `\GeoPlane{through=...}` returns
`a=b=c=0` without a message for objects of size 1e-5 or less.
