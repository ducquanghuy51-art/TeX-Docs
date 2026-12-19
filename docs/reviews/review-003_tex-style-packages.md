# Review 003: Cấu trúc và mức đồng bộ của `TeX-Style Packages`

> **Trạng thái: đã đóng (2026-12-19).** Thư viện mới `Library/` thay 14 dự án được rà soát ở đây ([review-008](review-008_style-p4.md)).

> Ngày: 2026-12-19. Phạm vi: 14 dự án `book-01` → `book-14` trong `TeX Packages/TeX-Style Packages/Book/`.
> **Về tên gọi:** yêu cầu ghi "TeX-Interface Packages", repo không có thư mục này. Báo cáo hiểu đó là `TeX-Style Packages` (nhóm gói giao diện, trình bày). Nhóm Compute xem [review-002](review-002_tex-compute-packages.md).
> Phương pháp: **phân tích tĩnh** (liệt kê tệp, đọc mã, đếm theo mẫu). **Chưa biên dịch, chưa chạy test hay công cụ kiểm tra Python.**
> Số đếm lấy bằng biểu thức chính quy, chỉ dùng để so sánh tương đối.

## 0. Tóm tắt

| Mặt | Mức đồng bộ | Nhận định |
| :--- | :--- | :--- |
| Thư mục cấp 1 | Cao | 14/14 có cùng 7 thư mục và 5 tệp gốc |
| Nội dung trong thư mục | Thấp | Quy ước đặt tên, độ đầy của `tests/`, `docs/`, `reviews/` rất khác nhau |
| `src/` | Thấp | Từ một tệp 228 KB đến hơn 25 module |
| Ngôn ngữ, cú pháp | Thấp | Trộn LaTeX2e cổ điển và expl3; 4 cơ chế tùy chọn |
| Engine TeX | Trung bình thấp | Đa số LuaLaTeX, nhưng mức hỗ trợ engine khác nhau |
| API công khai | Thấp | Mỗi gói một tiền tố; API thống nhất `\Book...` mới có ở 3/14 |

### Vấn đề cần xử lý trước

| # | Mức | Vấn đề |
| :--- | :--- | :--- |
| 1 | **Cao** | `sync-packages.mjs` chỉ chép tệp nằm trực tiếp trong `src/`, bỏ `modules/`, `lua/`, `def/` |
| 2 | **Cao** | `tools/check_structure.py` không tìm thấy dự án nào, nên luôn báo đạt |
| 3 | Trung bình | `book-12` mặc định đọc `data/toc-data.tex`, nhưng tệp nằm ở `src/def/` |
| 4 | Trung bình | `.latexmkrc` giống nhau ép LuaLaTeX, kể cả `book-01` vốn viết cho pdfLaTeX |

## 1. Cấu trúc thư mục các gói

### 1.1 Phân nhóm

| Nhóm | Dự án (gói hoặc lớp) |
| :--- | :--- |
| `01-university-stem-textbooks` | 01 `stewartvn`, 08 `pearson_physics`, 09 `calcet` |
| `02-curriculum-textbooks` | 02 `pearson-cp1`, 10 `alevelpm1`, 11 `ib-physics`, 12 `igcsemath`, 13 `mcs`, 14 `igcsebook` |
| `03-olympiad-monographs` | 06 `vnolympiad` |
| `04-exam-and-solution-books` | 03 `vnsolmanual`, 04 `vnthptbook`, 05 `olympiadbook` |
| `05-cornell-notebooks` | 07 `cornellnote` |

Ngoài ra có `_template-book-project/`, `tools/` và `TeX-Style Packages/Test/Test_Audino/`.

### 1.2 Điểm đồng bộ

- 14/14 có `.gitattributes`, `.gitignore`, `.latexmkrc`, `CHANGELOG.md`, `README.md`.
- 14/14 có `design/ docs/ examples/ plans/ reviews/ src/ tests/`.
- `.gitignore` và `.latexmkrc` giống nhau ở cả 14 dự án; `.gitattributes` giống ở 12/14.
- 14/14 có `docs/api-reference.md`.

### 1.3 Điểm lệch

| Nội dung | Hiện trạng |
| :--- | :--- |
| Tên thư mục | `book-11-...- claude` có khoảng trắng (trái quy ước); `book-13-...-claude` mang hậu tố công cụ |
| Tệp gốc thừa | Chỉ `book-03` có `LICENSE`; 13 dự án còn lại không có giấy phép |
| `docs/user-guide.md` | Có ở 01, 03, 04, 05, 06, 10, 13; không có ở 7 dự án còn lại |
| `docs/` phình | `book-08` có 25 tệp |
| Tên tệp `design/` | `design_NN_...` (08, 14), `master_spec_scl_...` (09), `PartNN_...` (11), `..._phanN` (10, 12), tên viết hoa (02), trống (01, 03–07) |
| Tên tệp `plans/`, `reviews/` | `plan-NNN_...`, `NN_ngày_...`, `REMEDIATION-PLAN-...`, `DanhGia_...` |
| Đặt nhầm chỗ | `book-14` để blueprint triển khai trong cả `design/` và `plans/` |
| `reviews/` phình | `book-04` 3.268 tệp, `book-02` 721 tệp (ảnh và dữ liệu kiểm tra) |
| Ví dụ PDF | `book-12` chưa có `examples/showcase.pdf` |
| Quản lý Git | Tài liệu chuẩn bắt buộc mỗi dự án có `.git/`; thực tế dùng chung monorepo (đúng theo `AGENTS.md` gốc) |
| `build/`, `raw/` | Chuẩn yêu cầu tồn tại; bị `.gitignore` gốc loại nên không có trong repo |

Trong `Book/` có 1.618 tệp PDF/PNG được Git theo dõi trên tổng số 6.768 tệp.

### 1.4 Kiểm thử

| Dự án | `tests/cases` | `tests/expected` | Tệp trong `tests/scripts` (mô tả) |
| :--- | ---: | ---: | :--- |
| 01 | 135 | 0 | Có, chủ yếu kiểm tra tổ chức lại mã |
| 02 | 0 | 133 | Một script build |
| 03 | 7 | 10 | Có, gồm `build.lua` |
| 04 | 200 | 0 | Có |
| 05 | 0 | 0 | `run_tests.py` |
| 06 | 0 | 2 | Có |
| 07 | 37 | 16 | Không |
| 08 | 0 | 0 | Có |
| 09 | 111 | 39 | Có |
| 10 | 16 | 0 | Không |
| 11 | 144 | 0 | 54 tệp |
| 12 | 22 | 3 | Có |
| 13 | 16 | 0 | Có |
| 14 | 16 | 13 | Có |

Không có lệnh chạy test chung cho cả 14 dự án. Số tệp không nói lên độ phủ.

### 1.5 Công cụ kiểm tra cấu trúc bị hỏng

`tools/check_structure.py` chỉ tìm `book-*` trực tiếp dưới `Book/`, trong khi dự án đã chuyển vào 5 thư mục nhóm. Theo mã, kết quả sẽ là "0/0 đạt chuẩn" với mã thoát 0. Công cụ cũng còn đòi `.git/`, `build/`, `raw/`, nên nếu chỉ sửa phần tìm dự án thì cả 14 dự án sẽ bị cảnh báo. `tools/package_release.py` nhận đường dẫn tương đối với `Book/`, nên phải truyền cả thư mục nhóm.

Các tài liệu chuẩn hóa ở gốc `Book/` còn trỏ tới đường dẫn cũ `d:\1. TexLive Wrapper\...`.

**Đánh giá:** khung cấp 1 đồng bộ tốt; bên trong khung chưa được chuẩn hóa.

## 2. Cấu trúc thư mục `src/`

### 2.1 Hiện trạng

| Dự án | Điểm vào | `modules/` | `lua/` | `def/` | Kiểu tổ chức |
| :--- | :--- | ---: | ---: | ---: | :--- |
| 01 | `stewartvn.sty` (151 KB) | 1 | 0 | 0 | Nguyên khối + adapter |
| 02 | `pearson-cp1.sty`, `.cls` | 8 `cp-*` | 0 | 0 | Tệp ghép sinh từ module |
| 03 | `vnsolmanual.sty` (131 KB) | 0 | 0 | 0 | Nguyên khối |
| 04 | `vnthptbook.sty` (vỏ) | 9 `.code.tex` | 0 | 0 | Module, nạp bằng `\input` |
| 05 | `olympiadbook.sty` (87 KB) | 0 | 0 | 0 | Nguyên khối |
| 06 | `vnolympiad.sty`, `-geo.sty` | 0 | 0 | 0 | Hai tệp |
| 07 | `cornellnote.sty` (228 KB) | 0 | 0 | 0 | Nguyên khối |
| 08 | `pearson_physics_tokens.sty` | 3 | 0 | 0 | Không có điểm vào mang tên gói |
| 09 | `calcet.cls` | 18 | 0 | 0 | Lớp + module |
| 10 | `alevelpm1.cls` | 13 | 3 | 0 | Lớp + module + Lua |
| 11 | `ib-physics.cls` | 21 | 0 | 0 | Lớp + module |
| 12 | `igcsemath.cls` | 18 | 1 | 2 `.tex` | Lớp + module + Lua |
| 13 | `mcs.cls` | 10 | 0 | 3 `.def` | Lớp + module + cấu hình |
| 14 | `igcsebook.cls` | 25 | 5 `.lua` + 4 `.py` | 2 `.def` | Lớp + module + Lua |

Phần lớn gói chia module có lớp `tokens` → `fonts`/`layout` → thành phần sư phạm. Đây là mẫu chung rõ nhất, nhưng tên module không thống nhất (`boxes`, `exercise`, `exercises`, `questions`).

### 2.2 Tệp đặt sai chỗ trong `src/`

- `book-08`: `src/` chứa tệp thử `qg_phase*.tex`, PDF kết quả và `PHASE5_AUDIT_REPORT.md`; thêm `figures/*.tikz` là nội dung sách.
- `book-12`: `assets/` chứa script Python sinh đồ họa và PDF đầu ra; `def/` chứa dữ liệu mục lục của một cuốn sách.
- `book-14`: `lua/` chứa script Python kiểm tra (`check_log.py`, `visual_diff.py`...), nên ở `tests/scripts/`.
- Nhiều dự án giữ `modules/`, `lua/`, `def/`, `assets/` chỉ có `.gitkeep`.

### 2.3 Lỗi đồng bộ sang `~/.fasttex/packages`

`collectStylePackages` gọi `listPackageFiles(srcDir)`, hàm này không đệ quy. Sau khi đồng bộ:

| Dự án | Phần bị thiếu |
| :--- | :--- |
| 01, 04, 08, 09, 11 | `modules/` |
| 10 | `modules/`, `lua/` |
| 12 | `modules/`, `lua/`, `def/` |
| 13 | `modules/`, `def/` |
| 14 | `modules/`, `lua/`, `def/` |

Như vậy **9/14 gói thiếu tệp**. `book-02` không bị ảnh hưởng: `pearson-cp1.sty` là bản ghép sinh từ `modules/` bằng `tests/scripts/build-sty.ps1`, lúc cài không cần các mô-đun (đính chính sau khi đo, xem plan-002). Dữ liệu `.tex` thường (không phải `.code.tex`) cũng bị bộ lọc bỏ qua.

`book-06` còn cần `fastgeo-draw.sty`, nằm trong `GeoCompute/drivers/`. Lỗi này nêu ở review-002, mục 2.2. Trong lúc lập báo cáo, `sync-packages.mjs` có thay đổi chưa commit để chép thêm `drivers/` của nhóm Compute; thay đổi đó **không** sửa phần đồng bộ nhóm Style và chưa được chạy thử.

Đây là suy luận từ mã, **cần xác nhận** bằng cách đồng bộ vào thư mục tạm (`--dest`) rồi biên dịch.

### 2.4 Đường dẫn dữ liệu ở `book-12`

`igcse-frontmatter.sty` đặt `\igcTOCData` là `data/toc-data.tex`, còn tệp thực nằm ở `src/def/toc-data.tex` và không có thư mục `data/`. Gọi `\igcTOC` mà không định nghĩa lại đường dẫn sẽ lỗi thiếu tệp.

**Đánh giá:** đây là mặt có rủi ro phát hành cao nhất.

## 3. Cú pháp, ngôn ngữ, engine tính toán

### 3.1 Ngôn ngữ và cách định nghĩa lệnh

| Dự án | Kiểu chính | `\NewDocument...` | `\newcommand` và tương tự | `\def` và biến thể | Cơ chế tùy chọn |
| :--- | :--- | ---: | ---: | ---: | :--- |
| 01 | LaTeX2e | 50 | 220 | 244 | `kvoptions`, `\DeclareOption` |
| 02 | LaTeX2e | 90 | 106 | 20 | `kvoptions`, `\DeclareOption` |
| 03 | LaTeX2e | 0 | 288 | 233 | `pgfkeys` |
| 04 | LaTeX2e, ít expl3 | 13 | 370 | 229 | `kvoptions` |
| 05 | LaTeX2e, ít expl3 | 12 | 133 | 239 | `kvoptions` |
| 06 | Trộn expl3 | 71 | 149 | 49 | `l3keys` |
| 07 | expl3 | 33 | 79 | 48 | `l3keys` |
| 08 | LaTeX2e | 10 | 178 | 65 | `\DeclareOption` |
| 09 | LaTeX2e | 41 | 242 | 315 | `\DeclareOption` |
| 10 | Trộn expl3 | 25 | 159 | 117 | `l3keys` |
| 11 | LaTeX2e | 48 | 328 | 318 | `keyval`, `\DeclareOption` |
| 12 | Trộn expl3 | 54 | 222 | 194 | `l3keys` |
| 13 | Trộn expl3 | 26 | 116 | 149 | `l3keys` |
| 14 | **expl3** | 76 | 7 | 11 | `l3keys` |

Chỉ `book-14` viết gần như thuần expl3. `book-07` khai báo bằng `\ProvidesExplPackage` nhưng vẫn còn nhiều lệnh kiểu cũ. Khác với nhóm Compute, nhóm này không có quy tắc chung bắt buộc expl3, và thư mục không có `AGENTS.md`.

### 3.2 API công khai

- Tiền tố riêng cho từng gói: `\st`, `\cp`, `\sm`, `\vnthpt`, `\olymp`, `\Cornell`, `\PT`, `\calcet`, `\apm`, `\ib`, `\igc`, `\mcs`, `\Igm`. Một số gói còn xuất lệnh không tiền tố (05, 09, 12, 14), dễ xung đột.
- `UNIFIED-API-SPEC.md` mô tả bộ `\Book...` / `Book...`. Adapter `*-unified-api.sty` mới có ở `book-01`, `09`, `14`.
- Có adapter không đảm bảo hành vi giống nhau. Ví dụ adapter `book-01` nhận khóa `theme` rồi bỏ qua. Chưa biên dịch để so sánh ba bản.

### 3.3 Engine TeX

| Dự án | pdfLaTeX | XeLaTeX | LuaLaTeX | Căn cứ trong mã |
| :--- | :---: | :---: | :---: | :--- |
| 01 | Có | ? | ? | `inputenc`/T5, `mathptmx`; không có nhánh engine; PDF mẫu dựng bằng pdfTeX |
| 02 | Có (dự phòng) | Có | Có | Nhánh `\ifluatex`/`\ifxetex` |
| 03 | Có | Có | Có | Dò `\directlua`, `\XeTeXversion` |
| 04 | Có | Có | Có | Nhánh `\ifPDFTeX` |
| 05 | Có | Có | Có | Nhánh `iftex` |
| 06 | Có | Có | Có | `\sys_if_engine_...` |
| 07 | Có | ? | Có | Nhánh riêng cho pdfTeX |
| 08 | Hạn chế | Có | Có | Báo lỗi với pdfTeX trừ khi bật tùy chọn cho phép |
| 09 | Không | Có | Có | `\ClassError` |
| 10 | Không | Không | Chỉ | `\directlua`, `luaotfload`; **không có kiểm tra báo lỗi rõ** |
| 11 | Không | Có | Có | `\ifPDFTeX` báo lỗi |
| 12 | Không | Không | Chỉ | `\ClassError` |
| 13 | Không | Không | Chỉ | `\RequireLuaTeX` |
| 14 | Không | Không | Chỉ | `\msg_fatal:nn` |

Dấu `?` là chưa đủ căn cứ từ mã. "Có" nghĩa là mã có đường đi cho engine đó, chưa phải đã biên dịch thành công.

`.latexmkrc` của cả 14 dự án đặt `$pdf_mode = 4` (LuaLaTeX). Vì vậy chạy `latexmk` ở `book-01` sẽ dùng engine khác với engine đã dựng PDF mẫu. PDF mẫu của 12 dự án còn lại (trừ `book-12` chưa có) đều dựng bằng LuaHBTeX, TeX Live 2025.

### 3.4 Engine tính toán

Các gói này là gói trình bày; không gói nào có lõi số riêng (số lớn, phân số chính xác). Tính toán chủ yếu phục vụ dàn trang và vẽ.

| Công cụ | Dùng nhiều ở | Mục đích |
| :--- | :--- | :--- |
| `\dimexpr`, `calc` | 12, 14, 10, 11, 13 | Kích thước, khoảng cách |
| `\fpeval`, `l3fp` | 07, 14, 09 | Tọa độ TikZ, vị trí trên trang |
| `pgfmath` | 03, 13 | Tính trong hình vẽ |
| `pgfplots` | 06, 11 | Đồ thị |
| Lua | 10 (đo chữ, xuất token), 12 (xếp ghi chú lề), 14 (đường coverage, callout, chỉ mục) | Xử lý ở cấp trang |

- Cùng loại việc nhưng mỗi gói một cách: ghi chú lề dùng Lua ở 12 và 14, dùng gói TeX (`marginnote`, `marginfix`) ở nơi khác; hộp dùng `tcolorbox` ở đa số nhưng `book-14` tự vẽ.
- Liên kết với nhóm Compute rất ít: chỉ `book-06` nạp `fastgeo-draw` (tùy chọn `geo`); `book-07` chỉ dùng trong ví dụ.
- Không phát hiện gói nào cần shell escape trong mã LaTeX.

### 3.5 Khai báo phiên bản

| Dự án | Phiên bản | Ngày | Dự án | Phiên bản | Ngày |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 01 | 4.11 | 2026/11/04 | 08 | 1.1 | 2026/11/27 |
| 02 | không ghi | 2026/11/05 | 09 | 0.1.0 | 2026/11/26 |
| 03 | 1.3 | 2026/11/16 | 10 | 0.1 | 2026/11/27 |
| 04 | 3.1 | 2026/11/03 | 11 | 1.0 | 2026-11-28 |
| 05 | 2.1 | 2026/11/09 | 12 | 0.1 | 2026-11-27 |
| 06 | 3.1.1 | 2026/11/16 | 13 | 0.1 | 2026/11/29 |
| 07 | 3.0 | 2026/11/17 | 14 | 1.0 | 2026-11-28 |

Định dạng ngày lẫn `/` và `-`. Định dạng `CHANGELOG.md` cũng khác nhau; `book-11` chưa có mục phiên bản cấp 2.

**Đánh giá:** đồng bộ thấp. Điều này một phần hợp lý vì mỗi gói có thiết kế riêng, nhưng cơ chế tùy chọn, khai báo engine và phiên bản nên thống nhất.

## 4. Đề xuất theo thứ tự ưu tiên

| Ưu tiên | Việc | Tiêu chí hoàn thành |
| :--- | :--- | :--- |
| P0 | Cho `sync-packages.mjs` chép đệ quy `src/`, giữ cấu trúc thư mục theo từng gói; kiểm tra `fasttex-daemon` tìm được thư mục con | Đồng bộ vào thư mục tạm, 14 gói nạp được |
| P0 | Sửa `check_structure.py` cho cấu trúc nhóm, bỏ yêu cầu `.git/`; báo lỗi khi tìm thấy 0 dự án | Liệt kê đủ 14 dự án |
| P1 | Sửa đường dẫn `\igcTOCData` ở `book-12` | `\igcTOC` chạy với cấu hình mặc định |
| P1 | `.latexmkrc` theo engine thật của từng gói; thêm kiểm tra engine rõ ràng cho `book-10` | `latexmk` ví dụ mẫu chạy đúng |
| P1 | Thêm lệnh biên dịch thử toàn bộ ví dụ | Có bảng engine × gói từ kết quả thật |
| P2 | Dọn `src/` ở 08, 12, 14; đổi tên thư mục `book-11` | `src/` chỉ chứa thứ cần khi cài |
| P2 | Thống nhất ngày, phiên bản, tên tệp `plans/` và `reviews/`; thêm `LICENSE` | Công cụ kiểm tra được |
| P2 | Quyết định chính sách lưu ảnh và PDF kiểm tra trong Git | Repo không tăng vì tệp sinh tự động |
| P3 | Hoàn thiện adapter `\Book...` cho 11 gói còn lại | Cùng một tệp demo biên dịch được trên mọi gói |
| P3 | Gói mới viết bằng expl3 + `l3keys`; gói cũ chỉ chuyển khi nâng phiên bản | Ghi thành quy tắc trong `AGENTS.md` |
