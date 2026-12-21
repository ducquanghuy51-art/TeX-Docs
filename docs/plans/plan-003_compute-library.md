# Plan 003: Đặc tả `TeX-Compute Library` (bản 5)

> Ngày: 2026-12-19. Trạng thái: **bản nháp, chờ duyệt**. Chưa tạo thư mục mã.
> Căn cứ: [review-010](../reviews/review-010_tex-compute-packages-followup.md), `design-018` và `tools/numcheck.py` trong `TeX-Compute Packages`.
> Từ khóa **PHẢI**, **CẤM** là quy tắc có máy kiểm tra, không đạt thì không được gộp mã.
>
> **Cập nhật 2026-12-21: thư viện chỉ còn driver `draw`.** Driver `explain` (bảng, lời giải, đề thi) và mọi nội dung liên quan đã bị gỡ theo quyết định của người dùng; các chỗ nhắc `explain` bên dưới là lịch sử hoặc đã được đính chính tại chỗ.

## 0. Mục tiêu đo được

Thứ tự ưu tiên khi xung đột: **đúng → dự đoán được → nhanh → gọn**.

| Mã | Mục tiêu | Ngưỡng |
| :--- | :--- | :--- |
| G1 | Kết quả chính xác khớp oracle Python | 100%, không có kết quả sai im lặng |
| G2 | Nạp một gói, không driver | ≤ 0,5 giây trên mức tài liệu rỗng |
| G3 | Tốc độ từng phép tính | Không chậm hơn gói cũ; vòng nóng nhanh hơn ≥ 2 lần |
| G4 | Hồi quy tốc độ giữa hai commit | Không quá 10% |
| G5 | Lệnh công khai, thông báo lỗi, khóa có test và tài liệu | 100% |
| G6 | Cảnh báo trong log khi biên dịch test và tài liệu | 0 |
| G7 | Phần tử nhìn thấy được tùy chỉnh bằng theme mà không sửa thư viện | 100% |

### 0.1 Mốc hiện tại (bản `3ce774b`)

Thời gian nạp trừ tài liệu rỗng, `pdflatex`, trung vị 5 lần:

| fastcalc | fastgraph | fastgeo | fastprob | fastlinalg | fastseq | fasttrig | fastset | faststats |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2,0 s | 1,9 s | 1,6 s | 1,3 s | 1,1 s | 0,9 s | 0,9 s | 0,5 s | 0,1 s |

Chi phí một phép (20.000 lần lặp): gán `\int` khoảng 4 µs, nhân bằng `l3fp` khoảng 430 µs, `sqrt` và `sin` khoảng 1.700 µs.

**Độ tin cậy thấp:** đo khi máy đang chạy nhiều phiên kiểm thử (tài liệu rỗng đã mất 2,8 giây). Chỉ dùng được tỉ lệ: `l3fp` đắt hơn số nguyên khoảng 100 lần. Bước 0 đo lại trên máy rảnh và lưu vào `bench/baseline.json`.

## 1. Nguyên tắc

1. Viết mới khung, chuyển thuật toán từ gói cũ sang. Không cần tương thích ngược.
2. Giữ tên thư mục gói, tên gói LaTeX và tiền tố lệnh. Xây xong thì xóa gói cũ.
3. Một việc chỉ làm ở một nơi: hai gói cùng cần thì nằm trong `core`.
4. Theo thông lệ của nhóm LaTeX3: nguồn `.dtx`, `l3doc`, `l3build`, quy ước tên `expl3`.
5. Không tối ưu khi chưa đo; không chốt thiết kế nóng khi chưa có hai phương án được đo.

## 2. Cấu trúc thư mục

```text
TeX Packages/TeX-Compute Library/
├── AGENTS.md  README.md  LICENSE  VERSION
├── keys.toml              # từ điển khóa chung (mục 6.2)
├── build-common.lua       # cấu hình l3build dùng chung
├── tools/                 # check.py, oracle.py, bench.py, templates/
├── bench/                 # baseline.json
├── docs/                  # design/ plans/ reviews/
├── core/                  # gói tccore
└── FuncCompute/ GeoCompute/ GraphCompute/ ...
```

Mỗi gói, kể cả `core`, **chỉ có đúng**:

```text
<Pkg>/
├── package.toml  build.lua  README.md  CHANGELOG.md
├── src/          # <name>.dtx, <name>-<module>.dtx: tính toán
├── drivers/      # <name>-draw.dtx (nếu có)
├── testfiles/    # .lvt, .tlg
└── bench/        # .tex đo tốc độ
```

`package.toml` khai báo tên, tiền tố, module và phụ thuộc:

```toml
name     = "fastprob"
prefixes = ["Prob"]

[modules]            # tên = các module được phép phụ thuộc
msg       = []
parse     = ["msg"]
store     = ["msg"]
solve-urn = ["parse", "store"]
access    = ["store"]

[drivers]
draw = ["access"]
```

## 3. Mã nguồn

### 3.1 Tệp

| Mã | Quy tắc |
| :--- | :--- |
| S1 | PHẢI viết nguồn bằng `.dtx`: mã và đặc tả `l3doc` cùng tệp |
| S2 | `.sty`, `.code.tex` do `l3build unpack` sinh, CẤM đưa vào Git |
| S3 | Một điểm vào `<name>.sty`: chỉ khai báo tùy chọn và nạp module bằng `\file_input:n` |
| S4 | Tên module: `msg`, `parse`, `store`, `solve-<chủ-đề>`, `access`, `export`. Driver: chỉ `draw`, tách tệp thì thêm `-<chủ-đề>` |
| S5 | CẤM tên theo đợt phát triển: `batch`, `phase`, `m1`, `v2`, `extra`, `misc` |
| S6 | Mỗi tệp ≤ 600 dòng mã, mỗi hàm ≤ 60 dòng; ngoại lệ ghi lý do trong `package.toml` |

### 3.2 Ngôn ngữ

| Mã | Quy tắc |
| :--- | :--- |
| L1 | Chỉ expl3. CẤM `\def`, `\edef`, `\newcommand`, `\makeatletter` |
| L2 | Nội bộ `\__<name>_<module>_...`; biến `\l__...`, `\g__...`, hằng `\c__...` |
| L3 | CẤM gọi hàm `__` của gói khác hoặc của kernel |
| L4 | Chữ ký đối số PHẢI đúng kiểu; hàm mở rộng được không chứa phép gán |
| L5 | PHẢI đạt khi bật `\debug_on:n { check-declarations, deprecation }` |
| L6 | `src/` không có TikZ, màu, định dạng chữ, chuỗi hiển thị ngoài `msg` |
| L7 | Gói chỉ phụ thuộc `tccore`, không nạp gói `*Compute` khác |
| L8 | Không rò rỉ: nạp gói không đổi catcode, không định nghĩa gì ngoài tên đã khai báo |

## 4. Lõi `tccore`

| Module | Cung cấp |
| :--- | :--- |
| `bigint`, `rat` | Số nguyên lớn, phân số chính xác |
| `surd` | Căn thức, bội của π |
| `number` | Đọc, định dạng, làm tròn, `vi/en` |
| `parse`, `store` | Đọc đầu vào; kho đối tượng `{id.trường}` |
| `setup`, `command`, `msg` | Khóa, phạm vi, đăng ký lệnh, thông báo lỗi chuẩn |
| `theme` | Một hệ theme cho mọi driver (mục 7) |
| `lua` | Tăng tốc trên LuaTeX |

- Số chỉ có hai kiểu: **chính xác** và **thực** (`l3fp`). Module giải toán không tự viết kiểu số.
- Hàm công khai của lõi là hợp đồng có chữ ký, ghi rõ mở rộng được hay không, độ phức tạp và test.
- Lõi số thay đề xuất `NumCompute` của `design-018`: cùng nội dung, đặt trong `tccore`.
- Nền ứng viên là kernel của `GraphCompute` (số lớn và mở rộng được). Chỉ chốt sau khi đo với kernel của `Prob` và `LinAlg`.
- Phải xử lý số vượt 32 bit: kernel của `Func` và `Trig` hiện hỏng 4/9 ca đối chiếu, ví dụ `1/99991 + 1/99989`.

## 5. Tốc độ

### 5.1 Quy tắc thiết kế

| Mã | Quy tắc |
| :--- | :--- |
| P1 | Đường nhanh: toán hạng dưới 9 chữ số, tích không tràn thì dùng `\int`; còn lại mới sang `bigint` |
| P2 | Phép tính chính xác CẤM đi qua `l3fp` |
| P3 | CẤM `\fp_` trong vòng lặp nóng khi số nguyên hoặc phân số làm được |
| P4 | CẤM nối dần vào một `tl`/`seq` dài trong vòng lặp bậc hai; dùng `\int_step` với csname hoặc `intarray` |
| P5 | Truy xuất `{id.trường}` là O(1) theo số đối tượng |
| P6 | Module `solve-*` nặng và driver nạp **trễ**, khi gọi lệnh đầu tiên cần tới, hoặc qua tùy chọn |
| P7 | Kết quả trung gian đắt (giai thừa, tổ hợp, số nguyên tố) được nhớ trong phạm vi tài liệu |
| P8 | Lua là tăng tốc tùy chọn: có hay không kết quả PHẢI giống từng ký tự |
| P9 | Mỗi `solve-*` ghi độ phức tạp và giới hạn đầu vào; vượt giới hạn thì báo lỗi, không treo |

Nạp trễ (P6) phải thử trong nhóm TeX, `beamer` và ô bảng; module nào không nạp trễ an toàn được thì nạp ngay.

### 5.2 Đo

- `tools/bench.py` đo thời gian nạp và các bài trong `bench/`, lấy trung vị, báo tỉ lệ so với một phép chuẩn để bớt phụ thuộc máy.
- Đo bằng `\sys_timer:`, không cần gói ngoài.
- Sai lệch quá ngưỡng G4 là hỏng kiểm tra.

## 6. Giao diện người dùng: mọi lệnh đều là key-value

```latex
\usepackage{fastprob}                 % chỉ tính toán
\usepackage[draw]{fastprob}           % thêm hình vẽ
```

Một tùy chọn `draw`, mặc định tắt. Bảng và lời giải (tùy chọn `explain`, `table` cũ) không còn trong thư viện.

### 6.1 Một dạng lệnh duy nhất

```latex
\<P><Động từ><Đối tượng>{ <khóa> = <giá trị>, ... }
```

Ví dụ (tên lệnh và khóa nghiệp vụ chỉ để minh họa, chốt khi thiết kế từng gói):

```latex
\ProbSolveUrn{
  id     = u1,
  colors = {red = 5, blue = 3},
  draws  = 2,
  event  = {red = 2},
}
\ProbPrint{ from = u1.probability, decimals = 3 }
\ProbDrawTree{ id = u1, theme = chalkboard-edu }
```

| Mã | Quy tắc |
| :--- | :--- |
| K1 | Mỗi lệnh có đúng **một** đối số bắt buộc chứa danh sách `khóa = giá trị`; CẤM đối số vị trí, `[...]` và dấu `*` |
| K2 | Thứ tự khóa không ảnh hưởng kết quả: đọc hết rồi mới thực thi |
| K3 | Mỗi khóa khai báo kiểu: số, phân số, điểm, danh sách, `id`, lựa chọn, đúng/sai; sai kiểu báo `bad-input` |
| K4 | Khóa lạ báo `unknown-key` kèm tên gần đúng; khóa lặp báo lỗi; thiếu khóa bắt buộc báo `missing-key` |
| K5 | Giá trị chứa dấu `,` hoặc `=` đặt trong `{}`; khóa đúng/sai viết được gọn (`simplify` = `simplify = true`) |
| K6 | Dùng chung một **từ điển khóa**: một tên chỉ có một nghĩa và một kiểu trong cả thư viện |

**Ngoại lệ duy nhất:** `\<P>Val{<id>.<trường>}`. Lệnh này phải mở rộng được và thường lồng trong công thức hay phép tính khác, nên giữ một đối số ngắn.

### 6.2 Từ điển khóa

Tệp `keys.toml` ở gốc thư viện giữ: tên, kiểu, nghĩa, mặc định. Gói thêm khóa nghiệp vụ vào `package.toml`; `check.py` báo lỗi khi trùng tên mà khác nghĩa hoặc khác kiểu.

| Khóa | Nghĩa |
| :--- | :--- |
| `id` | Đối tượng được tạo hoặc dùng |
| `from` | Giá trị nguồn, dạng `id.trường` |
| `into` | Macro nhận kết quả |
| `preset` | Nhóm khóa đã đặt tên |
| `theme`, `style` | Hình thức (mục 7) |
| `number` | `exact` (mặc định), `float` |
| `decimals` | Số nguyên ≥ 0, không có mặc định: bỏ trống thì in phân số chính xác |
| `locale` | `vi` (mặc định), `en` |
| `on-error` | `error` (mặc định), `warning`, `silent` |

Mọi khóa viết `kebab-case`, không alias. Không tính chính xác được thì báo `not-exact`, CẤM tự đổi sang `float`.

### 6.3 Lệnh chung, do lõi sinh từ tiền tố

| Lệnh | Khóa chính | Việc |
| :--- | :--- | :--- |
| `\<P>Setup{...}` | khóa chung | Đặt mặc định trong nhóm TeX hiện tại |
| `\<P>Get{...}` | `from`, `into` | Gán giá trị vào macro |
| `\<P>Print{...}` | `from`, `decimals` | In đã định dạng |
| `\<P>Clear{...}` | `id` hoặc `all` | Xóa đối tượng |
| môi trường `<P>Scope` | khóa chung, trong `[...]` theo cú pháp môi trường | Cô lập khóa và đối tượng |

Môi trường và `\usepackage` là hai chỗ duy nhất khóa nằm trong `[...]`.

### 6.4 Ba tầng lệnh: phân biệt ngay từ cách viết tên

| Tầng | Dành cho | Dạng tên | Cam kết |
| :--- | :--- | :--- | :--- |
| **Người dùng** | Người soạn tài liệu, người làm theme | `\ProbSolveUrn`, `\TCTheme` (CamelCase, không cần `\ExplSyntaxOn`) | Ổn định theo SemVer |
| **Nhà phát triển** | Người viết gói mở rộng, bộ vẽ, lớp tài liệu | `\tc_rat_add:nnN`, `\fastprob_urn_solve:n` (chuẩn expl3, có chữ ký) | Ổn định theo SemVer |
| **Nội bộ** | Chỉ chính gói đó | `\__fastprob_...`, `\__tc_...` | Không cam kết, đổi bất cứ lúc nào |

| Mã | Quy tắc |
| :--- | :--- |
| A1 | Lệnh người dùng chỉ là vỏ: đọc khóa rồi gọi hàm tầng nhà phát triển, không chứa thuật toán |
| A2 | Lệnh người dùng dùng key-value (6.1); hàm nhà phát triển dùng đối số theo chữ ký expl3 |
| A3 | Mỗi việc làm được bằng lệnh người dùng đều làm được bằng hàm nhà phát triển |
| A4 | Gói và bộ vẽ CẤM gọi lệnh người dùng từ bên trong mã của mình |
| A5 | Không gọi hàm `__` từ ngoài mô-đun sở hữu; TeX không chặn được nên `check.py` kiểm tra |

Trong tầng người dùng, mỗi lệnh có mức **cơ bản** hoặc **nâng cao**. Nâng cao là lệnh đòi người dùng viết mã TikZ hay TeX (ví dụ thay bộ vẽ); tài liệu cơ bản không cần tới.

### 6.5 Nhóm lệnh người dùng

Tiêu chí phân nhóm là **lệnh tác động vào đâu**: cấu hình, kho đối tượng hay trang giấy.

| Nhóm | Lệnh | Đổi cấu hình | Ghi kho | Ra trang | Tùy chọn gói |
| :--- | :--- | :---: | :---: | :---: | :--- |
| N1 Cấu hình | `Setup`, `Scope`, `\TCDefinePreset` | Có | Không | Không | Không |
| N2 Khai báo | `Define...` | Không | Có | Không | Không |
| N3 Tính toán | `Solve...` | Không | Có | Không | Không |
| N4 Truy xuất | `Val`, `Get`, `Print` | Không | Không | Chỉ `Print`, một giá trị | Không |
| N5 Trình bày | `Draw...` | Không | Không | Có | `draw` |
| N6 Hình thức | `\TCTheme`, `\TCDefineTheme`, `\TCStyle`, `\TCSetRenderer` | Có (hình thức) | Không | Không | Không |
| N7 Quản lý | `Clear`, `\TCShow` | Không | Chỉ `Clear` (xóa) | Chỉ `\TCShow`, vào log | Không |
| N8 Trao đổi | `Export...` | Không | Không | Ra tệp | Không |

Cách xếp một lệnh mới, hỏi lần lượt và dừng ở câu đúng đầu tiên:

1. Đổi hình thức? → N6.
2. Đổi cách tính hay mặc định? → N1.
3. Ghi vào kho? Khai báo dữ kiện → N2; suy ra kết quả → N3; xóa → N7.
4. Ghi ra tệp? → N8.
5. Đưa nội dung ra trang? Một giá trị → N4; hình, bảng, lời giải → N5.
6. Chỉ đọc? Lấy giá trị → N4; xem thông tin gỡ lỗi → N7.

- Một lệnh thuộc **đúng một** nhóm. Lệnh rơi vào hai cột "Có" là thiết kế sai và phải tách ra.
- N5 không tính toán: thiếu kết quả thì báo lỗi, không tự gọi `Solve`.
- Trong N2, N3, N5, lệnh xếp tiếp theo **đối tượng** (`Urn`, `Tree`, `Triangle`), đúng tên đối tượng ở cả ba nhóm.
- Tiền tố: `Calc`, `Geo`, `Graph`, `LP`, `Prob`, `Seq` và `Fin`, `Set` và `Logic`, `Stat`, `Trig`.
- Các cột của bảng là hợp đồng: test sinh tự động kiểm tra, ví dụ lệnh N3 không tạo ra ký tự nào trên trang.

### 6.6 Nhóm hàm cho nhà phát triển

Phân theo mô-đun cung cấp; tên có dạng `\<mô-đun>_<đối-tượng>_<động-từ>:<chữ-ký>`.

| Nhóm | Mô-đun | Việc |
| :--- | :--- | :--- |
| D1 Số học | `bigint`, `rat`, `surd`, `number` | Tính và định dạng |
| D2 Dữ liệu | `parse`, `store` | Đọc đầu vào, đọc ghi đối tượng |
| D3 Đăng ký | `setup`, `command` | Khai báo khóa, lệnh, đối tượng |
| D4 Lỗi | `msg` | Thông báo chuẩn |
| D5 Mở rộng hình thức | `theme` | Vai trò, token, hợp đồng bộ vẽ |
| D6 Thuật toán | `<gói>_<chủ-đề>` | Hàm giải toán công khai của từng gói |

Mỗi hàm ghi trong tài liệu: chữ ký, mở rộng được hay không, độ phức tạp, trạng thái.

### 6.7 Sổ đăng ký lệnh

Gói không tự viết `\NewDocumentCommand`. Lệnh được sinh qua `\tc_command_new:nnn`, nên đọc khóa, báo lỗi và phạm vi giống nhau ở mọi gói. Khai báo trong `package.toml`:

```toml
[commands.ProbSolveUrn]
group  = "N3"
level  = "basic"          # basic | advanced
status = "stable"         # experimental | stable | deprecated
object = "Urn"
keys   = ["id", "colors", "draws", "event", "number"]
```

- `check.py` báo lỗi khi lệnh có trong mã mà không có trong sổ, hoặc ngược lại.
- Từ một sổ này sinh ra: bảng tra cứu, **hai tài liệu riêng** (người dùng và nhà phát triển), test hợp đồng nhóm, và dữ liệu phân nhóm cho `TeXAtlas`.
- Lệnh `deprecated` còn chạy, có cảnh báo, tới phiên bản chính kế tiếp.

### 6.8 Quản lý và theo dõi

```latex
\TCDefinePreset{ name = de-thi, decimals = 2, locale = vi }
\ProbPrint{ from = u1.probability, preset = de-thi }
\TCShow{ command = ProbSolveUrn }   % liệt kê khóa, kiểu, mặc định
\TCShow{ id = u1 }                  % liệt kê mọi trường của đối tượng
```

- Thứ tự ưu tiên khóa: mặc định → `\<P>Setup` → `Scope` → `preset` → khóa viết tại lệnh.
- Bảng khóa trong tài liệu PDF được sinh từ từ điển khóa, không viết tay.
- Cần tạo nhiều đối tượng thì dùng một khóa danh sách (`items`), không gọi lệnh hàng trăm lần.

### 6.9 Lỗi

Tên chuẩn: `unknown-id`, `unknown-field`, `unknown-key`, `bad-input`, `missing-key`, `no-solution`, `not-exact`, `limit-exceeded`, `driver-missing`. Thông báo có hai ngôn ngữ, nói rõ đầu vào sai và cách sửa. Sau lỗi, gói không để lại đối tượng dở dang.

## 7. Theme

Theme quyết định **mọi thứ nhìn thấy** của hình vẽ, bảng và lời giải. Theme CẤM làm đổi giá trị tính toán, tọa độ dữ liệu hay nội dung toán học.

### 7.1 Ba lớp

| Lớp | Là gì | Ví dụ |
| :--- | :--- | :--- |
| Token | Giá trị gốc: màu, độ dày nét, kiểu đứt, phông, cỡ dấu, khoảng cách | `color.primary`, `line.thick`, `font.label` |
| Vai trò | Phong cách của một loại phần tử, dựng từ token | `axis`, `curve.primary`, `prob.tree.edge` |
| Ghi đè tại chỗ | Khóa trên một hình hoặc một đối tượng | `style={...}` |

- Tên vai trò phân cấp và **kế thừa theo tên**: `prob.tree.edge` chưa khai báo thì lấy `tree.edge`, rồi `edge`, rồi `line`. Đổi `line` là đổi mọi đường; đổi `prob.tree.edge` chỉ đổi cạnh cây xác suất.
- Token màu giữ tên đang dùng chung với lớp tài liệu (`tcCanvas`, `tcInk`, `tcPrimary`, `tcSecondary`, `tcAccent`, `tcHighlight`, `tcMuted`, `tcAxis`, `tcGrid`).

### 7.2 Thứ tự ưu tiên (sau đè trước)

mặc định của lõi → theme cha → theme đang chọn → cầu nối lớp tài liệu (khi chọn `class-sync`) → `\TCStyle` của người dùng → phạm vi `<P>Scope` → khóa của hình → khóa của đối tượng

### 7.3 Lệnh, dùng chung cho mọi gói

```latex
\TCDefineTheme{
  name   = de-thi,
  parent = sgk-vietnam,
  tokens = { color.primary = {HTML}{1B365D}, line.thick = 1.1pt },
  roles  = { point = { mark = square, size = 2pt } },
}
\TCTheme{ name = de-thi }                       % theo nhóm TeX
\TCTheme{ name = chalkboard-edu, for = prob }   % chỉ một gói
\TCStyle{ role = graph.vertex, style = { fill = tcHighlight } }
\GeoDraw{ id = h1, theme = de-thi, style = { point = { fill = red } } }
```

Khóa của vai trò nhận **nguyên mọi khóa TikZ**, nên theme không bị giới hạn ở danh sách khóa do thư viện nghĩ ra. Không còn lệnh theme riêng theo gói.

### 7.4 Khi đổi phong cách là chưa đủ

| Cơ chế | Dùng để | Giao diện |
| :--- | :--- | :--- |
| Hook | Chèn thêm trước hoặc sau một phần tử, một hình | `\AddToHook{tc/draw/axis/after}` |
| Bộ vẽ thay thế | Tự vẽ hoàn toàn một loại phần tử | `\TCSetRenderer{ role = geo.point, code = \mypoint }` |
| Bố cục | Vị trí nhãn, chú giải, tiêu đề, khoảng cách | token `layout.*` |

Bộ vẽ thay thế nhận tham số **theo tên** (tọa độ, nhãn, giá trị, vai trò) theo hợp đồng được ghi trong tài liệu và giữ ổn định theo SemVer.

### 7.5 Cho gói và lớp tài liệu khác

- Theme là một tệp `tctheme-<tên>.code.tex`; `\TCTheme{ name = <tên> }` tự tìm và nạp. Ai cũng phát hành được theme mà không sửa thư viện.
- Gói ngoài khai báo vai trò mới (`\tc_theme_new_role:nn`) và token mới, có vai trò cha để mọi theme cũ vẫn áp dụng được.
- Lớp tài liệu (ví dụ `tsbook`) chỉ cần định nghĩa token `tc*`; `class-sync` đọc chúng.
- Năm theme có sẵn (`sgk-vietnam`, `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, `class-sync`) viết **hoàn toàn bằng API công khai**, làm mẫu cho người dùng.

### 7.6 In ấn và khả năng đọc

- `\TCTheme{ mode = bw }` (hoặc `color`) áp dụng cho mọi theme; ở `bw`, các đường được phân biệt bằng kiểu nét và dấu, không chỉ bằng màu.
- Theme có sẵn PHẢI đạt độ tương phản chữ/nền từ 4,5:1.

### 7.7 Quy tắc kiểm tra

| Mã | Quy tắc |
| :--- | :--- |
| H1 | Driver CẤM viết cứng màu, độ dày, phông, cỡ; mọi phần tử vẽ ra PHẢI đi qua một vai trò |
| H2 | Mọi vai trò và token có trong danh mục sinh tự động; `\TCShow{ theme }` in giá trị đang hiệu lực và nguồn của nó |
| H3 | Tên token, vai trò hoặc theme không tồn tại thì báo lỗi, không bỏ qua im lặng |
| H4 | Cùng đầu vào, mọi theme cho cùng giá trị tính toán |
| H5 | Tra cứu vai trò được nhớ theo theme, không giải lại chuỗi kế thừa cho từng phần tử |
| H6 | Không nạp `draw` thì theme không kéo TikZ vào |

## 8. Kiểm thử

| Mã | Quy tắc |
| :--- | :--- |
| T1 | `testfiles/<module>-NN.lvt`, ASCII, `pdftex` + `xetex` + `luatex` |
| T2 | 100% lệnh công khai, khóa và thông báo lỗi có test, kể cả đầu vào sai, biên và đảo thứ tự khóa (K2) |
| T3 | Test hợp đồng (lệnh chung, khóa, driver) sinh từ `tools/templates/` |
| T4 | `oracle.py`: đầu vào ngẫu nhiên với hạt giống cố định, so với `fractions` và thuật toán đối chứng Python (mở rộng từ `numcheck.py`) |
| T5 | Test cả nhánh Lua và nhánh TeX |
| T6 | Tương thích: `babel` tiếng Việt, `polyglossia`, `hyperref`, `beamer`, nạp đủ 9 gói cùng lúc |
| T7 | Driver: so ảnh trang với bản chuẩn |
| T8 | So với gói cũ; mọi sai khác được giải thích, rồi chuyển thành test `.lvt` |
| T9 | Theme: một theme thử đổi mọi token và vai trò, ảnh so chuẩn phải đổi theo; mỗi hook và bộ vẽ thay thế có test |

## 9. Tài liệu, phiên bản, phát hành

- `l3build doc` sinh PDF từ `.dtx`, tách tài liệu người dùng và tài liệu nhà phát triển: mọi lệnh công khai có cú pháp, khóa, ví dụ biên dịch được.
- Một `VERSION` cho cả thư viện, theo SemVer; `build-common.lua` ghi vào khi build.
- `l3build ctan` PHẢI chạy được: gói sẵn sàng nộp CTAN (chưa nộp nếu chưa được yêu cầu).
- Đầu ra của driver không được cản tagged PDF; hỗ trợ đầy đủ là mục tiêu sau.

## 10. Một lệnh kiểm tra, chạy cả trên CI

```powershell
python "TeX Packages/TeX-Compute Library/tools/check.py"
```

| Tầng | Nội dung | Khi nào |
| :--- | :--- | :--- |
| nhanh | cấu trúc, tên, quy tắc mã, tên khóa, độ phủ | mỗi commit |
| đầy đủ | `l3build check`, `oracle.py`, cài sạch, tài liệu | mỗi PR |
| hiệu năng | `bench.py` so `baseline.json` | mỗi PR đụng `src/` |

CI dùng GitHub Actions trên TeX Live hiện hành và năm trước.

## 11. Chuyển đổi và xóa gói cũ

Tên tệp trùng gói cũ, nên **CẤM đồng bộ gói mới** vào `~/.fasttex/packages/` khi đang phát triển. Mỗi gói chuyển nguồn một lần trong `sync-packages.mjs`.

Trước khi xóa gói cũ còn ba tính năng của `LinAlgCompute` cũ chưa có ở bản mới: vẽ từng bước trong `beamer`, chiếu đỉnh lên trục, hướng của miền không bị chặn (plan-005, mục 3).

Xóa gói cũ khi gói mới đạt G1–G7, T8 không còn sai khác chưa giải thích, và `sync-packages.mjs`, `test-clean-install.mjs`, `dev.ps1`, `TeXAtlas`, TeX Editor đã trỏ sang. Gắn tag `compute-legacy` rồi xóa.

## 12. Thứ tự thực hiện

| Bước | Việc | Cổng qua |
| :--- | :--- | :--- |
| 0 | Commit ổn định gói cũ; đo mốc trên máy rảnh | `baseline.json` |
| 1 | `tools/`, `build-common.lua`, gói mẫu rỗng, CI | Gói mẫu đạt mọi kiểm tra |
| 2 | Thử hai thiết kế `rat` và hai cách lưu `store`, đo | Chọn bằng số đo |
| 3 | `tccore`, gồm theme và 5 theme có sẵn | G1, G3, G5, H1–H6 |
| 4 | Gói thử `LinAlgCompute` | G1–G7; sửa đặc tả theo vấp váp. **Xong 2026-12-21**, xem plan-004, plan-005 |
| 5 | Prob, Stat, Set, Seq, Trig, Graph, Func | Từng gói đạt G1–G7 |
| 6 | `GeoCompute` | G1–G7 |
| 7 | Xóa gói cũ | Chỉ còn thư viện mới |

### 12.1 Vấp váp của gói thử (bước 4), áp cho các gói sau

- Tên biến expl3 CẤM chứa chữ số (`\l_value3_tl` bị tách tên).
- Trong mã expl3 viết chỉ số bằng `\sb`, `\sp`; `_` và `^` không còn nghĩa toán học.
- Phải có test nạp mọi driver cùng lúc: hai driver có thể định nghĩa trùng một lệnh.
- Test chỉ ghi nội dung; hình và lời giải phải dựng PDF và xem bằng mắt.
- Trường lưu phân số dạng `{p}{q}`: kiểm cả `<P>Val`, `<P>Print`, không chỉ đọc bằng `\tc_store_item:nn`.
- Ký tự hoạt động (`;` của `babel` tiếng Pháp) phá việc tách chuỗi: đọc đầu vào người dùng bằng `\tl_to_str:N`; `\tl_replace_all` không thay được ký tự hoạt động qua mở rộng `e`.
- Màu, cỡ, nền viết trong driver thì theme không đổi được: mọi giá trị qua token và vai trò, `check.py` bắt (H1).
- Kiểm tra ảnh phải bắt buộc trên CI; bản đầu bị bỏ qua âm thầm vì thiếu `pdftoppm`. Công cụ tùy chọn mà CI cần thì CI phải báo lỗi khi thiếu.
- Log chứa ký tự không phải ASCII khác nhau giữa pdfTeX và XeTeX/LuaTeX: tạo `.tlg` riêng từng engine.
- Driver vượt 600 dòng thì tách thành `<driver>-<chủ-đề>` ngay từ đầu.

## 13. Rủi ro và điểm chưa biết

| Rủi ro | Giảm thiểu |
| :--- | :--- |
| G2, G3 chưa chắc đạt được | Bước 2 đo trước; không đạt thì sửa ngưỡng công khai, kèm số đo |
| Lõi mở rộng được chậm hơn bản `protected` | Hai lớp: lõi `protected` nhanh, vỏ mở rộng được cho nơi cần |
| Chuyển sang `.dtx` làm chậm việc chuyển mã | Gói thử đo công sức trước khi áp cho cả 9 gói |
| Theme linh hoạt làm vẽ chậm, hoặc hợp đồng bộ vẽ khó giữ ổn định | Nhớ kết quả tra cứu (H5); đánh dấu hợp đồng là thử nghiệm tới khi gói thử xong |
| Lỗi ở `tccore` ảnh hưởng cả 9 gói | Sửa lõi thì chạy test mọi gói |
