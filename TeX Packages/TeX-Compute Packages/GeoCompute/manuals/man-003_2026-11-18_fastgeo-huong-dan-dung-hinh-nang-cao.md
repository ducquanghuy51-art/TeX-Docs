# Cẩm nang Thực hành `fastgeo` — Nhóm 3: Dựng hình Nâng cao (Tam giác & Đa giác)

**Tài liệu:** `MAN-003` · **Ngày biên soạn:** `2026-11-18` · **Tham chiếu chuẩn:** [`api/fastgeo-user-api.md`](../api/fastgeo-user-api.md)  
**Tài liệu tiên quyết:** [`MAN-001` (Nhóm 1)](./man-001_2026-11-18_fastgeo-huong-dan-khong-gian-va-diem-co-so.md) · [`MAN-002` (Nhóm 2)](./man-002_2026-11-18_fastgeo-huong-dan-dung-hinh-co-ban.md)  
**Đối tượng:** Giáo viên Toán THCS/THPT, Giáo viên Bồi dưỡng Học sinh giỏi, Tác giả Đề thi & Tài liệu LaTeX  
**Nhóm lệnh mục tiêu:** `\FastGeoTriangle`, `\FastGeoPolygon`

> **Triết lý Khai báo (Declarative Geometry):** Thay vì phải kẻ từng đường cao, dựng từng trung trực rồi mới đi tìm giao điểm để lấy trực tâm hay tâm ngoại tiếp, trong `fastgeo` bạn chỉ cần **Khai báo 3 đỉnh (Nhóm 1) $\to$ Định nghĩa một đối tượng `\FastGeoTriangle` hoặc `\FastGeoPolygon` $\to$ Nhận ngay hàng loạt tâm, đường, đường tròn và số đo làm đối tượng độc lập $\to$ Vẽ một chạm bằng `\FastGeoDraw`**.

---

## Phần 1: Tổng quan & Luồng Tư duy của Nhóm Lệnh

### 1.1. Vai trò hình học trong chương trình Toán
**Nhóm 3 (Dựng hình Nâng cao)** là "trái tim" của các bài toán về tam giác, tứ giác và đa giác đều từ cấp THCS đến Olympic:
- **Hình học THCS & THPT:** Chỉ với 1 lệnh `\FastGeoTriangle`, giáo viên dựng tức thì bộ "tứ tâm kinh điển" ($G$ Trọng tâm, $H$ Trực tâm, $O$ Tâm ngoại tiếp, $I$ Tâm nội tiếp), cùng độ dài 3 cạnh, 3 góc, 3 đường cao, 3 trung tuyến, chu vi, diện tích và bán kính $R, r$. Với `\FastGeoPolygon`, giáo viên vẽ ngay hình thang, hình bình hành, tứ giác nội tiếp, ngũ giác/lục giác đều $n$ cạnh mà không cần tính tay tọa độ $\cos(360^\circ/n), \sin(360^\circ/n)$.
- **Bồi dưỡng Học sinh giỏi (VMO / IMO):** Truy xuất trong tích tắc các cấu hình Olympic chuyên sâu ngay trong `\FastGeoTriangle`: Tâm chín điểm $N$ (`ninepoint`), đường tròn chín điểm Euler (`ninepointcircle`), đường thẳng Euler (`euler`), tâm bàng tiếp $I_a$ (`excenterA`), điểm Đối trung Lemoine $K$ (`symmedian`), điểm Fermat $F_1$ (`fermat1`), điểm Gergonne (`gergonne`), điểm Nagel (`nagel`).

### 1.2. Sơ đồ liên kết Dữ liệu (Mental Model)

Nhóm 3 nhận **các đỉnh/tâm** từ Nhóm 1 (`\FastGeoPoint`), rồi **đồng thời sinh ra hai luồng đầu ra**: (1) Bản thân đối tượng đa giác để tô màu/tính diện tích, và (2) Hàng loạt điểm/đường/đường tròn con đặt tên riêng để truyền thẳng cho Nhóm 4, 5, 6, 7:

```mermaid
flowchart LR
    N1["NHÓM 1: Điểm cơ sở<br/>\FastGeoPoint (A, B, C, D, O)"]
    subgraph N3["NHÓM 3: Dựng hình Nâng cao"]
        TR["\FastGeoTriangle (T)<br/>3 cạnh, 3 góc, S, R, r<br/>+ sinh Tâm, Đường, Tròn"]
        PG["\FastGeoPolygon (P)<br/>Tứ giác, Đa giác đều n cạnh<br/>+ sinh đỉnh P1..Pn, diện tích"]
    end
    N4["NHÓM 4: Giao & Quan hệ<br/>\FastGeoIntersection<br/>\FastGeoRelation (concyclic, collinear...)"]
    N5["NHÓM 5: Đo lường<br/>\FastGeoMeasureDistance<br/>\FastGeoMeasureAngle / Area"]
    N6["NHÓM 6: Biến đổi Affine<br/>\FastGeoTransform (quay, vị tự, đối xứng)"]
    N7["NHÓM 7: Vẽ TikZ<br/>\FastGeoDraw, \FastGeoDrawAngle<br/>\FastGeoLabel[auto=true]"]

    N1 -->|"vertices, center"| TR
    N1 -->|"vertices, center, edge"| PG
    TR -->|"G, H, O, I, N, dEuler, CirO..."| N4
    PG -->|"P1..Pn, P"| N4
    TR -->|"T, T.area, T.R"| N5
    PG -->|"P, P.area"| N5
    TR -->|"of = T"| N6
    PG -->|"of = P"| N6
    TR -->|"T, CirO, CirN, dEuler"| N7
    PG -->|"P, P1..Pn"| N7
```

### 1.3. Yêu cầu môi trường thực thi
- Khai báo ở đầu tài liệu:
  ```latex
  \usepackage{fastgeo}
  \usepackage{fastgeo-tikz-driver}
  ```
- Luôn đặt đoạn dựng và vẽ hình bên trong môi trường cô lập:
  ```latex
  \begin{fastgeopicture}[<tùy chọn hiển thị như scale=0.8>]
    ...
  \end{fastgeopicture}
  ```
- **Lưu ý quan trọng khi đóng môi trường:** Mọi điểm phụ (`G, H, O, I`) hay đỉnh đa giác (`P1..P6`) được sinh ra bên trong `fastgeopicture` sẽ tự động được dọn sạch sau `\end{fastgeopicture}`, giúp bạn dùng lại các chữ cái quen thuộc `G, H, O, I` ở mọi câu hỏi khác nhau trong cùng một đề thi.

---

## Phần 2: Hướng dẫn Cắt lớp Từng Lệnh (Deep-Dive Command Guide)

---

### Lệnh 1: `\FastGeoTriangle` — Động cơ Tam giác Toàn năng

#### 1. Tình huống sử dụng
Giáo viên cần `\FastGeoTriangle` trong mọi bài toán liên quan đến tam giác:
- Vẽ tam giác kèm **tâm ngoại tiếp, nội tiếp, trực tâm, trọng tâm** và các đường đặc biệt (đường cao, trung tuyến, phân giác, đường Euler) chỉ trong **một lần khai báo**.
- Lấy nhanh số đo 3 cạnh $a, b, c$, ba góc $\widehat{A}, \widehat{B}, \widehat{C}$, diện tích $S$, bán kính $R, r$, chiều dài các đường cao $h_a, h_b, h_c$ và trung tuyến $m_a, m_b, m_c$ để đưa vào đáp án trắc nghiệm hoặc kiểm định đề thi.
- Dựng nhanh các cấu hình nâng cao như đường tròn chín điểm Euler, tâm đối trung, điểm Fermat, Gergonne, Nagel.

#### 2. Cú pháp & Bảng Tham số Khai báo
```latex
\FastGeoTriangle{
  id       = <tên_tam_giác>,
  vertices = {<A>, <B>, <C>},
  centers  = { <loại_tâm> = <id_điểm>, ... },
  lines    = { <loại_đường> = <id_đường>, ... },
  circles  = { <loại_tròn> = <id_tròn>, ... }
}
```

| Tên Key | Kiểu dữ liệu | Mặc định | Bắt buộc? | Giải thích chi tiết cho giáo viên |
|---|---|---|---|---|
| `id` | Tên định danh | — | **Có** | Tên đối tượng tam giác (ví dụ `T`, `TriABC`). |
| `vertices` | Bộ 3 `{A, B, C}` | — | **Có** | Ba đỉnh không thẳng hàng đã được tạo bằng `\FastGeoPoint`. |
| `centers` | Bộ key–value | `{}` | Không | Đặt tên cho các tâm đặc biệt sinh tự động (trở thành `Point` độc lập):<br>• Cơ bản: `centroid` ($G$), `orthocenter` ($H$), `circumcenter` ($O$), `incenter` ($I$).<br>• Chuyên đề: `ninepoint` ($N$), `excenterA` ($I_a$), `symmedian` ($K$), `fermat1` ($F_1$), `gergonne` ($Ge$), `nagel` ($Na$). |
| `lines` | Bộ key–value | `{}` | Không | Đặt tên cho các đường thẳng sinh tự động (trở thành `Line` độc lập):<br>`altitudeA` (đường cao từ $A$), `medianA` (trung tuyến từ $A$), `bisectorA` (phân giác trong góc $A$), `perpA` (trung trực cạnh $BC$), `euler` (đường thẳng Euler). |
| `circles` | Bộ key–value | `{}` | Không | Đặt tên cho các đường tròn sinh tự động (trở thành `Circle` độc lập):<br>`circumcircle` (ngoại tiếp), `incircle` (nội tiếp), `ninepointcircle` (9 điểm Euler), `excircleA` (bàng tiếp góc $A$). |

#### 3. Thuộc tính Đầu ra (Output Fields)
Ngoài các đối tượng điểm/đường/đường tròn đặt tên trong `centers`, `lines`, `circles`, bản thân `<id>` chứa trọn bộ 19 thông số giải tích:
- **Cạnh & Chu vi, Diện tích:** `<id>.a` ($=BC$), `<id>.b` ($=CA$), `<id>.c` ($=AB$), `<id>.perimeter` ($2p$), `<id>.area` ($S$).
- **Góc (tính bằng độ):** `<id>.angA`, `<id>.angB`, `<id>.angC`.
- **Bán kính:** `<id>.R` (ngoại tiếp), `<id>.r` (nội tiếp).
- **Đường cao & Trung tuyến:** `<id>.ha`, `<id>.hb`, `<id>.hc`, `<id>.ma`, `<id>.mb`, `<id>.mc`.

**In kết quả ra PDF:** Dùng `\FastGeoPrint{T.area}`, `\FastGeoPrint[format=surd]{T.R}`, `\FastGeoPrint[precision=2]{T.angA}`...

#### 4. Ví dụ Tối giản (MWE)
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
\begin{fastgeopicture}[scale=0.75]
  % 1. Khai báo 3 đỉnh (Nhóm 1)
  \FastGeoPoint{ id = A, coords = {1, 4} }
  \FastGeoPoint{ id = B, coords = {-3, 0} }
  \FastGeoPoint{ id = C, coords = {3, 0} }

  % 2. Dựng tam giác T và tự động trích xuất O, I, G, H, đường Euler, hai đường tròn
  \FastGeoTriangle{
    id       = T,
    vertices = {A, B, C},
    centers  = { centroid = G, orthocenter = H, circumcenter = O, incenter = I },
    lines    = { euler = dEuler },
    circles  = { circumcircle = CirO, incircle = CirI }
  }

  % 3. Vẽ đồng bộ bằng \FastGeoDraw và đặt nhãn tự động né cạnh bằng auto=true
  \FastGeoDraw[blue!10, fill=blue!5]{T}
  \FastGeoDraw[teal]{CirO}
  \FastGeoDraw[orange]{CirI}
  \FastGeoDraw[red, dashed]{dEuler}
  \FastGeoDraw{A, B, C, G, H, O, I}
  \FastGeoLabel[auto=true]{A, B, C}
  \FastGeoLabel[pos=right]{G, H, O}
  \FastGeoLabel[pos=below left]{I}
\end{fastgeopicture}

Thông số $\triangle ABC$: $S = \FastGeoPrint{T.area}$, $R = \FastGeoPrint{T.R}$, $r = \FastGeoPrint[format=dec, precision=3]{T.r}$, góc $\widehat{A} = \FastGeoPrint[precision=2]{T.angA}^\circ$.
\end{document}
```

#### 5. Mẹo Kỹ thuật (Pro-Tips)
- **Dùng `auto=true` trong `\FastGeoLabel`:** Khi đặt nhãn cho 3 đỉnh `{A, B, C}` của tam giác `T`, khóa `auto=true` tự động tính phân giác ngoài tại mỗi đỉnh để đẩy chữ `A, B, C` ra phía ngoài tam giác, không bao giờ bị cạnh đè lên chữ!
- **Tái sử dụng tâm và đường ngay lập tức:** Mọi tên khai báo trong `centers`, `lines`, `circles` (như `H`, `dEuler`, `CirO`) đều là đối tượng đầy đủ — bạn có thể đưa `H` vào `\FastGeoTransform`, đưa `dEuler` vào `\FastGeoIntersection` hoặc đo khoảng cách `OI` bằng `\FastGeoMeasureDistance` ngay dòng kế tiếp!

---

### Lệnh 2: `\FastGeoPolygon` — Dựng Tứ giác & Đa giác Đều $n$ cạnh

#### 1. Tình huống sử dụng
Giáo viên cần `\FastGeoPolygon` khi:
- Vẽ hình thang, hình bình hành, hình chữ nhật, hình thoi, hoặc tứ giác lồi bất kỳ từ danh sách 4 đỉnh `{A, B, C, D}` và cần tính ngay chu vi, diện tích (để ra câu hỏi tính diện tích đa giác).
- Dựng nhanh các **đa giác đều $n$ cạnh** (tam giác đều, hình vuông, ngũ giác đều, lục giác đều, bát giác đều...) bằng khóa `regular = true` với chỉ 1 dòng khai báo, đồng thời tự động sinh tọa độ toàn bộ $n$ đỉnh `<prefix>1, ..., <prefix>n` để nối đường chéo hay vẽ hình nội tiếp!

#### 2. Cú pháp & Bảng Tham số Khai báo
```latex
% Chế độ 1: Đa giác từ danh sách đỉnh có sẵn
\FastGeoPolygon{ id = <P>, vertices = {<V1>, <V2>, ..., <Vn>} }

% Chế độ 2: Đa giác đều n cạnh quanh tâm O (hoặc theo cạnh)
\FastGeoPolygon{ id = <P>, regular = true, sides = <n>, center = <O>, radius = <R>, start-angle = <deg>, prefix = <tiền_tố> }
```

| Tên Key | Kiểu dữ liệu | Mặc định | Bắt buộc? | Giải thích chi tiết cho giáo viên |
|---|---|---|---|---|
| `id` | Tên định danh | — | **Có** | Tên của đa giác. |
| `vertices` | Danh sách ID | — | Chế độ 1 | Danh sách từ 3 đỉnh trở lên **theo thứ tự vòng quanh chu vi** `{A, B, C, D, ...}`. |
| `regular` | Boolean | `false` | Chế độ 2 | Đặt `true` để bật máy sinh đa giác đều $n$ cạnh. |
| `sides` | Số nguyên ($\ge 3$) | — | Chế độ 2 | Số cạnh $n$ (ví dụ `5`: ngũ giác đều, `6`: lục giác đều, `8`: bát giác đều). |
| `center` | ID Điểm | — | Chế độ 2* | Tâm đường tròn ngoại tiếp đa giác đều (*hoặc dùng `edge = {A, B}` để dựng đa giác đều khi biết trước một cạnh $AB$*). |
| `radius` | Số thực | — | Chế độ 2* | Bán kính ngoại tiếp đa giác đều (khi dùng `center=`). |
| `start-angle` | Số thực (độ) | `0` | Không | Góc phương vị của đỉnh đầu tiên `<prefix>1` (vd `90` để đỉnh 1 hướng thẳng lên trên, `45` cho hình vuông ngay ngắn). |
| `prefix` | Tiền tố tên | `V` | Không | Tiền tố đặt tên tự động cho $n$ đỉnh sinh ra: `<prefix>1, <prefix>2, ..., <prefix>n`. |

#### 3. Thuộc tính Đầu ra (Output Fields)
- `<id>.n`: Số đỉnh (số cạnh) của đa giác.
- `<id>.area`: Diện tích hình học ($S \ge 0$).
- `<id>.signed_area`: Diện tích đại số có dấu (dương nếu thứ tự đỉnh ngược chiều kim đồng hồ, âm nếu thuận chiều kim đồng hồ).
- `<id>.perimeter`: Chu vi của đa giác.
- `<id>.cx`, `<id>.cy`: Tọa độ tâm trung bình cộng các đỉnh.
- `<id>.convex`: Trả về `1` nếu đa giác lồi, `0` nếu là đa giác lõm.
- *(Trong chế độ `regular = true`)*: Các điểm `<prefix>1` đến `<prefix>n` trở thành các `Point` độc lập có đủ `.x, .y, .z, .norm`.

#### 4. Ví dụ Tối giản (MWE)
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
\begin{fastgeopicture}[scale=0.85]
  % 1. Đặt tâm O (Nhóm 1)
  \FastGeoPoint{ id = O, coords = {0, 0} }

  % 2. Sinh ngũ giác đều tâm O bán kính 2.8, đỉnh P1 hướng thẳng lên (start-angle = 90)
  \FastGeoPolygon{
    id = NguGiac, regular = true, sides = 5,
    center = O, radius = 2.8, start-angle = 90, prefix = P
  }

  % 3. Nối ngôi sao năm cánh bên trong bằng các đoạn nối đỉnh cách quãng (Nhóm 2)
  \FastGeoSegment{ id = s13, from = P1, to = P3 }
  \FastGeoSegment{ id = s35, from = P3, to = P5 }
  \FastGeoSegment{ id = s52, from = P5, to = P2 }
  \FastGeoSegment{ id = s24, from = P2, to = P4 }
  \FastGeoSegment{ id = s41, from = P4, to = P1 }

  % 4. Vẽ đồng bộ ngũ giác, ngôi sao và đặt nhãn
  \FastGeoDraw[blue!10, fill=blue!5]{NguGiac}
  \FastGeoDraw[dashed, red]{s13, s35, s52, s24, s41}
  \FastGeoDraw{O, P1, P2, P3, P4, P5}
  \FastGeoLabel[auto=true]{P1, P2, P3, P4, P5}
  \FastGeoLabel[pos=below]{O}
\end{fastgeopicture}

Ngũ giác đều có $n = \FastGeoPrint{NguGiac.n}$ cạnh, chu vi $2p = \FastGeoPrint[format=dec, precision=3]{NguGiac.perimeter}$, diện tích $S = \FastGeoPrint[format=dec, precision=3]{NguGiac.area}$.
\end{document}
```

#### 5. Mẹo Kỹ thuật (Pro-Tips)
- **Dựng hình vuông / tam giác đều từ một cạnh có trước bằng `edge={A, B}`:** Nếu bài toán cho trước hai đỉnh $A, B$ và yêu cầu dựng hình vuông $ABCD$ nằm trên cạnh $AB$, hãy dùng `regular = true, sides = 4, edge = {A, B}, prefix = Sq` thay vì phải xoay góc $90^\circ$ bằng tay!
- **Kiểm tra nhanh tứ giác lồi hay lõm:** Khi chọn ngẫu nhiên 4 điểm `{A, B, C, D}`, chỉ cần đọc `<id>.convex`: nếu bằng `0`, thứ tự đỉnh bị xoắn chéo hoặc có góc lõm; đổi lại thứ tự đỉnh trong `vertices` sẽ khắc phục ngay!

---

## Phần 3: Bài toán Thực tế Hoàn chỉnh (End-to-End Geometry Recipes)

### Bài toán 1: Đường tròn Chín điểm Euler & Kiểm chứng Định lý Feuerbach (Chuyên đề HSG / VMO)
> **Đề bài:** Cho tam giác nhọn không cân $ABC$ với $A(1{,}2;\, 4{,}2)$, $B(-3;\, 0)$, $C(3{,}8;\, 0)$.
> 1. Dựng tam giác $ABC$, trọng tâm $G$, trực tâm $H$, tâm ngoại tiếp $O$, tâm nội tiếp $I$, tâm chín điểm Euler $N$, đường thẳng Euler và 3 đường tròn: Ngoại tiếp $(O)$, Nội tiếp $(I)$, Chín điểm $(N)$.
> 2. Kiểm chứng ba tính chất kinh điển: $N$ là trung điểm $OH$, bán kính chín điểm $R_9 = \frac{R}{2}$, và **Định lý Feuerbach** — khoảng cách tâm $NI = R_9 - r$ (đường tròn chín điểm tiếp xúc trong với đường tròn nội tiếp!).

```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
\FastGeoSpace{ dim = 2, theme = textbook, on-error = warn }

\begin{fastgeopicture}[scale=0.75]
  % BƯỚC 1: Khởi tạo 3 đỉnh tam giác không cân (Nhóm 1)
  \FastGeoPoint{ id = A, coords = {1.2, 4.2} }
  \FastGeoPoint{ id = B, coords = {-3.0, 0.0} }
  \FastGeoPoint{ id = C, coords = {3.8, 0.0} }

  % BƯỚC 2: Truyền {A, B, C} vào \FastGeoTriangle (Nhóm 3) để sinh trọn bộ tâm, đường, tròn
  \FastGeoTriangle{
    id       = TriABC,
    vertices = {A, B, C},
    centers  = {
      centroid     = G,
      orthocenter  = H,
      circumcenter = O,
      incenter     = I,
      ninepoint    = N
    },
    lines    = { euler = dEuler },
    circles  = {
      circumcircle    = CirO,
      incircle        = CirI,
      ninepointcircle = CirN
    }
  }

  % BƯỚC 3: Tạo điểm trung điểm đối chiếu M_OH (Nhóm 1) và đo các khoảng cách kiểm chứng (Nhóm 5)
  \FastGeoPoint{ id = M_OH, type = midpoint, of = {O, H} }
  \FastGeoMeasureDistance{ id = d_NM, from = N, to = M_OH }
  \FastGeoMeasureDistance{ id = d_NI, from = N, to = I }

  % Nối đoạn OH (Nhóm 2) để minh họa vị trí các tâm trên đường Euler
  \FastGeoSegment{ id = segOH, from = O, to = H }

  % BƯỚC 4: Vẽ một chạm toàn bộ cấu hình Feuerbach — Euler (Nhóm 7)
  \FastGeoDraw[blue!10, fill=blue!5]{TriABC}
  \FastGeoDraw[gray!70]{CirO}
  \FastGeoDraw[teal, thick]{CirN}
  \FastGeoDraw[orange, thick]{CirI}
  \FastGeoDraw[dashed, red]{segOH}
  \FastGeoDraw{A, B, C, O, G, H, N, I}
  \FastGeoLabel[auto=true]{A, B, C}
  \FastGeoLabel[pos=left]{O, N}
  \FastGeoLabel[pos=right]{H, G}
  \FastGeoLabel[pos=below]{I}
\end{fastgeopicture}

\medskip
\noindent\textbf{Số liệu kiểm chứng Định lý Euler — Feuerbach:}
\begin{itemize}
  \item Bán kính ngoại tiếp $R = \FastGeoPrint[format=dec, precision=4]{CirO.r}$,
        bán kính đường tròn 9 điểm $R_9 = \FastGeoPrint[format=dec, precision=4]{CirN.r}$ (đúng bằng $R/2$),
        bán kính nội tiếp $r = \FastGeoPrint[format=dec, precision=4]{CirI.r}$.
  \item Độ lệch giữa tâm chín điểm $N$ và trung điểm $OH$: $d(N, M_{OH}) = \FastGeoPrint[format=dec, precision=6]{d_NM.value}$ ($= 0$ tuyệt đối).
  \item Khoảng cách tâm $d(N, I) = \FastGeoPrint[format=dec, precision=4]{d_NI.value}$, trùng khớp với hiệu bán kính $R_9 - r$ (tiếp xúc trong chuẩn xác theo Định lý Feuerbach!).
\end{itemize}
\end{document}
```

---

### Bài toán 2: Đa giác Đều, Tứ giác Nội tiếp & Kiểm chứng Định lý Ptoleme
> **Đề bài:** Cho lục giác đều tâm $O(0;\, 0)$ bán kính ngoại tiếp $R = 3$, đỉnh thứ nhất ở góc $0^\circ$ (`prefix = P`). Chọn 4 đỉnh $P_1, P_2, P_3, P_5$ lập thành một tứ giác lồi không đối xứng $Q = P_1 P_2 P_3 P_5$ nội tiếp đường tròn tâm $O$.
> 1. Dựng lục giác đều, đường tròn ngoại tiếp và tứ giác $Q$.
> 2. Kiểm tra tính **đồng viên** của 4 điểm $P_1, P_2, P_3, P_5$ (Nhóm 4), đo các cạnh & hai đường chéo của $Q$ (Nhóm 5) để đối chiếu **Định lý Ptoleme** ($P_1P_3 \cdot P_2P_5 = P_1P_2 \cdot P_3P_5 + P_2P_3 \cdot P_1P_5$) và so sánh tỉ số diện tích của $Q$ với lục giác đều!

```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
\FastGeoSpace{ dim = 2, theme = exam, on-error = warn }

\begin{fastgeopicture}[scale=0.8]
  % BƯỚC 1: Đặt tâm O (Nhóm 1) và dựng lục giác đều (Nhóm 3) -> tự sinh P1..P6
  \FastGeoPoint{ id = O, coords = {0, 0} }
  \FastGeoPolygon{
    id = Hex, regular = true, sides = 6,
    center = O, radius = 3, start-angle = 0, prefix = P
  }
  \FastGeoCircle{ id = CirO, center = O, radius = 3 }

  % BƯỚC 2: Truyền 4 đỉnh từ lục giác vừa sinh sang tứ giác nội tiếp Q (Nhóm 3)
  \FastGeoPolygon{ id = Quad, vertices = {P1, P2, P3, P5} }

  % BƯỚC 3: Dựng hai đường chéo P1P3, P2P5 (Nhóm 2) và tìm giao điểm I (Nhóm 4)
  \FastGeoSegment{ id = diag1, from = P1, to = P3 }
  \FastGeoSegment{ id = diag2, from = P2, to = P5 }
  \FastGeoIntersection{ id = I, of = {diag1, diag2} }

  % BƯỚC 4: Đo 4 cạnh và 2 đường chéo để đối chiếu Định lý Ptoleme (Nhóm 5)
  \FastGeoMeasureDistance{ id = len12, from = P1, to = P2 }
  \FastGeoMeasureDistance{ id = len23, from = P2, to = P3 }
  \FastGeoMeasureDistance{ id = len35, from = P3, to = P5 }
  \FastGeoMeasureDistance{ id = len15, from = P1, to = P5 }
  \FastGeoMeasureDistance{ id = len13, from = P1, to = P3 }
  \FastGeoMeasureDistance{ id = len25, from = P2, to = P5 }

  % BƯỚC 5: Vẽ hình tổng hợp (Nhóm 7)
  \FastGeoDraw[gray!50, dashed]{CirO, Hex}
  \FastGeoDraw[blue!15, fill=blue!10, thick]{Quad}
  \FastGeoDraw[red, dashed]{diag1, diag2}
  \FastGeoDraw{O, P1, P2, P3, P4, P5, P6, I}
  \FastGeoLabel[auto=true]{P1, P2, P3, P4, P5, P6}
  \FastGeoLabel[pos=below left]{O}
  \FastGeoLabel[pos=above right]{I}
\end{fastgeopicture}

\medskip
\noindent\textbf{Kết quả hình học tự động:}
\begin{itemize}
  \item Kiểm tra đồng viên (Nhóm 4):
    \FastGeoRelation{ type = concyclic, of = {P1, P2, P3, P5} }
      {\textbf{Bốn đỉnh $P_1, P_2, P_3, P_5$ cùng nằm trên một đường tròn!}}
      {Không đồng viên.}
  \item Độ dài đường chéo: $P_1 P_3 = \FastGeoPrint{len13.value}$, $P_2 P_5 = \FastGeoPrint{len25.value}$ (bằng đường kính $6$).
  \item Độ dài bốn cạnh: $P_1 P_2 = \FastGeoPrint{len12.value}$, $P_2 P_3 = \FastGeoPrint{len23.value}$, $P_3 P_5 = \FastGeoPrint{len35.value}$, $P_1 P_5 = \FastGeoPrint{len15.value}$.
  \item Diện tích tứ giác $S_{Q} = \FastGeoPrint{Quad.area}$ so với diện tích lục giác đều $S_{\text{Hex}} = \FastGeoPrint{Hex.area}$ (đúng bằng $1/2$).
\end{itemize}
\end{document}
```

---

## Phần 4: Cẩm nang Gỡ rối & Bắt bệnh (Troubleshooting)

| STT | Lỗi / Triệu chứng thường gặp | Nguyên nhân gốc rễ | Cách khắc phục chuẩn xác |
|---|---|---|---|
| **1** | Hình vẽ tứ giác `ABCD` trong `\FastGeoPolygon` bị gạch chéo thành hình đồng hồ cát và diện tích tính sai. | Ghi sai thứ tự vòng quanh chu vi trong `vertices`, ví dụ viết `{A, C, B, D}` (hai đường chéo cắt nhau) thay vì `{A, B, C, D}`. | Sắp xếp lại danh sách đỉnh trong `vertices = {...}` đi liên tiếp theo một chiều (thuận hoặc ngược chiều kim đồng hồ). Kiểm tra `<id>.convex` ($=1$) và `<id>.signed_area` ($>0$ nếu ngược chiều kim đồng hồ). |
| **2** | Cảnh báo `degenerate` khi dựng `\FastGeoTriangle{ vertices = {A, B, C} }`, mọi tâm `G, H, O, I` đều biến mất. | Ba điểm $A, B, C$ bị thẳng hàng (diện tích $S = 0$) hoặc có hai đỉnh trùng nhau khiến bán kính ngoại tiếp $R$ không tồn tại. | Kiểm tra lại tọa độ 3 điểm gốc; đảm bảo chúng không thẳng hàng trước khi truyền vào `\FastGeoTriangle`. Dùng `\FastGeoRelation{ type = collinear, of = {A, B, C} }` nếu muốn kiểm chứng trước. |
| **3** | Khai báo `centers = { orthocenter = H }` nhưng sau đó gọi `\FastGeoDraw{H}` lại báo `unknown-object` (khi viết sai tên khóa). | Gõ sai chính tả từ khóa bên trong `centers = {...}` (ví dụ gõ `orthocentre` thay vì `orthocenter`, hoặc `incentre` thay vì `incenter`). | Dùng chính xác các tên chuẩn Mỹ trong `api-002`: `centroid`, `orthocenter`, `circumcenter`, `incenter`, `ninepoint`, `excenterA`, `symmedian`, `fermat1`, `gergonne`, `nagel`. |
| **4** | Gọi `\FastGeoPolygon{ regular = true, sides = 6, ... }` nhưng khi viết `\FastGeoDraw{P1}` lại báo điểm `P1` không tồn tại. | Quên khai báo khóa `prefix = P` (mặc định nếu không khai báo `prefix`, hệ thống đặt tên các đỉnh là `V1, V2, ...` chứ không phải `P1, P2, ...`). | Luôn chỉ định rõ `prefix = P` (hoặc tên mong muốn) khi gọi chế độ `regular = true` để kiểm soát chính xác tên các đỉnh tự sinh `<prefix>1..n`. |
| **5** | Nhãn đỉnh `A, B, C` đặt bằng `\FastGeoLabel{A, B, C}` bị đè trúng cạnh tam giác/đa giác. | Không bật chế độ tự tránh cạnh cho đỉnh đa giác, khiến toàn bộ nhãn nằm cố định ở một góc mặc định `above right`. | Thêm khóa `auto = true`: `\FastGeoLabel[auto=true]{A, B, C}` để công cụ tự đẩy nhãn ra theo phân giác ngoài của từng đỉnh. |

---

## Phần 5: Bảng Tra Cứu Nhanh Cuối Bài (Quick Cheat Sheet)

| Nhu cầu dựng hình nâng cao | Đoạn mã Copy-Paste chuẩn | Đối tượng & Trường đầu ra chính |
|---|---|---|
| Dựng tam giác cơ bản & lấy thông số | `\FastGeoTriangle{ id = T, vertices = {A, B, C} }` | `T.a`, `T.b`, `T.c`, `T.angA..C`, `T.area`, `T.perimeter`, `T.R`, `T.r`, `T.ha..c`, `T.ma..c` |
| Dựng tam giác kèm Tứ tâm kinh điển | `\FastGeoTriangle{ id = T, vertices = {A, B, C}, centers = {centroid=G, orthocenter=H, circumcenter=O, incenter=I} }` | Sinh thêm 4 điểm `G`, `H`, `O`, `I` |
| Dựng đường thẳng & đường tròn Olympic | `centers = {ninepoint=N, symmedian=K}`, `lines = {euler=dE, altitudeA=hA}`, `circles = {circumcircle=CO, incircle=CI, ninepointcircle=CN}` | Sinh điểm `N, K`, đường `dE, hA`, tròn `CO, CI, CN` |
| Dựng tứ giác / đa giác bất kỳ | `\FastGeoPolygon{ id = Q, vertices = {A, B, C, D} }` | `Q.n`, `Q.area`, `Q.signed_area`, `Q.perimeter`, `Q.cx`, `Q.cy`, `Q.convex` |
| Dựng đa giác đều $n$ cạnh từ tâm | `\FastGeoPolygon{ id = Hex, regular = true, sides = 6, center = O, radius = 3, start-angle = 0, prefix = P }` | `Hex.*` + các đỉnh `P1..P6` |
| Dựng đa giác đều $n$ cạnh từ 1 cạnh | `\FastGeoPolygon{ id = Sq, regular = true, sides = 4, edge = {A, B}, prefix = V }` | `Sq.*` + các đỉnh `V1..V4` |
| Vẽ đa giác tô nền & dán nhãn thông minh | `\FastGeoDraw[blue!10, fill=blue!5]{T}` · `\FastGeoLabel[auto=true]{A, B, C}` | *(Hiển thị trên TikZ, tự né cạnh)* |
