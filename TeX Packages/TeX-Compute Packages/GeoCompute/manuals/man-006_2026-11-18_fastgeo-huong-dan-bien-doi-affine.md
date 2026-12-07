# Cẩm nang Thực hành `fastgeo` — Nhóm 6: Biến đổi Affine (Các Phép Biến Hình)

**Tài liệu:** `MAN-006` · **Ngày biên soạn:** `2026-11-18` · **Tham chiếu chuẩn:** [`api/fastgeo-user-api.md`](../api/fastgeo-user-api.md)  
**Tài liệu tiên quyết:** [`MAN-001` (Nhóm 1)](./man-001_2026-11-18_fastgeo-huong-dan-khong-gian-va-diem-co-so.md) · [`MAN-002` (Nhóm 2)](./man-002_2026-11-18_fastgeo-huong-dan-dung-hinh-co-ban.md) · [`MAN-003` (Nhóm 3)](./man-003_2026-11-18_fastgeo-huong-dan-dung-hinh-nang-cao.md) · [`MAN-004` (Nhóm 4)](./man-004_2026-11-18_fastgeo-huong-dan-tuong-tac-hinh-hoc-va-cat-nhau.md) · [`MAN-005` (Nhóm 5)](./man-005_2026-11-18_fastgeo-huong-dan-do-luong-va-tinh-toan.md)  
**Đối tượng:** Giáo viên Toán THCS/THPT (Chuyên đề Phép dời hình & Phép đồng dạng lớp 11), Tác giả Đề thi & Bồi dưỡng HSG  
**Nhóm lệnh mục tiêu:** `\FastGeoTransform` (`translate`, `rotate`, `reflect-axis`, `reflect-point`, `scale`)

> **Triết lý Khai báo (Declarative Geometry):** Trong TikZ truyền thống, nếu muốn quay hoặc lấy đối xứng một hình phức tạp, bạn chỉ thu được "hình ảnh trên màn hình" chứ không lấy ra được tọa độ mới của đỉnh hay tâm đường tròn để tính tiếp. Với `\FastGeoTransform`, phép biến hình tạo ra **một đối tượng hình học thực thụ mới có `id` riêng**, giữ nguyên đầy đủ kiểu dáng và thuộc tính (bán kính mới $|k|r$, diện tích mới $k^2 S$), sẵn sàng đi cắt nhau hoặc đo đạc ở bước tiếp theo!

---

## Phần 1: Tổng quan & Luồng Tư duy của Nhóm Lệnh

### 1.1. Vai trò hình học trong chương trình Toán
**Nhóm 6 (Biến đổi Affine)** hợp nhất trọn bộ 5 phép biến hình kinh điển của chương trình **Hình học 8–11 và Olympic** vào một giao diện đồng nhất duy nhất:
- **Phép dời hình bảo toàn khoảng cách:**
  - *Phép tịnh tiến* (`translate`): Dời hình theo vector $\vec{v}$, dùng dựng hình bình hành, lăng trụ, bài toán quỹ tích.
  - *Phép quay* (`rotate`): Quay quanh tâm $O$ góc $\alpha$ (ngược chiều kim đồng hồ), cực kỳ hữu dụng khi dựng tam giác đều, hình vuông trên cạnh, bài toán quay $60^\circ / 90^\circ$ kinh điển.
  - *Phép đối xứng trục* (`reflect-axis`): Lấy đối xứng điểm, đoạn thẳng, đường tròn hay cả đa giác qua một đường thẳng bất kỳ (ứng dụng mạnh trong bài toán cực trị đường đi ngắn nhất, trực tâm đối xứng qua cạnh nằm trên đường tròn ngoại tiếp).
  - *Phép đối xứng tâm* (`reflect-point`): Lấy đối xứng qua tâm $O$ (dựng nhanh đường kính $AD$, hình bình hành, đối xứng tâm lục giác).
- **Phép đồng dạng (`scale` — Phép vị tự):** Thu phóng toàn bộ hình qua tâm vị tự $O$ với tỉ số $k \ne 0$ (âm hoặc dương), giúp minh họa tức thì định lý biến đường tròn ngoại tiếp thành đường tròn chín điểm Euler ($\mathcal{V}_{(G,\, -1/2)}$), hay hai đường tròn đồng dạng trong bài toán tiếp tuyến chung.

### 1.2. Sơ đồ liên kết Dữ liệu (Mental Model)

`\FastGeoTransform` hoạt động như một "cỗ máy biến hình đa hình" (polymorphic transformer): đưa vào kiểu đối tượng nào (`Point`, `Segment`, `Line`, `Circle`, `Triangle`, `Polygon`) từ Nhóm 1–4, nó trả ra **ảnh cùng kiểu có `id` mới**, truyền tiếp cho Nhóm 4, 5, 6 (ghép hợp thành nhiều phép biến hình liên tiếp!) và Nhóm 7:

```mermaid
flowchart LR
    N13["NHÓM 1, 2, 3, 4: Đối tượng gốc<br/>Point, Segment, Line,<br/>Circle, Triangle, Polygon"]
    PAR["Tham số Biến hình (từ Nhóm 1, 2)<br/>vector (translate) | center & angle (rotate)<br/>axis (reflect-axis) | center (reflect-point, scale)"]
    subgraph N6["NHÓM 6: Biến đổi Affine"]
        TF["\FastGeoTransform<br/>(id = ảnh, of = gốc, type = ...)<br/>Tạo đối tượng ảnh thực thụ cùng kiểu"]
    end
    N45["NHÓM 4 & 5: Cắt, Kiểm tra & Đo<br/>\FastGeoIntersection, \FastGeoRelation<br/>\FastGeoMeasureDistance / Angle / Area"]
    N7["NHÓM 7: Vẽ Hình TikZ<br/>\FastGeoDraw, \FastGeoLabel"]

    N13 -->|"of = ..."| TF
    PAR -->|"vector, center, axis, angle, ratio"| TF
    TF -->|"ghép biến hình liên tiếp (of = ảnh)"| TF
    TF -->|"ảnh P', d', Cir', T'"| N45
    TF -->|"P', d', Cir', T'"| N7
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
- **Lưu ý phạm vi biến:** Nếu cần đối chiếu tọa độ/diện tích của đối tượng ảnh **ở bên dưới hình vẽ** bằng `\FastGeoPrint` hoặc `\FastGeoRelation`, hãy đặt lệnh `\FastGeoTransform` **trước** `\begin{fastgeopicture}`; nếu chỉ dùng để vẽ hình minh họa trong khung, đặt ngay bên trong `fastgeopicture` để biến được tự động dọn sạch khi đóng môi trường.

---

## Phần 2: Hướng dẫn Cắt lớp Từng Lệnh (Deep-Dive Command Guide)

---

### Lệnh 1: `\FastGeoTransform` — Bộ Máy Biến đổi Tịnh tiến, Quay, Đối xứng & Vị tự Đa hình

#### 1. Tình huống sử dụng
Giáo viên sử dụng `\FastGeoTransform` mỗi khi cần:
- **Tạo điểm phụ chuẩn xác:** Lấy $D$ đối xứng $A$ qua tâm $O$ để làm đường kính; lấy $H'$ đối xứng trực tâm $H$ qua cạnh $BC$; quay cạnh $AB$ góc $90^\circ$ quanh $A$ để dựng nhanh đỉnh $D$ của hình vuông $ABCD$.
- **Biến đổi nguyên cả hình (Đoạn thẳng, Đường thẳng, Đường tròn, Tam giác, Đa giác):** Vẽ bài giảng "Phép dời hình và Phép đồng dạng" lớp 11 chỉ với 1 dòng cho mỗi phép biến hình mà không cần phải biến đổi lẻ tẻ từng đỉnh rồi nối lại.
- **Hợp thành nhiều phép biến hình (Composition):** Lấy ảnh của lần biến hình 1 làm `of =` cho lần biến hình 2 (ví dụ: Tịnh tiến xong rồi Quay).

#### 2. Cú pháp & Bảng Tham số Khai báo
```latex
% 1. Tịnh tiến theo vector (hoặc cặp {dx, dy})
\FastGeoTransform{ id = <ảnh>, of = <gốc>, type = translate, vector = <v> }

% 2. Phép quay quanh tâm với góc (độ, ngược chiều kim đồng hồ)
\FastGeoTransform{ id = <ảnh>, of = <gốc>, type = rotate, center = <O>, angle = <độ> }

% 3. Đối xứng trục qua một đường thẳng 2D
\FastGeoTransform{ id = <ảnh>, of = <gốc>, type = reflect-axis, axis = <đường> }

% 4. Đối xứng tâm qua một điểm
\FastGeoTransform{ id = <ảnh>, of = <gốc>, type = reflect-point, center = <O> }

% 5. Phép vị tự tâm O tỉ số k (khác 0)
\FastGeoTransform{ id = <ảnh>, of = <gốc>, type = scale, center = <O>, ratio = <k> }
```

| Tên Key | Kiểu dữ liệu | Mặc định | Bắt buộc? | Giải thích chi tiết cho giáo viên |
|---|---|---|---|---|
| `id` | Tên định danh | — | **Có** | Tên của đối tượng ảnh mới tạo (tự động mang **cùng kiểu** với `of`). |
| `of` | ID Đối tượng | — | **Có** | Đối tượng gốc cần biến hình: `Point`, `Segment`, `Line`, `Circle`, `Triangle`, hoặc `Polygon`. |
| `type` | Từ khóa | — | **Có** | Loại phép biến hình:<br>• `translate`: Phép tịnh tiến.<br>• `rotate`: Phép quay.<br>• `reflect-axis`: Phép đối xứng trục.<br>• `reflect-point`: Phép đối xứng tâm.<br>• `scale`: Phép vị tự. |
| `vector` | ID Vector hoặc `{dx, dy}` | — | Khi `translate` | Vector tịnh tiến (từ `\FastGeoVector` hoặc truyền trực tiếp `{dx, dy}`). |
| `center` | ID Điểm | `{0, 0}` | Khi `rotate`, `reflect-point`, `scale` | Điểm làm tâm quay, tâm đối xứng hoặc tâm vị tự. Nếu bỏ qua, mặc định lấy gốc tọa độ $(0, 0)$. |
| `angle` | Số thực (độ) | — | Khi `rotate` | Góc quay tính bằng độ: dương ($>0$) là ngược chiều kim đồng hồ, âm ($<0$) là thuận chiều kim đồng hồ. |
| `axis` | ID Đường thẳng | — | Khi `reflect-axis` | Đường thẳng (`Line` hoặc `Segment`) đóng vai trò trục đối xứng trong mặt phẳng 2D. |
| `ratio` | Số thực ($\ne 0$) | — | Khi `scale` | Tỉ số vị tự $k$ (nhận cả số dương như `2`, phân số như `1/2`, hoặc số âm như `-0.8`). |

#### 3. Thuộc tính Đầu ra (Output Fields)
`<id>` thừa kế **100% tập trường thuộc tính của loại đối tượng nguồn** `of`:
- **Nếu `of` là `Point`:** `<id>.x`, `<id>.y`, `<id>.z`, `<id>.norm`, `<id>.dim`.
- **Nếu `of` là `Line` / `Segment`:** `<id>.a`, `<id>.b`, `<id>.c`, `<id>.k`, `<id>.length` (với `Segment`).
- **Nếu `of` là `Circle`:** `<id>.cx`, `<id>.cy`, `<id>.r` (bán kính mới tự động bằng $|k| \cdot r_{\text{gốc}}$ khi `scale`), `<id>.area` ($= k^2 S_{\text{gốc}}$), `<id>.perimeter`.
- **Nếu `of` là `Triangle` / `Polygon`:** `<id>.area`, `<id>.perimeter`, `<id>.a, .b, .c`, `<id>.angA..C`, `<id>.R`, `<id>.r`... (giữ nguyên góc sau cả 5 phép biến đổi!).

**In kết quả ra PDF:** Dùng `\FastGeoPrint{<id>.<attr>}` đúng như đối tượng gốc (ví dụ `\FastGeoPrint{CirImg.r}`, `\FastGeoPrint{TriImg.area}`).

#### 4. Ví dụ Tối giản (MWE)
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
% Khởi tạo & biến đổi trước khung hình để in đối chiếu số liệu bên dưới
\FastGeoPoint{ id = O, coords = {0, 0} }
\FastGeoPoint{ id = A, coords = {2, 1} }
\FastGeoPoint{ id = B, coords = {4, 1} }
\FastGeoPoint{ id = C, coords = {3, 3} }
\FastGeoTriangle{ id = T1, vertices = {A, B, C} }
\FastGeoCircle{ id = Cir1, center = B, radius = 1.0 }

% 1. Phép quay T1 quanh O góc 90 độ tạo T2
\FastGeoTransform{ id = T2, of = T1, type = rotate, center = O, angle = 90 }
% 2. Phép vị tự T1 tâm O tỉ số -0.75 tạo T3 (và vị tự luôn đường tròn Cir1!)
\FastGeoTransform{ id = T3, of = T1, type = scale, center = O, ratio = -0.75 }
\FastGeoTransform{ id = Cir3, of = Cir1, type = scale, center = O, ratio = -0.75 }
% 3. Phép tịnh tiến T1 theo vector {1, -2.5} tạo T4
\FastGeoTransform{ id = T4, of = T1, type = translate, vector = {1, -2.5} }

\begin{fastgeopicture}[scale=0.65]
  \FastGeoDraw[blue!15, fill=blue!8, thick]{T1}
  \FastGeoDraw[teal!15, fill=teal!8, thick]{T2}
  \FastGeoDraw[red!15, fill=red!8, dashed]{T3}
  \FastGeoDraw[orange!15, fill=orange!8]{T4}
  \FastGeoDraw[blue]{Cir1}
  \FastGeoDraw[red, dashed]{Cir3}
  \FastGeoDraw{O}
  \FastGeoLabel[pos=below left]{O}
  \FastGeoLabel[auto=true]{A, B, C}
\end{fastgeopicture}

Diện tích tam giác gốc $S_1 = \FastGeoPrint{T1.area}$; sau phép quay $S_2 = \FastGeoPrint{T2.area}$;
sau vị tự tỉ số $-0.75$: $S_3 = \FastGeoPrint[format=dec, precision=4]{T3.area}$,
bán kính đường tròn ảnh $R_3 = \FastGeoPrint[format=dec, precision=2]{Cir3.r}$.
\end{document}
```

#### 5. Mẹo Kỹ thuật (Pro-Tips)
- **Biến hình cả khối trước, tách điểm hoặc nối nét sau:** Thay vì phải biến đổi 3 điểm `A -> A', B -> B', C -> C'` rồi mới dựng tam giác `T'`, bạn chỉ cần gọi **một lệnh** `\FastGeoTransform{ id = T2, of = T1, ... }` là vẽ và tính được ngay diện tích/chu vi của `T2`. Chỉ biến hình từng điểm riêng lẻ khi bạn cần gắn nhãn chữ cái $A', B', C'$ cho từng đỉnh cụ thể!
- **Ghép chuỗi phép đồng dạng = Quay + Vị tự:** Muốn thực hiện phép **vị tự quay** (xoay góc $\theta$ và phóng to $k$ lần quanh tâm $O$), chỉ cần nối tiếp hai dòng:
  1. `\FastGeoTransform{ id = T_rot, of = T, type = rotate, center = O, angle = 60 }`
  2. `\FastGeoTransform{ id = T_sim, of = T_rot, type = scale, center = O, ratio = 1.5 }`
- **Dùng `ratio = -1` hoặc `type = reflect-point`:** Hai cách này cho ra cùng một phép đối xứng tâm, nhưng `type = reflect-point` rõ ý đồ toán học hơn khi đọc mã nguồn đề thi.

---

## Phần 3: Bài toán Thực tế Hoàn chỉnh (End-to-End Geometry Recipes)

### Bài toán 1: Phép Vị tự Biến Đường tròn Ngoại tiếp thành Đường tròn Chín điểm Euler (Hình học 11 & Chuyên Toán)
> **Đề bài:** Cho tam giác nhọn không cân $ABC$ có $A(1;\, 4{,}5)$, $B(-3;\, 0)$, $C(4;\, 0)$, với trọng tâm $G$, trực tâm $H$ và tâm ngoại tiếp $O$. Gọi $(O)$ là đường tròn ngoại tiếp tam giác $ABC$.
> 1. Dùng phép vị tự tâm $G$ tỉ số $k = -\frac{1}{2}$ biến $\triangle ABC$ thành tam giác $A_1B_1C_1$ (tam giác trung bình) và biến đường tròn $(O)$ thành đường tròn $(C_{\text{vị tự}})$.
> 2. Dùng phép vị tự tâm $H$ tỉ số $k = \frac{1}{2}$ biến đường tròn $(O)$ thành đường tròn $(C_H)$.
> 3. Kiểm chứng hai đường tròn vừa sinh qua `\FastGeoTransform` trùng khít với đường tròn chín điểm Euler `(N)` và có bán kính đúng bằng $R/2$!

```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
\FastGeoSpace{ dim = 2, theme = textbook, on-error = warn }

% BƯỚC 1: Khởi tạo 3 đỉnh (Nhóm 1) và tam giác gốc T (Nhóm 3)
\FastGeoPoint{ id = A, coords = {1.0, 4.5} }
\FastGeoPoint{ id = B, coords = {-3.0, 0.0} }
\FastGeoPoint{ id = C, coords = {4.0, 0.0} }
\FastGeoTriangle{
  id       = T,
  vertices = {A, B, C},
  centers  = { centroid = G, orthocenter = H, circumcenter = O, ninepoint = N },
  circles  = { circumcircle = CirO, ninepointcircle = CirN }
}

% BƯỚC 2: Dùng Phép vị tự tâm G tỉ số -1/2 (Nhóm 6) biến đổi cả Tam giác T & Đường tròn CirO
\FastGeoTransform{ id = T_med,    of = T,    type = scale, center = G, ratio = -0.5 }
\FastGeoTransform{ id = Cir_VituG, of = CirO, type = scale, center = G, ratio = -0.5 }

% BƯỚC 3: Dùng Phép vị tự tâm H tỉ số +1/2 (Nhóm 6) biến đổi Đường tròn CirO và điểm O
\FastGeoTransform{ id = Cir_VituH, of = CirO, type = scale, center = H, ratio = 0.5 }
\FastGeoTransform{ id = O_imgH,    of = O,    type = scale, center = H, ratio = 0.5 }

% Đo khoảng cách giữa tâm chín điểm N và ảnh O_imgH để chứng minh trùng nhau tuyệt đối (Nhóm 5)
\FastGeoMeasureDistance{ id = dErr, from = N, to = O_imgH }

\begin{fastgeopicture}[scale=0.72]
  \FastGeoSegment{ id = segOH, from = O, to = H }

  % BƯỚC 4: Vẽ đối chiếu hình gốc và ảnh vị tự bằng \FastGeoDraw (Nhóm 7)
  \FastGeoDraw[blue!10, fill=blue!5]{T}
  \FastGeoDraw[teal!15, fill=teal!10, dashed]{T_med}
  \FastGeoDraw[gray!60]{CirO}
  \FastGeoDraw[very thick, red]{Cir_VituG}
  \FastGeoDraw[dashed, purple]{segOH}
  \FastGeoDraw{A, B, C, O, G, H, N}
  \FastGeoLabel[auto=true]{A, B, C}
  \FastGeoLabel[pos=left]{O, N}
  \FastGeoLabel[pos=right]{G, H}
\end{fastgeopicture}

\medskip
\noindent\textbf{Kết luận định lý qua Phép Vị Tự (Nhóm 6 + Nhóm 5):}
\begin{itemize}
  \item Bán kính gốc $R = \FastGeoPrint[format=dec, precision=4]{CirO.r}$,
        bán kính đường tròn 9 điểm $R_9 = \FastGeoPrint[format=dec, precision=4]{CirN.r}$.
  \item Ảnh qua $\mathcal{V}_{(G,-1/2)}$ có bán kính $R' = \FastGeoPrint[format=dec, precision=4]{Cir_VituG.r}$;
        ảnh qua $\mathcal{V}_{(H,1/2)}$ có bán kính $R'' = \FastGeoPrint[format=dec, precision=4]{Cir_VituH.r}$.
  \item Khoảng cách tâm $d(N, \mathcal{V}_{(H,1/2)}(O)) = \FastGeoPrint[format=dec, precision=6]{dErr.value}$ ($= 0$ — trùng khít tuyệt đối).
  \item Diện tích tam giác ảnh (tam giác trung bình): $S_{\text{med}} = \FastGeoPrint{T_med.area} = \frac{1}{4} S_{ABC}$ (với $S_{ABC} = \FastGeoPrint{T.area}$).
\end{itemize}
\end{document}
```

---

### Bài toán 2: Đối xứng Trục Tìm Đường đi Ngắn nhất (Bài toán Heron) & Phép Quay Đóng Khung Đề thi
> **Đề bài:** Cho đường thẳng $d$ đi qua $P(-2;\, 0)$ và $Q(6;\, 2)$, cùng hai điểm $A(0;\, 3)$ và $B(4;\, 4)$ nằm cùng một phía đối với đường thẳng $d$.
> 1. Tìm điểm $M$ thuộc $d$ sao cho tổng độ dài $MA + MB$ nhỏ nhất bằng phương pháp **Phép đối xứng trục** qua $d$.
> 2. Kiểm chứng $MB = MB'$, $MA + MB = AB'$, rồi thực hiện tiếp một phép quay quanh $M$ góc $90^\circ$ lên điểm $B$ để dựng góc vuông phụ trợ minh họa!

```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
\FastGeoSpace{ dim = 2, theme = exam, on-error = warn }

% BƯỚC 1: Khởi tạo đường thẳng d và 2 điểm A, B cùng phía (Nhóm 1 & Nhóm 2)
\FastGeoPoint{ id = P, coords = {-2, 0} }
\FastGeoPoint{ id = Q, coords = {6, 2} }
\FastGeoPoint{ id = A, coords = {0, 3} }
\FastGeoPoint{ id = B, coords = {4, 4} }
\FastGeoLine{ id = d, through = {P, Q} }

% BƯỚC 2: Đối xứng điểm B qua trục d -> điểm B' (Nhóm 6)
\FastGeoTransform{ id = Bp, of = B, type = reflect-axis, axis = d }

% BƯỚC 3: Nối đường thẳng AB' (Nhóm 2) và cắt d tại điểm cực trị M (Nhóm 4)
\FastGeoLine{ id = dABp, through = {A, Bp} }
\FastGeoIntersection{ id = M, of = {d, dABp} }

% Nối chân đường vuông góc H của BB' với d để ký hiệu trung trực (Nhóm 2 + Nhóm 4)
\FastGeoSegment{ id = segBBp, from = B, to = Bp }
\FastGeoIntersection{ id = H, of = {d, segBBp} }

% BƯỚC 4: Thử phép quay điểm B quanh tâm M góc 90 độ tạo điểm B_rot (Nhóm 6)
\FastGeoTransform{ id = Brot, of = B, type = rotate, center = M, angle = 90 }

% BƯỚC 5: Đo các khoảng cách kiểm chứng (Nhóm 5)
\FastGeoMeasureDistance{ id = dMA,  from = M, to = A }
\FastGeoMeasureDistance{ id = dMB,  from = M, to = B }
\FastGeoMeasureDistance{ id = dMBp, from = M, to = Bp }
\FastGeoMeasureDistance{ id = dABp_len, from = A, to = Bp }

\begin{fastgeopicture}[scale=0.72]
  \FastGeoSegment{ id = segAM, from = A, to = M }
  \FastGeoSegment{ id = segMB, from = M, to = B }
  \FastGeoSegment{ id = segMBp, from = M, to = Bp }
  \FastGeoSegment{ id = segMBrot, from = M, to = Brot }

  % BƯỚC 6: Vẽ toàn bộ hình vẽ (Nhóm 7)
  \FastGeoDraw[thick]{d}
  \FastGeoDraw[very thick, blue]{segAM, segMB}
  \FastGeoDraw[dashed, red]{segMBp, segBBp}
  \FastGeoDraw[dotted, teal]{segMBrot}
  \FastGeoDraw{A, B, Bp, M, H, Brot}
  \FastGeoDrawAngle[right]{B, H, Q}
  \FastGeoDrawAngle[right]{B, M, Brot}
  \FastGeoLabel[pos=above left]{A, Brot}
  \FastGeoLabel[pos=above right]{B}
  \FastGeoLabel[pos=below right]{Bp, H}
  \FastGeoLabel[pos=below]{M}
\end{fastgeopicture}

\medskip
\noindent\textbf{Kiểm chứng bài toán cực trị qua Phép Đối xứng Trục:}
\begin{itemize}
  \item Tính đối xứng bảo toàn khoảng cách: $MB = \FastGeoPrint[format=dec, precision=4]{dMB.value}$,
        $MB' = \FastGeoPrint[format=dec, precision=4]{dMBp.value}$.
  \item Độ dài đường đi ngắn nhất: $MA = \FastGeoPrint[format=dec, precision=4]{dMA.value}$,
        nên $MA + MB = AB' = \FastGeoPrint[format=dec, precision=4]{dABp_len.value}$.
  \item Tính thẳng hàng của $A, M, B'$:
    \FastGeoRelation{ type = collinear, of = {A, M, Bp} }{\textbf{Đạt cực trị: $A, M, B'$ thẳng hàng!}}{Chưa thẳng hàng.}
\end{itemize}
\end{document}
```

---

## Phần 4: Cẩm nang Gỡ rối & Bắt bệnh (Troubleshooting)

| STT | Lỗi / Triệu chứng thường gặp | Nguyên nhân gốc rễ | Cách khắc phục chuẩn xác |
|---|---|---|---|
| **1** | Khi dùng `type = rotate` hoặc `type = scale`, hình ảnh bay đến một vị trí rất xa ngoài khung hình dù tọa độ gốc rất nhỏ. | Quên khai báo khóa `center = O` (khi không ghi `center=`, hệ thống tự động lấy gốc tọa độ $(0, 0)$ làm tâm quay / tâm vị tự thay vì trọng tâm hay đỉnh của hình!). | Luôn ghi rõ `center = <tên_điểm>` trong các phép `rotate`, `reflect-point` và `scale` trừ khi bạn chủ ý muốn quay quanh gốc $O(0, 0)$. |
| **2** | Gọi `\FastGeoTransform{ ..., type = scale, ratio = 0 }` khiến đối tượng ảnh hoặc các phép tính tiếp theo bị lỗi hoặc `degenerate`. | Tỉ số vị tự $k = 0$ làm sụp đổ toàn bộ tam giác/đường tròn về một điểm suy biến (trái với định nghĩa phép vị tự $k \ne 0$). | Đảm bảo luôn truyền `ratio` khác `0` (dương hoặc âm, ví dụ `ratio = 0.5` hoặc `ratio = -2`). |
| **3** | Gọi `\FastGeoTransform{ ..., type = reflect-axis, axis = d }` bị báo thiếu hoặc sai kiểu (`wrong-type`). | Truyền nhầm tên 2 điểm `{A, B}` vào `axis=` thay vì ID của một đường thẳng (`Line` hoặc `Segment`), hoặc nhầm khóa `center=` với `axis=`. | Dựng đường thẳng/đoạn thẳng trục trước bằng `\FastGeoLine{ id = d, through = {A, B} }`, sau đó truyền `axis = d`. |
| **4** | Quay hình theo đề bài yêu cầu "quay $90^\circ$ theo chiều kim đồng hồ", nhưng ảnh lại xoay lên phía ngược lại. | Quy ước chuẩn toán học của `fastgeo` cho khóa `angle=` là **chiều dương ngược chiều kim đồng hồ** (Counter-Clockwise). | Để quay *theo chiều kim đồng hồ* một góc $90^\circ$, hãy truyền số âm: `angle = -90`. |
| **5** | Không đặt tên đỉnh cho tam giác ảnh sau khi gọi `\FastGeoTransform{ id = T2, of = T1, ... }` (khi viết `\FastGeoLabel{A'}` bị báo chưa định nghĩa `A'`). | Biến đổi cả tam giác `T1 -> T2` chỉ sinh đối tượng `Triangle` tên `T2` chứ không tự đặt tên riêng cho 3 đỉnh mới. | Nếu cần đặt nhãn riêng hay sử dụng trực tiếp một đỉnh ảnh $A'$ ở bước sau, hãy gọi thêm `\FastGeoTransform{ id = Ap, of = A, ... }` cho riêng điểm $A$, rồi dán nhãn qua `\FastGeoLabel[text={$A'$}]{Ap}`. |

---

## Phần 5: Bảng Tra Cứu Nhanh Cuối Bài (Quick Cheat Sheet)

| Phép biến hình Affine | Đoạn mã Copy-Paste chuẩn | Thuộc tính đầu ra & Lưu ý |
|---|---|---|
| Tịnh tiến theo vector `v` | `\FastGeoTransform{ id = P2, of = P1, type = translate, vector = v }` | Bảo toàn khoảng cách & kích thước |
| Tịnh tiến trực tiếp theo tọa độ `{dx, dy}` | `\FastGeoTransform{ id = T2, of = T1, type = translate, vector = {3, -1} }` | Tịnh tiến toàn bộ tam giác `T1` $\to$ `T2` |
| Quay quanh tâm `O` ngược chiều kim đồng hồ | `\FastGeoTransform{ id = T2, of = T1, type = rotate, center = O, angle = 90 }` | Dùng số âm (`angle = -60`) nếu quay thuận chiều kim đồng hồ |
| Đối xứng trục qua đường thẳng `d` | `\FastGeoTransform{ id = Bp, of = B, type = reflect-axis, axis = d }` | Giữ nguyên bán kính nếu `of` là `Circle` |
| Đối xứng tâm qua điểm `O` | `\FastGeoTransform{ id = D, of = A, type = reflect-point, center = O }` | Tiện lợi để dựng điểm đối xứng đường kính |
| Phép vị tự tâm `O` tỉ số $k$ | `\FastGeoTransform{ id = C2, of = C1, type = scale, center = O, ratio = -0.5 }` | Bán kính mới `C2.r` $= |k| \cdot \text{C1.r}$; diện tích mới $= k^2 \cdot S$ |
| Vẽ ảnh bằng `\FastGeoDraw` | `\FastGeoDraw[dashed, red]{T2, C2}` · `\FastGeoLabel[text={$A'$}]{Ap}` | Driver tự nhận diện mọi kiểu đối tượng ảnh |
