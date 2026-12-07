# Kế hoạch tối ưu & củng cố chất lượng Frontend (`plan-003`)

- **Ngày lập**: 2026-12-02
- **Tài liệu tham chiếu**: `docs/reviews/review-003-frontend-code-review.md`
- **Mục tiêu**: Khắc phục triệt để các lỗi kỹ thuật và rò rỉ bộ nhớ, đưa `oxlint` về 0 cảnh báo, giảm kích thước bundle khởi động dưới 500 KB, nâng cấp trải nghiệm người dùng (UX/a11y) và mở rộng kiểm thử cho các custom hooks.

---

## Phase 1: Sửa lỗi kỹ thuật, rò rỉ bộ nhớ & xử lý 30 cảnh báo `oxlint` (Ưu tiên rất cao)

- [x] Sửa rò rỉ Blob URL & `set-state-in-effect` trong `ui/src/components/editor/pdf/PdfSyncViewport.tsx`:
  - Thêm `useEffect(() => () => { if (pdfUrl) URL.revokeObjectURL(pdfUrl); }, [pdfUrl])` để thu hồi bộ nhớ blob cũ mỗi khi có bản PDF mới hoặc khi unmount.
  - Bỏ `setCurrentPage(totalPages)` trong `useEffect`, thay bằng tính toán trực tiếp lúc render: `const safePage = Math.min(currentPage, totalPages)`.
- [x] Sửa lỗi live preview biên dịch thừa khi di chuyển con trỏ trong `ui/src/hooks/useCompiler.ts`:
  - Lưu `cursorLine` vào `cursorLineRef` (cập nhật trong `useEffect`) để `handleCompile` không bị tái tạo mỗi khi con trỏ di chuyển, đảm bảo live preview ở chế độ `full` chỉ chạy khi nội dung `files`, `engine` hoặc `scope` thay đổi.
- [x] Sửa lỗi escape `\\` (`\\chapter`, `\\|`) trong `ui/src/data/themes/book.ts` để hết cảnh báo `no-useless-escape` và giữ đúng chuỗi LaTeX mẫu.
- [x] Xử lý cảnh báo `react(refs)` ở `ui/src/App.tsx` (dòng 94–95) và `ui/src/hooks/useSessionWorkspace.ts` (dòng 34): chuyển việc cập nhật `.current` của ref vào `useEffect`.
- [x] Tách các hằng số và hàm tiện ích (`fmtSize`, `fmtDate`, `fold`, `baseName`, `stem`, `BTN`, `INPUT`, ...) khỏi `ui/src/components/modals/workspace/shared.tsx` sang `ui/src/components/modals/workspace/utils.ts` để xử lý cảnh báo `react(only-export-components)`.
- [x] Thay thế 2 chỗ dùng `any` trong `ui/src/services/ipc/latexAnalysis.ts` bằng kiểu TypeScript cụ thể.

**Tiêu chí kiểm chứng (Verification)**:
- `npm run lint --prefix ui` đạt **0 errors, 0 warnings**.
- `npm test --prefix ui` và `npm run build --prefix ui` pass 100%.

---

## Phase 2: Tối ưu hiệu năng & giảm kích thước Bundle khởi động (Ưu tiên cao)

- [x] Áp dụng `React.lazy` + `Suspense` trong `ui/src/App.tsx` cho 4 modal nặng:
  - `WorkspaceModal`
  - `LibraryManagerModal`
  - `DocumentStyleModal`
  - `CommandPalette`
  *(Giúp tách `data/themes/*` ra chunk riêng, chỉ tải khi người dùng mở modal.)*
- [x] Áp dụng `useDeferredValue` trong `ui/src/App.tsx` khi truyền dữ liệu vào `IpcService.parseOutline` và `IpcService.findActiveBlock` để giữ độ mượt gõ phím với tài liệu lớn nhiều chương.
- [x] Quản lý và dọn dẹp `setTimeout` bằng ref + `useEffect` cleanup cho các hiệu ứng highlight/saving (`App.tsx`, `useSessionWorkspace.ts`, `PdfSyncViewport.tsx`, `LibraryManagerModal.tsx`).

**Tiêu chí kiểm chứng (Verification)**:
- `npm run build --prefix ui` pass và chunk chính `dist/assets/index-*.js` giảm xuống **dưới 500 KB** (hết cảnh báo kích thước chunk của Vite).
- `npm run lint --prefix ui` và `npm test --prefix ui` pass.

---

## Phase 3: Nâng cấp UX (Toast & ConfirmDialog), Design Tokens & Accessibility (Ưu tiên trung bình)

- [x] Tạo `ui/src/services/feedback.ts`, `ui/src/components/ui/ToastContainer.tsx` (thông báo không chặn luồng) và `ui/src/components/ui/ConfirmDialog.tsx` (hộp thoại xác nhận đồng bộ dark theme).
- [x] Thay thế toàn bộ 12 lời gọi `alert()` / `confirm()` native trong:
  - `ui/src/hooks/useCompiler.ts`
  - `ui/src/hooks/useProjectFiles.ts`
  - `ui/src/hooks/useSessionWorkspace.ts`
  - `ui/src/components/modals/workspace/WorkspaceModal.tsx`
  - `ui/src/components/modals/library/LibraryManagerModal.tsx`
  - `ui/src/components/panels/ProjectFilesPanel.tsx`
- [x] Định nghĩa semantic surface tokens trong `ui/tailwind.config.js` (`surface.base`, `surface.modal`, `surface.bar`, `surface.panel`, `surface.toolbar`, `surface.elevated`) và thay thế các màu nền hex hardcode lặp lại.
- [x] Bổ sung `role="dialog"`, `aria-modal="true"`, `aria-label` cho các modal (`WorkspaceModal`, `LibraryManagerModal`, `DocumentStyleModal`, `CommandPalette`) và các nút chỉ có icon.

**Tiêu chí kiểm chứng (Verification)**:
- Không còn `alert(` hay `confirm(` native trong `ui/src/`.
- `npm run lint --prefix ui`, `npm test --prefix ui` và `npm run build --prefix ui` đều pass.

---

## Phase 4: Mở rộng Unit Test cho Custom Hooks & Luồng chính (Ưu tiên trung bình)

- [x] Bổ sung unit test (Vitest) với mock `IpcService` cho các custom hooks cốt lõi:
  - `ui/src/hooks/useCompiler.test.ts`: kiểm tra `handleCompile`, `changeEngine`, `changeScope`, và xác nhận không biên dịch thừa khi chỉ thay đổi `cursorLine` ở chế độ `full`.
  - `ui/src/hooks/useProjectFiles.test.ts`: kiểm tra tạo/đổi tên/xóa file, toggle `\usepackage`, và áp dụng document style.

**Tiêu chí kiểm chứng (Verification)**:
- `npm test --prefix ui` pass 100% toàn bộ các test suites.
- `npm run lint --prefix ui` (0 warnings) và `npm run build --prefix ui` pass.
