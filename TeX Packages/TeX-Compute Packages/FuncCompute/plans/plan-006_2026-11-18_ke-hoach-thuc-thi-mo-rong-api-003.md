# Kế Hoạch Thực Thi Tổng Thể: Mở Rộng Hệ Sinh Thái `fastCalc` Theo Đề Xuất `api-003` (`plan-006`)

- **Mã kế hoạch:** `plan-006`
- **Tên tệp lưu trữ:** `plans/plan-006_2026-11-18_ke-hoach-thuc-thi-mo-rong-api-003.md`
- **Tài liệu đặc tả gốc:** [design-003_2026-11-18_de-xuat-mo-rong-api-fastcalc.md](../design/design-003_2026-11-18_de-xuat-mo-rong-api-fastcalc.md)
- **Ngày lập kế hoạch:** 2026-11-18
- **Kiến trúc ràng buộc:** Tuân thủ nghiêm ngặt đồ thị DAG 7 tầng (`L0` $\to$ `L6` trong `src/`), bộ kiểm tra tĩnh `scripts/lint-src.lua` (cấm tuyệt đối từ vựng hiển thị trong `src/`), và tách biệt hoàn toàn tầng `drivers/`.

---

## 1. Tầm Nhìn & Nguyên Tắc Triển Khai (Architectural Guardrails)

1. **Bảo toàn Tách biệt Lõi & Hiển thị (Strict Separation of Concerns):**
   - Toàn bộ tính toán giải tích mới (`piecewise`, `limit`, `continuity`, `parametric`, `polar`, `RK4`, `concavity`, `symmetry`, `implicit`) chỉ được phép xuất **Payload trung gian** tại tầng `L5` (`fastcalc-exporter*.sty`) và công khai qua `L6` (`fastcalc-api.sty`, `fastcalc-user.sty`).
   - Mọi lệnh vẽ (`\FastCalcTikzEndpoints`, `\FastCalcTikzProjections`, `\FastCalcTikzLegend`, `\FastCalcTkzTabSign`, `\FastCalcTikzSolid3D`) nằm hoàn toàn trong `drivers/`.
2. **An toàn Đa Engine (`pdftex`, `xetex`, `luatex`):**
   - Mọi thuật toán lõi mặc định chạy được trên `l3fp`/`expl3` thuần. Các tác vụ nặng (như Marching Squares cho đường cong ẩn `Implicit` hoặc lưới mặt `3DSurface`) có thể ưu tiên tăng tốc trên Lua khi `backend=lua` và có fallback hợp lý hoặc thông báo rõ.
3. **Tương thích ngược 100% & Bảo vệ Hồi quy:**
   - Không làm thay đổi chữ ký hay định dạng `.tlg` của các API đã phát hành (`api-001`, `api-002`).
   - Mỗi Wave chỉ được phép nghiệm thu khi `l3build check` đạt 100% trên cả 3 engine và `texlua scripts/lint-src.lua` báo `LINT: src/ clean`.

---

## 2. Ma Trận Phân Bổ Tệp & Tầng Kiến Trúc

| Tầng / Thư mục | Tệp cập nhật / tạo mới | Các module & API phụ trách |
| :--- | :--- | :--- |
| **L1 (Store/Parser)** | `src/fastcalc-store.sty`, `src/fastcalc-parser.sty` | Cấu trúc lưu trữ nhánh `piecewise`, `parametric`, `polar`, `implicit`; `\fastcalc_clear_objects:n` |
| **L2 (Symbolic/Eval)** | `src/fastcalc-symbolic.sty`, `src/fastcalc-evaluator.sty` | Định giá rẽ nhánh `piecewise`, đạo hàm từng nhánh, hỗ trợ `parametric`/`polar` |
| **L3 (Solver/Quad)** | `src/fastcalc-solver.sty`, `src/fastcalc-domain.sty`, `src/fastcalc-integrator.sty` | Giải giao điểm 2 đường cong, tính giới hạn 1 phía, diện tích mặt tròn xoay, trọng tâm |
| **L4 (Analysis)** | `src/fastcalc-analysis-variation.sty`, `fastcalc-analysis-tangent.sty`, `fastcalc-analysis-numerics.sty` | Liên tục, khả vi điểm nối, pháp tuyến, lồi/lõm, đối xứng/tuần hoàn, RK4, bảng biện luận $m$ |
| **L5 (Exporter)** | `src/fastcalc-exporter.sty`, `fastcalc-exporter-batch2.sty`, `fastcalc-exporter-batch3.sty` | Payload mới (`continuity`, `concavity`, `symmetry`, `limit`, `normal`, `solid_3d` mở rộng) & endpoint markers |
| **L6 (API & User)** | `src/fastcalc-api.sty`, `src/fastcalc-user.sty` | Locale (`\FastCalcSetLocale`), `\FastCalcFormatNumber`, `\FastCalcPrintPiecewise`, `\FastCalcExportTable`, lọc/sắp xếp |
| **Drivers** | `drivers/fastcalc-tikz-driver.sty`, `fastcalc-tkztab-driver.sty`, `fastcalc-projection-driver.sty`, `fastcalc-json-driver.sty` | `\FastCalcTikzEndpoints`, `funcs={...}`, `Legend`, `Projections`, `TkzTabSign`, `TkzTabSetTheme`, `TikzSolid3D`, `JsonExportAll` |

---

## 3. Lộ Trình Triển Khai Chi Tiết Theo 4 Wave

### Wave 1 (P0): Nền Tảng Hàm Nhiều Công Thức (`Piecewise`) & Định Dạng Chuẩn Hóa
**Mục tiêu:** Giải quyết trọn vẹn nhu cầu dạy học hàm nhiều công thức, điểm gián đoạn, điểm gãy và chuẩn hóa hiển thị Việt/Anh.

1. **Task 1.1 — Core `Piecewise` (`L1` $\to$ `L4`):**
   - Trong `fastcalc-store.sty`: Mở rộng bảng đối tượng để lưu `type = piecewise` với danh sách nhánh `{ {x_min, left_closed, x_max, right_closed, expr_ast}, ... }`.
   - Trong `fastcalc-parser.sty`: Bộ phân tích biểu thức điều kiện (`x < a`, `a <= x < b`, `x != c`, `otherwise`) thành cặp biên chuẩn hóa.
   - Trong `fastcalc-evaluator.sty` & `fastcalc-symbolic.sty`: Định giá theo nhánh khớp đầu tiên; tính đạo hàm biểu tượng theo từng nhánh; phát hiện tập điểm chuyển nhánh $\{x_k\}$.
2. **Task 1.2 — Phân tích Liên tục, Khả vi & Exporter (`L4` $\to$ `L5`):**
   - Triển khai `\fastcalc_get_continuity:nN` (tính $\lim_{x \to x_k^-}, \lim_{x \to x_k^+}, f(x_k)$, phân loại `continuous` / `removable` / `jump` / `infinite`).
   - Triển khai `\fastcalc_get_differentiability:nN` (tính $f'_-(x_k), f'_+(x_k)$).
   - Cập nhật `CurvePathPayload` trong `fastcalc-exporter.sty` để tách nhánh tại $x_k$ và gắn trường `left_marker`, `right_marker` (`closed` | `open` | `none`).
   - Cập nhật `VariationTablePayload` để tự chèn cột $x_k$ (dấu `||` trên $f'(x)$ khi mất khả vi, tách 2 giá trị trái/phải khi nhảy bậc).
3. **Task 1.3 — Lớp User & Driver cho `Piecewise` (`L6` & `drivers/`):**
   - Thêm `\FastCalcNewPiecewise`, `\FastCalcAddBranch`, `\FastCalcGetContinuity`, `\FastCalcGetDifferentiability` vào `fastcalc-user.sty`.
   - Thêm `\FastCalcSetLocale{vi|en}`, `\FastCalcFormatNumber`, `\FastCalcPrintPiecewise` (`\begin{cases}...\end{cases}`), `\FastCalcExportTable`.
   - Thêm `\FastCalcTikzEndpoints` và khóa `endpoints=true` vào `\FastCalcPlot` (`drivers/fastcalc-tikz-driver.sty`) để vẽ tự động chấm đặc/rỗng.
- **Tiêu chí nghiệm thu Wave 1:** Biên dịch thành công bài toán hàm 3 nhánh có bước nhảy bậc + điểm gãy, xuất đúng `\begin{cases}`, BBT có `||` và đồ thị có chấm rỗng/đặc chính xác; `l3build check` qua 100%.

---

### Wave 2 (P0): Chuẩn Mực Xuất Bản SGK & Khối Tròn Xoay Một Chạm
**Mục tiêu:** Đưa khả năng trình bày đồ thị, bảng biến thiên và hình chiếu 3D đạt đẳng cấp sách giáo khoa & đề thi chuyên nghiệp.

1. **Task 2.1 — Giải tích P0 còn thiếu (`L3`–`L6`):**
   - `\FastCalcGetLimit{func=..., at=..., dir=+|-|both}{<id>}` (tính giới hạn tại điểm hoặc $\pm\infty$).
   - `\FastCalcGetNormal{func=..., at=...}{<id>}` (pháp tuyến vuông góc tiếp tuyến).
   - `\FastCalcGetCurveIntersections{f1=..., f2=..., range={...}}{<id>}` (tìm nghiệm của $f_1(x) - f_2(x) = 0$ bằng chia đôi + Newton kết hợp `Core.Solver`).
2. **Task 2.2 — Nâng cấp `fastcalc-tikz-driver.sty`:**
   - **Đa hàm `funcs={f1, f2, ...}` trong `\FastCalcPlot`:** Quét biên hợp nhất của tất cả các hàm trên cùng Viewport, tự động gán màu tuần hoàn từ bảng màu của Theme (`fc curve primary`, `fc curve secondary`, ...).
   - **`\FastCalcTikzProjections{<sp_id>}[<opts>]` (tích hợp `projections=true`):** Tự động vẽ đường gióng nét đứt vuông góc từ cực trị/điểm đặc biệt xuống $Ox, Oy$ kèm nhãn giá trị trên hai trục.
   - **`\FastCalcTikzLegend[<opts>]` (tích hợp `legend=...`):** Hộp chú giải tự động đồng bộ style từ Theme Engine.
3. **Task 2.3 — Nâng cấp `tkz-tab` & `3D Projection`:**
   - Trong `drivers/fastcalc-tkztab-driver.sty`: Thêm `\FastCalcTkzTabSetTheme{<theme>}` và `\FastCalcTkzTabSign{<id>}` (bảng xét dấu 2 dòng cho lớp 10).
   - Trong `drivers/fastcalc-projection-driver.sty`: Thêm `\FastCalcTikzSolid3D{<solid_id>}[azimuth=..., elevation=..., theme=...]` vẽ khối tròn xoay một chạm (phân biệt nét khuất/liền, trục quay, tô bóng).
- **Tiêu chí nghiệm thu Wave 2:** Vẽ đồ thị 2 hàm số có chú giải + đường gióng cực trị chuẩn SGK, bảng xét dấu 2 dòng, và khối tròn xoay 3D chỉ bằng 1 lệnh mỗi loại; `l3build check` và `lint-src.lua` sạch.

---

### Wave 3 (P1): Đường Cong Tham Số, Tọa Độ Cực & Giải Tích Chuyên Sâu
**Mục tiêu:** Mở rộng phạm vi toán học sang chương trình Đại học (Calculus II/III, AP/IB HL) và quản lý tài liệu lớn.

1. **Task 3.1 — Đối tượng Tham số, Cực & Quản lý Bộ nhớ (`L1`–`L5`):**
   - Triển khai `\FastCalcNewParametric`, `\FastCalcNewPolar` và mở rộng `CurvePathPayload` + `\FastCalcPlot{parametric=..., polar=...}`.
   - Triển khai `\FastCalcClear{<ids>}` giải phóng các `prop`/`tl`/`fp` lưu đối tượng và payload.
2. **Task 3.2 — Giải tích Chuyên sâu & Dữ liệu:**
   - `\FastCalcGetConcavity` (xét dấu $f''$) và `\FastCalcTkzTabConcavity` (BBT 4 dòng).
   - `\FastCalcGetSymmetry` (nhận diện chẵn/lẻ, tâm/trục đối xứng, chu kỳ $T$).
   - `\FastCalcGetSurfaceArea` (diện tích xung quanh mặt tròn xoay).
   - `\FastCalcGetODERungeKutta` (RK4 bậc 4 + hệ ODE 2 biến).
   - `\FastCalcGetParametricTable`, `\FastCalcFilterRecords`, `\FastCalcSortRecords`.
   - `\FastCalcTikzFillBetween`, `\FastCalcTkzTabHighlight`, `\FastCalcJsonExportAll`.
- **Tiêu chí nghiệm thu Wave 3:** Các bài toán Cycloid, hoa hồng cực $r = \cos(3\theta)$, BBT 4 dòng và ODE RK4 chạy chính xác trên cả 3 engine.

---

### Wave 4 (P2): Đường Cong Ẩn, Mặt 3D & Bố Cục Đa Đồ Thị
**Mục tiêu:** Hoàn thiện các tính năng đồ họa khoa học cao cấp.

1. **Task 4.1 — Đường cong ẩn & Mặt 3D:**
   - `\FastCalcNewImplicit{name=..., eq={F(x,y)}}` dùng thuật toán **Marching Squares** (ưu tiên Lua backend, cung cấp cảnh báo rõ nếu thiếu Lua).
   - `\FastCalcPlot3DSurface{expr={f(x,y)}, ...}` chiếu trục đo với khử mặt khuất cơ bản (Painter's algorithm theo độ sâu).
2. **Task 4.2 — Hình học & Bố cục nâng cao:**
   - `\FastCalcGetInverse`, `\FastCalcGetCentroid`.
   - `\FastCalcPlotSubplots{cols=2, ...}{...}` sắp xếp lưới đồ thị đồng bộ kích thước/font/theme.
- **Tiêu chí nghiệm thu Wave 4:** Biên dịch sạch ví dụ trình diễn đường cong ẩn (Folium of Descartes), mặt yên ngựa $z = x^2 - y^2$, và lưới subplot 2x2.

---

## 4. Chiến Lược Kiểm Thử & Nghiệm Thu Tổng Thể (QA & Release Gate)

1. **Kiểm thử Đơn vị & Hồi quy (`l3build`):**
   - Tạo bộ test chuyên biệt theo từng Wave: `test-piecewise.lvt`, `test-calculus-ext.lvt`, `test-parametric-polar.lvt`, và mở rộng `test-drivers.lvt`.
   - Chạy `l3build check` trên cả 3 engine (`pdftex`, `xetex`, `luatex`).
2. **Kiểm tra Tĩnh & Tầng (`scripts/`):**
   - `texlua scripts/lint-src.lua` bắt buộc `LINT: src/ clean` sau mọi thay đổi trong `src/`.
   - `texlua scripts/gate.lua` cập nhật `gate/L0.ok` $\dots$ `gate/L6.ok`.
3. **Tài liệu & Ví dụ Đồng bộ:**
   - Cập nhật `api/api-001` & `api/api-002` (chuyển các API từ `[ĐỀ XUẤT]` sang chính thức sau mỗi Wave).
   - Tạo `examples/example-006` (Piecewise Showcase) và `examples/example-007` (Multi-Function, Solid 3D & Parametric Showcase) biên dịch sạch `EXIT: 0`.
