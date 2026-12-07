# Báo cáo Đánh giá Toàn diện Cách Đặt tên Lệnh của 9 Dự án con `*Compute`

> **Mã tài liệu:** `rev-014` · **Ngày đánh giá:** `2026-12-02`  
> **Phạm vi:** Toàn bộ lệnh công khai (`\New*DocumentCommand`, `\ProvideDocumentCommand`, `\Declare*DocumentCommand`, `\NewCommandCopy`) và môi trường trong `src/` + `drivers/` của 9 dự án con.  
> **Tham chiếu liên quan:** [design-012](../design/design-012_2026-12-02_chuan-hoa-he-thong-api-va-tai-lieu-api.md) · [rev-013](./rev-013_2026-12-02_danh-gia-cau-truc-noi-dung-cac-file-api.md) · **Đặc tả chuẩn hóa:** [design-013_2026-12-02_chuan-hoa-quy-uoc-dat-ten-lenh-toan-du-an.md](../design/design-013_2026-12-02_chuan-hoa-quy-uoc-dat-ten-lenh-toan-du-an.md)

---

## 1. Bảng Đối chiếu Hiện trạng Đặt tên Lệnh của 9 Dự án con

Số liệu dưới đây được trích xuất trực tiếp từ mã nguồn `src/` và `drivers/` của từng dự án con:

| Gói (`.sty`) | Số lệnh công khai | Tiền tố chính / phụ | Tầng Truy xuất (`Access`) | Tầng Theme | Tầng Đồ họa (`TikZ` / `Plot`) | Tầng Khảo thí & Sư phạm | Cú pháp đối số chủ đạo & `l3keys` |
|---|---:|---|---|---|---|---|---|
| **FuncCompute** (`fastcalc`) | 49 *(+ wrapper)* | `\FastCalc*` (48), `\fastcalcTkzTab` (1) | `\FastCalcGet`, `\FastCalcGetFP`, `\FastCalcField` | `\FastCalcSetTheme`, `\FastCalcDefineTheme`, `\FastCalcTkzTabSetTheme` | `\FastCalcPlot*`, `\FastCalcTikz*`, `\FastCalcViewport*` | `\FastCalcTkzTab*`, `\FastCalcExportTable`, `\FastCalcQuerySolutionsAt` | `{key=val}{id}`, `*{id}{field}[\macro]`; `fastcalc / ...` |
| **GeoCompute** (`fastgeo`) | 156 *(+ 2 env: `GeoScope`, `geofigure`)* | `\Geo*` (109), `\GeoDraw*` (16), `\GeoAssert*` (14), `\GeoIf*` (11), `\GeoMark*` (6) | `\GeoVal`, `\GeoValP`, `\GeoValStrict`, `\GeoValCheck`, `\GeoPrint`, `\GeoGet` | `\GeoTheme`, `\GeoDefineTheme`, `\GeoThemeStyle` | `\GeoDraw*`, `\GeoExportTikZ`, `\GeoViewport`, `\GeoGrid` | `\GeoPrintLegend`, `\GeoLegendBox` | `{key=val}`, `[opts]{obj}`; `fastgeo / ...`, `geodraw*` |
| **GraphCompute** (`fastgraph`) | 42 | `\Graph*` (42) | `\GraphVal`, `\GraphPrint`, `\GraphGet` | `\GraphTikzDefineStyle` | `\GraphTikzSet`, `\GraphTikzDraw*`, `\GraphTikzExportCoords` | `\GraphBuildTrueFalse`, `\GraphPrintTrueFalseItems`, `\GraphFormatShortAnswer`, `\GraphExplainEuler` | `{id}[key=val]` (`g o`); `fastgraph / ...` |
| **LinAlgCompute** (`fastlinalg`) | 30 | `\LP*` (30) | `\LPVal`, `\LPPrint`, `\LPGet` | `\LPTheme`, `\LPDefineTheme`, `\LPTikzDefineStyle` | `\LPTikzSet`, `\LPTikzDraw*`, `\LPTikzExportCoords` | `\LPPrintGaussSteps`, `\LPExplainRegionSteps`, `\LPCasioSystemKeys` | `{id}[key=val]` (`g O{}`); `lpcompute/...` |
| **ProbCompute** (`fastprob`) | 44 | `\Prob*` (44) | `\ProbVal`, `\ProbPrint`, `\ProbGet` | `\ProbTheme`, `\ProbDefineTheme`, `\ProbTikzDefineStyle` | `\ProbTikzSet`, `\ProbTikzDraw*`, `\ProbTikzExportCoords` | `\ProbBuildTrueFalse`, `\ProbPrintTrueFalseItems`, `\ProbFormatShortAnswer`, `\ProbExplainBayes` | `{id}[key=val]` (`g O{}`); `fastprob/...` |
| **SeqCompute** (`fastseq`) | 50 *(11 alias `\SeqFin* -> \Fin*`)* | `\Seq*` (27), `\SeqFin*` (12), `\Fin*` (11) | `\SeqVal`, `\SeqPrint`, `\SeqGet` | `\SeqTikzDefineStyle` | `\SeqTikzSet`, `\SeqTikzPlot`, `\SeqTikz*`, `\FinTikz*` | `\SeqBuildTrueFalse`, `\SeqPrintTrueFalseItems`, `\SeqFormatShortAnswer`, `\SeqExplain*` | `{id}[key=val]`, `[key=val]`; `fastseq / ...` |
| **SetCompute** (`fastset`) | 50 *(9 alias `\SetLogic* -> \Logic*`, + `\ProvideDocumentCommand` `\mathbb`, `\varnothing`)* | `\Set*` (30), `\Logic*` (9), `\SetLogic*` (9) | `\SetVal`, `\SetPrint`, `\SetGet` | `\SetTikzThemeUse`, `\SetTikzThemeDefine` | `\SetTikz*`, `\LogicTikz*` (`\SetLogicTikz*`) | `\SetBuildTrueFalse`, `\SetPrintTrueFalseItems`, `\SetFormatShortAnswer`, `\LogicExplain` | `{id}[key=val]`; `fastset / ...` |
| **StatCompute** (`faststats`) | 193 *(+ getter sinh động, 7 alias)* | `\Stat*` (178), `\StatPlot*` (10), `\FastPlot*` (5, gồm `\FastPlotInternalSyncTheme`) | 85 getter rời (`\StatMean`...), `\StatGetMetrics`, `\StatGetRaw` | `\FastPlotSetTheme` / `\StatPlotSetTheme`, `\FastPlotDefineTheme` / `\StatPlotDefineTheme` | `\StatPlot*`, `\StatExportCoords` | `\StatExportSymbolicSteps`, `\StatExpr*` | `{key=val}` (shorthand `{id}`); `faststats / ...`, `fastplots / ...` |
| **TrigCompute** (`fasttrig`) | 41 | `\Trig*` (41) | `\TrigVal`, `\TrigPrint`, `\TrigGet` | `\TrigTikzDefineStyle` | `\TrigTikzSet`, `\TrigTikzDraw*`, `\TrigTikzExportCoords` | `\TrigBuildTrueFalse`, `\TrigPrintTrueFalseItems`, `\TrigFormatShortAnswer`, `\TrigExplain*` | `{id}[key=val]`; `fasttrig / ...` |

---

## 2. Phân tích 6 Điểm Bất đồng nhất Lớn

### 2.1. Lệch tiền tố, rò rỉ macro & không gian tên
- **4/9 gói đã sạch 1 tiền tố duy nhất:** `GeoCompute` (`\Geo*`), `GraphCompute` (`\Graph*`), `ProbCompute` (`\Prob*`), `TrigCompute` (`\Trig*`).
- **2/9 gói lệch tên gốc:**
  - `FuncCompute` (`fastcalc.sty`) dùng tiền tố dài `\FastCalc*` (mang chữ `Fast`), đồng thời còn sót `\fastcalcTkzTab` chữ thường ở đầu.
  - `LinAlgCompute` (`fastlinalg.sty`) vẫn dùng tiền tố lịch sử `\LP*` và không gian khóa `lpcompute/*` thay vì `\LinAlg*` / `fastlinalg/*`.
- **3/9 gói phân mảnh đa tiền tố:** `SeqCompute` (`\Seq*` vs `\Fin*`), `SetCompute` (`\Set*` vs `\Logic*`), `StatCompute` (`\Stat*` vs `\FastPlot*` / `\StatPlot*`). Dù đã có alias `\SeqFin*`, `\SetLogic*`, `\StatPlot*`, các tên cũ vẫn song hành.
- **Rò rỉ macro ngoài phạm vi gói:**
  - `SetCompute` dùng `\ProvideDocumentCommand` cho `\mathbb` và `\varnothing` ở tầng công khai.
  - `StatCompute` khai báo `\FastPlotInternalSyncTheme` (hàm đồng bộ nội bộ) bằng `\NewDocumentCommand` công khai trong `drivers/fastplots-themes.code.tex`.

### 2.2. Tầng Truy xuất (`Access`) chưa hội tụ ở 2 gói
- **7/9 gói** (`Geo`, `Graph`, `LinAlg`, `Prob`, `Seq`, `Set`, `Trig`) đã chuẩn hóa bộ ba `\<Pfx>Val` (expandable), `\<Pfx>Print` (in có định dạng), `\<Pfx>Get` (gán vào macro).
- `FuncCompute` dùng `\FastCalcGet`, `\FastCalcGetFP`, `\FastCalcField` (thiếu `*Val` expandable và `*Print`).
- `StatCompute` cung cấp 85 getter rời (`\StatMean`, `\StatMedian`...) và `\StatGetMetrics`, `\StatGetRaw`, nhưng chưa có mặt tiền thống nhất `\StatVal{id.prop}` / `\StatPrint{id.prop}` / `\StatGet{id.prop}[\m]`.

### 2.3. Động từ khởi tạo đối tượng & vòng đời không đồng nhất
- Nhóm danh từ trần: `\GeoPoint`, `\ProbTree`, `\SeqAP`, `\SetFinite`, `\TrigAngle`.
- Nhóm `New*`: `\FastCalcNewFunction`, `\GraphNew`.
- Nhóm `Create*`: `\StatCreateRaw`, `\StatCreateGrouped`, `\StatCreateRV`.
- Vòng đời/cấu hình: `GeoCompute` dùng `\GeoSetup`, `\GeoClearWorkspace`; `FuncCompute` dùng `\FastCalcSet`, `\FastCalcClear`, `\FastCalcDeleteFunction`; `StatCompute` dùng `\StatConfig`/`\StatSetMeta`, `\StatDelete`, `\StatResetAll`.

### 2.4. Tầng Theme có 5 mẫu đặt tên và Tầng TikZ có 4 mẫu đặt tên
- **Tầng Theme (5 biến thể cho cùng 2 tác vụ):**
  1. `\<Pfx>Theme` / `\<Pfx>DefineTheme` (`Geo`, `LinAlg`, `Prob`)
  2. `\<Pfx>SetTheme` / `\<Pfx>DefineTheme` (`Func`, `Stat`)
  3. `\<Pfx>TikzThemeUse` / `\<Pfx>TikzThemeDefine` (`Set`)
  4. `\<Pfx>TikzDefineStyle` (`Graph`, `Seq`, `Trig` — chưa có cặp `Theme`/`DefineTheme`)
- **Tầng TikZ (4 biến thể):**
  1. `\<Pfx>TikzSet` + `\<Pfx>TikzDraw*` + `\<Pfx>TikzExportCoords` (`Graph`, `LinAlg`, `Prob`, `Trig`)
  2. `\<Pfx>Tikz<Noun>` bỏ `Draw` (`Seq`: `\SeqTikzCobweb`, `Set`: `\SetTikzVenn`, `Func`: `\FastCalcTikzAsymptotes`)
  3. `\<Pfx>Draw*` không có `Tikz` (`Geo`: `\GeoDrawCircle`, `\GeoExportTikZ`)
  4. `\<Pfx>Plot*` (`Stat`: `\StatPlotHistogram`, `Func`: `\FastCalcPlot`)

### 2.5. Hậu tố điều kiện (`Predicates`)
- `GeoCompute` dùng `\GeoIf<Prop>{...}{T}{F}` (không có `TF` ở tên lệnh người dùng) và `\GeoAssert<Prop>`.
- `FuncCompute` dùng `\FastCalcIfValid` / `\FastCalcIfField` (không có `TF`).
- `StatCompute` phơi hậu tố `expl3` ra tầng người dùng: `\StatIfExistTF`, `\StatIfExistT`, `\StatIfExistF`, `\StatIsValidTF`...

### 2.6. Chữ ký đối số & định dạng khóa `l3keys`
- 6 gói (`Graph`, `LinAlg`, `Prob`, `Seq`, `Set`, `Trig`) chủ yếu nhận `{id}[key=val]` hoặc `[key=val]{id}`; `Geo` và `Stat` nhận `{key=val}` (với shorthand `{id}`); `Func` dùng `{key=val}{id}` và `*{id}{field}[\macro]`.
- Không gian tên `l3keys` chưa thống nhất khoảng trắng quanh dấu `/` (`fastgraph / print` vs `fastprob/access` vs `lpcompute/matrix`).

---

## 3. Ma trận Mức độ Ưu tiên Chuẩn hóa

| Hạng mục bất đồng nhất | Mức độ ảnh hưởng | Hướng chuẩn hóa trong `design-013` |
|---|---|---|
| Rò rỉ macro (`\mathbb`, `\varnothing`, `\FastPlotInternalSyncTheme`, `\fastcalcTkzTab`) | **Cao** | Gỡ khỏi API công khai hoặc chuyển sang nội bộ / alias chuẩn |
| 5 mẫu Theme (`Theme` / `SetTheme` / `TikzThemeUse` / `TikzDefineStyle`) | **Cao** | Thống nhất cặp `\<Pfx>Theme` + `\<Pfx>DefineTheme` qua `\NewCommandCopy` |
| Tiền tố phân mảnh (`\FastPlot*`) & tên cũ (`\LP*`, `\FastCalc*`) | **Trung bình – Cao** | Giữ nguyên `\Seq`+`\Fin` và `\Set`+`\Logic` làm song tiền tố chuẩn; chuyển `FuncCompute` sang `\Calc*`, `LinAlgCompute` sang `\LinAlg*`, và đánh dấu `[Deprecated]` cho `\FastPlot*` / `\fastcalcTkzTab` |
| Tầng `Access` thiếu `Val`/`Print`/`Get` ở `StatCompute` & `FuncCompute` | **Trung bình** | Bổ sung mặt tiền thống nhất `\<Pfx>Val` / `\<Pfx>Print` / `\<Pfx>Get` |
| Chuẩn hóa `TikZ`, `Predicates`, `l3keys` | **Trung bình** | Chuẩn hóa cho lệnh mới + kiểm tra tự động trong `qa/check_api.py` |

Chi tiết quy chuẩn và bảng ánh xạ từng gói xem tại [design-013_2026-12-02_chuan-hoa-quy-uoc-dat-ten-lenh-toan-du-an.md](../design/design-013_2026-12-02_chuan-hoa-quy-uoc-dat-ten-lenh-toan-du-an.md).
