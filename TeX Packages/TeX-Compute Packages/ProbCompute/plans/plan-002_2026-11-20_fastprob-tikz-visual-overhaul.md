# Lộ trình cải tổ đồ họa TikZ FastProb

**2026-11-20 · ProbCompute**

Căn cứ [kiểm toán trực quan và kỹ thuật](../reviews/rev-001_2026-11-20_fastprob-tikz-visual-audit.md). Mục tiêu là chất lượng sách giáo khoa theo bố cục Swiss tối giản, căn lề nhất quán, chữ toán nằm ngang, dữ liệu có trọng lượng thị giác cao hơn lưới và vẫn phân biệt được khi bỏ màu. Thu thập baseline Phase 4 trước thay đổi mã đầu tiên; khóa chuẩn hồi quy sau Phase 1–3. Các mục dưới đây là công việc dự kiến.

| Giai đoạn | Đầu ra | Điều kiện chuyển tiếp |
| --- | --- | --- |
| 1 | Layout cây theo kích thước chữ, pills, export chung | Cây vừa A4 và cột hẹp mà vẫn đọc được |
| 2 | PMF/CDF, Ven, lưới và Pascal thích ứng | Đồ thị dày và miền hẹp còn rõ nghĩa |
| 3 | Theme và adapter Cornell | Vai trò đọc được trên nền tối và bản in |
| 4 | Fixture, kiểm hình học, ảnh chuẩn và in thật | Đóng lỗi P0 và duyệt kết quả trên ba engine |

## Phase 1 — Cây tidy bottom-up

Nguồn triển khai `src/fastprob-tree.code.tex:92–129` và `src/fastprob-tikz-driver.code.tex:201–333,856–892`. Khép T01–T05, A02 và phần cây của A03.

- [ ] **1.1 Tách dữ liệu và layout.** Tạo view model chỉ đọc có path, thứ tự con, độ sâu, nhãn, xác suất cạnh/tích và trạng thái Bayes. Giữ `x.*`, `y.*` trong contract để caller cũ dùng; renderer mới chỉ dùng trực tiếp chúng trong `layout=legacy`. Mô hình layout lưu hộp theo sp, tuyến cạnh, anchor và lớp. Cache theo lượt vẽ; nếu dùng lại qua lượt vẽ, khóa theo dữ liệu, font, cỡ, format, orientation, theme và khổ. Kiểm giá trị xác suất trước/sau giống nhau.
- [ ] **1.2 Đo và phân chỗ từ lá lên.** Dùng hộp TeX đo width, height và depth của chữ sau resolve style, gồm nhãn nút, lá, pills, tiêu đề và số ở cột tích. Dãy lá đi theo DFS, hai lá kề cách ít nhất nửa tổng độ cao hộp cộng khe. Duyệt hậu tự như Reingold–Tilford với contour theo tầng và bề cao thay đổi; ghép hai contour giữ khe tối thiểu, phân phối phần dịch cho cây con và lấy tâm cha từ mép ngoài hai cây con ngoài cùng. `down` dùng bề rộng hộp để phân bố ngang, dùng chiều cao hộp để tính khoảng theo tầng; giữ chữ ngang. Lá kết thúc đúng tầng, với khe hộp không liên quan ≥1 mm ở cả cây lệch tầng.
- [ ] **1.3 Bảo đảm khổ.** `max-width` mặc định lấy `\linewidth` tại lời gọi standalone; embedded nhận khổ host. Đo toàn hình gồm nhãn nhô, cột tích, nét, marker và nền. `level-sep` là khoảng mong muốn; tính riêng ngưỡng theo độ rộng nhãn và pill cho từng tầng, rồi phân phối phần dư, chỉ nén các khoảng trống khả dụng. `sibling-sep` là khe tối thiểu ở layout mới, giữ quy ước cũ khi legacy. Nếu không đủ, bọc nhãn tại điểm ngắt hợp lệ, chuyển tổng kết xuống dưới, thử orientation thích hợp hoặc dùng mã lá kèm chú giải. Mục tiêu chữ ≥8 pt ở profile sách. Nếu vẫn bất khả thi, chẩn đoán trước khi vẽ. Không cắt nhãn hoặc ép bounding box giả. Nghiệm thu hộp render ≤ `max-width + 0.2pt`.
- [ ] **1.4 Vạch nhánh và pills.** Thêm `branch-layout=straight|orthogonal|curved`, nối từ anchor ở mép hộp. Pill mặc định ngang tại 0,48 chiều dài cung (`pos=0.48` cho đoạn thẳng); tính tổng độ dài theo đoạn cho orthogonal, nội suy bảng chiều dài cho Bézier với sai số ≤0,25 pt. Dùng `fill=white,draw=<role>,rounded corners=2pt`, padding ngang 3 pt và dọc 2 pt; dark dùng nền tương phản. Thử offset theo tuyến rồi dùng leader ngắn khi cần; kiểm giao với hộp và đường không sở hữu. Giữ `label-style` và thêm `branch-label-style`. Phân số 2/5 trên các nhánh sát nhau phải nằm ngang, cách nét không sở hữu ≥1 mm.
- [ ] **1.5 Tổng kết và nghĩa Bayes.** Cây ngang dùng hai cột **Biến cố** và **Xác suất tích P(...)** căn cùng hàng, cây dọc hoặc khổ rất hẹp đặt bảng dưới hình với mã lá. Lá nông dùng đường dẫn phi dữ liệu, không kéo cạnh xác suất. Giữ `show-joint=false`. Tách vai trò cạnh bằng chứng và tử số, lấy thành viên từ dữ liệu suy luận, xử lý giả thuyết nội tầng, nhãn lặp và `hypothesis=all`. Nếu thay đổi cách định danh giả thuyết sang full path, cần đặc tả riêng và kiểm hồi quy.
- [ ] **1.6 Dùng chung layout và anchor.** Cho phép xuất neo trong cùng lượt vẽ hoặc nhận handle đã resolve; giữ lối export gọi riêng. Dùng prefix/instance riêng và cảnh báo trùng, giữ alias legacy khi không xung đột. Ổn định bbox qua overlay và ghi rõ anchor của tầng ẩn với `step` số. Nghiệm thu hai cây trùng path trên cùng picture không ghi đè, tọa độ draw/export sai khác ≤0,2 pt, overlay không đổi khung.

## Phase 2 — PMF/CDF, Ven, lưới và Pascal

Nguồn triển khai `src/fastprob-tikz-driver.code.tex:339–854`; dùng dữ liệu `support/pmf/cdf/mode/mean/sd/tail` của `src/fastprob-rv.code.tex:43–101` và `src/fastprob-distributions.code.tex:103–125,163–191`. Khép D01–D04, V01–V02, G01–G02, P01 và phần chart của A02–A03.

- [ ] **2.1 Trục và mật độ PMF.** Giữ chia y kiểu 1–2–5, đo nhãn và dành lề trước khi phân miền vẽ. `tick-step=auto|<n>` chỉ chọn nhãn mà giữ mọi điểm và trục số. Với support đều, chọn bước nhỏ nhất cho khe giữa hộp ≥1 mm; với support không đều, chọn theo khoảng cách vật lý với ưu tiên biên, zero và tick tường minh. Kiểm kích thước dương và kẹp bề rộng cột theo khe cục bộ. Giữ nghĩa `width` là vùng trục, dùng `max-width` để giới hạn toàn hình. Dùng `variable` cho cả nhãn trục và công thức.
- [ ] **2.2 Giảm tải thị giác.** Bo hai góc trên, bán kính không quá nửa bề rộng cột và chiều cao, đáy phẳng tại zero. Grid nhẹ hơn trục, nét gợi ý 0,35 pt và 0,6 pt. Dùng `value-labels=auto|all|mode|none`, bảo toàn alias `show-values`. Auto lọc theo phép đo và ưu tiên mode, gom chú giải khi các mode hòa không đủ chỗ. Giữ `show-mean`, đặt vạch đứt E(X) đúng tọa độ, né nhãn đỉnh; mean ngoài viewport ghi chú ở biên. Dải σ là giao với viewport; giao rỗng không tô. Khi rút gọn số trên biểu đồ, giữ số chính xác trong bảng đi kèm và công bố precision.
- [ ] **2.3 CDF và export.** Tách marker mở/đóng khỏi đường gióng, giữ nghĩa liên tục phải và đường chuyển đổi từ `show-jumps`. Sửa thứ tự resolve của `height` và `show-values`. CDF của phân bố vô hạn chỉ kéo ngang tới biên đã biết, thêm ký hiệu tiếp diễn và `tail` hoặc tổng mass hiển thị. Neo PMF là đỉnh cột, neo CDF là cặp đóng/mở tại từng điểm nhảy. Kiểm cả hai cùng view model và sai số neo ≤0,2 pt.
- [ ] **2.4 Dàn hình Ven.** Tính khung, tâm và bán kính từ một mô hình. Dùng tâm đối xứng hoặc tam giác đều và xác nhận tồn tại đủ 4/8 miền. Tìm điểm có dư địa trong từng bitmask; kiểm hộp nhãn nằm trọn trong hoặc ngoài mỗi đường tròn, cách biên mục tiêu ≥1 mm bằng khoảng cách min/max tâm–hộp. Nếu hẹp, đặt hộp ở cột callout, xếp theo góc và nối leader-line tới điểm thuộc đúng miền. Dùng hatch pha chung hoặc hợp vùng cùng role, kiểm seam ở 300/600 dpi. Quy định `show-universe=false` còn cho phép tô miền ngoài hay yêu cầu giới hạn. Nghiệm thu phép hiệu, giao đôi/ba và biểu thức tổ hợp với các mask đúng.
- [ ] **2.5 Lưới và Pascal.** Biên dịch biểu thức lưới một lần theo ngữ pháp hiện có, tính mask và count trước render. Dùng nét lưới chung, đo ô theo nội dung, tránh hatch đè chữ, không tạo nút cho `cell-content=none`, đặt count ngoài bbox. Pascal đo cả số lẫn ký hiệu, phân biệt role hàng chọn và gậy, định tuyến qua khoảng trống. Kiểm count 10/36=5/18 và gậy nối đúng các hạng cộng tới ô kết quả.

## Phase 3 — Theme ngữ nghĩa và Cornell

Nguồn triển khai `src/fastprob-tikz-driver.code.tex:2–188` và `fastprob.sty:1–8`. Khép S01–S03 và A01/A03.

- [ ] **3.1 Hợp đồng có kiểu.** Đề xuất `\ProbDefineTheme{name}[preset=...,<roles>]` và `\ProbTheme{name}` phạm vi nhóm; giữ `\ProbTikzDefineStyle` và `\ProbTikzSet`. Thứ tự mặc định renderer → preset → named overrides → nhóm → lời gọi. Một registry preset, xác thực độ dài, choice, boolean và truyền TikZ qua `*-style`. Báo riêng khóa sai, giá trị ngoài miền và sai context; kiểm legacy trước khi bật strict.
- [ ] **3.2 Palette và vai trò in.** `obsidian` dùng Indigo/Slate cho cấu trúc, Emerald cho accent, Amber cho cảnh báo và biến thể nền tối tường minh. `textbook` dùng pastel nhẹ cho vùng phụ và mực đậm cho dữ liệu. `classicbw` dùng nét liền/đứt, marker và hatch thưa để tái tạo khi photocopy. Tách token canvas, text, axis, grid, edge, evidence, numerator, warning và data-fill; tách title, tick, pill, leaf và annotation với padding riêng. Giữ năm preset cũ; `print=true` là alias profile in có thứ tự ghi đè công bố. Nghiệm thu chữ/nền ≥4,5:1 và nét dữ liệu chủ yếu ≥3:1 trên bảng màu kiểm chuẩn, trạng thái vẫn phân biệt ở bản xám.
- [ ] **3.3 Nền nhúng.** Preflight tính biên nền standalone. Embedded cung cấp `background=none|local`. Local chỉ phủ vùng hình con; none dùng style hợp lệ trên nền host hoặc chẩn đoán khi dark không tương thích. Kiểm hai hình light/dark ở chung picture, có xuất neo và không phủ lẫn nhau.
- [ ] **3.4 Adapter Cornell tùy chọn.** Xác minh chữ ký, thời điểm set kích thước và API màu của bản `cornellnote` đích trước khi viết shim. Core FastProb tiếp tục hoạt động độc lập. Tại `\CornellGeoPad` và từng panel `\CornellGeoSplit`, lấy khổ khả dụng sau padding; nếu host không cung cấp, lấy `\linewidth` tại lúc trình bày hoặc nhận chiều rộng tường minh. Ánh xạ `cnPrimary`, `cnAccent`, `cnWarn`, `cnEmerald` khi màu đó tồn tại; thiếu thì lấy preset. Kiểm A4, `multicols` và panel 55 mm ở mode standalone/embedded. Fixture giả lập kiểm hợp đồng, nghiệm thu tích hợp cần Cornell thật.

## Phase 4 — Hồi quy hình học, ảnh và bản in

Đặt fixture và số liệu đo trong `tests/`. Mẫu trong `examples/example-NNN_YYYY-MM-DD_<slug>/` có nguồn và PDF. Tích hợp với `qa/qa.py`, khép A04.

| Fixture | Phép thử | Tiêu chí đạt |
| --- | --- | --- |
| Bayes hai tầng | Dữ liệu ví dụ 001, right/down, 2 overlay, highlight TotalProb/Bayes | Đúng bốn lá và tích, đúng nhánh tử số, bbox qua overlay sai khác ≤0,2 pt |
| Cây ba tầng bất đối xứng | Dữ liệu 7 lá của audit, nhãn tiếng Việt nhiều dòng, 2/5, A4 và 55 mm | Thứ tự DFS giữ nguyên, lá nông đúng tầng, hàng tích liên kết đúng, hộp không chồng |
| PMF/CDF | B(12,0.35), B(15,0.4), support không đều, mode hòa, Poisson cắt trước mean | Đủ 13/16 cột, mean B(12,0.35)=4,2 đúng vị trí, tick không đè, đuôi CDF đọc được |
| Ven hai/ba tập | 4/8 miền, nhãn rộng, phần hiệu/giao đôi/giao ba, khổ hẹp | Mask khớp core, leader chỉ đúng miền, không seam ở kích thước in |
| Lưới/Pascal | Xúc xắc 6×6, cặp số dài, none; hai loại highlight Pascal cùng bật | Count đúng, chữ đọc được, phân biệt role hàng và gậy |
| In xám và export | classicbw, raster xám preset màu, dark embedded, hai instance, Cornell thật | Phân biệt vai trò khi photocopy, neo sai khác ≤0,2 pt, khổ chứa đạt |

- [x] **4.1 Cố định baseline.** Ghi input, số đo hiện trạng và danh sách lỗi dự kiến trước khi sửa. Giữ cả sáu ví dụ hiện tại chạy để so bố cục và tính tương thích.
- [x] **4.2 Hai lớp kiểm tự động.** Xuất manifest bbox, hộp chữ, tuyến cạnh, anchor, tick, bitmask và role; kiểm khoảng hở, không chồng, khổ và số liệu. Raster 150/300 dpi, khóa TeX Live, font và rasterizer, tách baseline theo engine. Sau căn bbox, ngưỡng đề xuất để yêu cầu duyệt là >0,5% pixel sai hơn 24/255; ảnh sai cần xem trực tiếp, còn vi phạm hình học vẫn fail độc lập. Nâng DAG linter để bảo vệ chiều phụ thuộc của lớp mới.
- [ ] **4.3 Duyệt và chốt.** Chạy pdfLaTeX, XeLaTeX, LuaLaTeX không lỗi, không overfull do hình; duyệt PDF ở 100%, in và photocopy xám kích thước thật. Ghi phiên bản Cornell, font và thiết bị/bộ raster. Liên kết mỗi ID kiểm toán với fixture hoặc biên bản duyệt. Chưa phát hành mặc định mới khi P0 còn mở, anchor cũ bị vỡ hoặc Cornell chưa kiểm chứng cho tuyên bố tương thích.

[Biên bản nghiệm thu Phase 4](../reviews/rev-002_2026-11-21_fastprob-tikz-regression.md) lưu kết quả kiểm tự động, nguồn của số đo trước cải tổ và các điều kiện còn mở khi chốt bản phát hành.

Giữ nguyên số liệu xác suất, thứ tự support, bitmask và ngữ nghĩa truy vấn. Mọi thay đổi mặc định phải có đường tương thích và điều kiện fallback được ghi rõ.
