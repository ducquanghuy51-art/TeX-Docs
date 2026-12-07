# Quy tắc Chuẩn hóa Cấu trúc, Tài liệu `docs/` & Đặt tên cho Dự án `TeX-Compute Packages`

> **Mục đích:** Tài liệu chuẩn mực duy nhất dành cho AI Agent và cộng tác viên khi làm việc trên dự án tổng thể `TeX-Compute Packages/` cũng như các dự án con (`*Compute/`): tạo gói mới, thêm tính năng, viết tài liệu, thêm ví dụ hoặc kiểm thử.  
> **Trạng thái áp dụng:** Quy định cho dự án tổng thể và toàn bộ 9 dự án con (`FuncCompute`, `GeoCompute`, `GraphCompute`, `LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `StatCompute`, `TrigCompute`), cập nhật từ mốc `v100-converged` (2026-11-29) sang chuẩn thư mục `docs/` (2026-12-02).

---

## 1. Phân cấp Dự án Tổng thể & Dự án Con

- **Dự án tổng thể (Workspace Root — `TeX-Compute Packages/`):**
  - Chứa cấu hình quy tắc chung cho AI (`AGENTS.md`, `.agents/rules/`), tài liệu chung trong `docs/` (`docs/design/`, `docs/plans/`, `docs/reviews/`), cấu hình Git/Submodule (`.gitignore`, `.gitmodules`), và thư mục lưu trữ dự phòng `_backups/` (chỉ đọc/lưu trữ, không sửa đổi trực tiếp).
- **Dự án con (`<PkgName>Compute/`):**
  - Gồm 9 gói LaTeX độc lập: `FuncCompute`, `GeoCompute`, `GraphCompute`, `LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `StatCompute`, `TrigCompute`.
  - Cả 9 gói đều là repo Git submodule độc lập, nên mỗi gói có tệp `AGENTS.md` riêng ở gốc gói để AI luôn nạp được quy tắc ngay cả khi mở trực tiếp từng gói.

---

## 2. Quy tắc Tổ chức Tài liệu trong `docs/` (Dự án tổng thể & Dự án con)

Tất cả tài liệu thiết kế, kế hoạch và đánh giá của dự án tổng thể — và theo chuẩn tương tự cho các dự án con — được tổ chức thống nhất trong thư mục `docs/`:

```text
docs/
├── README.md                  # (Khuyến nghị) Chỉ mục tổng hợp tài liệu trong docs/
├── design/                    # Lưu đặc tả thiết kế, kiến trúc, quy chuẩn cấu trúc
├── plans/                     # Lưu kế hoạch triển khai, lộ trình thực thi
└── reviews/                   # Lưu báo cáo rà soát, kiểm toán, đánh giá
```

*(Với các dự án con, các thư mục con khác trong `docs/` hoặc tài liệu tham chiếu/hướng dẫn như `api/`, `manuals/` tuân theo bảng định tuyến ở Mục 3 & ghi chú chuyển tiếp ở Mục 2.2.)*

### 2.1 Quy tắc đặt tên tệp trong `docs/`

Mọi tệp tài liệu trong `docs/design/`, `docs/plans/`, `docs/reviews/` bắt buộc tuân theo định dạng:

```text
<tiền-tố>-<STT>_<YYYY-MM-DD>_<nội-dung-ngắn-không-dấu>.md
```

Trong đó:
- **Tiền tố (`<tiền-tố>`):**
  - Trong `docs/design/`: `design` → ví dụ `design-000_2026-12-02_package-structure-rules.md`, `design-001_2026-12-02_kien-truc-backend.md`
  - Trong `docs/plans/`: `plan` → ví dụ `plan-001_2026-12-02_chuan-hoa-tai-lieu.md`
  - Trong `docs/reviews/`: `rev` → ví dụ `rev-001_2026-12-02_danh-gia-cau-truc.md` (hoặc `rev-001_2026-12-02_for-plan-001_<mo-ta>.md` khi rà soát gắn với một plan cụ thể)
- **Số thứ tự (`<STT>`):** Số nguyên tăng dần trong từng thư mục con, định dạng 3 chữ số (`001`, `002`, ...; riêng `000` dành cho tài liệu quy tắc/chuẩn gốc).
- **Ngày (`<YYYY-MM-DD>`):** Ngày tạo hoặc cập nhật mốc tài liệu theo chuẩn ISO-8601.
- **Nội dung (`<nội-dung-ngắn-không-dấu>`):** Chữ thường (`lowercase`), tiếng Việt không dấu hoặc tiếng Anh, phân tách từ bằng dấu gạch ngang `-`.
- **Dấu phân tách bắt buộc:** Dùng `-` giữa `<tiền-tố>` và `<STT>` cũng như giữa các từ trong `<nội-dung>`; dùng `_` để phân tách 3 thành phần (`<tiền-tố>-<STT>`, `<YYYY-MM-DD>`, `<nội-dung>`).

### 2.2 Ghi chú chuyển tiếp đối với dữ liệu hiện có

- Toàn bộ tài liệu cấp dự án tổng thể (`design/`, `plans/` cũ ở gốc) đã được chuyển vào `docs/{design,plans,reviews}/`; riêng tại 9 dự án con các tài liệu cũ từ giai đoạn `v100-converged` hiện vẫn đang nằm ở `design/`, `plans/`, `reviews/` ở cấp 1 (trong đó `gate/check.py` của 9 gói hiện đang kiểm tra `plans/` ở cấp 1).
- Quy tắc `docs/` là chuẩn mục tiêu thống nhất cho tài liệu mới và các lần chuẩn hóa tiếp theo; **không tự ý di chuyển hàng loạt** các thư mục `design/`, `plans/`, `reviews/` cũ trong 9 gói con khi chưa có yêu cầu migration và chưa cập nhật đồng bộ `gate/check.py` / `scripts/release.lua`.

---

## 3. Cấu trúc Chuẩn của một Dự án con `<PkgName>Compute`

### 3.1 Cấu trúc tệp gốc và thư mục cấp 1

Mỗi gói `<PkgName>Compute/` giữ bộ tệp gốc quản trị gói chuẩn mực (cộng ngoại lệ tệp cấu hình AI Agent `AGENTS.md` hoặc `.agents/` đối với các gói có repo `.git` riêng):

```text
<PkgName>Compute/
├── .gitignore                 # Bỏ qua artifacts LaTeX, build/, __pycache__/, /*.pdf
├── AGENTS.md                  # (Chỉ khi gói có .git riêng) Trỏ quy tắc từ dự án tổng thể
├── build.lua                  # Cấu hình l3build (sourcefiledir = "src", testfiledir = "testfiles")
├── CHANGELOG.md               # Lịch sử thay đổi theo Keep a Changelog
├── LICENSE                    # CC0 1.0 Universal
├── README.md                  # Giới thiệu gói, cách nạp, liên kết tài liệu
│
├── src/                       # Mã nguồn lõi (.sty, .code.tex, .lua) & entry-point <pkg>.sty
├── drivers/                   # Tầng trình bày tách rời (TikZ, bảng biểu, đề thi)
├── tests/                     # Kiểm thử biên dịch tự do (.tex), benchmark (tests/bench/), visual baseline
├── testfiles/                 # Kiểm thử hồi quy l3build (*.lvt + *.tlg)
├── qa/                        # Script kiểm tra tự động (qa.py, lint_dag.py, golden/)
├── examples/                  # Ví dụ chuẩn: common/ + example-NN_YYYY-MM-DD_<mo-ta>/
├── api/                       # Tài liệu tham chiếu API (chỉ .md / .tex tài liệu, kèm api/README.md)
├── manuals/                   # Sổ tay hướng dẫn người dùng (.md, .tex, .pdf phát hành)
├── docs/                      # Tài liệu quản trị/kiến trúc chuẩn mới: design/, plans/, reviews/
│   ├── design/                # Đặc tả kiến trúc (design-NNN_YYYY-MM-DD_<mo-ta>.md)
│   ├── plans/                 # Kế hoạch triển khai (plan-NNN_YYYY-MM-DD_<mo-ta>.md)
│   └── reviews/               # Báo cáo rà soát / đánh giá (rev-NNN_YYYY-MM-DD_<mo-ta>.md)
├── scripts/                   # Script build, sinh tài liệu, lint (Lua / Python)
├── support/                   # Tệp phụ trợ test/doc (*-test.sty, style-package.tex)
├── gate/                      # Cổng kiểm tra trước release (check.py, check.sh, L*.ok)
└── build/                     # Đầu ra build (gitignore: test/, result/, local/, unpacked/, distrib/)
```

*(Lưu ý chuyển tiếp: Trong giai đoạn chưa migration đồng bộ, các gói hiện vẫn có `design/`, `plans/`, `reviews/` ở cấp 1 để đáp ứng `gate/check.py` hiện hành.)*

### 3.2 Bảng định tuyến: File nào đặt vào thư mục nào?

| Loại tệp | Thư mục đích | Ví dụ cụ thể |
|---|---|---|
| Tệp quản trị gói | **Gốc gói** (5 tệp chuẩn, cộng `AGENTS.md` nếu có `.git` riêng) | `.gitignore`, `build.lua`, `CHANGELOG.md`, `LICENSE`, `README.md` |
| Entry-point `.sty` & mô-đun tính toán lõi (`kernel`, `parser`, `store`, `solver`, `access`, `msg`) | `src/` | `src/<pkg>.sty`, `src/<pkg>-kernel.code.tex` |
| Tầng trình bày (TikZ, theme, bảng biến thiên/giá trị, định dạng đề thi `exam`) | `drivers/` | `drivers/<pkg>-tikz-driver.sty`, `drivers/<pkg>-exam.sty` |
| Kiểm thử `l3build` (`regression-test.tex`) | `testfiles/` | `testfiles/<pkg>-000-smoke.lvt`, `testfiles/<pkg>-000-smoke.tlg` |
| Kiểm thử `.tex` biên dịch tự do, `smoke.tex`, phase tests | `tests/` | `tests/smoke.tex`, `tests/T-01-ratpi.tex` |
| Kiểm thử hiệu năng (benchmark) | `tests/bench/` | `tests/bench/benchmark50.tex`, `tests/bench/bench.py` |
| Ảnh chuẩn kiểm thử trực quan (visual regression) | `tests/visual/baseline/<engine>/<dpi>/` | `tests/visual/baseline/pdflatex/150/...png` |
| Runner QA & kiểm tra kiến trúc / DAG | `qa/` | `qa/qa.py`, `qa/lint_dag.py` |
| Style phụ trợ cho test hoặc biên dịch manual | `support/` | `support/<pkg>-test.sty`, `support/style-package.tex` |
| Script tự động hóa (assemble, gen-docs, lint Lua/Python) | `scripts/` | `scripts/lint-src.lua`, `scripts/assemble.lua` |
| Cổng kiểm tra trước khi commit/release | `gate/` | `gate/check.py`, `gate/check.sh` |
| Ví dụ minh họa kèm PDF biên dịch | `examples/example-NN_YYYY-MM-DD_<mo-ta>/` | `examples/example-01_2026-11-22_.../example-01_...tex` & `.pdf` |
| Macro / theme dùng chung cho các ví dụ | `examples/common/` | `examples/common/showcase.sty`, `examples/common/<prefix>-example-showcase.sty` |
| Mục lục & tài liệu tham chiếu API | `api/` | `api/README.md`, `api/<pkg>-api-reference.md` |
| Sổ tay hướng dẫn, PDF hướng dẫn phát hành | `manuals/` | `manuals/manual-01_YYYY-MM-DD_<mo-ta>.md`, `manuals/<pkg>-manual.tex/.pdf` |
| Đặc tả thiết kế kiến trúc | `docs/design/` *(hoặc `design/` trước migration)* | `docs/design/design-001_YYYY-MM-DD_<mo-ta>.md` |
| Kế hoạch thực hiện | `docs/plans/` *(hoặc `plans/` trước migration)* | `docs/plans/plan-001_YYYY-MM-DD_<mo-ta>.md` |
| Báo cáo rà soát, kiểm toán, đánh giá | `docs/reviews/` *(hoặc `reviews/` trước migration)* | `docs/reviews/rev-001_YYYY-MM-DD_<mo-ta>.md` |
| Đầu ra build tạm & gói phân phối CTAN/TDS | `build/` *(không commit)* | `build/test/`, `build/distrib/` |

---

## 4. Quy tắc Đặt tên Bắt buộc khác

### 4.1 Tên gói và tệp mã nguồn
- Toàn bộ tên tệp dùng **chữ thường** (`lowercase`, phân tách bằng dấu gạch ngang `-`): `<pkg>.sty`, `<pkg>-<module>.sty` hoặc `<pkg>-<module>.code.tex`.
- **Không** đặt hai tệp chỉ khác hoa/thường trong cùng thư mục (tránh xung đột trên Windows NTFS).

### 4.2 Tên tài liệu tham chiếu & sổ tay (`api/`, `manuals/`)
- `manuals/`: `manual-NN_YYYY-MM-DD_<mo-ta-khong-dau>.md` (hoặc `man-NNN_...`, `<pkg>-manual.tex/.pdf`).
- `api/`: `api/README.md`, `api-NNN_<mo-ta>.md` hoặc `<pkg>-api-reference.md`.

### 4.3 Tên thư mục và tệp trong `examples/`
- Thư mục con (đánh số **2 chữ số** `01`–`99`):
  ```text
  examples/example-NN_YYYY-MM-DD_<mo-ta-khong-dau>/
  ```
- Tệp `.tex` và `.pdf` chính bên trong **trùng tên với thư mục** (hoặc giữ stem ổn định nếu gắn với `qa/golden/`).
- Tài nguyên dùng chung đặt trong `examples/common/`.

### 4.4 Tên tệp kiểm thử `l3build` (`testfiles/`)
- Định dạng: `<pkg>-NNN-<mo-ta>.lvt` kèm file chuẩn `<pkg>-NNN-<mo-ta>.tlg` (tạo bằng `l3build save <ten>`).

---

## 5. Các điều CẤM tuyệt đối (Hard Rules cho AI)

1. **KHÔNG thêm tệp hay thư mục ngoài chuẩn ở gốc gói:** Gốc gói chỉ dùng đúng 5 tệp quản trị gói (cộng `AGENTS.md`/`.agents/` nếu là repo `.git` độc lập) và các thư mục chuẩn liệt kê ở Mục 3.1. Không tạo `bench/`, `tools/`, `src-draw/`, `core/`, `module1/`, `evaluation/`, `attic/` ở cấp 1.
2. **KHÔNG đặt tài liệu thiết kế/kế hoạch/đánh giá mới ngoài chuẩn:** Ở dự án tổng thể phải đặt vào `docs/{design,plans,reviews}/` đúng quy ước `<tiền-tố>-<STT>_<YYYY-MM-DD>_<nội-dung>.md`.
3. **KHÔNG dùng đường dẫn tương đối `src/` khi nạp mô-đun:** Cấm `\file_input:n { src/... }`. Phải nạp phẳng (`\RequirePackage{<pkg>-...}` hoặc `\file_input:n { <pkg>-....code.tex }`) để `l3build check` và `l3build install` hoạt động độc lập.
4. **KHÔNG trộn mã trình bày vào `src/`:** Lệnh TikZ, `\textbf`, màu sắc, bảng biểu sư phạm, macro đề thi phải đặt trong `drivers/`, không đặt trong `src/`.
5. **KHÔNG đặt mã nguồn `.sty`/`.code.tex` hoặc tệp `.log`/`.aux` vào `api/`:** `api/` chỉ chứa tài liệu tham chiếu.
6. **KHÔNG commit artifacts biên dịch:** Không commit `*.aux`, `*.log`, `*.out`, `*.toc`, `*.listing`, `texput.log`, `build/`, `__pycache__/`. (PDF trong `examples/` và `manuals/` là sản phẩm đầu ra được phép giữ theo `.gitignore` từng gói).
7. **KHÔNG sửa trực tiếp tệp sinh tự động:** Nếu gói dùng assembler (`GeoCompute/scripts/assemble.lua`, `FuncCompute/scripts/gen-docs.lua`), phải sửa tệp nguồn trong `src/` rồi chạy script sinh lại.
8. **KHÔNG tự tạo driver/test giả:** Nếu chưa có nội dung thực tế, chỉ tạo `README.md` mô tả lộ trình hoặc báo cáo thiếu sót cho người dùng.

---

## 6. Checklist Kiểm chứng Bắt buộc trước khi Kết thúc Công việc

Sau khi thêm hoặc sửa tệp trong một gói `<Pkg>`, AI phải kiểm tra lần lượt:

1. **Cấu trúc gốc & định tuyến:** Gốc `<Pkg>/` đúng chuẩn tệp và thư mục; mọi tệp mới nằm đúng thư mục và đúng quy tắc đặt tên.
2. **Cổng kiểm tra (`gate`):** Chạy `python <Pkg>/gate/check.py` → `exit 0`.
3. **Kiểm tra kiến trúc (`lint_dag`):** Nếu có `qa/lint_dag.py`, chạy `python <Pkg>/qa/lint_dag.py` → `exit 0`.
4. **Kiểm thử hồi quy (`l3build`):** Nếu có chỉnh sửa mã nguồn/driver/testfile, chạy `l3build check` trong `<Pkg>/` → `All checks passed`.
5. **Kiểm thử biên dịch (`qa.py`):** Nếu thêm/sửa tệp `.tex` trong `tests/` hoặc `examples/`, chạy `python <Pkg>/qa/qa.py` (hoặc `--pattern <file>`) kiểm tra pass trên `pdflatex`, `xelatex`, `lualatex`.
6. **Cập nhật tài liệu đi kèm:** Cập nhật `<Pkg>/CHANGELOG.md` (mục `[Unreleased]`), `<Pkg>/api/README.md` (nếu thêm tài liệu API), hoặc `<Pkg>/examples/README.md` (nếu thêm ví dụ).
