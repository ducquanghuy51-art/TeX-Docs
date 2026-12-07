# Báo cáo Đánh giá Toàn diện Cấu trúc Nội dung Các Tệp `api/` của 9 Dự án con `*Compute`

> **Mã tài liệu:** `rev-013` · **Ngày đánh giá:** `2026-12-02`  
> **Phạm vi:** Toàn bộ **27 tệp** hiện có trong thư mục `api/` của **9 dự án con** (`9` `README.md`, `9` `<pkg>-user-api.md`, `9` `<pkg>-developer-api.md`).  
> **Tiền đề:** Ở giai đoạn trước, cả 9 gói đã hội tụ xong về **bộ khung 3 tệp** và **độ phủ 100% lệnh công khai** (`qa/check_api.py`). Báo cáo này đánh giá **cấu trúc bên trong nội dung** từng tệp để làm căn cứ thống nhất một khuôn mẫu cấu trúc nội dung duy nhất.

---

## 1. Bảng Đối chiếu Cấu trúc Hiện tại của 18 Tệp Nội dung API

### 1.1 Nhóm tài liệu Người dùng (`<pkg>-user-api.md`)

| Gói | Quy mô | Metadata đầu tệp | Mục lục (`TOC`) | Số `H2` / `H3` | Số bảng | Khối MWE (`.tex`) | Mermaid | Neo (`<a id>`) | Mẫu cấu trúc `H2` hiện hành |
|---|---:|:---:|:---:|---:|---:|---:|:---:|---:|---|
| **FuncCompute** (`fastcalc`) | 1,834L (101.5 KB) | ✅ | ✅ | 9 / 33 | 30 | 134 | ❌ | 0 | `Phần 0` + `Nhóm 1..7` |
| **GeoCompute** (`fastgeo`) | 7,644L (336.4 KB) | ❌ | ✅ | 16 / 61 | 199 | 269 | ✅ | 339 | `Phần 0` + `Nhóm 1..10` + `Phụ lục A/B` + `Bổ sung` + `Coverage` |
| **GraphCompute** (`fastgraph`) | 2,390L (231.5 KB) | ❌ | ❌ | 8 / 24 | 55 | 46 | ❌ | 0 | **8 mục chuẩn** (`## 1.`..`## 8.`) |
| **LinAlgCompute** (`fastlinalg`) | 1,945L (115.1 KB) | ❌ | ✅ | 8 / 15 | 43 | 60 | ✅ | 67 | Đánh số đứt đoạn (`1..5, 7, 8` — thiếu `## 6.`) |
| **ProbCompute** (`fastprob`) | 241L (19.9 KB) | ✅ | ❌ | 8 / 15 | 9 | 2 | ❌ | 0 | **8 mục chuẩn** (`## 1.`..`## 8.`) *(tóm tắt ngắn)* |
| **SeqCompute** (`fastseq`) | 632L (59.2 KB) | ✅ | ❌ | 9 / 16 | 11 | 20 | ❌ | 0 | 8 mục chuẩn + `## Phụ lục: Alias...` |
| **SetCompute** (`fastset`) | 555L (54.1 KB) | ❌ | ❌ | 9 / 17 | 9 | 19 | ❌ | 0 | 8 mục chuẩn + `## Phụ lục: Alias...` |
| **StatCompute** (`faststats`) | 418L (40.6 KB) | ✅ | ✅ | 11 / 14 | 17 | **0** | ❌ | 2 | Theo `Module 1 (Nhóm 1..5)` + `Module 2` + mục không đánh số |
| **TrigCompute** (`fasttrig`) | 1,926L (136.3 KB) | ❌ | ✅ | 9 / 44 | 87 | 44 | ❌ | 0 | `Mục lục` + **8 mục chuẩn** (`## 1.`..`## 8.`) |

### 1.2 Nhóm tài liệu Nhà phát triển (`<pkg>-developer-api.md`)

| Gói | Quy mô | Metadata đầu tệp | Mục lục (`TOC`) | Số `H2` / `H3` | Số bảng | Khối mã | Mermaid | Neo (`<a id>`) | Mẫu cấu trúc `H2` hiện hành |
|---|---:|:---:|:---:|---:|---:|---:|:---:|---:|---|
| **FuncCompute** (`fastcalc`) | 1,257L (81.2 KB) | ❌ | ❌ | 7 / 29 | 14 | 54 | ❌ | 0 | **Lệch vai trò:** bản `api-001` cũ, chứa cả `## 7. API LaTeX2e người dùng` |
| **GeoCompute** (`fastgeo`) | 360L (39.5 KB) | ✅ | ✅ | 8 / 18 | 12 | 0 | ✅ | 7 | `Mục lục` + `1. Bản đồ` + `2..6. Tầng 1..5` + `7. Coverage` |
| **GraphCompute** (`fastgraph`) | 262L (11.0 KB) | ✅ | ❌ | 5 / 26 | 1 | 0 | ❌ | 0 | Khung 5 mục (`Bản đồ` → `Store` → `expl3` → `L5/Driver` → `l3msg/QA`) |
| **LinAlgCompute** (`fastlinalg`) | 1,655L (174.9 KB) | ❌ | ✅ | 7 / 12 | 60 | 0 | ✅ | 17 | `Mục lục` + 6 mục (`Kiến trúc`..`Chẩn đoán & độ phủ`) |
| **ProbCompute** (`fastprob`) | 371L (12.2 KB) | ✅ | ❌ | 5 / 20 | 1 | 0 | ❌ | 0 | Khung 5 mục (`Bản đồ` → `Store` → `expl3` → `L5/Driver` → `l3msg/QA`) |
| **SeqCompute** (`fastseq`) | 217L (8.8 KB) | ✅ | ❌ | 5 / 16 | 1 | 0 | ❌ | 0 | Khung 5 mục (`Bản đồ` → `Store` → `expl3` → `L5/Driver` → `l3msg/QA`) |
| **SetCompute** (`fastset`) | 249L (9.8 KB) | ✅ | ❌ | 5 / 17 | 1 | 0 | ❌ | 0 | Khung 5 mục (`Bản đồ` → `Store` → `expl3` → `L5/Driver` → `l3msg/QA`) |
| **StatCompute** (`faststats`) | 316L (12.3 KB) | ✅ | ❌ | 5 / 9 | 1 | 0 | ❌ | 0 | Khung 5 mục (`Bản đồ` → `Store` → `expl3` → `IR/fastplots` → `l3msg/QA`) |
| **TrigCompute** (`fasttrig`) | 238L (9.6 KB) | ✅ | ❌ | 5 / 19 | 1 | 0 | ❌ | 0 | Khung 5 mục (`Bản đồ` → `Store` → `expl3` → `L5/Driver` → `l3msg/QA`) |

### 1.3 Nhóm `api/README.md` (9 gói)
- **8/9 gói** (`Func`, `Geo`, `Graph`, `LinAlg`, `Prob`, `Seq`, `Set`, `Stat`) đã dùng cùng một mẫu: `H1` → 1 dòng giới thiệu → `## Danh mục Tài liệu` (bảng 3 cột).
- **1/9 gói** (`TrigCompute/api/README.md`) vẫn giữ thêm mục `## Cấu trúc Phân hệ Gói` dài bên dưới bảng.

---

## 2. Đánh giá Chi tiết Các Điểm Bất đồng nhất Nội dung

### 2.1 Đối với `<pkg>-user-api.md`

1. **Tiêu đề `H1`, khối Metadata và Mục lục (`TOC`) chưa đồng bộ:**
   - Có tới **5 mẫu `H1` khác nhau** (lẫn tiếng Anh/Việt, lẫn tên cũ `LPCompute` / `FASTCALC_USER_API_REFERENCE`).
   - **5/9 gói** (`Geo`, `Graph`, `LinAlg`, `Set`, `Trig`) chưa có khối metadata blockquote thống nhất ở đầu tệp (Phiên bản, Ngày, Số lệnh công khai, Link sang `developer-api.md`).
   - **4/9 gói** (`Graph`, `Prob`, `Seq`, `Set`) chưa có `## Mục lục` ở đầu tệp; riêng 7/9 gói chưa dùng `<a id="sec-N">` cố định nên link nhảy mục ở mục lục dễ lệch giữa các gói.
2. **Phân mảnh thành 3 họ cấu trúc `H2`:**
   - **Họ 8 mục chuẩn (`Graph`, `Prob`, `Seq`, `Set`, `Trig`):** Cấu trúc rất sạch và dễ tra cứu, nhưng `SeqCompute` và `SetCompute` có thêm `## Phụ lục: Alias...` nằm ngoài 8 mục, còn `ProbCompute` mới dừng ở mức tóm tắt ngắn (241 dòng, chỉ 2 khối MWE).
   - **Họ chuyên đề (`Func`, `Geo`, `LinAlg`):**
     - `FuncCompute` tổ chức theo `Phần 0` + `Nhóm 1..7`, thiếu mục riêng tập trung cho `l3msg` và bẫy thường gặp ở cấp `H2`.
     - `GeoCompute` phình tới **16 `H2`** (7,644 dòng, 339 neo): có `Phần 0`, `Nhóm 1..10`, `Phụ lục A`, `Phụ lục B`, `Bổ sung Đồng bộ Mã nguồn`, `Bảng Xác nhận Độ phủ` — nhiều đề mục mang tính lịch sử vá lỗi hơn là cấu trúc tra cứu thống nhất.
     - `LinAlgCompute` có **lỗi đánh số mục trong thân bài**: mục lục trỏ mục `6.` về `#teach`, nhưng trong thân bài nhảy thẳng từ `## 5. Phụ lục A` sang `## 7. Catalog 24 Mã Chẩn đoán` (khuyết hoàn toàn heading `## 6.`), và Mục 3/4/5 bị đảo thứ tự so với khung 8 mục (`4. Kịch bản` trước `5. Họ khóa`).
   - **Họ Module (`StatCompute`):** Vẫn tổ chức theo mã nguồn nội bộ (`Module 1 Nhóm 1..5`, `Module 2`), đánh số bị đứt đoạn (hai mục `Tầng Đồ họa` và `Bẫy Thường gặp` không có số mục), và **không có ví dụ MWE LaTeX nào (`0` khối `.tex`)**.
3. **Độ sâu đặc tả từng lệnh không đồng đều:**
   - Nhóm `Graph`, `Trig`, `Func`, `Geo`, `LinAlg` có đặc tả chữ ký + bảng khóa + MWE từng lệnh; nhóm `Seq`, `Set` có MWE theo nhóm; nhóm `Prob` (2 MWE) và `Stat` (0 MWE) thiếu ví dụ sử dụng thực tế ở `user-api`.

### 2.2 Đối với `<pkg>-developer-api.md`

1. **Lệch vai trò nghiêm trọng tại `FuncCompute`:**
   - `fastcalc-developer-api.md` thực chất là bản `api-001` cũ (1,257 dòng), thiếu khối metadata & mục lục, thiếu sơ đồ kiến trúc `store` / vòng đời payload / hợp đồng driver, và vẫn chứa `## 7. API LaTeX2e dành cho người dùng` (nội dung đã thuộc `fastcalc-user-api.md`).
2. **Hai trường phái quá chênh lệch về cấu trúc & độ sâu:**
   - **6 gói mới tạo (`Graph`, `Prob`, `Seq`, `Set`, `Stat`, `Trig`):** Theo đúng 5 mục logic, số liệu trích xuất chính xác từ mã nguồn, nhưng **thiếu `## Mục lục`**, **thiếu sơ đồ Mermaid kiến trúc/DAG**, và **thiếu mục `Bảng Xác nhận Độ phủ (Coverage)`** tách riêng như `GeoCompute` và `LinAlgCompute`.
   - **`GeoCompute` (8 `H2`) vs `LinAlgCompute` (7 `H2`):** Rất sâu về giải thuật và bảng `expl3` (60 bảng ở `LinAlg`), nhưng mỗi gói đặt tên `H2` một kiểu (`Tầng 1..5` vs `Mô hình và vòng đời` / `Giải thuật và chữ ký thực`).

---

## 3. Đề xuất Bộ Khuôn Cấu trúc Nội dung API Thống nhất (Canonical Content Blueprint)

Để **cả 9 gói** có cùng một cấu trúc đọc/tra cứu giống hệt nhau từ dòng đầu đến dòng cuối (chỉ khác nội dung đặc thù của từng miền toán học), đề xuất áp dụng **3 khuôn chuẩn cố định**:

### 3.1 Khuôn chuẩn `<pkg>-user-api.md` (Đúng 8 mục `H2` + Metadata + Mục lục)

```markdown
# `<pkg>` (`<PkgName>`) — Tài liệu API Người dùng (`User API`)

> **Gói:** `<pkg>` (`<PkgName>`) · **Phiên bản:** `<vX.Y.Z>` · **Cập nhật:** `<YYYY-MM-DD>`  
> **Phạm vi:** `<N>` lệnh công khai (`src/` + `drivers/`) · **Tài liệu phát triển:** [<pkg>-developer-api.md](./<pkg>-developer-api.md)

## Mục lục

1. [Tổng quan, Cài đặt & Cách nạp gói](#sec-1-overview)
2. [Bảng Tra cứu Nhanh (Master Quick-Reference Index)](#sec-2-index)
3. [Quy ước Cú pháp & Hệ thống Khóa `l3keys`](#sec-3-syntax-keys)
4. [Đặc tả Chi tiết Theo Nhóm Lệnh & Ví dụ (MWE)](#sec-4-commands)
5. [Hợp đồng Truy xuất Dữ liệu (`Val` · `Print` · `Get`)](#sec-5-access)
6. [Tầng Trình bày, Khảo thí & Đồ họa (`drivers/`)](#sec-6-drivers)
7. [Danh mục Mã Chẩn đoán (`l3msg`)](#sec-7-diagnostics)
8. [Bẫy Thường gặp, Giới hạn & Tương thích](#sec-8-pitfalls)
```

**Quy định chuẩn bên trong từng mục của `*-user-api.md`:**
- **Mục 2:** Liệt kê **100%** lệnh công khai + alias (như `\SeqFin*`, `\SetLogic*`, `\StatPlot*`) trong bảng tra nhanh; **không** tách thêm `## Phụ lục` ngoài 8 mục.
- **Mục 4:** Chia nhóm chức năng bằng **`### 4.1`, `### 4.2`, ...** (kể cả `GeoCompute` với 10 nhóm hình học hay `StatCompute` với Module 1/2 — tuyệt đối không nâng các nhóm chuyên đề lên `##` làm phá vỡ 8 mục chuẩn). Mỗi nhóm tối thiểu có **1 MWE hoàn chỉnh biên dịch được**.
- **Mục 6:** Tách rõ lệnh bảng/lời giải sư phạm (`*-table-driver`), lệnh khảo thí (`*-exam`), và lệnh đồ họa/theme (`*-tikz-driver` / `fastgeo-draw` / `fastplots`).
- **Mục 8:** Gộp mọi quy ước dễ nhầm lẫn, giới hạn số học/engine và bảng xác nhận độ phủ người dùng vào đây.

### 3.2 Khuôn chuẩn `<pkg>-developer-api.md` (Đúng 6 mục `H2` + Metadata + Mục lục)

```markdown
# `<pkg>` (`<PkgName>`) — Tài liệu API Nhà phát triển (`Developer API` · `expl3`)

> **Gói:** `<pkg>` (`<PkgName>`) · **Phiên bản:** `<vX.Y.Z>` · **Cập nhật:** `<YYYY-MM-DD>`  
> **Kiến trúc:** `src/` (<M> tệp) + `drivers/` (<D> tệp) · **Tài liệu người dùng:** [<pkg>-user-api.md](./<pkg>-user-api.md)

## Mục lục

1. [Bản đồ Mã nguồn & DAG Nạp phẳng (`src/` + `drivers/`)](#dev-1-architecture)
2. [Kiến trúc Lưu trữ, Giao dịch & Vòng đời Đối tượng (`store`)](#dev-2-store-lifecycle)
3. [Giao diện Lập trình `expl3` & Hệ thống Khóa Nội bộ](#dev-3-expl3-api)
4. [Hợp đồng Truy xuất L5 & Giao tiếp Driver (`Backend ↔ Drivers`)](#dev-4-contracts)
5. [Hệ thống Chẩn đoán (`l3msg`), Tương thích & Mở rộng](#dev-5-diagnostics)
6. [Bảng Xác nhận Độ phủ & Quy trình Kiểm chứng (`QA`)](#dev-6-coverage)
```

**Quy định chuẩn cho `*-developer-api.md`:**
- **CẤM** chứa phần hướng dẫn LaTeX2e người dùng cuối (như `## 7.` hiện tại ở `FuncCompute`).
- **Mục 1** có bảng phân rã toàn bộ tệp `src/` + `drivers/` và sơ đồ Mermaid luồng phụ thuộc/dữ liệu.
- **Mục 2** ghi rõ tên biến toàn cục (`\g__<pkg>_...`), cơ chế `scratch` / `Fail-Before-Commit` / `lazy cache`.
- **Mục 3** liệt kê hàm programmatic `\<pkg>_...` thực tế theo từng mô-đun (`src/*.sty` / `.code.tex`).
- **Mục 6** có bảng đối chiếu độ phủ lệnh công khai, hàm `expl3`, khóa `l3keys`, mã `l3msg` và bộ lệnh QA (`qa/check_api.py`, `qa/lint_dag.py`, `gate/check.py`, `l3build check`).

### 3.3 Khuôn chuẩn `api/README.md` (9/9 gói)
- Giữ gọn đúng **2 phần**: `H1` + 1 câu mô tả gói → `## Danh mục Tài liệu` (bảng 3 cột trỏ vào `<pkg>-user-api.md` và `<pkg>-developer-api.md`). Nếu cần liệt kê danh sách mô-đun, chỉ giữ bảng tóm tắt ngắn hoặc chuyển sang Mục 1 của `<pkg>-developer-api.md` (như ở `TrigCompute/api/README.md`).

---

## 4. Lộ trình Triển khai Đề xuất (3 Đợt)

| Đợt | Phạm vi gói | Công việc cụ thể | Rủi ro |
|---|---|---|---|
| **Đợt C1 — Đồng bộ khuôn `H1`/Metadata/TOC & sửa khuyết `H2`** | `Graph`, `Prob`, `Seq`, `Set`, `Trig`, `LinAlg`, `TrigCompute/api/README.md` | Chuẩn hóa `H1`, thêm Metadata + `## Mục lục` neo chuẩn `#sec-1..8`; gộp `Phụ lục Alias` của `Seq`/`Set` vào Mục 2; sửa khuyết `## 6.` và sắp lại thứ tự `LinAlg`; bổ sung MWE cho `ProbCompute`; tinh gọn `TrigCompute/api/README.md`. | Thấp |
| **Đợt C2 — Tái cấu trúc nội dung `StatCompute` & `FuncCompute`** | `StatCompute`, `FuncCompute` | Chuyển `StatCompute/faststats-user-api.md` từ cấu trúc `Module 1/2` sang đúng **8 mục chuẩn** + bổ sung MWE; tách bỏ phần User khỏi `FuncCompute/fastcalc-developer-api.md`, viết lại `fastcalc-developer-api.md` theo **6 mục Dev chuẩn** và quy hoạch `fastcalc-user-api.md` vào đúng **8 mục chuẩn**. | Trung bình |
| **Đợt C3 — Hội tụ `GeoCompute` & nâng cấp 6 `developer-api.md` + QA cấu trúc** | `GeoCompute`, 6 gói `developer-api.md`, `qa/check_api.py` | Quy 16 `H2` của `GeoCompute/fastgeo-user-api.md` về đúng **8 mục `H2`** (giữ nguyên toàn bộ bảng/MWE ở cấp `H3`–`H4`, gộp mục bổ sung vào Mục 4/6/8); nâng cấp `developer-api.md` của cả 9 gói về đúng **6 mục `H2`** (kèm Mermaid + bảng Coverage); mở rộng `qa/check_api.py` kiểm tra tự động sự khớp **8 `H2` (`user-api`) & 6 `H2` (`developer-api`)**. | Trung bình *(cần bảo toàn neo nội bộ cho `GeoCompute/manuals/man-*`)* |
