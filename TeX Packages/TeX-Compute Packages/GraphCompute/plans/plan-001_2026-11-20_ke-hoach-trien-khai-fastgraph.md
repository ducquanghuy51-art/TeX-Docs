# KẾ HOẠCH THỰC THI KỸ THUẬT TOÀN DIỆN (MASTER IMPLEMENTATION PLAN): GÓI `fastgraph` (v2.0)

> **Thông tin Hồ sơ Kỹ thuật (Document Metadata)**
> - **Mã kế hoạch:** `plan-001_2026-11-20_ke-hoach-trien-khai-fastgraph`
> - **Tệp đặc tả thiết kế nguồn (SSOT):** [design-001_2026-11-19_api-fastgraph-graphcompute.md](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/GraphCompute/design/design-001_2026-11-19_api-fastgraph-graphcompute.md) (`schema_version = 2`, phiên bản `v2.0`)
> - **Tên gói mục tiêu:** `fastgraph` (hệ thống `GraphCompute`)
> - **Chế độ triển khai:** Xây dựng mới từ đầu (`Greenfield`)
> - **Kiến trúc chuẩn hệ sinh thái:** 7-Layer Strict DAG (`L0` Kernel $\to$ `L1` Parser $\to$ `L2` Store $\to$ `L3` Services $\to$ `L4` Solvers $\to$ `L5` Data Contract $\to$ `L6` Frontend & Drivers), tương thích 100% với quy ước `expl3`, `l3build` và bộ linter của `FuncCompute` (`fastcalc`), `GeoCompute` (`fastgeo`), `StatCompute` (`fastStats`).
> - **Độ phủ SSOT:** `100%` (43/43 lệnh công khai, 11/11 họ đồ thị mẫu `preset`, 5/5 chủ đề đồ họa TikZ `theme`, 17/17 lược đồ đối tượng `kind`, 12/12 lược đồ bảng vết `trace`, 5/5 kịch bản MWE thực chiến).

---

## Phần 1: Kiến trúc Tổng thể, Phân rã Module & Ma trận Bao phủ 100%

### 1.1. Bản đồ Cấu trúc Tệp Mục tiêu (Target Repository Tree)

Kho mã `GraphCompute` hiện tại ở trạng thái **Greenfield** (chỉ chứa duy nhất tệp thiết kế `design/design-001_2026-11-19_api-fastgraph-graphcompute.md`). Để đảm bảo tính mô-đun hóa cao nhất, tuân thủ quy chuẩn đóng gói `l3build` (tương tự `FuncCompute`) và tách biệt tuyệt đối giữa Lõi tính toán (`src/`) với Tầng trình bày (`drivers/`), toàn bộ hệ thống `fastgraph` được phân rã thành cây thư mục và tệp dưới đây:

```text
GraphCompute/
├── build.lua                              # Cấu hình l3build đa engine (pdftex, xetex, luatex) + hook chạy linter
├── README.md                              # Tổng quan gói, hướng dẫn cài đặt & biên dịch nhanh
├── src/                                   # LÕI TÍNH TOÁN & GIAO TIẾP (Cấm tuyệt đối mã TikZ, màu sắc, văn bản cứng)
│   ├── fastgraph-kernel.sty               # [L0] Số học BigInt, BigRat, inf/-inf/na, Min-Heap, DSU, Vòng Z[ω]/(Φ_k(ω)), PRNG
│   ├── fastgraph-parser.sty               # [L1] Dual-entry l3keys dispatcher, bộ phân tích cạnh/ma trận/điểm/preset
│   ├── fastgraph-store.sty                # [L2] Sổ đăng ký ID toàn cục, scratch transaction, quản lý Lazy Cache & Scope
│   ├── fastgraph-services.sty             # [L3] Danh sách kề, ma trận A/D/M/L, Auto-Layout tọa độ, bộ ghi vết Trace Logger
│   ├── fastgraph-core.sty                 # [L3] Khởi tạo \GraphNew (11 preset) & biến đổi cấu trúc \GraphTransform (8 op)
│   ├── fastgraph-tree.sty                 # [L3] Mã hóa & giải mã song ánh Prüfer–Cayley (\GraphFromPrufer) + bố cục cây
│   ├── fastgraph-analyze.sty              # [L4] Phân tích cấu trúc 9 nhóm lazy, Havel–Hakimi, Tarjan, phẳng & Kirchhoff
│   ├── fastgraph-algebra.sty              # [L4] Lũy thừa A^k, đếm tam giác Tr(A^3)/6, góc K_{1,2}, Tình bạn & Phổ trị riêng
│   ├── fastgraph-algo-basic.sty           # [L4] Duyệt đồ thị BFS (Queue) & DFS (Stack) (\GraphTraverse)
│   ├── fastgraph-algo-euler.sty           # [L4] Phân loại Euler, Hierholzer, Fleury cầu động & Người đưa thư Trung Hoa (\GraphEuler)
│   ├── fastgraph-algo-hamilton.sty        # [L4] Kiểm định Dirac/Ore, nhánh cận Hamilton, TSP & Longest Path (\GraphHamilton)
│   ├── fastgraph-algo-path.sty            # [L4] Đường đi ngắn nhất Dijkstra (\GraphDijkstra) & Floyd–Warshall (\GraphFloydWarshall)
│   ├── fastgraph-algo-mst.sty             # [L4] Cây/rừng khung nhỏ nhất/lớn nhất Kruskal (DSU) & Prim (Min-Heap) (\GraphMST)
│   ├── fastgraph-algo-matching.sty        # [L4] Cặp ghép lưỡng phân cực đại, phủ đỉnh Kőnig & tập chứng nhân Hall (\GraphMatching)
│   ├── fastgraph-algo-flow.sty            # [L4] Luồng cực đại Edmonds–Karp, lát cắt cực tiểu & Menger đỉnh/cạnh (\GraphFlow)
│   ├── fastgraph-algo-coloring.sty        # [L4] Tô màu đỉnh Greedy/DSATUR/Exact, 5-màu phẳng Kempe & Ramsey (\GraphColoring)
│   ├── fastgraph-algo-extremal.sty        # [L4] Clique ω(G), độc lập α(G), cận Mantel/Turán/Zarankiewicz & Max-Cut (\GraphExtremal)
│   ├── fastgraph-algo-tournament.sty      # [L4] Kiểm định Landau, đường Rédei, chu trình Camion, 2-Kings & bộ ba nghịch lý (\GraphTournament)
│   ├── fastgraph-geo.sty                  # [L4] Đồ thị hình học (\GraphFromPoints) & Bao lồi/Thước kẹp xoay/Jung/Lune/Reuleaux (\GraphConvexHull)
│   ├── fastgraph-lattice.sty              # [L4] Đa giác nguyên Pick–Ehrhart–Minkowski (\GraphLatticePolygon) & Farey/Stern–Brocot/Frobenius (\GraphFarey)
│   ├── fastgraph-grid.sty                 # [L4] Lát gạch Domino/1xk/L-tromino, bất biến Caro & căn đơn vị phức Klarner (\GraphGridTile)
│   ├── fastgraph-access.sty               # [L5] Hợp đồng dữ liệu schema_version=2 & bộ ba truy xuất Dot-Notation (\GraphVal, \GraphPrint, \GraphGet)
│   └── fastgraph.sty                      # [L6] Gói nạp chính (Loader): nạp L0–L5 và tự động tích hợp các driver L6
├── drivers/                               # TẦNG TRÌNH BÀY SƯ PHẠM, KHẢO THÍ & ĐỒ HỌA TIKZ (Chỉ gọi Public API L5)
│   ├── fastgraph-table-driver.sty         # [L6] Bảng bậc, ma trận LaTeX, bảng vết đa thuật toán, lời giải Euler & khung chứng minh
│   ├── fastgraph-exam.sty                 # [L6] Động cơ sinh câu hỏi Đúng/Sai 4 mức (NB/TH/VD/VDC) & chuẩn hóa Trả lời ngắn <= 4 ô
│   ├── fastgraph-tikz-themes.code.tex     # [L6] Định nghĩa kiến trúc Theme 3 tầng & 5 preset dựng sẵn (sgk-vietnam, exam-bw, ...)
│   └── fastgraph-tikz-driver.sty          # [L6] 11 lệnh vẽ đồ họa TikZ độc lập, Smart Context, tự tách đa cạnh/khuyên & Beamer overlay
├── scripts/                               # CÔNG CỤ KIỂM TOÁN TĨNH & QUẢN TRỊ KIẾN TRÚC
│   ├── layers.lua                         # Định nghĩa ánh xạ tệp -> tầng (L0..L6) và danh sách kiểm thử theo tầng
│   ├── lint-src.lua                       # Linter kiểm tra Zero-Leakage (cấm TikZ/màu/đơn vị đo trong src/, kiểm tra DAG)
│   ├── lint-drivers.lua                   # Linter kiểm tra Driver Isolation (cấm drivers/ chạm vào biến/hàm private \__fastgraph_*)
│   └── gate.lua                           # Công cụ đóng dấu hoàn thành kiểm thử từng tầng vào gate/L<k>.ok
├── gate/                                  # Chốt kiểm soát chất lượng từng tầng (L0.ok -> L6.ok)
├── support/
│   └── fastgraph-test.sty                 # Macro hỗ trợ assertion trong kiểm thử l3build (\FGTestAssertEq, \FGTestAssertMsg, ...)
├── testfiles/                             # Bộ 25+ tệp kiểm thử tự động (.lvt / .tlg) chạy trên pdftex, xetex, luatex
├── qa/                                    # Kịch bản kiểm toán độc lập & đối chiếu oracle toán học
├── api/                                   # Tài liệu tham chiếu API dành cho người dùng & nhà phát triển
├── manuals/                               # Sách hướng dẫn sử dụng chi tiết kèm hình vẽ
├── examples/                              # Các tệp .tex kịch bản mẫu (bao gồm 5 kịch bản thực chiến từ SSOT)
└── plans/                                 # Lưu trữ kế hoạch thực thi kỹ thuật
    └── plan-001_2026-11-20_ke-hoach-trien-khai-fastgraph.md
```

**Bảng Phân định Trách nhiệm Đơn nhất (Single Responsibility Principle) của 27 Tệp Mã nguồn:**

| STT | Tệp mã nguồn | Tầng | Trách nhiệm đơn nhất (Single Responsibility) |
|---:|---|:---:|---|
| 1 | `src/fastgraph-kernel.sty` | `L0` | Cung cấp số học `BigInt`, phân số tối giản `BigRat`, hằng số `inf`/`-inf`/`na`, cấu trúc dữ liệu `Min-Heap`, `DSU`, đại số đa thức chia đường tròn $\mathbb{Z}[\omega]/(\Phi_k(\omega))$ và bộ sinh số giả ngẫu nhiên tất định (LCG PRNG). |
| 2 | `src/fastgraph-parser.sty` | `L1` | Điều phối cú pháp Dual-Entry (`\Cmd{id}[keys]` $\leftrightarrow$ `\Cmd[id=..., keys]`), chuẩn hóa `kebab-case`, phân tích danh sách đỉnh/cạnh/ma trận/điểm/preset và xác thực tiền điều kiện (Fail-Before-Commit). |
| 3 | `src/fastgraph-store.sty` | `L2` | Quản lý sổ đăng ký đối tượng toàn cục, vùng nháp giao dịch (scratch handle), cơ chế đánh dấu trạng thái nhóm thuộc tính tính lười (Lazy Cache flags) và cô lập phạm vi TeX group. |
| 4 | `src/fastgraph-services.sty` | `L3` | Xây dựng cấu trúc danh sách kề 2 chiều, sinh ma trận $A, D, M, L, W$, thực thi 8 chế độ tự dàn trang tọa độ (`auto-layout`) và dịch vụ ghi nhận sự kiện bảng vết (`Trace Logger`). |
| 5 | `src/fastgraph-core.sty` | `L3` | Thực thi lệnh `\GraphNew` (bao gồm bộ sinh 11 họ đồ thị mẫu `preset`) và lệnh biến đổi cấu trúc `\GraphTransform` (8 phép toán đồ thị dẫn xuất). |
| 6 | `src/fastgraph-tree.sty` | `L3` | Thực thi song ánh Prüfer–Cayley: giải mã dãy Prüfer thành cây có nhãn (`\GraphFromPrufer`), mã hóa cây thành dãy Prüfer và tính tọa độ phân tầng cho cây có gốc. |
| 7 | `src/fastgraph-analyze.sty` | `L4` | Bộ điều phối phân tích lười 9 nhóm thuộc tính của đồ thị (`degrees`, `connectivity`, `matrices`, `bipartite`, `tree`, `cuts`, `planar`, `kirchhoff`, `prufer`) và bộ kiểm định dãy bậc Havel–Hakimi (`\GraphAnalyze`). |
| 8 | `src/fastgraph-algebra.sty` | `L4` | Thực thi `\GraphAlgebra`: nhân ma trận $A^k$, tính vết $\mathrm{Tr}(A^2), \mathrm{Tr}(A^3)$, đếm tam giác, đếm góc $K_{1,2}$, kiểm tra điều kiện Định lý Tình bạn và xấp xỉ phổ giá trị riêng $\lambda_1 \ge \dots \ge \lambda_n$. |
| 9 | `src/fastgraph-algo-basic.sty` | `L4` | Thực thi `\GraphTraverse`: thuật toán duyệt theo chiều rộng (BFS) và chiều sâu (DFS) trên 1 thành phần hoặc toàn đồ thị, dựng rừng duyệt và phát hiện chu trình. |
| 10 | `src/fastgraph-algo-euler.sty` | `L4` | Thực thi `\GraphEuler`: phân loại Euler vô hướng/có hướng, thuật toán Hierholzer $O(n+m)$, thuật toán Fleury kiểm tra cầu động và Bài toán Người đưa thư Trung Hoa (DP bitmask ghép cặp đỉnh lẻ). |
| 11 | `src/fastgraph-algo-hamilton.sty` | `L4` | Thực thi `\GraphHamilton`: kiểm tra tiêu chuẩn Dirac/Ore, thuật toán quay lui nhánh cận tìm chu trình/đường đi Hamilton, giải TSP tối ưu trọng số và tìm đường đi sơ cấp dài nhất. |
| 12 | `src/fastgraph-algo-path.sty` | `L4` | Thực thi `\GraphDijkstra` (đường đi ngắn nhất 1 nguồn trọng số $\ge 0$) và `\GraphFloydWarshall` (mọi cặp đỉnh, phát hiện chu trình âm `-inf`, tính đường kính, bán kính và tâm đồ thị). |
| 13 | `src/fastgraph-algo-mst.sty` | `L4` | Thực thi `\GraphMST`: thuật toán Kruskal (sắp xếp cạnh + DSU) và Prim (Min-Heap) tìm cây khung hoặc rừng khung nhỏ nhất (`min`) / lớn nhất (`max`). |
| 14 | `src/fastgraph-algo-matching.sty` | `L4` | Thực thi `\GraphMatching`: tìm cặp ghép cực đại lưỡng phân $\nu(G)$, trích xuất phủ đỉnh cực tiểu Kőnig $\tau(G)$ và tìm tập chứng nhân vi phạm Hall $S^*$ có độ khuyết cực đại. |
| 15 | `src/fastgraph-algo-flow.sty` | `L4` | Thực thi `\GraphFlow`: thuật toán Edmonds–Karp trên $\mathbb{Q}_{\ge 0}$, trích xuất lát cắt cực tiểu $(S, T)$ và giải bài toán Menger tìm các đường đi rời nhau về cạnh hoặc đỉnh. |
| 16 | `src/fastgraph-algo-coloring.sty` | `L4` | Thực thi `\GraphColoring`: tô màu đỉnh (`greedy`, `dsatur`, `exact`), tô 5 màu đồ thị phẳng bằng hoán đổi Chuỗi Kempe và dò clique đơn sắc Ramsey $R(s,t)$ trên đồ thị 2 màu cạnh. |
| 17 | `src/fastgraph-algo-extremal.sty` | `L4` | Thực thi `\GraphExtremal`: tìm clique cực đại $\omega(G)$, tập độc lập cực đại $\alpha(G)$, kiểm tra đồ thị con cấm ($K_3, K_r, C_4$), tính cận Mantel/Turán/Zarankiewicz và giải Max-Cut. |
| 18 | `src/fastgraph-algo-tournament.sty` | `L4` | Thực thi `\GraphTournament`: kiểm định dãy điểm Landau, chèn quy nạp dựng đường đi Rédei, xoay dựng chu trình Camion, tìm tập đỉnh 2-King và đếm bộ ba nghịch lý. |
| 19 | `src/fastgraph-geo.sty` | `L4` | Thực thi `\GraphFromPoints` (5 chế độ nối cạnh hình học 2D) và `\GraphConvexHull` (Graham Scan, Jarvis March, Thước kẹp xoay Rotating Calipers, vòng tròn phủ Jung, miền Lune, đa giác Reuleaux). |
| 20 | `src/fastgraph-lattice.sty` | `L4` | Thực thi `\GraphLatticePolygon` (đếm điểm nguyên $I, B$, Công thức Pick, Đa thức Ehrhart, Định lý Minkowski) và `\GraphFarey` (Dãy Farey $F_n$, Cây Stern–Brocot, Lưới đổi tiền Frobenius–Sylvester). |
| 21 | `src/fastgraph-grid.sty` | `L4` | Thực thi `\GraphGridTile`: phân tích bảng ô vuông khuyết, kiểm tra bất biến Caro 2 màu, bất biến căn bậc $k$ đơn vị Klarner và dựng phương án lát gạch Domino cụ thể. |
| 22 | `src/fastgraph-access.sty` | `L5` | Cung cấp hợp đồng dữ liệu công khai (`schema_version=2`), cơ chế kích hoạt tính lười tự động cho `\GraphPrint` / `\GraphGet`, và bộ đọc mở rộng thuần túy O(1) cho `\GraphVal`. |
| 23 | `src/fastgraph.sty` | `L6` | Điểm nhập gói chính (`\usepackage{fastgraph}`): nạp tuần tự các module `L0`–`L5` và nạp các driver `fastgraph-table-driver`, `fastgraph-exam`, `fastgraph-tikz-driver`. |
| 24 | `drivers/fastgraph-table-driver.sty` | `L6` | Thực thi 5 lệnh trình bày sư phạm: `\GraphPrintDegreeTable`, `\GraphPrintMatrix`, `\GraphPrintTraceTable` (tự động chia dải cột), `\GraphExplainEuler` và `\GraphPrintProofBox`. |
| 25 | `drivers/fastgraph-exam.sty` | `L6` | Thực thi 3 lệnh khảo thí THPT 2025+: `\GraphBuildTrueFalse` (4 mức có kiểm chứng toán học), `\GraphPrintTrueFalseItems` (`student`/`key`/`solution`) và `\GraphFormatShortAnswer` ($\le 4$ ô). |
| 26 | `drivers/fastgraph-tikz-themes.code.tex` | `L6` | Quản lý cấu trúc lưu trữ Theme Engine 3 tầng và bộ thông số TikZ chi tiết cho 5 preset dựng sẵn (`sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`). |
| 27 | `drivers/fastgraph-tikz-driver.sty` | `L6` | Thực thi 11 lệnh đồ họa TikZ (`\GraphTikzSet` đến `\GraphTikzExportCoords`), Smart Context, thuật toán tách đa cạnh/khuyên/nhãn Euler và trình chiếu Beamer giữ cố định hộp bao. |

---

### 1.2. Sơ đồ Phụ thuộc Phân tầng (7-Layer Mermaid DAG)

```mermaid
flowchart TD
    subgraph L6 ["TẦNG L6: FRONTEND & DRIVERS (Giao diện Người dùng, Sư phạm, Khảo thí & Đồ họa TikZ)"]
        FG["src/fastgraph.sty<br/>(Main Package Loader)"]
        DRV_TAB["drivers/fastgraph-table-driver.sty<br/>(Bảng bậc, Ma trận, Bảng vết, Lời giải, ProofBox)"]
        DRV_EXM["drivers/fastgraph-exam.sty<br/>(Đúng/Sai 4 mức NB-TH-VD-VDC & Trả lời ngắn <= 4 ô)"]
        DRV_TKZ["drivers/fastgraph-tikz-driver.sty<br/>+ fastgraph-tikz-themes.code.tex<br/>(11 lệnh vẽ TikZ & Theme Engine 3 Tầng)"]
    end

    subgraph L5 ["TẦNG L5: DATA CONTRACT & DOT-NOTATION ACCESS (Hợp đồng Dữ liệu Công khai)"]
        ACC["src/fastgraph-access.sty<br/>(\GraphVal, \GraphPrint, \GraphGet & Public Backend Getters)"]
    end

    subgraph L4 ["TẦNG L4: SOLVER ENGINES (14 Module Giải thuật Chuyên biệt)"]
        ANL["fastgraph-analyze.sty<br/>(9 nhóm Lazy, Havel-Hakimi, Kirchhoff)"]
        ALG["fastgraph-algebra.sty<br/>(A^k, Tam giác, Góc K12, Tình bạn, Phổ)"]
        BAS["fastgraph-algo-basic.sty<br/>(BFS / DFS)"]
        EUL["fastgraph-algo-euler.sty<br/>(Hierholzer, Fleury, Chinese Postman)"]
        HAM["fastgraph-algo-hamilton.sty<br/>(Dirac/Ore, Hamilton, TSP, Longest Path)"]
        PTH["fastgraph-algo-path.sty<br/>(Dijkstra, Floyd-Warshall)"]
        MST["fastgraph-algo-mst.sty<br/>(Kruskal DSU, Prim Min-Heap)"]
        MTC["fastgraph-algo-matching.sty<br/>(Bipartite Matching, Kőnig, Hall Witness)"]
        FLW["fastgraph-algo-flow.sty<br/>(Edmonds-Karp, Min-Cut, Menger)"]
        COL["fastgraph-algo-coloring.sty<br/>(Greedy/DSATUR/Exact, Kempe, Ramsey)"]
        EXT["fastgraph-algo-extremal.sty<br/>(Clique, Mantel/Turán/Zarankiewicz, Max-Cut)"]
        TRN["fastgraph-algo-tournament.sty<br/>(Landau, Rédei, Camion, Kings, Triples)"]
        GEO["fastgraph-geo.sty<br/>(FromPoints, ConvexHull, Calipers, Jung)"]
        LAT["fastgraph-lattice.sty + fastgraph-grid.sty<br/>(Pick, Ehrhart, Farey, Domino, Klarner)"]
    end

    subgraph L3 ["TẦNG L3: DATA SERVICES & GRAPH CONSTRUCTORS (Dịch vụ Cấu trúc & Khởi tạo)"]
        SRV["src/fastgraph-services.sty<br/>(Danh sách kề, Ma trận A/D/M/L, Auto-Layout, Trace Logger)"]
        COR["src/fastgraph-core.sty<br/>(\GraphNew 11 Presets & \GraphTransform 8 Ops)"]
        TRE["src/fastgraph-tree.sty<br/>(\GraphFromPrufer & Bố cục Cây phân tầng)"]
    end

    subgraph L2 ["TẦNG L2: OBJECT STORE & LAZY CACHE (Quản trị Đối tượng & Bộ đệm)"]
        STR["src/fastgraph-store.sty<br/>(Global Registry, Scratch Transaction, Lazy Flags)"]
    end

    subgraph L1 ["TẦNG L1: PARSER & DISPATCHER (Phân tích Cú pháp & Điều phối l3keys)"]
        PRS["src/fastgraph-parser.sty<br/>(Dual-Entry Dispatcher, Edge/Matrix/Point Parser)"]
    end

    subgraph L0 ["TẦNG L0: KERNEL (Động cơ Số học Chính xác & Cấu trúc Dữ liệu Cơ sở)"]
        KRN["src/fastgraph-kernel.sty<br/>(BigInt, BigRat, inf/na, Binary Min-Heap, DSU, Vòng Z[ω]/Φ_k, PRNG)"]
    end

    FG --> DRV_TAB & DRV_EXM & DRV_TKZ & ACC
    DRV_TAB & DRV_EXM & DRV_TKZ --> ACC
    DRV_TAB & DRV_EXM & DRV_TKZ --> PRS
    ACC --> ANL & ALG & BAS & EUL & HAM & PTH & MST & MTC & FLW & COL & EXT & TRN & GEO & LAT
    ACC --> COR & TRE & SRV & STR
    ANL & ALG & BAS & EUL & HAM & PTH & MST & MTC & FLW & COL & EXT & TRN & GEO & LAT --> SRV & COR & TRE & STR & KRN
    COR & TRE --> SRV & STR & PRS & KRN
    SRV --> STR & KRN
    STR --> PRS & KRN
    PRS --> KRN
```

**Quy tắc Kiến trúc Bất khả Xâm phạm (Architectural Invariants):**
1. **Chiều phụ thuộc nghiêm ngặt:** Mọi tệp ở tầng `L_k` chỉ được phép gọi hàm của tầng `L_j` với $j < k$ (hoặc các cặp phụ thuộc cùng tầng đã khai báo tường minh trong `scripts/layers.lua`, ví dụ `fastgraph-core` $\to$ `fastgraph-services` ở `L3`, `fastgraph-algo-euler` $\to$ `fastgraph-algo-path` ở `L4` để giải bài toán Người đưa thư Trung Hoa).
2. **Cách ly lõi tính toán (Zero Display Vocabulary in `src/`):** Các tệp trong `src/` (từ `L0` đến `L5`) tuyệt đối không chứa lệnh `\draw`, `\node`, `\tikz`, `\pgf*`, `\color`, `\definecolor`, đơn vị kích thước vật lý cố định (`pt`, `mm`, `cm` trừ giá trị chuỗi mặc định của khóa cấu hình `radius`/`spacing` được chuyển thành số vô hướng `cm`), hay bất kỳ chuỗi văn bản trình bày tiếng Việt nào.
3. **Cách ly Driver (Strict Driver Isolation in `drivers/`):** Các tệp trong `drivers/` chỉ được phép giao tiếp với lõi qua các hàm Public Backend Contract (`\fastgraph_access_*`, `\fastgraph_parser_*`, `\fastgraph_kernel_*`) — tuyệt đối không đọc hay ghi trực tiếp các biến/hàm nội bộ `\__fastgraph_*`, `\l__fastgraph_*`, `\g__fastgraph_*`.

---

### 1.3. Kế hoạch Xử lý Di sản / Chuyển đổi (Greenfield & Clean-Slate Enforcement)

Đối chiếu với tham số đầu vào **Chế độ triển khai: `Xây dựng mới từ đầu (Greenfield)`** và **Mục 4.4 của SSOT (Ghi chú chuyển đổi từ bản nháp thiết kế v1.0)**:
- **Thực trạng kho mã:** Thư mục `GraphCompute` hiện tại hoàn toàn sạch, chưa có bất kỳ tệp mã nguồn `.sty`, `.code.tex`, `.lua` hay `.tex` cũ nào cần xóa bỏ trên đĩa.
- **Danh sách Loại bỏ Dứt điểm Thiết kế Nháp v1.0 (Clean-Slate API Enforcement — Không duy trì cờ hay bí danh tương thích ngược v1.0):**
  1. **Loại bỏ đối số vị trí chứa danh sách cạnh:** Tuyệt đối không hỗ trợ cú pháp cũ `\GraphNew{G}{A--B, B--C}`; danh sách cạnh bắt buộc truyền qua khóa `edges={...}` bên trong `[...]`.
  2. **Loại bỏ mô hình "ID phụ phân tích trung gian":** Tuyệt đối không sinh đối tượng trung gian kiểu `\GraphAnalyze{G}{G_ana}` trước khi vẽ hay chạy thuật toán; mọi thuộc tính phân tích được lưu đệm lười (Lazy Cache) trực tiếp trong handle của `{G}`.
  3. **Loại bỏ đối số vị trí chứa ID kết quả:** Mọi bộ giải bắt buộc xuất kết quả qua khóa `into = <res-id>` thay vì truyền ở ngoặc nhọn thứ hai.
  4. **Loại bỏ hoàn toàn họ lệnh Getter rời rạc:** Không cài đặt các lệnh lẻ kiểu `\GraphGetDegree`, `\GraphGetDistance`, `\GraphGetMSTWeight`; hợp nhất 100% vào bộ ba truy xuất Dot-Notation `\GraphVal{id.prop}`, `\GraphPrint{id.prop}[fmt=...]` và `\GraphGet{id.prop}[into=\macro]`.
  5. **Loại bỏ các lệnh in bảng vết riêng lẻ theo từng thuật toán:** Không cài đặt `\GraphPrintDijkstraTable` hay `\GraphPrintKruskalTable`; hợp nhất 100% vào `\GraphPrintTraceTable{<res-id>}` tự nhận diện `kind` của đối tượng kết quả.
  6. **Loại bỏ các khóa cấu hình TikZ rời rạc cấp toàn cục:** Hợp nhất hoàn toàn vào hệ thống Theme Engine 3 tầng qua `\GraphTikzSet[...]` và `\GraphTikzDefineStyle{<Name>}[...]`.

---

### 1.4. Ma trận Đối chiếu Độ phủ 100% (SSOT Coverage Matrix)

#### A. Bảng Đối chiếu 100% cho 43 Lệnh Công khai (`LaTeX2e` $\leftrightarrow$ `expl3` $\leftrightarrow$ Phase/Task & Kịch bản Test)

| STT | Nhóm SSOT | Lệnh Công khai (`LaTeX2e`) | Hàm Entry Point Lõi (`expl3`) | Tệp Đích | Phase / Task Thiết kế | Tệp Kiểm thử (`testfiles/`) |
|---:|---|---|---|---|---|---|
| 1 | Nhóm 1 | `\GraphNew` | `\fastgraph_graph_new:nn` | `src/fastgraph-core.sty` | Phase 1 · Task 1.2, 1.3 | `test-core-new.lvt` |
| 2 | Nhóm 1 | `\GraphFromPoints` | `\fastgraph_geo_from_points:nn` | `src/fastgraph-geo.sty` | Phase 2 · Task 2.12 | `test-geo-points.lvt` |
| 3 | Nhóm 1 | `\GraphFromPrufer` | `\fastgraph_tree_from_prufer:nn` | `src/fastgraph-tree.sty` | Phase 2 · Task 2.1 | `test-tree-prufer.lvt` |
| 4 | Nhóm 1 | `\GraphTransform` | `\fastgraph_graph_transform:nn` | `src/fastgraph-core.sty` | Phase 2 · Task 2.1 | `test-core-transform.lvt` |
| 5 | Nhóm 2 | `\GraphAnalyze` | `\fastgraph_graph_analyze:nn` | `src/fastgraph-analyze.sty` | Phase 2 · Task 2.1 | `test-analyze.lvt` |
| 6 | Nhóm 2 | `\GraphAlgebra` | `\fastgraph_algebra_run:nn` | `src/fastgraph-algebra.sty` | Phase 2 · Task 2.2 | `test-algebra.lvt` |
| 7 | Nhóm 3 | `\GraphTraverse` | `\fastgraph_traverse_run:nn` | `src/fastgraph-algo-basic.sty` | Phase 2 · Task 2.3 | `test-algo-traverse.lvt` |
| 8 | Nhóm 3 | `\GraphEuler` | `\fastgraph_euler_run:nn` | `src/fastgraph-algo-euler.sty` | Phase 2 · Task 2.4 | `test-algo-euler.lvt` |
| 9 | Nhóm 3 | `\GraphHamilton` | `\fastgraph_hamilton_run:nn` | `src/fastgraph-algo-hamilton.sty` | Phase 2 · Task 2.5 | `test-algo-hamilton.lvt` |
| 10 | Nhóm 3 | `\GraphDijkstra` | `\fastgraph_dijkstra_run:nn` | `src/fastgraph-algo-path.sty` | Phase 2 · Task 2.6 | `test-algo-path.lvt` |
| 11 | Nhóm 3 | `\GraphFloydWarshall` | `\fastgraph_floyd_warshall_run:nn` | `src/fastgraph-algo-path.sty` | Phase 2 · Task 2.6 | `test-algo-path.lvt` |
| 12 | Nhóm 3 | `\GraphMST` | `\fastgraph_mst_run:nn` | `src/fastgraph-algo-mst.sty` | Phase 2 · Task 2.7 | `test-algo-mst.lvt` |
| 13 | Nhóm 4 | `\GraphMatching` | `\fastgraph_matching_run:nn` | `src/fastgraph-algo-matching.sty` | Phase 2 · Task 2.8 | `test-algo-matching.lvt` |
| 14 | Nhóm 4 | `\GraphFlow` | `\fastgraph_flow_run:nn` | `src/fastgraph-algo-flow.sty` | Phase 2 · Task 2.9 | `test-algo-flow.lvt` |
| 15 | Nhóm 4 | `\GraphColoring` | `\fastgraph_coloring_run:nn` | `src/fastgraph-algo-coloring.sty` | Phase 2 · Task 2.10 | `test-algo-coloring.lvt` |
| 16 | Nhóm 4 | `\GraphExtremal` | `\fastgraph_extremal_run:nn` | `src/fastgraph-algo-extremal.sty` | Phase 2 · Task 2.11 | `test-algo-extremal.lvt` |
| 17 | Nhóm 4 | `\GraphTournament` | `\fastgraph_tournament_run:nn` | `src/fastgraph-algo-tournament.sty` | Phase 2 · Task 2.11 | `test-algo-tournament.lvt` |
| 18 | Nhóm 5 | `\GraphConvexHull` | `\fastgraph_geo_hull_run:nn` | `src/fastgraph-geo.sty` | Phase 2 · Task 2.12 | `test-geo-hull.lvt` |
| 19 | Nhóm 5 | `\GraphLatticePolygon` | `\fastgraph_lattice_polygon_run:nn` | `src/fastgraph-lattice.sty` | Phase 2 · Task 2.13 | `test-lattice-pick.lvt` |
| 20 | Nhóm 5 | `\GraphGridTile` | `\fastgraph_grid_tile_run:nn` | `src/fastgraph-grid.sty` | Phase 2 · Task 2.14 | `test-grid-tile.lvt` |
| 21 | Nhóm 5 | `\GraphFarey` | `\fastgraph_lattice_farey_run:nn` | `src/fastgraph-lattice.sty` | Phase 2 · Task 2.13 | `test-lattice-farey.lvt` |
| 22 | Nhóm 6 | `\GraphVal` | `\fastgraph_query_value:n` | `src/fastgraph-access.sty` | Phase 3 · Task 3.1 | `test-access-dot.lvt` |
| 23 | Nhóm 6 | `\GraphPrint` | `\fastgraph_query_print:nn` | `src/fastgraph-access.sty` | Phase 3 · Task 3.1 | `test-access-dot.lvt` |
| 24 | Nhóm 6 | `\GraphGet` | `\fastgraph_query_get:nn` | `src/fastgraph-access.sty` | Phase 3 · Task 3.1 | `test-access-dot.lvt` |
| 25 | Nhóm 7 | `\GraphPrintDegreeTable` | `\fastgraph_table_degrees:nn` | `drivers/fastgraph-table-driver.sty` | Phase 3 · Task 3.2 | `test-driver-tables.lvt` |
| 26 | Nhóm 7 | `\GraphPrintMatrix` | `\fastgraph_table_matrix:nn` | `drivers/fastgraph-table-driver.sty` | Phase 3 · Task 3.2 | `test-driver-tables.lvt` |
| 27 | Nhóm 7 | `\GraphPrintTraceTable` | `\fastgraph_table_trace:nn` | `drivers/fastgraph-table-driver.sty` | Phase 3 · Task 3.2 | `test-driver-tables.lvt` |
| 28 | Nhóm 7 | `\GraphExplainEuler` | `\fastgraph_explain_euler:nn` | `drivers/fastgraph-table-driver.sty` | Phase 3 · Task 3.2 | `test-driver-tables.lvt` |
| 29 | Nhóm 7 | `\GraphPrintProofBox` | `\fastgraph_proof_box:nn` | `drivers/fastgraph-table-driver.sty` | Phase 3 · Task 3.2 | `test-driver-tables.lvt` |
| 30 | Nhóm 7 | `\GraphBuildTrueFalse` | `\fastgraph_exam_build_true_false:nn` | `drivers/fastgraph-exam.sty` | Phase 3 · Task 3.3 | `test-driver-exam.lvt` |
| 31 | Nhóm 7 | `\GraphPrintTrueFalseItems` | `\fastgraph_exam_print_true_false:nn` | `drivers/fastgraph-exam.sty` | Phase 3 · Task 3.3 | `test-driver-exam.lvt` |
| 32 | Nhóm 7 | `\GraphFormatShortAnswer` | `\fastgraph_exam_format_short_answer:nn` | `drivers/fastgraph-exam.sty` | Phase 3 · Task 3.3 | `test-driver-exam.lvt` |
| 33 | Nhóm 8 | `\GraphTikzSet` | `\fastgraph_tikz_set:n` | `drivers/fastgraph-tikz-driver.sty` | Phase 4 · Task 4.2 | `test-driver-tikz.lvt` |
| 34 | Nhóm 8 | `\GraphTikzDefineStyle` | `\fastgraph_tikz_style_define:nn` | `drivers/fastgraph-tikz-driver.sty` | Phase 4 · Task 4.2 | `test-driver-tikz.lvt` |
| 35 | Nhóm 8 | `\GraphTikzDraw` | `\fastgraph_tikz_draw:nn` | `drivers/fastgraph-tikz-driver.sty` | Phase 4 · Task 4.3 | `test-driver-tikz.lvt` |
| 36 | Nhóm 8 | `\GraphTikzEdges` | `\fastgraph_tikz_edges:nn` | `drivers/fastgraph-tikz-driver.sty` | Phase 4 · Task 4.3 | `test-driver-tikz.lvt` |
| 37 | Nhóm 8 | `\GraphTikzVertices` | `\fastgraph_tikz_vertices:nn` | `drivers/fastgraph-tikz-driver.sty` | Phase 4 · Task 4.3 | `test-driver-tikz.lvt` |
| 38 | Nhóm 8 | `\GraphTikzHighlightPath` | `\fastgraph_tikz_highlight:nn` | `drivers/fastgraph-tikz-driver.sty` | Phase 4 · Task 4.3 | `test-driver-tikz.lvt` |
| 39 | Nhóm 8 | `\GraphTikzDrawStep` | `\fastgraph_tikz_draw_step:nn` | `drivers/fastgraph-tikz-driver.sty` | Phase 4 · Task 4.3 | `test-driver-tikz.lvt` |
| 40 | Nhóm 8 | `\GraphTikzDrawTree` | `\fastgraph_tikz_draw_tree:nn` | `drivers/fastgraph-tikz-driver.sty` | Phase 4 · Task 4.3 | `test-driver-tikz.lvt` |
| 41 | Nhóm 8 | `\GraphTikzDrawHull` | `\fastgraph_tikz_draw_hull:nn` | `drivers/fastgraph-tikz-driver.sty` | Phase 4 · Task 4.3 | `test-driver-tikz.lvt` |
| 42 | Nhóm 8 | `\GraphTikzDrawGrid` | `\fastgraph_tikz_draw_grid:nn` | `drivers/fastgraph-tikz-driver.sty` | Phase 4 · Task 4.3 | `test-driver-tikz.lvt` |
| 43 | Nhóm 8 | `\GraphTikzExportCoords` | `\fastgraph_tikz_export_coords:nn` | `drivers/fastgraph-tikz-driver.sty` | Phase 4 · Task 4.3 | `test-driver-tikz.lvt` |

#### B. Bảng Đối chiếu 100% cho 11 Họ Đồ thị Mẫu (`preset`), 8 Phép Biến đổi (`op`), 5 Chủ đề TikZ (`theme`) & 5 Kịch bản Thực chiến (MWE)

| Hạng mục trong SSOT | Định danh / Tham số | Hàm Thực thi Nội bộ (`expl3`) | Tệp Đích | Kịch bản Kiểm thử |
|---|---|---|---|---|
| **Preset 1** | `complete:n` ($K_n$) | `\__fastgraph_preset_complete:Nn` | `src/fastgraph-core.sty` | `test-core-new.lvt` |
| **Preset 2** | `cycle:n` ($C_n$) | `\__fastgraph_preset_cycle:Nn` | `src/fastgraph-core.sty` | `test-core-new.lvt` |
| **Preset 3** | `path:n` ($P_n$) | `\__fastgraph_preset_path:Nn` | `src/fastgraph-core.sty` | `test-core-new.lvt` |
| **Preset 4** | `wheel:n` ($W_n$) | `\__fastgraph_preset_wheel:Nn` | `src/fastgraph-core.sty` | `test-core-new.lvt`, `e2e-mwe4.lvt` |
| **Preset 5** | `{bipartite:m,n}` ($K_{m,n}$) | `\__fastgraph_preset_bipartite:Nnn` | `src/fastgraph-core.sty` | `test-core-new.lvt` |
| **Preset 6** | `{turan:n,r}` ($T(n,r)$) | `\__fastgraph_preset_turan:Nnn` | `src/fastgraph-core.sty` | `test-core-new.lvt`, `test-algo-extremal.lvt` |
| **Preset 7** | `{regular:n,k}` (Circulant) | `\__fastgraph_preset_regular:Nnn` | `src/fastgraph-core.sty` | `test-core-new.lvt` |
| **Preset 8** | `grid:<r>x<c>` | `\__fastgraph_preset_grid:Nnn` | `src/fastgraph-core.sty` | `test-core-new.lvt` |
| **Preset 9** | `petersen` | `\__fastgraph_preset_petersen:N` | `src/fastgraph-core.sty` | `test-core-new.lvt` |
| **Preset 10** | `windmill:k` | `\__fastgraph_preset_windmill:Nn` | `src/fastgraph-core.sty` | `test-core-new.lvt`, `test-algebra.lvt` |
| **Preset 11** | `tournament:n` | `\__fastgraph_preset_tournament:Nnn` | `src/fastgraph-core.sty` | `test-core-new.lvt`, `test-algo-tournament.lvt` |
| **Transform 1..8** | `complement`, `induced`, `remove-vertices`, `remove-edges`, `subdivide`, `contract`, `closure`, `dual` | `\__fastgraph_transform_<op>:Nnn` | `src/fastgraph-core.sty` | `test-core-transform.lvt` |
| **Theme 1..5** | `sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark` | `\__fastgraph_tikz_load_preset:n` | `drivers/fastgraph-tikz-themes.code.tex` | `test-driver-tikz.lvt` |
| **MWE 0 (Executive Card)** | Ví dụ 6 dòng Dijkstra trên đồ thị 3 đỉnh $A, B, C$ | Toàn chuỗi L0–L6 | `examples/mwe0-quickstart.tex` | `e2e-mwe1-dijkstra-exam.lvt` |
| **MWE 1 (Mục 3.1)** | Dijkstra 6 đỉnh $A..F$, Bảng vết SGK & Đề thi THPT 2025+ | `\GraphDijkstra`, `\GraphBuildTrueFalse`, `\GraphFormatShortAnswer` | `examples/mwe1-dijkstra-exam.tex` | `e2e-mwe1-dijkstra-exam.lvt` |
| **MWE 2 (Mục 3.2)** | Đường đi Euler (Fleury) & Người đưa thư Trung Hoa trên đồ thị `Mail` | `\GraphPrintDegreeTable`, `\GraphEuler`, `\GraphExplainEuler` | `examples/mwe2-euler-postman.tex` | `e2e-mwe2-euler-postman.lvt` |
| **MWE 3 (Mục 3.3)** | Kruskal (DSU) & Prim trên lưới tọa độ `Grid` với style `handout` | `\GraphMST`, `\GraphTikzDefineStyle`, `\GraphPrintTraceTable` | `examples/mwe3-mst-grid.tex` | `e2e-mwe3-mst-grid.lvt` |
| **MWE 4 (Mục 3.4)** | Cây Prüfer `CayT`, Kirchhoff & $A^3$ trên $W_5$, Hall `Bip` & Giải đấu `Giai5` | `\GraphFromPrufer`, `\GraphAnalyze`, `\GraphAlgebra`, `\GraphMatching`, `\GraphTournament` | `examples/mwe4-olympic-suite.tex` | `e2e-mwe4-olympic-suite.lvt` |
| **MWE 5 (Mục 3.5)** | Bao lồi Thước kẹp xoay `HullS`, Đa giác Pick–Ehrhart `Poly` & Bàn cờ `Board8` | `\GraphConvexHull`, `\GraphLatticePolygon`, `\GraphGridTile` | `examples/mwe5-geometry-lattice.tex` | `e2e-mwe5-geometry-lattice.lvt` |

---

## Phần 2: Phase 1 — Hạ tầng Lõi, Số học Chính xác & Bộ Điều phối `l3keys` (`L0`–`L2`)

### Task 1.1 — Động cơ Số học Chính xác & Cấu trúc Dữ liệu Cơ sở (`src/fastgraph-kernel.sty`, Tầng `L0`)

#### 1. Thiết kế Biểu diễn Số học Chính xác (`BigInt`, `BigRat`, `RatSqrt`, Thẻ Đặc biệt & Vòng Đa thức)
Thanh ghi số nguyên 32-bit của TeX (`\int_eval:n`) bị tràn khi vượt $2^{31}-1 = 2\,147\,483\,647$. Trong `fastgraph`, các phép toán như tính định thức Kirchhoff $\tau(G) = \det(L_{nn})$ qua khử Gauss phân số, tích chéo so sánh tọa độ hữu tỉ của Thước kẹp xoay, lũy thừa $A^k$ hay song ánh Cayley $n^{n-2}$ ($n \ge 12$) có thể vượt ngưỡng $2^{31}-1$. Do đó, `fastgraph-kernel.sty` thiết kế cơ chế **Fast-Path 32-bit kết hợp BigInt Đa khối Cơ số $10^4$**:

- **Biểu diễn `BigInt`:**
  - Chuỗi chữ số thập phân có dấu: `"0"`, `"45"`, `"-12345678901234567890"`.
  - **Fast-Path:** Nếu chiều dài chuỗi chữ số $\le 9$ (tức $|x| < 10^9 < 2^{30}$) đối với phép cộng/trừ, hoặc tổng chiều dài hai toán hạng $\le 9$ đối với phép nhân/chia/modulo, thực thi trực tiếp bằng `\int_eval:n` của TeX trong $O(1)$ bước mở rộng.
  - **Big-Path:** Khi chiều dài vượt ngưỡng Fast-Path, tách chuỗi thành mảng các khối 4 chữ số (cơ số $B = 10\,000$, mỗi tích khối $a_i \cdot b_j < 10^8 \ll 2^{31}-1$ không bao giờ tràn thanh ghi TeX). Hỗ trợ đầy đủ cộng, trừ, nhân, chia nguyên có dư (Knuth Algorithm D thu gọn) và thuật toán Euclid tìm $\gcd(a,b)$.
- **Biểu diễn Phân số Tối giản `BigRat` & Thẻ Đặc biệt:**
  - Ở dạng lưu trữ thuộc tính công khai (Dot-Notation) và giao tiếp hàm:
    - Số nguyên ($q = 1$): lưu thẳng chuỗi số nguyên `"p"` (ví dụ `"0"`, `"-5"`, `"13"`).
    - Phân số tối giản ($q > 1, \gcd(|p|, q) = 1$): lưu chuỗi `"p/q"` (ví dụ `"3/2"`, `"-7/4"`).
    - Giá trị đặc biệt: `"inf"` ($+\infty$), `"-inf"` ($-\infty$), `"na"` (không áp dụng / chưa tính / vô định).
  - Ở dạng tuple nội bộ khi tính toán nhanh: `{<tag>}{<p>}{<q>}` trong đó `<tag>` $\in \{\text{`fin'}, \text{`inf'}, \text{`-inf'}, \text{`na'}\}$.
  - **Chuyển đổi số thập phân hữu hạn sang `BigRat`:** Chuỗi đầu vào dạng `"-12.345"` hoặc `"-12,345"` được dịch trực tiếp thành phân số `-12345/1000` rồi rút gọn bằng $\gcd(12345, 1000) = 5 \implies \text{`"-2469/200"'}$, tuyệt đối không đi qua dấu phẩy động IEEE 754 trước khi lưu.
- **Biểu diễn Căn thức & Hằng số Hình học (`RatSqrt` / `l3fp` Bridge):**
  - Với khoảng cách Euclid (ví dụ đường kính bao lồi $D = \sqrt{32}$, bán kính Jung $R = D/\sqrt{3}$), kernel lưu song song:
    - Giá trị bình phương chính xác trên $\mathbb{Q}$ (`diameter_sq = 32`).
    - Chuỗi biểu thức/xấp xỉ số thực chuẩn hóa qua `l3fp` (`\fp_eval:n { round(sqrt(32), 6) }`) hoặc dạng căn thức rút gọn $a\sqrt{b}/c$ để phục vụ `\GraphPrint` và tọa độ vẽ TikZ.
- **Vòng Đa thức Chia đường tròn $\mathbb{Z}[\omega]/(\Phi_k(\omega))$ (Phục vụ Định lý Klarner trong `\GraphGridTile`):**
  - Một phần tử trong $\mathbb{Z}[\omega]/(\omega^k - 1)$ được biểu diễn bởi danh sách $k$ hệ số nguyên `{c_0, c_1, ..., c_{k-1}}` tương ứng với $\sum_{j=0}^{k-1} c_j \omega^j$.
  - Một viên gạch $1 \times k$ đặt ngang hoặc dọc trên lưới có tổng trọng số $\omega^r(1 + \omega + \dots + \omega^{k-1})$. Đa thức tổng của bảng khuyết $P(\omega) = \sum_{(r,c) \notin \text{holes}} \omega^{(r+c) \bmod k}$ (hoặc $\omega^{r \bmod k}$ và $\omega^{c \bmod k}$) chia hết cho $\Phi_k(\omega) = 1 + \omega + \dots + \omega^{k-1}$ trong $\mathbb{Z}[\omega]/(\omega^k - 1)$ khi và chỉ khi $c_0 = c_1 = \dots = c_{k-1}$ (nếu $k$ nguyên tố) hoặc khi rút gọn modulo đa thức chia đường tròn $\Phi_d(\omega)$ bằng phép chia đa thức nguyên (vì $\Phi_d(\omega)$ là đa thức monic hệ số nguyên) cho số dư bằng $0$.

#### 2. Cấu trúc Dữ liệu Lõi: Binary Min-Heap, Disjoint Set Union (DSU) & Deterministic LCG PRNG
- **Binary Min-Heap (Phục vụ Dijkstra & Prim):**
  - Biểu diễn bằng mảng chỉ số `1..size` lưu trong biến mảng nguyên/chuỗi `\l__fastgraph_heap_key_<i>_tl` (trọng số `BigRat`), `\l__fastgraph_heap_tie_<i>_int` (chỉ số thứ tự đỉnh/cạnh để phá đồng hạng tất định) và `\l__fastgraph_heap_val_<i>_tl` (payload).
  - Hàm so sánh khóa kép `(key_1, tie_1) < (key_2, tie_2)`: so sánh `BigRat` `key_1 < key_2`; nếu bằng nhau thì so sánh nguyên `tie_1 < tie_2`.
  - Hỗ trợ `clear`, `push`, `pop_min` trong thời gian $O(\log H)$ với kỹ thuật lazy deletion (bỏ qua phần tử cũ đã được cố định nhãn khi `pop_min`).
- **Disjoint Set Union — DSU (Phục vụ Kruskal & Liên thông):**
  - Khởi tạo $n$ tập rời nhau `parent[i] = i`, `size[i] = 1` cho $i = 1, \dots, n$.
  - `find(u)`: tìm gốc đại diện kèm nén đường (path compression).
  - `union(u, v)`: hợp nhất hai tập có gốc $r_u, r_v$. **Quy tắc đồng hạng (Deterministic Representative):** Gốc đại diện mới của tập hợp nhất luôn được gán là $\min(r_u, r_v)$ (đỉnh có thứ tự khai báo nhỏ hơn làm đại diện tập hợp) và cập nhật `size[min] += size[max]`. Nhờ đó chuỗi hiển thị các tập rời nhau `sets` trong bảng vết Kruskal luôn cố định 100% dạng `{A,D}, {B,C}, {E}, {F}`.
- **Bộ sinh số giả ngẫu nhiên tất định (Deterministic PRNG):**
  - Dùng bộ sinh đồng dư tuyến tính (LCG): $X_{t+1} = (1103515245 \cdot X_t + 12345) \bmod 2^{31}$ với hạt giống `seed` (mặc định `2026`). Đảm bảo kết quả bố cục `spring`, đồ thị `tournament:n` ngẫu nhiên và lựa chọn câu hỏi `\GraphBuildTrueFalse` tái lập giống hệt 100% trên cả `pdfLaTeX`, `XeLaTeX` và `LuaLaTeX`.

#### 3. Danh mục Chữ ký Hàm `expl3` của `src/fastgraph-kernel.sty`

```latex
% --- Số học BigInt & BigRat (Expandable & Protected) ---
\cs_new:Npn \fastgraph_bigint_add:nn #1#2          % Cộng hai số nguyên lớn -> chuỗi BigInt
\cs_new:Npn \fastgraph_bigint_sub:nn #1#2          % Trừ hai số nguyên lớn -> chuỗi BigInt
\cs_new:Npn \fastgraph_bigint_mul:nn #1#2          % Nhân hai số nguyên lớn -> chuỗi BigInt
\cs_new:Npn \fastgraph_bigint_divmod:nnNN #1#2#3#4 % Chia nguyên có dư: #3 = thương, #4 = dư
\cs_new:Npn \fastgraph_bigint_gcd:nn #1#2          % Ước chung lớn nhất >= 0 của hai BigInt
\cs_new:Npn \fastgraph_bigint_cmp:nn #1#2          % Trả về -1, 0, 1 khi so sánh #1 và #2

\cs_new_protected:Npn \fastgraph_rat_parse:nN #1#2 % Phân tích số nguyên/phân số/thập phân/inf/na -> chuẩn hóa vào tl #2
\cs_new:Npn \fastgraph_rat_norm:nn #1#2            % Rút gọn p/q với q > 0 -> "p" hoặc "p/q"
\cs_new:Npn \fastgraph_rat_add:nn #1#2             % Cộng hai số BigRat (xử lý cả inf, -inf, na)
\cs_new:Npn \fastgraph_rat_sub:nn #1#2             % Trừ hai số BigRat
\cs_new:Npn \fastgraph_rat_mul:nn #1#2             % Nhân hai số BigRat
\cs_new:Npn \fastgraph_rat_div:nn #1#2             % Chia hai số BigRat (chia cho 0 trả "na")
\cs_new:Npn \fastgraph_rat_abs:n #1                % Giá trị tuyệt đối |r|
\cs_new:Npn \fastgraph_rat_cmp:nn #1#2             % So sánh tích chéo hai BigRat (-inf < hữu hạn < inf) -> -1, 0, 1
\cs_new:Npn \fastgraph_rat_to_fp:n #1              % Chuyển BigRat sang biểu thức thực l3fp (dùng cho TikZ / xấp xỉ)

% --- Khử Gauss trên trường hữu tỉ Q (Phục vụ Kirchhoff det(L_nn)) ---
\cs_new_protected:Npn \fastgraph_linalg_det_rat:nN #1#2 % Tính định thức chính xác của ma trận vuông kích thước n -> tl #2

% --- Vòng đa thức chia đường tròn Z[ω]/(Φ_k(ω)) (Phục vụ Klarner Grid Tiling) ---
\cs_new_protected:Npn \fastgraph_cyclotomic_reduce:nnNN #1#2#3#4 % Rút gọn đa thức hệ số #2 bậc k=#1 -> dư #3, cờ chia hết bool #4

% --- Binary Min-Heap ---
\cs_new_protected:Npn \fastgraph_heap_clear:
\cs_new_protected:Npn \fastgraph_heap_push:nnn #1#2#3   % #1 = key (BigRat), #2 = tie_index (int), #3 = payload (tl)
\cs_new_protected:Npn \fastgraph_heap_pop:NNN #1#2#3    % Lấy phần tử nhỏ nhất ra 3 biến #1, #2, #3
\cs_new_conditional:Npnn \fastgraph_heap_if_empty: { p, T, F, TF }

% --- Disjoint Set Union (DSU) ---
\cs_new_protected:Npn \fastgraph_dsu_init:n #1          % Khởi tạo n tập rời nhau 1..n
\cs_new_protected:Npn \fastgraph_dsu_find:nN #1#2       % Tìm gốc đại diện của #1 (có nén đường) -> int #2
\cs_new_protected:Npn \fastgraph_dsu_union:nnN #1#2#3   % Gộp #1 và #2 (ưu tiên gốc nhỏ hơn), #3 = bool (true nếu gộp mới)
\cs_new_protected:Npn \fastgraph_dsu_format_sets:NN #1#2 % Xuất chuỗi phân hoạch "{A,D}, {B,C}, ..." theo danh sách tên đỉnh #1 -> tl #2

% --- Bộ sinh số giả ngẫu nhiên tất định (Deterministic PRNG) ---
\cs_new_protected:Npn \fastgraph_prng_seed:n #1         % Đặt hạt giống số nguyên
\cs_new_protected:Npn \fastgraph_prng_next_int:nnN #1#2#3 % Sinh số nguyên ngẫu nhiên trong đoạn [#1, #2] -> int #3
```

---

### Task 1.2 — Bộ Phân tích Cú pháp & `l3keys` Dispatcher (`src/fastgraph-parser.sty`, Tầng `L1`)

#### 1. Cơ chế Điều phối Cú pháp Kép (Dual-Entry Dispatcher: Targeted Key-Value $\leftrightarrow$ Pure Key-Value)
Mọi lệnh công khai nhận đối tượng đích đều đi qua bộ điều phối chung `\fastgraph_dispatch_target_keys:nnnN { <cmd-name> } { <#1-pos-id> } { <#2-opt-keys> } \__target_handler:nn`:
- Khai báo ở tầng LaTeX2e bằng `xparse` (tích hợp sẵn trong kernel LaTeX):
  ```latex
  \NewDocumentCommand \GraphNew { g o }
    { \fastgraph_dispatch_target_keys:nnnN { GraphNew } {#1} {#2} \fastgraph_graph_new:nn }
  ```
- **Luật phân giải đối số `{#1}` (`g` — optional braced argument) và `[#2]` (`o` — optional bracketed argument):**
  1. **Trường hợp 1 (Targeted Key-Value):** `\IfValueT{#1}` (người dùng truyền `{<pos-id>}`).
     - Nếu `\IfNoValueTF{#2}` $\implies$ `<keys>` rỗng `{}`.
     - Nếu có `[#2]`: quét nhanh danh sách khóa cấp 1 trong `#2` xem có chứa khóa `id = ...` hay không. Nếu vừa truyền `{<pos-id>}` vừa truyền `id = ...` trong `[#2]` $\implies$ **Báo lỗi ngay lập tức** `\msg_error:nnnn { fastgraph } { conflicting-id } { <cmd-name> } { #1 }` và **hủy thực thi** (Fail-Before-Commit).
  2. **Trường hợp 2 (Pure Key-Value):** `\IfNoValueT{#1}` (người dùng không truyền `{...}`, gọi trực tiếp `\GraphCmd[id=G, ...]`).
     - Nếu `\IfNoValueT{#2}` $\implies$ Báo lỗi `\msg_error:nnn { fastgraph } { missing-id } { <cmd-name> }`.
     - Nếu có `[#2]`: trích xuất giá trị của khóa `id` từ `#2` làm `<target-id>`, đồng thời loại bỏ khóa `id` khỏi phần `<remaining-keys>` trước khi chuyển cho `\__target_handler:nn { <target-id> } { <remaining-keys> }`. (Riêng với `\GraphAnalyze[degree-sequence={...}, into=hh]` hoặc `\GraphTournament[score-sequence={...}, into=trn]` hoặc `\GraphFormatShortAnswer[value=..., into=\ans]`, cho phép `<target-id>` rỗng khi khóa chế độ thay thế được cung cấp).

#### 2. Chuẩn hóa Định danh (`ID Validator`) & Kiểm tra Tiền điều kiện
- **Quy tắc ID hợp lệ:** Hàm `\fastgraph_parser_validate_id:nN { <str> } \l_ok_bool` kiểm tra chuỗi sau khi cắt khoảng trắng hai đầu (`\tl_trim_spaces:n`) và chuẩn hóa dấu gạch dưới (`\_` $\to$ `_`):
  - Ký tự đầu tiên bắt buộc thuộc `[A-Za-z]`.
  - Các ký tự tiếp theo chỉ thuộc `[A-Za-z0-9_-]`.
  - Không được trùng với từ khóa hệ thống bảo lưu (`na`, `inf`, `-inf`, `true`, `false`, `auto`, `all`, `none`).
- **Quy tắc `kebab-case` & Bắt khóa lạ (`.unknown .code:n`):**
  - Mọi nhóm khóa `fastgraph / <module>` đều cài đặt handler `.unknown .code:n = { \msg_error:nnnn { fastgraph } { unknown-key } { <module> } { \l_keys_key_str } }` và đặt cờ `\l__fastgraph_parse_error_bool = \c_true_bool` để chặn đứng việc ghi vào sổ đăng ký.

#### 3. Bộ Phân tích Biểu thức Đồ thị Tự nhiên (Vertices, Edges, Matrices, Points, Presets)
- **Phân tích Đỉnh & Tọa độ (`vertices = {A, B/(2, -3/2), C/(1.5, 4)}`):**
  - Duyệt từng mục trong `clist`. Nếu mục chứa `/(` và kết thúc bởi `)`: tách `<v-id>/(<x>,<y>)`, xác thực `<v-id>`, chuyển `<x>` và `<y>` qua `\fastgraph_rat_parse:nN` (lưu cả `BigRat` lẫn giá trị thực `l3fp`), đánh dấu đỉnh `<v-id>` có tọa độ ghim cố định (`pinned = true`). Nếu không có `/(...)`: xác thực `<v-id>`, đánh dấu `pinned = false`.
- **Phân tích Cạnh (`edges = {A--B/4, A->C/3/2, B--C:red, D--D}`):**
  - Với mỗi mục trong `clist`:
    1. **Tách hậu tố màu cạnh `:color` (nếu có):** Tách phần sau dấu `:` cuối cùng (ví dụ `:red`, `:blue` dùng cho bài toán Ramsey 2 màu cạnh). Mặc định màu cạnh là `default`.
    2. **Tách trọng số `/weight` (nếu có):** Tìm vị trí dấu `/` **đầu tiên**. Phần trước dấu `/` đầu tiên là `<endpoints>`; toàn bộ phần sau dấu `/` đầu tiên (kể cả khi chứa dấu `/` thứ hai của phân số như `3/2`) là `<weight-str>`. Chuyển `<weight-str>` qua `\fastgraph_rat_parse:nN`. Nếu không có `/`, trọng số mặc định là `"1"` (và nếu mọi cạnh đều không ghi `/`, cờ `weighted` của đồ thị là `false`; nếu có ít nhất 1 cạnh ghi `/`, cờ `weighted` là `true`).
    3. **Tách hai đầu mút `<u-id>` và `<v-id>`:**
       - Nếu đồ thị `directed = false`: bắt buộc chứa bộ phân cách `--`. Nếu gặp `->` $\implies$ báo lỗi `directed-edge-in-undirected`.
       - Nếu đồ thị `directed = true`: bắt buộc chứa bộ phân cách `->`. Nếu gặp `--` $\implies$ báo lỗi `undirected-edge-in-directed`.
    4. **Kiểm tra đa đồ thị (`multigraph`):**
       - Nếu `u == v` (khuyên) hoặc cặp cạnh `(u, v)` đã tồn tại khi `multigraph = false` $\implies$ báo lỗi `multigraph-not-enabled`.
    5. **Tự động bổ sung đỉnh & Gán ID cạnh tất định:** Nếu `u` hoặc `v` chưa có trong danh sách đỉnh, tự động thêm vào cuối danh sách đỉnh theo đúng thứ tự xuất hiện đầu tiên. Cạnh thứ $m$ được gán định danh bất biến `e<m>` (`e1`, `e2`, ...).
- **Phân tích Ma trận (`adj-matrix` & `weight-matrix`):**
  - Cú pháp đầu vào: danh sách các hàng bọc trong ngoặc nhọn `{{a_11, a_12, ...}, {a_21, a_22, ...}, ...}`.
  - Kiểm tra ma trận vuông $n \times n$ (khớp với số lượng `vertices` nếu `vertices` được khai báo, hoặc tự sinh đỉnh `v1, ..., vn` nếu `vertices` bỏ trống).
  - Với `adj-matrix`: mọi phần tử phải là số nguyên $\ge 0$. Nếu `directed = false`, kiểm tra tính đối xứng $a_{ij} = a_{ji}$ (vi phạm báo lỗi `asymmetric-undirected-matrix`); chỉ duyệt tam giác trên $1 \le i \le j \le n$ và sinh đúng $a_{ij}$ cạnh nối $v_i$ với $v_j$ (nếu $a_{ii} > 0$ hoặc $a_{ij} > 1$ khi `multigraph = false` $\implies$ báo lỗi `multigraph-not-enabled`).
  - Với `weight-matrix`: mỗi phần tử là số hữu tỉ hoặc `"inf"`. Nếu `"inf"` $\implies$ không có cạnh; nếu là số hữu hạn (kể cả `"0"` hay số âm) $\implies$ tạo đúng 1 cạnh có trọng số đó. Nếu `directed = false`, kiểm tra đối xứng $w_{ij} = w_{ji}$.
- **Kiểm tra Xung đột Nguồn Cấu trúc:**
  - Đếm số nguồn được truyền trong `{\GraphNew}` từ tập `{edges, adj-matrix, weight-matrix, preset}`. Nếu số nguồn $> 1$ $\implies$ báo lỗi `multiple-graph-sources`.

#### 4. Danh mục Chữ ký Hàm `expl3` của `src/fastgraph-parser.sty`

```latex
\cs_new_protected:Npn \fastgraph_dispatch_target_keys:nnnN #1#2#3#4 % Điều phối Dual-Entry cho lệnh #1
\cs_new_protected:Npn \fastgraph_parser_extract_id_key:nNN #1#2#3   % Tách khóa id=... khỏi clist #1 -> id #2, clist còn lại #3
\cs_new_protected:Npn \fastgraph_parser_validate_id:nN #1#2         % Kiểm tra ID hợp lệ [A-Za-z][A-Za-z0-9_-]* -> bool #2
\cs_new_protected:Npn \fastgraph_parser_parse_vertices:nNN #1#2#3   % Phân tích vertices={...} vào scratch handle #2 -> bool #3
\cs_new_protected:Npn \fastgraph_parser_parse_edges:nnNN #1#2#3#4   % Phân tích edges={...} (directed=#2) vào handle #3 -> bool #4
\cs_new_protected:Npn \fastgraph_parser_parse_matrix:nnnNN #1#2#3#4#5 % Phân tích adj/weight-matrix (#2=type, #3=directed) -> bool #5
\cs_new_protected:Npn \fastgraph_parser_parse_points:nNN #1#2#3     % Phân tích points={A/(x,y), ...} -> handle #2, bool #3
\cs_new_protected:Npn \fastgraph_parser_parse_labels:nNN #1#2#3     % Phân tích labels={A={Đỉnh $A_1$}, ...} -> handle #2, bool #3
\cs_new_protected:Npn \fastgraph_parser_parse_preset_spec:nNNN #1#2#3#4 % Tách preset={name:p1,p2} -> name #2, arg1 #3, arg2 #4
```

---

### Task 1.3 — Quản trị Đối tượng, Bộ đệm Lười (`Lazy Cache`) & Phạm vi (`src/fastgraph-store.sty`, Tầng `L2`)

#### 1. Kiến trúc Sổ Đăng ký Toàn cục & Giao dịch Vùng Nháp (Fail-Before-Commit Transaction)
Để đảm bảo truy xuất mở rộng `\GraphVal{id.prop}` đạt tốc độ $O(1)$ mà không cần duyệt tuần tự và bảo đảm nguyên lý **Fail-Before-Commit** (lỗi không bao giờ để lại ID rác trong sổ đăng ký):
- **Sổ đăng ký ID toàn cục (`\g__fastgraph_registry_prop`):**
  - Ánh xạ `<object-id>` $\to$ `<object-kind>` (thuộc 1 trong 17 kiểu đối tượng chuẩn của `schema_version = 2`: `graph`, `degree-sequence`, `algebra`, `traversal`, `euler`, `hamilton`, `dijkstra`, `floyd-warshall`, `mst`, `matching`, `flow`, `coloring`, `extremal`, `tournament`, `convex-hull`, `lattice-polygon`, `grid-tile`, `farey`, `true-false`).
  - Mỗi đối tượng đã cam kết (`committed`) có một bảng thuộc tính riêng biệt được cấp phát động: `\g__fastgraph_obj_<id>_prop`.
- **Cơ chế Giao dịch Vùng Nháp (`Scratch Transaction`):**
  1. Khi bắt đầu bất kỳ lệnh khởi tạo hay bộ giải nào hướng tới đích `<target-id>`:
     - Kiểm tra `<target-id>` hợp lệ và **chưa tồn tại** trong `\g__fastgraph_registry_prop`. Nếu đã tồn tại $\implies$ báo lỗi `duplicate-id` và dừng ngay.
     - Mở vùng nháp `\l__fastgraph_scratch_prop` (xóa sạch dữ liệu nháp cũ).
  2. Toàn bộ quá trình phân tích cú pháp, kiểm tra điều kiện toán học và chạy thuật toán đều ghi thuộc tính vào `\l__fastgraph_scratch_prop`.
  3. Nếu xảy ra bất kỳ lỗi cú pháp hoặc vi phạm tiền điều kiện nào (ví dụ Dijkstra gặp cạnh âm, biến đổi `dual` trên đồ thị không phẳng, thiếu khóa bắt buộc) $\implies$ hủy vùng nháp, sổ đăng ký `\g__fastgraph_registry_prop` giữ nguyên trạng thái sạch 100%.
  4. Khi thực thi hoàn tất thành công (`\fastgraph_store_commit:nn { <id> } { <kind> }`):
     - Khởi tạo `\g__fastgraph_obj_<id>_prop`, sao chép toàn bộ nội dung từ `\l__fastgraph_scratch_prop` sang `\g__fastgraph_obj_<id>_prop` (kèm `kind = <kind>`, `schema_version = 2`), và ghi `<id> -> <kind>` vào `\g__fastgraph_registry_prop`.
- **Khoá Đối chiếu Đồ thị Nguồn An toàn:**
  - Mọi đối tượng đồ thị `G` khi commit được gắn một số thứ tự bất biến `internal_uid` (tăng dần từ `\g__fastgraph_uid_int`).
  - Mọi kết quả bộ giải (`into = <res-id>`) chạy trên `G` đều lưu cả `graph_id = G` lẫn `graph_uid = <internal_uid>`. Khi `\GraphTikzDraw{G}[highlight=res]` hoặc `\GraphBuildTrueFalse{G}[result=res]` được gọi, hệ thống đối chiếu `res.graph_id == G` và `res.graph_uid == G.internal_uid`; nếu người dùng truyền nhầm kết quả của đồ thị khác sẽ báo lỗi `mismatched-result-graph` ngay lập tức.

#### 2. Cơ chế Bộ Đệm Lười 9 Nhóm Thuộc tính (`Lazy Auto-Analyze Cache`)
Đối tượng `graph` (`G`) là bất biến về mặt cấu trúc đỉnh/cạnh, nhưng các thuộc tính phân tích chỉ được tính khi có yêu cầu đầu tiên và lưu thẳng vào `\g__fastgraph_obj_<G>_prop`:
- **9 Cờ Trạng thái Nhóm Lazy (lưu trong `\g__fastgraph_obj_<G>_prop`):**
  1. `_lazy_degrees` (`false` $\to$ `true`): quản lý `deg.<v>`, `in_deg.<v>`, `out_deg.<v>`, `min_deg`, `max_deg`, `avg_deg`, `degree_sum`, `in_degree_sum`, `out_degree_sum`, `handshake_ok`, `odd_vertices`.
  2. `_lazy_connectivity` (`false` $\to$ `true`): quản lý `is_connected`, `component_count`, `component.<i>`, `component_of.<v>`, `is_strongly_connected`, `strong_component_count`, `strong_component.<i>`, `strong_component_of.<v>`.
  3. `_lazy_matrices` (`false` $\to$ `true`): quản lý `adj_matrix`, `weight_matrix`, `inc_matrix`, `adj.<u>.<v>`, `weight.<u>.<v>`, `inc.<v>.<e>`.
  4. `_lazy_bipartite` (`false` $\to$ `true`): quản lý `is_bipartite`, `bipartition.<v>`, `odd_cycle`.
  5. `_lazy_tree` (`false` $\to$ `true`): quản lý `is_tree`.
  6. `_lazy_cuts` (`false` $\to$ `true`): quản lý `bridges`, `articulation_points`, `kappa`, `lambda`.
  7. `_lazy_planar` (`false` $\to$ `true`): quản lý `is_planar`, `faces_count`, `kuratowski_witness`.
  8. `_lazy_kirchhoff` (`false` $\to$ `true`): quản lý `spanning_trees`.
  9. `_lazy_prufer` (`false` $\to$ `true`): quản lý `prufer_code`.
- **Luồng kích hoạt tự động:**
  - Khi người dùng gọi `\GraphPrint{G.<prop>}`, `\GraphGet{G.<prop>}`, `\GraphPrintDegreeTable{G}`, `\GraphPrintMatrix{G}`, `\GraphMatching{G}`, `\GraphTikzDraw{G}[show-bridges=true]`, v.v., tầng `L5` tra bảng ánh xạ `<prop> -> <lazy_group>`. Nếu cờ `_lazy_<group>` đang là `false`, nó tự động gọi `\fastgraph_analyze_ensure_group:nn { <G> } { <group> }` để tính và ghi vào `\g__fastgraph_obj_<G>_prop` rồi mới trả kết quả.
  - Riêng `\GraphVal{G.<prop>}` là lệnh **Fully Expandable** (chạy bên trong `\edef`, `\fpeval`): do TeX không cho phép gán biến trong ngữ cảnh chỉ mở rộng, `\GraphVal` đọc trực tiếp từ `\g__fastgraph_obj_<G>_prop` bằng `\prop_item:cn`. Nếu nhóm thuộc tính cơ bản (`degrees`, `connectivity`) được dùng phổ biến trong `\GraphVal`, `\GraphNew` sẽ tính sẵn nhóm `degrees` ($O(n+m)$) ngay lúc khởi tạo; với các nhóm nặng (`kirchhoff`, `planar`, `cuts`, `prufer`), nếu người dùng chưa gọi `\GraphAnalyze{G}` hoặc một lệnh không mở rộng trước đó, `\GraphVal` mở rộng an toàn thành `"na"` đúng như đặc tả Mục 2.6.1 của SSOT.

#### 3. Danh mục Chữ ký Hàm `expl3` của `src/fastgraph-store.sty`

```latex
\cs_new_protected:Npn \fastgraph_store_begin_scratch:nN #1#2        % Kiểm tra ID #1 chưa tồn tại & mở scratch -> bool #2
\cs_new_protected:Npn \fastgraph_store_scratch_put:nn #1#2          % Ghi key #1 = val #2 vào scratch prop
\cs_new_protected:Npn \fastgraph_store_scratch_get:nN #1#2          % Đọc key #1 từ scratch prop -> tl #2
\cs_new_protected:Npn \fastgraph_store_commit:nn #1#2               % Công bố scratch thành đối tượng #1 kiểu #2
\cs_new_protected:Npn \fastgraph_store_abort_scratch:               % Hủy giao dịch vùng nháp khi gặp lỗi

\cs_new_conditional:Npnn \fastgraph_store_if_exists:n #1 { p, T, F, TF } % Kiểm tra ID #1 có trong sổ đăng ký
\cs_new:Npn \fastgraph_store_get_raw_expandable:nn #1#2             % Đọc mở rộng thuần túy prop #2 của ID #1 (trả "na" nếu thiếu)
\cs_new_protected:Npn \fastgraph_store_get_prop:nnN #1#2#3          % Đọc prop #2 của ID #1 -> tl #3
\cs_new_protected:Npn \fastgraph_store_put_committed:nnn #1#2#3     % Ghi bổ sung thuộc tính lazy #2 = #3 vào đối tượng #1 đã commit
```

---

### Task 1.4 — Hệ thống Thông báo Lỗi & Cảnh báo (`l3msg`)

Tất cả thông báo lỗi và cảnh báo đều được đăng ký dưới module `{ fastgraph }` thông qua `\msg_new:nnnn` và `\msg_new:nnn`. Khi một lỗi được kích hoạt, hệ thống thực thi giao thức **Fail-Before-Commit**: hủy vùng nháp, không ghi ID lỗi vào sổ đăng ký và khôi phục trạng thái sạch để TeX không bị vỡ ngăn xếp biên dịch.

**Bảng Danh mục Đầy đủ 26 Mã Lỗi & Cảnh báo Chuẩn hóa (`l3msg` Catalog):**

| STT | Mã `l3msg` | Cấp độ | Tham số | Điều kiện kích hoạt | Hành vi khôi phục an toàn |
|---:|---|:---:|---|---|---|
| 1 | `conflicting-id` | Error | `#1`=Lệnh, `#2`=ID | Truyền đồng thời đối số vị trí `{<id>}` và khóa `id=<id>` trong `[...]`. | Hủy lệnh trước khi mở scratch; giữ nguyên sổ đăng ký. |
| 2 | `missing-id` | Error | `#1`=Lệnh | Gọi lệnh ở dạng Pure Key-Value nhưng thiếu khóa bắt buộc `id=...`. | Hủy lệnh; không tạo đối tượng. |
| 3 | `invalid-id` | Error | `#1`=ID | Định danh đồ thị, kết quả, đỉnh hoặc style không khớp mẫu `[A-Za-z][A-Za-z0-9_-]*` hoặc trùng từ khóa hệ thống. | Từ chối đăng ký; hủy vùng nháp. |
| 4 | `duplicate-id` | Error | `#1`=ID | Định danh `#1` đã tồn tại trong sổ đăng ký toàn cục `\g__fastgraph_registry_prop`. | Giữ nguyên đối tượng cũ `#1`; hủy giao dịch mới. |
| 5 | `unknown-id` | Error | `#1`=ID, `#2`=Lệnh | Truy vấn hoặc chạy bộ giải trên một ID `#1` chưa được đăng ký. | Dừng bộ giải; không tạo đối tượng đích `into`. |
| 6 | `wrong-object-kind` | Error | `#1`=ID, `#2`=Kind thực, `#3`=Kind cần | Truyền sai loại đối tượng (ví dụ truyền ID kết quả Dijkstra vào lệnh đòi hỏi đối tượng `graph`). | Hủy lệnh; không ghi kết quả. |
| 7 | `mismatched-result-graph` | Error | `#1`=ResID, `#2`=GraphID | Kết quả `#1` không được sinh ra từ đồ thị `#2` (khác `graph_id` hoặc `graph_uid`). | Bỏ qua lớp highlight / hủy tạo đề Đúng-Sai. |
| 8 | `unknown-key` | Error | `#1`=Module, `#2`=Key | Truyền khóa lạ không thuộc từ điển `l3keys` của lệnh hiện hành. | Đặt cờ lỗi parse, hủy commit đối tượng. |
| 9 | `missing-required-key` | Error | `#1`=Lệnh, `#2`=Key | Thiếu khóa bắt buộc (ví dụ thiếu `into`, `start` trong Dijkstra, `source`/`sink` trong Flow, `code` trong Prüfer). | Hủy lệnh trước khi chạy thuật toán. |
| 10 | `multiple-graph-sources` | Error | `#1`=GraphID | Truyền nhiều hơn 1 nguồn cấu trúc trong `\GraphNew` (`edges`, `adj-matrix`, `weight-matrix`, `preset`). | Hủy khởi tạo đồ thị `#1`. |
| 11 | `invalid-edge-syntax` | Error | `#1`=Token cạnh | Cú pháp cạnh không hợp lệ hoặc dùng `->` trong đồ thị vô hướng / `--` trong đồ thị có hướng. | Hủy khởi tạo đồ thị. |
| 12 | `multigraph-not-enabled` | Error | `#1`=GraphID, `#2`=Cạnh | Khai báo khuyên `u--u` hoặc cạnh song song khi `multigraph=false`. | Hủy khởi tạo đồ thị `#1`. |
| 13 | `invalid-matrix-shape` | Error | `#1`=GraphID | Ma trận kề/trọng số không vuông, kích thước lệch với `vertices`, hoặc không đối xứng khi `directed=false`. | Hủy khởi tạo đồ thị `#1`. |
| 14 | `invalid-preset-spec` | Error | `#1`=Preset | Tên preset không thuộc 11 họ mẫu hoặc tham số vi phạm điều kiện (ví dụ `cycle:2`, `wheel:3`, `regular:5,3` có $nk$ lẻ). | Hủy khởi tạo đồ thị. |
| 15 | `invalid-number-format` | Error | `#1`=Chuỗi số | Trọng số hoặc tọa độ không phải số nguyên, phân số hữu tỉ `p/q` ($q \neq 0$), số thập phân hay `inf`. | Hủy phân tích cú pháp. |
| 16 | `unknown-vertex` | Error | `#1`=Vertex, `#2`=GraphID | Chỉ định đỉnh `start`, `end`, `source`, `sink`, `root` không tồn tại trong đồ thị `#2`. | Hủy chạy bộ giải; không commit `into`. |
| 17 | `negative-weight-dijkstra` | Error | `#1`=GraphID, `#2`=EdgeID | Chạy `\GraphDijkstra` hoặc `\GraphEuler[chinese-postman=true]` trên đồ thị có cạnh mang trọng số âm. | Từ chối chạy; hướng dẫn dùng `\GraphFloydWarshall`. |
| 18 | `incompatible-algorithm-option` | Error | `#1`=Lệnh, `#2`=Chi tiết | Tùy chọn xung đột (ví dụ `algorithm=fleury` trên đồ thị có hướng hoặc bật cùng `chinese-postman=true`; `start` dùng với `algorithm=kruskal`). | Hủy chạy bộ giải; không commit `into`. |
| 19 | `not-bipartite` | Error | `#1`=GraphID | Gọi `\GraphMatching` trên đồ thị không lưỡng phân (chứa chu trình lẻ) hoặc tập `left`/`right` không tạo thành phân hoạch lưỡng phân hợp lệ. | Hủy chạy `\GraphMatching`. |
| 20 | `not-tournament` | Error | `#1`=GraphID | Gọi `\GraphTournament` trên đồ thị không phải giải đấu có hướng đơn (thiếu cung hoặc có cặp đỉnh nối 2 chiều). | Hủy chạy `\GraphTournament`. |
| 21 | `not-planar-operation` | Error | `#1`=GraphID, `#2`=Lệnh | Gọi `\GraphTransform[op=dual]` hoặc `\GraphColoring[mode=planar-5color]` trên đồ thị không phẳng. | Hủy lệnh; không commit đối tượng đích. |
| 22 | `invalid-property-path` | Error | `#1`=Path | Đường dẫn `id.prop` trong `\GraphPrint` hoặc `\GraphGet` không tồn tại trong lược đồ `schema_version=2`. | In dấu `?` an toàn và báo lỗi. |
| 23 | `protected-macro-target` | Error | `#1`=Macro | Khóa `into=\macro` trong `\GraphGet` hoặc `\GraphFormatShortAnswer` trỏ tới lệnh hệ thống LaTeX/TeX đã tồn tại cần bảo vệ (như `\box`, `\def`, `\begin`). | Từ chối ghi đè macro `#1`. |
| 24 | `trace-not-enabled` | Error | `#1`=ResID | Gọi `\GraphPrintTraceTable{#1}` hoặc `\GraphTikzDrawStep[trace=#1]` nhưng đối tượng `#1` được chạy với `trace=false`. | Bỏ qua in bảng/vẽ bước; nhắc bật `trace=true`. |
| 25 | `insufficient-tf-candidates` | Error | `#1`=GraphID, `#2`=Mức | `\GraphBuildTrueFalse` không tìm đủ ứng viên mệnh đề được kiểm chứng chính xác ở mức `#2` (ví dụ truyền kết quả `limit-exceeded`). | Hủy đăng ký đối tượng `into=tf`. |
| 26 | `short-answer-overflow` | Error | `#1`=Giá trị, `#2`=Chuỗi | `\GraphFormatShortAnswer` gặp số không hữu hạn (`inf`/`na`), số thập phân tuần hoàn vô hạn khi `decimals=auto`, hoặc kết quả sau định dạng vượt quá 4 ô ký tự. | Không sửa đổi macro `into`; giữ an toàn bản in. |

---

## Phần 3: Phase 2 — Động cơ Thuật toán & Các Bộ Giải Chuyên biệt (`L3`–`L4`)

### Task 2.1 — Khởi tạo Mẫu, Biến đổi Đồ thị, Cây Prüfer, Phân tích Cấu trúc 9 Nhóm & Havel–Hakimi (`fastgraph-core.sty`, `fastgraph-tree.sty`, `fastgraph-analyze.sty`)

#### 1. Danh sách Hàm `expl3` Công khai & Nội bộ
```latex
% --- fastgraph-core.sty ---
\cs_new_protected:Npn \fastgraph_graph_new:nn #1#2                  % Entry point \GraphNew{G}[keys]
\cs_new_protected:Npn \fastgraph_graph_transform:nn #1#2            % Entry point \GraphTransform{G}[op=..., into=G2]
\cs_new_protected:Npn \__fastgraph_preset_generate:nnnn #1#2#3#4    % Sinh 1 trong 11 họ preset (#1=name, #2=p1, #3=p2, #4=seed)
\cs_new_protected:Npn \__fastgraph_transform_complement:n           % Đồ thị bù \bar{G}
\cs_new_protected:Npn \__fastgraph_transform_induced:nn #1#2        % Đồ thị con cảm ứng G[S]
\cs_new_protected:Npn \__fastgraph_transform_remove_vertices:nn #1#2 % Xóa tập đỉnh S
\cs_new_protected:Npn \__fastgraph_transform_remove_edges:nn #1#2   % Xóa tập cạnh E'
\cs_new_protected:Npn \__fastgraph_transform_subdivide:nn #1#2      % Chia đôi cạnh e=(u,v) bằng đỉnh mới w_e bậc 2
\cs_new_protected:Npn \__fastgraph_transform_contract:nn #1#2       % Co rút cạnh e=(u,v) (tạo minor, gộp đỉnh u và v)
\cs_new_protected:Npn \__fastgraph_transform_closure:n #1           % Bao đóng Bondy-Chvátal (lặp nối u--v nếu deg(u)+deg(v) >= n)
\cs_new_protected:Npn \__fastgraph_transform_dual:n #1              % Đồ thị đối ngẫu phẳng G* (từ hệ thống xoay mặt phẳng)

% --- fastgraph-tree.sty ---
\cs_new_protected:Npn \fastgraph_tree_from_prufer:nn #1#2           % Entry point \GraphFromPrufer{T}[code={...}]
\cs_new_protected:Npn \fastgraph_tree_encode_prufer:nN #1#2         % Mã hóa cây có nhãn #1 thành dãy Prüfer -> clist #2

% --- fastgraph-analyze.sty ---
\cs_new_protected:Npn \fastgraph_graph_analyze:nn #1#2              % Entry point \GraphAnalyze
\cs_new_protected:Npn \fastgraph_analyze_ensure_group:nn #1#2       % Đảm bảo nhóm lazy #2 của đồ thị #1 đã được tính
\cs_new_protected:Npn \__fastgraph_analyze_havel_hakimi:nn #1#2     % Kiểm định dãy bậc Havel-Hakimi -> lưu vào #2
\cs_new_protected:Npn \__fastgraph_analyze_tarjan_cuts:n #1         % Tìm cầu, khớp, khối 2-liên thông & kappa, lambda
\cs_new_protected:Npn \__fastgraph_analyze_planarity:n #1           % Kiểm định tính phẳng & trích xuất chứng cứ Kuratowski K5/K3,3
\cs_new_protected:Npn \__fastgraph_analyze_kirchhoff:n #1           % Tính số cây khung \tau(G) = det(L_nn) trên Q
```

#### 2. Thuật toán Cốt lõi, Độ phức tạp & Quy tắc Đồng hạng
- **Giải mã & Mã hóa Prüfer (`\GraphFromPrufer` & nhóm `prufer`, $O(n \log n)$):**
  - *Giải mã dãy $C = (c_1, \dots, c_{n-2})$ độ dài $n-2$:* Tập đỉnh $V = \{1, \dots, n\}$ (nếu $C$ rỗng thì $n=2$, nối cạnh duy nhất `1--2`). Khởi tạo bậc dự kiến $\deg(v) = 1 + \text{số lần } v \text{ xuất hiện trong } C$.Ở bước $i = 1, \dots, n-2$: chọn đỉnh lá $u$ có **chỉ số nhỏ nhất** thỏa $\deg(u) = 1$, nối cạnh `u--c_i`, giảm $\deg(u) \leftarrow 0$, giảm $\deg(c_i) \leftarrow \deg(c_i) - 1$, và ghi sự kiện vết `attach-leaf` (`leaf = u`, `neighbor = c_i`). Sau $n-2$ bước, nối 2 đỉnh còn lại có $\deg = 1$ (chỉ số nhỏ hơn là `leaf`, chỉ số lớn hơn là `neighbor`) và ghi bước `attach-leaf` thứ $n-1$.
  - *Mã hóa cây thành dãy Prüfer:* Ở mỗi trong $n-2$ bước, tìm lá $u$ có thứ tự đỉnh nhỏ nhất, ghi đỉnh kề duy nhất $v$ của $u$ vào cuối dãy Prüfer và xóa $u$.
- **Kiểm định Dãy bậc Havel–Hakimi (`degree-sequence`, $O(n^2 \log n)$):**
  - Đầu vào: dãy số nguyên $D = (d_1, \dots, d_n)$. Lưu `reduction_count` và từng bước rút gọn `reduction.<i>`.
  - Ở bước $i$: sắp xếp dãy hiện hành giảm dần $d_1 \ge d_2 \ge \dots \ge d_k$. Nếu $d_k < 0$ hoặc $d_1 \ge k$ hoặc tổng bậc lẻ ở bước đầu $\implies$ kết luận `is_graphical = false`, `status = not-graphical`. Nếu $d_1 = 0$ (mọi phần tử bằng 0) $\implies$ kết luận `is_graphical = true`, `status = graphical`. Ngược lại, xóa $d_1$ và trừ $1$ vào $d_2, \dots, d_{d_1+1}$, ghi dãy mới vào `reduction.<i>` rồi lặp lại.
- **Cầu, Khớp & Độ liên thông Whitney (Nhóm `cuts`, $O(n+m)$ + Luồng Menger):**
  - Chạy DFS Tarjan với mảng `disc[u]` và `low[u]` theo đúng thứ tự khai báo đỉnh/cạnh:
    - Cạnh cây $e = (u, v)$ là **cầu** (`bridges`) nếu `low[v] > disc[u]` (và không có cạnh song song thứ hai nối $u, v$).
    - Đỉnh $u$ là **khớp** (`articulation_points`) nếu $u$ là gốc cây DFS có $\ge 2$ nhánh con, hoặc $u$ không phải gốc và tồn tại con $v$ sao cho `low[v] >= disc[u]`.
  - Độ liên thông cạnh $\lambda(G)$ và độ liên thông đỉnh $\kappa(G)$ được tính chính xác qua luồng đơn vị Menger giữa các cặp đỉnh (với đồ thị không liên thông $\kappa = \lambda = 0$; với $K_n$ thì $\kappa = n-1$).
- **Định lý Cây khung Kirchhoff (Nhóm `kirchhoff`, $O(n^3)$ trên $\mathbb{Q}$):**
  - Với đồ thị vô hướng $G$: nếu $G$ không liên thông ($c > 1$) $\implies$ `spanning_trees = 0`; nếu $n \le 1 \implies$ `spanning_trees = 1`.
  - Nếu $G$ liên thông ($n \ge 2$): lập ma trận Laplacian vô hướng $L = D - A$ (bỏ qua khuyên vì khuyên triệt tiêu ở cả $D$ và $A$; đa cạnh cộng số lượng cạnh vào bậc và phần tử ngoài đường chéo). Xóa hàng $n$ và cột $n$ được ma trận con $L_{nn}$ kích thước $(n-1) \times (n-1)$. Gọi `\fastgraph_linalg_det_rat:nN` khử Gauss chính xác trên `BigRat` để nhận $\tau(G) = \det(L_{nn})$ là số nguyên lớn chính xác tuyệt đối (ví dụ $\tau(W_5) = 45$, $\tau(K_6) = 6^4 = 1296$).
- **Kiểm định Đồ thị Phẳng & Chứng cứ Kuratowski (Nhóm `planar`):**
  - Kiểm tra điều kiện Euler: trên mỗi thành phần liên thông có $n_c \ge 3$, phải thỏa $m_c \le 3n_c - 6$ (và nếu không chứa tam giác thì $m_c \le 2n_c - 4$).
  - Chạy thuật toán nhúng phẳng Left-Right Planarity (Fraysseix–Rosenstiehl / Boyer–Myrvold thu gọn). Nếu phẳng: `is_planar = true`, số miền `faces_count` $= m - n + c + 1$ (công thức Euler $V - E + F = c + 1$), `kuratowski_witness = na`. Nếu không phẳng: `is_planar = false`, `faces_count = na`, trích xuất đồ thị con đồng phôi nhỏ nhất ($K_5$ hoặc $K_{3,3}$) vào `kuratowski_witness`.

#### 3. Schema Bảng vết Prüfer (`trace-into`)
- Mỗi dòng vết $i = 1, \dots, n-1$: `event = attach-leaf`, `leaf = <u_i>`, `neighbor = <v_i>`, `vertex = <u_i>`, `pair = {<u_i>,<v_i>}`, `dist_sq = na`.

---

### Task 2.2 — Đại số Ma trận, Đếm Xích $A^k$, Góc $K_{1,2}$, Tình bạn & Phổ Đồ thị (`src/fastgraph-algebra.sty`)

#### 1. Danh sách Hàm `expl3` Công khai & Nội bộ
```latex
\cs_new_protected:Npn \fastgraph_algebra_run:nn #1#2                % Entry point \GraphAlgebra{G}[keys]
\cs_new_protected:Npn \__fastgraph_algebra_mat_power:nnN #1#2#3     % Tính A^k (#2 = k) trên BigInt -> lưu ma trận #3
\cs_new_protected:Npn \__fastgraph_algebra_friendship_check:nN #1#2 % Kiểm tra (A^2)_{uv} = 1 với mọi u != v -> bool #2
\cs_new_protected:Npn \__fastgraph_algebra_spectrum_jacobi:nNNN #1#2#3#4 % Thuật toán Jacobi tìm phổ trị riêng thực của A
```

#### 2. Thuật toán Cốt lõi & Công thức Toán học Chính xác
- **Lũy thừa Ma trận Kề $A^k$ ($O(n^3 \log k)$ trên `BigInt`):**
  - Nhân ma trận bình phương có lặp cho $k \ge 1$. Lưu ma trận kết quả vào `power_matrix` và từng phần tử $(A^k)_{ij}$ vào `power_entry.<i>.<j>` (hỗ trợ cả chỉ số $1..n$ lẫn tên đỉnh `power_entry.<u>.<v>`).
- **Vết Ma trận, Đếm Tam giác & Góc $K_{1,2}$ ($O(n^3)$ trên `BigInt`):**
  - Tính $A^2$ và $A^3$:
    - `trace_A2` $= \mathrm{Tr}(A^2) = \sum_{i=1}^n (A^2)_{ii}$ (trên đồ thị đơn vô hướng bằng $2|E|$).
    - `trace_A3` $= \mathrm{Tr}(A^3) = \sum_{i=1}^n (A^3)_{ii}$.
    - Số tam giác trên đồ thị đơn vô hướng: `triangles` $= T(G) = \frac{1}{6}\mathrm{Tr}(A^3)$ (trên đồ thị có hướng, số chu trình có hướng độ dài 3 là $\frac{1}{3}\mathrm{Tr}(A^3)$).
    - Tổng số góc (đường đi độ dài 2 / đồ thị con $K_{1,2}$): `corners_k12` $= \sum_{v \in V} \binom{\deg(v)}{2} = \sum_{v \in V} \frac{\deg(v)(\deg(v)-1)}{2}$.
- **Kiểm định Định lý Tình bạn (Friendship Theorem — Erdős–Rényi–Sós):**
  - Đồ thị đơn vô hướng $G$ thỏa điều kiện Tình bạn (`is_friendship = true`) khi và chỉ khi $n \ge 3$ và với mọi cặp đỉnh phân biệt $u \neq v$, số láng giềng chung $|N(u) \cap N(v)| = (A^2)_{uv} = 1$ (tức mọi phần tử ngoài đường chéo của $A^2$ đều bằng $1$, nghiệm duy nhất là đồ thị cối xay gió `windmill:k` với $n = 2k+1$).
- **Phổ Đồ thị (`spectrum = true`):**
  - Với đồ thị vô hướng (ma trận $A$ thực đối xứng): chạy thuật toán xoay Jacobi (Jacobi Eigenvalue Algorithm) bằng `l3fp` (tối đa $50 n^2$ phép xoay, hội tụ tới sai số $10^{-10}$), sắp xếp các giá trị riêng giảm dần $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_n$, làm tròn chuẩn hóa 6 chữ số thập phân (nếu gần số nguyên trong khoảng $10^{-8}$ thì ép về số nguyên đúng). Lưu `lambda_max` $= \lambda_1$, `lambda_min` $= \lambda_n$, và danh sách `spectrum`.

---

### Task 2.3 — Duyệt Đồ thị BFS & DFS (`src/fastgraph-algo-basic.sty`)

#### 1. Danh sách Hàm `expl3`
```latex
\cs_new_protected:Npn \fastgraph_traverse_run:nn #1#2               % Entry point \GraphTraverse{G}[keys]
\cs_new_protected:Npn \__fastgraph_traverse_bfs:nnn #1#2#3          % Duyệt chiều rộng từ #2, scope=#3
\cs_new_protected:Npn \__fastgraph_traverse_dfs:nnn #1#2#3          % Duyệt chiều sâu từ #2, scope=#3
```

#### 2. Thuật toán, Quy tắc Đồng hạng & Schema Bảng vết
- **Độ phức tạp:** $O(n + m)$.
- **Quy tắc đồng hạng tất định:**
  - Tại mỗi đỉnh $u$, danh sách các cung/cạnh kề được sắp xếp tăng dần theo **thứ tự khai báo của đỉnh đích $v$** (nếu đa cạnh nối cùng $v$, ưu tiên cạnh có chỉ số `e<id>` nhỏ hơn).
  - Trong **BFS**: hàng đợi FIFO `Queue`. Khi lấy $u$ ở đầu hàng đợi ra, duyệt các đỉnh kề $v$ theo thứ tự tăng dần để đẩy vào cuối hàng đợi.
  - Trong **DFS**: để thứ tự thăm đầu tiên khớp với duyệt đệ quy chuẩn SGK, tại đỉnh $u$ đang xét, chọn láng giềng chưa thăm đầu tiên $v_1$ (theo thứ tự khai báo nhỏ nhất) để đi sâu xuống ngay (`discover`); khi toàn bộ nhánh của $u$ hoàn tất thì ghi sự kiện `finish`.
  - Nếu `scope = all`: sau khi thành phần liên thông chứa `start` kết thúc, tìm đỉnh chưa thăm có thứ tự khai báo nhỏ nhất tiếp theo làm gốc mới (`roots`) cho tới khi thăm hết $V$.
- **Schema Bảng vết (`trace.<i>.<field>`):**
  - `event` $\in \{\text{`root'}, \text{`discover'}, \text{`skip'}, \text{`finish'}\}$.
  - Các trường bắt buộc ở mọi dòng vết:
    - `vertex`: đỉnh vừa được tác động ($u$ ở `root`/`finish`, đỉnh mới $v$ ở `discover`, đỉnh đã thăm $v$ ở `skip`).
    - `edge`: ID cạnh `e<k>` dẫn tới sự kiện (`na` tại `root` và `finish`).
    - `frontier`: trạng thái Hàng đợi (BFS) hoặc Ngăn xếp đường đi hiện hành (DFS) ngay sau thao tác, định dạng danh sách đỉnh phân cách bởi dấu phẩy.
    - `visited`: danh sách các đỉnh đã thăm tính đến sau bước $i$.

---

### Task 2.4 — Chu trình/Đường đi Euler (Hierholzer, Fleury) & Người đưa thư Trung Hoa (`src/fastgraph-algo-euler.sty`)

#### 1. Danh sách Hàm `expl3`
```latex
\cs_new_protected:Npn \fastgraph_euler_run:nn #1#2                  % Entry point \GraphEuler{G}[keys]
\cs_new_protected:Npn \__fastgraph_euler_classify:nNNN #1#2#3#4     % Phân loại Euler -> status #2, reason #3, default_start #4
\cs_new_protected:Npn \__fastgraph_euler_hierholzer:nn #1#2         % Thuật toán Hierholzer O(n+m) từ đỉnh #2
\cs_new_protected:Npn \__fastgraph_euler_fleury:nn #1#2             % Thuật toán Fleury kiểm tra cầu động từ đỉnh #2
\cs_new_protected:Npn \__fastgraph_euler_chinese_postman:nn #1#2    % Giải Bài toán Người đưa thư Trung Hoa (DP bitmask)
```

#### 2. Thuật toán Cốt lõi, Quy tắc Đồng hạng & Ngưỡng An toàn
- **Bước 1 — Phân loại Euler chính xác (`status` & `reason`):**
  - Nếu đồ thị có $m = 0$ cạnh:
    - Nếu $n = 0$: `status = non-eulerian`, `reason = empty`.
    - Nếu $n \ge 1$: `status = euler-circuit`, `reason = trivial`, đường đi chỉ gồm đỉnh `start`.
  - Xét đồ thị con gồm các đỉnh có bậc $> 0$ ($V_{\text{active}}$):
    - Kiểm tra liên thông (vô hướng: ` V_active` nằm trong cùng 1 thành phần liên thông; có hướng: `V_active` nằm trong cùng 1 thành phần liên thông yếu). Nếu không liên thông $\implies$ `status = non-eulerian`, `reason = disconnected`.
  - *Với đồ thị vô hướng:* Đếm số đỉnh bậc lẻ `odd_count` và danh sách `odd_vertices` (khuyên đóng góp 2 vào bậc):
    - Nếu `odd_count == 0`: `status = euler-circuit`, `reason = balanced`. Đỉnh xuất phát mặc định là đỉnh đầu tiên trong $V_{\text{active}}$ (hoặc `start` do người dùng truyền).
    - Nếu `odd_count == 2`: `status = euler-path`, `reason = open-trail`. Nếu người dùng không truyền `start`, chọn đỉnh bậc lẻ thứ nhất làm `start` và đỉnh bậc lẻ thứ hai làm `end`. Nếu người dùng truyền `start` không phải là 1 trong 2 đỉnh bậc lẻ $\implies$ không có đường đi Euler bắt đầu từ `start` (`path` rỗng, giữ phân loại của đồ thị và báo rõ trong lời giải).
    - Nếu `odd_count > 2`: `status = non-eulerian`, `reason = degree-mismatch`.
  - *Với đồ thị có hướng:* Kiểm tra $\Delta(v) = \deg^+(v) - \deg^-(v)$:
    - Nếu $\Delta(v) = 0, \forall v \in V$ và $V_{\text{active}}$ liên thông mạnh: `status = euler-circuit`, `reason = balanced`.
    - Nếu có đúng 1 đỉnh $s$ với $\Delta(s) = +1$, đúng 1 đỉnh $t$ với $\Delta(t) = -1$, các đỉnh khác $\Delta(v) = 0$ và mọi đỉnh trong $V_{\text{active}}$ đều đạt được từ $s$: `status = euler-path`, `reason = open-trail`.
    - Ngược lại: `status = non-eulerian`, `reason = degree-mismatch` (hoặc `disconnected`).
- **Bước 2A — Thuật toán Hierholzer ($O(n+m)$):**
  - Dùng ngăn xếp `Stack` chứa cặp `(vertex, incoming_edge, copy_idx)`. Khởi tạo `Stack = [(start, na, na)]`.
  - Khi đỉnh trên đỉnh ngăn xếp $u$ còn cạnh chưa đi: chọn cạnh khả dụng nối $u \to v$ theo quy tắc ưu tiên: **(1) ưu tiên đỉnh đích $v$ có thứ tự khai báo nhỏ nhất, (2) nếu có đa cạnh hoặc cạnh nhân đôi nối cùng $v$, ưu tiên cạnh có chỉ số `e<k>` nhỏ nhất và bản sao `copy` nhỏ nhất (`1` trước `2`)**. Đánh dấu cạnh đã dùng, đẩy `(v, e, copy)` vào `Stack` (ghi vết `event = push`).
  - Khi đỉnh $u$ trên đỉnh ngăn xếp không còn cạnh chưa đi: lấy từ `Stack` ra đưa vào danh sách nghịch đảo `Walk` (ghi vết `event = pop`). Khi `Stack` rỗng, đảo ngược `Walk` được hành trình Euler hoàn chỉnh và ghi sự kiện `event = finalize`.
- **Bước 2B — Thuật toán Fleury ($O(m(n+m))$, chỉ cho vô hướng):**
  - Tại đỉnh hiện hành $u$, duyệt các cạnh còn lại liên thuộc với $u$ theo thứ tự ưu tiên `(v_index, edge_index)`:
    - Nếu $u$ chỉ còn đúng 1 cạnh duy nhất $e$: ghi vết `event = test-edge` (`is_bridge = true`, `decision = forced`) và `event = take-edge`, rồi đi qua $e$.
    - Nếu $u$ còn $\ge 2$ cạnh: kiểm tra xem xóa tạm thời $e = (u, v)$ có làm tăng số thành phần liên thông của các đỉnh còn cạnh hay không (tức $e$ có phải là cầu của phần đồ thị cạnh còn lại không).
      - Nếu $e$ là cầu (`is_bridge = true`): ghi vết `event = test-edge` với `decision = skip-bridge` và xét cạnh kế tiếp.
      - Nếu $e$ không phải cầu (`is_bridge = false`): ghi vết `event = test-edge` với `decision = take-nonbridge`, tiếp theo ghi `event = take-edge`, xóa $e$ khỏi tập cạnh còn lại và di chuyển sang $v$.
- **Bước 3 — Bài toán Người đưa thư Trung Hoa (`chinese-postman = true`):**
  - Tiền điều kiện: đồ thị vô hướng, trọng số $\ge 0$, `algorithm = hierholzer`, phần đỉnh có cạnh phải liên thông (nếu không liên thông $\implies$ `postman_status = disconnected`).
  - Tổng trọng số các cạnh ban đầu: `base_weight` $= \sum_{e \in E} w(e)$.
  - Nếu `odd_count == 0`: `postman_status = optimal`, `extra_weight = 0`, `weight = base_weight`, `matching = {}`, `duplicate_edges = {}`, chạy thẳng Hierholzer từ `start`.
  - Nếu `odd_count = k > 0` ($k$ luôn chẵn):
    - Kiểm tra $k \le \text{`odd-limit`}$ (mặc định `16`, tối đa `20`). Nếu $k > \text{`odd-limit`}$ $\implies$ `postman_status = limit-exceeded`, dừng.
    - Chạy Dijkstra từ mỗi đỉnh lẻ $u_i \in \{u_1, \dots, u_k\}$ để lấy khoảng cách ngắn nhất $d(u_i, u_j)$ và chuỗi cạnh ngắn nhất $P(u_i, u_j)$ giữa mọi cặp đỉnh lẻ ($1 \le i < j \le k$).
    - **Quy hoạch động trạng thái Bitmask ($O(2^k \cdot k)$):**
      - Với mỗi mask $M \in [1, 2^k - 1]$ có số bit 1 chẵn: gọi $i$ là chỉ số bit 1 nhỏ nhất trong $M$. Duyệt mọi bit 1 khác $j > i$ trong $M$:
        $$dp[M] = \min_{j \in M, j > i} \bigl( d(u_i, u_j) + dp[M \setminus \{i, j\}] \bigr)$$
      - Quy tắc đồng hạng: nếu hai cách ghép có tổng chi phí bằng nhau, chọn chỉ số $j$ nhỏ hơn.
    - Truy vết nghiệm tối ưu từ $dp[2^k - 1]$ được $k/2$ cặp ghép `matching` $= \{\{u_{a_1}, u_{b_1}\}, \dots\}$, tổng chi phí phụ `extra_weight` $= dp[2^k - 1]$, tổng chi phí hành trình `weight = base_weight + extra_weight`.
    - Hợp các đường đi ngắn nhất $P(u_{a_r}, u_{b_r})$ tạo thành tập cạnh nhân đôi `duplicate_edges` (mỗi cạnh trong tập này được nạp thêm bản sao `copy = 2` vào đồ thị Euler mở rộng). Ghi các sự kiện vết `event = match` (`pair`, `cost`, `duplicated_edges`), sau đó chạy Hierholzer từ `start` trên đồ thị đã nhân đôi cạnh để xuất chu trình đóng kèm thuộc tính `walk.<i>.edge`, `walk.<i>.copy` (`1` cho cạnh gốc, `2` cho lượt đi lặp), `walk.<i>.from`, `walk.<i>.to`.

---

### Task 2.5 — Đường đi/Chu trình Hamilton, Tiêu chuẩn Dirac/Ore, TSP & Đường đi Dài nhất (`src/fastgraph-algo-hamilton.sty`)

#### 1. Danh sách Hàm `expl3`
```latex
\cs_new_protected:Npn \fastgraph_hamilton_run:nn #1#2               % Entry point \GraphHamilton{G}[keys]
\cs_new_protected:Npn \__fastgraph_hamilton_check_criteria:nNN #1#2#3 % Kiểm tra Dirac (#2) & Ore (#3)
\cs_new_protected:Npn \__fastgraph_hamilton_search:n                % Quay lui nhánh cận có ngân sách search-limit
```

#### 2. Thuật toán Cốt lõi, Kiểm định Dirac/Ore & Giới hạn An toàn
- **Kiểm định Điều kiện Đủ (`check-criteria = true`):**
  - *Định lý Dirac:* `satisfies_dirac = true` nếu đồ thị vô hướng có $n \ge 3$ và bậc đơn tối thiểu $\delta_{\text{simple}}(G) \ge n/2$ (tức $2 \delta_{\text{simple}}(G) \ge n$). Ngược lại là `false` (với đồ thị có hướng trả `na`).
  - *Định lý Ore:* `satisfies_ore = true` nếu đồ thị vô hướng có $n \ge 3$ và với mọi cặp đỉnh không kề nhau $u \neq v$, $\deg_{\text{simple}}(u) + \deg_{\text{simple}}(v) \ge n$. Ngược lại là `false`.
- **Ngưỡng Giới hạn Kích thước & Ngân sách Tìm kiếm:**
  - Nếu $n > \text{`vertex-limit`}$ (mặc định `12`, tối đa `16`) $\implies$ trả ngay `status = limit-exceeded`, `optimal = false`, `path = {}`, `weight = na`.
  - Bộ đếm trạng thái `states_visited` tăng $1$ mỗi lần thử mở rộng một đỉnh mới (`event = try`). Nếu `states_visited` vượt `search-limit` (mặc định `200000`) $\implies$ dừng tìm kiếm ngay lập tức, xóa nghiệm tạm để theo đúng hợp đồng SSOT Mục 2.3.3: trả `status = limit-exceeded`, `path = {}`, `edge_ids = {}`, `weight = na`, `optimal = false`.
- **Thuật toán Quay lui Nhánh cận (Branch-and-Bound Backtracking):**
  - Nếu `start` được chỉ định: cố định $v_1 = \text{`start`}$. Nếu `start` bỏ trống:
    - Với `type = circuit`: do tính xoay vòng của chu trình, cố định $v_1$ là đỉnh đầu tiên của đồ thị để giảm hệ số nhánh $n$ lần.
    - Với `type = path` hoặc `longest-path`: thử lần lượt $v_1$ theo thứ tự khai báo đỉnh $1..n$.
  - Tại bước mở rộng từ đỉnh cuối hiện tại $u$, duyệt các láng giềng $v$ chưa có trong đường đi theo thứ tự khai báo đỉnh (nếu đa cạnh nối $u \to v$, chỉ xét cạnh có trọng số tốt nhất theo `optimize`):
    - Ghi vết `event = try` (`vertex = v`, `edge = e`, `path`, `weight`).
    - **Cắt tỉa Nhánh cận (Branch-and-Bound Pruning):** Khi `optimize = min-weight` và trọng số mọi cạnh $\ge 0$, nếu `current_weight >= best_weight` đã tìm thấy thì cắt nhánh ngay (`event = backtrack`).
    - Với `type = circuit` hoặc `path`: khi độ dài đạt $n$ đỉnh (và với `circuit` có cạnh khép kín từ $v_n \to v_1$), ghi vết `event = solution`:
      - Nếu `optimize = none`: dừng ngay tại nghiệm đầu tiên (`status = found`, `optimal = true`).
      - Nếu `optimize = min-weight` hoặc `max-weight`: cập nhật nghiệm tốt nhất và tiếp tục tìm để chứng minh tối ưu (`optimal = true` khi kết thúc không chạm `search-limit`).
    - Với `type = longest-path`: ghi nhận đường đi sơ cấp có số cạnh lớn nhất `longest_length` (và tối ưu trọng số nếu `optimize != none`).

---

### Task 2.6 — Đường đi Ngắn nhất: Dijkstra & Floyd–Warshall (`src/fastgraph-algo-path.sty`)

#### 1. Danh sách Hàm `expl3`
```latex
\cs_new_protected:Npn \fastgraph_dijkstra_run:nn #1#2               % Entry point \GraphDijkstra{G}[keys]
\cs_new_protected:Npn \fastgraph_floyd_warshall_run:nn #1#2         % Entry point \GraphFloydWarshall{G}[keys]
```

#### 2. Thuật toán Dijkstra ($O((n + m) \log n)$ trên `BigRat`)
- **Kiểm tra Tiền điều kiện:** Quét toàn bộ tập cạnh $E$. Nếu tồn tại cạnh $e$ có trọng số $w(e) < 0$ $\implies$ báo lỗi `negative-weight-dijkstra` và hủy thực thi (Fail-Before-Commit).
- **Khởi tạo (Bước 0):**
  - Với mọi đỉnh $v \in V$: `dist[v] = inf`, `prev[v] = na`, `prev_edge[v] = na`, `settled[v] = false`.
  - Gán `dist[start] = 0`, đẩy `(0, index(start), start)` vào `Min-Heap`.
  - Nếu `trace = true`: ghi dòng vết 1 (`event = init`, `fixed = na`, `distance.<v> = dist[v]`, `prev.<v> = na`). *(Lưu ý: Bước 0 của bảng vết SGK ứng với chỉ số `trace.1`, bước cố định đỉnh thứ $k$ ứng với `trace.<k+1>`).*
- **Vòng lặp Chính & Quy tắc Đồng hạng:**
  - Khi `Min-Heap` khác rỗng, lấy `(d, idx_u, u)` nhỏ nhất ra. Nếu `settled[u] == true` thì bỏ qua.
  - Đánh dấu `settled[u] = true`, nối $u$ vào `settled_order`.
  - Duyệt các cạnh $e = (u, v)$ đi ra từ $u$ theo thứ tự chỉ số cạnh `e1, e2, ...`:
    - Nếu `settled[v] == false`: tính $d_{\text{new}} = \text{`dist[u]`} + w(e)$ bằng `\fastgraph_rat_add:nn`.
    - **Quy tắc nới lỏng nghiêm ngặt (Strict Relaxation):** Chỉ cập nhật khi $d_{\text{new}} < \text{`dist[v]`}$ (`\fastgraph_rat_cmp:nn { d_new } { dist[v] } = -1`). Khi đó gán `dist[v] = d_new`, `prev[v] = u`, `prev_edge[v] = e` và đẩy `(d_new, index(v), v)` vào `Min-Heap`.
  - Nếu `trace = true`: ngay sau khi nới lỏng xong mọi cạnh từ $u$, ghi dòng vết `event = settle` (`fixed = u`, chụp toàn bộ `distance.<v>` và `prev.<v>` của mọi $v \in V$).
- **Trích xuất Đường đi & Trạng thái:**
  - Với mỗi $v \in V$: nếu `dist[v] != inf`, truy ngược `prev[v]` từ $v$ về `start` để dựng `path_to.<v>` và `edges_to.<v>`.
  - Nếu `end` được chỉ định: sao chép `dist.<end>` sang `distance`, `path_to.<end>` sang `path`, `edges_to.<end>` sang `edge_ids`. Nếu `dist.<end> == inf` $\implies$ `reachable = false`, `status = unreachable`; ngược lại `reachable = true`, `status = ok`. (Nếu `end` không chỉ định, `status = ok`, `distance = na`).

#### 3. Thuật toán Floyd–Warshall, Phát hiện Chu trình Âm & Tâm Đồ thị ($O(n^3)$ trên `BigRat`)
- **Khởi tạo Ma trận Khoảng cách $D^{(0)}$ và Đỉnh Kế tiếp $\mathrm{Next}$:**
  - $D[u][u] = 0$ (nhưng nếu có khuyên âm $e=(u,u)$ với $w(e) < 0$ thì $D[u][u] = w(e)$).
  - Với $u \neq v$: $D[u][v]$ là trọng số nhỏ nhất trong các cạnh nối trực tiếp $u \to v$ (hoặc `"inf"` nếu không có cạnh); `next_v[u][v] = v`, `next_e[u][v] = e_min`.
  - Nếu `trace = true`: ghi dòng vết `event = init` (`pivot = na`, `matrix = D^{(0)}`).
- **3 Vòng lặp Quy hoạch Động ($k = 1 \dots n$ theo thứ tự khai báo đỉnh):**
  - Với mỗi đỉnh trung gian $w_k$, duyệt mọi cặp $(u, v)$:
    - Nếu $D[u][w_k] \neq \text{`inf'}$ và $D[w_k][v] \neq \text{`inf'}$:
      - Tính $d_{\text{cand}} = D[u][w_k] + D[w_k][v]$.
      - Nếu $d_{\text{cand}} < D[u][v]$ (giảm nghiêm ngặt): cập nhật $D[u][v] = d_{\text{cand}}$, `next_v[u][v] = next_v[u][w_k]`.
  - Nếu `trace = true`: ghi dòng vết `event = pivot` (`pivot = w_k`, `matrix = D^{(k)}`).
- **Phát hiện & Lan truyền Chu trình Âm (`has_negative_cycle`):**
  - Kiểm tra đường chéo chính: nếu tồn tại đỉnh $z$ sao cho $D[z][z] < 0 \implies$ `has_negative_cycle = true`, `status = negative-cycle`.
  - Với mọi cặp $(u, v)$, nếu tồn tại đỉnh $z$ thỏa $D[z][z] < 0$, $D[u][z] \neq \text{`inf'}$ và $D[z][v] \neq \text{`inf'}$ $\implies$ gán $D[u][v] = \text{`-inf'}$, `path.<u>.<v> = na`, `edges.<u>.<v> = na`. Nếu có chu trình âm và `trace = true`, ghi dòng vết `event = mark-negative-cycle` (`pivot = na`, `matrix = D`).
- **Tính Độ lệch tâm, Bán kính, Đường kính & Tâm Đồ thị (Khi không có chu trình âm):**
  - Độ lệch tâm của đỉnh $u$: $\mathrm{ecc}(u) = \max_{v \in V} D[u][v]$.
  - Nếu đồ thị liên thông mạnh (mọi $D[u][v] \neq \text{`inf'}$):
    - `radius` $= \min_{u \in V} \mathrm{ecc}(u)$, `diameter` $= \max_{u \in V} \mathrm{ecc}(u)$, `centers` $= \{ u \in V \mid \mathrm{ecc}(u) = \text{`radius'} \}$.
  - Nếu tồn tại cặp $D[u][v] = \text{`inf'}$: `radius = inf`, `diameter = inf`, `centers = {}`.

---

### Task 2.7 — Cây Khung / Rừng Khung Nhỏ nhất: Kruskal (DSU) & Prim (Min-Heap) (`src/fastgraph-algo-mst.sty`)

#### 1. Danh sách Hàm `expl3`
```latex
\cs_new_protected:Npn \fastgraph_mst_run:nn #1#2                    % Entry point \GraphMST{G}[keys]
\cs_new_protected:Npn \__fastgraph_mst_kruskal:n #1                 % Thuật toán Kruskal + DSU
\cs_new_protected:Npn \__fastgraph_mst_prim:nn #1#2                 % Thuật toán Prim + Min-Heap từ đỉnh #2
```

#### 2. Thuật toán Cốt lõi, Quy tắc Đồng hạng & Schema Bảng vết
- **Tiền điều kiện:** Chỉ áp dụng cho đồ thị vô hướng (`directed = false`; nếu `directed = true` báo lỗi `incompatible-algorithm-option`). Nếu truyền khóa `start` khi `algorithm = kruskal` cũng báo lỗi `incompatible-algorithm-option`.
- **Trường hợp đồ thị rỗng ($n = 0$):** `status = empty`, `weight = 0`, `edge_ids = {}`, `component_count = 0`.
- **Thuật toán Kruskal ($O(m \log m)$):**
  1. Khởi tạo DSU cho $n$ đỉnh (`\fastgraph_dsu_init:n { n }`), `total_weight = 0`, `edge_ids = {}`.
  2. Sắp xếp toàn bộ $m$ cạnh theo trọng số tăng dần (khi `mode = min`) hoặc giảm dần (khi `mode = max`). **Quy tắc đồng hạng:** Nếu $w(e_a) = w(e_b)$, cạnh có chỉ số khai báo nhỏ hơn ($a < b$, tức `e<a>` trước `e<b>`) luôn đứng trước.
  3. Duyệt từng cạnh $e = (u, v)$ theo thứ tự đã sắp:
     - Chụp phân hoạch tập hợp hiện tại `sets_before`.
     - Nếu $u == v$ (khuyên): bỏ qua cạnh, giữ nguyên DSU, ghi vết `event = reject-loop` (`edge = e`, `weight = w(e)`, `sets_before`, `sets = sets_before`, `total = total_weight`).
     - Nếu $u \neq v$: gọi `\fastgraph_dsu_union:nnN { u } { v } \l_merged_bool`:
       - Nếu `\l_merged_bool == true`: kết nạp $e$ vào `edge_ids`, cộng `total_weight += w(e)`, chụp phân hoạch mới `sets`, ghi vết `event = accept` (`edge = e`, `weight = w(e)`, `sets_before`, `sets`, `total = total_weight`).
       - Nếu `\l_merged_bool == false` ($u, v$ đã cùng tập DSU): từ chối do tạo chu trình, ghi vết `event = reject-cycle` (`edge = e`, `weight = w(e)`, `sets_before`, `sets = sets_before`, `total = total_weight`).
- **Thuật toán Prim ($O(m \log n)$):**
  1. Khởi tạo tập đỉnh đã chọn $S = \{\text{`start`}\}$, `total_weight = 0`, `edge_ids = {}`. Ghi vết bước khởi đầu `event = root` (`edge = na`, `vertex = start`, `weight = 0`, `selected = {start}`, `total = 0`).
  2. Đẩy tất cả các cạnh liên thuộc với `start` (trừ khuyên) vào `Min-Heap` với khóa `(w(e), edge_index)` (đổi dấu trọng số nếu `mode = max`).
  3. Khi `Min-Heap` khác rỗng: lấy cạnh `(w, idx_e, e)` tốt nhất ra.
     - Nếu cả hai đầu mút của $e$ đều đã thuộc $S$: ghi vết `event = reject-internal` (`edge = e`, `vertex = na`, `weight = w(e)`, `selected = S`, `total = total_weight`).
     - Nếu $e$ nối $u \in S$ với $v \notin S$: kết nạp $v$ vào $S$, thêm $e$ vào `edge_ids`, cộng `total_weight += w(e)`, ghi vết `event = accept` (`edge = e`, `vertex = v`, `weight = w(e)`, `selected = S`, `total = total_weight`), rồi đẩy mọi cạnh nối từ $v$ tới các đỉnh chưa thuộc $S$ vào `Min-Heap`.
  4. Nếu `forest = true` và khi `Min-Heap` rỗng vẫn còn đỉnh chưa thuộc $S$: chọn đỉnh chưa thăm có thứ tự khai báo nhỏ nhất làm `root` cho thành phần liên thông kế tiếp và lặp lại bước 1–3.
- **Xác định `status` cuối cùng:**
  - Nếu đồ thị liên thông ($c = 1$): `status = tree`, `component_count = 1`.
  - Nếu đồ thị không liên thông ($c > 1$):
    - Khi `forest = true`: `status = forest`, `component_count = c`.
    - Khi `forest = false`: `status = disconnected`, `component_count = c` (với Kruskal lưu rừng khung tìm được nhưng báo trạng thái `disconnected`; với Prim chỉ lưu cây trên thành phần chứa `start`).

---

### Task 2.8 — Cặp ghép Cực đại Lưỡng phân, Phủ đỉnh Kőnig & Tập Chứng nhân Hall (`src/fastgraph-algo-matching.sty`)

#### 1. Danh sách Hàm `expl3`
```latex
\cs_new_protected:Npn \fastgraph_matching_run:nn #1#2               % Entry point \GraphMatching{G}[keys]
\cs_new_protected:Npn \__fastgraph_matching_kuhn_bfs:n              % Tìm cặp ghép cực đại bằng đường tăng BFS ngắn nhất
\cs_new_protected:Npn \__fastgraph_matching_konig_cover:n           % Trích xuất phủ đỉnh Kőnig & tập chứng nhân Hall S*
```

#### 2. Thuật toán Cốt lõi & Chứng minh Kőnig–Hall
- **Bước 1 — Phân hoạch Lưỡng phân $V = X \cup Y$:**
  - Nếu người dùng truyền tường minh `left = {...}` và `right = {...}`: kiểm tra $X \cap Y = \emptyset$, $X \cup Y = V$ và mọi cạnh đều nối giữa $X$ và $Y$. Nếu vi phạm $\implies$ báo lỗi `not-bipartite`.
  - Nếu không truyền `left`/`right`: kích hoạt nhóm lazy `bipartite` của `G` (2-tô màu BFS Kőnig). Nếu `is_bipartite == false` $\implies$ báo lỗi `not-bipartite`. Nếu đồ thị có dạng `preset={bipartite:m,n}`, tập $X$ mặc định là `{u1, ..., um}` và $Y$ là `{v1, ..., vn}`; với đồ thị lưỡng phân tổng quát, các đỉnh màu 1 thuộc $X$, màu 2 thuộc $Y$ (như trong Kịch bản 4 của SSOT: `X1..X4` thuộc $X$, `Y1..Y4` thuộc $Y$).
- **Bước 2 — Tìm Cặp ghép Cực đại $\nu(G)$ ($O(|V| \cdot |E|)$):**
  - Duyệt từng đỉnh $x \in X$ theo thứ tự khai báo, chạy BFS tìm đường tăng (augmenting path) có thứ tự từ điển nhỏ nhất từ $x$ sang một đỉnh tự do $y \in Y$.
  - Khi tìm thấy đường tăng $P$: đảo trạng thái ghép dọc theo $P$, tăng `size` lên 1, và nếu `trace = true` thì ghi sự kiện `event = augment-path` (`path = P`, `delta = 1`, `matching_size = size`, `flow_total = na`, `witness_set = na`).
- **Bước 3 — Dựng Phủ đỉnh Cực tiểu Kőnig $\tau(G) = \nu(G)$ & Tập Chứng nhân Hall $S^*$:**
  - Gọi $U \subseteq X$ là tập các đỉnh chưa được ghép trong $X$.
  - Từ tất cả các đỉnh trong $U$, chạy BFS theo các đường đi xen kẽ (alternating paths):
    - Đi từ $X \to Y$ qua các cạnh **không thuộc** cặp ghép $M$.
    - Đi từ $Y \to X$ qua các cạnh **thuộc** cặp ghép $M$.
  - Gọi $Z_X \subseteq X$ và $Z_Y \subseteq Y$ là tập các đỉnh thuộc $X$ và $Y$ tiếp cận được từ $U$ (kể cả bản thân $U \subseteq Z_X$).
  - **Định lý Kőnig:** Tập phủ đỉnh cực tiểu chính là `vertex_cover` $= (X \setminus Z_X) \cup Z_Y$. Theo tính chất đường xen kẽ, mọi đỉnh trong $X \setminus Z_X$ đều đã được ghép với một đỉnh không thuộc $Z_Y$, và mọi đỉnh trong $Z_Y$ đều đã được ghép với một đỉnh thuộc $Z_X \setminus U$, nên $|(X \setminus Z_X) \cup Z_Y| = |M| = \nu(G) = \tau(G)$.
  - **Định lý Hall & Tập chứng nhân vi phạm $S^*$:**
    - Nếu $|M| == |X|$ ($U = \emptyset$): Điều kiện Hall thỏa mãn (`hall_satisfied = true`, `hall_witness = {}`, `hall_defect = 0`).
    - Nếu $|M| < |X|$ ($U \neq \emptyset$): Điều kiện Hall bị vi phạm (`hall_satisfied = false`). Tập $S^* = Z_X$ có láng giềng trong $Y$ thỏa $N(Z_X) = Z_Y$, và do các đỉnh trong $Z_X \setminus U$ ghép song ánh với $Z_Y$ nên:
      $$|S^*| - |N(S^*)| = |Z_X| - |Z_Y| = |U| = |X| - \nu(G) > 0$$
      Đây chính là độ khuyết Hall cực đại (`hall_defect` $= |X| - \nu(G)$). Để tập chứng nhân $S^*$ gọn đẹp nhất cho lời giải Olympic (ví dụ trong Kịch bản 4: $S^* = \{X_1, X_2, X_3\}$ với $N(S^*) = \{Y_1, Y_2\}$ có $|S^*| - |N(S^*)| = 3 - 2 = 1$), nếu chỉ tìm chứng nhân từ một đỉnh tự do $u_0 \in U$ đầu tiên thì $Z_X(u_0)$ cho tập chứng nhân tối tiểu có độ khuyết $\ge 1$, hoặc lấy hợp các thành phần xen kẽ đạt độ khuyết cực đại `hall_defect`. Lưu `hall_witness = S*`, `hall_neighbors = N(S*)` và ghi dòng vết `event = hall-witness` (`witness_set = S*`).

---

### Task 2.9 — Luồng Cực đại – Lát cắt Cực tiểu & Định lý Menger (`src/fastgraph-algo-flow.sty`)

#### 1. Danh sách Hàm `expl3`
```latex
\cs_new_protected:Npn \fastgraph_flow_run:nn #1#2                   % Entry point \GraphFlow{G}[keys]
\cs_new_protected:Npn \__fastgraph_flow_edmonds_karp:nnn #1#2#3     % Thuật toán Edmonds-Karp trên mạng thặng dư BigRat
\cs_new_protected:Npn \__fastgraph_flow_extract_disjoint_paths:     % Phân rã luồng đơn vị thành các đường đi rời nhau Menger
```

#### 2. Thuật toán Cốt lõi cho 3 Chế độ (`max-flow`, `edge-disjoint`, `vertex-disjoint`)
- **Kiểm tra Tiền điều kiện:** `source` $\neq$ `sink`, cả hai thuộc $V$, mọi cạnh có trọng số (sức chứa) $\ge 0$.
- **Xây dựng Mạng Thặng dư (Residual Network):**
  - *Chế độ `max-flow`:* Mỗi cạnh $e = (u, v)$ có sức chứa $c(e) = w(e) \in \mathbb{Q}_{\ge 0}$ (nếu đồ thị vô hướng, mỗi cạnh vô hướng được tách thành 2 cung ngược chiều có cùng sức chứa $w(e)$).
  - *Chế độ `edge-disjoint` (Định lý Menger cạnh):* Đặt sức chứa của mọi cạnh trong mạng bằng $1$.
  - *Chế độ `vertex-disjoint` (Định lý Menger đỉnh):* Tách mỗi đỉnh trung gian $v \in V \setminus \{s, t\}$ thành hai nút $v_{\text{in}} \to v_{\text{out}}$ nối bởi một cung nội bộ có sức chứa bằng $1$; mọi cung đi vào $v$ được chuyển tới $v_{\text{in}}$, mọi cung đi ra từ $v$ xuất phát từ $v_{\text{out}}$ với sức chứa $\infty$.
- **Thuật toán Edmonds–Karp ($O(V E^2)$ trên `BigRat`):**
  - Lặp tìm đường tăng luồng ngắn nhất (ít cung nhất) từ $s$ tới $t$ bằng BFS trên mạng thặng dư (phá đồng hạng theo thứ tự khai báo đỉnh).
  - Nút cổ chai $\Delta = \min_{a \in P} c_f(a)$ được tính chính xác bằng `\fastgraph_rat_cmp:nn`. Tăng luồng dọc theo $P$ thêm $\Delta$, ghi sự kiện vết `event = augment-path` (`path = P`, `delta = \Delta`, `flow_total = current_flow`).
- **Trích xuất Lát cắt Cực tiểu (`min_cut`) & Các Đường đi Rời nhau (`disjoint_paths`):**
  - Khi không còn đường tăng luồng, gọi $S_{\text{reach}}$ là tập các nút đến được từ $s$ trong mạng thặng dư cuối cùng:
    - Với `max-flow` và `edge-disjoint`: `min_cut` là danh sách ID các cạnh gốc đi từ $S_{\text{reach}}$ sang $V \setminus S_{\text{reach}}$.
    - Với `vertex-disjoint`: `min_cut` là danh sách các đỉnh trung gian $v$ mà $v_{\text{in}} \in S_{\text{reach}}$ nhưng $v_{\text{out}} \notin S_{\text{reach}}$ (tập đỉnh phân tách tối thiểu của Menger).
  - Ghi sự kiện vết `event = min-cut` (`flow_total = max_flow`).
  - Với `edge-disjoint` và `vertex-disjoint`: phân rã luồng nguyên giá trị $k = \text{`max_flow`}$ bằng $k$ lượt tìm đường đi trên các cung có luồng $f(a) = 1$ từ $s$ tới $t$ để thu được `path_count` $= k$ và danh sách `disjoint_paths`.

---

### Task 2.10 — Tô màu Đỉnh ($\chi(G)$), Định lý 5 Màu Chuỗi Kempe & Ramsey $R(s,t)$ (`src/fastgraph-algo-coloring.sty`)

#### 1. Danh sách Hàm `expl3`
```latex
\cs_new_protected:Npn \fastgraph_coloring_run:nn #1#2               % Entry point \GraphColoring{G}[keys]
\cs_new_protected:Npn \__fastgraph_coloring_greedy:n #1             % Tô màu tham lam theo thứ tự khai báo đỉnh
\cs_new_protected:Npn \__fastgraph_coloring_dsatur:n #1             % Thuật toán Brélaz DSATUR O(n^2)
\cs_new_protected:Npn \__fastgraph_coloring_exact:n #1              % Nhánh cận Brown-Brélaz tìm sắc số chính xác \chi(G)
\cs_new_protected:Npn \__fastgraph_coloring_planar_kempe:n #1       % Thuật toán 5-màu đồ thị phẳng bằng hoán đổi Chuỗi Kempe
\cs_new_protected:Npn \__fastgraph_coloring_edge_ramsey:nnn #1#2#3  % Dò clique đơn sắc K_s (màu 1) hoặc K_t (màu 2)
```

#### 2. Thuật toán Cốt lõi cho 3 Chế độ (`vertex`, `planar-5color`, `edge-ramsey`)
- **Kiểm tra Khuyên:** Nếu `mode = vertex` hoặc `planar-5color` mà đồ thị chứa khuyên $u\text{--}u \implies$ trả `status = impossible`, `color_count = na`, `optimal = true`.
- **Chế độ 1: Tô màu Đỉnh (`mode = vertex`):**
  - *`algorithm = greedy`:* Duyệt đỉnh theo thứ tự khai báo $v_1, \dots, v_n$, gán màu nguyên dương nhỏ nhất $c \in \{1, 2, \dots\}$ chưa xuất hiện ở các láng giềng đã tô.
  - *`algorithm = dsatur` (Brélaz DSATUR):* Ở mỗi bước, trong các đỉnh chưa tô, chọn đỉnh $u$ có: **(1) bậc bão hòa `sat_deg(u)` (số màu phân biệt trong láng giềng của $u$) lớn nhất; (2) nếu hòa, chọn đỉnh có bậc tổng $\deg(u)$ lớn nhất; (3) nếu vẫn hòa, chọn đỉnh có thứ tự khai báo nhỏ nhất**. Gán màu nguyên dương nhỏ nhất hợp lệ cho $u$ (ghi vết `event = select` rồi `event = assign`). Nếu `max-colors` được đặt và `color_count > max-colors` $\implies$ trả `status = heuristic-failed`, `optimal = false`.
  - *`algorithm = exact`:* Đầu tiên chạy `dsatur` để lấy cận trên ban đầu $U = \text{`dsatur_colors`}$ và tìm một clique cơ sở (cận dưới $L$). Sau đó chạy quay lui nhánh cận (theo thứ tự DSATUR, giới hạn bởi `search-limit = 200000`) thử giảm số màu xuống $U - 1, U - 2, \dots$ (hoặc kiểm tra $\le \text{`max-colors`}$).
    - Nếu chạm `search-limit`: trả `status = limit-exceeded`, `optimal = false`.
    - Nếu `max-colors` được đặt và $\chi(G) > \text{`max-colors`}$: trả `status = impossible`, `optimal = true`.
    - Nếu tìm được nghiệm tối ưu: trả `status = colored`, `optimal = true`, `color_count` $= \chi(G)$.
- **Chế độ 2: Tô 5 Màu Đồ thị Phẳng bằng Chuỗi Kempe (`mode = planar-5color`):**
  - Kiểm tra tính phẳng (nhóm `planar`). Nếu `is_planar == false` $\implies$ báo lỗi `not-planar-operation`.
  - **Thuật toán Đệ quy 5 Màu Kempe ($O(n^2)$):**
    1. Vì đồ thị đơn phẳng luôn có đỉnh bậc $\le 5$, ở bước rút gọn: tìm đỉnh $v$ có bậc nhỏ nhất ($\deg(v) \le 5$) đẩy vào ngăn xếp khử và xóa $v$ khỏi đồ thị tạm.
    2. Lần lượt lấy từng đỉnh $v$ từ ngăn xếp khử ra để tô bằng tập màu $\{1, 2, 3, 4, 5\}$:
       - Nếu các láng giềng đã tô của $v$ dùng $\le 4$ màu: gán ngay màu nhỏ nhất còn trống trong $\{1..5\}$ cho $v$ (ghi vết `event = assign`).
       - Nếu $v$ có đúng 5 láng giềng $w_1, w_2, w_3, w_4, w_5$ (xếp theo thứ tự vòng quanh phẳng) mang đủ 5 màu đôi một khác nhau $c_1, c_2, c_3, c_4, c_5$:
         - Xét thành phần liên thông hai màu $(c_1, c_3)$ chứa $w_1$ (Chuỗi Kempe $K(w_1; c_1, c_3)$):
           - Nếu $w_3 \notin K(w_1; c_1, c_3)$: hoán đổi hai màu $c_1 \leftrightarrow c_3$ trên toàn bộ các đỉnh thuộc $K(w_1; c_1, c_3)$, giải phóng màu $c_1$ cho $v$. Ghi vết `event = kempe-swap` (`vertex = v`, `color = c_1`, `chain_colors = {c_1, c_3}`, `chain_vertices = K(w_1; c_1, c_3)`), rồi gán màu $c_1$ cho $v$ (`event = assign`).
           - Nếu $w_3 \in K(w_1; c_1, c_3)$: do tính phẳng Jordan, chuỗi $K(w_1; c_1, c_3)$ chia tách $w_2$ và $w_4$, nên chắc chắn $w_4 \notin K(w_2; c_2, c_4)$. Hoán đổi hai màu $c_2 \leftrightarrow c_4$ trên chuỗi $K(w_2; c_2, c_4)$, ghi vết `event = kempe-swap`, rồi gán màu $c_2$ cho $v$.
- **Chế độ 3: Kiểm định Clique Đơn sắc Ramsey (`mode = edge-ramsey`, `ramsey-target = {s, t}`):**
  - Phân nhóm cạnh của đồ thị theo nhãn màu cạnh (`:red` / màu thứ nhất vs `:blue` / màu thứ hai; nếu đồ thị đơn thông thường chưa gán màu cạnh thì màu 1 là cạnh của $G$ và màu 2 là cạnh của đồ thị bù $\bar{G}$).
  - Dò tìm tập đỉnh kích thước $s$ đôi một nối với nhau bằng cạnh màu 1 (clique $K_s$ màu 1) hoặc tập đỉnh kích thước $t$ đôi một nối bằng cạnh màu 2 (clique $K_t$ màu 2).
  - Nếu tìm thấy: `has_monochromatic = true`, lưu danh sách đỉnh của clique đơn sắc đầu tiên vào `mono_clique`. Ngược lại: `has_monochromatic = false`, `mono_clique = {}` (ví dụ phản ví dụ $K_5$ 2 màu không chứa $K_3$ đơn sắc chứng minh $R(3,3) > 5$).

---

### Task 2.11 — Đồ thị Cực trị (`\GraphExtremal`) & Đồ thị Giải đấu (`\GraphTournament`) (`fastgraph-algo-extremal.sty`, `fastgraph-algo-tournament.sty`)

#### 1. Danh sách Hàm `expl3`
```latex
% --- fastgraph-algo-extremal.sty ---
\cs_new_protected:Npn \fastgraph_extremal_run:nn #1#2               % Entry point \GraphExtremal{G}[keys]
\cs_new_protected:Npn \__fastgraph_extremal_bron_kerbosch:n         % Tìm max clique \omega(G) & max independent set \alpha(G)
\cs_new_protected:Npn \__fastgraph_extremal_check_forbidden:nn #1#2 % Tìm chứng cứ K3, K_r hoặc C4 & tính cận Mantel/Turán/Zarankiewicz
\cs_new_protected:Npn \__fastgraph_extremal_max_cut:n #1            % Tìm phân hoạch lát cắt cực đại V = V1 \cup V2

% --- fastgraph-algo-tournament.sty ---
\cs_new_protected:Npn \fastgraph_tournament_run:nn #1#2             % Entry point \GraphTournament{T}[keys]
\cs_new_protected:Npn \__fastgraph_tournament_landau_check:nN #1#2  % Kiểm định bất đẳng thức Landau \sum_{i=1}^k s_i >= C(k,2)
\cs_new_protected:Npn \__fastgraph_tournament_redei_camion:n #1     % Dựng đường đi Rédei & chu trình Camion
```

#### 2. Thuật toán Đồ thị Cực trị (`\GraphExtremal`)
- **Clique Cực đại $\omega(G)$ & Tập Độc lập Cực đại $\alpha(G)$ (`clique = true`):**
  - Chạy thuật toán nhánh cận Bron–Kerbosch có chọn chốt (pivoting) trên đồ thị đơn nền của $G$ (giới hạn bởi `search-limit = 200000`) để tìm clique có kích thước lớn nhất `omega` $= \omega(G)$ và tập đỉnh `max_clique` có thứ tự từ điển nhỏ nhất.
  - Chạy tương tự trên đồ thị bù $\bar{G}$ để thu được số độc lập `alpha` $= \alpha(G) = \omega(\bar{G})$ và tập đỉnh `max_independent`.
- **Kiểm tra Đồ thị Con Cấm & Các Cận Lý thuyết (`forbidden = K3 | K<r> | C4 | none`):**
  - **Cận Mantel ($K_3$-free):** `mantel_bound` $= \lfloor n^2 / 4 \rfloor$.
  - **Cận Turán ($K_{r}$-free, với $p = r - 1$ phần):** Chia $n = p \cdot q + s$ ($0 \le s < p$). Số cạnh của đồ thị Turán $T(n, p)$ là:
    $$\text{`turan_bound`} = t(n, p) = \binom{n}{2} - s \binom{q+1}{2} - (p - s) \binom{q}{2}$$
  - **Cận Zarankiewicz / Kővári–Sós–Turán ($C_4$-free):**
    $$\text{`zarankiewicz_bound`} = \left\lfloor \frac{n}{4} \left( 1 + \sqrt{4n - 3} \right) \right\rfloor$$
  - Dò đồ thị con cấm:
    - Với `K3` hoặc `K<r>`: nếu $\omega(G) \ge r \implies$ `is_forbidden_free = false`, `forbidden_witness` là tập $r$ đỉnh đầu tiên tạo thành $K_r$; ngược lại `is_forbidden_free = true`, `forbidden_witness = na`.
    - Với `C4`: duyệt các cặp đỉnh $u < v$; nếu $|N(u) \cap N(v)| \ge 2$ (lấy hai đỉnh chung nhỏ nhất $w_1, w_2$) $\implies$ `is_forbidden_free = false`, `forbidden_witness = {u, w_1, v, w_2}`; ngược lại `is_forbidden_free = true`.
- **Lát cắt Cực đại (`max-cut = true`):**
  - Với $n \le 16$: duyệt nhánh cận phân hoạch $V = V_1 \cup V_2$ (cố định $v_1 \in V_1$) để tìm chính xác `max_cut_value`, `max_cut_part1`, `max_cut_part2`. Với $n > 16$: dùng tìm kiếm cục bộ (Local Search / Flip) đẩy từng đỉnh có bậc nội bộ $> \deg(v)/2$ sang phần đối diện cho tới khi mọi đỉnh đều có bậc nội bộ $\le \lfloor \deg_{\text{in}}(v) \rfloor \le \lfloor \Delta/2 \rfloor$ (chứng minh bổ đề phân hoạch Olympic).

#### 3. Thuật toán Đồ thị Giải đấu (`\GraphTournament`)
- **Chế độ 1: Kiểm định Dãy điểm số Landau (`score-sequence = {s_1, ..., s_n}`):**
  - Sắp xếp dãy điểm không giảm $s_{(1)} \le s_{(2)} \le \dots \le s_{(n)}$.
  - **Định lý Landau:** Dãy điểm hợp lệ (`is_landau_valid = true`, `status = valid`) khi và chỉ khi:
    $$\sum_{i=1}^k s_{(i)} \ge \binom{k}{2} \quad (\forall k = 1, \dots, n-1) \quad \text{và} \quad \sum_{i=1}^n s_{(i)} = \binom{n}{2}$$
- **Chế độ 2: Phân tích Giải đấu Có hướng $T = (V, A)$:**
  - Kiểm tra điều kiện giải đấu: `directed = true` và với mọi cặp đỉnh phân biệt $u \neq v$, có đúng 1 cung nối ($u \to v$ hoặc $v \to u$). Nếu vi phạm $\implies$ báo lỗi `not-tournament`.
  - **Đếm Bộ ba Nghịch lý (`count-triples = true`):**
    - Bán bậc ra của mỗi đỉnh là $s_i = \deg^+(v_i)$. Mỗi bộ ba đỉnh không tạo thành chu trình 3 (bộ ba bắc cầu) có đúng 1 đỉnh thắng cả 2 đỉnh kia, nên số bộ ba bắc cầu là $\sum_{i=1}^n \binom{s_i}{2}$.
    - Suy ra số bộ ba nghịch lý (chu trình có hướng độ dài 3):
      $$\text{`cyclic_triples`} = \binom{n}{3} - \sum_{i=1}^n \binom{s_i}{2}$$
    - Giá trị cực đại lý thuyết (đạt được khi giải đấu chính quy hoặc gần chính quy):
      $$\text{`max_cyclic_triples`} = \begin{cases} \dfrac{n(n^2 - 1)}{24} & \text{nếu } n \text{ lẻ}, \\[6pt] \dfrac{n(n^2 - 4)}{24} & \text{nếu } n \text{ chẵn}. \end{cases}$$
  - **Tìm Tập Đỉnh King (`find-kings = true`, $O(n^3)$):**
    - Đỉnh $u$ là **King (2-King)** nếu với mọi đỉnh $v \neq u$, hoặc có cung trực tiếp $u \to v$, hoặc tồn tại đỉnh trung gian $w$ sao cho $u \to w \to v$ (tức $(A + A^2)_{uv} > 0, \forall v \neq u$). Lưu danh sách toàn bộ các đỉnh King vào `kings`.
  - **Đường đi Hamilton Có hướng Rédei & Chu trình Camion (`redei-path = true`, $O(n^2)$):**
    - *Chèn quy nạp Rédei:* Khởi tạo đường đi $P_1 = (v_1)$. Ở bước $k = 2, \dots, n$, chèn đỉnh $v_k$ vào đường đi hiện tại $P_{k-1} = (u_1 \to u_2 \to \dots \to u_{k-1})$:
      - Nếu $v_k \to u_1$: chèn $v_k$ vào đầu đường đi.
      - Ngược lại, nếu $u_{k-1} \to v_k$: chèn $v_k$ vào cuối đường đi.
      - Ngược lại, tìm chỉ số $j$ nhỏ nhất sao cho $u_j \to v_k$ và $v_k \to u_{j+1}$, rồi chèn $v_k$ vào giữa $u_j$ và $u_{j+1}$. Kết quả sau $n$ bước là `redei_path`.
    - *Chu trình Hamilton Camion:* Nếu giải đấu liên thông mạnh (hoặc kiểm tra điều kiện tổng Landau nghiêm ngặt $\sum_{i=1}^k s_{(i)} > \binom{k}{2}, \forall k < n$), mở rộng chu trình có hướng từ chu trình 3 lên $n$ đỉnh theo định lý Camion–Moon để lưu vào `camion_circuit` (nếu không liên thông mạnh, `camion_circuit = na`).

---

### Task 2.12 — Đồ thị Hình học (`\GraphFromPoints`) & Bao lồi / Thước kẹp Xoay / Jung / Reuleaux (`\GraphConvexHull`) (`src/fastgraph-geo.sty`)

#### 1. Danh sách Hàm `expl3`
```latex
\cs_new_protected:Npn \fastgraph_geo_from_points:nn #1#2            % Entry point \GraphFromPoints{G}[keys]
\cs_new_protected:Npn \fastgraph_geo_hull_run:nn #1#2               % Entry point \GraphConvexHull{H}[keys]
\cs_new_protected:Npn \__fastgraph_geo_cross_2d:nnnnnnN #1#2#3#4#5#6#7 % Tích có hướng 2D (B-A)x(C-A) chính xác trên BigRat -> #7
\cs_new_protected:Npn \__fastgraph_geo_dist_sq:nnnnN #1#2#3#4#5     % Bình phương khoảng cách (x2-x1)^2+(y2-y1)^2 trên BigRat -> #5
\cs_new_protected:Npn \__fastgraph_geo_graham_scan:                 % Thuật toán Graham Scan / Monotone Chain O(n log n)
\cs_new_protected:Npn \__fastgraph_geo_jarvis_march:                % Thuật toán gói quà Jarvis March O(nh)
\cs_new_protected:Npn \__fastgraph_geo_rotating_calipers:           % Thuật toán Thước kẹp xoay Shamos O(h)
```

#### 2. Thuật toán Cốt lõi & Hình học Chính xác trên $\mathbb{Q}$
- **Phép toán Cơ sở Không Sai số:**
  - Tích có hướng 2D của 3 điểm $A(x_A, y_A), B(x_B, y_B), C(x_C, y_C)$:
    $$\mathrm{cross}(A, B, C) = (x_B - x_A)(y_C - y_A) - (y_B - y_A)(x_C - x_A) \in \mathbb{Q}$$
    Tính hoàn toàn bằng `BigRat` (`> 0`: rẽ trái ngược chiều kim đồng hồ; `< 0`: rẽ phải; `= 0`: thẳng hàng).
  - Bình phương khoảng cách Euclid:
    $$d^2(A, B) = (x_B - x_A)^2 + (y_B - y_A)^2 \in \mathbb{Q}_{\ge 0}$$
- **Dựng Bao lồi (`\GraphConvexHull`, Graham Scan / Andrew's Monotone Chain $O(n \log n)$ & Jarvis March $O(nh)$):**
  - Chọn điểm chốt $P_0$ có tung độ $y$ nhỏ nhất (nếu hòa, chọn hoành độ $x$ nhỏ nhất; nếu trùng tọa độ thì giữ điểm có thứ tự khai báo nhỏ nhất).
  - Sắp xếp các điểm còn lại theo góc cực quanh $P_0$ hoàn toàn bằng dấu của $\mathrm{cross}(P_0, P_i, P_j)$ (không dùng hàm lượng giác `atan2` để tránh sai số dấu phẩy động). Nếu thẳng hàng với $P_0$, điểm xa $P_0$ hơn được giữ ở biên ngoài.
  - Duyệt qua các điểm đã sắp xếp, dùng ngăn xếp `HullStack`: khi $\mathrm{cross}(\text{top-1}, \text{top}, P_i) \le 0$, lấy đỉnh `top` ra (ghi vết `event = hull-pop`), sau đó đẩy $P_i$ vào (ghi vết `event = hull-push`).
  - Kết quả thu được đa giác lồi ngược chiều kim đồng hồ $H = (v_1, v_2, \dots, v_h)$ (`hull_vertices`, `hull_count` $= h$). Tính diện tích chính xác bằng công thức Shoelace (`area`) và chu vi (`perimeter`).
- **Thuật toán Thước kẹp Xoay — Rotating Calipers ($O(h)$):**
  - Với $h = 1$: `diameter_sq = 0`, `diameter = 0`, `antipodal_pairs = {}`.
  - Với $h = 2$: `diameter_sq` $= d^2(v_1, v_2)$, `diameter_pair = {v_1, v_2}`, `antipodal_pairs = {{v_1, v_2}}`.
  - Với $h \ge 3$: dùng hai con trỏ $i = 1 \dots h$ (cạnh $v_i v_{i+1}$) và con trỏ đối diện $j$:
    - Tăng $j$ (modulo $h$) chừng nào diện tích tam giác có hướng $\mathrm{cross}(v_i, v_{i+1}, v_{j+1}) > \mathrm{cross}(v_i, v_{i+1}, v_j)$.
    - Ghi nhận các cặp đối cực Antipodal $(v_i, v_j)$ và $(v_{i+1}, v_j)$ vào `antipodal_pairs` (ghi vết `event = caliper-pair` với `pair`, `dist_sq`).
    - Cặp đạt $d^2(u, v)$ lớn nhất (phá đồng hạng theo thứ tự khai báo đỉnh) được chọn làm `diameter_pair`, lưu `diameter_sq` chính xác trên `BigRat` và `diameter` $= \sqrt{\text{`diameter_sq`}}$.
- **Định lý Jung (`jung = true`), Miền Lune (`lune = true`) & Đa giác Reuleaux (`reuleaux = true`):**
  - *Hình tròn phủ nhỏ nhất (Smallest Enclosing Circle & Jung):* Tìm hình tròn nhỏ nhất chứa các đỉnh bao lồi $H$ (kiểm tra hình tròn đường kính 2 điểm đối cực hoặc hình tròn ngoại tiếp 3 đỉnh bao lồi có tâm O và bán kính $R$). Lưu tọa độ tâm `jung_center` $= (x_O, y_O)$, bán kính `jung_radius` $= R$, và cận lý thuyết Jung $R_{\text{Jung}} = D / \sqrt{3}$ (luôn thỏa $R \le D/\sqrt{3}$).
  - *Miền Trăng khuyết Lune:* Với cặp đường kính $(A, B)$ có khoảng cách $D$, lưu thông số hai hình tròn $B(A, D)$ và $B(B, D)$ để `\GraphTikzDrawHull` vẽ giao miền $\mathcal{L}(A, B)$.
  - *Hình hằng đường kính Reuleaux:* Tính chu vi theo Định lý Barbier $L = \pi D$ và diện tích tam giác Reuleaux theo Định lý Blaschke–Lebesgue $S_{\text{Reuleaux}} = \frac{1}{2}(\pi - \sqrt{3}) D^2$ vào `reuleaux_area`.
- **Dựng Đồ thị Hình học từ Tập điểm (`\GraphFromPoints`):**
  - Tự động ghim tọa độ các điểm $P/(x, y)$ làm đỉnh của đồ thị `G` với `layout = custom`.
  - Nối cạnh theo `mode`:
    - `mode = diameter`: tính $D^2 = \max_{u, v} d^2(u, v)$; nối cạnh `u--v` cho mọi cặp đạt $|d^2(u, v) - D^2| \le \text{`tol`}$.
    - `mode = unit-distance`: nối mọi cặp thỏa $|d^2(u, v) - r^2| \le \text{`tol`}$ (với $r = \text{`threshold`}$, mặc định $r = 1$).
    - `mode = threshold`: nối mọi cặp thỏa $0 < d^2(u, v) \le r^2 + \text{`tol`}$.
    - `mode = convex-hull`: chạy Graham Scan và nối chu trình các cạnh biên bao lồi.
    - `mode = triangulation`: dựng tam giác đạc phẳng không giao nhau (Delaunay / Ear+Hull Triangulation) trên tập điểm.

---

### Task 2.13 — Đa giác Nguyên $\mathbb{Z}^2$ (`\GraphLatticePolygon`) & Dãy Farey / Stern–Brocot / Frobenius (`\GraphFarey`) (`src/fastgraph-lattice.sty`)

#### 1. Danh sách Hàm `expl3`
```latex
\cs_new_protected:Npn \fastgraph_lattice_polygon_run:nn #1#2        % Entry point \GraphLatticePolygon{P}[keys]
\cs_new_protected:Npn \fastgraph_lattice_farey_run:nn #1#2          % Entry point \GraphFarey{F}[keys]
\cs_new_protected:Npn \__fastgraph_lattice_count_pick:              % Tính diện tích Shoelace 2S, điểm biên B và điểm trong I
\cs_new_protected:Npn \__fastgraph_lattice_enumerate_points:        % Quét hộp bao liệt kê tọa độ các điểm nguyên thuộc I và B
```

#### 2. Thuật toán Đa giác Nguyên Pick, Đa thức Ehrhart & Định lý Minkowski (`\GraphLatticePolygon`)
- **Đếm Điểm Nguyên trên Biên $B$ (`boundary`):**
  - Với đa giác đơn có các đỉnh nguyên $V_1(x_1, y_1), \dots, V_m(x_m, y_m)$ ($V_{m+1} = V_1$):
    $$B = \sum_{k=1}^m \gcd\bigl(|x_{k+1} - x_k|, \, |y_{k+1} - y_k|\bigr)$$
- **Tính Diện tích Chính xác $S$ (`area`) & Đếm Điểm Nguyên Phần Trong $I$ (`interior`):**
  - Hai lần diện tích có hướng theo công thức Shoelace:
    $$2S = \left| \sum_{k=1}^m (x_k y_{k+1} - x_{k+1} y_k) \right| \in \mathbb{Z}_{> 0}$$
  - Diện tích $S = \frac{2S}{2}$ (lưu dạng `BigRat`: số nguyên nếu $2S$ chẵn, hoặc phân số tối giản `p/2` nếu $2S$ lẻ).
  - **Công thức Pick:** Số điểm nguyên nằm hẳn bên trong đa giác được suy ra chính xác 100%:
    $$I = S - \frac{B}{2} + 1 = \frac{2S - B + 2}{2} \in \mathbb{Z}_{\ge 0}$$
- **Liệt kê Tọa độ Điểm Nguyên (`list-points = true`):**
  - Với mỗi cạnh $V_k V_{k+1}$ có $g_k = \gcd(|\Delta x_k|, |\Delta y_k|)$, sinh đúng $g_k$ điểm nguyên biên $(x_k + j \frac{\Delta x_k}{g_k}, y_k + j \frac{\Delta y_k}{g_k})$ ($j = 0, \dots, g_k - 1$) lưu vào `boundary_points`.
  - Quét các điểm nguyên $(x, y)$ trong hộp bao $[x_{\min}+1, x_{\max}-1] \times [y_{\min}+1, y_{\max}-1]$ bằng thuật toán tia cắt (Ray-Casting / Winding Number nguyên chính xác) để lưu các điểm nằm trong đa giác vào `interior_points` (phục vụ lệnh vẽ `\GraphTikzDrawGrid`).
- **Đa thức Ehrhart (`ehrhart = true`):**
  - Với hệ số giãn nguyên dương $t \in \mathbb{Z}_{\ge 1}$, số điểm nguyên trong đa giác giãn $tP$ là:
    $$L_P(t) = S t^2 + \frac{B}{2} t + 1, \qquad L_{P^\circ}(t) = (-1)^2 L_P(-t) = S t^2 - \frac{B}{2} t + 1$$
  - Định dạng chuỗi chuẩn hóa toán học cho `ehrhart` (ví dụ trong Kịch bản 5 với $S = 11, B/2 = 2$: `"11t^2 + 2t + 1"`) và `ehrhart_interior` (`"11t^2 - 2t + 1"`).
- **Kiểm định Định lý Lồi Minkowski (`minkowski-check = true`):**
  - Kiểm tra đa giác có lồi, đối xứng tâm qua gốc $(0,0)$ và có diện tích $S \ge 4$ hay không. Nếu có (hoặc nếu $I \ge 3$ chứa điểm nguyên $(x, y) \neq (0,0)$), gán `minkowski_holds = true` và trích xuất điểm nguyên khác gốc đầu tiên vào `minkowski_point`.

#### 3. Thuật toán Dãy Farey $F_n$, Cây Stern–Brocot & Lưới Frobenius–Sylvester (`\GraphFarey`)
- **Chế độ 1: Dãy Farey cấp $n$ (`order = <n>`):**
  - Sinh dãy Farey $F_n$ từ hai số hạng đầu $\frac{a}{b} = \frac{0}{1}, \frac{c}{d} = \frac{1}{n}$ bằng công thức truy hồi:
    $$k = \left\lfloor \frac{n + b}{d} \right\rfloor, \qquad p = k c - a, \qquad q = k d - b$$
  - Lưu danh sách phân số vào `sequence`, số lượng phân số vào `count` $= |F_n| = 1 + \sum_{m=1}^n \varphi(m)$, đồng thời kiểm chứng bất biến láng giềng $bc - ad = 1$ và diện tích tam giác cơ sở Pick bằng $1/2$.
- **Chế độ 2: Cây Stern–Brocot (`stern-brocot-depth = <d>`):**
  - Xuất phát từ biên $\frac{0}{1}$ và $\frac{1}{0}$ với gốc $\frac{1}{1}$ ở mức 1, đệ quy chèn phân số trung vị (mediant) $\frac{a+c}{b+d}$ giữa hai biên đến độ sâu $d \in [1..6]$. Đăng ký đồng thời cấu trúc đỉnh và danh sách cạnh cây `tree_edges` để vẽ trực tiếp bằng `\GraphTikzDrawTree`.
- **Chế độ 3: Đổi tiền Frobenius–Sylvester (`frobenius = {a, b}`):**
  - Kiểm tra $a, b \in \mathbb{Z}_{\ge 2}$ và $\gcd(a, b) = 1$.
  - Tính chính xác số Frobenius lớn nhất không biểu diễn được: `frobenius_number` $= g(a, b) = a b - a - b$.
  - Số lượng số nguyên không âm không biểu diễn được: `missing_count` $= N(a, b) = \frac{(a - 1)(b - 1)}{2}$.
  - Lưu kích thước lưới chữ nhật $[0, b] \times [0, a]$ và đường chéo phân chia $ax + by = ab$ để vẽ trực quan bằng `\GraphTikzDrawGrid`.

---

### Task 2.14 — Lát gạch Bảng Ô vuông Khuyết, Bất biến Caro & Căn Đơn vị Phức Klarner (`src/fastgraph-grid.sty`)

#### 1. Danh sách Hàm `expl3`
```latex
\cs_new_protected:Npn \fastgraph_grid_tile_run:nn #1#2              % Entry point \GraphGridTile{B}[keys]
\cs_new_protected:Npn \__fastgraph_grid_check_invariants:           % Kiểm tra chia hết diện tích, Caro 2 màu & căn đơn vị phức Klarner
\cs_new_protected:Npn \__fastgraph_grid_solve_domino:               % Dựng đồ thị lưới lưỡng phân & ghép cặp hoàn hảo cho Domino 1x2
```

#### 2. Thuật toán Cốt lõi & Chứng minh Bất biến
- **Bước 1 — Dựng Bảng Ô vuông Khuyết $m \times n \setminus \text{`holes`}$:**
  - Tổng số ô còn lại: `cell_count` $= m \cdot n - |\text{`holes`}|$.
  - Đếm số ô đen (`black_count`, các ô có $(r + c)$ chẵn) và số ô trắng (`white_count`, các ô có $(r + c)$ lẻ).
- **Bước 2 — Kiểm định Bất biến Đại số (`invariant`):**
  1. *Bất biến chia hết diện tích:* Nếu `cell_count` không chia hết cho diện tích viên gạch ($2$ cho `1x2`, $k$ cho `1x<k>`, $3$ cho `L-tromino`) $\implies$ `tileable = false`, `reason = area-not-divisible`.
  2. *Bất biến Tô màu Caro (`tile = 1x2` hoặc `invariant = chessboard`):* Mỗi viên Domino $1 \times 2$ luôn phủ đúng 1 ô đen và 1 ô trắng. Nếu `black_count != white_count` $\implies$ `tileable = false`, `reason = chessboard-imbalance` (ví dụ bàn cờ $8 \times 8$ khoét 2 góc `(1,1)` và `(8,8)` trong Kịch bản 5: `black_count = 30`, `white_count = 32` $\implies$ `tileable = false`).
  3. *Bất biến Căn bậc $k$ của Đơn vị — Định lý Klarner (`tile = 1x<k>` hoặc `invariant = complex-roots`):*
     - Gán cho mỗi ô $(r, c)$ còn lại trên bảng trọng số đơn thức $\omega^{(r + c - 2) \bmod k}$ (tô màu đường chéo tuần hoàn chu kỳ $k$) và kiểm tra thêm hai phép tô theo hàng $\omega^{(r-1) \bmod k}$ và theo cột $\omega^{(c-1) \bmod k}$.
     - Cộng các hệ số theo lũy thừa của $\omega$ thu được đa thức $P(\omega) = \sum_{j=0}^{k-1} c_j \omega^j$.
     - Gọi `\fastgraph_cyclotomic_reduce:nnNN { k } { c_0, ..., c_{k-1} } \l_rem_tl \l_div_bool`.
     - Nếu $P(\omega) \not\equiv 0 \pmod{\Phi_k(\omega)}$ (tức các hệ số dư khác $0$, lưu biểu thức dư chuẩn hóa vào `complex_sum`, ví dụ `"w^2 - 1"` hoặc `"1 + w"`): mỗi thanh $1 \times k$ luôn có tổng trọng số $1 + \omega + \dots + \omega^{k-1} \equiv 0 \pmod{\Phi_k(\omega)}$, nên bảng **chắc chắn không thể lát kín** (`tileable = false`, `reason = complex-invariant-failed`). Nếu chia hết thì `complex_sum = 0`.
- **Bước 3 — Tìm Phương án Lát Domino Cụ thể (`tile = 1x2`, `solve = true`):**
  - Nếu bảng vượt qua bất biến Caro (`black_count == white_count`), dựng đồ thị lưỡng phân $G_{\text{grid}} = (X_{\text{black}}, Y_{\text{white}}, E_{\text{adj}})$ trong đó hai ô còn lại có cạnh nối khi và chỉ khi chúng kề cạnh nhau ($|r_1 - r_2| + |c_1 - c_2| = 1$).
  - Chạy bộ giải cặp ghép lưỡng phân cực đại:
    - Nếu $\nu(G_{\text{grid}}) == \text{`black_count`}$: bảng lát kín được (`tileable = true`), lưu danh sách các cặp ô ghép `{(r1,c1)--(r2,c2), ...}` vào `tiling_edges` để `\GraphTikzDrawGrid` vẽ các viên Domino hoàn chỉnh.
    - Nếu $\nu(G_{\text{grid}}) < \text{`black_count`}$: bảng không lát được dù cân bằng màu Caro (`tileable = false`, `reason = hall-bottleneck`), trích xuất tập chứng nhân Hall trên lưới.

---

## Phần 4: Phase 3 — Truy xuất Dữ liệu, Trình bày Sư phạm & Khảo thí (`L5`–`L6 Text/Tables`)

### Task 3.1 — Hệ thống Truy xuất Dot-Notation (`\GraphVal`, `\GraphPrint`, `\GraphGet`) (`src/fastgraph-access.sty`, Tầng `L5`)

#### 1. Cơ chế Mở rộng Hoàn toàn (Fully Expandable) cho `\GraphVal`
`\GraphVal` phải hoạt động trơn tru bên trong `\edef\myvar{\GraphVal{G.edge_count}}`, `\fpeval{\GraphVal{algW5.triangles} + 1}` và bên trong tọa độ TikZ mà không sinh bất kỳ lệnh gán biến nào:
```latex
\NewExpandableDocumentCommand \GraphVal { g o }
  {
    \IfValueTF {#1}
      { \fastgraph_query_value:n {#1} }
      {
        \IfValueTF {#2}
          { \__fastgraph_query_value_opt:w #2 = \q_stop }
          { na }
      }
  }
```
- **Bộ tách mở rộng `[id=id.prop]` (`\__fastgraph_query_value_opt:w`):**
  - Dùng delimited macro cắt chuỗi trước dấu `=` và sau dấu `=`, trim khoảng trắng bằng `\tl_trim_spaces:n`. Nếu tên khóa là `id` và không có dấu phẩy thừa, chuyển phần giá trị `<id>.<prop>` sang `\fastgraph_query_value:n`.
- **Hàm lõi `\fastgraph_query_value:n { <id>.<prop> }`:**
  1. Tách tại dấu chấm `.` đầu tiên thành `<id>` và `<prop-path>` (ví dụ `G.deg.A` $\to$ `<id> = G`, `<prop-path> = deg.A`; `sp1.trace.2.distance.B` $\to$ `<id> = sp1`, `<prop-path> = trace.2.distance.B`).
  2. Kiểm tra `\prop_if_exist:cTF { g__fastgraph_obj_<id>_prop }`:
     - Nếu không tồn tại $\implies$ trả về chuỗi `"na"`.
     - Nếu tồn tại $\implies$ dùng `\prop_item:cn { g__fastgraph_obj_<id>_prop } { <prop-path> }`. Nếu kết quả rỗng (khóa chưa được tính lazy hoặc không tồn tại trong prop), kiểm tra cờ `\prop_if_in:cnTF`: nếu không có khóa thì mở rộng thành `"na"`.

#### 2. Bộ Định dạng Toán học Tự động của `\GraphPrint` & Gán Macro Cục bộ của `\GraphGet`
- **Luồng thực thi của `\GraphPrint{<id>.<prop>}[fmt = <format>]`:**
  1. Tách `<id>` và `<prop-path>`. Kiểm tra `<id>` tồn tại trong sổ đăng ký (nếu không $\implies$ báo lỗi `unknown-id`).
  2. **Tự động kích hoạt Lazy Cache:** Nếu `<id>` có `kind == graph`, tra bảng `\g__fastgraph_prop_lazy_group_prop` xem `<prop-path>` (hoặc tiền tố của nó như `deg.`, `adj.`, `bipartition.`, `component.`) thuộc nhóm lazy nào trong 9 nhóm (`degrees`, `connectivity`, `matrices`, `bipartite`, `tree`, `cuts`, `planar`, `kirchhoff`, `prufer`) và gọi `\fastgraph_analyze_ensure_group:nn { <id> } { <group> }`.
  3. Kiểm tra `<prop-path>` hợp lệ theo lược đồ `schema_version = 2` của `kind` tương ứng (nếu khóa lạ hoàn toàn $\implies$ báo lỗi `invalid-property-path`).
  4. Định dạng giá trị thô `<val>` theo khóa `fmt`:
     - `fmt = raw`: xuất nguyên văn chuỗi token thô `<val>`.
     - `fmt = math`: bọc trong chế độ toán `\ensuremath{...}` (chuyển `"inf"` $\to$ `\infty`, `"-inf"` $\to$ `-\infty`, `"na"` $\to$ `\text{---}`).
     - `fmt = frac`: nếu `<val>` có dạng `"p/q"` ($q > 1$), xuất `\ensuremath{\frac{p}{q}}` (hoặc `-\frac{|p|}{q}` nếu $p < 0$); nếu là số nguyên xuất `\ensuremath{p}`.
     - `fmt = dec`: chuyển phân số `"p/q"` qua `\fp_eval:n { round((p)/(q), 4) }` và thay dấu thập phân phù hợp.
     - `fmt = path`: tách danh sách đỉnh `{v_1, v_2, ..., v_k}`, tra nhãn hiển thị TeX `labels` của từng đỉnh từ đồ thị nguồn, và nối bằng `\ensuremath{\to}` (ví dụ `$A \to C \to B \to D \to E \to F$`).
     - `fmt = list`: tách danh sách phần tử, tra nhãn hiển thị và in dạng tập hợp `\{x_1, x_2, \dots, x_k\}` (hoặc `\varnothing` nếu danh sách rỗng).
     - `fmt = matrix`: định dạng mảng 2 chiều `{{...}, {...}}` thành môi trường `pmatrix` chuẩn `amsmath`.
     - `fmt = auto` *(mặc định)*: tự suy luận theo loại thuộc tính trong `Property Schema`:
       - Nếu `<val> == "true"` $\to$ `Có`; `<val> == "false"` $\to$ `Không`; `<val> == "na"` $\to$ `---`; `<val> == "inf"` $\to$ `$\infty$`; `<val> == "-inf"` $\to$ `$-\infty$`.
       - Nếu `<prop-path>` là đường đi (`path`, `path_to.<v>`, `path.<u>.<v>`, `redei_path`, `camion_circuit`, `odd_cycle`) $\to$ dùng `fmt = path`.
       - Nếu `<prop-path>` là tập hợp/danh sách đỉnh (`vertices`, `odd_vertices`, `centers`, `kings`, `bridges`, `articulation_points`, `hall_witness`, `min_cut`, `max_clique`, `hull_vertices`) $\to$ dùng `fmt = list`.
       - Nếu `<prop-path>` là phân số `"p/q"` $\to$ dùng `fmt = frac`.
- **Luồng thực thi của `\GraphGet{<id>.<prop>}[into = \macro]`:**
  1. Kiểm tra khóa `into` bắt buộc là một control sequence đơn lẻ `\macro`.
  2. Kiểm tra bảo vệ lệnh hệ thống: nếu `\cs_if_exist:NTF \macro` mà `\macro` thuộc danh sách lệnh kernel LaTeX/TeX bảo vệ $\implies$ báo lỗi `protected-macro-target`.
  3. Kích hoạt nhóm Lazy Cache nếu cần, đọc giá trị thô `<val>` và gán cục bộ `\tl_set:Nn \macro { <val> }` trong phạm vi nhóm TeX hiện hành.

#### 3. Bảng Ánh xạ Toàn bộ Cây Thuộc tính `id.prop` (`Property Schema v2`) $\leftrightarrow$ Nhóm Lazy
Mọi thuộc tính trong Bảng Tra cứu Mục 2.6 của SSOT được ánh xạ 1-1 trong `\fastgraph_access_resolve_schema:nnnNN { <kind> } { <prop-path> } { <id> } \l_lazy_group_tl \l_default_fmt_tl`:
- **`kind = graph`:**
  - *Nhóm `immediate` (sẵn có ngay khi commit):* `kind`, `schema_version`, `status`, `vertex_count`, `edge_count`, `vertices`, `edges`, `directed`, `multigraph`, `weighted`, `edge.<e>.from`, `edge.<e>.to`, `edge.<e>.weight`, `edge.<e>.color`, `coord.<v>.x`, `coord.<v>.y`, `label.<v>`.
  - *Nhóm `degrees`:* `deg.<v>`, `in_deg.<v>`, `out_deg.<v>`, `min_deg`, `max_deg`, `avg_deg`, `degree_sum`, `in_degree_sum`, `out_degree_sum`, `handshake_ok`, `odd_vertices`.
  - *Nhóm `connectivity`:* `is_connected`, `component_count`, `component.<i>`, `component_of.<v>`, `is_strongly_connected`, `strong_component_count`, `strong_component.<i>`, `strong_component_of.<v>`.
  - *Nhóm `bipartite`:* `is_bipartite`, `bipartition.<v>`, `odd_cycle`.
  - *Nhóm `tree`:* `is_tree`.
  - *Nhóm `cuts`:* `bridges`, `articulation_points`, `kappa`, `lambda`.
  - *Nhóm `planar`:* `is_planar`, `faces_count`, `kuratowski_witness`.
  - *Nhóm `kirchhoff`:* `spanning_trees`.
  - *Nhóm `prufer`:* `prufer_code`.
  - *Nhóm `matrices`:* `adj_matrix`, `weight_matrix`, `inc_matrix`, `adj.<u>.<v>`, `weight.<u>.<v>`, `inc.<v>.<e>`.
- **16 `kind` kết quả còn lại (`degree-sequence`, `algebra`, `traversal`, `euler`, `hamilton`, `dijkstra`, `floyd-warshall`, `mst`, `matching`, `flow`, `coloring`, `extremal`, `tournament`, `convex-hull`, `lattice-polygon`, `grid-tile`, `farey`, `true-false`):** Toàn bộ các trường dữ liệu đã liệt kê ở Mục 2.6 của SSOT và các trường vết `trace_enabled`, `trace_count`, `trace.<i>.<field>` đều được nạp đầy đủ 100% lúc commit kết quả (`into = <res-id>`).

---

### Task 3.2 — Driver Bảng & Lời giải Tự luận Sư phạm (`drivers/fastgraph-table-driver.sty`, Tầng `L6`)

#### 1. Danh sách Hàm `expl3` Công khai & Nội bộ
```latex
\cs_new_protected:Npn \fastgraph_table_degrees:nn #1#2              % Entry point \GraphPrintDegreeTable{G}[keys]
\cs_new_protected:Npn \fastgraph_table_matrix:nn #1#2               % Entry point \GraphPrintMatrix{id}[keys]
\cs_new_protected:Npn \fastgraph_table_trace:nn #1#2                % Entry point \GraphPrintTraceTable{res}[keys]
\cs_new_protected:Npn \fastgraph_explain_euler:nn #1#2              % Entry point \GraphExplainEuler{eu}[keys]
\cs_new_protected:Npn \fastgraph_proof_box:nn #1#2                  % Entry point \GraphPrintProofBox{res}[keys]
```

#### 2. Thiết kế Chi tiết Từng Lệnh Bảng & Lời giải
- **`\GraphPrintDegreeTable{<G>}[orientation=auto|rows|columns, handshake=true, highlight-odd=true, style=textbook|compact]`:**
  - Tự động kích hoạt nhóm lazy `degrees`.
  - Nếu `orientation = auto`: khi $n \le 8$ chọn `columns` (các đỉnh dàn theo cột ngang); khi $n > 8$ chọn `rows` (mỗi đỉnh 1 dòng dọc, nếu $n > 16$ chia đôi 2 cột song song để tiết kiệm chiều cao trang).
  - Nếu đồ thị vô hướng: hiển thị hàng `Đỉnh` và hàng `Bậc $\deg(v)$`. Nếu `highlight-odd = true`, mọi đỉnh có bậc lẻ được in đậm `\textbf{...}` kèm dấu `*` (ví dụ `\textbf{3*}`).
  - Nếu đồ thị có hướng: hiển thị 4 hàng/cột: `Đỉnh`, `Bán bậc vào $\deg^-(v)$`, `Bán bậc ra $\deg^+(v)$` và `Tổng bậc $\deg(v)$`.
  - Nếu `handshake = true`: in dòng kiểm chứng Đẳng thức bắt tay ngay dưới bảng:
    - Vô hướng: $\sum_{v \in V} \deg(v) = d_1 + d_2 + \dots + d_n = 2|E| = 2 \cdot m$ (Số đỉnh bậc lẻ là số chẵn: $k$ đỉnh).
    - Có hướng: $\sum_{v \in V} \deg^-(v) = \sum_{v \in V} \deg^+(v) = |E| = m$.
- **`\GraphPrintMatrix{<id>}[type=adj|weight|inc|laplacian|dist|power, delimiters=paren|bracket|table, labels=true, inf-symbol=\infty]`:**
  - Nếu ma trận có số hàng $n = 0$ hoặc số cột $m = 0$ (ví dụ ma trận liên thuộc `inc` của đồ thị không có cạnh): hiển thị ký hiệu kích thước `$\text{[Ma trận rỗng } n \times m\text{]}$` thay vì xuất môi trường `array` trống gây lỗi TeX.
  - Với `delimiters = paren` hoặc `bracket`:
    - Nếu `labels = false`: xuất trực tiếp môi trường `pmatrix` hoặc `bmatrix`.
    - Nếu `labels = true`: dựng bảng toán học có hàng tiêu đề trên cùng là nhãn các cột ($v_1, \dots, v_n$ hoặc $e_1, \dots, e_m$) và cột bên trái ngoài dấu ngoặc là nhãn các hàng, phần lõi bọc trong `\left( \begin{array}{...} ... \end{array} \right)` hoặc `\left[ ... \right]`.
  - Với `delimiters = table`: dựng bảng kẻ khung `tabular` có đường kẻ phân cách hàng/cột tiêu đề. Mọi giá trị `"inf"` được thay bằng `\ensuremath{<inf-symbol>}` (mặc định `\infty`), `"-inf"` thay bằng `-\infty`.
- **`\GraphPrintTraceTable{<res-id>}[from=1, to=<last>, detail=full|compact, style=textbook|compact, highlight-fixed=true, page-breaks=false]`:**
  - Kiểm tra `trace_enabled == true` (nếu `false` $\implies$ báo lỗi `trace-not-enabled`).
  - Lọc dải bước từ `from` đến `to` (mặc định `1` đến `trace_count`).
  - **Bộ dàn trang chuyên biệt cho từng `kind`:**
    1. *`kind = dijkstra` (Chuẩn bảng vết SGK Chuyên đề 11.3 — khớp 100% Bảng đối chiếu Kịch bản 1):*
       - Cột 1: `Bước` ($0, 1, 2, \dots, k-1$, với bước $0$ ứng với `trace.1` sự kiện `init`).
       - Cột 2: `Đỉnh cố định` (`---` ở bước 0; tên đỉnh `fixed` ở các bước `settle`).
       - Các cột tiếp theo: mỗi đỉnh $v \in V$ là 1 cột. Nội dung ô tại bước $s$, cột $v$:
         - Nếu `distance.<v> == inf`: in `$\infty$`.
         - Nếu $v$ là đỉnh xuất phát (`prev.<v> == na` và `distance.<v> == 0`): in `\textbf{0*}` tại bước $v$ được cố định (`fixed == v` và `highlight-fixed = true`), hoặc `0` ở các bước khác.
         - Ngược lại: in `<dist>/<prev>` (ví dụ `4/A`, `3/C`). Tại đúng bước đỉnh $v$ vừa được chọn làm `fixed`, nếu `highlight-fixed = true` thì tô đậm `\textbf{<dist>/<prev>*}` (ví dụ `\textbf{2/A*}`, `\textbf{13/E*}`). Nếu ở bước $s$, đỉnh $v$ đã được cố định ở bước trước đó ($s' < s$), trong chế độ `detail = compact` in dấu `"-"` (đã đóng), còn trong chế độ `detail = full` (mặc định SGK như Kịch bản 1) giữ hiển thị nhãn cố định `0`, `2/A`, `3/C`...
       - **Thuật toán Tự động Chia Dải Cột (Auto Column-Band Splitting khi $n > 8$):** Nếu số đỉnh $n > 8$, tự động cắt tập đỉnh $V$ thành các dải tối đa $8$ đỉnh/bảng; mỗi bảng con đều lặp lại 2 cột neo `Bước` và `Đỉnh cố định` ở bên trái để không bao giờ tràn lề ngang (`Overfull \hbox`).
    2. *`kind = mst` (Kruskal DSU & Prim — khớp 100% Kịch bản 3):*
       - Với `algorithm = kruskal`: Các cột `Bước` $\mid$ `Cạnh xét` ($e_k: u\text{--}v$) $\mid$ `Trọng số` $\mid$ `Quyết định` (`Chọn` / `Loại (chu trình)` / `Loại (khuyên)`) $\mid$ `Các tập rời nhau (DSU)` (`sets`) $\mid$ `Tổng chi phí`.
       - Với `algorithm = prim`: Các cột `Bước` $\mid$ `Đỉnh/Cạnh xét` $\mid$ `Trọng số` $\mid$ `Quyết định` $\mid$ `Tập đỉnh đã chọn` (`selected`) $\mid$ `Tổng chi phí`.
    3. *`kind = euler` (Fleury, Hierholzer & Người đưa thư — khớp 100% Kịch bản 2):*
       - Với `algorithm = fleury`: Các cột `Bước` $\mid$ `Đỉnh hiện tại` $\mid$ `Cạnh thử` $\mid$ `Kiểm tra cầu` (`Là cầu` / `Không là cầu`) $\mid$ `Quyết định` (`Bỏ qua cầu` / `Đi cạnh không cầu` / `Bắt buộc đi (cạnh cuối)`).
       - Với `algorithm = hierholzer` / `chinese-postman`: Các cột `Bước` $\mid$ `Thao tác` (`Ghép cặp đỉnh lẻ` / `Đẩy ngăn xếp` / `Kết nạp chu trình`) $\mid$ `Đỉnh / Cạnh (Bản sao)` $\mid$ `Ngăn xếp (Stack)` $\mid$ `Lộ trình tích lũy`.
    4. *Các `kind` còn lại (`traversal`, `floyd-warshall`, `hamilton`, `coloring`, `matching`, `flow`, `prufer`, `convex-hull`):* Dựng bảng vết với tiêu đề cột tiếng Việt khớp chính xác với các trường của Schema Bảng vết Mục 4.2 SSOT.
  - **Cơ chế Ngắt trang An toàn (`page-breaks = true | false`):**
    - Khi `page-breaks = false` (mặc định, an toàn tuyệt đối trong `vbox`, `minipage` và `beamer` frame): xuất khối `tabular` chuẩn.
    - Khi `page-breaks = true`: kiểm tra nếu đang ở chế độ ngoài hộp nổi (`\ifinner` là false), xuất chuỗi các khối bảng theo từng cụm 20 dòng kèm `\penalty-50` và lặp lại dòng tiêu đề cột khi sang trang mới (không phụ thuộc gói `longtable` bên ngoài).
- **`\GraphExplainEuler{<eu-id>}[show-walk=true, show-postman=auto]`:**
  - Sinh đoạn văn lập luận tự luận tiếng Việt chuẩn SGK từ dữ liệu của `<eu-id>` và đồ thị nguồn `G`:
    1. *Bước 1 (Xét tính liên thông và bậc các đỉnh):* Nêu số đỉnh $n$, số cạnh $m$, tính liên thông của phần có cạnh và liệt kê bậc của từng đỉnh (nêu rõ số đỉnh bậc lẻ `odd_count` và tập `odd_vertices`, hoặc bảng đối chiếu $\deg^+(v)$ và $\deg^-(v)$ nếu có hướng).
    2. *Bước 2 (Kết luận phân loại đồ thị gốc):*
       - `euler-circuit`: *"Vì đồ thị liên thông và tất cả các đỉnh đều có bậc chẵn nên đồ thị là đồ thị Euler (có chu trình Euler)."*
       - `euler-path`: *"Vì đồ thị liên thông và có đúng 2 đỉnh bậc lẻ là $u, v$ nên đồ thị là đồ thị nửa Euler (có đường đi Euler xuất phát từ $u$ và kết thúc tại $v$, nhưng không có chu trình Euler)."*
       - `non-eulerian`: giải thích rõ lý do theo `reason` (`disconnected` hoặc có $> 2$ đỉnh bậc lẻ).
    3. *Bước 3 (Lộ trình / Bài toán Người đưa thư):*
       - Nếu `show-walk = true` và có đường đi/chu trình: in lộ trình cụ thể bằng `\GraphPrint{<eu-id>.path}[fmt=path]` kèm thứ tự cạnh `edge_ids`.
       - Nếu `show-postman = true` (hoặc `auto` khi đối tượng được chạy với `chinese-postman = true`): trình bày lời giải Bài toán Người đưa thư Trung Hoa: nêu tổng trọng số các cạnh gốc (`base_weight`), phương án ghép cặp tối ưu các đỉnh bậc lẻ (`matching`), các cạnh được đi lặp lần 2 (`duplicate_edges`), chi phí tăng thêm (`extra_weight`), tổng chi phí hành trình khép kín nhỏ nhất (`weight = base_weight + extra_weight`) và chu trình khép kín hoàn chỉnh.
- **`\GraphPrintProofBox{<res-id>}[style=textbook|olympiad, show-formula=true, lang=vi|en]`:**
  - Tự động nhận diện `kind` của `<res-id>` để sinh khung lập luận chứng minh toán học chuẩn mực (bọc trong khung viền thuần TeX `\fbox` / `\vbox` thanh lịch, không phụ thuộc `tcolorbox`):
    1. *`kind = matching` (Định lý Hall & Kőnig):* Nếu `hall_satisfied == false`, trình bày phép chứng minh phản chứng bác bỏ cặp ghép bão hòa $X$: chỉ ra tập chứng nhân $S^* = \text{`hall_witness`}$ có $|S^*| = a$, tập láng giềng $N(S^*) = \text{`hall_neighbors`}$ có $|N(S^*)| = b < a$ (độ khuyết $a - b$), vi phạm Điều kiện Hall; đồng thời đối chiếu đẳng thức Kőnig $\nu(G) = \tau(G)$ với tập phủ đỉnh cực tiểu `vertex_cover`.
    2. *`kind = graph` hoặc phân tích phẳng (`planar`):* Trình bày kiểm chứng Công thức Euler $V - E + F = 2$ và bất đẳng thức cạnh $E \le 3V - 6$ (hoặc $E \le 2V - 4$ khi không có tam giác) cùng chứng cứ đồ thị con Kuratowski `kuratowski_witness`.
    3. *`kind = lattice-polygon` (Công thức Pick & Đa thức Ehrhart):* Trình bày phép đếm điểm nguyên biên $B = \sum \gcd(|\Delta x_i|, |\Delta y_i|)$, điểm nguyên trong $I$, thay vào Công thức Pick $S = I + \frac{B}{2} - 1$, và suy ra Đa thức Ehrhart $L_P(t) = S t^2 + \frac{B}{2} t + 1$ cùng đối xứng Ehrhart–Macdonald $L_{P^\circ}(t) = (-1)^2 L_P(-t)$.
    4. *`kind = grid-tile` (Bất biến Tô màu Caro & Căn Đơn vị Phức Klarner):*
       - Với bất biến Caro: trình bày phép tô màu bàn cờ đen–trắng, chỉ ra số ô đen (`black_count`) $\neq$ số ô trắng (`white_count`), trong khi mỗi viên Domino $1 \times 2$ luôn phủ đúng 1 ô đen và 1 ô trắng $\implies$ không tồn tại cách lát.
       - Với bất biến Klarner (`1x<k>`): trình bày phép gán trọng số căn bậc $k$ của đơn vị $\omega^{(r+c-2)\bmod k}$ trong vòng $\mathbb{Z}[\omega]/(\Phi_k(\omega))$, chỉ ra tổng trọng số bảng khuyết $P(\omega) \equiv \text{`complex_sum`} \not\equiv 0 \pmod{\Phi_k(\omega)}$, suy ra không thể lát kín bằng các thanh $1 \times k$.
    5. *`kind = extremal` (Cực trị Mantel / Turán / Zarankiewicz):* Đối chiếu số cạnh $|E|$ với cận lý thuyết `mantel_bound` / `turan_bound` / `zarankiewicz_bound`, chỉ số clique $\omega(G)$ và chứng cứ đồ thị con cấm `forbidden_witness`.

---

### Task 3.3 — Động cơ Khảo thí Tự động THPT 2025+ (`drivers/fastgraph-exam.sty`, Tầng `L6`)

#### 1. Danh sách Hàm `expl3`
```latex
\cs_new_protected:Npn \fastgraph_exam_build_true_false:nn #1#2      % Entry point \GraphBuildTrueFalse{G}[result=..., seed=..., into=tf]
\cs_new_protected:Npn \fastgraph_exam_print_true_false:nn #1#2      % Entry point \GraphPrintTrueFalseItems{tf}[mode=..., layout=...]
\cs_new_protected:Npn \fastgraph_exam_format_short_answer:nn #1#2   % Entry point \GraphFormatShortAnswer{id.prop}[...]
```

#### 2. Thuật toán Sinh 4 Mệnh đề Đúng/Sai Phân hóa 4 Mức (`\GraphBuildTrueFalse`)
- **Kiểm tra Tiền điều kiện Chặt (Fail-Before-Commit):**
  - Kiểm tra đồ thị `G` tồn tại và `kind == graph`. Nếu truyền khóa `result = <res-id>`, kiểm tra `<res-id>` tồn tại, gắn đúng với `G` (`graph_uid` khớp), và trạng thái `status` của `<res-id>` **tuyệt đối không phải là trạng thái chưa hoàn tất** (`limit-exceeded`, `heuristic-failed`). Nếu `<res-id>` có `status` là `limit-exceeded` hoặc `heuristic-failed` $\implies$ báo lỗi `insufficient-tf-candidates` ngay lập tức để không bao giờ sinh câu hỏi từ nghiệm tạm chưa được chứng minh tối ưu.
- **Cơ chế Xây dựng Ngân hàng Ứng viên Có Kiểm chứng Toán học ở 4 Mức độ (`NB`, `TH`, `VD`, `VDC`):**
  - Tự động kích hoạt các nhóm phân tích chính xác trên `G` (`degrees`, `connectivity`, `bipartite`, `tree`, `cuts`, `kirchhoff`).
  - Tại mỗi mức $i \in \{1 (\text{`NB`}), 2 (\text{`TH`}), 3 (\text{`VD`}), 4 (\text{`VDC`})\}$, động cơ sinh danh sách các ứng viên mệnh đề $(T_{i,0}, \dots, T_{i,k_i-1})$, mỗi ứng viên gồm: `level`, `template` (mã mẫu), `statement` (văn bản mệnh đề tiếng Việt), `answer` (`true` hoặc `false`), và `explanation` (chứng cứ toán học giải thích chi tiết vì sao Đúng hoặc vì sao Sai).
  - **Quy tắc Lựa chọn Tất định theo `seed`:**
    - Chỉ số ứng viên được chọn ở mức $i$ ($i = 1, 2, 3, 4$) được tính theo đúng công thức Mục 2.7.6 của SSOT:
      $$\mathrm{idx}_i = (\text{`seed`} + i - 1) \bmod k_i$$
    - Quyết định sinh biến thể Đúng hay biến thể Sai cho mẫu được chọn dựa trên bit kiểm soát tất định từ `seed` và $i$: `is_true = ((seed + 3*i) mod 2 == 0)`, đảm bảo trong 4 ý a), b), c), d) luôn có cả mệnh đề Đúng lẫn mệnh đề Sai được kiểm chứng 100% bằng số học `BigRat`:
      - **Mức 1 (`NB` — Nhận biết):**
        - *Mẫu `nb-vertex-edge`:* Số đỉnh $n$ và số cạnh $m$ của đồ thị (biến thể Sai cộng/trừ $1$ hoặc $2$ vào số cạnh $m$, kiểm chứng $m_{\text{fake}} \neq m$).
        - *Mẫu `nb-vertex-degree`:* Bậc của đỉnh cụ thể $v_1$ hoặc đỉnh có bậc lớn nhất $\Delta(G)$ (biến thể Sai lệch $+1$, kiểm chứng $\deg(v)_{\text{fake}} \neq \deg(v)$).
      - **Mức 2 (`TH` — Thông hiểu):**
        - *Mẫu `th-handshake-odd`:* Tổng bậc của tất cả các đỉnh bằng $2m$ và số lượng đỉnh bậc lẻ của đồ thị (biến thể Sai đổi số lượng đỉnh bậc lẻ).
        - *Mẫu `th-connectivity-bipartite`:* Số thành phần liên thông và tính chất lưỡng phân của đồ thị.
      - **Mức 3 (`VD` — Vận dụng):**
        - *Mẫu `vd-result-path-weight`:* (Khi có `result` là `dijkstra`, `mst`, `euler`, `hamilton`, `flow`, `matching`) Độ dài đường đi ngắn nhất từ `start` đến đỉnh trung gian/đích, hoặc trọng số cây khung/cặp ghép, hoặc phân loại điều kiện tồn tại đường đi/chu trình Euler.
        - *Mẫu `vd-euler-tree-condition`:* Kiểm tra điều kiện đồ thị Euler / nửa Euler hoặc tính chất cây của đồ thị.
      - **Mức 4 (`VDC` — Vận dụng cao):**
        - *Mẫu `vdc-optimal-route-bridge`:* Tính tối ưu toàn cục của lộ trình ngắn nhất / chi phí Người đưa thư Trung Hoa / cây khung nhỏ nhất khi thay đổi hoặc xóa một cạnh cầu/cạnh trên đường đi tối ưu, hoặc số cây khung Kirchhoff $\tau(G) = \det(L_{nn})$, hoặc diện tích đa giác nguyên theo Công thức Pick.

#### 3. Chế độ In 3 Bản (`\GraphPrintTrueFalseItems`) & Chống Rò rỉ Đáp án Tuyệt đối
- **`mode = student` (Bản đề thi cho học sinh):**
  - Chỉ in 4 mệnh đề `a)`, `b)`, `c)`, `d)` (hỗ trợ `layout = 1col` hoặc `2col`).
  - **Cam kết bảo mật:** Tuyệt đối không đọc hay xuất trường `item.<i>.answer`, `item.<i>.explanation`, và bất kể khóa `show-levels` là gì cũng ẩn hoàn toàn nhãn `[NB]`, `[TH]`, `[VD]`, `[VDC]` khi `mode = student`.
- **`mode = key` (Bảng đáp án chấm nhanh):**
  - In `a) Đúng` / `a) Sai`, `b) ...`, `c) ...`, `d) ...` (nếu `show-levels = true` thì kèm nhãn `[NB]`, `[TH]`, `[VD]`, `[VDC]`).
- **`mode = solution` (Bản lời giải chi tiết cho giáo viên):**
  - In từng ý `a)` đến `d)` kèm nhãn mức độ (khi `show-levels = true`), kết luận **Đúng** / **Sai** in đậm, và đoạn giải thích chứng cứ toán học chi tiết (`item.<i>.explanation`).

#### 4. Bộ Chuẩn hóa Đáp án Trả lời Ngắn $\le 4$ Ký tự (`\GraphFormatShortAnswer`)
Phiếu trả lời trắc nghiệm THPT 2025+ Phần III quy định mỗi câu trả lời ngắn chỉ có **tối đa 4 ô ký tự**, trong đó dấu trừ `-` và dấu phẩy thập phân `,` (hoặc `.`) mỗi dấu chiếm **1 ô riêng biệt**:
- **Thuật toán Chuẩn hóa & Kiểm tra Tràn Ô (`\fastgraph_exam_format_short_answer:nn`):**
  1. Lấy giá trị hữu tỉ nguồn `<rat>` (từ đường dẫn `<id>.<prop>` hoặc từ khóa `value = <rat>`).
  2. Nếu `<rat>` không phải số hữu hạn (`"inf"`, `"-inf"`, `"na"` hoặc chuỗi không phải số) $\implies$ báo lỗi `short-answer-overflow` và dừng ngay (không chạm vào macro `into`).
  3. Phân tích `<rat>` thành phân số tối giản $p / q$ với $q > 0, \gcd(|p|, q) = 1$:
     - **Khi `decimals = auto` (mặc định):**
       - Kiểm tra xem $p / q$ có phải là số thập phân hữu hạn hay không: rút hết mọi thừa số $2$ và $5$ khỏi mẫu số $q$ ($q = 2^a \cdot 5^b \cdot q_{\text{rem}}$).
       - Nếu $q_{\text{rem}} > 1$ (số thập phân tuần hoàn vô hạn, ví dụ `1/3`, `2/7` mà người dùng không chỉ định số chữ số làm tròn `decimals = 0..3`) $\implies$ **Báo lỗi** `short-answer-overflow` theo đúng quy tắc Mục 2.7.8 của SSOT.
       - Nếu $q_{\text{rem}} == 1$: số chữ số thập phân chính xác cần dùng là $d = \max(a, b)$. Nếu $d > 3 \implies$ chuỗi chắc chắn dài $\ge 5$ ký tự (`0,xxx...`) $\implies$ báo lỗi `short-answer-overflow`.
     - **Khi `decimals = d` ($d \in \{0, 1, 2, 3\}$):**
       - Thực hiện quy tắc **Làm tròn nửa đơn vị ra xa 0 (Round Half Away From Zero)** hoàn toàn bằng số học nguyên `BigInt`:
         $$\text{sign} = \mathrm{sgn}(p), \qquad M = \left\lfloor \frac{|p| \cdot 10^d + \lfloor q / 2 \rfloor}{q} \right\rfloor$$
         (Chính xác hơn: tính thương và số dư của $2 \cdot |p| \cdot 10^d$ chia cho $q$; nếu thương lẻ thì cộng 1 rồi chia 2 để đạt chuẩn half-away-from-zero tuyệt đối cho cả $q$ lẻ lẫn $q$ chẵn).
       - Cắt bỏ các chữ số `0` vô nghĩa ở tận cùng phần thập phân nếu `decimals = auto`; giữ đúng $d$ chữ số thập phân nếu người dùng chỉ định tường minh `decimals = d` ($d \in \{0,1,2,3\}$) hoặc rút gọn để vừa khít 4 ô theo chuẩn phiếu thi.
  4. **Chuẩn hóa `-0` thành `0`:** Nếu toàn bộ các chữ số của kết quả sau làm tròn đều bằng $0 \implies$ bỏ dấu âm `-`, xuất chuỗi `"0"`.
  5. **Gắn dấu thập phân (`decimal-mark = comma | dot`, mặc định `comma`):**
     - Ghép dấu `-` (nếu âm), phần nguyên, dấu `,` (hoặc `.`) và phần thập phân thành chuỗi ASCII `<formatted-str>`.
  6. **Kiểm tra Chặt Giới hạn 4 Ô Ký tự:**
     - Đếm tổng số ký tự ASCII của `<formatted-str>`: `len = \str_count:N \l_formatted_str` (mỗi chữ số `0..9`, dấu `-` và dấu `,`/`.` đều tính là $1$).
     - Nếu `len > 4` (ví dụ `12345` có 5 ô, `-12,3` có 5 ô, `12,34` có 5 ô) $\implies$ **Báo lỗi** `short-answer-overflow` và tuyệt đối không ghi đè macro `into`.
     - Nếu `len <= 4`: nếu có khóa `into = \macro` thì gán `\tl_set:NV \macro \l_formatted_str`; nếu không có khóa `into` thì in trực tiếp `<formatted-str>` ra luồng văn bản (như trong dòng `\fbox{\textbf{\GraphFormatShortAnswer{sp1.distance}}}` của Kịch bản 1).

---

## Phần 5: Phase 4 — Động cơ Đồ họa TikZ, Bố cục Tự động & Theme Engine (`L6 Graphics`)

### Task 4.1 — Smart Context, Tự Dàn trang (`Auto-Layout`) & Co giãn Khung nhìn (`src/fastgraph-services.sty` & `drivers/fastgraph-tikz-driver.sty`)

#### 1. Cơ chế Nhận diện Ngữ cảnh Tự động (`Smart Context`: `context = auto | standalone | embedded`)
Trong `drivers/fastgraph-tikz-driver.sty`, hàm `\__fastgraph_tikz_with_context:nn { <context-mode> } { <tikz-body> }` quyết định cách bao bọc mã vẽ:
- Kiểm tra ngữ cảnh TikZ hiện hành qua điều kiện chuẩn của PGF: `\cs_if_exist:NTF \pgfinterruptpicture` kết hợp kiểm tra `\tikz@picture` (hoặc cờ `\ifpgfpicture`):
  - Nếu `context = standalone` (hoặc `context = auto` và đang ở **ngoài** `tikzpicture`):
    - Tự động mở `\begin{tikzpicture}[<resolved-canvas-style>, scale=<auto-scale>]`, thực thi `<tikz-body>` (kèm vẽ nền `canvas` nếu theme có màu nền như `modern-color` `#FAFBFD` hoặc `blueprint-dark` `#0F172A`), và đóng `\end{tikzpicture}`.
  - Nếu `context = embedded` (hoặc `context = auto` và đang ở **bên trong** một `tikzpicture` có sẵn, như trong Kịch bản 3 `\begin{tikzpicture} \GraphTikzDraw{Grid}[...] \end{tikzpicture}` hoặc khi ghép bộ 3 lệnh `\GraphTikzEdges`, `\GraphTikzHighlightPath`, `\GraphTikzVertices`):
    - Không mở `tikzpicture` lồng nhau; chỉ mở `\begin{scope}[<resolved-local-style>]` và đóng `\end{scope}` trên cùng hệ tọa độ của `tikzpicture` cha.

#### 2. Thuật toán Tự Dàn trang 8 Chế độ (`layout` trong `src/fastgraph-services.sty`)
Khi đồ thị được khởi tạo qua `\GraphNew`, các đỉnh chưa có tọa độ ghim cố định (`pinned == false`) được gán tọa độ $(x_v, y_v)$ (đơn vị cơ sở `cm`, trục $y$ hướng lên) theo khóa `layout`:
1. **`layout = custom`:** Giữ nguyên 100% tọa độ người dùng đã nhập (đỉnh nào thiếu tọa độ gán mặc định $(0,0)$).
2. **`layout = circle` / `polygon`:** Với $n$ đỉnh, đặt đỉnh thứ $k$ ($k = 1 \dots n$) trên đường tròn bán kính $R = \text{`radius`}$ (mặc định `2.5cm`) theo chiều kim đồng hồ bắt đầu từ đỉnh cao nhất $90^\circ$:
   $$\theta_k = 90^\circ - \frac{360^\circ \cdot (k - 1)}{n}, \qquad x_k = R \cos \theta_k, \qquad y_k = R \sin \theta_k$$
   - Riêng với `preset = wheel:n`: $n-1$ đỉnh đầu nằm trên đường tròn bán kính $R$, đỉnh tâm thứ $n$ đặt tại $(0, 0)$.
   - Riêng với `preset = petersen`: vòng ngoài `v1..v5` ở bán kính $R$, sao trong `u1..u5` ở bán kính $0.5 R$.
   - Riêng với `preset = windmill:k`: đỉnh tâm `c` tại $(0,0)$, $k$ cặp cánh quạt đối xứng trên đường tròn bán kính $R$.
3. **`layout = grid`:** Xếp các đỉnh theo lưới hàng $\times$ cột với khoảng cách bước `s = spacing` (mặc định `1.5cm`): $x_{r,c} = (c - 1) s, \, y_{r,c} = -(r - 1) s$.
4. **`layout = bipartite`:** Chia đỉnh thành 2 cột dọc (hoặc 2 hàng ngang): tập $X$ ở hoành độ $x = 0$, tập $Y$ ở hoành độ $x = 2 \cdot \text{`spacing`}$; tung độ mỗi bên căn giữa đối xứng với bước `spacing`.
5. **`layout = tree`:** Chạy thuật toán đặt tọa độ cây phân tầng Reingold–Tilford thu gọn từ gốc `root` (mặc định đỉnh đầu tiên hoặc tâm cây): mỗi mức sâu cách nhau `level-sep`, các nút lá cách nhau `sibling-sep`, nút cha có hoành độ bằng trung bình cộng hoành độ các nút con.
6. **`layout = planar`:** Đặt chu trình mặt ngoài thành đa giác lồi đều trên đường tròn bán kính $R$, sau đó giải hệ phương trình tâm trọng lực Tutte (Barycentric Embedding: mỗi đỉnh trong nằm tại trung bình cộng tọa độ các láng giềng) để các cạnh phẳng không cắt nhau.
7. **`layout = spring`:** Chạy 40 vòng lặp lực đẩy–hút Fruchterman–Reingold tất định (khởi tạo vị trí ban đầu trên đường tròn lệch nhẹ theo `seed`), giữ cố định mọi đỉnh có `pinned == true`.
8. **`layout = auto` *(mặc định)*:**
   - Nếu mọi đỉnh đã được người dùng nhập tọa độ `A/(x,y)` $\implies$ chọn `custom`.
   - Nếu đồ thị được tạo từ `preset` $\implies$ chọn bố cục tự nhiên của preset (`grid` cho `grid:<r>x<c>`, `bipartite` cho `bipartite:m,n`, `circle` cho `complete`, `cycle`, `wheel`, `turan`, `regular`, `petersen`, `windmill`, `tournament`, `path` dàn ngang).
   - Nếu đồ thị là cây (`is_tree == true`) $\implies$ chọn `tree`.
   - Nếu đồ thị lưỡng phân (`is_bipartite == true`) $\implies$ chọn `bipartite`.
   - Ngược lại $\implies$ chọn `circle` (khi $n \le 10$) hoặc `spring` (khi $n > 10$).

#### 3. Co giãn Khung nhìn Tự động (`Auto-Viewport Scaling`) & Chống Đè Nhãn
- **Chống lỗi `! Dimension too large` của TeX:**
  - Trước khi vẽ, tính hộp bao tọa độ $[x_{\min}, x_{\max}] \times [y_{\min}, y_{\max}]$ của toàn bộ các đỉnh/điểm.
  - Mở rộng biên an toàn $\Delta_{\text{pad}} = 1.2\text{ cm}$ cho bán kính nút đỉnh, khuyên và nhãn.
  - Nếu $\max(x_{\max} - x_{\min}, y_{\max} - y_{\min}) > 14\text{ cm}$ (hoặc vượt giá trị khóa `width`), tự động nhân hệ số co giãn $s_{\text{auto}} = \min\bigl(1.0, \frac{\text{target\_width}}{x_{\max} - x_{\min} + 2\Delta_{\text{pad}}}\bigr)$ vào tọa độ để hình vẽ luôn nằm gọn trong trang in và không bao giờ vượt giới hạn `16383.99999pt` của PGF.
- **Thuật toán Đặt Nhãn Trọng số (`halo`) & Nhãn Bậc Đỉnh Không Đè Nét:**
  - Nhãn trọng số cạnh được đặt tại điểm giữa của đường cong cạnh (với vị trí `pos = 0.5`) kèm lớp nền che nét (`halo`: `fill=<canvas-bg>, inner sep=1.5pt, rounded corners=1pt`) để con số luôn rõ nét ngay cả khi nằm đè lên cạnh.
  - Nhãn bậc đỉnh (`show-degrees = true`) hoặc nhãn tạm thời `(d, prev)` của `\GraphTikzDrawStep` được đặt dọc theo **tia phân giác ngoài** (hướng ngược với trung bình cộng các vector cạnh liên thuộc tại đỉnh $v$) ở khoảng cách $\frac{1}{2}\text{`vertex-size`} + 3.5\text{ mm}$, đảm bảo không đè lên bất kỳ cạnh nào đi vào $v$.

---

### Task 4.2 — Theme Engine 3 Tầng & 5 Preset Dựng sẵn (`drivers/fastgraph-tikz-themes.code.tex`)

#### 1. Cấu trúc Lưu trữ & Thứ tự Ưu tiên Phân giải 3 Tầng
Theo Mục 2.8 của SSOT, mỗi chủ đề hoặc kiểu vẽ quản lý 6 vai trò (Role Styles):
1. `vertex-style` (nút đỉnh cơ bản)
2. `edge-style` (cạnh/cung cơ bản)
3. `highlight-style` (cạnh/đỉnh trên đường đi, cây khung, cặp ghép, luồng được tô sáng)
4. `weight-style` (nhãn trọng số trên cạnh)
5. `bridge-style` (cạnh cầu khi bật `show-bridges = true`)
6. `canvas-style` (nền khung vẽ và thiết lập phông chữ/mũi tên chung)

**Cấu trúc biến `expl3` tuân thủ Phạm vi Nhóm TeX (TeX Group Scoping):**
- Các biến cấu hình hiện hành của Tầng 2 (`\GraphTikzSet`) được lưu bằng biến cục bộ (`\l__fastgraph_tikz_current_theme_tl` và 6 biến `\l__fastgraph_tikz_tii_<role>_tl`) để khi người dùng gọi `\GraphTikzSet[...]` bên trong một nhóm `{ ... }` hoặc môi trường `tikzpicture`, hiệu lực tự động hoàn nguyên khi thoát nhóm.
- Các kiểu cá nhân có tên đăng ký qua `\GraphTikzDefineStyle{<Name>}[...]` được lưu toàn cục trong `\g__fastgraph_tikz_styles_prop` (kiểm tra cấm trùng tên với 5 preset chuẩn hoặc style đã tồn tại $\implies$ báo lỗi `duplicate-id`).
- **Hàm phân giải hợp nhất 3 tầng (`\__fastgraph_tikz_resolve_styles:n`):**
  $$\text{Style cuối cùng của vai trò } R = \text{Base Preset (Tầng 1)} \oplus \text{Named Style / \texttt{\textbackslash GraphTikzSet} (Tầng 2)} \oplus \text{Local Call Override (Tầng 3)}$$

#### 2. Bảng Thông số TikZ Chi tiết của 5 Preset Dựng sẵn

| Preset (`theme`) | `canvas-style` & Màu nền | `vertex-style` | `edge-style` | `highlight-style` & `bridge-style` | `weight-style` & Bảng màu Tô Đỉnh (`coloring`) |
|---|---|---|---|---|---|
| **`sgk-vietnam`** *(Mặc định)* | Nền trắng `#FFFFFF`, `>=Stealth[length=2.4mm, width=1.6mm]`, `font=\small` | `circle, draw=black!85!blue, fill=white, line width=0.9pt, minimum size=6.5mm, inner sep=1pt` | `draw=black!85!blue, line width=0.9pt` | **Highlight:** `draw=red!80!black, line width=1.6pt`; **Bridge:** `draw=orange!85!black, line width=1.2pt, densely dashed` | `fill=white, inner sep=1.2pt, font=\footnotesize`. Bảng màu đỉnh: Đỏ nhạt, Xanh lam nhạt, Lục nhạt, Vàng cam, Tím nhạt. |
| **`exam-bw`** *(In photocopy)* | Nền trắng `#FFFFFF`, đen trắng 100%, không dùng sắc độ xám nhạt dễ mất nét | `circle, draw=black, fill=white, line width=1.0pt, minimum size=6.5mm, inner sep=1pt, font=\small\bfseries` | `draw=black, line width=0.85pt` | **Highlight:** `draw=black, line width=1.9pt` (kèm tùy chọn `double`); **Bridge:** `draw=black, line width=1.2pt, dashed` | `fill=white, inner sep=1.2pt, font=\footnotesize\bfseries`. Tô màu đỉnh bằng kiểu viền (`solid`, `dashed`, `double`, `dotted`) kèm chỉ số nhóm `[1], [2], ...`. |
| **`modern-color`** | Nền kem `#FAFBFD`, bo góc khung `rounded corners=3pt` | `circle, draw={rgb,255:red,67;green,56;blue,202}, fill=white, line width=1.0pt, minimum size=6.8mm` (Indigo `#4338CA`) | `draw={rgb,255:red,100;green,116;blue,139}, line width=0.9pt` (Slate `#64748B`) | **Highlight:** `draw={rgb,255:red,217;green,119;blue,6}, line width=1.8pt` (Amber `#D97706`); **Bridge:** Teal `#0D9488`, `1.3pt, densely dashed` | `fill={rgb,255:red,250;green,251;blue,253}, rounded corners=1.5pt, inner sep=1.5pt, font=\footnotesize`. |
| **`beamer-slide`** | Nền trong suốt, `font=\normalsize\bfseries`, mũi tên lớn `3.0mm` | `circle, draw=blue!75!black, fill=blue!6, line width=1.3pt, minimum size=7.5mm, inner sep=1.5pt` | `draw=black!80, line width=1.3pt` | **Highlight:** `draw=red!90!black, line width=2.2pt`; **Bridge:** `draw=purple!85!black, line width=1.6pt, dashed` | `fill=white, inner sep=1.8pt, font=\normalsize\bfseries`. Hộp bao cố định tuyệt đối qua mọi slide overlay. |
| **`blueprint-dark`** | Nền xanh đậm `#0F172A` (`{rgb,255:red,15;green,23;blue,42}`), chữ trắng | `circle, draw={rgb,255:red,56;green,189;blue,248}, fill={rgb,255:red,30;green,41;blue,59}, text=white, line width=1.0pt, minimum size=6.8mm` | `draw={rgb,255:red,148;green,163;blue,184}, line width=0.95pt` | **Highlight:** `draw={rgb,255:red,250;green,204;blue,21}, line width=1.9pt` (`#FACC15`); **Bridge:** `#F472B6`, `1.3pt, dashed` | `fill={rgb,255:red,15;green,23;blue,42}, text=white, inner sep=1.5pt, font=\footnotesize`. |

---

### Task 4.3 — Chi tiết 11 Lệnh Vẽ Đồ họa TikZ & Chế độ Trình chiếu Beamer (`drivers/fastgraph-tikz-driver.sty`)

#### 1. Danh sách Hàm `expl3` Công khai & Nội bộ
```latex
\cs_new_protected:Npn \fastgraph_tikz_set:n #1                      % Entry point \GraphTikzSet[...]
\cs_new_protected:Npn \fastgraph_tikz_style_define:nn #1#2          % Entry point \GraphTikzDefineStyle{Name}[...]
\cs_new_protected:Npn \fastgraph_tikz_draw:nn #1#2                  % Entry point \GraphTikzDraw{G}[...]
\cs_new_protected:Npn \fastgraph_tikz_edges:nn #1#2                 % Entry point \GraphTikzEdges{G}[...]
\cs_new_protected:Npn \fastgraph_tikz_vertices:nn #1#2              % Entry point \GraphTikzVertices{G}[...]
\cs_new_protected:Npn \fastgraph_tikz_highlight:nn #1#2             % Entry point \GraphTikzHighlightPath{G}[...]
\cs_new_protected:Npn \fastgraph_tikz_draw_step:nn #1#2             % Entry point \GraphTikzDrawStep{G}[...]
\cs_new_protected:Npn \fastgraph_tikz_draw_tree:nn #1#2             % Entry point \GraphTikzDrawTree{T}[...]
\cs_new_protected:Npn \fastgraph_tikz_draw_hull:nn #1#2             % Entry point \GraphTikzDrawHull{H}[...]
\cs_new_protected:Npn \fastgraph_tikz_draw_grid:nn #1#2             % Entry point \GraphTikzDrawGrid{id}[...]
\cs_new_protected:Npn \fastgraph_tikz_export_coords:nn #1#2         % Entry point \GraphTikzExportCoords{G}[...]
```

#### 2. Thuật toán Vẽ Hình học Đặc thù cho Từng Lệnh
1. **Tự động Tách Đa cạnh Song song, Cung Ngược chiều & Khuyên (`edge-bend = auto`):**
   - Trước khi vẽ lớp cạnh của đồ thị `G`, gom nhóm các cạnh nối cùng cặp đỉnh vô hướng $\{u, v\}$ ($u < v$ theo thứ tự khai báo):
     - Giả sử giữa $\{u, v\}$ có $k$ cạnh (kể cả các cung ngược chiều $u \to v$ và $v \to u$ trong đồ thị có hướng).
     - Nếu $k = 1$: vẽ đoạn thẳng (`bend = 0`).
     - Nếu $k > 1$: gán góc lệch chuẩn hóa đối xứng quanh đường nối tâm $u \to v$ (luôn quy chiếu theo hướng chuẩn từ đỉnh có chỉ số nhỏ hơn sang đỉnh có chỉ số lớn hơn):
       $$\alpha_j = \left( j - \frac{k + 1}{2} \right) \cdot \Delta\theta, \quad j = 1, \dots, k \quad \left(\text{với } \Delta\theta = \min\Bigl(18^\circ, \frac{54^\circ}{k}\Bigr)\right)$$
       Nhờ quy chiếu cố định theo cặp chuẩn $(u_{\min}, v_{\max})$, hai cung ngược chiều $u \to v$ và $v \to u$ luôn cong về hai phía đối diện nhau, không bao giờ đè lên nhau.
   - **Tự động Xoay Khuyên (`u--u`):**
     - Tính vector tổng của tất cả các cạnh đi từ $u$ tới các đỉnh khác $v \neq u$: $\vec{S}_u = \sum_{v \in N(u)} \frac{\vec{v} - \vec{u}}{\|\vec{v} - \vec{u}\|}$.
     - Hướng trống nhất tại đỉnh $u$ là góc $\phi_u = \mathrm{atan2}(-S_{u,y}, -S_{u,x})$ (nếu $\vec{S}_u = \vec{0}$, chọn góc hướng ra ngoài tâm trọng lực của toàn đồ thị).
     - Nếu tại $u$ có $L$ khuyên, khuyên thứ $l$ ($l = 1 \dots L$) được vẽ với `in = \phi_u + 30*(l-1) - 18, out = \phi_u + 30*(l-1) + 18, loop, min distance = 9mm`.
2. **Cắt Đầu Mút Cạnh Theo Bán kính Nút Đỉnh (Trong Bộ 3 Lệnh Ghép Lớp `\GraphTikzEdges`, `\GraphTikzHighlightPath`, `\GraphTikzVertices`):**
   - Tất cả các lệnh vẽ đều định nghĩa trước các nút tọa độ/hình tròn kích thước `vertex-size` (hoặc dùng `shorten <= 0.5*vertex-size, shorten >= 0.5*vertex-size` khi vẽ lớp cạnh trước lớp đỉnh), đảm bảo mũi tên của đồ thị có hướng chạm đúng đường tròn biên của nút đỉnh chứ không bị chìm vào tâm nút.
3. **Đánh số Lượt Đi Euler & Phân dải Nhãn Khi Lặp Cạnh (`number-euler-edges = true`):**
   - Khi tô sáng kết quả `\GraphEuler` (kể cả hành trình Người đưa thư Trung Hoa có cạnh đi lặp lần 2 với `copy = 2`), cạnh thứ $s$ trong hành trình được gắn nhãn bước `(s)`.
   - Nếu một cạnh $e$ được đi qua ở các lượt $s_1$ và $s_2$ (ví dụ cạnh `e5` trong Kịch bản 2):
     - Lượt đi thứ nhất (`copy = 1`) đặt nhãn `(s_1)` ở vị trí `pos = 0.35, above/sloped`.
     - Lượt đi thứ hai (`copy = 2`) vẽ đường tô sáng lệch song song nhẹ (`bend left = 10`) và đặt nhãn `(s_2)` ở vị trí `pos = 0.65, below/sloped`, giúp học sinh nhìn rõ cả hai lượt đi trên cùng một con đường.
4. **Chế độ Trình chiếu Beamer Giữ Cố định Hộp Bao (`step = all | <k> | 1..<k> | beamer`):**
   - Trong `\GraphTikzDraw`, `\GraphTikzHighlightPath` và `\GraphTikzDrawStep`:
     - Ngay trước khi vẽ bất kỳ phần tử nào, tính hộp bao toàn cục cố định của toàn bộ đồ thị (bao gồm cả vị trí dành cho nhãn chú thích tạm thời của `\GraphTikzDrawStep`) và khóa cứng bằng lệnh:
       ```latex
       \useasboundingbox (<xmin_pad>, <ymin_pad>) rectangle (<xmax_pad>, <ymax_pad>);
       ```
     - Khi `step = <k>` hoặc `step = 1..<k>`: chỉ vẽ tô sáng $k$ bước đầu tiên trong danh sách cạnh/sự kiện vết.
     - Khi `step = beamer` (với `overlay-from = <s_0>`, mặc định `1`): bọc bước thứ $j$ ($j = 1, \dots, M$) trong chỉ thị Beamer `\only<<s_j>->{ ... }` (trong đó $s_j = s_0 + j - 1$) đối với cạnh lũy tiến, và `\only<<s_j>>{ ... }` đối với nhãn trạng thái tạm thời của bước $j$. Nếu tài liệu hiện tại không dùng lớp `beamer` (tức lệnh `\only` chưa tồn tại), tự động fallback an toàn sang vẽ trọn vẹn trạng thái cuối để không bao giờ gây lỗi biên dịch trên `article`/`book`.
5. **Lệnh Vẽ Cây Phân tầng (`\GraphTikzDrawTree{<T>}[root=..., orientation=down|right, level-sep=1.2cm, sibling-sep=1.0cm]`):**
   - Hỗ trợ cả đối tượng `graph` (cây Prüfer, cây bất kỳ), kết quả `traversal` (cây BFS/DFS), kết quả `mst` và kết quả `farey` (`stern-brocot-depth`).
   - Chạy bộ định vị cây phân tầng từ `root` (mặc định đỉnh đầu tiên hoặc gốc Stern–Brocot `1/1`): nếu `orientation = down` thì gốc ở trên cùng, các tầng con đi xuống theo trục $-y$; nếu `orientation = right` thì gốc ở bên trái, các tầng con mở sang phải theo trục $+x$.
6. **Lệnh Vẽ Bao lồi & Hình học Tổ hợp (`\GraphTikzDrawHull{<H>}[show-calipers=true, show-diameter=true, show-jung=false, show-lune=false, show-reuleaux=false]`):**
   - Vẽ miền đa giác bao lồi `hull_vertices` (tô nền bán trong suốt `fill opacity=0.12` và đường biên đậm), sau đó vẽ toàn bộ các điểm dữ liệu gốc $S$.
   - Nếu `show-diameter = true`: vẽ đoạn thẳng nối cặp điểm đối cực đạt đường kính `diameter_pair` bằng nét `highlight-style` kèm nhãn `$D = ...$`.
   - Nếu `show-calipers = true`: tại cặp đối cực đạt đường kính $(A, B)$, dựng hai đường thẳng tựa song song (Supporting Lines của Thước kẹp xoay) vuông góc với đoạn $AB$ đi qua $A$ và $B$, kèm ký hiệu góc vuông và mũi tên xoay minh họa.
   - Nếu `show-jung = true`: vẽ đường tròn phủ nhỏ nhất tâm `jung_center` bán kính `jung_radius` bằng nét đứt kèm chấm tâm $O$.
   - Nếu `show-lune = true`: vẽ hai cung tròn giao nhau tạo thành miền Trăng khuyết $\mathcal{L}(A, B)$.
   - Nếu `show-reuleaux = true`: vẽ các cung tròn tâm tại đỉnh bao lồi bán kính $D$ tạo thành đường cong hằng đường kính Reuleaux.
7. **Lệnh Vẽ Lưới Ô vuông, Đa giác Pick & Chùm tia Farey (`\GraphTikzDrawGrid{<id>}[cell-size=7mm, coloring=..., show-tiling=true, show-pick-points=true]`):**
   - Tự động phân nhánh theo `kind` của `<id>`:
     - *Khi `kind == grid-tile` (`\GraphGridTile`):* Vẽ bảng $m \times n$ với kích thước mỗi ô `cell-size`. Các ô thuộc `holes` được gạch chéo hoặc bỏ trống viền mờ. Các ô còn lại được tô màu theo `coloring`: `chessboard` (đen/trắng xen kẽ), `diagonal-k` (dải màu tuần hoàn theo $(r+c)\bmod k$), hoặc `complex-roots` (hiển thị nhãn $\omega^j$ trong từng ô). Nếu `show-tiling = true` và `tileable == true`, vẽ viền đậm bo tròn cho từng viên gạch Domino trong `tiling_edges`.
     - *Khi `kind == lattice-polygon` (`\GraphLatticePolygon`):* Vẽ lưới điểm nguyên $\mathbb{Z}^2$ bao quanh đa giác, tô miền đa giác nguyên, và nếu `show-pick-points = true` thì chấm nổi bật $I$ điểm nguyên bên trong bằng hình tròn đặc màu đỏ (`highlight`) và $B$ điểm nguyên trên biên bằng hình vuông/tròn rỗng màu xanh đậm để học sinh đếm trực tiếp kiểm chứng Công thức Pick $S = I + B/2 - 1$.
     - *Khi `kind == farey` (`\GraphFarey`):* Vẽ lưới nguyên kèm chùm tia nối gốc $(0,0)$ tới các điểm nguyên $(q, p)$ ứng với phân số $\frac{p}{q} \in F_n$ (hoặc lưới chữ nhật Frobenius $[0,b] \times [0,a]$).
8. **Lệnh Xuất Tọa độ TikZ Thuần (`\GraphTikzExportCoords{<G>}[prefix={}]`):**
   - Duyệt toàn bộ đỉnh $v \in V$ của đồ thị `G` (hoặc điểm của `ConvexHull`), thực thi `\coordinate (<prefix><v>) at (<x_v>, <y_v>);` ngay trong phạm vi `tikzpicture` hiện hành.

---

## Phần 6: Ma trận Xử lý Biên, Ngoại lệ & Tối ưu Hiệu năng

Bảng dưới đây quy định hành vi xử lý chính xác ở từng tầng cho **22 tình huống biên, suy biến và giới hạn kỹ thuật thực tế** để đảm bảo gói `fastgraph` không bao giờ làm dừng trình biên dịch TeX ngoài ý muốn:

| # | Tình huống biên / Suy biến thực tế | Tầng phát hiện | Hành vi xử lý tại Lõi (`L0`–`L5`) | Hành vi tại Tầng Trình bày (`L6`) |
|---:|---|:---:|---|---|
| 1 | **Đồ thị rỗng** ($n = 0, m = 0$: `\GraphNew{E}[]`) | `L1`–`L4` | Hợp lệ: `vertex_count=0`, `edge_count=0`, `is_connected=false`, `component_count=0`, `is_tree=false`, `spanning_trees=0`. Euler trả `status=non-eulerian, reason=empty`; MST trả `status=empty, weight=0`. | `\GraphPrintDegreeTable` in thông báo `[Đồ thị rỗng 0 đỉnh]`; `\GraphTikzDraw` xuất khung rỗng an toàn không lỗi PGF. |
| 2 | **Đồ thị 1 đỉnh không cạnh** ($n = 1, m = 0$) | `L3`–`L4` | `is_connected=true`, `component_count=1`, `is_tree=true`, `spanning_trees=1`, `prufer_code={}`, `diameter=0`, `radius=0`. Euler trả `status=euler-circuit, reason=trivial`. | Vẽ đúng 1 nút đỉnh tại `(0,0)`; cây Prüfer vẽ 1 nút gốc. |
| 3 | **Đồ thị có đỉnh cô lập khi xét Euler / Người đưa thư** | `L4` (`euler`) | Xét tính liên thông trên tập đỉnh có bậc $> 0$ ($V_{\text{active}}$). Nếu `start` là đỉnh cô lập trong khi đồ thị có cạnh ở nơi khác $\implies$ không đi qua hết cạnh (`non-eulerian, reason=disconnected`). | `\GraphExplainEuler` giải thích rõ việc tách đỉnh cô lập và xét tính liên thông của phần có cạnh. |
| 4 | **Đa cạnh song song & Khuyên vô hướng (`u--u`)** | `L1`, `L3`, `L4` | Khuyên vô hướng đóng góp **2** vào $\deg(u)$ và **1** vào phần tử đường chéo `adj-matrix`. Trong Kirchhoff $L = D - A$, khuyên tự triệt tiêu. Trong Coloring đỉnh, khuyên làm `status=impossible`. | `\GraphTikzDraw` tự tách góc cong đối xứng cho đa cạnh và xoay khuyên ra hướng trống; bảng vết phân biệt qua ID `e1, e2...`. |
| 5 | **Cạnh có trọng số bằng `0` trong `weight-matrix` và `edges`** | `L1` (`parser`) | Trong `weight-matrix`, số `0` vẫn tạo **đúng 1 cạnh có trọng số 0** (chỉ từ khóa `inf` mới là không có cạnh). Dijkstra và MST xử lý trọng số `0` bình thường. | Hiển thị nhãn trọng số `0` trên cạnh khi `show-weights=true`. |
| 6 | **Trọng số âm trong Dijkstra / Người đưa thư** | `L4` (`path`, `euler`) | Từ chối chạy ngay ở bước kiểm tra tiền điều kiện, kích hoạt lỗi `negative-weight-dijkstra` và hủy commit `into` (Fail-Before-Commit). | Không sinh đối tượng lỗi; gợi ý dùng `\GraphFloydWarshall`. |
| 7 | **Chu trình âm trong Floyd–Warshall** | `L4` (`path`) | Không dừng biên dịch; đặt `has_negative_cycle=true`, `status=negative-cycle`, gán `dist.<u>.<v> = -inf` cho mọi cặp $(u,v)$ đi qua được chu trình âm. | `\GraphPrint` và `\GraphPrintMatrix` hiển thị `$-\infty$`; bảng vết ghi bước `mark-negative-cycle`. |
| 8 | **Đích bất khả đạt (`unreachable`) trong Dijkstra / Flow** | `L4` (`path`, `flow`) | Hợp lệ: Dijkstra đặt `status=unreachable`, `reachable=false`, `distance=inf`, `path={}`; Flow đặt `max_flow=0`, `path_count=0`. | `\GraphPrint{sp.distance}` in `$\infty$`; `\GraphTikzHighlightPath` không vẽ cạnh thừa. |
| 9 | **Tràn số nguyên 32-bit của TeX khi tính $\det(L_{nn})$ hoặc tích chéo** | `L0` (`kernel`) | Tự động chuyển từ Fast-Path sang `BigInt` đa khối cơ số $10^4$ khi chiều dài chữ số $> 9$, đảm bảo chính xác tuyệt đối không bao giờ gặp `! Arithmetic overflow`. | In trọn vẹn chuỗi số nguyên lớn hoặc phân số tối giản `BigRat`. |
| 10 | **Vượt ngân sách tìm kiếm (`search-limit` / `vertex-limit` / `odd-limit`)** | `L4` (`hamilton`, `coloring`, `extremal`, `euler`) | Dừng quay lui ngay khi `states_visited > search-limit`, xóa sạch nghiệm tạm, trả `status=limit-exceeded`, `optimal=false`, `path={}`. | `\GraphBuildTrueFalse` từ chối dùng kết quả `limit-exceeded` để đảm bảo không bao giờ lộ đáp án sai. |
| 11 | **Truyền đồng thời `{<id>}` và `[id=..., ...]` hoặc trùng ID đã có** | `L1`, `L2` | Báo lỗi `conflicting-id` hoặc `duplicate-id` và hủy ngay trước khi mở/commit vùng nháp. | Đối tượng cũ trong sổ đăng ký được bảo toàn nguyên vẹn 100%. |
| 12 | **Gọi `\GraphVal{id.prop}` trong `\edef` khi thuộc tính chưa tính** | `L5` (`access`) | Không thực hiện phép gán trong ngữ cảnh chỉ mở rộng; nếu thuộc tính chưa có trong prop hoặc ID không tồn tại thì mở rộng an toàn thành chuỗi `"na"`. | `\edef\x{\GraphVal{...}}` luôn thành công với `\x` = `na` (không bao giờ treo TeX). |
| 13 | **Đồ thị không phẳng khi gọi `op=dual` hoặc `mode=planar-5color`** | `L4` (`core`, `coloring`) | Kiểm tra nhóm `planar` trước; nếu `is_planar == false` thì báo lỗi `not-planar-operation` và hủy commit. | Trích xuất chứng cứ Kuratowski $K_5$/$K_{3,3}$ nếu người dùng gọi `\GraphPrintProofBox`. |
| 14 | **Các điểm trùng nhau hoặc thẳng hàng trong `\GraphConvexHull`** | `L4` (`geo`) | Loại bỏ điểm trùng tọa độ (giữ điểm có thứ tự khai báo nhỏ nhất). Nếu tất cả điểm thẳng hàng ($h \le 2$), bao lồi suy biến thành đoạn thẳng với `area=0`, `diameter` vẫn tính đúng bằng khoảng cách 2 đầu mút. | `\GraphTikzDrawHull` vẽ đoạn thẳng bao lồi và đường kính mà không lỗi chia cho 0 khi tính pháp tuyến. |
| 15 | **Tọa độ quá lớn hoặc quá nhỏ gây lỗi `! Dimension too large` trong TikZ** | `L6` (`tikz-driver`) | Tọa độ gốc vẫn lưu chính xác bằng `BigRat` trong `L2`. | `fastgraph-tikz-driver` tự tính hộp bao và nhân hệ số co giãn `auto-scale` đưa hình về khung $\le 14\text{ cm}$ trước khi gọi PGF. |
| 16 | **Bảng vết Dijkstra trên đồ thị lớn ($n > 8$ đỉnh) gây tràn lề ngang** | `L6` (`table-driver`) | Dữ liệu vết vẫn lưu đầy đủ mọi đỉnh $1..n$ ở từng bước. | `\GraphPrintTraceTable` tự động cắt thành các dải 8 cột đỉnh/bảng, mỗi dải lặp lại cột `Bước` và `Đỉnh cố định`. |
| 17 | **Sử dụng `\GraphPrintTraceTable` hoặc `step=beamer` bên trong hộp / lớp `article`** | `L6` (`table-driver`, `tikz-driver`) | Không ảnh hưởng tầng lõi. | Mặc định `page-breaks=false` để không vỡ hộp; nếu dùng `step=beamer` trong lớp `article` (không có `\only`), tự fallback về vẽ toàn bộ. |
| 18 | **Đáp án trả lời ngắn là số thập phân vô hạn tuần hoàn (ví dụ `1/3`) với `decimals=auto`** | `L6` (`exam`) | Phân tích thừa số nguyên tố của mẫu số $q$ sau khi rút gọn: nếu $q$ chứa ước nguyên tố khác $2$ và $5$, phát hiện thập phân vô hạn. | Báo lỗi `short-answer-overflow`, yêu cầu chỉ định rõ `decimals=2` (hoặc `1..3`) và giữ nguyên macro `into`. |
| 19 | **Đáp án trả lời ngắn làm tròn thành `-0` hoặc vượt 4 ô ký tự (ví dụ `-12,3`)** | `L6` (`exam`) | Chuẩn hóa `-0` thành `"0"` (1 ô). Đếm mọi ký tự ASCII (kể cả `-` và `,`); nếu $> 4$ ô thì báo lỗi `short-answer-overflow`. | Đảm bảo 100% chuỗi xuất ra điền vừa khít phiếu thi THPT 2025+ tối đa 4 ô. |
| 20 | **Dãy Prüfer rỗng `code={}` trong `\GraphFromPrufer`** | `L3` (`tree`) | Độ dài dãy $n - 2 = 0 \implies n = 2$. Tạo cây có nhãn gồm 2 đỉnh `v1`, `v2` và 1 cạnh duy nhất `e1: v1--v2`. | `\GraphTikzDrawTree` vẽ cây 2 đỉnh bình thường. |
| 21 | **Bàn cờ lát gạch không có ô nào (`holes` phủ kín bảng) hoặc $1 \times k$ với $k > \max(m,n)$** | `L4` (`grid`) | Nếu `cell_count == 0`: `tileable=true`, `tiling_edges={}`. Nếu $k > \max(m,n)$ và `cell_count > 0`: bất biến căn đơn vị phức hoặc kiểm tra hình học kết luận `tileable=false`. | `\GraphTikzDrawGrid` và `\GraphPrintProofBox` hiển thị đúng trạng thái. |
| 22 | **Tương thích Tiếng Việt Unicode đa Engine (`pdfLaTeX` vs `XeLaTeX` / `LuaLaTeX`)** | `L6` (`drivers`) | Lõi `src/` (`L0`–`L5`) chỉ chứa 100% ký tự ASCII thuần túy. | Các chuỗi tiếng Việt trong `drivers/` được viết qua lớp macro văn bản chuẩn UTF-8 tương thích với cả `fontspec` (`XeLaTeX`/`LuaLaTeX`) lẫn `[utf8]{inputenc}` + `[T5]{fontenc}` trên `pdfLaTeX`. |

---

## Phần 7: Chiến lược Kiểm thử Đa Engine & Bộ Kịch bản QA (`testfiles/`, `scripts/`, `qa/`)

### 7.1. Hạ tầng Kiểm thử Tự động `l3build` & Bộ Linter Kiến trúc
1. **`build.lua`:** Cấu hình `checkengines = {"pdftex", "xetex", "luatex"}`, `stdengine = "pdftex"`, copy tự động các tệp từ `drivers/` vào thư mục chạy test, và kích hoạt `checkinit_hook()` chạy cả 2 bộ linter trước mỗi lần `l3build check`:
   - **`scripts/lint-src.lua` (Zero-Leakage & Layer DAG Linter):** Quét toàn bộ `src/*.sty`. Báo lỗi và chặn build nếu phát hiện bất kỳ lệnh hiển thị/đồ họa nào (`\draw`, `\node`, `\path`, `\fill`, `\tikz*`, `\pgf*`, `\color`, `\textcolor`, `\definecolor`), bất kỳ gói đồ họa nào (`tikz`, `pgf`, `xcolor`), hoặc bất kỳ vi phạm thứ tự tầng `L0` $\to$ `L6` nào theo `scripts/layers.lua`.
   - **`scripts/lint-drivers.lua` (Strict Driver Isolation Linter):** Quét toàn bộ `drivers/*.sty` và `drivers/*.code.tex`. Báo lỗi ngay nếu phát hiện bất kỳ tham chiếu nào tới hàm/biến private `\__fastgraph_*`, `\l__fastgraph_*`, `\g__fastgraph_*` hoặc bảng thuộc tính nội bộ `g__fastgraph_obj_`.

### 7.2. Ma trận 25 Bộ Kiểm thử Tự động (`Test Plan Matrix` trong `testfiles/`)

| Mã Test | Tệp Kiểm thử (`testfiles/`) | Nhóm Kiểm thử | Các Hạng mục & Định lý Toán học được Kiểm chứng | Engine Mục tiêu |
|---:|---|---|---|:---:|
| **T-01** | `test-kernel-arithmetic.lvt` | Nhóm 2: Toán học & Số lớn | Cộng/trừ/nhân/chia `BigInt` $> 10^{20}$, rút gọn `BigRat`, chuyển thập phân `-12.345 -> -2469/200`, so sánh với `inf`/`-inf`/`na`, định thức Gauss trên $\mathbb{Q}$, vòng $\mathbb{Z}[\omega]/(\Phi_k(\omega))$. | `pdftex`, `xetex`, `luatex` |
| **T-02** | `test-kernel-ds.lvt` | Nhóm 2: Cấu trúc dữ liệu | Binary Min-Heap với khóa kép `(BigRat, tie_idx)`, DSU nén đường + quy tắc chọn gốc đại diện nhỏ hơn, tính tất định của LCG PRNG qua 3 engine. | `pdftex`, `xetex`, `luatex` |
| **T-03** | `test-parser-dual-entry.lvt` | Nhóm 1: Cú pháp & Hợp đồng | Đối chiếu tương đương 100% giữa Targeted Key-Value `\Cmd{G}[...]` và Pure Key-Value `\Cmd[id=G, ...]`; tách trọng số phân số `A--B/3/2`; hậu tố màu cạnh `A--B:red`. | `pdftex`, `xetex`, `luatex` |
| **T-04** | `test-store-guards.lvt` | Nhóm 3: Biên & Ngoại lệ | Kiểm chứng Fail-Before-Commit cho 26 mã `l3msg`: trùng ID, xung đột `{G}[id=G]`, khóa lạ, thiếu khóa bắt buộc — xác nhận lỗi không chiếm ID rác trong sổ đăng ký. | `pdftex`, `xetex`, `luatex` |
| **T-05** | `test-core-new.lvt` | Nhóm 1 & 2: Khởi tạo & Preset | Kiểm thử `edges`, `adj-matrix`, `weight-matrix` (kể cả cạnh trọng số `0`) và toàn bộ **11 họ đồ thị mẫu `preset`** ($K_n, C_n, P_n, W_n, K_{m,n}, T(n,r), \text{Circulant}, \text{Grid}, \text{Petersen}, \text{Windmill}, \text{Tournament}$). | `pdftex`, `xetex`, `luatex` |
| **T-06** | `test-core-transform.lvt` | Nhóm 2: Biến đổi Cấu trúc | Kiểm thử 8 phép biến đổi `\GraphTransform`: `complement`, `induced`, `remove-vertices`, `remove-edges`, `subdivide`, `contract`, `closure` (Bondy–Chvátal) và `dual` (đối ngẫu phẳng). | `pdftex`, `xetex`, `luatex` |
| **T-07** | `test-tree-prufer.lvt` | Nhóm 2: Song ánh Cayley | Giải mã & mã hóa 2 chiều Prüfer (`code={2,2,4,1}`, `code={}`), kiểm chứng bảng vết `attach-leaf` và tính chất $\deg(v) = 1 + \text{count}(v)$. | `pdftex`, `xetex`, `luatex` |
| **T-08** | `test-analyze.lvt` | Nhóm 2: Phân tích & Kirchhoff | Kiểm thử 9 nhóm lazy, Havel–Hakimi (`{3,3,2,2,2}` graphical vs `{4,3,2,1,0}` not-graphical), cầu/khớp Tarjan, $\kappa(G) \le \lambda(G) \le \delta(G)$, phẳng Euler và định lý Kirchhoff $\tau(K_5)=125, \tau(K_{3,3})=81, \tau(W_5)=45$. | `pdftex`, `xetex`, `luatex` |
| **T-09** | `test-algebra.lvt` | Nhóm 2: Đại số & Phổ | Nhân ma trận $A^k$, đếm tam giác $\mathrm{Tr}(A^3)/6$, đếm góc $K_{1,2} = \sum \binom{\deg(v)}{2}$, kiểm chứng $MM^T = D+A$, Định lý Tình bạn trên `windmill:3` và phổ trị riêng Jacobi $\max\{\delta,\bar{d}\} \le \lambda_{\max} \le \Delta$. | `pdftex`, `xetex`, `luatex` |
| **T-10** | `test-algo-traverse.lvt` | Nhóm 2: Giải thuật CĐ 11.3 | Duyệt BFS & DFS với `scope=component` và `scope=all`, kiểm tra thứ tự đồng hạng tất định và toàn bộ sự kiện vết `root`, `discover`, `skip`, `finish`. | `pdftex`, `xetex`, `luatex` |
| **T-11** | `test-algo-euler.lvt` | Nhóm 2: Giải thuật CĐ 11.3 | Phân loại Euler (Konigsberg 7 cầu `non-eulerian`, chu trình Euler, đường đi Euler), Hierholzer, Fleury cầu động và Bài toán Người đưa thư Trung Hoa đối chiếu vét cạn ghép cặp. | `pdftex`, `xetex`, `luatex` |
| **T-12** | `test-algo-hamilton.lvt` | Nhóm 2 & 3: Hamilton & Biên | Kiểm định Dirac/Ore, tìm chu trình/đường đi Hamilton, giải TSP `optimize=min-weight`, `longest-path`, và kiểm tra cắt ngân sách `search-limit` trả `limit-exceeded`. | `pdftex`, `xetex`, `luatex` |
| **T-13** | `test-algo-path.lvt` | Nhóm 2 & 3: Đường đi Ngắn nhất | Đối chiếu Dijkstra với Floyd–Warshall trên đồ thị trọng số $\ge 0$; kiểm tra từ chối cạnh âm ở Dijkstra; phát hiện chu trình âm `-inf`, tính `diameter`, `radius`, `centers` ở Floyd–Warshall. | `pdftex`, `xetex`, `luatex` |
| **T-14** | `test-algo-mst.lvt` | Nhóm 2: Cây Khung Nhỏ nhất | Đối chiếu tổng trọng số giữa Kruskal (DSU) và Prim (Min-Heap) ở cả `mode=min` và `mode=max`; kiểm tra xử lý khuyên `reject-loop`, đa cạnh và rừng khung `forest=true`. | `pdftex`, `xetex`, `luatex` |
| **T-15** | `test-algo-matching.lvt` | Nhóm 2: Olympic Hall–Kőnig | Kiểm chứng đẳng thức Kőnig $\nu(G) = \tau(G)$ (`size == |vertex_cover|`) và trích xuất tập chứng nhân Hall $S^*$ thỏa $|S^*| - |N(S^*)| = \text{`hall_defect`}$. | `pdftex`, `xetex`, `luatex` |
| **T-16** | `test-algo-flow.lvt` | Nhóm 2: Olympic Menger | Kiểm chứng Định lý Max-Flow Min-Cut trên trọng số hữu tỉ `BigRat`, và Định lý Menger cho `edge-disjoint` và `vertex-disjoint` (`path_count == |min_cut|`). | `pdftex`, `xetex`, `luatex` |
| **T-17** | `test-algo-coloring.lvt` | Nhóm 2: Tô màu, Kempe & Ramsey | Tô màu `greedy`, `dsatur`, `exact` ($\chi(C_5)=3$, $\chi(\text{Petersen})=3$); tô 5 màu đồ thị phẳng có hoán đổi `kempe-swap`; kiểm chứng $K_5$ 2 màu không có $K_3$ đơn sắc và $K_6$ luôn có $K_3$ đơn sắc ($R(3,3)=6$). | `pdftex`, `xetex`, `luatex` |
| **T-18** | `test-algo-extremal.lvt` | Nhóm 2: Cực trị Đồ thị | Tính $\omega(G), \alpha(G)$, kiểm chứng cận Mantel trên $K_{n/2, n/2}$, cận Turán trên $T(8,3)$ ($21$ cạnh, $K_4$-free), cận Zarankiewicz $C_4$-free và phân hoạch `max-cut`. | `pdftex`, `xetex`, `luatex` |
| **T-19** | `test-algo-tournament.lvt` | Nhóm 2: Giải đấu Vòng tròn | Kiểm định Landau, đường đi Hamilton có hướng Rédei, chu trình Camion, định lý Maurer (đỉnh bậc ra cực đại là 2-King) và công thức đếm bộ ba nghịch lý $\binom{n}{3} - \sum \binom{s_i}{2}$. | `pdftex`, `xetex`, `luatex` |
| **T-20** | `test-geo-hull.lvt` | Nhóm 2: Hình học Tổ hợp | Đối chiếu Graham Scan và Jarvis March; đối chiếu đường kính Rotating Calipers $O(h)$ với vét cạn $O(n^2)$; kiểm chứng bất đẳng thức Jung $R \le D/\sqrt{3}$ và diện tích Reuleaux. | `pdftex`, `xetex`, `luatex` |
| **T-21** | `test-lattice-pick-farey.lvt` | Nhóm 2: Lưới $\mathbb{Z}^2$ & Farey | Kiểm chứng Công thức Pick $S = I + B/2 - 1$, Đa thức Ehrhart $L_P(t)$, Định lý Minkowski, bất biến Farey $bc - ad = 1$, cây Stern–Brocot và công thức Frobenius $g(a,b)=ab-a-b$. | `pdftex`, `xetex`, `luatex` |
| **T-22** | `test-grid-tile.lvt` | Nhóm 2: Lát gạch & Klarner | Kiểm chứng bàn cờ $8\times 8$ khuyết 2 góc đối diện (`tileable=false` do Caro), bảng khuyết lát bằng thanh $1\times 3$ (`tileable=false` do căn bậc 3 đơn vị $\Phi_3(\omega) = 1+\omega+\omega^2$) và dựng nghiệm Domino hoàn chỉnh. | `pdftex`, `xetex`, `luatex` |
| **T-23** | `test-access-dot.lvt` | Nhóm 1: Truy xuất Dot-Notation | Kiểm thử `\GraphVal` trong `\edef` và `\fpeval`, `\GraphPrint` với cả 8 chế độ `fmt`, `\GraphGet[into=\macro]` và toàn bộ cây thuộc tính `schema_version=2`. | `pdftex`, `xetex`, `luatex` |
| **T-24** | `test-driver-tables-exam.lvt` | Nhóm 1 & 3: Sư phạm & Khảo thí | Kiểm thử `\GraphPrintDegreeTable`, `\GraphPrintMatrix`, `\GraphPrintTraceTable` (kể cả chia dải cột $>8$ đỉnh), `\GraphExplainEuler`, `\GraphPrintProofBox`, `\GraphBuildTrueFalse` (chống lộ đáp án ở `mode=student`) và `\GraphFormatShortAnswer` (chặn tràn $>4$ ô). | `pdftex`, `xetex`, `luatex` |
| **T-25** | `test-driver-tikz.lvt` | Nhóm 1 & 5: Đồ họa TikZ & Theme | Kiểm thử 11 lệnh vẽ TikZ, 5 preset Theme, thứ tự ưu tiên 3 tầng, Smart Context (`standalone` vs `embedded`), tự tách đa cạnh/khuyên và cố định hộp bao ở `step=beamer`. | `pdftex`, `xetex`, `luatex` |
| **T-26..30** | `e2e-mwe1..5.lvt` | Nhóm 4 & 5: End-to-End 5 MWE | Biên dịch trọn vẹn 5 Kịch bản Thực chiến trong Phần 3 của SSOT và so khớp 100% từng con số với các Bảng đối chiếu chuẩn (Golden Fixtures). | `pdftex`, `xetex`, `luatex` |

---

## Phần 8: Lộ trình Thực thi Theo Sprint & Tiêu chí Nghiệm thu (Definition of Done)

Toàn bộ dự án `fastgraph` (v2.0) được chia thành **6 Sprint nguyên tử (Atomic Sprints)**. Mỗi Sprint có phạm vi tệp độc lập, bắt buộc vượt qua bộ linter và đóng dấu `gate/L<k>.ok` trước khi chuyển sang Sprint tiếp theo.

### 8.1. Lộ trình 6 Sprint Nguyên tử

#### Sprint 1: Hạ tầng Kiểm toán, Động cơ Số học Chính xác (`L0`), Bộ Phân tích (`L1`) & Kho Đối tượng (`L2`)
- **Phạm vi tệp khởi tạo:**
  - `build.lua`, `scripts/layers.lua`, `scripts/lint-src.lua`, `scripts/lint-drivers.lua`, `scripts/gate.lua`, `support/fastgraph-test.sty`
  - `src/fastgraph-kernel.sty` (`L0`), `src/fastgraph-parser.sty` (`L1`), `src/fastgraph-store.sty` (`L2`)
  - `testfiles/test-kernel-arithmetic.lvt`, `testfiles/test-kernel-ds.lvt`, `testfiles/test-parser-dual-entry.lvt`, `testfiles/test-store-guards.lvt`
- **Mục tiêu bàn giao:** Hoàn tất `BigInt`, `BigRat`, khử Gauss trên $\mathbb{Q}$, vòng đa thức $\mathbb{Z}[\omega]/(\Phi_k(\omega))$, `Min-Heap`, `DSU`, `PRNG`, Dual-Entry Dispatcher, giao dịch vùng nháp Fail-Before-Commit và 26 mã `l3msg`. Đóng dấu `gate/L0.ok`, `gate/L1.ok`, `gate/L2.ok`.

#### Sprint 2: Dịch vụ Đồ thị (`L3`), Khởi tạo 11 Họ Mẫu, Biến đổi Cấu trúc, Cây Prüfer, Phân tích 9 Nhóm & Đại số (`L4` Phần 1)
- **Phạm vi tệp khởi tạo:**
  - `src/fastgraph-services.sty` (`L3`), `src/fastgraph-core.sty` (`L3`), `src/fastgraph-tree.sty` (`L3`)
  - `src/fastgraph-analyze.sty` (`L4`), `src/fastgraph-algebra.sty` (`L4`), `src/fastgraph-access.sty` (`L5` bản nền tảng)
  - `testfiles/test-core-new.lvt`, `testfiles/test-core-transform.lvt`, `testfiles/test-tree-prufer.lvt`, `testfiles/test-analyze.lvt`, `testfiles/test-algebra.lvt`, `testfiles/test-access-dot.lvt`
- **Mục tiêu bàn giao:** Chạy hoàn chỉnh `\GraphNew` (kèm 11 preset và 8 chế độ Auto-Layout), `\GraphTransform` (8 phép biến đổi), `\GraphFromPrufer`, `\GraphAnalyze` (9 nhóm lazy + Havel–Hakimi + Kirchhoff $\det(L_{nn})$), `\GraphAlgebra` ($A^k$, tam giác, Tình bạn, phổ Jacobi) và bộ ba truy xuất `\GraphVal`, `\GraphPrint`, `\GraphGet`. Đóng dấu `gate/L3.ok`.

#### Sprint 3: Bộ Giải Thuật toán Cốt lõi Chuyên đề 11.3 GDPT 2018 (`L4` Phần 2 — Nhóm 3)
- **Phạm vi tệp khởi tạo:**
  - `src/fastgraph-algo-basic.sty`, `src/fastgraph-algo-euler.sty`, `src/fastgraph-algo-hamilton.sty`, `src/fastgraph-algo-path.sty`, `src/fastgraph-algo-mst.sty`
  - `testfiles/test-algo-traverse.lvt`, `testfiles/test-algo-euler.lvt`, `testfiles/test-algo-hamilton.lvt`, `testfiles/test-algo-path.lvt`, `testfiles/test-algo-mst.lvt`
- **Mục tiêu bàn giao:** Hoàn tất 6 lệnh Nhóm 3 (`\GraphTraverse`, `\GraphEuler` gồm Hierholzer/Fleury/Người đưa thư Trung Hoa, `\GraphHamilton` gồm Dirac/Ore/TSP/Longest-Path, `\GraphDijkstra`, `\GraphFloydWarshall`, `\GraphMST` gồm Kruskal DSU & Prim Min-Heap) cùng 100% sự kiện bảng vết.

#### Sprint 4: Bộ Giải Thuật toán Olympic & Hình học Tổ hợp – Mạng lưới $\mathbb{Z}^2$ (`L4` Phần 3 — Nhóm 4 & Nhóm 5)
- **Phạm vi tệp khởi tạo:**
  - `src/fastgraph-algo-matching.sty`, `src/fastgraph-algo-flow.sty`, `src/fastgraph-algo-coloring.sty`, `src/fastgraph-algo-extremal.sty`, `src/fastgraph-algo-tournament.sty`
  - `src/fastgraph-geo.sty`, `src/fastgraph-lattice.sty`, `src/fastgraph-grid.sty`
  - `testfiles/test-algo-matching.lvt`, `testfiles/test-algo-flow.lvt`, `testfiles/test-algo-coloring.lvt`, `testfiles/test-algo-extremal.lvt`, `testfiles/test-algo-tournament.lvt`, `testfiles/test-geo-hull.lvt`, `testfiles/test-lattice-pick-farey.lvt`, `testfiles/test-grid-tile.lvt`
- **Mục tiêu bàn giao:** Hoàn tất 5 lệnh Olympic Nhóm 4 (`\GraphMatching`, `\GraphFlow`, `\GraphColoring`, `\GraphExtremal`, `\GraphTournament`) và 5 lệnh Hình học/Lưới (`\GraphFromPoints`, `\GraphConvexHull`, `\GraphLatticePolygon`, `\GraphGridTile`, `\GraphFarey`). Đóng dấu `gate/L4.ok` và `gate/L5.ok`.

#### Sprint 5: Tầng Trình bày Sư phạm, Khảo thí THPT 2025+ & Động cơ Đồ họa TikZ 3 Tầng (`L6` — Nhóm 7 & Nhóm 8)
- **Phạm vi tệp khởi tạo:**
  - `src/fastgraph.sty`
  - `drivers/fastgraph-table-driver.sty`, `drivers/fastgraph-exam.sty`, `drivers/fastgraph-tikz-themes.code.tex`, `drivers/fastgraph-tikz-driver.sty`
  - `testfiles/test-driver-tables-exam.lvt`, `testfiles/test-driver-tikz.lvt`
- **Mục tiêu bàn giao:** Hoàn tất 8 lệnh Nhóm 7 (bảng bậc, ma trận, bảng vết tự chia dải cột, lời giải Euler, khung chứng minh ProofBox, Đúng/Sai 4 mức có kiểm chứng, Trả lời ngắn $\le 4$ ô) và 11 lệnh Nhóm 8 (5 preset Theme, Smart Context, tự tách đa cạnh/khuyên, Beamer overlay, vẽ cây/bao lồi/lưới). Đóng dấu `gate/L6.ok`.

#### Sprint 6: Kiểm thử Hồi quy Đa Engine, Đối chiếu 5 Kịch bản Thực chiến & Hoàn thiện Tài liệu (`examples/`, `api/`, `manuals/`)
- **Phạm vi tệp khởi tạo:**
  - `testfiles/e2e-mwe1-dijkstra-exam.lvt` đến `testfiles/e2e-mwe5-geometry-lattice.lvt`
  - `examples/mwe0-quickstart.tex` đến `examples/mwe5-geometry-lattice.tex`
  - `api/api-001_fastgraph-user-reference.md`, `api/api-002_fastgraph-developer-contract.md`, `manuals/fastgraph-manual.tex`, `README.md`
- **Mục tiêu bàn giao:** Vượt qua 100% bài test trên cả 3 engine `pdftex`, `xetex`, `luatex`; xuất PDF kiểm tra trực quan cho cả 5 kịch bản thực chiến trong SSOT và hoàn tất hệ thống tài liệu.

---

### 8.2. Bảng Checkpoints Nghiệm thu Định lượng (`CP-01` $\to$ `CP-12`)

| Mã CP | Hạng mục Nghiệm thu | Lệnh / Công cụ Kiểm chứng | Tiêu chí Đạt (Pass Criteria Định lượng) |
|:---:|---|---|---|
| **`CP-01`** | **Zero-Leakage & DAG Linter (`src/`)** | `texlua scripts/lint-src.lua` | `0` vi phạm: không có bất kỳ lệnh TikZ, màu sắc, đơn vị đo vật lý hay tham chiếu ngược tầng nào trong `src/`. |
| **`CP-02`** | **Strict Driver Isolation (`drivers/`)** | `texlua scripts/lint-drivers.lua` | `0` vi phạm: các tệp trong `drivers/` không chạm vào bất kỳ biến hay hàm private `\__fastgraph_*`, `\l__fastgraph_*`, `\g__fastgraph_*` nào. |
| **`CP-03`** | **Độ chính xác Số học & Đại số (`L0`)** | `l3build check test-kernel-arithmetic` | `0` lỗi tràn số: định thức Kirchhoff $\tau(K_8) = 8^6 = 262\,144$, $\tau(W_5) = 45$, rút gọn phân số và chia đa thức chia đường tròn $\Phi_k(\omega)$ khớp 100% kết quả giải tích. |
| **`CP-04`** | **Tương đương Cú pháp Kép & Fail-Before-Commit** | `l3build check test-parser-dual-entry test-store-guards` | Hai dạng `\Cmd{id}[keys]` và `\Cmd[id=..., keys]` cho bảng thuộc tính giống hệt nhau 100%; toàn bộ 26 tình huống lỗi đều không để lại ID rác trong sổ đăng ký. |
| **`CP-05`** | **Khởi tạo 11 Preset, 8 Transform & Prüfer 2 chiều** | `l3build check test-core-new test-core-transform test-tree-prufer` | 11 họ đồ thị mẫu sinh đúng số đỉnh/cạnh/bậc; mã hóa Prüfer của cây giải mã từ `{2,2,4,1}` trả lại đúng `{2,2,4,1}`. |
| **`CP-06`** | **Chuẩn xác Giải thuật Chuyên đề 11.3 (Nhóm 3)** | `l3build check test-algo-traverse test-algo-euler test-algo-hamilton test-algo-path test-algo-mst` | Vết Dijkstra khớp từng ô với Bảng đối chiếu MWE 1 ($d(A,F)=13$); Người đưa thư khớp MWE 2 (tổng chi phí $6$, lặp cạnh `e5`); Kruskal & Prim khớp MWE 3 (tổng trọng số $14$). |
| **`CP-07`** | **Chuẩn xác Giải thuật Olympic (Nhóm 4)** | `l3build check test-algo-matching test-algo-flow test-algo-coloring test-algo-extremal test-algo-tournament` | Khớp 100% MWE 4: tập chứng nhân Hall $S^*=\{X_1,X_2,X_3\}$ có $|N(S^*)|=2 < 3$, $\nu=\tau=3$; giải đấu chính quy $n=5$ có $5/5$ bộ ba nghịch lý và $5$ đỉnh King; Menger $\text{path\_count} = |\text{min\_cut}|$. |
| **`CP-08`** | **Chuẩn xác Hình học Tổ hợp & Lưới $\mathbb{Z}^2$ (Nhóm 5)** | `l3build check test-geo-hull test-lattice-pick-farey test-grid-tile` | Khớp 100% MWE 5: `HullS` có bao lồi $(A,B,C,E)$, $D^2=32$ tại $(A,C)$; `Poly` có $B=4, S=11, I=10$, $L_P(t)=11t^2+2t+1$; `Board8` có 30 ô đen, 32 ô trắng $\implies$ `tileable=false`. |
| **`CP-09`** | **Mở rộng `\GraphVal` & Hợp đồng `schema_version=2`** | `l3build check test-access-dot` | `\edef\test{\GraphVal{...}}` hoạt động cho mọi thuộc tính trong `Property Schema v2`; đường dẫn không tồn tại mở rộng an toàn thành `na`. |
| **`CP-10`** | **An toàn Khảo thí THPT 2025+ (Đúng/Sai & $\le 4$ ô)** | `l3build check test-driver-tables-exam` | Bản `mode=student` không chứa chuỗi đáp án/lời giải/mức độ; `\GraphFormatShortAnswer` làm tròn đúng chuẩn half-away-from-zero, chuẩn hóa `-0 -> 0` và chặn 100% chuỗi $> 4$ ký tự. |
| **`CP-11`** | **Chất lượng Đồ họa TikZ & 5 Preset Theme** | `l3build check test-driver-tikz` | Không có cảnh báo `Overfull \hbox` hay `! Dimension too large`; đa cạnh và khuyên không đè nét; `step=beamer` giữ nguyên bounding box giữa các slide overlay. |
| **`CP-12`** | **Nghiệm thu Toàn cục Đa Engine & 5 Kịch bản MWE** | `l3build check` (trên `pdftex`, `xetex`, `luatex`) | 100% bộ test (`T-01` $\to$ `T-30`) đạt `PASS` trên cả 3 engine; tài liệu trong `api/`, `manuals/`, `examples/` đồng bộ 100% với 43 lệnh của SSOT. |
