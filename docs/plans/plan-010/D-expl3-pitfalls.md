# Plan 010 · Phụ lục D: Lỗi expl3 hay gặp và cách sửa

Đọc mục này khi một test hỏng mà không rõ vì sao. Mỗi dòng: **triệu chứng** trong log hay báo cáo CI → **nguyên nhân** → **cách sửa**. Các mục có dấu ★ là lỗi đã thật sự gặp trong dự án này (bước 4, plan-008).

## D1 · Tên và khai báo

| Triệu chứng | Nguyên nhân | Sửa |
| :--- | :--- | :--- |
| `The variable \l_..._tl has not been declared` | Dùng biến chưa `\tl_new:N` (test bật `check-declarations`) | Khai ở đầu tệp, ngoài mọi hàm |
| ★ `Undefined control sequence \l_..._value` (tên bị cắt ở chữ số) | Tên biến có chữ số: `\l_value3_tl` | Bỏ chữ số: `\l_value_c_tl` |
| `Control sequence ... already defined` | Hai tệp cùng định nghĩa một hàm, hoặc hai driver cùng định nghĩa | Đổi tên theo đối tượng: `\@@_<o>_...` |
| `Variant form ... already defined` | Hai chỗ cùng `\cs_generate_variant:Nn` một biến thể | Chỉ lõi sinh biến thể cho hàm lõi; trong gói, sinh biến thể ở `<name>-common.dtx` |
| `\@@_...` hiện nguyên trong log | Thiếu dòng `%<@@=<name>>` sau `%<*code>` | Thêm dòng đó |

## D2 · Mở rộng

| Triệu chứng | Nguyên nhân | Sửa |
| :--- | :--- | :--- |
| Giá trị lưu ra là `\l_@@_x_tl` thay vì số | Truyền biến vào đối số `n` | Dùng biến thể `V`: `\tc_object_put:nV { f } \l_@@_x_tl` |
| `Missing number` trong `\int_eval:n` | Đối số là `{p}{q}` (phân số), không phải số | Dùng hàm `tc_rat_*`; đổi ra số bằng `\tc_value_decimal:nnn` |
| Kết quả `\tc_rat_add:nn` sai hoàn toàn | Đối số không ở dạng `{p}{q}` đã tối giản | Chuẩn hóa trước bằng `\tc_rat_norm:nn`; giá trị đọc từ khóa `rat` đã chuẩn |
| `\tl_set:Ne` treo hoặc lỗi lạ | Gọi hàm `protected` trong `e` | Gán vào biến trước bằng hàm `protected`, rồi mới dùng biến |
| `\prop_item:Nn` trả rỗng | Khóa của `prop` khác chuỗi (catcode) | Đọc khóa bằng `\tl_to_str:n` khi ghi và khi đọc |

## D3 · Đầu vào người dùng

| Triệu chứng | Nguyên nhân | Sửa |
| :--- | :--- | :--- |
| ★ Tách danh sách sai khi nạp `babel` tiếng Pháp | `;` và `:` là ký tự hoạt động | Lõi đọc mọi đầu vào bằng `\tl_to_str:n` (B8); gói không tự tách chuỗi người dùng |
| ★ `\tl_replace_all` không thay ký tự hoạt động | Thay qua mở rộng `e` không thấy ký tự hoạt động | Như trên: chuỗi hóa trước |
| Khóa trơn `replace` không có tác dụng | Khóa kiểu `bool` viết trơn là `true` chỉ khi khai kiểu `bool` | Kiểm `keys.toml` |
| `2m x` không được nhận | Nhân ngầm giữa hai chữ là ngữ pháp của lõi (design-001 mục 8.3) | Không sửa trong gói; báo điều phối nếu thật cần |

## D4 · Test và `.tlg`

| Triệu chứng | Nguyên nhân | Sửa |
| :--- | :--- | :--- |
| ★ Dòng `.tlg` bắt đầu bằng `!` (luật T10) | Test gây lỗi thật | `\<P>Setup{ on-error = warning }` trong `TEST`, và `\msg_redirect_class:nn { warning } { info }` ở phần mở đầu |
| ★ `\ExplSyntaxOn` trong `\TEST{...}` không có tác dụng | Catcode không đổi được bên trong đối số | Định nghĩa hàm trợ giúp ở phần mở đầu, gọi chúng trong `TEST` |
| ★ `.tlg` khớp ở pdfTeX, hỏng ở XeTeX, LuaTeX | Log có ký tự không phải ASCII (thông báo tiếng Việt) | Test chạy `locale = en`; nếu bắt buộc tiếng Việt thì `[bless xetex ...]`, `[bless luatex ...]` để có `.tlg` riêng |
| Log có dòng `LaTeX Font Info: ... loaded for size` | Lần đầu dùng một cỡ phông toán trong test | Bình thường; `.tlg` chứa chúng. Không xóa tay |
| ★ Luật T2 báo thiếu thông báo dù test có gây ra | Tên thông báo không có trong văn bản test | Thêm vào dòng `messages raised here:` |
| ★ Luật A1 báo tên lệnh người dùng trong chữ thông báo | Chữ thông báo viết `\ProbDefineUrn` | Viết trong nháy, không có `\`: `'ProbDefineUrn'` |
| `l3build` báo test thiếu `.tlg` | Test mới | `[bless pdftex <Gói> <test>]` (plan-010 mục 0.4) |

## D5 · Vẽ

| Triệu chứng | Nguyên nhân | Sửa |
| :--- | :--- | :--- |
| `driver-missing` trong test vẽ | Test nạp gói không có `[draw]` | `\usepackage[draw]{<name>}` |
| ★ Theme không đổi được một màu | Màu viết cứng trong driver | Gọi hàm `\tc_draw_*` với vai trò; luật H1 bắt |
| Hình bị cắt, điểm ở ngoài | Cửa sổ `\tc_draw_begin:n` tính sai | Tính min và max trên mọi điểm, cộng lề 1 đơn vị |
| ★ Ảnh không được kiểm trên CI | Thiếu `pdftoppm` bị bỏ qua âm thầm | Đã sửa: `images.py` báo lỗi khi thiếu (C5) |

## D6 · Tốc độ

| Triệu chứng | Nguyên nhân | Sửa |
| :--- | :--- | :--- |
| Một bài chạy hàng chục giây | `\fp_` trong vòng lặp lớn, hoặc `bigint` với số quá lớn | Dùng `tccore-eval` (có Lua); đặt `limits` (P8) |
| Chậm dần theo số phần tử | Nối dần vào `tl`/`seq` trong vòng lặp lồng (P9) | Dùng `prop` hoặc `intarray` |
| Job `perf` đỏ sau một sửa nhỏ | Hồi quy > 10% | Xem bài nào chậm trong báo cáo; hoàn lại hoặc đo lại hai cách |
