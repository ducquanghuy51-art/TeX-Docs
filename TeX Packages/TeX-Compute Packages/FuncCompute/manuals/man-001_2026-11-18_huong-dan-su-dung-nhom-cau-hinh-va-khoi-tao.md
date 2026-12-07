# Hướng Dẫn Sử Dụng Chi Tiết Nhóm Lệnh 1: Khởi Tạo & Cấu Hình (`man-001`)

- **Mã tài liệu:** `man-001`
- **Phạm vi:** Nhóm 1 (`1.1` $\to$ `1.6`) — Cấu hình Engine, Vòng đời Hàm số, Hàm biến đổi/hợp, Hàm nhiều công thức, Đường tham số/cực/ẩn
- **Tài liệu tham chiếu API:** [fastcalc-user-api.md](../api/fastcalc-user-api.md) | [fastcalc-developer-api.md](../api/fastcalc-developer-api.md)
- **Đối tượng:** Người mới bắt đầu và tác giả tài liệu STEM muốn thiết lập môi trường `fastCalc` sạch sẽ, an toàn và khai báo đúng chuẩn mọi đối tượng toán học trước khi khảo sát hoặc vẽ đồ thị.

---

## 1. Mục tiêu Bài học (Learning Objectives)

Sau khi hoàn thành tài liệu này, bạn sẽ nắm vững:

1. **Cấu hình Engine toàn cục với `\FastCalcSet`:** Kiểm soát độ chính xác số học (`precision`), ngưỡng hội tụ (`tolerance`), chế độ xử lý lỗi (`error_mode`), ngôn ngữ hiển thị (`\FastCalcSetLocale`) và chế độ im lặng (`\FastCalcQuiet`/`\FastCalcLoud`).
2. **Khởi tạo đối tượng hàm số sạch sẽ:** Tạo hàm sơ cấp (`\FastCalcNewFunction`), cập nhật tham số động (`\FastCalcSetParams`), và dọn dẹp bộ nhớ (`\FastCalcDeleteFunction`, `\FastCalcClear`).
3. **Xây dựng hàm biến đổi, hàm trị tuyệt đối & hàm hợp:** Dùng `\FastCalcNewTransform` (cho $|f(x)|$, $f(|x|)$, tịnh tiến, đối xứng) và `\FastCalcNewComposite` (cho $f(g(x))$) mà không cần viết lại biểu thức thủ công.
4. **Khai báo hàm nâng cao:** Tạo hàm nhiều công thức theo miền (`\FastCalcNewPiecewise`, `\FastCalcAddBranch`), đường cong tham số, tọa độ cực, phương trình ẩn, spline nội suy và Conic.

---

## 2. Sơ đồ Tư duy (Mental Model)

Trong `fastCalc`, mọi bài toán đều bắt đầu bằng **Khởi tạo Tách biệt (Declarative Registration)**: bạn đăng ký một đối tượng toán học có tên định danh (`name=f`), sau đó tên này được tái sử dụng xuyên suốt cho tính toán (Nhóm 2–3), Bảng biến thiên (Nhóm 6) và vẽ đồ thị một chạm `\FastCalcPlot` (Nhóm 5).

```text
  [1. Cấu hình Toàn cục]       [2. Đăng ký Đối tượng]           [3. Tiêu thụ Tự động]
  ───────────────────────      ──────────────────────           ─────────────────────
  \FastCalcSet{...}      ───►  \FastCalcNewFunction{name=f}     \FastCalcGetVariationTable{func=f}{vt}
  \FastCalcSetLocale{vi}       \FastCalcNewTransform{...}  ───► \FastCalcTkzTab{vt}
  \FastCalcSetTheme{...}       \FastCalcNewComposite{...}       \FastCalcPlot{func=f, theme=...}
                               \FastCalcNewPiecewise{...}
```

> **Quy tắc viết biểu thức (`expr`) chuẩn:**
> - Dùng `*` cho phép nhân tường minh ở giữa tham số/biến khi cần (`2*x`, `a*x^2`), lũy thừa `^`, các hàm chuẩn `sin`, `cos`, `tan`, `exp`, `ln`, `sqrt`, `abs`.
> - Không dùng dấu phẩy thập phân `,` (luôn dùng dấu chấm `.`, ví dụ `1.5*x`).

---

## 3. Các Bài Thực Hành (Step-by-Step Recipes)

### Bài học 1: Cấu hình Engine Toàn cục & Vòng đời Hàm số

#### Bài thực hành 1.1: Thiết lập `\FastCalcSet`, tham số động & dọn dẹp sạch sẽ

- **Đề bài / Tình huống:** Khởi tạo môi trường `fastCalc` với độ chính xác 4 chữ số thập phân, định dạng tiếng Việt, khai báo hàm bậc ba chứa tham số $f(x) = x^3 - 3mx + 1$, thử thay đổi $m = 1$ rồi vẽ ngay bằng `\FastCalcPlot` với theme `modern_flat`.
- **Mã nguồn hoàn chỉnh (MWE):**

```latex
\documentclass[border=6pt]{standalone}
\usepackage[utf8]{inputenc}
\usepackage{fastcalc-tikz-driver}

\begin{document}
% 1. Cấu hình Engine toàn cục ngay đầu tài liệu
\FastCalcSet{
  precision=4,
  tolerance=1e-9,
  error_mode=warn
}
\FastCalcSetLocale{vi}
\FastCalcSetTheme{modern_flat}

% 2. Khởi tạo hàm chứa tham số m
\FastCalcNewFunction{
  name=f,
  expr={x^3 - 3*m*x + 1},
  params={m=1},
  domain={-2.5, 2.5}
}

% 3. Vẽ ngay ở trạng thái m = 1
\FastCalcPlot{
  func=f, range={-2.5, 2.5},
  theme=modern_flat, width=7.5cm, height=5.5cm,
  title={Đồ thị $f(x) = x^3 - 3mx + 1$ với $m = 1$}
}

% 4. Cập nhật tham số sang m = 2 mà không cần khai báo lại hàm
\FastCalcSetParams{f}{m=2}
\FastCalcGetOptimum{func=f, range={-2.5, 2.5}}{opt}
Giá trị lớn nhất khi $m=2$: \FastCalcGet{opt}{max_val}.

% 5. Dọn dẹp đối tượng khi kết thúc chuyên đề
\FastCalcClear{f}
\end{document}
```

- **Giải phẫu Mã nguồn:**
  - `\FastCalcSet{precision=4, tolerance=1e-9, error_mode=warn}`: Đặt độ làm tròn hiển thị, sai số nghiệm số và chế độ cảnh báo thay vì dừng biên dịch đột ngột.
  - `params={m=1}` & `\FastCalcSetParams{f}{m=2}`: Cho phép tái sử dụng một định nghĩa hàm duy nhất cho nhiều giá trị tham số khác nhau (rất hữu ích khi tạo hàng loạt đề thi).
  - `\FastCalcClear{f}`: Giải phóng bộ nhớ của các đối tượng không còn dùng tới trong các tài liệu dài hàng trăm trang.

---

### Bài học 2: Khởi tạo Hàm Biến đổi, Hàm Trị Tuyệt Đối & Hàm Hợp

#### Bài thực hành 2.1: Tạo $y = |f(x)|$, $y = f(|x|)$ và hàm hợp $h(x) = f(g(x))$

- **Đề bài / Tình huống:** Cho hàm gốc $f(x) = x^2 - 4$ và $g(x) = \sin(x)$. Hãy tạo nhanh hàm trị tuyệt đối $f_1(x) = |f(x)|$, hàm chẵn $f_2(x) = f(|x|)$ và hàm hợp $h(x) = f(g(x))$ bằng API khai báo, sau đó vẽ so sánh $f$ và $f_1$ trên cùng khung đồ thị.
- **Mã nguồn hoàn chỉnh (MWE):**

```latex
\documentclass[border=6pt]{standalone}
\usepackage[utf8]{inputenc}
\usepackage{fastcalc-tikz-driver}

\begin{document}
\FastCalcSetTheme{cornell_pastel}

% 1. Khai báo hai hàm cơ sở
\FastCalcNewFunction{name=f, expr={x^2 - 4}}
\FastCalcNewFunction{name=g, expr={sin(x)}}

% 2. Biến đổi trị tuyệt đối mà không cần viết lại công thức
\FastCalcNewTransform{name=f_abs, of=f, op=abs}
\FastCalcNewTransform{name=f_even, of=f, op=abs_arg}

% 3. Khởi tạo hàm hợp h(x) = f(g(x))
\FastCalcNewComposite{name=h, outer=f, inner=g}

% 4. Vẽ trực tiếp bằng lệnh một chạm
\FastCalcPlot{
  funcs={f, f_abs},
  range={-3, 3},
  theme=cornell_pastel,
  width=8cm, height=5.5cm,
  legend={north east},
  title={So sánh $f(x) = x^2 - 4$ và $|f(x)|$}
}
\end{document}
```

- **Giải phẫu Mã nguồn:**
  - `op=abs`: Tạo hàm $y = |f(x)|$ (giữ nguyên phần trên $Ox$, lật đối xứng phần dưới $Ox$ lên).
  - `op=abs_arg`: Tạo hàm $y = f(|x|)$ (bỏ phần bên trái $Oy$, lấy đối xứng phần bên phải qua $Oy$). Ngoài ra `FastCalcNewTransform` còn hỗ trợ `shift`, `scale`, `reflect_x`, `reflect_y`.
  - `\FastCalcNewComposite{name=h, outer=f, inner=g}`: Đóng gói $f(g(x))$ thành đối tượng chuẩn, sẵn sàng cho tính đạo hàm hàm hợp, tìm cực trị hoặc vẽ đồ thị.

---

### Bài học 3: Hàm Nhiều Công Thức, Đường Tham Số & Tọa Độ Cực

#### Bài thực hành 3.1: Khởi tạo hàm nhiều công thức (`piecewise`) & đường tham số

- **Đề bài / Tình huống:** Khai báo hàm số 3 nhánh xác định trên từng miền điều kiện, bổ sung thêm nhánh bằng `\FastCalcAddBranch`, và vẽ trực tiếp với đầu mút đóng/mở tự động.
- **Mã nguồn hoàn chỉnh (MWE):**

```latex
\documentclass[border=6pt]{standalone}
\usepackage[utf8]{inputenc}
\usepackage{fastcalc-tikz-driver}

\begin{document}
\FastCalcSetTheme{academic_serif}

\FastCalcNewPiecewise{
  name=pw,
  branches={
    {cond={x < 0}, expr={x^2 + 1}},
    {cond={0 <= x <= 2}, expr={2*x - 1}}
  }
}
\FastCalcAddBranch{func=pw, cond={x > 2}, expr={5 - x}}

\FastCalcPlot{
  func=pw,
  range={-2.5, 4.5},
  endpoints=true,
  theme=academic_serif,
  width=8.5cm, height=5.5cm,
  title={Đồ thị hàm nhiều công thức 3 nhánh}
}
\end{document}
```

- **Giải phẫu Mã nguồn:**
  - `branches={{cond={...}, expr={...}}, ...}`: Định nghĩa rõ ràng từng miền điều kiện (`<`, `<=`, `>`, `>=`, `==`, `otherwise`).
  - `\FastCalcAddBranch`: Cho phép mở rộng thêm nhánh mới sau khi đã khởi tạo.
  - `endpoints=true` trong `\FastCalcPlot`: Tự động phân biệt dấu `<` (vòng tròn rỗng) và `<=` / `>=` (chấm tròn đặc) tại các điểm nối $x=0$ và $x=2$.

---

## 4. Cẩm nang Xử lý Lỗi (Troubleshooting)

| Triệu chứng / Lỗi thường gặp | Nguyên nhân gốc rễ | Cách khắc phục chuẩn |
| :--- | :--- | :--- |
| **Lỗi phân tích biểu thức (`Invalid expression`)** | Viết nhân tắt `2x` ở chỗ mơ hồ, dùng dấu `,` thay cho `.` ở số thập phân, hoặc dùng tên biến khác `x` cho hàm 1 biến chuẩn. | Luôn viết tường minh `2*x`, dùng dấu chấm `0.5`, và giữ đúng tên biến `x` (trừ hàm tham số dùng `t` hoặc cực dùng `theta`). |
| **Gọi `\FastCalcNewFunction` trùng tên gây ghi đè ngoài ý muốn** | Khởi tạo cùng một `name=f` ở nhiều bài khác nhau trong cùng file tài liệu. | Đặt tên định danh riêng theo bài (`f_bai1`, `f_bai2`) hoặc gọi `\FastCalcDeleteFunction{f}` / `\FastCalcClear{f}` sau mỗi bài. |
| **Hàm `piecewise` bị thiếu nhánh ở phần còn lại của $\mathbb{R}$** | Các điều kiện không phủ kín miền cần vẽ, hoặc viết sai thứ tự toán tử (`0 =< x`). | Dùng đúng toán tử `<=`, `>=`, `<`, `>`, và thêm nhánh `{cond={otherwise}, expr={...}}` nếu cần phủ toàn miền. |
| **Thông báo cảnh báo làm rác log hoặc ngắt biên dịch** | Chế độ `error_mode` mặc định chưa khớp nhu cầu. | Dùng `\FastCalcSet{error_mode=warn}` (hoặc `\FastCalcQuiet` trong các đoạn lặp kiểm thử, sau đó bật lại `\FastCalcLoud`). |
