# Plan 010 · Phụ lục B: Đặc tả lõi `tccore`

Mỗi mục là một thẻ R2. "Chép" nghĩa là lấy tệp từ tag `compute-ref-2026-12-22` bằng
`git show compute-ref-2026-12-22:"TeX Packages/TeX-Compute Library/core/src/<tệp>"`, giữ nguyên mọi hàm đã có
(tên, chữ ký, hành vi), rồi chỉ thêm hoặc sửa đúng những gì ghi ở đây.

Quy ước trong bảng: **EXP** = mở rộng được (dùng được trong `\tl_set:Ne`, `\int_eval:n`); **PROT** = `protected`, có phép gán.
Mọi điều kiện ghi `...TF` có đủ ba dạng `T`, `F`, `TF` (quy ước expl3), ví dụ `\tc_object_if_ok:T`.
Dạng lưu của phân số luôn là `{p}{q}`: `q > 0`, không có ước chung. Số nguyên lớn là chuỗi chữ số có thể có dấu `-`, không có số 0 ở đầu.

---

## B1 · `package.toml` của lõi và tệp vào (R2-01)

`core/package.toml`:

```toml
name    = "tccore"
prefix  = "TC"
meaning = "Lõi chung của TeX-Compute Library"
draw    = true
modules = ["msg", "number", "bigint", "rat", "surd", "value", "parse", "setup", "command",
           "store", "object", "expr", "eval", "lua", "theme", "draw"]
themes  = ["default", "sgk-vietnam", "cornell-pastel", "handwriting-sketch", "chalkboard-edu", "class-sync"]
```

Lõi không có `[objects]`. `tcgen` sinh `src/tccore.dtx`: nạp các module theo đúng thứ tự trên; tùy chọn `draw` nạp `tccore-draw` (và TikZ). Lệnh `\TC...` của lõi viết tay trong `tccore-command.dtx` (chỉ lõi được dùng `\NewDocumentCommand`).

---

## B2 · `msg` (R2-02)

Chép `tccore-msg.dtx`. Giữ `\tc_msg_new:nnnn {module}{name}{vi}{en}` và `\tc_msg_report:nnn`, `\tc_msg_report:nnnn`.

Thêm thông báo chuẩn (đủ danh mục ở design-001 mục 11): `wrong-type` (đối số: id, kiểu có, kiểu cần), `not-solved` (đối số: id), `not-implemented` (đối số: tên lệnh; dùng cho stub, không bao giờ còn ở bản phát hành).

Test bắt buộc `msg-01`: mỗi thông báo chuẩn hiện một lần ở `vi` và một lần ở `en`; `on-error = warning` và `silent`.

---

## B3 · `number` (R2-03)

Chép nguyên `tccore-number.dtx`. Không thêm gì.
Test bắt buộc `number-01`: đọc số nguyên, thập phân dấu `.` và `,`, phân số, số âm, đầu vào sai; làm tròn nửa xa 0; định dạng `vi`, `en`.

---

## B4 · `bigint` (R2-04, mức M)

Chép `tccore-bigint.dtx`. Thêm `\tc_bigint_pow:nn {a}{k}` (EXP, `k` là `int` ≥ 0).

Tăng tốc nhân: tách chữ số thành khối 4 chữ số, nhân khối bằng `\int_eval:n`, cộng dồn có nhớ. Chỉ thay cài đặt bên trong `\tc_bigint_mul:nn`; kết quả phải giống hệt bản cũ.

Đo trước và sau bằng `core/bench/solve.tex` (bài `bigint`: 50! và C(200,100)); ghi số đo vào CHANGELOG của lõi. Không nhanh hơn thì giữ bản cũ và ghi lại số đo.

Oracle: `core/oracle/bigint.py`, 500 ca ngẫu nhiên (độ dài 1 đến 120 chữ số, có dấu), so `add sub mul divmod gcd pow` với số nguyên Python.

---

## B5 · `rat` (R2-05)

Chép `tccore-rat.dtx`. Thêm, mọi hàm EXP, đối số dạng `{p}{q}`:

| Hàm | Kết quả |
| :--- | :--- |
| `\tc_rat_neg:n`, `\tc_rat_abs:n` | `{p}{q}` |
| `\tc_rat_sign:n` | `-1`, `0`, `1` |
| `\tc_rat_pow:nn {r}{k}` | `r^k`, `k` nguyên (âm được, khác 0 khi `r = 0`) |
| `\tc_rat_floor:n` | số nguyên lớn nhất ≤ r |
| `\tc_rat_if_zero:nTF`, `\tc_rat_if_integer:nTF` | điều kiện EXP |

Biến thể bắt buộc (gói dùng với biến `tl`): `\tc_rat_add:VV`, `\tc_rat_sub:VV`, `\tc_rat_mul:VV`, `\tc_rat_div:VV`, `\tc_rat_cmp:VV`, `\tc_rat_pow:Vn`, `\tc_rat_neg:V`, `\tc_rat_abs:V`, `\tc_rat_sign:V`, `\tc_rat_floor:V`, `\tc_rat_if_zero:VTF`, `\tc_rat_if_integer:VTF`. Gói không tự sinh biến thể cho hàm lõi.

Oracle `core/oracle/rat.py`: 500 ca với `fractions.Fraction`.

---

## B6 · `surd` (R2-06)

Chép nguyên `tccore-surd.dtx`. Test `surd-01` như bản tham khảo.

---

## B7 · `value` (R2-07, mức M, mới)

Một chỗ duy nhất biết mỗi kiểu giá trị được đọc, lưu, in thế nào (design-001 mục 7.2). Kiểu: `int`, `rat`, `surd`, `real`, `bool`, `text`, `point`, `expr`, `list<T>` (T là một trong các kiểu trước).

| Hàm | Loại | Việc |
| :--- | :--- | :--- |
| `\tc_value_read:nnNTF {kiểu} {chữ của người dùng} <tl>` | PROT | Đọc và chuẩn hóa thành dạng lưu; F khi sai (không báo lỗi; người gọi báo `bad-input`) |
| `\tc_value_val:nn {kiểu} {dạng lưu}` | EXP | Dạng *Val* |
| `\tc_value_decimal:nnn {kiểu} {dạng lưu} {số chữ số}` | EXP | Thập phân làm tròn (chỉ `int rat surd real`) |
| `\tc_value_fp:nn {kiểu} {dạng lưu}` | EXP | Số thập phân 16 chữ số có nghĩa, dùng cho tọa độ vẽ (`int rat surd real`) |
| `\tc_value_print:nnn {kiểu} {dạng lưu} {khóa in}` | PROT | In dạng *Print*; khóa in: `decimals`, `form`, `locale` |
| `\tc_value_count:nn {kiểu} {dạng lưu}` | EXP | Số phần tử của `list<T>` |
| `\tc_value_item:nnn {kiểu} {dạng lưu} {k}` | EXP | Phần tử thứ k (từ 1) của `list<T>` |

Biến thể bắt buộc: `\tc_value_val:nV`, `\tc_value_decimal:nVn`, `\tc_value_fp:nV`, `\tc_value_print:nVn`, `\tc_value_count:nV`, `\tc_value_item:nVn`.

Dạng lưu:

| Kiểu | Dạng lưu |
| :--- | :--- |
| `int` | chuỗi chữ số, có thể có `-` |
| `rat` | `{p}{q}` |
| `surd` | dạng chuẩn của `tccore-surd` |
| `real` | kết quả `\fp_to_tl:n` |
| `bool` | `1` hoặc `0` |
| `text` | chuỗi (`\tl_to_str:n`) |
| `point` | `{x}{y}` hoặc `{x}{y}{z}`, mỗi thành phần là `{p}{q}` |
| `expr` | dạng chuẩn của `\tc_expr_normalize:nN` |
| `list<T>` | `{e1}{e2}...`, mỗi phần tử ở dạng lưu của T |

`form` của `\tc_value_print:nnn`: `auto` (phân số nếu không nguyên, số nguyên nếu nguyên), `fraction`, `mixed` (hỗn số), `decimal` (cần `decimals`), `percent` (nhân 100, thêm `\%`).

Oracle `core/oracle/value.py`: 300 ca mỗi kiểu số, so dạng *Val* và *decimal*.
Test bắt buộc `value-01`: mọi kiểu × mọi dạng; `list<rat>` với `count` và `item`; đọc sai trả F.

---

## B8 · `parse` (R2-08)

Chép `tccore-parse.dtx`. Đọc khóa theo kiểu bằng `\tc_value_read:nnNTF`; các kiểu không phải giá trị (`choice`, `id`, `ref`, `macro`, `map<T>`) cài ở đây:

| Hàm | Việc |
| :--- | :--- |
| `\tc_parse_key:nnnN {kiểu} {lựa chọn} {chữ} <tl>` | Đọc giá trị một khóa; sai thì báo `bad-input` (kèm "Cần …" theo kiểu) và để `<tl>` rỗng |
| `\tc_parse_ref:nNN` (đã có) | `id.trường(.k)*` |
| `\tc_parse_map:nnN {kiểu T} {chữ} <prop>` | `map<T>`: giữ thứ tự viết; tên trùng báo `bad-input` |

Mọi đầu vào đọc qua `\tl_to_str:n` trước khi tách (chống ký tự hoạt động của `babel`).
Test bắt buộc `parse-01`: mỗi kiểu khóa một ca đúng và một ca sai; `babel` tiếng Pháp (dấu `;` hoạt động).

---

## B9 · `setup`, `command` (R2-09)

Chép `tccore-setup.dtx`, `tccore-command.dtx`. Giữ `\tc_command_new:nnn {Tên} {danh sách khóa} {mã}`: khóa có `!` là bắt buộc.

Thêm (cho mã T2 đọc khóa của lệnh đang chạy):

| Hàm | Loại | Việc |
| :--- | :--- | :--- |
| `\tc_key_get:nN {khóa} <tl>` | PROT | Giá trị đã đọc theo kiểu (dạng lưu); rỗng nếu không có |
| `\tc_key_if_given:nTF {khóa}` | PROT | Khóa có được viết tại lệnh (không tính mặc định) |
| `\tc_key_item:n {khóa}` | EXP | Như `\tc_key_get:nN` nhưng mở rộng được |

Khai báo khóa (gọi từ tệp sinh `tccore-keys`): `\tc_setup_key:nnn {tên} {kiểu} {mặc định}` (đã có) và `\tc_setup_choices:nn {tên} {lựa chọn, ...}` (mới, cho kiểu `choice`).

`\tc_command_new:nnn` đọc kiểu mỗi khóa từ bảng do `tcgen` sinh vào `tccore-keys.code.tex` (sinh từ `keys.toml`, mục C2.3).

Lệnh chung `\<P>Setup`, `Scope`, `\<P>Val`, `\<P>Get`, `\<P>Print`, `\<P>Clear`, `\<P>Show`, `\<P>Export` được sinh bởi `\tc_command_prefix:n {P}` (đã có, thêm `Show`, `Export`).

`\<P>Show{ id = X }` ghi vào log, theo thứ tự trường được ghi, mỗi dòng `X.<trường> = <dạng Val>`, bắt đầu bằng `X.type` và `X.state`. Id chưa có: thông báo `unknown-id`. `\<P>Show{ command = <Tên> }` ghi mỗi khóa một dòng `<Tên>.<khóa> : <kiểu> = <mặc định>`. `\<P>Export{ id, file }` ghi một tệp JSON `{ "type": ..., "fields": { "<trường>": "<dạng Val>" } }`.

Test bắt buộc `command-01`: khóa lạ (gợi ý tên gần), khóa lặp, thiếu khóa, đảo thứ tự, ưu tiên K8 đủ năm tầng.

---

## B10 · `store`, `object` (R2-10, mức M)

Chép `tccore-store.dtx` nguyên vẹn. Thêm module mới `tccore-object.dtx`:

| Hàm | Loại | Việc |
| :--- | :--- | :--- |
| `\tc_object_declare:nnn {Kiểu} {trường kết quả} {trường đọc khi vẽ}` | PROT | `tcgen` gọi một lần mỗi kiểu, để kiểm O2 lúc chạy |
| `\tc_object_begin:nnnn {Kiểu} {mode} {Tên lệnh} {khóa nhập}` | PROT | Mở giao dịch. `mode` = `define`, `solve`, `draw` (bảng dưới) |
| `\tc_object_if_input:TF` | PROT | `solve` có ít nhất một khóa nhập được viết |
| `\tc_object_require:n {danh sách khóa}` | PROT | Báo `missing-key` cho khóa thiếu |
| `\tc_object_get:nN {trường} <tl>` | PROT | Đọc từ bộ đệm, rồi từ kho; không có: `unknown-field` |
| `\tc_object_item:n {trường}` | EXP | Như trên, không báo lỗi; rỗng nếu không có |
| `\tc_object_put:nn {trường} {dạng lưu}`, `:ne`, `:nV` | PROT | Ghi vào bộ đệm; ở chế độ `debug`, trường chưa khai báo thì báo lỗi |
| `\tc_object_fail:nn {thông báo} {đối số}`, `:nnn` | PROT | Báo lỗi theo `on-error`; đánh dấu giao dịch hỏng |
| `\tc_object_if_ok:TF` | PROT | Giao dịch chưa hỏng |
| `\tc_object_limit:nn {khóa} {tối đa}` | PROT | Khóa (kiểu `int`, hoặc số phần tử của `list`, `map`) lớn hơn tối đa: `limit-exceeded`. Khóa `limit` của lệnh, nếu có, thay **mọi** tối đa của lệnh đó |
| `\tc_object_commit:` | PROT | Chưa hỏng: chép bộ đệm vào kho bằng `\tc_store_set:nN`, đặt `state`; hỏng: bỏ bộ đệm, kho không đổi |
| `\tc_object_id:`, `\tc_object_type:` | EXP | Id, kiểu của giao dịch đang mở |

Ba chế độ của `\tc_object_begin:nnnn`:

| Chế độ | Làm |
| :--- | :--- |
| `define` | Đọc khóa `id`; bộ đệm mới có `type`, `state = defined` |
| `solve` | Có khóa nhập: như `define` (rồi vỏ lệnh gọi hàm `define`); không có: nạp đối tượng từ kho. Id chưa có: `unknown-id`; khác kiểu: `wrong-type`. Cuối giao dịch: `state = solved` |
| `draw` | Chưa nạp `[draw]`: `driver-missing`. Nạp đối tượng chỉ đọc; chưa giải: `not-solved`. `\tc_object_put` bị cấm (lỗi) |

Giao dịch không lồng nhau: mở khi đang mở là lỗi lập trình (`\msg_error` của lõi, không phải thông báo người dùng).

Test bắt buộc `object-01`: ba chế độ; mỗi lỗi; kho không đổi sau lỗi (O7); `Solve` có khóa nhập và không có; ghi trường chưa khai ở chế độ `debug`.

---

## B11 · `expr` (R2-11)

Chép nguyên `tccore-expr.dtx` (ngữ pháp design-001 mục 8.3). Oracle 1.000 biểu thức như bản tham khảo.

---

## B12 · `eval`, `lua` (R2-12)

Chép `tccore-eval.dtx`, `tccore-lua.dtx`. Thêm hai hàm, cả hai có nhánh Lua và nhánh TeX:

| Hàm | Việc |
| :--- | :--- |
| `\tc_expr_table:nnnnN {biểu thức} {biến} {từ, đến} {số bước} <seq>` | Dãy giá trị `real` cách đều (dùng cho vẽ đồ thị và bảng số liệu) |
| `\tc_expr_root:nnnnN {biểu thức} {biến} {a, b} {dung sai} <tl>` | Một nghiệm trong `[a, b]` bằng chia đôi; không đổi dấu: `no-solution` |

Test bắt buộc `eval-01`: mỗi hàm, hai nhánh, so theo P4; `slow-loop`.

---

## B13 · `theme` (R2-13)

Chép `tccore-theme.dtx`. Bỏ mọi vai trò, token liên quan `explain`, `table`, `palette` (đã bỏ ở tag; kiểm lại). Danh mục vai trò của lõi:

```text
line, point, fill, label, axis, axis.tick, axis.label, grid, curve, node, edge, bar, legend,
tree.node, tree.edge, tree.label, venn.set, venn.universe, karnaugh.cell, karnaugh.group,
graph.node, graph.edge, graph.edge.highlight, graph.label,
chart.bar, chart.line, chart.axis, chart.series.1 … chart.series.6,
plot.function, plot.tangent, plot.asymptote, plot.region, region, vertex, point.test
```

Vai trò riêng của gói khai ở `[roles]` của gói; `tcgen` sinh lời gọi `\tc_theme_new_role:nn`.
Test bắt buộc `theme-01` (như tag), `theme-02`: kế thừa theo tên qua bốn tầng.

---

## B14 · `draw` (R2-14, mức M, mới)

Cài các hàm của design-001 mục 9.1, đúng tên và chữ ký ở đó. Mỗi hàm:

1. Tra vai trò: `\tc_theme_role:nN {vai trò} <tl>` → tùy chọn TikZ.
2. Chạy hook `tc/draw/<vai trò>/before`.
3. Có bộ vẽ thay thế (`\tc_theme_renderer:nNTF`): gọi nó với tham số theo tên (`x`, `y`, `x2`, `y2`, `text`, `role`), rồi dừng.
4. Không có: sinh lệnh TikZ (`\draw`, `\fill`, `\node`) với tùy chọn của vai trò.
5. Chạy hook `.../after`.
6. Chế độ ghi vết bật (`\tc_draw_trace:n { on }`): ghi một dòng vào log, dạng `draw <hàm> <vai trò> <đối số đã chuẩn hóa>`, tọa độ làm tròn 4 chữ số. Test vẽ của gói dùng các dòng này thay vì PDF.

Quy tắc chung:

- Tọa độ là số theo đơn vị dữ liệu (`\tc_value_fp:nn` cho ra số). `\tc_draw_begin:n` đặt tỉ lệ sao cho bề ngang cửa sổ bằng token `layout.figure`.
- `\tc_draw_line`, `\tc_draw_curve`, `\tc_draw_path` cắt theo cửa sổ.
- `\tc_draw_curve:nnnn` lấy mẫu qua `\tc_expr_table:nnnnN` (số điểm: token `layout.samples`, mặc định 101); điểm không xác định thì ngắt đường.
- Gọi hàm vẽ ngoài `\tc_draw_begin:n` … `\tc_draw_end:` là lỗi lập trình.
- `\tc_draw_load:` nạp TikZ (chỉ một lần). Tệp vào driver của gói (sinh) gọi hàm này.
- `\tc_draw_scope:n {mã}`: mở nhóm, áp khóa `theme`, `style` của lệnh `Draw` đang chạy, chạy mã, đóng nhóm.
- `\tc_draw_axes:n {x | y | xy}`: trục nào được vẽ; vạch và nhãn tự chọn bước 1, 2 hoặc 5 × 10^k sao cho có 4 đến 10 vạch.
- Biến thể `e` cho mọi đối số tọa độ (design-001 mục 9.1).

Tham khảo: cách `LinAlgCompute` trong tag vẽ miền, đường, điểm (`drivers/fastlinalg-draw*.dtx`), để giữ cùng kết quả hình.

Test bắt buộc `draw-01`: mỗi hàm một lần ở chế độ ghi vết; hook trước/sau; bộ vẽ thay thế; cắt theo cửa sổ; `mode = bw`.
Ảnh (`images.py`): `core/bench/figures.tex` vẽ mỗi hàm một lần với theme `default` và theme thử.

---

## B15 · Sáu theme (R2-15)

Chép `tctheme-<tên>.dtx` từ tag, mỗi thợ một tệp. Kiểm: chỉ dùng API công khai (`\TCDefineTheme`, `\TCStyle`); có giá trị cho mọi vai trò ở B13 (thiếu thì kế thừa, không lỗi); tương phản chữ/nền ≥ 4,5:1 (`images.py` đo).

---

## B16 · Chốt lõi (R2-16)

`core/bench/solve.tex` (bài: `bigint`, `rat`, `expr`, `eval`, `draw` ở chế độ ghi vết), `README.md`, `CHANGELOG.md` (số đo G2, bench), `l3build doc` không cảnh báo (CI). Xong khi bốn job của `core` xanh trên hai bản TeX Live.
