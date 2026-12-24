# Plan 011: Chuyển đổi 100% dự án sang vận hành trên Cloud & Antigravity Mobile

> Ngày: 2026-12-24.
> Mục tiêu: Toàn bộ việc phát triển, kiểm thử CI, đọc báo cáo lỗi, và xem PDF/PNG render của `TeX Docs` (đặc biệt là `TeX-Compute Library` theo [plan-010](plan-010_rebuild.md)) chạy **100% trên cloud, miễn phí (\$0)**, điều khiển trọn vẹn qua **Antigravity Mobile** mà không cần bật PC.

---

## 1. Những gì đạt được sau khi hoàn thành

1. **Tắt PC hoàn toàn, điều khiển 100% từ Antigravity Mobile (\$0):**
   - Mọi phiên làm việc (`R2-10`, `R2-13`, …) chạy trên **Antigravity Remote Agents** (cloud sandbox Linux của Google, hỗ trợ gói Free) kết nối trực tiếp repo GitHub `ducquanghuy51-art/TeX-Docs`.
   - Giao việc từ điện thoại, khóa màn hình, nhận thông báo khi agent xong hoặc cần duyệt.
2. **Xem trực tiếp mọi file PDF & ảnh render trên điện thoại (không cần tải `.zip`):**
   - Tự động theo từng thẻ CI (`*-rest-latest`): PDF tài liệu từ `l3build doc` (ví dụ `tccore.pdf`) và ảnh `.png` từ `images.py` được:
     - Đẩy lên `origin/ci-report:previews/<nhánh>/<gói>/` kèm mục lục `previews/README.md` để bấm xem trực tiếp trên GitHub Mobile / trình duyệt điện thoại.
     - Đồng thời lưu thành **GitHub Actions Artifact** (`retention-days: 14`).
   - Biên dịch mọi tệp `.tex` tùy ý bằng workflow `.github/workflows/render-pdf.yml`: nhập đường dẫn `.tex` và engine (`pdflatex`/`xelatex`/`lualatex`), cloud tự cài `TeX-Compute Library`, biên dịch PDF + xuất ảnh PNG từng trang (`pdftoppm -png -r 150`), upload Artifact và đẩy lên `ci-report:previews/manual/<tên>/`.
3. **Agent trên cloud tự đọc được 100% lỗi CI (không cần chụp màn hình):**
   - Ngoài `tools`, `perf`, và 4 job `full`, cả job **`fast`** khi lỗi cũng ghi log vào `origin/ci-report:reports/<nhánh>/fast.txt`.
4. **Chấm dứt lỗi Windows (LF/CRLF & `.git/index.lock`):**
   - Tệp `.gitattributes` chuẩn hóa LF ở thư mục gốc (`* text=auto eol=lf`), riêng `*.ps1`, `*.bat`, `*.cmd` giữ `eol=crlf`, tệp nhị phân (`*.pdf`, `*.png`, `*.jpg`, `*.jpeg`, `*.gif`, `*.zip`) đánh dấu `binary`.
   - Tài liệu `plan-010_rebuild.md` và `AGENTS.md` bổ sung hướng dẫn đường dẫn worktree Linux (`/tmp/w/<mã thẻ>`).

---

## 2. Năm bước triển khai kỹ thuật

1. **Bước 1 · Tạo `.gitattributes` ở gốc repo**
   - Chuẩn hóa LF/CRLF và nhị phân; làm sạch 7 tệp sinh tự động trong `core/` đang bị lệch LF/CRLF.
2. **Bước 2 · Nâng cấp `.github/scripts/report.sh` và `.github/workflows/tc-library.yml`**
   - `report.sh`: hỗ trợ `PREVIEW_DIR`, sao chép PDF/PNG vào `ci-report:previews/<nhánh>/`, cập nhật `previews/README.md`, và ghi link xem trực tiếp vào `$GITHUB_STEP_SUMMARY`.
   - `tc-library.yml`:
     - Thêm `.github/scripts/**` vào `on.push.paths`.
     - Job `fast`: thêm `permissions: contents: write`, lưu log `$RUNNER_TEMP/fast.txt`, báo cáo vào `ci-report` khi `failure()`.
     - Job `full` (`matrix.part == 'rest'` và `matrix.texlive == 'latest'`): gom `build/doc/*.pdf` và `build/**/*.png` vào `$RUNNER_TEMP/preview/<gói>/`, upload Artifact (`retention-days: 14`), truyền `PREVIEW_DIR` cho `report.sh`.
3. **Bước 3 · Tạo `.github/workflows/render-pdf.yml`**
   - Workflow `workflow_dispatch` với 3 input: `tex_path`, `engine`, `install_library` (mặc định `true`).
   - Cài TeX Live + `poppler-utils`, tùy chọn cài `core` và các gói có `package.toml` vào `TEXMFHOME`, biên dịch 2 lần, xuất PNG từng trang, upload Artifact và đẩy lên `ci-report:previews/manual/<tên>/`.
4. **Bước 4 · Cập nhật `docs/plans/plan-010_rebuild.md` và `AGENTS.md`**
   - Bổ sung hướng dẫn worktree Linux `/tmp/w/<mã thẻ>`, danh sách job ghi vào `ci-report` (bao gồm `fast`), cách xem PDF preview và gọi `render-pdf.yml`.
5. **Bước 5 · Kiểm chứng toàn diện trước khi bàn giao**
   - Kiểm tra LF (không có `\r\n`) trong 3 tệp `.sh`/`.yml`, kiểm tra cú pháp YAML, chạy `check.py fast` (0 lỗi), commit & push lên `rebuild`.
   - Xác nhận 100% job trên `origin/ci-report:reports/rebuild/` đều `status: success` cho đúng sha vừa push.
   - Xác nhận `origin/ci-report:previews/rebuild/core/tccore.pdf` tồn tại, dung lượng > 0 byte, và có trong `previews/README.md`.

---

## 3. Kiểm kê dữ liệu trên PC (2026-12-24)

| Hạng mục | Trạng thái | Ghi chú |
| :--- | :--- | :--- |
| `TeX Packages/TeX-Compute Library/` | Đã lên GitHub | Nhánh `rebuild` sạch, toàn bộ mã nguồn & lịch sử |
| `TeX Editor/`, `TeX-Style Packages/`, `docs/`, `scripts/`, `.github/` | Đã lên GitHub | Đồng bộ qua monorepo `TeX-Docs` |
| `TeX Trade App/` | Ngoại lệ (`.gitignore`) | Repo Git độc lập; nếu cần dùng trên cloud thì push repo riêng của nó lên GitHub |
| `TeX Packages/TeX-Style Packages/Library/reference/` | Ngoại lệ (`.gitignore`) | Ảnh tham khảo của thư viện style cũ; không ảnh hưởng `plan-010` |
| `target/`, `dist/`, `node_modules/`, `build/`, `__pycache__/` | Không cần sao lưu | Tệp build tạm, tự sinh lại khi cần |

---

## 4. Ba thao tác duy nhất bạn cần làm trên điện thoại

1. Mở **Antigravity Mobile** (Android / iOS) → đăng nhập tài khoản Google → bật **Remote Agents** (chế độ Cloud sandbox, *không* chọn Remote Control) và liên kết GitHub OAuth với repo `ducquanghuy51-art/TeX-Docs`, nhánh `rebuild`.
2. Bật thông báo (Push Notifications) cho Antigravity Mobile để nhận báo khi agent xong thẻ hoặc cần duyệt.
3. Mở link `tccore.pdf` trong `origin/ci-report:previews/rebuild/core/tccore.pdf` (hoặc `previews/README.md`) ngay trên điện thoại để xác nhận xem PDF mượt mà trước khi tắt PC.
