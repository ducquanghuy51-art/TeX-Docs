# KẾ HOẠCH THỰC THI KỸ THUẬT TOÀN DIỆN (`plan-011`)
## Tái cấu trúc Hệ thống Vẽ hình, Chuẩn hóa Cú pháp TikZ & Nâng cấp Theme Engine 3 Tầng (`fastgeo` v2.5.0 $\to$ v3.0.0 & `fastgeo-draw` v1.0.0)

- **Mã kế hoạch:** `plan-011`
- **Ngày lập:** `2026-11-19`
- **Tài liệu gốc đối chiếu:** `reviews/rev-001_2026-11-19_danh-gia-nhom-ve-hinh-va-he-thong-theme.md`
- **Phạm vi mã nguồn:** `src/fastgeo-core.code.tex`, `src/fastgeo-point.code.tex`, `src/fastgeo-draw.code.tex`, `src/fastgeo-export.code.tex`, `src/fastgeo-extra.code.tex`, `fastgeo-draw.sty`
- **Phạm vi kiểm thử & tài liệu:** `testfiles/`, `qa/`, `api/api-001_fastgeo-developer-reference.md`, `api/api-002_fastgeo-user-reference.md`, `docs/fastgeo-draw-reference.md`, `docs/api-conventions.md`, `CHANGELOG.md`, `UPGRADING.md`, `examples/`
- **Ràng buộc ranh giới (`qa/lint_frontend.py:19`):** `fastgeo-draw.sty` **tuyệt đối không** truy cập bất kỳ biến/hàm nội bộ nào khớp biểu thức `__fastgeo|g_fastgeo_obj_`. Mọi tương tác giữa Frontend và Backend bắt buộc đi qua **Hợp đồng Công khai (Public Backend Contract)**.
- **Cam kết Zero-Regression (v2.5.x):** $100\%$ tương thích ngược với toàn bộ `2,772` kiểm tra `qa/qa.py` và `13/13` bộ kiểm thử `l3build check` trên cả 3 engine (`pdfLaTeX`, `XeLaTeX`, `LuaLaTeX`).

---

## Phần 1: Tầm nhìn Kiến trúc, Phạm vi & Chiến lược Phát hành (`v2.5` $\to$ `v3.0`)

### 1.1. Bản đồ Ánh xạ 10/10 Mã vấn đề từ `rev-001`

| Mã lỗi `rev-001` | Mức độ | Tóm tắt vấn đề gốc | Phase / Task xử lý | Mốc phát hành |
|---|---|---|---|---|
| **ARCH-02** | **P0** | Duck-typing (`r`, `start_angle`, `ux`) ở `fastgeo-draw.sty:378, 408, 431` làm lọt `triangle`/`sector` vào `\GeoDrawCircle` | **Phase 1 — Task 1.1** (`\GeoTypeOf` / `\GeoIfType`) | `v2.5.0` |
| **UX-04** | **P2** | Trùng 2 khối `\keys_define:nn { fastgeo / auto clip }` (dòng `480` & `552`); trộn `-` và `_` | **Phase 1 — Task 1.2** (Gộp khối & chuẩn hóa `kebab-case`) | `v2.5.0` |
| **THM-02** | **P1** | `\GeoSetup{themes=false}` / `compat=2.2` tắt theme ở Nhóm `9.1` nhưng không tắt ở Nhóm `9.2` | **Phase 1 — Task 1.3** (`\GeoIfThemesOn` & đồng bộ `compat`) | `v2.5.0` |
| **UX-02** | **P0** | Hai chuẩn truyền TikZ đối lập (`style={...}` ở `9.1` vs `<TikZ opts>` ở `9.2`) | **Phase 2 — Task 2.1** (`\keys_set_known:nnN` thống nhất) | `v2.5.0` |
| **UX-01** | **P0** | Bẫy đặt tên `\GeoDrawLine` (2 điểm) vs `\GeoDrawSegment` vs `\GeoDrawStraight` (`line2d`); 2 lệnh nhãn | **Phase 2 — Task 2.2** (Smart Dispatch + cầu nối nhãn) | `v2.5.0` |
| **UX-03** | **P0** | 3 tên khóa kéo dài (`overshoot`/`extend`/`length`); `size=` lệch đơn vị (`coord` vs `pt`) | **Phase 2 — Task 2.3** (Chuẩn hóa khóa & parser `size=`) | `v2.5.0` |
| **ARCH-01** | **P0** | Tách đôi lệnh sinh TikZ giữa `fastgeo.sty` (`9.1`) và `fastgeo-draw.sty` (`9.2`) | **Phase 2 — Task 2.4** (Tầng cầu nối v2.5 $\to$ di trú v3.0) | `v2.5.0` $\to$ `v3.0.0` |
| **THM-01** | **P1** | 20 phần tử theme phẳng, sửa `primary` không đổi `segment`/`circle`; khóa `legend` bị bỏ hoang | **Phase 3 — Task 3.1** (Theme Engine 3 tầng + khóa `role=`) | `v2.5.0` |
| **THM-03** | **P1** | Chỉ có 1 theme `default`, thiếu preset cho đề thi / sách / slide | **Phase 3 — Task 3.2** (4 preset `default`, `exam`, `textbook`, `slide`) | `v2.5.0` |
| **COV-01** | **P1** | Thiếu lệnh vẽ cho `Triangle`, `Conic`, `Sector`, `Vector`, `Ray`, cắt khung đường thẳng và 3D | **Phase 4 — Task 4.1–4.4** (Lệnh vẽ 2D, `\GeoDraw`, Clip, 3D) | `v2.5.0` / `v2.6.0` |

### 1.2. Sơ đồ Kiến trúc Mục tiêu (Target Architecture)

```mermaid
flowchart TB
    subgraph BACKEND["fastgeo.sty — Pure expl3 Computation Backend"]
        CORE["Core Storage & Types<br/>src/fastgeo-core.code.tex"]
        SETUP["Setup & Compatibility<br/>src/fastgeo-point.code.tex"]
        PROJ["3D Projection Engine<br/>src/fastgeo-export.code.tex"]
        CONTRACT["Public Backend Contract (checked by qa/lint_frontend.py)<br/>\GeoTypeOf · \GeoIfType · \GeoIfDefined · \GeoVal / \GeoNum<br/>\GeoIfThemesOn · \GeoIfClipActive · \GeoClipVal · \GeoRequireVersion"]
        CORE --> CONTRACT
        SETUP --> CONTRACT
        PROJ --> CONTRACT
    end

    subgraph FRONTEND["fastgeo-draw.sty (v1.0) — Unified Neutral TikZ Frontend"]
        THEME["3-Tier Theme Engine<br/>Tier 1: Roles (primary/secondary/auxiliary/locus)<br/>Tier 2: Elements (segment/line/circle/arc/polygon/point/fill)<br/>Tier 3: Annotations + Local TikZ Overrides<br/>Presets: default · exam · textbook · slide"]
        PARSE["Unified Option Parser (\keys_set_known:nnN)<br/>Direct TikZ opts + style= compat + Smart size= + role="]
        DRAW2D["2D Drawing Commands<br/>\GeoDraw (polymorphic) · \GeoDrawPoint · \GeoDrawSegment<br/>\GeoDrawLine (= \GeoDrawStraight) · \GeoDrawCircle · \GeoDrawArc<br/>\GeoDrawPolygon · \GeoDrawTriangle · \GeoDrawConic · \GeoDrawSector<br/>\GeoDrawVector · \GeoDrawRay · \GeoDrawLabel"]
        ANNOT["Marks, AutoLabel & AutoClip<br/>(v2.5: shared interface · v3.0: migrated from fastgeo-draw.code.tex)"]
        DRAW3D["3D Projection Bridge<br/>geofigure[projection=..., view=...] + hidden style"]
        THEME --> PARSE
        PARSE --> DRAW2D
        PARSE --> ANNOT
        PARSE --> DRAW3D
    end

    CONTRACT ==>|"100% Public API ONLY"| FRONTEND
```

### 1.3. Chiến lược Chuyển tiếp 2 Nhịp (`v2.5` vs `v3.0`)

| Tiêu chí | Nhịp 1 — `fastgeo v2.5.0` + `fastgeo-draw v1.0.0` (Tương thích ngược 100%) | Nhịp 2 — `fastgeo v3.0.0` (Tách sạch kiến trúc) |
|---|---|---|
| **Hợp đồng Backend** | Bổ sung `\GeoTypeOf`, `\GeoIfType`, `\GeoIfThemesOn`, `\GeoIfClipActive`, `\GeoClipVal` vào `fastgeo-core.code.tex`. | Cố định hợp đồng backend v3.0; bỏ các phụ thuộc ngược từ `fastgeo.sty` sang TikZ. |
| **Bộ lệnh Nhóm 9.1** | Giữ lại trong `fastgeo.sty`, nâng cấp nhận trực tiếp `<TikZ opts>` (giữ `style=` làm alias) và đồng bộ 100% với Theme Engine. | Di trú hoàn toàn `\GeoMark*`, `\GeoAutoLabel`, `\GeoAutoClip`, `\GeoLocusPlot` sang `fastgeo-draw.sty`; `fastgeo.sty` chỉ giữ wrapper báo lỗi hướng dẫn nạp `fastgeo-draw`. |
| **Bộ ba `Line`/`Segment`/`Straight`** | `\GeoDrawLine{L}` nhận `line2d`; `\GeoDrawLine{A,B}` vẫn chạy nhưng phát 1 cảnh báo deprecation hướng dẫn dùng `\GeoDrawSegment[extend=0.6]{A,B}`. | Xóa nhánh 2 điểm khỏi `\GeoDrawLine`; giữ `\GeoDrawStraight` làm alias vĩnh viễn. |
| **Khóa `snake_case` & `overshoot=`** | Giữ làm alias ẩn không lỗi; tài liệu chỉ ghi `kebab-case` và `extend=`. | Loại bỏ các khóa `snake_case` đã deprecated. |

---

## Phần 2: Phase 1 (P0) — Khóa chặt An toàn Kiểu, Dọn Nợ Kỹ thuật & Đồng bộ Cờ Theme

### Task 1.1 (`ARCH-02`) — Khai tử Duck-Typing qua Hợp đồng Backend Công khai

- **Tệp chỉnh sửa:** `src/fastgeo-core.code.tex` (sau dòng `637`), `fastgeo-draw.sty` (dòng `267–286`, `378`, `408`, `431`).
- **Hàm & Lệnh mới tại `src/fastgeo-core.code.tex`:**
  ```latex
  % Expandable: trả về chuỗi kiểu chính xác (point, line2d, line3d, circle, sphere,
  % plane, triangle, ellipse, hyperbola, parabola, arc, sector, scalar) hoặc rỗng.
  \NewExpandableDocumentCommand \GeoTypeOf { m }
    { \__fastgeo_get_type:e {#1} }

  % Protected conditional: kiểm tra #1 có kiểu thuộc danh sách clist #2 không.
  \NewDocumentCommand \GeoIfType { m m +m +m }
    {
      \__fastgeo_obj_seen:nTF {#1}
        {
          \clist_if_in:neTF {#2} { \__fastgeo_get_type:e {#1} }
            {#3} {#4}
        }
        {#4}
    }
  ```
- **Thay thế tại `fastgeo-draw.sty`:**
  - Nâng cấp `\GeoRequireVersion{2.5.0}` ở đầu `fastgeo-draw.sty` (hoặc kiểm tra `\cs_if_exist:NTF \GeoIfType` để fallback an toàn nếu chạy trên `2.4.0`).
  - Thay hàm `\__geodraw_require_kind:nnnn` (`fastgeo-draw.sty:267–275`, vốn kiểm tra tồn tại thuộc tính `ux`, `r`, `start_angle` bằng `\GeoVal`) sang kiểm tra kiểu tường minh:
    ```latex
    % #1 = tên lệnh, #2 = ID, #3 = clist kiểu hợp lệ (vd: circle), #4 = mô tả lỗi
    \cs_new_protected:Npn \__geodraw_require_type:nnnn #1 #2 #3 #4
      {
        \GeoIfType {#2} {#3}
          { }
          {
            \msg_warning:nnnnn { fastgeo-draw } { wrong-kind } {#1} {#2}
              { #4~(actual:~\GeoTypeOf{#2}) }
            \bool_set_false:N \l__geodraw_ok_bool
          }
      }
    ```
  - Cập nhật 3 điểm gọi:
    - `\GeoDrawStraight` (dòng `378`): `\__geodraw_require_type:nnnn { GeoDrawStraight } {#2} { line2d } { a~plane~line }` (chặn luôn `line3d` ở 1 bước nếu không ở chế độ 3D).
    - `\GeoDrawCircle` (dòng `408`): `\__geodraw_require_type:nnnn { GeoDrawCircle } {##1} { circle } { a~circle }` $\to$ **chặn tuyệt đối `triangle` và `sector`** (vốn có thuộc tính `r` và `dim=2`).
    - `\GeoDrawArc` (dòng `431`): `\__geodraw_require_type:nnnn { GeoDrawArc } {##1} { arc } { an~arc }`.
    - Bổ sung kiểm tra `point` cho `\GeoDrawPoint`, `\GeoDrawSegment`, `\GeoDrawPolygon`, `\GeoDrawLabel` (tránh truyền `circle` vào `\GeoDrawPoint`).

### Task 1.2 (`UX-04`) — Gộp Khối `fastgeo / auto clip` & Chuẩn hóa `kebab-case`

- **Tệp chỉnh sửa:** `src/fastgeo-draw.code.tex` (dòng `480–560`, `283–294`, `500–515`, `1129–1145`).
- **Phát hiện thực tế từ mã nguồn:**
  - Khối 1 (`dòng 480–494`) khai báo 7 khóa: `focus`, `padding`, `padding-x`/`padding_x`, `padding-y`/`padding_y`, `draw`, `style`.
  - Khối 2 (`dòng 552–559`) khai báo **5 khóa bổ sung** không có ở Khối 1: `fit-width`, `fit-height`, `outlier-factor`, `outlier-arrows`, `outlier-style`.
- **Hành động cụ thể:**
  1. Di chuyển khai báo các biến `\l__fastgeo_clip_fitw_fp`, `\l__fastgeo_clip_fith_fp`, `\l__fastgeo_clip_outf_fp`, `\l__fastgeo_clip_outarrow_bool`, `\l__fastgeo_clip_outstyle_tl` lên ngay trước dòng `480`.
  2. Gộp toàn bộ 12 khóa vào **duy nhất 01 khối** `\keys_define:nn { fastgeo / auto clip }` tại dòng `480`, xóa bỏ hoàn toàn khối thứ 2 ở dòng `552–559`.
  3. Đánh dấu rõ trong chú thích mã nguồn: mọi khóa `snake_case` (`padding_x`, `padding_y`, `label_style`, `node_style`, `leader_style`, `avoid_lines`, `avoid_circles`, `label_obj`, `label_type`, `label_val`) là **legacy aliases** trỏ vào cùng biến với bản `kebab-case`, không xuất hiện trong tài liệu người dùng mới.

### Task 1.3 (`THM-02`) — Đồng bộ Hóa `\g__fastgeo_themes_bool` & `compat`

- **Tệp chỉnh sửa:** `src/fastgeo-point.code.tex` (dòng `38–85`), `fastgeo-draw.sty` (dòng `122–129`).
- **Vấn đề gốc:**
  - `src/fastgeo-point.code.tex:80`: `\GeoSetup{compat=2.1|2.2}` ép `\g__fastgeo_themes_bool = false`.
  - `fastgeo-draw.sty:128`: `\__geodraw_style:n` luôn đọc `\l__geodraw_cur_tl` mà **không hề kiểm tra** `\g__fastgeo_themes_bool`.
- **Thiết kế sửa lỗi:**
  1. Xuất lệnh hợp đồng công khai tại `src/fastgeo-point.code.tex`:
     ```latex
     \NewExpandableDocumentCommand \GeoIfThemesOn { +m +m }
       { \bool_if:NTF \g__fastgeo_themes_bool {#1} {#2} }
     ```
  2. Trong `fastgeo-draw.sty:128`, cập nhật `\__geodraw_style:n`:
     ```latex
     \cs_new:Npn \__geodraw_style:n #1
       {
         \GeoIfThemesOn
           { \exp_args:NV \__geodraw_resolve:nn \l__geodraw_cur_tl {#1} }
           { \__geodraw_resolve:nn { default } {#1} }
       }
     ```
     Khi người dùng đặt `\GeoSetup{themes=false}`, **cả Nhóm 9.1 lẫn Nhóm 9.2 đều đồng nhất quay về `default`**.
  3. Tách nhẹ tương tác `compat`: Trong `src/fastgeo-point.code.tex:80`, giữ nguyên hành vi `compat=2.1|2.2` đặt `themes=false` (để không gãy test tương thích `qa/test_legacy_defaults.py`), nhưng bổ sung 1 thông báo info/warning khi người dùng gọi `\GeoTheme{...}` lúc `themes=false` (*"`\GeoTheme` has no effect while `themes=false` (set by `\GeoSetup`); call `\GeoSetup{themes=true}` to re-enable."*).

---

## Phần 3: Phase 2 (P0) — Thống nhất Cú pháp Tùy chọn & Quy hoạch lại Bộ Lệnh Vẽ

### Task 2.1 (`UX-02`) — Một Chuẩn Truyền `<TikZ opts>` Duy nhất Cho Cả 9.1 & 9.2

- **Tệp chỉnh sửa:** `src/fastgeo-draw.code.tex` (toàn bộ 6 lệnh vẽ/đánh dấu: `\GeoMarkRightAngle`, `\GeoMarkEqualSegments`, `\GeoMarkAngle`, `\GeoDrawLine`, `\GeoAutoClip`, `\GeoAutoLabel`) và `src/fastgeo-extra.code.tex` (`\GeoLocusPlot`).
- **Cơ chế kỹ thuật thống nhất:**
  - Khai báo biến cục bộ `\tl_new:N \l__fastgeo_mk_rest_tl`.
  - Thay mọi lệnh `\keys_set:nn { fastgeo / ... } {#1}` bằng:
    ```latex
    \tl_clear:N \l__fastgeo_mk_rest_tl
    \keys_set_known:nnN { fastgeo / mark right angle } {#1} \l__fastgeo_mk_rest_tl
    ```
  - Hợp nhất style theo thứ tự ưu tiên **từ tổng quát $\to$ cụ thể** (TikZ đọc từ trái sang phải, cái sau thắng cái trước):
    ```latex
    % [ <theme style> , <style= legacy if given> , <direct TikZ opts in rest_tl> ]
    \__fastgeo_mk_merge_style:NNn \l__fastgeo_mk_style_tl \l__fastgeo_mk_rest_tl { right~angle~mark }
    ```
    Trong đó:
    - Nếu người dùng truyền `[red, thick, size=0.3]`: `size=0.3` đi vào `\l__fastgeo_mk_size_fp`, còn `red, thick` đi vào `\l__fastgeo_mk_rest_tl` và ghép vào sau theme style.
    - Nếu người dùng cũ truyền `[style={red, thick}, size=0.3]`: `style=` vẫn gán vào `\l__fastgeo_mk_user_style_tl` và ghép vào sau theme style (tương thích ngược $100\%$).
    - **Cảnh báo tránh nhầm:** Nhờ cơ chế này, `\GeoMarkAngle[blue, dashed, radius=0.5]{A,B,C}` và `\GeoMarkAngle[style={blue, dashed}, radius=0.5]{A,B,C}` đều hoạt động y hệt nhau.
  - Ngược lại, trong `fastgeo-draw.sty` (`\keys_define:nn { geodraw }`), thêm khóa tương thích:
    ```latex
    style .code:n = { \tl_put_right:Nn \l__geodraw_user_style_tl { , #1 } }
    ```
    để người dùng quen tay gõ `\GeoDrawSegment[style={red}]{A,B}` cũng không bị lỗi TikZ!

### Task 2.2 (`UX-01`) — Giải quyết Dứt điểm Bộ ba `\GeoDrawLine` / `\GeoDrawSegment` / `\GeoDrawStraight` & Cặp Nhãn

1. **Thuật toán Smart Dispatch cho `\GeoDrawLine`:**
   - **Vị trí:** `src/fastgeo-draw.code.tex:372` (và đồng bộ tại `fastgeo-draw.sty`).
   - **Pseudocode chi tiết:**
     ```latex
     \NewDocumentCommand \GeoDrawLine { O{} m }
       {
         \clist_set:Nn \l_tmpa_clist {#2}
         \int_compare:nNnTF { \clist_count:N \l_tmpa_clist } = { 1 }
           {
             % Nhánh chuẩn mới: nhận 1 object line2d -> ủy quyền cho vẽ đường thẳng vô hạn
             \GeoIfType {#2} { line2d }
               { \__fastgeo_draw_straight_impl:nn {#1} {#2} }
               { \__fastgeo_issue:nnn { wrong-type } {#2} { expected~a~2D~line~(line2d) } }
           }
           {
             \int_compare:nNnTF { \clist_count:N \l_tmpa_clist } = { 2 }
               {
                 % Nhánh tương thích ngược (v2.5): 2 điểm {A,B} -> phát 1 cảnh báo deprecation mềm
                 \__fastgeo_issue:nnn { degenerate }
                   { GeoDrawLine~with~2~points~is~deprecated;~use~GeoDrawSegment[extend=...]~for~segments~or~GeoDrawLine{<line>}~for~line~objects } { }
                 \__fastgeo_draw_prolonged_segment:nn {#1} {#2}
               }
               {
                 \__fastgeo_issue:nnn { degenerate }
                   { GeoDrawLine~expects~1~line~object~(or~2~points~in~legacy~mode) } { }
               }
           }
       }
     ```
   - `\GeoDrawStraight` trong `fastgeo-draw.sty:369` trở thành **alias vĩnh viễn** gọi chung bộ máy vẽ `line2d` với `\GeoDrawLine{<L>}`.
   - **Lưu ý quan trọng về theme element:** Nhánh 2 điểm cũ của `\GeoDrawLine` đọc theme `segment` (nếu `line` rỗng) hoặc giữ `line` ở chế độ compat để không đổi màu ảnh golden test hiện có (`qa/golden.py`).

2. **Cầu nối giữa `\GeoDrawLabel` và `\GeoAutoLabel`:**
   - Mở rộng `\GeoAutoLabel` (`src/fastgeo-draw.code.tex:1034`) nhận được **cả hai dạng đối số bắt buộc**:
     - Nếu `#2` chứa dấu `=` (vd `\GeoAutoLabel{points={A,B}, avoid={L1}}`): chạy parser `fastgeo / auto label` như cũ.
     - Nếu `#2` **không** chứa dấu `=` (vd `\GeoAutoLabel[avoid={L1}]{A,B,C}`): tự động gán `\clist_set:Nn \l__fastgeo_lbl_pts_clist {#2}` và parse `#1` qua `fastgeo / auto label` (nhận cả `<TikZ opts>` trực tiếp).
   - Mở rộng `\GeoDrawLabel` (`fastgeo-draw.sty:472`) thêm khóa `auto .bool_set:N = \l__geodraw_auto_bool` (khi `auto=true` và `\GeoAutoLabel` tồn tại, chuyển tiếp sang `\GeoAutoLabel`), giúp người dùng chỉ cần nhớ **1 lệnh duy nhất `\GeoDrawLabel`** cho cả đặt nhãn cố định lẫn tự động né nét!

### Task 2.3 (`UX-03`) — Chuẩn hóa Tên Khóa & Hệ Đơn vị Thông minh

1. **Thống nhất khóa kéo dài:**
   - `\GeoDrawSegment` (`fastgeo-draw.sty:71`): giữ `extend` làm chuẩn chính; bổ sung `overshoot .fp_set:N = \l__geodraw_extend_fp` làm alias.
   - `\GeoDrawLine` (`src/fastgeo-draw.code.tex:368`): bổ sung `extend .fp_set:N = \l__fastgeo_mk_overshoot_fp` (alias chuẩn cho `overshoot`) và `length .fp_set:N = \l__fastgeo_mk_length_fp` (cho nhánh `line2d`, mặc định `8` — ghi rõ trong tài liệu: `length=<d>` là **bán kính kéo dài về mỗi phía** từ điểm gốc `(x0, y0)`, tổng chiều dài là `2d`, hoặc tự cắt theo `\GeoAutoClip` ở Task 4.3).
2. **Parser `size=` thông minh (Unit-Aware Size Parser):**
   - Trong `fastgeo-draw.sty`, viết hàm phụ `\__geodraw_parse_pt_size:nN #1 #2`:
     - Kiểm tra xem `#1` có chứa đơn vị TeX (`pt`, `mm`, `cm`, `em`, `ex`, `in`) bằng `\regex_match:nnTF { [a-zA-Z]+ \Z } {#1}`.
     - Nếu **có đơn vị** (vd `1.4pt`, `0.8mm`): giữ nguyên.
     - Nếu **chỉ là số thuần** (vd `2` ở `\GeoDrawPoint[size=2]{A}`): tự động nối `pt` thành `2pt` thay vì văng lỗi TikZ `Dimension too large` hoặc chấm khổng lồ 2cm!
   - Ngược lại, trong `\GeoMarkRightAngle` và `\GeoMarkEqualSegments` (`src/fastgeo-draw.code.tex`), kiểm tra tương tự: nếu người dùng truyền đơn vị TeX (vd `size=5pt`), tự động quy đổi sang đơn vị tọa độ (giả sử `1cm = 28.45274pt` mặc định của TikZ) thông qua `\dim_to_fp:n {#1} / 28.45274` để không bị lỗi `Unknown fp word pt`.

### Task 2.4 (`ARCH-01`) — Lộ trình Hội tụ Tầng Frontend (`v2.5` $\to$ `v3.0`)

- **Tại v2.5:**
  - Giữ các lệnh `9.1` trong `src/fastgeo-draw.code.tex` để không phá vỡ bất kỳ tài liệu nào chỉ gọi `\usepackage{fastgeo}` mà chưa nạp `\usepackage{fastgeo-draw}`.
  - Mọi lệnh `9.1` chuẩn hóa cùng 1 giao diện tùy chọn (`\keys_set_known:nnN`, `<TikZ opts>` trực tiếp, `kebab-case`, đọc `\GeoThemeStyle` khi `themes=true`).
- **Tại v3.0:**
  - Chuyển toàn bộ nội dung vẽ TikZ từ `src/fastgeo-draw.code.tex` (trừ `\GeoPrintLegend` / `\GeoLegendBox` là bảng LaTeX thuần) sang `fastgeo-draw.sty`, dùng 100% Public Backend Contract (`\GeoVal`, `\GeoNum`, `\GeoTypeOf`, `\GeoIfDefined`).
  - Trong `fastgeo.sty` v3.0, giữ stub cảnh báo hướng dẫn thêm `\usepackage{fastgeo-draw}` nếu người dùng gọi lệnh vẽ mà quên nạp driver.

---

## Phần 4: Phase 3 (P1) — Tái cấu trúc Theme Engine 3 Tầng & Bộ Preset Thực chiến

### Task 3.1 (`THM-01`) — Kiến trúc Theme 3 Tầng Có Kế thừa Ngữ nghĩa

- **Tệp chỉnh sửa:** `fastgeo-draw.sty` (dòng `91–239`, `312–491`), `src/fastgeo-draw.code.tex` (dòng `1146` — nối dây `legend`).
- **Phân tầng 20 phần tử hiện có (giữ nguyên tên khóa để tương thích 100%):**
  - **Tầng 1 — Role Styles (Vai trò ngữ nghĩa):** `primary`, `secondary`, `auxiliary`, `locus`, `aux point`, `locus point`.
  - **Tầng 2 — Geometry Elements (Loại hình học):**
    - Nhóm nét: `segment`, `line`, `polygon`, `circle`, `arc` $\to$ **mặc định kế thừa từ `primary`** (hoặc từ role được chỉ định qua khóa `role=`!).
    - Nhóm điểm: `point` (độc lập hoặc kế thừa theo `role=aux point|locus point`).
    - Nhóm tô miền: `fill`.
  - **Tầng 3 — Annotations & Local Overrides:** `point label`, `angle mark`, `right angle mark`, `equal tick`, `leader`, `locus plot`, `legend`, và `<TikZ opts>` truyền trực tiếp.

- **Thuật toán Phân giải 3 Tầng (không phá vỡ `default` theme cũ):**
  - Trong `fastgeo-draw.sty`, thêm khóa `role` vào `geodraw`:
    ```latex
    role      .tl_set:N = \l__geodraw_role_tl ,
    primary   .code:n   = { \tl_set:Nn \l__geodraw_role_tl { primary } } ,
    secondary .code:n   = { \tl_set:Nn \l__geodraw_role_tl { secondary } } ,
    auxiliary .code:n   = { \tl_set:Nn \l__geodraw_role_tl { auxiliary } } ,
    locus     .code:n   = { \tl_set:Nn \l__geodraw_role_tl { locus } } ,
    ```
    Cho phép người dùng viết cực gọn: `\GeoDrawCircle[secondary]{K}`, `\GeoDrawLine[auxiliary]{L}`, `\GeoDrawPoint[aux point]{H}`!
  - Hàm phân giải mới `\__geodraw_resolve_draw:n #1` (với `#1` là phần tử hình học như `segment`, `circle`, ...):
    1. Nếu người dùng truyền tường minh `role=<R>` (vd `secondary`) $\to$ xuất `<style của R> , <style của #1> , <rest_tl>`.
    2. Nếu không truyền `role=` và theme hiện tại **không phải `default`** (hoặc theme hiện tại có định nghĩa lại `primary` mà không ghi đè `#1`) $\to$ tự động xuất `<style của primary> , <style của #1> , <rest_tl>`!
    3. Riêng với theme `default` (khi chưa gọi `\GeoTheme`): giữ chính xác chuỗi xuất hiện tại để **0% sai khác pixel** trên bộ test golden `qa/test_legacy_defaults.py` và `qa/test_theme.py`!
- **Xử lý dứt điểm khóa mồ côi `legend`:**
  - Trong `src/fastgeo-draw.code.tex:1146` (`\GeoPrintLegend`), đọc `\__fastgeo_style:nn { legend } { }` làm tiền tố định dạng font/kích thước bao quanh bảng (ví dụ `legend = { \small }` hoặc `legend = { \footnotesize }`), khép kín 20/20 phần tử theme có tác dụng thật!

### Task 3.2 (`THM-03`) — Thiết kế 4 Theme Dựng sẵn Chuẩn Xuất bản

Tích hợp sẵn 4 theme ngay trong `fastgeo-draw.sty` (sau dòng `227`) bằng `\GeoDefineTheme`:

| Phần tử Theme | `default` *(Tương thích cũ)* | `exam` *(Đề thi in đen trắng)* | `textbook` *(Sách giáo khoa màu)* | `slide` *(Trình chiếu Beamer)* |
|---|---|---|---|---|
| `primary` | `line width=1.0pt, solid, draw=black` | `line width=0.85pt, solid, draw=black` | `line width=0.9pt, solid, draw=blue!70!black` | `line width=1.4pt, solid, draw=blue!80!black` |
| `secondary` | `line width=0.7pt, densely dashed, draw=black!80` | `line width=0.65pt, densely dashed, draw=black!85` | `line width=0.75pt, densely dashed, draw=red!70!black` | `line width=1.1pt, dashed, draw=orange!85!black` |
| `auxiliary` | `line width=0.5pt, densely dotted, draw=black!65` | `line width=0.45pt, densely dotted, draw=black!60` | `line width=0.55pt, densely dotted, draw=black!55` | `line width=0.8pt, densely dotted, draw=black!50` |
| `locus` | `line width=0.9pt, dashdotted, draw=black!85` | `line width=0.9pt, dashdotted, draw=black` | `line width=1.0pt, solid, draw=teal!80!black` | `line width=1.4pt, solid, draw=purple!80!black` |
| `point` | `circle, fill=black, draw=white, line width=0.5pt, inner sep=1.4pt` | `circle, fill=black, draw=white, line width=0.4pt, inner sep=1.2pt` | `circle, fill=red!75!black, draw=white, line width=0.5pt, inner sep=1.4pt` | `circle, fill=red!85!black, draw=white, line width=0.7pt, inner sep=2.0pt` |
| `point label` | *(rỗng)* | `font=\small` | `font=\small, text=black` | `font=\normalsize\bfseries` |
| `fill` | *(rỗng)* | `fill=black!10` | `fill=blue!12, fill opacity=0.6` | `fill=blue!18, fill opacity=0.5` |
| `angle mark` | *(rỗng)* | `line width=0.55pt, draw=black` | `line width=0.6pt, draw=orange!80!black` | `line width=1.0pt, draw=orange!85!black` |
| `right angle mark` | *(rỗng)* | `line width=0.55pt, draw=black` | `line width=0.6pt, draw=blue!60!black` | `line width=1.0pt, draw=blue!70!black` |
| `equal tick` | *(rỗng)* | `line width=0.55pt, draw=black` | `line width=0.65pt, draw=red!65!black` | `line width=1.0pt, draw=red!75!black` |
| `leader` | `gray!60, thin` | `black!55, very thin` | `gray!65, thin` | `gray!75, semithick` |
| `locus plot` | `blue, thick` | `black, thick, dashdotted` | `teal!80!black, thick` | `purple!80!black, very thick` |
| `legend` | *(rỗng)* | `\footnotesize` | `\small` | `\normalsize` |

- **Tương tác với `\GeoActivateLayers` / `\GeoActivatePrintStyles`:**
  - Giữ hoạt động nguyên vẹn khi không nạp `fastgeo-draw.sty`.
  - Khi nạp `fastgeo-draw.sty`: ghi rõ trong tài liệu là `\GeoTheme{exam}` thay thế hoàn toàn nhu cầu gọi `\GeoActivatePrintStyles` (vẫn giữ cơ chế redirect `geo primary` $\to$ `\__geodraw_style:n { primary }` tại `fastgeo-draw.sty:231–238`).

---

## Phần 5: Phase 4 (P1) — Mở rộng Độ phủ Đối tượng 2D/3D & Lệnh Đa hình `\GeoDraw`

### Task 4.1 (`COV-01`) — Bổ sung 5 Lệnh Vẽ 2D Chuyên biệt Còn thiếu trong `fastgeo-draw.sty`

1. **`\GeoDrawTriangle[opts]{T1, T2, ...}`:**
   - Kiểm tra kiểu bằng `\__geodraw_require_type:nnnn { GeoDrawTriangle } {##1} { triangle } { a~triangle }`.
   - Đọc trực tiếp 3 đỉnh con `<T>_A`, `<T>_B`, `<T>_C` (vốn luôn được `GeoTriangle` dựng ở mức `core`/`lean`, `src/fastgeo-triangle.code.tex:2`).
   - Xuất `\draw [ <polygon style> , <rest_tl> ] ( \GeoNum{##1_A.x}, \GeoNum{##1_A.y} ) -- ( \GeoNum{##1_B.x}, \GeoNum{##1_B.y} ) -- ( \GeoNum{##1_C.x}, \GeoNum{##1_C.y} ) -- cycle ;`.

2. **`\GeoDrawConic[samples=80, domain=..., opts]{E1, ...}`:**
   - Kiểm tra kiểu thuộc `{ ellipse, hyperbola, parabola }` qua `\GeoTypeOf{##1}` và đọc các thuộc tính chuẩn từ `src/fastgeo-core.code.tex:366–376` (`cx, cy, a, b, theta`).
   - **Ellipse:** vẽ trực tiếp bằng phép xoay TikZ tại `(cx, cy)` với `rotate=\GeoNum{##1.theta}` và `ellipse [x radius=\GeoNum{##1.a}, y radius=\GeoNum{##1.b}]` (siêu nhanh, $O(1)$ điểm mẫu, mượt tuyệt đối!).
   - **Parabola ($y^2 = 2px$, với `a` lưu `p`):** plot tham số `(t^2/(2*p), t)` xoay góc `theta` tịnh tiến `(cx, cy)` với miền `domain=-4:4` (hoặc tự tính theo bounding box `\GeoClipVal` nếu `\GeoAutoClip` đang bật).
   - **Hyperbola:** plot 2 nhánh `(±a*cosh(t), b*sinh(t))` xoay góc `theta` tịnh tiến `(cx, cy)`, mặc định `domain=-1.8:1.8` (có thể ghi đè qua khóa `domain=`).

3. **`\GeoDrawSector[opts]{Sec1, ...}`:**
   - Kiểm tra kiểu `sector`, đọc `cx, cy, r, r_inner, start_angle, end_angle, sub_type` (`src/fastgeo-core.code.tex:395–405`):
     - `sub_type = 1` (`sector` — hình quạt): `\draw [ <fill> , <arc> , <rest> ] (cx,cy) -- (start pt) arc (start:end:r) -- cycle;`.
     - `sub_type = 2` (`segment` — hình viên phân): `\draw [ <fill> , <arc> , <rest> ] (start pt) arc (start:end:r) -- cycle;`.
     - `sub_type = 3` (`annulus` — vành khăn): `\draw [ even odd rule , <fill> , <circle> , <rest> ] (cx,cy) circle (r) (cx,cy) circle (r_inner);` (hoặc cung vành khăn nếu `span < 360`).

4. **`\GeoDrawVector[opts]{V}` và `\GeoDrawVector[opts]{A, B}`:**
   - Nếu `clist_count = 1`: vẽ từ `(0,0)` tới `(V.x, V.y)` với `->` mặc định.
   - Nếu `clist_count = 2`: vẽ từ `(A.x, A.y)` tới `(B.x, B.y)` với `->` mặc định (dùng theme `segment` + `->`).

5. **`\GeoDrawRay[length=8, opts]{A, B}`:**
   - Nhận đúng 2 điểm `A` (gốc tia) và `B` (điểm hướng); tính đơn vị vector $\vec{u} = \frac{B-A}{\|B-A\|}$ và vẽ từ `A` tới `A + length * u` (hoặc cắt theo `\GeoAutoClip` nếu đang bật).

### Task 4.2 — Lệnh Vẽ Đa hình Một chạm `\GeoDraw[opts]{<id1>, <id2>, ...}`

- **Vị trí:** `fastgeo-draw.sty`.
- **Thiết kế:**
  ```latex
  \NewDocumentCommand \GeoDraw { O{} m }
    {
      \clist_map_inline:nn {#2}
        {
          \GeoIfDefined {##1}
            {
              \str_case:enF { \GeoTypeOf {##1} }
                {
                  { point }     { \GeoDrawPoint     [#1] {##1} }
                  { line2d }    { \GeoDrawLine      [#1] {##1} }
                  { circle }    { \GeoDrawCircle    [#1] {##1} }
                  { arc }       { \GeoDrawArc       [#1] {##1} }
                  { triangle }  { \GeoDrawTriangle  [#1] {##1} }
                  { ellipse }   { \GeoDrawConic     [#1] {##1} }
                  { hyperbola } { \GeoDrawConic     [#1] {##1} }
                  { parabola }  { \GeoDrawConic     [#1] {##1} }
                  { sector }    { \GeoDrawSector    [#1] {##1} }
                }
                {
                  \msg_warning:nnnnn { fastgeo-draw } { wrong-kind } { GeoDraw } {##1}
                    { a~drawable~object~(actual:~\GeoTypeOf{##1}) }
                }
            }
            { \msg_warning:nnnn { fastgeo-draw } { undefined } { GeoDraw } {##1} }
        }
    }
  ```
- Người dùng có thể viết `\GeoDraw[primary]{T, K, L, A, B}` trong một dòng duy nhất, tự động bỏ qua an toàn các đối tượng `nan`/chưa định nghĩa.

### Task 4.3 — Liên kết `\GeoDrawLine` / `\GeoDrawStraight` với `\GeoAutoClip`

- **Tại `src/fastgeo-draw.code.tex` (sau dòng `733` trong `\__fastgeo_autoclip_execute:nn`):**
  - Lưu 4 tọa độ khung cắt hiện hành vào 4 thanh ghi cục bộ (tự động reset khi thoát nhóm `tikzpicture` / `geofigure`):
    `\l__fastgeo_clip_active_bool = true`, `\l__fastgeo_clip_xmin_fp = \l_tmpa_fp`, `\l__fastgeo_clip_ymin_fp = \l_tmpb_fp`, `\l__fastgeo_clip_xmax_fp = \l_tmpc_fp`, `\l__fastgeo_clip_ymax_fp = \l_tmpd_fp`.
  - Xuất hợp đồng công khai tại `src/fastgeo-draw.code.tex`:
    - `\GeoIfClipActive{+m}{+m}`
    - `\GeoClipVal{xmin|ymin|xmax|ymax}` (expandable)
- **Tại `fastgeo-draw.sty` (`\GeoDrawLine` / `\GeoDrawStraight`):**
  - Khi người dùng **không truyền tường minh `length=`** và `\GeoIfClipActive` là đúng:
    - Chạy thuật toán **Liang–Barsky** (chỉ ~15 dòng `fp` trong `expl3`, độ phức tạp $O(1)$) cắt đường thẳng $P(t) = (x_0, y_0) + t(u_x, u_y)$ với hình chữ nhật `[xmin, xmax] × [ymin, ymax]` (cộng lề nhỏ `0.05` để tránh hở biên).
    - Nếu đường thẳng đi qua khung cắt $\to$ vẽ chính xác đoạn $[P(t_{\min}), P(t_{\max})]$; nếu nằm hoàn toàn ngoài khung $\to$ bỏ qua sạch sẽ không vẽ nét thừa!
    - Nếu `\GeoAutoClip` chưa gọi (hoặc người dùng chỉ định `length=<d>`) $\to$ fallback về vẽ `±length` như cũ.

### Task 4.4 — Chiến lược Cầu nối Vẽ 3D trong `geofigure`

- **Mở rộng họ khóa `geodraw / figure` (`fastgeo-draw.sty:77`):**
  ```latex
  \keys_define:nn { geodraw / figure }
    {
      theme      .tl_set:N = \l__geodraw_theme_tl ,
      projection .tl_set:N = \l__geodraw_proj_tl ,
      view       .tl_set:N = \l__geodraw_view_tl ,
      axes       .tl_set:N = \l__geodraw_axes_tl
    }
  ```
- **Cơ chế chiếu tọa độ tự động:**
  - Khi `projection=` khác rỗng trong `\begin{geofigure}[projection=cabinet, ...]`: bật cờ cục bộ `\l__geodraw_threed_bool = true`.
  - Viết 1 hàm lấy tọa độ 2D thống nhất `\__geodraw_coord_xy:nNN #1 #2 #3`:
    - Nếu `\l__geodraw_threed_bool` là `false`: đọc `#1.x`, `#1.y` (và chặn `dim=3` như cũ).
    - Nếu `\l__geodraw_threed_bool` là `true`: tự động kiểm tra nếu `#1.u` chưa tồn tại thì gọi `\GeoExportTikZ[projection=..., view=..., axes=...]{#1}`, sau đó đọc `#1.u`, `#1.v`!
  - Bổ sung khóa `hidden` (alias của `auxiliary` hoặc `dashed`) vào `geodraw`, giúp người dùng viết cực tự nhiên cho hình học không gian:
    ```latex
    \begin{geofigure}[theme=exam, projection=cabinet]
      \GeoDrawSegment[hidden]{S,A}
      \GeoDrawSegment{S,B}
      \GeoDrawPolygon{A,B,C,D}
      \GeoDrawPoint{S,A,B,C,D}
      \GeoDrawLabel{S,A,B,C,D}
    \end{geofigure}
    ```
  - Hỗ trợ thêm `\GeoDrawSphere[opts]{Sph}` (vẽ vòng tròn bao ngoài bán kính `r` + elip xích đạo nét khuất/nét thấy theo góc nhìn `view`).

---

## Phần 6: Phase 5 — Ma trận Kiểm thử Toàn diện & Đồng bộ Tài liệu

### 6.1. Ma trận Kiểm thử Tự động Mới (`testfiles/` & `qa/`)

Tạo bộ kiểm thử mới `testfiles/fastgeo-draw-002-refactor.lvt` (chạy qua `l3build check` trên cả 3 engine `pdftex`, `xetex`, `luatex`) và mở rộng `qa/test_draw.py`, `qa/test_theme.py`, `qa/lint_frontend.py`:

| Mã Test | Liên kết Mã lỗi | Kịch bản kiểm thử cụ thể | Kết quả kỳ vọng (Assertion) |
|---|---|---|---|
| **DT-01** | `ARCH-02` | `\GeoTypeOf{P}`, `\GeoTypeOf{T}`, `\GeoTypeOf{K}`, `\GeoTypeOf{E}` và `\GeoIfType{T}{circle}{Y}{N}` | Trả về đúng chuỗi kiểu; `GeoIfType` trả `N` cho `T` vs `circle`. |
| **DT-02** | `ARCH-02` | `\GeoDrawCircle{T}` (`triangle`), `\GeoDrawCircle{Sec}` (`sector`), `\GeoDrawPoint{K}` (`circle`) | Phát cảnh báo `wrong-kind` kèm kiểu thực tế, 0 lỗi TeX. |
| **DT-03** | `UX-04` | `\GeoAutoClip[fit-width=8cm, outlier-factor=3, padding-x=0.5, padding_y=0.5]{A,B,C}` | Cả khóa cũ lẫn khóa gộp đều chạy sạch, 0 cảnh báo khóa lạ. |
| **DT-04** | `THM-02` | `\GeoTheme{exam}` + `\GeoSetup{themes=false}` $\to$ kiểm tra output của cả `\GeoMarkAngle` (9.1) và `\GeoDrawSegment` (9.2) | Cả hai nhóm đều đồng bộ quay về `default`; gọi `\GeoTheme` khi `themes=false` phát cảnh báo rõ ràng. |
| **DT-05** | `UX-02` | `\GeoMarkRightAngle[red, thick, size=0.3]{A,B,C}` vs `[style={red, thick}, size=0.3]` | Sinh ra cùng 1 mã TikZ, 0 lỗi khóa lạ. |
| **DT-06** | `UX-02` | `\GeoMarkAngle[blue, radius=0.5]{A,B,C}`, `\GeoMarkEqualSegments[red, ticks=2]{A,B}`, `\GeoDrawSegment[style={red}]{A,B}` | Cả `<TikZ opts>` trực tiếp lẫn `style={...}` đều hoạt động đồng nhất. |
| **DT-07** | `UX-01` | `\GeoDrawLine{L}` (`line2d`) so với `\GeoDrawStraight{L}` | Cho tọa độ đoạn vẽ giống hệt nhau, 0 cảnh báo. |
| **DT-08** | `UX-01` | `\GeoDrawLine[overshoot=0.5]{A,B}` (2 điểm legacy) | Vẽ đúng đoạn kéo dài + phát đúng 1 cảnh báo deprecation hướng dẫn dùng `\GeoDrawSegment`. |
| **DT-09** | `UX-01` | `\GeoAutoLabel[avoid={L}]{A,B}` (không có `points=`) và `\GeoDrawLabel[auto=true]{A,B}` | Cả hai đặt nhãn tự động chính xác, không lỗi parse. |
| **DT-10** | `UX-03` | `\GeoDrawPoint[size=2]{A}` (không đơn vị) và `\GeoMarkRightAngle[size=6pt]{A,B,C}` (có đơn vị `pt`) | Tự chuẩn hóa đơn vị (`2pt` và `6/28.45274`), 0 lỗi TeX. |
| **DT-11** | `THM-01` | `\GeoDefineTheme{custom}{primary={draw=teal, line width=1.2pt}}` $\to$ gọi `\GeoDrawSegment{A,B}`, `\GeoDrawCircle{K}` | Tự động kế thừa `draw=teal, line width=1.2pt` từ `primary`; thêm `[secondary]` chuyển sang `secondary`. |
| **DT-12** | `THM-01` | Khóa `legend` trong theme tùy biến $\to$ `\GeoPrintLegend{A,B}` | Áp dụng đúng style `legend` vào bảng chú giải. |
| **DT-13** | `THM-03` | Biên dịch hình mẫu với cả 4 preset `default`, `exam`, `textbook`, `slide` | 0 cảnh báo, 0 lỗi trên cả 3 engine; `qa/test_legacy_defaults.py` giữ 100% pass. |
| **DT-14** | `COV-01` | `\GeoDrawTriangle{T}`, `\GeoDrawConic{E, H, Par}`, `\GeoDrawSector{Sec1, Sec2, Sec3}` | Vẽ đúng tọa độ, hỗ trợ `fill=...`, 0 lỗi NaN. |
| **DT-15** | `COV-01` | `\GeoDrawVector{V}`, `\GeoDrawVector{A,B}`, `\GeoDrawRay{A,B}`, `\GeoDraw{T, K, L, A}` | Lệnh đa hình `\GeoDraw` định tuyến chính xác 100% đối tượng. |
| **DT-16** | `COV-01` | `\GeoAutoClip{A,B,C}` + `\GeoDrawLine{L}` (không truyền `length=`) | Đoạn vẽ đường thẳng khớp chính xác giao điểm Liang–Barsky với khung clip. |
| **DT-17** | `COV-01` | `geofigure[projection=cabinet]` + `\GeoDrawSegment[hidden]{S,A}`, `\GeoDrawPolygon{A,B,C,D}`, `\GeoDrawPoint{S}` | Chiếu và vẽ 3D thành công, không bị chặn bởi `not-plane`. |
| **DT-18** | `ARCH-01` | Chạy `python qa/lint_frontend.py`, `qa/lint_messages.py`, `qa/lint_variables.py`, `qa/lint_conditionals.py` | **0 vi phạm** ranh giới backend/frontend và 0 biến/hàm lỗi. |

### 6.2. Checklist Đồng bộ Tài liệu & Ví dụ

- [ ] `api/api-001_fastgeo-developer-reference.md`: Bổ sung hợp đồng backend mới (`\GeoTypeOf`, `\GeoIfType`, `\GeoIfThemesOn`, `\GeoIfClipActive`, `\GeoClipVal`), cập nhật kiến trúc Theme 3 tầng và số dòng/lệnh của `fastgeo-draw.sty`.
- [ ] `api/api-002_fastgeo-user-reference.md`: Cập nhật Nhóm 9.1 & 9.2 (cú pháp thống nhất `<TikZ opts>`, `\GeoDrawLine`, `\GeoDraw`, `\GeoDrawTriangle`, `\GeoDrawConic`, `\GeoDrawSector`, `\GeoDrawVector`, `\GeoDrawRay`, 4 preset theme, `geofigure[projection=...]`), cập nhật Master Cheat Sheet & Phụ lục A/B.
- [ ] `docs/fastgeo-draw-reference.md` & `docs/api-conventions.md`: Đồng bộ tên họ khóa (`kebab-case`) và quy ước đơn vị `size=`.
- [ ] `examples/demo_four_themes.tex`: Tài liệu trình diễn cùng 1 bài toán Olympiad vẽ bằng cả 4 preset (`default`, `exam`, `textbook`, `slide`).
- [ ] `CHANGELOG.md` & `UPGRADING.md`: Ghi rõ các tính năng mới ở `v2.5.0` và bảng chuyển đổi deprecation chuẩn bị cho `v3.0.0`.

---

## Phần 7: Lộ trình Thực thi Theo Sprint & Tiêu chí Nghiệm thu (Definition of Done)

### 7.1. Lộ trình 5 Sprint (Mỗi Sprint Commit & QA Độc lập)

| Sprint | Phạm vi thực hiện | Lệnh xác minh bắt buộc ngay sau Sprint |
|---|---|---|
| **Sprint 1** | **Phase 1 (Tasks 1.1–1.3):** `\GeoTypeOf`, `\GeoIfType`, `\GeoIfThemesOn`, xóa duck-typing, gộp `auto clip`, đồng bộ `themes=false`. | `texlua tools/assemble.lua` $\to$ `python qa/lint_frontend.py` $\to$ `python qa/lint_variables.py` $\to$ `l3build check` |
| **Sprint 2** | **Phase 2 (Tasks 2.1–2.3):** Thống nhất `<TikZ opts>` cho 9.1, Smart Dispatch `\GeoDrawLine`, cầu nối `\GeoDrawLabel`/`\GeoAutoLabel`, chuẩn hóa `extend=`/`size=`. | `texlua tools/assemble.lua` $\to$ `python qa/qa.py run` $\to$ `python qa/test_draw.py` |
| **Sprint 3** | **Phase 3 (Tasks 3.1–3.2):** Theme Engine 3 tầng, khóa `role=`, nối dây `legend`, 4 preset (`default`, `exam`, `textbook`, `slide`). | `python qa/test_theme.py` $\to$ `python qa/test_legacy_defaults.py` $\to$ `python qa/test_theme_packages.py` |
| **Sprint 4** | **Phase 4 (Tasks 4.1–4.4):** 5 lệnh vẽ 2D mới, `\GeoDraw` đa hình, cắt đường thẳng Liang–Barsky theo `\GeoAutoClip`, cầu nối 3D `geofigure[projection=...]`. | `texlua tools/assemble.lua` $\to$ `l3build check` (3 engines) $\to$ `python qa/lint_frontend.py` |
| **Sprint 5** | **Phase 5:** Thêm `DT-01` $\to$ `DT-18`, đồng bộ 100% tài liệu (`api-001`, `api-002`, `docs/`, `CHANGELOG.md`, `UPGRADING.md`), tạo `examples/demo_four_themes.tex`. | Toàn bộ `l3build check` + `python qa/qa.py run` trên `pdflatex`, `xelatex`, `lualatex` |

### 7.2. Bảng Checkpoints & Tiêu chí Nghiệm thu (Definition of Done)

| Mã CP | Tiêu chí định lượng (Pass / Fail) |
|---|---|
| **CP-01** | `python qa/lint_frontend.py` báo **0 vi phạm** trên `fastgeo-draw.sty` (không chứa `__fastgeo` hay `g_fastgeo_obj_`). |
| **CP-02** | **0 phép kiểm tra duck-typing** (`r`, `ux`, `start_angle`) còn sót lại trong `fastgeo-draw.sty`; `DT-01`, `DT-02` PASS $100\%$. |
| **CP-03** | `src/fastgeo-draw.code.tex` chỉ còn **duy nhất 1** khai báo `\keys_define:nn { fastgeo / auto clip }` đầy đủ 12 khóa. |
| **CP-04** | Mọi lệnh Nhóm 9.1 và 9.2 đều nhận trực tiếp `<TikZ opts>` và vẫn tương thích $100\%$ với `style={...}` (`DT-05`, `DT-06` PASS). |
| **CP-05** | `\GeoDrawLine{L}` vẽ đúng `line2d`; `\GeoDrawLine{A,B}` vẫn chạy kèm cảnh báo deprecation (`DT-07`, `DT-08` PASS). |
| **CP-06** | Theme Engine 3 tầng hoạt động đúng kế thừa `primary` $\to$ phần tử hình học; đủ 4 preset `default`, `exam`, `textbook`, `slide`; 20/20 phần tử theme (gồm cả `legend`) đều có hiệu lực thật (`DT-11` $\to$ `DT-13` PASS). |
| **CP-07** | Đầy đủ lệnh vẽ cho `Triangle`, `Conic`, `Sector`, `Vector`, `Ray`, `\GeoDraw` đa hình, cắt khung Liang–Barsky và cầu nối 3D (`DT-14` $\to$ `DT-17` PASS). |
| **CP-08** | Toàn bộ 4 static linters (`lint_messages.py`, `lint_conditionals.py`, `lint_variables.py`, `function_lengths.py`) đạt **0 lỗi**. |
| **CP-09** | `l3build check` và `python qa/qa.py run` đạt **100% PASS** (`2,772+` kiểm tra cũ + `18` kịch bản mới `DT-01..DT-18`) trên cả **3 engine (`pdfLaTeX`, `XeLaTeX`, `LuaLaTeX`)**. |
| **CP-10** | Tài liệu `api-001`, `api-002`, `docs/fastgeo-draw-reference.md`, `CHANGELOG.md`, `UPGRADING.md` khớp $100\%$ với mã nguồn thực tế sau triển khai. |
