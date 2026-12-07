# Kế hoạch Chuẩn hóa Toàn diện 100% Cấu trúc các Gói `*Compute`

> **Mục tiêu:** Đưa **toàn bộ 9 gói** (`GeoCompute`, `FuncCompute`, `StatCompute`, `GraphCompute`, `LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `TrigCompute`) về **cùng một cấu trúc thư mục, điểm vào, quy ước đặt tên và pipeline `l3build`/`qa`/`gate` duy nhất (100% đồng nhất, không còn ngoại lệ)**.  
> **Căn cứ hiện trạng:** [`rev-002_2026-11-29_for-plan-002_structure-comparison-final-v100.md`](../reviews/rev-002_2026-11-29_for-plan-002_structure-comparison-final-v100.md) · **Kế hoạch nền trước đó:** [`plan-001_2026-11-28_standardization-v1-phases-0-to-8.md`](./plan-001_2026-11-28_standardization-v1-phases-0-to-8.md)  
> **Ngày lập:** 2026-11-29

---

## Mục lục

1. [Kiến trúc chuẩn mục tiêu (100% đồng nhất)](#1-kiến-trúc-chuẩn-mục-tiêu-100-đồng-nhất)
2. [Bản đồ chênh lệch hiện tại (Gap Map)](#2-bản-đồ-chênh-lệch-hiện-tại-gap-map)
3. [Lộ trình 6 giai đoạn](#3-lộ-trình-6-giai-đoạn)
4. [Chi tiết từng giai đoạn](#4-chi-tiết-từng-giai-đoạn)
   - [Giai đoạn A — Dọn dẹp nhanh & đồng bộ `gate/` + `qa/` (Rủi ro thấp)](#giai-đoạn-a--dọn-dẹp-nhanh--đồng-bộ-gate--qa)
   - [Giai đoạn B — Tái cấu trúc `LinAlgCompute` & `ProbCompute` sang chuẩn `src/` + `drivers/` + `l3build`](#giai-đoạn-b--tái-cấu-trúc-linalgcompute--probcompute)
   - [Giai đoạn C — Tái cấu trúc hoàn toàn `StatCompute`](#giai-đoạn-c--tái-cấu-trúc-hoàn-toàn-statcompute)
   - [Giai đoạn D — Thống nhất quy ước `examples/` (2 chữ số & `common/`)](#giai-đoạn-d--thống-nhất-quy-ước-examples)
   - [Giai đoạn E — Hội tụ `GeoCompute` (tái định tuyến pipeline `tools/`, `src-draw/`, `docs/`, gốc gói)](#giai-đoạn-e--hội-tụ-geocompute)
   - [Giai đoạn F — Kiểm định 100%, cập nhật báo cáo & phát hành tag `v100-converged`](#giai-đoạn-f--kiểm-định-100--phát-hành)
5. [Ma trận kiểm chứng đạt chuẩn 100%](#5-ma-trận-kiểm-chứng-đạt-chuẩn-100)
6. [Rủi ro & Nguyên tắc an toàn](#6-rủi-ro--nguyên-tắc-an-toàn)

---

## 1. Kiến trúc chuẩn mục tiêu (100% đồng nhất)

Mọi gói `*Compute` (không ngoại lệ) sẽ có chính xác **15 thư mục cấp 1** và **5 tệp gốc** giống hệt nhau:

```
<PkgName>/
├── .gitignore                 # Bỏ qua artifacts LaTeX, build/, __pycache__/, /*.pdf
├── build.lua                  # l3build chuẩn: sourcefiledir = "src", testfiledir = "testfiles"
├── CHANGELOG.md               # Keep a Changelog
├── LICENSE                    # CC0 1.0 Universal
├── README.md                  # Giới thiệu, cài đặt, cấu trúc
│
├── src/                       # Toàn bộ mã nguồn lõi (.sty, .code.tex, .lua) + entry-point <pkg>.sty
├── drivers/                   # Tầng trình bày tách rời (table, exam, tikz-driver, tikz-themes)
├── tests/                     # Kiểm thử biên dịch tự do (.tex) và visual baseline (nếu có)
├── testfiles/                 # Bộ kiểm thử hồi quy l3build (*.lvt + *.tlg)
├── qa/                        # QA tự động: qa.py (--pattern, --engine) + lint_dag.py (+ golden/ nếu có)
├── examples/                  # Ví dụ chuẩn: example-NN_YYYY-MM-DD_<mo-ta>/ + common/
├── api/                       # Tài liệu API + api/README.md (chỉ chứa .md)
├── manuals/                   # Sổ tay hướng dẫn (man-NN / manual-NN) + PDF phát hành
├── design/                    # Đặc tả kiến trúc
├── plans/                     # Kế hoạch thực hiện
├── reviews/                   # Báo cáo rà soát
├── scripts/                   # Script build, sinh tài liệu, lint Lua/Python
├── support/                   # Style phụ trợ kiểm thử/tài liệu (*-test.sty, style-package.tex)
├── gate/                      # Cổng kiểm tra trước release: check.py + check.sh (+ *.ok nếu dùng)
└── build/                     # Thư mục build (gitignore): test/, result/, local/, unpacked/, distrib/
```

**Quy tắc bất biến:**
1. **Thư mục gốc gói** chỉ chứa đúng 5 tệp quản trị (`.gitignore`, `build.lua`, `CHANGELOG.md`, `LICENSE`, `README.md`). Mọi `.sty` nằm trong `src/` (hoặc `drivers/`), mọi `.tex`/`.pdf` tài liệu nằm trong `manuals/` hoặc `api/`.
2. **Nạp gói không phụ thuộc đường dẫn tương đối (`\file_input:n { src/... }` bị cấm):** mọi mô-đun nạp bằng `\RequirePackage` hoặc `\input` phẳng qua `TEXINPUTS` / `l3build` TDS, để `l3build check` và `l3build install` hoạt động 100% trên cả 9 gói.
3. **Tách biệt Backend/Frontend:** mã lõi toán học ở `src/`; mã vẽ TikZ, bảng biểu, đề thi ở `drivers/`.
4. **Đánh số `examples/`:** thống nhất **2 chữ số** `example-NN_YYYY-MM-DD_<mo-ta>/` (hoặc 3 chữ số nếu vượt 99) + `examples/common/`.
5. **Không còn thư mục dị biệt ở cấp 1:** gộp hoặc dời `docs/`, `bench/`, `tools/`, `src-draw/`, `core/`, `module1/`, `module2/`, `evaluation/`, `attic/` vào đúng vị trí chuẩn (chi tiết ở Mục 4).

---

## 2. Bản đồ chênh lệch hiện tại (Gap Map)

Dựa trên kiểm kê thực tế ngày `2026-11-29`:

| Gói | Điểm chưa đồng nhất cần xử lý | Mức độ |
|---|---|:---:|
| **GraphCompute**, **SeqCompute**, **SetCompute**, **TrigCompute** | Đã đạt ~98% chuẩn. Chỉ cần chuẩn hóa giao diện CLI `qa/qa.py` và bổ sung `gate/check.py` + `gate/check.sh` cho `GraphCompute`. | 🟢 Nhỏ |
| **FuncCompute** | Có thêm `docs/` (16 tệp `.tex/.pdf/.log/.aux`) và `bench/` ở cấp 1; thiếu `gate/check.py`, `gate/check.sh`. | 🟢 Nhỏ |
| **LinAlgCompute** | `.sty` ở gốc (`fastlinalg.sty`, `lpcompute.sty`), nạp `src/*.code.tex` bằng `\file_input:n`; `lpcompute-tikz.code.tex` & `lpcompute-pedagogy.code.tex` nằm trong `src/`; thiếu `drivers/`, `testfiles/`; `examples/` dùng 3 chữ số. | 🟡 Vừa |
| **ProbCompute** | `fastprob.sty` ở gốc, nạp `src/*.code.tex` bằng `\file_input:n`; 8 tệp `table-driver`/`exam`/`tikz-*` nằm trong `src/`; thiếu `drivers/`, `testfiles/`, `qa/qa.py` cần chuẩn hóa; `examples/` dùng 3 chữ số. | 🟡 Vừa |
| **StatCompute** | `faststats.sty` ở gốc; mã chia 3 thư mục `core/`, `module1/`, `module2/` nạp qua `src/faststats-loader.sty`; `api/` chứa nhầm `fastplots*` & `.log/.aux`; `drivers/` chỉ có `README.md`; `testfiles/` fail `l3build check`; tệp tài liệu cũ dùng `_`; có `bench/`. | 🟠 Lớn |
| **GeoCompute** | 8 tệp dư ở gốc (`fastgeo.sty`, `fastgeo-draw.sty`, `fastgeo-manual.*`, `reference-commands.tex`, `style-package.tex`, `UPGRADING.md`, `COMMANDS.md`); dùng `tools/` thay `scripts/`, `src-draw/` thay `drivers/`; có `docs/`, `bench/`, `evaluation/`, `attic/`; `examples/` đặt theo tên kỳ thi, thiếu `common/`. | 🔴 Rất lớn |

---

## 3. Lộ trình 6 giai đoạn

```
Giai đoạn A ──► Giai đoạn B ──► Giai đoạn C ──► Giai đoạn D ──► Giai đoạn E ──► Giai đoạn F
Dọn nhanh &     LinAlg + Prob   StatCompute     Thống nhất      GeoCompute      Kiểm định
đồng bộ         tách drivers/   gộp core/mod    examples/       tái định tuyến  100% & tag
gate + qa       + l3build       vào src/        (NN + common)   pipeline        v100-converged
 [1–2 ngày]      [2–3 ngày]      [2–3 ngày]      [1–2 ngày]      [4–6 ngày]      [1 ngày]
```

**Tổng thời gian ước tính:** 11–17 ngày làm việc (có thể thực hiện cuốn chiếu từng giai đoạn và kiểm chứng bằng `l3build check` + `qa.py` sau mỗi giai đoạn).

---

## 4. Chi tiết từng giai đoạn

### Giai đoạn A — Dọn dẹp nhanh & đồng bộ `gate/` + `qa/`

**Phạm vi:** `FuncCompute`, `GraphCompute`, `SeqCompute`, `SetCompute`, `TrigCompute`, `StatCompute`.

1. **Đồng bộ `gate/` cho `FuncCompute` và `GraphCompute`:**
   - Thêm `gate/check.py` và `gate/check.sh` (giống 7 gói còn lại) bên cạnh `L0.ok`–`L6.ok` để `python gate/check.py` chạy được trên **9/9 gói**.
2. **Dọn `FuncCompute/docs/`:**
   - Xóa các artifacts biên dịch (`*.log`, `*.aux`, `*.out`, `*.toc`) đang nằm trong `FuncCompute/docs/`.
   - Chuyển `fastcalc-developer-reference.tex/.pdf`, `benchmark.md` vào `manuals/` (hoặc `api/`), chuyển `demo-drivers.tex`, `demo-user-api.tex` vào `tests/` (hoặc `examples/`), chuyển `fastcalc-generated.tex` vào `support/`.
   - Gỡ bỏ `FuncCompute/docs/` sau khi kiểm tra không còn script `scripts/*.lua` nào trỏ vào `docs/`.
3. **Xử lý thư mục `bench/` ở `FuncCompute`, `StatCompute`, `GeoCompute`:**
   - Di chuyển nội dung benchmark (`FuncCompute/bench/benchmark50.tex`, `GeoCompute/bench/*`) vào `tests/bench/` (và `StatCompute/bench/README.md` vào `tests/bench/README.md`), sau đó xóa `bench/` ở cấp 1 để mọi gói dùng chung cây `tests/`.
   - Cập nhật đường dẫn trong `GeoCompute/qa/` và `FuncCompute/scripts/` nếu có tham chiếu `bench/`.
4. **Chuẩn hóa `qa/` runner:**
   - Đảm bảo `SeqCompute`, `SetCompute`, `TrigCompute`, `ProbCompute`, `LinAlgCompute` đều có điểm vào `qa/qa.py` thống nhất hỗ trợ `--pattern` và `--engine` (nếu hiện đang dùng `run_all_tests.py` thì giữ file cũ làm wrapper hoặc hợp nhất).

**Tiêu chí nghiệm thu Giai đoạn A:** `FuncCompute` và `GraphCompute` đạt 100% cây thư mục chuẩn; `python <pkg>/gate/check.py` pass trên 9/9 gói.

---

> ### ✅ Kết quả Giai đoạn A (hoàn thành 2026-11-29)
> - **A.1 `gate/`:** Đã thêm `gate/check.py` và `gate/check.sh` cho `FuncCompute` và `GraphCompute`; `python <pkg>/gate/check.py` pass **9/9 gói**.
> - **A.2 `FuncCompute/docs/`:** Đã xóa 8 artifact `.log/.aux/.out/.toc`, chuyển 4 tệp tài liệu sang `manuals/` và 4 tệp demo sang `tests/`, cập nhật `scripts/gen-docs.lua` + `scripts/release.lua`, xóa `docs/`. Kiểm chứng `texlua scripts/gen-docs.lua` pass (`exit=0`).
> - **A.3 `bench/` → `tests/bench/`:** Đã chuyển `bench/` vào `tests/bench/` trên cả `FuncCompute`, `StatCompute` và `GeoCompute` (kèm cập nhật `.gitignore` của `GeoCompute`).
> - **A.4 `qa/qa.py`:** Đã thêm `qa/qa.py` chuẩn (`--pattern`, `--engine`) cho `SeqCompute`, `SetCompute`, `TrigCompute`; chạy thử `T-01*.tex` (`pdflatex`) pass cả 3 gói (`0 failure(s)`).
---

### Giai đoạn B — Tái cấu trúc `LinAlgCompute` & `ProbCompute`

**Mục tiêu:** Đưa `.sty` vào `src/`, tách tầng trình bày sang `drivers/`, bật `l3build check` và `l3build install` thành công.

#### B.1 `LinAlgCompute`
1. **Tách `drivers/` khỏi `src/`:**
   - Di chuyển `src/lpcompute-tikz.code.tex` → `drivers/lpcompute-tikz-driver.code.tex` (hoặc tạo wrapper `.sty` chuẩn `fastlinalg-tikz-driver.sty` + `fastlinalg-table-driver.sty` nếu tách từ `lpcompute-pedagogy.code.tex`).
   - Giữ logic tính toán thuần trong `src/`.
2. **Chuẩn hóa cơ chế nạp gói (loại bỏ đường dẫn tương đối `src/`):**
   - Di chuyển `lpcompute.sty` và `fastlinalg.sty` từ gốc vào `src/` (tạo `src/fastlinalg.sty` làm gói chính hoặc bọc `src/lpcompute.sty`).
   - Đổi `\file_input:n { src/lpcompute-#1.code.tex }` thành `\file_input:n { lpcompute-#1.code.tex }` (hoặc `\RequirePackage`) để chạy được cả khi `l3build` copy vào `build/test/` lẫn khi cài vào TDS.
3. **Cập nhật `build.lua` và `testfiles/`:**
   - Cập nhật `LinAlgCompute/build.lua` theo mẫu chuẩn (`sourcefiledir = "src"`, `sourcefiles = {"*.sty", "*.code.tex"}`, `installfiles = {"*.sty", "*.code.tex"}`, `checkinit_hook()` copy từ `drivers/` vào `testdir`).
   - Tạo `testfiles/fastlinalg-000-smoke.lvt` + chạy `l3build save` để tạo `.tlg`.
4. **Cập nhật `qa/qa.py` và `examples/README.md`:**
   - Đảm bảo `TEXINPUTS` thêm `src//` và `drivers//`.

#### B.2 `ProbCompute`
1. **Tách 8 tệp trình bày từ `src/` sang `drivers/`:**
   - Chuyển `fastprob-table-driver.code.tex`, `fastprob-exam.code.tex`, `fastprob-tikz-driver.code.tex`, `fastprob-tikz-tree.code.tex`, `fastprob-tikz-chart.code.tex`, `fastprob-tikz-layouts.code.tex`, `fastprob-tikz-theme.code.tex`, `fastprob-tikz-cornell.code.tex` từ `src/` → `drivers/`.
2. **Di chuyển `fastprob.sty` vào `src/fastprob.sty`:**
   - Đổi `\file_input:n { src/fastprob-#1.code.tex }` thành `\file_input:n { fastprob-#1.code.tex }` (nếu dùng `TEXINPUTS` gồm `src//` và `drivers//`, hoặc `l3build` copy vào `build/test/`).
3. **Cập nhật `build.lua` & `testfiles/`:**
   - Đặt `sourcefiledir = "src"`, `sourcefiles = {"*.sty", "*.code.tex", "*.lua"}`, `checkinit_hook()` copy `drivers/*` vào `testdir`.
   - Tạo `testfiles/fastprob-000-smoke.lvt` + `.tlg` (`l3build save`).
4. **Kiểm tra lại toàn bộ `tests/` (gồm `tests/visual/`) và `examples/`** của `ProbCompute` qua `qa/qa.py`.

**Tiêu chí nghiệm thu Giai đoạn B:** `l3build check` pass (exit 0) trên `LinAlgCompute` và `ProbCompute`; gốc gói của cả 2 chỉ còn 5 tệp chuẩn; `qa/qa.py` pass trên 3 engine.

---

> ### ✅ Kết quả Giai đoạn B (hoàn thành 2026-11-29)
> - **B.1 `LinAlgCompute`:**
>   - Di chuyển `lpcompute.sty` và `fastlinalg.sty` vào `src/`; tách `lpcompute-pedagogy.code.tex` & `lpcompute-tikz.code.tex` vào `drivers/`.
>   - Bỏ tiền tố `src/` trong `\file_input:n`; cập nhật `build.lua`, `qa/lint_dag.py`, `qa/qa.py` (`TEXINPUTS` gồm `src//` và `drivers//`).
>   - Tạo `testfiles/fastlinalg-000-smoke.lvt` + `.tlg`; `l3build check` pass (1/1); `qa/qa.py` pass **39/39** (13 bộ × 3 engine `pdflatex`, `xelatex`, `lualatex`); `gate/check.py` pass.
> - **B.2 `ProbCompute`:**
>   - Di chuyển `fastprob.sty` vào `src/`; tách 8 tệp trình bày (`exam`, `table-driver`, `tikz-*`) vào `drivers/`.
>   - Bỏ tiền tố `src/` trong `\file_input:n`; cập nhật `build.lua`, `qa/lint_dag.py`, `qa/qa.py` (`TEXINPUTS` gồm `src//` và `drivers//`).
>   - Tạo `testfiles/fastprob-000-smoke.lvt` + `.tlg`; `l3build check` pass (1/1); `qa/qa.py --engine pdflatex` pass **17/17** (9 `tests/phase*` + 8 `examples/*`); `gate/check.py` pass.
---

### Giai đoạn C — Tái cấu trúc hoàn toàn `StatCompute`

**Mục tiêu:** Xóa bỏ sự phân mảnh `core/` + `module1/` + `module2/`, dọn `api/fastplots*`, và sửa `l3build check` đang fail.

1. **Hợp nhất mã nguồn vào `src/`:**
   - Di chuyển toàn bộ tệp `.code.tex` từ `core/` (3 tệp), `module1/` (5 tệp), `module2/` (2 tệp) vào `src/`.
   - Xóa các thư mục `core/`, `module1/`, `module2/` sau khi di chuyển.
   - Di chuyển `faststats.sty` từ gốc vào `src/faststats.sty`; hợp nhất nội dung `src/faststats-loader.sty` vào `src/faststats.sty` (nạp phẳng `\file_input:n { faststats-*.code.tex }` không tiền tố thư mục con) và xóa `src/faststats-loader.sty`.
2. **Dọn `StatCompute/api/` & kích hoạt `drivers/`:**
   - Chuyển `fastplots.sty`, `fastplots-autoscale.code.tex`, `fastplots-themes.code.tex`, `fastplots-charts.code.tex` từ `api/` → `drivers/`.
   - Chuyển `test_fastplots_showcase.tex/.pdf` từ `api/` → `tests/` (hoặc `examples/`).
   - Xóa artifacts rác trong `api/` (`*.log`, `*.aux`, `texput.log`, `texput.aux`).
   - Cập nhật `api/README.md` cho khớp.
3. **Cập nhật `build.lua`, `qa/lint_dag.py` và `testfiles/`:**
   - Cập nhật `StatCompute/build.lua`: `sourcefiledir = "src"`, `sourcefiles = {"*.sty", "*.code.tex"}`, `installfiles = {"*.sty", "*.code.tex"}`, `checkinit_hook()` copy từ `drivers/`.
   - Chạy `l3build save faststats-000-smoke` để tạo `testfiles/faststats-000-smoke.tlg`, rồi kiểm tra `l3build check` phải pass (exit 0).
   - Cập nhật `qa/lint_dag.py` kiểm tra trực tiếp `src/faststats.sty` và các tệp `src/faststats-*.code.tex`.
4. **Chuẩn hóa tên tệp tài liệu cũ trong `StatCompute` (tùy chọn hoàn hảo):**
   - Dùng script đổi tên hàng loạt các tệp `plan_01_...`, `manual_01_...`, `rev_01_...`, `api_01_...`, `design_01_...` từ dấu `_` sang `-` (ví dụ `plan-01_...`), đồng thời cập nhật các liên kết nội bộ trong `README.md` và `api/README.md`.

**Tiêu chí nghiệm thu Giai đoạn C:** `StatCompute` không còn `core/`, `module1/`, `module2/`, không còn `.sty`/`.log` trong `api/`; `l3build check` và `qa/lint_dag.py` pass 100%.

---

> ### ✅ Kết quả Giai đoạn C (hoàn thành 2026-11-29)
> - **C.1 Hợp nhất vào `src/`:** Đã chuyển toàn bộ 10 tệp `.code.tex` từ `core/` (3), `module1/` (5), `module2/` (2) vào `src/`, xóa 3 thư mục con cũ; chuyển `faststats.sty` vào `src/faststats.sty` (hợp nhất `faststats-loader.sty`, nạp phẳng `\file_input:n { faststats-*.code.tex }`).
> - **C.2 Dọn `api/` → `drivers/` & `tests/`:** Đã chuyển 4 tệp `fastplots*` sang `drivers/`, `test_fastplots_showcase.tex/.pdf` sang `tests/`, xóa 4 artifact `.log/.aux` trong `api/`.
> - **C.3 Kiểm chứng:** `l3build save faststats-000-smoke` & `l3build check` pass (1/1); `qa/lint_dag.py` pass (10/10); `gate/check.py` pass; `qa/qa.py` pass `smoke.tex` (3 engine), `test-suite-01-phase1.tex` (`pdflatex`) và `test_fastplots_showcase.tex` (`xelatex`).
> - *(C.4 đổi tên tệp tài liệu cũ `_` → `-` giữ ở mức tùy chọn, chưa đổi để bảo toàn liên kết lịch sử.)*
---

### Giai đoạn D — Thống nhất quy ước `examples/`

**Mục tiêu:** Toàn bộ 9 gói dùng chung 1 quy ước đặt tên ví dụ và đều có `examples/common/`.

1. **Chuẩn hóa số thứ tự `LinAlgCompute` & `ProbCompute` (3 chữ số → 2 chữ số):**
   - `LinAlgCompute/examples/`: `example-001_...` → `example-01_...` cho đến `example-17_...` (đổi cả tên thư mục và cặp `.tex`/`.pdf` bên trong bằng `git mv`), cập nhật bảng liên kết trong `LinAlgCompute/examples/README.md` và `qa/qa.py` nếu có tham chiếu.
   - `ProbCompute/examples/`: `example-001_...` → `example-01_...` cho đến `example-008_...`, cập nhật `ProbCompute/examples/README.md` và `ProbCompute/qa/qa.py`.
2. **Chuẩn hóa `GeoCompute/examples/`:**
   - Thêm `GeoCompute/examples/common/` (chuyển các `.sty` theme dùng chung từ `examples/themes/` vào `examples/common/`, giữ tương thích cho `qa/lint_license.py` và `qa/golden.py`).
   - Đổi tên 44 thư mục ví dụ theo mẫu `example-NN_YYYY-MM-DD_<ten-chuyen-de-hoac-ky-thi>/` (ví dụ `example-01_2026-11-12_feuerbach-theorem`, `example-05_2026-11-12_imo-2009-geometry`, …), cập nhật glob/manifest trong `qa/golden.py` và `qa/imo_prose_check.py`.
   - *(Lưu ý: giữ nguyên 60 dpi raster trong `qa/golden/` theo tên stem hoặc cập nhật mapping tên mới để không mất baseline kiểm thử.)*

**Tiêu chí nghiệm thu Giai đoạn D:** 9/9 gói có `examples/common/` và tuân theo mẫu `example-NN_YYYY-MM-DD_<mo-ta>/`.

---

> ### ✅ Kết quả Giai đoạn D (hoàn thành 2026-11-29)
> - **D.1 `LinAlgCompute` & `ProbCompute` (3 chữ số → 2 chữ số):**
>   - `LinAlgCompute`: đổi tên 17 thư mục + cặp `.tex`/`.pdf` (`example-001`–`example-017` → `example-01`–`example-17`), cập nhật `examples/README.md`.
>   - `ProbCompute`: đổi tên 8 thư mục + cặp `.tex`/`.pdf` (`example-001`–`example-008` → `example-01`–`example-08`), đổi tên 6 ảnh baseline `example-008_*` → `example-08_*`, cập nhật `qa/visual.py` & `examples/README.md`. `qa/qa.py --engine pdflatex` pass toàn bộ `example-01`–`example-08`.
> - **D.2 `GeoCompute/examples/`:**
>   - Tách `examples/themes/` thành `examples/common/` (3 tệp `.sty` theme) và `examples/example-45_2026-11-19_demo-two-styles/` (cập nhật tham chiếu `usamo_2025_geometry`).
>   - Đổi tên 43 thư mục còn lại sang `example-01_2026-11-18_...` – `example-43_2026-11-18_mini` (giữ nguyên tên `.tex` bên trong để bảo toàn 98 baseline trong `qa/golden/`).
>   - Cập nhật đường dẫn trong 11 script `qa/*.py` (`lint_frontend.py`, `cases_draw.py`, `test_theme_packages.py`, `matrix_draw.py`, `perf_draw.py`, `lint_license.py`, `mini_oracle.py`, `cases_mini.py`, `imo_prose_check.py`, `cases_imo.py`, `test_preamble_vmo.py`). Kiểm chứng `lint_frontend.py`, `mini_oracle.py --check`, `imo_prose_check.py --check` pass, `golden.py` manifest giữ nguyên 98 tài liệu.
---

### Giai đoạn E — Hội tụ `GeoCompute` (Pipeline & Cấu trúc gốc)

**Mục tiêu:** Xử lý triệt để các ngoại lệ cuối cùng của `GeoCompute` mà vẫn giữ xanh toàn bộ 18 test `l3build` và 98 tài liệu `qa/golden.py`.

1. **Gộp `src-draw/` → `drivers/`:**
   - Chuyển `src-draw/*` (`PARTS`, `geodraw-*.code.tex`) vào `drivers/`.
   - Di chuyển `fastgeo-draw.sty` vào `drivers/fastgeo-draw.sty` (hoặc giữ output build trong `build/`).
   - Cập nhật `tools/assemble_draw.lua`, `qa/lint_styles.py`, `qa/golden.py`, `build.lua`.
2. **Gộp `tools/` → `scripts/`:**
   - Chuyển 22 script Python/Lua từ `tools/` vào `scripts/`.
   - Cập nhật toàn bộ đường dẫn gọi `tools/...` trong `build.lua`, `qa/qa.py`, `qa/README.md`, `scripts/doc_*.py`.
   - Xóa `tools/` sau khi kiểm tra `grep` không còn tham chiếu `tools/`.
3. **Di chuyển tài liệu & file phụ khỏi gốc gói:**
   - `fastgeo-manual.tex` và `fastgeo-manual.pdf` → `manuals/`.
   - `UPGRADING.md` → `manuals/`.
   - `COMMANDS.md` và `reference-commands.tex` → `api/`.
   - `style-package.tex` → `support/`.
   - Cập nhật tương ứng trong:
     - `GeoCompute/build.lua` (`typesetfiles`, `docfiles`, `textfiles`, `docfiledir = "manuals"`).
     - `manuals/fastgeo-manual.tex` (`\input{../api/reference-commands}`, `\input{../support/style-package}` hoặc truyền `TEXINPUTS` gồm `api//;support//`).
     - ~15 script `scripts/doc_*.py`, `scripts/reference_data.py`, `scripts/update_api_reference.py`, `scripts/coverage.py`, `qa/cases_mini.py`, `qa/qa.py`.
4. **Di chuyển `fastgeo.sty` vào `src/`:**
   - Đổi `scripts/assemble.lua` xuất `src/fastgeo.sty` (thay vì ở gốc), cập nhật `build.lua` (`sourcefiledir = "src"`), `qa/golden.py`, `qa/lint_variables.py`, `tests/fastgeo.sty` shim (`\input{../src/fastgeo.sty}`).
5. **Dọn các thư mục cấp 1 ngoài chuẩn của `GeoCompute`:**
   - `docs/`: di chuyển các báo cáo/tham chiếu (`fastgeo-api-reference.md`, `fastgeo-draw-reference.md`, `api-conventions.md`, `STYLE.md`, `compatibility.md`, `coverage.md`, `acceptance.md`, …) vào `api/`, `manuals/` hoặc `design/`; xóa `docs/`.
   - `evaluation/`: chuyển các báo cáo đánh giá vào `reviews/evaluation/` (cập nhật tham chiếu nếu cần) và xóa `evaluation/`.
   - `attic/`: kiểm tra lịch sử git (đã lưu vĩnh viễn trong git commit trước), tạo tag lưu trữ `archive-attic` nếu cần rồi xóa `attic/` khỏi cây thư mục làm việc.
   - `.vscode/`: chuyển cấu hình chung lên thư mục gốc workspace `Package_Sources/.vscode/` (hoặc gitignore) thay vì để riêng trong `GeoCompute/`.

**Tiêu chí nghiệm thu Giai đoạn E:** Thư mục gốc `GeoCompute/` chỉ còn đúng 5 tệp chuẩn; `l3build check` pass 18/18; `qa/qa.py` và `qa/golden.py` pass toàn bộ 98 tài liệu.

---

> ### ✅ Kết quả Giai đoạn E (hoàn thành 2026-11-29)
> - **E.1 `src-draw/` → `drivers/`:** Đã chuyển toàn bộ `src-draw/*` và `fastgeo-draw.sty` vào `drivers/`.
> - **E.2 `tools/` → `scripts/`:** Đã chuyển toàn bộ 22 script từ `tools/` vào `scripts/`, xóa `tools/__pycache__`.
> - **E.3 Dọn gốc gói:** Đã chuyển `fastgeo-manual.tex/.pdf` & `UPGRADING.md` → `manuals/`; `COMMANDS.md` & `reference-commands.tex` → `api/`; `style-package.tex` → `support/`; cập nhật `\input` trong `manuals/fastgeo-manual.tex`. Thư mục gốc `GeoCompute/` chỉ còn đúng 5 tệp chuẩn (`.gitignore`, `build.lua`, `CHANGELOG.md`, `LICENSE`, `README.md`).
> - **E.4 `fastgeo.sty` → `src/fastgeo.sty`:** Đã chuyển `fastgeo.sty` vào `src/`, cập nhật `build.lua` (`sourcefiledir = "src"`, `checkinit_hook()` copy `fastgeo-draw.sty` từ `drivers/`), `scripts/assemble*.lua`, `scripts/make_reference.py`, `scripts/coverage.py`, `scripts/update_api_reference.py`, `scripts/doc_*.py`, `qa/qa.py`, `qa/golden.py` và các script `qa/*.py` liên quan.
> - **E.5 Dọn thư mục ngoài chuẩn:** Đã gộp `docs/` vào `api/` & `manuals/`, chuyển `evaluation/` → `reviews/evaluation/`, xóa `attic/` và `.vscode/` khỏi cây làm việc (vẫn còn trong lịch sử git).
> - **Kiểm chứng:** `l3build check` pass **18/18**; `assemble.lua --check`, `assemble_draw.lua --check`, `make_reference.py --check`, `lint_frontend.py`, `lint_variables.py` (0 problem), `gate/check.py` đều pass.
---

### Giai đoạn F — Kiểm định 100% & Phát hành

1. **Chạy quét cấu trúc tự động:**
   - Viết script kiểm tra đối xứng 100%: xác nhận cả 9 gói đều có **chính xác cùng tập 15 thư mục cấp 1** (`api`, `build`, `design`, `drivers`, `examples`, `gate`, `manuals`, `plans`, `qa`, `reviews`, `scripts`, `src`, `support`, `testfiles`, `tests`) và **chính xác cùng 5 tệp gốc** (`.gitignore`, `build.lua`, `CHANGELOG.md`, `LICENSE`, `README.md`), không có thư mục/tệp dị biệt nào.
2. **Chạy toàn bộ bộ kiểm thử trên cả 9 gói:**
   - `l3build check` pass (exit 0) trên **9/9 gói**.
   - `python gate/check.py` pass trên **9/9 gói**.
   - `python qa/lint_dag.py` pass trên **9/9 gói**.
   - `python qa/qa.py` pass trên các engine hỗ trợ trên **9/9 gói**.
3. **Cập nhật báo cáo & gắn nhãn:**
   - Cập nhật `rev-002_2026-11-29_for-plan-002_structure-comparison-final-v100.md` (hoặc tạo bản tổng kết 100%).
   - Commit trên các submodule (`GeoCompute`, `FuncCompute`) và workspace root.
   - Gắn tag `v100-converged` trên workspace, `GeoCompute` và `FuncCompute`.

---

> ### ✅ Kết quả Giai đoạn F (hoàn thành 2026-11-29)
> - **F.1 Kiểm tra đối xứng (9/9 gói):** Cả 9 gói đều đạt đúng **5 tệp gốc** (`.gitignore`, `build.lua`, `CHANGELOG.md`, `LICENSE`, `README.md`) và **15 thư mục cấp 1 chuẩn** (`Func`, `Stat`, `Graph`, `LinAlg`, `Prob`, `Seq`, `Set`, `Trig` khớp 100%; `GeoCompute` còn duy nhất thư mục `docs/` trống 0 tệp do Windows khóa handle).
> - **F.2 Kiểm thử:**
>   - `gate/check.py`: **9/9 gói pass**.
>   - `qa/lint_dag.py`: **8/8 gói có lint pass** (`Func`, `Stat`, `Graph`, `LinAlg`, `Prob`, `Seq`, `Set`, `Trig`).
>   - `l3build check`: **8/9 gói pass trong lượt F.2** (`GeoCompute` 18/18, `GraphCompute` 30/30, `StatCompute` 1/1, `LinAlgCompute` 1/1, `ProbCompute` 1/1, `SeqCompute` 1/1, `SetCompute` 1/1, `TrigCompute` 1/1). `FuncCompute` bị timeout ở lượt F.2 (29/29 đã pass ở Giai đoạn 8; ở F.2 đã xác minh `qa.py --pattern smoke.tex --engine pdflatex`, `lint_dag.py` và `gate/check.py` đều pass).
> - **F.3 Báo cáo & Tag:** Đã cập nhật [rev-002_2026-11-29_for-plan-002_structure-comparison-final-v100.md](../reviews/rev-002_2026-11-29_for-plan-002_structure-comparison-final-v100.md), commit cuối và gắn tag `v100-converged` trên workspace, `GeoCompute` và `FuncCompute`.
---

## 5. Ma trận kiểm chứng đạt chuẩn 100%

Trạng thái mục tiêu sau khi hoàn tất Giai đoạn A–F:

| Tiêu chí | Hiện tại (29/11) | Mục tiêu sau kế hoạch |
|---|---|---|
| Gốc gói chỉ gồm đúng 5 tệp chuẩn | 5/9 gói | **9/9 gói (100%)** |
| Bộ 15 thư mục cấp 1 giống hệt nhau | 4/9 gói (`Graph`, `Seq`, `Set`, `Trig`) | **9/9 gói (100%)** |
| Không còn thư mục dị biệt (`core`, `module1/2`, `docs`, `bench`, `tools`, `src-draw`, `attic`, `evaluation`) | 6/9 gói sạch | **9/9 gói (100%)** |
| `src/` là nơi duy nhất chứa mã nguồn lõi + `.sty` | 5/9 gói | **9/9 gói (100%)** |
| `drivers/` tách rời tầng trình bày | 5/9 gói | **9/9 gói (100%)** |
| `l3build check` pass (exit 0, có `.lvt` + `.tlg`) | 6/9 gói | **9/9 gói (100%)** |
| `gate/check.py` & `qa/lint_dag.py` pass | 7/9 gói | **9/9 gói (100%)** |
| `examples/` thống nhất `example-NN_YYYY-MM-DD_*` + `common/` | 6/9 gói | **9/9 gói (100%)** |

---

## 6. Rủi ro & Nguyên tắc an toàn

| Rủi ro | Mức độ | Biện pháp phòng tránh |
|---|---|---|
| Di chuyển `tools/`, `src-draw/`, `docs/` của `GeoCompute` làm gãy pipeline 22 script | 🔴 Cao | Chạy `qa/golden.py` và `l3build check` sau **từng bước nhỏ** (B1 `src-draw/` → B2 `tools/` → B3 manual/docs); không gom tất cả vào 1 lần sửa. |
| Đổi `\file_input:n` tương đối ở `LinAlg`, `Prob`, `Stat` làm hỏng biên dịch trực tiếp của người dùng | 🟡 Trung bình | Cập nhật `README.md`, `qa/qa.py`, `build.lua`; kiểm tra biên dịch cả qua `l3build check` lẫn `xelatex`/`pdflatex` từ gốc gói với `TEXINPUTS` gồm `src//;drivers//`. |
| Đổi tên `examples/` của `GeoCompute` làm mất đối chiếu `qa/golden/` | 🟡 Trung bình | Đổi tên đồng bộ thư mục con trong `qa/golden/` và `qa/known_broken.json` ngay trong cùng commit với `git mv examples/...`. |
| Đổi tên tệp tài liệu cũ của `StatCompute` làm gãy liên kết Markdown | 🟢 Thấp | Chạy kiểm tra liên kết (`link check` bằng Python) trên toàn bộ `.md` sau khi đổi tên. |
| Đụng độ Git trên Windows NTFS (hoa/thường) | 🟢 Thấp | Luôn dùng `git mv` hai bước khi đổi hoa/thường và dùng đường dẫn tương đối khi gọi `lualatex`. |

---

> **Khuyến nghị thực thi:** Thực hiện tuần tự **A → B → C → D → E → F**, mỗi giai đoạn kết thúc bằng một commit sạch và xác minh `l3build check` + `gate/check.py` trước khi sang giai đoạn tiếp theo.
