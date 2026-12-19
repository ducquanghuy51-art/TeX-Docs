# Review 008: TeX-Style P4, mười một style còn lại

Ngày: 2026-12-19. Nhánh: `style/p0-freeze` (chưa đẩy). Theo [plan-002](../plans/plan-002_tex-style-standardization.md) mục 9.

## Kết quả

Thư viện có đủ 14 style và `plain`. Một lượt `scripts/verify-style.ps1`:

| Cổng | Kết quả |
| :--- | :--- |
| `check-style` | 16 dự án, 0 lỗi, 0 cảnh báo |
| `style-ci` | 30/30 bản dựng đạt |
| `l3build check` (core) | đạt |
| So ảnh | lúc viết P4 chưa có baseline; xem mục Duyệt |

| Đợt | Style | Commit |
| :--- | :--- | :--- |
| 1 (P4-01..04) | `calculus-modern`, `calculus-classic`, `physics-university`, `physics-diploma` | `ade1ba1` |
| 2 (P4-05..08) | `pure-mathematics`, `math-coursebook`, `math-lower-secondary`, `further-pure` | `0944621` |
| 3 (P4-09..11) | `solution-manual`, `highschool-vn`, `olympiad-topic` | `cb0e554` |

Cổng ra của P4 (14/14 đạt C2 bằng một lệnh) đã đạt ở phần máy kiểm.

## Duyệt

Ngày 2026-12-19 người dùng duyệt cả 14 thiết kế. Baseline nằm ở `styles/<tên>/tests/baseline/pages.json` (72 dpi). Sau khi dựng lại, 14/14 khớp baseline. `plain` chưa có baseline.

## Sửa trong lõi

| Lỗi | Sửa |
| :--- | :--- |
| Đầu trang, chân trang lệch khi style đổi lề | Đặt lại `\headwidth` ở `begindocument` |
| `score=0{,}25` làm dừng biên dịch | Đổi `{,}` và `,` thành dấu chấm trước khi cộng |

Hai lỗi này chưa có test hồi quy riêng trong `core/testfiles/`.

## Khác bản cũ

Mỗi style ghi phần không mang sang trong `styles/<tên>/docs/api-reference.md`. Những khác biệt dễ thấy:

- `pure-mathematics`: trang mở chương tối toàn trang thành dải tối đầu trang.
- `math-lower-secondary`: Comic Neue không đủ chữ Việt, thay bằng TeX Gyre Chorus.
- `highschool-vn`: chưa có dữ liệu đề tách khỏi trình bày và xáo mã đề; phiếu trả lời chỉ có A–D.
- Các style không sao chép hình minh họa, ảnh nền, bong bóng thoại của bản cũ.

## Giới hạn

- Bản mới chỉ gần với bản cũ về bố cục và màu, không trùng.
- Showcase ngắn, không phủ hết thành phần của từng style; bản đen trắng, chế độ in và khổ giấy khác chưa được soát bằng mắt.
- `compute={geo}` của `olympiad-topic` mới thử nạp được gói với đường dẫn tới `GeoCompute/src`, chưa dựng hình và không nằm trong CI.
- Ở `highschool-vn`, điểm của câu có phương án nằm ở dòng riêng sau các phương án.
