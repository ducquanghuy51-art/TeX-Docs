# Review 002: Cấu trúc và mức đồng bộ của `TeX-Compute Packages`

> Ngày: 2026-12-19. Phạm vi: 9 gói `*Compute` trong `TeX Packages/TeX-Compute Packages/` (không gồm `TeXAtlas`).
> Phương pháp: **phân tích tĩnh** (liệt kê tệp, đọc mã, đếm theo mẫu). Máy khảo sát không có TeX Live, `l3build` hay Python nên **chưa biên dịch, chưa chạy test hay gate**.
> Số đếm lấy bằng biểu thức chính quy, dùng để so sánh tương đối.

## 0. Tóm tắt

| Mặt | Mức đồng bộ | Nhận định |
| :--- | :--- | :--- |
| Thư mục gói | Cao | 9/9 gói cùng 14 thư mục và các tệp gốc |
| API chung | Cao | 9/9 gói có đủ 16 lệnh nền và 3 lệnh theme |
| Ngôn ngữ, tùy chọn gói | Khá cao | Đều là expl3, đều có `draw`/`nodraw`/`table`/`all` |
| Tổ chức `src/` | Thấp | 4 kiểu đặt tên và nạp module |
| Engine số | Thấp | Mỗi gói tự viết số lớn, phân số riêng |
| Phiên bản, công cụ QA | Trung bình | Nhiều định dạng ngày, `qa.py` và `check_api.py` mỗi gói một bản |

### Vấn đề cần xử lý trước

| # | Mức | Vấn đề |
| :--- | :--- | :--- |
| 1 | **Cao** | `src/` nạp tệp nằm trong `drivers/`, nhưng `build.lua` và `scripts/sync-packages.mjs` không cài hay đồng bộ `drivers/` |
| 2 | **Cao** | `ProbCompute` tìm Lua tại đường dẫn `src/fastprob-bigint.lua`; sau khi cài, nhánh tăng tốc bị tắt mà không báo |
| 3 | Trung bình | `ProbCompute` đặt hàm trong không gian tên `\__fp_...` của `l3fp` |
| 4 | Trung bình | Số lớn và phân số được cài đặt lặp ở nhiều gói |

## 1. Cấu trúc thư mục các gói

### 1.1 Điểm đồng bộ

Cả 9 gói đều có:

- Tệp gốc: `AGENTS.md`, `CHANGELOG.md`, `LICENSE`, `README.md`, `build.lua`.
- Thư mục: `api/ design/ drivers/ examples/ gate/ manuals/ plans/ qa/ reviews/ scripts/ src/ support/ testfiles/ tests/`.
- `api/` đủ 3 tệp (`README.md`, `*-user-api.md`, `*-developer-api.md`).
- `LICENSE`, `gate/check.py`, `gate/check.sh` giống nhau từng byte.

### 1.2 Điểm lệch

| Nội dung | Hiện trạng |
| :--- | :--- |
| `docs/` trong gói | Quy tắc yêu cầu `docs/{design,plans,reviews}`; cả 9 gói vẫn để ở cấp 1 (`AGENTS.md` đã ghi là giai đoạn chuyển tiếp) |
| Submodule | `AGENTS.md` ghi 9 gói là Git submodule; hiện không có submodule nào |
| `.gitignore` | 3 biến thể (`FuncCompute`, `GeoCompute`, 7 gói còn lại) |
| `qa/check_api.py`, `qa/qa.py` | 9 gói là 9 bản khác nhau |
| `qa/lint_dag.py` | Khác nhau giữa các gói; `GeoCompute` không có |
| `scripts/` | `GeoCompute` 25 tệp; `FuncCompute` 5; `GraphCompute` 4; 6 gói còn lại chỉ có `README.md` |
| Lint mã nguồn khi `l3build check` | Chỉ `FuncCompute`, `GraphCompute` |
| Ví dụ `examples/example-*` | Có ở Func, Geo, Graph, LinAlg; **chưa có** ở Prob, Seq, Set, Stat, Trig |
| Dấu gate `L0`–`L6.ok` | Chỉ có ở Func, Graph |

### 1.3 Kiểm thử

| Gói | `.lvt` | `.tlg` | Test hợp đồng 900/901 | `manuals/` (số mục) |
| :--- | ---: | ---: | :---: | ---: |
| Func | 32 | 33 | Có | 11 |
| Geo | 25 | 25 | Có | 25 |
| Graph | 33 | 33 | Có | 9 |
| LinAlg | 9 | 9 | Có | 1 |
| Prob | 10 | 10 | Có | 1 |
| Seq | 10 | 10 | Có | 9 |
| Set | 10 | 10 | Có | 9 |
| Stat | 12 | 12 | Có | 14 |
| Trig | 10 | 10 | Có | 9 |

`tests/` mỗi gói một kiểu (`smoke.tex`, `T-NN-*.tex`, `phaseN.tex`, `test-suite-*`) và có lẫn PDF. Chưa đo được tiêu chí độ phủ ≥ 85%.

**Đánh giá:** khung thư mục đồng bộ tốt; công cụ, ví dụ và độ sâu kiểm thử chưa đồng đều.

## 2. Cấu trúc thư mục `src/`

### 2.1 Hiện trạng

| Gói | Tệp | Tiền tố tệp | Đuôi module | Cách nạp | Ghi chú |
| :--- | ---: | :--- | :--- | :--- | :--- |
| Func | 29 | `fastcalc-` | `.sty` | `\RequirePackage` | 12 tệp `analysis-*`, 1 `.lua` |
| Geo | 20 | `fastgeo-` | `.code.tex` | Ghép sẵn thành `fastgeo.sty` | Có `PARTS`, `VERSION`; tệp ghép 23.715 dòng |
| Graph | 23 | `fastgraph-` | `.sty` | `\RequirePackage` | 9 tệp `algo-*` |
| LinAlg | 12 | **`lpcompute-`** | `.code.tex` | `\file_input:n` | `fastlinalg.sty` chỉ là vỏ gọi `lpcompute.sty` |
| Prob | 19 | `fastprob-` | `.code.tex` | `\file_input:n` | 1 `.lua` |
| Seq | 13 | `fastseq-` | `.sty` | `\RequirePackage` + `\IfFileExists` | |
| Set | 14 | `fastset-` | `.sty` | `\RequirePackage` + `\file_if_exist:nT` | |
| Stat | 11 | `faststats-` | `.code.tex` | `\file_input:n` | Chia theo `m1`/`m2` |
| Trig | 16 | `fasttrig-` | `.sty` | `\RequirePackage` | |

Phần chung: phần lớn gói chia lớp `kernel` → `parser` → `store` → `access` → module nghiệp vụ. `Func`, `Geo`, `Stat` dùng cách chia riêng một phần.

### 2.2 Lỗi phụ thuộc `src/` → `drivers/`

`build.lua` chỉ khai báo `sourcefiledir = "src"`. `sync-packages.mjs` chỉ chép `build/unpacked/` hoặc `src/`. Các tệp trong `drivers/` chỉ được chép khi chạy test (`checkinit_hook`).

| Gói | Tệp ở `drivers/` được `src/` nạp | Hệ quả dự kiến sau cài/đồng bộ |
| :--- | :--- | :--- |
| LinAlg | `lpcompute-pedagogy` (luôn nạp) | Không nạp được gói |
| Prob | `fastprob-exam`, `-table-driver` (luôn nạp) | Không nạp được gói |
| Graph, Trig | `*-table-driver`, `*-exam` (`table` bật mặc định) | Không nạp được gói với tùy chọn mặc định |
| Seq, Set | như trên, có kiểm tra tồn tại | Nạp được nhưng **âm thầm thiếu** lệnh bảng và lời giải |
| Func, Geo | driver theo tùy chọn | Lỗi khi dùng `draw`/`table`/`all` |
| Stat | `fastplots` khi `draw` | Lỗi khi dùng `draw` |

Đây là suy luận từ mã, **cần xác nhận bằng biên dịch**: `l3build install` vào cây tạm, hoặc sync rồi biên dịch `\usepackage{...}` cho từng gói. `l3build check` không phát hiện được vì đã chép driver vào thư mục test.

### 2.3 Điểm lệch khác

- `LinAlg`: tên gói (`fastlinalg`) khác tiền tố mã (`lpcompute`).
- `Geo`: quy tắc cấm mã trình bày trong `src/`, nhưng có `fastgeo-draw.code.tex` và phần vẽ trong `fastgeo-extra.code.tex`.
- `Geo`: tệp ghép `fastgeo.sty` chứa đủ 17 phần trong `PARTS` (so nội dung sau khi thay token phiên bản).

**Đánh giá:** đây là mặt lệch nhiều nhất và đang gây rủi ro phát hành.

## 3. Cú pháp, ngôn ngữ, engine tính toán

### 3.1 Ngôn ngữ và cú pháp

| Tiêu chí | Hiện trạng | Đồng bộ |
| :--- | :--- | :---: |
| Ngôn ngữ chính | LaTeX3/expl3; hầu như không dùng `\def`, `\newcommand` (chỉ Trig có 2 `\newcommand`) | Cao |
| Lệnh công khai | `\NewDocumentCommand` / `\NewExpandableDocumentCommand` | Cao |
| Argspec `g` (bị cấm) | Không phát hiện | Cao |
| Tiền tố lệnh | `\Calc \Geo \Graph \LP \Prob \Seq/\Fin \Set/\Logic \Stat \Trig` | Cao |
| Lệnh nền | `Version, VersionDate, RequireVersion, Setup, SetupPush/Pop, ScopeBegin/End, ClearWorkspace, Val, ValStrict, Get, Print` + 3 lệnh theme | Cao |
| Tùy chọn gói | `draw, nodraw, table, all` | Cao |
| Mặc định `table` | Bật: Graph, Prob, Seq, Set, Trig. Tắt: Func, Geo, LinAlg, Stat | **Thấp** |
| Khóa `kebab-case` (bắt buộc) | Còn khóa `snake_case` ở Geo (`label_margin`, `error_out`), Stat (`quantile_method`, `var_mode`), Func (`t_range`, `y_clip`) | **Thấp** |
| Khóa `locale` | Chưa thấy ở Geo | Trung bình |
| Khóa `backend` | Thấy ở Func, Seq, Set, Stat, Trig; chưa thấy ở Geo, Graph, LinAlg, Prob | Trung bình |
| `on-error` | 9/9 gói | Cao |

### 3.2 Khai báo gói và phiên bản

| Gói | Phiên bản | Ngày | Định dạng ngày |
| :--- | :--- | :--- | :--- |
| Func | 0.1.0 | 2026-11-17 | `-` |
| Geo | 2.4.0 | 2026/11/12 | `/` |
| Graph | 2.0.0 | 2026-11-20 và 2026-11-22 (lẫn trong module) | `-` |
| LinAlg | 3.0.0-alpha.4 | 2026-11-20; vỏ `fastlinalg` ghi 2026/11/28 | Lẫn |
| Prob | 2.0.0 | 2026-11-20 | `-` |
| Seq | 3.0.0 | 2026-11-22 | `-` |
| Set | 3.0.0 | 2026/11/22 | `/` |
| Stat | 1.0.0-phase2 | 2026-11-28 | `-` |
| Trig | 3.0.0 | 2026-11-23 | `-` |

`CHANGELOG.md` của 9 gói đều mở đầu bằng `[Unreleased]`. Chỉ `Geo` có một nguồn phiên bản duy nhất (`src/VERSION`).

### 3.3 Engine tính toán

| Gói | Mô hình chính | Số lớn / chính xác | Lua |
| :--- | :--- | :--- | :--- |
| Func | `l3fp` + đại số ký hiệu | Phân số `\__fastcalc_rat_*` | `backend=lua` (tự chọn): tính `l3fp` thay bằng `math` của Lua |
| Geo | `l3fp` (dùng rất nhiều) | Bảng căn thức khi định dạng | Không |
| Graph | `l3int` + thuật toán đồ thị | `\__fastgraph_bigint_*` | Không |
| LinAlg | Phân số chính xác | Kernel `bigint` + `rat` riêng | Không |
| Prob | Phân số chính xác | Kernel `bigint` + `rat` riêng | Tự động dùng cho số trên 18 chữ số trên LuaTeX (xem lỗi 3.4) |
| Seq | `l3int`, `l3fp`, phân số, căn bậc hai | Số lớn và phân số trong `fastseq-kernel` | Không |
| Set | `l3int`, phân số | Số lớn trong kernel | Không |
| Stat | `l3fp` | Không có phân số chính xác | Không |
| Trig | `l3fp`, bội của π, căn thức | Kiểu riêng (`ratpi`, radical) | Không |

- **TeX engine:** 9/9 `build.lua` khai báo `pdftex`, `xetex`, `luatex`, chuẩn là `pdftex`. Chưa chạy để xác nhận.
- **Phụ thuộc ngoài:** không gói nào dùng `xint` hay `bigintcalc`, không dùng shell escape, các gói `*Compute` không nạp lẫn nhau.
- **Độ chính xác:** cùng một phép tính có thể cho kết quả khác nhau giữa các gói (phân số chính xác so với `l3fp` 16 chữ số). `backend=lua` của Func dùng số dấu phẩy động double nên chữ số cuối có thể khác `l3fp`.

### 3.4 Hai lỗi kỹ thuật ở `ProbCompute`

1. `fastprob-kernel-bigint.code.tex` kiểm tra `src/fastprob-bigint.lua`. Khi cài phẳng (l3build, `~/.fasttex/packages`) không có thư mục `src/`, nên luôn rơi về bản TeX. Cách sửa: `kpse.find_file("fastprob-bigint.lua")` hoặc `\lua_load_module:n` như Func.
2. Nhiều hàm và biến dùng tiền tố `\__fp_`, `\l__fp_`, thuộc module `fp` của kernel LaTeX3. Có nguy cơ ghi đè khi `l3kernel` cập nhật. Cách sửa: đổi sang `\__fastprob_`.

**Đánh giá:** cú pháp và giao diện công khai đồng bộ khá tốt; lớp tính toán gần như độc lập hoàn toàn giữa các gói.

## 4. Đề xuất theo thứ tự ưu tiên

| Ưu tiên | Việc | Tiêu chí hoàn thành |
| :--- | :--- | :--- |
| P0 | Đưa `drivers/` vào `sourcefiles`/`installfiles` của `build.lua` và vào `sync-packages.mjs` | Cài vào cây sạch, 9 gói nạp được với mọi tùy chọn trên 3 engine |
| P0 | Sửa đường dẫn Lua của Prob | Test LuaTeX xác nhận nhánh Lua được dùng |
| P1 | Đổi tiền tố `\__fp_` ở Prob | Không còn `__fp_` do gói định nghĩa |
| P1 | Thêm test "cài sạch" vào `dev.ps1 verify-all` | Lỗi thiếu tệp bị bắt tự động |
| P2 | Thống nhất mặc định `table`, định dạng ngày, khóa `kebab-case` (giữ alias cho khóa cũ) | Lint kiểm tra được |
| P2 | Gom `check_api.py`, `lint_dag.py`, `qa.py` thành công cụ chung có cấu hình theo gói | Một bản duy nhất |
| P2 | Sửa `AGENTS.md` về submodule và `docs/` | Khớp thực tế |
| P3 | Cân nhắc gói lõi số dùng chung (`bigint`, `rat`, căn thức) | Có bản thiết kế và bộ test đối chiếu trước khi thay |
| P3 | Thống nhất kiểu module `src/` (đề xuất `.code.tex` + `\file_input:n`, một điểm vào `.sty`) | Áp dụng dần khi nâng phiên bản |

P3 là thay đổi lớn, chỉ nên làm sau khi P0 và P1 xong và test chạy được.
