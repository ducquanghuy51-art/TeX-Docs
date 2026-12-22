# Design 001: Thiết kế các gói `TeX-Compute` (bản 2, bản để xây lại)

> Ngày: 2026-12-22. Trạng thái: **chờ duyệt**. Thay bản 1 cùng tên.
> Phạm vi: toàn bộ `TeX Packages/TeX-Compute Library/`: lõi `tccore`, chín gói `*Compute`, công cụ, CI.
> Kế hoạch thực hiện: [plan-010](../plans/plan-010_rebuild.md). Tài liệu này nói **cái gì** và **vì sao**; plan-010 nói **làm thế nào, theo thứ tự nào**.
> Căn cứ: plan-003 (đặc tả bản 5), plan-005, plan-007, plan-008, plan-009, và mọi số đo đã ghi ở đó.

Cách đọc:

- **PHẢI** và **CẤM** là luật. Mỗi luật có một mã (ví dụ `K3`) và một cột "máy kiểm". Luật không máy kiểm được thì ghi "người duyệt", và luật như vậy được giữ ít nhất có thể.
- Mọi tên, mọi định dạng trong tài liệu này là **chính xác**, không phải ví dụ. Chỗ nào chỉ là ví dụ thì ghi rõ "ví dụ".
- Mục 21 là bảng tra mọi mã luật.

---

## 1. Mục tiêu đo được

Thứ tự ưu tiên khi xung đột: **đúng → dự đoán được → nhanh → gọn**.

| Mã | Mục tiêu | Ngưỡng | Máy kiểm |
| :--- | :--- | :--- | :--- |
| G1 | Kết quả chính xác | 100% khớp oracle; không có kết quả sai im lặng | `oracle.py`, `legacy.py` |
| G2 | Nạp một gói | ≤ 0,5 s trên mức tài liệu rỗng, cả khi kèm `draw` | job `perf` |
| G3 | Tốc độ giải | Không chậm hơn gói cũ ở bất kỳ loại bài nào | `legacy.py --time` |
| G4 | Hồi quy tốc độ | Không quá 10% và 0,05 s giữa hai commit | job `perf` |
| G5 | Độ phủ | 100% lệnh, khóa, trường, thông báo có test và tài liệu | `check.py` (T2) |
| G6 | Sạch log | 0 cảnh báo khi biên dịch test và tài liệu, 3 engine, 2 bản TeX Live | `check.py full` |
| G7 | Hình thức | 100% phần tử nhìn thấy đổi được bằng theme, không sửa thư viện | `check.py` (H1), so ảnh |

---

## 2. Mười định luật

Mọi luật cụ thể ở các mục sau đều suy ra từ mười định luật này. Khi gặp tình huống tài liệu chưa nói tới, dùng chúng để quyết định.

| # | Định luật | Hệ quả chính |
| :---: | :--- | :--- |
| Đ1 | **Một nguồn.** Cái gì khai báo được thì chỉ khai báo một lần, trong `package.toml` hoặc `keys.toml`, rồi máy sinh và kiểm phần còn lại. | Vỏ lệnh, tệp vào, thông báo, test hợp đồng, bài đo nạp, bảng tra đều do `tcgen.py` sinh |
| Đ2 | **Một việc, một chỗ.** Hai gói cùng cần một việc thì việc đó nằm trong lõi. | Gói không có bộ số, bộ đọc khóa, kho, theme hay bộ vẽ riêng |
| Đ3 | **Đối tượng là đơn vị.** Mọi bài toán là một đối tượng có kiểu, có trường; mọi lệnh xoay quanh một đối tượng. | Mỗi kiểu đối tượng có đúng một module, một tệp vẽ, một oracle, một tệp test |
| Đ4 | **Tính và vẽ tách rời.** Tính ghi vào kho; vẽ chỉ đọc kho. | Lệnh vẽ không bao giờ tính; thiếu kết quả thì báo lỗi |
| Đ5 | **Chính xác trước.** Số mặc định là chính xác; số thực chỉ dùng khi đề bài vốn là số thực. | Không tự đổi sang số thực; không tính chính xác được thì báo `not-exact` |
| Đ6 | **Không im lặng.** Sai đầu vào, vượt giới hạn, thiếu kết quả: luôn báo, bằng tên lỗi chuẩn, không để lại đối tượng dở. | Giao dịch đối tượng (mục 7.4) |
| Đ7 | **Không viết cứng hình thức.** Màu, nét, cỡ, phông, khoảng cách đều đi qua theme. | Gói không có một dòng TikZ nào; chỉ gọi `\tc_draw_*` |
| Đ8 | **Đo rồi mới tin.** Không có số đo thì không gọi là nhanh; không có hai phương án đã đo thì không chốt thiết kế nóng. | Job `perf` mỗi push |
| Đ9 | **Máy kiểm, không phải người nhớ.** Luật nào máy kiểm được thì phải có máy kiểm. | `check.py` có một hàm cho mỗi mã luật |
| Đ10 | **Nhỏ.** Tệp ≤ 600 dòng mã, hàm ≤ 60 dòng, một thẻ việc ≤ một đối tượng. | Ai cũng đọc hết được một tệp; agent nhỏ làm được một thẻ |

---

## 3. Kiến trúc

```text
 Người soạn tài liệu ── \ProbDefineUrn{...}  \ProbSolveUrn{...}  \ProbPrint{...}  \ProbDrawUrn{...}
                                │
 ┌──────────────────────────────▼──────────────────────────────────────────────────────┐
 │ T1 · Vỏ lệnh người dùng   SINH bởi tcgen từ package.toml                            │
 │      đọc khóa → kiểm kiểu → mở giao dịch → gọi một hàm T2 → đóng giao dịch           │
 ├──────────────────────────────────────────────────────────────────────────────────────┤
 │ T2 · Hàm của gói         VIẾT TAY, mỗi đối tượng một tệp                             │
 │      \fastprob_urn_define:   \fastprob_urn_solve:     (src/fastprob-urn.dtx)         │
 │      \fastprob_urn_draw:                              (drivers/fastprob-draw-urn.dtx)│
 ├──────────────────────────────────────────────────────────────────────────────────────┤
 │ T3 · Lõi tccore          số · biểu thức · giá trị · khóa · kho · giao dịch ·        │
 │                          thông báo · theme · vẽ (TikZ chỉ ở đây)                     │
 └──────────────────────────────────────────────────────────────────────────────────────┘
```

| Mã | Luật | Máy kiểm |
| :--- | :--- | :--- |
| A1 | Tầng trên chỉ gọi tầng dưới. T2 CẤM gọi lệnh người dùng (T1) của bất kỳ gói nào | `check.py`: tìm tên lệnh người dùng trong `src/`, `drivers/` |
| A2 | Gói chỉ phụ thuộc `tccore`; CẤM nạp gói `*Compute` khác | `check.py`: `\RequirePackage` |
| A3 | CẤM gọi hàm, biến `__` của gói khác hay của lõi | `check.py`: tiền tố `\__<tên khác>_` |
| A4 | Module của gói chỉ dùng hàm công khai của module đã khai trong `[objects.X].uses` (mục 13) | `check.py` |
| A5 | Mọi việc làm được bằng lệnh người dùng đều làm được bằng hàm T2 công khai | `check.py`: mỗi lệnh có hàm T2 cùng tên |

Vì sao: T1 sinh tự động nên chín gói có cùng một cách đọc khóa và báo lỗi. T2 chỉ còn thuật toán. T3 được viết và kiểm một lần cho cả thư viện.

---

## 4. Cây thư mục (chính xác)

```text
TeX Packages/TeX-Compute Library/
├── AGENTS.md  README.md  LICENSE  VERSION      # VERSION: "<SemVer> <YYYY-MM-DD>"
├── keys.toml                                   # từ điển khóa của cả thư viện (mục 13.2)
├── build-common.lua                            # cấu hình l3build chung
├── bench/baseline.json                         # mốc G4
├── tools/
│   ├── tcgen.py    check.py   oracle.py   bench.py   images.py   legacy.py   texrun.py
│   ├── templates/  (khuôn của mọi tệp sinh)    tests/  (unittest của công cụ)
├── core/                                       # gói tccore, cùng bố cục như mọi gói
└── <Pkg>Compute/                               # LinAlg Prob Set Seq Trig Stat Graph Func Geo
    ├── package.toml  build.lua  README.md  CHANGELOG.md
    ├── src/
    │   ├── <name>.dtx                 SINH  tệp vào, tùy chọn, nạp module
    │   ├── <name>-api.dtx             SINH  khai báo mọi lệnh người dùng
    │   ├── <name>-msg.dtx             SINH  mọi thông báo của gói
    │   ├── <name>-common.dtx          VIẾT  (tùy) hàm dùng chung giữa các đối tượng của gói
    │   └── <name>-<object>.dtx        VIẾT  mỗi kiểu đối tượng một tệp
    ├── drivers/
    │   ├── <name>-draw.dtx            SINH  tệp vào của driver draw
    │   └── <name>-draw-<object>.dtx   VIẾT  hàm vẽ của một kiểu đối tượng
    ├── oracle/
    │   ├── <object>.py                VIẾT  oracle độc lập của một kiểu đối tượng
    │   └── legacy.py                  VIẾT  hồ sơ so với gói cũ (xóa ở bước cuối)
    ├── testfiles/
    │   ├── contract-*.lvt, .tlg       SINH  test hợp đồng
    │   ├── <object>-NN.lvt, .tlg      VIẾT  test của một kiểu đối tượng
    │   ├── <object>-draw-NN.lvt, .tlg VIẾT  test vẽ (chế độ ghi vết)
    │   └── figures.md5                BLESS băm ảnh chuẩn của figures.tex
    └── bench/
        ├── load.tex  load-draw.tex    SINH
        ├── figures.tex                SINH  mỗi hàm vẽ một trang, cho so ảnh (T7)
        └── solve.tex                  VIẾT  mỗi kiểu đối tượng một bài
```

| Mã | Luật | Máy kiểm |
| :--- | :--- | :--- |
| S1 | Gói có đúng các thư mục và tệp trên, không hơn. Ngoại lệ tạm: `catalog.md` trong lúc chuyển gói (plan-010) | `check.py` |
| S2 | Tệp SINH CẤM sửa tay; `tcgen.py --check` phải không đổi gì | `check.py` gọi `tcgen.py --check` |
| S3 | `.sty`, `.code.tex`, `.ins`, PDF, zip CẤM đưa vào Git | `check.py` |
| S4 | `<object>` là tên kiểu đối tượng viết thường, nối bằng `-` (`Urn` → `urn`, `ConditionalTree` → `conditional-tree`) | `check.py` |
| S5 | Tên tệp CẤM chứa tên đợt: `batch`, `phase`, `m1`, `v2`, `new`, `old`, `extra`, `misc`, `tmp` | `check.py` |
| S6 | ≤ 600 dòng mã mỗi tệp `.dtx` (không đếm dòng tài liệu `%`), ≤ 60 dòng mỗi hàm | `check.py` |
| S7 | Dòng mã ≤ 80 ký tự | `check.py` |

`core/` theo đúng bố cục này, với `src/tccore-<module>.dtx` thay cho `<name>-<object>.dtx` và các theme `src/tctheme-<tên>.dtx`.

---

## 5. Ngôn ngữ người dùng

### 5.1 Ngữ pháp (chính xác)

```text
lệnh        ::= "\" Tiền-tố Động-từ Đối-tượng "{" danh-sách-khóa "}"
             |  "\" Tiền-tố Lệnh-chung "{" danh-sách-khóa "}"
             |  "\" Tiền-tố "Val{" đường-trường "}"
danh-sách-khóa ::= ε | cặp ( "," cặp )* [ "," ]
cặp         ::= khóa "=" giá-trị | khóa                 ; khóa trơn = "true"
khóa        ::= [a-z] [a-z0-9-]*                         ; kebab-case
Động-từ     ::= "Define" | "Solve" | "Draw"
Lệnh-chung  ::= "Setup" | "Get" | "Print" | "Clear" | "Export" | "Show"
Đối-tượng   ::= [A-Z] [A-Za-z]*                          ; danh từ tiếng Anh, số ít
đường-trường ::= id "." trường ( "." chỉ-số )*
id          ::= [A-Za-z] [A-Za-z0-9]*
trường      ::= [a-z] [a-z0-9-]*
chỉ-số      ::= [1-9] [0-9]* | "count"
```

Môi trường duy nhất: `\begin{<Tiền-tố>Scope}[danh-sách-khóa] ... \end{<Tiền-tố>Scope}`.

### 5.2 Lệnh của mỗi gói: suy ra hoàn toàn từ danh sách đối tượng

Với mỗi kiểu đối tượng `X` khai trong `package.toml`, gói có **đúng** các lệnh sau. Không có lệnh nào khác.

| Lệnh | Nhóm | Có khi | Việc |
| :--- | :--- | :--- | :--- |
| `\<P>Define<X>{id, <khóa nhập>}` | N2 | luôn có | Tạo đối tượng từ dữ kiện, kiểm hợp lệ |
| `\<P>Solve<X>{id, [khóa nhập], <khóa giải>}` | N3 | `solve = true` | Tính các trường kết quả. Có khóa nhập thì tự `Define` trước (cùng một giao dịch) |
| `\<P>Draw<X>{id, theme, style, <khóa vẽ>}` | N5 | `draw = true` | Vẽ từ các trường đã có; chỉ có khi nạp `[draw]` |

Lệnh chung, sinh cho mọi tiền tố:

| Lệnh | Nhóm | Khóa | Việc |
| :--- | :--- | :--- | :--- |
| `\<P>Setup{...}` | N1 | khóa chung, khóa của gói | Đặt mặc định trong nhóm TeX hiện tại |
| `<P>Scope` | N1 | như trên | Cô lập khóa và đối tượng tạo bên trong |
| `\<P>Val{id.trường}` | N4 | (đường trường) | Mở rộng được; trả dạng *Val* của giá trị (mục 7.2) |
| `\<P>Get{from, into}` | N4 | `from!`, `into!` | Gán dạng *Val* vào macro |
| `\<P>Print{from, decimals, form}` | N4 | `from!` | In dạng *Print* (mục 7.2) |
| `\<P>Clear{id}` hoặc `\<P>Clear{all}` | N7 | `id` hoặc `all` | Xóa đối tượng |
| `\<P>Show{id}` | N7 | `id` hoặc `command` | Ghi vào log mọi trường, hoặc mọi khóa của lệnh |
| `\<P>Export{id, file}` | N8 | `id!`, `file!` | Ghi mọi trường ra tệp JSON |

Lệnh của lõi (không tiền tố gói): `\TCTheme`, `\TCDefineTheme`, `\TCStyle`, `\TCSetRenderer` (N6), `\TCDefinePreset` (N1).

| Mã | Luật | Máy kiểm |
| :--- | :--- | :--- |
| K1 | Mỗi lệnh có đúng một đối số bắt buộc chứa danh sách khóa. CẤM đối số vị trí, `[...]`, `*`. Ngoại lệ duy nhất: `\<P>Val` | `tcgen` sinh; `check.py` cấm `\NewDocumentCommand` ngoài lõi |
| K2 | Thứ tự khóa không ảnh hưởng kết quả: đọc hết rồi mới thực thi | test hợp đồng `contract-order` sinh tự động |
| K3 | Mỗi khóa có một kiểu (mục 5.3); sai kiểu báo `bad-input` | lõi; test hợp đồng |
| K4 | Khóa lạ báo `unknown-key` kèm tên gần đúng; khóa lặp báo `bad-input`; thiếu khóa bắt buộc báo `missing-key` | lõi; test hợp đồng |
| K5 | Một tên khóa có một nghĩa và một kiểu trong cả thư viện (`keys.toml`) | `check.py` |
| K6 | Khóa `kebab-case` tiếng Anh, không bí danh, không viết tắt khó hiểu | `check.py` (mẫu tên); người duyệt (nghĩa) |
| K7 | Biến thể của một bài toán là **giá trị của một khóa** (`method`, `form`, `op`), không phải một lệnh mới | `check.py`: một đối tượng chỉ có ba động từ |
| K8 | Thứ tự ưu tiên giá trị khóa: mặc định trong `keys.toml` → `\<P>Setup` → `Scope` → `preset` → khóa viết tại lệnh | lõi; test `contract-precedence` |

### 5.3 Kiểu khóa (danh sách đóng)

| Kiểu | Viết | Ví dụ | Lõi đọc thành |
| :--- | :--- | :--- | :--- |
| `int` | số nguyên có dấu | `n = -3` | số nguyên |
| `rat` | số nguyên, `p/q`, hoặc thập phân hữu hạn | `p = 3/7`, `p = 0.25` | phân số tối giản |
| `real` | số thập phân, khoa học | `x = 1.5e-3` | số thực `l3fp` |
| `bool` | `true`, `false`, hoặc khóa trơn | `replace` | đúng/sai |
| `choice` | một giá trị trong danh sách khai báo | `method = gauss` | chuỗi |
| `id` | tên đối tượng | `id = u1` | chuỗi |
| `ref` | đường trường | `from = u1.probability` | id + trường + chỉ số |
| `macro` | một macro | `into = \res` | macro |
| `expr` | biểu thức theo ngữ pháp mục 8.3 | `f = {x^2 - 3x}` | cây biểu thức đã kiểm |
| `text` | chữ tự do | `label = {A}` | chuỗi |
| `point` | `(a, b)` hoặc `(a, b, c)`, thành phần `rat` | `at = (1, -2)` | bộ số |
| `list<T>` | `{v1, v2, ...}`, mỗi phần tử kiểu `T` | `values = {1, 2, 3}` | danh sách |
| `map<T>` | `{tên = v, ...}`, giá trị kiểu `T` | `items = {red = 5, blue = 3}` | danh sách cặp có thứ tự |

Giá trị chứa `,` hoặc `=` PHẢI nằm trong `{}`. Đầu vào được đọc bằng `\tl_to_str:n` trước khi tách, để chống ký tự hoạt động của `babel` (bài học bước 4).

---

## 6. Từ điển khóa chung

Khóa chung, có ở mọi lệnh khi hợp nghĩa, khai một lần trong `keys.toml`:

| Khóa | Kiểu | Mặc định | Ở lệnh |
| :--- | :--- | :--- | :--- |
| `id` | `id` | (bắt buộc) | Define, Solve, Draw, Clear, Show, Export |
| `from` | `ref` | (bắt buộc) | Get, Print |
| `into` | `macro` | (bắt buộc ở Get) | Get |
| `decimals` | `int` ≥ 0 | không có: in chính xác | Print, Draw |
| `form` | `choice` | `auto` | Print: `auto`, `fraction`, `mixed`, `decimal`, `percent` |
| `locale` | `choice` | `vi` | mọi lệnh: `vi`, `en` |
| `on-error` | `choice` | `error` | mọi lệnh: `error`, `warning`, `silent` |
| `preset` | `text` | | mọi lệnh |
| `theme` | `text` | theme hiện hành | Draw |
| `style` | `map<text>` | | Draw: `{vai-trò = {khóa TikZ}}` |
| `method` | `choice` | (theo đối tượng) | Solve |
| `limit` | `int` | (theo đối tượng) | Solve: nâng giới hạn đầu vào có chủ ý |

Gói thêm khóa nghiệp vụ vào `keys.toml` (không phải `package.toml`), mỗi khóa ghi gói đầu tiên dùng nó. Một tên khóa đã có thì gói khác dùng lại đúng nghĩa đó hoặc chọn tên khác (K5).

---

## 7. Mô hình đối tượng

### 7.1 Đối tượng

Một đối tượng gồm: `id`, `type` (tên kiểu, ví dụ `Urn`), `state` (`defined` hoặc `solved`) và các trường. Kho là `tc_store`: đọc một trường mất thời gian cố định, không phụ thuộc số đối tượng (P5).

| Trường | Ai ghi | Ghi chú |
| :--- | :--- | :--- |
| `type`, `state` | lõi | Có ở mọi đối tượng |
| Trường nhập | `Define` | Đúng tên khóa nhập, đã chuẩn hóa (ví dụ `p` lưu phân số tối giản) |
| Trường kết quả | `Solve` | Khai trong `[objects.X.fields]` |

### 7.2 Giá trị có kiểu

Mỗi trường có một kiểu giá trị, khai trong `package.toml`. Mỗi kiểu có ba dạng, cài một lần trong `tccore-value`:

| Kiểu | Dạng lưu | Dạng *Val* (mở rộng được) | Dạng *Print* (mặc định `form = auto`) |
| :--- | :--- | :--- | :--- |
| `int` | `-12` | `-12` | `$-12$` theo `locale` (dấu phân cách nghìn) |
| `rat` | `{-3}{4}` | `-3/4` | `$-\frac{3}{4}$`; `decimals = k` → thập phân làm tròn |
| `surd` | dạng chuẩn của `tc_surd` | `-3/4*sqrt(2)` | `$-\frac{3\sqrt{2}}{4}$` |
| `real` | số `l3fp` | 16 chữ số có nghĩa | `decimals` bắt buộc hoặc 4 chữ số mặc định |
| `bool` | `1` / `0` | `true` / `false` | chữ theo `locale` |
| `text` | chuỗi | chuỗi | chuỗi |
| `point` | `{x}{y}` (phần tử `rat`) | `(x, y)` | `$(x;\,y)$` theo `locale` |
| `expr` | dạng chuẩn của `tc_expr` | chuỗi chuẩn | công thức toán |
| `list<T>` | các phần tử | phần tử nối bằng `, ` | theo `T`, nối bằng `;` (`vi`) hoặc `,` (`en`) |

Phần tử của danh sách đọc bằng `id.trường.k` (từ 1); `id.trường.count` là số phần tử. Mọi gói in số giống hệt nhau vì chỉ có một chỗ in.

### 7.3 Đối tượng khai trong `package.toml`

```toml
[objects.Urn]
module  = "urn"                         # src/fastprob-urn.dtx
meaning = "Hộp có các loại bi; lấy ngẫu nhiên một số bi"
input   = ["items!", "draws!", "replace", "event"]   # "!" = bắt buộc
solve   = { keys = ["method"], fields = { probability = "rat", outcomes = "int", favorable = "int" } }
draw    = { keys = ["decimals"], reads = ["probability"] }
limits  = { draws = 12 }                # vượt thì báo limit-exceeded, trừ khi có khóa limit
uses    = ["common"]                    # module khác của gói được gọi
```

| Mã | Luật | Máy kiểm |
| :--- | :--- | :--- |
| O1 | Mỗi kiểu đối tượng có đúng một module, một oracle, ít nhất một tệp test; có `draw` thì có một tệp vẽ | `check.py` |
| O2 | `Solve` chỉ ghi trường đã khai trong `solve.fields`; `Draw` chỉ đọc trường trong `draw.reads` và trường nhập | `check.py` (quét `\tc_object_put:nn`, `\tc_object_get:nnN`) và kiểm lúc chạy ở chế độ `debug` |
| O3 | `Draw` CẤM ghi kho và CẤM gọi hàm `solve` | `check.py` |
| O4 | Mọi trường có trong ít nhất một test | `check.py` (T2) |
| O5 | Mọi giới hạn trong `limits` có test cho đúng giới hạn và giới hạn + 1 | `check.py` |

### 7.4 Giao dịch: không bao giờ để lại đối tượng dở

Vỏ lệnh (sinh) luôn bọc hàm T2 trong một giao dịch của lõi:

```text
\tc_object_begin:nnnn {<Kiểu>} {<chế độ>} {<tên lệnh>} {<khóa nhập>}   % mở; đọc id; ghi vào bộ đệm
   ... hàm T2: \tc_object_put:nn {<trường>} {<giá trị>} ...
   ... lỗi: \tc_object_fail:nn {<tên lỗi>} {<chi tiết>}  → bỏ bộ đệm
\tc_object_commit:                                    % chưa lỗi: chép bộ đệm vào kho
```

| Mã | Luật | Máy kiểm |
| :--- | :--- | :--- |
| O6 | Hàm T2 CẤM gọi `\tc_store_set` trực tiếp; chỉ dùng `\tc_object_put:nn` | `check.py` |
| O7 | Sau một lỗi, kho giống hệt trước lệnh | test hợp đồng `contract-atomic` |
| O8 | `Solve` trên đối tượng khác kiểu báo `wrong-type`; trên id chưa có báo `unknown-id`; `Draw` trên đối tượng chưa giải báo `not-solved` | lõi; test hợp đồng |

---

## 8. Bộ máy tính toán

### 8.1 Hai loại số, không hơn

| Loại | Cài ở | Dùng khi |
| :--- | :--- | :--- |
| **Chính xác**: `int` (lớn tùy ý), `rat`, `surd` | `tccore-bigint`, `-rat`, `-surd` | Mặc định cho mọi bài |
| **Thực**: `real` | `\fp_*` của expl3; Lua khi chạy LuaTeX | Đề bài vốn là số thực: lượng giác không đặc biệt, tích phân, thống kê liên tục |

| Mã | Luật | Máy kiểm |
| :--- | :--- | :--- |
| E1 | Gói CẤM tự cài số lớn, phân số, căn, đọc số, làm tròn, định dạng | `check.py`: cấm `\int_` trong vòng lặp chữ số, cấm tên hàm `bigint`/`gcd`/`round` ngoài lõi |
| E2 | Phép chính xác CẤM đi qua `l3fp` | `check.py`: trong `src/`, đối tượng không có trường `real` thì cấm `\fp_` (driver được dùng `\fp_` để tính tọa độ) |
| E3 | Không tính chính xác được thì báo `not-exact`; CẤM tự đổi sang thực | người duyệt + test |
| E4 | Số thực khớp oracle tới dung sai khai trong `package.toml` (`tolerance = 1e-9` mặc định) | `oracle.py` |

### 8.2 Lõi số

| Module | Hàm công khai (chữ ký chính) |
| :--- | :--- |
| `bigint` | `add sub mul divmod gcd cmp sign abs neg pow` (đối số là chuỗi chữ số) |
| `rat` | `norm add sub mul div pow cmp sign abs neg floor`, đọc `p/q` và thập phân |
| `surd` | `norm add mul sqrt`, bội của π |
| `number` | `read`, `round`, `format_decimal`, `format_fraction`, theo `locale` |
| `value` | Ba dạng của mỗi kiểu (mục 7.2): `\tc_value_val:nn`, `\tc_value_print:nnn` |
| `expr` | Đọc, kiểm, chuẩn hóa biểu thức; giá trị chính xác |
| `eval` | Giá trị thực, tổng, tích phân, bảng giá trị, nghiệm số; nhánh Lua |
| `lua` | Bật/tắt và gọi nhánh Lua; nhánh TeX luôn có |

Đường nhanh (P1): toán hạng dưới 9 chữ số và tích không tràn thì dùng `\int_eval:n`, còn lại mới sang `bigint`.

### 8.3 Ngữ pháp biểu thức (một cho cả thư viện)

```text
biểu-thức ::= hạng ( ("+" | "-") hạng )*
hạng      ::= nhân-tử ( ("*" | "/") nhân-tử | nhân-tử-ngầm )*
nhân-tử   ::= ("+" | "-") nhân-tử | lũy-thừa
lũy-thừa  ::= nguyên-tố [ "^" nhân-tử ]          ; kết hợp phải: 2^3^2 = 2^9
nguyên-tố ::= số | biến | hằng | hàm "(" biểu-thức ")" | "(" biểu-thức ")"
hàm       ::= sqrt | sin | cos | tan | cot | exp | ln | log | abs
hằng      ::= pi | e
biến      ::= [a-z]                                ; một chữ, trừ chữ đã là hằng
```

Nhân ngầm có ở `2x`, `3(x+1)`, `(x+1)(x-1)`, `2pi`, `x sin(x)`. `-x^2` là `-(x^2)`. Hàm PHẢI có ngoặc. Đây là bộ đã chạy (`tccore-expr`, 1.000 biểu thức khớp Python). Thêm tên biến nhiều chữ hay `log(b, x)` là một thay đổi của lõi, làm một lần cho mọi gói.

### 8.4 Vòng lặp nặng và Lua

Số đo trên Actions (plan-007, 3.2): vòng lặp 10.000 bước bằng `\fp_*` chậm hơn Lua từ 70 đến hơn 9.000 lần.

| Mã | Luật | Máy kiểm |
| :--- | :--- | :--- |
| P1 | Đường nhanh `\int` trước `bigint` | bench |
| P2 | Vòng lặp số thực trên 200 bước PHẢI đi qua `tccore-eval` (có nhánh Lua) | `check.py`: `\fp_` trong `\int_step` |
| P3 | Trên pdfTeX, XeTeX: vòng lặp quá `\l_tc_eval_limit_int` (mặc định 2.000) bước thì cảnh báo `slow-loop` | lõi; test |
| P4 | Nhánh Lua và nhánh TeX: số chính xác giống từng ký tự; số thực giống nhau sau khi làm tròn tới 10 chữ số có nghĩa | test chạy cả hai nhánh (T5) |
| P5 | Đọc một trường: thời gian cố định | bench |
| P6 | Driver và module nặng nạp trễ hoặc theo tùy chọn; không `[draw]` thì không nạp TikZ | test `contract-load` |
| P7 | Kết quả trung gian đắt (giai thừa, tổ hợp, số nguyên tố) nhớ trong phạm vi tài liệu | bench |
| P8 | Mỗi đối tượng khai giới hạn đầu vào (`limits`); vượt thì báo `limit-exceeded`, không treo | test (O5) |
| P9 | CẤM nối dần vào `tl`/`seq` dài trong vòng lặp bậc hai; dùng `intarray` hoặc `prop` | người duyệt + bench |

Giới hạn được chọn từ số đo: giới hạn là cỡ đầu vào lớn nhất mà bài chạy dưới 2 giây trên pdfTeX ở máy Actions.

### 8.5 Bộ nhớ đệm giữa các lần biên dịch (có cổng)

- Khóa của một lần `Solve` = `\str_mdfive_hash:n` của phiên bản thư viện, tên lệnh và các khóa đã chuẩn hóa, sắp theo tên. Sắp được vì K2.
- Cuối tài liệu ghi trường kết quả vào `\jobname.tcc`. Lần sau, khóa trùng thì đọc lại, không tính.
- Mặc định **tắt** (`\TCSetup{cache = true}` để bật). Chỉ bật mặc định khi CI chạy mọi test hai lần, có và không có bộ nhớ đệm, cho kết quả giống từng ký tự, và bench cho thấy nhanh hơn.

---

## 9. Vẽ: một driver, một lớp vẽ ở lõi

Thư viện chỉ có **driver `draw`** (quyết định 2026-12-21). CẤM thêm driver khác nếu chưa có đề xuất bằng văn bản được duyệt.

### 9.1 Lớp vẽ của lõi (`tccore-draw`)

Gói **không viết TikZ**. Gói gọi các hàm vẽ của lõi; mỗi hàm nhận **tên vai trò** đầu tiên. Lõi tra vai trò trong theme, chạy hook, dùng bộ vẽ thay thế nếu có, rồi mới sinh TikZ.

| Hàm | Vẽ |
| :--- | :--- |
| `\tc_draw_begin:n {xmin, xmax, ymin, ymax}` / `\tc_draw_end:` | Một hình, cửa sổ theo đơn vị dữ liệu; cỡ thật lấy từ token `layout.figure` |
| `\tc_draw_axes:n {<tùy chọn>}` | Trục, vạch, nhãn (vai trò `axis`, `axis.tick`, `axis.label`) |
| `\tc_draw_grid:n {<bước>}` | Lưới (vai trò `grid`) |
| `\tc_draw_point:nnn {vai trò} {(x,y)} {nhãn}` | Một điểm, có nhãn hoặc không |
| `\tc_draw_segment:nnn {vai trò} {(x1,y1)} {(x2,y2)}` | Đoạn thẳng |
| `\tc_draw_line:nn {vai trò} {a, b, c}` | Đường `ax + by = c`, cắt theo cửa sổ |
| `\tc_draw_path:nn {vai trò} {(x1,y1); (x2,y2); ...}` | Đường gấp khúc |
| `\tc_draw_polygon:nn {vai trò} {(x1,y1); ...}` | Đa giác kín, tô theo vai trò |
| `\tc_draw_curve:nnnn {vai trò} {biểu thức} {biến} {từ, đến}` | Đồ thị hàm; lấy mẫu qua `tccore-eval` |
| `\tc_draw_circle:nnn {vai trò} {(x,y)} {r}` | Đường tròn |
| `\tc_draw_arc:nnnnn {vai trò} {(x,y)} {r} {góc đầu} {góc cuối}` | Cung |
| `\tc_draw_label:nnnn {vai trò} {(x,y)} {hướng} {chữ}` | Nhãn chữ |
| `\tc_draw_node:nnnn {vai trò} {tên} {(x,y)} {chữ}` | Nút (cây, đồ thị) |
| `\tc_draw_edge:nnnn {vai trò} {tên1} {tên2} {nhãn}` | Cạnh nối hai nút |
| `\tc_draw_bar:nnnn {vai trò} {x} {rộng} {cao}` | Cột biểu đồ |
| `\tc_draw_legend:nn {vai trò} {vai-trò-1 = chữ, ...}` | Chú giải |
| `\tc_draw_scope:n {mã}` | Vỏ lệnh `Draw` (sinh) bọc hàm vẽ: áp khóa `theme`, `style` cho riêng hình |
| `\tc_draw_trace:n {on \| off}` | Ghi mỗi lời gọi vẽ vào log; test vẽ so các dòng này |

Mọi hàm nhận tọa độ có biến thể `e` cho chính các đối số tọa độ (ví dụ `\tc_draw_begin:e`, `\tc_draw_point:nen`, `\tc_draw_segment:nee`).

Danh sách này đóng. Một gói cần loại phần tử mới thì thêm hàm vào lõi, kèm vai trò và test, không vẽ riêng trong gói (Đ2).

### 9.2 Luật

| Mã | Luật | Máy kiểm |
| :--- | :--- | :--- |
| H1 | `drivers/` của gói CẤM chứa `\draw`, `\path`, `\node`, `\fill`, `tikzpicture`, tên màu, đơn vị độ dài | `check.py` |
| H2 | Mọi vai trò dùng trong driver đã khai (lõi hoặc `[roles]` của gói) | `check.py` |
| H3 | Tên token, vai trò, theme không tồn tại thì báo lỗi, không bỏ qua | lõi; test |
| H4 | Cùng đầu vào, mọi theme cho cùng giá trị tính toán | test theme |
| H5 | Tra vai trò được nhớ theo theme | bench |
| H6 | Không nạp `[draw]` thì không nạp TikZ | test `contract-load` |
| H7 | Mỗi hàm vẽ của gói có ảnh chuẩn (so ảnh, T7) và một test theme đổi mọi token (T9) | `check.py`; `images.py` |

---

## 10. Theme

| Lớp | Là gì | Tên |
| :--- | :--- | :--- |
| Token | Giá trị gốc | `color.<tên>` (canvas, ink, primary, secondary, accent, highlight, muted, axis, grid), `line.<cỡ>` (thin, normal, thick), `font.<loại>`, `mark.radius`, `layout.figure`, `layout.sep`, `layout.samples` |
| Vai trò | Kiểu của một loại phần tử, dựng từ token | `point`, `line`, `fill`, `label`, `axis`, `grid`, `curve`, `node`, `edge`, `bar`, rồi theo lĩnh vực: `tree.edge`, `venn.set`, `graph.edge.highlight`, `chart.series.3`, `plot.function`, ... |
| Ghi đè | Khóa `style` trên một hình | `style = { tree.edge = { dashed } }` |

- Vai trò **kế thừa theo tên**: `prob.tree.edge` → `tree.edge` → `edge` → `line`. Gói khai vai trò riêng trong `[roles]` của `package.toml`, luôn kèm cha.
- Thứ tự ưu tiên: mặc định của lõi → theme cha → theme đang chọn → `class-sync` → `\TCStyle` → `Scope` → `style` của hình.
- Sáu theme có sẵn: `default`, `sgk-vietnam`, `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, `class-sync`. Mỗi theme là một tệp `tctheme-<tên>.dtx`, viết **chỉ bằng API công khai**, nên là mẫu để người dùng tự viết theme.
- `mode = bw`: các đường phân biệt bằng kiểu nét và dấu, không chỉ bằng màu. Theme có sẵn PHẢI đạt độ tương phản chữ/nền ≥ 4,5:1.
- Hook `tc/draw/<vai trò>/before`, `.../after`; bộ vẽ thay thế `\TCSetRenderer{role, code}` nhận tham số theo tên. Hợp đồng này chốt ở phiên bản 1.0.

---

## 11. Thông báo lỗi

Danh mục chuẩn, trong lõi, dùng chung:

| Tên | Khi nào |
| :--- | :--- |
| `unknown-key` | Khóa không có ở lệnh (kèm tên gần đúng) |
| `missing-key` | Thiếu khóa bắt buộc |
| `bad-input` | Sai kiểu, sai giá trị, khóa lặp |
| `unknown-id` | Id chưa có |
| `unknown-field` | Trường không có ở đối tượng |
| `wrong-type` | Đối tượng khác kiểu lệnh cần |
| `not-solved` | Vẽ hoặc đọc trường kết quả khi chưa giải |
| `no-solution` | Bài vô nghiệm theo nghĩa toán học |
| `not-exact` | Không tính chính xác được |
| `limit-exceeded` | Vượt giới hạn đầu vào |
| `driver-missing` | Gọi `Draw` khi chưa nạp `[draw]` |
| `slow-loop` (cảnh báo) | Vòng lặp số thực dài trên pdfTeX, XeTeX |

- Gói thêm thông báo lĩnh vực trong `[messages]` của `package.toml`, kèm chữ `vi` và `en`. Tên `kebab-case`; CẤM trùng tên chuẩn.
- Mỗi thông báo nói ba điều: lệnh nào, đầu vào nào sai, sửa thế nào. CẤM chứa tên lệnh người dùng dạng `\Lệnh` (chỉ để trong nháy).
- `on-error = warning` biến lỗi thành cảnh báo; `silent` bỏ qua. Cả hai trường hợp đều không ghi gì vào kho (O7).

---

## 12. Mã nguồn expl3

| Mã | Luật | Máy kiểm |
| :--- | :--- | :--- |
| L1 | Chỉ expl3. CẤM `\def`, `\edef`, `\newcommand`, `\makeatletter`, `\NewDocumentCommand` (ngoài lõi) | `check.py` |
| L2 | Tên: hàm công khai `\<name>_<object>_<động-từ>:<chữ-ký>`; nội bộ `\@@_<object>_...`; biến `\l_@@_<object>_<tên>_<kiểu>`; CẤM chữ số trong tên biến | `check.py` |
| L3 | Chữ ký đúng kiểu; hàm mở rộng được không có phép gán | `debug_on` trong test (L5) |
| L4 | Mỗi tệp `.dtx` có hai phần `documentation` và `implementation`; mã nằm trong guard `code` (module) hoặc `package` (tệp vào) và `%<@@=<name>>` | `check.py` |
| L5 | Mọi test bật `\debug_on:n { check-declarations, deprecation }` | khuôn test |
| L6 | `src/` CẤM TikZ, màu, định dạng chữ, chuỗi hiển thị (trừ tệp `-msg` sinh tự động) | `check.py` |
| L7 | Nạp gói không đổi catcode, không định nghĩa gì ngoài tên đã khai | test `contract-load` |
| L8 | Tài liệu của mỗi hàm công khai: chữ ký, mở rộng được không, độ phức tạp, giới hạn | `check.py` (khối `function` có đủ bốn mục) |

---

## 13. Tệp khai báo

### 13.1 `package.toml` (đầy đủ trường)

```toml
name     = "fastprob"           # tên gói LaTeX
prefix   = "Prob"               # một tiền tố; gói có hai tiền tố cũ (Set/Logic, Seq/Fin) chọn một (mục 18)
meaning  = "Đếm, xác suất và phân phối"
draw     = true                 # gói có driver draw
tolerance = 1e-9                # dung sai số thực so với oracle

[objects.<Kiểu>]                # mục 7.3; lặp cho mỗi kiểu
[roles]                         # "prob.tree.edge" = "tree.edge"   (vai trò = cha)
[messages.<tên>]                # vi = "...", en = "...", args = 1
[exceptions]                    # "src/fastprob-tree.dtx" = "S6: 640 dòng, lý do ..."; cần người duyệt
```

Lõi `tccore` không có `[objects]`; thay vào đó có `modules` (thứ tự nạp) và `themes` (plan-010, Phụ lục B1).

### 13.2 `keys.toml`

```toml
[keys.items]
type    = "map<int>"
meaning = "Các loại và số lượng"
owner   = "fastprob"            # gói khai đầu tiên
example = "{red = 5, blue = 3}" # giá trị hợp lệ, dùng sinh test hợp đồng (bắt buộc)
default = ""                    # không có mặc định nếu bỏ trống
choices = []                    # chỉ với kiểu choice
```

---

## 14. Phần sinh và phần viết tay

| Tệp | Sinh hay viết | Từ |
| :--- | :--- | :--- |
| `src/<name>.dtx`, `src/<name>-api.dtx`, `src/<name>-msg.dtx` | Sinh | `package.toml`, `keys.toml` |
| `drivers/<name>-draw.dtx` | Sinh | `package.toml` |
| `testfiles/contract-*.lvt` | Sinh | `package.toml`, khuôn |
| `bench/load.tex`, `bench/load-draw.tex` | Sinh | khuôn |
| Bảng tra lệnh, khóa, trường, thông báo trong tài liệu | Sinh | `package.toml`, `keys.toml` |
| `src/<name>-<object>.dtx` | Viết | khuôn ở plan-010 |
| `drivers/<name>-draw-<object>.dtx` | Viết | khuôn ở plan-010 |
| `oracle/<object>.py`, `oracle/legacy.py` | Viết | khuôn ở plan-010 |
| `testfiles/<object>-NN.lvt` | Viết | khuôn ở plan-010 |
| `bench/solve.tex`, `README.md`, `CHANGELOG.md` | Viết | khuôn ở plan-010 |

Phần viết tay của một đối tượng chỉ còn: thuật toán, cách vẽ, oracle, ca thử. Đây là phần duy nhất cần hiểu toán.

---

## 15. Kiểm thử

| Mã | Luật | Máy kiểm |
| :--- | :--- | :--- |
| T1 | Test `testfiles/<object>-NN.lvt`, ASCII, chạy trên `pdftex`, `xetex`, `luatex` | `check.py`, CI |
| T2 | Mỗi lệnh, khóa, trường, thông báo, giới hạn có trong ít nhất một test | `check.py` |
| T3 | Test hợp đồng sinh tự động: nạp, tùy chọn, thứ tự khóa, ưu tiên khóa, giao dịch, lỗi chuẩn, nhóm lệnh (N3 không in gì ra trang, N5 thiếu `[draw]` báo lỗi) | `tcgen` |
| T4 | Oracle: mỗi đối tượng ≥ 200 ca ngẫu nhiên, hạt giống cố định, Python độc lập (`fractions`, `math`), so mọi trường | `oracle.py` |
| T5 | Có Lua: test chạy nhánh Lua và nhánh TeX, so theo P4 | khuôn test |
| T6 | Tương thích: `babel` tiếng Việt, tiếng Pháp, `polyglossia`, `hyperref`, `beamer`, ô bảng, nạp chín gói cùng lúc | test `compat-*` (sinh) |
| T7 | Mỗi hàm vẽ: so ảnh trang với ảnh chuẩn (`pdftoppm`), một bản TeX Live, pdfTeX | `images.py` |
| T8 | So gói cũ: ≥ 100 ca mỗi loại bài; mọi sai khác ghi lý do trong `oracle/legacy.py`, rồi thành test | `legacy.py` |
| T9 | Theme thử đổi mọi token và vai trò; ảnh phải đổi theo | `images.py` |
| T10 | CẤM dòng `.tlg` bắt đầu bằng `!`: test lỗi đặt `on-error = warning` và chuyển cảnh báo thành thông tin | `check.py` |
| T11 | Oracle viết **độc lập**: CẤM dịch từng dòng từ mã TeX; dùng định nghĩa toán hoặc thư viện Python | người duyệt |

Tệp `.tlg` khác nhau giữa engine khi log có ký tự không phải ASCII: lưu `<test>.xetex.tlg`, `<test>.luatex.tlg` riêng (bài học bước 4).

---

## 16. Tốc độ: đo ở đâu, so với gì

- Job `perf` mỗi push: đo hai commit trên cùng một máy Actions, trung vị 5 lượt, báo lỗi theo G4.
- Ba bài đo mỗi gói: `load.tex` (G2), `load-draw.tex` (G2), `solve.tex` (G4; mỗi kiểu đối tượng một bài, lặp 5 vòng).
- `legacy.py --time` đo G3 so với gói cũ cho từng loại bài.
- Số đo được ghi vào `CHANGELOG.md` của gói ở mỗi phiên bản.

---

## 17. Phiên bản, ổn định, bền lâu

| Cam kết | Cụ thể |
| :--- | :--- |
| Một phiên bản cho cả thư viện | `VERSION` theo SemVer; mọi gói và lõi cùng số |
| Ổn định | Lệnh T1, hàm T2 công khai, khóa, trường, tên vai trò, tên thông báo: chỉ đổi ở phiên bản chính |
| Bỏ dần | Đánh dấu `status = "deprecated"`: vẫn chạy, có cảnh báo, tới phiên bản chính kế tiếp |
| Nội bộ | Tên `@@` đổi bất cứ lúc nào |
| Nền | Chỉ kernel LaTeX (expl3, `l3keys`, hook), TikZ cho `draw`; CI trên TeX Live hiện hành và năm trước |
| Phát hành | `l3build ctan` luôn chạy được; tài liệu người dùng và tài liệu nhà phát triển tách riêng |
| Không mang nợ | Không tương thích ngược với gói cũ; gói cũ bị xóa khi gói mới đạt G1–G7 |

---

## 18. Quyết định đã chốt cho từng gói

| Gói | Tên LaTeX | Tiền tố | Ghi chú |
| :--- | :--- | :--- | :--- |
| `LinAlgCompute` | `fastlinalg` | `LP` | Hệ, ma trận, miền, quy hoạch |
| `ProbCompute` | `fastprob` | `Prob` | Đếm, xác suất, phân phối |
| `SetCompute` | `fastset` | `Set` | Tập hợp và logic (tiền tố `Logic` cũ gộp vào `Set`: `\SetDefineFormula`) |
| `SeqCompute` | `fastseq` | `Seq` | Dãy, chuỗi, tài chính (tiền tố `Fin` cũ gộp vào `Seq`: `\SeqDefineLoan`) |
| `TrigCompute` | `fasttrig` | `Trig` | Góc `p/q·π` chính xác; phương trình, tam giác, sóng |
| `StatCompute` | `faststats` | `Stat` | Số liệu, phân phối, hồi quy, kiểm định, biểu đồ |
| `GraphCompute` | `fastgraph` | `Graph` | Thuật toán đồ thị, vẽ đồ thị |
| `FuncCompute` | `fastcalc` | `Calc` | Hàm số, đạo hàm, tích phân, khảo sát |
| `GeoCompute` | `fastgeo` | `Geo` | Hình học phẳng và không gian |

Một gói một tiền tố: người dùng không phải nhớ hai tiền tố cho một gói.

---

## 19. Cố ý bỏ

| Bỏ | Lý do |
| :--- | :--- |
| Driver `explain`, bảng, lời giải từng bước, đề thi, đúng/sai, trả lời ngắn | Quyết định 2026-12-21: thư viện chỉ tính và vẽ |
| Lệnh `Print...` riêng cho từng kết quả | `\<P>Print{from = id.trường}` in mọi trường |
| Lệnh getter (`...At`, `...Of`, `Get...`) | Thành trường, đọc bằng `Val`, `Print` |
| Lệnh biến thể (`CreateFreqLists`, `CreateGroupedBounds`, ...) | Thành giá trị của khóa `form` (K7) |
| Theme, `Setup`, `Scope`, phiên bản riêng từng gói | Lõi sinh chung |
| Driver `json`, `exporter`, `tkztab`, `projection` riêng | `Export` chung; phép chiếu thuộc `tccore-draw` |
| Hai tiền tố cho một gói | Một gói một tiền tố |
| Đối số vị trí, `*`, `[...]`, bí danh khóa | Một ngữ pháp |

---

## 20. Giới hạn đã biết

| Giới hạn | Hướng |
| :--- | :--- |
| `bigint` chậm với số hàng trăm chữ số (bảng nhị thức chính xác n = 80 trên 100 s) | Lõi: nhân theo khối 4 chữ số, chia nhanh; đặt `limits` theo số đo |
| `\fp_*` trên pdfTeX, XeTeX chậm với vòng lặp lớn | Nhánh Lua; cảnh báo `slow-loop` |
| Biến biểu thức chỉ một chữ | Mở rộng lõi khi gói đầu tiên thật cần (Func hoặc Stat) |
| Hợp đồng bộ vẽ thay thế còn thử nghiệm | Chốt ở 1.0 |
| Tagged PDF | Không cản; hỗ trợ đầy đủ là mục tiêu sau 1.0 |

---

## 21. Bảng tra mã luật

| Nhóm | Mã | Mục |
| :--- | :--- | :--- |
| Mục tiêu | G1–G7 | 1 |
| Định luật | Đ1–Đ10 | 2 |
| Kiến trúc | A1–A5 | 3 |
| Tệp | S1–S7 | 4 |
| Khóa và lệnh | K1–K8 | 5 |
| Đối tượng | O1–O8 | 7 |
| Tính toán | E1–E4, P1–P9 | 8 |
| Vẽ | H1–H7 | 9 |
| Mã | L1–L8 | 12 |
| Kiểm thử | T1–T11 | 15 |

Mỗi mã có đúng một hàm kiểm trong `tools/check.py`, tên `rule_<mã>` (ví dụ `rule_K5`). Luật ghi "người duyệt" có hàm in nhắc việc trong báo cáo thay vì báo lỗi.
