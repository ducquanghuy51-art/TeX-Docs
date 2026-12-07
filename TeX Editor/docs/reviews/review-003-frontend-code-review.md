# Đánh giá tổng quan & toàn diện mã nguồn Frontend (`ui/`)

- **Ngày đánh giá**: 2026-12-02
- **Phạm vi**: Toàn bộ thư mục `ui/src/` (60 file production, 9.136 dòng + 4 file unit test, 192 dòng).

---

## 1. Tổng quan quy mô & kiến trúc hiện tại

| Nhóm thư mục | Số file | Tổng dòng | Vai trò chính |
| :--- | :---: | :---: | :--- |
| `ui/src/data/` | 12 | 2.171 | Themes (`book`, `paper`, `business`, `education`), catalog, snippets, demo loaders |
| `ui/src/components/modals/` | 12 | 2.056 | `WorkspaceModal`, `LibraryManagerModal`, `DocumentStyleModal`, `CommandPalette` |
| `ui/src/services/` | 7 | 967 | `ipc/{client,commands,latexAnalysis,mock}`, `rootIncludes`, `projectStarter` |
| `ui/src/components/editor/` | 5 | 787 | `LatexMonacoEditor`, `PdfSyncViewport`, `DiagnosticDrawer` |
| `ui/src/components/panels/` | 4 | 742 | `ProjectFilesPanel`, `OutlineTree`, `ProjectTab`, `SessionPanel` |
| `ui/src/hooks/` | 4 | 732 | `useSessionWorkspace`, `useProjectFiles`, `useCompiler`, `useGlobalShortcuts` |
| `ui/src/` (root) | 4 | 683 | `App.tsx` (409L), `App.css`, `index.css`, `main.tsx` |
| `ui/src/components/layout/` | 3 | 348 | `TopBar`, `Sidebar`, `TelemetryStatusBar` |
| `ui/src/components/menus/` | 4 | 300 | `InsertMenu`, `MoreMenu`, `AllFilesDropdown`, `PackageCommands` |
| `ui/src/types/` | 2 | 193 | `index.ts`, `theme.ts` |
| `ui/src/components/ui/` | 2 | 148 | `Collapsible`, `DropdownMenu` |
| `ui/src/config/` | 1 | 9 | `features.ts` |

### Điểm mạnh nổi bật
- **TypeScript nghiêm ngặt**: `tsc -b` đạt 0 lỗi với `noUnusedLocals` và `noUnusedParameters` bật sẵn; toàn bộ 60 file production chỉ có 2 chỗ dùng `any` (`services/ipc/latexAnalysis.ts`).
- **Tách lớp kiến trúc rõ ràng** (sau `plan-001` và `plan-002`): 4 custom hooks đã tách hoàn toàn state/side-effect khỏi `App.tsx`; `ipc/` có mock riêng cho trình duyệt đồng bộ trực tiếp với `builtin_packages/*.sty`.
- **Công cụ kiểm tra đầy đủ**: Có sẵn `oxlint` (`npm run lint`, chạy hết 65 file trong 27ms) và `vitest` (`4/4` files, `9/9` tests pass).

---

## 2. Lỗi kỹ thuật & rò rỉ bộ nhớ cần sửa ngay (Ưu tiên cao)

1. **Rò rỉ Blob URL trong `ui/src/components/editor/pdf/PdfSyncViewport.tsx`**:
   - Hàm `URL.createObjectURL(blob)` được gọi trong `useMemo` nhưng **không có `URL.revokeObjectURL`** tương ứng trong `useEffect` cleanup. Mỗi lần live preview biên dịch lại PDF mới, vùng nhớ blob cũ vẫn bị giữ lại trong WebView.
2. **Live preview biên dịch thừa khi di chuyển con trỏ (`ui/src/hooks/useCompiler.ts`)**:
   - `useEffect` live preview (debounce 650ms) có dependency `[files, livePreview, handleCompile, scope]`, trong khi `handleCompile` lại phụ thuộc vào `cursorLine`. Do đó ở chế độ `full`, chỉ cần người dùng di chuyển con trỏ chuột giữa các dòng (không hề sửa nội dung `files`) cũng kích hoạt `handleCompile` lại sau 650ms.
3. **Lỗi escape chuỗi LaTeX trong `ui/src/data/themes/book.ts`**:
   - `oxlint` phát hiện hàng loạt cảnh báo `eslint(no-useless-escape)` như `\chapter` (dòng 8) và `\|` (dòng 123, 130, 134, 136...) do viết thiếu một dấu `\\` trong template string. Chuỗi thực tế khi chèn vào `.tex` bị mất dấu `\` của lệnh LaTeX.

---

## 3. Chất lượng mã nguồn & Cảnh báo `oxlint` (30 warnings, 0 errors)

- **`react(refs)` — Cập nhật ref ngay trong render**:
  - `ui/src/App.tsx` (dòng 94–95): gán `engineSetterRef.current = ...` và `fallbackCompileRef.current = ...` trực tiếp trong thân render.
  - `ui/src/hooks/useSessionWorkspace.ts` (dòng 34): gán `callbacksRef.current = { ... }` trong render.
  - *Cách khắc phục*: Đưa việc cập nhật ref vào `useEffect` (hoặc truyền callback ổn định) để tương thích hoàn toàn với React Compiler / Concurrent Mode.
- **`react(set-state-in-effect)`**:
  - `ui/src/components/editor/pdf/PdfSyncViewport.tsx` (dòng 39): gọi `setCurrentPage(totalPages)` đồng bộ trong `useEffect`. Nên tính `const safePage = Math.min(currentPage, totalPages)` trực tiếp lúc render.
- **`react(only-export-components)`**:
  - `ui/src/components/modals/workspace/shared.tsx`: xuất chung các React components (`NavItem`, `ActionRow`, `DemoCard`) với hằng số và hàm tiện ích (`fmtSize`, `fmtDate`, `fold`, ...), làm mất tác dụng React Fast Refresh khi sửa file này. Nên tách phần hàm/hằng số sang `utils.ts`.
- **Quản lý timer (`setTimeout`)**:
  - Có 11 lệnh `setTimeout` rải ở 9 file (`App.tsx`, `useSessionWorkspace.ts`, `useProjectFiles.ts`, `useCompiler.ts`, `LibraryManagerModal.tsx`, `DocumentStyleModal.tsx`, `PdfSyncViewport.tsx`, ...), phần lớn không lưu timer ref để `clearTimeout` khi component unmount hoặc khi gọi liên tiếp (ví dụ highlight/flash `1200ms`/`1500ms`).
- **2 chỗ `any` còn sót**: Cần thay thế 2 kiểu `any` trong `ui/src/services/ipc/latexAnalysis.ts` bằng interface cụ thể.

---

## 4. Hiệu năng & Tối ưu Bundle

- **Chunk chính vượt ngưỡng 500 KB**:
  - `npm run build` cảnh báo `dist/assets/index-*.js` đạt **`503.08 KB`** (`153.86 KB` gzip) vì chưa sử dụng `React.lazy` + `Suspense` cho 4 modal toàn màn hình (`WorkspaceModal`, `LibraryManagerModal`, `DocumentStyleModal`, `CommandPalette`) và dữ liệu `data/themes/*` đang được nạp ngay ở bundle khởi động.
  - Tách lazy-load cho các modal sẽ giảm đáng kể thời gian khởi động WebView ban đầu và xóa cảnh báo chunk của Vite.
- **Phân tích outline đồng bộ theo từng phím gõ**:
  - `App.tsx` chạy `IpcService.parseOutline(masterContent, files, rootFileName)` và `IpcService.findActiveBlock(...)` trực tiếp trong `useMemo` phụ thuộc `files` — nên bọc `files` hoặc nội dung bằng `useDeferredValue` để giữ độ mượt gõ phím với tài liệu lớn nhiều chương.

---

## 5. Trải nghiệm người dùng (UX), Design System & Accessibility

- **12 lời gọi `alert()` / `confirm()` native**:
  - Nằm tại 6 file (`useCompiler.ts` x4, `LibraryManagerModal.tsx` x3, `WorkspaceModal.tsx` x2, `useProjectFiles.ts` x1, `useSessionWorkspace.ts` x1, `ProjectFilesPanel.tsx` x1).
  - Hộp thoại hệ điều hành chặn luồng JS và lệch hoàn toàn với giao diện tối của ứng dụng — nên thay bằng hệ thống **Toast notification** và **ConfirmDialog** dùng chung trong `components/ui/`.
- **Màu sắc hardcode rải rác**:
  - Có hơn 35 chỗ hardcode màu hex nền (`bg-[#09090B]`, `bg-[#0E0E12]`, `bg-[#0B0B0E]`, `bg-[#121215]`) rải ở 17 file. Nên chuẩn hóa thành CSS variables / semantic classes trong `tailwind.config.js` (ví dụ `bg-surface-base`, `bg-surface-panel`, `bg-surface-elevated`).
- **Accessibility (a11y)**:
  - Toàn bộ modal hiện chưa có `role="dialog"`, `aria-modal="true"`, `aria-labelledby`, và chưa có focus trap khi mở bằng bàn phím.

---

## 6. Kiểm thử (Testing) & Đề xuất lộ trình

- **Hiện trạng**: Đã có `9` unit test cho 4 module thuần (`latexAnalysis`, `packageCatalog`, `rootIncludes`, `styleLine`), chưa có test cho custom hooks (`useCompiler`, `useProjectFiles`, `useSessionWorkspace`) và các UI components tương tác.
- **Đề xuất ưu tiên xử lý (gợi ý cho `plan-003`)**:
  1. **Sửa lỗi kỹ thuật ngay**: `URL.revokeObjectURL` trong `PdfSyncViewport.tsx`, bỏ `cursorLine` khỏi trigger live-preview của `useCompiler.ts` ở chế độ `full`, sửa escape `\\` trong `data/themes/book.ts`, xử lý hết 30 cảnh báo `oxlint` (refs, `setCurrentPage`, tách `workspace/utils.ts`).
  2. **Tối ưu bundle & UX**: Lazy-load 4 modal nặng (`React.lazy` + `Suspense`), thay `alert`/`confirm` bằng `Toast` + `ConfirmDialog`.
  3. **Mở rộng test & a11y**: Thêm test cho `useCompiler` / `useProjectFiles` (mock `IpcService`), bổ sung `role="dialog"` / `aria-modal` cho modals và semantic color tokens.
