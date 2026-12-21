# Plan 005: Chốt bước 4 của plan-003 (`LinAlgCompute` qua đủ G1–G7)

> Ngày: 2026-12-20. Trạng thái: **đã hoàn thành (2026-12-21)**. Nhánh `style/p0-freeze`, sau plan-004 (đợt 4a–4g).
>
> **Cập nhật 2026-12-21: thư viện chỉ còn driver `draw`.** Driver `explain` (bảng, lời giải, đề thi) và mọi nội dung liên quan đã bị gỡ theo quyết định của người dùng; các chỗ nhắc `explain` bên dưới là lịch sử hoặc đã được đính chính tại chỗ.

## 1. Hiện trạng

| Cổng | Đã có | Còn thiếu |
| :--- | :--- | :--- |
| G1 | Oracle Python đạt; 606 ca khớp gói cũ | Không |
| G2, G3 | Đo ở plan-004, mục 6 | Không |
| G4 | `tools/bench.py`, job `perf` | Chưa đo lần nào: job chỉ chạy khi có pull request, và `main` chưa có thư viện nên không có mốc để so |
| G5 | 22 lệnh, mọi khóa và 19 thông báo đều xuất hiện trong test; lệnh có tài liệu (rà tự động, ở mức "có mặt") | Đầu vào biên, đảo thứ tự khóa (K2, T2); tương thích `beamer`, `babel`, `hyperref`, ô bảng (T6) |
| G6 | Actions xanh, 0 cảnh báo | Không |
| G7 | Vai trò, bộ vẽ thay thế, hook | Có chỗ gán cứng; chưa có test chứng minh (T9); chưa so ảnh (T7) |

Chỗ gán cứng đã thấy, mà `check.py` (luật H1) không bắt:

| Tệp | Chỗ |
| :--- | :--- |
| `fastlinalg-draw.dtx` | nhãn ép `text = tcInk`, đè lên vai trò `label`; bề rộng hình cố định 7 cm |
| `fastlinalg-draw-figures.dtx` | `circle [ radius = 1.5pt ]`, không dùng token `mark.size` |
| `fastlinalg-explain.dtx` | bảng màu theo vai trò viết trong driver (`tcPrimary`, `tcAccent`, `tcInk`) |
| theme nền tối | hình và lời giải không tô nền `tcCanvas` |

## 2. Các đợt

Mỗi đợt kết thúc bằng push và Actions xanh.

### 4h. Hồi quy tốc độ (G4)

1. `LinAlgCompute/bench/`: `load.tex` không tùy chọn (đúng định nghĩa G2), thêm `load-drivers.tex` và `solve.tex` (bộ đầu vào cố định cho sáu loại bài).
2. Job `perf` chạy cả khi push: so với commit trước (`github.event.before`), thêm `workflow_dispatch`. Xét cả `drivers/`, không chỉ `src/`.
3. `bench.py`: giới hạn G2 chỉ áp cho bài `load`.

**Xong khi:** job `perf` chạy thật trên Actions, và một lần thử với mốc hạ thấp làm nó báo đỏ.

**Kết quả** (lượt chạy 50648174484, commit `c94a026`): đạt. Thay cho một lần thử tay, mỗi lượt `perf` tự kiểm rằng mốc hạ một nửa thì G4 báo đỏ.

| Bài | Giây | Tỉ số | Mốc |
| :--- | ---: | ---: | ---: |
| `LinAlgCompute/solve` | 1,637 | 3,97 | 4,08 |
| `LinAlgCompute/load-drivers` | 0,176 | 0,43 | 0,45 |
| `LinAlgCompute/load` | 0,027 | 0,07 | 0,07 |

Giới hạn: chỉ bài trên 0,2 giây mới đủ lớn để bắt hồi quy 10% (ngưỡng nhiễu 0,05 giây), hiện là `solve`.

### 4i. Theme (G7)

1. Sửa bốn chỗ gán cứng ở mục 1: cỡ chấm và bề rộng hình lấy từ token, màu chữ theo vai trò, màu lời giải khai trong theme, theme nền tối tô nền.
2. `check.py`: H1 bắt thêm tên màu `tc*`, `radius =` và kích thước viết số trong driver.
3. Test T9: một theme thử đổi mọi token và vai trò của `fastlinalg`; mỗi vai trò có một test cho bộ vẽ thay thế và hook.
4. So ảnh (T7): dựng ảnh chuẩn cho hình và lời giải bằng `pdftoppm`, chạy trên Actions.

**Xong khi:** mọi vai trò đổi được bằng theme mà không sửa thư viện, và test ảnh đỏ khi đổi màu một vai trò.

**Kết quả** (lượt chạy 50688062803, commit `a82dc87`): xong các mục 1–3, mục 4 để lại.

- Bốn chỗ gán cứng đã chuyển sang theme: token mới `mark.radius`, `layout.figure`, `palette.text/title/result/table-header/highlight`, vai trò mới `background` (hình được tô nền `tcCanvas`).
- `check.py` luật H1 bắt thêm tên màu `tc*`, `radius = <số>` và kích thước viết số.
- Test `draw-theme-01`: một theme đổi mọi token mới; hình ra đúng bán kính, có nền.
- **Chưa làm:** so ảnh (T7), và lời giải (`explain`) chưa tô nền trong theme tối. Hai việc này chuyển sang đợt 4j.

### 4j. Độ phủ và tương thích (G5, T6)

1. Test đầu vào biên và đảo thứ tự khóa cho 22 lệnh.
2. Test `beamer` (cả `draw` và `explain`), `babel` tiếng Việt, `hyperref`, lệnh đặt trong ô bảng.
3. Test thông báo tiếng Việt (`locale = vi`).

**Xong khi:** các test trên đạt với ba engine.

**Kết quả** (lượt chạy 50692630529, commit `2063d91`): đạt ba engine, hai bản TeX Live.

- Test mới: `order-01` (đảo thứ tự khóa của 10 lệnh), `compat-article-01` (babel, hyperref, ô bảng, dấu `;` hoạt động), `compat-beamer-01` (hai khung), `locale-01` (thông báo tiếng Việt, log riêng từng engine).
- **Lỗi thật tìm được:** `\LPDefineMatrix` và `\tc_parse_point:nN` từ chối ma trận và điểm khi `;` là ký tự hoạt động (babel tiếng Pháp). Đã sửa trong `fastlinalg-store.dtx` và `tccore-parse.dtx`.
- **Làm nốt** (lượt chạy 50697084114, commit `42f1f6b`, xanh cả hai bản TeX Live):
  - `edge-01`: đầu vào thiếu, rỗng, sai loại, id lạ, khóa lạ cho mọi lệnh định nghĩa, giải, bảng, giải thích và vẽ; mọi lỗi được báo bằng thông báo, không có lỗi TeX.
  - `compat-vietnamese-01`: `babel` (pdfTeX) và `polyglossia` (XeTeX, LuaTeX), kèm `hyperref`.
  - Nền cho lời giải: token `layout.explain-fill` và `palette.canvas`; theme `chalkboard-edu` bật. Test trong `draw-theme-01`.
  - So ảnh (T7, T9): `tools/images.py` dựng ảnh bằng `pdftoppm` trên Actions, kiểm hình không trống, dựng hai lần giống nhau, đổi theme thì ảnh đổi và nền tối có đúng màu canvas. Dùng kiểm tra tương đối, không lưu ảnh chuẩn, nên không lệch giữa các bản TeX Live. Không chạy được trên máy này (thiếu `pdftoppm`), chỉ chạy ở bước `cài sạch` trên Actions.
  - Lần chạy đầu cho thấy kiểm tra ảnh bị bỏ qua âm thầm trên Actions vì thiếu `pdftoppm`; nay thiếu là lỗi.
- Giới hạn còn lại: `\LPSolveReaction{reaction={Xx -> Yy}}` (nguyên tố không tồn tại) không báo gì; chưa thử `polyglossia` với tiếng Pháp.
- Bài học: `\tl_replace_all` không thay được ký tự hoạt động qua mở rộng `e`; dùng `\tl_to_str:N`.

### 4k. Tính năng thiếu và đóng bước

1. Làm các tính năng được chọn ở mục 3.
2. Chạy lại `compare_legacy.py`, đo G2–G4.
3. Ghi kết quả từng cổng vào plan-003; ghi các vấp váp mới vào mục 12.1.

**Kết quả** (commit `bd4cfaa`; lượt chạy kiểm tra 50700032982 và lượt đo 50700818998): bước 4 đóng.

| Cổng | Kết quả |
| :--- | :--- |
| G1 | 606 ca khớp gói cũ, không sai khác (chạy lại trên Actions sau mọi thay đổi) |
| G2 | nạp 0,035 giây (cũ 0,048); kèm `explain` 0,069, kèm `draw` 0,181 |
| G3 | giải nhanh hơn gói cũ 5,0 đến 26,7 lần (hệ 5,0; tham số 8,2; ma trận 7,3; miền 5,7; tối ưu 5,5 trở lên) |
| G4 | job `perf` chạy mỗi lần push, tự kiểm biết báo đỏ |
| G5 | 22 lệnh, đầu vào biên, đảo khóa, `beamer`, `babel`, `polyglossia`, `hyperref`, ô bảng, tiếng Việt |
| G6 | 0 cảnh báo, 2 bản TeX Live, 3 engine |
| G7 | mọi giá trị hình thức qua token và vai trò; test theme và so ảnh |

Tính năng thêm ở 4k: đỉnh không thuộc miền vẽ chấm rỗng (vai trò `vertex`); điểm thử của `\LPSolvePoint` được vẽ cùng hình (vai trò `point.test`, có tên). Ba tính năng còn lại để trước bước 7, đã ghi vào plan-003 mục 11.

Sửa lại ghi chú ở 4j: `\LPSolveReaction{reaction={Xx -> Yy}}` không phải lỗi im lặng, vì ký hiệu nguyên tố không được kiểm tra và phương trình chỉ không cân bằng được.

## 3. Cần quyết định: tính năng gói cũ có, gói mới chưa có

| Tính năng | Đề xuất | Lý do |
| :--- | :--- | :--- |
| Chấm rỗng cho đỉnh bị loại | Làm ở 4k | Hình hiện tại vẽ sai nghĩa toán học |
| Vẽ điểm thử | Làm ở 4k | Dùng trong lời giải phổ thông |
| Vẽ từng bước trong `beamer` | Để sau, trước bước 7 | Đã có `\LPDrawStep{step = k}` để tự ghép |
| Chiếu đỉnh lên trục | Để sau, trước bước 7 | Chỉ là trang trí |
| Hướng của miền không bị chặn | Để sau, trước bước 7 | Chưa có nơi nào dùng |

Mục "để sau" được ghi vào plan-003 mục 11 như điều kiện xóa gói cũ.

## 4. Rủi ro

| Rủi ro | Giảm thiểu |
| :--- | :--- |
| Máy CI dao động làm G4 báo nhầm | Đo hai commit trên cùng máy, trung vị; giữ ngưỡng 10% và 0,05 giây |
| So ảnh lệch giữa TeX Live 2025 và latest | Chỉ so ảnh trên một bản, bằng pdfTeX |
| Sửa lõi theme làm đổi hình các gói sau | Sửa bây giờ, trước khi có gói thứ hai; chạy test mọi gói |

## 5. Ngoài phạm vi

Bước 5 (bảy gói còn lại), xóa gói cũ, trỏ `sync-packages.mjs` và TeX Editor sang thư viện mới.
