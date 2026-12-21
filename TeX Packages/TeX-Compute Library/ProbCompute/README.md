# fastprob

Đếm, xác suất và phân phối trên nền `tccore`. Đang chuyển từ gói `fastprob` cũ
(`docs/plans/plan-008_prob-migration.md`); **chưa dùng cho tài liệu thật**.

Hiện có (đợt 8a): khai báo và kiểm tra đối tượng `\ProbDefineCount`,
`\ProbDefineClassical`, `\ProbDefineNewton`, `\ProbDefineUrn`, `\ProbDefineEvents`,
`\ProbDefineTree`, `\ProbDefineTable`, `\ProbDefineDistribution`, `\ProbDefineRV`, cùng
các lệnh chung `\ProbSetup`, `\ProbVal`, `\ProbGet`, `\ProbPrint`, `\ProbClear`, `ProbScope`.
Lệnh giải (`\ProbSolve...`), tùy chọn `explain` và `draw` chưa có.

Xác suất được giữ ở dạng phân số `{p}{q}`; số nguyên giữ nguyên.

```latex
\usepackage{fastprob}
\ProbDefineUrn{id = u, items = {red:6, blue:4}, draw = 3, event = {red>=2}}
```
