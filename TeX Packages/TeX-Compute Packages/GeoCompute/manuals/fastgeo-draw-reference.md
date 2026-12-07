# `fastgeo-draw.sty`: lớp vẽ trung lập cho backend `fastgeo`

**Phiên bản** `0.2.0` (ngày `2026/11/12`); cần `fastgeo.sty` có `\GeoIfDefined` và `\GeoSetupPush` (các lệnh này thêm sau 2.3.0, sẽ nằm trong 2.4).
Kế hoạch: `plans/01_2026-11-12_0815_ke-hoach-frontend-styles.md`, Pha 2. Theme có từ 0.2.0 (Pha 3, mục "Theme" dưới đây); các lệnh vẽ của `fastgeo.sty` đọc theme từ Pha 4 (xem "Lệnh nào đọc phần tử nào").

## Vai trò

`fastgeo.sty` tính toán; `fastgeo-draw.sty` vẽ cái đã tính bằng TikZ và cho một gói giao diện (sách, đề thi) hai thứ nó cần:

1. một môi trường hình có **phạm vi đối tượng riêng** và **cấu hình `\GeoSetup` riêng**;
2. các lệnh vẽ **bỏ qua** đối tượng không xác định thay vì để TikZ dừng vì `nan` (`Unknown function nan`).

Gói chỉ dùng API công khai của fastgeo (`docs/api-conventions.md`, mục "Backend API"); `python qa/lint_frontend.py` kiểm tra điều đó cho chính tệp này.

```latex
\usepackage{fastgeo-draw}      % nạp cả fastgeo và tikz
```

## Môi trường `geofigure`

```latex
\begin{geofigure}[<tùy chọn tikzpicture>]
  ...
\end{geofigure}
```

Là một `tikzpicture` (mọi tùy chọn của `tikzpicture`, ví dụ `scale=0.8`, đi thẳng vào đó) cộng với:

- **Phạm vi đối tượng**: các đối tượng tạo trong hình bị quên khi hình kết thúc (`\GeoScopeBegin`/`\GeoScopeEnd`); đối tượng tạo trước hình còn nguyên. Hai hình liền nhau dùng lại cùng id `P`, `Q` với tọa độ khác nhau.
- **Cấu hình riêng**: `\GeoSetupPush` ở đầu, `\GeoSetupPop` ở cuối. `\GeoSetup` của fastgeo có hiệu lực toàn cục, kể cả trong nhóm TeX; trong `geofigure` thì giá trị (ví dụ `tol`, `on-error`, `legacy-zero`) trở lại như cũ khi hình kết thúc.
- Khóa `theme=<tên>`: theme của riêng hình này (xem "Theme").

Tên đối tượng không được giải phóng (`\GeoScopeEnd` chỉ làm chúng không đọc được): dùng lại id trong các hình.

## Lệnh vẽ (đối tượng phẳng)

Mọi lệnh có dạng `\GeoDraw...[<tùy chọn>]{<danh sách đối tượng>}`. Tùy chọn không phải khóa của lệnh là **tùy chọn TikZ**: `\GeoDrawSegment[red, thick]{A,B}`.

| Lệnh | Vẽ | Khóa riêng | Đối tượng cần |
|---|---|---|---|
| `\GeoDrawPoint{A,B,...}` | chấm tròn tại mỗi điểm | `size=<độ dài>` (mặc định `1.4pt`) | điểm |
| `\GeoDrawSegment{A,B}` | đoạn `AB` | `extend=<d>`: kéo dài thêm `d` ở cả hai đầu | đúng hai điểm |
| `\GeoDrawStraight{L}` | đường thẳng `L` dưới dạng đoạn dài | `length=<d>`: `d` mỗi bên của điểm gốc (mặc định 8) | đúng một đường thẳng 2D |
| `\GeoDrawCircle{K1,K2,...}` | đường tròn | | đường tròn phẳng |
| `\GeoDrawArc{Ar1,...}` | cung | | cung phẳng |
| `\GeoDrawPolygon{A,B,C,...}` | đa giác khép kín | | ít nhất ba điểm |
| `\GeoDrawLabel{A,B,...}` | tên điểm là một `node` (`$A$`) | `pos=<neo TikZ>` (mặc định `above right`), `text=<mã>` thay tên | điểm |

Khác với `\GeoDrawLine` có sẵn trong `fastgeo.sty` (vẽ đường qua hai điểm `A, B`), `\GeoDrawStraight` nhận một **đối tượng đường thẳng** (kể cả đường tạo bằng `radical-axis`...), việc mà `\GeoDrawLine{L_rad}` không làm được.

### Đối tượng không hợp lệ

| Tình huống | Kết quả |
|---|---|
| đối tượng không tồn tại, hoặc không xác định (`nan`) | **một cảnh báo** cho mỗi đối tượng đó, đối tượng đó bị bỏ qua; các đối tượng còn lại vẫn được vẽ (lệnh nhiều đối tượng) |
| sai loại (`\GeoDrawCircle{A}` với `A` là điểm; `\GeoDrawStraight{K}`; `\GeoDrawArc{A}`) | một cảnh báo `... is not a circle/a line/an arc`, bỏ qua |
| đối tượng không phẳng (3D) | một cảnh báo, bỏ qua |
| sai số lượng (`\GeoDrawSegment{A,B,C}`, `\GeoDrawPolygon{A,B}`) | một cảnh báo, **không vẽ gì** |

Không trường hợp nào là lỗi: tài liệu luôn biên dịch tiếp. Cảnh báo có dạng `Package fastgeo-draw Warning` (khác `Package fastgeo Warning` của backend).

## Theme (từ 0.2.0)

Một theme gán tùy chọn TikZ cho từng **phần tử** của hình; gói giao diện (sách, đề thi) định nghĩa theme của mình rồi chọn nó, các lệnh vẽ không đổi.

```latex
\GeoDefineTheme{exam}{segment={thick}, point={fill=black}, circle={dashed}, inherits=default}
\GeoTheme{exam}                          % theme của cả tài liệu, từ điểm này trở đi
\begin{geofigure}[theme=book]            % chỉ trong hình này
```

| Lệnh | Việc làm |
|---|---|
| `\GeoDefineTheme{<tên>}{<khóa>}` | định nghĩa theme; tên đã có: **một cảnh báo** và giữ định nghĩa cũ (không đè âm thầm) |
| `\GeoTheme{<tên>}` | chọn theme cho cả tài liệu; tên chưa có: một cảnh báo, giữ theme hiện tại |
| `geofigure` với `theme=<tên>` | chọn theme chỉ trong hình; hết hình trở về theme của tài liệu; tên chưa có: một cảnh báo, dùng theme của tài liệu |
| `\GeoThemeStyle{<phần tử>}` | (khai triển được) tùy chọn của phần tử trong theme hiện hành |

**Phần tử** (khóa của `\GeoDefineTheme`): `point`, `point label`, `segment`, `line`, `polygon`, `circle`, `arc`, `fill`, `angle mark`, `right angle mark`, `equal tick`, `leader`, `legend`, `locus plot`, và bảy kiểu in đen trắng `primary`, `secondary`, `auxiliary`, `locus`, `aux point`, `locus point`. Khóa khác: một cảnh báo, bỏ qua. `inherits=<theme>` (theme phải đã có, không thì một cảnh báo): các phần tử theme không đặt lấy từ theme cha.

**Ba tầng**: phần tử do theme tự đặt, rồi do theme cha (`inherits`, kể cả cha của cha), rồi theme `default`. Việc kế thừa được chốt lúc định nghĩa (phần tử của cha được chép vào), nên theme cha không đổi về sau. Đặt một phần tử bằng `{}` là xóa nó, không rơi về cha.

**Cách đọc**: lệnh vẽ đặt tùy chọn của phần tử trước tùy chọn ở lần gọi, nên tùy chọn ghi ở lần gọi luôn thắng (`\GeoDrawSegment[green]{A,B}` xanh lá dù theme nói đỏ). Mỗi phần tử còn là kiểu TikZ `/geo/<theme>/<phần tử>` (`\draw[/geo/exam/segment] ...`), và các kiểu cũ `geo primary`, `geo secondary`, `geo auxiliary`, `geo locus`, `geo point`, `geo aux point`, `geo locus point` theo theme hiện hành.

**Theme `default`** có đúng các giá trị mà `fastgeo.sty` đang gõ cứng trong mã (kiểm thử `qa/test_theme.py` đọc từ `src/` và so từng giá trị): `primary`, `secondary`, `auxiliary`, `locus`, `point`, `aux point`, `locus point`, `leader` (`gray!60, thin`), `locus plot` (`blue, thick`); các phần tử còn lại để trống (TikZ mặc định).

**Lệnh nào của `fastgeo.sty` đọc phần tử nào** (từ Pha 4; chỉ khi `fastgeo-draw.sty` được nạp và `themes` đang bật):

| Lệnh | Giá trị mặc định lấy từ phần tử | Tùy chọn ở lần gọi |
|---|---|---|
| `\GeoDrawLine` | `line` | `style=` thay hẳn |
| `\GeoMarkRightAngle` | `right angle mark` (nét) và `fill` (màu tô, một **tên màu**; để trống thì không tô) | `style=`, `fill=` thay hẳn |
| `\GeoMarkAngle` | `angle mark` (các cung) | `style=` thay hẳn; `label-style` chưa theo theme |
| `\GeoMarkEqualSegments` | `equal tick` | `style=` thay hẳn |
| `\GeoAutoLabel` | `point label` (kiểu nút nhãn), `leader` (đường dẫn; mặc định `gray!60, thin`) | `style=` (hay `node-style=`), `leader-style=` thay hẳn |
| `\GeoLocusPlot` | `locus plot` (mặc định `blue, thick`) | tùy chọn đầu tiên (`[red,thick]`) hay `style=` thay hẳn |
| `\GeoActivateLayers`, `\GeoActivatePrintStyles` | không đặt lại các kiểu `geo point`, `geo primary`, `geo secondary`, `geo auxiliary`, `geo locus`, `geo aux point`, `geo locus point`; các kiểu này là bí danh của phần tử cùng tên | |

Phần tử `legend` chưa có lệnh nào đọc (`\GeoPrintLegend` không có kiểu TikZ gõ cứng). Vì theme `default` có đúng các giá trị gõ cứng, **một tài liệu không chọn theme cho trang giống hệt trước** (`qa/test_legacy_defaults.py` so với SVG ghi trước Pha 4).

**Tắt theme**: `\GeoSetup{themes=false}` (cũng do `compat=2.1` và `compat=2.2` đặt; `compat=2.3` bật lại): các lệnh trên dùng lại giá trị gõ cứng. `\GeoSetupPush/Pop` lưu và khôi phục `themes`. Lưu ý: nếu `\GeoActivatePrintStyles` được gọi khi `themes=false`, nó đặt các kiểu `geo ...` bằng giá trị cũ và chúng không tự đổi lại thành bí danh khi bật `themes` về sau.

## Viết gói giao diện của riêng bạn

`examples/themes/` có hai gói thật (`fastgeo-theme-book.sty`: màu, nét mảnh, nhãn nghiêng; `fastgeo-theme-exam.sty`: đen trắng, nét đậm, nhãn lớn, không dùng màu), khuôn mẫu có chú thích `TEMPLATE-theme.sty` để chép, và `demo_two_styles.tex` (cùng một hình USAMO 2025 bài 4 vẽ một lần, hiển thị bằng hai theme, in đủ mã nguồn). Một gói giao diện chỉ làm ba việc: nạp `fastgeo-draw`; `\GeoDefineTheme` với tên theme của riêng mình; và cho những gì theme không giữ được (các **số**, như số cung của ký hiệu góc hay cỡ ký hiệu góc vuông) dưới dạng lệnh nhỏ của gói (`\BookMarkAngle` = `\GeoMarkAngle[arcs=2,...]`). Hai gói tên khác nhau cùng nạp thì không cảnh báo, theme trùng tên là một cảnh báo (giữ bản đầu), thứ tự nạp không ảnh hưởng trang. `python qa/lint_frontend.py` kiểm tra gói không dùng tên riêng của fastgeo; `python qa/test_theme_packages.py` kiểm tra hai gói mẫu (theme `exam` không có màu nào ngoài thang xám, đọc từ SVG).

## Ví dụ

```latex
\documentclass{article}
\usepackage{fastgeo-draw}
\begin{document}
\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={1,3}}
\GeoLine{id=L,through={A,C}}\GeoCircle{id=K,center=A,radius=2}
\GeoArc{id=Ar,center=A,radius=3,start-angle=10,end-angle=80}
\begin{geofigure}[scale=0.8]
  \GeoDrawPolygon{A,B,C}
  \GeoDrawSegment[extend=1, red]{A,B}
  \GeoDrawStraight[length=3, blue]{L}
  \GeoDrawCircle[green!50!black]{K}
  \GeoDrawArc[orange, thick]{Ar}
  \GeoDrawPoint{A,B,C}
  \GeoDrawLabel[pos=below]{A,B,C}
\end{geofigure}
\end{document}
```

## Kiểm thử

| Kiểm thử | Lệnh | Kiểm tra |
|---|---|---|
| Nạp gói | `python qa/qa.py run -k draw/d00` | nạp riêng, sau/trước `fastgeo`, trước `tikz`: 0 lỗi, 0 cảnh báo |
| `geofigure` | `python qa/qa.py run -k draw/d01` | cùng id ở hai hình, phạm vi, `tol` không rò ra ngoài hình |
| Lệnh vẽ | `python qa/test_draw.py [--engine xelatex]` | 26 ca: đếm đường vẽ (qua SVG), cảnh báo, nhãn trên trang |
| Định nghĩa theme | `python qa/qa.py run -k draw/d02` | ba tầng (của theme, của cha, `default`), xóa phần tử, kiểu `/geo/...` |
| Theme trên hình | `python qa/test_theme.py [--engine xelatex]` | 13 ca: màu và độ dày nét theo theme của từng hình (qua SVG), không rò sang hình sau, tùy chọn ở lần gọi thắng, cảnh báo; và `default` so với mã nguồn |
| Ranh giới | `python qa/lint_frontend.py` | gói không dùng tên riêng của fastgeo |
| Một kiểu một định nghĩa | `python qa/lint_styles.py` | không kiểu TikZ nào được định nghĩa hai lần trong `src/` và gói vẽ |

## Chưa có (kế hoạch)

Hai gói giao diện mẫu (Pha 5); một chương trong sổ tay và đóng gói CTAN (Pha 6).
Chỉ vẽ đối tượng phẳng; chưa có chiếu 3D (dùng `\GeoExportTikZ` của fastgeo).
