# Báo Cáo Pha 6 (kế hoạch `FIX-EVAL-EXAMPLE-03`): Viết Lại 18 Ví Dụ IMO Bằng Lệnh Của Gói

Kế hoạch: `fix_example_evaluation_03.md`, mục 8 (Pha 6). Pha này kiểm chứng các pha trước bằng việc dùng thật.

## 1. Đã làm

Mỗi ví dụ `examples/imo_YYYY_geometry/` có ba tệp mới, được tài liệu `\input` và in nguyên văn ở mục "Mã nguồn" (nên mã in ra là mã đã chạy):

| Tệp | Nội dung |
|---|---|
| `imo_YYYY_construction.tex` | chỉ các dữ kiện của đề; mọi điểm còn lại do `\GeoSolve`, `\GeoPoint`, `\GeoLine`... tính |
| `imo_YYYY_verify.tex` | các `\GeoAssert...` (kể cả tám lệnh mới của Pha 2), `\GeoAngle`, `\GeoDistance` |
| `imo_YYYY_figure.tex` | hình TikZ; tọa độ và bán kính đọc từ đối tượng bằng `\GeoNum` |

Trong tài liệu: mục kiểm chứng (mục 3, hoặc trang 4 với 2016-2026) được viết lại để mọi con số (khoảng cách, góc, sai số, PASS/FAIL) **được tính trong tài liệu**; cuối tài liệu là mục "Đánh giá kỹ thuật" mới, đo trên 2.2.0, thay cho các trang cũ (phát biểu sai về IEEE-754, các "thiếu sót" đã có lệnh, bảng 8 năm với số bài và số trang sai). Cả 18 tài liệu hiện có **7 trang** và 0 lỗi (pdflatex).

Số điểm nhập từ đề thay đổi theo bài: 2009-2010-2011, 2016-2023 chỉ nhập bán kính, góc cực hoặc tham số; 2023-2026 trước đây **không gọi lệnh FastGeo nào**.

## 2. Kiểm chứng (độc lập với gói)

- `qa/imo_oracle.py`: dựng lại từng hình bằng Python thuần (công thức riêng, không sao chép tọa độ). `qa/cases_imo.py`: 18 ca (`imo/imo_YYYY_construct`), mỗi ca so mọi điểm và đại lượng với oracle tới 1e-9 và đòi các `\GeoAssert` cho PASS: **777 kiểm tra**.
- `qa/imo_prose_check.py` (nằm trong `qa.py run`): so **101** tọa độ gõ trong lời văn với oracle (dung sai theo số chữ số gõ); các số sau `\approx` phải là một khoảng cách hoặc đại lượng của hình.
- Các oracle được viết **trước** khi so với tọa độ gõ tay cũ; trong mọi bài đại lượng tính lại khớp tọa độ cũ (tới 6 chữ số), trừ các điểm sau ghi trong mục 3.
- 18 tài liệu đã được ghi vào golden (`qa/golden.py record`); `check` cho "IDENTICAL".

| Cổng | Kết quả |
|---|---|
| `qa/qa.py run` pdflatex / xelatex / lualatex | **2437 PASS** (1660 trước + 777), 0 FAIL |
| golden (94 tài liệu) | IDENTICAL; 74 tài liệu cũ không đổi |
| l3build, matrix 51/51, acceptance 0 FAIL, 3 lint, coverage, release_diff 52/55 | không đổi / đạt |

## 3. Phát hiện khi làm

- **Dữ kiện ẩn trong tọa độ cũ**: nhiều bài có tham số không ghi trong đề tài liệu (góc 25° ở 2022; 18°, 36°, 15°... ở 2020; tỉ lệ 0,45/0,55/0,4 ở 2019; AD = AC/2 ở 2018; bán kính 4,5; tung độ 1,2 ở 2026...). Tôi suy ra chúng bằng số từ tọa độ cũ rồi ghi thành dữ kiện nhập; các giá trị này là **suy luận của tôi**, được xác nhận vì dựng lại tái tạo đúng cả các điểm dẫn xuất.
- **Hình gõ số**: các hình 2012-2016 vẽ bằng tọa độ gõ trực tiếp; một công cụ thay thế (`figconv`) đổi mọi cặp trùng với một điểm của hình thành `\GeoNum{P.x}`. Còn lại một số đầu mút đường kéo dài và các điểm phụ trợ (vài dòng mỗi hình) vẫn gõ tay.
- Thứ tự hai nghiệm của `type=circle-circle-intersect` không được tài liệu hóa (ở 2015 nghiệm thứ nhất là `G`); phải chọn bằng `filter=near-point`. Đã ghi trong tài liệu 2015.
- Một ví dụ cho thấy bẫy: khi dựng lại 2023 tôi đọc nhầm ω là (ADL); kết luận không đúng, oracle phát hiện ngay; đúng là (BDL), như tài liệu cũ.

## 4. Giới hạn và điều chưa làm

- **IMO 2026 (K, L)**: đề cho K, L thỏa hệ ba điều kiện góc phi tuyến; gói không giải được. K, L được **nhập** (hoành độ ±1,640216 tìm ngoài TeX, đúng tới 2·10⁻⁵ độ); kết luận OM = ON đúng nhờ đối xứng nên kiểm tra yếu hơn bài toán tổng quát. Đã ghi trong tài liệu.
- Một số điều kiện hình thức (tam giác nhọn, tứ giác lồi, thứ tự điểm trên cung) không được kiểm tra bằng lệnh; từng bài ghi rõ trong mục giới hạn.
- Các số trong lời văn vẫn là chữ gõ tay (được kiểm tra, không được tính).
- Chỉ biên dịch 18 tài liệu bằng pdflatex (golden dùng pdflatex); xelatex/lualatex cho tài liệu chưa thử (các ca `imo_*_construct` chạy trên cả 3 engine).
- Lệnh `\GeoOrthocenter`, `\GeoAngleBisector` (2013, 2020, 2025) dùng trong thân tài liệu (không phải preamble).
- Mục 7.1.5 của EVAL (đồng bộ số bài/số trang): các bảng sai được loại bỏ cùng các trang cuối cũ; `limitations_evaluation.md` của 18 thư mục được viết lại (`genlim`, đối chiếu với EVAL-EXAMPLE-03 và các pha 1-5).
- B10 (chu vi) và E1 vẫn chưa làm (xem kế hoạch).
