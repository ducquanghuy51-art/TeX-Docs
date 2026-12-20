# Plan 004: Chuyển `LinAlgCompute` sang `TeX-Compute Library` (bước 4 của plan-003)

> Ngày: 2026-12-20. Trạng thái: **đã duyệt**; đợt 4a, 4b, 4c, 4d đã viết.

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
