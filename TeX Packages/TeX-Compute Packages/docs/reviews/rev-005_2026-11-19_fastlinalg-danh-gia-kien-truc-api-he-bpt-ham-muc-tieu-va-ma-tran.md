# BÁO CÁO KIỂM TOÁN KIẾN TRÚC & ĐÁNH GIÁ SƯ PHẠM: `fastLinAlg`
## `rev-001`: Đánh Giá Cú Pháp Khai Báo Hệ BPT, Vòng Đời Hàm Mục Tiêu & Sự Cần Thiết Của Module Ma Trận

* **Mã tài liệu:** `REV-FASTLINALG-001`
* **Ngày thực hiện:** `2026-11-19`
* **Chuyên viên đánh giá:** Kiến trúc sư Trưởng LaTeX3 (`expl3`) & Chuyên gia Chương trình Toán THPT GDPT 2018
* **Tài liệu đối chiếu:** `design-002_2026-11-19_api-fastlinalg-lpcompute.md` (v1.2)
* **Phạm vi thẩm định:**
  1. Tính tương thích và đối xứng cú pháp giữa Hệ phương trình (`\LPNewSystem`) và Hệ bất phương trình (`\LPNewRegion` vs `\LPNewIneqSystem`).
  2. Cơ chế hình thành, cấu trúc biểu diễn và vị trí lưu trữ của Hàm mục tiêu tối ưu hóa ($F(x, y)$).
  3. Ý nghĩa toán học, sư phạm và cơ sở kỹ thuật của đối tượng ma trận độc lập (`\LPMatrixNew`).

---

## MỤC LỤC
1. [Vấn đề 1: Cú pháp Khai báo Hệ Bất Phương Trình (`\LPNewRegion` vs `\LPNewIneqSystem`)](#1-vấn-đề-1-cú-pháp-khai-báo-hệ-bất-phương-trình)
   - 1.1. Nguyên nhân lịch sử của việc dùng tên `\LPNewRegion`
   - 1.2. Xung đột nhận thức sư phạm trong GDPT 2018
   - 1.3. Đề xuất chuẩn hóa đối xứng: `\LPNewIneqSystem` và bí danh `\LPNewRegion`
   - 1.4. Bản đồ mạng lưới hàm (API Dependency Graph) liên hệ đến hai khai báo
2. [Vấn đề 2: Hàm Mục Tiêu Tối Ưu Hóa (Objective Function) — Cơ Chế Sinh & Lưu Trữ](#2-vấn-đề-2-hàm-mục-tiêu-tối-ưu-hóa)
   - 2.1. Bản chất toán học của Hàm mục tiêu trong Quy hoạch tuyến tính 2D
   - 2.2. Cơ chế phân tích cú pháp và tạo hàm (Parsing & AST Generation)
   - 2.3. Vị trí lưu trữ hiện tại và hạn chế (Inline vs Object Store)
   - 2.4. Đề xuất kiến trúc lưu trữ 2 pha: Khai báo độc lập `\LPNewObjective` & Payload `lp_optimum`
3. [Vấn đề 3: Ý Nghĩa & Sự Cần Thiết Của Lệnh Khai Báo Ma Trận `\LPMatrixNew`](#3-vấn-đề-3-ý-nghĩa--sự-cần-thiết-của-lệnh-ma-trận)
   - 3.1. Căn cứ chương trình GDPT 2018: Chuyên đề 10.2 (Đại số Ma trận)
   - 3.2. Độc lập hóa dữ liệu: Ma trận là "Công dân hạng nhất" (First-Class Citizen)
   - 3.3. Giải quyết triệt để bài toán tràn số nguyên và giữ vững số học hữu tỉ chính xác `Rat`
   - 3.4. Đòn bẩy cho các bài toán ứng dụng liên môn (Hóa học & Mạch điện)
4. [Kết luận & Khuyến nghị Cập nhật vào Tài liệu Thiết kế](#4-kết-luận--khuyến-nghị-cập-nhật)

---

## 1. VẤN ĐỀ 1: CÚ PHÁP KHAI BÁO HỆ BẤT PHƯƠNG TRÌNH

### 1.1. Nguyên nhân lịch sử của việc dùng tên `\LPNewRegion`

Trong lý thuyết Quy hoạch tuyến tính kinh điển (*Linear Programming*), mọi bài toán tối ưu 2 chiều đều bắt đầu từ một **Miền ràng buộc** (Constraint Region / Feasible Region). 
Khi thiết kế ban đầu gói `fastLinAlg` (tên ghép của *Fast Linear Algebra* và *Linear Programming Compute*), tác giả xuất phát từ góc nhìn của bài toán tối ưu:
* Đầu vào của thuật toán cắt đa giác lồi Sutherland–Hodgman là các nửa mặt phẳng nhằm xác định một **miền hình học**.
* Do đó, lệnh được đặt tên là `\LPNewRegion` nhằm thể hiện mục đích tối hậu: *"Tạo ra một miền khả thi (feasible region) để sau đó tìm đỉnh và tối ưu hóa hàm mục tiêu"*.

### 1.2. Xung đột nhận thức sư phạm trong GDPT 2018

Tuy nhiên, khi đưa gói vào thực tế giảng dạy chương trình GDPT 2018, thiết kế này bộc lộ một **xung đột nhận thức (Cognitive Friction)** nghiêm trọng đối với giáo viên:

```text
[ Chương trình GDPT 2018 - SGK Toán 10 ]
   ├── Bài 1: Bất phương trình bậc nhất hai ẩn
   └── Bài 2: Hệ bất phương trình bậc nhất hai ẩn (Dạy độc lập, thuần túy đại số)

[ Chuyên đề học tập Toán 12 ]
   └── Chuyên đề 12.2: Vận dụng hệ BPT bậc nhất hai ẩn để giải bài toán quy hoạch tuyến tính
```

* **Giai đoạn lớp 10:** Học sinh và giáo viên học khái niệm **"Hệ bất phương trình"** trước khi biết đến khái niệm "Quy hoạch tuyến tính". Giáo viên chỉ muốn soạn một đề bài: *"Biểu diễn miền nghiệm của hệ bất phương trình sau trên mặt phẳng tọa độ"*.
* Khi đó, việc bắt buộc giáo viên phải gõ lệnh `\LPNewRegion` tạo cảm giác xa lạ, không tự nhiên, vì họ đang dạy *"Hệ bất phương trình"* chứ chưa dạy *"Bài toán tối ưu miền"*.
* Hơn nữa, việc có `\LPNewSystem` (cho hệ phương trình) nhưng lại không có `\LPNewIneqSystem` (cho hệ bất phương trình) gây ra sự **bất đối xứng cú pháp (Syntax Asymmetry)**, khiến người dùng khó nhớ và dễ nhầm lẫn.

### 1.3. Đề xuất chuẩn hóa đối xứng: `\LPNewIneqSystem` và `\LPNewRegion`

Để hệ thống vừa phản ánh chính xác ngôn ngữ sư phạm SGK, vừa giữ được tính chuyên sâu của bài toán Quy hoạch tuyến tính, gói cần chuẩn hóa như sau:

1. **`\LPNewIneqSystem`** là **tên lệnh chính thức (Canonical Name)** đại diện cho việc khai báo một Hệ bất phương trình.
2. **`\LPNewRegion`** được giữ lại với tư cách là **Bí danh ngữ nghĩa (Semantic Alias)** tương đương 100%, phục vụ các bài toán Chuyên đề 12.2 Quy hoạch tuyến tính.

```latex
% Khai báo chính thức chuẩn SGK Toán 10:
\LPNewIneqSystem[vars = {x, y}, window = {-2:8, -2:8}]{heBPT1}{
  x + 2y <= 10,
  2x + y <= 11,
  x >= 0,
  y >= 0
}

% Alias tương đương 100% trong Chuyên đề 12.2:
\let\LPNewRegion\LPNewIneqSystem
```

---

### 1.4. Bản đồ mạng lưới hàm (API Dependency Graph) liên hệ đến hai khai báo

Hai lệnh khai báo này là "Cửa ngõ dữ liệu" (Data Ingestion Gateways) dẫn dắt 2 luồng tính toán hoàn toàn độc lập nhưng chia sẻ chung tầng nền tảng số học `Rat` và Parser:

```mermaid
flowchart TD
    subgraph Shared["Tầng Nền Tảng Dùng Chung"]
        L0["Core.Kernel (Số học Rat p/q)"]
        L1["Core.Parser (Phân tích cú pháp tự nhiên)"]
    end

    subgraph Branch1["Phân Hệ 1: Hệ Phương Trình (Equality System)"]
        A1["\\LPNewSystem<br/><i>(Khai báo hệ PT)</i>"]
        B1["\\LPSolveSystem<br/><i>(Khử Gauss-Jordan)</i>"]
        B2["\\LPAnalyzeParamSystem<br/><i>(Biện luận tham số m)</i>"]
        P1["Payload: linear_system"]
        C1["\\LPGetSolution, \\LPGetVar"]
        D1["\\LPPrintGaussSteps<br/>\\LPPrintParamDiscussion<br/>\\LPCasioSystemKeys<br/>\\LPBalanceChemEq"]
    end

    subgraph Branch2["Phân Hệ 2: Hệ Bất Phương Trình & Miền Nghiệm (Inequality System)"]
        A2["\\LPNewIneqSystem / \\LPNewRegion<br/><i>(Khai báo hệ BPT)</i>"]
        B3["\\LPAnalyzeRegion<br/><i>(Cắt Sutherland-Hodgman)</i>"]
        B4["\\LPOptimize<br/><i>(Tối ưu hàm F(x,y))</i>"]
        P2["Payload: lp_region"]
        P3["Payload: lp_optimum"]
        C2["\\LPGetMax, \\LPGetMin, \\LPGetMaxAt"]
        D2["\\LPExplainRegionSteps<br/>\\LPPrintVertexTable<br/>\\LPPrintVertexList"]
        E2["\\LPBuildTrueFalse<br/>\\LPFormatShortAnswer"]
        F2["\\LPTikzDrawRegion<br/>\\LPTikzTestPoint"]
    end

    L0 --> L1
    L1 --> A1
    L1 --> A2

    A1 -->|Registry L2| B1
    A1 -->|Registry L2| B2
    B1 --> P1
    B2 --> P1
    P1 --> C1
    P1 --> D1

    A2 -->|Registry L2| B3
    B3 --> P2
    P2 --> B4
    B4 --> P3
    P2 --> D2
    P3 --> C2
    P3 --> D2
    P3 --> E2
    P2 --> F2
```

#### Bảng đối chiếu chức năng giữa 2 phân hệ:

| Đặc tính | Phân hệ 1: `\LPNewSystem` | Phân hệ 2: `\LPNewIneqSystem` (hay `\LPNewRegion`) |
| :--- | :--- | :--- |
| **Dấu quan hệ** | Duy nhất dấu đẳng thức `=` | 4 loại quan hệ: `<=`, `>=`, `<`, `>` |
| **Mục tiêu nghiệm** | Tìm điểm nghiệm rời rạc $(x_0; y_0; z_0)$ hoặc không gian nghiệm affine tham số $t$. | Tìm miền hình học (đa giác lồi 2D bao bởi các nửa mặt phẳng). |
| **Thuật toán xử lý** | Khử Gauss-Jordan / Ma trận bổ sung $[A \mid B]$ / Định thức Cramer. | Sutherland–Hodgman Polygon Clipping / Sắp xếp đỉnh ngược chiều kim đồng hồ (CCW). |
| **Payload cốt lõi** | `linear_system` | `lp_region` và `lp_optimum` |
| **Đầu ra sư phạm** | Vết biến đổi hàng ma trận, biện luận $m$, phím bấm CASIO fx-580/880. | Văn bản 3 bước thử điểm $O(0;0)$ chuẩn SGK, bảng đỉnh, trắc nghiệm Đúng/Sai, ô trả lời ngắn $\le 4$ ký tự. |
| **Đầu ra đồ họa** | Không có (hoặc ma trận `nicematrix`). | Đồ thị TikZ trực quan: gạch chéo phần loại, tô miền nghiệm, kẻ đường dóng, vẽ điểm thử. |

---

## 2. VẤN ĐỀ 2: HÀM MỤC TIÊU TỐI ƯU HÓA (OBJECTIVE FUNCTION)

### 2.1. Bản chất toán học của Hàm mục tiêu trong Quy hoạch tuyến tính 2D

Trong bài toán Quy hoạch tuyến tính 2D (Toán 10 & Chuyên đề 12.2), hàm mục tiêu luôn có dạng tuyến tính tổng quát:
$$F(x, y) = c_1 x + c_2 y + c_0$$
* Về mặt hình học, mỗi giá trị $F(x, y) = k$ tương ứng với một **đường thẳng đồng mức (level line)** $d_k: c_1 x + c_2 y + c_0 = k$.
* Định lý cơ bản của Quy hoạch tuyến tính khẳng định: Nếu miền chấp nhận được $\mathcal{D}$ là một đa giác lồi bị chặn thì giá trị lớn nhất và giá trị nhỏ nhất của $F(x, y)$ trên $\mathcal{D}$ luôn đạt được tại ít nhất một trong các **đỉnh** của đa giác đó.

### 2.2. Cơ chế phân tích cú pháp và tạo hàm (Parsing & AST Generation)

Hàm mục tiêu được khởi tạo thông qua quy trình phân tích cú pháp tại Tầng `L1` (`Core.Parser`):

```text
Chuỗi người dùng: "4x + 5y - 3"
       │
       ▼ (Tokenization & Lexing)
[ {coeff: 4, var: "x"}, {coeff: 5, var: "y"}, {coeff: -3, var: ""} ]
       │
       ▼ (Normalization qua Core.Kernel - Số học Rat)
Vector trọng số:  c_x = 4/1,  c_y = 5/1,  offset = -3/1
```

* Biểu thức được chuẩn hóa thành một `prop` chứa các hệ số hữu tỉ `Rat` chính xác tuyệt đối, không dùng số thực dấu phẩy động nhằm triệt tiêu hoàn toàn sai số máy tính.

### 2.3. Vị trí lưu trữ hiện tại và hạn chế (Inline vs Object Store)

* **Hiện trạng v1.1:**
  Hàm mục tiêu đang được truyền **trực tiếp dạng inline** trong lệnh `\LPOptimize`:
  ```latex
  \LPOptimize[goal = max]{mien1}{ 4x + 5y }{toiUu1}
  ```
  * *Hạn chế:*
    1. **Vi phạm nguyên tắc DRY (Don't Repeat Yourself):** Khi giáo viên muốn vẽ đường thẳng đồng mức di động qua lệnh `\LPTikzLevelLine`, hoặc muốn so sánh cùng một hàm mục tiêu $F(x, y)$ trên 2 miền ràng buộc khác nhau (bài toán thay đổi nguồn lực sản xuất), họ buộc phải gõ lại chuỗi `"4x + 5y"`.
    2. **Không tái sử dụng được đối tượng:** Không thể đặt tên độc lập cho hàm mục tiêu (ví dụ đặt tên `LoiNhuan` hay `ChiPhi`).

### 2.4. Đề xuất kiến trúc lưu trữ 2 pha chuẩn hóa

Để tối ưu hóa kiến trúc, hệ thống cần hỗ trợ song song 2 cách tiếp cận:

#### Pha 1: Khai báo độc lập (Named Objective Function)
Cung cấp lệnh khai báo riêng `\LPNewObjective`:
```latex
\LPNewObjective[vars = {x, y}]{LoiNhuan}{ 4x + 5y }
```
* **Vị trí lưu trữ:** Lưu tại Registry `L2` (`Core.ObjectStore`) trong biến toàn cục `\g__fastlinalg_obj_<id>_prop` với các trường:
  * `vars`: Danh sách ẩn (`{x, y}`).
  * `coeff_x_rat`, `coeff_y_rat`, `offset_rat`: Các hệ số dạng phân số `Rat`.
  * `display_tex`: Chuỗi TeX chuẩn (`4x + 5y`).
  * `gradient_vec`: Vector pháp tuyến $(c_1, c_2)$ chỉ hướng tăng nhanh nhất của hàm số.

#### Pha 2: Thực thi tối ưu & Lưu trữ trong Payload
Khi gọi lệnh tối ưu hóa:
```latex
% Cách 1: Dùng ID hàm mục tiêu đã khai báo
\LPOptimize{mien1}{LoiNhuan}{toiUu1}

% Cách 2: Dùng biểu thức inline trực tiếp (tiện dụng viết nhanh)
\LPOptimize{mien1}{ 4x + 5y }{toiUu1}
```
* **Vị trí lưu trữ sau khi tính toán:**
  Toàn bộ kết quả cực trị được đóng gói vĩnh viễn vào **Payload Contract `lp_optimum`** tại `\g__fastlinalg_payload_<toiUu1>_prop`, chứa:
  * `objective_tex`: Chuỗi công thức hàm mục tiêu.
  * `max_val`, `max_display`, `max_at`: Giá trị lớn nhất và danh sách đỉnh đạt $\max$.
  * `min_val`, `min_display`, `min_at`: Giá trị nhỏ nhất và danh sách đỉnh đạt $\min$.
  * `vertex_table`: Bảng tính chi tiết giá trị $F(x_k, y_k)$ tại từng đỉnh phục vụ in tự luận.

---

## 3. VẤN ĐỀ 3: Ý NGHĨA & SỰ CẦN THIẾT CỦA LỆNH MA TRẬN `\LPMatrixNew`

Nhiều người dùng băn khoăn: *"Một gói chuyên về Hệ phương trình và Quy hoạch tuyến tính tại sao lại cần thêm lệnh khai báo ma trận `\LPMatrixNew`?"*

Dưới đây là 4 lý do sống còn về mặt toán học, chương trình giáo dục và kỹ thuật phần mềm:

### 3.1. Căn cứ chương trình GDPT 2018: Chuyên đề 10.2 (Đại số Ma trận)

Trước năm 2018, ma trận hoàn toàn vắng bóng trong chương trình phổ thông. **Nhưng từ Chương trình GDPT 2018 (Thông tư 32/2018/TT-BGDĐT), Ma trận đã chính thức trở thành nội dung bắt buộc trong Chuyên đề học tập Toán 10 (Chuyên đề 10.2):**

Học sinh lớp 10 học các nội dung sau:
1. Định nghĩa ma trận kích thước $m \times n$, ma trận hàng, ma trận cột, ma trận vuông, ma trận không, ma trận đơn vị $I$.
2. **Các phép toán ma trận:** Phép cộng, phép trừ hai ma trận cùng kích thước; phép nhân ma trận với một số; **phép nhân hai ma trận** $A_{m \times k} \cdot B_{k \times n}$.
3. Biểu diễn hệ phương trình bậc nhất ba ẩn dưới dạng phương trình ma trận:
   $$A \cdot X = B \implies \begin{pmatrix} a_{11} & a_{12} & a_{13} \\ a_{21} & a_{22} & a_{23} \\ a_{31} & a_{32} & a_{33} \end{pmatrix} \begin{pmatrix} x \\ y \\ z \end{pmatrix} = \begin{pmatrix} b_1 \\ b_2 \\ b_3 \end{pmatrix}$$
4. Ứng dụng ma trận giải bài toán kinh tế (mô hình I/O Leontief đơn giản), bài toán Vật lí (mạng điện) và Hóa học.

$\implies$ **Nếu không có `\LPMatrixNew` và nhóm lệnh ma trận, giáo viên dạy Chuyên đề 10.2 không thể soạn bài tập về ma trận bằng gói này!**

### 3.2. Độc lập hóa dữ liệu: Ma trận là "Công dân hạng nhất" (First-Class Citizen)

Trong nhiều gói TeX cũ, ma trận chỉ được coi là "công cụ nội bộ" giấu kín bên trong thuật toán khử Gauss. 
Kiến trúc của `fastLinAlg` nâng ma trận thành một **Đối tượng Độc lập có vòng đời riêng biệt**:
* **Khai báo:** `\LPMatrixNew[rows=3, cols=3]{A}{1, 2, -1; 2, 0, 1; 3, 1, 2}`
* **Tính toán:** `\LPMatrixOp[op=mul]{AB}{A}{B}` hoặc `\LPMatrixOp[op=inv]{A_inv}{A}`
* **Trích xuất:** `\LPGetMatrixDet{A}` (tính $\det A$), `\LPGetMatrixRank{A}` (tính hạng ma trận).
* **Hiển thị:** `\LPPrintMatrix[style=pmatrix]{A}`.

Giáo viên không cần phải gõ thủ công hàng chục dấu `&` và `\\` trong môi trường `pmatrix` vốn rất dễ nhầm lẫn.

### 3.3. Giải quyết triệt để bài toán tràn số nguyên và giữ vững số học hữu tỉ chính xác `Rat`

Khi nhân hai ma trận chứa phân số (ví dụ ma trận nghịch đảo $A^{-1}$), các công cụ LaTeX thông thường hoặc PGF/TikZ math sẽ ép về số thực dấu phẩy động và làm tròn số (ví dụ $1/3 \approx 0.333333$). Điều này hoàn toàn phá vỡ tính chính xác sư phạm của đề thi Toán.

`\LPMatrixNew` lưu trữ toàn bộ các phần tử ma trận dưới dạng **phân số rút gọn `Rat`** $\frac{p}{q}$ (`l3fp` integer ratio hoặc Euclid reduction). Mọi phép nhân ma trận, tính định thức bằng định nghĩa hoặc khử Gauss đều cho kết quả phân số tối giản chính xác tuyệt đối.

### 3.4. Đòn bẩy cho các bài toán ứng dụng liên môn

Cả hai bài toán ứng dụng thực tế đỉnh cao của Chuyên đề 10.2 đều dựa trên nền tảng của `\LPMatrixNew`:
1. **Bài toán Mạng điện một chiều (Định luật Kirchhoff):**
   Lập ma trận điện trở và nguồn điện theo phương trình $R \cdot I = U$, giải tìm vector cường độ dòng điện $I$.
2. **Bài toán Cân bằng phản ứng Hóa học (`\LPBalanceChemEq`):**
   Mỗi chất phản ứng được biểu diễn bằng một vector cột số lượng nguyên tử. Ghép các vector này lại tạo thành **Ma trận nguyên tố (Elemental Matrix)** $A$. Nghiệm cân bằng phương trình chính là việc tìm một vector nguyên dương thuộc không gian hạt nhân (nullspace):
   $$A \cdot \vec{x} = \vec{0}, \quad \vec{x} \in \mathbb{N}_{>0}^n$$

Nếu không có cấu trúc dữ liệu ma trận từ `\LPMatrixNew`, các thuật toán tìm cơ sở nullspace trên số nguyên không thể thực thi được.

---

## 4. KẾT LUẬN & KHUYẾN NGHỊ CẬP NHẬT

Qua phân tích kiểm toán chuyên sâu, chúng tôi đưa ra 3 khuyến nghị kiến trúc cụ thể để bổ sung vào tài liệu đặc tả `design-002_2026-11-19_api-fastlinalg-lpcompute.md`:

1. **Chuẩn hóa đối xứng cú pháp hệ phương trình / bất phương trình:**
   * Cập nhật `\LPNewIneqSystem` làm tên gọi chuẩn mực trong nhóm Nhóm A (Khai báo), đồng thời xác nhận `\LPNewRegion` là bí danh ngữ nghĩa (alias) tương đương 100%.
   * Thể hiện rõ nét mối liên hệ tương ứng: `\LPNewSystem` (Hệ PT đẳng thức) $\leftrightarrow$ `\LPNewIneqSystem` (Hệ BPT).
2. **Mở rộng kiến trúc Hàm mục tiêu:**
   * Bổ sung lệnh `\LPNewObjective` cho phép đặt tên và lưu trữ hàm mục tiêu độc lập trong `Core.ObjectStore` (Tầng `L2`).
   * Cho phép `\LPOptimize` nhận cả ID hàm mục tiêu lẫn biểu thức inline.
3. **Củng cố vị thế của Module Ma trận (`\LPMatrixNew`):**
   * Khẳng định module ma trận là thành phần bắt buộc để bao phủ 100% mục tiêu của **Chuyên đề 10.2 GDPT 2018**, chứ không phải là tính năng mở rộng tùy chọn.
