# Báo Cáo Pha 7 (kế hoạch `FIX-EVAL-EXAMPLE-03`): Tài Liệu Và Phát Hành 2.3.0

## 1. Đã làm

| Bước | Kết quả |
|---|---|
| Phiên bản | `src/VERSION` = `2.3.0 2026/11/11`; `fastgeo.sty` ráp lại; giá trị mong đợi của mini 01 (`version`, `date`) do `qa/mini_oracle.py` đọc từ `src/VERSION` nên tự cập nhật; sổ tay in "Version 2.3.0" |
| 7.1 tài liệu | `reference-commands.tex` sinh lại; `COMMANDS.md`: tiêu đề sửa từ "Phiên Bản 2.1" thành 2.3, nêu 120 lệnh (đếm bằng `tools/coverage.py`), thêm mục 13 liệt kê phần thêm của 2.3; `docs/fastgeo-api-reference.md`: đầu trang 2.3.0 và mục "Bổ sung bản 2.3" ở cuối; `docs/STYLE.md`, `docs/compatibility.md` (ghi rõ chỉ đo trên TeX Live 2025) |
| 7.2 | `CHANGELOG.md` mục "2.3.0 (2026-11-11)"; `UPGRADING.md` đề "Upgrading to fastgeo 2.3.0" (các thay đổi hành vi đã ghi từ Pha 1, 3, 4) |
| 7.3 vệ sinh (N9) | 24 tệp tạm ở thư mục gốc (`fastgeo.sty.bak*`, `debug_cyclo.*`, `test_step_*`, hai bản sao lưu sổ tay) chuyển bằng `git mv` vào `attic/` (kèm `README.md`); **không xóa tệp nào**. Các `test_*.tex` ở gốc được giữ vì thuộc golden |
| 7.4 | Golden ghi lại một lần có chủ đích: chỉ thay đổi là chuỗi phiên bản ở mini 01 và dòng "đo trên FastGeo 2.3.0" của 18 ví dụ IMO; `check` cho IDENTICAL |

## 2. Cổng (2.3.0)

| Cổng | Kết quả |
|---|---|
| `qa/qa.py run` pdflatex / xelatex / lualatex | **2437 PASS**, 0 FAIL |
| golden 94 tài liệu | IDENTICAL (sau ghi lại) |
| l3build check, matrix 51/51, acceptance 0 FAIL, release_diff 52/55, 3 lint, coverage, make_reference/mini_oracle/assemble `--check` | đạt |
| `l3build ctan` | xây được `build/distrib/ctan/fastgeo-ctan.zip` (1,1 MB; sổ tay 131 trang, 0 lỗi) |

## 3. Chưa làm (cần quyết định của chủ sở hữu hoặc ngoài khả năng thử ở đây)

- **Giấy phép**: chưa chọn; tệp không có LICENSE phù hợp CTAN.
- **Tag `v2.3.0`**: chưa tạo (chưa được yêu cầu); không push.
- **TeX Live cũ, Linux, macOS**: chưa thử; chỉ TeX Live 2025 trên Windows.
- `fastgeo-ctan.zip` ở thư mục gốc (tệp đã theo dõi) **chưa** thay bằng bản vừa xây trong `build/`.
- `COMMANDS.md` mục 1-12 và `docs/fastgeo-api-reference.md` phần chính vẫn là bản viết cho 2.1/2.2; chỉ phần thêm của 2.3 được viết mới (viết tay, đối chiếu với `reference-commands.tex`). Không có công cụ sinh hai tệp này.
- Còn tồn đọng từ các pha: B10 (chu vi), N11 (`\GeoIf...` bỏ qua đối tượng thừa), E1 (hệ góc phi tuyến, ngoài phạm vi), hằng 1e-12/1e-13 mới trong vài hàm, 62 ngưỡng tuyệt đối cũ.
