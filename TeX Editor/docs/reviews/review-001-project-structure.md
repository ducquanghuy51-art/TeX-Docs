# Đánh giá cấu trúc thư mục, tổ chức và đặt tên file

- **Ngày đánh giá**: 2026-12-02
- **Phạm vi**: Toàn bộ workspace `TeX Editor` (83 thư mục, 298 file không tính `target/`, `ui/node_modules/`, `ui/dist/`)

---

## 1. Điểm mạnh

- **Kiến trúc Rust Workspace rõ ràng**: `Cargo.toml` ở thư mục gốc tách tốt các crate theo trách nhiệm (`crates/fasttex-daemon`, `crates/fasttex-diagnostics`, `crates/fasttex-synctex`, `crates/fasttex-cli`) và tách riêng lớp desktop app tại `src-tauri/`.
- **Quy ước đặt tên code chính thống nhất theo từng ngôn ngữ**:
  - Rust (`crates/`, `src-tauri/src/`): chuẩn `snake_case.rs` (`block_scanner.rs`, `project_db.rs`).
  - React/TypeScript (`ui/src/`): chuẩn `PascalCase.tsx` cho component (`LatexMonacoEditor.tsx`, `PdfSyncViewport.tsx`) và `camelCase.ts` cho data/services/types (`packageCatalog.ts`, `rootIncludes.ts`).
- **Tổ chức `demos/` đồng bộ ở cấp project**: 18 dự án mẫu trong `demos/` đều có cấu trúc chung `demo.json` + `main.tex`.

---

## 2. Các vấn đề cần khắc phục

### A. Rác thử nghiệm, file tạm và bản backup trong thư mục làm việc (Nghiêm trọng)

- **Thư mục backup thủ công nằm ngay root**: `_backup_sqlite_layer_20261031/` chứa nguyên bản sao cũ của `src-tauri/` và `ui/` (gồm cả các file >1.000 dòng như `App.tsx`, `db.rs`). Dễ gây nhầm lẫn khi tìm kiếm/grep hoặc IDE tự động index.
- **13 file tạm/test xả ngay ở thư mục gốc**: `exam_out-1.png`, `exam_perfect_out-1.png`, `scratch_exam.aux`, `test_both_pdflatex_out-1.png`, `test_both_xetex_out-1.png`, `test_render_audino.aux`, `test_render_audino.log`, `test_render_audino.pdf`, `test_render_audino.tex`, `test_render_out-1.png`, `test_vn_xetex_out-1.png`, `texput.log` (cùng các file tạm tương tự ở root).
- **Thiếu `.gitignore` ở thư mục gốc**: Hiện chỉ có `ui/.gitignore`, chưa có `.gitignore` ở root để chặn `target/`, `*.aux`, `*.log`, `*.synctex.gz`, `*.fmt`, `.fasttex/`.
- **Thư mục `tests/sample/` lẫn lộn fixture và build cache**: Chứa sẵn file biên dịch (`.aux`, `.log`, `.pdf`, `.toc`) và đặc biệt có cache lồng nhau `tests/sample/.fasttex/.fasttex/shadow/` cùng file `.fmt` nặng ~4.7 MB (`pdflatex_eda3ca0e9c554544.fmt`).

### B. Trùng lặp và lệch phiên bản `builtin_packages/` (Nghiêm trọng)

Hiện đang có **3 bản `builtin_packages/`** nằm ở 3 nơi khác nhau và **đã bị lệch nội dung**:

| Vị trí | Số file | `fastcolors.sty` | `fasttypography.sty` |
| :--- | :---: | :---: | :---: |
| `builtin_packages/` | 26 | 189 dòng (7.3 KB) | 155 dòng (5.1 KB) |
| `src-tauri/builtin_packages/` | 3 | 189 dòng (7.3 KB) | 136 dòng (4.3 KB) |
| `crates/fasttex-daemon/builtin_packages/` | 3 | 113 dòng (4.0 KB) | 136 dòng (4.3 KB) |

Việc sao chép thủ công làm mất "Single Source of Truth" — sửa ở một nơi sẽ dễ bỏ sót hai nơi còn lại.

### C. Tổ chức module & các file quá lớn (Trung bình)

- **Đặt nhầm dữ liệu vào thư mục `types/`**: `ui/src/types/theme.ts` dài **1.663 dòng (~80 KB)** nhưng phần lớn là dữ liệu hằng số `DOCUMENT_CATEGORIES`, chỉ có 3 type/interface (`DocumentCategoryId`, `DocumentStyleOption`, `DocumentCategory`). Nên giữ phần định nghĩa kiểu ở `ui/src/types/theme.ts` và chuyển dữ liệu sang `ui/src/data/`.
- **Các file lớn ôm nhiều trách nhiệm ("God files")**:
  - Frontend: `ui/src/App.tsx` (973 dòng), `ui/src/services/ipc.ts` (833 dòng), `ui/src/components/WorkspaceModal.tsx` (815 dòng).
  - Backend: `src-tauri/src/session.rs` (881 dòng), `src-tauri/src/main.rs` (709 dòng — nên tách Tauri commands ra module riêng `commands/`), `crates/fasttex-daemon/src/shadow.rs` (631 dòng).
- **`ui/src/components/` còn phẳng (flat)**: 18 component đang để chung một cấp (lẫn lộn layout, modal, editor, sidebar, menu). Khi dự án lớn thêm sẽ khó tìm và khó tái sử dụng.
- **File boilerplate chưa dọn**: `ui/src/assets/` vẫn còn `hero.png`, `react.svg`, `vite.svg` từ template Vite ban đầu.

### D. Thiếu nhất quán trong đặt tên file & thư mục (Trung bình)

- **Trong `builtin_packages/`**:
  - Pha trộn 3 kiểu đặt tên: `kebab-case` (`fasttheme-book-academic.sty`), viết liền (`fastcolors.sty`, `olympiadbook.sty`), và `snake_case` (`test_audino.sty`).
  - File `builtin_packages/test_audino.sty` (575 dòng) mang tiền tố `test_` nhưng nằm trong thư mục package chính thức và được `fasttheme-education-audino.sty` dùng — nên đổi tên phản ánh đúng vai trò production (ví dụ `audino.sty` hoặc gộp vào `fasttheme-education-audino.sty`).
- **Giữa `demos/` và `fasttheme-*.sty`**:
  - Tiền tố bị viết tắt lệch nhau: `biz-*` vs `fasttheme-business-*`, `edu-*` vs `fasttheme-education-*`.
  - Thư mục con bên trong `demos/` trộn lẫn tiếng Anh (`chapters/`, `sections/`) và tiếng Việt không dấu (`de-thi/`, `phan/`, `bai/`).
- **Trong `tests/sample/`**: Dùng `snake_case` (`book_tech.tex`, `education_exam.tex`) trong khi `demos/` dùng `kebab-case` (`book-tech`, `edu-exam`).
