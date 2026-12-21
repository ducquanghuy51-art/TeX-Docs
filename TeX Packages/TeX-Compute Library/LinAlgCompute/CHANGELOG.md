# Changelog — fastlinalg

## Chưa phát hành

- Khung gói trên `tccore`; đọc biểu thức bậc nhất, có tham số.
- `\LPDefineSystem`, `\LPDefineRegion`, `\LPDefineObjective`, `\LPDefineMatrix`.
- `\LPSolveSystem`: nghiệm chính xác, hạng, định thức; biện luận tham số.
- `\LPSolveMatrix` (hạng, định thức, vết; cộng, trừ, nhân, lũy thừa, chuyển vị, nghịch đảo).
- `\LPSolveReaction`: cân bằng phương trình hóa học.
- `\LPSolveRegion`, `\LPSolvePoint`, `\LPSolveOptimum`: miền nghiệm, thử điểm, cực trị trên điểm thực hoặc điểm nguyên.
- Bỏ tùy chọn `explain` (bảng và lời giải) cùng các lệnh `\LPTable...`, `\LPExplain...`: thư viện chỉ giữ driver `draw`.
- Tùy chọn `draw`: `\LPDrawRegion`, `\LPDrawStep`, `\LPDrawLattice`, `\LPDrawObjective`, `\LPDrawSystem`, `\LPDrawParamLine`, `\LPDrawCoords`.
- `\LPSolveOptimum` lưu thêm hàm mục tiêu (`objective.x`, `objective.y`, `objective.const`).
- tccore: thêm vai trò `curve.strict` (mặc định nét đứt) cho biên không thuộc miền.
- Đối chiếu kết quả với gói cũ: `tools/compare_legacy.py` (plan-004, mục 6).
- `\LPSolveSystem` bằng Gauss lưu thêm các bước (`steps`, `step.k.op`, `step.k.matrix`).
