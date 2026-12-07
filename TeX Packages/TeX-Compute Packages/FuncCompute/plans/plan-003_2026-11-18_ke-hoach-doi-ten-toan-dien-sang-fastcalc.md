# Kế Hoạch Thực Thi Chi Tiết: Đổi Tên Toàn Diện Gói `olympCalc` sang `fastCalc` (`plan-003`)

- **Mã kế hoạch:** `plan-003`
- **Tên tệp lưu trữ:** `plans/plan-003_2026-11-18_ke-hoach-doi-ten-toan-dien-sang-fastcalc.md`
- **Tài liệu kiểm toán gốc:** `reviews/rev-004_2026-11-18_kiem-toan-doi-ten-olympcalc-sang-fastcalc.md`
- **Ngày lập kế hoạch:** 2026-11-18
- **Vai trò Thực thi:** Lead Refactoring Architect & TeX Configuration Manager
- **Tính chất tài liệu:** Deterministic Engineering Runbook — thiết kế để thực thi dứt điểm một lần, không sửa đi sửa lại, không để lại tàn dư.

---

## PHẦN 1: NGUYÊN TẮC KIẾN TRÚC & PHẠM VI ĐÓNG BĂNG (SCOPE & SAFETY GUARDRAILS)

### 1.1. Phân tách 3 Vùng Tệp (Strict Zone Isolation)

Dựa trên kết quả kiểm toán `rev-004` (122 tệp gốc Non-`build/` + 183 tệp trong `build/`), toàn bộ kho mã nguồn được phân chia thành 3 vùng xử lý riêng biệt:

| Vùng | Phạm vi Thư mục & Tệp tin | Số lượng | Chính sách Xử lý |
| :--- | :--- | :---: | :--- |
| **Vùng A: Active Codebase** | `src/` (29), `drivers/` (4), `support/` (1), `testfiles/` (29 `.lvt` + 29 `.tlg`), `scripts/` (5), `build.lua` (1), `docs/` (4 tệp nguồn, trừ `*-generated.tex`), `api/` (1), `examples/` (1), `bench/` (1), `README.md` (1), `gate/` (7) | **113 tệp** *(79 tệp chứa `olympcalc`, trong đó 37 tệp cần `git mv`)* | **Chuyển đổi 100%** tên tệp, namespace `expl3`, khóa `l3keys`, module `l3msg`, bảng Lua, lệnh `\FastCalc*`, tài liệu sống và script. |
| **Vùng B: Generated Artifacts** | `docs/olympcalc-generated.tex` (1 tệp) và toàn bộ `build/` (183 tệp TDS + `build/olympcalc.tds.zip`) | **184 tệp** | **Xóa bỏ hoàn toàn** bản cũ; **tái sinh tự động 100%** từ Vùng A sạch bằng `lua scripts/gen-docs.lua`, `l3build`, và `lua scripts/release.lua`. Tuyệt đối không sửa tay. |
| **Vùng C: Historical Archives** | `design/` (2), `reviews/rev-001..004` (4), `plans/plan-001..003` (3) | **9 tệp** *(6 tệp chứa `olympcalc`, 2 tệp tên `plan-001..002`)* | **Đóng băng toàn vẹn lịch sử.** Không chạy regex replace, không đổi tên `plan-001..002` để bảo toàn ngữ cảnh kiểm toán ban đầu trước khi đổi tên sang `fastCalc`. |

> **Kiểm tra đối khớp số liệu từ `rev-004`:**  
> - Tệp có `olympcalc` trong tên (40 tệp Non-`build/`): `37` tệp Vùng A (`git mv`) + `1` tệp Vùng B (`docs/olympcalc-generated.tex`, xóa & sinh lại) + `2` tệp Vùng C (`plans/plan-001..002`, đóng băng) = **40 tệp**.  
> - Tổng tệp gốc bị ảnh hưởng trong Non-`build/`: `79` tệp Vùng A + `1` tệp Vùng B + `7` tệp Vùng C (`design/*`, `reviews/rev-002..004`, `plans/plan-001..002`) = **87 tệp** (chưa tính `plan-003` mới tạo).

### 1.2. Chiến lược Sao lưu & Cô lập Nhánh Git (Pre-Flight Safety)

Trước khi thực thi bất kỳ lệnh thay đổi nào ở Giai đoạn 1:

```powershell
# 1. Đảm bảo working tree sạch trước khi rẽ nhánh
git status --short

# 2. Tạo nhánh cô lập dành riêng cho đợt tái cấu trúc đổi tên
git checkout -b refactor/rename-to-fastcalc

# 3. Lưu thẻ mốc an toàn (rollback anchor) nếu cần khôi phục tức thì
git tag -f pre-fastcalc-rename
```

- **Lệnh Rollback khẩn cấp (nếu có sự cố giữa chừng):**
  ```powershell
  git reset --hard pre-fastcalc-rename
  git clean -fd
  ```

- [ ] **Checklist Pre-Flight:**
  - [ ] `git status --short` sạch (hoặc chỉ có commit đã chốt trước khi bắt đầu).
  - [ ] Đã đứng trên nhánh `refactor/rename-to-fastcalc` và gắn tag `pre-fastcalc-rename`.

---

## PHẦN 2: GIAI ĐOẠN 1 — TÁI CẤU TRÚC HỆ THỐNG TỆP (`git mv` & XÓA ARTIFACT CŨ)

### 2.1. Bảng Lệnh `git mv` Toàn bộ 37 Tệp Thuộc Vùng A

Thực thi theo đúng thứ tự lớp kiến trúc `L0` $\to$ `L6` $\to$ `Drivers` $\to$ `Support` $\to$ `Docs` $\to$ `API` $\to$ `Examples`:

#### Nhóm L0 – L3 (`src/` — 11 tệp)
```powershell
git mv src/olympcalc-kernel.sty       src/fastcalc-kernel.sty
git mv src/olympcalc-kernel.lua       src/fastcalc-kernel.lua
git mv src/olympcalc-parser.sty       src/fastcalc-parser.sty
git mv src/olympcalc-store.sty        src/fastcalc-store.sty
git mv src/olympcalc-symbolic.sty     src/fastcalc-symbolic.sty
git mv src/olympcalc-evaluator.sty    src/fastcalc-evaluator.sty
git mv src/olympcalc-series-core.sty  src/fastcalc-series-core.sty
git mv src/olympcalc-solver.sty       src/fastcalc-solver.sty
git mv src/olympcalc-domain.sty       src/fastcalc-domain.sty
git mv src/olympcalc-integrator.sty   src/fastcalc-integrator.sty
git mv src/olympcalc-shapes.sty       src/fastcalc-shapes.sty
```

#### Nhóm L4 Analysis (`src/` — 12 tệp)
```powershell
git mv src/olympcalc-analysis-variation.sty   src/fastcalc-analysis-variation.sty
git mv src/olympcalc-analysis-tangent.sty     src/fastcalc-analysis-tangent.sty
git mv src/olympcalc-analysis-linear.sty      src/fastcalc-analysis-linear.sty
git mv src/olympcalc-analysis-parametric.sty  src/fastcalc-analysis-parametric.sty
git mv src/olympcalc-analysis-measure.sty     src/fastcalc-analysis-measure.sty
git mv src/olympcalc-analysis-optimum.sty     src/fastcalc-analysis-optimum.sty
git mv src/olympcalc-analysis-transform.sty   src/fastcalc-analysis-transform.sty
git mv src/olympcalc-analysis-paramcond.sty   src/fastcalc-analysis-paramcond.sty
git mv src/olympcalc-analysis-kinematics.sty  src/fastcalc-analysis-kinematics.sty
git mv src/olympcalc-analysis-series.sty      src/fastcalc-analysis-series.sty
git mv src/olympcalc-analysis-conic.sty       src/fastcalc-analysis-conic.sty
git mv src/olympcalc-analysis-numerics.sty    src/fastcalc-analysis-numerics.sty
```

#### Nhóm L5 – L6 (`src/` — 6 tệp)
```powershell
git mv src/olympcalc-exporter.sty         src/fastcalc-exporter.sty
git mv src/olympcalc-exporter-batch2.sty  src/fastcalc-exporter-batch2.sty
git mv src/olympcalc-exporter-batch3.sty  src/fastcalc-exporter-batch3.sty
git mv src/olympcalc-api.sty              src/fastcalc-api.sty
git mv src/olympcalc-user.sty             src/fastcalc-user.sty
git mv src/olympcalc.sty                  src/fastcalc.sty
```

#### Nhóm Drivers, Support, Docs, API & Examples (8 tệp)
```powershell
git mv drivers/olympcalc-tikz-driver.sty       drivers/fastcalc-tikz-driver.sty
git mv drivers/olympcalc-tkztab-driver.sty     drivers/fastcalc-tkztab-driver.sty
git mv drivers/olympcalc-projection-driver.sty drivers/fastcalc-projection-driver.sty
git mv drivers/olympcalc-json-driver.sty       drivers/fastcalc-json-driver.sty
git mv support/olympcalc-test.sty              support/fastcalc-test.sty
git mv docs/olympcalc-developer-reference.tex  docs/fastcalc-developer-reference.tex
git mv api/olympcalc-api-reference.md          api/fastcalc-api-reference.md
git mv examples/example-001_2026-11-17_olympcalc-calculus-showcase.tex examples/example-001_2026-11-17_fastcalc-calculus-showcase.tex
```

### 2.2. Dọn dẹp Sạch Vùng B (Generated Artifacts)

```powershell
# Xóa tệp tài liệu sinh tự động cũ (nếu được Git theo dõi dùng git rm, ngược lại dùng Remove-Item)
git rm -f --ignore-unmatch docs/olympcalc-generated.tex
Remove-Item -Force -ErrorAction SilentlyContinue docs/olympcalc-generated.tex

# Xóa toàn bộ thư mục build/ (183 tệp TDS cũ + build/olympcalc.tds.zip + tạm biên dịch)
Remove-Item -Recurse -Force -ErrorAction SilentlyContinue build
```

- [ ] **Checklist Nghiệm thu Giai đoạn 1:**
  - [ ] Đủ 37 tệp Vùng A đã đổi tên sang `fastcalc*` và được Git ghi nhận `renamed:`.
  - [ ] Không còn tệp nào mang tên `*olympcalc*` trong `src/`, `drivers/`, `support/`, `docs/`, `api/`, `examples/`.
  - [ ] `docs/olympcalc-generated.tex` và toàn bộ thư mục `build/` đã được xóa sạch.

---

## PHẦN 3: GIAI ĐOẠN 2 — CHUYỂN ĐỔI NỘI DUNG MÃ NGUỒN & CẤU HÌNH (DETERMINISTIC MULTI-PASS REPLACEMENT)

### 3.1. Pipeline Thay thế 4 Pass Phân biệt Hoa/Thường Bắt buộc

Mọi tệp trong **Vùng A** đều phải đi qua chính xác **4 Pass theo thứ tự từ đặc hiệu đến tổng quát**, tuyệt đối **không** dùng regex case-insensitive:

| Thứ tự | Chuỗi gốc (Exact Case) | Chuỗi đích (Exact Case) | Lý do thứ tự bắt buộc |
| :---: | :--- | :--- | :--- |
| **Pass 1** | `olympcalcTkzTab` | `fastcalcTkzTab` | Bảo vệ alias chữ thường kết hợp PascalCase (`tkztab-driver.sty:247`, `api-reference.md:985`) trước Pass 4. |
| **Pass 2** | `OlympCalc` | `FastCalc` | Chuyển đổi toàn bộ 43+ lệnh người dùng `\OlympCalc*` và tên thương hiệu `OlympCalc` (661 lần). |
| **Pass 3** | `OLYMPCALC` | `FASTCALC` | Chuyển đổi nhãn huy hiệu in hoa (`examples/example-001_*.tex:78`). |
| **Pass 4** | `olympcalc` | `fastcalc` | Chuyển đổi toàn bộ tên tệp nạp, `\ProvidesExplPackage`, `\RequirePackage`, `\lua_load_module:n`, biến/hàm `expl3`, khóa `l3keys`, module `l3msg`, bảng Lua `olympcalc`, `build.lua`, `scripts/*.lua`. |

### 3.2. Chia 5 Nhóm Thực thi Có Kiểm soát `git diff`

Có thể chạy cùng một script Python/Lua tất định (4-pass literal string replacement, giữ nguyên encoding UTF-8 và line ending) lần lượt trên 5 nhóm để kiểm tra `git diff` từng nhóm:

1. **Nhóm 2A — Hệ thống Build & Scripts (5 tệp):**
   - `build.lua` (`module = "fastcalc"`, `ctanpkg = "fastcalc"`, `checksuppfiles = {"fastcalc-test.sty"}`)
   - `scripts/layers.lua` (40 khóa `["fastcalc-*"] = <layer>`)
   - `scripts/gen-docs.lua` (regex `__fastcalc_ex_scal`, `__fastcalc_ex_req`, `\keys_define:nn { fastcalc / ... }`, đầu ra `docs/fastcalc-generated.tex`)
   - `scripts/lint-src.lua` (chú thích & kiểm tra DAG)
   - `scripts/release.lua` (cây `build/tds/.../fastcalc`, `fastcalc-developer-reference.tex`, `build/fastcalc.tds.zip`)
2. **Nhóm 2B — Lõi `expl3` & Lua (`src/` — 29 tệp):**
   - Toàn bộ `src/fastcalc-*.sty`, `src/fastcalc-kernel.lua`, `src/fastcalc-user.sty`, `src/fastcalc.sty`.
   - Kiểm tra đặc biệt `src/fastcalc-kernel.sty`: `\lua_load_module:n { fastcalc-kernel }` và `\lua_now:e { fastcalc.eval (...) }`.
   - Kiểm tra đặc biệt `src/fastcalc-user.sty`: giữ nguyên cấu trúc `\NewDocumentCommand \FastCalc*` (6 lệnh) và `\cs_new_protected:Npn \FastCalc*` (36 lệnh) + `\msg_redirect_module:nnn { fastcalc }`.
3. **Nhóm 2C — Bộ Driver & Test Helper (`drivers/` + `support/` — 5 tệp):**
   - `drivers/fastcalc-tikz-driver.sty`, `drivers/fastcalc-tkztab-driver.sty` (xác nhận cả `\FastCalcTkzTab` lẫn `\fastcalcTkzTab`), `drivers/fastcalc-projection-driver.sty`, `drivers/fastcalc-json-driver.sty`, `support/fastcalc-test.sty`.
4. **Nhóm 2D — Bộ Kiểm thử & Benchmark (`testfiles/*.lvt` + `bench/benchmark50.tex`):**
   - Lưu ý: **Chưa** thay thế mù quáng vào `testfiles/*.tlg` ở bước này nếu muốn xác minh nguyên bản bằng `l3build`, hoặc chạy 4-pass trên `.lvt` trước rồi xử lý 4 tệp `.tlg` ở Giai đoạn 3 (xem Phần 4.3).
   - `bench/benchmark50.tex`: `\usepackage{fastcalc}`.
5. **Nhóm 2E — Tài liệu & Ví dụ sống (`README.md`, `api/fastcalc-api-reference.md`, `docs/*.tex`, `examples/*.tex`):**
   - `README.md`, `api/fastcalc-api-reference.md`, `docs/fastcalc-developer-reference.tex` (xác nhận `\input{fastcalc-generated}`), `docs/demo-drivers.tex`, `docs/demo-user-api.tex`, `docs/benchmark.md`, `examples/example-001_2026-11-17_fastcalc-calculus-showcase.tex`.

### 3.3. Script Thay thế Tất định Mẫu (Chạy 1 lần cho Vùng A)

```lua
-- scripts/run-rename-pass.lua (script tạm thời, xóa sau khi chạy xong)
local targets = { ... } -- danh sách 75 tệp Vùng A (không gồm 4 tệp .tlg)
local passes = {
  { "olympcalcTkzTab", "fastcalcTkzTab" },
  { "OlympCalc",       "FastCalc" },
  { "OLYMPCALC",       "FASTCALC" },
  { "olympcalc",       "fastcalc" },
}
for _, path in ipairs(targets) do
  local f = assert(io.open(path, "rb"))
  local content = f:read("*a")
  f:close()
  local updated = content
  for _, p in ipairs(passes) do
    updated = updated:gsub(p[1], p[2])
  end
  if updated ~= content then
    local out = assert(io.open(path, "wb"))
    out:write(updated)
    out:close()
  end
end
```

- [ ] **Checklist Nghiệm thu Giai đoạn 2:**
  - [ ] Đã chạy đủ 4 Pass theo đúng thứ tự trên cả 5 nhóm (2A $\to$ 2E).
  - [ ] `git diff --stat` chỉ chạm tới các tệp thuộc Vùng A, tuyệt đối không chạm `design/`, `reviews/`, `plans/`.
  - [ ] Kiểm tra nhanh `git diff drivers/fastcalc-tkztab-driver.sty` thấy đúng `\FastCalcTkzTab` và `\fastcalcTkzTab`.

---

## PHẦN 4: GIAI ĐOẠN 3 — TÁI SINH TÀI LIỆU TỰ ĐỘNG & CHUẨN HÓA BỘ TEST `.tlg`

### 4.1. Kiểm tra Tĩnh & Cấu trúc DAG (`lint-src.lua`)

```powershell
lua scripts/lint-src.lua
```
- Yêu cầu đạt: **0 lỗi** về thứ tự nạp tầng DAG (`L0` $\to$ `L6`) và **0 vi phạm** lệnh hiển thị trong `src/`.

### 4.2. Tái sinh Tài liệu Tự động (`docs/fastcalc-generated.tex`)

```powershell
lua scripts/gen-docs.lua
```
- Xác nhận tệp mới `docs/fastcalc-generated.tex` được sinh thành công và không còn chứa bất kỳ định danh `olympcalc` nào.

### 4.3. Quy trình Xử lý 4 Tệp `.tlg` (Khắc phục Rủi ro Ngắt dòng 79 ký tự)

Theo `rev-004`, có **4 tệp `.tlg`** chứa log chuỗi `olympcalc`:
- `testfiles/test-api-batch1.tlg`
- `testfiles/test-api-batch2.tlg`
- `testfiles/test-api-batch3.tlg`
- `testfiles/test-user-api.tlg`

Vì `olympcalc` (9 ký tự) ngắn đi 1 ký tự khi thành `fastcalc` (8 ký tự), một số dòng log dài gần biên 79 ký tự của TeX sẽ thay đổi vị trí xuống dòng (`line-wrapping`). **Tuyệt đối không dùng regex thay thế mù quáng trên `.tlg`**; thực hiện quy trình 3 bước sau:

```powershell
# Bước 1: Chạy toàn bộ bộ kiểm thử để phát hiện chính xác các .tlg lệch log
l3build check

# Bước 2: Đối chiếu chi tiết từng dòng sai khác của 4 bài test bị ảnh hưởng
# (Kiểm tra xác nhận 100% sai khác chỉ đến từ 'olympcalc' -> 'fastcalc' và vị trí ngắt dòng 79 ký tự,
#  tuyệt đối KHÔNG có sai khác về giá trị số học, nghiệm, hay cấu trúc payload)
Get-Content build/test/test-api-batch1.tlg.diff  # (hoặc xem output diff của l3build check)

# Bước 3: Chỉ sau khi xác minh diff sạch 100%, cập nhật chuẩn .tlg bằng lệnh chính thức của l3build
l3build save test-api-batch1
l3build save test-api-batch2
l3build save test-api-batch3
l3build save test-user-api

# Bước 4: Chạy lại l3build check trên toàn bộ 29 bài test (cả 3 engine nếu build.lua cấu hình)
l3build check
```

- [ ] **Checklist Nghiệm thu Giai đoạn 3:**
  - [ ] `lua scripts/lint-src.lua` trả về exit code `0`.
  - [ ] `docs/fastcalc-generated.tex` được sinh mới và hợp lệ.
  - [ ] Toàn bộ 29/29 bài test trong `l3build check` đạt **PASS 100%**.

---

## PHẦN 5: GIAI ĐOẠN 4 — KIỂM TOÁN TÀN DƯ TUYỆT ĐỐI (ZERO-RESIDUE AUDIT)

Chạy truy vấn kiểm tra chéo **chỉ trên Vùng A + Vùng B** (loại trừ `.git/` và Vùng C lịch sử `design/`, `reviews/`, `plans/`):

```powershell
# 1. Kiểm tra tên tệp / thư mục còn sót 'olympcalc' (case-insensitive) ngoài Vùng C
Get-ChildItem -Recurse -Exclude .git |
  Where-Object { $_.FullName -notmatch '\\(design|reviews|plans|\.git)\\' -and $_.Name -match 'olympcalc' }

# 2. Kiểm tra nội dung còn sót 'olympcalc' (case-insensitive) trong toàn bộ Vùng A & docs/fastcalc-generated.tex
rg -n -i "olympcalc" src drivers support testfiles scripts docs api examples bench build.lua README.md
```

- **Tiêu chí bắt buộc (Zero-Tolerance):**
  - Lệnh #1 phải trả về **0 tệp / 0 thư mục**.
  - Lệnh #2 phải trả về **0 kết quả khớp** (tuyệt đối không còn `olympcalc`, `OlympCalc`, `olympCalc`, `OLYMPCALC` ở bất kỳ vị trí nào ngoài Vùng C lịch sử).

- [ ] **Checklist Nghiệm thu Giai đoạn 4:**
  - [ ] 0 tên tệp/thư mục chứa `olympcalc` ngoài Vùng C.
  - [ ] 0 dòng nội dung chứa `olympcalc` (case-insensitive) trong Vùng A và `docs/fastcalc-generated.tex`.

---

## PHẦN 6: GIAI ĐOẠN 5 — KIỂM THỬ BIÊN DỊCH TOÀN DIỆN & ĐÓNG GÓI BẢN PHÁT HÀNH (`build/`)

### 6.1. Chuỗi Lệnh Kiểm thử End-to-End

```powershell
# 1. Chạy lại bộ test chuẩn l3build trên các engine được cấu hình
l3build check

# 2. Biên dịch thực tế tài liệu tham chiếu, demo và ví dụ showcase
cd docs
pdflatex -interaction=nonstopmode fastcalc-developer-reference.tex
pdflatex -interaction=nonstopmode fastcalc-developer-reference.tex
pdflatex -interaction=nonstopmode demo-drivers.tex
pdflatex -interaction=nonstopmode demo-user-api.tex
cd ../examples
pdflatex -interaction=nonstopmode example-001_2026-11-17_fastcalc-calculus-showcase.tex
cd ../bench
lualatex -interaction=nonstopmode benchmark50.tex
cd ..
```

### 6.2. Tái sinh Cây TDS & Gói Nén Phát hành (`build/fastcalc.tds.zip`)

```powershell
# 3. Chạy script đóng gói TDS
lua scripts/release.lua

# 4. Kiểm tra cấu trúc bên trong gói zip và cây build/tds/
Get-ChildItem -Recurse build/tds | Where-Object { $_.Name -match 'olympcalc' }
# Kỳ vọng: 0 kết quả; toàn bộ nằm trong build/tds/{tex,doc,source}/latex/fastcalc/
# và tồn tại tệp build/fastcalc.tds.zip
```

- [ ] **Checklist Nghiệm thu Giai đoạn 5:**
  - [ ] Tất cả tài liệu `.tex` (reference, 2 demos, showcase, benchmark50) biên dịch thành công (exit code `0`, không có `! Undefined control sequence` hay `! LaTeX Error: File 'olympcalc...' not found`).
  - [ ] `build/tds/` chỉ có thư mục `fastcalc/` ở cả 3 nhánh `tex/`, `doc/`, `source/`.
  - [ ] `build/fastcalc.tds.zip` được tạo thành công và sạch hoàn toàn tên gói cũ.

---

## PHẦN 7: MA TRẬN KIỂM SOÁT RỦI RO & TIÊU CHÍ NGHIỆM THU CUỐI CÙNG (DEFINITION OF DONE)

| Mã Checkpoint | Giai đoạn | Hạng mục Kiểm tra | Điều kiện PASS (Bắt buộc) | Trạng thái |
| :---: | :---: | :--- | :--- | :---: |
| **CP-01** | Pre-Flight | Cô lập nhánh & mốc an toàn | Nhánh `refactor/rename-to-fastcalc` + tag `pre-fastcalc-rename` sẵn sàng | [ ] |
| **CP-02** | Giai đoạn 1 | Đổi tên tệp & dọn `build/` | Đủ 37 tệp Vùng A đổi sang `fastcalc*`; `build/` & `docs/olympcalc-generated.tex` đã xóa | [ ] |
| **CP-03** | Giai đoạn 2 | Thay thế 4 Pass phân biệt hoa/thường | `\fastcalcTkzTab`, `\FastCalc*`, `FASTCALC`, `fastcalc` khớp đúng 100%, không gãy casing | [ ] |
| **CP-04** | Giai đoạn 2 | Bảo toàn Vùng C lịch sử | `git diff -- design/ reviews/ plans/` rỗng (trừ `plan-003` mới tạo) | [ ] |
| **CP-05** | Giai đoạn 3 | Linter & Sinh tài liệu | `lua scripts/lint-src.lua` đạt PASS; `docs/fastcalc-generated.tex` sinh sạch | [ ] |
| **CP-06** | Giai đoạn 3 | Chuẩn hóa 4 tệp `.tlg` | Diff log chỉ do tên gói/ngắt dòng 79 ký tự; `l3build check` đạt 29/29 PASS | [ ] |
| **CP-07** | Giai đoạn 4 | Kiểm toán tàn dư Zero-Residue | `rg -n -i "olympcalc"` trên Vùng A + `docs/fastcalc-generated.tex` trả về **0 dòng** | [ ] |
| **CP-08** | Giai đoạn 5 | Biên dịch thực tế & Đóng gói TDS | Reference, demos, showcase, benchmark50 biên dịch sạch; `build/fastcalc.tds.zip` hợp lệ | [ ] |
