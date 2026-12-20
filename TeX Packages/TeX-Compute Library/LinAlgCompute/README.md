# fastlinalg

Hệ phương trình, quy hoạch tuyến tính và ma trận trên nền `tccore`. Đang chuyển từ
gói `fastlinalg` cũ (`docs/plans/plan-004_linalg-migration.md`); **chưa dùng cho tài liệu thật**.

Hiện có: khai báo đối tượng (`\LPDefineSystem`, `\LPDefineRegion`,
`\LPDefineObjective`, `\LPDefineMatrix`) và các lệnh chung `\LPSetup`, `\LPVal`,
`\LPGet`, `\LPPrint`, `\LPClear`, `LPScope`. Giải hệ tuyến tính bằng `\LPSolveSystem` (Gauss, Cramer, ma trận nghịch đảo, biện luận hệ
2×2 theo tham số). Ma trận: `\LPSolveMatrix`; phương trình
hóa học: `\LPSolveReaction`. Miền nghiệm: `\LPSolveRegion`, `\LPSolvePoint`; cực trị:
`\LPSolveOptimum`; bảng và lời
giải (tùy chọn `explain`): `\LPTableMatrix`, `\LPTableVertices`,
`\LPExplainSystem`, `\LPExplainRegion`, `\LPExplainCasio`. Hình TikZ (tùy chọn `draw`):
`\LPDrawRegion`, `\LPDrawStep`, `\LPDrawLattice`, `\LPDrawObjective`,
`\LPDrawSystem`, `\LPDrawParamLine`, `\LPDrawCoords`.

`\LPVal{id.trường}` và `\LPGet` trả số ở dạng `p` hoặc `p/q`; `\LPPrint` in phân số,
hoặc số thập phân khi có khóa `decimals`.

```latex
\usepackage{fastlinalg}
\LPDefineSystem{id = S, eq = {2*x + y = 4, x - y = -1}}
$x$ có hệ số $\LPPrint{from = S.row.1.x}$.
```
