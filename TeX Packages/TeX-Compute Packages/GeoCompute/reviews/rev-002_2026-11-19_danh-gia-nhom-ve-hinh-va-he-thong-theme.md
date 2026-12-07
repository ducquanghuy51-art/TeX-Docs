# Kiểm toán Kiến trúc & Công thái học API: Nhóm Lệnh Vẽ Hình, Xuất TikZ và Hệ thống Theme (`fastgeo` v2.4.0+ & `fastgeo-draw` v0.2.0)

- **Mã báo cáo:** `rev-002`
- **Ngày kiểm toán:** `2026-11-19`
- **Phạm vi mã nguồn đối chiếu (100% Read-Only):** `src/fastgeo-draw.code.tex` (1,275 dòng), `fastgeo-draw.sty` (491 dòng), `src/fastgeo-export.code.tex` (529 dòng), `src/fastgeo-extra.code.tex` (dòng 2309–2441), `src/fastgeo-point.code.tex` (dòng 35–148), `api/api-002_fastgeo-user-reference.md` (Nhóm 9.1 & 9.2), `docs/fastgeo-draw-reference.md`.

---

## Phần 1: Tóm tắt Điều hành & Bản đồ Hỗn loạn Hiện tại (Executive Summary)

### 1.1. Bảng Chấm điểm Tổng quan (Thang 10)

| Tiêu chí đánh giá | Điểm | Chẩn đoán thẳng thắn |
|---|---:|---|
| **Tính hệ thống (Systemic Coherence)** | **4.0 / 10** | Bị chia cắt thành 2 thế giới (`9.1` trong `fastgeo.sty` và `9.2` trong `fastgeo-draw.sty`) với 2 triết lý đối lập, ranh giới trách nhiệm gãy khúc. |
| **Tính nhất quán cú pháp (Syntax Consistency)** | **3.5 / 10** | "Tâm thần phân liệt cú pháp": nửa dùng `style={...}`, nửa truyền thẳng `<TikZ opts>`; cùng 1 khái niệm dùng 3 tên khóa khác nhau; trộn `-` và `_`. |
| **Độ dễ nhớ / Chống lú lẫn (Learnability)** | **4.0 / 10** | Bẫy đặt tên chết người: `\GeoDrawLine` (vẽ đoạn kéo dài từ 2 điểm) vs `\GeoDrawSegment` vs `\GeoDrawStraight` (mới vẽ object `line2d`); 2 lệnh nhãn `\GeoAutoLabel` vs `\GeoDrawLabel`. |
| **Độ bao phủ đối tượng (Coverage)** | **4.5 / 10** | Bỏ rơi `Triangle`, `Conic` (`Ellipse`/`Hyperbola`/`Parabola`), `Sector`, `Vector`, `Ray` và **toàn bộ 3D** (`Point3D`, `Line3D`, `Plane`, `Sphere`) ở tầng vẽ trực tiếp. |
| **Chất lượng Theme Engine** | **5.0 / 10** | Cơ chế kế thừa (`inherits=`) gọn nhưng 20 phần tử trộn lẫn 3 tầng trừu tượng; chỉ có 1 theme `default`; các role style (`primary`, `secondary`...) tách rời khỏi lệnh vẽ cơ bản. |

### 1.2. Top 7 Bất ổn Nghiêm trọng Nhất cho Người dùng (Giáo viên Toán)

1. **Bẫy đặt tên `\GeoDrawLine` vs `\GeoDrawStraight`:** Người dùng dựng `\GeoLine{id=L,...}` rồi gọi `\GeoDrawLine{L}` sẽ **lỗi ngay lập tức**, vì `\GeoDrawLine` (`src/fastgeo-draw.code.tex:372`) lại đòi **2 điểm** `{A,B}`, còn muốn vẽ object đường thẳng `L` phải gọi `\GeoDrawStraight{L}` (`fastgeo-draw.sty:369`).
2. **Hai chuẩn truyền TikZ đối lập nhau trong cùng 1 hình:** `\GeoMarkAngle[style={red}]{A,B,C}` bắt buộc bọc trong `style={...}`, nhưng ngay dòng dưới `\GeoDrawSegment[red]{A,B}` lại truyền thẳng `red` (nếu viết `style={red}` vào `\GeoDrawSegment` sẽ lỗi TikZ!).
3. **Đơn vị `size=` đánh lừa thị giác:** `\GeoMarkRightAngle[size=0.22]` tính theo **đơn vị tọa độ hình học**, trong khi `\GeoDrawPoint[size=1.4pt]` tính theo **đơn vị chiều dài TeX (`pt`)** — đổi sang `size=3` ở `\GeoDrawPoint` bị lỗi thiếu đơn vị hoặc chấm khổng lồ.
4. **Sửa `primary` trong Theme nhưng hình không đổi:** Trong `\GeoDefineTheme`, 7 kiểu vai trò (`primary`, `secondary`, `auxiliary`...) và 6 kiểu hình học (`segment`, `line`, `circle`, `polygon`, `arc`, `point`) nằm ngang hàng nhau. Sửa `primary={blue, thick}` hoàn toàn **vô tác dụng** với `\GeoDrawSegment` hay `\GeoDrawCircle` trừ khi tự gõ `[geo primary]`.
5. **Thất bại im lặng / lỗi lạ khi vẽ `Triangle` hay `Conic`:** Không thể viết `\GeoDrawTriangle{T}` hay `\GeoDrawPolygon{T}` (vì `\GeoDrawPolygon` đòi $\ge 3$ điểm rời `A,B,C` thay vì nhận ID tam giác `T`). Càng tệ hơn, gọi `\GeoDrawCircle{T}` vượt qua kiểm tra duck-typing `r` (`fastgeo-draw.sty:408`) rồi văng lỗi ở `T.cx`!
6. **Khóa `\GeoSetup{compat=2.1|2.2}` âm thầm tắt sạch Theme:** Chỉ cần dùng `compat=2.2` để giữ hành vi cũ của phép dựng, cờ `\g__fastgeo_themes_bool` bị ép về `false` (`src/fastgeo-point.code.tex:80`), khiến toàn bộ lệnh nhóm 9.1 ngừng đọc theme mà không có cảnh báo.
7. **Chỉ có duy nhất 1 theme `default`:** Không có preset nào cho đề thi (`exam`), sách giáo khoa (`textbook`), trình chiếu (`slide`) — người dùng buộc phải tự khai báo lại cả 20 khóa nếu muốn đổi phong cách.

---

## Phần 2: Phê bình Sự Phân mảnh & Chồng chéo Lệnh giữa `fastgeo.sty` (9.1) và `fastgeo-draw.sty` (9.2)

### 2.1. Bẫy Đặt tên & Chồng chéo Ngữ nghĩa

| Bộ lệnh dễ nhầm | Gói chứa | Vị trí mã nguồn | Đầu vào thực tế | Chức năng thực chất |
|---|---|---|---|---|
| `\GeoDrawLine` | `fastgeo.sty` (9.1) | `src/fastgeo-draw.code.tex:372` | **2 điểm** `{A,B}` | Vẽ đoạn thẳng nối `A`–`B` kéo dài hai đầu thêm `overshoot` (mặc định `0.6`). **Không nhận object `line2d`!** |
| `\GeoDrawSegment` | `fastgeo-draw.sty` (9.2) | `fastgeo-draw.sty:329` | **2 điểm** `{A,B}` | Vẽ đoạn thẳng nối `A`–`B`, kéo dài hai đầu thêm `extend` (mặc định `0`). **Chức năng trùng 100% với `\GeoDrawLine` khi `extend > 0`!** |
| `\GeoDrawStraight` | `fastgeo-draw.sty` (9.2) | `fastgeo-draw.sty:369` | **1 object `line2d`** `{L}` | Đọc `L.x0, L.y0, L.ux, L.uy`, vẽ đoạn dài `2 * length` (mặc định `8`) qua điểm gốc. |
| `\GeoAutoLabel` | `fastgeo.sty` (9.1) | `src/fastgeo-draw.code.tex:1034` | `points={A,B,...}` (nhiều điểm) | Tự động chọn góc đặt nhãn tối ưu tránh đè lên `avoid-lines`, `avoid-circles`, vẽ `leader` nếu cần. |
| `\GeoDrawLabel` | `fastgeo-draw.sty` (9.2) | `fastgeo-draw.sty:472` | `{A,B,...}` (1 hoặc nhiều điểm) | Đặt nhãn cố định tại `pos=above right` (mặc định) với `text=` tùy chọn (hoặc tên ID nếu bỏ trống). |

**Phân tích gốc rễ:**
- **Cặp `\GeoDrawLine` vs `\GeoDrawSegment`:** Đây là **nợ kỹ thuật lịch sử** lộ rõ nhất. `\GeoDrawLine` ra đời sớm trong `fastgeo.sty` với ý định "vẽ đường đi qua 2 điểm", nhưng khi tách `fastgeo-draw.sty` ra làm driver chuẩn ở Pha 2, tác giả lại đặt tên mới `\GeoDrawSegment` và `\GeoDrawStraight` mà vẫn giữ `\GeoDrawLine` với tiền tố `\GeoDraw*` giống hệt nhóm 9.2. Kết quả là người dùng thấy 3 lệnh `\GeoDrawLine`, `\GeoDrawSegment`, `\GeoDrawStraight` nhưng không thể đoán nổi lệnh nào nhận 2 điểm, lệnh nào nhận object `line2d`.
- **Cặp `\GeoAutoLabel` vs `\GeoDrawLabel`:** Hai lệnh đặt nhãn dùng 2 cơ chế hoàn toàn khác nhau: `\GeoAutoLabel` nhận danh sách qua khóa `points={...}` trong đối số bắt buộc `{points={A,B}}`, không có `text=`; trong khi `\GeoDrawLabel` nhận danh sách ID trực tiếp ở đối số bắt buộc `{A,B}` và cấu hình qua `[pos=..., text=...]`.

### 2.2. Đánh giá Ranh giới Trách nhiệm (Boundary Audit)

Việc chia đôi lệnh vẽ giữa `fastgeo.sty` và `fastgeo-draw.sty` hiện tại **không dựa trên ranh giới kiến trúc hợp lý**, mà phản ánh thứ tự phát triển theo thời gian:
- **Nằm sai chỗ:** `\GeoDrawLine`, `\GeoMarkRightAngle`, `\GeoMarkAngle`, `\GeoMarkEqualSegments`, `\GeoAutoClip`, `\GeoAutoLabel`, `\GeoLocusPlot` đều **phát sinh trực tiếp mã `\draw`/`\fill`/`\node`/`\clip` của TikZ** (`\__fastgeo_mk_emit:n`), tức là thuần túy **tầng giao diện/vẽ**, nhưng lại nằm trong backend `fastgeo.sty` (9.1). Trong khi đó, `fastgeo-draw.sty` (9.2) được định nghĩa là *"Neutral TikZ Driver"* lại chỉ chứa đúng 7 lệnh vẽ cơ bản (`Point`, `Segment`, `Straight`, `Circle`, `Arc`, `Polygon`, `Label`) và **thiếu toàn bộ** các lệnh đánh dấu ký hiệu hình học (`Mark*`) và `AutoLabel`/`AutoClip`.
- **Hậu quả:** Để vẽ một bài toán hình học phẳng hoàn chỉnh (có đoạn thẳng, đường tròn, góc vuông, ký hiệu bằng nhau và nhãn điểm), người dùng **bắt buộc phải trộn cả hai thế hệ lệnh** trong cùng 1 môi trường `geofigure` hoặc `tikzpicture`.

---

## Phần 3: Kiểm toán Bất nhất Cú pháp, Khóa `l3keys` & Mô hình Truyền Tham số

### 3.1. Hai Chuẩn Truyền Tùy chọn TikZ Đối lập (Syntax Schizophrenia)

| Nhóm | Cơ chế nhận tùy chọn TikZ | Bằng chứng mã nguồn | Hệ quả cho người dùng |
|---|---|---|---|
| **Nhóm 9.1 (`fastgeo.sty`)** | Phải bọc trong `style={...}` (kèm các khóa phụ `label-style=`, `node-style=`, `leader-style=`, `fill=`) | `src/fastgeo-draw.code.tex:90, 174, 290–292, 369, 493, 504–509` | Truyền thẳng `[red, dashed]` vào `\GeoDrawLine`, `\GeoMarkAngle`, `\GeoAutoClip` gây lỗi `The key 'fastgeo/.../red' is unknown`. |
| **Nhóm 9.2 (`fastgeo-draw.sty`)** | Truyền thẳng `<TikZ opts>` vào `[...]` cùng với khóa của `geodraw`; dùng `\keys_set_known:nnN` đẩy phần dư sang `\l__geodraw_rest_tl` | `fastgeo-draw.sty:249` | Truyền `[style={red}]` vào `\GeoDrawSegment` lại thành gán TikZ style tên `style` (hoặc không có tác dụng như mong muốn). |

### 3.2. Tên Khóa Đồng nghĩa Lộn xộn & Trộn lẫn Quy ước Dấu

1. **Cùng một khái niệm "kéo dài hai đầu" dùng 3 tên khóa khác nhau:**
   - `\GeoDrawLine`: `overshoot=<số>` (`src/fastgeo-draw.code.tex:368`, mặc định `0.6`).
   - `\GeoDrawSegment`: `extend=<số>` (`fastgeo-draw.sty:71`, mặc định `0`).
   - `\GeoDrawStraight`: `length=<số>` (`fastgeo-draw.sty:72`, mặc định `8` — thực chất là *nửa* độ dài đoạn vẽ từ điểm gốc `x0,y0`, không phải toàn bộ độ dài!).
2. **Cùng một tên khóa `size=` mang 2 đơn vị khác hẳn nhau:**
   - Ở `\GeoMarkRightAngle` (`0.22`) và `\GeoMarkEqualSegments` (`0.12`): `size` là số thực không thứ nguyên theo **hệ tọa độ hình học**.
   - Ở `\GeoDrawPoint` (`fastgeo-draw.sty:73, 245`): `size` mặc định là `1.4pt` (token list, **bắt buộc có đơn vị TeX** nếu truyền số khác).
3. **Trộn lẫn `-` và `_` trong cùng một họ khóa:**
   - `fastgeo/auto clip` (`src/fastgeo-draw.code.tex:488–491`): định nghĩa song song `padding-x` / `padding_x`, `padding-y` / `padding_y`.
   - `fastgeo/auto label` (`src/fastgeo-draw.code.tex:505–514`): `node-style` / `node_style`, `leader-style` / `leader_style`, `avoid-lines` / `avoid_lines`, `avoid-circles` / `avoid_circles`.
   - `fastgeo/mark angle` (`src/fastgeo-draw.code.tex:291–292`): `label-style` / `label_style`.
   - `fastgeo/legend` (`src/fastgeo-draw.code.tex:1136–1139`): `label-obj` / `label_obj`, `label-type` / `label_type`...
   - Trong khi đó `fastgeo-draw.sty` lại dùng dấu cách cho tên phần tử theme (`point label`, `angle mark`, `right angle mark`, `equal tick`, `locus plot`, `aux point`, `locus point`).

### 3.3. Bất nhất Thứ tự & Dạng Đối số Bắt buộc

- **Nhóm 1-object:** `\GeoDrawStraight{L}` (đếm `clist_count = 1`, báo lỗi nếu truyền `L1,L2`).
- **Nhóm N-objects (variadic):** `\GeoDrawPoint{A,B,C}`, `\GeoDrawCircle{K1,K2}`, `\GeoDrawArc{Arc1,Arc2}`, `\GeoDrawLabel{A,B,C}`.
- **Nhóm đúng 2 điểm:** `\GeoDrawSegment{A,B}`, `\GeoDrawLine{A,B}`, `\GeoMarkEqualSegments{A,B}` (chỉ đánh dấu 1 đoạn mỗi lần gọi!).
- **Nhóm đúng 3 điểm:** `\GeoMarkRightAngle{A,B,C}`, `\GeoMarkAngle{A,B,C}` (đỉnh ở giữa `B` — trong khi `\GeoAngleBisector` dạng vị trí lại lấy đỉnh ở đầu!).
- **Nhóm $\ge 3$ điểm:** `\GeoDrawPolygon{A,B,C,D}`.
- **Nhóm đọc key–value trong đối số bắt buộc:** `\GeoAutoLabel{points={A,B}}`, `\GeoLocusPlot[...]{var=t, from=0, to=1}{...}`, `\GeoExportTikZ{A,B,C}`.

### 3.4. Lệch Tên Họ khóa `l3keys` giữa Mã nguồn và Tài liệu

- Trong `src/fastgeo-draw.code.tex:87, 169, 283, 366, 480, 500`, tên họ khóa được viết có dấu cách (`{ fastgeo / mark right angle }`, `{ fastgeo / auto clip }`, ...). Do quy tắc của `expl3`/`l3keys`, dấu cách trong tên module bị bỏ qua nên tên nội bộ thực tế là `fastgeo/markrightangle`, `fastgeo/autoclip`, v.v.
- Hệ quả: `api-001` liệt kê `fastgeo/markrightangle` (viết liền), còn `api-002` mục lục lại ghi `### fastgeo/mark right angle` (có dấu cách) — gây khó hiểu khi tra cứu chéo. Ngoài ra, `fastgeo / auto clip` bị khai báo **lặp lại 2 lần** trong `src/fastgeo-draw.code.tex` (tại dòng `480` và dòng `552`).

---

## Phần 4: Giải phẫu & Phê bình Hệ thống Theme (`Theme Engine Audit`)

### 4.1. Hai Hệ thống Style Song song Gây Xung đột Tư duy

Trong codebase tồn tại **hai lớp style chồng lên nhau**:
1. **Hệ thống cũ (2.3):** `\GeoActivateLayers` (`src/fastgeo-draw.code.tex:1095`) và `\GeoActivatePrintStyles` (`src/fastgeo-extra.code.tex:2416`), định nghĩa các TikZ style toàn cục: `geo point`, `geo primary`, `geo secondary`, `geo auxiliary`, `geo locus`, `geo aux point`, `geo locus point`.
2. **Hệ thống mới (2.4 / `fastgeo-draw.sty`):** `\GeoDefineTheme`, `\GeoTheme`, `\GeoThemeStyle` và `geofigure[theme=...]`.

**Cơ chế tương tác thực tế trong mã nguồn:**
- Khi nạp `fastgeo-draw.sty` (và `themes=true`), dòng `231–238` của `fastgeo-draw.sty` định nghĩa lại `geo primary/.code = { \pgfkeysalso { \__geodraw_style:n { primary } } }` (chuyển hướng các style `geo *` cũ sang đọc theme hiện tại!).
- Đồng thời, `\GeoActivateLayers` (`fastgeo-draw.code.tex:1102`) và `\GeoActivatePrintStyles` (`fastgeo-extra.code.tex:2420`) bọc khối `tikzset` cũ trong `\__fastgeo_themes_if_on:F { ... }` để **tự vô hiệu hóa** khi `fastgeo-draw.sty` đang bật theme.
- **Vấn đề:** Người dùng vẫn thấy hai cơ chế tồn tại song song trong tài liệu; nếu gọi `\GeoSetup{themes=false}` (hoặc `compat=2.2`), `\GeoActivatePrintStyles` lại bất ngờ kích hoạt bộ style đen-trắng cũ, còn `\GeoTheme{...}` mất tác dụng với Nhóm 9.1 nhưng vẫn có tác dụng với Nhóm 9.2 (`\GeoDraw*` gọi thẳng `\__geodraw_style:n`, **không kiểm tra** `\g__fastgeo_themes_bool`!). Đây là một **lỗ hổng nhất quán nghiêm trọng**: `themes=false` tắt theme ở `\GeoMarkAngle` nhưng **không tắt** theme ở `\GeoDrawSegment`!

### 4.2. Cấu trúc 20 Phần tử Theme Thiếu Nhất quán về Tầng Trừu tượng

Danh sách `\c__geodraw_elements_clist` (`fastgeo-draw.sty:91–96`) nhét chung vào một mặt phẳng 20 khóa thuộc **3 tầng trừu tượng khác hẳn nhau**:
1. **Tầng loại hình học (6 khóa):** `point`, `segment`, `line`, `polygon`, `circle`, `arc`.
2. **Tầng vai trò ngữ nghĩa (6 khóa):** `primary`, `secondary`, `auxiliary`, `locus`, `aux point`, `locus point`.
3. **Tầng thành phần trang trí (8 khóa):** `point label`, `fill`, `angle mark`, `right angle mark`, `equal tick`, `leader`, `legend`, `locus plot`.

**Hệ quả trực tiếp:**
- **Đứt gãy kế thừa ngữ nghĩa:** Sửa `primary = { draw=blue, line width=1.2pt }` trong `\GeoDefineTheme` **không hề** làm `\GeoDrawSegment` hay `\GeoDrawCircle` vẽ màu xanh (vì chúng chỉ đọc `segment` và `circle`, vốn để rỗng `{}` trong `default`). Muốn đổi màu nét vẽ mặc định, người dùng phải sửa lặp lại cả 5 khóa `segment`, `line`, `polygon`, `circle`, `arc`!
- **Xung đột giữa `\GeoDrawLine` (9.1) và `\GeoDrawStraight` (9.2):** Cả hai lệnh đều đọc phần tử `line` (`src/fastgeo-draw.code.tex:375` và `fastgeo-draw.sty:389`), dù `\GeoDrawLine` thực chất vẽ đoạn thẳng kéo dài!
- **Khóa mồ côi `legend`:** Phần tử `legend` có mặt trong 20 phần tử theme (`fastgeo-draw.sty:94`), nhưng `\GeoPrintLegend` (`src/fastgeo-draw.code.tex:1146`) và `\GeoLegendBox` không hề gọi `\__fastgeo_style:nn { legend }`!

### 4.3. Nghèo nàn về Theme Dựng sẵn & Hiệu ứng phụ Ẩn

- **Chỉ có 1 theme duy nhất (`default`):** `fastgeo-draw.sty:205–227` chỉ định nghĩa sẵn `default`. Không có preset nào cho đề thi in đen trắng (`exam`), sách màu (`textbook`), hay trình chiếu (`slide`).
- **Phạm vi toàn cục vs cục bộ:** `\GeoTheme{foo}` thay đổi `\g__fastgeo_doc_tl` **toàn cục** cho phần còn lại của tài liệu; `geofigure[theme=foo]` chỉ đổi `\l__geodraw_cur_tl` cục bộ trong môi trường `geofigure` (`fastgeo-draw.sty:295–301`). Tuy nhiên, nếu dùng `tikzpicture` thường thay cho `geofigure`, không có tùy chọn `[theme=foo]` — chỉ đổi được toàn cục bằng `\GeoTheme`.

---

## Phần 5: Khoảng trống Bao phủ Đối tượng & Bất đối xứng 2D / 3D (Coverage & Capability Gaps)

### 5.1. Ma trận Bao phủ Đối tượng Lõi `fastgeo` $\leftrightarrow$ Khả năng Vẽ Trực tiếp

| Đối tượng lõi `fastgeo` | Lệnh vẽ trực tiếp (`fastgeo-draw` / `9.1`) | Mức độ hỗ trợ & Khoảng trống |
|---|---|---|
| `point` (2D) | `\GeoDrawPoint{A,B}` | **Đầy đủ** (nhưng không tự gán nhãn, phải gọi thêm `\GeoDrawLabel` hoặc `\GeoAutoLabel`). |
| Đoạn thẳng (2 điểm) | `\GeoDrawSegment{A,B}`, `\GeoDrawLine{A,B}` | **Dư thừa (2 lệnh trùng nhau)**; không có đối tượng `segment` riêng trong lõi. |
| `line2d` | `\GeoDrawStraight{L}` | **Có**, nhưng tên lệnh lệch với `\GeoLine` và cố định độ dài `2*length` (không tự cắt theo bounding box). |
| `circle` | `\GeoDrawCircle{K}` | **Có**, nhưng dùng duck-typing kiểm tra thuộc tính `r` (`fastgeo-draw.sty:408`) $\to$ **lọt lưới `triangle` và `sector`** (vì cả hai cũng lưu `r`!). |
| `arc` | `\GeoDrawArc{Arc}` | **Có**, hỗ trợ vẽ cung trực tiếp từ `cx, cy, r, start_angle, end_angle`. |
| Đa giác (từ danh sách đỉnh) | `\GeoDrawPolygon{A,B,C,...}` | **Có**, nhưng bắt buộc liệt kê lại toàn bộ đỉnh. |
| **`triangle` (object `T`)** | **KHÔNG CÓ** | Bỏ rơi! Không thể viết `\GeoDrawTriangle{T}` hay `\GeoDrawPolygon{T}`. |
| **`conic` (`ellipse`, `hyperbola`, `parabola`)** | **KHÔNG CÓ** | Bỏ rơi hoàn toàn ở tầng vẽ! Phải tự tính phương trình tham số hoặc tự viết `\draw` TikZ thủ công. |
| **`sector` (`sector`, `segment`, `annulus`)** | **KHÔNG CÓ** | Bỏ rơi! Không có `\GeoDrawSector`. |
| **`vector` (`\GeoVector`)** | **KHÔNG CÓ** | Bỏ rơi! Không có lệnh vẽ mũi tên vector (`\GeoDrawVector`). |
| **`ray` (tia)** | **KHÔNG CÓ** | Bỏ rơi! Không có lệnh vẽ nửa đường thẳng từ gốc qua điểm hướng. |
| **`point` (3D), `line3d`, `plane`, `sphere`** | **KHÔNG CÓ** | **Bị chặn cứng ở tầng vẽ 2D** (`__geodraw_require_plane:nn` từ chối mọi đối tượng `dim != 2`). Người dùng buộc phải tự gọi `\GeoExportTikZ` chiếu từng điểm sang `.u, .v` rồi viết `\draw` TikZ thủ công, **không có cơ chế tự động phân biệt nét thấy / nét khuất**. |

### 5.2. Đứt gãy Luồng Làm việc (Workflow Friction)

Khi trộn Nhóm 9.1, Nhóm 9.2 và TikZ thuần trong cùng một hình:
1. Người dùng mở `\begin{geofigure}[theme=mytheme]` nhưng muốn vẽ tam giác `T` $\to$ không có `\GeoDrawTriangle{T}`, phải gõ lại `\GeoDrawPolygon{A,B,C}`.
2. Muốn đánh dấu góc vuông $\to$ phải chuyển sang cú pháp Nhóm 9.1 `\GeoMarkRightAngle[style={...}]{A,B,C}` (không nhận `<TikZ opts>` trực tiếp).
3. Muốn cắt đường thẳng vô hạn theo khung hình $\to$ `\GeoDrawStraight[length=8]{L}` không liên kết với `\GeoAutoClip`; người dùng phải gọi `\GeoAutoClip[...]` và tự vẽ đường dài quá khung.
4. Muốn vẽ hình không gian 3D $\to$ toàn bộ `\GeoDraw*` vô dụng; phải rời bỏ `geofigure`/`\GeoDraw*`, gọi `\GeoExportTikZ{...}` rồi quay về `\draw (\GeoVal{A.u}, \GeoVal{A.v}) -- ...` thủ công.

---

## Phần 6: Ma trận Vấn đề & Phân loại Mức độ Nghiêm trọng (Severity Matrix)

| Mã | Mức độ | Thành phần & Vị trí mã nguồn | Vấn đề cụ thể & Tác động | Hướng khắc phục ngắn gọn |
|---|---|---|---|---|
| **UX-01** | **P0** | `\GeoDrawLine` (`fastgeo-draw.code.tex:372`) vs `\GeoDrawSegment` (`fastgeo-draw.sty:329`) vs `\GeoDrawStraight` (`fastgeo-draw.sty:369`) | Trùng lặp chức năng và bẫy đặt tên: `\GeoDrawLine` nhận 2 điểm thay vì `line2d`; `\GeoDrawStraight` mới nhận `line2d`. | Quy hoạch lại: `\GeoDrawLine` nhận `line2d` (alias `\GeoDrawStraight`), `\GeoDrawSegment` nhận 2 điểm (deprecate dạng 2 điểm của `\GeoDrawLine`). |
| **UX-02** | **P0** | `fastgeo-draw.code.tex` (`style={...}`) vs `fastgeo-draw.sty` (`<TikZ opts>`) | Hai chuẩn truyền tùy chọn TikZ đối lập nhau trong cùng 1 hệ sinh thái. | Cho phép mọi lệnh vẽ/đánh dấu 9.1 dùng `\keys_set_known:nnN` đẩy `<TikZ opts>` trực tiếp (giữ `style=` làm alias tương thích). |
| **UX-03** | **P0** | `overshoot=` / `extend=` / `length=` & `size=` (`coord` vs `pt`) | Cùng khái niệm dùng 3 tên khóa; cùng tên `size=` dùng 2 hệ đơn vị khác nhau. | Chuẩn hóa tên khóa (`extend=`, `size=`); hỗ trợ cả số thuần (tọa độ) và chiều dài TeX ở nơi phù hợp. |
| **ARCH-01** | **P0** | Tách đôi `fastgeo.sty` (9.1) và `fastgeo-draw.sty` (9.2) | Lệnh vẽ TikZ nằm rải rác ở cả backend lẫn frontend; không đồng bộ `themes=false`. | Hợp nhất toàn bộ lệnh sinh TikZ (`Mark*`, `AutoLabel`, `AutoClip`) về tầng frontend `fastgeo-draw.sty` (hoặc đồng bộ interface chung). |
| **ARCH-02** | **P0** | `fastgeo-draw.sty:408, 431, 378` | Kiểm tra loại đối tượng bằng duck-typing (`r`, `start_angle`, `ux`) khiến `triangle`/`sector` lọt vào `\GeoDrawCircle`. | Thay bằng `\GeoTypeOf` / `\__fastgeo_get_type:n` chính xác từ backend. |
| **THM-01** | **P1** | `fastgeo-draw.sty:91–96, 205–227` | 20 phần tử theme trộn lẫn 3 tầng trừu tượng; sửa `primary` không đổi `segment`/`circle`; khóa `legend` bị bỏ hoang. | Phân tầng theme: Role (`primary`/`secondary`/`auxiliary`) $\to$ Element (`segment`/`circle` kế thừa `primary` nếu không ghi đè). |
| **THM-02** | **P1** | `src/fastgeo-point.code.tex:80` vs `fastgeo-draw.sty` | `\GeoSetup{compat=2.2}` âm thầm tắt `themes` ở lệnh 9.1 nhưng không tắt ở lệnh 9.2 (`\GeoDraw*`). | Đồng bộ hành vi `\g__fastgeo_themes_bool` hoặc tách hẳn `compat` khỏi hệ thống theme mới. |
| **THM-03** | **P1** | `fastgeo-draw.sty:205` | Chỉ có 1 theme `default`, thiếu preset thực chiến (`exam`, `textbook`, `slide`). | Bổ sung 3–4 theme dựng sẵn chuẩn hóa cho đề thi và sách giáo khoa. |
| **COV-01** | **P1** | `fastgeo-draw.sty` | Thiếu lệnh vẽ trực tiếp cho `Triangle`, `Conic`, `Sector`, `Vector`, `Ray` và toàn bộ đối tượng 3D. | Bổ sung `\GeoDrawTriangle`, `\GeoDrawConic`, `\GeoDrawSector`, `\GeoDrawVector`, hoặc lệnh đa hình `\GeoDraw{...}`. |
| **UX-04** | **P2** | `src/fastgeo-draw.code.tex:291–292, 488–515, 1136–1139` | Trộn lẫn `kebab-case` và `snake_case`; lặp `\keys_define:nn { fastgeo / auto clip }` ở dòng `480` và `552`. | Chuẩn hóa 100% `kebab-case`, xóa khai báo trùng `auto clip` ở dòng `552`. |

---

## Phần 7: Đề xuất Kiến trúc Mục tiêu Thống nhất (Target Architecture Proposal — `fastgeo-draw v1.0` / `fastgeo v3.0`)

### 7.1. Quy hoạch lại Họ Lệnh Vẽ theo Nguyên tắc 1-1 & Đa hình

1. **Tách rõ Đối tượng Định danh vs Cặp Điểm:**
   - `\GeoDrawPoint[opts]{A, B, ...}` — vẽ điểm.
   - `\GeoDrawSegment[extend=0, opts]{A, B}` — vẽ đoạn nối 2 điểm.
   - `\GeoDrawLine[length=8, opts]{L}` — **vẽ object `line2d` `L`** (thay cho `\GeoDrawStraight`; giữ `\GeoDrawStraight` làm alias).
   - `\GeoDrawCircle[opts]{K}`, `\GeoDrawArc[opts]{Arc}`, `\GeoDrawSector[opts]{Sec}`, `\GeoDrawConic[opts]{E}`.
   - `\GeoDrawTriangle[opts]{T}` (nhận ID tam giác `T`) và `\GeoDrawPolygon[opts]{A,B,C,...}` (nhận danh sách đỉnh).
   - `\GeoDrawVector[opts]{A,B}` hoặc `\GeoDrawVector[opts]{V}` (vẽ mũi tên vector).
2. **Tùy chọn Đa hình Tối giản (Optional Unified Wrapper):** Bổ sung `\GeoDraw[opts]{<id>}` tự động tra cứu `\GeoTypeOf{<id>}` để điều phối tới đúng hàm vẽ (`point`, `line2d`, `circle`, `arc`, `triangle`, `conic`, `sector`), giảm tải ghi nhớ cho người dùng mới.
3. **Di trú toàn bộ lệnh vẽ 9.1 sang `fastgeo-draw.sty`:** `\GeoMarkRightAngle`, `\GeoMarkAngle`, `\GeoMarkEqualSegments`, `\GeoAutoLabel`, `\GeoAutoClip` thuộc về tầng trình bày TikZ, cần dùng chung bộ parser tùy chọn với `\GeoDraw*`.

### 7.2. Thống nhất Quy ước Truyền Tùy chọn & Tên Khóa

- **Một chuẩn tùy chọn duy nhất:** Mọi lệnh vẽ và đánh dấu đều dùng `\keys_set_known:nnN` để nhận **trực tiếp `<TikZ opts>`** trong `[...]` (đồng thời hỗ trợ `style={...}` như một alias kế thừa để không gãy mã cũ).
- **Chuẩn hóa 100% `kebab-case`:** Loại bỏ dần các khóa `snake_case` trùng lặp (`padding_x`, `label_style`, `avoid_lines`).
- **Thống nhất khóa kéo dài:** Dùng duy nhất `extend=` cho đoạn thẳng và `length=` cho đường thẳng vô hạn.

### 7.3. Tái cấu trúc Theme Engine Theo 3 Tầng Rõ ràng

```
Tầng 1: Role Styles (primary, secondary, auxiliary, locus)
   ↓ (kế thừa mặc định)
Tầng 2: Geometry Element Defaults (segment, line, circle, arc, polygon, point, fill)
   ↓ (kế thừa mặc định)
Tầng 3: Annotation & Local Overrides (angle-mark, right-angle-mark, equal-tick, point-label, [TikZ opts])
```

- Khi người dùng đổi `primary = { draw=navy, line width=1pt }`, mọi đối tượng hình học không tự đặt style riêng sẽ tự động ăn theo `primary`.
- Bổ sung bộ preset dựng sẵn: `default`, `exam` (đen trắng sắc nét, tối ưu in laser), `textbook` (bảng màu hài hòa xanh/đỏ/xám), `slide` (nét dày, chữ to cho trình chiếu).

### 7.4. Chiến lược Tương thích Ngược (Migration Path)

1. **Giai đoạn chuyển tiếp (v2.5 / v2.x):**
   - Trong `\GeoDrawLine{...}`: kiểm tra số phần tử + kiểu đối tượng — nếu nhận **1 object `line2d`**, vẽ đường thẳng theo chuẩn mới; nếu nhận **2 điểm**, giữ hành vi cũ kèm 1 cảnh báo deprecation hướng dẫn chuyển sang `\GeoDrawSegment[extend=0.6]{A,B}`.
   - Mọi lệnh 9.1 giữ lại khóa `style={...}` song song với `<TikZ opts>` trực tiếp.
   - Giữ `\GeoDrawStraight` làm alias vĩnh viễn cho `\GeoDrawLine{<line2d>}`.
2. **Giai đoạn chuẩn hóa (v3.0):** Tách sạch ranh giới — `fastgeo.sty` chỉ làm động cơ tính toán hình học thuần `expl3`, mọi lệnh sinh mã TikZ hội tụ về `fastgeo-draw.sty`.
