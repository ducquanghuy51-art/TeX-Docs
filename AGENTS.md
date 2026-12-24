# Quy tắc Workspace `TeX Docs`

Tài liệu này quy định nguyên tắc phối hợp ở cấp workspace gốc `TeX Docs/`. Khi làm việc sâu bên trong từng dự án con, bắt buộc tuân thủ thêm `AGENTS.md` của dự án đó:
- Trình soạn thảo: [`TeX Editor/AGENTS.md`](TeX%20Editor/AGENTS.md)
- Nhóm gói tính toán: [`TeX Packages/TeX-Compute Packages/AGENTS.md`](TeX%20Packages/TeX-Compute%20Packages/AGENTS.md)

> **Đang xây lại `TeX-Compute Library` (mọi agent, mọi công cụ).**
> - Mọi việc về thư viện tính toán, và mọi yêu cầu kiểu "làm tiếp plan-010", "xây lại các gói compute": đọc mục 0 của [`docs/plans/plan-010_rebuild.md`](docs/plans/plan-010_rebuild.md), rồi làm theo mục 0.0.
> - Tiến độ nằm ở [`docs/plans/plan-010/status.md`](docs/plans/plan-010/status.md).
> - Không chạy test ở máy này: mọi test chạy trên GitHub Actions (plan-010, luật 5).
> - Trả lời người dùng bằng tiếng Việt.

---

## 1. Cấu trúc Git Monorepo `TeX Docs`

1. **Một Git repo duy nhất tại thư mục gốc `TeX Docs/`**: Quản lý thống nhất toàn bộ `TeX Editor/`, `TeX Packages/` (`TeX-Compute Packages`, `TeX-Style Packages`), `scripts/`, và `docs/`.
2. **Không tạo thư mục sao lưu thủ công** (`_backup_*`) ở cấp gốc; dùng Git hoặc nhánh làm việc.
3. **Tệp lớn tham khảo (`Raw/`, `raw/`, `_backups/`)** được loại khỏi Git qua `.gitignore` để đảm bảo tương thích giới hạn dung lượng tệp của GitHub.

---

## 2. Quy tắc Single Source of Truth cho Gói LaTeX

1. **Nguồn gốc chỉnh sửa**:
   - Gói tính toán (`*Compute`): chỉnh sửa trong `TeX Packages/TeX-Compute Packages/<Pkg>Compute/src/` (và build bằng `l3build`).
   - Gói trình bày (`TeX-Style Packages`): chỉnh sửa trong `TeX Packages/TeX-Style Packages/Library/` (`core/src/`, `styles/<tên>/src/`). Thư viện cũ `Book/` đã gỡ, xem lại ở tag `style-legacy`.
2. **Phát hành sang `TeX Editor`**:
   - Dùng `node scripts/sync-packages.mjs` (hoặc `.\scripts\sync-packages.ps1`) để đồng bộ gói sang `~/.fasttex/packages/` (thư mục được `fasttex-daemon` ưu tiên trong `TEXINPUTS`).
   - Tránh sửa tay trực tiếp bản sao trong `TeX Editor/builtin_packages/` nếu gói đó thuộc `TeX Packages/`; cập nhật bằng `node scripts/sync-packages.mjs --sync-builtin` (test trong `scripts/style-tools.test.mjs` bắt bản lệch).

---

## 3. Tổ chức Thư mục Cấp Gốc

| Thư mục / Tệp | Mục đích |
| :--- | :--- |
| `docs/plans/` | Kế hoạch kiến trúc & tích hợp liên dự án (`plan-NNN_<ten>.md`). |
| `docs/reviews/` | Báo cáo rà soát liên dự án (`review-NNN_<ten>.md`). |
| `scripts/` | Công cụ tự động hóa cấp workspace (`sync-packages.*`, `dev.ps1`). |
| `.vscode/` | Cấu hình multi-root workspace (`tex-docs.code-workspace`) và `tasks.json`. |

---

## 4. Vận hành trên Cloud & Antigravity Mobile (Plan 011)

- Chi tiết xem tại [`docs/plans/plan-011_cloud-workflow.md`](docs/plans/plan-011_cloud-workflow.md).
- **Môi trường Cloud Linux (Antigravity Remote Agents)**: dùng `bash`, worktree tại `/tmp/w/<mã thẻ>`, không phụ thuộc đường dẫn `D:/` hay PowerShell.
- **Đọc kết quả CI**: mọi job (`fast` khi lỗi, `tools`, `perf`, và các job `full`) đều ghi báo cáo vào `origin/ci-report:reports/<nhánh>/<job>.txt`.
- **Xem PDF & ảnh render**: mở `origin/ci-report:previews/README.md` (hoặc GitHub Actions Artifacts, giữ 14 ngày).
- **Biên dịch `.tex` tùy ý trên cloud**: chạy workflow `.github/workflows/render-pdf.yml` (`workflow_dispatch`, chọn `tex_path`, `engine`, `install_library`).
