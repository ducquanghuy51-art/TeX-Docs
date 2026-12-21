# Plan 004: Chuyển `LinAlgCompute` sang `TeX-Compute Library` (bước 4 của plan-003)

> Ngày: 2026-12-20. Trạng thái: **đã duyệt**; đợt 4a–4g đã viết.
>
> **Cập nhật 2026-12-21: thư viện chỉ còn driver `draw`.** Driver `explain` (bảng, lời giải, đề thi) và mọi nội dung liên quan đã bị gỡ theo quyết định của người dùng; các chỗ nhắc `explain` bên dưới là lịch sử hoặc đã được đính chính tại chỗ.

## 1. Gói cũ

| Phần | Cỡ | Số phận |
| :--- | :--- | :--- |
| `src/` | khoảng 2.400 dòng mã | Chuyển thuật toán; bỏ hai nhân `bigint`, `rat` (dùng `tccore`) |
| `drivers/` | khoảng 3.200 dòng mã (riêng TikZ hơn 2.500 dòng cả chú thích) | Viết lại theo vai trò của theme |
| `testfiles/` | 9 tệp `.lvt` | Làm chuẩn so sánh (T8) |

Phụ thuộc ngoài: `scripts/test-clean-install.mjs`. Tài liệu `design/design-001` còn ghi tên lệnh `\LPTikz*` không còn trong mã, nên lấy mã làm chuẩn.

## 2. Gói mới

`TeX Packages/TeX-Compute Library/LinAlgCompute/`, gói `fastlinalg`, tiền tố `LP`.

| Module | Nội dung |
| :--- | :--- |
| `msg`, `parse`, `store` | Thông báo; biểu thức và (bất) phương trình tuyến tính; đối tượng |
| `solve-system` | Gauss, Cramer, ma trận nghịch đảo, biện luận tham số |
| `solve-matrix` | Phép toán ma trận |
| `solve-reaction` | Cân bằng phương trình hóa học |
| `solve-plane` | Nửa mặt phẳng: số học chính xác, phép chiếu, dùng chung cho hai module dưới |
| `solve-region` | Miền nghiệm, đỉnh, thử điểm, điểm nguyên |
| `solve-optimize` | Cực trị hàm mục tiêu |
| driver `explain`, `draw` | Bảng, lời giải; hình TikZ |

## 3. Tên lệnh

Theo 6.1 và 6.5 của plan-003: một đối số `khóa = giá trị`, tên `\LP<Động từ><Đối tượng>`.

| Lệnh cũ | Lệnh mới | Nhóm |
| :--- | :--- | :--- |
| `\LPSystem{id}[...]` | `\LPDefineSystem`, `\LPSolveSystem` | N2, N3 |
| `\LPIneqSystem` | `\LPDefineRegion`, `\LPSolveRegion` | N2, N3 |
| `\LPObjective` | `\LPDefineObjective` | N2 |
| `\LPOptimize` | `\LPSolveOptimum` | N3 |
| `\LPMatrix` | `\LPDefineMatrix`, `\LPSolveMatrix` | N2, N3 |
| `\LPTestPoint` | `\LPSolvePoint` | N3 |
| `\LPBalanceChemEq` | `\LPSolveReaction` | N3 |
| `\LPSolve{id}` | bỏ: gọi `\LPSolve<Đối tượng>` | |
| `\LPPrintMatrix` | `\LPTableMatrix` | N5 |
| `\LPPrintVertexTable` | `\LPTableVertices` | N5 |
| `\LPPrintVertexList` | `\LPPrint{from = R.vertices}` | N4 |
| `\LPPrintGaussSteps`, `\LPPrintParamDiscussion` | `\LPExplainSystem` | N5 |
| `\LPExplainRegionSteps` | `\LPExplainRegion` | N5 |
| `\LPCasioSystemKeys` | `\LPExplainCasio` | N5 |
| `\LPDrawRegion`, `\LPDrawSystem`, `\LPDrawObjective`, `\LPDrawLattice`, `\LPDrawStep`, `\LPDrawParamLine` | giữ tên | N5 |
| `\LPExportCoords` | `\LPDrawCoords` (đặt tọa độ vào hình, không ra tệp) | N5 |
| `\LPVal`, `\LPGet`, `\LPPrint`, `\LPSetup`, `\LPScope` | lệnh chung do lõi sinh, thêm `\LPClear` | |
| `\LPTheme`, `\LPDefineTheme`, `\LPThemeStyle` | `\TCTheme`, `\TCDefineTheme`, `\TCStyle` | N6 |
| `\LPValStrict`, `\LPVersion*`, `\LPRequireVersion`, `\LPScopeBegin/End`, `\LPSetupPush/Pop`, `\LPClearWorkspace` | bỏ | |

Không giữ tương thích ngược (plan-003, nguyên tắc 1).

## 4. Các đợt

Mỗi đợt kết thúc bằng test `.lvt`, push và Actions xanh.

| Đợt | Việc | Cổng |
| :--- | :--- | :--- |
| 4a | Khung gói, `msg`, `parse`, `store`; lệnh `\LPDefine...`; lõi thêm `\tc_msg_new:nnnn` cho thông báo của gói (`no-solution`, `driver-missing` để tới đợt dùng đến) | G5 cho phần đã có |
| 4b | `solve-system`, oracle Python | G1 |
| 4c | `solve-matrix` | G1 |
| 4d | `solve-region`, `solve-optimize` | G1 |
| 4e | `access`, driver `explain` | G5, G7 |
| 4f | Driver `draw` (có thể tách hai đợt) | G7, T7, T9 |
| 4g | So với gói cũ (T8), đo G2 và G3, tài liệu, sửa plan-003 theo vấp váp | G1–G7 |

## 5. Rủi ro

- Driver TikZ lớn nhất và khó kiểm tự động nhất: cần ảnh chuẩn chạy trên Actions.
- G2 (nạp ≤ 0,5 giây): `tccore` đã nạp 11 tệp; đo ngay ở đợt 4a.
- Gói cũ vẫn dùng được trong suốt thời gian chuyển; CẤM đồng bộ gói mới vào `~/.fasttex/packages/` (plan-003, mục 11).

## 6. Kết quả đối chiếu với gói cũ (T8)

`python tools/compare_legacy.py` giải cùng đầu vào ngẫu nhiên bằng hai gói và so bằng phân số chính xác.

| Hạng mục | Số ca | Trường được so |
| :--- | :--- | :--- |
| Hệ tuyến tính | 150 | loại nghiệm, hạng, nghiệm hoặc công thức theo ẩn tự do |
| Biện luận tham số 2×2 | 100 | ba định thức, các giá trị đặc biệt và loại nghiệm |
| Ma trận vuông | 100 | hạng, định thức, vết |
| Miền nghiệm | 120 | rỗng / bị chặn, đỉnh và đỉnh thuộc miền, diện tích, số điểm nguyên |
| Cực trị | 120 | trạng thái và giá trị lớn nhất, nhỏ nhất |
| Phương trình hóa học | 16 | hệ số |

Không còn chênh lệch kết quả. Một chênh lệch về cách đọc kết quả đã sửa ở lõi: `\LPVal`, `\LPGet`, `\LPPrint` đưa nguyên cặp `{p}{q}` ra, nay trả `p/q` như gói cũ (test `command-01`, `store-01`).

Khác biệt có chủ ý hoặc chưa làm ở gói mới:

| Gói cũ | Gói mới |
| :--- | :--- |
| `\LPSystem`, `\LPSolve`, ... với đối số vị trí | `\LPDefine...`, `\LPSolve...` dạng key-value (K1) |
| `\LPSetupPush`, `\LPSetupPop`, `\LPScopeBegin` | môi trường `LPScope` |
| `\LPClearWorkspace` | `\LPClear{all}` |
| `\LPValStrict` | không cần: `\LPVal` báo lỗi khi thiếu |
| `\LPVersion`, `\LPRequireVersion` | ngày phiên bản của `\usepackage` |
| `\LPTheme`, `\LPDefineTheme` | `\TCTheme`, `\TCDefineTheme` |
| `\LPTestPoint` (vẽ điểm thử) | chỉ tính bằng `\LPSolvePoint`, **chưa vẽ** |
| Hình: `step=beamer`, chiếu đỉnh lên trục, xuất tọa độ tự động, chấm riêng cho đỉnh bị loại | **chưa có** |
| Tia của miền không bị chặn (`recession.*`) | **chưa công bố** |

Nhập liệu: gói mới nhận `2x`, gói cũ bắt buộc `2*x`. Gói cũ dừng giữa chừng khi giải khoảng 70 bài cực trị trong một tài liệu, nên công cụ chạy theo lô 30 ca.

G2 và G3 đo trên Actions bằng `bench/linalg/run.py` (workflow `tc-bench-linalg.yml`).

Số đo trên Actions (TeX Live 2026, Ubuntu, commit `43dd54d`):

| G2: thời gian nạp trừ tài liệu rỗng | Giây |
| :--- | :--- |
| Gói cũ | 0,047 |
| Gói mới | 0,032 |
| Gói mới, `explain` | 0,067 |
| Gói mới, `draw` (gồm TikZ) | 0,179 |

| G3: thời gian giải mỗi ca (ms) | Cũ | Mới | Nhanh hơn |
| :--- | ---: | ---: | ---: |
| Hệ tuyến tính | 176,7 | 35,4 | 5,0 lần |
| Biện luận tham số | 328,3 | 40,0 | 8,2 lần |
| Ma trận | 74,2 | 10,2 | 7,3 lần |
| Miền nghiệm | 436,9 | 75,8 | 5,8 lần |
| Cực trị | 538,2 | 97,1 | 5,5 lần |
| Phương trình hóa học | 287,9 | 10,8 | 26,7 lần |

Cả hai cổng đạt: nạp dưới 0,5 giây, và mọi loại bài nhanh hơn gói cũ ít nhất 5 lần.

