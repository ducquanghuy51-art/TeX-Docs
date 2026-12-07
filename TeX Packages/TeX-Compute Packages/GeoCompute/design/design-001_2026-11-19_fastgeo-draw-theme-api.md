# `fastgeo` — Đặc tả API Vẽ Hình & Hệ thống Theme Thế hệ Mới (Clean-Slate Redesign)

- **Mã tài liệu:** `API-003` (Phiên bản Hoàn thiện Giáo dục STEM)
- **Trạng thái:** Đặc tả Kiến trúc Mục tiêu (`fastgeo-draw v2.0` / `fastgeo v3.0`)
- **Đối tượng:** Giáo viên Toán, Học sinh, Tác giả Đề thi/Olympiad, Maintainer & Driver Authors
- **Tuyên ngôn thiết kế:** **Zero Legacy Baggage & Pedagogical Ergonomics** — Hợp nhất toàn bộ bề mặt vẽ TikZ về một chuẩn `kebab-case` duy nhất, loại bỏ thao tác lặp thừa thãi khi soạn đề thi/giáo án, tối ưu cho cả 4 bối cảnh (**Đề thi in đen trắng**, **Sách giáo khoa màu**, **Slide trình chiếu**, **Video nền tối**), và bao phủ trọn vẹn 100% đối tượng 2D & 3D của lõi `fastgeo`.

---

## Mục lục

- [Phần 1: Triết lý Thiết kế & Các Quyết định Đột phá](#phan-1)
- [Phần 2: Bản đồ Tổng thể & Bảng Tra cứu Nhanh (Master Cheat Sheet)](#phan-2)
- [Phần 3: Đặc tả Chi tiết Từng Lệnh & Môi trường (27 Mục)](#phan-3)
  - [3.1. Nhóm 1 — Khung hình, Khung nhìn (`Viewport`) & Hệ trục 2D/3D (3 mục)](#nhom-1)
  - [3.2. Nhóm 2 — Lệnh Vẽ Đa hình & Bộ Lệnh Vẽ Đối tượng 2D (12 mục)](#nhom-2)
  - [3.3. Nhóm 3 — Lệnh Vẽ Hình học Không gian 3D (3 mục)](#nhom-3)
  - [3.4. Nhóm 4 — Đánh dấu Hình học & Gán nhãn Thông minh (6 mục)](#nhom-4)
  - [3.5. Nhóm 5 — Hệ thống Theme Engine 3 Tầng (3 mục)](#nhom-5)
- [Phần 4: Đặc tả Chi tiết Hệ thống Theme Engine 3 Tầng](#phan-4)
- [Phần 5: Bộ Ví dụ Thực chiến End-to-End](#phan-5)
- [Phần 6: Hợp đồng Tối thiểu với Backend `fastgeo`](#phan-6)

---

<a id="phan-1"></a>
## Phần 1: Triết lý Thiết kế & Các Quyết định Đột phá

### 1.1. Bảng Đối chiếu: Vấn đề Cũ Bị Xóa Sổ $\to$ Quyết định Thiết kế Mới

| # | Vấn đề cũ đã bị xóa sổ | Quyết định thiết kế mới (Clean-Slate) | Lợi ích Sư phạm & DX |
|---:|---|---|---|
| 1 | Chia cắt 2 thế giới: Nhóm 9.1 (`fastgeo.sty`) và Nhóm 9.2 (`fastgeo-draw.sty`). | **Một tầng Frontend duy nhất:** Toàn bộ vẽ hình, lưới trục, đánh dấu, viewport, quỹ tích, gán nhãn và theme dùng chung 1 kiến trúc. | Chỉ nạp `\usepackage{fastgeo-draw}`; không còn xung đột triết lý. |
| 2 | "Tâm thần phân liệt cú pháp": chỗ bắt bọc `style={...}`, chỗ truyền thẳng `<TikZ-opts>`. | **Một chuẩn cú pháp duy nhất:** Mọi lệnh đều nhận trực tiếp `<TikZ-opts>` xen kẽ khóa riêng trong `[...]` (xóa `style=`). | Gõ `[red, dashed, size=3mm]` thống nhất trên toàn hệ thống. |
| 3 | Trộn `kebab-case`, `snake_case`, dấu cách (`padding_x`, `right angle mark`). | **100% `kebab-case`:** Toàn bộ khóa lệnh và 22 phần tử theme đều dùng `kebab-case`. | Dễ nhớ, không bao giờ đoán sai tên khóa. |
| 4 | Bẫy `\GeoDrawLine{A,B}` (đòi 2 điểm) vs `\GeoDrawStraight{L}` (nhận object). | **Tách bạch Object-First vs Point-Pair:** `\GeoDrawLine{L}` chỉ nhận object đường thẳng; `\GeoDrawSegment{A,B; C,D}` chỉ nhận cặp điểm; `\GeoDraw{...}` tự nhận diện mọi kiểu. | Xóa bỏ hoàn toàn bẫy đặt tên chết người. |
| 5 | Nhập nhằng đơn vị (`size=1.4pt` vs `size=0.22`) và thiếu công cụ in đen trắng. | **Đơn vị giấy TeX (`pt`/`mm`/`cm`)** cho mọi yếu tố hiển thị (chấm điểm, dấu góc, nhãn, vạch chia, `label-margin`) + hỗ trợ `pattern=`/`ticks=`/`shape=` phân biệt nét không cần màu. | Co giãn `fit-width` không làm méo nhãn/dấu góc; in photocopy vẫn sắc nét. |
| 6 | Lặp boilerplate (gọi `\GeoDrawPoint` rồi lại gõ lại danh sách điểm cho `\GeoDrawLabel`; vẽ 6 cạnh phải gọi 6 lệnh). | **Giảm lặp tối đa:** `\GeoDrawPoint[label=true]{...}` gộp chấm + nhãn; `\GeoDrawSegment{A,B; C,D; E,F}` vẽ nhiều đoạn trong 1 lệnh; `\GeoDrawPlane[label=$(\alpha)$]` tự vẽ ký hiệu góc mặt phẳng chuẩn SGK. | Giảm 40–60% số dòng mã khi soạn đề thi. |
| 7 | Bỏ rơi Conic sư phạm, Hình học Không gian 3D (trụ/nón/thiết diện/$Oxyz$), và dấu song song/kích thước. | **Bao phủ 100% chương trình Phổ thông & Olympiad:** Bổ sung `show-foci`/`show-asymptotes`, `\GeoDrawSolid` (cả `cylinder`/`cone` & `section`), `\GeoGrid` 3D $Oxyz$, `\GeoMarkParallel`, `\GeoMarkLength`, `halo=true` che nét cắt nhãn. | Một công cụ duy nhất từ lớp 6 đến lớp 12 và đội tuyển VMO/IMO. |
| 8 | Theme `blueprint` thiếu nền tối thực sự; `\GeoActivatePrintStyles` âm thầm vô tác dụng. | **Theme Engine 3 tầng + `canvas`:** Xóa `\GeoActivatePrintStyles`; thêm phần tử `canvas` để `geofigure[theme=blueprint]` tự tô nền tối `#0F172A` mà không cần `tcolorbox`. | Đổi giữa đề thi (`exam`), SGK (`textbook`), slide (`slide`) và video (`blueprint`) trong 1 từ khóa. |

### 1.2. Bốn Quy tắc Vàng của API Mới

1. **Không trùng tên với tầng dựng hình:** Lệnh dựng toán học giữ nguyên tên (`\GeoPoint`, `\GeoLine`, `\GeoCircle`, `\GeoPlane`...); lệnh vẽ dùng tiền tố `\GeoDraw*`, `\GeoMark*`, `\GeoViewport`, `\GeoGrid`, `\GeoTheme*`.
2. **Đa đối tượng theo mặc định:** Mọi lệnh vẽ đối tượng đơn lẻ đều nhận danh sách `{id1, id2, ...}`; riêng `\GeoDrawSegment` và `\GeoDrawRay` hỗ trợ danh sách nhiều cặp phân tách bằng dấu `;` (`{A,B; C,D}`).
3. **Vai trò ngữ nghĩa hạng nhất:** Viết trực tiếp `[primary]`, `[secondary]`, `[auxiliary]`, `[accent]`, `[hidden]`, `[locus]` trên bất kỳ lệnh vẽ nào thay cho `role=...`.
4. **Zero-NaN Contract:** Mọi đối tượng chưa định nghĩa, `nan`, hoặc suy biến chỉ phát **1 cảnh báo nhẹ** và **bỏ qua êm ái** — không bao giờ làm TikZ dừng lỗi.

---

<a id="phan-2"></a>
## Phần 2: Bản đồ Tổng thể & Bảng Tra cứu Nhanh (Master Cheat Sheet)

### 2.1. Sơ đồ Luồng Làm việc Chuẩn

```mermaid
flowchart LR
    F["1. Khung hình & Nền<br/>geofigure[theme=..., projection=...]"] --> V["2. Khung nhìn & Hệ trục<br/>\GeoViewport, \GeoGrid"]
    V --> D["3. Vẽ Đối tượng 2D / 3D<br/>\GeoDraw{...} hoặc \GeoDraw*"]
    D --> M["4. Đánh dấu & Nhãn che nét<br/>\GeoMark*, \GeoDrawLabel[halo=true]"]
    M --> E["5. Đóng môi trường<br/>Tự dọn Scope & Setup"]
```

### 2.2. Danh mục 100% Lệnh & Môi trường (27 mục chia 5 nhóm)

#### Nhóm 1: Khung hình, Khung nhìn (`Viewport`) & Hệ trục 2D/3D (3 mục)
| Lệnh / Môi trường | Chức năng cốt lõi | Ghi chú nhanh |
|---|---|---|
| `geofigure` *(env)* | Môi trường TikZ cô lập phạm vi/cấu hình, chọn `theme=`, nền `canvas`, phép chiếu 3D, `fit-width=`, `layers=`, `baseline=` | Tự tô nền tối nếu theme có `canvas` (như `blueprint`). |
| `\GeoViewport` | Đặt hộp khung nhìn 2D hoặc 3D đã chiếu, khóa tỉ lệ `aspect=`, lọc ngoại lai và bảo vệ nhãn biên (`label-margin=`) | Cấp hộp cắt Liang–Barsky cho `\GeoDrawLine`, `\GeoDrawRay`. |
| `\GeoGrid` | Vẽ lưới ô vuông / ô ly học sinh, hệ trục $Oxy$ (tùy biến mốc `pi`) hoặc hệ trục không gian $Oxyz$ | Tự nhận chế độ 2D/3D từ `geofigure`. |

#### Nhóm 2: Lệnh Vẽ Đa hình & Bộ Lệnh Vẽ Đối tượng 2D (12 mục)
| Lệnh | Đối tượng nhận | Chức năng cốt lõi |
|---|---|---|
| `\GeoDraw` | `{id1, id2, ...}` *(mọi kiểu)* | **Lệnh đa hình một chạm:** tự nhận diện kiểu qua `\GeoTypeOf` và điều phối vẽ 2D/3D. |
| `\GeoDrawPoint` | `{P1, P2, ...}` | Vẽ điểm với `shape=dot\|hollow\|cross\|diamond`, hỗ trợ gán nhãn nhanh `label=true`. |
| `\GeoDrawSegment` | `{A,B}` hoặc `{A,B; C,D; ...}` | Vẽ 1 hoặc nhiều đoạn thẳng, hỗ trợ `extend=` và nhãn trên cạnh (`label=`, `sloped=true`). |
| `\GeoDrawRay` | `{A,B}` hoặc `{A,B; C,D; ...}` | Vẽ 1 hoặc nhiều tia (tự cắt theo `\GeoViewport` hoặc `length=`), hỗ trợ `label=`. |
| `\GeoDrawLine` | `{L1, L2, ...}` | Vẽ **đối tượng đường thẳng** (`line2d`/`line3d`), tự cắt `\GeoViewport`, hỗ trợ `label=$d$`. |
| `\GeoDrawVector` | `{V}` hoặc `{A,B}` | Vẽ mũi tên vector (`->`), hỗ trợ nhãn vector (`label=$\vec{u}$`). |
| `\GeoDrawCircle` | `{K1, K2, ...}` | Vẽ đường tròn phẳng, hỗ trợ `show-center=true`, `show-radius=`, `pattern=`. |
| `\GeoDrawArc` | `{Arc1, Arc2, ...}` | Vẽ cung tròn (`->` / `<->` định hướng cung), `label=`. |
| `\GeoDrawSector` | `{S1, S2, ...}` | Vẽ & tô màu (`fill=`, `pattern=` đen trắng) hình quạt, viên phân, vành khăn. |
| `\GeoDrawPolygon` | `{A,B,C,...}` hoặc `{T}` | Vẽ đa giác hoặc `triangle`, hỗ trợ `show-vertices=true`, `fill-pattern=`. |
| `\GeoDrawConic` | `{E, H, P, ...}` | Vẽ `ellipse`, `hyperbola` (2 nhánh), `parabola`, kèm `show-foci`, `show-asymptotes`, `show-directrix`, `show-axes`. |
| `\GeoDrawLocus` | `{code}` | Vẽ quỹ tích theo tham số với `jump-threshold=`, `show-direction=` (mũi tên chiều chuyển động). |

#### Nhóm 3: Lệnh Vẽ Hình học Không gian 3D (3 mục)
| Lệnh | Đối tượng nhận | Chức năng cốt lõi |
|---|---|---|
| `\GeoDrawPlane` | `{P1, P2, ...}` | Vẽ mặt phẳng 3D qua điểm mốc hoặc `through={...}`, kèm ký hiệu tên góc chuẩn SGK (`label=$(\alpha)$`). |
| `\GeoDrawSphere` | `{S1, S2, ...}` | Vẽ mặt cầu 3D: viền cầu, xích đạo thấy/khuất, `show-center=`, `show-radius=`, và giao tuyến với mặt phẳng (`cut-by=`). |
| `\GeoDrawSolid` | `faces={{...}}` hoặc `shape=cylinder\|cone` | Vẽ đa diện tự tách cạnh khuất `hidden`, tô nổi mặt cắt `section=`/`highlight-face=`, và vẽ hình trụ/hình nón chuẩn SGK. |

#### Nhóm 4: Đánh dấu Hình học & Gán nhãn Thông minh (6 mục)
| Lệnh | Đối tượng nhận | Chức năng cốt lõi |
|---|---|---|
| `\GeoMarkRightAngle` | `{A, B, C}` | Đánh dấu góc vuông: `mark=square` (VN/Mỹ) hoặc `mark=dot` (châu Âu), `fill=`. |
| `\GeoMarkAngle` | `{A, B, C}` | Đánh dấu cung góc: `arcs=`, `ticks=`, `reflex=true` ($>180^\circ$), `directed=true`, `fill=`, `label=`. |
| `\GeoMarkEqual` | `{A, B, C, D, ...}` | Đánh dấu đoạn bằng nhau với 4 kiểu (`mark=tick\|cross\|circle\|wave`), `ticks=1..3`. |
| `\GeoMarkParallel` | `{A, B, C, D, ...}` | Đánh dấu cặp đoạn/đường song song bằng mũi tên giữa cạnh (`arrows=1..3`). |
| `\GeoMarkLength` | `{A, B}` | Ghi độ dài/kích thước ngoài cạnh bằng ngoặc nhọn (`style=brace`) hoặc gióng mũi tên (`style=dimension`). |
| `\GeoDrawLabel` | `{id1, id2, ...}` | Gán nhãn cho **cả Điểm lẫn Đường/Đường tròn/Mặt phẳng**; tự né nét (`auto-avoid`), hỗ trợ `halo=true` che nét đè chữ. |

#### Nhóm 5: Hệ thống Theme Engine 3 Tầng (3 mục)
| Lệnh | Tham số | Chức năng cốt lõi |
|---|---|---|
| `\GeoDefineTheme` | `{tên}{khóa}` | Định nghĩa/kế thừa theme (`inherits=`, 6 Roles + 22 Elements `kebab-case`, gồm `canvas`). |
| `\GeoTheme` | `{tên}` | Kích hoạt theme toàn cục (`default`, `exam`, `textbook`, `slide`, `blueprint`). |
| `\GeoThemeStyle` | `{tên}` *(Expandable)* | Trả về chuỗi TikZ style của một `role` hoặc `element` trong theme hiện hành. |

---

<a id="phan-3"></a>
## Phần 3: Đặc tả Chi tiết Từng Lệnh & Môi trường

<a id="nhom-1"></a>
### 3.1. Nhóm 1 — Khung hình, Khung nhìn (`Viewport`) & Hệ trục 2D/3D

#### Môi trường `geofigure`
1. **Mục đích:** Tạo môi trường vẽ TikZ độc lập, tự cô lập phạm vi/cấu hình `fastgeo`, chọn theme, tự tô nền `canvas`, chọn phép chiếu 3D và lớp Z-index.
2. **Cú pháp chuẩn:**
   ```latex
   \begin{geofigure}[<figure-keys>, <tikzpicture-opts>]
     ...
   \end{geofigure}
   ```
3. **Bảng Tham số & Khóa:**

| Khóa | Kiểu & Đơn vị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `theme` | Tên theme | Theme tài liệu | Ghi đè theme cục bộ (`default`, `exam`, `textbook`, `slide`, `blueprint`, hoặc tùy biến). |
| `canvas` | Màu TikZ hoặc `none` | Theo theme | Tô nền toàn khung hình (vd `blueprint` mặc định tô nền `#0F172A` tự động qua `background rectangle`). |
| `canvas-padding` | Kích thước TeX (`mm`/`pt`) | `4mm` | Khoảng lề đệm thêm quanh hình khi `canvas` khác `none`. |
| `projection` | `ortho` \| `isometric` \| `cabinet` \| `cavalier` \| `perspective` | Rỗng (2D) | Bật cầu nối chiếu 3D tự động cho toàn bộ lệnh vẽ bên trong. |
| `view` | `{azimuth, elevation}` (độ) | `{65,25}` | Cặp góc nhìn 3D truyền cho `\GeoExportTikZ`. |
| `axes` | `xy-depth` \| `x-horizontal` | `xy-depth` | Quy ước trục chiếu 3D. |
| `layers` | Boolean (`true`\|`false`) | `false` | Bật phân lớp Z-index cục bộ (`geo-fill` $\to$ `geo-grid` $\to$ `main` $\to$ `geo-nodes`). |
| `fit-width` | Kích thước TeX | Rỗng | Co giãn tự động vừa bề rộng trang (khi dùng kèm `\GeoViewport`). |
| `fit-height` | Kích thước TeX | Rỗng | Co giãn tự động theo chiều cao tối đa. |
| `baseline` | Neo dọc TikZ (`current bounding box.center`, `0pt`...) | Rỗng | Căn chỉnh chiều dọc khi đặt hình cạnh văn bản hoặc trong bảng đề thi `minipage`. |
| `<tikzpicture-opts>` | Tùy chọn TikZ | — | Mọi tùy chọn TikZ khác (`scale=`, `>=stealth`, `font=\small`...). |

4. **Hành vi & Xử lý biên:** Đầu môi trường gọi `\GeoSetupPush` + `\GeoScopeBegin`; cuối môi trường gọi `\GeoScopeEnd` + `\GeoSetupPop`. Nếu theme hiện tại (hoặc `canvas=`) có màu nền khác `none`, tự gắn `show background rectangle` với bo góc nhẹ `rounded corners=2pt`. Theme không tồn tại chỉ phát 1 cảnh báo `theme-unknown`.
5. **Ví dụ:**
   ```latex
   \begin{geofigure}[theme=blueprint, layers=true, baseline=current bounding box.center]
     \GeoPoint{id=A, pos={0,0}}\GeoPoint{id=B, pos={3,2}}
     \GeoDrawSegment[primary]{A,B}
     \GeoDrawPoint[label=true]{A,B}
   \end{geofigure}
   ```

---

#### `\GeoViewport`
1. **Mục đích:** Thiết lập hộp khung nhìn chuẩn xác cho cả 2D và 3D đã chiếu, khóa tỉ lệ trục, lọc điểm ngoại lai và bảo vệ nhãn biên.
2. **Cú pháp chuẩn:**
   ```latex
   \GeoViewport[<viewport-keys>, <TikZ-opts>]{<id1>, <id2>, ...}
   ```
3. **Bảng Tham số & Khóa:**

| Khóa | Kiểu & Đơn vị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `padding` | Số thực (đơn vị tọa độ) | `1` | Đệm đều 4 phía quanh bounding box hình học. |
| `padding-x` / `padding-y` | Số thực | `1` | Đệm riêng theo trục ngang / trục dọc. |
| `aspect` | `equal` \| `auto` | `equal` | `equal` giữ tỉ lệ $1:1$ giữa trục $x$ và $y$ (bắt buộc cho hình học Euclid); `auto` cho phép co giãn độc lập `fit-width` và `fit-height` (hữu ích cho đồ thị hàm số). |
| `fit-width` / `fit-height` | Kích thước TeX | Rỗng | Co giãn đơn vị `x, y` sao cho hộp hình học khớp kích thước giấy yêu cầu. |
| `label-margin` | Kích thước TeX (`mm`/`pt`) | `6mm` | Nới riêng vùng `\clip` thêm khoảng an toàn cho nhãn biên mà giữ nguyên biên hình học cho `\GeoDrawLine`/`\GeoDrawRay` và khung `draw=true`. |
| `draw` | Boolean | `false` | Vẽ viền chữ nhật hộp hình học (nhận thêm `<TikZ-opts>` trực tiếp). |
| `outlier-factor` | Số thực | `0` (tắt) | Loại bỏ điểm văng xa quá hệ số này lần khoảng cách trung vị (cần $\ge 3$ điểm). |
| `outlier-arrows` | Boolean | `false` | Vẽ mũi tên ở biên hộp hướng về các điểm ngoại lai bị loại. |
| `outlier-style` | Chuỗi TikZ | `->, thick` | Kiểu mũi tên ngoại lai. |

4. **Hành vi & Xử lý biên:** **Quy tắc vị trí:** Phải đặt `\GeoViewport` **trước** các lệnh vẽ muốn bị cắt/co giãn theo khung nhìn (vì `fit-width` đặt đơn vị trục và `\clip` chỉ áp dụng cho các nét vẽ phía sau). Khi `geofigure[projection=...]` đang bật, `\GeoViewport` tự chiếu các điểm 3D sang `(u, v)` trước khi tính bounding box. Đối tượng `nan` bị bỏ qua êm ái.
5. **Ví dụ:**
   ```latex
   \GeoViewport[padding=0.5, fit-width=0.65\linewidth, label-margin=6mm]{A,B,C,K}
   ```

---

#### `\GeoGrid`
1. **Mục đích:** Vẽ lưới ô vuông/ô ly học sinh và hệ trục tọa độ 2D ($Oxy$) hoặc 3D ($Oxyz$) chuẩn Sách giáo khoa.
2. **Cú pháp chuẩn:**
   ```latex
   \GeoGrid[<grid-keys>, <TikZ-opts>]
   ```
3. **Bảng Tham số & Khóa:**

| Khóa | Kiểu & Đơn vị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `grid` | Boolean (`true`\|`false`) | `true` | Bật/tắt lưới ô vuông (đặt `grid=false, axes=true` để chỉ vẽ hệ trục tọa độ). |
| `subgrid` | Boolean (`true`\|`false`) | `false` | Vẽ thêm lưới phụ chia nhỏ (tạo kiểu vở ô ly khi `subgrid=true, grid=true`). |
| `step` | Số thực | `1` | Bước lưới chính theo các trục. |
| `x-step` / `y-step` / `z-step` | Số thực | `1` | Bước chia riêng cho từng trục. |
| `x-ticks` | `auto` \| `pi` \| `{val1,val2,...}` | `auto` | `pi` tự chia mốc theo $\pi/2, \pi, 3\pi/2...$ cho lượng giác; hoặc truyền danh sách số tùy ý. |
| `axes` | Boolean (`true`\|`false`) | `true` | Vẽ các trục tọa độ kèm mũi tên. |
| `axes-3d` | Boolean (`true`\|`false`) | Tự động (`true` khi `projection=` bật) | Vẽ hệ trục không gian $Oxyz$ (trục $Ox$ hướng chéo ra trước, $Oy$ sang phải, $Oz$ thẳng đứng). |
| `x-label` / `y-label` / `z-label` | Mã LaTeX | `$x$`, `$y$`, `$z$` | Tên hiển thị ở đầu mũi tên các trục. |
| `origin-label` | Mã LaTeX hoặc `none` | `$O$` | Nhãn gốc tọa độ (tự đặt tại góc phần tư thứ III `below left` né trục). |
| `labels` | Boolean (`true`\|`false`) | `true` | Hiện số trên vạch chia trục. |

4. **Hành vi & Xử lý biên:** Đọc miền từ `\GeoViewport` (mặc định $[-4,4]^2$ ở 2D hoặc $[0,4]^3$ ở 3D nếu chưa gọi `\GeoViewport`). Khi bật `layers=true`, lưới vẽ vào `geo-grid` và trục vào `main`.
5. **Ví dụ:**
   ```latex
   \GeoGrid[grid=false, axes=true, x-ticks=pi, origin-label=$O$]
   ```

---

<a id="nhom-2"></a>
### 3.2. Nhóm 2 — Lệnh Vẽ Đa hình & Bộ Lệnh Vẽ Đối tượng 2D

#### `\GeoDraw`
1. **Mục đích:** Lệnh vẽ đa hình một chạm — tự nhận diện kiểu của từng ID từ backend (`\GeoTypeOf`) và điều phối vẽ 2D/3D.
2. **Cú pháp chuẩn:**
   ```latex
   \GeoDraw[<roles>, <draw-keys>, <TikZ-opts>]{<id1>, <id2>, ...}
   ```
3. **Bảng Tham số & Khóa:**

| Khóa | Kiểu & Đơn vị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `primary` \| `secondary` \| `auxiliary` \| `accent` \| `hidden` \| `locus` | Vai trò (hoặc `role=<tên>`) | Theo element | Áp dụng phong cách tầng Role của Theme hiện hành. |
| `samples` / `domain` | Số nguyên / `<a:b>` | `80` / tự động | Chuyển tiếp cho đối tượng `conic` nếu có. |
| `<TikZ-opts>` | Tùy chọn TikZ | — | Truyền thẳng vào lệnh vẽ (`red`, `thick`, `fill=...`). |

4. **Hành vi & Xử lý biên:** Bao phủ 100%: `point` (2D/3D), `line2d`, `line3d`, `circle`, `sphere`, `plane`, `arc`, `triangle`, `ellipse`, `hyperbola`, `parabola`, `sector`, `segment`, `annulus`. Đối tượng `nan` bỏ qua kèm 1 cảnh báo; `scalar` phát `wrong-kind`.
5. **Ví dụ:**
   ```latex
   \GeoDraw[primary]{T, K, L}
   ```

---

#### `\GeoDrawPoint`
1. **Mục đích:** Vẽ một hoặc nhiều điểm (2D hoặc 3D chiếu) với hình dạng sư phạm tùy chọn và gán nhãn nhanh trong cùng 1 lệnh.
2. **Cú pháp chuẩn:**
   ```latex
   \GeoDrawPoint[<point-keys>, <TikZ-opts>]{<P1>, <P2>, ...}
   ```
3. **Bảng Tham số & Khóa:**

| Khóa | Kiểu & Đơn vị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `shape` | `dot` \| `hollow` \| `cross` \| `diamond` | `dot` | `dot`: chấm tròn đặc; `hollow`: chấm tròn rỗng ruột trắng (đầu mút khoảng mở/điểm loại); `cross`: dấu $\times$; `diamond`: hình thoi (quỹ tích). |
| `size` | Kích thước TeX (`pt`/`mm`) hoặc số trần ($\to$ `pt`) | Theo theme (`1.4pt`) | Bán kính / nửa kích thước ký hiệu điểm. |
| `label` | Boolean (`true`\|`false`) | `false` | Khi `true`, tự gọi ngay `\GeoDrawLabel` cho chính danh sách điểm này (tiết kiệm 1 dòng gõ). |
| `labels` | `{A=$A_0$, ...}` | Rỗng | Chuyển tiếp nhãn tùy biến khi bật `label=true`. |
| `<role>` / `<TikZ-opts>` | Vai trò / TikZ | `point` | Ví dụ `aux-point`, `fill=red`. |

4. **Hành vi & Xử lý biên:** Hỗ trợ 2D và 3D chiếu; bỏ qua `nan` kèm 1 cảnh báo. Khi `layers=true`, chấm điểm và nhãn tự lên `geo-nodes`.
5. **Ví dụ:**
   ```latex
   \GeoDrawPoint[label=true]{A,B,C,O}
   \GeoDrawPoint[shape=hollow, size=2pt]{P_open}
   ```

---

#### `\GeoDrawSegment`
1. **Mục đích:** Vẽ **1 hoặc nhiều đoạn thẳng** qua từng cặp điểm (2D hoặc 3D chiếu), hỗ trợ kéo dài hai đầu và gắn nhãn trực tiếp trên cạnh.
2. **Cú pháp chuẩn:**
   ```latex
   \GeoDrawSegment[<segment-keys>, <TikZ-opts>]{<A>, <B>}
   \GeoDrawSegment[<segment-keys>, <TikZ-opts>]{<A>,<B>; <C>,<D>; ...}
   ```
3. **Bảng Tham số & Khóa:**

| Khóa | Kiểu & Đơn vị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `extend` | Số thực (đơn vị tọa độ) hoặc `<dim>` | `0` | Kéo dài đều hai đầu mỗi đoạn. |
| `extend-start` / `extend-end` | Số thực hoặc `<dim>` | `0` | Kéo dài riêng đầu thứ nhất / đầu thứ hai. |
| `label` | Mã LaTeX | Rỗng | Ghi nhãn ngay trên đoạn (ví dụ `label=$a$`, tự đặt ở `midway`). |
| `label-pos` | Neo TikZ (`above`, `below`, `left`, `right`) | `above` | Vị trí nhãn so với đoạn. |
| `sloped` | Boolean (`true`\|`false`) | `false` | Xoay chữ nghiêng song song theo độ dốc đoạn thẳng. |
| `<role>` / `<TikZ-opts>` | Vai trò / TikZ | `segment` | Hỗ trợ `hidden`, `auxiliary`, `dashed`... |

4. **Hành vi & Xử lý biên:** Mỗi cụm phân cách bởi `;` phải có đúng 2 điểm; sai số lượng phát cảnh báo `count` cho cụm đó và tiếp tục cụm sau.
5. **Ví dụ:**
   ```latex
   \GeoDrawSegment[auxiliary]{A,D; B,E; C,F}
   \GeoDrawSegment[label=$a\sqrt{2}$, sloped=true]{A,B}
   ```

---

#### `\GeoDrawRay`
1. **Mục đích:** Vẽ 1 hoặc nhiều tia xuất phát từ gốc `A` qua hướng `B` (2D hoặc 3D chiếu), kèm nhãn tên tia tùy chọn.
2. **Cú pháp chuẩn:**
   ```latex
   \GeoDrawRay[<ray-keys>, <TikZ-opts>]{<A>, <B>}
   \GeoDrawRay[<ray-keys>, <TikZ-opts>]{<A>,<B>; <C>,<D>; ...}
   ```
3. **Bảng Tham số & Khóa:**

| Khóa | Kiểu & Đơn vị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `length` | Số thực (tọa độ) hoặc `auto` | `auto` (cắt `\GeoViewport`, fallback `8`) | Độ dài tia tính từ gốc `A`. |
| `label` | Mã LaTeX | Rỗng | Nhãn đặt ở đầu mút tia (vd `label=$Ox$`). |
| `label-pos` | `end` \| `mid` | `end` | Vị trí đặt nhãn trên tia. |
| `<role>` / `<TikZ-opts>` | Vai trò / TikZ | `ray` (kế thừa `line`) | Ví dụ `->`, `auxiliary`. |

4. **Hành vi & Xử lý biên:** Cắt tia chính xác tại biên `\GeoViewport` khi `length=auto`. Điểm trùng nhau $A \equiv B$ phát cảnh báo `degenerate` và bỏ qua.
5. **Ví dụ:**
   ```latex
   \GeoDrawRay[->, label=$At$]{A,T}
   ```

---

#### `\GeoDrawLine`
1. **Mục đích:** Vẽ **đối tượng đường thẳng** (`line2d` hoặc `line3d`) theo ID — hoàn toàn tách bạch với `\GeoDrawSegment`.
2. **Cú pháp chuẩn:**
   ```latex
   \GeoDrawLine[<line-keys>, <TikZ-opts>]{<L1>, <L2>, ...}
   ```
3. **Bảng Tham số & Khóa:**

| Khóa | Kiểu & Đơn vị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `length` | Số thực hoặc `auto` | `auto` (cắt `\GeoViewport` bằng Liang–Barsky) | Độ dài mỗi phía từ điểm mốc `(x0, y0)` khi không cắt theo khung nhìn. |
| `label` | Mã LaTeX | Rỗng | Đặt tên đường thẳng (vd `label=$d$`, tự đặt lệch nhẹ gần mép cắt). |
| `label-pos` | `start` \| `end` \| `mid` | `end` | Đầu mút ưu tiên đặt tên đường thẳng. |
| `<role>` / `<TikZ-opts>` | Vai trò / TikZ | `line` | Ví dụ `secondary`, `dashed`. |

4. **Hành vi & Xử lý biên:** Chỉ nhận `line2d` hoặc `line3d` (nếu truyền điểm phát `wrong-kind`). Khi cắt Liang–Barsky, nhãn `label=` đặt lui vào trong `2mm` tính từ điểm cắt biên để không chạm khung.
5. **Ví dụ:**
   ```latex
   \GeoDrawLine[secondary, label=$d$]{Eul}
   ```

---

#### `\GeoDrawVector`
1. **Mục đích:** Vẽ mũi tên vector (`->`) từ 1 đối tượng `{V}` (gốc $O$) hoặc 2 điểm `{A, B}` (2D hoặc 3D chiếu).
2. **Cú pháp chuẩn:**
   ```latex
   \GeoDrawVector[<vector-keys>, <TikZ-opts>]{<V>}
   \GeoDrawVector[<vector-keys>, <TikZ-opts>]{<A>, <B>}
   ```
3. **Bảng Tham số & Khóa:**

| Khóa | Kiểu & Đơn vị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `label` | Mã LaTeX | Rỗng | Nhãn tên vector ở giữa mũi tên (vd `label=$\vec{u}$`). |
| `label-pos` | Neo TikZ | `above` | Vị trí nhãn so với thân vector. |
| `<role>` / `<TikZ-opts>` | Vai trò / TikZ | `vector` (kế thừa `segment`) | Mặc định có `->`; tùy biến đầu mũi tên qua `>=stealth`. |

4. **Hành vi & Xử lý biên:** Sai số lượng (khác 1 hoặc 2 ID) phát cảnh báo `count`.
5. **Ví dụ:**
   ```latex
   \GeoDrawVector[accent, label=$\vec{n}$]{A,B}
   ```

---

#### `\GeoDrawCircle`
1. **Mục đích:** Vẽ một hoặc nhiều đường tròn phẳng (`circle`), tùy chọn hiển thị kèm tâm, bán kính minh họa hoặc họa tiết tô đen trắng.
2. **Cú pháp chuẩn:**
   ```latex
   \GeoDrawCircle[<circle-keys>, <TikZ-opts>]{<K1>, <K2>, ...}
   ```
3. **Bảng Tham số & Khóa:**

| Khóa | Kiểu & Đơn vị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `show-center` | Boolean (`true`\|`false`) | `false` | Tự vẽ thêm chấm tâm `(cx, cy)`. |
| `show-radius` | Góc (độ) hoặc rỗng | Rỗng | Nếu truyền góc (vd `show-radius=35`), vẽ đoạn bán kính nét phụ theo góc đó. |
| `radius-label` | Mã LaTeX | Rỗng | Nhãn ghi trên đoạn bán kính minh họa (vd `radius-label=$R$`). |
| `pattern` | Tên họa tiết TikZ (`north east lines`, `dots`...) | Rỗng | Tô họa tiết gạch chéo bên trong (rất hữu ích cho in đề thi đen trắng). |
| `<role>` / `<TikZ-opts>` | Vai trò / TikZ | `circle` | Ví dụ `fill=blue!8`, `primary`. |

4. **Hành vi & Xử lý biên:** Tự động đăng ký vào danh sách tránh nhãn cho `\GeoDrawLabel`. Truyền `sphere` phát cảnh báo gợi ý dùng `\GeoDrawSphere`.
5. **Ví dụ:**
   ```latex
   \GeoDrawCircle[primary, show-center=true, show-radius=30, radius-label=$R$]{K}
   ```

---

#### `\GeoDrawArc`
1. **Mục đích:** Vẽ một hoặc nhiều cung tròn (`arc`), hỗ trợ mũi tên định hướng cung và nhãn cung.
2. **Cú pháp chuẩn:**
   ```latex
   \GeoDrawArc[<arc-keys>, <TikZ-opts>]{<Arc1>, <Arc2>, ...}
   ```
3. **Bảng Tham số & Khóa:**

| Khóa | Kiểu & Đơn vị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `label` | Mã LaTeX | Rỗng | Nhãn đặt tại điểm giữa cung. |
| `<role>` / `<TikZ-opts>` | Vai trò / TikZ | `arc` | Hỗ trợ `->`, `<->` để chỉ hướng quay của cung lượng giác. |

4. **Hành vi & Xử lý biên:** Đọc `cx, cy, r, start_angle, end_angle`; bỏ qua êm ái nếu `nan`.
5. **Ví dụ:**
   ```latex
   \GeoDrawArc[accent, ->, label=$\overset{\frown}{AB}$]{Arc1}
   ```

---

#### `\GeoDrawSector`
1. **Mục đích:** Vẽ và tô màu (hoặc tô họa tiết gạch chéo đen trắng) hình quạt (`sector`), viên phân (`segment`) hoặc vành khăn (`annulus`).
2. **Cú pháp chuẩn:**
   ```latex
   \GeoDrawSector[<sector-keys>, <TikZ-opts>]{<S1>, <S2>, ...}
   ```
3. **Bảng Tham số & Khóa:**

| Khóa | Kiểu & Đơn vị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `fill` | Màu TikZ | Theo element `fill` | Màu nền tô miền. |
| `fill-opacity` | Số thực $[0,1]$ | `0.25` | Độ trong suốt nền tô. |
| `pattern` | Họa tiết TikZ (`north east lines`, `crosshatch`...) | Rỗng | Tô họa tiết gạch chéo phục vụ in ấn/photocopy đen trắng không bị bết mực. |
| `<role>` / `<TikZ-opts>` | Vai trò / TikZ | `arc` / `circle` | Tùy chỉnh đường viền. |

4. **Hành vi & Xử lý biên:** Phân nhánh `sub_type`: `1` (`sector`), `2` (`segment`), `3` (`annulus` dùng `even odd rule`). Khi `layers=true`, vẽ vào `geo-fill`.
5. **Ví dụ:**
   ```latex
   \GeoDrawSector[pattern=north east lines, draw=black]{Sec1}
   ```

---

#### `\GeoDrawPolygon`
1. **Mục đích:** Vẽ đa giác khép kín từ $\ge 3$ điểm (2D/3D) hoặc trực tiếp từ ID `triangle`, tùy chọn vẽ kèm chấm đỉnh và tô họa tiết.
2. **Cú pháp chuẩn:**
   ```latex
   \GeoDrawPolygon[<poly-keys>, <TikZ-opts>]{<A>, <B>, <C>, ...}
   \GeoDrawPolygon[<poly-keys>, <TikZ-opts>]{<T>}
   ```
3. **Bảng Tham số & Khóa:**

| Khóa | Kiểu & Đơn vị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `show-vertices` | Boolean (`true`\|`false`) | `false` | Tự vẽ thêm chấm điểm tại các đỉnh của đa giác. |
| `pattern` | Họa tiết TikZ | Rỗng | Tô họa tiết gạch chéo bên trong đa giác (cho đề thi đen trắng). |
| `<role>` / `<TikZ-opts>` | Vai trò / TikZ | `polygon` | Hỗ trợ `fill=...`, `rounded corners`... |

4. **Hành vi & Xử lý biên:** Hỗ trợ `triangle` (cả chế độ `lean`). Ít hơn 3 điểm phát cảnh báo `count`.
5. **Ví dụ:**
   ```latex
   \GeoDrawPolygon[primary, show-vertices=true, fill=blue!6]{T}
   ```

---

#### `\GeoDrawConic`
1. **Mục đích:** Vẽ trực tiếp đường conic (`ellipse`, `hyperbola` 2 nhánh, `parabola`) kèm các yếu tố sư phạm (tiêu điểm, đường tiệm cận, đường chuẩn, hai trục đối xứng).
2. **Cú pháp chuẩn:**
   ```latex
   \GeoDrawConic[<conic-keys>, <TikZ-opts>]{<C1>, <C2>, ...}
   ```
3. **Bảng Tham số & Khóa:**

| Khóa | Kiểu & Đơn vị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `samples` | Số nguyên | `80` | Số điểm lấy mẫu cho `hyperbola` và `parabola`. |
| `domain` | `<min>:<max>` | `-1.8:1.8` / `-4:4` | Miền tham số $t$. |
| `show-foci` | Boolean (`true`\|`false`) | `false` | Vẽ thêm các tiêu điểm $F_1, F_2$ (hoặc $F$ của parabol) theo `aux-point`. |
| `show-asymptotes` | Boolean (`true`\|`false`) | `false` | *(Hyperbola)* Vẽ thêm hai đường tiệm cận $y = \pm \frac{b}{a}x$ (xoay theo `theta`) bằng nét `auxiliary`. |
| `show-directrix` | Boolean (`true`\|`false`) | `false` | Vẽ thêm đường chuẩn ($\Delta$) bằng nét `auxiliary`. |
| `show-axes` | Boolean (`true`\|`false`) | `false` | Vẽ hai trục đối xứng chính/phụ của conic bằng nét `auxiliary`. |

4. **Hành vi & Xử lý biên:** Tính trực tiếp hình học các đường tiệm cận, trục và đường chuẩn từ `(cx, cy, a, b, theta)` và `id_focus` (tôn trọng `\GeoViewport` nếu đang bật).
5. **Ví dụ:**
   ```latex
   \GeoDrawConic[primary, show-foci=true, show-asymptotes=true]{H}
   ```

---

#### `\GeoDrawLocus`
1. **Mục đích:** Vẽ quỹ tích điểm biến thiên theo tham số, tự ngắt tại điểm nhảy cóc/vô cực và tùy chọn mũi tên chỉ chiều chuyển động.
2. **Cú pháp chuẩn:**
   ```latex
   \GeoDrawLocus[<locus-keys>, <TikZ-opts>]{<setup-body>}
   ```
3. **Bảng Tham số & Khóa:**

| Khóa | Kiểu & Đơn vị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `var` | Tên macro | `t` | Biến quét (dùng `\t` trong `<setup-body>`). |
| `from` / `to` | Số thực | `0` / `1` | Cận đầu / cận cuối tham số. |
| `steps` | Số nguyên | `40` | Số bước chia. |
| `point` | ID điểm | Bắt buộc | Điểm cần ghi quỹ tích. |
| `cycle` | Boolean | `false` | Nối khép kín đầu–cuối. |
| `smooth` | Boolean | `true` | Nội suy mượt đường cong. |
| `jump-threshold` | Số thực (đơn vị tọa độ) | `0` (tắt) | Tự ngắt thành nhánh mới nếu khoảng cách 2 điểm liên tiếp vượt ngưỡng (chống vạch thẳng nối bậy qua tiệm cận). |
| `show-direction` | Boolean (`true`\|`false`) | `false` | Đặt mũi tên nhỏ ở giữa quỹ tích chỉ chiều tăng của tham số. |

4. **Hành vi & Xử lý biên:** Điểm mẫu `nan` tự ngắt nhánh mà không báo lỗi TikZ; mặc định dùng style `locus-plot`.
5. **Ví dụ:**
   ```latex
   \GeoDrawLocus[var=u, from=0, to=6.283, steps=60, point=M, cycle=true, show-direction=true]{
     \GeoPoint{id=M, pos={2*cos(\u), sin(\u)}}
   }
   ```

---

<a id="nhom-3"></a>
### 3.3. Nhóm 3 — Lệnh Vẽ Hình học Không gian 3D

> **Nguyên tắc 3D:** Bật `projection=<ortho|isometric|cabinet|cavalier|perspective>` trên `geofigure`. Mọi lệnh ở Nhóm 2 (`\GeoDrawPoint`, `\GeoDrawSegment`, `\GeoDrawRay`, `\GeoDrawLine`, `\GeoDrawVector`, `\GeoDrawPolygon`) đều tự động hỗ trợ tọa độ 3D.

#### `\GeoDrawPlane`
1. **Mục đích:** Vẽ mặt phẳng 3D (`plane`) với hình bình hành đại diện và **ký hiệu tên mặt phẳng ở góc chuẩn SGK Toán Việt Nam** (vạch góc nhỏ bao quanh tên $(\alpha)$).
2. **Cú pháp chuẩn:**
   ```latex
   \GeoDrawPlane[<plane-keys>, <TikZ-opts>]{<P1>, <P2>, ...}
   ```
3. **Bảng Tham số & Khóa:**

| Khóa | Kiểu & Đơn vị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `size` | Số thực (đơn vị 3D) | `4` | Cạnh hình bình hành đại diện (khi không dùng `through=`). |
| `center` | ID điểm 3D | Điểm mốc `(x0,y0,z0)` | Tâm hình bình hành đại diện. |
| `through` | `{A,B,C}` hoặc `{A,B,C,D}` | Rỗng | Nếu truyền 3 hoặc 4 điểm trên mặt phẳng, dùng chính các điểm đó dựng hình bình hành ranh giới (rất tiện cho mặt phẳng đáy $(ABCD)$). |
| `label` | Mã LaTeX | Rỗng | Tên mặt phẳng (vd `label=$(\alpha)$` hoặc `label=$(P)$`). |
| `label-corner` | `sw` \| `se` \| `nw` \| `ne` | `sw` | Góc đặt ký hiệu tên mặt phẳng kèm hai vạch góc song song hai cạnh biên. |
| `fill` / `fill-opacity` | Màu / `[0,1]` | Theo theme / `0.15` | Tô nền mờ mặt phẳng. |

4. **Hành vi & Xử lý biên:** Yêu cầu bật `geofigure[projection=...]`; khi bật `layers=true`, phần tô nằm ở `geo-fill`.
5. **Ví dụ:**
   ```latex
   \GeoDrawPlane[through={A,B,C,D}, label=$(\alpha)$, label-corner=sw]{P_base}
   ```

---

#### `\GeoDrawSphere`
1. **Mục đích:** Vẽ mặt cầu 3D (`sphere`) chuẩn SGK gồm viền tròn, xích đạo thấy/khuất, tùy chọn tâm/bán kính và đường tròn giao tuyến với mặt phẳng.
2. **Cú pháp chuẩn:**
   ```latex
   \GeoDrawSphere[<sphere-keys>, <TikZ-opts>]{<S1>, <S2>, ...}
   ```
3. **Bảng Tham số & Khóa:**

| Khóa | Kiểu & Đơn vị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `equator` | Boolean | `true` | Vẽ đường tròn lớn nằm ngang (nửa sau nét khuất `hidden`, nửa trước nét `secondary`/`primary`). |
| `tilt` | Góc (độ) | `18` | Độ nghiêng biểu kiến của elip xích đạo. |
| `show-center` | Boolean | `false` | Vẽ chấm tâm cầu `(cx, cy, cz)`. |
| `show-radius` | Góc (độ) hoặc rỗng | Rỗng | Vẽ bán kính minh họa từ tâm ra biên kèm `radius-label=`. |
| `cut-by` | ID đối tượng `plane` | Rỗng | Tính và vẽ luôn đường tròn giao tuyến (elip chiếu 3D, nửa sau `hidden`) nếu mặt phẳng cắt mặt cầu! |
| `shade` | Boolean | `false` | Tô bóng 3D (`ball color=...`). |

4. **Hành vi & Xử lý biên:** Nếu `cut-by=` chỉ định mặt phẳng không cắt mặt cầu ($d > R$), bỏ qua đường giao tuyến kèm 1 cảnh báo nhẹ.
5. **Ví dụ:**
   ```latex
   \GeoDrawSphere[show-center=true, cut-by=P_alpha]{Sph}
   ```

---

#### `\GeoDrawSolid`
1. **Mục đích:** Vẽ khối đa diện 3D (tự động tách mặt thấy/cạnh khuất và tô thiết diện) hoặc vẽ trực tiếp khối tròn xoay chuẩn SGK (`cylinder`, `cone`).
2. **Cú pháp chuẩn:**
   ```latex
   \GeoDrawSolid[<solid-keys>, <TikZ-opts>]{faces={{<A>,<B>,<C>,...}, ...}}
   \GeoDrawSolid[shape=cylinder|cone, center=<O>, apex=<S>|top=<O'>, radius=<r>, <TikZ-opts>]{}
   ```
3. **Bảng Tham số & Khóa:**

| Khóa | Kiểu & Đơn vị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `faces` | Danh sách mặt | — | Các mặt đa diện (đỉnh liệt kê theo quy tắc bàn tay phải hướng ra ngoài). Tự tính pháp tuyến hướng camera: cạnh chỉ thuộc mặt quay sau $\to$ vẽ `hidden`. |
| `highlight-face` | `{M,N,P,...}` hoặc ID các điểm thiết diện | Rỗng | Tô nổi bật một mặt hoặc một **thiết diện** cắt qua khối (`fill=...`, `accent`). |
| `fill-faces` | Boolean | `false` | Tô mờ các mặt hướng về phía người nhìn. |
| `shape` | `polyhedron` \| `cylinder` \| `cone` | `polyhedron` | `cylinder` (hình trụ: 2 đáy elip, mặt dưới có nửa sau `hidden`, 2 đường sinh, trục $OO'$ nét khuất); `cone` (hình nón: đáy elip thấy/khuất, 2 đường sinh từ `apex`, đường cao $SO$ nét khuất). |
| `center` / `top` / `apex` | ID điểm 3D | — | Tâm đáy dưới, tâm đáy trên (`cylinder`) hoặc đỉnh (`cone`). |
| `radius` | Số thực | — | Bán kính đáy cho `cylinder` / `cone`. |
| `show-axis` | Boolean | `true` | *(Trụ/Nón)* Vẽ đường cao / trục $OO'$ hoặc $SO$ bằng nét `hidden`/`auxiliary`. |

4. **Hành vi & Xử lý biên:** Cho phép ghi đè nét từng cạnh sau đó bằng `\GeoDrawSegment` nếu muốn nhấn mạnh cạnh đặc biệt.
5. **Ví dụ:**
   ```latex
   \GeoDrawSolid[highlight-face={M,N,P}]{faces={{D,C,B,A},{S,A,B},{S,B,C},{S,C,D},{S,D,A}}}
   \GeoDrawSolid[shape=cone, center=O, apex=S, radius=2.5]{}
   ```

---

<a id="nhom-4"></a>
### 3.4. Nhóm 4 — Đánh dấu Hình học & Gán nhãn Thông minh

#### `\GeoMarkRightAngle`
1. **Mục đích:** Đánh dấu góc vuông tại đỉnh giữa `B` của bộ 3 điểm `{A, B, C}`.
2. **Cú pháp chuẩn:**
   ```latex
   \GeoMarkRightAngle[<mark-keys>, <TikZ-opts>]{<A>, <B>, <C>}
   ```
3. **Bảng Tham số & Khóa:**

| Khóa | Kiểu & Đơn vị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `mark` | `square` \| `dot` | `square` | `square`: ô vuông góc chuẩn SGK VN/Mỹ; `dot`: cung phần tư kèm chấm tròn giữa chuẩn châu Âu. |
| `size` | Kích thước TeX (`mm`/`pt`) hoặc số trần ($\to$ `mm`) | `2.5mm` | Kích thước dấu vuông trên trang in (độc lập `scale=`). |
| `fill` | Màu TikZ | Theo theme | Tô nền ô vuông (vd `fill=blue!12`). |

4. **Hành vi & Xử lý biên:** Hỗ trợ 2D và 3D chiếu; bỏ qua êm ái nếu suy biến/`nan`.
5. **Ví dụ:**
   ```latex
   \GeoMarkRightAngle[mark=square, size=2.4mm, fill=blue!10]{A,H,B}
   ```

---

#### `\GeoMarkAngle`
1. **Mục đích:** Đánh dấu cung góc tại đỉnh giữa `B` của `{A, B, C}`, hỗ trợ nhiều cung, vạch chéo đen trắng, góc tù/phản (`reflex`), góc định hướng và tô nền.
2. **Cú pháp chuẩn:**
   ```latex
   \GeoMarkAngle[<angle-keys>, <TikZ-opts>]{<A>, <B>, <C>}
   ```
3. **Bảng Tham số & Khóa:**

| Khóa | Kiểu & Đơn vị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `radius` | Kích thước TeX (`mm`/`pt`) | `5mm` | Bán kính cung trên trang in. |
| `arcs` | Số nguyên ($\ge 1$) | `1` | Số cung đồng tâm. |
| `ticks` | Số nguyên ($\ge 0$) | `0` | Số gạch nhỏ cắt ngang cung (phân biệt các cặp góc bằng nhau khi in đen trắng). |
| `gap` | Kích thước TeX (`mm`/`pt`) | `1.2mm` | Khoảng cách giữa các cung khi `arcs > 1`. |
| `reflex` | Boolean (`true`\|`false`) | `false` | `false`: luôn lấy góc nhỏ ($< 180^\circ$); `true`: lấy góc phản ($> 180^\circ$). |
| `directed` | Boolean (`true`\|`false`) | `false` | Vẽ mũi tên định hướng từ tia `BA` sang tia `BC`. |
| `fill` | Màu TikZ | Rỗng | Tô mờ hình quạt góc (ví dụ `fill=orange!15`). |
| `label` | Mã LaTeX | Rỗng | Nhãn góc (vd `$\alpha$`, `$60^\circ$`). |
| `eccentricity` | Số thực | `1.45` | Tỉ lệ bán kính đặt `label`. |
| `label-style` | Chuỗi TikZ | Theo `point-label` | Kiểu riêng cho nhãn góc. |

4. **Hành vi & Xử lý biên:** Hỗ trợ 2D và 3D chiếu; điểm trùng hoặc `nan` bỏ qua kèm 1 cảnh báo.
5. **Ví dụ:**
   ```latex
   \GeoMarkAngle[arcs=1, ticks=2, radius=5.5mm, fill=orange!15, label=$\alpha$]{B,A,C}
   ```

---

#### `\GeoMarkEqual`
1. **Mục đích:** Đánh dấu các đoạn thẳng bằng nhau theo từng cặp điểm `{A, B, C, D, ...}` với 4 kiểu ký hiệu trực quan.
2. **Cú pháp chuẩn:**
   ```latex
   \GeoMarkEqual[<equal-keys>, <TikZ-opts>]{<A>, <B>, <C>, <D>, ...}
   ```
3. **Bảng Tham số & Khóa:**

| Khóa | Kiểu & Đơn vị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `mark` | `tick` \| `cross` \| `circle` \| `wave` | `tick` | `tick`: vạch thẳng; `cross`: dấu chéo $\times$; `circle`: chấm tròn nhỏ giữa đoạn; `wave`: dấu ngã/sóng đôi. |
| `ticks` | Số nguyên ($\ge 1$) | `1` | Số lượng ký hiệu lặp lại trên mỗi đoạn. |
| `size` | Kích thước TeX (`mm`/`pt`) | `2.2mm` | Kích thước ký hiệu trên trang in. |
| `gap` | Kích thước TeX (`mm`/`pt`) | `1.1mm` | Khoảng cách giữa các vạch khi `ticks > 1`. |
| `tilt` | Góc (độ) | `0` | Độ nghiêng của vạch `tick` so với pháp tuyến đoạn. |

4. **Hành vi & Xử lý biên:** Yêu cầu số chẵn điểm $\ge 2$; nếu lẻ phát cảnh báo `count`. Hỗ trợ 2D và 3D chiếu.
5. **Ví dụ:**
   ```latex
   \GeoMarkEqual[mark=tick, ticks=2, tilt=20]{A,D,B,C}
   ```

---

#### `\GeoMarkParallel`
1. **Mục đích:** Đánh dấu các cặp đoạn/đường thẳng song song bằng ký hiệu mũi tên (`>`, `>>`, `>>>`) ở giữa đoạn.
2. **Cú pháp chuẩn:**
   ```latex
   \GeoMarkParallel[<parallel-keys>, <TikZ-opts>]{<A>, <B>, <C>, <D>, ...}
   ```
3. **Bảng Tham số & Khóa:**

| Khóa | Kiểu & Đơn vị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `arrows` | Số nguyên ($1\|2\|3$) | `1` | Số mũi tên song song (`>` hoặc `>>` hoặc `>>>`) phân biệt từng cặp đường song song. |
| `pos` | Số thực $[0,1]$ | `0.5` | Vị trí đặt mũi tên dọc theo đoạn từ điểm đầu đến điểm cuối. |
| `size` | Kích thước TeX (`mm`/`pt`) | `2.2mm` | Kích thước đầu mũi tên. |
| `gap` | Kích thước TeX (`mm`/`pt`) | `1.2mm` | Khoảng cách giữa các mũi tên khi `arrows > 1`. |

4. **Hành vi & Xử lý biên:** Tự hướng mũi tên cùng chiều $\overrightarrow{AB}$ và $\overrightarrow{CD}$ (nhận số chẵn điểm $\ge 4$ theo từng cặp). Hỗ trợ 2D và 3D chiếu.
5. **Ví dụ:**
   ```latex
   \GeoMarkParallel[arrows=2]{A,B,D,C}
   ```

---

#### `\GeoMarkLength`
1. **Mục đích:** Ghi kích thước / độ dài đoạn thẳng nằm ngoài cạnh bằng ngoặc nhọn (`brace`) hoặc đường gióng mũi tên hai đầu (`dimension`).
2. **Cú pháp chuẩn:**
   ```latex
   \GeoMarkLength[<length-keys>, <TikZ-opts>]{<A>, <B>}
   ```
3. **Bảng Tham số & Khóa:**

| Khóa | Kiểu & Đơn vị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `label` | Mã LaTeX | Bắt buộc (hoặc `auto` đọc `\GeoDistance`) | Nội dung kích thước, vd `$a\sqrt{2}$`, `$5\text{ cm}$`. |
| `style` | `brace` \| `dimension` | `dimension` | `brace`: ngoặc nhọn TikZ (`decorate, decoration={brace}`); `dimension`: hai vạch gióng vuông góc + mũi tên hai đầu `<->`. |
| `offset` | Kích thước TeX (`mm`/`pt`) | `4.5mm` | Khoảng đẩy ra ngoài cạnh so với đoạn $AB$. |
| `side` | `left` \| `right` | `right` | Phía đẩy ra (theo hướng $\overrightarrow{AB}$). |
| `sloped` | Boolean (`true`\|`false`) | `true` | Xoay chữ song song với đoạn (hoặc `false` để chữ luôn nằm ngang). |

4. **Hành vi & Xử lý biên:** Hỗ trợ 2D và 3D chiếu. Nếu `label=auto`, tự truy xuất khoảng cách thực từ `\GeoDistance{A,B}`.
5. **Ví dụ:**
   ```latex
   \GeoMarkLength[style=dimension, offset=5mm, label=$a$]{B,C}
   \GeoMarkLength[style=brace, offset=3mm, label=$h$]{S,H}
   ```

---

#### `\GeoDrawLabel`
1. **Mục đích:** Hệ thống gán nhãn thống nhất cho **cả Điểm lẫn Đối tượng Hình học** (đường thẳng, đường tròn, tia), tự động né nét đã vẽ và hỗ trợ lớp nền che nét (`halo=true`).
2. **Cú pháp chuẩn:**
   ```latex
   \GeoDrawLabel[<label-keys>, <TikZ-opts>]{<id1>, <id2>, ...}
   ```
3. **Bảng Tham số & Khóa:**

| Khóa | Kiểu & Đơn vị | Mặc định | Ý nghĩa |
|---|---|---|---|
| `mode` | `auto` \| `manual` | `auto` (chuyển `manual` nếu có `pos=` hoặc `text=`) | Chọn lực đẩy tự động né nét hay neo thủ công. |
| `pos` | Neo TikZ (`above`, `below left`...) | `above right` (manual) | Vị trí neo cố định khi tinh chỉnh từng điểm. |
| `distance` | Kích thước TeX (`mm`/`pt`) | `3.5mm` | Khoảng cách dịch chuyển theo **tọa độ giấy** (bất biến với `scale=`). |
| `labels` | `{id1=$A_0$, d1=$(d)$, ...}` | Rỗng | Ghi đè nội dung hiển thị cho từng ID trong danh sách (bắt buộc khi đặt tên cho `line2d`/`circle` không muốn hiện ID thô). |
| `text` | Mã LaTeX | Rỗng | Nội dung tùy biến khi gọi 1 đối tượng đơn lẻ. |
| `halo` | Boolean (`true`\|`false`) | `false` (khuyến nghị `true` trên hình dày nét) | Bọc lớp nền che phía sau chữ (trùng màu `canvas` hoặc trắng mờ), giúp chữ không bị nét vẽ cắt ngang khó đọc! |
| `auto-avoid` | Boolean | `true` | Tự động né mọi đường thẳng, đường tròn và đoạn thẳng đã vẽ trong `geofigure`. |
| `avoid` | `{L1, K1, ...}` | Rỗng | Chỉ định thêm đối tượng cần né. |
| `leader` | Boolean | `false` | Vẽ đường dẫn mảnh từ điểm ra nhãn. |

4. **Hành vi & Xử lý biên:** Tự format ID điểm (`A'` $\to A^{\prime}$, `H_a` $\to H_a$). Với đối tượng đường thẳng (`line2d`), đặt nhãn tại vị trí cách mép cắt `3mm` lệch pháp tuyến; với đường tròn (`circle`), đặt tại điểm đẹp trên cung ít vướng nhất.
5. **Ví dụ:**
   ```latex
   \GeoDrawLabel[halo=true, labels={O=$O^*$, Eul=$(e)$}]{A,B,C,O,Eul}
   ```

---

<a id="nhom-5"></a>
### 3.5. Nhóm 5 — Hệ thống Theme Engine 3 Tầng

#### `\GeoDefineTheme`
1. **Mục đích:** Khai báo hoặc ghi đè một theme theo cấu trúc 3 tầng hoàn chỉnh (toàn bộ `kebab-case`).
2. **Cú pháp chuẩn:**
   ```latex
   \GeoDefineTheme{<theme-name>}{inherits=<parent>, <role-or-element>={<value>}, ...}
   ```
3. **Bảng Tham số & Khóa:** `inherits` (tên theme cha, mặc định `default`), 6 khóa Role (`primary`, `secondary`, `auxiliary`, `accent`, `hidden`, `locus`), và 22 khóa Element chuẩn `kebab-case` (bảng chi tiết ở Phần 4).
4. **Hành vi & Xử lý biên:** Cho phép ghi đè sạch 1 lần lên 4 preset tích hợp (`exam`, `textbook`, `slide`, `blueprint`). Khóa lạ phát cảnh báo `theme-element` và bỏ qua.
5. **Ví dụ:**
   ```latex
   \GeoDefineTheme{de-thi-so}{
     inherits = exam,
     accent   = { draw=black, line width=1.2pt },
     label-halo = { fill=white, inner sep=1pt }
   }
   ```

---

#### `\GeoTheme` & `\GeoThemeStyle`
- **`\GeoTheme{<tên>}`:** Đổi theme hiện hành cho toàn tài liệu (`default`, `exam`, `textbook`, `slide`, `blueprint`, hoặc tùy biến). Phát `theme-unknown` nếu chưa định nghĩa.
- **`\GeoThemeStyle{<role-or-element>}` *(Expandable)*:** Trả về chuỗi tùy chọn TikZ đã phân giải theo 3 tầng cho phần tử đó trong theme hiện hành.

---

<a id="phan-4"></a>
## Phần 4: Đặc tả Chi tiết Hệ thống Theme Engine 3 Tầng

### 4.1. Sơ đồ Phân tầng Kế thừa & Thứ tự Ưu tiên

```mermaid
flowchart TD
    T1["Tầng 1: Role Styles<br/>(primary, secondary, auxiliary, accent, hidden, locus)"] -->|"Tự động kế thừa Role chủ quản<br/>nếu Element không ghi đè riêng"| T2["Tầng 2: 22 Element Defaults<br/>(canvas, grid, axes, point, segment, line, circle,<br/>plane, sphere, fill, right-angle-mark, parallel-mark, dimension, label-halo...)"]
    T2 -->|"Truyền trực tiếp trong [...]"| T3["Tầng 3: Local Overrides<br/>([hidden], [accent, thick], [halo=true])"]
```

**Thứ tự ưu tiên (cao $\to$ thấp):**
1. **Local Override (Tầng 3):** `<TikZ-opts>` hoặc khóa trực tiếp trong `[...]` của lệnh gọi.
2. **Explicit Role (Tầng 1 chọn tường minh):** `[secondary]`, `[hidden]`, `[accent]`...
3. **Element Default (Tầng 2):** Cấu hình riêng của element trong theme hiện hành.
4. **Role Fallback (Tầng 1 chủ quản):** Nếu theme hiện tại không ghi đè element nét vẽ (`segment`, `line`, `ray`, `vector`, `circle`, `arc`, `polygon`, `plane`, `sphere`), tự động lấy `primary` của theme đó!
5. **Default Theme Fallback:** Rơi về `default` nếu theme hiện tại và theme cha đều chưa đặt.

### 4.2. Danh mục Đầy đủ 6 Role & 22 Element (100% `kebab-case`, 0 khóa mồ côi)

| Nhóm | Tên Element | Role chủ quản | Giá trị mặc định ở `default` | Lệnh tiêu thụ |
|---|---|---|---|---|
| **Khung & Lưới** | `canvas` | — | `none` *(nền trong suốt)* | `geofigure` |
| | `grid` | — | `draw=black!12, very thin` | `\GeoGrid` |
| | `axes` | — | `draw=black!75, line width=0.6pt, ->` | `\GeoGrid` |
| **Điểm & Nhãn** | `point` | — | `circle, fill=black, draw=white, line width=0.5pt, inner sep=1.4pt` | `\GeoDrawPoint` |
| | `aux-point` | — | `rectangle, fill=white, draw=black, line width=0.5pt, inner sep=1.5pt` | `\GeoDrawPoint[aux-point]`, `show-foci` |
| | `locus-point` | — | `rectangle, rotate=45, fill=black!70, draw=black, line width=0.5pt, inner sep=1.2pt` | `\GeoDrawPoint[locus-point]` |
| | `point-label` | — | `font=\normalsize, text=black` | `\GeoDrawLabel`, `\GeoMarkAngle` |
| | `label-halo` | — | `fill=white, fill opacity=0.82, text opacity=1, inner sep=1pt, rounded corners=1pt` | `\GeoDrawLabel[halo=true]` |
| **Nét 2D & 3D** | `segment`, `line`, `ray`, `vector`, `circle`, `arc`, `polygon`, `plane`, `sphere` *(9 elements)* | `primary` | Kế thừa từ `primary` (`line width=0.9pt, solid, draw=black`) | Các lệnh `\GeoDraw*` tương ứng |
| **Tô & Quỹ tích** | `fill` | — | `black!10` | `\GeoDrawSector`, `\GeoDrawPlane`, `\GeoDrawPolygon` |
| | `locus-plot` | `locus` | `line width=0.9pt, dashdotted, draw=black!85` | `\GeoDrawLocus` |
| **Đánh dấu & Chú giải** | `angle-mark` | — | `line width=0.6pt, draw=black` | `\GeoMarkAngle` |
| | `right-angle-mark` | — | `line width=0.6pt, draw=black` | `\GeoMarkRightAngle` |
| | `equal-tick` | — | `line width=0.6pt, draw=black` | `\GeoMarkEqual` |
| | `parallel-mark` | — | `line width=0.65pt, draw=black` | `\GeoMarkParallel` |
| | `dimension` | — | `line width=0.5pt, draw=black!80, font=\footnotesize` | `\GeoMarkLength` |
| | `plane-label` | — | `font=\small, draw=black!80, line width=0.5pt` | `\GeoDrawPlane[label=...]` |
| | `leader` | — | `gray!60, thin` | `\GeoDrawLabel[leader=true]` |

*(Lưu ý: 9 elements nét vẽ dùng chung chuẩn kế thừa từ `primary`, cộng 13 elements chuyên biệt khác = 22 elements, mọi element đều gắn trực tiếp với ít nhất 1 lệnh ở Phần 3).*

### 4.3. Thông số Chuẩn của 5 Theme Dựng sẵn

| Preset | `canvas` | `primary` | `secondary` | `auxiliary` | `accent` | `hidden` | `point` & `point-label` |
|---|---|---|---|---|---|---|---|
| `default` | `none` | `0.9pt, solid, black` | `0.7pt, densely dashed, black!80` | `0.5pt, densely dotted, black!65` | `1.0pt, solid, black` | `0.65pt, dashed, black!70` | Chấm đen `1.4pt`, nhãn `\normalsize` |
| `exam` | `none` | `0.85pt, solid, black` | `0.65pt, densely dashed, black!85` | `0.45pt, densely dotted, black!60` | `1.1pt, solid, black` | `0.6pt, dashed, black!65` | Chấm đen `1.2pt`, nhãn `\small`, `fill=black!10` |
| `textbook` | `none` | `0.95pt, solid, blue!70!black` | `0.75pt, densely dashed, red!70!black` | `0.55pt, densely dotted, black!55` | `1.1pt, solid, orange!85!black` | `0.65pt, dashed, blue!45!black!65` | Chấm đỏ `1.4pt`, nhãn `\small`, `fill=blue!12` |
| `slide` | `none` | `1.4pt, solid, blue!80!black` | `1.1pt, dashed, orange!85!black` | `0.8pt, densely dotted, black!50` | `1.5pt, solid, red!80!black` | `0.95pt, dashed, gray!75` | Chấm đỏ `2.0pt`, nhãn `\normalsize\bfseries`, `fill=blue!18` |
| `blueprint` | `#0F172A` | `1.0pt, solid, white` | `0.8pt, densely dashed, cyan!60` | `0.55pt, densely dotted, white!55` | `1.2pt, solid, yellow!90!orange` | `0.7pt, dashed, white!45` | Chấm vàng `1.5pt`, nhãn `white`, `label-halo={fill=#0F172A}` |

---

<a id="phan-5"></a>
## Phần 5: Bộ Ví dụ Thực chiến End-to-End

### 5.1. Bài toán Hình học Phẳng Olympiad (Đề thi Đen trắng — Theme `exam`)

```latex
\documentclass{article}
\usepackage{fastgeo-draw}
\begin{document}
\begin{geofigure}[theme=exam]
  \GeoPoint{id=A, pos={1,4}}
  \GeoPoint{id=B, pos={0,0}}
  \GeoPoint{id=C, pos={5,0}}
  \GeoTriangle{id=T, vertices={A,B,C},
    centers={circumcenter=O, orthocenter=H},
    circles={circumcircle=K}}
  \GeoPoint{id=D, type=projection, point=A, onto-line={B,C}}
  \GeoPoint{id=M, type=midpoint, of={A,B}}
  \GeoPoint{id=N, type=midpoint, of={A,C}}
  \GeoLine{id=Eul, through={O,H}}

  \GeoViewport[padding=0.5, fit-width=0.6\linewidth, label-margin=6mm]{A,B,C,K}
  \GeoDraw[primary]{T, K}
  \GeoDrawSegment[auxiliary]{A,D; M,N}
  \GeoDrawLine[secondary, label=$e$]{Eul}
  \GeoMarkRightAngle[mark=square, fill=black!10]{A,D,C}
  \GeoMarkParallel[arrows=1]{M,N,B,C}
  \GeoMarkEqual[mark=tick, ticks=2]{A,M,M,B}
  \GeoMarkLength[style=dimension, offset=5mm, label=$a$]{B,C}
  \GeoDrawPoint[label=true]{A,B,C,D,M,N,O,H}
\end{geofigure}
\end{document}
```

### 5.2. Hypebol, Tiệm cận, Tiêu điểm & Miền Quạt Gạch chéo (Theme `textbook`)

```latex
\documentclass{article}
\usepackage{fastgeo-draw}
\begin{document}
\begin{geofigure}[theme=textbook, layers=true]
  \GeoPoint{id=O, pos={0,0}}
  \GeoHyperbola{id=H, center=O, a=2, b=1.5}
  \GeoSector{id=Sec, type=sector, center=O, radius=1.2, start-angle=-37, end-angle=37}

  \GeoViewport[padding=0.6, fit-width=9cm, label-margin=6mm]{O,H}
  \GeoGrid[grid=false, axes=true, origin-label=$O$]
  \GeoDrawSector[pattern=north east lines, draw=blue!50!black]{Sec}
  \GeoDrawConic[primary, domain=-1.6:1.6, show-foci=true, show-asymptotes=true]{H}
  \GeoDrawLabel[halo=true]{O}
\end{geofigure}
\end{document}
```

### 5.3. Hình học Không gian 3D: Chóp `S.ABCD`, Mặt phẳng $(\alpha)$ & Giao tuyến Cầu (Theme `blueprint`)

```latex
\documentclass{article}
\usepackage{fastgeo-draw}
\begin{document}
\begin{geofigure}[theme=blueprint, projection=cabinet, view={60,25}, layers=true]
  \GeoPoint{id=A, pos={0,0,0}} \GeoPoint{id=B, pos={4,0,0}}
  \GeoPoint{id=C, pos={4,4,0}} \GeoPoint{id=D, pos={0,4,0}}
  \GeoPoint{id=S, pos={1,1,4.5}}
  \GeoPlane{id=Pbase, through={A,B,C}}
  \GeoSphere{id=Sph, center=S, radius=1.8}

  \GeoDrawPlane[through={A,B,C,D}, label=$(\alpha)$, label-corner=sw]{Pbase}
  \GeoDrawSolid[highlight-face={A,B,C,D}]{faces={{D,C,B,A},{S,A,B},{S,B,C},{S,C,D},{S,D,A}}}
  \GeoDrawSphere[secondary, show-center=true, cut-by=Pbase]{Sph}
  \GeoDrawPoint[label=true]{S,A,B,C,D}
\end{geofigure}
\end{document}
```

---

<a id="phan-6"></a>
## Phần 6: Hợp đồng Tối thiểu với Backend `fastgeo`

Để đảm bảo tính khả thi 100% khi triển khai bằng `expl3` + `TikZ` mà vẫn giữ ranh giới sạch (`qa/lint_frontend.py` = 0 lỗi), hợp đồng được tách làm 2 phần rõ ràng:

### 6.1. Dùng được ngay với Backend `fastgeo v2.4.0` hiện tại
1. **Phạm vi & Kiểm tra kiểu:** `\GeoRequireVersion`, `\GeoScopeBegin`/`End`, `\GeoSetupPush`/`Pop`, `\GeoIfDefined`, `\GeoTypeOf`, `\GeoIfType`, `\GeoIfThemesOn`.
2. **Đọc số học cơ bản:** `\GeoVal`, `\GeoValP`, `\GeoNum` đọc các thuộc tính hiện có (`point`/`vector`: `dim,x,y,z`; `line2d`: `x0,y0,ux,uy`; `line3d`: `x0,y0,z0,ux,uy,uz`; `plane`: `a,b,c,d,x0,y0,z0,unx,uny,unz`; `circle`/`sphere`: `cx,cy,cz,r`; `triangle`: `<id>_A..C`; `conic`: `cx,cy,a,b,theta,<id>_focus`; `arc`: `cx,cy,r,start_angle,end_angle`; `sector`/`segment`/`annulus`: `sub_type,cx,cy,r,r_inner,start_angle,end_angle`).
3. **Chiếu 3D & Camera:** `\GeoExportTikZ[projection=..., view=..., axes=...]{<ids>}` + `<id>.u`, `<id>.v`, `<id>.w` (đủ để `\GeoDrawSolid` tính mặt thấy/cạnh khuất, `\GeoGrid` dựng trục $Oxyz$, và `\GeoDrawPlane` dựng hình bình hành + góc $(\alpha)$).
4. **Tính trực tiếp ở Frontend từ dữ liệu hiện có:** Các tính năng `show-asymptotes`, `show-axes`, `show-foci`, `show-directrix` của `\GeoDrawConic`, và `cylinder`/`cone`/`highlight-face` của `\GeoDrawSolid` đều tính được hoàn toàn bằng `l3fp` từ các thuộc tính `v2.4.0` mà không cần sửa lõi.

### 6.2. Bổ sung Tối thiểu Cần có ở Backend (`fastgeo v3.0`)
1. **Giao tuyến Mặt cầu – Mặt phẳng cho `\GeoDrawSphere[cut-by=...]`:** Bổ sung nhánh giải `plane-sphere-intersect` (hoặc cho phép frontend tính tâm hình chiếu $H$, bán kính $r_{\text{cut}} = \sqrt{R^2 - d^2}$ và cặp vector trực chuẩn mặt phẳng từ `a,b,c,d` hiện có của `plane` — tức có thể làm ngay ở frontend, nhưng có lệnh `\GeoSolve` ở backend sẽ tái sử dụng được cho cả tính toán!).
2. **Mặt phẳng `plane` hỗ trợ `through={A,B,C}` ở dạng danh sách tổng quát** (đã có trong `fastgeo-plane.code.tex`) và tùy chọn lưu `id_A, id_B, id_C` hoặc trả khoảng cách từ gốc để `\GeoDrawPlane` căn kích thước đẹp hơn.
3. **Hỗ trợ đọc `\GeoDistance` không cảnh báo cho `\GeoMarkLength[label=auto]`:** Đảm bảo có thể tính `sqrt((Bx-Ax)^2+(By-Ay)^2)` qua `\GeoValP` hoặc gọi `\GeoDistance` nội bộ sạch.
