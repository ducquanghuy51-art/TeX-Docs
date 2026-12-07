# Đặc tả Chuẩn hóa Quy ước Đặt tên Lệnh cho 9 Dự án con `*Compute`

> **Mã tài liệu:** `design-013` · **Ngày ban hành:** `2026-12-02`  
> **Cơ sở đánh giá:** [rev-014_2026-12-02_danh-gia-cach-dat-ten-lenh-9-du-an-con.md](../reviews/rev-014_2026-12-02_danh-gia-cach-dat-ten-lenh-9-du-an-con.md)  
> **Tham chiếu liên quan:** [design-000](./design-000_2026-12-02_package-structure-rules.md) · [design-012](./design-012_2026-12-02_chuan-hoa-he-thong-api-va-tai-lieu-api.md)

---

## 1. Nguyên tắc Cốt lõi Đặt tên Lệnh (Hard Rules)

1. **Tiền tố Miền `PascalCase` chuẩn hóa cho mỗi gói (`\<Pfx>*`):** Mọi lệnh công khai tầng người dùng trong `src/` và `drivers/` phải bắt đầu bằng tiền tố miền chuẩn của gói, viết theo quy ước `PascalCase` (ví dụ `\GraphBuildTrueFalse`). Ngoại lệ song tiền tố được phê duyệt cho hai gói bao phủ hai miền toán học tách biệt: `SeqCompute` (`\Seq`, `\Fin`) và `SetCompute` (`\Set`, `\Logic`).
2. **Cấm lệnh công khai bắt đầu bằng chữ thường ở tầng người dùng:** Không định nghĩa mới các lệnh dạng `\fastcalcTkzTab` hoặc tương tự (chuyển sang `\CalcTkzTab`).
3. **Cấm rò rỉ lệnh nội bộ ra `\NewDocumentCommand`:** Các hàm chỉ dùng để đồng bộ nội bộ (như `\FastPlotInternalSyncTheme`) phải đưa về namespace nội bộ `expl3` (`\__<pkg>_...`).
4. **Cấm ghi đè/cung cấp macro LaTeX ngoài phạm vi gói:** Không dùng `\ProvideDocumentCommand` cho các macro toán học chuẩn như `\mathbb` hay `\varnothing` (như trong `SetCompute`); kiểm tra sự tồn tại bằng `\cs_if_exist:NT` nội bộ nếu cần phòng vệ.
5. **Chuyển đổi không phá vỡ (Zero Breaking Changes):** Mọi đổi tên hoặc hợp nhất ở bản hiện hành dùng `\NewCommandCopy` để giữ nguyên alias cũ gắn nhãn `[Deprecated]` cho đến kỳ phát hành major tiếp theo.

---

## 2. Bảng Tiền tố Miền, Namespace `expl3` & `l3keys` Chuẩn

| Dự án con | Tên gói (`.sty`) | Tiền tố chuẩn (`Canonical`) | Tiền tố phụ / cũ (`Deprecated / Alias`) | Namespace `expl3` | Không gian khóa `l3keys` chuẩn |
|---|---|---|---|---|---|
| `FuncCompute` | `fastcalc` | `\Calc` | `\FastCalc` *(alias tương thích)*, `\fastcalcTkzTab` *(deprecated)* | `\fastcalc_*` / `\__fastcalc_*` | `fastcalc/<module>` |
| `GeoCompute` | `fastgeo` | `\Geo` | — | `\fastgeo_*` / `\__fastgeo_*` | `fastgeo/<module>`, `geodraw/<module>` |
| `GraphCompute` | `fastgraph` | `\Graph` | — | `\fastgraph_*` / `\__fastgraph_*` | `fastgraph/<module>` |
| `LinAlgCompute` | `fastlinalg` | `\LinAlg` | `\LP` *(alias tương thích)* | `\fastlinalg_*` / `\__lpcompute_*` *(cũ)* | `fastlinalg/<module>` *(giữ `lpcompute/*` tương thích)* |
| `ProbCompute` | `fastprob` | `\Prob` | — | `\fastprob_*` / `\__fastprob_*` | `fastprob/<module>` |
| `SeqCompute` | `fastseq` | `\Seq`, `\Fin` | `\SeqFin` *(alias tương thích tùy chọn)* | `\fastseq_*` / `\__fastseq_*` | `fastseq/<module>` |
| `SetCompute` | `fastset` | `\Set`, `\Logic` | `\SetLogic` *(alias tương thích tùy chọn)* | `\fastset_*` / `\__fastset_*` | `fastset/<module>` |
| `StatCompute` | `faststats` | `\Stat` | `\StatPlot` *(alias tương thích)*, `\FastPlot` *(deprecated)* | `\faststats_*` / `\__faststats_*` | `faststats/<module>`, `fastplots/<module>` |
| `TrigCompute` | `fasttrig` | `\Trig` | — | `\fasttrig_*` / `\__fasttrig_*` | `fasttrig/<module>` |

> **Quy tắc khoảng trắng `l3keys`:** Khi khai báo mới, ưu tiên viết liền không khoảng trắng quanh `/` (`<pkg>/<module>`, ví dụ `fastgraph/print`) để đồng nhất với `fastprob/*` và `lpcompute/*`.

---

## 3. Bộ 6 Hợp đồng Lệnh Liên gói Bắt buộc (Cross-Package Verbs)

Mọi gói `*Compute` áp dụng cùng một mẫu động từ cho 6 nhóm tác vụ chung:

| Nhóm tác vụ | Mẫu tên chuẩn | Ghi chú áp dụng |
|---|---|---|
| **1. Truy xuất (`Access`)** | `\<Pfx>Val{id.prop}` · `\<Pfx>Print[opts]{id.prop}` · `\<Pfx>Get[opts]{id.prop}{\macro}` | `*Val` luôn **expandable**. `StatCompute` và `FuncCompute` bổ sung cầu nối theo chuẩn này ở Giai đoạn N2. |
| **2. Cấu hình & Vòng đời** | `\<Pfx>Setup{keys}` · `\<Pfx>Clear` *(hoặc `\<Pfx>Delete{id}`)* | Thống nhất tên lệnh cấu hình là `Setup` (hỗ trợ `Config`/`Set` làm alias cũ). |
| **3. Theme (`drivers/`)** | `\<Pfx>Theme{name}` · `\<Pfx>DefineTheme{name}{keys}` | Thống nhất **1 cặp duy nhất** cho cả 9 gói; các tên `SetTheme`, `TikzThemeUse`, `TikzThemeDefine` trở thành alias cũ. |
| **4. Đồ họa (`drivers/`) — Phương án A** | `\<Pfx>Draw<Obj>[opts]{id}` *(hoặc `\<Pfx>Draw`)* · `\<Pfx>DrawSet{keys}` · `\<Pfx>Viewport{keys}` · `\<Pfx>Grid{keys}` · `\<Pfx>ExportCoords` · `\<Pfx>Mark<What>` · `\<Pfx>Legend` | Thống nhất động từ `Draw` trên **cả 9 gói** (vd `\CalcDraw`, `\GeoDrawCircle`, `\GraphDraw`, `\LinAlgDrawRegion`, `\ProbDrawTree`, `\SeqDrawCobweb`, `\FinDrawCashFlow`, `\SetDrawVenn`, `\LogicDrawKarnaugh`, `\StatDrawHistogram`, `\TrigDrawWave`); giữ `\<Pfx>Tikz*`, `\StatPlot*`, `\GeoExportTikZ` làm alias tương thích. |
| **5. Sư phạm & Khảo thí** | `\<Pfx>Print<What>Table` · `\<Pfx>Explain<Topic>` · `\<Pfx>BuildTrueFalse` · `\<Pfx>PrintTrueFalseItems` · `\<Pfx>FormatShortAnswer` | Thống nhất động từ `Print`, `Explain`, `BuildTrueFalse`, `PrintTrueFalseItems`, `FormatShortAnswer`. |
| **6. Điều kiện (`Predicates`)** | Tầng tài liệu: `\<Pfx>If<Cond>{...}{T}{F}` *(không kèm `TF`)*<br>Tầng `expl3`: `\<pkg>_if_<cond>:...TF` / `T` / `F` | Lệnh mới ở tầng tài liệu không gắn hậu tố `TF`; `StatCompute` giữ bộ `\StatIf*TF` cũ làm alias tương thích. |

---

## 4. Bảng Ánh xạ Chuyển đổi Theo Gói (`Old -> Canonical`)

| Gói | Lệnh hiện tại (cần chuẩn hóa) | Tên chuẩn mục tiêu | Cơ chế chuyển đổi |
|---|---|---|---|
| `FuncCompute` | `\FastCalc*` (48 lệnh), `\fastcalcTkzTab` | `\Calc*` (vd `\CalcNewFunction`, `\CalcDraw`, `\CalcViewport`, `\CalcExportCoords`, `\CalcTkzTab`, `\CalcTheme`, `\CalcDefineTheme`, `\CalcVal`, `\CalcPrint`, `\CalcGet`) | Dùng `\NewCommandCopy` ánh xạ `\Calc*` $\leftrightarrow$ `\FastCalc*` (giữ `\FastCalc*` làm alias tương thích); đánh dấu `\fastcalcTkzTab` là `[Deprecated]` |
| `GraphCompute` | `\GraphTikzDraw*`, `\GraphTikzSet`, `\GraphTikzExportCoords`, `\GraphTikzDefineStyle` | `\GraphDraw*`, `\GraphDrawSet`, `\GraphExportCoords`, `\GraphTheme`, `\GraphDefineTheme` | Thêm alias `\NewCommandCopy` từ `Draw*`/`DrawSet`/`ExportCoords` sang lệnh cũ và bổ sung `Theme`/`DefineTheme` |
| `LinAlgCompute` | `\LP*` (30 lệnh, gồm `\LPTikz*`) | `\LinAlg*` *(vd `\LinAlgVal`, `\LinAlgPrint`, `\LinAlgGet`, `\LinAlgDraw*`, `\LinAlgDrawSet`, `\LinAlgExportCoords`, `\LinAlgTheme`, `\LinAlgDefineTheme`)* | Tạo bộ alias `\LinAlg*` $\leftrightarrow$ `\LP*` bằng `\NewCommandCopy` (giữ `\LP*` làm alias tương thích) |
| `ProbCompute` | `\ProbTheme`, `\ProbDefineTheme`, `\ProbTikzDraw*`, `\ProbTikzSet`, `\ProbTikzExportCoords` | `\ProbTheme`, `\ProbDefineTheme`, `\ProbDraw*`, `\ProbDrawSet`, `\ProbExportCoords` | Thêm alias `Draw*`/`DrawSet`/`ExportCoords`; giữ `\ProbTikz*` làm alias tương thích |
| `SeqCompute` | `\SeqTikz*`, `\FinTikz*`, `\SeqTikzDefineStyle` | Giữ nguyên `\Seq*` và `\Fin*`; chuẩn hóa `\SeqDraw*`, `\FinDraw*`, `\SeqDrawSet`, `\SeqExportCoords`, `\SeqTheme`, `\SeqDefineTheme` | Giữ `\Seq*` + `\Fin*` song hành ở cấp chính thức; thêm alias `Draw*`/`Theme` không phá vỡ |
| `SetCompute` | `\SetTikz*`, `\LogicTikz*`, `\SetTikzThemeUse`, `\SetTikzThemeDefine`, `\mathbb`, `\varnothing` | Giữ nguyên `\Set*` và `\Logic*`; chuẩn hóa `\SetDraw*`, `\LogicDraw*`, `\SetDrawSet`, `\SetExportCoords`, `\SetTheme`, `\SetDefineTheme` | Giữ `\Set*` + `\Logic*` song hành ở cấp chính thức; thêm alias `Draw*`/`Theme`; bỏ `\ProvideDocumentCommand` cho `\mathbb`, `\varnothing` |
| `StatCompute` | `\StatPlot*`, `\FastPlotSetTheme`, `\FastPlotDefineTheme`, `\FastPlotInternalSyncTheme`, 85 getter rời | `\StatDraw*`, `\StatTheme`, `\StatDefineTheme`, `\StatExportCoords` *(đã chuẩn)*, `\StatVal`, `\StatPrint`, `\StatGet`, `\__fastplots_sync_theme:` | Thêm alias `\StatDraw*` $\leftrightarrow$ `\StatPlot*`; đánh dấu `\FastPlot*` là `[Deprecated]`; ẩn lệnh nội bộ; bổ sung `\StatVal`/`\StatPrint`/`\StatGet` |
| `TrigCompute` | `\TrigTikzDraw*`, `\TrigTikzSet`, `\TrigTikzExportCoords`, `\TrigTikzDefineStyle` | `\TrigDraw*`, `\TrigDrawSet`, `\TrigExportCoords`, `\TrigTheme`, `\TrigDefineTheme` | Thêm alias `Draw*`/`DrawSet`/`ExportCoords` và cặp `Theme`/`DefineTheme` |

---

## 5. Quy tắc Kiểm tra Tự động trong `qa/check_api.py`

Khi triển khai lộ trình chuẩn hóa, bổ sung hàm `check_command_naming(cmds)` vào `qa/check_api.py` của từng gói:
1. **Whitelist tiền tố:** Mọi lệnh công khai thu thập từ `src/` + `drivers/` phải bắt đầu bằng tiền tố trong `ALLOWED_PREFIXES` của gói đó (ví dụ `("\\Graph",)` cho `GraphCompute`).
2. **Kiểm tra `PascalCase`:** Ký tự đầu tiên ngay sau `\` phải là chữ hoa `[A-Z]` (chặn lệnh chữ thường như `\fastcalcTkzTab` sau khi gỡ bỏ).
3. **Chặn rò rỉ tên nội bộ & macro ngoài:** Cấm từ khóa `Internal` trong tên `\NewDocumentCommand` và cấm `\ProvideDocumentCommand{\mathbb}` / `\ProvideDocumentCommand{\varnothing}` trong `src/`.

---

## 6. Lộ trình Triển khai (3 Giai đoạn)

| Giai đoạn | Phạm vi công việc | Điều kiện hoàn tất |
|---|---|---|
| **Giai đoạn N1 — Dọn rò rỉ & Thống nhất Theme/Draw/Prefix** | Ẩn `\FastPlotInternalSyncTheme`; gỡ `\ProvideDocumentCommand` `\mathbb`/`\varnothing` ở `SetCompute`; thêm cặp `\<Pfx>Theme` + `\<Pfx>DefineTheme` và bộ alias `\<Pfx>Draw*` / `\<Pfx>DrawSet` / `\<Pfx>ExportCoords` (Phương án A) cho cả 9 gói; đánh dấu `[Deprecated]` cho `\FastPlot*` và `\fastcalcTkzTab` (giữ nguyên `\Fin*` và `\Logic*`). | `l3build check` và `gate/check.py` pass 9/9 gói. |
| **Giai đoạn N2 — Chuyển đổi `\Calc*`, `\LinAlg*` & Cầu nối `Access`** | Tạo bộ alias chính thức `\Calc*` (cho `FuncCompute`, giữ `\FastCalc*` tương thích) và `\LinAlg*` (cho `LinAlgCompute`, giữ `\LP*` tương thích); bổ sung `\StatVal`/`\StatPrint`/`\StatGet` cho `StatCompute`, `\CalcVal`/`\CalcPrint` cho `FuncCompute`; cập nhật `*-user-api.md`. | `qa/check_api.py` đạt 100% lệnh mới & cũ trên cả 9 gói. |
| **Giai đoạn N3 — Bật Lint Tên Lệnh Tự động** | Kích hoạt `check_command_naming()` trong `qa/check_api.py` của 9 gói và tích hợp vào `gate/check.py`. | `python gate/check.py` exit `0` trên 9/9 gói. |
