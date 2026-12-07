# KẾ HOẠCH BIÊN SOẠN BỘ TÀI LIỆU HƯỚNG DẪN SỬ DỤNG (`plan-003`)

## Xây Dựng Bộ Manual Người Dùng Toàn Diện Cho Gói LaTeX `fastgraph` (`v2.0.0`)

* **Mã kế hoạch:** `plan-003`
* **Ngày lập:** `2026-11-22`
* **Tài liệu nguồn đối chiếu (SSOT):** `fastgraph-api-reference.md` (`fastgraph` `v2.0.0`, phát hành `2026-11-22`)
* **Thư mục đầu ra mục tiêu:** `manuals/`
* **Quy tắc đặt tên bắt buộc:** `manuals/manual-<STT>_2026-11-22_<noi-dung>.md` (cùng tệp điều hướng tổng `manuals/README.md`)
* **Độ phủ cam kết:** **$100\%$ bề mặt API người dùng** — đầy đủ **$43 / 43$ lệnh LaTeX2e**, **$11$ họ đồ thị mẫu (`preset`)**, **$8+$ chế độ bố cục (`layout`)**, **$20$ lược đồ Payload (`kind`)**, **$5$ chủ đề TikZ (`theme`)**, **$11$ màu dựng sẵn**, **$27$ mã lỗi `l3msg`** và **$13$ bẫy thường gặp**.

---

## MỤC LỤC KẾ HOẠCH

1. [Triết lý Biên soạn & Chuẩn Mực Trình bày Sư phạm](#phan-1)
2. [Kiến trúc Bộ 8 Tập Manual & Quy ước Đặt tên Tệp](#phan-2)
3. [Ma trận Độ phủ $100\%$ Toàn bộ $43$ Lệnh Công khai](#phan-3)
4. [Đề cương Chi tiết Từng Tập Manual (`manual-01` đến `manual-08`)](#phan-4)
5. [Khuôn mẫu Bắt buộc Cho Mỗi Lệnh & Mỗi Ví dụ MWE](#phan-5)
6. [Quy trình Kiểm chứng Kỹ thuật & Biên dịch Đa Engine (`QA Gate`)](#phan-6)
7. [Lộ trình Thực thi Theo Sprint & Tiêu chí Nghiệm thu (`DoD`)](#phan-7)

---

<a id="phan-1"></a>
## Phần 1: Triết lý Biên soạn & Chuẩn Mực Trình bày Sư phạm

Khác với tài liệu `fastgraph-api-reference.md` (vốn mang tính từ điển kỹ thuật kiêm đặc tả `expl3`), bộ tài liệu trong thư mục `manuals/` được thiết kế riêng cho **người dùng cuối** (giáo viên Toán THPT, học sinh chuyên Toán, tác giả đề thi và bài giảng LaTeX) dựa trên **5 nguyên tắc vàng**:

1. **Tường lửa Khán giả Tuyệt đối (Zero `expl3` Noise):**
   * Tuyệt đối **không** đưa tên hàm nội bộ (`\fastgraph_*`, `\__fastgraph_*`), ký hiệu chữ ký `:nn` / `:nnN`, hay thuật ngữ lưu trữ `prop`/`tl`/`clist` vào thân bài hướng dẫn.
   * Mọi khái niệm kỹ thuật (như *Lazy Cache*, *Fail-Before-Commit*, *Dual-Entry*, *Smart Context*) đều được giải thích bằng ngôn ngữ trực quan, gắn liền với ví dụ thực tế của người soạn văn bản LaTeX.
2. **Học Theo Cấp độ Tăng tiến (Progressive Disclosure — Từ 30 giây đến Chuyên sâu):**
   * Mỗi lệnh luôn mở đầu bằng **cú pháp tối giản nhất (1–2 dòng)** dùng được ngay, sau đó mới giải thích bảng tùy chọn mở rộng và các tình huống nâng cao.
   * Người đọc có thể nhảy thẳng tới đúng tập manual mình cần (ví dụ giáo viên lớp 11 chỉ cần `manual-01` + `manual-03` + `manual-06` + `manual-07`) mà không phải đọc hết cả bộ.
3. **Mọi Lệnh Đều Có Ví dụ Tự chạy (Copy–Paste Ready MWE):**
   * $100\%$ lệnh trong $43$ lệnh đều có ít nhất $1$ ví dụ LaTeX độc lập hoàn chỉnh (`\documentclass` đến `\end{document}`), kèm ghi chú **kết quả hiển thị dự kiến trên PDF** và lưu ý tương thích đa engine (`pdflatex` dùng `T5`, `xelatex`/`lualatex` dùng `fontspec`).
4. **Cảnh báo Sớm Các Bẫy Thực tế (Proactive Pitfall Callouts):**
   * Lồng ghép trực tiếp $13$ bẫy thực tế từ Mục 8 của `fastgraph-api-reference.md` ngay tại đúng lệnh liên quan bằng hộp cảnh báo (`> [!WARNING]`, `> [!TIP]`): ví dụ bọc `{...}` quanh `preset={bipartite:2,3}`, không bọc `$ ... $` quanh `\GraphPrintMatrix`, phân biệt `\GraphVal` không tự warm Lazy Cache, bật `trace=true` trước khi in bảng vết, và giới hạn `calipers=true` của `\GraphConvexHull` ở `v2.0.0`.
5. **Trung thực $100\%$ Với Mã nguồn `v2.0.0` (Zero Hallucination):**
   * Không tự thêm tùy chọn nạp gói `\usepackage[...]{fastgraph}` (vì `v2.0.0` không có tùy chọn nạp gói).
   * Ghi rõ các lệnh Dual-Entry (`\Cmd{id}[...]` và `\Cmd[id=..., ...]`) tách biệt với nhóm $9$ lệnh TikZ bắt buộc `{id}` ở vị trí đầu (`\GraphTikzDraw{G}[...]`) và `\GraphTikzSet[...]` không nhận `{}`.

---

<a id="phan-2"></a>
## Phần 2: Kiến trúc Bộ 8 Tập Manual & Quy ước Đặt tên Tệp

Bộ tài liệu được tổ chức thành **01 tệp Mục lục Điều hướng Tổng (`manuals/README.md`)** và **08 tập Manual chuyên đề** nối tiếp theo luồng tư duy tự nhiên từ làm quen $\to$ dựng hình $\to$ thuật toán phổ thông $\to$ thuật toán Olympic $\to$ hình học lưới $\to$ bảng & đề thi $\to$ đồ họa TikZ $\to$ xử lý lỗi:

```
manuals/
├── README.md                                                                 # Bản đồ toàn bộ 8 tập manual, lộ trình đọc theo vai trò & chỉ mục 43 lệnh
├── manual-01_2026-11-22_khoi-dong-nhanh-va-quy-tac-su-dung.md               # Tập 1: Cài đặt, Engine, Preamble, 3 Quy tắc vàng & Khái niệm nền tảng
├── manual-02_2026-11-22_khoi-tao-bien-doi-phan-tich-va-truy-xuat-do-thi.md  # Tập 2: 8 lệnh Lõi, Phân tích, Đại số & Truy xuất Dot-Notation
├── manual-03_2026-11-22_thuat-toan-do-thi-co-ban-chuyen-de-11-3.md          # Tập 3: 6 lệnh Thuật toán Chuyên đề 11.3 GDPT 2018
├── manual-04_2026-11-22_thuat-toan-do-thi-nang-cao-va-olympic.md            # Tập 4: 5 lệnh Thuật toán Nâng cao & Đội tuyển VMO/IMO
├── manual-05_2026-11-22_hinh-hoc-roi-rac-luoi-nguyen-va-lat-gach.md         # Tập 5: 5 lệnh Hình học Rời rạc, Bao lồi, Pick–Ehrhart, Farey & Lát gạch
├── manual-06_2026-11-22_trinh-bay-bang-loi-giai-sgk-va-khao-thi-thpt-2025.md# Tập 6: 8 lệnh Bảng SGK, Chứng minh & Đề thi THPT 2025+
├── manual-07_2026-11-22_do-hoa-tikz-he-thong-theme-va-trinh-chieu-beamer.md # Tập 7: 11 lệnh Đồ họa TikZ, 5 Theme Preset & Overlay Beamer
└── manual-08_2026-11-22_xu-ly-loi-bay-thuong-gap-va-tra-cuu-nhanh.md        # Tập 8: 27 Mã lỗi, 13 Bẫy thường gặp, Tra cứu Payload & 4 Kịch bản Tổng hợp
```

### Lộ trình Đọc Nhanh Theo Nhóm Đối tượng (đưa vào `manuals/README.md`)

| Vai trò Người dùng | Lộ trình Đọc Đề xuất |
| :--- | :--- |
| **Giáo viên Toán THPT (Chuyên đề 11.3 & Đề thi 2025+)** | `manual-01` $\to$ `manual-02` (mục `\GraphNew`, `\GraphPrint`) $\to$ `manual-03` $\to$ `manual-06` $\to$ `manual-07` |
| **Huấn luyện viên & Học sinh Đội tuyển VMO / TST / IMO** | `manual-01` $\to$ `manual-02` $\to$ `manual-04` $\to$ `manual-05` $\to$ `manual-07` (mục Hull/Grid/Tree) |
| **Tác giả Slide Bài giảng Beamer / Sách Chuyên khảo** | `manual-01` $\to$ `manual-06` $\to$ `manual-07` (Theme 3 tầng, `step=beamer`, ghép lớp) $\to$ `manual-08` |

---

<a id="phan-3"></a>
## Phần 3: Ma trận Độ phủ $100\%$ Toàn bộ $43$ Lệnh Công khai

Bảng dưới đây khóa chặt phân bổ $43 / 43$ lệnh vào đúng $6$ tập chuyên môn (`manual-02` đến `manual-07`), bảo đảm **$0$ lệnh bị bỏ sót** và **$0$ lệnh bị hướng dẫn rời rạc**:

| Tập Manual | Số lệnh | Danh sách Lệnh Phủ Toàn diện | Chuyên đề / Đối tượng Phụ trợ Kèm theo |
| :--- | :---: | :--- | :--- |
| **`manual-01`** | *(Nền tảng)* | *(Ví dụ nhập môn với `\GraphNew`, `\GraphDijkstra`, `\GraphPrint`, `\GraphTikzDraw`)* | 3 mẫu Preamble (`pdflatex`/`xelatex`/`lualatex`), nạp lẻ không TikZ, 8 từ khóa cấm, Lazy Cache, Fail-Before-Commit |
| **`manual-02`** | **8** | `\GraphNew`, `\GraphTransform`, `\GraphFromPrufer`, `\GraphAnalyze`, `\GraphAlgebra`, `\GraphVal`, `\GraphPrint`, `\GraphGet` | 11 `preset`, 9 `layout`, 8 phép `op`, 9 nhóm Lazy Cache, Havel–Hakimi, 9 chế độ `fmt`, 14 macro bị cấm ghi đè |
| **`manual-03`** | **6** | `\GraphTraverse`, `\GraphDijkstra`, `\GraphFloydWarshall`, `\GraphEuler`, `\GraphHamilton`, `\GraphMST` | BFS/DFS, trọng số âm & chu trình âm, Fleury vs Hierholzer, Người đưa thư Trung Hoa, Dirac/Ore/TSP, Kruskal DSU vs Prim Heap |
| **`manual-04`** | **5** | `\GraphMatching`, `\GraphFlow`, `\GraphColoring`, `\GraphExtremal`, `\GraphTournament` | Phủ đỉnh Kőnig & nhân chứng Hall, Menger đỉnh/cạnh, DSATUR/Exact/Kempe 5-màu/Ramsey, Turán/Zarankiewicz/Max-Cut, Landau/Rédei/Camion/2-Kings |
| **`manual-05`** | **5** | `\GraphFromPoints`, `\GraphConvexHull`, `\GraphLatticePolygon`, `\GraphFarey`, `\GraphGridTile` | 5 chế độ dựng từ điểm, Graham/Jarvis/Calipers/Jung/Lune/Reuleaux, Pick–Ehrhart–Minkowski, Farey/Stern–Brocot/Frobenius, Caro/Cyclotomic/Domino/L-tromino |
| **`manual-06`** | **8** | `\GraphPrintDegreeTable`, `\GraphPrintMatrix`, `\GraphPrintTraceTable`, `\GraphExplainEuler`, `\GraphPrintProofBox`, `\GraphBuildTrueFalse`, `\GraphPrintTrueFalseItems`, `\GraphFormatShortAnswer` | 6 loại ma trận, 9 loại bảng vết, 5 loại hộp chứng minh (`vi`/`en`), phân mức THPT `NB`/`TH`/`VD`/`VDC`, quy chuẩn 4 ô ký tự |
| **`manual-07`** | **11** | `\GraphTikzSet`, `\GraphTikzDefineStyle`, `\GraphTikzDraw`, `\GraphTikzEdges`, `\GraphTikzHighlightPath`, `\GraphTikzVertices`, `\GraphTikzDrawStep`, `\GraphTikzDrawTree`, `\GraphTikzDrawHull`, `\GraphTikzDrawGrid`, `\GraphTikzExportCoords` | Style 3 tầng, 5 Preset, 11 màu RGB, Palette 8 màu + B&W badges, Smart Context, điểm neo `fgV-<v>`, Beamer overlay & fallback `article`, tọa độ $> 50$ |
| **`manual-08`** | *(Tổng hợp)* | *(Đối chiếu toàn bộ $43$ lệnh)* | Từ điển 27 mã lỗi `l3msg` (Sai $\to$ Đúng), 13 bẫy thường gặp, Bảng tra nhanh 20 loại Payload (`kind`), 4 kịch bản End-to-End |
| **TỔNG CỘNG** | **$43 / 43$** | **Độ phủ $100\%$ lệnh công khai trong `fastgraph` `v2.0.0`** | **Độ phủ $100\%$ Preset, Theme, Payload & Mã lỗi** |

---

<a id="phan-4"></a>
## Phần 4: Đề cương Chi tiết Từng Tập Manual (`manual-01` đến `manual-08`)

### Tập 1 — `manuals/manual-01_2026-11-22_khoi-dong-nhanh-va-quy-tac-su-dung.md`
* **Mục tiêu:** Giúp người chưa từng dùng `fastgraph` biên dịch thành công tài liệu đầu tiên trong $5$ phút và hiểu đúng tư duy của gói.
* **Cấu trúc chi tiết:**
  1. **Giới thiệu ngắn & Yêu cầu hệ thống:** `fastgraph` `v2.0.0` chạy thuần TeX (không cần `--shell-escape`, không phụ thuộc Lua, không có tùy chọn trong `\usepackage[...]{fastgraph}`).
  2. **Chọn Engine & 3 Mẫu Preamble Copy–Paste:**
     * Mẫu 1: `LuaLaTeX` / `XeLaTeX` (khuyến nghị cho tiếng Việt Unicode với `fontspec`).
     * Mẫu 2: Đa engine tự động (`iftex` + `T5` cho `pdfLaTeX`).
     * Mẫu 3: Nạp nhẹ không TikZ (chỉ nạp `fastgraph-core`, các gói thuật toán cần dùng, `fastgraph-table-driver` và `fastgraph-exam`).
  3. **Bài thực hành 60 giây đầu tiên:** 1 ví dụ $10$ dòng hoàn chỉnh: tạo đồ thị $\to$ chạy Dijkstra $\to$ in khoảng cách & đường đi $\to$ vẽ đồ thị tô sáng + bảng vết.
  4. **Năm quy tắc cốt lõi giúp không bao giờ viết lỗi:**
     * *Quy tắc 1 — Hai cách gọi tương đương (Dual-Entry):* `\GraphNew{G}[...]` và `\GraphNew[id=G, ...]` (lưu ý ngoại lệ: $9$ lệnh vẽ TikZ luôn đặt `{G}` trước, còn `\GraphTikzSet[...]` không có `{}`).
     * *Quy tắc 2 — Đặt tên ID & 8 từ khóa cấm:* Chỉ dùng `[A-Za-z][A-Za-z0-9_-]*`, cấm ghi đè ID cũ (đối tượng bất biến), cấm đặt tên trùng `na`, `inf`, `-inf`, `true`, `false`, `auto`, `all`, `none`.
     * *Quy tắc 3 — Bọc `{...}` khi giá trị có dấu phẩy:* Minh họa lỗi hay gặp nhất (`preset=bipartite:2,3` sai $\to$ `preset={bipartite:2,3}` đúng).
     * *Quy tắc 4 — Giao dịch an toàn (Fail-Before-Commit) & Khớp đồ thị (`UID`):* Giải thích vì sao kết quả của đồ thị `G1` không thể dùng để tô sáng trên `G2`.
     * *Quy tắc 5 — Hiểu đúng về Lazy Cache:* Bậc đỉnh có ngay; 8 nhóm còn lại tự tính khi gọi `\GraphAnalyze`, `\GraphPrint`, `\GraphGet` — riêng `\GraphVal` không tự tính.

---

### Tập 2 — `manuals/manual-02_2026-11-22_khoi-tao-bien-doi-phan-tich-va-truy-xuat-do-thi.md`
* **Mục tiêu:** Làm chủ hoàn toàn việc đưa mọi loại đồ thị vào LaTeX, biến đổi, phân tích đại số và lấy bất kỳ con số nào chèn vào văn bản.
* **Cấu trúc chi tiết:**
  1. **Phần A — Khởi tạo Đồ thị (`\GraphNew`):**
     * $4$ nguồn nhập cấu trúc (chỉ chọn tối đa $1$): `edges` (hướng dẫn chi tiết `A--B`, `A->B`, trọng số phân số `A--B/3/2`, màu cạnh `A--B/5:red`, khuyên & cạnh song song với `multigraph=true`), `adj-matrix`, `weight-matrix` (`inf` là không có cạnh), và **Bảng trực quan toàn bộ $11$ `preset`** (kèm cú pháp ngoặc nhọn chuẩn).
     * Gán tọa độ ghim `A/(0,0)`, nhãn tiếng Việt/công thức `labels={A=$x_1$}`, và hướng dẫn chọn **9 chế độ `layout`** (`auto`, `custom`, `circle`, `polygon`, `line`, `grid`, `bipartite`, `tree`, `planar`, `spring`) kèm `radius`, `spacing`, `seed`.
  2. **Phần B — Biến đổi Đồ thị & Cây Prüfer (`\GraphTransform`, `\GraphFromPrufer`):**
     * Hướng dẫn trực quan từng phép trong $8$ phép `op` (`complement`, `induced`, `remove-vertices`, `remove-edges`, `subdivide`, `contract`, `closure`, `dual`), kèm ví dụ minh họa `subdivide` và bao đóng Bondy–Chvátal `closure`.
     * Dựng cây từ Mã Prüfer (`code={1,1,4}`, trường hợp `code={}` cho $K_2$, `label-prefix`, `trace=true`, `trace-into`).
  3. **Phần C — Phân tích Cấu trúc & Đại số Ma trận (`\GraphAnalyze`, `\GraphAlgebra`):**
     * Chế độ $1$ của `\GraphAnalyze`: Giải thích tường minh từng nhóm trong $9$ nhóm `fields` (cách dùng để làm ấm Lazy Cache trước `\GraphVal`, kiểm tra tính phẳng Kuratowski, tính số cây khung Kirchhoff $\tau(G)$).
     * Chế độ $2$ của `\GraphAnalyze`: Kiểm định dãy bậc đồ thị đơn **Havel–Hakimi** (`degree-sequence={3,3,2,2,2}, into=hh1`) — nhấn mạnh không truyền ID đồ thị.
     * `\GraphAlgebra`: Lũy thừa $A^k$, đếm tam giác $\operatorname{Tr}(A^3)/6$, góc $K_{1,2}$, kiểm định Đồ thị Tình bạn (`windmill:2`), Laplacian và ước lượng phổ (`spectrum=true` chạy Jacobi — giải thích rõ lưu ý về cờ boolean của `v2.0.0`).
  4. **Phần D — Bộ Ba Truy xuất Dữ liệu (`\GraphVal`, `\GraphPrint`, `\GraphGet`):**
     * Bảng so sánh trực diện 3 lệnh (*Khi nào dùng lệnh nào?*).
     * `\GraphVal`: Dùng trong `\inteval`, `\fpeval`, `\edef`, dạng `[id=G.deg.A]`, cảnh báo `na` nếu chưa warm Lazy Cache.
     * `\GraphPrint`: Bảng minh họa đầy đủ $9$ chế độ `fmt` (`auto`, `raw`, `math`, `frac`, `dec`, `path`, `list`, `matrix`, `bool`) và lưu ý nạp `amsmath` cho `fmt=matrix`.
     * `\GraphGet`: Lưu biến cục bộ bằng `into=\myVal` và danh sách $14$ macro hệ thống được bảo vệ không cho ghi đè.

---

### Tập 3 — `manuals/manual-03_2026-11-22_thuat-toan-do-thi-co-ban-chuyen-de-11-3.md`
* **Mục tiêu:** Cung cấp hướng dẫn thực hành đầy đủ, bám sát $100\%$ Chuyên đề $11.3$ GDPT 2018 cho $6$ lệnh thuật toán cốt lõi.
* **Cấu trúc chi tiết:**
  1. **Duyệt đồ thị BFS & DFS (`\GraphTraverse`):** Phân biệt `method=bfs|dfs`, `scope=component|all`, đọc thứ tự thăm `order`, cây duyệt `tree_edges`, độ sâu `depth.<v>`, phát hiện chu trình `has_cycle`.
  2. **Đường đi ngắn nhất từ 1 nguồn (`\GraphDijkstra`):** Có `end=` vs không có `end=` (truy vấn `dist.<v>`, `path_to.<v>`), xử lý đích không tới được (`status=unreachable`, `distance=inf`), lưu ý cấm trọng số âm.
  3. **Đường đi ngắn nhất mọi cặp (`\GraphFloydWarshall`):** Hỗ trợ trọng số âm, phát hiện chu trình âm (`status=negative-cycle`, `has_negative_cycle=true`, `-inf`), trích xuất `diameter`, `radius`, `centers`.
  4. **Chu trình/Đường đi Euler & Người đưa thư Trung Hoa (`\GraphEuler`):** Phân biệt `hierholzer` vs `fleury` (chỉ vô hướng), hiểu các mã `status` & `reason`, bật `chinese-postman=true` (kèm `odd-limit`, `base_weight`, `extra_weight`, `duplicate_edges`, `walk.<i>.*`).
  5. **Chu trình/Đường đi Hamilton, Đường đi dài nhất & TSP (`\GraphHamilton`):** 3 chế độ `type=circuit|path|longest-path`, tối ưu TSP `optimize=min-weight|max-weight`, kiểm tra điều kiện đủ Dirac & Ore (`check-criteria`), quản lý ngân sách `vertex-limit` ($12$) và `search-limit` ($200000$) + kiểm tra `status=limit-exceeded`.
  6. **Cây khung & Rừng khung nhỏ nhất (`\GraphMST`):** So sánh `kruskal` (DSU) vs `prim` (`start=`), `mode=min|max`, bật `forest=true` cho đồ thị rời nhau, kiểm tra `status=tree|forest|disconnected|empty`.

---

### Tập 4 — `manuals/manual-04_2026-11-22_thuat-toan-do-thi-nang-cao-va-olympic.md`
* **Mục tiêu:** Hướng dẫn chuyên sâu $5$ lệnh phục vụ bồi dưỡng học sinh giỏi VMO, TST, IMO và Lý thuyết Đồ thị nâng cao.
* **Cấu trúc chi tiết:**
  1. **Cặp ghép hai phía, Phủ đỉnh Kőnig & Chứng nhân Hall (`\GraphMatching`):** Tự phân hoạch 2 màu vs chỉ định `left`/`right`, đọc `size`, `matching_edges`, `vertex_cover`, và khai thác trường hợp không ghép đủ (`hall_satisfied=false` $\to$ trích xuất `hall_witness`, `hall_neighbors`, `hall_defect`).
  2. **Luồng cực đại & Định lý Menger (`\GraphFlow`):** 3 chế độ `mode=max-flow`, `edge-disjoint`, `vertex-disjoint`; đọc `max_flow`, `min_cut`, `path_count`, `disjoint_paths` (lưu ý dấu `;` ngăn cách nhiều đường đi); lưu ý dung lượng không âm.
  3. **Tô màu Đỉnh, 5-Màu Đồ thị Phẳng & Ramsey Cạnh (`\GraphColoring`):**
     * `mode=vertex`: chọn `greedy`, `dsatur`, hay `exact` tìm $\chi(G)$ kèm `max-colors` và `search-limit`.
     * `mode=planar-5color`: minh họa thuật toán khử bậc $\le 5$ và ghi vết hoán đổi Chuỗi Kempe (`kempe-swap`).
     * `mode=edge-ramsey`: khai báo màu cạnh `u--v:red` / `u--v:blue` và dò clique đơn sắc $R(s,t)$ với `ramsey-target={3,3}`.
  4. **Lý thuyết Đồ thị Cực trị (`\GraphExtremal`):** Tìm `omega`/`max_clique` và `alpha`/`max_independent`; kiểm tra đồ thị con cấm `forbidden=K3|K4|C4|none` đối chiếu `mantel_bound`, `turan_bound`, `zarankiewicz_bound`; tìm phân hoạch `max-cut=true` (lưu ý chuyển tự động sang local search khi $n > 16$).
  5. **Đồ thị Giải đấu (`\GraphTournament`):** Chế độ $1$ kiểm định dãy điểm Landau độc lập (`score-sequence={2,2,1,1}` — không truyền ID đồ thị); Chế độ $2$ phân tích giải đấu có hướng (`preset=tournament:5`) tìm đường Rédei, chu trình Camion, 2-Kings và bộ ba chu trình.

---

### Tập 5 — `manuals/manual-05_2026-11-22_hinh-hoc-roi-rac-luoi-nguyen-va-lat-gach.md`
* **Mục tiêu:** Hướng dẫn trọn bộ $5$ lệnh cầu nối giữa Lý thuyết Đồ thị và Hình học Tổ hợp, Đa giác nguyên, Số học Farey và Bài toán Lát gạch.
* **Cấu trúc chi tiết:**
  1. **Dựng đồ thị từ tập điểm phẳng (`\GraphFromPoints`):** Hướng dẫn nhập `points={A/(0,0), B/(3/2,4), ...}`, $5$ chế độ `mode` (`diameter`, `unit-distance`, `threshold`, `convex-hull`, `triangulation`), chỉnh `threshold` và `tol`; lưu ý đối tượng sinh ra là `kind=graph` hoàn chỉnh có tọa độ ghim sẵn.
  2. **Bao lồi & Các cấu trúc Hình học Cực trị (`\GraphConvexHull`):** `graham` vs `jarvis`, bật `calipers=true`, `jung=true`, `lune=true`, `reuleaux=true`, đọc `hull_vertices`, `diameter_sq`, `antipodal_pairs`, tâm/bán kính Jung. **Bắt buộc có hộp cảnh báo rõ về hạn chế `calipers=true` ở `v2.0.0`** và cách đặt thứ tự đỉnh bao lồi để tránh lỗi.
  3. **Đa giác nguyên $\mathbb{Z}^2$, Định lý Pick & Ehrhart (`\GraphLatticePolygon`):** Nhập `vertices={(0,0),(4,0),(4,3),(0,3)}` (không cần tên đỉnh), đọc $S, B, I$, đa thức Ehrhart $L_P(t)$, danh sách điểm biên/trong (lưu ý ngưỡng $2000$/$4000$) và kiểm tra Định lý Minkowski (`minkowski-check=true`).
  4. **Dãy Farey, Cây Stern–Brocot & Đồng xu Frobenius (`\GraphFarey`):** 3 chế độ loại trừ lẫn nhau (chỉ chọn đúng $1$): `order=5`, `stern-brocot-depth=3` (kết nối thẳng sang `\GraphTikzDrawTree`), và `frobenius={6,11}` ($g(a,b) = ab-a-b$).
  5. **Lát gạch Bàn cờ Khuyết Ô (`\GraphGridTile`):** Nhập `rows`, `cols`, `holes={(1,1),(4,4)}` (nhớ bọc `{...}`!), chọn gạch `1x2`, `1x<k>`, `L-tromino`, giải thích $4$ chế độ `invariant` (`auto`, `chessboard`, `complex-roots`, `none`), đọc `tileable` (`true`/`false`/`unknown`), `reason`, `tiling_edges` và `hall_witness`.

---

### Tập 6 — `manuals/manual-06_2026-11-22_trinh-bay-bang-loi-giai-sgk-va-khao-thi-thpt-2025.md`
* **Mục tiêu:** Hướng dẫn giáo viên soạn nhanh bảng biểu, lời giải tự luận SGK và đề thi Trắc nghiệm THPT cấu trúc 2025+ chỉ bằng 1–2 dòng lệnh.
* **Cấu trúc chi tiết:**
  1. **Bảng Bậc đỉnh & Ma trận Đồ thị (`\GraphPrintDegreeTable`, `\GraphPrintMatrix`):**
     * Tùy chỉnh `orientation`, `handshake`, `highlight-odd`, `style`.
     * Bảng ánh xạ $6$ loại `type` của `\GraphPrintMatrix` (`adj`, `weight`, `inc`, `laplacian` nhận `graph`; `dist` nhận `floyd-warshall`; `power` nhận `algebra`) và $3$ kiểu `delimiters` (`paren`, `bracket`, `table`).
     * **Cảnh báo nổi bật:** `\GraphPrintMatrix` tự động mở chế độ toán nội dòng `$ ... $` cho `paren`/`bracket` $\to$ **không** đặt trong `\[...\]` hoặc `$...$`, và nhớ nạp `amsmath`.
  2. **Bảng Vết Thuật toán Từng bước (`\GraphPrintTraceTable`):**
     * Quy tắc bắt buộc bật `trace=true` khi chạy solver.
     * Hướng dẫn dùng cho tất cả $9$ loại kết quả (`dijkstra`, `mst`, `euler`, `traversal`, `floyd-warshall`, `hamilton`, `coloring`, `matching`, `flow`), chọn đoạn bước `from`/`to`, `detail=full|compact`, `highlight-fixed`, `page-breaks`.
  3. **Lời giải Văn xuôi & Hộp Chứng minh (`\GraphExplainEuler`, `\GraphPrintProofBox`):**
     * Xuất lời giải tiếng Việt cho Euler & Người đưa thư (`show-walk`, `show-postman`).
     * Hộp chứng minh tự động cho $5$ loại đối tượng (`matching`, `graph`, `lattice-polygon`, `grid-tile`, `extremal`) với `style=textbook|olympiad`, `show-formula`, `lang=vi|en`.
  4. **Hệ thống Khảo thí THPT 2025+ (`\GraphBuildTrueFalse`, `\GraphPrintTrueFalseItems`, `\GraphFormatShortAnswer`):**
     * Sinh bộ $4$ ý Đúng/Sai (`NB`, `TH`, `VD`, `VDC`) tái lập theo `seed`, lưu ý không dùng `result` có trạng thái `limit-exceeded`/`heuristic-failed`.
     * Dàn trang đề học sinh (`mode=student`), đáp án (`mode=key`) và lời giải (`mode=solution`) dạng $1$ cột hoặc $2$ cột (`layout=2col`, `show-levels`).
     * Chuẩn hóa Trả lời ngắn $\le 4$ ô ký tự: dùng đường dẫn `{id.prop}` hay `value=`, phân biệt `decimals=auto` vs `decimals=0..3` với phân số tuần hoàn như `1/3`, chọn `decimal-mark=comma|dot`, xuất vào macro `into=\ans` (lưu ý $15$ tên macro bị cấm).

---

### Tập 7 — `manuals/manual-07_2026-11-22_do-hoa-tikz-he-thong-theme-va-trinh-chieu-beamer.md`
* **Mục tiêu:** Hướng dẫn làm chủ hoàn toàn tầng đồ họa TikZ — từ vẽ 1 chạm, đổi chủ đề 3 tầng, chồng lớp tùy biến cho đến trình chiếu Beamer và vẽ hình học rời rạc.
* **Cấu trúc chi tiết:**
  1. **Hệ thống Theme Engine 3 Tầng (`\GraphTikzSet`, `\GraphTikzDefineStyle`):**
     * Sơ đồ trực quan thứ tự ưu tiên: **Tầng 1 (5 Preset)** $\to$ **Tầng 2 (`\GraphTikzSet` cục bộ nhóm TeX / `\GraphTikzDefineStyle` toàn tài liệu)** $\to$ **Tầng 3 (khóa cục bộ trên lệnh vẽ)**.
     * Bảng so sánh chi tiết $5$ Preset (`sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`), $11$ màu RGB dựng sẵn (`fgModern*`, `fgBlue*`) và Palette $8$ màu đỉnh (nhấn mạnh chế độ đơn sắc viền + badge `[c]` của `exam-bw` rất hữu ích khi in photocopy đề thi!).
  2. **Vẽ Đồ thị Một chạm (`\GraphTikzDraw`):**
     * Nhắc lại cú pháp vị trí `{<graph-id>}[...]`; giải thích `context=auto|standalone|embedded`, co giãn `width`/`scale`, tách đa cạnh `edge-bend`, `show-weights` (halo che nét), `show-degrees`, `show-bridges`.
     * Tích hợp tô sáng `highlight=` cho $9$ loại thuật toán, dùng `source`/`target` cho Dijkstra & Floyd–Warshall, `coloring=`, đánh số bước `number-euler-edges=true` (cạnh lặp `copy=2` tự tách nét đứt), và cắt bước `step=all|<k>|beamer`.
  3. **Kỹ thuật Ghép Lớp Tùy biến (`\GraphTikzEdges`, `\GraphTikzHighlightPath`, `\GraphTikzVertices`, `\GraphTikzExportCoords`):**
     * Quy tắc đặt trong `\begin{tikzpicture}...\end{tikzpicture}` với cùng thông số `width` và `scale`.
     * Cách tận dụng điểm neo có sẵn `(fgV-<v>)` hoặc xuất tọa độ tùy biến bằng `\GraphTikzExportCoords{G}[prefix=pt-, width=...]` để vẽ thêm chú thích, đường cong hoặc khoanh vùng bằng lệnh TikZ thuần (kể cả khi tọa độ gốc $> 50$ đã bị tự động tịnh tiến/co giãn).
  4. **Trình chiếu Lũy tiến & Beamer (`\GraphTikzDrawStep`):**
     * Vẽ bước đơn `step=2`, dải bước `step=1..3` và chế độ `step=beamer` (`overlay-from`, giữ cố định bounding box tránh giật slide, tự động hạ cấp an toàn về bước cuối khi chạy trên lớp `article`).
  5. **Ba Lệnh Vẽ Chuyên biệt (`\GraphTikzDrawTree`, `\GraphTikzDrawHull`, `\GraphTikzDrawGrid`):**
     * `\GraphTikzDrawTree`: Dùng cho $4$ nguồn (`graph`/Prüfer với `root=2`, `traversal`, `mst`, `farey` Stern–Brocot), `orientation=down|right`, `level-sep`, `sibling-sep`.
     * `\GraphTikzDrawHull`: Bật/tắt `show-calipers`, `show-diameter`, `show-jung`, `show-lune`, `show-reuleaux`.
     * `\GraphTikzDrawGrid`: Minh họa đủ $3$ đối tượng — bàn cờ lát gạch (`chessboard`, `diagonal-k`, `complex-roots` kèm nhãn $\zeta^r$), lưới đa giác Pick ($I, B$), và đường tròn Ford của dãy Farey.

---

### Tập 8 — `manuals/manual-08_2026-11-22_xu-ly-loi-bay-thuong-gap-va-tra-cuu-nhanh.md`
* **Mục tiêu:** Đóng vai trò sổ tay giải cứu tức thì khi biên dịch gặp lỗi và cẩm nang tham chiếu nhanh cuối cùng.
* **Cấu trúc chi tiết:**
  1. **Từ điển 27 Mã Lỗi `l3msg` Cho Người Dùng:** Phân nhóm thành $5$ loại (Định danh & Cú pháp; Cấu trúc Đồ thị & Ma trận; Điều kiện Thuật toán; Truy xuất & Macro; Đề thi & Đồ họa) — mỗi lỗi ghi rõ **Thông báo bạn thấy** $\to$ **Nguyên nhân phổ biến** $\to$ **Đoạn mã sai vs Đoạn mã sửa đúng**.
  2. **Checklist 13 Bẫy Thường gặp & Mẹo Thực hành Tốt (Best Practices):** Trình bày sinh động, dễ nhớ toàn bộ $13$ lưu ý từ Mục 8 của `fastgraph-api-reference.md` (bao gồm cả hạn chế đã biết của `\GraphConvexHull[calipers=true]` và cấu hình tiếng Việt cho `pdflatex` vs `xelatex`/`lualatex`).
  3. **Sổ tay Thuộc tính Nhanh Cho 20 Loại Payload (`kind`):** Bảng tra cứu gọn nhẹ chỉ giữ những trường `<id>.<prop>` người dùng thực sự cần đọc qua `\GraphVal`/`\GraphPrint`/`\GraphGet`.
  4. **4 Kịch bản Thực chiến Tổng hợp (End-to-End Recipes):**
     * *Kịch bản A (Đề thi THPT 2025+):* Đồ thị có trọng số $\to$ Dijkstra + Bảng vết $\to$ Hình vẽ `exam-bw` $\to$ 4 ý Đúng/Sai + Đáp án Trả lời ngắn 4 ô.
     * *Kịch bản B (Bài giảng Beamer):* Cây khung Kruskal $\to$ `\GraphTikzDrawStep[step=beamer]` trên theme `beamer-slide`.
     * *Kịch bản C (Chuyên đề Olympic):* Đồ thị hai phía $\to$ `\GraphMatching` vi phạm Hall $\to$ Hộp chứng minh `\GraphPrintProofBox` + Hình vẽ tô sáng.
     * *Kịch bản D (Hình học Lưới & Số học):* Đa giác Pick + Bàn cờ khuyết ô $8\times 8$ + Cây Stern–Brocot $\to$ Bộ hình `\GraphTikzDrawGrid` & `\GraphTikzDrawTree`.

---

<a id="phan-5"></a>
## Phần 5: Khuôn mẫu Bắt buộc Cho Mỗi Lệnh & Mỗi Ví dụ MWE

Để toàn bộ $8$ tập manual đạt độ đồng đều và thẩm mỹ xuất bản cao nhất, mọi lệnh trong `manual-02` đến `manual-07` **bắt buộc** tuân thủ khung $6$ phần sau:

1. **Tiêu đề lệnh & Thẻ tóm tắt:** Tên lệnh + 1 câu nêu rõ công dụng thực tế + nhãn phân loại cú pháp (*Dual-Entry* hay *Vị trí bắt buộc `{id}`*).
2. **Cú pháp chuẩn:** Khối `latex` ngắn gọn hiển thị cả dạng thường dùng nhất và dạng đầy đủ.
3. **Bảng Khóa Tham số (`Keys`) Dễ hiểu:** Cột `Khóa` | `Giá trị nhận` | `Mặc định` | `Giải thích thực tế cho người dùng`. (Đánh dấu đậm các khóa **bắt buộc**.)
4. **Những thuộc tính hữu ích nhất đọc được sau khi chạy:** Liệt kê $4$–$8$ thuộc tính `<id>.<prop>` hay dùng nhất kèm chú thích ngắn (dẫn chiếu sang `manual-08` cho danh sách đầy đủ).
5. **Ví dụ Tự chạy (Copy–Paste MWE) & Kết quả PDF Dự kiến:** Tài liệu LaTeX hoàn chỉnh, gọn gàng, có chú thích tiếng Việt rõ ràng và mô tả chính xác kết quả in ra.
6. **Lưu ý / Mẹo tránh lỗi (`> [!TIP]` / `> [!WARNING]`):** Chỉ ra các bẫy liên quan trực tiếp (nếu có).

---

<a id="phan-6"></a>
## Phần 6: Quy trình Kiểm chứng Kỹ thuật & Biên dịch Đa Engine (`QA Gate`)

Trước khi nghiệm thu bất kỳ tập manual nào, bắt buộc chạy qua $4$ bước kiểm soát chất lượng sau:

1. **Kiểm toán Độ phủ Tự động (`Coverage Check`):**
   * Đối chiếu danh sách lệnh xuất hiện trong `manuals/manual-02`..`manual-07` với Bảng $2.1$ của `fastgraph-api-reference.md`: yêu cầu đạt đúng **$43 / 43$ lệnh ($100\%$)**, **$11 / 11$ preset**, **$5 / 5$ theme**, **$27 / 27$ mã lỗi**.
2. **Kiểm toán Chống Lệch chuẩn (`Spec-Sync Audit`):**
   * Rà soát không còn bất kỳ tên khóa, giá trị mặc định, hoặc cú pháp nào mâu thuẫn với `fastgraph-api-reference.md` (đặc biệt kiểm tra: không có `\usepackage[...]{fastgraph}`, không đặt `\GraphPrintMatrix` trong `\[...\]`, đúng chữ ký `m O{}` của nhóm `\GraphTikzDraw*`, đúng tên khóa `preset={bipartite:m,n}`).
3. **Trích xuất & Biên dịch Thử toàn bộ Ví dụ MWE (`MWE Compile Check`):**
   * Dùng script Python (hoặc chạy thủ công từng file tạm) trích toàn bộ các khối ` ```latex ` hoàn chỉnh trong $8$ tập manual và biên dịch thử nghiệm trên cả **3 engine (`pdflatex`, `xelatex`, `lualatex`)** với bộ mã nguồn `fastgraph v2.0.0`.
   * Yêu cầu: **$0$ lỗi biên dịch**, **$0$ thông báo `l3msg` ngoài ý muốn** (ngoại trừ các ví dụ cố tình minh họa lỗi ở `manual-08`), kết quả số học trong tài liệu khớp $100\%$ với log/PDF thực tế.
4. **Kiểm tra Liên kết & Trình bày (`Link & Formatting Audit`):**
   * Xác minh $100\%$ liên kết chéo giữa `manuals/README.md` và $8$ tập manual không bị gãy anchor.
   * Rà soát nhất quán thuật ngữ tiếng Việt, bảng biểu căn cột gọn gàng, mọi công thức toán dùng chuẩn LaTeX `$ ... $` / `$$ ... $$`.

---

<a id="phan-7"></a>
## Phần 7: Lộ trình Thực thi Theo Sprint & Tiêu chí Nghiệm thu (`DoD`)

### 7.1. Lộ trình Thực thi 4 Sprint Cuốn chiếu

| Sprint | Sản phẩm Bàn giao trong `manuals/` | Số lệnh phủ | Mốc Kiểm tra (Checkpoint) |
| :--- | :--- | :---: | :--- |
| **Sprint 1 — Nền tảng & Lõi** | `manuals/README.md` (khung), `manual-01_2026-11-22_...md`, `manual-02_2026-11-22_...md` | $8 / 43$ | Biên dịch sạch mọi MWE của Tập 1 & Tập 2 trên 3 engine; kiểm tra đủ 11 preset và 9 chế độ `fmt`. |
| **Sprint 2 — Toàn bộ Thuật toán** | `manual-03_2026-11-22_...md`, `manual-04_2026-11-22_...md`, `manual-05_2026-11-22_...md` | $+16 \to 24 / 43$ | Biên dịch sạch mọi MWE Tập 3, 4, 5; đối chiếu đúng kết quả mẫu (`K4` Chinese Postman, `Petersen` $\chi=3$, `Pick` $S=12$, `McNug` $g(6,11)=49$, `B4` bàn cờ khuyết). |
| **Sprint 3 — Trình bày, Đề thi & Đồ họa** | `manual-06_2026-11-22_...md`, `manual-07_2026-11-22_...md` | $+19 \to 43 / 43$ | Biên dịch sạch mọi MWE bảng, đề thi THPT 4 ô và hình vẽ TikZ đủ 5 theme + Beamer overlay fallback trên `article`. |
| **Sprint 4 — Xử lý lỗi & Nghiệm thu Toàn bộ** | `manual-08_2026-11-22_...md`, hoàn thiện liên kết trong `manuals/README.md` | $43 / 43$ ($100\%$) | Chạy đủ 4 bước QA Gate (Coverage, Spec-Sync, Multi-Engine MWE Compile, Link Audit). |

### 7.2. Tiêu chí Nghiệm thu Cuối cùng (Definition of Done)

* [ ] Toàn bộ $8$ tệp manual trong `manuals/` tuân thủ chính xác quy ước đặt tên `manual-<STT>_2026-11-22_<noi-dung>.md` cùng tệp chỉ mục `manuals/README.md`.
* [ ] Đạt độ phủ **$43 / 43$ lệnh công khai ($100\%$)**, **$11 / 11$ preset**, **$5 / 5$ theme TikZ**, **$20 / 20$ loại Payload**, **$27 / 27$ mã lỗi `l3msg`** và **$13 / 13$ bẫy thường gặp**.
* [ ] Không chứa mã nội bộ `expl3` gây rối mắt trong phần hướng dẫn người dùng cuối.
* [ ] $100\%$ ví dụ MWE tự chạy trong cả $8$ tập manual biên dịch sạch không lỗi trên `pdflatex`, `xelatex` và `lualatex` và có kết quả khớp hoàn toàn với bản phát hành `fastgraph v2.0.0`.
* [ ] Mọi liên kết chéo và mục lục 2 cấp hoạt động chính xác, trình bày sạch đẹp, dễ tra cứu.