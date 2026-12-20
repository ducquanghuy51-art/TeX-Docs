---
trigger: always_on
description: Phân cấp dự án tổng thể/dự án con, tổ chức thư mục docs/ và quy ước đặt tên tài liệu
---

# Quy tắc Phân cấp Dự án & Tài liệu `docs/`

1. **Phân cấp dự án (`TeX-Compute Packages`):**
   - Thư mục gốc (`TeX-Compute Packages/`) là **dự án tổng thể**: lưu quy tắc chung, tài liệu kiến trúc/kế hoạch/đánh giá cấp workspace trong `docs/`, cấu hình Git (`.gitignore`), và kho dự phòng `_backups/` (**chỉ đọc**, không chỉnh sửa trực tiếp).
   - Các thư mục gói `*Compute/` (`FuncCompute`, `GeoCompute`, `GraphCompute`, `LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `StatCompute`, `TrigCompute`) là các **dự án con** độc lập trong dự án lớn (thư mục thường trong Git monorepo `TeX Docs`, không phải submodule).

2. **Tổ chức thư mục `docs/` (áp dụng cho dự án tổng thể và tương tự cho các dự án con):**
   - Tài liệu phải đặt tập trung trong `docs/` với các thư mục con chuẩn:
     - `docs/design/` — Đặc tả thiết kế, kiến trúc, quy chuẩn cấu trúc.
     - `docs/plans/` — Kế hoạch triển khai, lộ trình thực thi.
     - `docs/reviews/` — Báo cáo rà soát, kiểm toán, đánh giá.
     - `docs/templates/` — Khuôn mẫu dùng chung cấp dự án tổng thể (`examples/`, `class-sync-demo/`).
   - Tài liệu quy chuẩn gốc của dự án đặt tại `docs/design/design-000_2026-12-02_package-structure-rules.md`.

3. **Quy ước đặt tên tệp tài liệu trong `docs/`:**
   - Định dạng bắt buộc: `<tiền-tố>-<STT>_<YYYY-MM-DD>_<nội-dung-ngắn-không-dấu>.md`
   - Tiền tố theo thư mục con:
     - `docs/design/` → `design-` (ví dụ: `design-001_2026-12-02_kien-truc-tong-the.md`)
     - `docs/plans/` → `plan-` (ví dụ: `plan-001_2026-12-02_chuan-hoa-tai-lieu.md`)
     - `docs/reviews/` → `rev-` (ví dụ: `rev-001_2026-12-02_danh-gia-cau-truc.md` hoặc `rev-001_2026-12-02_for-plan-001_<mo-ta>.md`)
   - `<STT>`: 3 chữ số tăng dần (`001`, `002`, ...; `000` dành cho quy tắc gốc).
   - `<YYYY-MM-DD>`: ngày chuẩn ISO-8601.
   - `<nội-dung>`: chữ thường (`lowercase`), không dấu tiếng Việt, nối từ bằng `-`. Ngăn cách 3 cụm chính bằng `_`.

4. **Trạng thái chuyển tiếp với dữ liệu cũ:**
   - Toàn bộ tài liệu cấp dự án tổng thể (`design/`, `plans/` ở gốc) đã được chuyển về `docs/`; riêng tại 9 gói con vẫn còn các thư mục `design/`, `plans/`, `reviews/` cũ ở cấp 1 (`gate/check.py` ở 9 gói hiện vẫn kiểm tra `plans/` ở cấp 1).
   - Mọi tài liệu mới ở dự án tổng thể phải đặt vào `docs/{design,plans,reviews}/`. Ở các dự án con, không tự ý di chuyển hàng loạt thư mục cũ làm hỏng `gate/check.py` nếu chưa có yêu cầu migration đồng bộ; khi tạo mới, tuân thủ quy ước đặt tên và kiểm tra trạng thái `docs/` vs `plans/` của gói đó.

5. **Quy tắc Bắt buộc Cập nhật Quy tắc sau Chuẩn hóa:**
   - Sau khi hoàn tất bất kỳ đợt chuẩn hóa nào (`design-NNN`) và kiểm chứng đạt yêu cầu, **bắt buộc** phải ghi tóm tắt ràng buộc vào `AGENTS.md` và cập nhật/tạo tệp quy tắc tương ứng trong `.agents/rules/` trước khi kết thúc công việc, bảo đảm mọi phiên làm việc tiếp theo đều tuân thủ nghiêm ngặt.
