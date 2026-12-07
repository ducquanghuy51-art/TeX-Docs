# Hạ Tầng Kiểm Thử Và Đo Lường Của `fastgeo` (Pha 0)

Thư mục này, cùng `tests/`, `testfiles/`, `bench/` và `build.lua`, là sản phẩm của **Pha 0** trong kế hoạch
[`evaluation/fix_evaluation_03_backend_strengths_weaknesses.md`](../evaluation/fix_evaluation_03_backend_strengths_weaknesses.md).
Mục đích: có thước đo *trước* khi sửa `fastgeo.sty`, để mọi thay đổi ở các pha sau được kiểm chứng và không gây hồi quy thầm lặng.

**Không công cụ nào ở đây sửa `fastgeo.sty` hay bất kỳ tệp có sẵn nào của dự án.** Mỗi lần biên dịch diễn ra trong một thư mục tạm
với *bản sao* của gói (chọn bằng `--sty`).

## 1. Bốn công cụ

| Công cụ | Lệnh | Kiểm tra cái gì | Chuẩn so sánh |
|---|---|---|---|
| **Bộ kiểm thử số học** (`qa/qa.py`) | `python qa/qa.py run` | Giá trị đúng, tỉ lệ 10⁻⁹…10⁹, suy biến/lỗi | **Giá trị tính độc lập** bằng Python (`qa/oracle.py`, số hữu tỉ chính xác) hoặc dạng đóng |
| **Hồi quy "golden"** (`qa/golden.py`) | `python qa/golden.py check` | Văn bản và hình raster của 57 tài liệu trong kho | Đầu ra đã ghi trong `qa/golden/` |
| **l3build** (`build.lua`) | `l3build check` | 5 kiểm thử nhật ký nhỏ trên pdfTeX, XeTeX, LuaTeX | Nhật ký chuẩn `testfiles/*.tlg` |
| **Đo hiệu năng** (`bench/bench.py`) | `python bench/bench.py` | Thời gian biên dịch và bộ nhớ chuỗi TeX | Số đo cơ sở trong `bench/results/` |

Yêu cầu: TeX Live (`pdflatex`, `xelatex`, `lualatex`, `l3build`), Python ≥ 3.9 với `Pillow`, và `pdftotext`, `pdftoppm` (poppler).

## 2. Bộ kiểm thử số học (`qa/qa.py`)

Mỗi tệp `.tex` trong `tests/correctness/`, `tests/scale/`, `tests/degenerate/` in các dòng `QA:<khóa>=<giá trị>` vào nhật ký TeX.
Python đọc các dòng đó và so với giá trị mong đợi đăng ký trong `qa/cases_*.py`.

Kết quả của mỗi kiểm tra:

| Trạng thái | Ý nghĩa | Mã thoát |
|---|---|---|
| `PASS` | Khớp với giá trị độc lập trong dung sai | 0 |
| `FAIL` | Lệch và **không** có lỗi đã biết nào được đăng ký | 1 |
| `XFAIL` | Lệch nhưng đã đăng ký là lỗi đã biết (ghi mã `DG03#n`) | 0 |
| `XPASS` | Lỗi đã biết **bỗng đúng**: cần gỡ `xfail` khỏi `qa/cases_*.py` | 2 |
| `MISSING` | Giá trị không được in (thường do lỗi TeX) | 1 |

Một số kiểm tra mô tả *hành vi mục tiêu* của gói sau khi cải thiện (ví dụ giao hai đường song song phải ra `nan`), nên hiện
được đánh dấu `XFAIL`. Khi một tác vụ ở Pha 1–4 sửa xong, kiểm tra tương ứng chuyển sang `XPASS`, nhắc người sửa gỡ dấu `xfail`.

```bash
python qa/qa.py run                        # toàn bộ ca, gói gốc
python qa/qa.py run -k scale -v            # chỉ nhóm "scale", in cả các XFAIL
python qa/qa.py run --sty /đường/dẫn/fastgeo.sty   # thử một bản vá (không đụng kho)
python qa/qa.py run --engine lualatex      # engine khác
python qa/qa.py list -v                    # liệt kê ca và kiểm tra
python qa/qa.py gen                        # sinh lại tests/scale/*.tex
python qa/qa.py selftest                   # kiểm tra chính bộ công cụ (đối chứng âm)
python qa/lint_messages.py                 # mọi thông điệp dùng trong gói đều đã khai báo \msg_new (ĐG-03 #35)
```

**Thêm một ca mới:** (1) viết `tests/<nhóm>/<tên>.tex` dùng `\input{qa-common}` và `\QA{khóa}{\GeoVal{...}}`; (2) tính giá trị mong
đợi *độc lập với fastgeo* trong `qa/cases_*.py` (dùng `qa/oracle.py` hoặc công thức); (3) đăng ký `Case`/`Check`.
Lưu ý: giá trị âm dùng trong `\fp_eval:n` phải bọc ngoặc `(\GeoVal{x})^2` (ĐG-03 #14).

## 3. Hồi quy "golden" (`qa/golden.py`)

Biên dịch mỗi tài liệu (ví dụ trong `examples/`, `test_*.tex` ở gốc, và bản sửa trong `tests/regression/`) **hai lượt**, rồi ghi
trạng thái, văn bản PDF và ảnh xám 60 dpi từng trang. `check` so lại: khác văn bản, số trang, số lỗi, cảnh báo, hoặc điểm ảnh đều bị báo.

```bash
python qa/golden.py check                  # so với qa/golden/ (mã thoát 1 nếu có khác biệt)
python qa/golden.py record                 # GHI ĐÈ golden: chỉ làm có chủ đích rồi xem lại bằng mắt
python qa/golden.py repeat                 # ghi hai lần độc lập, xác nhận xác định (không ngẫu nhiên)
python qa/golden.py check --sty bản_vá.sty --img-tol 0.001
```

- **Tính xác định:** `SOURCE_DATE_EPOCH` + `FORCE_SOURCE_DATE` cố định `\today` (nhiều ví dụ dùng nó).
- **Tài liệu hỏng đã biết** nằm trong `qa/known_broken.json` kèm lý do. Tài liệu hỏng mà *không* có trong danh sách sẽ bị báo lỗi.
- **Giới hạn:** ảnh 60 dpi và ngưỡng 24 mức xám không thấy dịch chuyển dưới ~0,1 pt; chỉ văn bản in ra bắt được sai lệch số nhỏ.

## 4. l3build (`build.lua`, `testfiles/`)

```bash
l3build check              # 4 kiểm thử × 3 engine
l3build check -e pdftex
l3build save <tên>         # tạo/ghi đè .tlg: làm có chủ đích
```

Các kiểm thử in số làm tròn 10 chữ số nên nhật ký giống hệt trên cả ba engine.

## 5. Đo hiệu năng (`bench/bench.py`)

```bash
python bench/bench.py                      # mọi kịch bản; ghi bench/results/baseline.json
python bench/bench.py -k B1 --reps 3
python bench/bench.py --sty bản_vá.sty --tag patched
```

Mỗi kịch bản biên dịch một lượt `pdflatex`, ghi thời gian thực, số ký tự trong string pool, số chuỗi, tên lệnh nhiều chữ cái, từ bộ nhớ chính,
và có tràn dung lượng TeX hay không. Kịch bản chạy lâu hơn `--slow-seconds` (mặc định 60 s) chỉ chạy một lần. **Chạy khi máy rảnh**: thời
gian tuyệt đối phụ thuộc máy và tải; báo cáo ghi CPU, RAM, phiên bản TeX và tải CPU trước mỗi kịch bản.

## 6. Cấu trúc

```
build.lua                 cấu hình l3build
testfiles/*.lvt, *.tlg    kiểm thử nhật ký của l3build
tests/correctness/        ca đúng-chuẩn (c00–c05)
tests/scale/              quét tỉ lệ 1e-9…1e9 (sinh tự động bằng `qa.py gen`)
tests/degenerate/         ca suy biến / xử lý lỗi (hành vi mục tiêu, nhiều XFAIL)
tests/regression/         bản sửa tối thiểu của các tệp thử nháp bị hỏng (bản gốc giữ nguyên)
tests/selftest/           tài liệu dùng để kiểm tra chính bộ công cụ
qa/qa.py, qa_types.py     bộ chạy và mô hình dữ liệu
qa/oracle.py              tính toán tham chiếu độc lập (Fraction/Decimal)
qa/cases*.py              đăng ký ca và giá trị mong đợi
qa/golden.py, golden/     hồi quy golden và dữ liệu đã ghi
qa/known_broken.json      tài liệu đã biết không biên dịch được, kèm lý do
qa/baseline/              kết quả cơ sở của bộ kiểm thử số học
bench/bench.py, results/  đo hiệu năng và số đo cơ sở
```

## Bổ sung Pha 6: nguồn theo mô-đun và kiểm tra tĩnh

`fastgeo.sty` được **sinh ra** từ 16 tệp trong `src/` (`texlua tools/assemble.lua`); xem `docs/STYLE.md`. `qa.py run` chạy thêm
các kiểm tra tĩnh sau trước khi biên dịch ví dụ, và thoát với mã 1 nếu có lỗi: `fastgeo.sty` khớp `src/`, mọi thông điệp dùng
đều được khai báo (`lint_messages.py`), không có điều kiện một nhánh bị thừa nhóm thứ hai (`lint_conditionals.py`), mọi biến được
khai báo đúng một lần và không biến nào dùng khi chưa khai báo, không hàm nào định nghĩa hai lần hay gọi mà chưa định nghĩa
(`lint_variables.py`). `python qa/function_lengths.py` in các hàm dài nhất (mục tiêu ≤ 150 dòng).

## Bộ quét nhận dạng surd (`qa/surd_sweep.py`, Pha 8)

`python qa/surd_sweep.py [--engine lualatex] [--cases 400] [--sty fastgeo.sty]` biên dịch một tài liệu với hàng trăm
dạng `(a + b sqrt(n))/d`, dạng lồng `sqrt(m) +- sqrt(k)` và số thập phân ngẫu nhiên, rồi báo tỉ lệ nhận đúng và số
thập phân bị in thành surd/phân số. Mã thoát 1 nếu một dạng được đặc tả không được nhận. Bảng tra cứu của bộ nhận
dạng do `python tools/gen_surd_table.py --write` sinh ra; `qa.py run` kiểm tra bảng còn mới.

## Ví dụ nhỏ, độ phủ lệnh và sổ tay (Pha 9)

- `examples/mini/*.tex`: mỗi tệp ≤ 30 dòng mã, in `QA:key=value` ra log; khối `% expect:` ở cuối do `python qa/mini_oracle.py --write`
  tính độc lập (`--check` kiểm tra khối còn mới). `qa/cases_mini.py` biến mỗi dòng `expect` thành một kiểm tra.
- `python tools/coverage.py [--check|--write]`: mỗi lệnh `\Geo...` có trong sổ tay, có kiểm thử, có ví dụ không (`docs/coverage.md`).
- `python tools/make_reference.py [--check|--write]`: sinh `reference-commands.tex` (Phần IV của sổ tay) từ `tools/reference_data.py`.
- Cả ba được `qa.py run` kiểm tra. Ca `manual/fastgeo-manual` biên dịch sổ tay (chậm): `python qa/qa.py run --slow -k manual/ --engine xelatex`
  (pdflatex không dùng được cho sổ tay).

## Phiên bản phát hành (Pha 10)

- `python qa/matrix.py [--engine E] [--kind classes|packages]`: ma trận engine × lớp tài liệu × gói đi kèm (51 ô). Ô thiếu lớp/gói báo SKIP, không bao giờ PASS.
- `python qa/release_diff.py [--text-diff DOC]`: so văn bản và điểm ảnh của các tài liệu với đầu ra của gói **gốc** (golden của commit đầu tiên).
- `python qa/acceptance.py [--write]`: 36 phát hiện đánh số của ĐG-03 đối chiếu với các ca kiểm thử (`docs/acceptance.md`).

## 6. Hợp đồng backend cho các gói giao diện (kế hoạch `plans/01_..._ke-hoach-frontend-styles.md`, Pha 1)

| Công cụ | Lệnh | Kiểm tra |
|---|---|---|
| Hợp đồng thuộc tính | `python qa/test_backend_api.py [--engine xelatex]` | mọi thuộc tính ghi trong bảng "Stable attributes" của `docs/api-conventions.md` đọc được, hữu hạn, và `\GeoIfDefined` đúng |
| Ranh giới gói giao diện | `python qa/lint_frontend.py` (`--self-test` kiểm chính lint) | gói giao diện (`*.sty` trong `plans/spike`, `examples/themes`) không dùng `__fastgeo...` |
| Lớp vẽ chung | `python qa/test_draw.py [--engine xelatex]` và `python qa/qa.py run -k draw/` | `fastgeo-draw.sty`: nạp, `geofigure`, 26 ca lệnh vẽ (đếm đường vẽ qua SVG, cảnh báo, nhãn) |
| Theme | `python qa/test_theme.py [--engine xelatex]` | 13 ca theme trên hình (màu/độ dày nét qua SVG, không rò, tùy chọn ở lần gọi thắng, cảnh báo) và theme `default` so với các giá trị gõ cứng trong `src/` |
| Một kiểu một định nghĩa | `python qa/lint_styles.py` (`--self-test`) | không kiểu TikZ nào được định nghĩa hai lần trong `src/` và `fastgeo-draw.sty` |
| Đọc theme | `python qa/test_legacy_defaults.py [--engine xelatex]` | các lệnh vẽ của `fastgeo.sty` đọc theme: trang không đổi khi không chọn theme (so với SVG ghi trước Pha 4), mỗi phần tử đổi đúng trang, `themes=false` / `compat=2.1`/`2.2` tắt, tùy chọn ở lần gọi thắng |
| Gói giao diện mẫu | `python qa/test_theme_packages.py [--engine xelatex]` và `python qa/qa.py run -k draw/d06` | `examples/themes`: hai gói và khuôn mẫu nạp chung 0 cảnh báo; `exam` chỉ thang xám (đọc SVG); `book` có màu; thứ tự nạp không đổi trang; theme trùng tên một cảnh báo; lint ranh giới |
| Ma trận nạp gói vẽ | `python qa/matrix_draw.py [--engine E] [--kind classes\|packages\|order\|all]` | `fastgeo-draw` với 6 lớp, 6 bộ gói đi kèm, 6 thứ tự nạp `fastgeo`/`fastgeo-draw`/`tikz`, hai gói giao diện hai thứ tự, `preamble-commands=true` trước/sau: 75 ô (SKIP nếu thiếu gói, không bao giờ PASS) |
| `preamble-commands` với ví dụ VMO | `python qa/test_preamble_vmo.py` | hai ví dụ tự định nghĩa lệnh vỏ bọc: đặt khóa sau các định nghĩa thì biên dịch được, trang không đổi; đặt trước thì lỗi (đúng như tài liệu) |
| Chi phí nhiều hình | `python qa/perf_draw.py [--figures 100]` | thời gian và số tên điều khiển của 100 hình: `plain`, `backend`, `draw`, `book`, `unique ids` (một lần đo, một máy) |
| Licence (CC0 1.0) | `python qa/lint_license.py` (`--self-test`) | `LICENSE` là văn bản CC0 1.0 chính thức (SHA-256), mọi tệp của gói có dòng `SPDX-License-Identifier: CC0-1.0`, không tệp nào nêu giấy phép khác hay giữ bản quyền, `build.lua` đóng gói `LICENSE` |
