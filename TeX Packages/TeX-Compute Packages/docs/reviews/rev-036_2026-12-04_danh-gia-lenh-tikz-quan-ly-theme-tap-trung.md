# Đánh giá Các lệnh `TikZ` & Tình trạng Quản lý Theme Tập trung trên Hệ sinh thái `*Compute`

- **Ngày báo cáo:** `2026-12-04`
- **Phạm vi kiểm toán:** Toàn bộ 9 gói `*Compute` (`FuncCompute`, `GeoCompute`, `GraphCompute`, `LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `StatCompute`, `TrigCompute`) và dữ liệu `TeXAtlas/src/data/libraries/*.ts`
- **Tham chiếu chuẩn:** `AGENTS.md` §5, §9.3 (`design-013`, `design-015`, `design-016`)

---

## 1. Phân loại Rõ Hai Nhóm Lệnh `\SetTikz*` / `*Tikz*` Hiện có

Qua quét toàn bộ `src/` và `drivers/` của 9 gói `*Compute`, cần tách bạch rõ **2 lớp hiện tượng** để xử lý đúng gốc:

### 1.1. Trong `SetCompute`: Các lệnh `\SetTikz*` hiện tại là lệnh vẽ cũ, KHÔNG còn lệnh quản lý theme
- Trong Giai đoạn 1 vừa triển khai, 2 lệnh quản lý theme cũ của `SetCompute` (`\SetTikzThemeDefine`, `\SetTikzThemeUse`) **đã được loại bỏ** khỏi API công khai và chuyển thành helper nội bộ. Hiện `drivers/fastset-tikz-themes.code.tex` chỉ còn đúng **3 lệnh Theme chuẩn**:
  - `\SetTheme` (`s m`)
  - `\SetDefineTheme` (`m O{sgk-vietnam} m`)
  - `\SetThemeStyle` (`m`)
- **9 lệnh chứa `Tikz` còn lại trong `SetCompute`** (`drivers/fastset-tikz-driver.sty`) đều là **lệnh vẽ hình TikZ đời cũ** (giữ tương thích ngược theo `design-013` Phương án A), song song với bộ lệnh chuẩn `\SetDraw*` / `\LogicDraw*` / `\SetExportCoords`:

| Lệnh cũ (`*Tikz*`) | Lệnh chuẩn mới (`*Draw*` / `Export`) | Chức năng |
| :--- | :--- | :--- |
| `\SetTikzNumberLine` | `\SetDrawNumberLine` | Vẽ trục số thực |
| `\SetTikzCompareLines` | `\SetDrawCompareLines` | Vẽ so sánh trục số |
| `\SetTikzNumberHierarchy` | `\SetDrawNumberHierarchy` | Vẽ tháp tập số $\mathbb{N}^* \subset \dots \subset \mathbb{R}$ |
| `\SetTikzVenn` | `\SetDrawVenn` | Vẽ biểu đồ Venn |
| `\SetTikzHasse` | `\SetDrawHasse` | Vẽ biểu đồ Hasse |
| `\SetTikzCartesian` | `\SetDrawCartesian` | Vẽ tích Đề-các |
| `\LogicTikzKarnaugh`, `\SetLogicTikzKarnaugh` | `\LogicDrawKarnaugh` | Vẽ bìa Karnaugh |
| `\SetTikzExportCoords` | `\SetExportCoords` | Xuất tọa độ TikZ |

> **Lưu ý:** Các lệnh này chỉ nhận khóa `theme=` cục bộ khi vẽ, không thay đổi trạng thái theme toàn cục; tuy nhiên việc để song song hai bộ tên trên `TeXAtlas` dễ gây nhầm lẫn với lệnh quản lý theme.

---

### 1.2. Các gói CÒN VI PHẠM quản lý theme tập trung trên toàn workspace

Quét toàn bộ 9 gói cho thấy **6/9 gói đã hội tụ về chuẩn 3 lệnh Theme tập trung**, còn **2 gói vi phạm nặng** (`TrigCompute`, `StatCompute`) và **1 gói còn 1 lệnh phụ** (`FuncCompute`):

| Gói | Số lệnh Theme | Danh sách lệnh hiện có | Trạng thái theo `AGENTS.md` §9.3 |
| :--- | :---: | :--- | :--- |
| `GraphCompute` | 3 | `\GraphTheme`, `\GraphDefineTheme`, `\GraphThemeStyle` | **Đạt chuẩn** |
| `LinAlgCompute` | 3 | `\LPTheme`, `\LPDefineTheme`, `\LPThemeStyle` | **Đạt chuẩn** |
| `ProbCompute` | 3 | `\ProbTheme`, `\ProbDefineTheme`, `\ProbThemeStyle` | **Đạt chuẩn** |
| `SeqCompute` | 3 | `\SeqTheme`, `\SeqDefineTheme`, `\SeqThemeStyle` | **Đạt chuẩn** |
| `SetCompute` | 3 | `\SetTheme`, `\SetDefineTheme`, `\SetThemeStyle` | **Đạt chuẩn** |
| `GeoCompute` | 4 | `\GeoTheme`, `\GeoDefineTheme`, `\GeoThemeStyle`, `\GeoIfThemesOn` *(predicate)* | **Đạt chuẩn** |
| `FuncCompute` | 4 | `\CalcTheme`, `\CalcDefineTheme`, `\CalcThemeStyle`, **`\CalcTkzTabTheme`** | **Còn 1 lệnh phụ** (`fastcalc-tkztab-driver.sty:264`) |
| **`TrigCompute`** | **5** | **`\TrigTikzSet`**, **`\TrigTikzDefineStyle`**, **`\TrigDrawSet`**, `\TrigDefineTheme`, `\TrigTheme` *(thiếu `\TrigThemeStyle`)* | **Vi phạm** (`fasttrig-tikz-themes.code.tex:289-354`) |
| **`StatCompute`** | **10** | **`\FastPlotSetTheme`**, **`\StatPlotSetTheme`**, **`\FastPlotDefineTheme`**, **`\StatPlotDefineTheme`**, **`\FastPlotThemeColor`**, **`\StatPlotThemeColor`**, **`\FastPlotThemePattern`**, **`\StatPlotThemePattern`**, `\StatTheme`, `\StatDefineTheme` *(thiếu `\StatThemeStyle`)* | **Vi phạm nặng** (`fastplots-themes.code.tex:63-456`) |

---

## 2. Nguyên nhân Gốc rễ

1. **Tồn dư từ giai đoạn chuyển tiếp `design-013` Phương án A:** Khi thêm `\<Pfx>Theme` / `\<Pfx>DefineTheme` / `\<Pfx>Draw*`, các gói giữ lại nguyên bộ lệnh `*TikzSet`, `*TikzDefineStyle`, `*DrawSet`, `*PlotSetTheme` cũ để tương thích ngược.
2. **Chưa có quy tắc chặn ở `gate/check.py` / `qa/check_api.py`:** Cổng kiểm tra hiện chỉ kiểm tra tiền tố hợp lệ (`ALLOWED_PREFIXES`) và tài liệu khớp mã nguồn, chưa có quy tắc cấm các lệnh quản lý theme ngoài bộ 3 chuẩn (`\<Pfx>Theme`, `\<Pfx>DefineTheme`, `\<Pfx>ThemeStyle`).

---

## 3. Đề xuất Phương án Giải quyết Triệt để

### Mục tiêu 1 — Dọn sạch lệnh quản lý Theme phân mảnh (Bắt buộc — Phương án B mở rộng)
Áp dụng đồng bộ quy tắc **"Đúng 3 lệnh Theme công khai mỗi gói"** (`\<Pfx>Theme`, `\<Pfx>DefineTheme`, `\<Pfx>ThemeStyle`):
1. **`TrigCompute` (`drivers/fasttrig-tikz-themes.code.tex`):**
   - Chuyển `\TrigTikzSet`, `\TrigTikzDefineStyle` thành helper nội bộ `\__fasttrig_tz_set:n`, `\__fasttrig_tz_define_style:nn`; xóa bỏ `\TrigDrawSet`.
   - Chuẩn hóa `\TrigDefineTheme { m O{sgk-vietnam} m }` và bổ sung `\TrigThemeStyle { m }`.
2. **`StatCompute` (`drivers/fastplots-themes.code.tex`):**
   - Chuyển 8 lệnh `\FastPlot*Theme*` / `\StatPlot*Theme*` thành helper nội bộ `\__fastplots_*`; chỉ giữ `\StatTheme`, `\StatDefineTheme` và bổ sung `\StatThemeStyle { m }` (hỗ trợ cả khóa `color.<k>` / `pattern.<k>` để thay thế hoàn toàn `\StatPlotThemeColor` / `\StatPlotThemePattern`).
3. **`FuncCompute` (`drivers/fastcalc-tkztab-driver.sty`):**
   - Hợp nhất `\CalcTkzTabTheme` vào cơ chế `\CalcTheme` / `\CalcDefineTheme` (hoặc chuyển thành helper nội bộ đọc từ `\CalcThemeStyle`).

### Mục tiêu 2 — Xử lý dứt điểm bộ lệnh vẽ cũ `*Tikz*` (`\SetTikz*`, `\SeqTikz*`, `\ProbTikz*`, `\TrigTikz*`...)
Tùy mức độ ưu tiên tương thích ngược, có **2 hướng lựa chọn**:
- **Hướng 2A (Khuyến nghị — Tách hoặc Dọn alias `*Tikz*`):** Nếu không cần giữ alias `*Tikz*` trong API công khai mới, chuyển toàn bộ `\<Pfx>Tikz*` sang nội bộ hoặc xóa bỏ để chỉ giữ duy nhất bộ `\<Pfx>Draw*` và `\<Pfx>ExportCoords` (loại bỏ hoàn toàn tên `Tikz` khỏi danh sách lệnh người dùng).
- **Hướng 2B (Giữ tương thích ngược nhưng cô lập trên `TeXAtlas`):** Giữ alias `*Tikz*` trong `.sty`, nhưng gom vào một mục riêng `Alias Tương thích cũ (Legacy TikZ)` ở cuối danh mục hoặc ẩn khỏi nhóm chính trên `TeXAtlas` để người dùng chỉ thấy bộ `\<Pfx>Draw*` chuẩn.

### Mục tiêu 3 — Khóa cứng bằng kiểm tra tự động (`gate/check.py` & `AGENTS.md`)
- Bổ sung vào `AGENTS.md` §9.3 và kiểm tra tự động trong `sync-compute-libraries.mjs` / `check_api.py`: **mọi gói `*Compute` chỉ được phép xuất hiện tối đa 3 lệnh Theme công khai** (`\<Pfx>Theme`, `\<Pfx>DefineTheme`, `\<Pfx>ThemeStyle`), cấm xuất hiện bất kỳ lệnh công khai nào khớp `*TikzSet`, `*DrawSet`, `*TikzDefineStyle`, `*TikzTheme*`, `*PlotSetTheme*`, `*PlotDefineTheme*`.
