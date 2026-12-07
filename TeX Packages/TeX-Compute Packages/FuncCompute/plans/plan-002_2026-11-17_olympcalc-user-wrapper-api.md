# Kế Hoạch Thực Thi: Lớp Bọc LaTeX2e Dành Cho Người Dùng (`olympcalc` User-Facing Wrapper)

- **Mã kế hoạch:** `plan-002` (số thứ tự kế tiếp theo tên tệp; thư mục `plans/` hiện chỉ có `plan-001_…`, dù tiêu đề bên trong tệp đó ghi `plan-015`)
- **Tên tệp:** `plans/plan-002_2026-11-17_olympcalc-user-wrapper-api.md`
- **Ngày lập:** 2026-11-17
- **Phiên bản gói nền:** `olympcalc` v0.1.0 (nạp bằng `\ProvidesExplPackage`)
- **Tài liệu API gốc:** [api/olympcalc-api-reference.md](../api/olympcalc-api-reference.md) (đề bài gọi là `docs/olympcalc-api-reference.md`; tệp thực tế nằm ở `api/`, xem mục 0.2)
- **Phạm vi của tệp này:** CHỈ là kế hoạch. Không sửa `.sty`, `.lua`, `.lvt`, `docs/`.

> **Trạng thái thực hiện (2026-11-17):** Phase 1–3 hoàn thành. `l3build check` (29 test, 3 engine), `lint-src`, gate L6 và `release.lua` đều qua; benchmark 50 hàm 36 s (không đổi). Khác kế hoạch: (a) vòng lặp chỉ hỗ trợ `#1`, không có thông báo `bad-param` riêng; (b) `\OlympCalcField*` chỉ đọc một cấp bản ghi cha, không có ngăn xếp độ sâu/`too-deep`; (c) `olympcalc-user` ở L6 với ngoại lệ cùng tầng (phương án L7 không cần); (d) `\OlympCalcGetTangents` xóa payload cũ trước khi gọi. Các checkbox bên dưới giữ nguyên làm đặc tả gốc.

---

## 0. Kết quả khảo sát trước khi lập kế hoạch (đối chiếu đề bài với mã nguồn)

### 0.1 Số lượng lệnh: 40, không phải 38

Đếm trực tiếp từ §2.1 của tài liệu API:

| Nhóm | Số lệnh | Ghi chú |
| :-- | --: | :-- |
| Cấu hình + vòng đời đối tượng | 10 | khớp đề bài |
| Truy vấn phân tích | 21 | 20 lệnh `get_*` + `query_solutions_at` (khớp đề bài) |
| Accessor + kiểm tra payload | **9** | đề bài nêu 7; thiếu `\olympcalc_payload_get_fp:NnN` và `\olympcalc_payload_validate:N` |
| **Tổng lõi** | **40** | |
| Driver | 11 | khớp đề bài |

**Quyết định:** bọc **đủ 40 + 11 lệnh**. Hai lệnh thiếu được thêm là `\OlympCalcGetFP` và `\OlympCalcValidate` (xem §2.3). Mục tiêu "100% không cần `expl3`" sẽ không đạt nếu bỏ chúng.

### 0.2 Sai lệch đường dẫn so với đề bài

| Đề bài nói | Thực tế | Xử lý trong kế hoạch |
| :-- | :-- | :-- |
| `docs/olympcalc-api-reference.md` | `api/olympcalc-api-reference.md` | cập nhật tại `api/`; nếu muốn có bản ở `docs/` thì sao chép (ngoài phạm vi) |
| `tests/user-api.lvt` | thư mục test là `testfiles/` (`build.lua`: `testfiledir = "testfiles"`) | tạo `testfiles/test-user-api.lvt` |
| `plan-019_…` (ví dụ) | số kế tiếp thực sự là `002` | dùng `plan-002` |
| `src/olympcalc-user.sty` "nạp tự động bởi `olympcalc.sty`" | `olympcalc.sty` hiện chỉ nạp `olympcalc-api` | thêm một dòng `\RequirePackage{olympcalc-user}` (Phase 1) |

### 0.3 Ràng buộc hạ tầng hiện có phải tôn trọng

- `scripts/lint-src.lua` (chạy trong `checkinit_hook` của `build.lua`) cấm trong `src/`: `\draw`, `\node`, `\tkzTab*`, `\tikz*`, `\pgf*`, gói hiển thị, đơn vị chiều dài; đồng thời ép **đồ thị phụ thuộc theo tầng** trong `scripts/layers.lua`. ⇒ `olympcalc-user` phải được đăng ký trong `layers.lua`, và **tuyệt đối không** chứa từ vựng vẽ (mọi lệnh TikZ/tkz-tab nằm trong `drivers/`).
- `release.lua` sao chép toàn bộ `src/*.sty` vào TDS ⇒ tệp mới tự được đóng gói; `drivers/*.sty` cũng vậy.
- `test-drivers.lvt` và `docs/demo-drivers.tex` đang gọi `\olympcalcTkzTab \l_e_prop` (token `prop`) ⇒ tương thích ngược là **bắt buộc** (xem §3.2).
- Bài học đã gặp: `l3build save` ghi đè `.tlg` bằng kết quả hỏng khi test đang thất bại ⇒ chỉ `save` sau khi mọi assertion `PASS` trên cả 3 engine.

---

## 1. Kiến trúc Lớp Bọc & Quyết định Thiết kế

### 1.1 Phân tầng không phá hủy (Non-Destructive Layering)

- [ ] **D1.1** Tạo `src/olympcalc-user.sty` bằng `\ProvidesExplPackage` (vì thân hàm vẫn viết bằng `expl3`; chỉ *giao diện* hướng người dùng là `expl3`-free). Tệp chỉ **gọi** `\olympcalc_*` công khai, không đọc/ghi biến `\__olympcalc_*` riêng tư (ngoại lệ duy nhất đã được tài liệu hóa: chỉ đọc `\g__olympcalc_api_status_tl`, nếu cần cho `IfValid`).
- [ ] **D1.2** Định vị tầng: `olympcalc-user` = **L6** (cùng tầng `olympcalc-api`), `olympcalc.sty` vẫn L6. Sửa `scripts/layers.lua`: thêm `["olympcalc-user"] = 6` và mở ngoại lệ cùng tầng `["olympcalc"] = { ["olympcalc-api"]=true, ["olympcalc-user"]=true }`, `["olympcalc-user"] = { ["olympcalc-api"]=true }`. Phương án thay thế (nếu lint từ chối ngoại lệ): nâng `olympcalc-user` và `olympcalc` lên L7, sửa `gate.lua` tương ứng. **Việc đầu tiên của Phase 1 là chạy `texlua scripts/lint-src.lua` sau khi sửa để xác nhận lựa chọn đúng.**
- [ ] **D1.3** `src/olympcalc.sty` thêm đúng một dòng `\RequirePackage{olympcalc-user}` sau `\RequirePackage{olympcalc-api}`. Không đổi tên lệnh `\olympcalc_*`.
- [ ] **D1.4** Quy tắc đặt tên: giao diện người dùng dùng **CamelCase** `\OlympCalc<Verb><Noun>`; hàm nội bộ của lớp bọc dùng tiền tố riêng `\__olympcalc_user_…` / `\g__olympcalc_user_…` (không đụng không gian tên lõi `\__olympcalc_…` của các tầng khác ngoài tiền tố `user_`).
- [ ] **D1.5** Định nghĩa bằng `\NewDocumentCommand` (đã có sẵn trong LaTeX kernel hiện đại; gói đã dùng nó ở driver tkz-tab). Lệnh **không** `expandable`, được bảo vệ (protected) nên an toàn trong đối số di động (`\section{…}`) khi chỉ in giá trị; xem rủi ro R-10.
- [ ] **D1.6** Bảo đảm không đổi hành vi cũ: chạy toàn bộ `l3build check` (pdfTeX, XeTeX, LuaTeX) và `texlua scripts/gate.lua 0..6`; kết quả phải giống hệt trước khi thêm lớp bọc. Đây là *cổng chặn* của Phase 1.

### 1.2 Sổ đăng ký payload có tên (`<payload-id>` → `prop`)

**Quy ước tên biến:** payload có id `vt1` lưu trong `\g__olympcalc_user_payload_vt1_prop` (prop **toàn cục**, vì lệnh `get_*` dùng `\prop_set_eq:NN`/`\prop_clear:N` cục bộ theo nhóm; lớp bọc sẽ gọi core vào một prop tạm cục bộ rồi `\prop_gset_eq:NN` sang biến đăng ký, để payload sống sót qua nhóm `{…}`/môi trường).

- [ ] **N1.1** Hàm `\__olympcalc_user_payload_cs:n {<id>}` → trả về tên `g__olympcalc_user_payload_<id>_prop` bằng `\cs:w … \cs_end:` trên chuỗi đã chuẩn hóa. Hàm `\__olympcalc_user_payload_ensure:n {<id>}`: nếu `\cs_if_exist` sai thì `\prop_new:c`; nếu đã tồn tại thì **dùng lại và ghi đè** (`\prop_gclear:c` trước khi ghi). Ghi đè là hành vi định nghĩa; không cảnh báo (mỗi lần gọi `\OlympCalcGet…{…}{vt1}` tái tạo payload `vt1`).
- [ ] **N1.2** Chuẩn hóa id (xem §5, R-02): `\tl_to_str:e`, cắt khoảng trắng hai đầu, bỏ `\` đứng trước `_`, kiểm tra regex `\A[A-Za-z0-9_-]+\Z`. Sai ⇒ lỗi `l3msg` `user/bad-id` ("Payload id `…' must contain only letters, digits, `-` and `_`.") và **không** tạo biến.
- [ ] **N1.3** Id đến từ macro: `\OlympCalcGetDomain{func=f}{\myid}` ⇒ id được khai triển bằng `:e`/`\str_set:Ne` đúng một lần ở mức id (an toàn vì id chỉ chứa ký tự ASCII sau chuẩn hóa). Macro chứa nội dung không thuộc tập ký tự hợp lệ ⇒ lỗi `bad-id`, không gây lỗi TeX thô.
- [ ] **N1.4** Va chạm id: (a) cùng id gọi lại ⇒ ghi đè (N1.1). (b) Id trùng tên `prop` có sẵn của người dùng không thể xảy ra vì tiền tố `\g__olympcalc_user_payload_` + hậu tố `_prop` cố định. (c) Hai id khác chuỗi không thể cho cùng tên cs ngoại trừ khác hoa/thường — vẫn là hai biến khác nhau (TeX phân biệt hoa/thường). (d) Id vừa là payload vừa là tên hàm: **không xung đột** (hai không gian tên tách biệt). Ghi rõ trong tài liệu.
- [ ] **N1.5** Phạm vi nhóm: payload toàn cục; macro đích `[\macro]` cục bộ theo nhóm trừ khi người dùng viết `\global` trước lệnh (xem §1.3). Cần chú thích rõ trong tài liệu API.
- [ ] **N1.6** Khi truy cập id chưa tồn tại: `\OlympCalcGet`, `\OlympCalcCountRecords`, … ⇒ lỗi `user/unknown-payload` (một lần) và trả giá trị rỗng; `\OlympCalcIfValid` ⇒ nhánh **false** không báo lỗi; `\OlympCalcIfField` ⇒ nhánh false.
- [ ] **N1.7** Khóa truyền vào lệnh lõi: tạo prop tạm bằng `\prop_new:N`-một-lần ở mức tải gói (`\l__olympcalc_user_tmp_prop`), gọi `\olympcalc_get_X:nN {<keys>} \l__olympcalc_user_tmp_prop`, rồi `\prop_gset_eq:cN` sang payload id. Trạng thái lỗi của lệnh lõi (payload rỗng) đi theo: payload id rỗng ⇒ `IfValid` = false.
- [ ] **N1.8** Khai triển danh sách khóa `{<keys>}` (đối số có thể chứa macro người dùng): xử lý bằng `\keyval_parse:NNn` của `expl3`: với mỗi cặp `key=value`, **chuẩn hóa tên khóa** (bỏ `\` trước `_`, cắt khoảng trắng) và **khai triển `e` một lần giá trị** (cho phép `func=\mylist`, `from=\a`), sau đó dựng lại danh sách `key={value}` rồi đưa vào `\olympcalc_get_X:nN`. Giá trị bắt buộc phải bảo toàn dấu ngoặc nhọn (`range={-5,5}`, `relation={S^2-2*P=3}`, `field={0,1,2,0,1,2}`). Phải có test riêng (T-12, T-13).

### 1.3 Chế độ in trực tiếp so với lưu vào macro (`[\macro]`)

Áp dụng cho mọi lệnh có kết quả vô hướng/chuỗi: `\OlympCalcGet`, `\OlympCalcGetFP`, `\OlympCalcCountRecords`, `\OlympCalcRecordGet`, `\OlympCalcQuerySolutionsAt`, `\OlympCalcTikzCoordinates`, `\OlympCalcJsonEncode`.

- [ ] **M1.1** Chữ ký xparse: `… {<đối số bắt buộc>} !o` — dấu `!` **cấm** bỏ qua khoảng trắng trước `[`, nên `\OlympCalcGet{a}{b} [x]` không nuốt `[x]` ngoài ý muốn. Ghi chú rủi ro còn lại: văn bản liền sau lệnh bắt đầu bằng `[` (ví dụ `\OlympCalcGet{a}{b}[1]` định in "[1]") sẽ bị hiểu là tham số macro ⇒ cách tránh `{}`: `\OlympCalcGet{a}{b}{}[1]`. Phải lưu vào tài liệu.
- [ ] **M1.2** Khi **không có** `[\macro]`: in giá trị tại chỗ bằng `\tl_use:N` trên bản sao cục bộ (không đặt vào luồng ký tự ngoài giá trị; không thêm khoảng trắng). Trường `*_display` chứa mã toán TeX (`\frac{1}{3}`, `\sqrt{2}`) **không kèm `$`**: lệnh **không** tự bật math mode; người dùng viết `$\OlympCalcGet{v}{area_display}$`. Các trường `*_val` là số/chuỗi thường (`+infinity`, `undefined`, `1.4789…`) in được ở chế độ văn bản.
- [ ] **M1.3** Khi **có** `[\macro]`: kiểm tra bằng `\token_if_cs:NTF`/`\cs_if_exist` rằng đối số là một control sequence đơn; không phải ⇒ lỗi `user/bad-target`. Nếu hợp lệ: `\tl_set:Nn \macro {<giá trị>}` (cục bộ). Nếu người dùng viết `\global\OlympCalcGet{…}{…}[\m]` ta **không** hứa hẹn global (xparse không chuyển tiếp `\global` vào `\tl_set`); thay vào đó cung cấp biến thể có sao `\OlympCalcGet*{…}{…}[\m]` ⇒ `\tl_gset:Nn`. Dấu `*` chỉ áp cho nhóm lệnh `[\macro]` ở trên (7 lệnh).
- [ ] **M1.4** Phân biệt hai "kiểu" giá trị lưu: giá trị là *tl* thường (đầy đủ token, kể cả `\frac`). Với `\OlympCalcGetFP` giá trị là *kết quả `\fp_to_decimal`-hay `\fp_use:N`* dạng số thập phân, không dùng ký hiệu khoa học (bám quy ước driver đã sửa lỗi ở Phase 5).
- [ ] **M1.5** Trường không tồn tại trong payload: **không** in `\q_no_value`; ghi cảnh báo `user/no-field` và in/lưu rỗng.

---

## 2. Phase 1 — Lớp bọc người dùng lõi (`src/olympcalc-user.sty`)

**Cổng vào:** D1.1–D1.6 xong. **Cổng ra:** mọi checkbox bên dưới + lint + `l3build check` xanh trên 3 engine.

### 2.1 Cấu hình & vòng đời đối tượng (10 lệnh)

Chữ ký người dùng: toàn bộ là `\NewDocumentCommand` với đối số `m`. Danh sách khóa đi qua N1.8.

| # | Lệnh người dùng | Lệnh lõi | Chữ ký wrapper |
| :-: | :-- | :-- | :-- |
| 1 | `\OlympCalcSet` | `\olympcalc_set:n` | `{<keys>}` ví dụ `\OlympCalcSet{backend=lua}` |
| 2 | `\OlympCalcNewFunction` | `\olympcalc_function_new:n` | `{name=…, expr=…, var=…, params=…, domain=…}` |
| 3 | `\OlympCalcSetParams` | `\olympcalc_function_set_params:nn` | `{<hàm>}{<p1=v1,…>}` |
| 4 | `\OlympCalcDeleteFunction` | `\olympcalc_function_delete:n` | `{<hàm>}` |
| 5 | `\OlympCalcNewTransform` | `\olympcalc_transform_new:n` | `{name=…, of=…, op=abs_y\|abs_x}` |
| 6 | `\OlympCalcNewComposite` | `\olympcalc_composite_new:n` | `{name=…, outer=…, inner=…}` |
| 7 | `\OlympCalcNewSpline` | `\olympcalc_spline_new:n` | `{name=…, knots={{x,y,m},…}}` |
| 8 | `\OlympCalcNewPolyline` | `\olympcalc_polyline_new:n` | `{name=…, vertices={{x,y},…}}` |
| 9 | `\OlympCalcNewAccumulation` | `\olympcalc_accumulation_new:n` | `{name=…, of=…, x0=…, y0=…}` |
| 10 | `\OlympCalcNewConic` | `\olympcalc_conic_new:n` | `{name=…, type=…, a=…, b=…, p=…, center={xc,yc}, axis=x\|y}` |

- [ ] **P1.1** Hàm tiện ích `\__olympcalc_user_keys:nn {<module-fn>} {<keys>}` thực hiện N1.8 rồi gọi lõi; dùng chung cho 10 lệnh trên và 20 lệnh get.
- [ ] **P1.2** `\OlympCalcSet` (#1) · [ ] `\OlympCalcNewFunction` (#2) · [ ] `\OlympCalcSetParams` (#3) · [ ] `\OlympCalcDeleteFunction` (#4) · [ ] `\OlympCalcNewTransform` (#5) · [ ] `\OlympCalcNewComposite` (#6) · [ ] `\OlympCalcNewSpline` (#7) · [ ] `\OlympCalcNewPolyline` (#8) · [ ] `\OlympCalcNewAccumulation` (#9) · [ ] `\OlympCalcNewConic` (#10).
- [ ] **P1.3** `expr` chứa `_` hoặc ký tự đặc biệt: không có xử lý đặc biệt (parser lõi nhận chuỗi token); chỉ cần `\NewDocumentCommand` thu nguyên đối số. Kiểm tra `expr = {x^3 - 3x}` với `^` catcode 7 trong tài liệu (T-02).
- [ ] **P1.4** Tên đối tượng `name=f1` (có chữ số): hợp lệ (lõi chuyển thành chuỗi; xem lịch sử lỗi "digit in cs names" chỉ áp dụng cho tên *cs* nội bộ, không phải tên đối tượng). Thêm một test.

### 2.2 Truy vấn phân tích (21 lệnh)

Dạng chung: `\OlympCalcGet<Tên>{<keys>}{<payload-id>}`. Wrapper: chuẩn hóa id (N1.2) ⇒ `ensure` (N1.1) ⇒ gọi lõi vào prop tạm ⇒ `\prop_gset_eq:cN` (N1.7).

| # | Lệnh người dùng | Lệnh lõi | Payload |
| :-: | :-- | :-- | :-- |
| 11 | `\OlympCalcGetVariationTable` | `\olympcalc_get_variation_table:nN` | `variation_table` |
| 12 | `\OlympCalcGetDomain` | `\olympcalc_get_domain:nN` | `domain` |
| 13 | `\OlympCalcGetAsymptotes` | `\olympcalc_get_asymptotes:nN` | `asymptotes` |
| 14 | `\OlympCalcGetSpecialPoints` | `\olympcalc_get_special_points:nN` | `special_points` |
| 15 | `\OlympCalcGetValueTable` | `\olympcalc_get_value_table:nN` | `value_table` |
| 16 | `\OlympCalcGetCurvePath` | `\olympcalc_get_curve_path:nN` | `curve_path` |
| 17 | `\OlympCalcGetParametricAnalysis` | `\olympcalc_get_parametric_analysis:nN` | `parametric_spectrum` |
| 18 | `\OlympCalcGetTangents` | `\olympcalc_get_tangents:nN` | `tangent` |
| 19 | `\OlympCalcGetLineRelation` | `\olympcalc_get_line_relation:nN` | `line_pair` |
| 20 | `\OlympCalcGetSummary` | `\olympcalc_get_summary:nN` | `function_summary` |
| 21 | `\OlympCalcGetOptimum` | `\olympcalc_get_optimum:nN` | `optimum` |
| 22 | `\OlympCalcGetArea` | `\olympcalc_get_area:nN` | `region` |
| 23 | `\OlympCalcGetSolid` | `\olympcalc_get_solid:nN` | `solid` |
| 24 | `\OlympCalcGetArcLength` | `\olympcalc_get_arc_length:nN` | `arc` |
| 25 | `\OlympCalcGetParamCondition` | `\olympcalc_get_param_condition:nN` | `param_condition` |
| 26 | `\OlympCalcGetKinematics` | `\olympcalc_get_kinematics:nN` | `kinematics` |
| 27 | `\OlympCalcGetTaylor` | `\olympcalc_get_taylor:nN` | `taylor` |
| 28 | `\OlympCalcGetRiemann` | `\olympcalc_get_riemann:nN` | `riemann` |
| 29 | `\OlympCalcGetODE` | `\olympcalc_get_ode:nN` | `ode` |
| 30 | `\OlympCalcGetConic` | `\olympcalc_get_conic:nN` | `conic` |
| 31 | `\OlympCalcQuerySolutionsAt` | `\olympcalc_query_solutions_at:nnN` | số nguyên |

- [ ] **P2.1** Sinh 20 lệnh get bằng **một** macro-sinh (`\__olympcalc_user_define_get:nn {Tên}{hàm-lõi}`) dùng `\cs_generate_from_arg_count`/`\exp_args` để tránh lặp mã; nhưng khai báo **từng tên CamelCase tường minh** (không dựng tên bằng `\cs:w` ngoài macro-sinh) để `grep` thấy được tên lệnh và để lint tài liệu (T-20) đếm đủ 20.
- [ ] **P2.2** Tick từng lệnh: [ ] #11 · [ ] #12 · [ ] #13 · [ ] #14 · [ ] #15 · [ ] #16 · [ ] #17 · [ ] #18 · [ ] #19 · [ ] #20 · [ ] #21 · [ ] #22 · [ ] #23 · [ ] #24 · [ ] #25 · [ ] #26 · [ ] #27 · [ ] #28 · [ ] #29 · [ ] #30.
- [ ] **P2.3** `\OlympCalcQuerySolutionsAt{<f>}{<m>}[\macro]` (#31): đặt kết quả vào `\int_new` cục bộ rồi áp M1.2/M1.3 (in số nguyên hoặc lưu). Không tạo payload.
- [ ] **P2.4** Bảo toàn **thông báo lỗi lõi** (`missing-key`, `wrong-kind`, `degenerate-range`, …): lớp bọc không nuốt chúng; mặc định chúng vẫn là *error*. Cung cấp (không thay thế) hai lệnh tiện ích tùy chọn: `\OlympCalcQuiet` (= `\msg_redirect_module:nnn { olympcalc } { error } { warning }` cho tài liệu muốn tiếp tục biên dịch) và `\OlympCalcLoud` (khôi phục). Hai lệnh này nằm ngoài danh sách 40 nhưng cần cho "xử lý payload không hợp lệ" ở Phase 3.
- [ ] **P2.5** Trường hợp đặc biệt `get_tangents`: tài liệu API ghi lệnh lõi **không xóa** payload cũ khi thiếu `at/slope/through`. Wrapper phải `\prop_clear` prop tạm **trước** khi gọi, rồi `gset` sang id ⇒ payload id sẽ rỗng thay vì giữ dữ liệu cũ (nhất quán với mọi lệnh khác). Ghi vào tài liệu như khác biệt có chủ ý (cải thiện so với lõi).
- [ ] **P2.6** `get_kinematics` đăng ký `<func>_v`, `<func>_a` (tác dụng phụ của lõi); chỉ nhắc lại trong tài liệu wrapper.

### 2.3 Accessor và kiểm tra payload (9 lệnh; đề bài nêu 7)

| # | Lệnh người dùng | Lệnh lõi | Chữ ký wrapper |
| :-: | :-- | :-- | :-- |
| 32 | `\OlympCalcGet` | `payload_get:NnN` | `\OlympCalcGet*{<id>}{<field>}!o` |
| 33 | `\OlympCalcGetFP` *(thêm)* | `payload_get_fp:NnN` | `\OlympCalcGetFP*{<id>}{<field>}!o` |
| 34 | `\OlympCalcIfField` | `payload_if_field:NnTF` | `{<id>}{<field>}{<true>}{<false>}` |
| 35 | `\OlympCalcValidate` *(thêm)* | `payload_validate:N` | `{<id>}` |
| 36 | `\OlympCalcIfValid` | `payload_valid:NTF` | `{<id>}{<true>}{<false>}` |
| 37 | `\OlympCalcCountRecords` | `payload_count_records:NnN` | `\OlympCalcCountRecords*{<id>}{<field>}!o` |
| 38 | `\OlympCalcMapRecords` | `payload_map_records:Nnn` | `{<id>}{<field>}{<mã, #1 = bản ghi>}` |
| 39 | `\OlympCalcRecordGet` | `record_get:nnN` | `\OlympCalcRecordGet*{<record>}{<key>}!o` |
| 40 | `\OlympCalcRecordMap` | `record_map_records:nnn` | `{<record>}{<key>}{<mã, #1 = phần tử>}` |

- [ ] **A2.1** [ ] #32 `\OlympCalcGet` · [ ] #33 `\OlympCalcGetFP` · [ ] #34 `\OlympCalcIfField` · [ ] #35 `\OlympCalcValidate` · [ ] #36 `\OlympCalcIfValid` · [ ] #37 `\OlympCalcCountRecords` · [ ] #38 `\OlympCalcMapRecords` · [ ] #39 `\OlympCalcRecordGet` · [ ] #40 `\OlympCalcRecordMap`.
- [ ] **A2.2** **Chuẩn hóa tên trường** `{<field>}`/`{<key>}` (xem R-01): `\tl_to_str:n` ⇒ bỏ `\` trước `_` ⇒ cắt khoảng trắng. Lệnh lõi so khóa theo **chuỗi**, nên `area_display` gõ với `_` catcode 8 và với `_` catcode 12 cho cùng một kết quả (cần xác nhận bằng test T-06 chứ không giả định).
- [ ] **A2.3** `\OlympCalcIfField`/`\OlympCalcIfValid` là các lệnh nhận **hai đối số mã `{<true>}{<false>}`** (không phải hậu tố `TF` như expl3): điều này khiến chúng *không khả triển*, chấp nhận được ngoài `\ExplSyntaxOn`. Mã người dùng trong nhánh không được chứa `#` trần.
- [ ] **A2.4** **Liên kết `#1` của `\OlympCalcMapRecords` ngoài `\ExplSyntaxOn`:**
  1. Người dùng viết `\OlympCalcMapRecords{vt1}{nodes}{ \OlympCalcRecordGet{#1}{x_display}[\xd] … }`. Ở mức tài liệu, `#` mang catcode 6 và, khi nằm trong **đối số** của lệnh (chưa bị đưa vào định nghĩa), vẫn là một token `#` đơn, nên TeX không báo lỗi lúc thu đối số.
  2. Wrapper lưu thân mã vào `\l__olympcalc_user_body_tl`, rồi dựng hàm lặp bằng `\use:e { \cs_set_protected:Npn \exp_not:N \__olympcalc_user_loop:n ####1 { \exp_not:V \l__olympcalc_user_body_tl } }`: `\exp_not:V` đưa token `#` nguyên vẹn vào thân định nghĩa, nơi `#1` trở thành tham chiếu tham số 1 hợp lệ.
  3. Hàm lặp được truyền cho `\olympcalc_payload_map_records:Nnn`; mỗi bản ghi thay cho `#1`.
  4. Các tham số `#2…#9` **không hỗ trợ** (chỉ một tham số); thân chứa `#2` ⇒ lỗi TeX "Illegal parameter number"; cần bắt trước bằng kiểm tra `\tl_if_in` trên chuỗi `#2` ⇒ báo lỗi `user/bad-param`.
  5. **Phải được xác thực bằng test (T-09)**; nếu cơ chế `\use:e`/`\exp_not:V` không hoạt động trên một engine, phương án dự phòng: duyệt bản ghi bằng `\seq_map_inline`-tương đương và đặt bản ghi hiện hành vào macro `\OlympCalcRecord` (xem A2.5).
- [ ] **A2.5** Tiện ích bổ sung (ngoài 40 lệnh nhưng giải quyết rủi ro lồng nhau, R-05): `\OlympCalcField{<key>}` đọc khóa của **bản ghi hiện hành** (không cần `#1`) và `\OlympCalcField*{<key>}` đọc từ bản ghi của **vòng lặp cha**. Hiện thực: ngăn xếp độ sâu `\int_gincr`/`\int_gdecr` + tl cục bộ theo nhóm `\l__olympcalc_user_rec_<depth>_tl`.
- [ ] **A2.6** `\OlympCalcRecordMap{#1}{branches}{…}`: ngay cả khi lồng trong `\OlympCalcMapRecords`, nhớ quy tắc `##1` (xem R-05).

### 2.4 Tải gói và tệp phụ trợ

- [ ] **L2.1** `src/olympcalc.sty` thêm `\RequirePackage{olympcalc-user}`.
- [ ] **L2.2** Cập nhật `scripts/layers.lua` (D1.2) và, nếu cần, `scripts/gate.lua` để cổng L6 kiểm tra thêm sự tồn tại của `olympcalc-user.sty`.
- [ ] **L2.3** `build.lua`: `sourcefiles = {"*.sty","*.lua"}` đã bao trùm tệp mới; chỉ kiểm tra không cần sửa.
- [ ] **L2.4** `scripts/gen-docs.lua`: nếu bộ sinh tài liệu liệt kê lệnh bằng quét `\cs_new…olympcalc`, cần đảm bảo `\OlympCalc…` được liệt kê (không bắt buộc; ghi vào Phase 3).

---

## 3. Phase 2 — Lớp bọc người dùng cho driver (`drivers/*.sty`)

Mọi lệnh driver được thêm vào **chính tệp driver** (không thêm gói mới), nằm ngoài lõi nên không bị lint R1. Các lệnh vẽ vẫn phải được gọi **bên trong** `tikzpicture`. Đối số `<id>` đi qua N1.2/N1.6 (payload id) và hàm chung `\__olympcalc_user_payload_cs:n` (dùng lại; driver đã nạp `olympcalc` ⇒ lớp bọc).

### 3.1 Driver TikZ — `drivers/olympcalc-tikz-driver.sty`

| # | Lệnh người dùng | Lệnh lõi | Chữ ký |
| :-: | :-- | :-- | :-- |
| 41 | `\OlympCalcTikzCoordinates` | `tikz_coordinates:nN` | `\OlympCalcTikzCoordinates*{<list>}!o` — in/lưu chuỗi `(x,y) …` |
| 42 | `\OlympCalcTikzCurves` | `tikz_curves:Nn` | `{<id curve_path>}{<tikz opts>}` |
| 43 | `\OlympCalcTikzRegion` | `tikz_region:Nn` | `{<id region>}{<tikz opts>}` |
| 44 | `\OlympCalcTikzRiemann` | `tikz_riemann:Nn` | `{<id riemann>}{<tikz opts>}` |
| 45 | `\OlympCalcTikzODE` | `tikz_ode:Nnn` | `{<id ode>}{<opts Euler>}{<opts trường hướng>}` |
| 46 | `\OlympCalcTikzSpecialPoints` | `tikz_special_points:Nn` | `{<id special_points>}{<tikz opts>}` |

- [ ] **T3.1** [ ] #41 · [ ] #42 · [ ] #43 · [ ] #44 · [ ] #45 · [ ] #46.
- [ ] **T3.2** Tùy chọn TikZ truyền nguyên văn (`{thick, red!60}`); không chuẩn hóa `_`.
- [ ] **T3.3** Gọi ngoài `tikzpicture` ⇒ lỗi gốc của TikZ; wrapper thêm kiểm tra nhẹ (`\bool_if:NF \l__tikz…`) **không** thực hiện (phụ thuộc nội bộ TikZ) — chỉ ghi vào tài liệu.
- [ ] **T3.4** Id sai/payload rỗng ⇒ lệnh vẽ **không vẽ gì** và báo `user/unknown-payload` hoặc im lặng nếu payload rỗng hợp lệ về mặt id (nhất quán với `IfValid`).

### 3.2 Driver tkz-tab — `drivers/olympcalc-tkztab-driver.sty`

- [ ] **K3.1** Thêm `\OlympCalcTkzTab[<tkzTabInit opts>]{<id | prop>}`, định nghĩa bằng `\NewDocumentCommand \OlympCalcTkzTab { O{} m }`.
- [ ] **K3.2** Giữ nguyên tên cũ `\olympcalcTkzTab` bằng **cùng một thân** (một hàm nội bộ `\__olympcalc_user_tkztab:nn {<opts>}{<arg>}`); hai lệnh chỉ là hai lối vào. Tránh `\let` giữa hai `\NewDocumentCommand`; định nghĩa riêng từng tên để thông báo lỗi của xparse đúng tên.
- [ ] **K3.3** **Thuật toán nhận diện đối số** (hỗ trợ cả `{vt1}` và `\l_demo_prop`):
  1. nếu đối số là **một control sequence đơn** (`\token_if_cs:NTF` trên token đầu, phần còn lại rỗng) **và** `\prop_if_exist:N` đúng **và** tên cs (`\cs_to_str:N`) khớp `^[lg]_` ⇒ coi là **prop kế thừa**, gọi `\olympcalc_tkztab_build:N` trực tiếp (hành vi cũ, không đổi);
  2. ngược lại ⇒ coi là **payload id**: chuẩn hóa (N1.2), lấy `\g__olympcalc_user_payload_<id>_prop`, gọi `\olympcalc_tkztab_build:N` trên nó. Nếu id không tồn tại ⇒ `user/unknown-payload`.
  Rủi ro: macro chứa id (`\def\myid{vt1}`; `\OlympCalcTkzTab{\myid}`) cũng là một cs đơn nhưng *không* phải prop `l_/g_` ⇒ đi nhánh 2 và được khai triển `e` thành `vt1` (N1.3) ✔.
- [ ] **K3.4** `\OlympCalcTkzTab` dựng `tikzpicture` rồi `\tkzTabInit`, `\tkzTabLine`, `\tkzTabVar` y hệt thân hiện tại (dòng 201–209 của tệp); không thay đổi định dạng đầu ra. Test `test-drivers.lvt` và `docs/demo-drivers.tex` **không đổi** và phải còn xanh.
- [ ] **K3.5** Bổ sung kiểm tra (T-05): sau `\olympcalc_tkztab_build:N` các biến đầu ra `\g_olympcalc_tkz_x_tl`, `…_line_tl`, `…_var_tl` bằng nhau giữa hai lối gọi (id và prop).

### 3.3 Driver hình chiếu và JSON

| # | Lệnh người dùng | Lệnh lõi | Chữ ký |
| :-: | :-- | :-- | :-- |
| 47 | `\OlympCalcTkzTab` / `\olympcalcTkzTab` | `tkztab_build:N` + tkz-tab | xem K3.1–K3.3 |
| 48 | `\OlympCalcProjectionBuild` | `projection_build:Nnn` | `{<id solid>}{<góc độ>}{<hệ số sâu>}` |
| 49 | `\OlympCalcJsonEncode` | `json_encode:NN` | `\OlympCalcJsonEncode*{<id>}!o` |
| 50 | `\OlympCalcJsonWrite` | `json_write:Nn` | `{<id>}{<tên tệp>}` |

(Ghi chú: bảng đánh số tiếp để theo dõi; #47 tính cho `\olympcalcTkzTab` và `\OlympCalcTkzTab` như **một** lệnh lõi `\olympcalcTkzTab` ở §2.2 tài liệu API ⇒ tổng driver lõi vẫn là 11.)

- [ ] **J3.1** [ ] `\OlympCalcProjectionBuild` · [ ] `\OlympCalcJsonEncode` · [ ] `\OlympCalcJsonWrite`.
- [ ] **J3.2** Kết quả của `projection_build` nằm trong hai seq toàn cục `\g_olympcalc_proj_ellipse_seq` / `\g_olympcalc_proj_outline_seq`; người dùng không thể duyệt `seq` ngoài `expl3`. Thêm hai lệnh phụ (ngoài 11): `\OlympCalcProjectionMapEllipses{<mã: #1=vai trò, #2=danh sách điểm>}` và `\OlympCalcProjectionMapOutline{<mã>}`, dùng cơ chế liên kết `#` của A2.4 với **hai** tham số; cho phép `\draw plot coordinates {…}` bằng `\OlympCalcTikzCoordinates`.
- [ ] **J3.3** `\OlympCalcJsonEncode` in chuỗi JSON catcode 12: khi in tại chỗ cần chế độ chữ đánh máy (`\texttt`/`\ttfamily` với T1) vì `{`, `}` có thể thiếu trong OT1; thêm `\OlympCalcJsonEncode` bọc `\begingroup\ttfamily\obeyspaces…`? ⇒ **quyết định:** in tại chỗ dùng `\detokenize`-an toàn trong `\texttt{}`, và ghi chú nên dùng `[\macro]` hoặc `\OlympCalcJsonWrite` cho ứng dụng thực.
- [ ] **J3.4** `\OlympCalcJsonWrite` cần quyền ghi tệp: không đổi hành vi lõi; tên tệp không chuẩn hóa `_` (tên tệp có `_` hợp lệ).

---

## 4. Phase 3 — Bộ kiểm thử `l3build` & đồng bộ tài liệu

### 4.1 Bộ kiểm thử `testfiles/test-user-api.lvt`

Nguyên tắc: **100% mã người dùng nằm ngoài `\ExplSyntaxOn`** (đặt `\ExplSyntaxOff` ngay sau `\START`, như `test-drivers.lvt` đang làm). Các helper kiểm định `\OCEQ`, `\OCEQE` nằm trong `support/olympcalc-test.sty` và được gọi dưới `\ExplSyntaxOn` hẹp chỉ để *so sánh*, không để gọi API wrapper.

- [ ] **V4.1** Tạo `testfiles/test-user-api.lvt` (preamble: `\documentclass{article}`, `\input{regression-test.tex}`, `\usepackage{olympcalc-tikz-driver}`, `\usepackage{olympcalc-tkztab-driver}`, `\usepackage{olympcalc-projection-driver}`, `\usepackage{olympcalc-json-driver}`, `\usepackage{olympcalc-test}`; `\msg_redirect_module:nnn` trong khối ExplSyntax hẹp).
- [ ] **V4.2** Test canary catcode `T-00`: `\typeout{CATCODE_UNDERSCORE=\the\catcode`\_}` phải là `8`, và `\typeout{CATCODE_COLON=\the\catcode`\:}` là `12`. Nếu `\START` để lại `\ExplSyntaxOn`, test thất bại sớm, tránh kết luận sai.
- [ ] **V4.3** Các kịch bản (mỗi cái một `\TEST`):
  - [ ] **T-01** `\OlympCalcNewFunction{name=f, expr={x^3-3x}}` ⇒ `\OlympCalcGetVariationTable{func=f}{vt1}` ⇒ `\OlympCalcCountRecords{vt1}{nodes}[\n]` ⇒ `\n=5`.
  - [ ] **T-02** `expr` chứa `^`, `*`, `/`, ngoặc: `(2x+1)/(x-1)` ⇒ `GetAsymptotes` ⇒ `\OlympCalcGet{asy}{center_y}[\cy]` = `2`.
  - [ ] **T-03** Hàm có tham số: `NewFunction{…params=m}` ⇒ `SetParams{pm}{m=1/3}` ⇒ `GetSpecialPoints`.
  - [ ] **T-04** `\OlympCalcTkzTab{vt1}` biên dịch và sinh đúng `\g_olympcalc_tkz_line_tl` = `,+,z,-,z,+,`.
  - [ ] **T-05** `\OlympCalcTkzTab \l_oc_p_prop` (nhánh prop kế thừa) cho cùng chuỗi hàng với nhánh id (cần một `\ExplSyntaxOn` hẹp để tạo prop; ghi chú là ngoại lệ có chủ ý cho kiểm tra tương thích).
  - [ ] **T-06** `\OlympCalcGet{sp}{y_val}[\v]` và `{area_display}` với `_` catcode 8; lặp lại với `\OlympCalcGet{sp}{y\_val}` (đường escape) ⇒ **cùng kết quả**.
  - [ ] **T-07** Biến thể `\usepackage{underscore}` (làm `_` active) trong một file `.lvt` con hoặc nhóm `\begingroup … \endgroup` — nếu không thể trong cùng file, ghi chú là kiểm tra thủ công (xem R-02).
  - [ ] **T-08** `\OlympCalcGet` in tại chỗ: so sánh bằng `\typeout{[\OlympCalcGet{sp}{count}]}`; có/không `[\macro]`; kiểm tra `\OlympCalcGet{a}{b} [x]` (có dấu cách) không nuốt `[x]` (M1.1).
  - [ ] **T-09** `\OlympCalcMapRecords{vt1}{nodes}{\OlympCalcRecordGet{#1}{x_display}[\xd]\typeout{x=\xd}}` ⇒ 5 dòng log đúng thứ tự.
  - [ ] **T-10** Vòng lặp lồng: `\OlympCalcMapRecords{curves}{… \OlympCalcRecordMap{#1}{branches}{… ##1 …}}` ⇒ số nhánh đúng; thêm biến thể dùng `\OlympCalcField` (A2.5).
  - [ ] **T-11** `\OlympCalcMapRecords` bên trong `\newcommand` của người dùng (ở đó phải viết `##1`): macro gọi hai lần cho hai id khác nhau.
  - [ ] **T-12** Khóa có giá trị bọc ngoặc: `range={-5,5}`, `field={0,1,2,0,1,2}`, `relation={S^2-2*P=3}`, `rhs={2,1}`.
  - [ ] **T-13** Giá trị là macro: `\def\a{-2}\OlympCalcGetValueTable{func=f,from=\a,to=2,step=1}{vtab}` ⇒ 5 hàng.
  - [ ] **T-14** `\OlympCalcQuerySolutionsAt{f}{0}[\N]` ⇒ `3`; không `[\N]` ⇒ in `3`.
  - [ ] **T-15** TikZ: `\begin{tikzpicture}\OlympCalcTikzCurves{cp}{thick}\end{tikzpicture}` và `…Region`, `…Riemann`, `…ODE`, `…SpecialPoints` biên dịch không lỗi; kiểm tra bằng `\OlympCalcTikzCoordinates{…}[\c]` = `(0,0) (1,1) (2,4)`.
  - [ ] **T-16** Projection: `\OlympCalcGetSolid{…}{sol}` ⇒ `\OlympCalcProjectionBuild{sol}{45}{0.5}` ⇒ đếm elip = 6 qua lệnh phụ J3.2.
  - [ ] **T-17** JSON: `\OlympCalcJsonEncode{arc}[\js]` chứa `"length_val"`; `\OlympCalcJsonWrite{arc}{user-payload.json}` tạo được tệp (kiểm tra bằng `\IfFileExists`).
  - [ ] **T-18** Payload không hợp lệ: `\OlympCalcQuiet`; `\OlympCalcGetTangents{func=f}{tg}` (thiếu `at/slope/through`) ⇒ `\OlympCalcIfValid{tg}{FAIL}{PASS}` chạy nhánh false; `\OlympCalcGetVariationTable{func=nonexistent}{bad}` ⇒ false; `\OlympCalcIfValid{khong-co}{…}{…}` ⇒ false không lỗi.
  - [ ] **T-19** Id sai: `\OlympCalcGetDomain{func=f}{bad id!}` ⇒ lỗi `user/bad-id` (đã chuyển hướng thành `none`), không tạo biến.
  - [ ] **T-20** Ghi đè id: gọi `…{vt1}` hai lần với hai hàm khác nhau ⇒ payload cuối thắng; id khác nhau không ảnh hưởng nhau.
  - [ ] **T-21** Trạng thái nhóm: tạo payload trong `{ … }` rồi đọc ngoài nhóm ⇒ còn tồn tại; macro `[\m]` cục bộ mất ngoài nhóm, `*` giữ lại.
  - [ ] **T-22** Kiểm tra đủ lệnh: một test duyệt chuỗi tên (đã gõ tường minh) và dùng `\ifdefined` xác nhận **mỗi** lệnh trong 40 + driver tồn tại — chống bỏ sót khi tái cấu trúc.
- [ ] **V4.4** Chạy `l3build check` trên 3 engine; chỉ khi **mọi** dòng `PASS` và không có `FAIL`, chạy `l3build save test-user-api` (engine `pdftex`) và, nếu log khác giữa engine, `l3build save -e xetex`/`-e luatex` để tạo `.xetex.tlg`/`.luatex.tlg`. **Tuyệt đối không `save` khi còn thất bại** (bài học Phase 5).
- [ ] **V4.5** Chạy lại toàn bộ test cũ (`e2e-*`, `test-*`) — mọi `.tlg` cũ **không được đổi** (`git diff --stat testfiles/*.tlg` rỗng).
- [ ] **V4.6** `texlua scripts/lint-src.lua` xanh; `texlua scripts/gate.lua 6` xanh (ghi `gate/L6.ok`).

### 4.2 Đồng bộ tài liệu

- [ ] **Q4.1** Cập nhật `api/olympcalc-api-reference.md`: thêm **§7 "API LaTeX2e dành cho người dùng"** (bảng ánh xạ 40 + 11 lệnh, quy ước `<payload-id>`, `[\macro]`, quy tắc `_`/`#`, danh sách khóa không đổi) và **viết lại các MWE ở §4** thành hai cột: dạng `expl3` (giữ nguyên) và dạng mới `\begin{document}…`. Sửa lời mở đầu "chỉ dùng được trong `\ExplSyntaxOn`" để chỉ rõ chỉ áp dụng cho API `\olympcalc_…`.
- [ ] **Q4.2** Tạo bản `docs/` của tài liệu API nếu người dùng muốn (hiện chưa có); ghi vào "Câu hỏi mở" (§6).
- [ ] **Q4.3** `README.md`: thêm ví dụ `\OlympCalcNewFunction` / `\OlympCalcGetVariationTable` / `\OlympCalcTkzTab`.
- [ ] **Q4.4** `docs/olympcalc-developer-reference.tex` và `scripts/gen-docs.lua`: thêm mục "User layer" (tuỳ chọn); chạy `texlua scripts/gen-docs.lua` rồi build PDF để chắc không vỡ.
- [ ] **Q4.5** `build.lua`: không cần sửa (đã bao `*.sty`); chỉ kiểm tra `checksuppfiles` nếu test mới cần tệp hỗ trợ khác. Nếu `\OlympCalcJsonWrite` cần thư mục ghi, bảo đảm `l3build` ghi vào thư mục test tạm.
- [ ] **Q4.6** `scripts/release.lua`: chạy lại, xác nhận TDS chứa `olympcalc-user.sty` (đếm tệp tăng đúng 1 tệp `.sty` + 1 `.lvt/.tlg` trong `source/`).
- [ ] **Q4.7** Một tệp demo `docs/demo-user-api.tex` (ví dụ giáo viên): khảo sát hàm bậc ba ⇒ bảng biến thiên ⇒ đồ thị ⇒ in nghiệm — **không** có dòng `\ExplSyntaxOn`.

---

## 5. Rủi ro biên TeX & danh mục kiểm soát

| Mã | Rủi ro | Phân tích catcode / kỹ thuật | Kiểm soát (checkbox) |
| :-: | :-- | :-- | :-- |
| R-01 | `_` trong tên trường (`area_display`, `y_val`, `domain_crop`) gõ trong `\begin{document}` | Ngoài `\ExplSyntaxOn`, `_` có **catcode 8** (math subscript), `:` catcode 12, `~` active. Khi nằm trong **đối số** của lệnh, `_` chỉ là một token vô hại vì chưa bị thực thi (không "Missing $ inserted"). Nguy hiểm chỉ xảy ra nếu token bị *in/thực thi* trong chế độ văn bản. Lệnh lõi so sánh khóa theo **chuỗi** (`\tl_to_str:n`), nên `_` cat-8 và cat-12 cho cùng chuỗi `_` catcode 12. | - [ ] Chuẩn hóa trường/khóa bằng `\tl_to_str:n` + bỏ `\` trước `_` (A2.2, N1.8) <br>- [ ] Test T-06 (cả `_` thô lẫn `\_`) <br>- [ ] Không bao giờ in tên trường ra luồng ký tự |
| R-02 | `_` làm ký tự active (`\usepackage{underscore}`) hoặc `babel` kích hoạt `:` `;` `!` `?` `"` | Với `underscore`, `_` thành active ở văn bản; đối số `m` chỉ chứa token active chưa mở rộng, `\tl_to_str:n` trả về `_`. `babel`/`vietnam` làm `:`/`;` active: id cấm `:` (N1.2), nên không ảnh hưởng. Khóa chứa `:` không tồn tại trong API. | - [ ] Hạn chế id/tên trường vào `[A-Za-z0-9_-]` <br>- [ ] T-07 với `underscore` <br>- [ ] Ghi vào tài liệu: nếu ngôn ngữ làm active ký tự trong biểu thức `expr`, đặt biểu thức trong `\detokenize`-an toàn hoặc dùng `\OlympCalcSet`… (nghiên cứu, không hứa trước) |
| R-03 | Dấu cách và `%` cuối dòng trong đối số | Dấu cách trong đối số là cat 10, được lõi bỏ ở mức khóa; `%` thiếu gây dấu cách dư vào *giá trị in* | - [ ] Cắt khoảng trắng mọi id, field, key, value (`\tl_trim_spaces`) <br>- [ ] Test dòng xuống dòng |
| R-04 | `#` trong thân của `\OlympCalcMapRecords` (liên kết `#1`) | Mức tài liệu `#`=cat 6; trong đối số tồn tại như token đơn; chỉ thành tham số khi được nhúng vào *định nghĩa* qua `\exp_not:V` (A2.4). Dùng bên trong `\newcommand` của người dùng buộc viết `##1`, giống mọi macro LaTeX | - [ ] T-09, T-11 <br>- [ ] Bắt `#2…#9` (lỗi `bad-param`) <br>- [ ] Tài liệu hóa quy tắc `##1` |
| R-05 | Vòng lặp lồng nhau (`MapRecords` trong `MapRecords`/`RecordMap`) | Thân vòng ngoài thay **mọi** `#1`, kể cả `#1` của thân trong ⇒ thân trong phải viết `##1`. Biến ngăn xếp độ sâu và `\l_…rec_<depth>_tl` cục bộ theo nhóm ngăn rò rỉ giữa các tầng | - [ ] T-10 hai biến thể (`##1` và `\OlympCalcField`) <br>- [ ] Độ sâu tối đa 8, vượt ⇒ lỗi `user/too-deep` <br>- [ ] Giải phóng ngăn xếp cả khi có lỗi (nhóm `\group_begin:`) |
| R-06 | Va chạm id payload | Xem N1.4: cùng id ⇒ ghi đè chủ ý; id khác tên hàm không xung đột; id chứa ký tự cấm bị từ chối | - [ ] T-19, T-20 <br>- [ ] Cảnh báo (tùy chọn `\OlympCalcSet{warn-overwrite=true}`?) — **cân nhắc**; mặc định im lặng |
| R-07 | `\OlympCalcGet…` không có `[\macro]` đứng trước `[` của văn bản | `!o` cấm bỏ khoảng trắng nhưng `[` liền sau vẫn bị nuốt | - [ ] T-08 <br>- [ ] Tài liệu hóa cách `{}` chặn |
| R-08 | Giá trị `*_display` (TeX toán) in ngoài math mode | `\frac` ngoài math ⇒ lỗi TeX | - [ ] Không tự bật math; ví dụ trong tài liệu luôn `$…$` <br>- [ ] Thử nghiệm bằng T-08 trong math |
| R-09 | Mất payload khi ra khỏi nhóm | Lõi dùng `\prop_set_eq`/`clear` cục bộ; lớp bọc dùng `gset` | - [ ] T-21 |
| R-10 | Dùng trong đối số di động (`\section`, `\caption`, `\footnote`) | Lệnh in giá trị được bảo vệ nhưng *chạy lại khi ghi `.toc`* ⇒ phải **không** có tác dụng phụ | - [ ] Lệnh `Get…{…}{id}` (có tác dụng phụ) **không** được dùng trong đối số di động — ghi vào tài liệu; chỉ `\OlympCalcGet` (đọc) và `IfValid` an toàn <br>- [ ] Thử `\section{\OlympCalcGet{a}{b}}` |
| R-11 | Giá trị chứa ký tự TeX đặc biệt khi lưu vào `[\macro]` rồi dùng trong `\csname`, `\ifnum` | `\tl_set` lưu token chứ không khai triển | - [ ] Ghi chú: dùng `\OlympCalcGetFP` cho số thực |
| R-12 | Engine khác nhau (pdfTeX/XeTeX/LuaTeX) | `\tl_to_str:n` trên ký tự non-ASCII, catcode `"`/UTF-8 | - [ ] Chạy test 3 engine; id/tên trường chỉ ASCII |
| R-13 | `\OlympCalcTkzTab` với `\l_…` mà biến `prop` chưa tồn tại | `\prop_if_exist:N` sai ⇒ rơi sang nhánh id ⇒ báo `unknown-payload` | - [ ] T-05 + một trường hợp prop không tồn tại |
| R-14 | Thông báo lỗi lõi dừng biên dịch | Mặc định mức *error* | - [ ] `\OlympCalcQuiet` / `\OlympCalcLoud` (P2.4) <br>- [ ] T-18 |
| R-15 | Hiệu năng | Lớp bọc chỉ thêm chi phí hằng số; chi phí chính vẫn là bộ giải số (≈ 0.5–0.7 s mỗi `special_points`) | - [ ] Chạy `bench/benchmark50.tex` và so sánh trước/sau (±5 %) |
| R-16 | Lint cấm từ vựng hiển thị trong `src/` | `olympcalc-user.sty` không được chứa `tikz`, `draw`, `pgf`, đơn vị `pt`… | - [ ] `lint-src.lua` xanh trước khi viết hàm cuối cùng <br>- [ ] Các lệnh `OlympCalcTikz*`, `TkzTab`, `Projection*` chỉ ở `drivers/` |
| R-17 | `\global`/`*` | xparse không chuyển `\global` vào `\tl_set` | - [ ] Dùng biến thể `*` (M1.3); thử T-21 |
| R-18 | Trùng tên với lệnh gói khác | Tiền tố `\OlympCalc` hiếm gặp | - [ ] `grep` kho TeX Live cục bộ cho `\OlympCalc` (kỳ vọng rỗng) |

### Thứ tự thực hiện đề xuất (đường găng)

1. [ ] D1.1–D1.6 (khung, tầng, lint) → 2. [ ] N1.1–N1.8 (sổ đăng ký + chuẩn hóa) → 3. [ ] §2.1 vòng đời → 4. [ ] §2.2 truy vấn → 5. [ ] §2.3 accessor (A2.4 là điểm khó nhất, làm sớm và kiểm bằng T-09/T-10) → 6. [ ] Phase 2 driver → 7. [ ] Phase 3 test + `save` + tài liệu → 8. [ ] release.

### Câu hỏi mở (cần người dùng quyết định trước hoặc trong khi thực hiện)

- [ ] Xác nhận bọc **40** lệnh lõi (không phải 38) và thêm `\OlympCalcGetFP`, `\OlympCalcValidate`.
- [ ] Có thêm các lệnh phụ ngoài đề bài không: `\OlympCalcField` (A2.5), `\OlympCalcProjectionMapEllipses/Outline` (J3.2), `\OlympCalcQuiet/Loud` (P2.4)?
- [ ] Vị trí tài liệu: giữ ở `api/` hay sao chép sang `docs/`?
- [ ] Chọn L6 + ngoại lệ lint hay nâng lên L7 (D1.2).
- [ ] Có chấp nhận khác biệt có chủ ý của `get_tangents` (payload rỗng thay vì giữ dữ liệu cũ; P2.5) không?
