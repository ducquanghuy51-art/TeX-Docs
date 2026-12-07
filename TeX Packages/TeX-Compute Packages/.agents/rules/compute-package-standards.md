---
trigger: always_on
description: Quy chuẩn cấu trúc gói *Compute, định tuyến tệp, điều cấm tuyệt đối và checklist kiểm chứng (từ design-000)
---

# Quy chuẩn Cấu trúc & Kỹ thuật cho Các Dự án con `*Compute`

Chi tiết đầy đủ xem tại `docs/design/design-000_2026-12-02_package-structure-rules.md`.

1. **Cấu trúc chuẩn của mỗi gói `<PkgName>Compute/`:**
   - **Tệp gốc:** Đúng 5 tệp quản trị gói (`.gitignore`, `build.lua`, `CHANGELOG.md`, `LICENSE`, `README.md`), cộng ngoại lệ `AGENTS.md` (hoặc `.agents/`) cho từng repo `.git` độc lập (`*Compute/`).
   - **Thư mục chuẩn:**
     - `src/` — Mã nguồn lõi (`.sty`, `.code.tex`, `.lua`) & entry-point `<pkg>.sty`.
     - `drivers/` — Tầng trình bày tách rời (TikZ, bảng biểu, đề thi).
     - `tests/` — Kiểm thử biên dịch tự do (`.tex`), `tests/bench/`, `tests/visual/baseline/<engine>/<dpi>/`.
     - `testfiles/` — Kiểm thử hồi quy `l3build` (`<pkg>-NNN-<mo-ta>.lvt` + `.tlg`).
     - `qa/` — Script kiểm tra tự động (`qa.py`, `lint_dag.py`, `golden/`).
     - `examples/` — `common/` + `example-NN_YYYY-MM-DD_<mo-ta-khong-dau>/` (tệp `.tex`/`.pdf` chính trùng tên thư mục).
     - `api/` — Tài liệu tham chiếu API (chỉ `.md`/`.tex`, kèm `api/README.md`).
     - `manuals/` — Sổ tay hướng dẫn người dùng (`manual-NN_YYYY-MM-DD_<mo-ta>.md`, `.tex`, `.pdf`).
     - `docs/` — Tài liệu quản trị/kiến trúc chuẩn (`docs/design/`, `docs/plans/`, `docs/reviews/`). *(Trong giai đoạn chưa migration đồng bộ, `design/`, `plans/`, `reviews/` cũ ở cấp 1 vẫn tồn tại để qua `gate/check.py`.)*
     - `scripts/` — Script build, sinh tài liệu, lint (Lua/Python).
     - `support/` — Tệp phụ trợ test/doc (`*-test.sty`, `style-package.tex`).
     - `gate/` — Cổng kiểm tra trước release (`check.py`, `check.sh`, `L*.ok`).
     - `build/` — Đầu ra build tạm (gitignore).

2. **Quy tắc đặt tên mã nguồn:**
   - Dùng **chữ thường** (`lowercase`), phân tách bằng `-` (`<pkg>.sty`, `<pkg>-<module>.code.tex`).
   - Tuyệt đối **không** tạo hai tệp chỉ khác hoa/thường trong cùng thư mục (xung đột Windows NTFS).

3. **Các điều CẤM tuyệt đối (Hard Rules):**
   - **KHÔNG** thêm tệp/thư mục ngoài chuẩn ở gốc gói (`bench/`, `tools/`, `src-draw/`, `core/`, `module1/`, `evaluation/`, `attic/`).
   - **KHÔNG** dùng đường dẫn tương đối `src/` khi nạp mô-đun (`\file_input:n { src/... }`); phải nạp phẳng để `l3build` hoạt động độc lập.
   - **KHÔNG** trộn mã trình bày (TikZ, `\textbf`, màu sắc, bảng biểu sư phạm, macro đề thi) vào `src/` — phải đặt trong `drivers/`.
   - **KHÔNG** đặt mã nguồn `.sty`/`.code.tex` hay `.log`/`.aux` vào `api/`.
   - **KHÔNG** commit artifacts biên dịch (`*.aux`, `*.log`, `*.out`, `*.toc`, `*.listing`, `texput.log`, `build/`, `__pycache__/`).
   - **KHÔNG** sửa trực tiếp tệp sinh tự động (như kết quả của `assemble.lua`, `gen-docs.lua`); phải sửa nguồn trong `src/` và chạy lại script.
   - **KHÔNG** tự tạo driver/test giả khi chưa có nội dung thực tế.

4. **Checklist kiểm chứng bắt buộc trước khi kết thúc công việc trên gói `<Pkg>`:**
   1. Kiểm tra gốc gói & định tuyến tệp/tên tệp đúng chuẩn.
   2. Chạy `python <Pkg>/gate/check.py` → `exit 0`.
   3. Nếu có `qa/lint_dag.py`: chạy `python <Pkg>/qa/lint_dag.py` → `exit 0`.
   4. Nếu sửa mã nguồn/driver/testfile: chạy `l3build check` trong `<Pkg>/` → `All checks passed`.
   5. Nếu thêm/sửa `.tex` trong `tests/` hoặc `examples/`: chạy `python <Pkg>/qa/qa.py` kiểm tra pass trên `pdflatex`, `xelatex`, `lualatex`.
   6. Cập nhật `<Pkg>/CHANGELOG.md` (`[Unreleased]`), `<Pkg>/api/README.md` hoặc `<Pkg>/examples/README.md` nếu liên quan.
