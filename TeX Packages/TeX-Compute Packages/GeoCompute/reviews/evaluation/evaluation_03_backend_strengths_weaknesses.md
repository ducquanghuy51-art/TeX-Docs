# Đánh Giá Toàn Diện `fastgeo.sty` Với Vai Trò Backend Tính Toán Hình Học Trong LaTeX

- **Đối tượng:** [`fastgeo.sty`](../fastgeo.sty) — 18.874 dòng `expl3`, khoảng 103 lệnh `\Geo...` công khai (bản khai báo `2026/11/01`, kèm các mở rộng "Module 6 / v2.1").
- **Ngày đánh giá:** 09/11/2026
- **Phạm vi:** Chỉ đánh giá vai trò **backend tính toán** (dựng đối tượng, giải tích, trả số/chuỗi cho TikZ và tài liệu). Phần vẽ hình, nhãn tự động, lớp z-index chỉ được nhắc đến khi ảnh hưởng đến backend.
- **Lưu ý về mức độ kiểm chứng:** Tôi **không** kiểm toán từng dòng của 18.874 dòng. Đánh giá dựa trên (1) khảo sát cấu trúc mã nguồn, (2) đối chiếu hai đánh giá có sẵn trong thư mục này (`evaluation_01.md`, `fix_evaluation_01.md`), (3) các thử nghiệm biên dịch thực tế do tôi chạy trên TeX Live 2025 (mục 2). Mọi con số đo được đều ghi rõ là mẫu nhỏ; các nhận định chưa kiểm chứng được gắn nhãn *(chưa kiểm chứng)*.
- **Ghi chú tên thư mục:** Yêu cầu ghi "evalution"; tôi dùng thư mục đã có sẵn là `evaluation/`.

---

## 1. Tóm Tắt Nhanh

| Khía cạnh | Nhận định |
|---|---|
| Vị thế | Backend hình học giải tích thuần `expl3`/`l3fp`, chạy trên cả `pdflatex`, `xelatex`, `lualatex`, không cần `--shell-escape`. |
| Điểm mạnh nhất | Độ chính xác số (~16 chữ số), không giới hạn 16383pt của TeX, phạm vi tính năng hình học rất rộng, truy xuất khả triển `\GeoVal`. |
| Phát hiện vòng 2 | Thuật toán lõi đúng ở tỉ lệ thường (Feuerbach, Euler ~1e-15), nhưng **ngưỡng tuyệt đối** làm sai dữ liệu nhỏ (≤1e-6) và có lỗi im lặng (`.d` của mặt phẳng, `\GeoNum`). Xem mục 8. |
| Phát hiện vòng 3 | Apollonius/Soddy, cung–quạt, hạt giống ngẫu nhiên, tối ưu hóa đều đúng và tái lập được; ví dụ đi kèm biên dịch. Nhưng `\GeoScopeEnd` và `\GeoClearWorkspace` **không giải phóng giá trị/bộ nhớ**, `\GeoOptimize` rất chậm. Xem mục 9. |
| Phát hiện vòng 4 | Schiffler/Steiner/Simson/cabinet 3D đúng. **Trần ~160 tam giác là do số `id` khác nhau**, không phải số lần gọi: tái dùng `id` chạy được 250 tam giác với string pool phẳng (mục 10.2). |
| Phát hiện vòng 5 | Pascal, Monge (đúng khóa), tên có `_` và 3 engine đều đúng. Nhưng `type=monge` + `through=` cho kết quả rác 1e12 thầm lặng, và 83/103 lệnh công khai không có trong sổ tay. Xem mục 11. |
| Phát hiện vòng 6 | Miquel, Desargues, Newton–Gauss, Droz-Farny, `\GeoLocusPlot` đều đúng (đối chiếu dựng hình độc lập). Họ lỗi chung: thuộc tính không tồn tại đọc thành 0, đầu vào sai kiểu hoặc suy biến cho kết quả rác thầm lặng. Xem mục 12.3. |
| Phát hiện vòng 7 | Điều hòa, phương tích, tiếp tuyến, diện tích đa giác lõm, trục đẳng phương, tiếp tuyến chung, trọng tâm có trọng số, Pappus đều đúng (tổng 20 đại lượng/định lý đã kiểm chứng). Điểm yếu: khóa API gần nghĩa mà khác nhau (`weights` vs `barycentric`), suy biến xử lý không đồng nhất (cảnh báo mềm vs lỗi cứng `-inf`). Xem mục 13. |
| Phát hiện vòng 8 | Hình học 3D (tọa độ cầu/trụ, quay Rodrigues, chiếu, đối xứng, giao đường–mặt, mặt cầu qua 4 điểm), đồng dạng xoắn, tam tuyến tính, `\GeoSweep` đều đúng. Định lượng: surd nhận dạng `c·√n` nhưng **0/6** dạng `a + b√n`. Xem mục 14. |
| Phát hiện vòng 9 | Tương thích tốt (babel-vi, hyperref, tikz, pgfplots, beamer); điểm ngẫu nhiên đều theo diện tích; liên hợp, đẳng động, mix-tiếp xúc đúng ~1e-15. Lỗi mới: `circle-tangent-ppl` hỏng khi đường thẳng ∥ dây AB dù nghiệm tồn tại. Xem mục 15. |
| Phát hiện vòng 10 | Apollonius `pll`/`llr`, giao mặt–mặt/mặt–cầu, 6 lớp tài liệu, fontspec+unicode-math đều đúng. **`circle-tangent-ppc` hỏng hoàn toàn** (nan, mọi cấu hình đã thử), `ppl` hỏng khi ∥. Lỗi tập trung ở lệnh không có ví dụ/kiểm thử trong kho. Xem mục 16. |
| Phát hiện vòng 11 | **Nguyên nhân gốc của họ lỗi suy biến/kích thước nhỏ:** hàm Cramer 2×2 trung tâm dùng ngưỡng tuyệt đối `1e-12` và "trả (0,0) rồi đi tiếp"; giao hai đường không song song ở tỉ lệ 1e-7 trả (0,0). Sửa một hàm này cải thiện hàng chục lệnh. `\GeoVal` dùng được trong tiêu đề/mục lục/`hyperref`; revtex4-2, llncs, elsarticle, IEEEtran, `\include` đều ổn. Xem mục 17. |
| Phát hiện vòng 12 | **Vá thử trên bản sao (không đụng kho):** 2 thay đổi một dòng (ngưỡng tương đối trong Cramer 2×2; bỏ `+ 1` trong `\GeoIfCollinear/Parallel/Perpendicular`) sửa được giao điểm tỉ lệ 1e-7 và `\GeoIfCollinear` dữ liệu nhỏ, **đầu ra giống hệt trên 8 tài liệu mẫu**. `ppl`∥, `ppc`, Monge, đồng viên, tam giác nhỏ không được sửa bởi hai bản vá. Xem mục 18. |
| Phát hiện vòng 13 | **Biên dịch toàn bộ 53 tệp của kho (39 ví dụ + 14 `test_*.tex`) trên bản gốc và bản vá:** 47 ra PDF, văn bản PDF **giống hệt** giữa hai bản ở cả 47 (không hồi quy). 5 tệp thử không biên dịch được, trong đó 2 do lỗi thật: thông điệp `undefined-point` được dùng nhưng chưa khai báo (`\msg_new` thiếu) nên báo lỗi cứng. Xem mục 19. |
| Điểm yếu nhất | **Hiệu năng và bộ nhớ chuỗi** (hết `pool size` ở ~167 tam giác), chẩn đoán lỗi nghèo nàn khi nhập sai, kiến trúc một file khổng lồ khó bảo trì, định dạng đại số (surd) hạn chế. |
| Phù hợp | Đề thi, bài giảng, tài liệu có vài chục đến vài trăm đối tượng; cần số liệu chính xác trong `pdflatex`. |
| Không phù hợp | Tài liệu sinh hàng loạt hàng trăm tam giác trong một lần biên dịch; kiểm chứng hình học nghiêm ngặt (cần số học chính xác/CAS); bài toán dựng hình tối ưu hay locus nặng. |

---

## 2. Bằng Chứng Thực Nghiệm (Do Tôi Chạy Trực Tiếp)

Môi trường: TeX Live 2025, Windows 11. Chi tiết mỗi thử nghiệm được viết ngắn gọn để có thể tái hiện.

### 2.1. Độ chính xác

| Thử nghiệm | Kết quả | Nhận xét |
|---|---|---|
| Tam giác A(0,4), B(−3,0), C(3,0): O, H, I, G, R, r, diện tích | O=(0, 0,875), R=3,125, r=1,5, S=12, H=(0, 2,25), I=(0, 1,5) | Khớp hoàn toàn với giá trị giải tích. |
| Hệ thức Euler `H − O = 3(G − O)` (tam giác lệch (1,2),(9,1),(4,8), đo lại bằng `p_eval:n`) | Hiệu = `1e-15` | Nhất quán nội bộ rất tốt. **Đính chính:** bản trước ghi `0, 0` qua `\GeoNum`, nhưng `\GeoNum` không phải bộ tính biểu thức (xem mục 8.2, #7), nên kết quả đó vô giá trị. |
| Tọa độ cỡ triệu: P(10⁶,2·10⁶), Q(−3·10⁶, 10⁶+1), R(2·10⁶,−5·10⁶) | Tâm ngoại tiếp `(−189655,8341261839; −1741379,404875169)`, R=3925964,958439459 | Đối chiếu bằng số hữu tỉ chính xác (Python `Fraction`): `−189655,83412618394; −1741379,404875169; 3925964,9584394586` → sai lệch ở chữ số có nghĩa thứ 16–17. |
| Ba điểm thẳng hàng | Cảnh báo `the vertices are collinear; R, r and derived objects are undefined`, biên dịch **không** sập | Xử lý suy biến mềm, đúng hướng. |

**Kết luận:** Với dữ liệu thông thường và cả dữ liệu rất lớn, kết quả chính xác ở mức `decimal64` (≈16 chữ số). Đây là bước nhảy rất lớn so với `pgfmath`/`dimen` thuần TeX.

### 2.2. Tương thích engine

Cùng một tệp thử, cùng kết quả, **không lỗi** trên cả ba engine:

| Engine | Thời gian (tệp nhỏ) |
|---|---|
| `pdflatex` | ~1,4 s |
| `lualatex` | ~2,8 s |
| `xelatex` | ~6,8 s |

Tốc độ chênh lệch chủ yếu đến từ thời gian khởi động font của engine, không phải từ `fastgeo`.

### 2.3. Hiệu năng và bộ nhớ (điểm yếu lớn)

Mỗi lần gọi `\GeoTriangle` (kèm 3 điểm, yêu cầu `circumcenter`, `orthocenter`, `incenter`) với `pdflatex`:

| Số tam giác trong một tài liệu | Thời gian biên dịch | Ghi chú |
|---|---|---|
| 1 | 0,75 s | gồm khởi động |
| 10 | 5,3 s | ≈ 0,5 s/tam giác |
| 40 | 30,6 s | ≈ 0,75 s/tam giác (tăng theo hướng siêu tuyến tính) |
| 200 | **Thất bại sau ~4 phút** | `TeX capacity exceeded, sorry [pool size=5435982]` tại tam giác thứ 167 |

Số liệu từ log của lần chạy 40 tam giác: ~1,34 triệu ký tự trong string pool (≈ 33.000 ký tự/tam giác), 44.264 chuỗi, 72.970 tên lệnh nhiều chữ cái. Với cấu hình mặc định của TeX Live, **trần thực tế khoảng 160 tam giác đầy đủ trong một tài liệu**, trừ khi người dùng nâng `pool_size` trong `texmf.cnf`.

Nguyên nhân gần đúng (xem thêm mục 4): mỗi `\GeoTriangle` tạo hàng chục đối tượng con (tên biến toàn cục `\g_fastgeo_obj_<id>_<attr>_fp`) kể cả khi người dùng không dùng đến; các tên này làm phình string pool vì mỗi tên biến là một chuỗi mới. Đây là suy luận từ cấu trúc mã và số liệu log, tôi chưa profile từng hàm.

### 2.4. Xử lý lỗi nhập liệu

| Tình huống | Quan sát |
|---|---|
| Khai báo lại `id=A` đã tồn tại | Giá trị mới ghi đè (A.x = 5), **không thấy cảnh báo** trong log ở cấu hình mặc định, dù có sẵn thông điệp `object-redefined` (có thể chỉ hiện ở chế độ nghiêm ngặt, *chưa kiểm chứng*). |
| `pos={1,}` (thiếu tọa độ) | 4 lỗi dây chuyền `Use of \??? doesn't match its definition` và `Invalid operation (())^(2)` ở các lệnh sau. Thông điệp không chỉ ra "tọa độ trống". |
| `\GeoVal{Nope.x}` (đối tượng không tồn tại) | Biên dịch tiếp, xuất `0` thầm lặng *(quan sát từ nội dung PDF)*. Dễ che giấu lỗi chính tả. |
| Phím không hợp lệ (`points` trong `\GeoPlane`, do tôi viết sai cú pháp) | Báo lỗi chuẩn `key ... is unknown` của `l3keys` — rõ ràng. |

### 2.5. Định dạng đại số (`\GeoPrint[format=surd]`)

Tâm nội tiếp của tam giác vuông cân (0,0),(1,0),(0,1) có `I.x = 1 − √2/2 = (2−√2)/2`. Với `format=surd`, kết quả in ra là **`0.2929`** (thập phân), tức bộ tái tạo căn thức không nhận dạng được dạng `a − b√2` có mẫu số 2. Đây chỉ là một mẫu; không đủ kết luận về mọi trường hợp, nhưng cho thấy bộ surd là *heuristic*, không phải đại số ký hiệu.

---

## 3. Điểm Mạnh

### 3.1. Độ chính xác và dải số vượt trội so với TeX thuần
- Nền tảng `l3fp` (IEEE-754 `decimal64`) cho ≈16 chữ số có nghĩa và số mũ rất rộng. Đã xác nhận thực nghiệm với tọa độ cỡ 10⁶ (mục 2.1), nơi `\dimexpr`/`pgfmath` mặc định sẽ tràn hoặc mất độ chính xác.
- Không rơi vào lỗi `Dimension too large` như các gói dùng thanh ghi `dimen`.

### 3.2. Độc lập engine, không cần `--shell-escape`
- Chạy giống nhau trên `pdflatex`, `xelatex`, `lualatex` (mục 2.2). Lợi thế lớn trong hệ thống biên dịch cố định như Overleaf cơ bản, nhà xuất bản, hay đề thi đóng gói.
- Chỉ phụ thuộc `expl3`, `amsmath`, `array` (TikZ là tùy chọn cho phần xuất hình).

### 3.3. Phạm vi tính năng rất rộng, một API thống nhất
Khoảng 103 lệnh công khai, gồm:
- **Đối tượng cơ bản:** `\GeoPoint`, `\GeoVector`, `\GeoLine`, `\GeoCircle`, `\GeoPlane`, `\GeoSphere`, `\GeoTriangle`.
- **Cônic và cung:** `\GeoConic`, `\GeoEllipse`, `\GeoHyperbola`, `\GeoParabola`, `\GeoArc`, `\GeoSector`.
- **Tâm/điểm đặc biệt tam giác:** Gergonne, Nagel, Lemoine, Miquel, Schiffler, Terquem, Orthopole, Spiral/Similarity center...
- **Đường đặc biệt:** Simson, Steiner, Newton, Pascal, Pappus, Monge, Droz-Farny, Desargues axis, trục đẳng phương, cực – đối cực.
- **Biến hình:** đồng dạng, vị tự, nghịch đảo, tịnh tiến, đối xứng trượt.
- **Giải bài toán Apollonius/bitangent** (`\GeoBitangents`, `\GeoSolve`).
- **Kiểm chứng logic:** `\GeoAssertCollinear/Concurrent/Concyclic/Orthogonal/Tangent` và `\GeoIfCollinear/Concyclic/...` cho phép viết điều kiện rẽ nhánh theo tính chất hình học ngay trong tài liệu.
- **Tiện ích:** `\GeoOptimize`, `\GeoLocusPlot`, `\GeoRadicalCenter`, `\GeoPolygonArea`...

Phần lớn các gói LaTeX hình học khác không có độ phủ này ở tầng tính toán (nhiều gói chỉ vẽ).

### 3.4. Truy xuất khả triển `\GeoVal` và cầu nối `\GeoNum`
- `\GeoVal{A.x}`, `\GeoVal{T.area}` là lệnh **khả triển**, nhúng được vào `\fp_eval:n`, tọa độ TikZ, tham số `pgfplots` mà không cần macro trung gian.
- ~~`\GeoNum{...}` cho phép biểu thức số học~~ **Đính chính (09–10/11):** `\GeoNum{X}` chỉ là `p_eval:n` bao quanh bộ tách `id.attr`; nó nhận `U.R` (ra 4,5612) nhưng `\GeoNum{1+2}` ra `0`. Để tính biểu thức, dùng `p_eval:n` trong `\ExplSyntaxOn` hoặc `peval` (LaTeX 2022+), kèm `\GeoVal`; cả hai đã được kiểm chứng ở mục 8.

### 3.5. Đa hình 2D/3D
- Tự suy ra số chiều từ số tọa độ; cùng lệnh (`\GeoPoint type=midpoint`, `\GeoDistance`) hoạt động cho 2D và 3D (đã kiểm: trung điểm 3D `M=(2,5; 4; 3)`).

### 3.6. Kiến trúc lưu trữ hai tầng với định dạng trì hoãn
- Tầng 1: thanh ghi `fp` toàn cục để tính toán nhanh. Tầng 2: chuỗi đã định dạng (`l3prop`) chỉ tạo khi cần (lazy cache). Ý tưởng đúng đắn để tránh chạy thuật toán phân số liên tục cho mọi giá trị.

### 3.7. Xử lý suy biến mềm và hệ thống thông điệp có cấu trúc
- Có `\msg_new:nnn` cho các lớp lỗi (`degenerate`, `unknown-object`, `missing-id`...); `\GeoSetup{on-error=warning|error}` cho phép chọn chính sách. Trường hợp thẳng hàng được cảnh báo thay vì làm sập (mục 2.1).

### 3.8. Tài liệu và ví dụ đi kèm đồ sộ
- Sổ tay `fastgeo-manual.tex` (~5.900 dòng), bộ ví dụ VMO 2009–2026, Brocard, Feuerbach, Descartes–Soddy, Simson–Steiner. Đây là lợi thế thật sự về khả năng học và kiểm chứng hồi quy.

### 3.9. Đã khắc phục nhiều lỗi nghiêm trọng của đánh giá trước
- `evaluation_01.md` ghi nhận lỗi lạm dụng `\tl_if_empty:NF` làm hỏng cônic/cung, thiếu cơ chế dọn dẹp, v.v. Trong mã hiện tại đã có `\GeoClearWorkspace`, `\GeoScopeBegin/End`, và các vị trí `\tl_if_empty:NF` tôi mở xem đều dùng đúng (một nhánh). Tuy nhiên tôi **chưa kiểm lại toàn bộ** 199 vị trí gọi `:NF` hiện có, nên không khẳng định nhóm lỗi này đã sạch hoàn toàn.

---

## 4. Điểm Yếu

### 4.1. Hiệu năng kém và cạn bộ nhớ chuỗi (nghiêm trọng)
- ≈0,5–0,75 s mỗi `\GeoTriangle` đầy đủ; tăng siêu tuyến tính (mục 2.3).
- **Giới hạn cứng ≈160 tam giác/tài liệu** với `pool_size` mặc định, kết thúc bằng `TeX capacity exceeded`, lỗi nghiêm trọng vì làm mất toàn bộ PDF.
- Hướng giảm thiểu: tính **lười** (chỉ tạo đối tượng được yêu cầu trong `centers=`), dùng tên biến theo `\csname` ít hơn hoặc lưu thuộc tính trong một `\tl`/`prop` chung cho mỗi đối tượng thay vì mỗi thuộc tính một macro; cung cấp bộ giải phóng đối tượng hiệu quả.
- Đánh giá trước (`evaluation_01.md`) cũng nêu việc tính vô điều kiện hàng chục đối tượng con trong mỗi `\GeoTriangle`; thử nghiệm trên cho thấy hậu quả thực tế vẫn còn *(chưa xác nhận số lượng đối tượng con hiện tại)*.

### 4.2. Chẩn đoán lỗi kém khi nhập sai
- Tham số thiếu (`pos={1,}`) sinh chuỗi lỗi dây chuyền khó hiểu (`Invalid operation (())^(2)`), lỗi lan sang các lệnh sau.
- `\GeoVal` của đối tượng không tồn tại im lặng trả `0` (mục 2.4), nguy hiểm với tài liệu in: kết quả sai nhưng biên dịch "thành công".
- Khai báo trùng `id` ghi đè thầm lặng ở cấu hình mặc định.

### 4.3. Không phải số học chính xác/ký hiệu
- Mọi thứ là số thực dấu phẩy động 16 chữ số. Tính chất như "thẳng hàng", "đồng viên" được so sánh bằng ngưỡng sai số (ví dụ `\c__fastgeo_eps_fp = 1e-12` và `1e-8` rải rác trong mã). Các ngưỡng này **cố định, không co giãn theo tỉ lệ dữ liệu**: dữ liệu cỡ 10⁶ hay 10⁻⁶ có thể cho kết luận sai (dương tính giả/âm tính giả). *(Suy luận từ mã; chưa có phản ví dụ cụ thể.)*
- Do đó `\GeoAssert...` và `\GeoIf...` là kiểm tra **số học gần đúng**, không phải chứng minh.
- Không có số hữu tỉ chính xác, không có đa thức; không giải được tổng quát hệ phi tuyến.

### 4.4. Định dạng đại số (surd/phân số) mang tính heuristic
- Bộ tái tạo phân số liên tục và căn thức bậc hai nhận dạng được một số dạng đơn giản, nhưng thất bại với `(2−√2)/2` (mục 2.5). Người dùng muốn đáp án dạng đóng để in vào lời giải sẽ vẫn phải tự biến đổi.
- Kết quả dạng đại số có thể nhận dạng sai (khớp ngẫu nhiên trong dung sai) — rủi ro cố hữu của phương pháp *nhận dạng từ số thực*. *(Chưa tìm thấy ca sai cụ thể.)*

### 4.5. Kiến trúc mã nguồn: một tệp khổng lồ, khó bảo trì
- 18.874 dòng trong một `.sty`; `\GeoConic` một mình dài hàng trăm dòng; 2.800 lệnh `fp_set/fp_eval`.
- Thư mục gốc có sáu bản sao lưu `fastgeo.sty.bak...bak6`, nhiều tệp `test_*.tex` rời rạc và thêm một bản `tests/fastgeo.sty` (chưa so sánh nội dung với bản chính): dấu hiệu thiếu quy trình kiểm thử tự động và quản lý phiên bản.
- Số phiên bản không nhất quán: `\ProvidesExplPackage {fastgeo} {2026/11/01} {1.0.0}` trong khi đánh giá/tài liệu nhắc v2.0 và "v2.1 extensions".
- Khuyến nghị: tách module (`fastgeo-core`, `-triangle`, `-conic`, `-3d`, `-draw`), thiết lập bộ kiểm thử hồi quy (`l3build`) với giá trị chuẩn.

### 4.6. Thiết kế API và ràng buộc định danh
- ~~Tên đối tượng bị hạn chế (tránh `_`)~~ **Đính chính vòng 5 (mục 11.1):** `A_1`, `B_1` hoạt động bình thường trong bản hiện tại. Giới hạn từ các đánh giá cũ có vẻ đã được khắc phục; chưa thử các trường hợp biên.
- Lệnh đối tượng là *global* mặc định; cần `\GeoScopeBegin/End` hoặc `\GeoClearWorkspace` để quản lý vòng đời, dễ gây xung đột trong tài liệu lớn nhiều phần.
- Cú pháp key-value rất mô tả nhưng dài dòng; một bài VMO phải khai báo nhiều dòng `\GeoPoint{id=..., type=..., of=..., in=...}`.

### 4.7. Phạm vi thuật toán còn hạn chế
- Không có giải hệ tổng quát bậc cao, giao đường cônic–cônic tổng quát, đa giác lồi/cắt, hay hình học vi phân. Việc "dựng hình tối ưu/locus" (`\GeoOptimize`, `\GeoLocusPlot`) chạy bằng lấy mẫu số, tốn thời gian TeX; *chưa đo*.
- Nhiều bài toán Olympic cần dựng mà đề bài không cho tọa độ; người dùng phải tự chọn hệ tọa độ đủ thuận lợi (gói không tự chọn).

### 4.8. Phụ thuộc vào kiểu tính toán gói `expl3` ở chế độ sách
- Một số tiện ích Module 6 (`GeoCode`, `\GeoVerbatimSetup`) phụ thuộc có điều kiện vào `fancyvrb` thông qua `\cs_if_exist:NT`, nên hành vi thay đổi tùy gói được nạp trước/sau, khó dự đoán.

---

## 5. So Sánh Vị Thế Với Các Lựa Chọn Khác

| Tiêu chí | `fastgeo` | `tkz-euclide` / `pgfmath` | `tkz-elements`/`luageo` (Lua) | Python/SymPy ngoài |
|---|---|---|---|---|
| Độ chính xác | ~16 chữ số | thấp hơn (dimen/pgfmath) | ~double | chính xác/ký hiệu |
| Engine | pdf/xe/lua | mọi engine | chỉ LuaLaTeX | cần shell-escape |
| Tốc độ lô lớn | **kém** (mục 2.3) | tốt | **tốt** | tốt |
| Phạm vi tính năng tính toán | **rộng nhất** | trung bình | rộng | vô hạn |
| Kết quả đại số dạng đóng | heuristic | không | hạn chế | **tốt nhất** |

(So sánh mang tính định tính theo hiểu biết chung về các gói; tôi **không** chạy các gói khác trong phiên này.)

---

## 6. Bảng Chấm Điểm (Thang 10, Đánh Giá Chủ Quan Dựa Trên Bằng Chứng Trên)

| Tiêu chí | Điểm | Căn cứ chính |
|---|---|---|
| Độ chính xác số | 9 | Khớp tới chữ số 16 ở tỉ lệ thường; Feuerbach/Euler ~1e-15 (mục 8.1) |
| Độ phủ tính năng | 9 | ~103 lệnh; Soddy, Apollonius, cung–quạt, tối ưu, locus đều có và đúng (mục 9.1; ~40 định lý/đại lượng đúng; nhưng `ppc` hỏng hoàn toàn, `ppl` hỏng khi ∥: mục 16.2) |
| Tương thích engine/gói | 9 | 3 engine đều chạy; babel-vi, hyperref, tikz, pgfplots, beamer không xung đột (mục 15.1) |
| Hiệu năng / quy mô | 3,5 | Cạn pool ở ~167 `id` tam giác khác nhau (tái dùng `id` thì không, mục 10.2), 0,5–0,75 s/tam giác; `\GeoOptimize` 59 s |
| Xử lý lỗi, chẩn đoán | 3 | Lỗi dây chuyền, `0` im lặng, `.d` trùng tên (mục 8.2 #5–6) |
| Độ tin cậy kiểm chứng logic | 3,5 | Ngưỡng tuyệt đối làm sai dữ liệu nhỏ (mục 8.2 #1–4, 11.2 #17–18) |
| Định dạng đại số | 4,5 | Nhận dạng `c·√n` được; **0/6** dạng `a + b√n` (mục 14.2 #29) |
| Khả năng bảo trì | 5 | 1 tệp 18,9k dòng, nhiều `.bak`, phiên bản không nhất quán; nhưng lỗi tập trung ở ít hàm lõi: vá một dòng đã được kiểm chứng không hồi quy trên 8 tài liệu (mục 18) |
| Tài liệu và ví dụ | 6,5 | Ví dụ biên dịch được; nhưng 83/103 tên lệnh vắng trong sổ tay (mục 11.2 #19) gồm `\GeoOptimize`, `\GeoLocusPlot`, `\GeoScope*`, `\GeoClearWorkspace`, `\GeoAssert*`, quy ước Apollonius chưa nêu, `\GeoNum` đặt tên gây hiểu lầm |
| **Tổng quan (cho backend)** | **≈6,1** (vòng 13: giữ 6,1 — bằng chứng không-hồi-quy nâng lên 47 tài liệu, thêm lỗi `undefined-point`; vòng 12: giữ 6,1 — khả năng sửa được xác nhận; vòng 11: giữ 6,1 — xác định nguyên nhân gốc, thêm điểm mạnh tương thích; vòng 10: 6,1 — `ppc` hỏng hoàn toàn; vòng 9: giữ 6,2 — tương thích tốt, thêm lỗi suy biến song song; vòng 8: giữ 6,2 — 3D đúng, surd được định lượng; vòng 7: giữ 6,2 — 20 đại lượng đúng; vòng 6: 6,2 — 13 định lý đúng, nhưng xác định rõ nguyên nhân gốc chung của các lỗi im lặng; vòng 1: 6,3; vòng 2: 6,0; vòng 3: 6,0; vòng 4: 6,1; vòng 5: 6,0 — thêm lỗi im lặng Monge/`through` và khoảng trống tài liệu, bù bằng việc gỡ giới hạn `_`) | Rất mạnh về độ chính xác và độ phủ, yếu về quy mô và độ tin cậy vận hành |

---

## 7. Khuyến Nghị Ưu Tiên

1. **Giảm dấu vết bộ nhớ chuỗi:** tạo đối tượng con theo yêu cầu (lazy), gộp thuộc tính của mỗi đối tượng vào cấu trúc chung; đặt mục tiêu ≥1.000 tam giác trong `pool_size` mặc định. Đây là thay đổi có tác động lớn nhất.
2. **Chẩn đoán lỗi:** kiểm tra đầu vào (`pos` đủ số chiều, `id` tồn tại) trước khi tính; `\GeoVal` đối tượng không tồn tại nên phát `warning`/`error` thay vì `0`; cảnh báo khi khai báo trùng `id`.
3. **Ngưỡng tương đối:** thay `1e-12`, `1e-8` cố định bằng ngưỡng tương đối theo quy mô dữ liệu; công bố rõ trong tài liệu rằng `\GeoAssert`/`\GeoIf` là kiểm tra số học.
4. **Tách module và kiểm thử tự động:** `l3build` với tập giá trị chuẩn (lấy từ các ví dụ đã có), loại bỏ các tệp `.bak` khỏi cây làm việc, đồng bộ số phiên bản.
5. **Nâng cấp surd:** mở rộng bộ nhận dạng sang dạng `(a + b√n)/c`, kiểm tra ngược bằng bình phương để loại khớp giả.
6. **Sửa `type=monge` + `through=`, và bổ sung kiểm tra đầu vào suy biến cho `\GeoIf*`/`\GeoAssert*`** (đầu vào ≥1e10 hoặc điểm trùng nhau không nên được coi là "thẳng hàng"). Cập nhật sổ tay cho 83 lệnh còn thiếu; có thể sinh bảng tham chiếu tự động từ mã nguồn.
6a. **Sửa gốc rễ họ lỗi im lặng (ưu tiên cao nhất):** thuộc tính thiếu không đọc thành 0 mà phát lỗi/cảnh báo; kiểm tra kiểu đối tượng ở đầu mỗi bộ giải; giao điểm suy biến trả giá trị "không xác định" thay vì (0,0) (mục 12.3).
6b. **Sửa lỗi im lặng cụ thể:** đổi bí danh `.d`→đường kính thành `.diameter` hoặc chỉ áp dụng cho đường tròn/cầu; đổi tên hoặc viết lại `\GeoNum` thành bộ tính biểu thức thật (`p_eval:n` bao `\GeoVal`); thống nhất cú pháp `\GeoMidpoint`/`\GeoDistance` với phần còn lại.
7. **Làm cho dọn dẹp có thật:** `\GeoClearWorkspace`/`\GeoScopeEnd` phải xóa (`\cs_undefine:c`) các biến `\g_fastgeo_obj_<id>_*_fp`; bổ sung hai lệnh này vào sổ tay; tách `\GeoOptimize` khỏi việc dựng đối tượng đầy đủ (đánh giá công thức rút gọn thay vì chạy lại `\GeoTriangle`); ghi rõ quy ước tỉ số của `apollonius-circle`.
8. **(Hạ ưu tiên, xem mục 11.3)** Cho phép định danh có `_`** bằng bước chuẩn hóa tên (sanitizer) như đề xuất trong `limitations_evaluation_v2.0.md`.

---

## 8. Kết Quả Thử Nghiệm Bổ Sung (Vòng 2)

Vòng 2 kiểm tra các phần vòng 1 chưa chạm tới. Mỗi tệp thử đều biên dịch được trên `pdflatex`.

### 8.1. Những gì đúng (bổ sung điểm mạnh)

| Thử nghiệm | Kết quả | Đối chiếu |
|---|---|---|
| Elip tâm O, a=5, b=3 | c=4, e=0,8, diện tích 47,12388980384688, chu vi 25,52699886278877 | Đúng: 15π = 47,1238898038469; chu vi Ramanujan ≈ chu vi thật 25,5270 |
| Hyperbol a=3, b=4 | c=5, e=1,666666666666667 | Đúng |
| Nghịch đảo P(3,4) qua đường tròn tâm O, r=2 | (0,48; 0,64) | Đúng: P' = 4·P/25 |
| Mặt phẳng qua (3,0,0),(0,3,0),(0,0,3) | phương trình `x+y+z-3 = 0`, `distO` = 1,732050807568878 | Đúng (=√3) |
| **Định lý Feuerbach** trên tam giác lệch | \|NI\| = 0,09857264734204281; R/2 − r = 0,098572647342045 | Khớp ~3·10⁻¹⁵; Python double cho 0,0985726473420443 |
| Hệ thức Euler | sai số 1·10⁻¹⁵ | Đúng |

Kết luận: các thuật toán lõi (tam giác, cônic, nghịch đảo, mặt phẳng) cho kết quả đúng ở độ chính xác double trên các ca nhập hợp lệ cỡ đơn vị.

### 8.2. Lỗi/giới hạn mới xác nhận bằng thực nghiệm

| # | Phát hiện | Bằng chứng | Mức độ |
|---|---|---|---|
| 1 | **Ngưỡng tuyệt đối làm hỏng dữ liệu nhỏ.** Tam giác 3-4-5 thu nhỏ 10⁻⁷ lần (A(0,0), B(4e-7,0), C(0,3e-7)) bị báo `vertices are collinear`, R=0 (đúng 2,5e-7); r đúng 1e-7. | `fastgeo.sty` dòng ~244: `( (#6) > 1e-12 ) ? ... : 0` cho R, kết hợp ngưỡng lúc kiểm tra thẳng hàng. | Cao |
| 2 | `\GeoIfCollinear` cho ba điểm (0,0), (1e-7,0), (0,1e-7) → trả "thẳng hàng" (sai). | Phép thử `a.tex` | Cao |
| 3 | `\GeoIfCollinear` cho (0,0), (1e9,1e9), (2e9,2e9+1) → trả "thẳng hàng" (lệch tương đối 5·10⁻¹⁰; với ngưỡng tương đối thì chấp nhận được, nhưng gói không công bố quy ước). | Phép thử `a.tex` | Trung bình |
| 4 | `\GeoIfConcyclic` với 4 điểm trên đường tròn bán kính 10⁻⁶ → trả "không đồng viên" (âm tính giả). Ngược lại ba điểm + một điểm trong đường tròn cho kết quả đúng "không". | Phép thử `a.tex` | Cao |
| 5 | **`\GeoVal{<plane>.d}` trả `0` thay vì hệ số d.** Bộ truy xuất gán cứng `.d` thành đường kính `2·r` (`fastgeo.sty` ~dòng 320–327), trong khi mặt phẳng lưu `d` là hệ số tự do. Mặt phẳng `x+y+z-3=0` lưu đúng `d=-3` (`\GeoPrint[format=raw]{Pl}[d]` ra `-3`) nhưng `\GeoVal{Pl.d}` ra `0`. Cùng nguyên nhân cho `\GeoPlane{coeffs={2,-1,2,6}}` → `.d` đọc `0`. | Phép thử `b/c/d.tex` | Cao (sai thầm lặng, trùng tên thuộc tính) |
| 6 | **`on-error=error` không có tác dụng với `\GeoVal`.** Đối tượng không tồn tại vẫn ra `0` vì `\GeoVal` khả triển nên không thể phát thông điệp. | `\GeoSetup{on-error=error}` rồi `\GeoVal{Nope.x}` → `0`, không lỗi | Trung bình |
| 7 | **`\GeoNum` đặt tên gây hiểu lầm.** Dòng chú thích mô tả là "Expandable PGF Math Bridge", nhưng chỉ nhận `id.attr`; biểu thức như `1+2` hay `\GeoVal{..}-\GeoVal{..}` cho `0`. | Phép thử `f.tex`, `g.tex` | Trung bình (thiếu tài liệu/đặt tên) |
| 8 | **Lệnh `\GeoMidpoint{id=N,points={..}}` và `\GeoDistance{id=..,from=..,to=..}` kiểu key-value không dùng được** như cú pháp tôi thử (`Misplaced '='` / `needs an 'id' key`); dạng đúng là `\GeoPoint{type=midpoint, of={..}}` và `\GeoDistance{A,B}` (dạng danh sách). API thiếu nhất quán giữa các lệnh. | Phép thử `e.tex` | Thấp–trung bình |

### 8.3. Đánh giá lại khía cạnh "đáng tin"

- **Đáng tin:** kết quả số trên dữ liệu cỡ đơn vị đến cỡ 10⁶ (mục 2.1, 9.1).
- **Không đáng tin nếu không kiểm soát tỉ lệ:** dữ liệu rất nhỏ (≤10⁻⁶) cho kết luận logic sai (1–4). Cách giảm thiểu cho người dùng: chuẩn hóa tọa độ về cỡ đơn vị trước khi đưa vào gói (nhân hệ số tỉ lệ, rồi nhân ngược kết quả).
- **Lỗi dạng im lặng** (5, 6, 7, và `0` ở mục 2.4) là loại nguy hiểm nhất với tài liệu in vì biên dịch vẫn "thành công".

## 9. Kết Quả Thử Nghiệm Bổ Sung (Vòng 3)

Vòng 3 kiểm tra các phần còn lại: Apollonius/Soddy, cung và hình quạt, sinh ngẫu nhiên có hạt giống, tối ưu tham số, kiểm tra khẳng định, quản lý phạm vi, và biên dịch lại các ví dụ đi kèm. Tất cả chạy trên `pdflatex`, TeX Live 2025.

### 9.1. Những gì đúng (bổ sung điểm mạnh)

| Thử nghiệm | Kết quả | Đối chiếu |
|---|---|---|
| Ba đường tròn tiếp xúc ngoài (bán kính 2, 1, 1), `circle-tangent-ccc` `contact=inner` | r = 0,1876726427121086 | Công thức Descartes: 1/(2,5 + 2√2) = 0,18767264 ✓ |
| Cùng bộ ba, `contact=outer` | r = 3,0448 (đường tròn bao ngoài) | Descartes: 1/\|2,5 − 2√2\| = 3,0448 ✓ |
| Cung 0°–90° trên đường tròn r=2 | độ dài 3,141592653589793; dây 2,82842712474619 | π và 2√2 ✓ |
| Hình quạt 0°–60° | diện tích 2,0944 | ½r²θ = 2π/3 ✓ |
| `\GeoSetSeed{42}` + hai điểm `random-on-circle` | Biên dịch hai lần cho hai điểm giống hệt nhau | Tái lập được ✓ |
| `\GeoOptimize` (cực đại diện tích tam giác nội tiếp nửa đường tròn) | t = 1,570796346 (đúng π/2 = 1,570796327), diện tích 4 | Sai số tham số 2·10⁻⁸ ✓ |
| `\GeoAssertCollinear` với lệch 10⁻⁷ | `tol` mặc định → PASS; `tol=1e-9` → FAIL; `print=true` in kết quả ra trang | Cho phép chọn dung sai thủ công ✓ |
| Biên dịch ví dụ đi kèm | VMO 2015 (1,2 s, 0 lỗi), VMO 2024 (2,5 s, 6 trang), Brocard (1,9 s, 5 trang), Feuerbach (10 s, 0 lỗi) | Ví dụ biên dịch được ✓ |

Kết luận: các bộ giải Apollonius/Soddy, hình học cung–quạt, sinh ngẫu nhiên và tối ưu một biến cho kết quả đúng. Việc `\GeoAssert*` cho phép đặt `tol` là một điểm thiết kế tốt, khắc phục một phần hạn chế ngưỡng cố định của `\GeoIf*` (mục 8.2).

### 9.2. Lỗi và giới hạn mới

| # | Phát hiện | Bằng chứng | Mức độ |
|---|---|---|---|
| 9 | **`\GeoScopeBegin/\GeoScopeEnd` không giải phóng giá trị hay bộ nhớ.** Sau `\GeoScopeBegin \GeoPoint{id=Loc,pos={9,9}} \GeoScopeEnd`, `\GeoVal{Loc.x}` vẫn bằng `9`. Mã (`fastgeo.sty` ~dòng 1877–1900) chỉ xóa cờ "đã thấy" và bộ nhớ đệm chuỗi `l3prop`, **không** xóa các thanh ghi `\g_fastgeo_obj_<id>_<attr>_fp`. | `c.tex` | Cao (đối tượng \"rò rỉ\" ra ngoài phạm vi; không tránh được cạn `pool size`, mục 2.3) |
| 10 | **`\GeoClearWorkspace` cũng không xóa giá trị số.** Sau khi gọi, `\GeoVal{P.x}` vẫn bằng `1`. Hàm (`~dòng 1832`) chỉ xóa cờ, đệm chuỗi và danh sách `\g_fastgeo_objects_seq`. Hai lệnh này không có trong sổ tay (`grep` không thấy trong `fastgeo-manual.tex`). | `c.tex` | Cao (tên lệnh hứa hẹn \"dọn dẹp\" nhưng không làm; giải pháp đúng cho mục 4.1 vẫn chưa có) |
| 11 | **`\GeoOptimize` rất chậm và không có trong sổ tay.** 30 bước quét + tinh chỉnh vàng ≈ 70 lần chạy lại thân lệnh (mỗi lần dựng một `\GeoTriangle`) mất **59 giây**; tức mỗi lần đánh giá ≈ 0,85 s, đúng với chi phí `\GeoTriangle` đã đo ở mục 2.3. Mỗi lần lặp tạo lại đối tượng, nên chạy nhiều lần cũng ăn vào `string pool` (log: 340 nghìn ký tự cho riêng thử nghiệm này). Thân lệnh còn chạm điểm biên suy biến (t=0), gây cảnh báo \"vertices are collinear\" vô hại. | `b.tex` | Trung bình |
| 12 | **Quy ước tỉ số Apollonius không được tài liệu hóa.** `\GeoSolve{type=apollonius-circle,points={A,B},ratio=2}` với A=(0,0), B=(6,0) trả tâm (−2, 0), r=4; đó là quỹ tích PB/PA = 2. Nhiều tài liệu dùng PA/PB = k (cho tâm (8,0)). Cả hai đều đúng về mặt toán, nhưng sổ tay chỉ liệt kê khóa, không nêu quy ước. | `a.tex`; đối chiếu `fastgeo-manual.tex` ~dòng 2693, 2710 | Thấp–trung bình |
| 13 | **Ví dụ Feuerbach đi kèm phát 6 cảnh báo** `\GeoExportTikZ: object 'T_med_A' is not defined; its values read as 0` (cũng cho `T_med_B/C`, `T_ort_A...`). Tôi chưa kiểm tra xem điểm bị đọc thành `(0,0)` có ảnh hưởng đến hình in hay không. Hai ví dụ (VMO 2015, Feuerbach) còn nạp `../../fastgeo.sty` nên chỉ biên dịch được ở đúng vị trí trong cây thư mục. | `o_feuerbach_theorem.txt` | Thấp–trung bình |

### 9.3. Hiệu chỉnh nhận định trước

- Ở mục 2.4 và 8.2 (#6) tôi nêu rằng đối tượng không tồn tại \"im lặng trả `0`\". Chính xác hơn: `\GeoVal` (khả triển) im lặng, còn `\GeoExportTikZ` **có** phát cảnh báo `object ... is not defined; its values read as 0` (mục 9.2 #13). Cơ chế cảnh báo có tồn tại nhưng chỉ áp dụng cho một số lệnh.
- Mục 2.3 (cạn bộ nhớ) và mục 9.2 #9–10 liên quan nhau: vì không có lệnh nào giải phóng thanh ghi số, không có cách hợp lệ nào để tránh trần ~160 tam giác ngoài việc chia tài liệu hoặc tăng `pool_size`. Tôi suy luận điều này từ mã và thử nghiệm; chưa chạy thử một kịch bản \"xóa rồi dựng lại 200 tam giác\" để xác nhận trực tiếp.

## 10. Kết Quả Thử Nghiệm Bổ Sung (Vòng 4)

Vòng 4 kiểm tra các định lý Olympic, `\GeoLocusPlot`, xuất TikZ 3D, và một kịch bản mà vòng 3 để ngỏ: tái sử dụng `id` để tránh cạn bộ nhớ chuỗi. Tất cả trên `pdflatex`, TeX Live 2025.

### 10.1. Những gì đúng

| Thử nghiệm | Kết quả | Đối chiếu |
|---|---|---|
| Điểm Schiffler của tam giác A(0,4), B(−3,0), C(5,0) | S = (0,7385; 1,0729); `\GeoIfCollinear{O,H,S}` → "thẳng hàng" | Tính chất đã biết: điểm Schiffler nằm trên đường thẳng Euler ✓ |
| Đường Steiner của P trên đường tròn ngoại tiếp | Khoảng cách từ trực tâm H đến đường = **0** | Tính chất đã biết: đường Steiner đi qua H ✓ |
| Đường Simson của cùng P | Khoảng cách từ trung điểm HP đến đường = 5,5·10⁻¹⁴ | Tính chất đã biết: đường Simson đi qua trung điểm HP ✓ (sai số lớn hơn 1e-15, nhưng vẫn cỡ 10⁻¹⁴) |
| `\GeoLocusPlot` (elip tham số, 40 bước) trong `tikzpicture` | Biên dịch không lỗi, không cảnh báo | Chưa so hình in |
| `\GeoExportTikZ[projection=cabinet, angle=45, foreshorten=0.5]` | S(0,0,3) → (0; 85,36pt); B(4,0,0) → (−40,24pt; −40,24pt); C(0,3,0) → (85,36pt; 0) | Nhất quán với phép chiếu cabinet nếu trục x là trục \"chiều sâu\" (hướng về phía người xem), y nằm ngang, z thẳng đứng. Số liệu khớp 4·0,5·cos45°·28,45pt/cm = 40,24pt ✓ |
| `\GeoDistance{A3,P3}` trong 3D (A3=(0,0,0), P3=(1,2,2)) | 3 | ✓ |
| `\GeoSphere` + `random-on` | Biên dịch không lỗi | Chưa kiểm tra điểm có thật sự nằm trên mặt cầu |

### 10.2. Kịch bản "dựng lại với cùng `id`" (làm rõ mục 2.3)

| Thử nghiệm | Kết quả |
|---|---|
| 250 lần `\GeoPoint` ×3 + `\GeoTriangle` (circumcenter, orthocenter, incenter), **luôn dùng cùng các `id`** (`a, b, c, t, o, h, i`) | **Biên dịch thành công**, 1 trang. Log: 4.340 chuỗi, **102.002 ký tự trong string pool** (so với 1,34 triệu ký tự cho 40 tam giác với `id` khác nhau ở mục 2.3). Tâm ngoại tiếp cuối `o.x = −0,4940357852882704`; giá trị chính xác (Python) `−0,49403578528827036` ✓ |
| Thời gian | 4 phút 27 giây (≈1,07 s/tam giác). Con số này bị nhiễu vì tôi chạy đồng thời hai tiến trình khác trên cùng máy; không dùng so sánh trực tiếp với 0,5–0,75 s ở mục 2.3. |

**Kết luận:** Trần ~160 tam giác ở mục 2.3 là do **số `id` khác nhau** (mỗi tên mới tạo hàng chục tên biến mới trong string pool), không phải do số lần gọi lệnh. Nếu tài liệu **tái sử dụng `id`** (ví dụ vòng lặp sinh bài tập), gói chạy được hàng trăm tam giác với bộ nhớ chuỗi phẳng, chỉ tốn thời gian. Điều này làm nhẹ bớt hậu quả của mục 9.2 #9–10 (`\GeoScopeEnd`/`\GeoClearWorkspace` không giải phóng): bộ nhớ không thu hồi được, nhưng ghi đè được. Cách làm này **không được nêu trong sổ tay** (theo kết quả `grep` ở vòng 3, sổ tay không nhắc tới các lệnh dọn dẹp).

### 10.3. Điểm yếu mới

| # | Phát hiện | Bằng chứng | Mức độ |
|---|---|---|---|
| 14 | **Giá trị âm cạnh toán tử `^` dễ sinh lỗi khó hiểu.** `\GeoVal` trả chuỗi như `-0.0478`; viết `\GeoVal{Ste.a}^2` trong `\fp_eval:n` thành `-0.0478^2` = −(0,0478²), cho căn của số âm (`Invalid operation sqrt(-0.006...)`, rồi `nan`). Cần viết `(\GeoVal{x})^2`. Đây là hành vi chuẩn của `l3fp`, nhưng `\GeoVal` có thể giảm bẫy này bằng cách trả giá trị đã bọc ngoặc khi âm. Tôi đã mắc đúng bẫy này khi thử nghiệm. | `m.tex` lần chạy đầu | Thấp–trung bình (công thái học) |
| 15 | **Độ chính xác không đều giữa các lệnh.** Euler/Feuerbach ≈1e-15; Simson ≈5,5e-14 trên dữ liệu cỡ đơn vị. Vẫn tốt, nhưng cho thấy sai số tích lũy theo số phép toán của từng thuật toán; không có tài liệu về sai số kỳ vọng của từng lệnh. | `m.tex` | Thấp |
| 16 | **Quy ước phép chiếu 3D dễ gây nhầm.** Trục x được vẽ theo hướng chiều sâu (lên-xuống chéo), y nằm ngang, z đứng — khác với thói quen chiếu x ngang. Tôi chưa kiểm tra xem sổ tay có nêu rõ không. | `d3.tex` | Thấp |

## 11. Kết Quả Thử Nghiệm Bổ Sung (Vòng 5)

Vòng 5 kiểm tra Pascal và Monge, tên đối tượng có dấu gạch dưới, tính nhất quán giữa ba engine, và mức độ phủ của sổ tay so với mã nguồn.

### 11.1. Những gì đúng

| Thử nghiệm | Kết quả | Đối chiếu |
|---|---|---|
| Định lý Pascal: lục giác 6 điểm trên đường tròn đơn vị (góc 10°, 70°, 130°, 200°, 250°, 330°), `\GeoLine{type=pascal, through={P1..P6}, intersections={X,Y,Z}}` | `\GeoIfCollinear{X,Y,Z}` → thẳng hàng | Định lý Pascal ✓. X = (13,71; −14,99) |
| Định lý Monge: ba đường tròn tâm (0,0) r=1; (5,0) r=2; (2,4) r=3, dùng `circles={K1,K2,K3}` hoặc `in={K1,K2,K3}` | Ba tâm vị tự ngoài: (−5, 0), (11, −8), (−1, −2); `\GeoIfCollinear` → thẳng hàng | Tính tay bằng công thức (r₂O₁ − r₁O₂)/(r₂ − r₁): (−5,0), (11,−8), (−1,−2) ✓ |
| Tên đối tượng có dấu gạch dưới (`A_1`, `B_1`), trung điểm của chúng | `\GeoVal{A_1.x}` = 1, `\GeoVal{B_1.x}` = 5, trung điểm x = 3 | **Đính chính mục 4.6:** hạn chế "tránh `_` trong định danh" của các đánh giá trước **không tái hiện được** trong bản hiện tại. (Hai lỗi `Missing $ inserted` trong tệp thử là do tôi gõ `A_1.x` ở chế độ văn bản, không phải lỗi của gói.) |
| Cùng một tệp thử (Pascal, Monge, gạch dưới) trên `pdflatex`, `lualatex`, `xelatex` | Kết quả chữ số giống hệt nhau | Độc lập engine ✓ |

### 11.2. Điểm yếu mới

| # | Phát hiện | Bằng chứng | Mức độ |
|---|---|---|---|
| 17 | **`\GeoLine{type=monge, through={K1,K2,K3}}` trả kết quả rác thầm lặng.** Ba điểm tâm vị tự đều bằng `1000000000000, 1000000000000` (1e12), trong khi cùng dữ liệu với `circles=` hoặc `in=` cho đúng. Mã chấp nhận `through` như một bí danh (thấy trong `\__fastgeo_solve_monge_line:`, ~dòng 10600), nhưng không ra kết quả đúng. Nguyên nhân có khả năng: đoạn khởi tạo `circles` từ `in`/`through` dùng `\clist_if_empty:NT` với **ba** đối số (hàm `NT` chỉ nhận hai), nên nhánh "else" chạy vô điều kiện; đây là suy đoán từ đọc mã, tôi chưa vá để xác nhận. | `q.tex` | Cao (kết quả sai, không cảnh báo) |
| 18 | **`\GeoIfCollinear` trả "thẳng hàng" cho các điểm rác 1e12.** Ba điểm (1e12, 1e12) trùng nhau nên "thẳng hàng" theo nghĩa suy biến. Kết hợp với #17, một lệnh kiểm chứng lại **xác nhận** một kết quả sai (dương tính giả). Đây cùng loại với mục 8.2 #2–4: kiểm tra thẳng hàng không phân biệt "thẳng hàng thật" và "đầu vào suy biến". | `p.tex` (khi `through=`) | Cao |
| 19 | **Sổ tay phủ rất thiếu so với API công khai.** Trong 103 tên lệnh `\Geo...` được định nghĩa trong `fastgeo.sty`, **83 tên không xuất hiện** (tìm chuỗi con) trong `fastgeo-manual.tex`, gồm cả các chức năng thực sự (không chỉ vỏ bọc): `\GeoAssert*`, `\GeoIf*`, `\GeoDistance`, `\GeoOptimize`, `\GeoLocusPlot`, `\GeoSweep`, `\GeoScopeBegin/End`, `\GeoClearWorkspace`, `\GeoPolygonArea`, `\GeoTangentLength`, `\GeoBitangents`, `\GeoToBarycentric`... Một số là vỏ bọc mỏng của `\GeoLine/\GeoPoint{type=...}` (ví dụ `\GeoSimsonLine`, `\GeoPascalLine`, `\GeoMongeLine`) mà cú pháp `type=` có thể đã được ghi; nhưng `grep` cho `monge` trong sổ tay không ra kết quả nào, tức kiểu `monge` cũng chưa có. | Đếm bằng `grep -F` trên hai tệp | Trung bình–cao (người dùng không có cách biết các tính năng này) |

### 11.3. Hiệu chỉnh nhận định

- Mục 4.6 (hạn chế định danh `_`) và khuyến nghị 8 ở mục 7 (bộ lọc `_`) được hạ ưu tiên: dấu gạch dưới hiện hoạt động trong các thử nghiệm của tôi. Giới hạn có thể vẫn tồn tại ở những cách dùng khác (ví dụ định danh chứa nhiều dấu gạch dưới hoặc nằm trong `keyval` phức tạp); tôi chưa thử.
- Thử nghiệm Pascal và Monge xác nhận thuật toán đúng khi dùng đúng khóa, củng cố nhận định ở mục 3.3 rằng độ phủ định lý là điểm mạnh thật.

## 12. Kết Quả Thử Nghiệm Bổ Sung (Vòng 6)

Vòng 6 kiểm tra các định lý còn lại của danh sách chưa thử (Miquel, Desargues, Newton–Gauss, Droz-Farny) bằng cách đối chiếu với **dựng hình độc lập** trong chính gói, cùng hình in của `\GeoLocusPlot`. Tất cả trên `pdflatex`, TeX Live 2025.

### 12.1. Những gì đúng

| Thử nghiệm | Kết quả | Đối chiếu |
|---|---|---|
| **Miquel**: 4 đường thẳng tổng quát, `\GeoPoint{type=miquel, of={L1,L2,L3,L4}}` | M = (1,758; 2,164). `\GeoIfConcyclic` với đỉnh của cả 4 tam giác tạo bởi các bộ ba đường thẳng → **cả 4 đều đồng viên** | Định lý Miquel ✓ |
| **Desargues**: hai tam giác phối cảnh từ O (hệ số vị tự khác nhau 2, 3, 0,5), `type=desargues-axis, through={T1,T2}` | Đường (−0,467; −1,867; 3,733); khoảng cách từ 3 giao điểm AB∩A'B', BC∩B'C', CA∩C'A' tới đường = **0** | Định lý Desargues ✓ |
| **Newton–Gauss**: tứ giác ABCD không có cạnh song song, `type=newton, through={A,B,C,D}` | Đường nối trung điểm hai đường chéo; khoảng cách từ trung điểm EF (E=AB∩CD, F=AD∩BC) tới đường = **0** | Định lý Newton–Gauss ✓ |
| **Droz-Farny**: tam giác (0,4), (−3,0), (5,0), `type=droz-farny, in=Tr` (góc mặc định 30°) | Dựng độc lập: hai đường vuông góc qua H (30° và 120°), cắt ba cạnh, lấy trung điểm ba đoạn chắn; ba trung điểm thẳng hàng và khoảng cách tới đường của gói = **0** (đến 10⁻¹²) | Định lý Droz-Farny ✓. Đường kết quả **không** đi qua H (đúng với định nghĩa đường Droz-Farny là quỹ tích trung điểm, không phải đường qua H) |
| `\GeoLocusPlot` trên elip tham số (60 bước) | Hình in trùng khít với đường elip vẽ bằng TikZ (`ellipse (3 and 2)`) | Hình đúng ✓ (đã kiểm bằng ảnh 80 dpi) |

Cộng với vòng 4 và 5, danh sách định lý đã kiểm chứng bằng tính chất độc lập là: Euler, Feuerbach, Simson, Steiner, Schiffler, Pascal, Monge, Miquel, Desargues, Newton–Gauss, Droz-Farny, Descartes (Soddy), Apollonius. **Tất cả cho kết quả đúng khi dùng đúng cú pháp**, củng cố nhận định rằng phần lõi thuật toán đáng tin ở tỉ lệ thông thường.

### 12.2. Điểm yếu mới

| # | Phát hiện | Bằng chứng | Mức độ |
|---|---|---|---|
| 20 | **Truyền nhầm loại đối tượng cho `type=newton` cho ra kết quả rác thầm lặng.** `through={lAB,lBC,lCD,lAD}` (4 *đường thẳng* thay vì 4 *điểm*) cho đường `a=-0, b=1, c=0` (trục hoành `y=0`), không cảnh báo. Hàm chỉ đọc `{x}`, `{y}` của các đối tượng; với đường thẳng các thuộc tính này không tồn tại nên đọc thành 0. | `b.tex` | Cao (cùng họ với mục 11.2 #17) |
| 21 | **Giao điểm suy biến: cảnh báo nhưng vẫn trả điểm (0,0) và tiếp tục.** Với tứ giác hình bình hành, `type=intersection` của hai cạnh song song báo `singular system (parallel or coincident objects); result set to 0` rồi lưu điểm E=(0,0). Các lệnh sau dùng điểm này như thật (ví dụ `\GeoPoint{type=midpoint}` của E,F, rồi `type=newton`) và cho đường sai (khoảng cách −1,89 so với đúng 0). Gói không có giá trị "không xác định" (như `nan` hay cờ `undefined`) để chặn lan truyền. | `b.tex` | Trung bình–cao (thiết kế) |
| 22 | **Ba lệnh của cùng một họ có quy ước đầu vào khác nhau mà không ghi rõ:** `type=miquel` nhận 4 đường thẳng **hoặc** 4 điểm (tự nhận biết bằng cách thử đọc thuộc tính `a`), `type=newton` chỉ nhận 4 điểm (đọc `x,y`), `type=desargues-axis` nhận hai id tam giác dạng `T_A, T_B, T_C`. Không có kiểm tra kiểu đầu vào nên sai kiểu thì rác (mục #20). Các kiểu này cũng không có trong sổ tay (mục 11.2 #19). | Đọc mã `fastgeo.sty` (`\__fastgeo_solve_miquel_point:`, `_newton_line:`, `_desargues_axis:`) | Trung bình |
| 23 | **`type=pappus` dùng chung bộ giải với `type=pascal`** (mã: `{pappus} { \__fastgeo_solve_pascal_line: }`). Về toán học đây là trường hợp suy biến của Pascal (cônic = hai đường thẳng), đúng nếu người dùng nhập đúng thứ tự lục giác A₁B₂A₃B₁A₂B₃; nhưng tên `pappus` hứa hẹn một giao diện riêng (hai bộ ba điểm cộng tuyến) mà gói không cung cấp. Tôi chưa chạy thử Pappus. | Đọc mã (~dòng 7360) | Thấp (chưa kiểm chứng bằng chạy) |

### 12.3. Tổng kết xu hướng sau 6 vòng

- **Đúng:** 13 định lý/đối tượng đã kiểm chứng bằng tính chất độc lập, cùng độ chính xác số ~1e-15–1e-14 và độc lập engine.
- **Sai thầm lặng (các lỗi cùng một họ):** `\GeoVal{plane.d}` (#5), `\GeoNum` (#7), `type=monge`+`through` (#17), `type=newton` với đường thẳng (#20), giao điểm suy biến đặt về 0 (#21), `\GeoVal` đối tượng không tồn tại (2.4), `\GeoIf*` dương tính giả với đầu vào suy biến hoặc quá nhỏ (#2–4, #18). Mẫu số chung là **thiếu kiểm tra kiểu và giá trị "không xác định"**: thuộc tính không tồn tại luôn đọc thành 0.
- **Khuyến nghị gốc rễ:** đổi `\__fastgeo_fp_ref` cho thuộc tính thiếu từ "trả 0" sang "phát lỗi/cảnh báo có ngữ cảnh" (ít nhất trong chế độ `on-error=error`), và thêm kiểm tra kiểu đối tượng (điểm, đường, đường tròn, tam giác) ở đầu mỗi bộ giải. Đây là thay đổi duy nhất có thể loại bỏ cả một họ lỗi chứ không chỉ từng ca.

## 13. Kết Quả Thử Nghiệm Bổ Sung (Vòng 7)

Vòng 7 kiểm tra nhóm công cụ đo đạc và dựng phụ trợ: điểm liên hợp điều hòa, phương tích, độ dài tiếp tuyến, diện tích đa giác lõm, trục đẳng phương, tiếp tuyến chung, trọng tâm có trọng số và Pappus. Mỗi kết quả được đối chiếu với giá trị tính tay hoặc bằng Python. `pdflatex`, TeX Live 2025.

### 13.1. Những gì đúng

| Thử nghiệm | Kết quả | Đối chiếu |
|---|---|---|
| Liên hợp điều hòa của C(1,0) với A(0,0), B(4,0) (`type=harmonic`) | D = (−2, 0) | (A,B;C,D) = −1 ⇒ D = −2 ✓ |
| Phương tích P(5,1) đối với đường tròn tâm (1,−1), r=2 | 16 | \|PO\|² − r² = 20 − 4 ✓ |
| Độ dài tiếp tuyến từ P | 4 | √16 ✓ |
| Diện tích ngũ giác **lõm** (0,0), (4,0), (4,3), (2,1), (0,3) | 8 | Công thức dây giày (Python) = 8 ✓ |
| Trục đẳng phương của hai đường tròn (O₁=(0,0), r=3; O₂=(6,0), r=2) | 12x − 41 = 0 | x = (36 + 9 − 4)/12 = 3,4167 ✓ |
| `\GeoBitangents` cho hai đường tròn trên | 2 tiếp tuyến ngoài và 2 tiếp tuyến trong; khoảng cách có dấu từ hai tâm: ngoài (−3, −2), trong (−3, +2); tiếp tuyến trong `0,8333x + 0,5528y − 3 = 0` | Đúng: r₁=3, r₂=2; tiếp tuyến trong có dấu ngược nhau ✓ (kiểm tra bằng đại số và Python) |
| Trọng tâm có trọng số (1,2,3) trên tam giác (0,0), (6,0), (0,6), `type=barycenter` | (2, 3) | (0·1 + 6·2 + 0·3)/6 = 2; (0 + 0 + 18)/6 = 3 ✓. Trọng số âm (1, −2, 3) → (−6, 9) ✓ |
| Trọng tâm bằng nhau (1,1,1) qua `type=barycentric, barycentric={1,1,1}` | (2, 2) | ✓ |
| **Pappus** (qua bộ giải Pascal, lục giác A₁B₂A₃B₁A₂B₃) | X, Y, Z thẳng hàng; X = (2/3, 2/3) | A₁B₂ ∩ A₂B₁: y = x và y = 1 − x/2 ⇒ x = 2/3 ✓. **Làm rõ mục 12.2 #23:** `type=pappus` hoạt động đúng nếu nhập đúng thứ tự lục giác |

Cộng dồn: 20 định lý hoặc đại lượng đã kiểm chứng độc lập, tất cả đúng khi dùng đúng cú pháp.

### 13.2. Điểm yếu mới

| # | Phát hiện | Bằng chứng | Mức độ |
|---|---|---|---|
| 24 | **Hai kiểu `type` gần nghĩa nhau, khóa khác nhau, sai khóa cho `nan`.** Sổ tay ghi `type=barycenter, of={A,B,C}, weights={...}` (đúng). Còn `type=barycentric` dùng khóa `barycentric={...}` và `in=<tam giác>`. Nhập `type=barycentric, in=Tb, weights={1,2,3}` hoặc `of=Tb, weights=...` cho `nan, nan` cùng 3 lỗi `Invalid operation abs(())`, không có thông báo "thiếu khóa `barycentric`". Gói có hai bộ khóa trùng ý (`weights` và `barycentric`) cho hai kiểu gần nhau. | `a.tex`, `b.tex` | Trung bình (công thái học API) |
| 25 | **Xử lý suy biến không đồng nhất:** trọng số có tổng bằng 0 (1, −1, 0) → lỗi LaTeX cứng `Invalid operation (0)/(0)` (×2) và kết quả `-inf, nan`; trong khi ba điểm thẳng hàng ở `\GeoTriangle` chỉ cảnh báo mềm (mục 2.1). Gói có sẵn thông điệp `degenerate` nhưng không dùng cho trường hợp này. Mã `\GeoSolve{type=polygon-area}` thì có kiểm tra `< 3 đỉnh` và phát `degenerate`, tức là kiểm tra có chỗ có chỗ không. | `d.tex` | Trung bình |
| 26 | **Dạng đầu ra dùng trường khác nhau tùy lệnh:** `\GeoSolve{type=power, out=pw}` đọc bằng `\GeoVal{pw.value}`; `\GeoBitangents` ghi `a,b,c` của hai đường tên theo `external={e1,e2}`; `\GeoSolve{type=polygon-area,...,out=ar}` đọc `ar.value`. Người dùng phải nhớ tên khóa đầu ra (`out`, `point-out`, `line-out`, `circle-out`, `dist-out`, `external`, `intersections`...) cho từng lệnh. Đây là hệ quả của việc gói có 40+ khóa đầu ra khác nhau trong `\keys_define:nn { fastgeo / solve }`. | Đọc mã ~dòng 8817–8860; `a.tex` | Thấp–trung bình |

### 13.3. Hiệu chỉnh

- Trong lần chạy đầu tôi tưởng tiếp tuyến trong của `\GeoBitangents` sai dấu (đọc `c = 3` thay vì `−3` do văn bản PDF bị ngắt dòng làm mất dấu trừ). Chạy lại với khoảng cách có dấu tính trực tiếp cho kết quả **đúng**. Không có lỗi ở `\GeoBitangents`.
- Nhận định mục 12.2 #23 (Pappus dùng chung Pascal) được nâng từ "chưa kiểm chứng" thành "đúng, kèm điều kiện thứ tự đỉnh".

## 14. Kết Quả Thử Nghiệm Bổ Sung (Vòng 8)

Vòng 8 kiểm tra hình học không gian 3D (một khu vực mà đánh giá cũ `evaluation_01.md` từng nêu lỗi giao điểm hai đường thẳng 3D), các biến hình đồng dạng, tọa độ tam tuyến tính, `\GeoSweep`, và định lượng khả năng nhận dạng căn thức/phân số của `\GeoPrint`. `pdflatex`, TeX Live 2025.

### 14.1. Hình học 3D: tất cả đúng

| Thử nghiệm | Kết quả | Đối chiếu |
|---|---|---|
| Tọa độ cầu `spherical={2,30,45}` | (1,224744871391589; 0,7071067811865475; 1,414213562373095) | (2cos45°cos30°, 2cos45°sin30°, 2sin45°) ✓ |
| Tọa độ trụ `cylindrical={2,60,5}` | (1; 1,732050807568877; 5) | ✓ |
| Quay Rodrigues (1,0,0) quanh trục z 90° | (0, 1, 0) | ✓ |
| Quay (2,1,0) quanh trục song song z qua (1,1,0), 90° | (1, 2, 0) | ✓ |
| Hình chiếu của (3,3,3) lên mặt phẳng x+y+z=3 | (1, 1, 1) | ✓ |
| Đối xứng của (3,3,3) qua mặt phẳng đó | (−1, −1, −1) | ✓ |
| Giao hai đường thẳng 3D cắt nhau, qua (0,0,0)–(1,1,1) và (2,0,1)–(0,2,1) | (1, 1, 1) | ✓ |
| Giao đường thẳng và mặt phẳng | (1, 1, 1) | ✓ |
| Mặt cầu qua 4 điểm (1,0,0), (−1,0,0), (0,1,0), (0,0,1) | tâm (0,0,0), r = 1 | ✓ |
| Tâm đồng dạng xoắn (`spiral-center`) của AB→CD, tâm thật (1,1) | (1, 1) | ✓ |
| Phép đồng dạng xoắn (`type=spiral`, k=2, 90°) của A(2,1) quanh (1,1) | (1, 3) | ✓ |
| Tọa độ tam tuyến tính (1:1:1) trên tam giác 6-8-10 | (2, 2) = tâm nội tiếp | ✓ |
| `\GeoSweep{var=\sx, from=0, to=3, step=1}` | lặp 0, 1, 2, 3 | ✓ |

Về đánh giá cũ: lỗi "giao điểm hai đường thẳng 3D" mà `evaluation_01.md` nêu **không tái hiện** ở bản hiện tại cho trường hợp cắt nhau (kết quả đúng) và trường hợp chéo nhau (xem 14.2 #27).

### 14.2. Điểm yếu mới

| # | Phát hiện | Bằng chứng | Mức độ |
|---|---|---|---|
| 27 | **Giao điểm hai đường thẳng chéo nhau: cảnh báo nhưng vẫn lưu một điểm "giả".** Với L₁ qua (0,0,0)–(1,1,1) và L₄ qua (2,0,0)–(0,2,0), gói báo `3D lines are skew and do not intersect`, rồi lưu điểm (0,833; 0,833; 0,333), tức trung điểm của đoạn vuông góc chung (đã kiểm: chân đường vuông góc chung là (2/3,2/3,2/3) và (1,1,0)). Đây là một lựa chọn thiết kế hợp lý nhưng tên đối tượng `X14` vẫn như một giao điểm thật, nên dùng tiếp ở các lệnh sau sẽ cho kết quả không đúng ý. Cùng loại với mục 12.2 #21. | `a.tex` | Trung bình |
| 28 | **In ra `-0` (số không âm).** `\GeoVal` của tâm mặt cầu (0,0,0) in `-0`, tương tự `a=-0` ở mục 12.2 #20. Chỉ là hình thức, nhưng xuất hiện trong tài liệu in và dễ gây thắc mắc. | `a.tex`, `b.tex` | Thấp |
| 29 | **Hạn chế nhận dạng căn thức được định lượng (làm rõ mục 4.4).** Thử 20 giá trị bằng `\GeoPrint[format=surd]`. **Nhận dạng được:** dạng `c·√n` và `c·√n / d` (√2, 2√3, √2/2, √7/3, √10, 3√3/2, 5/√2, √6); phân số đơn giản (1/3, 22/7). **Không nhận dạng được, in thập phân (4–5 chữ số):** mọi dạng `a + b√n` và tổng hai căn: (1+√5)/2 (tỉ lệ vàng), 3−√2, (2−√2)/2, 3+2√2, 1−√3/2, √2+√3. Tức **0 trong 6** dạng "hữu tỉ ± căn". Đây là các dạng thường gặp nhất trong hình học (bán kính nội tiếp, tọa độ tâm nội tiếp, tỉ lệ vàng). | `s.tex` | Trung bình (đã nêu mục 4.4, nay có số liệu) |
| 30 | **`format=frac` trên số vô tỉ in ra phân số xấp xỉ lớn.** Ví dụ `2√3` → `18817/5432`, `(2−√2)/2` → `2378/8119`, `√2/2` → `5741/8119`. Đây là xấp xỉ liên phân số (sai số ~10⁻⁸); không sai, nhưng dễ bị đọc nhầm là "đúng bằng" nếu người dùng quên rằng số gốc vô tỉ. Với π, `format=frac` và `format=surd` đều lùi về thập phân 3,1416 (không nhận nhầm là hữu tỉ ✓). | `s.tex` | Thấp |

### 14.3. Tổng kết số liệu sau 8 vòng

- **Đã kiểm chứng đúng bằng đối chiếu độc lập:** ~35 định lý, đại lượng hoặc phép biến hình (mục 2.1, 8.1, 9.1, 10.1, 11.1, 12.1, 13.1, 14.1).
- **Lỗi/giới hạn đã xác định:** 30 mục đánh số (mục 8.2, 9.2, 10.3, 11.2, 12.2, 13.2, 14.2) cộng các điểm ở mục 2 và 4. Phần lớn là **lỗi im lặng** hoặc **công thái học API**, không phải sai thuật toán lõi.
- **Chưa kiểm tra:** Terquem, Haggé, `\GeoGlideReflection`, `\GeoToBarycentric`, `\GeoAutoLabel`/`\GeoAutoClip` (lớp vẽ), và hiệu năng trên `xelatex`/`lualatex` ở quy mô lớn.

## 15. Kết Quả Thử Nghiệm Bổ Sung (Vòng 9)

Vòng 9 kiểm tra khả năng tương thích với các gói/lớp tài liệu phổ biến (một tiêu chí quan trọng của một gói LaTeX), tính đều của bộ sinh điểm ngẫu nhiên, các liên hợp và điểm đặc biệt của tam giác, và bộ giải Apollonius `circle-tangent-ppl`. `pdflatex`, TeX Live 2025.

### 15.1. Tương thích gói và lớp tài liệu

| Môi trường thử | Kết quả |
|---|---|
| `article` với `babel[vietnamese]`, `fontenc[T5]`, `inputenc`, `amsmath`, `amssymb`, `hyperref`, `xcolor`, `tikz`, `pgfplots`, `listings`, `graphicx`, `booktabs`, `fancyvrb`, `geometry`, `siunitx`, nạp `fastgeo` **sau cùng**; dùng `\GeoVal` trong văn bản, trong tọa độ TikZ và trong biểu thức `\addplot` | 0 lỗi |
| `beamer` (có `\only<2>{\GeoVal{...}}` trong khung) | 0 lỗi, 2 trang |
| Nạp `fastgeo` **trước** `tikz`, `hyperref`, `babel`; có `\section` chứa tiếng Việt | 0 lỗi |

Không phát hiện xung đột. Điều này đáng kể vì gói là một tệp `expl3` lớn, tự định nghĩa nhiều lệnh `\Geo...` và móc `begindocument`. Hạn chế của thử nghiệm: chỉ thử trên `pdflatex`; không thử `memoir`, `revtex`, `standalone` + `varwidth`, `tcolorbox`, hay chế độ `\include/\input` chia tệp (nơi trạng thái toàn cục có thể gây bất ngờ).

### 15.2. Bộ sinh điểm ngẫu nhiên: đều theo diện tích

400 điểm `\GeoPoint{random-in=K}` (K đường tròn đơn vị, `\GeoSetSeed{2026}`):

| Đại lượng | Đo được | Kỳ vọng | Sai số chuẩn xấp xỉ |
|---|---|---|---|
| Trung bình r² | 0,486 | 0,5 | 0,014 (lệch ~1σ) |
| Tỉ lệ điểm trong đĩa bán kính ½ | 0,245 | 0,25 | 0,022 (lệch ~0,2σ) |

Phù hợp với phân bố đều theo **diện tích** (không dồn vào tâm như cách lấy r đều), đúng với tuyên bố "bảo toàn độ đo" trong `evaluation_01.md` (mục 2.5). Đây là kiểm tra thống kê thô trên một hạt giống; không thay thế bộ kiểm định tính ngẫu nhiên đầy đủ.

### 15.3. Liên hợp và điểm đặc biệt: đúng

Tam giác lệch A(1,2), B(9,1), C(4,8); đối chiếu bằng Python (hàng 1 đối chiếu với tâm ngoại tiếp O do chính gói tính, vì Python chưa tính O):

| Kiểm tra | Gói | Chuẩn | Sai lệch |
|---|---|---|---|
| Liên hợp đẳng giác của trực tâm H = tâm ngoại tiếp O | (5,26470588235294; 3,61764705882353) | O = (5,26470588235294; 3,61764705882353) | ~3·10⁻¹⁵ ✓ |
| Liên hợp đẳng giác của trọng tâm G = điểm đối trung K | (4,016304347826088; 3,875) | (4,016304347826087; 3,875) | ~10⁻¹⁵ ✓ |
| Liên hợp đẳng trọng của điểm Gergonne = điểm Nagel | (5,338200970331134; 3,43471335701013) | (5,338200970331137; 3,434713357010131) | ~4·10⁻¹⁵ ✓ |
| Hai điểm đẳng động X₁₅, X₁₆: OX₁₅·OX₁₆ = R² | 20,80449826989601 | 20,80449826989619 | ~10⁻¹⁴ tương đối ✓ |
| Bán kính đường tròn mix-tiếp xúc ρ_A = r / cos²(A/2) | 3,274297466284522 | 3,274297466284532 | ~3·10⁻¹⁵ ✓ |

Cộng dồn sau 9 vòng: khoảng 40 định lý/đại lượng đã kiểm chứng độc lập đều đúng ở mức ~10⁻¹⁴–10⁻¹⁵ khi dùng đúng cú pháp.

### 15.4. Điểm yếu mới

| # | Phát hiện | Bằng chứng | Mức độ |
|---|---|---|---|
| 31 | **`circle-tangent-ppl` thất bại khi đường thẳng song song với dây AB, dù nghiệm tồn tại.** Với A(0,0), B(4,0) và đường `y = 3` (song song với AB), gói báo `singular system (parallel or coincident objects); result set to 0` và trả đường tròn tâm (0,0), r = 0. Đáp án đúng: tâm (2; 5/6), r = 13/6 ≈ 2,167. Khi đường thẳng không song song với AB (đường qua (0,3) và (8,5)) thì cho **cả hai nghiệm đúng** (tâm (2; 1,1314), r = 2,2979 và tâm (2; −113,13), r = 113,15, khớp công thức giải tay). Nguyên nhân có khả năng: bộ giải dựa vào giao điểm của đường AB với đường đã cho (phương pháp phương tích), mà phương pháp này suy biến khi hai đường song song. Dựng song song AB ∥ L là trường hợp **rất thường gặp** (dây nằm ngang, tiếp tuyến nằm ngang). | `b.tex` | Cao (nghiệm hợp lệ bị bỏ sót, kèm kết quả rác (0,0) r=0) |
| 32 | **Bẫy ưu tiên toán tử `^` với giá trị âm xảy ra thật, hai lần trong chính các thử nghiệm của tôi** (mục 10.3 #14). Lần đầu khi tính khoảng cách đường Steiner; lần hai khi đo tính đều của điểm ngẫu nhiên (r² trung bình ra 0,038 thay vì 0,5 do `-0,3^2 = -0,09`). Hai lần đều cho kết quả tưởng như \"gói sai\" nếu không để ý. Tần suất mắc phải cho thấy đây không phải lỗi hiếm của người mới mà là bẫy mặc định của giao diện `\GeoVal`. | `r2.tex` (lần chạy đầu) | Trung bình (công thái học; xem khuyến nghị bọc ngoặc ở mục 10.3) |

### 15.5. Hiệu chỉnh

- Phép thử `circle-tangent-ppl` lần đầu của tôi (đường `y = 3` và dây `y = 0`) rơi đúng vào trường hợp suy biến #31; tôi chỉ nhận ra khi thêm trường hợp không song song làm đối chứng.
- Tổng hợp: gói có **họ lỗi "phương pháp suy biến khi hai đối tượng song song"** ở ít nhất ba chỗ: giao điểm hai cạnh song song (mục 12.2 #21), tâm đồng dạng khi bán kính bằng nhau (`1e12` ở mục 11.2 #17 là biểu hiện của cùng loại giá trị vô hạn), và `circle-tangent-ppl` (#31).

## 16. Kết Quả Thử Nghiệm Bổ Sung (Vòng 10)

Vòng 10 hoàn tất nhóm bộ giải Apollonius (`pll`, `llr`, `ppc`), giao mặt–mặt và mặt–cầu trong 3D, và mở rộng kiểm tra tương thích sang các lớp tài liệu khác. `pdflatex`, `xelatex`, `lualatex`, TeX Live 2025.

### 16.1. Những gì đúng

| Thử nghiệm | Kết quả | Đối chiếu |
|---|---|---|
| `circle-tangent-pll`: qua P(1,2), tiếp xúc hai trục tọa độ | Hai nghiệm: tâm (1,1) r=1 và tâm (5,5) r=5 | r² − 6r + 5 = 0 ⇒ r = 1 hoặc 5 ✓ |
| `circle-tangent-llr`: tiếp xúc hai trục, bán kính 2 | Bốn nghiệm (`solution` 1–4): (2,−2), (−2,−2), (2,2), (−2,2) | Đủ 4 tâm (±2, ±2) ✓ |
| `plane-plane-intersect`: mặt z=0 và x+y+z=3 | Hướng (−1, 1, 0); điểm gốc (0, 3, 0) | Giao tuyến x+y=3, z=0 ✓ (điểm (0,3,0) nằm trên cả hai mặt) |
| `plane-sphere-intersect`: mặt z=0, cầu tâm (0,0,1), R=2 | Tâm giao (0,0,0), bán kính 1,732050807568877 | √(4−1) = √3 ✓ |
| Lớp tài liệu: `memoir`, `book`, `report`, `scrartcl`, `amsart`, `standalone`, kèm `tcolorbox` và `\input` một tệp con | 0 lỗi mỗi môi trường; đối tượng định nghĩa trong tệp `\input` đọc được ở tệp chính | ✓ |
| `xelatex`/`lualatex` với `fontspec` + `unicode-math` | 0 lỗi | ✓ |

Mở rộng mục 15.1: tương thích tốt với hầu hết lớp tài liệu thường gặp. Vẫn chưa thử `revtex`, `llncs`, `elsarticle`, `\include` (có `\clearpage` và tệp `.aux` riêng), hay biên dịch nhiều lượt có `\GeoVal` trong `\label`/mục lục.

### 16.2. Lỗi mới

| # | Phát hiện | Bằng chứng | Mức độ |
|---|---|---|---|
| 33 | **`circle-tangent-ppc` (đi qua hai điểm, tiếp xúc một đường tròn) hỏng trong **mọi** cấu hình đã thử.** (a) A(−1,0), B(1,0), C₀ tâm (0,5) r=1 (cấu hình đối xứng): `singular system ... result set to 0`, cả hai nghiệm cho `nan`. (b) A(−1,0), B(2,0), C₀ tâm (3,5) r=1 (tổng quát, hai điểm ngoài C₀): lỗi cứng `Invalid operation ((-5.535743588970455, 4.42...` và kết quả `nan, nan, nan`. (c) A(−1,0), B(1,0), C₀ tâm (0,0) r=3 (hai điểm trong C₀): cũng `nan`. Nghiệm đúng ở (b) tính bằng Python: tâm (0,5; 2,2575), r=2,7104 và tâm (0,5; 3,575), r=3,8769. Dạng `\GeoCircle{type=ppc, ...}` (dạng chính của sổ tay, mục 1245) và dạng `\GeoSolve{type=circle-tangent-ppc}` cho cùng kết quả hỏng. Thông điệp lỗi chứa một **cặp số `(x, y)`** bị đưa vào `\fp_eval:n` như một biểu thức, cho thấy một công thức tọa độ bị viết nhầm thành cặp. Không có ví dụ hay tệp thử nào trong kho dùng `ppc`, nên lỗi không bị phát hiện. | `a.tex`, `c.tex`, `d.tex` (`fastgeo` bản trong kho) | **Cao** (lệnh có tài liệu hoàn toàn không dùng được) |
| 34 | **Trong năm bộ giải Apollonius, ba đúng và hai không đáng tin:** `pll`, `llr`, `ccc` đúng; `ppl` hỏng với đường ∥ AB (mục 15.4 #31); `ppc` hỏng hoàn toàn (#33). Tức **2/5 bộ giải Apollonius (`ppl`, `ppc`) không đáng tin** trong một phần cấu hình thông thường, dù sổ tay đưa cả năm lên ngang nhau. | tổng hợp | Trung bình–cao |

### 16.3. Hiệu chỉnh đánh giá độ phủ định lý

Ở mục 3.3 (điểm mạnh) tôi ghi "phạm vi tính năng rộng". Sau 10 vòng, cần nói chính xác hơn: **phạm vi rộng và phần lớn đúng**, nhưng không đồng đều:

| Nhóm | Tình trạng |
|---|---|
| Tam giác, tâm, đường đặc biệt, liên hợp, Olympic cổ điển (Euler, Feuerbach, Simson, Steiner, Miquel, Pascal, Monge, Desargues, Newton–Gauss, Droz-Farny, Schiffler...) | Đúng ✓ |
| 3D (tọa độ, quay, chiếu, đối xứng, giao, mặt cầu, giao mặt–mặt, mặt–cầu) | Đúng ✓ |
| Apollonius `pll`, `llr`, `ccc` | Đúng ✓ |
| Apollonius `ppl` | Hỏng khi ∥ (#31) |
| Apollonius `ppc` | **Hỏng hoàn toàn** (#33) |
| Chức năng "ẩn" (`\GeoOptimize`, `\GeoLocusPlot`, `\GeoAssert*`) | Đúng nhưng không có tài liệu (#19) |

Bài học phương pháp: các lỗi của gói tập trung ở những lệnh **không có ví dụ hoặc kiểm thử trong kho** (`ppc`, `monge+through`, `newton` với đường). Một bộ kiểm thử hồi quy (`l3build`) phủ mọi `type=` sẽ phát hiện chúng.

## 17. Kết Quả Thử Nghiệm Bổ Sung (Vòng 11)

Vòng 11 đào sâu vào **nguyên nhân gốc** của các lỗi suy biến (đọc mã và thử nghiệm trực tiếp), đồng thời hoàn tất kiểm tra tương thích tài liệu nhiều tệp và các lớp tạp chí. `pdflatex`, TeX Live 2025.

### 17.1. Nguyên nhân gốc của họ lỗi "suy biến" được xác định

Ở mục 12.3 tôi đã đoán một nguyên nhân chung. Vòng này kiểm chứng được một phần bằng mã nguồn và thử nghiệm:

**(a) Bộ giải hệ 2×2 trung tâm dùng ngưỡng tuyệt đối.** Hàm `\__fastgeo_cramer_twod:nnnnnnNN` (`fastgeo.sty`, ~dòng 1700) có đoạn:

```
\fp_compare:nNnTF { abs(\l__fastgeo_math_det_fp) } < { 1e-12 }
  { \__fastgeo_issue:nnn { degenerate } { singular system ... result set to 0 }
    \fp_zero:N #7  \fp_zero:N #8 }
  { ... nghiệm Cramer ... }
```

Hàm này được gọi từ rất nhiều bộ giải (giao điểm, Pascal, Monge, Apollonius, tâm vị tự...). Hai hệ quả đã **xác nhận bằng thử nghiệm**:

| Thử nghiệm | Kết quả |
|---|---|
| Giao hai đường rõ ràng không song song, tọa độ cỡ đơn vị: (0,0)–(1,1) và (1,0)–(0,1) | Y = (0,5; 0,5) ✓ |
| Cùng hình, thu nhỏ 10⁻⁷ lần: (0,0)–(10⁻⁷,10⁻⁷) và (10⁻⁷,0)–(0,10⁻⁷) | Cảnh báo `singular system (parallel or coincident objects); result set to 0` và **X = (0, 0)**, đúng phải là (5·10⁻⁸; 5·10⁻⁸) |

Định thức của hai đường có hệ số cỡ 10⁻⁷ là cỡ 10⁻¹⁴, nhỏ hơn ngưỡng 1e-12 tuyệt đối, nên hệ bị coi là suy biến. **Đây là cơ chế gây ra các lỗi "dữ liệu nhỏ bị coi là suy biến" ở mục 8.2 (#1–4), `type=intersection` ở mục 12.2 #21 và một phần mục 15.4 #31.** Cùng một ngưỡng `1e-12` cũng xuất hiện ở tính `R` của `\GeoTriangle` (mục 8.2 #1), `\GeoConic`, và nhiều nơi khác (mục 4.3).

**(b) "Trả 0 và đi tiếp" là hành vi tập trung, không phải rải rác.** Cùng hàm trên đặt `#7 = #8 = 0` rồi trả về. Mọi lệnh gọi nó nhận (0, 0) như một nghiệm thật. Nghĩa là **sửa một hàm này** (thay ngưỡng tuyệt đối bằng ngưỡng tương đối theo độ lớn các hệ số, và thay "trả 0" bằng "đánh dấu không xác định/phát lỗi") sẽ cải thiện đồng thời hàng chục lệnh. Đây là điểm sửa có đòn bẩy cao nhất tôi tìm được qua 11 vòng.

**(c) `circle-tangent-ppc` (mục 16.2 #33): nguyên nhân chưa rõ nhưng đã thu hẹp.** Tôi gọi riêng hàm Cramer cho phép tính điểm V (giao của đường AB với trục đẳng phương) trong cấu hình (b) của mục 16.2, kết quả đúng V = (7, 0). Như vậy bước đầu của `\__fastgeo_solve_circle_ppc:` (~dòng 12141) đúng; lỗi cứng với "cặp số `(x, y)` trong biểu thức" xảy ra ở bước sau (tính góc tiếp điểm hoặc phương trình đường tròn cuối). Tôi **chưa** khoanh được dòng cụ thể.

### 17.2. Những gì đúng

| Thử nghiệm | Kết quả |
|---|---|
| Tài liệu nhiều tệp: `\include{ch1}` (có `\GeoPoint`, `\GeoVal` trong tiêu đề `\section`), `\clearpage`, `\tableofcontents`, `hyperref`, `\label`/`\ref`, **hai lượt biên dịch** | 0 lỗi ở cả hai lượt. Mục lục và tiêu đề hiển thị `Main: area=12` và `Chapter one: R=3.125`. Đối tượng định nghĩa trong tệp `\include` đọc được ở tệp chính |
| Lớp `revtex4-2`, `llncs`, `elsarticle`, `IEEEtran` | 0 lỗi mỗi lớp |
| `type=glide-reflection` (điểm (1,2), trục y=0, vectơ (3,0)) | (4, −2) ✓ (phản xạ (1,−2) rồi tịnh tiến (3,0)) |
| `\GeoSolve{type=barycentric-coords, point=P, in=T, out={u,v,w}}` (P=(2,3) trong tam giác (0,0),(6,0),(0,6)) | u = 1/6, v = 1/3, w = 1/2 ✓ (P = uA + vB + wC) |

Việc `\GeoVal` hoạt động trong tiêu đề mục, mục lục và `hyperref` (do là lệnh khả triển) là một **điểm mạnh kiến trúc đã được xác nhận** mà các gói dựa trên macro không khả triển (`\edef`-unsafe) thường không có.

### 17.3. Cập nhật khuyến nghị ưu tiên (rút gọn theo bằng chứng 11 vòng)

1. **Sửa `\__fastgeo_cramer_twod:nnnnnnNN`:** ngưỡng tương đối `|det| < ε · (|a₁||b₂| + |a₂||b₁|)` thay cho `1e-12` tuyệt đối; khi suy biến, đặt cờ "không xác định" (hoặc `nan` kèm thông điệp có ngữ cảnh) thay vì (0,0). Đòn bẩy cao nhất.
2. **Thay ngưỡng tuyệt đối còn lại** (`1e-12`, `1e-8` ở `\GeoTriangle`, `\GeoIf*`, `\GeoConic`...) bằng ngưỡng tương đối hoặc một khóa `tol` chung (như `\GeoAssert*` đã có).
3. **Chẩn đoán `circle-tangent-ppc`** và thêm kiểm thử hồi quy cho mọi `type=` chưa có ví dụ (`ppc`, `monge`, `newton`...).
4. **Bọc ngoặc giá trị âm trong `\GeoVal`**, đổi bí danh `.d`, và bổ sung tài liệu cho 83 lệnh (mục 11.2 #19).

## 18. Kết Quả Thử Nghiệm Bổ Sung (Vòng 12): Vá Thử Trên Bản Sao Để Kiểm Chứng Nguyên Nhân Gốc

Ở mục 17.1 tôi nêu giả thuyết "sửa một hàm Cramer cải thiện nhiều lệnh" mà chưa vá thử. Vòng này kiểm chứng giả thuyết đó. **Tôi không sửa `fastgeo.sty` trong kho.** Tất cả vá lỗi được áp dụng trên một bản sao tạm (ngoài thư mục dự án), chạy lại các bộ thử nghiệm của các vòng trước và so sánh đầu ra văn bản PDF giữa bản gốc và bản vá.

### 18.1. Hai bản vá thử, mỗi bản một dòng

**Vá A: bộ giải 2×2 dùng ngưỡng tương đối** (`\__fastgeo_cramer_twod:nnnnnnNN`, `fastgeo.sty` dòng 1608):

```diff
-    \fp_compare:nNnTF { abs(\l__fastgeo_math_det_fp) } < { 1e-12 }
+    \fp_compare:nTF { abs(\l__fastgeo_math_det_fp) <= 1e-12 * ( abs( (#1)*(#5) ) + abs( (#2)*(#4) ) ) }
```

**Vá B: các kiểm tra `\GeoIfCollinear`, `\GeoIfParallel`, `\GeoIfPerpendicular` (dòng 14145, 14357, 14414)** cùng dùng mẫu `s <= 1e-9 * (t + 1)` trong đó `t = |AB|·|AC|`; số hạng `+ 1` biến ngưỡng thành **tuyệt đối 10⁻⁹** khi t nhỏ:

```diff
-    \fp_compare:nTF { \l__fastgeo_math_s_fp <= 1e-9 * ( \l__fastgeo_math_t_fp + 1 ) }
+    \fp_compare:nTF { \l__fastgeo_math_s_fp <= 1e-9 * \l__fastgeo_math_t_fp }
```

### 18.2. Kết quả

| Ca thử | Bản gốc | Sau vá | Ghi chú |
|---|---|---|---|
| Giao hai đường rõ ràng không song song, tọa độ cỡ 10⁻⁷ (mục 17.1) | Cảnh báo `singular system`, **X = (0, 0)** | **X = (5·10⁻⁸, 5·10⁻⁸)** ✓, không cảnh báo | Vá A |
| `\GeoIfCollinear` ba điểm (0,0), (10⁻⁷,0), (0,10⁻⁷) (mục 8.2 #2) | "thẳng hàng" (sai) | **"không thẳng hàng"** (đúng) | Vá B |
| Tâm của `\GeoTriangle`, Olympic (Euler, Feuerbach, Simson, Steiner, Schiffler, Miquel, Desargues, Newton, Droz-Farny), 3D, Pascal/Monge, các lệnh trong `misc.tex` (điều hòa, phương tích, diện tích đa giác, tiếp tuyến chung...) | — | **Đầu ra văn bản PDF giống hệt** bản gốc ở cả 6 tệp (`olymp`, `pm`, `misc`, `ppl`, `scale` ngoài phần sửa, và các ví dụ) | Không hồi quy trên các ca có tỉ lệ thường |
| Bốn ví dụ đi kèm: VMO 2015, VMO 2024, Feuerbach, Brocard | — | **Đầu ra văn bản giống hệt**; cảnh báo vẫn y nguyên (0, 0, 6, 0) | Không hồi quy |

Như vậy **giả thuyết ở mục 17.1 được xác nhận**: hai thay đổi, mỗi bản một dòng, sửa được hai nhóm lỗi "dữ liệu nhỏ" mà không làm đổi kết quả trên 8 tài liệu mẫu. Với tỉ lệ thường, hành vi giữ nguyên.

### 18.3. Những gì vá không (và không nên kỳ vọng) sửa được

| Lỗi | Sau vá | Lý do |
|---|---|---|
| `circle-tangent-ppl` với đường ∥ AB (mục 15.4 #31) | Không đổi (cảnh báo `singular system`, r=0) | Phương pháp dựa vào giao điểm AB với đường đã cho; với đường song song thì suy biến **thật sự** theo thuật toán, không phải do ngưỡng. Cần đổi thuật toán |
| `circle-tangent-ppc` (mục 16.2 #33) | Không đổi (`nan`, lỗi cứng) | Lỗi khác, nằm sau bước Cramer |
| `type=monge` + `through=` (mục 11.2 #17) | Không đổi (1e12) | Lỗi khởi tạo danh sách `circles`, không phải Cramer |
| `\GeoIfConcyclic` với 4 điểm trên đường tròn bán kính 10⁻⁶ (mục 8.2 #4) | Không đổi ("không đồng viên", sai) | Dùng ngưỡng riêng (`abs(sum_w) < 1e-12`, ~dòng 14185 và các so sánh khác); cần vá riêng |
| Tam giác thu nhỏ 10⁻⁷: `R = 0`, cảnh báo collinear (mục 8.2 #1) | Chưa vá, chưa đo | Dùng `\c__fastgeo_eps_fp = 1e-12` tuyệt đối qua `\__fastgeo_guard_nonzero:nn` và công thức `R` (`( (#6) > 1e-12 ) ? ... : 0`), nằm ngoài hai bản vá trên |
| Ba điểm (0,0), (10⁹,10⁹), (2·10⁹, 2·10⁹+1) vẫn "thẳng hàng" (mục 8.2 #3) | Không đổi | Lệch góc ≈ 5·10⁻¹⁰ rad nhỏ hơn dung sai tương đối 10⁻⁹ rad. Đây là **dung sai có chủ đích** sau vá chứ không còn là lỗi ngưỡng tuyệt đối |

### 18.4. Hệ quả cho đánh giá

- **Khả năng sửa:** chi phí khắc phục nhóm lỗi dữ liệu nhỏ thấp hơn tôi tưởng. Hai dòng đã có hiệu lực kiểm chứng được, còn lại (tam giác, đồng viên, `ppl`, `ppc`, Monge) là các sửa cục bộ riêng lẻ. Điều này nâng điểm "khả năng bảo trì" thêm một chút (4,5 → 5) vì lỗi có thể khoanh vùng và vá nhỏ.
- **Độ tin cậy của bằng chứng:** thử nghiệm hồi quy chỉ gồm 8 tài liệu và so sánh đầu ra văn bản; đây là bằng chứng *thuận lợi* nhưng chưa phải bộ kiểm thử đầy đủ. Hai bản vá **chưa được áp dụng vào kho**; nếu áp dụng, cần chạy lại toàn bộ ví dụ VMO 2009–2026 và các tệp `test_*.tex`.
- Các ca còn lại (mục 18.3) cho thấy một bài học: có *hai* kiểu lỗi khác nhau dễ bị lẫn: (i) **ngưỡng sai** (vá được bằng ngưỡng tương đối) và (ii) **thuật toán không phủ hết cấu hình** (`ppl` ∥, `ppc`), cần viết lại thuật toán, không vá ngưỡng.

## 19. Kết Quả Thử Nghiệm Bổ Sung (Vòng 13): Biên Dịch Toàn Bộ Ví Dụ Và Tệp Thử Của Kho

Vòng này thay thế bằng chứng mẫu nhỏ của mục 18 bằng phép chạy **toàn bộ** các tệp `.tex` có sẵn trong kho: 39 tệp trong `examples/` (VMO 2009–2026 mỗi năm hai phiên bản, Brocard, Descartes–Soddy, Feuerbach, Simson–Steiner) và 14 tệp `test_*.tex` ở thư mục gốc, tổng **53 tài liệu**. Mỗi tệp được biên dịch bằng `pdflatex` trên **hai bản `fastgeo.sty`**: bản gốc của kho và bản vá thử ở mục 18 (cả Vá A lẫn Vá B). Các tệp được chạy trên bản sao tạm ngoài kho; một số ví dụ có đường dẫn `../../fastgeo.sty` đã được thay bằng `fastgeo.sty` trong bản sao. Tôi không đo thời gian từng tệp (công cụ `bc` không có trong môi trường), nên không có số liệu tốc độ ở vòng này.

### 19.1. Kết quả biên dịch

| Chỉ số | Giá trị |
|---|---|
| Số tài liệu thử | 53 |
| Biên dịch thành công, có PDF | **47** |
| Không có PDF | 6 (xem 19.2) |
| Tài liệu có cảnh báo `fastgeo` | 2: `feuerbach_theorem` (6 cảnh báo `object ... is not defined`), `test_apollonius_solvers` (1 cảnh báo: điểm Apollonius vô hạn vì AB = AC, lưu với bán kính 0) |
| So sánh bản gốc và bản vá | **Văn bản PDF giống hệt nhau ở cả 47 tài liệu** (so từng byte đầu ra `pdftotext`); số lỗi, số cảnh báo, mã thoát cũng trùng ở cả 53 |

Điều này nâng bằng chứng không-hồi-quy của hai bản vá (mục 18) từ **8 lên 47 tài liệu**, bao gồm cả ví dụ VMO 2009–2026 và tệp thử cônic/miền (`test_conics_regions.tex`), những thứ mà mục 18 ghi là chưa chạy. Hạn chế: so sánh bằng văn bản PDF **không** thấy khác biệt hình vẽ TikZ (đường nét, tọa độ vẽ), nên một thay đổi nhỏ về vị trí điểm sẽ lọt qua nếu không đổi chữ in ra. Tôi chưa so sánh hình ảnh điểm ảnh.

### 19.2. Sáu tài liệu không ra PDF

| Tệp | Lỗi | Nhận định |
|---|---|---|
| `test_cmd_gen`, `test_labels`, `test_uv` | `Undefined control sequence` ở `\node` hoặc `\coordinate` | Tệp thử nháp: dùng lệnh TikZ ngoài môi trường `tikzpicture` (một tệp còn không nạp `tikz`). Không phải lỗi của gói |
| `test_diag`, `test_labels_ok` | **`LaTeX Error: Unknown message 'undefined-point' for module 'fastgeo'`** | **Lỗi của gói** (mục 19.3) |
| `test_line61` | Không có lỗi, nhưng "No pages of output" | Tài liệu không in chữ nào (chỉ có lệnh đặt đối tượng); không phải lỗi |

### 19.3. Lỗi mới

| # | Phát hiện | Bằng chứng | Mức độ |
|---|---|---|---|
| 35 | **Thông điệp `undefined-point` được dùng nhưng chưa bao giờ khai báo.** `fastgeo.sty` dòng 16164 (trong tính tọa độ cho phần tự gắn nhãn) gọi `\__fastgeo_issue:nnn { undefined-point } { point~#1~not~defined } { }`. Các thông điệp được khai báo bằng `\msg_new:nnn { fastgeo }` ở dòng 450–462 chỉ gồm `missing-id`, `unknown-value`, `unknown-object`, `degenerate`, `ignored-key`, `several-modes`, `object-redefined`; **không có `undefined-point`**. Hệ quả: tham chiếu một điểm chưa định nghĩa trong `\GeoAutoLabel` gây **lỗi cứng** `Unknown message`, dừng biên dịch ở chế độ tương tác, thay vì cảnh báo mềm như ý đồ. Hai tệp thử của chính kho (`test_diag.tex`, `test_labels_ok.tex`) rơi vào lỗi này. Sau lỗi, điểm bị gán (0, 0) và tiếp tục (`\fp_zero:N`), cùng họ với mục 12.2 #21. | `o_test_diag.txt`, `o_test_labels_ok.txt`; đọc mã dòng 16155–16170 | Trung bình–cao (lỗi cú pháp thông điệp, dễ vá một dòng: thêm `\msg_new:nnn { fastgeo } { undefined-point }`) |
| 36 | **Kho thiếu kiểm thử hồi quy tự động rõ ràng**, nay có bằng chứng định lượng: trong 14 tệp `test_*.tex` ở thư mục gốc, **5 không biên dịch được** (36%) mà không ai phát hiện, vì không có lệnh chạy hàng loạt. Cộng với sáu bản sao lưu `.bak` và tệp `tests/fastgeo.sty` ở mục 4.5, đây là bằng chứng thực nghiệm cho nhận định về quản lý chất lượng. | Chạy `pdflatex` trên 14 tệp | Trung bình |

### 19.4. Điểm mạnh được xác nhận thêm

- **Độ ổn định trên bộ ví dụ lớn:** 47 trên 53 tài liệu (89%) biên dịch được không lỗi, và trong số 6 tài liệu còn lại, 4 không phải lỗi của gói. Với 39 ví dụ trong `examples/`, tôi không thấy tệp nào lỗi (mọi lỗi nằm ở tệp `test_*.tex`).
- **Cảnh báo đúng chỗ:** `test_apollonius_solvers` cảnh báo đúng một trường hợp suy biến thật (điểm Apollonius của tam giác cân là vô hạn). Đây là ví dụ cho thấy cơ chế `degenerate` hoạt động hợp lý khi được dùng.

## 20. Hạn Chế Của Chính Bản Đánh Giá Này

- Chưa kiểm toán toàn bộ mã; khoảng 125 tệp thử (gồm 53 tệp của kho chạy hai lần) trên một máy (Windows, TeX Live 2025); không có phép đo bộ nhớ ngoài số liệu `.log`.
- Vòng 12 vá thử hai dòng trên bản sao. Vòng 13 chạy toàn bộ 53 tệp của kho trên bản gốc và bản vá, nhưng chỉ so sánh **văn bản PDF**, không so hình vẽ TikZ; không đo thời gian; không kiểm tra tính đúng của hình in trong 47 tài liệu (chỉ kiểm tra biên dịch được và văn bản không đổi). Vòng 11 đã thử nguyên nhân gốc suy biến (Cramer 2×2), `\include`+TOC+hyperref, `revtex4-2`/`llncs`/`elsarticle`/`IEEEtran`, `glide-reflection`, `barycentric-coords`. Vòng 10 đã thử Apollonius `pll`/`llr`/`ppc`, giao mặt–mặt, mặt–cầu, thêm 6 lớp tài liệu. Vòng 9 đã thử tương thích gói, tính đều ngẫu nhiên, liên hợp, đẳng động, mix-tiếp xúc, `circle-tangent-ppl`. Vòng 8 đã thử 3D (cầu/trụ, Rodrigues, chiếu, đối xứng, giao đường–mặt, mặt cầu 4 điểm), đồng dạng xoắn, tam tuyến tính, `\GeoSweep`. Vòng 5–7 đã thử Pascal, Monge, Miquel, Desargues, Newton–Gauss, Droz-Farny, Pappus, điều hòa, phương tích, tiếp tuyến chung, trục đẳng phương, trọng tâm có trọng số; chưa thử Terquem, Haggé, `\GeoGlideReflection`, `\GeoToBarycentric`, 3D ở quy mô lớn (hiệu năng), giao mặt–mặt, tiếp tuyến mặt cầu, tiếp tuyến chung 3D, Terquem, Haggé. Tôi chưa khoanh được dòng gây lỗi của `ppc` (chỉ biết bước tính điểm V đúng). Nhận định "hàm Cramer là điểm sửa đòn bẩy cao nhất" dựa trên đọc mã và hai thử nghiệm; tôi chưa vá thử để đo mức cải thiện thật. Việc đếm 83/103 dùng tìm chuỗi con nên có thể đánh giá thấp mức độ phủ nếu sổ tay dùng tên viết khác (ví dụ lệnh ghép trong macro).
- Đã biên dịch 4 trong số ~20 ví dụ đi kèm nhưng chưa so sánh hình in với đáp án; `\GeoLocusPlot` đã kiểm hình in ở vòng 6 nhưng chỉ cho một đường cong đơn giản; chưa thử Terquem, Haggé; chưa thử các phép chiếu 3D khác ngoài `cabinet`; chưa thử bộ giải ngoài Soddy/Apollonius/Simson; `xelatex`/`lualatex` chỉ được thử ở vòng 1.
- Thử nghiệm tái dùng `id` bị nhiễu thời gian do chạy song song các tiến trình khác.
- Phép thử mặt phẳng ở vòng 1 dùng sai cú pháp (`points=`); vòng 2 dùng đúng `through=` (mục 8).
- Vòng 1 có một kết luận sai (Euler "bằng 0" qua `\GeoNum`); đã đính chính ở mục 2.1 và 3.4.
- So sánh với gói khác ở mục 5 là định tính, không do tôi đo.
