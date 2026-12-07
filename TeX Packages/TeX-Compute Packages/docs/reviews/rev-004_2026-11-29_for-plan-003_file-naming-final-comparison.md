# Báo cáo Đối chiếu Tên gọi Tệp Sau Chuẩn hóa (9 Gói `*Compute`)

> **Thư mục gốc:** `d:\1. TexLive Wrapper\Package_Sources`  
> **Thời điểm kiểm định:** 2026-11-29 · **Kế hoạch đã hoàn tất:** [`plan-003_2026-11-29_file-naming-convergence-phases-n1-to-n5.md`](../plans/plan-003_2026-11-29_file-naming-convergence-phases-n1-to-n5.md)  
> **Quy chuẩn đối chiếu:** [`../00_PACKAGE-STRUCTURE-RULES.md`](../design/design-000_2026-12-02_package-structure-rules.md)

---

## 1. Bảng đối chiếu sau chuẩn hóa (9/9 gói)

| Gói | `src/` & `drivers/` (100% lowercase) | `examples/` (thư mục / `.tex`) | `plans/` | `manuals/` | `reviews/` | `design/` | `api/` | `tests/` / `testfiles/` |
|---|:---:|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **GraphCompute** | ✅ | ✅ **10/10** (`tex_diff=0`) | ✅ **4/4** | ✅ **8/8** | ✅ **1/1** | ✅ **1/1** | ✅ | `smoke.tex` / `test-*.lvt` |
| **SeqCompute** | ✅ | ✅ **8/8** (`tex_diff=0`) | ✅ **3/3** | ✅ **8/8** | ✅ **1/1** | ✅ **2/2** | ✅ | `T-NN-*.tex` / `fastseq-000-smoke.lvt` |
| **SetCompute** | ✅ | ✅ **8/8** (`tex_diff=0`) | ✅ **3/3** | ✅ **8/8** | ✅ **1/1** | ✅ **1/1** | ✅ | `T-NN-*.tex` / `fastset-000-smoke.lvt` |
| **TrigCompute** | ✅ | ✅ **9/9** (`tex_diff=0`) | ✅ **3/3** | ✅ **8/8** | ✅ **1/1** | ✅ **1/1** | ✅ | `T-NN-*.tex` / `fasttrig-000-smoke.lvt` |
| **LinAlgCompute** | ✅ | ✅ **17/17** (`tex_diff=0`) | ✅ **2/2** | ✅ **1/1** | ✅ **1/1** | ✅ **1/1** | ✅ | `smoke.tex` / `fastlinalg-000-smoke.lvt` |
| **ProbCompute** | ✅ | ✅ **8/8** (`tex_diff=0`) | ✅ **2/2** | ✅ **1/1** | ✅ **2/2** | ✅ **1/1** | ✅ | `phaseN.tex` / `fastprob-000-smoke.lvt` |
| **StatCompute** | ✅ | ✅ **15/15** (`tex_diff=0`) | ✅ **9/9** | ✅ **14/14** | ✅ **3/3** | ✅ **1/1** | ✅ | `test-suite-NN-*.tex` / `faststats-000-smoke.lvt` |
| **FuncCompute** | ✅ | ✅ **5/5** (`tex_diff=0`) | ✅ **6/6** | ℹ️ **7/11** _(4 `.tex`/`.pdf`/`benchmark.md`)_ | ✅ **7/7** | ✅ **2/2** | ✅ | `smoke.tex` / `test-*.lvt` |
| **GeoCompute** | ✅ | ✅ **45/45** thư mục _(giữ stem `.tex` cho 98 golden)_ | ✅ **13/13** | ℹ️ **7/21** _(manual `.tex`/`.pdf` & báo cáo KT)_ | ✅ **3/3** | ✅ _(0/0)_ | ✅ | `test_step_*.tex` / `fastgeo-NNN-*.lvt` |

---

## 2. Kết quả kiểm chứng kỹ thuật

| Hạng mục kiểm chứng | Phạm vi | Kết quả |
|---|---|---|
| Chữ thường trong `src/` & `drivers/` | 9/9 gói | **100% đạt** (0 ký tự hoa trong tên tệp nguồn) |
| Chuẩn `plans/`, `reviews/`, `design/` | 9/9 gói | **100% đạt** (toàn bộ 67 tệp cũ đã chuyển sang `-` và `YYYY-MM-DD`) |
| Chuẩn thư mục `examples/` (`example-NN_YYYY-MM-DD_*`) | 9/9 gói | **100% đạt** (`tex_diff=0` ở 8/9 gói; `GeoCompute` giữ stem `.tex` để bảo toàn 98 baseline `qa/golden/`) |
| Liên kết chỉ mục (`README.md`, `api/README.md`, `manuals/README.md`) | 9/9 gói | **0 broken links** |
| `python <pkg>/gate/check.py` | 9/9 gói | **9/9 pass** |
| `python <pkg>/qa/lint_dag.py` | 8/8 gói có lint | **8/8 pass** |
| `l3build check` | `Stat`, `LinAlg`, `Prob`, `Seq`, `Set`, `Trig` (+ `Geo` 18/18 ở N2, `Graph` 30/30 ở F) | **Pass** |
