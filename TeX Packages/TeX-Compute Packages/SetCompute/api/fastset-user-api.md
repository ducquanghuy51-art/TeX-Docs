# `fastset` (`SetCompute`) — Tài liệu API Người dùng (`User API`)

> **Gói:** `fastset` (`SetCompute`) · **Phiên bản:** `v3.0.0` · **Cập nhật:** `2026-12-02`  
> **Phạm vi:** `58` lệnh công khai (`src/` + `drivers/`) · Thuần `expl3` (L0–L6) · **Tài liệu phát triển:** [fastset-developer-api.md](./fastset-developer-api.md)

## Mục lục

1. [Tổng quan, Cài đặt & Cách nạp gói](#sec-1-overview)
2. [Bảng Tra cứu Nhanh (Master Quick-Reference Index)](#sec-2-index)
3. [Quy ước Cú pháp & Hệ thống Khóa `l3keys`](#sec-3-syntax-keys)
4. [Đặc tả Chi tiết Theo Nhóm Lệnh & Ví dụ (MWE)](#sec-4-commands)
5. [Hợp đồng Truy xuất Dữ liệu (`Val` · `Print` · `Get`)](#sec-5-access)
6. [Tầng Trình bày, Khảo thí & Đồ họa (`drivers/`)](#sec-6-drivers)
7. [Danh mục Mã Chẩn đoán (`l3msg`)](#sec-7-diagnostics)
8. [Bẫy Thường gặp, Giới hạn & Tương thích](#sec-8-pitfalls)

---
<a id="sec-1-overview"></a>
## 1. Tổng quan & Kiến trúc Nạp gói (Package Overview & Loading Architecture)

### 1.1. Thông tin định danh & Môi trường vận hành
- **Tên gói chính:** `fastset` ([src/fastset.sty](../src/fastset.sty))
- **Ngày phát hành / Phiên bản:** `2026/11/22` — `3.0.0`
- **Định dạng yêu cầu:** LaTeX2e hiện đại (TeX Live 2020+ / có sẵn nhân `expl3` & `ltcmd`).
- **Động cơ (Engines):** Biên dịch đồng nhất trên **cả 3 engine `pdfLaTeX`, `XeLaTeX`, `LuaLaTeX`** (tự động thích nghi UTF-8; với `pdfLaTeX` dùng văn bản tiếng Việt ở tầng `L6`, khuyến nghị nạp `\usepackage[T5]{fontenc}` nếu tài liệu có dấu tiếng Việt). Không yêu cầu module Lua rời.

### 1.2. Phụ thuộc & Thứ tự Nạp gói (Dependencies & Load-Order)
Gói `fastset` được tổ chức theo đồ thị có hướng không chu trình (**7-Layer DAG**):
- **Tầng `L0`–`L2`, `L5` (Bắt buộc — Hard Dependencies):**
  1. `fastset-kernel` (`L0`): Số học chính xác `BigInt`, `Rat`, `QuadRad` ($a + b\sqrt{r}$), `Endpoint`, PRNG, cơ chế transaction `Fail-Before-Commit` và 20 thông báo `l3msg`.
  2. `fastset-parser` (`L1`): Dual-Entry Parser (`\Cmd{id}[...]`), bộ phân tích khoảng, bất phương trình, biểu thức tập hợp, Set-Builder và AST logic mệnh đề.
  3. `fastset-store` (`L2`): Kho lưu trữ bất biến theo `id`, Transaction Atomic Commit (`\fastset_tx_begin:n` / `put` / `commit`) và Lazy Analysis Cache (`\fastset_store_register_lazy:nn` / `ensure_warm`).
  4. `fastset-access` (`L5`): Giao diện truy xuất mở rộng được (`\SetVal`), in (`\SetPrint`) và gán macro (`\SetGet`).
- **Tầng `L3`–`L4` (Tự động nạp khi hiện diện — Soft Dependencies):**
  `fastset-real` (`L3`), `fastset-ineq`, `fastset-param`, `fastset-finite`, `fastset-venn`, `fastset-logic`, `fastset-condition`, `fastset-quantifier`, `fastset-karnaugh` (`L4`).
- **Tầng `L6` (Drivers — Tự động nạp khi thư mục `drivers/` nằm trong `TEXINPUTS`):**
  `fastset-table-driver` (`L6 Text`), `fastset-exam` (`L6 Text`), `fastset-tikz-driver` (`L6 Graphics`, nạp `tikz` + `patterns`, `arrows.meta`, `calc` + `fastset-tikz-themes.code.tex`).

**Thiết lập Preamble chuẩn:**
```latex
\documentclass{article}
\usepackage{iftex}
\ifpdftex\usepackage[T5]{fontenc}\fi % Khuyến nghị cho tiếng Việt trên pdfLaTeX
\usepackage{fastset}                 % Không cần truyền tùy chọn preamble
```

### 1.3. Kiến trúc API Hai tầng & Mô hình Dữ liệu Payload
1. **Tầng User-Facing LaTeX2e (CamelCase):** Toàn bộ lệnh người dùng (`\Set*`, `\Logic*`) hỗ trợ **cú pháp kép (Dual-Entry)**:
   - Dạng định danh vị trí: `\SetReal{A}[ expr = { [-2; 3) } ]`
   - Khi không có tùy chọn: `\SetPrintSteps{A}` hoặc `\SetPrint{A}`
2. **Tầng Lập trình `expl3`:** Cung cấp các hàm `\fastset_*` thuần `expl3` thao tác trực tiếp trên `BigInt`, `Rat`, `QuadRad`, `Endpoint`, danh sách khoảng chuẩn hóa, AST và `prop` Store.
3. **Mô hình Payload bất biến:** Mọi đối tượng tính toán được lưu thành một bảng khóa–giá trị theo `id` (có trường `kind` phân biệt loại). Một `id` chỉ được ghi nhận nếu toàn bộ phép tính thành công (**Fail-Before-Commit**), và không cho phép ghi đè `id` đã tồn tại (`duplicate-id`).

---

> **Cơ chế nạp L1 (`design-015`):** Mặc định `\usepackage{fastset}` chỉ nạp lõi tính toán (`nodraw`, không nạp TikZ). Bật driver vẽ nhanh qua `\usepackage[draw]{fastset}` hoặc `\usepackage[all]{fastset}` (hỗ trợ `[table]`, `[nodraw]`).

<a id="sec-2-index"></a>

### Quy chuẩn Cú pháp Lệnh (`design-016`)

- **Cú pháp đơn thức chuẩn (`{id}[keys]`):** `\Set<Cmd>{<id>}[<key>=<val>, ...]` (chữ ký `{ m O{} }`; không lặp `id=` trong `[...]`).
- **Truy xuất giá trị & biến:** `\SetVal{<id>.<prop>}` (expandable), `\SetGet{<id>.<prop>}[into=\macro]`, `\SetPrint{<id>.<prop>}[<opts>]`.
- **Quy ước khóa:** Toàn bộ khóa công khai dùng `kebab-case` (chữ thường, nối bằng dấu `-`).

## 2. Bảng Tra cứu Nhanh Toàn bộ API (Master Quick-Reference Index)

### Bảng 2.1 — Lệnh LaTeX2e Dành cho Người dùng (`src/`)

| Lệnh / Môi trường | Phân hệ | Cú pháp gọi chuẩn | Chức năng tóm tắt (1 dòng) |
| :--- | :--- | :--- | :--- |
| `\SetVersion` | Cấu hình (`L0`) | `\SetVersion` *(expandable)* | Trả về chuỗi phiên bản gói hiện tại (`3.0.0`). |
| `\SetVersionDate` | Cấu hình (`L0`) | `\SetVersionDate` *(expandable)* | Trả về ngày phát hành phiên bản gói (`2026/11/22`). |
| `\SetRequireVersion` | Cấu hình (`L0`) | `\SetRequireVersion{<ver>}` | Kiểm tra phiên bản tối thiểu, phát lỗi `version-too-old` nếu cũ hơn. |
| `\SetSetup` | Cấu hình (`L0`) | `\SetSetup{<keys>}` | Thiết lập cấu hình toàn cục (`on-error`, `locale`, `backend`). |
| `\SetSetupPush` | Cấu hình (`L0`) | `\SetSetupPush` | Lưu trạng thái cấu hình `\SetSetup` hiện tại lên ngăn xếp. |
| `\SetSetupPop` | Cấu hình (`L0`) | `\SetSetupPop` | Khôi phục trạng thái cấu hình `\SetSetup` từ đỉnh ngăn xếp. |
| `\SetClearWorkspace` | Phạm vi (`L2`) | `\SetClearWorkspace` | Xóa toàn bộ đối tượng đã đăng ký trong phiên làm việc hiện tại. |
| `\SetScopeBegin` | Phạm vi (`L2`) | `\SetScopeBegin` | Mở phạm vi đối tượng cục bộ (đánh dấu số lượng đối tượng hiện có). |
| `\SetScopeEnd` | Phạm vi (`L2`) | `\SetScopeEnd` | Đóng phạm vi và dọn các đối tượng được tạo kể từ `\SetScopeBegin`. |
| `SetScope` *(env)* | Phạm vi (`L2`) | `\begin{SetScope}...\end{SetScope}` | Môi trường tự động bọc `\SetScopeBegin` và `\SetScopeEnd`. |
| `\SetReal` | Khoảng thực (`L3`) | `\SetReal{id}[expr=...]` | Khai báo tập số thực từ hợp/hiệu/giao các khoảng. |
| `\SetEval` | Khoảng thực (`L3`) | `\SetEval{id}[expr=...]` | Tính biểu thức tập hợp tổng quát (thực hoặc giao $\mathbb{Z}/\mathbb{N}$). |
| `\SetRelation` | Khoảng thực (`L3`) | `\SetRelation{id}[type=..., first=..., second=...]` | Kiểm tra quan hệ `subset`, `equal`, `disjoint` giữa 2 tập thực. |
| `\SetFromIneq` | Bất phương trình (`L4`) | `\SetFromIneq{id}[var=..., expr=...]` | Giải BPT bậc $\le 2$, trị tuyệt đối, phân thức, hệ `and`/`or`. |
| `\SetParamInterval` | Tham số $m$ (`L4`) | `\SetParamInterval{id}[param=m, expr=...]` | Khai báo khoảng có đầu mút phụ thuộc tuyến tính theo $m$. |
| `\SetParamCondition` | Tham số $m$ (`L4`) | `\SetParamCondition{id}[cond=..., domain-m=...]` | Giải điều kiện tham số $m$ (`\cap = empty`, `\subset`, `length=L`, `int-count=k`, ...). |
| `\SetFinite` | Hữu hạn (`L4`) | `\SetFinite{id}[elements=...\|rule=...]` | Tạo tập hữu hạn bằng liệt kê phần tử hoặc Set-Builder. |
| `\SetPowerSet` | Hữu hạn (`L4`) | `\SetPowerSet{id}[of=..., include=..., ...]` | Tính $\mathcal{P}(A)$ bằng `BigInt` ($2^n$) và liệt kê có lọc. |
| `\SetBetween` | Hữu hạn (`L4`) | `\SetBetween{id}[lower=..., upper=..., ...]` | Đếm và liệt kê các tập $X$ thỏa $A \subseteq X \subseteq B$. |
| `\SetCartesian` | Hữu hạn (`L4`) | `\SetCartesian{id}[first=..., second=..., relation=...]` | Tính tích Đề-các $A \times B$ và 6 cờ tính chất quan hệ nhị phân. |
| `\SetVenn` | Biểu đồ Ven (`L4`) | `\SetVenn{id}[sets=..., universe=...]` | Tính các miền nguyên tử Ven từ 2–3 tập hữu hạn cụ thể. |
| `\SetVennCount` | Biểu đồ Ven (`L4`) | `\SetVennCount{id}[mode=exact\|bounds, ...]` | Giải bài toán đếm Ven 2–3 tập hoặc cận cực trị Fréchet. |
| `\LogicExpr` | Logic (`L4`) | `\LogicExpr{id}[expr=..., vars=..., normal-forms=...]` | Lập bảng chân trị $2^n$ hàng, phân loại và sinh DNF/CNF. |
| `\LogicEquiv` | Logic (`L4`) | `\LogicEquiv{id}[mode=equiv\|infer, ...]` | Kiểm tra tương đương logic hoặc tính hợp lệ của suy diễn. |
| `\LogicTransform` | Logic (`L4`) | `\LogicTransform{id}[expr=..., op=...]` | Biến đổi AST (`negate`, `converse`, `inverse`, `contrapositive`, `demorgan`). |
| `\LogicCondition` | Điều kiện (`L4`) | `\LogicCondition{id}[p=..., q=..., domain=...]` | Xác định ĐK cần, ĐK đủ, ĐK cần và đủ kèm phản ví dụ. |
| `\LogicQuantifier` | Lượng từ (`L4`) | `\LogicQuantifier{id}[quant=..., pred=..., domain=...]` | Phủ định và kiểm chứng mệnh đề $\forall, \exists$ (kể cả trên $\mathbb{R}$). |
| `\LogicKarnaugh` | Karnaugh (`L4`) | `\LogicKarnaugh{id}[vars=..., minterms=...\|expr=...]` | Rút gọn hàm Boole 2–4 biến bằng Quine–McCluskey. |
| `\SetVal` | Truy xuất (`L5`) | `\SetVal{id.field}` | Truy xuất giá trị trường Payload hoàn toàn **expandable**. |
| `\SetValStrict` | Truy xuất (`L5`) | `\SetValStrict{id.field}` | Truy xuất thuộc tính (làm ấm Lazy Cache) và phát lỗi `l3msg` nếu thiếu `id` hoặc trường. |
| `\SetPrint` | Truy xuất (`L5`) | `\SetPrint{id}[fmt=tex\|raw, sep=...]` | In biểu diễn `tex` hoặc `raw` của đối tượng (dùng trong math mode cho tập hợp). |
| `\SetGet` | Truy xuất (`L5`) | `\SetGet{id.field}[into=\macro]` | Gán giá trị trường Payload vào macro đích an toàn. |

### Bảng 2.2 — API Lập trình Lõi `expl3` Công khai (`src/`)

| Hàm `expl3` | Module | Chữ ký (Signature) | Chức năng tóm tắt |
| :--- | :--- | :--- | :--- |
| `\fastset_tx_reset_error:` | `kernel` | `:` | Reset cờ lỗi trước một transaction. |
| `\fastset_error:n(n/nn)` | `kernel` | `:n`, `:nn`, `:nnn` | Phát lỗi `l3msg` và đánh dấu hủy transaction. |
| `\fastset_prng_seed:n` / `next:N` / `range:nN` | `kernel` | `:n`, `:N`, `:nN` | Bộ sinh số giả ngẫu nhiên LCG tất định. |
| `\fastset_bigint_from_int:nN` / `from_str:nN` / `to_str:nN` | `kernel` | `:nN` | Chuyển đổi qua lại giữa số nguyên lớn `BigInt` và `int`/chuỗi. |
| `\fastset_bigint_neg:nN` / `cmp:nnN` / `add:nnN` / `sub:nnN` | `kernel` | `:nN`, `:nnN` | Phép toán cộng, trừ, đảo dấu, so sánh `BigInt`. |
| `\fastset_bigint_mul:nnN` / `mul_int:nnN` / `pow_two:nN` | `kernel` | `:nnN`, `:nN` | Nhân `BigInt`, nhân với số nhỏ, tính $2^k$. |
| `\fastset_bigint_div_mod:nnNN` / `div_mod_int:nnNN` / `gcd:nnN` | `kernel` | `:nnNN`, `:nnN` | Chia lấy thương–dư và tìm $\gcd$ trên `BigInt`. |
| `\fastset_rat_reduce:nnN` / `from_int:nN` / `from_ints:nnN` / `from_str:nN` | `kernel` | `:nnN`, `:nN` | Khởi tạo và tối giản phân số `Rat`. |
| `\fastset_rat_neg:nN` / `add:nnN` / `sub:nnN` / `mul:nnN` / `div:nnN` | `kernel` | `:nN`, `:nnN` | Phép toán số học chính xác trên `Rat`. |
| `\fastset_rat_cmp:nnN` / `sign:n` / `floor_int:nN` / `ceil_int:nN` / `to_tex:nN` | `kernel` | `:nnN`, `:n`, `:nN` | So sánh, xét dấu, làm tròn sàn/trần và xuất TeX cho `Rat`. |
| `\fastset_quadrad_make:nnnN` / `cmp:nnN` / `floor_int:nN` / `ceil_int:nN` | `kernel` | `:nnnN`, `:nnN`, `:nN` | Khởi tạo, so sánh chính xác và làm tròn $a + b\sqrt{r}$. |
| `\fastset_ep_make:nnnnN` / `cmp:nnN` / `ceil_int:nnN` / `floor_int:nnN` | `kernel` | `:nnnnN`, `:nnN`, `:nnN` | Tạo đầu mút khoảng ($\pm\infty$ hoặc `QuadRad`), so sánh và tìm biên nguyên. |
| `\fastset_ep_inf:n` / `val:n` / `tex:n` / `closed:n` | `kernel` | `:n` | Bộ truy xuất thành phần (expandable) của `Endpoint`. |
| `\fastset_validate_id:nN` / `dispatch_target_keys:nnnN` / `dual_entry_read:N` | `parser` | `:nN`, `:nnnN`, `:N` | Kiểm tra ID hợp lệ và đọc cú pháp kép cho mọi lệnh. |
| `\fastset_parse_quadrad:nNN` / `parse_endpoint:nnN` / `parse_interval_expr:nN` | `parser` | `:nNN`, `:nnN`, `:nN` | Phân tích chuỗi số học, đầu mút và danh sách khoảng. |
| `\fastset_parse_ineq_expr:nnN` / `parse_set_expr:nN` / `parse_setbuilder:nN` | `parser` | `:nnN`, `:nN` | Phân tích AST bất phương trình, biểu thức tập hợp và Set-Builder. |
| `\fastset_parse_logic_expr:nN` / `logic_collect_subexprs:nN` | `parser` | `:nN` | Phân tích AST mệnh đề logic và thu thập biểu thức con post-order. |
| `\fastset_store_exists:n` / `tx_begin:n` / `tx_put:nn` / `tx_put:nx` / `tx_commit:nN` | `store` | `:n`, `:nn`, `:nx`, `:nN` | Giao dịch nguyên tử vào Store theo `id`. |
| `\fastset_store_put:nnn` / `store_put:nnx` / `store_get:nnN` / `store_val_expandable:nn` | `store` | `:nnn`, `:nnN`, `:nn` | Đọc/ghi trực tiếp vào bảng đối tượng và truy xuất expandable. |
| `\fastset_store_register_lazy:nn` / `store_ensure_warm:n` | `store` | `:nn`, `:n` | Đăng ký và kích hoạt tính toán lười (Lazy Cache). |
| `\fastset_interval_nonempty:nnN` / `real_normalize:NN` / `real_complement:NN` | `real` | `:nnN`, `:NN` | Kiểm tra khoảng khác rỗng, chuẩn hóa hợp khoảng và lấy phần bù. |
| `\fastset_real_union:NNN` / `intersect:NNN` / `diff:NNN` / `symdiff:NNN` | `real` | `:NNN` | Các phép toán tập hợp trên danh sách khoảng chuẩn hóa. |
| `\fastset_real_format_tex:NN` / `lazy_analyze:n` / `commit_seq:nNn` / `pick_witness:NN` | `real` | `:NN`, `:n`, `:nNn` | Xuất TeX khoảng, phân tích lười, lưu Store và chọn điểm chứng nhân. |
| `\fastset_ineq_parse_poly:nnN` / `ineq_solve_to_seq:nnN` | `ineq` | `:nnN` | Phân tích đa thức bậc $\le 2$ và giải BPT ra danh sách khoảng. |
| `\fastset_bigint_binom:nnN` / `finite_commit_seq:nNn` | `finite` | `:nnN`, `:nNn` | Tính tổ hợp $\binom{n}{k}$ trên `BigInt` và lưu tập hữu hạn. |
| `\fastset_logic_collect_vars:nN` / `eval_ast:nN` / `ast_to_tex:nN` / `eval_table:VN` | `logic` | `:nN`, `:VN` | Trích biến, lượng giá AST, xuất TeX và dựng bảng chân trị. |
| `\fastset_query_value:n` / `query_value_kv:n` | `access` | `:n` | Bộ giải mã khóa truy xuất expandable cho `\SetVal`. |

### Bảng 2.3 — Lệnh Driver Sư phạm, Khảo thí & Đồ họa TikZ (`drivers/`)

| Gói Driver | Lệnh | Payload đầu vào | Chức năng tóm tắt (1 dòng) |
| :--- | :--- | :--- | :--- |
| `fastset-table-driver` | `\SetPrintSteps` | `real-set`, `param-cond`, `finite-set` | Sinh lời giải tự luận từng bước chuẩn SGK tiếng Việt. |
| `fastset-table-driver` | `\SetPrintVennReport` | `venn` | Trình bày công thức cộng/Fréchet kèm bảng kê miền nguyên tử. |
| `fastset-table-driver` | `\SetPrintElements` | `finite-set` / bất kỳ | In danh sách phần tử ngăn cách bằng dấu `; ` chuẩn Việt Nam. |
| `fastset-table-driver` | `\SetPrintBetween` | `between` | Trình bày đếm và liệt kê các tập $X$ thỏa $A \subseteq X \subseteq B$. |
| `fastset-table-driver` | `\LogicPrintTruthTable` | `logic-expr` | Dựng bảng chân trị `tabular` nhiều cột với ký hiệu `Đ/S`, `T/F`, `1/0`. |
| `fastset-table-driver` | `\LogicExplain` | `logic-condition`, `logic-quantifier`, `logic-equiv`, `logic-transform` | Xuất lập luận tự luận tiếng Việt cho các bài toán logic. |
| `fastset-exam` | `\SetBuildTrueFalse` | — (tạo `exam-tf`) | Chọn tất định 4 câu Đúng/Sai (`NB`–`TH`–`VD`–`VDC`) theo `seed`. |
| `fastset-exam` | `\SetPrintTrueFalseItems` | `exam-tf` | In đề Đúng/Sai chế độ `student` (ẩn đáp án) hoặc `teacher` (`1col`/`2col`). |
| `fastset-exam` | `\SetFormatShortAnswer` | Số thập phân / phân số | Làm tròn nửa ra xa $0$, chuẩn hóa `-0` $\to$ `0`, chặn $\le 4$ ký tự. |
| `fastset-tikz-driver` | `\SetTheme` | — | Áp dụng theme cục bộ (`\SetTheme{...}`) hoặc toàn cục (`\SetTheme*{...}`). |
| `fastset-tikz-driver` | `\SetDefineTheme` | — | Định nghĩa theme con kế thừa từ `<base>` (`\SetDefineTheme{<tên>}[<base>]{<keys>}`). |
| `fastset-tikz-driver` | `\SetThemeStyle` | *(Expandable)* | Truy xuất giá trị tham số style hiện hành (`theme`, `bg`, `dark`, `primary`...). |
| `fastset-tikz-driver` | `\SetDrawNumberLine` | `real-set` / `param-cond` | Vẽ trục số thực Z-Order 5 lớp (`rank`/`linear`, ngoặc `vn`/`dot`, so le nhãn). |
| `fastset-tikz-driver` | `\SetDrawCompareLines` | 2–4 `real-set` | Vẽ so sánh nhiều trục số trên cùng thang `rank` (hỗ trợ fallback Beamer). |
| `fastset-tikz-driver` | `\SetDrawNumberHierarchy` | `samples={...}` | Vẽ 5 tập số lồng nhau $\mathbb{N}^* \subset \mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$ và chấm điểm mẫu. |
| `fastset-tikz-driver` | `\SetDrawVenn` | `venn` | Vẽ biểu đồ Ven 2–3 tập, tô miền logic `shade` và ghi số lượng có halo. |
| `fastset-tikz-driver` | `\SetDrawHasse` | `power-set` / `between` | Vẽ biểu đồ Hasse phân cấp theo lực lượng tập con. |
| `fastset-tikz-driver` | `\SetDrawCartesian` | `cartesian` | Vẽ lưới tọa độ Đề-các $A \times B$ và tô nổi các cặp thuộc `relation`. |
| `fastset-tikz-driver` | `\LogicDrawKarnaugh` | `logic-karnaugh` | Vẽ bìa Karnaugh mã Gray và khung bo nhóm (kể cả nhóm cuốn 4 góc). |
| `fastset-tikz-driver` | `\SetExportCoords` | `real-set` | Xuất các `\coordinate` TikZ tại đầu mút để người dùng chú thích thêm. |

---


### Phụ lục Mục 2 — Alias Tiền tố Thống nhất `\SetLogic*` (P2)

Nhằm thống nhất một tiền tố chính `\Set*` theo quy chuẩn `design-012`, toàn bộ 9 lệnh phân hệ logic đều có alias tương đương giữ nguyên chữ ký và hành vi:

- `\SetLogicCondition` (`\LogicCondition`), `\SetLogicKarnaugh` (`\LogicKarnaugh`), `\SetLogicExpr` (`\LogicExpr`), `\SetLogicEquiv` (`\LogicEquiv`), `\SetLogicTransform` (`\LogicTransform`), `\SetLogicQuantifier` (`\LogicQuantifier`)
- `\SetLogicPrintTruthTable` (`\LogicPrintTruthTable`), `\SetLogicExplain` (`\LogicExplain`), `\SetLogicDrawKarnaugh` (`\LogicDrawKarnaugh`)


<a id="sec-3-syntax-keys"></a>
## 3. Hệ thống Tùy chọn Gói & Khóa Cấu hình (`l3keys` Schemas)

Gói `fastset` **không sử dụng tùy chọn preamble** (`\usepackage{fastset}`); toàn bộ cấu hình được truyền qua các `l3keys` module cục bộ trên từng lệnh.

### 3.1. Nhóm Khoảng thực, Bất phương trình & Tham số $m$

| Module `l3keys` | Khóa (`Key`) | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- | :--- |
| `fastset / real` | `id` | Chuỗi ID hợp lệ | *(bắt buộc)* | Định danh đối tượng (có thể truyền qua `{id}`). |
| `fastset / real` | `expr` | Biểu thức khoảng / `R` / `empty` | *(bắt buộc)* | VD: `(-\infty; 2] \cup (3; 5)`. |
| `fastset / real` | `sep` | Ký tự phân cách | `;` | Dấu phân cách đầu mút khi phân tích. |
| `fastset / real` | `label` | Chuỗi / TeX | Giá trị `id` | Nhãn hiển thị khi vẽ trục hoặc in lời giải. |
| `fastset / eval` | `id` | Chuỗi ID hợp lệ | *(bắt buộc)* | Định danh kết quả phép tính. |
| `fastset / eval` | `expr` | Biểu thức tập hợp | *(bắt buộc)* | Hỗ trợ `\cup`, `\cap`, `\setminus`, `\Delta`, `C(...)`, `\sim`. |
| `fastset / eval` | `universe` | ID / khoảng vũ trụ | `R` | Vũ trụ dùng cho phép lấy phần bù `C(...)`. |
| `fastset / eval` | `label` | Chuỗi / TeX | Giá trị `id` | Nhãn hiển thị. |
| `fastset / relation` | `id` | Chuỗi ID hợp lệ | *(bắt buộc)* | Định danh đối tượng kết quả `relation`. |
| `fastset / relation` | `type` | `subset` \| `equal` \| `disjoint` | `subset` | Loại quan hệ cần kiểm tra. |
| `fastset / relation` | `first`, `second` | ID tập thực | *(bắt buộc)* | Hai tập hợp tham gia so sánh. |
| `fastset / fromineq` | `id` | Chuỗi ID hợp lệ | *(bắt buộc)* | Định danh tập nghiệm. |
| `fastset / fromineq` | `var` | Tên biến | `x` | Tên biến đại số trong BPT. |
| `fastset / fromineq` | `expr` | BPT / hệ BPT | *(bắt buộc)* | Bậc $\le 2$, `abs(...)`, `(P)/(Q)`, nối bằng `and`/`or`. |
| `fastset / fromineq` | `domain` | Tập thực | `R` | Miền xác định tham chiếu. |
| `fastset / fromineq` | `label` | Chuỗi / TeX | Giá trị `id` | Nhãn hiển thị. |
| `fastset / paraminterval` | `id` | Chuỗi ID hợp lệ | *(bắt buộc)* | Định danh khoảng tham số. |
| `fastset / paraminterval` | `param` | Tên tham số | `m` | Ký hiệu tham số tuyến tính. |
| `fastset / paraminterval` | `expr` | Khoảng tuyến tính theo `m` | *(bắt buộc)* | VD: `[m-1; m+3]` hoặc `(-\infty; 2m)`. |
| `fastset / paraminterval` | `require-nonempty` | `true` \| `false` | `false` | Tự động thêm điều kiện khác rỗng cho đầu mút. |
| `fastset / paramcond` | `id` | Chuỗi ID hợp lệ | *(bắt buộc)* | Định danh tập nghiệm tham số $m$. |
| `fastset / paramcond` | `cond` | Điều kiện tham số | *(bắt buộc)* | `A \cap B = empty`, `A \cap B != empty`, `A \subset B`, `is-interval(A \cup B)`, `length(A \cap B) = L`, `int-count(A \cap B) = k`. |
| `fastset / paramcond` | `domain-m` | Khoảng thực / `R` | `R` | Miền giá trị của $m$ (bắt buộc bị chặn khi dùng `int-count`). |

### 3.2. Nhóm Tập Hữu hạn & Biểu đồ Ven

| Module `l3keys` | Khóa (`Key`) | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- | :--- |
| `fastset / finite` | `id` | Chuỗi ID hợp lệ | *(bắt buộc)* | Định danh tập hữu hạn. |
| `fastset / finite` | `elements` | Danh sách phân cách `,` hoặc `;` | *(trống)* | Liệt kê tường minh các phần tử. |
| `fastset / finite` | `rule` | Biểu thức Set-Builder | *(trống)* | VD: `x \in Z : x^2 <= 4 and x != 0`. |
| `fastset / finite` | `sort` | `true` \| `false` | `true` | Sắp xếp tăng dần (số) hoặc từ điển và khử trùng. |
| `fastset / finite` | `label` | Chuỗi / TeX | Giá trị `id` | Nhãn hiển thị. |
| `fastset / powerset` | `id` | Chuỗi ID hợp lệ | *(bắt buộc)* | Định danh đối tượng $\mathcal{P}(A)$. |
| `fastset / powerset` | `of` | ID `finite-set` | *(bắt buộc)* | Tập gốc $A$ (tính lực lượng đến $2^{50}+$, liệt kê khi $|A| \le 10$). |
| `fastset / powerset` | `size` | Số nguyên | *(tất cả)* | Lọc các tập con có đúng `size` phần tử. |
| `fastset / powerset` | `proper-only` | `true` \| `false` | `false` | Loại trừ chính tập $A$ ($X \subsetneq A$). |
| `fastset / powerset` | `include`, `exclude` | Danh sách phần tử | *(trống)* | Bắt buộc chứa (`include`) hoặc loại trừ (`exclude`) phần tử. |
| `fastset / between` | `id` | Chuỗi ID hợp lệ | *(bắt buộc)* | Định danh kết quả bài toán $A \subset X \subset B$. |
| `fastset / between` | `lower`, `upper` | ID `finite-set` | *(bắt buộc)* | Tập cận dưới $A$ và cận trên $B$. |
| `fastset / between` | `size` | Số nguyên | *(tất cả)* | Lọc các tập $X$ có đúng `size` phần tử. |
| `fastset / between` | `strict-lower`, `strict-upper` | `true` \| `false` | `false` | Yêu cầu $A \subsetneq X$ hoặc $X \subsetneq B$. |
| `fastset / cartesian` | `id` | Chuỗi ID hợp lệ | *(bắt buộc)* | Định danh tích Đề-các. |
| `fastset / cartesian` | `first`, `second` | ID `finite-set` | *(bắt buộc)* | Hai tập hữu hạn tạo $A \times B$. |
| `fastset / cartesian` | `relation` | Vị từ theo `a`, `b` | *(tùy chọn)* | VD: `a < b`, `a = b`, `a <= b`, `a + b = 5`, `(a+b) mod 2 = 0`. |
| `fastset / venn` | `id` | Chuỗi ID hợp lệ | *(bắt buộc)* | Định danh bài toán Ven. |
| `fastset / venn` | `sets` | Danh sách 2 hoặc 3 ID `finite-set` | *(bắt buộc)* | Các tập thành phần. |
| `fastset / venn` | `universe` | ID `finite-set` | *(tùy chọn)* | Tập vũ trụ $U$ để tính `neither_card`. |
| `fastset / venn_count` | `id` | Chuỗi ID hợp lệ | *(bắt buộc)* | Định danh kết quả đếm Ven. |
| `fastset / venn_count` | `mode` | `exact` \| `bounds` | `exact` | `exact` giải hệ 2–3 tập; `bounds` tính cận Fréchet. |
| `fastset / venn_count` | `universe` | Số nguyên không âm | `0` | Lực lượng $|U|$. |
| `fastset / venn_count` | `sets` | Danh sách 2–3 tên tập | *(bắt buộc)* | Tên ký hiệu các tập (VD: `T, L, H`). |
| `fastset / venn_count` | `labels` | Danh sách nhãn TeX | *(tùy chọn)* | Nhãn hiển thị tương ứng từng tập. |
| `fastset / venn_count` | `counts` | Danh sách `key:val` | *(bắt buộc)* | VD: `T:25, L:22, T&L:10, T&L&H:3, none:5`. |

### 3.3. Nhóm Logic Mệnh đề, Điều kiện, Lượng từ & Karnaugh

| Module `l3keys` | Khóa (`Key`) | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- | :--- |
| `fastset / logicexpr` | `id`, `expr`, `label` | ID / Biểu thức logic / TeX | *(expr bắt buộc)* | Biểu thức hỗ trợ `\neg`, `\land`, `\lor`, `xor`, `=>`, `<=>`. |
| `fastset / logicexpr` | `vars` | Danh sách $1..4$ tên biến | Tự trích xuất | Thứ tự cột biến trong bảng chân trị. |
| `fastset / logicexpr` | `normal-forms` | `true` \| `false` | `false` | Bật tính toán dạng chuẩn `dnf` và `cnf`. |
| `fastset / logicequiv` | `id`, `vars`, `label` | ID / Danh sách biến / TeX | *(trống)* | Khai báo đối tượng so sánh. |
| `fastset / logicequiv` | `mode` | `equiv` \| `infer` | `equiv` | So sánh tương đương (`lhs`, `rhs`) hoặc suy diễn (`premises`, `conclusion`). |
| `fastset / logicequiv` | `lhs`, `rhs` | Biểu thức logic | *(khi `equiv`)* | Hai vế cần kiểm tra tương đương. |
| `fastset / logicequiv` | `premises`, `conclusion` | Danh sách BT / BT | *(khi `infer`)* | Tiền đề (phân cách `,`) và kết luận cần kiểm chứng. |
| `fastset / logictransform` | `id`, `expr`, `vars`, `label` | ID / BT / Biến / TeX | *(expr bắt buộc)* | Biểu thức nguồn cần biến đổi. |
| `fastset / logictransform` | `op` | `negate` \| `converse` \| `inverse` \| `contrapositive` \| `demorgan` | `demorgan` | Phép biến đổi AST; `converse`/`inverse`/`contrapositive` yêu cầu gốc là `=>`. |
| `fastset / logiccond` | `id`, `p`, `q`, `var`, `domain`, `label` | ID / BPT / Biến / Miền | `var=x, domain=R` | `domain` nhận `R`, khoảng thực, tập hữu hạn `{...}` hoặc ID. |
| `fastset / logicquant` | `id`, `quant`, `var`, `domain`, `pred`, `label` | `forall`\|`exists` / Biến / Miền / Vị từ | `quant=forall, var=x, domain=R` | Hỗ trợ `\forall`, `\exists`, vị từ đại số và `domain` hữu hạn hoặc thực. |
| `fastset / logickarnaugh` | `id`, `vars`, `minterms`, `expr`, `label` | ID / $2..4$ biến / Danh sách chỉ số / BT | *(trống)* | Cung cấp (`vars` + `minterms`) hoặc `expr`. |

### 3.4. Nhóm Truy xuất (`L5`) & Drivers (`L6`)

| Module `l3keys` | Khóa (`Key`) | Kiểu / Giá trị hợp lệ | Mặc định | Tác dụng & Ràng buộc |
| :--- | :--- | :--- | :--- | :--- |
| `fastset / print` | `id` | ID đối tượng | *(bắt buộc)* | Đối tượng cần in. |
| `fastset / print` | `fmt` | `tex` \| `raw` | `tex` | Định dạng xuất. |
| `fastset / print` | `sep` | `semicolon` \| `comma` | `semicolon` | Dấu phân cách phần tử khi in tập hữu hạn. |
| `fastset / get` | `id`, `into` | `id.field` / `\macro` | *(bắt buộc)* | Đọc trường `id.field` vào macro `\macro` (kiểm tra bảo vệ macro). |
| `fastset / printelems` | `id`, `sep` | ID / Chuỗi phân cách | `sep={;~}` | Dấu phân cách phần tử tập hữu hạn. |
| `fastset / printbetween` | `id`, `max-items` | ID / Số nguyên | `max-items=16` | Giới hạn số tập $X$ được liệt kê tường minh. |
| `fastset / printtruthtable` | `id`, `labels` | `ds` \| `tf` \| `10` | `ds` | Bộ ký hiệu chân trị `Đ/S`, `T/F`, hoặc `1/0`. |
| `fastset / shortanswer` | `val`, `target`, `decimals`, `sep` | Số / `\macro` / Nguyên / Ký tự | `decimals=2, sep=,` | Làm tròn nửa ra xa $0$, chặn độ dài $\le 4$ ký tự. |
| `fastset / buildtf` | `id`, `topic`, `seed`, `label` | `real`\|`finite`\|`logic`\|`mixed` / Nguyên | `topic=mixed, seed=1` | Sinh tất định 4 câu Đúng/Sai `NB`–`VDC`. |
| `fastset / printtf` | `id`, `mode`, `layout` | `student`\|`teacher`, `1col`\|`2col` | `mode=student, layout=1col` | `student` ẩn tuyệt đối đáp án và mức độ. |
| `fastset / tikztheme` | `parent`, `bg`, `dark-theme`, `primary`, `secondary`, `accent`, `text` | Tên preset / Màu / `none` / `bool` | `parent=sgk-vietnam` | Dùng trong `\SetTikzThemeDefine`. |
| `fastset / tikznumline` | `id`, `scale-mode`, `bracket-style`, `stagger-labels`, `show-discard`, `width`, `theme`, `bg` | `rank`\|`linear`, `vn`\|`dot`, `bool`, `fp` | `rank, vn, true, true, 10` | Điều khiển vẽ trục số đơn. |
| `fastset / tikzcompare` | `id`, `bracket-style`, `step`, `width`, `row-gap`, `theme`, `bg` | `vn`\|`dot`, `none`\|`beamer`, `fp` | `vn, none, 10, 1.1` | Vẽ so sánh 2–4 trục trên cùng thang `rank`. |
| `fastset / tikzhier` | `samples`, `width`, `theme`, `bg` | Danh sách số, `fp` | `3, 0, -2, 1/2, sqrt(2)`, `9` | Vẽ sơ đồ bao hàm $\mathbb{N}^* \subset \dots \subset \mathbb{R}$. |
| `fastset / tikzvenn` | `id`, `shade`, `show-counts`, `radius`, `theme`, `bg` | ID, BT logic, `bool`, `fp` | `true, 1.45` | Tô miền Ven và ghi số liệu có halo. |
| `fastset / tikzhasse` | `id`, `xgap`, `ygap`, `theme`, `bg` | ID, `fp` | `1.6, 1.1` | Vẽ biểu đồ Hasse tập con. |
| `fastset / tikzcart` | `id`, `step`, `theme`, `bg` | ID, `fp` | `0.85` | Vẽ lưới Đề-các $A \times B$. |
| `fastset / tikzkmap` | `id`, `cell`, `theme`, `bg` | ID, `fp` | `0.85` | Vẽ bìa Karnaugh và vòng nhóm tối thiểu. |
| `fastset / tikzexport` | `id`, `prefix`, `width` | ID, chuỗi, `fp` | `prefix=fs_, width=10` | Xuất `\coordinate (<prefix>ep<k>)`. |

---

<a id="sec-4-commands"></a>
## 4. Đặc tả Chi tiết Từng Lệnh & Môi trường

### 4.1. Phân hệ Khoảng thực, Bất phương trình & Tham số $m$

#### `\SetReal`
- **Cú pháp:** `\SetReal{<id>}[ expr = { <interval_expr> }, sep = <sep>, label = { <tex> } ]` (hỗ trợ Dual-Entry).
- **Tham số & Khóa:** `<id>` (ID đối tượng duy nhất); `expr` (biểu thức khoảng như `(-\infty; 2] \cup (3; +\infty)`, `R`, `empty`); `sep` (mặc định `;`); `label` (mặc định `<id>`).
- **Tác dụng & Hành vi:** Phân tích từng khoảng bằng `QuadRad`/`Endpoint`, chạy thuật toán Sweep-Line (`\fastset_real_normalize:NN`) để gộp các khoảng giao/kề có ít nhất một đầu mút đóng và giữ nguyên hai khoảng mở kề nhau. Lưu `kind = real-set` và đăng ký Lazy Cache (`\fastset_real_lazy_analyze:n`).
- **MWE:**
```latex
\SetReal{A}[ expr = { (-\infty; 3) \cup [3; 5] }, label = A ]
% Kết quả chuẩn hóa: (-\infty; 5], interval_count = 1
$\SetPrint{A}$
```

#### `\SetEval`
- **Cú pháp:** `\SetEval{<id>}[ expr = { <set_expr> }, universe = <U>, label = { <tex> } ]`
- **Tham số & Khóa:** `expr` hỗ trợ `\cup`, `\cap`, `\setminus`, `\Delta`, `C(...)`, `\sim` (và từ khóa `cup`, `cap`, `diff`, `symdiff`, `Z`, `N`, `N*`, `R`); `universe` (mặc định `R`).
- **Tác dụng & Hành vi:**
  - Nếu biểu thức chỉ gồm các tập `real-set`: tính toán chính xác bằng đại số khoảng thực và lưu `kind = real-set`.
  - Nếu có giao với `Z`, `N`, `N*`: kiểm tra tính bị chặn; nếu không bị chặn sẽ phát lỗi `unbounded-finite-operation` (không treo vòng lặp), nếu bị chặn sẽ trích xuất toàn bộ số nguyên và lưu `kind = finite-set`.
  - Nếu các toán hạng là `finite-set`: tính toán đại số tập hữu hạn và lưu `kind = finite-set`.
- **MWE:**
```latex
\SetReal{A}[ expr = { [-2; 4) } ]
\SetEval{AZ}[ expr = { A \cap Z } ] % Kết quả: {-2; -1; 0; 1; 2; 3}, card = 6
```

#### `\SetRelation`
- **Cú pháp:** `\SetRelation{<id>}[ type = subset|equal|disjoint, first = <id1>, second = <id2> ]`
- **Tác dụng & Hành vi:** Kiểm tra $A \subseteq B$ (`A \setminus B = \varnothing`), $A = B$ (`A \Delta B = \varnothing`), hoặc $A \cap B = \varnothing$, lưu `kind = relation` và trường `holds` (`true`/`false`).
- **MWE:**
```latex
\SetReal{A}[ expr = { [1; 3] } ]
\SetReal{B}[ expr = { (0; 4) } ]
\SetRelation{Rel}[ type = subset, first = A, second = B ] % holds = true
```

#### `\SetFromIneq`
- **Cú pháp:** `\SetFromIneq{<id>}[ var = x, expr = { <ineq_expr> }, domain = R, label = { <tex> } ]`
- **Tác dụng & Hành vi:** Giải chính xác bất phương trình bậc 1, bậc 2 (kể cả $\Delta = 0$ và nghiệm vô tỉ $\sqrt{\Delta}$ qua `QuadRad`), giá trị tuyệt đối `abs(P(x)) <op> c`, phân thức `(P(x))/(Q(x)) <op> 0` (luôn loại nghiệm mẫu $Q(x)=0$ bằng ngoặc mở), và tổ hợp `and`/`or`. Lưu `kind = real-set` kèm `raw_expr`, `var`.
- **MWE:**
```latex
\SetFromIneq{S}[ expr = { (x - 1)/(x + 2) >= 0 } ]
% Tập nghiệm: (-\infty; -2) \cup [1; +\infty)
```

#### `\SetParamInterval`
- **Cú pháp:** `\SetParamInterval{<id>}[ param = m, expr = { [a(m); b(m)] }, require-nonempty = true|false ]`
- **Tác dụng & Hành vi:** Phân tích đầu mút tuyến tính $a \cdot m + b$ (với $a, b \in \mathbb{Q}$) hoặc $\pm\infty$. Khi `require-nonempty = true`, tự động sinh tập điều kiện khác rỗng cho $m$ ($a_L(m) \le b_R(m)$ hoặc $<$ nếu có đầu mút mở) lưu vào `nonempty_intervals`.
- **MWE:**
```latex
\SetParamInterval{Am}[ param = m, expr = { [m + 5; 2m - 1] }, require-nonempty = true ]
% nonempty_intervals tương ứng m >= 6
```

#### `\SetParamCondition`
- **Cú pháp:** `\SetParamCondition{<id>}[ cond = { <cond_expr> }, domain-m = { <interval> } ]`
- **Tác dụng & Hành vi:** Giải chính xác miền giá trị $m$ (kết hợp `require-nonempty` từ các tập tham số tham gia và `domain-m`) cho 5 dạng bài toán:
  1. `A \cap B = empty` hoặc `!= empty`
  2. `A \subset B`
  3. `is-interval(A \cup B)`
  4. `length(A \cap B) = L`
  5. `int-count(A \cap B) = k` (bắt buộc `domain-m` bị chặn, quét các điểm tới hạn nguyên).
- **MWE:**
```latex
\SetParamInterval{Am}[ param = m, expr = { [m; m + 2] }, require-nonempty = true ]
\SetReal{B}[ expr = { [1; 5] } ]
\SetParamCondition{P}[ cond = { Am \subset B }, domain-m = { [-5; 10] } ]
% Kết quả: m \in [1; 3], integer_count = 3
```

---

### 4.2. Phân hệ Tập Hữu hạn, Quan hệ & Biểu đồ Ven

#### `\SetFinite`
- **Cú pháp:** `\SetFinite{<id>}[ elements = { ... } | rule = { <var> \in <dom> : <pred> }, sort = true|false, label = { <tex> } ]`
- **Tác dụng & Hành vi:** Khởi tạo tập hữu hạn từ danh sách liệt kê hoặc biểu thức Set-Builder (`Z`, `N`, `N*`, hoặc ID tập hữu hạn). Lưu `kind = finite-set`, tính sẵn `card`, `is_empty`, `elements`, `min`, `max`, `sum`, `subset_count` ($2^n$ bằng `BigInt`).
- **MWE:**
```latex
\SetFinite{F}[ rule = { x \in Z : x >= -1 and x <= 2 } ] % {-1; 0; 1; 2}, sum = 2
```

#### `\SetPowerSet`
- **Cú pháp:** `\SetPowerSet{<id>}[ of = <A>, size = k, proper-only = true|false, include = {...}, exclude = {...} ]`
- **Tác dụng & Hành vi:** Tính tổng số tập con bằng `BigInt` (hỗ trợ $|A| = 50 \implies 2^{50} = 1125899906842624$ không tràn bộ nhớ). Chỉ liệt kê `subsets` khi $|A| \le 10$ (hoặc theo bộ lọc `size`/`include`/`exclude`/`proper-only`). Lưu `kind = power-set`.
- **MWE:**
```latex
\SetFinite{S}[ elements = { 1, 2, 3, 4 } ]
\SetPowerSet{P}[ of = S, include = { 1 }, exclude = { 4 }, size = 2 ]
```

#### `\SetBetween`
- **Cú pháp:** `\SetBetween{<id>}[ lower = <A>, upper = <B>, size = k, strict-lower = true|false, strict-upper = true|false ]`
- **Tác dụng & Hành vi:** Kiểm tra $A \subseteq B$; nếu $A \not\subseteq B$ trả `is_valid = false`, `card = 0`, `subsets = {}` (không crash). Nếu hợp lệ, tính số tập $X$ ($2^{|B \setminus A|}$ hoặc $\binom{|B \setminus A|}{k - |A|}$ khi có `size`, trừ biên nếu `strict-*`) bằng `BigInt` và liệt kê khi $|B \setminus A| \le 10$. Lưu `kind = between`.
- **MWE:**
```latex
\SetFinite{A}[ elements = { 1, 2 } ]
\SetFinite{B}[ elements = { 1, 2, 3, 4 } ]
\SetBetween{X}[ lower = A, upper = B ] % card = 4
```

#### `\SetCartesian`
- **Cú pháp:** `\SetCartesian{<id>}[ first = <A>, second = <B>, relation = { <pred(a,b)> } ]`
- **Tác dụng & Hành vi:** Sinh tất cả cặp $(a; b) \in A \times B$, lọc các cặp thỏa `relation` (hỗ trợ `=`, `!=`, `<`, `<=`, `>`, `>=`, `a + b = k`, `(a + b) mod k = r`, `a | b`), và tự động kiểm tra 6 cờ quan hệ nhị phân trên $A$ (`is_reflexive`, `is_symmetric`, `is_antisymmetric`, `is_transitive`, `is_equivalence`, `is_partial_order`). Lưu `kind = cartesian`.
- **MWE:**
```latex
\SetFinite{S}[ elements = { 1, 2, 3 } ]
\SetCartesian{R}[ first = S, second = S, relation = { a <= b } ] % is_partial_order = true
```

#### `\SetVenn` & `\SetVennCount`
- **Cú pháp:**
  - `\SetVenn{<id>}[ sets = { A, B[, C] }, universe = <U> ]`
  - `\SetVennCount{<id>}[ mode = exact|bounds, universe = <N>, sets = { T, L[, H] }, labels = {...}, counts = { ... } ]`
- **Tác dụng & Hành vi:**
  - `\SetVenn`: Tính giao các tập hữu hạn cụ thể và lưu lực lượng + phần tử từng miền nguyên tử (`region.10.card`, ..., `region.111.card`).
  - `\SetVennCount` (`mode = exact`): Giải nguyên lý bù trừ cho 2–3 tập; kiểm tra nghiêm ngặt không có miền nguyên tử âm (`inconsistent-venn-counts`, Fail-Before-Commit).
  - `\SetVennCount` (`mode = bounds`): Tính chặn dưới và chặn trên Fréchet (`inter_min` = $\max(0, \sum |A_i| - (k-1)|U|)$, `inter_max`, `union_min`, `union_max`, `neither_min`, `neither_max`).
- **MWE:**
```latex
\SetVennCount{V}[ mode = exact, universe = 45, sets = { T, L, H },
  counts = { T:25, L:22, H:18, T&L:10, T&H:8, L&H:6, T&L&H:3 } ]
```

---

### 4.3. Phân hệ Logic Mệnh đề, Điều kiện, Lượng từ & Karnaugh

#### `\LogicExpr`
- **Cú pháp:** `\LogicExpr{<id>}[ expr = { <logic_expr> }, vars = { p, q, ... }, normal-forms = true|false, label = { <tex> } ]`
- **Tác dụng & Hành vi:** Phân tích AST (độ ưu tiên `\neg` > `\land` > `\lor` > `xor` > `\Rightarrow` > `\Leftrightarrow`), yêu cầu $1 \le n \le 4$ biến (`too-many-logic-vars`). Duyệt $2^n$ hàng theo thứ tự chuẩn SGK giảm dần (`1,1,...,1` $\to$ `0,0,...,0`), lưu `truth_vector`, `true_count`, `classification` (`tautology`/`contradiction`/`contingency`), `minterms`, `maxterms`, bảng cột biểu thức con (`subexpr_tex`, `subexpr_cols`), và sinh `dnf`/`cnf` khi `normal-forms = true`.
- **MWE:**
```latex
\LogicExpr{L}[ expr = { p => q }, normal-forms = true ] % truth_vector = 1011
```

#### `\LogicEquiv`
- **Cú pháp:**
  - `\LogicEquiv{<id>}[ mode = equiv, lhs = { ... }, rhs = { ... }, vars = { ... } ]`
  - `\LogicEquiv{<id>}[ mode = infer, premises = { P1, P2 }, conclusion = { Q }, vars = { ... } ]`
- **Tác dụng & Hành vi:** Kiểm chứng trên toàn bộ $2^n$ hàng chân trị; nếu sai, ghi nhận hàng vi phạm đầu tiên vào `counterexample` (VD: `p=1, q=0`). Lưu `is_equiv` và `is_valid`.
- **MWE:**
```latex
\LogicEquiv{MP}[ mode = infer, premises = { p, p => q }, conclusion = { q } ] % is_valid = true
```

#### `\LogicTransform`
- **Cú pháp:** `\LogicTransform{<id>}[ expr = { ... }, op = negate|converse|inverse|contrapositive|demorgan, vars = { ... } ]`
- **Tác dụng & Hành vi:** Biến đổi trực tiếp trên cây AST và đánh giá lại bảng chân trị theo thứ tự biến gốc. Lưu `kind = logic-transform`, `source_tex`, `tex`, `truth_vector`.
- **MWE:**
```latex
\LogicTransform{C}[ expr = { p => q }, op = contrapositive ] % \neg q => \neg p
```

#### `\LogicCondition`
- **Cú pháp:** `\LogicCondition{<id>}[ p = { <ineq> }, q = { <ineq> }, var = x, domain = R|{...}|[a;b] ]`
- **Tác dụng & Hành vi:** Giải tập chân trị $T_P, T_Q$, kiểm tra $T_P \subseteq T_Q$ (`p_implies_q`) và $T_Q \subseteq T_P$ (`q_implies_p`), phân loại `condition_type` (`sufficient-and-necessary`, `sufficient-only`, `necessary-only`, `neither`) và tự động chọn nhân chứng/phản ví dụ hữu tỉ (`counterexample_pq`, `counterexample_qp`).
- **MWE:**
```latex
\LogicCondition{C}[ p = { x > 2 }, q = { x^2 > 4 }, domain = R ] % sufficient-only
```

#### `\LogicQuantifier`
- **Cú pháp:** `\LogicQuantifier{<id>}[ quant = forall|exists, var = x, domain = R|{...}|[a;b], pred = { <ineq> } ]`
- **Tác dụng & Hành vi:** Tự động lập phủ định (`neg_quant`, `neg_pred`, `neg_tex`) bằng phép đổi lượng từ và đảo quan hệ vị từ (`=` $\leftrightarrow$ `!=`, `<` $\leftrightarrow$ `>=`, `>` $\leftrightarrow$ `<=`, `and` $\leftrightarrow$ `or`). Kiểm chứng chân trị chính xác (kể cả ca nghiệm kép $\Delta = 0$ trên $\mathbb{R}$) và xuất `witness` hoặc `counterexample`.
- **MWE:**
```latex
\LogicQuantifier{Q}[ quant = forall, var = x, domain = R, pred = { x^2 - 2x + 1 > 0 } ]
% truth_value = false, counterexample = 1
```

#### `\LogicKarnaugh`
- **Cú pháp:** `\LogicKarnaugh{<id>}[ vars = { A, B, C, D }, minterms = { ... } | expr = { ... } ]`
- **Tác dụng & Hành vi:** Chạy thuật toán Quine–McCluskey cho $2..4$ biến, trích xuất Essential Prime Implicants và phủ tối thiểu các ô `1` (bao gồm nhóm cuốn biên và 4 góc), lưu `groups` và `simplified_tex`.
- **MWE:**
```latex
\LogicKarnaugh{K}[ vars = { A, B, C, D }, minterms = { 0, 2, 8, 10 } ]
% simplified_tex = \overline{B}\overline{D}, group_count = 1
```

---

### 4.4. Phân hệ Truy xuất Payload (`L5`)

#### `\SetVal` *(Expandable)*
- **Cú pháp:** `\SetVal{<id>.<field>}`
- **Tác dụng & Hành vi:** Mở rộng hoàn toàn (dùng được trong `\edef`, `\tl_set:Nx`, điều kiện so sánh). Tự động kích hoạt Lazy Analysis nếu đối tượng chưa warm. Nếu `id` không tồn tại trả về chuỗi rỗng.
- **MWE:**
```latex
\SetReal{A}[ expr = { [-1; 4) } ]
Độ dài: \SetVal{A.length}, số nguyên: \SetVal{A.integer_count}.
```

#### `\SetPrint` & `\SetGet`
- **Cú pháp:** `\SetPrint{<id>}[ fmt = tex|raw, sep = semicolon|comma ]` | `\SetGet{<id>.<field>}[ into = \macro ]`
- **Tác dụng & Hành vi:** `\SetPrint` xuất biểu diễn TeX của đối tượng (cần đặt trong `$ ... $` nếu biểu diễn chứa ký hiệu toán học như `\infty`, `\cup`, `\varnothing`). `\SetGet` gán giá trị vào macro đích `\macro`, từ chối ghi đè nếu `\macro` là macro protected của hệ thống (`protected-macro-target`).

---

### 4.5. Phân hệ Driver Sư phạm, Khảo thí (`L6 Text`) & TikZ (`L6 Graphics`)

#### `\SetPrintSteps`, `\SetPrintVennReport`, `\SetPrintElements`, `\SetPrintBetween`
- **Cú pháp:** `\SetPrintSteps{<id>}`, `\SetPrintVennReport{<id>}`, `\SetPrintElements{<id>}[ sep = {;~} ]`, `\SetPrintBetween{<id>}[ max-items = 16 ]`
- **Tác dụng & Hành vi:** Xuất lời giải tự luận tiếng Việt chuẩn SGK, bảng kê miền nguyên tử Ven (`tabular`), danh sách phần tử dùng dấu `; ` và liệt kê các tập $X$.

#### `\LogicPrintTruthTable` & `\LogicExplain`
- **Cú pháp:** `\LogicPrintTruthTable{<id>}[ labels = ds|tf|10 ]` | `\LogicExplain{<id>}`
- **Tác dụng & Hành vi:** Dựng bảng chân trị `tabular` đầy đủ cột biến và cột biểu thức con (cột kết quả in đậm); `\LogicExplain` xuất lập luận tiếng Việt cho `logic-condition`, `logic-quantifier`, `logic-equiv` và `logic-transform`.

#### `\SetBuildTrueFalse`, `\SetPrintTrueFalseItems`, `\SetFormatShortAnswer`
- **Cú pháp:**
  - `\SetBuildTrueFalse{<id>}[ topic = real|finite|logic|mixed, seed = 1 ]`
  - `\SetPrintTrueFalseItems{<id>}[ mode = student|teacher, layout = 1col|2col ]`
  - `\SetFormatShortAnswer{<val>}[ target = \macro, decimals = 2, sep = , ]`
- **Tác dụng & Hành vi:** Sinh đề Đúng/Sai 4 mức `NB`–`VDC` tất định theo `(seed + i - 1) mod k_i`; bản `student` ẩn tuyệt đối đáp án. `\SetFormatShortAnswer` làm tròn nửa ra xa $0$ trên `BigInt`/`Rat`, chuẩn hóa `-0` $\to$ `0`, và giữ nguyên `\macro` nếu chuỗi kết quả vượt quá 4 ký tự (`short-answer-overflow`).

#### Nhóm Lệnh Đồ họa TikZ (`fastset-tikz-driver.sty`)
- **`\SetTikzThemeDefine{<name>}[ parent=..., bg=..., dark-theme=..., primary=... ]`** & **`\SetTikzThemeUse{<name>}`**: Quản lý 5 preset và theme con 3 tầng.
- **`\SetDrawNumberLine{<id>}[ scale-mode=rank|linear, bracket-style=vn|dot, stagger-labels=true|false, show-discard=true|false, width=10, theme=..., bg=... ]`**: Vẽ trục số thực theo đúng thứ tự Z-Order 5 lớp (Lớp 1: nền & gạch bỏ `///`; Lớp 3: trục & đoạn giữ lại; Lớp 4: ngoặc/chấm; Lớp 5: nhãn so le có halo).
- **`\SetDrawCompareLines{<id1, id2, ...>}[ step=none|beamer, bracket-style=vn|dot, width=10, row-gap=1.1, theme=..., bg=... ]`**: Vẽ 2–4 tập trên cùng 1 thang `rank` kèm đường gióng nét đứt (Lớp 2). Khi `step=beamer` chạy trên `article`, tự động hạ cấp mượt mà không lỗi `\only`.
- **`\SetDrawNumberHierarchy[ samples={ 3, 0, -2, 1/2, sqrt(2) }, width=9, theme=..., bg=... ]`**: Vẽ 5 hộp lồng nhau $\mathbb{N}^* \subset \mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$ và chấm nhãn tự động phân loại từng mẫu.
- **`\SetDrawVenn{<id>}[ shade={...}, show-counts=true|false, radius=1.45, theme=..., bg=... ]`**: Tô miền biểu thức logic bất kỳ bằng `\clip` + `even odd rule` và ghi số lượng vùng có halo.
- **`\SetDrawHasse{<id>}[ xgap=1.6, ygap=1.1, theme=..., bg=... ]`**: Vẽ biểu đồ Hasse tập con theo tầng lực lượng.
- **`\SetDrawCartesian{<id>}[ step=0.85, theme=..., bg=... ]`**: Vẽ lưới Đề-các $A \times B$ và tô nổi cặp thuộc `relation`.
- **`\LogicDrawKarnaugh{<id>}[ cell=0.85, theme=..., bg=... ]`**: Vẽ bìa Karnaugh mã Gray và vòng nhóm tối thiểu (hỗ trợ nhóm cuốn 4 góc).
- **`\SetExportCoords{<id>}[ prefix=fs_, width=10 ]`**: Xuất tọa độ `\coordinate (<prefix>ep<k>)` trong `tikzpicture` hiện hành.

---

<a id="sec-5-access"></a>
## 5. Đặc tả Cấu trúc Payload & Dữ liệu Trao đổi (Payload Schema Contracts)

Mọi đối tượng được lưu vào Store qua `fastset_tx_*` với các khóa chuẩn hóa sau (truy xuất bằng `\SetVal{<id>.<field>}`):

| `kind` | Các trường bắt buộc (Scalar & List Fields) | Trường Lazy Cache / Giá trị biên |
| :--- | :--- | :--- |
| `real-set` | `kind`, `label`, `tex`, `intervals`, `raw_expr`, `var` | `interval_count`, `is_empty`, `is_single_interval`, `is_all_reals`, `is_bounded`, `inf`, `sup`, `length` (`\infty` nếu không bị chặn), `integer_count` (`\infty` nếu không bị chặn), `integers` (`na` nếu không bị chặn), `integer_sum`, `min_int`, `max_int` |
| `param-interval` | `kind`, `param`, `left_ep`, `right_ep`, `require_nonempty`, `nonempty_intervals`, `nonempty_cond` | — |
| `param-cond` | `kind`, `tex`, `intervals`, `raw_cond`, `lazy_warm` | Kế thừa toàn bộ trường lazy của `real-set` (`length`, `integer_count`, `integers`, ...) |
| `relation` | `kind`, `holds` (`true` \| `false`) | — |
| `finite-set` | `kind`, `label`, `card`, `is_empty`, `elements`, `elements_clist`, `tex`, `subset_count`, `min`, `max`, `sum` | `min`/`max`/`sum` rỗng nếu tập rỗng hoặc chứa phần tử phi số |
| `power-set` | `kind`, `card`, `subsets`, `is_valid` | `subsets` rỗng khi $|A| > 10$ (chỉ lưu `card` dạng `BigInt`) |
| `between` | `kind`, `card`, `subsets`, `is_valid`, `diff_card`, `lower_id`, `upper_id` | `is_valid = false`, `card = 0`, `subsets = {}` nếu $A \not\subseteq B$ |
| `cartesian` | `kind`, `domain_a`, `domain_b`, `pairs`, `rel_pairs`, `card`, `is_reflexive`, `is_symmetric`, `is_antisymmetric`, `is_transitive`, `is_equivalence`, `is_partial_order` | `domain_a`/`domain_b` phân cách bằng `;` |
| `venn` | `kind`, `mode`, `set_count`, `sets`, `universe_card`, `regions`, `outside_count`, `union_card`, `neither_card`, `exactly_1`, `exactly_2`, `at_least_2`, `region.<mask>.card`, `region.<mask>.elements` | Khi `mode = bounds`: có thêm `inter_min`, `inter_max`, `union_min`, `union_max`, `neither_min`, `neither_max` |
| `logic-expr` | `kind`, `label`, `var_count`, `vars`, `row_count`, `true_count`, `truth_vector`, `classification`, `minterms`, `maxterms`, `dnf`, `cnf`, `subexpr_count`, `subexpr_tex`, `subexpr_cols`, `ast`, `tex` | `dnf`/`cnf` rỗng nếu `normal-forms = false`; `\bot`/`\top` cho hằng sai/đúng |
| `logic-equiv` | `kind`, `label`, `mode`, `is_equiv`, `is_valid`, `counterexample`, `vars`, `tex` | `counterexample` rỗng khi `is_equiv = true` |
| `logic-transform` | `kind`, `label`, `op`, `source_tex`, `var_count`, `vars`, `truth_vector`, `true_count`, `classification`, `ast`, `tex` | — |
| `logic-condition` | `kind`, `label`, `p_implies_q`, `q_implies_p`, `condition_type`, `counterexample_pq`, `counterexample_qp`, `tp_tex`, `tq_tex`, `tex` | `counterexample_*` rỗng nếu phép kéo theo tương ứng đúng |
| `logic-quantifier` | `kind`, `label`, `quant`, `neg_quant`, `neg_pred`, `truth_value`, `witness`, `counterexample`, `neg_tex`, `tex` | `witness` chỉ có khi `exists` đúng; `counterexample` chỉ có khi `forall` sai |
| `logic-karnaugh` | `kind`, `label`, `var_count`, `vars`, `minterms`, `group_count`, `groups`, `simplified_tex`, `tex` | `groups` là danh sách `{val}{mask}{minterms_semi}{tex}` |
| `exam-tf` | `kind`, `topic`, `seed`, `item_count`, `answer_key`, `items`, `tex` | `items` là danh sách 4 phần tử `{level}{truth}{stmt}{explain}` |

---

<a id="sec-6-drivers"></a>
## 6. Điểm Tùy biến, Bảng màu, Style & Biến Trạng thái

### 6.1. 5 Preset Theme & 11 Màu RGB Chuẩn (`fastset-tikz-themes.code.tex`)
- **5 Preset tích hợp:** `sgk-vietnam` (mặc định), `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark` (`dark-theme=true`).
- **11 Tên màu công khai (luôn cập nhật khi đổi theme):**
  `fsPrimary`, `fsSecondary`, `fsAccent`, `fsKeep`, `fsDiscard`, `fsGrid`, `fsText`, `fsBg`, `fsShadeA`, `fsShadeB`, `fsHighlight`.
- **Quy tắc Halo & `bg=none`:** Khi tạo theme con bằng `\SetDefineTheme{chalkboard}[blueprint-dark]{bg=none}`, nền canvas không bị tô đè màu của preset cha.

### 6.2. Cảnh báo Nội bộ (Internal Symbols Warning)
> **Cảnh báo:** Tuyệt đối **không** gọi hoặc chỉnh sửa trực tiếp các macro và biến nội bộ có tiền tố `\__fastset_*`, `\l__fastset_*`, hoặc `\g__fastset_*`. Mọi tương tác dữ liệu phải đi qua API công khai (`\SetVal`, `\SetPrint`, `\SetGet` hoặc hàm `\fastset_*` không có hai dấu gạch dưới).

---

### 6.5. Bảng Đồng bộ Lệnh Vẽ & Theme Chuẩn (`design-013` — Phương án A)
| Nhóm | Lệnh chuẩn mới (`\Set*`, `\Logic*`) | Lệnh cũ tương thích |
|---|---|---|
| **Theme** | `\SetTheme`, `\SetDefineTheme`, `\SetThemeStyle` | *(Đã loại bỏ `\SetTikzThemeUse`, `\SetTikzThemeDefine`)* |
| **Vẽ & Xuất tọa độ** | `\SetDrawNumberLine`, `\SetDrawCompareLines`, `\SetDrawNumberHierarchy`, `\SetDrawVenn`, `\SetDrawHasse`, `\SetDrawCartesian`, `\LogicDrawKarnaugh`, `\SetExportCoords` | `\SetDrawNumberLine`, `\SetDrawCompareLines`, `\SetDrawNumberHierarchy`, `\SetDrawVenn`, `\SetDrawHasse`, `\SetDrawCartesian`, `\LogicDrawKarnaugh`, `\SetExportCoords` |

---

### Chuẩn Theme & Cầu nối `.cls` (`design-015`)
- **Bộ 4+1 Theme chuẩn (`kebab-case`, tự nhận `_` → `-`):** `sgk-vietnam` (mặc định), `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, và `class-sync`.
- **API thống nhất:** `\SetTheme{<tên>}` (đổi cục bộ trong nhóm TeX), `\SetTheme*{<tên>}` (đổi toàn cục), và `\SetDefineTheme{<tên>}[<base>]{<keys>}` (kế thừa từ `<base>`, mặc định `sgk-vietnam`).
- **Cầu nối `.cls` (`class-sync`):** Khi bộ thiết kế sách `.cls` định nghĩa Layer 1 Semantic Tokens (`tcCanvas`, `tcInk`, `tcPrimary`, `tcSecondary`, `tcAccent`, `tcHighlight`, `tcMuted`, `tcAxis`, `tcGrid`, `\tcClassBWMode`, `\tcClassLineWidth`, `\tcClassLabelFont`) và đặt `\tcClassThemeActive`, gói tự động đồng bộ theo `.cls` tại `begindocument`.

<a id="sec-7-diagnostics"></a>
## 7. Thông báo Chẩn đoán & Xử lý Lỗi (`l3msg` Diagnostics)

Tất cả 20 thông báo lỗi được định nghĩa tập trung trong `fastset` ([src/fastset-kernel.sty](../src/fastset-kernel.sty)) ở mức độ `Error` (`\msg_error:*`) và kích hoạt cơ chế **Fail-Before-Commit**:

| Message ID | Mức độ | Điều kiện kích hoạt | Cách khắc phục |
| :--- | :---: | :--- | :--- |
| `conflicting-id` | Error | Truyền đồng thời `{id}` và `id=...` khác nhau | Chỉ dùng một nguồn `id` hoặc giữ hai giá trị giống nhau. |
| `missing-id` | Error | Lệnh yêu cầu ID nhưng không cung cấp | Truyền `{id}` hoặc khóa `id=...`. |
| `invalid-id` | Error | ID không khớp `[A-Za-z][A-Za-z0-9_-]*` hoặc trùng từ khóa dự trữ (`R`, `Z`, `N`, `Q`, `empty`) | Đổi tên ID bắt đầu bằng chữ cái và tránh từ khóa tập số. |
| `duplicate-id` | Error | Khai báo lại một `id` đã tồn tại trong Store | Dùng `id` mới (đối tượng trong `fastset` là bất biến). |
| `unknown-id` | Error | Truy xuất hoặc tham chiếu `id` chưa được tạo | Kiểm tra chính tả hoặc thứ tự khai báo trước khi sử dụng. |
| `wrong-object-kind` | Error | Truyền đối tượng sai loại `kind` cho lệnh | Kiểm tra lại loại đối tượng (`real-set`, `finite-set`, `venn`, ...). |
| `unknown-key` | Error | Truyền khóa không tồn tại trong module `l3keys` | Kiểm tra tên khóa trong Bảng mục 3. |
| `missing-required-key` | Error | Thiếu khóa bắt buộc (`expr`, `p/q`, `pred`, `val`, `vars`, ...) | Bổ sung khóa còn thiếu. |
| `incompatible-option` | Error | Tùy chọn xung đột (VD: `op=converse` trên biểu thức không phải `=>`) | Đổi `op` hoặc cấu trúc biểu thức đầu vào. |
| `invalid-interval-syntax` | Error | Cú pháp khoảng không hợp lệ | Dùng đúng định dạng `[a; b]`, `(a; b)`, `-\infty`, `+\infty`, `sqrt(...)`. |
| `invalid-ineq-syntax` | Error | BPT không hợp lệ hoặc bậc $> 2$ | Kiểm tra toán tử (`<=`, `>=`, `<`, `>`, `=`, `!=`) và biến `var`. |
| `division-by-zero` | Error | Mẫu số bằng `0` khi tính toán `Rat`/`QuadRad` | Kiểm tra hằng số chia hoặc biểu thức đầu vào. |
| `mixed-set-types` | Error | Trộn lẫn `real-set` với `finite-set` không hợp lệ | Tách phép toán hoặc dùng đúng tập vũ trụ. |
| `unbounded-finite-operation` | Error | Giao tập thực không bị chặn với `Z`/`N` hoặc `int-count` với `domain-m` vô hạn | Chặn hai đầu khoảng hoặc đặt `domain-m = [a; b]`. |
| `inconsistent-venn-counts` | Error | Dữ kiện `\SetVennCount` (`mode=exact`) sinh ra miền nguyên tử âm | Kiểm tra lại số liệu đề bài Ven (tổng vượt $|U|$ hoặc giao lớn hơn tập con). |
| `invalid-logic-syntax` | Error | Biểu thức logic thiếu toán hạng, sai ngoặc hoặc ký tự lạ | Kiểm tra cặp ngoặc và toán tử `\neg`, `\land`, `\lor`, `=>`, `<=>`. |
| `too-many-logic-vars` | Error | Số biến logic vượt quá 4 (hoặc $< 2$ với Karnaugh, $< 1$ với `\LogicExpr`) | Giảm số biến xuống tối đa 4 biến. |
| `insufficient-tf-candidates` | Error | Kho câu hỏi Đúng/Sai không đủ ứng viên ở mức yêu cầu | Kiểm tra khóa `topic` hợp lệ (`real`, `finite`, `logic`, `mixed`). |
| `short-answer-overflow` | Error | Kết quả `\SetFormatShortAnswer` dài hơn 4 ký tự | Giảm `decimals` hoặc kiểm tra giá trị đầu vào; macro đích vẫn giữ nguyên. |
| `protected-macro-target` | Error | `\SetGet` nhắm tới macro hệ thống được bảo vệ | Đặt tên macro đích mới (VD: `\l_my_res_tl` hoặc `\myVal`). |

---

<a id="sec-8-pitfalls"></a>
## 8. Bẫy Thường gặp & Thực hành Chuẩn (Common Pitfalls & Best Practices)

1. **Chế độ Math Mode cho `\SetPrint`:** Các giá trị `tex` của tập hợp thường chứa `\infty`, `\cup`, `\cap`, `\varnothing`, `\overline{...}`, `\Rightarrow`. Luôn bọc `$\SetPrint{A}$` trong môi trường toán học khi in giữa đoạn văn bản.
2. **Khoảng trắng trong `\ExplSyntaxOn`:** Khi gọi `\SetFromIneq` hay `\LogicExpr` bên trong `\ExplSyntaxOn`, khoảng trắng bị TeX bỏ qua nên `x >= 0 and x < 4` sẽ dính thành `0andx<4`. Trong môi trường document bình thường (`\ExplSyntaxOff`) không gặp vấn đề này; nếu viết test trong `\ExplSyntaxOn`, dùng `~` quanh từ khóa (`0~and~x < 4`).
3. **Dấu phân cách chuẩn Việt Nam vs `l3keys`:** Trong `expr = { [1/2; 3/2) }`, dùng dấu `;` để phân cách hai đầu mút khoảng (tránh nhầm dấu `,` với phân cách biểu thức trong danh sách). Trong `counts` của Ven và `elements`, dấu `,` dùng tách các cặp/phần tử.
4. **Tính bất biến (Immutability) của Store:** Không thể khai báo lại cùng một `id` hai lần; mỗi phép biến đổi hoặc đánh giá phải đặt `id` mới.
5. **Miền bị chặn cho phép đếm số nguyên:** Luôn cung cấp `domain-m = { [a; b] }` bị chặn khi giải `int-count(A \cap B) = k` trong `\SetParamCondition`, và chỉ giao `Z`/`N` với tập thực bị chặn trong `\SetEval`.
6. **Smart Context TikZ (`\ifpgfpicture`):** Có thể gọi trực tiếp `\SetDrawNumberLine{A}` độc lập hoặc lồng vào trong `\begin{tikzpicture} ... \end{tikzpicture}` cùng `\SetExportCoords{A}[ prefix = a_ ]` (kèm `bg = none`) để chú thích tùy biến mà không tạo `tikzpicture` lồng nhau.
7. **Tương thích `beamer` vs `article`:** `\SetDrawCompareLines[ step = beamer ]` an toàn tuyệt đối khi biên dịch thử trên `article` vì driver tự kiểm tra sự tồn tại của `\only` và hạ cấp mượt về khung đầy đủ.
