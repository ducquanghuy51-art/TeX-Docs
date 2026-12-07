# BÁO CÁO ĐÁNH GIÁ KIẾN TRÚC & GIẢI TRÌNH SƯ PHẠM: `fastLinAlg`
## `rev-002`: Bản Đồ Động Cơ Solvers, Biện Luận Tham Số $m$, Quy Trình Giải Bất Phương Trình & Mở Rộng Đại Số Ma Trận

* **Mã tài liệu:** `REV-FASTLINALG-002`
* **Ngày thực hiện:** `2026-11-19`
* **Chuyên viên đánh giá:** Kiến trúc sư Trưởng LaTeX3 (`expl3`) & Chuyên gia Chương trình Toán THPT GDPT 2018
* **Tài liệu tham chiếu:**
  * `design-002_2026-11-19_api-fastlinalg-lpcompute.md` (v1.3)
  * `rev-001_2026-11-19_danh_gia_kien_truc_api_he_bpt_ham_muc_tieu_va_ma_tran.md`
* **Nội dung giải trình:**
  1. Phân loại và giải thích toàn diện hệ thống các Solver (Tầng `L4`): Solver nào giải bài toán gì?
  2. Bản chất và cơ chế hoạt động của lệnh biện luận tham số `\LPAnalyzeParamSystem`.
  3. Quy trình thực tế để giải bất phương trình và hệ bất phương trình bậc nhất hai ẩn.
  4. Mối quan hệ giữa `\LPAnalyzeRegion` với `\LPNewRegion` và đề xuất chuẩn hóa đối xứng `\LPAnalyzeIneqSystem`.
  5. Khả năng và lộ trình mở rộng các phép toán ma trận cho `\LPMatrixOp`.

---

## MỤC LỤC
1. [Bản Đồ Phân Loại Động Cơ Solvers (Tầng L4)](#1-bản-đồ-phân-loại-động-cơ-solvers-tầng-l4)
   - 1.1. Tổng quan 5 bộ giải cốt lõi
   - 1.2. Ma trận đối chiếu Solver $\to$ Đối tượng $\to$ Lệnh kích hoạt $\to$ Payload
2. [Biện Luận Hệ Phương Trình Chứa Tham Số $m$ (`\LPAnalyzeParamSystem`)](#2-biện-luận-hệ-phương-trình-chứa-tham-số-m)
   - 2.1. Khẳng định bản chất và phạm vi ứng dụng
   - 2.2. Cơ chế giải thuật Cramer và phân loại 3 trường hợp
   - 2.3. Ví dụ minh họa xuất lời giải tự luận chuẩn SGK
3. [Quy Trình Giải Bất Phương Trình & Hệ Bất Phương Trình 2 Ẩn](#3-quy-trình-giải-bất-phương-trình--hệ-bất-phương-trình-2-ẩn)
   - 3.1. Bản chất nghiệm hình học của BPT 2 ẩn trong GDPT 2018
   - 3.2. Quy trình 3 bước: Khai báo $\to$ Giải $\to$ Trình bày
   - 3.3. Giải BPT đơn lẻ vs Giải hệ BPT
4. [Chuẩn Hóa Đối Xứng: `\LPAnalyzeRegion` vs `\LPAnalyzeIneqSystem`](#4-chuẩn-hóa-đối-xứng-lpanalyzeregion-vs-lpanalyzeineqsystem)
   - 4.1. Mối quan hệ giữa lệnh phân tích và lệnh khởi tạo
   - 4.2. Đề xuất cặp lệnh chuẩn đối xứng: `\LPNewIneqSystem` $\leftrightarrow$ `\LPAnalyzeIneqSystem`
5. [Mở Rộng Hệ Thống Phép Toán Ma Trận Cho `\LPMatrixOp`](#5-mở-rộng-hệ-thống-phép-toán-ma-trận-cho-lpmatrixop)
   - 5.1. Hiện trạng các phép toán đã có
   - 5.2. Đề xuất 7 phép toán mở rộng cấp thiết theo Chuyên đề 10.2 & ĐGNL
6. [Tổng Hợp Khuyến Nghị Cập Nhật](#6-tổng-hợp-khuyến-nghị-cập-nhật)

---

## 1. BẢN ĐỒ PHÂN LOẠI ĐỘNG CƠ SOLVERS (TẦNG L4)

Trong kiến trúc 7 tầng của `fastLinAlg`, **Tầng `L4` (`Core.Solvers.*`)** là trung tâm tính toán toán học. Mỗi Solver là một mô-đun độc lập, chỉ nhận dữ liệu đã được chuẩn hóa từ Tầng `L1` (Parser) và lưu tại `L2` (ObjectStore), sau đó thực thi thuật toán trên trường số hữu tỉ `Rat` (`L0`) và đóng gói thành Payload chuẩn hóa (`L5`).

```mermaid
flowchart TD
    subgraph L4["TẦNG L4: CÁC BỘ GIẢI ĐỘC LẬP (CORE.SOLVERS)"]
        S1["1. Core.Solvers.GaussJordan<br/><i>Khử Gauss ma trận bổ sung [A|B]</i>"]
        S2["2. Core.Solvers.ParametricLinear<br/><i>Định thức Cramer chứa tham số m</i>"]
        S3["3. Core.Solvers.HalfPlane2D<br/><i>Cắt đa giác lồi Sutherland-Hodgman</i>"]
        S4["4. Core.Solvers.Simplex2D & Objective<br/><i>Quét đỉnh đa giác tối ưu F(x,y)</i>"]
        S5["5. Core.Solvers.MatrixAlgebra<br/><i>Đại số ma trận hữu tỉ & Nullspace</i>"]
    end

    Input1["Hệ PT hằng số: 2x + y = 3..."] --> S1
    Input2["Hệ PT tham số: mx + y = 2..."] --> S2
    Input3["Hệ BPT 2 ẩn: x + 2y <= 10..."] --> S3
    Input4["Miền nghiệm + F(x,y) = 4x + 5y"] --> S4
    Input5["Ma trận: A, B..."] --> S5

    S1 --> P1["linear_system payload"]
    S2 --> P1
    S3 --> P2["lp_region payload"]
    S4 --> P3["lp_optimum payload"]
    S5 --> P4["matrix_result payload"]
```

---

### 1.1. Chi tiết từng Solver giải quyết bài toán gì

#### 1. `Core.Solvers.GaussJordan` (Bộ giải Khử Gauss-Jordan & Lưu vết Biến đổi)
* **Giải bài toán:** Hệ phương trình tuyến tính $n$ ẩn có hệ số hằng số (trọng tâm là hệ 2 ẩn lớp 9 và hệ 3 ẩn Chuyên đề 10.2).
* **Thuật toán lõi:** Khử toàn phần Gauss-Jordan trên ma trận bổ sung $[A \mid B]$ đưa về dạng bậc thang rút gọn (RREF) trên trường số hữu tỉ $\mathbb{Q}$ (`Rat`).
* **Đầu ra:** Phân loại chính xác 3 trạng thái nghiệm:
  * `unique`: Nghiệm duy nhất dạng phân số tối giản $\left(\frac{p_1}{q_1}, \frac{p_2}{q_2}, \dots\right)$.
  * `infinite`: Vô số nghiệm, tự động biểu diễn nghiệm tổng quát theo ẩn tự do tham số $t$.
  * `inconsistent`: Vô nghiệm (phát hiện hàng mâu thuẫn $0 = c \neq 0$).
* **Đặc tính sư phạm:** Lưu lại vết từng bước biến đổi hàng sơ cấp ($d_2 \leftarrow d_2 - 2d_1$) phục vụ in bảng bài giải mẫu chuẩn SGK.
* **Lệnh kích hoạt:** `\LPSolveSystem`.

#### 2. `Core.Solvers.ParametricLinear` (Bộ giải Biện luận Hệ Tham Số $m$)
* **Giải bài toán:** Hệ phương trình bậc nhất $2 \times 2$ (Toán 9) hoặc $3 \times 3$ (Chuyên đề 10) có chứa tham số $m$ ở dạng bậc nhất: $(am+b)x + (cm+d)y = em+f$.
* **Thuật toán lõi:** Tính các định thức Cramer $D(m), D_x(m), D_y(m), D_z(m)$ dưới dạng đa thức theo $m$. Tìm nghiệm của phương trình $D(m) = 0$ để xác định các giá trị tới hạn (critical values), từ đó phân tích dấu và phân nhánh biện luận.
* **Đầu ra:** Cây phân nhánh 3 trường hợp ($D \neq 0$, $D = 0 \land \exists D_i \neq 0$, $D = D_x = D_y = 0$).
* **Lệnh kích hoạt:** `\LPAnalyzeParamSystem`.

#### 3. `Core.Solvers.HalfPlane2D` (Bộ giải Giao Nửa Mặt Phẳng 2D)
* **Giải bài toán:** Hệ bất phương trình bậc nhất hai ẩn (Toán 10) — tìm miền nghiệm hình học trên mặt phẳng $Oxy$.
* **Thuật toán lõi:** Thuật toán cắt đa giác lồi Sutherland–Hodgman (*Sutherland–Hodgman Polygon Clipping Algorithm*). Bắt đầu từ cửa sổ bao (`window`), lần lượt dùng từng đường thẳng bờ $a_i x + b_i y = c_i$ cắt tỉa đa giác hiện tại, loại bỏ các đỉnh vi phạm bất đẳng thức, tính giao điểm mới trên số hữu tỉ `Rat` và sắp xếp các đỉnh theo chiều ngược kim đồng hồ (CCW).
* **Đầu ra:** Trạng thái miền (`bounded` - đa giác bị chặn, `unbounded` - miền mở vô hạn, `empty` - hệ vô nghiệm), tọa độ các đỉnh chính xác, và điểm thử sư phạm $O(0;0)$.
* **Lệnh kích hoạt:** `\LPAnalyzeIneqSystem` (hoặc bí danh `\LPAnalyzeRegion`).

#### 4. `Core.Solvers.Simplex2D` & `Core.Objective` (Bộ giải Tối ưu hóa Tuyến tính 2D)
* **Giải bài toán:** Bài toán Quy hoạch tuyến tính 2D (Toán 10 & Chuyên đề 12.2): Tìm GTLN ($\max$) và GTNN ($\min$) của biểu thức $F(x, y) = c_1 x + c_2 y + c_0$ trên miền đa giác nghiệm.
* **Thuật toán lõi:** Dựa trên Định lý cơ bản của Quy hoạch tuyến tính: Cực trị của hàm mục tiêu tuyến tính trên miền đa giác lồi luôn đạt được tại ít nhất một trong các **đỉnh**. Solver duyệt và đánh giá chính xác giá trị $F(x_k, y_k)$ tại mọi đỉnh, so sánh phân số `Rat` để tìm cực trị, đồng thời kiểm tra tính bị chặn trên miền mở bằng vector gradient $\nabla F = (c_1, c_2)$.
* **Đầu ra:** Giá trị $\max F, \min F$, tọa độ đỉnh đạt cực trị và bảng so sánh giá trị tại tất cả các đỉnh (`vertex_table`).
* **Lệnh kích hoạt:** `\LPOptimize`.

#### 5. `Core.Solvers.MatrixAlgebra` (Bộ giải Đại số Ma trận)
* **Giải bài toán:** Các phép toán ma trận trong Chuyên đề 10.2: Nhân hai ma trận $A \cdot B$, ma trận nghịch đảo $A^{-1}$, định thức $\det A$, hạng $\operatorname{rank} A$, và tìm cơ sở không gian triệt tiêu (`nullspace basis`) để giải bài toán cân bằng phản ứng Hóa học và mạng điện Kirchhoff.
* **Lệnh kích hoạt:** `\LPMatrixOp`, `\LPBalanceChemEq`.

---

### 1.2. Ma trận đối chiếu tổng hợp các Solver

| STT | Tên Solver | Giải quyết bài toán gì | Lệnh kích hoạt | Payload sinh ra | Ứng dụng trong GDPT 2018 |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **1** | `GaussJordan` | Hệ phương trình tuyến tính hằng số | `\LPSolveSystem` | `linear_system` | Toán 9 & Chuyên đề 10.2 (Hệ 3 ẩn) |
| **2** | `ParametricLinear` | Hệ phương trình chứa tham số $m$ | `\LPAnalyzeParamSystem` | `linear_system` | Toán 9 & Đề kiểm tra định kỳ |
| **3** | `HalfPlane2D` | Hệ bất phương trình bậc nhất hai ẩn | `\LPAnalyzeIneqSystem`<br>*(alias `\LPAnalyzeRegion`)* | `lp_region` | Toán 10 (Bài 2: Hệ BPT 2 ẩn) |
| **4** | `Simplex2D` | Tối ưu hóa hàm mục tiêu $F(x,y)$ | `\LPOptimize` | `lp_optimum` | Chuyên đề 12.2 (Quy hoạch tuyến tính) |
| **5** | `MatrixAlgebra` | Đại số ma trận & Ứng dụng liên môn | `\LPMatrixOp`<br>`\LPBalanceChemEq` | `matrix_result`<br>`linear_system` | Chuyên đề 10.2 (Ma trận, Hóa học, Mạch điện) |

---

## 2. BIỆN LUẬN HỆ PHƯƠNG TRÌNH CHỨA THAM SỐ $m$ (`\LPAnalyzeParamSystem`)

### 2.1. Khẳng định bản chất và phạm vi ứng dụng
**ĐÚNG HOÀN TOÀN.** Lệnh `\LPAnalyzeParamSystem` được thiết kế chuyên biệt để **giải và biện luận số nghiệm của hệ phương trình bậc nhất theo tham số $m$**.

Đây là dạng toán kinh điển chiếm từ $1.0$ đến $1.5$ điểm trong cấu trúc đề thi tuyển sinh vào lớp 10 THPT môn Toán (Toán 9) và các bài kiểm tra chuyên đề Toán 10.

### 2.2. Cơ chế giải thuật Cramer và phân loại 3 trường hợp
Khi người dùng khai báo:
```latex
\LPAnalyzeParamSystem[param = m, vars = {x, y}]{heThamSo1}{solParam1}{
  m*x + y = 2,
  x + m*y = 2
}
```
Bộ giải `Core.Solvers.ParametricLinear` sẽ thực hiện quy trình toán học tự động:
1. **Tính các định thức Cramer dưới dạng đa thức theo $m$:**
   $$D = \begin{vmatrix} m & 1 \\ 1 & m \end{vmatrix} = m^2 - 1$$
   $$D_x = \begin{vmatrix} 2 & 1 \\ 2 & m \end{vmatrix} = 2m - 2, \quad D_y = \begin{vmatrix} m & 2 \\ 1 & 2 \end{vmatrix} = 2m - 2$$
2. **Tìm các điểm tới hạn (Critical Values):**
   $$D = 0 \iff m^2 - 1 = 0 \iff m = 1 \quad \text{hoặc} \quad m = -1$$
3. **Phân nhánh biện luận hoàn chỉnh theo đúng chuẩn SGK:**
   * **Trường hợp 1 ($D \neq 0 \iff m \neq \pm 1$):**
     Hệ có nghiệm duy nhất:
     $$x = \frac{D_x}{D} = \frac{2(m-1)}{(m-1)(m+1)} = \frac{2}{m+1}, \quad y = \frac{D_y}{D} = \frac{2}{m+1}$$
   * **Trường hợp 2 ($m = 1$):**
     Ta có $D = 0$, $D_x = 0$, $D_y = 0$. Thay $m = 1$ vào hệ, ta được phương trình $x + y = 2$.
     $\implies$ Hệ có vô số nghiệm dạng $(t;\; 2-t)$ với $t \in \mathbb{R}$.
   * **Trường hợp 3 ($m = -1$):**
     Ta có $D = 0$ nhưng $D_x = 2(-1) - 2 = -4 \neq 0$.
     $\implies$ Hệ phương trình vô nghiệm.

### 2.3. Trình bày bài giải tự động
Sau khi bộ giải thực thi, giáo viên chỉ cần gọi lệnh hiển thị:
```latex
\LPPrintParamDiscussion[style = textbook]{solParam1}
```
Hệ thống sẽ xuất ra toàn bộ đoạn văn bản tự luận 3 trường hợp nêu trên, hoàn toàn chính xác về mặt toán học và ngữ pháp tiếng Việt.

---

## 3. QUY TRÌNH GIẢI BẤT PHƯƠNG TRÌNH & HỆ BẤT PHƯƠNG TRÌNH 2 ẨN

### 3.1. Bản chất nghiệm hình học của BPT 2 ẩn trong GDPT 2018
Khác với bất phương trình 1 ẩn $f(x) \ge 0$ (nghiệm là các khoảng/đoạn trên trục số), nghiệm của bất phương trình hoặc hệ bất phương trình bậc nhất 2 ẩn trong mặt phẳng tọa độ $Oxy$ luôn là **hình học nửa mặt phẳng**:
* Nghiệm của **1 bất phương trình** $ax + by \le c$: Là một **nửa mặt phẳng** có bờ là đường thẳng $d: ax + by = c$.
* Nghiệm của **hệ bất phương trình**: Là **giao của các nửa mặt phẳng**, tạo thành một miền nghiệm (có thể là đa giác lồi bị chặn, miền mở không bị chặn, hoặc miền rỗng).

### 3.2. Quy trình 3 bước chuẩn mực để giải hệ BPT trong `fastLinAlg`

```text
  [ BƯỚC 1: KHAI BÁO ]           [ BƯỚC 2: GIẢI TOÁN ]              [ BƯỚC 3: XUẤT KẾT QUẢ ]
\LPNewIneqSystem{he1}{...} ───> \LPAnalyzeIneqSystem{he1}{pl} ───> ┌─ \LPExplainRegionSteps (Tự luận)
                                                                   ├─ \LPPrintVertexList (Danh sách đỉnh)
                                                                   └─ \LPTikzDrawRegion (Vẽ đồ thị TikZ)
```

#### Bước 1: Khai báo hệ bất phương trình
Sử dụng lệnh `\LPNewIneqSystem` (hoặc `\LPNewRegion`):
```latex
\LPNewIneqSystem[vars = {x, y}, window = {-1:6, -1:5}]{heBPT_Mau}{
  2x + y <= 4,
  x - y <= 1,
  x >= 0,
  y >= 0
}
```

#### Bước 2: Kích hoạt bộ giải hình học
Gọi lệnh phân tích miền nghiệm:
```latex
\LPAnalyzeIneqSystem[vertex-labels = {O, A, B, C}]{heBPT_Mau}{MienNghiem1}
```
Lúc này, Solver `Core.Solvers.HalfPlane2D` tự động:
1. Xác định 4 đường thẳng bờ: $d_1: 2x+y=4$, $d_2: x-y=1$, $d_3: x=0$, $d_4: y=0$.
2. Tính giao điểm của các bờ, cắt gọt và tìm ra 4 đỉnh của tứ giác: $O(0;0)$, $A(0;4)$, $B(1.667; 0.667) \to B\left(\frac{5}{3}; \frac{2}{3}\right)$, $C(1;0)$.
3. Tự động lấy điểm thử $O(0;0)$, thay vào từng BPT để xác định nửa mặt phẳng đúng/sai.

#### Bước 3: Xuất kết quả giải
Giáo viên có thể tùy chọn hình thức hiển thị phù hợp:
1. **Xuất lời giải tự luận 3 bước SGK:**
   ```latex
   \LPExplainRegionSteps[format = textbook]{MienNghiem1}
   ```
   *(Tự động in: Bước 1 vẽ bờ $d_i$; Bước 2 thử điểm $O(0;0)$; Bước 3 kết luận tứ giác miền nghiệm).*
2. **Liệt kê tọa độ đỉnh chính xác:**
   ```latex
   Miền nghiệm là tứ giác $OABC$ với các đỉnh: \LPPrintVertexList{MienNghiem1}.
   ```
3. **Vẽ hình trực quan có gạch chéo phần loại bỏ:**
   ```latex
   \begin{tikzpicture}
     \LPTikzDrawRegion[shade-excluded = true, fill-feasible = cyan!15]{MienNghiem1}
   \end{tikzpicture}
   ```

### 3.3. Giải một bất phương trình đơn lẻ thì làm thế nào?
Rất đơn giản, một bất phương trình đơn lẻ chỉ là trường hợp đặc biệt của hệ BPT có 1 ràng buộc. Người dùng chỉ cần khai báo 1 dòng:
```latex
\LPNewIneqSystem[window = {-3:5, -3:5}]{bptDon}{ 2x - 3y <= 6 }
\LPAnalyzeIneqSystem{bptDon}{mienBPTDon}

% Vẽ đường thẳng bờ và gạch chéo nửa mặt phẳng không thỏa mãn:
\begin{tikzpicture}
  \LPTikzDrawRegion[shade-excluded = true]{mienBPTDon}
\end{tikzpicture}
```

---

## 4. CHUẨN HÓA ĐỐI XỨNG: `\LPAnalyzeRegion` VS `\LPAnalyzeIneqSystem`

### 4.1. Mối quan hệ giữa lệnh phân tích và lệnh khởi tạo
* Trong thiết kế ban đầu: Lệnh khởi tạo là `\LPNewRegion`, do đó lệnh giải đi kèm là `\LPAnalyzeRegion`.
* Bản chất của `\LPAnalyzeRegion` là **tiếp nhận đối tượng hình học từ `\LPNewRegion`, thực thi thuật toán Sutherland–Hodgman, và đóng gói thành payload `lp_region`**.

### 4.2. Đề xuất cặp lệnh chuẩn đối xứng: `\LPNewIneqSystem` $\leftrightarrow$ `\LPAnalyzeIneqSystem`
Sau khi ta đã thống nhất nâng cấp `\LPNewIneqSystem` làm tên gọi chính thức để đối xứng với `\LPNewSystem`, việc giữ nguyên `\LPAnalyzeRegion` là một sự "nửa vời" về mặt danh pháp.

Do đó, kiến trúc cần chuẩn hóa **cặp đôi hoàn hảo (Symmetric Pairs)**:

| Phân hệ nghiệp vụ | Lệnh Khai Báo (Inputs) | Lệnh Giải Toán (Solvers) | Payload Sinh Ra |
| :--- | :--- | :--- | :--- |
| **Hệ Phương Trình** | `\LPNewSystem` | `\LPSolveSystem` | `linear_system` |
| **Hệ Bất Phương Trình** *(Chính thức)* | **`\LPNewIneqSystem`** | **`\LPAnalyzeIneqSystem`** | `lp_region` |
| **Quy Hoạch Tuyến Tính** *(Bí danh)* | **`\LPNewRegion`** | **`\LPAnalyzeRegion`** | `lp_region` |

```latex
% Trong lõi expl3, hai lệnh trỏ chung vào cùng một hàm:
\cs_new_eq:NN \LPAnalyzeIneqSystem \LPAnalyzeRegion
```

* **Lợi ích:** Giáo viên dạy Toán 10 sẽ dùng bộ đôi tự nhiên: `\LPNewIneqSystem` $\to$ `\LPAnalyzeIneqSystem`. Giáo viên dạy Chuyên đề 12.2 Quy hoạch tuyến tính sẽ dùng bộ đôi: `\LPNewRegion` $\to$ `\LPAnalyzeRegion`. Cả hai đều tương thích 100%!

---

## 5. MỞ RỘNG HỆ THỐNG PHÉP TOÁN MA TRẬN CHO `\LPMatrixOp`

### 5.1. Hiện trạng các phép toán đã có
Hiện tại, `\LPMatrixOp` hỗ trợ 7 phép toán cơ bản:
* `add` ($A + B$), `sub` ($A - B$)
* `mul` ($A \cdot B$), `smul` ($k \cdot A$ — nhân vô hướng)
* `inv` ($A^{-1}$ — ma trận nghịch đảo)
* `det` ($\det A$ — định thức)
* `rref` (ma trận bậc thang rút gọn)
* `pow` ($A^k$ — lũy thừa ma trận vuông)

### 5.2. Đề xuất 7 phép toán mở rộng cấp thiết theo Chuyên đề 10.2 & ĐGNL

Dựa trên yêu cầu của Chuyên đề 10.2 và các kỳ thi Đánh giá năng lực (HSA, V-SAT), `\LPMatrixOp` hoàn toàn có thể và **rất cần thiết** mở rộng thêm 7 phép toán sau:

```mermaid
flowchart LR
    M["\LPMatrixOp (Đại số Ma trận)"]
    M --> O1["1. transpose (Chuyển vị A^T) - SGK 10.2"]
    M --> O2["2. trace (Vết ma trận tr(A))"]
    M --> O3["3. adjoint (Ma trận phụ hợp adj(A))"]
    M --> O4["4. nullspace (Không gian hạt nhân Ker A)"]
    M --> O5["5. solve (Giải phương trình AX = B)"]
    M --> O6["6. augment (Ghép ma trận [A|B] hoặc [A|I])"]
    M --> O7["7. charpoly (Đa thức đặc trưng & Trị riêng)"]
```

#### 1. `transpose` (Ma trận chuyển vị $A^T$ — BẮT BUỘC):
* **Căn cứ SGK:** Chuyên đề 10.2 dành hẳn một mục dạy học sinh phép đổi hàng thành cột: ma trận $A_{m \times n} \implies A^T_{n \times m}$.
* **Cú pháp:** `\LPMatrixOp[op = transpose]{A_T}{A}`.

#### 2. `trace` (Vết của ma trận vuông $\operatorname{tr}(A)$):
* **Định nghĩa:** Tổng các phần tử trên đường chéo chính: $\operatorname{tr}(A) = \sum_{i=1}^n a_{ii}$.
* **Ứng dụng:** Thường gặp trong các bài toán đại số nâng cao và tính bất biến của ma trận.
* **Cú pháp:** `\LPMatrixOp[op = trace]{trA}{A}`.

#### 3. `adjoint` (Ma trận phụ hợp / liên hợp đại số $\operatorname{adj}(A)$):
* **Định nghĩa:** Ma trận chuyển vị của các phần bù đại số $C_{ij} = (-1)^{i+j} M_{ij}$.
* **Ứng dụng:** Giải thích công thức giải tích kinh điển tính ma trận nghịch đảo $A^{-1} = \frac{1}{\det A} \operatorname{adj}(A)$, giúp học sinh lớp 10 hiểu bản chất của nghịch đảo ma trận $2 \times 2$ và $3 \times 3$.
* **Cú pháp:** `\LPMatrixOp[op = adjoint]{adjA}{A}`.

#### 4. `nullspace` (Cơ sở không gian triệt tiêu / hạt nhân $\ker A$):
* **Ứng dụng cốt lõi:** Tìm nghiệm nguyên dương nhỏ nhất giải hệ phương trình thuần nhất $A \cdot \vec{x} = \vec{0}$, chính là động cơ toán học của lệnh cân bằng phản ứng Hóa học `\LPBalanceChemEq`.
* **Cú pháp:** `\LPMatrixOp[op = nullspace]{kernelA}{A}`.

#### 5. `solve` (Giải phương trình ma trận $A \cdot X = B$):
* **Ứng dụng:** Thay vì người dùng phải tính $A^{-1}$ rồi nhân với $B$, lệnh `solve` giải trực tiếp hệ phương trình ma trận tổng quát bằng phương pháp khử Gauss trên $[A \mid B]$, áp dụng được cho cả trường hợp $B$ là ma trận nhiều cột.
* **Cú pháp:** `\LPMatrixOp[op = solve]{X}{A}[B]`.

#### 6. `augment` (Ghép hai ma trận $[A \mid B]$ hoặc $[A \mid I_n]$):
* **Ứng dụng:** Dựng ma trận mở rộng để minh họa phương pháp tìm $A^{-1}$ bằng cách biến đổi $[A \mid I_n] \to [I_n \mid A^{-1}]$ trong bài giảng Chuyên đề 10.2.
* **Cú pháp:** `\LPMatrixOp[op = augment]{AugAB}{A}[B]`.

#### 7. `charpoly` (Đa thức đặc trưng & Trị riêng cơ bản cấp 2):
* **Định nghĩa:** $P(\lambda) = \det(A - \lambda I) = 0$.
* **Ứng dụng:** Dành cho các lớp chuyên toán và đề thi học sinh giỏi cấp tỉnh khi học về lũy thừa ma trận qua định lý Cayley–Hamilton.
* **Cú pháp:** `\LPMatrixOp[op = charpoly]{polyA}{A}`.

---

## 6. TỔNG HỢP KHUYẾN NGHỊ CẬP NHẬT

Dựa trên 5 nội dung giải trình chuyên sâu, nhóm chuyên gia đưa ra 3 khuyến nghị cụ thể:

1. **Chuẩn hóa danh mục lệnh đối xứng:**
   * Bổ sung chính thức `\LPAnalyzeIneqSystem` làm tên gọi chuẩn trong Nhóm B (Solvers), giữ `\LPAnalyzeRegion` làm bí danh ngữ nghĩa.
2. **Cập nhật tài liệu hướng dẫn cho giáo viên:**
   * Nêu bật hướng dẫn quy trình 3 bước giải bất phương trình đơn lẻ và hệ bất phương trình 2 ẩn bằng bộ đôi `\LPNewIneqSystem` $\to$ `\LPAnalyzeIneqSystem` $\to$ `\LPExplainRegionSteps` / `\LPTikzDrawRegion`.
3. **Mở rộng bộ toán tử `\LPMatrixOp`:**
   * Đưa 3 phép toán cấp thiết nhất: `transpose`, `adjoint`, `solve` vào Giai đoạn 2 của Lộ trình phát triển gói (Roadmap) để hoàn thiện trọn vẹn Chuyên đề 10.2.
