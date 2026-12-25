# fastlinalg

Gói đại số tuyến tính, quy hoạch tuyến tính 2 biến và cân bằng phản ứng hóa học của TeX-Compute Library.
Toàn bộ kết quả số là **chính xác** (`int`, `rat`, `surd`, `point`); không dùng số thực dấu phẩy động.

Đối tượng: `System`, `Matrix`, `Region`, `Objective`, `Reaction`.

```latex
\usepackage[draw]{fastlinalg}
\LPSolveSystem{ id = s, eq = {2x+y=5, x-y=1}, vars = {x, y} }
\LPSolveMatrix{ id = m, entries = {1, 2; 3, 4} }
\LPSolveRegion{ id = r, ineq = {x >= 0, y >= 0, x + y <= 4} }
\LPSolveObjective{ id = o, region = r, expr = {3x + 2y} }
\LPSolveReaction{ id = rx, reaction = {Fe + O2 -> Fe2O3} }
\LPDrawObjective{ id = o }
```

Tài liệu đầy đủ: `fastlinalg.pdf` (người dùng & mã nguồn), `fastlinalg-user.pdf` sinh bởi `l3build doc`.
