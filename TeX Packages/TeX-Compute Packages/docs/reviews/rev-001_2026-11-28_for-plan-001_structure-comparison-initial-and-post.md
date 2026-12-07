# So sánh cấu trúc thư mục các gói `*Compute` (Sau chuẩn hóa)

> Báo cáo cập nhật sau khi hoàn tất kế hoạch chuẩn hóa — 2026-11-28  
> Thư mục gốc: `d:\1. TexLive Wrapper\Package_Sources`  
> Tổng số gói được so sánh: **9** · Kế hoạch thực hiện: [`plan-001_2026-11-28_standardization-v1-phases-0-to-8.md`](../plans/plan-001_2026-11-28_standardization-v1-phases-0-to-8.md)

---

## 1. Tổng quan số liệu (sau chuẩn hóa)

| Gói | Thư mục con (đệ quy) | Tệp | Tệp ở gốc gói | Thư mục cấp 1 |
|---|---:|---:|:---|:---|
| **GeoCompute** | 198 | 1 630 | `.gitignore`, `build.lua`, `CHANGELOG.md`, `COMMANDS.md`, `fastgeo.sty`, `fastgeo-draw.sty`, `fastgeo-manual.pdf`, `fastgeo-manual.tex`, `LICENSE`, `README.md`, `reference-commands.tex`, `style-package.tex`, `UPGRADING.md` | `.vscode`, `api`, `attic`, `bench`, `build`, `design`, `docs`, `evaluation`, `examples`, `gate`, `manuals`, `plans`, `qa`, `reviews`, `scripts`, `src`, `src-draw`, `support`, `testfiles`, `tests`, `tools` |
| **FuncCompute** | 43 | 403 | `.gitignore`, `build.lua`, `CHANGELOG.md`, `LICENSE`, `README.md` | `api`, `bench`, `build`, `design`, `docs`, `drivers`, `examples`, `gate`, `manuals`, `plans`, `qa`, `reviews`, `scripts`, `src`, `support`, `testfiles`, `tests` |
| **StatCompute** | 39 | 199 | `.gitignore`, `build.lua`, `CHANGELOG.md`, `faststats.sty`, `LICENSE`, `README.md` | `api`, `bench`, `build`, `core`, `design`, `drivers`, `examples`, `gate`, `manuals`, `module1`, `module2`, `plans`, `qa`, `reviews`, `scripts`, `src`, `support`, `testfiles`, `tests` |
| **GraphCompute** | 30 | 417 | `.gitignore`, `build.lua`, `CHANGELOG.md`, `LICENSE`, `README.md` | `api`, `build`, `design`, `drivers`, `examples`, `gate`, `manuals`, `plans`, `qa`, `reviews`, `scripts`, `src`, `support`, `testfiles`, `tests` |
| **LinAlgCompute** | 35 | 85 | `.gitignore`, `build.lua`, `CHANGELOG.md`, `fastlinalg.sty`, `LICENSE`, `lpcompute.sty`, `README.md` | `api`, `build`, `design`, `examples`, `gate`, `manuals`, `plans`, `qa`, `reviews`, `scripts`, `src`, `support`, `tests` |
| **ProbCompute** | 38 | 143 | `.gitignore`, `build.lua`, `CHANGELOG.md`, `fastprob.sty`, `LICENSE`, `README.md` | `api`, `build`, `design`, `examples`, `gate`, `manuals`, `plans`, `qa`, `reviews`, `scripts`, `src`, `support`, `tests` |
| **SeqCompute** | 28 | 143 | `.gitignore`, `build.lua`, `CHANGELOG.md`, `LICENSE`, `README.md` | `api`, `build`, `design`, `drivers`, `examples`, `gate`, `manuals`, `plans`, `qa`, `reviews`, `scripts`, `src`, `support`, `testfiles`, `tests` |
| **SetCompute** | 28 | 201 | `.gitignore`, `build.lua`, `CHANGELOG.md`, `LICENSE`, `README.md` | `api`, `build`, `design`, `drivers`, `examples`, `gate`, `manuals`, `plans`, `qa`, `reviews`, `scripts`, `src`, `support`, `testfiles`, `tests` |
| **TrigCompute** | 29 | 147 | `.gitignore`, `build.lua`, `CHANGELOG.md`, `LICENSE`, `README.md` | `api`, `build`, `design`, `drivers`, `examples`, `gate`, `manuals`, `plans`, `qa`, `reviews`, `scripts`, `src`, `support`, `testfiles`, `tests` |

---

## 2. Ma trận thư mục & tệp chuẩn (sau chuẩn hóa)

Dấu ✅ = có / đạt chuẩn, ⏸ = hoãn có chủ ý (ghi chú bên dưới), ℹ️ = ngoại lệ được ghi nhận.

| Hạng mục | Geo | Func | Stat | Graph | LinAlg | Prob | Seq | Set | Trig |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Tệp gốc bắt buộc** |
| Entry-point `.sty` (gốc hoặc `src/`) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `build.lua` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `README.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `CHANGELOG.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `LICENSE` (CC0 1.0) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `.gitignore` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Gốc gói gọn sạch | ℹ️ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Mã nguồn & Hạ tầng** |
| `src/` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `tests/` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `qa/` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `drivers/` | — | ✅ | ⏸ | ✅ | ⏸ | ⏸ | ✅ | ✅ | ✅ |
| `testfiles/` | ✅ | ✅ | ✅ | ✅ | ⏸ | ⏸ | ✅ | ✅ | ✅ |
| `build/` (`test`, `result`, `local`, `unpacked`) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `scripts/` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `support/` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `gate/` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Tài liệu** |
| `api/` + `api/README.md` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `manuals/` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `design/` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `plans/` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `reviews/` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Ví dụ** |
| `examples/` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `examples/common/` | — | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Quy ước tên `examples/` | ℹ️ | ✅ | ✅ | ✅ | ℹ️ | ℹ️ | ✅ | ✅ | ✅ |

---

## 3. Các ngoại lệ & điểm hoãn được ghi nhận

1. **Entry-point `.sty`:** `FuncCompute`, `GraphCompute`, `SeqCompute`, `SetCompute`, `TrigCompute` đặt entry-point tại `src/<pkg>.sty` (thay vì gốc gói) để tránh xung đột với `build.lua` (`sourcefiledir = "src"`). `GeoCompute`, `StatCompute` (`faststats.sty`), `LinAlgCompute` (`fastlinalg.sty` + `lpcompute.sty`), `ProbCompute` (`fastprob.sty`) đặt tại gốc gói.
2. **Gốc `GeoCompute` (ℹ️):** Giữ `fastgeo-manual.tex/.pdf`, `reference-commands.tex`, `style-package.tex`, `UPGRADING.md`, `COMMANDS.md` ở gốc vì bị ràng buộc bởi `build.lua` và ~25 script `tools/doc_*.py`. Đã chuyển 14 tệp `test_*.tex` vào `tests/scratch/`, `fastgeo-showcase.*` vào `manuals/`, `fastgeo-ctan.zip` vào `build/distrib/`, và xóa artifacts `.aux`/`.log` cũ.
3. **`drivers/` và `testfiles/` tại `LinAlgCompute`, `ProbCompute`, `StatCompute` (⏸):**
   - `ProbCompute` và `LinAlgCompute` hiện đặt mã đồ họa/trình bày bên trong `src/` và nạp bằng `\file_input:n` theo đường dẫn tương đối; tách ra `drivers/` và bật `l3build install`/`check` cần refactor kiến trúc riêng.
   - `StatCompute` giữ nguyên `core/`, `module1/`, `module2/` sau lớp wrapper `src/faststats-loader.sty`; `drivers/README.md` ghi rõ lộ trình khi tách tầng trình bày.
4. **Quy ước tên `examples/` (ℹ️):**
   - `GeoCompute`: đặt theo định lý & kỳ thi (`vmo_2026_geometry`, `imo_2024_geometry`, `feuerbach_theorem`).
   - `ProbCompute` & `LinAlgCompute`: giữ đánh số 3 chữ số (`example-001`–`example-017`).
   - 6 gói còn lại (`Func`, `Stat`, `Graph`, `Seq`, `Set`, `Trig`): thống nhất `example-NN_YYYY-MM-DD_<mo-ta>` (2 chữ số).
5. **Windows NTFS (StatCompute):** Đổi tên `fastStats.sty` → `faststats.sty`; do hệ thống tệp không phân biệt hoa/thường nên không đặt shim `fastStats.sty` riêng, nhưng `\usepackage{fastStats}` vẫn tự động nạp `faststats.sty` bình thường.
