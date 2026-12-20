# Tài liệu Dự án `TeX-Compute Packages`

Thư mục `docs/` lưu trữ tập trung tài liệu kiến trúc, kế hoạch và đánh giá cấp dự án tổng thể theo cấu trúc chuẩn:

- `design/` — Đặc tả thiết kế, kiến trúc và quy chuẩn (`design-<STT>_<YYYY-MM-DD>_<mo-ta>.md`)
- `plans/` — Kế hoạch triển khai, lộ trình thực thi (`plan-<STT>_<YYYY-MM-DD>_<mo-ta>.md`)
- `reviews/` — Báo cáo rà soát, kiểm toán, đánh giá (`rev-<STT>_<YYYY-MM-DD>_<mo-ta>.md`)
- `templates/` — Khuôn mẫu dùng chung (`class-sync-demo/` theo `design-015`; `examples/` theo `design-014` chỉ còn giá trị lịch sử)

> `api/`, `manuals/`, `examples/` đã gỡ khỏi các gói. Tài liệu nói về các thư mục này (`design-012`, `design-014`, `rev-012`, `rev-013`) là hồ sơ lịch sử.

## 1. Thiết kế & Quy chuẩn (`docs/design/`)

| STT | Ngày | Tài liệu | Phạm vi |
|---:|---|---|---|
| **000** | 2026-12-02 | [design-000_2026-12-02_package-structure-rules.md](./design/design-000_2026-12-02_package-structure-rules.md) | Quy chuẩn cấu trúc, thư mục `docs/` & đặt tên cho dự án tổng thể và 9 gói `*Compute` |
| **001** | 2026-11-19 | [design-001_2026-11-19_de-xuat-kien-truc-backend-latex-gdpt2018.md](./design/design-001_2026-11-19_de-xuat-kien-truc-backend-latex-gdpt2018.md) | Đề xuất kiến trúc backend tính toán LaTeX GDPT 2018 |
| **002** | 2026-11-19 | [design-002_2026-11-19_api-fastlinalg-lpcompute.md](./design/design-002_2026-11-19_api-fastlinalg-lpcompute.md) | Đặc tả API `fastLinAlg` / `LPCompute` |
| **003** | 2026-11-19 | [design-003_2026-11-19_api-fasttrig-trigcompute.md](./design/design-003_2026-11-19_api-fasttrig-trigcompute.md) | Đặc tả API `fastTrig` / `TrigCompute` (v1.0) |
| **004** | 2026-11-19 | [design-004_2026-11-19_api-fastprob-probcompute.md](./design/design-004_2026-11-19_api-fastprob-probcompute.md) | Đặc tả API `fastProb` / `ProbCompute` (v1.0) |
| **005** | 2026-11-19 | [design-005_2026-11-19_api-fastgraph-graphcompute.md](./design/design-005_2026-11-19_api-fastgraph-graphcompute.md) | Đặc tả API `fastGraph` / `GraphCompute` (v2.0) |
| **006** | 2026-11-19 | [design-006_2026-11-19_api-fastset-logiccompute.md](./design/design-006_2026-11-19_api-fastset-logiccompute.md) | Đặc tả API `fastSet` / `LogicCompute` (v1.0) |
| **007** | 2026-11-19 | [design-007_2026-11-19_api-fastseq-fincompute.md](./design/design-007_2026-11-19_api-fastseq-fincompute.md) | Đặc tả API `fastSeq` / `FinCompute` (v1.0) |
| **008** | 2026-11-20 | [design-008_2026-11-20_api-fasttrig-trigcompute-v2.md](./design/design-008_2026-11-20_api-fasttrig-trigcompute-v2.md) | Đặc tả API `fastTrig` / `TrigCompute` (v2.0) |
| **009** | 2026-11-20 | [design-009_2026-11-20_api-fastprob-probcompute-v2.md](./design/design-009_2026-11-20_api-fastprob-probcompute-v2.md) | Đặc tả API `fastProb` / `ProbCompute` (v2.0) |
| **010** | 2026-11-20 | [design-010_2026-11-20_api-fastset-logiccompute-v2.md](./design/design-010_2026-11-20_api-fastset-logiccompute-v2.md) | Đặc tả API `fastSet` / `LogicCompute` (v2.0) |
| **011** | 2026-11-20 | [design-011_2026-11-20_api-fastseq-fincompute-v2.md](./design/design-011_2026-11-20_api-fastseq-fincompute-v2.md) | Đặc tả API `fastSeq` / `FinCompute` (v2.0) |
| **012** | 2026-12-02 | [design-012_2026-12-02_chuan-hoa-he-thong-api-va-tai-lieu-api.md](./design/design-012_2026-12-02_chuan-hoa-he-thong-api-va-tai-lieu-api.md) | Đặc tả chuẩn hóa hệ thống API & tài liệu `api/` cho 9 gói `*Compute` |
| **013** | 2026-12-02 | [design-013_2026-12-02_chuan-hoa-quy-uoc-dat-ten-lenh-toan-du-an.md](./design/design-013_2026-12-02_chuan-hoa-quy-uoc-dat-ten-lenh-toan-du-an.md) | Đặc tả chuẩn hóa quy ước đặt tên lệnh cho 9 dự án con `*Compute` |
| **014** | 2026-12-02 | [design-014_2026-12-02_chuan-hoa-vi-du-thuc-te-va-quy-chuan-examples.md](./design/design-014_2026-12-02_chuan-hoa-vi-du-thuc-te-va-quy-chuan-examples.md) | Quy chuẩn ví dụ thực tế & hệ thống `examples/` cho toàn bộ 9 gói `*Compute` |
| **015** | 2026-12-02 | [design-015_2026-12-02_chuan-hoa-driver-ve-va-he-thong-theme.md](./design/design-015_2026-12-02_chuan-hoa-driver-ve-va-he-thong-theme.md) | Đặc tả chuẩn hóa driver vẽ hình (L1), 4+1 theme chuẩn & cầu nối `.cls` (`class-sync`) |
| **016** | 2026-12-02 | [design-016_2026-12-02_chuan-hoa-cu-phap-lenh-va-khoa-9-goi.md](./design/design-016_2026-12-02_chuan-hoa-cu-phap-lenh-va-khoa-9-goi.md) | Đặc tả chuẩn hóa cú pháp lệnh (`{id}[keys]`, `into=\macro`), 100% `kebab-case` & bỏ `g` cho 9 gói |
| **017** | 2026-12-02 | [design-017_2026-12-02_chuan-hoa-kiem-thu-hoi-quy-l3build-t-full.md](./design/design-017_2026-12-02_chuan-hoa-kiem-thu-hoi-quy-l3build-t-full.md) | Đặc tả chuẩn hóa kiểm thử hồi quy `l3build` mức `T-Full` (≥ 85% phủ lệnh, hợp đồng `design-015`/`016`) |
| **018** | 2026-12-19 | [design-018_2026-12-19_de-xuat-loi-so-dung-chung.md](./design/design-018_2026-12-19_de-xuat-loi-so-dung-chung.md) | Đề xuất lõi số dùng chung (`fastnum`), chưa triển khai |

## 2. Bảng ánh xạ Plan ↔ Review (`docs/plans/` ↔ `docs/reviews/`)

| STT | Ngày | Plan (`docs/plans/`) | Review liên quan (`docs/reviews/`) | Phạm vi & Trạng thái |
|---:|---|---|---|---|
| **001** | 2026-11-28 | [plan-001_2026-11-28_standardization-v1-phases-0-to-8.md](./plans/plan-001_2026-11-28_standardization-v1-phases-0-to-8.md) | [rev-001_2026-11-28_for-plan-001_structure-comparison-initial-and-post.md](./reviews/rev-001_2026-11-28_for-plan-001_structure-comparison-initial-and-post.md) | Chuẩn hóa cấu trúc đợt 1 (Giai đoạn 0–8) · ✅ Hoàn tất (`post-standardization`) |
| **002** | 2026-11-29 | [plan-002_2026-11-29_full-convergence-v2-phases-a-to-f.md](./plans/plan-002_2026-11-29_full-convergence-v2-phases-a-to-f.md) | [rev-002_2026-11-29_for-plan-002_structure-comparison-final-v100.md](./reviews/rev-002_2026-11-29_for-plan-002_structure-comparison-final-v100.md) | Hội tụ cấu trúc 100% — 5 tệp gốc + 15 thư mục (Giai đoạn A–F) · ✅ Hoàn tất (`v100-converged`) |
| **003** | 2026-11-29 | [plan-003_2026-11-29_file-naming-convergence-phases-n1-to-n5.md](./plans/plan-003_2026-11-29_file-naming-convergence-phases-n1-to-n5.md) | [rev-003_2026-11-29_for-plan-003_file-naming-audit.md](./reviews/rev-003_2026-11-29_for-plan-003_file-naming-audit.md) *(trước)*<br>[rev-004_2026-11-29_for-plan-003_file-naming-final-comparison.md](./reviews/rev-004_2026-11-29_for-plan-003_file-naming-final-comparison.md) *(sau)* | Chuẩn hóa tên gọi tệp toàn diện (Giai đoạn N1–N5) · ✅ Hoàn tất (`v100-naming-converged`) |

## 3. Đánh giá Kiến trúc & API theo Gói (`docs/reviews/`)

| STT | Ngày | Gói | Báo cáo (`docs/reviews/`) | Nội dung |
|---:|---|---|---|---|
| **005** | 2026-11-19 | `fastLinAlg` | [rev-005_2026-11-19_fastlinalg-danh-gia-kien-truc-api-he-bpt-ham-muc-tieu-va-ma-tran.md](./reviews/rev-005_2026-11-19_fastlinalg-danh-gia-kien-truc-api-he-bpt-ham-muc-tieu-va-ma-tran.md) | Đánh giá kiến trúc API hệ BPT, hàm mục tiêu & ma trận |
| **006** | 2026-11-19 | `fastLinAlg` | [rev-006_2026-11-19_fastlinalg-giai-thich-solvers-bien-luan-m-giai-bpt-va-mo-rong-ma-tran.md](./reviews/rev-006_2026-11-19_fastlinalg-giai-thich-solvers-bien-luan-m-giai-bpt-va-mo-rong-ma-tran.md) | Giải thích solvers biện luận `m`, giải BPT & mở rộng ma trận |
| **007** | 2026-11-19 | `fastLinAlg` | [rev-007_2026-11-19_fastlinalg-he-thong-hoa-toan-dien-getters-theo-doi-tuong.md](./reviews/rev-007_2026-11-19_fastlinalg-he-thong-hoa-toan-dien-getters-theo-doi-tuong.md) | Hệ thống hóa toàn diện getters theo đối tượng |
| **008** | 2026-11-19 | `fastLinAlg` | [rev-008_2026-11-19_fastlinalg-danh-gia-cau-truc-lenh-key-value-va-de-xuat-dang-cap.md](./reviews/rev-008_2026-11-19_fastlinalg-danh-gia-cau-truc-lenh-key-value-va-de-xuat-dang-cap.md) | Đánh giá cấu trúc lệnh key-value & đề xuất nâng cấp |
| **009** | 2026-11-19 | `fastLinAlg` | [rev-009_2026-11-19_fastlinalg-danh-gia-chuyen-doi-toan-dien-cac-lenh-sang-key-value.md](./reviews/rev-009_2026-11-19_fastlinalg-danh-gia-chuyen-doi-toan-dien-cac-lenh-sang-key-value.md) | Đánh giá chuyển đổi toàn diện các lệnh sang key-value |
| **010** | 2026-11-19 | `fastLinAlg` | [rev-010_2026-11-19_fastlinalg-danh-gia-toan-dien-va-mo-rong-driver-do-hoa-tikz.md](./reviews/rev-010_2026-11-19_fastlinalg-danh-gia-toan-dien-va-mo-rong-driver-do-hoa-tikz.md) | Đánh giá toàn diện & mở rộng driver đồ họa TikZ |
| **011** | 2026-11-20 | `fastGraph` | [rev-011_2026-11-20_fastgraph-dac-ta-kien-truc-va-api-fastgraph-v2.md](./reviews/rev-011_2026-11-20_fastgraph-dac-ta-kien-truc-va-api-fastgraph-v2.md) | Đặc tả kiến trúc & API `fastGraph` v2.0 |
| **012** | 2026-12-02 | Toàn bộ 9 gói | [rev-012_2026-12-02_ra-soat-toan-dien-thu-muc-api-cac-du-an-con.md](./reviews/rev-012_2026-12-02_ra-soat-toan-dien-thu-muc-api-cac-du-an-con.md) | Rà soát toàn diện thư mục `api/` & lộ trình thống nhất hệ thống API 9 dự án con |
| **013** | 2026-12-02 | Toàn bộ 9 gói | [rev-013_2026-12-02_danh-gia-cau-truc-noi-dung-cac-file-api.md](./reviews/rev-013_2026-12-02_danh-gia-cau-truc-noi-dung-cac-file-api.md) | Đánh giá toàn diện cấu trúc nội dung 18 tệp `*-user-api.md` & `*-developer-api.md` và khuôn mẫu thống nhất |
| **014** | 2026-12-02 | Toàn bộ 9 gói | [rev-014_2026-12-02_danh-gia-cach-dat-ten-lenh-9-du-an-con.md](./reviews/rev-014_2026-12-02_danh-gia-cach-dat-ten-lenh-9-du-an-con.md) | Đánh giá toàn diện cách đặt tên lệnh của 9 dự án con `*Compute` |
| **015** | 2026-12-02 | Toàn bộ 9 gói | [rev-015_2026-12-02_danh-gia-driver-ve-va-co-che-theme.md](./reviews/rev-015_2026-12-02_danh-gia-driver-ve-va-co-che-theme.md) | Đánh giá toàn diện driver vẽ hình, cơ chế theme & tổng hợp toàn bộ theme hiện có |
| **016** | 2026-12-02 | Toàn bộ 9 gói | [rev-016_2026-12-02_danh-gia-cau-truc-cu-phap-lenh-9-goi.md](./reviews/rev-016_2026-12-02_danh-gia-cau-truc-cu-phap-lenh-9-goi.md) | Đánh giá toàn diện cấu trúc cú pháp lệnh (`argspec`, `[opt]`, `into`, `kebab-case`) trên 9 gói |
| **017** | 2026-12-02 | Toàn bộ 9 gói | [rev-017_2026-12-02_danh-gia-do-phu-kiem-thu-hoi-quy-l3build-9-goi.md](./reviews/rev-017_2026-12-02_danh-gia-do-phu-kiem-thu-hoi-quy-l3build-9-goi.md) | Đánh giá toàn diện độ phủ kiểm thử hồi quy `l3build` (`testfiles/`) & điểm mù `design-015`/`016` |
