# Đánh giá các Lệnh `\ProbCornell*` trong `ProbCompute` & Đề xuất Chuẩn hóa thành Theme (`design-015`)

- **Ngày đánh giá:** `2026-12-04`
- **Phạm vi:** 4 lệnh `\ProbCornellStyle`, `\ProbCornellPanel`, `\ProbCornellPad`, `\ProbCornellSplit` tại [fastprob-tikz-cornell.code.tex](file:///d:/Docs%20Business/TeX%20Packages/TeX-Compute%20Packages/ProbCompute/drivers/fastprob-tikz-cornell.code.tex) (và đối chiếu với `FuncCompute`, `GeoCompute`, `GraphCompute`, `LinAlgCompute`).

---

## 1. Kết luận Nhanh: Nhận định của Bạn Chính xác 100%

Khi đối chiếu cả 5 gói đã chuẩn hóa:

| Gói | Lệnh `*Cornell*` công khai | Cách xử lý chuẩn theo `design-015` |
| :--- | :--- | :--- |
| **`FuncCompute`** | **Không có** | Dùng theme `cornell-pastel` + cầu nối `class-sync` |
| **`GeoCompute`** | **Không có** | Dùng theme `cornell-pastel` + cầu nối `class-sync` |
| **`GraphCompute`** | **Không có** | Dùng theme `cornell-pastel` + cầu nối `class-sync` |
| **`LinAlgCompute`** | `\LPTikzCornellSetup`, `\LinAlgCornellSetup` *(2 lệnh)* | Cần thu gọn tương tự về sau |
| **`ProbCompute`** | `\ProbCornellStyle`, `\ProbCornellPanel`, `\ProbCornellPad`, `\ProbCornellSplit` *(4 lệnh)* | **Dư thừa** so với kiến trúc Theme & `.cls` của `design-015` |

Theo kiến trúc `AGENTS.md` Mục 3 & `design-015` (tách tầng tính toán/vẽ khỏi tầng bố cục tài liệu `.cls`), **gói `*Compute` không nên chứa lệnh layout riêng cho một lớp tài liệu như `cornellnote`**, mà việc đồng bộ màu sắc/nét vẽ cho Cornell đã được giải quyết trọn vẹn bằng **Theme `cornell-pastel` và `class-sync`**.

---

## 2. Giải thích Bản chất từng Lệnh trong 4 Lệnh `\ProbCornell*`

### 2.1. `\ProbCornellStyle` (`total=4`: `drivers:2`, `api:2`) — **Chính xác là chức năng của Theme**
- **Nó làm gì:** Đọc các màu của `cornellnote` (`cnPrimary`, `cnAccent`, `cnWarn`, `cnEmerald`) và gán vào `l__fp_tikz_defaults_prop` (`edge-color`, `axis-color`, `evidence-color`, `warning-color`, `numerator-color`).
- **Vì sao thừa:** Đây chính xác là cơ chế của một **Theme** (`cornell-pastel` hoặc `class-sync` đọc token từ `.cls` tại `begindocument`). Việc tách nó thành một lệnh rời `\ProbCornellStyle` buộc người dùng phải nhớ gọi thủ công thay vì chỉ dùng `\ProbTheme{cornell-pastel}` hoặc `\ProbTheme{class-sync}`.

### 2.2. `\ProbCornellPanel [width]{content}` (`total=8`: `drivers:4`, `testfiles:1`, `tests:1`, `api:2`) — **Logic co giãn kích thước tự động**
- **Nó làm gì:** Gọi `\ProbCornellStyle`, đọc kích thước panel `\l__cornell_geo_width_dim` / `\l__cornell_geo_height_dim` (nếu đang nằm trong `cornellnote`), đo hộp nội dung vẽ vào `\l__fp_cornell_box`, tính tỷ lệ thu nhỏ `\l__fp_cornell_scale_fp`, rồi đặt vào `\node[scale=...]`.
- **Đánh giá:** Phần tự co giãn khi nhúng trong container có sẵn kích thước nên nằm ở **hook nội bộ hoặc tùy chọn `max-width=`/`auto-fit`** của driver vẽ, không cần phơi bày thành một lệnh `\ProbCornellPanel` riêng cho người dùng cuối.

### 2.3. `\ProbCornellPad [opts]{content}` & `\ProbCornellSplit [opts]{left}{right}` (`mỗi lệnh total=6`: `drivers:2`, `testfiles:1`, `tests:1`, `api:2`) — **Wrapper thuần của gói ngoài `cornellnote`**
- **Chúng làm gì:** Kiểm tra `\cs_if_exist:NTF \CornellGeoPad` / `\CornellGeoSplit` (của lớp `cornellnote` bên ngoài); nếu có thì bọc tham số bằng `\ProbCornellPanel{...}`, nếu không có thì **báo lỗi `cornell-host`** (`requires cornellnote with its GeoPad API`).
- **Đánh giá:** Đây hoàn toàn là **lệnh bố cục khung trang của `cornellnote`**, không phải lệnh tính toán hay vẽ xác suất của `ProbCompute`. Khi người dùng dùng tài liệu `article`/`book`/`exam` bình thường (hoặc thử trên `TeXAtlas`), 2 lệnh này thậm chí không chạy được nếu thiếu `cornellnote`.

---

## 3. Đề xuất Phương án Xử lý Tiếp theo

Có **2 phương án** để xử lý 4 lệnh `\ProbCornell*` (và tương tự cho `\LPTikzCornellSetup` / `\LinAlgCornellSetup` ở `LinAlgCompute` nếu muốn đồng bộ toàn hệ thống):

### Phương án A — Chuyển thành cơ chế Theme & Hook nội bộ, giữ tương thích hoặc ẩn khỏi `TeXAtlas`
1. Đưa logic đọc màu `cnPrimary`, `cnAccent`, `cnWarn`, `cnEmerald` từ `\ProbCornellStyle` tích hợp vào **Theme `cornell-pastel` / `class-sync`** trong `fastprob-tikz-theme.code.tex` (tự nhận biết khi `cornellnote` đang nạp).
2. Giữ `\ProbCornellPad`, `\ProbCornellSplit`, `\ProbCornellPanel` như hàm nội bộ hoặc giữ tương thích ngược trong `fastprob-tikz-cornell.code.tex`, nhưng **ẩn khỏi danh mục công khai trên `TeXAtlas`**.

### Phương án B — Dọn triệt để khỏi API công khai của `ProbCompute` (Khuyến nghị, đồng bộ 100% với `FuncCompute`, `GeoCompute`, `GraphCompute`)
Do **0 ví dụ `examples/` nào sử dụng** (chỉ có 1 chỗ trong `testfiles/fastprob-006-tikz-themes.lvt` và 1 chỗ trong `tests/phase5.tex`):
1. **Tích hợp phần màu Cornell vào Theme (`cornell-pastel` / `class-sync`)** trong `drivers/fastprob-tikz-theme.code.tex` (kết nối luôn `cnPrimary`..`cnEmerald` nếu tồn tại khi chọn `cornell-pastel` hoặc `class-sync`).
2. **Xóa bỏ 4 lệnh công khai `\ProbCornellStyle`, `\ProbCornellPanel`, `\ProbCornellPad`, `\ProbCornellSplit`** (chuyển phần auto-fit nếu cần thành hàm nội bộ `\__fp_cornell_*` hoặc bỏ hẳn module `tikz-cornell` khỏi API công khai nếu `cornellnote` tự quản lý layout qua `class-sync` + `\CornellGeoPad{\ProbDrawDistribution{X}}`).
3. **Cập nhật `testfiles/fastprob-006-tikz-themes.lvt`, `tests/phase5.tex`, `api/*.md`, `CHANGELOG.md`**, và cập nhật `TeXAtlas` (`sync-compute-libraries.mjs`, `mwe-registry/probCompute.mjs`) -> mục `9. Vẽ TikZ — Phân bố PMF, CDF & Tọa độ` sẽ cực kỳ sạch sẽ (từ `60` xuống `56` lệnh), không còn lệnh Cornell lẫn vào thư viện xác suất!
4. *(Tùy chọn đồng bộ thêm)* Làm tương tự cho `\LPTikzCornellSetup` / `\LinAlgCornellSetup` trong `LinAlgCompute` để cả 5 gói `Func`, `Geo`, `Graph`, `LinAlg`, `Prob` **đồng nhất tuyệt đối 0 lệnh Cornell công khai**.
