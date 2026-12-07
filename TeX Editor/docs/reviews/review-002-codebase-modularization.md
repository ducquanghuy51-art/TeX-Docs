# Đánh giá tổng thể codebase & định hướng module hóa

- **Ngày đánh giá**: 2026-12-02
- **Phạm vi**: Toàn bộ mã nguồn dự án sau khi hoàn thành `plan-001` (`crates/`, `src-tauri/src/`, `ui/src/`, `builtin_packages/`).

---

## 1. Bức tranh tổng thể & quy mô codebase

| Khu vực | Số file | Tổng số dòng | Tỷ trọng |
| :--- | :---: | :---: | :---: |
| `ui/src/` (TypeScript / React / CSS) | 42 | 8.650 | ~49,0% |
| `builtin_packages/` (`.sty`) | 26 | 3.356 | ~19,0% |
| `crates/` (Rust core) | 14 | 3.315 | ~18,8% |
| `src-tauri/src/` (Tauri backend) | 11 | 2.331 | ~13,2% |
| **Tổng cộng** | **93** | **17.652** | **100%** |

### Các file có kích thước lớn nhất (không tính `builtin_packages/`)

| File | Tổng dòng | Ghi chú cấu trúc |
| :--- | :---: | :--- |
| `ui/src/data/themes.ts` | 1.633 | Chứa cả 4 category và chuỗi `.tex` mẫu dài |
| `ui/src/App.tsx` | 973 | 25 `useState`, 35 `useCallback`, 6 `useEffect`, 77 dòng template `.tex` inline |
| `ui/src/components/modals/WorkspaceModal.tsx` | 815 | 13 `useState`, 4 `useEffect`, 5 tab + các sub-component nội bộ |
| `src-tauri/src/session.rs` | 687 | 452L production code + 235L tests |
| `crates/fasttex-diagnostics/src/lib.rs` | 527 | 445L production code + 82L tests (`parse_lines` ~235L) |
| `src-tauri/src/project_db.rs` | 471 | 382L production code + 89L tests |
| `crates/fasttex-daemon/src/runner.rs` | 460 | 3 luồng biên dịch (`focus`, `full`, `standard`) + SyncTeX + aux hashing |
| `crates/fasttex-synctex/src/lib.rs` | 458 | 411L production code + 47L tests |
| `ui/src/components/modals/LibraryManagerModal.tsx` | 443 | 11 `useState`, 5 `useCallback` |
| `ui/src/components/editor/PdfSyncViewport.tsx` | 384 | 5 `useState`, 3 `useEffect`, 2 `useRef` |
| `crates/fasttex-cli/src/main.rs` | 381 | `main()` dài ~205L xử lý toàn bộ subcommand |

---

## 2. Điểm mạnh kiến trúc hiện tại

- **Phân tầng Rust workspace mạch lạc**: Tách rõ các crate độc lập theo miền nghiệp vụ (`fasttex-daemon`, `fasttex-diagnostics`, `fasttex-synctex`, `fasttex-cli`) và lớp desktop adapter tại `src-tauri/`.
- **Nền tảng tổ chức sau `plan-001` đã sạch sẽ**:
  - `builtin_packages/` là **Single Source of Truth** duy nhất.
  - `src-tauri/src/commands/` đã tách theo domain (`compile.rs`, `dialogs.rs`, `packages.rs`, `session.rs`).
  - `ui/src/components/` đã phân 6 nhóm (`layout/`, `editor/`, `modals/`, `panels/`, `menus/`, `ui/`).
  - `ui/src/services/ipc/` đã tách rõ `client.ts`, `commands.ts`, `latexAnalysis.ts`, `mock.ts`.

---

## 3. Các điểm cồng kềnh cần module hóa

### Ưu tiên 1 (Rất cao) — `ui/src/App.tsx` (973 dòng)

- **Vấn đề**: Đóng vai trò "God component", gom toàn bộ state ứng dụng (25 `useState`), 35 `useCallback`, 6 `useEffect` và 77 dòng dữ liệu mẫu (`INITIAL_MASTER_DOCUMENT`, `INITIAL_CHAPTER1`, `INITIAL_CHAPTER2`) vào cùng một file. Mọi thay đổi ở một luồng (biên dịch, quản lý file, session, phím tắt) đều chạm vào `App.tsx`.
- **Đề xuất module hóa**:
  - Tách 3 chuỗi mẫu ban đầu sang `ui/src/data/defaultDocument.ts`.
  - Tạo thư mục `ui/src/hooks/` và tách theo trách nhiệm:
    - `useSessionWorkspace.ts`: tải/đổi session, lưu tự động (`flushFiles`), mở demo, đổi root file.
    - `useProjectFiles.ts`: tạo/đổi tên/xóa/di chuyển file, quản lý `openTabs`, `activeFileName`, `handleToggleUsepackage`, `handleApplyStyle`.
    - `useCompiler.ts`: `engine`, `scope`, `isCompiling`, `pdfBase64`, `diagnostics`, `telemetry`, `handleCompile`, `handleForwardSearch`, `handleInverseSearch`, `handleExportPdf`, `handlePurgeCache`.
    - `useGlobalShortcuts.ts`: lắng nghe phím tắt toàn cục (`Ctrl/Cmd + Enter`, `Alt + Enter`, `Ctrl/Cmd + K/B/L`, ...).
  - Rút `App.tsx` xuống chỉ còn lớp kết nối hooks với layout & modals (~220–280 dòng).

### Ưu tiên 2 (Cao) — `ui/src/data/themes.ts` (1.633 dòng)

- **Vấn đề**: Một file dữ liệu duy nhất chứa cả 4 category (`book`, `paper`, `business`, `education`) cùng hàng loạt template LaTeX dài hàng trăm dòng, khó đọc và dễ xung đột khi chỉnh sửa từng theme.
- **Đề xuất module hóa**:
  - Chuyển thành thư mục `ui/src/data/themes/`:
    - `book.ts`, `paper.ts`, `business.ts`, `education.ts`
    - `index.ts` (ghép thành `export const DOCUMENT_CATEGORIES`)
  - Giữ `ui/src/data/themes.ts` làm barrel re-export (hoặc cập nhật import sang `../data/themes`).

### Ưu tiên 3 (Cao) — `ui/src/components/modals/WorkspaceModal.tsx` (815 dòng)

- **Vấn đề**: Gom cả 5 tab (`current`, `create`, `open`, `demos`, `external`), 13 `useState`, 4 `useEffect` và các helper UI (`NavItem`, `ActionRow`, `DemoCard`, `TEMPLATE_GROUPS`, `DEMO_GROUPS`) vào một file.
- **Đề xuất module hóa**:
  - Chuyển thành thư mục `ui/src/components/modals/workspace/`:
    - `WorkspaceModal.tsx` (khung modal + điều hướng tab)
    - `CurrentTab.tsx`, `CreateTab.tsx`, `OpenTab.tsx`, `DemosTab.tsx`, `ExternalTab.tsx`
    - `shared.tsx` (các nút, input styles, `NavItem`, `ActionRow`, `DemoCard`).

### Ưu tiên 4 (Trung bình) — Các điểm cồng kềnh khác ở Frontend

- **`ui/src/components/modals/LibraryManagerModal.tsx` (443 dòng, 11 `useState`)**: Tách phần danh sách gói + tìm kiếm/tạo mới (`PackageSidebar.tsx`) và phần trình soạn thảo + xem trước macro (`PackageEditorPane.tsx`).
- **`ui/src/components/editor/PdfSyncViewport.tsx` (384 dòng)**: Tách thanh công cụ zoom/page (`PdfToolbar.tsx`) và lớp render trang + SyncTeX highlight overlay (`PdfPageCanvas.tsx`).
- **`ui/src/services/ipc/mock.ts` (309 dòng)**: Vẫn còn hardcode chuỗi `.sty` cũ của `fastcolors`, `fastspacing`, `fasttypography` để mô phỏng trình duyệt. Nên tái sử dụng `import.meta.glob('../../../builtin_packages/*.sty', { query: '?raw', import: 'default' })` (tương tự `demoProjects.ts`) để bản mock luôn đồng bộ với `builtin_packages/`.

### Ưu tiên 5 (Trung bình) — Module hóa nội bộ Rust (`crates/` & `src-tauri/`)

- **`crates/fasttex-diagnostics/src/lib.rs` (527 dòng)**: `LogParser::parse_lines` dài ~235 dòng. Nên tách thành `types.rs` (`DiagnosticSeverity`, `DiagnosticCategory`, `LatexDiagnostic`, `DiagnosticReport`) và `parser.rs` (tách riêng các matcher lỗi/cảnh báo/file stack).
- **`crates/fasttex-synctex/src/lib.rs` (458 dòng)**: Tách thành `types.rs` (`SyncTexError`, `SyncPoint`, `SourceLocation`, `SyncRecord`), `parser.rs` (parse file/gz/record), và `index.rs` (`SyncIndex`, `forward_search`, `inverse_search`).
- **`crates/fasttex-daemon/src/runner.rs` (460 dòng)**: Tách `types.rs` (`CompilationMode`, `CompileOptions`, `CompileResult`) khỏi logic chạy tiến trình `TeXLiveRunner`.
- **`src-tauri/src/session.rs` (687 dòng)**: Tách phần lịch sử gần đây (`RecentEntry`, `load_recent`, `push_recent`) sang `recent.rs` và phần nhập/xuất dự án (`TransferReport`, `import_into_project`, `export_project`) sang `transfer.rs`.
- **`crates/fasttex-cli/src/main.rs` (381 dòng)**: `main()` dài ~205 dòng chứa toàn bộ thân xử lý cho 5 subcommand. Nên tách mỗi subcommand (`build`, `focus`, `watch`, `synctex`, `check_engines`) thành hàm hoặc submodule riêng.

---

## 4. Rủi ro kỹ thuật & chất lượng mã nguồn

1. **Frontend chưa có unit test (`0` file `.test.ts` / `.spec.ts`)**: Các hàm thuần quan trọng như `parseOutline`, `findActiveBlock` (`latexAnalysis.ts`), `parsePackage` (`packageCatalog.ts`), `includedOrder` (`rootIncludes.ts`), `detectStyle` (`styleLine.ts`) hiện chưa có test tự động.
2. **Mật độ `.unwrap()` trong Rust production code** *(không tính `#[cfg(test)]`)*:
   - `crates/fasttex-diagnostics/src/lib.rs`: 23 `.unwrap()`
   - `src-tauri/src/tex_deps.rs`: 9 `.unwrap()`
   - `src-tauri/src/commands/session.rs`: 7 `.unwrap()` (chủ yếu `state.session.lock().unwrap()`)
   - `src-tauri/src/commands/compile.rs`: 3 `.unwrap()`
   - `src-tauri/src/commands/mod.rs`: 3 `.unwrap()`
   - `src-tauri/src/session.rs`: 2 `.unwrap()`
   - Cần có helper khóa mutex an toàn (`lock_session(&state) -> Result<..., String>`) để tránh panic dây chuyền nếu một thread bị poisoned lock.
3. **Các gói LaTeX lớn (`builtin_packages/olympiadbook.sty` 1.425L, `audino.sty` 575L)**: Do đặc thù gói `.sty` phân phối độc lập cho TeX, nên giữ nguyên cấu trúc một file để dễ cài đặt/chia sẻ, chỉ cần duy trì phân mục comment rõ ràng bên trong.

---

## 5. Đề xuất lộ trình thực hiện (gợi ý cho `plan-002`)

- **Đợt 1 (Tác động lớn nhất — Frontend core)**: Tách `App.tsx` (hooks + `defaultDocument.ts`) và tách `ui/src/data/themes/` theo 4 category.
- **Đợt 2 (Tác động cao — UI modals & mock)**: Tách `WorkspaceModal.tsx` thành `modals/workspace/*`, tách `LibraryManagerModal.tsx` & `PdfSyncViewport.tsx`, và bỏ hardcode `.sty` trong `mock.ts`.
- **Đợt 3 (Rust modularity & độ tin cậy)**: Tách module nội bộ cho `fasttex-diagnostics`, `fasttex-synctex`, `runner.rs`, `session.rs`, `fasttex-cli`; thay `Mutex::lock().unwrap()` ở `src-tauri/src/commands/` và bổ sung unit test cho các hàm thuần ở Frontend.
