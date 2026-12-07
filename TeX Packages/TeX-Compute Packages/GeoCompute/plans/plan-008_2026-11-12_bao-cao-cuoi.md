# Báo Cáo Cuối — Kế Hoạch `PLAN-FRONTEND-01` (Pha 6 Và Tổng Kết)

Ngày 2026-11-12. Phát hành `fastgeo` **2.4.0** (`src/VERSION`: 2.4.0, 2026/11/12), `fastgeo-draw` 0.2.0. Chưa commit.

## 1. Pha 6 đã làm

| Nhiệm vụ | Kết quả |
|---|---|
| **6.1 Ma trận nạp** `qa/matrix_draw.py` | 75 ô, **đạt hết, 0 bỏ qua**, trên pdfLaTeX, XeLaTeX, LuaLaTeX: 6 lớp tài liệu (`article`, `report`, `book`, `scrartcl`, `standalone`, `beamer`), 6 bộ gói (thư viện TikZ `calc`, `arrows.meta`, `intersections`, `decorations.pathmorphing`, `positioning`, `shapes.geometric`; `tcolorbox`; `hyperref`; `babel[vietnamese]`+`T5`; `fontspec`+`unicode-math`; tất cả cùng lúc). Ô đạt khi: không lỗi, không cảnh báo, đủ đường vẽ, theme thể hiện (đọc từ SVG) |
| **6.2 Thứ tự nạp** | sáu thứ tự của `fastgeo`/`fastgeo-draw`/`tikz`, hai gói giao diện hai thứ tự, `preamble-commands=true` trước và sau các gói: cùng một trang trong mọi trường hợp. **R6**: `qa/test_preamble_vmo.py` với hai ví dụ VMO tự định nghĩa lệnh vỏ bọc (2009, 2010): đặt khóa **sau** các định nghĩa thì biên dịch được và văn bản trang giống hệt bản gốc; đặt **trước** thì lỗi (3 và 9 lỗi), đúng như tài liệu cảnh báo |
| **6.3 TeX Live cũ** | **Không thử được**: chỉ có TeX Live 2025. Ghi rõ trong `docs/compatibility.md` (mục "Note on 2.4.0") |
| **6.4 Đóng gói** | `l3build ctan` tạo `fastgeo-ctan.zip` có `fastgeo.sty`, `fastgeo-draw.sty`, sổ tay (PDF và nguồn, cả `reference-commands.tex`, `style-package.tex`), README, CHANGELOG, UPGRADING; `fastgeo.sty` trong gói giống tệp trong cây làm việc; thêm kiểm thử `l3build` `fastgeo-draw-001-theme` (12/12 đạt, ba engine). Gói zip bị `.gitignore` (`*.zip`) nên không vào commit |
| **6.5 Sổ tay** | Phần V "Writing a Style Package for fastgeo" (`style-package.tex`, `\input` cuối sổ tay; `build.lua` và ca `manual/` đã thêm tệp): vai trò, gói mẫu 20 dòng (đã **biên dịch thật** và qua lint), bảng phần tử, sáu thói quen từ hợp đồng, phạm vi đã kiểm. Sổ tay 132 → 134 trang, 0 lỗi |
| **6.6 Phát hành** | `src/VERSION` 2.4.0; `fastgeo.sty` sinh lại; `CHANGELOG.md` có mục "2.4.0" (các mục của Pha 1–6 trước đó nằm nhầm trong mục 2.3.0, nay chuyển sang đúng mục); `UPGRADING.md`, `README.md`, tài liệu API, `docs/api-conventions.md` (yêu cầu `\GeoRequireVersion{2.4}`); `fastgeo-draw.sty` gọi `\GeoRequireVersion{2.4}` |
| **R9/R1 đo chi phí** `qa/perf_draw.py` | xem mục 3 |

Thay đổi buộc phải làm khi nâng phiên bản (thấy bằng kiểm thử đỏ trước): `c19_require_version` (nay im lặng với 2.4 và 2.4.0, lỗi với 2.4.1, 2.5, 3); ca `mini/01-values` (giá trị `version` và `date` sinh lại bằng `qa/mini_oracle.py --write`) và `reference-commands.tex`; **golden của `01-values` đổi đúng một dòng** (`fastgeo 2.3.0, 2026/11/11` thành `2.4.0, 2026/11/12`, kiểm bằng diff của `text.txt`), đã ghi lại.

## 2. Cổng chất lượng cuối

| Cổng | Kết quả |
|---|---|
| `qa.py run` | **2772** đạt trên pdfLaTeX, XeLaTeX, LuaLaTeX (trước kế hoạch: 2437 ở 2.3.0) |
| `test_draw` 26/26; `test_theme` 13 ca + 15 giá trị; `test_legacy_defaults` A–F; `test_theme_packages` | đạt trên cả ba engine |
| golden | 98 tài liệu: 97 giống hệt, 1 (`01-values`) đổi đúng dòng phiên bản và đã ghi lại; kiểm lại giống hệt |
| `release_diff` | 52/55 giống hệt bản gốc (3 thay đổi đã biết, đúng như trước kế hoạch) |
| `l3build check` | đạt (gồm kiểm thử mới) |
| `matrix.py` 51/51; `matrix_draw.py` 75/75 | đạt |
| `acceptance.py` | 36 phát hiện, 0 FAIL |
| lint | điều kiện 0; thông điệp 15/15; biến 949 khai báo, 0 vấn đề; `lint_frontend` 6 tệp 0 tên riêng; `lint_styles` 0 |
| hợp đồng backend | 14 loại, 94 thuộc tính ổn định |
| coverage; `reference-commands.tex` | 126 lệnh trong sổ tay và kiểm thử; mới |
| sổ tay | 134 trang, 0 lỗi, 0 cảnh báo (xelatex) |

## 3. Chi phí của `geofigure` + theme (R9, R1) — một lần đo

`python qa/perf_draw.py --figures 100`, pdfLaTeX, một máy, **một lần chạy mỗi dòng** (không phải benchmark; thời gian dao động vài chục phần trăm giữa các lần chạy: hai lần chạy cho `draw` 2.62 s và 2.69–2.76 s):

| Biến thể (100 hình, mỗi hình 3 điểm, 1 đường tròn, đa giác, đoạn, nhãn, ký hiệu góc vuông) | Thời gian | Tên điều khiển trên sàn `plain` |
|---|---|---|
| `plain` (TikZ viết tọa độ tay, không fastgeo) | 1.1 s | 0 (40227) |
| `backend` (đối tượng fastgeo, `\draw` + `\GeoNum`) | 1.3 s | +3604 |
| `draw` (`geofigure`, lệnh trung lập, theme `default`) | 2.6–2.8 s | +3819 |
| `book` (cùng hình, theme `book`) | 2.7–2.9 s | +3924 |
| `unique ids` (mỗi hình tạo id mới) | 2.7 s | +7284 |

Đọc: hình qua `geofigure` tốn khoảng 15 ms hơn một `tikzpicture` viết tay (2.6 s so với 1.1 s cho 100 hình, tức khoảng gấp 2,4 lần); theme gần như không tốn thêm (`book` +105 tên điều khiển so với `draw`). Dùng id mới mỗi hình thay vì dùng lại thêm khoảng 3465 tên điều khiển cho 100 hình (35 tên mỗi hình), xác nhận lời khuyên "dùng lại id" của R1 nhưng ở mức nhỏ so với giới hạn của TeX (nhiều trăm nghìn). **Chưa đo**: tài liệu hàng nghìn hình, bộ nhớ ngoài số tên điều khiển, XeLaTeX và LuaLaTeX.

## 4. Toàn bộ kế hoạch, theo pha

| Pha | Kết quả chính | Báo cáo |
|---|---|---|
| 0 | mũi khoan 8 thử nghiệm; 3 phát hiện ngoài dự đoán (kiểu `/tikz/geo ...` toàn cục, không có tùy chọn gói, `\GeoSetup` toàn cục); Q1–Q4 chốt | `02` |
| 1 | hợp đồng backend (9 quy tắc, 14 loại, 94 thuộc tính), `\GeoIfDefined`, `\GeoRequireVersion`, lint ranh giới | `03` |
| 2 | `fastgeo-draw.sty` (`geofigure`, 7 lệnh vẽ), `\GeoSetupPush/Pop` | `04` |
| 3 | theme: `\GeoDefineTheme`, `\GeoTheme`, ba tầng, `default` bằng đúng giá trị gõ cứng, `lint_styles` | `05` |
| 4 | lệnh vẽ của `fastgeo.sty` đọc theme qua `\__fastgeo_style:nn`; khóa `themes`; trang không đổi nếu không chọn theme | `06` |
| 5 | `examples/themes` (book, exam in an toàn, template, demo hai theme); kiểm va chạm tên giữa các gói | `07` |
| 6 | ma trận nạp, thứ tự nạp, R6, đóng gói, Phần V của sổ tay, đo chi phí, phát hành 2.4.0 | báo cáo này |

Điều chỉnh so với kế hoạch gốc (đã ghi ở từng báo cáo): `\GeoDrawStraight` thay cho mở rộng `\GeoDrawLine`; `d03`/`d04`/`d07` làm bằng Python đọc SVG hoặc mã nguồn; khóa `themes` thay cho ý "compat=2.3 bỏ qua theme" (vì 2.3 là mặc định); `fastgeo-draw.sty` viết tay một tệp (R8).

## 5. Những gì CHƯA đo, CHƯA kiểm, hoặc còn dở

- **Chỉ TeX Live 2025, chỉ Windows 11.** Không có TeX Live cũ hơn, Linux, macOS (R10). `l3build ctan` chưa được thử nộp thật hay kiểm bằng công cụ của CTAN.
- **Hai gói mẫu chưa thử trong lớp tài liệu thật của một nhà xuất bản** hay với phông của một cuốn sách thật; theme `exam` được kiểm là thang xám **qua SVG**, chưa in ra giấy; các phần tử `leader`, `locus plot`, `primary`... của `exam` không được hình thử vẽ nên chưa kiểm màu.
- R11 vẫn đúng: danh sách phần tử theme từ đọc mã và hai gói mẫu, **không** từ gói sách/đề thi thật của bạn. Gói thật của bạn có thể cần phần tử hoặc số mặc định mà theme chưa giữ được (số cung, cỡ ký hiệu, `label-style` của `\GeoMarkAngle`, `outlier-style` của `\GeoAutoClip`, `legend`).
- Các ca `matrix_draw` "cùng một trang" và kiểm thử Pha 4 ca D–F được thử đỏ bằng đột biến ở một số chỗ (Pha 3, 4, 5) nhưng **ca "cùng một trang theo thứ tự nạp" của `matrix_draw.py` chưa được thử đỏ bằng đột biến**.
- Golden của 97 ví dụ cũ **không nạp `fastgeo-draw`**; việc nạp thêm không đổi pixel được bảo đảm bởi `d05` (một tài liệu) và `matrix_draw`, không bởi cả 97 tài liệu.
- Nếu `\GeoActivatePrintStyles` được gọi khi `themes=false`, các kiểu `geo ...` giữ giá trị cũ khi bật `themes` về sau (đã ghi trong tài liệu, chưa kiểm thử); `\GeoTheme` trong nhóm TeX chưa kiểm thử.
- `fastgeo-draw` ở 0.2.0 (dưới 1.0): giao diện của gói có thể còn đổi; hợp đồng ổn định chỉ cam kết cho backend `fastgeo.sty` (2.x).
- Theme không ảnh hưởng mã TikZ viết thẳng (`\draw`, `\node`); ví dụ cũ vẫn có các việc dở không thuộc kế hoạch này: `\GeoDrawLine{L_rad}` ở `examples/vmo_2026_geometry/vmo_2026_geometry_v2.0.tex` (dòng 200, 412) không vẽ gì (nay có cảnh báo); mục 1–2 của `COMMANDS.md` còn `{...}`; vài tài liệu IMO/VMO có thể còn lỗi phông monospace T5.
- Chưa **commit**; chưa push, chưa gắn thẻ.

## 6. Tệp của Pha này

Mới: `qa/matrix_draw.py`, `qa/test_preamble_vmo.py`, `qa/perf_draw.py`, `style-package.tex`, `testfiles/fastgeo-draw-001-theme.lvt` và `.tlg`, báo cáo này. Sửa: `src/VERSION`, `fastgeo.sty` (sinh lại), `fastgeo-draw.sty`, `fastgeo-manual.tex` (và tệp sinh: pdf, aux, log, out, toc), `build.lua`, `reference-commands.tex`, `tests/correctness/c19_require_version.tex`, `qa/cases_correctness.py`, `qa/cases_mini.py`, `examples/mini/01-values.tex` (và các tệp mini được ghi lại cùng kiểu xuống dòng), `qa/golden/01-values/*`, `qa/golden/status.json`, `qa/README.md`, `CHANGELOG.md`, `UPGRADING.md`, `README.md`, `docs/compatibility.md`, `docs/api-conventions.md`, tài liệu API (hai bản), `plans/01_...`, `plans/README.md`.
