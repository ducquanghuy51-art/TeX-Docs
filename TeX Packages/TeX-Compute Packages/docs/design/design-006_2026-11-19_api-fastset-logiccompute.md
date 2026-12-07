# KIẾN TRÚC HỆ THỐNG & ĐẶC TẢ API: `fastSet` / `LogicCompute` (v1.0)

* **Định danh gói:** `fastset` (lõi tính toán) · `fastset-tikz-driver` / `fastset-table-driver` (tầng hiển thị)
* **Phiên bản đặc tả:** v1.0 (`2026-11-19`)
* **Căn cứ chương trình:** Chương trình GDPT 2018 Môn Toán — Lớp 6 & Lớp 7 (Tập hợp các số tự nhiên/nguyên/hữu tỉ/thực, biểu diễn trên trục số thực), Lớp 10 (Mệnh đề toán học, mệnh đề phủ định, mệnh đề đảo, mệnh đề tương đương, điều kiện cần và đủ, lượng từ $\forall, \exists$; Tập hợp, tập con, các phép toán giao $A \cap B$, hợp $A \cup B$, hiệu $A \setminus B$, phần bù $C_{\mathbb{R}} A$, biểu đồ Ven và trục số thực).
* **Nguyên tắc tối thượng:**
  1. **Strict Separation of Concerns (SoC):** Lõi `fastset` chỉ thực hiện đại số tập hợp trên hợp hữu hạn các khoảng số thực $\mathbb{R}$, phép toán tập hợp hữu hạn (liệt kê phần tử), và đánh giá logic mệnh đề, đóng gói kết quả dưới dạng **Self-Contained Payload (`prop`)**. Mọi lệnh vẽ **trục số gạch bỏ phần không lấy** trong TikZ, vẽ **biểu đồ Ven (Venn Diagram)**, hay dựng **bảng chân trị (Truth Table)** đều nằm ở tầng Driver ngoài lõi.
  2. **Zero-Boilerplate Pedagogical API:** Cung cấp song song 2 giao diện: giao diện lập trình lõi `expl3` (`\fastset_...`) và giao diện người dùng LaTeX2e CamelCase (`\Set...` / `\Logic...`) không dấu `_`, không `\ExplSyntaxOn`, dùng chuỗi ID định danh đối tượng và payload.
  3. **Exact Endpoint & Topology Arithmetic (`IntervalAlgebra`):** Phân biệt tuyệt đối mút đóng `[ ]` (`closed = true`) và mút mở `( )` (`closed = false`), xử lý chuẩn xác vô cực $-\infty, +\infty$, điểm cô lập $\{a\} = [a, a]$, và xuất kết quả dưới dạng hợp rời rạc các khoảng chuẩn tắc (canonical disjoint intervals) sắp xếp từ trái sang phải.

---

## 1. KIẾN TRÚC PHÂN TẦNG (7-LAYER DAG ARCHITECTURE)

```
 L6  ┌──────────────────────────────────────────────────────────────────────────┐
     │  User-Facing LaTeX2e API (fastset-user.sty)                              │
     │  \SetNewInterval, \SetIntersect, \SetUnion, \SetDiff, \SetComplement,    │
     │  \SetNewFinite, \LogicTruthTable, \SetTikzNumberLine, \SetTikzVenn      │
     └────────────────────────────────────┬─────────────────────────────────────┘
 L5  ┌────────────────────────────────────▼─────────────────────────────────────┐
     │  Core.Expl3API & Core.Exporter (fastset-api.sty / exporter.sty)          │
     │  Đóng gói 5 loại Payload chuẩn hóa (schema_version = 1)                  │
     └────────────────────────────────────┬─────────────────────────────────────┘
 L4  ┌────────────────────────────────────▼─────────────────────────────────────┐
     │  Core.Solvers.* — Các bộ giải chuyên biệt độc lập                        │
     │  RealIntervalAlgebra (∩, ∪, \, C_R) │ FiniteSetOps │ PropositionEvaluator │
     └───────┬────────────────────────────┬───────────────────────────┬─────────┘
 L3  ┌───────▼──────────┐        ┌────────▼─────────┐        ┌────────▼─────────┐
     │ Core.Normalize   │        │ Core.NumberLine  │        │ Core.LogicAST    │
     │ (Gộp khoảng kề,  │        │ (Tọa độ trục số, │        │ (Cây biểu thức   │
     │  mút đóng/mở)    │        │  vùng gạch chéo) │        │  ¬, ∧, ∨, ⇒, ⇔)  │
     └───────┬──────────┘        └────────┬─────────┘        └────────┬─────────┘
 L2  ┌───────▼────────────────────────────▼───────────────────────────▼─────────┐
     │  Core.ObjectStore (Registry & Lazy Cache cho RealSet, FiniteSet, Prop)   │
     └────────────────────────────────────┬─────────────────────────────────────┘
 L1  ┌────────────────────────────────────▼─────────────────────────────────────┐
     │  Core.Parser (Phân tích khoảng (-inf; 3], {1, 2, 3}, P => (Q /\ ~R))     │
     └────────────────────────────────────┬─────────────────────────────────────┘
 L0  ┌────────────────────────────────────▼─────────────────────────────────────┐
     │  Core.Kernel (Số học đầu mút Rat/Căn thức, ±inf, So sánh đóng/mở)        │
     └──────────────────────────────────────────────────────────────────────────┘

 Ngoài lõi (Drivers tiêu thụ Payload):
     fastset-tikz-driver (Trục số thực, Biểu đồ Ven) │ fastset-table-driver
```

---

## 2. ĐẶC TẢ CÁC MODULE LÕI (CORE MODULES)

### 2.1. `Core.Kernel` & `Core.Normalize` (Tầng `L0`–`L3`) — Đại số Khoảng Thực Chính xác

* **Vấn đề kỹ thuật:** Trong Toán 10, học sinh và giáo viên thường xuyên nhầm lẫn tại các điểm biên khi giao/hợp/hiệu các khoảng: ví dụ $(-\infty; 3] \cap [3; +\infty) = \{3\}$, hay $(-\infty; 3) \cap [3; +\infty) = \varnothing$, hay $[-2; 5] \setminus (1; 5] = [-2; 1]$. Nếu chỉ so sánh tọa độ số mà không quản lý **trạng thái tôpô đầu mút (closed vs. open)** và giá trị biểu thức chính xác (như $\sqrt{2}$, $\frac{5}{3}$, $-\infty$, $+\infty$), kết quả sẽ sai lệch tại biên.
* **Giải pháp:**
  * **Biểu diễn Đầu mút (`Endpoint`):** Mỗi đầu mút gồm 3 thành phần: `(val_fp, display_tex, is_closed)`.
    * Quy tắc thứ tự nghiêm ngặt cho mút trái $(a, c_a)$ và mút phải $(b, c_b)$:
      * Một khoảng $[a, b]$ không rỗng khi $a < b$, hoặc $a = b$ và cả hai mút đều đóng ($c_a = \text{true} \land c_b = \text{true}$, biểu diễn tập đơn tử $\{a\}$).
      * Khi gộp (normalize) hai khoảng giao nhau hoặc kề nhau tại cùng điểm $x_0$: ví dụ $(1; 3) \cup [3; 5) = (1; 5)$ vì mút phải của khoảng đầu mở nhưng mút trái của khoảng sau đóng tại $3$; ngược lại $(1; 3) \cup (3; 5)$ giữ nguyên 2 khoảng rời rạc vì cả hai đều mở tại $3$.
  * **Phép toán Đóng trên Hợp Hữu hạn Các Khoảng (`Canonical Disjoint Union`):**
    * Mọi tập hợp con của $\mathbb{R}$ (bao gồm $\varnothing$, $\mathbb{R} = (-\infty; +\infty)$, khoảng, đoạn, nửa khoảng, tập hữu hạn các số thực) đều được lưu dưới dạng danh sách chuẩn tắc các khoảng rời rạc tăng dần: $I_1 \cup I_2 \cup \dots \cup I_k$.
    * Các phép toán $\cap$, $\cup$, $\setminus$, $C_{\mathbb{R}} A = \mathbb{R} \setminus A$, hiệu đối xứng $A \Delta B = (A \setminus B) \cup (B \setminus A)$ đều được thực hiện chính xác 100% và tự động rút gọn kết quả.

### 2.2. `Core.NumberLine` (Tầng `L3`) — Tính toán Tọa độ Trục số Thực

Phục vụ trực tiếp việc vẽ trục số trong đề thi và vở ghi chép Toán 10:
* Tự động thu thập tất cả các điểm đầu mút hữu hạn của tập hợp (và của các tập thành phần $A, B$ nếu người dùng muốn vẽ các bước trung gian), sắp xếp tăng dần $x_1 < x_2 < \dots < x_m$.
* **Phân bổ khoảng cách đều trực quan (`Visual Rank Mapping`):** Trong sư phạm, nếu tập hợp có các mút là $-100$, $2$, $\frac{5}{2}$, $50$, nếu vẽ theo tỷ lệ tuyến tính thật thì $2$ và $\frac{5}{2}$ sẽ dính chặt vào nhau. `Core.NumberLine` tự động ánh xạ các đầu mút hữu hạn lên trục vẽ sao cho khoảng cách giữa hai mút liên tiếp luôn tối thiểu `1.1cm` (tùy chỉnh được), đảm bảo nhãn phân số/căn thức không bao giờ chồng đè!
* **Xác định vùng giữ lại (`kept`) và vùng gạch bỏ (`excluded`):** Xuất danh sách từng đoạn trên trục số kèm trạng thái `kept` (để trắng) hay `excluded` (tô gạch chéo `///` theo đúng quy ước SGK Việt Nam), cùng loại dấu ngoặc `[`, `]`, `(`, `)` hoặc chấm tròn đặc/rỗng tại từng mút.

### 2.3. `Core.Solvers.FiniteSetOps` (Tầng `L4`) — Tập hợp Hữu hạn & Biểu đồ Ven

* Hỗ trợ các tập hợp liệt kê phần tử số hoặc ký hiệu (ví dụ $A = \{1, 2, 3, 4, 5\}$, $B = \{3, 4, 5, 6, 7\}$) hoặc sinh tập từ điều kiện số học đơn giản (ví dụ ước của 12, bội của 3 nhỏ hơn 20).
* Tính chính xác: $A \cap B$, $A \cup B$, $A \setminus B$, $B \setminus A$, số phần tử $n(A)$ (lực lượng tập hợp), kiểm tra quan hệ tập con ($A \subset B$), hai tập bằng nhau ($A = B$), và phân hoạch các miền cho **Biểu đồ Ven 2 tập hợp và 3 tập hợp** (tính sẵn danh sách phần tử hoặc số phần tử của từng vùng giao nhau để Driver TikZ điền thẳng vào hình!).

### 2.4. `Core.Solvers.PropositionEvaluator` (Tầng `L4`) — Logic Mệnh đề & Bảng Chân Trị

Phục vụ trực tiếp bài mở đầu **Mệnh đề Toán học (Lớp 10)**:
* Phân tích cú pháp biểu thức logic chứa tối đa 4 biến mệnh đề ($P, Q, R, S$) và đầy đủ 5 phép toán logic:
  * Phủ định: `~P` hoặc `\neg P`
  * Hội (Và): `P /\ Q` hoặc `P \land Q`
  * Tuyển (Hoặc): `P \/ Q` hoặc `P \lor Q`
  * Kéo theo (Nếu... thì...): `P => Q` hoặc `P \Rightarrow Q`
  * Tương đương (Khi và chỉ khi): `P <=> Q` hoặc `P \Leftrightarrow Q`
* Tự động tách các biểu thức con trung gian (sub-expressions) để dựng **Bảng chân trị từng cột** chuẩn sư phạm (với ký hiệu `Đ`/`S` tiếng Việt hoặc `T`/`F` / `1`/`0`), đồng thời tự động phát hiện biểu thức có phải là **Hằng đúng (Tautology)** hay **Mâu thuẫn (Contradiction)** không.

---

## 3. DANH MỤC PAYLOAD CONTRACTS (`schema_version = 1`)

Mọi payload đều là một `prop` tự chứa, tuân thủ nghiêm ngặt quy ước dữ liệu thuần túy:

| Tên Payload (`schema`) | Nguồn sinh | Các trường dữ liệu cốt lõi |
| :--- | :--- | :--- |
| **`real_set`** | `\SetNewReal` / `\SetIntersect` / ... | `is_empty`, `is_all_reals`, `tex_display` (ví dụ `(-\infty; -1) \cup [2; 5]`), `intervals` (danh sách `{index, left_val, left_display, left_closed, right_val, right_display, right_closed, is_singleton}`), `axis_segments` (tọa độ vẽ trục số `kept`/`excluded` và vị trí đặt ngoặc). |
| **`finite_set`** | `\SetNewFinite` / `\SetFiniteOp` | `cardinality` ($n(A)$), `is_empty`, `elements_tex` (ví dụ `\{1; 2; 3\}`), `venn_regions` (dữ liệu từng vùng của biểu đồ Ven 2 hoặc 3 tập hợp). |
| **`truth_table`** | `\LogicTruthTable` | `vars` (danh sách biến mệnh đề), `columns_tex` (tiêu đề từng cột biểu thức con), `rows` (mảng giá trị chân trị từng hàng), `classification` (`tautology` / `contradiction` / `contingency`). |

---

## 4. HỆ THỐNG API ĐỀ XUẤT (CHUẨN SƯ PHẠM & THÂN THIỆN NGƯỜI DÙNG)

Thiết kế API tuân thủ 2 tầng đồng bộ:
* **Tầng 1 (User-Facing LaTeX2e API — Dùng trực tiếp trong `\begin{document}`):** Tên lệnh CamelCase rõ nghĩa (`\Set...` / `\Logic...`), không dấu `_`, không cần `\ExplSyntaxOn`.
* **Tầng 2 (Core `expl3` API — Dùng cho nhà phát triển gói):** Tên lệnh chuẩn `\fastset_<module>_<action>:<spec>`.

### 4.1. Nhóm Lệnh 1: Tập hợp Số thực & Phép toán trên Khoảng (Toán 10)

#### 1. Khai báo tập hợp con của $\mathbb{R}$: `\SetNewReal`
* **Cú pháp người dùng:**
  ```latex
  \SetNewReal{tapA}{ (-inf; 3] }
  \SetNewReal{tapB}{ (1; 7) }
  \SetNewReal{tapC}{ [-2; 0) \cup [4; +inf) }
  ```
  *(Hỗ trợ cả dấu `;` và `,` ngăn cách hai đầu mút, hỗ trợ `-inf`, `+inf`, `sqrt(2)`, phân số `-5/3`, và ký hiệu hợp `\cup` hoặc `U`)*
* **Cú pháp `expl3`:** `\fastset_real_new:nn { <id> } { <expr> }`

#### 2. Thực hiện các phép toán Giao, Hợp, Hiệu, Phần bù:
* `\SetIntersect{<id1>}{<id2>}{<result-payload-id>}` ($A \cap B$)
* `\SetUnion{<id1>}{<id2>}{<result-payload-id>}` ($A \cup B$)
* `\SetDiff{<id1>}{<id2>}{<result-payload-id>}` ($A \setminus B$)
* `\SetComplement{<id>}{<result-payload-id>}` ($C_{\mathbb{R}} A = \mathbb{R} \setminus A$)
* **Phép toán biểu thức tổng hợp (cho phép lồng nhiều phép toán):**
  ```latex
  \SetEvalReal{ (tapA \cap tapB) \setminus tapC }{ketQua}
  ```

#### 3. Trích xuất kết quả & Kiểm tra quan hệ:
* `\SetPrint{<payload-id>}[\macro]`: In biểu thức tập hợp chuẩn LaTeX, ví dụ: `(1; 3]` hoặc `\varnothing` hoặc `\mathbb{R}`.
* `\SetIfEmpty{<payload-id>}{<true>}{<false>}` / `\SetIfSubset{<id1>}{<id2>}{<true>}{<false>}`: Điều kiện kiểm tra tập rỗng hoặc quan hệ $A \subset B$.

### 4.2. Nhóm Lệnh 2: Tập hợp Hữu hạn & Biểu đồ Ven

#### 1. Khai báo tập hợp liệt kê phần tử: `\SetNewFinite`
* **Cú pháp người dùng:**
  ```latex
  \SetNewFinite{lop10A}{ {An, Bình, Chi, Dũng, Giang} }
  \SetNewFinite{soChan}{ {2, 4, 6, 8, 10} }
  ```
* **Phép toán & Phân tích Biểu đồ Ven:**
  * `\SetAnalyzeVenn{<id1>}{<id2>}[<id3>]{<venn-payload-id>}`: Tính toàn bộ các vùng giao nhau của 2 tập hợp (hoặc 3 tập hợp nếu truyền tham số tùy chọn `[<id3>]`), số phần tử từng vùng và công thức cộng lực lượng $n(A \cup B) = n(A) + n(B) - n(A \cap B)$.
  * `\SetGetCard{<payload-id>}[\macro]`: Trả về số phần tử $n(A)$.

### 4.3. Nhóm Lệnh 3: Logic Mệnh đề & Bảng Chân Trị (Toán 10)

#### 1. Phân tích biểu thức logic & Sinh bảng chân trị: `\LogicTruthTable`
* **Cú pháp người dùng:**
  ```latex
  \LogicTruthTable[
    vars = {P, Q},
    labels = {Đ, S},              % Đ/S (chuẩn SGK VN) hoặc T/F hoặc 1/0
    show-subexprs = true          % Tự động thêm cột cho các mệnh đề trung gian (~Q, P => Q...)
  ]{ (P => Q) <=> (~Q => ~P) }{<logic-payload-id>}
  ```
* **Lệnh hiển thị bảng chân trị:**
  * `\LogicPrintTruthTable{<logic-payload-id>}`: Tự động dựng bảng chân trị hoàn chỉnh với tiêu đề toán học căn giữa và tô nổi bật cột kết quả cuối cùng.
  * `\LogicGetClass{<logic-payload-id>}[\macro]`: Trả về nhận xét tự động (*"Mệnh đề hằng đúng (quy luật logic)"*, *"Mệnh đề mâu thuẫn"*, hoặc *"Mệnh đề phụ thuộc giá trị chân trị"*).

### 4.4. Nhóm Lệnh 4: Driver Vẽ Trục Số Thực & Biểu Đồ Ven TikZ (`fastset-tikz-driver.sty`)

Đây là nhóm lệnh giúp giáo viên vẽ trục số biểu diễn tập nghiệm BPT và giao/hợp tập hợp đẹp chuẩn sách giáo khoa chỉ bằng 1 dòng:

#### 1. Vẽ Trục số Thực chuẩn Sách giáo khoa Việt Nam: `\SetTikzNumberLine`
* **Cú pháp:**
  ```latex
  \SetTikzNumberLine[
    width = 8.5cm,               % Chiều dài trục số
    bracket-style = vn,          % vn: dùng ngoặc vuông [ ] và ngoặc tròn ( ) trên trục
                                 % dot: dùng chấm tròn đặc ● và chấm tròn rỗng ○
    shade-excluded = true,       % Gạch chéo (///) phần KHÔNG thuộc tập hợp (chuẩn SGK VN)
    highlight-kept = true,       % Tô đậm màu cnAccent phần thuộc tập hợp
    label-pos = below,           % Vị trí đặt số đầu mút: below | above
    show-origin = auto           % Hiển thị mốc số 0 nếu nằm trong khoảng quan sát
  ]{<real-set-payload-id>}
  ```

#### 2. Vẽ Chồng Nhiều Trục Số Minh Họa Phép Toán (Cực kỳ hữu ích khi giảng bài!): `\SetTikzCompareLines`
* **Cú pháp:**
  ```latex
  \SetTikzCompareLines[
    width = 9.0cm,
    labels = { A = (-infty; 3], B = (1; 7), A \cap B }
  ]{ tapA, tapB, giaoAB }
  ```
* **Chức năng:** Dựng 3 trục số thẳng hàng dọc theo cùng một hệ tọa độ gióng thẳng đứng (`dashed vertical alignment lines` tại các điểm biên $1$ và $3$), giúp học sinh nhìn thấy ngay lập tức cách lấy giao hoặc hợp từ trên xuống dưới!

#### 3. Vẽ Biểu đồ Ven 2 hoặc 3 Tập hợp: `\SetTikzVenn`
* **Cú pháp:**
  ```latex
  \SetTikzVenn[
    mode = elements | counts,    % Hiển thị danh sách phần tử hay số lượng phần tử trong từng vùng
    shade-region = intersect     % all | intersect | union | diffA | diffB | none
  ]{<venn-payload-id>}
  ```

---

## 5. VÍ DỤ THỰC TẾ MINH HỌA SỨC MẠNH API (END-TO-END WORKFLOW)

Dưới đây là một bài toán Giao – Hợp – Phần bù tập hợp số thực Toán 10 được giải tự động và vẽ 3 trục số gióng thẳng hàng chỉ bằng **7 dòng lệnh**:

```latex
\documentclass{article}
\usepackage{cornellnote}
\usepackage{fastset}
\usepackage{fastset-tikz-driver}
\usepackage{fastset-table-driver}

\begin{document}

% 1. Khai báo hai tập hợp con của R
\SetNewReal{tapA}{ (-inf; 3] }
\SetNewReal{tapB}{ (1; 7) }

% 2. Tính giao, hợp và phần bù của A trong R
\SetIntersect{tapA}{tapB}{giaoAB}
\SetUnion{tapA}{tapB}{hopAB}
\SetComplement{tapA}{phanBuA}

% 3. Xuất kết quả toán học và vẽ trục số minh họa vào khung CornellGeoSplit
\CornellGeoSplit[width = 7.2cm, height = 4.6cm, grid = none]{
  \SetTikzCompareLines[
    width = 6.6cm,
    labels = { A, B, A \cap B }
  ]{ tapA, tapB, giaoAB }
}{
  \textbf{Kết quả các phép toán tập hợp:}
  \begin{itemize}
    \item $A \cap B = \SetPrint{giaoAB}$.
    \item $A \cup B = \SetPrint{hopAB}$.
    \item $C_{\mathbb{R}} A = \SetPrint{phanBuA}$.
  \end{itemize}
}

\end{document}
```

---

## 6. LỘ TRÌNH PHÁT TRIỂN & KIỂM THỬ (`fastSet` v1.0)

* [ ] **Giai đoạn 1 — Lõi Đại số Khoảng Thực & Quản lý Đầu mút (`L0`–`L3`):**
  * Cài đặt cấu trúc đầu mút `(val, display, is_closed)`, chuẩn hóa hợp rời rạc các khoảng, và các phép toán $\cap, \cup, \setminus, C_{\mathbb{R}}$.
  * *Test:* Kiểm chứng các trường hợp biên tinh vi: $(-\infty; 3] \cap [3; +\infty) = \{3\}$, $(-\infty; 3) \cap [3; +\infty) = \varnothing$, $[-2; 5] \setminus (1; 5] = [-2; 1]$, và $C_{\mathbb{R}}((-\infty; 2) \cup [5; +\infty)) = [2; 5)$.
* [ ] **Giai đoạn 2 — Tập hợp Hữu hạn, Biểu đồ Ven & Logic Mệnh đề (`L4`–`L5`):**
  * Cài đặt phép toán tập hữu hạn, tính vùng giao biểu đồ Ven 2–3 tập, và bộ phân tích biểu thức logic sinh bảng chân trị tự động.
  * *Test:* Kiểm chứng các quy luật De Morgan $\neg(P \land Q) \Leftrightarrow (\neg P \lor \neg Q)$ và luật phản đảo $(P \Rightarrow Q) \Leftrightarrow (\neg Q \Rightarrow \neg P)$ đều trả về `tautology`.
* [ ] **Giai đoạn 3 — Giao diện Người dùng & Drivers (`L6` + `Drivers`):**
  * Hoàn thiện lớp bọc CamelCase `\Set...` / `\Logic...`, driver bảng chân trị `\LogicPrintTruthTable`, và driver TikZ (`\SetTikzNumberLine`, `\SetTikzCompareLines`, `\SetTikzVenn` tương thích `classicbw` của `cornellnote.sty`).