# Báo cáo thực hiện Pha 3: Độ bền số học (10/11/2026)

Kế hoạch: mục "Pha 3" của [`fix_evaluation_03_backend_strengths_weaknesses.md`](fix_evaluation_03_backend_strengths_weaknesses.md).
Mọi số liệu dưới đây do tôi chạy lại ở cuối pha (pdflatex, xelatex, lualatex, golden, l3build); chưa commit.

## 1. Kết quả tóm tắt

| Chỉ số | Trước Pha 3 (commit `0c832cf`) | Sau Pha 3 |
|---|---|---|
| Kiểm tra số học (3 engine) | 691 PASS, 44 XFAIL, 0 FAIL | **854 PASS, 21 XFAIL, 0 FAIL**, giống hệt trên cả ba engine |
| XFAIL thuộc nhóm tỉ lệ (`tests/scale/`) | 21 | **0** (đã xóa khỏi sổ) |
| XFAIL còn lại (21) | | thuộc các pha sau: monge `through` (6), `ppl` song song (3), `ppc` (7), `-0` (3), chu vi elip (2) |
| Golden (60 tài liệu) | giống hệt | **giống hệt** |
| `l3build check` | 6 kiểm thử | **7 kiểm thử xanh** (thêm `fastgeo-007-phase3`) |
| `qa/lint_messages.py`, `qa.py selftest` | sạch | sạch |
| Red-first | | trên gói Pha 2: `d26` thất bại 9/20 kiểm tra, `scale4` 2/120, toàn bộ nhóm `scale` 25 thất bại (các XFAIL cũ) |

## 2. Từng tác vụ

| Tác vụ | Trạng thái | Ghi chú |
|---|---|---|
| **3.1** Kiểm kê ngưỡng | **Xong** | `docs/thresholds.md` (140 vị trí), sinh bởi `bench/make_threshold_inventory.py`; script thất bại nếu có hàm chưa phân loại. Cột: dòng, hàm, đại lượng, **thứ nguyên**, trạng thái. Phát hiện chính: ngưỡng tuyệt đối `t` trên đại lượng có thứ nguyên `k` chỉ sai ở kích thước < `t^(1/k)`: `1e-12` trên độ dài thì vô hại, trên diện tích sai ở cỡ 1e-6, trên L⁴ ở cỡ 1e-3 |
| **3.2** Hàm so sánh dùng chung | **Xong** | `\__fastgeo_is_zero:nnnTF` (nan không bao giờ là "không"); `\GeoSetup{tol=}`; tham số tùy chọn `[tol=]` cho `\GeoIfCollinear/Parallel/Perpendicular/Concyclic/Concurrent/Tangent`. Mặc định 1e-9, đáp án mặc định không đổi ở cỡ 1 |
| **3.3a** `\GeoTriangle` | **Xong** | R, r, ngưỡng cộng tuyến, các đối tượng dẫn xuất (9 chỗ), `tri_pt_bary` (nguyên nhân tâm nội tiếp sai ở 1e-9: tổng trọng số so với 1e-7 tuyệt đối) |
| **3.3b** `\GeoIfConcyclic`/`Concurrent`/`Tangent` | **Xong** | `Concurrent` viết lại hoàn toàn (phương pháp ở CHANGELOG), `Tangent` bỏ các số hạng "+ 1". **Không** chuyển phiên bản `\GeoAssert*` tương ứng |
| **3.3c** Cônic | **Làm một phần** | Chỉ phân loại bằng biệt thức đã tương đối; các kiểm tra `abs(A)`, `abs(C)`, `abs(w) < 1e-9` còn tuyệt đối. Thuộc tính của elip/hyperbol đúng ở mọi tỉ lệ 1e-9..1e9 (kiểm chứng bằng `scale4`) |
| **3.3d** `\GeoPoint type=...` | **Làm một phần** | Phép nghịch đảo (3 chỗ) đã sửa, có ca kiểm tra ở 1e-9. Các biến hình khác (glide, spiral, homothety...), cực/đối cực **chưa** (xem `docs/thresholds.md`) |
| **3.3e** `\GeoSolve` | **Làm một phần** | Kiểm tra Soddy và giao điểm đường tròn–đường tròn/đường–đường tròn ở mọi tỉ lệ: **đã đúng sẵn**, không cần sửa. Các bộ giải khác chưa rà |
| **3.4** Chuẩn hóa tỉ lệ đầu vào | **Không làm** | Theo khuyến nghị của kế hoạch; ngưỡng tương đối đã đủ cho mọi ca ở `tests/scale/` |
| **3.5** Độ chính xác | **Xong** | `docs/accuracy.md` (đo bằng `qa/accuracy.py`): sai số tương đối lớn nhất của mọi kiểm tra tỉ lệ 1.1e-15, của nhóm đúng-đắn 8.9e-15 (trừ chu vi elip: xấp xỉ Ramanujan 2.4e-11) |

## 3. Sửa chữa ngoài kế hoạch (phát sinh khi làm)

- `\GeoPlane{through=}` cho `a=b=c=0` **im lặng** khi pháp tuyến nhỏ (đã biết, nhóm "Pha 3, bổ sung"), cộng thêm phát hiện: `normalize_quad` làm tròn hệ số nhỏ hơn 1e-3 như số hữu tỉ nên mặt phẳng ở khoảng cách 1e-9 gốc bị lưu với `d = 0` (đã sửa, **không** sửa `cf_rational` vì làm đổi chữ in của `vmo_2021_geometry` — thử rồi hoàn lại).
- Hai chỗ chặn "hai điểm trùng nhau" (`\GeoLine through=`, đường trung trực) là tuyệt đối 1e-12 trên độ dài; nay tương đối. Phiên bản đầu đọc 6 tọa độ mỗi đường thẳng làm B4 chậm 17%; bản cuối có đường tắt khi hai điểm cách nhau > 1e-3 (B4 +2%).

## 4. Hiệu năng

Xem `bench/results/phase3-before-after.md` (cặp A/B xen kẽ so với Pha 2): B4 +2%, vmo_2024 +1.7%, tam giác N010 giữa 0.90 và 1.11 (nhiễu ±15%), Feuerbach quá nhiễu để kết luận. **N040 không được đo lại sau chỉnh sửa cuối** (mất khoảng 7 phút).

## 5. Những điều chưa làm hoặc chưa chắc (trung thực)

1. **62/140 vị trí ngưỡng vẫn tuyệt đối** (`docs/thresholds.md`): 31 trên độ dài, **28 trên đại lượng cỡ diện tích** (sai ở kích thước ≤ 1e-6: đường Newton, trục Lemoine, Droz-Farny, trực cực, điểm Miquel, trục Pascal/Desargues/Monge, tâm đẳng phương, tọa độ trọng tâm, `\GeoAssert*`, đường chéo xiên của `type=intersection`), 1 trên L⁴ và 2 không thứ nguyên. Chúng **chưa có ca kiểm tra tỉ lệ** nên tôi không biết bộ nào thực sự hỏng ở kích thước nhỏ, chỉ biết về mặt thứ nguyên là có thể.
2. Phân loại trong `bench/make_threshold_inventory.py` là **theo hàm**, làm tay khi đọc mã, không theo từng dòng; một số hàm có nhiều ngưỡng với tình trạng khác nhau được gom làm một (ví dụ `\GeoLine`, `\__fastgeo_pt_execute:`).
3. Các thuộc tính dùng `\GeoIf...`/`tol` trong **phiên bản `\GeoAssert*`** chưa đổi; nó có khóa `tol` riêng (1e-7) và các ngưỡng nội bộ tuyệt đối.
4. Phạm vi kiểm thử tỉ lệ: 1e-9..1e9, 4 họ cấu hình. Dưới 1e-9 chưa kiểm thử, và các kiểm tra "hai điểm trùng nhau" dùng hệ số 1e-12 tương đối nên cho phép đến cỡ đó.
5. `\GeoIfConcurrent` mới dùng dung sai góc `tol` cho "song song" và dung sai tương đối cho khoảng cách; **không có tài liệu số học** về điều kiện chính xác; nó được kiểm chứng bằng 20 kiểm tra của `d26` và các ca tỉ lệ, không phải chứng minh.
6. `cf_rational` (in phân số) và các hàm định dạng phương trình còn ngưỡng tuyệt đối 1e-8..1e-11 (chỉ ảnh hưởng chữ in).
