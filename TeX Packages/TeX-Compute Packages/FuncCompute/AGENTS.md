# Quy tắc Dự án con `FuncCompute`

`FuncCompute` là một dự án con thuộc dự án tổng thể `TeX-Compute Packages`. Khi làm việc trong thư mục này, bắt buộc tuân thủ quy chuẩn tổng thể tại `../AGENTS.md` và `../docs/design/design-000_2026-12-02_package-structure-rules.md`.

## Tóm tắt Quy tắc Bắt buộc cho `FuncCompute`

1. **Tổ chức tài liệu `docs/` & đặt tên:**
   - Quy chuẩn mục tiêu cho tài liệu thiết kế, kế hoạch, đánh giá là thư mục `docs/` với `docs/design/`, `docs/plans/`, `docs/reviews/`.
   - Đặt tên tệp theo định dạng `<tiền-tố>-<STT>_<YYYY-MM-DD>_<nội-dung-ngắn-không-dấu>.md` với tiền tố `design-`, `plan-`, `rev-` (`STT` 3 chữ số, ngày ISO-8601, nội dung chữ thường không dấu nối bằng `-`).
   - *Lưu ý chuyển tiếp:* Hiện tại `gate/check.py` vẫn kiểm tra `plans/` ở cấp 1 cùng `design/`, `reviews/` cũ; không tự ý di chuyển hàng loạt các thư mục cũ này nếu chưa cập nhật đồng bộ `gate/check.py` và `scripts/release.lua`.

2. **Cấu trúc & định tuyến tệp:**
   - Gốc gói chỉ gồm 5 tệp quản trị (`.gitignore`, `build.lua`, `CHANGELOG.md`, `LICENSE`, `README.md`) và `AGENTS.md` này (gói nằm trong monorepo `TeX Docs`, không phải submodule).
   - Mã nguồn lõi đặt ở `src/`, tầng trình bày ở `drivers/`, kiểm thử `l3build` ở `testfiles/`, kiểm thử tự do ở `tests/`, ví dụ ở `examples/example-NN_YYYY-MM-DD_<mo-ta>/`, tham chiếu ở `api/`, hướng dẫn ở `manuals/`, script ở `scripts/`, phụ trợ ở `support/`, QA ở `qa/`, cổng kiểm tra ở `gate/`.

3. **Các điều CẤM tuyệt đối:**
   - Không tạo thư mục/tệp ngoài chuẩn ở gốc gói; không đặt hai tệp chỉ khác hoa/thường trong cùng thư mục.
   - Không dùng `\file_input:n { src/... }` (phải nạp phẳng); không trộn mã trình bày TikZ/`\textbf`/màu sắc vào `src/`.
   - Không sửa trực tiếp tệp sinh tự động — nếu có thay đổi nguồn, sửa trong `src/` rồi chạy lại `scripts/gen-docs.lua` (hoặc script tương ứng).
   - Không commit artifacts biên dịch (`*.aux`, `*.log`, `build/`, `__pycache__/`).

4. **Kiểm chứng bắt buộc trước khi kết thúc:**
   - `python gate/check.py` → `exit 0`
   - Nếu có `qa/lint_dag.py`: `python qa/lint_dag.py` → `exit 0`
   - Nếu sửa mã nguồn/driver/testfile: `l3build check` → `All checks passed`
   - Nếu sửa `.tex` trong `tests/` hoặc `examples/`: `python qa/qa.py`
   - Cập nhật `CHANGELOG.md` (`[Unreleased]`) và `README.md` liên quan.
