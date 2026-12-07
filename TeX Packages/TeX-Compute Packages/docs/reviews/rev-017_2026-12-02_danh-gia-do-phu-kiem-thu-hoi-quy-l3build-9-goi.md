# Đánh giá Toàn diện Độ phủ Kiểm thử Hồi quy `l3build` (`testfiles/`) trên 9 Gói `*Compute` (`rev-017`)

- **Ngày lập:** 2026-12-02
- **Phạm vi:** Thư mục `testfiles/`, cấu hình `build.lua`, cùng đối chiếu với `tests/*.tex` và `qa/*.tex` của toàn bộ 9 gói (`FuncCompute`, `GeoCompute`, `GraphCompute`, `LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `StatCompute`, `TrigCompute`).
- **Mục tiêu:** Đo lường chính xác mức độ bảo vệ hồi quy của `l3build check` hiện tại, chỉ ra các điểm mù đối với các chuẩn hóa `design-015` (driver vẽ & theme) và `design-016` (cú pháp `{id}[keys]`, `[into=\macro]`, `kebab-case`), và đề xuất phương án chuẩn hóa kiểm thử (`design-017`).

---

## 1. Tổng quan & Bảng Thống kê Độ phủ `testfiles/` trên 9 Gói

Cấu hình `build.lua` trên **9/9 gói** đã đồng nhất chạy `checkengines = {"pdftex", "xetex", "luatex"}` (`stdengine = "pdftex"`). Tuy nhiên, khi đo thực tế trên toàn bộ **83 tệp `.lvt`** (tổng **9.631 dòng**, **292 khối `\TEST`**) và đối chiếu với **643 lệnh `DocumentCommand`** công khai trong `src/` + `drivers/`, mức độ phủ bị phân hóa cực đoan:

| Gói | `.lvt` / `.tlg` | Tổng dòng `.lvt` | Khối `\TEST` | Phủ lệnh trong `testfiles/` | Tệp ngoài (`tests/*.tex` + `qa/*.tex`) | Đánh giá |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `GraphCompute` | **30 / 30** | 2.829 | 52 | **43 / 45 (95,6%)** | 1 + 0 | Tầng 1 — Rất tốt |
| `FuncCompute` | **29 / 29** | 6.148 | 234 | **40 / 52 (76,9%)** | 4 + 0 | Tầng 1 — Tốt |
| `GeoCompute` | **18 / 18** | 611 | 0 *(dùng `\typeout`)* | **62 / 156 (39,7%)** | 152 + 1 | Tầng 2 — Trung bình |
| `LinAlgCompute` | **1 / 1** | 7 | 1 | **0 / 30 (0,0%)** | 1 + 13 | Tầng 3 — Chỉ có smoke test |
| `ProbCompute` | **1 / 1** | 7 | 1 | **0 / 44 (0,0%)** | 11 + 0 | Tầng 3 — Chỉ có smoke test |
| `SeqCompute` | **1 / 1** | 7 | 1 | **0 / 42 (0,0%)** | 20 + 0 | Tầng 3 — Chỉ có smoke test |
| `SetCompute` | **1 / 1** | 7 | 1 | **0 / 42 (0,0%)** | 27 + 0 | Tầng 3 — Chỉ có smoke test |
| `StatCompute` | **1 / 1** | 8 | 1 | **0 / 188 (0,0%)** | 9 + 0 | Tầng 3 — Chỉ có smoke test |
| `TrigCompute` | **1 / 1** | 7 | 1 | **0 / 44 (0,0%)** | 27 + 0 | Tầng 3 — Chỉ có smoke test |
| **Tổng cộng** | **83 / 83** | **9.631** | **292** | **145 / 643 (22,6%)** | **252 + 14 = 266** | — |

---

## 2. Phân tầng Độ phủ Thực tế (3 Tầng)

### Tầng 1 — Đạt chuẩn hồi quy thực (`GraphCompute`, `FuncCompute`)
- **`GraphCompute` (95,6% lệnh):** Bộ `testfiles/` bao phủ gần như toàn bộ `L0`–`L5` và drivers (`30` tệp `.lvt`, `52` `\TEST`), có sẵn bộ assert chuẩn (`support/fastgraph-test.sty`: `\FGEQ`, `\FGTRUE`) và kiểm thử tách riêng từng mô-đun.
- **`FuncCompute` (76,9% lệnh):** `29` tệp `.lvt` với `234` khối `\TEST` chi tiết, nhưng còn thiếu kiểm thử cho `\CalcVal` (`Val=false`) và `\CalcPrint` (`Print=false`) — hai lệnh vừa chuẩn hóa ở `design-013`/`016`.

### Tầng 2 — Độ phủ trung bình (`GeoCompute`)
- Có `18` tệp `.lvt` (`6` tệp `draw2-*` + `12` tệp `fastgeo-*`), phủ **39,7%** lệnh công khai (`62/156`).
- Phần lớn kiểm thử chi tiết của `GeoCompute` nằm ở **152 tệp `tests/*.tex`**, không được `l3build check` chạy tự động và không có so sánh `.tlg`. Các tệp `.lvt` hiện không dùng cấu trúc `\TEST{...}{...}` của `regression-test.tex` (0 khối `\TEST`).

### Tầng 3 — Trống hồi quy `0,0%` (`LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `StatCompute`, `TrigCompute`)
- **6/9 gói** chỉ có duy nhất **1 tệp `*-000-smoke.lvt`** (7–8 dòng) chỉ làm đúng một việc là `\usepackage{<pkg>}` để kiểm tra gói nạp không lỗi.
- **0/390 lệnh công khai** của 6 gói này được kiểm thử trong `testfiles/`. Toàn bộ kiểm thử thực tế đang nằm phân tán trong `tests/*.tex` / `qa/*.tex` (`9`–`27` tệp/gói) vốn chỉ kiểm tra **mã thoát biên dịch (`exit 0`)**, **không kiểm tra được sai lệch giá trị đầu ra** (ví dụ tính sai phân số, sai ma trận, sai kết quả `\*Val`, hoặc gãy `[into=\macro]`).

---

## 3. Ma trận Điểm mù theo Hợp đồng Chuẩn hóa (`design-015` & `design-016`)

Bảng dưới đây kiểm tra xem `testfiles/*.lvt` của từng gói đã khóa chặt 6 trụ cột vừa chuẩn hóa hay chưa:

| Gói | `\<Pfx>Val` (`\edef`) | `\<Pfx>Get` (`[into=]`) | `\<Pfx>Print` | `Draw` / `Plot` | `4+1 Theme` (`design-015`) | `class-sync` & Guard L1 `[nodraw]` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `FuncCompute` | ❌ | ✅ *(dạng cũ)* | ❌ | ✅ | ✅ | ❌ |
| `GeoCompute` | ✅ | ✅ *(dạng cũ)* | ❌ | ✅ | ✅ | ❌ |
| `GraphCompute` | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ |
| `LinAlgCompute` | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| `ProbCompute` | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| `SeqCompute` | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| `SetCompute` | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| `StatCompute` | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| `TrigCompute` | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |

### 3 điểm mù nghiêm trọng nhất:
1. **0/9 gói** có `.lvt` kiểm chứng **cầu nối `.cls` (`class-sync`)** và **guard L1 (`[nodraw]` không nạp TikZ / báo lỗi khi gọi lệnh vẽ)** theo `design-015`.
2. **6/9 gói (Tầng 3)** không có bất kỳ `.lvt` nào kiểm tra các lệnh cốt lõi (`\*Val`, `\*Get{...}[into=\macro]`, `\*Print{...}[...]`, `kebab-case`, `\*Theme`, `\*Draw*`).
3. **2/3 gói Tầng 1–2 (`FuncCompute`, `GeoCompute`)** chưa có `.lvt` kiểm tra trực tiếp cú pháp mới `design-016` (`\CalcGet{...}[into=...]`, `\CalcPrint{...}[...]`, `\GeoGet{...}[into=...]`, `\GeoPrint{...}[...]`, và các khóa `kebab-case` mới đổi từ `snake_case`/`camelCase`).

---

## 4. Lệch về Quy chuẩn Đặt tên & Hạ tầng Kiểm thử

1. **Tên tệp `.lvt` chưa đồng nhất theo `design-000` (`<pkg>-NNN-<mo-ta>.lvt`):**
   - `FuncCompute` & `GraphCompute`: dùng `test-*.lvt` (không đánh số `NNN`, không có tiền tố tên gói).
   - `GeoCompute`: trộn `draw2-01..06-*.lvt` và `fastgeo-001..012-*.lvt`.
   - 6 gói Tầng 3: đúng chuẩn `<pkg>-000-smoke.lvt`.
2. **Thiếu chuẩn assert thống nhất:** `GraphCompute` dùng `\FGEQ` / `\FGTRUE` (đóng gói trong `support/fastgraph-test.sty`), `FuncCompute` dùng `\TEST` + `\TYPE`, `GeoCompute` dùng `\typeout` thuần, còn 6 gói kia chưa có bộ assertion nào trong `testfiles/`.

---

## 5. Rủi ro nếu Giữ nguyên Hiện trạng

- **Rủi ro hồi quy âm thầm (Silent Regression):** Khi sửa thuật toán trong `LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `StatCompute`, `TrigCompute`, `l3build check` vẫn báo **`All checks passed`** dù phép tính ra kết quả sai hoàn toàn (miễn là không lỗi cú pháp lúc `\usepackage`).
- **Không thể khóa cứng `design-015` & `design-016`:** Mọi thay đổi tương lai về `[into=\macro]`, `kebab-case`, `sgk-vietnam`/`class-sync` không có chốt chặn tự động trên 6 gói Tầng 3.

---

## 6. Đề xuất 3 Mức Chuẩn hóa Kiểm thử Hồi quy (`design-017`)

### Mức `T-Min` — Hợp đồng Tối thiểu (4 `.lvt`/gói)
- Giữ `*-000-smoke.lvt` và bổ sung đúng **3 `.lvt` hợp đồng** cho mỗi gói Tầng 3 (cộng 1 `.lvt` hợp đồng `design-015`/`016` cho 3 gói Tầng 1–2):
  1. `<pkg>-001-core-compute.lvt`: tạo đối tượng theo `{id}[keys]` + khóa `kebab-case`.
  2. `<pkg>-002-access-io.lvt`: `\*Val` trong `\edef`, `\*Get{...}[into=\macro]`, `\*Print{...}[...]`.
  3. `<pkg>-003-draw-theme-sync.lvt`: L1 `[draw]`/`[nodraw]` guard, 4 theme chuẩn + `class-sync`.
- **Ưu điểm:** Rất nhanh, khóa chặt 100% hợp đồng `design-015` và `design-016` trên cả 9 gói.
- **Nhược điểm:** Độ phủ lệnh của 6 gói Tầng 3 mới đạt ~25–35%.

### Mức `T-Std` — Chuẩn Hồi quy Cân bằng (**Khuyến nghị**, 6–8 `.lvt`/gói cho Tầng 3)
- Bao gồm toàn bộ `T-Min` **cộng thêm 3–5 `.lvt` miền toán học trọng tâm** trích lọc từ `tests/*.tex` / `qa/*.tex` của từng gói Tầng 3 (ví dụ: `LinAlg`: hệ PT, BPT, ma trận, tối ưu LP; `Prob`: tổ hợp, phân phối, Bayes, biến ngẫu nhiên; `Seq`: CSC/CSN, giới hạn, tài chính; `Set`: tập số thực, hữu hạn, logic, Venn; `Stat`: rời rạc, ghép nhóm, biến đổi, hồi quy; `Trig`: góc, PT/BPT lượng giác, tam giác).
- Cộng thêm 1–2 `.lvt` khóa chặt `design-015` (`class-sync` + `[nodraw]`) và `design-016` (`\*Val`, `\*Get[into=]`, `\*Print`, `kebab-case`) cho 3 gói Tầng 1–2 (`FuncCompute`, `GeoCompute`, `GraphCompute`).
- **Ưu điểm:** Đạt độ phủ **≥ 60% lệnh lõi** và **100% hợp đồng `design-015`/`016`** trên cả 9/9 gói; thời gian `l3build check` vẫn gọn (< 30 giây/gói); không phá vỡ tên file `.lvt` đang chạy tốt ở Tầng 1–2.

### Mức `T-Full` — Chuyển đổi Toàn bộ `tests/*.tex` sang `testfiles/*.lvt`
- Đưa phần lớn `252` tệp `tests/*.tex` vào `testfiles/` kèm `.tlg`.
- **Ưu điểm:** Độ phủ > 85% toàn hệ thống.
- **Nhược điểm:** Khối lượng bảo trì `.tlg` khi thay đổi định dạng nhỏ rất lớn và thời gian chạy `l3build check` (nhân 3 engine) tăng gấp nhiều lần.

---

## 7. Các Điểm Cần Người dùng Chốt Trước Khi Viết `design-017`

1. Chọn mức mục tiêu cho đợt chuẩn hóa kiểm thử: **`T-Min`**, **`T-Std`** (khuyến nghị), hay **`T-Full`**?
2. Với 3 gói Tầng 1–2 (`FuncCompute`, `GeoCompute`, `GraphCompute`): giữ nguyên tên file `.lvt` hiện có (`test-*.lvt`, `draw2-*.lvt`) và chỉ thêm file mới theo chuẩn `<pkg>-NNN-*.lvt`, hay đổi tên toàn bộ về `<pkg>-NNN-*.lvt`?
3. Có đưa luôn kiểm thử `pdflatex` / `xelatex` / `lualatex` cho `class-sync` (dùng token `tcCanvas`, `tcInk`, `\tcClassThemeActive`) vào `testfiles/` của cả 9/9 gói không?
