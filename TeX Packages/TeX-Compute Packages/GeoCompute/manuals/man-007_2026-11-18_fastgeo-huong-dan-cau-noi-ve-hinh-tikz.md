# Cẩm nang Thực hành `fastgeo` — Nhóm 7: Cầu nối Vẽ Hình TikZ (`fastgeo-draw.sty` v2.0)

**Tài liệu:** `MAN-007` · **Cập nhật:** `2026-11-19` · **Tham chiếu chuẩn:** [`design/design-001_2026-11-19_fastgeo-draw-theme-api.md`](../design/design-001_2026-11-19_fastgeo-draw-theme-api.md)  
**Tài liệu tiên quyết:** [`MAN-001` (Nhóm 1)](./man-001_2026-11-18_fastgeo-huong-dan-khong-gian-va-diem-co-so.md) $\to$ [`MAN-006` (Nhóm 6)](./man-006_2026-11-18_fastgeo-huong-dan-bien-doi-affine.md)  
**Đối tượng:** Giáo viên Toán THCS/THPT, Tác giả Đề thi, Người biên soạn Giáo trình & Slide Bài giảng LaTeX  
**Nhóm lệnh v2.0:** Môi trường `geofigure`, `\GeoViewport`, `\GeoGrid`, `\GeoDraw`, `\GeoDrawPoint`, `\GeoDrawSegment`, `\GeoDrawLine`, `\GeoDrawPolygon`, `\GeoDrawCircle`, `\GeoDrawConic`, `\GeoDrawSolid`, `\GeoMarkRightAngle`, `\GeoMarkAngle`, `\GeoMarkEqual`, `\GeoMarkParallel`, `\GeoMarkLength`, `\GeoDrawLabel`

> **Cập nhật Clean-Slate v2.0:** Từ `fastgeo-draw v2.0`, gói vẽ hợp nhất toàn bộ frontend về một chuẩn `kebab-case` duy nhất (25 lệnh trong 5 nhóm, thay thế các lệnh cũ như `fastgeopicture`/`\FastGeoDraw`/`style={...}`). Xem đặc tả đầy đủ tại [`design/design-001_2026-11-19_fastgeo-draw-theme-api.md`](../design/design-001_2026-11-19_fastgeo-draw-theme-api.md) và 3 ví dụ chạy thật tại `examples/v2_olympiad_exam.tex`, `examples/v2_hyperbola_textbook.tex`, `examples/v2_solid_3d_blueprint.tex`.

> **Triết lý Khai báo (Declarative Geometry):** Sau khi toàn bộ tọa độ, giao điểm, phép biến hình đã được tính toán chính xác bởi Nhóm 1–6, bạn **không cần quay lại cách viết TikZ thủ công rườm rà**. Cầu nối `fastgeo-tikz-driver` biến mọi đối tượng hình học thành nét vẽ, ký hiệu góc vuông, cung góc bằng nhau và nhãn chữ thông minh chỉ với **1–2 lệnh một chạm**, đồng bộ 100% Theme và tự động bảo vệ tài liệu không bao giờ sập lỗi khi gặp giao điểm suy biến.

---

## Phần 1: Tổng quan & Luồng Tư duy của Nhóm Lệnh

### 1.1. Vai trò hình học trong chương trình Toán
**Nhóm 7 (`fastgeo-tikz-driver`)** là bước hoàn thiện bản in cuối cùng, giải quyết 4 nỗi đau lớn nhất của giáo viên khi vẽ hình Toán học trong LaTeX:
- **Vẽ một chạm không cần nhớ cú pháp tọa độ TikZ:** Truyền thẳng tên `T, CirO, d, segAB, A, B` vào `\FastGeoDraw` — driver tự biết hình nào là đường tròn để vẽ vòng tròn, hình nào là đường vô hạn để cắt gọn theo khung nhìn, hình nào là tam giác để khép kín chu vi và tô nền.
- **Ký hiệu góc chuẩn mực SGK Việt Nam (`\FastGeoDrawAngle`):** Ký hiệu tức thì ô vuông góc vuông $90^\circ$ (`right`), cung góc kèm nhãn chữ (`label`), và cung gạch chéo đánh dấu các góc bằng nhau (`marks = 1|2|3`).
- **Đặt nhãn đỉnh thông minh tự né cạnh (`\FastGeoLabel`):** Khi đặt `auto = true`, nhãn tên các đỉnh $A, B, C, \dots$ tự động dịch chuyển theo vector phân giác ngoài ra khỏi lòng đa giác để không bị cạnh hình đè chữ.
- **An toàn tuyệt đối & Đa giao diện (`fastgeopicture` + Theme):** Cho phép đổi toàn bộ phong cách nét vẽ từ đề thi đen trắng (`theme = exam`) sang slide màu đậm (`theme = slide`) hoặc chuẩn SGK (`theme = textbook`) chỉ bằng một từ khóa, đồng thời cô lập biến để hai câu hình liền kề dùng lại trùng tên `A, B, C` mà không xung đột.

### 1.2. Sơ đồ liên kết Dữ liệu (Mental Model)

Nhóm 7 là **điểm hội tụ cuối cùng (Rendering Layer)** nhận toàn bộ các đối tượng đã tính từ Nhóm 1–6 để xuất ra trang PDF:

```mermaid
flowchart LR
    N16["NHÓM 1–6: Toàn bộ Đối tượng đã tính<br/>Point, Vector (N1)<br/>Line, Segment, Ray, Circle, Arc (N2)<br/>Triangle, Polygon (N3)<br/>Giao điểm (N4) · Kết quả đo (N5) · Ảnh biến hình (N6)"]
    SP["\FastGeoSpace<br/>(theme, projection, on-error)"]

    subgraph N7["NHÓM 7: Cầu nối Vẽ Hình TikZ (fastgeo-tikz-driver)"]
        ENV["Môi trường fastgeopicture<br/>(Cô lập phạm vi & Nạp Theme)"]
        DRW["\FastGeoDraw<br/>(Vẽ đa hình 1 chạm + Zero-NaN)"]
        ANG["\FastGeoDrawAngle<br/>(Cung góc, Góc vuông, Marks)"]
        LBL["\FastGeoLabel<br/>(Đặt nhãn tự né cạnh auto=true)"]
        ENV --- DRW
        ENV --- ANG
        ENV --- LBL
    end

    PDF["Hình vẽ TikZ hoàn chỉnh trên PDF<br/>(Chuẩn Đề thi / SGK / Slide)"]

    N16 -->|"Truyền trực tiếp id"| DRW
    N16 -->|"Truyền bộ 3 điểm {A, B, C}"| ANG
    N16 -->|"Truyền danh sách Point id"| LBL
    SP -.->|"áp đặt Theme & cấu hình"| ENV
    N7 --> PDF
```

### 1.3. Yêu cầu môi trường thực thi
- Khai báo đủ hai gói theo đúng thứ tự ở phần đầu tài liệu:
  ```latex
  \usepackage{fastgeo}
  \usepackage{fastgeo-tikz-driver}
  ```
- Đặt mọi lệnh vẽ (`\FastGeoDraw`, `\FastGeoDrawAngle`, `\FastGeoLabel`) bên trong môi trường bắt buộc:
  ```latex
  \begin{fastgeopicture}[<tùy chọn>]
    ...
  \end{fastgeopicture}
  ```

---

## Phần 2: Hướng dẫn Cắt lớp Từng Lệnh (Deep-Dive Command Guide)

---

### Thành phần 1: Môi trường `fastgeopicture` — Khung vẽ Cô lập Phạm vi & Nạp Theme

#### 1. Tình huống sử dụng
Giáo viên mở `\begin{fastgeopicture} ... \end{fastgeopicture}` cho **mỗi hình vẽ độc lập** trong tài liệu, giáo án hay đề thi có nhiều câu hỏi liên tiếp. Nó vừa đóng vai trò khung hình TikZ, vừa là "hộp cát an toàn" (sandbox) giúp các câu hỏi không dẫm chân lên tên điểm của nhau.

#### 2. Cú pháp & Bảng Tham số Khai báo
```latex
\begin{fastgeopicture}[ theme = default|textbook|exam|slide, <tùy chọn TikZ khác như scale=0.8> ]
  ...
\end{fastgeopicture}
```

| Tên Key | Kiểu dữ liệu | Mặc định | Bắt buộc? | Giải thích chi tiết cho giáo viên |
|---|---|---|---|---|
| `theme` | Từ khóa | từ `\FastGeoSpace` (hoặc `default`) | Không | Chọn giao diện màu sắc & độ dày nét riêng cho hình này: `default`, `textbook` (SGK), `exam` (đề thi đen trắng), `slide` (trình chiếu nét đậm). |
| `<tùy chọn TikZ>` | Tùy chọn TikZ | — | Không | Các tham số co giãn/căn chỉnh khung hình quen thuộc như `scale=0.8`, `baseline`, `x=1cm, y=1cm` được truyền thẳng vào khung vẽ. |

#### 3. Thuộc tính Đầu ra & Hành vi
- Không tạo `id` mới; mọi đối tượng và cấu hình `\FastGeoSpace` khởi tạo **bên trong** môi trường sẽ tự động được dọn sạch tại `\end{fastgeopicture}`, trả lại trạng thái ban đầu cho phần văn bản tiếp theo.

#### 4. Ví dụ Tối giản (MWE)
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
% Hình 1 dùng giao diện đề thi (exam) với điểm A, B
\begin{fastgeopicture}[theme = exam, scale = 0.8]
  \FastGeoPoint{ id = A, coords = {0, 0} }
  \FastGeoPoint{ id = B, coords = {3, 2} }
  \FastGeoSegment{ id = AB, from = A, to = B }
  \FastGeoDraw{A, B, AB}
  \FastGeoLabel{A, B}
\end{fastgeopicture}

\hspace{1cm}

% Hình 2 dùng lại y nguyên tên A, B nhưng với tọa độ & theme slide khác hẳn!
\begin{fastgeopicture}[theme = slide, scale = 0.8]
  \FastGeoPoint{ id = A, coords = {0, 2} }
  \FastGeoPoint{ id = B, coords = {3, 0} }
  \FastGeoCircle{ id = Cir, diameter = {A, B} }
  \FastGeoDraw{Cir, A, B}
  \FastGeoLabel{A, B}
\end{fastgeopicture}
\end{document}
```

#### 5. Mẹo Kỹ thuật (Pro-Tips)
- **Khi muốn giữ lại số liệu để in `\FastGeoPrint` bên dưới hình:** Nếu muốn viết câu đáp án ở ngoài ngay dưới hình vẽ, hãy đặt các lệnh khai báo và đo lường **ở phía trước** `\begin{fastgeopicture}`, còn bên trong môi trường chỉ đặt `\FastGeoDraw`, `\FastGeoDrawAngle` và `\FastGeoLabel`.

---

### Lệnh 2: `\FastGeoDraw` — Lệnh Vẽ Đa hình Một Chạm

#### 1. Tình huống sử dụng
Thay thế toàn bộ hàng loạt lệnh vẽ thủ công: chỉ cần gõ một danh sách các `id` vào `\FastGeoDraw{...}` là bạn vẽ xong điểm, đoạn thẳng, tia, đường thẳng vô hạn, đường tròn, cung tròn, tam giác và đa giác, kèm khả năng tô màu nền hay đổi kiểu nét ngay trong ngoặc vuông `[...]`.

#### 2. Cú pháp & Bảng Tham số Khai báo
```latex
\FastGeoDraw[ <tùy chọn driver keys hoặc TikZ keys> ]{ <id1>, <id2>, ... }
```

| Tên Key | Kiểu dữ liệu | Mặc định | Bắt buộc? | Giải thích chi tiết cho giáo viên |
|---|---|---|---|---|
| `size` | Kích thước | `2pt` | Không | Bán kính dấu chấm tròn khi vẽ đối tượng `Point`. |
| `extend` | Số thực | `0` | Không | Kéo dài thêm hai đầu mút khi vẽ `Segment` (ví dụ `extend = 0.5`). |
| `length` | Số thực | tự động | Không | Khống chế chiều dài đoạn hiển thị khi vẽ đường thẳng vô hạn `Line` hoặc tia `Ray`. |
| `fill` | Màu sắc TikZ | none | Không | Tô màu nền bên trong `Circle`, `Triangle`, `Polygon` (ví dụ `fill = blue!10`). |
| `<TikZ keys>` | Tùy chọn TikZ | từ Theme | Không | Mọi khóa định dạng nét chuẩn (`red`, `blue`, `dashed`, `dotted`, `thick`, `very thick`, `opacity=0.6`, `->`) được chuyển thẳng vào nét vẽ, ghi đè lên Theme hiện hành. |

#### 3. Thuộc tính Đầu ra & An toàn (`Zero-NaN`)
- Xuất trực tiếp hình học lên khung `fastgeopicture` (không sinh đối tượng mới).
- **Bảo vệ chống sập biên dịch (`Zero-NaN`):** Nếu trong danh sách `{A, B, I}` có một giao điểm `I` bị không xác định (vì hai đường thẳng song song hoặc không cắt đường tròn), `\FastGeoDraw` **tự động bỏ qua riêng điểm `I`**, phát 1 cảnh báo nhẹ và vẫn vẽ bình thường `A, B` ra PDF!

#### 4. Ví dụ Tối giản (MWE)
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
\begin{fastgeopicture}[scale=0.8]
  \FastGeoPoint{ id = O, coords = {0, 0} }
  \FastGeoPoint{ id = A, coords = {-2.5, 0} }
  \FastGeoPoint{ id = B, coords = {2.5, 0} }
  \FastGeoPoint{ id = C, coords = {0.8, 3.0} }
  \FastGeoTriangle{ id = T, vertices = {A, B, C} }
  \FastGeoCircle{ id = Cir, diameter = {A, B} }
  \FastGeoLine{ id = dAB, through = {A, B} }
  \FastGeoLine{ id = dTop, point = C, parallel = dAB }

  % Vẽ kết hợp các tùy chọn fill, dashed, length, size chỉ bằng \FastGeoDraw
  \FastGeoDraw[blue!10, fill=blue!5, thick]{T}
  \FastGeoDraw[teal, thick]{Cir}
  \FastGeoDraw[red, dashed, length=6]{dTop}
  \FastGeoDraw[size=2.5pt, black]{O, A, B, C}
  \FastGeoLabel[auto=true]{A, B, C}
  \FastGeoLabel[pos=below]{O}
\end{fastgeopicture}
\end{document}
```

#### 5. Mẹo Kỹ thuật (Pro-Tips)
- **Tách nhóm theo nét vẽ (Layering bằng thứ tự gọi `\FastGeoDraw`):** Hãy gọi `\FastGeoDraw` theo thứ tự từ nền lên trên để hình đẹp chuẩn xuất bản:
  1. Tô nền đa giác / đường tròn (`\FastGeoDraw[fill=blue!5]{T}`)
  2. Đường tròn & nét đứt phụ trợ (`\FastGeoDraw[dashed]{seg1, seg2}`)
  3. Đường nét đậm chính (`\FastGeoDraw[thick]{Tri}`)
  4. Chấm điểm sau cùng (`\FastGeoDraw{A, B, C}`) để chấm tròn không bị đè màu bởi nét tô!

---

### Lệnh 3: `\FastGeoDrawAngle` — Ký hiệu Cung góc, Góc vuông & Góc bằng nhau

#### 1. Tình huống sử dụng
Trong hầu hết đề thi Hình học THCS & THPT, giáo viên cần đánh dấu:
- **Góc vuông $90^\circ$** tại chân đường cao, tiếp điểm tiếp tuyến hay góc nội tiếp chắn nửa đường tròn (`right`).
- **Cặp góc bằng nhau** (góc so le trong, góc đồng vị, hai góc tạo bởi tia phân giác) bằng số vạch gạch chéo giống nhau (`marks = 1`, `2`, `3`).
- **Cung góc kèm tên biến góc** ($\alpha$, $\beta$, $60^\circ$) bên trong tam giác (`label = {$\alpha$}`).

#### 2. Cú pháp & Bảng Tham số Khai báo
```latex
\FastGeoDrawAngle[ <tùy chọn> ]{ <A>, <B>, <C> }
```

| Tên Key | Kiểu dữ liệu | Mặc định | Bắt buộc? | Giải thích chi tiết cho giáo viên |
|---|---|---|---|---|
| *(đối số chính)* | Bộ 3 điểm `{A, B, C}` | — | **Có** | Ba điểm tạo góc $\widehat{ABC}$ (**đỉnh góc là điểm nằm giữa `B`**). |
| `type` | Từ khóa | `arc` | Không | • `arc`: vẽ cung tròn nhỏ.<br>• `right`: vẽ ký hiệu ô vuông góc vuông $90^\circ$ *(có thể viết tắt chỉ bằng chữ `right` trong `[...]`)* |
| `radius` | Kích thước | `0.35cm` | Không | Bán kính cung góc (khi `arc`) hoặc độ dài cạnh ô góc vuông (khi `right`). |
| `marks` | Số nguyên (`0..3`) | `0` | Không | Số vạch gạch chéo lên cung góc (`1`, `2`, `3`) để đánh dấu các góc bằng nhau. |
| `label` | Chuỗi toán học | — | Không | Nhãn hiển thị bên trong hoặc sát cung góc (ví dụ `label = {$\alpha$}`). |

#### 3. Thuộc tính Đầu ra
Vẽ trực tiếp ký hiệu góc vào khung `fastgeopicture`; tự động bỏ qua nếu một trong ba điểm `A, B, C` chưa định nghĩa hoặc bị trùng nhau.

#### 4. Ví dụ Tối giản (MWE)
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
\begin{fastgeopicture}[scale=0.85]
  \FastGeoPoint{ id = A, coords = {0, 3.5} }
  \FastGeoPoint{ id = B, coords = {-3, 0} }
  \FastGeoPoint{ id = C, coords = {3, 0} }
  \FastGeoPoint{ id = H, coords = {0, 0} }
  \FastGeoTriangle{ id = T, vertices = {A, B, C} }
  \FastGeoSegment{ id = AH, from = A, to = H }

  \FastGeoDraw[thick]{T}
  \FastGeoDraw[dashed]{AH}
  \FastGeoDraw{A, B, C, H}

  % Góc vuông tại H, hai góc bằng nhau tại B và C đánh 1 gạch, góc đỉnh A có nhãn
  \FastGeoDrawAngle[right, radius=0.3cm]{A, H, C}
  \FastGeoDrawAngle[marks=1, red]{A, B, C}
  \FastGeoDrawAngle[marks=1, red]{A, C, B}
  \FastGeoDrawAngle[blue, label={$\alpha$}, radius=0.55cm]{B, A, H}

  \FastGeoLabel[auto=true]{A, B, C}
  \FastGeoLabel[pos=below]{H}
\end{fastgeopicture}
\end{document}
```

#### 5. Mẹo Kỹ thuật (Pro-Tips)
- **Tạo khoảng cách phân biệt hai góc kề nhau:** Khi đánh dấu hai góc kề tại cùng một đỉnh (như $\widehat{BAH}$ và $\widehat{CAH}$), hãy đặt `radius=0.45cm` cho góc bên trái và `radius=0.60cm` cho góc bên phải nếu muốn tránh hai cung trùng khít thành một cung liên tiếp!
- **Quy tắc chung cho góc:** Luôn đặt **điểm đỉnh góc ở giữa** `{cạnh_1, ĐỈNH, cạnh_2}` giống hệt với `\FastGeoMeasureAngle`.

---

### Lệnh 4: `\FastGeoLabel` — Đặt Nhãn Điểm Thông minh & Tự né Cạnh

#### 1. Tình huống sử dụng
Giáo viên cần `\FastGeoLabel` để gắn tên điểm ($A, B, C, H, O, M'$) lên hình vẽ nhanh chóng mà không phải lặp đi lặp lại hàng chục lệnh đặt node, đồng thời giữ cho chữ không đè lên nét vẽ.

#### 2. Cú pháp & Bảng Tham số Khai báo
```latex
\FastGeoLabel[ pos = <hướng>, auto = true|false, text = {<nội_dung>} ]{ <id1>, <id2>, ... }
```

| Tên Key | Kiểu dữ liệu | Mặc định | Bắt buộc? | Giải thích chi tiết cho giáo viên |
|---|---|---|---|---|
| `pos` | Hướng TikZ | `above right` | Không | Hướng đặt nhãn so với chấm điểm: `above`, `below`, `left`, `right`, `above left`, `above right`, `below left`, `below right`. |
| `auto` | Boolean | `false` | Không | Khi đặt `auto = true`, công cụ tự tính vector phân giác ngoài tại các đỉnh đa giác/tam giác để đẩy nhãn ra phía ngoài, tránh đè lên các cạnh. |
| `text` | Chuỗi LaTeX | `$<id>$` | Không | Chuỗi chữ hiển thị thực tế thay cho tên biến `id` (rất cần khi `id` không gõ được dấu phẩy hoặc chỉ số dưới phức tạp, ví dụ `id = Ap`, `text = {$A'$}`). |

#### 3. Thuộc tính Đầu ra
Hiển thị nhãn trực tiếp tại tọa độ từng điểm trong danh sách `{...}`; tự động bỏ qua nếu điểm đó mang trạng thái không xác định.

#### 4. Ví dụ Tối giản (MWE)
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
\begin{fastgeopicture}[scale=0.8]
  \FastGeoPoint{ id = A, coords = {1, 3.5} }
  \FastGeoPoint{ id = B, coords = {-2.5, 0} }
  \FastGeoPoint{ id = C, coords = {3, 0} }
  \FastGeoTriangle{ id = T, vertices = {A, B, C}, centers = {centroid = G} }

  % Lấy đối xứng điểm A qua G tạo điểm Ap (A')
  \FastGeoTransform{ id = Ap, of = A, type = reflect-point, center = G }
  \FastGeoSegment{ id = segAAp, from = A, to = Ap }

  \FastGeoDraw[thick]{T}
  \FastGeoDraw[dashed, red]{segAAp}
  \FastGeoDraw{A, B, C, G, Ap}

  % Đặt nhãn tự né cạnh cho tam giác, đặt hướng riêng cho G, và đổi text cho Ap
  \FastGeoLabel[auto=true]{A, B, C}
  \FastGeoLabel[pos=right]{G}
  \FastGeoLabel[pos=below, text={$A'$}]{Ap}
\end{fastgeopicture}
\end{document}
```

#### 5. Mẹo Kỹ thuật (Pro-Tips)
- **Đặt tên `id` chỉ dùng chữ & số (`Ap`, `M1`, `H_2`), dùng `text=` để hiển thị đẹp:** Tuyệt đối không đặt `id = A'` (dấu nháy đơn có thể gây xung đột đặt tên biến bên trong), mà hãy đặt `id = Ap` rồi hiển thị bằng `\FastGeoLabel[text={$A'$}]{Ap}`.
- **Chia nhóm gọi `\FastGeoLabel` theo vị trí:** Gom tất cả các đỉnh ngoài cùng vào `\FastGeoLabel[auto=true]{A, B, C}`, sau đó gọi riêng từng nhóm nhỏ cho các điểm phụ bên trong như `\FastGeoLabel[pos=below]{D, E}` và `\FastGeoLabel[pos=above right]{H, O}`.

---

## Phần 3: Bài toán Thực tế Hoàn chỉnh (End-to-End Geometry Recipes)

### Bài toán 1: Trình bày Hình vẽ Đề thi Lớp 9 — Đường phân giác, Góc vuông & Góc bằng nhau (`theme = exam`)
> **Đề bài:** Cho tam giác nhọn không cân $ABC$ với $A(0{,}5;\, 4)$, $B(-3;\, 0)$, $C(4{,}5;\, 0)$. Đường phân giác trong góc $A$ cắt cạnh $BC$ tại $D$. Từ $D$, hạ các đường vuông góc $DE \perp AB$ ($E \in AB$) và $DF \perp AC$ ($F \in AC$).
> Hãy trình bày hình vẽ **chuẩn mực đề thi đen trắng** thể hiện rõ: hai góc bằng nhau $\widehat{BAD} = \widehat{CAD}$ (`marks = 1`), hai góc vuông tại $E, F$ (`right`), các đoạn phụ trợ nét đứt (`dashed`), và nhãn đỉnh không đè nét (`auto = true`).

```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
% Kích hoạt chuẩn in ấn đề thi đen trắng (Nhóm 1)
\FastGeoSpace{ dim = 2, theme = exam, on-error = warn }

% BƯỚC 1: Khởi tạo đỉnh và dựng tam giác kèm đường phân giác trong tại đỉnh A (Nhóm 1 & Nhóm 3)
\FastGeoPoint{ id = A, coords = {0.5, 4.0} }
\FastGeoPoint{ id = B, coords = {-3.0, 0.0} }
\FastGeoPoint{ id = C, coords = {4.5, 0.0} }
\FastGeoTriangle{
  id       = TriABC,
  vertices = {A, B, C},
  lines    = { bisectorA = dAD }
}

% BƯỚC 2: Dựng đường thẳng các cạnh và tìm chân phân giác D, hình chiếu E, F (Nhóm 2 & Nhóm 4)
\FastGeoLine{ id = dBC, through = {B, C} }
\FastGeoLine{ id = dAB, through = {A, B} }
\FastGeoLine{ id = dAC, through = {A, C} }
\FastGeoIntersection{ id = D, of = {dAD, dBC} }

\FastGeoLine{ id = pDE, point = D, perp = dAB }
\FastGeoLine{ id = pDF, point = D, perp = dAC }
\FastGeoIntersection{ id = E, of = {dAB, pDE} }
\FastGeoIntersection{ id = F, of = {dAC, pDF} }

% Đo hai đoạn DE, DF kiểm chứng tính chất điểm trên tia phân giác (Nhóm 5)
\FastGeoMeasureDistance{ id = lenDE, from = D, to = E }
\FastGeoMeasureDistance{ id = lenDF, from = D, to = F }

\begin{fastgeopicture}[scale=0.8]
  % BƯỚC 3: Tạo các đoạn hữu hạn để tô nét đẹp trên bản vẽ (Nhóm 2)
  \FastGeoSegment{ id = segAD, from = A, to = D }
  \FastGeoSegment{ id = segDE, from = D, to = E }
  \FastGeoSegment{ id = segDF, from = D, to = F }

  % BƯỚC 4: Render theo thứ tự lớp bằng \FastGeoDraw, \FastGeoDrawAngle, \FastGeoLabel (Nhóm 7)
  \FastGeoDraw[fill=gray!5, thick]{TriABC}
  \FastGeoDraw{segAD}
  \FastGeoDraw[dashed]{segDE, segDF}
  \FastGeoDraw[size=1.8pt]{A, B, C, D, E, F}

  % Đánh dấu 2 góc bằng nhau ở đỉnh A (đặt bán kính hơi khác nhau để nhìn rõ 2 cung tách biệt)
  \FastGeoDrawAngle[marks=1, radius=0.45cm]{B, A, D}
  \FastGeoDrawAngle[marks=1, radius=0.60cm]{D, A, C}
  % Ký hiệu góc vuông tại E và F
  \FastGeoDrawAngle[right, radius=0.26cm]{D, E, B}
  \FastGeoDrawAngle[right, radius=0.26cm]{D, F, C}

  % Đặt nhãn thông minh cho tam giác & chọn hướng hợp lý cho D, E, F
  \FastGeoLabel[auto=true]{A, B, C}
  \FastGeoLabel[pos=below]{D}
  \FastGeoLabel[pos=above left]{E}
  \FastGeoLabel[pos=above right]{F}
\end{fastgeopicture}

\medskip
\noindent
Kiểm chứng đề thi: Khoảng cách $DE = \FastGeoPrint[format=dec, precision=4]{lenDE.value}$,
$DF = \FastGeoPrint[format=dec, precision=4]{lenDF.value}$ ($DE = DF$ chuẩn xác!).
\end{document}
```

---

### Bài toán 2: Đề thi Nhiều Câu Hỏi Tái Sử Dụng Tên Điểm (`fastgeopicture` Isolation) & Bảo vệ Chống Lỗi `Zero-NaN`
> **Đề bài (Tình huống thực tế khi soạn đề thi):** Một đề kiểm tra gồm **2 câu hình độc lập** nằm kề nhau:
> - **Câu 1 (Phong cách `textbook`):** Cho $\triangle ABC$ vuông tại $A$ với $A(0;\, 0), B(4;\, 0), C(0;\, 3)$ và đường cao $AH$. Vẽ đường tròn đường kính $BC$ và ký hiệu góc vuông tại $A, H$.
> - **Câu 2 (Phong cách `slide`):** Vẫn sử dụng các tên điểm **`A, B, C`** (tạo tam giác cân/tổng quát mới hoàn toàn không liên quan Câu 1), thực hiện phép quay tam giác quanh gốc tạo ảnh `T'` và thử tìm giao điểm của hai đường song song để minh họa cơ chế **bỏ qua an toàn không làm chết biên dịch** của `\FastGeoDraw`.

```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}

\noindent\textbf{Câu 1.} Cho tam giác $ABC$ vuông tại $A$, đường cao $AH$:

\begin{fastgeopicture}[theme = textbook, scale = 0.8]
  % Tên A, B, C, H chỉ sống trong khung Câu 1 này
  \FastGeoPoint{ id = A, coords = {0, 0} }
  \FastGeoPoint{ id = B, coords = {4, 0} }
  \FastGeoPoint{ id = C, coords = {0, 3} }
  \FastGeoTriangle{ id = Tri, vertices = {A, B, C} }
  \FastGeoCircle{ id = CirBC, diameter = {B, C} }

  \FastGeoLine{ id = dBC, through = {B, C} }
  \FastGeoLine{ id = pAH, point = A, perp = dBC }
  \FastGeoIntersection{ id = H, of = {dBC, pAH} }
  \FastGeoSegment{ id = segAH, from = A, to = H }

  \FastGeoDraw[teal!50, dashed]{CirBC}
  \FastGeoDraw[blue!10, fill=blue!5, thick]{Tri}
  \FastGeoDraw[red, dashed]{segAH}
  \FastGeoDraw{A, B, C, H}
  \FastGeoDrawAngle[right, radius=0.25cm]{B, A, C}
  \FastGeoDrawAngle[right, radius=0.25cm]{A, H, C}
  \FastGeoLabel[auto=true]{A, B, C}
  \FastGeoLabel[pos=above right]{H}
\end{fastgeopicture}

\bigskip
\noindent\textbf{Câu 2.} Tái sử dụng y nguyên tên \texttt{A, B, C} ở hình mới, biến đổi quay & thử nghiệm an toàn với giao điểm song song:

\begin{fastgeopicture}[theme = slide, scale = 0.7]
  \FastGeoSpace{ on-error = warn }
  % A, B, C mới hoàn toàn, không hề đụng độ với Câu 1!
  \FastGeoPoint{ id = O, coords = {0, 0} }
  \FastGeoPoint{ id = A, coords = {1, 1} }
  \FastGeoPoint{ id = B, coords = {4, 1} }
  \FastGeoPoint{ id = C, coords = {2.5, 3} }
  \FastGeoTriangle{ id = Tri, vertices = {A, B, C} }

  % Phép quay quanh O góc 90 độ cho cả tam giác Tri và riêng điểm A
  \FastGeoTransform{ id = TriRot, of = Tri, type = rotate, center = O, angle = 90 }
  \FastGeoTransform{ id = Ap,     of = A,   type = rotate, center = O, angle = 90 }

  % Cố tình dựng 2 đường song song d1 // d2 và lấy giao điểm I_none (không tồn tại)
  \FastGeoLine{ id = d1, through = {A, B} }
  \FastGeoLine{ id = d2, point = C, parallel = d1 }
  \FastGeoIntersection{ id = I_none, of = {d1, d2} }

  % Vẽ vẫn thành công tuyệt đối: I_none bị driver tự bỏ qua êm ái!
  \FastGeoDraw[blue!15, fill=blue!8, thick]{Tri}
  \FastGeoDraw[teal!15, fill=teal!8, thick]{TriRot}
  \FastGeoDraw[gray!60, length=6]{d1, d2}
  \FastGeoDraw{O, A, B, C, Ap, I_none}
  \FastGeoLabel[auto=true]{A, B, C}
  \FastGeoLabel[pos=below left]{O}
  \FastGeoLabel[pos=left, text={$A'$}]{Ap}
\end{fastgeopicture}

\end{document}
```

---

## Phần 4: Cẩm nang Gỡ rối & Bắt bệnh (Troubleshooting)

| STT | Lỗi / Triệu chứng thường gặp | Nguyên nhân gốc rễ | Cách khắc phục chuẩn xác |
|---|---|---|---|
| **1** | Khi vẽ nhãn đường tròn hoặc đa giác bằng `\FastGeoDraw`, dấu chấm điểm bị khuất dưới lớp màu nền hoặc nét tô. | Gọi `\FastGeoDraw{A, B, C}` **trước** `\FastGeoDraw[fill=blue!15]{T}`, khiến màu tô đè lên các chấm điểm. | Luôn vẽ theo thứ tự từ dưới lên trên: tô nền đa giác/đường tròn trước (`fill=...`), tiếp đến nét đoạn/đường, rồi vẽ các điểm (`A, B, C`) và nhãn (`\FastGeoLabel`) **ở dòng cuối cùng**. |
| **2** | Lệnh `\FastGeoDraw` không vẽ được hoặc báo sai thứ tự gói lệnh ở phần khai báo đầu file. | Chỉ gọi `\usepackage{fastgeo}` mà quên nạp `\usepackage{fastgeo-tikz-driver}` (lõi tính toán và driver vẽ hình nằm ở hai gói tách biệt). | Luôn khai báo đủ cả hai gói: `\usepackage{fastgeo}` và `\usepackage{fastgeo-tikz-driver}`. |
| **3** | Đường thẳng `\FastGeoLine` vẽ quá dài tràn ra khỏi lề trang PDF hoặc quá ngắn không cắt qua hình. | Chiều dài tự động khi vẽ đường vô hạn không vừa ý cho một hình đặc biệt hẹp hoặc rộng. | Dùng khóa `length = <số>` ngay trong tùy chọn của lệnh vẽ: `\FastGeoDraw[length=7, dashed]{d1}`. |
| **4** | Ký hiệu góc vuông `\FastGeoDrawAngle[right]{A, B, C}` hiển thị lệch vị trí hoặc vẽ cung lớn ngược vòng. | Đặt nhầm vị trí đỉnh góc (truyền `{B, A, C}` thay vì `{A, B, C}`), khiến hệ thống tưởng đỉnh nằm ở `A`. | Nhớ quy tắc bất di bất dịch: trong `{A, B, C}`, **điểm ở giữa (`B`) luôn là đỉnh của góc**. |
| **5** | Đặt tên điểm là `A'` rồi truyền vào `\FastGeoDraw{A'}` hoặc `\FastGeoLabel{A'}` gây lỗi ký tự hoặc không tìm thấy điểm. | Dấu nháy đơn `'` không nên dùng trực tiếp trong tên biến `id=`. | Đặt tên biến thuần chữ/số như `id = Ap`, sau đó dùng khóa `text=` của `\FastGeoLabel` để in dấu phẩy đẹp trên hình: `\FastGeoLabel[text={$A'$}]{Ap}`. |

---

## Phần 5: Bảng Tra Cứu Nhanh Cuối Bài (Quick Cheat Sheet)

| Tác vụ trình bày & vẽ hình TikZ | Đoạn mã Copy-Paste chuẩn | Tùy chọn thường dùng nhất |
|---|---|---|
| Mở khung hình cô lập biến & áp Theme | `\begin{fastgeopicture}[theme=exam, scale=0.8] ... \end{fastgeopicture}` | `theme`: `default`, `textbook`, `exam`, `slide` |
| Vẽ nhiều đối tượng cùng lúc | `\FastGeoDraw{T, CirO, d, A, B, C}` | Tự nhận diện kiểu đối tượng & bỏ qua `nan` |
| Vẽ tô màu nền đa giác / đường tròn | `\FastGeoDraw[blue!10, fill=blue!5, thick]{TriABC}` | `fill=`, `thick`, `opacity=` |
| Vẽ đoạn nối kéo dài / đường vô hạn gọn | `\FastGeoDraw[dashed, extend=0.4]{seg}` · `\FastGeoDraw[length=6]{d}` | `extend=`, `length=`, `dashed` |
| Vẽ chấm điểm với kích thước tùy chỉnh | `\FastGeoDraw[size=2.5pt, red]{H, O}` | `size=`, màu sắc TikZ |
| Vẽ ký hiệu góc vuông $90^\circ$ | `\FastGeoDrawAngle[right, radius=0.3cm]{A, H, C}` | Đỉnh góc ở giữa (`H`), `radius=` |
| Đánh dấu góc bằng nhau & gắn nhãn góc | `\FastGeoDrawAngle[marks=1, label={$\alpha$}]{B, A, D}` | `marks=1|2|3`, `label=` |
| Đặt nhãn đỉnh tự né cạnh đa giác | `\FastGeoLabel[auto=true]{A, B, C}` | Tự đẩy nhãn ra phía ngoài theo phân giác ngoài |
| Đặt nhãn theo hướng & chữ tùy biến | `\FastGeoLabel[pos=below, text={$A'$}]{Ap}` | `pos=above|below|left|right|...`, `text=` |
