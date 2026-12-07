# Hướng dẫn Sử dụng Gói `fastgraph` (`v2.0.0`)

Chào mừng bạn đến với bộ tài liệu hướng dẫn thực hành của **`fastgraph` (`v2.0.0`)** — gói mở rộng thuần TeX dùng để tính toán Lý thuyết Đồ thị, Hình học Rời rạc, Số học Tổ hợp, tạo bảng vết lời giải tự luận và xuất đề thi THPT 2025+ cũng như hình vẽ TikZ ngay bên trong tài liệu LaTeX mà **không cần `--shell-escape`** hay phần mềm ngoài.

> [!NOTE]
> Bộ tài liệu này tập trung hoàn toàn vào **cách dùng thực tế cho người soạn thảo LaTeX** (giáo viên, học sinh, giảng viên, tác giả tài liệu). Nếu bạn cần đặc tả kỹ thuật chi tiết hoặc giao diện lập trình mở rộng, hãy tham khảo thêm [fastgraph-user-api.md](../api/fastgraph-user-api.md).

---

## 1. Cấu trúc Bộ Tài liệu (8 Tập)

| Tập | Nội dung chính | Phạm vi lệnh | Trạng thái |
| :--- | :--- | :--- | :---: |
| **Tập 1** | [Khởi động Nhanh & 5 Quy tắc Sử dụng](manual-01_2026-11-22_khoi-dong-nhanh-va-quy-tac-su-dung.md) | Preamble, bài tập 60 giây, quy tắc cú pháp | Hoàn thành |
| **Tập 2** | [Khởi tạo, Biến đổi, Phân tích & Truy xuất Đồ thị](manual-02_2026-11-22_khoi-tao-bien-doi-phan-tich-va-truy-xuat-do-thi.md) | 8 lệnh lõi (`\GraphNew` … `\GraphGet`) | Hoàn thành |
| **Tập 3** | [Thuật toán Đồ thị Cơ bản (Chuyên đề 11.3)](manual-03_2026-11-22_thuat-toan-do-thi-co-ban-chuyen-de-11-3.md) | 6 lệnh thuật toán nền tảng | Hoàn thành |
| **Tập 4** | [Thuật toán Đồ thị Nâng cao & Bồi dưỡng Olympic](manual-04_2026-11-22_thuat-toan-do-thi-nang-cao-va-olympic.md) | 5 lệnh thuật toán nâng cao | Hoàn thành |
| **Tập 5** | [Hình học Rời rạc, Lưới Nguyên & Lát gạch](manual-05_2026-11-22_hinh-hoc-roi-rac-luoi-nguyen-va-lat-gach.md) | 5 lệnh hình học & số học | Hoàn thành |
| **Tập 6** | [Trình bày Bảng, Lời giải SGK & Khảo thí THPT 2025+](manual-06_2026-11-22_trinh-bay-bang-loi-giai-sgk-va-khao-thi-thpt-2025.md) | 8 lệnh bảng biểu, hộp chứng minh & đề thi | Hoàn thành |
| **Tập 7** | [Đồ họa TikZ, Hệ thống Theme & Trình chiếu Beamer](manual-07_2026-11-22_do-hoa-tikz-he-thong-theme-va-trinh-chieu-beamer.md) | 11 lệnh vẽ & cấu hình TikZ | Hoàn thành |
| **Tập 8** | [Xử lý Lỗi, Bẫy Thường gặp & Tra cứu Nhanh](manual-08_2026-11-22_xu-ly-loi-bay-thuong-gap-va-tra-cuu-nhanh.md) | 27 mã lỗi, 13 bẫy, 20 Payload, 4 kịch bản mẫu | Hoàn thành |

---

## 2. Lộ trình Đọc theo Nhu cầu

1. **Giáo viên Toán THPT / Tác giả Đề thi 2025+:**
   - Bắt đầu với [Tập 1](manual-01_2026-11-22_khoi-dong-nhanh-va-quy-tac-su-dung.md) (5 phút) $\to$ [Tập 2](manual-02_2026-11-22_khoi-tao-bien-doi-phan-tich-va-truy-xuat-do-thi.md) (nắm `\GraphNew`, `\GraphPrint`) $\to$ sau đó xem Tập 3 (Dijkstra, Euler, Cây khung), Tập 6 (Bảng vết, Đúng/Sai 4 ý, Trả lời ngắn 4 ô) và Tập 7 (`exam-bw`).
2. **Sinh viên / Chuyên đề Học sinh giỏi & Olympic:**
   - Đọc [Tập 1](manual-01_2026-11-22_khoi-dong-nhanh-va-quy-tac-su-dung.md) $\to$ [Tập 2](manual-02_2026-11-22_khoi-tao-bien-doi-phan-tich-va-truy-xuat-do-thi.md) (`\GraphTransform`, `\GraphFromPrufer`, `\GraphAnalyze`, `\GraphAlgebra`) $\to$ các Tập 3, 4, 5 (Hall, Luồng, Ramsey, Turán, Giải đấu, Pick, Ehrhart, Farey, Lát gạch).
3. **Giảng viên Soạn Bài giảng Trình chiếu (`Beamer`):**
   - Đọc [Tập 1](manual-01_2026-11-22_khoi-dong-nhanh-va-quy-tac-su-dung.md) $\to$ [Tập 2](manual-02_2026-11-22_khoi-tao-bien-doi-phan-tich-va-truy-xuat-do-thi.md) $\to$ Tập 7 (theme `beamer-slide`, trình chiếu từng bước, tách lớp vẽ TikZ).

---

## 3. Danh mục Tra cứu Nhanh Toàn bộ 43 Lệnh

| STT | Lệnh | Nhóm chức năng | Tài liệu |
| :---: | :--- | :--- | :--- |
| 1 | `\GraphNew` | Khởi tạo đồ thị từ đỉnh/cạnh, ma trận hoặc 11 mẫu sẵn | [Tập 2](manual-02_2026-11-22_khoi-tao-bien-doi-phan-tich-va-truy-xuat-do-thi.md#graphnew) |
| 2 | `\GraphTransform` | Biến đổi đồ thị (bù, cảm sinh, xóa, chia đôi, gộp cạnh, bao đóng, đối ngẫu) | [Tập 2](manual-02_2026-11-22_khoi-tao-bien-doi-phan-tich-va-truy-xuat-do-thi.md#graphtransform) |
| 3 | `\GraphFromPrufer` | Giải mã dãy Prüfer thành cây có nhãn | [Tập 2](manual-02_2026-11-22_khoi-tao-bien-doi-phan-tich-va-truy-xuat-do-thi.md#graphfromprufer) |
| 4 | `\GraphAnalyze` | Tính trước các nhóm chỉ số đồ thị & kiểm tra dãy bậc Havel–Hakimi | [Tập 2](manual-02_2026-11-22_khoi-tao-bien-doi-phan-tich-va-truy-xuat-do-thi.md#graphanalyze) |
| 5 | `\GraphAlgebra` | Lũy thừa ma trận kề $A^k$, Laplacian, tam giác, phổ & đồ thị tình bạn | [Tập 2](manual-02_2026-11-22_khoi-tao-bien-doi-phan-tich-va-truy-xuat-do-thi.md#graphalgebra) |
| 6 | `\GraphVal` | Đọc giá trị thô có thể lồng trực tiếp vào phép tính TeX | [Tập 2](manual-02_2026-11-22_khoi-tao-bien-doi-phan-tich-va-truy-xuat-do-thi.md#graphval) |
| 7 | `\GraphPrint` | Định dạng đẹp kết quả (phân số, đường đi, ma trận, tập hợp, Yes/No) | [Tập 2](manual-02_2026-11-22_khoi-tao-bien-doi-phan-tich-va-truy-xuat-do-thi.md#graphprint) |
| 8 | `\GraphGet` | Lưu giá trị kết quả vào macro riêng để tái sử dụng | [Tập 2](manual-02_2026-11-22_khoi-tao-bien-doi-phan-tich-va-truy-xuat-do-thi.md#graphget) |
| 9 | `\GraphTraverse` | Duyệt đồ thị theo chiều rộng (BFS) hoặc chiều sâu (DFS) | [Tập 3](manual-03_2026-11-22_thuat-toan-do-thi-co-ban-chuyen-de-11-3.md#graphtraverse) |
| 10 | `\GraphDijkstra` | Đường đi ngắn nhất một nguồn trọng số không âm | [Tập 3](manual-03_2026-11-22_thuat-toan-do-thi-co-ban-chuyen-de-11-3.md#graphdijkstra) |
| 11 | `\GraphFloydWarshall` | Khoảng cách mọi cặp đỉnh, phát hiện chu trình âm, tâm & đường kính | [Tập 3](manual-03_2026-11-22_thuat-toan-do-thi-co-ban-chuyen-de-11-3.md#graphfloydwarshall) |
| 12 | `\GraphEuler` | Chu trình/đường đi Euler & bài toán Người đưa thư Trung Hoa | [Tập 3](manual-03_2026-11-22_thuat-toan-do-thi-co-ban-chuyen-de-11-3.md#grapheuler) |
| 13 | `\GraphHamilton` | Kiểm tra Dirac/Ore, chu trình/đường đi Hamilton & TSP | [Tập 3](manual-03_2026-11-22_thuat-toan-do-thi-co-ban-chuyen-de-11-3.md#graphhamilton) |
| 14 | `\GraphMST` | Cây/rừng khung cực tiểu hoặc cực đại (Kruskal / Prim) | [Tập 3](manual-03_2026-11-22_thuat-toan-do-thi-co-ban-chuyen-de-11-3.md#graphmst) |
| 15 | `\GraphMatching` | Cặp ghép cực đại hai phía, phủ đỉnh Kőnig & chứng nhân Hall | [Tập 4](manual-04_2026-11-22_thuat-toan-do-thi-nang-cao-va-olympic.md#graphmatching) |
| 16 | `\GraphFlow` | Luồng cực đại, lát cắt cực tiểu & đường đi rời nhau Menger | [Tập 4](manual-04_2026-11-22_thuat-toan-do-thi-nang-cao-va-olympic.md#graphflow) |
| 17 | `\GraphColoring` | Tô màu đỉnh, tô 5 màu đồ thị phẳng & Ramsey cạnh | [Tập 4](manual-04_2026-11-22_thuat-toan-do-thi-nang-cao-va-olympic.md#graphcoloring) |
| 18 | `\GraphExtremal` | Clique lớn nhất, tập độc lập, đồ thị con cấm & Max-Cut | [Tập 4](manual-04_2026-11-22_thuat-toan-do-thi-nang-cao-va-olympic.md#graphextremal) |
| 19 | `\GraphTournament` | Kiểm định Landau, đường Rédei, chu trình Camion & 2-Kings | [Tập 4](manual-04_2026-11-22_thuat-toan-do-thi-nang-cao-va-olympic.md#graphtournament) |
| 20 | `\GraphFromPoints` | Tạo đồ thị hình học từ tập điểm mặt phẳng | [Tập 5](manual-05_2026-11-22_hinh-hoc-roi-rac-luoi-nguyen-va-lat-gach.md#graphfrompoints) |
| 21 | `\GraphConvexHull` | Bao lồi 2D, đường kính xoay, vòng tròn Jung, Lune & Reuleaux | [Tập 5](manual-05_2026-11-22_hinh-hoc-roi-rac-luoi-nguyen-va-lat-gach.md#graphconvexhull) |
| 22 | `\GraphLatticePolygon` | Đa giác nguyên, Định lý Pick, đa thức Ehrhart & Minkowski | [Tập 5](manual-05_2026-11-22_hinh-hoc-roi-rac-luoi-nguyen-va-lat-gach.md#graphlatticepolygon) |
| 23 | `\GraphFarey` | Dãy Farey, cây Stern–Brocot & bài toán đồng xu Frobenius | [Tập 5](manual-05_2026-11-22_hinh-hoc-roi-rac-luoi-nguyen-va-lat-gach.md#graphfarey) |
| 24 | `\GraphGridTile` | Lát gạch bàn cờ khuyết ô & bất biến phân tích | [Tập 5](manual-05_2026-11-22_hinh-hoc-roi-rac-luoi-nguyen-va-lat-gach.md#graphgridtile) |
| 25 | `\GraphPrintDegreeTable` | Bảng bậc đỉnh ngang/dọc kèm kiểm tra Định lý Bắt tay | [Tập 6](manual-06_2026-11-22_trinh-bay-bang-loi-giai-sgk-va-khao-thi-thpt-2025.md#graphprintdegreetable) |
| 26 | `\GraphPrintMatrix` | In ma trận kề, trọng số, liên thuộc, Laplacian, khoảng cách, $A^k$ | [Tập 6](manual-06_2026-11-22_trinh-bay-bang-loi-giai-sgk-va-khao-thi-thpt-2025.md#graphprintmatrix) |
| 27 | `\GraphPrintTraceTable` | Bảng vết từng bước cho 9 nhóm thuật toán | [Tập 6](manual-06_2026-11-22_trinh-bay-bang-loi-giai-sgk-va-khao-thi-thpt-2025.md#graphprinttracetable) |
| 28 | `\GraphExplainEuler` | Sinh lời giải văn xuôi tiếng Việt cho Euler & Người đưa thư | [Tập 6](manual-06_2026-11-22_trinh-bay-bang-loi-giai-sgk-va-khao-thi-thpt-2025.md#graphexplaineuler) |
| 29 | `\GraphPrintProofBox` | Hộp chứng minh tự động (lát gạch, Pick, Hall, cực trị, đồ thị) | [Tập 6](manual-06_2026-11-22_trinh-bay-bang-loi-giai-sgk-va-khao-thi-thpt-2025.md#graphprintproofbox) |
| 30 | `\GraphBuildTrueFalse` | Tạo bộ 4 mệnh đề Đúng/Sai chuẩn THPT 2025+ | [Tập 6](manual-06_2026-11-22_trinh-bay-bang-loi-giai-sgk-va-khao-thi-thpt-2025.md#graphbuildtruefalse) |
| 31 | `\GraphPrintTrueFalseItems` | Dàn trang câu hỏi Đúng/Sai (đề học sinh, đáp án, lời giải) | [Tập 6](manual-06_2026-11-22_trinh-bay-bang-loi-giai-sgk-va-khao-thi-thpt-2025.md#graphprinttruefalseitems) |
| 32 | `\GraphFormatShortAnswer` | Chuẩn hóa đáp án Trả lời ngắn tối đa 4 ô ký tự | [Tập 6](manual-06_2026-11-22_trinh-bay-bang-loi-giai-sgk-va-khao-thi-thpt-2025.md#graphformatshortanswer) |
| 33 | `\GraphTikzSet` | Chọn chủ đề & tùy chỉnh style TikZ trong phạm vi nhóm hiện tại | [Tập 7](manual-07_2026-11-22_do-hoa-tikz-he-thong-theme-va-trinh-chieu-beamer.md#graphtikzset) |
| 34 | `\GraphTikzDefineStyle` | Định nghĩa kiểu vẽ TikZ dùng chung cho toàn tài liệu | [Tập 7](manual-07_2026-11-22_do-hoa-tikz-he-thong-theme-va-trinh-chieu-beamer.md#graphtikzdefinestyle) |
| 35 | `\GraphTikzDraw` | Vẽ trọn gói đồ thị với tự động co giãn và tô sáng kết quả | [Tập 7](manual-07_2026-11-22_do-hoa-tikz-he-thong-theme-va-trinh-chieu-beamer.md#graphtikzdraw) |
| 36 | `\GraphTikzEdges` | Vẽ riêng lớp cạnh bên trong `tikzpicture` tùy biến | [Tập 7](manual-07_2026-11-22_do-hoa-tikz-he-thong-theme-va-trinh-chieu-beamer.md#graphtikzedges) |
| 37 | `\GraphTikzHighlightPath` | Vẽ riêng lớp đường đi, cây khung, cặp ghép, luồng tô sáng | [Tập 7](manual-07_2026-11-22_do-hoa-tikz-he-thong-theme-va-trinh-chieu-beamer.md#graphtikzhighlightpath) |
| 38 | `\GraphTikzVertices` | Vẽ riêng lớp đỉnh kèm màu sắc và bậc đỉnh | [Tập 7](manual-07_2026-11-22_do-hoa-tikz-he-thong-theme-va-trinh-chieu-beamer.md#graphtikzvertices) |
| 39 | `\GraphTikzDrawStep` | Trình diễn từng bước thuật toán hoặc chiếu slide Beamer | [Tập 7](manual-07_2026-11-22_do-hoa-tikz-he-thong-theme-va-trinh-chieu-beamer.md#graphtikzdrawstep) |
| 40 | `\GraphTikzDrawTree` | Vẽ cây phân tầng cân đối (cây thường, BFS/DFS, MST, Stern–Brocot) | [Tập 7](manual-07_2026-11-22_do-hoa-tikz-he-thong-theme-va-trinh-chieu-beamer.md#graphtikzdrawtree) |
| 41 | `\GraphTikzDrawHull` | Vẽ đám mây điểm, bao lồi, đường kính, vòng tròn Jung & Reuleaux | [Tập 7](manual-07_2026-11-22_do-hoa-tikz-he-thong-theme-va-trinh-chieu-beamer.md#graphtikzdrawhull) |
| 42 | `\GraphTikzDrawGrid` | Vẽ bàn cờ lát gạch, lưới đa giác Pick & sơ đồ Farey | [Tập 7](manual-07_2026-11-22_do-hoa-tikz-he-thong-theme-va-trinh-chieu-beamer.md#graphtikzdrawgrid) |
| 43 | `\GraphTikzExportCoords` | Xuất tọa độ đỉnh đã quy đổi để vẽ chú thích TikZ bổ sung | [Tập 7](manual-07_2026-11-22_do-hoa-tikz-he-thong-theme-va-trinh-chieu-beamer.md#graphtikzexportcoords) |
