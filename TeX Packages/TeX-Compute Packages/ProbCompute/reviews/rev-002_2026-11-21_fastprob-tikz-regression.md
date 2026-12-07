# Biên bản nghiệm thu hồi quy TikZ FastProb

**2026-11-21 · ProbCompute · plan-002, Phase 4**

## Đường chuẩn và môi trường

Báo cáo kiểm toán [rev-001](rev-001_2026-11-20_fastprob-tikz-visual-audit.md) giữ số đo trước cải tổ. Cây ba tầng bất đối xứng trước đó rộng 419,89 pt. PMF 16 cột với trục 55 mm rộng 199,33 pt khi tính cả nhãn. Bộ ảnh chuẩn hiện tại lấy từ trạng thái sau Phase 3 và các fixture nghiệm thu được ghi trong `tests/`. Các ví dụ 001–007 tiếp tục tham gia hồi quy.

Mỗi engine có ảnh cắt theo biên nội dung ở 150 và 300 dpi, gồm ảnh xám từ fixture màu. `environment.json` ghi phiên bản engine TeX Live, Poppler, Pillow và tên font trong từng PDF. `geometry.json` giữ các điểm, hộp, tuyến và giá trị đã đo. So sánh từng ảnh theo chênh tối đa trên ba kênh màu. Khi hơn 0,5% pixel lệch quá 24/255, runner báo cần duyệt và lưu ảnh chênh. Phép kiểm cấu trúc và giá trị chạy riêng, ngay cả khi ảnh trông tương tự.

## Số đo và kiểm chéo

Lượt biên dịch độc lập dùng TeX Live 2025, Poppler 26.07.0 và Pillow 10.4.0. Mỗi engine chạy 9 fixture, 8 ví dụ và 1 ca Cornellnote thật. Không có cảnh báo `Overfull` hay `Missing character`. Cả ba bản Cornell xuất raster không báo lỗi tham chiếu PDF.

| Engine | Biên dịch | Hình học | Ảnh khớp baseline ở 150/300 dpi | Tỷ lệ pixel lệch quá ngưỡng lớn nhất |
| --- | ---: | --- | ---: | ---: |
| pdfLaTeX | 18/18 | Đạt | 20/20 | 0,00% |
| XeLaTeX | 18/18 | Đạt | 20/20 | 0,00% |
| LuaLaTeX | 18/18 | Đạt | 20/20 | 0,00% |

- Trong lượt XeLaTeX, khung cây 7 lá rộng 155,39 pt và khung PMF 16 cột rộng 153,98 pt, cùng dưới giới hạn 55 mm (156,49 pt). Bốn biên của hai overlay Beamer trùng nhau đến độ chính xác TeX đã ghi trong manifest.
- Khi bỏ một cột PMF khỏi bản sao manifest, bộ kiểm hình học báo thiếu phần tử support. Khi thay một raster trắng bằng raster đen cùng kích thước, phép đối chiếu báo lệch 100% và tạo ảnh chênh. Hai phép thử dùng dữ liệu tạm.
- PDF ví dụ 008 có một trang A4. Vạch 50 mm chiếm 590 pixel đậm ở 300 dpi trong raster XeLaTeX, tương ứng 49,95 mm theo ngưỡng đo ảnh. Đã rà bản số trên các trang fixture và ca Cornell XeLaTeX.

## Liên kết phát hiện kiểm toán

| ID | Fixture hoặc bằng chứng | Phạm vi và giới hạn |
| --- | --- | --- |
| T01, T02 | `phase5-tree-layout` | Cây 7 lá tiếng Việt, thứ tự DFS và lá nông đúng tầng. Hộp node đo được không chồng trong fixture, khổ 55 mm có assert trong TeX. |
| T03 | `phase5-tree-layout` và PDF 001 | Ghi tuyến cạnh và đo hộp node. Chưa bảo đảm tránh va chạm cho mọi pill hoặc style tùy biến. |
| T04 | `phase5-tree-layout`, `phase5-theme` | Nhánh tử số và nhánh bằng chứng đúng vai trò cho ca giả thuyết nội tầng. Bốn tích của cây hai tầng được so chính xác. |
| T05 | `phase5-beamer`, `phase5-theme` | Khung hai overlay sai khác không quá 0,2 pt. Hai cây trong cùng picture giữ tên neo riêng. |
| D01 | `phase5-plot-layout` | Kiểm đủ 13/16 cột, khoảng hộp tick và cột, và giới hạn toàn hình PMF ở 55 mm. |
| D02 | `phase5-plot-layout` | Mean bằng 21/5 và đúng vị trí tương đối giữa cột 4 và 5. Kiểm mode hòa và mean ngoài viewport. |
| D03, D04 | `phase5-plot-layout`, PDF 002 | Ghi phần đuôi Poisson và các neo CDF mở/đóng. Cấu hình trục và nhãn tiếp tục đối chiếu bằng raster. |
| V01, V02 | `phase5-plot-layout`, PDF 005, bản in 008 | Bao phủ 4/8 miền, khối lượng bằng 1 và bitmask tô đúng. Điểm đầu leader thuộc miền cần gọi tên. Leader vẫn có thể giao nhau với nhãn dài tùy biến. |
| G01, G02 | `phase5-plot-layout`, PDF 004 | Vẫn đếm 10/36 và 2/4 ở hai ca. Bộ kiểm tra dùng cả lưới không nội dung và cặp số dài. Ca tải cực đại 10.000 ô chưa benchmark. |
| P01 | `phase5-plot-layout`, PDF 005 và 008 | Kiểm riêng vai trò hàng và gậy, gồm ô có cả hai vai trò và ô đích. |
| S01, S02 | `phase5-theme`, PDF 007 và 008 | Đối chiếu chữ, marker, nét đứt/đôi và hatch. Bản 008 kiểm được pixel trung tính bằng raster. Kiểm giấy ở 100% còn mở. |
| S03 | `phase5-theme`, PDF 007 | Hai nền local sáng và tối trong cùng picture, có neo xuất đi kèm. |
| A01 | `phase5-theme` | Khóa sai bị từ chối và chủ đề trong nhóm không lọt ra ngoài. |
| A02 | `phase5-tree-layout`, `phase5-plot-layout`, PDF 006 | So tọa độ draw/export cho cây và 8 điểm CDF. Ca nhiều instance dùng prefix khác nhau. Đụng prefix người dùng tái sử dụng trong chart/Ven vẫn là rủi ro chưa đóng. |
| A03, A04 | `qa/lint_dag.py`, `qa/qa.py`, baseline theo engine, `cornell-theme.tex` | Linter đối chiếu danh mục module ở loader, chặn cạnh từ core sang lớp TikZ và liệt kê các phụ thuộc core mà lớp TikZ được phép dùng. Sáu tệp TikZ hợp thành một lớp trình bày và dùng chung hợp đồng nội bộ. |

## Phân biệt nghiệm thu số và nghiệm thu vật lý

Dùng [bản kiểm chứng in A4](../examples/example-008_2026-11-21_tikz-print-proof/example-008_2026-11-21_tikz-print-proof.pdf) ở tỷ lệ **Actual size / 100%**. Vạch 50 mm có sẵn để xác nhận tỷ lệ của bản in. Cần đánh giá trên bản giấy và bản photocopy xem còn phân biệt được các nét cây, marker, trạng thái Pascal và ranh giới hatch hay không, rồi ghi máy in, máy photocopy và tỷ lệ đo.

Không xác nhận được máy in giấy truy cập được trong môi trường hiện tại. Windows liệt kê các cổng PDF, driver quản lý và cổng chuyển tiếp RustDesk. Ca Cornell dùng Cornellnote 3.0 bản 2026-11-17 và `grid=none` ở cả cấp trang lẫn GeoPad/GeoSplit do vấn đề XObject của lưới chấm trên XeLaTeX. Nghiệm thu vật lý và rủi ro trùng tên neo A02 tiếp tục là điều kiện chốt mặc định phát hành.
