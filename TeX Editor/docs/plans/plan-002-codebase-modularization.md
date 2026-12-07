# Kế hoạch module hóa toàn diện codebase (`plan-002`)

- **Ngày lập**: 2026-12-02
- **Tài liệu tham chiếu**: `docs/reviews/review-002-codebase-modularization.md`
- **Mục tiêu**: Giảm kích thước và độ phức tạp của các file lớn ("God files") ở cả Frontend (`ui/src/`) và Backend (`crates/`, `src-tauri/`), tách rõ trách nhiệm từng module và giữ nguyên 100% hành vi ứng dụng.

---

## Phase 1: Tách dữ liệu themes & đồng bộ mock IPC (Ưu tiên cao)

- [x] Tách `ui/src/data/themes.ts` (1.633 dòng) thành thư mục `ui/src/data/themes/`:
  - `ui/src/data/themes/book.ts`
  - `ui/src/data/themes/paper.ts`
  - `ui/src/data/themes/business.ts`
  - `ui/src/data/themes/education.ts`
  - `ui/src/data/themes/index.ts` (ghép thành `export const DOCUMENT_CATEGORIES`, thay thế file `themes.ts` cũ)
- [x] Cập nhật `ui/src/services/ipc/mock.ts` (309 dòng): thay các chuỗi `.sty` hardcode cũ (`fastcolors`, `fastspacing`, `fasttypography`) bằng cơ chế đọc raw từ `builtin_packages/*.sty` qua `import.meta.glob`.

**Tiêu chí kiểm chứng (Verification)**:
- `npm run build --prefix ui` (`tsc -b && vite build`) pass, exit code `0`.
- Không còn chuỗi `.sty` hardcode trong `ui/src/services/ipc/mock.ts`.

---

## Phase 2: Tách `ui/src/App.tsx` thành `defaultDocument.ts` & `ui/src/hooks/` (Ưu tiên rất cao)

- [x] Tách 3 chuỗi mẫu khởi tạo (`INITIAL_MASTER_DOCUMENT`, `INITIAL_CHAPTER1`, `INITIAL_CHAPTER2`) khỏi `ui/src/App.tsx` sang `ui/src/data/defaultDocument.ts`.
- [x] Tạo thư mục `ui/src/hooks/` và tách 4 custom hooks từ `ui/src/App.tsx` (973 dòng):
  - `ui/src/hooks/useSessionWorkspace.ts`: tải/đổi session, lưu tự động (`flushFiles`), mở demo, đổi `rootFileName`.
  - `ui/src/hooks/useProjectFiles.ts`: tạo/đổi tên/xóa/di chuyển file, quản lý `openTabs`, `activeFileName`, `handleToggleUsepackage`, `handleApplyStyle`.
  - `ui/src/hooks/useCompiler.ts`: `engine`, `scope`, `isCompiling`, `pdfBase64`, `diagnostics`, `telemetry`, `handleCompile`, `handleForwardSearch`, `handleInverseSearch`, `handleExportPdf`, `handlePurgeCache`, `handleRebuildFmt`.
  - `ui/src/hooks/useGlobalShortcuts.ts`: lắng nghe phím tắt toàn cục (`Ctrl/Cmd + Enter`, `Alt + Enter`, `Ctrl/Cmd + K/B/L`, `Ctrl/Cmd + Shift + D/E`).
- [x] Rút gọn `ui/src/App.tsx` xuống ~220–280 dòng thuần lắp ráp hooks với layout & modals.
- [x] Bổ sung quy tắc thư mục `ui/src/hooks/` (`use<Name>.ts`) vào bảng thư mục trong `AGENTS.md`.

**Tiêu chí kiểm chứng (Verification)**:
- `npm run build --prefix ui` pass, exit code `0`.
- `ui/src/App.tsx` dưới 300 dòng; các chức năng biên dịch, chuyển tab, phím tắt hoạt động bình thường.

---

## Phase 3: Chia nhỏ các Modal & Editor lớn (Ưu tiên cao - trung bình)

- [x] Tách `ui/src/components/modals/WorkspaceModal.tsx` (815 dòng) thành thư mục `ui/src/components/modals/workspace/`:
  - `WorkspaceModal.tsx` (khung modal + điều hướng tab + re-export `WorkspaceTab`)
  - `CurrentTab.tsx`, `CreateTab.tsx`, `OpenTab.tsx`, `DemosTab.tsx`, `ExternalTab.tsx`
  - `shared.tsx` (`NavItem`, `ActionRow`, `DemoCard`, style constants)
  - Cập nhật import tại `ui/src/App.tsx`.
- [x] Tách `ui/src/components/modals/LibraryManagerModal.tsx` (443 dòng) thành thư mục `ui/src/components/modals/library/`:
  - `LibraryManagerModal.tsx`, `PackageSidebar.tsx`, `PackageEditorPane.tsx`.
- [x] Tách `ui/src/components/editor/PdfSyncViewport.tsx` (384 dòng) thành thư mục `ui/src/components/editor/pdf/`:
  - `PdfSyncViewport.tsx`, `PdfToolbar.tsx`, `PdfPageCanvas.tsx`.

**Tiêu chí kiểm chứng (Verification)**:
- `npm run build --prefix ui` pass, exit code `0`.
- Các modal Workspace, Library Manager và khung xem PDF hiển thị và tương tác bình thường.

---

## Phase 4: Module hóa nội bộ Rust & xử lý `.unwrap()` an toàn (Ưu tiên trung bình)

- [x] `crates/fasttex-diagnostics/src/`: tách `lib.rs` (527 dòng) thành `types.rs` + `parser.rs` + `lib.rs` (giữ nguyên public API).
- [x] `crates/fasttex-synctex/src/`: tách `lib.rs` (458 dòng) thành `types.rs` + `parser.rs` + `index.rs` + `lib.rs`.
- [x] `crates/fasttex-daemon/src/`: tách các kiểu dữ liệu (`CompilationMode`, `CompileOptions`, `CompileResult`) khỏi `runner.rs` (460 dòng) sang `compile_types.rs`.
- [x] `crates/fasttex-cli/src/`: tách thân xử lý 5 subcommand khỏi `main.rs` (381 dòng) sang `commands.rs`.
- [x] `src-tauri/src/session.rs` (687 dòng): tách `recent.rs` (`RecentEntry`, `load_recent`, `push_recent`) và `transfer.rs` (`TransferReport`, `import_into_project`, `export_project`).
- [x] Thêm helper `lock_session(&state)` và `lock_synctex(&state)` trong `src-tauri/src/commands/mod.rs` để thay thế toàn bộ 13 lệnh `.lock().unwrap()` trong `commands/*.rs`, tránh panic nếu mutex bị poisoned.

**Tiêu chí kiểm chứng (Verification)**:
- `cargo check --workspace --tests` pass, 0 warnings.
- `cargo test -p fasttex-daemon`, `cargo test -p fasttex-diagnostics`, `cargo test -p fasttex-synctex`, và `cargo test -p fasttex-studio` đều pass.

---

## Phase 5: Bổ sung Unit Test cho Frontend (Ưu tiên trung bình)

- [x] Cài đặt và cấu hình `vitest` trong `ui/` (thêm script `"test": "vitest run"` vào `ui/package.json`).
- [x] Viết unit test cho các module thuần cốt lõi:
  - `ui/src/services/ipc/latexAnalysis.test.ts` (`parseOutline`, `findActiveBlock`)
  - `ui/src/data/packageCatalog.test.ts` (`parsePackage`)
  - `ui/src/services/rootIncludes.test.ts` (`includedOrder`, `slugPath`)
  - `ui/src/data/styleLine.test.ts` (`detectStyle`, `styleUsepackageLine`)

**Tiêu chí kiểm chứng (Verification)**:
- `npm test --prefix ui` pass 100%.
- `npm run build --prefix ui` pass, exit code `0`.
