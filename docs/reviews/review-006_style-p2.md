# Báo cáo P2: lõi `tsbook`

> Ngày: 2026-12-19. Kế hoạch: [plan-002](../plans/plan-002_tex-style-standardization.md), mục 7. Chỉ đo trên máy này (TeX Live 2026, Windows).

## 1. Đã có

- `Library/core/`: lớp `tsbook`, 16 mô-đun, một tệp Lua, 6 test, `conformance.tex`, `user-guide.md`, `api-reference.md`.
- `Library/styles/plain/`, `Library/template/`, `Library/AGENTS.md`.
- Mọi nhóm **chuẩn** và **mở rộng** của [bảng kiểm kê](../design/component-inventory.md) có lệnh trong lõi.

## 2. Đã kiểm

- `verify-style.ps1` đạt: `check-style` 0 lỗi; `conformance` và `showcase` dựng từ cài đặt phẳng; `l3build check` đạt.
- Bộ test công cụ của P1 vẫn đạt.
- `conformance` dựng được với `solutions=end`/`hide`, `color=gray`, `lang=en`, `paper=b5`, `mode=print`, `draft`,
  `compute={calc}`; xem bằng mắt bản mặc định và bản in đen trắng tiếng Anh.

## 3. Cổng ra P2

Đạt theo kiểm tra máy. Điều kiện “không style nào cần định nghĩa lại `\Book...`” **chỉ kiểm được ở P3**.

## 4. Hạn chế

- Phần lớn thành phần mới có trình bày mặc định ở mức tối thiểu; chưa rà đẹp xấu từng cái.
- Test phủ việc gọi được mọi lệnh và kiểm giá trị của số đếm, đáp án, token, lề; không so hình.
  Chưa đo con số phủ 85% của QA-1.
- Chưa có baseline ảnh cho `plain`: cần bạn duyệt bằng mắt rồi chạy `style-visual.mjs approve plain`.
- Ghi chú lề: nhiều ghi chú trên một trang vẫn có thể tràn đáy. Chưa thử trang hai cột.
- Văn bản thay thế dùng `accsupp`; chưa kiểm bằng trình đọc màn hình. PDF chưa gắn thẻ.
- Bảng thuật ngữ sắp theo mã ký tự, chưa theo thứ tự tiếng Việt.
- `mode=print`: chưa gửi nhà in kiểm TrimBox và vạch cắt.

## 5. Khác tiêu chuẩn hoặc plan

- `BookSolution`, `BookHint`, `BookMarkScheme` nhận thân làm đối số (để dồn cuối hoặc ẩn); đã ghi vào mục 8.
- Thêm tùy chọn lớp `compute`.
- API gọi là 1.0.0 nhưng còn được đổi tới hết P3-04.
- Các mô-đun phụ thuộc nhau nên commit theo khối, không theo từng mã P2.
