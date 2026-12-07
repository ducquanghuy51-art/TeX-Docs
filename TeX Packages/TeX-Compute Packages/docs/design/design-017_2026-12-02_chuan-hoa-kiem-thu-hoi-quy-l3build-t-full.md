# Đặc tả Chuẩn hóa Kiểm thử Hồi quy `l3build` Mức `T-Full` (`design-017`)

- **Ngày ban hành:** 2026-12-02
- **Trạng thái:** Đã phê duyệt phương án (`T-Full` từ `rev-017`) — Sẵn sàng triển khai theo lộ trình `R1` → `R5`.
- **Phạm vi:** Thư mục `testfiles/` (`*.lvt`, `*.tlg`) của toàn bộ 9 gói `*Compute` (`FuncCompute`, `GeoCompute`, `GraphCompute`, `LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `StatCompute`, `TrigCompute`).
- **Kế thừa:** `design-000` (cấu trúc & đặt tên `testfiles/`), `design-015` (driver L1 & 4+1 theme), `design-016` (cú pháp `{id}[keys]`, `[into=\macro]`, `100% kebab-case`, `\NewExpandableDocumentCommand` cho `*Val`).

---

## 1. Mục tiêu & Chỉ tiêu Định lượng (`T-Full`)

1. **Độ phủ lệnh công khai trong `testfiles/*.lvt`:** Đạt **≥ 85%** tổng số `DocumentCommand` công khai trên **từng gói** trong 9/9 gói (so với mức trung bình `22,6%` hiện tại).
2. **Khóa cứng hợp đồng `design-015` & `design-016` trên 9/9 gói:** Mỗi gói có tối thiểu 1 tệp hợp đồng chuyên biệt (`*-900-contract-syntax-theme.lvt`) kiểm chứng đầy đủ cú pháp chuẩn, `\*Val`, `\*Get[into=]`, `\*Print`, `kebab-case`, `[draw]`/`[nodraw]` guard, 4 theme chuẩn và `class-sync`.
3. **Đa engine 100% (`pdftex`, `xetex`, `luatex`):** Toàn bộ tệp `.lvt` mới phải sinh cùng một `.tlg` chuẩn và chạy qua `l3build check` trên cả 3 engine (`All checks passed`) cùng `python <Pkg>/gate/check.py` (`EXIT=0`).
4. **Bảo toàn tài sản ổn định:** Giữ nguyên `77` tệp `.lvt` đang pass của `GraphCompute` (30), `FuncCompute` (29) và `GeoCompute` (18); mọi `.lvt` tạo mới dùng chuẩn đặt tên `<pkg>-NNN-<mo-ta>.lvt`.

---

## 2. Quy chuẩn Viết `.lvt` & Sinh `.tlg` Đa Engine

### 2.1. Quy ước đặt tên tệp
- Định dạng bắt buộc: `<pkg>-<NNN>-<mo-ta-ngan>.lvt` và `<pkg>-<NNN>-<mo-ta-ngan>.tlg`
  - `000`: Smoke test (`<pkg>-000-smoke.lvt`).
  - `001`–`089`: Kiểm thử từng mô-đun tính toán, truy xuất, driver bảng/thi, driver TikZ (chuyển đổi & nâng cấp từ `tests/*.tex` / `qa/*.tex`).
  - `900`: Kiểm thử hợp đồng chuẩn hóa (`<pkg>-900-contract-syntax-theme.lvt`).
  - `901`: Kiểm thử riêng guard `[nodraw]` (nếu cần tách file để kiểm tra không nạp TikZ).

### 2.2. Khung `.lvt` chuẩn đa engine (`pdftex`, `xetex`, `luatex`)
```latex
\documentclass{article}
\input{regression-test.tex}
\usepackage[draw]{<pkg>}

\START
\TEST{<ten-nhom-kiem-thu>}{%
  % Thực thi lệnh tạo/tính toán -> dùng \edef + \TYPE để ghi giá trị xác định vào .tlg
  % Bọc phần xuất hình TikZ / bảng phức tạp (nếu có box/font phụ thuộc engine) bằng:
  \OMIT
  % ... lệnh vẽ ...
  \TIMO
  \TYPE{draw-ok}
}
\END
```
- **Quy tắc chống lệch `.tlg` giữa 3 engine:**
  - **Cấm** nạp `fontspec`, chọn font hệ thống hoặc đặt chuỗi Unicode có dấu trực tiếp trong nội dung xuất vào `.tlg` (nếu cần test tiếng Việt ở driver thì kiểm tra bên trong `\OMIT ... \TIMO` và chỉ `\TYPE` mã ASCII xác định ra `.tlg`).
  - Mọi giá trị số/biểu thức kiểm chứng qua `\TYPE{key=\<Pfx>Val{id.prop}}` hoặc `\edef\tmp{\<Pfx>Val{id.prop}}\TYPE{key=\tmp}`.
  - Khi thêm `.lvt` mới, tạo `.tlg` bằng `l3build save -e pdftex <ten-test>` rồi chạy `l3build check` để xác minh **cả 3 engine** khớp 100%.

---

## 3. Hợp đồng Kiểm thử Bắt buộc (`*-900-contract-syntax-theme.lvt`)

Mọi gói (`9/9`) bắt buộc phải có tệp `<pkg>-900-contract-syntax-theme.lvt` chứa đủ **5 nhóm `\TEST`**:

1. **`C1 — Cú pháp {id}[keys] & kebab-case`:** Tạo tối thiểu 1 đối tượng bằng `\<Pfx><Cmd>{<id>}[<keys>]` với khóa `kebab-case`.
2. **`C2 — Expandable *Val`:** Đánh giá `\<Pfx>Val{<id>.<prop>}` bên trong `\edef` và `\TYPE` ra `.tlg`.
3. **`C3 — *Get[into=\macro] & *Print`:** Trích giá trị qua `\<Pfx>Get{<id>.<prop>}[into=\myVar]` và in thử `\<Pfx>Print{<id>.<prop>}[...]` (bọc `\OMIT`/`\TIMO` nếu xuất toán học phức tạp, kèm `\TYPE` biến `\myVar`).
4. **`C4 — Driver & 4 Theme chuẩn (`design-015`):** Kích hoạt lần lượt `sgk-vietnam`, `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu` qua `\<Pfx>Theme{...}` và `\<Pfx>Theme*{...}`, vẽ thử một đối tượng trong `\OMIT ... \TIMO`.
5. **`C5 — Cầu nối `.cls` (`class-sync`):** Định nghĩa bộ token L1 giả lập (`\definecolor{tcCanvas}{HTML}{FFFFFF}`, `tcInk`, `tcPrimary`, `tcSecondary`, `tcAccent`, `\def\tcClassThemeActive{1}`), gọi `\<Pfx>Theme{class-sync}` và xác nhận không lỗi biên dịch.
6. **Guard `[nodraw]` (`*-901-nodraw-guard.lvt`):** Nạp `\usepackage[nodraw]{<pkg>}` (hoặc mặc định), kiểm chứng `\l__<pkg>_has_draw_bool` (hoặc tương đương `tikz` không tự nạp) hoạt động đúng.

---

## 4. Bản đồ Chuyển đổi `T-Full` theo 9 Gói

| Gói | Hiện có (`.lvt`) | Nguồn chuyển đổi (`tests/` / `qa/`) | Mục tiêu `T-Full` (`.lvt` dự kiến) | Phủ lệnh mục tiêu |
| :--- | :---: | :--- | :--- | :---: |
| **`LinAlgCompute`** | 1 | `qa/phase1`..`phase4`, `qa/mwe-*`, `tests/` | `001`..`006` (store/matrix, system/ineq, LP optimize, Gauss/param, pedagogy, TikZ) + `900`, `901` (`~9 .lvt`) | ≥ 85% (≥ 26/30) |
| **`ProbCompute`** | 1 | `tests/phase1`..`phase5`, `cornell-theme` | `001`..`008` (comb/classical, events/incexc, tree/Bayes/urn, distributions, RV/transform, Newton, exam/table, TikZ) + `900`, `901` (`~11 .lvt`) | ≥ 85% (≥ 38/44) |
| **`SeqCompute`** | 1 | `tests/T-01`..`T-21` | `001`..`008` (access/prog, diff/transform, sum/find, limit/induction, recurrence, finance 1–2, table/exam, TikZ) + `900`, `901` (`~11 .lvt`) | ≥ 85% (≥ 36/42) |
| **`SetCompute`** | 1 | `tests/T-01`..`T-28` | `001`..`008` (real/eval/rel, ineq/param, finite/ops, logic/equiv, quantifier/cond, karnaugh, venn, table/exam/TikZ) + `900`, `901` (`~11 .lvt`) | ≥ 85% (≥ 36/42) |
| **`StatCompute`** | 1 | `tests/T-01`..`T-09` + API getters/IR | `001`..`010` (discrete/grouped/probmult, transform/lifecycle, m2 getters batch 1–4, IR export, tables/exam, fastplots) + `900`, `901` (`~13 .lvt`) | ≥ 85% (≥ 160/188) |
| **`TrigCompute`** | 1 | `tests/T-01`..`T-28` | `001`..`008` (angle/convert, transform/id, eq/param, ineq/extrema, roots/domain, triangle/wave, table/exam, TikZ) + `900`, `901` (`~11 .lvt`) | ≥ 85% (≥ 38/44) |
| **`GeoCompute`** | 18 | `tests/*.tex` (152 tệp) + `GeoPrint`/`GeoGet` | Giữ 18 tệp cũ + bổ sung `fastgeo-013`..`018` (phủ nhóm lệnh điểm/đường/tròn/nón/3D còn thiếu) + `900`, `901` (`~26 .lvt`) | ≥ 85% (≥ 133/156) |
| **`FuncCompute`** | 29 | Phần `CalcVal`/`CalcPrint`/commands còn thiếu | Giữ 29 tệp cũ + bổ sung `fastcalc-030`..`031` (phủ 12 lệnh còn sót) + `900`, `901` (`~33 .lvt`) | ≥ 85% (≥ 45/52) |
| **`GraphCompute`** | 30 | Đã đạt `95,6%` | Giữ 30 tệp cũ + bổ sung `fastgraph-900-contract-syntax-theme.lvt`, `901` (`32 .lvt`) | ≥ 95% (≥ 43/45) |

---

## 5. Lộ trình Triển khai 5 Giai đoạn (`R1` → `R5`)

| Giai đoạn | Phạm vi | Đầu ra chính | Kiểm chứng bắt buộc |
| :---: | :--- | :--- | :--- |
| **R1** | Toàn bộ 9 gói | Tạo `*-900-contract-syntax-theme.lvt` + `*-901-nodraw-guard.lvt` (kèm `.tlg`) cho cả 9/9 gói | `l3build check` + `gate/check.py` PASS 9/9 |
| **R2** | `LinAlgCompute`, `ProbCompute` | Xây dựng đủ bộ `.lvt`/`.tlg` đạt ≥ 85% phủ lệnh cho 2 gói | `l3build check` + `gate/check.py` + đo % phủ |
| **R3** | `SeqCompute`, `SetCompute` | Xây dựng đủ bộ `.lvt`/`.tlg` đạt ≥ 85% phủ lệnh cho 2 gói | `l3build check` + `gate/check.py` + đo % phủ |
| **R4** | `StatCompute`, `TrigCompute` | Xây dựng đủ bộ `.lvt`/`.tlg` đạt ≥ 85% phủ lệnh cho 2 gói | `l3build check` + `gate/check.py` + đo % phủ |
| **R5** | `GeoCompute`, `FuncCompute`, `GraphCompute` + Quy tắc | Bổ sung phủ ≥ 85% cho `Geo`/`Func`, `CHANGELOG.md`, **cập nhật quy tắc `design-017` vào `AGENTS.md` & `.agents/rules/`** | `l3build check` + `gate/check.py` PASS 9/9 |

---

## 6. Tiêu chí Nghiệm thu & Cập nhật Quy tắc (Meta-Rule)

- Chỉ coi `design-017` hoàn tất khi:
  1. Cả **9/9 gói** đạt **≥ 85%** độ phủ `DocumentCommand` công khai trong `testfiles/*.lvt`.
  2. Cả **9/9 gói** PASS `l3build check` (trên cả `pdftex`, `xetex`, `luatex`) và `python <Pkg>/gate/check.py`.
  3. Quy chuẩn kiểm thử `design-017` được ghi chính thức vào `AGENTS.md` và `.agents/rules/testing-standards.md` ngay tại giai đoạn `R5` (theo đúng Meta-Rule Mục 6 của `AGENTS.md`).
