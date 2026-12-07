# Kế Hoạch Sửa Chữa Các Giới Hạn Của `fastgeo` Phát Hiện Qua 18 Ví Dụ IMO (`FIX-EVAL-EXAMPLE-03`)

- **Tài liệu đối chiếu gốc**: `evaluation/example_evaluation/example_evaluation_03.md` (EVAL-EXAMPLE-03, đo trên 2.2.0)
- **Phiên bản xuất phát**: 2.2.0 (commit `809b592`); **phiên bản đích đề xuất**: 2.3.0
- **Phạm vi**: 15 giới hạn ✘ + 5 giới hạn ~ của EVAL-EXAMPLE-03, cộng các giới hạn **mới** do tôi tìm thêm khi lập kế hoạch (mục 2)
- **Trạng thái**: *kế hoạch*, chưa có pha nào được thực hiện. Mọi "kiểm chứng" trong tài liệu này là phép thử nhỏ trên 2.2.0, ghi rõ ở mục 2 và mục 9.

---

## Mục Lục

1. Nguyên tắc thực hiện
2. Giới hạn mới phát hiện khi lập kế hoạch
3. Bảng ánh xạ: giới hạn → pha
4. Pha 0 — Lưới an toàn và quyết định chính sách
5. Pha 1 — Sửa kết quả sai thầm lặng của họ `\GeoAssert`
6. Pha 2 — Bổ sung họ `\GeoAssert` còn thiếu
7. Pha 3 — Lệnh dựng hình còn thiếu
8. Pha 4–6 — Hạ tầng preamble, bố cục, ví dụ IMO
9. Pha 7 — Tài liệu, phát hành; những điều kế hoạch chưa kiểm chứng
10. Thứ tự, phụ thuộc, tiêu chí hoàn thành

---

## 1. Nguyên Tắc Thực Hiện

Giữ nguyên cách làm của Pha 0–10 trước:

1. **Red-first**: với mỗi mục, viết ca kiểm thử *thất bại trên 2.2.0* trước (`qa/cases_*.py`, hoặc mini example + khối `% expect:` do `qa/mini_oracle.py` tính độc lập), rồi mới sửa.
2. **Không đổi kết quả cũ trừ khi kết quả cũ sai**. Nếu một sửa chữa đổi đầu ra của tài liệu hiện có, đi qua cờ `compat=` (đã có `2.1|2.2`) và ghi `UPGRADING.md`.
3. **Mọi lệnh mới đi cùng**: mã trong `src/*.code.tex` (rồi `texlua tools/assemble.lua`), mục trong `reference-commands.tex`/`COMMANDS.md`/`docs/fastgeo-api-reference.md` (qua `tools/make_reference.py`), một mini example trong `examples/mini/`, ca kiểm thử.
4. **Cổng chất lượng mỗi pha** (như các pha trước): `qa/qa.py run` trên 3 engine, `qa/golden.py`, `l3build check`, `qa/matrix.py`, `qa/release_diff.py`, biên dịch sổ tay. Một pha không "xong" nếu một cổng đỏ.
5. **Báo cáo trung thực**: mỗi pha có `phaseNN_report.md` ghi cái đã đo, cái chưa đo.

---

## 2. Giới Hạn Mới Phát Hiện Khi Lập Kế Hoạch

Ngoài 38 giới hạn của EVAL-EXAMPLE-03, tôi thử thêm bằng hai tài liệu nhỏ (lualatex, 2.2.0) và đọc mã. Kết quả:

| Mã | Phát hiện | Mức | Bằng chứng |
|---|---|---|---|
| **N1** | **Họ `\GeoAssert` chỉ xét một số đối tượng đầu rồi in PASS, bỏ qua phần còn lại**. `\GeoAssertCollinear{A,B,F,E}` với E *không* thẳng hàng → `PASS`; `\GeoAssertConcyclic{A,B,C,D,E}` với E không nằm trên đường tròn (A,B,C,D) → `PASS`; `\GeoAssertConcurrent{L1,L2,L3,L4}` với L4 không qua điểm chung → `PASS` | **Nghiêm trọng** (kết quả sai thầm lặng; lệnh sinh ra để kiểm chứng) | Phép thử `pr2.tex` (A(0,0), B(4,0), C(1,3), D(3,3), E(5,7), F(8,0)) cho Q1, Q5, Q6. Với E trong Q5 của phép thử đầu `pr1.tex` là (√2, 1/3): đường tròn (A,B,C,D) có tâm (2,1), R²=5, còn E cách tâm √0,79, nên E không nằm trên đường tròn nhưng vẫn `PASS`. Các tệp thử nằm ở thư mục tạm của phiên, không nằm trong kho |
| **N2** | **Đối số quá ít cũng PASS, không cảnh báo**: `\GeoAssertCollinear{A}` và `{A,B}` → `PASS` (đúng toán học cho 2 điểm, nhưng 1 điểm là lời gọi sai) | Trung bình | `pr2.tex` Q2, Q3 |
| **N3** | Không có **tiếp tuyến kẻ từ điểm ngoài đường tròn** (hai tiếp điểm, hai tiếp tuyến); chỉ có `\GeoTangentLength` và `\GeoLine{tangent-circle=,at=}` (cần biết tiếp điểm). Phải dùng `polar-line` + `line-circle-intersect` | Trung bình (bài toán rất phổ biến: IMO 2009, 2011, 2017, 2023) | Đọc `COMMANDS.md`/`src/fastgeo-line.code.tex`; thử `type=tangent-points` → cảnh báo `unknown type` |
| **N4** | Không có **điểm giữa cung** (điểm chính giữa cung AB không chứa C) | Trung bình (IMO 2010, 2012, 2013...) | thử `type=arc-midpoint` → `unknown type`. `\GeoArc` có điểm `<id>_mid` nhưng chỉ cho cung đã định nghĩa bằng góc quét, không chọn theo "cung không chứa C" |
| **N5** | Không có **giao điểm đoạn–đoạn / tia / đoạn–đường tròn có kiểm tra thuộc đoạn**; `line-line-intersect` luôn là đường thẳng đầy đủ | Trung bình | thử `type=segment-segment-intersect` → `unknown type`. Hệ quả: ví dụ phải tự kiểm tra điểm có nằm giữa hay không (cũng là B12) |
| **N6** | Không có **phân giác của hai đường thẳng** (chỉ phân giác góc tại ba điểm, `\GeoAngleBisector{L}{A}{B}{C}`) | Thấp | thử `type=angle-bisector` → `unknown type` |
| **N7** | Giao hai đường **song song** cho `nan` kèm cảnh báo; các lệnh sau dùng `nan` lan truyền | Thấp (đã có cảnh báo; hành vi nhất quán với Pha 4) | `\GeoPoint{type=intersection}` hai đường trùng → warning + `nan` |
| **N8** | **Nhiễu số 1e-13** khi một nghiệm giao điểm đã nằm trên đường tròn (đã thấy ở EVAL A1/A2, nay xếp thành mục riêng): kết quả `-9.4e-14` thay vì `0`, hiện ra trong bảng số | Thấp–trung bình (xấu về hiển thị, không sai về toán) | EVAL-EXAMPLE-03 mục 4, A1, A2 |
| **N9** | **`COMMANDS.md` ghi "Phiên Bản 2.1" và "104 lệnh"** trong khi gói là 2.2.0; thư mục gốc còn tệp tạm (`debug_cyclo.*`, `fastgeo.sty.bak*`, `test_*.tex`, `test_step_*.pdf`, `fastgeo-manual.*.bak`) | Thấp (vệ sinh, nhưng gây hiểu nhầm) | `ls` thư mục gốc; đầu `COMMANDS.md` |
| **N11** | **Họ `\GeoIf...` có cùng lỗi như N1** (phát hiện khi làm Pha 1, chưa sửa): `\GeoIfCollinear{A,B,C,X}` với X không thẳng hàng → `yes`; `\GeoIfCollinear{A,B}` → `yes`, không cảnh báo | Nghiêm trọng (kết quả sai thầm lặng, rẽ nhánh sai) | Phép thử sau Pha 1 trên bản đã sửa: A(0,0), B(1,1), C(2,2), X(4,5) |
| **N10** | **Mã in trong tài liệu không được kiểm tra có chạy được** (EVAL mục 5.3: cú pháp giả trong 18 ví dụ). Sổ tay Phần IV đã tự động lấy mã từ `examples/mini/`, nhưng 18 ví dụ IMO không có cơ chế tương tự | Trung bình | EVAL-EXAMPLE-03 mục 5.3 |

Hai ghi chú trung thực về phép thử:

- Trong lần thử đầu, một số dòng của tôi lỗi cú pháp do **tôi gõ sai** (`line-out=` cho `reflect`, tham số của `\GeoDistance`). Tôi không tính chúng là phát hiện. A13 (phản xạ đường thẳng) dựa vào phép thử đã làm ở EVAL-EXAMPLE-03, không phải lần này.
- N1 tôi mới thử trên **một** bộ điểm cho mỗi lệnh; cần ca kiểm thử có hệ thống ở Pha 1 để biết chính xác lệnh nào bỏ qua đối số nào (có thể `\GeoAssertCollinear` chỉ đọc 3 điểm đầu, `\GeoAssertConcurrent` 3 đường đầu, `\GeoAssertConcyclic` 4 điểm đầu). Nguyên nhân gốc xem Pha 1.

---

## 3. Bảng Ánh Xạ: Giới Hạn → Pha

| Giới hạn | Nội dung | Pha |
|---|---|---|
| N1, N2 | Assert bỏ qua đối số thừa/thiếu | **Pha 1** |
| B2 | `\GeoAssertConcyclic` danh sách > 4 điểm (thực chất là N1) | Pha 1 |
| B6 | `\GeoAssertParallel` | Pha 2 |
| B7 | `\GeoAssertMidpoint` | Pha 2 |
| B13 | `\GeoAssertEqualDistances` (so hai khoảng cách bằng nhau) | Pha 2 |
| B8, B9, B10, B11, B12 | Kiểm tra phân giác, góc bù, chu vi, phương tích, thứ tự điểm | Pha 2 (B8, B9, B11, B12 mức "dễ"; B10 mức "thấp") |
| A13 | Phản xạ đường thẳng qua đường thẳng | Pha 3 |
| A14 | Tiếp tuyến song song với đường cho trước | Pha 3 |
| A15 | Điểm hình bình hành | Pha 3 |
| A10 | Tiếp điểm hai đường tròn tiếp xúc (đặt tên) | Pha 3 |
| A16 | Dựng theo góc: chuyển góc, đẳng giác của đường | Pha 3 |
| A17 | Dựng từ phương tích, trung trực ∩ cung, v.v. | Pha 3 (từng phần) |
| N3 | Tiếp tuyến từ điểm ngoài | Pha 3 |
| N4 | Điểm giữa cung | Pha 3 |
| N5 | Giao đoạn/tia | Pha 3 |
| N6 | Phân giác hai đường | Pha 3 |
| E2 | `\GeoIfInside` (điểm trong tam giác) | Pha 3 |
| C1 | Lệnh vỏ bọc không dùng được ở preamble | Pha 4 |
| N8 | Nhiễu 1e-13 | Pha 4 |
| D3, D4 | Hướng dẫn kiểu nét; tự co giãn khi điểm xa | Pha 5 |
| N10, mục 7.1 EVAL | Viết lại ví dụ IMO bằng lệnh của gói; số liệu tính thật | Pha 6 |
| N9 | Vệ sinh tài liệu và thư mục | Pha 7 |
| E1 | Bộ giải hệ phương trình góc phi tuyến | **Không làm** (ngoài phạm vi; ghi vào sổ tay) |

---

## 4. Pha 0 — Lưới An Toàn và Quyết Định Chính Sách

**Mục tiêu**: chốt các quyết định ảnh hưởng nhiều pha, trước khi viết mã.

| Bước | Việc | Kết quả |
|---|---|---|
| 0.1 | Chạy toàn bộ cổng trên 2.2.0, ghi số liệu gốc (1289 PASS, golden 74 tài liệu, l3build 11, matrix 51/51) vào `phase0_report`-kiểu mới | Mốc so sánh |
| 0.2 | **Quyết định chính sách cho N1/N2**. Đề xuất: (a) mặc định mới là lỗi/`FAIL` khi số đối số sai (không PASS thầm lặng); (b) `compat=2.2` giữ hành vi cũ nhưng kèm cảnh báo; (c) ghi `UPGRADING.md`. Lý do: kết quả cũ là *sai*, không phải "khác" — nhưng người dùng có thể đã có tài liệu chứa `PASS` nhờ lỗi này, nên cần cờ | Quyết định ghi rõ |
| 0.3 | Quyết định tên và dạng cú pháp của lệnh mới (theo quy ước hiện có: `\GeoAssert<X>[tol=,status-out=]{list}`, `\GeoSolve{type=,…,points-out=}`) | Danh sách tên cố định, tránh đổi tên về sau |
| 0.4 | Viết ca kiểm thử **đỏ** cho N1/N2 (các phép thử ở mục 2) | Ca đỏ trên 2.2.0 |

**Tiêu chí hoàn thành**: số liệu gốc ghi lại; ca N1/N2 thất bại trên 2.2.0 đúng như mô tả (nếu không thất bại — ví dụ do tôi hiểu sai — sửa mục 2 trước khi đi tiếp).

---

## 5. Pha 1 — Sửa Kết Quả Sai Thầm Lặng Của Họ `\GeoAssert` (N1, N2, B2) — **ĐÃ LÀM (xem `phase_ex03_1_report.md`)**

**Đây là pha ưu tiên cao nhất**: lệnh kiểm chứng trả `PASS` sai làm mất giá trị của mọi bảng "kiểm chứng" dựa vào chúng.

**Nguyên nhân gốc (giả thuyết, cần xác nhận khi đọc mã)**: `src/fastgeo-extra.code.tex` (quanh dòng 1370–1393) gọi `\__fastgeo_assert_dispatch:nnn` rồi hàm `*_exec` lấy `\clist_item:Nn … {1}`, `{2}`, `{3}`… cố định, nên phần tử thứ n+1 trở đi không được đọc.

| Bước | Việc | Ghi chú |
|---|---|---|
| 1.1 | Thêm kiểm tra số đối tượng trong `\__fastgeo_assert_dispatch:nnn`: mỗi loại khai báo `min` và `max` (hoặc `any`) | `Collinear`: ≥3; `Concyclic`: ≥4; `Concurrent`: ≥3; `Orthogonal`, `Tangent`: =2 |
| 1.2 | `Collinear` với n>3: kiểm tra *mọi* điểm so với đường thẳng qua hai điểm đầu, lấy sai số lớn nhất (dung sai tương đối như hiện nay) | n=3 giữ nguyên kết quả cũ |
| 1.3 | `Concyclic` với n>4: tính đường tròn qua ba điểm đầu, kiểm tra mọi điểm còn lại; nếu ba điểm đầu thẳng hàng thì chọn ba điểm không thẳng hàng khác, nếu không có thì `FAIL` kèm thông báo | Giải quyết B2 |
| 1.4 | `Concurrent` với n>3: giao hai đường đầu, khoảng cách tới các đường còn lại | Hai đường đầu song song → chọn cặp khác hoặc `FAIL` có thông báo |
| 1.5 | Số đối tượng ngoài khoảng cho phép → `\__fastgeo_issue:nnn { assert-arity }` và trạng thái `FAIL` (hoặc `ERROR`, theo quyết định 0.2) | Thông báo ghi rõ lệnh, số nhận được, số cần |
| 1.6 | Cờ `compat=2.2` phục hồi hành vi cũ + cảnh báo | Chỉ để tái tạo tài liệu cũ |
| 1.7 | Ca kiểm thử: với mỗi lệnh, bộ (n đúng, đúng) → PASS; (n đúng, một điểm sai ở *bất kỳ vị trí nào*) → FAIL; (n<min) → thông báo; (n>max cho lệnh có max) → thông báo | Hoán vị vị trí điểm sai để chắc rằng không còn đối số bị bỏ qua |
| 1.8 | Quét 74 tài liệu golden và 18 ví dụ IMO: có tài liệu nào đổi `PASS`→`FAIL` không? | Kết quả đổi là *phát hiện*, ghi vào báo cáo pha, không tự động coi là lỗi của kế hoạch |

**Tiêu chí hoàn thành**: mọi ca ở 1.7 xanh trên 3 engine; ca đỏ của 0.4 chuyển xanh; golden không đổi trừ danh sách đã biết ở 1.8; ghi `UPGRADING.md`.

**Rủi ro**: tài liệu của người dùng đang "PASS" nhờ lỗi sẽ đổi sang FAIL. Đây là hành vi *đúng*, nhưng cần nói rõ trong CHANGELOG và UPGRADING, kèm `compat=2.2`.

---

## 6. Pha 2 — Bổ Sung Họ `\GeoAssert` Còn Thiếu (B6–B13) — **ĐÃ LÀM, trừ B10 (xem `phase_ex03_2_report.md`)**

Dùng chung bộ điều phối có kiểm tra số đối tượng của Pha 1 (vì vậy Pha 2 phải sau Pha 1), cùng khóa `tol=`, `status-out=`, cùng cách in PASS/FAIL.

| Bước | Lệnh đề xuất | Định nghĩa | Ca thử bắt buộc |
|---|---|---|---|
| 2.1 | `\GeoAssertParallel{L1,L2}` (B6) | Sai số = \|tích có hướng của hai vectơ chỉ phương\| / (độ dài × độ dài) | Hai đường song song, trùng nhau (nên PASS hay FAIL? — quyết định ở 0.3, đề xuất PASS và ghi rõ), cắt nhau |
| 2.2 | `\GeoAssertMidpoint{M,A,B}` (B7) | M−(A+B)/2 so với \|AB\| | M ở ngoài đường thẳng AB, A=B (suy biến) |
| 2.3 | `\GeoAssertEqualDistances{A,B,C,D}` (B13) | \|AB\|−\|CD\| tương đối; mở rộng: `{A,B;C,D;E,F}` cho nhiều cặp | Hai đoạn đều 0 |
| 2.4 | `\GeoAssertBisector{L,A,B,C}` (B8) | Hai góc tại đỉnh bằng nhau (dùng `\GeoAngle` không hướng) | Phân giác ngoài ≠ trong |
| 2.5 | `\GeoAssertSupplementary{α,β}` hoặc theo ba điểm (B9) | α+β=π (hoặc 180°) | Hai góc bằng nhau |
| 2.6 | `\GeoAssertPower{P,K,value}` / so phương tích hai điểm qua hai đường tròn (B11) | Dùng `\GeoPower` có sẵn | Điểm trên đường tròn → 0 |
| 2.7 | `\GeoAssertBetween{A,M,B}` (B12) | M nằm trên đoạn AB (tham số t∈[0,1] với dung sai) | M ngoài đoạn nhưng thẳng hàng; M không thẳng hàng |
| 2.8 | `\GeoAssertEqualPerimeter` (B10) | Chu vi hai đường gấp khúc | Mức ưu tiên thấp; có thể bỏ nếu không có nhu cầu ngoài IMO 2021 |

**Cách tính sai số** cho mọi lệnh mới: tương đối, cùng quy ước của `\__fastgeo_assert_finalize:n` (không tạo quy ước thứ hai). **Cấm** tự đặt ngưỡng tuyệt đối mới (đã có 62 ngưỡng tuyệt đối còn tồn đọng từ Pha 0–10; không thêm).

**Tiêu chí hoàn thành**: mỗi lệnh có (a) ca PASS, (b) ca FAIL, (c) ca suy biến, (d) ca số đối tượng sai (theo Pha 1), (e) mini example có `% expect:`, (f) dòng trong `COMMANDS.md`/tham chiếu.

---

## 7. Pha 3 — Lệnh Dựng Hình Còn Thiếu — **ĐÃ LÀM MỘT PHẦN (xem `phase_ex03_3_report.md`)**

Ưu tiên theo mức dùng trong 18 ví dụ và mức rõ ràng của định nghĩa. Mỗi lệnh mới là một `type=` của `\GeoSolve` hoặc một khóa của `\GeoLine`/`\GeoPoint`, **không** thêm lệnh cấp cao nếu `\GeoSolve` đã phủ được, để giữ bề mặt API nhỏ.

| Bước | Giới hạn | Đề xuất | Định nghĩa toán học | Suy biến cần ca thử |
|---|---|---|---|---|
| 3.1 | N3 | `\GeoSolve{type=tangent-points, point=P, circle=K, points-out={T1,T2}}` và `\GeoLine{tangents-from=P, circle=K}` | Điểm đối cực: T là giao của K với đường đối cực của P; 2 nghiệm khi P ngoài, 1 khi P trên, 0 khi P trong | P trên đường tròn → 1 nghiệm (T=P); P trong → cảnh báo, `nan`; P tâm |
| 3.2 | N4 | `type=arc-midpoint, circle=K, from=A, to=B, not-containing=C` (hoặc `side=`) | Giao của K với trung trực AB, chọn nghiệm theo dấu so với C | A, B đối tâm (hai nghiệm đều hợp lệ → cần `side=`); C trùng A hoặc B |
| 3.3 | N5 | Thêm khóa `domain=segment|ray|line` (mặc định `line`) vào `line-line-intersect`, `line-circle-intersect`; kết quả ngoài miền → `nan` kèm thông báo | Tham số t của điểm trên đoạn thuộc [0,1] | Giao tại đầu mút (t=0, t=1) với dung sai |
| 3.4 | A13 | `type=reflect` nhận `line=L, across=M` | Phản xạ hai điểm của L qua M rồi dựng đường; nếu L∥M hoặc L⟂M có trường hợp đặc biệt | L=M, L∥M, L cắt M tại điểm |
| 3.5 | A14 | `\GeoLine{parallel-to=L, tangent-circle=K, branch=1|2}` hoặc `type=parallel-tangents` | Hai đường song song L cách tâm K đúng r | L đi qua tâm; r=0 |
| 3.6 | A15 | `\GeoPoint{type=parallelogram, of={A,B,C}}` (điểm thứ tư D=A+C−B) | Vectơ | A,B,C thẳng hàng (không phải lỗi, nhưng cảnh báo hình suy biến) |
| 3.7 | A10 | `\GeoPoint{type=tangent-contact, of={K1,K2}}` | Tâm vị tự đúng khi tiếp xúc; nếu hai đường tròn không tiếp xúc thì cảnh báo, không đoán | Gần tiếp xúc trong dung sai |
| 3.8 | A16 | `\GeoLine{isogonal-line=L, at=A, triangle={A,B,C}}`; `type=angle-copy` | Phản xạ đường qua phân giác góc A; dựng điểm sao cho góc bằng góc cho trước | L trùng phân giác; góc 0 hoặc π |
| 3.9 | N6 | `\GeoLine{bisector-of={L1,L2}, branch=}` | Hai phân giác của hai đường cắt nhau; hai đường song song → đường giữa | Song song, trùng |
| 3.10 | E2 | `\GeoIfInside{P}{A,B,C}{true}{false}` (cùng dạng `\GeoIf…`), `\GeoAssertInside` | Dấu của ba tọa độ trọng tâm; biên tính là "trong" hay "ngoài" theo `strict=` | P trên cạnh, P trùng đỉnh, tam giác suy biến |
| 3.11 | A17 | Phần có định nghĩa rõ: `type=perp-bisector-arc` (trung trực ∩ cung, theo `side=`, dùng 3.2); phần còn lại ("cát tuyến song song", "tam giác biết cạnh và hai góc", "tứ giác ngoại tiếp") **chỉ làm khi có yêu cầu cụ thể**, vì định nghĩa của chúng mơ hồ trong EVAL | Ghi quyết định "không làm" trong báo cáo pha nếu bỏ |

**Tiêu chí hoàn thành mỗi bước**: kết quả khớp oracle độc lập (`qa/oracle.py` hoặc tính bằng Python/sympy ngoài), đối chứng với ít nhất ba cấu hình, bao gồm một cấu hình *số lớn* (tọa độ ~1e3) và một cấu hình *nhỏ* (~1e-3) để bắt lỗi ngưỡng tuyệt đối. Không dùng ngưỡng tuyệt đối mới.

---

## 8. Pha 4–6 (Pha 4 **ĐÃ LÀM**, xem `phase_ex03_4_report.md`)

### Pha 4 — Hạ tầng preamble và nhiễu số (C1, N8)

| Bước | Việc | Ghi chú |
|---|---|---|
| 4.1 | **C1**: vì sao các lệnh vỏ bọc (`\GeoMidpoint`, `\GeoCircumcenterFromPoints`...) đăng ký ở `begindocument`? Đọc mã tìm lý do (phụ thuộc gói khác? `\NewDocumentCommand` trong `\AtBeginDocument` để tránh xung đột tên?) | Kết quả điều tra quyết định 4.2 |
| 4.2a | Nếu không có lý do kỹ thuật: đăng ký ngay khi nạp gói | Thay đổi nhỏ |
| 4.2b | Nếu có lý do: giữ nguyên, và (i) ghi trong sổ tay Phần IV, (ii) cho thông báo rõ ràng khi gọi sớm thay vì `Undefined control sequence` | Dùng `\AtBeginDocument` + bẫy tên lệnh |
| 4.3 | **N8**: thêm bước "chuẩn hóa nhiễu" cho kết quả giao điểm: nếu |giá trị| < ε·(thang đo của bài toán) thì ghi 0, với ε tương đối (không phải ngưỡng tuyệt đối) | Chỉ áp cho lệnh giao điểm; kiểm tra không làm đổi golden ngoài các số vốn dĩ ≈0 |
| 4.4 | Đo lại bằng `qa/accuracy.py` trước/sau | Sai số lớn nhất không được tệ đi |

**Rủi ro của 4.3**: cắt về 0 có thể làm đổi tài liệu cũ (ví dụ `-9.4e-14` → `0`); đi qua `compat=2.2`.

### Pha 5 — Bố cục đồ họa (D3, D4) — **ĐÃ LÀM (xem `phase_ex03_5_report.md`)**

| Bước | Việc |
|---|---|
| 5.1 | **D3**: viết hướng dẫn "kiểu nét và lớp cho hình nhiều đường tròn" trong sổ tay (ví dụ có chạy được, lấy từ `examples/mini/`); kiểm tra các bộ `\GeoActivateLayers`/`\GeoActivatePrintStyles` đã có đủ |
| 5.2 | **D4**: `\GeoAutoClip` đo hộp bao nhưng không đặt `scale`. Thêm khóa `fit-width=<dim>` (tự tính `scale` để hộp bao vừa chiều rộng) và `outlier-factor=` (bỏ điểm quá xa khỏi hộp bao, vẽ mũi tên chỉ hướng). Khó nhất của pha này; có thể tách thành cuộc thử nghiệm riêng nếu không rõ yêu cầu |
| 5.3 | Ca kiểm thử bằng cách so kích thước hộp trong PDF (đã có `qa/` cách đo?) — nếu chưa có, ghi rõ đây là bước mới |

### Pha 6 — Viết lại 18 ví dụ IMO (N10, mục 7.1 EVAL) — **ĐÃ LÀM (xem `phase_ex03_6_report.md`)**

Pha này *kiểm chứng toàn bộ các pha trước*: nếu một ví dụ không viết lại được bằng lệnh của gói thì đó là giới hạn chưa nêu.

| Bước | Việc |
|---|---|
| 6.1 | Mỗi ví dụ chỉ nhập điểm gốc của đề; điểm dẫn xuất bằng `\GeoSolve`/`\GeoLine`/`<T>_…` |
| 6.2 | Mọi số kiểm chứng tính bằng `\GeoDistance`, `\GeoAngle`, `\GeoAssert…`, không gõ tay (xóa `0.00 × 10^-16` gõ tay) |
| 6.3 | Trang mã nguồn lấy từ tệp đã chạy (`\VerbatimInput` hoặc cơ chế `examples/mini/`), không gõ lại |
| 6.4 | Với mỗi ví dụ: khối `% expect:` do oracle độc lập tính (các điểm dẫn xuất khớp tới 1e-9) |
| 6.5 | Thống nhất số bài, số trang giữa các tệp (EVAL 5.6) |
| 6.6 | Cập nhật các tệp `limitations_evaluation.md` trong từng thư mục ví dụ cho khớp thực tế |

**Tiêu chí hoàn thành**: 18/18 biên dịch sạch trên 3 engine; điểm dẫn xuất tính thật; **không** còn lệnh nào trong trang mã nguồn không tồn tại (có kiểm tra tự động: trích các `\Geo…` trong khối mã và đối chiếu với danh sách lệnh).

---

## 9. Pha 7 — Tài Liệu, Phát Hành, và Những Điều Kế Hoạch Chưa Kiểm Chứng — **ĐÃ LÀM, trừ mục 7.5 (xem `phase_ex03_7_report.md`)**

| Bước | Việc |
|---|---|
| 7.1 | Cập nhật `reference-commands.tex`, `COMMANDS.md` (sửa tiêu đề "Phiên Bản 2.1", số lệnh), `docs/fastgeo-api-reference.md` bằng `tools/make_reference.py`; không sửa tay |
| 7.2 | `CHANGELOG.md`, `UPGRADING.md` (đặc biệt N1/N2), tăng `src/VERSION` lên 2.3.0 |
| 7.3 | **Vệ sinh (N9)**: xử lý `fastgeo.sty.bak*`, `debug_cyclo.*`, `test_*.tex`, `test_step_*.pdf`, `fastgeo-manual.*.bak` — *không xóa* khi chưa được người sở hữu đồng ý; đề xuất chuyển vào `attic/` hoặc `.gitignore` |
| 7.4 | Chạy toàn bộ cổng; `qa/release_diff.py` so với 2.2.0; viết `phaseNN_report.md` |
| 7.5 | Các mục còn tồn đọng ngoài kế hoạch này: chọn giấy phép, tạo tag `v2.3.0`, thử trên TeX Live cũ/Linux/macOS — **cần quyết định của người sở hữu** |

### Những điều kế hoạch này chưa kiểm chứng

- Nguyên nhân gốc của N1 (đọc `\clist_item:Nn` cố định) là **giả thuyết từ việc đọc mã, chưa được xác nhận bằng bản sửa**. Phần đầu Pha 1 phải kiểm tra lại.
- Các tên lệnh/khóa ở Pha 2–3 là **đề xuất**; xung đột tên với lệnh hiện có chưa được tra hết. Bước 0.3 phải làm việc đó (`tools/coverage.py` + grep).
- Không rà toàn bộ 103 lệnh để tìm thêm lỗi kiểu N1: tôi chỉ thử 5 lệnh `\GeoAssert` và vài `type=` của `\GeoSolve`. **Có thể còn lệnh khác bỏ qua đối số thừa** (ví dụ `\GeoPolygonArea` với danh sách đỉnh, `\GeoIfCollinear`); nên thêm một lượt quét "arity" tự động ở Pha 1 (bước 1.7 mở rộng).
- Tôi chưa đo mức dùng thực tế của từng lệnh thiếu ngoài 18 ví dụ này; thứ tự ưu tiên là phán đoán dựa trên đó.
- E1 (hệ phương trình góc phi tuyến) được để ngoài phạm vi theo phán đoán; nếu người dùng cần, đó là dự án riêng.

---

## 10. Thứ Tự, Phụ Thuộc, Tiêu Chí Hoàn Thành

```
Pha 0 ──► Pha 1 ──► Pha 2
   │         └────► Pha 3 ──► Pha 5 (D4 dùng 3.x ít)
   └──► Pha 4 (độc lập, có thể song song với Pha 2–3 khi không đụng cùng tệp)
                    Pha 2 + 3 + 4 + 5 ──► Pha 6 ──► Pha 7
```

| Pha | Quy mô (tương đối) | Rủi ro chính | Đổi hành vi cũ? |
|---|---|---|---|
| 0 | Nhỏ | Quyết định chưa chốt | Không |
| 1 | Trung bình | Tài liệu cũ đổi PASS→FAIL | **Có** (`compat=2.2`) |
| 2 | Trung bình | Quy ước dung sai nhất quán | Không (lệnh mới) |
| 3 | Lớn | Suy biến; tên lệnh | Không (lệnh mới), trừ khóa `domain=` mặc định `line` |
| 4 | Nhỏ–trung bình | Nhiễu → 0 đổi đầu ra | Có (4.3) |
| 5 | Trung bình | 5.2 yêu cầu chưa rõ | Không |
| 6 | Lớn (18 tài liệu) | Phát hiện thêm giới hạn | Không |
| 7 | Nhỏ | Cần quyết định của chủ sở hữu | Không |

**Nếu chỉ làm được một phần**, thứ tự đáng làm nhất: **Pha 1** (sửa kết quả sai) → Pha 2 (B6, B7, B13, những lệnh kiểm chứng được dùng nhiều nhất) → Pha 3 các bước 3.1, 3.2, 3.4 → Pha 6 (kiểm chứng bằng ví dụ thật).

**Định nghĩa "xong" cho toàn bộ kế hoạch**: mọi cổng ở mục 1.4 xanh; 15 giới hạn ✘ của EVAL được xử lý hoặc có quyết định "không làm" kèm lý do; N1/N2 được sửa và có ca kiểm thử hoán vị; 18 ví dụ IMO tính điểm dẫn xuất bằng gói; báo cáo mỗi pha ghi cái chưa đo.
