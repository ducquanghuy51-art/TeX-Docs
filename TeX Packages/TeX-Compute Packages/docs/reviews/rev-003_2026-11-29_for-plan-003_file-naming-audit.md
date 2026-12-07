# So sánh & Đánh giá Chuẩn hóa Tên gọi Tệp trong 9 Gói `*Compute`

> **Thư mục gốc:** `d:\1. TexLive Wrapper\Package_Sources`  
> **Ngày kiểm toán:** 2026-11-29 · **Chuẩn đối chiếu:** [`../00_PACKAGE-STRUCTURE-RULES.md`](../design/design-000_2026-12-02_package-structure-rules.md)

---

## 1. Bảng so sánh tổng thể mức độ tuân thủ quy tắc đặt tên

Quy ước chuẩn đối chiếu:
- **Mã nguồn (`src/`, `drivers/`):** chữ thường (`lowercase`), phân tách bằng `-`, tiền tố `<pkg>-...`.
- **Tài liệu (`plans/`, `manuals/`, `reviews/`, `design/`):** `<loai>-<NNN>_<YYYY-MM-DD>_<mo-ta-khong-dau>.md` (dùng `-` trong mô tả).
- **Ví dụ (`examples/`):** thư mục `example-NN_YYYY-MM-DD_<mo-ta>/` và tệp `.tex`/`.pdf` bên trong trùng tên thư mục.
- **`testfiles/`:** `<pkg>-NNN-<mo-ta>.lvt`.

| Gói | `src/` & `drivers/` | `examples/` (thư mục / `.tex`) | `plans/` | `manuals/` | `reviews/` | `design/` | `api/` | `testfiles/` |
|---|:---:|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **GraphCompute** | ✅ `fastgraph*.sty` | ✅ **10/10** (`tex_diff=0`) | ⚠️ `1/4` _(nhiều `_` ở cuối)_ | ✅ **8/8** | ⚠️ `0/1` | ⚠️ `design_05_...` | ✅ `fastgraph-api-reference.md` | ⚠️ `test-*.lvt` |
| **SeqCompute** | ✅ `fastseq*.sty` | ✅ **8/8** (`tex_diff=0`) | ⚠️ `0/3` _(`_v3_0`)_ | ✅ **8/8** | ✅ **1/1** | ⚠️ `design_07_...` | ✅ `fastseq-api-reference.md` | ✅ `fastseq-000-smoke.lvt` |
| **SetCompute** | ✅ `fastset*.sty` | ✅ **8/8** (`tex_diff=0`) | ⚠️ `0/3` _(`_v3_0`)_ | ✅ **8/8** | ✅ **1/1** | ⚠️ `design_01_...` | ✅ `fastset-api-reference.md` | ✅ `fastset-000-smoke.lvt` |
| **TrigCompute** | ✅ `fasttrig*.sty` | ✅ **9/9** (`tex_diff=0`) | ⚠️ `0/3` _(`_v3_0`)_ | ✅ **8/8** | ✅ **1/1** | ⚠️ `design_001_...` | ✅ `fasttrig-api-reference.md` | ✅ `fasttrig-000-smoke.lvt` |
| **LinAlgCompute** | ⚠️ `fastlinalg.sty` + `lpcompute.sty` | ✅ **17/17** (`tex_diff=0`) | ✅ **2/2** | ✅ **1/1** | ✅ **1/1** | ⚠️ `design_02_...` | ✅ `api-001/002_...` | ✅ `fastlinalg-000-smoke.lvt` |
| **ProbCompute** | ✅ `fastprob*.code.tex` | ✅ **8/8** (`tex_diff=0`) | ✅ **2/2** | ✅ **1/1** | ✅ **2/2** | ⚠️ `design_04_...` | ✅ `fastprob-api-reference.md` | ✅ `fastprob-000-smoke.lvt` |
| **FuncCompute** | ✅ `fastcalc*.sty` | ⚠️ **5/5** thư mục _(5 `.tex` tên cũ `example-00N`)_ | ⚠️ `2/6` _(4 cũ dùng `_`)_ | ⚠️ `7/11` _(thêm `.tex`/`.pdf`/`benchmark.md`)_ | ⚠️ `3/7` _(4 cũ dùng `_`)_ | ⚠️ `architecture_blueprint*.md` | ✅ `api-001..003_...` | ⚠️ `test-*.lvt` |
| **StatCompute** | ✅ `faststats*.code.tex` | ⚠️ **15/15** thư mục _(15 `.tex` tên cũ `ex_NN_...`)_ | ❌ `0/9` _(`plan_NN_`)_ | ❌ `0/14` _(`manual_NN_`)_ | ❌ `0/3` _(`rev_NN_`)_ | ❌ `design_01_...` | ⚠️ `api_01..10_...` | ✅ `faststats-000-smoke.lvt` |
| **GeoCompute** | ✅ `fastgeo*.code.tex` | ❌ **1/46** _(44 thư mục cũ `imo_*`, `vmo_*`, `mini`, ...)_ | ✅ **13/13** | ⚠️ `7/22` _(thêm manual/báo cáo `.md`)_ | ✅ **3/3** | — _(chưa có file)_ | ⚠️ `fastgeo-api-reference.md` + `api-001..003` | ✅ `fastgeo-001..lvt` |

> Chú thích: ✅ Đạt chuẩn đồng bộ · ⚠️ Đạt một phần / biến thể nhỏ · ❌ Còn dùng quy ước cũ chưa đồng bộ.

---

## 2. Đánh giá chi tiết theo từng nhóm tệp

### 2.1 Mã nguồn (`src/` và `drivers/`) — Mức đồng bộ rất cao (~98%)
- **Điểm mạnh:** 100% tệp mã nguồn ở cả 9 gói đều dùng **chữ thường hoàn toàn** (không còn ký tự hoa nào trong tên tệp `src/` hay `drivers/`, kể cả `StatCompute/src/faststats.sty`).
- **Điểm khác biệt còn lại:**
  - `Func`, `Graph`, `Seq`, `Set`, `Trig` dùng phần mở rộng `.sty` cho các mô-đun con (`fastseq-kernel.sty`).
  - `Geo`, `Stat`, `LinAlg`, `Prob` dùng `.code.tex` cho các mô-đun con (`fastprob-kernel-rat.code.tex`).
  - `LinAlgCompute` giữ song song `fastlinalg.sty` và `lpcompute.sty` để tương thích ngược.

### 2.2 Thư mục ví dụ (`examples/`) — 6/9 gói đạt chuẩn hoàn toàn
- **Nhóm đạt 100% (6 gói):** `GraphCompute`, `LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `TrigCompute` — cả tên thư mục lẫn tên `.tex`/`.pdf` bên trong đều khớp `example-NN_YYYY-MM-DD_<mo-ta>`.
- **Nhóm lệch tên `.tex` bên trong (2 gói):**
  - `FuncCompute`: 5 thư mục đã đổi sang `example-01_...`–`example-05_...`, nhưng các tệp `.tex`/`.pdf` bên trong vẫn mang tên cũ `example-001_...`–`example-005_...`.
  - `StatCompute`: 15 thư mục đã đổi sang `example-01_...`–`example-15_...`, nhưng các tệp `.tex`/`.pdf` bên trong vẫn mang tên cũ `ex_01_2026-11-18_...`–`ex_15_...`.
- **Chưa đồng bộ trên đĩa (1 gói):**
  - `GeoCompute/examples/` hiện chỉ có `example-45_2026-11-19_demo-two-styles` và `common/` theo chuẩn; 44 thư mục còn lại (`feuerbach_theorem`, `imo_2009_geometry`–`imo_2026_geometry`, `vmo_2009_geometry`–`vmo_2026_geometry`, `mini`, …) vẫn giữ nguyên tên cũ trên đĩa (và còn thư mục `themes/` trống 0 tệp).

### 2.3 Tài liệu (`plans/`, `manuals/`, `reviews/`, `design/`, `api/`)
- **`manuals/`:** 6 gói (`Graph`, `LinAlg`, `Prob`, `Seq`, `Set`, `Trig`) đạt 100% chuẩn `manual-NN_YYYY-MM-DD_<mo-ta>.md`. `FuncCompute` và `GeoCompute` chứa thêm tệp `.tex`/`.pdf` manual và các báo cáo kỹ thuật (`benchmark.md`, `accuracy.md`, `thresholds.md`).
- **`plans/` & `reviews/`:**
  - `GeoCompute`, `LinAlgCompute`, `ProbCompute` đạt 100% chuẩn.
  - `Seq`, `Set`, `Trig` chỉ có 3 tệp `plans/` chứa `_v3_0` / `_v3_0_0` ở cuối tên (`fastseq_v3_0`).
  - `StatCompute` là gói duy nhất dùng dấu gạch dưới `_` cho toàn bộ 26 tệp tài liệu cũ (`plan_01_...`, `manual_01_...`, `rev_01_...`, `api_01_...`, `design_01_...`).
- **`design/`:** Hầu hết các gói (`Graph`, `LinAlg`, `Prob`, `Seq`, `Set`, `Trig`, `Stat`) dùng tiền tố `design_NN_YYYYMMDD_...` (từ giai đoạn thiết kế ban đầu); `FuncCompute` dùng `design-001_2026-11-17_architecture-blueprint.md` / `design-002_2026-11-17_architecture-blueprint-v2.md`.
- **`api/`:** Tất cả 9 gói đều có `api/README.md`. Tên tệp chính chia làm 2 mẫu sạch: `<pkg>-api-reference.md` (6 gói) và `api-NNN_<mo-ta>.md` (`FuncCompute`, `LinAlgCompute`; `GeoCompute` có cả hai).

### 2.4 Kiểm thử (`tests/` và `testfiles/`)
- **`testfiles/*.lvt`:** 7/9 gói dùng `<pkg>-NNN-<mo-ta>.lvt`; `FuncCompute` và `GraphCompute` dùng `test-<mo-ta>.lvt` (29 và 30 tệp).
- **`tests/*.tex`:** Mỗi gói giữ quy ước đặt tên theo lịch sử phát triển:
  - `TrigCompute`: `T-NN-<mo-ta>.tex` (gạch ngang).
  - `SeqCompute`, `SetCompute`: `T-NN_<mo-ta>.tex` (gạch dưới).
  - `StatCompute`: `test-suite-NN-phaseN.tex` + `test_fastplots_showcase.tex`.
  - `ProbCompute`: `phaseN.tex`.
  - `GeoCompute`: `test_step_N_M.tex`.

---

## 3. Khuyến nghị xử lý tiếp theo (theo độ ưu tiên)

| Ưu tiên | Hạng mục | Tác động | Đề xuất |
|---:|---|---|---|
| **Cao** | Đồng bộ lại 44 thư mục `GeoCompute/examples/` | Dễ nhầm lẫn khi tra cứu ví dụ | Kiểm tra lại trạng thái `GeoCompute/examples/` và hoàn tất đổi tên sang `example-NN_2026-11-18_<mo-ta>/` (hoặc giữ ngoại lệ tên kỳ thi). |
| **Trung bình** | Đổi tên tệp `.tex`/`.pdf` bên trong `FuncCompute/examples/*` và `StatCompute/examples/*` | Tên tệp khớp tên thư mục | Đổi `example-00N_...` → `example-0N_...` (`Func`) và `ex_NN_...` → `example-NN_...` (`Stat`). |
| **Thấp** | Đổi tên tài liệu cũ `StatCompute` (`_` → `-`) & `design_NN_YYYYMMDD_` | Thẩm mỹ & đồng nhất 100% | Chỉ nên áp dụng cho **tài liệu tạo mới** (theo quy tắc trong [`../00_PACKAGE-STRUCTURE-RULES.md`](../design/design-000_2026-12-02_package-structure-rules.md)) để tránh làm gãy các liên kết tham chiếu lịch sử. |
