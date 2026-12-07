# Đặc tả Chuẩn hóa Hệ thống API & Tài liệu `api/` cho 9 Gói `*Compute`

> **Mã tài liệu:** `design-012` · **Ngày:** 2026-12-02  
> **Cơ sở rà soát:** [rev-012_2026-12-02_ra-soat-toan-dien-thu-muc-api-cac-du-an-con.md](../reviews/rev-012_2026-12-02_ra-soat-toan-dien-thu-muc-api-cac-du-an-con.md)  
> **Tham chiếu quy chuẩn cấu trúc:** [design-000_2026-12-02_package-structure-rules.md](./design-000_2026-12-02_package-structure-rules.md)  
> **Phạm vi áp dụng:** Toàn bộ 9 dự án con (`FuncCompute`, `GeoCompute`, `GraphCompute`, `LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `StatCompute`, `TrigCompute`).

---

## 1. Mục tiêu & Nguyên tắc Thiết kế Thống nhất

Đặc tả này thiết lập **chuẩn chung duy nhất** trên 2 phương diện cho toàn bộ hệ sinh thái `*Compute`:
1. **Cách viết & tổ chức thư mục `api/`** — mọi gói có cấu trúc chỉ mục, khung tài liệu, độ phủ và liên kết đồng nhất, không còn tài liệu rời rạc, trùng lặp hay link chết.
2. **Thiết kế hệ thống API LaTeX (`src/` + `drivers/`)** — thống nhất cách đặt tên gói/lệnh, cú pháp đối số `xparse`/`l3keys`, hợp đồng truy xuất dữ liệu (Access Layer), tách tầng trình bày (`drivers/`) và chuẩn hóa chẩn đoán (`l3msg`).

---

## 2. Chuẩn Tổ chức & Cách viết Tài liệu trong `api/`

### 2.1 Cấu trúc tệp chuẩn trong `<Pkg>/api/` (Bộ khung 3 tệp đồng nhất cho 9/9 gói)

Mọi thư mục `<Pkg>/api/` bắt buộc có **đúng 3 tệp** với tên và vai trò thống nhất tuyệt đối (`<pkg>` là tên gói viết thường: `fastcalc`, `fastgeo`, `fastgraph`, `fastlinalg`, `fastprob`, `fastseq`, `fastset`, `faststats`, `fasttrig`):

| Tệp | Bắt buộc? | Vai trò |
|---|---|---|
| `api/README.md` | **Bắt buộc** | Mục lục chỉ mục chuẩn hóa (bảng 3 cột) + bản đồ phân hệ `src/` & `drivers/` |
| `api/<pkg>-user-api.md` | **Bắt buộc** | Tài liệu API cho người dùng cuối (LaTeX2e): cách nạp, lệnh công khai 100%, khóa `l3keys`, truy xuất `Val`/`Print`/`Get`, trình bày `drivers/`, `l3msg` & bẫy thường gặp |
| `api/<pkg>-developer-api.md` | **Bắt buộc** | Tài liệu API cho nhà phát triển (`expl3`): bản đồ tệp & DAG, cấu trúc lưu trữ/vòng đời, hàm programmatic `\<pkg>_...`, hợp đồng Backend ↔ Driver & độ phủ |

**Quy định loại trừ đối với `api/`:**
- **CẤM** giữ tệp ngoài bộ khung 3 tệp trên trong `api/`. Tài liệu đề xuất/kiến trúc chuyên sâu đặt ở `design/`, sổ tay/bảng phụ trợ/tệp `.tex` sinh tự động cho manual đặt ở `manuals/` (hoặc `support/`).
- **CẤM** đặt mã nguồn (`.sty`, `.code.tex`) hoặc artifacts biên dịch (`.aux`, `.log`, `.out`) vào `api/`.
- **CẤM** dùng đường dẫn tuyệt đối `file:///...` trỏ ra hệ thống tệp cục bộ; mọi liên kết trong `api/*.md` bắt buộc dùng **đường dẫn tương đối** (`./...`, `../src/...`, `../drivers/...`).

### 2.2 Khuôn mẫu chuẩn cho `api/README.md`

Mọi `<Pkg>/api/README.md` phải dùng bảng **3 cột** thống nhất liệt kê đủ cả 2 tài liệu `user` & `developer`:

```markdown
# <PkgName> (`<pkg>`) — API Documentation Index

Tài liệu tham chiếu API chính thức cho gói LaTeX `<pkg>` (<phiên-bản>).

## Danh mục Tài liệu

| Tài liệu | Phạm vi / Đối tượng | Mô tả |
|---|---|---|
| [<pkg>-user-api.md](./<pkg>-user-api.md) | Người dùng cuối (LaTeX2e) | Cẩm nang tra cứu 100% lệnh công khai, khóa `l3keys`, dot-notation, `drivers/` & `l3msg` |
| [<pkg>-developer-api.md](./<pkg>-developer-api.md) | Nhà phát triển (`expl3`) | Kiến trúc mô-đun, sổ đăng ký/vòng đời, hàm `\<pkg>_...` & hợp đồng Backend ↔ Driver |
```

Và mọi `<Pkg>/README.md` ở gốc gói phải có mục **Tài liệu & Tham chiếu API** trỏ về `./api/README.md` và `./api/<pkg>-user-api.md`.

### 2.3 Khung 8 mục chuẩn cho `<pkg>-user-api.md` & Cấu trúc `<pkg>-developer-api.md`

Mọi tài liệu tham chiếu API chính thức tuân theo khung 8 mục chuẩn (kế thừa từ nhóm `GraphCompute`, `SeqCompute`, `SetCompute`, `TrigCompute`):

1. **Tổng quan, Phiên bản & Kiến trúc Nạp gói** — `\usepackage[<opts>]{<pkg>}`, yêu cầu engine/gói phụ thuộc, bảng phân tầng `src/` và `drivers/`.
2. **Bảng Tra cứu Nhanh (Master Quick-Reference Index)** — liệt kê **100%** lệnh & môi trường công khai theo nhóm chức năng kèm chữ ký ngắn.
3. **Quy ước Cú pháp & Hệ thống Khóa `l3keys`** — bảng tham số chuẩn (`key`, kiểu giá trị, mặc định, ràng buộc).
4. **Đặc tả Chi tiết Từng Lệnh & Môi trường** — mỗi lệnh theo mẫu cố định:
   - *Chữ ký* (`\Cmd{...}[...]`)
   - *Mục đích & Mô hình toán học*
   - *Bảng khóa `l3keys` (bắt buộc / tùy chọn)*
   - *Thuộc tính lưu trữ / Giá trị trả về*
   - *Ví dụ tối thiểu (MWE)*
5. **Hợp đồng Truy xuất Dữ liệu (`L5 Access Contract` / Payload Schemas)** — danh mục khóa dot-notation `{id.prop}` theo từng loại đối tượng.
6. **Tầng Trình bày, Đồ họa & Tùy biến (`drivers/`, Themes & Hooks)** — lệnh in bảng, lời giải sư phạm, đề thi (`exam`), vẽ `TikZ` và bảng màu/theme.
7. **Danh mục Mã Chẩn đoán (`l3msg` Diagnostics)** — mã lỗi/cảnh báo, điều kiện kích hoạt và cách khắc phục.
8. **Bẫy Thường gặp, Giới hạn & Ghi chú Tương thích** — giới hạn miền/độ chính xác, lưu ý hiệu năng và tương thích engine (`pdflatex`, `xelatex`, `lualatex`).

---

## 3. Chuẩn Thiết kế Hệ thống API cho 9 Gói `*Compute`

### 3.1 Quy ước Tên gói & Tiền tố Lệnh Công khai

| Dự án con | Tên gói `.sty` chính | Tiền tố lệnh chuẩn | Trạng thái & Điều chỉnh định hướng (P2) |
|---|---|---|---|
| `FuncCompute` | `fastcalc.sty` | `\FastCalc...` | Đã hội tụ `\FastCalc*`; chuẩn hóa `\fastcalcTkzTab` → alias `\FastCalcTkzTab` |
| `GeoCompute` | `fastgeo.sty` | `\Geo...` | Đã thống nhất 1 tiền tố `\Geo*`; `fastgeo-draw.sty` là tầng vẽ chuẩn |
| `GraphCompute` | `fastgraph.sty` | `\Graph...` | Đã thống nhất 1 tiền tố `\Graph*` |
| `LinAlgCompute` | `fastlinalg.sty` *(alias `lpcompute.sty`)* | `\LP...` / `\FastLinAlg...` | Ghi rõ quan hệ wrapper `fastlinalg` ↔ `lpcompute` trong API; giữ alias tương thích ngược |
| `ProbCompute` | `fastprob.sty` | `\Prob...` | Đã thống nhất 1 tiền tố `\Prob*` |
| `SeqCompute` | `fastseq.sty` | `\Seq...` *(và `\Fin...`)* | Cung cấp/chuẩn hóa alias `\SeqFin...` hoặc phân tách rõ phân hệ tài chính `\Fin*` |
| `SetCompute` | `fastset.sty` | `\Set...` *(và `\Logic...`)* | Phân tách rõ phân hệ logic `\Logic*` và tránh định nghĩa đè ký hiệu chuẩn ngoài scope |
| `StatCompute` | `faststats.sty` | `\Stat...` | Loại bỏ macro nội bộ `\fp@*` khỏi bề mặt công khai (chuyển sang `\__fastplots_...`), chuẩn hóa `\Fast*` → alias `\Stat...` |
| `TrigCompute` | `fasttrig.sty` | `\Trig...` | Đã thống nhất 1 tiền tố `\Trig*` |

### 3.2 Quy ước Cú pháp Đối số & Khóa `l3keys`

1. **Cú pháp lệnh khởi tạo/tính toán đối tượng (`g O{}`):**
   - Hỗ trợ đồng thời hai dạng tương đương:
     - **Targeted Key-Value (khuyên dùng):** `\<Domain><Action>{<id>}[ key-1 = val-1, ... ]`
     - **Pure Key-Value:** `\<Domain><Action>[ id = <id>, key-1 = val-1, ... ]`
2. **Đặt tên khóa `l3keys`:** Toàn bộ dùng **`kebab-case`** (`show-steps`, `decimal-mark`, `max-k`, `overlay-from`), không trộn lẫn `snake_case` hay `camelCase`.
3. **Đặt tên thuộc tính truy xuất (`dot-notation`):** Toàn bộ dùng `snake_case` hoặc quy ước thống nhất trong bảng Section 5 (ví dụ `{id.mean}`, `{id.p_union}`, `{id.found_coeff}`) với định danh không chứa dấu cách.
4. **Cơ chế Fail-Before-Commit:** Kiểm tra đủ khóa bắt buộc, khóa lạ (`unknown-key`), phạm vi miền và xung đột ID (`duplicate-id`) trước khi ghi vào sổ đăng ký toàn cục.

### 3.3 Chuẩn Hợp đồng Truy xuất L5 (`Val` / `Print` / `Get`)

Mọi gói hướng tới cung cấp đủ bộ ba chuẩn trên cùng mô hình `{<id>.<prop>}`:

| Lệnh chuẩn | Đặc tính kỹ thuật | Mục đích sử dụng | Khoảng trống cần bổ sung ở P2 |
|---|---|---|---|
| `\<Domain>Val{<id.prop>}` | **Expandable $O(1)$**, không sinh side-effect, trả về chuỗi/số thô | Lồng vào tính toán, điều kiện, tọa độ, macro khác | `\GraphVal` đã có sẵn trong `GraphCompute/src/fastgraph-access.sty` (`\cs_new:Npn \GraphVal #1`); bổ sung cầu nối tương đương cho `FuncCompute` & `StatCompute` khi nâng cấp tiếp |
| `\<Domain>Print{<id.prop>}[<opts>]` | Định dạng LaTeX hoàn chỉnh (`fmt=auto\|tex\|frac\|dec\|surd\|raw`, `decimals=...`) | In trực tiếp ra tài liệu toán / lời giải | Bổ sung cầu nối `{id.prop}` cho `FuncCompute` & `StatCompute` |
| `\<Domain>Get{<id.prop>}[<\macro>]` *(hoặc `{<id.prop>}[into=\macro]`)* | Gán cục bộ vào macro đích (mặc định trả ra giá trị đã chuẩn hóa nếu bỏ qua đích) | Lưu kết quả vào biến LaTeX để xử lý tiếp | Đồng nhất tham số `into=` / `[ \macro ]` |

### 3.4 Chuẩn Tách tầng Trình bày (`drivers/`) & Nội bộ (`expl3`)

- Toàn bộ lệnh vẽ TikZ, bảng sư phạm (`table-driver`), định dạng đề thi (`exam`) phải nằm trong `drivers/`, tách biệt hoàn toàn khỏi lõi tính toán `src/`.
- Tên tệp driver theo mẫu chuẩn: `drivers/<pkg>-tikz-driver.sty` (hoặc `.code.tex`), `drivers/<pkg>-table-driver.*`, `drivers/<pkg>-exam.*`, `drivers/<pkg>-tikz-themes.code.tex`.
- Mọi hàm/biến nội bộ trong `src/` và `drivers/` phải tuân thủ quy ước đặt tên `expl3` (`\__<pkg>_...`, `\l__<pkg>_...`, `\g__<pkg>_...`); **không** dùng ký tự `@` kiểu LaTeX2e cũ trên các macro không thuộc API công khai.

### 3.5 Chuẩn Chống Trôi Tài liệu (Anti-Drift QA)

1. Mọi lệnh tạo bằng `\NewDocumentCommand` / `\ProvideDocumentCommand` / `\DeclareDocumentCommand` / `\NewExpandableDocumentCommand` trong `src/` và `drivers/` đều phải xuất hiện trong `api/` (độ phủ **100%**).
2. Mọi liên kết trong `api/*.md` và `<Pkg>/README.md` phải là đường dẫn tương đối hợp lệ (0 link chết).
3. Mọi thay đổi API công khai phải cập nhật đồng thời `api/` và `<Pkg>/CHANGELOG.md` (`[Unreleased]`).

---

## 4. Lộ trình Triển khai Đợt P0 → P2

- **Đợt P0 (Thực hiện ngay):**
  - Sửa toàn bộ **40 liên kết chết** (`file:///d:/1. TexLive Wrapper/...`) trong `api/` và các link `../plans/` cũ trong `<Pkg>/README.md`.
  - Chuẩn hóa `api/README.md` (bảng 3 cột, liệt kê đủ tệp) và thêm mục **Tài liệu & Tham chiếu API** vào `<Pkg>/README.md` của cả 9 gói.
  - Viết lại đầy đủ `ProbCompute/api/fastprob-api-reference.md` theo khung 8 mục chuẩn, đạt độ phủ **44/44** lệnh và sửa đúng danh sách `src/` vs `drivers/`.
- **Đợt P1 (Chuẩn hóa tài liệu `api/` toàn diện):**
  - Tinh giản `GeoCompute/api/` và `StatCompute/api/` về SSOT gọn rõ; chuyển `FuncCompute/api/api-003_..._roadmap.md` về khu vực kế hoạch.
  - Chuẩn hóa khung 8 mục cho `LinAlgCompute`, `StatCompute`.
- **Đợt P2 (Hội tụ mã nguồn & QA tự động — ✅ Đã hoàn tất 2026-12-02):**
  - Xác nhận `\GraphVal` đã cài đặt sẵn trong `GraphCompute/src/fastgraph-access.sty`; chuẩn hóa alias `\StatPlot*`, `\SeqFin*`, `\SetLogic*` cho `StatCompute`/`SeqCompute`/`SetCompute`, dọn 6 helper nội bộ `\fp@draw@*` sang `expl3` (`\__fastplots_draw_...`) và nạp phẳng `drivers/fastplots.sty`.
  - Bổ sung `qa/check_api.py` và tích hợp vào `gate/check.py` của cả 9/9 gói để tự động kiểm tra độ phủ `api/` & liên kết tương đối.
