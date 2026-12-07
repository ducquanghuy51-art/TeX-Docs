# Lộ trình nâng cấp đồ họa TikZ · fastLinAlg / LPCompute

**Ngày:** 2026-11-21 · **Cơ sở:** [Kiểm toán rev-001](../reviews/rev-001_2026-11-21_fastlinalg-tikz-visual-audit.md). Đích là hình toán tiếng Việt có phân cấp rõ, ổn định trong khổ hẹp và đọc được khi photocopy.

## Hợp đồng triển khai

- [ ] Giữ điểm vào hiện tại trong [src/lpcompute-tikz.code.tex](../src/lpcompute-tikz.code.tex). Tên \LPTikzShadeExcluded và \LPTikzLevelLine không có ở mốc kiểm toán; các đầu việc tương ứng thuộc \LPTikzDrawRegion và \LPTikzDrawObjective.
- [ ] Giữ kết quả solver, schema công khai, thông báo tikz-conflicting-window, named coordinates và scope count-into. Tách adapter đọc prop, kế hoạch hình học và bộ vẽ. Core sở hữu strict, included và attained. Driver chỉ chuyển từ Rat sang fp khi chiếu hoặc bố trí đồ họa.
- [ ] Chốt baseline ví dụ 05/06, ghi engine, font, renderer, kích thước trang và các lỗi V1–V4 trước khi triển khai.

## Phase 1 — Thứ tự lớp, clip và gạch dải

Phạm vi A1–A4, B1–B3, F1. Điểm sửa là \__lpcompute_tikz_render:N, \__lpcompute_tikz_region_layers:, \__lpcompute_tikz_segment:, \__lpcompute_tikz_outside:nnnn.

- [x] Gom primitive theo hình với thứ tự cố định: background grid → excluded hatching → feasible polygon fill → axes & ticks → projection lines → boundary lines → objective level line → vertices & white-halo labels. Hình riêng do driver quản lý; hình nhúng dùng scope hoặc opt-in rõ ràng. Quy định vị trí lớp main để \draw TikZ thuần chủ động nằm trước/sau kết quả. Xuất tên vẫn phải sẵn để nối ngay.
- [ ] Phân biệt bbox bố cục, clip hình học và gutter nhãn. Clip cứng tại canvas cho lưới/gạch/fill/bờ/mức; cho phép nhãn trong gutter đã đo. Đừng dùng use as bounding box như clip. Chuẩn hóa c−a·xmin−b·ymin bằng Rat trước khi chuyển fp, dùng cắt đoạn theo interval thay vì lấy hai giao điểm đầu. Phân loại empty/point/segment, chạm góc, song song và bờ trùng khung. Một hệ thống dung sai vật lý sau chiếu; không dùng fp để đổi dấu ngặt.
- [x] Dùng bảng cạnh bờ thật, bờ dựng dư và cạnh viewport. Cạnh viewport không được tô nét như cạnh khả thi. Bờ toán học trùng nhau ưu tiên ngặt nếu thuộc tập ràng buộc có hiệu lực. Tách kiểu vòng rỗng khỏi menu nét và tránh lớp sau che dấu hiệu strict.
- [ ] Với mỗi pháp tuyến ngoài đơn vị trong canvas, tạo dải trên phía loại có khoảng cách trong (0,w], dùng hatch-width=3.5mm. Cắt viewport rồi hợp các dải, loại phần khả thi theo hợp đồng đã công bố. Có thể dùng hợp đa giác hoặc phân hoạch thành mặt có nội thất rời nhau; dùng một pha pattern chung, không dùng even odd trực tiếp trên các dải đang chồng. Nét đề xuất .25pt, bước 3.5pt, cnMuted!45 hoặc gray!45; chốt bằng bản in. Giữ hatch không có stroke tại mép clip.
- [x] Thêm mode=exclude-hatch|feasible-fill|both để tách bật/tắt hai lớp. Giữ exclude-mode=full-hatch|band|complement|none. Giữ band-width làm tên tương thích và báo rõ nếu hatch-width đồng thời được truyền với giá trị khác. Không đổi nghĩa của exclude-mode=none.
- [x] Cổng Phase 1: đổi thứ tự enqueue trong scope quản lý không đổi thứ tự paint; dải trùng không làm tăng mật độ mực; sai khác điểm cuối không quá 0.2pt; không có nét hình học vượt clip trong fixture; nét ngắt và vòng rỗng đọc được.

### Kết quả triển khai và xác nhận

- Driver đặt clip PGF theo từng lớp hình học. Hộp bố cục và lớp nhãn được xử lý riêng. Gutter đo theo hộp nhãn và việc khóa frame khi xuất tọa độ trước lớp vẽ thuộc Phase 2.
- Hợp dải dùng một path với quy tắc nonzero. Các đa giác con có cùng chiều và chia sẻ cùng một pattern. Dải được tính theo ma trận cơ sở vật lý của TikZ. Đo từ đường clip PDF cho kết quả 3.5001 mm ở cả hình vuông và hình nhúng với `xscale=2,yscale=.6`. Cần chốt độ đậm bằng bản in vật lý.
- Fixture `qa/visual-phase1.tex` kiểm tra bờ tiếp xúc góc, bờ trùng khung, bờ ngoài khung và tọa độ xuất sau khi frame đã được chọn. Hai cặp trang đối chiếu bờ ngặt trùng nhau và đổi thứ tự gọi lớp miền với lớp mục tiêu. Ảnh xám ở 150 và 300 dpi trùng từng pixel trong cả hai cặp. Kiểm tra trên trang hình học cho thấy 0 pixel có mực ngoài khung sau khi chừa 1 pixel khử răng cưa. Sai số đầu mút bờ ngặt khoảng 0.00012 bp và PDF có đúng hai vòng rỗng.

## Phase 2 — Đặt nhãn và khung tự cân

Phạm vi C1–C3, D1–D4, F2/F3. Điểm sửa là nhóm \__lpcompute_tikz_dimensions*, \__lpcompute_tikz_label*, tick/projection và \__lpcompute_tikz_line_annotation:N.

- [x] Thêm max-width, max-height, x-unit, y-unit. Lấy ngân sách từ linewidth hiện hành trừ gutter. Tính sx, sy độc lập với auto; equal dùng min(sx,sy). Hỗ trợ kích thước TeX hợp lệ như .9\linewidth; xác thực 0, âm và tràn. Chỉ co tọa độ, giữ font, arrowhead, chu kỳ dash và hatch theo pt/mm. Kiểm tra 100×10 và 80×6 dưới tỉ lệ cha và khổ hẹp.
- [x] Tách auto bounds khỏi fit: chọn mốc chính, giới hạn ảnh hưởng của giao trục xa, chỉ lấy gốc khi chính sách yêu cầu. Dự phòng gutter nhãn và tiêu đề overlay. Khi export trước lớp vẽ, khóa frame tương thích hoặc báo xung đột. Khi raw mapping không khả dụng, báo rõ và giữ named anchors.
- [ ] Đo hộp nhãn với font/math style thực. Registry theo hình dùng chung cho nhãn trục, tick, đỉnh, projection, phương trình, mức, điểm thử và badge. Kiểm giao AABB–AABB và box–segment bằng đơn vị vật lý. Chốt thứ tự ưu tiên và tie-break theo ID hoặc thứ tự dữ liệu, không dựa vào thứ tự gọi ngoài hợp đồng.
- [x] Đẩy nhãn đỉnh theo phân giác ngoài bằng tổng hai pháp tuyến ngoài đơn vị trong canvas. Kiểm hộp không cắt cạnh, projection hay nhãn đã đặt. Thử góc và khoảng lùi cố định; fallback ra gutter kèm leader, rút gọn hoặc chuyển sang bảng chú giải nếu quá chật. Không coi vị trí có điểm số cao nhất là hợp lệ nếu vẫn đè.
- [x] Đặt phương trình ở phía không gạch, ưu tiên gần điểm thoát hoặc trung điểm của đoạn đủ dài. Halo trắng đục, rounded corners=1.5pt, inner sep=1.5pt; hỗ trợ label-style theo vai trò. Giữ line-labels=none cho bài đọc ngược.
- [x] Hợp nhất tick thường và tick hình chiếu theo giá trị hữu tỉ. Ưu tiên 0 một lần, phân số quan trọng và đầu mút; bố trí nhiều tầng theo số đo hoặc bỏ vạch ít quan trọng. Giới hạn mật độ vẽ nhãn điểm nguyên, giữ phép đếm đầy đủ.
- [x] Cổng Phase 2: không giao hộp nhãn hoặc vượt gutter ở fixture. Hình và gutter vừa minipage 6cm, vừa multicols hai cột. Named anchors khớp trong 0.2pt, phông và đầu mũi tên không bị kéo méo.

### Kết quả triển khai và kiểm chứng

- Khung nhận `max-width`, `max-height`, `x-unit`, `y-unit` và `auto-origin`. Ngân sách giữ tối đa 8 mm mỗi cạnh cho nhãn. Tọa độ được co trước khi vẽ; font và kiểu nét dùng kích thước vật lý. Với phép xoay hoặc xiên làm hai trục cùng ảnh hưởng tới một chiều trang, bước co cuối dùng một hệ số chung.
- Driver đo hộp từ font và khoảng đệm của kiểu nhãn, kiểm tra giao giữa các hộp và với đoạn hình học đã biết trong cùng hình. Ưu tiên ổn định trong một lớp; giữa các lớp, lớp đến trước giữ chỗ trước. Đặt lớp miền trước các lớp chú giải. Badge tối ưu sẽ dùng bộ cấp vị trí khi được triển khai ở Phase 3.
- Nhãn đỉnh thử theo phân giác ngoài, đổi góc và khoảng lùi. Phương trình thử phía không gạch trước. Trường hợp chật có thể rút gọn còn tên đỉnh hoặc số hiệu đường; nhãn không tìm được chỗ hợp lệ được lược. Tick hình chiếu và tick lưới dùng cùng giá trị hữu tỉ. Trong lớp miền, tick hình chiếu giữ chỗ trước, sau đó tới hai đầu dãy tick lưới và các tick bên trong. Chú thích tọa độ nguyên thử tối đa 48 vị trí dữ liệu đầu tiên; bộ đếm vẫn chạy trên toàn bộ tập.
- `qa/visual-phase2.tex` kiểm tra khung 100×10 trong minipage 6 cm, khung 80×6 trong multicols, tọa độ xuất trước nét vẽ khớp trong 0.2 pt và các hộp nhãn của ca phân số không giao nhau. Fixture đạt trên pdfLaTeX, XeLaTeX và LuaLaTeX cùng với toàn bộ QA hiện hành. Việc sắp lại nhãn sau khi thêm một lớp mới chưa được thực hiện.

## Phase 3 — Mức tối ưu, theme và Cornell

Phạm vi E1–E3, F1. Điểm sửa là \__lpcompute_tikz_objective_draw:, \__lpcompute_tikz_highlight:n, \__lpcompute_tikz_resolve:.

- [x] Tách đường mức thường, đường đỡ tối ưu và phần nghiệm tối ưu. Adapter trả mặt tối ưu (điểm, đoạn, tia), đầu mút đóng/mở và điểm đại diện. Hiển thị badge F_max=31 tại B(4;3) chỉ cho fixture sinh đúng kết quả ấy; cạnh đồng tối ưu ghi cả cạnh; cận không đạt hiển thị sup/inf, không hiển thị badge nghiệm đạt. Xử lý F hằng và miền nguyên riêng.
- [x] Đưa véc-tơ tăng \vec n=(p,q) vào registry va chạm. Phân biệt hướng dữ liệu được chiếu và pháp tuyến canvas tỉ lệ nghịch x-unit/y-unit khi muốn minh họa vuông góc. F hằng không có mũi tên. Hỗ trợ chuỗi tĩnh và overlay Beamer cho các mức k, giữ frame và điểm neo giữa các bước.
- [x] Đề xuất \LPDefineTheme và \LPTheme trên resolver hiện hữu, giữ preset/style. Theme kế thừa theo hình, override lớp tường minh. Ánh xạ cnPrimary, cnAccent, cnWarn, cnMuted cùng token glyph, nền và nét. obsidian áp nền tối và chữ sáng; textbook dùng lưới nhạt và bờ mạnh; classicbw phân vai bằng bề dày, chu kỳ dash, chấm đặc/rỗng và ✓/×. print=true kích hoạt monochrome với thứ tự ưu tiên đã giải thích.
- [x] Đồng bộ Cornell bằng adapter tùy chọn sau khi xác định package và chữ ký thực của \CornellGeoPad, \CornellGeoSplit. Nhận kích thước và token xuất công khai; không gọi macro nội bộ Cornell. Kiểm thử fallback với minipage/multicols. Chỉ công bố tương thích Cornell khi chạy được fixture thật.
- [x] Cổng Phase 3: bỏ màu vẫn đọc được nét bờ, gạch, projection và mức; mũi tên không đè nhãn V ở ví dụ 06; đổi theme không đổi dữ liệu; badge hợp với trạng thái solver.

### Kết quả triển khai và kiểm chứng

- `\LPTikzDrawObjective` dùng phép cắt hữu tỉ của solver để xác định điểm, cạnh, tia hoặc đường tối ưu. Cận hữu hạn không đạt được gắn `sup`/`inf`. Mặt thực dùng đầu mút đúng theo dấu ngặt. Miền nguyên hiển thị điểm đại diện, còn hàm hằng hiển thị giá trị mà không sinh đường mức hay véc-tơ.
- `gradient-mode=data|normal` chọn véc-tơ chiếu hoặc pháp tuyến trang. Vị trí mũi tên và nhãn dùng bộ kiểm tra va chạm. `level-mode=beamer` giữ khung cho ba overlay 2, 5 và 8 trong fixture, với vị trí nhãn bờ giữ nguyên. Ví dụ 06 biên dịch lại và mũi tên tách khỏi nhãn V.
- `\LPTheme`, `\LPDefineTheme` và `print=true` dùng cùng resolver với preset/style. Trang in có năm mẫu nét được ghi trong PDF. Ca 31 tại B(4;3) khớp với dữ liệu solver trước và sau đổi theme. Độ dễ đọc được kiểm bằng PDF xám.
- `\LPTikzCornellSetup` đi qua API `\CornellGeoPad[...]{...}` và `\CornellGeoSplit[...]{...}{...}`, cấp kích thước và bảng màu theo tên công khai. Đã biên dịch fixture với Cornell thật trên cả ba engine và biên dịch nhánh minipage khi thiếu gói.

## Phase 4 — Hồi quy và phát hành

- [ ] Tạo MWE trong examples/ và fixture tự động trong tests/ hoặc kết nối qa/ hiện có. Chạy pdfLaTeX, XeLaTeX, LuaLaTeX, thêm Beamer riêng. Manifest khóa engine/font/renderer, DPI, bbox và ngưỡng diff. So dữ liệu trước ảnh; raster hóa 150/300 dpi để so theo vùng, dung sai anti-alias; kiểm mắt ở 100% và bản in xám thực.

| Fixture | Điều kiện đạt |
| --- | --- |
| R01 · Tứ giác x,y≥0, x+y≤6, 2x+y≤8 | [ ] Đỉnh (0;0),(4;0),(2;4),(0;6); fill một lần, cạnh viewport không stroke; nhãn không đè. |
| R02 · Không bị chặn x,y≥0, x+y≥1 | [ ] Cắt đúng cửa sổ, không gán nhãn đỉnh giả; đếm nguyên cần window tường minh. |
| R03 · Mixed strict x≥0, y≥0, x<3, x+y≤4 | [ ] x=3 nét ngắt và hai đầu mở; thêm x≤3 trùng bờ vẫn đọc dấu ngặt. |
| R04 · [0,80]×[0,6] và [0,100]×[0,10] | [ ] Cả hình vừa linewidth của minipage 6cm và multicols; font, arrowhead không đổi, tọa độ đúng. |
| R05 · Đồng tối ưu trên x+y≤4 với F=x+y, x,y≥0 | [ ] F_max=4 đạt trên cả cạnh giữa (4;0) và (0;4); thêm x>0 để kiểm đầu mở, thay ≤ bằng < để kiểm sup không đạt. |
| R06 · classicbw | [ ] Bản photocopy tách được các lớp; hai dải giao không đậm hơn dải đơn. |
| R07 · Nhãn dày và đường dài | [ ] Thử 0, 1/3, 1/2, 11/2 và phương trình dài; không giao box, fallback rõ. |
| R08 · Overlay và tích hợp | [ ] Bbox Beamer ổn định; tọa độ xuất và count-into giữ hợp đồng; Cornell kiểm riêng. |
| R09 · Cắt bất lợi | [ ] Gần song song, chạm góc, khung lệch xa không cho NaN, overflow hoặc topology sai. |

- [ ] Chạy lại T01–T21 và linter DAG. Đo riêng thời gian đếm/vẽ điểm nguyên, bộ nhớ theo số candidate, và chốt chính sách cảnh báo khi vượt ngân sách. Không đổi kết quả đếm để giảm chi phí vẽ.
- [ ] Cập nhật API và ví dụ PDF 05/06; ghi rõ kế thừa theme, khóa mới, chế độ tương thích và cách dùng TikZ thuần. Lưu bản so trước/sau cùng dữ liệu. Ghi riêng cổng chưa chạy, nhất là Cornell và photocopy.

**Thứ tự chốt:** Phase 1 trước Phase 2; chỉ chốt palette sau khi hình và nhãn ổn định. Khóa baseline mới sau Phase 3 và xác nhận Phase 4.

