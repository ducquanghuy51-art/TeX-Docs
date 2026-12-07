# Thư mục `plans/`

Kế hoạch và báo cáo thực hiện, đặt tên theo quy tắc:

```
plan-<STT>_<yyyy-mm-dd>_<nội-dung>.md
```

- **Tiền tố**: `plan-`.
- **STT**: ba chữ số (`001`, `002`, ...), tăng dần cho **mọi** tệp trong thư mục (kế hoạch lẫn báo cáo), cấp khi tạo tệp, không đánh số lại.
- **Ngày**: lúc tạo tệp, dạng `2026-11-12`.
- **Nội dung**: chữ thường, không dấu, nối bằng dấu gạch ngang.

Khi sửa một kế hoạch đã có, giữ nguyên tên tệp và ghi thay đổi vào mục "Nhật ký thực hiện" của chính tệp đó; chỉ tạo tệp mới (STT mới) cho một kế hoạch hoặc báo cáo mới.

| STT | Tệp | Nội dung | Trạng thái |
|---|---|---|---|
| 001 | `plan-001_2026-11-12_ke-hoach-frontend-styles.md` | `fastgeo` là backend, các gói sách/đề thi là giao diện với nhiều kiểu vẽ TikZ | Pha 0–6 xong (kế hoạch hoàn tất; phát hành 2.4.0; Q1–Q4 đã chốt) |
| 002 | `plan-002_2026-11-12_bao-cao-pha-00.md` | báo cáo Pha 0: mốc đo, mũi khoan hai theme, 3 phát hiện mới | xong |
| 003 | `plan-003_2026-11-12_bao-cao-pha-01.md` | báo cáo Pha 1: hợp đồng backend, `\GeoIfDefined`, `\GeoRequireVersion`, lint ranh giới | xong |
| 004 | `plan-004_2026-11-12_bao-cao-pha-02.md` | báo cáo Pha 2: `fastgeo-draw.sty` (geofigure, 7 lệnh vẽ), `\GeoSetupPush/Pop` | xong (trừ chương sổ tay) |
| 005 | `plan-005_2026-11-12_bao-cao-pha-03.md` | báo cáo Pha 3: theme (`\GeoDefineTheme`, `\GeoTheme`, ba tầng), `qa/test_theme.py`, `qa/lint_styles.py` | xong (trừ 3.4 hai gói, chương sổ tay) |
| 006 | `plan-006_2026-11-12_bao-cao-pha-04.md` | báo cáo Pha 4: lệnh vẽ của `fastgeo.sty` đọc theme, khóa `themes`, `qa/test_legacy_defaults.py` | xong |
| 007 | `plan-007_2026-11-12_bao-cao-pha-05.md` | báo cáo Pha 5: hai gói giao diện mẫu, khuôn mẫu, `demo_two_styles`, `qa/test_theme_packages.py` | xong |
| 008 | `plan-008_2026-11-12_bao-cao-cuoi.md` | báo cáo cuối: Pha 6, chi phí 100 hình, tổng kết các pha, những gì chưa đo | xong |
| 009 | `plan-009_2026-11-19_ra-soat-api-dung-hinh-va-bien-hinh.md` | báo cáo rà soát kỹ thuật API dựng hình cơ bản & hệ thống phép biến hình (`fastgeo` v2.4.0) | xong |
| 010 | `plan-010_2026-11-19_ke-hoach-xu-ly-toan-dien-api-he-thong-phep-bien-hinh-fastgeo.md` | kế hoạch thực thi xử lý lỗi hệ thống phép biến hình, chuẩn hóa kiến trúc `expl3` & đồng bộ tài liệu API | hoàn tất |
| 011 | `plan-011_2026-11-19_ke-hoach-tai-cau-truc-ve-hinh-va-theme-fastgeo.md` | kế hoạch tái cấu trúc toàn diện lớp vẽ (`fastgeo-draw` + 9.1) & Theme Engine 3 tầng (4 preset) | hoàn tất |
| 012 | `plan-012_2026-11-19_ke-hoach-cai-thien-ux-layer-printstyles-autoclip-autolabel.md` | kế hoạch cải thiện UX cho `\GeoActivateLayers`, `\GeoActivatePrintStyles`, `\GeoAutoClip`, `\GeoAutoLabel` | hoàn tất |

Thư mục `spike/` chứa mã thử của Pha 0 (hai theme nháp và tám tài liệu thử); không phải mã của gói.
