# BÁO CÁO THẨM ĐỊNH VÀ THIẾT KẾ KIẾN TRÚC LỆNH DẠNG KEY-VALUE TRONG FASTLINALG
**Mã tài liệu:** `REV-004` · **Phiên bản:** `1.0` · **Ngày lập:** `2026/11/19`  
**Chuyên trách:** Kiến trúc sư Trưởng LaTeX3 (`expl3`) & Chuyên gia Thiết kế Hệ thống Giao diện Người dùng (UI/API UX Architect)  
**Trọng tâm:** Thẩm định cấu trúc lệnh vị trí (Positional Arguments) vs. Cấu trúc Key-Value (`l3keys`) — Đề xuất Mô hình Lệnh Đẳng cấp, Tối ưu hóa Trải nghiệm Giáo viên Toán GDPT 2018  

---

## 1. ĐẶT VẤN ĐỀ: VÌ SAO PHẢI TIẾN LÊN KIẾN TRÚC KEY-VALUE?

### 1.1. Hiện trạng của Cấu trúc Lệnh Vị trí (Positional Arguments)
Trong bản thảo ban đầu của `design_02`, phần lớn các lệnh sử dụng phong cách LaTeX cổ điển với các cặp ngoặc nhọn `{...}` liên tiếp và ngoặc vuông `[...]` ở đầu:
- `\LPNewSystem[vars={x,y}]{sysId}{ 2*x + y = 5, x - 3*y = -1 }`
- `\LPAnalyzeParamSystem[param=m]{paramSys}{pl}{ m*x + y = 2, x + m*y = 2 }`
- `\LPOptimize[goal=max]{regId}{objId}{optPayload}`
- `\LPMatrixOp[op=mul]{resId}{matA}[matB]`
- `\LPBuildTrueFalse[id=stem1]{regId}{optId}`

### 1.2. Những Hạn Chế Cốt Tử của Cấu trúc Lệnh Vị Trí (Positional Anti-patterns)
1. **Gánh nặng Trí nhớ (Cognitive Overload):**
   Người dùng bắt buộc phải nhớ thứ tự các đối số. Ví dụ với `\LPOptimize{regId}{objId}{optPayload}`:
   - Cái nào đứng trước? Miền nghiệm `regId` hay Hàm mục tiêu `objId`?
   - Tên kết quả `optPayload` nằm ở đâu? Nếu gõ nhầm thành `\LPOptimize{objId}{regId}{optPayload}` thì chương trình sẽ báo lỗi âm thầm hoặc sinh kết quả sai lệch.
2. **"Hội chứng Ngoặc Vuông Lơ Lửng" (Trailing Optional Brackets):**
   Trong lệnh `\LPMatrixOp[op=mul]{resId}{matA}[matB]`:
   - Phép nhân hai ma trận cần `matB` (đặt trong ngoặc vuông cuối `[matB]`).
   - Nhưng phép nghịch đảo `inv`, định thức `det`, chuyển vị `transpose` lại **không có** `matB`.
   - Cú pháp lúc thì `{matA}[matB]`, lúc thì chỉ `{matA}` khiến code LaTeX trở nên chắp vá, bất nhất và rất khó viết tài liệu hướng dẫn.
3. **Khó Mở Rộng Tham Số (Inflexibility):**
   Khi muốn bổ sung thêm các tùy chọn mới (ví dụ: giới hạn số bước khử Gauss, chọn thuật toán, thiết lập dung sai sai số `tol`, chế độ gán nhãn tự động), cấu trúc positional buộc phải nhồi nhét vào một cặp `[options]` ở đầu, trong khi thân lệnh vẫn là một mớ `{arg1}{arg2}{arg3}` rối rắm.
4. **Đối chiếu với các Package Đẳng cấp Quốc tế (`TikZ`, `tcolorbox`, `fastgeo`):**
   Các gói lệnh hiện đại và thành công nhất trong hệ sinh thái TeX đều dùng triệt để kiến trúc **Single Key-Value Interface**:
   ```latex
   % Phong cách TikZ / tcolorbox / fastgeo:
   \GeoPoint{id=A, pos={1, 2}}
   \GeoLine{id=d, through={A, B}, style=dashed}
   \GeoSolve{type=linear-system, equations={...}, into=sys}
   ```
   Rõ ràng, mô hình Key-Value loại bỏ 100% sự mơ hồ về thứ tự đối số, tự tài liệu hóa (self-documenting), và cực kỳ thanh lịch.

---

## 2. BẢN ĐẶC TẢ THIẾT KẾ: BỘ KHÓA KEY-VALUE ĐẲNG CẤP (`l3keys`) CHO FASTLINALG

Chúng ta đề xuất chuẩn hóa toàn bộ các lệnh của `fastLinAlg` theo mô hình **Đa năng Hóa qua Key-Value (Unified Key-Value Interface)** với các họ khóa (`l3keys`) chuẩn mực.

### 2.1. Lệnh Khởi tạo & Giải Hệ Phương Trình Tuyến Tính: `\LPSystem`
Thay vì tách thành `\LPNewSystem`, `\LPSolveSystem`, `\LPAnalyzeParamSystem`, chúng ta cung cấp **Lệnh Hợp Nhất Siêu Cấp `\LPSystem`**:

```latex
% 1. Hệ phương trình số học chuẩn (Toán 9, Chuyên đề 10.2):
\LPSystem{
    id       = hePT1,
    vars     = {x, y, z},
    eqs      = {
        2*x + y - z = 1,
        x - 2*y + 3*z = 7,
        3*x - y + 2*z = 8
    },
    solve    = true,            % Tự động giải Gauss-Jordan
    into     = kqPT1,           % Lưu payload kết quả vào ID này
    method   = gauss-jordan,    % Tùy chọn: gauss, cramer, rref
    trace    = true             % Ghi lại các bước biến đổi d2 <- d2 - 2*d1
}

% 2. Hệ phương trình chứa tham số m (Toán 9, 10):
\LPSystem{
    id       = heChuaM,
    vars     = {x, y},
    param    = m,               % Nhận diện tham số
    eqs      = {
        m*x + y = 2,
        x + m*y = 2
    },
    analyze  = true,            % Tự động phân tích Cramer D, Dx, Dy
    into     = kqBienLuan
}
```

*Ưu điểm vượt trội:*
- Giáo viên chỉ cần khai báo **duy nhất lệnh `\LPSystem`**.
- Muốn định nghĩa không giải: bỏ `solve`.
- Muốn giải ngay và đóng gói payload: thêm `solve = true, into = <id>`.
- Muốn biện luận tham số: chỉ cần khai báo `param = m`.

---

### 2.2. Lệnh Khởi tạo & Phân tích Hệ Bất Phương Trình / Miền Nghiệm: `\LPIneqSystem` (alias `\LPRegion`)

```latex
% Khai báo và giải trọn gói miền nghiệm (Toán 10, Chuyên đề 12.2):
\LPIneqSystem{
    id       = mienD,
    vars     = {x, y},
    ineqs    = {
        x - y <= 1,
        x + 2*y <= 10,
        x >= 0,
        y >= 0
    },
    window   = {-1, -1, 7, 7},   % Khung cửa sổ tọa độ bao
    labels   = {d1, d2, Ox, Oy}, % Nhãn tên các đường biên
    solve    = true,             % Chạy thuật toán cắt đa giác Sutherland-Hodgman
    into     = payloadMienD,     % Đóng gói kết quả miền nghiệm
    testpoint = auto             % Tự động tìm điểm thử nghiệm (ưu tiên O(0;0))
}
```

*Ưu điểm:*
- Khai báo các bất phương trình tự nhiên `ineqs = {...}`.
- Có thể chỉ định trực tiếp nhãn các đường thẳng bờ `labels = {...}` và khung cửa sổ `window = {...}` ngay trong 1 khối lệnh trực quan.

---

### 2.3. Lệnh Tối Ưu Hóa Tuyến Tính Đẳng Cấp: `\LPOptimize`

Loại bỏ hoàn toàn sự lúng túng giữa 3 đối số vị trí `{regId}{objId}{payloadId}`. Tất cả được tường minh hóa 100%:

```latex
% Cách 1: Tối ưu với Hàm mục tiêu đã khai báo từ trước
\LPOptimize{
    region    = payloadMienD,    % Nạp miền nghiệm đã phân tích
    objective = hamF,            % Hoặc ID hàm mục tiêu
    goal      = max,             % max | min
    into      = optKetQua        % ID lưu trữ payload kết quả tối ưu
}

% Cách 2: Tối ưu trực tiếp với biểu thức inline cực nhanh (Quick Optimization)
\LPOptimize{
    region    = payloadMienD,
    expr      = 2*x + 3*y,       % Không cần tạo trước \LPNewObjective!
    goal      = max,
    into      = optKetQua
}
```

*Đánh giá:*
- Khả năng tiếp nhận cả `objective = <id>` lẫn `expr = <expression>` trong cùng một giao diện Key-Value mang lại sự tự do tối đa cho giáo viên.

---

### 2.4. Lệnh Đại Số Ma Trận Toàn Năng: `\LPMatrix`

Thay thế hoàn toàn cấu trúc rời rạc `\LPMatrixNew` và `\LPMatrixOp[op=...]{res}{matA}[matB]`:

```latex
% 1. Khởi tạo ma trận:
\LPMatrix{
    id      = A,
    rows    = 2, cols = 2,
    entries = {1, 2; 3, 4}       % Cho phép cả định dạng dấu chấm phẩy hoặc phẩy
}

% 2. Thực hiện phép toán hai ngôi (Nhân ma trận):
\LPMatrix{
    op      = mul,               % add, sub, mul, solve
    of      = {A, B},            % Hai toán hạng đặt chung trong list 'of'
    into    = C
}

% 3. Thực hiện phép toán đơn ngôi (Nghịch đảo, Chuyển vị, Định thức):
\LPMatrix{
    op      = inv,               % inv, transpose, adjoint, rref, charpoly
    of      = A,
    into    = A_inv
}
```

*So sánh UX:*
- Cũ: `\LPMatrixOp[op=mul]{C}{A}[B]` $\to$ Khó nhớ `[B]` đặt ở đâu.
- Mới: `\LPMatrix{op=mul, of={A, B}, into=C}` $\to$ Chuẩn toán học quốc tế, trong sáng tuyệt đối!

---

### 2.5. Lệnh Sinh Câu Hỏi Khảo Thí 2025+: `\LPExam`

```latex
% Tạo trọn gói bộ câu hỏi Đúng/Sai và Trả lời ngắn:
\LPExam{
    type        = true-false,    % true-false | short-answer
    id          = cau4,
    region      = payloadMienD,
    optimum     = optKetQua,
    round       = 2,             % Làm tròn số
    sep         = comma,         % Chuẩn Việt Nam: 3,14
    scramble    = false          % Trộn thứ tự mệnh đề
}

% Xuất đề thi ra trang in:
\LPPrintExam{cau4}
```

---

## 3. BẢNG SO SÁNH TRỰC DIỆN (HEAD-TO-HEAD COMPARISON)

| Tác vụ | Phong cách Cũ (Positional v1.4) | Phong cách Đẳng cấp Mới (Key-Value v2.0) | Đánh giá Trải nghiệm Người dùng (UX) |
| :--- | :--- | :--- | :--- |
| **Khai báo & giải hệ PT** | `\LPNewSystem[vars={x,y}]{sys}{...}`<br>`\LPSolveSystem{sys}{kq}` | `\LPSystem{id=sys, eqs={...}, solve=true, into=kq}` | **Giảm 50% số dòng lệnh**, không phải quản lý 2 lệnh rời rạc. |
| **Biện luận hệ chứa $m$** | `\LPAnalyzeParamSystem[param=m]{s}{pl}{...}` | `\LPSystem{id=s, param=m, eqs={...}, into=pl}` | Tự nhiên, tham số `param=m` nằm cùng cấp với phương trình. |
| **Tối ưu hàm mục tiêu** | `\LPOptimize[goal=max]{reg}{obj}{opt}` | `\LPOptimize{region=reg, obj=obj, goal=max, into=opt}` | **Loại bỏ 100% việc nhớ nhầm thứ tự** đối số `{reg}` và `{obj}`. |
| **Nhân 2 ma trận** | `\LPMatrixOp[op=mul]{C}{A}[B]` | `\LPMatrix{op=mul, of={A, B}, into=C}` | Xóa bỏ "ngoặc vuông lơ lửng" `[B]`, cú pháp danh sách `of={A,B}` cực đẹp. |
| **Tính ma trận nghịch đảo** | `\LPMatrixOp[op=inv]{InvA}{A}` | `\LPMatrix{op=inv, of=A, into=InvA}` | Nhất quán hoàn toàn với phép nhân, chỉ thay đổi toán tử `op`. |
| **Vẽ đồ thị TikZ trọn gói** | `\LPTikzDrawRegion[grid,axes]{pl}` | `\LPTikzDrawRegion{region=pl, grid=true, axes=true}` | Đồng bộ họ khóa với các lệnh tính toán. |

---

## 4. CHIẾN LƯỢC TƯƠNG THÍCH KÉP (DUAL-SYNTAX COMPATIBILITY ARCHITECTURE)

Một thiết kế đẳng cấp không bao giờ "bẻ gãy" (break) mã nguồn cũ của người dùng. Do đó, chúng ta áp dụng **Mô hình Wrapper Thông minh (Smart Syntax Wrapper)**:

```
                            NGƯỜI DÙNG LATEX
                                   │
         ┌─────────────────────────┴─────────────────────────┐
         ▼                                                   ▼
[Cú pháp Đẳng cấp: Key-Value]                  [Cú pháp Nhanh: Positional Shortcut]
\LPSystem{id=..., eqs=..., into=...}          \LPNewSystem[vars]{id}{eqs}
\LPOptimize{region=..., into=...}             \LPOptimize[goal]{reg}{obj}{into}
         │                                                   │
         └─────────────────────────┬─────────────────────────┘
                                   ▼
                BỘ PHÂN TÍCH THỐNG NHẤT (L1 PARSER)
                     \fastlinalg_system_parse:n
                                   │
                                   ▼
                    CORE COMPUTE & SOLVERS (L4)
```

1. **Giao diện Cốt lõi (Primary Core):** 100% được hiện thực bằng cơ chế `l3keys` của LaTeX3.
2. **Cú pháp Positional cổ điển (`\LPNewSystem`, `\LPNewRegion`, `\LPMatrixOp`):** Được xem là các **Shorthand Macros** mỏng (thin wrappers), tự động đóng gói các đối số thành danh sách key-value rồi chuyển tiếp vào hàm lõi `expl3`.
3. Nhờ vậy:
   - Giáo viên mới học hoặc thích viết code chuyên nghiệp: Dùng **Key-Value**.
   - Giáo viên quen gõ ngắn gọn trong đề thi trắc nghiệm: Vẫn dùng được các lệnh positional mà không bị lỗi thời!

---

## 5. BỘ TỪ KHÓA CHUẨN HÓA (STANDARDIZED KEY DICTIONARY)

Để đảm bảo tính nhất quán xuyên suốt toàn bộ hệ thống package, các khóa trong tất cả các lệnh phải tuân thủ nghiêm ngặt từ điển sau:

```
+--------------------+---------------------------------------------------------------+
| KHÓA CHUẨN (KEY)   | Ý NGHĨA VÀ PHẠM VI ÁP DỤNG TRÊN TOÀN GÓI                      |
+--------------------+---------------------------------------------------------------+
| id                 | Định danh đối tượng được khởi tạo hoặc gán nhãn              |
| into               | Định danh Payload kết quả đầu ra cần lưu trữ                  |
| of                 | Đối tượng nguồn hoặc danh sách toán hạng đầu vào ({A, B})    |
| vars               | Danh sách các biến ẩn số ({x, y} hoặc {x, y, z})             |
| param              | Tham số biện luận (m, k, a...)                                |
| eqs / ineqs        | Khối phương trình hoặc bất phương trình đầu vào               |
| goal               | Mục tiêu tối ưu (max | min)                                   |
| op                 | Phép toán ma trận (add, sub, mul, inv, det, rank, rref...)    |
| solve              | Cờ boolean (true | false): cho phép giải tự động ngay          |
| trace              | Cờ boolean: ghi vết các bước giải chi tiết sư phạm            |
| format             | Định dạng xuất dữ liệu (fraction, decimal, textbook...)       |
| round              | Số chữ số làm tròn sau dấu phẩy thập phân                     |
| sep                | Ký tự phân cách số thập phân (comma: 3,14 | dot: 3.14)        |
+--------------------+---------------------------------------------------------------+
```

---

## 6. KẾT LUẬN & ĐỀ XUẤT HÀNH ĐỘNG

1. **Khẳng định tính đúng đắn:** Đề xuất chuyển dịch sang kiến trúc **Key-Value** là một bước nhảy vọt về chất lượng kiến trúc, đưa `fastLinAlg` lên cùng đẳng cấp với `fastgeo`, `tcolorbox`, và `pgf/TikZ`.
2. **Kế hoạch hành động:**
   - [x] Lập báo cáo thẩm định `REV-004` (tài liệu này).
   - [ ] Cập nhật tài liệu thiết kế gốc `design-002_2026-11-19_api-fastlinalg-lpcompute.md` lên **v2.0**: Bổ sung đặc tả các lệnh Key-Value thống nhất (`\LPSystem`, `\LPIneqSystem`, `\LPOptimize`, `\LPMatrix`, `\LPExam`) bên cạnh các macro viết tắt tương thích ngược.
