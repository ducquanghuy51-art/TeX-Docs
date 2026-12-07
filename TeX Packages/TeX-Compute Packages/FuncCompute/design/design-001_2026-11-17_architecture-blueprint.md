# KIẾN TRÚC HỆ THỐNG TÍNH TOÁN GIẢI TÍCH & PHÂN TÍCH HÀM SỐ (CALCULUS BACKEND)
## TÀI LIỆU THIẾT KẾ PHÂN TÁCH MODULE & GIAO THỨC TÍCH HỢP ĐỘC LẬP (SoC ARCHITECTURE)

**Định danh hệ thống:** `FuncCompute` / `olympcalc`  
**Vai trò kiến trúc:** Principal Systems Architect, API Integration Lead & Modularity Expert  
**Nguyên tắc tối thượng:** Strict Separation of Concerns (SoC) — Độc lập hoàn toàn với tầng hiển thị (Frontend-Agnostic). Backend là một cỗ máy tính toán số học và cấu trúc dữ liệu thuần túy; các thư viện đồ họa (`tikz`, `pgfplots`, `tkz-tab`) đóng vai trò các lớp tiêu thụ dữ liệu độc lập thông qua chuẩn giao thức (Payload Contracts).

---

```
                                KIẾN TRÚC TỔNG THỂ HỆ THỐNG
   
   ┌────────────────────────────────────────────────────────────────────────┐
   │                           TẦNG BẢO VỆ API CÔNG KHAI                    │
   │                          olympcalc-api.sty (l3keys)                    │
   └───────────────────────────────────┬────────────────────────────────────┘
                                       │
                                       ▼
   ┌────────────────────────────────────────────────────────────────────────┐
   │                        LÕI ĐIỀU PHỐI & ĐÓNG GÓI                        │
   │                              Core.Exporter                             │
   │      (Chuyển đổi dữ liệu toán học sang Payload chuẩn hóa, Immutable)   │
   └───────────────┬───────────────────┬───────────────────┬────────────────┘
                   │                   │                   │
                   ▼                   ▼                   ▼
         ┌───────────────────┐ ┌───────────────┐ ┌──────────────────┐
         │    Core.Solver    │ │Core.Evaluator │ │   Core.Parser    │
         │  (Bộ giải số trị) │ │(Sai phân FDM) │ │ (AST & Registry) │
         └─────────┬─────────┘ └───────┬───────┘ └────────┬─────────┘
                   │                   │                  │
                   └───────────────────┴──────────────────┘
                                       │
                                       ▼
   ┌────────────────────────────────────────────────────────────────────────┐
   │                     TẦNG TIÊU THỤ DỮ LIỆU (FRONTEND)                   │
   │       TikZ Wrapper      │      tkz-tab Wrapper    │    JSON/HTML Export│
   │  (Chỉ vẽ theo tọa độ)   │ (Chỉ dựng bảng theo dấu)│   (Headless TeX)   │
   └────────────────────────────────────────────────────────────────────────┘
```

---

## 1. CORE MODULE ISOLATION (KIẾN TRÚC MODULE ĐỘC LẬP)

Để hệ thống mở rộng quy mô mà không bị lỗi dây chuyền (regression), backend được chia thành 4 module độc lập tuyệt đối. Mỗi module tuân thủ nguyên tắc Đơn nhiệm (Single Responsibility Principle - SRP), có không gian tên (namespace) riêng và chỉ giao tiếp qua giao diện được định nghĩa trước.

### 1.1. Module 1: `Core.Parser` (`olympcalc-parser`)
- **Trách nhiệm duy nhất (Single Responsibility):** Phân tích cú pháp biểu thức toán học (Lexing/Parsing), chuẩn hóa biểu thức thành Abstract Syntax Tree (AST) hoặc token list thực thi trong `l3fp`/Lua, khởi tạo đối tượng hàm số và quản lý vòng đời bộ nhớ đệm (Cache/Memoization Lifecycle).
- **Phạm vi xử lý:**
  - Tiếp nhận chuỗi ký tự thô: ví dụ `{x^3 - 3*x}`, `{sin(x) / (x + 1)}`.
  - Phân tích và kiểm tra tính hợp lệ toán học của biểu thức.
  - Quản lý thanh ghi đối tượng (`Object Registry`): Gán định danh định danh (Handle) duy nhất cho hàm trong bộ nhớ.
  - Quản lý cờ bộ nhớ đệm (Cache Flags): Lưu trạng thái tính toán của các thuộc tính dẫn xuất; thực hiện vô hiệu hóa bộ nhớ đệm (`Cache Invalidation`) khi biểu thức hoặc miền khảo sát bị thay đổi.
- **Ranh giới cô lập:** `Core.Parser` **không** thực hiện bất kỳ phép tính số trị nào, **không** tính đạo hàm, và **không** biết nghiệm của hàm số.

### 1.2. Module 2: `Core.Evaluator` (`olympcalc-evaluator`)
- **Trách nhiệm duy nhất:** Đánh giá giá trị hàm số tại các điểm rời rạc $x \in \mathbb{R}$, tính đạo hàm số trị bằng sai phân hữu hạn (Finite Difference Methods - FDM), và tạo luồng tọa độ lấy mẫu thô.
- **Phạm vi xử lý:**
  - Tính toán giá trị số thực chính xác kép: $y = f(x)$.
  - Tính đạo hàm cấp 1 ($f'(x)$) và đạo hàm cấp 2 ($f''(x)$) sử dụng thuật toán Sai phân trung tâm bậc 4 (Fourth-Order Central Difference):
    $$f'(x) \approx \frac{-f(x + 2h) + 8f(x + h) - 8f(x - h) + f(x - 2h)}{12h} \quad (h = 10^{-5})$$
  - Sinh chuỗi tọa độ rời rạc phân bố đều hoặc thích ứng (adaptive sampling) trên đoạn $[a, b]$.
- **Ranh giới cô lập:** `Core.Evaluator` là một cỗ máy phi trạng thái (Stateless Engine). Module này không lưu trữ kết quả, không phán đoán nghiệm hay tiệm cận, và không biết mục đích của luồng tọa độ được sinh ra.

### 1.3. Module 3: `Core.Solver` (`olympcalc-solver`)
- **Trách nhiệm duy nhất:** Xử lý toàn bộ các bài toán giải tích số phức tạp: Thuật toán dò tìm nghiệm, định vị điểm cực trị, dò quét tiệm cận toàn diện, tìm giao điểm giữa hai hàm số, và thuật toán phân hoạch phổ tham số ($f(x) = m$).
- **Phạm vi xử lý:**
  - **Dò tìm nghiệm (Root-Finding):** Kết hợp quét khoanh vùng (Bracket Search) với bộ giải lai Bisection + Newton-Raphson để tìm nghiệm phương trình $f(x) = 0$ và điểm tới hạn $f'(x) = 0$.
  - **Phát hiện tiệm cận (Asymptote Detection):**
    - Tiệm cận đứng: Dò quét các điểm kỳ dị (poles) nơi $1/f(x) \to 0$, tính giới hạn một phía $\lim_{x \to x_0^\pm} f(x)$.
    - Tiệm cận ngang: Khảo sát sự hội tụ của chuỗi giá trị tại $x \to \pm\infty$.
    - Tiệm cận xiên: Tính hệ số góc $a = \lim_{x \to \pm\infty} \frac{f(x)}{x}$ và hệ số tự do $b = \lim_{x \to \pm\infty} [f(x) - ax]$.
  - **Giao điểm hai hàm số ($f \cap g$):** Giải phương trình $h(x) = f(x) - g(x) = 0$.
  - **Phân hoạch tham số (Parametric Solver):** Thực thi thuật toán phân rã phổ giá trị cực trị để biện luận số nghiệm của phương trình $f(x) = m$.
- **Ranh giới cô lập:** `Core.Solver` chỉ giao tiếp với `Core.Evaluator` như một "hộp đen" nhận hàm và trả về giá trị số. `Core.Solver` trả về các tập hợp toán học thuần túy (danh sách nghiệm thực, hệ số đường thẳng), không định dạng chuỗi hiển thị.

### 1.4. Module 4: `Core.Exporter` (`olympcalc-exporter`)
- **Trách nhiệm duy nhất:** Đóng gói toàn bộ kết quả từ Parser, Evaluator và Solver thành các cấu trúc dữ liệu chuẩn hóa (Payloads) bất biến (immutable), sẵn sàng để các gói bên ngoài tiêu thụ.
- **Phạm vi xử lý:**
  - Thu thập các điểm đặc biệt (nghiệm, cực trị, điểm gián đoạn) từ `Core.Solver`.
  - Phân tích chiều biến thiên và dấu đạo hàm trên từng khoảng xác định.
  - Đóng gói dữ liệu thành các Payload: `VariationTablePayload`, `CurvePathPayload`, `ParametricSpectrumPayload`.
- **Ranh giới cô lập:** `Core.Exporter` hoàn toàn độc lập với các thư viện vẽ hình. Nó không chứa bất kỳ từ khóa nào của `tikz`, `tkz-tab`, hay mã màu LaTeX.

---

### Sơ đồ Luồng Phụ thuộc Đơn hướng (Unidirectional Dependency Graph)

```
        ┌────────────────────────────────────────────────────────┐
        │                      Core.Parser                       │
        │           (AST, Registry, Cache Management)            │
        └───────────────────────────┬────────────────────────────┘
                                    │ consumes AST
                                    ▼
        ┌────────────────────────────────────────────────────────┐
        │                     Core.Evaluator                     │
        │           (Point Eval, FDM Derivatives, Stream)        │
        └───────────────────────────┬────────────────────────────┘
                                    │ evaluates f(x), f'(x)
                                    ▼
        ┌────────────────────────────────────────────────────────┐
        │                      Core.Solver                       │
        │     (Roots, Extrema, Asymptotes, Parametric m)         │
        └───────────────────────────┬────────────────────────────┘
                                    │ raw mathematical sets
                                    ▼
        ┌────────────────────────────────────────────────────────┐
        │                      Core.Exporter                     │
        │        (Standardized Payloads: Tables, Segments)       │
        └───────────────────────────┬────────────────────────────┘
                                    │ provides payloads
                                    ▼
        ┌────────────────────────────────────────────────────────┐
        │               Integration API (l3keys)                 │
        │    \olympcalc_get_variation_table:nN, \olympcalc_...   │
        └────────────────────────────────────────────────────────┘
```

> **Quy tắc phụ thuộc bất biến:**
> - Các mũi tên phụ thuộc chỉ đi từ trên xuống dưới.
> - Tuyệt đối không có phụ thuộc vòng (Circular Dependency).
> - Mỗi tầng bên dưới xem tầng bên trên như một dịch vụ cung cấp dữ liệu độc lập.

---

## 2. THE "INTERFACE-AGNOSTIC" PAYLOAD (CẤU TRÚC DỮ LIỆU ĐỘC LẬP GIAO DIỆN)

Một lỗi kiến trúc phổ biến trong các gói LaTeX cũ là trả về chuỗi đã nhúng sẵn cú pháp giao diện (ví dụ trả về `\tkzTabLine{+,0,-}`). Điều này phá vỡ tính mở rộng. Trong hệ thống này, mọi Payload xuất xưởng từ `Core.Exporter` đều là **Dữ liệu Toán học & Tô-pô Thuần túy (Pure Mathematical & Topological Data)**.

### 2.1. Cấu trúc Payload: Bảng Biến Thiên (`VariationTablePayload`)
Bảng biến thiên được mô hình hóa như một cấu trúc tô-pô 1 chiều gồm các nút (Nodes) và các cạnh/khoảng mở (Intervals).

#### Quy chuẩn Kiểu dữ liệu trong `expl3` (`prop` & `seq`):
Dữ liệu được lưu trong một Property List trung tâm chứa các định danh trỏ tới các Sequence chi tiết:

```latex
% Khởi tạo cấu trúc payload bất biến
\prop_new:N \l_olympcalc_payload_vartab_prop

% Định dạng cấu trúc:
% \prop_put:Nnn \l_olympcalc_payload_vartab_prop { nodes_seq }        { <tên_seq_chứa_nút> }
% \prop_put:Nnn \l_olympcalc_payload_vartab_prop { intervals_seq }    { <tên_seq_chứa_khoảng> }
% \prop_put:Nnn \l_olympcalc_payload_vartab_prop { asymptotes_prop }  { <tên_prop_chứa_tiệm_cận> }
```

#### Chi tiết các trường dữ liệu toán học:
1. **Danh sách các Nút (Nodes Sequence):**
   Mỗi phần tử đại diện cho một mốc hoành độ quan trọng, được lưu dưới dạng một tuple tường minh:
   ```latex
   {
     x_val       = { -1.0 },              % Giá trị số thực chính xác
     x_display   = { -1 },                % Chuỗi hiển thị toán học
     node_type   = { local_maximum },     % Thuộc tính tô-pô: boundary | local_maximum | local_minimum | inflection | pole
     f_val       = { 2.0 },               % Giá trị hàm số
     f_display   = { 2 },                 % Chuỗi hiển thị giá trị
     f_prime_val = { 0.0 },               % Giá trị đạo hàm tại điểm: 0.0 hoặc undefined
     continuity  = { continuous }         % continuous | discontinuity_jump | discontinuity_infinite
   }
   ```

2. **Danh sách các Khoảng biến thiên (Intervals Sequence):**
   Mỗi phần tử mô tả một khoảng giữa hai nút liên tiếp $(x_k, x_{k+1})$:
   ```latex
   {
     left_index   = 1,
     right_index  = 2,
     f_prime_sign = { -1 },               % Dấu đạo hàm: +1 (dương), -1 (âm), 0 (hằng số)
     monotonicity = { strictly_decreasing }, % strictly_increasing | strictly_decreasing | stationary
     is_defined   = { true }              % false nếu khoảng nằm ngoài miền xác định
   }
   ```

3. **Tính độc lập của Payload:**
   Backend **không** chỉ định hướng mũi tên vẽ lên hay vẽ xuống, không định nghĩa mã màu hay độ cao hàng. Tầng frontend tự đọc `monotonicity = strictly_decreasing` để quyết định vẽ mũi tên đi xuống trong `tkz-tab` hoặc dựng đồ thị tương ứng.

---

### 2.2. Cấu trúc Payload: Quỹ đạo Đồ thị (`CurvePathPayload`)
Để hỗ trợ vẽ đường cong mượt mà mà không làm tràn bộ nhớ TeX, luồng tọa độ được chia thành các nhánh liên tục (Segments), tự động tách đoạn khi đi qua tiệm cận đứng.

```latex
% \l_olympcalc_payload_curve_seq chứa danh sách các nhánh:
% Mỗi nhánh là một seq chứa chuỗi tọa độ liên tục:
\seq_new:N \l_branch_one_seq
\seq_put_right:Nn \l_branch_one_seq { { -5.000000 } { -0.200000 } }
\seq_put_right:Nn \l_branch_one_seq { { -4.900000 } { -0.204081 } }
...
\seq_new:N \l_branch_two_seq
\seq_put_right:Nn \l_branch_two_seq { { 1.050000 } { 20.000000 } }
...
```

---

### 2.3. Cấu trúc Payload: Phân hoạch Nghiệm Tham số (`ParametricSpectrumPayload`)
Payload giải bài toán $f(x) = m$ mô tả cấu trúc phân vùng nghiệm trên trục thực $m \in (-\infty, +\infty)$:

```latex
% Chuỗi các phân hoạch phổ giá trị của m:
\seq_new:N \l_olympcalc_payload_spectrum_seq

% Bản ghi 1: Khoảng mở
{
  type          = { interval },
  range_min     = { -infinity },
  range_max     = { -2.0 },
  num_solutions = 1,
  details       = { { branch = 1, type = single } }
}
% Bản ghi 2: Mốc cực trị ranh giới
{
  type          = { point },
  value         = { -2.0 },
  num_solutions = 2,
  details       = { { branch = 1, type = single }, { branch = 2, type = tangent_double } }
}
% Bản ghi 3: Khoảng giữa hai cực trị
{
  type          = { interval },
  range_min     = { -2.0 },
  range_max     = { 2.0 },
  num_solutions = 3,
  details       = { { branch = 1, type = single }, { branch = 2, type = single }, { branch = 3, type = single } }
}
```

---

## 3. INTEGRATION API CONTRACTS (GIAO THỨC TÍCH HỢP GÓI NGOÀI)

Tầng API công khai đóng vai trò một cầu nối bảo vệ (Firewall). Lập trình viên bên thứ ba khi phát triển wrapper cho `tkz-tab`, `tikz`, hoặc web renderer chỉ cần giao tiếp thông qua giao diện `l3keys` này.

### 3.1. Đặc tả Hợp đồng API (API Specification Contracts)

| Tên Lệnh API | Đầu vào (Keys) | Đầu ra (Variables) | Mô tả Chức năng |
| :--- | :--- | :--- | :--- |
| `\olympcalc_function_new:n` | `name`, `expr`, `var`, `domain` | Không | Khởi tạo đối tượng hàm số và ghi vào registry |
| `\olympcalc_get_curve_path:nN` | `func`, `samples`, `adaptive` | `\l_target_seq` | Trả về Payload các nhánh tọa độ rời rạc |
| `\olympcalc_get_variation_table:nN` | `func`, `domain_crop` | `\l_target_prop` | Trả về Payload phân tích bảng biến thiên |
| `\olympcalc_get_asymptotes:nN` | `func` | `\l_target_prop` | Trả về tập hợp các đường tiệm cận |
| `\olympcalc_get_parametric_analysis:nN` | `func` | `\l_target_seq` | Trả về toàn bộ bảng phân hoạch biện luận $f(x) = m$ |
| `\olympcalc_query_solutions_at:nnN` | `func`, `m` | `\l_count_int` | Truy vấn số nghiệm thực tại một giá trị $m$ cụ thể |

---

### 3.2. Triển khai Mẫu: Kiến trúc Cầu nối `l3keys`

```latex
\ExplSyntaxOn

% Khai báo hợp đồng Key-Value truy vấn Bảng Biến Thiên
\keys_define:nn { olympcalc / get_variation_table }
  {
    func         .tl_set:N         = \l__olympcalc_req_func_tl,
    func         .value_required:n = true,
    domain_crop  .code:n           = { \__olympcalc_parse_crop:n {#1} },
    simplify     .bool_set:N       = \l__olympcalc_req_simplify_bool,
    simplify     .initial:n        = true
  }

% Hàm hợp đồng công khai
\cs_new_protected:Npn \olympcalc_get_variation_table:nN #1#2
  {
    % 1. Parse các tham số yêu cầu
    \keys_set:nn { olympcalc / get_variation_table } {#1}
    
    % 2. Kiểm tra tính hợp lệ của đối tượng trong Registry
    \__olympcalc_parser_assert_exists:V \l__olympcalc_req_func_tl
    
    % 3. Kích hoạt Solver & Exporter đóng gói payload
    \__olympcalc_exporter_build_vartab_payload:VNN
      \l__olympcalc_req_func_tl
      \l__olympcalc_req_simplify_bool
      #2
  }

\ExplSyntaxOff
```

---

### 3.3. Ví dụ Thực tế: Lập trình viên Thứ ba Xây dựng Wrapper cho `tkz-tab`

Dưới đây là mã nguồn minh họa cách một lập trình viên tạo gói `tkz-tab-auto` kết nối với backend `olympcalc`. Wrapper chỉ làm nhiệm vụ chuyển đổi dữ liệu Payload thành cú pháp vẽ của `tkz-tab`:

```latex
\RequirePackage{tkz-tab}
\RequirePackage{olympcalc}

\ExplSyntaxOn

\NewDocumentCommand{\DrawAutoVariationTable}{ m }
  {
    % Khởi tạo các biến cục bộ để nhận Payload
    \prop_set_eq:NN \l_tmp_vartab_prop \c_empty_prop
    
    % 1. Gọi Backend lấy Payload toán học thuần túy
    \olympcalc_get_variation_table:nN { func = #1 } \l_tmp_vartab_prop
    
    % 2. Tầng Frontend đọc Payload và sinh chuỗi lệnh tkz-tab tương ứng
    \__mytkztab_builder_generate_code:N \l_tmp_vartab_prop
  }

\cs_new_protected:Npn \__mytkztab_builder_generate_code:N #1
  {
    % Trích xuất danh sách hoành độ và tạo chuỗi x
    % Trích xuất dấu đạo hàm và chuyển: +1 -> "+", -1 -> "-"
    % Trích xuất giá trị cực trị và chuyển: local_maximum -> "+ / y", local_minimum -> "- / y"
    
    % Thực thi lệnh vẽ hoàn toàn độc lập với backend
    % \begin{tikzpicture}
    %   \tkzTabInit{ $x$ / 1, $f'(x)$ / 1, $f(x)$ / 2 }{\l_gen_x_tokens}
    %   \tkzTabLine{\l_gen_fprime_tokens}
    %   \tkzTabVar{\l_gen_fval_tokens}
    % \end{tikzpicture}
  }

\ExplSyntaxOff
```

> **Minh chứng Độc lập:** Nếu ngày mai dự án thay thế `tkz-tab` bằng một thư viện đồ họa mới hoặc xuất sang SVG/HTML, **100% mã nguồn của `Core.Parser`, `Core.Evaluator`, `Core.Solver`, và `Core.Exporter` giữ nguyên vẹn**, không cần sửa đổi dù chỉ một dòng lệnh.

---

## 4. COMPONENT-DRIVEN DEVELOPMENT ROADMAP (LỘ TRÌNH PHÁT TRIỂN TÍCH HỢP)

Dự án được phân kỳ nghiêm ngặt theo mô hình Hướng Thành phần (Component-Driven). Mỗi module được lập trình và kiểm thử đơn vị (Unit Test độc lập bằng công cụ `l3build`) trước khi module tiếp theo phụ thuộc vào nó được xây dựng.

```
                              LỘ TRÌNH 3 GIAI ĐOẠN ĐỘC LẬP
   
   ┌────────────────────────────────────────────────────────────────────────┐
   │ GIAI ĐOẠN 1: NỀN TẢNG TOÁN HỌC & GIẢI THÍCH CÚ PHÁP (PURE MATH/PARSER) │
   │  • Core.Parser: AST, Lexing, Registry, Cache Management                │
   │  • Core.Evaluator: Sai phân trung tâm FDM, Đánh giá số thực            │
   │  • Đích đến: Kiểm thử độ chính xác vi phân số trị so với giải tích     │
   └───────────────────────────────────┬────────────────────────────────────┘
                                       │
                                       ▼
   ┌────────────────────────────────────────────────────────────────────────┐
   │ GIAI ĐOẠN 2: BỘ GIẢI SỐ TRỊ & ĐÓNG GÓI DỮ LIỆU (SOLVER & EXPORTERS)   │
   │  • Core.Solver: Nghiệm Newton-Raphson, Tiệm cận, Phân hoạch m         │
   │  • Core.Exporter: Chuẩn hóa Payload Bảng biến thiên & Quỹ đạo cong     │
   │  • Đích đến: Xuất Payload dữ liệu bất biến không phụ thuộc giao diện   │
   └───────────────────────────────────┬────────────────────────────────────┘
                                       │
                                       ▼
   ┌────────────────────────────────────────────────────────────────────────┐
   │ GIAI ĐOẠN 3: TẦNG HỢP ĐỒNG TÍCH HỢP API & DRIVER MẪU (INTEGRATION API) │
   │  • Public l3keys Engine Interface                                      │
   │  • Driver Wrapper mẫu cho TikZ & tkz-tab                               │
   │  • End-to-end Regression Testing Suite                                 │
   └────────────────────────────────────────────────────────────────────────┘
```

---

### Giai đoạn 1: Nền tảng Toán học & Xử lý Cú pháp (Pure Math & Parsing)
*Mục tiêu: Xây dựng hai module nền tảng hoàn toàn độc lập, đảm bảo độ chính xác tính toán của số thực dấu phẩy động.*

- [ ] **1.1. Hiện thực `Core.Parser`**
  - [ ] Thiết kế `\__olympcalc_parser_tokenize:n` tách các toán tử số học cơ bản.
  - [ ] Xây dựng bộ lưu trữ đối tượng `g__olympcalc_registry_prop` lưu định nghĩa hàm.
  - [ ] Thiết lập hệ thống cờ trạng thái bộ nhớ đệm `cache_status` (bitmask integer).
  - [ ] Xây dựng hàm giải phóng bộ nhớ và dọn dẹp cache `\__olympcalc_parser_invalidate:n`.
  - [ ] **Unit Test 1.1:** Kiểm thử khả năng parse 50 dạng hàm đại số, lượng giác, siêu việt; kiểm tra tính toàn vẹn của registry.
- [ ] **1.2. Hiện thực `Core.Evaluator`**
  - [ ] Xây dựng bộ lượng giá điểm rời rạc `\__olympcalc_eval_point:nnN`.
  - [ ] Cài đặt thuật toán Sai phân trung tâm bậc 4 (4-point Central FDM) tính $f'(x)$.
  - [ ] Cài đặt sai phân cấp 2 tính $f''(x)$ phục vụ xét điểm uốn và tính lồi/lõm.
  - [ ] Thuật toán tạo chuỗi lấy mẫu tọa độ thô `\__olympcalc_eval_stream:nnnN`.
  - [ ] **Unit Test 1.2:** Đo đạc sai số số trị: Kiểm tra đạo hàm số trị của $f(x) = x^3 - 3x$, $f(x) = \sin(x)$ so với đạo hàm giải tích; yêu cầu sai số tuyệt đối $\Delta \le 10^{-6}$.

---

### Giai đoạn 2: Lõi Giải tích Số & Bộ Đóng gói Dữ liệu (Solvers & Data Exporters)
*Mục tiêu: Hoàn thiện các thuật toán giải tích nâng cao và đóng gói thành Payload chuẩn hóa.*

- [ ] **2.1. Hiện thực `Core.Solver`**
  - [ ] Xây dựng thuật toán quét khoanh vùng (Bracket Search) dò đổi dấu.
  - [ ] Cài đặt bộ giải nghiệm lai (Bisection thu hẹp khoảng $\to$ Newton-Raphson tốc độ bậc 2).
  - [ ] Xây dựng thuật toán giải giao điểm $f(x) - g(x) = 0$.
  - [ ] Module nhận diện tiệm cận đứng qua nghiệm mẫu số hoặc khảo sát cực $1/f(x) \to 0$.
  - [ ] Module tiệm cận ngang và tiệm cận xiên ($a = \lim \frac{f}{x}$, $b = \lim (f - ax)$).
  - [ ] Thuật toán Phân hoạch Phổ giá trị (Range Spectrum Partitioning) phục vụ biện luận nghiệm $f(x) = m$.
  - [ ] **Unit Test 2.1:** Thử nghiệm tìm nghiệm đa thức bậc 3 có 3 nghiệm phân biệt; kiểm thử phát hiện đúng tiệm cận xiên của $f(x) = \frac{x^2+1}{x-1}$.
- [ ] **2.2. Hiện thực `Core.Exporter`**
  - [ ] Thuật toán sắp xếp thứ tự tô-pô các điểm đặc biệt (nghiệm, cực trị, poles) tăng dần trên $\mathbb{R}$.
  - [ ] Module lấy mẫu xác định dấu đạo hàm trên từng khoảng mở $(x_k, x_{k+1})$.
  - [ ] Đóng gói `VariationTablePayload` thành `prop` bất biến.
  - [ ] Đóng gói `CurvePathPayload` phân nhánh liên tục tự ngắt tại điểm gián đoạn.
  - [ ] Đóng gói `ParametricSpectrumPayload` lưu danh sách khoảng nghiệm $m$.
  - [ ] **Unit Test 2.2:** Kiểm tra tính toàn vẹn cấu trúc dữ liệu của các Payload (Payload Schema Verification); đảm bảo không có trường dữ liệu rỗng.

---

### Giai đoạn 3: Tầng Hợp đồng Tích hợp & Kiểm thử Toàn diện (API Integration Layer)
*Mục tiêu: Mở cổng giao tiếp `l3keys` ra bên ngoài, viết các adapter mẫu và bộ kiểm thử hồi quy.*

- [ ] **3.1. Hiện thực Giao diện Công khai (`olympcalc-api.sty`)**
  - [ ] Định nghĩa toàn bộ cây khoá `l3keys` cho các phương thức truy vấn công khai.
  - [ ] Viết lớp bảo vệ (Assertion & Guard rails): Báo lỗi cú pháp rõ ràng khi người dùng gọi hàm chưa khai báo hoặc miền xác định suy biến.
  - [ ] Viết tài liệu đặc tả API chuẩn dành cho lập trình viên mở rộng (Developer Reference Guide).
- [ ] **3.2. Xây dựng Drivers Mẫu Tham chiếu (Reference Wrappers)**
  - [ ] Xây dựng gói wrapper mẫu `olympcalc-tikz-driver`: Đọc `CurvePathPayload` và xuất lệnh `\draw plot coordinates`.
  - [ ] Xây dựng gói wrapper mẫu `olympcalc-tkztab-driver`: Đọc `VariationTablePayload` và dựng bảng `\begin{tikzpicture}\tkzTabInit...`.
- [ ] **3.3. Bộ Kiểm thử Hồi quy Toàn diện (End-to-End Regression Test Suite)**
  - [ ] Bộ 20 bài toán khảo sát hàm số tiêu chuẩn trong đề thi THPT Quốc gia / Olympic Toán.
  - [ ] Kiểm thử tải (Stress test): Tạo và xử lý đồng thời 50 đối tượng hàm số trên cùng một tài liệu TeX; kiểm tra thời gian biên dịch ($< 1.0\text{s}$) và mức tiêu thụ bộ nhớ `pool size`.
  - [ ] Đóng gói sản phẩm thành gói độc lập theo cấu trúc chuẩn TDS (TeX Directory Structure).
