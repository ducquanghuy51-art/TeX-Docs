# KẾ HOẠCH SỬA CHỮA, CẢI THIỆN & NÂNG CẤP DRIVER TIKZ (`plan-005`)

## Đưa Hệ Thống Đồ Họa `fastgraph-tikz-driver` Lên Chuẩn Xuất Bản (`v2.0.0` $\to$ `v2.1.0`)

* **Mã kế hoạch:** `plan-005`
* **Ngày lập:** `2026-11-22`
* **Tài liệu gốc đối chiếu:** `reviews/rev-002_2026-11-22_danh-gia-hien-thi-do-hoa-tikz-fastgraph.md`
* **Phạm vi mã nguồn tác động:** `drivers/fastgraph-tikz-driver.sty`, `drivers/fastgraph-tikz-themes.code.tex`, `src/fastgraph-services.sty`, `examples/common/fg-example-showcase.sty`, `examples/example-01..10/`, `tests/`
* **Mục tiêu chất lượng:** Xử lý dứt điểm **$8/8$ lỗi nghiêm trọng (`VIS-01` $\to$ `VIS-08`)**, **$7/7$ điểm yếu bố cục (`LAY-01` $\to$ `LAY-07`)**, và tích hợp **$5$ nâng cấp đẳng cấp xuất bản (`UPG-01` $\to$ `UPG-05`)**, đảm bảo $100\%$ bộ test `l3build` + $10/10$ PDF ví dụ đạt chuẩn thẩm mỹ cao nhất.

---

## MỤC LỤC KẾ HOẠCH

1. [Bản đồ Giải quyết Vấn đề (`rev-002` $\to$ Phase / Task)](#phan-1)
2. [Phase 1 (P0) — Khắc phục Dứt điểm 8 Lỗi Hiển thị Nghiêm trọng (`VIS-01`..`VIS-08`)](#phan-2)
3. [Phase 2 (P1) — Tối ưu Bố cục, Chống Va chạm & Hoàn thiện Beamer (`LAY-01`..`LAY-06`)](#phan-3)
4. [Phase 3 (P2) — Nâng cấp Đẳng cấp Xuất bản & Khắc phục Bộ Ví dụ (`UPG-01`..`UPG-05`, `LAY-07`)](#phan-4)
5. [Phase 4 (QA) — Kiểm thử Hồi quy Tự động & Kiểm duyệt Hình ảnh 10 PDF](#phan-5)
6. [Lộ trình Thực thi Theo 4 Sprint & Tiêu chí Nghiệm thu (`DoD`)](#phan-6)

---

<a id="phan-1"></a>
## Phần 1: Bản đồ Giải quyết Vấn đề (`rev-002` $\to$ Phase / Task)

| Mã lỗi / Điểm yếu từ `rev-002` | Mức độ | Tệp đích cần sửa | Task trong Kế hoạch |
| :--- | :---: | :--- | :--- |
| `VIS-01` (Highlight chém ngang nhãn trọng số) | **P0** | `fastgraph-tikz-driver.sty` | Phase 1 · Task 1.1 (Z-Order 5 lớp) |
| `VIS-02` (`exam-bw` in chuỗi thô `above:[1]`) | **P0** | `fastgraph-tikz-driver.sty`, `themes` | Phase 1 · Task 1.2 |
| `VIS-03` (`\GraphTikzDrawHull` thiếu cạnh khép kín cuối) | **P0** | `fastgraph-tikz-driver.sty` | Phase 1 · Task 1.3 |
| `VIS-04` (Euler mất bước `(1),(6)` & mất cung lặp `e6`) | **P0** | `fastgraph-tikz-driver.sty` | Phase 1 · Task 1.4 |
| `VIS-05` (`edge-bend=<deg>` bẻ cong mọi cạnh đơn) | **P0** | `fastgraph-tikz-driver.sty` | Phase 1 · Task 1.5 |
| `VIS-06` (Chữ trắng trên pastel & thiếu highlight Ramsey/Extremal) | **P0** | `fastgraph-tikz-themes.code.tex`, `driver` | Phase 1 · Task 1.6 |
| `VIS-07` (`Farey` lệch Ford circles + tia cắt nhãn + cụt `0/1`) | **P0** | `fastgraph-tikz-driver.sty` | Phase 1 · Task 1.7 |
| `VIS-08` (Nền `fgBlueBg` cứng & `DrawGrid` bỏ qua theme) | **P0** | `fastgraph-tikz-themes.code.tex`, `driver` | Phase 1 · Task 1.8 |
| `LAY-01` (Petersen chồng nút ở `width=3.4cm`) | **P1** | `fastgraph-tikz-driver.sty` | Phase 2 · Task 2.1 |
| `LAY-02` (Trọng số 2 đường chéo trùng tại `pos=0.5`) | **P1** | `fastgraph-tikz-driver.sty` | Phase 2 · Task 2.2 |
| `LAY-03` (Nhãn Dijkstra đâm cạnh, thiếu chốt cuối, cắt chân chữ) | **P1** | `fastgraph-tikz-driver.sty` | Phase 2 · Task 2.3 |
| `LAY-04` (Khuyên đè `d=6`, tràn mép canvas, `d=3` vào lòng tam giác) | **P1** | `fastgraph-tikz-driver.sty` | Phase 2 · Task 2.4 |
| `LAY-05` (Đỉnh cô lập `v3` sai cột trong `bipartite`) | **P1** | `src/fastgraph-services.sty` | Phase 2 · Task 2.5 |
| `LAY-06` (Phân số ASCII thô & điểm trong Bao lồi chưa phân biệt) | **P1** | `fastgraph-tikz-driver.sty` | Phase 3 · Task 3.1 & 3.2 |
| `LAY-07` (Font viết tay thiếu dấu Việt & `listings` lỗi UTF-8) | **P1** | `examples/common/fg-example-showcase.sty` | Phase 3 · Task 3.3 |

---

<a id="phan-2"></a>
## Phần 2: Phase 1 (P0) — Khắc phục Dứt điểm 8 Lỗi Hiển thị Nghiêm trọng

### Task 1.1 — Tái cấu trúc Kiến trúc Z-Order 5 Lớp Chuẩn (`VIS-01`)
* **Vấn đề:** Trọng số cạnh được vẽ cùng lúc với lớp cạnh nền nên bị lớp `highlight` vẽ đè lên sau đó.
* **Giải pháp kỹ thuật (`drivers/fastgraph-tikz-driver.sty`):**
  1. Tách hàm vẽ cạnh thành hai giai đoạn tách biệt:
     * `\__fastgraph_tikz_emit_edge_paths:n` — chỉ phát sinh nét `\draw` cho cạnh nền (và cạnh cầu).
     * `\__fastgraph_tikz_emit_weight_labels:n` — chỉ phát sinh các nút trọng số kèm nền `halo` (được lưu vào danh sách tọa độ/đường cong chuẩn từ bước trước hoặc tái sử dụng đúng phép cong `bend` đã tính).
  2. Áp dụng thứ tự Z-Order cố định trong `\fastgraph_tikz_draw:nn` và `\fastgraph_tikz_draw_step:nn`:
     ```
     Lớp 1: Canvas background rectangle (có đệm biên tự động)
     Lớp 2: Base edges + Bridge edges (chỉ nét đường)
     Lớp 3: Highlight edges (đường đi, MST, matching, flow, Euler, extremal, Ramsey)
     Lớp 4: Vertex nodes (đè gọn đầu nối các cạnh)
     Lớp 5: Edge weight labels (với halo) + Euler step numbers + Degree/Dijkstra annotations
     ```
  3. Với chế độ ghép lớp rời (`\GraphTikzEdges` + `\GraphTikzHighlightPath` + `\GraphTikzVertices`): trong `\GraphTikzHighlightPath`, nếu phát hiện lớp cạnh trước đã bật `show-weights`, tự động vẽ lại nhãn trọng số cho riêng các cạnh được tô sáng lên trên nét highlight (hoặc bổ sung tùy chọn `redraw-weights=true` mặc định).

### Task 1.2 — Sửa Lỗi Cú pháp Nhãn `[k]` Trong Chế độ `exam-bw` (`VIS-02`)
* **Vấn đề:** Sinh ra chuỗi chữ thô `above:[1]`, `above:[2]`, `above:[3]` thay vì nhãn `[1]` đặt phía trên đỉnh.
* **Giải pháp kỹ thuật (`drivers/fastgraph-tikz-driver.sty`):**
  * Kiểm tra đoạn sinh `label=` trong `\__fastgraph_tikz_emit_vertices:n` khi `\l__fastgraph_tikz_bw_bool` là `true`:
    * Đổi từ dạng sai (`label={above:[<c>]}` hoặc bọc ngoặc dư) sang cú pháp TikZ chuẩn tuyệt đối:
      ```latex
      label={[font=\scriptsize\bfseries, inner sep=1pt, fill=white, label distance=1pt]90:{[<c>]}}
      ```
      *(Hoặc tốt hơn: dùng góc trống lớn nhất từ Task 2.4 thay cho cố định góc `90` để `[1]`, `[2]`, `[3]` không bao giờ đụng vào cạnh dọc của Petersen!)*

### Task 1.3 — Khép kín Vòng lặp Biên Bao lồi Trong `\GraphTikzDrawHull` (`VIS-03`)
* **Vấn đề:** Thiếu cạnh cuối `hull[h]--hull[1]` trên mọi hình `\GraphTikzDrawHull` (`D--A` và `C--A`).
* **Giải pháp kỹ thuật (`drivers/fastgraph-tikz-driver.sty`):**
  * Trong `\fastgraph_tikz_draw_hull:nn`:
    1. Kiểm tra vòng lặp dựng đa giác bao lồi (`\int_step_inline:nn { \l__hull_count_int }`): sửa điều kiện nối cạnh thứ $h$ nối `hull[h]` về lại `hull[1]` (hoặc ghép toàn bộ đường dẫn khép kín `\draw[...] (fgH-1) -- (fgH-2) -- ... -- (fgH-h) -- cycle;`).
    2. Bổ sung kiểm tra hồi quy trực tiếp vào `tests/` đếm số cạnh bao lồi sinh ra phải bằng đúng `hull_count` (khi `hull_count >= 3`).

### Task 1.4 — Sửa Triệt để Thuật toán Vẽ `number-euler-edges=true` & Cạnh Lặp (`VIS-04`)
* **Vấn đề:** Mất nhãn bước `(1)` và `(6)`, lượt 1 của `e1` không tô đỏ, lượt 2 của `e6` không vẽ cung đứt nét.
* **Giải pháp kỹ thuật (`drivers/fastgraph-tikz-driver.sty`):**
  1. Thay vì lập map ghi đè theo `edge_id`, duyệt tuần tự theo chỉ số bước `s = 1 .. walk_count` đọc trực tiếp bộ tứ `(walk.<s>.edge, walk.<s>.copy, walk.<s>.from, walk.<s>.to)` (lưu ý `copy` bắt đầu từ `0` hoặc `1` — kiểm tra chính xác quy ước của `src/fastgraph-algo-euler.sty`!).
  2. Xây dựng bộ đếm thực tế `\l__euler_seen_<edge>_int` trong lúc duyệt `s = 1 .. walk_count`:
     * Lần xuất hiện thứ 1 của cạnh `e`: vẽ đường thẳng (hoặc cung chính của `e`) bằng `highlight-style` nét liền, đặt nhãn `(<s_1>)` tại `pos=0.45` (nếu có lượt 2) hoặc `pos=0.5` (nếu chỉ đi 1 lần).
     * Lần xuất hiện thứ 2 của cạnh `e`: vẽ cung cong tách biệt (`bend left=24`, nét `dashed` dùng `highlight-style`), đặt nhãn `(<s_2>)` tại `pos=0.55` trên cung đó với nền `halo`.
  3. Bảo đảm $100\%$ các bước từ `(1)` đến `(walk_count)` đều hiển thị rõ ràng, không bước nào bị ghi đè hay nuốt mất.

### Task 1.5 — Thu hẹp Phạm vi `edge-bend=<deg>` Chỉ Cho Đa cạnh & Cặp Cung Ngược (`VIS-05`)
* **Vấn đề:** Truyền `edge-bend=35` uốn cong luôn tất cả các cạnh đơn lẻ gây chồng cắt.
* **Giải pháp kỹ thuật (`drivers/fastgraph-tikz-driver.sty`):**
  1. Trong hàm tính góc uốn `\__fastgraph_tikz_edge_bend:nN`:
     * Đếm tổng số cạnh `k` giữa cặp đầu mút không có thứ tự `{u, v}` (`k = 1` nếu cạnh đơn, `k >= 2` nếu đa cạnh song song hoặc cặp cung ngược chiều `u->v` & `v->u`).
     * Khi `k = 1`: góc uốn **luôn là `0`** (trừ khi người dùng bật tường minh khóa mới `bend-all=true`).
     * Khi `k >= 2`: dùng giá trị `edge-bend` (mặc định `22` độ khi `auto`, hoặc số độ người dùng truyền như `35`) làm bước giãn đối xứng quanh trục nối `u--v`!

### Task 1.6 — Chuẩn hóa Bảng màu Nền tối & Sửa Tô sáng Ramsey / Extremal (`VIS-06`)
* **Giải pháp kỹ thuật (`drivers/fastgraph-tikz-themes.code.tex` & `driver.sty`):**
  1. **Tương phản chữ trên nền tối (`dark-theme`):** Thêm thuộc tính `is_dark = true|false` cho từng theme (`blueprint-dark` và các style kế thừa nó có `is_dark=true`).
     * Khi `is_dark=true`, Palette 8 màu tô đỉnh dùng **8 màu đậm tương phản cao** (`red!65!black`, `blue!65!black`, `teal!70!black`, `orange!75!black`, `violet!65!black`, `cyan!60!black`, `olive!75!black`, `magenta!65!black`) kết hợp `text=white` (hoặc giữ pastel kèm ép `text=black!90` để luôn đạt tỷ lệ tương phản $\ge 7:1$).
     * Khi vẽ cạnh có màu tường minh (`u--v:blue`) trên nền tối (`is_dark=true`), tự động ánh xạ màu tối khó thấy (`blue` $\to$ `cyan!75!white`, `red` $\to$ `red!65!white`) để dễ đọc tuyệt đối.
  2. **Sửa Tô sáng cho `edge-ramsey` (`coloring`):** Khi `mode=edge-ramsey` và `has_monochromatic=true`, đọc danh sách đỉnh `mono_clique` và **tô sáng toàn bộ các cạnh nối giữa 2 đỉnh thuộc `mono_clique`** bằng `highlight-style` (nét vàng dày `2.2pt`) đồng thời tô viền nổi bật cho các đỉnh thuộc `mono_clique`.
  3. **Sửa Tô sáng cho `extremal` (`highlight=extTu`):** Kiểm tra nhánh `extremal` trong `\__fastgraph_tikz_collect_highlight_edges:nn`: đọc `max_clique` (và/hoặc `forbidden_witness`, `max_cut_part1`/`part2`), tự động thu thập toàn bộ các cạnh cảm sinh giữa các đỉnh của `max_clique` để vẽ bằng `highlight-style` (và tô đậm viền đỉnh của clique).

### Task 1.7 — Đồng bộ `\GraphTikzDrawGrid{Farey}` Với 2 Chế độ (`ford-circles` & `ray-fan`) (`VIS-07`)
* **Giải pháp kỹ thuật (`drivers/fastgraph-tikz-driver.sty`):**
  1. Thêm khóa `farey-style = ford-circles | ray-fan` (mặc định `ford-circles` để khớp $100\%$ với `fastgraph-api-reference.md` và `manual-07`, đồng thời giữ lại `ray-fan` cực đẹp cho bài giảng tam giác Farey!).
  2. **Cài đặt `farey-style = ford-circles`:** Vẽ trục hoành $[0, 1]$ co giãn theo `width` (mặc định `8cm`), với mỗi phân số tối giản $p/q \in F_n$ vẽ đường tròn tâm $(p/q,\; 1/(2q^2))$ bán kính $1/(2q^2)$ tiếp xúc trục hoành, gắn nhãn phân số $\frac{p}{q}$ ở dưới trục (với các đường tròn nhỏ $q \ge 4$ tự động đẩy nhãn so le 2 tầng tránh đè nhau).
  3. **Sửa sạch 3 lỗi của `farey-style = ray-fan`:**
     * Gắn `fill=<canvas_bg>, inner sep=1pt` (`halo`) cho mọi nhãn phân số `p/q` để chùm tia không bao giờ cắt nát chữ.
     * Bổ sung nhãn `0/1` dưới điểm `(1,0)` và nới biên đáy khung để điểm `(1,0)` không bị cắt cụt.
     * Thêm vạch chia và nhãn số `1, 2, ..., n` trên hai trục $q$ và $p$.

### Task 1.8 — Cho phép Ghi đè `canvas-bg` Trong Theme & Tích hợp Theme Cho `DrawGrid` (`VIS-08`)
* **Giải pháp kỹ thuật (`fastgraph-tikz-themes.code.tex` & `driver.sty`):**
  1. Bổ sung khóa `bg = <color | none>` vào `\GraphTikzDefineStyle` và `\GraphTikzSet` (lưu riêng trong cấu trúc theme). Khi `chalkboard-edu` khai báo `preset=blueprint-dark, bg=fgChalkBg`, khung nền và `halo` tự động lấy `fgChalkBg` thay vì bị khóa cứng `fgBlueBg`!
  2. Nâng cấp `\GraphTikzDrawGrid` (`grid-tile`): đọc `edge-style` và `bg` của theme hiện hành khi vẽ lưới ô bàn cờ và gạch domino — nhờ đó khi dùng `theme=handwriting-sketch`, lưới bàn cờ và dấu gạch chéo ô khuyết tự động mang nét vẽ tay mực xanh `fg hand line` trên nền giấy `fgPaperCream` đồng bộ $100\%$!

---

<a id="phan-3"></a>
## Phần 3: Phase 2 (P1) — Tối ưu Bố cục, Chống Va chạm & Hoàn thiện Beamer

### Task 2.1 — Tự động Điều chỉnh Kích thước Nút Đỉnh Theo Mật độ (`LAY-01`)
* **Vấn đề:** Ở `width=3.4cm`, `petersen` bị chồng đè 5 đỉnh vòng trong `u1..u5`.
* **Giải pháp kỹ thuật (`drivers/fastgraph-tikz-driver.sty`):**
  * Thêm hàm `\__fastgraph_tikz_auto_clamp_vsize:` chạy ngay sau khi quy đổi tọa độ sang `cm`:
    1. Tính khoảng cách Euclid nhỏ nhất $d_{\min}$ giữa mọi cặp đỉnh phân biệt $(u, v)$ trên giấy (đơn vị `mm`).
    2. Nếu người dùng **không** truyền cứng `vertex-size=` và $\text{vsize}_{\text{theme}} > 0.65 \cdot d_{\min}$: tự động giảm `vertex-size` xuống $\max(3.8\text{mm},\; 0.62 \cdot d_{\min})$ và giảm cỡ chữ nhãn đỉnh tương ứng (`\scriptsize` / `\tiny`).
  * Riêng cho `preset=petersen` trong `src/fastgraph-services.sty`: kiểm tra tỷ lệ bán kính vòng trong $r_{\text{in}} / r_{\text{out}}$ — nâng từ ~`0.45` lên `0.50`–`0.52` để khoảng cách giữa các đỉnh vòng trong rộng thoáng hơn hẳn!
  * Đồng thời dùng `inner sep=0.8pt` và tự nới tối thiểu vòng tròn khi nhãn dài (`r1c1`, `1/2`) để chữ không chạm viền.

### Task 2.2 — Chống Trùng Trọng số Của Hai Đường Chéo Cắt Nhau (`LAY-02`)
* **Vấn đề:** Trong `K4` (`example-08`), hai đường chéo `A--C` (`5`) và `B--D` (`2`) trùng trung điểm tại `pos=0.5`.
* **Giải pháp kỹ thuật (`drivers/fastgraph-tikz-driver.sty`):**
  * Trước khi phát sinh lớp nhãn trọng số (Lớp 5 của Task 1.1), lưu danh sách tọa độ điểm đặt nhãn `(mx_e, my_e)` của các cạnh đã gán vị trí.
  * Khi xét cạnh `e` mới (có `bend=0`): nếu khoảng cách từ `(mx_e, my_e)` tới bất kỳ trung điểm nhãn nào trước đó nhỏ hơn `4.5mm`, tự động dịch vị trí đặt nhãn của cạnh hiện tại sang `pos=0.33` (và nếu vẫn gần, thử `pos=0.67`). Nhờ đó cả số `5` và số `2` trên hai đường chéo của $K_4$ đều hiển thị tách bạch $100\%$!

### Task 2.3 — Hoàn thiện `\GraphTikzDrawStep` cho Dijkstra & Beamer (`LAY-03`)
* **Giải pháp kỹ thuật (`drivers/fastgraph-tikz-driver.sty`):**
  1. **Định vị thông minh nhãn `(d, prev)`:** Dùng hàm tìm góc trống lớn nhất (Task 2.4) để đặt nhãn `(d, prev)` ra phía **ngoài** đỉnh (nhờ đó ở đỉnh dưới `C` của hình thoi, nhãn tự đặt `below` thay vì bị cạnh `B--C` đâm xuyên!).
  2. **Đủ bước chốt đích cuối cùng:** Kiểm tra vòng lặp dựng khung `step=beamer` của Dijkstra — bảo đảm slide cuối cùng (khi đỉnh `end` được cố định hoặc sau bước `settle` cuối) tô sáng trọn vẹn **cả cạnh cuối cùng `C--D`** của đường đi ngắn nhất.
  3. **Cải thiện chú thích đáy bước (`Kruskal`/`Prim`/`BFS`):**
     * Bản địa hóa đẹp mắt theo chuẩn SGK: `Bước 1: Chọn cạnh (Tổng = 1)`, `Bước 4: Loại do tạo chu trình (Tổng = 5)` (hoặc cho tùy chọn `lang=vi|en`).
     * Tăng khoảng đệm đáy `ymin - 9mm` trong `\useasboundingbox` để dòng chú thích không bao giờ bị cắt nửa chữ ở mép dưới slide Beamer.

### Task 2.4 — Thuật toán Quạt Góc Trống Lớn nhất (`Max-Gap Sector`) & Nới Khung Cho Khuyên (`LAY-04`)
* **Giải pháp kỹ thuật (`drivers/fastgraph-tikz-driver.sty`):**
  1. **Hàm `\__fastgraph_tikz_best_label_angle:nN {<v>} \l_angle_fp`:**
     * Thu thập góc phương vị $\theta_1 < \theta_2 < \dots < \theta_k$ của toàn bộ các cạnh gắn với đỉnh `<v>` (tính cả góc mở của khuyên `self-loop` nếu có!).
     * Tìm khoảng góc liên tiếp $\Delta\theta_i = \theta_{i+1} - \theta_i$ lớn nhất (tính xoay vòng $360^\circ$) và đặt hướng nhãn tại chính giữa khoảng trống đó: $\theta^* = \theta_i + \Delta\theta_i / 2$.
     * Ứng dụng đồng loạt cho: `show-degrees` (`d=<deg>`), nhãn `(d, prev)` của Dijkstra, và badge `[k]` của `exam-bw`! Kết quả: `d=6` không bao giờ chui vào khuyên `A--A`, và `d=3` tại `D` của `BrG` tự đặt vào khoảng trống lớn phía trên thay vì vào lòng tam giác `DEF`.
  2. **Mở rộng Bounding Box cho Khuyên & Nhãn ngoài:** Khi tính khung nền `canvas-bg`, cộng thêm biên tự động cho mọi đỉnh có khuyên (`+1.2cm` theo hướng khuyên) và mọi đỉnh có `show-degrees=true` / `show-labels=true` (`+0.7cm`), chấm dứt hoàn toàn lỗi chữ `2` chạm cắt mép khung tối ở `example-04`.

### Task 2.5 — Giữ Đúng Cột Cho Đỉnh Cô lập Trong Bố cục Hai phía (`LAY-05`)
* **Giải pháp kỹ thuật (`src/fastgraph-services.sty`):**
  * Trong bộ bố cục `bipartite`: nếu tên đỉnh bắt đầu bằng `v` (trong khi tập bên trái là `u*`) hoặc có truyền danh sách phân hoạch tường minh, đặt đỉnh cô lập vào đúng cột bên phải (`x = spacing`) thay vì mặc định dồn vào cột trái!

---

<a id="phan-4"></a>
## Phần 4: Phase 3 (P2) — Nâng cấp Đẳng cấp Xuất bản & Khắc phục Bộ Ví dụ

### Task 3.1 — Tùy chọn Định dạng Phân số Cho Trọng số Cạnh (`UPG-01`, `LAY-06`)
* Thêm khóa `weight-fmt = raw | frac` (mặc định `frac` cho toán học đẹp hoặc `raw` nếu muốn nhỏ gọn): khi `weight-fmt=frac`, tự động chuyển trọng số `5/4`, `3/2` thành `$\tfrac{5}{4}$`, `$\tfrac{3}{2}$` ngay trên nhãn cạnh.

### Task 3.2 — Nâng cấp Thẩm mỹ Cho `\GraphTikzDrawHull` & `\GraphTikzDrawGrid` (`UPG-02`, `UPG-03`, `LAY-06`)
* **`\GraphTikzDrawHull`:** Phân biệt trực quan 2 loại điểm — đỉnh bao lồi dùng `vertex-style` tiêu chuẩn, còn các điểm nội địa (`E, F, P`) dùng kích thước nhỏ hơn (`0.72` lần) và màu nhạt hơn (`fill=white, draw=black!55`) để không che khuất đường kính cực đại.
* **`\GraphTikzDrawGrid` (`lattice-polygon`):** Bổ sung tùy chọn `show-axes = true|false` (mặc định `true`) vẽ mũi tên hai trục $Ox, Oy$ kèm mốc số nguyên và chú giải nhỏ gọn dưới hình (`○: biên B`, `●: trong I`).

### Task 3.3 — Nâng cấp `examples/common/fg-example-showcase.sty` & Cập nhật 10 Bộ Ví dụ (`LAY-07`)
1. **Khắc phục Font Viết tay Tiếng Việt (`example-02`):** Đổi thứ tự tìm font viết tay hỗ trợ đầy đủ dấu tiếng Việt Unicode (ưu tiên `Patrick Hand`, `Mali`, `Playpen Sans`, `Segoe Script`, và nếu máy không cài font viết tay có tiếng Việt thì fallback sang phông nghiêng Unicode đầy đủ như `Latin Modern Roman` `\itshape` / `DejaVu Serif` `\itshape` — kiểm tra glyph `ư, ơ, ệ` trước khi chọn để **tuyệt đối không xuất hiện ô vuông `□`**!).
2. **Khắc phục Lỗi Vỡ Tiếng Việt Trong `listings`:** Bổ sung bảng `literate=` đầy đủ toàn bộ bảng chữ cái tiếng Việt UTF-8 (thường & hoa) vào cấu hình `listings` trong `fg-example-showcase.sty` để mọi dòng comment `% ...` trong 10 PDF đều sắc nét, không bị đảo chữ.
3. **Cập nhật `example-10` Thẻ 3:** Trình diễn cả 2 chế độ `farey-style=ford-circles` (đường tròn Ford thực sự!) và `farey-style=ray-fan` (quạt tia lưới $(q,p)$ đã có halo sạch sẽ).

---

<a id="phan-5"></a>
## Phần 5: Phase 4 (QA) — Kiểm thử Hồi quy Tự động & Kiểm duyệt Hình ảnh 10 PDF

### 5.1. Bộ Kiểm thử Tự động Mới (`tests/T-26..T-30` qua `l3build`)
* **`T-26` (Z-Order & `exam-bw` Badges):** Dùng `\fastgraph_driver_capture_begin:` xác minh vị trí lệnh vẽ nhãn trọng số xuất hiện **sau** lệnh vẽ `highlight`; xác minh mã sinh ra của `exam-bw` chứa cú pháp `label={[...]...:{[1]}}` hợp lệ (không chứa chuỗi `above:[1]`).
* **`T-27` (Euler Steps & Convex Hull Closing Edge):** Xác minh Chinese Postman $K_4$ phát sinh đủ cả 8 nhãn `(1)..(8)` và đúng 2 cung nét đứt lặp cho `e1` & `e6`; xác minh `\GraphTikzDrawHull` trên `CH1` ($h=4$) và `CHTri` ($h=3$) đóng đủ cạnh `hull[h]--hull[1]`.
* **`T-28` (`edge-bend`, Dark Theme & Ramsey/Extremal):** Xác minh cạnh đơn có `bend=0` dù truyền `edge-bend=35`; xác minh `bg=` ghi đè được `fgBlueBg`; xác minh `coloring=ramR6` và `highlight=extTu` phát sinh nét tô sáng cho đúng tập cạnh của clique.
* **`T-29` (Farey Dual Mode & Grid Theme):** Xác minh cả `farey-style=ford-circles` và `farey-style=ray-fan` đều sinh mã hợp lệ kèm `halo`; xác minh `\GraphTikzDrawGrid` dùng `edge-style` từ theme.
* **`T-30` (Smart Labels & Auto-Clamp):** Xác minh `petersen` ở `width=3.4cm` tự thu gọn `vertex-size`; xác minh 2 đường chéo `K4` dịch sang `pos=0.33` không trùng `pos=0.5`.

### 5.2. Quy trình Kiểm duyệt Trực quan 10 PDF (`Visual Regression Gate`)
1. Chạy `python examples/build_examples.py` biên dịch lại toàn bộ $10/10$ thư mục ví dụ sang PDF.
2. Render toàn bộ các trang PDF quan trọng sang PNG (300 DPI) và kiểm tra mắt trực tiếp 10 điểm lỗi cũ:
   * `example-01`: Petersen ở `width=3.4cm` tách bạch hoàn toàn.
   * `example-02`: Không còn vệt đỏ chém trọng số; đủ `(1)..(8)` ở $K_4$; không còn ô vuông `□` tiếng Việt; bàn cờ mang nét viết tay.
   * `example-04`: `edge-bend=35` không chồng cắt cạnh đơn; khuyên `A--A` không tràn mép và không đè `d=6`.
   * `example-05`: $K_4$ Chinese Postman có đủ `(1)..(8)` và 2 cung nét đứt `e1, e6`.
   * `example-06`: Không còn chữ `above:[1]`; chữ trên bảng đen đọc rõ 100%; Ramsey & Turán tô sáng rực rỡ clique.
   * `example-08`: Dijkstra có đủ bước chốt `C--D`, nhãn đỉnh `C` nằm phía dưới không bị cạnh đâm, trọng số `5` và `2` trên 2 đường chéo $K_4$ không che nhau, chú thích đáy không bị cắt.
   * `example-09`: Cả 3 hình Bao lồi / Lune / Reuleaux khép kín 100% cạnh `D--A` và `C--A`.
   * `example-10`: Có đủ cả Đường tròn Ford lẫn Quạt tia Farey không bị cắt nhãn.

---

<a id="phan-6"></a>
## Phần 6: Lộ trình Thực thi Theo 4 Sprint & Tiêu chí Nghiệm thu (`DoD`)

### 6.1. Lộ trình Thực thi 4 Sprint

| Sprint | Trọng tâm kỹ thuật | Các mã xử lý | Tiêu chí hoàn thành Sprint |
| :--- | :--- | :--- | :--- |
| **Sprint 1 — Vá P0 Lõi Vẽ & Z-Order** | Task 1.1, 1.2, 1.3, 1.4, 1.5 | `VIS-01` $\to$ `VIS-05` | Hết $100\%$ lỗi đè trọng số, `above:[1]`, thiếu cạnh bao lồi, mất bước Euler và cong cạnh đơn. |
| **Sprint 2 — Vá P0 Theme, Ramsey & Farey** | Task 1.6, 1.7, 1.8 | `VIS-06` $\to$ `VIS-08` | Nền `bg=` ghi đè được, tương phản nền tối rõ nét, Ramsey/Extremal nổi bật, Farey đủ Ford + Ray-fan, Grid ăn theme. |
| **Sprint 3 — Tối ưu Bố cục & Beamer** | Task 2.1 $\to$ 2.5 | `LAY-01` $\to$ `LAY-05` | Petersen gọn ở `3.4cm`, đường chéo $K_4$ tách nhãn, góc trống `Max-Gap`, khuyên không tràn khung, Beamer chốt đủ bước. |
| **Sprint 4 — Nâng cấp Xuất bản & QA Toàn diện** | Task 3.1 $\to$ 3.3 + Phase 4 | `UPG-01`..`03`, `LAY-06`, `LAY-07` | Pass `T-01`..`T-30` trên 3 engine + biên dịch sạch & kiểm duyệt trực quan đạt $10/10$ PDF ví dụ. |

### 6.2. Tiêu chí Nghiệm thu Cuối cùng (`Definition of Done`)

* [ ] Toàn bộ **$8/8$ lỗi P0 (`VIS-01` $\to$ `VIS-08`)** đã được sửa triệt để trong mã nguồn driver và xác minh bằng test tự động.
* [ ] Toàn bộ **$7/7$ điểm yếu P1 (`LAY-01` $\to$ `LAY-07`)** đã được khắc phục, kể cả lỗi hiển thị font tiếng Việt trong `example-02` và `listings`.
* [ ] Bộ kiểm thử `l3build` (`T-01` $\to$ `T-30`) đạt **100% PASS** trên `pdftex`, `xetex`, `luatex` và `qa/lint_dag.py` báo `0` vi phạm.
* [ ] Toàn bộ **$10/10$ tệp PDF** trong `examples/` biên dịch sạch `0` lỗi và vượt qua bước kiểm duyệt trực quan (Visual QA) không còn bất kỳ lỗi đè chữ, thiếu nét hay tràn khung nào.