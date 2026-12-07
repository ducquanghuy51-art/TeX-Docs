# Đánh giá Toàn diện Cấu trúc Cú pháp Lệnh trên 9 Gói `*Compute` (`rev-016`)

- **Ngày lập:** 2026-12-02
- **Phạm vi:** Toàn bộ mã nguồn `src/` và `drivers/` cùng tài liệu `api/*-user-api.md` của 9 gói (`FuncCompute`, `GeoCompute`, `GraphCompute`, `LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `StatCompute`, `TrigCompute`).
- **Mục tiêu:** Đo lường mức độ đồng nhất, phát hiện các điểm lệch về chữ ký tham số (`argspec`), vị trí tùy chọn, cơ chế lưu kết quả, quy ước tên khóa và đề xuất phương án chuẩn hóa cho đặc tả `design-016`.
- **Liên hệ trước đó:** `design-013` đã thống nhất **tiền tố & tên lệnh** (`\Calc*`, `\Geo*`, `\Graph*`, `\LP*`, `\Prob*`, `\Seq*`, `\Set*`, `\Stat*`, `\Trig*`); `design-015` đã thống nhất **cơ chế theme & driver vẽ** (`\<Pfx>Theme`, `\<Pfx>DefineTheme`). Báo cáo này tập trung vào **cấu trúc cú pháp đối số** của các lệnh.

---

## 1. Tổng quan & Bảng Thống kê Chữ ký Lệnh Toàn hệ thống

Quét trực tiếp toàn bộ định nghĩa `\NewDocumentCommand` / `\NewExpandableDocumentCommand` trong `src/` và `drivers/` của cả 9 gói thu được **638 lệnh** (chưa tính các alias `\cs_new_eq:NN` chuyển tiếp hoặc helper nội bộ):

| Gói | Tổng `DocumentCmd` | `Expandable` (`xparse`) | Lệnh `*` (`s`) | Dùng `g` (deprecated) | Vị trí `[opt]` trước `{m}` | Vị trí `[opt]` giữa `{m}` | Vị trí `[opt]` sau `{m}` | Kiểu khóa (`kebab` / `snake` / `camel` / đơn) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `FuncCompute` | 51 | 1 | 9 | 0 | 6 | 5 | 4 | `5 / 8 / 0 / 110` |
| `GeoCompute` | 156 | 11 | 0 | 0 | 58 | 0 | 1 | `123 / 17 / 6 / 235` |
| `GraphCompute` | 44 | 0 *(dùng `\cs_new:Npn` cho `Val`)* | 1 | **32** | 0 | 0 | 10 | `62 / 0 / 0 / 73` |
| `LinAlgCompute` | 30 | 1 | 1 | **21** | 0 | 0 | 2 | `4 / 0 / 0 / 44` |
| `ProbCompute` | 44 | 1 | 1 | **22** | 0 | 0 | 13 | `8 / 0 / 0 / 10` |
| `SeqCompute` | 41 | 0 *(dùng `\cs_new:Npn` cho `Val`)* | 1 | 0 | 0 | 0 | 19 | `37 / 0 / 0 / 67` |
| `SetCompute` | 41 | 0 *(dùng `\cs_new:Npn` cho `Val`)* | 1 | 0 | 0 | 0 | 2 | `14 / 0 / 0 / 61` |
| `StatCompute` | 188 | 84 | 1 | 0 | 8 | 0 | 1 | `10 / 18 / 0 / 81` |
| `TrigCompute` | 43 | 0 *(dùng `\cs_new:Npn` cho `Val`)* | 1 | 0 | 0 | 0 | 18 | `46 / 0 / 0 / 65` |
| **Tổng** | **638** | **98** | **16** | **75** | **72** | **5** | **70** | **309 / 43 / 6 / 756** |

> **Nhận xét nhanh:** Chỉ tính riêng vị trí của tham số tùy chọn `[...]` so với tham số bắt buộc `{...}`, hệ thống đang chia đôi gần như ngang nhau: **72 lệnh** đặt `[opt]` **trước** `{m}` (chủ yếu ở `GeoCompute`, `StatCompute`, `FuncCompute`), **70 lệnh** đặt `[opt]` **sau** `{m}` (chủ yếu ở 6 gói còn lại), và **5 lệnh** đặt `[opt]` **ở giữa** hai tham số `{m}` (riêng `FuncCompute`).

---

## 2. Phân nhóm 3 Trường phái Cú pháp Chính

### Nhóm A — Song thức hậu tố `{id}[keys]` hoặc `[id=..., keys]` (6 gói)
Gồm: `GraphCompute`, `LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `TrigCompute`.

- **Đặc trưng người dùng:** Cho phép gọi linh hoạt theo hai dạng:
  - Dạng 1: `\Cmd{<id>}[<key>=<val>, ...]`
  - Dạng 2: `\Cmd[id=<id>, <key>=<val>, ...]`
- **Lệch kỹ thuật cài đặt bên trong Nhóm A (chia thành 3 cách khác nhau):**
  1. **Dùng tham số `g o` / `g O{}` (3 gói — 75 lệnh):** `GraphCompute` (32 lệnh `g o`), `LinAlgCompute` (20 lệnh `g O{}` + `\LPPrint{O{frac} g}`), `ProbCompute` (22 lệnh `g O{}`). Kiểu `g` đã bị đội ngũ LaTeX3 (`ltcmd`/`xparse`) đánh dấu **deprecated** và cảnh báo có thể gây lỗi khi đối số hoặc khoảng trắng đi sau phức tạp.
  2. **Dùng `o` kết hợp peek (1 gói):** `SeqCompute` (20 lệnh `o`, tự peek dấu `{` hoặc `[` bên trong).
  3. **Dùng `{}` (0 argspec) + dispatcher `peek` thủ công (2 gói):** `SetCompute` (37 lệnh `{}`), `TrigCompute` (19 lệnh `{}`). Cách này linh hoạt nhưng làm mất khả năng tự kiểm tra chữ ký của `ltcmd` và khiến tài liệu mã nguồn khó đọc chữ ký từ khai báo.

### Nhóm B — Toàn bộ tham số trong `{...}` hoặc `[opts]{id}` tiền tố (2 gói)
Gồm: `GeoCompute` và `StatCompute`.

- **Đặc trưng:**
  - Lệnh tạo/tính toán chính nhận một khối `{key=val}` duy nhất (`m`): ví dụ `\GeoPoint{id=A, ...}`, `\GeoTriangle{m}`, `\StatCreateRawMatrix{m}`.
  - Lệnh xuất/in/vẽ đặt tùy chọn `[opts]` **trước** đối tượng bắt buộc `{id}` (`O{} m`): `GeoCompute` có **58 lệnh** dạng `O{} m` (`\GeoDraw[opts]{ids}`, `\GeoMarkRightAngle[opts]{A,B,C}`); `StatCompute` có **8 lệnh** dạng `O{} m` (`\StatPrint[round=2]{id.mean}`, `\StatPlotHistogram[opts]{id}`).
- **Ngoại lệ nội bộ:** `GeoCompute` có sẵn bộ `peekDual` cho một số lệnh mở rộng, và `\GeoPrint{O{} m o}` lại vừa có `[opts]` trước vừa có `[opts]` sau. `StatCompute` có 149 lệnh expandable nhận `{id}` (`m`) hoặc `{id}{arg}` (`m m`), còn `\StatGet{O{} m m}` đặt `[opts]` trước hai đối số bắt buộc.

### Nhóm C — Lai tạo đa kiểu trong cùng một gói (1 gói)
Gồm: `FuncCompute`.

- Trong cùng `src/fastcalc-user.sty` và `drivers/fastcalc-tikz-driver.sty`, tồn tại đồng thời **5 kiểu chữ ký khác nhau**:
  1. `{kv}` đơn lẻ (`\CalcNewFunction{name=f, expr=...}`) — dùng khóa `name=` thay vì `id=`.
  2. `{id}{kv}` (`\CalcSetParams{f}{a=1}`) — tách ID và key-value thành 2 tham số `{...}` (không dùng `[...]`).
  3. `{kv}{out}` (`\CalcGetDomain{func=f}{dom}`) — kết quả trả về đặt ở tham số `{...}` cuối.
  4. `{s m m !o}` (`\FastCalcGet*{id}{field}[\macro]`) — nhận sao `*`, 2 bắt buộc, và macro đích nằm trong `[...]` ở cuối thay vì `into=\macro`.
  5. `{O{} m}` (`\CalcPrint[opts]{expr}`), `{m O{} m}` (`\FastCalcTikzAsymptotes{id}[opts]{range}` — `[opt]` kẹp giữa 2 `{m}`), và `{m m O{}}` (`\FastCalcExportTable{id}{list}[opts]`).

---

## 3. Ma trận Lệch Cú pháp ở 6 Nhóm Lệnh Lõi Dùng Chung

| Nhóm lệnh | `FuncCompute` | `GeoCompute` | `GraphCompute` | `LinAlgCompute` | `ProbCompute` | `SeqCompute` | `SetCompute` | `StatCompute` | `TrigCompute` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`\<Pfx>Val`** | `{m}` (`Exp`) | `{m}` (`Exp`) | `{m}` (`\cs_new:Npn`) | `{m}` (`Exp`) | `{m}` (`Exp`) | `{m}` (`\cs_new:Npn`) | `{m}` (`\cs_new:Npn`) | `{m}` (`Exp`) | `{m}` (`\cs_new:Npn`) |
| **`\<Pfx>Print`** | `O{} m` | `O{} m o` | `g o` | **`O{frac} g`** | `g O{}` | `o` *(peek)* | `{}` *(peek)* | `O{} m` | `{}` *(peek)* |
| **`\<Pfx>Get`** | `s m m !o` *(hoặc `{kv}{out}`)* | `m` | `g o` | `g O{}` | `g O{}` | `o` *(peek)* | `{}` *(peek)* | `O{} m m` | `{}` *(peek)* |
| **`\<Pfx>Draw*` / `Plot*`** | `{m}` / `{m O{} m}` | `O{} m` | `m O{}` | `m O{}` / `m` | `m O{}` | `m O{}` | `m O{}` / `{}` | `O{} m` | `m O{}` / `O{}` |
| **`\<Pfx>Setup` / `Set`** | `{m}` (`ViewportSetup`) | `{m}` (`GeoSetup`) | `O{}` (`TikzSet`) | — | — | `O{}` (`TikzSet`) | — | — | `{m}` (`TikzSet`) |
| **`\<Pfx>Theme` / `DefineTheme`** | `s m` / `m o` | `s m` / `m o g` *(file cũ có `m`/`m m`)* | `s m` / `m o` | `s m` / `m o` | `s m` / `m o` | `s m` / `m o` | `s m` / `m o` | `s m` / `m o` | `s m` / `m o` |

### Các điểm lệch đáng chú ý từ ma trận trên:
1. **`\<Pfx>Val` là nhóm đồng nhất nhất:** 9/9 gói đều nhận một đối số `{id.prop}` (hoặc biểu thức) và có tính **expandable**. Chỉ khác nhau ở kỹ thuật định nghĩa (`\NewExpandableDocumentCommand` ở 5 gói vs `\cs_new:Npn` ở 4 gói).
2. **`\<Pfx>Print` có tới 5 kiểu chữ ký khác nhau:**
   - Đáng chú ý nhất là **lệch nội bộ ngay trong `LinAlgCompute`**: `\LPPrint{O{frac} g}` (`src/lpcompute-store.code.tex:310`) đặt `[opt]` **trước** `{id}`, trong khi toàn bộ các lệnh khác cùng file như `\LPGet{g O{}}` (`:335`), `\LPMatrix{g O{}}` và `\LPPrintMatrix{g O{}}` đều đặt `[opt]` **sau** `{id}`.
3. **`\<Pfx>Get` có 4 cơ chế nhận đầu ra hoàn toàn khác nhau:**
   - 6 gói Nhóm A dùng `into=\macro` bên trong `[...]` (`\GraphGet{G.order}[into=\n]`).
   - `StatCompute` dùng 2 tham số bắt buộc + `[opts]` đầu (`\StatGet[round=2]{id.mean}{\res}`).
   - `FuncCompute` vừa dùng `\FastCalcGet*{id}{field}[\macro]` vừa dùng `\CalcGetDomain{func=f}{dom}` (trả vào ID mới chứ không phải macro TeX).
   - `GeoCompute` dùng `\GeoGet{m}` nhận tham số key-value hoặc tên.
4. **`\<Pfx>Theme` & `\<Pfx>DefineTheme`:** Đã đồng bộ rất tốt qua `design-015` (8/9 gói dùng `{s m}` và `{m o}`). Riêng `GeoCompute` có khai báo cũ `{m}` và `{m m}` ở `drivers/fastgeo-draw.sty:431-433` trước khi bị `drivers/geodraw-theme.code.tex:204-218` (`{m o g}`, `{s m}`) ghi đè lúc nạp — nên dọn bỏ bản cũ để tránh nhầm lẫn khi đọc mã.

---

## 4. Lệch về Khóa (Keys), Định danh & Vấn đề Kỹ thuật

1. **Khóa định danh đối tượng (`id=` vs `name=`):**
   - 8/9 gói dùng `id=<tên>` khi viết dạng key-value (`\GeoPoint{id=A}`, `\GraphNew[id=G, ...]`, `\SetReal[id=A, ...]`).
   - Riêng `FuncCompute` dùng `name=<tên>` (`\CalcNewFunction{name=f, ...}`).
2. **Quy ước đặt tên khóa (`kebab-case` vs `snake_case` vs `camelCase`):**
   - **6/9 gói** (`GraphCompute`, `LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `TrigCompute`) đã sạch **100% `kebab-case`** (không có `snake_case` hay `camelCase`).
   - **3 gói còn lại vẫn pha trộn:**
     - `StatCompute`: **18 khóa `snake_case`** (`x_label`, `y_label`, `x_unit`, `y_unit`, `grade_level`, ...).
     - `GeoCompute`: **17 khóa `snake_case`** (`label_style`, `padding_x`, `padding_y`, `label_margin`, `distance_mode`, ...) + **6 khóa `camelCase`** (`excenterA`, `feuerbachA`, ...).
     - `FuncCompute`: **8 khóa `snake_case`** (`domain_crop`, `x_list`, `with_concavity`, `y_clip`, `t_range`, ...).
3. **Rủi ro từ tham số `g` (75 lệnh):**
   - `GraphCompute` (32), `ProbCompute` (22), `LinAlgCompute` (21) đang dựa vào `g` của `xparse`/`ltcmd` để tạo cú pháp song thức `{id}[keys]` / `[id=..., keys]`. Vì `g` đã deprecated trong LaTeX3 (dễ ăn nhầm khoảng trắng hoặc đối số `{...}` tiếp theo nếu không cẩn thận), việc thống nhất một **chuẩn duy nhất** sẽ giúp loại bỏ dần `g`.

---

## 5. Tổng hợp Mức độ Lệch & Thứ tự Ưu tiên

| Mức độ | Hạng mục lệch | Phạm vi ảnh hưởng | Gợi ý xử lý |
| :---: | :--- | :--- | :--- |
| **P0** | Vị trí `[opts]` & cú pháp của `\<Pfx>Print`, `\<Pfx>Get` (đặc biệt lỗi ngược chiều `\LPPrint{O{frac} g}` vs `\LPGet{g O{}}`) | Cả 9 gói | Chốt 1 chuẩn vị trí `[opts]` và cơ chế `into=\macro` cho toàn dự án trong `design-016` |
| **P0** | Loại bỏ `g` deprecated ở 75 lệnh (`Graph`, `LinAlg`, `Prob`) & đồng bộ cách cài đặt song thức | 3 gói (75 lệnh) | Thay bằng bộ phân tích chuẩn hóa (hoặc thống nhất 1 kiểu tham số không dùng `g`) |
| **P1** | Cú pháp lai tạo trong `FuncCompute` (`name=` vs `id=`, `m O{} m`, `s m m !o`, `{kv}{out}`) | `FuncCompute` | Bổ sung alias/adapter chuẩn hóa tương thích ngược |
| **P1** | Tên khóa `snake_case` / `camelCase` còn sót (`StatCompute`: 18, `GeoCompute`: 23, `FuncCompute`: 8) | 3 gói (49 khóa) | Thêm alias `kebab-case` chính thức và giữ `snake_case` làm deprecated alias |
| **P2** | Dọn định nghĩa `\GeoTheme` / `\GeoDefineTheme` trùng ở `GeoCompute/drivers/fastgeo-draw.sty` & chuẩn hóa `\NewExpandableDocumentCommand` cho 4 gói `*Val` | 5 gói | Dọn dẹp kỹ thuật, không ảnh hưởng người dùng |

---

## 6. Đề xuất 3 Phương án Chuẩn hóa cho `design-016`

### Phương án S1 — Chuẩn hóa theo Nhóm A (`{id}[keys]` / `[id=..., keys]`) — **Khuyến nghị**
- **Quy tắc cốt lõi:**
  - Mọi lệnh tạo/thao tác đối tượng nhận **song thức** `\Cmd{<id>}[<keys>]` hoặc `\Cmd[<keys>]{<id>}` / `\Cmd[id=<id>, <keys>]` (cài đặt bằng helper `expl3` chuẩn thay cho `g`).
  - Lệnh đọc nhanh: `\<Pfx>Val{<id>.<prop>}` (`\NewExpandableDocumentCommand`).
  - Lệnh trích biến & in: `\<Pfx>Get{<id>.<prop>}[into=\macro]` (hoặc `\<Pfx>Get[into=\macro]{<id>.<prop>}` nếu cho phép song thức `[opts]` trước/sau) và `\<Pfx>Print{<id>.<prop>}[<opts>]`.
  - Toàn bộ khóa dùng `kebab-case` + `id=`.
- **Ưu điểm:** Đã có **6/9 gói** (`Graph`, `LinAlg`, `Prob`, `Seq`, `Set`, `Trig`) đi theo hướng này; hợp tự nhiên với người dùng LaTeX khi tham số chính `{id}` nổi bật và tùy chọn nằm trong `[...]`.
- **Nhược điểm:** Cần viết lớp adapter tương thích ngược cho `FuncCompute`, `GeoCompute`, `StatCompute` (vốn hay đặt `[opts]` trước `{id}` hoặc viết tất cả trong `{...}`).

### Phương án S2 — Chuẩn hóa theo kiểu LaTeX truyền thống (`\Cmd[<opts>]{<arg>}`)
- **Quy tắc cốt lõi:** Mọi lệnh dùng `O{} m` (tùy chọn luôn đứng trước trong `[...]`, đối tượng/dữ liệu chính đứng sau trong `{...}`), giống `\includegraphics[opts]{file}`, `\GeoDraw[opts]{ids}`, `\StatPrint[opts]{id.metric}`.
- **Ưu điểm:** Không bao giờ cần `g` hay bộ peek phức tạp; chuẩn mực 100% theo `ltcmd`.
- **Nhược điểm:** Phải đổi chữ ký phần lớn lệnh ở **6 gói Nhóm A** (`Graph`, `LinAlg`, `Prob`, `Seq`, `Set`, `Trig`) vốn đang đặt `[opts]` sau `{id}`.

### Phương án S3 — Chuẩn hóa "Hội tụ tối thiểu" (Chuẩn theo nhóm vai trò lệnh)
- Giữ nguyên cấu trúc riêng của từng gói với các lệnh chuyên biệt miền, nhưng **bắt buộc đồng nhất 100% chữ ký** cho **6 nhóm lệnh lõi dùng chung**:
  1. `\<Pfx>Val{<id>.<prop>}`
  2. `\<Pfx>Get{<id>.<prop>}[into=\macro]`
  3. `\<Pfx>Print{<id>.<prop>}[<opts>]`
  4. `\<Pfx>Draw*` / `\<Pfx>Plot*` (chọn 1 vị trí thống nhất cho `[opts]`)
  5. `\<Pfx>Setup{<keys>}`
  6. `\<Pfx>Theme[*]{<name>}` & `\<Pfx>DefineTheme{<name>}[<base>]{<keys>}` (đã xong ở `design-015`)
- **Ưu điểm:** Rủi ro breaking thấp nhất, triển khai nhanh nhất.
- **Nhược điểm:** Vẫn còn khác biệt ở các lệnh tạo đối tượng giữa Nhóm A (`\SeqAP{u}[...]`) và Nhóm B/C (`\GeoPoint{id=A, ...}`, `\CalcNewFunction{name=f, ...}`).

---

## 7. Các Điểm Cần Người dùng Chốt Trước Khi Viết `design-016`

1. Chọn phương án tổng thể: **S1** (song thức `{id}[keys]`/`[id=..., keys]`), **S2** (`[opts]{id}` truyền thống), hay **S3** (chỉ chuẩn hóa 6 nhóm lệnh lõi)?
2. Với `\<Pfx>Get`: thống nhất lưu vào macro qua `[into=\macro]` hay tham số bắt buộc `{\macro}`?
3. Với 3 gói còn `snake_case`/`camelCase` (`FuncCompute`, `GeoCompute`, `StatCompute`): chuyển sang `kebab-case` kèm alias cũ trong 1 chu kỳ hay giữ nguyên?
4. Có dứt điểm loại bỏ argspec `g` (75 lệnh ở `GraphCompute`, `LinAlgCompute`, `ProbCompute`) ngay trong đợt triển khai `design-016` không?
