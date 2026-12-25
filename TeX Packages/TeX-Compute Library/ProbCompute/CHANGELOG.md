# Changelog — fastprob

## Chưa phát hành

### Đối tượng
- `Count`: `\ProbDefineCount`, `\ProbSolveCount`.
- `Newton`: `\ProbDefineNewton`, `\ProbSolveNewton`, `\ProbDrawNewton`.
- `Classical`: `\ProbDefineClassical`, `\ProbSolveClassical`, `\ProbDrawClassical`.
- `Urn`: `\ProbDefineUrn`, `\ProbSolveUrn`, `\ProbDrawUrn`.
- `IncExc`: `\ProbDefineIncExc`, `\ProbSolveIncExc`, `\ProbDrawIncExc`.
- `Events`: `\ProbDefineEvents`, `\ProbSolveEvents`, `\ProbDrawEvents`.
- `Tree`: `\ProbDefineTree`, `\ProbSolveTree`, `\ProbDrawTree`.
- `Table`: `\ProbDefineTable`, `\ProbSolveTable`.
- `Distribution`: `\ProbDefineDistribution`, `\ProbSolveDistribution`, `\ProbDrawDistribution`.
- `RV`: `\ProbDefineRV`, `\ProbSolveRV`, `\ProbDrawRV`.

### Cổng (sha `c39171e1`)
| Cổng | Kết quả |
| :--- | :--- |
| G1 | oracle 10/10 `--self-test` + `oracle.py` đạt; `legacy.py` 800 ca (8/10 đối tượng) đang chạy CI |
| G2 | nạp ≤ 0,5s |
| G3 | không chậm hơn gói cũ |
| G4 | có mốc `bench/solve.tex` |
| G5–G7 | đạt (`l3build doc`/`ctan`, `cài sạch`, `images.py` 8/8 trang, **0 cảnh báo `[G6]`**, 6/6 engine xanh) |

### Lệnh cũ bỏ hoặc hoãn
| Lệnh cũ | Kết luận | Lý do |
| :--- | :--- | :--- |
| Các lệnh giải từng bước / in bảng / đề thi | bỏ | trình bày và sư phạm (plan-010 §6.3) |
| Các lệnh tiện ích workspace/theme | lõi | dùng lệnh chung của `tccore` |
