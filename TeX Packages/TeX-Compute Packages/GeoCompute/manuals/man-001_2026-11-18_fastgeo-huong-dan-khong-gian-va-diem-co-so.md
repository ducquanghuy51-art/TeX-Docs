# Cẩm nang Thực hành `fastgeo` — Nhóm 1: Thiết lập Không gian & Điểm cơ sở

**Tài liệu:** `MAN-001` · **Ngày biên soạn:** `2026-11-18` · **Tham chiếu chuẩn:** [`api/fastgeo-user-api.md`](../api/fastgeo-user-api.md)  
**Đối tượng:** Giáo viên Toán THCS/THPT, Tác giả Đề thi, Người biên soạn Tài liệu Giảng dạy LaTeX  
**Nhóm lệnh mục tiêu:** `\FastGeoSpace`, `\FastGeoPoint`, `\FastGeoVector`

> **Triết lý Khai báo (Declarative Geometry):** Trong `fastgeo`, bạn không cần tự tính tọa độ bằng tay rồi gõ `\draw (1.732, 2.5) ...`. Hãy tư duy như một người kiến trúc sư: **Định nghĩa điểm gốc $\to$ Đặt tên (`id`) $\to$ Nối tên sang các phép dựng/đo lường $\to$ Xuất hình một chạm bằng `\FastGeoDraw`**.

---

## Phần 1: Tổng quan & Luồng Tư duy của Nhóm Lệnh

### 1.1. Vai trò hình học trong chương trình Toán
**Nhóm 1 (Thiết lập Không gian & Điểm cơ sở)** là "nền móng" của mọi bản vẽ và bài toán hình học trong `fastgeo`:
- **Trong Hình học Phẳng (THCS & THPT):** Khởi tạo các đỉnh đa giác, điểm cho trước bằng tọa độ Đề-các (`coords`), tọa độ cực (`polar` — cực kỳ hữu ích khi dựng tam giác cân, tam giác đều, bài toán lượng giác lớp 10–11), dựng nhanh trung điểm (`midpoint`) và tâm tỉ cự (`barycenter` — chìa khóa giải quyết hàng loạt bài toán trọng tâm, điểm chia đoạn theo tỉ lệ $\overrightarrow{MA} + k\overrightarrow{MB} = \vec{0}$).
- **Trong Hình học Không gian & Tọa độ $Oxyz$ (THPT):** Chỉ định số chiều `dim = 3` và phép chiếu không gian (`projection = cabinet` theo chuẩn SGK Hình học 11, hoặc `ortho`, `isometric`, `perspective`), khởi tạo ngay các đỉnh hình chóp, lăng trụ, và vector chỉ phương/pháp tuyến trong $Oxyz$.
- **Trong Bồi dưỡng Học sinh giỏi & Đề thi:** Chuẩn hóa giao diện nét vẽ chuyên biệt cho đề thi in đen trắng (`theme = exam`) hoặc bài giảng trình chiếu (`theme = slide`), đồng thời khóa hạt giống `seed` để mọi hình vẽ ngẫu nhiên luôn tái lập ổn định giữa các lần biên dịch PDF.

### 1.2. Sơ đồ liên kết Dữ liệu (Mental Model)

Nhóm 1 là **điểm khởi phát duy nhất** cấp dữ liệu `id` đầu vào cho toàn bộ các nhóm dựng hình, giao điểm, đo lường, biến đổi và vẽ hình phía sau:

```mermaid
flowchart LR
    subgraph N1["NHÓM 1: Không gian & Điểm cơ sở"]
        SP["\FastGeoSpace<br/>(dim, theme, tol, on-error)"]
        PT["\FastGeoPoint<br/>(id = A, B, M, G...)"]
        VC["\FastGeoVector<br/>(id = vAB, u...)"]
        SP -.->|"áp đặt cấu hình"| PT
        PT -->|"from, to"| VC
    end

    N2["NHÓM 2: Dựng hình Cơ bản<br/>\FastGeoLine, \FastGeoSegment<br/>\FastGeoRay, \FastGeoCircle"]
    N3["NHÓM 3: Đa giác & Tam giác<br/>\FastGeoTriangle, \FastGeoPolygon"]
    N4["NHÓM 4 & 5: Cắt nhau, Quan hệ & Đo<br/>\FastGeoIntersection, \FastGeoRelation<br/>\FastGeoMeasure*"]
    N6["NHÓM 6: Biến đổi Affine<br/>\FastGeoTransform"]
    N7["NHÓM 7: Vẽ Hình TikZ<br/>\FastGeoDraw, \FastGeoLabel"]

    PT -->|"through, from, to, center"| N2
    PT -->|"vertices, center"| N3
    PT -->|"of, from, to"| N4
    VC -->|"vector (translate)"| N6
    PT -->|"center (rotate, scale, reflect)"| N6
    PT -->|"A, B, M"| N7
    VC -->|"vAB"| N7
```

### 1.3. Yêu cầu môi trường thực thi
- Gói lệnh cần nạp ở phần khai báo đầu tài liệu:
  ```latex
  \usepackage{fastgeo}
  \usepackage{fastgeo-tikz-driver}
  ```
- Mọi phần vẽ hình phải đặt trong môi trường:
  ```latex
  \begin{fastgeopicture}[<tùy chọn hiển thị như scale=0.8>]
    ...
  \end{fastgeopicture}
  ```
- **Lợi ích sống còn của `fastgeopicture`:** Mọi điểm `A, B, M` và cấu hình `\FastGeoSpace` tạo bên trong môi trường sẽ **tự động được thu dọn sạch** khi gặp `\end{fastgeopicture}`. Nhờ đó, trong một đề thi gồm 10 câu hình học, bạn có thể thoải mái dùng lại tên `A, B, C` ở cả 10 hình mà không bao giờ bị xung đột tọa độ hay lỗi trùng tên!

---

## Phần 2: Hướng dẫn Cắt lớp Từng Lệnh (Deep-Dive Command Guide)

---

### Lệnh 1: `\FastGeoSpace` — Cài đặt Không gian, Theme & Chính sách Sai số

#### 1. Tình huống sử dụng
Giáo viên cần sử dụng `\FastGeoSpace` ngay đầu tài liệu hoặc đầu từng hình vẽ khi muốn:
- Chuyển từ hình phẳng $Oxy$ (`dim = 2`) sang hình không gian $Oxyz$ (`dim = 3`) với phép chiếu xiên chuẩn SGK (`projection = cabinet`).
- Áp dụng đồng loạt phong cách đề thi in đen trắng (`theme = exam`) hay phong cách trình chiếu (`theme = slide`).
- Tinh chỉnh chế độ an toàn khi làm việc với các bài toán tham số động (`on-error = warn` để hình tự bỏ qua trường hợp hai đường thẳng song song mà vẫn biên dịch ra PDF).

#### 2. Cú pháp & Bảng Tham số Khai báo
```latex
\FastGeoSpace{ <key1> = <value1>, <key2> = <value2>, ... }
```

| Tên Key | Kiểu dữ liệu | Mặc định | Bắt buộc? | Giải thích chi tiết cho giáo viên |
|---|---|---|---|---|
| `dim` | Số nguyên | `2` | Không | `2`: mặt phẳng $Oxy$; `3`: không gian $Oxyz$. |
| `projection` | Từ khóa | `ortho` | Không | Cách chiếu hình 3D xuống mặt giấy: `cabinet` (xiên chuẩn SGK Việt Nam), `ortho` (trực giao), `isometric` (trục đo đều), `cavalier`, `perspective` (phối cảnh). |
| `theme` | Từ khóa | `default` | Không | Bộ giao diện nét vẽ & màu sắc: `default`, `textbook` (SGK), `exam` (nét mực đen sắc nét cho in ấn), `slide` (nét đậm màu tươi cho PowerPoint/Beamer). |
| `tol` | Số thực | `1e-6` | Không | Độ nhạy khi kiểm tra quan hệ (`\FastGeoRelation`): hai giá trị lệch nhau nhỏ hơn `tol` được xem là bằng nhau. |
| `on-error` | Từ khóa | `warn` | Không | `warn`: ghi cảnh báo vào log và cho phép PDF chạy tiếp (gán tọa độ lỗi là không xác định); `error`: dừng ngay khi gặp lỗi; `quiet`: im lặng hoàn toàn. |
| `overwrite` | Từ khóa | `allow` | Không | Khi gán lại một `id` đã có: `allow` (cho phép ghi đè), `warn` (cảnh báo), `error` (báo lỗi). |
| `seed` | Số nguyên | hệ thống | Không | Khóa bộ sinh ngẫu nhiên (ví dụ `seed = 2026`) để hình minh họa không bị nhảy vị trí mỗi lần ấn biên dịch. |

#### 3. Thuộc tính Đầu ra (Output Fields)
Lệnh `\FastGeoSpace` **không sinh đối tượng có `id`** và không có trường `.x` hay `.value`; nó thiết lập trạng thái vận hành cho các lệnh dựng hình tiếp theo. Nếu đặt bên trong `fastgeopicture`, cấu hình cũ tự động được khôi phục sau `\end{fastgeopicture}`.

#### 4. Ví dụ Tối giản (MWE)
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
% Thiết lập không gian 2D theo phong cách đề thi
\FastGeoSpace{ dim = 2, theme = exam, on-error = warn }

\begin{fastgeopicture}[scale=0.8]
  % Khởi tạo
  \FastGeoPoint{ id = O, coords = {0, 0} }
  \FastGeoPoint{ id = A, coords = {3, 0} }
  \FastGeoPoint{ id = B, coords = {0, 2} }
  % Dựng đoạn & đo khoảng cách
  \FastGeoSegment{ id = AB, from = A, to = B }
  \FastGeoMeasureDistance{ id = dAB, from = A, to = B }
  % Vẽ tự động theo theme = exam
  \FastGeoDraw{O, A, B, AB}
  \FastGeoLabel[pos=below left]{O}
  \FastGeoLabel[pos=below right]{A}
  \FastGeoLabel[pos=above left]{B}
\end{fastgeopicture}

Độ dài đoạn $AB = \FastGeoPrint{dAB.value}$.
\end{document}
```

#### 5. Mẹo Kỹ thuật (Pro-Tips)
- **Tạo đề thi không lo "vỡ" vòng lặp:** Khi vẽ một họ hình biến thiên, hãy luôn giữ `on-error = warn`. Nếu lỡ có trường hợp đường thẳng không cắt đường tròn, `\FastGeoDraw` sẽ tự động bỏ qua giao điểm đó và PDF vẫn ra sạch đẹp.
- **Cô lập cấu hình cho riêng 1 hình:** Đặt `\FastGeoSpace{ theme = slide }` ngay dòng đầu bên trong `\begin{fastgeopicture} ... \end{fastgeopicture}` thì các hình sau vẫn tự động giữ nguyên `theme = exam` của đề thi.

---

### Lệnh 2: `\FastGeoPoint` — Khởi tạo Điểm Phẳng, Không Gian, Cực, Trung Điểm & Tâm Tỉ Cự

#### 1. Tình huống sử dụng
Đây là lệnh được dùng **nhiều nhất** trong mọi bản vẽ Toán học:
- Khai báo nhanh các đỉnh tam giác, tứ giác, hình chóp trong tọa độ Đề-các 2D/3D.
- Dựng góc lượng giác, đa giác cân, hoặc điểm cách tâm một khoảng $R$ dưới một góc $\alpha$ bằng tọa độ cực (`polar`) mà không cần bấm máy tính $\cos\alpha, \sin\alpha$.
- Lấy trực tiếp trung điểm cạnh (`type = midpoint`) hoặc điểm chia tỉ lệ / trọng tâm / tâm tỉ cự $k_1 \overrightarrow{MA} + k_2 \overrightarrow{MB} + k_3 \overrightarrow{MC} = \vec{0}$ (`type = barycenter`).

#### 2. Cú pháp & Bảng Tham số Khai báo
```latex
\FastGeoPoint{ id = <tên_điểm>, <chế độ hoặc khóa tọa độ>, ... }
```

| Tên Key | Kiểu dữ liệu | Mặc định | Bắt buộc? | Giải thích chi tiết cho giáo viên |
|---|---|---|---|---|
| `id` | Tên định danh | — | **Có** | Tên duy nhất của điểm (vd: `A`, `M_1`, `G`). |
| `type` | Từ khóa | `pos` | Không | Kiểu dựng điểm:<br>• `pos`: tọa độ Đề-các (`coords`).<br>• `polar`: tọa độ cực (`polar`).<br>• `midpoint`: trung điểm 2 điểm (`of`).<br>• `barycenter`: tâm tỉ cự nhiều điểm (`of` + `weights`).<br>• `spherical` / `cylindrical`: tọa độ cầu / trụ 3D. |
| `coords` | Danh sách số | `{0, 0}` | Theo `type` | Tọa độ Đề-các `{x, y}` (2D) hoặc `{x, y, z}` (3D). Cho phép viết biểu thức toán như `{sqrt(3), 5/2}`. |
| `polar` | Cặp `{r, góc}` | — | Khi `polar` | Cặp `{bán_kính, góc_độ}` tính từ gốc $O$ và trục $+Ox$ (vd: `polar = {4, 60}`). Nếu viết `polar = {4, 60}` không cần ghi `type = polar`, hệ thống vẫn tự nhận diện! |
| `of` | Danh sách ID | — | Khi `midpoint`, `barycenter` | • Với `midpoint`: truyền cặp 2 điểm `{A, B}`.<br>• Với `barycenter`: truyền 2 hoặc nhiều điểm `{A, B, C, ...}`. |
| `weights` | Danh sách số | toàn `1` | Không | Bộ hệ số tỉ cự `{w1, w2, ...}` tương ứng với `of`. Ví dụ `of = {A, B}, weights = {2, 1}` cho điểm $M$ thỏa $2\overrightarrow{MA} + \overrightarrow{MB} = \vec{0}$ (tức $\overrightarrow{AM} = \frac{1}{3}\overrightarrow{AB}$). Tổng hệ số phải khác $0$. |

#### 3. Thuộc tính Đầu ra (Output Fields)
Mọi điểm `<id>` đều tự động cung cấp 5 trường dữ liệu:
- `<id>.x`, `<id>.y`, `<id>.z`: Hoành độ, tung độ, cao độ (nếu là điểm 2D thì `<id>.z` luôn bằng `0`).
- `<id>.norm`: Khoảng cách từ gốc tọa độ $O$ đến điểm `<id>`.
- `<id>.dim`: Trả về `2` (điểm phẳng) hoặc `3` (điểm không gian).

**Cách đọc và in kết quả ra bài giải PDF:**
- Dùng `\FastGeoValue{M.x}` để lấy số thô đưa vào tính toán biểu thức khác.
- Dùng `\FastGeoPrint{M.x}` (hoặc `\FastGeoPrint[format=surd]{B.y}`) để in đẹp thành phân số $\frac{5}{2}$ hay căn thức $\frac{\sqrt{3}}{2}$.

#### 4. Ví dụ Tối giản (MWE)
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
\begin{fastgeopicture}[scale=0.85]
  % 1. Khai báo điểm: Đề-các, Cực (tạo góc 60 độ bán kính 4), Trung điểm & Tỉ cự
  \FastGeoPoint{ id = A, coords = {0, 0} }
  \FastGeoPoint{ id = B, coords = {5, 0} }
  \FastGeoPoint{ id = C, polar  = {4, 60} }
  \FastGeoPoint{ id = M, type   = midpoint, of = {B, C} }
  \FastGeoPoint{ id = G, type   = barycenter, of = {A, B, C}, weights = {1, 1, 1} }

  % 2. Dựng tam giác và trung tuyến AM để vẽ
  \FastGeoTriangle{ id = T, vertices = {A, B, C} }
  \FastGeoSegment{ id = segAM, from = A, to = M }

  % 3. Vẽ một chạm
  \FastGeoDraw{T}
  \FastGeoDraw[dashed, blue]{segAM}
  \FastGeoDraw{A, B, C, M, G}
  \FastGeoLabel[auto=true]{A, B, C}
  \FastGeoLabel[pos=above right]{M}
  \FastGeoLabel[pos=below]{G}
\end{fastgeopicture}

Tọa độ đỉnh $C$: $x_C = \FastGeoPrint{C.x}$, $y_C = \FastGeoPrint[format=surd]{C.y}$;
trọng tâm $G(\FastGeoPrint{G.x};\, \FastGeoPrint[format=dec, precision=3]{G.y})$.
\end{document}
```

#### 5. Mẹo Kỹ thuật (Pro-Tips)
- **Dùng `barycenter` để tạo điểm chia đoạn bất kỳ:** Muốn lấy điểm $K$ thuộc đoạn $AB$ sao cho $KA = 3KB$, bạn không cần giải hệ hay chia tỉ số rườm rà — chỉ cần viết `\FastGeoPoint{ id = K, type = barycenter, of = {A, B}, weights = {1, 3} }` (vì $1\overrightarrow{KA} + 3\overrightarrow{KB} = \vec{0}$)!
- **Dựng tam giác có góc cho trước siêu tốc:** Với `A = {0,0}`, `B = {5,0}` và `C` dùng `polar = {4, 60}`, bạn có ngay tam giác $ABC$ biết $AB = 5$, $AC = 4$, $\widehat{A} = 60^\circ$ đúng chuẩn tuyệt đối không sai số làm tròn!

---

### Lệnh 3: `\FastGeoVector` — Khởi tạo Vector Chỉ phương, Tịnh tiến & Vector Đơn vị

#### 1. Tình huống sử dụng
Giáo viên cần `\FastGeoVector` khi:
- Vẽ các vector lực, vector vận tốc, hoặc minh họa phép cộng vector (quy tắc hình bình hành, quy tắc ba điểm) trong chương Vectơ lớp 10.
- Tạo sẵn vector chuẩn cho phép tịnh tiến (`\FastGeoTransform{ ..., type = translate, vector = v }`).
- Lấy vector đơn vị (`unit = true`) có độ dài bằng $1$ để tịnh tiến một điểm đi đúng một khoảng cách cố định dọc theo cạnh cho trước.

#### 2. Cú pháp & Bảng Tham số Khai báo
```latex
\FastGeoVector{ id = <tên_vector>, from = <A>, to = <B>, unit = true|false }
\FastGeoVector{ id = <tên_vector>, coords = {<vx>, <vy>[, <vz>]}, unit = true|false }
```

| Tên Key | Kiểu dữ liệu | Mặc định | Bắt buộc? | Giải thích chi tiết cho giáo viên |
|---|---|---|---|---|
| `id` | Tên định danh | — | **Có** | Tên vector mới tạo (dùng làm đầu vào cho phép tịnh tiến hoặc vẽ mũi tên). |
| `from` | ID Điểm | — | Có* | Điểm đầu (gốc) của vector. (*Bắt buộc khi khởi tạo từ 2 điểm*). |
| `to` | ID Điểm | — | Có* | Điểm cuối (ngọn) của vector. (*Bắt buộc khi khởi tạo từ 2 điểm*). |
| `coords` | Danh sách số | — | Có* | Tọa độ tự do `{vx, vy}` (2D) hoặc `{vx, vy, vz}` (3D) (*dùng thay cho `from`/`to`*). |
| `unit` | Boolean | `false` | Không | Đặt `unit = true` để tự động chia cả các thành phần cho độ dài vector, tạo ra vector đơn vị cùng hướng có độ dài đúng bằng $1$. |

#### 3. Thuộc tính Đầu ra (Output Fields)
- `<id>.x`, `<id>.y`, `<id>.z`: Ba tọa độ thành phần của vector ($z = 0$ trong 2D).
- `<id>.norm`: Độ dài (mô-đun) $\|\vec{v}\| = \sqrt{v_x^2 + v_y^2 + v_z^2}$.

#### 4. Ví dụ Tối giản (MWE)
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
\begin{fastgeopicture}[scale=0.85]
  % 1. Khởi tạo 3 điểm A, B, C và vector AB
  \FastGeoPoint{ id = A, coords = {0, 0} }
  \FastGeoPoint{ id = B, coords = {3, 1} }
  \FastGeoPoint{ id = C, coords = {1, 3} }
  \FastGeoVector{ id = vAB, from = A, to = B }

  % 2. Tịnh tiến điểm C theo vector vAB để tạo hình bình hành ABDC
  \FastGeoTransform{ id = D, of = C, type = translate, vector = vAB }
  \FastGeoPolygon{ id = Hbh, vertices = {A, B, D, C} }

  % 3. Đo độ dài vector AB
  \FastGeoSegment{ id = CD, from = C, to = D }

  % 4. Vẽ hình bình hành và mũi tên vector
  \FastGeoDraw[gray!50]{Hbh}
  \FastGeoDraw[->, very thick, blue]{vAB}
  \FastGeoDraw[->, thick, teal]{CD}
  \FastGeoDraw{A, B, C, D}
  \FastGeoLabel[pos=below left]{A}
  \FastGeoLabel[pos=below right]{B}
  \FastGeoLabel[pos=above left]{C}
  \FastGeoLabel[pos=above right]{D}
\end{fastgeopicture}

Độ dài vectơ $\overrightarrow{AB}$ là $|\overrightarrow{AB}| = \FastGeoPrint{vAB.norm}$.
\end{document}
```

#### 5. Mẹo Kỹ thuật (Pro-Tips)
- **Mẹo "Dịch chuyển một đoạn dài đúng $d$ theo tia $AB$":**
  1. Tạo vector đơn vị `\FastGeoVector{ id = u, from = A, to = B, unit = true }`.
  2. Lấy điểm $M$ nằm trên tia $AB$ cách $A$ một đoạn $d$ bằng cách truyền `coords = { d * \FastGeoValue{u.x}, d * \FastGeoValue{u.y} }` vào vector mới rồi tịnh tiến $A$.
- **Không dùng `unit = true` cho vector không:** Nếu lỡ đặt `from = A, to = A` kết hợp `unit = true`, vector có độ dài $0$ nên phép chia cho $0$ sẽ trả về tọa độ không xác định kèm cảnh báo `divide-by-zero`.

---

## Phần 3: Bài toán Thực tế Hoàn chỉnh (End-to-End Geometry Recipes)

Hai bài toán dưới đây minh họa sức mạnh phối hợp giữa **Nhóm 1** với **Nhóm 3 (Tam giác), Nhóm 4 (Cắt nhau & Quan hệ), Nhóm 5 (Đo lường), Nhóm 6 (Biến đổi)** và **Nhóm 7 (Vẽ TikZ)** trong đề thi thực tế.

### Bài toán 1: Đường tròn Euler & Kiểm chứng Hệ thức Trực tâm — Trọng tâm ($\overrightarrow{OH} = 3\overrightarrow{OG}$)
> **Đề bài:** Cho tam giác $ABC$ có $A(1;\, 4{,}5)$, $B(-3;\, 0)$ và đỉnh $C$ tạo bởi $\overrightarrow{BC}$ có phương ngang hay lấy từ tọa độ cực $C(4{,}2;\, 0)$. Hãy:
> 1. Dựng trung điểm $M$ của $BC$, tìm trọng tâm $G$, trực tâm $H$ và tâm ngoại tiếp $O$ của $\triangle ABC$.
> 2. Dựng đường thẳng Euler đi qua $O, G, H$ và kiểm chứng độ dài $OH = 3\,OG$ cùng tính thẳng hàng của ba điểm $O, G, H$.

```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
% BƯỚC 0: Thiết lập không gian chuẩn SGK (Nhóm 1)
\FastGeoSpace{ dim = 2, theme = textbook, on-error = warn }

\begin{fastgeopicture}[scale=0.75]
  % BƯỚC 1: Khởi tạo 3 đỉnh & trung điểm M bằng Nhóm 1 (\FastGeoPoint)
  \FastGeoPoint{ id = A, coords = {1, 4.5} }
  \FastGeoPoint{ id = B, coords = {-3, 0} }
  \FastGeoPoint{ id = C, coords = {4.2, 0} }
  \FastGeoPoint{ id = M, type = midpoint, of = {B, C} }

  % BƯỚC 2: Truyền id {A, B, C} sang Nhóm 3 (\FastGeoTriangle) để xuất O, H, đường tròn ngoại tiếp
  % Đồng thời tự tạo tâm tỉ cự G_bary bằng Nhóm 1 để đối chiếu với centroid G của tam giác
  \FastGeoPoint{ id = G_bary, type = barycenter, of = {A, B, C}, weights = {1, 1, 1} }
  \FastGeoTriangle{
    id       = TriABC,
    vertices = {A, B, C},
    centers  = { centroid = G, orthocenter = H, circumcenter = O },
    lines    = { euler = dEuler, altitudeA = hA },
    circles  = { circumcircle = CirO }
  }

  % BƯỚC 3: Tạo 2 vector OH và OG từ các tâm vừa sinh (Nhóm 1: \FastGeoVector)
  \FastGeoVector{ id = vOG, from = O, to = G }
  \FastGeoVector{ id = vOH, from = O, to = H }

  % BƯỚC 4: Dựng đoạn trung tuyến AM (Nhóm 2) & kiểm định độ dài (Nhóm 5)
  \FastGeoSegment{ id = segAM, from = A, to = M }
  \FastGeoSegment{ id = segBC, from = B, to = C }
  \FastGeoIntersection{ id = Ha, of = {hA, segBC} }

  % BƯỚC 5: Xuất toàn bộ hình ra TikZ một chạm (Nhóm 7)
  \FastGeoDraw[blue!10, fill=blue!5]{TriABC}
  \FastGeoDraw[teal]{CirO}
  \FastGeoDraw[dashed, gray]{segAM}
  \FastGeoDraw[dashed, purple]{hA}
  \FastGeoDraw[red, thick]{dEuler}
  \FastGeoDraw{A, B, C, M, G, H, O, Ha}
  \FastGeoDrawAngle[right]{A, Ha, C}
  \FastGeoLabel[auto=true]{A, B, C}
  \FastGeoLabel[pos=below]{M, Ha}
  \FastGeoLabel[pos=right]{G, H, O}
\end{fastgeopicture}

\medskip
\noindent\textbf{Kết quả kiểm chứng số học tự động:}
\begin{itemize}
  \item Khoảng cách $OG = \FastGeoPrint[format=dec, precision=4]{vOG.norm}$ và $OH = \FastGeoPrint[format=dec, precision=4]{vOH.norm}$ (tỉ lệ chính xác $OH = 3\,OG$).
  \item Kiểm tra thẳng hàng trên đường Euler (Nhóm 4):
    \FastGeoRelation{ type = collinear, of = {O, G, H} }
      {\textbf{Đúng: Ba điểm $O, G, H$ thẳng hàng!}}
      {Không thẳng hàng.}
\end{itemize}
\end{document}
```

---

### Bài toán 2: Định lý Menelaus & Điểm chia Tỉ lệ trên Tứ giác — Tam giác
> **Đề bài:** Cho tam giác $ABC$ có $A(0;\, 4)$, $B(-3;\, 0)$, $C(4;\, 0)$. Trên các cạnh $AB$ và $AC$ lấy các điểm $D, E$ thỏa mãn $2\overrightarrow{DA} + \overrightarrow{DB} = \vec{0}$ và $\overrightarrow{EA} + 3\overrightarrow{EC} = \vec{0}$. Gọi $F$ là giao điểm của đường thẳng $DE$ với đường thẳng $BC$. Hãy dựng hình hoàn chỉnh và kiểm tra xem $D, E, F$ có thẳng hàng không, đồng thời đo khoảng cách $BF$ và diện tích $\triangle ADE$.

```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
\FastGeoSpace{ dim = 2, theme = exam, on-error = warn }

\begin{fastgeopicture}[scale=0.8]
  % BƯỚC 1: Khởi tạo tam giác và 2 điểm chia cạnh D, E bằng tâm tỉ cự (Nhóm 1)
  \FastGeoPoint{ id = A, coords = {0, 4} }
  \FastGeoPoint{ id = B, coords = {-3, 0} }
  \FastGeoPoint{ id = C, coords = {4, 0} }
  % 2*DA + 1*DB = 0 -> weights = {2, 1}
  \FastGeoPoint{ id = D, type = barycenter, of = {A, B}, weights = {2, 1} }
  % 1*EA + 3*EC = 0 -> weights = {1, 3}
  \FastGeoPoint{ id = E, type = barycenter, of = {A, C}, weights = {1, 3} }

  % BƯỚC 2: Dựng hai đường thẳng vô hạn BC và DE (Nhóm 2) rồi cắt nhau tại F (Nhóm 4)
  \FastGeoLine{ id = dBC, through = {B, C} }
  \FastGeoLine{ id = dDE, through = {D, E} }
  \FastGeoIntersection{ id = F, of = {dBC, dDE} }

  % BƯỚC 3: Đóng khung các đa giác cần tô & đo diện tích (Nhóm 3 & Nhóm 5)
  \FastGeoTriangle{ id = TriABC, vertices = {A, B, C} }
  \FastGeoTriangle{ id = TriADE, vertices = {A, D, E} }
  \FastGeoSegment{ id = segCF, from = C, to = F }
  \FastGeoSegment{ id = segEF, from = E, to = F }
  \FastGeoMeasureArea{ id = S_ADE, of = TriADE }
  \FastGeoMeasureDistance{ id = lenBF, from = B, to = F }

  % BƯỚC 4: Vẽ trọn vẹn hình vẽ định lý Menelaus
  \FastGeoDraw[fill=gray!15]{TriADE}
  \FastGeoDraw[thick]{TriABC}
  \FastGeoDraw[dashed]{segCF, segEF}
  \FastGeoDraw{A, B, C, D, E, F}
  \FastGeoLabel[auto=true]{A, B, C}
  \FastGeoLabel[pos=above left]{D}
  \FastGeoLabel[pos=above right]{E}
  \FastGeoLabel[pos=below right]{F}
\end{fastgeopicture}

\medskip
\noindent\textbf{Phân tích số liệu bài toán:}
\begin{itemize}
  \item Diện tích $\triangle ADE$: $S_{ADE} = \FastGeoPrint{S_ADE.value}$; khoảng cách $BF = \FastGeoPrint{lenBF.value}$.
  \item Kiểm chứng tính thẳng hàng $D, E, F$:
    \FastGeoRelation{ type = collinear, of = {D, E, F} }
      {\textbf{Thẳng hàng chuẩn xác (Định lý Menelaus được kiểm chứng).}}
      {Không thẳng hàng.}
\end{itemize}
\end{document}
```

---

## Phần 4: Cẩm nang Gỡ rối & Bắt bệnh (Troubleshooting)

| STT | Lỗi / Triệu chứng thường gặp | Nguyên nhân gốc rễ | Cách khắc phục chuẩn xác |
|---|---|---|---|
| **1** | Giao điểm hoặc điểm biến mất trên hình vẽ, kèm cảnh báo `divide-by-zero` hoặc `bad-coordinates` trong log. | Truyền `weights = {1, -1}` vào `\FastGeoPoint{ type = barycenter }` (tổng trọng số bằng $0$), hoặc dựng `\FastGeoVector{ unit = true }` với hai điểm trùng nhau `from = A, to = A`. | Đảm bảo tổng các phần tử trong `weights` khác $0$ ($\sum w_i \ne 0$). Khi tạo vector đơn vị, đảm bảo `from` và `to` là hai điểm phân biệt. |
| **2** | Hình 2 đột nhiên nhận nhầm tọa độ hoặc cấu hình nét vẽ của Hình 1 ở trang trước. | Dựng điểm trực tiếp ngoài `fastgeopicture` (khiến biến sống toàn cục suốt tài liệu) hoặc gọi `\FastGeoSpace` ở ngoài rồi quên đặt lại. | Luôn bọc mỗi hình vẽ bên trong cặp `\begin{fastgeopicture} ... \end{fastgeopicture}`. Mọi `id` và cấu hình `\FastGeoSpace` bên trong sẽ được cô lập và tự dọn khi đóng môi trường. |
| **3** | Cảnh báo `undefined-point` hoặc `unknown-object` khi dùng `\FastGeoVector` hoặc `\FastGeoLine`. | Dùng tên một điểm `A` trước khi khai báo `\FastGeoPoint{ id = A, ... }`, hoặc viết nhầm chữ hoa/thường (vd khai báo `id = m1` nhưng lại gọi `M1`), hoặc gọi biến đã bị đóng bởi `\end{fastgeopicture}` trước đó. | Khai báo các điểm gốc theo thứ tự từ trên xuống dưới; kiểm tra phân biệt chữ hoa/thường của `id`; các điểm dùng chung cho nhiều hình hãy đặt trước mọi `fastgeopicture`. |
| **4** | Cảnh báo `several-modes` hoặc điểm mới sinh luôn nằm tại gốc $(0, 0)$. | Ghi đồng thời cả hai chế độ loại trừ lẫn nhau trong một lệnh `\FastGeoPoint` (ví dụ ghi vừa `coords = {1, 2}` vừa `polar = {3, 45}`). | Trong mỗi lệnh `\FastGeoPoint`, chỉ chọn **một** chế độ dựng duy nhất (`coords`, hoặc `polar`, hoặc `type = midpoint`, hoặc `type = barycenter`). |
| **5** | Hình vẽ 3D bị chiếu phẳng dẹt thành một đoạn thẳng hoặc sai tỉ lệ nét sâu SGK. | Quên bật `dim = 3` và `projection = cabinet` trong `\FastGeoSpace` ở đầu hình không gian. | Thêm `\FastGeoSpace{ dim = 3, projection = cabinet }` ngay đầu môi trường `fastgeopicture` trước khi dựng hình chóp / lăng trụ. |

---

## Phần 5: Bảng Tra Cứu Nhanh Cuối Bài (Quick Cheat Sheet)

| Nhu cầu thực tế của giáo viên | Đoạn mã Copy-Paste chuẩn | Trường đầu ra chính |
|---|---|---|
| Cài đặt môi trường vẽ đề thi (2D) | `\FastGeoSpace{ dim = 2, theme = exam, on-error = warn }` | *(Áp dụng trạng thái)* |
| Cài đặt không gian SGK lớp 11 (3D) | `\FastGeoSpace{ dim = 3, projection = cabinet, theme = textbook }` | *(Áp dụng phép chiếu)* |
| Khai báo điểm tọa độ Đề-các | `\FastGeoPoint{ id = A, coords = {1, 4} }` | `A.x`, `A.y`, `A.z`, `A.norm`, `A.dim` |
| Khai báo điểm theo khoảng cách & góc cực | `\FastGeoPoint{ id = B, polar = {5, 60} }` | `B.x`, `B.y`, `B.norm` |
| Lấy trung điểm đoạn $AB$ | `\FastGeoPoint{ id = M, type = midpoint, of = {A, B} }` | `M.x`, `M.y`, `M.z` |
| Điểm chia đoạn $2\overrightarrow{KA}+3\overrightarrow{KB}=\vec{0}$ | `\FastGeoPoint{ id = K, type = barycenter, of = {A, B}, weights = {2, 3} }` | `K.x`, `K.y`, `K.z` |
| Trọng tâm tam giác $ABC$ | `\FastGeoPoint{ id = G, type = barycenter, of = {A, B, C}, weights = {1, 1, 1} }` | `G.x`, `G.y`, `G.z` |
| Khai báo vector $\overrightarrow{AB}$ | `\FastGeoVector{ id = vAB, from = A, to = B }` | `vAB.x`, `vAB.y`, `vAB.z`, `vAB.norm` |
| Khai báo vector đơn vị cùng hướng $\overrightarrow{AB}$ | `\FastGeoVector{ id = uAB, from = A, to = B, unit = true }` | `uAB.x`, `uAB.y`, `uAB.norm` ($=1$) |
| Đọc số thực thuần / In đẹp căn thức | `\FastGeoValue{A.x}` · `\FastGeoPrint[format=surd]{B.y}` | Số thô / Chuỗi toán học |
| Vẽ điểm, vector & đặt nhãn tự động | `\FastGeoDraw{A, B, M}` · `\FastGeoDraw[->]{vAB}` · `\FastGeoLabel{A, B, M}` | *(Hiển thị trên TikZ)* |
