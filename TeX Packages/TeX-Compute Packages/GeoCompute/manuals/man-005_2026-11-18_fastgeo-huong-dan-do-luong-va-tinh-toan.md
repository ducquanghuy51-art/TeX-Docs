# Cẩm nang Thực hành `fastgeo` — Nhóm 5: Đo lường & Tính toán

**Tài liệu:** `MAN-005` · **Ngày biên soạn:** `2026-11-18` · **Tham chiếu chuẩn:** [`api/fastgeo-user-api.md`](../api/fastgeo-user-api.md)  
**Tài liệu tiên quyết:** [`MAN-001` (Nhóm 1)](./man-001_2026-11-18_fastgeo-huong-dan-khong-gian-va-diem-co-so.md) · [`MAN-002` (Nhóm 2)](./man-002_2026-11-18_fastgeo-huong-dan-dung-hinh-co-ban.md) · [`MAN-003` (Nhóm 3)](./man-003_2026-11-18_fastgeo-huong-dan-dung-hinh-nang-cao.md) · [`MAN-004` (Nhóm 4)](./man-004_2026-11-18_fastgeo-huong-dan-tuong-tac-hinh-hoc-va-cat-nhau.md)  
**Đối tượng:** Giáo viên Toán THCS/THPT, Tác giả Đề thi Trắc nghiệm & Tự luận, Biên tập viên Sách Giáo khoa  
**Nhóm lệnh mục tiêu:** `\FastGeoMeasureDistance`, `\FastGeoMeasureAngle`, `\FastGeoMeasureArea`, `\FastGeoValue`, `\FastGeoPrint`

> **Triết lý Khai báo (Declarative Geometry):** Trong `fastgeo`, đo lường không chỉ là xem số để chép lại — **giá trị đo được là một thực thể có `id` dùng được ngay cho bước dựng hình kế tiếp và in tự động ra đáp án bài thi**. Chuỗi làm việc chuẩn mực là: **Khởi tạo & Dựng hình (Nhóm 1–4) $\to$ Đo lường (`\FastGeoMeasure*`) $\to$ Tái sử dụng qua `\FastGeoValue` hoặc vẽ `\FastGeoDraw` $\to$ Xuất đáp án căn thức đẹp bằng `\FastGeoPrint`**.

---

## Phần 1: Tổng quan & Luồng Tư duy của Nhóm Lệnh

### 1.1. Vai trò hình học trong chương trình Toán
**Nhóm 5 (Đo lường & Tính toán)** là cây cầu nối giữa **Hình học trực quan** và **Kết quả đại số chính xác** cho toàn bộ chương trình Toán học:
- **Ra đề thi tự động không sai số:** Khi đổi tọa độ một đỉnh của hình vẽ, toàn bộ độ dài cạnh, khoảng cách điểm–đường, số đo góc, diện tích đa giác và đáp án in dưới đề bài tự động cập nhật theo — loại bỏ hoàn toàn nguy cơ "sửa hình quên sửa đáp án".
- **Phục hồi căn thức chuẩn sách giáo khoa (`surd`):** Nhờ định dạng `format = surd` của `\FastGeoPrint`, giá trị như $1.4142\dots$ hay $2.5980\dots$ được tự động hiển thị thành $\sqrt{2}$ hay $\frac{3\sqrt{3}}{2}$ đúng chuẩn văn phong đề thi Việt Nam.
- **Đầu vào ngược cho phép dựng hình (`\FastGeoValue`):** Số liệu đo được (ví dụ khoảng cách từ tâm $I$ đến đường thẳng $d$) có thể đưa thẳng vào làm bán kính cho `\FastGeoCircle` để dựng đường tròn tiếp xúc, hoặc làm góc quay cho `\FastGeoArc` / `\FastGeoTransform`.

### 1.2. Sơ đồ liên kết Dữ liệu (Mental Model)

Nhóm 5 nhận **Điểm, Đoạn, Đường, Vector, Đa giác, Đường tròn, Cung tròn** từ Nhóm 1–4 & 6; tính ra **biến vô hướng (`<id>.value`, `.deg`, `.rad`)**; rồi phân nhánh theo hai hướng: (1) truyền số thô qua `\FastGeoValue` để dựng hình tiếp hoặc (2) định dạng đẹp qua `\FastGeoPrint` vào đề thi/lời giải:

```mermaid
flowchart LR
    N14["NHÓM 1–4 & 6: Đối tượng hình học<br/>\FastGeoPoint, \FastGeoLine, \FastGeoSegment<br/>\FastGeoTriangle, \FastGeoPolygon, \FastGeoCircle, \FastGeoArc"]
    subgraph N5["NHÓM 5: Đo lường & Hiển thị"]
        MD["\FastGeoMeasureDistance<br/>(id = d, from, to)"]
        MA["\FastGeoMeasureAngle<br/>(id = ang, of, signed)"]
        MS["\FastGeoMeasureArea<br/>(id = S, of, signed)"]
        VAL["\FastGeoValue{id.attr}<br/>(số thực thuần cho dựng hình)"]
        PRT["\FastGeoPrint[format=...]{id.attr}<br/>(surd / frac / dec / raw)"]
        MD --> VAL
        MA --> VAL
        MS --> VAL
        MD --> PRT
        MA --> PRT
        MS --> PRT
    end
    N26["NHÓM 2, 3, 6: Dựng hình theo số đo<br/>\FastGeoCircle (radius=...), \FastGeoArc<br/>\FastGeoTransform (rotate, scale)"]
    N7["NHÓM 7: Vẽ Hình TikZ<br/>\FastGeoDraw, \FastGeoLabel (text=...)"]
    PDF["Văn bản Đề thi & Lời giải PDF<br/>(Căn thức, phân số, số thập phân)"]

    N14 -->|"from, to, of"| MD
    N14 -->|"of"| MA
    N14 -->|"of"| MS
    VAL -->|"radius, angle, coords"| N26
    PRT -->|"văn bản đẹp"| N7
    PRT -->|"đáp án tự động"| PDF
```

### 1.3. Yêu cầu môi trường thực thi
- Khai báo ở đầu tài liệu:
  ```latex
  \usepackage{fastgeo}
  \usepackage{fastgeo-tikz-driver}
  ```
- Đặt các lệnh vẽ hình bên trong môi trường cô lập:
  ```latex
  \begin{fastgeopicture}[<tùy chọn hiển thị như scale=0.8>]
    ...
  \end{fastgeopicture}
  ```
- **Lưu ý cực kỳ quan trọng về phạm vi biến khi in kết quả (`\FastGeoPrint`):** Mọi biến đo lường (`\FastGeoMeasureDistance`, `\FastGeoMeasureAngle`, `\FastGeoMeasureArea`) tạo **bên trong** `\begin{fastgeopicture} ... \end{fastgeopicture}` sẽ bị dọn sạch sau `\end{fastgeopicture}`. Nếu bạn muốn in đáp số bằng `\FastGeoPrint` ở **bên dưới hình vẽ**, hãy đặt phần khởi tạo & đo lường **ngay trước** `\begin{fastgeopicture}` và chỉ để `\FastGeoDraw` / `\FastGeoLabel` bên trong khung hình!

---

## Phần 2: Hướng dẫn Cắt lớp Từng Lệnh (Deep-Dive Command Guide)

---

### Lệnh 1: `\FastGeoMeasureDistance` — Đo Khoảng cách Điểm – Điểm, Điểm – Đường & Đường Song song

#### 1. Tình huống sử dụng
Giáo viên cần `\FastGeoMeasureDistance` khi:
- Tính độ dài đoạn thẳng giữa hai điểm (cạnh, đường chéo, bán kính, khoảng cách hai tâm đường tròn) mà trước đó chỉ có hai điểm rời nhau chứ chưa dựng `\FastGeoSegment`.
- Tính **khoảng cách từ một điểm đến một đường thẳng** $d(M, \Delta)$ (chiều cao hạ từ đỉnh, kiểm tra điều kiện tiếp xúc $d(O, d) = R$).
- Tính **khoảng cách giữa hai đường thẳng song song** trong chương trình Hình học lớp 10.
- Lấy chính khoảng cách vừa đo làm **bán kính** cho đường tròn mới qua `\FastGeoValue{d.value}`.

#### 2. Cú pháp & Bảng Tham số Khai báo
```latex
\FastGeoMeasureDistance{ id = <tên_biến>, from = <obj1>, to = <obj2> }
```

| Tên Key | Kiểu dữ liệu | Mặc định | Bắt buộc? | Giải thích chi tiết cho giáo viên |
|---|---|---|---|---|
| `id` | Tên định danh | — | **Có** | Tên biến vô hướng dùng để lưu khoảng cách đo được (ví dụ `dAB`, `distOd`). |
| `from` | ID Điểm / Đường | — | **Có** | Đối tượng thứ nhất: nhận `Point`, `Line` (2D/3D) hoặc `Segment`/`Plane`. |
| `to` | ID Điểm / Đường | — | **Có** | Đối tượng thứ hai: nhận `Point`, `Line` (2D/3D) hoặc `Segment`/`Plane`. |

#### 3. Thuộc tính Đầu ra (Output Fields)
- `<id>.value`: Giá trị số thực không âm của khoảng cách Euclid đo được.
- **Cách truy xuất:**
  - Dùng làm tham số dựng hình khác: `\FastGeoValue{<id>.value}`.
  - In ra PDF bằng `\FastGeoPrint{<id>.value}` (mặc định tự khôi phục căn thức `surd` nếu có) hoặc `\FastGeoPrint[format=dec, precision=3]{<id>.value}`.

#### 4. Ví dụ Tối giản (MWE)
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
% Khai báo và tính toán trước khung hình để giữ số liệu in dưới hình
\FastGeoPoint{ id = O, coords = {0, 0} }
\FastGeoPoint{ id = A, coords = {-2, 3} }
\FastGeoPoint{ id = B, coords = {4, 1} }
\FastGeoLine{ id = dAB, through = {A, B} }

% Đo khoảng cách từ O đến đường thẳng dAB -> dùng ngay làm bán kính đường tròn tiếp xúc!
\FastGeoMeasureDistance{ id = dOd, from = O, to = dAB }
\FastGeoCircle{ id = CirTan, center = O, radius = \FastGeoValue{dOd.value} }

\begin{fastgeopicture}[scale=0.8]
  \FastGeoDraw[blue]{CirTan}
  \FastGeoDraw{dAB, O, A, B}
  \FastGeoLabel[pos=below left]{O}
  \FastGeoLabel[pos=above]{A, B}
\end{fastgeopicture}

Khoảng cách từ tâm $O$ đến đường thẳng $AB$ là $d(O, AB) = \FastGeoPrint{dOd.value} \approx \FastGeoPrint[format=dec, precision=3]{dOd.value}$.
\end{document}
```

#### 5. Mẹo Kỹ thuật (Pro-Tips)
- **Dựng đường tròn tiếp xúc đường thẳng không cần tìm tiếp điểm trước:** Như ví dụ trên, chỉ cần đo `dOd` từ tâm `O` đến `dAB`, rồi truyền `radius = \FastGeoValue{dOd.value}` vào `\FastGeoCircle` là thu được đường tròn tiếp xúc chính xác tuyệt đối với `dAB`.
- **Kiểm tra hai đối tượng chéo nhau/song song trong 3D:** Vì `from` và `to` hỗ trợ cả điểm và đường trong không gian 3D, bạn có thể áp dụng cùng một cú pháp `\FastGeoMeasureDistance` cho bài toán khoảng cách lớp 11–12.

---

### Lệnh 2: `\FastGeoMeasureAngle` — Đo Góc Theo 3 Điểm, Hai Vector hoặc Hai Đường thẳng

#### 1. Tình huống sử dụng
Giáo viên cần `\FastGeoMeasureAngle` khi:
- Tính số đo góc $\widehat{ABC}$ (tại đỉnh $B$) của một tam giác, tứ giác hoặc góc nội tiếp/góc ở tâm.
- Đo góc hợp bởi **hai vector** (tính chất tích vô hướng) hoặc **hai đường thẳng** (lớp 10–12).
- Dùng góc có hướng `signed = true` (từ $-180^\circ$ đến $+180^\circ$) để tính đúng vị trí góc quét khi cắt hoặc dựng cung `\FastGeoArc`.

#### 2. Cú pháp & Bảng Tham số Khai báo
```latex
\FastGeoMeasureAngle{ id = <tên_góc>, of = {<A>, <B>, <C>}, signed = true|false }
\FastGeoMeasureAngle{ id = <tên_góc>, of = {<obj1>, <obj2>}, signed = true|false }
```

| Tên Key | Kiểu dữ liệu | Mặc định | Bắt buộc? | Giải thích chi tiết cho giáo viên |
|---|---|---|---|---|
| `id` | Tên định danh | — | **Có** | Tên biến lưu giá trị góc đo được. |
| `of` | Danh sách ID | — | **Có** | • Bộ 3 điểm `{A, B, C}`: đo góc $\widehat{ABC}$ với **đỉnh góc nằm ở vị trí giữa (`B`)**.<br>• Cặp 2 đối tượng `{v1, v2}` hoặc `{d1, d2}`: đo góc giữa hai vector hoặc hai đường thẳng. |
| `signed` | Boolean | `false` | Không | • `false`: trả về góc hình học không âm trong $[0^\circ, 180^\circ]$.<br>• `true`: trả về góc định hướng trong $(-180^\circ, 180^\circ]$ (dương khi quay ngược chiều kim đồng hồ từ cạnh đầu sang cạnh sau). |

#### 3. Thuộc tính Đầu ra (Output Fields)
- `<id>.value` (tương đương `<id>.deg`): Số đo góc tính bằng **độ ($^\circ$)**.
- `<id>.rad`: Số đo góc tính bằng **radian**.

**In kết quả ra PDF:** Dùng `\FastGeoPrint[precision=2]{ang.deg}^\circ` hoặc `\FastGeoPrint[format=dec, precision=4]{ang.rad}`.

#### 4. Ví dụ Tối giản (MWE)
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
\FastGeoPoint{ id = A, coords = {1, 3} }
\FastGeoPoint{ id = B, coords = {0, 0} }
\FastGeoPoint{ id = C, coords = {4, 0} }
\FastGeoSegment{ id = BA, from = B, to = A }
\FastGeoSegment{ id = BC, from = B, to = C }

% Đo góc tại đỉnh B (đặt B ở giữa danh sách {A, B, C})
\FastGeoMeasureAngle{ id = angB, of = {A, B, C} }

\begin{fastgeopicture}[scale=0.85]
  \FastGeoDraw{BA, BC, A, B, C}
  \FastGeoDrawAngle[label={$\beta$}]{A, B, C}
  \FastGeoLabel[pos=above]{A}
  \FastGeoLabel[pos=below left]{B}
  \FastGeoLabel[pos=below right]{C}
\end{fastgeopicture}

Số đo góc $\widehat{ABC}$: $\beta = \FastGeoPrint[format=dec, precision=2]{angB.deg}^\circ$
(tương đương $\FastGeoPrint[format=dec, precision=4]{angB.rad}$ rad).
\end{document}
```

#### 5. Mẹo Kỹ thuật (Pro-Tips)
- **Nhớ quy tắc "Đỉnh góc ở giữa":** Muốn đo góc $\widehat{ABC}$ (đỉnh $B$), luôn truyền `of = {A, B, C}`. Rất nhiều người mới nhầm sang `{B, A, C}` khiến hệ thống đo nhầm sang góc tại đỉnh $A$!
- **Xuất góc định hướng sang `\FastGeoArc` hoặc `\FastGeoTransform`:** Khi cần quay một hình đúng một góc bằng $\widehat{ABC}$, dùng `angle = \FastGeoValue{angB.deg}` thay vì tự tính số độ làm tròn.

---

### Lệnh 3: `\FastGeoMeasureArea` — Tính Diện tích Hình học & Diện tích Đại số

#### 1. Tình huống sử dụng
Giáo viên cần `\FastGeoMeasureArea` khi:
- Tính diện tích của tam giác (`Triangle`), tứ giác hoặc đa giác $n$ cạnh bất kỳ (`Polygon`), hình tròn (`Circle`), hoặc hình quạt (`Arc`).
- Tính nhanh diện tích của một miền đa giác phụ mới ghép thành mà chưa kịp đặt thành đối tượng `\FastGeoPolygon`, bằng cách liệt kê trực tiếp danh sách đỉnh `of = {A, D, E, F}`.
- Dùng `signed = true` để kiểm tra chiều quay của các đỉnh đa giác (dương $\Leftrightarrow$ ngược chiều kim đồng hồ).

#### 2. Cú pháp & Bảng Tham số Khai báo
```latex
\FastGeoMeasureArea{ id = <tên_biến>, of = <đối_tượng>, signed = true|false }
\FastGeoMeasureArea{ id = <tên_biến>, of = {<V1>, <V2>, ..., <Vn>}, signed = true|false }
```

| Tên Key | Kiểu dữ liệu | Mặc định | Bắt buộc? | Giải thích chi tiết cho giáo viên |
|---|---|---|---|---|
| `id` | Tên định danh | — | **Có** | Tên biến vô hướng lưu diện tích tính được. |
| `of` | ID Hình hoặc `{V1, V2, ...}` | — | **Có** | Tên một đối tượng (`Triangle`, `Polygon`, `Circle`, `Arc`), hoặc danh sách từ 3 điểm trở lên theo thứ tự vòng quanh đa giác. |
| `signed` | Boolean | `false` | Không | `false`: luôn trả về diện tích hình học $S \ge 0$; `true`: trả về diện tích đại số có dấu (dương nếu các đỉnh đi ngược chiều kim đồng hồ). |

#### 3. Thuộc tính Đầu ra (Output Fields)
- `<id>.value`: Diện tích tính được.

#### 4. Ví dụ Tối giản (MWE)
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
\FastGeoPoint{ id = A, coords = {0, 0} }
\FastGeoPoint{ id = B, coords = {5, 0} }
\FastGeoPoint{ id = C, coords = {4, 3} }
\FastGeoPoint{ id = D, coords = {1, 3} }
\FastGeoPolygon{ id = HinhThang, vertices = {A, B, C, D} }

% Tính diện tích cả hình thang và diện tích tam giác phụ ABC không cần dựng Triangle riêng
\FastGeoMeasureArea{ id = S_all, of = HinhThang }
\FastGeoMeasureArea{ id = S_sub, of = {A, B, C} }

\begin{fastgeopicture}[scale=0.8]
  \FastGeoSegment{ id = diagAC, from = A, to = C }
  \FastGeoDraw[blue!10, fill=blue!5]{HinhThang}
  \FastGeoDraw[dashed, red]{diagAC}
  \FastGeoDraw{A, B, C, D}
  \FastGeoLabel[auto=true]{A, B, C, D}
\end{fastgeopicture}

Diện tích hình thang $ABCD$: $S = \FastGeoPrint{S_all.value}$;
diện tích $\triangle ABC$: $S_{ABC} = \FastGeoPrint{S_sub.value}$.
\end{document}
```

#### 5. Mẹo Kỹ thuật (Pro-Tips)
- **Đo nhanh diện tích miền phụ bằng danh sách đỉnh `of = {P1, P2, P3, P4}`:** Khi muốn biết diện tích của tứ giác giao cắt ở giữa bài toán mà không muốn làm rối hình bằng một đa giác mới, hãy truyền thẳng tên 4 điểm đỉnh theo vòng chu vi vào `\FastGeoMeasureArea`.

---

### Lệnh 4: `\FastGeoValue` & `\FastGeoPrint` — Truy xuất Số thuần túy & In Kết quả Chuẩn Sách Giáo Khoa

#### 1. Tình huống sử dụng
Cặp lệnh này giải quyết hai nhu cầu hoàn toàn tách biệt nhưng bổ trợ lẫn nhau:
- **`\FastGeoValue{ <id>.<trường> }`:** Dùng để **truyền dữ liệu vào bên trong tham số của một lệnh khác** (vd truyền `radius = \FastGeoValue{d.value}`, `coords = {\FastGeoValue{Cir.cx}, \FastGeoValue{Cir.cy}}`). Nó chỉ nhả ra số thô (vd `2.82842712474619`), tuyệt đối không chèn ký hiệu toán học LaTeX như `\frac` hay `\sqrt` gây lỗi tính toán!
- **`\FastGeoPrint[...]{ <id>.<trường> }`:** Dùng để **in đẹp ra văn bản PDF** cho học sinh và người chấm thi đọc (tự động khôi phục phân số tối giản $\frac{5}{2}$ hoặc căn thức chính xác $\frac{3\sqrt{2}}{2}$, hoặc làm tròn thập phân theo số chữ số tùy chọn).

#### 2. Cú pháp & Bảng Tham số Khai báo
```latex
\FastGeoValue{ <id>.<trường> }
\FastGeoPrint[ format = surd|frac|dec|raw, precision = <n> ]{ <id>.<trường> }
```

| Tên Key (`\FastGeoPrint`) | Kiểu dữ liệu | Mặc định | Bắt buộc? | Giải thích chi tiết cho giáo viên |
|---|---|---|---|---|
| `format` | Từ khóa | `surd` | Không | Kiểu định dạng hiển thị chuỗi kết quả:<br>• `surd`: Khôi phục căn thức chính xác (vd $\frac{\sqrt{2}}{2}, 3\sqrt{5}$) hoặc phân số tối giản; nếu là số vô tỉ khác thì tự làm tròn thập phân.<br>• `frac`: Chỉ quy về phân số hữu tỉ $p/q$.<br>• `dec`: Làm tròn số thập phân theo `precision`.<br>• `raw`: Xuất nguyên vẹn độ chính xác đầy đủ của động cơ tính toán. |
| `precision` | Số nguyên | `4` | Không | Số chữ số sau dấu phẩy khi `format = dec` (hoặc khi `surd` dự phòng cho số thập phân). |

#### 3. Thuộc tính Đầu ra (Output Fields)
Hai lệnh này không tạo đối tượng mới mà **xuất trực tiếp nội dung** tại vị trí đặt lệnh:
- `\FastGeoValue{...}` $\to$ chuỗi số thực chuẩn (dùng trong tham số key).
- `\FastGeoPrint[...]{...}` $\to$ chuỗi toán học LaTeX sạch đẹp (đặt bên trong cặp `$ ... $` khi in căn thức/phân số).

#### 4. Ví dụ Tối giản (MWE)
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
% Tạo 2 điểm có khoảng cách đúng bằng sqrt(8) = 2*sqrt(2)
\FastGeoPoint{ id = A, coords = {0, 0} }
\FastGeoPoint{ id = B, coords = {2, 2} }
\FastGeoMeasureDistance{ id = dAB, from = A, to = B }

% Dùng \FastGeoValue truyền số đo thô làm bán kính dựng đường tròn tâm A đi qua B
\FastGeoCircle{ id = CirA, center = A, radius = \FastGeoValue{dAB.value} }

\begin{fastgeopicture}[scale=0.65]
  \FastGeoSegment{ id = AB, from = A, to = B }
  \FastGeoDraw[blue]{CirA}
  \FastGeoDraw{AB, A, B}
  \FastGeoLabel[pos=below left]{A}
  \FastGeoLabel[pos=above right]{B}
\end{fastgeopicture}

So sánh các chế độ hiển thị của \texttt{\textbackslash FastGeoPrint} cho bán kính $R = AB$:
\begin{itemize}
  \item Dạng căn thức (\texttt{surd}): $R = \FastGeoPrint[format=surd]{dAB.value}$
  \item Dạng thập phân 2 chữ số (\texttt{dec}): $R \approx \FastGeoPrint[format=dec, precision=2]{dAB.value}$
  \item Dạng thô đầy đủ (\texttt{raw}): $R = \FastGeoPrint[format=raw]{dAB.value}$
\end{itemize}
\end{document}
```

#### 5. Mẹo Kỹ thuật (Pro-Tips)
- **Không bao giờ đưa `\FastGeoPrint` vào bên trong `radius =` hay `coords =`:** Vì `\FastGeoPrint` tạo ra lệnh `\frac{...}{...}` hoặc `\sqrt{...}`, nếu nhét vào trong `radius=` sẽ gây lỗi! Hãy nhớ quy tắc vàng: **Tính toán dùng `\FastGeoValue`, In ấn dùng `\FastGeoPrint`**.
- **Đặt `\FastGeoPrint` trong chế độ toán `$ ... $`:** Khi dùng `format = surd` hoặc `frac`, kết quả có thể chứa `\frac` hoặc `\sqrt`, nên hãy luôn viết `$\FastGeoPrint{...}$` thay vì viết trần ngoài văn bản thường.

---

## Phần 3: Bài toán Thực tế Hoàn chỉnh (End-to-End Geometry Recipes)

### Bài toán 1: Bảng Đáp án Đề thi Tự động cho Tam giác, Tiếp điểm Nội tiếp & Bán kính Ngoại tiếp (Ôn thi Lớp 10)
> **Đề bài:** Cho tam giác $ABC$ với $A(0;\, 4)$, $B(-3;\, 0)$, $C(5;\, 0)$. Đường tròn nội tiếp $(I)$ tiếp xúc với cạnh $BC$ tại $D$.
> 1. Dựng tam giác $ABC$, tâm nội tiếp $I$, tâm ngoại tiếp $O$, hai đường tròn $(O), (I)$ và tiếp điểm $D$.
> 2. Sử dụng trọn bộ Nhóm 5 để tự động tính và in dưới dạng bảng chuẩn đề thi: độ dài $AB, AC$, chiều cao $h_a$, khoảng cách hai tâm $OI$, độ dài đoạn tiếp tuyến $BD$, góc $\widehat{BAC}$, diện tích $\triangle ABC$ và diện tích hình tròn nội tiếp $(I)$.

```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
\FastGeoSpace{ dim = 2, theme = textbook, on-error = warn }

% BƯỚC 1: Khởi tạo & dựng hình trước fastgeopicture để giữ kết quả đo in bên dưới
\FastGeoPoint{ id = A, coords = {0, 4} }
\FastGeoPoint{ id = B, coords = {-3, 0} }
\FastGeoPoint{ id = C, coords = {5, 0} }

\FastGeoTriangle{
  id       = TriABC,
  vertices = {A, B, C},
  centers  = { circumcenter = O, incenter = I },
  circles  = { circumcircle = CirO, incircle = CirI }
}

% Tìm tiếp điểm D của đường tròn nội tiếp trên BC (hạ vuông góc từ I xuống BC)
\FastGeoLine{ id = dBC, through = {B, C} }
\FastGeoLine{ id = pID, point = I, perp = dBC }
\FastGeoIntersection{ id = D, of = {dBC, pID} }

% BƯỚC 2: Chạy chuỗi lệnh đo lường (Nhóm 5) trực tiếp trên các id đã tạo
\FastGeoMeasureDistance{ id = lenAB, from = A, to = B }
\FastGeoMeasureDistance{ id = lenAC, from = A, to = C }
\FastGeoMeasureDistance{ id = distAd, from = A, to = dBC }
\FastGeoMeasureDistance{ id = distOI, from = O, to = I }
\FastGeoMeasureDistance{ id = lenBD,  from = B, to = D }
\FastGeoMeasureAngle{ id = angA, of = {B, A, C} }
\FastGeoMeasureArea{ id = S_tri, of = TriABC }
\FastGeoMeasureArea{ id = S_cirI, of = CirI }

\begin{fastgeopicture}[scale=0.68]
  \FastGeoSegment{ id = segID, from = I, to = D }
  \FastGeoSegment{ id = segOI, from = O, to = I }

  % BƯỚC 3: Vẽ một chạm toàn bộ hình (Nhóm 7)
  \FastGeoDraw[blue!10, fill=blue!5]{TriABC}
  \FastGeoDraw[gray!65]{CirO}
  \FastGeoDraw[teal, thick]{CirI}
  \FastGeoDraw[dashed, red]{segID, segOI}
  \FastGeoDraw{A, B, C, O, I, D}
  \FastGeoDrawAngle[right]{I, D, C}
  \FastGeoDrawAngle[label={$\widehat{A}$}]{B, A, C}
  \FastGeoLabel[auto=true]{A, B, C}
  \FastGeoLabel[pos=below]{D}
  \FastGeoLabel[pos=above right]{O, I}
\end{fastgeopicture}

\medskip
\noindent\textbf{Bảng đáp án kiểm định tự động (xuất bằng \texttt{\textbackslash FastGeoPrint}):}
\begin{itemize}
  \item Cạnh $AB = \FastGeoPrint{lenAB.value}$, cạnh $AC = \FastGeoPrint[format=surd]{lenAC.value}$,
        chiều cao $h_a = \FastGeoPrint{distAd.value}$.
  \item Đoạn tiếp tuyến $BD = \FastGeoPrint[format=dec, precision=3]{lenBD.value}$,
        khoảng cách hai tâm $OI = \FastGeoPrint[format=dec, precision=4]{distOI.value}$.
  \item Góc $\widehat{BAC} = \FastGeoPrint[format=dec, precision=2]{angA.deg}^\circ$
        ($\approx \FastGeoPrint[format=dec, precision=4]{angA.rad}$ rad).
  \item Diện tích $\triangle ABC$: $S = \FastGeoPrint{S_tri.value}$;
        diện tích hình tròn nội tiếp: $S_{(I)} \approx \FastGeoPrint[format=dec, precision=3]{S_cirI.value}$.
\end{itemize}
\end{document}
```

---

### Bài toán 2: Vòng lặp Dữ liệu Khép kín — Dùng Kết quả Đo để Dựng Đường tròn Tiếp xúc & Tính Diện tích Ghép
> **Đề bài:** Cho hai điểm $A(1;\, 1)$, $B(4;\, 3)$ và đường thẳng $d$ đi qua hai điểm $M(0;\, 6)$ và $N(6;\, 3)$.
> 1. Đo khoảng cách từ $A$ đến đường thẳng $d$, rồi **dùng chính khoảng cách đó** làm bán kính dựng đường tròn tâm $A$ tiếp xúc với $d$ tại tiếp điểm $H$.
> 2. Dựng điểm $P$ đối xứng với $B$ qua đường thẳng $d$, nối tứ giác $ABHP$ và tính diện tích phần tứ giác đó cùng góc hợp bởi $AB$ và $d$.

```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
\FastGeoSpace{ dim = 2, theme = exam, on-error = warn }

% BƯỚC 1: Khởi tạo điểm gốc và đường thẳng d (Nhóm 1 & Nhóm 2)
\FastGeoPoint{ id = A, coords = {1, 1} }
\FastGeoPoint{ id = B, coords = {4, 3} }
\FastGeoPoint{ id = M, coords = {0, 6} }
\FastGeoPoint{ id = N, coords = {6, 3} }
\FastGeoLine{ id = d, through = {M, N} }
\FastGeoLine{ id = dAB, through = {A, B} }

% BƯỚC 2: Đo khoảng cách R = d(A, d) (Nhóm 5) -> dùng \FastGeoValue truyền ngược vào \FastGeoCircle!
\FastGeoMeasureDistance{ id = distAd, from = A, to = d }
\FastGeoCircle{ id = CirA, center = A, radius = \FastGeoValue{distAd.value} }

% BƯỚC 3: Tìm tiếp điểm H bằng đường vuông góc hạ từ A xuống d (Nhóm 2 + Nhóm 4)
\FastGeoLine{ id = pAH, point = A, perp = d }
\FastGeoIntersection{ id = H, of = {d, pAH} }

% BƯỚC 4: Lấy P đối xứng với B qua đường thẳng d (Nhóm 6)
\FastGeoTransform{ id = P, of = B, type = reflect-axis, axis = d }

% BƯỚC 5: Đo góc giữa dAB và d, và đo diện tích tứ giác {A, B, P, H} (Nhóm 5)
\FastGeoMeasureAngle{ id = angABd, of = {dAB, d} }
\FastGeoMeasureArea{ id = S_quad, of = {A, B, P, H} }

\begin{fastgeopicture}[scale=0.68]
  \FastGeoSegment{ id = segAH, from = A, to = H }
  \FastGeoSegment{ id = segAB, from = A, to = B }
  \FastGeoPolygon{ id = Quad, vertices = {A, B, P, H} }

  \FastGeoDraw[blue!12, fill=blue!6]{Quad}
  \FastGeoDraw[teal]{CirA}
  \FastGeoDraw[thick]{d}
  \FastGeoDraw[dashed, red]{segAH}
  \FastGeoDraw{segAB, A, B, M, N, H, P}
  \FastGeoDrawAngle[right]{A, H, N}
  \FastGeoLabel[pos=below left]{A}
  \FastGeoLabel[pos=below right]{B, N}
  \FastGeoLabel[pos=above left]{M}
  \FastGeoLabel[pos=above right]{H, P}
\end{fastgeopicture}

\medskip
\noindent\textbf{Kết luận & Kiểm định tự động:}
\begin{itemize}
  \item Bán kính đường tròn tiếp xúc: $R = d(A, d) = \FastGeoPrint{distAd.value}$ (kiểm tra tiếp xúc:
    \FastGeoRelation{ type = tangent, of = {d, CirA} }{\textbf{Tiếp xúc chuẩn xác!}}{Chưa tiếp xúc.}).
  \item Góc giữa hai đường thẳng $AB$ và $d$: $\varphi = \FastGeoPrint[format=dec, precision=2]{angABd.deg}^\circ$.
  \item Diện tích tứ giác $ABPH$: $S_{ABPH} = \FastGeoPrint[format=dec, precision=3]{S_quad.value}$.
\end{itemize}
\end{document}
```

---

## Phần 4: Cẩm nang Gỡ rối & Bắt bệnh (Troubleshooting)

| STT | Lỗi / Triệu chứng thường gặp | Nguyên nhân gốc rễ | Cách khắc phục chuẩn xác |
|---|---|---|---|
| **1** | Đặt `\FastGeoPrint{S_tri.value}` bên dưới `\end{fastgeopicture}` nhưng kết quả in ra là `nan` hoặc báo biến không tồn tại. | Lệnh đo `\FastGeoMeasureArea{ id = S_tri, ... }` được viết **bên trong** `fastgeopicture`, nên biến `S_tri` đã bị tự động thu hồi bộ nhớ ngay tại `\end{fastgeopicture}`. | Đưa phần khai báo dữ liệu & đo lường ra **trước** `\begin{fastgeopicture}`, hoặc chỉ dùng `\FastGeoPrint` ở ngay phần chú thích bên trong môi trường trước `\end{fastgeopicture}`. |
| **2** | Khi truyền kết quả vào `radius = \FastGeoPrint{dAB.value}` thì LaTeX báo lỗi toán học hoặc đứng máy biên dịch. | Dùng nhầm `\FastGeoPrint` (vốn xuất chuỗi LaTeX như `\sqrt{2}` hoặc `\frac{3}{2}`) vào vị trí tham số số học. | Luôn dùng `\FastGeoValue{dAB.value}` bên trong các tham số key (`radius=`, `angle=`, `coords=`), và chỉ dùng `\FastGeoPrint` để hiển thị chữ ra trang PDF. |
| **3** | Kết quả góc đo bằng `\FastGeoMeasureAngle{ of = {A, B, C} }` ra một góc khác hẳn với góc dự kiến trong đề bài. | Truyền sai vị trí điểm đỉnh trong bộ 3 điểm: trong `of = {A, B, C}`, đỉnh góc luôn là điểm **nằm ở giữa (`B`)**, không phải điểm đầu tiên (`A`). | Kiểm tra lại thứ tự truyền điểm: để đo góc $\widehat{BAC}$ (đỉnh tại $A$), phải viết `of = {B, A, C}`. |
| **4** | In kết quả `\FastGeoPrint{T.R}` ngoài văn bản nhưng biên dịch báo `Missing $ inserted` khi gặp kết quả căn thức/phân số. | Khi `format = surd` (mặc định) hoặc `frac` khôi phục thành công căn thức (vd `\frac{5\sqrt{2}}{2}`), chuỗi đầu ra chứa ký hiệu toán học nhưng người dùng quên đặt trong cặp `$ ... $`. | Bọc `\FastGeoPrint` trong chế độ toán học: `$R = \FastGeoPrint{T.R}$`. |
| **5** | Kết quả diện tích `\FastGeoMeasureArea` trả về số âm hoặc nhỏ hơn diện tích thật rất nhiều. | Truyền tham số `signed = true` khi thứ tự đỉnh đi thuận chiều kim đồng hồ (sinh dấu âm), hoặc danh sách đỉnh trong `of = {A, B, C, D}` bị xoắn chéo nhau. | Để mặc định `signed = false` khi cần diện tích hình học dương, và kiểm tra lại thứ tự các đỉnh đi liên tiếp một vòng quanh chu vi đa giác. |

---

## Phần 5: Bảng Tra Cứu Nhanh Cuối Bài (Quick Cheat Sheet)

| Tác vụ đo lường & hiển thị | Đoạn mã Copy-Paste chuẩn | Trường đầu ra / Kết quả |
|---|---|---|
| Đo khoảng cách giữa hai điểm $A, B$ | `\FastGeoMeasureDistance{ id = dAB, from = A, to = B }` | `dAB.value` |
| Đo khoảng cách từ điểm $M$ đến đường $d$ | `\FastGeoMeasureDistance{ id = distMd, from = M, to = d }` | `distMd.value` |
| Đo góc $\widehat{ABC}$ (đỉnh ở giữa là $B$) | `\FastGeoMeasureAngle{ id = angB, of = {A, B, C} }` | `angB.value` (`angB.deg`), `angB.rad` |
| Đo góc định hướng $(-180^\circ, 180^\circ]$ | `\FastGeoMeasureAngle{ id = angS, of = {A, B, C}, signed = true }` | `angS.deg`, `angS.rad` |
| Đo góc giữa hai đường thẳng hoặc hai vector | `\FastGeoMeasureAngle{ id = angL, of = {d1, d2} }` | `angL.deg`, `angL.rad` |
| Tính diện tích tam giác / đa giác / đường tròn / quạt | `\FastGeoMeasureArea{ id = S, of = TriABC }` | `S.value` |
| Tính diện tích nhanh từ danh sách đỉnh | `\FastGeoMeasureArea{ id = S_sub, of = {A, D, E, F} }` | `S_sub.value` |
| Đọc số thực thô để truyền tiếp cho lệnh dựng khác | `radius = \FastGeoValue{distMd.value}` | Chuỗi số thực thuần |
| In căn thức / phân số chính xác chuẩn SGK | `$\FastGeoPrint[format=surd]{dAB.value}$` | VD: $\frac{5\sqrt{2}}{2}$ |
| In số thập phân làm tròn $k$ chữ số | `$\FastGeoPrint[format=dec, precision=2]{angB.deg}^\circ$` | VD: `53.13^\circ` |
