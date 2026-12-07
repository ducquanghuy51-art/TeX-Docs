# Hướng dẫn Đẩy `TeX Docs` lên GitHub & Kéo về Máy khác

Tài liệu này hướng dẫn cách đẩy toàn bộ monorepo `TeX Docs` lên GitHub và thiết lập lại môi trường phát triển nguyên vẹn trên một máy tính mới.

---

## 1. Đẩy Monorepo `TeX Docs` lên GitHub

### Lần đầu tiên
1. Truy cập GitHub và tạo một repository trống mới (ví dụ `TeX-Docs`), **không** tích chọn tạo sẵn `README.md`, `.gitignore` hay `license`.
2. Mở terminal tại thư mục gốc `D:\Docs Business\TeX Docs` và chạy:

```powershell
git remote add origin https://github.com/<tai-khoan-cua-ban>/TeX-Docs.git
git push -u origin main
```

### Các lần cập nhật sau
Khi có thay đổi mới trong `TeX Editor`, `TeX Packages`, `scripts/` hoặc `docs/`:

```powershell
git status -sb
git add -A
git commit -m "<mo-ta-thay-doi>"
git push
```

---

## 2. Kéo về & Thiết lập trên Máy khác

### Yêu cầu môi trường trên máy mới
Cài đặt tự động **Git**, **Node.js (LTS)**, **Rust**, **Python** chỉ với 1 lệnh PowerShell (`winget` có sẵn trên Windows 10/11):

```powershell
winget install Git.Git OpenJS.NodeJS.LTS Rustlang.Rustup Python.Python.3.12 -e --accept-package-agreements --accept-source-agreements
```

*(Tùy chọn TeX Live: nếu chưa có TeX Live, có thể cài qua `winget install TeXLive.TeXLive -e --accept-package-agreements --accept-source-agreements`, **hoặc** dùng bản đóng gói `texlive-2025-portable.tar` mang theo từ máy cũ: giải nén vào `C:\` rồi chạy `.\scripts\setup-texlive.ps1`)*

```powershell
# Neu dung ban TeX Live dong goi (copy texlive-2025-portable.tar sang may moi):
tar -xf D:\texlive-2025-portable.tar -C C:\
.\scripts\setup-texlive.ps1
```

Sau khi clone repo về, bạn cũng có thể chạy script kiểm tra & cài phần còn thiếu:

```powershell
.\scripts\setup-env.ps1
```

> **Lưu ý**: Sau khi cài xong lần đầu, hãy **mở lại một cửa sổ PowerShell mới** để cập nhật biến môi trường `PATH`.

### Các bước kéo về và chạy
Mở PowerShell tại thư mục muốn lưu dự án và chạy lần lượt:

```powershell
# 1. Clone toàn bộ monorepo
git clone https://github.com/<tai-khoan-cua-ban>/TeX-Docs.git
cd TeX-Docs

# 2. Cài đặt dependencies cho UI của TeX Editor (và TeXAtlas nếu cần)
npm install --prefix "TeX Editor/ui"
npm install --prefix "TeX Packages/TeX-Compute Packages/TeXAtlas"

# 3. Kiểm tra gate, unpack các gói *Compute và đồng bộ sang ~/.fasttex/packages
.\scripts\dev.ps1 release-sync

# 4. Build và mở FastTeX Studio
.\scripts\dev.ps1 editor
```

---

## 3. Lưu ý Quan trọng

- **Thư mục gói cục bộ (`~/.fasttex/packages`)**: Nằm ngoài repo nên không đi theo Git; bước `.\scripts\dev.ps1 release-sync` (hoặc `.\scripts\sync-packages.ps1`) sẽ tự động tái tạo đầy đủ trên máy mới.
- **Tệp lớn & artifact đã được `.gitignore` loại trừ**: `node_modules/`, `target/`, `build/`, `.cache/`, `_backups/`, `Raw/`, `raw/` (các PDF tham khảo dung lượng lớn >20–250 MB) không được đẩy lên GitHub để tránh vượt giới hạn 100 MB của GitHub.
- **Mở workspace IDE**: Mở tệp [`.vscode/tex-docs.code-workspace`](../../.vscode/tex-docs.code-workspace) trong VS Code / Antigravity để có sẵn toàn bộ thư mục con và tasks.
