# BÁO CÁO THẨM ĐỊNH VÀ THIẾT KẾ KIẾN TRÚC GETTERS (TRÍCH XUẤT DỮ LIỆU) TRONG FASTLINALG / LPCOMPUTE
**Mã tài liệu:** `REV-003` · **Phiên bản:** `1.0` · **Ngày lập:** `2026/11/19`  
**Chuyên trách:** Kiến trúc sư Trưởng LaTeX3 (`expl3`) & Chuyên gia Thiết kế Hệ thống Tính toán Toán học GDPT 2018  
**Trọng tâm:** Phân loại, ánh xạ quan hệ đối tượng (Object-to-Getter Mapping) và Chuẩn hóa Hệ thống Truy xuất Dữ liệu Toàn diện cho `fastLinAlg`  

---

## 1. ĐẶT VẤN ĐỀ & BỐI CẢNH THẨM ĐỊNH

Trong kiến trúc **Strict Separation of Concerns (SoC)** của hệ sinh thái tính toán toán học (tương tự như `fastgeo`, `FuncCompute`, `StatCompute`):
- Các **Solvers** (Bộ giải ở Layer `L4`) nhận đầu vào là các định danh đối tượng (Object IDs), thực hiện tính toán số học chính xác trên trường số hữu tỉ `Rat` (Layer `L0`), sau đó đóng gói toàn bộ trạng thái kết quả vào các **Payloads** độc lập (Layer `L2` ObjectStore).
- Các **Getters** (Bộ trích xuất ở Layer `L3`) đóng vai trò là "cửa ngõ dữ liệu" (Data Accessors / Bridges):
  1. Cho phép giáo viên trích xuất giá trị để chèn trực tiếp vào văn bản đề bài, lời giải tự luận, hoặc bảng điểm.
  2. Gán giá trị vào macro TeX (`into=\macro` hoặc đối số tùy chọn `[\macro]`) để tái sử dụng trong các tính toán tiếp theo.
  3. Cung cấp dữ liệu cho các engine khảo thí (Formatters cho trắc nghiệm Đúng/Sai, Trả lời ngắn $\le 4$ ký tự theo cấu trúc đề thi 2025+).
  4. Cung cấp dữ liệu tọa độ, hệ số đường thẳng cho các driver hiển thị đồ họa TikZ.

### 1.1. Hiện trạng và Hạn chế tại `design_02` (v1.4)
Trước phiên thẩm định `rev-003`, nhóm lệnh Getters mới chỉ có 7 lệnh đơn lẻ nằm rải rác:
- `\LPSystemGetSolution`, `\LPSystemGetVar` (Hệ phương trình tuyến tính)
- `\LPGetMatrixDet`, `\LPGetMatrixRank` (Ma trận)
- `\LPOptGetMax`, `\LPOptGetMin`, `\LPOptGetMaxAt`, `\LPOptGetMinAt` (Tối ưu hóa quy hoạch tuyến tính)
- `\LPGetTrueFalseAnswer` (Khảo thí trắc nghiệm)

**Khoảng trống kiến trúc phát hiện:**
1. **Thiếu sự ánh xạ rõ ràng giữa Đối tượng (Object/Payload) và Getter:** Người dùng không biết chắc chắn một lệnh Getter đang đọc từ **Đối tượng Khởi tạo (Input Object)** hay đọc từ **Payload Kết quả (Solver Payload)**.
2. **Bỏ sót Đối tượng Miền nghiệm (`lp_region`):** Đã có lệnh in bảng đỉnh (`\LPPrintVertexTable`), danh sách đỉnh (`\LPPrintVertexList`), nhưng **chưa có Getter nào** cho phép trích xuất: số lượng đỉnh, tọa độ đỉnh thứ $i$, trạng thái bị chặn (`bounded`/`unbounded`), hay hệ số phương trình đường biên thứ $k$ để lập trình.
3. **Bỏ sót Đối tượng Hàm mục tiêu (`lp_objective`):** Khai báo `\LPNewObjective` nhưng thiếu getter lấy biểu thức $\TeX$, vectơ gradient $\vec{c} = (c_1, c_2)$, hay giá trị tự do $c_0$.
4. **Bỏ sót các trường dữ liệu quan trọng của Ma trận (`matrix_result`):** Mới chỉ lấy được định thức và hạng; thiếu trích xuất phần tử $A_{i,j}$, vết $\operatorname{tr}(A)$, kích thước số dòng/cột.
5. **Chưa có cơ chế Truy xuất Thống nhất Đa năng (Universal Dot-Notation):** Trong khi `fastgeo` có `\GeoVal{A.x}`, `\GeoPrint{d.eqn}`, `\GeoGet{C.r}[into=\r]` cực kỳ xuất sắc và dễ nhớ, thì `fastLinAlg` lại phân mảnh thành nhiều lệnh rời rạc mà thiếu một "Universal Accessor".

---

## 2. PHÂN LOẠI & ÁNH XẠ ĐỐI TƯỢNG VÀ GETTER (OBJECT-TO-GETTER MAPPING)

Trong `fastLinAlg`, toàn bộ dữ liệu xoay quanh **5 Đối tượng Dữ liệu Cốt lõi (Core Data Objects & Payloads)**. Dưới đây là bảng ánh xạ chi tiết từng Getter phục vụ cho Đối tượng nào:

```
+----------------------------------------------------------------------------------------------------+
|                                      FASTLINALG OBJECT REGISTRY                                     |
+----------------------------------------------------------------------------------------------------+
|  [OBJ-1] linear_system   : Hệ phương trình đại số tuyến tính & Kết quả giải Gauss / Biện luận      |
|  [OBJ-2] lp_ineq_system  : Hệ bất phương trình bậc nhất 2 ẩn (Tập các nửa mặt phẳng bờ d_i)        |
|  [OBJ-3] lp_region       : Miền nghiệm đa giác phẳng 2D (Tập đỉnh, cạnh, bao lồi, trạng thái)     |
|  [OBJ-4] lp_objective    : Hàm mục tiêu F(x, y) = ax + by + c                                      |
|  [OBJ-5] lp_optimum      : Kết quả quy hoạch tuyến tính (Max/Min, tọa độ đạt, bảng giá trị đỉnh)   |
|  [OBJ-6] matrix_result   : Ma trận số học & Kết quả biến đổi đại số ma trận                        |
|  [OBJ-7] exam_stem       : Câu hỏi khảo thí trắc nghiệm Đúng/Sai & Trả lời ngắn 2025+             |
+----------------------------------------------------------------------------------------------------+
```

### 2.1. Nhóm 1: Getters cho Hệ Phương trình Tuyến tính (`linear_system`)
*Đối tượng nguồn:* Được sinh ra từ `\LPSolveSystem` hoặc `\LPAnalyzeParamSystem`.  
*Quy tắc định danh:* **100% lệnh đều chứa từ khóa `System`** (`\LPSystemGet...`) nhằm thể hiện rõ ngữ cảnh đối tượng hệ phương trình, tránh nhầm lẫn với các đối tượng khác.

| Tên Lệnh Getter | Cú pháp đầy đủ | Ý nghĩa dữ liệu trích xuất | Kiểu dữ liệu trả về |
| :--- | :--- | :--- | :--- |
| `\LPSystemGetStatus` | `\LPSystemGetStatus{sys-payload}[\macro]` | Trạng thái nghiệm (`unique`, `infinite`, `inconsistent`). | Text (`unique`/...) |
| `\LPSystemGetSolution` | `\LPSystemGetSolution{sys-payload}[\macro]` | Toàn bộ bộ nghiệm dạng TeX: $\left(\frac{7}{4};\; -\frac{1}{2};\; 3\right)$. | LaTeX Math String |
| `\LPSystemGetVar` | `\LPSystemGetVar{sys-payload}{var-name}[\macro]` | Giá trị nghiệm của một ẩn cụ thể: `\LPSystemGetVar{sys}{x}` $\to \frac{7}{4}$. | LaTeX Math String / Number |
| `\LPSystemGetRank` | `\LPSystemGetRank{sys-payload}[\macro]` | Hạng của ma trận hệ số $\operatorname{rank}(A)$ và ma trận mở rộng $\operatorname{rank}(\bar{A})$. | Số nguyên |
| `\LPSystemGetParamDet` | `\LPSystemGetParamDet[D|Dx|Dy|Dz]{sys-payload}[\macro]` | Đa thức định thức theo tham số $m$ (dùng trong bài toán biện luận). | LaTeX Math String ($m^2 - 1$) |
| `\LPSystemGetParamCases` | `\LPSystemGetParamCases{sys-payload}[\macro]` | Danh sách các giá trị $m$ nhạy cảm (critical values, ví dụ: $m = \pm 1$). | Danh sách TeX |
| *(Alias tiện ích)* | `\LPGetSolution`, `\LPGetVar` | Các alias ngắn gọn tương thích ngược với bản thảo cũ. | Như trên |

### 2.2. Nhóm 2: Getters cho Hệ Bất phương trình & Nửa mặt phẳng (`lp_ineq_system`)
*Đối tượng nguồn:* Được khai báo từ `\LPNewIneqSystem` (hoặc alias `\LPNewRegion`).

| Tên Lệnh Getter | Cú pháp đầy đủ | Ý nghĩa dữ liệu trích xuất | Kiểu dữ liệu trả về |
| :--- | :--- | :--- | :--- |
| `\LPIneqGetCount` | `\LPIneqGetCount{ineq-id}[\macro]` | Tổng số bất phương trình trong hệ ($N \ge 1$). | Số nguyên ($N$) |
| `\LPIneqGetCoeffs` | `\LPIneqGetCoeffs{ineq-id}{index}[\macro]` | Bộ hệ số $(a, b, c, \text{rel})$ của BPT thứ `index` ($ax+by \le c$). | Tuple / Clist |
| `\LPIneqGetLineEq` | `\LPIneqGetLineEq{ineq-id}{index}[\macro]` | Phương trình đường thẳng bờ $d_i: ax + by - c = 0$ dạng chuẩn TeX. | LaTeX Math String |
| `\LPIneqGetTestPoint` | `\LPIneqGetTestPoint{ineq-id}{index}[\macro]` | Điểm kiểm tra bán mặt phẳng được chọn cho bờ $d_i$ (thường là $O(0;0)$). | Tọa độ `(x; y)` |

### 2.3. Nhóm 3: Getters cho Miền nghiệm Đa giác 2D (`lp_region`)
*Đối tượng nguồn:* Được sinh ra từ bộ giải hình học `\LPAnalyzeIneqSystem` (alias `\LPAnalyzeRegion`).

| Tên Lệnh Getter | Cú pháp đầy đủ | Ý nghĩa dữ liệu trích xuất | Kiểu dữ liệu trả về |
| :--- | :--- | :--- | :--- |
| `\LPRegionGetStatus` | `\LPRegionGetStatus{reg-payload}[\macro]` | Trạng thái miền (`bounded` - đa giác bị chặn, `unbounded`, `empty`). | Text String |
| `\LPRegionGetVertexCount` | `\LPRegionGetVertexCount{reg-payload}[\macro]` | Số đỉnh của đa giác miền nghiệm ($k \ge 3$). | Số nguyên |
| `\LPRegionGetVertex` | `\LPRegionGetVertex{reg-payload}{index}[\macro]` | Tên nhãn và tọa độ đỉnh thứ `index`: $A(0; 5)$ hoặc $B(4; 3)$. | LaTeX Math String |
| `\LPRegionGetVertexCoord` | `\LPRegionGetVertexCoord[x|y]{reg-payload}{index}[\macro]` | Giá trị số chính xác hoành độ hoặc tung độ đỉnh thứ `index`. | LaTeX Math (Fraction) |
| `\LPRegionGetBBox` | `\LPRegionGetBBox{reg-payload}[\macro]` | Hộp giới hạn bao đa giác $\{x_{\min}, y_{\min}, x_{\max}, y_{\max}\}$ (dùng setup TikZ). | Clist số học |
| `\LPRegionGetArea` | `\LPRegionGetArea{reg-payload}[\macro]` | Diện tích miền nghiệm đa giác (nếu `bounded`). | Phân số / Số thực |

### 2.4. Nhóm 4: Getters cho Hàm Mục Tiêu Tuyến Tính (`lp_objective`)
*Đối tượng nguồn:* Được khai báo từ `\LPNewObjective`.

| Tên Lệnh Getter | Cú pháp đầy đủ | Ý nghĩa dữ liệu trích xuất | Kiểu dữ liệu trả về |
| :--- | :--- | :--- | :--- |
| `\LPObjectiveGetExpr` | `\LPObjectiveGetExpr{obj-id}[\macro]` | Biểu thức hàm mục tiêu dạng TeX: $F(x,y) = 2x + 3y$. | LaTeX Math String |
| `\LPObjectiveGetGrad` | `\LPObjectiveGetGrad{obj-id}[\macro]` | Vectơ gradient pháp tuyến $\vec{c} = (a; b)$. | Tọa độ vectơ $(a; b)$ |
| `\LPObjectiveEvalAt` | `\LPObjectiveEvalAt{obj-id}{x-val}{y-val}[\macro]` | Giá trị số của hàm mục tiêu tại một tọa độ cụ thể $(x_0, y_0)$. | Phân số tối giản |

### 2.5. Nhóm 5: Getters cho Kết quả Tối ưu Hóa Tuyến Tính (`lp_optimum`)
*Đối tượng nguồn:* Được sinh ra từ `\LPOptimize`.  
*Quy tắc định danh:* **100% lệnh đều chứa từ khóa `Opt`** (`\LPOptGet...`) để tương ứng tuyệt đối với đối tượng `lp_optimum`, chuẩn hóa danh pháp đồng bộ với `\LPOptimize`.

| Tên Lệnh Getter | Cú pháp đầy đủ | Ý nghĩa dữ liệu trích xuất | Kiểu dữ liệu trả về |
| :--- | :--- | :--- | :--- |
| `\LPOptGetStatus` | `\LPOptGetStatus[max|min]{opt-payload}[\macro]` | Trạng thái tối ưu (`optimal` có nghiệm duy nhất, `multiple`, `unbounded`). | Text String |
| `\LPOptGetMax` / `\LPOptGetMin` | `\LPOptGetMax{opt-payload}[\macro]` | Giá trị cực trị lớn nhất / nhỏ nhất dạng phân số hoặc số nguyên: $31$. | LaTeX Math String |
| `\LPOptGetMaxAt` / `\LPOptGetMinAt` | `\LPOptGetMaxAt{opt-payload}[\macro]` | Điểm đạt cực trị đầy đủ kèm tên nhãn và tọa độ: $B(4; 3)$. | LaTeX Math String |
| `\LPOptGetMaxAtCoord` | `\LPOptGetMaxAtCoord[x|y]{opt-payload}[\macro]` | Trích xuất riêng hoành độ $x^*$ hoặc tung độ $y^*$ của điểm tối ưu. | Phân số tối giản |
| `\LPOptGetMinAtCoord` | `\LPOptGetMinAtCoord[x|y]{opt-payload}[\macro]` | Trích xuất riêng hoành độ hoặc tung độ của điểm đạt giá trị nhỏ nhất. | Phân số tối giản |
| *(Alias tiện ích)* | `\LPGetMax`, `\LPGetMin`, `\LPGetMaxAt`, `\LPGetMinAt` | Các alias ngắn gọn tương thích ngược với bản thảo cũ. | Như trên |

### 2.6. Nhóm 6: Getters cho Ma trận Số học (`matrix_result`)
*Đối tượng nguồn:* Được sinh ra từ `\LPMatrixNew` hoặc phép toán `\LPMatrixOp`.

| Tên Lệnh Getter | Cú pháp đầy đủ | Ý nghĩa dữ liệu trích xuất | Kiểu dữ liệu trả về |
| :--- | :--- | :--- | :--- |
| `\LPMatrixGetDim` | `\LPMatrixGetDim{mat-id}[\macro]` | Kích thước ma trận dạng $m \times n$ (hoặc đọc riêng `rows`, `cols`). | Tuple / String |
| `\LPMatrixGetEntry` | `\LPMatrixGetEntry{mat-id}{row}{col}[\macro]` | Giá trị phần tử $A_{i,j}$ dạng phân số tối giản. | LaTeX Math String |
| `\LPMatrixGetDet` | `\LPMatrixGetDet{mat-id}[\macro]` | Định thức $\det(A)$ dạng phân số tối giản (thay cho `\LPGetMatrixDet`). | LaTeX Math String |
| `\LPMatrixGetRank` | `\LPMatrixGetRank{mat-id}[\macro]` | Hạng của ma trận $\operatorname{rank}(A)$ (thay cho `\LPGetMatrixRank`). | Số nguyên |
| `\LPMatrixGetTrace` | `\LPMatrixGetTrace{mat-id}[\macro]` | Vết ma trận $\operatorname{tr}(A) = \sum A_{ii}$. | LaTeX Math String |
| `\LPMatrixGetInverse` | `\LPMatrixGetInverse{mat-id}[\macro]` | Chuỗi TeX của ma trận nghịch đảo $A^{-1}$ (nếu khả nghịch). | LaTeX Math String |

### 2.7. Nhóm 7: Getters cho Câu hỏi Khảo thí 2025+ (`exam_stem`)
*Đối tượng nguồn:* Được sinh ra từ `\LPBuildTrueFalse` hoặc `\LPFormatShortAnswer`.

| Tên Lệnh Getter | Cú pháp đầy đủ | Ý nghĩa dữ liệu trích xuất | Kiểu dữ liệu trả về |
| :--- | :--- | :--- | :--- |
| `\LPGetTrueFalseAnswer` | `\LPGetTrueFalseAnswer{stem-id}{a|b|c|d}[\macro]` | Đáp án Đúng/Sai của ý cụ thể: trả về `Đ` / `S` (hoặc `T` / `F`). | Ký tự (`Đ`/`S`) |
| `\LPGetTrueFalseItemText` | `\LPGetTrueFalseItemText{stem-id}{a|b|c|d}[\macro]` | Nội dung văn bản phát biểu của mệnh đề ý $a, b, c, d$. | Chuỗi văn bản TeX |
| `\LPGetShortAnswer` | `\LPGetShortAnswer{opt-id}[max|min][\macro]` | Chuỗi đáp án trắc nghiệm ngắn đã chuẩn hóa chuẩn $\le 4$ ký tự (`31`, `4.75`). | Chuỗi văn bản ($\le 4$ char) |

---

## 3. THIẾT KẾ CƠ CHẾ GETTER ĐA NĂNG: UNIVERSAL ACCESSOR (`\LPVal`, `\LPPrint`, `\LPGet`)

Để đạt đến trình độ thiết kế xuất sắc của `fastgeo` (`\GeoVal`, `\GeoPrint`, `\GeoGet`), gói `fastLinAlg` sẽ cung cấp **Song song 2 Lớp Getter**:
1. **Lớp 1: Semantic Named Getters** (Các lệnh tường minh theo đối tượng như liệt kê ở Mục 2 dành cho giáo viên thích sự trực quan, rõ nghĩa).
2. **Lớp 2: Universal Dot-Notation Accessors** (Bộ 3 lệnh vạn năng siêu tốc, cho phép truy cập bất kỳ thuộc tính nào của bất kỳ đối tượng nào chỉ bằng cú pháp `id.property`).

### 3.1. Cú pháp Universal Accessors
- `\LPVal{<id>.<attr>}`: *(Fully Expandable - Khai triển hoàn toàn)* Đọc giá trị số mộc dạng chuỗi hoặc số hữu tỉ để nhúng trực tiếp vào tính toán hoặc môi trường TikZ `\draw`.
- `\LPPrint[format]{<id>.<attr>}`: *(Typesetting)* In trường dữ liệu ra màn hình ở dạng công thức Toán đẹp (chuẩn hóa phân số `\frac{p}{q}`, căn thức, hoặc số thập phân Việt Nam `format=dec, sep=comma`).
- `\LPGet{<id>.<attr>}[into=\macro]`: *(Assignment)* Gán giá trị đã trích xuất vào một macro TeX chỉ định mà không in ra văn bản.

### 3.2. Bảng Tra cứu Cú pháp Thuộc tính Dot-Notation (`<id>.<attr>`)

```
========================================================================================================
ĐỐI TƯỢNG (ID)        THUỘC TÍNH (.attr)            VÍ DỤ SỬ DỤNG                       KẾT QUẢ MẪU
========================================================================================================
linear_system         .status                       \LPVal{sys.status}                  unique
                      .x, .y, .z, .<var>            \LPPrint{sys.x}                     \frac{7}{4}
                      .solution                     \LPPrint{sys.solution}              \left(\frac{7}{4};\; -\frac{1}{2};\; 3\right)
                      .rank                         \LPVal{sys.rank}                    3
                      .det                          \LPPrint{sys.det}                   -12
                      .casio580                     \LPVal{sys.casio580}                MENU -> 9 -> 1 -> 3
--------------------------------------------------------------------------------------------------------
lp_region             .status                       \LPVal{reg.status}                  bounded
                      .count                        \LPVal{reg.count}                   4
                      .area                         \LPPrint{reg.area}                  \frac{43}{2}
                      .vertex[i]                    \LPPrint{reg.vertex[2]}             B(4; 3)
                      .vertex[i].x                  \LPVal{reg.vertex[2].x}             4
                      .vertex[i].y                  \LPVal{reg.vertex[2].y}             3
                      .bbox.xmin, .xmax, ...        \LPVal{reg.bbox.xmax}               5.5
--------------------------------------------------------------------------------------------------------
lp_objective          .expr                         \LPPrint{obj.expr}                  F(x,y) = 2x + 3y
                      .a, .b, .c0                   \LPVal{obj.a}                       2
                      .grad                         \LPPrint{obj.grad}                  (2; 3)
--------------------------------------------------------------------------------------------------------
lp_optimum            .max, .min                    \LPPrint{opt.max}                   31
                      .max.val, .min.val            \LPVal{opt.max.val}                 31
                      .max.at, .min.at              \LPPrint{opt.max.at}                B(4; 3)
                      .max.x, .max.y                \LPVal{opt.max.x}                   4
                      .status                       \LPVal{opt.status}                  optimal
                      .short_max, .short_min        \LPVal{opt.short_max}               31
--------------------------------------------------------------------------------------------------------
matrix_result         .rows, .cols                  \LPVal{M.rows}                      3
                      .det                          \LPPrint{M.det}                     -5
                      .rank                         \LPVal{M.rank}                      3
                      .trace                        \LPPrint{M.trace}                   7
                      .entry[i,j]                   \LPPrint{M.entry[1,2]}              -\frac{1}{2}
                      .tex                          \LPPrint{M.tex}                     \begin{pmatrix}...
========================================================================================================
```

---

## 4. MA TRẬN PHÂN LOẠI THEO TÍNH NĂNG VÀ MÔ HÌNH VẬN HÀNH

Dưới đây là cây phả hệ tổ chức toàn bộ Getters trong kiến trúc tổng thể của `fastLinAlg`:

```mermaid
graph TD
    Root["HỆ THỐNG TRÍCH XUẤT FASTLINALG (DATA ACCESS LAYER)"]
    
    Root --> Uni["Bộ Ba Universal Accessors (Đa Năng)"]
    Uni --> U1["\LPVal{id.attr} (Expandable Raw Value)"]
    Uni --> U2["\LPPrint[fmt]{id.attr} (Typeset Math Output)"]
    Uni --> U3["\LPGet{id.attr}[into=\macro] (Storage)"]
    
    Root --> ObjGetters["Bộ Semantic Getters (Tường Minh Theo Đối Tượng)"]
    
    ObjGetters --> G1["1. Hệ Phương Trình (linear_system)"]
    G1 --> G1a["\LPSystemGetSolution, \LPSystemGetVar"]
    G1 --> G1b["\LPSystemGetStatus, \LPSystemGetRank"]
    G1 --> G1c["\LPSystemGetParamDet, \LPSystemGetParamCases"]
    
    ObjGetters --> G2["2. Bất Phương Trình (lp_ineq_system)"]
    G2 --> G2a["\LPIneqGetCount, \LPIneqGetCoeffs"]
    G2 --> G2b["\LPIneqGetLineEq, \LPIneqGetTestPoint"]
    
    ObjGetters --> G3["3. Miền Nghiệm Đa Giác (lp_region)"]
    G3 --> G3a["\LPRegionGetStatus, \LPRegionGetVertexCount"]
    G3 --> G3b["\LPRegionGetVertex, \LPRegionGetVertexCoord"]
    G3 --> G3c["\LPRegionGetBBox, \LPRegionGetArea"]
    
    ObjGetters --> G4["4. Hàm Mục Tiêu (lp_objective)"]
    G4 --> G4a["\LPObjectiveGetExpr, \LPObjectiveGetGrad"]
    G4 --> G4b["\LPObjectiveEvalAt"]
    
    ObjGetters --> G5["5. Tối Ưu Tuyến Tính (lp_optimum)"]
    G5 --> G5a["\LPOptGetMax, \LPOptGetMin"]
    G5 --> G5b["\LPOptGetMaxAt, \LPOptGetMinAt, \LPOptGetMaxAtCoord"]
    G5 --> G5c["\LPOptGetStatus"]
    
    ObjGetters --> G6["6. Ma Trận Số Học (matrix_result)"]
    G6 --> G6a["\LPMatrixGetDim, \LPMatrixGetEntry"]
    G6 --> G6b["\LPMatrixGetDet, \LPMatrixGetRank, \LPMatrixGetTrace"]
    G6 --> G6c["\LPMatrixGetInverse"]
    
    ObjGetters --> G7["7. Khảo Thí Trắc Nghiệm 2025 (exam_stem)"]
    G7 --> G7a["\LPGetTrueFalseAnswer, \LPGetTrueFalseItemText"]
    G7 --> G7b["\LPGetShortAnswer"]
```

---

## 5. VÍ DỤ SƯ PHẠM THỰC CHIẾN MINH HỌA SỰ KẾT HỢP GETTERS

Đoạn mã dưới đây minh họa việc sử dụng song song các Getters tường minh và cú pháp Universal Dot-Notation trong một đề thi Toán 10 thực tế:

```latex
\documentclass{article}
\usepackage{amsmath,amssymb}
\usepackage{fastlinalg}
\usepackage{tikz}

\begin{document}

% 1. Khởi tạo & Phân tích Miền nghiệm
\LPNewIneqSystem{heBPT}{
    x - y <= 1,
    x + 2*y <= 10,
    x >= 0,
    y >= 0
}
\LPAnalyzeIneqSystem{heBPT}{mienNghiem}

% 2. Khai báo Hàm mục tiêu & Tối ưu hóa
\LPNewObjective{F}{2*x + 3*y}
\LPOptimize[goal=max]{mienNghiem}{F}{ketquaOpt}

\subsection*{Trích xuất Dữ liệu Bài toán Tuyến tính}
\begin{itemize}
    \item Miền nghiệm có tổng cộng \textbf{\LPVal{mienNghiem.count}} đỉnh.
    \item Đa giác nghiệm gồm các đỉnh: \LPPrintVertexList{mienNghiem}.
    \item Tọa độ đỉnh thứ 3 là: $\LPPrint{mienNghiem.vertex[3]}$.
    \item Giá trị lớn nhất của hàm mục tiêu là: $F_{\max} = \LPOptGetMax{ketquaOpt}$ đạt tại $\LPOptGetMaxAt{ketquaOpt}$.
    \item Trích xuất riêng để gán vào TikZ: Hoành độ điểm cực đại $x^* = \LPVal{ketquaOpt.max.x}$, tung độ $y^* = \LPVal{ketquaOpt.max.y}$.
    \item Điền vào ô vuông trả lời ngắn (Đề thi 2025): \framebox[2cm]{\LPVal{ketquaOpt.short_max}}.
\end{itemize}

% Dùng dữ liệu getter trực tiếp trong môi trường vẽ TikZ
\begin{tikzpicture}[scale=0.8]
    % Lấy trực tiếp tọa độ BBox để giới hạn khung vẽ
    \draw[->] (-1, 0) -- (\LPVal{mienNghiem.bbox.xmax}+1, 0) node[right] {$x$};
    \draw[->] (0, -1) -- (0, \LPVal{mienNghiem.bbox.ymax}+1) node[above] {$y$};
    
    % Vẽ điểm cực đại từ Getter
    \fill[red] (\LPVal{ketquaOpt.max.x}, \LPVal{ketquaOpt.max.y}) circle (2pt) 
        node[above right] {Max $\LPPrint{ketquaOpt.max.at}$};
\end{tikzpicture}

\end{document}
```

---

## 6. KẾ HOẠCH ĐỒNG BỘ VÀO DESIGN_02

Sau khi tài liệu thẩm định `REV-003` này được thông qua:
1. Cập nhật mục **4.2 (Bảng Payload Contracts)** trong `design-002_2026-11-19_api-fastlinalg-lpcompute.md` để bổ sung đầy đủ các trường dữ liệu phục vụ cho các getters.
2. Tái cấu trúc mục **5.0.2 (Master Cheat Sheet)** và mục **5.3 (Nhóm Trích xuất Getters)** trong `design_02` từ 7 lệnh đơn lẻ lên bảng tra cứu có cấu trúc phân nhóm chặt chẽ theo từng đối tượng sở hữu.
3. Bổ sung bộ ba vạn năng `\LPVal`, `\LPPrint`, `\LPGet` vào thông số chuẩn của gói lệnh `fastLinAlg`.
