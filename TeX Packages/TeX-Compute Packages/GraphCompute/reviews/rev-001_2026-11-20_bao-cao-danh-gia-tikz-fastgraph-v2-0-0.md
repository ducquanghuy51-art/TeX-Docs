# BÁO CÁO ĐÁNH GIÁ CHẤT LƯỢNG HIỂN THỊ ĐỒ HỌA TIKZ: `fastgraph` (`v2.0.0`)

* **Mã báo cáo:** `rev-002`
* **Ngày đánh giá:** `2026-11-22`
* **Đối tượng kiểm định:** `drivers/fastgraph-tikz-driver.sty`, `drivers/fastgraph-tikz-themes.code.tex` và 10 tệp PDF biên dịch thực tế (`example-01` $\to$ `example-10`)
* **Phương pháp kiểm định:** Kiểm tra trực quan từng hình ảnh trên toàn bộ 10 PDF kết xuất thực tế, đối chiếu chéo với đặc tả `fastgraph-api-reference.md` và bộ `manuals/`.

---

## 1. Tóm tắt Điều hành & Bảng Chấm điểm Hiện trạng

Nhìn tổng thể, tầng đồ họa của `fastgraph v2.0.0` đã xây dựng được một nền tảng kiến trúc tốt (hỗ trợ đầy đủ 11 lệnh vẽ, cơ chế Smart Context, ghép lớp đồng bộ và khung Beamer ổn định). Tuy nhiên, khi soi kỹ từng bản in PDF thực tế, hệ thống hiện đang tồn tại **nhiều lỗi hiển thị nghiêm trọng (P0)** ở thứ tự lớp vẽ, cú pháp nhãn đen trắng, đồ thị Euler lặp cạnh, bao lồi thiếu cạnh khép kín và xung đột tương phản màu nền tối. Nếu khắc phục dứt điểm các lỗi này và tinh chỉnh các thuật toán bố cục tự động, chất lượng đồ họa sẽ tiệm cận chuẩn xuất bản sách giáo khoa và tạp chí quốc tế.

| Tiêu chí đánh giá trực quan | Điểm (Thang 10) | Nhận định thẳng thắn từ 10 PDF thực tế |
| :--- | :---: | :--- |
| **Độ sạch & Sắc nét cơ bản (Đồ thị đơn, Cây, Pick)** | **8.0 / 10** | Các hình cơ bản ($K_4, C_5, W_6, K_{2,3}$, BFS/DFS, cây phân tầng, đa giác Pick) rất gọn gàng, cân đối và thẩm mỹ. |
| **Độ chính xác Hình học & Thuật toán Hiển thị** | **4.5 / 10** | Dính 3 lỗi nghiêm trọng: bao lồi thiếu cạnh khép kín cuối; Chinese Postman mất nhãn bước `(1)`, `(6)` và mất cung lặp `e6`; `Farey` vẽ quạt tia thay vì đường tròn Ford như tài liệu mô tả. |
| **Thứ tự Lớp (Z-Order) & Chống Đè Chữ** | **4.0 / 10** | Nét `highlight` chém ngang qua toàn bộ nhãn trọng số cạnh; `edge-bend=<số>` bẻ cong mọi cạnh gây va chạm; 2 đường chéo trùng trọng số ở `pos=0.5`; nhãn Dijkstra bị cạnh đâm xuyên. |
| **Hệ thống Theme & Độ Tương phản Màu sắc** | **5.0 / 10** | `exam-bw` in ra chữ thô `above:[1]`; `chalkboard-edu` bị ép nền xanh `fgBlueBg` và in chữ trắng trên nền pastel mù chữ; `\GraphTikzDrawGrid` bỏ qua theme viết tay. |
| **Khả năng Tích hợp TikZ Thuần & Beamer** | **8.5 / 10** | Ghép 3 lớp + `\GraphTikzExportCoords` khớp tọa độ tuyệt đối; Beamer giữ hộp bao cố định hoàn hảo không giật khung qua các slide. |
| **Đánh giá Tổng thể Hiện tại** | **6.0 / 10** | *Nền tảng kiến trúc xuất sắc, nhưng chưa đạt chuẩn xuất bản vì lỗi hoàn thiện ở lớp kết xuất TikZ.* |

---

## 2. Điểm Mạnh Đáng Ghi nhận (What Works Well)

1. **Đồ thị cơ bản & Cây phân tầng rất sắc nét:** Các đồ thị mẫu $K_4, C_5, W_6, K_{2,3}$, lưới $2\times 3$, cối xay gió $Wd(3,3)$, đồ thị giải đấu 4 đỉnh (`example-01` trang 1) và cả 3 cây Prüfer, BFS (`orientation=right`), MST (`example-09` trang 1) đều cân đối, tỷ lệ đẹp và mũi tên `Stealth` sắc sảo.
2. **Cơ chế Ghép lớp & Xuất tọa độ (`\GraphTikzExportCoords`) chính xác tuyệt đối:** Trong `example-07` trang 1, việc đặt lớp tô cụm đỉnh phía dưới 3 lớp `Edges` $\to$ `HighlightPath` $\to$ `Vertices`, gắn mũi tên TikZ thuần vào `(fgV-A.west)` và nhúng 2 đồ thị cạnh nhau bằng `context=embedded` đạt thẩm mỹ chuẩn chuyên khảo Springer.
3. **Ổn định Khung hình Beamer & Tự co giãn Tọa độ lớn:** Trong `example-08` (trang 2–9), toàn bộ khung hình giữ nguyên vị trí tuyệt đối qua từng slide overlay (không giật khung). Trong `example-04` trang 2 (`BrG` tọa độ `100..180`), cơ chế tịnh tiến và co giãn hoạt động mượt mà không gặp lỗi `! Dimension too large`.
4. **Đa cạnh song song tự động tách đối xứng:** 3 cạnh song song `A--B` với trọng số `5, 3, 1` trong `example-04` trang 1 được phân bổ góc cong đối xứng cực kỳ sạch đẹp.
5. **Đa giác nguyên Pick & Các đường cong Lune/Reuleaux/Jung:** Đa giác Pick (`example-10` trang 1) phân biệt rất rõ điểm biên $B$ (tròn rỗng viền đen) và điểm trong $I$ (chấm đỏ đặc); vòng tròn Jung kèm tâm, hai đường tựa Calipers và 3 cung Reuleaux (`example-09` trang 2) có hình học rất ấn tượng.

---

## 3. Tám Lỗi Hiển thị Nghiêm trọng (P0 — Bắt buộc Khắc phục Ngay)

### [VIS-01 | P0] Lớp `highlight` vẽ đè cắt nát toàn bộ nhãn trọng số cạnh
* **Bằng chứng trực quan:**
  * `example-02` trang 1 (Thẻ 1 Dijkstra): Nét đỏ dày chém thẳng ngang qua các số trọng số `3`, `2`, `1`.
  * `example-06` trang 2 (Thẻ 3 Luồng cực đại `FlG`): Nét đen đậm cắt ngang qua `10`, `5`, `4`, `6`, `10`.
  * `example-07` trang 1 (Thẻ 1 Ghép lớp): Nét đỏ đô cắt thẳng qua `2`, `2`, `1`.
  * `example-08` trang 4–10 (Dijkstra & Kruskal): Nét đỏ dày cắt xuyên qua `2`, `1`, `2` trên mọi slide!
* **Nguyên nhân gốc rễ:** Driver vẽ **cạnh nền kèm nhãn trọng số** trước, rồi mới vẽ **lớp cạnh tô sáng** chồng lên sau — dẫn tới đường tô sáng đè lên lớp chữ trọng số (mất hoàn toàn tác dụng của nền trắng `halo`).

### [VIS-02 | P0] Lỗi in chuỗi cú pháp thô `above:[1]`, `above:[2]`, `above:[3]` ở `exam-bw` + `coloring`
* **Bằng chứng trực quan:** `example-06` trang 1 (Thẻ 1 — Petersen vẽ trên theme `exam-bw`): Phía trên **mọi đỉnh** đều hiện nguyên văn chữ `above:[1]`, `above:[2]`, `above:[3]` thay vì đặt nhãn `[1]`, `[2]`, `[3]` ở phía trên đỉnh; đồng thời các chuỗi quá dài này còn đâm vào cạnh `u1--u4` và `u3--v3`.
* **Nguyên nhân gốc rễ:** Lỗi bọc ngoặc nhọn dư hoặc sai cú pháp `label=` của TikZ khi ghép chuỗi `above:[<c>]` (khi viết `label={above:[1]}` mà thiếu ngoặc bảo vệ quanh `[1]` hoặc truyền chuỗi nguyên vào nội dung nhãn, TikZ hiểu nhầm toàn bộ `above:[1]` là văn bản hiển thị).

### [VIS-03 | P0] `\GraphTikzDrawHull` vẽ thiếu cạnh khép kín cuối cùng của Bao lồi
* **Bằng chứng trực quan:** `example-09` trang 2:
  * Thẻ 2 (Bao lồi `ABCD`): Có 3 cạnh `A--B`, `B--C`, `C--D`, nhưng **cạnh `D--A` hoàn toàn biến mất!**
  * Thẻ 3 (Lune và Reuleaux trên tam giác `ABC`): Có `A--B` và `B--C`, nhưng **cạnh `C--A` hoàn toàn biến mất ở cả hai hình!**
* **Nguyên nhân gốc rễ:** Lỗi lặp thiếu chỉ số (off-by-one) trong vòng lặp vẽ biên bao lồi của `\GraphTikzDrawHull`: chỉ nối `hull[i]--hull[i+1]` từ `1` đến `hull_count - 1` mà quên khép về `hull[1]` (hoặc bỏ sót `-- cycle`).

### [VIS-04 | P0] Lỗi mất số bước `(1)`, `(6)` và thiếu nét lặp ở `number-euler-edges=true`
* **Bằng chứng trực quan:** `example-02` trang 1 (Thẻ 2) và `example-05` trang 2 (Thẻ 4 — đều là Chinese Postman trên $K_4$ với 8 bước `e1, e1, e2, e4, e5, e6, e6, e3`):
  * Chỉ hiện 6 nhãn: `(2)`, `(3)`, `(4)`, `(5)`, `(7)`, `(8)` — **nhãn `(1)` và `(6)` biến mất hoàn toàn!**
  * Cạnh `v1--v2` lượt 1 (`e1, copy=1`) vẫn là nét mảnh màu nền (không được tô đỏ).
  * Cạnh lặp thứ hai `v3--v4` (`e6, copy=2`) không hề được tách thành cung nét đứt mà vẽ đè thành 1 đường liền duy nhất mang nhãn `(7)`.
* **Nguyên nhân gốc rễ:** Cơ chế lưu vết/vẽ các lượt đi trong `\GraphTikzHighlightPath` ghi đè trạng thái theo `edge_id` thay vì duyệt tuần tự từng bước `walk.1..walk.<M>` theo cặp `(edge_id, copy)`.

### [VIS-05 | P0] Khóa `edge-bend=<số>` bẻ cong cả cạnh đơn gây va chạm chồng chéo
* **Bằng chứng trực quan:** `example-04` trang 1 (Thẻ 1, hình phải `edge-bend=35`): Mọi cạnh đơn (`A->C`, `B->C`, `B->D`, `C->D`) đều bị uốn cong $35^\circ$, khiến cung `A->B` (`3/2`) đâm xuyên và chồng khít vào cung `A->C` (`2`), còn cung `B->C` (`7/4`) chạm chéo vào `C->D` (`1/2`).
* **Nguyên nhân gốc rễ:** Khi người dùng truyền số góc cho `edge-bend`, driver áp dụng `bend left=<góc>` cho **toàn bộ cạnh** thay vì chỉ áp dụng cho các nhóm cạnh song song / cặp cung ngược chiều!

### [VIS-06 | P0] Lỗi tương phản chữ trắng trên nền pastel & Không tô sáng Ramsey / Extremal Clique
* **Bằng chứng trực quan:**
  * `example-06` trang 1 (Thẻ 1 — Petersen trên `chalkboard-edu`): `coloring=colPet` tô đỉnh bằng màu pastel cực nhạt (`red!22`, `blue!20`, `green!22`) trong khi giữ nguyên `text=white` $\implies$ chữ `v1..v5, u1..u5` **gần như không đọc nổi**.
  * `example-06` trang 1 (Thẻ 2 — Ramsey $K_6$): Các cạnh `blue` nét đứt vẽ trên nền xanh đậm `#0F172A` bị chìm gần như mất hút; hơn nữa **tam giác đơn sắc tìm được không hề được tô nổi bật** so với các cạnh còn lại.
  * `example-06` trang 3 (Thẻ 4 — Turán `T(6,3)` với `highlight=extTu`): **Không có bất kỳ cạnh hay đỉnh nào của clique cực đại được tô sáng** (toàn bộ vẫn là nét phấn trắng giống hệt nhau).

### [VIS-07 | P0] Sai lệch giữa Tài liệu và Hiện thực ở `\GraphTikzDrawGrid{Farey}` + Chữ bị cắt nát
* **Bằng chứng trực quan:** `example-10` trang 2 (Thẻ 3 — `Far5`):
  * Toàn bộ `fastgraph-api-reference.md`, `manual-07` và chính ghi chú trong `example-10` đều khẳng định vẽ **Đường tròn Ford** tiếp xúc trục hoành, nhưng thực tế mã nguồn lại vẽ **quạt tia lưới $(q, p)$**!
  * Trên hình quạt tia thực tế, các nhãn `1/2`, `1/3`, `2/3`, `3/4` **không có nền che `halo`** nên bị chùm tia tím cắt đứt chữ số (`2/3` bị che mất chữ `2`, `3/4` bị che mất chữ `3`); điểm `0/1` bị cắt nửa chấm sát trục hoành và mất nhãn.

### [VIS-08 | P0] Khóa nền cứng `fgBlueBg` trong Preset & `\GraphTikzDrawGrid` bỏ qua Theme
* **Bằng chứng trực quan:**
  * `example-06` trang 1 & 3 (`chalkboard-edu` kế thừa `blueprint-dark`): Bên trong khung viền gỗ xanh bảng đen vẫn hiện mảng **nền xanh navy `fgBlueBg`** thay vì màu xanh bảng lớp `#1B4332`, vì preset `blueprint-dark` khóa cứng `\fill[fgBlueBg]` và không cung cấp khóa `bg=` cho theme con ghi đè.
  * `example-02` trang 2 (Thẻ 3 — `HB` bàn cờ $4\times 4$ với `theme=handwriting-sketch`): Bàn cờ vẫn vẽ bằng đường thẳng tắp màu đen và ô xám cứng nhắc, hoàn toàn không thừa hưởng nét vẽ tay `edge-style` hay bảng màu giấy vở của `handwriting-sketch`.

---

## 4. Bảy Điểm Yếu Về Bố cục & Công thái học Thị giác (P1 — Cần Cải thiện Sớm)

1. **`[LAY-01]` Đỉnh đè nhau ở đồ thị nhiều vòng khi thu nhỏ `width` (`petersen`):** Trong `example-01` trang 1 (`width=3.4cm`), 5 đỉnh vòng trong `u1..u5` chạm đè lên nhau và lên cả `v1..v5`, nuốt chửng hoàn toàn 5 cạnh nan `vi--ui` vì `vertex-size` giữ cố định `6.8mm` bất kể `width` thu nhỏ tới mức nào. Tương tự, nhãn dài `r1c1` trong `grid:2x3` chạm sát viền tròn.
2. **`[LAY-02]` Trọng số hai đường chéo đè khít lên nhau ở trung điểm:** Trong `example-08` trang 6–10 (`K4`), cả đường chéo `A--C` (trọng số `5`) và `B--D` (trọng số `2`) đều đặt nhãn tại `pos=0.5`, khiến số `2` **che mất hoàn toàn số `5`**.
3. **`[LAY-03]` Nhãn Dijkstra `(d, prev)` đâm vào cạnh & Thiếu bước chốt cuối trong Beamer:**
   * Trong `example-08` trang 2–5, nhãn `(d, prev)` luôn bị đặt cứng ở `above` của nút, khiến cạnh thẳng đứng `B--C` đâm xuyên giữa `(\infty, -)`, `(5, A)`, `(3, B)` tại đỉnh `C`.
   * Chuỗi slide Dijkstra dừng sau khi cố định `C` mà **không tô đỏ cạnh cuối `C--D`** khi cố định `D`.
   * Dòng chú thích đáy của Kruskal (`B.4: reject-cycle(w=5)`) nằm sát mép dưới đến mức bị cắt nhẹ phần chân chữ, dùng cụm tiếng Anh thô `reject-cycle` và dễ gây hiểu lầm `w=5` là trọng số cạnh đang xét (thực chất là tổng trọng số tích lũy).
4. **`[LAY-04]` Khuyên (`self-loop`) va chạm `show-degrees` và tràn mép nền:** Trong `example-04` trang 1 (`MG`), nhãn `d=6` bị nhét chật cứng vào lòng khuyên `A--A`, còn nhãn trọng số `2` của khuyên bị cắt sát mép trái của khung nền `fgBlueBg`. Ở `example-04` trang 2 (`BrG`), nhãn `d=3` của đỉnh `D` bị đẩy vào bên trong tam giác `DEF` thay vì ra vùng trống phía trên.
5. **`[LAY-05]` Đỉnh cô lập trong đồ thị hai phía bị đặt sai cột:** Trong `example-06` trang 2 (`Bip`), đỉnh `v3` không có cạnh nối bị đẩy xuống cột trái dưới `u3` thay vì đứng thẳng cột phải cùng `v1, v2`.
6. **`[LAY-06]` Trọng số phân số hiển thị kiểu ASCII thô & Không phân biệt điểm trong Bao lồi:** Trọng số `5/4`, `3/2`, `7/4` (`example-04`) chưa có tùy chọn hiển thị phân số đẹp $\frac{5}{4}$; các điểm nội địa `E, F` trong `example-09` trang 2 có kích thước và viền y hệt đỉnh bao lồi `A, B, C, D` nên làm rối đường kính `A--C`.
7. **`[LAY-07]` Lỗi phụ trong lớp trình bày ví dụ (không thuộc nhân `fastGraph`):**
   * Font viết tay trong `example-02` thiếu bộ glyph tiếng Việt gây ô vuông `□` trên tiêu đề/chú thích.
   * Gói `listings` trong `fg-example-showcase.sty` làm đảo/vỡ ký tự có dấu tiếng Việt trong các dòng comment `% ...` của mã nguồn.

---

## 5. Khuyến nghị Nâng cấp Để Đạt Đẳng cấp Thế giới (P2 — Excellence Roadmap)

1. **Kiến trúc Phân tầng Z-Order 5 Lớp Chuẩn Xuất bản:** Chuẩn hóa thứ tự vẽ bất biến trên mọi lệnh:
   $$\text{Lớp 1 (Canvas/Fill)} \longrightarrow \text{Lớp 2 (Base Edges)} \longrightarrow \text{Lớp 3 (Highlight Edges)} \longrightarrow \text{Lớp 4 (Vertices)} \longrightarrow \text{Lớp 5 (Edge Weights, Step Numbers \& Annotations)}$$
   Nhờ đó, mọi nhãn trọng số và nhãn bước Euler luôn nằm trên cùng với lớp `halo` sạch sẽ, **không bao giờ bị bất kỳ đường nét nào cắt ngang**.
2. **Tự động Co giãn Kích thước Đỉnh Thông minh (`auto-vertex-size`):** Tự động tính khoảng cách Euclid nhỏ nhất $d_{\min}$ giữa hai đỉnh bất kỳ sau khi co giãn theo `width`; nếu $\text{vertex-size} > 0.62 \cdot d_{\min}$, tự động giảm nhẹ `vertex-size` và cỡ chữ theo tỷ lệ để `petersen` hay đồ thị dày ở `width=3.4cm` vẫn tách bạch, không bao giờ chồng nút.
3. **Định vị Nhãn Thông minh (Smart Anti-Collision Placement):**
   * *Chống trùng trọng số đường chéo:* Nếu hai cạnh cắt nhau có trung điểm cách nhau $< 4\text{mm}$, tự dịch vị trí nhãn của cạnh sau sang `pos=0.34` (hoặc `0.66`).
   * *Góc đặt nhãn ngoài đỉnh (Max-Gap Angular Sector):* Thay vì đẩy theo hướng trọng tâm toàn đồ thị, tính góc của tất cả các cạnh gắn với đỉnh $v$ và đặt nhãn `d=<deg>` / `(d, prev)` vào **chính giữa khoảng góc trống lớn nhất** quanh đỉnh $v$ (và tránh luôn góc của khuyên `self-loop`).
4. **Hoàn thiện Theme Engine Thực sự Mở rộng Được:** Bổ sung khóa `canvas-bg=` (cho phép theme con ghi đè màu nền của `blueprint-dark` dễ dàng) và cờ `dark-theme=true|false` để bảng 8 màu tô đỉnh tự chọn 8 màu đậm có độ tương phản cao (WCAG AA) khi đi với chữ trắng trên nền tối.
5. **Bổ sung Đủ 2 Chế độ Farey & Nâng tầm Hình học Lưới:** Cho `\GraphTikzDrawGrid{Farey}` hỗ trợ `farey-style = ford-circles | ray-fan` (khớp $100\%$ tài liệu lẫn nhu cầu trực quan hóa quạt tia), bổ sung `show-axes` / nhãn trục số cho đa giác Pick, và phân biệt tự động chấm điểm nội địa nhỏ gọn hơn đỉnh bao lồi trong `\GraphTikzDrawHull`.