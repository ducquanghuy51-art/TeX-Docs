# `fastGraph` (v2.0) — Đặc Tả API & Cẩm Nang Toàn Diện Lý Thuyết Đồ Thị & Hình Học Tổ Hợp LaTeX

> **Thẻ Tóm Tắt Nhanh (Executive Card)** · Phiên bản đặc tả: `v2.0 (Master Specification)` · `schema_version = 2` · `20/11/2026`
>
> * **Định danh gói:** `fastgraph` (Lõi tính toán thuần `expl3` + số học hữu tỉ chính xác) $\cdot$ tự động tích hợp `fastgraph-table-driver` (bảng vết, lời giải, khảo thí) và `fastgraph-tikz-driver` (đồ họa TikZ & Theme Engine 3 tầng độc lập).
> * **Phạm vi bao phủ (43 lệnh chuẩn hóa):** Trọn vẹn **Chuyên đề 11.3 GDPT 2018**, **Khảo thí THPT 2025+** (Phần II Đúng/Sai & Phần III Trả lời ngắn $\le 4$ ô), **Lý thuyết Đồ thị Olympic** (Kirchhoff, Hall–Kőnig, Menger, Kempe, Turán–Mantel, Tournament, Ramsey) và **Hình học Tổ hợp – Mạng lưới $\mathbb{Z}^2$** (Bao lồi Thước kẹp xoay, Jung, Pick–Ehrhart, Lát gạch Klarner, Farey–Frobenius).
> * **Triết lý thiết kế:** **100% Targeted/Pure Key-Value (`kebab-case`)** $\cdot$ **Một ID đồ thị bất biến (Lazy Auto-Analyze)** $\cdot$ **Đường dẫn thuộc tính Dot-Notation** $\cdot$ **Không phụ thuộc gói ngoài**.

**Ví dụ 6 dòng chạy trọn vẹn từ khai báo đến hình vẽ và bảng giải Dijkstra:**

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastgraph}
\begin{document}
\GraphNew{G}[edges={A--B/4, A--C/2, C--B/1}]
\GraphDijkstra{G}[start=A, end=B, trace=true, into=sp]
\GraphTikzDraw{G}[highlight=sp, show-weights=true]
\GraphPrintTraceTable{sp}
\end{document}
```

---

## MỤC LỤC ĐIỀU HƯỚNG 2 CẤP

- [Phần 1. Khởi động trong 60 giây & Bản đồ Toàn cảnh](#phan-1)
  - [1.1. Quy tắc cú pháp, Định danh & Hợp đồng lỗi](#muc-1-1)
  - [1.2. Sơ đồ luồng làm việc thống nhất](#muc-1-2)
  - [1.3. Chọn nhanh lệnh theo 16 tình huống sư phạm & Olympic](#muc-1-3)
  - [1.4. Master Cheat Sheet — Bảng tra cứu toàn bộ 43 lệnh](#muc-1-4)
- [Phần 2. Từ điển API Người dùng Toàn diện (8 Nhóm chức năng)](#phan-2)
  - [2.1. Nhóm 1 — Khởi tạo Đồ thị, Họ mẫu Kinh điển & Biến đổi Cấu trúc (4 lệnh)](#nhom-1)
  - [2.2. Nhóm 2 — Phân tích Cấu trúc, Havel–Hakimi & Đại số Phổ Đồ thị (2 lệnh)](#nhom-2)
  - [2.3. Nhóm 3 — Thuật toán Cốt lõi Chuyên đề 11.3 (6 lệnh)](#nhom-3)
  - [2.4. Nhóm 4 — Thuật toán Olympic & Nâng cao (5 lệnh)](#nhom-4)
  - [2.5. Nhóm 5 — Hình học Tổ hợp, Bao lồi & Mạng lưới Ô vuông $\mathbb{Z}^2$ (4 lệnh)](#nhom-5)
  - [2.6. Nhóm 6 — Truy xuất Thuộc tính Dot-Notation & Lược đồ Dữ liệu (3 lệnh)](#nhom-6)
  - [2.7. Nhóm 7 — Trình bày Sư phạm SGK, Chứng minh & Khảo thí THPT 2025+ (8 lệnh)](#nhom-7)
  - [2.8. Nhóm 8 — Động cơ Đồ họa TikZ Độc lập & Theme Engine 3 Tầng (11 lệnh)](#nhom-8)
- [Phần 3. Bộ 5 Kịch bản Thực chiến Hoàn chỉnh (Có Bảng Đối chiếu Kết quả)](#phan-3)
  - [3.1. Kịch bản 1 — Dijkstra, Bảng vết SGK & Câu hỏi THPT 2025+](#mwe-1)
  - [3.2. Kịch bản 2 — Từ Đường đi Euler (Fleury) đến Người đưa thư Trung Hoa](#mwe-2)
  - [3.3. Kịch bản 3 — Kruskal (DSU) & Prim trên lưới tọa độ với Style cá nhân](#mwe-3)
  - [3.4. Kịch bản 4 — Cây Prüfer, Ma trận Laplacian Kirchhoff, Hall–Kőnig & Tournament](#mwe-4)
  - [3.5. Kịch bản 5 — Bao lồi Thước kẹp xoay, Công thức Pick–Ehrhart & Lát gạch Domino](#mwe-5)
- [Phần 4. Đặc tả Kiến trúc & Triển khai Lõi (Dành cho Maintainer)](#phan-4)
  - [4.1. Kiến trúc 7 lớp (7-Layer DAG) & Động cơ Số học Hữu tỉ Chính xác](#muc-4-1)
  - [4.2. Cấu trúc Dữ liệu Nội bộ, Độ phức tạp Thuật toán & Schema Bảng vết](#muc-4-2)
  - [4.3. Bảng Ánh xạ Đầy đủ 43 Lệnh Người dùng $\leftrightarrow$ Hàm Lõi `expl3`](#muc-4-3)
  - [4.4. Lộ trình Triển khai 5 Pha, Tiêu chí Nghiệm thu & Chuyển đổi từ v1.0](#muc-4-4)

---

<a id="phan-1"></a>
## Phần 1. Khởi động trong 60 giây & Bản đồ Toàn cảnh

<a id="muc-1-1"></a>
### 1.1. Quy tắc cú pháp, Định danh & Hợp đồng lỗi

1. **Một chuẩn cú pháp duy nhất (Dual-Entry Key-Value, 100% `kebab-case`):**
   - Mọi lệnh nhận đối tượng đích đều hỗ trợ song song hai dạng tương đương 100%:
     - *Targeted Key-Value (khuyên dùng):* `\GraphCmd{<id>}[ key-1 = val-1, key-2 = val-2 ]`
     - *Pure Key-Value:* `\GraphCmd[ id = <id>, key-1 = val-1, key-2 = val-2 ]`
   - Với lệnh truy xuất (`\GraphVal`, `\GraphPrint`, `\GraphGet`), đích là đường dẫn thuộc tính `{G.deg.A}` hoặc `[id=G.deg.A]`. Các lệnh cấu hình toàn cục (`\GraphTikzSet[...]`) chỉ nhận `[...]`.
   - Có thể bỏ hoàn toàn cặp ngoặc vuông `[...]` khi dùng mọi giá trị mặc định. Danh sách chứa dấu phẩy (như `edges`, `vertices`, `preset={bipartite:3,4}`) phải bọc trong ngoặc nhọn `{...}`.
2. **Một ID đồ thị bất biến & Lưu đệm lười (Single Graph ID & Lazy Cache):**
   - `\GraphNew{G}[...]` (hoặc `\GraphFromPoints`, `\GraphFromPrufer`, `\GraphTransform`) đăng ký đối tượng cấu trúc bất biến vào sổ đăng ký.
   - Mọi thuộc tính cơ bản (bậc đỉnh, liên thông, ma trận, tính lưỡng phân, cây, cầu/khớp) được tự động tính theo nhu cầu và lưu đệm ngay bên trong `G`. Không cần bước trung gian tạo "ID phụ" trước khi vẽ hay giải thuật.
   - Mọi bộ giải nhận trực tiếp `{G}` và ghi kết quả vào một ID độc lập qua khóa bắt buộc `into = <res-id>`.
3. **Quy tắc Định danh, Thứ tự Đồng hạng & Hợp đồng Lỗi:**
   - Mọi ID đồ thị, kết quả, kiểu vẽ và đỉnh tuân theo mẫu `[A-Za-z][A-Za-z0-9_-]*` (phân biệt hoa–thường), dùng chung một sổ đăng ký trong phiên biên dịch. Muốn hiển thị nhãn tiếng Việt có dấu hoặc công thức toán, dùng khóa `labels = {A = {Đỉnh $A_1$}}`.
   - **Thứ tự xác định (Deterministic Tie-Breaking):** Đỉnh xếp theo khai báo hoặc lần xuất hiện đầu tiên; cạnh nhận ID `e1, e2, ...` theo thứ tự đọc. Mọi thuật toán xử lý đồng hạng nhất quán theo thứ tự này.
   - **Xử lý lỗi an toàn (Fail-Before-Commit):** Truyền đồng thời ID vị trí và khóa `id=`, trùng ID đã đăng ký, khóa lạ hoặc thiếu khóa bắt buộc đều báo lỗi và **dừng trước khi ghi sổ đăng ký** (không chiếm ID rác). Ngược lại, kết luận toán học như không có đường đi (`unreachable`), không Euler (`non-eulerian`), hay vượt ngân sách tìm kiếm (`limit-exceeded`) là **dữ liệu hợp lệ** được lưu kèm mã `status`.
   - **Quy ước giá trị thô:** Ký hiệu `—` ở cột Mặc định nghĩa là bỏ qua (trừ nơi ghi **Bắt buộc**). Số hữu tỉ chuẩn hóa thành `p/q` tối giản với $q > 0$ (rút thành số nguyên nếu $q = 1$). Boolean là `true`/`false`. Giá trị không áp dụng trả `na`; vô cực trả `inf` hoặc `-inf`.

---

<a id="muc-1-2"></a>
### 1.2. Sơ đồ luồng làm việc thống nhất

```mermaid
flowchart LR
    Init["1. KHỞI TẠO<br/>\GraphNew, \GraphFromPoints<br/>\GraphFromPrufer, \GraphTransform<br/>\GraphConvexHull, \GraphLatticePolygon<br/>\GraphGridTile, \GraphFarey"] --> Cache["2. LƯU ĐỆM LƯỜI & ĐẠI SỐ<br/>\GraphAnalyze (Havel-Hakimi, Kirchhoff)<br/>\GraphAlgebra (A^k, Laplacian, Phổ)"]
    Cache --> Solve["3. BỘ GIẢI THUẬT TOÁN<br/>CĐ 11.3: Traverse, Euler, Hamilton,<br/>Dijkstra, Floyd-Warshall, MST<br/>Olympic: Matching, Flow, Coloring,<br/>Extremal, Tournament"]
    Solve --> Res["4. PAYLOAD KẾT QUẢ (into=...)<br/>Lưu trạng thái, chứng cứ & bảng vết"]
    Cache --> Out1["5. TRUY XUẤT & SƯ PHẠM<br/>\GraphVal, \GraphPrint, \GraphGet<br/>Bảng bậc, Ma trận, Bảng vết,<br/>Lời giải & Khảo thí THPT 2025+"]
    Res --> Out1
    Init --> Out2["6. ĐỒ HỌA TIKZ & THEME 3 TẦNG<br/>\GraphTikzDraw, Lớp ghép rời,<br/>Step/Beamer, Tree, Hull, Grid"]
    Res --> Out2
```

---

<a id="muc-1-3"></a>
### 1.3. Chọn nhanh lệnh theo 16 tình huống sư phạm & Olympic

| # | Nhu cầu thực tế của Giáo viên / Huấn luyện viên | Tổ hợp Lệnh Khuyên Dùng | Điểm học sinh cần nắm |
|---:|---|---|---|
| 1 | Khai báo sơ đồ đường sá, đa đồ thị, đồ thị mẫu ($K_n, C_n, W_n, K_{m,n}, T(n,r)$) | `\GraphNew`, `\GraphPrintDegreeTable`, `\GraphPrintMatrix` | Đỉnh là địa điểm, cạnh là đường nối; tổng bậc bằng $2m$. |
| 2 | Bài toán 7 cây cầu, người đưa thư giao thư và quay về điểm xuất phát | `\GraphEuler`, `\GraphExplainEuler`, `\GraphTikzDraw` | Euler đi qua mỗi cạnh 1 lần; người đưa thư tối thiểu chi phí lặp cạnh. |
| 3 | Hành trình qua mỗi địa điểm đúng 1 lần / Bài toán người du lịch (TSP) | `\GraphHamilton`, `\GraphTransform[op=closure]` | Hamilton xét đỉnh; kiểm tra tiêu chuẩn Dirac, Ore, bao đóng. |
| 4 | Tìm đường đi ngắn nhất từ 1 nguồn hoặc mọi cặp đỉnh kèm bảng vết SGK | `\GraphDijkstra`, `\GraphFloydWarshall`, `\GraphPrintTraceTable` | Giải thích bước cố định nhãn `*` và xử lý chu trình âm. |
| 5 | Nối mạng cáp quang tổng chi phí nhỏ nhất (Kruskal DSU / Prim) | `\GraphMST`, `\GraphPrintTraceTable`, `\GraphTikzDrawStep` | Kruskal kiểm tra chu trình qua DSU; Prim mở rộng từ tập đỉnh. |
| 6 | Xếp lịch thi không trùng ca / Tô 5 màu đồ thị phẳng / Kiểm tra Ramsey | `\GraphColoring` (`dsatur`, `exact`, `planar-5color`, `edge-ramsey`) | Hai đỉnh kề khác màu; Chuỗi Kempe & clique đơn sắc $R(s,t)$. |
| 7 | Khám phá lớp khoảng cách BFS, nhánh duyệt DFS, tìm cầu và đỉnh khớp | `\GraphTraverse`, `\GraphAnalyze[fields={cuts}]` | BFS duyệt theo lớp (Queue); DFS theo nhánh (Stack). |
| 8 | Dựng cây từ Mã Prüfer & đếm số cây khung bằng Ma trận Laplacian Kirchhoff | `\GraphFromPrufer`, `\GraphAnalyze`, `\GraphTikzDrawTree` | Song ánh Prüfer ($n^{n-2}$) và $\tau(G) = \det(L_{ii})$. |
| 9 | Đếm xích độ dài $k$ qua $A^k$, đếm tam giác $\mathrm{Tr}(A^3)/6$, phổ đồ thị | `\GraphAlgebra`, `\GraphPrintMatrix[type=power]` | Liên hệ Đại số tuyến tính $\leftrightarrow$ Cấu trúc tổ hợp đồ thị. |
| 10 | Kiểm tra lưỡng phân (Kőnig), cặp ghép cực đại & tập chứng nhân Hall | `\GraphMatching`, `\GraphPrintProofBox` | Đẳng thức $\nu(G) = \tau(G)$ và tập vi phạm $|N(S^*)| < |S^*|$. |
| 11 | Bài toán luồng cực đại – lát cắt cực tiểu & đường đi rời nhau (Menger) | `\GraphFlow[mode=max-flow \| vertex-disjoint \| edge-disjoint]` | Số đường đi rời đỉnh/cạnh bằng kích thước lát cắt tối thiểu. |
| 12 | Cực trị đồ thị (Mantel $K_3$, Turán $K_{r+1}$, Zarankiewicz $C_4$, Max-Cut) | `\GraphExtremal`, `\GraphNew[preset={turan:n,r}]` | So sánh số cạnh thực tế với cận cực trị & số clique $\omega(G)$. |
| 13 | Giải đấu vòng tròn (Tournament): Landau, Rédei, Camion, King, bộ ba nghịch lý | `\GraphTournament` | Đếm phần bù $\binom{n}{3} - \sum \binom{s_i}{2}$; đỉnh bậc ra cực đại là King. |
| 14 | Bao lồi (Graham Scan), Thước kẹp xoay (Rotating Calipers), Jung & Reuleaux | `\GraphConvexHull`, `\GraphFromPoints`, `\GraphTikzDrawHull` | Bảo toàn đường kính qua bao lồi; cặp Antipodal; $R \le D/\sqrt{3}$. |
| 15 | Đa giác nguyên $\mathbb{Z}^2$ (Pick, Ehrhart), lát gạch Domino/Klarner & Farey | `\GraphLatticePolygon`, `\GraphGridTile`, `\GraphFarey`, `\GraphTikzDrawGrid` | $S = I + B/2 - 1$; bất biến Caro/Căn đơn vị phức; $bc - ad = 1$. |
| 16 | Sinh đề thi THPT 2025+ (Phần II Đúng/Sai 4 mức & Phần III $\le 4$ ký tự) | `\GraphBuildTrueFalse`, `\GraphPrintTrueFalseItems`, `\GraphFormatShortAnswer` | Mệnh đề kiểm chứng trực tiếp từ số học chính xác, không lộ đáp án. |

---

<a id="muc-1-4"></a>
### 1.4. Master Cheat Sheet — Bảng tra cứu toàn bộ 43 lệnh

| Nhóm | Lệnh API | Cú pháp chuẩn hóa (Targeted Key-Value) | Công dụng tóm tắt |
| :--- | :--- | :--- | :--- |
| **1. Khởi tạo** | [`\GraphNew`](#cmd-graphnew) | `\GraphNew{G}[vertices={...}, edges={...}, preset=...]` | Khai báo đồ thị đơn/đa, vô hướng/có hướng, trọng số hoặc 11 họ mẫu. |
| *(4 lệnh)* | [`\GraphFromPoints`](#cmd-graphfrompoints) | `\GraphFromPoints{G}[points={...}, mode=diameter]` | Dựng đồ thị hình học từ tập điểm 2D (đường kính, đơn vị, bao lồi, tam giác đạc). |
| | [`\GraphFromPrufer`](#cmd-graphfromprufer) | `\GraphFromPrufer{T}[code={2,2,4,1}]` | Giải mã dãy Prüfer độ dài $n-2$ thành cây có nhãn $n$ đỉnh (Cayley). |
| | [`\GraphTransform`](#cmd-graphtransform) | `\GraphTransform{G}[op=complement \| closure \| ..., into=G2]` | Tạo đồ thị bù, đồ thị con cảm ứng, chia cạnh, co rút minor, bao đóng, đối ngẫu. |
| **2. Cấu trúc** | [`\GraphAnalyze`](#cmd-graphanalyze) | `\GraphAnalyze{G}[fields={...}]` \| `[degree-sequence={...}, into=hh]` | Tính trước bậc, liên thông, cầu/khớp, phẳng, Kirchhoff hoặc kiểm tra Havel–Hakimi. |
| *(2 lệnh)* | [`\GraphAlgebra`](#cmd-graphalgebra) | `\GraphAlgebra{G}[power=3, spectrum=true, into=alg]` | Ma trận $A, D, M, L$, lũy thừa $A^k$, vết tam giác, góc $K_{1,2}$, phổ & Tình bạn. |
| **3. CĐ 11.3** | [`\GraphTraverse`](#cmd-graphtraverse) | `\GraphTraverse{G}[method=bfs \| dfs, start=A, scope=component, into=tr]` | Duyệt BFS/DFS, dựng cây/rừng duyệt và ghi vết hàng đợi/ngăn xếp. |
| *(6 lệnh)* | [`\GraphEuler`](#cmd-grapheuler) | `\GraphEuler{G}[algorithm=hierholzer \| fleury, chinese-postman=false, into=eu]` | Phân loại Euler, dựng hành trình và giải Bài toán Người đưa thư chính xác. |
| | [`\GraphHamilton`](#cmd-graphhamilton) | `\GraphHamilton{G}[type=circuit \| path \| longest-path, optimize=min-weight, into=ham]` | Kiểm tra Dirac/Ore, tìm Hamilton, TSP và đường đi sơ cấp dài nhất. |
| | [`\GraphDijkstra`](#cmd-graphdijkstra) | `\GraphDijkstra{G}[start=A, end=F, trace=true, into=sp]` | Đường đi ngắn nhất từ 1 nguồn (trọng số $\ge 0$) kèm bảng vết SGK. |
| | [`\GraphFloydWarshall`](#cmd-graphfloydwarshall) | `\GraphFloydWarshall{G}[trace=true, into=fw]` | Khoảng cách mọi cặp đỉnh, phát hiện chu trình âm, đường kính & tâm đồ thị. |
| | [`\GraphMST`](#cmd-graphmst) | `\GraphMST{G}[algorithm=kruskal \| prim, start=A, forest=false, into=mst]` | Cây khung hoặc rừng khung nhỏ nhất (DSU / Min-Heap) kèm bảng vết. |
| **4. Olympic** | [`\GraphMatching`](#cmd-graphmatching) | `\GraphMatching{G}[verify-hall=true, vertex-cover=true, into=mt]` | Cặp ghép cực đại $\nu(G)$, phủ đỉnh Kőnig $\tau(G)$ và tập chứng nhân Hall $S^*$. |
| *(5 lệnh)* | [`\GraphFlow`](#cmd-graphflow) | `\GraphFlow{G}[source=S, sink=T, mode=max-flow \| vertex-disjoint, into=fl]` | Luồng cực đại – Lát cắt cực tiểu & Định lý Menger (đỉnh/cạnh rời nhau). |
| | [`\GraphColoring`](#cmd-graphcoloring) | `\GraphColoring{G}[mode=vertex \| planar-5color \| edge-ramsey, algorithm=dsatur, into=col]` | Tô màu đỉnh ($\chi(G)$), tô 5 màu Chuỗi Kempe và dò clique đơn sắc Ramsey. |
| | [`\GraphExtremal`](#cmd-graphextremal) | `\GraphExtremal{G}[forbidden=K3 \| K4 \| C4, max-cut=false, into=ext]` | Clique $\omega(G)$, độc lập $\alpha(G)$, cận Mantel/Turán/Zarankiewicz và Max-Cut. |
| | [`\GraphTournament`](#cmd-graphtournament) | `\GraphTournament{T}[into=trn]` \| `[score-sequence={...}, into=trn]` | Kiểm định Landau, đường Rédei, chu trình Camion, tìm Kings & bộ ba nghịch lý. |
| **5. Hình học** | [`\GraphConvexHull`](#cmd-graphconvexhull) | `\GraphConvexHull{H}[points={...}, calipers=true, jung=true]` | Bao lồi (Graham/Jarvis), Thước kẹp xoay, cặp Antipodal, Jung, Lune, Reuleaux. |
| **& Lưới $\mathbb{Z}^2$** | [`\GraphLatticePolygon`](#cmd-graphlatticepolygon) | `\GraphLatticePolygon{P}[vertices={...}, ehrhart=true]` | Đa giác nguyên $\mathbb{Z}^2$: đếm $I, B$, Công thức Pick, Đa thức Ehrhart & Minkowski. |
| *(4 lệnh)* | [`\GraphGridTile`](#cmd-graphgridtile) | `\GraphGridTile{B}[rows=8, cols=8, holes={...}, tile=1x2]` | Lát gạch bảng khuyết, kiểm tra bất biến Caro/Căn đơn vị phức (Klarner) & giải Domino. |
| | [`\GraphFarey`](#cmd-graphfarey) | `\GraphFarey{F}[order=5]` \| `[stern-brocot-depth=4]` \| `[frobenius={5,7}]` | Dãy Farey $F_n$, Cây Stern–Brocot & Lưới đổi tiền Frobenius–Sylvester. |
| **6. Truy xuất** | [`\GraphVal`](#cmd-graphval) | `\GraphVal{id.prop}` | Đọc giá trị thô (Fully Expandable bên trong `\edef`, `\fpeval`, TikZ). |
| *(3 lệnh)* | [`\GraphPrint`](#cmd-graphprint) | `\GraphPrint{id.prop}[fmt=auto \| raw \| math \| frac \| dec \| path \| matrix]` | In giá trị theo định dạng toán học hoặc văn bản chuẩn. |
| | [`\GraphGet`](#cmd-graphget) | `\GraphGet{id.prop}[into=\macro]` | Gán bản sao giá trị thô vào một macro cục bộ để tái sử dụng. |
| **7. Sư phạm** | [`\GraphPrintDegreeTable`](#cmd-graphprintdegreetable) | `\GraphPrintDegreeTable{G}[orientation=auto, handshake=true]` | In bảng bậc đỉnh (tổng, vào/ra), tô nổi đỉnh lẻ và đẳng thức bắt tay. |
| **& Khảo thí** | [`\GraphPrintMatrix`](#cmd-graphprintmatrix) | `\GraphPrintMatrix{id}[type=adj \| weight \| inc \| laplacian \| dist \| power]` | In ma trận đồ thị chuẩn LaTeX (`paren`, `bracket` hoặc `table` có nhãn). |
| *(8 lệnh)* | [`\GraphPrintTraceTable`](#cmd-graphprinttracetable) | `\GraphPrintTraceTable{res}[from=1, to=..., detail=full, page-breaks=false]` | Dựng bảng vết từng bước cho mọi thuật toán hỗ trợ `trace=true`. |
| | [`\GraphExplainEuler`](#cmd-graphexplaineuler) | `\GraphExplainEuler{eu}[show-walk=true, show-postman=auto]` | Sinh lời giải tiếng Việt chi tiết chuẩn SGK cho Euler & Người đưa thư. |
| | [`\GraphPrintProofBox`](#cmd-graphprintproofbox) | `\GraphPrintProofBox{res}[style=textbook \| olympiad]` | Sinh khung lập luận chứng minh chuẩn mực (Hall, Phẳng, Pick, Lát gạch...). |
| | [`\GraphBuildTrueFalse`](#cmd-graphbuildtruefalse) | `\GraphBuildTrueFalse{G}[result=sp, seed=0, into=tf]` | Sinh đúng 4 mệnh đề Đúng/Sai (`NB`, `TH`, `VD`, `VDC`) có kiểm chứng chính xác. |
| | [`\GraphPrintTrueFalseItems`](#cmd-graphprinttruefalseitems) | `\GraphPrintTrueFalseItems{tf}[mode=student \| key \| solution, layout=1col]` | In 4 ý a)–d) cho bản đề học sinh, bảng đáp án hoặc bản lời giải giáo viên. |
| | [`\GraphFormatShortAnswer`](#cmd-graphformatshortanswer) | `\GraphFormatShortAnswer{id.prop}[decimals=auto, decimal-mark=comma, into=\ans]` | Chuẩn hóa đáp án số vào tối đa 4 ô ký tự (kiểm tra chặt tràn ô). |
| **8. Đồ họa** | [`\GraphTikzSet`](#cmd-graphtikzset) | `\GraphTikzSet[theme=sgk-vietnam, vertex-style={...}, ...]` | Đặt chủ đề và ghi đè style TikZ cho phạm vi nhóm TeX hiện hành. |
| **TikZ** | [`\GraphTikzDefineStyle`](#cmd-graphtikzdefinestyle) | `\GraphTikzDefineStyle{Name}[preset=exam-bw, highlight-style={...}]` | Đăng ký kiểu vẽ cá nhân có tên dựa trên hệ thống Theme 3 tầng. |
| *(11 lệnh)* | [`\GraphTikzDraw`](#cmd-graphtikzdraw) | `\GraphTikzDraw{G}[theme=..., context=auto, highlight=sp, step=all]` | Dựng trọn gói đồ thị (tự tách đa cạnh/khuyên, tô sáng, màu đỉnh, Beamer overlay). |
| | [`\GraphTikzEdges`](#cmd-graphtikzedges) | `\GraphTikzEdges{G}[show-weights=true, show-bridges=false]` | Dựng riêng lớp cạnh nền, trọng số và cạnh cầu trong `tikzpicture`. |
| | [`\GraphTikzVertices`](#cmd-graphtikzvertices) | `\GraphTikzVertices{G}[coloring=co, show-degrees=false]` | Dựng riêng lớp nút đỉnh, nhãn và màu phân nhóm trong `tikzpicture`. |
| | [`\GraphTikzHighlightPath`](#cmd-graphtikzhighlightpath) | `\GraphTikzHighlightPath{G}[highlight=sp, number-euler-edges=false, step=all]` | Dựng riêng lớp cạnh tô sáng để ghép chồng tự do giữa nền và đỉnh. |
| | [`\GraphTikzDrawStep`](#cmd-graphtikzdrawstep) | `\GraphTikzDrawStep{G}[trace=res, step=1..k \| beamer]` | Tiện ích vẽ lũy tiến từng bước thực thi thuật toán cho SGK & Beamer. |
| | [`\GraphTikzDrawTree`](#cmd-graphtikzdrawtree) | `\GraphTikzDrawTree{T}[root=A, orientation=down \| right]` | Vẽ cây phân tầng chuyên biệt (Prüfer, BFS/DFS, MST, Stern–Brocot). |
| | [`\GraphTikzDrawHull`](#cmd-graphtikzdrawhull) | `\GraphTikzDrawHull{H}[show-calipers=true, show-jung=false, show-lune=false]` | Vẽ bao lồi, đường tựa thước kẹp xoay, đường kính, vòng tròn Jung & Reuleaux. |
| | [`\GraphTikzDrawGrid`](#cmd-graphtikzdrawgrid) | `\GraphTikzDrawGrid{B \| P \| F}[coloring=chessboard, show-tiling=true]` | Vẽ bàn cờ lát gạch, đa giác nguyên Pick ($I, B$) hoặc chùm tia Farey. |
| | [`\GraphTikzExportCoords`](#cmd-graphtikzexportcoords) | `\GraphTikzExportCoords{G}[prefix=v]` | Xuất tọa độ đỉnh thành `\coordinate` TikZ thuần để vẽ mở rộng tùy biến. |

---

<a id="phan-2"></a>
## Phần 2. Từ điển API Người dùng Toàn diện (8 Nhóm chức năng)

---

<a id="nhom-1"></a>
### 2.1. Nhóm 1 — Khởi tạo Đồ thị, Họ mẫu Kinh điển & Biến đổi Cấu trúc (4 lệnh)

<a id="cmd-graphnew"></a>
#### 1. `\GraphNew` — Khai báo đối tượng đồ thị tổng quát hoặc họ mẫu kinh điển

* **Mục đích:** Khai báo đồ thị đơn, đa đồ thị, giả đồ thị có khuyên, đồ thị có hướng, đồ thị có trọng số từ đúng một nguồn cấu trúc (`edges`, `adj-matrix`, `weight-matrix` hoặc `preset`).
* **Cú pháp chuẩn:**
  ```latex
  \GraphNew{<id>}[ <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID | Bắt buộc trong dạng khóa | Thay vị trí `{<id>}`. |
| `vertices` | Danh sách đỉnh hoặc `A/(x,y)` | Suy ra từ cạnh, ma trận hoặc preset | Thứ tự chuẩn của đỉnh và tọa độ tùy chọn (đơn vị `cm`, trục $y$ hướng lên). |
| `edges` | Danh sách `A--B/w` hoặc `A->B/w` | — | Nguồn danh sách cạnh; trọng số mặc định `1`, hỗ trợ màu cạnh `A--B:red` (dùng cho Ramsey). |
| `adj-matrix` | Ma trận số nguyên $\ge 0$ | — | Nguồn ma trận số cạnh (dạng `{{0,1,1},{1,0,0},{1,0,0}}`). |
| `weight-matrix` | Ma trận số hữu tỉ hoặc `inf` | — | Nguồn ma trận trọng số; `inf` là không có cạnh, mọi số hữu hạn kể cả `0` tạo đúng 1 cạnh. |
| `preset` | Tên mẫu kèm tham số | — | Sinh nhanh 1 trong 11 họ đồ thị kinh điển (xem bảng dưới). |
| `directed` | Boolean | `false` | Chọn cú pháp cung `A->B` và cách đọc ma trận không đối xứng. |
| `multigraph` | Boolean | `false` | Cho phép khuyên `A--A` và cạnh song song. |
| `labels` | Ánh xạ `{đỉnh={nhãn}, ...}` | ID đỉnh | Nhãn TeX (hỗ trợ tiếng Việt, công thức toán) dùng khi in bảng hoặc vẽ. |
| `layout` | `auto`, `circle`, `polygon`, `grid`, `bipartite`, `tree`, `spring`, `planar`, `custom` | `auto` | Thuật toán tự dàn trang tọa độ hoặc dùng toàn bộ tọa độ đã nhập (`custom`). |
| `radius` | Độ dài TeX dương | `2.5cm` | Bán kính cho bố cục `circle` / `polygon`. |
| `spacing` | Độ dài TeX dương | `1.5cm` | Khoảng cách cơ sở theo trục cho `grid`, `tree` và `bipartite`. |
| `seed` | Số nguyên | `2026` | Hạt giống cố định cho bố cục `spring` hoặc `tournament:n` ngẫu nhiên. |

* **Quy tắc ngữ nghĩa chính xác:**
  - Dùng tối đa một trong `edges`, `adj-matrix`, `weight-matrix`, `preset`. Chỉ khai báo `vertices` tạo đồ thị không cạnh. Nếu nhập tọa độ một phần, các đỉnh có tọa độ được ghim cố định sau bước tự bố cục.
  - Ma trận vuông vô hướng phải đối xứng và chỉ đọc một tam giác kể cả đường chéo; trong `adj-matrix`, phần tử đường chéo đếm mỗi khuyên 1 lần (và khuyên vô hướng đóng góp 2 vào bậc đỉnh). Cạnh được đánh ID `e1, e2, ...` theo thứ tự đọc. Trong `A--B/3/2`, dấu `/` đầu tiên tách đầu mút và toàn bộ trọng số phân số `3/2`.
* **Bảng 11 họ đồ thị mẫu (`preset`):**

| Preset | Điều kiện | Đỉnh và cấu trúc cạnh sinh ra |
| :--- | :--- | :--- |
| `complete:n` | $n \ge 1$ | $K_n$: `v1...vn`, mọi cặp đỉnh phân biệt nối 1 cạnh trọng số 1. |
| `cycle:n` | $n \ge 3$ | $C_n$: `v1...vn`, chu trình khép kín theo chỉ số. |
| `path:n` | $n \ge 1$ | $P_n$: `v1...vn`, đường đi sơ cấp độ dài $n-1$. |
| `wheel:n` | $n \ge 4$ | $W_n$: `v1...v(n-1)` trên vòng, `vn` là đỉnh tâm (tổng $n$ đỉnh). |
| `{bipartite:m,n}` | $m, n \ge 1$ | $K_{m,n}$: `u1...um` và `v1...vn`, đầy đủ $m \cdot n$ cạnh chéo. |
| `{turan:n,r}` | $n \ge r \ge 2$ | $T(n,r)$: đồ thị $r$-phân đầy đủ cân bằng nhất (chỉ số cực trị Turán). |
| `{regular:n,k}` | $0 \le k < n$, $nk$ chẵn | Đồ thị $k$-chính quy chuẩn hóa (Circulant graph) trên $n$ đỉnh. |
| `grid:<r>x<c>` | $r, c \ge 1$ | Lưới `r1c1...` theo hàng, nối các láng giềng ngang và dọc. |
| `petersen` | — | Đồ thị Petersen: vòng ngoài `v1...v5`, sao trong `u1...u5`, nối `vi--ui`. |
| `windmill:k` | $k \ge 1$ | Đồ thị cối xay gió ($k$ tam giác chung 1 đỉnh tâm `c`, minh họa Định lý Tình bạn). |
| `tournament:n` | $n \ge 3$ | Giải đấu có hướng $n$ đỉnh (mặc định chính quy nếu $n$ lẻ, hoặc ngẫu nhiên theo `seed`). |

* **Ví dụ ngắn:**
  ```latex
  \GraphNew{G}[vertices={A,B,C}, adj-matrix={{0,1,1},{1,0,0},{1,0,0}}]
  \GraphNew{T83}[preset={turan:8,3}, layout=circle]
  \GraphNew{Konigsberg}[multigraph=true, vertices={A,B,C,D},
    edges={A--B, A--B, A--C, A--C, A--D, B--D, C--D}]
  ```

---

<a id="cmd-graphfrompoints"></a>
#### 2. `\GraphFromPoints` — Dựng đồ thị hình học từ tập điểm 2D

* **Mục đích:** Biến một tập điểm $S \subset \mathbb{R}^2$ thành đồ thị hình học để phân tích và vẽ (đồ thị đường kính Erdős, đồ thị khoảng cách đơn vị, chu trình bao lồi, hoặc tam giác đạc phẳng).
* **Cú pháp chuẩn:**
  ```latex
  \GraphFromPoints{<id>}[ points = {A/(0,0), B/(2,0), ...}, mode = <mode>, <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID | Bắt buộc trong dạng khóa | Thay vị trí `{<id>}`. |
| `points` | Danh sách `P/(x,y)` | Bắt buộc | Tập điểm 2D (tọa độ hữu tỉ hoặc thập phân hữu hạn). |
| `mode` | `diameter`, `unit-distance`, `threshold`, `convex-hull`, `triangulation` | `diameter` | Quy tắc nối cạnh: cặp đạt đường kính $D$, cặp có khoảng cách bằng $r$, $\le r$, biên bao lồi, hoặc tam giác đạc phẳng. |
| `threshold` | Số hữu tỉ dương | `1` | Ngưỡng khoảng cách $r$ cho chế độ `unit-distance` / `threshold`. |
| `tol` | Số hữu tỉ không âm | `0` | Sai số cho phép khi so sánh bình phương khoảng cách (`0` so sánh chính xác trên $\mathbb{Q}$). |
| `labels` | Ánh xạ nhãn | ID điểm | Nhãn hiển thị TeX cho các đỉnh. |

* **Ví dụ ngắn:**
  ```latex
  \GraphFromPoints{Gdiam}[points={A/(0,0), B/(2,0), C/(1,7/4)}, mode=diameter]
  ```

---

<a id="cmd-graphfromprufer"></a>
#### 3. `\GraphFromPrufer` — Giải mã dãy Prüfer thành cây có nhãn $n$ đỉnh

* **Mục đích:** Hiện thực hóa song ánh Prüfer–Cayley ($T(K_n) = n^{n-2}$): nhận dãy độ dài $n-2$ lấy từ $\{1, \dots, n\}$, dựng cây có nhãn tương ứng và tùy chọn lưu vết giải mã từng bước.
* **Cú pháp chuẩn:**
  ```latex
  \GraphFromPrufer{<tree-id>}[ code = {a1, ..., a_{n-2}}, <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID | Bắt buộc trong dạng khóa | Thay vị trí `{<tree-id>}`. |
| `code` | Danh sách nguyên $1..n$ | Bắt buộc | Dãy Prüfer độ dài $n-2$ (truyền `{}` tạo cây 2 đỉnh $1\text{--}2$). |
| `label-prefix` | Chuỗi | Trống | Tiền tố tên đỉnh (mặc định `v1, ..., vn`, nhãn hiển thị `$1, \dots, n$`). |
| `trace` | Boolean | `false` | Lưu bảng vết từng bước chọn lá nhỏ nhất chưa xuất hiện trong phần dãy còn lại. |
| `trace-into` | ID kết quả | — | Lưu payload vết giải mã riêng để in bằng `\GraphPrintTraceTable`. |

* **Ví dụ ngắn:**
  ```latex
  \GraphFromPrufer{CayT}[code={2,2,4,1}, trace=true, trace-into=prTrace]
  \GraphTikzDrawTree{CayT}[root=2]
  ```

---

<a id="cmd-graphtransform"></a>
#### 4. `\GraphTransform` — Biến đổi và tạo đồ thị dẫn xuất

* **Mục đích:** Tạo đồ thị mới bất biến từ đồ thị nguồn phục vụ chứng minh định lý (đồ thị bù cho Ramsey, phân chia/co rút cạnh cho Kuratowski–Wagner, bao đóng Bondy–Chvátal cho Hamilton, đồ thị đối ngẫu cho đồ thị phẳng).
* **Cú pháp chuẩn:**
  ```latex
  \GraphTransform{<graph-id>}[ op = <operation>, into = <new-id>, <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID đồ thị | Bắt buộc trong dạng khóa | Thay vị trí `{<graph-id>}`. |
| `op` | `complement`, `induced`, `remove-vertices`, `remove-edges`, `subdivide`, `contract`, `closure`, `dual` | Bắt buộc | Phép biến đổi: bù $\bar{G}$, cảm ứng $G[S]$, xóa đỉnh/cạnh, chia cạnh (thêm đỉnh bậc 2), co rút cạnh (minor), bao đóng Bondy–Chvátal ($\deg(u)+\deg(v) \ge n$), hoặc đồ thị đối ngẫu phẳng. |
| `vertices` / `edges` | Danh sách ID | — | Tập đỉnh hoặc ID cạnh tác động cho `induced`, `remove-*`, `subdivide`, `contract`. |
| `into` | ID đồ thị mới | Bắt buộc | Tên đồ thị dẫn xuất mới được đăng ký. |

* **Ví dụ ngắn:**
  ```latex
  \GraphTransform{G}[op=closure, into=G_cl]
  \GraphTransform{C5}[op=complement, into=C5_bar]
  ```

---

<a id="nhom-2"></a>
### 2.2. Nhóm 2 — Phân tích Cấu trúc, Havel–Hakimi & Đại số Phổ Đồ thị (2 lệnh)

<a id="cmd-graphanalyze"></a>
#### 1. `\GraphAnalyze` — Tính trước thuộc tính cấu trúc, Kirchhoff hoặc kiểm tra Havel–Hakimi

* **Mục đích:** Làm nóng bộ đệm các nhóm thuộc tính cấu trúc trên đồ thị `G` (hữu ích trước truy vấn mở rộng `\GraphVal` hoặc khi cần các phân tích nặng như tính phẳng Kuratowski, số cây khung Kirchhoff), hoặc chạy độc lập thuật toán **Havel–Hakimi** cho một dãy bậc.
* **Cú pháp chuẩn:**
  ```latex
  \GraphAnalyze{<graph-id>}[ fields = {...} ]
  \GraphAnalyze[ degree-sequence = {<dãy>}, into = <res-id> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID đồ thị | — | Đích trong chế độ đồ thị (tương đương `{<graph-id>}`). |
| `fields` | Danh sách `degrees`, `connectivity`, `matrices`, `bipartite`, `tree`, `cuts`, `planar`, `kirchhoff`, `prufer` hoặc `all` | `all` | Chọn nhóm phân tích cần tính và lưu vào bộ đệm của `G`. |
| `degree-sequence` | Danh sách số nguyên | — | Chuyển sang chế độ kiểm định dãy bậc đồ thị đơn bằng Havel–Hakimi (truyền `{}` cho dãy rỗng). |
| `into` | ID kết quả | — | Bắt buộc và chỉ dùng cùng `degree-sequence`. |

* **Ghi chú ngữ nghĩa:**
  - `connectivity`: trên đồ thị có hướng, `is_connected` là liên thông yếu và `is_strongly_connected` là liên thông mạnh (Kosaraju/Tarjan).
  - `bipartite`: kiểm tra trên đồ thị nền vô hướng (khuyên làm thất bại tô 2 màu; thất bại lưu chu trình lẻ `odd_cycle`).
  - `cuts`: tìm cầu (`bridges`), đỉnh khớp (`articulation_points`), khối (`blocks`) và độ liên thông $\kappa(G), \lambda(G)$ thỏa bất đẳng thức Whitney $\kappa(G) \le \lambda(G) \le \delta(G)$.
  - `planar`: kiểm tra công thức Euler $V - E + F = 2$, cận $3V - 6$ / $2V - 4$ và phát hiện đồ thị con cấm $K_5$ hoặc $K_{3,3}$.
  - `kirchhoff`: tính chính xác số cây khung $\tau(G) = \det(L_{nn})$ trên $\mathbb{Q}$.
* **Ví dụ ngắn:**
  ```latex
  \GraphAnalyze{G}[fields={degrees, cuts, planar, kirchhoff}]
  \GraphAnalyze[degree-sequence={3,3,2,2,2}, into=hh1]
  ```

---

<a id="cmd-graphalgebra"></a>
#### 2. `\GraphAlgebra` — Đại số Ma trận, Đếm Xích $A^k$, Góc $K_{1,2}$ & Phổ Đồ thị

* **Mục đích:** Đại số hóa đồ thị để tính các ma trận $A, D, M, L$, lũy thừa $A^k$ (đếm số xích độ dài $k$), vết $\mathrm{Tr}(A^2), \mathrm{Tr}(A^3)$ (đếm tam giác $T(G) = \mathrm{Tr}(A^3)/6$), số góc $K_{1,2}$, kiểm tra điều kiện Định lý Tình bạn và phổ trị riêng.
* **Cú pháp chuẩn:**
  ```latex
  \GraphAlgebra{<graph-id>}[ power = <k>, into = <alg-id>, <keys> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID đồ thị | Bắt buộc trong dạng khóa | Thay vị trí `{<graph-id>}`. |
| `power` | Số nguyên $\ge 1$ | `2` | Bậc lũy thừa $k$ của ma trận kề $A^k$ (phần tử $(A^k)_{ij}$ là số xích độ dài $k$). |
| `laplacian` | Boolean | `true` | Tính ma trận Laplacian $L = D - A$ và ma trận con $L_{nn}$. |
| `incidence` | Boolean | `false` | Tính ma trận liên thuộc $M$ và kiểm chứng $M M^T = D + A$. |
| `count-triangles` | Boolean | `true` | Tính số tam giác $T(G) = \frac{1}{6}\mathrm{Tr}(A^3)$ và tổng góc $K_{1,2} = \sum \binom{\deg(v)}{2}$. |
| `check-friendship` | Boolean | `false` | Kiểm tra giả thiết Định lý Tình bạn ($|N(u) \cap N(v)| = 1, \forall u \neq v$). |
| `spectrum` | Boolean | `false` | Tính tập giá trị riêng $\lambda_1 \ge \dots \ge \lambda_n$ của $A$ và kiểm chứng $\max\{\delta, \bar{d}\} \le \lambda_{\max} \le \Delta$. |
| `into` | ID kết quả | Bắt buộc | Tên payload lưu kết quả đại số. |

* **Ví dụ ngắn:**
  ```latex
  \GraphAlgebra{G}[power=3, laplacian=true, spectrum=true, into=alg1]
  ```

---

<a id="nhom-3"></a>
### 2.3. Nhóm 3 — Thuật toán Cốt lõi Chuyên đề 11.3 (6 lệnh)

> **Quy ước chung cho Nhóm 3 & Nhóm 4:** Mọi lệnh thuật toán đều nhận ID đồ thị nguồn, ghi kết quả độc lập qua `into = <res-id>`, và mặc định `trace = false` để tối ưu tốc độ biên dịch (bật `trace = true` khi cần xuất bảng vết `\GraphPrintTraceTable` hoặc vẽ bước `\GraphTikzDrawStep`). Kết quả lưu cạnh theo ID cạnh `e1, e2, ...` để phân biệt rạch ròi cạnh song song.

<a id="cmd-graphtraverse"></a>
#### 1. `\GraphTraverse` — Duyệt BFS và DFS

* **Mục đích:** Duyệt đồ thị theo chiều rộng (BFS) hoặc chiều sâu (DFS), xây cây/rừng duyệt và ghi vết hàng đợi/ngăn xếp từng bước.
* **Cú pháp chuẩn:** `\GraphTraverse{<graph-id>}[ method = bfs | dfs, start = <v>, scope = component | all, trace = false, into = <res-id> ]`
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID đồ thị | Bắt buộc trong dạng khóa | Thay vị trí `{<graph-id>}`. |
| `method` | `bfs`, `dfs` | `bfs` | Cấu trúc hàng đợi (Queue) hoặc ngăn xếp khung (Stack). |
| `start` | ID đỉnh | Đỉnh đầu tiên | Đỉnh gốc khởi đầu. |
| `scope` | `component`, `all` | `component` | Chỉ duyệt thành phần chứa `start`, hay khởi động tiếp trên mọi đỉnh chưa thăm (tạo rừng duyệt). |
| `trace` | Boolean | `false` | Ghi sự kiện `root`, `discover`, `skip`, `finish`. |
| `into` | ID kết quả | Bắt buộc | Lưu thứ tự thăm, cây duyệt, độ sâu và vết. |

* **Ví dụ ngắn:**
  ```latex
  \GraphTraverse{G}[method=bfs, start=A, scope=all, trace=true, into=tr1]
  ```

---

<a id="cmd-grapheuler"></a>
#### 2. `\GraphEuler` — Phân loại Euler, Hierholzer/Fleury & Người đưa thư Trung Hoa

* **Mục đích:** Phân loại đồ thị Euler / nửa Euler / không Euler, dựng hành trình cụ thể bằng Hierholzer hoặc Fleury (kiểm tra cầu động), hoặc giải chính xác **Bài toán Người đưa thư Trung Hoa** (ghép cặp đỉnh lẻ chi phí tối thiểu).
* **Cú pháp chuẩn:** `\GraphEuler{<graph-id>}[ start = <v>, algorithm = hierholzer | fleury, chinese-postman = false, trace = false, into = <eu-id> ]`
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID đồ thị | Bắt buộc trong dạng khóa | Thay vị trí `{<graph-id>}`. |
| `start` | ID đỉnh | Tự chọn hợp lệ | Đỉnh xuất phát (nếu `euler-path`, phải là 1 trong 2 đỉnh bậc lẻ hoặc đỉnh $+1$ có hướng). |
| `algorithm` | `hierholzer`, `fleury` | `hierholzer` | `fleury` chỉ hỗ trợ vô hướng, ghi vết kiểm tra cầu động từng bước. |
| `chinese-postman` | Boolean | `false` | Tìm hành trình khép kín chi phí nhỏ nhất phủ mọi cạnh (yêu cầu vô hướng, liên thông trên phần có cạnh, trọng số $\ge 0$, `algorithm=hierholzer`). |
| `odd-limit` | Số nguyên $0..20$ | `16` | Giới hạn số đỉnh bậc lẻ cho quy hoạch động ghép cặp chính xác ($O(2^k)$); vượt ngưỡng lưu `postman_status = limit-exceeded`. |
| `trace` | Boolean | `false` | Ghi bước đi, ghép cặp và thử cạnh cầu. |
| `into` | ID kết quả | Bắt buộc | Lưu `status`, `postman_status`, chi phí, đường đi và vết. |

* **Ví dụ ngắn:**
  ```latex
  \GraphEuler{Mail}[start=A, chinese-postman=true, trace=true, into=post1]
  ```

---

<a id="cmd-graphhamilton"></a>
#### 3. `\GraphHamilton` — Chu trình/Đường đi Hamilton, Dirac/Ore, TSP & Đường đi Dài nhất

* **Mục đích:** Kiểm tra điều kiện đủ Dirac/Ore, tìm đường đi hoặc chu trình Hamilton, giải bài toán Người du lịch (TSP), hoặc tìm đường đi sơ cấp dài nhất (minh họa kỹ thuật Longest Path).
* **Cú pháp chuẩn:** `\GraphHamilton{<graph-id>}[ type = circuit | path | longest-path, optimize = none | min-weight | max-weight, into = <ham-id>, <keys> ]`
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID đồ thị | Bắt buộc trong dạng khóa | Thay vị trí `{<graph-id>}`. |
| `type` | `circuit`, `path`, `longest-path` | `circuit` | Chu trình Hamilton, đường đi Hamilton, hoặc đường đi sơ cấp dài nhất. |
| `start` | ID đỉnh | — | Ràng buộc đỉnh xuất phát cố định. |
| `optimize` | `none`, `min-weight`, `max-weight` | `none` | Lấy nghiệm đầu tiên hoặc tối ưu tổng trọng số (TSP dùng `type=circuit, optimize=min-weight`). |
| `check-criteria` | Boolean | `true` | Tự động đánh giá điều kiện Dirac ($\delta \ge n/2$) và Ore ($\deg(u)+\deg(v) \ge n$). |
| `vertex-limit` | Số nguyên $1..16$ | `12` | Giới hạn kích thước đồ thị. |
| `search-limit` | Số nguyên dương | `200000` | Ngân sách nút tìm kiếm; vượt ngân sách trả `status = limit-exceeded` và để trống nghiệm. |
| `trace` | Boolean | `false` | Ghi sự kiện `try`, `backtrack`, `solution`. |
| `into` | ID kết quả | Bắt buộc | Lưu nghiệm, trạng thái `found`/`not-found`/`limit-exceeded` và tiêu chuẩn. |

* **Ví dụ ngắn:**
  ```latex
  \GraphHamilton{G}[type=circuit, optimize=min-weight, into=tsp1]
  ```

---

<a id="cmd-graphdijkstra"></a>
#### 4. `\GraphDijkstra` — Đường đi ngắn nhất từ một nguồn (có bảng vết SGK)

* **Mục đích:** Tìm đường đi ngắn nhất trên đồ thị trọng số không âm từ đỉnh nguồn `start` đến mọi đỉnh (và trích xuất sẵn đường tới `end` nếu chỉ định), hỗ trợ bảng vết chuẩn SGK.
* **Cú pháp chuẩn:** `\GraphDijkstra{<graph-id>}[ start = <s>, end = <t>, trace = false, into = <sp-id> ]`
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID đồ thị | Bắt buộc trong dạng khóa | Thay vị trí `{<graph-id>}`. |
| `start` | ID đỉnh | Bắt buộc | Đỉnh nguồn $s$. |
| `end` | ID đỉnh | — | Đích cần trích xuất nhanh `distance`, `path`, `edge_ids` (bỏ qua vẫn truy vấn được `dist.<v>`, `path_to.<v>`). |
| `trace` | Boolean | `false` | Ghi bước khởi tạo (bước 0) và từng bước cố định nhãn `*`. |
| `into` | ID kết quả | Bắt buộc | Lưu khoảng cách, tiền nhiệm và vết. |

* **Quy tắc an toàn:** Từ chối đồ thị có trọng số âm trước khi chạy. Khi đồng hạng chọn đỉnh theo thứ tự khai báo và chỉ đổi tiền nhiệm khi khoảng cách giảm nghiêm ngặt. Đích bất khả đạt cho `distance = inf`, `status = unreachable`.
* **Ví dụ ngắn:**
  ```latex
  \GraphDijkstra{G}[start=A, end=F, trace=true, into=sp1]
  ```

---

<a id="cmd-graphfloydwarshall"></a>
#### 5. `\GraphFloydWarshall` — Đường đi ngắn nhất mọi cặp đỉnh, Chu trình âm & Tâm đồ thị

* **Mục đích:** Tính khoảng cách và đường đi ngắn nhất giữa mọi cặp đỉnh (cho phép trọng số âm), phát hiện chu trình âm (`-inf`), đồng thời tính đường kính, bán kính và tập tâm đồ thị.
* **Cú pháp chuẩn:** `\GraphFloydWarshall{<graph-id>}[ trace = false, into = <fw-id> ]`
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID đồ thị | Bắt buộc trong dạng khóa | Thay vị trí `{<graph-id>}`. |
| `trace` | Boolean | `false` | Ghi ma trận khoảng cách ban đầu, sau mỗi đỉnh trung gian `pivot` và bước đánh dấu chu trình âm. |
| `into` | ID kết quả | Bắt buộc | Lưu ma trận khoảng cách, `diameter`, `radius`, `centers` và cờ `has_negative_cycle`. |

* **Ví dụ ngắn:**
  ```latex
  \GraphFloydWarshall{G}[trace=true, into=fw1]
  ```

---

<a id="cmd-graphmst"></a>
#### 6. `\GraphMST` — Cây khung / Rừng khung nhỏ nhất (Kruskal DSU & Prim)

* **Mục đích:** Tìm cây khung nhỏ nhất (hoặc lớn nhất) trên đồ thị vô hướng có trọng số (cho phép cạnh song song và trọng số âm; tự loại khuyên), hỗ trợ bảng vết DSU của Kruskal hoặc tập đỉnh của Prim.
* **Cú pháp chuẩn:** `\GraphMST{<graph-id>}[ algorithm = kruskal | prim, start = <v>, forest = false, mode = min | max, trace = false, into = <mst-id> ]`
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID đồ thị | Bắt buộc trong dạng khóa | Thay vị trí `{<graph-id>}`. |
| `algorithm` | `kruskal`, `prim` | `kruskal` | Kruskal (sắp xếp cạnh + DSU) hoặc Prim (Min-Heap mở rộng từ `start`). |
| `start` | ID đỉnh | Đỉnh đầu với Prim | Đỉnh khởi đầu (chỉ hợp lệ khi `algorithm=prim`). |
| `forest` | Boolean | `false` | `true` cho phép trả rừng khung nhỏ nhất khi đồ thị không liên thông (`status=forest`). |
| `mode` | `min`, `max` | `min` | Tìm cây khung nhỏ nhất (`min`) hoặc lớn nhất (`max`). |
| `trace` | Boolean | `false` | Ghi quyết định `accept`, `reject-cycle`, `reject-loop` (Kruskal) hoặc `root`, `accept`, `reject-internal` (Prim). |
| `into` | ID kết quả | Bắt buộc | Lưu danh sách cạnh `edge_ids`, tổng trọng số `weight`, trạng thái `tree`/`forest`/`disconnected`/`empty`. |

* **Ví dụ ngắn:**
  ```latex
  \GraphMST{Grid}[algorithm=kruskal, trace=true, into=kr1]
  ```

---

<a id="nhom-4"></a>
### 2.4. Nhóm 4 — Thuật toán Olympic & Nâng cao (5 lệnh)

<a id="cmd-graphmatching"></a>
#### 1. `\GraphMatching` — Cặp ghép Cực đại, Định lý Kőnig & Tập Chứng nhân Hall

* **Mục đích:** Tìm cặp ghép cực đại $\nu(G)$ trên đồ thị lưỡng phân $G = (X, Y, E)$, dựng phủ đỉnh cực tiểu $\tau(G) = \nu(G)$ (Định lý Kőnig), kiểm tra **Điều kiện Hall** và trích xuất tường minh tập chứng nhân vi phạm $S^* \subseteq X$ cùng độ khuyết $|S^*| - |N(S^*)|$.
* **Cú pháp chuẩn:** `\GraphMatching{<graph-id>}[ verify-hall = true, vertex-cover = true, trace = false, into = <mt-id>, <keys> ]`
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID đồ thị | Bắt buộc trong dạng khóa | Thay vị trí `{<graph-id>}`. |
| `left`, `right` | Danh sách ID đỉnh | Tự tách bằng 2-tô màu Kőnig | Chỉ định tường minh hai phần $X, Y$ của đồ thị lưỡng phân. |
| `verify-hall` | Boolean | `true` | Kiểm tra Điều kiện Hall cho tập $X$; nếu không phủ hết $X$, lưu `hall_witness` ($S^*$) và `hall_defect`. |
| `vertex-cover` | Boolean | `true` | Trích xuất tập phủ đỉnh cực tiểu `vertex_cover` chứng minh $\nu(G) = \tau(G)$. |
| `trace` | Boolean | `false` | Ghi vết từng đường tăng (augmenting path). |
| `into` | ID kết quả | Bắt buộc | Lưu `size`, `matching_edges`, `vertex_cover`, `hall_satisfied`, `hall_witness`. |

* **Ví dụ ngắn:**
  ```latex
  \GraphMatching{BipG}[verify-hall=true, into=mt1]
  ```

---

<a id="cmd-graphflow"></a>
#### 2. `\GraphFlow` — Luồng Cực đại – Lát cắt Cực tiểu & Định lý Menger

* **Mục đích:** Tính luồng cực đại – lát cắt cực tiểu (Edmonds–Karp trên $\mathbb{Q}_{\ge 0}$) hoặc trực tiếp giải **Định lý Menger** tìm tập cực đại các đường đi rời nhau về đỉnh/cạnh nối $s$ với $t$ kèm lát cắt phân tách tối thiểu.
* **Cú pháp chuẩn:** `\GraphFlow{<graph-id>}[ source = <s>, sink = <t>, mode = max-flow | vertex-disjoint | edge-disjoint, trace = false, into = <fl-id> ]`
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID đồ thị | Bắt buộc trong dạng khóa | Thay vị trí `{<graph-id>}`. |
| `source`, `sink` | ID đỉnh | Bắt buộc | Đỉnh nguồn $s$ và đỉnh thu $t$ ($s \neq t$). |
| `mode` | `max-flow`, `edge-disjoint`, `vertex-disjoint` | `max-flow` | Sức chứa cạnh theo trọng số, Menger cạnh (sức chứa 1), hoặc Menger đỉnh (tự tách đỉnh $v \to v_{\text{in}} \to v_{\text{out}}$). |
| `trace` | Boolean | `false` | Ghi vết từng đường tăng luồng và luồng dư. |
| `into` | ID kết quả | Bắt buộc | Lưu `max_flow`, `min_cut`, `path_count`, `disjoint_paths`. |

* **Ví dụ ngắn:**
  ```latex
  \GraphFlow{Net}[source=S, sink=T, mode=vertex-disjoint, into=mg1]
  ```

---

<a id="cmd-graphcoloring"></a>
#### 3. `\GraphColoring` — Tô màu Đỉnh ($\chi(G)$), Chuỗi Kempe & Ramsey $R(s,t)$

* **Mục đích:** Giải bài toán tô màu đỉnh (xếp lịch thi Chuyên đề 11.3 bằng Greedy, DSATUR hoặc Exact), minh họa định lý 5 màu đồ thị phẳng bằng **Chuỗi Kempe**, hoặc kiểm tra sự tồn tại clique đơn sắc **Ramsey** trên đồ thị tô 2 màu cạnh.
* **Cú pháp chuẩn:** `\GraphColoring{<graph-id>}[ mode = vertex | planar-5color | edge-ramsey, algorithm = dsatur, into = <col-id>, <keys> ]`
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID đồ thị | Bắt buộc trong dạng khóa | Thay vị trí `{<graph-id>}`. |
| `mode` | `vertex`, `planar-5color`, `edge-ramsey` | `vertex` | Tô đỉnh tổng quát, tô 5 màu đồ thị phẳng có vết hoán đổi Chuỗi Kempe, hoặc dò clique đơn sắc $K_s$/$K_t$ trên cạnh 2 màu. |
| `algorithm` | `greedy`, `dsatur`, `exact` | `dsatur` | Áp dụng cho `mode=vertex` (`exact` chứng minh sắc số tối thiểu `optimal=true`). |
| `max-colors` | Số nguyên dương | — | Ràng buộc số màu tối đa (cho bài toán xếp lịch). |
| `ramsey-target` | `{s, t}` | `{3, 3}` | Kích thước clique đơn sắc cần kiểm tra khi `mode=edge-ramsey`. |
| `search-limit` | Số nguyên dương | `200000` | Ngân sách nút quay lui cho `algorithm=exact`. |
| `trace` | Boolean | `false` | Ghi sự kiện `select`, `assign`, `backtrack` hoặc hoán đổi `kempe-swap`. |
| `into` | ID kết quả | Bắt buộc | Lưu trạng thái (`colored`/`heuristic-failed`/`impossible`/`limit-exceeded`), `color_count`, `color.<v>`, `has_monochromatic`. |

* **Ví dụ ngắn:**
  ```latex
  \GraphColoring{G}[algorithm=exact, max-colors=3, into=co1]
  \GraphColoring{K5_2c}[mode=edge-ramsey, ramsey-target={3,3}, into=ram1]
  ```

---

<a id="cmd-graphextremal"></a>
#### 4. `\GraphExtremal` — Đồ thị Cực trị (Mantel, Turán, Zarankiewicz, Clique & Max-Cut)

* **Mục đích:** Tính số clique $\omega(G)$ và số độc lập $\alpha(G)$, kiểm tra sự xuất hiện của đồ thị con cấm ($K_3, K_{r+1}, C_4$), đối chiếu trực tiếp với cận **Mantel / Turán / Zarankiewicz**, và tìm phân hoạch lát cắt cực đại (**Max-Cut**, chứng minh bổ đề bậc nội bộ $\le \lfloor \Delta/2 \rfloor$ của IMO 2001).
* **Cú pháp chuẩn:** `\GraphExtremal{<graph-id>}[ forbidden = K3 | K4 | C4 | none, clique = true, max-cut = false, into = <ext-id> ]`
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID đồ thị | Bắt buộc trong dạng khóa | Thay vị trí `{<graph-id>}`. |
| `forbidden` | `K3`, `K<r>`, `C4`, `none` | `K3` | Kiểm tra đồ thị có chứa đồ thị con cấm hay không và xuất chứng cứ + cận cực trị tương ứng. |
| `clique` | Boolean | `true` | Tìm clique cực đại (`omega`, `max_clique`) và tập độc lập cực đại (`alpha`, `max_independent`). |
| `max-cut` | Boolean | `false` | Tìm phân hoạch $V = V_1 \cup V_2$ cực đại hóa số cạnh qua biên `max_cut_value`. |
| `search-limit` | Số nguyên dương | `200000` | Ngân sách quay lui cho đồ thị lớn. |
| `into` | ID kết quả | Bắt buộc | Lưu các đại lượng cực trị và cận lý thuyết. |

* **Ví dụ ngắn:**
  ```latex
  \GraphExtremal{T83}[forbidden=K4, max-cut=true, into=ext1]
  ```

---

<a id="cmd-graphtournament"></a>
#### 5. `\GraphTournament` — Phân tích Đồ thị Giải đấu (Landau, Rédei, Camion, Kings)

* **Mục đích:** Kiểm định dãy điểm số theo **Định lý Landau**, dựng đường đi Hamilton có hướng (**Định lý Rédei**), chu trình Hamilton khi liên thông mạnh (**Định lý Camion**), tìm toàn bộ đỉnh **King (2-King)** và đếm số **bộ ba nghịch lý** so với cực đại lý thuyết.
* **Cú pháp chuẩn:**
  ```latex
  \GraphTournament{<graph-id>}[ into = <trn-id>, <keys> ]
  \GraphTournament[ score-sequence = {<s1,...,sn>}, into = <trn-id> ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID đồ thị có hướng | — | Giải đấu đầu vào (kiểm tra mỗi cặp đỉnh có đúng 1 cung nối). |
| `score-sequence` | Danh sách nguyên $\ge 0$ | — | Chế độ kiểm định Landau độc lập (có thể dựng 1 giải đấu mẫu nếu hợp lệ). |
| `find-kings` | Boolean | `true` | Tìm toàn bộ đỉnh King (đến được mọi đỉnh khác qua $\le 2$ cung). |
| `redei-path` | Boolean | `true` | Dựng đường đi Hamilton có hướng bằng chèn quy nạp Rédei (và chu trình Camion nếu liên thông mạnh). |
| `count-triples` | Boolean | `true` | Tính số bộ ba nghịch lý $\binom{n}{3} - \sum \binom{s_i}{2}$ và giá trị cực đại $C_{\max}$. |
| `into` | ID kết quả | Bắt buộc | Lưu kết quả phân tích giải đấu. |

* **Ví dụ ngắn:**
  ```latex
  \GraphTournament{Giai5}[find-kings=true, count-triples=true, into=trn5]
  ```

---

<a id="nhom-5"></a>
### 2.5. Nhóm 5 — Hình học Tổ hợp, Bao lồi & Mạng lưới Ô vuông $\mathbb{Z}^2$ (4 lệnh)

<a id="cmd-graphconvexhull"></a>
#### 1. `\GraphConvexHull` — Bao lồi, Thước kẹp xoay (Rotating Calipers), Jung, Lune & Reuleaux

* **Mục đích:** Dựng bao lồi $\mathrm{Conv}(S)$ của tập điểm $S \subset \mathbb{R}^2$ bằng Graham Scan hoặc Jarvis March, tìm đường kính và toàn bộ cặp điểm **Antipodal** bằng thuật toán **Rotating Calipers** $O(n)$, tính hình tròn phủ **Định lý Jung** ($R \le D/\sqrt{3}$), miền Trăng khuyết **Lune** và thông số hình hằng đường kính **Reuleaux**.
* **Cú pháp chuẩn:** `\GraphConvexHull{<hull-id>}[ points = {A/(0,0), ...}, algorithm = graham | jarvis, calipers = true, <keys> ]`
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID đối tượng bao lồi | Bắt buộc trong dạng khóa | Thay vị trí `{<hull-id>}`. |
| `points` | Danh sách `P/(x,y)` | Bắt buộc | Tập điểm hữu hạn trong mặt phẳng $\mathbb{R}^2$. |
| `algorithm` | `graham`, `jarvis` | `graham` | Thuật toán dựng bao lồi (dùng hoàn toàn tích có hướng 2D chính xác). |
| `calipers` | Boolean | `true` | Chạy Thước kẹp xoay tìm `diameter`, `diameter_sq` và danh sách cặp `antipodal_pairs`. |
| `jung` | Boolean | `false` | Tính hình tròn bao nhỏ nhất và kiểm chứng cận Jung $R \le D/\sqrt{3}$. |
| `lune` | Boolean | `false` | Tính thông số miền Trăng khuyết $\mathcal{L}(A,B) = B(A,D) \cap B(B,D)$. |
| `reuleaux` | Boolean | `false` | Nếu bao lồi là đa giác đều lẻ cạnh, tính chu vi Barbier $\pi D$ và diện tích Blaschke–Lebesgue. |
| `trace` | Boolean | `false` | Ghi vết stack Graham hoặc bước xoay cặp Antipodal. |

* **Ví dụ ngắn:**
  ```latex
  \GraphConvexHull{HullS}[points={A/(0,0), B/(5,1), C/(4,4), D/(2,3), E/(0,3)},
    calipers=true, jung=true]
  ```

---

<a id="cmd-graphlatticepolygon"></a>
#### 2. `\GraphLatticePolygon` — Đa giác Nguyên $\mathbb{Z}^2$, Công thức Pick & Đa thức Ehrhart

* **Mục đích:** Phân tích đa giác đơn có đỉnh nguyên trên $\mathbb{Z}^2$: đếm điểm nguyên biên $B$ qua $\gcd$, điểm nguyên trong $I$, diện tích bằng **Công thức Pick** ($S = I + \frac{B}{2} - 1$), xuất **Đa thức Ehrhart** $L_P(t) = S t^2 + \frac{B}{2} t + 1$ (cùng kiểm chứng Ehrhart–Macdonald) và kiểm tra điều kiện **Định lý Minkowski** khi đối tâm.
* **Cú pháp chuẩn:** `\GraphLatticePolygon{<poly-id>}[ vertices = {(0,0), (5,1), (2,4)}, ehrhart = true, <keys> ]`
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID đa giác nguyên | Bắt buộc trong dạng khóa | Thay vị trí `{<poly-id>}`. |
| `vertices` | Danh sách cặp nguyên `(x,y)` | Bắt buộc | Các đỉnh nguyên theo thứ tự vòng quanh đa giác đơn. |
| `ehrhart` | Boolean | `true` | Sinh đa thức Ehrhart $L_P(t)$ và đa thức phần trong $L_{P^\circ}(t) = (-1)^2 L_P(-t)$. |
| `list-points` | Boolean | `true` | Liệt kê danh sách tọa độ điểm nguyên trong ($I$) và trên biên ($B$) để vẽ bằng `\GraphTikzDrawGrid`. |
| `minkowski-check` | Boolean | `false` | Nếu đa giác lồi đối xứng qua $(0,0)$, kiểm tra ngưỡng diện tích $S \ge 4$ và chỉ ra 1 điểm nguyên khác $(0,0)$. |

* **Ví dụ ngắn:**
  ```latex
  \GraphLatticePolygon{P1}[vertices={(0,0), (5,1), (3,4), (1,3)}, ehrhart=true]
  ```

---

<a id="cmd-graphgridtile"></a>
#### 3. `\GraphGridTile` — Lát gạch Bảng Ô vuông Khuyết, Bất biến Caro & Căn Đơn vị Phức (Klarner)

* **Mục đích:** Phân tích khả năng lát kín bảng ô vuông $m \times n$ có khoét lỗ `holes` bằng gạch Domino $1 \times 2$, thanh $1 \times k$ hoặc L-tromino: kiểm tra bất biến tô màu Caro, bất biến **căn bậc $k$ của đơn vị** (tính chính xác trong vòng đa thức nguyên $\mathbb{Z}[\omega]/(\Phi_k(\omega))$) và dựng nghiệm lát Domino cụ thể qua cặp ghép lưỡng phân.
* **Cú pháp chuẩn:** `\GraphGridTile{<board-id>}[ rows = <m>, cols = <n>, holes = {...}, tile = 1x2 | 1x<k> | L-tromino, <keys> ]`
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID bảng ô vuông | Bắt buộc trong dạng khóa | Thay vị trí `{<board-id>}`. |
| `rows`, `cols` | Số nguyên dương | Bắt buộc | Số hàng $m$ và số cột $n$ của bảng. |
| `holes` | Danh sách ô `(r,c)` | Trống | Các ô bị cắt bỏ khỏi bảng (chỉ số hàng/cột tính từ `1`). |
| `tile` | `1x2`, `1x<k>`, `L-tromino` | `1x2` | Hình dạng viên gạch lát. |
| `invariant` | `auto`, `chessboard`, `complex-roots`, `none` | `auto` | Tự chọn phép thử bất biến (Caro 2 màu cho `1x2`, căn bậc $k$ đơn vị cho `1x<k>`). |
| `solve` | Boolean | `true` | Nếu vượt bất biến và `tile=1x2`, giải cụ thể 1 phương án lát kín bằng cặp ghép hoàn hảo. |

* **Ví dụ ngắn:**
  ```latex
  \GraphGridTile{BanCo8}[rows=8, cols=8, holes={(1,1),(8,8)}, tile=1x2]
  ```

---

<a id="cmd-graphfarey"></a>
#### 4. `\GraphFarey` — Dãy Farey $F_n$, Cây Stern–Brocot & Lưới Frobenius–Sylvester

* **Mục đích:** Sinh dãy Farey cấp $n$ (kiểm chứng $bc - ad = 1$ và tam giác rỗng diện tích $1/2$), dựng cây nhị phân **Stern–Brocot** đến độ sâu $d$, hoặc giải bài toán đổi tiền **Frobenius–Sylvester** ($g(a,b) = ab - a - b$, $N(a,b) = \frac{(a-1)(b-1)}{2}$).
* **Cú pháp chuẩn:**
  ```latex
  \GraphFarey{<id>}[ order = <n> ]
  \GraphFarey{<id>}[ stern-brocot-depth = <d> ]
  \GraphFarey{<id>}[ frobenius = {<a>, <b>} ]
  ```
* **Bảng Tham số (`l3keys`):**

| Tên khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `id` | ID đối tượng | Bắt buộc trong dạng khóa | Thay vị trí `{<id>}`. |
| `order` | Số nguyên dương | — | Sinh dãy Farey $F_n$ các phân số tối giản trong $[0,1]$ có mẫu $\le n$. |
| `stern-brocot-depth` | Số nguyên $1..6$ | — | Dựng cây Stern–Brocot (vẽ được trực tiếp bằng `\GraphTikzDrawTree`). |
| `frobenius` | `{a, b}` | — | Hai số nguyên dương nguyên tố cùng nhau để tính $g(a,b)$, $N(a,b)$ và lưới chữ nhật $[0,b] \times [0,a]$. |

* **Ví dụ ngắn:**
  ```latex
  \GraphFarey{F5}[order=5]
  \GraphFarey{Frob}[frobenius={5,7}]
  ```

---

<a id="nhom-6"></a>
### 2.6. Nhóm 6 — Truy xuất Thuộc tính Dot-Notation & Lược đồ Dữ liệu (3 lệnh)

<a id="cmd-graphval"></a>
#### 1. `\GraphVal` — Đọc giá trị thô có thể mở rộng (Fully Expandable)

* **Cú pháp:** `\GraphVal{id.prop}` hoặc `\GraphVal[id=id.prop]`
* **Quy tắc kỹ thuật:** Dạng `[id=...]` dùng bộ đọc mở rộng thuần túy (chỉ nhận khóa literal `id`, bỏ khoảng trắng quanh `=`). `\GraphVal` **chỉ đọc dữ liệu đã có sẵn** mà không chạy tính toán lazy hay gán biến (gọi `\GraphAnalyze{G}[fields={...}]` trước nếu dùng trong `\edef`). ID/đường dẫn không tồn tại hoặc nhóm chưa tính đều mở rộng an toàn thành `na`.
* **Ví dụ:** `\edef\EdgeCount{\GraphVal{G.edge_count}}`

<a id="cmd-graphprint"></a>
#### 2. `\GraphPrint` — In giá trị định dạng toán học chuẩn

* **Cú pháp:** `\GraphPrint{id.prop}[ fmt = auto | raw | math | frac | dec | path | matrix | list ]`
* **Quy tắc kỹ thuật:** Tự động tính nhóm dữ liệu lazy khi cần. `frac` in phân số $\frac{p}{q}$; `dec` in thập phân; `path` nối nhãn đỉnh bằng $\to$; `matrix` in hàng toán học; `list` in tập hợp $\{...\}$; `raw` in token thô; `auto` tự chọn theo kiểu (ánh xạ `true`/`false` sang *Có*/*Không*, `na` sang dấu gạch ngang). Đường dẫn hoặc định dạng không hợp lệ báo lỗi.
* **Ví dụ:** `\GraphPrint{sp1.path}[fmt=path]`

<a id="cmd-graphget"></a>
#### 3. `\GraphGet` — Lưu giá trị thô vào macro LaTeX cục bộ

* **Cú pháp:** `\GraphGet{id.prop}[ into = \macro ]`
* **Quy tắc kỹ thuật:** Tự tính dữ liệu lazy, gán bản sao token dữ liệu cục bộ vào `\macro` theo nhóm TeX hiện hành (từ chối ghi đè lệnh hệ thống được bảo vệ).
* **Ví dụ:** `\GraphGet{G.deg.A}[into=\DegreeA]`

#### Bảng Tra Cứu Toàn Diện Thuộc Tính (`Property Schema`, `schema_version = 2`)

> **Thuộc tính chung:** Mọi đối tượng đều có `kind`, `schema_version` (`2`) và `status`. Mọi kết quả gắn đồ thị có `graph_id`. Mọi kết quả bộ giải có `trace_enabled`, `trace_count`, và `trace.<i>.<field>` ($i \ge 1$).

| Đối tượng (`kind`) | Thuộc tính Dot-Notation (`<id>.<property>`) | Ý nghĩa & Nhóm làm nóng lazy |
| :--- | :--- | :--- |
| **`graph` (`G`)** | `vertex_count`, `edge_count`, `vertices`, `edges`, `directed`, `multigraph`, `weighted`, `edge.<e>.from`, `edge.<e>.to`, `edge.<e>.weight` | Thông số cấu trúc cơ bản *(sẵn sàng ngay khi tạo)*. |
| | `deg.<v>`, `in_deg.<v>`, `out_deg.<v>`, `min_deg`, `max_deg`, `avg_deg`, `degree_sum`, `in_degree_sum`, `out_degree_sum`, `handshake_ok`, `odd_vertices` | Bậc đỉnh & kiểm chứng bắt tay *(nhóm `degrees`)*. |
| | `is_connected`, `component_count`, `component.<i>`, `component_of.<v>`, `is_strongly_connected`, `strong_component_count`, `strong_component.<i>`, `strong_component_of.<v>` | Liên thông yếu & liên thông mạnh *(nhóm `connectivity`)*. |
| | `is_bipartite`, `bipartition.<v>`, `odd_cycle`, `is_tree`, `bridges`, `articulation_points`, `kappa`, `lambda` | Lưỡng phân Kőnig, cây, cầu, khớp, độ liên thông *(nhóm `bipartite`, `tree`, `cuts`)*. |
| | `is_planar`, `faces_count`, `kuratowski_witness`, `spanning_trees`, `prufer_code`, `adj_matrix`, `weight_matrix`, `inc_matrix`, `adj.<u>.<v>`, `weight.<u>.<v>`, `inc.<v>.<e>` | Phẳng Euler, số cây khung Kirchhoff, mã Prüfer & ma trận *(nhóm `planar`, `kirchhoff`, `prufer`, `matrices`)*. |
| **`degree-sequence`** | `sequence`, `is_graphical`, `reduction_count`, `reduction.<i>` | Kiểm định Havel–Hakimi (`status`: `graphical` / `not-graphical`). |
| **`algebra`** | `power`, `power_matrix`, `power_entry.<i>.<j>`, `laplacian_matrix`, `triangles`, `corners_k12`, `trace_A2`, `trace_A3`, `is_friendship`, `lambda_max`, `lambda_min`, `spectrum` | Đại số ma trận, đếm xích $A^k$, tam giác $\mathrm{Tr}(A^3)/6$, phổ & Tình bạn. |
| **`traversal`** | `method`, `order`, `roots`, `parent.<v>`, `parent_edge.<v>`, `depth.<v>`, `tree_edges`, `has_cycle` | Kết quả duyệt BFS/DFS (`status`: `ok` / `empty`). |
| **`euler`** | `algorithm`, `start`, `end`, `odd_count`, `odd_vertices`, `reason`, `path`, `edge_ids`, `postman_status`, `base_weight`, `extra_weight`, `weight`, `matching`, `duplicate_edges`, `walk_count`, `walk.<i>.edge`, `walk.<i>.copy`, `walk.<i>.from`, `walk.<i>.to` | Phân loại Euler (`euler-circuit`/`euler-path`/`non-eulerian`), `reason` (`balanced`/`open-trail`/`disconnected`/`degree-mismatch`/`trivial`/`empty`) & Người đưa thư. |
| **`hamilton`** | `type`, `optimize`, `path`, `edge_ids`, `weight`, `optimal`, `satisfies_dirac`, `satisfies_ore`, `longest_length`, `states_visited` | Hamilton, TSP, Dirac/Ore & Đường đi dài nhất (`found`/`not-found`/`limit-exceeded`). |
| **`dijkstra`** | `start`, `end`, `distance`, `reachable`, `path`, `edge_ids`, `dist.<v>`, `prev.<v>`, `prev_edge.<v>`, `path_to.<v>`, `edges_to.<v>`, `settled_order` | Đường đi ngắn nhất từ 1 nguồn (`ok` / `unreachable`). |
| **`floyd-warshall`** | `dist.<u>.<v>`, `path.<u>.<v>`, `edges.<u>.<v>`, `distance_matrix`, `has_negative_cycle`, `diameter`, `radius`, `centers` | Khoảng cách mọi cặp, chu trình âm (`ok` / `negative-cycle`) & tâm đồ thị. |
| **`mst`** | `algorithm`, `edge_ids`, `weight`, `component_count` | Cây/rừng khung nhỏ nhất (`tree`/`forest`/`disconnected`/`empty`). |
| **`matching`** | `size`, `matching_edges`, `vertex_cover`, `hall_satisfied`, `hall_witness`, `hall_defect` | Cặp ghép Kőnig ($\nu = \tau$) & chứng nhân Hall $S^*$. |
| **`flow`** | `source`, `sink`, `mode`, `max_flow`, `min_cut`, `path_count`, `disjoint_paths` | Luồng cực đại, lát cắt cực tiểu & đường đi rời đỉnh/cạnh Menger. |
| **`coloring`** | `mode`, `algorithm`, `color.<v>`, `color_count`, `optimal`, `states_visited`, `has_monochromatic`, `mono_clique` | Tô màu đỉnh (`colored`/`heuristic-failed`/`impossible`/`limit-exceeded`), Kempe & Ramsey. |
| **`extremal`** | `omega`, `max_clique`, `alpha`, `max_independent`, `is_forbidden_free`, `forbidden_witness`, `mantel_bound`, `turan_bound`, `zarankiewicz_bound`, `max_cut_value`, `max_cut_part1`, `max_cut_part2` | Chỉ số cực trị đồ thị, chứng cứ đồ thị con cấm & Max-Cut. |
| **`tournament`** | `scores`, `is_landau_valid`, `redei_path`, `camion_circuit`, `kings`, `cyclic_triples`, `max_cyclic_triples` | Dãy điểm Landau, đường Rédei, chu trình Camion, Kings & bộ ba nghịch lý. |
| **`convex-hull`** | `hull_vertices`, `hull_count`, `diameter`, `diameter_sq`, `diameter_pair`, `antipodal_pairs`, `area`, `perimeter`, `jung_center`, `jung_radius`, `reuleaux_area` | Bao lồi, Thước kẹp xoay, vòng tròn Jung & hình hằng đường kính. |
| **`lattice-polygon`** | `interior`, `boundary`, `area`, `ehrhart`, `ehrhart_interior`, `minkowski_holds`, `minkowski_point` | Công thức Pick ($I, B, S$), Đa thức Ehrhart & kiểm chứng Minkowski. |
| **`grid-tile`** | `rows`, `cols`, `cell_count`, `tileable`, `black_count`, `white_count`, `complex_sum`, `tiling_edges` | Bất biến Caro, tổng căn đơn vị phức Klarner & phương án lát Domino. |
| **`farey`** | `sequence`, `count`, `frobenius_number`, `missing_count`, `tree_edges` | Dãy Farey $F_n$, Cây Stern–Brocot & số Frobenius–Sylvester. |
| **`true-false`** | `result_id`, `seed`, `item_count`, `item.<i>.level`, `item.<i>.template`, `item.<i>.answer` | Bộ 4 mệnh đề Đúng/Sai THPT 2025+ ($i = 1, \dots, 4$). |

---

<a id="nhom-7"></a>
### 2.7. Nhóm 7 — Trình bày Sư phạm SGK, Chứng minh & Khảo thí THPT 2025+ (8 lệnh)

<a id="cmd-graphprintdegreetable"></a>
#### 1. `\GraphPrintDegreeTable` — Bảng bậc đỉnh & Đẳng thức bắt tay

* **Cú pháp:** `\GraphPrintDegreeTable{<graph-id>}[ orientation = auto | rows | columns, handshake = true, highlight-odd = true, style = textbook | compact ]`
* **Hành vi:** `auto` chọn dạng cột khi $n \le 8$ và dạng hàng khi $n > 8$. Đồ thị có hướng hiển thị đủ tổng bậc, bán bậc vào $\deg^-$ và bán bậc ra $\deg^+$. Kèm dòng kiểm chứng $\sum \deg(v) = 2|E|$ (hoặc $\sum \deg^- = \sum \deg^+ = |E|$).

<a id="cmd-graphprintmatrix"></a>
#### 2. `\GraphPrintMatrix` — In các ma trận đồ thị chuẩn toán học

* **Cú pháp:** `\GraphPrintMatrix{<id>}[ type = adj | weight | inc | laplacian | dist | power, delimiters = paren | bracket | table, labels = true, inf-symbol = \infty ]`
* **Hành vi:** Truyền ID đồ thị `G` cho `adj`/`weight`/`inc`/`laplacian`, ID kết quả Floyd–Warshall cho `dist`, hoặc ID kết quả `\GraphAlgebra` cho `power`. Ma trận rỗng hiển thị kích thước $n \times m$ thay cho khung trống.

<a id="cmd-graphprinttracetable"></a>
#### 3. `\GraphPrintTraceTable` — Bảng vết từng bước thống nhất

* **Cú pháp:** `\GraphPrintTraceTable{<res-id>}[ from = 1, to = <last>, detail = full | compact, style = textbook | compact, highlight-fixed = true, page-breaks = false ]`
* **Hành vi:** Yêu cầu kết quả đã bật `trace = true`. Hỗ trợ toàn bộ bộ giải (Dijkstra, Floyd–Warshall, Kruskal DSU, Prim, Fleury, Hierholzer, BFS/DFS, Prüfer, Matching, Kempe). Với bảng Dijkstra rộng, tự động tách dải cột đỉnh theo bề rộng trang và lặp cột Bước + Đỉnh cố định. Trong Beamer/hộp, dùng `page-breaks = false`.

<a id="cmd-graphexplaineuler"></a>
#### 4. `\GraphExplainEuler` — Lời giải tiếng Việt chi tiết cho Euler & Người đưa thư

* **Cú pháp:** `\GraphExplainEuler{<eu-id>}[ show-walk = true, show-postman = auto ]`
* **Hành vi:** Sinh lập luận tiếng Việt chuẩn SGK: xét tính liên thông của phần có cạnh, liệt kê đỉnh bậc lẻ (hoặc so sánh $\deg^+$ và $\deg^-$), kết luận phân loại đồ thị gốc, nêu lộ trình, và giải thích riêng bước ghép cặp/nhân đôi cạnh + tổng chi phí nếu bật `chinese-postman = true`.

<a id="cmd-graphprintproofbox"></a>
#### 5. `\GraphPrintProofBox` — Khung chứng minh sư phạm & Olympic tự động

* **Cú pháp:** `\GraphPrintProofBox{<res-id>}[ style = textbook | olympiad, show-formula = true, lang = vi | en ]`
* **Hành vi:** Tự động dựng khung lập luận toán học chặt chẽ cho: bác bỏ ghép cặp bằng tập chứng nhân Hall ($|N(S^*)| < |S^*|$), kiểm định đồ thị phẳng ($E \le 3V - 6$ / $2V - 4$), Công thức Pick ($S = I + B/2 - 1$) & Đa thức Ehrhart, bất biến lát gạch Caro / Căn đơn vị phức Klarner, hoặc cực trị Mantel–Turán–Zarankiewicz.

<a id="cmd-graphbuildtruefalse"></a>
#### 6. `\GraphBuildTrueFalse` — Sinh 4 mệnh đề Đúng/Sai THPT 2025+ (có kiểm chứng)

* **Cú pháp:** `\GraphBuildTrueFalse{<graph-id>}[ result = <res-id>, seed = 0, into = <tf-id> ]`
* **Quy tắc định dạng & kiểm chứng:**
  - Sinh đúng 4 ý theo thứ tự phân mức nội bộ `NB` $\to$ `TH` $\to$ `VD` $\to$ `VDC`. Mọi mệnh đề đúng và biến thể sai đều được **kiểm chứng lại bằng số học chính xác** (tuyệt đối không dùng nghiệm tạm `heuristic-failed`/`limit-exceeded`).
  - Lựa chọn xác định qua `(seed + i - 1) mod k` trong $k$ ứng viên hợp lệ ở mức thứ $i$ để tái lập 100% cùng bộ câu hỏi. Thiếu ứng viên ở bất kỳ mức nào sẽ báo lỗi trước khi đăng ký.
  - *NB:* số đỉnh/cạnh, bậc đỉnh. *TH:* tổng bậc bắt tay, thành phần liên thông, lưỡng phân. *VD:* chi phí lộ trình cụ thể, điều kiện Euler, tính cây. *VDC:* tính tối ưu của lộ trình/MST/Người đưa thư, số cây khung Kirchhoff, diện tích Pick, hoặc hệ quả liên thông khi xóa 1 cạnh.

<a id="cmd-graphprinttruefalseitems"></a>
#### 7. `\GraphPrintTrueFalseItems` — In 4 mệnh đề Đúng/Sai

* **Cú pháp:** `\GraphPrintTrueFalseItems{<tf-id>}[ mode = student | key | solution, layout = 1col | 2col, show-levels = false ]`
* **Hành vi:** `student` in a)–d) và ẩn tuyệt đối đáp án, chứng cứ và nhãn mức độ; `key` in a)–d) kèm Đúng/Sai; `solution` in đầy đủ mệnh đề, đáp án và chứng cứ toán học.

<a id="cmd-graphformatshortanswer"></a>
#### 8. `\GraphFormatShortAnswer` — Chuẩn hóa đáp án Trả lời ngắn $\le 4$ ký tự

* **Cú pháp:**
  ```latex
  \GraphFormatShortAnswer{<id>.<prop>}[ decimals = auto | 0..3, decimal-mark = comma | dot, into = \macro ]
  \GraphFormatShortAnswer[ value = <rat>, decimals = auto | 0..3, decimal-mark = comma | dot, into = \macro ]
  ```
* **Quy tắc nghiệm thu chặt:** Chỉ nhận chữ số ASCII, dấu `-` ở đầu (khi âm) và tối đa 1 dấu thập phân `,` hoặc `.` — **mọi ký tự kể cả `-` và `,` đều tính 1 ô trong giới hạn 4 ô phiếu thi THPT 2025+**. Làm tròn nửa đơn vị ra xa $0$, chuẩn hóa `-0` thành `0`. Số không hữu hạn, thập phân vô hạn khi `decimals=auto`, hoặc chuỗi vượt 4 ô đều báo lỗi (không làm hỏng `\macro`).

---

<a id="nhom-8"></a>
### 2.8. Nhóm 8 — Động cơ Đồ họa TikZ Độc lập & Theme Engine 3 Tầng (11 lệnh)

Driver `fastgraph-tikz-driver` được nạp sẵn cùng `\usepackage{fastgraph}`, **độc lập 100%** (chỉ dùng PGF/TikZ, không phụ thuộc gói ngoài).

#### Kiến trúc Style 3 Tầng & 5 Chủ đề Dựng sẵn (`theme` / `preset`)

Thứ tự phân giải chính xác từ thấp đến cao:
$$\text{Mặc định nội bộ} \longrightarrow \textbf{Tầng 1: Preset / Theme (Role Styles)} \longrightarrow \textbf{Tầng 2: Kiểu có tên \& \texttt{\textbackslash GraphTikzSet}} \longrightarrow \textbf{Tầng 3: Ghi đè cục bộ tại lệnh vẽ}$$

| Chủ đề (`preset`) | Nền (`canvas`) | Đỉnh & Cạnh (`primary`) | Tô sáng (`highlight`) & Cầu (`bridge`) | Nhãn trọng số (`weight`) |
| :--- | :--- | :--- | :--- | :--- |
| `sgk-vietnam` *(mặc định)* | Trắng | Nút tròn nền trắng, viền & cạnh đen/xanh đậm `0.9pt` | Đường đậm đỏ `1.5pt`; cầu gạch nét riêng | Nền trắng che nét (`halo`) |
| `exam-bw` | Trắng | Đen tuyền sắc nét tối ưu in photocopy, không bết mực | Nét rất dày `1.8pt` hoặc `double`; tô màu bằng họa tiết + chỉ số nhóm | Chữ nhỏ đậm, nền trắng |
| `modern-color` | Kem nhạt `#FAFBFD` | Đỉnh Indigo, cạnh Slate trung tính `0.9pt` | Màu tương phản Amber/Teal kèm độ dày tăng cường | Bo góc nhẹ, nền đồng `canvas` |
| `beamer-slide` | Trong suốt | Nút lớn `7.5mm`, nét dày `1.3pt`, chữ lớn | Đỏ tươi `2.0pt`, hộp bao cố định tuyệt đối qua các overlay | Phông `\normalsize\bfseries` |
| `blueprint-dark` | Xanh đậm `#0F172A` | Đỉnh & cạnh trắng/Cyan sáng | Vàng phát sáng `#FACC15` | Chữ trắng, nền trùng `#0F172A` |

---

<a id="cmd-graphtikzset"></a>
#### 1. `\GraphTikzSet` — Cấu hình chủ đề và ghi đè style cho phạm vi nhóm TeX hiện hành
* **Cú pháp:** `\GraphTikzSet[ theme = <name>, vertex-style = {...}, edge-style = {...}, highlight-style = {...}, weight-style = {...}, bridge-style = {...}, canvas-style = {...} ]`
* **Hành vi:** Nếu chỉ định `theme=`, đổi chủ đề và xóa ghi đè cũ trước khi áp các khóa kiểu mới. Nếu chỉ đặt khóa kiểu, nối tiếp vào cấu hình hiện hành.

<a id="cmd-graphtikzdefinestyle"></a>
#### 2. `\GraphTikzDefineStyle` — Đăng ký kiểu vẽ cá nhân có tên toàn tài liệu
* **Cú pháp:** `\GraphTikzDefineStyle{<style-name>}[ preset = <preset>, vertex-style = {...}, edge-style = {...}, highlight-style = {...}, weight-style = {...}, bridge-style = {...}, canvas-style = {...} ]`
* **Hành vi:** Đăng ký toàn tài liệu; trùng tên preset hoặc tên đã tồn tại báo lỗi.

<a id="cmd-graphtikzdraw"></a>
#### 3. `\GraphTikzDraw` — Lệnh vẽ đồ thị toàn diện (Smart Context)
* **Cú pháp chuẩn:** `\GraphTikzDraw{<graph-id>}[ <keys> ]`
* **Bảng Tham số (`l3keys`):**

| Nhóm | Tên khóa | Kiểu / Giá trị | Mặc định | Ý nghĩa |
| :--- | :--- | :--- | :--- | :--- |
| **Ngữ cảnh & Theme** | `theme` | ID preset / style | Hiện hành | Chọn chủ đề hoặc kiểu đã định nghĩa. |
| | `context` | `auto`, `standalone`, `embedded` | `auto` | `auto` tự mở/đóng `tikzpicture` khi đứng ngoài và mở `scope` khi đứng trong. |
| | `width`, `scale` | Độ dài TeX / Số thực | `auto`, `1` | Tự động co giãn vừa bề rộng trang in. |
| **Hiển thị Hình học** | `vertex-size` | Độ dài TeX | `6.5mm` | Đường kính nút đỉnh. |
| | `edge-bend` | Góc (độ) \| `auto` | `auto` | Tự tách góc cong đối xứng cho đa cạnh song song và cặp cung ngược chiều $u \leftrightarrow v$; khuyên tự hướng ra phía trống. |
| | `show-weights` | Boolean | `false` | Hiện trọng số trên cạnh kèm nền che nét (`halo`). |
| | `show-degrees` | Boolean | `false` | Hiện bậc tổng bên cạnh đỉnh. |
| | `show-bridges` | Boolean | `false` | Tô nổi bật cạnh cầu (chỉ cho đồ thị vô hướng). |
| **Tích hợp Thuật toán** | `highlight` | ID kết quả | — | Tô sáng đường đi/cây/cặp ghép/luồng/clique (`traversal`, `euler`, `hamilton`, `dijkstra`, `floyd-warshall`, `mst`, `matching`, `flow`, `extremal`). |
| | `source`, `target` | ID đỉnh | — | `target` ghi đè đích cho Dijkstra; `source` + `target` chỉ định cặp đỉnh cho Floyd–Warshall. |
| | `coloring` | ID kết quả màu | — | Tô nhóm màu/họa tiết đỉnh (hoặc màu cạnh Ramsey) từ `\GraphColoring`. |
| | `number-euler-edges` | Boolean | `false` | Đánh số lượt đi `(1), (2), ...` dọc cạnh Euler / Người đưa thư (tự tách dải nhãn khi lặp cạnh). |
| | `step` | `all`, `beamer`, số nguyên $\ge 0$ | `all` | Hiện toàn bộ, tiền tố $k$ cạnh, hoặc chuỗi overlay Beamer giữ nguyên hộp bao. |
| | `overlay-from` | Số nguyên dương | `1` | Slide bắt đầu bước 1 trong chế độ `step=beamer`. |
| **Ghi đè Cục bộ** | `vertex-style`, `edge-style`, `highlight-style`, `weight-style`, `bridge-style`, `canvas-style` | Chuỗi TikZ | Kế thừa | Ghi đè Tầng 3 trong đúng lần gọi này. |

---

<a id="cmd-graphtikzedges"></a>
<a id="cmd-graphtikzvertices"></a>
<a id="cmd-graphtikzhighlightpath"></a>
#### 4–6. Bộ 3 Lệnh Ghép Lớp Chuyên Sâu (`embedded` trong `tikzpicture`)
Cho phép giáo viên tự kiểm soát thứ tự lớp nền $\to$ tô sáng $\to$ nét vẽ TikZ tùy chỉnh $\to$ nút đỉnh trên cùng một hệ tọa độ chuẩn (cạnh tự cắt theo kích thước nút từ theme hiện hành):
* **`\GraphTikzEdges{G}[ theme=..., show-weights=false, show-bridges=false, edge-style={...}, weight-style={...}, bridge-style={...} ]`**
* **`\GraphTikzHighlightPath{G}[ highlight=<res>, source=..., target=..., number-euler-edges=false, step=all, overlay-from=1, highlight-style={...} ]`**
* **`\GraphTikzVertices{G}[ theme=..., coloring=<col>, show-degrees=false, vertex-style={...} ]`**

```latex
\begin{tikzpicture}
  \GraphTikzSet[theme=exam-bw]
  \GraphTikzEdges{G}[show-weights=true]
  \GraphTikzHighlightPath{G}[highlight=sp1]
  \GraphTikzVertices{G}
\end{tikzpicture}
```

---

<a id="cmd-graphtikzdrawstep"></a>
#### 7. `\GraphTikzDrawStep` — Vẽ lũy tiến từng bước thực thi thuật toán
* **Mục đích:** Tiện ích trình diễn từng bước đơn lẻ `step=k`, dải bước `step=1..k` hoặc trình chiếu Beamer `step=beamer` (kèm chú thích nhãn tạm thời `(d, prev)` của Dijkstra hoặc tập DSU của Kruskal).
* **Cú pháp:** `\GraphTikzDrawStep{<graph-id>}[ trace = <res-id>, step = <k | 1..k | beamer>, overlay-from = 1, show-labels = true, theme = ... ]`

<a id="cmd-graphtikzdrawtree"></a>
#### 8. `\GraphTikzDrawTree` — Vẽ cây phân tầng cân đối
* **Mục đích:** Dựng cây có gốc với bố cục tầng đều (chuyên dùng cho Cây Prüfer, Cây duyệt BFS/DFS, Cây khung MST và Cây Stern–Brocot).
* **Cú pháp:** `\GraphTikzDrawTree{<tree-id>}[ root = <v>, orientation = down | right, level-sep = 1.2cm, sibling-sep = 1.0cm, theme = ... ]`

<a id="cmd-graphtikzdrawhull"></a>
#### 9. `\GraphTikzDrawHull` — Trực quan hóa Bao lồi, Thước kẹp xoay, Jung, Lune & Reuleaux
* **Mục đích:** Vẽ đám mây điểm, biên bao lồi, hai đường tựa song song (Rotating Calipers) tại cặp Antipodal cực đại, đoạn đường kính $D$, vòng tròn phủ Jung ($R \le D/\sqrt{3}$), miền Trăng khuyết Lune hoặc hình hằng đường kính Reuleaux.
* **Cú pháp:** `\GraphTikzDrawHull{<hull-id>}[ show-calipers = true, show-diameter = true, show-jung = false, show-lune = false, show-reuleaux = false, context = auto, theme = ... ]`

<a id="cmd-graphtikzdrawgrid"></a>
#### 10. `\GraphTikzDrawGrid` — Trực quan hóa Bảng Ô vuông, Pick–Ehrhart & Farey
* **Mục đích:** Vẽ bảng ô vuông khuyết kèm tô màu Caro / đường chéo / trọng số phức và các thanh gạch đã lát (`\GraphGridTile`), vẽ đa giác nguyên chấm nổi bật điểm trong $I$ và điểm biên $B$ (`\GraphLatticePolygon`), hoặc vẽ chùm tia nguyên & tam giác cơ sở Farey (`\GraphFarey`).
* **Cú pháp:** `\GraphTikzDrawGrid{<board | poly | farey-id>}[ cell-size = 7mm, coloring = none | chessboard | diagonal-k | complex-roots, show-tiling = true, show-pick-points = true, context = auto, theme = ... ]`

<a id="cmd-graphtikzexportcoords"></a>
#### 11. `\GraphTikzExportCoords` — Xuất tọa độ đỉnh sang TikZ thuần
* **Mục đích:** Tạo các `\coordinate (<prefix><v>)` bên trong `tikzpicture` để giáo viên tự do bổ sung cung tròn, chú thích hoặc đường phụ bằng TikZ thuần.
* **Cú pháp:** `\GraphTikzExportCoords{<id>}[ prefix = {} ]`

---

<a id="phan-3"></a>
## Phần 3. Bộ 5 Kịch bản Thực chiến Hoàn chỉnh (Có Bảng Đối chiếu Kết quả)

Mỗi khối mã là một tài liệu độc lập (dùng `LuaLaTeX` hoặc `XeLaTeX` với `fontspec` cho tiếng Việt Unicode). Các bảng dữ liệu kèm theo là giá trị đối chiếu chuẩn (golden fixtures) để kiểm thử triển khai.

<a id="mwe-1"></a>
### 3.1. Kịch bản 1 — Dijkstra, Bảng vết SGK & Câu hỏi THPT 2025+

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastgraph}
\begin{document}
\GraphNew{G}[
  vertices={A/(0,1), B/(2,2), C/(2,0), D/(4,2), E/(4,0), F/(6,1)},
  edges={A--B/4, A--C/2, B--C/1, B--D/5, C--D/8, C--E/10,
         D--E/2, D--F/6, E--F/3}
]
\GraphDijkstra{G}[start=A, end=F, trace=true, into=sp1]
\GraphTikzDraw{G}[theme=modern-color, highlight=sp1, show-weights=true]
\par\medskip
\noindent\textbf{Lời giải.} Cố định đỉnh có nhãn nhỏ nhất, rồi cập nhật các nhãn kề.
\par\smallskip
\GraphPrintTraceTable{sp1}
\par
Truy ngược qua các đỉnh trước, ta được đường đi \GraphPrint{sp1.path},
dài \GraphPrint{sp1.distance}~km.

\section*{Phần II — Trắc nghiệm Đúng/Sai}
\GraphBuildTrueFalse{G}[result=sp1, seed=7, into=tf1]
\GraphPrintTrueFalseItems{tf1}[mode=student, layout=2col]

\section*{Đáp án Giáo viên}
\GraphPrintTrueFalseItems{tf1}[mode=solution, show-levels=true]
Trả lời ngắn (Phần III): \fbox{\textbf{\GraphFormatShortAnswer{sp1.distance}}}.
\end{document}
```

**Bảng đối chiếu vết Dijkstra (đáp số $13\text{ km}$, đường đi $A \to C \to B \to D \to E \to F$):**

| Bước | Đỉnh cố định | A | B | C | D | E | F |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0 | — | 0 | $\infty$ | $\infty$ | $\infty$ | $\infty$ | $\infty$ |
| 1 | A | **0** | 4/A | 2/A | $\infty$ | $\infty$ | $\infty$ |
| 2 | C | 0 | 3/C | **2/A** | 10/C | 12/C | $\infty$ |
| 3 | B | 0 | **3/C** | 2/A | 8/B | 12/C | $\infty$ |
| 4 | D | 0 | 3/C | 2/A | **8/B** | 10/D | 14/D |
| 5 | E | 0 | 3/C | 2/A | 8/B | **10/D** | 13/E |
| 6 | F | 0 | 3/C | 2/A | 8/B | 10/D | **13/E** |

---

<a id="mwe-2"></a>
### 3.2. Kịch bản 2 — Từ Đường đi Euler (Fleury) đến Người đưa thư Trung Hoa

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastgraph}
\begin{document}
\GraphNew{Mail}[
  vertices={A/(0,0), B/(3,0), C/(3,3), D/(0,3)},
  edges={A--B/1, B--C/1, C--D/1, D--A/1, A--C/1}
]
\GraphTikzSet[theme=exam-bw]
\section*{Đường đi Euler (Fleury)}
\GraphPrintDegreeTable{Mail}
\GraphEuler{Mail}[start=A, algorithm=fleury, trace=true, into=open]
\GraphExplainEuler{open}
\par\GraphPrintTraceTable{open}
\par\GraphTikzDraw{Mail}[highlight=open, number-euler-edges=true]

\section*{Hành trình Người đưa thư quay về A}
\GraphEuler{Mail}[start=A, chinese-postman=true, trace=true, into=post]
\GraphExplainEuler{post}
\par\GraphTikzDraw{Mail}[highlight=post, number-euler-edges=true, show-weights=true]
\end{document}
```

**Bảng đối chiếu:** Bậc $(A, B, C, D) = (3, 2, 3, 2)$ $\cdot$ Phân loại gốc: `euler-path` (2 đỉnh lẻ $A, C$) $\cdot$ Cạnh nhân đôi: `e5` ($A\text{--}C$, chi phí $1$) $\cdot$ Tổng chi phí kín: $5 + 1 = 6$ $\cdot$ Một chu trình tối ưu: $A \to B \to C \to D \to A \to C \to A$.

---

<a id="mwe-3"></a>
### 3.3. Kịch bản 3 — Kruskal (DSU) & Prim trên lưới tọa độ với Style cá nhân

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastgraph}
\begin{document}
\GraphNew{Grid}[
  vertices={A/(0,2), B/(2,2), C/(4,2), D/(0,0), E/(2,0), F/(4,0)},
  edges={A--B/4, B--C/3, D--E/2, E--F/4, A--D/1, B--E/5, C--F/6}
]
\GraphMST{Grid}[algorithm=kruskal, trace=true, into=kr]
\GraphMST{Grid}[algorithm=prim, start=A, trace=true, into=pr]
\GraphTikzDefineStyle{handout}[preset=exam-bw, highlight-style={line width=1.2pt}]

\begin{tikzpicture}
  \GraphTikzDraw{Grid}[theme=handout, highlight=kr, show-weights=true]
\end{tikzpicture}

\section*{Kruskal và các tập rời nhau DSU}
\GraphPrintTraceTable{kr}[page-breaks=true]
\par Tổng chi phí: \GraphPrint{kr.weight}.
\section*{Prim xuất phát từ A}
\GraphPrintTraceTable{pr}[page-breaks=true]
\end{document}
```

**Bảng đối chiếu:** Kruskal kết nạp `e5, e3, e2, e1, e4` (loại `e6, e7` do chu trình) $\cdot$ Prim kết nạp `e5, e3, e1, e2, e4` $\cdot$ Tổng trọng số hai cây khung đều bằng $1 + 2 + 3 + 4 + 4 = 14$.

---

<a id="mwe-4"></a>
### 3.4. Kịch bản 4 — Cây Prüfer, Ma trận Laplacian Kirchhoff, Hall–Kőnig & Tournament

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastgraph}
\begin{document}
% 1. Giải mã Prüfer -> Cây 6 đỉnh & phân tích bánh xe W5 bằng Kirchhoff + A^3
\GraphFromPrufer{CayT}[code={2,2,4,1}]
\GraphTikzDrawTree{CayT}[root=2, theme=sgk-vietnam]

\GraphNew{W5}[preset=wheel:5, layout=circle]
\GraphAnalyze{W5}[fields={planar, kirchhoff}]
\GraphAlgebra{W5}[power=3, laplacian=true, into=algW5]
Số cây khung Kirchhoff: $\tau(W_5) = \GraphPrint{W5.spanning_trees}$;
Số tam giác $T(W_5) = \GraphVal{algW5.triangles}$.
\[
  L(W_5) = \GraphPrintMatrix{algW5}[type=laplacian, delimiters=paren]
\]

% 2. Kiểm định Điều kiện Hall & Giải đấu 5 đội (Tournament)
\GraphNew{Bip}[
  vertices={X1,X2,X3,X4,Y1,Y2,Y3,Y4}, layout=bipartite,
  edges={X1--Y1, X2--Y1, X2--Y2, X3--Y1, X3--Y2, X4--Y2, X4--Y3, X4--Y4}
]
\GraphMatching{Bip}[verify-hall=true, into=mtH]
\GraphPrintProofBox{mtH}[style=olympiad]

\GraphNew{Giai5}[
  directed=true, layout=circle, vertices={A,B,C,D,E},
  edges={A->B, A->C, B->C, B->D, C->D, C->E, D->E, D->A, E->A, E->B}
]
\GraphTournament{Giai5}[into=trn5]
Bộ ba nghịch lý: $\GraphVal{trn5.cyclic_triples} / \GraphVal{trn5.max_cyclic_triples}$;
Đường Rédei: \GraphPrint{trn5.redei_path}; Tập King: \GraphPrint{trn5.kings}.
\end{document}
```

**Bảng đối chiếu:** $\tau(W_5) = 45$ (vì $W_5$ có 5 đỉnh: vòng $C_4$ + tâm) $\cdot$ $T(W_5) = 4$ tam giác $\cdot$ `Bip`: vi phạm Hall với tập chứng nhân $S^* = \{X_1, X_2, X_3\}$ có $|N(S^*)| = |\{Y_1, Y_2\}| = 2 < 3$, $\nu = \tau = 3$ $\cdot$ `Giai5`: giải đấu chính quy $n=5$, số bộ ba nghịch lý đạt cực đại $\frac{5(5^2-1)}{24} = 5$, cả 5 đỉnh đều là King.

---

<a id="mwe-5"></a>
### 3.5. Kịch bản 5 — Bao lồi Thước kẹp xoay, Công thức Pick–Ehrhart & Lát gạch Domino

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastgraph}
\begin{document}
% 1. Bao lồi + Thước kẹp xoay (Rotating Calipers) + Hình tròn phủ Jung
\GraphConvexHull{HullS}[
  points={A/(0,0), B/(5,1), C/(4,4), D/(2,3), E/(0,3), F/(2,1)},
  calipers=true, jung=true
]
\GraphTikzDrawHull{HullS}[theme=modern-color, show-calipers=true, show-jung=true]

% 2. Đa giác nguyên Pick & Đa thức Ehrhart
\GraphLatticePolygon{Poly}[vertices={(0,0), (5,1), (3,4), (1,3)}, ehrhart=true]
\GraphTikzDrawGrid{Poly}[show-pick-points=true, theme=exam-bw]
Pick: $S = \GraphVal{Poly.interior} + \frac{\GraphVal{Poly.boundary}}{2} - 1 = \GraphPrint{Poly.area}$;
Ehrhart: $L_P(t) = \GraphPrint{Poly.ehrhart}$.

% 3. Bàn cờ 8x8 khuyết 2 góc đối diện (Bất biến Tô màu Caro)
\GraphGridTile{Board8}[rows=8, cols=8, holes={(1,1),(8,8)}, tile=1x2]
\GraphTikzDrawGrid{Board8}[coloring=chessboard, cell-size=5mm]
\GraphPrintProofBox{Board8}[style=olympiad]
\end{document}
```

**Bảng đối chiếu:** `HullS` có đỉnh bao lồi $(A, B, C, E)$, đường kính $D = \sqrt{32} \approx 5{,}66$ đạt tại cặp Antipodal $(A, C)$ $\cdot$ `Poly` có $B = 4$ (vì $\gcd(5,1) = \gcd(2,3) = \gcd(2,1) = \gcd(1,3) = 1$), diện tích Shoelace $S = 11$, suy ra $I = 10$ và $L_P(t) = 11t^2 + 2t + 1$ $\cdot$ `Board8` còn 30 ô đen và 32 ô trắng $\implies$ `tileable = false`.

---

<a id="phan-4"></a>
## Phần 4. Đặc tả Kiến trúc & Triển khai Lõi (Dành cho Maintainer)

<a id="muc-4-1"></a>
### 4.1. Kiến trúc 7 lớp (7-Layer DAG) & Động cơ Số học Hữu tỉ Chính xác

Phụ thuộc luôn đi một chiều từ trên xuống; lõi `src/` (tầng L0–L5) tuyệt đối không chứa mã tiếng Việt hay khóa PGF/TikZ.

| Tầng | Trách nhiệm cốt lõi | Phụ thuộc |
| :--- | :--- | :--- |
| **L0 · Kernel** | Số nguyên lớn (nhiều khối chữ số), phân số hữu tỉ chính xác `Rat`, thẻ `inf`/`-inf`/`na`, Binary Min-Heap, DSU, vòng đa thức $\mathbb{Z}[\omega]/(\Phi_k(\omega))$ | TeX, `expl3` |
| **L1 · Parser** | Dual-entry `l3keys` dispatcher, phân tích cạnh/ma trận/tọa độ/preset và kiểm tra ngữ nghĩa | L0 |
| **L2 · Object Store** | Sổ đăng ký ID toàn cục (`prop` $\to$ handle), lưu trữ bất biến và lịch nhóm bộ đệm lazy | L0 |
| **L3 · Data Services** | Danh sách kề, ma trận $A/D/M/L$, phân tích cấu trúc, bộ dàn trang Auto-Layout và bộ ghi sự kiện Trace | L0, L2 |
| **L4 · Solver Engines** | 11 bộ giải độc lập (CĐ 11.3, Olympic, Hình học Tổ hợp & Mạng lưới $\mathbb{Z}^2$) + kiểm chứng chứng cứ | L0, L2, L3 |
| **L5 · Data Contract** | Kiểm tra kiểu, truy vấn Dot-Notation (`schema_version=2`), xuất bản ghi thuần túy cho tầng hiển thị | L2, L3, L4 |
| **L6 · Frontend & Drivers** | 43 lệnh LaTeX2e `\Graph...`, bảng vết, lời giải tiếng Việt, khảo thí THPT 2025+, TikZ & Beamer overlay | L1, L5 |

* **Cam kết toàn vẹn giao dịch:** Mọi đối tượng được dựng và xác thực hoàn chỉnh trong vùng làm việc nháp (scratch handle) trước khi công bố vào sổ đăng ký. Kết quả gắn đồ thị lưu cả `graph_id` lẫn khóa nội bộ bất biến của đồ thị nguồn để đối chiếu an toàn khi vẽ hoặc tạo đề.
* **Số học chính xác không tràn:** Mọi phân số `p/q` rút gọn bằng GCD; thập phân hữu hạn đổi thành phân số mẫu $10^k$; so sánh bằng tích chéo nguyên chính xác. Khử Gauss tính $\det(L_{nn})$ (Kirchhoff), diện tích Shoelace (Pick) và kiểm định tổng căn đơn vị (Klarner) đều chạy trên số nguyên/hữu tỉ chính xác 100% — chỉ chuyển sang số thực `l3fp` tại bước hình học hiển thị TikZ.

---

<a id="muc-4-2"></a>
### 4.2. Cấu trúc Dữ liệu Nội bộ, Độ phức tạp Thuật toán & Schema Bảng vết

* **Biểu diễn & Bất biến:**
  - *Sổ đăng ký:* `prop` ánh xạ ID $\to$ handle; lookup mở rộng `\GraphVal` chỉ đọc trực tiếp trường đã công bố.
  - *Danh sách kề & ID cạnh:* Mỗi cạnh (kể cả khuyên và cạnh song song) có ID nguyên ổn định; đồ thị có hướng lưu song song danh sách cung ra và cung vào.
  - *Heap & DSU:* Min-Heap khóa `(d, vertex_index)` (Dijkstra) hoặc `(w, edge_index)` (Prim) bỏ mục cũ khi lấy ra. DSU dùng nén đường + gộp theo kích thước (hòa chọn đại diện có chỉ số đỉnh nhỏ hơn).
  - *Độ phức tạp thuật toán chuẩn:* BFS/DFS, liên thông, 2-tô màu Kőnig, cầu/khớp Tarjan, Hierholzer chạy $O(n + m)$; Fleury $O(m(n+m))$; Floyd–Warshall $O(n^3)$; Graham Scan $O(n \log n)$ + Rotating Calipers $O(m)$; Người đưa thư dùng quy hoạch động bitmask $O(2^k k^2)$ trên $k$ đỉnh lẻ ($k \le$ `odd-limit`); Kirchhoff khử Gauss trên $\mathbb{Q}$ chạy $O(n^3)$; Hamilton/Exact Coloring/Clique dùng quay lui có giới hạn `search-limit`.
  - *Tách hình học TikZ:* Đa cạnh song song và cung ngược chiều nhận độ lệch cong đối xứng tính theo hướng hình học chuẩn giữa hai đầu mút; khuyên tách góc ra phía ít giao cắt; nhãn đánh số bước Euler `(1), (2), ...` tự phân dải khi cạnh bị lặp.

#### Schema Chuẩn hóa của Bảng vết (`result.trace.<i>.<field>`)

Mọi dòng vết chụp trạng thái **sau** thao tác (trừ trường có hậu tố `_before`). Trường không áp dụng cho sự kiện trả về `na`.

| Bộ giải | Các mã `event` hợp lệ | Trường dữ liệu riêng của từng sự kiện |
| :--- | :--- | :--- |
| **BFS / DFS** | `root`, `discover`, `skip`, `finish` | `vertex`, `edge`, `frontier`, `visited` |
| **Hierholzer** | `push`, `pop`, `finalize` | `vertex`, `edge`, `copy`, `stack`, `walk` |
| **Fleury** | `test-edge`, `take-edge` | `vertex`, `edge`, `is_bridge`, `remaining_count`, `decision` (`skip-bridge`/`take-nonbridge`/`forced`) |
| **Người đưa thư** | `match` + sự kiện Hierholzer | `pair`, `cost`, `duplicated_edges` (tại `match`); `copy` (tại bước đi) |
| **Dijkstra** | `init`, `settle` | `fixed`, `distance.<v>`, `prev.<v>` |
| **Floyd–Warshall** | `init`, `pivot`, `mark-negative-cycle` | `pivot`, `matrix` |
| **Kruskal** | `accept`, `reject-cycle`, `reject-loop` | `edge`, `weight`, `sets_before`, `sets`, `total` |
| **Prim** | `root`, `accept`, `reject-internal` | `edge`, `vertex`, `weight`, `selected`, `total` |
| **Hamilton / TSP** | `try`, `backtrack`, `solution` | `vertex`, `edge`, `path`, `weight` |
| **Coloring / Kempe** | `select`, `assign`, `backtrack`, `kempe-swap` | `vertex`, `color`, `assignments`, `chain_colors`, `chain_vertices` |
| **Matching / Flow** | `augment-path`, `hall-witness`, `min-cut` | `path`, `delta`, `matching_size`, `flow_total`, `witness_set` |
| **Prüfer / Calipers** | `attach-leaf`, `hull-push`, `hull-pop`, `caliper-pair` | `leaf`, `neighbor`, `vertex`, `pair`, `dist_sq` |

---

<a id="muc-4-3"></a>
### 4.3. Bảng Ánh xạ Đầy đủ 43 Lệnh Người dùng $\leftrightarrow$ Hàm Lõi `expl3`

Chữ ký `:nn` nhận `<target>` đã tách và `<keys>` đã chuẩn hóa ở L1; lệnh cấu hình toàn cục nhận `:n`; `\GraphVal` đi theo luồng mở rộng thuần túy.

| Nhóm | Lệnh Công khai (`LaTeX2e`) | Entry Point Lõi (`expl3`) | Module Nguồn |
| :--- | :--- | :--- | :--- |
| **1. Khởi tạo** | `\GraphNew` | `\fastgraph_graph_new:nn` | `fastgraph-core.sty` |
| | `\GraphFromPoints` | `\fastgraph_geo_from_points:nn` | `fastgraph-geo.sty` |
| | `\GraphFromPrufer` | `\fastgraph_tree_from_prufer:nn` | `fastgraph-tree.sty` |
| | `\GraphTransform` | `\fastgraph_graph_transform:nn` | `fastgraph-core.sty` |
| **2. Cấu trúc** | `\GraphAnalyze` | `\fastgraph_graph_analyze:nn` | `fastgraph-analyze.sty` |
| | `\GraphAlgebra` | `\fastgraph_algebra_run:nn` | `fastgraph-algebra.sty` |
| **3. CĐ 11.3** | `\GraphTraverse` | `\fastgraph_traverse_run:nn` | `fastgraph-algo-basic.sty` |
| | `\GraphEuler` | `\fastgraph_euler_run:nn` | `fastgraph-algo-euler.sty` |
| | `\GraphHamilton` | `\fastgraph_hamilton_run:nn` | `fastgraph-algo-hamilton.sty` |
| | `\GraphDijkstra` | `\fastgraph_dijkstra_run:nn` | `fastgraph-algo-path.sty` |
| | `\GraphFloydWarshall` | `\fastgraph_floyd_warshall_run:nn` | `fastgraph-algo-path.sty` |
| | `\GraphMST` | `\fastgraph_mst_run:nn` | `fastgraph-algo-mst.sty` |
| **4. Olympic** | `\GraphMatching` | `\fastgraph_matching_run:nn` | `fastgraph-algo-matching.sty` |
| | `\GraphFlow` | `\fastgraph_flow_run:nn` | `fastgraph-algo-flow.sty` |
| | `\GraphColoring` | `\fastgraph_coloring_run:nn` | `fastgraph-algo-coloring.sty` |
| | `\GraphExtremal` | `\fastgraph_extremal_run:nn` | `fastgraph-algo-extremal.sty` |
| | `\GraphTournament` | `\fastgraph_tournament_run:nn` | `fastgraph-algo-tournament.sty` |
| **5. Hình học** | `\GraphConvexHull` | `\fastgraph_geo_hull_run:nn` | `fastgraph-geo.sty` |
| **& Lưới $\mathbb{Z}^2$** | `\GraphLatticePolygon` | `\fastgraph_lattice_polygon_run:nn` | `fastgraph-lattice.sty` |
| | `\GraphGridTile` | `\fastgraph_grid_tile_run:nn` | `fastgraph-grid.sty` |
| | `\GraphFarey` | `\fastgraph_lattice_farey_run:nn` | `fastgraph-lattice.sty` |
| **6. Truy xuất** | `\GraphVal` | `\fastgraph_query_value:n` | `fastgraph-access.sty` |
| | `\GraphPrint` | `\fastgraph_query_print:nn` | `fastgraph-access.sty` |
| | `\GraphGet` | `\fastgraph_query_get:nn` | `fastgraph-access.sty` |
| **7. Sư phạm** | `\GraphPrintDegreeTable` | `\fastgraph_table_degrees:nn` | `fastgraph-table-driver.sty` |
| **& Khảo thí** | `\GraphPrintMatrix` | `\fastgraph_table_matrix:nn` | `fastgraph-table-driver.sty` |
| | `\GraphPrintTraceTable` | `\fastgraph_table_trace:nn` | `fastgraph-table-driver.sty` |
| | `\GraphExplainEuler` | `\fastgraph_explain_euler:nn` | `fastgraph-table-driver.sty` |
| | `\GraphPrintProofBox` | `\fastgraph_proof_box:nn` | `fastgraph-table-driver.sty` |
| | `\GraphBuildTrueFalse` | `\fastgraph_exam_build_true_false:nn` | `fastgraph-exam.sty` |
| | `\GraphPrintTrueFalseItems` | `\fastgraph_exam_print_true_false:nn` | `fastgraph-exam.sty` |
| | `\GraphFormatShortAnswer` | `\fastgraph_exam_format_short_answer:nn` | `fastgraph-exam.sty` |
| **8. Đồ họa** | `\GraphTikzSet` | `\fastgraph_tikz_set:n` | `fastgraph-tikz-driver.sty` |
| **TikZ** | `\GraphTikzDefineStyle` | `\fastgraph_tikz_style_define:nn` | `fastgraph-tikz-driver.sty` |
| | `\GraphTikzDraw` | `\fastgraph_tikz_draw:nn` | `fastgraph-tikz-driver.sty` |
| | `\GraphTikzEdges` | `\fastgraph_tikz_edges:nn` | `fastgraph-tikz-driver.sty` |
| | `\GraphTikzVertices` | `\fastgraph_tikz_vertices:nn` | `fastgraph-tikz-driver.sty` |
| | `\GraphTikzHighlightPath` | `\fastgraph_tikz_highlight:nn` | `fastgraph-tikz-driver.sty` |
| | `\GraphTikzDrawStep` | `\fastgraph_tikz_draw_step:nn` | `fastgraph-tikz-driver.sty` |
| | `\GraphTikzDrawTree` | `\fastgraph_tikz_draw_tree:nn` | `fastgraph-tikz-driver.sty` |
| | `\GraphTikzDrawHull` | `\fastgraph_tikz_draw_hull:nn` | `fastgraph-tikz-driver.sty` |
| | `\GraphTikzDrawGrid` | `\fastgraph_tikz_draw_grid:nn` | `fastgraph-tikz-driver.sty` |
| | `\GraphTikzExportCoords` | `\fastgraph_tikz_export_coords:nn` | `fastgraph-tikz-driver.sty` |

---

<a id="muc-4-4"></a>
### 4.4. Lộ trình Triển khai 5 Pha, Tiêu chí Nghiệm thu & Chuyển đổi từ v1.0

| Pha | Hạng mục triển khai | Điều kiện nghiệm thu bắt buộc (Definition of Done) |
| :--- | :--- | :--- |
| **Pha 1 · Lõi & Cấu trúc** | Kernel `Rat`/BigInt/DSU/Heap, Parser Dual-Entry, Registry, `\GraphNew` (11 preset), `\GraphTransform`, `\GraphAnalyze` (gồm Havel–Hakimi & Kirchhoff), `\GraphAlgebra`, Bộ ba truy xuất. | Hai dạng gọi cho kết quả y hệt; kiểm đồ thị rỗng, cô lập, đa cạnh, khuyên, trọng số 0; lỗi không chiếm ID; kiểm `\edef` với `\GraphVal`; xác minh $\tau(K_n) = n^{n-2}$, $\tau(K_{m,n}) = m^{n-1}n^{m-1}$, mã hóa/giải mã Prüfer 2 chiều. |
| **Pha 2 · Giải thuật CĐ 11.3** | 6 lệnh Nhóm 3 (`Traverse`, `Euler` + Người đưa thư, `Hamilton`, `Dijkstra`, `Floyd–Warshall`, `MST`) cùng đầy đủ schema vết. | Dijkstra khớp Floyd–Warshall trên trọng số $\ge 0$; chu trình âm gắn `-inf` đúng cặp; Fleury xét cầu động; Người đưa thư khớp vét cạn ghép cặp ở mẫu nhỏ; Kruskal & Prim cùng tổng trọng số. |
| **Pha 3 · Giải thuật Olympic** | 5 lệnh Nhóm 4 (`Matching` Hall–Kőnig, `Flow` Menger, `Coloring` Kempe/Ramsey, `Extremal` Turán/Max-Cut, `Tournament` Landau/Rédei). | Xác minh $\nu = \tau$ và tập chứng nhân $S^*$; kiểm Menger đỉnh/cạnh; kiểm $K_5$ không tam giác đơn sắc ($R(3,3)=6$), $T(8,3)$, giải đấu chính quy $n=5,7$. |
| **Pha 4 · Hình học & Lưới** | 4 lệnh Nhóm 5 (`FromPoints`, `ConvexHull` Calipers/Jung, `LatticePolygon` Pick/Ehrhart, `GridTile` Domino/Klarner, `Farey`). | Đối chiếu Rotating Calipers với vét cạn $O(n^2)$; kiểm Công thức Pick & Ehrhart–Macdonald; kiểm bàn cờ $8\times 8$ khuyết góc, Định lý Klarner vòng đa thức nguyên và diện tích tam giác Farey $= 1/2$. |
| **Pha 5 · Sư phạm, Đề thi & TikZ** | 8 lệnh Nhóm 7 + 11 lệnh Nhóm 8, 5 Preset Theme, Beamer overlay, kiểm thử hồi quy đa engine (`LuaLaTeX`, `XeLaTeX`, `pdfLaTeX`). | Biên dịch 0 lỗi 100% 5 Kịch bản Phần 3; chế độ `student` không lộ đáp án; trả lời ngắn $\le 4$ ô không cắt sai; khuyên/đa cạnh/lặp bước Euler không đè nét; Beamer giữ ổn định hộp bao. |

**Ghi chú chuyển đổi từ bản nháp v1.0:** Đưa danh sách cạnh vào khóa `edges={...}`; hợp nhất 1 ID đồ thị cho cả phân tích, giải thuật và vẽ hình; chuyển ID kết quả sang khóa `into=...`; thay toàn bộ họ getter riêng lẻ bằng đường dẫn Dot-Notation (`\GraphVal`, `\GraphPrint`, `\GraphGet`); hợp nhất các bảng vết cũ vào `\GraphPrintTraceTable`; chuyển cấu hình đồ họa sang hệ thống Theme 3 tầng qua `\GraphTikzSet` và `\GraphTikzDefineStyle`.