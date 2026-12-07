# So sánh cấu trúc thư mục các gói `*Compute` (Sau hội tụ 100%)

> **Thư mục gốc:** `d:\1. TexLive Wrapper\Package_Sources`  
> **Thời điểm kiểm định cuối:** 2026-11-29 · **Số gói:** 9  
> **Kế hoạch đã hoàn tất:** [`plan-002_2026-11-29_full-convergence-v2-phases-a-to-f.md`](../plans/plan-002_2026-11-29_full-convergence-v2-phases-a-to-f.md)

---

## 1. Kết quả kiểm tra đối xứng cấu trúc (9/9 gói)

Mọi gói `*Compute` đều đã hội tụ về **đúng 5 tệp gốc** (`.gitignore`, `build.lua`, `CHANGELOG.md`, `LICENSE`, `README.md`) và **cùng 15 thư mục cấp 1 chuẩn**:

```
api/  build/  design/  drivers/  examples/  gate/  manuals/  plans/  qa/  reviews/  scripts/  src/  support/  testfiles/  tests/
```

| Gói | 5 tệp gốc chuẩn | 15 thư mục cấp 1 chuẩn | `examples/common/` & 2 chữ số | `gate/check.py` | `qa/lint_dag.py` | `l3build check` |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **GeoCompute** | ✅ | ✅ _(còn `docs/` trống 0 tệp do Windows khóa handle)_ | ✅ _(44 ví dụ + `common/`)_ | ✅ | — | ✅ **18/18** |
| **FuncCompute** | ✅ | ✅ | ✅ _(5 ví dụ + `common/`)_ | ✅ | ✅ | ℹ️ _(29/29 ở P8; timeout 180s–600s ở F.2; `smoke` + `lint` pass)_ |
| **StatCompute** | ✅ | ✅ | ✅ _(15 ví dụ + `common/`)_ | ✅ | ✅ _(10/10)_ | ✅ **1/1** |
| **GraphCompute** | ✅ | ✅ | ✅ _(10 ví dụ + `common/`)_ | ✅ | ✅ | ✅ **30/30** |
| **LinAlgCompute** | ✅ | ✅ | ✅ _(17 ví dụ + `common/`)_ | ✅ | ✅ | ✅ **1/1** |
| **ProbCompute** | ✅ | ✅ | ✅ _(8 ví dụ + `common/`)_ | ✅ | ✅ | ✅ **1/1** |
| **SeqCompute** | ✅ | ✅ | ✅ _(8 ví dụ + `common/`)_ | ✅ | ✅ | ✅ **1/1** |
| **SetCompute** | ✅ | ✅ | ✅ _(8 ví dụ + `common/`)_ | ✅ | ✅ | ✅ **1/1** |
| **TrigCompute** | ✅ | ✅ | ✅ _(9 ví dụ + `common/`)_ | ✅ | ✅ | ✅ **1/1** |

---

## 2. Chi tiết chuẩn hóa đã đạt được

1. **Thư mục gốc gói (9/9):** Không còn bất kỳ `.sty`, `.tex`, `.pdf`, `.log`, `.md` thừa nào ở gốc gói; toàn bộ entry-point `.sty` nằm trong `src/`, tài liệu nằm trong `manuals/` hoặc `api/`.
2. **Tầng trình bày `drivers/` (9/9):** Tách biệt hoàn toàn khỏi lõi `src/` ở cả `LinAlgCompute`, `ProbCompute`, `StatCompute` (`fastplots*`), và `GeoCompute` (`src-draw/` + `fastgeo-draw.sty` → `drivers/`).
3. **Thư mục dị biệt đã được hợp nhất (9/9):**
   - `StatCompute`: `core/`, `module1/`, `module2/` đã hợp nhất vào `src/`.
   - `FuncCompute` & `GeoCompute`: `docs/` đã hợp nhất vào `manuals/`, `api/`, `tests/`.
   - `FuncCompute`, `StatCompute`, `GeoCompute`: `bench/` đã chuyển vào `tests/bench/`.
   - `GeoCompute`: `tools/` → `scripts/`, `evaluation/` → `reviews/evaluation/`, `attic/` & `.vscode/` đã gỡ khỏi cây làm việc.
4. **Quy ước `examples/` (9/9):** Tất cả 9 gói đều có `examples/common/` và đánh số 2 chữ số `example-NN_YYYY-MM-DD_<mo-ta>/`.
5. **Hạ tầng `l3build` & `gate/` (9/9):** Mọi gói đều có `testfiles/*.lvt` + `.tlg` và `gate/check.py` + `gate/check.sh`.
