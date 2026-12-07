# Báo cáo thực hiện Pha 9: Tài liệu và độ phủ (10/11/2026)

Kế hoạch: mục "Pha 9" của [`fix_evaluation_03_backend_strengths_weaknesses.md`](fix_evaluation_03_backend_strengths_weaknesses.md).
Số liệu do tôi chạy lại ở cuối pha; chưa commit.

## 1. Kết quả tóm tắt

| Chỉ số | Trước Pha 9 (commit `d8ea07a`) | Sau Pha 9 |
|---|---|---|
| Lệnh `\Geo...` được định nghĩa (đếm bằng `tools/coverage.py`) | 110 | 110 |
| Có trong sổ tay | 22 | **110** (Phần IV mới, sinh tự động) |
| Có kiểm thử | 58 | **110** |
| Kiểm tra số học (3 engine) | 1064 PASS, 4 XFAIL | **1265 PASS, 4 XFAIL, 0 FAIL**, giống hệt trên pdflatex, xelatex, lualatex |
| Golden | 60 tài liệu giống hệt | **74 tài liệu** (14 ví dụ nhỏ mới), giống hệt và xác định (hai lần ghi giống nhau) |
| `l3build check` | 11 kiểm thử | 11 kiểm thử xanh |
| Biên dịch sổ tay | **80 lỗi PGF `nan`** | **0 lỗi, 0 cảnh báo** (xelatex 88 s, lualatex 185 s; 124 trang) |
| Hiệu năng (A/B xen kẽ B4 N200) | | tỉ số 1,018 (0,996 .. 1,024): trong nhiễu đo |

(Kế hoạch ghi 103 lệnh và 83 vắng; bộ đếm của tôi tìm được 110 tên và 88 vắng sổ tay, vì đếm cả vỏ bọc định nghĩa gián tiếp.)

## 2. Từng tác vụ

| Tác vụ | Trạng thái | Ghi chú |
|---|---|---|
| **9.1** Bảng độ phủ | **Xong** | `tools/coverage.py` (`--write` sinh `docs/coverage.md`, `--check` thoát 1 nếu thiếu); `qa.py run` gọi nó. Ba cột: sổ tay, kiểm thử, ví dụ. Cột "ví dụ dùng trong tài liệu" là thông tin: 35/110 |
| **9.2** Tài liệu 88 lệnh | **Xong, một ngôn ngữ** | Phần IV của sổ tay (`reference-commands.tex`, sinh bởi `tools/make_reference.py` từ `tools/reference_data.py` và các ví dụ nhỏ). Mỗi lệnh: cú pháp, quy ước toán học, trường đầu ra, giới hạn đã biết, kèm ví dụ chạy được. **Chỉ viết bằng tiếng Anh** (kèm một đoạn tóm tắt tiếng Việt); Phần III (tiếng Việt) chưa được mở rộng |
| **9.3** Trang giới hạn | **Xong** | Mục "Limits and cautions" (độ chính xác đo được, dung sai, giá trị không xác định và điểm vô cực, bẫy `^` với `\GeoVal`, quy ước dễ nhầm, bộ nhớ, in số). Mọi con số lấy từ tài liệu đo (`docs/accuracy.md`, `docs/thresholds.md`, `docs/performance.md`) |
| **9.4** Ví dụ nhỏ | **Xong** | `examples/mini/01..14` (≤ 30 dòng mã; khối `% expect:` là giá trị do `qa/mini_oracle.py` tính độc lập bằng Python, kèm các phép khẳng định nội bộ: Terquem đồng quy, tiếp xúc của đường tròn ex-mixtilinear, các điểm Pascal/Desargues/Monge thẳng hàng, bốn đường tròn Miquel đồng điểm). 170 kiểm tra; 2 ví dụ vẽ (`09`, `10`) chỉ kiểm tra biên dịch sạch và ảnh golden |
| **9.5** Ví dụ cảnh báo | **Xong** | Xem 3 |

## 3. Điều tra 9.5 và các lỗi tìm thấy khi viết tài liệu

Viết tài liệu buộc tôi chạy từng lệnh; kết quả là **bảy lỗi thật**, đều đã có kiểm thử (viết trước, thấy đỏ rồi mới sửa):

1. **`\GeoVal{R\i.x}` cho `nan` từ Pha 2** (tôi gây ra): tên đối tượng chứa macro (vòng lặp `\foreach`) không còn đọc được vì `\tl_trim_spaces:n` không khai triển `\i`. Đây là nguyên nhân của **80 lỗi PGF** khi biên dịch sổ tay (ví dụ "sinh 10 điểm ngẫu nhiên"). Sửa: `\tl_trim_spaces:e` trong `\GeoVal`, `\GeoValP`, `\GeoNum`. Test `d37` (đỏ trên bản Pha 7: `nan`). Các cách dùng khác trong vòng lặp (`\GeoPoint`, `\GeoLine`, `\GeoDistance`, `\GeoSolve`, `\GeoExportTikZ`...) tôi đã thử, đều chạy.
2. **`\GeoAutoClip` treo vô hạn** khi không có danh sách điểm theo sau, và **bỏ qua khóa `[padding=..]`** khi có: truyền *tên* biến tạm thay vì nội dung của nó. Sửa; test `d35` (bản cũ: treo).
3. **Ví dụ Feuerbach in sai hình**: `T_med_A` và `T_ort_A` không tồn tại (tên đúng `T_midA`, `T_footA`); 6 điểm bị xuất thành (0,0), nên tam giác trung bình, tam giác trực tâm và các nhãn dồn vào gốc. ĐG-03 #13 chưa kiểm tra ảnh; bây giờ đã kiểm: **ảnh có lỗi thật**. Sửa ví dụ; golden ghi lại.
4. `\GeoTangentLength` từ điểm **trong** đường tròn trả `0` → nay `nan` + 1 cảnh báo.
5. Cực của đường thẳng đi qua **tâm** trả `(inf, -inf)` → nay `nan` + cảnh báo.
6. Tâm đồng dạng của hai đoạn chỉ **tịnh tiến** trả gốc tọa độ `(0,0)` → nay `nan` + cảnh báo. Test `d36`.
7. 19 ví dụ nạp `\usepackage{../../fastgeo}` (kế hoạch nói 2): đổi thành `\usepackage{fastgeo}`; `examples/README.md` hướng dẫn `TEXINPUTS`; harness golden vẫn chạy như cũ.

## 4. Những điều chưa làm hoặc chưa chắc (trung thực)

1. Phần IV chỉ có tiếng Anh. Phần III (tiếng Việt) vẫn không có 88 lệnh này.
2. Các ví dụ *demo* trong Phần II/III của sổ tay (`fastgeodemo`) giờ biên dịch không lỗi, nhưng **giá trị số của chúng không được kiểm** (chỉ kiểm không lỗi/không cảnh báo). Chỉ ví dụ nhỏ có giá trị mong đợi. Mô tả toán học trong Phần IV là của tôi, đối chiếu với mã và với bộ oracle độc lập; các câu về trường hợp suy biến (điểm vô cực $10^{12}$, `nan`) tôi đã chạy thử từng câu, trừ hai câu rút từ đọc mã: bộ phận golden-section của `\GeoOptimize` và quy tắc vẽ của `\GeoAutoLabel` (mô tả ngắn, chưa kiểm số).
3. Sổ tay **chỉ biên dịch được bằng xelatex hoặc lualatex**: với pdflatex có 465 lỗi (494 trên bản cũ) do ký tự UTF-8 tiếng Việt trong `lstlisting`; đây là tình trạng có từ trước. Ca QA `manual/fastgeo-manual` chậm (88–185 s), chạy bằng `python qa/qa.py run -k manual/ --slow --engine xelatex`.
4. Các hàm trùng lặp không tới được (`__fastgeo_solve_spiral_center_pt:` và vài nhánh `str_case` bị che) vẫn nằm trong mã; tôi chỉ sửa nhánh đang dùng. Đưa vào `docs/cleanup-candidates.md` khi dọn.
5. Bộ đếm độ phủ coi một lệnh là "có kiểm thử" nếu tên của nó xuất hiện trong tệp kiểm thử/ví dụ nhỏ; không chứng minh rằng mọi khóa của lệnh đều được dùng.
6. `\GeoSimsonLine` với điểm không thuộc đường tròn ngoại tiếp vẫn trả một đường thẳng "không có nghĩa" (ghi trong sổ tay); không đổi thành `nan`.
7. Phần mới của `docs/thresholds.md`: hai ngưỡng tương đối mới viết ở Pha 9 (tiếp tuyến, cực); phân loại "fixed in phase 3" của bảng là nhãn gần đúng.
