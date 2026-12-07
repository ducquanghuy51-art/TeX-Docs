# Báo cáo thực hiện Pha 6: Kiến trúc và bảo trì (10/11/2026)

Kế hoạch: mục "Pha 6" của [`fix_evaluation_03_backend_strengths_weaknesses.md`](fix_evaluation_03_backend_strengths_weaknesses.md).
Số liệu do tôi chạy lại ở cuối pha; chưa commit. Pha này **không đổi hành vi** (một ngoại lệ nhỏ: khai báo 19 biến, xem 3).

## 1. Kết quả tóm tắt

| Chỉ số | Trước Pha 6 (commit `a1b10a3`) | Sau Pha 6 |
|---|---|---|
| Kiểm tra số học (3 engine) | 975 PASS, 7 XFAIL | **975 PASS, 7 XFAIL, 0 FAIL**, giống hệt trên pdflatex, xelatex, lualatex |
| Golden (60 tài liệu) | giống hệt | **giống hệt** |
| `l3build check` | 9 kiểm thử | 9 kiểm thử xanh |
| Tệp nguồn | 1 tệp 19.762 dòng | 16 tệp trong `src/` (`src/PARTS`); `fastgeo.sty` sinh ra (20.604 dòng), vẫn một tệp phát hành |
| Số định nghĩa hàm | 383 | 573 (188 hàm mới do cắt) |
| Hàm > 150 dòng / > 300 dòng | 16 / 8 (dài nhất 1.292) | **5 / 1** (dài nhất 360) |
| Hiệu năng (A/B xen kẽ so với Pha 5) | | tải gói 0,97; B4 0,975; B1 N010 0,987; Feuerbach 1,007: không đổi. Pool khi tải +6.407 ký tự (tên hàm mới) |
| Phiên bản | 1.0.0 trong `.sty` và sổ tay, "2.0/2.1" ở tên ví dụ | **2.2.0**, một nguồn `src/VERSION` |

## 2. Từng tác vụ

| Tác vụ | Trạng thái | Ghi chú |
|---|---|---|
| **6.1** Tách tệp | **Xong, khác thiết kế gốc** | Thay vì `\input` nhiều tệp con (phải phân phối cùng nhau và sửa mọi công cụ), tôi viết theo mô-đun và **ráp thành một tệp**: `texlua tools/assemble.lua` (thay cho `docstrip`, như kế hoạch cho phép). `qa.py run` thất bại nếu `fastgeo.sty` không khớp `src/`. Phép tách là **di chuyển thuần túy được kiểm chứng**: ghép các phần phải bằng đúng từng byte `fastgeo.sty` cũ (đã kiểm, trước khi thêm ghi chú và dòng phiên bản). 16 phần theo tiêu đề mô-đun (`docs/STYLE.md`). Tên tệp khác bảng kế hoạch (vd. `solve-main` chứa cả bộ giải biến hình lẫn lệnh `\GeoSolve`). Tiêu chí "không biến `\l__fastgeo_*` khai báo ở hai tệp" được kiểm bằng `qa/lint_variables.py` |
| **6.2** Bản sao lưu | **Chỉ làm phần an toàn** | Thêm `.gitignore` (aux, log, out, toc, bak...). **Không xóa/bỏ theo dõi** tệp nào, đúng cảnh báo của kế hoạch. `docs/cleanup-candidates.md` liệt kê: 8 tệp `.bak` (2,7 MB; là các bản cũ của gói, có trong commit `84a7c78`), 54 `.aux`, 54 `.log`, 58 `.pdf` (14,3 MB), kèm lệnh. Sửa nhận định của kế hoạch: `tests/fastgeo.sty` **không phải bản sao**, chỉ là shim 1 dòng `\input{../fastgeo.sty}` |
| **6.3** Phiên bản | **Xong** | `src/VERSION` = `2.2.0 2026/11/10`; ráp vào `\ProvidesExplPackage`; lệnh mới `\GeoVersion`, `\GeoVersionDate`; sổ tay in `\GeoVersion` (biên dịch thử: "Version 2.2.0"). CHANGELOG có từ Pha 1. Chọn 2.2.0 theo gợi ý của kế hoạch vì các pha 2–5 đổi mặc định; đây là **quyết định của tôi**, người phát hành có thể đổi trong một dòng |
| **6.4** Quy ước và công cụ | **Xong** | `docs/STYLE.md`. Công cụ mới `qa/lint_variables.py` (biến khai báo đúng một lần và không dùng khi chưa khai báo; hàm không định nghĩa hai lần hoặc gọi mà chưa định nghĩa), cùng `lint_messages.py`, `lint_conditionals.py` (Pha 4), kiểm tra ráp: tất cả chạy trong `qa.py run`. Không dùng `expltools` (không có sẵn); các linter là của dự án và là heuristic |
| **6.5** Cắt hàm lớn | **Phần lớn** | `tools/split_functions.py`: cắt (a) khối mã của nhánh điều kiện/mục `\str_case` thành hàm riêng, (b) dãy câu lệnh thành hàm `..._part_x`, chỉ cho hàm bảo vệ và chỉ mã thực thi. 188 hàm mới (147 khối, 41 dãy). **Còn 5 hàm > 150 dòng**: `build_hypersphere:nn` 360, `\GeoExportTikZ` 253, `tri_level_of:n` 201 (bảng dữ liệu), `\GeoOptimize` 171, một hàm sinh ra 151. Chúng dùng tham số của chính hàm (#1, #2) khắp nơi; chuyển mã ra ngoài cần truyền đối số |

## 3. Cách kiểm chứng phép cắt (quan trọng)

- `tools/split_functions.py verify <bản chụp trước khi cắt>` **ráp ngược** mọi hàm sinh ra vào chỗ gọi và so sánh với bản chụp: kết quả giống hệt từng ký tự cho 15 phần (phần `core` khác đúng ở các khai báo biến thêm sau, 3.). Đây là kiểm chứng "di chuyển thuần túy", độc lập với `split`.
- Một sai lầm của tôi, đã phát hiện và sửa trong lúc làm: tôi từng giả định phải giảm một nửa số `#` khi chuyển mã sang hàm không tham số. Sai: trong thân **mọi** định nghĩa, ký tự `#` của hàm nội tuyến luôn viết `##`; nên **không đổi** gì. Lỗi hiện ra ngay ở 80 lỗi TeX, nhờ bộ kiểm thử. Một sai lầm thứ hai: tên hàm chứa chữ số (`_2_built`) bị TeX cắt ở chữ số; tên nay chỉ gồm chữ cái (`_two_built`).
- Ngoài kiểm chứng văn bản, kiểm thử hành vi: 975 kiểm tra, golden 60/60, `l3build` 9 kiểm thử.
- **Giới hạn của kiểm chứng**: `verify` chứng minh phép di chuyển; còn việc mã được di chuyển vẫn chạy đúng chỉ được kiểm bằng các bộ kiểm thử, nên nhánh nào không có ca kiểm thử (vd. một số chế độ của `\GeoLine`) chỉ được bảo đảm ở mức "văn bản giống hệt".

## 4. Sửa chữa nhỏ (ngoài di chuyển)

`lint_variables.py` tìm ra **19 biến dùng mà chưa khai báo** (`\l__fastgeo_math_d_fp`, `_tri_wax_fp`... `_tmpa_bool`, `_pt_pos_clist`...). Chúng chạy được vì phép gán tạo biến, nhưng đọc trước phép gán đầu tiên sẽ lỗi "Undefined control sequence". Đã khai báo trong `fastgeo-core`.

## 5. Những điều chưa làm hoặc chưa chắc (trung thực)

1. 6.2 chưa thực hiện việc xóa (chờ chủ dự án); mỗi lần `git add` vẫn in cảnh báo LF/CRLF (không có `.gitattributes`; không thêm vì sẽ ghi lại mọi tệp).
2. Năm hàm vẫn dài hơn 150 dòng (3.5).
3. Trong kế hoạch, một commit mỗi tệp tách; tôi làm tất cả trong một lần và kiểm chứng bằng công cụ, nên lịch sử Git sẽ có một commit cho cả phép tách.
4. `lint_variables.py` hiểu khai báo trực tiếp, khai báo hàng loạt (`\clist_map_inline:nn ... \tl_new:c`) và khai báo ngầm qua `.tl_set:N`; một dạng khai báo khác sẽ bị báo nhầm. Biến tạo bằng tên động (`g_fastgeo_obj_<id>_<attr>_fp`) không được kiểm.
5. `tools/split_functions.py` là công cụ dùng một lần để tái cấu trúc; giữ lại để có thể kiểm chứng và để cắt tiếp, nhưng nó không nằm trong quy trình hằng ngày.
6. Vẫn thiếu: tách mã nguồn hàng chục hàm lớn bằng truyền đối số (xem 2, 6.5), `docstrip`/`fastgeo.dtx`, và một README cho người dùng cuối.
