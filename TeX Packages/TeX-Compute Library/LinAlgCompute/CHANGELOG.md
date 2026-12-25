# Changelog — fastlinalg

## Chưa phát hành

### Đối tượng
- `System`: `\LPDefineSystem`, `\LPSolveSystem`, `\LPDrawSystem`.
- `Matrix`: `\LPDefineMatrix`, `\LPSolveMatrix`.
- `Region`: `\LPDefineRegion`, `\LPSolveRegion`, `\LPDrawRegion`.
- `Objective`: `\LPDefineObjective`, `\LPSolveObjective`, `\LPDrawObjective`.
- `Reaction`: `\LPDefineReaction`, `\LPSolveReaction`.

### Cổng (sha `889db197`, lượt CI `51713681040`)
| Cổng | Kết quả |
| :--- | :--- |
| G1 | oracle 1.000 ca (5×200), gói cũ 500 ca (5×100), 0 sai khác chưa giải thích |
| G2 | nạp ≤ 0,5s (`perf` xanh) |
| G3 | không chậm hơn gói cũ |
| G4 | có mốc `bench/solve.tex` (job `perf` xanh) |
| G5–G7 | đạt (`l3build doc`/`ctan`, `cài sạch`, `images.py`, 0 cảnh báo `[G6]`) |

### Đã hoàn thiện ở R5-01 (`ff470a71`)
1. **Vẽ từng bước trong beamer**: tùy chọn `beamer = true` bọc từng bước vẽ trong `\only<k->{...}` khi có beamer.
2. **Chiếu đỉnh lên trục tọa độ**: tùy chọn `show-projections = true` vẽ nét đứt (vai trò `grid`) từ đỉnh xuống trục Ox, Oy.
3. **Hướng miền không bị chặn**: vẽ mũi tên chỉ hướng mở rộng khi `status = unbounded`.

### Lệnh cũ bỏ hoặc hoãn
| Lệnh cũ | Kết luận | Lý do |
| :--- | :--- | :--- |
| `\LPCasioSystemKeys` | bỏ | lời giải / hướng dẫn bấm phím Casio (sư phạm) |
| `\LPDrawStep` | một phần | Draw `Region` (`step = k`); vẽ từng bước trong beamer hoãn tới R5 |
| `\LPExplainRegionSteps` | bỏ | lời giải, đề thi: không còn trong thư viện |
| `\LPPrintGaussSteps` | bỏ | lời giải, đề thi: không còn trong thư viện |
| `\LPPrintMatrix` | bỏ | bảng (in ma trận qua `Print` từ `Matrix.entries`) |
| `\LPPrintParamDiscussion` | bỏ | lời giải / bảng biện luận (kết quả ở `System.cases`, `System.generic-status`) |
| `\LPPrintVertexList` | bỏ | bảng (danh sách đỉnh ở `Region.vertices`) |
| `\LPPrintVertexTable` | bỏ | bảng (giá trị tại đỉnh ở `Objective.vertex-values`) |
| `\LPRequireVersion` | bỏ | phiên bản do lõi quản lý |
| `\LPVersion` | bỏ | phiên bản do lõi quản lý |
| `\LPVersionDate` | bỏ | phiên bản do lõi quản lý |
