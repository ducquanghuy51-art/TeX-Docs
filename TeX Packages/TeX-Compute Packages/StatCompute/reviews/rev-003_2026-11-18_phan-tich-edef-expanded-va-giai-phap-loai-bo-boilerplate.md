# BÁO CÁO PHÂN TÍCH KỸ THUẬT & ĐỀ XUẤT CẢI TIẾN KIẾN TRÚC
## Lý giải việc phải dùng `\edef` / `\expanded{\noexpand...}` và Giải pháp Loại bỏ Boilerplate cho `fastStats.sty`

- **Mã tài liệu:** `rev_03_2026-11-18`
- **Ngày lập:** `2026-11-18`
- **Mã nguồn đối chiếu:**
  - `module2/faststats-m2-irexport.code.tex` (Dòng 1–919)
  - `examples/ex_15_theme_engine_tikz/ex_15_2026-11-18_showcase_5_phong_cach_theme_tikz.tex`

---

## PHẦN 1: GIẢI PHẪU KỸ THUẬT — VÌ SAO PHẢI DÙNG `\edef` VÀ `\expanded{\noexpand...}`?

Trong quá trình tích hợp chuỗi IR của `fastStats.sty` vào `TikZ` thuần ở `ex_14` và `ex_15`, ta buộc phải viết hai mẫu boilerplate sau:
1. `\edef\rects{\StatExportHistRects{diem_thi}}` trước vòng lặp `\foreach \a/\b/\h in \rects`
2. `\expanded{\noexpand\draw[stat line] plot coordinates { \StatExportOgiveCoords{id=diem_thi, y=freq} };}`

Nguyên nhân gốc rễ không nằm ở lỗi tính toán của `fastStats.sty`, mà đến từ **cơ chế quét token (token scanning) không tự mở rộng** của `pgffor` (`\foreach`) và `TikZ` (`plot coordinates`):

### 1. Cơ chế của `\foreach` (`pgffor`) với `\edef\rects{...}`
- Nếu người dùng viết trực tiếp:
  ```latex
  \foreach \a/\b/\h in {\StatExportHistRects{diem_thi}} { ... }
  ```
  Bộ phân tích của `pgffor` nhìn thấy cặp ngoặc nhọn `{...}` sau từ khóa `in`, nên nó **tách các phần tử theo dấu phẩy `,` TRƯỚC KHI mở rộng macro bên trong**. Vì bên trong `{...}` lúc này chỉ có một token lệnh `\StatExportHistRects` và một đối số `{diem_thi}` (không chứa dấu `,` nào ở cấp ngoài), `pgffor` coi toàn bộ `\StatExportHistRects{diem_thi}` là **1 phần tử duy nhất**. Khi gán vào `\a/\b/\h`, do không thấy dấu `/`, biến `\b` và `\h` nhận giá trị rỗng hoặc nguyên chuỗi lệnh, gây lỗi biên dịch ngay lập tức.
- Ngược lại, khi viết `\foreach \a/\b/\h in \rects`, `pgffor` thấy sau `in` là một **macro đơn** (không có `{...}` bao ngoài), nên nó chủ động gọi `\expandafter` để mở rộng `\rects` thành `0/2/4, 2/4/10, ...` rồi mới tách theo `,` và `/`.
- Do đó, người dùng buộc phải tự chèn `\edef\rects{\StatExportHistRects{diem_thi}}` để ép TeX mở rộng hàm expandable của `fastStats` ra chuỗi token thô trước khi đưa cho `\foreach`.

### 2. Cơ chế của `TikZ` (`plot coordinates`) với `\expanded{\noexpand\draw ...}`
- Nếu người dùng viết trực tiếp:
  ```latex
  \draw[stat line] plot coordinates { \StatExportOgiveCoords{id=diem_thi, y=freq} };
  ```
  Khác với `\addplot coordinates { ... }` của `pgfplots` (có bước tiền xử lý mở rộng chuỗi tọa độ), lệnh `plot coordinates { ... }` của **TikZ thuần** dùng bộ quét token thô để tìm ký tự `(` và `)` ngay bên trong `{ ... }`. Khi token đầu tiên mà bộ quét gặp là `\StatExportOgiveCoords` (thay vì `(`), TikZ lập tức dừng và báo lỗi:
  > `! Package tikz Error: Cannot parse this coordinate.`
- Bọc trong `\expanded{\noexpand\draw ...}` là thủ thuật ép TeX chạy một lượt mở rộng hoàn toàn trên `\StatExportOgiveCoords{...}` để biến nó thành `(0, 0) (2, 4) ...` **trước khi** `\draw` bắt đầu phân tích cú pháp, đồng thời `\noexpand` bảo vệ `\draw` không bị mở rộng sớm.

---

## PHẦN 2: ĐIỀU NÀY CHỈ RA VẤN ĐỀ GÌ CỦA GÓI `fastStats.sty` HIỆN TẠI?

Việc người dùng cuối phải tự viết `\edef` và `\expanded{\noexpand...}` phơi bày **4 hạn chế về mặt công thái học (ergonomics) và thiết kế cầu nối** của `fastStats.sty` hiện tại:

1. **Khoảng cách giữa tầng `expl3` và Document API (Missing Setter Key `to=`):**
   - Trong `module2/faststats-m2-irexport.code.tex`, đội ngũ phát triển **đã viết sẵn** đầy đủ các hàm gán biến chuẩn `expl3` dạng `:nnnN` (ví dụ `\faststats_export_hist_rects:nnnN {#1}{#2}{#3}#4`), nhưng ở tầng lệnh người dùng (`\NewExpandableDocumentCommand \StatExport...`) lại **không hỗ trợ khóa `to=<macro>`** (qua kiểm tra mã nguồn, `irexport.code.tex` hoàn toàn chưa có `to=`). Kết quả là người dùng phổ thông phải dùng primitive TeX bậc thấp (`\edef`, `\expanded`, `\noexpand`) thay vì cú pháp khai báo sạch sẽ.
2. **Rủi ro gãy vỡ với `\edef` khi nhãn chứa ký tự đặc biệt hoặc định dạng:**
   - `\edef` mở rộng *mọi thứ* bên trong một cách không kiểm soát. Nếu nhãn dữ liệu phân loại (`categorical`) chứa lệnh định dạng (như `\textbf{Giỏi}`) hoặc ký tự đặc biệt TeX dưới `pdflatex` (`inputenc`/`vietnam`), `\edef\pies{\StatExportPieAngles{...}}` có thể bị lỗi hoặc làm hỏng chuỗi. Trong khi đó, hàm `:nnnN` nội bộ dùng `\tl_set:Nx` an toàn hơn hoặc có thể bảo vệ token nhãn qua `\exp_not:n`.
3. **Thiếu các Bộ lặp chuyên dụng cho dữ liệu IR ở Nhóm 2.8:**
   - Nhóm 2.8 hiện có `\StatMapRows` (duyệt từng hàng dữ liệu gốc), nhưng lại **chưa có bộ lặp cho các cấu trúc IR phái sinh** như các hình chữ nhật Histogram (`a/b/h`), cung quạt tròn (`start/end/span/pct/label`), hay đoạn bậc thang (`a/b/F`). Người dùng buộc phải tự xuất chuỗi rồi tự dùng `\edef` + `\foreach` để tách lại một lần nữa — vừa dư thừa bước parse, vừa dễ lỗi.
4. **Chuỗi IR `StepCDF` chứa `-inf` / `+inf` chưa thân thiện trực tiếp với `TikZ`:**
   - `\StatExportStepCDF` xuất literal `-inf` và `+inf` ở hai đầu mút. Ngay cả khi đã `\edef`, người dùng vẫn phải tự viết thêm nhánh `\def\minf{-inf}\ifx\xa\minf...` trong vòng lặp mới vẽ được trên hệ trục `TikZ`.

---

## PHẦN 3: ĐỀ XUẤT CÁC PHƯƠNG ÁN XỬ LÝ TRIỆT ĐỂ

Để người dùng **không bao giờ phải viết `\edef`, `\expanded`, hay `\noexpand` nữa**, có 4 phương án xử lý theo mức độ từ ít xâm lấn nhất đến khép kín hoàn toàn:

### Phương án 1: Bổ sung khóa `to=<macro>` cho các lệnh `\StatExport...` *(Ít xâm lấn nhất — Triển khai ngay)*
- **Cơ chế:** Chuyển các lệnh `\StatExport...` (hoặc thêm biến thể/kiểm tra `to=`) sao cho:
  - Khi **không có `to=`**, giữ nguyên hành vi Expandable hiện tại (tương thích ngược 100% với `pgfplots` `\addplot`).
  - Khi **có `to=\rects`**, gọi thẳng hàm `:nnnN` đã có sẵn trong `irexport.code.tex` để gán kết quả vào `\rects`.
- **Trải nghiệm người dùng sau cải tiến:**
  ```latex
  \StatExportHistRects{id=diem_thi, to=\rects}
  \foreach \a/\b/\h [count=\i] in \rects {
    \path[stat bar=\i] (\a,0) rectangle (\b,\h);
  }
  ```
- **Lưu ý kỹ thuật:** Vì `\NewExpandableDocumentCommand` không được chứa phép gán biến (`\tl_set:Nx`) nếu muốn giữ tính expandable ở mọi nơi, cách chuẩn `expl3` là giữ `\StatExport...` ở dạng expandable thuần túy **và** cung cấp cặp lệnh protected `\StatSaveExport...` (hoặc một lệnh đa năng `\StatTo\rects{\StatExportHistRects{diem_thi}}` dùng `\tl_set:Nx` bên trong). Thực tế, một lệnh tổng quát:
  ```latex
  \NewDocumentCommand{\StatSet}{m m}{\tl_set:Nx #1 {#2}}
  ```
  đã thay thế sạch sẽ `\edef` bằng cú pháp LaTeX3 chuẩn (`\StatSet\rects{\StatExportHistRects{diem_thi}}`), nhưng vẫn còn bước trung gian biến tạm.

### Phương án 2: Bổ sung các Bộ lặp Cấu trúc IR chuyên biệt ở Nhóm 2.8 *(Khuyến nghị cao nhất cho TikZ thuần)*
- **Cơ chế:** Áp dụng đúng kiến trúc của `\StatMapRows` (vốn đã chạy cực kỳ mượt và không cần `\edef` hay `\foreach`) để bổ sung 3 bộ lặp Protected tiêu thụ trực tiếp dữ liệu từ bộ nhớ `fastStats` (không qua trung gian chuỗi slash-delimited):
  - `\StatMapHistRects{id=..., y=..., round=...}{<body>}` (bơm `#1=i`, `#2=a_i`, `#3=b_i`, `#4=h_i`)
  - `\StatMapPieSlices{id=..., start=..., round=...}{<body>}` (bơm `#1=i`, `#2=start`, `#3=end`, `#4=span`, `#5=percent`, `#6=label`)
  - `\StatMapStepCDF{id=..., xmin=..., xmax=..., round=...}{<body>}` (tự thay `-inf` $\to$ `xmin`, `+inf` $\to$ `xmax`, bơm `#1=i`, `#2=a_i`, `#3=b_i`, `#4=F_i`)
- **Trải nghiệm người dùng sau cải tiến (Sạch tuyệt đối, 0 boilerplate):**
  ```latex
  \StatMapHistRects{id=diem_thi}{
    \path[stat bar=#1] (#2,0) rectangle (#3,#4);
    \node[stat value label] at ({(#2+#3)/2},#4) {#4};
  }
  ```
  - **Ưu điểm vượt trội:** Không cần `\edef`, không cần `\foreach`, không bao giờ lỗi khi nhãn có ký tự `,` hoặc `/`, và luôn có sẵn chỉ số `#1` để đưa vào `stat bar=#1` của Theme Engine!

### Phương án 3: Bổ sung Cầu nối Vẽ Tọa độ Tự mở rộng cho `TikZ` (`\StatPlotCoords` / TikZ Key `stat coords`)
- **Cơ chế:** Thay vì bắt người dùng tự viết `\expanded{\noexpand\draw[stat line] plot coordinates { \StatExportOgiveCoords{...} };}`, gói `fastStats` (hoặc module phụ trợ `faststats-tikz-bridge.code.tex`) cung cấp một lệnh cầu nối tự mở rộng bên trong bằng `expl3` (`\use:x` / `\tl_set:Nx`):
  ```latex
  \NewDocumentCommand{\StatPlotCoords}{O{} m}{%
    \tl_set:Nx \l__faststats_tmpa_tl { #2 }%
    \exp_args:Nnx \draw [#1] plot coordinates { \l__faststats_tmpa_tl };%
  }
  ```
  *(Hoặc ở dạng TikZ key `stat plot={...}` / `\StatDrawPlot[stat line, mark=*]{\StatExportOgiveCoords{id=diem_thi, y=freq}}`).*
- **Trải nghiệm người dùng sau cải tiến:**
  ```latex
  \StatPlotCoords[stat line, mark=*, mark options={stat point}]
    {\StatExportOgiveCoords{id=diem_thi, y=freq}}
  ```
  Không còn bất kỳ `\expanded` hay `\noexpand` nào trong tài liệu của người dùng.

### Phương án 4: Đóng gói thành Lớp Frontend `fastPlots` / Plotters một chạm *(Giải pháp Đích cuối)*
- **Cơ chế:** Kết hợp **Theme Engine (`rev_02`)** + **Auto-Scaling** + **Phương án 2 & 3** thành các lệnh vẽ biểu đồ cấp cao:
  - `\StatPlotHistogram[theme=sgk_bw, width=10cm, height=5cm]{diem_thi}`
  - `\StatPlotOgive[theme=modern_flat]{diem_thi}`
  - `\StatPlotPie[theme=cornell_pastel]{xep_loai}`
  - `\StatPlotScatter[theme=blueprint_dark]{biv_bp}`
  - `\StatPlotStepCDF[theme=blueprint_dark, xmin=0, xmax=4]{rv_bp}`
- Người dùng hoàn toàn làm việc ở mức ngữ nghĩa (chỉ định `id` và `theme`), không bao giờ phải đụng vào tầng IR trung gian trừ khi tự chế biểu đồ đặc biệt.

---

## PHẦN 4: BẢNG SO SÁNH & KHUYẾN NGHỊ TRIỂN KHAI

| Tiêu chí | PA 1: Khóa `to=` / `\StatSet` | PA 2: `\StatMapHistRects` / `PieSlices` / `StepCDF` | PA 3: Cầu nối `\StatPlotCoords` | PA 4: High-Level `fastPlots` |
|---|---|---|---|---|
| **Loại bỏ `\edef`** | Có | **Có hoàn toàn** | Có | **Có hoàn toàn** |
| **Loại bỏ `\expanded{\noexpand...}`** | Không | Có (cho Rects/Pie/CDF) | **Có hoàn toàn** | **Có hoàn toàn** |
| **Mức độ tự do vẽ TikZ** | Cao (tự viết `\foreach`) | Rất cao (tự viết thân `\path`) | Cao (tự chọn style `TikZ`) | Trung bình (theo mẫu dựng sẵn) |
| **Chi phí code trong `fastStats`** | Rất thấp (~15 dòng) | Thấp (~80 dòng trong `irexport`) | Rất thấp (~10 dòng) | Trung bình (module riêng) |
| **Tương thích ngược** | 100% | 100% | 100% | 100% |

### Khuyến nghị Lộ trình Thực thi
1. **Ngay lập tức (Low-hanging fruit):** Triển khai **Phương án 2** (`\StatMapHistRects`, `\StatMapPieSlices`, `\StatMapStepCDF`) trong `module2/faststats-m2-irexport.code.tex` và **Phương án 3** (`\StatPlotCoords`) trong module cầu nối `TikZ`. Chỉ với ~90 dòng `expl3`, toàn bộ `\edef` và `\expanded{\noexpand...}` trong `ex_14` và `ex_15` sẽ biến mất hoàn toàn.
2. **Dài hạn:** Xây dựng **Phương án 4** (`fastPlots.sty` hoặc `faststats-plots.code.tex`) tích hợp Theme Engine (`rev_02`) + Auto-Scaling để phục vụ giáo viên phổ thông chỉ bằng 1 dòng lệnh.
