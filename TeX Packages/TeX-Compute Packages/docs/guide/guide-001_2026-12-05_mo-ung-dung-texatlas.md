# Hướng dẫn Mở Ứng dụng `TeXAtlas`

- **Ngày tạo:** `2026-12-05`
- **Thư mục ứng dụng:** `TeXAtlas/`

---

## 1. Lệnh mở ứng dụng (Development Server)

Chạy từ thư mục gốc của workspace (`TeX-Compute Packages/`):

```powershell
npm run dev --prefix TeXAtlas
```

Hoặc di chuyển vào thư mục `TeXAtlas/` rồi chạy:

```powershell
cd TeXAtlas
npm run dev
```

Sau khi server khởi động (cấu hình trong `TeXAtlas/package.json`: `vite --port=3000 --host=0.0.0.0`), mở trình duyệt tại:

- `http://localhost:3000`

---

## 2. Các lệnh bổ sung thường dùng

- **Cài đặt dependencies** (nếu chưa có `node_modules/`):
  ```powershell
  npm install --prefix TeXAtlas
  ```
- **Đồng bộ lại dữ liệu 9 gói `*Compute` lên `TeXAtlas`:**
  ```powershell
  node TeXAtlas/scripts/sync-compute-libraries.mjs
  ```
- **Kiểm tra TypeScript (`tsc --noEmit`):**
  ```powershell
  npm run lint --prefix TeXAtlas
  ```
- **Build bản production & xem trước (`preview`):**
  ```powershell
  npm run build --prefix TeXAtlas
  npm run preview --prefix TeXAtlas
  ```
