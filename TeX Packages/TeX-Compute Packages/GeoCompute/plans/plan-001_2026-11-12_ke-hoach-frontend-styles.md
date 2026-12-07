# Kế Hoạch: `fastgeo` Là Backend, Các Gói `.sty` Sách/Đề Thi Là Giao Diện Với Nhiều Kiểu Vẽ TikZ (`PLAN-FRONTEND-01`)

- **Ngày lập**: 2026-11-12
- **Phiên bản xuất phát**: 2.3.0 (commit `3b26364`)
- **Phiên bản đích đề xuất**: 2.4.0 (thêm gói `fastgeo-draw.sty` và giữ tương thích ngược)
- **Trạng thái**: *kế hoạch*, chưa có pha nào được thực hiện. Mọi nhận định về mã hiện tại dưới đây là đọc mã và thử nhỏ ở 2.3.0; những gì **chưa đo** được ghi rõ ở mục 10.
- **Tên tệp**: `01_2026-11-12_0815_ke-hoach-frontend-styles.md` (STT, ngày, giờ, nội dung; quy ước ở `plans/README.md`).
- **Cách theo dõi**: mỗi nhiệm vụ có ô `[ ]`; đánh `[x]` khi mã, kiểm thử và tài liệu của nhiệm vụ đó đã xong và cổng chất lượng của pha đạt. Cuối mỗi pha ghi một dòng vào mục 11 (nhật ký).

---

## Mục Lục

1. Mục tiêu và phạm vi
2. Hiện trạng (đã kiểm tra trên 2.3.0)
3. Kiến trúc đích
4. Nguyên tắc thực hiện
5. Các quyết định cần chốt trước (Pha 0)
6. Pha 0 — Mũi khoan thử và chốt quyết định
7. Pha 1 — Hợp đồng backend ổn định
8. Pha 2 — Gói vẽ chung `fastgeo-draw.sty`: lõi
9. Pha 3 — Cơ chế theme
10. Pha 4 — Chuyển các lệnh vẽ hiện có sang đọc theme
11. Pha 5 — Hai gói giao diện mẫu và khuôn mẫu cho gói của bạn
12. Pha 6 — Tương thích, đóng gói, tài liệu, phát hành
13. Rủi ro và những điều kế hoạch chưa kiểm chứng
14. Thứ tự, phụ thuộc, tiêu chí hoàn thành
15. Nhật ký thực hiện

---

## 1. Mục Tiêu Và Phạm Vi

**Mục tiêu.** `fastgeo.sty` chỉ lo phần tính toán (đối tượng, dựng hình, kiểm chứng, đọc giá trị). Các gói `.sty` khác của bạn (sách, đề thi) định nghĩa *kiểu vẽ* TikZ riêng (màu, nét, kiểu điểm, cỡ nhãn, cách đánh dấu góc) và dùng lại backend đó, mà:

1. hai gói giao diện cùng nạp trong một tài liệu không giẫm lên nhau;
2. tài liệu viết cho 2.3.0 vẫn biên dịch cho ra hình **giống hệt** (golden không đổi) nếu không chọn theme;
3. gói giao diện chỉ dùng API công khai, nên fastgeo đổi nội bộ không làm hỏng chúng.

**Ngoài phạm vi.** Viết lại thuật toán dựng hình; hỗ trợ engine ngoài pdfLaTeX/XeLaTeX/LuaLaTeX; đồ họa không phải TikZ (PGFPlots, Asymptote); thiết kế đồ họa chi tiết của hai theme mẫu (chỉ cần đủ để kiểm thử cơ chế).

---

## 2. Hiện Trạng (Đã Kiểm Tra Trên 2.3.0)

| Điều | Kết quả kiểm tra |
|---|---|
| Phụ thuộc gói | `fastgeo.sty` chỉ `\RequirePackage` `expl3`, `amsmath`, `array`. TikZ là phụ thuộc **mềm**: `\pgfsetlayers`, `\tikzset` chỉ chạy khi đã tồn tại (`\cs_if_exist:NT`). |
| Đọc giá trị để vẽ | `\GeoVal`, `\GeoNum` khai triển được; đưa thẳng vào `\draw`. Thuộc tính đã ghi trong `docs/fastgeo-api-reference.md` (điểm `x y`; đường tròn `cx cy r`; đường `a b c x0 y0 ux uy`). |
| Phần vẽ nằm trong fastgeo | `src/fastgeo-draw.code.tex`: module 5.1 (`\GeoMarkRightAngle`, `\GeoMarkAngle`, `\GeoMarkEqualSegments`, `\GeoDrawLine`), 5.2 (`\GeoAutoClip`, `\GeoAutoLabel`), 5.3 (`\GeoActivateLayers`, `\GeoPrintLegend`); `\GeoActivatePrintStyles` ở `fastgeo-extra`; `\GeoExportTikZ` ở `fastgeo-export`. |
| Giá trị mặc định về kiểu | Gõ cứng trong mã (ví dụ đường gióng `gray!60, thin`, quỹ tích `blue, thick`, cung góc bán kính `0.45`, kích thước góc vuông `0.22`). Chỉ đổi được bằng tùy chọn ở từng lần gọi. |
| Trạng thái toàn cục | Đối tượng đăng ký theo `id` ở phạm vi toàn cục. `\GeoScopeBegin/\GeoScopeEnd` làm đối tượng không đọc được nhưng **không giải phóng tên** (xem `UPGRADING.md`). Khóa `\GeoSetup{...}` đặt toàn cục. |
| Lệnh vỏ bọc | Tám lệnh (`\GeoMidpoint`, `\GeoOrthocenter`, ...) chỉ được định nghĩa ở `\begin{document}`, trừ khi `\GeoSetup{preamble-commands=true}`. |
| Giá trị không xác định | `nan`; `(nan, 3)` trong `\draw` là lỗi TikZ. Các lệnh vẽ của fastgeo đã được sửa ở 2.3.0 để bỏ qua điểm không xác định kèm một cảnh báo; không có phép thử công khai cho người viết lệnh vẽ riêng. |
| Phiên bản | `\GeoVersion`, `\GeoVersionDate` (khai triển được); `\ProvidesExplPackage {fastgeo} {2026/11/11} {2.3.0}` nên `\usepackage{fastgeo}[2026/11/11]` kiểm được ngày. |
| Mức sử dụng của phần vẽ | 17 tệp trong `examples/` và `tests/` dùng các lệnh vẽ trên (đếm bằng `grep`). Chưa có kiểm thử nào cho "hai kiểu vẽ khác nhau". |

---

## 3. Kiến Trúc Đích

```
fastgeo.sty            backend thuần: đối tượng, dựng hình, kiểm chứng, đọc giá trị (\GeoVal, \GeoNum, \GeoIfDefined)
   ^
fastgeo-draw.sty       lớp vẽ chung: lệnh vẽ trung lập đọc đối tượng, môi trường geofigure, cơ chế theme
   ^
sach.sty, dethi.sty    gói của bạn: \RequirePackage{fastgeo-draw}, định nghĩa theme riêng, đặt theme mặc định
```

Quy tắc phụ thuộc: mũi tên chỉ đi một chiều; gói giao diện **không** gọi hàm `\__fastgeo_...`; `fastgeo.sty` **không** nạp `fastgeo-draw.sty`.

Các lệnh vẽ hiện có trong fastgeo (`\GeoMarkAngle`, `\GeoAutoLabel`, ...) **giữ nguyên tên và hành vi mặc định** (golden không đổi); từ Pha 4 chúng đọc kiểu mặc định từ theme hiện hành.

---

## 4. Nguyên Tắc Thực Hiện

Giữ cách làm của các pha trước (xem `evaluation/example_evaluation/fix_example_evaluation_03.md`, mục 1):

1. **Red-first**: ca kiểm thử viết trước và phải **thất bại** trên 2.3.0 rồi mới sửa. Ngoại lệ: kiểm thử bảo vệ hành vi cũ (golden) phải **đạt** trước và sau.
2. **Không đổi kết quả cũ**: tài liệu không chọn theme cho ra PDF giống hệt (pixel) như 2.3.0. Nếu buộc phải đổi, đi qua `compat=2.3` và ghi `UPGRADING.md`.
3. **Mã đi cùng**: mã trong `src/*.code.tex` rồi `texlua tools/assemble.lua`; gói mới thêm vào `src/PARTS` hoặc `build.lua` tùy quyết định ở mục 5; tài liệu (`COMMANDS.md`, `docs/fastgeo-api-reference.md`, `tools/reference_data.py`, `CHANGELOG.md`).
4. **Cổng chất lượng mỗi pha**: `python qa/qa.py run` trên pdfLaTeX, XeLaTeX, LuaLaTeX; `python qa/golden.py check`; `l3build check`; `python qa/matrix.py`; `python qa/release_diff.py`; các lint (`qa/lint_*.py`); biên dịch lại sổ tay. Một pha chưa xong khi còn một cổng đỏ.
5. **Báo cáo trung thực**: mỗi pha có một dòng trong mục 15 và, nếu có đo đạc, một báo cáo trong `plans/` (đặt tên theo quy ước ở `plans/README.md`, nội dung `bao-cao-pha-NN`) ghi cái đã đo và cái chưa đo.
6. **Không dùng `git stash`** trong lúc làm (đã từng làm mất trạng thái làm việc tạm thời); dùng nhánh hoặc commit nhỏ.

---

## 5. Các Quyết Định Cần Chốt Trước (Pha 0)

| # | Quyết định | Phương án | Đề xuất | Ảnh hưởng |
|---|---|---|---|---|
| Q1 | Tên và nơi đặt lớp vẽ chung | (a) `fastgeo-draw.sty` tách riêng; (b) thêm vào chính `fastgeo.sty` bằng khóa `\GeoSetup{draw=true}` | (a) | (a) giữ backend không phụ thuộc TikZ; cần đóng gói hai tệp. |
| Q2 | Các lệnh vẽ hiện có | (a) giữ trong `fastgeo.sty`, đọc theme nếu có; (b) chuyển hẳn sang `fastgeo-draw.sty`, `fastgeo.sty` giữ bí danh nạp tự động | (a) trước, cân nhắc (b) ở bản sau | (b) làm `fastgeo.sty` nhẹ hơn nhưng đổi hành vi nạp. |
| Q3 | Không gian tên kiểu TikZ | `/geo/<theme>/<phần tử>/...` (ví dụ `/geo/book/point/.style`) | như đề xuất | tránh va chạm giữa hai gói giao diện. |
| Q4 | Phạm vi theme | theo từng hình (`geofigure`) hay toàn tài liệu | theo từng hình, có theme mặc định toàn tài liệu | cho phép sách đổi theme giữa các hình. |
| Q5 | Giữ hay bỏ đăng ký toàn cục `id` giữa các hình | giữ; `geofigure` tự gọi `\GeoScopeBegin/End` | giữ | tên không được giải phóng: ghi rõ ở tài liệu (`docs/performance.md`). |
| Q6 | Hai theme mẫu có nằm trong kho này không | trong `examples/themes/` hoặc gói riêng | trong `examples/themes/` | để kiểm thử cơ chế; không phải sản phẩm phát hành. |

Hạn chót: Q1–Q4 chốt trước khi bắt đầu Pha 2; ghi lựa chọn vào mục 15.

---

## 6. Pha 0 — Mũi Khoan Thử Và Chốt Quyết Định

**Mục đích**: kiểm tra kiến trúc có vướng ở đâu **trước khi** viết gói mới, bằng một theme nháp chỉ dùng lệnh hiện có.

- [x] **0.1 Theme nháp `exam-bw`** (thang xám cho in): một tệp `plans/spike/spike_exam.sty và spike_book.sty` tự viết, chỉ dùng `\Geo...` công khai, `\tikzset`, `\GeoNum`; vẽ một hình mẫu (tam giác, đường tròn ngoại tiếp, đánh dấu góc, nhãn) với hai theme khác nhau trong một tài liệu. **Xong 2026-11-12**: báo cáo `02_2026-11-12_0826_bao-cao-pha-00.md`.
  - *Kiểm thử/đo*: biên dịch trên 3 engine; ghi lại **mọi chỗ vướng** (đặt tên kiểu, giá trị mặc định gõ cứng không đổi được, `nan`, preamble, nạp hai gói) vào báo cáo `bao-cao-pha-00` trong `plans/`, mỗi chỗ một dòng với bằng chứng.
  - *Hoàn thành khi*: danh sách vướng mắc được đối chiếu với mục 13 (xác nhận hoặc bổ sung).
- [x] **0.2 Đo nền**: chạy toàn bộ cổng chất lượng ở commit hiện tại, lưu kết quả làm mốc (số kiểm tra, số tài liệu golden, số trang sổ tay). **Xong 2026-11-12**: số liệu ở mục 15.
  - *Hoàn thành khi*: các con số được ghi ở mục 15.
- [x] **0.3 Chốt Q1–Q4** (mục 5) và ghi vào mục 15. **Đã chốt 2026-11-12** theo đúng các đề xuất của báo cáo Pha 0 (mục 7); Pha 0 đã đóng.

**Cổng Pha 0**: báo cáo 0.1 có; mục 15 có Q1–Q4. *Không đổi mã của gói.*

---

## 7. Pha 1 — Hợp Đồng Backend Ổn Định

**Mục đích**: người viết gói giao diện biết **chính xác** được dùng gì; fastgeo hứa không đổi nó trong cùng bản chính.

- [x] **1.1 Danh sách thuộc tính ổn định**: mục "Backend API" trong `docs/api-conventions.md`: các lệnh công khai được phép dùng, các thuộc tính đọc được của từng loại đối tượng (điểm, đường 2D/3D, đường tròn, mặt phẳng, scalar), quy ước `nan`, quy ước đơn vị (độ). **Xong 2026-11-12**: 14 loại, 94 thuộc tính; kiểm thử ngược đã làm.
  - *Kiểm thử*: `qa/test_backend_api.py` đọc danh sách từ tài liệu và, với mỗi thuộc tính, biên dịch một tài liệu nhỏ kiểm tra `\GeoVal{id.attr}` hữu hạn khi dữ liệu hợp lệ (red-first: thuộc tính nào thiếu hoặc khác tên sẽ làm kiểm thử đỏ ngay).
- [x] **1.2 `\GeoIfDefined{id}{then}{else}`** (và dạng `\GeoIfDefined{id.attr}{...}{...}`): đúng khi đối tượng tồn tại và thuộc tính hữu hạn; không cảnh báo. **Xong 2026-11-12**: `c18` 35 kiểm tra.
  - *Kiểm thử* (`tests/correctness/c18_ifdefined.tex`): đối tượng có, không có, thuộc tính `nan` (giao hai đường song song), thuộc tính không tồn tại, điểm 3D, scalar; mỗi ca kết quả đúng, **0 cảnh báo**.
- [x] **1.3 Kiểm bản**: tài liệu hóa `\usepackage{fastgeo}[2026/11/11]` và thêm `\GeoRequireVersion{2.4}` (lỗi rõ ràng khi bản cũ hơn). **Xong 2026-11-12**: `c19` 3 kiểm tra.
  - *Kiểm thử*: tài liệu yêu cầu bản cao hơn bản hiện tại phải cho đúng một lỗi có thông điệp nhắc cập nhật (kiểm bằng `@errors`).
- [x] **1.4 Lint ranh giới**: `qa/lint_frontend.py` quét các tệp gói giao diện (đường dẫn cấu hình được) và báo lỗi nếu thấy `__fastgeo` hoặc `\l__fastgeo` / `\g__fastgeo`. **Xong 2026-11-12**: `qa/lint_frontend.py` + `--self-test`.
  - *Kiểm thử*: tệp mẫu hợp lệ qua; tệp mẫu có `\__fastgeo_...` bị bắt (kiểm thử của chính lint).
- [x] **1.5 Tài liệu**: `COMMANDS.md` (nhóm 8), tài liệu API, sổ tay (`tools/reference_data.py`), `CHANGELOG.md`. **Xong 2026-11-12**.

**Cổng Pha 1**: mọi cổng chất lượng; golden **không đổi** (chỉ thêm lệnh).

---

## 8. Pha 2 — Gói Vẽ Chung `fastgeo-draw.sty`: Lõi

**Mục đích**: lệnh vẽ trung lập đọc đối tượng của fastgeo, an toàn với `nan`, cộng môi trường hình có phạm vi riêng.

- [x] **2.1 Khung gói**: `fastgeo-draw.sty` (nguồn trong `src/` hoặc `src-draw/` theo Q1), `\RequirePackage{fastgeo}[2026/11/11]` và `tikz`; `tools/assemble.lua` hỗ trợ nhiều tệp đầu ra nếu cần; `build.lua`/`l3build` đóng gói cả hai. **Xong 2026-11-12**: `fastgeo-draw.sty` viết tay một tệp (phương án R8); `build.lua` đóng gói cả hai; 4 tài liệu nạp, 0 lỗi/cảnh báo.
  - *Kiểm thử*: tài liệu rỗng nạp cả hai gói biên dịch không lỗi, không cảnh báo, trên 3 engine; nạp theo hai thứ tự (`fastgeo` trước hoặc sau `fastgeo-draw`) cho cùng kết quả.
- [x] **2.2 Môi trường `geofigure`**: bọc `tikzpicture`, gọi `\GeoScopeBegin/\GeoScopeEnd`, nhận khóa (`theme=`, `scale=`, các khóa TikZ chuyển tiếp). **Bổ sung từ Pha 0 (N3)**: `geofigure` phải lưu và khôi phục mọi khóa `\GeoSetup` mà hình hoặc theme đổi, vì `\GeoSetup` có hiệu lực toàn cục kể cả trong nhóm TeX; kiểm thử đỏ có sẵn: `plans/spike/p7_setup_leak.tex`. **Xong 2026-11-12**: cần thêm `\GeoSetupPush/Pop` vào backend (xem báo cáo Pha 2, mục 2); `d01_geofigure` 13 kiểm tra.
  - *Kiểm thử* (`tests/draw/d01_geofigure.tex`): hai hình liên tiếp cùng dùng id `A`, `B` với tọa độ khác nhau cho hai hình đúng (đọc được `\GeoVal{A.x}` của từng hình bên trong môi trường); ra ngoài môi trường đối tượng không còn đọc được.
- [x] **2.3 Lệnh vẽ trung lập**: `\GeoDrawPoint`, `\GeoDrawSegment`, `\GeoDrawLine`-mở rộng (đường thẳng qua `A,B` hoặc đối tượng đường), `\GeoDrawCircle`, `\GeoDrawArc`, `\GeoDrawPolygon`, `\GeoDrawLabel`; mỗi lệnh nhận `[khóa TikZ]` và danh sách đối tượng, **bỏ qua đối tượng không xác định với đúng một cảnh báo** (dùng `\GeoIfDefined`). **Xong 2026-11-12**: 7 lệnh; `qa/test_draw.py` 26 ca trên 3 engine; đặt tên `\GeoDrawStraight` cho đường thẳng-đối-tượng vì `\GeoDrawLine` đã có trong fastgeo.
  - *Kiểm thử* (`tests/draw/d02_primitives.tex`, red-first): với mỗi lệnh, ca hợp lệ (đếm số đường vẽ bằng cách chuyển PDF sang SVG như đã làm ở nhóm 11), ca đối tượng thiếu, ca `nan`, ca sai số lượng; kết quả: số cảnh báo đúng, **0 lỗi**, số đường vẽ đúng.
- [x] **2.4 Tài liệu** cho gói mới (một chương trong sổ tay, mục trong `COMMANDS.md` và tài liệu API). **Làm một phần 2026-11-12** (ô chưa đánh dấu): đã có `docs/fastgeo-draw-reference.md`, `COMMANDS.md` mục 14, tài liệu API cho hai lệnh backend, sổ tay cho hai lệnh backend, `CHANGELOG.md`; **chưa có chương trong sổ tay cho gói vẽ** (cần hạ tầng mini example/oracle cho hình vẽ), đề xuất làm ở Pha 6. **Xong nốt 2026-11-12 (Pha 6, nhiệm vụ 6.5)**: Phần V của sổ tay.

**Cổng Pha 2**: mọi cổng chất lượng; golden của tài liệu hiện có không đổi; bộ kiểm thử `tests/draw/` đạt trên 3 engine.

---

## 9. Pha 3 — Cơ Chế Theme

**Mục đích**: gói giao diện đổi kiểu vẽ mà không sửa lệnh, hai theme cùng tồn tại.

- [x] **3.1 Khai báo theme**: `\GeoDefineTheme{<tên>}{<khóa kiểu>}` đặt các kiểu TikZ trong `/geo/<tên>/...` cho các phần tử: `point`, `point label`, `segment`, `line`, `circle`, `arc`, `fill`, `angle mark`, `right angle mark`, `equal tick`, `leader`, `legend`; cho phép kế thừa (`inherits=<theme>`). **Bổ sung từ Pha 0 (N1)**: các kiểu hiện có `/tikz/geo point`, `geo primary`, `geo secondary`, `geo auxiliary`, `geo locus`, `geo aux point`, `geo locus point`, `geo-fill`, `geo-grid`, `geo-main`, `geo-nodes` (định nghĩa trong `\GeoActivateLayers` và `\GeoActivatePrintStyles`, trong đó `geo point` bị định nghĩa hai lần) giữ làm bí danh trỏ tới theme `default`; thêm lint "một kiểu một lần định nghĩa". **Xong 2026-11-12**: 20 phần tử, ba tầng chốt lúc định nghĩa, kiểu `/geo/<theme>/<phần tử>` và bí danh `geo primary`...; `qa/lint_styles.py`; bỏ định nghĩa `geo point` trùng.
  - *Kiểm thử*: theme thiếu phần tử rơi về theme cha rồi về theme mặc định `default` (có kiểm thử cho cả ba tầng).
- [x] **3.2 Chọn theme**: `\GeoTheme{<tên>}` (toàn tài liệu, từ điểm gọi trở đi) và khóa `theme=` của `geofigure` (chỉ trong hình). **Xong 2026-11-12**: `qa/test_theme.py` 13 ca đọc SVG (thay cho `d03_theme_scope.tex`).
  - *Kiểm thử* (`tests/draw/d03_theme_scope.tex`, red-first): hai hình liền nhau dùng hai theme khác nhau; kiểm bằng SVG rằng màu/độ dày nét đúng theo theme của từng hình và **không rò** sang hình sau; sau `geofigure` theme trở về theme toàn tài liệu.
- [x] **3.3 Theme `default`**: mô phỏng đúng giá trị gõ cứng hiện nay (xem mục 2) để Pha 4 giữ golden. Danh sách giá trị gõ cứng nằm ở báo cáo Pha 0, mục 5. **Xong 2026-11-12**: 9 giá trị so với `src/` bằng biểu thức chính quy (thay cho `d04_default_theme.tex`).
  - *Kiểm thử*: `tests/draw/d04_default_theme.tex` so từng giá trị kiểu của theme `default` với danh sách giá trị gõ cứng trong mã (danh sách này sinh bằng `grep` ở nhiệm vụ 0.1 và ghi vào báo cáo Pha 0).
- [x] **3.4 Va chạm tên**: hai gói giao diện cùng định nghĩa theme trùng tên → một cảnh báo (không đè âm thầm); khác tên → cùng tồn tại. **Làm một nửa 2026-11-12** (ô chưa đánh dấu): trùng tên trong cùng tài liệu được kiểm (một cảnh báo, giữ bản đầu); kiểm thử hai gói khác nhau chờ Pha 5. **Xong nốt 2026-11-12 (Pha 5)**: ba gói nạp chung 0 cảnh báo, theme trùng tên một cảnh báo và giữ bản đầu, thứ tự nạp không đổi trang.
  - *Kiểm thử*: tài liệu nạp hai gói mẫu (Pha 5) cùng lúc; đếm cảnh báo.
- [x] **3.5 Tài liệu**: danh sách phần tử và khóa theme; ví dụ định nghĩa theme. **Làm một phần 2026-11-12** (ô chưa đánh dấu): đã có `docs/fastgeo-draw-reference.md` (mục Theme), `COMMANDS.md`, `CHANGELOG.md`; chương sổ tay dời sang Pha 6. **Xong nốt (Pha 6)**: chương sổ tay.

**Cổng Pha 3**: mọi cổng chất lượng; golden không đổi.

---

## 10. Pha 4 — Chuyển Các Lệnh Vẽ Hiện Có Sang Đọc Theme

**Mục đích**: `\GeoMarkAngle`, `\GeoMarkRightAngle`, `\GeoMarkEqualSegments`, `\GeoDrawLine`, `\GeoAutoLabel`, `\GeoActivateLayers`, `\GeoPrintLegend`, `\GeoLocusPlot` lấy kiểu mặc định từ theme hiện hành khi có `fastgeo-draw`, vẫn dùng giá trị gõ cứng khi không có.

- [x] **4.1 Bắt giữ hành vi cũ**: golden hiện có là lưới an toàn; thêm `tests/draw/d05_legacy_defaults.tex` dùng mọi lệnh trên không theme, so pixel với PDF ghi trước khi sửa (đạt trước và sau). **Xong 2026-11-12**: `d05_legacy_defaults.tex` + SVG ghi trước khi sửa mã; `qa/test_legacy_defaults.py`.
- [x] **4.2 Từng lệnh một**: với mỗi lệnh, (i) kiểm thử đỏ "đổi theme thì kiểu mặc định đổi", (ii) sửa mã để đọc kiểu qua một hàm nội bộ duy nhất (`\__fastgeo_style:nn`) trả về giá trị theme hoặc giá trị cũ, (iii) kiểm thử xanh và golden không đổi. Thứ tự: `\GeoDrawLine`, `\GeoMarkRightAngle`, `\GeoMarkAngle`, `\GeoMarkEqualSegments`, `\GeoAutoLabel`, `\GeoActivateLayers`, `\GeoPrintLegend`, `\GeoLocusPlot`. **Xong 2026-11-12**: `\__fastgeo_style:nn`; 6 lệnh + hai lệnh `Activate`; kiểm thử đỏ-trước (ca B), tùy chọn ở lần gọi thắng (ca D).
  - *Kiểm thử*: tùy chọn ghi ở từng lần gọi vẫn **thắng** theme (kiểm thử riêng cho mỗi lệnh).
- [x] **4.3 `compat=2.3`**: `\GeoSetup{compat=2.3}` (đã có) giữ bỏ qua theme (kiểu cũ hoàn toàn) cho tài liệu đã dựa vào kiểu cũ; kiểm thử một tài liệu có theme bị bỏ qua trong chế độ này. **Xong 2026-11-12, đổi cách làm**: `compat=2.3` là mặc định nên không thể bỏ qua theme; thay bằng khóa `themes` (`compat=2.1/2.2` đặt false), ca C.
- [x] **4.4 Tài liệu**: bảng "lệnh nào đọc phần tử theme nào", `UPGRADING.md` (không đổi hành vi nếu không chọn theme). **Xong 2026-11-12**: bảng trong `docs/fastgeo-draw-reference.md`, `UPGRADING.md`, API, `COMMANDS.md`, `CHANGELOG.md`.

**Cổng Pha 4**: mọi cổng chất lượng; **golden của toàn bộ ví dụ không đổi một pixel**; `qa/release_diff.py` không thêm tài liệu thay đổi so với mốc ở nhiệm vụ 0.2.

---

## 11. Pha 5 — Hai Gói Giao Diện Mẫu Và Khuôn Mẫu Cho Gói Của Bạn

**Mục đích**: chứng minh cơ chế bằng hai gói thật và để bạn chép làm gói của mình.

- [x] **5.1 `examples/themes/fastgeo-theme-book.sty`**: kiểu sách (màu, nét mảnh, nhãn serif, góc có cung đôi). **Xong 2026-11-12**.
- [x] **5.2 `examples/themes/fastgeo-theme-exam.sty`**: kiểu đề thi (thang xám, nét đậm, không tô màu, nhãn cỡ lớn). **Xong 2026-11-12**: `qa/test_theme_packages.py` đọc SVG, mọi màu r=g=b (thay cho `d07_print_safe.tex`).
- [x] **5.3 Khuôn mẫu `examples/themes/TEMPLATE-theme.sty`** có chú thích: nạp `fastgeo-draw`, `\GeoDefineTheme`, đặt mặc định, **chỉ API công khai**. **Xong 2026-11-12**: tự nó biên dịch được; `d06_two_themes` (qa.py) và `qa/test_theme_packages.py` ×3 engine, 0 cảnh báo.
  - *Kiểm thử cho 5.1–5.3* (`tests/draw/d06_two_themes.tex`): một tài liệu nạp cả hai gói, hai hình cùng cấu hình, hai theme; biên dịch sạch trên 3 engine, **0 cảnh báo**; golden ghi lại cho từng hình; lint ranh giới (nhiệm vụ 1.4) qua trên cả ba tệp `.sty`.
  - *Kiểm thử bổ sung*: `tests/draw/d07_print_safe.tex` kiểm theme `exam` không dùng màu (mọi màu nét/tô quy về thang xám: đọc SVG, kiểm `r=g=b`).
- [x] **5.4 Một ví dụ đầy đủ** `examples/themes/demo_two_styles.tex` hiển thị cùng một bài toán (ví dụ USAMO 2025 bài 4) theo hai theme, in mã nguồn đầy đủ trong PDF như các ví dụ trước. **Xong 2026-11-12**: `demo_two_styles.tex` (3 trang) + golden; một tệp hình, hai theme.

**Cổng Pha 5**: mọi cổng chất lượng; golden mới cho `d06`/`demo_two_styles`.

---

## 12. Pha 6 — Tương Thích, Đóng Gói, Tài Liệu, Phát Hành

- [x] **6.1 Ma trận nạp gói**: nạp `fastgeo-draw` cùng `tcolorbox`, `tikz` với các thư viện hay dùng (`calc`, `arrows.meta`, `intersections`, `decorations`), `babel[vietnamese]`, `fontspec` (XeLaTeX/LuaLaTeX), `hyperref`; mỗi tổ hợp một tài liệu trong `qa/matrix_draw.py` (giống `qa/matrix.py`), kết quả biên dịch sạch. **Xong 2026-11-12**: `qa/matrix_draw.py`, 75 ô đạt, 0 bỏ qua.
- [x] **6.2 Thứ tự nạp và xung đột tùy chọn**: nạp `tikz` trước/sau `fastgeo-draw`; `preamble-commands=true` cùng gói giao diện; hai gói giao diện nạp theo hai thứ tự; kiểm thử cả ba (kết quả giống nhau). **Xong 2026-11-12**: sáu thứ tự, hai gói, `preamble-commands` trước/sau cùng trang; R6 qua `qa/test_preamble_vmo.py` (khóa sau định nghĩa: đạt; trước: lỗi như tài liệu).
- [x] **6.3 Phiên bản TeX Live cũ**: ghi rõ phạm vi thử (hiện chỉ TeX Live 2025); thử thêm nếu có sẵn bản khác, nếu không thì **ghi chưa thử** vào `docs/compatibility.md`. **Xong 2026-11-12 (ghi chưa thử)**: chỉ có TeX Live 2025; ghi trong `docs/compatibility.md`.
- [x] **6.4 Đóng gói**: `l3build ctan` tạo gói có cả `fastgeo.sty` và `fastgeo-draw.sty`; kiểm thử `l3build check` cho cả hai. **Xong 2026-11-12**: `l3build ctan` có cả hai `.sty`; kiểm thử `l3build` `fastgeo-draw-001-theme`.
- [x] **6.5 Tài liệu người dùng**: một chương "Viết gói giao diện cho fastgeo" trong sổ tay (theo khuôn mẫu 5.3, hợp đồng Pha 1, cách tránh sáu trở ngại ở mục 13). **Xong 2026-11-12**: Phần V của sổ tay (`style-package.tex`), 134 trang.
- [x] **6.6 Phát hành 2.4.0**: `src/VERSION`, `CHANGELOG.md`, `UPGRADING.md`, báo cáo cuối `bao-cao-cuoi` trong `plans/` (cái đã đo, cái chưa đo). **Xong 2026-11-12**: 2.4.0; báo cáo cuối `08_2026-11-12_1216_bao-cao-cuoi.md`.

**Cổng cuối**: mọi cổng chất lượng; ma trận nạp xanh; golden của ví dụ cũ không đổi; mục 15 đủ.

---

## 13. Rủi Ro Và Những Điều Kế Hoạch Chưa Kiểm Chứng

| # | Rủi ro / giả định | Cách giảm | Pha |
|---|---|---|---|
| R1 | **Trạng thái toàn cục**: `\GeoScopeEnd` không giải phóng tên; nhiều hình dùng chung id làm đầy bộ nhớ tên | `geofigure` luôn dùng scope; tài liệu khuyên dùng lại id; đo bộ nhớ ở Pha 6 | 2, 6 |
| R2 | `nan` làm TikZ dừng nếu gói giao diện tự vẽ | `\GeoIfDefined` (1.2), lệnh vẽ trung lập (2.3), lint cảnh báo dùng `\GeoNum` trực tiếp trong tệp mẫu | 1, 2 |
| R3 | Giá trị mặc định gõ cứng khó đổi | Pha 4 (hàm kiểu duy nhất); nếu quá nhiều chỗ, chốt Q2(b) | 4 |
| R4 | Hai gói giao diện giẫm kiểu TikZ | không gian tên riêng (Q3), cảnh báo trùng tên (3.4) | 3 |
| R5 | Lệnh vỏ bọc chỉ có ở `\begin{document}` | gói giao diện không dùng chúng ở preamble; ghi trong hợp đồng; thử `preamble-commands` ở 6.2 | 1, 6 |
| R6 | Ví dụ cũ tự định nghĩa lại lệnh vỏ bọc, xung đột khi bật `preamble-commands` | kiểm thử riêng ở 6.2 với các ví dụ VMO | 6 |
| R7 | Đổi mã vẽ làm đổi pixel của hình cũ | golden là cổng của mọi pha; `d05` bắt giữ trước | 4 |
| R8 | Đóng gói hai tệp `.sty` trong `l3build`/`tools/assemble.lua` hiện chỉ sinh một tệp | thử ở 2.1; nếu khó, đặt `fastgeo-draw.sty` viết tay (không sinh từ nhiều phần) | 2, 6 |
| R9 | **Chưa đo**: chi phí biên dịch của `geofigure` + theme với tài liệu nhiều hình (sách) | đo ở Pha 6 bằng tài liệu 100 hình; nếu quá chậm, ghi và tối ưu | 6 |
| R10 | **Chưa đo**: hành vi trên TeX Live cũ hơn 2025 và trên macOS/Linux (mọi kiểm thử đến nay chạy trên Windows) | ghi rõ "chưa thử" nếu không có môi trường | 6 |
| R11 | **Chưa kiểm**: số lệnh vẽ thực sự cần theme (danh sách ở Pha 4 là từ đọc mã, chưa phải từ nhu cầu thật của gói sách/đề thi của bạn) | Pha 0.1 dùng gói của bạn nếu có thể; điều chỉnh danh sách phần tử theme ở 3.1 theo nhu cầu thật | 0, 3 |
| R12 | **Đã xác nhận ở Pha 0 (N1)**: kiểu `/tikz/geo ...` toàn cục đã tồn tại và bị định nghĩa trùng giữa `\GeoActivateLayers` và `\GeoActivatePrintStyles` | bí danh trỏ tới theme `default`, lint một-định-nghĩa | 3, 4 |
| R13 | **Đã xác nhận ở Pha 0 (N3)**: `\GeoSetup` toàn cục kể cả trong nhóm, nên theme/hình này làm đổi hình khác | `geofigure` lưu/khôi phục khóa; kiểm thử rò rỉ | 2 |

---

## 14. Thứ Tự, Phụ Thuộc, Tiêu Chí Hoàn Thành

```
Pha 0 ──► Pha 1 ──► Pha 2 ──► Pha 3 ──► Pha 4 ──► Pha 5 ──► Pha 6
 (spike)  (hợp đồng) (lõi vẽ)  (theme)  (chuyển)   (mẫu)   (phát hành)
```

| Pha | Phụ thuộc | Độ lớn ước lượng | Đổi mã `fastgeo.sty`? |
|---|---|---|---|
| 0 | — | nhỏ | không |
| 1 | 0 | vừa | thêm lệnh (`\GeoIfDefined`, `\GeoRequireVersion`) |
| 2 | 1, Q1 | lớn | không (gói mới) |
| 3 | 2, Q3, Q4 | vừa | không |
| 4 | 3 | lớn nhất (rủi ro đổi pixel) | có (đọc theme) |
| 5 | 3 (4 cho kiểu mặc định của lệnh cũ) | vừa | không |
| 6 | 5 | vừa | phát hành |

**Tiêu chí hoàn thành chung** (mọi mục dưới đây phải đúng):

1. Tài liệu viết cho 2.3.0 không chọn theme biên dịch cho **cùng PDF** (golden không đổi).
2. Hai gói giao diện mẫu nạp cùng nhau cho hai kiểu vẽ khác nhau, **0 cảnh báo, 0 lỗi** trên 3 engine.
3. Lint ranh giới qua trên mọi gói giao diện mẫu; không có `__fastgeo` ngoài `fastgeo.sty`.
4. `\GeoIfDefined` và các lệnh vẽ trung lập không bao giờ làm TikZ dừng vì `nan` (kiểm thử `d02`).
5. Các cổng chất lượng của mục 4 xanh ở commit cuối; số liệu so với mốc 0.2 ghi trong mục 15.
6. Tài liệu: sổ tay có chương "Viết gói giao diện", `COMMANDS.md` và tài liệu API cập nhật, `CHANGELOG.md`/`UPGRADING.md` đủ.

---

## 15. Nhật Ký Thực Hiện

| Ngày | Pha / nhiệm vụ | Kết quả | Ghi chú |
|---|---|---|---|
| 2026-11-12 | Lập kế hoạch | tệp này | chưa làm pha nào |
| 2026-11-12 | Q1–Q4 | **ĐÃ CHỐT** (bạn xác nhận): Q1 gói riêng `fastgeo-draw.sty`; Q2 giữ lệnh vẽ cũ trong `fastgeo.sty`, đọc theme nếu có; Q3 `/geo/<tên>/...`, kiểu cũ `/tikz/geo ...` giữ làm bí danh; Q4 theme theo từng hình, có mặc định toàn tài liệu | Pha 0 đóng |
| 2026-11-12 | Mốc 0.2 | commit `3b26364`: 2669 kiểm tra/engine ×3; golden 97 tài liệu; `l3build check` đạt; matrix 51/51; release_diff 52/55 giống hệt; acceptance 0 lỗi; sổ tay 132 trang; 122 lệnh `\Geo...`; 17 tệp ví dụ/kiểm thử dùng lệnh vẽ | đây là mốc để so ở Pha 4 và Pha 6 |
| 2026-11-12 | 0.1 mũi khoan | 8 phép thử × 3 engine; xác nhận R1, R2, R5; phát hiện N1, N2, N3 | báo cáo `02_2026-11-12_0826_bao-cao-pha-00.md` |
| 2026-11-12 | Pha 1 | **xong**: `\GeoIfDefined`, `\GeoRequireVersion`, hợp đồng Backend API (14 loại, 94 thuộc tính), `qa/test_backend_api.py`, `qa/lint_frontend.py`; 2707 kiểm tra/engine ×3; golden 97 không đổi; l3build, matrix 51/51, release_diff 52/55, acceptance 0 lỗi; sổ tay 132 trang; 124 lệnh | báo cáo `03_2026-11-12_0854_bao-cao-pha-01.md`; chưa commit |
| 2026-11-12 | Pha 2 | **xong, trừ chương sổ tay**: `fastgeo-draw.sty` 0.1.0 (`geofigure` + 7 lệnh vẽ), `\GeoSetupPush/Pop` (backend); 2746 kiểm tra/engine ×3; `test_draw.py` 26 ca ×3; golden 97 không đổi; l3build, matrix 51/51, release_diff 52/55, acceptance 0 lỗi; sổ tay 132 trang; 126 lệnh | báo cáo `04_2026-11-12_1016_bao-cao-pha-02.md`; chưa commit |
| 2026-11-12 | Pha 3 | **xong, trừ 3.4 (hai gói) và chương sổ tay**: `fastgeo-draw.sty` 0.2.0 (`\GeoDefineTheme`, `\GeoTheme`, `\GeoThemeStyle`, `theme=`); 2764 kiểm tra/engine ×3; `test_theme.py` 13 ca + 9 giá trị ×3; golden 97 không đổi; l3build, matrix 51/51, release_diff 52/55, acceptance 0 lỗi; sổ tay 132 trang | báo cáo `05_2026-11-12_1044_bao-cao-pha-03.md`; chưa commit |
| 2026-11-12 | Pha 4 | **xong**: `\__fastgeo_style:nn`; 6 lệnh vẽ + `\GeoActivateLayers/PrintStyles` đọc theme; khóa `themes` (thay cho ý `compat=2.3` bỏ qua theme); 2764 kiểm tra/engine ×3; `test_legacy_defaults` A–F ×3; golden 97 không đổi; l3build, matrix 51/51, release_diff 52/55, acceptance 0 lỗi; sổ tay 132 trang | báo cáo `06_2026-11-12_1103_bao-cao-pha-04.md`; chưa commit |
| 2026-11-12 | Pha 5 | **xong**: `examples/themes/` (gói `book`, gói `exam`, `TEMPLATE-theme.sty`, `demo_two_styles`); 3.4 kiểm nốt; 2772 kiểm tra/engine ×3; `test_theme_packages` ×3 (exam chỉ thang xám qua SVG, thứ tự nạp, trùng tên); golden 98 giống hệt (thêm demo); l3build, matrix 51/51, release_diff 52/55, acceptance 0 lỗi; sổ tay 132 trang | báo cáo `07_2026-11-12_1127_bao-cao-pha-05.md`; chưa commit |
| 2026-11-12 | Pha 6 | **xong**: 2.4.0; `matrix_draw` 75/75; `test_preamble_vmo`; đóng gói và `l3build` mới; Phần V sổ tay (134 trang); đo 100 hình (`perf_draw`); 2772 kiểm tra/engine ×3; golden 97 giống hệt + `01-values` đổi dòng phiên bản; matrix 51/51, release_diff 52/55, acceptance 0 lỗi | báo cáo `08_2026-11-12_1216_bao-cao-cuoi.md`; chưa commit |
