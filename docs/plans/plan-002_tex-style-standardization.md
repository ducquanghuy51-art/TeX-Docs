# Kế hoạch 002: Xây lại sạch `TeX-Style Packages` theo `TSS 2.0`

> Trạng thái: **K1–K7 đã chốt ([adr-001](../design/adr-001_tex-style-rebuild.md)); P0, P1, P2 đã xong** · Cập nhật: 2026-12-19
> Tiêu chuẩn đích: [tex-style-standard-guide.md](../guides/tex-style-standard-guide.md) · Hiện trạng: [review-003](../reviews/review-003_tex-style-packages.md)
> `Old/` = `TeX Packages/TeX-Style Packages/Book/` (chỉ để tham chiếu). `Library/` = `TeX Packages/TeX-Style Packages/Library/` (thư viện mới).

## 1. Định hướng

**Viết mới từ đầu, không tương thích ngược.** Thư viện cũ không được sửa, chỉ dùng làm mẫu thiết kế, rồi bị gỡ khi thư viện mới thay thế xong.

| Mã | Quyết định | Hệ quả |
| :--- | :--- | :--- |
| K1 | Không alias, không lớp tương thích, không tệp chuyển hướng | Tài liệu cũ sửa theo thư viện mới hoặc bỏ |
| K2 | Xây ở cây mới `Library/`, đóng băng `Old/` | Không sửa lỗi trên gói cũ |
| K3 | Một lớp `tsbook`, phần lõi dùng chung, mỗi thiết kế là một style | Đổi thiết kế bằng `style=<tên>` |
| K4 | Chỉ LuaLaTeX | Bỏ pdfLaTeX và XeLaTeX |
| K5 | 100% expl3 | Không chép mã LaTeX2e cũ |
| K6 | Đặt tên trung tính, mô tả thiết kế | Bỏ tên gắn nhà xuất bản, giáo trình |
| K7 | Chỉ phông tự do có trong TeX Live, đủ chữ Việt | Không còn hồ sơ phông thương mại |

```latex
\documentclass[style=calculus-modern]{tsbook}
```

### 1.1 Mốc

| Mốc | Kết quả | Giai đoạn |
| :--- | :--- | :--- |
| M0 | Đóng băng, có bản tham chiếu và bảng kiểm kê thành phần | P0 |
| M1 | Công cụ kiểm tra và đồng bộ | P1 |
| M2 | Lõi `tsbook` chạy được với style `plain` | P2 |
| M3 | 3 style thí điểm đạt, chốt API 1.0 | P3 |
| M4 | 14/14 style đạt C2 | P4 |
| M5 | `TeX Editor` chuyển xong, gỡ `Old/` | P5 |
| M6 | Style được chọn đạt C3 và phát hành | P6 |

Cỡ việc: **N** (nhỏ) · **V** (vừa) · **L** (lớn).

## 2. Vì sao xây lại

Đo ngày 2026-12-19 trên TeX Live 2026:

- Đồng bộ rồi nạp thử chỉ đạt **5/14** gói; `showcase.tex` dựng được **10/14**.
- 9/14 gói mất tệp khi đồng bộ (01, 04, 08–14).
- 08, 10, 11 gọi phông `SourceSansPro` không còn trong TeX Live; 12 đòi phông thương mại.
- 13, 14 mất chữ tiếng Việt ở phần chữ viết tay.
- Mỗi gói một tiền tố, một cơ chế tùy chọn, một bộ hộp và mục lục riêng (review-003, mục 3).

Sửa từng gói rồi mới chuẩn hóa sẽ làm hai lần cùng một việc.

## 3. Cần duyệt

Đã duyệt ngày 2026-12-19: K1 (theo yêu cầu), K3 (một lớp `tsbook`), K4 (chỉ LuaLaTeX), K6 cùng bảng tên ở mục 4. K2 (cây mới `Library/`), K5 (100% expl3) và K7 (chỉ phông tự do) được nêu trước khi bắt đầu P0 và không bị phản đối ([adr-001](../design/adr-001_tex-style-rebuild.md)).

| Cổng | Việc | Lý do |
| :--- | :--- | :--- |
| A1 | Commit hoặc gác 20 tệp đang sửa dở (Compute, `sync-packages.mjs`) | Không thuộc kế hoạch này |
| A2 | Xác nhận K2, K5, K7 | Khó đổi sau P2 |
| A3 | Xóa `Old/`, PDF/PNG trong Git, mã editor gắn gói cũ | Xóa |
| A4 | Thêm `LICENSE` | Quyết định của chủ sở hữu |
| A5 | Push, tạo PR, tag, phát hành | Đưa ra ngoài |

## 4. Kiến trúc đích

```text
Library/
├── core/                 # lớp tsbook + mô-đun tsbook-*
├── styles/<tên>/         # mỗi style một dự án: tsstyle-<tên>*.sty
├── template/             # khung style mới
├── AGENTS.md
└── README.md
```

| Cũ | Style mới (đã duyệt) | Ghi chú thiết kế |
| :--- | :--- | :--- |
| 01 `stewartvn` | `calculus-classic` | Giáo trình giải tích, lề ghi chú |
| 02 `pearson-cp1` | `further-pure` | Huy hiệu, tab trang |
| 03 `vnsolmanual` | `solution-manual` | Lời giải, thang điểm, QR |
| 04 `vnthptbook` | `highschool-vn` | Đề thi, dữ liệu câu hỏi, tiếp cận |
| 05 `olympiadbook` | `olympiad-contest` | Gợi ý và lời giải dồn cuối |
| 06 `vnolympiad` | `olympiad-topic` | Định lý, hình học |
| 07 `cornellnote` | `cornell` | Bố cục cột gợi ý |
| 08 `pearson_physics` | `physics-university` | Vector, khung chiến lược |
| 09 `calcet` | `calculus-modern` | Mở chương, hộp định lý |
| 10 `alevelpm1` | `pure-mathematics` | Checklist, ảnh mở chương |
| 11 `ib-physics` | `physics-diploma` | Lề, đồ thị, câu hỏi thi |
| 12 `igcsemath` | `math-coursebook` | Ví dụ giải mẫu, đồ họa đầu trang |
| 13 `mcs` | `math-lower-secondary` | Minh họa, chữ viết tay |
| 14 `igcsebook` | `math-topics` | Chủ đề, chỉ mục, đường coverage |

## 5. P0: Đóng băng và kiểm kê (M0)

| Mã | Việc | Xong khi | Cỡ |
| :--- | :--- | :--- | :---: |
| P0-01 | Ổn định cây làm việc (A1) | `git status` sạch | N |
| P0-02 | Tag `style-legacy` tại chỗ; ghi vào `Old/README` là đóng băng | Tag tồn tại | N |
| P0-03 | Ảnh tham chiếu từng trang: 10 gói dựng được; 08, 10, 11 lấy `showcase.pdf` đã commit; 12 dựng trong bản sao tạm với phông thay thế | 14 bộ ảnh trong `Library/reference/` (không commit) | V |
| P0-04 | **Kiểm kê thành phần** của 14 gói từ `api-reference.md`, `showcase`, `design/` | `docs/design/component-inventory.md`: mỗi thành phần ghi *chuẩn*, *mở rộng của lõi* hoặc *bỏ* | L |
| P0-05 | Chép đặc tả thiết kế còn giá trị sang thư mục style mới | 14 `design/master-spec.md` | V |
| P0-06 | Kiểm `raw/` trên mọi máy đang dùng (tệp không nằm trong Git) | Danh sách và nơi chuyển đến | N |
| P0-07 | ADR cho K1–K7 (A2) | Được duyệt | N |

P0-04 quyết định phạm vi của lõi, nên phải xong trước P2.

## 6. P1: Công cụ (M1)

Viết trước lõi để mọi mã mới được kiểm ngay.

| Mã | Việc | Đặc tả | Cỡ |
| :--- | :--- | :--- | :---: |
| P1-01 | Viết lại `scripts/sync-packages.mjs` | Nhóm Style chỉ đọc `Library/{core,styles/*}/src`, chép phẳng cả `assets/`; trùng tên thì thoát mã 1; chỉ xóa tệp cũ có trong `manifest.json`; giữ phần Compute | V |
| P1-02 | `scripts/check-style.mjs` | Cấu trúc, tên tệp, đường dẫn nạp, khóa `kebab-case`, lệnh LaTeX2e cấm, màu viết số, thiếu thành phần; 0 dự án thì lỗi | V |
| P1-03 | `scripts/style-ci.mjs` | Đồng bộ vào thư mục tạm, dựng `conformance` và `showcase` cho từng style chỉ với thư mục đó; giới hạn thời gian, chạy song song 4 | V |
| P1-04 | `scripts/style-visual.mjs` | PDF → PNG bằng `rungs` (**chưa thử**); chế độ so cạnh nhau với ảnh cũ để duyệt mắt; chế độ băm để hồi quy sau khi duyệt | V |
| P1-05 | `scripts/verify-style.ps1` | Một lệnh chạy P1-02 → 04 và `l3build check` | N |

## 7. P2: Lõi `tsbook` (M2)

Xuất phát từ gói mẫu ở phụ lục tiêu chuẩn (đã dựng được). Mỗi mô-đun kèm test `.lvt` và mục trong `api-reference.md`.

| Mã | Mô-đun | Nội dung | Cỡ |
| :--- | :--- | :--- | :---: |
| P2-01 | `tsbook.cls` | Tùy chọn `style, mode, color, lang, solutions, draft, paper`; kiểm engine; thứ tự nạp | N |
| P2-02 | `tsbook-api` | Lệnh `\Book...`, khóa, cơ chế `\tsbook_implement:nn`, kiểm thiếu | V |
| P2-03 | `tsbook-tokens` | Token màu, kích thước, chữ; API khai báo và ghi đè; kiểm token lạ | V |
| P2-04 | `tsbook-fonts`, `tsbook-lang` | Phông tự do, tiếng Việt, tiếng Anh, nhãn tự động | V |
| P2-05 | `tsbook-layout` | Khổ giấy, lưới, cột lề, `screen`/`print`, bleed | V |
| P2-06 | `tsbook-headings` | Chương, mục, mở chương, đầu và chân trang, đúng `\label` | V |
| P2-07 | `tsbook-boxes` | Hộp ngắt trang, nhãn, biểu tượng, biến thể theo `kind` | V |
| P2-08 | `tsbook-exercises` | Ví dụ, lời giải, câu hỏi, điểm, gom đáp án và in cuối | L |
| P2-09 | `tsbook-margin` | Ghi chú lề bằng Lua, không chồng nhau | L |
| P2-10 | `tsbook-floats`, `tsbook-math` | Hình, bảng, chú thích, công thức | V |
| P2-11 | `tsbook-toc`, `tsbook-index`, `tsbook-frontmatter` | Mục lục, chỉ mục, bìa, trang đầu | V |
| P2-12 | `tsbook-a11y` | Metadata, bookmark, văn bản thay thế, tương phản | V |
| P2-13 | `tsbook-compute` | Cầu nối `tc*`, nạp `*Compute` khi bật | N |
| P2-14 | `template/`, style `plain` | Khung style mới | N |
| P2-15 | `Library/AGENTS.md`, `user-guide.md`, `api-reference.md` | Tài liệu lõi | V |

**Cổng ra P2:** mọi thành phần trong kiểm kê đánh dấu *chuẩn* hoặc *mở rộng* đều có trong lõi; `plain` đạt `verify-style`; không style nào cần định nghĩa lại `\Book...`.

## 8. P3: Thí điểm (M3)

Chọn ba thiết kế khó và khác nhau nhất để thử giới hạn của lõi.

| Mã | Style | Thử điều gì | Cỡ |
| :--- | :--- | :--- | :---: |
| P3-01 | `math-topics` | Lề, chỉ mục, Lua cấp trang | L |
| P3-02 | `olympiad-contest` | Gợi ý và lời giải dồn cuối; `TeX Editor` đang phụ thuộc | L |
| P3-03 | `cornell` | Bố cục không theo dạng sách | L |
| P3-04 | Rà soát | Sửa lõi, chốt API 1.0, cập nhật tiêu chuẩn | V |

### 8.1 Quy trình cho mỗi style

1. Đọc ảnh tham chiếu, đặc tả và kiểm kê.
2. Tạo dự án từ `template/`.
3. Token và phông.
4. Bố cục, đầu và chân trang, mở chương.
5. Cài lại các thành phần khác với mặc định.
6. Phần mở rộng riêng, chỉ khi lõi không biểu đạt được (ghi ADR).
7. `showcase.tex` viết mới bằng `\Book...`.
8. So cạnh nhau với bản cũ; ghi khác biệt chấp nhận và thành phần bỏ.
9. `verify-style` đạt; `README`, `api-reference`, `CHANGELOG`.

**Xong khi:** `conformance` và `showcase` dựng sạch từ cài đặt phẳng; 0 `Missing character`; `check-style` không ngoại lệ; thiết kế được bạn duyệt bằng mắt. Không yêu cầu giống bản cũ từng điểm ảnh.

## 9. P4: Mười một style còn lại (M4)

| Đợt | Mã | Style | Điểm cần chú ý | Cỡ |
| :-: | :--- | :--- | :--- | :---: |
| 1 | P4-01 | `calculus-modern` | Mở chương phức tạp | V |
| 1 | P4-02 | `calculus-classic` | Lề, lời giải cuối sách | V |
| 1 | P4-03 | `physics-university` | Hình vector là nội dung sách, chuyển vào `examples/` | V |
| 1 | P4-04 | `physics-diploma` | Đồ thị, đơn vị | V |
| 2 | P4-05 | `pure-mathematics` | Đo chữ bằng Lua trong bản cũ: đánh giá có cần giữ | V |
| 2 | P4-06 | `math-coursebook` | Sinh lại đồ họa; dữ liệu mục lục ra khỏi gói | V |
| 2 | P4-07 | `math-lower-secondary` | Chọn phông viết tay đủ chữ Việt | V |
| 2 | P4-08 | `further-pure` | Huy hiệu, tab trang | V |
| 3 | P4-09 | `solution-manual` | Thang điểm, QR | V |
| 3 | P4-10 | `highschool-vn` | Lớn nhất về dữ liệu đề và tiếp cận | L |
| 3 | P4-11 | `olympiad-topic` | Liên kết `fastgeo` qua `tsbook-compute` | V |

Các style trong một đợt độc lập với nhau. Lỗi của lõi sửa trong `core/` và chạy lại toàn bộ style đã xong.

**Cổng ra P4:** 14/14 đạt C2 bằng một lệnh `verify-style`.

## 10. P5: Chuyển đổi và gỡ bỏ (M5)

| Mã | Việc | Xong khi | Cỡ |
| :--- | :--- | :--- | :---: |
| P5-01 | Thay `builtin_packages/olympiadbook.sty` và phần nhúng liên quan bằng lõi và style mới | `cargo test` đạt | V |
| P5-02 | Sửa `ui/src/data/themes/book.ts`, `snippets.ts`, `styleLine.ts`, `services/rootIncludes.ts`, `src-tauri/src/commands/packages.rs` | Test UI và Rust đạt | V |
| P5-03 | Viết lại `demos/book-olympiad` theo `tsbook` | Biên dịch được trong editor | N |
| P5-04 | Kiểm `fasttex-daemon` chọn LuaLaTeX cho `tsbook`; đo ảnh hưởng tới cache preamble | Có cách chọn engine rõ ràng | V |
| P5-05 | Tài liệu: sửa `AGENTS.md` gốc và `.gitignore`; đánh dấu `review-003` đã đóng; bỏ tài liệu cũ không còn đúng | Không liên kết chết tới `Old/` | N |
| P5-06 | Dọn `~/.fasttex/packages` theo manifest cũ | Không còn tệp style cũ | N |
| P5-07 | Xóa `Old/` sau khi xong P0-06 (A3) | `Library/` là nguồn duy nhất | N |

Xóa `Old/` vẫn khôi phục được phần đã commit qua tag `style-legacy`; tệp ngoài Git thì không.

## 11. P6: Xuất bản (M6)

| Mã | Việc | Cỡ |
| :--- | :--- | :---: |
| P6-01 | Chọn style phát hành đầu tiên (A5) | N |
| P6-02 | Log sạch, ngắt trang, bản `print` (TYP-1–5) | V |
| P6-03 | Tiếp cận (ACC-1–6), thử `\DocumentMetadata` | V |
| P6-04 | Nội dung mẫu đúng và có quyền sử dụng (CNT-1–3) | V |
| P6-05 | Đóng gói, tag `style/<tên>/vX.Y.Z` (A4, A5) | N |
| P6-06 | Giảm dung lượng repo; viết lại lịch sử Git chỉ khi bạn yêu cầu riêng | N |

## 12. Tiến độ

- [x] P0 Đóng băng, kiểm kê (01–07): [review-004](../reviews/review-004_style-p0.md)
- [x] P1 Công cụ (01–05): [review-005](../reviews/review-005_style-p1.md)
- [x] P2 Lõi (01–15): [review-006](../reviews/review-006_style-p2.md)
- [x] P3 Thí điểm (01–04): đã duyệt bằng mắt 2026-12-19 ([review-007](../reviews/review-007_style-p3.md))
- [x] P4 Mười một style (01–11): đã duyệt bằng mắt 2026-12-19 ([review-008](../reviews/review-008_style-p4.md))
- [x] P5 Chuyển đổi (01–07): xong; chưa thử biên dịch demo bằng thao tác trong giao diện ([review-009](../reviews/review-009_style-p5.md))
- [ ] P6 Xuất bản (01–06): 02, 03 đã kiểm; 04 còn CNT-1 và rà quyền; 01, 05 chờ chọn style; 06 đã đo ([review-011](../reviews/review-011_style-p6.md))

Phụ thuộc: P0 → P2; P1 → P2; P2 → P3 → P4 → P5 → P6. P1 làm song song được với P0-03 đến P0-05.

Mỗi giai đoạn một nhánh, mỗi mã việc một commit; cuối giai đoạn có báo cáo trong `docs/reviews/`.

## 13. Rủi ro

| Rủi ro | Dấu hiệu | Ứng phó |
| :--- | :--- | :--- |
| Lõi quá tổng quát, khó hoàn thành | P2 kéo dài, nhiều tùy biến chưa ai dùng | Chỉ làm thành phần có trong kiểm kê |
| Lõi không đủ cho thiết kế lạ | Style phải ghi đè nội bộ lõi | Thí điểm khó trước; API chỉ chốt ở P3-04 |
| Mất tính năng khi viết lại | Thành phần cũ không có trong bản mới | Kiểm kê P0-04; mỗi mục bỏ phải ghi rõ |
| Thời gian dài không có bản dùng được | | `Old/` vẫn dùng trực tiếp được trong repo cho tới P5 |
| Editor hỏng khi gỡ gói cũ | Test UI hoặc Rust lỗi | P5-01 đến 04 xong mới xóa |
| LuaLaTeX chậm trong editor | Thời gian biên dịch tăng | Đo ở P3, trước khi nhân rộng |
| Mất `raw/` khi xóa `Old/` | | P0-06 |
| Phiên khác sửa cùng tệp | `git status` có thay đổi lạ | Kiểm trước mỗi việc; không ghi đè |
