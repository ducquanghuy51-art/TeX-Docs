# Báo Cáo Pha 5 (kế hoạch `FIX-EVAL-EXAMPLE-03`): Bố Cục Đồ Họa (D3, D4)

Kế hoạch: `fix_example_evaluation_03.md`, mục 8 (Pha 5). Mã: `src/fastgeo-draw.code.tex` (`\GeoAutoClip`).

## 1. D4 — tự co giãn và điểm xa

Khóa mới của `\GeoAutoClip` (không có khóa nào thì hành vi cũ giữ nguyên, ca `d35` vẫn xanh):

| Khóa | Tác dụng |
|---|---|
| `fit-width=<dim>`, `fit-height=<dim>` | đặt đơn vị `x`, `y` (bằng nhau) của hình sao cho hộp cắt, kể cả đệm, rộng/cao đúng bấy nhiêu; có cả hai thì lấy đơn vị nhỏ hơn. Nhận biểu thức kích thước như `0.5\linewidth` |
| `outlier-factor=<f>` | các **điểm** trong danh sách xa hơn `f` lần khoảng cách trung vị tới điểm trung vị bị loại khỏi hộp (hình tròn, tam giác luôn tính). Cần ≥ 3 điểm; nếu khoảng cách trung vị bằng 0 thì không loại |
| `outlier-arrows=true`, `outlier-style=` | vẽ mũi tên ở biên hộp chỉ về phía mỗi điểm bị loại (mặc định `->, thick`) |

Quyết định thiết kế (cần biết): `fit-*` đặt `x=`/`y=` của TikZ **từ lúc gọi**, nên phải gọi trước khi vẽ gì; ghi trong sổ tay. Nó ghi đè `scale=`, `x=`, `y=` đã đặt trước đó. Tiêu chí "ngoại lai" là trung vị chứ không phải trung bình, để một điểm xa không kéo lệch chính ngưỡng của nó.

Kiểm thử `tests/degenerate/d48_autoclip_fit.tex` (22 kiểm tra): đơn vị đọc lại bằng `\pgfpointxy` so với tính tay (12 cm/6 = 2 cm; 3 cm/4; nhỏ hơn của hai; không khóa thì 1 cm; `0.5\linewidth` = 28,75 pt); hộp cắt với/không outlier, với hai điểm, với khoảng cách trung vị 0; không lỗi, không cảnh báo. Với `fastgeo.sty` cũ (HEAD) 10 trong 22 kiểm tra không đạt, nên ca không vô nghĩa. **Tôi viết mã trước rồi mới viết ca kiểm thử** lần này (khác thông lệ red-first của các pha trước); tính vô nghĩa được kiểm sau bằng bản cũ.

Hình thật: đã dựng `examples/mini/16-figure-layout.tex`, biên dịch và xem trang PDF: ba đường tròn và tam giác vừa khoảng 10 cm, điểm xa F=(60,40) bị loại và có mũi tên hướng về phía đó.

## 2. D3 — hướng dẫn kiểu nét và lớp

Chỉ là **tài liệu** (không đổi mã): nhóm "Figure layout" trong Phần IV của sổ tay (sinh từ `tools/reference_data.py`), nêu: bốn họ nét (`geo primary` 1,0 pt liền; `geo secondary` 0,7 pt nét đứt; `geo auxiliary` 0,5 pt chấm; `geo locus` 0,9 pt chấm gạch), ba kiểu điểm, thứ tự lớp từ sau ra trước (`geo-fill`, `geo-grid`, `main`, `geo-main`, `geo-nodes`), lời khuyên gán nét theo *vai trò* của đối tượng. Các thông số lấy trực tiếp từ định nghĩa trong `\GeoActivatePrintStyles`. Ví dụ chạy được là mini 16; đã xem trang sổ tay (trang 128).

**Đã nói rõ trong sổ tay**: văn bản chỉ mô tả các kiểu có sẵn, không khẳng định một hình cụ thể in rõ hay không.

## 3. Cổng

| Cổng | Kết quả |
|---|---|
| `qa/qa.py run` pdflatex / xelatex / lualatex | **1660 PASS**, 0 FAIL/XFAIL/XPASS (1635 + 22 d48 + 3 mini 16) |
| golden (74 tài liệu cũ), release_diff (52/55), l3build, matrix 51/51, acceptance, 3 lint, coverage | không đổi / đạt |
| Sổ tay xelatex | 0 lỗi; 27 Overfull (như sau Pha 3) |

## 4. Chưa làm / chưa kiểm chứng

- Không đo độ rõ khi in đen trắng thật (cần in hoặc thử với người đọc); mục "bố cục khi hình rất dày" của EVAL (D1, nhãn chồng) không thuộc pha này.
- `outlier-factor` chỉ xét điểm; một hình tròn hay tam giác ở rất xa vẫn kéo hộp ra. Đây là lựa chọn, ghi trong sổ tay.
- `fit-*` chỉ đúng khi `x`, `y` của hình chưa bị xoay hoặc cắt xén bởi `x={(...)}`; chưa thử với trục nghiêng.
- Chỉ thử bằng `tikz` thuần (không `tkz-euclide`, `pgfplots`).
- `docs/fastgeo-api-reference.md` và `COMMANDS.md` vẫn chưa cập nhật. N11 (`\GeoIf...`) vẫn chưa sửa.
