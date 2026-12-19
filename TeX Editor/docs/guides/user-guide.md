# Hướng dẫn sử dụng TeX Live Turbo Studio (FastTeX)

Tài liệu này hướng dẫn cách chạy thử nhanh ứng dụng, sử dụng các chế độ làm việc, phím tắt và công cụ dòng lệnh đi kèm.

---

## 1. Yêu cầu môi trường

- **Node.js & npm**: dùng để chạy hoặc build giao diện (`ui/`).
- **Rust toolchain (`cargo`)**: dùng để biên dịch backend Tauri (`fasttex-studio`) và công cụ CLI (`fasttex-cli`).
- **TeX Live** (`pdflatex`, `xelatex`, `lualatex`, `latexmk` có trong `PATH`): chỉ bắt buộc khi bạn muốn biên dịch PDF thật trên máy. *(Nếu chỉ xem giao diện trên trình duyệt, không cần TeX Live.)*

---

## 2. Chạy thử nhanh nhất (Quick Start)

Mở terminal tại thư mục gốc của dự án (`TeX Editor/`) và chọn một trong ba cách sau:

### Cách 1 — Chạy ứng dụng Desktop đầy đủ (Tauri — Khuyên dùng)

Cài đặt dependencies giao diện (chỉ cần làm 1 lần):

```bash
npm install --prefix ui
```

Khởi chạy ứng dụng desktop ở chế độ phát triển:

```bash
npm --prefix ui exec tauri dev
```

*(Hoặc nếu đã build UI sẵn bằng `npm run build --prefix ui`, bạn có thể chạy trực tiếp backend bằng `cargo run --bin fasttex-studio`.)*

### Cách 2 — Xem nhanh giao diện trên trình duyệt (Chế độ mô phỏng)

Phù hợp khi muốn thử nhanh UI mà không cần Rust hoặc TeX Live:

```bash
npm install --prefix ui
npm run dev --prefix ui
```

Mở trình duyệt tại địa chỉ Vite hiển thị (mặc định `http://localhost:5173`). Ở chế độ này, các lệnh IPC được mô phỏng cục bộ qua `ui/src/services/ipc/mock.ts`.

### Cách 3 — Dùng nhanh qua CLI (`fasttex`)

Kiểm tra các engine TeX Live đã cài đặt trên máy:

```bash
cargo run -p fasttex-cli -- check-engines
```

Biên dịch một file `.tex` mẫu (tự động cache `.fmt` và không xả rác `.aux`/`.log` ra thư mục gốc):

```bash
cargo run -p fasttex-cli -- build tests/sample/document.tex
```

Biên dịch nhanh riêng khối lệnh tại một dòng cụ thể (`Focus Mode`):

```bash
cargo run -p fasttex-cli -- focus tests/sample/document.tex --line 12
```

Theo dõi file và tự động biên dịch lại khi lưu (`Watch Mode`):

```bash
cargo run -p fasttex-cli -- watch tests/sample/document.tex
```

---

## 3. Hai chế độ làm việc trong ứng dụng

- **External Mode** *(làm việc trực tiếp trên file/thư mục `.tex`)*: Mở một file `.tex` hoặc thư mục dự án có sẵn trên đĩa. Toàn bộ file phụ (`.aux`, `.log`, `.synctex.gz`, `.fmt`) được tách riêng vào thư mục ẩn `.fasttex/shadow/` để thư mục gốc luôn sạch sẽ.
- **Project Mode** *(file dự án `.ftproj`)*: Đóng gói toàn bộ mã nguồn `.tex`, gói phụ và hình ảnh vào một file SQLite `.ftproj` duy nhất. Hỗ trợ **Import** từ thư mục/file có sẵn và **Export** ra thư mục độc lập khi cần chia sẻ.

---

## 4. Các tính năng chính

- **Full vs Focus Mode**:
  - **Full**: Biên dịch toàn bộ tài liệu, tự động tách phần preamble để cache thành file `.fmt` giúp những lần biên dịch sau nhanh hơn đáng kể.
  - **Focus**: Chỉ cắt riêng môi trường (`\begin{...} ... \end{...}`) hoặc đoạn văn bản ngay tại con trỏ để xem trước tức thì.
- **Chọn TeX Engine**: Hỗ trợ chuyển đổi giữa `pdflatex`, `xelatex`, `lualatex` và `latexmk` ngay trên thanh TopBar hoặc Command Palette.
- **Mẫu dự án & Document Styles**: Tích hợp sẵn 18 dự án mẫu trong `demos/` và bộ style theo nhóm (`book`, `paper`, `business`, `education`) qua hộp thoại **Document Style** và **Workspace**.
- **Library Manager (`Ctrl/Cmd + L`)**: Xem, chỉnh sửa và quản lý các gói `.sty` tích hợp (`fastcolors.sty`, `fastspacing.sty`, `fasttypography.sty`, `fasttheme*.sty`, `audino.sty`, lớp `tsbook` cùng `tsstyle-olympiad-contest.sty`) cũng như gói người dùng lưu tại `~/.fasttex/packages`.
- **SyncTeX 2 chiều & Diagnostics**: Nhấp từ mã nguồn sang vị trí tương ứng trên PDF (Forward Search) hoặc ngược lại (Inverse Search), kèm bảng phân tích lỗi/cảnh báo chi tiết từ log TeX.

---

## 5. Phím tắt nhanh

| Phím tắt | Chức năng |
| :--- | :--- |
| `Ctrl + Enter` *(macOS: `Cmd + Enter`)* | Biên dịch toàn bộ tài liệu (`Full Mode`) |
| `Alt + Enter` | Biên dịch nhanh khối tại con trỏ (`Focus Mode`) |
| `Ctrl + K` *(macOS: `Cmd + K`)* | Mở **Command Palette** |
| `Ctrl + B` *(macOS: `Cmd + B`)* | Ẩn / hiện **Sidebar** |
| `Ctrl + L` *(macOS: `Cmd + L`)* | Mở **Library Manager** (quản lý gói `.sty`) |
| `Ctrl + Shift + D` *(macOS: `Cmd + Shift + D`)* | Ẩn / hiện **Diagnostics Drawer** (lỗi & cảnh báo) |
| `Ctrl + Shift + E` *(macOS: `Cmd + Shift + E`)* | Xuất file **PDF** |

---

## 6. Xử lý nhanh lỗi thường gặp

- **Không tìm thấy engine TeX**: Chạy `cargo run -p fasttex-cli -- check-engines` để xác nhận `pdflatex` / `xelatex` / `lualatex` đã có trong `PATH` hệ thống.
- **Lỗi font hoặc thiếu `fontspec` khi dùng `audino.sty` / mẫu `edu-audino`**: Chuyển engine sang **`xelatex`** hoặc **`lualatex`** (gói này yêu cầu OpenType fonts, không chạy trên `pdflatex`).
- **Thay đổi preamble nhưng bản preview chưa cập nhật**: Thực hiện **Purge Cache** từ giao diện để làm mới file `.fmt` đã lưu đệm.
