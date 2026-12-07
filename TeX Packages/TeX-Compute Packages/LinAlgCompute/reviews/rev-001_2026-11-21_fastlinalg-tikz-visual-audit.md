# Kiểm toán trực quan và kỹ thuật · fastLinAlg / LPCompute

**Ngày:** 2026-11-21 · **Mốc:** LPCompute 3.0.0-alpha.4 · **Kết luận:** chưa đạt chuẩn hình in SGK. Bộ giải cung cấp dữ liệu hữu tỉ và phân loại biên hữu ích, nhưng kết quả hiện tại phụ thuộc thứ tự gọi lệnh, kích thước ước đoán của nhãn và các ngưỡng số rải rác.

## 1. Phạm vi và chứng cứ

Workspace LinAlgCompute không có fastlinalg.sty, fastlinalg-tikz-driver.sty hoặc exporter tách riêng; kpsewhich không giải được hai tên gói đó. [lpcompute.sty:1](../lpcompute.sty#L1) nạp [driver thực tế](../src/lpcompute-tikz.code.tex), 1.608 dòng, SHA-256 5F67C33F6484136A0731C7AB3FB4A57D9550C41C487446DF7338D12B09DD1D. Báo cáo dùng tên macro hiện hành. Cornell không tra được bằng kpsewhich, nên kết luận về container Cornell là rủi ro suy từ code, chưa phải bản tái hiện tích hợp.

Đối chiếu nguồn từ nhập khóa, thiết lập hình, chiếu/cắt, dựng lớp và nhãn tới xuất tọa độ. Tuyến dữ liệu thực: [src/lpcompute-store.code.tex:107](../src/lpcompute-store.code.tex#L107) (\__lpcompute_store_commit:nnn) ghi bản ghi chung; dòng 226–244 (\__lpcompute_stage_affine_field:nnnnn) chuẩn hóa dấu; [src/lpcompute-solver-region.code.tex:28](../src/lpcompute-solver-region.code.tex#L28) (\__lpcompute_halfplanes_load:N) nạp a,b,c và cờ ngặt; dòng 115–145 (\__lpcompute_point_check:, \__lpcompute_intersection_pair:nnnnnnnn) phân biệt thuộc bao đóng và miền gốc; dòng 212–242 (\__lpcompute_region_publish:N, \__lpcompute_vertex_publish:Nnnn) công bố đỉnh và included. [src/lpcompute-solver-simplex.code.tex:130](../src/lpcompute-solver-simplex.code.tex#L130) công bố val_at, dòng 188–212 (\__lpcompute_opt_bound:Nn, \__lpcompute_opt_real_attain:NNn, \__lpcompute_opt_publish:Nn) phân biệt cận, giá trị đạt và một điểm đại diện. Driver đọc các prop và gọi bộ giải trực tiếp, không có serializer ngoài.

**Đã quan sát trên PDF hiện có:**

| Mã | Mẫu và vị trí | Hiện tượng nhìn thấy |
| --- | --- | --- |
| V1 | [Ví dụ 06, trang 2](../examples/example-06_2026-11-20_do-hoa-tikz-lop-phan-tich-va-toa-do/example-06_2026-11-20_do-hoa-tikz-lop-phan-tich-va-toa-do.pdf#page=2), nguồn dòng 72–84 | Nhãn điểm vi phạm V và nhãn véc-tơ tăng nằm chồng nhau; đường mức đỏ chi phối hình; nhiều đường cùng xuất phát tại đỉnh làm khó tách vai trò. |
| V2 | [Ví dụ 06, trang 4](../examples/example-06_2026-11-20_do-hoa-tikz-lop-phan-tich-va-toa-do/example-06_2026-11-20_do-hoa-tikz-lop-phan-tich-va-toa-do.pdf#page=4), nguồn dòng 101–126 | Phiếu in có mảng gạch đen dày, nét bờ, trục và đường mức cùng trọng lượng thị giác. Bản màu dễ tách lớp hơn, nhãn vẫn nhỏ do ba ô 4 cm. |
| V3 | [Ví dụ 05, trang 5](../examples/example-05_2026-11-20_do-hoa-tikz-mien-nghiem-va-themes/example-05_2026-11-20_do-hoa-tikz-mien-nghiem-va-themes.pdf#page=5), nguồn dòng 114–124 | Nhãn B, vạch 3 và nhãn bờ d2 bị dồn quanh giao trục. Hình tắt axes vẫn có hai đường bờ trùng trục vì đó là ràng buộc toán học. |
| V4 | Ví dụ 06, trang 1, nguồn dòng 62–68 | Tiêu đề bước neo sát góc trên trái, thiếu khoảng thở so với nét và lề. |

Các dải dòng sau đây trỏ tới **src/lpcompute-tikz.code.tex** trừ khi nêu tệp khác. “Từ mã” chỉ kết luận có thể suy ra bằng đọc code; không được hiểu là đã đo trên PDF. Kiểm toán không sửa nguồn, không biên dịch fixture mới.

## 2. Chẩn đoán sáu nhóm lỗi

### A. Gạch phần bị loại và thứ tự vẽ

| ID | Mức | Chứng cứ | Nhận định |
| --- | --- | --- | --- |
| A1 | Cao | [703–760](../src/lpcompute-tikz.code.tex#L703), \__lpcompute_tikz_fill_styles:, \__lpcompute_tikz_outside:nnnn, \__lpcompute_tikz_hatch:nn | full-hatch và band vẽ từng polygon độc lập. Hai ràng buộc trùng nhau có thể in hai góc gạch lên cùng diện tích; nhiều ràng buộc chồng làm tăng mật độ mực. Không phải north east lines: thực tế dùng patterns.meta Lines với góc 45/135/15/105, bước 3pt, nét .33pt. complement là một đường even odd riêng, không có lỗi chồng pattern theo số ràng buộc, nhưng V2 vẫn quá dày ở khổ nhỏ. |
| A2 | Cao | [441–459](../src/lpcompute-tikz.code.tex#L441), [730–752](../src/lpcompute-tikz.code.tex#L730), \__lpcompute_tikz_bbox:, \__lpcompute_tikz_outside:nnnn | Polygon khởi tạo bằng hình chữ nhật rồi cắt nên bình thường tâm vùng gạch nằm trong khung. Bounding box không phải clip; không có clip canvas cho nét, marker và tùy chọn PGF tự do. Nét biên ở rìa có thể vượt nửa độ dày nét; style biến đổi có thể đưa pattern ra ngoài. Không quan sát mảng gạch vượt xa khung trong PDF đã xem. |
| A3 | Cao | [943–953](../src/lpcompute-tikz.code.tex#L943), [802–809](../src/lpcompute-tikz.code.tex#L802), [1272–1279](../src/lpcompute-tikz.code.tex#L1272), \__lpcompute_tikz_region_layers:, \__lpcompute_tikz_marker_draw:nnnn, \__lpcompute_tikz_objective_draw: | Một lần vẽ miền đặt gạch dưới trục đúng, nhưng lưới nằm sau fill, dóng nằm sau bờ, và nhãn vẽ theo từng điểm. Gọi miền sau một lớp khác có thể phủ nội dung đã có vì chỉ dùng thứ tự lệnh; không có lớp PGF do driver quản lý. V1 xác nhận các lớp không chia sẻ tránh va chạm. |
| A4 | Vừa | [742–749](../src/lpcompute-tikz.code.tex#L742), [369–370](../src/lpcompute-tikz.code.tex#L369), \__lpcompute_tikz_outside:nnnn, \__lpcompute_tikz_dimensions_aux: | Công thức độ rộng dải là hợp lý cho bản đồ cm độc lập từng trục, nhưng nhánh không scale coi dx/dy toán học như chiều dài vật lý; TikZ x/y unit tùy chỉnh hoặc biến đổi cha không nằm trong chuẩn pháp tuyến. Độ rộng vật lý 3.5mm chưa được bảo đảm ở mọi ngữ cảnh. |

### B. Cắt đường và biên ngặt

| ID | Mức | Chứng cứ | Nhận định |
| --- | --- | --- | --- |
| B1 | Cao | [613–676](../src/lpcompute-tikz.code.tex#L613), \__lpcompute_tikz_normal:nnn, \__lpcompute_tikz_clip_vertex:nn, \__lpcompute_tikz_segment:, \__lpcompute_tikz_segment_add:nn | Chuyển Rat sang fp trước khi tính c−a·xmin−b·ymin gây nguy cơ triệt tiêu. Cắt polygon xét dấu đúng 0 còn đoạn thẳng bỏ mẫu số dưới 1e-15, dùng epsilon thấy điểm và làm tròn 12 chữ số; lấy hai phần tử đầu sau khử trùng. Cạnh gần góc, gần song song hoặc khung lệch rất xa có thể gây lệch giữa vùng và đường, mất đoạn ngắn hoặc ngắt sai. Không quy kết mọi đoạn bị overshoot: tọa độ ứng viên bình thường đã clamp. |
| B2 | Cao | [681–690](../src/lpcompute-tikz.code.tex#L681), [802–808](../src/lpcompute-tikz.code.tex#L802), [1597–1608](../src/lpcompute-tikz.code.tex#L1597), \__lpcompute_tikz_boundary:nnnn, \__lpcompute_tikz_marker_draw:nnnn, \__lpcompute_tikz_edge_check:nnnn | Mặc định có nét ngắt và chấm rỗng; line-i-style thay thế toàn bộ style nên có thể làm mất nét ngắt. Hai bờ trùng nhau có thể vẽ nét liền lên nét ngắt tùy thứ tự, kể cả khi cờ strict ưu tiên đã được tính vào danh sách cạnh. Không có bảo vệ vòng rỗng trước các lớp về sau hoặc nhánh show-vertices=false. |
| B3 | Vừa | [717–725](../src/lpcompute-tikz.code.tex#L717), [949](../src/lpcompute-tikz.code.tex#L949), [1567–1608](../src/lpcompute-tikz.code.tex#L1567), \__lpcompute_tikz_region_polygon:, \__lpcompute_tikz_region_layers:, \__lpcompute_tikz_classify_edges: | Fill thực sự ép draw=none, nên cạnh cắt khung không mặc định bị tô viền. Danh sách true_boundary/viewport_clip được tính nhưng không dùng để chọn đoạn vẽ; mọi đường ràng buộc được vẽ qua cửa sổ. Thiếu cách phân biệt bờ khả thi và đường dựng hoặc ràng buộc dư. |

### C. Nhãn, đầu mũi tên và trục

| ID | Mức | Chứng cứ | Nhận định |
| --- | --- | --- | --- |
| C1 | Cao | [101–103](../src/lpcompute-tikz.code.tex#L101), [1538–1558](../src/lpcompute-tikz.code.tex#L1538), \__lpcompute_tikz_line_annotation:N, \__lpcompute_tikz_line_candidate:n | Nền trắng đã có nhưng opacity .85 để họa tiết xuyên nhẹ. Năm tỉ lệ cố định và anchor=south không đo chiều rộng, chiều cao hoặc phía gạch; phương trình dài có thể lấp trục, bờ, nhãn lân cận. Điểm neo không đại diện diện tích nhãn. |
| C2 | Cao | [783–792](../src/lpcompute-tikz.code.tex#L783), [833–875](../src/lpcompute-tikz.code.tex#L833), \__lpcompute_tikz_label_reset:, \__lpcompute_tikz_label_anchor:, \__lpcompute_tikz_label_candidate:nnn | Tám hướng chấm điểm từ trọng tâm, không phải phân giác ngoài; khoảng ước lượng .16cm không phản ánh kích thước text. Thiếu ràng buộc cứng với cạnh, dóng và vùng trong. Buffer reset theo lần gọi khiến nhãn điểm thử, đường mức và đỉnh không cùng danh sách vật cản; V1 là va chạm thực tế. |
| C3 | Cao | [558–585](../src/lpcompute-tikz.code.tex#L558), [887–916](../src/lpcompute-tikz.code.tex#L887), \__lpcompute_tikz_tick_x:, \__lpcompute_tikz_tick_y:, \__lpcompute_tikz_axis_label:nn, \__lpcompute_tikz_stagger:NNN | Tick thường và tọa độ chiếu không dùng chung registry. Dedup theo trục và chuỗi hữu tỉ chỉ trong lớp chiếu; nhãn gần hơn 5mm rơi vào tầng lệch 3.2mm nhưng tầng đó không được ghi để kiểm tra tiếp. Cụm 0, 1/3, 1/2 hoặc nhiều nhãn cùng mức dễ chồng. V3 có cạnh tranh quanh vạch 3. |

### D. Khung, tỉ lệ và container

| ID | Mức | Chứng cứ | Nhận định |
| --- | --- | --- | --- |
| D1 | Cao | [351–397](../src/lpcompute-tikz.code.tex#L351), \__lpcompute_tikz_dimensions_aux:, \__lpcompute_tikz_read_dim:nN, \__lpcompute_tikz_scaled_dimensions: | Trong tikzpicture không đặt kích thước, biên tuyệt đối dưới 500 dùng hệ đơn vị cha; miền [0,50] có thể rộng 50cm với đơn vị mặc định. Hình riêng chọn 7.5cm, không căn theo linewidth; nhập .9\linewidth không qua regex. Nhánh equal làm hình 10:1 cực thấp, auto chỉ độc lập khi hai kích thước cùng có mặt. Nhãn/arrowhead không bị ép bởi phép tính cm nội bộ; biến đổi cha vẫn là trường hợp khác. |
| D2 | Vừa | [206–240](../src/lpcompute-tikz.code.tex#L206), [314–337](../src/lpcompute-tikz.code.tex#L314), \__lpcompute_tikz_auto_bounds:, \__lpcompute_tikz_inherit_frame: | Buộc đưa gốc và mọi giao trục dù rất xa, làm vùng quan trọng co nhỏ; không dành gutter theo nhãn. Lớp sau chỉ kiểm xung đột window tường minh và lấy lại width/height đã lưu, vì vậy tùy chọn kích thước lớp sau có thể không tạo kết quả người dùng trông đợi. |
| D3 | Cao | [398–425](../src/lpcompute-tikz.code.tex#L398), [917–967](../src/lpcompute-tikz.code.tex#L917), \__lpcompute_tikz_save_frame:, \__lpcompute_tikz_raw_mapping:nnnn, \LPTikzExportCoords | Ánh xạ số thô bị bỏ qua ở ngưỡng 500; tọa độ đặt tên vẫn đi đường chiếu riêng. Export trước lớp lập khung dùng đơn vị hiện tại, không khóa frame. Đổi khung sau export có thể làm tọa độ tên cũ không còn đồng hệ. Kiểm tra trùng tên dựa thêm vào macro riêng của PGF ở dòng 1527–1533. |
| D4 | Vừa | [1160–1188](../src/lpcompute-tikz.code.tex#L1160), \__lpcompute_tikz_step_layer:nn | Dùng pgfinterruptboundingbox cho toàn bước giữ kích thước overlay ổn định nhưng bỏ qua mép nhãn/tiêu đề; không có clip hay vùng dự trữ, dễ đè sang nội dung ở cạnh. V4. |

### E. Bảng màu và phân cấp thị giác

| ID | Mức | Chứng cứ | Nhận định |
| --- | --- | --- | --- |
| E1 | Cao | [92–122](../src/lpcompute-tikz.code.tex#L92), [126–158](../src/lpcompute-tikz.code.tex#L126), \c__lpcompute_tikz_base_prop, \c__lpcompute_tikz_exam_prop, \__lpcompute_tikz_resolve: | Preset có sẵn nhưng màu lẫn vào option nguyên khối, không có token cnPrimary/cnAccent/cnWarn/cnMuted, classicbw hay print=true. Preset chọn theo mỗi lệnh; lớp sau không kế thừa preset của hình nếu người dùng quên lặp lại hoặc đặt mặc định. Dạng exam-bw dựa nhiều vào các nét đen khác bề dày, thiếu tương phản chu kỳ nét và khoảng trắng; V2. |
| E2 | Cao | [1280–1288](../src/lpcompute-tikz.code.tex#L1280), [1296–1359](../src/lpcompute-tikz.code.tex#L1296), \__lpcompute_tikz_gradient:, \__lpcompute_tikz_level_draw:n, \__lpcompute_tikz_optimal_clip:nnnn | Mũi tên tăng đã có nhưng luôn từ tâm hình, nhãn không qua xử lý va chạm. Dưới scale không đều, véc-tơ (p,q) chiếu không còn vuông góc đường mức; cần phân biệt biểu diễn véc-tơ toán học và pháp tuyến canvas. Nét cực trị toàn cửa sổ và cạnh tối ưu dùng cùng optimal-line-style. Cắt cạnh bỏ qua cờ #4, nên chưa biểu đạt đầu mút mở; vòng tròn hiện hành không có badge giá trị hay tên đỉnh. |
| E3 | Vừa | [1253–1271](../src/lpcompute-tikz.code.tex#L1253), \__lpcompute_tikz_level_item:Nn, \__lpcompute_tikz_level_bound:Nn | max/min là trường attained; cận không đạt không có lựa chọn mức theo sup/inf có nhãn riêng. Mức hữu tỉ nhập tay có thể vẽ đúng đường nhưng không giải thích được trạng thái tối ưu. all-vertices dùng tên làm khóa giá trị, nên cần hợp đồng xử lý trùng tên. |

### F. Ranh giới kiến trúc

| ID | Mức | Chứng cứ | Nhận định |
| --- | --- | --- | --- |
| F1 | Cao | [194–205](../src/lpcompute-tikz.code.tex#L194), [1091–1101](../src/lpcompute-tikz.code.tex#L1091), [1167–1179](../src/lpcompute-tikz.code.tex#L1167), [1219–1228](../src/lpcompute-tikz.code.tex#L1219), \__lpcompute_tikz_region_data:N, \__lpcompute_tikz_param_pivot:, \__lpcompute_tikz_step_layer:nn, \__lpcompute_tikz_objective_load:NN | Driver truy cập prop tên động và thanh ghi solver; tái phân tích mục tiêu và giải lại giao miền mỗi overlay. Sửa schema hoặc trạng thái scratch core dễ làm gãy hình. Solver cần làm chủ hạng, miền và tính đạt; driver cần input ổn định, độc lập kiểu prop. |
| F2 | Cao | [1417–1467](../src/lpcompute-tikz.code.tex#L1417), [1503–1518](../src/lpcompute-tikz.code.tex#L1503), \__lpcompute_tikz_lattice_scan:, \__lpcompute_tikz_lattice_row:, \__lpcompute_tikz_lattice_dot:nnn | Nhánh lọc nội/biên hoặc tối ưu duyệt từng x trong khoảng nguyên trước khi lọc hiển thị. Đếm toàn miền bị chặn là hành vi có chủ đích, song chi phí hình phụ thuộc số điểm ngoài ảnh. show-coords đặt mọi nhãn cùng anchor, không tránh trùng. |
| F3 | Vừa | [54–67](../src/lpcompute-tikz.code.tex#L54), [372–397](../src/lpcompute-tikz.code.tex#L372), [753–760](../src/lpcompute-tikz.code.tex#L753), \__lpcompute_tikz_pair:nn, \__lpcompute_tikz_scaled_dimensions:, \__lpcompute_tikz_hatch:nn | Không có max-width, max-height, x-unit, y-unit, hatch-width hay theme. Có band-width, style, và nhiều khóa nhãn theo lớp nên không cần phá API để bổ sung. Các ngưỡng 18cm/500, sai số cắt, bước gạch và độ lệch nhãn nằm ở nhiều hàm, chưa có hợp đồng đơn vị tập trung. |

## 3. Ma trận kiểm tra từng lệnh

| Lệnh | Điểm vào | Điểm kiểm toán chính |
| --- | --- | --- |
| \LPTikzSet | [72](../src/lpcompute-tikz.code.tex#L72) | Cấu hình cục bộ, tùy chọn bao hình bị chặn; F3/E1. |
| \LPTikzDefineStyle | [79](../src/lpcompute-tikz.code.tex#L79) | Mẫu toàn cục chép prop, hợp nhất từng khóa; E1/F3. |
| \LPTikzDrawRegion | [934](../src/lpcompute-tikz.code.tex#L934) | A1–A4, B1–B3, C1–C3 và D1–D2. |
| \LPTikzExportCoords | [954](../src/lpcompute-tikz.code.tex#L954) | D3; ngữ cảnh mở và xuất tên không mở rộng bbox là hợp đồng cần giữ. |
| \LPTikzDrawSystem | [981](../src/lpcompute-tikz.code.tex#L981) | B1, C1–C3; cùng đường nạp số và vẽ bờ, lấy giao điểm từ nghiệm unique. |
| \LPTikzDrawParamLine | [1027](../src/lpcompute-tikz.code.tex#L1027) | B1/C1/F1; \__lpcompute_tikz_param_value:n dòng 1073–1087 giữ style theo số mẫu, nhưng nhãn bờ đánh số theo danh sách đường sau khi bỏ mẫu suy biến; nên xuất m đi cùng nhãn để không nhập nhằng. |
| \LPTikzTestPoint | [1102](../src/lpcompute-tikz.code.tex#L1102) | C2/E1; xác minh bằng Rat ở 1115–1127 đúng tầng toán, nhưng renderer 810–827 giấu dấu ✓/× khi nhãn none hoặc rỗng. |
| \LPTikzDrawStep | [1135](../src/lpcompute-tikz.code.tex#L1135) | D4/F1; overlay chạy lại pipeline miền. |
| \LPTikzDrawObjective | [1205](../src/lpcompute-tikz.code.tex#L1205) | A3/C2/E2/E3/F1; V1. |
| \LPTikzDrawLattice | [1378](../src/lpcompute-tikz.code.tex#L1378) | F2/C2; giữ hợp đồng đếm/nhóm, chỉ tách mật độ vẽ và nhãn khỏi phép đếm. |

**Thứ tự ưu tiên:** chặn sai nghĩa hình học (B1/B2/E2) và thiết lập lại mô hình lớp/viewport (A1–A4/D1) trước. Tiếp theo mới thay hệ thống đặt nhãn (C1–C3), theme (E1) và dọn hợp đồng driver (F1–F3). Tăng độ dày nét hay đổi màu riêng từng ví dụ sẽ không giải quyết V1–V4.

