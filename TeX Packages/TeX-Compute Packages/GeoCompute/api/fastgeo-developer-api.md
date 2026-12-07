# `fastgeo` (`GeoCompute`) — Tài liệu API Nhà phát triển (`Developer API` · `expl3`)

> **Gói:** `fastgeo` (`GeoCompute`) · **Phiên bản:** `2.4.0` (`fastgeo.sty`) & `0.2.0` (`fastgeo-draw.sty`) · **Cập nhật:** `2026-12-02`  
> **Kiến trúc:** `src/` (`17` mô-đun `.code.tex`) + `drivers/` (`fastgeo-draw.sty` & `7` `geodraw-*`) · **Tài liệu người dùng:** [fastgeo-user-api.md](./fastgeo-user-api.md)

## Mục lục

1. [Bản đồ Mã nguồn & DAG Nạp phẳng (`src/` + `drivers/`)](#dev-1-architecture)
2. [Kiến trúc Lưu trữ, Giao dịch & Vòng đời Đối tượng (`store`)](#dev-2-store-lifecycle)
3. [Giao diện Lập trình `expl3` & Hệ thống Khóa Nội bộ](#dev-3-expl3-api)
4. [Hợp đồng Truy xuất L5 & Giao tiếp Driver (`Backend ↔ Drivers`)](#dev-4-contracts)
5. [Hệ thống Chẩn đoán (`l3msg`), Tương thích & Mở rộng](#dev-5-diagnostics)
6. [Bảng Xác nhận Độ phủ & Quy trình Kiểm chứng (`QA`)](#dev-6-coverage)

---

<a id="dev-1-architecture"></a>
<a id="section-1-architecture"></a>
## 1. Bản đồ Mã nguồn & DAG Nạp phẳng (`src/` + `drivers/`)

> **Mã tài liệu gốc:** `API-001` · **Công cụ lắp ráp:** `texlua tools/assemble.lua` (từ `src/PARTS` & `src/VERSION` $\to$ `fastgeo.sty`, kiểm tra đồng bộ bằng `--check`).

### 1.1. Sơ đồ phụ thuộc Hệ sinh thái

```mermaid
flowchart TB
    subgraph BUILD["Build Pipeline (tools/assemble.lua)"]
        PARTS["src/PARTS (17 modules) + src/VERSION (2.4.0)"]
        PARTS -->|"texlua tools/assemble.lua"| STY["fastgeo.sty (23,721 lines)"]
    end

    subgraph CORE["fastgeo.sty — Pure expl3 Backend (132 public cmds, 2 envs, 34 key families)"]
        M1["fastgeo-core.code.tex<br/>Layer-1 fp + Layer-2 lazy prop<br/>Chunked Registry + 16 l3msg"]
        M2["fastgeo-format.code.tex<br/>CF rational + quad surd + coprime eq"]
        M3["fastgeo-linalg.code.tex<br/>Dot, Cross, Det, Cramer 2x2/3x3"]
        M4["fastgeo-point / triangle / line / plane / circle / conic"]
        M5["fastgeo-solve / solve-coords / solve-main / predicates / transform"]
        M6["fastgeo-export / draw / extra<br/>GeoExportCoords, GeoOptimize, GeoLocusPlot, GeoAssert*"]
        M1 --> M2
        M1 --> M3
        M2 --> M4
        M3 --> M4
        M4 --> M5
        M5 --> M6
    end

    subgraph DRIVER["fastgeo-draw.sty (v0.2.0, 1,022 lines) — Neutral TikZ Driver"]
        FD["16 public cmds + geofigure (2D/3D, layers) + 3 key families + 9 l3msg<br/>3-Tier Theme Engine (4 presets) + Liang-Barsky Clip + Auto-Avoid + Zero-NaN"]
    end

    STY --> CORE
    CORE -->|"Public Backend Contract ONLY<br/>(checked by qa/lint_frontend.py)"| DRIVER
```

### 1.2. Bảng phân rã chi tiết 17 file `src/*.code.tex` (đúng thứ tự `src/PARTS`)

| # | Tệp nguồn (`src/`) | Số dòng | Số lệnh công khai | Số hàm `expl3` | Họ khóa `l3keys` | Vai trò kiến trúc |
|---:|---|---:|---:|---:|---|---|
| 1 | `fastgeo-core.code.tex` | 1,367 | 10 | 77 | *(không)* | Layer-1 `fp` registers, Chunked Registry (64/chunk), Layer-2 lazy `prop`, `l3msg` (16 mã, gồm `deprecated`), `\GeoVal*`, `\GeoIfDefined`, `\GeoTypeOf`, `\GeoIfType`, `\GeoRequireVersion`, `\GeoVersion*`, guards, context stack. |
| 2 | `fastgeo-format.code.tex` | 886 | 0 | 30 | *(không)* | Thuật toán liên phân số `frac`, nhận dạng căn thức bậc hai `surd-search` (`(a+b\sqrt{n})/d`, `\sqrt{m}\pm\sqrt{k}`), bộ chuẩn hóa phương trình hệ số nguyên tối giản. |
| 3 | `fastgeo-linalg.code.tex` | 282 | 0 | 13 | *(không)* | Đại số tuyến tính 2D/3D thuần `l3fp`: dot, norm, dist, cross 3D, det 2x2/3x3, Cramer 2x2/3x3 (scale-invariant & Hadamard guard), hình chiếu. |
| 4 | `fastgeo-point.code.tex` | 2,474 | 10 | 74 | `fastgeo/setup`, `fastgeo/point` | `\GeoSetup`, `\GeoSetupPush`/`Pop`, `\GeoIfThemesOn`, `\GeoSetSeed`, `\GeoClearWorkspace`, `\GeoScopeBegin`/`End`, `GeoScope`, `\GeoPoint` (77 nhánh `type=`), `\GeoVector`, 10+ bộ lấy mẫu ngẫu nhiên. |
| 5 | `fastgeo-triangle.code.tex` | 2,163 | 2 | 47 | `fastgeo/triangle`, `fastgeo/triangle/centers` | `\GeoTriangle` (24 nhánh `type=`, 27 khóa tâm, 3 mức `lean`/`core`/`all`), `\GeoRealize`, toàn bộ tâm/đường/đường tròn đặc biệt & tam giác phái sinh. |
| 6 | `fastgeo-line.code.tex` | 1,865 | 1 | 47 | `fastgeo/line` | `\GeoLine` (33 nhánh `type=`, 18 chế độ dựng: through, parallel, perp, bisector, secant, chord-of-contact, common-tangent, butterfly-chord...). |
| 7 | `fastgeo-plane.code.tex` | 709 | 1 | 13 | `fastgeo/plane` | `\GeoPlane` (mặt phẳng 3D: 3 điểm, điểm+VTPT, đoạn chắn, song song, vuông góc, trung trực, cắt đường thẳng/mặt cầu). |
| 8 | `fastgeo-circle.code.tex` | 863 | 2 | 19 | `fastgeo/hypersphere` | `\GeoCircle` (2D) & `\GeoSphere` (3D) chung động cơ `\__fastgeo_build_hypersphere:nn` (20 nhánh `type=`: Apollonius, Mixtilinear, PPL/PLL/PPC/LLR/CCC, inversion, spiral). |
| 9 | `fastgeo-solve.code.tex` | 2,290 | 28 | 32 | `fastgeo/solve` | Định nghĩa họ khóa `fastgeo/solve` (99 khóa) + 28 lệnh chuyên khảo Olympiad (`\GeoLemoineAxis`, `\GeoMiquelPoint`, `\GeoPascalLine`, `\GeoPappusLine`, `\GeoHarmonicConjugate`, `\GeoPolarLine`, `\GeoPolePoint`, `\GeoSpiralCenter`, `\GeoRadicalAxis`, `\GeoRadicalCenter`, `\GeoPower`, `\GeoTangentLength`...). |
| 10 | `fastgeo-solve-coords.code.tex` | 1,552 | 8 | 25 | *(dùng `solve`)* | Tọa độ trọng tâm & tam tuyến (`\GeoPointBarycentric`, `\GeoPointTrilinear`, `\GeoToBarycentric`), tâm/đường tròn nâng cao (`\GeoExMixtilinearCircle`, `\GeoHaggeCircle`, `\GeoTerquem*`, `\GeoGergonnePoint`, `\GeoNagelPoint`, `\GeoSimsonLine`, `\GeoSteinerLine`). |
| 11 | `fastgeo-solve-main.code.tex` | 1,901 | 1 | 37 | *(dùng `solve`)* | Bộ phân phối trung tâm `\GeoSolve` (63 nhánh `type=`). |
| 12 | `fastgeo-predicates.code.tex` | 629 | 7 | 4 | `fastgeo/sweep`, `fastgeo/pred` | 6 lệnh điều kiện variadic (`\GeoIfCollinear`, `\GeoIfConcyclic`, `\GeoIfConcurrent`, `\GeoIfParallel`, `\GeoIfPerpendicular`, `\GeoIfTangent`) & `\GeoSweep`. |
| 13 | `fastgeo-transform.code.tex` | 548 | 8 | 15 | `fastgeo/xf`, `fastgeo/xfinv` | 8 lệnh biến hình đa hình (`point`, `line2d`, `circle`): `\GeoTranslation`, `\GeoPointReflection`, `\GeoReflection`, `\GeoHomothety`, `\GeoRotation`, `\GeoGlideReflection`, `\GeoSpiral`, `\GeoInversion`. Dùng **Strict Type Dispatch** qua `\__fastgeo_get_type:e`, chống xung đột khóa (`several-modes`), **Zero-Pollution Scope GC** (`\GeoScopeBegin`/`End` thu hồi hoàn toàn điểm tạm `__fg_xf_*`), và ép `dim = 2` cho biến hình `line`/`circle`. |
| 14 | `fastgeo-conic.code.tex` | 1,150 | 6 | 14 | `fastgeo/conic`, `fastgeo/arc`, `fastgeo/sector` | `\GeoConic`, `\GeoEllipse`, `\GeoHyperbola`, `\GeoParabola`, `\GeoArc`, `\GeoSector`. |
| 15 | `fastgeo-export.code.tex` | 529 | 3 | 5 | `fastgeo/print`, `fastgeo/get`, `fastgeo/tikz` | `\GeoPrint`, `\GeoGet`, `\GeoExportCoords` (5 phép chiếu 3D: `ortho`, `isometric`, `cabinet`, `cavalier`, `perspective` + Z-buffer `.u`, `.v`, `.w`). |
| 16 | `fastgeo-draw.code.tex` | 1,453 | 10 | 15 | 7 họ (`markrightangle`, `markequalsegments`, `markangle`, `drawline`, `autoclip`, `autolabel`, `legend`) | Lệnh vẽ & chú giải tích hợp trong `fastgeo.sty`: `<TikZ opts>` trực tiếp qua `\keys_set_known:nnN`, Smart Dispatch `\GeoDrawLine`, `\GeoAutoClip` (`label-margin` tách hộp `\clip` vs `\GeoClipVal`), `\GeoAutoLabel` (screen-space shift `+(dx_pt pt, dy_pt pt)`, `distance-mode=`, `labels={...}`, đẩy điểm đơn lẻ theo hộp clip), `\GeoMark*`, `\GeoActivateLayers`, `\GeoPrintLegend`, `\GeoIfClipActive`, `\GeoClipVal`. |
| 17 | `fastgeo-extra.code.tex` | 3,076 | 36 | 94 | 9 họ (`cons`, `bitangents`, `metric/*`, `assert`, `optimize`, `locus`, `predinside`) | `\GeoCalc`, `\GeoNum`, `\GeoCodeRule`, `\GeoVerbatimSetup`, `GeoCode`, 8 lệnh dựng cốt lõi (vị trí & key–value), `\GeoBitangents`, `\GeoDistance`, `\GeoAngle`, `\GeoPolygonArea`, `\GeoPolygonSignedArea`, 14 lệnh `\GeoAssert*`, `\GeoIfInside`, `\GeoOptimize`, `\GeoLocusPlot`, `\GeoActivatePrintStyles` (ghi `Info` `deprecated` khi `themes=true`), `\GeoLegendBox`. |
| — | `fastgeo-draw.sty` | 1,022 | 16 | 16 | `geodraw`, `geodraw/figure`, `geodraw/theme` | Lớp vẽ TikZ trung lập, `geofigure` (2D/3D `projection=`, `view=`, `axes=`, phân lớp opt-in `layers=true`), 13 lệnh vẽ (`\GeoDraw`, `\GeoDrawPoint`, `\GeoDrawSegment`, `\GeoDrawStraight`, `\GeoDrawCircle`, `\GeoDrawArc`, `\GeoDrawPolygon`, `\GeoDrawTriangle`, `\GeoDrawConic`, `\GeoDrawSector`, `\GeoDrawVector`, `\GeoDrawRay`, `\GeoDrawLabel` + Auto-Avoid), Theme Engine 3 tầng (4 preset `default`/`exam`/`textbook`/`slide`, `\GeoDefineTheme`, `\GeoTheme`, `\GeoThemeStyle`), cắt Liang–Barsky theo `\GeoAutoClip`, kiểm tra kiểu qua `\GeoIfType`/`\GeoTypeOf` (0 duck-typing). |

### 1.3. Quy ước đặt tên `expl3` thực tế trong Codebase

| Mẫu tên | Phạm vi & Mục đích |
|---|---|
| `\g_fastgeo_obj_<id>_<attr>_fp` | Thanh ghi Layer-1 `fp` toàn cục (tạo động qua `\fp_new:c` cho cả ID gốc và ID sanitized). |
| `\g_fastgeo_str_<id>_prop` | Bộ nhớ đệm Layer-2 `prop` toàn cục lưu chuỗi đã format (`coord`, `eq`, `eq-canonical`, `value`). |
| `\g_fastgeo_objects_seq` | Chunk hiện tại (tối đa 64 ID) của bộ đếm đối tượng toàn cục. |
| `\g__fastgeo_chunk_<k>_seq` | Các chunk đã đầy (đóng băng, tránh copy $O(N^2)$). |
| `\g__fastgeo_seen_<id>_tl` | Cờ tồn tại $O(1)$ cho từng ID (bị `\cs_undefine:c` khi Scope GC thu hồi). |
| `\g__fastgeo_type_<id>_tl` | Chuỗi kiểu đối tượng (`point`, `line2d`, `line3d`, `plane`, `circle`, `sphere`, `triangle`, `conic`, `arc`, `sector`, `scalar`). |
| `\__fastgeo_pending_<id>:n` | Deferred builder cho Layer-2 lazy cache (xóa sau khi chạy lần đầu hoặc khi GC). |
| `\g__fastgeo_lean_<id>_tl` | Đánh dấu tam giác đang ở chế độ `lean` chờ `\GeoRealize`. |
| `\l__fastgeo_*_<type>` | Biến cục bộ tạm (`scratcha..f`, `math_*`, `sol_*`, `opt_*`, `sv_*`, `pt_*`, `ln_*`, `tri_*`) — tuyệt đối không dùng `\l_tmpa_*` của kernel ở các hàm lồng nhau. |
| `\__geodraw_*`, `\g__geodraw_*`, `\l__geodraw_*` | Namespace riêng của `fastgeo-draw.sty` (lưu theme tại `g__geodraw_th/<theme>/<elem>_tl`). |

---

<a id="dev-2-store-lifecycle"></a>
<a id="section-2-storage"></a>

### Hợp đồng Cú pháp & Khóa (`design-016`)

- Mọi `DocumentCommand` công khai dùng chữ ký `{ m O{} }` (đã loại bỏ hoàn toàn argspec `g` và cơ chế peek thủ công).
- `\GeoVal` khai báo bằng `\NewExpandableDocumentCommand { m }`.
- Mọi khóa `l3keys` công khai dùng `kebab-case`.

## 2. Kiến trúc Lưu trữ, Giao dịch & Vòng đời Đối tượng (`store`)

### 2.1. Kiến trúc Lưu trữ Kép (Layer-1 `fp` + Layer-2 Lazy `prop`)

#### Các hàm đọc/ghi Tầng 1 (`src/fastgeo-core.code.tex`)

| Hàm `expl3` & Chữ ký | Variants | Biến đổi | Logic cốt lõi |
|---|---|---|---|
| `\__fastgeo_sanitize_id:n #1` | — | **Expandable** | Cắt khoảng trắng biên và chuẩn hóa ID thành chuỗi an toàn cho `csname` (`\tl_to_str:n`), tránh xung đột active chars từ `babel`. |
| `\__fastgeo_obj_seen:nTF #1` | `:V` (`p,T,F,TF`) | **Expandable** | Kiểm tra tồn tại $O(1)$ qua `\cs_if_exist:cTF { g__fastgeo_seen_ \__fastgeo_sanitize_id:n {#1} _tl }`. |
| `\__fastgeo_register_obj:n #1` | — | **Global** | Nếu đã tồn tại & không đang realize: báo `object-redefined` theo `\g__fastgeo_overwrite_mode_tl`. Nếu mới: gắn cờ `seen`, thêm vào `\g_fastgeo_objects_seq`, tăng `\g__fastgeo_obj_total_int`. Khi `seq_count > 63`, đóng băng vào `g__fastgeo_chunk_<k>_seq` và xóa trắng `\g_fastgeo_objects_seq` (độ phức tạp khấu hao $O(1)$). |
| `\__fastgeo_fp_set:nnn #1 #2 #3` | `:nnV, :nnx, :eee, :een` | **Global** | Cấp phát động `\fp_new:c` nếu chưa tồn tại và `\fp_gset:cn` vào `g_fastgeo_obj_<id>_<attr>_fp` (cả bản gốc & sanitized). |
| `\__fastgeo_fp_use:nn #1 #2` | `:ee, :en, :ne` | **Expandable** | Trả về chuỗi số qua `\__fastgeo_nz:e { \fp_to_tl:c {...} }` (khử tuyệt đối `-0` $\to$ `0`). Nếu thiếu: trả về `0` với thuộc tính tùy chọn của đối tượng đã tồn tại, hoặc `nan` (hay `0` khi `legacy-zero=true`) với đối tượng không tồn tại. |
| `\__fastgeo_fp_ref:nn #1 #2` | `:ee, :en, :ne` | **Expandable** | Trả về trực tiếp token thanh ghi `\use:c { g_fastgeo_obj_#1_#2_fp }` để dùng bên trong `\fp_eval:n` mà không re-parse 16 chữ số thập phân. |
| `\__fastgeo_nz:n #1` | `:e` | **Expandable** | Thay chuỗi chính xác `"-0"` bằng `"0"` (`\str_if_eq:nnTF {#1}{-0}{0}{#1}`). |
| `\__fastgeo_fp_undef:N #1` | — | **Local** | Gán `#1` thành `\c_nan_fp` (hoặc `\c_zero_fp` khi `\g__fastgeo_legacy_zero_bool` là `true`). |
| `\__fastgeo_val_get:nn #1 #2` | `:ee` | **Expandable** | Nhân của `\GeoVal{id.attr}` và `\GeoValP{id.attr}` (bọc ngoặc `(...)` để `-0.5^2` không thành `-0.25`). |

#### Các hàm Tầng 2 Lazy Cache (`src/fastgeo-core.code.tex`)

| Hàm `expl3` & Chữ ký | Variants | Biến đổi | Logic cốt lõi |
|---|---|---|---|
| `\__fastgeo_prop_ensure:n #1` | — | **Global** | Cấp phát `\prop_new:c { g_fastgeo_str_#1_prop }` nếu chưa có. |
| `\__fastgeo_prop_put:nnn #1 #2 #3` | `:nnV, :nnx, :nne` | **Global** | Ghi cặp `<key> = <formatted_str>` vào `g_fastgeo_str_#1_prop`. |
| `\__fastgeo_prop_get:nnN #1 #2 #3` | `:eeN, :neN, :enN` | **Local (`#3`)** | Đọc chuỗi từ Tầng 2 vào token list `#3`. |
| `\__fastgeo_cache_defer:nnN #1 #2 #3` | — | **Global** | Đăng ký deferred builder `#3` (ví dụ `\__fastgeo_cache_point_str:n`) vào `\__fastgeo_pending_#1:n` thay vì format chuỗi ngay lúc khởi tạo. |
| `\__fastgeo_cache_force:n #1` | `:e` | **Global** | Thực thi `\__fastgeo_pending_#1:n` một lần duy nhất khi `\GeoPrint` hoặc `\GeoGet` cần chuỗi Tầng 2, sau đó `\cs_undefine:c` để lần gọi sau đọc cache $O(1)$. |

### 2.2. Lược đồ 10 Constructor Lưu trữ Tầng 1 & 10 Cache Builder Tầng 2

| Kiểu đối tượng (`__fastgeo_set_type`) | Constructor Tầng 1 (`fp`) & Wrapper Lưu (`save`) | Các thanh ghi Tầng 1 (`<attr>`) | Builder Tầng 2 (`__fastgeo_cache_*_str:n`) & trường `prop` |
|---|---|---|---|
| `point` / `vector` | `\__fastgeo_store_point_fp:nnnnn` / `\__fastgeo_save_point:nnnnn` | `dim` ($2\|3$), `x`, `y`, `z`, `norm` | `\__fastgeo_cache_point_str:n` $\to$ `coord` |
| `line2d` | `\__fastgeo_store_line_twod_fp:nnnnnn` / `\__fastgeo_save_line_twod:nnnnnn` | `dim` ($2$), `a`, `b`, `c`, `x0`, `y0`, `ux`, `uy`, `k`, `xint`, `yint` | `\__fastgeo_cache_line_twod_str:n` $\to$ `eq`, `eq-canonical` |
| `line3d` | `\__fastgeo_store_line_threed_fp:nnnnnnn` / `\__fastgeo_save_line_threed:nnnnnnn` | `dim` ($3$), `x0`, `y0`, `z0`, `ux`, `uy`, `uz`, `norm` | `\__fastgeo_cache_line_threed_str:n` $\to$ `eq`, `eq-canonical` |
| `plane` | `\__fastgeo_store_plane_fp:nnnnnnnn` / `\__fastgeo_save_plane:nnnnnnnn` | `dim` ($3$), `a`, `b`, `c`, `d`, `x0`, `y0`, `z0`, `norm`, `unx`, `uny`, `unz`, `distO`, `angleOxy` | `\__fastgeo_cache_plane_str:n` $\to$ `eq` |
| `circle` / `sphere` | `\__fastgeo_store_hypersphere_fp:nnnnnn` / `\__fastgeo_save_hypersphere:nnnnnn` | `dim` ($2\|3$), `cx`, `cy`, `cz`, `r`, `r2`, `perimeter`, `area`, `volume` (3D) | `\__fastgeo_cache_hypersphere_str:n` $\to$ `center`, `eq`, `eq-canonical` |
| `triangle` | `\__fastgeo_store_triangle_fp:nnnnnn` / `\__fastgeo_save_triangle:nnnnnn` | `a`, `b`, `c`, `area`, `perimeter`, `s`, `R`, `r`, `ra`, `rb`, `rc`, `angA`, `angB`, `angC`, `ha`, `hb`, `hc`, `ma`, `mb`, `mc` | `\__fastgeo_cache_triangle_str:n` $\to$ `area`, `perimeter`, `R`, `r` |
| `conic` | `\__fastgeo_store_conic_fp:nnnnnnnnn` / `\__fastgeo_save_conic:nnnnnnnnn` | `A`, `B`, `C`, `D`, `E`, `F`, `cx`, `cy`, `a`, `b`, `c`, `e`, `p`, `theta`, `area`, `perimeter` | `\__fastgeo_cache_conic_str:n` $\to$ `eq`, `eq-canonical`, `kind` |
| `arc` | `\__fastgeo_store_arc_fp:nnnnnnnn` / `\__fastgeo_save_arc:nnnnnnnn` | `cx`, `cy`, `r`, `start`, `end`, `sweep`, `length`, `chord`, `x1`, `y1`, `x2`, `y2` | `\__fastgeo_cache_arc_str:n` $\to$ `length`, `chord` |
| `sector` | `\__fastgeo_store_sector_fp:nnnnnnnn` / `\__fastgeo_save_sector:nnnnnnnn` | `cx`, `cy`, `r`, `start`, `end`, `sweep`, `area`, `perimeter`, `chord` | `\__fastgeo_cache_sector_str:n` $\to$ `area`, `perimeter` |
| `scalar` | `\__fastgeo_store_scalar_fp:nn` / `\__fastgeo_save_scalar:nn` | `value` | `\__fastgeo_cache_scalar_str:n` $\to$ `value` |

### 2.3. Cơ chế `lean` / `core` / `all` của `\GeoTriangle` & `\GeoRealize`

Để tăng tốc biên dịch lên nhiều lần khi vẽ tam giác thông thường (`\GeoSetup{triangle-objects=lean}`, mặc định từ v2.2+), `src/fastgeo-triangle.code.tex` phân cấp các đối tượng con của tam giác qua `\__fastgeo_tri_level_of:n`:
- **`lean` (mặc định):** Chỉ tính ngay các thanh ghi vô hướng của tam giác và những tâm/đường/đường tròn người dùng liệt kê tường minh trong `centers=`, `lines=`, `circles=`; đánh dấu `g__fastgeo_lean_<id>_tl` để các điểm phụ khác được tạo theo yêu cầu.
- **`core`:** Tạo thêm tập đối tượng cơ bản (trọng tâm, trực tâm, tâm ngoại/nội tiếp, đường cao, trung tuyến).
- **`all` (`compat=2.1`):** Tạo ngay toàn bộ 44 tâm, 28 đường thẳng, 17 đường tròn và các tam giác dẫn xuất.
- **Hiện thực hóa theo yêu cầu (`\GeoRealize{<id>}`):** Gọi `\__fastgeo_tri_realize_name:n` / `\__fastgeo_tri_realize:nn` bật cờ `\g__fastgeo_realizing_bool = true` (tạm tắt cảnh báo `object-redefined`) để hiện thực hóa các đối tượng con còn chờ của một tam giác `lean`.

### 2.4. Cơ chế Scope GC & Cấu hình Đóng gói (`\GeoSetupPush` / `\GeoSetupPop`)

| Lệnh / Hàm | Biến trạng thái | Cơ chế hoạt động |
|---|---|---|
| `\GeoScopeBegin` | `\g__fastgeo_scope_stack_seq` | Đẩy giá trị hiện tại `\g__fastgeo_obj_total_int` ($N_0$) lên ngăn xếp. |
| `\GeoScopeEnd` | `\g__fastgeo_scope_stack_seq` | Pop $N_0$ và gọi `\__fastgeo_forget_to:n { N_0 }` thu hồi LIFO từ cuối `g_fastgeo_objects_seq` (tự động giải phóng ngược qua các `g__fastgeo_chunk_<k>_seq`). |
| `\__fastgeo_forget_obj:n #1` | `seen`, `pending`, `lean`, `str_prop` | `\cs_undefine:c` cờ `seen`, xóa `pending` builder, xóa cờ `lean`, và `\prop_gclear:c` Layer-2 `prop`. Mọi lần đọc sau trả `nan` (hoặc `0` nếu `legacy-zero=true`). |
| `\GeoClearWorkspace` | Toàn bộ registry | Gọi `\__fastgeo_forget_to:n { 0 }` xóa sạch mọi đối tượng. |
| `GeoScope` (env) | Group + Scope | Mở `\group_begin:` + `\GeoScopeBegin` + áp dụng tùy chọn `fastgeo/setup`, đóng bằng `\GeoScopeEnd` + `\group_end:`. |
| `\GeoSetupPush` / `\GeoSetupPop` | `\g__fastgeo_setup_stack_seq` | Lưu/khôi phục đúng **9 cấu hình toàn cục** của `\GeoSetup`: `on-error`, `overwrite`, `legacy-zero`, `tol`, `assert-legacy`, `snap-zero`, `surd-search`, `triangle-objects`, `themes` qua `\__fastgeo_setup_restore:nnnnnnnnn`. (Không lưu `seed` và `prefix`). |

---

<a id="dev-3-expl3-api"></a>
<a id="section-3-math"></a>
<a id="section-4-keys"></a>
## 3. Giao diện Lập trình `expl3` & Hệ thống Khóa Nội bộ

### 3.1. Động cơ Toán học, Ngưỡng Số học, Nhận dạng Căn thức & Tối ưu hóa

#### 3.1. Nhân Đại số Tuyến tính (`src/fastgeo-linalg.code.tex`)

| Hàm `expl3` thật & Chữ ký | Biến đổi | Công thức & Kiểm tra kỳ dị (Singularity Guard) |
|---|---|---|
| `\__fastgeo_dot_threed:nnnnnn #1..#6` | **Expandable** | `((#1)*(#4) + (#2)*(#5) + (#3)*(#6))` |
| `\__fastgeo_norm_twod:nn #1 #2` | **Expandable** | `sqrt((#1)^2 + (#2)^2)` |
| `\__fastgeo_norm_threed:nnn #1 #2 #3` | **Expandable** | `sqrt((#1)^2 + (#2)^2 + (#3)^2)` |
| `\__fastgeo_point_dist:nn #1 #2` | **Expandable** | Khoảng cách Euclid 2D/3D trực tiếp giữa 2 ID điểm qua `\__fastgeo_fp_use:nn`. |
| `\__fastgeo_cross_threed:nnnnnnNNN #1..#9` | **Local (`#7..#9`)** | Lưu $\mathbf{u} \times \mathbf{v}$ vào 3 thanh ghi `fp` `#7, #8, #9`. |
| `\__fastgeo_det_twod:nnnn #1..#4` | **Expandable** | `((#1)*(#4) - (#2)*(#3))` |
| `\__fastgeo_det_threed:nnnnnnnnn #1..#9` | **Expandable** | Định thức $3\times 3$ khai triển Laplace theo hàng 1. |
| `\__fastgeo_cramer_twod:nnnnnnNN #1..#8` | **Local (`#7,#8`)** | Giải hệ $2\times 2$ (`a11,a12,b1,a21,a22,b2`). **Scale-invariant guard:** kỳ dị khi $|\Delta| \le 10^{-12}(|a_{11}a_{22}| + |a_{12}a_{21}|)$ $\to$ phát `degenerate`, gán `nan`. |
| `\__fastgeo_cramer_threed:nnnn #1..#4` | **Local** | Giải hệ $3\times 3$ nhóm 4 đối số `{row1}{row2}{row3}{\x\y\z}`. **Hadamard guard:** kỳ dị khi $|\Delta| \le 10^{-12} \|\mathbf{u}\|\|\mathbf{v}\|\|\mathbf{w}\|$ $\to$ phát `degenerate`, gán `nan`. |
| `\__fastgeo_project_point_onto:nn #1 #2` | **Local (`sol_*`)** | Hình chiếu vuông góc điểm `#1` lên đường thẳng 2D/3D hoặc mặt phẳng `#2` (lưu vào `\l__fastgeo_sol_{x,y,z}_fp`). |

#### 3.2. Chính sách Ngưỡng Số học & Làm sạch Nhiễu (`docs/thresholds.md`)

- **Ngưỡng hằng tuyệt đối `\c__fastgeo_eps_fp = 1e-12`:** Dùng cho đại lượng không thứ nguyên và `\__fastgeo_guard_nonzero:nn`.
- **Ngưỡng tương đối toàn cục `\g__fastgeo_tol_fp = 1e-9`** (tùy chỉnh qua `\GeoSetup{tol=...}`): Dùng cho mọi lệnh kiểm tra `\GeoIf*` và `\GeoAssert*`.
- **Phân biệt 2 điểm bất biến tỉ lệ `\__fastgeo_guard_distinct:nnnn`:** So sánh khoảng cách với $10^{-12} \cdot (|A| + |B|)$ thay vì ngưỡng tuyệt đối cố định.
- **Khử nhiễu giao điểm gần 0 (`\__fastgeo_snap_zero:Nn #1 #2`):** Bật mặc định (`snap-zero=true`, tắt ở `compat=2.1|2.2`). Nếu $|x| < 10^{-13} \cdot \text{size}$ tại giao điểm đường–tròn hoặc tròn–tròn thì làm tròn về đúng `0`.

#### 3.3. Bộ Nhận dạng Phân số, Căn thức & Chuẩn hóa Phương trình (`src/fastgeo-format.code.tex`)

1. **Liên phân số (`\__fastgeo_cf_rational:nn`):** Tìm phân số tối giản $p/q$ với sai số `1e-12` (nâng từ `1e-8` sau v2.1), dùng `\__fastgeo_int_gcd:nnN` để rút gọn.
2. **Căn thức bậc hai (`\__fastgeo_quad_search:nn` & `\__fastgeo_quad_nested:nN`):** Khi `\g__fastgeo_surd_search_bool = true` (mặc định từ v2.2+), tra bảng sinh sẵn từ `tools/gen_surd_table.py` để khôi phục cả hai họ:
   - $(a + b\sqrt{n}) / d$ (`\__fastgeo_fmt_build_quad:N`)
   - $\sqrt{m} \pm \sqrt{k}$ (`\__fastgeo_fmt_build_nested:nN`)
3. **Chuẩn hóa phương trình hệ số nguyên tối giản (`\__fastgeo_normalize_quad:nnnn`):** Tìm BCNN mẫu số bằng `\__fastgeo_update_lcm:n`, nhân quy đồng, chia cho UCLN, đảo dấu sao cho hệ số khác 0 đầu tiên dương, và loại số hạng 0 / ẩn hệ số $\pm 1$ (`\__fastgeo_eq_append_term:nnN`).

#### 3.4. Bộ Sinh Ngẫu nhiên & Tối ưu hóa Tỉ lệ Vàng (`\GeoOptimize`)

- **Ngẫu nhiên tái lập:** `\GeoSetSeed{n}` / `\GeoSetup{seed=n}` gọi `\__fastgeo_set_seed:n` $\to$ `\sys_gset_rand_seed:n {#1}`. Toàn bộ 10+ bộ lấy mẫu trong `fastgeo-point.code.tex` (`\__fastgeo_pt_random_{segment,line,circle,disk,triangle_in,triangle_on,box,sphere_surface,...}`) đều bảo toàn độ đo (ví dụ `disk` dùng $r = R\sqrt{u}$, `triangle_in` dùng phép gập tỉ cự Turk, `sphere_surface` dùng phân bố đồng đều hình trụ Archimedes).
- **Tối ưu hóa 1 biến (`\GeoOptimize`, `src/fastgeo-extra.code.tex`):** Giai đoạn 1 quét lưới thô trên `[from, to]` với `steps` (hoặc `step`) để khoanh vùng cực trị toàn cục; Giai đoạn 2 tinh chỉnh bằng **tìm kiếm tỉ lệ vàng (Golden-Section Search)** với `\l__fastgeo_opt_phi_fp` đến khi đạt ngưỡng `tol` hoặc `max-iter`.

### 3.2. Toàn bộ 34+3 Họ khóa `l3keys` & `type=` Dispatcher

#### 4.1. Bảng Ánh xạ Toàn bộ 37 Họ khóa `l3keys`

| # | Họ khóa `l3keys` | Tệp nguồn | Số khóa | Lệnh công khai tiêu thụ |
|---:|---|---|---:|---|
| 1 | `fastgeo/setup` | `fastgeo-point.code.tex` | 14 *(28 biến thể)* | `\GeoSetup`, `GeoScope` |
| 2 | `fastgeo/point` | `fastgeo-point.code.tex` | 64 | `\GeoPoint`, `\GeoVector` |
| 3 | `fastgeo/triangle` | `fastgeo-triangle.code.tex` | 18 | `\GeoTriangle` |
| 4 | `fastgeo/triangle/centers` | `fastgeo-triangle.code.tex` | 27 | Khóa `centers={...}` trong `\GeoTriangle` |
| 5 | `fastgeo/line` | `fastgeo-line.code.tex` | 61 | `\GeoLine` |
| 6 | `fastgeo/plane` | `fastgeo-plane.code.tex` | 23 | `\GeoPlane` |
| 7 | `fastgeo/hypersphere` | `fastgeo-circle.code.tex` | 33 | `\GeoCircle`, `\GeoSphere` |
| 8 | `fastgeo/solve` | `fastgeo-solve.code.tex` | 99 | `\GeoSolve` + 36 lệnh wrapper chuyên khảo (`\GeoPascalLine`, `\GeoPower`, `\GeoRadicalAxis`, `\GeoPointBarycentric`...) |
| 9 | `fastgeo/sweep` | `fastgeo-predicates.code.tex` | 5 | `\GeoSweep` |
| 10 | `fastgeo/pred` | `fastgeo-predicates.code.tex` | 1 | Tùy chọn `[tol=...]` của 6 lệnh `\GeoIf*` |
| 11 | `fastgeo/xf` | `fastgeo-transform.code.tex` | 6 | `\GeoTranslation`, `\GeoPointReflection`, `\GeoReflection`, `\GeoHomothety`, `\GeoRotation`, `\GeoGlideReflection`, `\GeoSpiral` |
| 12 | `fastgeo/xfinv` | `fastgeo-transform.code.tex` | 5 | `\GeoInversion` |
| 13 | `fastgeo/conic` | `fastgeo-conic.code.tex` | 15 | `\GeoConic`, `\GeoEllipse`, `\GeoHyperbola`, `\GeoParabola` |
| 14 | `fastgeo/arc` | `fastgeo-conic.code.tex` | 11 | `\GeoArc` |
| 15 | `fastgeo/sector` | `fastgeo-conic.code.tex` | 11 | `\GeoSector` |
| 16 | `fastgeo/print` | `fastgeo-export.code.tex` | 3 | `\GeoPrint` |
| 17 | `fastgeo/get` | `fastgeo-export.code.tex` | 5 | `\GeoGet` |
| 18 | `fastgeo/tikz` | `fastgeo-export.code.tex` | 8 | `\GeoExportCoords` |
| 19 | `fastgeo/markrightangle` | `fastgeo-draw.code.tex` | 3 | `\GeoMarkRightAngle` |
| 20 | `fastgeo/markequalsegments` | `fastgeo-draw.code.tex` | 4 | `\GeoMarkEqualSegments` |
| 21 | `fastgeo/markangle` | `fastgeo-draw.code.tex` | 8 | `\GeoMarkAngle` |
| 22 | `fastgeo/draw line` | `fastgeo-draw.code.tex` | 4 | `\GeoDrawLine` (`overshoot`, `extend`, `length`, `style` + `<TikZ opts>` trực tiếp) |
| 23 | `fastgeo/auto clip` | `fastgeo-draw.code.tex` | 15 | `\GeoAutoClip` (gồm `focus`, `label-margin`/`label_margin` chống xén nhãn biên + `<TikZ opts>` trực tiếp) |
| 24 | `fastgeo/auto label` | `fastgeo-draw.code.tex` | 16 | `\GeoAutoLabel` (gồm `distance-mode`/`distance_mode`, `labels={...}`, screen-space shift + `<TikZ opts>` trực tiếp) |
| 25 | `fastgeo/legend` | `fastgeo-draw.code.tex` | 13 | `\GeoPrintLegend`, `\GeoLegendBox` |
| 26 | `fastgeo/cons` | `fastgeo-extra.code.tex` | 11 | 8 lệnh dựng cốt lõi dạng key–value (`\GeoMidpoint`, `\GeoPointReflect`, `\GeoPerpendicularLineFromPoints`, `\GeoCircumcenterFromPoints`, `\GeoOrthocenter`, `\GeoAngleBisector`, `\GeoAngleBisectorEx`, `\GeoIncenterAndContacts`) |
| 27 | `fastgeo/bitangents` | `fastgeo-extra.code.tex` | 12 | `\GeoBitangents` |
| 28 | `fastgeo/metric/distance` | `fastgeo-extra.code.tex` | 11 | `\GeoDistance` |
| 29 | `fastgeo/metric/angle` | `fastgeo-extra.code.tex` | 15 | `\GeoAngle` |
| 30 | `fastgeo/metric/area` | `fastgeo-extra.code.tex` | 7 | `\GeoPolygonArea`, `\GeoPolygonSignedArea` |
| 31 | `fastgeo/assert` | `fastgeo-extra.code.tex` | 24 | 14 lệnh `\GeoAssert*` |
| 32 | `fastgeo/optimize` | `fastgeo-extra.code.tex` | 13 | `\GeoOptimize` |
| 33 | `fastgeo/locus` | `fastgeo-extra.code.tex` | 12 | `\GeoLocusPlot` |
| 34 | `fastgeo/predinside` | `fastgeo-extra.code.tex` | 2 | `\GeoIfInside` |
| 35 | `geodraw` | `fastgeo-draw.sty` | 17 | `\GeoDraw`, `\GeoDrawPoint`, `\GeoDrawSegment`, `\GeoDrawStraight`, `\GeoDrawCircle`, `\GeoDrawArc`, `\GeoDrawPolygon`, `\GeoDrawTriangle`, `\GeoDrawConic`, `\GeoDrawSector`, `\GeoDrawVector`, `\GeoDrawRay`, `\GeoDrawLabel` (gồm `auto-avoid`) |
| 36 | `geodraw/figure` | `fastgeo-draw.sty` | 5 | Môi trường `geofigure` (`theme=`, `projection=`, `view=`, `axes=`, `layers=`) |
| 37 | `geodraw/theme` | `fastgeo-draw.sty` | 2 | `\GeoDefineTheme` (`inherits=`, `unknown` $\to$ 20 phần tử theme) |

#### 4.2. Cơ chế Chọn Chế độ Vị trí vs Key–Value & Đăng ký Tiền đề

- **Phát hiện tự động bằng dấu `=`:** Tám lệnh dựng cốt lõi (`\GeoMidpoint`, `\GeoPointReflect`, `\GeoPerpendicularLineFromPoints`, `\GeoCircumcenterFromPoints`, `\GeoOrthocenter`, `\GeoAngleBisector`, `\GeoAngleBisectorEx`, `\GeoIncenterAndContacts`) cùng `\GeoDistance`, `\GeoAngle`, `\GeoPolygonArea`, `\GeoPolygonSignedArea`, `\GeoIfInside` kiểm tra đối số bắt buộc đầu tiên có chứa ký tự `=` hay không (`\tl_if_in:nnTF {#2} { = }`). Nếu có `=`, chuyển qua bộ phân tích `fastgeo/cons` hoặc `fastgeo/metric/*`; ngược lại đọc đối số theo vị trí truyền thống.
- **Đăng ký trì hoãn tại `\AtBeginDocument`:** 8 lệnh dựng cốt lõi mặc định được đăng ký ở `\AtBeginDocument` qua `\__fastgeo_register_core_construction_macros:` **chỉ khi chưa tồn tại** (bảo vệ tương thích với các preamble VMO tự định nghĩa lại). Để dùng chúng ngay trong preamble, gọi `\GeoSetup{preamble-commands=true}`.
- **Thống nhất khóa kết quả:** Từ v2.3.0, khóa `id=` hoạt động cho mọi nhánh `type=` của `\GeoSolve` (bên cạnh `out=`, `result=`, và các khóa đặc thù `point-out=`, `line-out=`, `circle-out=`).

---

<a id="dev-4-contracts"></a>
<a id="section-5-driver"></a>
## 4. Hợp đồng Truy xuất L5 & Giao tiếp Driver (`Backend ↔ Drivers`)

> Tài liệu đặc tả đầy đủ API Vẽ Hình & Theme Engine thế hệ mới xem tại [api-003_fastgeo-draw-theme-api.md](../design/design-001_2026-11-19_fastgeo-draw-theme-api.md). Mã nguồn được chia thành 7 module trong `src-draw/` (`PARTS`) và lắp ráp thành `fastgeo-draw.sty` qua `texlua tools/assemble_draw.lua --write`.

### 5.1. Hợp đồng Backend Công khai (Public Backend Contract)

Gói `fastgeo-draw.sty` và mọi driver đồ họa bên thứ 3 **tuyệt đối không** truy cập biến/hàm nội bộ `\__fastgeo_*` hay `\g__fastgeo_*` (được kiểm soát tự động bởi `python qa/lint_frontend.py`). Chỉ được phép gọi tập giao diện ổn định:

1. **Kiểm tra phiên bản:** `\GeoRequireVersion{2.4}` (so sánh số nguyên `major.minor.patch` với `\GeoVersion`, báo `version-too-old` nếu cũ hơn).
2. **Kiểm tra định nghĩa, kiểu đối tượng & chống `nan` (`Zero-NaN Contract`):**
   - `\GeoIfDefined{<id>}{<T>}{<F>}` và `\GeoIfDefined{<id>.<attr>}{<T>}{<F>}`.
   - `\GeoTypeOf{<id>}` (expandable, trả chuỗi kiểu như `point`, `line2d`, `circle`, `triangle`, `conic`, `arc`, `sector`, `plane`, `sphere`, ...) và `\GeoIfType{<id>}{<clist>}{<T>}{<F>}`.
   - Trước khi xuất bất kỳ lệnh TikZ nào, driver gọi `\__geodraw_require:nn`, `\__geodraw_require_type:nnnn`, `\__geodraw_require_plane:nn` (kiểm tra `\GeoValP{<id>.dim} = 2` khi không ở chế độ chiếu 3D). Đối tượng `nan` hoặc không tồn tại bị bỏ qua kèm 1 `warning`, **không bao giờ đẩy chữ `nan` vào PGF/TikZ**.
3. **Đọc số học:** `\GeoVal{id.attr}`, `\GeoValP{id.attr}`, `\GeoNum{expr}`, `\GeoDistanceVal{A}{B}`.
4. **Cô lập phạm vi & cài đặt:** `geofigure` gọi `\GeoScopeBegin` + `\GeoSetupPush` ở đầu và `\GeoSetupPop` + `\GeoScopeEnd` ở cuối.
5. **Đồng bộ trạng thái Theme & Hộp cắt Clip:**
   - `\GeoIfThemesOn{<T>}{<F>}` (expandable): tôn trọng `\GeoSetup{themes=false}`.
   - `\GeoViewport` quản lý hộp hình học `[xmin, xmax] x [ymin, ymax]` cho thuật toán cắt Liang–Barsky (`\GeoDrawLine`, `\GeoDrawRay`) và tách riêng `\clip` vật lý theo `label-margin=`.
6. **Tọa độ chiếu 3D & Z-Buffer:** `\GeoExportCoords` ghi tọa độ màn hình `<id>.u`, `<id>.v` và chiều sâu camera `<id>.w` vào Tầng 1 cho cả 5 phép chiếu (`ortho`, `isometric`, `cabinet`, `cavalier`, `perspective`). Khi `geofigure[projection=..., view=..., axes=...]` được bật, `\__geodraw_get_xy:nNN` tự động gọi `\GeoExportCoords` có cache (`\l__geodraw_proj_done_prop`).

### 5.2. Kiến trúc Hệ thống Theme 3 Tầng, 25 Lệnh & Điều phối Đa hình (`fastgeo-draw.sty` v2.0)

- **7 module lắp ráp (`src-draw/`):** `geodraw-core`, `geodraw-theme`, `geodraw-viewport`, `geodraw-2d`, `geodraw-3d`, `geodraw-marks`, `geodraw-dispatch`.
- **5 Preset tích hợp sẵn (Built-in Themes):** `default`, `exam`, `textbook`, `slide`, `blueprint` (hỗ trợ nền tối `canvas=#0F172A`).
- **Kế thừa 3 tầng & Vai trò ngữ nghĩa:**
  1. 6 vai trò hạng nhất (`primary`, `secondary`, `auxiliary`, `accent`, `hidden`, `locus`) dùng trực tiếp trong `[...]`.
  2. Kế thừa `inherits=` và lan truyền thông minh từ `primary` xuống 9 phần tử hình học khi theme không ghi đè riêng từng phần tử.
  3. Mở rộng `\GeoThemeStyle{<element>}` (expandable) và hỗ trợ `<TikZ-opts>` trực tiếp trong `[...]` theo chuẩn `100% kebab-case` (không dùng `style=`).
- **Chuyển đổi đơn vị giấy trực tiếp (`\__geodraw_paper_to_coord:nN`):** Đọc `\pgf@xx`, `\pgf@xy` giúp 5 lệnh đánh dấu (`\GeoMarkRightAngle`, `\GeoMarkAngle`, `\GeoMarkEqual`, `\GeoMarkParallel`, `\GeoMarkLength`) giữ nguyên kích thước vật lý (`mm`/`pt`) bất kể `scale` của `geofigure`.
- **Điều phối đa hình `\GeoDraw`:** Dựa trực tiếp trên `\GeoTypeOf` cho mọi kiểu 2D/3D (`point`, `vector`, `line2d`, `circle`, `arc`, `triangle`, `ellipse`, `hyperbola`, `parabola`, `sector`, `segment`, `annulus`, `plane`, `sphere`).

---

<a id="dev-5-diagnostics"></a>
<a id="section-6-errors"></a>
## 5. Hệ thống Chẩn đoán (`l3msg`), Tương thích & Mở rộng

### 6.1. Ngăn xếp Ngữ cảnh & Điều phối Lỗi

- Ngăn xếp `\l__fastgeo_ctx_seq` (thao tác qua `\__fastgeo_ctx_push:n`, `\__fastgeo_ctx_id:N`, `\__fastgeo_ctx_pop:`, `\__fastgeo_ctx_restore:nn`) lưu `{command}{id}` cho các lời gọi lồng nhau.
- `\__fastgeo_issue:nnn #1 #2 #3` định tuyến mọi cảnh báo theo `\g__fastgeo_on_error_tl`: `warning` (mặc định $\to$ `\msg_warning:nneeee`), `error` ($\to$ `\msg_error:nneeee`), hoặc `silent` (bỏ qua xuất log nhưng vẫn giữ nguyên giá trị tính ra là `nan`).

### 6.2. Toàn bộ 25 Mã Thông báo `l3msg` Thực tế

#### Module `fastgeo` (16 mã — `src/fastgeo-core.code.tex`)

| # | Mã thông báo | Ngữ cảnh kích hoạt |
|---:|---|---|
| 1 | `version-too-old` | `\GeoRequireVersion{req}` khi phiên bản hiện tại cũ hơn `req` (luôn là `error`). |
| 2 | `missing-id` | Lệnh dựng đối tượng thiếu khóa `id=` bắt buộc. |
| 3 | `unknown-value` | Giá trị không hợp lệ cho một khóa (`type=`, `format=`, `contact=`, ...). |
| 4 | `unknown-object` | Tham chiếu đến `<id>` chưa từng tạo hoặc đã bị `\GeoScopeEnd` thu hồi. |
| 5 | `unknown-attribute` | Truy cập `<id>.<attr>` không tồn tại (trong `\GeoValStrict` / `\GeoValCheck` / `\GeoPrint`). |
| 6 | `degenerate` | Hệ tuyến tính kỳ dị (song song/trùng nhau), 3 điểm thẳng hàng dựng đường tròn, chia cho 0, bán kính $\le 0$, tổng trọng số tỉ cự $=0$. |
| 7 | `ignored-key` | Khóa khai báo nhưng chưa được cài đặt hoặc không áp dụng cho chế độ đó. |
| 8 | `several-modes` | Truyền đồng thời nhiều chế độ loại trừ nhau trong một lệnh (chỉ dùng 1 chế độ). |
| 9 | `object-redefined` | Đặt trùng `id` đã tồn tại khi `overwrite=warn` hoặc `overwrite=error`. |
| 10 | `undefined-point` | Điểm thiếu tọa độ khi chạy `\GeoAutoLabel` hoặc dựng hình phụ thuộc điểm. |
| 11 | `bad-coordinates` | Danh sách tọa độ `pos=` không có đúng 2 hoặc 3 thành phần. |
| 12 | `wrong-type` | Truyền đối tượng sai kiểu (vd truyền đường tròn vào nơi yêu cầu đường thẳng). |
| 13 | `assert-arity` | `\GeoAssert*` nhận sai số lượng đối tượng (báo `FAIL` thay vì `PASS` giả). |
| 14 | `assert-extra-ignored` | Trong `compat=2.1|2.2`, báo đối tượng thừa sau 3/4 đối tượng đầu bị bỏ qua. |
| 15 | `missing-key` | Thiếu khóa bắt buộc cho phép dựng đặc biệt (vd đường tròn Spieker/Brocard). |
| 16 | `deprecated` | Thông báo (`\msg_info`) khi gọi lệnh cũ bị bỏ qua (vd `\GeoActivatePrintStyles` khi `themes=true`). |

#### Module `fastgeo-draw` (9 mã — `fastgeo-draw.sty`)

| # | Mã thông báo | Ngữ cảnh kích hoạt |
|---:|---|---|
| 16 | `backend-too-old` | `fastgeo.sty` thiếu `\GeoIfDefined` hoặc `\GeoSetupPush` (cần `fastgeo` $\ge 2.4$). |
| 17 | `undefined` | Đối tượng truyền vào `\GeoDraw*` chưa định nghĩa hoặc là `nan` $\to$ bỏ qua. |
| 18 | `count` | Sai số lượng đối tượng cho `\GeoDrawSegment` (cần 2), `\GeoDrawVector`/`\GeoDrawRay` (cần 1–2) hoặc `\GeoDrawPolygon` (cần $\ge 3$). |
| 19 | `wrong-kind` | Truyền sai loại đối tượng (vd truyền điểm vào `\GeoDrawCircle`) $\to$ bỏ qua. |
| 20 | `not-plane` | Đối tượng có `dim != 2` truyền vào lệnh vẽ phẳng của `fastgeo-draw` khi không bật `geofigure[projection=...]` $\to$ bỏ qua. |
| 21 | `theme-exists` | `\GeoDefineTheme` đặt tên theme đã tồn tại (không phải preset `builtin_tl`) $\to$ giữ nguyên theme cũ. |
| 22 | `theme-unknown` | `\GeoTheme`, `inherits=`, hoặc `geofigure[theme=...]` gọi tên theme chưa định nghĩa. |
| 23 | `theme-element` | Khóa không nằm trong 20 phần tử chuẩn của `\c__geodraw_elements_clist` $\to$ bỏ qua. |
| 24 | `themes-off` | Gọi `\GeoTheme` khi `\GeoSetup{themes=false}` đang tắt hệ thống theme $\to$ cảnh báo. |

### 6.3. Ma trận Tương thích `\GeoSetup{compat = 2.1 | 2.2 | 2.3}`

| Cờ nội bộ (`\GeoSetup` key) | `compat = 2.1` | `compat = 2.2` | `compat = 2.3` *(Mặc định v2.4.0)* |
|---|:-:|:-:|:-:|
| `legacy-zero` (`\g__fastgeo_legacy_zero_bool`) | `true` (lỗi $\to 0$) | `false` (lỗi $\to \text{nan}$) | `false` (lỗi $\to \text{nan}$) |
| `triangle-objects` (`\g__fastgeo_tri_all_bool`) | `all` (`true`) | `lean` (`false`) | `lean` (`false`) |
| `surd-search` (`\g__fastgeo_surd_search_bool`) | `false` | `true` | `true` |
| `assert-legacy` (`\g__fastgeo_assert_legacy_bool`) | `true` | `true` | `false` (kiểm tra mọi đối tượng) |
| `snap-zero` (`\g__fastgeo_snap_bool`) | `false` | `false` | `true` ($|x|<10^{-13}\cdot\text{size}\to 0$) |
| `themes` (`\g__fastgeo_themes_bool`) | `false` | `false` | `true` (đọc theme `fastgeo-draw`) |

---

<a id="dev-6-coverage"></a>
<a id="section-7-coverage"></a>
## 6. Bảng Xác nhận Độ phủ & Quy trình Kiểm chứng (`QA`)

| Hạng mục đối chiếu trực tiếp mã nguồn | Thực tế trong kho | Đã đặc tả trong `API-001` | Tỉ lệ phủ |
|---|---:|---:|---:|
| Module nguồn `src/*.code.tex` (`src/PARTS`) | 17 | 17 | **100%** |
| Lệnh công khai `\Geo...` trong `fastgeo.sty` (`v2.4.0`) | 132 | 132 *(đã gồm `\GeoSpiral`, `\GeoTypeOf`, `\GeoIfType`, `\GeoIfThemesOn`, `\GeoIfClipActive`, `\GeoClipVal`)* | **100%** |
| Lệnh công khai trong `fastgeo-draw.sty` (`v0.2.0`) | 16 | 16 *(đã gồm `\GeoDraw`, `\GeoDrawTriangle`, `\GeoDrawConic`, `\GeoDrawSector`, `\GeoDrawVector`, `\GeoDrawRay`)* | **100%** |
| Môi trường (`GeoScope`, `GeoCode`, `geofigure`) | 3 | 3 | **100%** |
| Họ khóa `l3keys` (`fastgeo/*`: 34 + `geodraw*`: 3) | 37 | 37 | **100%** |
| Mã thông báo `l3msg` (`fastgeo`: 16 + `fastgeo-draw`: 9) | 25 | 25 | **100%** |
| Mức tương thích `compat` (`2.1`, `2.2`, `2.3`) | 3 | 3 | **100%** |

### 6.1. Quy trình Kiểm chứng Chuẩn (`QA` & `Gate`)
```powershell
python qa/check_api.py
python qa/lint_frontend.py
python gate/check.py
l3build check
```

### Kiến trúc Driver L1 & Cầu nối `.cls` (`design-015`)
- **Entry-point L1:** Hỗ trợ options `draw`, `nodraw` (mặc định), `table`, `all` với guard chống nạp trùng.
- **Theme Registry & `class-sync`:** Cung cấp `\GeoTheme` (local), `\GeoTheme*` (global), `\GeoDefineTheme{<tên>}[<base>]{<keys>}` với chuẩn hóa `_` → `-` (catcode-safe qua `l3str`), fallback `\providecolor{tc*}`, và hook `begindocument` kiểm tra `\tcClassThemeActive`.
