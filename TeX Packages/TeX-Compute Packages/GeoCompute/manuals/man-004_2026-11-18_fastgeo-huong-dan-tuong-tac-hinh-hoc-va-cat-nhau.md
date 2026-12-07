# Cẩm nang Thực hành `fastgeo` — Nhóm 4: Tương tác Hình học & Cắt nhau

**Tài liệu:** `MAN-004` · **Ngày biên soạn:** `2026-11-18` · **Tham chiếu chuẩn:** [`api/fastgeo-user-api.md`](../api/fastgeo-user-api.md)  
**Tài liệu tiên quyết:** [`MAN-001` (Nhóm 1)](./man-001_2026-11-18_fastgeo-huong-dan-khong-gian-va-diem-co-so.md) · [`MAN-002` (Nhóm 2)](./man-002_2026-11-18_fastgeo-huong-dan-dung-hinh-co-ban.md) · [`MAN-003` (Nhóm 3)](./man-003_2026-11-18_fastgeo-huong-dan-dung-hinh-nang-cao.md)  
**Đối tượng:** Giáo viên Toán THCS/THPT, Tác giả Đề thi & Chuyên đề Bồi dưỡng HSG  
**Nhóm lệnh mục tiêu:** `\FastGeoIntersection`, `\FastGeoRelation`

> **Triết lý Khai báo (Declarative Geometry):** Trong dựng hình truyền thống bằng TikZ, để lấy giao điểm hai đường thẳng hay đường tròn cắt nhau, giáo viên thường phải giải hệ phương trình ra giấy rồi gõ tọa độ gần đúng vào mã nguồn. Với `fastgeo`, bạn **định nghĩa hình gốc bằng `id` (Nhóm 2, 3) $\to$ Giao nhau bằng `\FastGeoIntersection` $\to$ Kiểm chứng tính chất bằng `\FastGeoRelation` $\to$ Dùng ngay điểm giao để đo đạc hoặc vẽ tiếp bằng `\FastGeoDraw`**.

---

## Phần 1: Tổng quan & Luồng Tư duy của Nhóm Lệnh

### 1.1. Vai trò hình học trong chương trình Toán
**Nhóm 4 (Tương tác Hình học & Cắt nhau)** đóng vai trò "khớp nối giải tích" biến những đường nét tĩnh thành các đối tượng biết tương tác và tự chứng minh:
- **Tìm giao điểm chính xác tuyệt đối (`\FastGeoIntersection`):** Tìm giao của hai đường thẳng, hai đoạn thẳng, đường–tia, đường cắt đường tròn, hoặc hai đường tròn cắt nhau. Nếu hình thay đổi tọa độ đỉnh, toàn bộ giao điểm tự động dịch chuyển theo mà không phải tính lại tay.
- **Tự động kiểm định đề thi & sinh lời giải thông minh (`\FastGeoRelation`):** Cho phép kiểm tra tự động 6 quan hệ cốt lõi: *song song* (`parallel`), *vuông góc* (`perp`), *thẳng hàng* (`collinear`), *đồng viên* (`concyclic`), *đồng quy* (`concurrent`) và *tiếp xúc* (`tangent`). Giáo viên có thể dùng ngay trong file đề thi để đảm bảo 100% số liệu đề bài không bị sai sót trước khi in ấn!

### 1.2. Sơ đồ liên kết Dữ liệu (Mental Model)

Nhóm 4 đứng ở vị trí trung tâm: nhận **Đường, Đoạn, Tia, Đường tròn, Điểm** từ Nhóm 1, 2, 3 làm đầu vào; sau đó sinh ra **Điểm giao mới** hoặc **Nhánh kết luận Đúng/Sai** truyền cho Nhóm 5 (Đo lường), Nhóm 6 (Biến đổi) và Nhóm 7 (Vẽ TikZ):

```mermaid
flowchart LR
    N123["NHÓM 1, 2, 3: Đối tượng gốc<br/>\FastGeoPoint, \FastGeoVector<br/>\FastGeoLine, \FastGeoSegment, \FastGeoRay<br/>\FastGeoCircle, \FastGeoTriangle"]
    subgraph N4["NHÓM 4: Tương tác & Cắt nhau"]
        INT["\FastGeoIntersection<br/>(id = P hoặc out = {P1, P2})<br/>Cắt đường–đường, đường–tròn, tròn–tròn"]
        REL["\FastGeoRelation<br/>(parallel, perp, collinear,<br/>concyclic, concurrent, tangent)"]
    end
    N5["NHÓM 5: Đo lường<br/>\FastGeoMeasureDistance<br/>\FastGeoMeasureAngle / Area"]
    N6["NHÓM 6: Biến đổi Affine<br/>\FastGeoTransform"]
    N7["NHÓM 7: Vẽ Hình TikZ<br/>\FastGeoDraw, \FastGeoDrawAngle<br/>\FastGeoLabel"]
    TXT["Văn bản Lời giải PDF<br/>(Nhánh Đúng / Sai)"]

    N123 -->|"of = {obj1, obj2}"| INT
    N123 -->|"of = {obj1, obj2, ...}"| REL
    INT -->|"Điểm P, P1, P2"| N5
    INT -->|"Điểm P, P1, P2"| N6
    INT -->|"P, P1, P2"| N7
    REL -->|"Kết quả Đúng/Sai"| TXT
```

### 1.3. Yêu cầu môi trường thực thi
- Khai báo hai gói ở phần mở đầu tài liệu:
  ```latex
  \usepackage{fastgeo}
  \usepackage{fastgeo-tikz-driver}
  ```
- Đặt các lệnh dựng giao điểm và vẽ hình bên trong môi trường cô lập:
  ```latex
  \begin{fastgeopicture}[<tùy chọn hiển thị như scale=0.8>]
    ...
  \end{fastgeopicture}
  ```
- *(Lưu ý với `\FastGeoRelation`: Lệnh kiểm tra quan hệ có thể đặt **bên trong** `fastgeopicture` để xét biến của riêng hình đó, hoặc đặt **ngay ngoài** sau khi kết thúc tính toán nếu các đối tượng được tạo ở phạm vi ngoài).*

---

## Phần 2: Hướng dẫn Cắt lớp Từng Lệnh (Deep-Dive Command Guide)

---

### Lệnh 1: `\FastGeoIntersection` — Tìm Giao điểm Đường – Đường, Đường – Tròn & Tròn – Tròn

#### 1. Tình huống sử dụng
Giáo viên cần `\FastGeoIntersection` trong hầu hết mọi bước dựng hình trung gian:
- Tìm giao điểm hai đường chéo tứ giác, giao điểm đường cao với cạnh đối diện (chân đường cao), hoặc giao điểm hai đường kéo dài (ví dụ bài toán Menelaus, Ceva).
- Tìm **1 hoặc 2 giao điểm** khi một đường thẳng (hoặc tia) cắt đường tròn (ví dụ tìm hai đầu mút dây cung, giao điểm cát tuyến).
- Tìm hai giao điểm của **hai đường tròn cắt nhau** (ví dụ dựng hai tiếp điểm từ một điểm ngoài đường tròn nhờ đường tròn đường kính $OM$).

#### 2. Cú pháp & Bảng Tham số Khai báo
```latex
% Trường hợp có 1 giao điểm (hoặc chỉ lấy 1 nghiệm bằng solution=)
\FastGeoIntersection{ id = <P>, of = {<obj1>, <obj2>}, solution = 1|2 }

% Trường hợp có tối đa 2 giao điểm (đường–tròn hoặc tròn–tròn)
\FastGeoIntersection{ out = {<P1>, <P2>}, of = {<obj1>, <obj2>} }
```

| Tên Key | Kiểu dữ liệu | Mặc định | Bắt buộc? | Giải thích chi tiết cho giáo viên |
|---|---|---|---|---|
| `id` | ID Điểm | — | Có* | Tên của giao điểm duy nhất (*khi cắt 2 đường, hoặc dùng kèm `solution=` khi cắt đường tròn*). |
| `out` | Cặp `{P1, P2}` | — | Có* | Khai báo cặp tên 2 giao điểm khi cắt đường tròn (*dùng thay cho `id=` khi cần lấy cả hai nghiệm*). |
| `of` | Cặp `{obj1, obj2}` | — | **Có** | Hai đối tượng tương tác với nhau. Hỗ trợ 3 cặp kiểu:<br>1. `(Line/Segment/Ray, Line/Segment/Ray)`<br>2. `(Line/Segment/Ray, Circle)`<br>3. `(Circle, Circle)` |
| `solution` | `1` \| `2` | `1` | Không | Chọn nghiệm thứ nhất hay thứ hai khi bạn dùng khóa `id=` cho cặp giao có 2 nghiệm (đường–tròn hoặc tròn–tròn). |

#### 3. Thuộc tính Đầu ra (Output Fields)
- Mỗi điểm tạo ra (`<id>`, hoặc cả `<P1>` và `<P2>` trong `out=`) là một **Điểm (`Point`)** hoàn chỉnh mang đầy đủ các trường: `<P>.x`, `<P>.y`, `<P>.z`, `<P>.norm`, `<P>.dim`.
- **Cơ chế bảo vệ an toàn khi không cắt nhau:** Nếu hai đường thẳng song song, đường thẳng không cắt đường tròn, hoặc đoạn thẳng/tia kết thúc trước khi chạm đối tượng kia, tọa độ điểm giao tự động mang trạng thái không xác định kèm 1 cảnh báo nhẹ; lệnh `\FastGeoDraw` sẽ tự động bỏ qua điểm này mà **không làm sập quá trình biên dịch TikZ**.
- **In tọa độ ra PDF:** Dùng `\FastGeoPrint{P.x}`, `\FastGeoPrint{P.y}` (hoặc `\FastGeoPrint[format=surd]{M.x}`).

#### 4. Ví dụ Tối giản (MWE)
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
\FastGeoSpace{ dim = 2, on-error = warn }

\begin{fastgeopicture}[scale=0.8]
  % 1. Khởi tạo đường tròn K tâm O bán kính 3 và đường thẳng d qua A, B
  \FastGeoPoint{ id = O, coords = {0, 0} }
  \FastGeoCircle{ id = K, center = O, radius = 3 }
  \FastGeoPoint{ id = A, coords = {-4, -1} }
  \FastGeoPoint{ id = B, coords = {4, 2} }
  \FastGeoLine{ id = d, through = {A, B} }

  % 2. Tìm cả 2 giao điểm M, N của đường d và đường tròn K
  \FastGeoIntersection{ out = {M, N}, of = {d, K} }

  % 3. Dựng đường vuông góc từ O xuống d và tìm trung điểm dây H bằng giao điểm
  \FastGeoLine{ id = dPerp, point = O, perp = d }
  \FastGeoIntersection{ id = H, of = {d, dPerp} }

  % 4. Vẽ bằng \FastGeoDraw
  \FastGeoDraw[blue]{K}
  \FastGeoDraw{d}
  \FastGeoDraw[dashed, red]{dPerp}
  \FastGeoDraw{O, M, N, H}
  \FastGeoDrawAngle[right]{O, H, N}
  \FastGeoLabel[pos=below left]{O}
  \FastGeoLabel[pos=above left]{M}
  \FastGeoLabel[pos=above right]{N}
  \FastGeoLabel[pos=below right]{H}
\end{fastgeopicture}

Giao điểm thứ nhất: $M(\FastGeoPrint[format=dec, precision=3]{M.x};\, \FastGeoPrint[format=dec, precision=3]{M.y})$,
chân đường vuông góc: $H(\FastGeoPrint[format=dec, precision=3]{H.x};\, \FastGeoPrint[format=dec, precision=3]{H.y})$.
\end{document}
```

#### 5. Mẹo Kỹ thuật (Pro-Tips)
- **Tạo sẵn hai nhánh ngay từ đầu với `out = {P1, P2}`:** Khi dựng đường cắt đường tròn mà không chắc nhánh nào nằm bên trái/trên hay dưới, dùng `out = {P1, P2}` lấy cả hai điểm cùng lúc tiện hơn rất nhiều so với gọi 2 lần `solution=1`, `solution=2`.
- **Phân biệt `Line` với `Segment`/`Ray` khi cắt nhau:** Nếu bạn truyền hai `\FastGeoSegment`, `\FastGeoIntersection` chỉ trả về giao điểm khi điểm cắt nằm **bên trong cả hai đoạn thẳng**. Muốn tìm giao điểm nằm trên phần kéo dài của cạnh, hãy dùng `\FastGeoLine`!

---

### Lệnh 2: `\FastGeoRelation` — Kiểm chứng Quan hệ Hình học & Rẽ nhánh Tự động

#### 1. Tình huống sử dụng
Giáo viên cần `\FastGeoRelation` khi:
- Soạn tài liệu **chứng minh tự động / bài giảng tương tác**: Tự động kiểm chứng tính chất hình học sau khi dựng (ví dụ kiểm tra 3 điểm có thẳng hàng theo định lý Menelaus/Simson, 4 điểm có cùng thuộc một đường tròn, 3 đường thẳng có đồng quy hay không).
- Thẩm định bộ đề thi: Đảm bảo hai đường thẳng chọn bằng tọa độ thực sự song song hoặc vuông góc, hoặc đường thẳng vừa dựng thực sự tiếp xúc với đường tròn trong phạm vi sai số `tol`.

#### 2. Cú pháp & Bảng Tham số Khai báo
```latex
\FastGeoRelation{ type = <loại_quan_hệ>, of = {<obj1>, <obj2>, ...}, tol = <sai_số> }
  { <Nội dung hiển thị nếu ĐÚNG> }
  { <Nội dung hiển thị nếu SAI> }
```

| Tên Key | Kiểu dữ liệu | Mặc định | Bắt buộc? | Giải thích chi tiết cho giáo viên |
|---|---|---|---|---|
| `type` | Từ khóa | — | **Có** | Tên quan hệ cần kiểm tra (gồm 6 loại):<br>• `parallel`: Kiểm tra 2 đường (`Line`/`Segment`/`Ray`) song song.<br>• `perp`: Kiểm tra 2 đường hoặc 2 vector vuông góc.<br>• `collinear`: Kiểm tra từ 3 điểm trở lên thẳng hàng.<br>• `concyclic`: Kiểm tra từ 4 điểm trở lên đồng viên (cùng nằm trên 1 đường tròn).<br>• `concurrent`: Kiểm tra từ 3 đường thẳng trở lên đồng quy (hoặc cùng song song).<br>• `tangent`: Kiểm tra tiếp xúc giữa (Đường, Đường tròn) hoặc (Đường tròn, Đường tròn). |
| `of` | Danh sách ID | — | **Có** | Danh sách các đối tượng tham gia kiểm tra (đúng tối thiểu 2, 3, hoặc 4 đối tượng tùy theo `type`). |
| `tol` | Số thực | từ `\FastGeoSpace` | Không | Ngưỡng dung nạp sai số riêng cho phép kiểm tra này (mặc định $10^{-6}$). |

#### 3. Thuộc tính Đầu ra (Output Fields)
Lệnh `\FastGeoRelation` **không tạo đối tượng mới có `id`**; kết quả kiểm tra được dùng để **thực thi trực tiếp nhánh `<Nếu Đúng>` hoặc `<Nếu Sai>`** ngay tại vị trí đặt lệnh trong văn bản LaTeX (có thể in chữ đậm, công thức toán học, hoặc ghi chú kiểm định).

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
  \FastGeoCircle{ id = Cir, center = O, radius = 2.5 }

  % Đường tròn tâm O bán kính 2.5; đường thẳng d: y = 2.5 (coeffs: 0*x + 1*y - 2.5 = 0)
  \FastGeoLine{ id = d, coeffs = {0, 1, -2.5} }
  \FastGeoIntersection{ id = T, of = {d, Cir} }

  % Ba điểm kiểm tra thẳng hàng: A(-2, 2.5), T(0, 2.5), B(3, 2.5)
  \FastGeoPoint{ id = A, coords = {-2, 2.5} }
  \FastGeoPoint{ id = B, coords = {3, 2.5} }
  \FastGeoSegment{ id = OT, from = O, to = T }

  \FastGeoDraw[blue]{Cir}
  \FastGeoDraw{d, OT, O, A, T, B}
  \FastGeoDrawAngle[right]{O, T, B}
  \FastGeoLabel[pos=below]{O}
  \FastGeoLabel[pos=above]{A, T, B}

  % Đặt kiểm chứng ngay trước khi đóng fastgeopicture hoặc dùng trực tiếp
\end{fastgeopicture}

% Hoặc kiểm tra lại với các đối tượng khai báo ngoài fastgeopicture:
\FastGeoPoint{ id = P1, coords = {0, 0} }
\FastGeoPoint{ id = P2, coords = {3, 4} }
\FastGeoCircle{ id = C, center = P1, radius = 5 }
\FastGeoLine{ id = rP, through = {P1, P2} }
\FastGeoLine{ id = tanL, point = P2, perp = rP }

\noindent
1. Kiểm tra tiếp xúc:
\FastGeoRelation{ type = tangent, of = {tanL, C} }
  {\textbf{Đường thẳng \texttt{tanL} tiếp xúc với đường tròn $C$ tại $P_2$.}}
  {Không tiếp xúc.}

\medskip\noindent
2. Kiểm tra vuông góc bán kính:
\FastGeoRelation{ type = perp, of = {rP, tanL} }
  {\textbf{Bán kính $P_1P_2$ vuông góc với tiếp tuyến!}}
  {Không vuông góc.}
\end{document}
```

#### 5. Mẹo Kỹ thuật (Pro-Tips)
- **Kiểm tra 4, 5 hoặc 6 điểm bất kỳ cùng lúc:** Với `collinear` hoặc `concyclic`, bạn có thể truyền danh sách nhiều hơn số tối thiểu (ví dụ `of = {A, B, C, D, E}`) — hệ thống kiểm tra **tất cả các điểm trong danh sách** chứ không chỉ 3 hay 4 điểm đầu tiên!
- **Lưu ý phạm vi khi in nhận xét dưới hình vẽ:** Vì mọi `id` tạo bên trong `\begin{fastgeopicture} ... \end{fastgeopicture}` sẽ bị dọn sạch sau `\end{fastgeopicture}`, nếu bạn muốn chạy `\FastGeoRelation` ở đoạn văn bản **phía dưới hình** thì hãy đặt các lệnh khai báo tính toán (`\FastGeoPoint`, `\FastGeoLine`, `\FastGeoCircle`, `\FastGeoIntersection`) **ngay phía trước** `\begin{fastgeopicture}`, rồi bên trong khung hình chỉ giữ lệnh `\FastGeoDraw` và `\FastGeoLabel`!

---

## Phần 3: Bài toán Thực tế Hoàn chỉnh (End-to-End Geometry Recipes)

### Bài toán 1: Đường thẳng Simson — Kiểm chứng Thẳng hàng & Đồng viên (Chuyên đề HSG / Olympic)
> **Đề bài:** Cho tam giác nhọn không cân $ABC$ có $A(1;\, 4)$, $B(-3;\, 0)$, $C(3{,}5;\, 0)$ nội tiếp đường tròn $(O)$. Lấy một điểm $P$ nằm trên $(O)$ theo phương góc $145^\circ$ tính từ tâm $O$. Hạ lần lượt ba hình chiếu vuông góc $D, E, F$ của $P$ xuống ba đường thẳng cạnh $BC, CA, AB$.
> 1. Dựng toàn bộ hình vẽ hoàn chỉnh kèm các đường cao hạ từ $P$ và đường thẳng Simson đi qua $D, E, F$.
> 2. Tự động kiểm chứng bốn điểm $A, B, C, P$ đồng viên và ba chân đường vuông góc $D, E, F$ thẳng hàng!

```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
\FastGeoSpace{ dim = 2, theme = textbook, on-error = warn }

% ĐẶT PHẦN KHỞI TẠO & TÍNH TOÁN Ở ĐÂY ĐỂ CÓ THỂ IN NHẬN XÉT \FastGeoRelation DƯỚI HÌNH
% Bước 1: Khởi tạo 3 đỉnh tam giác (Nhóm 1) và đường tròn ngoại tiếp (Nhóm 3)
\FastGeoPoint{ id = A, coords = {1.0, 4.0} }
\FastGeoPoint{ id = B, coords = {-3.0, 0.0} }
\FastGeoPoint{ id = C, coords = {3.5, 0.0} }
\FastGeoTriangle{
  id       = TriABC,
  vertices = {A, B, C},
  centers  = { circumcenter = O },
  circles  = { circumcircle = CirO }
}

% Bước 2: Lấy 1 điểm P nằm trên (O) bằng cách bắn tia từ O góc 145 độ cắt CirO (Nhóm 2 + Nhóm 4)
\FastGeoRay{ id = rayOP, from = O, angle = 145 }
\FastGeoIntersection{ id = P, of = {rayOP, CirO} }

% Bước 3: Dựng 3 đường thẳng chứa 3 cạnh (Nhóm 2)
\FastGeoLine{ id = dBC, through = {B, C} }
\FastGeoLine{ id = dCA, through = {C, A} }
\FastGeoLine{ id = dAB, through = {A, B} }

% Bước 4: Hạ 3 đường vuông góc từ P xuống dBC, dCA, dAB và tìm 3 chân D, E, F (Nhóm 2 + Nhóm 4)
\FastGeoLine{ id = pD, point = P, perp = dBC }
\FastGeoLine{ id = pE, point = P, perp = dCA }
\FastGeoLine{ id = pF, point = P, perp = dAB }
\FastGeoIntersection{ id = D, of = {dBC, pD} }
\FastGeoIntersection{ id = E, of = {dCA, pE} }
\FastGeoIntersection{ id = F, of = {dAB, pF} }

% Bước 5: Nối các đoạn phụ trợ & đường thẳng Simson DE (Nhóm 2)
\FastGeoLine{ id = dSimson, through = {D, E} }
\FastGeoSegment{ id = segPD, from = P, to = D }
\FastGeoSegment{ id = segPE, from = P, to = E }
\FastGeoSegment{ id = segPF, from = P, to = F }
\FastGeoSegment{ id = segDF, from = D, to = F }

\begin{fastgeopicture}[scale=0.72]
  % Bước 6: Vẽ toàn bộ bằng \FastGeoDraw (Nhóm 7)
  \FastGeoDraw[blue!10, fill=blue!5]{TriABC}
  \FastGeoDraw[teal]{CirO}
  \FastGeoDraw[gray!50, dashed]{dAB, dCA, dBC}
  \FastGeoDraw[dashed, purple]{segPD, segPE, segPF}
  \FastGeoDraw[very thick, red]{segDF}
  \FastGeoDraw{A, B, C, O, P, D, E, F}
  \FastGeoDrawAngle[right]{P, D, C}
  \FastGeoDrawAngle[right]{P, E, C}
  \FastGeoDrawAngle[right]{P, F, B}
  \FastGeoLabel[auto=true]{A, B, C}
  \FastGeoLabel[pos=above left]{P, F}
  \FastGeoLabel[pos=below]{D}
  \FastGeoLabel[pos=above right]{E}
  \FastGeoLabel[pos=right]{O}
\end{fastgeopicture}

\medskip
\noindent\textbf{Kết luận tự động từ \texttt{\textbackslash FastGeoRelation}:}
\begin{itemize}
  \item Kiểm tra vị trí điểm $P$:
    \FastGeoRelation{ type = concyclic, of = {A, B, C, P} }
      {\textbf{Đúng: Bốn điểm $A, B, C, P$ cùng nằm trên một đường tròn.}}
      {Không đồng viên.}
  \item Kiểm tra Định lý Simson:
    \FastGeoRelation{ type = collinear, of = {D, E, F} }
      {\textbf{Đúng: Ba chân đường vuông góc $D, E, F$ thẳng hàng trên đường Simson!}}
      {Không thẳng hàng.}
\end{itemize}
\end{document}
```

---

### Bài toán 2: Hai Tiếp tuyến Cắt nhau từ Điểm Ngoài, Tiếp xúc & Đồng quy Ba Đường (Đề thi Lớp 10)
> **Đề bài:** Cho đường tròn $(O; R = 2{,}4)$ tâm $O(0;\, 0)$ và điểm $M(5;\, 0{,}5)$ nằm ngoài đường tròn.
> 1. Dựng đường tròn đường kính $OM$ cắt $(O)$ tại hai tiếp điểm $T_1, T_2$.
> 2. Dựng hai tiếp tuyến $MT_1, MT_2$ và đường thẳng nối hai tiếp điểm $T_1 T_2$.
> 3. Dựng đường tròn ngoại tiếp tam giác $MT_1T_2$ và ba đường trung tuyến của $\triangle MT_1T_2$.
> 4. Kiểm chứng tự động: $MT_1$ tiếp xúc với $(O)$ (`tangent`), $OT_1 \perp MT_1$ (`perp`), $OM \perp T_1T_2$ (`perp`), và ba trung tuyến của $\triangle MT_1T_2$ đồng quy (`concurrent`) tại trọng tâm $G$!

```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{fastgeo}
\usepackage{fastgeo-tikz-driver}

\begin{document}
\FastGeoSpace{ dim = 2, theme = exam, on-error = warn }

% Bước 1: Khởi tạo O, M, đường tròn (O) và đường tròn đường kính OM (Nhóm 1 + Nhóm 2)
\FastGeoPoint{ id = O, coords = {0, 0} }
\FastGeoPoint{ id = M, coords = {5.0, 0.5} }
\FastGeoCircle{ id = CirO,  center = O, radius = 2.4 }
\FastGeoCircle{ id = CirOM, diameter = {O, M} }

% Bước 2: Giao điểm 2 đường tròn -> hai tiếp điểm T1, T2 (Nhóm 4)
\FastGeoIntersection{ out = {T1, T2}, of = {CirO, CirOM} }

% Bước 3: Dựng hai tiếp tuyến, hai bán kính, dây T1T2 & đoạn OM (Nhóm 2)
\FastGeoLine{ id = tan1, through = {M, T1} }
\FastGeoLine{ id = tan2, through = {M, T2} }
\FastGeoSegment{ id = segMT1, from = M, to = T1 }
\FastGeoSegment{ id = segMT2, from = M, to = T2 }
\FastGeoSegment{ id = segOT1, from = O, to = T1 }
\FastGeoSegment{ id = segOT2, from = O, to = T2 }
\FastGeoSegment{ id = segOM,  from = O, to = M }
\FastGeoSegment{ id = segT1T2, from = T1, to = T2 }
\FastGeoIntersection{ id = H, of = {segOM, segT1T2} }

% Bước 4: Dựng tam giác MT1T2 để xuất 3 trung điểm cạnh & 3 đường trung tuyến (Nhóm 3 + Nhóm 1)
\FastGeoTriangle{
  id       = TriMT,
  vertices = {M, T1, T2},
  centers  = { centroid = G }
}
\FastGeoPoint{ id = M_12, type = midpoint, of = {T1, T2} }
\FastGeoPoint{ id = M_1M, type = midpoint, of = {M, T1} }
\FastGeoPoint{ id = M_2M, type = midpoint, of = {M, T2} }
\FastGeoLine{ id = medM, through = {M, M_12} }
\FastGeoLine{ id = med1, through = {T1, M_2M} }
\FastGeoLine{ id = med2, through = {T2, M_1M} }

\begin{fastgeopicture}[scale=0.8]
  % Bước 5: Vẽ hình tổng hợp (Nhóm 7)
  \FastGeoDraw[blue]{CirO}
  \FastGeoDraw[gray!40, dashed]{CirOM}
  \FastGeoDraw[thick]{segMT1, segMT2, segT1T2}
  \FastGeoDraw[dashed]{segOT1, segOT2, segOM}
  \FastGeoDraw{O, M, T1, T2, H, G}
  \FastGeoDrawAngle[right]{O, T1, M}
  \FastGeoDrawAngle[right]{O, T2, M}
  \FastGeoLabel[pos=below left]{O}
  \FastGeoLabel[pos=right]{M}
  \FastGeoLabel[pos=above]{T1}
  \FastGeoLabel[pos=below]{T2}
  \FastGeoLabel[pos=above right]{H, G}
\end{fastgeopicture}

\medskip
\noindent\textbf{Bộ kiểm chứng tự động (Nhóm 4 — \texttt{\textbackslash FastGeoRelation}):}
\begin{enumerate}
  \item Tiếp xúc đường tròn:
    \FastGeoRelation{ type = tangent, of = {tan1, CirO} }
      {\textbf{Đạt: \texttt{tan1} tiếp xúc $(O)$ tại $T_1$.}}
      {Không tiếp xúc.}
  \item Vuông góc tiếp tuyến — bán kính:
    \FastGeoRelation{ type = perp, of = {segOT1, tan1} }
      {\textbf{Đạt: $OT_1 \perp MT_1$.}}
      {Không vuông góc.}
  \item Vuông góc đường nối tâm — dây tiếp điểm:
    \FastGeoRelation{ type = perp, of = {segOM, segT1T2} }
      {\textbf{Đạt: $OM \perp T_1T_2$ tại $H$.}}
      {Không vuông góc.}
  \item Đồng quy ba trung tuyến của $\triangle MT_1T_2$:
    \FastGeoRelation{ type = concurrent, of = {medM, med1, med2} }
      {\textbf{Đạt: Ba đường thẳng trung tuyến đồng quy!}}
      {Không đồng quy.}
\end{enumerate}
\end{document}
```

---

## Phần 4: Cẩm nang Gỡ rối & Bắt bệnh (Troubleshooting)

| STT | Lỗi / Triệu chứng thường gặp | Nguyên nhân gốc rễ | Cách khắc phục chuẩn xác |
|---|---|---|---|
| **1** | Hai đường thẳng vẽ ra cắt nhau rõ ràng nhưng `\FastGeoIntersection` không sinh điểm giao (kèm cảnh báo `no-intersection`). | Một trong hai (hoặc cả hai) đối tượng truyền vào là `\FastGeoSegment` hoặc `\FastGeoRay`, và điểm cắt nằm **ngoài đoạn nối** hai đầu mút. | Đổi đối tượng từ `\FastGeoSegment` sang `\FastGeoLine` nếu cần tìm giao điểm trên phần kéo dài của cạnh. |
| **2** | Khi dựng 2 đường thẳng song song hoặc 2 đường tròn rời nhau, gọi `\FastGeoIntersection` khiến các bước đo/vẽ phía sau gặp lỗi hoặc không hiện. | Quên bật chế độ an toàn `on-error = warn`, hoặc cố đọc số thô từ điểm giao không tồn tại để truyền vào một phép tính thủ công khác. | Đặt `\FastGeoSpace{ on-error = warn }`, đồng thời vẽ mọi đối tượng bằng `\FastGeoDraw` (driver sẽ tự bỏ qua điểm không xác định một cách êm ái). |
| **3** | Đường thẳng cắt đường tròn có 2 giao điểm $M, N$, nhưng dùng `id = P` chỉ lấy được một điểm và không đúng điểm cần tìm. | Mặc định `id=` chỉ nhận 1 điểm theo `solution = 1` (nhánh thứ nhất) và bỏ qua nhánh còn lại (`solution = 2`). | Dùng `out = {M, N}` để sinh cả 2 điểm cùng lúc, hoặc thử đổi `solution = 2` nếu dùng `id=`. |
| **4** | Gọi `\FastGeoRelation{ type = concyclic, of = {A, B, C} }` hoặc `type = parallel, of = {d1, d2, d3}` bị báo lỗi sai số lượng (`wrong-type` / thiếu phần tử). | Số lượng đối tượng truyền vào `of=` không đúng quy định của từng `type`: `concyclic` cần **ít nhất 4 điểm**, `collinear` và `concurrent` cần **ít nhất 3 đối tượng**, còn `parallel`/`perp`/`tangent` nhận **2 đối tượng**. | Kiểm tra lại bảng yêu cầu đối số của `type`: `parallel` (2), `perp` (2), `tangent` (2), `collinear` ($\ge 3$), `concurrent` ($\ge 3$), `concyclic` ($\ge 4$). |
| **5** | Tính bằng `\FastGeoRelation` cho kết quả "Không thẳng hàng / Không vuông góc" dù theo lý thuyết hình học phải đúng. | Tọa độ các điểm đầu vào được tính tay bằng số thập phân làm tròn quá thô (vd ghi `1.73` thay vì `sqrt(3)`), vượt quá ngưỡng sai số `tol = 1e-6`. | Luôn dùng biểu thức chính xác (như `sqrt(3)`, `1/3`) khi khởi tạo điểm gốc hoặc sinh điểm bằng phép dựng hình của `fastgeo`; nếu buộc phải dùng số gần đúng, nới lỏng `tol = 1e-3`. |

---

## Phần 5: Bảng Tra Cứu Nhanh Cuối Bài (Quick Cheat Sheet)

| Tác vụ tương tác & kiểm chứng | Đoạn mã Copy-Paste chuẩn | Đầu ra / Kết quả |
|---|---|---|
| Giao điểm hai đường / đoạn / tia | `\FastGeoIntersection{ id = I, of = {d1, d2} }` | Điểm `I` (`I.x`, `I.y`, `I.z`) |
| Giao đường thẳng & đường tròn (cả 2 điểm) | `\FastGeoIntersection{ out = {M, N}, of = {d, Cir} }` | Hai điểm `M`, `N` |
| Giao hai đường tròn (lấy riêng nhánh 1 hoặc 2) | `\FastGeoIntersection{ id = P, of = {C1, C2}, solution = 2 }` | Điểm `P` ở nhánh 2 |
| Kiểm tra 2 đường song song | `\FastGeoRelation{ type = parallel, of = {d1, d2} }{Đúng}{Sai}` | Thực thi nhánh tương ứng |
| Kiểm tra 2 đường / vector vuông góc | `\FastGeoRelation{ type = perp, of = {d1, d2} }{Đúng}{Sai}` | Thực thi nhánh tương ứng |
| Kiểm tra từ 3 điểm thẳng hàng | `\FastGeoRelation{ type = collinear, of = {A, B, C} }{Đúng}{Sai}` | Thực thi nhánh tương ứng |
| Kiểm tra từ 4 điểm đồng viên | `\FastGeoRelation{ type = concyclic, of = {A, B, C, D} }{Đúng}{Sai}` | Thực thi nhánh tương ứng |
| Kiểm tra từ 3 đường đồng quy | `\FastGeoRelation{ type = concurrent, of = {d1, d2, d3} }{Đúng}{Sai}` | Thực thi nhánh tương ứng |
| Kiểm tra tiếp xúc (đường–tròn / tròn–tròn) | `\FastGeoRelation{ type = tangent, of = {d, Cir}, tol = 1e-6 }{Đúng}{Sai}` | Thực thi nhánh tương ứng |
