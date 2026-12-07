# `fastlinalg` (`LinAlgCompute`) — Tài liệu API Nhà phát triển (`Developer API` · `expl3`)

> **Gói:** `fastlinalg` (`LinAlgCompute` / `LPCompute`) · **Phiên bản:** `3.0.0-alpha.4` · **Cập nhật:** `2026-12-02`  
> **Kiến trúc:** `12` mô-đun `src/*.code.tex` (`L0`–`L6`) · **Tài liệu người dùng:** [fastlinalg-user-api.md](./fastlinalg-user-api.md)

## Mục lục

1. [Bản đồ Mã nguồn & DAG Nạp phẳng (`src/` + `drivers/`)](#dev-1-architecture)
2. [Kiến trúc Lưu trữ, Giao dịch & Vòng đời Đối tượng (`store`)](#dev-2-store-lifecycle)
3. [Giao diện Lập trình `expl3` & Hệ thống Khóa Nội bộ](#dev-3-expl3-api)
4. [Hợp đồng Truy xuất L5 & Giao tiếp Driver (`Backend ↔ Drivers`)](#dev-4-contracts)
5. [Hệ thống Chẩn đoán (`l3msg`), Tương thích & Mở rộng](#dev-5-diagnostics)
6. [Bảng Xác nhận Độ phủ & Quy trình Kiểm chứng (`QA`)](#dev-6-coverage)

---

<a id="dev-1-architecture"></a>
<a id="architecture"></a>
## 1. Bản đồ Mã nguồn & DAG Nạp phẳng (`src/` + `drivers/`)

<a id="dag"></a>
### Phân tầng và điểm nạp

```mermaid
flowchart TD
  V["L6 TikZ"] --> P["L5 Trình bày"]
  V --> S["L4 Bộ giải"]
  P --> S
  P --> R["L3 Registry và truy xuất"]
  S --> R
  R --> D["L2 Mô hình bản ghi"]
  R --> X["L1 Parser"]
  D --> K["L0 Số học chính xác"]
  X --> K
  S --> K
```

L2 dùng chung tệp với L3. Hình biểu diễn chiều sử dụng dữ liệu. Registry gọi hook bộ giải và driver theo tên dựng động; hook in chỉ sau khi ghi. Tệp bọc nạp xparse, amsmath, amssymb, TikZ và patterns.meta. Kho hiện có 12 mô-đun TeX và không có Lua riêng.

<a id="modules"></a>
### Tệp nguồn và quy ước tên

| Tệp | Tầng | Trách nhiệm |
| --- | --- | --- |
| lpcompute.sty | Điểm nạp | Nạp phụ thuộc và mô-đun theo thứ tự |
| src/lpcompute-kernel-bigint.code.tex | L0 | Chuỗi thập phân có dấu; nhánh số nhỏ dùng thanh ghi int bảo toàn miền an toàn. Nhánh lớn tách khối cơ số 10^4 khi tính. Cộng/trừ theo khối, nhân dài O(mn) phép khối, chia dài chọn từng khối thương bằng tìm nhị phân, GCD Euclid. Thương cắt về 0, số dư cùng dấu số bị chia; so sánh mở rộng được. Chi phí TeX thực còn phụ thuộc thao tác danh sách token. |
| src/lpcompute-kernel-rat.code.tex | L0 | Rat là {p}{q}, q dương, tối giản, 0 là {0}{1}. Cộng/trừ dùng GCD mẫu, nhân khử chéo, lũy thừa bình phương liên tiếp. QuadRad là {a}{b}{d}; phép toán yêu cầu chung d; Horner dùng d cố định. Chuyển fp chỉ ở biên kết xuất. |
| src/lpcompute-msg.code.tex | L0 | Định nghĩa chẩn đoán và đặt cờ thất bại. |
| src/lpcompute-parser.code.tex | L1 | Tách danh sách theo độ sâu ngoặc; phân tích từng vế affine, tích ngầm/tường minh, hệ số theo tham số và số hữu tỉ. Bất phương trình > hoặc >= đổi dấu hai vế. Công thức hóa học trung hòa được quét đệ quy theo nhóm ngoặc. Hai prop kết quả toàn cục vận chuyển kết quả ra khỏi nhóm cục bộ. |
| src/lpcompute-pedagogy.code.tex | L5 | Trình bày 8 lệnh; khôi phục vết Gauss, thế tham số chính xác, bảng đỉnh, hướng dẫn Casio. Cân bằng hóa học dựng hệ thuần nhất, đòi nullity 1 và véc-tơ dương, chuẩn hóa bằng BCNN mẫu và UCLN hệ số. Hook in chạy sau commit. |
| src/lpcompute-solver-gauss.code.tex | L4 | RREF theo cột, chọn hàng trụ khác 0 đầu tiên, hoán đổi, chuẩn hóa rồi khử. Lưu vết swap/scale/add. O(mnw) phép Rat cho m hàng, n cột trụ, w cột toàn phần. Cramer chạy thêm một định thức mỗi biến; inverse rút gọn [A\|I] rồi nhân vế phải. |
| src/lpcompute-solver-matrix.code.tex | L4 | Ma trận tạm là prop khóa i.j. Phép nhân dùng tích vô hướng; lũy thừa dùng bình phương liên tiếp O(n³ log p) phép Rat với ma trận n×n và mũ p>0. Hạng, định thức và nghịch đảo tái sử dụng RREF; chuẩn bị trước rank, det, trace cho kết quả thích hợp. |
| src/lpcompute-solver-param.code.tex | L4 | Tính ba định thức bậc tối đa 2. Tìm nghiệm theo bậc và biệt thức. Căn nguyên dùng Newton, phần square-free của căn không chính phương dùng thử ước bình phương nên có thể chậm. Dùng QuadRad kiểm tra hạng tại ngoại lệ, khử nhân tử chung hữu tỉ và nhận diện đa thức tỉ lệ. Ngoại lệ sắp theo thứ tự tăng. |
| src/lpcompute-solver-region.code.tex | L4 | Fourier–Motzkin kiểm tra khả thi chính xác, truyền dấu ngặt. Xét cặp đường bờ, lọc từng ứng viên qua toàn bộ hệ (O(m³) phép Rat cho m bờ), khử trùng, dựng bao lồi và tính shoelace. Miền suy biến sắp từ điển; đa giác CCW ưu tiên gốc nếu có. Hướng lùi lấy hai hướng vuông góc mỗi pháp tuyến rồi lọc tính khả thi. |
| src/lpcompute-solver-simplex.code.tex | L4 | Đổi tọa độ theo hàm mục tiêu rồi chiếu Fourier–Motzkin. Cắt tại cận để phân biệt đạt/không đạt; ưu tiên đỉnh khả thi đầu tiên, nếu không lấy điểm hữu tỉ trên mặt tối ưu. Nhánh nguyên quét hàng y, lấy đầu mút nguyên theo dấu hệ số x và phân xử hòa theo (x,y) nhỏ nhất. Chi phí phụ thuộc số hàng nguyên; diện tích và đếm điểm không lấy từ TikZ. |
| src/lpcompute-store.code.tex | L2–L3 | Điều phối nhập liệu, kiểm tra ID, dựng bản ghi tạm, xác nhận giao dịch, đọc kết quả và chọn cách in. |
| src/lpcompute-tikz.code.tex | L6 | Đọc ledger, phân giải theme, biến đổi khung sang kích thước, cắt đa giác Sutherland–Hodgman trong khung chuẩn hóa, liệt kê giao trục và gắn nhãn. Dấu ngặt, tọa độ nhãn và đếm điểm giữ số hữu tỉ. Hình học hiển thị dùng fp; ngưỡng phân loại cạnh 1e-10, ngưỡng thấy điểm 1e-12. Kiểm tra tên điểm theo hình; bố trí nhãn bằng thử hướng và đo khoảng cách. |

 \g__lpcompute_* đặt tên cho trạng thái toàn cục, \l__lpcompute_* cho bộ đệm cục bộ, \c__lpcompute_* cho hằng và \__lpcompute_* cho hàm riêng. Mã không thiết lập API hàm nội bộ ổn định dưới tiền tố \lpcompute_ hay biến công khai \g_lpcompute_. Phạm vi thực tế theo lệnh gán, không tự suy ra hoàn toàn từ tiền tố.

<a id="dev-2-store-lifecycle"></a>
<a id="storage"></a>

### Hợp đồng Cú pháp & Khóa (`design-016`)

- Mọi `DocumentCommand` công khai dùng chữ ký `{ m O{} }` (đã loại bỏ hoàn toàn argspec `g` và cơ chế peek thủ công).
- `\LPVal` khai báo bằng `\NewExpandableDocumentCommand { m }`.
- Mọi khóa `l3keys` công khai dùng `kebab-case`.

## 2. Kiến trúc Lưu trữ, Giao dịch & Vòng đời Đối tượng (`store`)

<a id="transaction"></a>
### Giao dịch, phạm vi và bộ nhớ

 \__lpcompute_dispatch:nnnn dựng \l__lpcompute_stage_prop trong nhóm TeX. \__lpcompute_store_commit:nnn chép vào \g__lpcompute_obj_<id>_prop và cập nhật \g__lpcompute_registry_type_prop, \g__lpcompute_registry_state_prop. Kiểu registry gồm system, ineq_system, objective, matrix, matrix_scalar, opt. Kết quả hệ/miền dùng cùng ID đầu vào. solve=false ghi pending. \LPSolve đọc bản ghi về stage, giải rồi chuyển solved nếu thành công; khi bộ giải báo lỗi, bản đã công bố giữ nguyên. Gọi lại solved không chạy hook in. Lỗi in sau commit không hoàn tác đại số. Một ID dùng một lần, không có overwrite, xóa đối tượng, push/pop registry, garbage collector, chunked registry hoặc lazy cache. Chi phí lưu tăng theo số trường tích lũy. prop là giao diện ánh xạ của expl3; mã không giả định độ phức tạp bảng băm. Bộ đệm hạng/định thức được tính trước, không giải vào lúc truy xuất.

<a id="property-schema"></a>
### Lược đồ trường

#### Hệ phương trình

| Đường dẫn sau ID | Nội dung | Điều kiện |
| --- | --- | --- |
| `count, dim` | Số hàng; cặp (hàng;số ẩn). | Khai báo |
| `eq.i` | Phương trình thứ i theo dữ liệu nhập. | Khai báo |
| `eq.i.rel, eq.i.normalized-rel` | Quan hệ gốc và quan hệ chuẩn; đều là = với hệ thông thường. | Khai báo |
| `eq.i.coeff.<var>, eq.i.const` | Hệ số ở vế trái và số ở vế phải. | Khai báo |
| `eq.i.coeff.<var>.param, eq.i.const.param` | Hệ số của tham số; trường có thể vắng nếu không phát sinh. | Có tham số |
| `rank, rank.augmented, steps` | Hạng A, hạng [A\|b] và vết biến đổi hàng dạng bản ghi. | Đã giải hệ số |
| `status` | unique, infinite, none hoặc parametric. | Đã giải |
| `<var>` | Nghiệm theo tên biến. | unique |
| `solution.<var>.free` | true nếu biến là biến tự do. | infinite |
| `solution.<var>.const, solution.<var>.coeff.<free>` | Hằng và hệ số của biến tự do trong biểu diễn biến trụ. | infinite |
| `det_D, det_Dx, det_Dy` | Đa thức định thức dưới dạng toán LaTeX. | parametric |
| `det_D.coefficients, det_Dx.coefficients, det_Dy.coefficients` | Ba hệ số theo thứ tự hằng, tuyến tính, bậc hai, ở dạng hữu tỉ có cấu trúc. | parametric |
| `generic.status, generic.x, generic.y` | Trạng thái ngoài các ngoại lệ; hai phân thức chỉ có khi nghiệm tổng quát duy nhất. x và y là vị trí thứ nhất và thứ hai. | parametric |
| `exception.count, exception.i.value, exception.i.exact` | Số ngoại lệ; giá trị hiển thị và bản ghi chính xác của ngoại lệ i. | parametric |
| `exception.i.status, exception.i.rank, exception.i.rank.augmented` | Trạng thái và hạng tại ngoại lệ. | parametric |

#### Miền bất phương trình

| Đường dẫn sau ID | Nội dung | Điều kiện |
| --- | --- | --- |
| `count, dim, item.i` | Số bất phương trình, cặp (hàng;2) và biểu thức gốc. | Khai báo |
| `item.i.line, item.i.rel, item.i.normalized-rel` | Phương trình bờ, dấu gốc và dấu chuẩn < hoặc <=. | Khai báo |
| `item.i.coeff.<var>, item.i.const` | Hệ số và vế phải sau chuẩn hóa. | Khai báo |
| `is_empty, is_bounded, vertex_count` | Cờ rỗng, bị chặn và số đỉnh hữu hạn của bao đóng. | Đã giải |
| `vertex.i, vertex.i.x, vertex.i.y, vertex.i.name, vertex.i.included` | Cặp tọa độ, hai thành phần, tên và cờ thuộc miền gốc. | Có đỉnh i |
| `recession.count, recession.full-plane, recession.i.x, recession.i.y` | Số hướng lùi lưu được; cờ toàn mặt phẳng khi có; thành phần hướng i. | Đã giải, tùy miền |
| `area, lattice_count` | Diện tích bao đóng và số điểm nguyên thuộc miền gốc. Miền rỗng trả 0. | Miền bị chặn |

#### Hàm mục tiêu

| Đường dẫn sau ID | Nội dung | Điều kiện |
| --- | --- | --- |
| `expr, coeff.<var>, coeff.x, coeff.y, const` | Biểu thức nhập, hệ số theo tên và theo thứ tự hai trục, hằng số. Hai khóa vị trí x/y có ưu tiên khi trùng tên. | Khai báo |

#### Kết quả tối ưu

| Đường dẫn sau ID | Nội dung | Điều kiện |
| --- | --- | --- |
| `max_status, min_status` | attained, unattained, unbounded, infeasible theo phía được yêu cầu. | Đã giải |
| `max, min, max_point, min_point, max_x, max_y, min_x, min_y` | Giá trị đạt được, điểm đại diện và các thành phần. | attained |
| `sup, inf` | Cận hữu hạn theo phía tối ưu thực. | attained hoặc unattained trong miền thực |
| `max_vertex_name, min_vertex_name` | Tên đỉnh đại diện được chọn, nếu có. | Tối ưu thực đạt tại đỉnh |
| `val_at.<name>` | Giá trị hàm tại đỉnh của bao đóng, kể cả đỉnh mở. | Có đỉnh và bài toán đã giải |

#### Ma trận và kết quả vô hướng

| Đường dẫn sau ID | Nội dung | Điều kiện |
| --- | --- | --- |
| `rows, cols, cell.i.j` | Kích thước và ô; chỉ số từ 1. | Ma trận nhập trực tiếp hoặc kết quả đã giải |
| `rank, det, trace` | Hạng; định thức và vết chỉ có khi ma trận vuông. | Ma trận đã giải |
| `value` | Giá trị của kết quả det, rank hoặc trace. | Kết quả vô hướng đã giải |

#### Cân bằng hóa học có into

| Đường dẫn sau ID | Nội dung | Điều kiện |
| --- | --- | --- |
| `reaction, coefficient.i` | Công thức cân bằng dạng toán LaTeX và hệ số nguyên dương của chất thứ i, trái trước phải sau. | Cân bằng thành công |
| `count, dim, eq.i, eq.i.const, eq.i.coeff.<var>, rank, rank.augmented, steps, status, solution.<var>.free, solution.<var>.const, solution.<var>.coeff.<free>` | Hệ bảo toàn và kết quả khử; biến được tạo theo vị trí chất. | Cân bằng thành công |

#### Bản ghi cấu hình và kiểu hiển thị

| Đường dẫn sau ID | Nội dung | Điều kiện |
| --- | --- | --- |
| `option.vars, option.param` | Thứ tự biến và tên tham số khi loại đối tượng lưu các trường này. | Tùy đối tượng |
| `option.method, option.show-steps, option.show-keys` | Tùy chọn đã truyền cho hệ. | Khi có khóa |
| `option.window, option.vertex-labels, option.explain` | Tùy chọn đã truyền cho miền. | Khi có khóa |
| `option.op, option.a, option.b, option.scalar, option.power, option.print` | Tùy chọn đã truyền cho ma trận. | Khi có khóa |
| `option.region, option.obj, option.obj-braced, option.goal, option.domain, option.show-table` | Tùy chọn tối ưu và cờ nhận biết biểu thức trực tiếp. | Tùy khóa; cờ được tạo khi khai báo |
| `meta.<prop>` | Nhãn rat, point, tex, math-input, bool, status hoặc text cho trường dữ liệu đã ghi. | Trừ trường option và meta |


Vết hàng là danh sách các bản ghi {swap}{i}{j}{}, {scale}{i}{factor}{} và {add}{i}{j}{factor}. Ma trận lưới làm việc dùng khóa i.j; Rat trong lưới giữ cặp {p}{q}, lớp công bố chuyển sang p/q hoặc p.

<a id="dev-3-expl3-api"></a>
<a id="engine"></a>
## 3. Giao diện Lập trình `expl3` & Hệ thống Khóa Nội bộ

<a id="contracts"></a>
### Hợp đồng đầu vào/ra của các điểm nối

| Điểm nối | Đối số và tác dụng |
| --- | --- |
| `\__lpcompute_bi_divmod:nnNN` | Hai BigInt, hai biến token nhận thương và dư. |
| `\__lpcompute_rat_parse:nN` | Chuỗi số; biến nhận Rat đã rút gọn, hoặc rỗng và cờ lỗi. |
| `\__lpcompute_parse_affine:nnnN` | Biểu thức, danh sách biến, tên tham số, prop đích. |
| `\__lpcompute_solve_gauss:nN` | Prop đầu vào truyền trong đối số n và prop kết quả. |
| `\__lpcompute_solve_param_twod:nN` | Prop hệ hai ẩn có tham số; prop công bố. |
| `\__lpcompute_solve_halfplane_twod:nN` | Prop bất phương trình chuẩn; prop công bố. |
| `\__lpcompute_solve_simplex_twod:nN` | Prop yêu cầu tối ưu; prop công bố. |
| `\__lpcompute_solve_matrix_op:nN` | Prop nhập ma trận hoặc yêu cầu phép toán; prop công bố. |
| `\__lpcompute_rref:` | Đọc lưới, số hàng, cột trụ và tổng cột từ bộ đệm; cập nhật lưới, hạng, trụ, định thức đệm và vết. |

Không tính số phép bit cố định cho Rat vì kích thước tử/mẫu biến đổi. Những ký hiệu n/N ở dưới là kiểu đối số TeX; ý nghĩa toán học lấy theo hợp đồng mô-đun và tên bộ đệm.

<a id="signatures"></a>
### Danh mục theo mô-đun và bộ đệm

#### `src/lpcompute-kernel-bigint.code.tex`

Chuỗi thập phân có dấu; nhánh số nhỏ dùng thanh ghi int bảo toàn miền an toàn. Nhánh lớn tách khối cơ số 10^4 khi tính. Cộng/trừ theo khối, nhân dài O(mn) phép khối, chia dài chọn từng khối thương bằng tìm nhị phân, GCD Euclid. Thương cắt về 0, số dư cùng dấu số bị chia; so sánh mở rộng được. Chi phí TeX thực còn phụ thuộc thao tác danh sách token.

| Chữ ký | Khuôn tham số | Quy ước đối số | Kiểu thực thi |
| --- | --- | --- | --- |
| `\__lpcompute_bi_abs:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_bi_neg:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_bi_sign:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_bi_mag_cmp:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_bi_compare:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_bi_normalize:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_bi_parse:nN` | `#1#2` | token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_bi_return:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_bi_emit:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_bi_add:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_bi_add_large:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_bi_add_ordered:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_bi_sub:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_bi_mul:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_bi_mul_large:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_bi_divmod:nnNN` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_bi_divmod_large:nnNN` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_bi_gcd:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_bi_chunk_at:Nn` | `#1#2` | biến/macro một token, token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_bi_chunk_count:N` | `#1` | biến/macro một token | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_bi_pad:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_bi_div_chunk:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |

| Hàm cơ sở | Chữ ký biến thể |
| --- | --- |
| `\__lpcompute_bi_mul:nnN` | `\__lpcompute_bi_mul:VeN` |

| Biến khai báo | Kiểu và phạm vi danh định |
| --- | --- |
| `\l__lpcompute_bi_a_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_bi_b_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_bi_out_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_bi_rem_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_bi_quot_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_bi_digit_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_bi_carry_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_bi_low_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_bi_high_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_bi_mid_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_bi_trial_tl` | `tl_new:N` · cục bộ theo quy ước |

#### `src/lpcompute-kernel-rat.code.tex`

Rat là {p}{q}, q dương, tối giản, 0 là {0}{1}. Cộng/trừ dùng GCD mẫu, nhân khử chéo, lũy thừa bình phương liên tiếp. QuadRad là {a}{b}{d}; phép toán yêu cầu chung d; Horner dùng d cố định. Chuyển fp chỉ ở biên kết xuất.

| Chữ ký | Khuôn tham số | Quy ước đối số | Kiểu thực thi |
| --- | --- | --- | --- |
| `\__lpcompute_rat_p:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_rat_q:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_rat_reduce:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_rat_parse:nN` | `#1#2` | token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_rat_machine:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_rat_to_fp:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_rat_neg:nN` | `#1#2` | token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_rat_abs:nN` | `#1#2` | token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_rat_format_frac:nN` | `#1#2` | token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_rat_format_mixed:nN` | `#1#2` | token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_rat_format_dec:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_rat_cmp:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_rat_div:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_rat_pow:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_rat_reciprocal:nN` | `#1#2` | token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_qr_a:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_qr_b:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_qr_d:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_qr_return:nN` | `#1#2` | token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_qr_zero:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_qr_add:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_qr_sub:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_qr_mul:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_qr_eval:nNN` | `#1#2#3` | token chưa đánh giá, biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_bi_exact_div:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_rat_add:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_rat_sub:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_rat_mul:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |

| Hàm cơ sở | Chữ ký biến thể |
| --- | --- |
| `\__lpcompute_rat_reduce:nnN` | `\__lpcompute_rat_reduce:VeN` |
| `\__lpcompute_bi_compare:nn` | `\__lpcompute_bi_compare:Ve` |
| `\__lpcompute_qr_add:nnN` | `\__lpcompute_qr_add:VeN` |
| `\__lpcompute_bi_exact_div:nnN` | `\__lpcompute_bi_exact_div:eVN` |
| `\__lpcompute_bi_mul:nnN` | `\__lpcompute_bi_mul:eVN` |
| `\__lpcompute_rat_mul:nnN` | `\__lpcompute_rat_mul:VeN` |

| Biến khai báo | Kiểu và phạm vi danh định |
| --- | --- |
| `\l__lpcompute_rat_a_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_rat_b_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_rat_g_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_rat_r_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_rat_c_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_rat_d_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_qr_a_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_qr_b_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_qr_c_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_qr_d_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_rat_e_tl` | `tl_new:N` · cục bộ theo quy ước |

#### `src/lpcompute-msg.code.tex`

Định nghĩa chẩn đoán và đặt cờ thất bại.

| Chữ ký | Khuôn tham số | Quy ước đối số | Kiểu thực thi |
| --- | --- | --- | --- |
| `\__lpcompute_fail:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |

| Biến khai báo | Kiểu và phạm vi danh định |
| --- | --- |
| `\l__lpcompute_error_bool` | `bool_new:N` · cục bộ theo quy ước |

#### `src/lpcompute-parser.code.tex`

Tách danh sách theo độ sâu ngoặc; phân tích từng vế affine, tích ngầm/tường minh, hệ số theo tham số và số hữu tỉ. Bất phương trình > hoặc >= đổi dấu hai vế. Công thức hóa học trung hòa được quét đệ quy theo nhóm ngoặc. Hai prop kết quả toàn cục vận chuyển kết quả ra khỏi nhóm cục bộ.

| Chữ ký | Khuôn tham số | Quy ước đối số | Kiểu thực thi |
| --- | --- | --- | --- |
| `\__lpcompute_split_top_level:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_peek_braced_key:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_parse_affine:nnnN` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_affine_side:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_affine_term:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_affine_coefficient:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_affine_param_coeff:nnn` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_affine_numeric:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_affine_accumulate:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_parse_formula:nN` | `#1#2` | token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_chem_scan:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_chem_multiplier:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_chem_add:nN` | `#1#2` | token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_chem_group:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |

| Hàm cơ sở | Chữ ký biến thể |
| --- | --- |
| `\__lpcompute_parse_affine:nnnN` | `\__lpcompute_parse_affine:nnVN`, `\__lpcompute_parse_affine:nVVN` |

| Biến khai báo | Kiểu và phạm vi danh định |
| --- | --- |
| `\l__lpcompute_split_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_split_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_split_str` | `str_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_depth_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_affine_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_coeff_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_sides_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_terms_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_term_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_vars_clist` | `clist_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_affine_param_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_term_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_term_key_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_term_value_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_term_sum_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_rel_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_side_int` | `int_new:N` · cục bộ theo quy ước |
| `\g__lpcompute_parser_result_prop` | `prop_new:N` · toàn cục theo quy ước |
| `\l__lpcompute_chem_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_atoms_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\g__lpcompute_chem_result_prop` | `prop_new:N` · toàn cục theo quy ước |
| `\l__lpcompute_chem_tail_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_group_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_count_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_sum_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_tokens_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_depth_int` | `int_new:N` · cục bộ theo quy ước |

#### `src/lpcompute-pedagogy.code.tex`

Trình bày 8 lệnh; khôi phục vết Gauss, thế tham số chính xác, bảng đỉnh, hướng dẫn Casio. Cân bằng hóa học dựng hệ thuần nhất, đòi nullity 1 và véc-tơ dương, chuẩn hóa bằng BCNN mẫu và UCLN hệ số. Hook in chạy sau commit.

| Chữ ký | Khuôn tham số | Quy ước đối số | Kiểu thực thi |
| --- | --- | --- | --- |
| `\__lpcompute_vi_font:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_begin:nnn` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_run:nnnnnn` | `#1#2#3#4#5#6` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_fraction:nN` | `#1#2` | token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_frac:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_rat:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_matrix:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_vertices:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_vertex_point:Nn` | `#1#2` | biến/macro một token, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_vertex_table:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_vertex_table:NN` | `#1#2` | biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_table_vertical:NN` | `#1#2` | biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_table_horizontal:NN` | `#1#2` | biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_tabular:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_vertex_cell:NNnn` | `#1#2#3#4` | biến/macro một token, biến/macro một token, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_vertex_content:NNnn` | `#1#2#3#4` | biến/macro một token, biến/macro một token, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_vertex_highlight:Nn` | `#1#2` | biến/macro một token, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_explain:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_boundary:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_probe:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_probe_alternate:nnn` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_probe_point:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_probe_value:nnn` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_system_grid:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_gauss:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_grid:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_array:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_grid_row:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_grid_equation:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_gauss_step:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_gauss_label:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_param:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_param_table:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_param_condition:Nn` | `#1#2` | biến/macro một token, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_param_get_status:Nn` | `#1#2` | biến/macro một token, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_param_status:Nn` | `#1#2` | biến/macro một token, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_param_solution:Nn` | `#1#2` | biến/macro một token, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_param_original:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_casio:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_system_grid_if_casio:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_key:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_key_next:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_casio_body:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_casio_number:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_render_system:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_render_ineq_system:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_render_opt:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_render_matrix:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_chem_reaction:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_chem_side:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_chem_grid:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_chem_kernel:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_chem_ambiguous:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_chem_lcm:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_chem_publish:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_chem_exact_div:Nn` | `#1#2` | biến/macro một token, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_chem_store:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_chem_typeset_formula:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_param_special:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_param_eval_row:Nn` | `#1#2` | biến/macro một token, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_param_eval:NnN` | `#1#2#3` | biến/macro một token, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_doc_qr_term:NN` | `#1#2` | biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |

| Hàm cơ sở | Chữ ký biến thể |
| --- | --- |
| `\__lpcompute_doc_fraction:nN` | `\__lpcompute_doc_fraction:e` |
| `\__lpcompute_chem_side:nn` | `\__lpcompute_chem_side:en` |
| `\__lpcompute_chem_lcm:n` | `\__lpcompute_chem_lcm:e` |
| `\__lpcompute_chem_exact_div:Nn` | `\__lpcompute_chem_exact_div:Ne` |
| `\__lpcompute_chem_typeset_formula:n` | `\__lpcompute_chem_typeset_formula:e` |
| `\__lpcompute_poly_eval:nnN` | `\__lpcompute_poly_eval:VVN` |
| `\__lpcompute_root_format:nN` | `\__lpcompute_root_format:VN` |

| Biến khai báo | Kiểu và phạm vi danh định |
| --- | --- |
| `\l__lpcompute_doc_id_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_style_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_highlight_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_sep_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_point_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_type_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_model_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_display_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_body_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_cell_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_row_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_preamble_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_name_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_status_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_line_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_base_x_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_base_y_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_test_x_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_test_y_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_delta_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_calc_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_annotate_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_determinants_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_open_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_bold_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_index_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_point_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_trace_clist` | `clist_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_reaction_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_id_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_style_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_formula_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_lcm_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_gcd_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_tmp_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_value_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_output_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_sides_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_side_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_species_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_elements_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_solution_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_counts_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_original_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_split_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_free_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_species_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_chem_sign_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_param_root_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_param_a_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_param_b_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_param_c_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_param_first_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_doc_param_second_tl` | `tl_new:N` · cục bộ theo quy ước |

#### `src/lpcompute-solver-gauss.code.tex`

RREF theo cột, chọn hàng trụ khác 0 đầu tiên, hoán đổi, chuẩn hóa rồi khử. Lưu vết swap/scale/add. O(mnw) phép Rat cho m hàng, n cột trụ, w cột toàn phần. Cramer chạy thêm một định thức mỗi biến; inverse rút gọn [A|I] rồi nhân vế phải.

| Chữ ký | Khuôn tham số | Quy ước đối số | Kiểu thực thi |
| --- | --- | --- | --- |
| `\__lpcompute_grid_key:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_grid_get:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_grid_put:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_rat_zero:nTF` | `#1` | token chưa đánh giá, T, F | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_rref:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_rref_column:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_rref_eliminate:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_solver_put_rat:NnN` | `#1#2#3` | biến/macro một token, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_solve_system:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_solve_gauss:nN` | `#1#2` | token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_gauss_require_unique:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_gauss_results:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_gauss_free_column:Nn` | `#1#2` | biến/macro một token, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_gauss_cramer:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_gauss_inverse:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |

| Hàm cơ sở | Chữ ký biến thể |
| --- | --- |
| `\__lpcompute_rat_parse:nN` | `\__lpcompute_rat_parse:eN`, `\__lpcompute_rat_parse:VN` |
| `\__lpcompute_rat_neg:nN` | `\__lpcompute_rat_neg:VN` |
| `\__lpcompute_rat_div:nnN` | `\__lpcompute_rat_div:VVN`, `\__lpcompute_rat_div:nVN` |
| `\__lpcompute_rat_mul:nnN` | `\__lpcompute_rat_mul:VVN`, `\__lpcompute_rat_mul:nVN` |
| `\__lpcompute_rat_add:nnN` | `\__lpcompute_rat_add:VVN` |
| `\__lpcompute_rat_sub:nnN` | `\__lpcompute_rat_sub:VVN` |
| `\__lpcompute_rat_cmp:nnN` | `\__lpcompute_rat_cmp:VVN`, `\__lpcompute_rat_cmp:VnN`, `\__lpcompute_rat_cmp:nVN` |
| `\__lpcompute_rat_zero:nTF` | `\__lpcompute_rat_zero:V` |

| Biến khai báo | Kiểu và phạm vi danh định |
| --- | --- |
| `\l__lpcompute_grid_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_pivots_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_row_trace_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_m_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_n_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_w_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_rank_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_pivot_row_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_pivot_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_factor_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_det_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_cell_a_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_cell_b_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_cell_c_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_source_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_solver_vars_clist` | `clist_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_gauss_input_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_gauss_det_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_gauss_rhs_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_gauss_sum_tl` | `tl_new:N` · cục bộ theo quy ước |

#### `src/lpcompute-solver-matrix.code.tex`

Ma trận tạm là prop khóa i.j. Phép nhân dùng tích vô hướng; lũy thừa dùng bình phương liên tiếp O(n³ log p) phép Rat với ma trận n×n và mũ p>0. Hạng, định thức và nghịch đảo tái sử dụng RREF; chuẩn bị trước rank, det, trace cho kết quả thích hợp.

| Chữ ký | Khuôn tham số | Quy ước đối số | Kiểu thực thi |
| --- | --- | --- | --- |
| `\__lpcompute_matrix_load:NNNN` | `#1#2#3#4` | biến/macro một token, biến/macro một token, biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_matrix_operand:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_solve_matrix_scalar:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_solve_matrix:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_solve_matrix_op:nN` | `#1#2` | token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_matrix_publish:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_matrix_reduce:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_matrix_square:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_matrix_trace:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_matrix_rank:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_matrix_det:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_matrix_inv:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_matrix_transpose:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_matrix_smul:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_matrix_add:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_matrix_sub:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_matrix_elementwise:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_matrix_mul:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_matrix_product:NNN` | `#1#2#3` | biến/macro một token, biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_matrix_dot:NNnn` | `#1#2#3#4` | biến/macro một token, biến/macro một token, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_matrix_power:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |

| Hàm cơ sở | Chữ ký biến thể |
| --- | --- |
| `\__lpcompute_matrix_load:NNNN` | `\__lpcompute_matrix_load:cNNN` |
| `\__lpcompute_matrix_load:NNNN` | `\__lpcompute_matrix_load:cccc` |

| Biến khai báo | Kiểu và phạm vi danh định |
| --- | --- |
| `\l__lpcompute_matrix_a_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_matrix_b_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_matrix_c_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_ar_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_ac_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_br_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_bc_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_matrix_op_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_matrix_scalar_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_matrix_sum_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_power_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_power_rem_tl` | `tl_new:N` · cục bộ theo quy ước |

#### `src/lpcompute-solver-param.code.tex`

Tính ba định thức bậc tối đa 2. Tìm nghiệm theo bậc và biệt thức. Căn nguyên dùng Newton, phần square-free của căn không chính phương dùng thử ước bình phương nên có thể chậm. Dùng QuadRad kiểm tra hạng tại ngoại lệ, khử nhân tử chung hữu tỉ và nhận diện đa thức tỉ lệ. Ngoại lệ sắp theo thứ tự tăng.

| Chữ ký | Khuôn tham số | Quy ước đối số | Kiểu thực thi |
| --- | --- | --- | --- |
| `\__lpcompute_poly_degree:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_poly_degree_aux:nnn` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_solve_param_twod:nN` | `#1#2` | token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_param_run:NN` | `#1#2` | biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_param_entry:Nnn` | `#1#2#3` | biến/macro một token, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_param_det:nnnnN` | `#1#2#3#4#5` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_poly_product:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_poly_product_aux:nnnnN` | `#1#2#3#4#5` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_poly_difference:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_poly_difference_aux:nnnnnnN` | `#1#2#3#4#5#6#7` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_param_publish_poly:NnN` | `#1#2#3` | biến/macro một token, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_poly_format:nN` | `#1#2` | token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_poly_format_aux:nnnN` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_poly_term:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_poly_roots:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_poly_roots_aux:nnn` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_param_radical:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_radical_extract:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_param_radical_finish:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_poly_eval:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_poly_eval_aux:nnnnN` | `#1#2#3#4#5` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_param_singular:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_param_degenerate:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_param_nonzero_entry:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_param_case:Nn` | `#1#2` | biến/macro một token, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_param_entry_at:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_root_format:nN` | `#1#2` | token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_root_format_aux:nnnN` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_param_fraction:NNn` | `#1#2#3` | biến/macro một token, biến/macro một token, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_param_cancel:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_param_cancel_aux:nnn` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_poly_div_linear:nnN` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_poly_div_linear_aux:nnnnN` | `#1#2#3#4#5` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_param_proportional:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_param_proportional:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_param_proportional_aux:nnnnnn` | `#1#2#3#4#5#6` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_param_proportion_test:nnnnnnnn` | `#1#2#3#4#5#6#7#8` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_integer_sqrt:NN` | `#1#2` | biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_integer_sqrt_step:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |

| Hàm cơ sở | Chữ ký biến thể |
| --- | --- |
| `\__lpcompute_bi_mul:nnN` | `\__lpcompute_bi_mul:VVN` |
| `\__lpcompute_bi_divmod:nnNN` | `\__lpcompute_bi_divmod:VVNN` |
| `\__lpcompute_qr_eval:nNN` | `\__lpcompute_qr_eval:VNN` |
| `\__lpcompute_poly_degree:n` | `\__lpcompute_poly_degree:V` |
| `\__lpcompute_poly_product:nnN` | `\__lpcompute_poly_product:eeN` |
| `\__lpcompute_poly_difference:nnN` | `\__lpcompute_poly_difference:VVN` |
| `\__lpcompute_poly_format:nN` | `\__lpcompute_poly_format:VN` |
| `\__lpcompute_poly_roots:n` | `\__lpcompute_poly_roots:V` |
| `\__lpcompute_poly_eval:nnN` | `\__lpcompute_poly_eval:VnN` |
| `\__lpcompute_poly_div_linear:nnN` | `\__lpcompute_poly_div_linear:VnN` |

| Biến khai báo | Kiểu và phạm vi danh định |
| --- | --- |
| `\l__lpcompute_param_entries_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_param_name_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_D_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_Dx_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_Dy_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_poly_a_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_poly_b_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_poly_c_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_poly_d_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_poly_e_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_poly_f_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_poly_result_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_poly_test_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_root_a_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_root_b_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_root_d_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_rad_n_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_rad_factor_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_rad_trial_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_rad_square_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_rad_quot_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_rad_rem_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_rad_out_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_poly_print_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_poly_top_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_poly_bottom_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_poly_term_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_generic_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_special_status_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_roots_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_poly_eval_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_param_case_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_special_rank_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_special_aug_rank_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_special_rhs_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_poly_eval_keep_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_sqrt_guess_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_sqrt_next_tl` | `tl_new:N` · cục bộ theo quy ước |

#### `src/lpcompute-solver-region.code.tex`

Fourier–Motzkin kiểm tra khả thi chính xác, truyền dấu ngặt. Xét cặp đường bờ, lọc từng ứng viên qua toàn bộ hệ (O(m³) phép Rat cho m bờ), khử trùng, dựng bao lồi và tính shoelace. Miền suy biến sắp từ điển; đa giác CCW ưu tiên gốc nếu có. Hướng lùi lấy hai hướng vuông góc mỗi pháp tuyến rồi lọc tính khả thi.

| Chữ ký | Khuôn tham số | Quy ước đối số | Kiểu thực thi |
| --- | --- | --- | --- |
| `\__lpcompute_rat_sign:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_halfplanes_load:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_interval_reset:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_interval_add:nnn` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_interval_bound:NNnn` | `#1#2#3#4` | biến/macro một token, biến/macro một token, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_interval_check:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_interval_sample:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_project_x:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_project_row:Nnnnn` | `#1#2#3#4#5` | biến/macro một token, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_project_pair:nnnnnnnn` | `#1#2#3#4#5#6#7#8` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_cross:nnnnN` | `#1#2#3#4#5` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_slice_y:NN` | `#1#2` | biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_slice_row:Nnnnn` | `#1#2#3#4#5` | biến/macro một token, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_swap_axes:NN` | `#1#2` | biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_swap_row:Nnnnn` | `#1#2#3#4#5` | biến/macro một token, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_point_check:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_point_row:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_intersections:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_intersection_row:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_intersection_pair:nnnnnnnn` | `#1#2#3#4#5#6#7#8` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_vertex_cmp:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_vertex_cmp_aux:nnnnnn` | `#1#2#3#4#5#6` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_hull_order:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_hull_push:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_hull_turn:nnn` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_hull_turn_aux:nnnnnnnnn` | `#1#2#3#4#5#6#7#8#9` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_solve_ineq_system:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_solve_halfplane_twod:nN` | `#1#2` | token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_interval_bounded:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_region_publish:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_origin:nnnTF` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, T, F | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_vertex_publish:Nnnn` | `#1#2#3#4` | biến/macro một token, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_region_area:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_area_pair:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_area_aux:nnnnnn` | `#1#2#3#4#5#6` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_region_recession:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_recession_normal:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_recession_candidate:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_recession_test:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_recession_publish:Nnn` | `#1#2#3` | biến/macro một token, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |

| Hàm cơ sở | Chữ ký biến thể |
| --- | --- |
| `\__lpcompute_rat_sign:n` | `\__lpcompute_rat_sign:V` |
| `\__lpcompute_interval_add:nnn` | `\__lpcompute_interval_add:VVn` |
| `\__lpcompute_cross:nnnnN` | `\__lpcompute_cross:VVVVN` |
| `\__lpcompute_hull_turn:nnn` | `\__lpcompute_hull_turn:een` |
| `\__lpcompute_area_pair:nn` | `\__lpcompute_area_pair:ee` |

| Biến khai báo | Kiểu và phạm vi danh định |
| --- | --- |
| `\l__lpcompute_halfplanes_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_projection_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_vertices_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_hull_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_lower_hull_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_lo_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_hi_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_lo_open_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_hi_open_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_empty_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_point_closed_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_point_included_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_x_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_y_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_a_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_b_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_c_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_u_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_v_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_w_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_d_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_area_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_cmp_int` | `int_new:N` · cục bộ theo quy ước |
| `\c__lpcompute_one_tl` | `tl_const:Nn` · hằng |
| `\c__lpcompute_zero_tl` | `tl_const:Nn` · hằng |
| `\l__lpcompute_vertex_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_label_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_labels_clist` | `clist_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_rays_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_ray_ok_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_has_normal_bool` | `bool_new:N` · cục bộ theo quy ước |

#### `src/lpcompute-solver-simplex.code.tex`

Đổi tọa độ theo hàm mục tiêu rồi chiếu Fourier–Motzkin. Cắt tại cận để phân biệt đạt/không đạt; ưu tiên đỉnh khả thi đầu tiên, nếu không lấy điểm hữu tỉ trên mặt tối ưu. Nhánh nguyên quét hàng y, lấy đầu mút nguyên theo dấu hệ số x và phân xử hòa theo (x,y) nhỏ nhất. Chi phí phụ thuộc số hàng nguyên; diện tích và đếm điểm không lấy từ TikZ.

| Chữ ký | Khuôn tham số | Quy ước đối số | Kiểu thực thi |
| --- | --- | --- | --- |
| `\__lpcompute_integer_endpoint:nnnN` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_scan_integer:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_region_lattice:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_region_count_row:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_solve_opt:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_solve_simplex_twod:nN` | `#1#2` | token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_opt_require:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_opt_load:NN` | `#1#2` | biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_opt_direct:nN` | `#1#2` | token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_opt_named:NN` | `#1#2` | biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_opt_infeasible:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_opt_eval:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_opt_vertex:Nn` | `#1#2` | biến/macro một token, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_opt_vertices:NN` | `#1#2` | biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_opt_real:NN` | `#1#2` | biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_opt_transform_swap:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_opt_transform:NNnnnn` | `#1#2#3#4#5#6` | biến/macro một token, biến/macro một token, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_opt_real_side:NNnN` | `#1#2#3#4` | biến/macro một token, biến/macro một token, token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_opt_bound:Nn` | `#1#2` | biến/macro một token, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_opt_real_attain:NNn` | `#1#2#3` | biến/macro một token, biến/macro một token, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_opt_publish:Nn` | `#1#2` | biến/macro một token, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_opt_integer:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_opt_integer_row:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_opt_integer_candidate:nNNNN` | `#1#2#3#4#5` | token chưa đánh giá, biến/macro một token, biến/macro một token, biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_opt_integer_publish:Nn` | `#1#2` | biến/macro một token, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |

| Hàm cơ sở | Chữ ký biến thể |
| --- | --- |
| `\__lpcompute_bi_add:nnN` | `\__lpcompute_bi_add:VVN` |
| `\__lpcompute_bi_sub:nnN` | `\__lpcompute_bi_sub:VVN` |
| `\__lpcompute_integer_endpoint:nnnN` | `\__lpcompute_integer_endpoint:VnnN` |
| `\__lpcompute_opt_require:nn` | `\__lpcompute_opt_require:Vn` |
| `\__lpcompute_opt_load:NN` | `\__lpcompute_opt_load:cN` |
| `\__lpcompute_parse_affine:nnnN` | `\__lpcompute_parse_affine:VVnN` |
| `\__lpcompute_opt_named:NN` | `\__lpcompute_opt_named:cN` |

| Biến khai báo | Kiểu và phạm vi danh định |
| --- | --- |
| `\l__lpcompute_scan_y_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_scan_end_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_scan_lo_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_scan_hi_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_integer_count_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_integer_rem_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_obj_a_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_obj_b_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_obj_c_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_goal_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_domain_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_region_id_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_region_vars_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_object_id_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_min_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_max_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_min_x_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_min_y_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_max_x_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_max_y_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_opt_value_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_opt_vertex_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_opt_f_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_search_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_objective_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_opt_swapped_bool` | `bool_new:N` · cục bộ theo quy ước |

#### `src/lpcompute-store.code.tex`

Điều phối nhập liệu, kiểm tra ID, dựng bản ghi tạm, xác nhận giao dịch, đọc kết quả và chọn cách in.

| Chữ ký | Khuôn tham số | Quy ước đối số | Kiểu thực thi |
| --- | --- | --- | --- |
| `\__lpcompute_id_valid:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_option:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_dispatch:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_store_commit:nnn` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_store_solve:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_stage_matrix:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_stage_dimension:nNN` | `#1#2#3` | token chưa đánh giá, biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_stage_matrix_row:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_stage_system:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_stage_ineq_system:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_stage_equations:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_stage_vars:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_stage_affine:nnn` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_stage_affine_field:nnnnn` | `#1#2#3#4#5` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_stage_objective:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_solve_objective:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_stage_opt:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_val_path:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_val_keys:w` | `#1]` | luồng token có dấu phân cách | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_val_key:w` | `#1=#2\q_stop` | luồng token có dấu phân cách | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_val_key_path:w` | `#1=\q_mark\q_stop` | luồng token có dấu phân cách | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_val_unbrace:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_val:w` | `#1.#2\q_stop` | luồng token có dấu phân cách | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_val_aux:w` | `#1#2.\q_mark\q_stop` | luồng token có dấu phân cách | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_access_read:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_boundary_line:w` | `#1\q_stop` | luồng token có dấu phân cách | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_boundary_line:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_boundary_parts:w` | `#1>#2\q_stop` | luồng token có dấu phân cách | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_boundary_less:w` | `#1<#2\q_stop` | luồng token có dấu phân cách | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_boundary_rhs:w` | `#1>\q_stop` | luồng token có dấu phân cách | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_boundary_trim:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_stage_validate_vars:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_store_metadata:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_store_field_type:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_access_missing:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_access_format_rat:nN` | `#1#2` | token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_access_point:w` | `(#1;#2)\q_stop` | luồng token có dấu phân cách | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_access_math_input:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |

| Hàm cơ sở | Chữ ký biến thể |
| --- | --- |
| `\__lpcompute_access_format_rat:nN` | `\__lpcompute_access_format_rat:V` |

| Biến khai báo | Kiểu và phạm vi danh định |
| --- | --- |
| `\g__lpcompute_registry_type_prop` | `prop_new:N` · toàn cục theo quy ước |
| `\g__lpcompute_registry_state_prop` | `prop_new:N` · toàn cục theo quy ước |
| `\l__lpcompute_stage_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_row_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_id_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_type_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_input_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_param_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_vars_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_rows_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_cols_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_rows_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_cells_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_row_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_col_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_width_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_solve_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_obj_was_braced_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_access_fmt_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_access_path_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_access_into_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_access_value_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_access_type_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_metadata_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_access_rat_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_access_px_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_access_py_tl` | `tl_new:N` · cục bộ theo quy ước |

#### `src/lpcompute-tikz.code.tex`

Đọc ledger, phân giải theme, biến đổi khung sang kích thước, cắt đa giác Sutherland–Hodgman trong khung chuẩn hóa, liệt kê giao trục và gắn nhãn. Dấu ngặt, tọa độ nhãn và đếm điểm giữ số hữu tỉ. Hình học hiển thị dùng fp; ngưỡng phân loại cạnh 1e-10, ngưỡng thấy điểm 1e-12. Kiểm tra tên điểm theo hình; bố trí nhãn bằng thử hướng và đo khoảng cách.

| Chữ ký | Khuôn tham số | Quy ước đối số | Kiểu thực thi |
| --- | --- | --- | --- |
| `\__lpcompute_tikz_pic:` | Không có tham số hình thức | Không có đối số | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_tikz_pic_item:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_tikz_reset_pic_state:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_get:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_tikz_on:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_tikz_read_keys:nN` | `#1#2` | token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_bare:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_pair:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_defaults_check:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_merge:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_resolve:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_choice:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_rat:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_tikz_marker:nNNn` | `#1#2#3#4` | token chưa đánh giá, biến/macro một token, biến/macro một token, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_region:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_region_data:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_intercepts:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_intercept_row:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_auto_bounds:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_bound_point:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_parse_window:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_window_axis:nNN` | `#1#2#3` | token chưa đánh giá, biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_frame:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_initial_frame:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_inherit_frame:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_spans:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_dimensions:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_dimensions_aux:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_read_dim:nN` | `#1#2` | token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_scaled_dimensions:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_save_frame:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_raw_mapping:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_at:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_tikz_u:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_tikz_v:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_tikz_visible:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_tikz_path:nnn` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_node:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_rect:` | Không có tham số hình thức | Không có đối số | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_tikz_bbox:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_render:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_begin:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_end:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_do:nnNN` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_load_region:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_axes:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_nice:nN` | `#1#2` | token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_ticks:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_tick_axis:NNNN` | `#1#2#3#4` | biến/macro một token, biến/macro một token, biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_tick_x:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_tick_y:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_normal:nnn` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_poly_rect:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_clip_row:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_clip:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_clip_seed:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_clip_previous:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_signed:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_tikz_clip_vertex:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_poly_path:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_segment:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_segment_add:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_segment_at:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_tikz_segment_path:` | Không có tham số hình thức | Không có đối số | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_tikz_boundary:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_boundary_equation:nnn` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_fill_styles:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_region_polygon:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_complement:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_outside:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_hatch:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_segment_at_aux:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_tikz_label_reset:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_centroid_point:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_uv:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_markers:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_marker_draw:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_marker_label:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_label_coords:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_label_anchor:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_label_candidate:nnn` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_clearance_row:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_clearance_label:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_project:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_axis_label:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_stagger:NNN` | `#1#2#3` | biến/macro một token, biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_intercept_draw:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_export_points:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_export_point:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_region_draw:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_region_layers:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_lines_draw:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_load_system:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_system_data:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_nonzero_normal:NN` | `#1#2` | biến/macro một token, biến/macro một token | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_tikz_push_line:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_load_param:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_affine:nN` | `#1#2` | token chưa đánh giá, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_param_samples:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_param_value:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_param_eval:NNN` | `#1#2#3` | biến/macro một token, biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_param_pivot:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_load_tests:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_test_item:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_draw_tests:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_load_step:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_draw_step:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_step_layer:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_load_objective:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_objective_data:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_objective_load:NN` | `#1#2` | biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_named_objective:NN` | `#1#2` | biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_named_objective_aux:NN` | `#1#2` | biến/macro một token, biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_level_data:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_level_item:Nn` | `#1#2` | biến/macro một token, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_level_add:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_level_bound:Nn` | `#1#2` | biến/macro một token, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_objective_draw:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_gradient:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_level_segment:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_level_draw:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_highlight:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_highlight_point:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_optimal_edge:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_edge_init:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_edge_init:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_edge_end:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_edge_end:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_edge_at:n` | `#1` | token chưa đánh giá | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_tikz_optimal_clip:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_load_lattice:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_lattice_objective:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_lattice_opt:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_lattice_scan:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_lattice_bound:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_lattice_row:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_lattice_clip_row:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_lattice_iterate:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_lattice_save_plain:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_lattice_filter:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_lattice_check_row:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_lattice_keep:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_lattice_best:Nn` | `#1#2` | biến/macro một token, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_lattice_draw:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_lattice_dot:nnn` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_path_after:nnn` | `#1#2#3` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_name_used:` | Không có tham số hình thức | Không có đối số | Có thể mở rộng theo khai báo; điều kiện còn phụ thuộc các lệnh được gọi |
| `\__lpcompute_tikz_line_annotation:N` | `#1` | biến/macro một token | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_line_candidate:n` | `#1` | token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_classify_edges:` | Không có tham số hình thức | Không có đối số | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_classify_pair:nn` | `#1#2` | token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_classify_pair:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |
| `\__lpcompute_tikz_edge_check:nnnn` | `#1#2#3#4` | token chưa đánh giá, token chưa đánh giá, token chưa đánh giá, token chưa đánh giá | Bảo vệ; đọc/ghi trạng thái cục bộ hoặc tác dụng được mô tả ở bảng hợp đồng |

| Hàm cơ sở | Chữ ký biến thể |
| --- | --- |
| `\__lpcompute_tikz_merge:N` | `\__lpcompute_tikz_merge:c` |
| `\__lpcompute_tikz_rat:n` | `\__lpcompute_tikz_rat:V` |
| `\__lpcompute_tikz_marker:nNNn` | `\__lpcompute_tikz_marker:eNNn`, `\__lpcompute_tikz_marker:eNNe` |
| `\__lpcompute_tikz_window_axis:nNN` | `\__lpcompute_tikz_window_axis:e` |
| `\__lpcompute_tikz_path:nnn` | `\__lpcompute_tikz_path:nne`, `\__lpcompute_tikz_path:ene`, `\__lpcompute_tikz_path:nee` |
| `\__lpcompute_tikz_node:nnnn` | `\__lpcompute_tikz_node:nnee`, `\__lpcompute_tikz_node:enee` |
| `\__lpcompute_tikz_hatch:nn` | `\__lpcompute_tikz_hatch:ne` |
| `\__lpcompute_parse_affine:nnnN` | `\__lpcompute_parse_affine:VVVN` |
| `\__lpcompute_tikz_named_objective_aux:NN` | `\__lpcompute_tikz_named_objective_aux:cc` |
| `\__lpcompute_tikz_level_add:n` | `\__lpcompute_tikz_level_add:e` |
| `\__lpcompute_tikz_normal:nnn` | `\__lpcompute_tikz_normal:VVV` |
| `\__lpcompute_tikz_level_segment:n` | `\__lpcompute_tikz_level_segment:V` |
| `\__lpcompute_tikz_uv:nn` | `\__lpcompute_tikz_uv:VV` |
| `\__lpcompute_bi_compare:nn` | `\__lpcompute_bi_compare:VV` |
| `\__lpcompute_tikz_path_after:nnn` | `\__lpcompute_tikz_path_after:nee` |
| `\__lpcompute_tikz_classify_pair:nn` | `\__lpcompute_tikz_classify_pair:ee` |

| Biến khai báo | Kiểu và phạm vi danh định |
| --- | --- |
| `\l__lpcompute_tikz_defaults_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_call_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_config_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_work_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\g__lpcompute_tikz_depth_int` | `int_new:N` · toàn cục theo quy ước |
| `\l__lpcompute_tikz_inside_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_first_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_scaled_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_explicit_window_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_frame_given_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_id_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_preset_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_named_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_style_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_region_prop_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_window_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_base_transform_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_count_target_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_count_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_publish_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\c__lpcompute_tikz_base_prop` | `prop_const_from_keyval:Nn` · hằng |
| `\c__lpcompute_tikz_exam_prop` | `prop_const_from_keyval:Nn` · hằng |
| `\c__lpcompute_tikz_modern_prop` | `prop_const_from_keyval:Nn` · hằng |
| `\c__lpcompute_tikz_beamer_prop` | `prop_const_from_keyval:Nn` · hằng |
| `\l__lpcompute_tikz_points_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_intercepts_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_temp_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_window_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_window_part_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_view_rows_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_active_rows_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_xmin_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_xmax_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_ymin_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_ymax_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_dx_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_dy_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_width_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_height_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_pad_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_test_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_west_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_east_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_south_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_north_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_signature_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_width_dim` | `dim_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_height_dim` | `dim_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_sx_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_sy_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_ox_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_oy_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_tx_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_ty_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_tick_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_tick_start_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_tick_end_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_tick_base_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_u_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_v_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_tick_value_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_polygon_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_clipped_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_segment_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_polygon_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_fill_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_line_key_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_line_label_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_hatch_color_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_line_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_line_offset_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_hatch_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_A_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_B_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_C_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_pu_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_pv_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_cu_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_cv_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_dp_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_dc_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_t_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_norm_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_band_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_closed_empty_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_prev_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_curr_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_hatch_clist` | `clist_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_projection_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_label_x_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_label_y_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_label_centers_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_gx_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_gy_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_best_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_score_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_label_u_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_label_v_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_clearance_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_anchor_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_label_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_coord_name_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_format_x_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_format_y_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_point_style_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_stagger_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_affine_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_pa_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_pb_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_pc_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_qa_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_qb_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_qc_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_par_val_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_sample_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_sample_styles_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_step_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_step_first_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_overlay_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_step_prop` | `prop_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_opt_prop_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_obj_source_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_levels_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_const_obj_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_level_explicit_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_level_opt_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_f_u_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_f_v_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_f_du_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_f_dv_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_f_lo_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_f_hi_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_f_a_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_f_b_fp` | `fp_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_lattice_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_lattice_source_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_lattice_x_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_lattice_end_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_lattice_goal_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_lattice_min_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_lattice_max_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_lattice_value_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_int_w_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_int_e_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_int_s_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_int_n_tl` | `tl_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_lattice_opt_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_lattice_boundary_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_lattice_row_visible_bool` | `bool_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_edges_seq` | `seq_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_edge_row_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_edge_match_int` | `int_new:N` · cục bộ theo quy ước |
| `\l__lpcompute_tikz_edge_strict_int` | `int_new:N` · cục bộ theo quy ước |




#### Biến thể điều kiện sinh khi khai báo

| Mô-đun | Khai báo cơ sở | Tên gọi sinh ra |
| --- | --- | --- |
| kernel-rat | `\__lpcompute_qr_zero:n` | `\__lpcompute_qr_zero_p:n`, `\__lpcompute_qr_zero:nT`, `\__lpcompute_qr_zero:nF`, `\__lpcompute_qr_zero:nTF` |
| store | `\__lpcompute_id_valid:n` | `\__lpcompute_id_valid:nTF` |
| tikz | `\__lpcompute_tikz_on:n` | `\__lpcompute_tikz_on_p:n`, `\__lpcompute_tikz_on:nT`, `\__lpcompute_tikz_on:nF`, `\__lpcompute_tikz_on:nTF` |
| tikz | `\__lpcompute_tikz_visible:nn` | `\__lpcompute_tikz_visible:nnT`, `\__lpcompute_tikz_visible:nnTF` |
| tikz | `\__lpcompute_tikz_nonzero_normal:NN` | `\__lpcompute_tikz_nonzero_normal:NNTF`, `\__lpcompute_tikz_nonzero_normal:NNT` |
| tikz | `\__lpcompute_tikz_name_used:` | `\__lpcompute_tikz_name_used:TF` |


<a id="dispatch"></a>
### 3.3. Định tuyến và khóa (`l3keys`)

<a id="public-signature"></a>
### Chữ ký công khai

| Lệnh | Khuôn xparse | Nguồn | Mở rộng |
| --- | --- | --- | --- |
| `\LPPrintMatrix` | `g O{}` | pedagogy | Không |
| `\LPPrintVertexList` | `g O{}` | pedagogy | Không |
| `\LPPrintVertexTable` | `g O{}` | pedagogy | Không |
| `\LPExplainRegionSteps` | `g O{}` | pedagogy | Không |
| `\LPPrintGaussSteps` | `g O{}` | pedagogy | Không |
| `\LPPrintParamDiscussion` | `g O{}` | pedagogy | Không |
| `\LPCasioSystemKeys` | `g O{}` | pedagogy | Không |
| `\LPBalanceChemEq` | `O{}` | pedagogy | Không |
| `\LPSolve` | `m` | store | Không |
| `\LPSystem` | `g O{}` | store | Không |
| `\LPIneqSystem` | `g O{}` | store | Không |
| `\LPObjective` | `g O{}` | store | Không |
| `\LPMatrix` | `g O{}` | store | Không |
| `\LPOptimize` | `g O{}` | store | Không |
| `\LPVal` | `m` | store | Có |
| `\LPPrint` | `O{frac} g` | store | Không |
| `\LPGet` | `g O{}` | store | Không |
| `\LPTikzSet` | `O{}` | tikz | Không |
| `\LPTikzDefineStyle` | `m O{}` | tikz | Không |
| `\LinAlgDrawRegion` | `g O{}` | tikz | Không |
| `\LinAlgExportCoords` | `g O{}` | tikz | Không |
| `\LinAlgDrawSystem` | `g O{}` | tikz | Không |
| `\LinAlgDrawParamLine` | `O{}` | tikz | Không |
| `\LinAlgTestPoint` | `g O{}` | tikz | Không |
| `\LinAlgDrawStep` | `g O{}` | tikz | Không |
| `\LinAlgDrawObjective` | `g O{}` | tikz | Không |
| `\LinAlgDrawLattice` | `g O{}` | tikz | Không |

Đích vị trí và id= loại trừ nhau. LPPrint có thứ tự tùy chọn trước đích; LPGet nhận into. LPVal dùng đối số m để nhận nhóm hoặc token mở ngoặc vuông, rồi phân tích id= theo dấu phân cách, không chạy l3keys. Dấu ngoặc quanh obj được quét trước khi phân tích khóa để phân biệt ID với biểu thức.

<a id="families"></a>
### Họ l3keys, nhánh và bộ đọc TikZ

#### `lpcompute/doc`

Bảy lệnh trình bày nhận ID → doc_begin/doc_run.

| Khóa hoặc nhánh | Khai báo trong mã |
| --- | --- |
| `id` | `tl_set:N=\l__lpcompute_doc_id_tl` |
| `style` | `tl_set:N=\l__lpcompute_doc_style_tl` |
| `highlight` | `tl_set:N=\l__lpcompute_doc_highlight_tl` |
| `sep` | `tl_set:N=\l__lpcompute_doc_sep_tl` |
| `point` | `tl_set:N=\l__lpcompute_doc_point_tl` |
| `type` | `tl_set:N=\l__lpcompute_doc_type_tl` |
| `model` | `tl_set:N=\l__lpcompute_doc_model_tl` |
| `display` | `tl_set:N=\l__lpcompute_doc_display_tl` |
| `annotate` | `choice:` |
| `annotate/true` | `code:n=\bool_set_true:N\l__lpcompute_doc_annotate_bool` |
| `annotate/false` | `code:n=\bool_set_false:N\l__lpcompute_doc_annotate_bool` |
| `annotate/unknown` | `code:n=\__lpcompute_fail:nn{invalid-syntax}{annotate=#1}` |
| `show-determinants` | `choice:` |
| `show-determinants/true` | `code:n=\bool_set_true:N\l__lpcompute_doc_determinants_bool` |
| `show-determinants/false` | `code:n=\bool_set_false:N\l__lpcompute_doc_determinants_bool` |
| `show-determinants/unknown` | `code:n=\__lpcompute_fail:nn{invalid-syntax}{show-determinants=#1}` |
| `unknown` | `code:n=\__lpcompute_fail:nn{unknown-key}{\l_keys_key_str}` |

#### `lpcompute/chemical`

LPBalanceChemEq → chem_reaction/chem_publish.

| Khóa hoặc nhánh | Khai báo trong mã |
| --- | --- |
| `reaction` | `tl_set:N=\l__lpcompute_chem_reaction_tl` |
| `into` | `tl_set:N=\l__lpcompute_chem_id_tl` |
| `style` | `tl_set:N=\l__lpcompute_chem_style_tl` |
| `unknown` | `code:n=\__lpcompute_fail:nn{unknown-key}{\l_keys_key_str}` |

#### `lpcompute/common`

LPSystem, LPIneqSystem, LPObjective, LPMatrix, LPOptimize → dispatcher.

| Khóa hoặc nhánh | Khai báo trong mã |
| --- | --- |
| `id` | `default:n={}` |
| `solve` | `choice:` |
| `solve/true` | `code:n=\bool_set_true:N\l__lpcompute_solve_bool` |
| `solve/false` | `code:n=\bool_set_false:N\l__lpcompute_solve_bool` |
| `solve/unknown` | `code:n=\__lpcompute_fail:nn{invalid-syntax}{solve=#1}` |
| `unknown` | `code:n=\__lpcompute_fail:nn{unknown-key}{\l_keys_key_str}` |

#### `lpcompute/system`

LPSystem → stage_system → solve_system.

| Khóa hoặc nhánh | Khai báo trong mã |
| --- | --- |
| `eq` | `tl_set:N=\l__lpcompute_input_tl` |
| `vars` | `tl_set:N=\l__lpcompute_vars_tl` |
| `param` | `tl_set:N=\l__lpcompute_param_tl` |
| `method` | `code:n=\__lpcompute_option:nn{method}{#1}` |
| `show-steps` | `code:n=\__lpcompute_option:nn{show-steps}{#1}` |
| `show-keys` | `code:n=\__lpcompute_option:nn{show-keys}{#1}` |
| `unknown` | `code:n=\__lpcompute_fail:nn{unknown-key}{\l_keys_key_str}` |

#### `lpcompute/ineq_system`

LPIneqSystem → stage_ineq_system → solve_ineq_system.

| Khóa hoặc nhánh | Khai báo trong mã |
| --- | --- |
| `ineq` | `tl_set:N=\l__lpcompute_input_tl` |
| `vars` | `tl_set:N=\l__lpcompute_vars_tl` |
| `window` | `code:n=\__lpcompute_option:nn{window}{#1}` |
| `vertex-labels` | `code:n=\__lpcompute_option:nn{vertex-labels}{#1}` |
| `explain` | `code:n=\__lpcompute_option:nn{explain}{#1}` |
| `unknown` | `code:n=\__lpcompute_fail:nn{unknown-key}{\l_keys_key_str}` |

#### `lpcompute/objective`

LPObjective → stage_objective → solve_objective.

| Khóa hoặc nhánh | Khai báo trong mã |
| --- | --- |
| `expr` | `tl_set:N=\l__lpcompute_input_tl` |
| `vars` | `tl_set:N=\l__lpcompute_vars_tl` |
| `unknown` | `code:n=\__lpcompute_fail:nn{unknown-key}{\l_keys_key_str}` |

#### `lpcompute/matrix`

LPMatrix → stage_matrix → solve_matrix_op.

| Khóa hoặc nhánh | Khai báo trong mã |
| --- | --- |
| `entries` | `tl_set:N=\l__lpcompute_input_tl` |
| `rows` | `tl_set:N=\l__lpcompute_rows_tl` |
| `cols` | `tl_set:N=\l__lpcompute_cols_tl` |
| `op` | `code:n=\__lpcompute_option:nn{op}{#1}` |
| `a` | `code:n=\__lpcompute_option:nn{a}{#1}` |
| `b` | `code:n=\__lpcompute_option:nn{b}{#1}` |
| `scalar` | `code:n=\__lpcompute_option:nn{scalar}{#1}` |
| `power` | `code:n=\__lpcompute_option:nn{power}{#1}` |
| `print` | `code:n=\__lpcompute_option:nn{print}{#1}` |
| `unknown` | `code:n=\__lpcompute_fail:nn{unknown-key}{\l_keys_key_str}` |

#### `lpcompute/opt`

LPOptimize → stage_opt → solve_simplex_twod.

| Khóa hoặc nhánh | Khai báo trong mã |
| --- | --- |
| `region` | `code:n=\__lpcompute_option:nn{region}{#1}` |
| `obj` | `code:n=\__lpcompute_option:nn{obj}{#1}` |
| `goal` | `code:n=\__lpcompute_option:nn{goal}{#1}` |
| `domain` | `code:n=\__lpcompute_option:nn{domain}{#1}` |
| `show-table` | `code:n=\__lpcompute_option:nn{show-table}{#1}` |
| `unknown` | `code:n=\__lpcompute_fail:nn{unknown-key}{\l_keys_key_str}` |

#### `lpcompute/access`

LPPrint, LPGet → access_read; LPVal có parser mở rộng riêng.

| Khóa hoặc nhánh | Khai báo trong mã |
| --- | --- |
| `id` | `tl_set:N=\l__lpcompute_access_path_tl` |
| `into` | `tl_set:N=\l__lpcompute_access_into_tl` |
| `fmt` | `choice:` |
| `fmt/unknown` | `code:n=\__lpcompute_fail:nn{invalid-syntax}{fmt=#1}` |
| `fmt/frac` | `code:n=\tl_set:Nn\l__lpcompute_access_fmt_tl{frac}` |
| `fmt/dec` | `code:n=\tl_set:Nn\l__lpcompute_access_fmt_tl{dec}` |
| `fmt/mixed` | `code:n=\tl_set:Nn\l__lpcompute_access_fmt_tl{mixed}` |
| `unknown` | `code:n=\__lpcompute_fail:nn{unknown-key}{\l_keys_key_str}` |

Khóa TikZ dùng keyval_parse:NNn với danh sách cho phép, không tạo họ l3keys. Khóa trần chỉ chấp nhận với Boolean. Resolver xử lý `band-width` như bí danh của `hatch-width` tại từng cấp cấu hình.

| Khóa | Mặc định cơ sở |
| --- | --- |
| `theme` | Rỗng · kế thừa theme của khung nếu có |
| `print` | `false` · kiểm soát kiểu in xám |
| `canvas-style` | Rỗng |
| `support-line-style` | `red!70!black,dash pattern=on 5pt off 2pt` |
| `badge-style` | `font=\small\bfseries,draw=black!60,fill=white,rounded corners=2pt,inner sep=2pt` |
| `gradient-mode` | `data` |
| `level-mode` | `all` |
| `id` | Rỗng hoặc do lệnh quyết định |
| `preset` | Rỗng hoặc do lệnh quyết định |
| `style` | Rỗng hoặc do lệnh quyết định |
| `window` | `auto` |
| `window-padding` | `25` |
| `width` | `auto` |
| `height` | `auto` |
| `max-width` | `\linewidth` |
| `max-height` | `.75\textheight` |
| `x-unit` | `auto` |
| `y-unit` | `auto` |
| `auto-origin` | `false` |
| `aspect-ratio` | `equal` |
| `axes` | `true` |
| `grid` | `false` |
| `tick-step` | `auto` |
| `stagger-ticks` | `true` |
| `caption` | Rỗng hoặc do lệnh quyết định |
| `align` | `left` |
| `show-intercepts` | `false` |
| `exclude-mode` | `full-hatch` |
| `hatch-width` | `3.5mm` |
| `band-width` | Bí danh của `hatch-width` |
| `mode` | `both` |
| `boundary-mode` | `constraints` |
| `skip-axes-hatch` | `true` |
| `line-labels` | `id` |
| `show-vertices` | `true` |
| `vertex-labels` | `name` |
| `show-projections` | `true` |
| `export-coords` | `true` |
| `axis-style` | `->,semithick,black` |
| `grid-style` | `gray!25,thin` |
| `line-style` | `thick,black` |
| `strict-line-style` | `thick,densely dashed,black` |
| `hatch-style` | Rỗng hoặc do lệnh quyết định |
| `hatch-colors` | `black!45,black!50,black!45,black!50` |
| `region-style` | `fill=black!6` |
| `vertex-style` | `circle,draw=black,fill=black,inner sep=1.25pt` |
| `vertex-label-style` | `font=\small,fill=white,fill opacity=.85,text opacity=1,inner sep=1.5pt` |
| `line-label-style` | `font=\small,fill=white,fill opacity=.85,text opacity=1,inner sep=1.5pt` |
| `proj-style` | `thin,densely dashed,gray` |
| `tick-label-style` | `font=\scriptsize,inner sep=1pt,fill=white` |
| `intersection-label` | `M` |
| `eq` | Rỗng hoặc do lệnh quyết định |
| `param` | `m` |
| `vars` | `x,y` |
| `values` | Rỗng hoặc do lệnh quyết định |
| `show-pivot` | `true` |
| `step` | Rỗng hoặc do lệnh quyết định |
| `title` | Rỗng hoặc do lệnh quyết định |
| `show-gradient` | `true` |
| `levels` | `0,max,min` |
| `level-line-style` | `dashed,red!75!black,thick` |
| `optimal-line-style` | `very thick,red` |
| `highlight-optimal` | `true` |
| `label-values` | `true` |
| `filter` | `feasible` |
| `point-style` | `circle,fill=blue!75!black,inner sep=1.2pt` |
| `show-coords` | `false` |
| `optimize-obj` | Rỗng hoặc do lệnh quyết định |
| `count-into` | Rỗng hoặc do lệnh quyết định |
| `points` | Rỗng hoặc do lệnh quyết định |
| `auto-verify` | `true` |
| `pass-style` | `text=green!40!black` |
| `fail-style` | `text=red!75!black` |
| `prefix` | Rỗng hoặc do lệnh quyết định |
| `line-<i>-style` | Không đặt; i là số nguyên dương |

| Điểm phân nhánh | Giá trị |
| --- | --- |
| solve | true, false |
| vars hệ | auto hoặc danh sách biến |
| method | gauss, cramer, inverse |
| show-steps / explain / show-table | true kích hoạt; false hoặc bỏ qua không in |
| show-keys | 580, 880 kích hoạt; none hoặc bỏ qua không in |
| op | add, sub, mul, smul, power, transpose, det, inv, rank, trace |
| print | none, pmatrix, bmatrix, vmatrix |
| goal | max, min, both |
| domain | real, integer |
| fmt | frac, dec, mixed |
| style miền | textbook, compact |
| style bảng đỉnh | standard, compact |
| highlight | both, max, min, none |
| sep | semicolon, comma |
| style Gauss | augmented, system |
| style biện luận | textbook, cases |
| type ma trận | pmatrix, bmatrix, vmatrix, Vmatrix |
| annotate / show-determinants | true, false |
| model | 580, 880 |
| display | boxed, inline |
| style hóa học | equation, system |
| preset | sgk-vietnam, exam-bw, modern-color, beamer-slide |
| aspect-ratio | equal, auto |
| align | left, center, right |
| exclude-mode | full-hatch, band, complement, none |
| mode | exclude-hatch, feasible-fill, both |
| boundary-mode | constraints, feasible |
| line-labels | id, eq, none |
| vertex-labels TikZ | name, coords, both, none |
| step | k, 1..k, beamer |
| levels | số hữu tỉ, max, min, all-vertices |
| filter | feasible, interior, boundary |
| window / tick-step | auto hoặc hai khoảng trục / auto, none hoặc hai bước trục |
| Boolean TikZ | true, false; dạng khóa trần được đọc là true |



<a id="dev-4-contracts"></a>
<a id="drivers"></a>
## 4. Hợp đồng Truy xuất L5 & Giao tiếp Driver (`Backend ↔ Drivers`)

<a id="driver-contract"></a>
### Đọc backend và cách ly hình

Bề mặt công khai dành cho tích hợp là \LPVal, \LPGet, \LPPrint và bảng schema ở trên. Không có giao thức version riêng cho driver, kiểm tra phiên bản bằng thông tin \ProvidesExplPackage và cơ chế LaTeX thông thường. Không có cam kết Zero-NaN riêng: zero hữu tỉ là 0, trường chưa có mở rộng rỗng, trạng thái không bị chặn biểu diễn bằng mã trạng thái thay vì số vô cực. Driver ngoài cần kiểm tra trạng thái trước khi đọc giá trị. Driver trong gói dùng prop nội bộ, không biến chúng thành ABI công khai. 
   
TikZ lưu cửa sổ và biến đổi theo độ sâu hình trong prop toàn cục tái sử dụng, làm sạch ở hook bắt đầu hình; mặc định cấu hình gán cục bộ, mẫu đặt tên gán toàn cục. Cấu hình áp theo preset → mặc định → mẫu → lần gọi. Lớp sau kế thừa khung; trục và lưới chỉ lặp khi được yêu cầu tại lần gọi. Tọa độ xuất dùng chung phép biến đổi, không làm lớn bounding box; count-into được gán trong nhóm gọi sau khi đóng lớp vẽ. PGF có giới hạn dịch chuyển nên ánh xạ tọa độ số thô không được cài khi phép dịch quá lớn; tọa độ tên vẫn dùng đường quy đổi nội bộ. Không có table-driver độc lập; trình bày bảng thuộc pedagogy.

<a id="dev-5-diagnostics"></a>
<a id="verification"></a>
## 5. Hệ thống Chẩn đoán (`l3msg`), Tương thích & Mở rộng

<a id="messages"></a>
### Toàn bộ mã l3msg

| Mã | Tác nhân hoặc mức độ |
| --- | --- |
| `duplicate-id` | ID đối tượng đã có hoặc tên tọa độ đã dùng trong hình. |
| `invalid-id` | ID hoặc tên tọa độ không qua kiểm tra cú pháp. |
| `missing-id` | Lệnh cần ID nhưng không nhận được đích. |
| `dual-target-conflict` | Đích được truyền cả trong ngoặc nhọn lẫn id=. |
| `unknown-id` | ID, mẫu vẽ hoặc đối tượng tham chiếu không tồn tại hoặc sai loại. |
| `unsolved-object` | Đối tượng tham chiếu hay trường kết quả còn chờ giải. |
| `unknown-key` | Khóa không thuộc bộ nhận tại điểm gọi. |
| `missing-required-key` | Thiếu dữ liệu đầu vào, toán hạng hoặc khung tường minh cần thiết. |
| `conflicting-keys` | Các khóa hoặc tham chiếu không tương thích, như entries và op. |
| `division-by-zero` | Mẫu hoặc số chia bằng 0. |
| `nonlinear-expression` | Hạng tử không thuộc ngữ pháp affine. |
| `matrix-dim-mismatch` | Kích thước nhập hoặc kích thước toán hạng không khớp. |
| `matrix-not-square` | Tác vụ yêu cầu ma trận vuông. |
| `matrix-singular` | Nghịch đảo không tồn tại. |
| `cramer-not-applicable` | Cramer/inverse của hệ yêu cầu hệ vuông khả nghịch. |
| `casio-unsupported-size` | Hệ không phải hệ số 2–4 ẩn với cùng số phương trình. |
| `chem-ambiguous-balance` | Không có đúng một tỉ lệ hệ số dương. |
| `tikz-invalid-context` | Sai ngữ cảnh hình, tùy chọn bao hình hoặc Beamer. |
| `tikz-conflicting-window` | Khung tường minh khác khung đã thiết lập. |
| `invalid-property` | Trường không tồn tại hoặc đường mức yêu cầu không khả dụng. |
| `short-answer-overflow` | Khai báo dự trù; không có tác nhân gọi trong bản này. |
| `invalid-number` | Chuỗi không phải số hợp lệ hoặc vi phạm miền số. |
| `invalid-syntax` | Sai cú pháp, giá trị lựa chọn hay cấu hình lệnh. |
| `solver-unavailable` | Không tìm thấy hook giải ứng với kiểu bản ghi. |
| `tikz-degenerate-line` | Cảnh báo; bỏ một mẫu đường có pháp tuyến bằng 0, tiếp tục các mẫu khác. |

Hàm báo lỗi đặt cờ giao dịch và phát msg_error. Một số lỗi xuất hiện sau commit khi xử lý trình bày hoặc trong lúc vẽ, nên có thể còn nội dung đã in trong hình. Cảnh báo mẫu suy biến không đặt cờ hủy. Lỗi TikZ/LaTeX gốc ngoài danh mục l3msg có thể xuất hiện khi người gọi truyền khóa style gốc không hợp lệ.

### Theme và mặt tối ưu

`\LPDefineTheme` ghi prop kiểu toàn cục theo tên. `\LPTheme` thay giá trị mặc định theo nhóm. Resolver hợp nhất theo thứ tự preset, theme, thiết lập mặc định, style đã đặt tên và lời gọi. Mốc `print=true` áp lại kiểu đơn sắc ở cuối. Adapter Cornell nhận kích thước qua tham số công khai và ánh xạ bốn màu Cornell khi các tên màu tồn tại.

`\__lpcompute_tikz_face:` tái dùng phép đổi biến của solver rồi cắt tại mức tối ưu bằng số hữu tỉ. Hợp đồng nội bộ gồm loại mặt, hai cận tham số có thể vô hạn và hai cờ đầu mở. Điểm đại diện đọc từ đối tượng tối ưu. Đoạn nhìn thấy được cắt riêng theo viewport để đầu mút do viewport không bị hiểu là đầu mút toán học. `\__lpcompute_tikz_gradient:` sử dụng basis vật lý của frame để đổi hướng pháp tuyến và kiểm va chạm trước khi vẽ.

---

<a id="dev-6-coverage"></a>
<a id="coverage"></a>
## 6. Bảng Xác nhận Độ phủ & Quy trình Kiểm chứng (`QA`)

### 6.1. Đối chiếu kiểm kê

| Đơn vị đếm | Mã nguồn | Kiểm kê |
| --- | --- | --- |
| Lệnh công khai (`\LinAlg*` + `\LP*`) | 60 | 60 |
| Môi trường do gói đăng ký | 0 | 0 |
| Lệnh TikZ và cấu hình đồ họa | 13 | 13 |
| Lệnh trình bày và ứng dụng | 8 | 8 |
| Họ l3keys | 9 | 9 |
| Khóa cấp một l3keys, tính theo từng họ | 45 | 45 |
| Khóa TikZ tĩnh và mẫu động | 74 + 1 | 74 + 1 |
| Mã l3msg | 25 | 25 |
| Nhóm enum/nhánh trong bảng phân loại | 34 | 34 |

100% trong bảng được tính theo tên khai báo hoặc mẫu khóa, không nhân số giá trị i/j/var/name. Bảng trường bao gồm khóa động theo họ và metadata mà mã ghi. Danh mục chữ ký bao gồm các định nghĩa riêng trích được, các biến thể khai báo từ chúng và biến bộ đệm do mô-đun cấp phát. T12 trong qa/lint_dag.py kiểm tra phụ thuộc và việc cách ly số thực/đồ họa.


| Hiện vật đếm được | Số lượng |
| --- | --- |
| Mô-đun nguồn .code.tex | 12 |
| Định nghĩa hàm riêng và khai báo điều kiện cơ sở | 458 |
| Khai báo biến/hằng riêng | 411 |
| Khóa l3keys cấp một | 45 |
| Handler lựa chọn có dấu / kể cả các nhánh báo lỗi | 13 |
| Handler unknown cấp họ | 9 |
| Giá trị hợp lệ do các nhánh l3keys lựa chọn đăng ký | 9 |
| Tên/mẫu đường dẫn phân biệt trong bảng thuộc tính | 101 |


Các mẫu đường dẫn dùng chung giữa hai kiểu chỉ đếm một lần. Tên mẫu là đơn vị đếm, không phải số bản ghi khi chạy. Các lựa chọn trong bộ đọc TikZ và bộ giải được nhóm theo điểm định tuyến ở phần 4.

Cổng kiểm chứng tài liệu đã đối chiếu 27 mục lệnh và các neo liên kết. Kiểm tra phân tầng T12 đạt. Bộ ví dụ trong User Reference gồm 31 tài liệu đã biên dịch trên pdfLaTeX, XeLaTeX và LuaLaTeX. Log của ba kịch bản xác nhận các giá trị lần lượt là 13/200/20 cho diện tích/cực đại/điểm nguyên, (1;2) cho cặp nghiệm hệ số và hai hàng (2;5), (6;9) cho tích ma trận.

### Kiến trúc Driver L1 & Cầu nối `.cls` (`design-015`)
- **Entry-point L1:** Hỗ trợ options `draw`, `nodraw` (mặc định), `table`, `all` với guard chống nạp trùng.
- **Theme Registry & `class-sync`:** Cung cấp `\LinAlgTheme` (local), `\LinAlgTheme*` (global), `\LinAlgDefineTheme{<tên>}[<base>]{<keys>}` với chuẩn hóa `_` → `-` (catcode-safe qua `l3str`), fallback `\providecolor{tc*}`, và hook `begindocument` kiểm tra `\tcClassThemeActive`.
