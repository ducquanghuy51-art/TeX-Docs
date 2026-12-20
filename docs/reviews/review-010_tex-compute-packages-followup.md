# Review 010: Cấu trúc và mức đồng bộ của `TeX-Compute Packages`

> Ngày: 2026-12-19. Phạm vi: 9 gói `*Compute` (không đánh giá `TeXAtlas`), tại commit `3ce774b`.
> Tiếp nối [review-002](review-002_tex-compute-packages.md), đánh giá lại sau các đợt sửa `dc0c265`, `fdc3f25`, `c60413a`, `1a1b930`, `21e4aff`, `3ce774b`.
> Phương pháp: đọc mã, đếm theo mẫu (dùng để so sánh tương đối), chạy gate, lint, `l3build check` và test cài sạch trên TeX Live 2026.
> Không chạy `qa/qa.py`, các test `tests/*.tex` hay test hiển thị.

## 0. Kết luận

| Mặt | Mức đồng bộ | Nhận định |
| :--- | :--- | :--- |
| Cấu trúc thư mục gói | **Cao** | 9/9 gói cùng 11 thư mục và 6 tệp gốc |
| Tổ chức `src/` | **Thấp** | Vẫn 4 kiểu đặt tên và nạp module |
| Cú pháp, ngôn ngữ, TeX engine | **Cao** | expl3, API nền giống nhau, 3 engine |
| Engine tính toán | **Thấp** | Mỗi gói tự viết số lớn, phân số, làm tròn |
| Quy tắc viết so với thực tế | **Thấp** | `.agents/rules/` còn yêu cầu các thư mục đã gỡ |

### Đã khắc phục so với review-002

| Vấn đề ở review-002 | Hiện trạng |
| :--- | :--- |
| `drivers/` không được cài và đồng bộ | Đã sửa; có `scripts/test-clean-install.mjs` |
| `ProbCompute` tìm Lua theo đường dẫn `src/` | Đã sửa, dùng `kpse.find_file` |
| `ProbCompute` dùng tiền tố `\__fp_` của `l3fp` | Đã đổi; không còn `__fp_` trong `src/` |
| Mặc định `table` không thống nhất | Bật ở 8 gói; `FuncCompute` tắt có chủ đích |
| Định dạng ngày lẫn `/` và `-` | Đã dùng ISO trong khai báo gói `src/` |
| Khóa `snake_case` không có dạng `kebab-case` | Đã có dạng `kebab-case`, khóa cũ là alias; gate kiểm tra |
| `check_api`, `lint_dag`, gate mỗi gói một bản | Gom về `tools/`, cấu hình ở `<Pkg>/qa/config.py` |

### Việc còn lại đáng làm nhất

| # | Mức | Vấn đề |
| :--- | :--- | :--- |
| 1 | **Cao** | `.agents/rules/` yêu cầu `api/`, `manuals/`, `examples/` trong khi `AGENTS.md` cấm tạo lại |
| 2 | Trung bình | `LinAlgCompute` dùng hai tiền tố lệnh `\LP*` và `\LinAlgDraw*` |
| 3 | Trung bình | Cùng một ý "số chữ số" có ba tên khóa: `precision`, `decimals`, `digits` |
| 4 | Thấp | Số lớn và phân số cài đặt lặp ở nhiều gói |

## 1. Cấu trúc thư mục các gói

### 1.1 Điểm đồng bộ

Cả 9 gói đều có:

- 6 tệp gốc: `.gitignore`, `AGENTS.md`, `CHANGELOG.md`, `LICENSE`, `README.md`, `build.lua`.
- 11 thư mục được Git theo dõi: `design/ drivers/ gate/ plans/ qa/ reviews/ scripts/ src/ support/ testfiles/ tests/` (thêm `build/` không theo dõi).
- `LICENSE` và `gate/check.py` giống nhau từng byte.
- Gate đạt 9/9; `lint_dag.py` đạt 8/8 (`GeoCompute` không có).

### 1.2 Điểm lệch

| Nội dung | Hiện trạng |
| :--- | :--- |
| `.gitignore` | 3 biến thể: `FuncCompute`, `GeoCompute`, 7 gói còn lại |
| `qa/` | Func, Graph có 3 tệp; Geo có 522 tệp; Seq, Set, Trig còn các `run_phase*.py`; LinAlg để cả tệp MWE `.tex` |
| `qa/qa.py` | 6 gói dùng cùng một bản gọi `tools/`; Geo, LinAlg, Prob có bộ riêng |
| `gate/` | Func, Graph có `L0.ok`–`L6.ok`; 7 gói chỉ có `check.py`, `check.sh`, `README.md` |
| `scripts/` | Geo, Func, Graph có script; 6 gói chỉ có `README.md` |
| `support/` | Func, Graph, Geo có tệp hỗ trợ; 6 gói chỉ có `README.md` |
| Lint chạy trong `l3build check` | Chỉ Func (`lint-src`) và Graph (`lint-src`, `lint-drivers`) |
| `design/ plans/ reviews/` | Vẫn ở cấp 1, chưa chuyển vào `docs/` (giai đoạn chuyển tiếp đã ghi trong `AGENTS.md`) |

### 1.3 Kiểm thử

| Gói | `.lvt` | `.tlg` | Test hợp đồng 900/901 | `tests/` |
| :--- | ---: | ---: | :---: | :--- |
| Func | 32 | 33 (1 bản riêng cho LuaTeX) | Đủ | `smoke`, `demo-*`, `bench/` |
| Geo | 25 | 25 | Đủ | Nhiều nhóm con (182 tệp) |
| Graph | 33 | 33 | Đủ | Chỉ `smoke.tex` |
| LinAlg | 9 | 9 | Đủ | Chỉ `smoke.tex` |
| Prob | 10 | 10 | Đủ | `phaseN`, `*-theme`, `visual/` |
| Seq | 10 | 10 | Đủ | `T-NN-*` |
| Set | 10 | 10 | Đủ | `T-NN-*` |
| Stat | 12 | 12 | Đủ | `smoke`, `test-suite-*`, `bench/` |
| Trig | 10 | 10 | Đủ | `T-NN-*` |

`tests/` còn PDF được theo dõi trong Git ở Func, Geo, Stat, Trig (15 tệp). Chưa đo tiêu chí độ phủ ≥ 85% lệnh công khai.

### 1.4 Tài liệu không còn khớp sau khi gỡ `api/`, `manuals/`, `examples/`

| Tệp | Nội dung lỗi thời |
| :--- | :--- |
| `.agents/rules/api-syntax-and-theme-standards.md` | Mục 1 yêu cầu 3 tệp trong `api/` |
| `.agents/rules/compute-package-standards.md` | Cấu trúc chuẩn còn `examples/`, `api/`, `manuals/` |
| `.agents/rules/example-standards.md` | Toàn bộ tệp nói về `<Pkg>/examples/` |
| `.agents/rules/texatlas-and-compute-sync-standards.md` | Yêu cầu gate kiểm tra đủ 3 tệp `api/` |
| `GeoCompute/README.md` | Dẫn tới `examples/`, sổ tay |

Các quy tắc này được tác nhân AI đọc làm chỉ dẫn, nên có nguy cơ tạo lại đúng những thư mục đã gỡ. Ngoài ra `project-hierarchy-and-docs.md` vẫn ghi mỗi gói là một Git submodule, trong khi `AGENTS.md` ghi ngược lại.

## 2. Cấu trúc thư mục `src/`

| Gói | Tệp | Dòng | Tiền tố tệp | Đuôi module | Cách nạp |
| :--- | ---: | ---: | :--- | :--- | :--- |
| Func | 29 | 14.657 | `fastcalc-` | `.sty` | `\RequirePackage` |
| Geo | 20 | 47.450 (gồm bản ghép) | `fastgeo-` | `.code.tex` | Ghép sẵn thành `fastgeo.sty` |
| Graph | 23 | 16.828 | `fastgraph-` | `.sty` | `\RequirePackage` |
| LinAlg | 12 | 2.540 | **`lpcompute-`** | `.code.tex` | `\file_input:n` |
| Prob | 19 | 3.691 | `fastprob-` | `.code.tex` | `\file_input:n` |
| Seq | 13 | 7.136 | `fastseq-` | `.sty` | `\RequirePackage` |
| Set | 14 | 7.887 | `fastset-` | `.sty` | `\RequirePackage` |
| Stat | 11 | 9.925 | `faststats-` | `.code.tex` | `\file_input:n` |
| Trig | 16 | 6.846 | `fasttrig-` | `.sty` | `\RequirePackage` |

**Phần đồng bộ:** tên tệp chữ thường nối bằng `-`; một điểm vào `<pkg>.sty`; phần lớn gói chia lớp `kernel → parser → store → access → nghiệp vụ`; `build.lua` đều lấy `src/`.

**Phần lệch:**

- **4 kiểu module:** (a) nhiều `.sty` nạp bằng `\RequirePackage` (Func, Graph, Seq, Set, Trig); (b) `.code.tex` nạp bằng `\file_input:n` (LinAlg, Prob, Stat); (c) ghép một tệp (Geo); (d) vỏ bọc hai lớp `fastlinalg.sty` → `lpcompute.sty` (LinAlg).
- **Cách chia miền:** Func dùng `analysis-*`, `exporter-batch2/3`; Graph dùng `algo-*`; Stat dùng `m1-*`, `m2-*`; LinAlg dùng `solver-*`. Tên theo đợt phát triển (`batch`, `m1`, `m2`) không cho biết nội dung.
- **Tệp quá lớn:** `fastgeo-extra.code.tex` (3.027 dòng), `fastgeo-point` (2.473), `fastgeo-solve` (2.289), `fasttrig-kernel.sty` (1.705), `fastseq-kernel.sty` (1.710).
- **Trình bày trong lõi:** `GeoCompute` để `fastgeo-draw.code.tex` trong `src/`, trong khi quy tắc yêu cầu mã vẽ nằm ở `drivers/`.
- **Tệp sinh tự động:** `fastgeo.sty` (23.716 dòng) được theo dõi trong Git cùng 17 phần nguồn. So dòng mã (bỏ chú thích) thì 16/17 phần có mặt đầy đủ; `core` lệch 3 dòng, nhiều khả năng do thay token phiên bản.

## 3. Cú pháp, ngôn ngữ, engine tính toán

### 3.1 Ngôn ngữ và cú pháp

| Tiêu chí | Hiện trạng | Đồng bộ |
| :--- | :--- | :---: |
| Ngôn ngữ | LaTeX3/expl3; không có `\def`; chỉ Trig có 2 `\newcommand` | Cao |
| Khai báo lệnh | `\NewDocumentCommand` / `\NewExpandableDocumentCommand` | Cao |
| Lệnh nền (16 lệnh, gồm 3 lệnh theme) | 9/9 gói có đủ | Cao |
| Tùy chọn gói `draw`, `nodraw`, `table` | 9/9 gói | Cao |
| `on-error` | 9/9 gói, cùng 3 giá trị | Cao |
| Tiền tố lệnh | Đúng ở 8 gói; LinAlg dùng cả `\LP*` và `\LinAlgDraw*`, `\LinAlgExportCoords`, `\LinAlgTestPoint` | Trung bình |
| Khóa `locale` | 8 gói có; Geo chưa thấy | Trung bình |
| Giá trị `locale` | LinAlg, Prob, Graph giới hạn `vi/en`; Seq, Set, Stat, Trig, Func nhận chuỗi tự do | Trung bình |
| Khóa `backend` | Func `l3fp/lua`; Seq, Set, Trig `exact/fp`; Stat `l3fp/exact`; Geo, Graph, LinAlg, Prob không có | **Thấp** |
| Khóa làm tròn | `precision` (Geo, Stat); `decimals` (Prob, Seq, Trig); `digits` (Func) | **Thấp** |
| Số lệnh công khai mở rộng được | Stat 83, Geo 20; 7 gói còn lại 3 | Trung bình |

Khác biệt đáng chú ý nhất là `backend`: cùng tên khóa nhưng ở Func chọn **công cụ chạy** (l3fp hay Lua), ở các gói khác chọn **kiểu số học** (chính xác hay dấu phẩy động).

### 3.2 Phiên bản

| Gói | Phiên bản | Ngày |
| :--- | :--- | :--- |
| Func | 0.1.0 | 2026-11-17 |
| Geo | 2.4.0 | 2026-11-12 |
| Graph | 2.0.0 | 2026-11-20, có 1 module 2026-11-22 |
| LinAlg | 3.0.0-alpha.4 | 2026-11-20, vỏ `fastlinalg` ghi 2026-11-28 |
| Prob | 2.0.0 | 2026-11-20 |
| Seq | 3.0.0 | 2026-11-22 |
| Set | 3.0.0 | 2026-11-22 |
| Stat | 1.0.0-phase2 | 2026-11-28 |
| Trig | 3.0.0 | 2026-11-23 |

Phiên bản độc lập theo gói là chấp nhận được. Điểm cần chú ý: `CHANGELOG.md` của cả 9 gói mở đầu bằng `[Unreleased]` và đã có nhiều thay đổi sau ngày khai báo, nhưng phiên bản và ngày chưa tăng. Chỉ Geo có một nguồn phiên bản (`src/VERSION`).

### 3.3 Engine tính toán

| Gói | Mô hình chính | Số lớn / phân số | Lua |
| :--- | :--- | :--- | :--- |
| Func | `l3fp` + đại số ký hiệu | `\__fastcalc_rat_*` | Tùy chọn `backend=lua`, thay `l3fp` bằng `math` của Lua |
| Geo | `l3fp` | Không có kernel riêng; dựng căn thức khi định dạng | Không |
| Graph | `l3int` + thuật toán đồ thị | `bigint` và `rat` riêng | Không |
| LinAlg | Phân số chính xác | `kernel-bigint`, `kernel-rat` riêng | Không |
| Prob | Phân số chính xác | `kernel-bigint`, `kernel-rat` riêng | Tự dùng trên LuaTeX cho số lớn |
| Seq | `l3int`, `l3fp`, phân số, căn bậc hai | Trong `fastseq-kernel` | Không |
| Set | `l3int`, phân số | Trong `fastset-kernel` | Không |
| Stat | `l3fp`, có `backend=exact` | Không thấy kernel `bigint`/`rat` riêng | Không |
| Trig | `l3fp`, bội của π, căn thức | Kiểu `ratpi`, radical riêng | Không |

- **TeX engine:** 9/9 `build.lua` khai báo `pdftex`, `xetex`, `luatex`, chuẩn là `pdftex`.
- **Phụ thuộc:** các gói `*Compute` không nạp lẫn nhau; không dùng `xint` hay `bigintcalc`.
- **Tính nhất quán số học:** cùng một phép tính có thể cho chữ số cuối khác nhau giữa các gói (phân số chính xác, `l3fp` 16 chữ số, double của Lua). Chưa có bộ test đối chiếu chéo, nên đây là suy luận từ mô hình tính, chưa đo.

## 4. Kết quả kiểm chứng

| Kiểm tra | Kết quả |
| :--- | :--- |
| `gate/check.py` | Đạt 9/9 |
| `qa/lint_dag.py` | Đạt 8/8 (Geo không có) |
| `l3build check` | @@L3BUILD@@ |
| `scripts/test-clean-install.mjs` | @@CLEAN@@ |

### Tiến độ P3 (2026-12-19)

| Việc | Hiện trạng |
| :--- | :--- |
| Thiết kế lõi số dùng chung | Có đề xuất `design-018`, chưa triển khai |
| Test đối chiếu | `tools/numcheck.py`: Graph, LinAlg, Prob, Seq, Set đạt 9/9; Func, Trig đạt 5/9 (giới hạn 32 bit) |
| Kiểu module `src/` | `GraphCompute` đã chuyển sang `.code.tex` + `\file_input:n`; Func, Seq, Set, Trig chưa chuyển |
| Tên `batch`/`m1`/`m2` | Chưa đổi |

Kiểm chứng `GraphCompute`: `l3build check` đạt 32/33 trong lượt đầy đủ; test còn lại (`test-parser-dual-entry`) đạt sau khi đổi lệnh giả sang `\RenewDocumentCommand`, chạy riêng trên 3 engine. Gate, lint và test cài sạch đạt.

## 5. Đề xuất theo thứ tự ưu tiên

| Ưu tiên | Việc | Tiêu chí hoàn thành |
| :--- | :--- | :--- |
| P0 | Cập nhật `.agents/rules/`, `docs/README.md`, `GeoCompute/README.md` theo việc đã gỡ `api/`, `manuals/`, `examples/` và việc không còn submodule | Không còn quy tắc yêu cầu thư mục đã gỡ |
| P1 | Đưa `\LinAlgDraw*` về `\LPDraw*`, giữ alias cũ (hoặc ghi `LinAlg` thành ngoại lệ trong quy tắc) | Một tiền tố cho mỗi gói |
| P1 | Thống nhất khóa làm tròn (đề xuất `decimals`), giữ alias `precision`, `digits` | `check_conventions.py` kiểm tra được |
| P1 | Tách ý nghĩa `backend`: giữ `exact/fp` cho số học, chuyển lựa chọn Lua sang khóa khác | Cùng khóa, cùng nghĩa ở mọi gói |
| P2 | Thống nhất giá trị `locale`, thêm cho Geo | 9/9 gói cùng tập giá trị |
| P2 | Dọn PDF trong `tests/`, script `run_phase*.py`, gom `.gitignore` | Cây thư mục giống nhau |
| P2 | Tăng phiên bản và chốt `CHANGELOG` khi phát hành | Ngày gói khớp bản phát hành |
| P3 | Thiết kế lõi số dùng chung (`bigint`, `rat`, căn thức), kèm test đối chiếu | Có bản thiết kế trước khi thay |
| P3 | Thống nhất kiểu module `src/` (`.code.tex` + `\file_input:n`), đổi tên `batch`/`m1`/`m2` theo nội dung | Áp dụng dần khi nâng phiên bản |
