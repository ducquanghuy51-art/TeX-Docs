# Báo cáo Rà soát: Tồn dư Cú pháp Vị trí (Positional) trong Ví dụ `GeoCompute`

> **Mã tài liệu:** `rev-021` · **Ngày:** `2026-12-04`  
> **Đối tượng rà soát:** `GeoCompute` (`src/fastgeo-extra.code.tex`, `api/fastgeo-user-api.md`, `testfiles/`) & hiển thị trên `TeXAtlas` (`geoCompute.ts`)  
> **Tham chiếu quy chuẩn:** `design-016` (`.agents/rules/api-syntax-and-theme-standards.md`)

---

## 1. Tóm tắt Vấn đề

Dù toàn gói `GeoCompute` đã thống nhất chuyển sang cú pháp **key–value**, trong các ví dụ hiển thị trên `TeXAtlas` và trong tài liệu [fastgeo-user-api.md](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/GeoCompute/api/fastgeo-user-api.md#L1806-L1818) vẫn còn đoạn mã gọi theo kiểu **vị trí đa cặp ngoặc (positional)**:

```latex
\GeoMidpoint{M}{A}{C}
\GeoOrthocenter{H}{A}{B}{C}                 
\GeoCircumcenterFromPoints{O}{A}{B}{C}      
\GeoPerpendicularLineFromPoints{Pp}{P}{A}{B}
\GeoAngleBisector{Bi}{A}{B}{C}
\GeoAngleBisectorEx{Be}{A}{B}{C}
\GeoIncenterAndContacts{I}{Ta}{Tb}{Tc}{A}{B}{C}
\mbox{}
```

---

## 2. Phân tích Nguyên nhân Gốc rễ

### 2.1. Nhóm "8 lệnh dựng cốt lõi" giữ song song 2 chế độ (Key–Value + Positional cũ)
Tại [fastgeo-extra.code.tex](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/GeoCompute/src/fastgeo-extra.code.tex#L585-L660), đúng **8 lệnh** (`\GeoMidpoint`, `\GeoPointReflect`, `\GeoPerpendicularLineFromPoints`, `\GeoCircumcenterFromPoints`, `\GeoOrthocenter`, `\GeoAngleBisector`, `\GeoAngleBisectorEx`, `\GeoIncenterAndContacts`) được đăng ký tại `\AtBeginDocument` với chữ ký `{ O{} m }` và rẽ nhánh bằng `\tl_if_in:nnTF {##2} { = }`:

- **Nhánh có `=` (Key–Value):** Chuyển sang `\GeoPoint{ type = midpoint, ... }` hoặc `\__fastgeo_kv_*`.
- **Nhánh không có `=` (Positional cũ):** Gọi `\__fastgeo_cmd_*` / `\__fastgeo_pos_*` để **đọc thủ công các nhóm `{...}` tiếp theo** từ luồng token (chính là kỹ thuật peek `{}` thủ công mà `design-016` đã cấm áp dụng cho lệnh mới).

Nhánh positional cũ này vẫn được giữ lại để tương thích ngược với các bài kiểm thử cũ trong `GeoCompute/testfiles/` ([fastgeo-010-phase7.lvt](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/GeoCompute/testfiles/fastgeo-010-phase7.lvt#L16) và [fastgeo-015-triangle-centers-lines.lvt](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/GeoCompute/testfiles/fastgeo-015-triangle-centers-lines.lvt#L15)).

### 2.2. Tài liệu `fastgeo-user-api.md` vẫn giữ khối ví dụ cũ và `TeXAtlas` trích xuất nguyên văn
- Trong [fastgeo-user-api.md](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/GeoCompute/api/fastgeo-user-api.md#L1802-L1820) (và lặp lại ở các dòng `2500–2517`, `2600–2617`, ...), khối `**Ví dụ**` dùng chung cho nhóm lệnh trên vẫn là đoạn code cũ viết theo cú pháp positional (kèm `\mbox{}` ở cuối để ép xuất trang).
- Vì đoạn code này dài `< 700` ký tự và không chứa `<...>`, script `TeXAtlas/scripts/sync-compute-libraries.mjs` đã trích xuất **nguyên văn** đưa vào `exampleCode` của cả 8 lệnh trong [geoCompute.ts](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/TeXAtlas/src/data/libraries/geoCompute.ts), khiến người dùng nhìn thấy cú pháp cũ ngay trên giao diện `TeXAtlas`.

### 2.3. Chưa có kiểm tra tự động chặn cú pháp positional trong ví dụ
- `qa/check_api.py` hiện mới kiểm tra tên lệnh (`\Geo*`), khung `8+6` và liên kết nội bộ; chưa có rule kiểm tra các khối ```` ```latex ```` ví dụ trong `api/*-user-api.md` có còn dùng lệnh positional nhiều cặp ngoặc `{...}{...}{...}` hay không.

---

## 3. Đề xuất Giải pháp Xử lý

### Phương án A: Chuẩn hóa toàn bộ Ví dụ & Tài liệu sang Key–Value (Khuyến nghị trước mắt)
- **Mục tiêu:** 100% ví dụ hiển thị trên `TeXAtlas` và `api/fastgeo-user-api.md` chỉ dùng cú pháp **key–value chuẩn**, không còn `\GeoMidpoint{M}{A}{C}` hay `\mbox{}` dư thừa.
- **Thực hiện:**
  1. Cập nhật các khối `**Ví dụ**` trong `GeoCompute/api/fastgeo-user-api.md` sang key–value chuẩn cho cả 8 lệnh:
     - `\GeoMidpoint{id=M, points={A,C}}` (hoặc dạng đơn thức `design-016` `\GeoMidpoint{M}[points={A,C}]` nếu nâng cấp chữ ký `{ m O{} }`)
     - `\GeoOrthocenter{id=H, of={A,B,C}}`
     - `\GeoCircumcenterFromPoints{id=O, of={A,B,C}}`
     - `\GeoPerpendicularLineFromPoints{id=Pp, through=P, perpendicular-to={A,B}}`
     - `\GeoAngleBisector{id=Bi, vertex=A, rays={B,C}}`
     - `\GeoAngleBisectorEx{id=Be, vertex=A, rays={B,C}}`
     - `\GeoIncenterAndContacts{id=I, of={A,B,C}, contacts={Ta,Tb,Tc}}`
  2. Chạy lại `node TeXAtlas/scripts/sync-compute-libraries.mjs` để cập nhật `geoCompute.ts`.

### Phương án B: Xóa bỏ hoàn toàn nhánh Positional cũ (Triệt để theo `design-016`)
- Nếu dự án quyết định **không giữ tương thích ngược** cho cú pháp positional đa ngoặc:
  1. Xóa nhánh `\__fastgeo_pos_*` / `\__fastgeo_cmd_*` trong `GeoCompute/src/fastgeo-extra.code.tex` (dòng `585–660`), chuyển 8 lệnh về chuẩn `{ m O{} }` (`\<Cmd>{<id>}[<keys>]`) hoặc `{ O{} m }` chỉ nhận key–value, rồi lắp ráp lại `src/fastgeo.sty`.
  2. Cập nhật `testfiles/fastgeo-010-phase7.lvt`, `testfiles/fastgeo-015-triangle-centers-lines.lvt`, `tests/` và chạy `l3build check` trên 3 engine.
