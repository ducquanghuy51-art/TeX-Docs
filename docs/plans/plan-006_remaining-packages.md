# Plan 006: Bước 5 của plan-003, chuyển bảy gói còn lại

> Ngày: 2026-12-21. Trạng thái: **thay bởi [plan-010](plan-010_rebuild.md)**. Nhánh `style/p0-freeze`, sau plan-005 (bước 4 đã đóng).

## 1. Cái cần chuyển

Số liệu đếm trên mã gói cũ (`TeX Packages/TeX-Compute Packages/`). "Lệnh" là số khai báo lệnh tài liệu, ước lượng.

| Gói | Tiền tố | Dòng `src/` | Lệnh | Test `.lvt` | Đặc điểm |
| :--- | :--- | ---: | ---: | ---: | :--- |
| `LinAlgCompute` | `LP` | 2.540 | | 9 | Đã xong (bước 4), làm mẫu |
| `ProbCompute` | `Prob` | 3.600 | 24 | 10 | Có nhân `bigint`, `rat` riêng; một tệp Lua; vẽ bằng TikZ |
| `SetCompute` | `Set`, `Logic` | 7.900 | 29 | 10 | Venn, Karnaugh; phân tích cú pháp riêng |
| `SeqCompute` | `Seq`, `Fin` | 7.100 | 29 | 10 | Gói cũ có driver `exam`, bảng, TikZ (`exam` và bảng bị bỏ; TikZ vào `draw`) |
| `TrigCompute` | `Trig` | 6.800 | 28 | 10 | Gói cũ có driver `exam` (bỏ); cần số thực |
| `StatCompute` | `Stat` | 9.900 | 102 | 12 | Nhiều lệnh nhất; gói cũ có driver vẽ biểu đồ `fastplots` (nguyên mẫu, 4 tệp, chỉ có trong `StatCompute/drivers/`), sẽ gộp vào `draw` |
| `GraphCompute` | `Graph` | 16.600 | 32 | 33 | Thuật toán đồ thị (luồng, ghép cặp, tô màu); gói cũ có driver bảng, TikZ, `exam` (bỏ; phần vẽ vào `draw`) |
| `FuncCompute` | `Calc` | 14.600 | 69 | 32 | Hai tệp Lua; đạo hàm, tích phân; kích thước lớn nhất trong bảy |

`GeoCompute` (47.000 dòng, khoảng 256 lệnh) thuộc bước 6, ngoài kế hoạch này (cũng chỉ có `draw`).

## 2. Cách làm mỗi gói

Mỗi gói đi đúng khuôn của `LinAlgCompute` (plan-004, plan-005) và có một tệp kế hoạch riêng (`plan-007` trở đi) viết trước khi chuyển, chia thành các đợt nhỏ.

| Pha | Việc | Kiểm |
| :--- | :--- | :--- |
| A. Kiểm kê | Liệt kê lệnh, khóa, thông báo, tính năng, giới hạn đã biết của gói cũ; khai vào `package.toml` | `check.py fast` |
| B. Lõi | Mô-đun `msg`, `parse`, `store`, thuật toán; dùng `tccore` thay nhân riêng | `l3build check` ba engine |
| C. Driver | Chỉ `draw` (mục 2.1); mọi thứ qua vai trò của theme, không viết cứng (H1) | test theme, so ảnh |
| D. So với gói cũ | Mở rộng `compare_legacy.py` cho gói: ít nhất 100 ca mỗi loại bài, mọi sai khác phải giải thích (T8) | Actions |
| E. Cổng | G1–G7, tương thích (T6), đầu vào biên, tốc độ (G2–G4) | Actions xanh, ghi số đo vào plan |

Làm mỗi pha trong từng đợt, mỗi đợt kết thúc bằng push và Actions xanh. Máy này chỉ chạy test nhắm đích; mọi kiểm tra nặng chạy trên Actions.

## 2.1. Quy tắc driver: chỉ có `draw` (quyết định 2026-12-21, sửa cùng ngày)

Mỗi gói mới chỉ có một driver `draw`. Lúc đầu quyết định này giữ cả `explain`; người dùng đã bỏ `explain` khi làm đợt 8e (xem plan-008, mục 9) và gỡ nó khỏi `LinAlgCompute`, lõi và công cụ kiểm. Một driver có thể gồm nhiều tệp (`draw`, `draw-figures`), nhưng người dùng chỉ thấy tùy chọn `[draw]`.

| Driver cũ | Đi về | Cách làm |
| :--- | :--- | :--- |
| `*-tikz-themes`, `fastplots-themes`, `fastcalc-themes` | Bỏ | `tccore` đã có theme chuẩn; driver chỉ dùng vai trò |
| `*-exam` | Bỏ | Đề thi, lời giải và bảng không còn nơi trong thư viện (đã bỏ `explain`) |
| `*-table-driver` | Bỏ | Như trên; chỉ đề xuất lại bằng văn bản nếu thật cần |
| `*-tikz-driver`, `tikz-tree`, `tikz-chart`, `tikz-layouts`, `tikz-cornell` | `draw` | Mỗi loại hình là một vai trò |
| `fastplots` (Stat), `venn`, `karnaugh` (Set) | `draw` | Biểu đồ và sơ đồ cũng là hình |
| `projection`, `viewport` (Func), 7 tệp `geodraw-*` (Geo) | `draw` | Cửa sổ nhìn và chiếu thuộc phần vẽ |
| `tkztab` (Func) | Bỏ, hoặc `draw` nếu vẽ được | Bảng biến thiên: quyết định khi tới gói Func |
| `json`, `exporter`, `irexport` | Không phải driver | Xuất dữ liệu là hàm của `store`; chỉ đề xuất driver thứ ba nếu không đặt được ở đó |

Driver thứ hai chỉ được đề xuất bằng văn bản, kèm lý do không nhét được vào `draw`, và chờ duyệt. `check.py` từ chối tên driver khác `draw*` (quy tắc `DRIVER_NAME`).

Với gói cũ: xóa `*-themes`, `*-exam`, `*-table-driver` làm hỏng gói cũ, vì `*-tikz-driver` nạp thẳng tệp theme và tùy chọn `[table]` nạp `exam` và `table-driver`. Gói cũ giữ nguyên tới bước 7 (plan-003, mục 11); ở bước 7 các tệp này đi cùng gói cũ.

## 3. Bước 5.0: chuẩn bị chung, trước khi chuyển gói nào

Bước 4 chỉ dùng số hữu tỉ và căn bậc hai. Bảy gói còn lại cần nhiều hơn, nên phải rà trước để không sửa lõi giữa chừng khi đã có gói dùng nó.

| Việc | Lý do | Kiểm |
| :--- | :--- | :--- |
| Rà tên hàm dùng chung trong bảy gói (nhân số lớn, số hữu tỉ, số thực, phân tích cú pháp, kho đối tượng) | Mỗi gói cũ có `kernel`, `parser`, `store` riêng; cái nào dùng lại được `tccore` | Bảng đối chiếu trong plan-007 |
| Quyết định chỗ đặt số thực (sin, cos, log, căn): module mới `tccore-real` hay trong từng gói | `TrigCompute`, `FuncCompute`, `StatCompute` đều cần | Đo hai cách như bước 2, chọn bằng số |
| Quyết định chỗ đặt biểu thức đại số (phân tích và tính một biến) | `FuncCompute`, `TrigCompute`, `SeqCompute` cần | Cùng cách trên |
| Thêm vai trò theme cho thứ chưa có: bảng thống kê, sơ đồ cây, đồ thị, biểu đồ Venn, bảng Karnaugh; bảng màu tuần hoàn cho nhiều chuỗi số liệu (`fastplots-themes` cũ có, `tccore` chưa): token hoặc vai trò `chart.series.<k>` | Driver mới phải dùng vai trò, không viết cứng | `check.py` H1; test theme |
| Mở rộng `compare_legacy.py` thành công cụ chạy được cho mọi gói | Mỗi gói cần bộ so riêng | Test công cụ |
| Mẫu một công thức đo G2–G4 cho gói mới | Tránh mỗi gói tự đo một kiểu | `bench.py check` |

Kết quả là một kế hoạch ngắn (`plan-007`) và các thay đổi lõi đã chạy trên Actions, trước khi đợt đầu của gói đầu tiên.

## 4. Thứ tự đề xuất

| Thứ tự | Gói | Lý do |
| :---: | :--- | :--- |
| 1 | `ProbCompute` | Nhỏ nhất, gần với bước 4 nhất (số hữu tỉ, số lớn); thử lại khuôn |
| 2 | `SetCompute` | Chỉ logic và danh sách, không cần số thực |
| 3 | `SeqCompute` | Dùng số hữu tỉ; `exam` cũ bỏ |
| 4 | `TrigCompute` | Số thực xuất hiện đầu tiên; thử quyết định ở 5.0 |
| 5 | `StatCompute` | Nhiều lệnh, dùng lại Prob và số thực |
| 6 | `GraphCompute` | Lớn, thuật toán riêng, ít dùng lõi số |
| 7 | `FuncCompute` | Lớn nhất, dùng gần như mọi thứ của lõi |

Gói đến sau được hưởng bài học của gói đến trước; mục 12.1 của plan-003 được bổ sung sau mỗi gói.

## 5. Cổng và tiêu chí xong

| Cổng | Với mỗi gói |
| :--- | :--- |
| G1 | Mọi kết quả khớp gói cũ (T8), sai khác được giải thích |
| G2 | Nạp gói không chậm hơn 0,5 giây; nạp không chậm hơn gói cũ |
| G3 | Bài giải không chậm hơn gói cũ |
| G4 | Job `perf` có bài đo cho gói, chạy mỗi push |
| G5 | Mọi lệnh, khóa, thông báo có test; đầu vào biên; đảo thứ tự khóa |
| G6 | Không cảnh báo, hai bản TeX Live, ba engine |
| G7 | Không giá trị hình thức viết cứng; test theme; so ảnh |

Xong bước 5 khi cả bảy gói đạt và `compare_legacy.py` không còn sai khác chưa giải thích. Chưa xóa gói cũ (bước 7), và chưa đồng bộ gói mới vào `~/.fasttex/packages/`.

## 6. Quyết định cần bạn chọn

| Câu hỏi | Đề xuất | Lý do |
| :--- | :--- | :--- |
| Thứ tự mục 4 | Giữ nguyên | Từ ít phụ thuộc đến nhiều |
| Làm gói nào trước nếu muốn dùng sớm | Gói bạn dùng nhiều nhất | Chỉ cần đổi thứ tự trừ `FuncCompute` |
| Mỗi đợt dừng chờ duyệt, hay chạy liền các đợt của một gói | Duyệt mỗi gói một lần, rồi chạy liền các đợt | Ở bước 4 hầu hết các lần duyệt chỉ là "làm đợt tiếp" |
| Gói nào được bỏ tính năng gói cũ | Không bỏ; tính năng chuyển sau ghi vào plan-003 mục 11 như ở bước 4 | Giữ đường lui khi xóa gói cũ |

## 7. Rủi ro

| Rủi ro | Giảm thiểu |
| :--- | :--- |
| Số thực không chính xác như số hữu tỉ, kết quả lệch gói cũ | Ghi dung sai vào T8; so tới số chữ số có nghĩa đã công bố |
| `FuncCompute` và `GraphCompute` quá lớn cho một đợt | Chia theo nhóm lệnh; mỗi nhóm một đợt có thể xanh riêng |
| Sửa lõi làm hỏng `LinAlgCompute` đã xong | Mỗi sửa lõi chạy test mọi gói; bench `perf` bắt chậm đi |
| Driver mới đòi vai trò chưa có | Làm ở 5.0 và bổ sung khi gặp, kèm test theme |
| Tài liệu thiết kế cũ lệch mã (như ở bước 4) | Lấy mã làm chuẩn, ghi chỗ lệch vào kế hoạch của gói |
| Thời gian Actions tăng theo số gói | Chạy `full` chỉ cho gói đổi; giữ `fast` cho mọi gói |

## 8. Ngoài phạm vi

`GeoCompute` (bước 6); xóa gói cũ và trỏ `sync-packages.mjs`, TeX Editor sang thư viện mới (bước 7); nộp CTAN.
