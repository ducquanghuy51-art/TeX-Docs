# Kế hoạch Kiến trúc & Tích hợp Workspace `TeX Docs`

> Trạng thái: Đang triển khai (Giai đoạn 1)  
> Ngày lập: 2026-12-07

---

## 1. Bối cảnh & Mục tiêu

Workspace `TeX Docs` quản lý chung hai mảng dự án cốt lõi:
1. **`TeX Editor/` (FastTeX)**: Ứng dụng soạn thảo LaTeX hiệu năng cao (Tauri v2 + Rust `fasttex-daemon` + React/TypeScript UI), hỗ trợ biên dịch tăng dần, SyncTeX, quản lý gói tích hợp (`builtin_packages/`), và thư viện dự án mẫu (`demos/`).
2. **`TeX Packages/`**: Hệ sinh thái gói LaTeX tự phát triển, gồm hai nhánh:
   - **`TeX-Compute Packages/`**: 9 gói tính toán/vẽ toán học LaTeX3 (`FuncCompute`, `GeoCompute`, `GraphCompute`, `LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `StatCompute`, `TrigCompute`) quản lý bằng `l3build` (`build.lua`, `src/`, `drivers/`, `gate/`, `qa/`) dưới dạng Git submodules, cùng ứng dụng `TeXAtlas/`.
   - **`TeX-Style Packages/`**: Hệ thống gói trình bày sách/tài liệu (`Book/` với 5 nhóm chuyên đề từ `01-...` đến `05-...`, `dist/`) và gói thử nghiệm (`Test/Test_Audino/`).

**Mục tiêu chung:**
- Quản lý thống nhất hai mảng dự án trong một workspace mà **không phá vỡ** cấu trúc Git độc lập hiện có (`TeX Editor` với remote `FastTeX.git`, và `TeX-Compute Packages` với 9 Git submodules).
- Thiết lập cơ chế **đồng bộ gói tự động** từ `TeX Packages` sang đường dẫn tìm kiếm `TEXINPUTS` của `TeX Editor` (`~/.fasttex/packages/`), giúp sửa gói là dùng được ngay trong trình soạn thảo.
- Chuẩn hóa quy trình phát triển, kiểm thử và lộ trình tích hợp sâu hơn ở các giai đoạn tiếp theo.

---

## 2. Kiến trúc Workspace & Quản lý Git

```text
TeX Docs/                              # Workspace gốc (không khởi tạo .git lồng)
├── .gitignore                         # Chặn file tạm hệ thống/LaTeX/build ở cấp gốc
├── .vscode/
│   ├── tex-docs.code-workspace        # Multi-root workspace cho VS Code / Antigravity
│   └── tasks.json                     # Tác vụ chạy nhanh (sync, dev, check)
├── AGENTS.md                          # Quy tắc phối hợp đa dự án cho AI & developer
├── README.md                          # Tài liệu tổng quan & hướng dẫn nhanh
├── docs/
│   └── plans/
│       └── plan-001_workspace-architecture.md
├── scripts/
│   ├── sync-packages.mjs              # Đồng bộ gói từ TeX Packages -> ~/.fasttex/packages
│   ├── sync-packages.ps1              # Wrapper PowerShell cho sync-packages.mjs
│   └── dev.ps1                        # CLI điều phối chung (sync, editor, check-compute, status)
├── TeX Editor/                        # [Git Repo: main -> FastTeX.git]
└── TeX Packages/
    ├── TeX-Compute Packages/          # [Git Repo: master + 9 submodules]
    └── TeX-Style Packages/            # Hệ gói trình bày sách & tài liệu
```

### Nguyên tắc Git
- **Giữ nguyên biên giới Git**:
  - Mọi thay đổi thuộc trình soạn thảo commit trong `TeX Editor/`.
  - Mọi thay đổi thuộc từng gói `*Compute` commit trong submodule tương ứng (`TeX-Compute Packages/<Pkg>Compute/`) rồi cập nhật con trỏ submodule ở `TeX-Compute Packages/`.
  - Không chạy `git init` ở `TeX Docs/` để tránh xung đột với repo `TeX Editor` và các submodules.

---

## 3. Cơ chế Tích hợp Gói (`TeX Packages` → `TeX Editor`)

Theo thiết kế hiện tại trong `TeX Editor/crates/fasttex-daemon/src/shadow.rs` (`build_texinputs_env`), thứ tự ưu tiên tìm kiếm `TEXINPUTS` của FastTeX là:
1. Thư mục dự án đang mở (`project_dir`)
2. Thư mục shadow (`shadow_dir`) & `fmt_cache`
3. **Thư mục gói toàn cục (`~/.fasttex/packages`)** ← *Điểm tích hợp chuẩn*
4. Thư mục gói tích hợp (`TeX Editor/builtin_packages/`)
5. Hệ thống TeX Live chuẩn

Nhờ `~/.fasttex/packages` được ưu tiên **trước** `builtin_packages/`, khi script `scripts/sync-packages.mjs` đồng bộ các gói đã build/nguồn từ `TeX Packages` vào `~/.fasttex/packages`:
- Các gói `*Compute` (ưu tiên `build/unpacked/`, fallback `src/`) có thể dùng ngay bằng `\usepackage{fastcalc}`, `\usepackage{fastgeo}`, v.v. trong `TeX Editor`.
- Các gói `TeX-Style Packages/Book/*/src/*.sty` (như `olympiadbook.sty`, `vnolympiad.sty`, `vnthptbook.sty`, `cornellnote.sty`, `stewartvn.sty`, ...) được nạp trực tiếp và ghi đè bản cũ nếu có trùng tên.
- Tệp `~/.fasttex/packages/manifest.json` được sinh tự động để ghi nhận nguồn gốc, thời gian đồng bộ và danh sách tệp của từng gói.

---

## 4. Lộ trình Triển khai

### Giai đoạn 1: Thiết lập Khung Workspace & Đồng bộ Gói (Hoàn thành)
- [x] Khảo sát cấu trúc `TeX Editor` và `TeX Packages` (`TeX-Compute Packages`, `TeX-Style Packages`).
- [x] Tạo tài liệu gốc (`README.md`, `AGENTS.md`, `docs/plans/plan-001_workspace-architecture.md`, `.gitignore`).
- [x] Tạo cấu hình IDE multi-root (`.vscode/tex-docs.code-workspace`, `.vscode/tasks.json`).
- [x] Xây dựng `scripts/sync-packages.mjs`, `scripts/sync-packages.ps1`, `scripts/dev.ps1`.
- [x] Kiểm chứng chạy thử `--dry-run` và kiểm tra cú pháp các script.

### Giai đoạn 2: Tích hợp Sâu trong `TeX Editor` (Hoàn thành)
- [x] Cập nhật `TeX Editor/src-tauri/src/commands/packages.rs` đọc thêm `~/.fasttex/packages/manifest.json` để hiển thị nhóm gói `TeX-Compute` và `TeX-Style` trong giao diện Package Manager của FastTeX.
- [x] Loại bỏ trùng lặp giữa `TeX Editor/builtin_packages/` (ví dụ `olympiadbook.sty`, `audino.sty`) và `TeX Packages/TeX-Style Packages/` theo nguyên tắc Single Source of Truth (`--sync-builtin`).
- [x] Bổ sung catalog snippets / autocomplete cho các macro trọng tâm của `*Compute` (`fastcalc`, `fastgeo`, ...) trong Monaco Editor (`TeX Editor/ui/src/data/snippets.ts` & `LatexMonacoEditor.tsx`).

### Giai đoạn 3: Kiểm thử & QA Liên thông (Hoàn thành)
- [x] Thêm tác vụ kiểm thử biên dịch các dự án mẫu `TeX Editor/demos/` sử dụng trực tiếp gói đồng bộ từ `TeX Packages` (`scripts/dev.ps1 test-demos` & `.vscode/tasks.json`).
- [x] Tự động hóa kiểm tra `l3build unpack` + `gate/check.py` trước khi đồng bộ release (`scripts/sync-packages.mjs --release` & `scripts/dev.ps1 release-sync` / `verify-all`).
