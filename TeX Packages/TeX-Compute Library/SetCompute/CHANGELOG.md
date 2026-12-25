# Changelog — fastset

## Chưa phát hành

### Đối tượng
- `Finite`: `\SetDefineFinite`, `\SetSolveFinite`, `\SetDrawFinite`.
- `RealSet`: `\SetDefineRealSet`, `\SetSolveRealSet`, `\SetDrawRealSet`.
- `Venn`: `\SetDefineVenn`, `\SetSolveVenn`, `\SetDrawVenn`.
- `Logic`: `\SetDefineLogic`, `\SetSolveLogic`.
- `Karnaugh`: `\SetDefineKarnaugh`, `\SetSolveKarnaugh`, `\SetDrawKarnaugh`.

### Cổng
| Cổng | Kết quả |
| :--- | :--- |
| G1 | oracle 100% `--self-test` + `oracle.py` đạt |
| G2 | nạp ≤ 0,5s |
| G3 | không chậm hơn gói cũ |
| G4 | có mốc `bench/solve.tex` |
| G5–G7 | đang chạy xác minh toàn bộ CI trên nhánh `rebuild` |

### Lệnh cũ bỏ hoặc hoãn
| Lệnh cũ | Kết luận | Lý do |
| :--- | :--- | :--- |
| Các lệnh giải từng bước / in bảng / đề thi | bỏ | trình bày và sư phạm (plan-010 §6.3) |
| Các lệnh tiện ích workspace/theme | lõi | dùng lệnh chung của `tccore` |
