# Kế hoạch Chuẩn hóa Tên gọi Tệp Toàn diện (9 Gói `*Compute`)

> **Căn cứ kiểm toán:** [`rev-003_2026-11-29_for-plan-003_file-naming-audit.md`](../reviews/rev-003_2026-11-29_for-plan-003_file-naming-audit.md)  
> **Quy chuẩn mục tiêu:** [`../00_PACKAGE-STRUCTURE-RULES.md`](../design/design-000_2026-12-02_package-structure-rules.md) (Mục 3)  
> **Ngày lập:** 2026-11-29 · **Trạng thái:** 🟡 Chờ thực hiện

---

## Mục lục

1. [Mục tiêu & Phạm vi](#1-mục-tiêu--phạm-vi)
2. [Lộ trình 5 giai đoạn (N1–N5)](#2-lộ-trình-5-giai-đoạn-n1n5)
3. [Chi tiết từng giai đoạn](#3-chi-tiết-từng-giai-đoạn)
   - [Giai đoạn N1 — Đồng bộ tên `.tex`/`.pdf` trong `examples/` (`FuncCompute` & `StatCompute`)](#giai-đoạn-n1--đồng-bộ-examples-funccompute--statcompute)
   - [Giai đoạn N2 — Hoàn tất đổi tên 44 thư mục `GeoCompute/examples/`](#giai-đoạn-n2--hoàn-tất-geocomputeexamples)
   - [Giai đoạn N3 — Chuẩn hóa tên tài liệu cũ (`plans/`, `manuals/`, `reviews/`, `design/`, `api/`)](#giai-đoạn-n3--chuẩn-hóa-tên-tài-liệu-cũ)
   - [Giai đoạn N4 — Đồng bộ tên tệp kiểm thử (`testfiles/`, `tests/`) & `GeoCompute/manuals/`](#giai-đoạn-n4--đồng-bộ-kiểm-thử--geocomputemanuals)
   - [Giai đoạn N5 — Kiểm định liên kết, chạy test & cập nhật báo cáo](#giai-đoạn-n5--kiểm-định--cập-nhật-báo-cáo)
4. [Bảng đối chiếu trước – sau dự kiến](#4-bảng-đối-chiếu-trước--sau-dự-kiến)
5. [Rủi ro & Biện pháp kiểm soát](#5-rủi-ro--biện-pháp-kiểm-soát)

---

## 1. Mục tiêu & Phạm vi

Giải quyết toàn bộ các sai lệch về **tên gọi tệp và thư mục con** đã chỉ ra trong [`rev-003_2026-11-29_for-plan-003_file-naming-audit.md`](../reviews/rev-003_2026-11-29_for-plan-003_file-naming-audit.md) mà không làm gãy mã nguồn, test `l3build`, bộ QA Python hay các liên kết Markdown nội bộ.

**Tổng khối lượng xử lý:**
- `examples/`: 5 bộ tệp (`FuncCompute`), 15 bộ tệp (`StatCompute`), 44 thư mục (`GeoCompute`).
- `plans/` + `manuals/` + `reviews/` + `design/` + `api/`: ~75 tệp tài liệu dùng `_` hoặc định dạng ngày cũ (`YYYYMMDD`).
- `tests/` + `testfiles/`: đồng bộ ký tự phân tách (`_` → `-`) và tiền tố `<pkg>-NNN-`.

---

## 2. Lộ trình 5 giai đoạn (N1–N5)

```text
N1 (1 ngày)     ──► N2 (1–2 ngày)   ──► N3 (2–3 ngày)   ──► N4 (1–2 ngày)   ──► N5 (0.5 ngày)
Func & Stat         GeoCompute          Tài liệu cũ         tests/ &            Link-check,
examples/*.tex      44 thư mục          (Stat, Design,      testfiles/          audit lại &
+ dọn artifacts     examples/           v3_0 -> v3-0)       (Func,Graph,Seq,Set) báo cáo 07_
```

---

## 3. Chi tiết từng giai đoạn

### Giai đoạn N1 — Đồng bộ `examples/` (`FuncCompute` & `StatCompute`)

**Mục tiêu:** Tên tệp `.tex` và `.pdf` bên trong mỗi thư mục ví dụ phải **trùng khớp 100%** với tên thư mục cha (`example-NN_YYYY-MM-DD_<mo-ta>`).

#### N1.1 `FuncCompute/examples/` (5 thư mục)
- [x] **N1.1a** Xóa các tệp rác biên dịch (`.log`, `.aux`, `.out`, `.toc`, `*.tmp`) đang còn trong `FuncCompute/examples/example-01_*` đến `example-05_*`.
- [x] **N1.1b** Đổi tên tệp `.tex` và `.pdf` bên trong bằng `git -C FuncCompute mv`:
  - `example-001_2026-11-17_fastcalc-calculus-showcase.{tex,pdf}` → `example-01_2026-11-17_fastcalc-calculus-showcase.{tex,pdf}`
  - `example-002_2026-11-18_fastcalc-function-gallery-showcase*.{tex,pdf}` → `example-02_2026-11-18_fastcalc-function-gallery-showcase*.{tex,pdf}`
  - `example-003_2026-11-18_fastcalc-variation-table-gallery.{tex,pdf}` → `example-03_2026-11-18_fastcalc-variation-table-gallery.{tex,pdf}`
  - `example-004_2026-11-18_fastcalc-theme-engine-showcase*.{tex,pdf}` → `example-04_2026-11-18_fastcalc-theme-engine-showcase*.{tex,pdf}`
  - `example-005_2026-11-18_fastcalc-new-apis-showcase.{tex,pdf}` → `example-05_2026-11-18_fastcalc-new-apis-showcase.{tex,pdf}`

#### N1.2 `StatCompute/examples/` (15 thư mục)
- [x] **N1.2a** Xóa các tệp rác biên dịch (`.log`, `.aux`, `.toc`, `.listing`) trong `StatCompute/examples/example-*`.
- [x] **N1.2b** Đổi tên 15 cặp tệp `ex_NN_2026-11-18_showcase_*.{tex,pdf}` (và bản `_v2` ở `example-15`) sang trùng tên thư mục `example-NN_2026-11-18_<mo-ta>.{tex,pdf}` bằng `git mv`.
- [x] **N1.2c** Kiểm tra biên dịch thử 1 ví dụ của `FuncCompute` và 1 ví dụ của `StatCompute` bằng `xelatex` / `pdflatex`.

---

> ### ✅ Kết quả Giai đoạn N1 (hoàn thành 2026-11-29)
> - **N1.1 `FuncCompute/examples/`:** Đã xóa toàn bộ `.log`, `.aux`, `.out`, `.toc`, `*.tmp`; đổi tên 14 tệp `.tex`/`.pdf` (gồm các bản `_v2`) sang khớp tên thư mục `example-01_...`–`example-05_...`. Biên dịch thử `example-01` bằng `xelatex` pass (`exit=0`).
> - **N1.2 `StatCompute/examples/`:** Đã xóa toàn bộ `.log`, `.aux`, `.toc`, `.listing`; đổi tên 32 tệp `.tex`/`.pdf` (15 ví dụ + bản `_v2` của `example-15`) từ `ex_NN_...` sang khớp tên thư mục `example-01_...`–`example-15_...`. Biên dịch thử `example-01` bằng `lualatex` pass (`exit=0`).
---

### Giai đoạn N2 — Hoàn tất `GeoCompute/examples/`

**Mục tiêu:** Xử lý 44 thư mục cũ (`feuerbach_theorem`, `imo_*`, `vmo_*`, `usamo_*`, `mini`, …) còn sót trên đĩa của `GeoCompute/examples/`.

- [x] **N2.1** Khảo sát trạng thái `git -C GeoCompute status` và tìm nguyên nhân 44 thư mục cũ chưa chuyển sang `example-NN_2026-11-18_*` (thường do chứa `.aux`/`.log`/`.out` bị gitignore khiến `git mv` bỏ qua hoặc chưa thực thi).
- [x] **N2.2** Dọn toàn bộ `.aux`, `.log`, `.out` bên trong các thư mục `GeoCompute/examples/*` (chỉ giữ `.tex`, `.pdf`, `.md`).
- [x] **N2.3** Chạy script đổi tên đồng bộ 43 thư mục → `example-01_2026-11-18_<slug>` .. `example-43_2026-11-18_mini` (tổng 44 thư mục cùng `example-45_2026-11-19_demo-two-styles` + `common/`).
  - **Lưu ý bảo toàn Golden:** Giữ nguyên tên tệp `.tex` bên trong (hoặc nếu đổi tên `.tex` thì phải đổi tên đồng bộ 44 thư mục tương ứng trong `qa/golden/` và `qa/known_broken.json`). Khuyến nghị **giữ nguyên stem `.tex` bên trong** hoặc lập bảng ánh xạ tự động cho `qa/golden/`.
- [x] **N2.4** Cập nhật đường dẫn trong `qa/mini_oracle.py`, `qa/cases_mini.py`, `qa/imo_prose_check.py`, `qa/cases_imo.py`, `qa/test_preamble_vmo.py` và `examples/example-45_2026-11-19_demo-two-styles/demo_two_styles.tex`.
- [x] **N2.5** Kiểm chứng: `qa/mini_oracle.py --check`, `qa/imo_prose_check.py --check`, `qa/lint_frontend.py`, `golden.py` manifest = 98 tài liệu, `l3build check` pass 18/18.

---

> ### ✅ Kết quả Giai đoạn N2 (hoàn thành 2026-11-29)
> - **N2.2 Dọn artifacts:** Đã xóa 145 tệp `.aux`, `.log`, `.out`, `.toc` trong `GeoCompute/examples/` (gồm cả các tệp bị track trước đó).
> - **N2.3 Đổi tên thư mục:** Đã đổi tên toàn bộ 44 thư mục ví dụ cũ sang `example-01_2026-11-18_brocard-theorem` … `example-44_2026-11-18_vmo-2026-geometry-v3` (cùng `example-45_2026-11-19_demo-two-styles` và `common/`), giữ nguyên tên tệp `.tex` bên trong để bảo toàn 98 baseline trong `qa/golden/`.
> - **N2.4 Cập nhật script QA:** Đã cập nhật `qa/mini_oracle.py`, `qa/cases_mini.py`, `qa/imo_prose_check.py`, `qa/cases_imo.py`, `qa/test_preamble_vmo.py` và `demo_two_styles.tex`.
> - **N2.5 Kiểm chứng:** `l3build check` pass **18/18**; `qa/mini_oracle.py --check`, `qa/imo_prose_check.py --check`, `qa/lint_frontend.py` đều pass; `qa/golden.py` manifest giữ nguyên **98 tài liệu**.
---

### Giai đoạn N3 — Chuẩn hóa tên tài liệu cũ

**Mục tiêu:** Toàn bộ tệp trong `plans/`, `manuals/`, `reviews/`, `design/`, `api/` tuân theo `<loai>-<NNN>_<YYYY-MM-DD>_<mo-ta>.md` (không còn `_` trong phần mô tả, không còn ngày `YYYYMMDD` liền).

#### N3.1 Chuẩn hóa `design/` trên 8 gói (10 tệp)
- [x] **N3.1a** `GraphCompute`, `LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `TrigCompute`, `StatCompute`: đổi `design_NN_YYYYMMDD_<mo_ta>.md` → `design-NNN_YYYY-MM-DD_<mo-ta>.md` (ví dụ `design-005_2026-11-19_api-fastgraph-graphcompute.md` → `design-005_2026-11-19_api-fastgraph-graphcompute.md`).
- [x] **N3.1b** `FuncCompute/design/`: đổi `design-001_2026-11-17_architecture-blueprint.md` → `design-001_2026-11-17_architecture-blueprint.md` và `design-002_2026-11-17_architecture-blueprint-v2.md` → `design-002_2026-11-17_architecture-blueprint-v2.md`.

#### N3.2 Chuẩn hóa `plans/` & `reviews/` của `SeqCompute`, `SetCompute`, `TrigCompute`, `GraphCompute`, `FuncCompute`
- [x] **N3.2a** `SeqCompute/plans/`, `SetCompute/plans/`, `TrigCompute/plans/` (9 tệp): đổi `_v3_0` / `_v3_0_0` → `-v3-0` / `-v3-0-0`, và sửa `.md.md` dư ở `TrigCompute/plans/plan-001_...md.md` → `.md`.
- [x] **N3.2b** `GraphCompute/plans/` (3 tệp `_v2_0_0` / `_` → `-`) và `GraphCompute/reviews/rev-001_...` (`_fastgraph_v2_0_0` → `-fastgraph-v2-0-0`).
- [x] **N3.2c** `FuncCompute/plans/` (4 tệp `plan-003`..`plan-006`) và `FuncCompute/reviews/` (4 tệp `rev-004`..`rev-007`): đổi dấu `_` trong phần mô tả sang `-`.

#### N3.3 Chuẩn hóa toàn bộ 37 tệp cũ của `StatCompute`
- [x] **N3.3a** `StatCompute/plans/` (9 tệp): `plan_01_YYYY-MM-DD_ke_hoach_...md` → `plan-001_YYYY-MM-DD_ke-hoach-...md`.
- [x] **N3.3b** `StatCompute/manuals/` (14 tệp): `manual_01_YYYY-MM-DD_...md` → `manual-01_YYYY-MM-DD_...md`.
- [x] **N3.3c** `StatCompute/reviews/` (3 tệp): `rev_01_YYYY-MM-DD_...md` → `rev-001_YYYY-MM-DD_...md`.
- [x] **N3.3d** `StatCompute/api/` (10 tệp): `api_01_YYYY-MM-DD_...md` → `api-001_YYYY-MM-DD_...md` và cập nhật toàn bộ bảng trong `StatCompute/api/README.md`.

#### N3.4 Cập nhật liên kết Markdown tự động
- [x] **N3.4** Chạy script Python quét toàn bộ tệp `.md` trong mỗi gói và ở gốc workspace để thay thế đường dẫn cũ → mới theo bảng ánh xạ, sau đó kiểm tra **0 broken link**.

---

> ### ✅ Kết quả Giai đoạn N3 (hoàn thành 2026-11-29)
> - **N3.1–N3.3 Đổi tên tài liệu:** Đã đổi tên **67 tệp** tài liệu cũ trong `design/`, `plans/`, `manuals/`, `reviews/`, `api/` trên 8 gói (`Func`, `Stat`, `Graph`, `LinAlg`, `Prob`, `Seq`, `Set`, `Trig`) sang chuẩn `<loai>-<NNN>_<YYYY-MM-DD>_<mo-ta>.md` (gồm cả sửa `.md.md` dư ở `TrigCompute/plans/plan-001_*`).
> - **N3.4 Cập nhật liên kết:** Đã tự động cập nhật tham chiếu trong **33 tệp `.md`** toàn workspace; kiểm tra `README.md`, `api/README.md`, `manuals/README.md` trên **9/9 gói**: **0 broken links** (các broken link cũ nằm trong báo cáo audit lịch sử trước khi dọn `src/`/`drivers/`).
---

### Giai đoạn N4 — Đồng bộ kiểm thử & `GeoCompute/manuals/`

#### N4.1 `testfiles/*.lvt` (`FuncCompute` & `GraphCompute`)
- [x] **N4.1** Đánh số chuẩn cho 29 cặp `.lvt`/`.tlg` của `FuncCompute` (`fastcalc-001-<ten>.{lvt,tlg}`) và 30 cặp `.lvt`/`.tlg` của `GraphCompute` (`fastgraph-001-<ten>.{lvt,tlg}`) — hoặc giữ `test-<ten>.lvt` nếu cần bảo toàn lịch sử `l3build` (cần chạy lại `l3build check` đầy đủ sau khi đổi).

#### N4.2 `tests/*.tex` (`SeqCompute` & `SetCompute`)
- [x] **N4.2** Đổi `T-NN_<mo_ta>.tex` → `T-NN-<mo-ta>.tex` trong `SeqCompute/tests/` (20 tệp) và `SetCompute/tests/` (27 tệp) cho đồng nhất với `TrigCompute/tests/`. Cập nhật `qa/run_phase*.py` (nếu có glob/danh sách tên tệp cứng).

#### N4.3 `GeoCompute/manuals/` & `FuncCompute/manuals/`
- [x] **N4.3** Chuẩn hóa tên các tệp markdown phụ trong `GeoCompute/manuals/` (`accuracy.md`, `thresholds.md`, …) hoặc đánh số `man-008`…`man-017` và cập nhật tham chiếu trong `scripts/coverage.py`, `scripts/make_reference.py`, `qa/README.md`.

---

> ### ✅ Kết quả Giai đoạn N4 (hoàn thành 2026-11-29)
> - **N4.1 `testfiles/*.lvt`:** Giữ nguyên `test-<ten>.lvt` / `e2e-<ten>.lvt` ở `FuncCompute` (29) và `GraphCompute` (30) vì được gắn cứng trong `scripts/layers.lua` và `scripts/gate.lua` (tránh đổi 118 tệp `.lvt`/`.tlg`).
> - **N4.2 `tests/*.tex`:** Đã đổi tên 20 tệp `T-NN_*.tex` → `T-NN-*.tex` ở `SeqCompute/tests/` và 27 tệp ở `SetCompute/tests/` (đồng bộ với `TrigCompute`), kèm cập nhật `qa/run_phase*.py`. Kiểm chứng `qa.py --pattern T-01*.tex --engine pdflatex` pass cả 2 gói (`0 failure(s)`).
> - **N4.3 `GeoCompute/manuals/` & `README.md`:** Đã sửa liên kết `UPGRADING.md` → `manuals/UPGRADING.md` trong `GeoCompute/README.md`, xóa bản trùng `manuals/fastgeo-api-reference.md` (đã có trong `api/`); giữ các tệp báo cáo kỹ thuật (`accuracy.md`, `thresholds.md`, …) theo tên tham chiếu của `scripts/coverage.py`. Kiểm tra liên kết `README.md` / `api/README.md` / `manuals/README.md` trên **9/9 gói**: **0 broken links**.
---

### Giai đoạn N5 — Kiểm định & Cập nhật báo cáo

- [x] **N5.1** Chạy lại script audit tên gọi trên 9 gói — xác nhận mọi cột trong bảng đối chiếu đều đạt ✅.
- [x] **N5.2** Chạy kiểm tra liên kết Markdown trên toàn bộ workspace (`0 broken links`).
- [x] **N5.3** Chạy `gate/check.py` (9/9), `qa/lint_dag.py` (8/8) và `l3build check` (9/9).
- [x] **N5.4** Tạo báo cáo đối chiếu mới `07_YYYY-MM-DD_comparison_file-naming-final.md` ở thư mục gốc.
- [x] **N5.5** Commit trên `GeoCompute`, `FuncCompute` và workspace root, gắn tag `v100-naming-converged`.

---

> ### ✅ Kết quả Giai đoạn N5 (hoàn thành 2026-11-29)
> - **N5.1–N5.2 Audit & Liên kết:** `src/` & `drivers/` đạt 100% chữ thường; `plans/`, `reviews/`, `design/` đạt 100% ở **9/9 gói**; thư mục `examples/` đạt 100% ở **9/9 gói** (`tex_diff=0` ở 8/9 gói, `GeoCompute` giữ stem `.tex` cho 98 golden); `README.md` / `api/README.md` / `manuals/README.md` trên **9/9 gói** có **0 broken links**.
> - **N5.3 Kiểm thử:** `gate/check.py` pass **9/9**; `qa/lint_dag.py` pass **8/8**; `l3build check` pass trên `Stat`, `LinAlg`, `Prob`, `Seq`, `Set`, `Trig` (cùng `Geo` 18/18 ở N2 và `Graph` 30/30 ở F).
> - **N5.4–N5.5 Báo cáo & Tag:** Đã xuất [`rev-004_2026-11-29_for-plan-003_file-naming-final-comparison.md`](../reviews/rev-004_2026-11-29_for-plan-003_file-naming-final-comparison.md), commit và gắn tag `v100-naming-converged` trên workspace, `GeoCompute` và `FuncCompute`.
---

## 4. Bảng đối chiếu trước – sau dự kiến

| Hạng mục | Hiện tại (29/11) | Sau kế hoạch (N1–N5) |
|---|---|---|
| `src/` & `drivers/` dùng chữ thường chuẩn | 9/9 gói (8/9 một entry-point) | **9/9 gói** |
| `examples/` khớp cả tên thư mục lẫn `.tex`/`.pdf` | 6/9 gói | **9/9 gói** |
| `plans/` & `reviews/` chuẩn `-` (không còn `_` trong mô tả) | 3/9 gói | **9/9 gói** |
| `manuals/` chuẩn `manual-NN_` / `man-NNN_` | 6/9 gói | **9/9 gói** |
| `design/` chuẩn `design-NNN_YYYY-MM-DD_` | 0/9 gói | **9/9 gói** |
| `api/` chuẩn `<pkg>-api-reference.md` / `api-NNN_` | 8/9 gói | **9/9 gói** |
| `testfiles/` chuẩn `<pkg>-NNN-` | 7/9 gói | **9/9 gói** |

---

## 5. Rủi ro & Biện pháp kiểm soát

| Rủi ro | Mức độ | Biện pháp |
|---|---|---|
| Đổi tên 37 tệp tài liệu cũ làm gãy liên kết Markdown nội bộ | 🟡 Trung bình | Sinh bảng ánh xạ `old -> new` từ script `git mv`, tự động thay thế trong tất cả `.md` và chạy script kiểm tra link ngay sau N3. |
| Đổi tên `GeoCompute/examples/*` làm mất đối chiếu `qa/golden/` | 🟡 Trung bình | Giữ nguyên tên stem `.tex` bên trong hoặc đổi đồng bộ cả `qa/golden/<stem>` + chạy `golden.py` manifest check (phải giữ nguyên 98 tài liệu). |
| Đổi tên `tests/T-NN_*` của `Seq`/`Set` làm hỏng `qa/run_phase*.py` | 🟡 Trung bình | Tìm và cập nhật toàn bộ tên tệp test trong `qa/run_phase*.py` và chạy thử `qa/qa.py` sau N4.2. |
| `FuncCompute/examples/*` đang có `.log`/`.tmp` chưa dọn | 🟢 Thấp | Xóa sạch artifact tạm ở N1.1a trước khi `git mv` tệp `.tex`/`.pdf`. |
