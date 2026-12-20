# Design 018: Lõi số dùng chung cho các gói `*Compute`

> Ngày: 2026-12-19. Trạng thái: **đề xuất**, chưa triển khai. Nguồn: review-010, mục P3.
> Số liệu lấy bằng `tools/numcheck.py` trên TeX Live 2026. Chưa đo tốc độ.

## 1. Hiện trạng

7 gói tự cài đặt phân số; `StatCompute` và `GeoCompute` không có kernel phân số.

| Gói | Số nguyên | Biểu diễn phân số | Gọi trong ngữ cảnh mở rộng được |
| :--- | :--- | :--- | :---: |
| Func | `\int` (32 bit) | `{p}{q}` | Có |
| Trig | `\int` (32 bit) cho phân số; có `bigint` riêng nhưng phép cộng phân số không dùng | `{p}{q}` | Không |
| Graph | Số lớn, chuỗi thập phân | chuỗi `p/q` | Có |
| LinAlg | Số lớn, chuỗi thập phân | `{p}{q}` | Không |
| Prob | Số lớn, chuỗi thập phân; có nhánh Lua | `{p}{q}` | Không |
| Seq | Số lớn, dạng `{dấu}{khối}` | cặp số lớn | Không |
| Set | Số lớn | `{p}{q}` | Không |

### 1.1 Kết quả đối chiếu chéo

9 ca giống nhau cho mỗi gói, `pdflatex` và `lualatex` cho cùng kết quả.

| Gói | Đúng | Ca hỏng |
| :--- | ---: | :--- |
| Graph, LinAlg, Prob, Seq, Set | 9/9 | |
| Func, Trig | 5/9 | Mẫu hoặc tử vượt 32 bit, số 30 và 40 chữ số |

Ở cả bốn ca hỏng, TeX báo lỗi (không sai âm thầm), rồi trả về giá trị vô nghĩa như `0`, `1/0`. Ví dụ tối thiểu: `1/99991 + 1/99989`. Phép đo gọi thẳng kernel; chưa kiểm tra lệnh công khai nào chạm tới giới hạn này.

## 2. Quyết định đề xuất

### 2.1 Hình thức: gói riêng `NumCompute` (`fastnum`)

| Phương án | Ưu | Nhược |
| :--- | :--- | :--- |
| **A. Gói riêng, các gói `\RequirePackage{fastnum}`** | Một bản mã, sửa một lần | 9 gói hết độc lập; cài đặt và đồng bộ phải kèm `fastnum` |
| B. Một nguồn, script chép vào `src/` từng gói | Giữ độc lập | Mã sinh tự động trong 8 gói; nạp nhiều gói thì lặp macro |

Chọn **A**. Kéo theo: thêm `NumCompute` vào `scripts/sync-packages.mjs`, `scripts/test-clean-install.mjs`, `scripts/dev.ps1`, và `checkinit_hook` của gói dùng nó; sửa quy tắc "9 gói độc lập" trong `AGENTS.md`.

### 2.2 Nền mã: kernel của `GraphCompute`

Đây là bản duy nhất vừa dùng số lớn vừa mở rộng được. `Func` và `Graph` cần gọi phép tính trong `\tl_set:Ne`, nên lõi không mở rộng được sẽ buộc viết lại nơi gọi. Phải đo tốc độ trước khi chốt: nếu chậm hơn rõ rệt so với kernel `protected` của `Prob` hoặc `LinAlg`, thêm đường nhanh `\int` cho số dưới 9 chữ số.

### 2.3 Giao diện

| Hàm | Mở rộng được | Nội dung |
| :--- | :---: | :--- |
| `\fastnum_int_{add,sub,mul,cmp,gcd}:nn` | Có | Số nguyên, chuỗi thập phân có dấu |
| `\fastnum_int_divmod:nnNN` | Không | Thương và dư |
| `\fastnum_rat_{add,sub,mul,div,cmp}:nn` | Có | Vào ra là `{p}{q}`, tối giản, `q > 0` |
| `\fastnum_rat_parse:nN` | Không | Đọc `p`, `p/q`, số thập phân |

- Chia cho 0: trả lỗi `l3msg` của `fastnum`; gói gọi tự áp `on-error` của mình.
- Căn thức (`surd`, `quadrad`) để giai đoạn sau: Prob, Seq, Set, Trig, Func, Geo, LinAlg đang mô hình khác nhau.
- Nhánh Lua của `Prob` chuyển vào `fastnum` sau khi có test so hai nhánh.

## 3. Lộ trình

Mỗi bước một commit, qua hết tiêu chí mới sang bước sau.

| Bước | Việc | Tiêu chí |
| :--- | :--- | :--- |
| 0 | `tools/numcheck.py` (đã có) | Chạy được trên 7 gói có phân số |
| 1 | Tạo `NumCompute` từ kernel Graph; bổ sung ca test biên | `l3build check` 3 engine; đo tốc độ |
| 2 | `Graph` chuyển sang `fastnum` | `.tlg` của Graph không đổi |
| 3 | `Trig`, `Func` chuyển sang | `numcheck.py` 9/9 |
| 4 | `LinAlg`, `Prob` | `.tlg` không đổi, test cài sạch đạt |
| 5 | `Seq`, `Set` (cần lớp đổi biểu diễn) | `.tlg` không đổi |
| 6 | Thiết kế riêng cho căn thức | Design mới |

Gói giữ tên hàm nội bộ cũ làm alias trong lúc chuyển.

## 4. Cách chạy đối chiếu

```powershell
python tools/numcheck.py --engine pdflatex
```

Mã thoát: `0` đạt hết, `1` có ca không đạt, `2` có gói không chạy được. Thêm ca mới ở danh sách `CASES`.
