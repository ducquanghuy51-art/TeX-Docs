# Quy chuẩn API, Tiền tố Lệnh, Cú pháp, Khóa & Hệ thống Theme (`design-012`, `013`, `015`, `016`)

Mọi thay đổi, bổ sung lệnh mới hoặc bảo trì trên 9 gói `*Compute` **bắt buộc** tuân thủ nghiêm ngặt các quy chuẩn đã hoàn tất dưới đây:

## 1. Hệ thống Tài liệu `api/` (`design-012`)
- Mỗi gói `*Compute` có đúng 3 tệp chuẩn trong `api/`: `README.md`, `<pkg>-user-api.md` (8 mục chuẩn), `<pkg>-developer-api.md` (6 mục chuẩn).
- Danh mục lệnh trong `api/*.md` phải khớp 100% với mã nguồn `src/` và `drivers/`, không có liên kết chết.

## 2. Tiền tố & Đặt tên Lệnh Công khai (`design-013`)
Mọi lệnh công khai mới phải dùng đúng tiền tố chuẩn của gói tương ứng (cấm tạo tiền tố mới ngoài bảng):

| Gói | Tiền tố chuẩn | Tệp `.sty` chính |
| :--- | :--- | :--- |
| `FuncCompute` | `\Calc*` | `fastcalc.sty` |
| `GeoCompute` | `\Geo*` | `fastgeo.sty` |
| `GraphCompute` | `\Graph*` | `fastgraph.sty` |
| `LinAlgCompute` | `\LP*` | `fastlinalg.sty` |
| `ProbCompute` | `\Prob*` | `fastprob.sty` |
| `SeqCompute` | `\Seq*` / `\Fin*` | `fastseq.sty` |
| `SetCompute` | `\Set*` / `\Logic*` | `fastset.sty` |
| `StatCompute` | `\Stat*` | `faststats.sty` |
| `TrigCompute` | `\Trig*` | `fasttrig.sty` |

## 3. Driver Vẽ hình L1, 4+1 Theme & Cầu nối `.cls` (`design-015`)
- **Cơ chế nạp L1:** Gói lõi mặc định không tự nạp TikZ/driver nặng; hỗ trợ tùy chọn `[draw]`, `[nodraw]`, `[table]`, `[all]` (hoặc tương đương đã chuẩn hóa theo gói) kèm guard báo lỗi rõ ràng nếu gọi lệnh vẽ khi chưa nạp driver.
- **Bộ theme bắt buộc (4+1):**
  - 4 theme chuẩn: `sgk-vietnam`, `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`.
  - 1 theme cầu nối `.cls`: `class-sync` — đọc các token Layer 1 do lớp tài liệu (`.cls`) định nghĩa (`tcCanvas`, `tcInk`, `tcPrimary`, `tcSecondary`, `tcAccent`, `tcHighlight`, `tcMuted`, `tcAxis`, `tcGrid`, `\tcClassBWMode`, `\tcClassLineWidth`, `\tcClassLabelFont`, `\tcClassThemeActive`).
- **Lệnh theme chuẩn:**
  - `\<Pfx>Theme[*]{<tên>}` (`{ s m }`) — kích hoạt theme (bản có `*` hỗ trợ chế độ đen trắng/in ấn).
  - `\<Pfx>DefineTheme{<tên>}[<cơ-sở>]{<khóa>}` — định nghĩa/kế thừa theme mới.

## 4. Cú pháp Lệnh & Quy ước Khóa (`design-016`)
- **Cú pháp đơn thức chuẩn (`{id}[keys]`):**
  - Mọi lệnh tạo đối tượng, tính toán, truy xuất, in ấn và vẽ hình mới **bắt buộc** dùng chữ ký `{ m O{} }`: `\<Pfx><Cmd>{<id>}[<key>=<val>, ...]`.
  - **CẤM** dùng dạng `[id=<id>, <keys>]` hoặc lặp `id=` trong `[...]`.
- **Bộ 3 lệnh truy xuất chuẩn:**
  - `\<Pfx>Val{<id>.<prop>}`: bắt buộc khai báo bằng `\NewExpandableDocumentCommand { m }`.
  - `\<Pfx>Get{<id>.<prop>}[into=\macro]`: trích giá trị vào macro qua khóa `into=`.
  - `\<Pfx>Print{<id>.<prop>}[<opts>]`: tùy chọn `[<opts>]` đặt sau `{<id>.<prop>}`.
- **Lệnh vẽ / biểu đồ:** `\<Pfx>Draw*{<id>}[<opts>]` / `\<Pfx>Plot*{<id>}[<opts>]` — tùy chọn đặt sau đối tượng chính `{<id>}`.
- **100% Khóa `kebab-case`:** Toàn bộ khóa `l3keys` công khai mới chỉ dùng chữ thường và dấu gạch nối `-` (`[a-z0-9-]`); **CẤM** thêm khóa công khai mới dạng `snake_case` hoặc `camelCase`.
- **Cấm tuyệt đối:** Không dùng argspec `g` (deprecated) và không dùng `{}`/`o` peek thủ công cho lệnh mới.
