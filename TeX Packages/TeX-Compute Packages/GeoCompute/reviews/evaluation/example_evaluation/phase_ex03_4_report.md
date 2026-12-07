# Báo Cáo Pha 4 (kế hoạch `FIX-EVAL-EXAMPLE-03`): Hạ Tầng Preamble và Nhiễu Số (C1, N8)

Kế hoạch: `fix_example_evaluation_03.md`, mục 8 (Pha 4). Mã: `src/fastgeo-point.code.tex`, `src/fastgeo-core.code.tex`.

## 1. C1 — lệnh vỏ bọc không dùng được ở preamble

**Điều tra (bước 4.1).** Tám lệnh (`\GeoMidpoint`, `\GeoPointReflect`, `\GeoPerpendicularLineFromPoints`, `\GeoCircumcenterFromPoints`, `\GeoOrthocenter`, `\GeoAngleBisector`, `\GeoAngleBisectorEx`, `\GeoIncenterAndContacts`) được đăng ký ở hook `begindocument` **kèm điều kiện `\cs_if_exist:NF`**. Lý do kỹ thuật có thật: các preamble VMO tự định nghĩa chúng bằng `\NewDocumentCommand` (vd. `vmo_2009_geometry_v2.0.tex` dòng 119); nếu gói định nghĩa trước, `\NewDocumentCommand` báo lỗi "already defined". Vì vậy phương án **4.2a (đăng ký ngay khi nạp gói) bị loại**: nó làm hỏng các tài liệu đó.

**Quyết định (4.2b, biến thể).** Giữ mặc định, thêm khóa `\GeoSetup{preamble-commands=true}` đăng ký ngay (vẫn có điều kiện `cs_if_exist`, nên không đè lệnh người dùng đã định nghĩa trước khóa). Ghi rõ trong tham chiếu và `UPGRADING.md`. **Không làm được**: thông báo rõ ràng khi gọi sớm mà chưa bật khóa, vì với một lệnh *chưa định nghĩa* TeX báo "Undefined control sequence" trước khi gói can thiệp được; đây là khác biệt so với 4.2b trong kế hoạch.

Kiểm thử: `d46a_preamble_own` (tài liệu tự định nghĩa lệnh trong preamble vẫn chạy, dùng bản của nó, 0 lỗi 0 cảnh báo; đây là ca hồi quy bảo vệ lựa chọn trên), `d46b_preamble_commands` (với khóa, `\GeoMidpoint`/`\GeoOrthocenter` dùng được ngay ở preamble; giá trị trực tâm so với oracle; bật khóa lần hai không đổi gì).

## 2. N8 — nhiễu số ở giao điểm

**Đo (trước khi sửa).** Tôi dựng 40 dây cung ngẫu nhiên (bán kính 0,01 đến 100, hai đầu mút trên đường tròn tính bằng Python), cho `\GeoSolve{type=line-circle-intersect}` giải lại, so với hai điểm gốc: sai số lớn nhất **5,8·10⁻¹⁵ so với bán kính** (điển hình 10⁻¹⁶). **Tôi không tái hiện được con số 9,4·10⁻¹⁴ của EVAL-EXAMPLE-03**; cấu hình gốc của nó không được ghi nên không biết do gần tiếp xúc, do tọa độ gõ 6 chữ số, hay cấu hình khác. Nhiễu là làm tròn 16 chữ số, đúng như ca `d47` thấy: `1e-15` ở hình cỡ 5, `1e-12` ở cỡ 5000, `1e-18` ở cỡ 0,005.

**Sửa (4.3).** `\__fastgeo_snap_zero:Nn`: tọa độ nhỏ hơn 10⁻¹³ lần kích thước hình (lớn nhất của các tọa độ tâm và bán kính liên quan) thành `0`, áp cho giao đường–đường tròn và hai đường tròn (kéo theo mọi lệnh dựa vào chúng, gồm `\GeoSolve` ở Pha 3). Ngưỡng tương đối, nhưng đây vẫn là **một hằng số mới (10⁻¹³)**: lớn hơn nhiễu đã đo ~17 lần, nhỏ hơn mọi giá trị thật có nghĩa. Khóa `\GeoSetup{snap-zero=}` (mặc định true), `compat=2.1|2.2` đặt false.

Kiểm thử `d47_snap_zero`: ở kích thước 1, 1000, 0,001 tọa độ `x` của giao điểm là chữ `0` chính xác (trước: `1e-15`, `1e-12`, `1e-18`); một tọa độ thật `1e-9` giữ nguyên; hai đường tròn cắt nhau trên trục cho `x = 0`; `compat=2.2` cho lại `1e-15`.

## 3. Cổng

| Cổng | Kết quả |
|---|---|
| `qa/qa.py run` pdflatex / xelatex / lualatex | **1635 PASS**, 0 FAIL/XFAIL/XPASS (1610 + 25) |
| golden (74 tài liệu cũ) | không đổi |
| `qa/release_diff.py` so với gói gốc | 52/55 giống hệt (3 khác có chủ ý, như trước) |
| l3build, matrix 51/51, acceptance 0 FAIL, 3 lint, coverage | đạt |
| Sổ tay xelatex | 0 lỗi; 27 Overfull (như sau Pha 3) |

## 4. Giới hạn và điều chưa kiểm chứng

- Ngưỡng 10⁻¹³ dựa trên **40 mẫu** của một loại cấu hình (dây cung có hai đầu mút trên đường tròn). Cấu hình gần tiếp xúc có nhiễu lớn hơn nhiều (căn của hiệu gần 0); ở đó giá trị không bị snap (vẫn là số khác 0 nhỏ), tức giới hạn N8 chưa hết cho trường hợp đó.
- Chỉ giao đường–đường tròn và đường tròn–đường tròn được snap; các lệnh khác (giao hai đường thẳng, trực tâm, ...) không đổi.
- Không có thông báo khi gọi lệnh vỏ bọc ở preamble mà chưa bật khóa (xem mục 1).
- `docs/fastgeo-api-reference.md`, `COMMANDS.md` vẫn chưa cập nhật. N11 (`\GeoIf...`) vẫn chưa sửa.
- `UPGRADING.md` nay đã ghi cả thay đổi `reflect line=` của Pha 3.
