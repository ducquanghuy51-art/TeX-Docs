# Kế hoạch Kỹ thuật Toàn diện: Cải thiện UX & Triệt tiêu Bẫy Sử dụng cho `\GeoActivateLayers`, `\GeoActivatePrintStyles`, `\GeoAutoClip` và `\GeoAutoLabel`

- **Mã kế hoạch:** `plan-012`
- **Ngày lập:** `2026-11-19`
- **Báo cáo đầu vào:** `reviews/rev-003_2026-11-19_danh-gia-layer-printstyles-autoclip-autolabel.md`
- **Phạm vi mã nguồn:** `src/fastgeo-core.code.tex`, `src/fastgeo-draw.code.tex`, `src/fastgeo-extra.code.tex`, `fastgeo-draw.sty`, `testfiles/`, `qa/`, `api/api-001_fastgeo-developer-reference.md`, `api/api-002_fastgeo-user-reference.md`
- **Nguyên tắc bất biến:** **Zero-Regression** (100% các bài kiểm thử `l3build` hiện tại trên `pdftex`/`xetex`/`luatex` và bộ `qa/` phải giữ nguyên kết quả `PASS`), **Public Backend Contract** (tuyệt đối không để `fastgeo-draw.sty` chạm vào biến/hàm nội bộ `\__fastgeo_*`, giữ `qa/lint_frontend.py` = 0 lỗi).

---

## 1. Bản đồ Vấn đề từ `rev-003` & Mục tiêu Định lượng

| Mã vấn đề | Đối tượng | Bất cập thực tế (Ground-Truth trong mã nguồn) | Mục tiêu giải quyết triệt để |
|---|---|---|---|
| **UX-L1** | `\GeoActivatePrintStyles` | `src/fastgeo-extra.code.tex:2420` bọc toàn bộ `\tikzset` trong `\__fastgeo_themes_if_on:F`, khiến lệnh **im lặng không làm gì** (silent no-op) ở mặc định `themes=true`. | Phát cảnh báo `l3msg` rõ ràng hướng dẫn dùng `\GeoTheme{exam}` hoặc `\GeoSetup{themes=false}`; giữ 100% hành vi cũ khi `themes=false`. |
| **UX-L2** | `\GeoActivateLayers` | `src/fastgeo-draw.code.tex:1189` tách rời hoàn toàn với `fastgeo-draw.sty`; 13 lệnh `\GeoDraw*` không dùng 4 layer `geo-fill..geo-nodes`. | Thêm khóa tùy chọn `layers=true\|false` (mặc định `false`) trên `geofigure` để tự bật layer cục bộ và tự động đặt tô miền vào `geo-fill`, nhãn vào `geo-nodes` mà không phá `pgfplots`/`tkz-euclide`. |
| **UX-C1** | `\GeoAutoClip` | `src/fastgeo-draw.code.tex:817–823` cắt cứng `\clip` đúng bằng biên hình học, nên nhãn đặt gần biên rất dễ bị **xén cụt nửa chữ**. | Thêm khóa `label-margin=<dim>` (mặc định `0pt` giữ tương thích ngược; khuyến nghị `5mm`–`6mm`) mở rộng hình chữ nhật `\clip` thêm đúng kích thước giấy sau `fit-width`, trong khi **giữ nguyên** biên hình học `\GeoClipVal` cho `\GeoDrawStraight` (Liang–Barsky) và khung `draw=true`. |
| **UX-C2** | `\GeoAutoClip` | Nhạy cảm thứ tự gọi (phải gọi trước lệnh vẽ) và cú pháp `[A,B]` không ngoặc nhọn gây lú lẫn. | Hỗ trợ khai báo clip trực tiếp ở cấp `geofigure` (qua `fit-width=`, `padding=`, ... hoặc cảnh báo nếu gọi `\GeoAutoClip` sau khi đã có nét vẽ); chuẩn hóa tài liệu về duy nhất cú pháp `\GeoAutoClip[<opts>]{<objs>}` (vẫn giữ tương thích ngược `[A,B]`). |
| **UX-A1** | `\GeoAutoLabel` | `src/fastgeo-draw.code.tex:492–507, 1063–1066` đổi `distance=3.5mm` sang đơn vị tọa độ bằng `dim / 28.45274` rồi cộng trực tiếp vào `(x, y)` $\to$ khi `scale=` hoặc `fit-width=` thay đổi, nhãn bị **dính sát điểm** hoặc **văng xa bất thường**. | Nâng cấp xuất nhãn dùng dịch chuyển theo **hệ tọa độ giấy (screen-space shift)** `+(theta:3.5mm)` khi `distance` có đơn vị TeX (`mm|pt|cm|...`), giữ nguyên khoảng cách hiển thị ổn định tuyệt đối ở mọi `scale` và `fit-width`. |
| **UX-A2** | `\GeoAutoLabel` | Không tùy biến được nội dung hiển thị riêng từng điểm (vd `A` hiển thị thành `$A_0$`). | Thêm khóa `labels={A=$A_0$, B=$B^*$}` (lưu vào `prop` cục bộ) trong `fastgeo/auto label`. |
| **UX-A3** | `\GeoAutoLabel` | Gọi riêng lẻ 1 điểm (`\GeoAutoLabel{A}`) có tâm cụm trùng chính nó $\to$ không đẩy ra ngoài hình; và người dùng phải tự gõ `avoid={L1,L2}`, `avoid-circles={K}` thủ công. | (1) Khi chỉ có 1 điểm và `\GeoIfClipActive` đang bật, lấy tâm hộp clip làm tâm đẩy; (2) Trong `geofigure`, tự động ghi nhận `line2d` & `circle` đã vẽ để `\GeoDrawLabel[auto=true]` tự truyền `avoid=` và `avoid-circles=` (tắt được bằng `auto-avoid=false`). |

---

## 2. Kiến trúc Thực thi theo 4 Giai đoạn (Phases)

```mermaid
flowchart LR
    P1["Phase 1: Legacy Hygiene<br/>PrintStyles warning +<br/>geofigure[layers=true]"] --> P2["Phase 2: AutoLabel v2<br/>Screen-space shift +<br/>labels={} + Auto-Avoid"]
    P2 --> P3["Phase 3: AutoClip v2<br/>label-margin (no cut labels)<br/>+ Liang-Barsky sync"]
    P3 --> P4["Phase 4: QA, l3build<br/>& Sync api-001 / api-002"]
```

---

### Phase 1: Xử lý Triệt để `\GeoActivatePrintStyles` & Tích hợp Tùy chọn `\GeoActivateLayers` (`UX-L1`, `UX-L2`)

#### 1.1. Bổ sung mã thông báo `deprecated` chuẩn trong `src/fastgeo-core.code.tex`
- **Tệp sửa:** `src/fastgeo-core.code.tex` (khối `\msg_new:nnn`, quanh dòng 814).
- **Thêm 1 mã `l3msg` mới (nâng `fastgeo` từ 15 lên 16 mã):**
  ```latex
  \msg_new:nnn { fastgeo } { deprecated }
    { #1~is~deprecated~(#2);~#3. }
  ```
- **Kiểm tra ràng buộc:** Cập nhật `qa/lint_messages.py` (nếu cần) để xác nhận mọi mã thông báo đều dùng `\__fastgeo_issue:nnn` và tuân theo `on-error=warning|error|silent`.

#### 1.2. Loại bỏ Silent No-op của `\GeoActivatePrintStyles` (`src/fastgeo-extra.code.tex:2416–2434`)
- **Tệp sửa:** `src/fastgeo-extra.code.tex`.
- **Chữ ký giữ nguyên:** `\NewDocumentCommand \GeoActivatePrintStyles { }`.
- **Mã giả thực thi mới:**
  ```latex
  \NewDocumentCommand \GeoActivatePrintStyles { }
    {
      \GeoActivateLayers
      \__fastgeo_themes_if_on:TF
        {
          \__fastgeo_issue:nnn { deprecated }
            { \iow_char:N \\GeoActivatePrintStyles }
            { themes=true~is~active;~use~\iow_char:N \\GeoTheme{exam}~or~\iow_char:N \\GeoSetup{themes=false} }
        }
        {
          % Giữ nguyên 100% khối \tikzset 6 style đen trắng cũ cho compat=2.1|2.2
        }
    }
  ```
- **Tác động tương thích:**
  - Tài liệu cũ dùng `compat=2.1|2.2` hoặc `themes=false`: chạy **giống hệt từng byte**, không có cảnh báo.
  - Tài liệu mới (`themes=true`) vô tình gọi `\GeoActivatePrintStyles`: nhận ngay 1 cảnh báo rõ ràng chỉ đường sang `\GeoTheme{exam}` thay vì im lặng đánh lừa người dùng.

#### 1.3. Tích hợp Tùy chọn `layers=true|false` vào `geofigure` (`fastgeo-draw.sty`)
- **Tệp sửa:** `fastgeo-draw.sty`.
- **Biến cục bộ mới:** `\bool_new:N \l__geodraw_layers_bool` (mặc định `false`).
- **Khóa mới trong `geodraw/figure` (dòng 113):**
  ```latex
  layers .bool_set:N = \l__geodraw_layers_bool
  ```
- **Hàm trợ giúp mới (`\__geodraw_on_layer:nn #1 #2`):**
  ```latex
  \cs_new_protected:Npn \__geodraw_on_layer:nn #1 #2
    {
      \bool_if:NTF \l__geodraw_layers_bool
        { \begin{pgfonlayer}{#1} #2 \end{pgfonlayer} }
        { #2 }
    }
  ```
- **Ánh xạ tự động khi `geofigure[layers=true]` được bật:**
  1. Đầu `geofigure` (trước `\tikzpicture`): nếu `\l__geodraw_layers_bool` là `true`, gọi `\GeoActivateLayers`.
  2. `\GeoDrawSector`: bọc lệnh vẽ tô miền trong `\__geodraw_on_layer:nn { geo-fill } { ... }`.
  3. `\GeoDrawPoint` & `\GeoDrawLabel`: bọc chấm điểm / node nhãn trong `\__geodraw_on_layer:nn { geo-nodes } { ... }`.
  4. Mọi lệnh vẽ nét (`\GeoDrawSegment`, `\GeoDrawStraight`, `\GeoDrawCircle`, `\GeoDrawArc`, `\GeoDrawPolygon`, `\GeoDrawTriangle`, `\GeoDrawConic`, `\GeoDrawVector`, `\GeoDrawRay`): vẽ ở lớp `main` (mặc định TikZ), tự động nằm **trên** `geo-fill` và **dưới** `geo-nodes`!
- **Tác động tương thích:** Mặc định `layers=false` $\to$ không đụng chạm `\pgfsetlayers` nếu người dùng không yêu cầu, an toàn tuyệt đối với `pgfplots` và mọi test cũ.

---

### Phase 2: Nâng cấp `\GeoAutoLabel` — Khoảng cách Độc lập `scale`, Nhãn Tùy biến & Auto-Avoid (`UX-A1`, `UX-A2`, `UX-A3`)

#### 2.1. Dịch chuyển Theo Hệ Tọa độ Giấy (`Screen-Space Shift`) trong `src/fastgeo-draw.code.tex`
- **Vấn đề gốc:** Tại dòng 1063–1066, mã cũ tính `posx = xi + dist * cosd(theta)` trong hệ tọa độ hình học. Nếu hình dùng `scale=0.4` hoặc `fit-width=6cm`, khoảng cách `3.5mm` bị thu nhỏ theo tỉ lệ thành `1.4mm` (nhãn dính đè lên chấm điểm!).
- **Thiết kế mới:**
  - Thêm biến cục bộ:
    - `\bool_new:N \l__fastgeo_lbl_screen_bool` (true nếu `distance` kết thúc bằng đơn vị TeX `mm|cm|pt|in|bp|ex|em`, false nếu là số trần).
    - `\tl_new:N \l__fastgeo_lbl_dist_dim_tl` (lưu nguyên chuỗi có đơn vị như `3.5mm` khi ở chế độ screen-space).
  - Thêm khóa mới trong `fastgeo/auto label` (dòng 595):
    - `distance-mode .tl_set:N = \l__fastgeo_lbl_dmode_tl` (`auto` mặc định | `screen` | `coord`).
  - Nâng cấp `\__fastgeo_parse_dist:nN` (dòng 492):
    - Nếu `distance-mode=auto` và `#1` khớp regex `(mm|cm|pt|in|bp|ex|em)\Z`: bật `\l__fastgeo_lbl_screen_bool = true`, lưu `#1` vào `\l__fastgeo_lbl_dist_dim_tl`.
    - Nếu là số trần (vd `distance=0.4`) hoặc `distance-mode=coord`: giữ nguyên đường dẫn tọa độ hình học cũ (`\l__fastgeo_lbl_screen_bool = false`).
  - Nâng cấp Phase 3 xuất TikZ trong `\__fastgeo_geoautolabel_block_part_b:` (dòng 1056–1090):
    ```latex
    \bool_if:NTF \l__fastgeo_lbl_screen_bool
      {
        % Leader line (neu bat) — giu dung khoang cach tren giay bat ke scale=
        \bool_if:NT \l__fastgeo_lbl_leader_bool
          {
            \use:e
              {
                \exp_not:N \draw [ \exp_not:V \l__fastgeo_lbl_ldrstyle_tl , shorten~<=1.2pt , shorten~>=2.0pt ]
                  ( \fp_eval:n { round(\l__fastgeo_lbl_xi_fp, 5) } , \fp_eval:n { round(\l__fastgeo_lbl_yi_fp, 5) } )
                  --
                  +( \fp_eval:n { round(\l__fastgeo_lbl_theta_fp, 2) } : \exp_not:V \l__fastgeo_lbl_dist_dim_tl ) ;
              }
          }
        % Node nhan — shift theo don vi giay (screen-space)
        \use:e
          {
            \exp_not:N \path
              ( \fp_eval:n { round(\l__fastgeo_lbl_xi_fp, 5) } , \fp_eval:n { round(\l__fastgeo_lbl_yi_fp, 5) } )
              +( \fp_eval:n { round(\l__fastgeo_lbl_theta_fp, 2) } : \exp_not:V \l__fastgeo_lbl_dist_dim_tl )
              node [ \exp_not:V \l__fastgeo_lbl_style_tl ]
              { \exp_not:V \l_tmpc_tl } ;
          }
      }
      {
        % Giữ nguyên đường dẫn coord-space cũ khi dùng số trần hoặc distance-mode=coord
      }
    ```
  - **Kiểm chứng toán học của `+(theta:3.5mm)` trong TikZ:** Trong PGF/TikZ, tọa độ cực tương đối `+(angle:dim)` với `dim` mang đơn vị chiều dài TeX (`mm`, `pt`) được tính bằng hệ tọa độ Canvas (không nhân với `x`/`y` unit vector của `scale=` hay `fit-width=`). Do đó nhãn luôn cách chấm điểm **đúng 3.5mm trên trang in** ở mọi tỉ lệ phóng to/thu nhỏ!

#### 2.2. Hỗ trợ Tùy biến Nhãn Từng Điểm (`labels={...}`) trong `fastgeo/auto label`
- **Biến cục bộ mới:** `\prop_new:N \l__fastgeo_lbl_custom_prop`.
- **Khóa mới trong `fastgeo/auto label`:**
  ```latex
  labels .code:n = { \prop_set_from_keyval:Nn \l__fastgeo_lbl_custom_prop {#1} }
  ```
- **Logic hiển thị (dòng 1080):**
  - Tra `\prop_get:NVNTF \l__fastgeo_lbl_custom_prop \l_tmpa_tl \l_tmpc_tl`:
    - Nếu tìm thấy: dùng trực tiếp `\l_tmpc_tl` (cho phép người dùng viết `labels={A=$A_0$, P=Tâm $P$}`).
    - Nếu không: gọi `\__fastgeo_format_node_label:nN { \l_tmpa_tl } \l_tmpb_tl` và bọc `\ensuremath{...}` như cũ.

#### 2.3. Xử lý Thông minh 1 Điểm Đơn lẻ & Auto-Avoid từ `geofigure`
1. **Điểm đơn lẻ trong `\__fastgeo_geoautolabel_block:` (dòng 1113):**
   - Nếu `\l_tmpa_int = 1` và `\l__fastgeo_clip_active_bool` là `true`:
     - Đặt tâm cụm tham chiếu `\l__fastgeo_lbl_gx_fp = (\l__fastgeo_clip_bxmin_fp + \l__fastgeo_clip_bxmax_fp) / 2`, `\l__fastgeo_lbl_gy_fp = (\l__fastgeo_clip_bymin_fp + \l__fastgeo_clip_bymax_fp) / 2`.
     - Nhờ đó, gọi `\GeoAutoLabel{A}` cho 1 điểm ở góc trên-trái hình sẽ tự đẩy nhãn ra hướng trên-trái thay vì góc cố định!
2. **Tự động ghi nhận đối tượng đã vẽ trong `geofigure` (`fastgeo-draw.sty`):**
   - Biến cục bộ trong `geofigure`:
     - `\clist_new:N \l__geodraw_drawn_lines_clist`
     - `\clist_new:N \l__geodraw_drawn_circs_clist`
     - `\bool_new:N \l__geodraw_auto_avoid_bool` (mặc định `true`).
   - Khóa mới trong `geodraw`: `auto-avoid .bool_set:N = \l__geodraw_auto_avoid_bool`.
   - Khi `\GeoDrawStraight{L}` vẽ thành công: `\clist_put_right:Nn \l__geodraw_drawn_lines_clist {#2}`.
   - Khi `\GeoDrawCircle{K}` vẽ thành công: `\clist_put_right:Nn \l__geodraw_drawn_circs_clist {##1}`.
   - Khi `\GeoDrawLabel[auto=true, ...]{A,B,C}` ủy quyền sang `\GeoAutoLabel` (`fastgeo-draw.sty:719–722`):
     - Nếu `\l__geodraw_auto_avoid_bool` là `true`, tự động ghép `avoid={\l__geodraw_drawn_lines_clist}` (nếu không rỗng) và `avoid-circles={\l__geodraw_drawn_circs_clist}` (nếu không rỗng) trước `\l__geodraw_rest_tl` (để tùy chọn `avoid=` tường minh của người dùng luôn ghi đè được).
   - **Kiểm tra Public Backend Contract:** Toàn bộ việc gom ID nằm hoàn toàn trong `fastgeo-draw.sty` và truyền qua khóa công khai `avoid=` / `avoid-circles=` của `\GeoAutoLabel` $\to$ **0 vi phạm `lint_frontend.py`**!

---

### Phase 3: Nâng cấp `\GeoAutoClip` — Chống Xén Nhãn Biên & Tích hợp `geofigure` (`UX-C1`, `UX-C2`)

#### 3.1. Tách Hộp Hình học vs Vùng An toàn Nhãn (`label-margin=<dim>`) trong `src/fastgeo-draw.code.tex`
- **Vấn đề gốc:** Khi người dùng viết `\GeoAutoClip[padding=0.3, fit-width=8cm]{A,B,C}`, `\clip` cắt cứng tại biên hộp nên nhãn `$A$`, `$B$` đặt lệch `3.5mm` ra ngoài đỉnh rất dễ bị cắt mất nửa ký tự.
- **Biến & khóa mới trong `fastgeo/auto clip` (dòng 570):**
  - `\fp_new:N \l__fastgeo_clip_lmargin_pt_fp` (mặc định `0` — giữ 100% tương thích ngược từng pixel với toàn bộ ảnh/test cũ).
  - Khóa mới:
    ```latex
    label-margin .code:n = { \fp_set:Nn \l__fastgeo_clip_lmargin_pt_fp { \dim_to_fp:n {#1} } },
    label_margin .code:n = { \fp_set:Nn \l__fastgeo_clip_lmargin_pt_fp { \dim_to_fp:n {#1} } },
    ```
- **Thuật toán tính hộp cắt kép (dòng 793–834):**
  1. Tính hộp hình học `[xmin, xmax] x [ymin, ymax]` (đã gồm `padding-x`, `padding-y`) và tính đơn vị thực `u_pt` (nếu có `fit-width`/`fit-height` thì `u_pt = \l_tmpe_fp`, ngược lại lấy mặc định `28.45274pt` = 1cm).
  2. Lưu hộp hình học vào `\l__fastgeo_clip_b{xmin,ymin,xmax,ymax}_fp` (phục vụ `\GeoClipVal`, `\GeoDrawStraight` Liang–Barsky, khung `draw=true`, và mũi tên `outlier-arrows`).
  3. Tính phần nới an toàn cho `\clip`:
     $$\Delta_{\text{lbl}} = \frac{\text{label-margin (pt)}}{u_{\text{pt}}}$$
  4. Xuất `\clip (xmin - \Delta_{\text{lbl}}, ymin - \Delta_{\text{lbl}}) rectangle (xmax + \Delta_{\text{lbl}}, ymax + \Delta_{\text{lbl}});`.
- **Kết quả trực quan:**
  - Đường thẳng `\GeoDrawStraight{L}` vẫn được cắt gọn gàng đúng biên hình học `[xmin, xmax] x [ymin, ymax]`.
  - Khung viền `draw=true` vẫn vẽ đúng biên hình học.
  - Nhãn điểm đặt sát biên (với `label-margin=6mm`) **không bao giờ bị xén cụt chữ**!

#### 3.2. Hỗ trợ Khóa Clip Ngầm Định & Cảnh báo Cú pháp
- Chuẩn hóa ví dụ và tài liệu `api-002` dùng thống nhất `\GeoAutoClip[<opts>]{<objects>}` (vẫn giữ `\__fastgeo_autoclip_opt:n` xử lý dạng cũ `\GeoAutoClip[A,B]` để không phá mã cũ).
- Khi gọi `\GeoAutoClip` mà không truyền bất kỳ đối tượng nào và hộp fallback `[-6,6]^2` được dùng, giữ hành vi êm ái không lỗi.

---

### Phase 4: Kiểm thử Tự động (`l3build` + `qa/`) & Đồng bộ Tài liệu (`api-001`, `api-002`, `plans/README.md`)

#### 4.1. Bộ Kiểm thử Mới (`testfiles/fastgeo-draw-003-ux-polish.lvt` & `.tlg`)
Kiểm thử toàn bộ 8 kịch bản trọng yếu trên cả 3 engine (`pdftex`, `xetex`, `luatex`):
1. **TC-01 (`\GeoActivatePrintStyles` khi `themes=true`):** Xác nhận phát đúng 1 cảnh báo `deprecated` nhắc dùng `\GeoTheme{exam}`.
2. **TC-02 (`\GeoActivatePrintStyles` khi `themes=false`):** Xác nhận không phát cảnh báo và định nghĩa đủ 6 style `geo primary..geo locus point`.
3. **TC-03 (`geofigure[layers=true]`):** Xác nhận `\GeoDrawSector` xuất trong `pgfonlayer{geo-fill}`, `\GeoDrawPoint`/`\GeoDrawLabel` xuất trong `pgfonlayer{geo-nodes}`, còn mặc định `layers=false` không xuất `pgfonlayer`.
4. **TC-04 (`\GeoAutoLabel` screen-space shift):** Xác nhận khi `distance=3.5mm`, TikZ path dùng `+(theta:3.5mm)` bất kể `scale=0.5`; khi `distance=0.4` (số trần) hoặc `distance-mode=coord`, vẫn xuất tọa độ cộng trực tiếp như cũ.
5. **TC-05 (`\GeoAutoLabel` `labels={...}`):** Xác nhận `labels={A=$A_0$, B=$B^*$}` ghi đè nội dung hiển thị đúng điểm, các điểm khác vẫn dùng `\__fastgeo_format_node_label:nN`.
6. **TC-06 (`\GeoAutoLabel` 1 điểm trong hộp clip):** Xác nhận điểm đơn lẻ đẩy ra khỏi tâm hộp clip thay vì đứng yên góc mặc định.
7. **TC-07 (`\GeoDrawLabel[auto=true]` Auto-Avoid):** Xác nhận sau khi vẽ `\GeoDrawStraight{L}` và `\GeoDrawCircle{K}` trong `geofigure`, `\GeoDrawLabel[auto=true]{A,B}` tự động né `L` và `K` mà không cần gõ `avoid=`.
8. **TC-08 (`\GeoAutoClip[label-margin=6mm]`):** Xác nhận `\GeoClipVal{xmin..ymax}` giữ đúng biên hình học trong khi lệnh `\clip` được nới thêm đúng `label-margin / u_pt`.

#### 4.2. Cổng Kiểm định Bắt buộc (Verification Gate)
Chạy tuần tự và yêu cầu **100% PASS**:
1. `texlua tools/assemble.lua` và `texlua tools/assemble.lua --check`
2. `python qa/lint_frontend.py` (0 biến/hàm nội bộ `\__fastgeo_*` trong `fastgeo-draw.sty`)
3. `python qa/lint_messages.py` (100% mã `l3msg` khớp)
4. `python qa/lint_conditionals.py` & `python qa/lint_variables.py` (0 lỗi)
5. `python qa/test_draw.py`, `python qa/test_theme.py`, `python qa/test_legacy_defaults.py`, `python qa/test_theme_packages.py`
6. `l3build check` (100% PASS trên `pdftex`, `xetex`, `luatex`)

#### 4.3. Cập nhật Tài liệu Đồng bộ
- `api/api-001_fastgeo-developer-reference.md`: cập nhật số mã `l3msg` (`16 + 9 = 25`), khóa mới trong `fastgeo/auto clip`, `fastgeo/auto label`, `geodraw`, `geodraw/figure`, và kiến trúc `layers=true` / `auto-avoid`.
- `api/api-002_fastgeo-user-reference.md`: cập nhật Nhóm 9.1, Nhóm 9.2, Phụ lục A và Phụ lục B cho `label-margin=`, `distance-mode=`, `labels={...}`, `auto-avoid=`, `layers=true`, và ghi chú deprecation cho `\GeoActivatePrintStyles`.
- `examples/demo_ux_autoclip_autolabel.tex`: ví dụ minh họa trực quan so sánh trước/sau (`fit-width` + `label-margin` + `auto=true` với Auto-Avoid + `layers=true`).
- `plans/README.md`: bổ sung dòng mục lục cho `plan-012`.

---

## 3. Ma trận Rủi ro & Biện pháp Phòng ngừa

| Rủi ro tiềm ẩn | Mức độ | Biện pháp phòng ngừa |
|---|---|---|
| `+(theta:3.5mm)` trong `\GeoAutoLabel` làm thay đổi nhẹ output `.tlg` của test cũ đang gọi `\GeoAutoLabel` | Trung bình | Kiểm tra ngay `l3build check` ở Phase 2; nếu có test snapshot `.tlg` so khớp chuỗi `\path` của `\GeoAutoLabel`, xác minh rõ sự khác biệt là đúng kỳ vọng của `distance-mode=auto` và cập nhật `.tlg` (hoặc giữ `distance-mode=coord` khi `compat=2.1\|2.2`). |
| `geofigure[layers=true]` xung đột với `pgfplots` nếu người dùng nạp cả hai | Thấp | Mặc định `layers=false` (opt-in); chỉ kích hoạt `\GeoActivateLayers` khi người dùng chủ động truyền `layers=true`. |
| `auto-avoid=true` trong `geofigure` thu thập quá nhiều đường/tròn làm chậm biên dịch ở hình 50+ đối tượng | Thấp | Chỉ thu thập `line2d` và `circle` (không phải đoạn thẳng rời), và cho phép tắt tức thì bằng `auto-avoid=false`. |
| Quên đăng ký mã `deprecated` trong bảng kiểm tra `qa/lint_messages.py` | Thấp | Kiểm tra trực tiếp `qa/lint_messages.py` trước khi hoàn tất Phase 1. |
