# `fastseq` (`SeqCompute`) — Tài liệu API Người dùng (`User API`)

> **Gói:** `fastseq` (`SeqCompute`) · **Phiên bản:** `v3.0.0` · **Cập nhật:** `2026-12-02`  
> **Phạm vi:** `61` lệnh công khai (`src/` + `drivers/`) · Thuần `expl3` (L0–L6) · **Tài liệu phát triển:** [fastseq-developer-api.md](./fastseq-developer-api.md)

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

### 1.1. Thông tin định danh & Môi trường thực thi

| Thuộc tính | Giá trị xác minh từ mã nguồn |
|---|---|
| **Tên gói chính** | `fastseq` (`src/fastseq.sty`) |
| **Phiên bản / Ngày** | `3.0.0` (`2026-11-22`) |
| **Định dạng LaTeX2e** | LaTeX2e hiện đại kèm `expl3` (`\RequirePackage{expl3}`, `ltcmd` tích hợp) |
| **Engine hỗ trợ** | `pdflatex`, `xelatex`, `lualatex` (thuần `expl3`, không phụ thuộc Lua backend hay `--shell-escape`) |
| **Lưu ý tiếng Việt** | Lõi `src/` (`L0`–`L5`) hoàn toàn thuần ASCII; các driver văn bản/khảo thí (`drivers/`) xuất chuỗi UTF-8 tiếng Việt — trên `pdflatex` cần nạp `\usepackage[T5]{fontenc}`, trên `xelatex`/`lualatex` dùng `\usepackage{fontspec}`. |

### 1.2. Phân tầng phụ thuộc & Thứ tự nạp

`fastseq.sty` đóng vai trò **wrapper hợp nhất (L6)**:

1. **Phụ thuộc cứng (Hard Dependencies — bắt buộc nạp theo thứ tự):**
   - `expl3`
   - `fastseq-kernel` (`L0` — số học `BigInt`, `BigRat`, `Surd`, `QuadRad`, MINSTD PRNG, `l3msg`)
   - `fastseq-parser` (`L1` — bộ điều phối Dual-Entry `l3keys`, parser biểu thức AST, `given`, số tuần hoàn, `cond`, số/lãi suất tài chính)
   - `fastseq-store` (`L2` — registry toàn cục `l3prop`, giao dịch nguyên tử *Fail-Before-Commit*, Lazy Cache)
   - `fastseq-access` (`L5` — bộ 3 truy xuất `\SeqVal`, `\SeqPrint`, `\SeqGet`)
2. **Mô-đun mở rộng tự động (Soft / Conditional Load qua `\IfFileExists`):**
   - Tầng tính toán `L3`–`L4`: `fastseq-sum` (`L3`), `fastseq-prog`, `fastseq-general`, `fastseq-recurrence`, `fastseq-diff`, `fastseq-limit`, `fastseq-induction`, `fastseq-finance` (`L4`).
   - Tầng trình bày & đồ họa `L6` (`drivers/`): `fastseq-table-driver` (yêu cầu `amsmath`, `array`, `longtable`), `fastseq-exam` (yêu cầu `amsmath`), `fastseq-tikz-driver` (yêu cầu `xcolor`, `tikz` + thư viện `arrows.meta`, `patterns`, `decorations.pathmorphing`, nạp `fastseq-tikz-themes.code.tex`).

**Thiết lập Preamble chuẩn:**

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{fastseq}
% Tùy chọn: định nghĩa theme TikZ dùng chung cho toàn tài liệu
\SeqDefineTheme{mytheme}[modern-color]{bg=fgBgLight}
```

*(Lưu ý: Hiện tại `fastseq.sty` không nhận package options trong `\usepackage[...]{fastseq}`; mọi cấu hình thực hiện qua các lệnh thiết lập toàn cục/cục bộ và khóa `l3keys` trên từng lệnh.)*

### 1.3. Kiến trúc API Hai Lớp & Mô hình Dữ liệu Payload

1. **Lớp Người dùng LaTeX2e (CamelCase):**
   - Nhóm tạo đối tượng hỗ trợ **Dual-Entry** (cả `\Cmd{<id>}[...]` lẫn `\Cmd{<id>}[...]`).
   - Dữ liệu được kiểm tra hợp lệ trước khi ghi vào registry toàn cục (*Fail-Before-Commit*): nếu có lỗi, đối tượng không bị ghi dở dang.
2. **Lớp Lập trình `expl3` (`\fastseq_*`):**
   - Toàn bộ hàm tính toán lõi, số học chính xác tùy ý (`BigInt` cơ số $10^4$, `BigRat`, `Surd`, `QuadRad`), parser AST và giao thức store đều được phơi bày công khai cho nhà phát triển mở rộng.
3. **Mô hình Payload & Lazy Cache:**
   - Mỗi đối tượng định danh `<id>` là một vùng thuộc tính (`kind`, `schema_version = 3`, cùng các trường khóa/giá trị phẳng dạng `<prop>` hoặc phân cấp `row.<k>.<col>`, `delta.<k>.<i>`, `item.<i>.<field>`).
   - Các thuộc tính tốn chi phí (`term.<n>`, `sum.<n>`, `formula`, `monotonicity`, `limit`, `closed_form`...) được tính lười (*Lazy Cache*) khi `\SeqPrint`, `\SeqGet` hoặc driver truy vấn lần đầu.

---

> **Cơ chế nạp L1 (`design-015`):** Mặc định `\usepackage{fastseq}` chỉ nạp lõi tính toán (`nodraw`, không nạp TikZ). Bật driver vẽ nhanh qua `\usepackage[draw]{fastseq}` hoặc `\usepackage[all]{fastseq}` (hỗ trợ `[table]`, `[nodraw]`).

<a id="sec-2-index"></a>

### Quy chuẩn Cú pháp Lệnh (`design-016`)

- **Cú pháp đơn thức chuẩn (`{id}[keys]`):** `\Seq<Cmd>{<id>}[<key>=<val>, ...]` (chữ ký `{ m O{} }`; không lặp `id=` trong `[...]`).
- **Truy xuất giá trị & biến:** `\SeqVal{<id>.<prop>}` (expandable), `\SeqGet{<id>.<prop>}[into=\macro]`, `\SeqPrint{<id>.<prop>}[<opts>]`.
- **Quy ước khóa:** Toàn bộ khóa công khai dùng `kebab-case` (chữ thường, nối bằng dấu `-`).

## 2. Bảng Tra cứu Nhanh Toàn bộ API (Master Quick-Reference Index)

### Bảng 2.1 — Lệnh LaTeX2e Hướng Người dùng (User-Facing Commands)

| Command | Category | Signature (`ltcmd` / `expl3`) | One-Line Purpose |
|---|---|---|---|
| `\SeqVersion` | Cấu hình (`L0`) | `\SeqVersion` *(expandable)* | Trả về chuỗi phiên bản gói hiện tại (`3.0.0`). |
| `\SeqVersionDate` | Cấu hình (`L0`) | `\SeqVersionDate` *(expandable)* | Trả về ngày phát hành phiên bản gói (`2026-11-22`). |
| `\SeqRequireVersion` | Cấu hình (`L0`) | `\SeqRequireVersion{<ver>}` | Kiểm tra phiên bản tối thiểu, phát lỗi `version-too-old` nếu cũ hơn. |
| `\SeqSetup` | Cấu hình (`L0`) | `\SeqSetup{<keys>}` | Thiết lập cấu hình toàn cục (`on-error`, `locale`, `backend`). |
| `\SeqSetupPush` | Cấu hình (`L0`) | `\SeqSetupPush` | Lưu trạng thái cấu hình `\SeqSetup` hiện tại lên ngăn xếp. |
| `\SeqSetupPop` | Cấu hình (`L0`) | `\SeqSetupPop` | Khôi phục trạng thái cấu hình `\SeqSetup` từ đỉnh ngăn xếp. |
| `\SeqClearWorkspace` | Phạm vi (`L2`) | `\SeqClearWorkspace` | Xóa toàn bộ đối tượng đã đăng ký trong phiên làm việc hiện tại. |
| `\SeqScopeBegin` | Phạm vi (`L2`) | `\SeqScopeBegin` | Mở phạm vi đối tượng cục bộ (đánh dấu số lượng đối tượng hiện có). |
| `\SeqScopeEnd` | Phạm vi (`L2`) | `\SeqScopeEnd` | Đóng phạm vi và dọn các đối tượng được tạo kể từ `\SeqScopeBegin`. |
| `\SeqAP` | Cấp số (`L4`) | `\SeqAP{<id>}[<keys>]` | Khởi tạo cấp số cộng từ `(u1,d)`, `given` hoặc `insert`/`between`. |
| `\SeqGP` | Cấp số (`L4`) | `\SeqGP{<id>}[<keys>]` | Khởi tạo cấp số nhân, xử lý `sign`, `infinite_sum`, `bouncing_distance`. |
| `\SeqCheck` | Cấp số (`L4`) | `\SeqCheck{<id>}[<keys>]` | Kiểm tra dãy là CSC/CSN hoặc giải phương trình tìm tham số `m`. |
| `\SeqRepeatDecimal` | Cấp số (`L4`) | `\SeqRepeatDecimal{<id>}[<keys>]` | Đổi số thập phân vô hạn tuần hoàn sang phân số tối giản `BigRat`. |
| `\SeqFindIndex` | Tổng & Chỉ số (`L3`) | `\SeqFindIndex{<seq>}[<keys>]` | Giải ngược tìm chỉ số `n` nhỏ nhất thỏa điều kiện `u_n` hoặc `S_n`. |
| `\SeqSum` | Tổng & Chỉ số (`L3`) | `\SeqSum{<id>}[<keys>]` | Tính tổng hữu hạn chính xác `BigRat` (Faulhaber, telescoping, CSC$\times$CSN). |
| `\SeqFormula` | Dãy số (`L4`) | `\SeqFormula{<id>}[<keys>]` | Khởi tạo dãy số từ công thức tổng quát $u_n = f(n)$ và phân tích đơn điệu/bị chặn. |
| `\SeqRecurrence` | Dãy số (`L4`) | `\SeqRecurrence{<id>}[<keys>]` | Khởi tạo dãy truy hồi tuyến tính/phi tuyến, tìm nghiệm đặc trưng & công thức kín. |
| `\SeqDiff` | Sai phân (`L4`) | `\SeqDiff{<id>}[<keys>]` | Lập bảng sai phân hữu hạn $\Delta^k u_i$ và nội suy đa thức Newton. |
| `\SeqTransform` | Biến đổi (`L4`) | `\SeqTransform{<seq>}[<keys>]` | Tạo dãy mới bằng phép biến đổi (`even`, `odd`, `shift`, `add`, `mul`, `map`). |
| `\SeqLimit` | Giới hạn (`L4`) | `\SeqLimit{<seq>}[<keys>]` | Tính giới hạn 6 dạng THPT và tìm mốc hội tụ $N_0(\varepsilon)$. |
| `\SeqInduction` | Quy nạp (`L4`) | `\SeqInduction{<id>}[<keys>]` | Kiểm chứng chứng minh quy nạp (`sum`, `div`, `ineq`, `strong`). |
| `\FinSimple` | Tài chính (`L4`) | `\FinSimple{<id>}[<keys>]` | Tính lãi đơn $A = P(1+rt)$ và giải ngược $P, r, t$. |
| `\FinCompound` | Tài chính (`L4`) | `\FinCompound{<id>}[<keys>]` | Tính lãi kép rời rạc/liên tục ($Pe^{rt}$), EAR, sức mua lạm phát & giải ngược. |
| `\FinSavings` | Tài chính (`L4`) | `\FinSavings{<id>}[<keys>]` | Giải gửi tiết kiệm định kỳ đầu/cuối kỳ và giải ngược mức gửi/số tháng. |
| `\FinLoan` | Tài chính (`L4`) | `\FinLoan{<id>}[<keys>]` | Lập lịch trả nợ vay (`equal-payment` / `equal-principal`), kỳ cuối $B_N=0$. |
| `\FinAnnuity` | Tài chính (`L4`) | `\FinAnnuity{<id>}[<keys>]` | Tính quỹ rút tiền định kỳ, số kỳ tối đa cạn quỹ & hiện giá NPV. |
| `\FinCompare` | Tài chính (`L4`) | `\FinCompare{<id>}[<keys>]` | Đối chiếu chênh lệch tổng lãi, số dư cuối kỳ & phương án tối ưu giữa 2 gói. |
| `\SeqVal` | Truy xuất (`L5`) | `\SeqVal{<id>.<prop>}` *(expandable `#1`)* | Trả thô giá trị thuộc tính $O(1)$ mở rộng hoàn toàn (không kích hoạt Lazy Cache). |
| `\SeqValStrict` | Truy xuất (`L5`) | `\SeqValStrict{<id>.<prop>}` | Truy xuất thuộc tính (kích hoạt Lazy Cache) và phát lỗi `l3msg` nếu thiếu `id` hoặc trường. |
| `\SeqPrint` | Truy xuất (`L5`) | `\SeqPrint{<id>.<prop>}[<keys>]` | Kích hoạt Lazy Cache và in giá trị theo định dạng `frac`/`dec`/`surd`/`money`/`percent`. |
| `\SeqGet` | Truy xuất (`L5`) | `\SeqGet{<id>.<prop>}[into=\macro]` | Kích hoạt Lazy Cache và gán giá trị thô cục bộ vào `\macro` (chặn 15 macro bảo vệ). |

*(Môi trường công khai: `\begin{SeqScope} ... \end{SeqScope}` bọc `\SeqScopeBegin` và `\SeqScopeEnd`.)*

### Bảng 2.2 — Lệnh Lõi `expl3` Công khai (Core `expl3` APIs)

#### Tầng `L0`: `fastseq-kernel.sty`
| Command | Category | Signature | One-Line Purpose |
|---|---|---|---|
| `\fastseq_error_clear:` | Chẩn đoán | `:` | Xóa cờ lỗi toàn cục `\g_fastseq_error_bool` về `false`. |
| `\fastseq_raise_error:nn` | Chẩn đoán | `:nn` | Đặt `\g_fastseq_error_bool` thành `true` và phát thông báo `l3msg` 1 tham số. |
| `\fastseq_raise_error:nnn` | Chẩn đoán | `:nnn` | Đặt `\g_fastseq_error_bool` thành `true` và phát thông báo `l3msg` 2 tham số. |
| `\fastseq_prng_seed:n` | PRNG | `:n` | Khởi tạo hạt giống MINSTD LCG ($X_{k+1} = 48271 X_k \bmod 2147483647$). |
| `\fastseq_prng_next:N` | PRNG | `:N` | Sinh số nguyên ngẫu nhiên tiếp theo gán vào biến `int`. |
| `\fastseq_prng_range:nnN` | PRNG | `:nnN` | Sinh số nguyên ngẫu nhiên trong đoạn `[#1, #2]` gán vào biến `int`. |
| `\fastseq_bigint_from_str:nN` | BigInt | `:nN` | Phân tích chuỗi số nguyên tùy ý (cơ số $10^4$) vào `tl` (biến thể `VN`, `xN`). |
| `\fastseq_bigint_to_str:nN` | BigInt | `:nN` | Chuyển `BigInt` sang chuỗi thập phân chuẩn hóa (biến thể `VN`). |
| `\fastseq_bigint_neg:nN` | BigInt | `:nN` | Đổi dấu `BigInt` (biến thể `VN`). |
| `\fastseq_bigint_abs:nN` | BigInt | `:nN` | Lấy trị tuyệt đối `BigInt` (biến thể `VN`). |
| `\fastseq_bigint_cmp:nnN` | BigInt | `:nnN` | So sánh 2 `BigInt`, trả `-1`/`0`/`1` vào `int` (biến thể `VVN`, `VnN`, `nVN`). |
| `\fastseq_bigint_add:nnN` | BigInt | `:nnN` | Cộng 2 `BigInt` (biến thể `VVN`, `VnN`, `nVN`). |
| `\fastseq_bigint_sub:nnN` | BigInt | `:nnN` | Trừ 2 `BigInt` (biến thể `VVN`, `VnN`, `nVN`). |
| `\fastseq_bigint_mul:nnN` | BigInt | `:nnN` | Nhân 2 `BigInt` (biến thể `VVN`, `VnN`, `nVN`). |
| `\fastseq_bigint_divmod:nnNN` | BigInt | `:nnNN` | Chia lấy thương và dư `BigInt` (biến thể `VVNN`, `VnNN`). |
| `\fastseq_bigint_gcd:nnN` | BigInt | `:nnN` | Tính $\gcd$ bằng thuật toán Euclid (biến thể `VVN`). |
| `\fastseq_bigint_pow:nnN` | BigInt | `:nnN` | Lũy thừa nhanh $a^k$ với số mũ `int` (biến thể `VnN`). |
| `\fastseq_bigint_factorial:nN` | BigInt | `:nN` | Tính giai thừa chính xác $n!$ (biến thể `VN`). |
| `\fastseq_bigint_isqrt:nNN` | BigInt | `:nNN` | Tính $\lfloor \sqrt{n} \rfloor$ và phần dư $n - s^2$ (biến thể `VNN`). |
| `\fastseq_bigint_to_fp:nN` | BigInt | `:nN` | Chuyển `BigInt` sang `l3fp` (biến thể `VN`). |
| `\fastseq_rat_from_bigint:nnN` | BigRat | `:nnN` | Tạo `BigRat` tối giản $p/q$ từ 2 `BigInt` (biến thể `VVN`, `VnN`). |
| `\fastseq_rat_from_str:nN` | BigRat | `:nN` | Phân tích số thập phân, `p/q`, `%`, `\%`, khoa học `1.2e8` sang `BigRat` (`VN`, `xN`). |
| `\fastseq_rat_to_str:nN` | BigRat | `:nN` | Xuất `BigRat` dạng chuỗi `p/q` hoặc `p` (biến thể `VN`). |
| `\fastseq_rat_to_tex:nN` | BigRat | `:nN` | Xuất `BigRat` dạng LaTeX `\frac{p}{q}` hoặc `-\frac{|p|}{q}` (biến thể `VN`). |
| `\fastseq_rat_to_fp:nN` | BigRat | `:nN` | Chuyển `BigRat` sang `l3fp` (biến thể `VN`). |
| `\fastseq_rat_neg:nN` | BigRat | `:nN` | Đổi dấu `BigRat` (biến thể `VN`). |
| `\fastseq_rat_abs:nN` | BigRat | `:nN` | Trị tuyệt đối `BigRat` (biến thể `VN`). |
| `\fastseq_rat_add:nnN` | BigRat | `:nnN` | Cộng 2 `BigRat` (biến thể `VVN`, `VnN`, `nVN`). |
| `\fastseq_rat_sub:nnN` | BigRat | `:nnN` | Trừ 2 `BigRat` (biến thể `VVN`, `VnN`, `nVN`). |
| `\fastseq_rat_mul:nnN` | BigRat | `:nnN` | Nhân 2 `BigRat` (biến thể `VVN`, `VnN`, `nVN`). |
| `\fastseq_rat_div:nnN` | BigRat | `:nnN` | Chia 2 `BigRat`, kiểm tra chia cho `0` (biến thể `VVN`, `VnN`, `nVN`). |
| `\fastseq_rat_cmp:nnN` | BigRat | `:nnN` | So sánh 2 `BigRat`, trả `-1`/`0`/`1` vào `int` (biến thể `VVN`, `VnN`). |
| `\fastseq_rat_pow:nnN` | BigRat | `:nnN` | Lũy thừa $r^k$ với $k \in \mathbb{Z}$ (biến thể `VnN`). |
| `\fastseq_rat_round:nnN` | BigRat | `:nnN` | Làm tròn Half-Away-From-Zero tới `#2` chữ số thập phân (biến thể `VnN`). |
| `\fastseq_int_squarefree:nNN` | Surd | `:nNN` | Phân tích $n = s^2 \cdot d$ với $d$ không chứa chính phương (biến thể `VNN`). |
| `\fastseq_surd_simplify:nnN` | Surd | `:nnN` | Rút gọn $c\sqrt{n}$ thành dạng chuẩn `Surd` (biến thể `VVN`). |
| `\fastseq_surd_to_tex:nN` | Surd | `:nN` | Xuất `Surd` sang LaTeX (biến thể `VN`). |
| `\fastseq_quadrad_new:nnnN` | QuadRad | `:nnnN` | Tạo phần tử $\mathbb{Q}(\sqrt{d})$ dạng `a + b\sqrt{d}` (biến thể `VVVN`, `VVnN`). |
| `\fastseq_quadrad_add:nnN` | QuadRad | `:nnN` | Cộng 2 `QuadRad` cùng $d$ (biến thể `VVN`). |
| `\fastseq_quadrad_sub:nnN` | QuadRad | `:nnN` | Trừ 2 `QuadRad` (biến thể `VVN`). |
| `\fastseq_quadrad_mul:nnN` | QuadRad | `:nnN` | Nhân 2 `QuadRad` (biến thể `VVN`). |
| `\fastseq_quadrad_div:nnN` | QuadRad | `:nnN` | Chia 2 `QuadRad` bằng liên hợp (biến thể `VVN`). |
| `\fastseq_quadrad_solve_quadratic:nnnNN` | QuadRad | `:nnnNN` | Giải $ax^2+bx+c=0$ trên `BigRat`, trả nghiệm chính xác `QuadRad` (`VVVNN`). |
| `\fastseq_quadrad_to_tex:nN` | QuadRad | `:nN` | Xuất `QuadRad` sang LaTeX (biến thể `VN`). |
| `\fastseq_quadrad_to_fp:nN` | QuadRad | `:nN` | Chuyển `QuadRad` sang `l3fp` (biến thể `VN`). |

#### Tầng `L1`–`L5`: `fastseq-parser`, `fastseq-store`, `fastseq-access`, và các mô-đun nghiệp vụ
| Command | Category | Signature | One-Line Purpose |
|---|---|---|---|
| `\fastseq_validate_id:n(TF)` | Parser (`L1`) | `:n(TF)` / `:V(TF)` | Kiểm tra định danh hợp lệ (`[a-zA-Z0-9_-]+`, không rỗng, khác `na`/`all`). |
| `\fastseq_register_id_key:n` | Parser (`L1`) | `:n` | Đăng ký khóa `id` vào module `l3keys` `fastseq/<module>`. |
| `\fastseq_dispatch_target_keys:nnnN` | Parser (`L1`) | `:nnnN` | Phân giải Dual-Entry `{id}[keys]` vs `[id=...,keys]` (biến thể `nVnN`). |
| `\fastseq_parse_expr:nN` | Parser (`L1`) | `:nN` | Phân tích biểu thức toán học thành cây AST `expl3` (biến thể `VN`, `xN`). |
| `\fastseq_ast_eval_rat:nnN` | Parser (`L1`) | `:nnN` | Định giá AST theo biến gán trên số học chính xác `BigRat` (`VVN`, `VnN`). |
| `\fastseq_ast_eval_fp:nnN` | Parser (`L1`) | `:nnN` | Định giá AST trên `l3fp` hỗ trợ `sqrt`, `sin`, `cos`, `ln`, `exp`, `pi`, `e` (`VnN`). |
| `\fastseq_parse_given:nN` | Parser (`L1`) | `:nN` | Phân tích danh sách phương trình `given={...}` thành `seq` cặp `{lhs}{rhs}` (`VN`). |
| `\fastseq_parse_repeat_decimal:nNNNNN` | Parser (`L1`) | `:nNNNNN` | Tách số thập phân tuần hoàn thành dấu, phần nguyên, không tuần hoàn, chu kỳ (`VNNNNN`). |
| `\fastseq_parse_cond:nNNNN` | Parser (`L1`) | `:nNNNN` | Phân tích điều kiện bất đẳng thức/phương trình `u_n`/`S_n` (`VNNNN`). |
| `\fastseq_parse_finance_num:nN` | Parser (`L1`) | `:nN` | Phân tích số tài chính & phần trăm sang `BigRat` (`VN`, `xN`). |
| `\fastseq_store_begin:nn` | Store (`L2`) | `:nn` | Bắt đầu giao dịch tạm cho đối tượng `#1` loại `#2` (Fail-Before-Commit). |
| `\fastseq_store_put:nn` | Store (`L2`) | `:nn` | Ghi cặp `{prop}{val}` vào bộ đệm giao dịch tạm (`nV`, `nx`, `VV`). |
| `\fastseq_store_commit:n` | Store (`L2`) | `:n` | Cam kết giao dịch vào `prop` toàn cục nếu không có lỗi (`V`). |
| `\fastseq_store_get_raw:nn` | Store (`L2`) | `:nn` | Đọc thô mở rộng hoàn toàn giá trị `<id>.<prop>` hoặc trả `na`. |
| `\fastseq_store_cache_put:nnn` | Store (`L2`) | `:nnn` | Ghi thuộc tính Lazy Cache vào đối tượng đã commit (`nnV`, `nnx`). |
| `\fastseq_store_register_lazy:nn` | Store (`L2`) | `:nn` | Đăng ký handler Lazy Cache cho một `kind`. |
| `\fastseq_store_ensure_prop:nn` | Store (`L2`) | `:nn` | Kích hoạt Lazy Cache nếu `<prop>` chưa có trong đối tượng. |
| `\fastseq_split_dot_notation:nNN` | Access (`L5`) | `:nNN` | Tách chuỗi `id.prop` thành `id` và `prop` (`VNN`). |
| `\fastseq_print_value:n` | Access (`L5`) | `:n` | Backend của `\SeqPrint` với chuỗi khóa đầu vào. |
| `\fastseq_ap_new:nn`, `\fastseq_ap_lazy:nn` | `L4` (`prog`) | `:nn` | Khởi tạo và Lazy Cache cho cấp số cộng. |
| `\fastseq_gp_new:nn`, `\fastseq_gp_lazy:nn` | `L4` (`prog`) | `:nn` | Khởi tạo và Lazy Cache cho cấp số nhân. |
| `\fastseq_check_run:nn`, `\fastseq_repeat_decimal:nn` | `L4` (`prog`) | `:nn` | Backend cho `\SeqCheck` và `\SeqRepeatDecimal`. |
| `\fastseq_find_index:nn`, `\fastseq_sum_run:nn` | `L3` (`sum`) | `:nn` | Backend cho `\SeqFindIndex` và `\SeqSum`. |
| `\fastseq_formula_new:nn`, `\fastseq_formula_lazy:nn` | `L4` (`general`) | `:nn` | Backend và Lazy Cache cho `\SeqFormula`. |
| `\fastseq_recurrence_new:nn`, `\fastseq_recurrence_lazy:nn` | `L4` (`recurrence`) | `:nn` | Backend và Lazy Cache cho `\SeqRecurrence`. |
| `\fastseq_diff_run:nn`, `\fastseq_transform_run:nn`, `\fastseq_transform_lazy:nn` | `L4` (`diff`) | `:nn` | Backend cho `\SeqDiff` và `\SeqTransform`. |
| `\fastseq_limit_analyze:nn` | `L4` (`limit`) | `:nn` | Backend cho `\SeqLimit`. |
| `\fastseq_induction_new:nn` | `L4` (`induction`) | `:nn` | Backend cho `\SeqInduction`. |
| `\fastseq_fin_simple:nn`, `\fastseq_fin_compound:nn`, `\fastseq_fin_savings:nn`, `\fastseq_fin_loan:nn`, `\fastseq_fin_annuity:nn`, `\fastseq_fin_compare:nn` | `L4` (`finance`) | `:nn` | Backend cho 6 lệnh `\Fin*`. |

### Bảng 2.3 — Lệnh Driver Văn bản, Khảo thí & Đồ họa TikZ (`drivers/`)

| Driver Package | Command (`ltcmd`) | Input Payload | One-Line Purpose |
|---|---|---|---|
| `fastseq-table-driver` | `\SeqPrintTermsTable{<id>}[<keys>]` | Dãy số / `diff` | In bảng số hạng ngang/dọc (tự tách $>10$ cột) hoặc tam giác sai phân. |
| `fastseq-table-driver` | `\SeqExplainProgression{<id>}[<keys>]` | `ap`/`gp`/`seq-check`/`repeat-decimal`/`find-index` | Sinh lời giải tự luận tiếng Việt chuẩn SGK cho cấp số & chỉ số. |
| `fastseq-table-driver` | `\SeqExplainLimit{<id>}[<keys>]` | `limit` / dãy có `limit` | Sinh lời giải giới hạn theo 6 dạng THPT kèm đơn điệu & mốc $N_0(\varepsilon)$. |
| `fastseq-table-driver` | `\SeqPrintInduction{<id>}[<keys>]` | `induction` | Xuất khung chứng minh quy nạp 3 bước Chuyên đề 10.1. |
| `fastseq-table-driver` | `\FinPrintSchedule{<id>}[<keys>]` | `fin-loan` (`row.<k>.*`) | In bảng lịch trả nợ 6 cột, hỗ trợ `head-tail:h,t` và `longtable`. |
| `fastseq-table-driver` | `\FinExplainPlan{<id>}[<keys>]` | `fin-*` / `fin-compare` | Sinh đoạn phân tích tài chính & so sánh phương án tiếng Việt. |
| `fastseq-exam` | `\SeqBuildTrueFalse{<src>}[<keys>]` | Dãy số / Tài chính | Sinh bộ 4 mệnh đề Đúng/Sai THPT 2025+ (`NB`/`TH`/`VD`/`VDC`) theo `seed`. |
| `fastseq-exam` | `\SeqPrintTrueFalseItems{<tf>}[<keys>]` | `true-false` | In 4 mệnh đề theo chế độ `student` / `key` / `solution`, `1col` / `2col`. |
| `fastseq-exam` | `\SeqFormatShortAnswer{<id>.<prop>}[<keys>]` | Thuộc tính số | Làm tròn Half-Away-From-Zero, kiểm tra $\le 4$ ký tự cho phần III THPT. |
| `fastseq-tikz-themes.code.tex` | `\SeqTheme[*]{<name>}` | *(Cấu hình theme)* | Áp dụng theme cục bộ (`\SeqTheme`) hoặc toàn cục (`\SeqTheme*`). |
| `fastseq-tikz-themes.code.tex` | `\SeqDefineTheme{<name>}[<base>]{<keys>}` | *(Cấu hình theme)* | Định nghĩa theme mới kế thừa `<base>` (mặc định `sgk-vietnam`) và ghi đè `<keys>`. |
| `fastseq-tikz-themes.code.tex` | `\SeqThemeStyle{<key>}` | *(Expandable)* | Truy xuất giá trị tham số style hiện hành (`bg`, `fg`, `primary`, `line-width`...). |
| `fastseq-tikz-driver` | `\SeqDrawPlot{<id>}[<keys>]` | Dãy số (+ `limit`) | Vẽ đồ thị rời rạc $(n, u_n)$, đường $y=L$, băng $\varepsilon$, hỗ trợ `step=beamer`. |
| `fastseq-tikz-driver` | `\SeqDrawCobweb{<id>}[<keys>]` | `recurrence` | Vẽ biểu đồ mạng nhện $y=x$, $y=f(x)$ (80 điểm mẫu) & điểm bất động. |
| `fastseq-tikz-driver` | `\SeqDrawPartialSums{<id>}[<keys>]` | Dãy số (`sum.<k>`) | Vẽ biểu đồ cột tổng riêng phần $S_n$ và đường tiệm cận $S_\infty$. |
| `fastseq-tikz-driver` | `\SeqDrawGeometric{<gp>}[<keys>]` | `gp` | Vẽ mô hình hình học CSN (`bouncing-ball`, `nested-square`, `nested-triangle`). |
| `fastseq-tikz-driver` | `\FinDrawCashFlow{<id>}[<keys>]` | `fin-*` | Vẽ trục thời gian dòng tiền kỳ $0 \dots N$. |
| `fastseq-tikz-driver` | `\FinDrawBreakdown{<id>}[<keys>]` | `fin-loan` | Vẽ cột chồng Gốc + Lãi (hỗ trợ `pattern` đen trắng) kèm đường dư nợ. |
| `fastseq-tikz-driver` | `\FinDrawCompare{<id>}[<keys>]` | `fin-compare` | Vẽ biểu đồ cột đối chiếu 2 phương án tài chính. |
| `fastseq-tikz-driver` | `\SeqExportCoords{<id>}[<keys>]` | Dãy số | Xuất tọa độ đã co giãn thành `\coordinate (<prefix><k>)` trong `tikzpicture`. |

*(Các hàm driver `expl3` tương ứng cũng được định nghĩa công khai: `\fastseq_print_terms_table:nn`, `\fastseq_explain_progression:nn`, `\fastseq_explain_limit:nn`, `\fastseq_print_induction:nn`, `\fastseq_fin_print_schedule:nn`, `\fastseq_fin_explain_plan:nn`, `\fastseq_build_true_false:nn`, `\fastseq_print_true_false_items:nn`, `\fastseq_format_short_answer:nn`, `\fastseq_tikz_plot:nn`, `\fastseq_tikz_cobweb:nn`, `\fastseq_tikz_partial_sums:nn`, `\fastseq_tikz_geometric:nn`, `\fastseq_fin_tikz_cashflow:nn`, `\fastseq_fin_tikz_breakdown:nn`, `\fastseq_fin_tikz_compare:nn`, `\fastseq_tikz_export_coords:nn`.)*

---


### Phụ lục Mục 2 — Alias Tiền tố Thống nhất `\SeqFin*` (P2)

Nhằm thống nhất một tiền tố chính `\Seq*` theo quy chuẩn `design-012`, toàn bộ 11 lệnh phân hệ tài chính đều có alias tương đương giữ nguyên chữ ký và hành vi:

- `\SeqFinSimple` (`\FinSimple`), `\SeqFinCompound` (`\FinCompound`), `\SeqFinSavings` (`\FinSavings`), `\SeqFinLoan` (`\FinLoan`), `\SeqFinAnnuity` (`\FinAnnuity`), `\SeqFinCompare` (`\FinCompare`)
- `\SeqFinPrintSchedule` (`\FinPrintSchedule`), `\SeqFinExplainPlan` (`\FinExplainPlan`)
- `\SeqFinDrawCashFlow` (`\FinDrawCashFlow`), `\SeqFinDrawBreakdown` (`\FinDrawBreakdown`), `\SeqFinDrawCompare` (`\FinDrawCompare`)


<a id="sec-3-syntax-keys"></a>
## 3. Hệ thống Tùy chọn Gói & Khóa Cấu hình (`l3keys` Schemas)

Tất cả các khóa dưới đây được kiểm tra trực tiếp từ các khối `\keys_define:nn { fastseq / <module> }` trong mã nguồn:

### 3.1. Nhóm Cấp số & Dãy số (`L3`–`L4`)

| Module `l3keys` | Key | Type / Accepted Values | Default | Behavioral Effect & Constraints |
|---|---|---|---|---|
| `fastseq/ap` | `id` | `tl` (ID hợp lệ) | *(từ đối số `{id}`)* | Định danh duy nhất cho đối tượng CSC. |
| `fastseq/ap` | `u1`, `d` | `tl` (biểu thức/số `BigRat`) | *(rỗng)* | Khởi tạo trực tiếp $u_1$ và công sai $d$. |
| `fastseq/ap` | `given` | `tl` (`{eq1, eq2}`) | *(rỗng)* | Giải hệ 2 phương trình tuyến tính theo `u_k, S_m` tìm $(u_1, d)$. |
| `fastseq/ap` | `insert`, `between` | `tl` (số nguyên $k$, `{a,b}`) | *(rỗng)* | Xen $k$ số vào giữa $a$ và $b$ lập CSC: $d = \frac{b-a}{k+1}$. |
| `fastseq/ap` | `name` | `tl` | `u` | Tên ký hiệu số hạng trong biểu thức `given`. |
| `fastseq/gp` | `id`, `u1`, `q`, `given`, `insert`, `between`, `name` | `tl` | `name=u` | Tương tự `ap`; `given` hỗ trợ giải phương trình tích/tỷ số tìm $(u_1, q)$. |
| `fastseq/gp` | `sign` | `positive` \| `negative` | *(bắt buộc khi mũ chẵn)* | Chọn dấu của $q$ khi giải hệ bậc chẵn (nếu thiếu báo `ambiguous-gp-sign`). |
| `fastseq/check` | `id` | `tl` | *(từ `{id}`)* | Định danh đối tượng kiểm tra. |
| `fastseq/check` | `type` | `auto` \| `ap` \| `gp` | `auto` | Chế độ kiểm tra dãy số hoặc phương trình tham số. |
| `fastseq/check` | `terms` | `tl` (`{t1, t2, ...}`) | *(bắt buộc)* | Danh sách số hạng hoặc biểu thức chứa tham số `param`. |
| `fastseq/check` | `param` | `tl` | *(rỗng)* | Tên tham số cần giải (vd. `m`); nghiệm vô tỉ xuất dạng `QuadRad`. |
| `fastseq/repeat-decimal` | `id`, `value` | `tl` | *(bắt buộc)* | Chuỗi số thập phân tuần hoàn, đặt trong `{...}` nếu có dấu phẩy (vd. `{0,(36)}`). |
| `fastseq/find-index` | `id` | `tl` | *(từ `{seq}`)* | ID của dãy nguồn cần dò chỉ số. |
| `fastseq/find-index` | `cond` | `tl` | *(bắt buộc)* | Điều kiện dạng `u_n = ...`, `S_n >= ...`, `<`, `<=`, `>`. |
| `fastseq/find-index` | `max-n` | `int` | `10000` | Ngưỡng chỉ số tối đa khi quét tuyến tính. |
| `fastseq/find-index` | `into` | `tl` | *(bắt buộc)* | ID đối tượng đích lưu kết quả (`found`, `n`, `term_at_n`, `sum_at_n`). |
| `fastseq/sum` | `id`, `of`, `expr`, `var` | `tl` | `var=k` | Tính tổng theo dãy `of=<seq>` hoặc theo biểu thức `expr={...}` với biến `var`. |
| `fastseq/sum` | `from`, `to` | `int` | `from=1`, `to=10` | Cận tổng; nếu `from > to` trả tổng rỗng `0`. |
| `fastseq/sum` | `closed-form` | `bool` | `false` | Bật rút gọn công thức kín $S_n$ (Faulhaber / sai phân). |
| `fastseq/formula` | `id`, `expr`, `var`, `name` | `tl` | `var=n`, `name=u` | Biểu thức $u_n$; `start-index` (`int`, mặc định `1`). |
| `fastseq/recurrence` | `id`, `init`, `expr`, `name` | `tl` | `name=u` | Giá trị đầu `init={...}`, biểu thức truy hồi, `closed-form` (`bool`, mặc định `false`). |
| `fastseq/diff` | `id`, `terms`, `of` | `tl` | *(rỗng)* | Dãy số đầu vào trực tiếp (`terms={...}`) hoặc lấy từ dãy `of=<seq>`. |
| `fastseq/diff` | `count`, `max-order`, `start-index` | `int` | `count=8`, `max-order=5`, `start-index=1` | Số số hạng lấy mẫu, bậc sai phân tối đa và chỉ số đầu. |
| `fastseq/transform` | `id`, `op`, `first`, `second`, `expr`, `into` | `tl` | `shift-by=1` | Phép biến đổi (`even`, `odd`, `shift`, `add`, `sub`, `mul`, `map`) lưu vào `into`. |
| `fastseq/limit` | `id`, `expr`, `var`, `epsilon`, `method`, `into` | `tl` | `var=n`, `method=auto` | Giới hạn biểu thức hoặc dãy `<id>`; nếu có `epsilon`, tính `n0` & `first_n_in_band`. |
| `fastseq/induction` | `id`, `type`, `var`, `lhs`, `rhs`, `rel`, `expr`, `divisor`, `k-symbol` | `tl` | `type=sum`, `base=1`, `var=n`, `rel=>=`, `k-symbol=k`, `verify-up-to=10` | Chọn 1 trong 4 dạng `sum` \| `div` \| `ineq` \| `strong` và miền kiểm chứng số. |

### 3.2. Nhóm Toán Tài chính (`fastseq-finance.sty`)

| Module `l3keys` | Key | Type / Accepted Values | Default | Behavioral Effect & Constraints |
|---|---|---|---|---|
| `fin-simple` | `id`, `principal`, `rate`, `rate-unit`, `years`, `months`, `periods`, `target`, `currency`, `round-to` | `tl` | `rate-unit=yearly`, `currency=VND`, `round-to=1` | Lãi đơn; có `target` sẽ giải ngược 1 ẩn còn thiếu (`principal`, `rate`, `years`). |
| `fin-compound` | Các khóa trên + `compounding`, `inflation` | `compounding`: `yearly` \| `semiannual` \| `quarterly` \| `monthly` \| `continuous` | `compounding=yearly`, `inflation=0` | Tính lãi kép, `effective_rate`, `real_value`; giải ngược `periods` làm tròn lên có kiểm chứng. |
| `fin-savings` | `id`, `deposit`, `initial`, `rate`, `rate-unit`, `months`, `periods`, `timing`, `target`, `inflation`, `currency`, `round-to` | `timing`: `begin` \| `end` | `rate-unit=monthly`, `initial=0`, `timing=begin` | Tiết kiệm định kỳ; giải ngược `deposit` hoặc số tháng `periods` ($S_{N-1} < \text{target} \le S_N$). |
| `fin-loan` | `id`, `principal`, `rate`, `rate-unit`, `months`, `periods`, `payment`, `method`, `currency`, `round-to` | `method`: `equal-payment` \| `equal-principal` | `rate-unit=monthly`, `method=equal-payment` | Mô phỏng từng kỳ, kỳ cuối ép $B_N = 0$. Nếu truyền `payment <= P*r` báo `unsolvable-system`. |
| `fin-annuity` | `id`, `principal`, `rate`, `rate-unit`, `withdraw`, `months`, `periods`, `timing`, `currency`, `round-to` | `timing`: `end` \| `begin` | `rate-unit=monthly`, `timing=end` | Nếu thiếu `months`: tìm `max_periods`; nếu thiếu `principal`: tính hiện giá NPV. |
| `fin-compare` | `id`, `first`, `second`, `labels` | `tl` (`labels={L1,L2}`) | *(bắt buộc `first`, `second`)* | Đối chiếu 2 đối tượng tài chính đã tồn tại. |

### 3.3. Nhóm Truy xuất (`L5`) & Driver Văn bản / Khảo thí / Đồ họa (`L6`)

| Module `l3keys` | Key | Type / Accepted Values | Default | Behavioral Effect & Constraints |
|---|---|---|---|---|
| `fastseq/print` | `id`, `fmt`, `decimals`, `decimal-mark`, `unit-scale` | `fmt`: `auto` \| `frac` \| `dec` \| `surd` \| `money` \| `percent` \| `list` \| `raw`; `decimal-mark`: `comma` \| `dot` | `fmt=auto`, `decimals=2`, `decimal-mark=dot`, `unit-scale=1` | `money` mặc định `decimals=0` nếu không chỉ định `decimals`; `unit-scale=1e6` chia cho $10^6$. |
| `fastseq/get` | `id`, `into` | `tl`, `\macro` | *(bắt buộc `into`)* | Gán cục bộ giá trị thô vào `\macro`; từ chối ghi đè 15 macro bảo vệ. |
| `print-terms-table` | `from`, `to`, `show-sum`, `orientation`, `fmt` | `int`, `bool`, `horizontal` \| `vertical` | `from=1`, `to=8`, `show-sum=false`, `orientation=horizontal`, `fmt=auto` | `horizontal` tự tách thành nhiều bảng $\le 10$ cột. |
| `explain-progression` | `style`, `show-system` | `textbook` \| `compact`, `bool` | `style=textbook`, `show-system=true` | Xuất lời giải tự luận tiếng Việt cho cấp số / tìm $m$ / tuần hoàn / chỉ số. |
| `explain-limit` | `style`, `show-monotone`, `show-epsilon` | `textbook` \| `compact`, `bool`, `auto` \| `true` \| `false` | `style=textbook`, `show-monotone=true`, `show-epsilon=auto` | Xuất lời giải khớp theo `limit_form`. |
| `print-induction` | `style` | `textbook` \| `compact` | `style=textbook` | Khung 3 bước quy nạp Chuyên đề 10.1. |
| `print-schedule` | `rows`, `show-totals`, `unit-scale`, `page-breaks` | `all` \| `{head-tail:h,t}`, `bool`, `tl` | `rows=all`, `show-totals=true`, `unit-scale=1`, `page-breaks=false` | Dùng `{head-tail:4,2}` có ngoặc nhọn để `l3keys` không tách dấu `,`. |
| `explain-plan` | `style`, `show-formula`, `show-inflation` | `textbook` \| `compact`, `bool`, `auto` \| `true` \| `false` | `style=textbook`, `show-formula=true`, `show-inflation=auto` | Phân tích kế hoạch tài chính. |
| `build-tf` | `seed`, `into` | `int`, `tl` | `seed=0`, *(bắt buộc `into`)* | Chọn tất định 4 câu `NB`/`TH`/`VD`/`VDC` qua `(seed + i - 1) mod k + 1`. |
| `print-tf` | `mode`, `layout`, `show-levels` | `student` \| `key` \| `solution`, `1col` \| `2col`, `bool` | `mode=student`, `layout=1col`, `show-levels=false` | `mode=student` ẩn tuyệt đối đáp án, mức độ và giải thích. |
| `short-answer` | `unit-scale`, `decimals`, `decimal-mark`, `into` | `tl`, `auto`\|`0..3`, `comma`\|`dot`, `\macro` | `unit-scale=1`, `decimals=auto`, `decimal-mark=comma` | Phát `short-answer-overflow` và giữ nguyên `\macro` nếu chuỗi $> 4$ ký tự. |
| `tikz-set` | `theme`, `preset`, `bg`, `dark-theme`, `sketch`, `width`, `height`, `point-size`, `line-width`, `point-style`, `limit-style`, `bar-style` | `tl`, `bool`, `dim` | `preset=sgk-vietnam`, `bg=none`, `width=7.5cm`, `height=4.6cm`, `point-size=1.8pt`, `line-width=0.9pt` | `bg=` tự đồng bộ màu `halo`; `dark-theme=true` đổi màu chữ sang trắng. |
| `tikz-plot` | `count`, `from`, `limit`, `show-limit-line`, `show-epsilon-band`, `connect-dots`, `step`, `theme`, `bg`, `width`, `height` | `int`, `tl`, `bool`, `all` \| `beamer` | `count=12`, `from=1`, `show-limit-line=auto`, `step=all` | `step=beamer` tự hạ cấp về bước cuối trên `article`. |
| `tikz-cobweb` | `steps`, `range`, `show-arrows`, `show-fixed-point`, `width`, `theme`, `bg` | `int`, `{xmin,xmax}`, `bool`, `dim` | `steps=6`, `range={0, 7}`, `show-arrows=true`, `show-fixed-point=true`, `width=6.5cm` | Lấy mẫu 80 điểm vẽ $y=f(x)$. |
| `tikz-partial-sums` | `count`, `show-infinite-line`, `show-values`, `width`, `height`, `theme`, `bg` | `int`, `bool`, `dim` | `count=8`, `show-infinite-line=true`, `show-values=true` | Vẽ cột $S_1 \dots S_k$ và đường $y = S_\infty$. |
| `tikz-geom` | `mode`, `steps`, `show-labels`, `width`, `theme`, `bg` | `bouncing-ball` \| `nested-square` \| `nested-triangle`, `int`, `bool`, `dim` | `mode=bouncing-ball`, `steps=5`, `show-labels=true`, `width=8cm` | Áp dụng cho đối tượng `gp`. |
| `tikz-cashflow` | `max-periods`, `unit-scale`, `unit-label`, `width`, `theme`, `bg` | `int`, `tl`, `dim` | `max-periods=6`, `unit-scale=1e6`, `unit-label={tr.d}`, `width=9.5cm` | Trục thời gian kỳ $0 \dots N$. |
| `tikz-breakdown` | `width`, `height`, `unit-scale`, `show-balance-line`, `theme`, `bg` | `dim`, `tl`, `bool` | `width=8.5cm`, `height=5cm`, `unit-scale=1e6`, `show-balance-line=true` | Áp dụng cho `fin-loan`; dùng `pattern` khi `exam-bw`. |
| `tikz-compare` | `metric`, `width`, `height`, `theme`, `bg` | `payment` \| `cum-interest` \| `balance`, `dim`, `tl` | `metric=payment`, `width=8.5cm`, `height=4.8cm` | Áp dụng cho `fin-compare`. |
| `tikz-export` | `prefix`, `count`, `width`, `height` | `tl`, `int`, `dim` | `prefix={}`, `count=10` | Xuất `\coordinate (<prefix><k>)` bên trong `tikzpicture`. |

---

<a id="sec-4-commands"></a>
## 4. Đặc tả Chi tiết Từng Lệnh & Môi trường (Detailed Specifications)

### 4.1. Nhóm Cấp số & Tổng (`L3`–`L4`)

#### `\SeqAP`
- **Cú pháp:** `\SeqAP{<id>}[<keys>]`
- **Tham số & Khóa:** `id`, `u1`, `d`, `given`, `insert`, `between`, `name` (`u`).
- **Hành vi & Payload:** Giải hệ tuyến tính từ `given` hoặc công thức xen số; kiểm tra vô nghiệm (`unsolvable-system`) trước khi commit. Ghi `u1`, `d`, `name`, `inserted_terms`; Lazy Cache tính `term.<n>`, `sum.<n>`, `formula`, `sum_formula`, `monotonicity`.
- **MWE:**
```latex
\SeqAP{csc1}[given={u_3 = 7, u_8 = 22}]
% Ket qua: u1 = 1, d = 3, term.10 = 28, sum.10 = 145
```

#### `\SeqGP`
- **Cú pháp:** `\SeqGP{<id>}[<keys>]`
- **Tham số & Khóa:** `id`, `u1`, `q`, `given`, `insert`, `between`, `sign` (`positive`|`negative`), `name` (`u`).
- **Hành vi & Payload:** Tính $(u_1, q)$ trên `BigRat`; khi giải căn bậc chẵn bắt buộc truyền `sign`. Ghi `u1`, `q`, `is_convergent`, `infinite_sum` (`na` nếu $|q|\ge 1$), `bouncing_distance` ($u_1\frac{1+q}{1-q}$ nếu $0<q<1$).
- **MWE:**
```latex
\SeqGP{Bong}[u1=10, q=3/5] % bouncing_distance = 40
```

#### `\SeqCheck`
- **Cú pháp:** `\SeqCheck{<id>}[<keys>]`
- **Tham số & Khóa:** `id`, `type` (`auto`|`ap`|`gp`), `terms={...}`, `param=<var>`.
- **Hành vi & Payload:** Khi không có `param`, kiểm tra dãy số cụ thể (`is_ap`, `is_gp`, `detected_type`, `step`, `first_fail_index`). Khi có `param=m`, giải phương trình bậc 1 hoặc bậc 2 trên `QuadRad` (`solutions`, `solution_count`).
- **MWE:**
```latex
\SeqCheck{timM}[type=ap, param=m, terms={m-1, 2*m+1, m^2+3}] % solutions: 0,3
```

#### `\SeqRepeatDecimal`
- **Cú pháp:** `\SeqRepeatDecimal{<id>}[value={<str>}]`
- **Tham số & Khóa:** `id`, `value` (hỗ trợ dấu âm, dấu phẩy `,` hoặc chấm `.`, chu kỳ `(...)`).
- **Hành vi & Payload:** Tách phần không tuần hoàn và chu kỳ, quy đổi sang phân số tối giản `BigRat`. Ghi `raw`, `u1`, `q`, `fraction`, `numerator`, `denominator`.
- **MWE:**
```latex
\SeqRepeatDecimal{rd1}[value={-2,1(45)}] % -118/55
```

#### `\SeqFindIndex`
- **Cú pháp:** `\SeqFindIndex{<seq-id>}[cond={...}, max-n=10000, into=<idx-id>]`
- **Tham số & Khóa:** `cond` (`u_n`/`S_n` với `=`, `>=`, `>`, `<=`, `<`), `max-n`, `into`.
- **Hành vi & Payload:** Quét chỉ số từ 1 đến `max-n` trên `BigRat`; ghi vào `<idx-id>` các trường `found`, `n`, `term_at_n`, `sum_at_n`.
- **MWE:**
```latex
\SeqAP{ap1}[u1=1, d=3]
\SeqFindIndex{ap1}[cond={S_n >= 100}, into=idx1] % n = 9
```

#### `\SeqSum`
- **Cú pháp:** `\SeqSum{<id>}[of=<seq> | expr={...}, var=k, from=1, to=10, closed-form=false]`
- **Tham số & Khóa:** `of` hoặc `expr`, `var`, `from`, `to`, `closed-form`.
- **Hành vi & Payload:** Nếu `from > to` trả `0`. Khi `closed-form=true`, nhận diện Faulhaber ($\sum k^p$), telescoping ($\frac{1}{k(k+1)}$), hoặc CSC$\times$CSN. Ghi `value`, `from`, `to`, `closed_form`, `sum_type`.
- **MWE:**
```latex
\SeqSum{tele}[var=k, expr={1/(k*(k+1))}, from=1, to=99, closed-form=true] % 99/100
```

### 4.2. Nhóm Dãy số, Truy hồi, Sai phân, Giới hạn & Quy nạp (`L4`)

#### `\SeqFormula`
- **Cú pháp:** `\SeqFormula{<id>}[expr={...}, var=n, start-index=1, name=u]`
- **Hành vi & Payload:** Lưu cây AST; Lazy Cache tính `term.<n>`, `sum.<n>`, `monotonicity` (`increasing`/`decreasing`/`non-monotone`/`constant`), `boundedness` (`bounded`/`bounded-below`/`bounded-above`/`unbounded`), `lower_bound`, `upper_bound`, `limit`, `limit_status`.
- **MWE:**
```latex
\SeqFormula{dayA}[var=n, expr={(3*n - 2)/(n + 1)}]
```

#### `\SeqRecurrence`
- **Cú pháp:** `\SeqRecurrence{<id>}[init={...}, expr={...}, closed-form=false, name=u]`
- **Hành vi & Payload:** Hỗ trợ truy hồi bậc 1, bậc 2 tuyến tính (tự chuyển công thức $(A+Bn)r^n$ khi nghiệm đặc trưng kép $\Delta=0$) và phân tuyến tính (báo `division-by-zero` nếu mẫu triệt tiêu). Ghi `order`, `init_rats`, `char_roots`, `fixed_point`, `closed_form`, và Lazy Cache `term.<n>`, `sum.<n>`.
- **MWE:**
```latex
\SeqRecurrence{rec1}[init={2}, expr={(1/2)*u_n + 3}] % fixed_point = 6
```

#### `\SeqDiff`
- **Cú pháp:** `\SeqDiff{<id>}[terms={...} | of=<seq>, count=8, max-order=5, start-index=1]`
- **Hành vi & Payload:** Lập bảng sai phân `delta.<k>.<i>`, xác định bậc sai phân hằng `order`, bậc đa thức `poly_degree`, và công thức nội suy `formula`.
- **MWE:**
```latex
\SeqDiff{sq}[terms={1, 4, 9, 16, 25}, max-order=3] % order = 2, formula = n^2
```

#### `\SeqTransform`
- **Cú pháp:** `\SeqTransform{<seq>}[op=..., shift-by=1, first=..., second=..., expr=..., into=<id>]`
- **Hành vi & Payload:** Tạo dãy mới `into` từ phép biến đổi (`even`: $u_{2n}$, `odd`: $u_{2n-1}$, `shift`: $u_{n+k}$, `add`/`sub`/`mul`, `map`).
- **MWE:**
```latex
\SeqTransform{dayA}[op=even, into=dayChan]
```

#### `\SeqLimit`
- **Cú pháp:** `\SeqLimit{<seq>}[epsilon=..., method=auto, into=<lim-id>]` hoặc `\SeqLimit[expr={...}, var=n, epsilon=..., into=<lim-id>]`
- **Hành vi & Payload:** Nhận diện 6 dạng THPT (`rational`, `radical-conjugate`, `exponential`, `telescoping-sum`, `squeeze`, `recurrence-weierstrass`). Ghi `limit`, `limit_status` (`finite`|`plus-inf`|`minus-inf`|`divergent`), `limit_form`. Khi có `epsilon`, giải $|u_n - L| < \varepsilon$ trả `n0` và `first_n_in_band = n0 + 1`.
- **MWE:**
```latex
\SeqLimit[expr={sqrt(n^2 + 4*n) - n}, var=n, into=limCan] % limit = 2
```

#### `\SeqInduction`
- **Cú pháp:** `\SeqInduction{<id>}[type=sum|div|ineq|strong, base=1, var=n, lhs=..., rhs=..., rel=>=, expr=..., divisor=..., verify-up-to=10]`
- **Hành vi & Payload:** Kiểm tra cơ sở chính xác tại `base`, kiểm chứng bước quy nạp (đại số cho `sum`/`div`, số học chính xác đến `verify-up-to`). Ghi `type`, `base`, `base_ok`, `step_verified`, `base_lhs`, `base_rhs`.
- **MWE:**
```latex
\SeqInduction{ind1}[type=sum, var=k, lhs={k^2}, rhs={n*(n+1)*(2*n+1)/6}, base=1]
```

### 4.3. Nhóm Toán Tài chính Chuyên đề 12.3 (`L4`)

#### `\FinSimple`
- **Cú pháp:** `\FinSimple{<id>}[principal=..., rate=..., rate-unit=yearly, years=..., months=..., target=..., currency=VND, round-to=1]`
- **Hành vi & Payload:** Tính $A = P(1+rt)$ hoặc giải ngược khi có `target`. Ghi `principal`, `rate`, `effective_rate`, `periods`, `final_amount`, `total_interest`, `real_value`, `solved_var`, `solved_value`.
- **MWE:**
```latex
\FinSimple{fs1}[principal=100000000, rate=6\%, years=3] % 118000000
```

#### `\FinCompound`
- **Cú pháp:** `\FinCompound{<id>}[principal=..., rate=..., compounding=yearly|..., years=..., inflation=0, target=..., ...]`
- **Hành vi & Payload:** Hỗ trợ rời rạc $P(1+r/m)^{mt}$ và liên tục $Pe^{rt}$, tính EAR (`effective_rate`) và sức mua thực (`real_value`). Giải ngược `periods` làm tròn lên kèm kiểm chứng.
- **MWE:**
```latex
\FinCompound{tk1}[principal=100000000, rate=6\%, years=5, inflation=3\%]
% final_amount = 133822558, real_value = 115436514
```

#### `\FinSavings`
- **Cú pháp:** `\FinSavings{<id>}[deposit=..., initial=0, rate=..., rate-unit=monthly, months=..., timing=begin|end, target=..., ...]`
- **Hành vi & Payload:** Tính tổng tích lũy $S_N$; giải ngược tìm `deposit` hoặc số kỳ tối thiểu `periods` thỏa $S_{N-1} < \text{target} \le S_N$.
- **MWE:**
```latex
\FinSavings{sav1}[deposit=5000000, rate=0.5\%, rate-unit=monthly, target=100000000, timing=begin] % periods = 20
```

#### `\FinLoan`
- **Cú pháp:** `\FinLoan{<id>}[principal=..., rate=..., rate-unit=monthly, months=..., payment=..., method=equal-payment|equal-principal, ...]`
- **Hành vi & Payload:** Mô phỏng lịch trả nợ từng kỳ $k=1 \dots N$, lưu `row.<k>.begin/interest/principal/payment/end`. Tại kỳ cuối $k=N$, ép $G_N = B_{N-1}, B_N = 0$ để tổng gốc trả khớp $100\%$ vốn vay. Nếu truyền `payment <= P*r`, phát lỗi `unsolvable-system`.
- **MWE:**
```latex
\FinLoan{vayDeu}[principal=120000000, rate=0.75\%, rate-unit=monthly, months=6, method=equal-payment]
% payment = 20528269, row.6.end = 0
```

#### `\FinAnnuity`
- **Cú pháp:** `\FinAnnuity{<id>}[principal=..., rate=..., rate-unit=monthly, withdraw=..., months=..., timing=end|begin, ...]`
- **Hành vi & Payload:** Tính số kỳ tối đa `max_periods` trước khi cạn quỹ (trả `inf` nếu $W \le Pr$), mô phỏng số dư sau `months`, hoặc tính hiện giá NPV khi ẩn `principal`.
- **MWE:**
```latex
\FinAnnuity{quy1}[principal=500000000, rate=0.6\%, rate-unit=monthly, withdraw=6000000]
```

#### `\FinCompare`
- **Cú pháp:** `\FinCompare{<cmp-id>}[first=<id1>, second=<id2>, labels={L1, L2}]`
- **Hành vi & Payload:** Tính `interest_diff`, `final_diff`, xác định `better_plan` (tổng lãi nhỏ hơn cho `fin-loan`, số dư cuối lớn hơn cho tiết kiệm/đầu tư).
- **MWE:**
```latex
\FinCompare{ssVay}[first=vayDeu, second=vayGoc, labels={Trả đều EMI, Gốc đều}]
```

### 4.4. Nhóm Truy xuất Chuẩn Dot-Notation (`L5`)

#### `\SeqVal`
- **Cú pháp:** `\SeqVal{<id>.<prop>}` *(mở rộng hoàn toàn, không dùng tham số `[]`)*
- **Hành vi:** Đọc thô $O(1)$ từ registry; trả `na` nếu không tồn tại. Dùng an toàn trong `\edef`, `\inteval`, `\fpeval`, tọa độ TikZ. Không tự kích hoạt Lazy Cache.
- **MWE:** `\fpeval{\SeqVal{tk1.final_amount} / 1e6}`

#### `\SeqPrint`
- **Cú pháp:** `\SeqPrint{<id>.<prop>}[fmt=..., decimals=..., decimal-mark=..., unit-scale=...]`
- **Hành vi:** Kích hoạt Lazy Cache nếu thiếu, rồi định dạng xuất ra tài liệu (`frac`, `dec`, `surd`, `money`, `percent`, `list`, `raw`, `auto`).
- **MWE:** `\SeqPrint{tk1.final_amount}[fmt=money]` $\to$ `133.822.558`.

#### `\SeqGet`
- **Cú pháp:** `\SeqGet{<id>.<prop>}[into=\macro]`
- **Hành vi:** Kích hoạt Lazy Cache rồi gán cục bộ giá trị thô vào `\macro`. Phát lỗi `protected-macro-target` nếu `\macro` nằm trong 15 tên được bảo vệ.
- **MWE:** `\SeqGet{limCan.limit}[into=\ketqua]`

### 4.5. Nhóm Driver Bảng biểu, Tự luận, Khảo thí & TikZ (`L6`)

#### `\SeqPrintTermsTable`
- **Cú pháp:** `\SeqPrintTermsTable{<id>}[from=1, to=8, show-sum=false, orientation=horizontal|vertical, fmt=auto|frac|dec]`
- **Hành vi:** Vẽ bảng ngang (tự chia đoạn $\le 10$ cột), bảng dọc, hoặc tam giác sai phân nhiều tầng tô đậm hàng sai phân hằng.
- **MWE:** `\SeqPrintTermsTable{ap1}[from=1, to=12, show-sum=true]`

#### `\SeqExplainProgression`, `\SeqExplainLimit`, `\SeqPrintInduction`
- **Cú pháp:**
  - `\SeqExplainProgression{<id>}[style=textbook|compact, show-system=true]`
  - `\SeqExplainLimit{<id>}[style=textbook|compact, show-monotone=true, show-epsilon=auto]`
  - `\SeqPrintInduction{<id>}[style=textbook|compact]`
- **Hành vi:** Sinh đoạn văn bản lời giải tiếng Việt chuẩn SGK từ dữ liệu đã tính sẵn của đối tượng.
- **MWE:** `\SeqExplainLimit{limA}[style=textbook]`

#### `\FinPrintSchedule`, `\FinExplainPlan`
- **Cú pháp:**
  - `\FinPrintSchedule{<id>}[rows=all|{head-tail:4,2}, show-totals=true, unit-scale=1, page-breaks=false]`
  - `\FinExplainPlan{<id>}[style=textbook|compact, show-formula=true, show-inflation=auto]`
- **Hành vi:** In bảng 6 cột lịch trả nợ (hỗ trợ `\vdots` rút gọn và `longtable`) và đoạn phân tích kế hoạch tài chính.
- **MWE:** `\FinPrintSchedule{vayDeu}[rows={head-tail:4,2}, unit-scale=1e6]`

#### `\SeqBuildTrueFalse`, `\SeqPrintTrueFalseItems`, `\SeqFormatShortAnswer`
- **Cú pháp:**
  - `\SeqBuildTrueFalse{<src-id>}[seed=0, into=<tf-id>]`
  - `\SeqPrintTrueFalseItems{<tf-id>}[mode=student|key|solution, layout=1col|2col, show-levels=false]`
  - `\SeqFormatShortAnswer{<id>.<prop>}[unit-scale=1, decimals=auto, decimal-mark=comma, into=\macro]`
- **Hành vi:** Sinh 4 mệnh đề `NB`/`TH`/`VD`/`VDC` tất định theo `seed`; chế độ `student` ẩn hoàn toàn đáp án/mức độ/giải thích; `\SeqFormatShortAnswer` làm tròn Half-Away-From-Zero và chặn chuỗi $>4$ ký tự bằng `short-answer-overflow`.
- **MWE:**
```latex
\SeqBuildTrueFalse{vayDeu}[seed=2026, into=tfFin]
\SeqPrintTrueFalseItems{tfFin}[mode=student, layout=2col]
\SeqFormatShortAnswer{tk1.final_amount}[unit-scale=1e6, decimals=0] % 134
```

#### `\SeqTheme`, `\SeqDefineTheme`, `\SeqThemeStyle`
- **Cú pháp:** `\SeqTheme[*]{<name>}` · `\SeqDefineTheme{<name>}[<base>]{<keys>}` · `\SeqThemeStyle{<key>}`
- **Hành vi:** Áp dụng theme cục bộ/toàn cục, đăng ký theme kế thừa từ `<base>` (mặc định `sgk-vietnam`), hoặc đọc giá trị style hiện hành (`bg`, `fg`, `primary`, `line-width`...).
- **MWE:** `\SeqDefineTheme{chalkboard}[blueprint-dark]{bg=fgChalkBg}`

#### `\SeqDrawPlot`, `\SeqDrawCobweb`, `\SeqDrawPartialSums`, `\SeqDrawGeometric`
- **Cú pháp:**
  - `\SeqDrawPlot{<id>}[count=12, from=1, limit=<lim>, show-limit-line=auto, show-epsilon-band=false, connect-dots=false, step=all|beamer, theme=..., width=7.5cm, height=4.6cm]`
  - `\SeqDrawCobweb{<rec>}[steps=6, range={0,7}, show-arrows=true, show-fixed-point=true, width=6.5cm, theme=...]`
  - `\SeqDrawPartialSums{<id>}[count=8, show-infinite-line=true, show-values=true, width=7.5cm, height=4.6cm]`
  - `\SeqDrawGeometric{<gp>}[mode=bouncing-ball|nested-square|nested-triangle, steps=5, show-labels=true, width=8cm, theme=...]`
- **Hành vi:** Tự nhận biết ngữ cảnh (`tikzpicture` vs `scope`), co giãn tọa độ sang `cm` trên `l3fp` theo Z-Order 5 lớp.
- **MWE:** `\SeqDrawPlot{dayA}[theme=modern-color, count=14, limit=limA, show-epsilon-band=true]`

#### `\FinDrawCashFlow`, `\FinDrawBreakdown`, `\FinDrawCompare`, `\SeqExportCoords`
- **Cú pháp:**
  - `\FinDrawCashFlow{<id>}[max-periods=6, unit-scale=1e6, unit-label={tr.d}, width=9.5cm, theme=...]`
  - `\FinDrawBreakdown{<loan>}[width=8.5cm, height=5cm, unit-scale=1e6, show-balance-line=true, theme=...]`
  - `\FinDrawCompare{<cmp>}[metric=payment|cum-interest|balance, width=8.5cm, height=4.8cm, theme=...]`
  - `\SeqExportCoords{<id>}[prefix={}, count=10, width=..., height=...]`
- **MWE:** `\FinDrawBreakdown{vayDeu}[theme=exam-bw, unit-scale=1e6, show-balance-line=true]`

---

<a id="sec-5-access"></a>
## 5. Đặc tả Cấu trúc Payload & Dữ liệu Trao đổi (Payload Schema Contracts)

Mọi đối tượng trong store toàn cục đều có 2 trường chuẩn: `kind` và `schema_version` (`3`), cùng các trường chuyên biệt theo `kind`:

| `kind` | Các trường vô hướng bắt buộc / sinh ra | Trường danh sách / phân cấp & Giá trị biên (`na` / `inf`) |
|---|---|---|
| `ap` | `u1`, `d`, `name`, `inserted_terms` | Lazy: `term.<n>`, `sum.<n>`, `formula`, `sum_formula`, `monotonicity`. |
| `gp` | `u1`, `q`, `name`, `is_convergent`, `infinite_sum`, `bouncing_distance`, `inserted_terms` | Khi $|q| \ge 1$: `is_convergent=false`, `infinite_sum=na`. Lazy: `term.<n>`, `sum.<n>`, `formula`, `sum_formula`, `monotonicity`. |
| `seq-check` | `is_ap`, `is_gp`, `detected_type`, `step`, `first_fail_index`, `solutions`, `solution_count` | `first_fail_index=na` nếu hợp lệ; `solutions` lưu chuỗi danh sách nghiệm phân cách dấu `,`. |
| `repeat-decimal` | `raw`, `u1`, `q`, `fraction`, `numerator`, `denominator` | Lưu phân số tối giản `BigRat`. |
| `find-index` | `found`, `n`, `term_at_n`, `sum_at_n` | Nếu không tìm thấy trong `max-n`: `found=false`, `n=na`. |
| `sum` | `status`, `value`, `from`, `to`, `closed_form`, `sum_type` | Nếu `from > to`: `value=0`; `closed_form=na` nếu chưa bật `closed-form=true`. |
| `formula` | `expr`, `ast`, `start_index`, `name`, `use_fp` | Lazy: `term.<n>`, `sum.<n>`, `monotonicity`, `monotone_tex`, `boundedness`, `bounded_tex`, `lower_bound`, `upper_bound`, `limit`, `limit_status`. |
| `recurrence` | `ast`, `order`, `init_rats`, `name`, `char_roots`, `fixed_point`, `closed_form` | Lazy: `term.<n>`, `sum.<n>`, `monotonicity`, `boundedness`, `limit`, `limit_status`. |
| `diff` | `count`, `max_order`, `order`, `is_polynomial`, `poly_degree`, `formula` | `term.<i>` và bảng sai phân `delta.<k>.<i>` ($0 \le k \le \text{max\_order}$). |
| `transform` | `op`, `first`, `second`, `shift_by`, `expr` | Lazy: `term.<n>`, `sum.<n>`, `monotonicity`, `boundedness`, `limit`, `limit_status`. |
| `limit` | `limit`, `limit_status`, `limit_form`, `epsilon`, `n0`, `first_n_in_band` | `limit_status`: `finite` \| `plus-inf` \| `minus-inf` \| `divergent`; nếu phân kỳ/vô cực thì `limit=na` (hoặc `plus-inf`/`minus-inf`). |
| `induction` | `type`, `base`, `base_ok`, `step_verified`, `base_lhs`, `base_rhs` | `base_ok`, `step_verified` mang giá trị `true` \| `false`. |
| `fin-simple` / `fin-compound` | `principal`, `rate`, `effective_rate`, `periods`, `final_amount`, `total_interest`, `real_value`, `currency`, `solved_var`, `solved_value` | `solved_var`/`solved_value` chỉ sinh khi giải ngược có `target`. |
| `fin-savings` | `principal`, `deposit`, `rate`, `periods`, `final_amount`, `total_paid`, `total_interest`, `real_value`, `timing`, `currency`, `solved_var`, `solved_value` | `principal` lưu vốn ban đầu `initial`. |
| `fin-loan` | `principal`, `rate`, `periods`, `payment`, `first_payment`, `last_payment`, `total_paid`, `total_interest`, `final_amount` (`0`), `method`, `currency`, `solved_var`, `solved_value` | Bảng từng kỳ: `row.<k>.begin`, `row.<k>.interest`, `row.<k>.principal`, `row.<k>.payment`, `row.<k>.end` (với `row.N.end = 0`). |
| `fin-annuity` | `principal`, `withdraw`, `rate`, `periods`, `max_periods`, `final_amount`, `total_paid`, `total_interest`, `timing`, `currency`, `solved_var`, `solved_value` | Nếu $W \le P \cdot r$ khi không truyền `months`: `max_periods = inf`. |
| `fin-compare` | `first_id`, `second_id`, `first_label`, `second_label`, `interest_diff`, `final_diff`, `better_plan`, `summary_tex` | `better_plan` trả ID phương án tốt hơn hoặc `tie`. |
| `true-false` | `source_id`, `seed`, `item_count` (`4`) | `item.<i>.level`, `item.<i>.template`, `item.<i>.answer`, `item.<i>.explanation` ($i = 1..4$). |

---

<a id="sec-6-drivers"></a>
## 6. Điểm Tùy biến, Bảng màu, Style & Biến Trạng thái

### 6.1. Bảng 16 Màu Định nghĩa Sẵn (`drivers/fastseq-tikz-themes.code.tex`)

| Tên màu | Giá trị RGB | Vai trò mặc định |
|---|---|---|
| `fgPrimary` | `(30, 64, 175)` | Xanh dương đậm (chấm điểm, cột chính) |
| `fgAccent` | `(220, 38, 38)` | Đỏ tươi (đường $y=L$, lãi, mũi tên Cobweb) |
| `fgSecondary` | `(15, 118, 110)` | Xanh Teal (đường dư nợ, phụ) |
| `fgMuted` | `(100, 116, 139)` | Xám Slate (đường $y=x$, lưới nền tối) |
| `fgGrid` | `(226, 232, 240)` | Lưới nhạt nền sáng |
| `fgBgLight` | `(250, 251, 253)` | Nền trắng ngà (`modern-color`) |
| `fgBgDark` | `(15, 23, 42)` | Nền xanh đậm (`blueprint-dark`) |
| `fgBand` | `(254, 226, 226)` | Băng $\varepsilon$ hồng nhạt |
| `fgHaloLight` | `(255, 255, 255)` | Halo trắng |
| `fgHaloDark` | `(15, 23, 42)` | Halo tối |
| `fgTextDark` | `(15, 23, 42)` | Chữ nền sáng |
| `fgChalkBg` | `(26, 58, 42)` | Nền bảng xanh phấn (ghi đè `bg=fgChalkBg`) |
| `fgIndigo` | `(79, 70, 229)` | Indigo (`modern-color`) |
| `fgAmber` | `(217, 119, 6)` | Cam Amber (`modern-color`) |
| `fgCyan` | `(56, 189, 248)` | Cyan sáng (`blueprint-dark`) |
| `fgYellow` | `(250, 204, 21)` | Vàng sáng (`blueprint-dark`) |

### 6.2. 5 Preset TikZ & Biến Trạng thái Công khai

- **5 Preset:** `sgk-vietnam` (mặc định), `exam-bw` (dùng `pattern=north east lines` cho cột lãi), `modern-color`, `beamer-slide` (`point-size=2.6pt`, `line-width=1.3pt`), `blueprint-dark` (`dark-theme=true`, `bg=fgBgDark`).
- **Biến trạng thái công khai (chỉ đọc):** `\g_fastseq_error_bool` (`true` nếu lệnh gần nhất phát sinh lỗi).
- **15 Macro bị `\SeqGet` chặn ghi đè:** `\def`, `\edef`, `\gdef`, `\xdef`, `\let`, `\box`, `\begin`, `\end`, `\document`, `\section`, `\SeqVal`, `\SeqPrint`, `\SeqGet`, `\SeqAP`, `\SeqFormatShortAnswer`.

> [!WARNING]
> **Không gọi trực tiếp các macro và biến nội bộ** có tiền tố `\__fastseq_*`, `\l__fastseq_*`, hoặc `\g__fastseq_*` từ mã người dùng. Các ký hiệu này có thể thay đổi giữa các bản phát hành và không được bảo đảm ổn định API.

---

### 6.5. Bảng Đồng bộ Lệnh Vẽ & Theme Chuẩn (`design-013` — Phương án A)
| Nhóm | Lệnh chuẩn mới (`\Seq*`, `\Fin*`) | Lệnh cũ tương thích |
|---|---|---|
| **Theme & Cấu hình** | `\SeqTheme`, `\SeqDefineTheme`, `\SeqThemeStyle` | *(Đã loại bỏ `\SeqTikzSet`, `\SeqDrawSet`, `\SeqTikzDefineStyle`)* |
| **Vẽ & Xuất tọa độ** | `\SeqDrawPlot`, `\SeqDrawCobweb`, `\SeqDrawPartialSums`, `\SeqDrawGeometric`, `\FinDrawCashFlow`, `\FinDrawBreakdown`, `\FinDrawCompare`, `\SeqExportCoords` | `\SeqDrawPlot`, `\SeqDrawCobweb`, `\SeqDrawPartialSums`, `\SeqDrawGeometric`, `\FinDrawCashFlow`, `\FinDrawBreakdown`, `\FinDrawCompare`, `\SeqExportCoords` |

---

### Chuẩn Theme & Cầu nối `.cls` (`design-015`)
- **Bộ 4+1 Theme chuẩn (`kebab-case`, tự nhận `_` → `-`):** `sgk-vietnam` (mặc định), `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, và `class-sync`.
- **API thống nhất:** `\SeqTheme{<tên>}` (đổi cục bộ trong nhóm TeX), `\SeqTheme*{<tên>}` (đổi toàn cục), và `\SeqDefineTheme{<tên>}[<base>]{<keys>}` (kế thừa từ `<base>`, mặc định `sgk-vietnam`).
- **Cầu nối `.cls` (`class-sync`):** Khi bộ thiết kế sách `.cls` định nghĩa Layer 1 Semantic Tokens (`tcCanvas`, `tcInk`, `tcPrimary`, `tcSecondary`, `tcAccent`, `tcHighlight`, `tcMuted`, `tcAxis`, `tcGrid`, `\tcClassBWMode`, `\tcClassLineWidth`, `\tcClassLabelFont`) và đặt `\tcClassThemeActive`, gói tự động đồng bộ theo `.cls` tại `begindocument`.

<a id="sec-7-diagnostics"></a>
## 7. Thông báo Chẩn đoán & Xử lý Lỗi (`l3msg` Diagnostics)

Tất cả 20 mã lỗi thuộc module `fastseq` (định nghĩa trong `src/fastseq-kernel.sty`, mức độ `error`):

| Message ID | Severity | Trigger Condition | Resolution |
|---|---|---|---|
| `conflicting-id` | Error | Truyền đồng thời `{id1}` và `id=id2` khác nhau. | Chỉ dùng 1 trong 2 hoặc đảm bảo trùng tên. |
| `missing-id` | Error | Gọi lệnh khởi tạo mà thiếu cả `{id}` lẫn `id=...`. | Bổ sung định danh đối tượng. |
| `invalid-id` | Error | ID rỗng, chứa ký tự ngoài `[a-zA-Z0-9_-]` hoặc dùng `na`/`all`. | Đổi tên ID hợp lệ. |
| `duplicate-id` | Error | Khởi tạo trùng ID đã tồn tại (đối tượng là bất biến). | Chọn ID mới chưa sử dụng. |
| `unknown-id` | Error | Tham chiếu đến ID chưa đăng ký. | Kiểm tra chính tả hoặc khai báo trước khi dùng. |
| `wrong-object-kind` | Error | Đối tượng không đúng loại yêu cầu của lệnh. | Truyền đúng loại (`gp` cho `SeqTikzGeometric`, v.v.). |
| `unknown-key` | Error | Truyền khóa không tồn tại vào `l3keys`. | Kiểm tra tên khóa; bọc giá trị chứa `,` trong `{...}`. |
| `missing-required-key` | Error | Thiếu khóa bắt buộc (vd. `into`, `principal/rate/years`). | Bổ sung khóa bắt buộc. |
| `incompatible-option` | Error | Kết hợp tùy chọn mâu thuẫn nhau. | Chỉ giữ một phương thức khởi tạo hợp lệ. |
| `invalid-number-format` | Error | Chuỗi số, phân số hoặc biểu thức AST sai cú pháp. | Kiểm tra dấu ngoặc, toán tử và biến số hợp lệ. |
| `division-by-zero` | Error | Chia cho `0` trong `BigRat`, `QuadRad` hoặc truy hồi phân tuyến tính. | Kiểm tra mẫu số tại các bước lặp. |
| `unsolvable-system` | Error | Hệ `given` vô nghiệm hoặc khoản trả `payment <= P*r`. | Kiểm tra điều kiện có nghiệm của bài toán. |
| `ambiguous-gp-sign` | Error | Hệ `given` của CSN ra $q^{2k} = c$ chưa rõ dấu. | Chỉ định `sign=positive` hoặc `sign=negative`. |
| `non-convergent-gp` | Error | CSN có $|q| \ge 1$ nhưng truy vấn/vẽ tổng vô hạn. | Đảm bảo $|q| < 1$ khi dùng mô hình lùi vô hạn. |
| `invalid-recurrence-init` | Error | Số điều kiện đầu `init` không khớp bậc truy hồi. | Truyền đủ số hạng đầu theo bậc truy hồi. |
| `negative-finance-param` | Error | Tham số tài chính âm hoặc không hợp lệ. | Đảm bảo vốn, lãi suất và số kỳ không âm. |
| `insufficient-tf-candidates` | Error | Không đủ ứng viên tạo câu Đúng/Sai. | Kiểm tra đối tượng nguồn đã hợp lệ. |
| `short-answer-overflow` | Error | Chuỗi kết quả `\SeqFormatShortAnswer` vượt quá 4 ký tự. | Dùng `unit-scale=1e6`/`1e9` hoặc giảm `decimals`. |
| `protected-macro-target` | Error | `\SeqGet` cố ghi đè một trong 15 macro bảo vệ. | Đổi sang tên macro đích khác (vd. `\myVal`). |
| `tikz-invalid-context` | Error | Ngữ cảnh vẽ TikZ không hợp lệ. | Đảm bảo gọi trong tài liệu hoặc `tikzpicture`. |

---

<a id="sec-8-pitfalls"></a>
## 8. Bẫy Thường gặp & Thực hành Chuẩn (Common Pitfalls & Best Practices)

1. **Ký tự `%` và `,` trong tham số `l3keys`:**
   - Trong LaTeX thông thường, `%` là ký tự chú thích; hãy luôn viết `rate=6\%` (hoặc `rate=0.06`), **không** viết `rate=6%` vì phần sau `%` bị bỏ qua gây lỗi thiếu dấu `]`.
   - Giá trị chứa dấu phẩy `,` (như `value={0,(36)}` hoặc `rows={head-tail:4,2}`) **bắt buộc** bọc trong cặp `{...}` để `l3keys` không tách nhầm thành khóa mới.
2. **Dùng `\SeqVal` với Lazy Cache:**
   - `\SeqVal{id.prop}` mở rộng hoàn toàn $O(1)$ nhưng **không** tự kích hoạt Lazy Cache. Nếu thuộc tính thuộc nhóm tính lười (`term.<n>`, `formula`, `limit`...) và chưa từng được truy vấn, hãy gọi `\SeqPrint` hoặc `\SeqGet` trước, hoặc chỉ dùng `\SeqVal` cho các thuộc tính đã lưu sẵn (`final_amount`, `row.6.end`, `periods`, ...).
3. **Thứ tự tương thích `pdflatex` vs `xelatex`/`lualatex` với tiếng Việt:**
   - Các lệnh driver (`\SeqExplain*`, `\FinPrintSchedule`, `\SeqPrintTrueFalseItems`) xuất chuỗi tiếng Việt UTF-8 trực tiếp. Trên `pdflatex`, cần nạp `\usepackage[T5]{fontenc}`; trên `xelatex`/`lualatex`, cần `\usepackage{fontspec}`.
4. **Cơ chế *Fail-Before-Commit* & Tính bất biến của ID:**
   - Khi một lệnh khởi tạo gặp lỗi (vd. `unsolvable-system`), hệ thống không commit ID đó (`\SeqVal{id.kind}` vẫn là `na`). Ngược lại, khi đã commit thành công, ID là bất biến — không thể khai báo đè cùng một ID.
5. **Chế độ `student` & Trả lời ngắn 4 ô trong Khảo thí 2025+:**
   - `\SeqPrintTrueFalseItems{tf}[mode=student, show-levels=true]` vẫn **tuyệt đối ẩn** nhãn mức độ và đáp án để tránh lộ đề.
   - `\SeqFormatShortAnswer` giữ nguyên giá trị cũ của `\macro` (trong `into=\macro`) khi phát sinh lỗi `short-answer-overflow`, giúp tránh ghi đè bằng chuỗi rác.
6. **Smart Context & Dữ liệu lớn trong TikZ:**
   - Mọi lệnh `\*Tikz*` tự dùng `tikzpicture` khi đứng độc lập và tự chuyển sang `scope` khi lồng trong `\begin{tikzpicture}...\end{tikzpicture}`. Dữ liệu tiền tệ hàng trăm triệu VNĐ được co giãn sang `cm` trên `l3fp` trước khi phát lệnh vẽ nên không gặp lỗi `! Dimension too large`.
