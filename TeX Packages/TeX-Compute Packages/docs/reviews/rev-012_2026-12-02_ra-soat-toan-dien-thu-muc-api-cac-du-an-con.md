# Báo cáo Rà soát Toàn diện Thư mục `api/` & Hệ thống API của 9 Dự án con `*Compute`

> **Ngày rà soát:** 2026-12-02  
> **Phạm vi:** Thư mục `api/` và đối chiếu bề mặt lệnh công khai (`src/`, `drivers/`, `README.md`, `scripts/`) trên cả **9 dự án con**: `FuncCompute`, `GeoCompute`, `GraphCompute`, `LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `StatCompute`, `TrigCompute`.  
> **Mục tiêu:** Đánh giá hiện trạng tổ chức tài liệu `api/`, độ khớp mã nguồn ↔ tài liệu, sự phân mảnh của hệ thống API giữa các gói, và đề xuất khung chuẩn hóa thống nhất cả **cách viết tài liệu API** lẫn **kiến trúc giao diện API**.

---

## 1. Bảng Tổng hợp Kiểm kê Hiện trạng `api/` (9/9 gói)

| Gói | Tệp trong `api/` | Quy mô | Lệnh công khai (`src/`+`drivers/`) | Độ phủ tên lệnh trong `api/` | Link chết (đường dẫn cũ) | Link từ `<Pkg>/README.md` tới `api/` |
|---|---|---:|---:|---:|---:|---|
| **FuncCompute** (`fastcalc`) | 4 (`api-001..003`, `README.md`) | ~3,295 dòng (~205 KB) | 49 (`\FastCalc*`: 48, `\fastcalcTkzTab`: 1) | 49/49 (**100%**) | **2** (`api-003`) | ✅ Có (`api/api-001_...`) |
| **GeoCompute** (`fastgeo`) | 10 (`api-001..003`, `fastgeo-api-reference.md`, `COMMANDS.md`, `compatibility.md`, `api-conventions.md`, `fastgeo-draw-reference.md`, `reference-commands.tex`, `README.md`) | ~17,915 dòng (~999 KB) | 156 lệnh `\Geo*` (320 định nghĩa `*DocumentCommand`) | 156/156 (**100%**) | 0 | ❌ Chưa |
| **GraphCompute** (`fastgraph`) | 2 (`fastgraph-api-reference.md`, `README.md`) | 2,397 dòng (~237 KB) | 42 (`\Graph*`) | 42/42 (**100%**) | 0 | ❌ Chưa |
| **LinAlgCompute** (`lpcompute` / `fastlinalg`) | 3 (`api-001`, `api-002`, `README.md`) | 3,591 dòng (~295 KB) | 30 (`\LP*`) | 30/30 (**100%**) | 0 | ❌ Chưa |
| **ProbCompute** (`fastprob`) | 2 (`fastprob-api-reference.md`, `README.md`) | 42 dòng (~3.2 KB) | 44 (`\Prob*`) | **29/44 (65.9%)** | 0 | ❌ Chưa |
| **SeqCompute** (`fastseq`) | 2 (`fastseq-api-reference.md`, `README.md`) | 629 dòng (~60 KB) | 39 (`\Seq*`: 28, `\Fin*`: 11) | 39/39 (**100%**) | 0 | ❌ Chưa |
| **SetCompute** (`fastset`) | 2 (`fastset-api-reference.md`, `README.md`) | 553 dòng (~55 KB) | 41 (`\Set*`: 30, `\Logic*`: 9, phụ trợ toán: 2) | 41/41 (**100%**) | **2** (`fastset-api-reference.md`) | ❌ Chưa |
| **StatCompute** (`faststats`) | 11 (`api-001..010`, `README.md`) | 3,447 dòng (~329 KB) | 190 (`\Stat*`: 179, `\fp@*`: 6, `\Fast*`: 5) | **176/190 (92.6%)** | **35** (`api-001..010`) | ❌ Chưa |
| **TrigCompute** (`fasttrig`) | 2 (`fasttrig-api-reference.md`, `README.md`) | 1,968 dòng (~143 KB) | 41 (`\Trig*`) | 41/41 (**100%**) | **1** (`README.md`) | ❌ Chưa |

**Điểm tích cực ghi nhận:**
- Cả 9/9 gói đều có `api/README.md`, và không có gói nào đặt mã nguồn `.sty`/`.code.tex` hay file tạm `.log`/`.aux` vào `api/` (tuân thủ quy tắc cấm của `design-000`).
- 7/9 gói đạt độ phủ 100% về sự xuất hiện tên lệnh công khai trong tài liệu `api/`.

---

## 2. Các Vấn đề Trọng tâm Phát hiện được

### 2.1 Phân mảnh mô hình tổ chức tệp trong `api/` (4 kiểu khác nhau)
1. **Kiểu 1 — Một tài liệu hợp nhất (`<pkg>-api-reference.md` + `README.md`):** `GraphCompute`, `SeqCompute`, `SetCompute`, `TrigCompute`, `ProbCompute`.
2. **Kiểu 2 — Tách đôi Developer vs User (`api-001_*`, `api-002_*`, không có ngày):** `LinAlgCompute`.
3. **Kiểu 3 — Đánh số theo module + ngày (`api-NNN_YYYY-MM-DD_*.md`):**
   - `FuncCompute`: `api-001` (tổng hợp + `expl3`), `api-002` (user), và `api-003` (*proposed roadmap* — thực chất là tài liệu đề xuất thiết kế/kế hoạch, đặt nhầm vào `api/`).
   - `StatCompute`: tách thành 10 tệp (`api-001`..`api-008` từng phần, `api-009` hợp nhất toàn bộ, `api-010` đặc tả `fastPlots` alpha) gây trùng lặp nội dung giữa `api-001..008` và `api-009`.
4. **Kiểu 4 — Chồng chéo nhiều thế hệ tài liệu (`GeoCompute`):** Có tới **10 tệp** (~999 KB), gồm cả cặp `api-001` (dev) / `api-002` (user, 7,625 dòng) / `api-003` (theme) lẫn `fastgeo-api-reference.md` (6,632 dòng), `COMMANDS.md`, `fastgeo-draw-reference.md`, `api-conventions.md`, `compatibility.md` và `reference-commands.tex` (file sinh tự động nhưng header vẫn trỏ đường dẫn cũ `tools/make_reference.py`, `examples/mini/`, `docs/coverage.md`). Trong khi đó, `GeoCompute/api/README.md` chỉ liệt kê 4 trên 10 tệp.

### 2.2 Sai lệch nội dung, thiếu hụt và liên kết chết
1. **`ProbCompute/api/fastprob-api-reference.md` lỗi thời nghiêm trọng:**
   - Chỉ dài 35 dòng (tóm tắt), thiếu **15/44** lệnh hiện có (`\ProbClassical`, `\ProbGeometric`, `\ProbPoisson` ở `src/` và các lệnh bảng/TikZ ở `drivers/` như `\ProbPrintTreeTable`, `\ProbPrintTable`, `\ProbPrintTrueFalseItems`, `\ProbCornellStyle`, `\ProbCornellPanel`).
   - Mục 3 liệt kê 8 tệp trình bày/đồ họa (`fastprob-table-driver`, `fastprob-exam`, `fastprob-tikz-*`) thuộc `src/`, trong khi thực tế cả 8 tệp (đuôi `.code.tex`) đều đã chuyển sang `drivers/`.
2. **`StatCompute` lộ macro nội bộ và thiếu tài liệu:**
   - Thiếu 14/190 định nghĩa trong `api/`, bao gồm các macro dùng ký tự `@` kiểu LaTeX2e cũ trong `drivers/fastplots*` (`\fp@draw@pieslice`, `\fp@draw@pie@inside@label`, `\fp@draw@pie@outside@label`, ...) và 5 lệnh `\Stat...F`.
3. **40 liên kết hỏng trỏ về đường dẫn tuyệt đối của workspace cũ (`file:///d:/1. TexLive Wrapper/Package_Sources/...`):**
   - `StatCompute/api/`: **35** liên kết hỏng.
   - `FuncCompute/api/api-003_...`: **2** liên kết hỏng.
   - `SetCompute/api/fastset-api-reference.md`: **2** liên kết hỏng.
   - `TrigCompute/api/README.md`: **1** liên kết hỏng.
4. **`api/README.md` sơ sài và thiếu liên kết từ gốc gói:**
   - 8/9 gói (trừ `FuncCompute`) chưa liên kết tới `api/` từ `<Pkg>/README.md`.
   - 8/9 `api/README.md` lặp nguyên một câu mô tả chung `"Tài liệu API của <Pkg>"` cho mọi dòng bảng; riêng `TrigCompute/api/README.md` có định dạng chi tiết 3 cột khác biệt hoàn toàn nhưng lại dính 1 link tuyệt đối hỏng.

### 2.3 Bất đồng nhất trong Hệ thống API & Cách thiết kế Lệnh giữa 9 Gói

| Khía cạnh | Nhóm đã hội tụ (`Graph`, `Seq`, `Set`, `Trig`, `Prob`, `LinAlg`) | Nhóm lệch chuẩn / lai (`Func`, `Geo`, `Stat`) | Vấn đề cần thống nhất |
|---|---|---|---|
| **Tên gói `.sty` vs tên thư mục** | `fastgraph`, `fastseq`, `fastset`, `fasttrig`, `fastprob`; riêng `LinAlgCompute` dùng song song `lpcompute.sty` + `fastlinalg.sty` | `fastcalc` (`FuncCompute`), `fastgeo` (`GeoCompute`), `faststats` (`StatCompute`) | `LinAlgCompute` đang dùng hai tên (`lpcompute-*` trong `api/` và `drivers/` vs `fastlinalg.sty`). |
| **Tiền tố lệnh công khai** | `Graph`: `\Graph*`; `Prob`: `\Prob*`; `Trig`: `\Trig*`; `LinAlg`: `\LP*`. Riêng `Seq` dùng hai tiền tố (`\Seq*` + `\Fin*`), `Set` dùng hai tiền tố (`\Set*` + `\Logic*`). | `Func`: `\FastCalc*` + `\fastcalcTkzTab`; `Geo`: `\Geo*`; `Stat`: `\Stat*` + `\Fast*` + `\fp@*` | Cần quy ước 1 tiền tố chính mỗi gói (và chuẩn hóa tiền tố driver/hằng số). |
| **Kiểu cú pháp đối số** | Ưu tiên **Targeted Key-Value** (`\Cmd{id}[keys]` hoặc `\Cmd[id=..., keys]`) với chữ ký `g O{}` / `m O{}` / `o` | `Func`: `s m m !o` / `m m`; `Geo`: `m` + `O{}` (156–320 định nghĩa); `Stat`: thuần vị trí `{arg1}{arg2}...` cho 149+ lệnh | Cần thống nhất cú pháp chuẩn giữa **tạo/biến đổi đối tượng**, **truy xuất dữ liệu**, và **trình bày/vẽ**. |
| **Hợp đồng truy xuất (Access Layer)** | Bộ ba `\*Val` (expandable) / `\*Print` (định dạng) / `\*Get` (gán macro) với dot-notation `{id.prop}` (`Geo`, `LinAlg`, `Prob`, `Seq`, `Set`, `Trig`). *Lưu ý: `Graph` hiện chỉ có `\GraphPrint` và `\GraphGet`, thiếu `\GraphVal`.* | `Func`: `\FastCalcGet`, `\FastCalcGetFP`, `\FastCalcRecordGet`, `\FastCalcQuerySolutionsAt`; `Stat`: 102+ macro getter rời dạng positional (`\StatMean{ds}`, ...) | Cần chuẩn hóa hợp đồng L5 chung: `\*Val` (`O(1)` expandable), `\*Print`, `\*Get` với `{id.prop}` ở mọi gói. |
| **Tách tầng Driver** | `Graph`, `Seq`, `Set`, `Trig`, `Prob` tách rõ `*-tikz-driver`, `*-table-driver`, `*-exam`, `*-tikz-themes` trong `drivers/` | `LinAlg` dùng `lpcompute-pedagogy` + `lpcompute-tikz`; `Stat` dùng `fastplots.sty`; `Func` dùng `*-json`, `*-projection`, `*-tikz`, `*-tkztab`; `Geo` dùng `fastgeo-draw.sty` | Cách đặt tên file driver và tên lệnh xuất (`\PkgPrint*` vs `\PkgTikz*` vs `fastplots`) chưa đồng bộ. |
| **Kiểm soát trôi tài liệu (Drift)** | 0/6 gói có script tự động kiểm tra độ phủ `api/` | `FuncCompute` có `scripts/gen-docs.lua`; `GeoCompute` có `scripts/coverage.py`, `make_reference.py` | 7/9 gói kiểm tra độ phủ hoàn toàn thủ công. |

---

## 3. Đề xuất Khung Thống nhất Hệ thống API & Cách viết Tài liệu `api/`

### 3.1 Chuẩn hóa Tổ chức & Cách viết Thư mục `api/` (Áp dụng đồng nhất cho 9/9 gói)

1. **Cấu trúc tệp chuẩn tối đa 3–4 tệp rõ vai trò trong `api/`:**
   - `api/README.md` — Mục lục chuẩn hóa (bảng 3 cột: *Tài liệu*, *Đối tượng/Phạm vi*, *Mô tả ngắn*), liên kết tương đối `./...`, kèm bản đồ ngắn gọn các nhóm mô-đun (`src/` & `drivers/`).
   - `api/<pkg>-api-reference.md` (hoặc tách cặp cố định `<pkg>-user-api.md` + `<pkg>-dev-api.md` nếu gói quá lớn như `GeoCompute`/`FuncCompute`) — **SSOT duy nhất cho người dùng/tích hợp**, thay cho việc rải 10 tệp rời hoặc giữ nhiều bản v1/v2 trùng lặp.
   - *(Tùy chọn cho gói sinh tự động)* `api/<pkg>-commands-generated.tex` (nếu dùng biên dịch LaTeX).
   - **Loại bỏ khỏi `api/`:** Chuyển các tài liệu đề xuất/roadmap (như `FuncCompute/api/api-003_..._roadmap.md`) về `docs/plans/` hoặc `docs/design/`; gộp hoặc lưu trữ các bản trùng/cũ tại `GeoCompute` và `StatCompute` (`api-001..008` đã gộp trong `api-009`).
   - **Cấm tuyệt đối liên kết `file:///...` cứng:** Toàn bộ liên kết nội bộ trong `api/*.md` bắt buộc dùng đường dẫn tương đối (`./...`, `../src/...`, `../drivers/...`).

2. **Khung cấu trúc chuẩn 8 mục cho `<pkg>-api-reference.md` (kế thừa từ nhóm `Graph`/`Seq`/`Set`/`Trig` đã chứng minh hiệu quả):**
   1. **Tổng quan, Phiên bản & Cách nạp gói** (tùy chọn `\usepackage[<opts>]{<pkg>}`, phân tầng `src/` và `drivers/`).
   2. **Bảng Tra cứu Nhanh (Master Quick-Reference Index)** — liệt kê 100% lệnh công khai theo nhóm chức năng + chữ ký ngắn gọn.
   3. **Quy ước Cú pháp & Lược đồ `l3keys`** — bảng khóa (`key`, kiểu, mặc định, ý nghĩa) cho từng họ lệnh.
   4. **Đặc tả Chi tiết Từng Lệnh & Môi trường** — mỗi lệnh theo mẫu thống nhất: *Chữ ký* → *Mô tả* → *Tham số/Khóa* → *Ví dụ tối thiểu (MWE)* → *Lỗi có thể gặp*.
   5. **Hợp đồng Truy xuất & Payload Schema (`Access Layer`)** — liệt kê đầy đủ key dot-notation `{id.prop}` và cấu trúc payload `expl3` (nếu công khai).
   6. **Giao diện Trình bày & Tùy biến (`drivers/` & Themes/Hooks)**.
   7. **Danh mục Mã Chẩn đoán (`l3msg` Catalog)** — mã thông báo, mức độ (`error`/`warning`/`info`), nguyên nhân và cách xử lý.
   8. **Bẫy Thường gặp & Quy tắc Tương thích (Pitfalls & Migration)**.

3. **Liên kết hai chiều:** Mọi `<Pkg>/README.md` ở gốc gói phải có mục **Tài liệu** liên kết trực tiếp tới `api/README.md` và tài liệu API chính.

### 3.2 Chuẩn hóa Thiết kế Hệ thống API giữa 9 Gói

1. **Quy ước tên & tiền tố 1-1:**
   - Thống nhất mỗi gói có **1 tên gói `.sty` chính** (`fast<domain>.sty`) và **1 tiền tố lệnh chính** (`\<Domain>...`), hạn chế phân tán đa tiền tố như `\Seq`/`\Fin`, `\Set`/`\Logic`, `\LP`/`fastlinalg`, `\Stat`/`\fp@`.
   - Khi cần giữ alias tương thích ngược (như `lpcompute.sty` ↔ `fastlinalg.sty`), ghi rõ alias chính/phụ ngay ở Mục 1 của tài liệu API.
2. **Chuẩn hóa chữ ký lệnh (`xparse` + `l3keys`):**
   - Lệnh khởi tạo/tác vụ trên đối tượng có danh tính: `\<Domain><Action>{<id>}[<key=val>]` (hoặc hỗ trợ song song `[ id = <id>, ... ]` qua `g O{}`).
   - Toàn bộ tên khóa `l3keys` dùng `kebab-case` (chữ thường, gạch ngang), không trộn `snake_case` và `camelCase`.
3. **Chuẩn hóa Bộ ba Hợp đồng Truy xuất (`L5 Access Contract`) trên 9/9 gói:**
   - `\<Domain>Val{<id.prop>}` — expandable $O(1)$, trả về giá trị thô (dùng được trong biểu thức/so sánh/tính toán lồng nhau). *(Bổ sung `\GraphVal` cho `GraphCompute`, chuẩn hóa cầu nối `{id.prop}` cho `FuncCompute` và `StatCompute` bên cạnh các wrapper sẵn có.)*
   - `\<Domain>Print{<id.prop>}[<opts>]` (hoặc `o`) — định dạng LaTeX hoàn chỉnh (`fmt=auto|tex|frac|dec|raw`, ...).
   - `\<Domain>Get{<id.prop>}[\macro]` — gán giá trị vào biến điều khiển `\macro` cục bộ để dùng lại trong TeX.
4. **Chuẩn hóa Tách tầng `drivers/` & Kiểm soát Độ phủ Tự động:**
   - Chuyển hoặc dọn các macro nội bộ dùng `@` (như `\fp@draw@...` trong `StatCompute/drivers/`) sang chuẩn `expl3` (`\__faststats_...`), tách bạch hoàn toàn private vs public trong mã nguồn.
   - Xây dựng 1 script kiểm tra độ phủ dùng chung ở cấp workspace (hoặc `qa/check_api_coverage.py` cho từng gói) để tự động đối chiếu danh sách `\NewDocumentCommand` trong `src/` + `drivers/` với `api/*.md`, phát hiện lệnh thiếu tài liệu, file liệt kê sai vị trí (như `ProbCompute`), và liên kết chết.

---

## 4. Lộ trình Đề xuất Triển khai Chuẩn hóa (Ưu tiên từ Cao xuống Thấp)

- **P0 — Sửa lỗi tức thì (Không phá vỡ API code):**
  1. Khắc phục **40 liên kết chết** (`file:///d:/1. TexLive Wrapper/...`) trong `StatCompute/api/`, `FuncCompute/api/`, `SetCompute/api/`, `TrigCompute/api/`.
  2. Bổ sung liên kết tới `api/README.md` trong `<Pkg>/README.md` của 8 gói còn thiếu và chuẩn hóa bảng chỉ mục `api/README.md` của 9 gói.
  3. Cập nhật gấp `ProbCompute/api/fastprob-api-reference.md` (bổ sung 15 lệnh còn thiếu và sửa bảng mô-đun `drivers/` vs `src/`).
- **P1 — Gọn hóa & Chuẩn hóa cấu trúc `api/`:**
  1. Tinh giản `GeoCompute/api/` (xác định 1–2 tệp SSOT, cập nhật `api/README.md` và header `reference-commands.tex`).
  2. Tinh giản `StatCompute/api/` (đưa `api-009` thành tài liệu chính, gắn nhãn rõ vai trò tham chiếu chi tiết hoặc gộp `api-001..008`, `api-010`).
  3. Di chuyển `FuncCompute/api/api-003_..._roadmap.md` về thư mục kế hoạch/thiết kế (`plans/` hoặc `docs/plans/`).
  4. Viết lại tài liệu `api/<pkg>-api-reference.md` theo khung 8 mục thống nhất (bắt đầu từ `ProbCompute`, `StatCompute`, `LinAlgCompute`).
- **P2 — Hội tụ Hệ thống API & Tự động hóa QA:**
  1. Ban hành đặc tả **Unified Compute API Convention** (`design-012`) quy định chuẩn tiền tố lệnh, `l3keys` `kebab-case`, bộ ba `\*Val`/`\*Print`/`\*Get`, và chuẩn `drivers/`.
  2. Bổ sung kiểm tra độ phủ `api/` & kiểm tra liên kết tương đối vào `qa/` / `gate/` để ngăn tái diễn tình trạng thiếu lệnh và link chết.
