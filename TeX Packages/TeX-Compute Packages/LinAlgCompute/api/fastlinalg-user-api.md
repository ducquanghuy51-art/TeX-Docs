# `fastlinalg` (`LinAlgCompute`) — Tài liệu API Người dùng (`User API`)

> **Gói:** `fastlinalg` (`LinAlgCompute`, wrapper của `lpcompute`) · **Phiên bản:** `3.0.0-alpha.4` · **Cập nhật:** `2026-12-02`  
> **Phạm vi:** `60` lệnh công khai (`\LinAlg*` chuẩn & `\LP*` tương thích, `src/` + `drivers/`) · **Tài liệu phát triển:** [fastlinalg-developer-api.md](./fastlinalg-developer-api.md)

## Mục lục

1. [Tổng quan, Cài đặt & Cách nạp gói](#sec-1-overview)
2. [Bảng Tra cứu Nhanh (Master Quick-Reference Index)](#sec-2-index)
3. [Quy ước Cú pháp & Hệ thống Khóa `l3keys`](#sec-3-syntax-keys)
4. [Đặc tả Chi tiết Theo Nhóm Lệnh & Ví dụ (MWE)](#sec-4-commands)
5. [Hợp đồng Truy xuất Dữ liệu (`Val` · `Print` · `Get`)](#sec-5-access)
6. [Tầng Trình bày, Khảo thí & Đồ họa (`drivers/`)](#sec-6-drivers)
7. [Danh mục Mã Chẩn đoán (`l3msg`)](#sec-7-diagnostics)
8. [Bẫy Thường gặp, Giới hạn & Tương thích](#sec-8-pitfalls)

---

<a id="sec-1-overview"></a>
<a id="start"></a>
## 1. Tổng quan, Cài đặt & Cách nạp gói

<a id="quick"></a>
### Thẻ tóm tắt và ba quy tắc

Nạp bằng `\usepackage{fastlinalg}` (wrapper chuẩn theo tên gói `LinAlgCompute`) hoặc trực tiếp `\usepackage{lpcompute}` (`src/lpcompute.sty`). Biên dịch bằng pdfLaTeX, XeLaTeX hoặc LuaLaTeX. Khi dùng bản nguồn theo mô-đun, chạy lệnh ở thư mục chứa `lpcompute.sty` và `src/`. Với pdfLaTeX, có thể dùng `fontenc` T5 cho chữ Việt do người viết nhập.

```latex
\documentclass{article}
\usepackage{lpcompute}
\begin{document}
\LPSystem{he}[eq={2x+y=4,x-y=-1}]
\[\LPPrint{he.x},\qquad \LPPrint{he.y}\]
\end{document}
```

Ví dụ in 1 và 2.

1. ID bắt đầu bằng chữ ASCII, theo sau là chữ, số, gạch ngang hoặc gạch dưới. Mỗi ID khai báo một lần.
2. Bọc danh sách có dấu phẩy bằng ngoặc nhọn. Chọn đối số vị trí hoặc id=, không dùng cả hai cho một đích.
3. Đọc ID.trường. LPVal đọc thô, LPPrint định dạng để in và LPGet gán vào macro.

<a id="workflow"></a>
### Quy trình và tình huống

```mermaid
flowchart TD
  A["Khai báo đối tượng"] --> B["Giải ngay hoặc gọi LPSolve"]
  B --> C["Truy xuất theo ID và dấu chấm"]
  C --> D["In lời giải hoặc bảng"]
  C --> E["Vẽ và chồng lớp TikZ"]
```

| Mục tiêu | Dùng lệnh |
| --- | --- |
| Giải và trình bày hệ | LPSystem → LPPrintGaussSteps hoặc LPPrintParamDiscussion |
| Tối ưu trên miền | LPIneqSystem → LPObjective → LPOptimize → LPPrintVertexTable |
| Phân biệt cận và cực trị | LPOptimize → LPVal với max_status, sup hoặc min_status, inf |
| Đếm và nhìn vị trí điểm nguyên | LPIneqSystem → LPTikzDrawLattice |
| Chồng đường mức lên hình | LPTikzDrawRegion → LPTikzDrawObjective trong cùng tikzpicture |
| Cân bằng phản ứng trung hòa | LPBalanceChemEq |




<a id="sec-2-index"></a>
<a id="cheat"></a>
> **Cơ chế nạp L1 (`design-015`):** Mặc định `\usepackage{lpcompute}` chỉ nạp lõi tính toán (`nodraw`, không nạp TikZ). Bật driver vẽ nhanh qua `\usepackage[draw]{lpcompute}` hoặc `\usepackage[all]{lpcompute}` (hỗ trợ `[table]`, `[nodraw]`).


### Quy chuẩn Cú pháp Lệnh (`design-016`)

- **Cú pháp đơn thức chuẩn (`{id}[keys]`):** `\LP<Cmd>{<id>}[<key>=<val>, ...]` (chữ ký `{ m O{} }`; không lặp `id=` trong `[...]`).
- **Truy xuất giá trị & biến:** `\LPVal{<id>.<prop>}` (expandable), `\LPGet{<id>.<prop>}[into=\macro]`, `\LPPrint{<id>.<prop>}[<opts>]`.
- **Quy ước khóa:** Toàn bộ khóa công khai dùng `kebab-case` (chữ thường, nối bằng dấu `-`).

## 2. Bảng Tra cứu Nhanh (Master Quick-Reference Index)


| Nhóm | Nhóm con | Lệnh | Mục đích |
| --- | --- | --- | --- |
| Khai báo và giải | Hệ phương trình | [`\LPSystem`](#lpsystem) | Khai báo và giải hệ tuyến tính theo biến đã chọn, hoặc biện luận hệ hai ẩn theo một tham số. |
| Khai báo và giải | Hệ phương trình | [`\LPSolve`](#lpsolve) | Xử lý đối tượng đã khai báo bằng cấu hình lưu tại thời điểm khai báo. |
| Khai báo và giải | Miền và tối ưu | [`\LPIneqSystem`](#lpineqsystem) | Khai báo hệ bất phương trình hai ẩn và xác định miền nghiệm thực. |
| Khai báo và giải | Miền và tối ưu | [`\LPObjective`](#lpobjective) | Khai báo hàm mục tiêu affine dùng lại trên nhiều miền. |
| Khai báo và giải | Miền và tối ưu | [`\LPOptimize`](#lpoptimize) | Tìm cực trị của một hàm mục tiêu trên miền đã phân tích. |
| Khai báo và giải | Ma trận | [`\LPMatrix`](#lpmatrix) | Khai báo ma trận hữu tỉ hoặc tạo kết quả từ một phép toán ma trận. |
| Truy xuất | Giá trị và định dạng | [`\LPVal`](#lpval) | Đọc giá trị máy theo đường dẫn thuộc tính bằng một phép mở rộng TeX. |
| Truy xuất | Giá trị và định dạng | [`\LPPrint`](#lpprint) | Định dạng một thuộc tính để đưa vào văn bản hoặc công thức. |
| Truy xuất | Giá trị và định dạng | [`\LPGet`](#lpget) | Gán giá trị thô của thuộc tính vào một macro trong phạm vi nhóm hiện hành. |
| Trình bày và ứng dụng | Miền và đỉnh | [`\LPExplainRegionSteps`](#lpexplainregionsteps) | In ba bước xác định miền nghiệm bằng đường bờ và điểm thử. |
| Trình bày và ứng dụng | Miền và đỉnh | [`\LPPrintVertexList`](#lpprintvertexlist) | In danh sách các đỉnh hữu hạn của miền theo thứ tự ổn định. |
| Trình bày và ứng dụng | Miền và đỉnh | [`\LPPrintVertexTable`](#lpprintvertextable) | In bảng đỉnh và giá trị của hàm mục tiêu tại từng đỉnh. |
| Trình bày và ứng dụng | Gauss, biện luận và ma trận | [`\LPPrintGaussSteps`](#lpprintgausssteps) | In vết biến đổi hàng của hệ đã giải bằng Gauss. |
| Trình bày và ứng dụng | Gauss, biện luận và ma trận | [`\LPPrintParamDiscussion`](#lpprintparamdiscussion) | In các trường hợp nghiệm của hệ đã biện luận theo tham số. |
| Trình bày và ứng dụng | Gauss, biện luận và ma trận | [`\LPPrintMatrix`](#lpprintmatrix) | Định dạng ma trận hữu tỉ để chèn vào công thức. |
| Trình bày và ứng dụng | Máy tính và hóa học | [`\LPCasioSystemKeys`](#lpcasiosystemkeys) | In hướng dẫn nhập hệ hữu tỉ vào chế độ phương trình đồng thời trên máy CASIO. |
| Trình bày và ứng dụng | Máy tính và hóa học | [`\LPBalanceChemEq`](#lpbalancechemeq) | Cân bằng phương trình hóa học đơn giản bằng hệ bảo toàn nguyên tố. |
| Đồ họa TikZ | Hình nền toán học | [`\LinAlgDrawRegion`](#lptikzdrawregion) | Vẽ đường bờ, gạch phần bị loại và biểu diễn miền nghiệm trong hệ trục. |
| Đồ họa TikZ | Hình nền toán học | [`\LinAlgDrawSystem`](#lptikzdrawsystem) | Vẽ hai đường thẳng của một hệ hai phương trình số hai ẩn và minh họa nghiệm. |
| Đồ họa TikZ | Hình nền toán học | [`\LinAlgDrawParamLine`](#lptikzdrawparamline) | Vẽ họ đường thẳng ứng với các giá trị đã chọn của tham số. |
| Đồ họa TikZ | Các lớp phân tích | [`\LinAlgDrawStep`](#lptikzdrawstep) | Minh họa riêng một bất phương trình hoặc tiến trình lấy giao các nửa mặt phẳng. |
| Đồ họa TikZ | Theme và tích hợp | [`\LPTheme`](#lptikz-theme) | Chọn theme theo nhóm TeX. |
| Đồ họa TikZ | Theme và tích hợp | [`\LPDefineTheme`](#lptikz-theme) | Đặt tên cho một bộ kiểu trình bày. |
| Đồ họa TikZ | Các lớp phân tích | [`\LinAlgDrawObjective`](#lptikzdrawobjective) | Vẽ các đường mức và hướng tăng của hàm mục tiêu. |
| Đồ họa TikZ | Các lớp phân tích | [`\LinAlgDrawLattice`](#lptikzdrawlattice) | Vẽ và đếm điểm nguyên thỏa bộ lọc trong miền nghiệm. |
| Đồ họa TikZ | Các lớp phân tích | [`\LinAlgTestPoint`](#lptikztestpoint) | Chấm điểm thử và đánh dấu điểm thỏa hoặc vi phạm hệ bất phương trình. |
| Đồ họa TikZ | Tích hợp hình có sẵn | [`\LinAlgExportCoords`](#lptikzexportcoords) | Tạo tọa độ TikZ có tên để dùng trong các lệnh vẽ tiếp theo. |
| Nhóm 1 | Phiên bản & Cấu hình | `\LPVersion` | Trả về chuỗi phiên bản gói hiện tại (`3.0.0-alpha.4`). |
| Nhóm 1 | Phiên bản & Cấu hình | `\LPVersionDate` | Trả về ngày phát hành phiên bản gói (`2026-11-20`). |
| Nhóm 1 | Phiên bản & Cấu hình | `\LPRequireVersion` | Kiểm tra phiên bản tối thiểu yêu cầu; báo lỗi `version-too-old` nếu cũ hơn. |
| Nhóm 1 | Phiên bản & Cấu hình | `\LPSetup` | Cấu hình tập trung (`on-error`, `locale`, `strict`). |
| Nhóm 1 | Phiên bản & Cấu hình | `\LPSetupPush` | Lưu snapshot cấu hình `\LPSetup` vào ngăn xếp. |
| Nhóm 1 | Phiên bản & Cấu hình | `\LPSetupPop` | Khôi phục cấu hình `\LPSetup` từ đỉnh ngăn xếp. |
| Nhóm 1 | Phạm vi & Workspace | `\LPClearWorkspace` | Xóa toàn bộ đối tượng đã đăng ký trong workspace hiện tại. |
| Nhóm 1 | Phạm vi & Workspace | `\LPScopeBegin` | Đánh dấu mốc bắt đầu phạm vi đối tượng cục bộ. |
| Nhóm 1 | Phạm vi & Workspace | `\LPScopeEnd` | Thu hồi các đối tượng được tạo từ `\LPScopeBegin` (và hỗ trợ môi trường `LPScope`). |
| Truy xuất giá trị | Kiểm tra chặt | `\LPValStrict` | Đọc `<id>.<prop>` có kiểm tra tồn tại đối tượng/trường theo `on-error`. |
| Đồ họa TikZ | Theme và tích hợp | `\LPThemeStyle` | Trả về chuỗi style TikZ đang hiệu lực cho phần tử (`vertex-style`, `line-style`, ...). |


Gói không đăng ký môi trường công khai. Môi trường tikzpicture thuộc TikZ.


<a id="sec-3-syntax-keys"></a>
<a id="keys"></a>
## 3. Quy ước Cú pháp & Hệ thống Khóa `l3keys`

<a id="key-families"></a>
### Các họ l3keys và bí danh

| Họ | Khóa cấp một | Nhánh có tên | Bí danh |
| --- | --- | --- | --- |
| `lpcompute/doc` | `id`, `style`, `highlight`, `sep`, `point`, `type`, `model`, `display`, `annotate`, `show-determinants` | `annotate=true`, `annotate=false`, `show-determinants=true`, `show-determinants=false` | Không có |
| `lpcompute/chemical` | `reaction`, `into`, `style` | Không có | Không có |
| `lpcompute/common` | `id`, `solve` | `solve=true`, `solve=false` | Không có |
| `lpcompute/system` | `eq`, `vars`, `param`, `method`, `show-steps`, `show-keys` | Không có | Không có |
| `lpcompute/ineq_system` | `ineq`, `vars`, `window`, `vertex-labels`, `explain` | Không có | Không có |
| `lpcompute/objective` | `expr`, `vars` | Không có | Không có |
| `lpcompute/matrix` | `entries`, `rows`, `cols`, `op`, `a`, `b`, `scalar`, `power`, `print` | Không có | Không có |
| `lpcompute/opt` | `region`, `obj`, `goal`, `domain`, `show-table` | Không có | Không có |
| `lpcompute/access` | `id`, `into`, `fmt` | `fmt=frac`, `fmt=dec`, `fmt=mixed` | Không có |



<a id="tikz-keys"></a>
### Bộ khóa riêng của TikZ

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| `id` | ID | Rỗng hoặc không đặt | Khi bỏ đối số vị trí | Đích nếu bỏ đối số vị trí. |
| `preset` | Tên preset | `sgk-vietnam` | Không | sgk-vietnam, exam-bw, modern-color hoặc beamer-slide. |
| `style` | Tên mẫu | Rỗng hoặc không đặt | Không | Mẫu đã lưu bằng LPTikzDefineStyle. |
| `window` | Hai khoảng hữu tỉ hoặc auto | `auto` | Không | Nhập {xmin:xmax,ymin:ymax}. |
| `window-padding` | Số không âm, phần trăm mỗi phía | `25` | Không | Nới khung tự tìm. |
| `width` | Kích thước TeX hoặc auto | `auto; 7.5cm nếu là hình riêng và cả hai kích thước auto` | Không | Chiều rộng hình. |
| `height` | Kích thước TeX hoặc auto | `auto` | Không | Chiều cao hình. |
| `max-width` | Độ dài dương hoặc `auto` | `\linewidth` | Không | Ngân sách ngang gồm phần chừa cho nhãn. |
| `max-height` | Độ dài dương hoặc `auto` | `.75\textheight` | Không | Ngân sách dọc gồm phần chừa cho nhãn. |
| `x-unit` | Độ dài dương hoặc `auto` | `auto` | Không | Chiều dài mong muốn cho một đơn vị dữ liệu trên trục ngang. |
| `y-unit` | Độ dài dương hoặc `auto` | `auto` | Không | Chiều dài mong muốn cho một đơn vị dữ liệu trên trục dọc. |
| `auto-origin` | Boolean | `false` | Không | Buộc lấy gốc vào phạm vi khi tự chọn khung từ các đỉnh. |
| `aspect-ratio` | equal, auto | `equal` | Không | equal giữ đơn vị hai trục. auto cho tỉ lệ độc lập nếu đủ kích thước. |
| `axes` | Boolean | `true` | Không | Vẽ hai trục nếu nằm trong khung. |
| `grid` | Boolean | `false` | Không | Vẽ lưới. |
| `tick-step` | auto, none, hoặc {dx,dy} | `auto` | Không | Bước vạch dương trên hai trục. |
| `stagger-ticks` | Boolean | `true` | Không | So le nhãn hữu tỉ khi hai vị trí gần nhau. |
| `caption` | LaTeX | Rỗng hoặc không đặt | Không | Chú thích cho hình riêng. |
| `align` | left, center, right | `left` | Không | Căn hình riêng. |
| `show-intercepts` | Boolean | `false` | Không | Đánh dấu giao điểm đơn lẻ của đường bờ và trục. |
| `exclude-mode` | full-hatch, band, complement, none | `full-hatch` | Không | Gạch từng nửa mặt phẳng, gạch dải, gạch phần bù một lần hoặc tắt gạch. |
| `hatch-width` | Kích thước dương | `3.5mm` | Không | Độ rộng vật lý của dải khi chọn `exclude-mode=band`. |
| `band-width` | Kích thước dương | Như `hatch-width` | Không | Bí danh tương thích. Hai khóa có giá trị khác nhau ở cùng cấp cấu hình sẽ báo lỗi. |
| `mode` | `exclude-hatch`, `feasible-fill`, `both` | `both` | Không | Chọn lớp gạch, lớp tô miền hoặc cả hai. |
| `boundary-mode` | `constraints`, `feasible` | `constraints` | Không | Vẽ các đường ràng buộc trong khung hoặc chỉ vẽ phần bờ do ràng buộc tạo ra. |
| `skip-axes-hatch` | Boolean | `true` | Không | Bỏ gạch riêng cho các điều kiện x≥0 hoặc y≥0. |
| `line-labels` | id, eq, none | `id` | Không | In tên đường, phương trình hoặc ẩn. |
| `show-vertices` | Boolean | `true` | Không | Hiện dấu điểm. |
| `vertex-labels` | name, coords, both, none | `name` | Không | Chọn nội dung nhãn đỉnh. |
| `show-projections` | Boolean | `true` | Không | Vẽ dóng tọa độ và ghi giá trị trên trục. |
| `export-coords` | Boolean | `true` | Không | Tạo tọa độ có tên khi vẽ miền. |
| `axis-style` | Danh sách tùy chọn TikZ, theo preset | `->,semithick,black` | Không | Trục và lưới |
| `grid-style` | Danh sách tùy chọn TikZ, theo preset | `gray!25,thin` | Không | Trục và lưới |
| `line-style` | Tùy chọn TikZ, theo preset hoặc theo loại đường | `thick,black` | Không | Nét đường thường, ngặt và đường thứ i |
| `strict-line-style` | Tùy chọn TikZ, theo preset hoặc theo loại đường | `thick,densely dashed,black` | Không | Nét đường thường, ngặt và đường thứ i |
| `hatch-style` | Tùy chọn TikZ, danh sách màu, theo preset | Rỗng hoặc không đặt | Không | Họa tiết và màu luân phiên |
| `hatch-colors` | Danh sách màu | `black!45,black!50,black!45,black!50` | Không | Màu gạch luân phiên. |
| `region-style` | Tùy chọn TikZ, theo preset | `fill=black!6` | Không | Vùng khả thi, giữ quy tắc biên mở và cạnh cắt khung |
| `vertex-style` | Tùy chọn TikZ, theo preset | `circle,draw=black,fill=black,inner sep=1.25pt` | Không | Điểm hoặc giao điểm và nhãn |
| `vertex-label-style` | Tùy chọn TikZ, theo preset | `font=\small,fill=white,fill opacity=.85,text opacity=1,inner sep=1.5pt` | Không | Điểm hoặc giao điểm và nhãn |
| `line-label-style` | Tùy chọn TikZ, theo preset | `font=\small,fill=white,fill opacity=.85,text opacity=1,inner sep=1.5pt` | Không | Nhãn đường, đường dóng và nhãn trục |
| `proj-style` | Tùy chọn TikZ, theo preset | `thin,densely dashed,gray` | Không | Nhãn đường, đường dóng và nhãn trục |
| `tick-label-style` | Tùy chọn TikZ, theo preset | `font=\scriptsize,inner sep=1pt,fill=white` | Không | Nhãn đường, đường dóng và nhãn trục |
| `intersection-label` | LaTeX | `M` | Không | Nhãn giao điểm duy nhất. |
| `eq` | Phương trình affine | Rỗng hoặc không đặt | Không | Xác định họ đường tham số. |
| `param` | Một chữ cái | `m` | Không | Tên tham số. |
| `vars` | Hai chữ cái | `x,y` | Không | Thứ tự trục. |
| `values` | Danh sách số hữu tỉ | Rỗng hoặc không đặt | Không | Các mẫu của tham số. |
| `show-pivot` | Boolean | `true` | Không | Chấm I khi họ đường có đúng một điểm chung. |
| `step` | k, 1..k, beamer | Rỗng hoặc không đặt | Không | Vẽ một điều kiện, giao tích lũy hoặc từng lớp Beamer. |
| `title` | LaTeX | Rỗng hoặc không đặt | Không | Chữ trong hình minh họa bước. |
| `show-gradient` | Boolean | `true` | Không | Vẽ hướng tăng của hàm. |
| `levels` | Danh sách | `0,max,min` | Không | Các mức hữu tỉ, max, min hoặc all-vertices. |
| `level-line-style` | Tùy chọn TikZ | `dashed,red!75!black,thick` | Không | Nét đường mức thông thường. |
| `optimal-line-style` | Tùy chọn TikZ | `very thick,red` | Không | Nét cực trị đạt được. |
| `highlight-optimal` | Boolean | `true` | Không | Nhấn vị trí hoặc cạnh tối ưu. |
| `label-values` | Boolean | `true` | Không | Ghi giá trị F trên đường mức. |
| `filter` | feasible, interior, boundary | `feasible` | Không | Lọc tất cả điểm khả thi, nội thất hoặc biên khả thi. |
| `point-style` | Tùy chọn TikZ | `circle,fill=blue!75!black,inner sep=1.2pt` | Không | Kiểu chấm điểm nguyên. |
| `show-coords` | Boolean | `false` | Không | Ghi tọa độ cạnh chấm nguyên. |
| `optimize-obj` | ID | Rỗng hoặc không đặt | Không | Hàm mục tiêu hoặc kết quả tối ưu cùng miền. |
| `count-into` | Macro | Rỗng hoặc không đặt | Không | Nhận số điểm được lọc. |
| `points` | Danh sách Name(x,y) | Rỗng hoặc không đặt | Không | Các điểm thử với tọa độ hữu tỉ. |
| `auto-verify` | Boolean | `true` | Không | Đánh dấu thỏa hay vi phạm hệ. |
| `pass-style` | Tùy chọn TikZ | `text=green!40!black` | Không | Nhãn điểm đạt. |
| `fail-style` | Tùy chọn TikZ | `text=red!75!black` | Không | Nhãn điểm vi phạm. |
| `prefix` | Tiền tố chữ | Rỗng hoặc không đặt | Không | Ghép trước nhãn tọa độ xuất. |
| `line-<i>-style` | Tùy chọn TikZ | Rỗng hoặc không đặt | Không | Thay toàn bộ nét đường thứ i, ưu tiên hơn nét thường và nét ngặt. |


> [!NOTE]
> Áp dụng preset, thiết lập chung, mẫu đặt tên rồi tùy chọn lần gọi. Tên preset được ưu tiên theo lần gọi, mẫu đặt tên, thiết lập chung, sau cùng sgk-vietnam. Mỗi lệnh dùng các khóa có ý nghĩa đối với lớp của mình. Boolean TikZ nhận true và false. Dạng khóa trần, chẳng hạn grid, tương đương grid=true.

| Preset | Hình thức |
| --- | --- |
| sgk-vietnam | Đường đen, gạch từng nửa mặt phẳng, nhãn nền trắng. |
| exam-bw | Đen trắng và gạch phần bù một lần. |
| modern-color | Tô xanh nhạt và gạch dải. |
| beamer-slide | Tăng cỡ nhãn, nét và điểm. |



#### Tra nhanh lựa chọn theo tác vụ

| Khóa hoặc nhóm khóa | Giá trị có ý nghĩa |
| --- | --- |
| solve | true, false |
| vars hệ | auto hoặc danh sách biến |
| method | gauss, cramer, inverse |
| show-steps / explain / show-table | true kích hoạt; false hoặc bỏ qua không in |
| show-keys | 580, 880 kích hoạt; none hoặc bỏ qua không in |
| op | add, sub, mul, smul, power, transpose, det, inv, rank, trace |
| print | none, pmatrix, bmatrix, vmatrix |
| goal | max, min, both |
| domain | real, integer |
| fmt | frac, dec, mixed |
| style miền | textbook, compact |
| style bảng đỉnh | standard, compact |
| highlight | both, max, min, none |
| sep | semicolon, comma |
| style Gauss | augmented, system |
| style biện luận | textbook, cases |
| type ma trận | pmatrix, bmatrix, vmatrix, Vmatrix |
| annotate / show-determinants | true, false |
| model | 580, 880 |
| display | boxed, inline |
| style hóa học | equation, system |
| preset | sgk-vietnam, exam-bw, modern-color, beamer-slide |
| aspect-ratio | equal, auto |
| align | left, center, right |
| exclude-mode | full-hatch, band, complement, none |
| mode | exclude-hatch, feasible-fill, both |
| boundary-mode | constraints, feasible |
| line-labels | id, eq, none |
| vertex-labels TikZ | name, coords, both, none |
| step | k, 1..k, beamer |
| levels | số hữu tỉ, max, min, all-vertices |
| filter | feasible, interior, boundary |
| window / tick-step | auto hoặc hai khoảng trục / auto, none hoặc hai bước trục |
| Boolean TikZ | true, false; dạng khóa trần được đọc là true |



<a id="sec-4-commands"></a>
<a id="dictionary"></a>
<a id="examples"></a>
## 4. Đặc tả Chi tiết Theo Nhóm Lệnh & Ví dụ (MWE)

<a id="compute"></a>
### Khai báo và giải

<a id="linear"></a>
#### Hệ phương trình

<a id="lpsystem"></a>
##### `\LPSystem`

**Mục đích.** Khai báo và giải hệ tuyến tính theo biến đã chọn, hoặc biện luận hệ hai ẩn theo một tham số.

**Cú pháp.**

```latex
\LPSystem{id}[khóa=giá_trị]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| id | ID | Đối số vị trí | Nếu bỏ đối số vị trí | Chọn một đích duy nhất. |
| `eq` | Danh sách phương trình | Bắt buộc | Có | Phân cách bằng dấu phẩy. |
| `vars` | Danh sách biến hoặc auto | auto | Không | Lấy thứ tự xuất hiện nếu tự nhận diện, loại ký hiệu param. |
| `param` | Ký hiệu đơn | — | Không | Kích hoạt biện luận hệ 2×2 có hệ số và vế phải affine theo tham số. |
| `method` | gauss / cramer / inverse | gauss | Không | Chọn cách giải hệ số hữu tỉ. Cramer và nghịch đảo yêu cầu hệ vuông khả nghịch. Khi có param, dùng bộ biện luận và từ chối method tường minh. |
| `show-steps` | Boolean | false | Không | In vết biến đổi hàng, yêu cầu hệ số hữu tỉ và phương pháp Gauss. |
| `show-keys` | 580 / 880 / none | none | Không | In hướng dẫn nhập trên máy tương ứng khi kích thước hệ được hỗ trợ. |
| `solve` | Boolean | true | Không | Xử lý ngay hoặc trì hoãn đến LPSolve. |


**Đầu ra.** Đọc các trường trong [lược đồ tương ứng](#dot-system).

> [!NOTE]
> Dùng phương trình affine với biến một chữ cái. Hệ số có thể nhập gọn như 2x, viết tường minh như 2*x hoặc dùng (3/2)*x. Với param=m, dạng (m-1)*x có hệ số affine theo m. Hạng tử như x*y hoặc x^2 nằm ngoài cú pháp của bộ giải.

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX\usepackage[T5]{fontenc}\fi
\usepackage{lpcompute}
\begin{document}
\LPSystem{he}[eq={2*x+y=4,x-y=-1}]
\LPSystem{he_m}[param=m,eq={m*x+y=m+1,x+m*y=2}]
Nghiệm của hệ số: $\LPPrint{he.x}$, $\LPPrint{he.y}$.
\end{document}
```

**Kết quả trên PDF.** In hai nghiệm $1$ và $2$. Kết quả biện luận của `he_m` dùng được ngay qua lệnh in biện luận.

<a id="lpsolve"></a>
##### `\LPSolve`

**Mục đích.** Xử lý đối tượng đã khai báo bằng cấu hình lưu tại thời điểm khai báo.

**Cú pháp.**

```latex
\LPSolve{id}
```

Không nhận khóa.

**Đầu ra.** Công bố kết quả vào ID đã khai báo. Lần gọi tiếp theo trên đối tượng đã giải không in lại.

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX\usepackage[T5]{fontenc}\fi
\usepackage{lpcompute}
\begin{document}
\LPSystem{tre}[eq={x+y=3,x-y=1},solve=false]
\LPSolve{tre}
Nghiệm: $(\LPPrint{tre.x};\LPPrint{tre.y})$.
\end{document}
```

**Kết quả trên PDF.** In nghiệm $(2;1)$ sau khi lệnh giải chạy.

<a id="optimize"></a>
#### Miền và tối ưu

<a id="lpineqsystem"></a>
##### `\LPIneqSystem`

**Mục đích.** Khai báo hệ bất phương trình hai ẩn và xác định miền nghiệm thực.

**Cú pháp.**

```latex
\LPIneqSystem{id}[khóa=giá_trị]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| id | ID | Đối số vị trí | Nếu bỏ đối số vị trí | Chọn một đích duy nhất. |
| `ineq` | Danh sách bất phương trình | Bắt buộc | Có | Dùng <=, >=, < hoặc >. |
| `vars` | Hai biến | {x,y} | Không | Đặt tên hai trục và thứ tự hệ số. |
| `window` | auto hoặc {xmin:xmax,ymin:ymax} | auto | Không | Khung hiển thị gợi ý, độc lập với tập nghiệm. |
| `vertex-labels` | auto hoặc danh sách nhãn | auto | Không | Gán O cho gốc nếu là đỉnh, rồi A, B, C… theo thứ tự đỉnh. |
| `explain` | Boolean | false | Không | In lời giải thử điểm sau khi xử lý. |
| `solve` | Boolean | true | Không | Xử lý ngay hoặc trì hoãn đến LPSolve. |


**Đầu ra.** Đọc các trường trong [lược đồ tương ứng](#dot-region).

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX\usepackage[T5]{fontenc}\fi
\usepackage{lpcompute}
\begin{document}
\LPIneqSystem{mien}[ineq={x+2*y<=10,2*x+y<=8,x>=0,y>=0}]
\LPPrintVertexList{mien}
Diện tích: $\LPPrint{mien.area}$.
\end{document}
```

**Kết quả trên PDF.** In bốn đỉnh của miền và diện tích $13$.

<a id="lpobjective"></a>
##### `\LPObjective`

**Mục đích.** Khai báo hàm mục tiêu affine dùng lại trên nhiều miền.

**Cú pháp.**

```latex
\LPObjective{id}[khóa=giá_trị]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| id | ID | Đối số vị trí | Nếu bỏ đối số vị trí | Chọn một đích duy nhất. |
| `expr` | Biểu thức affine | Bắt buộc | Có | Nhập biểu thức ax+by+c, dùng dấu * giữa các thừa số nếu cần. |
| `vars` | Hai biến | {x,y} | Không | Cần trùng thứ tự với biến của miền khi tối ưu. |
| `solve` | Boolean | true | Không | Xử lý ngay hoặc trì hoãn đến LPSolve. |


**Đầu ra.** Đọc các trường trong [lược đồ tương ứng](#dot-objective).

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX\usepackage[T5]{fontenc}\fi
\usepackage{lpcompute}
\begin{document}
\LPObjective{f}[expr={40*x+30*y}]
Hệ số của $x$: $\LPPrint{f.coeff.x}$.
Hệ số của $y$: $\LPPrint{f.coeff.y}$.
\end{document}
```

**Kết quả trên PDF.** In các hệ số $40$ và $30$. Hàm đã được chuẩn hóa để dùng trong bài toán tối ưu.

<a id="lpoptimize"></a>
##### `\LPOptimize`

**Mục đích.** Tìm cực trị của một hàm mục tiêu trên miền đã phân tích.

**Cú pháp.**

```latex
\LPOptimize{id}[khóa=giá_trị]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| id | ID | Đối số vị trí | Nếu bỏ đối số vị trí | Chọn một đích duy nhất. |
| `region` | ID miền | Bắt buộc | Có | Miền đã được xử lý bằng LPIneqSystem. |
| `obj` | ID hàm hoặc biểu thức | Bắt buộc | Có | Dùng obj=f với đối tượng đã có, obj={40*x+30*y} với biểu thức trực tiếp. Bộ đọc giữ thông tin ngoặc của giá trị để phân biệt obj={x} với ID x. |
| `goal` | max / min / both | both | Không | Chọn phía tối ưu cần tính. |
| `domain` | real / integer | real | Không | Tối ưu trên tập thực hoặc dò điểm nguyên trong miền bị chặn. |
| `show-table` | Boolean | false | Không | In bảng giá trị tại đỉnh khi có đỉnh hữu hạn, kể cả đỉnh mở được chú thích. |


> [!WARNING]
> obj=f đọc một ID; obj={x} phân tích biểu thức trực tiếp. Tối ưu nguyên yêu cầu miền bị chặn.

**Đầu ra.** Đọc các trường trong [lược đồ tương ứng](#dot-opt).

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{lpcompute}
\begin{document}
\LPIneqSystem{mienOpt}[ineq={x+2*y<=10,2*x+y<=8,x>=0,y>=0}]
\LPObjective{fOpt}[expr={40*x+30*y}]
\LPOptimize{opt}[region=mienOpt,obj=fOpt,goal=both]
\[ F_{\max}=\LPPrint{opt.max},\quad F_{\min}=\LPPrint{opt.min}. \]
\end{document}
```

**Kết quả trên PDF.** In cực đại $200$ tại $(2;4)$ và cực tiểu $0$ tại $(0;0)$.

<a id="matrix"></a>
#### Ma trận

<a id="lpmatrix"></a>
##### `\LPMatrix`

**Mục đích.** Khai báo ma trận hữu tỉ hoặc tạo kết quả từ một phép toán ma trận.

**Cú pháp.**

```latex
\LPMatrix{id}[khóa=giá_trị]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| id | ID | Đối số vị trí | Nếu bỏ đối số vị trí | Chọn một đích duy nhất. |
| `entries` | Chuỗi ma trận | Bắt buộc khi nhập trực tiếp | Theo phép toán | Dấu phẩy phân cách cột, chấm phẩy phân cách hàng. Các hàng phải dài bằng nhau. |
| `rows`, `cols` | Số nguyên dương | Suy từ entries | Không | Nếu truyền, kiểm tra kích thước nhập. |
| `op` | Một trong 10 phép, xem bảng dưới | — | Theo phép toán | Dùng đúng một trong entries và op. |
| `a`, `b` | ID ma trận | Theo op | Không | a bắt buộc với mọi phép, b bắt buộc với add, sub và mul. |
| `scalar` | Số hữu tỉ | 1 | Không | Hệ số của smul. |
| `power` | Số nguyên không âm | 1 | Không | Số mũ của power. |
| `print` | none / pmatrix / bmatrix / vmatrix | none | Không | In ma trận theo kiểu đã chọn. Với kết quả vô hướng, dùng LPPrint và thuộc tính value. |
| `solve` | Boolean | true | Không | Xử lý ngay hoặc trì hoãn đến LPSolve. |


| op | Điều kiện và kết quả |
| --- | --- |
| add, sub | a và b cùng kích thước; A±B. |
| mul | Số cột a bằng số hàng b; AB. |
| smul | Nhân a với scalar. |
| power | a vuông, mũ nguyên không âm; mũ 0 trả ma trận đơn vị. |
| transpose | Đổi hàng và cột. |
| det, trace | a vuông; ghi value. |
| rank | Ghi hạng trong value. |
| inv | a vuông khả nghịch. |


**Đầu ra.** Đọc các trường trong [lược đồ tương ứng](#dot-matrix).

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{lpcompute}
\begin{document}
\LPMatrix{A}[entries={1,2;3,4}]
\LPMatrix{AI}[op=inv,a=A]
\LPMatrix{D}[op=det,a=A]
\[ A^{-1}=\LPPrintMatrix{AI},\quad \det A=\LPPrint{D.value}. \]
\end{document}
```

**Kết quả trên PDF.** In nghịch đảo có hàng thứ hai $(3/2;-1/2)$ và định thức $-2$.




<a id="mwes"></a>
### Ba tài liệu biên dịch độc lập

#### Tối ưu trên miền và chồng lớp

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX\usepackage[T5]{fontenc}\fi
\usepackage{lpcompute}

\begin{document}
\LPIneqSystem{mien}[ineq={x+2*y<=10,2*x+y<=8,x>=0,y>=0}]
\LPObjective{f}[expr={40*x+30*y}]
\LPOptimize{loi}[region=mien,obj=f,goal=both]

\LPExplainRegionSteps{mien}
\LPPrintVertexTable{loi}[highlight=max]
\[
  F_{\max}=\LPPrint{loi.max},\qquad S=\LPPrint{mien.area}.
\]

\begin{center}
\begin{tikzpicture}
  \LinAlgDrawRegion{mien}[preset=exam-bw,width=8cm,
    vertex-labels=name,show-projections=false]
  \LinAlgDrawLattice{mien}[point-style={circle,fill=black,inner sep=0.9pt},
    count-into=\DiemNguyen]
  \LinAlgDrawObjective{loi}[levels={max},show-gradient=false,
    optimal-line-style={thick,dashed,black}]
  \draw[densely dotted] (O)--(B);
  \typeout{T21-LP=\LPVal{mien.area},\LPVal{loi.max},\DiemNguyen}
\end{tikzpicture}
\end{center}
\end{document}
```

Diện tích 13, cực đại 200 tại B(2;4) và 20 điểm nguyên.

#### Nghiệm hệ số và biện luận

```latex
\documentclass{article}
\usepackage{lpcompute}

\begin{document}
\LPSystem{he}[eq={2*x+y=4,x-y=-1},solve=false]
\LPSolve{he}
\LPPrintGaussSteps{he}[style=augmented]
\LPCasioSystemKeys{he}[model=580]
\LinAlgDrawSystem{he}[width=6.5cm,align=center,caption={$M(1;2)$}]

\LPSystem{he_m}[param=m,eq={m*x+y=m+1,x+m*y=2}]
\LPPrintParamDiscussion{he_m}[show-determinants=true]
\typeout{T21-HE=\LPVal{he.x},\LPVal{he.y},\LPVal{he_m.exception.1.status},\LPVal{he_m.exception.2.status}}
\end{document}
```

Hệ số cho (1;2). Hệ tham số vô nghiệm tại m=-1 và vô số nghiệm tại m=1.

#### Tích và nghịch đảo ma trận

```latex
\documentclass{article}
\usepackage{lpcompute}

\begin{document}
\LPMatrix{A}[entries={1,2;3,4}]
\LPMatrix{B}[entries={2,-1;0,3}]
\LPMatrix{C}[op=mul,a=A,b=B,solve=false]
\LPSolve{C}
\LPMatrix{AI}[op=inv,a=A]
\LPMatrix{D}[op=det,a=A]
\[
  AB=\LPPrintMatrix{C},\qquad
  A^{-1}=\LPPrintMatrix{AI},\qquad
  \det A=\LPPrint{D.value}.
\]
\typeout{T21-MAT=\LPVal{C.cell.1.1},\LPVal{C.cell.1.2},\LPVal{C.cell.2.1},\LPVal{C.cell.2.2},\LPVal{AI.cell.2.1},\LPVal{D.value}}
\end{document}
```

Hai hàng của tích là (2;5), (6;9). Định thức của A bằng −2.




<a id="sec-5-access"></a>
<a id="dot"></a>
## 5. Hợp đồng Truy xuất Dữ liệu (`Val` · `Print` · `Get`)

<a id="read"></a>
### Truy xuất

<a id="values"></a>
#### Giá trị và định dạng

<a id="lpval"></a>
##### `\LPVal`

**Mục đích.** Đọc giá trị máy theo đường dẫn thuộc tính bằng một phép mở rộng TeX.

**Cú pháp.**

```latex
\LPVal{id.prop}
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| id | Đường dẫn ID.trường | Đối số vị trí | Nếu bỏ đối số vị trí | Chọn một đích duy nhất. |


**Đầu ra.** Chuỗi thô; trường thiếu hoặc chưa có kết quả cho chuỗi rỗng.

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{lpcompute}
\begin{document}
\LPSystem{raw}[eq={2*x=5}]
\edef\RawX{\LPVal{raw.x}}
\texttt{\RawX}
\end{document}
```

**Kết quả trên PDF.** In chuỗi thô `5/2`.

<a id="lpprint"></a>
##### `\LPPrint`

**Mục đích.** Định dạng một thuộc tính để đưa vào văn bản hoặc công thức.

**Cú pháp.**

```latex
\LPPrint{id.prop}
\LPPrint{id.prop}[dec]
\LPPrint{id.prop}[fmt=dec]
\LPPrint[fmt=dec,id=id.prop]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| id | Đường dẫn ID.trường | Đối số vị trí | Nếu bỏ đối số vị trí | Chọn một đích duy nhất. |
| `fmt` | frac / dec / mixed | frac | Không | Tùy chọn đứng trước đường dẫn. frac in phân số, dec dùng dấu phẩy và tối đa 6 chữ số thập phân, mixed in hỗn số. Định dạng số áp dụng theo kiểu dữ liệu. |


Ba giá trị hợp lệ cho fmt là frac, dec và mixed. Ví dụ cú pháp dùng dec cho cả hai cách đặt khóa.

**Đầu ra.** In giá trị đã có; báo lỗi khi đường dẫn không hợp lệ hoặc kết quả chưa có.

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{lpcompute}
\begin{document}
\LPSystem{fmt}[eq={2*x=5}]
\[
  \LPPrint{fmt.x},\quad\LPPrint{fmt.x}[dec],\quad\LPPrint{fmt.x}[mixed]
\]
\end{document}
```

**Kết quả trên PDF.** In $\frac52$, $2{,}5$ và $2\frac12$.

<a id="lpget"></a>
##### `\LPGet`

**Mục đích.** Gán giá trị thô của thuộc tính vào một macro trong phạm vi nhóm hiện hành.

**Cú pháp.**

```latex
\LPGet{id.prop}[into=\macro]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| id | Đường dẫn ID.trường | Đối số vị trí | Nếu bỏ đối số vị trí | Chọn một đích duy nhất. |
| `into` | Tên một control sequence | Bắt buộc | Có | Gán giá trị đã mở rộng. Cho phép thay giá trị macro đích, không phát sinh chữ trên trang. |


**Đầu ra.** Gán cục bộ; giữ macro đích khi đọc lỗi.

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{lpcompute}
\begin{document}
\LPMatrix{grab}[entries={1/3,2;3,4}]
\texttt{\FirstCell}
\end{document}
```

**Kết quả trên PDF.** In `1/3` từ macro `\FirstCell`.




<a id="dot-tables"></a>
### Bảng tra theo đối tượng

Đọc sau tiền tố ID. Ví dụ mien.vertex.2.x. Chỉ số bắt đầu từ 1. <var> là tên biến; <name> là tên đỉnh.

<a id="dot-system"></a>
#### Hệ phương trình

| Trường sau ID | Ý nghĩa | Khi có |
| --- | --- | --- |
| `count, dim` | Số hàng; cặp (hàng;số ẩn). | Khai báo |
| `eq.i` | Phương trình thứ i theo dữ liệu nhập. | Khai báo |
| `eq.i.rel, eq.i.normalized-rel` | Quan hệ gốc và quan hệ chuẩn; đều là = với hệ thông thường. | Khai báo |
| `eq.i.coeff.<var>, eq.i.const` | Hệ số ở vế trái và số ở vế phải. | Khai báo |
| `eq.i.coeff.<var>.param, eq.i.const.param` | Hệ số của tham số; trường có thể vắng nếu không phát sinh. | Có tham số |
| `rank, rank.augmented, steps` | Hạng A, hạng [A\|b] và vết biến đổi hàng dạng bản ghi. | Đã giải hệ số |
| `status` | unique, infinite, none hoặc parametric. | Đã giải |
| `<var>` | Nghiệm theo tên biến. | unique |
| `solution.<var>.free` | true nếu biến là biến tự do. | infinite |
| `solution.<var>.const, solution.<var>.coeff.<free>` | Hằng và hệ số của biến tự do trong biểu diễn biến trụ. | infinite |
| `det_D, det_Dx, det_Dy` | Đa thức định thức dưới dạng toán LaTeX. | parametric |
| `det_D.coefficients, det_Dx.coefficients, det_Dy.coefficients` | Ba hệ số theo thứ tự hằng, tuyến tính, bậc hai, ở dạng hữu tỉ có cấu trúc. | parametric |
| `generic.status, generic.x, generic.y` | Trạng thái ngoài các ngoại lệ; hai phân thức chỉ có khi nghiệm tổng quát duy nhất. x và y là vị trí thứ nhất và thứ hai. | parametric |
| `exception.count, exception.i.value, exception.i.exact` | Số ngoại lệ; giá trị hiển thị và bản ghi chính xác của ngoại lệ i. | parametric |
| `exception.i.status, exception.i.rank, exception.i.rank.augmented` | Trạng thái và hạng tại ngoại lệ. | parametric |


<a id="dot-region"></a>
#### Miền bất phương trình

| Trường sau ID | Ý nghĩa | Khi có |
| --- | --- | --- |
| `count, dim, item.i` | Số bất phương trình, cặp (hàng;2) và biểu thức gốc. | Khai báo |
| `item.i.line, item.i.rel, item.i.normalized-rel` | Phương trình bờ, dấu gốc và dấu chuẩn < hoặc <=. | Khai báo |
| `item.i.coeff.<var>, item.i.const` | Hệ số và vế phải sau chuẩn hóa. | Khai báo |
| `is_empty, is_bounded, vertex_count` | Cờ rỗng, bị chặn và số đỉnh hữu hạn của bao đóng. | Đã giải |
| `vertex.i, vertex.i.x, vertex.i.y, vertex.i.name, vertex.i.included` | Cặp tọa độ, hai thành phần, tên và cờ thuộc miền gốc. | Có đỉnh i |
| `recession.count, recession.full-plane, recession.i.x, recession.i.y` | Số hướng lùi lưu được; cờ toàn mặt phẳng khi có; thành phần hướng i. | Đã giải, tùy miền |
| `area, lattice_count` | Diện tích bao đóng và số điểm nguyên thuộc miền gốc. Miền rỗng trả 0. | Miền bị chặn |


<a id="dot-objective"></a>
#### Hàm mục tiêu

| Trường sau ID | Ý nghĩa | Khi có |
| --- | --- | --- |
| `expr, coeff.<var>, coeff.x, coeff.y, const` | Biểu thức nhập, hệ số theo tên và theo thứ tự hai trục, hằng số. Hai khóa vị trí x/y có ưu tiên khi trùng tên. | Khai báo |


<a id="dot-opt"></a>
#### Kết quả tối ưu

| Trường sau ID | Ý nghĩa | Khi có |
| --- | --- | --- |
| `max_status, min_status` | attained, unattained, unbounded, infeasible theo phía được yêu cầu. | Đã giải |
| `max, min, max_point, min_point, max_x, max_y, min_x, min_y` | Giá trị đạt được, điểm đại diện và các thành phần. | attained |
| `sup, inf` | Cận hữu hạn theo phía tối ưu thực. | attained hoặc unattained trong miền thực |
| `max_vertex_name, min_vertex_name` | Tên đỉnh đại diện được chọn, nếu có. | Tối ưu thực đạt tại đỉnh |
| `val_at.<name>` | Giá trị hàm tại đỉnh của bao đóng, kể cả đỉnh mở. | Có đỉnh và bài toán đã giải |


<a id="dot-matrix"></a>
#### Ma trận và kết quả vô hướng

| Trường sau ID | Ý nghĩa | Khi có |
| --- | --- | --- |
| `rows, cols, cell.i.j` | Kích thước và ô; chỉ số từ 1. | Ma trận nhập trực tiếp hoặc kết quả đã giải |
| `rank, det, trace` | Hạng; định thức và vết chỉ có khi ma trận vuông. | Ma trận đã giải |
| `value` | Giá trị của kết quả det, rank hoặc trace. | Kết quả vô hướng đã giải |


<a id="dot-chem"></a>
#### Cân bằng hóa học có into

| Trường sau ID | Ý nghĩa | Khi có |
| --- | --- | --- |
| `reaction, coefficient.i` | Công thức cân bằng dạng toán LaTeX và hệ số nguyên dương của chất thứ i, trái trước phải sau. | Cân bằng thành công |
| `count, dim, eq.i, eq.i.const, eq.i.coeff.<var>, rank, rank.augmented, steps, status, solution.<var>.free, solution.<var>.const, solution.<var>.coeff.<free>` | Hệ bảo toàn và kết quả khử; biến được tạo theo vị trí chất. | Cân bằng thành công |


<a id="dot-options"></a>
#### Bản ghi cấu hình và kiểu hiển thị

| Trường sau ID | Ý nghĩa | Khi có |
| --- | --- | --- |
| `option.vars, option.param` | Thứ tự biến và tên tham số khi loại đối tượng lưu các trường này. | Tùy đối tượng |
| `option.method, option.show-steps, option.show-keys` | Tùy chọn đã truyền cho hệ. | Khi có khóa |
| `option.window, option.vertex-labels, option.explain` | Tùy chọn đã truyền cho miền. | Khi có khóa |
| `option.op, option.a, option.b, option.scalar, option.power, option.print` | Tùy chọn đã truyền cho ma trận. | Khi có khóa |
| `option.region, option.obj, option.obj-braced, option.goal, option.domain, option.show-table` | Tùy chọn tối ưu và cờ nhận biết biểu thức trực tiếp. | Tùy khóa; cờ được tạo khi khai báo |
| `meta.<prop>` | Nhãn rat, point, tex, math-input, bool, status hoặc text cho trường dữ liệu đã ghi. | Trừ trường option và meta |





<a id="sec-6-drivers"></a>
## 6. Tầng Trình bày, Khảo thí & Đồ họa (`drivers/`)

### Tách tầng Trình bày & Đồ họa (`drivers/`)

- `drivers/lpcompute-pedagogy.code.tex` (8 lệnh): `\LPPrintMatrix`, `\LPPrintVertexList`, `\LPPrintVertexTable`, `\LPExplainRegionSteps`, `\LPPrintGaussSteps`, `\LPPrintParamDiscussion`, `\LPCasioSystemKeys`, `\LPBalanceChemEq`.
- `drivers/lpcompute-tikz.code.tex` (13 lệnh): `\LPTikzSet`, `\LPTikzDefineStyle`, `\LinAlgDrawRegion`, `\LinAlgExportCoords`, `\LinAlgDrawSystem`, `\LinAlgDrawParamLine`, `\LinAlgTestPoint`, `\LinAlgDrawStep`, `\LinAlgDrawObjective`, `\LinAlgDrawLattice`, `\LPTheme`, `\LPDefineTheme`, `\LPTikzCornellSetup`.


<a id="teach"></a>
### Trình bày và ứng dụng

<a id="region-view"></a>
#### Miền và đỉnh

<a id="lpexplainregionsteps"></a>
##### `\LPExplainRegionSteps`

**Mục đích.** In ba bước xác định miền nghiệm bằng đường bờ và điểm thử.

**Cú pháp.**

```latex
\LPExplainRegionSteps{id}[khóa=giá_trị]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| id | ID | Đối số vị trí | Nếu bỏ đối số vị trí | Chọn một đích duy nhất. |
| `point` | auto hoặc {x,y} | auto | Không | Thử O trước, rồi tìm điểm ngoài mỗi đường bờ. Nếu điểm chỉ định nằm trên một bờ, dùng điểm thay thế cho bờ đó và ghi rõ trong lời giải. |
| `style` | textbook / compact | textbook | Không | In thành ba bước hoặc rút gọn trong một khối. |


**Đầu ra.** Không tạo ID toán học; kết xuất hoặc cấu hình theo mục đích.

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{lpcompute}
\begin{document}
\LPIneqSystem{buoc}[ineq={x+y<=4,x>=0,y>=0}]
\LPExplainRegionSteps{buoc}[point={1,1},style=textbook]
\LPPrintVertexList{buoc}
\end{document}
```

**Kết quả trên PDF.** In các đường bờ, phép thử $(1;1)$ và kết luận miền tam giác kể cả biên.

<a id="lpprintvertexlist"></a>
##### `\LPPrintVertexList`

**Mục đích.** In danh sách các đỉnh hữu hạn của miền theo thứ tự ổn định.

**Cú pháp.**

```latex
\LPPrintVertexList{id}[khóa=giá_trị]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| id | ID | Đối số vị trí | Nếu bỏ đối số vị trí | Chọn một đích duy nhất. |
| `sep` | semicolon / comma | semicolon | Không | Chọn dấu phân cách hai tọa độ trong mỗi cặp. Các đỉnh phân cách bằng dấu phẩy, đỉnh mở có ký hiệu phân biệt. |


**Đầu ra.** Không tạo ID toán học; kết xuất hoặc cấu hình theo mục đích.

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX\usepackage[T5]{fontenc}\fi
\usepackage{lpcompute}
\begin{document}
\LPIneqSystem{ds}[ineq={x+y<=3,x>=0,y>=0}]
\noindent Các đỉnh:\quad
\LPPrintVertexList{ds}[sep=semicolon]
\end{document}
```

**Kết quả trên PDF.** In các đỉnh $O(0;0)$, $A(3;0)$ và $B(0;3)$.

<a id="lpprintvertextable"></a>
##### `\LPPrintVertexTable`

**Mục đích.** In bảng đỉnh và giá trị của hàm mục tiêu tại từng đỉnh.

**Cú pháp.**

```latex
\LPPrintVertexTable{id}[khóa=giá_trị]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| id | ID | Đối số vị trí | Nếu bỏ đối số vị trí | Chọn một đích duy nhất. |
| `style` | standard / compact | standard | Không | Bảng đủ tên, tọa độ và giá trị hoặc bảng rút gọn. |
| `highlight` | both / max / min / none | both | Không | Nhấn các đỉnh đạt cực trị đã tính. Cột giá trị ở đỉnh mở là giá trị giới hạn. Với tối ưu nguyên, bảng đỉnh chỉ dùng để đối chiếu. |


**Đầu ra.** Không tạo ID toán học; kết xuất hoặc cấu hình theo mục đích.

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{lpcompute}
\begin{document}
\LPIneqSystem{bang}[ineq={x+y<=4,x>=0,y>=0}]
\LPOptimize{kqBang}[region=bang,obj={2*x+y},goal=max]
\LPPrintVertexTable{kqBang}[highlight=max]
\end{document}
```

**Kết quả trên PDF.** In ba hàng đỉnh có giá trị $0,4,8$ và nhấn hàng $(4;0)$.

<a id="system-view"></a>
#### Gauss, biện luận và ma trận

<a id="lpprintgausssteps"></a>
##### `\LPPrintGaussSteps`

**Mục đích.** In vết biến đổi hàng của hệ đã giải bằng Gauss.

**Cú pháp.**

```latex
\LPPrintGaussSteps{id}[khóa=giá_trị]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| id | ID | Đối số vị trí | Nếu bỏ đối số vị trí | Chọn một đích duy nhất. |
| `style` | augmented / system | augmented | Không | Hiển thị lần lượt dưới dạng ma trận bổ sung hoặc hệ phương trình. |
| `annotate` | Boolean | true | Không | Ghi thao tác đổi hàng, nhân hàng hoặc cộng bội hàng. |


**Đầu ra.** Không tạo ID toán học; kết xuất hoặc cấu hình theo mục đích.

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{lpcompute}
\begin{document}
\LPSystem{gauss}[eq={2*x+y=4,x-y=-1}]
\LPPrintGaussSteps{gauss}[style=augmented,annotate=true]
\[ x=\LPPrint{gauss.x},\quad y=\LPPrint{gauss.y}. \]
\end{document}
```

**Kết quả trên PDF.** In chuỗi ma trận bổ sung có chú giải và kết thúc tại nghiệm $(1;2)$.

<a id="lpprintparamdiscussion"></a>
##### `\LPPrintParamDiscussion`

**Mục đích.** In các trường hợp nghiệm của hệ đã biện luận theo tham số.

**Cú pháp.**

```latex
\LPPrintParamDiscussion{id}[khóa=giá_trị]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| id | ID | Đối số vị trí | Nếu bỏ đối số vị trí | Chọn một đích duy nhất. |
| `style` | textbook / cases | textbook | Không | Lời giải theo đoạn hoặc bảng phân trường hợp. |
| `show-determinants` | Boolean | true | Không | Hiện D, Dx và Dy trước phần phân nhánh. |


**Đầu ra.** Không tạo ID toán học; kết xuất hoặc cấu hình theo mục đích.

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{lpcompute}
\begin{document}
\LPSystem{thamso}[param=m,
  eq={m*x+y=m+1,x+m*y=2}]
\LPPrintParamDiscussion{thamso}[style=cases]
\end{document}
```

**Kết quả trên PDF.** In nhánh nghiệm duy nhất khi $m\ne\pm1$, vô số nghiệm khi $m=1$, vô nghiệm khi $m=-1$.

<a id="lpprintmatrix"></a>
##### `\LPPrintMatrix`

**Mục đích.** Định dạng ma trận hữu tỉ để chèn vào công thức.

**Cú pháp.**

```latex
\LPPrintMatrix{id}[khóa=giá_trị]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| id | ID | Đối số vị trí | Nếu bỏ đối số vị trí | Chọn một đích duy nhất. |
| `type` | pmatrix / bmatrix / vmatrix / Vmatrix | pmatrix | Không | Chọn ngoặc tròn, ngoặc vuông, một vạch hoặc hai vạch. Dùng được trong chế độ toán, tự vào toán nếu cần. Kiểu vmatrix chỉ đổi dấu bao. |


**Đầu ra.** Không tạo ID toán học; kết xuất hoặc cấu hình theo mục đích.

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{lpcompute}
\begin{document}
\LPMatrix{pm}[entries={1/2,2;3,-4/5}]
\[
  \LPPrintMatrix{pm}[type=bmatrix]
\]
\end{document}
```

**Kết quả trên PDF.** In ma trận ngoặc vuông với hai phân số tối giản.

<a id="applied"></a>
#### Máy tính và hóa học

<a id="lpcasiosystemkeys"></a>
##### `\LPCasioSystemKeys`

**Mục đích.** In hướng dẫn nhập hệ hữu tỉ vào chế độ phương trình đồng thời trên máy CASIO.

**Cú pháp.**

```latex
\LPCasioSystemKeys{id}[khóa=giá_trị]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| id | ID | Đối số vị trí | Nếu bỏ đối số vị trí | Chọn một đích duy nhất. |
| `model` | 580 / 880 | 580 | Không | Chọn fx-580VN X hoặc fx-880BTG. Chỉ chấp nhận hệ vuông số hữu tỉ có số ẩn mà mẫu máy hỗ trợ. |
| `display` | boxed / inline | boxed | Không | Trình bày thành khối hoặc chuỗi phím trong dòng. |


**Đầu ra.** Không tạo ID toán học; kết xuất hoặc cấu hình theo mục đích.

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX\usepackage[T5]{fontenc}\fi
\usepackage{lpcompute}
\begin{document}
\LPSystem{phim}[eq={2*x+y=4,x-y=-1},vars={x,y}]
\noindent Nhập hệ hai ẩn:
\LPCasioSystemKeys{phim}[model=580,display=boxed]
\end{document}
```

**Kết quả trên PDF.** In hộp hướng dẫn chọn hệ hai ẩn và nhập hai hàng hệ số $(2,1,4)$, $(1,-1,-1)$.

<a id="lpbalancechemeq"></a>
##### `\LPBalanceChemEq`

**Mục đích.** Cân bằng phương trình hóa học đơn giản bằng hệ bảo toàn nguyên tố.

**Cú pháp.**

```latex
\LPBalanceChemEq[khóa=giá_trị]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| `reaction` | Chuỗi công thức | Bắt buộc | Có | Dùng + để tách chất, -> để tách vế. Chấp nhận công thức trung hòa có chỉ số và nhóm ngoặc. |
| `style` | equation / system | equation | Không | In phương trình đã cân bằng hoặc in thêm hệ bảo toàn. |
| `into` | ID hệ | — | Không | Nếu có, lưu hệ bảo toàn và kết quả Gauss dưới ID này. |


**Đầu ra.** Đọc các trường trong [lược đồ tương ứng](#dot-chem). Chỉ ghi ID khi dùng into.

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX\usepackage[T5]{fontenc}\fi
\usepackage{lpcompute}
\begin{document}
\noindent Cân bằng:
\LPBalanceChemEq[reaction={Fe + O2 -> Fe2O3},
  style=equation]
\end{document}
```

**Kết quả trên PDF.** In $4\mathrm{Fe}+3\mathrm{O}_2\to2\mathrm{Fe}_2\mathrm{O}_3$. Nếu không xác định được tỉ lệ nguyên dương duy nhất, lệnh báo lỗi.



<a id="draw"></a>
### Đồ họa TikZ

<a id="theme"></a>
#### Thiết lập theme

<a id="lptikzset"></a>
##### `\LPTikzSet`

**Mục đích.** Thiết lập mặc định dùng chung cho hình vẽ trong phạm vi nhóm TeX hiện hành.

**Cú pháp.**

```latex
\LPTikzSet[khóa=giá_trị]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| `preset` | Tên preset | `sgk-vietnam` | Không | sgk-vietnam, exam-bw, modern-color hoặc beamer-slide. |
| `style` | Tên mẫu | Rỗng hoặc không đặt | Không | Mẫu đã lưu bằng LPTikzDefineStyle. |
| `window` | Hai khoảng hữu tỉ hoặc auto | `auto` | Không | Nhập {xmin:xmax,ymin:ymax}. |
| `window-padding` | Số không âm, phần trăm mỗi phía | `25` | Không | Nới khung tự tìm. |
| `width` | Kích thước TeX hoặc auto | `auto` | Không | Chiều rộng hình. |
| `height` | Kích thước TeX hoặc auto | `auto` | Không | Chiều cao hình. |
| `max-width` | Độ dài dương hoặc `auto` | `\linewidth` | Không | Ngân sách ngang gồm phần chừa cho nhãn. |
| `max-height` | Độ dài dương hoặc `auto` | `.75\textheight` | Không | Ngân sách dọc gồm phần chừa cho nhãn. |
| `x-unit` | Độ dài dương hoặc `auto` | `auto` | Không | Chiều dài mong muốn cho một đơn vị dữ liệu trên trục ngang. |
| `y-unit` | Độ dài dương hoặc `auto` | `auto` | Không | Chiều dài mong muốn cho một đơn vị dữ liệu trên trục dọc. |
| `auto-origin` | Boolean | `false` | Không | Buộc lấy gốc vào phạm vi khi tự chọn khung từ các đỉnh. |
| `aspect-ratio` | equal, auto | `equal` | Không | equal giữ đơn vị hai trục. auto cho tỉ lệ độc lập nếu đủ kích thước. |
| `axes` | Boolean | `true` | Không | Vẽ hai trục nếu nằm trong khung. |
| `grid` | Boolean | `false` | Không | Vẽ lưới. |
| `tick-step` | auto, none, hoặc {dx,dy} | `auto` | Không | Bước vạch dương trên hai trục. |
| `stagger-ticks` | Boolean | `true` | Không | So le nhãn hữu tỉ khi hai vị trí gần nhau. |
| `show-intercepts` | Boolean | `false` | Không | Đánh dấu giao điểm đơn lẻ của đường bờ và trục. |
| `exclude-mode` | full-hatch, band, complement, none | `full-hatch` | Không | Gạch từng nửa mặt phẳng, gạch dải, gạch phần bù một lần hoặc tắt gạch. |
| `hatch-width` | Kích thước dương | `3.5mm` | Không | Độ rộng vật lý của dải khi chọn `exclude-mode=band`. |
| `band-width` | Kích thước dương | Như `hatch-width` | Không | Bí danh tương thích. Hai khóa có giá trị khác nhau ở cùng cấp cấu hình sẽ báo lỗi. |
| `mode` | `exclude-hatch`, `feasible-fill`, `both` | `both` | Không | Chọn lớp gạch, lớp tô miền hoặc cả hai. |
| `boundary-mode` | `constraints`, `feasible` | `constraints` | Không | Vẽ các đường ràng buộc trong khung hoặc chỉ vẽ phần bờ do ràng buộc tạo ra. |
| `skip-axes-hatch` | Boolean | `true` | Không | Bỏ gạch riêng cho các điều kiện x≥0 hoặc y≥0. |
| `line-labels` | id, eq, none | `id` | Không | In tên đường, phương trình hoặc ẩn. |
| `show-vertices` | Boolean | `true` | Không | Hiện dấu điểm. |
| `vertex-labels` | name, coords, both, none | `name` | Không | Chọn nội dung nhãn đỉnh. |
| `show-projections` | Boolean | `true` | Không | Vẽ dóng tọa độ và ghi giá trị trên trục. |
| `export-coords` | Boolean | `true` | Không | Tạo tọa độ có tên khi vẽ miền. |
| `axis-style` | Danh sách tùy chọn TikZ, theo preset | `->,semithick,black` | Không | Trục và lưới |
| `grid-style` | Danh sách tùy chọn TikZ, theo preset | `gray!25,thin` | Không | Trục và lưới |
| `line-style` | Tùy chọn TikZ, theo preset hoặc theo loại đường | `thick,black` | Không | Nét đường thường, ngặt và đường thứ i |
| `strict-line-style` | Tùy chọn TikZ, theo preset hoặc theo loại đường | `thick,densely dashed,black` | Không | Nét đường thường, ngặt và đường thứ i |
| `hatch-style` | Tùy chọn TikZ, danh sách màu, theo preset | Rỗng hoặc không đặt | Không | Họa tiết và màu luân phiên |
| `hatch-colors` | Danh sách màu | `black!45,black!50,black!45,black!50` | Không | Màu gạch luân phiên. |
| `region-style` | Tùy chọn TikZ, theo preset | `fill=black!6` | Không | Vùng khả thi, giữ quy tắc biên mở và cạnh cắt khung |
| `vertex-style` | Tùy chọn TikZ, theo preset | `circle,draw=black,fill=black,inner sep=1.25pt` | Không | Điểm hoặc giao điểm và nhãn |
| `vertex-label-style` | Tùy chọn TikZ, theo preset | `font=\small,fill=white,fill opacity=.85,text opacity=1,inner sep=1.5pt` | Không | Điểm hoặc giao điểm và nhãn |
| `line-label-style` | Tùy chọn TikZ, theo preset | `font=\small,fill=white,fill opacity=.85,text opacity=1,inner sep=1.5pt` | Không | Nhãn đường, đường dóng và nhãn trục |
| `proj-style` | Tùy chọn TikZ, theo preset | `thin,densely dashed,gray` | Không | Nhãn đường, đường dóng và nhãn trục |
| `tick-label-style` | Tùy chọn TikZ, theo preset | `font=\scriptsize,inner sep=1pt,fill=white` | Không | Nhãn đường, đường dóng và nhãn trục |
| `intersection-label` | LaTeX | `M` | Không | Nhãn giao điểm duy nhất. |
| `param` | Một chữ cái | `m` | Không | Tên tham số. |
| `vars` | Hai chữ cái | `x,y` | Không | Thứ tự trục. |
| `show-pivot` | Boolean | `true` | Không | Chấm I khi họ đường có đúng một điểm chung. |
| `show-gradient` | Boolean | `true` | Không | Vẽ hướng tăng của hàm. |
| `levels` | Danh sách | `0,max,min` | Không | Các mức hữu tỉ, max, min hoặc all-vertices. |
| `level-line-style` | Tùy chọn TikZ | `dashed,red!75!black,thick` | Không | Nét đường mức thông thường. |
| `optimal-line-style` | Tùy chọn TikZ | `very thick,red` | Không | Nét cực trị đạt được. |
| `highlight-optimal` | Boolean | `true` | Không | Nhấn vị trí hoặc cạnh tối ưu. |
| `label-values` | Boolean | `true` | Không | Ghi giá trị F trên đường mức. |
| `filter` | feasible, interior, boundary | `feasible` | Không | Lọc tất cả điểm khả thi, nội thất hoặc biên khả thi. |
| `point-style` | Tùy chọn TikZ | `circle,fill=blue!75!black,inner sep=1.2pt` | Không | Kiểu chấm điểm nguyên. |
| `show-coords` | Boolean | `false` | Không | Ghi tọa độ cạnh chấm nguyên. |
| `optimize-obj` | ID | Rỗng hoặc không đặt | Không | Hàm mục tiêu hoặc kết quả tối ưu cùng miền. |
| `auto-verify` | Boolean | `true` | Không | Đánh dấu thỏa hay vi phạm hệ. |
| `pass-style` | Tùy chọn TikZ | `text=green!40!black` | Không | Nhãn điểm đạt. |
| `fail-style` | Tùy chọn TikZ | `text=red!75!black` | Không | Nhãn điểm vi phạm. |
| `prefix` | Tiền tố chữ | Rỗng hoặc không đặt | Không | Ghép trước nhãn tọa độ xuất. |
| `line-<i>-style` | Tùy chọn TikZ | Rỗng hoặc không đặt | Không | Thay toàn bộ nét đường thứ i, ưu tiên hơn nét thường và nét ngặt. |


Chỉ cấu hình; hình trong ví dụ do LPTikzDrawRegion tạo. caption và align thuộc lần vẽ hình riêng.

**Đầu ra.** Không tạo ID toán học; kết xuất hoặc cấu hình theo mục đích.

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{lpcompute}
\begin{document}
\LPTikzSet[preset=exam-bw,width=6cm,exclude-mode=complement]
\LPIneqSystem{setR}[ineq={x+y<=3,x>=0,y>=0}]
\LinAlgDrawRegion{setR}
\end{document}
```

**Kết quả trên PDF.** In hình rộng 6 cm theo phong cách đen trắng và gạch phần bù một lớp.

<a id="lptikzdefinestyle"></a>
##### `\LPTikzDefineStyle`

**Mục đích.** Lưu một mẫu cấu hình TikZ có tên để dùng lại.

**Cú pháp.**

```latex
\LPTikzDefineStyle{tên-mẫu}[khóa=giá_trị]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| `preset` | Tên preset | `sgk-vietnam` | Không | sgk-vietnam, exam-bw, modern-color hoặc beamer-slide. |
| `window` | Hai khoảng hữu tỉ hoặc auto | `auto` | Không | Nhập {xmin:xmax,ymin:ymax}. |
| `window-padding` | Số không âm, phần trăm mỗi phía | `25` | Không | Nới khung tự tìm. |
| `width` | Kích thước TeX hoặc auto | `auto` | Không | Chiều rộng hình. |
| `height` | Kích thước TeX hoặc auto | `auto` | Không | Chiều cao hình. |
| `max-width` | Độ dài dương hoặc `auto` | `\linewidth` | Không | Ngân sách ngang gồm phần chừa cho nhãn. |
| `max-height` | Độ dài dương hoặc `auto` | `.75\textheight` | Không | Ngân sách dọc gồm phần chừa cho nhãn. |
| `x-unit` | Độ dài dương hoặc `auto` | `auto` | Không | Chiều dài mong muốn cho một đơn vị dữ liệu trên trục ngang. |
| `y-unit` | Độ dài dương hoặc `auto` | `auto` | Không | Chiều dài mong muốn cho một đơn vị dữ liệu trên trục dọc. |
| `auto-origin` | Boolean | `false` | Không | Buộc lấy gốc vào phạm vi khi tự chọn khung từ các đỉnh. |
| `aspect-ratio` | equal, auto | `equal` | Không | equal giữ đơn vị hai trục. auto cho tỉ lệ độc lập nếu đủ kích thước. |
| `axes` | Boolean | `true` | Không | Vẽ hai trục nếu nằm trong khung. |
| `grid` | Boolean | `false` | Không | Vẽ lưới. |
| `tick-step` | auto, none, hoặc {dx,dy} | `auto` | Không | Bước vạch dương trên hai trục. |
| `stagger-ticks` | Boolean | `true` | Không | So le nhãn hữu tỉ khi hai vị trí gần nhau. |
| `show-intercepts` | Boolean | `false` | Không | Đánh dấu giao điểm đơn lẻ của đường bờ và trục. |
| `exclude-mode` | full-hatch, band, complement, none | `full-hatch` | Không | Gạch từng nửa mặt phẳng, gạch dải, gạch phần bù một lần hoặc tắt gạch. |
| `hatch-width` | Kích thước dương | `3.5mm` | Không | Độ rộng vật lý của dải khi chọn `exclude-mode=band`. |
| `band-width` | Kích thước dương | Như `hatch-width` | Không | Bí danh tương thích. Hai khóa có giá trị khác nhau ở cùng cấp cấu hình sẽ báo lỗi. |
| `mode` | `exclude-hatch`, `feasible-fill`, `both` | `both` | Không | Chọn lớp gạch, lớp tô miền hoặc cả hai. |
| `boundary-mode` | `constraints`, `feasible` | `constraints` | Không | Vẽ các đường ràng buộc trong khung hoặc chỉ vẽ phần bờ do ràng buộc tạo ra. |
| `skip-axes-hatch` | Boolean | `true` | Không | Bỏ gạch riêng cho các điều kiện x≥0 hoặc y≥0. |
| `line-labels` | id, eq, none | `id` | Không | In tên đường, phương trình hoặc ẩn. |
| `show-vertices` | Boolean | `true` | Không | Hiện dấu điểm. |
| `vertex-labels` | name, coords, both, none | `name` | Không | Chọn nội dung nhãn đỉnh. |
| `show-projections` | Boolean | `true` | Không | Vẽ dóng tọa độ và ghi giá trị trên trục. |
| `export-coords` | Boolean | `true` | Không | Tạo tọa độ có tên khi vẽ miền. |
| `axis-style` | Danh sách tùy chọn TikZ, theo preset | `->,semithick,black` | Không | Trục và lưới |
| `grid-style` | Danh sách tùy chọn TikZ, theo preset | `gray!25,thin` | Không | Trục và lưới |
| `line-style` | Tùy chọn TikZ, theo preset hoặc theo loại đường | `thick,black` | Không | Nét đường thường, ngặt và đường thứ i |
| `strict-line-style` | Tùy chọn TikZ, theo preset hoặc theo loại đường | `thick,densely dashed,black` | Không | Nét đường thường, ngặt và đường thứ i |
| `hatch-style` | Tùy chọn TikZ, danh sách màu, theo preset | Rỗng hoặc không đặt | Không | Họa tiết và màu luân phiên |
| `hatch-colors` | Danh sách màu | `black!45,black!50,black!45,black!50` | Không | Màu gạch luân phiên. |
| `region-style` | Tùy chọn TikZ, theo preset | `fill=black!6` | Không | Vùng khả thi, giữ quy tắc biên mở và cạnh cắt khung |
| `vertex-style` | Tùy chọn TikZ, theo preset | `circle,draw=black,fill=black,inner sep=1.25pt` | Không | Điểm hoặc giao điểm và nhãn |
| `vertex-label-style` | Tùy chọn TikZ, theo preset | `font=\small,fill=white,fill opacity=.85,text opacity=1,inner sep=1.5pt` | Không | Điểm hoặc giao điểm và nhãn |
| `line-label-style` | Tùy chọn TikZ, theo preset | `font=\small,fill=white,fill opacity=.85,text opacity=1,inner sep=1.5pt` | Không | Nhãn đường, đường dóng và nhãn trục |
| `proj-style` | Tùy chọn TikZ, theo preset | `thin,densely dashed,gray` | Không | Nhãn đường, đường dóng và nhãn trục |
| `tick-label-style` | Tùy chọn TikZ, theo preset | `font=\scriptsize,inner sep=1pt,fill=white` | Không | Nhãn đường, đường dóng và nhãn trục |
| `intersection-label` | LaTeX | `M` | Không | Nhãn giao điểm duy nhất. |
| `param` | Một chữ cái | `m` | Không | Tên tham số. |
| `vars` | Hai chữ cái | `x,y` | Không | Thứ tự trục. |
| `show-pivot` | Boolean | `true` | Không | Chấm I khi họ đường có đúng một điểm chung. |
| `show-gradient` | Boolean | `true` | Không | Vẽ hướng tăng của hàm. |
| `levels` | Danh sách | `0,max,min` | Không | Các mức hữu tỉ, max, min hoặc all-vertices. |
| `level-line-style` | Tùy chọn TikZ | `dashed,red!75!black,thick` | Không | Nét đường mức thông thường. |
| `optimal-line-style` | Tùy chọn TikZ | `very thick,red` | Không | Nét cực trị đạt được. |
| `highlight-optimal` | Boolean | `true` | Không | Nhấn vị trí hoặc cạnh tối ưu. |
| `label-values` | Boolean | `true` | Không | Ghi giá trị F trên đường mức. |
| `filter` | feasible, interior, boundary | `feasible` | Không | Lọc tất cả điểm khả thi, nội thất hoặc biên khả thi. |
| `point-style` | Tùy chọn TikZ | `circle,fill=blue!75!black,inner sep=1.2pt` | Không | Kiểu chấm điểm nguyên. |
| `show-coords` | Boolean | `false` | Không | Ghi tọa độ cạnh chấm nguyên. |
| `optimize-obj` | ID | Rỗng hoặc không đặt | Không | Hàm mục tiêu hoặc kết quả tối ưu cùng miền. |
| `auto-verify` | Boolean | `true` | Không | Đánh dấu thỏa hay vi phạm hệ. |
| `pass-style` | Tùy chọn TikZ | `text=green!40!black` | Không | Nhãn điểm đạt. |
| `fail-style` | Tùy chọn TikZ | `text=red!75!black` | Không | Nhãn điểm vi phạm. |
| `prefix` | Tiền tố chữ | Rỗng hoặc không đặt | Không | Ghép trước nhãn tọa độ xuất. |
| `line-<i>-style` | Tùy chọn TikZ | Rỗng hoặc không đặt | Không | Thay toàn bộ nét đường thứ i, ưu tiên hơn nét thường và nét ngặt. |


Chỉ cấu hình; hình trong ví dụ do LPTikzDrawRegion tạo. caption và align thuộc lần vẽ hình riêng.

**Đầu ra.** Không tạo ID toán học; kết xuất hoặc cấu hình theo mục đích.

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{lpcompute}
\begin{document}
\LPTikzDefineStyle{banIn}[preset=exam-bw,exclude-mode=complement]
\LPIneqSystem{styleR}[ineq={x+y<=3,x>=0,y>=0}]
\LinAlgDrawRegion{styleR}[style=banIn]
\end{document}
```

**Kết quả trên PDF.** In hình theo mẫu `banIn` với phần ngoài được gạch một lần.

<a id="base"></a>
#### Hình nền toán học

<a id="lptikzdrawregion"></a>
##### `\LinAlgDrawRegion`

**Mục đích.** Vẽ đường bờ, gạch phần bị loại và biểu diễn miền nghiệm trong hệ trục.

**Cú pháp.**

```latex
\LinAlgDrawRegion{id}[khóa=giá_trị]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| `id` | ID | Rỗng hoặc không đặt | Khi bỏ đối số vị trí | Đích nếu bỏ đối số vị trí. |
| `preset` | Tên preset | `sgk-vietnam` | Không | sgk-vietnam, exam-bw, modern-color hoặc beamer-slide. |
| `style` | Tên mẫu | Rỗng hoặc không đặt | Không | Mẫu đã lưu bằng LPTikzDefineStyle. |
| `window` | Hai khoảng hữu tỉ hoặc auto | `auto` | Không | Nhập {xmin:xmax,ymin:ymax}. |
| `window-padding` | Số không âm, phần trăm mỗi phía | `25` | Không | Nới khung tự tìm. |
| `width` | Kích thước TeX hoặc auto | `auto; 7.5cm nếu là hình riêng và cả hai kích thước auto` | Không | Chiều rộng hình. |
| `height` | Kích thước TeX hoặc auto | `auto` | Không | Chiều cao hình. |
| `max-width` | Độ dài dương hoặc `auto` | `\linewidth` | Không | Ngân sách ngang gồm phần chừa cho nhãn. |
| `max-height` | Độ dài dương hoặc `auto` | `.75\textheight` | Không | Ngân sách dọc gồm phần chừa cho nhãn. |
| `x-unit` | Độ dài dương hoặc `auto` | `auto` | Không | Chiều dài mong muốn cho một đơn vị dữ liệu trên trục ngang. |
| `y-unit` | Độ dài dương hoặc `auto` | `auto` | Không | Chiều dài mong muốn cho một đơn vị dữ liệu trên trục dọc. |
| `auto-origin` | Boolean | `false` | Không | Buộc lấy gốc vào phạm vi khi tự chọn khung từ các đỉnh. |
| `aspect-ratio` | equal, auto | `equal` | Không | equal giữ đơn vị hai trục. auto cho tỉ lệ độc lập nếu đủ kích thước. |
| `axes` | Boolean | `true` | Không | Vẽ hai trục nếu nằm trong khung. |
| `grid` | Boolean | `false` | Không | Vẽ lưới. |
| `tick-step` | auto, none, hoặc {dx,dy} | `auto` | Không | Bước vạch dương trên hai trục. |
| `stagger-ticks` | Boolean | `true` | Không | So le nhãn hữu tỉ khi hai vị trí gần nhau. |
| `caption` | LaTeX | Rỗng hoặc không đặt | Không | Chú thích cho hình riêng. |
| `align` | left, center, right | `left` | Không | Căn hình riêng. |
| `axis-style` | Danh sách tùy chọn TikZ, theo preset | `->,semithick,black` | Không | Trục và lưới |
| `grid-style` | Danh sách tùy chọn TikZ, theo preset | `gray!25,thin` | Không | Trục và lưới |
| `tick-label-style` | Tùy chọn TikZ, theo preset | `font=\scriptsize,inner sep=1pt,fill=white` | Không | Nhãn đường, đường dóng và nhãn trục |
| `show-intercepts` | Boolean | `false` | Không | Đánh dấu giao điểm đơn lẻ của đường bờ và trục. |
| `exclude-mode` | full-hatch, band, complement, none | `full-hatch` | Không | Gạch từng nửa mặt phẳng, gạch dải, gạch phần bù một lần hoặc tắt gạch. |
| `hatch-width` | Kích thước dương | `3.5mm` | Không | Độ rộng vật lý của dải khi chọn `exclude-mode=band`. |
| `band-width` | Kích thước dương | Như `hatch-width` | Không | Bí danh tương thích. Hai khóa có giá trị khác nhau ở cùng cấp cấu hình sẽ báo lỗi. |
| `mode` | `exclude-hatch`, `feasible-fill`, `both` | `both` | Không | Chọn lớp gạch, lớp tô miền hoặc cả hai. |
| `boundary-mode` | `constraints`, `feasible` | `constraints` | Không | Vẽ các đường ràng buộc trong khung hoặc chỉ vẽ phần bờ do ràng buộc tạo ra. |
| `skip-axes-hatch` | Boolean | `true` | Không | Bỏ gạch riêng cho các điều kiện x≥0 hoặc y≥0. |
| `line-labels` | id, eq, none | `id` | Không | In tên đường, phương trình hoặc ẩn. |
| `show-vertices` | Boolean | `true` | Không | Hiện dấu điểm. |
| `vertex-labels` | name, coords, both, none | `name` | Không | Chọn nội dung nhãn đỉnh. |
| `show-projections` | Boolean | `true` | Không | Vẽ dóng tọa độ và ghi giá trị trên trục. |
| `export-coords` | Boolean | `true` | Không | Tạo tọa độ có tên khi vẽ miền. |
| `line-style` | Tùy chọn TikZ, theo preset hoặc theo loại đường | `thick,black` | Không | Nét đường thường, ngặt và đường thứ i |
| `strict-line-style` | Tùy chọn TikZ, theo preset hoặc theo loại đường | `thick,densely dashed,black` | Không | Nét đường thường, ngặt và đường thứ i |
| `hatch-style` | Tùy chọn TikZ, danh sách màu, theo preset | Rỗng hoặc không đặt | Không | Họa tiết và màu luân phiên |
| `hatch-colors` | Danh sách màu | `black!45,black!50,black!45,black!50` | Không | Màu gạch luân phiên. |
| `region-style` | Tùy chọn TikZ, theo preset | `fill=black!6` | Không | Vùng khả thi, giữ quy tắc biên mở và cạnh cắt khung |
| `vertex-style` | Tùy chọn TikZ, theo preset | `circle,draw=black,fill=black,inner sep=1.25pt` | Không | Điểm hoặc giao điểm và nhãn |
| `vertex-label-style` | Tùy chọn TikZ, theo preset | `font=\small,fill=white,fill opacity=.85,text opacity=1,inner sep=1.5pt` | Không | Điểm hoặc giao điểm và nhãn |
| `line-label-style` | Tùy chọn TikZ, theo preset | `font=\small,fill=white,fill opacity=.85,text opacity=1,inner sep=1.5pt` | Không | Nhãn đường, đường dóng và nhãn trục |
| `proj-style` | Tùy chọn TikZ, theo preset | `thin,densely dashed,gray` | Không | Nhãn đường, đường dóng và nhãn trục |
| `prefix` | Tiền tố chữ | Rỗng hoặc không đặt | Không | Ghép trước nhãn tọa độ xuất. |
| `line-<i>-style` | Tùy chọn TikZ | Rỗng hoặc không đặt | Không | Thay toàn bộ nét đường thứ i, ưu tiên hơn nét thường và nét ngặt. |


**Đầu ra.** Không tạo ID toán học; kết xuất hoặc cấu hình theo mục đích.

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX\usepackage[T5]{fontenc}\fi
\usepackage{lpcompute}
\begin{document}
\LPIneqSystem{hinhR}[ineq={x+y<=3,x>=0,y>=0}]
\LinAlgDrawRegion{hinhR}[preset=exam-bw,align=center,
  caption={Miền nghiệm},exclude-mode=complement]
\end{document}
```

Hình độc lập tự sắp lớp. Trong hình nhúng, dùng `\begin{tikzpicture}[lpcompute layers]` để đặt các nét TikZ thuần trên lớp chính, phía trên các lớp LPCompute. Dùng `[lpcompute layers behind]` để đặt lớp chính phía sau. Hình nhúng không chọn hai tùy chọn này giữ thứ tự gọi lệnh. Tọa độ xuất có thể dùng ngay trong `\draw`.

Dùng `aspect-ratio=auto,max-width=.9\linewidth,max-height=5cm` để co hình trong cột hẹp mà vẫn giữ độ cao đọc được. `x-unit` và `y-unit` ưu tiên hơn `width` và `height` trên trục tương ứng. `aspect-ratio=equal` dùng một tỷ lệ chung. Giá trị độ dài có thể là `4cm`, `\linewidth` hoặc `.9\linewidth`. Ngân sách phải lớn hơn 16 mm để dành chỗ cho tối đa 8 mm nhãn mỗi cạnh.

Đặt khung và các tùy chọn kích thước ở lệnh đầu, kể cả khi lệnh đó là `\LinAlgExportCoords`. Thêm `prefix` khi sẽ xuất thêm tọa độ trong cùng hình. Với hình nhiều lớp, gọi lớp miền trước để giữ chỗ cho nhãn trục, đỉnh và phương trình chính. Driver rút gọn nhãn tọa độ thành tên đỉnh hoặc phương trình thành số hiệu đường khi thiếu chỗ. Các nhãn còn lại có thể bị lược nếu không có vị trí hợp lệ. Giá trị và số lượng điểm vẫn truy xuất được.

Với `exclude-mode=band`, các dải ở phía bị loại được gạch chung một lần, kể cả khi dải giao nhau. `exclude-mode=none` vẫn tắt gạch khi `mode=both`. `boundary-mode=feasible` dùng bờ của miền đóng bao quanh miền nghiệm, nên nét đứt và vòng rỗng biểu thị các điểm bị loại bởi bất đẳng thức ngặt.


**Kết quả trên PDF.** Tự tạo hình tam giác, căn giữa, gạch phần bù và in chú thích bên dưới.

<a id="lptikzdrawsystem"></a>
##### `\LinAlgDrawSystem`

**Mục đích.** Vẽ hai đường thẳng của một hệ hai phương trình số hai ẩn và minh họa nghiệm.

**Cú pháp.**

```latex
\LinAlgDrawSystem{id}[khóa=giá_trị]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| `id` | ID | Rỗng hoặc không đặt | Khi bỏ đối số vị trí | Đích nếu bỏ đối số vị trí. |
| `preset` | Tên preset | `sgk-vietnam` | Không | sgk-vietnam, exam-bw, modern-color hoặc beamer-slide. |
| `style` | Tên mẫu | Rỗng hoặc không đặt | Không | Mẫu đã lưu bằng LPTikzDefineStyle. |
| `window` | Hai khoảng hữu tỉ hoặc auto | `auto` | Không | Nhập {xmin:xmax,ymin:ymax}. |
| `window-padding` | Số không âm, phần trăm mỗi phía | `25` | Không | Nới khung tự tìm. |
| `width` | Kích thước TeX hoặc auto | `auto; 7.5cm nếu là hình riêng và cả hai kích thước auto` | Không | Chiều rộng hình. |
| `height` | Kích thước TeX hoặc auto | `auto` | Không | Chiều cao hình. |
| `max-width` | Độ dài dương hoặc `auto` | `\linewidth` | Không | Ngân sách ngang gồm phần chừa cho nhãn. |
| `max-height` | Độ dài dương hoặc `auto` | `.75\textheight` | Không | Ngân sách dọc gồm phần chừa cho nhãn. |
| `x-unit` | Độ dài dương hoặc `auto` | `auto` | Không | Chiều dài mong muốn cho một đơn vị dữ liệu trên trục ngang. |
| `y-unit` | Độ dài dương hoặc `auto` | `auto` | Không | Chiều dài mong muốn cho một đơn vị dữ liệu trên trục dọc. |
| `auto-origin` | Boolean | `false` | Không | Buộc lấy gốc vào phạm vi khi tự chọn khung từ các đỉnh. |
| `aspect-ratio` | equal, auto | `equal` | Không | equal giữ đơn vị hai trục. auto cho tỉ lệ độc lập nếu đủ kích thước. |
| `axes` | Boolean | `true` | Không | Vẽ hai trục nếu nằm trong khung. |
| `grid` | Boolean | `false` | Không | Vẽ lưới. |
| `tick-step` | auto, none, hoặc {dx,dy} | `auto` | Không | Bước vạch dương trên hai trục. |
| `stagger-ticks` | Boolean | `true` | Không | So le nhãn hữu tỉ khi hai vị trí gần nhau. |
| `caption` | LaTeX | Rỗng hoặc không đặt | Không | Chú thích cho hình riêng. |
| `align` | left, center, right | `left` | Không | Căn hình riêng. |
| `axis-style` | Danh sách tùy chọn TikZ, theo preset | `->,semithick,black` | Không | Trục và lưới |
| `grid-style` | Danh sách tùy chọn TikZ, theo preset | `gray!25,thin` | Không | Trục và lưới |
| `tick-label-style` | Tùy chọn TikZ, theo preset | `font=\scriptsize,inner sep=1pt,fill=white` | Không | Nhãn đường, đường dóng và nhãn trục |
| `show-intercepts` | Boolean | `false` | Không | Đánh dấu giao điểm đơn lẻ của đường bờ và trục. |
| `line-labels` | id, eq, none | `id` | Không | In tên đường, phương trình hoặc ẩn. |
| `show-vertices` | Boolean | `true` | Không | Hiện dấu điểm. |
| `vertex-labels` | name, coords, both, none | `name` | Không | Chọn nội dung nhãn đỉnh. |
| `show-projections` | Boolean | `true` | Không | Vẽ dóng tọa độ và ghi giá trị trên trục. |
| `line-style` | Tùy chọn TikZ, theo preset hoặc theo loại đường | `thick,black` | Không | Nét đường thường, ngặt và đường thứ i |
| `strict-line-style` | Tùy chọn TikZ, theo preset hoặc theo loại đường | `thick,densely dashed,black` | Không | Nét đường thường, ngặt và đường thứ i |
| `vertex-style` | Tùy chọn TikZ, theo preset | `circle,draw=black,fill=black,inner sep=1.25pt` | Không | Điểm hoặc giao điểm và nhãn |
| `vertex-label-style` | Tùy chọn TikZ, theo preset | `font=\small,fill=white,fill opacity=.85,text opacity=1,inner sep=1.5pt` | Không | Điểm hoặc giao điểm và nhãn |
| `line-label-style` | Tùy chọn TikZ, theo preset | `font=\small,fill=white,fill opacity=.85,text opacity=1,inner sep=1.5pt` | Không | Nhãn đường, đường dóng và nhãn trục |
| `proj-style` | Tùy chọn TikZ, theo preset | `thin,densely dashed,gray` | Không | Nhãn đường, đường dóng và nhãn trục |
| `intersection-label` | LaTeX | `M` | Không | Nhãn giao điểm duy nhất. |
| `line-<i>-style` | Tùy chọn TikZ | Rỗng hoặc không đặt | Không | Thay toàn bộ nét đường thứ i, ưu tiên hơn nét thường và nét ngặt. |


**Đầu ra.** Không tạo ID toán học; kết xuất hoặc cấu hình theo mục đích.

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{lpcompute}
\begin{document}
\LPSystem{graph}[eq={2*x+y=4,x-y=-1}]
\LinAlgDrawSystem{graph}[intersection-label=P,
  align=center,show-projections=true]
\end{document}
```

**Kết quả trên PDF.** In hai đường cắt nhau tại $P(1;2)$ và hai đường dóng. Hệ song song hoặc trùng đường không có chấm nghiệm duy nhất.

<a id="lptikzdrawparamline"></a>
##### `\LinAlgDrawParamLine`

**Mục đích.** Vẽ họ đường thẳng ứng với các giá trị đã chọn của tham số.

**Cú pháp.**

```latex
\LinAlgDrawParamLine[khóa=giá_trị]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| `preset` | Tên preset | `sgk-vietnam` | Không | sgk-vietnam, exam-bw, modern-color hoặc beamer-slide. |
| `style` | Tên mẫu | Rỗng hoặc không đặt | Không | Mẫu đã lưu bằng LPTikzDefineStyle. |
| `window` | Hai khoảng hữu tỉ hoặc auto | `auto` | Không | Nhập {xmin:xmax,ymin:ymax}. |
| `window-padding` | Số không âm, phần trăm mỗi phía | `25` | Không | Nới khung tự tìm. |
| `width` | Kích thước TeX hoặc auto | `auto; 7.5cm nếu là hình riêng và cả hai kích thước auto` | Không | Chiều rộng hình. |
| `height` | Kích thước TeX hoặc auto | `auto` | Không | Chiều cao hình. |
| `max-width` | Độ dài dương hoặc `auto` | `\linewidth` | Không | Ngân sách ngang gồm phần chừa cho nhãn. |
| `max-height` | Độ dài dương hoặc `auto` | `.75\textheight` | Không | Ngân sách dọc gồm phần chừa cho nhãn. |
| `x-unit` | Độ dài dương hoặc `auto` | `auto` | Không | Chiều dài mong muốn cho một đơn vị dữ liệu trên trục ngang. |
| `y-unit` | Độ dài dương hoặc `auto` | `auto` | Không | Chiều dài mong muốn cho một đơn vị dữ liệu trên trục dọc. |
| `auto-origin` | Boolean | `false` | Không | Buộc lấy gốc vào phạm vi khi tự chọn khung từ các đỉnh. |
| `aspect-ratio` | equal, auto | `equal` | Không | equal giữ đơn vị hai trục. auto cho tỉ lệ độc lập nếu đủ kích thước. |
| `axes` | Boolean | `true` | Không | Vẽ hai trục nếu nằm trong khung. |
| `grid` | Boolean | `false` | Không | Vẽ lưới. |
| `tick-step` | auto, none, hoặc {dx,dy} | `auto` | Không | Bước vạch dương trên hai trục. |
| `stagger-ticks` | Boolean | `true` | Không | So le nhãn hữu tỉ khi hai vị trí gần nhau. |
| `caption` | LaTeX | Rỗng hoặc không đặt | Không | Chú thích cho hình riêng. |
| `align` | left, center, right | `left` | Không | Căn hình riêng. |
| `axis-style` | Danh sách tùy chọn TikZ, theo preset | `->,semithick,black` | Không | Trục và lưới |
| `grid-style` | Danh sách tùy chọn TikZ, theo preset | `gray!25,thin` | Không | Trục và lưới |
| `tick-label-style` | Tùy chọn TikZ, theo preset | `font=\scriptsize,inner sep=1pt,fill=white` | Không | Nhãn đường, đường dóng và nhãn trục |
| `show-intercepts` | Boolean | `false` | Không | Đánh dấu giao điểm đơn lẻ của đường bờ và trục. |
| `line-labels` | id, eq, none | `id` | Không | In tên đường, phương trình hoặc ẩn. |
| `show-vertices` | Boolean | `true` | Không | Hiện dấu điểm. |
| `vertex-labels` | name, coords, both, none | `name` | Không | Chọn nội dung nhãn đỉnh. |
| `show-projections` | Boolean | `true` | Không | Vẽ dóng tọa độ và ghi giá trị trên trục. |
| `line-style` | Tùy chọn TikZ, theo preset hoặc theo loại đường | `thick,black` | Không | Nét đường thường, ngặt và đường thứ i |
| `strict-line-style` | Tùy chọn TikZ, theo preset hoặc theo loại đường | `thick,densely dashed,black` | Không | Nét đường thường, ngặt và đường thứ i |
| `vertex-style` | Tùy chọn TikZ, theo preset | `circle,draw=black,fill=black,inner sep=1.25pt` | Không | Điểm hoặc giao điểm và nhãn |
| `vertex-label-style` | Tùy chọn TikZ, theo preset | `font=\small,fill=white,fill opacity=.85,text opacity=1,inner sep=1.5pt` | Không | Điểm hoặc giao điểm và nhãn |
| `line-label-style` | Tùy chọn TikZ, theo preset | `font=\small,fill=white,fill opacity=.85,text opacity=1,inner sep=1.5pt` | Không | Nhãn đường, đường dóng và nhãn trục |
| `proj-style` | Tùy chọn TikZ, theo preset | `thin,densely dashed,gray` | Không | Nhãn đường, đường dóng và nhãn trục |
| `eq` | Phương trình affine | Rỗng hoặc không đặt | Có | Xác định họ đường tham số. |
| `param` | Một chữ cái | `m` | Không | Tên tham số. |
| `vars` | Hai chữ cái | `x,y` | Không | Thứ tự trục. |
| `values` | Danh sách số hữu tỉ | Rỗng hoặc không đặt | Có | Các mẫu của tham số. |
| `show-pivot` | Boolean | `true` | Không | Chấm I khi họ đường có đúng một điểm chung. |
| `line-<i>-style` | Tùy chọn TikZ | Rỗng hoặc không đặt | Không | Thay toàn bộ nét đường thứ i, ưu tiên hơn nét thường và nét ngặt. |


**Đầu ra.** Không tạo ID toán học; kết xuất hoặc cấu hình theo mục đích.

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{lpcompute}
\begin{document}
\LinAlgDrawParamLine[
  eq={(m-1)*x+y=2*m-1},param=m,
  values={-1,0,2},show-pivot=true,align=center]
\end{document}
```

**Kết quả trên PDF.** In ba đường thẳng qua $I(2;1)$.

<a id="layers"></a>
#### Các lớp phân tích

<a id="lptikzdrawstep"></a>
##### `\LinAlgDrawStep`

**Mục đích.** Minh họa riêng một bất phương trình hoặc tiến trình lấy giao các nửa mặt phẳng.

**Cú pháp.**

```latex
\LinAlgDrawStep{id}[khóa=giá_trị]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| `id` | ID | Rỗng hoặc không đặt | Khi bỏ đối số vị trí | Đích nếu bỏ đối số vị trí. |
| `preset` | Tên preset | `sgk-vietnam` | Không | sgk-vietnam, exam-bw, modern-color hoặc beamer-slide. |
| `style` | Tên mẫu | Rỗng hoặc không đặt | Không | Mẫu đã lưu bằng LPTikzDefineStyle. |
| `window` | Hai khoảng hữu tỉ hoặc auto | `auto` | Không | Nhập {xmin:xmax,ymin:ymax}. |
| `window-padding` | Số không âm, phần trăm mỗi phía | `25` | Không | Nới khung tự tìm. |
| `width` | Kích thước TeX hoặc auto | `auto; 7.5cm nếu là hình riêng và cả hai kích thước auto` | Không | Chiều rộng hình. |
| `height` | Kích thước TeX hoặc auto | `auto` | Không | Chiều cao hình. |
| `max-width` | Độ dài dương hoặc `auto` | `\linewidth` | Không | Ngân sách ngang gồm phần chừa cho nhãn. |
| `max-height` | Độ dài dương hoặc `auto` | `.75\textheight` | Không | Ngân sách dọc gồm phần chừa cho nhãn. |
| `x-unit` | Độ dài dương hoặc `auto` | `auto` | Không | Chiều dài mong muốn cho một đơn vị dữ liệu trên trục ngang. |
| `y-unit` | Độ dài dương hoặc `auto` | `auto` | Không | Chiều dài mong muốn cho một đơn vị dữ liệu trên trục dọc. |
| `auto-origin` | Boolean | `false` | Không | Buộc lấy gốc vào phạm vi khi tự chọn khung từ các đỉnh. |
| `aspect-ratio` | equal, auto | `equal` | Không | equal giữ đơn vị hai trục. auto cho tỉ lệ độc lập nếu đủ kích thước. |
| `axes` | Boolean | `true` | Không | Vẽ hai trục nếu nằm trong khung. |
| `grid` | Boolean | `false` | Không | Vẽ lưới. |
| `tick-step` | auto, none, hoặc {dx,dy} | `auto` | Không | Bước vạch dương trên hai trục. |
| `stagger-ticks` | Boolean | `true` | Không | So le nhãn hữu tỉ khi hai vị trí gần nhau. |
| `caption` | LaTeX | Rỗng hoặc không đặt | Không | Chú thích cho hình riêng. |
| `align` | left, center, right | `left` | Không | Căn hình riêng. |
| `axis-style` | Danh sách tùy chọn TikZ, theo preset | `->,semithick,black` | Không | Trục và lưới |
| `grid-style` | Danh sách tùy chọn TikZ, theo preset | `gray!25,thin` | Không | Trục và lưới |
| `tick-label-style` | Tùy chọn TikZ, theo preset | `font=\scriptsize,inner sep=1pt,fill=white` | Không | Nhãn đường, đường dóng và nhãn trục |
| `show-intercepts` | Boolean | `false` | Không | Đánh dấu giao điểm đơn lẻ của đường bờ và trục. |
| `exclude-mode` | full-hatch, band, complement, none | `full-hatch` | Không | Gạch từng nửa mặt phẳng, gạch dải, gạch phần bù một lần hoặc tắt gạch. |
| `hatch-width` | Kích thước dương | `3.5mm` | Không | Độ rộng vật lý của dải khi chọn `exclude-mode=band`. |
| `band-width` | Kích thước dương | Như `hatch-width` | Không | Bí danh tương thích. Hai khóa có giá trị khác nhau ở cùng cấp cấu hình sẽ báo lỗi. |
| `mode` | `exclude-hatch`, `feasible-fill`, `both` | `both` | Không | Chọn lớp gạch, lớp tô miền hoặc cả hai. |
| `boundary-mode` | `constraints`, `feasible` | `constraints` | Không | Vẽ các đường ràng buộc trong khung hoặc chỉ vẽ phần bờ do ràng buộc tạo ra. |
| `skip-axes-hatch` | Boolean | `true` | Không | Bỏ gạch riêng cho các điều kiện x≥0 hoặc y≥0. |
| `line-labels` | id, eq, none | `id` | Không | In tên đường, phương trình hoặc ẩn. |
| `show-vertices` | Boolean | `true` | Không | Hiện dấu điểm. |
| `vertex-labels` | name, coords, both, none | `name` | Không | Chọn nội dung nhãn đỉnh. |
| `show-projections` | Boolean | `true` | Không | Vẽ dóng tọa độ và ghi giá trị trên trục. |
| `line-style` | Tùy chọn TikZ, theo preset hoặc theo loại đường | `thick,black` | Không | Nét đường thường, ngặt và đường thứ i |
| `strict-line-style` | Tùy chọn TikZ, theo preset hoặc theo loại đường | `thick,densely dashed,black` | Không | Nét đường thường, ngặt và đường thứ i |
| `hatch-style` | Tùy chọn TikZ, danh sách màu, theo preset | Rỗng hoặc không đặt | Không | Họa tiết và màu luân phiên |
| `hatch-colors` | Danh sách màu | `black!45,black!50,black!45,black!50` | Không | Màu gạch luân phiên. |
| `region-style` | Tùy chọn TikZ, theo preset | `fill=black!6` | Không | Vùng khả thi, giữ quy tắc biên mở và cạnh cắt khung |
| `vertex-style` | Tùy chọn TikZ, theo preset | `circle,draw=black,fill=black,inner sep=1.25pt` | Không | Điểm hoặc giao điểm và nhãn |
| `vertex-label-style` | Tùy chọn TikZ, theo preset | `font=\small,fill=white,fill opacity=.85,text opacity=1,inner sep=1.5pt` | Không | Điểm hoặc giao điểm và nhãn |
| `line-label-style` | Tùy chọn TikZ, theo preset | `font=\small,fill=white,fill opacity=.85,text opacity=1,inner sep=1.5pt` | Không | Nhãn đường, đường dóng và nhãn trục |
| `proj-style` | Tùy chọn TikZ, theo preset | `thin,densely dashed,gray` | Không | Nhãn đường, đường dóng và nhãn trục |
| `step` | k, 1..k, beamer | Rỗng hoặc không đặt | Có | Vẽ một điều kiện, giao tích lũy hoặc từng lớp Beamer. |
| `title` | LaTeX | Rỗng hoặc không đặt | Không | Chữ trong hình minh họa bước. |
| `line-<i>-style` | Tùy chọn TikZ | Rỗng hoặc không đặt | Không | Thay toàn bộ nét đường thứ i, ưu tiên hơn nét thường và nét ngặt. |


> [!NOTE]
> Với Beamer, khai báo miền trước frame để tránh khai báo lại cùng ID ở các lớp hiện.

**Đầu ra.** Không tạo ID toán học; kết xuất hoặc cấu hình theo mục đích.

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX\usepackage[T5]{fontenc}\fi
\usepackage{lpcompute}
\begin{document}
\LPIneqSystem{lop}[ineq={x+y<=3,x>=0,y>=0}]
\LinAlgDrawStep{lop}[step=1,title={Bước 1}]
\LinAlgDrawStep{lop}[step=1..3,title={Bước 3}]
\end{document}
```

**Kết quả trên PDF.** In hai hình cùng khung. Hình đầu biểu diễn một nửa mặt phẳng, hình cuối biểu diễn tam giác.

<a id="lptikz-theme"></a>
##### `\LPTheme` và `\LPDefineTheme`

`\LPTheme{textbook}` chọn nền sáng, lưới nhạt và bờ rõ. `\LPTheme{obsidian}` dùng nền tối. `\LPTheme{classicbw}` phân biệt bờ, đường chiếu, đường mức, đường đỡ và phần nghiệm bằng nét. `\LPTheme{default}` trở về lựa chọn mặc định của preset. Hiệu lực theo nhóm TeX. Có thể chọn riêng một hình bằng `theme=...`.

```latex
\LPDefineTheme{handout}[sgk-vietnam]{grid=false,line-style={draw=lpEdge,line width=.9pt}}
\LPTheme{handout}
\LinAlgDrawRegion{R}[print=true]
```

Theme tùy biến nhận nhóm khóa kiểu nền, lưới, trục, bờ, gạch, tô miền, chiếu, đỉnh, nhãn, điểm thử và đường mức. Các màu dùng trong kiểu vẽ là `lpPaper`, `lpInk`, `lpEdge`, `lpAccent`, `lpWarn`, `lpMuted` và `lpHatch`. Khi lớp đầu tiên khóa khung, các lớp sau kế thừa theme. `theme` trong style hoặc lời gọi có thể đổi kiểu của lớp đó. `print=true` áp kiểu nét in xám sau các thiết lập trình bày, đồng thời giữ tùy chọn hiện/ẩn các lớp.

<a id="lptikz-cornell"></a>
##### `\LPTikzCornellSetup`

Gọi `\LPTikzCornellSetup{chiều rộng}{chiều cao}` ở đầu nội dung `\CornellGeoPad` hoặc ô hình của `\CornellGeoSplit`, trước khi vẽ hoặc xuất tọa độ. Dùng đúng kích thước truyền cho container. Adapter lấy bảng màu Cornell nếu có. Trong `minipage` thông thường có thể dùng cùng lệnh ở đầu `tikzpicture`.

```latex
\CornellGeoPad[width=5.5cm,height=5cm,grid=none,auto-fit=false]{%
  \LPTikzCornellSetup{5.5cm}{5cm}%
  \LinAlgDrawRegion{R}[window={-1:5,-1:5}]%
}
```

<a id="lptikzdrawobjective"></a>
##### `\LinAlgDrawObjective`

**Mục đích.** Vẽ các đường mức và hướng tăng của hàm mục tiêu.

**Cú pháp.**

```latex
\LinAlgDrawObjective{id}[khóa=giá_trị]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| `id` | ID | Rỗng hoặc không đặt | Khi bỏ đối số vị trí | Đích nếu bỏ đối số vị trí. |
| `preset` | Tên preset | `sgk-vietnam` | Không | sgk-vietnam, exam-bw, modern-color hoặc beamer-slide. |
| `style` | Tên mẫu | Rỗng hoặc không đặt | Không | Mẫu đã lưu bằng LPTikzDefineStyle. |
| `window` | Hai khoảng hữu tỉ hoặc auto | `auto` | Không | Nhập {xmin:xmax,ymin:ymax}. |
| `window-padding` | Số không âm, phần trăm mỗi phía | `25` | Không | Nới khung tự tìm. |
| `width` | Kích thước TeX hoặc auto | `auto; 7.5cm nếu là hình riêng và cả hai kích thước auto` | Không | Chiều rộng hình. |
| `height` | Kích thước TeX hoặc auto | `auto` | Không | Chiều cao hình. |
| `max-width` | Độ dài dương hoặc `auto` | `\linewidth` | Không | Ngân sách ngang gồm phần chừa cho nhãn. |
| `max-height` | Độ dài dương hoặc `auto` | `.75\textheight` | Không | Ngân sách dọc gồm phần chừa cho nhãn. |
| `x-unit` | Độ dài dương hoặc `auto` | `auto` | Không | Chiều dài mong muốn cho một đơn vị dữ liệu trên trục ngang. |
| `y-unit` | Độ dài dương hoặc `auto` | `auto` | Không | Chiều dài mong muốn cho một đơn vị dữ liệu trên trục dọc. |
| `auto-origin` | Boolean | `false` | Không | Buộc lấy gốc vào phạm vi khi tự chọn khung từ các đỉnh. |
| `aspect-ratio` | equal, auto | `equal` | Không | equal giữ đơn vị hai trục. auto cho tỉ lệ độc lập nếu đủ kích thước. |
| `axes` | Boolean | `true` | Không | Vẽ hai trục nếu nằm trong khung. |
| `grid` | Boolean | `false` | Không | Vẽ lưới. |
| `tick-step` | auto, none, hoặc {dx,dy} | `auto` | Không | Bước vạch dương trên hai trục. |
| `stagger-ticks` | Boolean | `true` | Không | So le nhãn hữu tỉ khi hai vị trí gần nhau. |
| `caption` | LaTeX | Rỗng hoặc không đặt | Không | Chú thích cho hình riêng. |
| `align` | left, center, right | `left` | Không | Căn hình riêng. |
| `axis-style` | Danh sách tùy chọn TikZ, theo preset | `->,semithick,black` | Không | Trục và lưới |
| `grid-style` | Danh sách tùy chọn TikZ, theo preset | `gray!25,thin` | Không | Trục và lưới |
| `tick-label-style` | Tùy chọn TikZ, theo preset | `font=\scriptsize,inner sep=1pt,fill=white` | Không | Nhãn đường, đường dóng và nhãn trục |
| `show-gradient` | Boolean | `true` | Không | Vẽ hướng tăng của hàm. |
| `levels` | Danh sách | `0,max,min` | Không | Các mức hữu tỉ, max, min hoặc all-vertices. |
| `level-mode` | `all` hoặc `beamer` | `all` | Không | Vẽ toàn bộ danh sách hoặc hiện một mức trên mỗi overlay trong Beamer. |
| `gradient-mode` | `data` hoặc `normal` | `data` | Không | Chiếu véc-tơ dữ liệu hoặc vẽ hướng tăng vuông góc với đường mức trên trang. |
| `support-line-style` | Tùy chọn TikZ | Theo theme | Không | Kiểu đường đỡ hoặc đường giới hạn. |
| `badge-style` | Tùy chọn TikZ | Theo theme | Không | Kiểu thẻ giá trị và tập nghiệm tối ưu. |
| `level-line-style` | Tùy chọn TikZ | `dashed,red!75!black,thick` | Không | Nét đường mức thông thường. |
| `optimal-line-style` | Tùy chọn TikZ | `very thick,red` | Không | Nét cực trị đạt được. |
| `highlight-optimal` | Boolean | `true` | Không | Nhấn vị trí hoặc cạnh tối ưu. |
| `label-values` | Boolean | `true` | Không | Ghi giá trị F trên đường mức. |
| `line-label-style` | Tùy chọn TikZ, theo preset | `font=\small,fill=white,fill opacity=.85,text opacity=1,inner sep=1.5pt` | Không | Nhãn đường, đường dóng và nhãn trục |


**Đầu ra.** Không tạo ID toán học; kết xuất hoặc cấu hình theo mục đích.

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{lpcompute}
\begin{document}
\LPIneqSystem{odR}[ineq={x+y<=3,x>=0,y>=0}]
\LPOptimize{od}[region=odR,obj={2*x+y}]
\LinAlgDrawObjective{od}[levels={2,max},align=center]
\end{document}
```

**Kết quả trên PDF.** In hai đường mức $F=2$ và $F=6$, cùng hướng tăng và điểm tối ưu $(3;0)$.

<a id="lptikzdrawlattice"></a>
`levels={max,min}` dùng cực trị nếu đạt, hoặc `sup`/`inf` nếu hữu hạn và không đạt. Cận không đạt có đường giới hạn, không có thẻ nghiệm đạt. Với miền thực, phần nghiệm trên cạnh, tia hoặc đường được nhấn nét, các đầu mút thật dùng chấm đặc hoặc vòng rỗng. Với miền nguyên, dấu tối ưu chỉ điểm đại diện do bộ giải trả về. Hàm hằng không có mũi tên. Để làm các hình tuần tự trên giấy, dùng cùng `window` và kích thước, thay `levels` trong từng hình.

##### `\LinAlgDrawLattice`

**Mục đích.** Vẽ và đếm điểm nguyên thỏa bộ lọc trong miền nghiệm.

**Cú pháp.**

```latex
\LinAlgDrawLattice{id}[khóa=giá_trị]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| `id` | ID | Rỗng hoặc không đặt | Khi bỏ đối số vị trí | Đích nếu bỏ đối số vị trí. |
| `preset` | Tên preset | `sgk-vietnam` | Không | sgk-vietnam, exam-bw, modern-color hoặc beamer-slide. |
| `style` | Tên mẫu | Rỗng hoặc không đặt | Không | Mẫu đã lưu bằng LPTikzDefineStyle. |
| `window` | Hai khoảng hữu tỉ hoặc auto | `auto` | Với miền không bị chặn | Nhập {xmin:xmax,ymin:ymax}. |
| `window-padding` | Số không âm, phần trăm mỗi phía | `25` | Không | Nới khung tự tìm. |
| `width` | Kích thước TeX hoặc auto | `auto; 7.5cm nếu là hình riêng và cả hai kích thước auto` | Không | Chiều rộng hình. |
| `height` | Kích thước TeX hoặc auto | `auto` | Không | Chiều cao hình. |
| `max-width` | Độ dài dương hoặc `auto` | `\linewidth` | Không | Ngân sách ngang gồm phần chừa cho nhãn. |
| `max-height` | Độ dài dương hoặc `auto` | `.75\textheight` | Không | Ngân sách dọc gồm phần chừa cho nhãn. |
| `x-unit` | Độ dài dương hoặc `auto` | `auto` | Không | Chiều dài mong muốn cho một đơn vị dữ liệu trên trục ngang. |
| `y-unit` | Độ dài dương hoặc `auto` | `auto` | Không | Chiều dài mong muốn cho một đơn vị dữ liệu trên trục dọc. |
| `auto-origin` | Boolean | `false` | Không | Buộc lấy gốc vào phạm vi khi tự chọn khung từ các đỉnh. |
| `aspect-ratio` | equal, auto | `equal` | Không | equal giữ đơn vị hai trục. auto cho tỉ lệ độc lập nếu đủ kích thước. |
| `axes` | Boolean | `true` | Không | Vẽ hai trục nếu nằm trong khung. |
| `grid` | Boolean | `false` | Không | Vẽ lưới. |
| `tick-step` | auto, none, hoặc {dx,dy} | `auto` | Không | Bước vạch dương trên hai trục. |
| `stagger-ticks` | Boolean | `true` | Không | So le nhãn hữu tỉ khi hai vị trí gần nhau. |
| `caption` | LaTeX | Rỗng hoặc không đặt | Không | Chú thích cho hình riêng. |
| `align` | left, center, right | `left` | Không | Căn hình riêng. |
| `axis-style` | Danh sách tùy chọn TikZ, theo preset | `->,semithick,black` | Không | Trục và lưới |
| `grid-style` | Danh sách tùy chọn TikZ, theo preset | `gray!25,thin` | Không | Trục và lưới |
| `tick-label-style` | Tùy chọn TikZ, theo preset | `font=\scriptsize,inner sep=1pt,fill=white` | Không | Nhãn đường, đường dóng và nhãn trục |
| `filter` | feasible, interior, boundary | `feasible` | Không | Lọc tất cả điểm khả thi, nội thất hoặc biên khả thi. |
| `point-style` | Tùy chọn TikZ | `circle,fill=blue!75!black,inner sep=1.2pt` | Không | Kiểu chấm điểm nguyên. |
| `show-coords` | Boolean | `false` | Không | Ghi tọa độ cạnh chấm nguyên. |
| `optimize-obj` | ID | Rỗng hoặc không đặt | Không | Hàm mục tiêu hoặc kết quả tối ưu cùng miền. |
| `count-into` | Macro | Rỗng hoặc không đặt | Không | Nhận số điểm được lọc. |
| `optimal-line-style` | Tùy chọn TikZ | `very thick,red` | Không | Nét cực trị đạt được. |
| `vertex-label-style` | Tùy chọn TikZ, theo preset | `font=\small,fill=white,fill opacity=.85,text opacity=1,inner sep=1.5pt` | Không | Điểm hoặc giao điểm và nhãn |


**Đầu ra.** Vẽ điểm trong khung và gán tổng số điểm đã lọc nếu có count-into.

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX\usepackage[T5]{fontenc}\fi
\usepackage{lpcompute}
\begin{document}
\LPIneqSystem{lat}[ineq={x+y<=3,x>=0,y>=0}]
\LinAlgDrawLattice{lat}[filter=feasible,count-into=\Count]
\par Số điểm nguyên: \Count.
\end{document}
```

**Kết quả trên PDF.** In 10 chấm nguyên và dòng đếm `10`.

<a id="lptikztestpoint"></a>
##### `\LinAlgTestPoint`

**Mục đích.** Chấm điểm thử và đánh dấu điểm thỏa hoặc vi phạm hệ bất phương trình.

**Cú pháp.**

```latex
\LinAlgTestPoint{id}[khóa=giá_trị]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| `id` | ID | Rỗng hoặc không đặt | Khi bỏ đối số vị trí | Đích nếu bỏ đối số vị trí. |
| `preset` | Tên preset | `sgk-vietnam` | Không | sgk-vietnam, exam-bw, modern-color hoặc beamer-slide. |
| `style` | Tên mẫu | Rỗng hoặc không đặt | Không | Mẫu đã lưu bằng LPTikzDefineStyle. |
| `window` | Hai khoảng hữu tỉ hoặc auto | `auto` | Không | Nhập {xmin:xmax,ymin:ymax}. |
| `window-padding` | Số không âm, phần trăm mỗi phía | `25` | Không | Nới khung tự tìm. |
| `width` | Kích thước TeX hoặc auto | `auto; 7.5cm nếu là hình riêng và cả hai kích thước auto` | Không | Chiều rộng hình. |
| `height` | Kích thước TeX hoặc auto | `auto` | Không | Chiều cao hình. |
| `max-width` | Độ dài dương hoặc `auto` | `\linewidth` | Không | Ngân sách ngang gồm phần chừa cho nhãn. |
| `max-height` | Độ dài dương hoặc `auto` | `.75\textheight` | Không | Ngân sách dọc gồm phần chừa cho nhãn. |
| `x-unit` | Độ dài dương hoặc `auto` | `auto` | Không | Chiều dài mong muốn cho một đơn vị dữ liệu trên trục ngang. |
| `y-unit` | Độ dài dương hoặc `auto` | `auto` | Không | Chiều dài mong muốn cho một đơn vị dữ liệu trên trục dọc. |
| `auto-origin` | Boolean | `false` | Không | Buộc lấy gốc vào phạm vi khi tự chọn khung từ các đỉnh. |
| `aspect-ratio` | equal, auto | `equal` | Không | equal giữ đơn vị hai trục. auto cho tỉ lệ độc lập nếu đủ kích thước. |
| `axes` | Boolean | `true` | Không | Vẽ hai trục nếu nằm trong khung. |
| `grid` | Boolean | `false` | Không | Vẽ lưới. |
| `tick-step` | auto, none, hoặc {dx,dy} | `auto` | Không | Bước vạch dương trên hai trục. |
| `stagger-ticks` | Boolean | `true` | Không | So le nhãn hữu tỉ khi hai vị trí gần nhau. |
| `caption` | LaTeX | Rỗng hoặc không đặt | Không | Chú thích cho hình riêng. |
| `align` | left, center, right | `left` | Không | Căn hình riêng. |
| `axis-style` | Danh sách tùy chọn TikZ, theo preset | `->,semithick,black` | Không | Trục và lưới |
| `grid-style` | Danh sách tùy chọn TikZ, theo preset | `gray!25,thin` | Không | Trục và lưới |
| `tick-label-style` | Tùy chọn TikZ, theo preset | `font=\scriptsize,inner sep=1pt,fill=white` | Không | Nhãn đường, đường dóng và nhãn trục |
| `points` | Danh sách Name(x,y) | Rỗng hoặc không đặt | Có | Các điểm thử với tọa độ hữu tỉ. |
| `auto-verify` | Boolean | `true` | Không | Đánh dấu thỏa hay vi phạm hệ. |
| `pass-style` | Tùy chọn TikZ | `text=green!40!black` | Không | Nhãn điểm đạt. |
| `fail-style` | Tùy chọn TikZ | `text=red!75!black` | Không | Nhãn điểm vi phạm. |
| `vertex-style` | Tùy chọn TikZ, theo preset | `circle,draw=black,fill=black,inner sep=1.25pt` | Không | Điểm hoặc giao điểm và nhãn |
| `vertex-label-style` | Tùy chọn TikZ, theo preset | `font=\small,fill=white,fill opacity=.85,text opacity=1,inner sep=1.5pt` | Không | Điểm hoặc giao điểm và nhãn |
| `vertex-labels` | name, coords, both, none | `name` | Không | Chọn nội dung nhãn đỉnh. |
| `show-projections` | Boolean | `false nếu không truyền tường minh` | Không | Vẽ dóng tọa độ và ghi giá trị trên trục. |
| `proj-style` | Tùy chọn TikZ, theo preset | `thin,densely dashed,gray` | Không | Nhãn đường, đường dóng và nhãn trục |


**Đầu ra.** Không tạo ID toán học; kết xuất hoặc cấu hình theo mục đích.

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{lpcompute}
\begin{document}
\LPIneqSystem{testR}[ineq={x+y<=3,x>=0,y>=0}]
\LinAlgTestPoint{testR}[points={O(0,0),N(4,1)},
  auto-verify=true]
\end{document}
```

**Kết quả trên PDF.** In nhãn có dấu kiểm cạnh $O$ và dấu chéo cạnh $N$.

<a id="export"></a>
#### Tích hợp hình có sẵn

<a id="lptikzexportcoords"></a>
##### `\LinAlgExportCoords`

**Mục đích.** Tạo tọa độ TikZ có tên để dùng trong các lệnh vẽ tiếp theo.

**Cú pháp.**

```latex
\LinAlgExportCoords{id}[khóa=giá_trị]
```

| Khóa | Kiểu và đơn vị | Mặc định | Bắt buộc | Hành vi |
| --- | --- | --- | --- | --- |
| `id` | ID | Rỗng hoặc không đặt | Khi bỏ đối số vị trí | Đích nếu bỏ đối số vị trí. |
| `prefix` | Tiền tố chữ | Rỗng hoặc không đặt | Không | Ghép trước nhãn tọa độ xuất. |


**Đầu ra.** Xuất tên đỉnh vào hình đang mở, kể cả đỉnh mở; dữ liệu toán học giữ nguyên.

**Ví dụ độc lập.**

```latex
\documentclass{article}
\usepackage{lpcompute}
\begin{document}
\LPIneqSystem{exR}[ineq={x+y<=3,x>=0,y>=0}]
\begin{tikzpicture}
  \LinAlgExportCoords{exR}[prefix=r-]
  \draw[thick] (r-O)--(r-A)--(r-B)--cycle;
\end{tikzpicture}
\end{document}
```

**Kết quả trên PDF.** In viền tam giác do `\draw` vẽ từ ba tọa độ đã xuất.




### 6.5. Bảng Đồng bộ Lệnh Vẽ & Theme Chuẩn (`design-013` — Phương án A)
| Nhóm | Lệnh chuẩn mới (`\LinAlg*`) | Lệnh cũ tương thích (`\LP*`) |
|---|---|---|
| **Theme & Cấu hình** | `\LPTheme`, `\LPDefineTheme`, `\LPThemeStyle` | — |
| **Vẽ & Xuất tọa độ** | `\LinAlgDrawRegion`, `\LinAlgDrawSystem`, `\LinAlgDrawParamLine`, `\LinAlgDrawStep`, `\LinAlgDrawObjective`, `\LinAlgDrawLattice`, `\LinAlgExportCoords` | `\LinAlgDrawRegion`, `\LinAlgDrawSystem`, `\LinAlgDrawParamLine`, `\LinAlgDrawStep`, `\LinAlgDrawObjective`, `\LinAlgDrawLattice`, `\LinAlgExportCoords` |

---

### 6.6. Bảng Alias Tiền tố Chuẩn `\LinAlg*` Toàn gói (`design-013` N2)
Mọi lệnh lõi, truy xuất, sư phạm và đồ họa đều có tên chuẩn `\LinAlg*` (giữ `\LP*` làm alias tương thích):

| Nhóm | Lệnh chuẩn mới (`\LinAlg*`) | Lệnh cũ tương thích (`\LP*`) |
|---|---|---|
| **Khởi tạo & Giải** | `\LinAlgSolve`, `\LinAlgSystem`, `\LinAlgIneqSystem`, `\LinAlgObjective`, `\LinAlgMatrix`, `\LinAlgOptimize` | `\LPSolve`, `\LPSystem`, `\LPIneqSystem`, `\LPObjective`, `\LPMatrix`, `\LPOptimize` |
| **Truy xuất** | `\LinAlgVal`, `\LinAlgPrint`, `\LinAlgGet` | `\LPVal`, `\LPPrint`, `\LPGet` |
| **Sư phạm & Trình bày** | `\LinAlgPrintMatrix`, `\LinAlgPrintVertexList`, `\LinAlgPrintVertexTable`, `\LinAlgExplainRegionSteps`, `\LinAlgPrintGaussSteps`, `\LinAlgPrintParamDiscussion`, `\LinAlgCasioSystemKeys`, `\LinAlgBalanceChemEq` | `\LPPrintMatrix`, `\LPPrintVertexList`, `\LPPrintVertexTable`, `\LPExplainRegionSteps`, `\LPPrintGaussSteps`, `\LPPrintParamDiscussion`, `\LPCasioSystemKeys`, `\LPBalanceChemEq` |
| **Đồ họa bổ sung** | `\LinAlgTestPoint` | `\LinAlgTestPoint` |

---

<a id="sec-7-diagnostics"></a>
<a id="diagnostics"></a>
### Chuẩn Theme & Cầu nối `.cls` (`design-015`)
- **Bộ 4+1 Theme chuẩn (`kebab-case`, tự nhận `_` → `-`):** `sgk-vietnam` (mặc định), `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, và `class-sync`.
- **API thống nhất:** `\LinAlgTheme{<tên>}` (đổi cục bộ trong nhóm TeX), `\LinAlgTheme*{<tên>}` (đổi toàn cục), và `\LinAlgDefineTheme{<tên>}[<base>]{<keys>}` (kế thừa từ `<base>`, mặc định `sgk-vietnam`).
- **Cầu nối `.cls` (`class-sync`):** Khi bộ thiết kế sách `.cls` định nghĩa Layer 1 Semantic Tokens (`tcCanvas`, `tcInk`, `tcPrimary`, `tcSecondary`, `tcAccent`, `tcHighlight`, `tcMuted`, `tcAxis`, `tcGrid`, `\tcClassBWMode`, `\tcClassLineWidth`, `\tcClassLabelFont`) và đặt `\tcClassThemeActive`, gói tự động đồng bộ theo `.cls` tại `begindocument`.

## 7. Danh mục Mã Chẩn đoán (`l3msg` — module `lpcompute`)

### Danh mục 24 Mã Thông báo Lỗi (`src/lpcompute-msg.code.tex`)

| Nhóm | Mã lỗi (`module lpcompute`) | Ý nghĩa chính |
|---|---|---|
| **Định danh & Cú pháp** | `duplicate-id`, `invalid-id`, `missing-id`, `dual-target-conflict`, `unknown-id`, `unknown-key`, `missing-required-key`, `conflicting-keys`, `invalid-syntax`, `invalid-property` | Trùng/thiếu/sai định dạng ID, xung đột khóa hoặc thuộc tính đọc không hợp lệ |
| **Giải tích & Ma trận** | `unsolved-object`, `division-by-zero`, `nonlinear-expression`, `matrix-dim-mismatch`, `matrix-not-square`, `matrix-singular`, `cramer-not-applicable`, `invalid-number`, `solver-unavailable` | Đối tượng chưa giải, chia 0, biểu thức phi tuyến hoặc điều kiện ma trận không thỏa |
| **Ứng dụng & Đồ họa** | `casio-unsupported-size`, `chem-ambiguous-balance`, `tikz-invalid-context`, `tikz-conflicting-window`, `short-answer-overflow` | Kích thước Casio/cân bằng hóa học mơ hồ, sai ngữ cảnh/khung nhìn TikZ hoặc tràn trả lời ngắn |


<a id="sec-8-pitfalls"></a>
<a id="notes"></a>
## 8. Bẫy Thường gặp, Giới hạn & Tương thích

<a id="gotchas"></a>
### Các điểm dễ nhầm

| Tình huống | Cách đọc và sử dụng |
| --- | --- |
| Dấu bất phương trình | Hệ số công bố đã chuẩn hóa về ≤ hoặc <. Đọc rel để lấy dấu ban đầu. |
| Biên ngặt | Đỉnh mở thuộc bao đóng, không thỏa hệ gốc. |
| Thứ tự đỉnh | Đa giác ngược chiều kim đồng hồ, ưu tiên gốc nếu có. Các đỉnh suy biến sắp từ điển. |
| Thứ tự biến | vars quyết định vị trí hệ số và trục. Với hệ thường, auto lấy thứ tự gặp biến. |
| Phân số và dấu âm | Nhập p/q hoặc thập phân với dấu chấm. Bọc giá trị âm/phân số trong ngoặc khi ghép phép nhân hay lũy thừa. |
| Cận và cực trị | unattained có sup hoặc inf ở miền thực, không có max hoặc min. |
| Hình hiện hành | Đặt khung và kích thước ở lớp đầu. caption và align chỉ dùng cho hình riêng. Khi dịch khung quá xa để TikZ dùng số thô, nối bằng tên tọa độ đã xuất. |
| Beamer | Khai báo miền ngoài frame để tái sử dụng qua các lần hiện. |
| Điểm nguyên | Miền bị chặn đếm toàn bộ dù hình chỉ hiển thị một phần. Miền không bị chặn cần khung tường minh. |
| Khảo thí | Bản mã này chưa cung cấp API khảo thí. |


> [!WARNING]
> Kiểm tra trạng thái trước khi đưa giá trị tối ưu vào lời giải hoặc đáp án.

<a id="coverage"></a>
### Đối chiếu mã nguồn

| Đơn vị đếm | Mã nguồn | Kiểm kê |
| --- | --- | --- |
| Lệnh công khai (`\LinAlg*` + `\LP*`) | 60 | 60 |
| Môi trường do gói đăng ký | 0 | 0 |
| Lệnh TikZ và cấu hình đồ họa | 13 | 13 |
| Lệnh trình bày và ứng dụng | 8 | 8 |
| Họ l3keys | 9 | 9 |
| Khóa cấp một l3keys, tính theo từng họ | 45 | 45 |
| Khóa TikZ tĩnh và mẫu động | 74 + 1 | 74 + 1 |
| Nhóm enum/nhánh trong bảng phân loại | 34 | 34 |


Độ phủ 100% ở đây tính theo tên khai báo và mẫu khóa. Các trường theo chỉ số hoặc tên đỉnh được ghi theo mẫu vì số trường thực tế tùy dữ liệu.


Đã biên dịch 31 tài liệu trên cả pdfLaTeX, XeLaTeX và LuaLaTeX. Bộ kiểm tra gồm ví dụ khởi động, một ví dụ độc lập cho mỗi lệnh và ba kịch bản thực chiến.

