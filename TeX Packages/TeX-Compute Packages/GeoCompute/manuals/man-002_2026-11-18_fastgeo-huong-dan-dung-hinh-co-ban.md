# Cẩm nang Thực hành `fastgeo` — Nhóm 2: Dựng hình Cơ bản

**Tài liệu:** `MAN-002` · **Ngày biên soạn:** `2026-11-18` · **Tham chiếu chuẩn:** [`api/fastgeo-user-api.md`](../api/fastgeo-user-api.md)  
**Tài liệu tiên quyết:** [`MAN-001` (Nhóm 1: Không gian & Điểm cơ sở)](./man-001_2026-11-18_fastgeo-huong-dan-khong-gian-va-diem-co-so.md)  
**Đối tượng:** Giáo viên Toán THCS/THPT, Tác giả Đề thi, Người biên soạn Tài liệu Giảng dạy LaTeX  
**Nhóm lệnh mục tiêu:** `\FastGeoLine`, `\FastGeoSegment`, `\FastGeoRay`, `\FastGeoCircle`, `\FastGeoArc`

> **Triết lý Khai báo (Declarative Geometry):** Trong `fastgeo`, một đường thẳng hay một đường tròn **không chỉ là nét mực trên giấy** — nó là một **đối tượng toán học hoàn chỉnh** mang theo phương trình, bán kính, chu vi, diện tích và khả năng tự cắt nhau với các đối tượng khác. Bạn chỉ cần **Khởi tạo điểm (Nhóm 1) $\to$ Dựng đường/tròn (Nhóm 2) $\to$ Truyền `id` đi cắt/đo/biến hình $\to$ Vẽ một chạm bằng `\FastGeoDraw`**.

---

## Phần 1: Tổng quan & Luồng Tư duy của Nhóm Lệnh

### 1.1. Vai trò hình học trong chương trình Toán
**Nhóm 2 (Dựng hình Cơ bản)** mô hình hóa trọn vẹn bộ "thước thẳng và compa điện tử" cho chương trình Toán từ lớp 6 đến lớp 12:
- **Hình học THCS (Lớp 6–9):** Phân biệt rạch ròi ba khái niệm *Đoạn thẳng* (`\FastGeoSegment` — hữu hạn, có độ dài), *Tia* (`\FastGeoRay` — bị chặn một đầu), và *Đường thẳng* (`\FastGeoLine` — kéo dài vô hạn hai phía); dựng đường trung trực, tia phân giác, đường tròn ngoại tiếp tam giác, đường tròn đường kính $AB$, cung tròn, dây cung và hình quạt tròn.
- **Hình học Tọa độ Phẳng $Oxy$ (Lớp 10):** Tự động quy đổi hai điểm bất kỳ hoặc điều kiện song song/vuông góc thành phương trình tổng quát $ax + by + c = 0$ với hệ số nguyên tối giản, đọc ngay hệ số góc $k$ và giao điểm hai trục $Ox, Oy$.
- **Bài toán Quỹ tích & Đề thi tổng hợp:** Cung cấp đầu vào chuẩn để tìm giao điểm đường–đường, đường–tròn, tròn–tròn (Nhóm 4), đo góc giữa hai tia/đường thẳng (Nhóm 5) và thực hiện đối xứng trục qua một đường thẳng bất kỳ (Nhóm 6).

### 1.2. Sơ đồ liên kết Dữ liệu (Mental Model)

Nhóm 2 nhận **Điểm & Vector** từ Nhóm 1, tạo ra các **Đường & Đường tròn** có định danh riêng, rồi truyền thẳng sang Nhóm 4, 5, 6, 7:

```mermaid
flowchart LR
    N1["NHÓM 1: Điểm & Vector<br/>\FastGeoPoint (A, B, C, O)<br/>\FastGeoVector (v)"]
    subgraph N2["NHÓM 2: Dựng hình Cơ bản"]
        LN["\FastGeoLine (d)<br/>vô hạn, có pt ax+by+c=0"]
        SG["\FastGeoSegment (AB)<br/>hữu hạn, chia tỉ lệ"]
        RY["\FastGeoRay (Ox)<br/>gốc + hướng vô tận"]
        CR["\FastGeoCircle (CirO)<br/>tâm + R, chu vi, diện tích"]
        AR["\FastGeoArc (arc1)<br/>cung, dây cung, quạt tròn"]
        CR -->|"circle"| AR
    end
    N4["NHÓM 4: Giao & Quan hệ<br/>\FastGeoIntersection<br/>\FastGeoRelation"]
    N5["NHÓM 5: Đo lường<br/>\FastGeoMeasureDistance<br/>\FastGeoMeasureAngle / Area"]
    N6["NHÓM 6: Biến đổi<br/>\FastGeoTransform<br/>(reflect-axis, rotate...)"]
    N7["NHÓM 7: Vẽ TikZ<br/>\FastGeoDraw, \FastGeoDrawAngle"]

    N1 -->|"through, from, to, center, vector"| N2
    LN -->|"of, to, axis"| N4
    LN -->|"to, of"| N5
    LN -->|"axis, of"| N6
    SG -->|"of"| N4
    CR -->|"of"| N4
    CR -->|"of"| N5
    AR -->|"of"| N5
    N2 -->|"d, AB, Ox, CirO, arc1"| N7
```

### 1.3. Yêu cầu môi trường thực thi
- Luôn nạp hai gói ở đầu tài liệu:
  ```latex
  \usepackage{fastgeo}
  \usepackage{fastgeo-tikz-driver}
  ```
- Đặt mọi phần dựng hình và vẽ hình bên trong môi trường `\begin{fastgeopicture} ... \end{fastgeopicture}` để:
  1. Tự động cắt gọn các đường thẳng vô hạn (`\FastGeoLine`) và tia (`\FastGeoRay`) theo khung nhìn hợp lý mà không tràn khỏi trang giấy.
  2. Tự động dọn sạch bộ nhớ đối tượng khi kết thúc môi trường, giúp tái sử dụng tên `d1`, `CirO`, `segAB` ở các câu tiếp theo của đề thi.

---

## Phần 2: Hướng dẫn Cắt lớp Từng Lệnh (Deep-Dive Command Guide)

---

### Lệnh 1: `\FastGeoLine` — Dựng Đường thẳng Vô hạn & Phương trình Tổng quát

#### 1. Tình huống sử dụng
Giáo viên cần `\FastGeoLine` khi:
- Cần kéo dài vô tận đường nối hai điểm để cắt một đường khác hoặc cắt đường tròn (vd: kẻ đường thẳng qua $D, E$ cắt $BC$ tại $F$).
- Cần dựng đường thẳng đi qua một điểm cho trước và **song song** hoặc **vuông góc** với một cạnh/đường thẳng có sẵn (đường cao, đường trung bình, tiếp tuyến vuông góc bán kính).
- Cần dựng **đường trung trực** của đoạn $AB$ (`type = perpendicular-bisector`), **đường phân giác** của góc $\widehat{ABC}$ (`type = bisector`), hoặc vẽ đường thẳng từ phương trình đại số $ax + by + c = 0$ trong đề thi lớp 10.

#### 2. Cú pháp & Bảng Tham số Khai báo
```latex
\FastGeoLine{ id = <tên_đường>, through = {<A>, <B>} }
\FastGeoLine{ id = <tên_đường>, point = <P>, parallel = <d> }   % hoặc perp = <d>
\FastGeoLine{ id = <tên_đường>, type = perpendicular-bisector, through = {<A>, <B>} }
\FastGeoLine{ id = <tên_đường>, coeffs = {<a>, <b>, <c>} }
```

| Tên Key | Kiểu dữ liệu | Mặc định | Bắt buộc? | Giải thích chi tiết cho giáo viên |
|---|---|---|---|---|
| `id` | Tên định danh | — | **Có** | Tên duy nhất của đường thẳng (vd: `dAB`, `dCao`, `trungtruc`). |
| `through` | Cặp `{A, B}` | — | Chế độ 1 | Đường thẳng đi qua hai điểm phân biệt $A$ và $B$. |
| `point` | ID Điểm | — | Chế độ 2, 3 | Điểm đi qua $P$ (phải đi kèm `parallel=` hoặc `perp=`). |
| `parallel` | ID Đường thẳng | — | Chế độ 2 | Dựng đường qua `point` và song song với đường thẳng đã cho. |
| `perp` | ID Đường thẳng | — | Chế độ 3 | Dựng đường qua `point` và vuông góc với đường thẳng đã cho. |
| `type` | Từ khóa | tự suy | Không | Chế độ đặc biệt:<br>• `perpendicular-bisector`: đường trung trực của cặp điểm `through = {A, B}`.<br>• `bisector`: đường phân giác góc tại đỉnh giữa trong `of = {A, B, C}`. |
| `coeffs` | Bộ `{a, b, c}` | — | Chế độ 4 | Khởi tạo trực tiếp đường thẳng từ phương trình $ax + by + c = 0$ trong mặt phẳng $Oxy$. |

#### 3. Thuộc tính Đầu ra (Output Fields)
- `<id>.a`, `<id>.b`, `<id>.c`: Ba hệ số của phương trình tổng quát $ax + by + c = 0$.
- `<id>.k`: Hệ số góc $k = -a/b$ (nếu đường thẳng không song song $Oy$).
- `<id>.x0`, `<id>.y0`, `<id>.z0`: Tọa độ điểm mốc gốc nằm trên đường thẳng.
- `<id>.ux`, `<id>.uy`, `<id>.uz`: Tọa độ vector chỉ phương.
- `<id>.xint`, `<id>.yint`: Hoành độ giao trục $Ox$ và tung độ giao trục $Oy$.

**In kết quả ra PDF:** Dùng `\FastGeoPrint{dAB.k}` (hệ số góc) hoặc `\FastGeoPrint{dAB.xint}` (giao $Ox$).

#### 4. Ví dụ Tối giản (MWE)
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
\begin{fastgeopicture}[scale=0.8]
  % 1. Khởi tạo 3 điểm cơ sở (Nhóm 1)
  \FastGeoPoint{ id = A, coords = {-2, 0} }
  \FastGeoPoint{ id = B, coords = {4, 2} }
  \FastGeoPoint{ id = C, coords = {0, 4} }

  % 2. Dựng đường thẳng AB, đường vuông góc qua C, đường song song qua C
  \FastGeoLine{ id = dAB, through = {A, B} }
  \FastGeoLine{ id = dCao, point = C, perp = dAB }
  \FastGeoLine{ id = dPar, point = C, parallel = dAB }

  % 3. Tìm chân đường cao H = giao của dAB và dCao (Nhóm 4)
  \FastGeoIntersection{ id = H, of = {dAB, dCao} }

  % 4. Vẽ toàn bộ bằng \FastGeoDraw (Nhóm 7)
  \FastGeoDraw{dAB, A, B, C, H}
  \FastGeoDraw[dashed, red]{dCao}
  \FastGeoDraw[blue]{dPar}
  \FastGeoDrawAngle[right]{C, H, B}
  \FastGeoLabel[pos=below left]{A, H}
  \FastGeoLabel[pos=below right]{B}
  \FastGeoLabel[pos=above]{C}
\end{fastgeopicture}

Hệ số góc đường $AB$: $k = \FastGeoPrint{dAB.k}$, giao trục tung tại $y_0 = \FastGeoPrint{dAB.yint}$.
\end{document}
```

#### 5. Mẹo Kỹ thuật (Pro-Tips)
- **Đừng nhầm giữa `\FastGeoLine` và `\FastGeoSegment` khi cắt nhau:** `\FastGeoLine` đại diện cho đường thẳng *kéo dài vô tận*, nên hai đường không song song luôn cắt nhau dù 2 cặp điểm định nghĩa nằm cách xa nhau; còn `\FastGeoSegment` chỉ nhận giao điểm khi điểm cắt thực sự rơi vào khoảng giữa hai đầu mút.
- **Vẽ gọn đường phụ trợ trong hình:** Khi vẽ đường thẳng vô hạn bằng `\FastGeoDraw[length=4]{dPar}`, khóa `length=` giúp bạn khống chế chính xác chiều dài nét vẽ quanh điểm gốc để hình vừa khít khung đề thi.

---

### Lệnh 2: `\FastGeoSegment` — Dựng Đoạn thẳng Hữu hạn & Chia Tỉ lệ Đoạn

#### 1. Tình huống sử dụng
Giáo viên cần `\FastGeoSegment` khi:
- Vẽ các cạnh, đường chéo, dây cung, nét nối hữu hạn nối đúng từ đầu mút $A$ đến $B$ (dùng nét liền hoặc nét đứt `dashed`).
- Lấy nhanh điểm $K$ chia đoạn $AB$ theo tỉ lệ $\overrightarrow{AK} = t\overrightarrow{AB}$ (ví dụ $t = \frac{1}{3}$ cho trọng tâm / bài toán Thales) thông qua cặp khóa `split-ratio` + `split-out`.
- Kiểm tra giao điểm của hai *đoạn thẳng thực tế* (ví dụ kiểm tra hai đường chéo của tứ giác lồi có thực sự cắt nhau bên trong hay không).

#### 2. Cú pháp & Bảng Tham số Khai báo
```latex
\FastGeoSegment{ id = <tên_đoạn>, from = <A>, to = <B> }
\FastGeoSegment{ id = <tên_đoạn>, from = <A>, to = <B>, split-ratio = <t>, split-out = <K> }
```

| Tên Key | Kiểu dữ liệu | Mặc định | Bắt buộc? | Giải thích chi tiết cho giáo viên |
|---|---|---|---|---|
| `id` | Tên định danh | — | **Có** | Tên đoạn thẳng mới tạo. |
| `from` | ID Điểm | — | **Có** | Điểm đầu mút thứ nhất (hoặc dùng khóa gộp `of = {A, B}`). |
| `to` | ID Điểm | — | **Có** | Điểm đầu mút thứ hai. |
| `split-ratio` | Số thực / phân số | — | Không | Tỉ số $t$ để sinh điểm chia đoạn theo $\overrightarrow{AP} = t\overrightarrow{AB}$ (ví dụ `1/3`, `0.25`). Phải đi kèm `split-out=`. |
| `split-out` | ID Điểm | — | Không | Tên điểm mới sinh ra tại vị trí chia tỉ lệ `split-ratio`. |

#### 3. Thuộc tính Đầu ra (Output Fields)
- `<id>.length`: Độ dài đoạn thẳng $AB$.
- `<id>.p1`, `<id>.p2`: Tên định danh của hai điểm đầu mút.
- Đầy đủ bộ hệ số đường thẳng `<id>.a`, `<id>.b`, `<id>.c` để truyền trực tiếp vào `\FastGeoIntersection` hoặc `\FastGeoMeasureDistance`.

#### 4. Ví dụ Tối giản (MWE)
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
\begin{fastgeopicture}[scale=0.85]
  \FastGeoPoint{ id = A, coords = {0, 0} }
  \FastGeoPoint{ id = B, coords = {6, 3} }

  % Dựng đoạn AB và tự động chia 1/3 tại K
  \FastGeoSegment{ id = segAB, from = A, to = B, split-ratio = 1/3, split-out = K }

  % Nối đoạn dài thêm chút bằng extend=0.4 khi cần minh họa
  \FastGeoDraw[thick, blue]{segAB}
  \FastGeoDraw{A, B, K}
  \FastGeoLabel[pos=below right]{A, K, B}
\end{fastgeopicture}

Độ dài đoạn $AB = \FastGeoPrint{segAB.length}$, tọa độ điểm chia $K(\FastGeoPrint{K.x};\, \FastGeoPrint{K.y})$.
\end{document}
```

#### 5. Mẹo Kỹ thuật (Pro-Tips)
- **Kéo dài nhẹ hai đầu đoạn thẳng mà không biến thành đường vô hạn:** Khi vẽ bằng `\FastGeoDraw[extend=0.5]{segAB}`, hai đầu mút được nối dài thêm đúng $0{,}5$ đơn vị — rất đẹp khi vẽ đường nối hai điểm trong hình học phẳng!
- **Lấy điểm bên ngoài đoạn thẳng với `split-ratio`:** Cho `split-ratio = -0.5` để lấy điểm nằm trên tia đối của $AB$, hoặc `split-ratio = 1.5` để lấy điểm vượt quá đầu mút $B$.

---

### Lệnh 3: `\FastGeoRay` — Dựng Tia Xuất phát từ Điểm Gốc

#### 1. Tình huống sử dụng
Giáo viên cần `\FastGeoRay` khi:
- Dựng hai tia $Ox, Oy$ tạo góc nhọn, góc tù, góc bẹt trong bài giảng Hình học lớp 6–7 hoặc góc lượng giác lớp 10–11.
- Dựng tia phân giác xuất phát từ một đỉnh và chỉ cắt những đối tượng nằm **cùng phía** với hướng của tia (không cắt ngược về phía tia đối).

#### 2. Cú pháp & Bảng Tham số Khai báo
```latex
\FastGeoRay{ id = <tên_tia>, from = <O>, to = <P> }
\FastGeoRay{ id = <tên_tia>, from = <O>, angle = <độ> }
\FastGeoRay{ id = <tên_tia>, from = <O>, vector = <v> }
```

| Tên Key | Kiểu dữ liệu | Mặc định | Bắt buộc? | Giải thích chi tiết cho giáo viên |
|---|---|---|---|---|
| `id` | Tên định danh | — | **Có** | Tên của tia mới tạo. |
| `from` | ID Điểm | — | **Có** | Điểm gốc xuất phát của tia. |
| `to` | ID Điểm | — | Có* | Điểm thứ hai xác định hướng đi của tia (*chọn 1 trong 3 cách: `to`, `vector`, hoặc `angle`*). |
| `vector` | ID Vector | — | Có* | Vector chỉ hướng của tia. |
| `angle` | Số thực (độ) | — | Có* | Góc phương vị so với chiều dương trục hoành $+Ox$ (chỉ dùng trong 2D). |

#### 3. Thuộc tính Đầu ra (Output Fields)
- `<id>.x0`, `<id>.y0`, `<id>.z0`: Tọa độ gốc tia.
- `<id>.ux`, `<id>.uy`, `<id>.uz`: Vector chỉ phương hướng ra vô tận.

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
  \FastGeoRay{ id = Ox, from = O, angle = 0 }
  \FastGeoRay{ id = Oy, from = O, angle = 65 }

  % Dựng đường tròn tâm O cắt 2 tia tại A và B
  \FastGeoCircle{ id = Cir, center = O, radius = 3 }
  \FastGeoIntersection{ id = A, of = {Ox, Cir} }
  \FastGeoIntersection{ id = B, of = {Oy, Cir} }

  \FastGeoDraw[dashed, gray!50]{Cir}
  \FastGeoDraw[thick]{Ox, Oy}
  \FastGeoDraw{O, A, B}
  \FastGeoDrawAngle[label={$\alpha$}]{A, O, B}
  \FastGeoLabel[pos=below left]{O}
  \FastGeoLabel[pos=below right]{A}
  \FastGeoLabel[pos=above left]{B}
\end{fastgeopicture}
\end{document}
```

#### 5. Mẹo Kỹ thuật (Pro-Tips)
- **Tia chỉ trả về đúng 1 giao điểm với đường tròn tâm tại gốc!** Trong ví dụ trên, nếu dùng `\FastGeoLine` đi qua tâm $O$, nó sẽ cắt đường tròn tại **hai điểm** đối xứng; nhưng nhờ dùng `\FastGeoRay`, `\FastGeoIntersection` chỉ lấy đúng giao điểm nằm trên tia theo góc $\alpha$!

---

### Lệnh 4: `\FastGeoCircle` — Dựng Đường tròn Ngoại tiếp, Đường kính & Tâm — Bán kính

#### 1. Tình huống sử dụng
Giáo viên cần `\FastGeoCircle` trong hầu hết mọi chuyên đề đường tròn lớp 9 và hình học giải tích lớp 10:
- Vẽ đường tròn tâm $O$ bán kính $R$ cho trước (`center` + `radius`).
- Vẽ đường tròn tâm $O$ đi qua một điểm $A$ cho trước (`center` + `through`) mà không cần đo đoạn $OA$.
- Dựng nhanh **đường tròn ngoại tiếp** đi qua 3 điểm không thẳng hàng `{A, B, C}` hoặc **đường tròn đường kính $AB$** (`diameter = {A, B}`).

#### 2. Cú pháp & Bảng Tham số Khai báo
```latex
\FastGeoCircle{ id = <tên_tròn>, center = <O>, radius = <R> }
\FastGeoCircle{ id = <tên_tròn>, center = <O>, through = <A> }
\FastGeoCircle{ id = <tên_tròn>, through = {<A>, <B>, <C>} }
\FastGeoCircle{ id = <tên_tròn>, diameter = {<A>, <B>} }
```

| Tên Key | Kiểu dữ liệu | Mặc định | Bắt buộc? | Giải thích chi tiết cho giáo viên |
|---|---|---|---|---|
| `id` | Tên định danh | — | **Có** | Tên đường tròn mới tạo. |
| `center` | ID Điểm | — | Chế độ 1, 2 | Tâm đường tròn $O$. |
| `radius` | Số thực / `\FastGeoValue{...}` | — | Chế độ 1 | Bán kính $r > 0$. |
| `through` | 1 điểm hoặc bộ `{A, B, C}` | — | Chế độ 2, 3 | • 1 điểm (khi dùng kèm `center=`) để tính tự động $r = OA$.<br>• Bộ 3 điểm `{A, B, C}` để dựng đường tròn ngoại tiếp tam giác $ABC$. |
| `diameter` | Cặp `{A, B}` | — | Chế độ 4 | Dựng đường tròn có đường kính là đoạn thẳng $AB$ (tâm là trung điểm $AB$, bán kính $AB/2$). |

#### 3. Thuộc tính Đầu ra (Output Fields)
- `<id>.cx`, `<id>.cy`: Hoành độ và tung độ tâm đường tròn.
- `<id>.r`, `<id>.r2`: Bán kính $r$ và bình phương bán kính $r^2$.
- `<id>.perimeter`: Chu vi đường tròn ($2\pi r$).
- `<id>.area`: Diện tích hình tròn ($\pi r^2$).

#### 4. Ví dụ Tối giản (MWE)
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
\begin{fastgeopicture}[scale=0.8]
  \FastGeoPoint{ id = A, coords = {-2, 0} }
  \FastGeoPoint{ id = B, coords = {4, 0} }
  \FastGeoPoint{ id = C, coords = {1, 3.5} }

  % Dựng đường tròn ngoại tiếp 3 điểm A, B, C và đường tròn đường kính BC
  \FastGeoCircle{ id = CirABC, through = {A, B, C} }
  \FastGeoCircle{ id = CirBC,  diameter = {B, C} }

  % Trích xuất tâm O của CirABC thành một điểm để vẽ & đặt nhãn
  \FastGeoPoint{ id = O, coords = {\FastGeoValue{CirABC.cx}, \FastGeoValue{CirABC.cy}} }
  \FastGeoSegment{ id = segBC, from = B, to = C }

  \FastGeoDraw[blue]{CirABC}
  \FastGeoDraw[dashed, teal]{CirBC}
  \FastGeoDraw{segBC, A, B, C, O}
  \FastGeoLabel[pos=below left]{A}
  \FastGeoLabel[pos=below right]{B}
  \FastGeoLabel[pos=above]{C}
  \FastGeoLabel[pos=right]{O}
\end{fastgeopicture}

Bán kính ngoại tiếp $R = \FastGeoPrint{CirABC.r}$, chu vi $C = \FastGeoPrint[format=dec, precision=2]{CirABC.perimeter}$.
\end{document}
```

#### 5. Mẹo Kỹ thuật (Pro-Tips)
- **Chuyển tâm đường tròn thành điểm độc lập chỉ trong 1 dòng:** Như ví dụ trên, dùng `\FastGeoPoint{ id = O, coords = {\FastGeoValue{CirABC.cx}, \FastGeoValue{CirABC.cy}} }` là bạn có ngay điểm `O` để đo khoảng cách, nối bán kính hoặc kiểm tra thẳng hàng.
- **Lấy bán kính của hình khác làm bán kính mới:** Viết `radius = \FastGeoValue{Cir1.r}` hoặc lấy trực tiếp độ dài một đoạn đã đo qua `\FastGeoValue{segAB.length}`.

---

### Lệnh 5: `\FastGeoArc` — Dựng Cung tròn, Dây cung & Hình Quạt tròn

#### 1. Tình huống sử dụng
Giáo viên cần `\FastGeoArc` cho chuyên đề **Góc với đường tròn**, **Độ dài đường tròn — Cung tròn — Hình quạt tròn (Toán 9)**:
- Tô nổi bật một cung tròn $\stackrel{\frown}{AB}$ từ góc quét $\alpha_1$ đến $\alpha_2$ trên đường tròn gốc.
- Tự động tính độ dài cung, độ dài dây cung căng cung đó (`chord = true`), và diện tích hình quạt tương ứng để in trực tiếp đáp án ra đề thi.

#### 2. Cú pháp & Bảng Tham số Khai báo
```latex
\FastGeoArc{ id = <tên_cung>, circle = <Cir>, start-angle = <deg1>, end-angle = <deg2>, chord = true|false }
```

| Tên Key | Kiểu dữ liệu | Mặc định | Bắt buộc? | Giải thích chi tiết cho giáo viên |
|---|---|---|---|---|
| `id` | Tên định danh | — | **Có** | Tên đối tượng cung tròn mới tạo. |
| `circle` | ID Đường tròn | — | **Có** | Đường tròn gốc chứa cung cần trích xuất. |
| `start-angle` | Số thực (độ) | — | **Có** | Góc bắt đầu quét cung (ngược chiều kim đồng hồ từ hướng $+Ox$). |
| `end-angle` | Số thực (độ) | — | **Có** | Góc kết thúc cung. |
| `chord` | Boolean | `false` | Không | Đặt `true` để tính toán dây cung nối hai đầu mút của cung. |

#### 3. Thuộc tính Đầu ra (Output Fields)
- `<id>.length`: Độ dài cung tròn $l = \frac{\pi R |\Delta\alpha|}{180}$.
- `<id>.chord`: Độ dài dây cung căng cung tròn đó.
- `<id>.sector_area`: Diện tích hình quạt tròn giới hạn bởi cung đó.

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
  \FastGeoCircle{ id = K, center = O, radius = 3 }
  \FastGeoArc{ id = arc1, circle = K, start-angle = 20, end-angle = 110, chord = true }

  % Dựng 2 điểm đầu mút trên đường tròn để nối bán kính minh họa hình quạt
  \FastGeoPoint{ id = M, polar = {3, 20} }
  \FastGeoPoint{ id = N, polar = {3, 110} }
  \FastGeoSegment{ id = OM, from = O, to = M }
  \FastGeoSegment{ id = ON, from = O, to = N }
  \FastGeoSegment{ id = MN, from = M, to = N }

  \FastGeoDraw[dashed, gray!50]{K}
  \FastGeoDraw[very thick, red]{arc1}
  \FastGeoDraw{OM, ON}
  \FastGeoDraw[dashed, blue]{MN}
  \FastGeoDraw{O, M, N}
  \FastGeoDrawAngle[right]{M, O, N}
  \FastGeoLabel[pos=below left]{O}
  \FastGeoLabel[pos=right]{M}
  \FastGeoLabel[pos=above]{N}
\end{fastgeopicture}

Cung $\widehat{MON}=90^\circ$: độ dài cung $l = \FastGeoPrint[format=dec, precision=3]{arc1.length}$,
dây $MN = \FastGeoPrint{arc1.chord}$, diện tích quạt $S = \FastGeoPrint[format=dec, precision=3]{arc1.sector_area}$.
\end{document}
```

#### 5. Mẹo Kỹ thuật (Pro-Tips)
- **Làm nổi bật cung lớn vs cung nhỏ:** Muốn vẽ cung nhỏ màu đỏ và cung lớn màu xanh nét mảnh trên cùng 1 đường tròn `K`, chỉ cần khai báo `arcSmall` (`start-angle = 20, end-angle = 110`) và `arcLarge` (`start-angle = 110, end-angle = 380`), rồi dùng `\FastGeoDraw` với hai màu khác nhau mà không cần vẽ lại đường tròn gốc `K`!

---

## Phần 3: Bài toán Thực tế Hoàn chỉnh (End-to-End Geometry Recipes)

Hai bài toán kinh điển dưới đây phối hợp toàn bộ **Nhóm 2** với Nhóm 1, 3, 4, 5, 6, 7.

### Bài toán 1: Đường tròn Đường kính, Điểm đối xứng & Góc nội tiếp chắn Nửa đường tròn (Ôn thi Lớp 10)
> **Đề bài:** Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O)$. Vẽ đường kính $AD$ của $(O)$. Kẻ đường thẳng qua $B$ vuông góc với $AC$ tại $E$ và vuông góc với $AD$ tại $F$.
> 1. Dựng toàn bộ hình vẽ hoàn chỉnh.
> 2. Kiểm chứng góc nội tiếp chắn nửa đường tròn $\widehat{ABD} = 90^\circ$ và kiểm tra xem hai đường thẳng $BH$ (với $BE$) và $CD$ có song song không!

```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
\FastGeoSpace{ dim = 2, theme = textbook, on-error = warn }

\begin{fastgeopicture}[scale=0.78]
  % BƯỚC 1: Khởi tạo 3 đỉnh tam giác (Nhóm 1)
  \FastGeoPoint{ id = A, coords = {1.2, 3.8} }
  \FastGeoPoint{ id = B, coords = {-2.8, -1.0} }
  \FastGeoPoint{ id = C, coords = {3.2, -1.0} }

  % BƯỚC 2: Dựng đường tròn ngoại tiếp CirO đi qua 3 điểm (Nhóm 2) & lấy tâm O (Nhóm 1)
  \FastGeoCircle{ id = CirO, through = {A, B, C} }
  \FastGeoPoint{ id = O, coords = {\FastGeoValue{CirO.cx}, \FastGeoValue{CirO.cy}} }

  % BƯỚC 3: Lấy D đối xứng với A qua tâm O (Nhóm 6) để tạo đường kính AD
  \FastGeoTransform{ id = D, of = A, type = reflect-point, center = O }
  \FastGeoSegment{ id = segAD, from = A, to = D }

  % BƯỚC 4: Dựng đường thẳng AC (Nhóm 2) và đường cao BE vuông góc AC (Nhóm 2), cắt tại E (Nhóm 4)
  \FastGeoLine{ id = dAC, through = {A, C} }
  \FastGeoLine{ id = dBE, point = B, perp = dAC }
  \FastGeoIntersection{ id = E, of = {dAC, dBE} }

  % BƯỚC 5: Dựng đường thẳng qua B vuông góc với đường kính AD, cắt AD tại F
  \FastGeoLine{ id = dBF, point = B, perp = segAD }
  \FastGeoIntersection{ id = F, of = {segAD, dBF} }

  % BƯỚC 6: Nối các dây cung và cạnh tam giác bằng \FastGeoSegment (Nhóm 2)
  \FastGeoTriangle{ id = TriABC, vertices = {A, B, C} }
  \FastGeoSegment{ id = segBD, from = B, to = D }
  \FastGeoSegment{ id = segCD, from = C, to = D }
  \FastGeoSegment{ id = segBE, from = B, to = E }

  % Đo góc ABD để kiểm chứng 90 độ (Nhóm 5)
  \FastGeoMeasureAngle{ id = angABD, of = {A, B, D} }

  % BƯỚC 7: Vẽ toàn bộ hình chỉ bằng lệnh Driver (Nhóm 7)
  \FastGeoDraw[blue]{CirO}
  \FastGeoDraw[thick]{TriABC}
  \FastGeoDraw[dashed, gray]{segAD, segBD, segCD, segBE}
  \FastGeoDraw{A, B, C, D, O, E, F}
  \FastGeoDrawAngle[right]{A, B, D}
  \FastGeoDrawAngle[right]{B, E, C}
  \FastGeoLabel[auto=true]{A, B, C}
  \FastGeoLabel[pos=below right]{D, O}
  \FastGeoLabel[pos=above right]{E}
  \FastGeoLabel[pos=left]{F}
\end{fastgeopicture}

\medskip
\noindent\textbf{Kiểm chứng kết quả hình học:}
\begin{itemize}
  \item Số đo góc nội tiếp chắn nửa đường tròn: $\widehat{ABD} = \FastGeoPrint[precision=2]{angABD.deg}^\circ$.
  \item Kiểm tra $BE \perp AC$ (vì cùng góc vuông hay $CD \parallel BE$?):
    Đường $BE$ và $CD$ là \FastGeoRelation{ type = parallel, of = {segBE, segCD} }{song song với nhau!}{không song song.}
\end{itemize}
\end{document}
```

---

### Bài toán 2: Hai Đường tròn Cắt nhau, Đường nối tâm, Dây chung & Cung tròn
> **Đề bài:** Cho hai đường tròn $(O_1; R_1 = 3)$ với $O_1(0;\, 0)$ và $(O_2; R_2 = 2{,}5)$ với $O_2(4;\, 0)$.
> 1. Xác định hai giao điểm $M, N$ của $(O_1)$ và $(O_2)$.
> 2. Dựng đường nối tâm $O_1O_2$, dây cung chung $MN$ và giao điểm $H$ của hai đường này.
> 3. Chứng minh $O_1O_2 \perp MN$ và tính độ dài dây chung $MN$. Sau đó trích xuất cung nhỏ $\stackrel{\frown}{MN}$ trên $(O_1)$ bằng `\FastGeoArc`.

```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
\FastGeoSpace{ dim = 2, theme = exam, on-error = warn }

\begin{fastgeopicture}[scale=0.8]
  % BƯỚC 1: Đặt 2 tâm O1, O2 và dựng 2 đường tròn C1, C2 (Nhóm 1 & Nhóm 2)
  \FastGeoPoint{ id = O1, coords = {0, 0} }
  \FastGeoPoint{ id = O2, coords = {4, 0} }
  \FastGeoCircle{ id = C1, center = O1, radius = 3 }
  \FastGeoCircle{ id = C2, center = O2, radius = 2.5 }

  % BƯỚC 2: Tìm cặp giao điểm M, N của C1 và C2 (Nhóm 4)
  \FastGeoIntersection{ out = {M, N}, of = {C1, C2} }

  % BƯỚC 3: Dựng đường nối tâm, dây chung MN và giao điểm H (Nhóm 2 & Nhóm 4)
  \FastGeoSegment{ id = segO1O2, from = O1, to = O2 }
  \FastGeoSegment{ id = segMN, from = M, to = N }
  \FastGeoIntersection{ id = H, of = {segO1O2, segMN} }

  % BƯỚC 4: Đo góc O2-O1-M (bằng góc nửa cung nhỏ) và bán kính nối (Nhóm 5)
  \FastGeoMeasureAngle{ id = halfAng, of = {O2, O1, M} }
  \FastGeoSegment{ id = O1M, from = O1, to = M }
  \FastGeoSegment{ id = O1N, from = O1, to = N }

  % BƯỚC 5: Dựng cung tròn nhỏ MN trên đường tròn C1 (Nhóm 2: \FastGeoArc)
  % Do O1=(0,0), O2=(4,0) nằm trên +Ox nên góc cực của M và N lần lượt là +halfAng và -halfAng
  \FastGeoArc{
    id          = arcMN,
    circle      = C1,
    start-angle = -\FastGeoValue{halfAng.deg},
    end-angle   = \FastGeoValue{halfAng.deg},
    chord       = true
  }

  % BƯỚC 6: Vẽ toàn bộ bằng \FastGeoDraw (Nhóm 7)
  \FastGeoDraw[gray!50]{C1, C2}
  \FastGeoDraw[very thick, red]{arcMN}
  \FastGeoDraw{segO1O2, segMN}
  \FastGeoDraw[dashed, blue]{O1M, O1N}
  \FastGeoDraw{O1, O2, M, N, H}
  \FastGeoDrawAngle[right]{M, H, O2}
  \FastGeoLabel[pos=below left]{O1}
  \FastGeoLabel[pos=below right]{O2, H}
  \FastGeoLabel[pos=above]{M}
  \FastGeoLabel[pos=below]{N}
\end{fastgeopicture}

\medskip
\noindent\textbf{Kết quả tính toán tự động:}
\begin{itemize}
  \item Độ dài dây chung $MN = \FastGeoPrint[format=dec, precision=4]{segMN.length}$
        (trùng với dây cung `arcMN.chord`: $\FastGeoPrint[format=dec, precision=4]{arcMN.chord}$).
  \item Độ dài cung nhỏ $\stackrel{\frown}{MN}$ trên $(O_1)$: $l = \FastGeoPrint[format=dec, precision=3]{arcMN.length}$,
        diện tích quạt $S = \FastGeoPrint[format=dec, precision=3]{arcMN.sector_area}$.
  \item Kiểm tra vuông góc $O_1O_2 \perp MN$:
    \FastGeoRelation{ type = perp, of = {segO1O2, segMN} }
      {\textbf{Đúng: Đường nối tâm vuông góc với dây chung!}}
      {Không vuông góc.}
\end{itemize}
\end{document}
```

---

## Phần 4: Cẩm nang Gỡ rối & Bắt bệnh (Troubleshooting)

| STT | Lỗi / Triệu chứng thường gặp | Nguyên nhân gốc rễ | Cách khắc phục chuẩn xác |
|---|---|---|---|
| **1** | Cảnh báo `degenerate` khi gọi `\FastGeoLine` hoặc `\FastGeoCircle{ through = {A, B, C} }`, khiến đường hoặc đường tròn biến mất. | Hai điểm trong `through = {A, B}` bị trùng nhau, hoặc ba điểm `{A, B, C}` thẳng hàng (bán kính ngoại tiếp vô tận), hoặc truyền bán kính âm `radius = -2`. | Kiểm tra lại tọa độ khởi tạo để các điểm không trùng/thẳng hàng; đảm bảo luôn đặt `radius > 0`. Bật `on-error = warn` trong `\FastGeoSpace` để tài liệu không dừng biên dịch đột ngột. |
| **2** | Hai đoạn thẳng nhìn có vẻ kéo dài sẽ cắt nhau nhưng `\FastGeoIntersection` lại báo không có giao điểm (`no-intersection`). | Dùng `\FastGeoSegment` hoặc `\FastGeoRay` thay vì `\FastGeoLine`, trong khi giao điểm nằm **ngoài** phạm vi hữu hạn của đoạn thẳng (hoặc ở phần kéo dài ngược chiều của tia). | Thay `\FastGeoSegment` bằng `\FastGeoLine` (vô hạn hai phía) khi cần cắt ở phần kéo dài, rồi nối lại phần kéo dài bằng `\FastGeoSegment` nét đứt. |
| **3** | Đường tròn ngoại tiếp `CirABC` tạo xong nhưng không biết cách vẽ điểm tâm hoặc đặt chữ $O$ vào tâm đường tròn. | Khác với `\FastGeoTriangle{ centers = {circumcenter=O} }`, lệnh `\FastGeoCircle{ id = CirABC, through = {A, B, C} }` lưu tọa độ tâm vào trường `.cx, .cy` chứ không tự đặt tên điểm `O`. | Tạo điểm tâm chỉ bằng 1 dòng: `\FastGeoPoint{ id = O, coords = {\FastGeoValue{CirABC.cx}, \FastGeoValue{CirABC.cy}} }`, sau đó vẽ và gắn nhãn `O` bình thường. |
| **4** | Cảnh báo `several-modes` hoặc đường tròn nhận nhầm bán kính. | Khai báo đồng thời hai chế độ loại trừ lẫn nhau trong một lệnh (ví dụ trong `\FastGeoCircle` viết cả `center=O, radius=3` lẫn `diameter={A,B}`). | Mỗi lần gọi lệnh chỉ chọn **đúng một chế độ** (`center + radius`, hoặc `center + through`, hoặc `through={A,B,C}`, hoặc `diameter={A,B}`). |
| **5** | Cung `\FastGeoArc` bị vẽ lộn ngược hoặc không khớp đúng hai điểm $M, N$ trên đường tròn. | `FastGeoArc` tính góc quét từ tia dương $+Ox$ đi **ngược chiều kim đồng hồ**. Nếu ghi `start-angle = 110, end-angle = 20`, cung đi theo hướng ngược lại hoặc đổi chiều. | Luôn truyền `start-angle` nhỏ hơn `end-angle` để quét ngược chiều kim đồng hồ (nếu cung đi qua góc $0^\circ$, cộng thêm $360^\circ$ cho `end-angle`, ví dụ từ `300` đến `380`). |

---

## Phần 5: Bảng Tra Cứu Nhanh Cuối Bài (Quick Cheat Sheet)

| Đối tượng cần dựng | Đoạn mã Copy-Paste chuẩn | Các trường Output chính |
|---|---|---|
| Đường thẳng qua hai điểm $A, B$ | `\FastGeoLine{ id = dAB, through = {A, B} }` | `dAB.a`, `dAB.b`, `dAB.c`, `dAB.k`, `dAB.xint`, `dAB.yint` |
| Đường qua $P$ song song / vuông góc $d$ | `\FastGeoLine{ id = d1, point = P, parallel = d }` *(hoặc `perp = d`)* | `d1.a`, `d1.b`, `d1.c`, `d1.k` |
| Đường trung trực của đoạn $AB$ | `\FastGeoLine{ id = ttAB, type = perpendicular-bisector, through = {A, B} }` | `ttAB.a`, `ttAB.b`, `ttAB.c` |
| Đường thẳng từ phương trình $ax+by+c=0$ | `\FastGeoLine{ id = d, coeffs = {2, -3, 6} }` | `d.k`, `d.x0`, `d.y0`, `d.xint`, `d.yint` |
| Đoạn thẳng $AB$ & chia tỉ lệ $t$ | `\FastGeoSegment{ id = segAB, from = A, to = B, split-ratio = 1/3, split-out = K }` | `segAB.length`, `segAB.p1`, `segAB.p2`, tọa độ `K` |
| Tia xuất phát từ $O$ theo góc $\alpha$ | `\FastGeoRay{ id = Ox, from = O, angle = 45 }` *(hoặc `to = P` / `vector = v`)* | `Ox.x0`, `Ox.y0`, `Ox.ux`, `Ox.uy` |
| Đường tròn tâm $O$ bán kính $R$ | `\FastGeoCircle{ id = C1, center = O, radius = 3 }` | `C1.cx`, `C1.cy`, `C1.r`, `C1.r2`, `C1.area`, `C1.perimeter` |
| Đường tròn ngoại tiếp 3 điểm | `\FastGeoCircle{ id = CirABC, through = {A, B, C} }` | `CirABC.cx`, `CirABC.cy`, `CirABC.r`, `CirABC.area` |
| Đường tròn đường kính $AB$ | `\FastGeoCircle{ id = CirAB, diameter = {A, B} }` | `CirAB.cx`, `CirAB.cy`, `CirAB.r` |
| Cung tròn từ góc $\alpha_1$ đến $\alpha_2$ | `\FastGeoArc{ id = arc1, circle = C1, start-angle = 15, end-angle = 120, chord = true }` | `arc1.length`, `arc1.chord`, `arc1.sector_area` |
| Vẽ nhanh tất cả các đối tượng trên | `\FastGeoDraw{dAB, segAB, C1}` · `\FastGeoDraw[red, thick]{arc1}` | *(Hiển thị tự động lên TikZ)* |
