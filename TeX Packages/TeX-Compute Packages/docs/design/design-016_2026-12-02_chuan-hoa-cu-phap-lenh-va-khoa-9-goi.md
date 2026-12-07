# Đặc tả Chuẩn hóa Cú pháp Lệnh & Quy ước Khóa trên 9 Gói `*Compute` (`design-016`)

- **Ngày ban hành:** 2026-12-02
- **Trạng thái:** Đã phê duyệt phương án (từ `rev-016`) — Sẵn sàng triển khai theo lộ trình `C1` → `C4`.
- **Phạm vi:** Toàn bộ 9 gói `*Compute` (`FuncCompute`, `GeoCompute`, `GraphCompute`, `LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `StatCompute`, `TrigCompute`), bao gồm cả `src/` và `drivers/` cùng tài liệu `api/`.
- **Kế thừa:**
  - `design-013`: Chuẩn tiền tố & tên lệnh (`\Calc*`, `\Geo*`, `\Graph*`, `\LP*`, `\Prob*`, `\Seq*`, `\Set*`, `\Stat*`, `\Trig*`).
  - `design-015`: Chuẩn driver vẽ hình L1, hệ thống theme (`\<Pfx>Theme[*]{<name>}`, `\<Pfx>DefineTheme{<name>}[<base>]{<keys>}`) và cầu nối `.cls`.

---

## 1. Mục tiêu & Quyết định Kiến trúc Cốt lõi

Nhằm thống nhất hoàn toàn trải nghiệm viết mã LaTeX trên cả 9 gói `*Compute` (khắc phục các điểm lệch đã chỉ ra trong `rev-016`), toàn bộ hệ thống áp dụng **4 nguyên tắc bắt buộc**:

1. **Cú pháp đơn thức chuẩn (`S1` — chỉ dùng `{id}[keys]`):**
   - Mọi lệnh tạo đối tượng, tính toán, truy xuất, in ấn và vẽ hình có tham số định danh/đối tượng chính đều dùng dạng duy nhất:
     ```latex
     \<Pfx><Action>{<id>}[<key>=<val>, ...]
     ```
   - **Không** dùng dạng song thức `[id=<id>, <keys>]` và **không** lặp khóa `id=` bên trong `[<keys>]`.
2. **Cơ chế trích xuất biến thống nhất (`[into=\macro]`):**
   - Mọi lệnh `\<Pfx>Get` trích kết quả vào macro TeX đều dùng dạng:
     ```latex
     \<Pfx>Get{<id>.<prop>}[into=\<macro>]
     ```
3. **100% Khóa `kebab-case`:**
   - Toàn bộ khóa key-value công khai trong cả 9 gói dùng **chữ thường nối bằng dấu gạch nối** (`kebab-case`, ví dụ: `x-label`, `domain-crop`, `label-style`, `decimal-mark`). Không dùng `snake_case` hay `camelCase` cho khóa chính thức.
4. **Loại bỏ dứt điểm argspec `g` (deprecated):**
   - Cấm tuyệt đối dùng `g` trong `\NewDocumentCommand` / `\DeclareDocumentCommand`. Loại bỏ toàn bộ **75 lệnh** đang dùng `g` ở `GraphCompute` (32), `ProbCompute` (22) và `LinAlgCompute` (21), thay bằng `m O{}` chuẩn `ltcmd`.

---

## 2. Đặc tả Chữ ký Chuẩn (`ltcmd` / `xparse`) theo Nhóm Lệnh

Mọi lệnh công khai trên 9 gói phải tuân theo bảng chữ ký chuẩn sau:

| Nhóm lệnh | Khai báo `ltcmd` chuẩn | Cú pháp người dùng | Ghi chú bắt buộc |
| :--- | :--- | :--- | :--- |
| **1. Tạo / Tính toán đối tượng** | `\NewDocumentCommand \PfxCmd { m O{} }` | `\<Pfx>Cmd{<id>}[<keys>]` | `<id>` là đối số bắt buộc `#1`; `[<keys>]` là đối số tùy chọn `#2` |
| **2. Đọc nhanh (Expandable)** | `\NewExpandableDocumentCommand \PfxVal { m }` | `\<Pfx>Val{<id>.<prop>}` | Bắt buộc dùng `\NewExpandableDocumentCommand` ở cả 9 gói (thay `\cs_new:Npn`) |
| **3. Trích xuất vào macro** | `\NewDocumentCommand \PfxGet { m O{} }` | `\<Pfx>Get{<id>.<prop>}[into=\macro, ...]` | Luôn nhận `into=\macro` qua `#2`; thêm tùy chọn phụ (`round=...`, `default=...`) nếu cần |
| **4. In ấn / Hiển thị** | `\NewDocumentCommand \PfxPrint { m O{} }` | `\<Pfx>Print{<id>.<prop>}[<opts>]` | Sửa dứt điểm các lệnh ngược chiều như `\LPPrint{O{frac} g}` → `{m O{frac}}` |
| **5. Vẽ hình / Đồ thị / Bảng** | `\NewDocumentCommand \PfxDraw* { s m O{} }` hoặc `{ m O{} }` | `\<Pfx>Draw*{<id>}[<opts>]` | Tham số đối tượng `{<id>}` (hoặc `{<id1,id2>}`) đứng trước `[<opts>]` |
| **6. Cấu hình toàn cục** | `\NewDocumentCommand \PfxSetup { m }` | `\<Pfx>Setup{<keys>}` | Áp dụng cho lệnh cấu hình không gắn `<id>` (`\GeoSetup`, `\CalcSetup`, `\TrigTikzSet`...) |
| **7. Hệ thống Theme (`design-015`)** | `\NewDocumentCommand \PfxTheme { s m }`<br>`\NewDocumentCommand \PfxDefineTheme { m O{} m }` / `{ m o }` | `\<Pfx>Theme[*]{<name>}`<br>`\<Pfx>DefineTheme{<name>}[<base>]{<keys>}` | Giữ nguyên chuẩn `design-015`; dọn bản khai báo trùng cũ nếu có |

### Lưu ý về lệnh có 2 đối số bắt buộc hoặc star `*`:
- Nếu lệnh thực sự cần 2 đối số bắt buộc (ví dụ chuyển đổi/xuất bảng giữa hai đối tượng `src` và `dst`), chữ ký chuẩn là `{ m m O{} }` hoặc `{ s m m O{} }` — **`[opts]` luôn đứng sau các đối số bắt buộc `{...}`**, không đặt `[opts]` trước hoặc kẹp giữa `{m}`.

---

## 3. Quy chuẩn Khóa (`kebab-case`) & Lộ trình Chuyển đổi

### 3.1. Quy tắc đặt tên khóa
- Chỉ sử dụng ký tự `[a-z0-9-]` và dấu phân cấp `/` (nếu dùng l3keys sub-module).
- **Cấm:** dấu gạch dưới `_` (`snake_case`) và chữ hoa giữa từ (`camelCase`) ở tên khóa công khai.
- Định danh đối tượng: truyền qua đối số `#1` (`{<id>}`), không dùng khóa `name=` hay `id=` trong trường hợp lệnh đã nhận `{<id>}`.

### 3.2. Bảng chuyển đổi trọng điểm cho 3 gói còn pha trộn

| Gói | Khóa / Cú pháp cũ | Chuẩn mới (`design-016`) | Ghi chú |
| :--- | :--- | :--- | :--- |
| `FuncCompute` | `name=<f>` trong `{kv}` | `{<f>}[...]` (đối số `#1`) | Giữ `{name=<f>, ...}` làm fallback 1 chu kỳ |
| `FuncCompute` | `domain_crop`, `x_list`, `with_concavity`, `y_clip`, `t_range`, ... (8 khóa) | `domain-crop`, `x-list`, `with-concavity`, `y-clip`, `t-range`, ... | Tạo alias `kebab-case` chính thức + giữ alias cũ |
| `GeoCompute` | `label_style`, `padding_x`, `padding_y`, `label_margin`, `distance_mode`, ... (17 khóa) | `label-style`, `padding-x`, `padding-y`, `label-margin`, `distance-mode`, ... | Tạo alias `kebab-case` chính thức + giữ alias cũ |
| `GeoCompute` | `excenterA`..`C`, `feuerbachA`..`B`, ... (6 khóa `camelCase`) | `excenter-a`..`c`, `feuerbach-a`..`b`, ... | Tạo alias `kebab-case` chính thức + giữ alias cũ |
| `StatCompute` | `x_label`, `y_label`, `x_unit`, `y_unit`, `grade_level`, ... (18 khóa) | `x-label`, `y-label`, `x-unit`, `y-unit`, `grade-level`, ... | Bổ sung đầy đủ alias `kebab-case` (1 số khóa plot đã có ở `design-015`, rà soát toàn bộ `src/` & `drivers/`) |

---

## 4. Quy chuẩn Cài đặt `expl3` & Chính sách Tương thích Ngược

1. **Thay thế `g` và `{}`/`o` peek bằng `m O{}` tường minh:**
   - Với 3 gói `GraphCompute`, `LinAlgCompute`, `ProbCompute`: thay `{ g o }` / `{ g O{} }` bằng `{ m O{} }`.
   - Với `LinAlgCompute`: sửa `\LPPrint{O{frac} g}` → `\LPPrint{m O{frac}}` (nhận `\LPPrint{A}[frac]` hoặc `\LPPrint{A}`).
   - Với `SeqCompute`, `SetCompute`, `TrigCompute`: thay `{ o }` / `{}` + dispatcher `peek` bằng `{ m O{} }` trực tiếp trên các lệnh đã chốt chuẩn `design-016` (bỏ nhận `[id=..., keys]`).
2. **Xử lý các gói trước đây dùng `O{} m` (`GeoCompute`, `StatCompute`, `FuncCompute`):**
   - Toàn bộ chữ ký công khai chuẩn chuyển sang `{ m O{} }` (`\<Pfx>Draw{<id>}[<opts>]`, `\<Pfx>Print{<id>.<prop>}[<opts>]`, `\<Pfx>Get{<id>.<prop>}[into=\macro]`).
   - Để tránh làm gãy các bài kiểm thử hồi quy `testfiles/` hiện có trong quá trình chuyển tiếp (nếu cần), có thể:
     - Hoặc cập nhật đồng bộ `testfiles/` + `.tlg` và `drivers/` theo chữ ký chuẩn `m O{}` (ưu tiên sạch sẽ ở các gói mới),
     - Hoặc cung cấp helper nhận diện tương thích tạm thời bên trong (nếu gói có số lượng lớn test cũ như `GeoCompute` 156 lệnh, `StatCompute` 188 lệnh) nhưng **tài liệu API chính thức chỉ ghi duy nhất cú pháp `{<id>}[<keys>]`**.
3. **Dọn dẹp kỹ thuật:**
   - Xóa khai báo cũ `\GeoDefineTheme{m m}` và `\GeoTheme{m}` trong `GeoCompute/drivers/fastgeo-draw.sty` (đã bị `drivers/geodraw-theme.code.tex` ghi đè theo `design-015`).

---

## 5. Tiêu chuẩn Kiểm chứng & Tự động hóa

Sau mỗi giai đoạn (`C1`–`C4`), mọi gói nằm trong phạm vi giai đoạn phải đạt:

1. **Lint chữ ký & khóa:**
   - **0** lệnh công khai dùng argspec `g` (`\NewDocumentCommand ... { ... g ... }`).
   - **0** lệnh `*Val` định nghĩa bằng `\cs_new:Npn` (9/9 dùng `\NewExpandableDocumentCommand`).
   - **0** khóa chính thức viết dạng `snake_case` hoặc `camelCase`.
2. **Kiểm thử LaTeX & Gate:**
   - `l3build check` → `All checks passed` (cập nhật `.lvt`/`.tlg` nếu chữ ký lệnh thay đổi).
   - `python <Pkg>/gate/check.py` → `EXIT=0`.
   - `python <Pkg>/qa/lint_dag.py` (nếu có) → `EXIT=0`.

---

## 6. Lộ trình Triển khai 4 Giai đoạn (`C1` → `C4`)

| Giai đoạn | Phạm vi gói | Nội dung thực hiện chính | Tiêu chí hoàn tất |
| :---: | :--- | :--- | :--- |
| **C1** | `GraphCompute`, `LinAlgCompute`, `ProbCompute` | Loại bỏ toàn bộ **75 lệnh** dùng argspec `g` sang `m O{}`; sửa `\LPPrint{O{frac} g}` → `\LPPrint{m O{frac}}`; thống nhất `\GraphVal` dùng `\NewExpandableDocumentCommand` | `0` lệnh `g` trong 3 gói; `l3build check` + `gate/check.py` PASS 3/3 |
| **C2** | `SeqCompute`, `SetCompute`, `TrigCompute` | Chuyển các lệnh dùng `{ o }` / `{}` + dispatcher `peek` sang chữ ký tường minh `{ m O{} }` (`{id}[keys]`); chuyển `\SeqVal`, `\SetVal`, `\TrigVal` sang `\NewExpandableDocumentCommand` | Không còn lệnh chính dùng `{}` peek; `l3build check` + `gate/check.py` PASS 3/3 |
| **C3** | `FuncCompute`, `GeoCompute`, `StatCompute` | Chuẩn hóa `\Calc*`, `\Geo*`, `\Stat*` sang `{id}[keys]` (`m O{}`), `[into=\macro]`; chuyển toàn bộ 49 khóa `snake_case`/`camelCase` sang `kebab-case` (kèm alias cũ nếu cần); dọn `fastgeo-draw.sty` | `0` khóa chính `snake_case`/`camelCase`; `l3build check` + `gate/check.py` PASS 3/3 |
| **C4** | Toàn bộ 9 gói + `api/` + `CHANGELOG.md` | Đồng bộ 18 tệp `api/*-user-api.md` & `*-developer-api.md` theo đúng chữ ký `{id}[keys]`, `[into=\macro]`, `kebab-case`; cập nhật `CHANGELOG.md` (`[Unreleased]`); chạy kiểm tra tổng hợp 9/9 gói | 9/9 gói PASS `l3build check`, `gate/check.py` và kiểm tra lint tổng thể |
