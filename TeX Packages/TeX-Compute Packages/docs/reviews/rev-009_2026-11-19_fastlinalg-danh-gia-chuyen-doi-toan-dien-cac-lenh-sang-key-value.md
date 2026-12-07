# BÁO CÁO THẨM ĐỊNH & THIẾT KẾ KIẾN TRÚC: CHUYỂN ĐỔI TOÀN DIỆN CÁC LỆNH TỪ \LPNewSystem ĐẾN HẾT SANG CHUẨN KEY-VALUE
**Mã tài liệu:** `REV-005` · **Phiên bản:** `1.0` · **Ngày lập:** `2026/11/19`  
**Chuyên trách:** Kiến trúc sư Trưởng LaTeX3 (`expl3`) & Chuyên gia Thiết kế Trải nghiệm Giao diện Lệnh (API UX Architect)  
**Phạm vi áp dụng:** Hệ thống gói lệnh `fastLinAlg` / `LPCompute` trong môi trường Giáo dục Phổ thông 2018 & Khảo thí 2025+  
**Trọng tâm thẩm định:** Đánh giá triệt để hiện trạng cú pháp lai (Hybrid Positional-Key-Value) và thuần vị trí từ `\LPNewSystem` đến hết Section 5 trong `design_02`; Xác lập Kiến trúc Chuẩn hóa Thuần Key-Value (Pure & Targeted Key-Value Paradigm) cho 100% các lệnh của gói.

---

## 1. ĐẶT VẤN ĐỀ & PHÁT HIỆN KIẾN TRÚC

Trong quá trình rà soát và kiểm toán chi tiết tài liệu đặc tả [design-002_2026-11-19_api-fastlinalg-lpcompute.md](../design/design-002_2026-11-19_api-fastlinalg-lpcompute.md), một vấn đề cốt tử về tính nhất quán trong trải nghiệm người dùng (UX Inconsistency) đã được nhận diện chính xác:

> **Phát hiện cốt lõi:**  
> Dù tại Section 5.1, tài liệu đã giới thiệu thành công 5 lệnh hợp nhất Key-Value hiện đại (`\LPSystem`, `\LPIneqSystem`, `\LPOptimize`, `\LPMatrix`, `\LPExam`), nhưng **từ mục 5.2 (bắt đầu bằng `\LPNewSystem`) cho đến hết Section 5.6 (Đồ họa TikZ)**, toàn bộ các lệnh vẫn đang bị "mắc kẹt" trong cấu trúc **vị trí cổ điển (Positional Arguments)** hoặc **cấu trúc lai (Hybrid Positional/Key-Value)** với nhiều cặp ngoặc nhọn `{...}{...}{...}` phụ thuộc nghiêm ngặt vào thứ tự tham số.

Sự bất nhất này dẫn đến tình trạng "phân liệt tư duy lập trình":
1. Người dùng khi sử dụng các lệnh cấp cao thì được hưởng sự tiện lợi, tự do của Key-Value.
2. Nhưng khi cần dùng các lệnh thành phần, lệnh phân rã, lệnh trình bày sư phạm, lệnh khảo thí hay vẽ đồ họa TikZ thì lập tức bị ép quay lại thói quen cũ của TeX2e: phải căng thẳng ghi nhớ xem tham số nào viết trước, tham số nào viết sau, đối tượng nào nằm trong ngoặc vuông `[...]`, đối tượng nào nằm trong ngoặc nhọn `{...}`.

---

## 2. KIỂM TOÁN HIỆN TRẠNG TOÀN BỘ CÁC LỆNH TỪ \LPNewSystem ĐẾN HẾT (SECTION 5.2 – 5.6)

Dưới đây là bảng kiểm toán chi tiết từng lệnh từ mục 5.2 đến 5.6 trong `design_02`, bóc tách số lượng và bản chất của các đối số:

| Mục trong `design_02` | Lệnh | Cú pháp hiện tại trong `design_02` | Bản chất cú pháp | Rủi ro & Bất tiện cho Giáo viên |
| :--- | :--- | :--- | :---: | :--- |
| **5.2.1** | `\LPNewSystem` | `\LPNewSystem[vars={x,y}]{he1}{2*x+y=5, ...}` | Lai (1 opt, 2 pos) | Phải nhớ `{he1}` đứng trước biểu thức hệ phương trình. |
| **5.2.2** | `\LPNewIneqSystem` | `\LPNewIneqSystem[vars=..., window=...]{bpt1}{...}` | Lai (1 opt, 2 pos) | Tương tự; nếu nhầm `vars` vào `{...}` sẽ văng lỗi parser. |
| **5.2.3** | `\LPNewObjective` | `\LPNewObjective[vars={x,y}]{F}{4*x+5*y}` | Lai (1 opt, 2 pos) | Phải nhớ `{F}` đứng trước `{expr}`. |
| **5.2.4** | `\LPMatrixNew` | `\LPMatrixNew[rows=2, cols=2]{A}{1, 2; 3, 4}` | Lai (1 opt, 2 pos) | Bất nhất: `rows` nằm trong `[...]`, còn ma trận nằm trong `{...}`. |
| **5.2.5** | `\LPSolveSystem` | `\LPSolveSystem[method=gauss]{he1}{he1_sol}` | Lai (1 opt, 2 pos) | **Nguy hiểm:** 2 chuỗi ID liên tiếp `{he1}{he1_sol}`. Đảo ngược là crash! |
| **5.2.6** | `\LPAnalyzeParamSystem` | `\LPAnalyzeParamSystem[param=m]{sys}{res}{eqs}` | Lai (1 opt, **3 pos**) | **Rất cồng kềnh:** 3 cặp ngoặc nhọn liên tiếp. Cực kỳ dễ nhầm vị trí. |
| **5.2.7** | `\LPAnalyzeIneqSystem` | `\LPAnalyzeIneqSystem[labels={...}]{bpt1}{res1}` | Lai (1 opt, 2 pos) | 2 cặp ID `{bpt1}{res1}` liên tiếp dễ lộn thứ tự đầu vào/đầu ra. |
| **5.2.8** | `\LPMatrixOp` | `\LPMatrixOp[op=mul]{res}{A}[B]` | **Cực dị (Trailing opt)** | "Hội chứng ngoặc vuông lơ lửng": Phép nhân có `[B]`, phép nghịch đảo thì không! |
| **5.3.2** | Semantic Getters | `\LPSystemGetCoeff{he1}{1}{x}`<br>`\LPOptGetPoint{opt}{max}{x}` | Thuần vị trí (**3 pos**) | 3 cặp ngoặc nhọn vị trí. Người dùng gõ nhầm `{x}{1}` sẽ lấy sai hệ số. |
| **5.4.1** | `\LPExplainRegionSteps` | `\LPExplainRegionSteps[testpoint=...]{payload}` | Lai (1 opt, 1 pos) | Vẫn ép ID nằm trong `{...}`, trong khi options nằm trong `[...]`. |
| **5.4.2** | `\LPPrintVertexTable` | `\LPPrintVertexTable[style=...]{opt-payload}` | Lai (1 opt, 1 pos) | Tương tự, không đồng bộ với phong cách gọi lệnh của TikZ/tcolorbox. |
| **5.4.3** | `\LPPrintVertexList` | `\LPPrintVertexList{reg-payload}` | Thuần vị trí (1 pos) | Không nhận options định dạng (dấu ngăn cách, ngoặc tọa độ). |
| **5.4.4** | `\LPPrintGaussSteps` | `\LPPrintGaussSteps[style=...]{sys-payload}` | Lai (1 opt, 1 pos) | Muốn thêm tùy chọn (bỏ bước, chú thích) phải nhồi vào `[...]` đầu. |
| **5.4.5** | `\LPPrintParamDiscussion` | `\LPPrintParamDiscussion[style=...]{sys-payload}` | Lai (1 opt, 1 pos) | Ép buộc ID trong `{...}`. |
| **5.4.6** | `\LPPrintMatrix` | `\LPPrintMatrix[style=pmatrix]{mat-id}` | Lai (1 opt, 1 pos) | Ép buộc ID trong `{...}`. |
| **5.4.7** | `\LPCasioSystemKeys` | `\LPCasioSystemKeys[model=580]{sys-id}` | Lai (1 opt, 1 pos) | Ép buộc ID trong `{...}`. |
| **5.4.8** | `\LPBalanceChemEq` | `\LPBalanceChemEq[style=...]{id}{reaction}` | Lai (1 opt, 2 pos) | 2 cặp `{...}`. Phải nhớ ID trước, chuỗi phản ứng sau. |
| **5.5.1** | `\LPBuildTrueFalse` | `\LPBuildTrueFalse[id=stem1]{reg-id}{opt-id}` | Lai (1 opt, **2 pos**) | **Rất nguy hiểm:** `{reg-id}{opt-id}`. Đảo ngược thành `{opt}{reg}` là hỏng toàn bộ logic sinh câu hỏi! |
| **5.5.2** | `\LPPrintTrueFalseItems`| `\LPPrintTrueFalseItems{stem-id}` | Thuần vị trí (1 pos) | Không có tùy chọn hiển thị đáp án, số cột, cỡ chữ. |
| **5.5.3** | `\LPFormatShortAnswer` | `\LPFormatShortAnswer[round=2]{opt}{max}` | Lai (1 opt, **2 pos**) | Tham số `{max}` là positional! Tại sao không là `target=max`? |
| **5.6.1** | `\LPTikzDrawRegion` | `\LPTikzDrawRegion[keys]{reg-payload-id}` | Lai (1 opt, 1 pos) | Đồ họa TikZ nhưng lại ép ID phải nằm ngoài ngoặc vuông cuối cùng! |
| **5.6.2** | `\LPTikzTestPoint` | `\LPTikzTestPoint[point={0,0}]{reg-payload}` | Lai (1 opt, 1 pos) | Không tự nhiên đối với cú pháp TikZ. |

---

## 3. PHÂN TÍCH NGUYÊN NHÂN SÂU XA & HẬU QUẢ VỀ MẶT SƯ PHẠM

### 3.1. Nguyên nhân Gốc rễ (Root Cause)
1. **Quán tính Thiết kế TeX Cổ điển (Legacy Macro Mentality):**  
   Ở giai đoạn đầu của dự án, các lệnh được hình dung như các hàm thủ tục: `\macro#1#2#3`. Khi chuyển dịch sang LaTeX3 (`expl3`), nhóm thiết kế mới chỉ áp dụng `l3keys` cho các lệnh lớn ở Section 5.1 mà chưa thực hiện một cuộc **cách mạng triệt để** trên toàn bộ hệ thống macro từ tầng tính toán đến tầng xuất bản.
2. **Ngộ nhận về "Macro Shorthand":**  
   Một quan niệm sai lầm trước đây cho rằng "Shorthand thì phải dùng vị trí cho ngắn gọn". Tuy nhiên, thực tế chứng minh:
   - Viết `\LPBuildTrueFalse[id=cau1]{mien1}{opt1}` không hề ngắn hơn hay dễ hiểu hơn so với:  
     `\LPBuildTrueFalse[id=cau1, region=mien1, opt=opt1]` hoặc `\LPBuildTrueFalse{cau1}[region=mien1, opt=opt1]`.
   - Ngược lại, cú pháp vị trí buộc giáo viên phải mở tài liệu ra tra cứu mỗi lần soạn đề: *"Lệnh này tham số nào đứng trước?"*.

### 3.2. Ba Hiểm họa Cốt tử của Cấu trúc Lai/Vị trí
1. **Lỗi Đảo Tham Số Âm Thầm (Silent Argument Swapping):**  
   Khi một lệnh có 2 tham số ID liên tiếp kiểu `\Cmd{idA}{idB}` (như `\LPSolveSystem{he1}{he1_sol}` hoặc `\LPBuildTrueFalse{reg}{opt}`), nếu giáo viên gõ nhầm thành `\Cmd{he1_sol}{he1}` hay `\LPBuildTrueFalse{opt}{reg}`, LaTeX không thể kiểm tra kiểu dữ liệu ở thời điểm biên dịch nếu cả hai đều là chuỗi ký tự. Hậu quả là chương trình sẽ báo lỗi nội bộ `expl3` khó hiểu (như `Key '...' not found` hoặc `Property list does not exist`), làm giáo viên hoang mang.
2. **Sự Kỳ Dị trong Cú pháp Phép toán (The Asymmetry of Matrix Operations):**  
   Cú pháp `\LPMatrixOp[op=mul]{res}{A}[B]` vi phạm tiêu chuẩn thiết kế API hiện đại:
   - Khi `op=inv`, người dùng viết: `\LPMatrixOp[op=inv]{res}{A}` (không có `[B]`).
   - Khi `op=mul`, người dùng viết: `\LPMatrixOp[op=mul]{res}{A}[B]` (có `[B]` ở đuôi).
   - Ngoặc vuông `[B]` lơ lửng ở cuối là một anti-pattern nghiêm trọng trong LaTeX.
3. **Bế tắc khi Cần Mở Rộng Tính Năng (Extensibility Bottleneck):**  
   Giả sử sau này muốn bổ sung tính năng in lời giải từng bước cho `\LPFormatShortAnswer` hoặc thêm tùy chọn làm tròn, cấu trúc positional buộc phải thêm đối số `#3, #4` hoặc nhồi nhét vào `[...]` đầu, làm phá vỡ toàn bộ mã nguồn cũ đã soạn.

---

## 4. BẢN THIẾT KẾ KIẾN TRÚC THUẦN KEY-VALUE (PURE & TARGETED KEY-VALUE PARADIGM)

Để giải quyết triệt để vấn đề này, `fastLinAlg` xác lập triết lý thiết kế tối thượng:

> **NGUYÊN TẮC THIẾT KẾ TỐI THƯỢNG:**  
> **"Mọi lệnh cấu hình, tính toán, sư phạm, khảo thí và đồ họa đều là Key-Value."**  
> Tuyệt đối không còn bất kỳ lệnh nào có từ 2 cặp ngoặc nhọn `{...}{...}` trở lên. Mọi cấu hình, dữ liệu và tham số đều được truyền tải qua các khóa tường minh (Self-Documenting Keys).

### 4.1. Chuẩn Hóa Hai Mẫu Cú Pháp Duy Nhất Toàn Package

Toàn bộ hệ sinh thái lệnh của `fastLinAlg` sẽ chỉ sử dụng đúng 2 mẫu cú pháp thanh lịch sau:

```
+------------------------------------------------------------------------+
| MẪU 1: THUẦN KEY-VALUE HOÀN TOÀN (PURE KEY-VALUE)                     |
|        \LPCmd[ id = <name>, key1 = val1, key2 = val2, ... ]            |
| -> Tự do 100%, không phụ thuộc thứ tự, hoàn hảo cho các lệnh có nhiều  |
|    thuộc tính và thiết lập.                                            |
+------------------------------------------------------------------------+
| MẪU 2: KEY-VALUE CÓ ĐỐI TƯỢNG ĐÍCH TƯỜNG MINH (TARGETED KEY-VALUE)     |
|        \LPCmd{ <id> }[ key1 = val1, key2 = val2, ... ]                 |
|        (hoặc tương đương: \LPCmd[ key1 = val1, ... ]{ <id> })          |
| -> Dành cho các lệnh hành động trên một đối tượng duy nhất (in ấn,     |
|    vẽ đồ họa, giải hệ). Đối tượng đích được làm nổi bật ngay đầu lệnh. |
+------------------------------------------------------------------------+
```

Đặc biệt, bộ phân giải `l3keys` của `fastLinAlg` sẽ hỗ trợ **tính tương đương 100% giữa Mẫu 1 và Mẫu 2**:
Nếu người dùng viết `\LPCmd[id=he1, ...]` hay `\LPCmd{he1}[...]`, hệ thống đều tự động gán `id = he1` vào cấu trúc dữ liệu chung mà không phát sinh bất kỳ xung đột nào!

---

## 5. THIẾT KẾ CHI TIẾT CÁC LỆNH TỪ \LPNewSystem ĐẾN HẾT THEO CHUẨN MỚI

### 5.1. Nhóm Khởi Tạo & Giải Hệ / Miền Nghiệm / Ma Trận (Thay thế Mục 5.2)

#### 1. Khai báo hệ phương trình tuyến tính: `\LPNewSystem`
* **Cú pháp Targeted Key-Value:**  
  `\LPNewSystem{ <sys-id> }[ vars = {x, y, z}, eq = { <eq1>, <eq2>, ... } ]`
* **Cú pháp Pure Key-Value:**  
  `\LPNewSystem[ id = <sys-id>, vars = {x, y, z}, eq = { <eq1>, <eq2>, ... } ]`
* **Khóa bắt buộc:** `id` (hoặc `{<id>}`), `eq` (danh sách phương trình).
* **Khóa tùy chọn:** `vars` (mặc định: tự động dò biến từ các phương trình).
* **Ví dụ:**
  ```latex
  \LPNewSystem{he1}[
    vars = {x, y},
    eq   = { 2*x + y = 5, x - 3*y = -1 }
  ]
  ```

#### 2. Khai báo hệ bất phương trình 2 ẩn: `\LPNewIneqSystem` (Alias: `\LPNewRegion`)
* **Cú pháp Targeted Key-Value:**  
  `\LPNewIneqSystem{ <system-id> }[ ineq = { <ineq1>, <ineq2>, ... }, vars = {x, y}, window = {-2:8, -2:8} ]`
* **Cú pháp Pure Key-Value:**  
  `\LPNewIneqSystem[ id = <system-id>, ineq = { ... }, window = {-2:8, -2:8} ]`
* **Khóa:**
  * `id` (hoặc `{<id>}`): Tên định danh hệ BPT.
  * `ineq`: Danh sách các bất phương trình phân tách bằng dấu phẩy.
  * `vars`: Danh sách 2 biến (mặc định: `{x, y}`).
  * `window`: Hộp bao tọa độ khảo sát `{xmin:xmax, ymin:ymax}`.

#### 3. Khai báo hàm mục tiêu tối ưu hóa: `\LPNewObjective`
* **Cú pháp Targeted Key-Value:**  
  `\LPNewObjective{ <obj-id> }[ expr = <expression>, vars = {x, y} ]`
* **Cú pháp Pure Key-Value:**  
  `\LPNewObjective[ id = <obj-id>, expr = <expression>, vars = {x, y} ]`
* **Ví dụ:** `\LPNewObjective{F}[ expr = 4*x + 5*y ]`

#### 4. Khai báo ma trận số học chính xác: `\LPMatrixNew`
* **Cú pháp Targeted Key-Value:**  
  `\LPMatrixNew{ <mat-id> }[ entries = { 1, 2; 3, 4 }, rows = 2, cols = 2 ]`
* **Cú pháp Pure Key-Value:**  
  `\LPMatrixNew[ id = <mat-id>, entries = { 1, 2; 3, 4 } ]`
* **Ưu điểm:** `rows` và `cols` có thể bỏ qua vì parser tự đếm số dòng (qua dấu `;`) và số cột (qua dấu `,`).

#### 5. Giải hệ phương trình tuyến tính: `\LPSolveSystem`
* **Cú pháp Targeted Key-Value:**  
  `\LPSolveSystem{ <sys-id> }[ method = gauss | cramer | inverse, into = <payload-id> ]`
* **Cú pháp Pure Key-Value:**  
  `\LPSolveSystem[ id = <sys-id>, into = <payload-id>, method = gauss ]`
* **Khóa:**
  * `into`: Tên Payload lưu kết quả (mặc định: tự động gán bằng `<sys-id>_sol`).
  * `method`: Thuật toán giải (`gauss` mặc định, `cramer`, `inverse`).

#### 6. Biện luận hệ phương trình chứa tham số $m$: `\LPAnalyzeParamSystem`
* **Cú pháp Targeted Key-Value:**  
  `\LPAnalyzeParamSystem{ <sys-id> }[ param = m, eq = { ... }, into = <param-payload-id> ]`
* **Cú pháp Pure Key-Value:**  
  `\LPAnalyzeParamSystem[ id = <sys-id>, param = m, eq = { ... }, into = <res-id> ]`
* **Ưu điểm vượt trội:** Triệt tiêu hoàn toàn 3 cặp ngoặc nhọn `{sys}{res}{eqs}` dễ nhầm lẫn trước đây!

#### 7. Phân tích miền nghiệm & Giải hệ BPT: `\LPAnalyzeIneqSystem` (Alias: `\LPAnalyzeRegion`)
* **Cú pháp Targeted Key-Value:**  
  `\LPAnalyzeIneqSystem{ <system-id> }[ into = <reg-payload-id>, vertex-labels = {O, A, B, C} ]`
* **Cú pháp Pure Key-Value:**  
  `\LPAnalyzeIneqSystem[ id = <system-id>, into = <reg-payload-id>, vertex-labels = auto ]`

#### 8. Thực thi các phép toán trên ma trận: `\LPMatrixOp`
* **Cú pháp Chuẩn hóa Thuần Key-Value (Chấm dứt "ngoặc vuông lơ lửng"):**  
  `\LPMatrixOp[ op = <operation>, a = <matA>, b = <matB>, into = <res-id>, power = <int>, scalar = <rat> ]`
* **Bảng ánh xạ các phép toán theo khóa rõ ràng:**
  ```latex
  % Phép nhân hai ma trận A * B -> C
  \LPMatrixOp[ op = mul, a = A, b = B, into = C ]

  % Phép nghịch đảo ma trận inv(A) -> A_inv
  \LPMatrixOp[ op = inv, a = A, into = A_inv ]

  % Tính định thức det(A) -> detA
  \LPMatrixOp[ op = det, a = A, into = detA ]

  % Phép lũy thừa A^5 -> A_pow
  \LPMatrixOp[ op = power, a = A, power = 5, into = A_pow ]

  % Nhân vô hướng 3 * A -> A_scaled
  \LPMatrixOp[ op = smul, a = A, scalar = 3, into = A_scaled ]
  ```
* **Lợi ích:** 100% nhất quán, không còn sự phân biệt kỳ dị giữa toán tử 1 ngôi và 2 ngôi!

---

### 5.2. Nhóm Lệnh Trình Bày Sư Phạm & Lời Giải SGK (Thay thế Mục 5.4)

Toàn bộ các lệnh sư phạm được chuẩn hóa theo mô hình `\LPCmd{ <payload-id> }[ <keys> ]` hoặc `\LPCmd[ id = <payload-id>, <keys> ]`:

#### 1. Lời giải 3 bước thử điểm chuẩn SGK: `\LPExplainRegionSteps`
* **Cú pháp:**  
  `\LPExplainRegionSteps{ <reg-payload-id> }[ point = auto | {x,y}, style = textbook | compact ]`
* **Khóa:**
  * `point`: Điểm thử nghiệm (mặc định: `auto` – ưu tiên $O(0,0)$, nếu bờ qua $O$ thì tự đổi sang $(1,0)$ hoặc $(0,1)$).
  * `style`: Kiểu trình bày văn bản sư phạm (`textbook` – chuẩn SGK Kết nối tri thức/Chân trời sáng tạo/Cánh diều; `compact` – vắn tắt).

#### 2. Bảng so sánh giá trị cực trị tại các đỉnh: `\LPPrintVertexTable`
* **Cú pháp:**  
  `\LPPrintVertexTable{ <opt-payload-id> }[ style = standard | compact, highlight = both | max | min | none ]`
* **Khóa:**
  * `style`: `standard` (bảng đầy đủ kẻ viền), `compact` (bảng tinh giản không viền dọc).
  * `highlight`: Tô đậm hoặc đóng khung dòng đạt cực đại/cực tiểu.

#### 3. Danh sách tọa độ đỉnh đa giác: `\LPPrintVertexList`
* **Cú pháp:**  
  `\LPPrintVertexList{ <reg-payload-id> }[ sep = semicolon | comma, math-mode = inline | display ]`
* **Khóa:**
  * `sep`: Dấu ngăn cách giữa tọa độ và giữa các điểm (mặc định: `semicolon` $O(0;0), A(0;5)$ theo chuẩn Việt Nam).

#### 4. Bảng biến đổi sơ cấp khử Gauss: `\LPPrintGaussSteps`
* **Cú pháp:**  
  `\LPPrintGaussSteps{ <sys-payload-id> }[ style = augmented | system, annotate = true | false ]`
* **Khóa:**
  * `annotate`: Hiển thị chú thích phép biến đổi hàng ($d_2 \leftarrow d_2 - 2d_1$).

#### 5. Văn bản biện luận hệ chứa tham số $m$: `\LPPrintParamDiscussion`
* **Cú pháp:**  
  `\LPPrintParamDiscussion{ <param-payload-id> }[ style = cases | textbook, show-determinants = true ]`

#### 6. In ma trận chuẩn LaTeX: `\LPPrintMatrix`
* **Cú pháp:**  
  `\LPPrintMatrix{ <mat-id> }[ type = pmatrix | bmatrix | vmatrix | Vmatrix ]`

#### 7. Quy trình bấm phím CASIO fx-580 / fx-880: `\LPCasioSystemKeys`
* **Cú pháp:**  
  `\LPCasioSystemKeys{ <sys-id> }[ model = 580 | 880, display = boxed | inline ]`

#### 8. Cân bằng phương trình phản ứng Hóa học: `\LPBalanceChemEq`
* **Cú pháp Chuẩn hóa Key-Value:**  
  `\LPBalanceChemEq[ reaction = "Fe + O2 -> Fe2O3", style = equation | system, into = chem1 ]`
* **Hoặc:**  
  `\LPBalanceChemEq{chem1}[ reaction = "Fe + O2 -> Fe2O3", style = equation ]`
* **Ưu điểm:** Loại bỏ việc phải truyền 2 chuỗi `{chem1}{Fe + O2 -> Fe2O3}` tách rời.

---

### 5.3. Nhóm Lệnh Khảo Thí Tốt Nghiệp THPT 2025+ (Thay thế Mục 5.5)

Khảo thí là phân hệ yêu cầu độ chính xác cao nhất về định dạng và tránh nhầm lẫn giữa các đối tượng:

#### 1. Sinh khẳng định trắc nghiệm Đúng/Sai Phần II: `\LPBuildTrueFalse`
* **Cú pháp cũ (Positional - Rất dễ sai):**  
  `\LPBuildTrueFalse[id = stem1]{reg-id}{opt-id}`
* **Cú pháp mới Chuẩn hóa Key-Value:**  
  `\LPBuildTrueFalse[ id = <stem-id>, region = <reg-id>, opt = <opt-id>, shuffle = true | false ]`
* **Hoặc Targeted Key-Value:**  
  `\LPBuildTrueFalse{ <stem-id> }[ region = <reg-id>, opt = <opt-id> ]`
* **Lợi ích:** Tên miền nghiệm `region` và bài toán tối ưu `opt` được đặt tên tường minh, không bao giờ có thể bị nhầm lẫn vị trí!

#### 2. In 4 ý trắc nghiệm chuẩn cấu trúc đề thi: `\LPPrintTrueFalseItems`
* **Cú pháp:**  
  `\LPPrintTrueFalseItems{ <stem-id> }[ layout = 1col | 2col, show-answers = true | false ]`
* **Khóa:**
  * `layout`: `1col` (xếp dọc 4 ý a, b, c, d), `2col` (chia 2 cột tiết kiệm diện tích trang đề thi).
  * `show-answers`: `true` (in kèm ký hiệu ĐÚNG/SAI cho lời giải chi tiết), `false` (cho đề thi học sinh).

#### 3. Chuẩn hóa ô trả lời ngắn Phần III: `\LPFormatShortAnswer`
* **Cú pháp cũ (Positional):**  
  `\LPFormatShortAnswer[round = 2, sep = comma]{<opt-payload>}{max | min}`
* **Cú pháp mới Chuẩn hóa Key-Value:**  
  `\LPFormatShortAnswer[ opt = <opt-payload>, target = max | min, round = 2, sep = comma, into = \macro ]`
* **Hoặc Targeted Key-Value:**  
  `\LPFormatShortAnswer{ <opt-payload> }[ target = max | min, round = 2, sep = comma, into = \macro ]`
* **Lợi ích:** Xóa bỏ tham số vị trí cuối `{max|min}`.

---

### 5.4. Nhóm Driver Trực Quan Hóa Đồ Họa TikZ (Thay thế Mục 5.6)

Đối với gói vẽ hình TikZ, người dùng LaTeX đã quá quen thuộc với tư duy `\node[keys]`, `\draw[keys]`. Do đó, lệnh vẽ của `fastLinAlg` phải đồng điệu tuyệt đối:

#### 1. Lệnh vẽ trọn gói miền nghiệm: `\LPTikzDrawRegion`
* **Cú pháp Targeted Key-Value:**  
  `\LPTikzDrawRegion{ <reg-payload-id> }[ axes = true, fill = cyan!15, show-vertices = true, ... ]`
* **Cú pháp Pure Key-Value:**  
  `\LPTikzDrawRegion[ id = <reg-payload-id>, axes = true, fill = cyan!15, ... ]`

#### 2. Lệnh vẽ điểm thử sư phạm kiểm chứng: `\LPTikzTestPoint`
* **Cú pháp Targeted Key-Value:**  
  `\LPTikzTestPoint{ <reg-payload-id> }[ point = {0, 0}, label = O, mark = checkmark ]`
* **Cú pháp Pure Key-Value:**  
  `\LPTikzTestPoint[ id = <reg-payload-id>, point = {0, 0}, label = O, mark = checkmark ]`

---

### 5.5. Hệ Thống Trích Xuất Dữ Liệu (Getters) — Có Cần Key-Value Không?

Riêng đối với hệ thống Getters (Section 5.3):
1. **Bộ Ba Vạn Năng Universal Dot-Notation (`\LPVal`, `\LPPrint`, `\LPGet`):**  
   - Cú pháp `\LPVal{he1.x}` hay `\LPPrint{LoiNhuanOpt.max}` bản chất là **Object Property Path (Cú pháp Truy xuất Thuộc tính Đối tượng)**, tương đương với `object.property` trong JavaScript, Python, C++.
   - Đây là mô hình gọn gàng, tự nhiên và tối ưu nhất cho việc nhúng biến vào trong các dòng text hoặc công thức toán. **Giữ nguyên 100% cú pháp này.**
2. **Semantic Named Getters:**  
   - Các macro đọc dữ liệu đơn giản như `\LPSystemGetSolution{he1}{x}` hay `\LPOptGetMax{opt}` là macro trích xuất nhanh 1 giá trị.
   - Tuy nhiên, đối với các getter có từ 2 tham số trở lên như `\LPSystemGetCoeff{he1}{1}{x}` hay `\LPOptGetPoint{opt}{max}{x}`, đề xuất cung cấp thêm phiên bản Key-Value:  
     `\LPSystemGetCoeff[ id = he1, eq = 1, var = x ]` hoặc cú pháp Dot-Notation vạn năng: `\LPVal{he1.eq.1.coeff.x}`.  
     Như vậy giáo viên không cần phải nhớ thứ tự tham số của các getter chuyên sâu.

---

## 6. MA TRẬN SO SÁNH TRẢI NGHIỆM TRƯỚC VÀ SAU CHUYỂN ĐỔI

| Tình huống sử dụng thực tế của Giáo viên | Cách viết cũ (Positional / Hybrid) | Cách viết MỚI (Pure / Targeted Key-Value) | Đánh giá Trải nghiệm |
| :--- | :--- | :--- | :---: |
| **Khai báo và giải hệ PT** | `\LPNewSystem[vars={x,y}]{he1}{2*x+y=5, x-3*y=-1}`<br>`\LPSolveSystem{he1}{he1_sol}` | `\LPNewSystem{he1}[eq={2*x+y=5, x-3*y=-1}]`<br>`\LPSolveSystem{he1}[into=he1_sol]` | Gọn gàng, tự nhiên, không thể nhầm lẫn. |
| **Nhân 2 ma trận** | `\LPMatrixOp[op=mul]{C}{A}[B]` *(ngoặc vuông cuối kì dị)* | `\LPMatrixOp[op=mul, a=A, b=B, into=C]` | Đẳng cấp, chuẩn mực, đối xứng hoàn hảo. |
| **Nghịch đảo ma trận** | `\LPMatrixOp[op=inv]{A_inv}{A}` | `\LPMatrixOp[op=inv, a=A, into=A_inv]` | Cùng một cấu trúc thống nhất với phép nhân. |
| **Sinh câu hỏi Đúng/Sai** | `\LPBuildTrueFalse[id=cau1]{mien1}{opt1}`<br>*(gõ nhầm {opt1}{mien1} là hỏng!)* | `\LPBuildTrueFalse[id=cau1, region=mien1, opt=opt1]` | Loại bỏ 100% rủi ro đảo nhầm tham số! |
| **Ô trả lời ngắn thi tốt nghiệp** | `\LPFormatShortAnswer[round=2]{opt1}{max}` | `\LPFormatShortAnswer{opt1}[target=max, round=2]` | Tường minh, dễ nhớ. |
| **Vẽ đồ họa TikZ** | `\LPTikzDrawRegion[fill=cyan!15]{mien1}` | `\LPTikzDrawRegion{mien1}[fill=cyan!15]`<br>hoặc `\LPTikzDrawRegion[id=mien1, fill=cyan!15]` | Đồng điệu 100% với tư duy đồ họa TikZ. |

---

## 7. ĐỀ XUẤT CẬP NHẬT TÀI LIỆU THIẾT KẾ GỐC `design_02`

Từ các kết quả phân tích trên, đề xuất phương án cập nhật toàn diện tài liệu [design-002_2026-11-19_api-fastlinalg-lpcompute.md](../design/design-002_2026-11-19_api-fastlinalg-lpcompute.md) như sau:

1. **Tái cấu trúc Section 5 thành Hệ Thống API Thuần Key-Value Thống Nhất:**
   - **Section 5.1:** Giữ vững 5 Lệnh Hợp Nhất Đẳng Cấp (`\LPSystem`, `\LPIneqSystem`, `\LPOptimize`, `\LPMatrix`, `\LPExam`).
   - **Section 5.2:** Tái định nghĩa toàn bộ 8 lệnh phân rã (`\LPNewSystem`, `\LPNewIneqSystem`, `\LPNewObjective`, `\LPMatrixNew`, `\LPSolveSystem`, `\LPAnalyzeParamSystem`, `\LPAnalyzeIneqSystem`, `\LPMatrixOp`) sang chuẩn **Targeted Key-Value / Pure Key-Value**. Loại bỏ hoàn toàn cú pháp positional cũ và "hội chứng ngoặc vuông lơ lửng" của ma trận.
   - **Section 5.4 (Sư phạm):** Chuẩn hóa tất cả 8 lệnh sư phạm (`\LPExplainRegionSteps`, `\LPPrintVertexTable`...) sang chuẩn Key-Value với khóa `id` hoặc đối số đích `{id}[keys]`.
   - **Section 5.5 (Khảo thí):** Chuẩn hóa `\LPBuildTrueFalse`, `\LPPrintTrueFalseItems`, `\LPFormatShortAnswer` với các khóa rõ ràng (`region`, `opt`, `target`).
   - **Section 5.6 (TikZ):** Chuẩn hóa `\LPTikzDrawRegion` và `\LPTikzTestPoint` đồng điệu chuẩn TikZ.
2. **Cập nhật Master Cheat Sheet (Mục 5.0.3):**
   - Thay đổi toàn bộ các cột cú pháp từ positional sang Key-Value chuẩn mực.
3. **Cập nhật MWE Section 6:**
   - Minh họa rõ ràng cả hai phong cách: Gọi lệnh hợp nhất Section 5.1 và Gọi lệnh phân rã Key-Value Section 5.2.

---

## 8. KẾT LUẬN

Việc người dùng chỉ ra điểm bất nhất *"các lệnh từ `\LPNewSystem` đến hết vẫn chưa sử dụng key-value"* là một phát hiện kiến trúc vô cùng giá trị. Nó giúp `fastLinAlg` không dừng lại ở một bản thiết kế nửa vời ("nửa hiện đại, nửa cổ điển"), mà tiến thẳng lên trở thành một **chuẩn mực API LaTeX3 đẳng cấp quốc tế**:
- Nhất quán 100% trong toàn bộ hơn 40 lệnh.
- Thân thiện tối đa với giáo viên Toán THPT, giảm tải triệt để gánh nặng trí nhớ.
- Dễ dàng mở rộng và tương thích dài hạn với kỳ thi Quốc gia 2025+ và hệ sinh thái đồ họa TikZ.
