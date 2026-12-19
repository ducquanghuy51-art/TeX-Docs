# Báo cáo P3: ba style thí điểm

> Ngày: 2026-12-19. Kế hoạch: [plan-002](../plans/plan-002_tex-style-standardization.md), mục 8. Chỉ đo trên máy này (TeX Live 2026, Windows).

## 1. Đã có

| Style | Thử điều gì | Khác biệt và thành phần bỏ |
| :--- | :--- | :--- |
| `math-topics` | Lề rộng, màu theo chủ đề, ghi chú và nhãn ở lề, chỉ mục | [api-reference](../../TeX%20Packages/TeX-Style%20Packages/Library/styles/math-topics/docs/api-reference.md) |
| `olympiad-contest` | Lời giải dồn cuối, liên kết hai chiều | [api-reference](../../TeX%20Packages/TeX-Style%20Packages/Library/styles/olympiad-contest/docs/api-reference.md) |
| `cornell` | Cột gợi ý chạy qua trang, lưới chấm | [api-reference](../../TeX%20Packages/TeX-Style%20Packages/Library/styles/cornell/docs/api-reference.md) |

Không style nào định nghĩa lại lệnh `\Book...` hay thêm lệnh công khai mới.

## 2. Sửa lõi (P3-04)

- Khóa `topic`, `level`, `source` cho `BookProblem`.
- `\l_tsbook_ref_tl`, `\tsbook_page_ref:n`: liên kết bài và lời giải dồn cuối.
- Lỗi: cảnh báo tương phản làm dừng biên dịch thay vì chỉ cảnh báo.

## 3. Đã kiểm

`verify-style.ps1`: `check-style`, `conformance` và `showcase` của bốn style từ cài đặt phẳng, `l3build check`.
So với ảnh bản cũ bằng mắt, ở cỡ thu nhỏ.

## 4. Giới hạn

- **Thiết kế chưa được bạn duyệt**, nên chưa có baseline ảnh và điều kiện “xong” của P3 chưa đủ.
- Bản mới giữ tinh thần, không giống bản cũ từng chi tiết; bố cục thoáng hơn và đơn giản hơn.
- Style vẫn dùng `titlesec`, `fancyhdr`, `tcolorbox` trực tiếp để trang trí; lõi chưa có giao diện riêng cho việc này.
- Ba style đặt lại phông, lề bằng số trong tệp style; chưa thử khổ `b5`, `17x24`, `mode=print` và `color=gray`
  trên ba style mới.
- `TeX Editor` còn dùng gói cũ của `olympiad-contest`; việc chuyển thuộc P5.

## 5. Thời gian một lượt `lualatex` (showcase 7–13 trang)

| `plain` | `math-topics` | `olympiad-contest` | `cornell` |
| ---: | ---: | ---: | ---: |
| 12,7 s | 15,2 s | 17,0 s | 17,6 s |

Một tài liệu mới cần 3 lượt, tức khoảng 40–55 giây. Đây là chậm cho `TeX Editor`: nên đo phần nạp phông và gói
của lõi trước P4.
