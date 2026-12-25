# fastprob

Gói tổ hợp, xác suất và phân phối rời rạc của TeX-Compute Library.
Toàn bộ phép đếm và xác suất dùng số nguyên lớn/số hữu tỉ chính xác từ `tccore`.

Đối tượng: `Count`, `Newton`, `Classical`, `Urn`, `IncExc`, `Events`, `Tree`, `Table`, `Distribution`, `RV`.

```latex
\usepackage[draw]{fastprob}
\ProbSolveCount{ id = c, op = comb, n = 10, k = 3 }
\ProbSolveClassical{ id = cl, favorable = {C(5,2)}, omega = {C(10,2)} }
\ProbSolveDistribution{ id = d, kind = binomial, n = 6, p = 1/2 }
\ProbDrawDistribution{ id = d }
```

Tài liệu đầy đủ: `fastprob.pdf` (người dùng & mã nguồn), `fastprob-user.pdf` sinh bởi `l3build doc`.
