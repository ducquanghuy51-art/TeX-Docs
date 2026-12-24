# Changelog — tccore

## Chưa phát hành

### Hoàn thiện lõi (R2-01 đến R2-16)
- **R2-01** (`01daf4d`): Khởi tạo `package.toml` và tệp vào `src/tccore.dtx` sinh bởi `tools/tcgen.py`.
- **R2-02** (`1216ef0`): `tccore-msg.dtx` — bổ sung `wrong-type`, `not-solved`, `not-implemented`.
- **R2-03** (`aae754c`): `tccore-number.dtx` — đọc, làm tròn, định dạng số `vi`/`en`.
- **R2-04** (`1d4477c`): `tccore-bigint.dtx` — thêm `pow`, nhân theo khối 4 chữ số, oracle 500 ca.
- **R2-05** (`96e17fa`): `tccore-rat.dtx` — thêm `neg`, `abs`, `sign`, `pow`, `floor`, điều kiện và biến thể `V`.
- **R2-06** (`01d94d0`): `tccore-surd.dtx` — rút gọn căn thức chính xác.
- **R2-07** (`39de815`): `tccore-value.dtx` — ba dạng giá trị cho mọi kiểu, oracle 300 ca/kiểu.
- **R2-08** (`0182eec`): `tccore-parse.dtx` — đọc khóa an toàn với `babel`, `map<T>`, `ref`.
- **R2-09** (`d9cb165`): `tccore-setup.dtx`, `tccore-command.dtx` — `\tc_key_get:nN`, `\tc_key_if_given:nTF`, `Show`, `Export`.
- **R2-10** (`30cf863`): `tccore-store.dtx`, `tccore-object.dtx` — giao dịch `define`/`solve`/`draw`, rollback O7, `limit`, `debug`.
- **R2-11** (`2a3f03c`): `tccore-expr.dtx` — ngữ pháp biểu thức `design-001` §8.3.
- **R2-12** (`3ff83a3`): `tccore-eval.dtx`, `tccore-lua.dtx` — thêm `\tc_expr_table:nnnnN`, `\tc_expr_root:nnnnN`.
- **R2-13** (`688a198`): `tccore-theme.dtx` — bỏ `explain`/`table`/`palette`, đủ vai trò lõi B13; sửa `\tc_parse_keyval:nN`.
- **R2-14** (`ac41b53`): `tccore-draw.dtx` — lớp vẽ `design-001` §9.1, Liang–Barsky, hook, renderer, trace; miễn L6 trong `check.py`, sửa `tcgen.py`.
- **R2-15** (`068745e`): Sáu theme `tctheme-*.dtx` (tương phản `ink`/`canvas` 10.91:1 – 18.88:1).
- **R2-16**: Thêm `core/bench/solve.tex`, hoàn thiện `README.md` và `CHANGELOG.md`.

### Cổng (kiểm trên GitHub Actions, nhánh `rebuild`)
| Cổng | Kết quả |
| :--- | :--- |
| G1 (oracle) | `bigint`, `rat`, `value` `--self-test` và `oracle.py` đều đạt trên CI (`core-rest-latest`, run `51580701091`) |
| G2 (tốc độ nạp) | Đạt trong job `perf` (run `51580701091`, `status: success`) |
| G4 (bench `solve`) | Đã thêm `core/bench/solve.tex` (`bigint`, `rat`, `expr`, `eval`, `draw` trace) |
| G5–G6 (cài sạch, doc) | `l3build doc` (0 cảnh báo `Overfull \hbox`), `l3build ctan`, cài sạch đạt trên 3 engine (`pdftex`, `xetex`, `luatex`) |
| G7 (theme) | 6/6 theme dùng API công khai, tương phản ≥ 4,5:1 |

### Ghi chú cho R3 / R5
- `core/bench/figures.tex` và `tools/templates/tctheme-probe.code.tex` (cập nhật cú pháp `tokens={}`) sẽ đồng bộ khi bật kiểm ảnh chuẩn `images.py` cho lõi.
