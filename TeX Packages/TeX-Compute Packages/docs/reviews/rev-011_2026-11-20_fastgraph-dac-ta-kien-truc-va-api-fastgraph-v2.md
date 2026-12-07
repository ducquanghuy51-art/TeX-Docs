# `fastGraph` (v2.0) — Đặc Tả Kiến Trúc & Cẩm Nang API Toàn Diện
### Hệ Sinh Thái Tính Toán & Trực Quan Hóa Lý Thuyết Đồ Thị, Hình Học Tổ Hợp & Mạng Lưới Ô Vuông Cho LaTeX3

> **Thẻ Tóm Tắt Nhanh (Executive Card)**
> - **Định danh gói:** `fastgraph` (Lõi tính toán thuần `expl3`) · `fastgraph-tikz-driver` (Động cơ đồ họa TikZ & Theme Engine 3 tầng tự nạp kèm)
> - **Đối tượng phục vụ:** Giáo viên Toán THPT (Chuyên đề 11.3 GDPT 2018, Khảo thí 2025+), Huấn luyện viên & Học sinh đội tuyển VMO – TST – IMO – IMC, Tác giả giáo trình & sách chuyên khảo.
> - **Triết lý thiết kế:** **100% Targeted Key-Value (`kebab-case`)** $\cdot$ **Single Graph ID (Tự động phân tích ngầm)** $\cdot$ **Dot-Notation Accessors** $\cdot$ **Độc lập hoàn toàn (Zero External Package Dependency)**.
>
> **Ví dụ 6 dòng chạy ngay (từ khai báo đồ thị đến hình vẽ & bảng giải Dijkstra):**
> ```latex
> \usepackage{fastgraph} % Tự nạp lõi tính toán + driver bảng + driver TikZ
> \GraphNew{G}[ vertices = {A,B,C,D,E}, layout = circle,
>   edges = {A--B/4, A--C/2, B--C/1, B--D/5, C--D/8, D--E/2, C--E/10} ]
> \GraphDijkstra{G}[ start = A, end = E, into = sp1 ]
> Độ dài ngắn nhất: $\GraphPrint{sp1.distance}$, lộ trình: $\GraphPrint{sp1.path}$.
> \GraphTikzDraw{G}[ preset = sgk-vietnam, show-weights = true, highlight = sp1 ]
> \GraphPrintTraceTable{sp1}
> ```

---

## MỤC LỤC ĐIỀU HƯỚNG 2 CẤP

- [Phần 1: Khởi Động Trong 60 Giây & Bản Đồ Toàn Cảnh](#phan-1)
  - [1.1. Ba Quy Tắc Vàng Của Cú Pháp `fastGraph` v2.0](#muc-1-1)
  - [1.2. Sơ Đồ Luồng Tư Duy & Tích Hợp Chuyên Đề](#muc-1-2)
  - [1.3. Bảng Định Hướng Tác Vụ Nhanh (16 Tình Huống Thực Chiến)](#muc-1-3)
  - [1.4. Master Cheat Sheet — Bảng Tra Cứu Toàn Bộ 34 Lệnh API](#muc-1-4)
- [Phần 2: Từ Điển API Người Dùng Toàn Diện (8 Nhóm Chức Năng)](#phan-2)
  - [2.1. Nhóm 1 — Khởi Tạo Đồ Thị, Họ Mẫu Kinh Điển & Biến Đổi Cấu Trúc](#nhom-1)
  - [2.2. Nhóm 2 — Phân Tích Cấu Trúc, Đại Số Ma Trận & Phổ Đồ Thị](#nhom-2)
  - [2.3. Nhóm 3 — Bộ Giải Thuật Toán Chuyên Đề 11.3 (Duyệt, Euler, Hamilton, Đường Đi Ngắn Nhất, MST)](#nhom-3)
  - [2.4. Nhóm 4 — Bộ Giải Olympic & Nâng Cao (Cặp Ghép Hall–Kőnig, Luồng Menger, Tô Màu Kempe, Cực Trị Turán, Tournament & Ramsey)](#nhom-4)
  - [2.5. Nhóm 5 — Hình Học Tổ Hợp, Bao Lồi, Đường Kính & Mạng Lưới Ô Vuông $\mathbb{Z}^2$](#nhom-5)
  - [2.6. Nhóm 6 — Hệ Thống Truy Xuất Dữ Liệu Vạn Năng (Dot-Notation & Property Schema)](#nhom-6)
  - [2.7. Nhóm 7 — Trình Bày Sư Phạm SGK, Chứng Minh Tự Động & Khảo Thí THPT 2025+](#nhom-7)
  - [2.8. Nhóm 8 — Động Cơ Đồ Họa TikZ Độc Lập & Theme Engine 3 Tầng](#nhom-8)
- [Phần 3: Bộ 4 Kịch Bản Thực Chiến Hoàn Chỉnh (End-to-End MWEs)](#phan-3)
  - [3.1. Kịch bản 1: Dijkstra, Bảng Vết SGK & Câu Hỏi Khảo Thí THPT 2025+](#mwe-1)
  - [3.2. Kịch bản 2: Cây, Mã Prüfer, Ma Trận Laplacian Kirchhoff & Đếm Tam Giác Qua $A^3$](#mwe-2)
  - [3.3. Kịch bản 3: Lưỡng Phân Hall–Kőnig, Giải Đấu Tournament & Tô Màu Ramsey $R(3,3)$](#mwe-3)
  - [3.4. Kịch bản 4: Bao Lồi Thước Kẹp Xoay (Rotating Calipers), Công Thức Pick & Lát Gạch Domino](#mwe-4)
- [Phần 4: Kiến Trúc Hệ Thống & Đặc Tả Kỹ Thuật Lõi (Dành Cho Developer)](#phan-4)
  - [4.1. Kiến Trúc Phân Tầng 7 Lớp (7-Layer DAG Architecture)](#muc-4-1)
  - [4.2. Đặc Tả Các Động Cơ & Cấu Trúc Dữ Liệu Nội Bộ (`expl3`)](#muc-4-2)
  - [4.3. Bảng Ánh Xạ Đầy Đủ: Lệnh Người Dùng $\leftrightarrow$ Hàm Lõi `expl3`](#muc-4-3)
  - [4.4. Lộ Trình Triển Khai & Kiểm Thử 5 Pha (Roadmap & QA Matrix)](#muc-4-4)

---

<a id="phan-1"></a>
## PHẦN 1: KHỞI ĐỘNG TRONG 60 GIÂY & BẢN ĐỒ TOÀN CẢNH

<a id="muc-1-1"></a>
### 1.1. Ba Quy Tắc Vàng Của Cú Pháp `fastGraph` v2.0

1. **Một Chuẩn Cú Pháp Duy Nhất — Targeted Key-Value (`100% kebab-case`):**
   - Mọi lệnh tạo mới, phân tích, giải thuật hay vẽ hình đều tuân theo đúng 1 khuôn mẫu:
     ```latex
     \GraphCmd{<id>}[ key-1 = value-1, key-2 = value-2 ]
     ```
   - Mọi lệnh đều hỗ trợ biến thể **Pure Key-Value** tương đương: `\GraphCmd[ id = <id>, key-1 = value-1, ... ]`.
   - Tuyệt đối không dùng các đối số vị trí nhiều ngoặc nhọn `{...}{...}{...}` hay ngoặc vuông treo cuối `[\macro]`.

2. **Vòng Đời Đối Tượng Hợp Nhất (Single Graph ID & Lazy Auto-Analyze):**
   - Bạn chỉ khai báo đồ thị **một lần duy nhất** bằng `\GraphNew{G}[ ... ]`.
   - Không cần gọi bước trung gian bắt buộc để lấy "ID phụ". Mọi thuộc tính cơ bản (bậc đỉnh, liên thông, ma trận kề, tính cây, tính lưỡng phân) được hệ thống tự động phân tích lười (lazy cache) ngay khi truy vấn hoặc vẽ.
   - Mọi thuật toán nhận trực tiếp `{G}` và lưu kết quả vào một ID độc lập qua khóa `into = <res-id>`.

3. **Truy Xuất Dấu Chấm & Đồ Họa Thông Minh (Dot-Notation & Smart TikZ Context):**
   - Đọc mọi kết quả số học, ma trận hay mệnh đề chỉ qua bộ ba `\GraphVal{id.prop}`, `\GraphPrint[fmt]{id.prop}`, `\GraphGet{id.prop}[into=\macro]`.
   - Các lệnh vẽ `\GraphTikzDraw*` đứng độc lập ngoài văn bản sẽ **tự động mở và đóng `tikzpicture`**; nếu đặt bên trong `\begin{tikzpicture}...\end{tikzpicture}` có sẵn sẽ vẽ trực tiếp thành một lớp (layer) để giáo viên tự do vẽ chồng thêm nét TikZ thuần.

---

<a id="muc-1-2"></a>
### 1.2. Sơ Đồ Luồng Tư Duy & Tích Hợp Chuyên Đề

```mermaid
flowchart LR
    A["1. KHỞI TẠO ĐỐI TƯỢNG<br/>\GraphNew, \GraphFromPoints<br/>\GraphFromPrufer, \GraphGridTile<br/>\GraphFarey"] --> B["2. PHÂN TÍCH & ĐẠI SỐ<br/>\GraphAnalyze, \GraphAlgebra<br/>(Laplacian, A^k, Kirchhoff, Phổ)"]
    A --> C["3. GIẢI THUẬT 11.3 & OLYMPIC<br/>Euler, Hamilton, Dijkstra, MST<br/>Hall-Konig, Menger, Kempe<br/>Turan, Tournament, Ramsey"]
    A --> D["4. HÌNH HỌC TỔ HỢP & LƯỚI<br/>\GraphConvexHull (Calipers, Jung)<br/>\GraphLatticePolygon (Pick, Ehrhart)"]
    B --> E["5. TRUY XUẤT & SƯ PHẠM<br/>\GraphVal, \GraphPrint<br/>\GraphPrintTraceTable, \GraphPrintProofBox<br/>\GraphBuildTrueFalse (THPT 2025+)"]
    C --> E
    D --> E
    B --> F["6. ĐỒ HỌA TIKZ & THEME 3 TẦNG<br/>\GraphTikzDraw, \GraphTikzDrawStep<br/>\GraphTikzDrawTree, \GraphTikzDrawHull<br/>\GraphTikzDrawGrid"]
    C --> F
    D --> F
```

---

<a id="muc-1-3"></a>
### 1.3. Bảng Định Hướng Tác Vụ Nhanh (16 Tình Huống Thực Chiến)

| # | Nhu cầu thực tế của Giáo viên / Huấn luyện viên | Tổ hợp Lệnh Khuyên Dùng | Nhóm |
|---:|---|---|---|
| 1 | Khai báo đồ thị có trọng số, đa đồ thị có khuyên hoặc đồ thị mẫu ($K_n, C_n, W_n, K_{m,n}, T(n,r)$) | `\GraphNew{G}[ preset = turan:8,3 ]` hoặc `\GraphNew{G}[ edges = {A--B/4, ...} ]` | 1 |
| 2 | Dựng cây có nhãn từ Mã Prüfer và đếm tổng số cây khung bằng Ma trận Laplacian Kirchhoff | `\GraphFromPrufer{T}[ code = {2,2,4,1} ]` $\to$ `\GraphPrint{T.spanning_trees}` | 1 & 2 |
| 3 | Tính ma trận kề $A$, liên thuộc $M$, lũy thừa $A^k$ đếm xích và $\mathrm{Tr}(A^3)/6$ đếm số tam giác | `\GraphAlgebra{G}[ power = 3, into = alg ]` $\to$ `\GraphPrintMatrix{alg}[ type = power ]` | 2 & 7 |
| 4 | Phân loại đồ thị Euler, tìm chu trình bằng Hierholzer/Fleury & giải Bài toán Người đưa thư | `\GraphEuler{G}[ chinese-postman = true, into = eu ]` $\to$ `\GraphTikzDraw{G}[ number-euler = eu ]` | 3 & 8 |
| 5 | Kiểm tra điều kiện Dirac / Ore / Bao đóng Bondy–Chvátal và tìm chu trình Hamilton / TSP | `\GraphHamilton{G}[ optimize = min-weight, into = ham ]` | 3 |
| 6 | Giải đường đi ngắn nhất Dijkstra, vẽ tô sáng đường đi và in bảng vết từng bước chuẩn SGK | `\GraphDijkstra{G}[ start = A, end = F, into = sp ]` $\to$ `\GraphPrintTraceTable{sp}` | 3 & 7 |
| 7 | Tìm cây khung nhỏ nhất (Kruskal DSU / Prim) và trình chiếu lũy tiến từng bước trên Beamer | `\GraphMST{G}[ algorithm = kruskal, into = mst ]` $\to$ `\GraphTikzDrawStep{G}[ trace = mst, step = beamer ]` | 3 & 8 |
| 8 | Kiểm tra đồ thị lưỡng phân (Tiêu chuẩn Kőnig), tìm cặp ghép cực đại & tập chứng nhân Hall | `\GraphMatching{G}[ verify-hall = true, into = mt ]` $\to$ `\GraphPrintProofBox{mt}` | 4 & 7 |
| 9 | Tìm số đường đi rời nhau về đỉnh/cạnh và lát cắt cực tiểu theo Định lý Menger / Max-Flow | `\GraphFlow{G}[ source = S, sink = T, mode = vertex-disjoint, into = fl ]` | 4 |
| 10 | Tô màu đỉnh ($\chi(G)$), minh họa Chuỗi Kempe trên đồ thị phẳng hoặc kiểm tra Ramsey $R(s,t)$ | `\GraphColoring{G}[ mode = vertex, kempe-trace = true, into = col ]` | 4 |
| 11 | Kiểm tra cận cực trị Mantel ($K_3$-free), Turán ($K_{r+1}$-free), Zarankiewicz ($C_4$-free) & Clique cực đại | `\GraphExtremal{G}[ forbidden = K4, into = ext ]` | 4 |
| 12 | Phân tích Giải đấu (Tournament): dãy điểm Landau, đường Hamilton Rédei, tìm Vua (King), bộ ba nghịch lý | `\GraphTournament{T}[ into = trn ]` $\to$ `\GraphPrint{trn.cyclic_triples}` | 4 |
| 13 | Dựng bao lồi (Graham Scan), tìm đường kính bằng Thước kẹp xoay, vòng tròn Jung & miền Lune | `\GraphConvexHull{H}[ points = {...} ]` $\to$ `\GraphTikzDrawHull{H}[ show-calipers = true ]` | 5 & 8 |
| 14 | Tính diện tích đa giác nguyên theo Công thức Pick ($I, B$) và xuất Đa thức Ehrhart $L_P(t)$ | `\GraphLatticePolygon{P}[ vertices = {(0,0),(4,1),(2,5)} ]` $\to$ `\GraphPrint{P.ehrhart}` | 5 & 6 |
| 15 | Giải bài toán lát gạch bàn cờ khuyết (Domino / Thanh $1 \times k$) bằng tô màu Caro & Căn đơn vị phức | `\GraphGridTile{B}[ rows = 8, cols = 8, holes = {(1,1),(8,8)}, tile = 1x2 ]` | 5 & 8 |
| 16 | Tự động sinh câu hỏi Trắc nghiệm Đúng/Sai 4 mức độ (Phần II) & Trả lời ngắn $\le 4$ ký tự (Phần III) | `\GraphBuildTrueFalse{q1}[ graph = G, algo = sp ]` $\to$ `\GraphFormatShortAnswer{sp}` | 7 |

---

<a id="muc-1-4"></a>
### 1.4. Master Cheat Sheet — Bảng Tra Cứu Toàn Bộ 34 Lệnh API

| Nhóm | Lệnh API | Cú Pháp Chuẩn Hóa (Targeted Key-Value) | Tác Vụ Cốt Lõi |
| :--- | :--- | :--- | :--- |
| **1. Khởi tạo** | [`\GraphNew`](#cmd-graphnew) | `\GraphNew{G}[ vertices={...}, edges={...}, preset=... ]` | Khai báo đồ thị (vô hướng, có hướng, đa đồ thị, trọng số, họ mẫu). |
| *(4 lệnh)* | [`\GraphFromPoints`](#cmd-graphfrompoints) | `\GraphFromPoints{G}[ points={...}, mode=diameter \| ... ]` | Dựng đồ thị hình học từ tập điểm 2D (đường kính, tam giác đạc...). |
| | [`\GraphFromPrufer`](#cmd-graphfromprufer) | `\GraphFromPrufer{T}[ code={2,2,4,1} ]` | Giải mã dãy Prüfer thành cây có nhãn $n$ đỉnh (Định lý Cayley). |
| | [`\GraphTransform`](#cmd-graphtransform) | `\GraphTransform{G}[ op=complement \| closure \| ..., into=G2 ]` | Biến đổi đồ thị (bù, đồ thị con, phân chia, co rút minor, bao đóng). |
| **2. Cấu trúc** | [`\GraphAnalyze`](#cmd-graphanalyze) | `\GraphAnalyze{G}[ check-planar=true, check-connectivity=true ]` | Phân tích toàn diện: bậc, liên thông, cầu, khớp, cây, phẳng, Kirchhoff. |
| **& Đại số** | [`\GraphAlgebra`](#cmd-graphalgebra) | `\GraphAlgebra{G}[ power=3, spectrum=true, into=alg ]` | Ma trận $A, D, M, L$, lũy thừa $A^k$, vết đếm tam giác, $K_{1,2}$, phổ. |
| **3. Cơ bản** | [`\GraphTraverse`](#cmd-graphtraverse) | `\GraphTraverse{G}[ method=bfs \| dfs, start=A, into=tr ]` | Duyệt BFS/DFS, dựng cây duyệt và bảng vết hàng đợi/ngăn xếp. |
| **CĐ 11.3** | [`\GraphEuler`](#cmd-grapheuler) | `\GraphEuler{G}[ algorithm=hierholzer, chinese-postman=false, into=eu ]` | Phân loại Euler, tìm chu trình/đường đi & Bài toán Người đưa thư. |
| *(6 lệnh)* | [`\GraphHamilton`](#cmd-graphhamilton) | `\GraphHamilton{G}[ type=circuit, optimize=min-weight, into=ham ]` | Kiểm tra Dirac/Ore, tìm Hamilton, TSP và Đường đi dài nhất. |
| | [`\GraphDijkstra`](#cmd-graphdijkstra) | `\GraphDijkstra{G}[ start=A, end=F, into=sp ]` | Đường đi ngắn nhất từ 1 nguồn kèm bảng vết Dijkstra chuẩn SGK. |
| | [`\GraphFloydWarshall`](#cmd-graphfloydwarshall) | `\GraphFloydWarshall{G}[ into=fw ]` | Khoảng cách ngắn nhất mọi cặp đỉnh, đường kính, bán kính, tâm đồ thị. |
| | [`\GraphMST`](#cmd-graphmst) | `\GraphMST{G}[ algorithm=kruskal \| prim, start=A, into=mst ]` | Cây khung nhỏ nhất Prim / Kruskal (DSU) kèm bảng vết từng bước. |
| **4. Olympic** | [`\GraphMatching`](#cmd-graphmatching) | `\GraphMatching{G}[ verify-hall=true, into=mt ]` | Cặp ghép cực đại $\nu(G)$, phủ đỉnh Kőnig $\tau(G)$, tập chứng nhân Hall. |
| *(5 lệnh)* | [`\GraphFlow`](#cmd-graphflow) | `\GraphFlow{G}[ source=S, sink=T, mode=max-flow \| vertex-disjoint, into=fl ]` | Luồng cực đại – Lát cắt cực tiểu & Định lý Menger (đỉnh/cạnh rời). |
| | [`\GraphColoring`](#cmd-graphcoloring) | `\GraphColoring{G}[ mode=vertex \| edge-ramsey, into=col ]` | Tô màu đỉnh ($\chi(G)$, Chuỗi Kempe 5 màu) & kiểm tra Ramsey $R(s,t)$. |
| | [`\GraphExtremal`](#cmd-graphextremal) | `\GraphExtremal{G}[ forbidden=K3 \| K4 \| C4, into=ext ]` | Clique $\omega(G)$, tập độc lập $\alpha(G)$, cận Mantel/Turán/Zarankiewicz, Max-Cut. |
| | [`\GraphTournament`](#cmd-graphtournament) | `\GraphTournament{T}[ into=trn ]` | Dãy điểm Landau, đường Rédei, chu trình Camion, tìm King & bộ ba nghịch lý. |
| **5. Hình học** | [`\GraphConvexHull`](#cmd-graphconvexhull) | `\GraphConvexHull{H}[ points={...}, calipers=true, jung=true ]` | Bao lồi (Graham/Jarvis), Thước kẹp xoay, cặp Antipodal, Jung & Lune. |
| **& Lưới** | [`\GraphLatticePolygon`](#cmd-graphlatticepolygon) | `\GraphLatticePolygon{P}[ vertices={...}, ehrhart=true ]` | Đa giác nguyên $\mathbb{Z}^2$: đếm $I, B$, Công thức Pick & Đa thức Ehrhart. |
| *(4 lệnh)* | [`\GraphGridTile`](#cmd-graphgridtile) | `\GraphGridTile{B}[ rows=8, cols=8, holes={...}, tile=1x2 ]` | Lát gạch bảng ô vuông khuyết, bất biến Caro/Căn đơn vị phức (Klarner). |
| | [`\GraphFarey`](#cmd-graphfarey) | `\GraphFarey{F}[ order=5 ]` hoặc `[ frobenius={a,b} ]` | Dãy Farey $F_n$, cây Stern–Brocot & lưới Frobenius–Sylvester. |
| **6. Truy xuất** | [`\GraphVal`](#cmd-graphval) | `\GraphVal{id.property}` | Lấy giá trị thô (Fully Expandable bên trong `\edef`, `\fpeval`, TikZ). |
| *(3 lệnh)* | [`\GraphPrint`](#cmd-graphprint) | `\GraphPrint[ format=frac \| dec \| tex ]{id.property}` | In kết quả định dạng toán học chuẩn LaTeX. |
| | [`\GraphGet`](#cmd-graphget) | `\GraphGet{id.property}[ into=\macro ]` | Gán giá trị thuộc tính vào một macro LaTeX để tái sử dụng. |
| **7. Sư phạm** | [`\GraphPrintDegreeTable`](#cmd-graphprintdegreetable) | `\GraphPrintDegreeTable{G}[ verify-handshaking=true ]` | In bảng thống kê bậc đỉnh và kiểm chứng Bổ đề bắt tay $\sum \deg = 2m$. |
| **& Khảo thí** | [`\GraphPrintMatrix`](#cmd-graphprintmatrix) | `\GraphPrintMatrix{id}[ type=adj \| weight \| laplacian \| ... ]` | In các ma trận đồ thị chuẩn LaTeX (`pmatrix` / `bmatrix` / bảng có nhãn). |
| *(7 lệnh)* | [`\GraphPrintTraceTable`](#cmd-graphprinttracetable) | `\GraphPrintTraceTable{res}[ style=textbook \| compact ]` | In bảng vết từng bước (Dijkstra, Prim, Kruskal, Fleury, BFS/DFS, Kempe). |
| | [`\GraphPrintProofBox`](#cmd-graphprintproofbox) | `\GraphPrintProofBox{res}[ style=textbook \| olympiad ]` | Xuất khung lập luận chứng minh chuẩn mực (Euler, Hall, Pick, Planar...). |
| | [`\GraphBuildTrueFalse`](#cmd-graphbuildtruefalse) | `\GraphBuildTrueFalse{q}[ graph=G, algo=res ]` | Sinh tự động 4 mệnh đề Đúng/Sai phân hóa 4 mức độ (THPT 2025+). |
| | [`\GraphPrintTrueFalseItems`](#cmd-graphprinttruefalseitems) | `\GraphPrintTrueFalseItems{q}[ layout=2col, show-answers=true ]` | Trình bày 4 ý a), b), c), d) ra đề thi hoặc đáp án chi tiết. |
| | [`\GraphFormatShortAnswer`](#cmd-graphformatshortanswer) | `\GraphFormatShortAnswer{res}[ prop=distance, into=\ans ]` | Chuẩn hóa đáp án Trả lời ngắn $\le 4$ ký tự theo phiếu thi 2025+. |
| **8. Đồ họa** | [`\GraphTikzSet`](#cmd-graphtikzset) | `\GraphTikzSet[ preset=sgk-vietnam, ... ]` | Cấu hình Theme & tham số đồ họa mặc định toàn cục. |
| **TikZ** | [`\GraphTikzDefineStyle`](#cmd-graphtikzdefinestyle) | `\GraphTikzDefineStyle{Name}[ inherits=..., <roles/elements> ]` | Định nghĩa Theme cá nhân theo kiến trúc 3 tầng. |
| *(8 lệnh)* | [`\GraphTikzDraw`](#cmd-graphtikzdraw) | `\GraphTikzDraw{G}[ highlight=sp, coloring=col, ... ]` | Vẽ trọn gói đồ thị (tự uốn cạnh bội, khuyên, tô màu, đánh số bước). |
| | [`\GraphTikzDrawStep`](#cmd-graphtikzdrawstep) | `\GraphTikzDrawStep{G}[ trace=res, step=1..k \| beamer ]` | Vẽ lũy tiến từng bước thực thi thuật toán (SGK & Slide Beamer). |
| | [`\GraphTikzDrawTree`](#cmd-graphtikzdrawtree) | `\GraphTikzDrawTree{T}[ root=A, orientation=down ]` | Vẽ cây phân tầng chuyên biệt (Cây duyệt BFS/DFS, Prüfer, Stern–Brocot). |
| | [`\GraphTikzDrawHull`](#cmd-graphtikzdrawhull) | `\GraphTikzDrawHull{H}[ show-calipers=true, show-jung=true ]` | Vẽ bao lồi, cặp antipodal, đường tựa thước kẹp xoay, Lune & Reuleaux. |
| | [`\GraphTikzDrawGrid`](#cmd-graphtikzdrawgrid) | `\GraphTikzDrawGrid{B \| P \| F}[ coloring=chessboard ]` | Vẽ bảng ô vuông lát gạch, đa giác nguyên Pick hoặc tia Farey. |
| | [`\GraphTikzExportCoords`](#cmd-graphtikzexportcoords) | `\GraphTikzExportCoords{G}[ prefix=v ]` | Xuất đỉnh thành `\coordinate` TikZ thuần để vẽ mở rộng tùy biến. |

---

<a id="phan-2"></a>
## PHẦN 2: TỪ ĐIỂN API NGƯỜI DÙNG TOÀN DIỆN (8 NHÓM CHỨC NĂNG)

---

<a id="nhom-1"></a>
### 2.1. Nhóm 1 — Khởi Tạo Đồ Thị, Họ Mẫu Kinh Điển & Biến Đổi Cấu Trúc

<a id="cmd-graphnew"></a>
#### 1. `\GraphNew` — Khai báo đối tượng đồ thị tổng quát hoặc họ mẫu kinh điển
* **Mục đích:** Khởi tạo một đồ thị đơn, đa đồ thị, giả đồ thị có khuyên, đồ thị có hướng, có trọng số hoặc sinh tự động các họ đồ thị kinh điển.
* **Cú pháp chuẩn:**
  ```latex
  \GraphNew{<id>}[ vertices = {...}, edges = {...}, <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | Định danh | Bắt buộc | Tên duy nhất của đồ thị (truyền ở `{<id>}` hoặc trong `[id=...]`). |
| `directed` | Boolean | `false` | `true` tạo đồ thị có hướng (cung `A->B`); `false` tạo vô hướng (`A--B`). |
| `multigraph` | Boolean | `false` | Cho phép cạnh bội (cạnh song song) và khuyên `A--A` (giả đồ thị). |
| `weighted` | `auto` \| Boolean | `auto` | Tự bật khi phát hiện cạnh dạng `A--B/5` hoặc ma trận trọng số. |
| `vertices` | Danh sách | Tự suy từ `edges` | Tên đỉnh `{A,B,C}` hoặc kèm tọa độ `{A/(0,0), B/(3,2)}`. |
| `edges` | Danh sách cạnh | Trống | Cạnh vô hướng `A--B`, có hướng `A->B`, có trọng số `A--B/3.5`, có màu `A--B:red`. |
| `adj-matrix` | Chuỗi ma trận | Trống | Khởi tạo từ ma trận kề, ví dụ `{0,1,1; 1,0,1; 1,1,0}`. |
| `weight-matrix` | Chuỗi ma trận | Trống | Khởi tạo từ ma trận trọng số (dùng `inf` hoặc `-` cho cặp không kề). |
| `preset` | Tên mẫu | Trống | Sinh nhanh họ kinh điển: `complete:n` ($K_n$), `cycle:n` ($C_n$), `path:n` ($P_n$), `wheel:n` ($W_n$), `bipartite:m,n` ($K_{m,n}$), `turan:n,r` ($T(n,r)$), `regular:n,k`, `grid:m,n`, `petersen`, `windmill:k`, `tournament:n` (giải đấu chính quy/ngẫu nhiên). |
| `layout` | Từ khóa | `auto` | Thuật toán tự dàn trang tọa độ khi chưa nhập tọa độ: `circle`, `polygon`, `grid`, `bipartite`, `tree`, `spring`, `planar`. |
| `radius` | Kích thước | `2.5cm` | Bán kính vòng tròn cho bố cục `circle` / `polygon`. |
| `seed` | Số nguyên | `2026` | Hạt giống cố định cho `spring` layout hoặc `tournament:n` ngẫu nhiên. |

* **Ví dụ ngắn:**
  ```latex
  \GraphNew{K33}[ preset = bipartite:3,3, layout = bipartite ]
  \GraphNew{T83}[ preset = turan:8,3, layout = circle ]
  \GraphNew{Konigsberg}[ multigraph = true, vertices = {A,B,C,D},
    edges = {A--B, A--B, A--C, A--C, A--D, B--D, C--D} ]
  ```

---

<a id="cmd-graphfrompoints"></a>
#### 2. `\GraphFromPoints` — Dựng đồ thị hình học từ tập điểm 2D
* **Mục đích:** Kết nối trực tiếp Hình học Tổ hợp với Lý thuyết Đồ thị: biến một tập điểm $S \subset \mathbb{R}^2$ thành đồ thị đường kính (Định lý Erdős), đồ thị khoảng cách đơn vị, đồ thị bao lồi hoặc tam giác đạc.
* **Cú pháp chuẩn:**
  ```latex
  \GraphFromPoints{<id>}[ points = {A/(0,0), B/(2,0), ...}, mode = <mode>, <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `points` | Danh sách tọa độ | Bắt buộc | Danh sách điểm `{P1/(x1,y1), P2/(x2,y2), ...}`. |
| `mode` | Từ khóa | `diameter` | `diameter` (nối cặp đạt đường kính $D$), `unit-distance` (nối khi $d = r$), `threshold` (nối khi $d \le r$), `convex-hull` (chu trình bao lồi), `triangulation` (tam giác đạc phẳng trên tập điểm). |
| `threshold` | Số thực dương | `1` | Ngưỡng khoảng cách $r$ cho chế độ `unit-distance` / `threshold`. |
| `tol` | Số thực | `1e-6` | Sai số so sánh khoảng cách bằng nhau. |

* **Ví dụ ngắn:**
  ```latex
  \GraphFromPoints{Gdiam}[ points = {A/(0,0), B/(2,0), C/(1,1.732)}, mode = diameter ]
  Số cặp điểm đạt đường kính: $\GraphVal{Gdiam.edge_count}$.
  ```

---

<a id="cmd-graphfromprufer"></a>
#### 3. `\GraphFromPrufer` — Giải mã dãy Prüfer thành cây có nhãn $n$ đỉnh
* **Mục đích:** Minh họa song ánh Prüfer–Cayley ($T(K_n) = n^{n-2}$): nhận một dãy $n-2$ số nguyên từ $\{1, \dots, n\}$ và dựng trực tiếp cây $T$ tương ứng kèm bảng vết giải mã từng bước.
* **Cú pháp chuẩn:**
  ```latex
  \GraphFromPrufer{<tree-id>}[ code = {a1, a2, ..., a_{n-2}}, <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `code` | Danh sách nguyên | Bắt buộc | Dãy Prüfer độ dài $n-2$ (nếu rỗng tạo cây 2 đỉnh $1\text{--}2$). |
| `label-prefix` | Chuỗi | Trống | Tiền tố nhãn đỉnh (vd `v_` tạo $v_1, \dots, v_n$; mặc định là $1, \dots, n$). |
| `trace` | Boolean | `true` | Lưu vết từng bước ghép lá nhỏ nhất để in bằng `\GraphPrintTraceTable`. |

* **Ví dụ ngắn:**
  ```latex
  \GraphFromPrufer{CayleyTree}[ code = {4, 4, 2, 1} ]
  \GraphTikzDrawTree{CayleyTree}[ root = 4 ]
  ```

---

<a id="cmd-graphtransform"></a>
#### 4. `\GraphTransform` — Phép biến đổi & tạo đồ thị dẫn xuất
* **Mục đích:** Tạo đồ thị mới từ đồ thị sẵn có phục vụ chứng minh định lý (đồ thị bù cho Ramsey, phân chia/co rút cạnh cho Kuratowski–Wagner, bao đóng Bondy–Chvátal cho Hamilton, đồ thị đối ngẫu cho đồ thị phẳng).
* **Cú pháp chuẩn:**
  ```latex
  \GraphTransform{<graph-id>}[ op = <operation>, into = <new-id>, <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `op` | Từ khóa | Bắt buộc | `complement` (đồ thị bù $\bar{G}$), `induced` (đồ thị con cảm ứng $G[S]$), `remove-vertices`, `remove-edges`, `subdivide` (chia cạnh thêm đỉnh bậc 2), `contract` (co rút cạnh thành minor), `closure` (bao đóng Bondy–Chvátal nối cặp $\deg(u)+\deg(v) \ge n$), `dual` (đồ thị đối ngẫu phẳng). |
| `into` | Định danh | Bắt buộc | Tên đồ thị mới tạo ra. |
| `vertices` / `edges` | Danh sách | Trống | Tập đỉnh/cạnh tác động cho `induced`, `remove-*`, `subdivide`, `contract`. |

* **Ví dụ ngắn:**
  ```latex
  \GraphTransform{G}[ op = closure, into = G_cl ]
  \GraphTransform{C5}[ op = complement, into = C5_bar ]
  ```

---

<a id="nhom-2"></a>
### 2.2. Nhóm 2 — Phân Tích Cấu Trúc, Đại Số Ma Trận & Phổ Đồ Thị

<a id="cmd-graphanalyze"></a>
#### 1. `\GraphAnalyze` — Phân tích cấu trúc toàn diện (Tự động hoặc Tường minh)
* **Mục đích:** Kích hoạt tường minh các phép kiểm tra cấu trúc sâu (độ liên thông $\kappa, \lambda$, tính phẳng Kuratowski, số cây khung Kirchhoff, kiểm tra dãy bậc Havel–Hakimi) và lưu trực tiếp vào bộ nhớ của đồ thị `G`.
* **Cú pháp chuẩn:**
  ```latex
  \GraphAnalyze{<graph-id>}[ <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `check-planar` | Boolean | `false` | Kiểm tra tính phẳng, tính số mặt $F = 2 - V + E$, kiểm tra cận $3V-6$ / $2V-4$ và tìm chứng nhân $K_5$ hoặc $K_{3,3}$. |
| `check-connectivity` | Boolean | `true` | Tìm thành phần liên thông (hoặc SCC cho đồ thị có hướng), cầu (bridges), đỉnh khớp (cut-vertices), khối (blocks), và tính $\kappa(G), \lambda(G)$. |
| `count-spanning-trees` | Boolean | `false` | Tính chính xác số cây khung $\tau(G)$ bằng **Định lý Ma trận Cây Kirchhoff** $\det(L_{ii})$ trên số hữu tỉ. |
| `prufer-encode` | Boolean | `false` | Nếu $G$ là cây có nhãn, tự động mã hóa thành dãy Prüfer. |
| `degree-sequence` | Danh sách nguyên | Trống | Kiểm tra trực tiếp một dãy bậc có tồn tại đơn đồ thị không bằng thuật toán **Havel–Hakimi**. |

* **Ví dụ ngắn:**
  ```latex
  \GraphAnalyze{G}[ check-planar = true, count-spanning-trees = true ]
  Số cây khung: $\GraphPrint{G.spanning_trees}$; Tính phẳng: \GraphVal{G.is_planar}.
  ```

---

<a id="cmd-graphalgebra"></a>
#### 2. `\GraphAlgebra` — Đại số Ma trận, Đếm Xích $A^k$, Góc $K_{1,2}$ & Phổ Đồ Thị
* **Mục đích:** Đại số hóa đồ thị theo đúng tinh thần Spectral & Algebraic Graph Theory: xây dựng các ma trận $A, D, M, L$, tính chính xác lũy thừa $A^k$ (đếm xích độ dài $k$), vết đếm tam giác $\mathrm{Tr}(A^3)/6$, đếm góc $K_{1,2}$ và đánh giá phổ trị riêng.
* **Cú pháp chuẩn:**
  ```latex
  \GraphAlgebra{<graph-id>}[ power = <k>, into = <alg-id>, <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `into` | Định danh | `<id>_alg` | Tên đối tượng lưu kết quả đại số. |
| `power` | Số nguyên $\ge 1$ | `2` | Tính ma trận lũy thừa $A^k$ (phần tử $(A^k)_{ij}$ là số xích độ dài $k$ từ $v_i$ đến $v_j$). |
| `laplacian` | Boolean | `true` | Tính ma trận Laplacian $L = D - A$ và ma trận con bỏ hàng/cột $i$ ($L_{ii}$). |
| `incidence` | Boolean | `false` | Tính ma trận liên thuộc $M$ và kiểm chứng $M M^T = D + A$. |
| `count-triangles` | Boolean | `true` | Tính số tam giác $T(G) = \frac{1}{6}\mathrm{Tr}(A^3)$ và số góc $K_{1,2} = \sum \binom{\deg(v)}{2}$. |
| `check-friendship` | Boolean | `false` | Kiểm tra điều kiện Định lý Tình bạn ($|N(u)\cap N(v)| = 1$ với mọi $u \neq v$). |
| `spectrum` | Boolean | `false` | Tính xấp xỉ/chính xác tập giá trị riêng $\lambda_1 \ge \dots \ge \lambda_n$ và kiểm chứng $\max\{\delta, \bar{d}\} \le \lambda_{\max} \le \Delta$. |

* **Ví dụ ngắn:**
  ```latex
  \GraphAlgebra{G}[ power = 3, spectrum = true, into = alg1 ]
  Số tam giác $T(G) = \GraphVal{alg1.triangles}$, $\lambda_{\max} \approx \GraphPrint[dec]{alg1.lambda_max}$.
  ```

---

<a id="nhom-3"></a>
### 2.3. Nhóm 3 — Bộ Giải Thuật Toán Chuyên Đề 11.3

<a id="cmd-graphtraverse"></a>
#### 1. `\GraphTraverse` — Duyệt đồ thị theo chiều rộng (BFS) và chiều sâu (DFS)
* **Mục đích:** Tìm thứ tự thăm đỉnh, khoảng cách theo số cạnh, dựng cây khung duyệt BFS/DFS và ghi vết hàng đợi (Queue) / ngăn xếp (Stack) từng bước.
* **Cú pháp chuẩn:**
  ```latex
  \GraphTraverse{<graph-id>}[ method = bfs | dfs, start = <v>, into = <res-id> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `method` | `bfs` \| `dfs` | `bfs` | Thuật toán duyệt theo chiều rộng hoặc chiều sâu. |
| `start` | Tên đỉnh | Đỉnh đầu tiên | Đỉnh xuất phát. |
| `tie-break` | `alpha` \| `input` | `alpha` | Quy tắc chọn đỉnh kề ưu tiên (theo bảng chữ cái hoặc thứ tự khai báo). |
| `into` | Định danh | Bắt buộc | Tên payload lưu kết quả duyệt và cây khung duyệt. |

* **Ví dụ ngắn:**
  ```latex
  \GraphTraverse{G}[ method = bfs, start = A, into = tr1 ]
  Thứ tự thăm BFS: $\GraphPrint{tr1.order}$.
  ```

---

<a id="cmd-grapheuler"></a>
#### 2. `\GraphEuler` — Phân loại Euler, Hierholzer/Fleury & Bài toán Người đưa thư Trung Hoa
* **Mục đích:** Kiểm tra điều kiện tồn tại đường đi/chu trình Euler, tìm hành trình cụ thể (đánh số cạnh $e_1, \dots, e_m$) và giải Bài toán Người đưa thư Trung Hoa khi đồ thị có đỉnh bậc lẻ.
* **Cú pháp chuẩn:**
  ```latex
  \GraphEuler{<graph-id>}[ algorithm = hierholzer | fleury, into = <eu-id>, <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `algorithm` | `hierholzer` \| `fleury` | `hierholzer` | `fleury` ghi thêm vết kiểm tra cạnh cầu ở mỗi bước để giảng dạy. |
| `start` | Tên đỉnh | Tự chọn | Đỉnh xuất phát (nếu nửa Euler tự chọn 1 trong 2 đỉnh bậc lẻ). |
| `chinese-postman` | Boolean | `false` | Nếu `true` và đồ thị không Euler, tự động tìm cặp ghép trọng số nhỏ nhất giữa các đỉnh bậc lẻ để nhân đôi đường nối tạo hành trình đóng ngắn nhất. |
| `into` | Định danh | Bắt buộc | Tên payload kết quả Euler. |

* **Ví dụ ngắn:**
  ```latex
  \GraphEuler{Konigsberg}[ into = euK ]
  Kết luận: \GraphPrint{euK.status_tex} (số đỉnh bậc lẻ: $\GraphVal{euK.odd_count}$).
  ```

---

<a id="cmd-graphhamilton"></a>
#### 3. `\GraphHamilton` — Chu trình Hamilton, Tiêu chuẩn Dirac/Ore, TSP & Đường đi dài nhất
* **Mục đích:** Kiểm tra các tiêu chuẩn đủ kinh điển (Dirac, Ore), tìm đường đi/chu trình Hamilton, giải bài toán Người du lịch (TSP, $n \le 12$) hoặc tìm **đường đi sơ cấp dài nhất** (phục vụ minh họa kỹ thuật Longest Path & Định lý Dirac $\delta + 1$).
* **Cú pháp chuẩn:**
  ```latex
  \GraphHamilton{<graph-id>}[ type = circuit | path | longest-path, into = <ham-id>, <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `type` | `circuit` \| `path` \| `longest-path` | `circuit` | Tìm chu trình Hamilton, đường đi Hamilton, hoặc đường đi sơ cấp dài nhất. |
| `start` | Tên đỉnh | Đỉnh đầu tiên | Đỉnh xuất phát cố định (hoặc bỏ trống để tìm tự do). |
| `optimize` | `none` \| `min-weight` \| `max-weight` | `none` | `min-weight` giải bài toán Người du lịch (TSP). |
| `check-criteria` | Boolean | `true` | Tự động kiểm tra điều kiện **Dirac** ($\delta \ge n/2$) và **Ore** ($\deg(u)+\deg(v) \ge n$). |
| `into` | Định danh | Bắt buộc | Tên payload lưu kết quả. |

* **Ví dụ ngắn:**
  ```latex
  \GraphHamilton{G}[ type = circuit, optimize = min-weight, into = tsp1 ]
  Hành trình TSP tối ưu: $\GraphPrint{tsp1.path}$ (chi phí $\GraphPrint{tsp1.weight}$).
  ```

---

<a id="cmd-graphdijkstra"></a>
#### 4. `\GraphDijkstra` — Thuật toán Dijkstra tìm đường đi ngắn nhất (kèm Bảng vết SGK)
* **Mục đích:** Tìm đường đi ngắn nhất từ `start` đến `end` (hoặc đến mọi đỉnh) trên đồ thị trọng số không âm, tự động ghi bảng vết `(d[v], prev[v])` và dấu cố định nhãn `*` từng bước.
* **Cú pháp chuẩn:**
  ```latex
  \GraphDijkstra{<graph-id>}[ start = <s>, end = <t>, into = <sp-id> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `start` | Tên đỉnh | Bắt buộc | Đỉnh nguồn $s$. |
| `end` | Tên đỉnh \| `all` | `all` | Đỉnh đích $t$ (hoặc `all` để tìm cây đường đi ngắn nhất từ $s$). |
| `tie-break` | `alpha` \| `input` | `alpha` | Cách chọn đỉnh cố định khi có 2 đỉnh cùng khoảng cách nhỏ nhất. |
| `into` | Định danh | Bắt buộc | Tên payload lưu kết quả và bảng vết Dijkstra. |

* **Ví dụ ngắn:**
  ```latex
  \GraphDijkstra{G}[ start = A, end = F, into = sp1 ]
  \GraphPrintTraceTable{sp1}
  ```

---

<a id="cmd-graphfloydwarshall"></a>
#### 5. `\GraphFloydWarshall` — Đường đi ngắn nhất mọi cặp đỉnh, Đường kính & Tâm đồ thị
* **Mục đích:** Tính ma trận khoảng cách ngắn nhất giữa mọi cặp đỉnh $d(u, v)$, độ lệch tâm $\mathrm{ecc}(v)$, **bán kính** $\mathrm{rad}(G)$, **đường kính đồ thị** $\mathrm{diam}(G)$ và tập **tâm đồ thị**.
* **Cú pháp chuẩn:**
  ```latex
  \GraphFloydWarshall{<graph-id>}[ into = <fw-id> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `into` | Định danh | Bắt buộc | Tên payload lưu ma trận khoảng cách và các chỉ số metric đồ thị. |
| `detect-neg-cycle` | Boolean | `true` | Phát hiện và cảnh báo nếu đồ thị có chu trình trọng số âm. |

* **Ví dụ ngắn:**
  ```latex
  \GraphFloydWarshall{G}[ into = fw1 ]
  Đường kính đồ thị: $\GraphVal{fw1.diameter}$, tâm: $\GraphPrint{fw1.centers}$.
  ```

---

<a id="cmd-graphmst"></a>
#### 6. `\GraphMST` — Cây khung nhỏ nhất (Kruskal với DSU & Prim)
* **Mục đích:** Tìm cây khung nhỏ nhất (hoặc rừng khung nhỏ nhất nếu không liên thông) kèm bảng vết từng bước chọn/loại cạnh (Kruskal) hoặc kết nạp đỉnh (Prim).
* **Cú pháp chuẩn:**
  ```latex
  \GraphMST{<graph-id>}[ algorithm = kruskal | prim, start = <v>, into = <mst-id> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `algorithm` | `kruskal` \| `prim` | `kruskal` | Chọn Kruskal (sắp xếp cạnh + DSU) hoặc Prim (mở rộng tập đỉnh). |
| `start` | Tên đỉnh | Đỉnh đầu tiên | Đỉnh khởi đầu cho thuật toán Prim. |
| `mode` | `min` \| `max` | `min` | Tìm cây khung nhỏ nhất (`min`) hoặc lớn nhất (`max`). |
| `into` | Định danh | Bắt buộc | Tên payload lưu kết quả MST và bảng vết. |

* **Ví dụ ngắn:**
  ```latex
  \GraphMST{G}[ algorithm = kruskal, into = mst1 ]
  Tổng trọng số MST: $\GraphPrint{mst1.weight}$.
  ```

---

<a id="nhom-4"></a>
### 2.4. Nhóm 4 — Bộ Giải Olympic & Nâng Cao

<a id="cmd-graphmatching"></a>
#### 1. `\GraphMatching` — Cặp ghép Cực đại, Định lý Kőnig & Kiểm chứng Hôn nhân Hall
* **Mục đích:** Giải quyết toàn diện bài toán cặp ghép trên đồ thị lưỡng phân $G = (X, Y, E)$: tìm cặp ghép cực đại $\nu(G)$, phủ đỉnh cực tiểu $\tau(G)$ (xác nhận $\nu(G) = \tau(G)$ theo Kőnig), kiểm tra **Điều kiện Hall** và xuất tường minh **tập chứng nhân vi phạm $S^* \subseteq X$** cùng khuyết tật $|S^*| - |N(S^*)|$.
* **Cú pháp chuẩn:**
  ```latex
  \GraphMatching{<graph-id>}[ verify-hall = true, into = <mt-id>, <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `left` / `right` | Danh sách đỉnh | Tự phân hoạch | Chỉ định tường minh hai tập đỉnh $X, Y$ (mặc định tự tách bằng 2-tô màu Kőnig). |
| `verify-hall` | Boolean | `true` | Kiểm tra Điều kiện Hall cho tập $X$; nếu không phủ hết $X$, xuất tập $S^*$ và $N(S^*)$. |
| `vertex-cover` | Boolean | `true` | Trích xuất tập phủ đỉnh cực tiểu $C$ chứng minh Định lý Kőnig. |
| `trace` | Boolean | `false` | Ghi vết từng đường tăng (augmenting path) tìm được. |
| `into` | Định danh | Bắt buộc | Tên payload kết quả cặp ghép. |

* **Ví dụ ngắn:**
  ```latex
  \GraphMatching{BipG}[ verify-hall = true, into = mt1 ]
  Kích thước cặp ghép cực đại $\nu(G) = \tau(G) = \GraphVal{mt1.size}$.
  ```

---

<a id="cmd-graphflow"></a>
#### 2. `\GraphFlow` — Luồng Cực đại, Lát cắt Cực tiểu & Định lý Menger
* **Mục đích:** Tính luồng cực đại – lát cắt cực tiểu (Edmonds–Karp) trên mạng có sức chứa và trực tiếp giải **Định lý Menger** (tìm tập cực đại các đường đi rời nhau về đỉnh hoặc rời nhau về cạnh nối $s$ với $t$, kèm tập phân tách cực tiểu).
* **Cú pháp chuẩn:**
  ```latex
  \GraphFlow{<graph-id>}[ source = <s>, sink = <t>, mode = max-flow | vertex-disjoint | edge-disjoint, into = <fl-id> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `source`, `sink` | Tên đỉnh | Bắt buộc | Đỉnh phát $s$ và đỉnh thu $t$. |
| `mode` | Từ khóa | `max-flow` | `max-flow` (sức chứa cạnh từ trọng số), `edge-disjoint` (Menger cạnh), `vertex-disjoint` (Menger đỉnh — tự tách đỉnh $v \to v_{\text{in}} \to v_{\text{out}}$). |
| `into` | Định danh | Bắt buộc | Tên payload lưu giá trị luồng, các đường đi rời nhau và tập lát cắt cực tiểu. |

* **Ví dụ ngắn:**
  ```latex
  \GraphFlow{Net}[ source = S, sink = T, mode = vertex-disjoint, into = mg1 ]
  Số đường đi rời đỉnh tối đa: $\GraphVal{mg1.path_count}$.
  ```

---

<a id="cmd-graphcoloring"></a>
#### 3. `\GraphColoring` — Tô màu Đỉnh ($\chi(G)$), Chuỗi Kempe & Kiểm tra Ramsey $R(s,t)$
* **Mục đích:** Tìm sắc số $\chi(G)$ và phép tô màu đỉnh tối ưu (ứng dụng xếp lịch thi Chuyên đề 11.3), minh họa hoán đổi **Chuỗi Kempe** khi tô 5 màu đồ thị phẳng, hoặc kiểm tra **tam giác/clique đơn sắc Ramsey** trên đồ thị 2 màu cạnh.
* **Cú pháp chuẩn:**
  ```latex
  \GraphColoring{<graph-id>}[ mode = vertex | planar-5color | edge-ramsey, into = <col-id>, <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `mode` | Từ khóa | `vertex` | `vertex` (tô đỉnh chính xác / DSATUR), `planar-5color` (tô 5 màu có vết Chuỗi Kempe), `edge-ramsey` (tìm clique đơn sắc $K_s$ màu 1 hoặc $K_t$ màu 2). |
| `ramsey-target` | `{s, t}` | `{3, 3}` | Kích thước clique đơn sắc cần dò khi `mode = edge-ramsey`. |
| `palette` | Danh sách màu | Bảng chuẩn 8 màu | Danh sách màu gán cho các lớp màu $1, 2, \dots, k$. |
| `into` | Định danh | Bắt buộc | Tên payload lưu phép tô màu / clique đơn sắc tìm thấy. |

* **Ví dụ ngắn:**
  ```latex
  \GraphColoring{K5_colored}[ mode = edge-ramsey, ramsey-target = {3,3}, into = ram1 ]
  Tìm thấy $K_3$ đơn sắc? \GraphVal{ram1.has_monochromatic}.
  ```

---

<a id="cmd-graphextremal"></a>
#### 4. `\GraphExtremal` — Lý thuyết Đồ thị Cực trị (Mantel, Turán, Zarankiewicz, Clique & Max-Cut)
* **Mục đích:** Tính số clique $\omega(G)$, số độc lập $\alpha(G)$, kiểm tra đồ thị con cấm ($K_3, K_{r+1}, C_4$), so sánh trực tiếp với cận cực trị **Mantel / Turán / Zarankiewicz**, và tìm phân hoạch lát cắt cực đại (**Max-Cut** — công cụ phân hoạch bậc $\le \lfloor \Delta/2 \rfloor$ của IMO 2001).
* **Cú pháp chuẩn:**
  ```latex
  \GraphExtremal{<graph-id>}[ forbidden = K3 | K4 | C4, into = <ext-id>, <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `forbidden` | `K3` \| `Kr` \| `C4` \| `none` | `K3` | Kiểm tra xem đồ thị có chứa đồ thị con cấm hay không và tính cận cực trị tương ứng. |
| `clique` | Boolean | `true` | Tính số clique $\omega(G)$, xuất danh sách đỉnh của 1 clique cực đại và tập độc lập cực đại $\alpha(G)$. |
| `max-cut` | Boolean | `false` | Tìm phân hoạch $V = V_1 \cup V_2$ cực đại hóa số cạnh qua biên $e(V_1, V_2)$. |
| `into` | Định danh | Bắt buộc | Tên payload kết quả cực trị. |

* **Ví dụ ngắn:**
  ```latex
  \GraphExtremal{T83}[ forbidden = K4, into = ext1 ]
  Số cạnh $\GraphVal{T83.edge_count}$, cận Turán $T(8,3)$ là $\GraphVal{ext1.turan_bound}$.
  ```

---

<a id="cmd-graphtournament"></a>
#### 5. `\GraphTournament` — Phân tích Toàn diện Đồ thị Giải đấu (Tournament)
* **Mục đích:** Phân tích trọn bộ cấu trúc giải đấu vòng tròn 1 lượt: dãy điểm số & kiểm định **Định lý Landau**, dựng đường đi Hamilton có hướng (**Định lý Rédei**), chu trình Hamilton nếu liên thông mạnh (**Định lý Camion**), tìm toàn bộ các đỉnh **King (2-King)** và đếm chính xác số **bộ ba nghịch lý** (cyclic triples).
* **Cú pháp chuẩn:**
  ```latex
  \GraphTournament{<graph-id>}[ into = <trn-id>, <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `score-sequence` | Danh sách nguyên | Trống | Nếu truyền thay cho `<graph-id>`, kiểm tra tính hợp lệ theo **Định lý Landau** và dựng 1 Tournament tương ứng. |
| `find-kings` | Boolean | `true` | Tìm toàn bộ các đỉnh King (khoảng cách có hướng tới mọi đỉnh khác $\le 2$). |
| `redei-path` | Boolean | `true` | Dựng đường đi Hamilton có hướng bằng thuật toán chèn quy nạp Rédei. |
| `count-triples` | Boolean | `true` | Tính số bộ ba nghịch lý $\binom{n}{3} - \sum \binom{s_i}{2}$ và so sánh với cực đại lý thuyết. |
| `into` | Định danh | Bắt buộc | Tên payload kết quả giải đấu. |

* **Ví dụ ngắn:**
  ```latex
  \GraphTournament{GiaiDau}[ into = trn1 ]
  Số bộ ba nghịch lý: $\GraphVal{trn1.cyclic_triples}$; Tập Vua (Kings): $\GraphPrint{trn1.kings}$.
  ```

---

<a id="nhom-5"></a>
### 2.5. Nhóm 5 — Hình Học Tổ Hợp, Bao Lồi, Đường Kính & Mạng Lưới Ô Vuông $\mathbb{Z}^2$

Nhóm 5 mở rộng `fastGraph` bao phủ trọn vẹn mảng **Hình học Tổ hợp & Mạng lưới Điểm nguyên** — biến các tập điểm phẳng, đa giác nguyên và bảng ô vuông thành đối tượng tính toán tự động và trực quan hóa chuẩn Olympic.

<a id="cmd-graphconvexhull"></a>
#### 1. `\GraphConvexHull` — Bao lồi, Thước kẹp xoay (Rotating Calipers), Jung & Miền Lune
* **Mục đích:** Dựng bao lồi $\mathrm{Conv}(S)$ bằng Graham Scan / Jarvis March, tìm đường kính $\mathrm{diam}(S)$ và toàn bộ cặp điểm **Antipodal** bằng thuật toán **Rotating Calipers** $O(n)$, tính hình tròn phủ **Định lý Jung** ($R \le D/\sqrt{3}$), cận diện tích đẳng đường kính $\frac{\pi}{4}D^2$, và phân hoạch 3 miền **Định lý Borsuk**.
* **Cú pháp chuẩn:**
  ```latex
  \GraphConvexHull{<hull-id>}[ points = {A/(0,0), B/(4,1), ...}, <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `points` | Danh sách tọa độ | Bắt buộc | Tập điểm hữu hạn $S \subset \mathbb{R}^2$. |
| `algorithm` | `graham` \| `jarvis` | `graham` | Thuật toán dựng bao lồi (tùy chọn lưu vết stack/gói quà). |
| `calipers` | Boolean | `true` | Chạy Thước kẹp xoay tìm $\mathrm{diam}(S)$ và danh sách cặp antipodal. |
| `jung` | Boolean | `false` | Tính hình tròn bao nhỏ nhất và kiểm chứng cận Jung $R \le D/\sqrt{3}$. |
| `lune` | Boolean | `false` | Tính miền Trăng khuyết $\mathcal{L}(A,B) = B(A,D) \cap B(B,D)$ cho cặp cực đại. |
| `reuleaux` | Boolean | `false` | Nếu tập điểm là đa giác đều lẻ cạnh, tính thông số hình hằng đường kính Reuleaux (chu vi $\pi D$, diện tích Blaschke–Lebesgue). |

* **Ví dụ ngắn:**
  ```latex
  \GraphConvexHull{H1}[ points = {A/(0,0), B/(4,0), C/(3,3), D/(1,2), E/(0,3)},
    calipers = true, jung = true ]
  Đường kính: $\GraphPrint[dec]{H1.diameter}$, diện tích bao lồi: $\GraphPrint{H1.area}$.
  ```

---

<a id="cmd-graphlatticepolygon"></a>
#### 2. `\GraphLatticePolygon` — Đa giác Nguyên $\mathbb{Z}^2$, Công thức Pick & Đa thức Ehrhart
* **Mục đích:** Phân tích đa giác đơn có đỉnh nguyên trên lưới $\mathbb{Z}^2$: đếm chính xác số điểm nguyên trên biên $B$ (qua $\gcd(|x_2-x_1|, |y_2-y_1|)$), số điểm nguyên bên trong $I$, diện tích bằng **Công thức Pick** ($S = I + \frac{B}{2} - 1$), và xuất tường minh **Đa thức Ehrhart** $L_P(t) = S t^2 + \frac{B}{2} t + 1$ cùng kiểm chứng tương hỗ **Ehrhart–Macdonald**.
* **Cú pháp chuẩn:**
  ```latex
  \GraphLatticePolygon{<poly-id>}[ vertices = {(0,0), (4,1), (2,5)}, <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `vertices` | Danh sách cặp nguyên | Bắt buộc | Tọa độ các đỉnh nguyên theo thứ tự vòng quanh đa giác. |
| `ehrhart` | Boolean | `true` | Tính đa thức Ehrhart $L_P(t)$ và đa thức phần trong $L_{P^\circ}(t) = (-1)^2 L_P(-t)$. |
| `list-points` | Boolean | `true` | Liệt kê danh sách tọa độ các điểm nguyên trong ($I$) và trên biên ($B$) để vẽ bằng `\GraphTikzDrawGrid`. |
| `minkowski-check` | Boolean | `false` | Nếu đa giác lồi đối tâm qua $(0,0)$, kiểm tra điều kiện diện tích $S \ge 4$ của **Định lý Minkowski**. |

* **Ví dụ ngắn:**
  ```latex
  \GraphLatticePolygon{P1}[ vertices = {(0,0), (5,1), (2,4)} ]
  $I = \GraphVal{P1.interior}$, $B = \GraphVal{P1.boundary}$, $S = \GraphPrint{P1.area}$, $L_P(t) = \GraphPrint{P1.ehrhart}$.
  ```

---

<a id="cmd-graphgridtile"></a>
#### 3. `\GraphGridTile` — Bảng Ô Vuông Khuyết, Bất Biến Tô Màu & Lát Gạch Domino/Thanh $1 \times k$
* **Mục đích:** Mô hình hóa bảng ô vuông $m \times n$ (có thể khoét các ô khuyết `holes`) thành đồ thị lưới lưỡng phân: tự động kiểm tra điều kiện cần bằng **bất biến tô màu Caro**, **bất biến trọng số Căn bậc $k$ của đơn vị (Định lý Klarner)** và tìm phương án lát gạch Domino $1 \times 2$ thực tế thông qua **Cặp ghép hoàn hảo** (`\GraphMatching`)!
* **Cú pháp chuẩn:**
  ```latex
  \GraphGridTile{<board-id>}[ rows = <m>, cols = <n>, holes = {...}, tile = 1x2 | 1xk | L-tromino, <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `rows`, `cols` | Số nguyên dương | Bắt buộc | Kích thước $m \times n$ của bảng ô vuông. |
| `holes` | Danh sách ô `(r,c)` | Trống | Các ô bị cắt bỏ khỏi bảng, ví dụ `{(1,1), (8,8)}`. |
| `tile` | `1x2` \| `1x<k>` \| `L-tromino` | `1x2` | Loại viên gạch dùng để lát bảng. |
| `invariant` | `auto` \| `chessboard` \| `complex-roots` \| `none` | `auto` | Tự chọn phép kiểm tra bất biến (Caro 2 màu cho `1x2`, căn đơn vị $\omega = e^{2\pi i/k}$ cho `1xk`). |
| `solve` | Boolean | `true` | Nếu vượt qua bất biến và `tile = 1x2`, tìm cụ thể 1 cách lát kín bằng cặp ghép lưỡng phân. |

* **Ví dụ ngắn:**
  ```latex
  \GraphGridTile{BanCo}[ rows = 8, cols = 8, holes = {(1,1), (8,8)}, tile = 1x2 ]
  Lát được? \GraphVal{BanCo.tileable} (Ô đen: $\GraphVal{BanCo.black_count}$, Ô trắng: $\GraphVal{BanCo.white_count}$).
  ```

---

<a id="cmd-graphfarey"></a>
#### 4. `\GraphFarey` — Dãy Farey $F_n$, Cây Stern–Brocot & Lưới Frobenius–Sylvester
* **Mục đích:** Sinh dãy Farey cấp $n$ (kèm kiểm chứng tam giác nguyên cơ sở $bc - ad = 1$), dựng cây nhị phân **Stern–Brocot** đến độ sâu $d$, hoặc phân tích hình học bài toán đổi tiền **Frobenius–Sylvester** ($g(a,b) = ab - a - b$, $N(a,b) = \frac{(a-1)(b-1)}{2}$).
* **Cú pháp chuẩn:**
  ```latex
  \GraphFarey{<id>}[ order = <n> ]
  \GraphFarey{<id>}[ stern-brocot-depth = <d> ]
  \GraphFarey{<id>}[ frobenius = {<a>, <b>} ]
  ```
* **Bảng Tham số (`l3keys`):**

| Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `order` | Số nguyên dương | Trống | Cấp $n$ của dãy Farey $F_n$. |
| `stern-brocot-depth` | Số nguyên $\ge 1$ | Trống | Độ sâu $d$ của cây Stern–Brocot (có thể vẽ trực tiếp bằng `\GraphTikzDrawTree`). |
| `frobenius` | `{a, b}` | Trống | Cặp số nguyên tố cùng nhau $(a, b)$ để tính số Frobenius, số khuyết và lưới chữ nhật $[0,b]\times[0,a]$. |

* **Ví dụ ngắn:**
  ```latex
  \GraphFarey{F5}[ order = 5 ]
  Dãy Farey $F_5$: $\GraphPrint{F5.sequence}$ (gồm $\GraphVal{F5.count}$ phân số).
  ```

---

<a id="nhom-6"></a>
### 2.6. Nhóm 6 — Hệ Thống Truy Xuất Dữ Liệu Vạn Năng (Dot-Notation & Property Schema)

<a id="cmd-graphval"></a>
<a id="cmd-graphprint"></a>
<a id="cmd-graphget"></a>
#### Bộ Ba Truy Xuất Chuẩn Duy Nhất
* **`\GraphVal{<id>.<property>}`:** Trả về giá trị mộc, **mở rộng hoàn toàn (Fully Expandable)** dùng trực tiếp trong `\edef`, `\fpeval`, lệnh rẽ nhánh hoặc tọa độ TikZ.
* **`\GraphPrint[ format = frac | dec | tex | list ]{<id>.<property>}`:** In giá trị định dạng toán học chuẩn LaTeX (phân số $\frac{p}{q}$, chuỗi lộ trình $A \to C \to B$, tập đỉnh $\{A, B, C\}$, đa thức Ehrhart...).
* **`\GraphGet{<id>.<property>}[ into = \macro ]`:** Gán giá trị thuộc tính vào một macro LaTeX để tính toán hoặc đưa vào văn bản.

#### Bảng Tra Cứu Đầy Đủ Thuộc Tính Theo 10 Loại Đối Tượng (Property Schema)

| Loại Đối Tượng | Các Thuộc Tính Dot-Notation (`<id>.<property>`) | Ý Nghĩa Giá Trị Trả Về |
| :--- | :--- | :--- |
| **1. Đồ thị nền (`G`)** | `vertex_count`, `edge_count`, `deg.<v>`, `in_deg.<v>`, `out_deg.<v>`, `min_deg`, `max_deg`, `avg_deg`, `is_connected`, `component_count`, `is_tree`, `is_bipartite`, `is_planar`, `faces_count`, `bridges`, `cut_vertices`, `kappa`, `lambda`, `spanning_trees`, `prufer_code` | Toàn bộ chỉ số cấu trúc cơ bản & nâng cao của đồ thị `G` (tự động phân tích lười khi đọc). |
| **2. Đại số (`alg`)** | `triangles`, `corners_k12`, `trace_A2`, `trace_A3`, `is_friendship`, `lambda_max`, `lambda_min`, `spectrum`, `power_entry.<i>.<j>` | Đếm tam giác, góc $K_{1,2}$, vết ma trận, phổ giá trị riêng và số xích độ dài $k$. |
| **3. Duyệt (`tr`)** | `order`, `tree_edges`, `dist.<v>`, `parent.<v>`, `has_cycle` | Thứ tự thăm đỉnh BFS/DFS, cạnh cây duyệt, khoảng cách số cạnh. |
| **4. Euler (`eu`)** | `status` (`euler-circuit` \| `euler-path` \| `non-eulerian`), `status_tex`, `odd_count`, `odd_vertices`, `path`, `cpp_extra_weight`, `cpp_total_weight` | Phân loại Euler, danh sách đỉnh bậc lẻ, chuỗi đường đi và chi phí Người đưa thư. |
| **5. Hamilton (`ham`)** | `exists`, `path`, `weight`, `satisfies_dirac`, `satisfies_ore`, `longest_length` | Tồn tại Hamilton, hành trình/TSP, kiểm định Dirac/Ore, độ dài đường đi dài nhất. |
| **6. Đường ngắn nhất (`sp`, `fw`)** | `reachable`, `distance`, `path`, `step_count`, `dist.<u>.<v>`, `diameter`, `radius`, `centers` | Khoảng cách tối ưu, lộ trình, số bước Dijkstra, đường kính/bán kính/tâm (Floyd–Warshall). |
| **7. Cây khung (`mst`)** | `is_connected`, `weight`, `edge_count`, `edges` | Tổng trọng số MST và danh sách cạnh được kết nạp. |
| **8. Ghép, Luồng & Màu (`mt`, `fl`, `col`)** | `size`, `matching_edges`, `vertex_cover`, `hall_satisfied`, `hall_witness`, `hall_defect`, `max_flow`, `min_cut`, `disjoint_paths`, `chromatic_number`, `color.<v>`, `has_monochromatic`, `mono_clique` | Kết quả Kőnig–Hall, Menger Max-Flow Min-Cut, sắc số $\chi(G)$ và clique đơn sắc Ramsey. |
| **9. Cực trị & Giải đấu (`ext`, `trn`)** | `omega`, `max_clique`, `alpha`, `is_forbidden_free`, `mantel_bound`, `turan_bound`, `zarankiewicz_bound`, `max_cut_value`, `scores`, `is_landau_valid`, `kings`, `cyclic_triples`, `max_cyclic_triples` | Số clique, cận Mantel/Turán/Zarankiewicz, Max-Cut, dãy điểm Landau, Kings và bộ ba nghịch lý. |
| **10. Hình học & Lưới (`H`, `P`, `B`, `F`)** | `hull_vertices`, `diameter`, `antipodal_pairs`, `area`, `perimeter`, `jung_radius`, `interior`, `boundary`, `ehrhart`, `tileable`, `black_count`, `white_count`, `complex_sum`, `sequence`, `frobenius_number`, `missing_count` | Thông số Bao lồi, Thước kẹp xoay, Jung, Pick ($I, B, S$), Đa thức Ehrhart, bất biến lát gạch và Farey/Frobenius. |

---

<a id="nhom-7"></a>
### 2.7. Nhóm 7 — Trình Bày Sư Phạm SGK, Chứng Minh Tự Động & Khảo Thí THPT 2025+

<a id="cmd-graphprintdegreetable"></a>
#### 1. `\GraphPrintDegreeTable` — Bảng thống kê bậc đỉnh & Bổ đề Bắt tay
* **Mục đích:** Xuất bảng bậc $\deg(v)$ (hoặc $\deg^+, \deg^-$) của toàn bộ đỉnh và dòng tổng kiểm chứng $\sum \deg(v) = 2|E|$ (cùng danh sách đỉnh bậc lẻ).
* **Cú pháp chuẩn:** `\GraphPrintDegreeTable{<graph-id>}[ verify-handshaking = true, style = textbook | compact ]`
* **Bảng Tham số:** `verify-handshaking` (Boolean, mặc định `true`), `highlight-odd` (Boolean, mặc định `true` — tô nổi bật các đỉnh bậc lẻ), `style` (`textbook` | `compact`).

---

<a id="cmd-graphprintmatrix"></a>
#### 2. `\GraphPrintMatrix` — In các ma trận đồ thị chuẩn toán học
* **Mục đích:** In ma trận kề $A$, ma trận trọng số $W$, ma trận liên thuộc $M$, ma trận Laplacian $L$, ma trận khoảng cách Floyd–Warshall $D$, hoặc ma trận lũy thừa $A^k$.
* **Cú pháp chuẩn:** `\GraphPrintMatrix{<id>}[ type = adj | weight | inc | laplacian | dist | power, env = pmatrix | bmatrix | table ]`
* **Bảng Tham số:** `type` (loại ma trận), `env` (`pmatrix`, `bmatrix`, hoặc `table` có gắn tên đỉnh hàng/cột), `inf-symbol` (mặc định `\infty`), `highlight-diag` (Boolean, mặc định `false`).

---

<a id="cmd-graphprinttracetable"></a>
#### 3. `\GraphPrintTraceTable` — Bảng vết giải thuật từng bước thống nhất
* **Mục đích:** Xuất bảng trình bày từng bước chạy chuẩn sách giáo khoa cho mọi thuật toán hỗ trợ vết: **Dijkstra**, **Prim**, **Kruskal (DSU)**, **Fleury**, **BFS/DFS**, **Giải mã Prüfer**, **Đường tăng cặp ghép**, và **Chuỗi Kempe**.
* **Cú pháp chuẩn:** `\GraphPrintTraceTable{<res-id>}[ style = textbook | compact, highlight-fixed = true, max-steps = all ]`
* **Bảng Tham số:** `style` (`textbook` | `compact`), `highlight-fixed` (tô đậm ô cố định nhãn `*` trong Dijkstra hoặc cạnh được chọn trong Kruskal), `show-reason` (ghi chú lý do loại cạnh tạo chu trình/cạnh cầu), `max-steps` (số bước hiển thị).

---

<a id="cmd-graphprintproofbox"></a>
#### 4. `\GraphPrintProofBox` — Khung lập luận chứng minh sư phạm tự động
* **Mục đích:** Tự động soạn văn bản lời giải tự luận chặt chẽ theo văn phong SGK / Olympic cho các kết luận đã kiểm chứng: phân loại Euler (đếm đỉnh bậc lẻ), bất đẳng thức đồ thị phẳng ($V-E+F=2$), bác bỏ ghép cặp bằng tập chứng nhân Hall $S^*$, tính diện tích bằng Công thức Pick, hay bác bỏ lát gạch bằng bất biến tô màu Caro / Căn đơn vị phức.
* **Cú pháp chuẩn:** `\GraphPrintProofBox{<res-id>}[ style = textbook | olympiad, lang = vi | en ]`
* **Bảng Tham số:** `style` (`textbook` — văn phong SGK GDPT 2018; `olympiad` — cô đọng, chặt chẽ kiểu VMO/IMO), `lang` (`vi` | `en`), `show-formula` (in công thức tổng quát trước khi thay số).

---

<a id="cmd-graphbuildtruefalse"></a>
<a id="cmd-graphprinttruefalseitems"></a>
<a id="cmd-graphformatshortanswer"></a>
#### 5. Bộ 3 Lệnh Khảo Thí Đề Thi Tốt Nghiệp THPT 2025+
* **`\GraphBuildTrueFalse{<q-id>}[ graph = <G>, algo = <res-id>, shuffle = false ]`:**
  Tự động sinh 4 mệnh đề Đúng/Sai (Phần II) phân hóa chuẩn 4 mức độ nhận thức:
  - *Ý a) [Nhận biết]:* Số đỉnh, số cạnh hoặc bậc của một đỉnh cụ thể.
  - *Ý b) [Thông hiểu]:* Tính liên thông, tính Euler/nửa Euler, tính cây hoặc tính lưỡng phân.
  - *Ý c) [Vận dụng]:* Trọng số cạnh biên, độ dài một đường đi cụ thể hoặc bước cố định nhãn trong Dijkstra/Kruskal.
  - *Ý d) [Vận dụng cao]:* Giá trị tối ưu (độ dài đường đi ngắn nhất, tổng trọng số MST, số cây khung Kirchhoff hoặc số điểm nguyên Pick).
* **`\GraphPrintTrueFalseItems{<q-id>}[ layout = 1col | 2col, show-answers = true | false ]`:**
  In 4 mệnh đề a), b), c), d) ra đề thi (hoặc kèm bảng đáp án Đúng/Sai và giải thích ngắn).
* **`\GraphFormatShortAnswer{<res-id>}[ prop = distance | weight | spanning_trees | area, round = 2, sep = comma, into = \macro ]`:**
  Chuẩn hóa giá trị số thành chuỗi tối đa **4 ký tự** (kể cả dấu `-` và dấu phẩy `,`) đúng quy chuẩn phiếu trả lời trắc nghiệm Phần III THPT 2025+; tự động phát cảnh báo nếu giá trị vượt quá 4 ô tô.

---

<a id="nhom-8"></a>
### 2.8. Nhóm 8 — Động Cơ Đồ Họa TikZ Độc Lập & Theme Engine 3 Tầng

Toàn bộ tầng đồ họa `fastgraph-tikz-driver` hoạt động **độc lập 100%** (không phụ thuộc `cornellnote` hay bất kỳ gói lớp tài liệu ngoài nào), vận hành theo **Kiến trúc Theme 3 Tầng**:
$$\text{Tầng 1: Role Styles } (\texttt{primary, secondary, auxiliary, highlight, alert, canvas}) \longrightarrow \text{Tầng 2: Element Defaults } (\texttt{vertex, edge, weight, arrow, tile}) \longrightarrow \text{Tầng 3: Local TikZ Overrides}$$

#### Bảng 5 Chủ Đề Dựng Sẵn (`preset = <theme>`)

| Preset | Bối cảnh sử dụng | Nền (`canvas`) | Đỉnh & Cạnh chính (`primary`) | Tô sáng lời giải (`highlight`) | Nhãn trọng số (`weight`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `sgk-vietnam` *(mặc định)* | SGK & Giáo án Toán 11.3 | Trắng | Nét đen/xanh đậm `0.9pt`, đỉnh trắng viền đen | Đỏ đậm `1.5pt` | Nền trắng che nét `halo` |
| `exam-bw` | In đề thi & photocopy đen trắng | Trắng | Đen tuyền sắc nét, không dùng màu dễ bết | Nét đôi `double` hoặc nét rất dày `1.8pt` đen | Chữ nhỏ đậm, nền trắng |
| `modern-color` | Sách chuyên đề màu hiện đại | Kem nhạt `#FAFBFD` | Đỉnh xanh Indigo, cạnh xám Slate `0.9pt` | Cam Amber / Xanh Teal nổi bật | Bo góc nhẹ, nền đồng màu `canvas` |
| `beamer-slide` | Trình chiếu lớp học (Beamer) | Trong suốt | Đỉnh to `7.5mm`, nét dày `1.3pt`, chữ đậm | Đỏ tươi `2.0pt` có mũi tên lớn | Phông `\normalsize\bfseries` |
| `blueprint-dark` | Video bài giảng nền tối | Xanh đậm `#0F172A` | Đỉnh & cạnh trắng/Cyan sáng | Vàng phát sáng `#FACC15` | Chữ trắng, nền trùng `#0F172A` |

---

<a id="cmd-graphtikzset"></a>
<a id="cmd-graphtikzdefinestyle"></a>
#### 1. `\GraphTikzSet` & `\GraphTikzDefineStyle` — Cấu hình & Định nghĩa Theme Cá Nhân
* **Cú pháp:**
  ```latex
  \GraphTikzSet[ preset = sgk-vietnam, width = 7cm, show-weights = true ]
  \GraphTikzDefineStyle{MyOlympiad}[ inherits = exam-bw,
    highlight = { very thick, black, double }, vertex-size = 6mm ]
  ```

---

<a id="cmd-graphtikzdraw"></a>
#### 2. `\GraphTikzDraw` — Vẽ đồ thị toàn diện & Tô sáng mọi kết quả thuật toán
* **Mục đích:** Lệnh vẽ chính thông minh (tự mở/đóng `tikzpicture` nếu đứng độc lập; tự uốn cong cạnh song song, tự vẽ khuyên đẹp, tự chống đè chữ trọng số bằng `halo`).
* **Cú pháp chuẩn:**
  ```latex
  \GraphTikzDraw{<graph-id>}[ <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Nhóm khóa | Khóa | Kiểu / Giá trị | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- | :--- |
| **Theme & Khung** | `preset` / `style` | Tên preset / style | `sgk-vietnam` | Chọn chủ đề 3 tầng hoặc style cá nhân. |
| | `width`, `scale` | Kích thước / Số thực | `auto`, `1` | Tự động co giãn vừa bề rộng giấy in. |
| **Hiển thị Đỉnh/Cạnh** | `vertex-size` | Kích thước TeX | `6.5mm` | Đường kính nút đỉnh. |
| | `show-weights` | Boolean | `auto` | Hiện trọng số trên cạnh kèm nền trắng `halo`. |
| | `show-degrees` | Boolean | `false` | Hiện chỉ số bậc $\deg(v)$ nhỏ cạnh mỗi đỉnh. |
| | `edge-bend` | Góc (độ) \| `auto` | `auto` | Tự tách góc cong cho cạnh bội và cung 2 chiều $u \leftrightarrow v$. |
| **Tích hợp Thuật toán** | `highlight` | `<res-id>` | Trống | Tự động tô sáng cạnh/đỉnh thuộc kết quả (`sp`, `mst`, `ham`, `mt`, `fl`, `ext`). |
| | `number-euler` | `<eu-id>` | Trống | Đánh số thứ tự bước đi `(1), (2), (3)...` và chiều mũi tên lên từng cạnh chu trình Euler! |
| | `coloring` | `<col-id>` | Trống | Tự động tô màu đỉnh (hoặc cạnh Ramsey) theo kết quả `\GraphColoring`. |
| | `highlight-bridges` | Boolean | `false` | Tô nổi bật các cạnh cầu và đỉnh khớp của đồ thị. |
| **Ghi đè Cục bộ** | `vertex-style`, `edge-style`, `highlight-style`, `weight-style` | Chuỗi TikZ | Theo theme | Ghi đè trực tiếp Tầng 3 cho từng thành phần. |

---

<a id="cmd-graphtikzdrawstep"></a>
#### 3. `\GraphTikzDrawStep` — Vẽ lũy tiến từng bước (SGK & Slide Beamer)
* **Mục đích:** Hiển thị trạng thái đồ thị tại bước thứ $k$, dãy bước $1..k$, hoặc sinh tự động các lớp `\only<1>...\only<k>` cho trình chiếu Beamer.
* **Cú pháp chuẩn:** `\GraphTikzDrawStep{<graph-id>}[ trace = <res-id>, step = <k | 1..k | beamer>, show-labels = true ]`

---

<a id="cmd-graphtikzdrawtree"></a>
#### 4. `\GraphTikzDrawTree` — Vẽ cây phân tầng chuyên biệt
* **Mục đích:** Dựng cây có gốc với bố cục phân tầng tự động cân đối (chuyên dùng cho Cây Prüfer, Cây duyệt BFS/DFS, Cây khung MST và Cây Stern–Brocot).
* **Cú pháp chuẩn:** `\GraphTikzDrawTree{<tree-id>}[ root = <v>, orientation = down | right, level-sep = 1.2cm, sibling-sep = 1.0cm ]`

---

<a id="cmd-graphtikzdrawhull"></a>
#### 5. `\GraphTikzDrawHull` — Trực quan hóa Bao lồi, Thước kẹp xoay, Jung & Reuleaux
* **Mục đích:** Vẽ tập điểm, đa giác bao lồi, hai đường tựa song song (Rotating Calipers) tại cặp điểm antipodal, đoạn thẳng đường kính cực đại, đường tròn phủ Jung, miền Trăng khuyết Lune hoặc Tam giác Reuleaux.
* **Cú pháp chuẩn:**
  ```latex
  \GraphTikzDrawHull{<hull-id>}[ show-calipers = true, show-diameter = true,
    show-jung = false, show-lune = false, show-reuleaux = false, preset = textbook ]
  ```

---

<a id="cmd-graphtikzdrawgrid"></a>
#### 6. `\GraphTikzDrawGrid` — Trực quan hóa Mạng lưới $\mathbb{Z}^2$, Lát gạch, Pick & Farey
* **Mục đích:** Vẽ bảng ô vuông khuyết kèm tô màu Caro / trọng số phức và các viên gạch Domino đã lát (`\GraphGridTile`), vẽ đa giác nguyên kèm chấm nổi bật điểm trong $I$ và điểm biên $B$ (`\GraphLatticePolygon`), hoặc vẽ hệ tia nguyên & tam giác cơ sở Farey (`\GraphFarey`).
* **Cú pháp chuẩn:**
  ```latex
  \GraphTikzDrawGrid{<board-or-poly-or-farey-id>}[
    cell-size = 7mm,
    coloring = none | chessboard | diagonal-k | complex-roots,
    show-tiling = true,
    show-pick-points = true,
    preset = sgk-vietnam
  ]
  ```

---

<a id="cmd-graphtikzexportcoords"></a>
#### 7. `\GraphTikzExportCoords` — Xuất tọa độ đỉnh sang Native TikZ
* **Mục đích:** Xuất toàn bộ đỉnh của đồ thị/bao lồi thành các `\coordinate (<prefix><v>)` trong môi trường `tikzpicture` hiện hành để giáo viên tùy biến tự do bằng lệnh TikZ thuần.
* **Cú pháp chuẩn:** `\GraphTikzExportCoords{<id>}[ prefix = {} ]`

---

<a id="phan-3"></a>
## PHẦN 3: BỘ 4 KỊCH BẢN THỰC CHIẾN HOÀN CHỈNH (END-TO-END MWEs)

Tất cả các ví dụ dưới đây đều **độc lập 100%** (chỉ cần `\usepackage{fastgraph}`), không phụ thuộc bất kỳ gói ngoài nào.

<a id="mwe-1"></a>
### 3.1. Kịch bản 1: Thuật toán Dijkstra, Bảng Vết SGK & Đề Thi THPT 2025+

```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{amsmath}
\usepackage{fastgraph}

\begin{document}
\section*{Bài toán 1: Tìm đường đi ngắn nhất (Chuyên đề 11.3)}

% 1. Khai báo đồ thị 1 lần duy nhất (Single Graph ID)
\GraphNew{MangLuoi}[
  vertices = { A/(0,1.5), B/(2.4,3), C/(2.4,0), D/(4.8,3), E/(4.8,0), F/(7.2,1.5) },
  edges    = { A--B/4, A--C/2, B--C/1, B--D/5, C--D/8, C--E/10, D--E/2, D--F/6, E--F/3 }
]

% 2. Chạy Dijkstra & sinh câu hỏi khảo thí 2025+
\GraphDijkstra{MangLuoi}[ start = A, end = F, into = spAF ]
\GraphBuildTrueFalse{CauTF1}[ graph = MangLuoi, algo = spAF ]

% 3. Vẽ đồ thị tô sáng lộ trình tối ưu (tự mở/đóng tikzpicture)
\begin{center}
  \GraphTikzDraw{MangLuoi}[ preset = modern-color, show-weights = true, highlight = spAF ]
\end{center}

Độ dài đường đi ngắn nhất từ $A$ đến $F$ là $\GraphPrint{spAF.distance}$ theo lộ trình
$\GraphPrint{spAF.path}$.

% 4. Bảng chạy Dijkstra từng bước chuẩn SGK
\GraphPrintTraceTable{spAF}[ style = textbook, highlight-fixed = true ]

% 5. Phần II (Đúng/Sai 4 ý) & Phần III (Trả lời ngắn <= 4 ký tự)
\GraphPrintTrueFalseItems{CauTF1}[ layout = 2col, show-answers = true ]
\GraphFormatShortAnswer{spAF}[ prop = distance, into = \DapAnNgan ]
Đáp án Phần III: \fbox{\textbf{\DapAnNgan}}.
\end{document}
```

---

<a id="mwe-2"></a>
### 3.2. Kịch bản 2: Cây Prüfer, Định Lý Kirchhoff & Đại Số Ma Trận $A^3$

```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{amsmath}
\usepackage{fastgraph}

\begin{document}
\section*{Bài toán 2: Phổ Đồ Thị, Ma Trận Laplacian Kirchhoff & Mã Prüfer}

% 1. Giải mã dãy Prüfer độ dài 4 thành cây 6 đỉnh
\GraphFromPrufer{CayT}[ code = {2, 2, 4, 1} ]
\begin{center}
  \GraphTikzDrawTree{CayT}[ root = 2, preset = sgk-vietnam ]
\end{center}

% 2. Phân tích số cây khung Kirchhoff & đếm tam giác qua A^3 cho đồ thị bánh xe W_5
\GraphNew{W5}[ preset = wheel:5, layout = circle ]
\GraphAnalyze{W5}[ count-spanning-trees = true, check-planar = true ]
\GraphAlgebra{W5}[ power = 3, laplacian = true, into = algW5 ]

Số cây khung theo Định lý Kirchhoff: $\tau(W_5) = \GraphPrint{W5.spanning_trees}$.
Số tam giác trong $W_5$: $T(W_5) = \frac{1}{6}\mathrm{Tr}(A^3) = \GraphVal{algW5.triangles}$.
\[
  L(W_5) = \GraphPrintMatrix{algW5}[ type = laplacian, env = pmatrix ]
\]
\end{document}
```

---

<a id="mwe-3"></a>
### 3.3. Kịch bản 3: Lưỡng Phân Hall–Kőnig, Tournament & Ramsey $R(3,3)$

```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{amsmath}
\usepackage{fastgraph}

\begin{document}
\section*{Bài toán 3: Cặp Ghép Hall–Kőnig & Giải Đấu Tournament}

% 1. Kiểm chứng điều kiện Hall trên đồ thị lưỡng phân
\GraphNew{GhepCap}[
  vertices = { X1, X2, X3, X4, Y1, Y2, Y3, Y4 }, layout = bipartite,
  edges    = { X1--Y1, X2--Y1, X2--Y2, X3--Y1, X3--Y2, X4--Y2, X4--Y3, X4--Y4 }
]
\GraphMatching{GhepCap}[ verify-hall = true, into = mtH ]
\GraphPrintProofBox{mtH}[ style = olympiad ]

% 2. Phân tích giải đấu vòng tròn 5 đội (Tournament)
\GraphNew{Giai5}[
  directed = true, layout = circle, vertices = {A,B,C,D,E},
  edges = { A->B, A->C, B->C, B->D, C->D, C->E, D->E, D->A, E->A, E->B }
]
\GraphTournament{Giai5}[ into = trn5 ]
Số bộ ba nghịch lý: $\GraphVal{trn5.cyclic_triples}$ (cực đại lý thuyết: $\GraphVal{trn5.max_cyclic_triples}$).
Đường đi Hamilton Rédei: $\GraphPrint{trn5.redei_path}$; Tập King: $\GraphPrint{trn5.kings}$.
\end{document}
```

---

<a id="mwe-4"></a>
### 3.4. Kịch bản 4: Bao Lồi Thước Kẹp Xoay, Công Thức Pick & Lát Gạch Domino

```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{amsmath}
\usepackage{fastgraph}

\begin{document}
\section*{Bài toán 4: Hình Học Tổ Hợp & Mạng Lưới Ô Vuông $\mathbb{Z}^2$}

% 1. Bao lồi + Thước kẹp xoay (Rotating Calipers) + Hình tròn phủ Jung
\GraphConvexHull{HullS}[
  points   = { A/(0,0), B/(5,1), C/(4,4), D/(2,3), E/(0,3), F/(2,1) },
  calipers = true, jung = true
]
\begin{center}
  \GraphTikzDrawHull{HullS}[ preset = modern-color, show-calipers = true, show-jung = true ]
\end{center}

% 2. Đa giác nguyên Pick & Đa thức Ehrhart
\GraphLatticePolygon{DaGiac}[ vertices = {(0,0), (5,1), (3,4), (1,3)}, ehrhart = true ]
\begin{center}
  \GraphTikzDrawGrid{DaGiac}[ show-pick-points = true, preset = exam-bw ]
\end{center}
Công thức Pick: $S = I + \frac{B}{2} - 1 = \GraphVal{DaGiac.interior} + \frac{\GraphVal{DaGiac.boundary}}{2} - 1 = \GraphPrint{DaGiac.area}$.
Đa thức Ehrhart: $L_P(t) = \GraphPrint{DaGiac.ehrhart}$.

% 3. Bàn cờ 8x8 khuyết 2 góc đối diện (Bất biến Tô màu Caro)
\GraphGridTile{BanCo8}[ rows = 8, cols = 8, holes = {(1,1), (8,8)}, tile = 1x2 ]
\GraphPrintProofBox{BanCo8}[ style = olympiad ]
\end{document}
```

---

<a id="phan-4"></a>
## PHẦN 4: KIẾN TRÚC HỆ THỐNG & ĐẶC TẢ KỸ THUẬT LÕI (DÀNH CHO DEVELOPER)

<a id="muc-4-1"></a>
### 4.1. Kiến Trúc Phân Tầng 7 Lớp (7-Layer DAG Architecture)

Hệ thống được tổ chức theo đồ thị phụ thuộc không chu trình (Strict DAG), đảm bảo **tầng dưới tuyệt đối không phụ thuộc tầng trên** và **lõi tính toán `src/` hoàn toàn sạch mã TikZ**:

```
┌────────────────────────────────────────────────────────────────────────────┐
│ TẦNG L6: USER FRONTEND, KHẢO THÍ 2025+ & DRIVERS ĐỘC LẬP                   │
│ • fastgraph-user.sty (34 lệnh \Graph... chuẩn 100% Targeted Key-Value)     │
│ • fastgraph-tikz-driver.sty (3-Tier Theme Engine, 5 Presets, 8 lệnh vẽ)    │
│ • fastgraph-table-driver.sty (Bảng vết SGK, Ma trận, ProofBox, Exam 2025+) │
└─────────────────────────────────────▲──────────────────────────────────────┘
                                      │ (Chỉ đọc Payload & Public Contract)
┌─────────────────────────────────────┴──────────────────────────────────────┐
│ TẦNG L5: PAYLOAD EXPORTER & UNIVERSAL DOT-NOTATION ACCESSORS               │
│ • 10 Schema Payload tự chứa (prop) + Bộ ba \GraphVal / \GraphPrint / Get   │
└─────────────────────────────────────▲──────────────────────────────────────┘
                                      │
┌─────────────────────────────────────┴──────────────────────────────────────┐
│ TẦNG L4: 10 BỘ GIẢI CHUYÊN BIỆT (SPECIALIZED SOLVER ENGINES)               │
│ • Connectivity & Kirchhoff │ Algebraic & Spectral │ Traversal (BFS/DFS)    │
│ • Euler & Chinese Postman  │ Hamilton, TSP & LongestPath │ ShortestPath    │
│ • MST (Prim/Kruskal DSU)   │ Matching (Hall-Konig) & Flow (Menger)         │
│ • Coloring (Kempe/Ramsey)  │ Extremal & Tournament │ Geometry & Lattice    │
└───────────────▲─────────────────────▲─────────────────────▲────────────────┘
                │                     │                     │
┌───────────────┴───────┐  ┌──────────┴──────────┐  ┌───────┴────────────────┐
│ TẦNG L3a: ADJACENCY & │  │ TẦNG L3b: AUTO-     │  │ TẦNG L3c: TRACE LOGGER │
│ EXACT MATRIX ENGINE   │  │ LAYOUT & PLANAR     │  │ & PROOF GENERATOR      │
└───────────────▲───────┘  └──────────▲──────────┘  └───────▲────────────────┘
                └─────────────────────┼─────────────────────┘
┌─────────────────────────────────────┴──────────────────────────────────────┐
│ TẦNG L2: REGISTRY & LAZY CACHE STORE (Chunked l3prop / l3seq)              │
├────────────────────────────────────────────────────────────────────────────┤
│ TẦNG L1: NATURAL GRAPH PARSER & DUAL-ENTRY L3KEYS DISPATCHER               │
├────────────────────────────────────────────────────────────────────────────┤
│ TẦNG L0: KERNEL (Exact Rational Rat, BigInt GCD, Priority Queue, DSU)      │
└────────────────────────────────────────────────────────────────────────────┘
```

---

<a id="muc-4-2"></a>
### 4.2. Đặc Tả Các Động Cơ & Cấu Trúc Dữ Liệu Nội Bộ (`expl3`)

1. **Tầng `L0` — Kernel Số Học & Cấu Trúc Rời Rạc:**
   - **Số học hữu tỉ chính xác (`Rat`):** Lưu trọng số, định thức Kirchhoff $\det(L_{ii})$, tọa độ đỉnh bao lồi và diện tích Pick dưới dạng phân số tối giản $p/q$ ($q > 0, \gcd(|p|, q) = 1$) kết hợp số cực đại $\infty$ (`inf`) cho bài toán đường đi ngắn nhất.
   - **Disjoint-Set Union (`DSU`):** Cài đặt tìm đại diện nén đường (`path compression`) và hợp theo hạng (`union by rank`) cho Kruskal MST và đếm thành phần liên thông.
   - **Binary Min-Heap (`Priority Queue`):** Tối ưu vòng lặp trích xuất đỉnh khoảng cách nhỏ nhất cho Dijkstra và Prim hoàn toàn bằng `l3int`/`l3fp` (tùy chọn tăng tốc Lua khi chạy trên `LuaLaTeX`).

2. **Tầng `L3` — Động cơ Dàn Trang Tự Động (`Auto-Layout`) & Chiếu Lưới:**
   - Hỗ trợ 6 chế độ sinh tọa độ 2D: `circle`/`polygon` (đa giác đều), `bipartite` (hai hàng/cột phân lớp $X, Y$), `grid` (lưới tọa độ $m \times n$), `tree` (phân tầng đệ quy theo độ sâu Reingold–Tilford rút gọn), `spring` (mô phỏng lực đẩy Fruchterman–Reingold cố định `seed`), và `planar` (bố cục đa giác phẳng cơ bản).
   - Tự động tính góc uốn `bend left` / `bend right` phân tầng khi phát hiện đa cạnh song song hoặc cặp cung ngược chiều $(u \to v, v \to u)$.

3. **Tầng `L4` — Đặc Tả Thuật Toán Cốt Lõi Cho Các Module Mới:**
   - **Kirchhoff Matrix-Tree (`\fastgraph_kirchhoff_count:nN`):** Dựng ma trận Laplacian $L = D - A$, xóa hàng cuối và cột cuối tạo $L_{nn}$, khử Gauss chính xác trên $\mathbb{Q}$ để tính $\det(L_{nn}) \in \mathbb{Z}_{\ge 0}$ (không bao giờ dính sai số dấu phẩy động).
   - **Hall Witness Extractor (`\fastgraph_matching_hall:nN`):** Sau khi tìm cặp ghép cực đại $M$ bằng thuật toán đường tăng, chạy BFS tìm cây đường đi xen kẽ từ một đỉnh $u_0 \in X$ chưa được ghép; tập các đỉnh $X$ chạm tới được chính là tập chứng nhân vi phạm Hall $S^*$ thỏa mãn $|N(S^*)| = |S^*| - 1 < |S^*|$.
   - **Rotating Calipers (`\fastgraph_geo_calipers:nN`):** Sau bước Graham Scan $O(n \log n)$ dùng hoàn toàn tích có hướng 2D (không dùng `acos`/`atan2`), quét 2 con trỏ $(i, j)$ một chiều quanh biên đa giác lồi trong $O(m)$ để tìm toàn bộ cặp antipodal và đường kính cực đại.
   - **Pick & Ehrhart (`\fastgraph_lattice_pick:nN`):** Tính $B = \sum_{i} \gcd(|x_{i+1}-x_i|, |y_{i+1}-y_i|)$, tính diện tích chính xác $S$ qua công thức Shoelace, suy ngược $I = S - \frac{B}{2} + 1$, và lắp trực tiếp đa thức Ehrhart bậc 2 $L_P(t) = S t^2 + \frac{B}{2} t + 1$.
   - **Roots-of-Unity Invariant (`\fastgraph_grid_klarner:nN`):** Kiểm tra điều kiện chia hết modulo $k$ trên tổng hình thức $\sum \omega^{x+y}$ (sử dụng biểu diễn vectơ hệ số trong vòng đa thức $\mathbb{Z}[\omega]/(\Phi_k(\omega))$ thuần số nguyên, tuyệt đối không dùng số thực lượng giác nên kiểm tra bằng $0$ chính xác 100%!).

---

<a id="muc-4-3"></a>
### 4.3. Bảng Ánh Xạ Đầy Đủ: Lệnh Người Dùng $\leftrightarrow$ Hàm Lõi `expl3`

| Nhóm | Lệnh Người Dùng (`LaTeX2e`) | Hàm Lõi `expl3` Tương Ứng | Module Mã Nguồn |
| :--- | :--- | :--- | :--- |
| **1. Khởi tạo** | `\GraphNew` | `\fastgraph_graph_new:nn` | `fastgraph-core.sty` |
| | `\GraphFromPoints` | `\fastgraph_geo_graph_from_points:nn` | `fastgraph-geo.sty` |
| | `\GraphFromPrufer` | `\fastgraph_tree_from_prufer:nn` | `fastgraph-tree.sty` |
| | `\GraphTransform` | `\fastgraph_graph_transform:nn` | `fastgraph-core.sty` |
| **2. Đại số** | `\GraphAnalyze` | `\fastgraph_analyze_run:nn` | `fastgraph-analyze.sty` |
| | `\GraphAlgebra` | `\fastgraph_algebra_run:nn` | `fastgraph-algebra.sty` |
| **3. Cơ bản** | `\GraphTraverse` | `\fastgraph_algo_traverse:nn` | `fastgraph-algo-basic.sty` |
| | `\GraphEuler` | `\fastgraph_algo_euler:nn` | `fastgraph-algo-euler.sty` |
| | `\GraphHamilton` | `\fastgraph_algo_hamilton:nn` | `fastgraph-algo-hamilton.sty` |
| | `\GraphDijkstra` | `\fastgraph_algo_dijkstra:nn` | `fastgraph-algo-path.sty` |
| | `\GraphFloydWarshall` | `\fastgraph_algo_floyd:nn` | `fastgraph-algo-path.sty` |
| | `\GraphMST` | `\fastgraph_algo_mst:nn` | `fastgraph-algo-mst.sty` |
| **4. Olympic** | `\GraphMatching` | `\fastgraph_algo_matching:nn` | `fastgraph-algo-matching.sty` |
| | `\GraphFlow` | `\fastgraph_algo_flow:nn` | `fastgraph-algo-flow.sty` |
| | `\GraphColoring` | `\fastgraph_algo_coloring:nn` | `fastgraph-algo-coloring.sty` |
| | `\GraphExtremal` | `\fastgraph_algo_extremal:nn` | `fastgraph-algo-extremal.sty` |
| | `\GraphTournament` | `\fastgraph_algo_tournament:nn` | `fastgraph-algo-tournament.sty` |
| **5. Hình học** | `\GraphConvexHull` | `\fastgraph_geo_hull:nn` | `fastgraph-geo.sty` |
| **& Lưới** | `\GraphLatticePolygon` | `\fastgraph_lattice_polygon:nn` | `fastgraph-lattice.sty` |
| | `\GraphGridTile` | `\fastgraph_grid_tile:nn` | `fastgraph-grid.sty` |
| | `\GraphFarey` | `\fastgraph_lattice_farey:nn` | `fastgraph-lattice.sty` |
| **6. Truy xuất** | `\GraphVal` / `\GraphPrint` / `\GraphGet` | `\fastgraph_prop_val:n`, `_print:nn`, `_get:nnN` | `fastgraph-access.sty` |
| **7. Sư phạm** | `\GraphPrintDegreeTable` / `\GraphPrintMatrix` | `\fastgraph_tbl_degree:nn`, `_matrix:nn` | `fastgraph-table-driver.sty` |
| **& Khảo thí** | `\GraphPrintTraceTable` / `\GraphPrintProofBox` | `\fastgraph_tbl_trace:nn`, `\fastgraph_proof_box:nn` | `fastgraph-table-driver.sty` |
| | `\GraphBuildTrueFalse` / `_Print...` / `_ShortAnswer` | `\fastgraph_exam_tf_build:nn`, `_print:nn`, `_short:nn` | `fastgraph-exam.sty` |
| **8. Đồ họa** | `\GraphTikzSet` / `\GraphTikzDefineStyle` | `\fastgraph_tikz_set:n`, `_define_style:nn` | `fastgraph-tikz-driver.sty` |
| | `\GraphTikzDraw` / `_Step` / `_Tree` | `\fastgraph_tikz_draw:nn`, `_step:nn`, `_tree:nn` | `fastgraph-tikz-driver.sty` |
| | `\GraphTikzDrawHull` / `_Grid` / `_ExportCoords` | `\fastgraph_tikz_hull:nn`, `_grid:nn`, `_export:nn` | `fastgraph-tikz-driver.sty` |

---

<a id="muc-4-4"></a>
### 4.4. Lộ Trình Triển Khai & Kiểm Thử 5 Pha (Roadmap & QA Matrix)

* [ ] **Pha 1 — Lõi Dữ Liệu, Parser 100% Key-Value & Bộ Truy Xuất Dot-Notation (`L0`–`L3`):**
  * Cài đặt Kernel số học hữu tỉ `Rat`, cấu trúc DSU, Min-Heap và Dual-Entry `l3keys` Dispatcher.
  * Cài đặt `\GraphNew` (bao gồm 11 họ mẫu `preset`), `\GraphTransform`, `\GraphAnalyze` (bậc, liên thông, cầu/khớp, lưỡng phân, Kirchhoff), và bộ ba `\GraphVal`/`\GraphPrint`/`\GraphGet`.
  * *QA:* Kiểm chứng định lý bắt tay, $\tau(K_n) = n^{n-2}$, $\tau(K_{m,n}) = m^{n-1}n^{m-1}$, mã hóa/giải mã Prüfer 2 chiều.
* [ ] **Pha 2 — Thuật Toán Chuyên Đề 11.3 & Đại Số Đồ Thị (`L4` Core):**
  * Cài đặt `\GraphAlgebra` ($A^k, L, M$, đếm tam giác, $K_{1,2}$), `\GraphTraverse` (BFS/DFS), `\GraphEuler` (Hierholzer/Fleury + Chinese Postman), `\GraphHamilton` (Dirac/Ore/TSP/Longest Path), `\GraphDijkstra`, `\GraphFloydWarshall`, `\GraphMST` (Prim/Kruskal).
  * *QA:* 20 bộ kiểm thử chuẩn Chuyên đề 11.3 trên `pdfLaTeX`, `XeLaTeX`, `LuaLaTeX`.
* [ ] **Pha 3 — Module Olympic Nâng Cao (`L4` Advanced):**
  * Cài đặt `\GraphMatching` (Kőnig & tập chứng nhân Hall), `\GraphFlow` (Edmonds–Karp & Menger), `\GraphColoring` (tô đỉnh, Chuỗi Kempe, Ramsey $R(3,3)$), `\GraphExtremal` (Mantel/Turán/Zarankiewicz/Max-Cut), và `\GraphTournament` (Landau, Rédei, Camion, Kings, bộ ba nghịch lý).
  * *QA:* Đối chiếu trên các cấu hình kinh điển ($K_5, K_{3,3}$, Petersen, $T(8,3)$, giải đấu chính quy $n=5,7$, $K_5$ không tam giác đơn sắc).
* [ ] **Pha 4 — Module Hình Học Tổ Hợp & Mạng Lưới Ô Vuông (`L4` Geo & Lattice):**
  * Cài đặt `\GraphFromPoints`, `\GraphConvexHull` (Graham Scan, Rotating Calipers, Jung, Lune, Reuleaux), `\GraphLatticePolygon` (Pick & Ehrhart), `\GraphGridTile` (Caro, Căn đơn vị phức vòng đa thức nguyên, lát Domino bằng cặp ghép) và `\GraphFarey` (Farey, Stern–Brocot, Frobenius).
  * *QA:* Kiểm chứng các bài toán chuẩn (bàn cờ $8\times 8$ khuyết 2 góc, Định lý Klarner, tam giác Farey diện tích $1/2$, đa thức Ehrhart).
* [ ] **Pha 5 — Drivers Sư Phạm, Khảo Thí 2025+ & Theme Engine 3 Tầng (`L6`):**
  * Cài đặt trọn bộ 7 lệnh Sư phạm/Khảo thí (`\GraphPrintTraceTable`, `\GraphPrintProofBox`, `\GraphBuildTrueFalse`...) và 8 lệnh Đồ họa TikZ độc lập kèm 5 Preset (`sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`).
  * *QA:* Biên dịch thành công 100% 4 MWE thực chiến ở Phần 3 không lỗi, không tràn lề trên cả 3 engine TeX.