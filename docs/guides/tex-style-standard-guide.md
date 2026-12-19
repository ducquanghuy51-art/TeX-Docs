# Tiêu chuẩn thiết kế các gói `TeX-Style` (`TSS` 2.0)

> Ngày: 2026-12-19. Phạm vi: thư viện mới `TeX Packages/TeX-Style Packages/Library/`.
> Định hướng: **xây sạch từ đầu, không tương thích ngược**. Thư mục `Book/` cũ chỉ là mẫu thiết kế, đã gỡ (tag `style-legacy`).
> Kế hoạch thực thi: [plan-002](../plans/plan-002_tex-style-standardization.md). Hiện trạng cũ: [review-003](../reviews/review-003_tex-style-packages.md).
> Trạng thái: D1–D4 đã chốt ngày 2026-12-19; D5, D6 còn chờ (mục 16).

Từ khóa: **BẮT BUỘC** (không đạt thì không phát hành), **NÊN** (được lệch nếu ghi lý do trong `docs/adr/`), **CÓ THỂ** (tùy chọn). Mỗi quy tắc có mã để trích dẫn trong review và commit.

## Mục lục

1. Nguyên tắc nền
2. Định danh
3. Cấu trúc thư viện
4. Kiến trúc và `src/`
5. Ngôn ngữ và cú pháp
6. Engine TeX
7. Engine tính toán
8. API công khai
9. Token thiết kế, theme, phông
10. Nội dung sư phạm chuẩn
11. Chất lượng trình bày và khả năng tiếp cận
12. Tài liệu
13. Kiểm thử và cổng chất lượng
14. Phiên bản, phát hành, cài đặt
15. Lộ trình
16. Quyết định cần chốt
17. Phụ lục: gói mẫu tham chiếu

---

## 1. Nguyên tắc nền

| Mã | Nguyên tắc |
| :--- | :--- |
| PRI-1 | **Một nguồn sự thật.** Mỗi lệnh, màu, kích thước chỉ được định nghĩa ở một nơi. |
| PRI-2 | **Nội dung tách khỏi trình bày.** Tài liệu dùng lệnh ngữ nghĩa `\Book...`; đổi gói không phải sửa thân tài liệu. |
| PRI-3 | **Thống nhất giao diện, không thống nhất thẩm mỹ.** Mỗi style có thiết kế riêng. |
| PRI-4 | **Lỗi phải lộ ra.** Không âm thầm thay phông, bỏ lệnh hay bỏ qua khóa lạ. |
| PRI-5 | **Sạch hơn tương thích.** Không alias, không lớp tương thích, không tệp chuyển hướng. Đổi giao diện thì sửa tài liệu dùng nó hoặc bỏ tài liệu đó, và ghi vào `CHANGELOG.md`. |
| PRI-6 | **Kiểm chứng bằng máy.** Quy tắc nào kiểm tra tự động được thì phải có trong cổng chất lượng. |

### 1.1 Mức tuân thủ

| Mức | Điều kiện | Dùng cho |
| :--- | :--- | :--- |
| **C1 Cài được** | Đạt STR, SRC; đồng bộ sang cây sạch và nạp được | Mọi style |
| **C2 Thống nhất** | C1 + đạt API, ENG, LNG, bộ test tương thích | Điều kiện được nhận vào thư viện |
| **C3 Xuất bản** | C2 + đạt QA, chất lượng trình bày, tiếp cận, tài liệu đầy đủ | Gói dùng để phát hành sách |

## 2. Định danh

| Mã | Quy tắc |
| :--- | :--- |
| ID-1 | Tên style: `kebab-case`, mô tả thiết kế hoặc môn học; không dùng tên nhà xuất bản, giáo trình, tác giả. |
| ID-2 | Thư mục style: `Library/styles/<tên>/`. Không có số thứ tự hay ngày trong tên. |
| ID-3 | Tệp lõi: `tsbook.cls`, `tsbook-<mô-đun>.sty`. Tệp style: `tsstyle-<tên>.sty`, `tsstyle-<tên>-<phần>.sty`. |
| ID-4 | Mọi tên tệp cài đặt duy nhất trên toàn repo, kể cả nhóm Compute. |
| ID-5 | Mô-đun expl3: `tsbook` cho lõi, `tsstyle_<tên>` (dấu `-` đổi thành `_`) cho style. |
| ID-6 | Lệnh công khai của lõi: `\Book...` / `Book...`. Style không tạo tiền tố riêng nếu không có ADR. |

Danh sách 14 style và thiết kế gốc: mục 4 của plan-002.

## 3. Cấu trúc thư viện

```text
Library/
├── README.md   AGENTS.md   LICENSE
├── core/                     # lớp tsbook
│   ├── README.md  CHANGELOG.md  build.lua  .latexmkrc
│   ├── src/  testfiles/  examples/  docs/
├── styles/<tên>/
│   ├── README.md  CHANGELOG.md  build.lua  .latexmkrc
│   ├── src/  testfiles/  examples/  docs/
│   ├── tests/                # baseline/, fixtures/
│   └── design/               # master-spec.md, parts/, layouts/
└── template/                 # khung style mới
```

| Mã | Quy tắc |
| :--- | :--- |
| STR-1 | Mỗi dự án (`core`, từng style) BẮT BUỘC có `README.md`, `CHANGELOG.md`, `build.lua`, `.latexmkrc`, `src/`, `examples/`, `docs/`; `core` và style có logic riêng có `testfiles/`. |
| STR-2 | `LICENSE`, `.gitignore`, `.gitattributes` đặt một lần ở cấp thư viện hoặc repo. Không có `.git/` riêng. |
| STR-3 | Không thêm thư mục ngoài sơ đồ. Không có `_backups/`, `original/`, `archive/`. |
| STR-4 | PDF được commit chỉ gồm `examples/showcase.pdf` và `tests/baseline/**`. |
| STR-5 | Mỗi style NÊN dưới 20 MB trong Git. |
| STR-6 | Mọi đường dẫn là tương đối. |
| STR-7 | Kế hoạch, báo cáo rà soát đặt ở `docs/` cấp repo, không lặp trong từng style. |

## 4. Kiến trúc và `src/`

### 4.1 Ba phần

| Phần | Chứa | Không được chứa |
| :--- | :--- | :--- |
| Lớp `tsbook` | Tùy chọn, kiểm engine, thứ tự nạp | Số đo, màu |
| Lõi `tsbook-*` | API, token mặc định, mọi cơ chế dùng chung, trình bày mặc định | Thiết kế của một style |
| Style `tsstyle-*` | Ghi đè token, cài lại thành phần khác mặc định | Định nghĩa `\Book...`, cơ chế trùng với lõi |

Mô-đun lõi: `api`, `tokens`, `fonts`, `lang`, `layout`, `headings`, `boxes`, `exercises`, `margin`, `floats`, `math`, `toc`, `index`, `frontmatter`, `a11y`, `compute`.

### 4.2 Phân lớp

| Lớp | Mô-đun | Được nạp |
| :--- | :--- | :--- |
| L0 | `tsbook.cls` | mọi lớp |
| L1 | `api`, `tokens` | không |
| L2 | `fonts`, `lang` | L1 |
| L3 | `layout` | L1–L2 |
| L4 | các mô-đun thành phần | L1–L3 |
| L5 | `tsstyle-*` | L1–L4 |

| Mã | Quy tắc |
| :--- | :--- |
| SRC-1 | Điểm vào duy nhất là `tsbook.cls`; mỗi style có đúng một tệp chính `tsstyle-<tên>.sty`. |
| SRC-2 | Không có vòng phụ thuộc; lớp thấp không nạp lớp cao; style không nạp style khác. |
| SRC-3 | Nạp bằng **tên tệp trần**, không đường dẫn. |
| SRC-4 | Một tệp NÊN dưới 800 dòng, BẮT BUỘC dưới 1.500 dòng. |
| SRC-5 | `src/` không có tệp thử, PDF kết quả, báo cáo, script, nội dung của một cuốn sách cụ thể. |
| SRC-6 | Tệp chạy chỉ có đuôi `.cls .sty .def .lua .code.tex` và tài nguyên trong `assets/`. |
| SRC-7 | Lua tìm bằng `kpse.find_file("<tên>.lua","tex")`. |
| SRC-8 | Không tạo thư mục rỗng. |

**Vì sao cài phẳng.** `fasttex-daemon` đưa `~/.fasttex/packages` vào `TEXINPUTS` **không đệ quy**; tệp trong thư mục con không được tìm thấy (đã thử). Repo được chia thư mục, khi cài mọi tệp nằm phẳng, và ID-4 bảo đảm không trùng tên.

### 4.3 Thứ tự nạp

Kiểm engine → tùy chọn → `\LoadClass{book}` → `api` → `tokens` → `fonts`, `lang` → `layout` → thành phần → `tsstyle-<tên>` → `hyperref`, `bookmark` (móc `begindocument/before`).

## 5. Ngôn ngữ và cú pháp

| Mã | Quy tắc |
| :--- | :--- |
| LNG-1 | Toàn bộ mã viết bằng **LaTeX3 (expl3)**; giao diện bằng `\NewDocumentCommand` / `\NewDocumentEnvironment`. |
| LNG-2 | `\NeedsTeXFormat{LaTeX2e}[2023-11-01]` trở lên; khai báo bằng `\ProvidesExplClass` / `\ProvidesExplPackage`. |
| LNG-3 | Tùy chọn và khóa dùng `l3keys` + `\ProcessKeyOptions`. Cấm `kvoptions`, `keyval`, `\DeclareOption`. |
| LNG-4 | `\l__<mod>_<tên>_<kiểu>`, `\g__...`, `\c__...`; hàm nội bộ `\__<mod>_<tên>:<sig>`. Không dùng không gian tên của kernel. |
| LNG-5 | Cấm `\def`, `\edef`, `\xdef`, `\let`, `\newcommand`, `\@ifnextchar`. Ngoại lệ: thân TikZ, `tcolorbox` và chỗ tương tác với gói khác, đặt giữa `\ExplSyntaxOff`, có chú thích lý do. |
| LNG-6 | Không vá lệnh của kernel hay gói khác khi đã có hook. |
| LNG-7 | Khóa công khai 100% `kebab-case`. Không dùng argspec `g`. Khóa lạ phải cảnh báo. |
| LNG-8 | Tùy chọn đặt trước đối số chính: `\BookChapter[keys]{tiêu đề}`. |
| LNG-9 | Lỗi qua `\msg_new:nnn`, nêu cách sửa. |
| LNG-10 | UTF-8 không BOM, LF, thụt 2 dấu cách, dòng dưới 100 cột. |
| LNG-11 | Mã viết mới theo đặc tả thiết kế; không chép khối mã từ thư viện cũ. |

## 6. Engine TeX

**Chỉ LuaLaTeX.** Một engine cho phép dùng Unicode, Lua cấp trang, gắn thẻ PDF và một bộ baseline duy nhất.

| Mã | Quy tắc |
| :--- | :--- |
| ENG-1 | `tsbook.cls` kiểm engine trước mọi việc khác và dừng bằng lỗi `critical`. |
| ENG-2 | `build.lua` đặt `checkengines = {"luatex"}`; `.latexmkrc` đặt `$pdf_mode = 4`. |
| ENG-3 | Style và mô-đun lõi không viết nhánh cho engine khác. |
| ENG-4 | Không yêu cầu shell escape. |
| ENG-5 | TeX Live tham chiếu: 2026. Nâng cấp thì chạy lại toàn bộ baseline. |

## 7. Engine tính toán

Gói Style là gói trình bày. Nó tính để **dàn trang**, không tính **nội dung toán**.

| Nhu cầu | Công cụ chuẩn |
| :--- | :--- |
| Độ dài, khoảng cách | `\dim_...`, `\skip_...` |
| Số nguyên, bộ đếm | `\int_...` |
| Số thực, tọa độ | `l3fp` (`\fp_eval:n`) |
| Trong hình TikZ/`pgfplots` | `pgfmath` |
| Xử lý ở cấp trang hoàn chỉnh (ghi chú lề, đường phủ, chỉ mục) | Lua |
| Giải toán, số lớn, phân số chính xác | Gói `*Compute` |

| Mã | Quy tắc |
| :--- | :--- |
| CAL-1 | Không tự cài đặt số lớn, phân số, giải phương trình trong gói Style. |
| CAL-2 | Liên kết với `*Compute` là **tùy chọn**, chỉ nằm trong `tsbook-compute`, chỉ dùng API công khai, kiểm phiên bản bằng `\<Pfx>RequireVersion`. |
| CAL-3 | Thiếu gói `*Compute` thì báo lỗi rõ khi người dùng bật tùy chọn; tài liệu không bật tùy chọn vẫn biên dịch được. |
| CAL-4 | Không chia cho giá trị chưa kiểm tra; không so sánh bằng trên số thực, dùng dung sai. |
| CAL-5 | Kết quả dàn trang phải ổn định sau tối đa 3 lần chạy; phụ thuộc `.aux` thì phát cảnh báo yêu cầu chạy lại. |
| CAL-6 | Mã Lua: biến `local`, không ghi biến toàn cục ngoài một bảng mang tên tiền tố, callback đăng ký qua `luatexbase`. |

## 8. API công khai

### 8.1 Ba tầng

| Tầng | Ví dụ | Cam kết |
| :--- | :--- | :--- |
| Chuẩn | `\BookChapter`, `BookExample` | Có ở mọi style, cùng cú pháp và ý nghĩa |
| Mở rộng của lõi | `\BookMarginNote`, `\BookScore` | Định nghĩa trong lõi, mọi style dùng được |
| Nội bộ | `\__tsbook_...` | Không cam kết |

Thành phần chỉ một thiết kế cần vẫn nên đưa vào tầng mở rộng của lõi, để đổi style không làm hỏng tài liệu.

### 8.2 Giao diện chuẩn

Định nghĩa **một lần** trong `tsbook-api`. Bảng này là đặc tả, không phụ thuộc tài liệu nào của thư viện cũ. Phần mở rộng được chốt từ bảng kiểm kê (plan-002, P0-04).

| Lệnh / môi trường | Khóa | Ý nghĩa |
| :--- | :--- | :--- |
| `\BookSetup{keys}` | `title`, `subtitle`, `author`, `year`, `theme` | Metadata, theme |
| `\BookTitlePage[keys]{tiêu đề}` | `subtitle`, `author`, `year` | Trang tựa |
| `\BookChapter[keys]{tiêu đề}` | `number`, `short`, `intro`, `summary`, `image` | Mở chương |
| `\BookSection[keys]{tiêu đề}` | `number`, `short`, `intro` | Mục |
| `BookObjectives` + `\BookItem{}` | `title` | Mục tiêu |
| `BookConcept` | `title`, `kind=definition\|theorem\|keypoint` | Kiến thức trọng tâm |
| `BookExample` | `title` | Ví dụ mẫu |
| `BookSolution` | `title` | Lời giải |
| `BookExercise` + `\BookQuestion{}` | `title`, `lead` | Bài tập |
| `\BookNote[keys]{nội dung}` | `title`, `kind=note\|tip\|warning` | Ghi chú |
| `BookSummary` | `title` | Tổng kết |
| `\BookPrintSolutions` | | In lời giải dồn cuối |
| `\BookCheckComplete` | | Báo thành phần chưa có trình bày |

| Mã | Quy tắc |
| :--- | :--- |
| API-1 | Lõi cài trình bày mặc định cho **mọi** thành phần; style ghi đè bằng `\tsbook_implement:nn`. Style không định nghĩa `\Book...`. |
| API-2 | Khóa không áp dụng cho thiết kế được phép bỏ qua về hiển thị, nhưng phải ghi trong `api-reference.md`. |
| API-3 | Thành phần không hiển thị trong một style thì cài rỗng **có chủ đích** và ghi lại. |
| API-4 | Số chương, mục tự tăng khi không truyền `number`; `\label` phải trỏ đúng (dùng `\refstepcounter`). |
| API-5 | Đổi tên hoặc gỡ lệnh: tăng major, ghi `CHANGELOG.md`, sửa mọi ví dụ trong repo cùng commit. Không giữ tên cũ. |
| API-6 | Mỗi lệnh công khai có: chữ ký, khóa, mặc định, ví dụ, phiên bản xuất hiện. |

Môi trường chuẩn dùng cặp `begin`/`end`, không nhận thân làm đối số. Ngoại lệ: `BookSolution`, `BookHint`, `BookMarkScheme` nhận thân, vì nội dung có thể được in sau hoặc bỏ.

Bảng trên là phần cốt lõi; toàn bộ giao diện 1.0.0 ở [api-reference của lõi](../../TeX%20Packages/TeX-Style%20Packages/Library/core/docs/api-reference.md). Lớp còn có tùy chọn `compute` để nạp gói `*Compute`.

### 8.3 Tùy chọn lớp

| Khóa | Giá trị | Mặc định | Ghi chú |
| :--- | :--- | :--- | :--- |
| `style` | tên style | `plain` | Chọn thiết kế |
| `mode` | `screen`, `print` | `screen` | Bleed, dấu cắt |
| `color` | `color`, `gray` | `color` | In đen trắng |
| `lang` | `vi`, `en` | `vi` | Nhãn, ngắt từ |
| `solutions` | `inline`, `end`, `hide` | `inline` | Lời giải |
| `paper` | `a4`, `b5`, `17x24` | theo style | Khổ giấy |
| `draft` | `true`, `false` | `false` | Khung kiểm lề |

Tùy chọn riêng của style khai bằng `\BookSetup`, không thêm tùy chọn lớp.

## 9. Token thiết kế, theme, phông

### 9.1 Token

| Mã | Quy tắc |
| :--- | :--- |
| TOK-1 | Màu dạng số (`HTML`, `cmyk`) và độ dài cố định chỉ nằm ở `tsbook-tokens`, tệp `*-tokens.sty`, tệp `.def`, hoặc khối token của style đặt giữa hai dòng `% <tokens>` và `% </tokens>`. `check-style.mjs` kiểm phần màu; độ dài vẫn rà bằng mắt. Mô-đun thành phần không viết số trực tiếp. |
| TOK-2 | Tên token theo vai trò (`primary`, `box/pad-x`), không theo màu (`blue2`). |
| TOK-3 | Lõi định nghĩa, style BẮT BUỘC giữ nghĩa của 9 màu ngữ nghĩa chung: `tcCanvas`, `tcInk`, `tcPrimary`, `tcSecondary`, `tcAccent`, `tcHighlight`, `tcMuted`, `tcAxis`, `tcGrid`. |
| TOK-4 | Và 4 lệnh cầu nối: `\tcClassBWMode`, `\tcClassLineWidth`, `\tcClassLabelFont`, `\tcClassThemeActive`. |

TOK-3 và TOK-4 là cầu nối với theme `class-sync` của nhóm Compute. Vì `tsbook` là lớp nên chúng luôn có trước khi gói `*Compute` được nạp.

### 9.2 Theme

`\BookSetup{theme=<tên>}` chọn bảng màu trong một style; tên `kebab-case`; luôn có `default`. Theme chỉ đổi token, không đổi bố cục hay API. Tên lạ phải báo lỗi.

### 9.3 Phông

| Mã | Quy tắc |
| :--- | :--- |
| FNT-1 | Chỉ dùng phông có trong TeX Live, đủ ký tự tiếng Việt, có phông toán tương ứng. Không có hồ sơ phông thương mại. |
| FNT-2 | Thiếu phông thì **lỗi**, không tự thay (PRI-4). |
| FNT-3 | Gọi phông theo tên tệp để không phụ thuộc phông hệ điều hành. |
| FNT-4 | Log không được có `Missing character`. |

## 10. Nội dung sư phạm chuẩn

Ký hiệu: ● bắt buộc, ○ tùy chọn.

| Thành phần | STEM đại học | Giáo khoa | Olympic | Đề và lời giải | Cornell |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Trang tựa, mục lục | ● | ● | ● | ● | ○ |
| Mở chương | ● | ● | ● | ○ | ○ |
| Mục tiêu | ● | ● | ○ | ○ | ○ |
| Kiến thức trọng tâm | ● | ● | ● | ○ | ● |
| Ví dụ và lời giải | ● | ● | ● | ● | ○ |
| Bài tập phân mức | ● | ● | ● | ● | ○ |
| Ghi chú, cảnh báo sai lầm | ○ | ● | ○ | ○ | ● |
| Tổng kết | ● | ● | ○ | ○ | ● |
| Đáp án | ● | ● | ● | ● | ○ |
| Chỉ mục, thuật ngữ | ● | ○ | ○ | ○ | ○ |

"Bắt buộc" nghĩa là style phải **hiển thị được**, không bắt tác giả phải dùng.

Một chương chuẩn: mở chương → mục tiêu → (mục → kiến thức → ví dụ → luyện tập) lặp lại → tổng kết → bài tập cuối chương.

| Mã | Quy tắc nội dung mẫu |
| :--- | :--- |
| CNT-1 | `showcase.tex` dùng mọi thành phần công khai ít nhất một lần, kể cả trường hợp khối dài qua trang. |
| CNT-2 | Nội dung mẫu đúng về toán và khoa học, có đơn vị, tiếng Việt đúng chính tả; không dùng `lorem ipsum` trong showcase. |
| CNT-3 | Nội dung tự viết hoặc có quyền sử dụng; không chép đề, hình, đoạn văn từ sách thương mại. |

Nhiều thiết kế gốc mô phỏng sách của nhà xuất bản. Tên trung tính (ID-1) chưa đủ: trước khi phát hành cần kiểm tra quyền đối với thiết kế và tài liệu tham chiếu.

## 11. Chất lượng trình bày và khả năng tiếp cận

| Mã | Tiêu chí (mức C3) |
| :--- | :--- |
| TYP-1 | Không `Overfull \hbox` quá 1 pt; không lỗi, không tham chiếu chưa xác định. |
| TYP-2 | Tiêu đề không nằm cuối trang; hạn chế dòng mồ côi, góa. |
| TYP-3 | Khối dài ngắt trang được, lặp lại nhãn khi cần. |
| TYP-4 | Cỡ chữ thân ≥ 9 pt, chữ phụ ≥ 7 pt. |
| TYP-5 | Bản `print`: vùng an toàn, bleed, hệ màu ghi trong `master-spec.md`. |
| ACC-1 | Tương phản chữ và nền ≥ 4,5:1 (chữ lớn ≥ 3:1). |
| ACC-2 | Không chỉ dùng màu để phân biệt loại hộp; có nhãn chữ hoặc biểu tượng. |
| ACC-3 | Bản `gray` đọc được đầy đủ. |
| ACC-4 | PDF có tiêu đề, tác giả, ngôn ngữ, bookmark; liên kết hoạt động. |
| ACC-5 | Hình có ý nghĩa nhận được văn bản thay thế. |
| ACC-6 | Gắn thẻ PDF (`\DocumentMetadata`) là mục tiêu NÊN, chưa bắt buộc: chưa kiểm chứng với các hộp tự vẽ. |

## 12. Tài liệu

| Tệp | Nội dung bắt buộc |
| :--- | :--- |
| `README.md` | Mục đích, ảnh hoặc liên kết showcase, cài đặt, ví dụ tối thiểu, giấy phép |
| `docs/user-guide.md` | Bắt đầu nhanh, tùy chọn, từng thành phần kèm ví dụ, theme, phông, lỗi thường gặp |
| `docs/api-reference.md` | `core`: tùy chọn và mọi lệnh theo API-6. Style: khóa bị bỏ qua, thành phần cài rỗng |
| `docs/adr/` | Một quyết định một tệp: bối cảnh, lựa chọn, hệ quả |
| `design/master-spec.md` | Khổ giấy, lưới, token, thang chữ, từng thành phần, hành vi ngắt trang |
| `CHANGELOG.md` | Theo Keep a Changelog: `[Unreleased]`, `Added/Changed/Fixed/Removed` |

Tài liệu viết tiếng Việt; tên lệnh, khóa, tệp giữ tiếng Anh.

## 13. Kiểm thử và cổng chất lượng

### 13.1 Bốn lớp kiểm thử

| Lớp | Nội dung | Công cụ |
| :--- | :--- | :--- |
| Hồi quy logic | API, số đếm, tùy chọn, thông báo lỗi | `l3build check` |
| Tương thích | Cùng một tài liệu chạy trên mọi style | `core/examples/conformance.tex` |
| Biên dịch | Mọi ví dụ | `latexmk` |
| Hình ảnh | So từng trang với baseline | script trong `tests/scripts/` |

| Mã | Quy tắc |
| :--- | :--- |
| QA-1 | Mỗi lệnh công khai có ít nhất một test; tên `<gói>-NNN-<mô-tả>.lvt`; phủ ≥ 85%. |
| QA-2 | **`.tlg` không được rỗng và phải chứa dấu mốc `\TYPE`.** Khi thử gói mẫu với phụ thuộc bị thiếu, `l3build save` rồi `check` vẫn báo đạt với `.tlg` 0 byte. |
| QA-3 | Phụ thuộc ngoài mô-đun (lõi, style mặc định) chép vào thư mục test bằng `checkinit_hook`. |
| QA-4 | Có test "cài sạch": đồng bộ vào thư mục tạm bằng `--dest`, biên dịch `conformance.tex` chỉ với thư mục đó. Đây là test duy nhất bắt được lỗi thiếu tệp. |
| QA-5 | Đổi baseline phải kèm lý do trong commit. |

### 13.2 Cổng

| Cổng | Kiểm tra | Mức |
| :--- | :--- | :--- |
| G0 Cấu trúc | STR, ID, SRC-5/6/8; phải tìm thấy > 0 dự án | C1 |
| G1 Cài sạch | QA-4 | C1 |
| G2 Lint | SRC-3, LNG-3/5/7, TOK-1, ID-4, API-1 | C2 |
| G3 Hồi quy | QA-1, QA-2 | C2 |
| G4 Tương thích | `\BookCheckComplete` và `conformance.tex` | C2 |
| G5 Xuất bản | TYP, ACC, hình ảnh | C3 |

Công cụ đích: một bộ kiểm tra chung `scripts/check-style.mjs` (chạy cổng G0, G2; dùng Node như `sync-packages.mjs`), không sao chép script vào từng dự án.

## 14. Phiên bản, phát hành, cài đặt

| Mã | Quy tắc |
| :--- | :--- |
| REL-1 | SemVer, bắt đầu từ `1.0.0` khi API được chốt; ngày `YYYY-MM-DD`. |
| REL-2 | Mọi tệp trong một dự án cùng một phiên bản, lấy từ một nguồn khi build. |
| REL-3 | Style khai phiên bản lõi tối thiểu bằng `\IfClassAtLeastTF` và dừng nếu lõi cũ hơn. |
| REL-4 | Giấy phép NÊN là LPPL 1.3c cho mã; tài nguyên đồ họa ghi giấy phép riêng. |
| REL-5 | Tag Git: `style/<tên>/vX.Y.Z`, `core/vX.Y.Z`. |

`sync-packages.mjs` phải: đọc `Library/core/src` và `Library/styles/*/src`; chép phẳng cả `assets/`; dừng với lỗi khi trùng tên; chỉ xóa tệp cũ do chính nó ghi (theo `manifest.json`).

## 15. Lộ trình

Xem [plan-002](../plans/plan-002_tex-style-standardization.md): đóng băng và kiểm kê → công cụ → lõi → 3 style thí điểm → 11 style còn lại → chuyển `TeX Editor` và gỡ thư viện cũ → xuất bản.

Định nghĩa hoàn thành cho mỗi thay đổi: cổng của mức hiện tại đạt, `CHANGELOG.md` và `api-reference.md` cập nhật, không thêm tệp sinh tự động vào Git.

## 16. Quyết định cần chốt

| # | Quyết định | Đề xuất | Nếu chọn khác |
| :--- | :--- | :--- | :--- |
| D1 | Không tương thích ngược | **Đã chốt** | |
| D2 | Một lớp `tsbook` + style | **Đã chốt** | Giữ 14 gói riêng, lặp lại cơ chế |
| D3 | Chỉ LuaLaTeX | **Đã chốt** | Thêm XeLaTeX thì ghi chú lề và Lua cấp trang phải có đường thứ hai |
| D4 | Đặt lại tên trung tính | **Đã chốt** | Sửa ID-1 và bảng tên |
| D5 | Bỏ hẳn hồ sơ phông thương mại | Có | Thêm khóa chọn phông và đường test riêng |
| D6 | Giấy phép | LPPL 1.3c | Tùy chủ sở hữu |

## 17. Phụ lục: gói mẫu tham chiếu

Đã thử trên TeX Live 2026:

- `conformance.tex` dựng bằng LuaLaTeX với hai style (`plain`, `rule`), cài phẳng, chỉ đổi `style=`.
- XeLaTeX dừng đúng bằng lỗi engine; style không tồn tại báo lỗi rõ.
- `l3build check` đạt; `\label` sau mục cho số `1.1`.

Gói mẫu minh họa cơ chế, **chưa** đạt C3: chưa có `lang`, `mode`, `solutions`, `hyperref`, theme, và phần lớn mô-đun lõi.

### 17.1 `tsbook.cls`

```latex
%% tsbook.cls -- the only entry point: options, engine check, load order.
\NeedsTeXFormat{LaTeX2e}[2023-11-01]
\ProvidesExplClass{tsbook}{2026-12-19}{1.0.0}{Unified book class}

\msg_new:nnn { tsbook/cls } { engine } { tsbook~needs~LuaLaTeX. }
\msg_new:nnn { tsbook/cls } { option } { Unknown~option~'\l_keys_key_str'. }
\msg_new:nnn { tsbook/cls } { style }  { Style~'#1'~not~found~(tsstyle-#1.sty). }
\sys_if_engine_luatex:F { \msg_critical:nn { tsbook/cls } { engine } }

\str_new:N \g_tsbook_style_str
\str_new:N \g_tsbook_color_str
\keys_define:nn { tsbook/cls }
  {
    style .code:n = { \str_gset:Ne \g_tsbook_style_str {#1} } ,
    style .initial:n = plain ,
    color .choices:nn = { color , gray }
      { \str_gset_eq:NN \g_tsbook_color_str \l_keys_choice_tl } ,
    color .initial:n = color ,
    unknown .code:n = { \msg_error:nn { tsbook/cls } { option } } ,
  }
\ProcessKeyOptions [ tsbook/cls ]

\LoadClass [ 11pt , twoside , openany ] { book }
\RequirePackage { tsbook-api }
\RequirePackage { tsbook-tokens }
\RequirePackage { tsbook-fonts }
\RequirePackage { tsbook-components }
\file_if_exist:nF { tsstyle- \g_tsbook_style_str .sty }
  { \msg_critical:nne { tsbook/cls } { style } { \g_tsbook_style_str } }
\exp_args:Ne \RequirePackage { tsstyle- \str_use:N \g_tsbook_style_str }
```

### 17.2 `tsbook-api.sty`

```latex
%% tsbook-api.sty -- the only definition of the \Book... interface.
\NeedsTeXFormat{LaTeX2e}[2023-11-01]
\ProvidesExplPackage{tsbook-api}{2026-12-19}{1.0.0}{Book interface}

\msg_new:nnn { tsbook } { bad-kind } { Unknown~kind~'#1'. }
\msg_new:nnn { tsbook } { missing }
  { Component~'#1'~is~not~implemented~by~the~loaded~style. }
\msg_new:nnn { tsbook } { unknown-key }
  { Unknown~key~'\l_keys_key_str'~for~'#1'. }

\tl_new:N \l_tsbook_title_tl
\tl_new:N \l_tsbook_short_tl
\tl_new:N \l_tsbook_number_tl
\tl_new:N \l_tsbook_intro_tl
\str_new:N \l_tsbook_kind_str
\tl_new:N \l_tsbook_subtitle_tl
\tl_new:N \l_tsbook_author_tl
\tl_new:N \l_tsbook_year_tl
\tl_new:N \l_tsbook_summary_tl
\tl_new:N \l_tsbook_image_tl
\tl_new:N \l_tsbook_lead_tl
\tl_new:N \l_tsbook_body_tl
\tl_new:N \g_tsbook_subtitle_tl
\tl_new:N \g_tsbook_year_tl
\str_new:N \g_tsbook_theme_str
\tl_new:N \g_tsbook_author_tl
\tl_new:N \g_tsbook_booktitle_tl
\prop_new:N \g__tsbook_impl_prop

%% Implementation side ----------------------------------------------------
\cs_new_protected:Npn \tsbook_implement:nn #1#2
  {
    \prop_gput:Nnn \g__tsbook_impl_prop {#1} { }
    \cs_gset_protected:cpn { __tsbook_impl_ #1 : } {#2}
  }
\cs_new_protected:Npn \tsbook_use:n #1
  {
    \cs_if_exist_use:cF { __tsbook_impl_ #1 : }
      { \msg_error:nnn { tsbook } { missing } {#1} }
  }
\clist_const:Nn \c_tsbook_components_clist
  {
    titlepage , chapter , section , objectives/begin , objectives/end ,
    concept/begin , concept/end , example/begin , example/end ,
    solution/begin , solution/end , exercise/begin , exercise/end ,
    note , summary/begin , summary/end , printsolutions
  }
\NewDocumentCommand \BookCheckComplete { }
  {
    \clist_map_inline:Nn \c_tsbook_components_clist
      {
        \prop_if_in:NnF \g__tsbook_impl_prop {##1}
          { \msg_error:nnn { tsbook } { missing } {##1} }
      }
  }

%% Keys ----------------------------------------------------------------------
\keys_define:nn { tsbook / setup }
  {
    title  .tl_gset:N = \g_tsbook_booktitle_tl ,
    author .tl_gset:N = \g_tsbook_author_tl ,
    subtitle .tl_gset:N = \g_tsbook_subtitle_tl ,
    year   .tl_gset:N = \g_tsbook_year_tl ,
    theme  .code:n =
      { \str_gset:Nn \g_tsbook_theme_str {#1} \cs_if_exist_use:c { __tsbook_impl_theme : } } ,
    unknown .code:n = { \msg_warning:nnn { tsbook } { unknown-key } { BookSetup } } ,
  }
\keys_define:nn { tsbook / block }
  {
    title  .tl_set:N  = \l_tsbook_title_tl ,
    short  .tl_set:N  = \l_tsbook_short_tl ,
    number .tl_set:N  = \l_tsbook_number_tl ,
    intro  .tl_set:N  = \l_tsbook_intro_tl ,
    kind   .choices:nn = { definition , theorem , keypoint , note , tip , warning }
      { \str_set_eq:NN \l_tsbook_kind_str \l_keys_choice_tl } ,
    kind / unknown .code:n = { \msg_error:nnn { tsbook } { bad-kind } {#1} } ,
    subtitle .tl_set:N = \l_tsbook_subtitle_tl ,
    author .tl_set:N  = \l_tsbook_author_tl ,
    year   .tl_set:N  = \l_tsbook_year_tl ,
    summary .tl_set:N = \l_tsbook_summary_tl ,
    image  .tl_set:N  = \l_tsbook_image_tl ,
    lead   .tl_set:N  = \l_tsbook_lead_tl ,
    unknown .code:n = { \msg_warning:nnn { tsbook } { unknown-key } { block } } ,
  }
\cs_new_protected:Npn \__tsbook_reset:n #1
  {
    \tl_clear:N \l_tsbook_title_tl
    \tl_clear:N \l_tsbook_short_tl
    \tl_clear:N \l_tsbook_number_tl
    \tl_clear:N \l_tsbook_intro_tl
    \str_clear:N \l_tsbook_kind_str
    \tl_set_eq:NN \l_tsbook_subtitle_tl \g_tsbook_subtitle_tl
    \tl_set_eq:NN \l_tsbook_author_tl \g_tsbook_author_tl
    \tl_set_eq:NN \l_tsbook_year_tl \g_tsbook_year_tl
    \tl_clear:N \l_tsbook_summary_tl
    \tl_clear:N \l_tsbook_image_tl
    \tl_clear:N \l_tsbook_lead_tl
    \keys_set:nn { tsbook / block } {#1}
  }

%% Document side ----------------------------------------------------------
\NewDocumentCommand \BookSetup { m } { \keys_set:nn { tsbook / setup } {#1} }
\NewDocumentCommand \BookTitlePage { O{} m }
  { \group_begin: \__tsbook_reset:n {#1} \tl_set:Nn \l_tsbook_title_tl {#2}
    \tsbook_use:n { titlepage } \group_end: }
\cs_new_protected:Npn \__tsbook_heading:nnn #1#2#3
  {
    \__tsbook_reset:n {#2}
    \tl_set:Nn \l_tsbook_title_tl {#3}
    \tl_if_empty:NT \l_tsbook_short_tl { \tl_set:Nn \l_tsbook_short_tl {#3} }
    \tsbook_use:n {#1}
  }
\NewDocumentCommand \BookChapter { O{} m } { \__tsbook_heading:nnn { chapter } {#1} {#2} }
\NewDocumentCommand \BookSection { O{} m } { \__tsbook_heading:nnn { section } {#1} {#2} }

\cs_new_protected:Npn \__tsbook_new_env:nn #1#2
  {
    \NewDocumentEnvironment {#1} { O{} }
      { \__tsbook_reset:n {##1} \tsbook_use:n { #2/begin } }
      { \tsbook_use:n { #2/end } }
  }
\__tsbook_new_env:nn { BookObjectives } { objectives }
\__tsbook_new_env:nn { BookConcept }    { concept }
\__tsbook_new_env:nn { BookExample }    { example }
\__tsbook_new_env:nn { BookSolution }   { solution }
\__tsbook_new_env:nn { BookExercise }   { exercise }
\__tsbook_new_env:nn { BookSummary }    { summary }
\NewDocumentCommand \BookItem { m } { \item #1 }
\NewDocumentCommand \BookQuestion { +m } { \item #1 }
\NewDocumentCommand \BookNote { O{} +m }
  { \group_begin: \__tsbook_reset:n {#1} \tl_set:Nn \l_tsbook_body_tl {#2}
    \tsbook_use:n { note } \group_end: }
\NewDocumentCommand \BookPrintSolutions { } { \tsbook_use:n { printsolutions } }
```

### 17.3 `tsbook-tokens.sty`

```latex
%% tsbook-tokens.sty -- L1: default semantic tokens. Styles override them.
\ProvidesExplPackage{tsbook-tokens}{2026-12-19}{1.0.0}{Design tokens}
\RequirePackage { xcolor }
\definecolor { tcCanvas }    { HTML } { FFFFFF }
\definecolor { tcInk }       { HTML } { 111827 }
\definecolor { tcPrimary }   { HTML } { 1D4ED8 }
\definecolor { tcSecondary } { HTML } { 0F766E }
\definecolor { tcAccent }    { HTML } { B45309 }
\definecolor { tcHighlight } { HTML } { FEF3C7 }
\definecolor { tcMuted }     { HTML } { 6B7280 }
\definecolor { tcAxis }      { HTML } { 374151 }
\definecolor { tcGrid }      { HTML } { E5E7EB }
\str_if_eq:VnTF \g_tsbook_color_str { gray }
  { \selectcolormodel { gray } \cs_gset:Npn \tcClassBWMode { true } }
  { \cs_gset:Npn \tcClassBWMode { false } }
\cs_gset:Npn \tcClassThemeActive { true }
\cs_gset:Npn \tcClassLineWidth { 0.8pt }
\cs_gset_protected:Npn \tcClassLabelFont { \small \sffamily }
\dim_new:N \g_tsbook_space_block_dim
\dim_gset:Nn \g_tsbook_space_block_dim { 6pt }
\dim_new:N \g_tsbook_rule_width_dim
\dim_gset:Nn \g_tsbook_rule_width_dim { 2pt }
```

### 17.4 `tsbook-fonts.sty`

```latex
%% tsbook-fonts.sty -- L2: fonts and language. No silent fallback.
\ProvidesExplPackage{tsbook-fonts}{2026-12-19}{1.0.0}{Fonts}
\RequirePackage { amsmath }
\RequirePackage { fontspec }
\RequirePackage { unicode-math }
\setmainfont { texgyretermes-regular.otf }
  [ BoldFont = texgyretermes-bold.otf , ItalicFont = texgyretermes-italic.otf ,
    BoldItalicFont = texgyretermes-bolditalic.otf ]
\setsansfont { texgyreheros-regular.otf } [ BoldFont = texgyreheros-bold.otf ]
\setmathfont { texgyretermes-math.otf }
```

### 17.5 `tsbook-components.sty` (gộp các mô-đun thành phần)

```latex
%% tsbook-components.sty -- L4: default renderer of every component.
\ProvidesExplPackage{tsbook-components}{2026-12-19}{1.0.0}{Components}

\cs_new_protected:Npn \__tsbook_label:n #1
  { \par \addvspace { \g_tsbook_space_block_dim } \noindent
    { \sffamily \bfseries \color { tcPrimary } #1 } \par \nobreak }
\cs_new_protected:Npn \__tsbook_block:nn #1#2
  {
    \tsbook_implement:nn { #1/begin }
      { \tl_if_empty:NTF \l_tsbook_title_tl
          { \__tsbook_label:n {#2} }
          { \exp_args:NV \__tsbook_label:n \l_tsbook_title_tl } }
    \tsbook_implement:nn { #1/end } { \par \addvspace { \g_tsbook_space_block_dim } }
  }
\__tsbook_block:nn { concept }  { Kiến~thức~trọng~tâm }
\__tsbook_block:nn { example }  { Ví~dụ }
\__tsbook_block:nn { solution } { Lời~giải }
\__tsbook_block:nn { summary }  { Tóm~tắt }
\tsbook_implement:nn { objectives/begin }
  { \__tsbook_label:n { Mục~tiêu } \begin { itemize } }
\tsbook_implement:nn { objectives/end } { \end { itemize } }
\tsbook_implement:nn { exercise/begin }
  { \__tsbook_label:n { Bài~tập } \begin { enumerate } }
\tsbook_implement:nn { exercise/end } { \end { enumerate } }

\tsbook_implement:nn { titlepage }
  { \begin { center } \Huge \l_tsbook_title_tl \par \large \l_tsbook_author_tl \end { center } }
\tsbook_implement:nn { chapter }
  {
    \refstepcounter { chapter }
    \tl_if_empty:NT \l_tsbook_number_tl
      { \tl_set:Ne \l_tsbook_number_tl { \arabic { chapter } } }
    \par \noindent { \LARGE \sffamily \color { tcPrimary }
      \l_tsbook_number_tl \quad \l_tsbook_title_tl } \par
    \l_tsbook_intro_tl \par
  }
\tsbook_implement:nn { section }
  {
    \refstepcounter { section }
    \tl_if_empty:NT \l_tsbook_number_tl
      { \tl_set:Ne \l_tsbook_number_tl { \arabic { chapter } . \arabic { section } } }
    \par \noindent { \Large \sffamily \l_tsbook_number_tl \quad \l_tsbook_title_tl } \par
  }
\tsbook_implement:nn { note }
  { \par \noindent { \small \color { tcSecondary } \l_tsbook_body_tl } \par }
\tsbook_implement:nn { printsolutions } { }
```

### 17.6 Style: `tsstyle-rule.sty`

```latex
%% tsstyle-rule.sty -- a style = token overrides + the renderers it changes.
\ProvidesExplPackage{tsstyle-rule}{2026-12-19}{1.0.0}{Ruled style}
% <tokens>
\definecolor { tcPrimary } { HTML } { 9F1239 }
% </tokens>
\tsbook_implement:nn { concept/begin }
  {
    \par \addvspace { \g_tsbook_space_block_dim }
    \noindent { \color { tcPrimary } \rule { \linewidth } { \g_tsbook_rule_width_dim } } \par \nobreak
  }
```

### 17.7 `conformance.tex`

```latex
\providecommand\ConformanceStyle{plain}
\documentclass[style=\ConformanceStyle]{tsbook}
\BookSetup{title={Sách mẫu}, author={Tác giả}}
\AtBeginDocument{\BookCheckComplete}
\begin{document}
\BookTitlePage[year=2026]{Toán học}
\BookChapter[intro={Dẫn nhập chương.}]{Đạo hàm}\label{ch:d}
\BookSection{Định nghĩa}
\begin{BookObjectives}\BookItem{Hiểu đạo hàm.}\end{BookObjectives}
\begin{BookConcept}[kind=definition]Giới hạn của tỉ số $\frac{\Delta y}{\Delta x}$.\end{BookConcept}
\begin{BookExample}Tính $(x^2)'$.\begin{BookSolution}$2x$.\end{BookSolution}\end{BookExample}
\begin{BookExercise}\BookQuestion{Tính $(x^3)'$ (chương~\ref{ch:d}).}\end{BookExercise}
\BookNote[kind=tip]{Chú ý điều kiện.}
\begin{BookSummary}Tổng kết.\end{BookSummary}
\BookPrintSolutions
\end{document}
```

### 17.8 `build.lua` của lõi

```lua
module = "tsbook"
sourcefiledir = "src"
sourcefiles   = {"*.cls", "*.sty"}
installfiles  = {"*.cls", "*.sty"}
testfiledir   = "testfiles"
checkengines  = {"luatex"}
stdengine     = "luatex"
checkformat   = "latex"
checkruns     = 1
-- default style used by the tests lives in a sibling project
function checkinit_hook()
  return cp("tsstyle-plain.sty", "../styles/plain/src", testdir)
end
```

### 17.9 Test hồi quy

```latex
\input{regression-test}
\documentclass{tsbook}
\begin{document}
\START
\TEST{all-components-implemented}{\BookCheckComplete \TYPE{checked}}
\TEST{numbering-and-label}{%
  \BookChapter{A} \BookSection{B}
  \TYPE{current=\csname @currentlabel\endcsname}}
\END
```
