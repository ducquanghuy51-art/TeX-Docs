# Kế hoạch tái cấu trúc dự án TeX Editor

- **Ngày lập**: 2026-12-02
- **Tài liệu tham chiếu**: `docs/reviews/review-001-project-structure.md`
- **Quy ước đặt tên tài liệu**: `review-NNN-<ten-kebab-case>.md` (trong `docs/reviews/`) và `plan-NNN-<ten-kebab-case>.md` (trong `docs/plans/`).

---

## Phase 1: Dọn rác & thiết lập `.gitignore` (Ưu tiên cao)

- [x] Tạo `.gitignore` ở thư mục gốc bao phủ:
  - Rust/Tauri: `target/`
  - Node/Vite: `ui/node_modules/`, `ui/dist/`
  - LaTeX artifacts & cache: `*.aux`, `*.log`, `*.synctex.gz`, `*.fmt`, `*.toc`, `*.out`, `.fasttex/`
- [x] Xóa các file thử nghiệm/ảnh/log tạm ở thư mục gốc (`exam_out-1.png`, `exam_perfect_out-1.png`, `scratch_exam.aux`, `test_both_*`, `test_render_*`, `test_vn_*`, `texput.log`).
- [x] Xóa hẳn `_backup_sqlite_layer_20261031/` theo xác nhận của người dùng.
- [x] Dọn sạch build artifacts & cache lồng nhau trong `tests/sample/` (`tests/sample/.fasttex/`, `*.aux`, `*.log`, `*.pdf`, `*.toc`), chỉ giữ lại các file `.tex` fixture cần thiết.
- [x] Kiểm tra và xóa các asset boilerplate không dùng trong `ui/src/assets/` (`hero.png`, `react.svg`, `vite.svg`).

**Tiêu chí kiểm chứng (Verification)**:
- Thư mục gốc sạch, chỉ chứa các thư mục/file cấu hình và mã nguồn chính.
- `tests/sample/` không còn `.fasttex/` và các file sinh ra khi biên dịch.
- `cargo check --workspace` và `npm run build` (trong `ui/`) chạy thành công.

---

## Phase 2: Hợp nhất `builtin_packages/` về một nguồn duy nhất (Ưu tiên cao)

- [x] Đối chiếu nội dung khác biệt giữa 3 bản:
  - `builtin_packages/` (26 file)
  - `src-tauri/builtin_packages/` (3 file)
  - `crates/fasttex-daemon/builtin_packages/` (3 file)
- [x] Giữ `builtin_packages/` ở root làm **Single Source of Truth**.
- [x] Cập nhật `crates/fasttex-daemon/src/shadow.rs`: chuyển sang `include_str!` trỏ trực tiếp về `builtin_packages/` ở root, `local_packages_dir()` tự dò workspace root/exe dir, và `ensure_builtin_packages()` chỉ provision vào `~/.fasttex/packages` (không ghi bản sao vào `local_packages_dir()`).
- [x] Xóa 2 thư mục bản sao `src-tauri/builtin_packages/` và `crates/fasttex-daemon/builtin_packages/`.

**Tiêu chí kiểm chứng (Verification)**:
- Chỉ còn duy nhất 1 thư mục `builtin_packages/` trong toàn repo.
- `cargo test --workspace` và build Tauri đóng gói đủ các file `.sty` cần thiết.

---

## Phase 3: Tái cấu trúc module & tách các file lớn (Ưu tiên trung bình)

### 3.1. Frontend (`ui/src/`)
- [x] Tách dữ liệu `DOCUMENT_CATEGORIES` ra khỏi `ui/src/types/theme.ts` sang `ui/src/data/themes.ts` (hoặc chia nhỏ theo nhóm category), chỉ giữ type/interface trong `ui/src/types/theme.ts`.
- [x] Phân nhóm `ui/src/components/` theo chức năng:
  - `layout/`: `TopBar.tsx`, `Sidebar.tsx`, `TelemetryStatusBar.tsx`
  - `editor/`: `LatexMonacoEditor.tsx`, `PdfSyncViewport.tsx`, `DiagnosticDrawer.tsx`
  - `modals/`: `WorkspaceModal.tsx`, `DocumentStyleModal.tsx`, `LibraryManagerModal.tsx`, `CommandPalette.tsx`
  - `panels/`: `OutlineTree.tsx`, `ProjectFilesPanel.tsx`, `SessionPanel.tsx`, `ProjectTab.tsx`
  - `menus/`: `InsertMenu.tsx`, `MoreMenu.tsx`, `AllFilesDropdown.tsx`, `PackageCommands.tsx`
  - `ui/`: giữ nguyên các primitive (`Collapsible.tsx`, `DropdownMenu.tsx`)
- [x] Chia nhỏ `ui/src/services/ipc.ts` (833 dòng) thành `ui/src/services/ipc/{client,commands,latexAnalysis,mock}.ts` + barrel `ipc.ts`.
- [ ] Tách logic state/hooks ra khỏi `ui/src/App.tsx` (973 dòng) và các sub-components khỏi `ui/src/components/modals/WorkspaceModal.tsx` (815 dòng).

### 3.2. Backend (`src-tauri/` & `crates/`)
- [x] Tách các Tauri command handlers từ `src-tauri/src/main.rs` (709 dòng) sang module `src-tauri/src/commands/` (`mod.rs`, `dialogs.rs`, `session.rs`, `compile.rs`, `packages.rs`).
- [x] Tách bộ quét dependency/thư mục LaTeX từ `src-tauri/src/session.rs` sang `src-tauri/src/tex_deps.rs` (còn `crates/fasttex-daemon/src/shadow.rs` đã giảm từ 631 xuống ~207 dòng ở Phase 2).

**Tiêu chí kiểm chứng (Verification)**:
- TypeScript type-check (`tsc --noEmit`) và `npm run build` trong `ui/` không có lỗi.
- `cargo check --workspace` và `cargo test --workspace` đều pass.

---

## Phase 4: Chuẩn hóa quy ước đặt tên (Ưu tiên trung bình - thấp)

- [x] Đổi tên `builtin_packages/test_audino.sty` -> `builtin_packages/audino.sty` và cập nhật toàn bộ tham chiếu (`fasttheme-education-audino.sty`, `demos/edu-audino/`, `ui/src/data/themes.ts`).
- [x] Giữ nguyên tên package chuẩn LaTeX (`fastcolors.sty`, `olympiadbook.sty`, `audino.sty`) và `kebab-case` cho các theme (`fasttheme-*.sty`).
- [x] Chuẩn hóa tên file trong `tests/sample/` sang `kebab-case` (`book-tech.tex`, `education-exam.tex`), và giữ nguyên ID `biz-*`/`edu-*` trong `demos/` vì khớp 1-1 với `id` trong `ui/src/data/themes.ts`.

**Tiêu chí kiểm chứng (Verification)**:
- Toàn bộ `demos/` và `tests/sample/` biên dịch/load bình thường sau khi đổi tên.
- `cargo test -p fasttex-daemon --test demo_projects` (và toàn bộ test suite) pass.
