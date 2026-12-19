# Review 001: Tình trạng Git của `TeX Docs` và đề xuất

> Ngày khảo sát: 2026-12-19. Phạm vi: `D:\texdocs` và ba repo GitHub liên quan.
> Cách kiểm tra: chỉ đọc. Việc so sánh dùng một bare repo tạm ngoài workspace; không `init`, commit hay push gì trong dự án.

## 1. Kết luận

- `D:\texdocs` **không phải Git repo**. Mọi thay đổi trong `TeX Editor/`, `TeX Packages/`, `scripts/`, `docs/` hiện không được theo dõi.
- Lịch sử vẫn còn trên GitHub. Nội dung trên máy chỉ lệch `TeX-Docs@main` ở 2 tệp, nên nối lại được mà không mất gì.
- Đề xuất: **nối lại `D:\texdocs` vào `TeX-Docs`, giữ `TeX Trade App` là repo độc lập**.

## 2. Hiện trạng

### 2.1 Trên máy

| Thư mục | `.git` | Dung lượng | Trạng thái |
| :--- | :--- | :--- | :--- |
| `D:\texdocs` (gốc) | Không | 248 MB (cả workspace) | Chưa được quản lý |
| `TeX Editor/` | Không | 2,2 MB | Chưa được quản lý |
| `TeX Packages/TeX-Compute Packages/` | Không | 48 MB | Chưa được quản lý, không có submodule |
| `TeX Packages/TeX-Style Packages/` | Không | 185 MB | Chưa được quản lý |
| `TeX Trade App/` | **Có** | 14 MB | `main` = `origin/main` (`3c7d093`), sạch lúc clone |

Cấu hình Git 2.56.1: `core.autocrlf=true` (mức system); `user.name` và `user.email` **chưa thấy trong cấu hình global**, cần đặt trước khi commit.

### 2.2 Trên GitHub (`ducquanghuy51-art`)

| Repo | Hiển thị | Nhánh `main` | Ghi chú |
| :--- | :--- | :--- | :--- |
| `TeX-Docs` | **Public** | `75a8c1f`, 3 commit (2026-12-07) | Monorepo, không có submodule |
| `FastTeX` | **Public** | `c7ef367`, 2 commit (2026-12-07) | Trùng khớp `TeX Editor/` trên máy |
| `Euleria` | **Public** | `3c7d093`, 4 commit (2026-12-04) | Nguồn của `TeX Trade App/` |

### 2.3 Chênh lệch giữa máy và `TeX-Docs@main` (không tính `TeX Trade App`)

| Tệp | Khác biệt |
| :--- | :--- |
| `scripts/setup-texlive.ps1` | Có trên GitHub, **không có trên máy** (32 dòng) |
| `docs/guides/github-sync-guide.md` | Nội dung khác nhau |

Khả năng cao bản trên máy được tải về (không qua `git clone`) trước commit cuối `75a8c1f`; đây là suy luận, chưa xác minh.

### 2.4 Tài liệu không còn khớp thực tế

| Nơi ghi | Nội dung | Thực tế |
| :--- | :--- | :--- |
| `AGENTS.md` §1 | Một repo duy nhất ở gốc | Đúng với GitHub, chưa đúng trên máy |
| `README.md` | `TeX Editor` là repo riêng, Compute có submodules | Không có `.git`, không có submodule |
| `plan-001` §2 | Không `git init` ở gốc; 9 submodules | Mâu thuẫn với `AGENTS.md` |
| `github-sync-guide.md` | Đường dẫn `D:\Docs Business\TeX Docs` | Máy này dùng `D:\texdocs` |
| `scripts/dev.ps1 status` | Kiểm tra Git của Editor và Compute | Hai thư mục này không còn là repo |

### 2.5 Rủi ro

1. **Mất công việc:** ngoài `TeX Trade App`, không có lịch sử hay điểm khôi phục cục bộ.
2. **Công khai:** cả ba repo đều public. Cần xác nhận đây là chủ ý, đặc biệt với bộ gói sách và 579 tệp PDF. Chưa rà bản quyền nội dung.
3. **Hai nguồn cho TeX Editor:** `FastTeX` và thư mục trong `TeX-Docs` sẽ lệch nhau nếu chỉ cập nhật một nơi.
4. **Khóa Firebase:** `TeX Trade App/firebase-applet-config.json` chứa API key dạng Google, nằm trong repo public. Khóa web Firebase được thiết kế để công khai, nhưng cần kiểm tra `firestore.rules`, giới hạn khóa theo domain và quota. Chưa đánh giá các rules này.
5. **Dung lượng:** không có tệp nào trên 20 MB (lớn nhất khoảng 5,8 MB, một PDF). Hiện chưa cần Git LFS; PDF sinh ra nhiều lần sẽ làm repo phình dần.

Quét tên tệp và vài mẫu khóa phổ biến ngoài `TeX Trade App` không thấy bí mật (chỉ có `.env.example`). Đây không phải kiểm toán bảo mật đầy đủ, và chưa quét lịch sử commit.

## 3. Đề xuất

### 3.1 Phương án

| Phương án | Ưu | Nhược |
| :--- | :--- | :--- |
| **A. Monorepo `TeX-Docs` + `TeX Trade App` độc lập (đề xuất)** | Khớp `AGENTS.md` và GitHub; giữ lịch sử; app web có vòng đời, triển khai riêng | Hai repo cần commit riêng |
| B. Gộp cả Euleria vào monorepo (`git subtree`) | Một repo duy nhất | Trộn app Next.js với hệ LaTeX; đồng bộ ngược khó hơn |
| C. Submodule | Ghim được phiên bản | Thao tác phức tạp, chưa có nhu cầu ghim |
| D. `git init` mới ở gốc | Nhanh | Mất liên kết lịch sử, push bị từ chối trừ khi ép |

### 3.2 Các bước cho phương án A

Chạy từng lệnh tại `D:\texdocs`. Các bước này không ghi đè tệp đang có, trừ bước 4.

1. Nối lại lịch sử:

```powershell
git init -b main
git remote add origin https://github.com/ducquanghuy51-art/TeX-Docs.git
git fetch origin
git reset origin/main
git branch -u origin/main
```

2. Thêm vào `.gitignore` gốc, **trước mọi lệnh `git add`**:

```gitignore
# Repo độc lập
/TeX Trade App/

# Bí mật
.env
.env.*
!.env.example
```

3. Xem khác biệt: `git status` và `git diff`.
4. Lấy lại tệp thiếu: `git restore scripts/setup-texlive.ps1`. Với `github-sync-guide.md`, đọc diff rồi mới chọn giữ bản nào.
5. Đặt danh tính cho repo (`git config user.name`, `git config user.email`; nên dùng email `noreply` của GitHub vì repo public), rồi commit.
6. Push sau khi đã xem lại nội dung commit.

### 3.3 Quy ước sau khi nối lại

- **FastTeX:** chọn một nguồn chính là `TeX-Docs/TeX Editor`. Nên lưu trữ (archive) repo `FastTeX`, hoặc chỉ cập nhật nó bằng `git subtree push` khi phát hành.
- **Nhánh:** `main` luôn chạy được; việc lớn làm trên `feat/<ten>`, `fix/<ten>`.
- **Commit:** theo dạng đang dùng (`feat:`, `docs:`...), mỗi commit một phạm vi, ví dụ `feat(geocompute): ...`.
- **Xuống dòng:** thêm `.gitattributes` ở gốc (`* text=auto eol=lf`, `*.ps1 eol=crlf`) để thống nhất với các `.gitattributes` trong từng dự án sách.
- **PDF:** chỉ commit PDF cần làm mốc đối chiếu hoặc tài liệu phát hành.
- **Tài liệu:** sửa `README.md`, `plan-001` §2, `github-sync-guide.md` và `dev.ps1 status` theo mô hình monorepo.

## 4. Việc cần bạn quyết định

1. Chọn phương án (đề xuất A).
2. Giữ public hay chuyển private cho `TeX-Docs`.
3. Số phận repo `FastTeX`.
