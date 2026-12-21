# Plan 007: Bước 5.0, phần dùng chung trước khi chuyển bảy gói

> Ngày: 2026-12-21. Trạng thái: **D1–D3 đã duyệt; 5.0a–5.0e xong (bước 5.0 hoàn tất)**. Nhánh `style/p0-freeze`. Tiếp theo plan-006, mục 3.

## 1. Kết quả rà soát (số liệu từ mã gói cũ)

### 1.1 Mỗi gói cũ tự có hạ tầng riêng

| Gói | `kernel` | `parser` | Cái gì lặp lại |
| :--- | ---: | ---: | :--- |
| `ProbCompute` | 528 (`bigint`, `rat`, Lua) | 464 | nhân số lớn và phân số riêng |
| `StatCompute` | 1.744 (`kernel` 427 + `math` 1.317) | | nhân số riêng |
| `SetCompute` | 1.167 | 943 | bộ phân tích khóa có 2 cách gọi, kiểm tên id |
| `SeqCompute` | 1.711 | 812 | như trên; số lớn và phân số riêng |
| `TrigCompute` | 1.706 | 513 | như trên; góc dạng `p/q·π` |
| `GraphCompute` | 1.444 | 739 | như trên; số lớn riêng |
| `FuncCompute` | 398 (369 + 29 Lua) | 749 | như trên |
| **Cộng** | **8.698** | **4.220** | |

Khoảng 12.900 dòng thuộc loại "hạ tầng" mà `tccore` đã có hoặc sẽ có: số lớn (`tc_bigint_*`), phân số (`tc_rat_*`), căn thức (`tc_surd_*`), đọc và làm tròn số (`tc_number_*`), bộ phân tích khóa, kiểm id và kho đối tượng (`tc_command_*`, `tc_parse_*`, `tc_store_*`). Ba chữ "Dual-Entry l3keys dispatcher" và "ID validation" xuất hiện ở đầu `parser` của Seq, Trig, Set: chính là `tc_command_new` đã làm xong ở bước 3.

### 1.2 Số học cần gì

| Gói | Dùng `\fp_*` (số thực của expl3) | Dùng số lớn | Dùng phân số | Lua |
| :--- | ---: | ---: | ---: | :--- |
| `StatCompute` | 881 | 0 | 2 | không |
| `FuncCompute` | 798 | 0 | 262 | 1 tệp, 29 dòng |
| `TrigCompute` | 437 | 15 | 104 | không |
| `SeqCompute` | 308 | 197 | 701 | không |
| `GraphCompute` | 145 | 291 | 248 | không |
| `ProbCompute` | 11 | 4 | 200 | 1 tệp |
| `SetCompute` | 1 | 124 | 288 | không |

Hai điều rút ra:

- Bốn gói (Stat, Func, Trig, Seq) đã dùng số thực của expl3 (`\fp_eval:n`), vốn có sẵn sin, cos, tan, ln, exp, sqrt. Chưa có gói nào cần một bộ số thực riêng.
- Hai gói (Func, Prob) có Lua, nhưng rất nhỏ. Lua không phải điều kiện bắt buộc.

### 1.3 Bộ phân tích biểu thức

Có năm "ngôn ngữ" khác nhau: biểu thức một biến f(x) (Func), f(n) và hồi quy (Seq), góc và biểu thức lượng giác (Trig), tập hợp và logic (Set), đồ thị (Graph). Hàm được hỗ trợ trùng nhau nhiều ở ba gói đầu:

| Gói | Hàm trong bộ phân tích |
| :--- | :--- |
| `FuncCompute` | `sin cos tan cot ln log exp sqrt abs` |
| `SeqCompute` | `sin cos ln exp sqrt abs` |
| `TrigCompute` | `sin cos` và hằng `pi` |

## 2. Quyết định đề xuất

### D1. Không tạo `tccore-real`; vòng lặp nặng có hai nhánh (đã đo, sửa ở mục 3.2)

Số thực dùng thẳng `\fp_*` của expl3. Lõi chỉ thêm các hàm trợ giúp mà ba gói đều cần: so sánh có dung sai, làm tròn và định dạng số thực (`tc_number_round` đã có cho phân số), đánh dấu "chính xác" và "gần đúng" trong kho. Kiểm: một bài đo tích phân bằng `\fp_*` so với Lua (mục 3, 5.0b); nếu Lua nhanh hơn trên 3 lần thì dùng Lua cho vòng lặp nặng của Func.

### D2. Thêm `tccore-expr`: biểu thức số học một hoặc nhiều biến

Một bộ phân tích dùng chung cho Func, Seq, Trig (phần số học) và Stat: toán tử `+ - * / ^`, ngoặc, nhân ngầm (`2x`), các hàm ở bảng mục 1.3, hằng `pi` và `e`. Đầu ra là cây cú pháp; có hai cách tính: số thực (`\fp_*`) và phân số chính xác (cho đa thức). Đạo hàm và tích phân ký hiệu của Func ở lại trong gói Func, dùng cây này.

Không đưa vào lõi: logic và tập hợp của Set, đồ thị của Graph, góc `p/q·π` của Trig. Ba thứ đó ở lại trong gói của mình, dùng lõi cho số.

Rủi ro: `2m x` đã không được chấp nhận ở LinAlg; bộ mới phải quyết nhân ngầm một lần ở lõi và áp cho mọi gói.

### D3. Vai trò theme mới (thêm vào lõi, kèm test theme)

| Vai trò | Dùng cho |
| :--- | :--- |
| `chart.bar`, `chart.line`, `chart.axis`, `chart.series.<k>` (bảng màu tuần hoàn) | Stat, Prob (biểu đồ) |
| `tree.node`, `tree.edge`, `tree.label` | Prob (cây xác suất) |
| `venn.set`, `venn.universe`, `karnaugh.cell` | Set |
| `graph.node`, `graph.edge`, `graph.edge.highlight`, `graph.label` | Graph |
| `explain.exam`, `table.stat`, `table.variation` | Seq, Trig, Stat, Func (đề thi, bảng thống kê, bảng biến thiên) |
| `plot.function`, `plot.tangent`, `plot.asymptote`, `plot.region` | Func, Trig |

Mỗi vai trò thêm một lần, với style mặc định và test trong `core/testfiles/theme-01`. Gói nào cần thêm vai trò thì thêm ở đợt đầu của gói đó.

## 3. Các đợt

Mỗi đợt kết thúc bằng push và Actions xanh.

| Đợt | Việc | Xong khi |
| :--- | :--- | :--- |
| 5.0a | Công cụ so gói cũ dùng chung: tách `compare_legacy.py` thành khung chung và một tệp cấu hình cho mỗi gói (bộ sinh ca, lệnh cũ, lệnh mới, cách chuẩn hóa kết quả) | `compare_legacy.py linalg` cho đúng 606 ca như trước |
| 5.0b | Bài đo số thực: tích phân và tổng 10.000 bước bằng `\fp_*` và bằng Lua, trên Actions | Số đo ghi vào mục D1; chốt D1 |
| 5.0c | `tccore-expr`: bộ phân tích, tính số thực và phân số, định dạng; so với 1.000 biểu thức ngẫu nhiên qua Python (oracle) và với bộ phân tích của Func | `l3build check` ba engine; oracle khớp |
| 5.0d | Vai trò theme của D3 và test theme | Test theme xanh; `check.py` H1 |
| 5.0e | Khung đo G2–G4 cho gói mới: mỗi gói có `bench/load.tex`, `load-drivers.tex`, `solve.tex` | `perf` đo được gói mẫu |

## 3.1 Kết quả đợt 5.0a (commit `b9ab0d0`, lượt đo 50705858696)

`tools/compare_legacy.py` nay là khung chung; phần riêng của mỗi gói nằm trong `tools/legacy/<gói>.py` (đầu vào, cách đọc trường, đường dẫn, lệnh dump). Chạy: `python tools/compare_legacy.py <gói> [hạng-mục]`, mặc định `linalg`. Bước so với gói cũ trên Actions vẫn thành công (606 ca, không chênh lệch), và 606 ca sinh ra giống hệt bản trước (so băm). Thêm test `test_legacy.py`. Trạng thái: D1–D3 đã duyệt.

## 3.2 Kết quả đợt 5.0b (commit `b93ae46`, lượt đo 50709475589)

Cùng một máy Actions, trung vị 5 lượt, đã trừ tài liệu rỗng (pdfLaTeX 0,07 s, LuaLaTeX 0,36 s). Mỗi bài 10.000 bước (bài bảng: 2.000 giá trị).

| Bài | `\fp_*` pdfLaTeX | `\fp_*` LuaLaTeX | Lua | Lua nhanh hơn |
| :--- | ---: | ---: | ---: | ---: |
| Tích phân `sin(x)e^(-x/3)+√x`, 10.000 điểm | 9,33 s | 10,21 s | 0,001 s | trên 9.000 lần |
| Tổng `1/k²`, 10.000 số hạng | 0,93 s | 1,03 s | 0,005 s | 200 lần |
| Bảng 2.000 giá trị `sin` làm tròn 6 chữ số | 0,78 s | 0,79 s | 0,011 s | 70 lần |

Giá trị khớp (tích phân 22,0146149799; tổng 1,6448340718). Bảng chênh một ký tự độ dài (18.796 so với 18.797) do cách in số, không do giá trị.

Nhận xét: ngưỡng 3 lần ở D1 bị vượt rất xa, nên D1 sửa lại:

- Phép tính lẻ (một vài hàm sin, cos, ln) vẫn dùng `\fp_*`, không cần Lua.
- Vòng lặp nặng (tích phân, tổng dãy, bảng giá trị, thống kê trên nhiều số liệu) phải có nhánh Lua khi chạy LuaTeX. Khi chạy pdfTeX hoặc XeTeX chỉ còn nhánh `\fp_*` chậm, nên kích thước vòng lặp được giới hạn và có cảnh báo khi vượt (ví dụ trên 2.000 bước).
- Lõi đã có `tccore-lua` và test hai nhánh (T5); các hàm số thực nặng đặt ở đó, cùng giao diện cho cả hai nhánh. `tccore-real` vẫn không tạo.
- Việc đặt hàm vào `tccore-lua` làm ở đợt 5.0c cùng `tccore-expr`: bộ phân tích biểu thức đưa cây cú pháp, nhánh Lua tính cả vòng lặp trong một lần gọi.

Hạn chế của phép đo: một bộ ba bài, một máy Actions, chỉ đo thời gian (không đo bộ nhớ). Lua dùng số thực 64 bit (`double`), còn `\fp_*` có 16 chữ số có nghĩa; hai nhánh khớp đến 10 chữ số ở các bài trên.

## 3.3 Kết quả đợt 5.0c (commit `eced9d4`, lượt CI 50717355717 xanh: fast, full latest và 2025, perf)

Hai module mới của `tccore`:

- `expr` (`tccore-expr.dtx`, 500 dòng mã): đọc biểu thức (số, biến một chữ, `pi`, `e`, `+ - * / ^`, ngoặc, hàm `sqrt sin cos tan cot exp abs ln log`, nhân ngầm `2x`, `3(x+1)`, `(x+1)(x-1)`, `2pi`), chuẩn hóa, kiểm cú pháp, giá trị chính xác bằng phân số (`\tc_expr_rat:nnN`: `+ - * /`, lũy thừa nguyên đến 64, `abs`).
- `eval` (`tccore-eval.dtx`, 290 dòng): giá trị `\fp_*` (`\tc_expr_fp:nnN`), tổng (`\tc_expr_sum:nnnnN`) và tích phân điểm giữa (`\tc_expr_integral:nnnnnN`); trên LuaTeX hai vòng lặp chạy trong Lua, nhánh khác dùng `\fp_*` và cảnh báo `slow-loop` khi vượt `\l_tc_expr_limit_int` (mặc định 2000) bước. Tách làm hai module vì quy tắc S6 giới hạn 600 dòng mã mỗi tệp.
- Thông báo mới: `undefined-value`, `slow-loop`; thêm lời "Cần …" cho `expression`, `variable`, `positive integer` trong `bad-input`.

Kiểm:

| Cổng | Kết quả |
| :--- | :--- |
| Test `expr-01` (chuẩn hóa, lỗi cú pháp, giá trị chính xác, lỗi) và `eval-01` (fp, lỗi, vòng lặp, `slow-loop`) | đạt trên pdfTeX, XeTeX, LuaTeX, cùng một tệp `.tlg` |
| Nhánh Lua so với nhánh TeX trong `eval-01` (3 tổng, 3 tích phân, tổng rỗng, điểm kỳ dị) | giống nhau đến 8 chữ số thập phân |
| Oracle Python | thêm 1.000 biểu thức ngẫu nhiên (500 chính xác bằng `Fraction`, 500 số thực bằng `math`, tới 4 tầng lồng, nhân ngầm trộn lẫn), đạt hết |
| `check.py fast`, tài liệu không Overfull, không cảnh báo trong log (G6) | đạt (sau hai lần sửa: log test đổi cảnh báo thành thông tin, bọc lại dòng mã dài) |

Điều chưa làm, ghi lại để không bị bỏ sót:

- Chưa so với bộ phân tích biểu thức của `FuncCompute` cũ (mục 3 dự kiến "và với bộ phân tích của Func"); phần đó làm ở đợt chuyển Func, khi biết rõ Func dùng cú pháp nào.
- Chưa thu thập biểu thức từ test của gói cũ làm bộ thử T8 (mục 5); làm ở đợt đầu của từng gói cần biểu thức.
- Không hỗ trợ `log(b,x)` hai tham số (Func cũ có) và hàm không có ngoặc (`sin x`); đề xuất quyết khi chuyển Func.
- Chưa đo tốc độ của chính `tccore-eval` trong `perf`; số đo Lua so với `\fp_*` là của đợt 5.0b.
- Bộ phân tích biến chỉ nhận một chữ cái; tên nhiều chữ (như `t1`) chưa có.

## 3.4 Kết quả đợt 5.0d (commit `e6a3627`, lượt CI 50719875773 xanh)

Thêm 27 vai trò vào `tccore-theme.dtx`, mỗi vai trò có cha và kiểu mặc định trong `tctheme-default.dtx` (cùng chế độ đen trắng cho `chart.bar` và `venn.set`):

| Nhóm | Vai trò |
| :--- | :--- |
| Biểu đồ | `chart.bar`, `chart.line`, `chart.axis`, `chart.series.1` đến `chart.series.6` (bảng màu tuần hoàn: primary, secondary, accent, muted, highlight, axis) |
| Cây | `tree.node`, `tree.edge`, `tree.label` |
| Venn, Karnaugh | `venn.set`, `venn.universe`, `karnaugh.cell`, `karnaugh.group` |
| Đồ thị | `graph.node`, `graph.edge`, `graph.edge.highlight`, `graph.label` |
| Bảng, đề | `explain.exam`, `table.stat`, `table.variation` |
| Hàm số | `plot.function`, `plot.tangent`, `plot.asymptote`, `plot.region` |

Test `theme-01` thêm `roles-of-the-library` (22 vai trò, kiểm cách cha truyền xuống), tệp `.tlg` cập nhật; test cũ tự khai `tree.edge` nên bỏ dòng đó. Gói vẽ chọn màu chuỗi thứ k bằng `chart.series.<(k-1) mod 6 + 1>`; quy tắc này thuộc driver `draw` của từng gói, lõi chỉ cung cấp sáu vai trò. `table.stat`, `table.variation`, `explain.exam` chưa có kiểu riêng (kế thừa cha), sẽ thêm khi gói cần. CI bắt thêm một lỗi Overfull ở hai dòng theme quá dài, đã rút gọn.

## 3.5 Kết quả đợt 5.0e (commit `3874c1c`, lượt CI 50721599567 xanh)

Job `perf` đã tự đo mọi gói có thư mục `bench/` (`bench.py` duyệt `discover()`), nên phần còn thiếu là bắt buộc và sinh sẵn công thức chung. Nay:

- `tools/templates/bench-load.tex` là mẫu; `check.py --generate` sinh `bench/load.tex` (nạp gói) và `bench/load-drivers.tex` (nạp với `draw,explain` khi gói có các driver đó) cho mọi gói. Quy tắc mới G2 báo lỗi nếu hai tệp lệch mẫu.
- Quy tắc G4: gói không phải `tccore` có lệnh trong `package.toml` phải có `bench/solve.tex` nạp chính gói đó (bài giải cố định, mỗi loại bài một lần, lặp 5 vòng, như mẫu của `LinAlgCompute`). Bài này viết tay vì phụ thuộc lệnh của gói.
- Ngưỡng G2 (nạp không quá 0,5 s) áp cho cả `load` và `load-drivers`; trước đó chỉ `load`.
- Gói mẫu có thêm `load-drivers.tex`; `LinAlgCompute` không đổi tệp nào. Test `test_bench_recipe` thêm vào `test_check.py`.

Mỗi gói mới, ở đợt đầu, tạo `solve.tex` rồi chạy `python tools/bench.py update` trên Actions để ghi mốc (bài đo chưa có mốc chỉ được in "không có mốc" và chưa bị G4 chặn).

## 3.6 Tổng kết bước 5.0

Cả năm đợt 5.0a–5.0e xong, CI xanh. Lõi nay có `expr`, `eval`, 27 vai trò theme; công cụ so gói cũ và công thức đo dùng chung cho mọi gói. Việc còn lại của plan-006: chuyển từng gói, theo thứ tự Prob, Set, Seq, Trig, Stat, Graph, Func, mỗi gói một plan riêng.

## 4. Cần bạn duyệt

| Quyết định | Đề xuất |
| :--- | :--- |
| D1: không tạo `tccore-real`; `\fp_*` cho phép tính lẻ, Lua cho vòng lặp nặng (đã duyệt, sửa theo số đo 5.0b) | Duyệt phần sửa ở mục 3.2 |
| D2: thêm `tccore-expr` dùng chung cho Func, Seq, Trig, Stat | Duyệt; logic của Set, đồ thị của Graph, góc của Trig ở lại gói |
| D3: danh sách vai trò theme | Duyệt; thêm dần theo từng gói |

## 5. Rủi ro

| Rủi ro | Giảm thiểu |
| :--- | :--- |
| `tccore-expr` không bao hết cách viết của cả bốn gói | Thu thập biểu thức từ test của gói cũ làm bộ thử (T8) trước khi viết |
| Làm tròn số thực khác gói cũ | So tới số chữ số có nghĩa đã công bố; ghi dung sai |
| Sửa lõi ảnh hưởng `LinAlgCompute` đã xong | Mỗi đợt chạy `full` cho mọi gói; `perf` bắt chậm đi |
| Bảng vai trò D3 quá nhiều, ít người dùng | Chỉ thêm khi gói cần, không thêm trước |
