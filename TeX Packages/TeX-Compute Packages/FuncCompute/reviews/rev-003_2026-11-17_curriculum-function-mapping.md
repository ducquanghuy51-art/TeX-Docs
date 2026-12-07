# Báo cáo 003 — Kiểm toán Chương trình GDPT 2018 & Ánh xạ Kiến trúc Backend Hàm số (`rev-003`)

- **Mã tài liệu:** `rev-003`
- **Tên tệp lưu trữ:** `reviews/rev-003_2026-11-17_curriculum-function-mapping.md`
- **Nguồn dữ liệu gốc:** `ChuongTrinhToanTHPT.md` — *Chương trình Giáo dục Phổ thông Môn Toán (Ban hành kèm theo Thông tư số 32/2018/TT-BGDĐT ngày 26/12/2018 của Bộ trưởng Bộ GD&ĐT)*.
- **Ngày thực hiện:** 2026-11-17
- **Vai trò Thực thi:** Principal Mathematics Curriculum Analyst, Requirements Engineer & TeX Systems Architect

---

## 1. Curriculum Extraction & Problem Typology (Trích xuất Chuẩn kiến thức & Dạng toán)

### 1.1. Trích dẫn Nguyên văn Chuẩn kiến thức từ Văn bản Chương trình
Dựa trên việc phân tích ngữ nghĩa toàn văn tài liệu `ChuongTrinhToanTHPT.md`, mạch kiến thức **"Hàm số và Đồ thị"** cùng **"Một số yếu tố giải tích"** được quy định qua các mục tiêu và bảng phân bổ như sau:

1. **Mục tiêu cấp Trung học cơ sở (Mục III.3.b - Số và Đại số):**
   - *"Biến đổi biểu thức đại số, phương trình, hệ phương trình, bất phương trình; sử dụng ngôn ngữ hàm số để mô tả (mô hình hoá) một số quá trình và hiện tượng trong thực tiễn."*
2. **Mục tiêu cấp Trung học phổ thông (Mục III.4.b - Đại số và Một số yếu tố giải tích):**
   - *"Biến đổi biểu thức đại số và siêu việt (lượng giác, mũ, lôgarit), phương trình, hệ phương trình, bất phương trình; nhận biết các hàm số sơ cấp cơ bản (luỹ thừa, lượng giác, mũ, lôgarit); khảo sát hàm số và vẽ đồ thị hàm số bằng công cụ đạo hàm; sử dụng ngôn ngữ hàm số, đồ thị hàm số để mô tả và phân tích một số quá trình và hiện tượng trong thế giới thực; sử dụng tích phân để tính toán diện tích hình phẳng và thể tích vật thể trong không gian."*
3. **Năng lực Sử dụng Công cụ & Phương tiện học toán Cấp THPT (Mục IV.2):**
   - *"Nhận biết được tác dụng, quy cách sử dụng, cách thức bảo quản các công cụ, phương tiện học toán (bảng tổng kết về các dạng hàm số, mô hình góc và cung lượng giác, mô hình các hình khối, bộ dụng cụ tạo mặt tròn xoay,...)."*
4. **Chuyên đề Học tập Định hướng Nghề nghiệp (Mục V.1.B):**
   - *"Kiến thức về đạo hàm để giải quyết một số bài toán tối ưu về khoảng cách, thời gian, kinh tế;…"*
5. **Ma trận Phân bố Mạch nội dung theo Lớp (Mục V.2):**
   - **Hàm số và đồ thị:** Phân bổ liên tục ở **Lớp 8, Lớp 9, Lớp 10, Lớp 11, Lớp 12**.
   - **Lượng giác:** Phân bổ ở **Lớp 9, Lớp 10, Lớp 11**.
   - **Luỹ thừa, mũ và lôgarit:** Phân bổ ở **Lớp 6, Lớp 7** (luỹ thừa tự nhiên/hữu tỉ) và **Lớp 11** (hàm số/biểu thức mũ và lôgarit).
   - **Giới hạn. Hàm số liên tục:** Phân bổ ở **Lớp 11** (gồm 3 chủ đề: *Giới hạn của dãy số*, *Giới hạn của hàm số*, *Hàm số liên tục*).
   - **Đạo hàm:** Phân bổ ở **Lớp 11** và **Lớp 12**.
   - **Nguyên hàm, tích phân:** Phân bổ ở **Lớp 12**.
   - **Ba đường conic & Phương pháp toạ độ trong mặt phẳng:** Phân bổ ở **Lớp 10**.
6. **Chi tiết Yêu cầu Cần đạt Lớp 8 (Mục V.3 - Lớp 8, phần dữ liệu chi tiết có trong tệp):**
   - **Phân thức đại số:** *"Nhận biết được các khái niệm cơ bản về phân thức đại số: định nghĩa; điều kiện xác định; giá trị của phân thức đại số; hai phân thức bằng nhau."*
   - **Hàm số và đồ thị:** *"Nhận biết được những mô hình thực tế dẫn đến khái niệm hàm số. Tính được giá trị của hàm số khi hàm số đó xác định bởi công thức. Xác định được toạ độ của một điểm trên mặt phẳng toạ độ; xác định được một điểm trên mặt phẳng toạ độ khi biết toạ độ của nó. Nhận biết được đồ thị hàm số."*
   - **Hàm số bậc nhất $y = ax + b \ (a \neq 0)$:** *"Thiết lập được bảng giá trị của hàm số bậc nhất $y = ax + b \ (a \neq 0)$. Vẽ được đồ thị của hàm số bậc nhất $y = ax + b \ (a \neq 0)$. Nhận biết được khái niệm hệ số góc của đường thẳng $y = ax + b \ (a \neq 0)$. Sử dụng được hệ số góc của đường thẳng để nhận biết và giải thích được sự cắt nhau hoặc song song của hai đường thẳng cho trước. Vận dụng được hàm số bậc nhất và đồ thị vào giải quyết một số bài toán thực tiễn (ví dụ: bài toán về chuyển động đều trong Vật lí,...)."*

### 1.2. Suy diễn Hệ thống Dạng toán (Problem Typologies) Cần Đáp ứng
Từ các chuẩn kiến thức bắt buộc trong văn bản trên, Backend Toán học phải giải quyết 6 nhóm dạng toán cốt lõi sau:

- **Dạng 1: Định giá Hàm số, Tìm Điều kiện Xác định & Lập Bảng Giá trị (Lớp 8–12):**
  - Tính giá trị $f(x_0)$ từ công thức giải tích; xuất bảng giá trị $(x_i, y_i)$ cho hàm bậc nhất $y = ax + b$ và các hàm sơ cấp.
  - Tìm điều kiện xác định của phân thức đại số $P(x)/Q(x)$ (giải $Q(x) \neq 0$), căn bậc hai số học $\sqrt{u(x)}$ ($u(x) \ge 0$ — kế thừa từ Số thực Lớp 7), và hàm lôgarit/lượng giác (Lớp 11).
- **Dạng 2: Tương giao Đường thẳng & Nhận diện Quan hệ Hình học qua Hệ số góc (Lớp 8–10):**
  - Xét vị trí tương đối giữa hai đường thẳng $d_1: y = a_1x + b_1$ và $d_2: y = a_2x + b_2$ (cắt nhau khi $a_1 \neq a_2$, song song khi $a_1 = a_2, b_1 \neq b_2$) và tìm toạ độ giao điểm.
- **Dạng 3: Nhận diện & Biểu diễn Các Hàm số Sơ cấp Cơ bản (Lớp 10–11):**
  - Xử lý trọn vẹn 4 họ hàm số sơ cấp cơ bản được nêu đích danh trong Mục III.4.b: **Hàm luỹ thừa, Hàm lượng giác, Hàm số mũ, Hàm số lôgarit**, cùng các đa thức và phân thức đại số.
- **Dạng 4: Giới hạn & Xét Tính Liên tục của Hàm số (Lớp 11):**
  - Tính giới hạn hàm số tại một điểm và tại vô cực ($\lim_{x \to x_0^\pm} f(x)$, $\lim_{x \to \pm\infty} f(x)$) để phục vụ xét tính liên tục của hàm số và tìm tiệm cận.
- **Dạng 5: Khảo sát & Vẽ Đồ thị Hàm số bằng Công cụ Đạo hàm — Tối ưu hoá Thực tiễn (Lớp 11–12):**
  - Tính đạo hàm $f'(x)$, giải phương trình $f'(x) = 0$, xét dấu đạo hàm để khảo sát sự biến thiên và vẽ đồ thị.
  - Giải bài toán tối ưu hoá thực tiễn bằng công cụ đạo hàm: tìm giá trị lớn nhất/nhỏ nhất về **khoảng cách, thời gian, kinh tế** trên một miền xác định (theo yêu cầu của Chuyên đề học tập Mục V.1.B).
- **Dạng 6: Ứng dụng Tích phân Tính Diện tích Hình phẳng & Thể tích Vật thể (Lớp 12):**
  - Thiết lập và tính tích phân xác định để tìm diện tích hình phẳng giới hạn bởi các đồ thị hàm số và thể tích vật thể/khối tròn xoay trong không gian (Mục III.4.b & IV.2).

---

## 2. Visual & Representational Demands (Yêu cầu Trực quan & Biểu diễn)

Đối chiếu Mục IV.2 (*Năng lực mô hình hoá toán học*, *Năng lực giao tiếp toán học*, *Năng lực sử dụng công cụ*) và Mục III.4.b, tài liệu chương trình đòi hỏi rõ ràng 5 nhóm đầu ra trực quan (Visual Outputs) mà Backend phải cung cấp dữ liệu (Payload) để gói Frontend dựng hình:

1. **Bảng giá trị & Bảng biểu tổng kết hàm số (`Value Tables` & `Function Summary Tables`):**
   - *Căn cứ tài liệu:* Lớp 8 yêu cầu *"Thiết lập được bảng giá trị của hàm số bậc nhất $y = ax + b$"*; Mục IV.2 yêu cầu sử dụng *"bảng tổng kết về các dạng hàm số"* và *"sơ đồ, bảng biểu, đồ thị"*.
   - *Payload xuất ra từ Backend:* Mảng cặp có thứ tự `{(x_1, y_1), (x_2, y_2), ..., (x_n, y_n)}` ở cả dạng chính xác (phân số/căn thức) và dạng xấp xỉ thập phân, kèm siêu dữ liệu (tập xác định, tính chẵn lẻ, chu kỳ, chiều biến thiên) để điền vào bảng tổng kết hoặc bảng biến thiên.
2. **Mặt phẳng Toạ độ, Điểm đặc biệt & Đồ thị Hàm số bằng Công cụ Đạo hàm (`Coordinate Plane & Curve Plotting`):**
   - *Căn cứ tài liệu:* Lớp 8 yêu cầu *"Xác định được toạ độ của một điểm trên mặt phẳng toạ độ... Vẽ được đồ thị của hàm số bậc nhất"*; THPT yêu cầu *"khảo sát hàm số và vẽ đồ thị hàm số bằng công cụ đạo hàm"*.
   - *Payload xuất ra từ Backend:*
     - Luồng toạ độ lấy mẫu thích nghi (`coordinate_stream`) được chia tách theo từng nhánh liên tục (ngắt tại các điểm không xác định của phân thức đại số).
     - Danh sách các điểm đặc biệt (`critical_points_payload`): giao điểm với trục tung $(0, f(0))$, giao điểm với trục hoành $(x_i, 0)$, điểm cực trị $(x_c, f(x_c))$, điểm uốn, và giao điểm giữa hai đường thẳng/đồ thị.
3. **Cấu trúc Dữ liệu Khảo sát Sự biến thiên bằng Đạo hàm (`Derivative-Driven Investigation Payload`):**
   - *Căn cứ tài liệu:* Mục III.4.b quy định bắt buộc *"khảo sát hàm số và vẽ đồ thị hàm số bằng công cụ đạo hàm"*; Mục V.2 quy định mạch *Giới hạn. Hàm số liên tục* (Lớp 11) và *Đạo hàm* (Lớp 11, 12).
   - *Payload xuất ra từ Backend:* Cấu trúc dữ liệu phân hoạch miền xác định gồm:
     - `domain_partitions`: Các mốc $x$ sắp thứ tự tăng dần gồm biên miền xác định, điểm không xác định (nghiệm mẫu số của phân thức), và nghiệm của $f'(x) = 0$.
     - `derivative_signs`: Mảng dấu `{+, -, 0, ||}` của $f'(x)$ trên từng khoảng con.
     - `function_values_and_limits`: Giá trị $f(x)$ tại các điểm tới hạn và giới hạn một phía/vô cực ($\pm\infty, y_0$) tại các điểm gián đoạn hoặc biên vô cực để gói giao diện (như `tkz-tab`) dựng bảng xét dấu và bảng biến thiên.
4. **Miền Diện tích Hình phẳng & Mặt tròn xoay Không gian (`Planar Area & 3D Solid of Revolution Payloads`):**
   - *Căn cứ tài liệu:* Mục III.4.b yêu cầu *"sử dụng tích phân để tính toán diện tích hình phẳng và thể tích vật thể trong không gian"*; Mục IV.2 nêu rõ công cụ *"bộ dụng cụ tạo mặt tròn xoay"*.
   - *Payload xuất ra từ Backend:*
     - Với diện tích hình phẳng: Chuỗi toạ độ đường biên khép kín giữa hai đồ thị $y = f(x)$ và $y = g(x)$ trên đoạn $[a, b]$ (kèm các hoành độ giao điểm trung gian $f(x) = g(x)$ trong $(a,b)$) và giá trị tích phân $\int_a^b |f(x) - g(x)|\,dx$.
     - Với thể tích vật thể & mặt tròn xoay: Tọa độ đường sinh $(x, f(x))$, bán kính mặt cắt $R(x) = |f(x)|$ tại các lát cắt đặc trưng và giá trị thể tích $V = \pi \int_a^b [f(x)]^2\,dx$ (hoặc $\int_a^b S(x)\,dx$).
5. **Biểu diễn Ba đường Conic trong Mặt phẳng Toạ độ (Lớp 10):**
   - *Căn cứ tài liệu:* Bảng phân bố Mục V.2 quy định mạch *"Ba đường conic"* và *"Phương pháp toạ độ trong mặt phẳng"* ở Lớp 10.
   - *Payload xuất ra từ Backend:* Các tham số tiêu chuẩn (tiêu điểm $F_1, F_2$, tâm sai $e$, đường chuẩn, đỉnh, trục lớn/nhỏ, đường tiệm cận của Hypebol) và luồng toạ độ tham số hoá cho Elip, Hypebol, Parabol.

---

## 3. Algorithmic Translation (Chuyển hóa Yêu cầu Sư phạm thành Thuật toán)

Để đáp ứng trọn vẹn tính chính xác toán học của chương trình mà vẫn giữ kiến trúc **Strict Backend (chỉ xử lý dữ liệu qua `l3keys`)**, hệ thống cần sự kết hợp giữa **Đại số Hình thức (Symbolic Manipulation)** và **Phương pháp Số (Numerical Methods)**:

### 3.1. Phân định Ranh giới: Khi nào bắt buộc dùng Symbolic vs. Numerical?
- **Bắt buộc dùng Symbolic (Đại số Hệ số Chính xác):**
  1. *Hàm số bậc nhất $y = ax + b$ (Lớp 8):* Kiểm tra song song ($a_1 = a_2 \land b_1 \neq b_2$) hoặc cắt nhau ($a_1 \neq a_2$) và tính giao điểm $-\frac{b_1 - b_2}{a_1 - a_2}$ phải thực hiện trên số hữu tỷ/hệ số chính xác. Dùng dấu phẩy động thuần túy sẽ gặp sai số khi $a_1, a_2$ là phân số (ví dụ $1/3$).
  2. *Phân thức đại số $P(x)/Q(x)$ (Lớp 8) & Khảo sát hàm phân thức (Lớp 12):* Cần trích xuất mảng hệ số đa thức của tử số $P(x)$ và mẫu số $Q(x)$ để tìm chính xác nghiệm mẫu số (điểm không xác định/tiệm cận đứng), chia đa thức lấy phần nguyên (tiệm cận ngang/xiên), và tính đạo hàm tử số $P'(x)Q(x) - P(x)Q'(x)$ không bị trôi sai số.
  3. *Đạo hàm các hàm sơ cấp cơ bản (Lớp 11–12):* Cây biểu thức (AST) cần hỗ trợ tính đạo hàm hình thức (Symbolic Differentiation) cho đa thức, phân thức, luỹ thừa, lượng giác, mũ, lôgarit để xuất biểu thức $f'(x)$ chính xác phục vụ việc trình bày lời giải tự động.
- **Sử dụng Numerical (Phương pháp Số tốc độ cao trên `l3fp` hoặc Lua):**
  1. *Giải phương trình siêu việt & Tương giao tổng quát:* Khi tìm giao điểm hoặc cực trị của hàm kết hợp giữa đại số và siêu việt (lượng giác, mũ, lôgarit ở Lớp 11–12), sử dụng thuật toán **Brent's Method** (kết hợp Bisection và Secant) kết hợp **Newton-Raphson** trên các khoảng đổi dấu.
  2. *Tính tích phân diện tích & thể tích (Lớp 12):* Sử dụng thuật toán **Gauss-Kronrod** hoặc **Adaptive Simpson** trên từng đoạn giữa các giao điểm $f(x) = g(x)$.
  3. *Lấy mẫu đồ thị thích nghi (Adaptive Curve Sampling):* Đánh giá độ cong qua sai phân bậc hai để tự động tăng mật độ điểm tại vùng cực trị và ngắt nhánh đồ thị ngay trước điểm kỳ dị $Q(x) = 0$.

### 3.2. Thiết kế 5 Module Thuật toán Lõi trong Backend
1. **`Core.ObjectStore` (Quản lý Đối tượng Hàm số qua `l3keys`):**
   - Lưu trữ mỗi hàm số dưới dạng một `prop` (trong `expl3`) hoặc `table` (trong Lua) gồm: biểu thức gốc, AST đã phân tích, AST đạo hàm cấp 1 & cấp 2 (khởi tạo lười - lazy caching), loại hàm (`linear`, `polynomial`, `rational`, `trig`, `exp_log`), và miền xác định.
2. **`Core.DomainAndLimit` (Bộ giải Điều kiện Xác định, Giới hạn & Liên tục — Lớp 8, 11):**
   - Tự động quét cây AST để trích xuất các ràng buộc: mẫu số $\neq 0$ (Phân thức đại số Lớp 8), biểu thức dưới dấu căn bậc chẵn $\ge 0$ (Lớp 7), đối số hàm $\ln > 0$ (Lớp 11).
   - Tính giới hạn số học hai phía tại các điểm biên/điểm kỳ dị $x_0 \pm \epsilon$ ($\epsilon = 10^{-5}, 10^{-7}, 10^{-9}$) kết hợp kiểm tra bậc đa thức tại $\pm\infty$ để phân loại: điểm liên tục, điểm gián đoạn hữu hạn, hay tiệm cận đứng/ngang/xiên.
3. **`Core.DerivativeAndExtrema` (Bộ Khảo sát Đạo hàm & Tối ưu hoá — Lớp 11, 12):**
   - Tìm toàn bộ nghiệm $x_c$ của $f'(x) = 0$ và các điểm $f'(x)$ không xác định trên miền khảo sát $[a, b]$.
   - Lấy mẫu điểm giữa (midpoint) trên từng khoảng con $(x_k, x_{k+1})$ để xác định dấu của $f'(x)$, từ đó suy ra tính đồng biến/nghịch biến và phân loại cực đại/cực tiểu.
   - Cho bài toán tối ưu hoá thực tiễn (khoảng cách, thời gian, kinh tế — Mục V.1.B): tự động so sánh $\{f(a), f(b)\} \cup \{f(x_c)\}$ để xuất giá trị $\max/\min$ toàn cục cùng hoành độ đạt cực trị.
4. **`Core.IntersectionAndSlope` (Bộ giải Vị trí Tương đối & Tương giao — Lớp 8–12):**
   - Nhánh chuyên biệt cho 2 đối tượng đường thẳng $y = a_1x + b_1$ và $y = a_2x + b_2$: trả về trạng thái `parallel`, `coincident`, `intersecting` (và `perpendicular` khi $a_1 \cdot a_2 = -1$) kèm toạ độ giao điểm dựa trên hệ số góc.
   - Nhánh tổng quát cho 2 hàm bất kỳ $f, g$: giải phương trình hiệu $h(x) = f(x) - g(x) = 0$ trên lưới chia nhỏ kết hợp hội tụ Newton-Raphson.
5. **`Core.IntegralMeasure` (Bộ tính Diện tích Phẳng & Thể tích Vật thể — Lớp 12):**
   - Nhận hai hàm $f, g$ và cận $[a, b]$: tự động tìm các nghiệm $r_1, r_2, \dots, r_k \in (a, b)$ của $f(x) - g(x) = 0$, tách tích phân thành $\sum \left|\int_{r_i}^{r_{i+1}} (f(x) - g(x))\,dx\right|$, đồng thời xuất chuỗi đa giác khép kín của từng miền để Frontend tô màu.
   - Nhận hàm bán kính $f(x)$ (hoặc diện tích thiết diện $S(x)$) trên $[a, b]$: tính thể tích khối tròn xoay $V = \pi \int_a^b [f(x)]^2\,dx$ và xuất dữ liệu elip thiết diện cho biểu diễn mặt tròn xoay 3D.

---

## 4. Backend Capability Matrix (Ma trận Tính năng Backend)

Dưới đây là danh sách kiểm tra (Checklist) các tính năng bắt buộc phải cài đặt cho Backend LaTeX, truy vết trực tiếp từ từng điều khoản của Chương trình GDPT 2018:

- [ ] **Stateful Function Object Instantiation (`\olympcalc_func_new:n`):** [Căn cứ: Mạch *Hàm số và đồ thị* xuyên suốt Lớp 8–12 tại Mục V.2 và yêu cầu tính giá trị hàm số xác định bởi công thức tại Lớp 8] - Cho phép khởi tạo đối tượng hàm số qua `l3keys` (`name`, `expr`, `domain`), lưu trữ AST và tái sử dụng cho bảng giá trị, đạo hàm, tích phân mà không cần phân tích lại chuỗi.
- [ ] **Elementary Transcendental & Algebraic AST Parser:** [Căn cứ: Mục III.4.b yêu cầu *"biến đổi biểu thức đại số và siêu việt (lượng giác, mũ, lôgarit)... nhận biết các hàm số sơ cấp cơ bản (luỹ thừa, lượng giác, mũ, lôgarit)"*] - Hỗ trợ đầy đủ toán tử đại số, phân thức, căn thức, $x^\alpha$, $\sin, \cos, \tan, \cot$, $a^x, e^x, \ln, \log_a$ trong bộ phân tích cú pháp và bộ định giá.
- [ ] **Rational Domain & Singularity Detector:** [Căn cứ: Lớp 8 yêu cầu nhận biết *"điều kiện xác định; giá trị của phân thức đại số"*] - Tự động trích xuất mẫu số $Q(x)$ của hàm phân thức, tìm nghiệm của $Q(x) = 0$ để loại khỏi tập xác định và đánh dấu vị trí ngắt nét đồ thị / dấu gạch đôi `||` trong bảng biến thiên.
- [ ] **Automated Value Table Generator:** [Căn cứ: Lớp 8 yêu cầu *"Thiết lập được bảng giá trị của hàm số bậc nhất $y = ax + b \ (a \neq 0)$"* và Mục IV.2 yêu cầu sử dụng *"bảng biểu"*] - Nhận danh sách hoành độ `x_list` hoặc bước nhảy `step`, xuất mảng cặp `(x, f(x))` đã định dạng vào biến `seq`/`prop` cho Frontend dựng bảng.
- [ ] **Linear Slope & Relative Position Analyzer:** [Căn cứ: Lớp 8 yêu cầu *"Sử dụng được hệ số góc của đường thẳng để nhận biết và giải thích được sự cắt nhau hoặc song song của hai đường thẳng cho trước"*] - Cung cấp API so sánh hai đối tượng hàm bậc nhất, xuất mã trạng thái (`intersect`, `parallel`, `coincident`) và toạ độ giao điểm chính xác.
- [ ] **Limit & Continuity Evaluation Engine:** [Căn cứ: Mạch *Giới hạn. Hàm số liên tục* Lớp 11 tại Mục V.2 gồm *Giới hạn của dãy số*, *Giới hạn của hàm số*, *Hàm số liên tục*] - Tính giới hạn một phía $\lim_{x \to x_0^\pm} f(x)$ và giới hạn tại vô cực $\lim_{x \to \pm\infty} f(x)$, xuất cờ boolean kiểm tra tính liên tục tại $x_0$ và dữ liệu các đường tiệm cận.
- [ ] **Symbolic & Numerical Derivative Engine:** [Căn cứ: Mạch *Đạo hàm* Lớp 11–12 tại Mục V.2 và yêu cầu *"khảo sát hàm số và vẽ đồ thị hàm số bằng công cụ đạo hàm"* tại Mục III.4.b] - Tự động tính đạo hàm cấp 1 ($f'(x)$) và cấp 2 ($f''(x)$) từ đối tượng hàm số, lưu cache vào thuộc tính của đối tượng.
- [ ] **Variation & Sign Table Payload Exporter:** [Căn cứ: Mục III.4.b yêu cầu *"khảo sát hàm số và vẽ đồ thị hàm số bằng công cụ đạo hàm"* và Mục IV.2 yêu cầu *"bảng tổng kết về các dạng hàm số"*] - Giải nghiệm $f'(x) = 0$, sắp xếp các điểm tới hạn và điểm kỳ dị, xét dấu $f'(x)$ trên từng khoảng và đóng gói thành cấu trúc dữ liệu chuẩn (độc lập giao diện) để truyền vào các gói vẽ bảng biến thiên.
- [ ] **Practical Optimization Solver (Closed/Open Interval Extrema):** [Căn cứ: Mục V.1.B Chuyên đề học tập yêu cầu vận dụng *"kiến thức về đạo hàm để giải quyết một số bài toán tối ưu về khoảng cách, thời gian, kinh tế"*] - Tìm giá trị lớn nhất và nhỏ nhất toàn cục của đối tượng hàm mục tiêu $f(x)$ trên đoạn $[a, b]$ hoặc khoảng $(a, b)$, xuất cả giá trị tối ưu lẫn điểm đạt tối ưu.
- [ ] **Adaptive Curve Sampler with Discontinuity Splitting:** [Căn cứ: Mục III.4.b yêu cầu *"vẽ đồ thị hàm số bằng công cụ đạo hàm; sử dụng ngôn ngữ hàm số, đồ thị hàm số để mô tả và phân tích một số quá trình và hiện tượng trong thế giới thực"*] - Sinh luồng toạ độ `(x, y)` với mật độ lấy mẫu tự thích nghi theo độ cong và tự động chia thành nhiều mảng con tách biệt khi đi qua điểm gián đoạn.
- [ ] **Planar Area Integration & Region Boundary Exporter:** [Căn cứ: Mạch *Nguyên hàm, tích phân* Lớp 12 tại Mục V.2 và yêu cầu *"sử dụng tích phân để tính toán diện tích hình phẳng"* tại Mục III.4.b] - Tự động tìm hoành độ giao điểm giữa $f(x)$ và $g(x)$ trên $[a, b]$, tính $\int_a^b |f(x)-g(x)|\,dx$ và xuất chuỗi toạ độ bao quanh miền phẳng để Frontend tô miền tích phân.
- [ ] **Solid of Revolution Volume & Cross-Section Exporter:** [Căn cứ: Mục III.4.b yêu cầu *"sử dụng tích phân để tính toán... thể tích vật thể trong không gian"* và Mục IV.2 nêu công cụ *"bộ dụng cụ tạo mặt tròn xoay"*] - Tính thể tích $V = \pi \int_a^b [f(x)]^2\,dx$ (hoặc $\int_a^b S(x)\,dx$) và xuất dữ liệu toạ độ đường sinh + thiết diện tròn tại các vị trí cắt để dựng hình khối tròn xoay.
- [ ] **Conic Sections Parametric Backend:** [Căn cứ: Mạch *Ba đường conic* và *Phương pháp toạ độ trong mặt phẳng* Lớp 10 tại Mục V.2] - Cung cấp đối tượng biểu diễn Elip, Hypebol, Parabol qua `l3keys`, tự động tính tiêu điểm, tâm sai, phương trình đường chuẩn/tiệm cận và xuất luồng toạ độ vẽ đường conic.
