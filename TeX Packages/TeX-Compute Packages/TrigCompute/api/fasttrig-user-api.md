# `fasttrig` (`TrigCompute`) — Tài liệu API Người dùng (`User API`)

> **Gói:** `fasttrig` (`TrigCompute`) · **Phiên bản:** `v3.0.0` · **Cập nhật:** `2026-12-02`  
> **Phạm vi:** `53` lệnh công khai (`src/` + `drivers/`) · Thuần `expl3` · **Tài liệu phát triển:** [fasttrig-developer-api.md](./fasttrig-developer-api.md)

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

### 1.1. Giới thiệu tổng quan
`fasttrig` là một hệ thống tính toán, suy diễn đại số giải tích và trực quan hóa lượng giác toàn diện, cấp xuất bản (publication-grade) dành cho tài liệu học thuật, giáo trình toán học và đề thi chuẩn hóa THPT Quốc gia theo chương trình GDPT 2018 tại Việt Nam.

Gói được xây dựng 100% bằng ngôn ngữ lập trình LaTeX3 (`expl3`), tích hợp sẵn nhân tính toán số học số lớn vô hạn chính xác (BigInt cơ số $10^4$), đại số căn thức chính xác ($\mathbb{Q}[\sqrt{2}, \sqrt{3}, \sqrt{6}]$), mô hình hóa góc dưới dạng tỉ lệ hữu tỉ với $\pi$ ($\text{RatPi} = \frac{p}{q}\pi + \delta$), bộ giải tam giác học sinh và tổng quát, công cụ khảo sát hàm sóng, tìm cực trị hữu tỉ và hợp phức tạp, bộ giải phương trình và bất phương trình lượng giác với khả năng rút gọn họ nghiệm tự động trên đường tròn $\mathbb{R}/2\pi\mathbb{Z}$, mô phỏng đề thi trắc nghiệm Đúng/Sai 4 ý và câu trả lời ngắn chuẩn định dạng quét quang học (OMR).

### 1.2. Tính tương thích Engine & Định dạng
- **Định dạng:** Yêu cầu định dạng cơ sở `LaTeX2e` hỗ trợ `expl3` hiện đại (`l3kernel`, `l3packages`).
- **Engine biên dịch hỗ trợ:**
  - `pdflatex`: Hỗ trợ đầy đủ. Khi phát hiện `pdflatex`, gói tự động kiểm tra và nạp bảng mã phông tiếng Việt `\RequirePackage[T5]{fontenc}` một cách an toàn (tránh đè chồng nếu người dùng đã nạp trước).
  - `xelatex`: Hỗ trợ nguyên bản qua Unicode.
  - `lualatex`: Hỗ trợ nguyên bản qua Unicode. Mặc dù là mã `expl3` thuần túy không dùng Lua backend, gói vẫn tận dụng triệt để bộ nhớ mở rộng và tốc độ xử lý chuỗi của LuaTeX.
- **Tính tất định (Determinism):** Mọi kết quả tính toán số học, căn thức, bảng biến thiên, họ nghiệm và định dạng số thập phân làm tròn nửa-xa-không (Half-Away-From-Zero) đều cho kết quả đồng nhất bit-level trên cả 3 engine.

### 1.3. Cây phụ thuộc & Thứ tự nạp gói (Dependency DAG)
Kiến trúc bên trong gói được tổ chức thành đồ thị định hướng không chu trình (DAG) nghiêm ngặt gồm 7 tầng từ Tầng 0 đến Tầng 6:

```
[L0: fasttrig-kernel]
        │
        ▼
[L1: fasttrig-parser]
        │
        ▼
[L2: fasttrig-store]
        │
        ├─────────────────────────────┬──────────────────────────┐
        ▼                             ▼                          ▼
[L3: fasttrig-angle]          [L3: fasttrig-wave]        [L3: fasttrig-roots]
        │                             │                          │
        ├──────────────┐              │                          │
        ▼              ▼              ▼                          ▼
[L4: transform]  [L4: triangle] [L4: extrema]              [L4: equation]
        │              │              │                          │
        ▼              │              │                          ├──────────────┐
[L4: verify]           │              │                          ▼              ▼
        │              │              │                    [L4: param]    [L4: inequality]
        │              │              │                          │              │
        └──────────────┴──────────────┼──────────────────────────┴──────────────┘
                                      │
                                      ▼
                             [L5: fasttrig-access]
                                      │
                                      ▼
                        [L6: Drivers & Frontend]
                                      │
                 ┌────────────────────┼────────────────────┐
                 ▼                    ▼                    ▼
      [fasttrig-table-driver]  [fasttrig-exam]   [fasttrig-tikz-driver]
```

1. **L0 (`fasttrig-kernel.sty`):** Cung cấp 20 mã thông báo chẩn đoán `l3msg`, số học nguyên lớn (`fasttrig_bigint_*`), số hữu tỉ chính xác `Rat` (`fasttrig_rat_*`), góc hữu tỉ $\pi$ `RatPi` (`fasttrig_ratpi_*`), đại số căn bậc hai $\mathbb{Q}[\sqrt{2}, \sqrt{3}, \sqrt{6}]$ `Radical` (`fasttrig_rad_*`), bộ sinh số ngẫu nhiên giả lập tất định xorshift32 (`fasttrig_prng_*`), và hàm làm tròn quy chuẩn `fasttrig_round_half_away:nnnN`.
2. **L1 (`fasttrig-parser.sty`):** Phân tích cú pháp góc (rad, deg, dms), khoảng/đoạn số thực, biểu thức lượng giác, bộ điều phối khóa/vị trí `fasttrig_dispatch_target_keys:nnnN`.
3. **L2 (`fasttrig-store.sty`):** Cơ sở dữ liệu thuộc tính toàn cục (Property Store), quản lý định danh ID bất biến, cơ chế nạp lười (Lazy Cache Warming), và giao dịch xác nhận nguyên tử (Atomic Commit Transactions).
4. **L3 (`fasttrig-angle.sty`, `fasttrig-wave.sty`, `fasttrig-roots.sty`):** Dịch vụ lượng giác nền tảng, bảng giá trị đặc biệt góc $k\pi/12$, đại số họ nghiệm trên đường tròn lượng giác $\mathbb{R}/2\pi\mathbb{Z}$.
5. **L4 (Engines):** Các bộ giải toán học chuyên sâu gồm biến đổi hệ thức lượng giác (`transform`), chứng minh đẳng thức (`verify`), giải tam giác (`triangle`), mô hình thực tế (`model`), tìm cực trị (`extrema`), giải phương trình (`equation`), biện luận tham số (`param`), giải bất phương trình (`inequality`).
6. **L5 (`fasttrig-access.sty`):** Lớp giao tiếp dữ liệu hợp đồng (Data Contract Layer), cung cấp cú pháp dấu chấm `<id>.<prop>` qua các macro `\TrigVal`, `\TrigPrint`, `\TrigGet`.
7. **L6 (Drivers):** Bộ xuất bản sư phạm bảng biểu SGK (`fasttrig-table-driver.sty`), ngân hàng khảo thí THPT (`fasttrig-exam.sty`), và trình điều khiển vẽ hình TikZ chuyên nghiệp (`fasttrig-tikz-driver.sty` cùng tệp theme `fasttrig-tikz-themes.code.tex`).

### 1.4. Thiết lập chuẩn trong phần mở đầu (Standard Preamble Setup)
Để sử dụng toàn bộ chức năng của hệ thống, chỉ cần nạp tệp bao bọc chính `fasttrig.sty`:

```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc} % Khuyến nghị khi dùng pdflatex biên dịch tiếng Việt
\usepackage{amsmath,amssymb}
\usepackage{tikz}        % Nạp TikZ trước hoặc sau fasttrig đều an toàn

% Nạp toàn bộ hệ thống fasttrig v3.0
\usepackage{fasttrig}

% (Tùy chọn) Cấu hình chủ đề đồ họa TikZ mặc định cho toàn bộ tài liệu
\TrigTheme{sgk-vietnam}

\begin{document}
% Nội dung tài liệu
\end{document}
```

### 1.5. Kiến trúc API Hai tầng (Dual-Layer API Architecture) & Mô hình Dữ liệu Payload
Hệ thống `fasttrig` được thiết kế theo nguyên lý tách biệt giao diện người dùng và lõi thực thi:
- **Tầng người dùng cấp cao (User-Facing LaTeX2e CamelCase API):** Các lệnh bắt đầu bằng tiền tố `\Trig...` (như `\TrigAngle`, `\TrigSolveEq`, `\TrigDrawUnitCircle`). Cung cấp cú pháp kép linh hoạt: hỗ trợ cả dạng tham số vị trí bắt buộc `\TrigCmd{<id>}[<keys>]` lẫn dạng thuần khóa `\TrigCmd{<id>}[<keys>]`.
- **Tầng lập trình cấp thấp (`expl3` Core API):** Các hàm bắt đầu bằng `\fasttrig_<module>_*`, tuân thủ chuẩn quy ước kiểu của LaTeX3 (`:n`, `:nn`, `:nnN`, `:VVN`, `TF`). Lớp này cho phép các nhà phát triển gói mở rộng hoặc nhúng trực tiếp logic tính toán của `fasttrig` vào các cấu trúc macro phức tạp mà không bị ảnh hưởng bởi nhóm ngữ cảnh nhóm TeX (`group`).
- **Mô hình Dữ liệu Payload:** Mọi phép tính toán học đều sinh ra một đối tượng bất biến (`immutable object`) được ghi vào kho thuộc tính trung tâm `\g__fasttrig_store_prop` thông qua chu trình giao dịch:
  $$\text{Begin Transaction} \longrightarrow \text{Put Key-Value Pairs} \longrightarrow \text{Atomic Commit}$$
  Mỗi đối tượng có một định danh duy nhất `<id>` và một trường phân loại `kind` (ví dụ: `angle`, `triangle`, `equation`, `wave`, `extrema`, `model`, `roots`, `inequality`, `param-eq`, `true-false`). Các thuộc tính của đối tượng được lưu đồng thời ở 3 dạng:
  1. `prop`: Giá trị chuẩn được format dưới dạng mã toán LaTeX (`_tex` hoặc trực tiếp).
  2. `prop_fp`: Giá trị số thực dấu phẩy động 64-bit của `l3fp` dùng để vẽ hình, tính toán nội suy.
  3. `prop_rad` / `prop_rat`: Giá trị đại số chính xác (đối tượng cấu trúc RatPi hoặc Radical).

---

> **Cơ chế nạp L1 (`design-015`):** Mặc định `\usepackage{fasttrig}` chỉ nạp lõi tính toán (`nodraw`, không nạp TikZ). Bật driver vẽ nhanh qua `\usepackage[draw]{fasttrig}` hoặc `\usepackage[all]{fasttrig}` (hỗ trợ `[table]`, `[nodraw]`).

<a id="sec-2-index"></a>

### Quy chuẩn Cú pháp Lệnh (`design-016`)

- **Cú pháp đơn thức chuẩn (`{id}[keys]`):** `\Trig<Cmd>{<id>}[<key>=<val>, ...]` (chữ ký `{ m O{} }`; không lặp `id=` trong `[...]`).
- **Truy xuất giá trị & biến:** `\TrigVal{<id>.<prop>}` (expandable), `\TrigGet{<id>.<prop>}[into=\macro]`, `\TrigPrint{<id>.<prop>}[<opts>]`.
- **Quy ước khóa:** Toàn bộ khóa công khai dùng `kebab-case` (chữ thường, nối bằng dấu `-`).

## 2. Bảng Tra cứu Nhanh Toàn bộ API (Master Quick-Reference Index)

### 2.1. Bảng 2.1 — Lệnh người dùng cấp cao LaTeX2e (User-Facing LaTeX2e Commands)

| STT | Lệnh / Môi trường | Nhóm chức năng | Cú pháp chữ ký (Signature) | Tóm tắt tác dụng & Mục đích |
|:---:|:---|:---|:---|:---|
| 0a | `\TrigVersion` | Cấu hình (`L0`) | `\TrigVersion` *(expandable)* | Trả về chuỗi phiên bản gói hiện tại (`3.0.0`). |
| 0b | `\TrigVersionDate` | Cấu hình (`L0`) | `\TrigVersionDate` *(expandable)* | Trả về ngày phát hành phiên bản gói (`2026-11-23`). |
| 0c | `\TrigRequireVersion` | Cấu hình (`L0`) | `{<ver>}` | Kiểm tra phiên bản tối thiểu, phát lỗi `version-too-old` nếu cũ hơn. |
| 0d | `\TrigSetup` | Cấu hình (`L0`) | `{<keys>}` | Thiết lập cấu hình toàn cục (`on-error`, `locale`, `backend`). |
| 0e | `\TrigSetupPush` | Cấu hình (`L0`) | — | Lưu trạng thái cấu hình `\TrigSetup` hiện tại lên ngăn xếp. |
| 0f | `\TrigSetupPop` | Cấu hình (`L0`) | — | Khôi phục trạng thái cấu hình `\TrigSetup` từ đỉnh ngăn xếp. |
| 0g | `\TrigClearWorkspace` | Phạm vi (`L2`) | — | Xóa toàn bộ đối tượng đã đăng ký trong phiên làm việc hiện tại. |
| 0h | `\TrigScopeBegin` | Phạm vi (`L2`) | — | Mở phạm vi đối tượng cục bộ. |
| 0i | `\TrigScopeEnd` | Phạm vi (`L2`) | — | Đóng phạm vi và dọn các đối tượng được tạo kể từ `\TrigScopeBegin`. |
| 0j | `TrigScope` *(env)* | Phạm vi (`L2`) | `\begin{TrigScope}...\end{TrigScope}` | Môi trường tự động bọc `\TrigScopeBegin` và `\TrigScopeEnd`. |
| 1 | `\TrigAngle` | Góc lượng giác | `{<id>}[<keys>]` hoặc `[id=..., <keys>]` | Khởi tạo đối tượng góc, tính giá trị lượng giác chính xác, góc chính và số vòng quay. |
| 2 | `\TrigFromValue` | Biến đổi lượng giác | `{<id>}[<keys>]` hoặc `[id=..., <keys>]` | Tính các giá trị lượng giác còn lại khi biết một giá trị lượng giác và góc phần tư/miền. |
| 3 | `\TrigReduce` | Biến đổi lượng giác | `{<id>}[<keys>]` hoặc `[id=..., <keys>]` | Rút gọn biểu thức lượng giác chứa các cung góc liên quan ($k\pi, k\frac{\pi}{2}$). |
| 4 | `\TrigConvert` | Chuyển đổi đơn vị | `{<id>}[<keys>]` hoặc `[<keys>]` | Chuyển đổi tương hỗ giữa radian, độ thập phân và độ-phút-giây (DMS). |
| 5 | `\TrigIdentity` | Hệ thức lượng giác | `{<id>}[<keys>]` hoặc `[id=..., <keys>]` | Áp dụng 6 nhóm hằng đẳng thức lượng giác (hòa âm, tích thành tổng, tổng thành tích,...). |
| 6 | `\TrigVerify` | Chứng minh đẳng thức | `{<id>}[<keys>]` hoặc `[id=..., <keys>]` | Tự động kiểm chứng đẳng thức lượng giác tổng quát hoặc trong tam giác và tìm phản ví dụ. |
| 7 | `\TrigTriangle` | Giải tam giác | `{<id>}[<keys>]` hoặc `[id=..., <keys>]` | Giải tam giác (SSS, SAS, ASA, SSA, tam giác vuông), tính $S, R, r, h, m$ chính xác dạng căn thức. |
| 8 | `\TrigWave` | Khảo sát hàm sóng | `{<id>}[<keys>]` hoặc `[id=..., <keys>]` | Khảo sát hàm sóng điều hòa $y = A\sin(\omega x + \varphi) + d$, xác định biên độ, chu kỳ, tiệm cận. |
| 9 | `\TrigExtrema` | Cực trị lượng giác | `{<id>}[<keys>]` hoặc `[id=..., <keys>]` | Tìm GTLN, GTNN của biểu thức bậc nhất, bậc hai hoặc phân thức hữu tỉ trên $\mathbb{R}$ hoặc đoạn. |
| 10 | `\TrigModel` | Ứng dụng thực tế | `{<id>}[<keys>]` hoặc `[id=..., <keys>]` | Giải mô hình toán học thực tế: bánh xe đu quay (Ferris wheel) và đo chiều cao tháp từ xa. |
| 11 | `\TrigSolveEq` | Phương trình lượng giác | `{<id>}[<keys>]` hoặc `[id=..., <keys>]` | Giải 6 lớp phương trình lượng giác, tự động kết hợp và rút gọn họ nghiệm trên đường tròn. |
| 12 | `\TrigParamEq` | Biện luận tham số | `{<id>}[<keys>]` hoặc `[id=..., <keys>]` | Biện luận điều kiện tham số $m$ để phương trình có nghiệm, vô nghiệm hoặc có đúng $k$ nghiệm. |
| 13 | `\TrigSolveIneq` | Bất phương trình | `{<id>}[<keys>]` hoặc `[id=..., <keys>]` | Giải bất phương trình lượng giác cơ bản, biểu diễn tập nghiệm dạng hợp cung trên $[0, 2\pi)$. |
| 14 | `\TrigRootSet` | Họ nghiệm | `{<id>}[<keys>]` hoặc `[id=..., <keys>]` | Định nghĩa trực tiếp tập hợp họ nghiệm lượng giác từ danh sách các họ $\{u + kT\}$. |
| 15 | `\TrigCombineRoots` | Họ nghiệm | `{<id>}[<keys>]` hoặc `[id=..., <keys>]` | Gộp nhiều họ nghiệm từ các phương trình/tập nghiệm khác nhau thành họ nghiệm tối giản. |
| 16 | `\TrigExcludeRoots` | Họ nghiệm | `{<src-id>}[<keys>]` hoặc `[<keys>]` | Loại trừ các điểm ngọn nghiệm vi phạm điều kiện xác định trên đường tròn lượng giác. |
| 17 | `\TrigFilterDomain` | Họ nghiệm | `{<src-id>}[<keys>]` hoặc `[<keys>]` | Lọc các nghiệm thuộc một khoảng/đoạn số thực hữu hạn, tính tổng nghiệm chính xác. |
| 18 | `\TrigVal` | Truy xuất Payload | `{<id>.<prop>}` (Khả khai triển) | Truy xuất trực tiếp giá trị của thuộc tính đối tượng với độ phức tạp $O(1)$. |
| 18b | `\TrigValStrict` | Truy xuất Payload | `{<id>.<prop>}` | Truy xuất thuộc tính (làm ấm Lazy Cache) và phát lỗi `l3msg` nếu thiếu `id` hoặc trường. |
| 19 | `\TrigPrint` | Truy xuất Payload | `{<id>.<prop>}[<keys>]` | In thuộc tính đối tượng với các chế độ định dạng: `auto`, `raw`, `dec`, `exact`, `rad`, `deg`, `dms`. |
| 20 | `\TrigGet` | Gán biến an toàn | `{<id>.<prop>}[into=\macro]` | Gán giá trị thuộc tính vào một macro LaTeX, bảo vệ chống ghi đè 15 macro hệ thống. |
| 21 | `\TrigPrintValueTable` | Sư phạm - Bảng | `[<keys>]` | In bảng giá trị lượng giác chuẩn sách giáo khoa cho các góc đặc biệt. |
| 22 | `\TrigPrintSignTable` | Sư phạm - Bảng | `{<wave-id>}[<keys>]` | In bảng xét dấu và bảng biến thiên cho hàm sóng trên đoạn khảo sát với mũi tên dốc. |
| 23 | `\TrigPrintTriangleReport` | Sư phạm - Lời giải | `{<tri-id>}[<keys>]` | In báo cáo chi tiết các bước giải tam giác và bảng tổng hợp yếu tố hình học. |
| 24 | `\TrigPrintSolutions` | Sư phạm - Lời giải | `{<sol-id>}[<keys>]` | In tập nghiệm của phương trình lượng giác dưới dạng hệ tuyển (`cases`) hoặc tập hợp (`set`). |
| 25 | `\TrigExplainEq` | Sư phạm - Lời giải | `{<sol-id>}[<keys>]` | In lời giải chi tiết chuẩn SGK cho phương trình, bất phương trình hoặc bài toán tham số. |
| 26 | `\TrigPrintDomainRoots` | Sư phạm - Lời giải | `{<dom-id>}[<keys>]` | In danh sách các nghiệm nằm trên khoảng hữu hạn và giá trị tổng các nghiệm. |
| 27 | `\TrigExplainAngle` | Sư phạm - Lời giải | `{<id>}[<keys>]` | In diễn giải từng bước phân tích góc, cung liên quan hoặc chứng minh đẳng thức. |
| 28 | `\TrigExplainExtrema` | Sư phạm - Lời giải | `{<id>}[<keys>]` | In lời giải tìm giá trị lớn nhất, nhỏ nhất của biểu thức hoặc mô hình thực tế. |
| 29 | `\TrigBuildTrueFalse` | Khảo thí THPT | `{<src-id>}[<keys>]` | Tự động sinh câu hỏi trắc nghiệm Đúng/Sai 4 ý phân hóa 4 mức độ (NB-TH-VD-VDC). |
| 30 | `\TrigPrintTrueFalseItems` | Khảo thí THPT | `{<tf-id>}[<keys>]` | Xuất 4 ý trắc nghiệm theo chế độ học sinh (`student`), đáp án (`key`) hoặc lời giải (`solution`). |
| 31 | `\TrigFormatShortAnswer` | Khảo thí THPT | `{<id>.<prop>}[<keys>]` | Định dạng số trả lời ngắn cho phiếu trả lời trắc nghiệm (tối đa 4 ký tự, làm tròn chuẩn). |
| 32 | `\TrigTheme` | Đồ họa TikZ | `{<name>}` / `*{<name>}` | Kích hoạt theme cục bộ (`\TrigTheme`) hoặc toàn cục (`\TrigTheme*`). |
| 33 | `\TrigDefineTheme` | Đồ họa TikZ | `{<name>}[<base>]{<keys>}` | Định nghĩa phong cách/chủ đề đồ họa TikZ tùy chỉnh kế thừa từ `<base>`. |
| 33b | `\TrigThemeStyle` | Đồ họa TikZ | `{<key>}` *(Expandable)* | Truy xuất tham số theme hiện hành (`theme`, `bg`, `dark`, `radius`). |
| 34 | `\TrigDrawBaseCircle` | Đồ họa TikZ | `[<keys>]` | Vẽ vòng tròn lượng giác cơ sở gồm hệ trục tọa độ, vạch chia đặc biệt và trục tiếp tuyến. |
| 35 | `\TrigDrawDirectedArc` | Đồ họa TikZ | `[<keys>]` | Vẽ cung lượng giác định hướng có mũi tên (tự chuyển thành xoắn ốc Archimedes khi $>2\pi$). |
| 36 | `\TrigDrawPoints` | Đồ họa TikZ | `{<id>}[<keys>]` | Vẽ các điểm biểu diễn nghiệm trên vòng tròn lượng giác với thuật toán đẩy nhãn chống đè. |
| 37 | `\TrigDrawAxisLine` | Đồ họa TikZ | `[<keys>]` | Vẽ đường dóng giá trị lượng giác $y=m$ hoặc $x=m$ cắt đường tròn lượng giác. |
| 38 | `\TrigDrawUnitCircle` | Đồ họa TikZ | `{<id>}[<keys>]` | Vẽ biểu đồ vòng tròn lượng giác tích hợp đầy đủ (nghiệm, cung nghiệm BPT, tia góc, beamer). |
| 39 | `\TrigDrawWave` | Đồ họa TikZ | `{<wave-id>}[<keys>]` | Vẽ đồ thị hàm sóng điều hòa, chia vạch trục $\pi$, ngắt đường vẽ tại tiệm cận đứng. |
| 40 | `\TrigDrawTriangle` | Đồ họa TikZ | `{<tri-id>}[<keys>]` | Vẽ tam giác chính xác theo tỉ lệ, vẽ đường cao, đường tròn ngoại tiếp và nhãn đỉnh. |
| 41 | `\TrigDrawModel` | Đồ họa TikZ | `{<model-id>}[<keys>]` | Vẽ hình minh họa mô hình thực tế (đu quay Ferris với nan hoa hoặc tháp đo chiều cao). |
| 42 | `\TrigExportCoords` | Đồ họa TikZ | `{<id>}[<keys>]` | Xuất các điểm mốc tọa độ `\coordinate` để sử dụng linh hoạt trong `tikzpicture` ngoài. |

---

### 2.2. Bảng 2.2 — Lệnh Kernel & Dịch vụ Nền tảng `expl3` (Core Programmatic APIs)

| Lệnh `expl3` | Nhóm chức năng | Chữ ký tham số | Tóm tắt tác dụng & Mô tả kết quả |
|:---|:---|:---|:---|
| `\fasttrig_bigint_from_str:nN` | Số lớn BigInt | `{#1: str} {#2: \tl}` | Khởi tạo cấu trúc BigInt cơ số $10^4$ từ chuỗi ký tự số nguyên thập phân. |
| `\fasttrig_bigint_to_str:nN` | Số lớn BigInt | `{#1: bigint} {#2: \tl}` | Chuyển đổi đối tượng BigInt về chuỗi số nguyên thập phân chuẩn. |
| `\fasttrig_bigint_add:nnN` | Số lớn BigInt | `{#1: bi1} {#2: bi2} {#3: \tl}` | Phép cộng số nguyên lớn chính xác tuyệt đối không tràn số. |
| `\fasttrig_bigint_sub:nnN` | Số lớn BigInt | `{#1: bi1} {#2: bi2} {#3: \tl}` | Phép trừ số nguyên lớn chính xác tuyệt đối. |
| `\fasttrig_bigint_mul:nnN` | Số lớn BigInt | `{#1: bi1} {#2: bi2} {#3: \tl}` | Phép nhân số nguyên lớn chính xác tuyệt đối. |
| `\fasttrig_round_half_away:nnnN` | Số học | `{#1: fp} {#2: dec} {#3: dot\|comma} {#4: \tl}` | Làm tròn số thực quy chuẩn nửa-xa-không (Half-Away-From-Zero), loại bỏ $-0$. |
| `\fasttrig_rat_new:nnN` | Phân số Rat | `{#1: num} {#2: den} {#3: \tl}` | Tạo phân số tối giản $\{p\}\{q\}$ với mẫu $q > 0$ và $\gcd(\|p\|, q) = 1$. |
| `\fasttrig_rat_add:nnN` | Phân số Rat | `{#1: r1} {#2: r2} {#3: \tl}` | Phép cộng hai phân số tối giản. |
| `\fasttrig_rat_mul:nnN` | Phân số Rat | `{#1: r1} {#2: r2} {#3: \tl}` | Phép nhân hai phân số tối giản. |
| `\fasttrig_rat_to_tex:nN` | Phân số Rat | `{#1: rat} {#2: \tl}` | Xuất phân số ra mã LaTeX dạng `\frac{p}{q}` (rút gọn thành số nguyên nếu $q=1$). |
| `\fasttrig_ratpi_new_exact:nnN` | Góc RatPi | `{#1: p} {#2: q} {#3: \tl}` | Tạo góc lượng giác chính xác $\frac{p}{q}\pi$. |
| `\fasttrig_ratpi_normalize_principal:nN` | Góc RatPi | `{#1: ratpi} {#2: \tl}` | Quy đổi góc về khoảng góc chính đối xứng $(-\pi, \pi]$. |
| `\fasttrig_ratpi_normalize_pos:nN` | Góc RatPi | `{#1: ratpi} {#2: \tl}` | Quy đổi góc về vòng tròn dương $[0, 2\pi)$. |
| `\fasttrig_rad_new_qtwelve:nnnnnN` | Căn thức Radical | `{#1}{#2}{#3}{#4}{#5}{#6: \tl}` | Tạo số vô tỉ $a + b\sqrt{2} + c\sqrt{3} + d\sqrt{6}$ chia mẫu nguyên $e$. |
| `\fasttrig_rad_to_tex:nN` | Căn thức Radical | `{#1: radical} {#2: \tl}` | Chuyển đổi căn thức sang mã LaTeX định dạng xuất bản đã trục căn thức ở mẫu. |
| `\fasttrig_parse_angle:nnN` | Parser | `{#1: expr} {#2: unit} {#3: \tl}` | Phân tích cú pháp chuỗi góc bất kỳ sang cấu trúc góc `RatPi`. |
| `\fasttrig_parse_interval:nNNNNN` | Parser | `{#1: str} {#2: \bool} {#3: \tl} {#4: \tl} {#5: \bool}` | Phân tích cú pháp đoạn/khoảng $[a; b]$, $(a; b)$, $[a; b)$, $(a; b]$. |
| `\fasttrig_store_begin:nn` | Storage | `{#1: id} {#2: kind}` | Mở giao dịch khởi tạo đối tượng mới với định danh `#1` và loại `#2`. |
| `\fasttrig_store_put:nn` | Storage | `{#1: key} {#2: value}` | Đặt thuộc tính cho đối tượng đang trong giao dịch. |
| `\fasttrig_store_commit:` | Storage | (Không đối số) | Xác nhận giao dịch nguyên tử, ghi dữ liệu vào bảng lưu trữ toàn cục. |
| `\fasttrig_store_get_raw:nn` | Storage | `{#1: id} {#2: prop}` | Đọc thô giá trị thuộc tính (trả về chuỗi `na` nếu không tồn tại). |
| `\fasttrig_store_exists:nTF` | Storage | `{#1: id} {#2: true} {#3: false}` | Kiểm tra sự tồn tại của đối tượng trong cơ sở dữ liệu. |

---

### 2.3. Bảng 2.3 — Lệnh Driver Xuất bản & Đồ họa TikZ (Driver & Export Commands)

| Gói Driver | Lệnh / Môi trường | Đối tượng Payload đầu vào | Tóm tắt tác dụng & Mục đích |
|:---|:---|:---|:---|
| `fasttrig-table-driver` | `\TrigPrintValueTable` | (Không yêu cầu) | Bảng tra cứu giá trị lượng giác các góc đặc biệt hàng cột chuẩn SGK. |
| `fasttrig-table-driver` | `\TrigPrintSignTable` | `wave` | Bảng xét dấu và biến thiên hàm số tuần hoàn có tiệm cận và cực trị. |
| `fasttrig-table-driver` | `\TrigPrintTriangleReport` | `triangle` | Lời giải hình học giải tam giác đầy đủ và bảng tổng hợp 6 yếu tố cơ bản. |
| `fasttrig-table-driver` | `\TrigPrintSolutions` | `equation`, `roots` | Xuất họ nghiệm phương trình lượng giác định dạng toán học chuẩn. |
| `fasttrig-table-driver` | `\TrigExplainEq` | `equation`, `param-eq`, `inequality` | Diễn giải lời giải chi tiết theo các bước sư phạm kèm điều kiện loại nghiệm. |
| `fasttrig-table-driver` | `\TrigPrintDomainRoots` | `domain-roots` | Bảng kê chi tiết các nghiệm thuộc đoạn hữu hạn và tính tổng số học. |
| `fasttrig-table-driver` | `\TrigExplainAngle` | `angle`, `from-value`, `reduce`, `verify` | Lời giải chi tiết biến đổi cung lượng giác hoặc kiểm chứng hệ thức. |
| `fasttrig-table-driver` | `\TrigExplainExtrema` | `extrema`, `model` | Lời giải chi tiết tìm giá trị lớn nhất, nhỏ nhất hoặc bài toán thực tế. |
| `fasttrig-exam` | `\TrigBuildTrueFalse` | `equation`, `roots`, `triangle`, `extrema` | Sinh đối tượng câu hỏi trắc nghiệm Đúng/Sai 4 ý phân hóa 4 bậc chuẩn THPT. |
| `fasttrig-exam` | `\TrigPrintTrueFalseItems` | `true-false` | Định dạng in câu hỏi Đúng/Sai (học sinh, đáp án chấm, lời giải có mức độ). |
| `fasttrig-exam` | `\TrigFormatShortAnswer` | Bất kỳ `<id>.<prop>` số thực | Rút gọn số trả lời ngắn cho máy chấm OMR (làm tròn half-away-from-zero, tối đa 4 ký tự). |
| `fasttrig-tikz-driver` | `\TrigDrawBaseCircle` | (Tùy chọn cấu hình) | Vẽ khung đường tròn lượng giác nền tảng (trục, nhãn, góc phần tư, vạch chia). |
| `fasttrig-tikz-driver` | `\TrigDrawDirectedArc` | (Tùy chọn góc đầu - cuối) | Vẽ cung lượng giác có hướng, hỗ trợ đường xoắn ốc khi góc vượt quá $2\pi$. |
| `fasttrig-tikz-driver` | `\TrigDrawPoints` | `equation`, `roots` | Đánh dấu các điểm ngọn nghiệm trên đường tròn lượng giác kèm giải thuật chống đè chữ. |
| `fasttrig-tikz-driver` | `\TrigDrawAxisLine` | (Hàm và giá trị) | Vẽ đường dóng cắt ngang trục tọa độ cho các bài toán phương trình $\sin x = m, \cos x = m$. |
| `fasttrig-tikz-driver` | `\TrigDrawUnitCircle` | `equation`, `roots`, `inequality`, `angle` | Trình diễn vòng tròn lượng giác toàn năng, hỗ trợ Beamer trình chiếu từng bước. |
| `fasttrig-tikz-driver` | `\TrigDrawWave` | `wave` | Đồ thị hàm sóng điều hòa với hệ trục chia vạch tỉ lệ $\pi$ và đánh dấu nghiệm. |
| `fasttrig-tikz-driver` | `\TrigDrawTriangle` | `triangle` | Vẽ tam giác chuẩn hình học, đường cao trực giao, đường tròn ngoại tiếp. |
| `fasttrig-tikz-driver` | `\TrigDrawModel` | `model` | Vẽ mô hình bánh xe đu quay thực tế hoặc sơ đồ đo chiều cao tháp tam giác. |
| `fasttrig-tikz-driver` | `\TrigExportCoords` | `triangle`, `angle`, `equation`, `roots` | Xuất các tọa độ TikZ dạng `\coordinate` phục vụ tùy biến vẽ mở rộng. |


---

<a id="sec-3-syntax-keys"></a>
## 3. Hệ thống Tùy chọn Gói & Khóa Cấu hình (`l3keys` Schemas)

Hệ thống khóa cấu hình của `fasttrig` được quản lý đồng nhất thông qua công cụ `l3keys` của LaTeX3. Dưới đây là đặc tả chi tiết của toàn bộ các module khóa trong gói:

### 3.1. Nhóm Khóa Tính toán & Khảo sát Đại số Lượng giác

#### Module: `fasttrig / angle` (Lệnh `\TrigAngle`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `angle` | `str` (chuỗi số học/biểu thức góc) | *(Bắt buộc)* | Góc lượng giác đầu vào (ví dụ: `pi/3`, `-5*pi/6`, `120deg`, `45d30m`). Báo lỗi `missing-required-key` nếu bỏ trống. |
| `unit` | `str` (`auto` \| `rad` \| `deg`) | `auto` | Đơn vị của biểu thức góc. Khi là `deg`, tự động nhân với $\pi/180$ để chuyển đổi sang cấu trúc RatPi. |
| `principal-range` | `str` (`symmetric` \| `positive`) | `symmetric` | Miền góc chính: `symmetric` quy chuẩn về $(-\pi, \pi]$, `positive` quy chuẩn về $[0, 2\pi)$. |

#### Module: `fasttrig / convert` (Lệnh `\TrigConvert`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `id` | `str` (tên định danh) | *(Rỗng)* | Định danh đối tượng lưu trữ kết quả. Nếu cung cấp vị trí `{<id>}` mà đặt thêm `id=...` sẽ báo lỗi `conflicting-id`. |
| `angle` | `str` (chuỗi góc) | *(Bắt buộc)* | Góc cần chuyển đổi. |
| `to` | `str` (`rad` \| `deg` \| `dms`) | `rad` | Đơn vị mục tiêu cần chuyển đổi sang. |
| `print` | `bool` (`true` \| `false`) | `true` (nếu không có `id`) | Tự động xuất trực tiếp kết quả chuyển đổi ra luồng in tài liệu khi không chỉ định lưu trữ đối tượng. |

#### Module: `fasttrig / from-value` (Lệnh `\TrigFromValue`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `given` | `str` (`sin=...`, `cos=...`, `tan=...`, `cot=...`) | *(Bắt buộc)* | Giá trị lượng giác đã cho dưới dạng phân số `3/5` hoặc số thập phân `-0.6`. Giá trị $\|sin\|, \|cos\| \le 1$. |
| `quadrant` | `str` (`1`, `2`, `3`, `4`, `I`, `II`, `III`, `IV`) | *(Tùy chọn)* | Góc phần tư xác định dấu đại số của các giá trị còn lại. |
| `range` | `str` (chuỗi khoảng, ví dụ `(pi/2, pi)`) | *(Tùy chọn)* | Miền góc dùng để tự động suy luận góc phần tư khi không truyền khóa `quadrant`. |
| `var` | `str` (tên biến) | `a` | Ký hiệu biến góc sử dụng trong biểu thức tính phụ `eval`. |
| `eval` | `str` (biểu thức) | *(Rỗng)* | Biểu thức lượng giác cần tính kèm (ví dụ: `sin(2*a)`, `cos(2*a)`, `tan(2*a)`). Hỗ trợ tính chính xác dạng căn thức. |

#### Module: `fasttrig / reduce` (Lệnh `\TrigReduce`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `expr` | `str` (biểu thức lượng giác) | *(Bắt buộc)* | Biểu thức chứa các cung liên quan (hơn kém $k\pi$, $k\frac{\pi}{2}$, cung bù, cung phụ, cung đối). |
| `var` | `str` (tên biến) | `x` | Biến số lượng giác chính của biểu thức. |

#### Module: `fasttrig / identity` (Lệnh `\TrigIdentity`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `op` | `str` (`harmonic` \| `product-to-sum` \| `sum-to-product` \| `addition` \| `double-angle` \| `power-reduce`) | `harmonic` | Nhóm hằng đẳng thức áp dụng. Mặc định là biến đổi điều hòa $a\sin u + b\cos u = R\sin(u + \varphi)$. |
| `expr` | `str` (biểu thức) | *(Bắt buộc)* | Biểu thức vế lượng giác cần áp dụng hằng đẳng thức. |
| `target` | `str` (`sin` \| `cos`) | `sin` | Hàm mục tiêu cho phép biến đổi điều hòa. |

#### Module: `fasttrig / verify` (Lệnh `\TrigVerify`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `lhs` | `str` (biểu thức vế trái) | *(Bắt buộc)* | Vế trái của đẳng thức lượng giác cần kiểm chứng. |
| `rhs` | `str` (biểu thức vế phải) | *(Bắt buộc)* | Vế phải của đẳng thức lượng giác cần kiểm chứng. |
| `var` | `str` (tên biến) | `x` | Biến số kiểm chứng độc lập. |
| `context` | `str` (`general` \| `triangle`) | `general` | Ngữ cảnh kiểm chứng: `general` (trên $\mathbb{R}$ với 12 điểm ngẫu nhiên không đặc biệt), `triangle` (ba góc $A+B+C=\pi$ với 12 bộ tam giác). |

---

### 3.2. Nhóm Khóa Giải Hình học, Cực trị & Mô hình Thực tế

#### Module: `fasttrig / triangle` (Lệnh `\TrigTriangle`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `a`, `b`, `c` | `str` (độ dài cạnh $>0$) | *(Rỗng)* | Độ dài các cạnh tương ứng của tam giác. |
| `A`, `B`, `C` | `str` (góc, ví dụ `60deg`, `pi/3`) | *(Rỗng)* | Số đo các góc tương ứng (phải thuộc $(0, 180^\circ)$). |
| `right-at` | `str` (`A` \| `B` \| `C`) | *(Rỗng)* | Khai báo tam giác vuông tại đỉnh chỉ định (tương đương gán góc đó bằng $90^\circ$). |
| `branch` | `str` (`acute` \| `obtuse`) | `acute` | Nhánh chọn nghiệm cho trường hợp góc nhọn hoặc góc tù khi giải tam giác theo trường hợp cạnh-cạnh-góc (SSA). |
| `vertices` | `str` (danh sách 3 đỉnh) | `A,B,C` | Tên các đỉnh của tam giác. |

#### Module: `fasttrig / wave` (Lệnh `\TrigWave`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `expr` | `str` (dạng $A\text{func}(\omega x + \varphi) + d$) | *(Bắt buộc)* | Biểu thức hàm sóng. Hỗ trợ $\sin, \cos, \tan, \cot$. |
| `var` | `str` (tên biến) | `x` | Tên biến số độc lập. |

#### Module: `fasttrig / extrema` (Lệnh `\TrigExtrema`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `expr` | `str` (biểu thức lượng giác) | *(Bắt buộc)* | Biểu thức tìm GTLN/GTNN: dạng tuyến tính $a\sin x + b\cos x + c$, bậc hai $a\sin^2 x + b\sin x + c$, hoặc phân thức $\frac{a\sin x + b\cos x + c}{d\sin x + e\cos x + f}$. |
| `var` | `str` (tên biến) | `x` | Tên biến số. |
| `domain` | `str` (`R` hoặc đoạn `[a,b]`) | `R` | Miền khảo sát. Nếu là đoạn hữu hạn, tự động đánh giá biên và đỉnh parabol. |

#### Module: `fasttrig / model` (Lệnh `\TrigModel`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `type` | `str` (`ferris-wheel` \| `tower-height` \| `harmonic`) | `ferris-wheel` | Loại mô hình ứng dụng thực tế. |
| `radius` / `amplitude` | `fp` (bán kính / biên độ $>0$) | `0` | Bán kính đu quay $R$ hoặc biên độ dao động. |
| `center-height` / `shift`| `fp` (độ cao trục tâm) | `0` | Độ cao trục quay so với mặt đất ($h_c$). |
| `period` | `fp` (chu kỳ $T > 0$) | `1` | Thời gian quay hết một vòng (giây hoặc phút). |
| `phase` | `fp` (pha ban đầu) | `0` | Pha ban đầu của chuyển động. |
| `start-pos` | `str` (`bottom` \| `top`) | `bottom` | Vị trí xuất phát của cabin tại thời điểm $t=0$. |
| `target-height` / `target-val` | `fp` (độ cao mục tiêu) | *(Rỗng)* | Độ cao $h_0$ cần tìm thời điểm cabin đi qua lần đầu tiên hoặc các thời điểm trong 1 chu kỳ. |
| `base-dist` | `fp` (khoảng cách chân tháp $>0$) | `0` | Khoảng cách giữa hai điểm quan sát $d = AB$ trong mô hình đo chiều cao tháp. |
| `eye-height` | `fp` (chiều cao giác kế $\ge 0$) | `0` | Chiều cao của ống ngắm giác kế so với mặt đất. |
| `angle1`, `angle2` | `str` (góc nâng, ví dụ `30deg`, `45deg`) | *(Rỗng)* | Góc nâng $\alpha, \beta$ từ hai điểm ngắm đến đỉnh tháp ($\beta > \alpha$). |

---

### 3.3. Nhóm Khóa Bộ giải Phương trình, BPT & Họ nghiệm

#### Module: `fasttrig / equation` (Lệnh `\TrigSolveEq`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `expr` | `str` (phương trình `lhs = rhs`) | *(Bắt buộc)* | Hỗ trợ 6 lớp: cơ bản, thuần nhất $a\sin u + b\cos u = c$, bậc hai, phân thức hữu tỉ, tích tích số, và phương trình chứa $\tan/\cot$. |
| `var` | `str` (tên ẩn số) | `x` | Ký hiệu ẩn số cần giải. |
| `k-symbol` | `str` (ký hiệu số nguyên) | `k` | Ký hiệu tham số họ nghiệm nguyên ($k \in \mathbb{Z}$). |
| `unit` | `str` (`rad` \| `deg`) | `rad` | Đơn vị xuất biểu diễn nghiệm. |
| `auto-domain` | `bool` (`true` \| `false`) | `true` | Tự động thiết lập điều kiện xác định và đối soát loại trừ điểm ngọn nghiệm vi phạm mẫu/tiệm cận. |

#### Module: `fasttrig / param-eq` (Lệnh `\TrigParamEq`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `expr` | `str` (dạng $f(x) = m$) | *(Bắt buộc)* | Phương trình lượng giác chứa tham số $m$. |
| `param` | `str` (tên tham số) | `m` | Ký hiệu tham số. |
| `cond` | `str` (`has-solution` \| `no-solution` \| `roots-count=k`) | `has-solution` | Yêu cầu biện luận: có nghiệm, vô nghiệm hoặc có đúng $k$ nghiệm trên khoảng. |
| `interval` | `str` (`R` hoặc đoạn `[a,b]`) | `R` | Đoạn số thực xét nghiệm. Khi chỉ định `roots-count=k`, bắt buộc phải truyền khoảng hữu hạn. |

#### Module: `fasttrig / inequality` (Lệnh `\TrigSolveIneq`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `expr` | `str` (bất phương trình) | *(Bắt buộc)* | BPT lượng giác với các phép so sánh `>`, `<`, `>=`, `<=`. |
| `var` | `str` (ẩn số) | `x` | Ký hiệu ẩn số. |
| `k-symbol` | `str` (tham số nguyên) | `k` | Ký hiệu họ nghiệm chu kỳ tuần hoàn. |
| `unit` | `str` (`rad` \| `deg`) | `rad` | Đơn vị cung nghiệm. |

#### Module: `fasttrig / rootset` (Lệnh `\TrigRootSet` & `\TrigCombineRoots`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `families` | `str` (danh sách họ nghiệm) | *(Tùy chọn)* | Danh sách các họ nghiệm phân tách bằng dấu phẩy (ví dụ `pi/6 + k*pi, 5*pi/6 + k*pi`). |
| `source` | `str` (danh sách ID đối tượng) | *(Tùy chọn)* | Danh sách các đối tượng phương trình/tập nghiệm nguồn để gom họ nghiệm. |
| `var` | `str` (ẩn số) | `x` | Ký hiệu ẩn số. |
| `k-symbol` | `str` (tham số nguyên) | `k` | Ký hiệu tham số nguyên chu kỳ. |
| `prefer-pm` | `bool` (`true` \| `false`) | `false` (`RootSet`) / `true` (`CombineRoots`) | Ưu tiên gộp hai họ đối xứng thành dạng $\pm \alpha + k2\pi$. |

#### Module: `fasttrig / exclude-roots` (Lệnh `\TrigExcludeRoots`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `exclude` | `str` (danh sách họ hoặc PT điều kiện) | *(Bắt buộc)* | Danh sách các điểm ngọn cần loại trừ (ví dụ: `cos(x) = 0`, `pi/2 + k*pi`). |
| `into` | `str` (ID đối tượng đích) | *(Bắt buộc)* | Định danh lưu tập nghiệm sau khi đã khử các điểm ngọn vi phạm. |
| `prefer-pm` | `bool` (`true` \| `false`) | `true` | Ưu tiên gộp họ nghiệm còn lại dưới dạng $\pm$. |

#### Module: `fasttrig / filter-domain` (Lệnh `\TrigFilterDomain`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `interval` | `str` (khoảng/đoạn số thực) | *(Bắt buộc)* | Khoảng cần lọc nghiệm (ví dụ: `[0, 2*pi]`, `(-pi, pi)`, `[0, 10]`). |
| `into` | `str` (ID đối tượng đích) | *(Bắt buộc)* | Định danh lưu trữ đối tượng `domain-roots` chứa các nghiệm cụ thể và tổng nghiệm. |

---

### 3.4. Nhóm Khóa Truy xuất Payload, Sư phạm & Khảo thí

#### Module: `fasttrig / print` (Lệnh `\TrigPrint`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `id` | `str` (tên định danh) | *(Rỗng)* | Định danh đối tượng khi dùng cú pháp thuần khóa. |
| `fmt` | `str` (`auto` \| `raw` \| `dec` \| `exact` \| `rad` \| `deg` \| `dms`) | `auto` | Chế độ in: `auto`/`exact` (mã TeX tối giản), `raw` (dữ liệu thô), `dec` (làm tròn số thập phân), `rad`/`deg`/`dms` (đơn vị chuyên biệt). |
| `decimals` | `int` ($\ge 0$) | `4` | Số chữ số phần thập phân khi `fmt=dec`. |
| `decimal-mark` | `str` (`dot` \| `comma`) | `dot` | Dấu ngăn cách phần thập phân (chấm hoặc phẩy). |

#### Module: `fasttrig / get` (Lệnh `\TrigGet`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `into` | `macro` (tên biến token list) | *(Bắt buộc)* | Macro nhận giá trị thuộc tính. Tự động kiểm tra và ngăn chặn ghi đè vào 15 macro hệ thống LaTeX (`\def`, `\newcommand`, `\begin`,...). |

#### Module: `fasttrig / value-table` (Lệnh `\TrigPrintValueTable`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `angles` | `clist` (danh sách góc) | `0, pi/6, pi/4, pi/3, pi/2, 2*pi/3, 3*pi/4, 5*pi/6, pi` | Các cột góc cần hiển thị trong bảng. |
| `funcs` | `clist` (danh sách hàm) | `sin, cos, tan, cot` | Các hàng hàm số lượng giác hiển thị. |
| `show-deg` | `bool` (`true` \| `false`) | `true` | Hiển thị hàng số đo theo độ. |
| `show-rad` | `bool` (`true` \| `false`) | `true` | Hiển thị hàng số đo theo radian. |

#### Module: `fasttrig / sign-table` (Lệnh `\TrigPrintSignTable`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `range` | `clist` (2 giá trị đầu - cuối) | `0, 2*pi` | Đoạn khảo sát biến thiên của hàm sóng. |
| `show-extrema` | `bool` (`true` \| `false`) | `true` | Tự động bổ sung các điểm cực trị vào hàng $x$ của bảng biến thiên. |
| `show-asymptotes` | `bool` (`true` \| `false`) | `true` | Đánh dấu vạch song song ($||$) tại các điểm gián đoạn tiệm cận đứng của $\tan/\cot$. |

#### Module: `fasttrig / build-tf` (Lệnh `\TrigBuildTrueFalse`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `domain` | `str` (ID của `domain-roots`) | *(Rỗng)* | Đối tượng miền nghiệm kết hợp để sinh các câu hỏi mức độ Vận dụng / Vận dụng cao. |
| `seed` | `int` | `0` | Hạt giống sinh ngẫu nhiên giả lập quy định hoán vị Đúng/Sai giữa các ý a, b, c, d. |
| `into` | `str` (ID đối tượng đích) | *(Bắt buộc)* | Định danh đối tượng lưu trữ 4 ý trắc nghiệm `true-false`. |

#### Module: `fasttrig / print-tf` (Lệnh `\TrigPrintTrueFalseItems`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `mode` | `str` (`student` \| `key` \| `solution`) | `student` | Chế độ in: `student` (chỉ đề bài), `key` (in kèm Đúng/Sai), `solution` (lời giải chi tiết). |
| `layout` | `str` (`1col` \| `2col`) | `1col` | Bố cục hiển thị: 1 cột dọc hoặc chia 2 cột ngang. |
| `show-levels` | `bool` (`true` \| `false`) | `false` | Hiển thị nhãn mức độ tư duy `[NB]`, `[TH]`, `[VD]`, `[VDC]`. |

#### Module: `fasttrig / short-answer` (Lệnh `\TrigFormatShortAnswer`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `decimals` | `str` (`auto` \| `0` \| `1` \| `2` \| `3`) | `auto` | Số chữ số thập phân (mặc định tự động bỏ số 0 vô nghĩa). |
| `decimal-mark` | `str` (`comma` \| `dot`) | `comma` | Dấu phẩy hoặc dấu chấm theo quy chuẩn phiếu chấm trắc nghiệm. |
| `into` | `macro` | *(Rỗng)* | Macro lưu chuỗi kết quả (nếu không đặt sẽ in trực tiếp). Kiểm tra giới hạn $\le 4$ ký tự. |

---

### 3.5. Nhóm Khóa Trình điều khiển Đồ họa TikZ

#### Module: `fasttrig / tikz-set` (Lệnh `\TrigTheme`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `theme` | `str` (tên theme/preset) | `sgk-vietnam` | Theme mặc định toàn cục (`sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`). |
| `bg` | `str` (`auto` \| `none` \| tên màu) | `auto` | Màu nền mặc định cho các hình vẽ TikZ. |
| `dark-theme` | `bool` (`true` \| `false`) | `false` | Bật chế độ nền tối (đổi chữ thành sáng màu). |
| `radius` | `dim` (kích thước độ dài) | `2.5cm` | Bán kính mặc định toàn cục của vòng tròn lượng giác. |

#### Module: `fasttrig / tikz-unit-circle` (Lệnh `\TrigDrawUnitCircle`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `radius` | `dim` | `2.5cm` | Bán kính vòng tròn lượng giác trên hình vẽ. |
| `axes` | `bool` | `true` | Vẽ hệ trục tọa độ vuông góc qua tâm $O$. |
| `axis-labels` | `clist` (2 phần tử nhãn) | `\cos x, \sin x` | Nhãn cho trục hoành và trục tung. |
| `quadrants` | `bool` | `false` | Đánh dấu số La Mã 4 góc phần tư I, II, III, IV. |
| `tangent-axes` | `str` (`none` \| `tan` \| `cot` \| `both`) | `none` | Vẽ trục tiếp tuyến song song cho $\tan$ hoặc $\cot$. |
| `show-special-ticks`| `bool` | `false` | Vẽ các vạch chia nhỏ tại các góc đặc biệt bội số $30^\circ, 45^\circ$. |
| `show-projections` | `bool` | `false` | Vẽ các đường dóng nét đứt từ điểm ngọn vuông góc xuống hai trục $\cos$ và $\sin$. |
| `label-angles` | `str` (`auto` \| `deg` \| `none`) | `auto` | Ghi nhãn số đo góc tại các điểm biểu diễn. |
| `show-excluded` | `bool` | `true` | Vẽ dấu chéo đỏ $\times$ tại các điểm ngọn bị loại bởi điều kiện. |
| `connect-polygon` | `bool` | `false` | Nối các điểm ngọn nghiệm được nhận thành đa giác khép kín. |
| `show-arc` | `str` (`auto` \| `true` \| `false`) | `auto` | Vẽ cung góc quay định hướng từ tia gốc $Ox$ đến điểm ngọn. |
| `step` | `str` (`all` \| `beamer`) | `all` | Hỗ trợ trình chiếu Beamer: hiển thị toàn bộ hoặc tuần tự qua các lệnh `\only<...>`. |
| `theme` | `str` | *(Kế thừa)* | Theme màu cục bộ cho riêng hình vẽ này. |
| `context` | `str` (`auto` \| `standalone` \| `inline`) | `auto` | Ngữ cảnh bao bọc môi trường `tikzpicture`. |

#### Module: `fasttrig / tikz-draw-wave` (Lệnh `\TrigDrawWave`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `range` | `clist` (2 giá trị) | `-pi, 2*pi` | Khoảng tọa độ trục hoành cần vẽ đồ thị sóng. |
| `x-tick` | `str` (góc chia vạch) | `pi/2` | Bước nhảy chia vạch trên trục hoành có nhãn $\pi$. |
| `width` | `dim` | `9cm` | Chiều rộng tổng thể của hình vẽ đồ thị. |
| `height` | `dim` | `4.5cm` | Chiều cao tổng thể của hình vẽ đồ thị. |
| `intersect` | `str` (giá trị $m$) | *(Rỗng)* | Vẽ đường thẳng ngang $y=m$ cắt đồ thị và tự động hạ đường dóng xuống trục $Ox$. |
| `shade-ineq` | `str` | *(Rỗng)* | Tô miền giải bất phương trình tương ứng trên đồ thị. |
| `show-roots` | `bool` | `true` | Đánh dấu các giao điểm của đồ thị với trục hoành. |
| `show-asymptotes`| `bool` | `true` | Vẽ đường tiệm cận đứng nét đứt cho hàm $\tan/\cot$. |

#### Module: `fasttrig / tikz-draw-triangle` (Lệnh `\TrigDrawTriangle`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `width` | `dim` | `6cm` | Chiều dài cạnh đáy $BC$ trên hình vẽ. |
| `show-sides` | `bool` | `true` | Ghi nhãn độ dài các cạnh $a, b, c$. |
| `show-angles` | `bool` | `true` | Ghi nhãn số đo các góc tại đỉnh. |
| `show-altitude` | `str` (`none` \| `A` \| `B` \| `C`) | `none` | Vẽ đường cao hạ từ đỉnh tương ứng và ký hiệu góc vuông. |
| `show-circumcircle`| `bool` | `false` | Vẽ đường tròn ngoại tiếp tam giác. |

#### Module: `fasttrig / tikz-draw-model` (Lệnh `\TrigDrawModel`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `width` | `dim` | `8cm` | Kích thước ngang khung hình minh họa mô hình thực tế. |
| `show-annotations`| `bool` | `true` | Hiển thị các kích thước đo đạc (bán kính $R$, chiều cao $h$, khoảng cách $d$). |
| `show-target` | `bool` | `true` | Đánh dấu vị trí cabin đạt độ cao mục tiêu hoặc đỉnh tháp. |

#### Module: `fasttrig / tikz-export-coords` (Lệnh `\TrigExportCoords`)
| Khóa (Key) | Kiểu & Giá trị chấp nhận | Giá trị mặc định | Hành vi thực thi & Ràng buộc kỹ thuật |
|:---|:---|:---|:---|
| `prefix` | `str` (tiền tố tọa độ) | `m` | Tiền tố đặt trước tên điểm (ví dụ: `\coordinate (mA) ...`, `\coordinate (mP1) ...`). |
| `radius` | `dim` | `2.5cm` | Bán kính áp dụng khi tính toán tọa độ điểm trên đường tròn. |
| `width` | `dim` | `6cm` | Chiều rộng chuẩn áp dụng khi xuất tọa độ tam giác. |


---

<a id="sec-4-commands"></a>
## 4. Đặc tả Chi tiết Từng Lệnh & Môi trường (Detailed Command & Environment Specifications)

Mục này cung cấp phiếu đặc tả kỹ thuật chi tiết (Specification Card) cho toàn bộ 42 macro công khai thuộc hệ sinh thái `fasttrig`. Mỗi thẻ bao gồm: Cú pháp và kiểu tham số chuẩn `ltcmd`, bảng giải nghĩa tham số và khóa cục bộ, hành vi thực thi, tác dụng phụ và cấu trúc Payload phát sinh, cùng ví dụ tối thiểu chạy được (MWE) đi kèm chú thích tiếng Việt.

---

### 4.1. Phân hệ Góc Lượng giác & Biến đổi Cơ sở

#### 4.1.1. `\TrigAngle`
* **Cú pháp:** `\TrigAngle{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}` — Nhận 1 đối số bắt buộc (hoặc tùy chọn rỗng nếu truyền qua khóa `id`) và 1 đối số tùy chọn chứa danh sách cặp `key=val`.
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh đối tượng trong kho lưu trữ `fasttrig-store`. |
  | `deg` | `real / int` | Trống | Số đo góc theo độ lục phân ($^\circ$). |
  | `rad` | `string` | Trống | Số đo góc theo radian (chấp nhận biểu thức hữu tỉ nhân $\pi$ dạng `p/q*pi`). |
  | `exact` | `boolean` | `true` | Bật/tắt chế độ tính toán giải tích chính xác dựa trên bảng góc đặc biệt chuẩn. |
  | `quadrant` | `1 \| 2 \| 3 \| 4` | Tự động | Gán cưỡng bức góc phần tư cho biểu diễn hình học. |
* **Hành vi & Payload:** Khởi tạo đối tượng góc lượng giác dạng đối tượng `angle`. Chuẩn hóa góc về chu kỳ $[0, 2\pi)$ hoặc $(-\pi, \pi]$, suy diễn góc phần tư hình học, tính toán 4 giá trị lượng giác ($\sin, \cos, \tan, \cot$) ở cả dạng số thực dấu phẩy động và chuỗi hiển thị toán học giải tích chính xác.
  * Các trường Payload ghi nhận: `deg_val`, `rad_val`, `deg_display`, `rad_display`, `quadrant_val`, `sin_val`, `cos_val`, `tan_val`, `cot_val`, `sin_display`, `cos_display`, `tan_display`, `cot_display`.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\begin{document}
% Khởi tạo góc 150 độ với mã alpha
\TrigAngle{alpha}[deg=150]

Giá trị chính xác: $\sin 150^\circ = \TrigPrint{alpha.sin}$ và $\cos 150^\circ = \TrigPrint{alpha.cos}$.
Góc phần tư: \TrigVal{alpha.quadrant}.
\end{document}
```

---

#### 4.1.2. `\TrigFromValue`
* **Cú pháp:** `\TrigFromValue{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Mã định danh đối tượng lưu trữ kết quả. |
  | `func` | `sin \| cos \| tan \| cot` | `sin` | Hàm lượng giác đã biết giá trị. |
  | `val` | `fp / string` | `0` | Giá trị lượng giác đã biết (dạng số thực hoặc phân số vô căn `1/2`, `-\sqrt{3}/2`). |
  | `quadrant` | `1 \| 2 \| 3 \| 4` | `1` | Góc phần tư giả định để triệt tiêu tính đa trị dấu của căn thức. |
  | `exact` | `boolean` | `true` | Yêu cầu suy diễn dạng biểu diễn đại số giải tích chính xác. |
* **Hành vi & Payload:** Áp dụng các hằng đẳng thức lượng giác cơ bản ($\sin^2 x + \cos^2 x = 1$, $1+\tan^2 x = 1/\cos^2 x$, $\tan x \cdot \cot x = 1$) kết hợp quy tắc dấu của góc phần tư `quadrant` để suy ra trọn bộ 3 giá trị lượng giác còn lại và góc lượng giác cơ sở.
  * Schema: `from-value`. Các trường: `given_func`, `given_val`, `quadrant_val`, `sin_val`, `cos_val`, `tan_val`, `cot_val`, `sin_display`, `cos_display`, `tan_display`, `cot_display`.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\begin{document}
% Cho biết cos(x) = -3/5 với x nằm trong góc phần tư II
\TrigFromValue{my_angle}[func=cos, val=-3/5, quadrant=2]

Kết quả: $\sin x = \TrigPrint{my_angle.sin}$, $\tan x = \TrigPrint{my_angle.tan}$.
\end{document}
```

---

#### 4.1.3. `\TrigReduce`
* **Cú pháp:** `\TrigReduce{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh đối tượng lưu trữ kết quả rút gọn. |
  | `angle` | `string` | Trống | Biểu thức góc lượng giác đầu vào (độ hoặc radian). |
  | `period` | `2pi \| pi \| 360 \| 180` | `2pi` | Chu kỳ lượng giác sử dụng làm mốc hạ chu kỳ. |
  | `target` | `first-quadrant \| acute \| standard` | `first-quadrant` | Mục tiêu góc quy đổi (về góc phần tư I, góc nhọn $[0, \pi/2]$ hoặc dạng chuẩn). |
* **Hành vi & Payload:** Khử bội nguyên của chu kỳ $k \cdot 2\pi$ hoặc $k \cdot \pi$, áp dụng công thức cung hơn kém, phụ, bù, đối để đưa góc lượng giác lớn bất kỳ về góc nhọn tương đương kèm hệ số dấu.
  * Schema: `reduce`. Các trường: `raw_angle`, `k_val`, `remainder_deg`, `remainder_rad`, `reduced_angle_display`, `sign_factor`, `steps_display`.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\begin{document}
% Thu gọn góc 750 độ về góc nhọn tương đương
\TrigReduce{red1}[angle=750, period=360, target=first-quadrant]

Góc $750^\circ = \TrigPrint{red1.reduced_angle} + \TrigPrint{red1.k} \cdot 360^\circ$.
\end{document}
```

---

#### 4.1.4. `\TrigConvert`
* **Cú pháp:** `\TrigConvert{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh đối tượng lưu trữ. |
  | `from` | `deg \| rad \| grad` | `deg` | Đơn vị đo góc ban đầu. |
  | `to` | `deg \| rad \| grad` | `rad` | Đơn vị đo góc đích chuyển đổi. |
  | `val` | `fp / string` | `0` | Giá trị góc bằng số hoặc chuỗi đại số kèm bội $\pi$. |
  | `exact` | `boolean` | `true` | Giữ nguyên phân số chứa mẫu số nguyên tối giản và $\pi$. |
* **Hành vi & Payload:** Thực thi phép đổi thang đo góc chuẩn $D/180 = R/\pi = G/200$, rút gọn phân số hữu tỉ tối giản khi `exact=true` hoặc xấp xỉ dấu phẩy động 6 chữ số khi `exact=false`.
  * Schema: `convert`. Các trường: `input_val`, `input_unit`, `output_val`, `output_unit`, `output_display`, `ratio_factor`.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\begin{document}
% Đổi 45 độ sang radian ở dạng phân số có chứa pi
\TrigConvert{c1}[from=deg, to=rad, val=45, exact=true]

$45^\circ = \TrigPrint{c1.output}$ (rad).
\end{document}
```

---

#### 4.1.5. `\TrigIdentity`
* **Cú pháp:** `\TrigIdentity{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh đối tượng lưu trữ công thức biến đổi. |
  | `type` | `sum-to-product \| product-to-sum \| double-angle \| half-angle` | `sum-to-product` | Nhóm hằng đẳng thức biến đổi lượng giác mục tiêu. |
  | `arg1` | `string` | Trống | Tham số góc thứ nhất (ví dụ: `a`, `x`, `2x`). |
  | `arg2` | `string` | Trống | Tham số góc thứ hai (dành cho công thức cộng hoặc tích). |
  | `func` | `sin \| cos \| tan` | `sin` | Hàm lượng giác chủ đạo trong phép triển khai. |
* **Hành vi & Payload:** Triển khai các công thức biến đổi lượng giác SGK: tích thành tổng, tổng thành tích, góc nhân đôi, hạ bậc, góc nhân ba, biểu diễn qua $t = \tan(x/2)$.
  * Schema: `identity`. Các trường: `identity_type`, `lhs_display`, `rhs_display`, `expanded_form`, `compact_form`.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\begin{document}
% Khai triển công thức tích thành tổng của cos(3x)cos(x)
\TrigIdentity{id1}[type=product-to-sum, func=cos, arg1=3x, arg2=x]

Biến đổi: $\TrigPrint{id1.lhs} = \TrigPrint{id1.rhs}$.
\end{document}
```

---

#### 4.1.6. `\TrigVerify`
* **Cú pháp:** `\TrigVerify{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh lưu trữ kết quả kiểm định đẳng thức. |
  | `lhs` | `string` | Trống | Biểu thức vế trái đẳng thức. |
  | `rhs` | `string` | Trống | Biểu thức vế phải đẳng thức. |
  | `samples` | `int` | `10` | Số điểm ngẫu nhiên trên tập xác định dùng để kiểm chứng sai số số học. |
  | `tolerance`| `fp` | `1e-8` | Ngưỡng sai số tuyệt đối tối đa giữa hai vế. |
* **Hành vi & Payload:** Đánh giá số học ngẫu nhiên phân tán qua $N$ điểm hợp lệ (không chứa điểm kỳ dị mẫu số) để kết luận đẳng thức đúng hay sai về mặt giải tích, trích xuất sai số tuyệt đối lớn nhất phát hiện được.
  * Schema: `verify`. Các trường: `is_valid_bool`, `max_residual`, `tested_points_count`, `verdict_display`, `counter_example`.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\begin{document}
% Kiểm tra đẳng thức sin(2x) = 2sin(x)cos(x)
\TrigVerify{v1}[lhs={sin(2*x)}, rhs={2*sin(x)*cos(x)}, samples=8]

Kết luận kiểm tra: \TrigPrint{v1.verdict} (Sai số tối đa: $\TrigVal{v1.max_residual}$).
\end{document}
```

---

### 4.2. Phân hệ Hình học Tam giác, Sóng điều hòa, Cực trị & Mô hình thực tế

#### 4.2.1. `\TrigTriangle`
* **Cú pháp:** `\TrigTriangle{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh tam giác. |
  | `a`, `b`, `c` | `fp / string` | Trống | Độ dài các cạnh đối diện đỉnh $A, B, C$. |
  | `A`, `B`, `C` | `fp / string` | Trống | Số đo các góc tại đỉnh $A, B, C$ (độ lục phân). |
  | `unit` | `string` | `cm` | Đơn vị đo chiều dài cạnh dùng trong báo cáo. |
* **Hành vi & Payload:** Tự động phát hiện trường hợp giải tam giác ($SSS, SAS, ASA, AAS, SSA$). Áp dụng định lý côsin và định lý sin để tính toán toàn bộ cạnh, góc, diện tích $S$ (Heron), bán kính đường tròn ngoại tiếp $R$, nội tiếp $r$, độ dài 3 đường cao ($h_a, h_b, h_c$), trung tuyến ($m_a, m_b, m_c$) và phân giác trong ($l_a, l_b, l_c$). Trong trường hợp $SSA$ nhập nhằng (2 nghiệm), giải cả hai trường hợp hoặc ném cảnh báo `ambiguous-ssa-triangle`.
  * Schema: `triangle`. Các trường: `a_val`, `b_val`, `c_val`, `A_val`, `B_val`, `C_val`, `area_val`, `R_val`, `r_val`, `ha_val`, `hb_val`, `hc_val`, `ma_val`, `mb_val`, `mc_val`, `A_display`, `B_display`, `C_display`, `area_display`.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\begin{document}
% Giải tam giác khi biết a=5, b=7, C=60 độ
\TrigTriangle{ABC}[a=5, b=7, C=60]

Cạnh c: $c \approx \TrigPrint{ABC.c}$, Diện tích: $S = \TrigPrint{ABC.area}$ cm$^2$.
Bán kính đường tròn ngoại tiếp: $R = \TrigPrint{ABC.R}$ cm.
\end{document}
```

---

#### 4.2.2. `\TrigWave`
* **Cú pháp:** `\TrigWave{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh sóng/dao động điều hòa. |
  | `func` | `sin \| cos` | `cos` | Hàm dạng sóng chuẩn. |
  | `A` | `fp / string` | `1` | Biên độ dao động $A$ ($A > 0$). |
  | `omega`| `fp / string` | `1` | Tần số góc $\omega$ ($\omega > 0$). |
  | `phi` | `fp / string` | `0` | Pha ban đầu $\varphi$ (tính theo radian). |
  | `C` | `fp / string` | `0` | Độ dời trục hoành/đường cơ sở cân bằng $y = C$. |
* **Hành vi & Payload:** Khảo sát hàm dao động dạng $y = A \cos(\omega t + \varphi) + C$ hoặc $y = A \sin(\omega t + \varphi) + C$. Tính toán chu kỳ $T = 2\pi/\omega$, tần số $f = 1/T$, tập giá trị $y \in [C-A, C+A]$, các thời điểm qua vị trí cân bằng, vị trí cực đại, cực tiểu đầu tiên ($t \ge 0$).
  * Schema: `wave`. Các trường: `A_val`, `omega_val`, `phi_val`, `C_val`, `period_val`, `freq_val`, `min_y`, `max_y`, `first_peak_t`, `first_trough_t`, `first_zero_t`, `analytic_display`.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\begin{document}
% Khảo sát phương trình dao động x = 4 cos(2*pi*t - pi/3)
\TrigWave{w1}[func=cos, A=4, omega={2*pi}, phi={-pi/3}]

Chu kỳ: $T = \TrigPrint{w1.period}$ s, Tập giá trị: $[\TrigPrint{w1.min_y}, \TrigPrint{w1.max_y}]$.
\end{document}
```

---

#### 4.2.3. `\TrigExtrema`
* **Cú pháp:** `\TrigExtrema{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh bài toán cực trị. |
  | `expr` | `string` | Trống | Biểu thức hàm số lượng giác cần tìm GTLN, GTNN. |
  | `var` | `token` | `x` | Tên biến số lượng giác. |
  | `domain` | `interval` | `[0, 2pi]` | Đoạn khảo sát đóng dạng $[a, b]$. |
  | `method` | `algebraic \| derivative \| numerical` | `algebraic` | Phương pháp tìm cực trị (đại số/hạ bậc/đạo hàm/lưới số). |
* **Hành vi & Payload:** Tìm giá trị lớn nhất (GTLN, Max) và giá trị nhỏ nhất (GTNN, Min) của hàm lượng giác, chỉ ra chính xác các giá trị của biến số $x$ tại đó hàm số đạt cực trị.
  * Schema: `extrema`. Các trường: `min_val`, `max_val`, `min_display`, `max_display`, `min_points_list`, `max_points_list`, `domain_str`.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\begin{document}
% Tìm GTLN, GTNN của y = 3 sin(x) + 4 cos(x) trên [0, 2pi]
\TrigExtrema{ex1}[expr={3*sin(x) + 4*cos(x)}, domain={[0, 2*pi]}]

$\max y = \TrigPrint{ex1.max}$, đạt được tại $x \approx \TrigPrint{ex1.max_points}$.
$\min y = \TrigPrint{ex1.min}$, đạt được tại $x \approx \TrigPrint{ex1.min_points}$.
\end{document}
```

---

#### 4.2.4. `\TrigModel`
* **Cú pháp:** `\TrigModel{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh mô hình thực tế. |
  | `type` | `tide \| ferris-wheel \| temperature` | `tide` | Kịch bản toán học mô hình hóa (thủy triều/vòng quay đu quay/nhiệt độ ngày đêm). |
  | `min` | `fp / string` | Trống | Mức tối thiểu ghi nhận trong chu kỳ thực tế. |
  | `max` | `fp / string` | Trống | Mức tối đa ghi nhận trong chu kỳ thực tế. |
  | `period` | `fp / string` | `12` | Chu kỳ dao động lặp lại (ví dụ 12 giờ cho thủy triều, 24 giờ cho nhiệt độ). |
  | `peak-time`| `fp / string` | `0` | Thời điểm đầu tiên đạt đỉnh cực đại. |
* **Hành vi & Payload:** Khớp tự động hàm số lượng giác dạng $y = A \cos(\omega(t - t_0)) + C$ từ các thông số thực địa: $A = (Max - Min)/2$, $C = (Max + Min)/2$, $\omega = 2\pi/T$. Thiết lập phương trình để giải các truy vấn thời gian thực tế.
  * Schema: `model`. Các trường: `A_val`, `C_val`, `omega_val`, `t0_val`, `model_formula_display`, `min_val`, `max_val`, `period_val`.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\begin{document}
% Mô hình hóa mực nước thủy triều dao động từ 2m đến 6m, chu kỳ 12h, đạt cực đại lúc 3h
\TrigModel{tide1}[type=tide, min=2, max=6, period=12, peak-time=3]

Công thức độ cao thủy triều theo giờ $t$:
$$ h(t) = \TrigPrint{tide1.formula} $$
\end{document}
```

---

### 4.3. Phân hệ Phương trình, Biện luận Tham số & Bất phương trình

#### 4.3.1. `\TrigSolveEq`
* **Cú pháp:** `\TrigSolveEq{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh phương trình lưu trữ tập nghiệm. |
  | `type` | `basic \| linear \| quadratic \| homogeneous` | `basic` | Dạng toán phương trình lượng giác. |
  | `func` | `sin \| cos \| tan \| cot` | `sin` | Hàm cơ bản áp dụng (đối với phương trình cơ bản). |
  | `val` | `fp / string` | `0` | Vế phải phương trình cơ bản $f(x) = m$. |
  | `expr` | `string` | Trống | Toàn bộ chuỗi biểu thức phương trình đại số (đối với phương trình tổng quát). |
  | `var` | `token` | `x` | Ẩn số phương trình. |
  | `domain` | `interval` | Trống | Khoảng/đoạn giới hạn nghiệm cần lọc (nếu có). |
* **Hành vi & Payload:** Giải phương trình lượng giác SGK: nhận diện họ nghiệm tổng quát dạng $\alpha + k \cdot 2\pi$ hoặc $\beta + k \cdot \pi$ ($k \in \mathbb{Z}$). Nếu cung cấp `domain`, tự động giải bất phương trình kẹp nghiệm nguyên $k$ để trích xuất danh sách nghiệm tường minh.
  * Schema: `equation`. Các trường: `eq_type`, `solutions_family_display`, `solutions_count_in_domain`, `roots_list`, `k_ranges_display`.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\begin{document}
% Giải phương trình sin(x) = 1/2 trên đoạn [0, 2pi]
\TrigSolveEq{eq1}[type=basic, func=sin, val=1/2, domain={[0, 2*pi]}]

Nghiệm tổng quát: $\TrigPrint{eq1.solutions_family}$.
Số nghiệm trên $[0, 2\pi]$: \TrigVal{eq1.solutions_count} nghiệm.
\end{document}
```

---

#### 4.3.2. `\TrigParamEq`
* **Cú pháp:** `\TrigParamEq{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh lưu bài toán biện luận. |
  | `type` | `linear-combo \| quadratic` | `linear-combo` | Dạng phương trình $a \sin x + b \cos x = c(m)$ hoặc $a f^2(x) + b f(x) + c(m) = 0$. |
  | `a`, `b` | `fp / string` | `1` | Hệ số của $\sin x$ và $\cos x$. |
  | `m-expr` | `string` | `m` | Biểu thức tham số $m$ ở vế tự do. |
  | `condition` | `has-solution \| no-solution` | `has-solution` | Yêu cầu biện luận (có nghiệm, vô nghiệm, nghiệm thuộc khoảng). |
* **Hành vi & Payload:** Thiết lập điều kiện có nghiệm cho phương trình bậc nhất đối với $\sin$ và $\cos$ ($a^2 + b^2 \ge c^2$) hoặc dùng điều kiện miền giá trị của ẩn phụ $t \in [-1, 1]$ đối với phương trình bậc hai quy về lượng giác, giải ra khoảng giá trị của tham số $m$.
  * Schema: `param-eq`. Các trường: `param_condition_display`, `m_domain_min`, `m_domain_max`, `steps_display`.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\begin{document}
% Biện luận để phương trình 3 sin(x) + 4 cos(x) = m có nghiệm
\TrigParamEq{peq1}[type=linear-combo, a=3, b=4, m-expr=m, condition=has-solution]

Điều kiện để phương trình có nghiệm: $\TrigPrint{peq1.condition}$.
\end{document}
```

---

#### 4.3.3. `\TrigSolveIneq`
* **Cú pháp:** `\TrigSolveIneq{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh lưu trữ nghiệm bất phương trình. |
  | `func` | `sin \| cos \| tan \| cot` | `sin` | Hàm lượng giác cơ bản trong BPT. |
  | `op` | `< \| <= \| > \| >=` | `>=` | Dấu bất đẳng thức. |
  | `val` | `fp / string` | `0` | Vế số hữu tỉ hoặc giá trị đặc biệt $m$. |
  | `period` | `2pi \| pi` | `2pi` | Chu kỳ tuần hoàn cơ sở. |
* **Hành vi & Payload:** Biểu diễn hình học trên đường tròn lượng giác, xác định cung nghiệm hợp lệ và ghép chu kỳ $k \cdot 2\pi$ hoặc $k \cdot \pi$ để tạo tập nghiệm tổng quát dạng hợp các khoảng mở hoặc đóng.
  * Schema: `ineq`. Các trường: `ineq_display`, `solution_interval_display`, `arc_start_display`, `arc_end_display`.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\begin{document}
% Giải bất phương trình sin(x) >= 1/2
\TrigSolveIneq{ineq1}[func=sin, op=>=, val=1/2]

Tập nghiệm: $\TrigPrint{ineq1.solution_interval}$.
\end{document}
```

---

### 4.4. Phân hệ Họ nghiệm, Hợp nghiệm, Loại nghiệm & Lọc miền

#### 4.4.1. `\TrigRootSet`
* **Cú pháp:** `\TrigRootSet{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh đối tượng tập họ nghiệm. |
  | `base` | `fp / string` | `0` | Điểm góc cơ sở $\alpha$ (độ hoặc biểu thức radian). |
  | `step` | `fp / string` | `2*pi` | Bước nhảy chu kỳ $\Delta$ (ví dụ: `pi`, `pi/2`, `2*pi/3`). |
  | `unit` | `rad \| deg` | `rad` | Đơn vị tính của góc cơ sở và bước nhảy. |
* **Hành vi & Payload:** Tạo lập đối tượng họ nghiệm chuẩn tắc $x = \alpha + k \Delta$ ($k \in \mathbb{Z}$). Phân tích số điểm biểu diễn rời rạc tương ứng trên đường tròn lượng giác ($N = 2\pi / \Delta$).
  * Schema: `roots`. Các trường: `base_rad`, `step_rad`, `points_count_on_circle`, `formula_display`.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\begin{document}
% Tạo họ nghiệm x = pi/6 + k*pi
\TrigRootSet{rs1}[base={pi/6}, step=pi, unit=rad]

Biểu diễn họ nghiệm: $x = \TrigPrint{rs1.formula}$ (gồm \TrigVal{rs1.points_count} điểm trên đường tròn).
\end{document}
```

---

#### 4.4.2. `\TrigCombineRoots`
* **Cú pháp:** `\TrigCombineRoots{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh tập họ nghiệm kết hợp sau khi gộp. |
  | `sources` | `comma-separated ids` | Trống | Danh sách các họ nghiệm gốc cần gộp (ví dụ: `rs1, rs2`). |
  | `auto-simplify`| `boolean` | `true` | Tự động thuật toán tìm chu kỳ con chung ngắn nhất để gộp họ nghiệm. |
* **Hành vi & Payload:** Hợp các tập điểm biểu diễn trên đường tròn lượng giác. Thuật toán quét khoảng cách góc đều giữa các điểm biểu diễn kế tiếp; nếu khoảng cách đồng đều nhau, tự động gộp nhiều họ rời rạc thành một họ duy nhất có bước nhảy nhỏ hơn.
  * Schema: `roots`. Các trường: `combined_formula_display`, `merged_count`, `points_count_on_circle`.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\begin{document}
% Gộp hai họ nghiệm x = pi/4 + k*pi và x = 3pi/4 + k*pi
\TrigRootSet{s1}[base={pi/4}, step=pi]
\TrigRootSet{s2}[base={3*pi/4}, step=pi]
\TrigCombineRoots{s_all}[sources={s1, s2}]

Họ nghiệm sau khi gộp: $x = \TrigPrint{s_all.formula}$.
\end{document}
```

---

#### 4.4.3. `\TrigExcludeRoots`
* **Cú pháp:** `\TrigExcludeRoots{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh lưu trữ họ nghiệm sau khi đã loại trừ điều kiện. |
  | `source` | `token` | Trống | Định danh họ nghiệm ban đầu thu được từ phương trình. |
  | `conditions`| `comma-separated ids` | Trống | Danh sách các họ nghiệm biểu diễn điều kiện xác định cần loại bỏ (mẫu số khác 0). |
* **Hành vi & Payload:** Thực hiện phép trừ tập hợp trên đường tròn lượng giác: $S_{final} = S_{source} \setminus S_{conditions}$. Loại bỏ các điểm trùng nhau về mặt hình học sai số $< 10^{-6}$, sau đó tái tạo lại họ nghiệm hợp lệ còn lại.
  * Schema: `roots`. Các trường: `retained_formula_display`, `excluded_points_count`, `points_count_on_circle`.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\begin{document}
% Nghiệm x = k*pi/2, điều kiện xác định cos(x) != 0 loại đi x = pi/2 + k*pi
\TrigRootSet{r_raw}[base=0, step={pi/2}]
\TrigRootSet{r_cond}[base={pi/2}, step=pi]
\TrigExcludeRoots{r_clean}[source=r_raw, conditions={r_cond}]

Nghiệm thỏa mãn ĐKXĐ: $x = \TrigPrint{r_clean.formula}$.
\end{document}
```

---

#### 4.4.4. `\TrigFilterDomain`
* **Cú pháp:** `\TrigFilterDomain{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh đối tượng lưu trữ danh sách nghiệm cụ thể. |
  | `source` | `token` | Trống | Định danh họ nghiệm gốc cần trích xuất nghiệm rời rạc. |
  | `domain` | `interval` | `[0, 2pi]` | Đoạn số học $[a, b]$ hoặc $(a, b)$ cần kẹp nghiệm. |
  | `sort` | `asc \| desc \| none` | `asc` | Thứ tự sắp xếp các nghiệm tìm được trong danh sách. |
* **Hành vi & Payload:** Giải bất đẳng thức $a \le \alpha + k \Delta \le b$ để tìm toàn bộ số nguyên $k \in [\lceil(a-\alpha)/\Delta\rceil, \lfloor(b-\alpha)/\Delta\rfloor]$. Tính chính xác tọa độ và giá trị giải tích của từng nghiệm, ghi vào danh sách `clist`.
  * Schema: `domain-roots`. Các trường: `count_val`, `roots_list_display`, `roots_clist`, `k_min`, `k_max`.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\begin{document}
% Lọc họ nghiệm x = pi/6 + k*pi trên đoạn [0, 3pi]
\TrigRootSet{rs_ex}[base={pi/6}, step=pi]
\TrigFilterDomain{froots}[source=rs_ex, domain={[0, 3*pi]}]

Các nghiệm cụ thể thuộc $[0, 3\pi]$ là: $\TrigPrint{froots.roots_list}$ (Tổng cộng: \TrigVal{froots.count} nghiệm).
\end{document}
```


---

### 4.5. Phân hệ Truy xuất Dữ liệu & Đọc Payload

#### 4.5.1. `\TrigVal`
* **Cú pháp:** `\TrigVal{<id>.<property>}`
* **Kiểu đối số:** `{m}` — Macro có tính chất **khai triển hoàn toàn (Fully Expandable - x-type / f-type)**, được định nghĩa bằng `\NewExpandableDocumentCommand`.
* **Tham số & Khóa cục bộ:**
  | Tham số | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `#1` | `<id>.<prop>` | Bắt buộc | Chuỗi ghép định danh đối tượng và tên thuộc tính ngăn cách bởi dấu chấm `.`. |
* **Hành vi & Payload:** Trả về trực tiếp giá trị thô dạng số thực thuần túy (`fp`) hoặc chuỗi không định dạng mà không gây ra bất kỳ tác dụng phụ (side-effect) nào. Lệnh này an toàn tuyệt đối khi sử dụng bên trong các môi trường tính toán số học như `\fpeval{...}`, tọa độ TikZ `\draw (\TrigVal{obj.x}, \TrigVal{obj.y})`, tham số PGFPlots hoặc nhãn bảng tính.
  * **Chú ý quan trọng:** Vì là macro thuần hàm khai triển, `\TrigVal` **không kích hoạt cơ chế hâm nóng bộ nhớ đệm lười (Lazy Cache Warming)**. Nếu thuộc tính yêu cầu tính toán trễ chưa được tạo ra, lệnh trả về giá trị rỗng hoặc `0`.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\begin{document}
\TrigAngle{A}[deg=60]

% Sử dụng \TrigVal bên trong \fpeval
Độ dài cạnh đối $x = 2 \cdot \sin 60^\circ$:
$x = \fpeval{2 * \TrigVal{A.sin_val}}$.

% Sử dụng trực tiếp trong tọa độ TikZ
\begin{tikzpicture}
  \fill (\TrigVal{A.cos_val}, \TrigVal{A.sin_val}) circle (2pt);
\end{tikzpicture}
\end{document}
```

---

#### 4.5.2. `\TrigPrint`
* **Cú pháp:** `\TrigPrint{<id>.<property>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `precision` | `int` | `\c_empty_tl` | Số chữ số thập phân làm tròn khi hiển thị số thực xấp xỉ. |
  | `format` | `math \| text \| inline` | `math` | Kiểu bao đóng ngầm định (tự động thêm `$..$` nếu `math`). |
  | `unit` | `string` | Trống | Hậu tố đơn vị đo lường đính kèm sau giá trị. |
* **Hành vi & Payload:** Truy xuất trường dữ liệu hiển thị toán học (`*_display` hoặc `*_val`) từ Payload của đối tượng `<id>`. Tự động kích hoạt cơ chế `\fasttrig_store_warm:n` để hoàn tất mọi phép tính lười (lazy evaluations) trước khi render. Xuất mã LaTeX định dạng phân số, căn thức đẹp mắt (ví dụ: `\frac{\sqrt{3}}{2}`).
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\begin{document}
\TrigTriangle{t1}[a=3, b=4, c=5]

% Hiển thị diện tích với 2 chữ số thập phân kèm đơn vị
Diện tích tam giác: \TrigPrint{t1.area}[precision=2, unit=\text{ cm}^2].
\end{document}
```

---

#### 4.5.3. `\TrigGet`
* **Cú pháp:** `\TrigGet{<id>.<property>}{<cs-target>}[<key-values>]`
* **Kiểu đối số:** `{m m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tham số / Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `#1` | `<id>.<prop>` | Bắt buộc | Tên đối tượng và thuộc tính cần đọc. |
  | `#2` | `control sequence` | Bắt buộc | Tên macro nhận giá trị (ví dụ: `\myVal`). |
  | `fallback` | `string` | `\c_empty_tl` | Giá trị dự phòng nếu thuộc tính không tồn tại trong Payload. |
* **Hành vi & An toàn hệ thống:** Gán giá trị của `<id>.<property>` vào macro đích `#2`. Trước khi gán, lệnh thực hiện cơ chế bảo vệ nghiêm ngặt: kiểm tra `#2` có trùng với 15 macro hệ thống trọng yếu của LaTeX2e (`\def`, `\let`, `\newcommand`, `\begin`, `\end`, `\relax`,...) hay không. Nếu trùng, dừng biên dịch và phát thông báo lỗi `protected-macro-target`.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\begin{document}
\TrigWave{waveObj}[A=5, omega=2]

% Gán biên độ A vào macro người dùng \myAmp
\TrigGet{waveObj.A}{\myAmp}
Biên độ đã lưu là: \myAmp.
\end{document}
```

---

### 4.6. Phân hệ Trình bày Bảng biểu & Lời giải Sư phạm (`fasttrig-table-driver`)

#### 4.6.1. `\TrigPrintValueTable`
* **Cú pháp:** `\TrigPrintValueTable[<key-values>]`
* **Kiểu đối số:** `[O{}]`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `angles` | `comma-separated list` | `0, 30, 45, 60, 90, 120, 135, 150, 180` | Danh sách các giá trị góc cần lập bảng (độ). |
  | `funcs` | `clist` | `sin, cos, tan, cot` | Danh sách các dòng hàm lượng giác hiển thị. |
  | `unit` | `deg \| rad` | `deg` | Đơn vị của dòng tiêu đề góc. |
  | `style` | `booktabs \| grid` | `booktabs` | Kiểu kẻ bảng (`booktabs` chuẩn xuất bản hoặc lưới ô kẻ kín). |
* **Hành vi & Payload:** Tự động sinh bảng giá trị lượng giác của các góc đặc biệt SGK lớp 10, hiển thị chính xác các ký hiệu căn thức phân số $\frac{1}{2}, \frac{\sqrt{2}}{2}, \frac{\sqrt{3}}{2}$ và dấu không xác định `||` tại điểm kỳ dị của $\tan$ và $\cot$.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\usepackage{fasttrig-table-driver}
\begin{document}
\begin{center}
  \TrigPrintValueTable[angles={0, 30, 45, 60, 90}, funcs={sin, cos, tan}, style=booktabs]
\end{center}
\end{document}
```

---

#### 4.6.2. `\TrigPrintSignTable`
* **Cú pháp:** `\TrigPrintSignTable{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh đối tượng góc hoặc hàm số. |
  | `range` | `interval` | `[0, 2pi]` | Miền biến thiên góc cần khảo sát dấu. |
  | `backend` | `tabular \| tkz-tab` | `tabular` | Động cơ sinh bảng (dùng bảng chuẩn hoặc gói `tkz-tab`). |
* **Hành vi & Payload:** Lập bảng xét dấu của các giá trị lượng giác theo từng góc phần tư hoặc theo các khoảng nghiệm trên trục số, thể hiện rõ các mốc đổi dấu qua $0$ hoặc gián đoạn qua `||`.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\usepackage{fasttrig-table-driver}
\begin{document}
% Xét dấu hàm sin(x) trên [0, 2pi]
\TrigAngle{myA}[deg=120]
\TrigPrintSignTable{myA}[range={[0, 2*pi]}, backend=tabular]
\end{document}
```

---

#### 4.6.3. `\TrigPrintTriangleReport`
* **Cú pháp:** `\TrigPrintTriangleReport{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh đối tượng tam giác đã khởi tạo bởi `\TrigTriangle`. |
  | `details` | `all \| brief \| sides-angles` | `all` | Mức độ chi tiết của báo cáo các yếu tố tam giác. |
  | `boxed` | `boolean` | `true` | Đóng khung báo cáo sư phạm bằng hộp tcolorbox/khung chuẩn. |
* **Hành vi & Payload:** Trích xuất toàn bộ 19 thuộc tính hình học của tam giác `<id>`, trình bày thành bảng tổng hợp sư phạm gồm: độ dài 3 cạnh, số đo 3 góc, chu vi $2p$, diện tích $S$, bán kính $R, r$, 3 đường cao, 3 trung tuyến và 3 phân giác.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\usepackage{fasttrig-table-driver}
\begin{document}
\TrigTriangle{tABC}[a=6, b=8, c=10]
\TrigPrintTriangleReport{tABC}[details=all, boxed=true]
\end{document}
```

---

#### 4.6.4. `\TrigPrintSolutions`
* **Cú pháp:** `\TrigPrintSolutions{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh phương trình giải bởi `\TrigSolveEq`. |
  | `mode` | `inline \| align \| list` | `align` | Môi trường toán học dùng để hiển thị các họ nghiệm. |
  | `param-var` | `token` | `k` | Tên biến số nguyên đại diện cho chu kỳ ($k, l, m \in \mathbb{Z}$). |
* **Hành vi & Payload:** Định dạng tập nghiệm của phương trình lượng giác dưới dạng công thức toán chuẩn mực:
  $$\left[\begin{array}{l} x = \alpha + k 2\pi \\ x = \pi - \alpha + k 2\pi \end{array}\right. \quad (k \in \mathbb{Z})$$
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\usepackage{fasttrig-table-driver}
\begin{document}
\TrigSolveEq{e_sin}[type=basic, func=sin, val={sqrt(3)/2}]
\TrigPrintSolutions{e_sin}[mode=align, param-var=k]
\end{document}
```

---

#### 4.6.5. `\TrigExplainEq`
* **Cú pháp:** `\TrigExplainEq{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh phương trình cần xuất lời giải chi tiết. |
  | `steps` | `all \| summary` | `all` | Xuất toàn bộ các bước biến đổi trung gian hay chỉ tóm tắt. |
* **Hành vi & Payload:** Tạo khối văn bản lời giải sư phạm chi tiết từng bước: (1) Tìm điều kiện xác định (nếu có $\tan, \cot$), (2) Biến đổi đưa về phương trình tích hoặc dạng cơ bản, (3) Áp dụng công thức nghiệm, (4) Đối chiếu ĐKXĐ và kết luận.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\usepackage{fasttrig-table-driver}
\begin{document}
\TrigSolveEq{eq_demo}[type=basic, func=cos, val=-1/2]
\TrigExplainEq{eq_demo}[steps=all]
\end{document}
```

---

#### 4.6.6. `\TrigPrintDomainRoots`
* **Cú pháp:** `\TrigPrintDomainRoots{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh đối tượng lọc miền từ `\TrigFilterDomain`. |
  | `layout` | `inline \| enumerate \| set` | `set` | Dạng hiển thị danh sách nghiệm ($S = \{x_1, x_2, \dots\}$). |
  | `separator`| `string` | `; ` | Dấu phân tách các phần tử nghiệm. |
* **Hành vi & Payload:** Trình bày tập hợp các nghiệm thực thể số học tìm được trên đoạn giới hạn, định dạng dưới dạng tập hợp toán học chuẩn $S = \{\dots\}$.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\usepackage{fasttrig-table-driver}
\begin{document}
\TrigRootSet{r1}[base=0, step={pi/2}]
\TrigFilterDomain{f1}[source=r1, domain={[0, 2*pi]}]

Tập nghiệm trên $[0, 2\pi]$: \TrigPrintDomainRoots{f1}[layout=set]
\end{document}
```

---

#### 4.6.7. `\TrigExplainAngle`
* **Cú pháp:** `\TrigExplainAngle{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh góc lượng giác từ `\TrigAngle`. |
* **Hành vi & Payload:** Xuất đoạn văn bản sư phạm giải thích: góc lượng giác đã cho quay theo chiều dương/âm bao nhiêu vòng, tia cuối dừng ở góc phần tư nào, từ đó suy ra dấu của từng giá trị lượng giác tương ứng.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\usepackage{fasttrig-table-driver}
\begin{document}
\TrigAngle{ang300}[deg=300]
\TrigExplainAngle{ang300}
\end{document}
```

---

#### 4.6.8. `\TrigExplainExtrema`
* **Cú pháp:** `\TrigExplainExtrema{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh bài toán cực trị từ `\TrigExtrema`. |
* **Hành vi & Payload:** Xuất lời giải sư phạm chi tiết: phương pháp đánh giá bất đẳng thức kép (ví dụ: $-1 \le \sin u \le 1$), nhân hệ số, cộng hằng số dời trục để suy ra Max, Min và giải phương trình dấu bằng xảy ra.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\usepackage{fasttrig-table-driver}
\begin{document}
\TrigExtrema{ext_demo}[expr={2*cos(x) - 3}, domain={[0, 2*pi]}]
\TrigExplainExtrema{ext_demo}
\end{document}
```

---

### 4.7. Phân hệ Khảo thí & Soạn thảo Đề thi THPT (`fasttrig-exam`)

#### 4.7.1. `\TrigBuildTrueFalse`
* **Cú pháp:** `\TrigBuildTrueFalse{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh đề mục câu hỏi Đúng/Sai lưu trữ. |
  | `source` | `token` | Trống | Định danh đối tượng toán học nền tảng (tam giác, sóng, phương trình,...). |
  | `claims` | `clist` | Trống | Danh sách cặp khẳng định và tính chân trị `{mệnh đề/true, mệnh đề/false}`. |
* **Hành vi & Payload:** Biên soạn câu hỏi trắc nghiệm Đúng/Sai gồm 4 ý a), b), c), d) theo đúng cấu trúc định dạng Đề thi tốt nghiệp THPT từ năm 2025 của Bộ Giáo dục và Đào tạo. Tự động kiểm tra tính nhất quán logic của các mệnh đề dựa trên Payload gốc của `source`.
  * Schema: `true-false`. Các trường: `item_a_text`, `item_a_val`, `item_b_text`, `item_b_val`, `item_c_text`, `item_c_val`, `item_d_text`, `item_d_val`, `answer_key_string`.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\usepackage{fasttrig-exam}
\begin{document}
\TrigTriangle{tExam}[a=5, b=7, C=60]
\TrigBuildTrueFalse{tf1}[source=tExam, claims={
  {Cạnh $c = \sqrt{39}$}/true,
  {Diện tích $S = 35$}/false,
  {Góc $A$ là góc tù}/false,
  {Bán kính $R = \sqrt{13}$}/true
}]
\end{document}
```

---

#### 4.7.2. `\TrigPrintTrueFalseItems`
* **Cú pháp:** `\TrigPrintTrueFalseItems{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh câu hỏi Đúng/Sai tạo bởi `\TrigBuildTrueFalse`. |
  | `show-answers`| `boolean` | `false` | Bật/tắt hiển thị nhãn `[Đúng]` hoặc `[Sai]` kèm theo mỗi ý. |
  | `layout` | `table \| enumerate` | `enumerate` | Định dạng hiển thị (dạng danh sách a, b, c, d hoặc bảng kiểm tra 4 cột). |
* **Hành vi & Payload:** In 4 ý mệnh đề trắc nghiệm a), b), c), d) ra tài liệu học sinh hoặc đề thi.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\usepackage{fasttrig-exam}
\begin{document}
\TrigPrintTrueFalseItems{tf1}[show-answers=false]
\end{document}
```

---

#### 4.7.3. `\TrigFormatShortAnswer`
* **Cú pháp:** `\TrigFormatShortAnswer{<id>.<property>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa & Ràng buộc |
  | :--- | :--- | :--- | :--- |
  | `precision` | `int` | `1` | Số chữ số phần thập phân. |
  | `max-chars` | `int` | `4` | Số ký tự tối đa cho phép (quy định phiếu trắc nghiệm THPT: $\le 4$ ký tự). |
* **Hành vi & Chẩn đoán:** Làm tròn số học theo quy tắc làm tròn SGK mới và định dạng câu trả lời ngắn vào 4 ô điền phiếu trắc nghiệm. Nếu chuỗi kết quả (kể cả dấu âm và dấu phẩy thập phân) vượt quá 4 ký tự, gói sẽ ném thông báo cảnh báo/lỗi `short-answer-overflow` để tác giả đề thi kịp thời điều chỉnh đơn vị bài toán.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\usepackage{fasttrig-exam}
\begin{document}
\TrigTriangle{tS}[a=3, b=4, C=90]

% Đáp án câu trắc nghiệm trả lời ngắn diện tích tam giác:
Đáp án: \TrigFormatShortAnswer{tS.area}[precision=0]
\end{document}
```

---

### 4.8. Phân hệ Đồ họa & Trực quan hóa TikZ (`fasttrig-tikz-driver`)

#### 4.8.1. `\TrigTheme`
* **Cú pháp:** `\TrigTheme{<key-values>}`
* **Kiểu đối số:** `{m}`
* **Tham số & Khóa cục bộ:** Cấu hình toàn bộ các khóa thuộc module `fasttrig/tikz-set` (bán kính `radius`, màu sắc trục `axis-color`, nhãn góc `angle-label`, lưới hiển thị `grid`,...).
* **Hành vi & Tác dụng:** Thiết lập các tham số hình học đồ họa TikZ mặc định cho toàn bộ các hình vẽ lượng giác xuất hiện sau đó trong tài liệu.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig-tikz-driver}
\begin{document}
\TrigTheme{radius=2.5cm, theme=modern-color}
\end{document}
```

---

#### 4.8.2. `\TrigDefineTheme`
* **Cú pháp:** `\TrigDefineTheme{<style-name>}{<pgf-keys>}`
* **Kiểu đối số:** `{m m}`
* **Tham số & Khóa cục bộ:** Nhận tên style người dùng định nghĩa và danh sách các thuộc tính TikZ/PGF thuần túy.
* **Hành vi & Tác dụng:** Định nghĩa một kiểu trình bày đồ họa chuyên biệt vào cây cấu hình `\tikzset{fasttrig/<style-name>/.style={#2}}`.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig-tikz-driver}
\begin{document}
\TrigDefineTheme{myArc}{draw=ftRed, ultra thick, ->}
\end{document}
```

---

#### 4.8.3. `\TrigDrawBaseCircle`
* **Cú pháp:** `\TrigDrawBaseCircle[<key-values>]`
* **Kiểu đối số:** `[O{}]`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa |
  | :--- | :--- | :--- | :--- |
  | `radius` | `length` | `2cm` | Bán kính hình học của vòng tròn cơ sở. |
  | `center` | `coordinate` | `(0,0)` | Tâm của đường tròn. |
  | `color` | `color name` | `ftDarkInk` | Màu đường tròn. |
  | `grid` | `boolean` | `false` | Hiển thị lưới tọa độ phụ trợ. |
* **Hành vi & Tác dụng:** Vẽ đường tròn đơn vị đóng vai trò khung nền trên lớp `ftbg`.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig-tikz-driver}
\begin{document}
\begin{tikzpicture}
  \TrigDrawBaseCircle[radius=2cm, grid=true]
\end{tikzpicture}
\end{document}
```

---

#### 4.8.4. `\TrigDrawDirectedArc`
* **Cú pháp:** `\TrigDrawDirectedArc[<key-values>]`
* **Kiểu đối số:** `[O{}]`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa |
  | :--- | :--- | :--- | :--- |
  | `start` | `real` | `0` | Góc xuất phát (độ). |
  | `end` | `real` | `90` | Góc kết thúc (độ). |
  | `radius` | `length` | `1.5cm` | Bán kính cung định hướng. |
  | `arrows` | `string` | `->` | Mũi tên chỉ chiều quay lượng giác (dương hoặc âm). |
* **Hành vi & Tác dụng:** Vẽ cung tròn lượng giác có mũi tên định hướng thể hiện góc quay $\alpha$.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig-tikz-driver}
\begin{document}
\begin{tikzpicture}
  \TrigDrawDirectedArc[start=0, end=150, radius=1.2cm]
\end{tikzpicture}
\end{document}
```

---

#### 4.8.5. `\TrigDrawPoints`
* **Cú pháp:** `\TrigDrawPoints[<key-values>]`
* **Kiểu đối số:** `[O{}]`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa |
  | :--- | :--- | :--- | :--- |
  | `points` | `clist` | Trống | Danh sách các số đo góc cần chấm điểm (độ hoặc rad). |
  | `radius` | `length` | `2cm` | Bán kính vòng tròn quy chiếu. |
  | `mark` | `circle \| cross \| square` | `circle` | Hình dáng điểm biểu diễn. |
  | `color` | `color name` | `ftRed` | Màu chấm điểm trên lớp `ftpoints`. |
* **Hành vi & Tác dụng:** Chấm các điểm biểu diễn của họ nghiệm lên đường tròn lượng giác.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig-tikz-driver}
\begin{document}
\begin{tikzpicture}
  \TrigDrawPoints[points={30, 150}, color=ftBlue]
\end{tikzpicture}
\end{document}
```

---

#### 4.8.6. `\TrigDrawAxisLine`
* **Cú pháp:** `\TrigDrawAxisLine[<key-values>]`
* **Kiểu đối số:** `[O{}]`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa |
  | :--- | :--- | :--- | :--- |
  | `axes` | `both \| x \| y \| tan \| cot` | `both` | Trục tọa độ cần vẽ (trục cos, trục sin, trục tan hoặc trục cotang). |
  | `length` | `length` | `2.6cm` | Chiều dài tia trục vươn ra khỏi đường tròn. |
* **Hành vi & Tác dụng:** Vẽ hệ trục tọa độ vuông góc $Ox, Oy$ và các trục giá trị lượng giác phụ trợ $\tan, \cot$.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig-tikz-driver}
\begin{document}
\begin{tikzpicture}
  \TrigDrawAxisLine[axes=both]
\end{tikzpicture}
\end{document}
```

---

#### 4.8.7. `\TrigDrawUnitCircle`
* **Cú pháp:** `\TrigDrawUnitCircle[<key-values>]`
* **Kiểu đối số:** `[O{}]`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa |
  | :--- | :--- | :--- | :--- |
  | `radius` | `length` | `2.2cm` | Bán kính hình vẽ tổng thể. |
  | `highlight-points` | `clist` | Trống | Danh sách các góc cần làm nổi bật kèm đường gióng dóng xuống 2 trục. |
  | `theme` | `sgk-vietnam \| modern-color \| exam-bw` | `sgk-vietnam` | Bộ chủ đề màu sắc áp dụng. |
* **Hành vi & Tác dụng:** Khởi tạo một bức tranh hoàn chỉnh về đường tròn lượng giác chuẩn mực SGK gồm: đường tròn, 2 trục tọa độ, nhãn $A, A', B, B'$, tâm $O$, các điểm đặc biệt và đường gióng hình chiếu $\sin, \cos$.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig-tikz-driver}
\begin{document}
\TrigDrawUnitCircle[radius=2.5cm, highlight-points={60}, theme=sgk-vietnam]
\end{document}
```

---

#### 4.8.8. `\TrigDrawWave`
* **Cú pháp:** `\TrigDrawWave{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh đối tượng sóng từ `\TrigWave`. |
  | `x-range` | `interval` | `[0, 4*pi]` | Miền biến thiên thời gian/trục hoành cần vẽ. |
  | `x-scale` | `real` | `0.8` | Hệ số co giãn tọa độ trục $x$. |
  | `y-scale` | `real` | `0.8` | Hệ số co giãn tọa độ trục $y$. |
  | `color` | `color name` | `ftBlue` | Màu nét vẽ đồ thị hình sin. |
* **Hành vi & Tác dụng:** Vẽ đồ thị hàm số sóng hình sin/côsin dao động điều hòa hoàn chỉnh, đánh dấu các điểm đỉnh, đáy và điểm cắt trục.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\usepackage{fasttrig-tikz-driver}
\begin{document}
\TrigWave{wDemo}[A=2, omega=1, phi=0]
\TrigDrawWave{wDemo}[x-range={[0, 3*pi]}, color=ftBlue]
\end{document}
```

---

#### 4.8.9. `\TrigDrawTriangle`
* **Cú pháp:** `\TrigDrawTriangle{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh đối tượng tam giác từ `\TrigTriangle`. |
  | `scale` | `real` | `1.0` | Tỉ lệ phóng to/thu nhỏ hình vẽ tam giác. |
  | `show-incircle` | `boolean` | `false` | Bật/tắt vẽ đường tròn nội tiếp tâm $I$. |
  | `show-circumcircle`| `boolean` | `false` | Bật/tắt vẽ đường tròn ngoại tiếp tâm $O$. |
  | `show-heights` | `boolean` | `false` | Bật/tắt vẽ 3 đường cao và trực tâm $H$. |
* **Hành vi & Tác dụng:** Dựng hình học giải tích chuẩn xác tam giác $ABC$ trên mặt phẳng tọa độ dựa trên độ dài 3 cạnh và 3 góc đã giải, tự động định vị nhãn đỉnh không bị đè chữ.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\usepackage{fasttrig-tikz-driver}
\begin{document}
\TrigTriangle{tFig}[a=4, b=5, c=6]
\TrigDrawTriangle{tFig}[scale=0.8, show-incircle=true]
\end{document}
```

---

#### 4.8.10. `\TrigDrawModel`
* **Cú pháp:** `\TrigDrawModel{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh mô hình từ `\TrigModel`. |
  | `time-range` | `interval` | `[0, 24]` | Khoảng thời gian khảo sát thực tế (giờ). |
  | `color` | `color name` | `ftCyan` | Màu đường cong mô hình hóa. |
* **Hành vi & Tác dụng:** Vẽ đồ thị trực quan hóa mô hình thực tế (độ cao thủy triều theo thời gian, vị trí cabin đu quay theo góc quay) kèm trục tọa độ ghi rõ các mốc cực trị thực tế.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\usepackage{fasttrig-tikz-driver}
\begin{document}
\TrigModel{mDemo}[type=tide, min=1, max=5, period=12, peak-time=4]
\TrigDrawModel{mDemo}[time-range={[0, 24]}]
\end{document}
```

---

#### 4.8.11. `\TrigExportCoords`
* **Cú pháp:** `\TrigExportCoords{<id>}[<key-values>]`
* **Kiểu đối số:** `{m O{}}`
* **Tham số & Khóa cục bộ:**
  | Tên Khóa | Kiểu giá trị | Mặc định | Ý nghĩa |
  | :--- | :--- | :--- | :--- |
  | `id` | `token` | `\c_empty_tl` | Định danh đối tượng toán học. |
  | `prefix` | `string` | `ft@` | Tiền tố đặt tên tọa độ PGF (`ft@A`, `ft@B`,...). |
* **Hành vi & Tác dụng:** Xuất toàn bộ các điểm đặc trưng của đối tượng thành các tọa độ PGF tĩnh dạng `\coordinate (<prefix><name>) at (x,y);` để lập trình viên tùy biến vẽ tiếp bằng mã TikZ tùy chỉnh mà không cần tính toán thủ công.
* **Ví dụ tối thiểu (MWE):**
```latex
\documentclass{article}
\usepackage{fasttrig}
\usepackage{fasttrig-tikz-driver}
\begin{document}
\TrigTriangle{tCoord}[a=3, b=4, c=5]
\begin{tikzpicture}
  \TrigExportCoords{tCoord}[prefix=P@]
  % Người dùng tự vẽ thêm đường nối trung điểm
  \draw[dashed, red] (P@A) -- (P@B);
\end{tikzpicture}
\end{document}
```


---

<a id="sec-5-access"></a>
## 5. Đặc tả Cấu trúc Payload & Dữ liệu Trao đổi (Payload Schema Contracts)

Trong kiến trúc của `fasttrig`, toàn bộ dữ liệu tính toán được đóng gói thành các từ điển thuộc tính dạng `prop` của `expl3`. Mỗi đối tượng thuộc một `schema` xác định và tuân thủ chặt chẽ các giao ước dữ liệu (Data Contracts). Hệ thống chuẩn hóa tên trường theo hai quy ước:
* `*_val`: Chứa giá trị số thực nguyên thủy phục vụ tính toán (`fp` hoặc số nguyên), không chứa macro LaTeX.
* `*_display`: Chứa mã nguồn LaTeX sẵn sàng cho việc hiển thị công thức toán học (đã xử lý căn thức, phân số `\frac{...}{...}`, dấu âm, đơn vị).

Dưới đây là đặc tả chi tiết của 13 loại lược đồ Payload chuẩn trong gói:

---

### 5.1. Schema: `angle`
* **Lệnh khởi tạo:** `\TrigAngle`
* **Mục đích:** Lưu trữ thông tin góc lượng giác, góc phần tư và 4 giá trị lượng giác cơ bản.
* **Bảng trường dữ liệu (Fields):**
  | Tên Trường (Field Key) | Kiểu dữ liệu | Giá trị đặc biệt / Biên | Ý nghĩa toán học |
  | :--- | :--- | :--- | :--- |
  | `schema` | `string` | `angle` | Tên định danh schema. |
  | `deg_val` | `fp` | Chu kỳ $[0, 360)$ | Số đo góc theo độ lục phân. |
  | `rad_val` | `fp` | $[0, 2\pi)$ | Số đo góc theo radian. |
  | `deg_display` | `string` | ví dụ: `150^\circ` | Chuỗi hiển thị độ. |
  | `rad_display` | `string` | ví dụ: `\frac{5\pi}{6}` | Chuỗi hiển thị phân số có $\pi$. |
  | `quadrant_val` | `int` | `1 \| 2 \| 3 \| 4` | Góc phần tư hình học (0 nếu nằm trên trục). |
  | `sin_val` | `fp` | $[-1, 1]$ | Giá trị thực của $\sin$. |
  | `cos_val` | `fp` | $[-1, 1]$ | Giá trị thực của $\cos$. |
  | `tan_val` | `fp` | `nan` khi $\cos=0$ | Giá trị thực của $\tan$. |
  | `cot_val` | `fp` | `nan` khi $\sin=0$ | Giá trị thực của $\cot$. |
  | `sin_display` | `string` | `\frac{\sqrt{3}}{2}` | Biểu diễn giải tích của $\sin$. |
  | `cos_display` | `string` | `-\frac{1}{2}` | Biểu diễn giải tích của $\cos$. |
  | `tan_display` | `string` | `\text{không xác định}` | Biểu diễn $\tan$, hiển thị `||` hoặc `\text{kxd}` nếu kỳ dị. |
  | `cot_display` | `string` | `\text{không xác định}` | Biểu diễn $\cot$. |

---

### 5.2. Schema: `from-value`
* **Lệnh khởi tạo:** `\TrigFromValue`
* **Mục đích:** Lưu trữ kết quả suy diễn các giá trị lượng giác từ 1 giá trị đã biết và góc phần tư.
* **Bảng trường dữ liệu (Fields):**
  | Tên Trường | Kiểu | Giá trị đặc biệt | Ý nghĩa toán học |
  | :--- | :--- | :--- | :--- |
  | `schema` | `string` | `from-value` | Định danh schema. |
  | `given_func` | `string` | `sin \| cos \| tan \| cot` | Hàm số đã cho. |
  | `given_val` | `string` | ví dụ: `-3/5` | Giá trị đã cho. |
  | `quadrant_val`| `int` | `1, 2, 3, 4` | Góc phần tư được chọn. |
  | `sin_val`, `cos_val`, `tan_val`, `cot_val` | `fp` | Giá trị thực tương ứng. |
  | `sin_display`, `cos_display`, `tan_display`, `cot_display` | `string` | Dạng hiển thị giải tích căn thức phân số. |

---

### 5.3. Schema: `reduce`
* **Lệnh khởi tạo:** `\TrigReduce`
* **Mục đích:** Lưu trữ kết quả hạ chu kỳ và đưa góc lượng giác về góc nhọn góc phần tư I.
* **Bảng trường dữ liệu (Fields):**
  | Tên Trường | Kiểu | Ý nghĩa toán học |
  | :--- | :--- | :--- |
  | `schema` | `string` | `reduce` |
  | `raw_angle` | `string` | Góc ban đầu trước khi rút gọn. |
  | `k_val` | `int` | Số nguyên bội chu kỳ $k = \lfloor \alpha / \text{period} \rfloor$. |
  | `remainder_deg` | `fp` | Phần dư số đo độ sau khi trừ $k \times \text{period}$. |
  | `remainder_rad` | `fp` | Phần dư số đo radian. |
  | `reduced_angle_display` | `string` | Góc nhọn quy đổi biểu diễn đẹp mắt. |
  | `sign_factor` | `int` | `1` hoặc `-1` (dấu phát sinh qua phép quy đổi cung bù/hơn kém). |
  | `steps_display` | `string` | Chuỗi trình bày các đẳng thức biến đổi trung gian. |

---

### 5.4. Schema: `convert`
* **Lệnh khởi tạo:** `\TrigConvert`
* **Mục đích:** Chuyển đổi qua lại giữa độ, radian và gradian.
* **Bảng trường dữ liệu (Fields):**
  | Tên Trường | Kiểu | Ý nghĩa toán học |
  | :--- | :--- | :--- |
  | `schema` | `string` | `convert` |
  | `input_val` | `string` | Giá trị ban đầu nhập vào. |
  | `input_unit` | `string` | `deg`, `rad` hoặc `grad`. |
  | `output_val` | `fp` | Giá trị thực dấu phẩy động đích. |
  | `output_unit` | `string` | Đơn vị đích. |
  | `output_display`| `string` | Biểu diễn giải tích chính xác (phân số tối giản có $\pi$). |
  | `ratio_factor` | `string` | Tỉ số quy đổi áp dụng (ví dụ: `\pi/180`). |

---

### 5.5. Schema: `identity`
* **Lệnh khởi tạo:** `\TrigIdentity`
* **Mục đích:** Chứa các công thức biến đổi đẳng thức lượng giác theo yêu cầu.
* **Bảng trường dữ liệu (Fields):**
  | Tên Trường | Kiểu | Ý nghĩa toán học |
  | :--- | :--- | :--- |
  | `schema` | `string` | `identity` |
  | `identity_type` | `string` | Loại công thức biến đổi (`sum-to-product`,...). |
  | `lhs_display` | `string` | Biểu thức vế trái định dạng LaTeX. |
  | `rhs_display` | `string` | Biểu thức vế phải sau khai triển hoặc thu gọn. |
  | `expanded_form` | `string` | Dạng khai triển tường minh đầy đủ. |
  | `compact_form` | `string` | Dạng rút gọn tích hoặc tổng. |

---

### 5.6. Schema: `verify`
* **Lệnh khởi tạo:** `\TrigVerify`
* **Mục đích:** Lưu trữ kết quả kiểm định tính đúng đắn của đẳng thức lượng giác.
* **Bảng trường dữ liệu (Fields):**
  | Tên Trường | Kiểu | Ý nghĩa toán học |
  | :--- | :--- | :--- |
  | `schema` | `string` | `verify` |
  | `is_valid_bool` | `boolean` | `true` nếu đẳng thức đúng trên miền khảo sát, ngược lại `false`. |
  | `max_residual` | `fp` | Độ lệch tuyệt đối lớn nhất giữa hai vế phát hiện được $\max |LHS - RHS|$. |
  | `tested_points_count` | `int` | Tổng số điểm ngẫu nhiên đã kiểm nghiệm thành công. |
  | `verdict_display` | `string` | Chuỗi kết luận: `Đẳng thức đúng` hoặc `Đẳng thức sai`. |
  | `counter_example` | `string` | Tọa độ điểm phản chứng nếu đẳng thức sai. |

---

### 5.7. Schema: `triangle`
* **Lệnh khởi tạo:** `\TrigTriangle`
* **Mục đích:** Lưu trữ đầy đủ 19 yếu tố hình học của một tam giác phẳng.
* **Bảng trường dữ liệu (Fields):**
  | Tên Trường | Kiểu | Ràng buộc giá trị | Ý nghĩa hình học |
  | :--- | :--- | :--- | :--- |
  | `schema` | `string` | `triangle` | Định danh schema. |
  | `a_val`, `b_val`, `c_val` | `fp` | $> 0$ | Độ dài ba cạnh $a, b, c$. |
  | `A_val`, `B_val`, `C_val` | `fp` | $(0, 180)$ | Số đo ba góc tính theo độ. |
  | `A_rad`, `B_rad`, `C_rad` | `fp` | $(0, \pi)$ | Số đo ba góc tính theo radian. |
  | `area_val` | `fp` | $> 0$ | Diện tích tam giác $S$. |
  | `perimeter_val` | `fp` | $> 0$ | Chu vi tam giác $2p$. |
  | `semi_perimeter_val`| `fp` | $> 0$ | Nửa chu vi $p$. |
  | `R_val` | `fp` | $> 0$ | Bán kính đường tròn ngoại tiếp $R = \frac{abc}{4S}$. |
  | `r_val` | `fp` | $> 0$ | Bán kính đường tròn nội tiếp $r = \frac{S}{p}$. |
  | `ha_val`, `hb_val`, `hc_val` | `fp` | $> 0$ | Độ dài ba đường cao hạ từ $A, B, C$. |
  | `ma_val`, `mb_val`, `mc_val` | `fp` | $> 0$ | Độ dài ba đường trung tuyến. |
  | `la_val`, `lb_val`, `lc_val` | `fp` | $> 0$ | Độ dài ba đường phân giác trong. |
  | `a_display`, `b_display`, `c_display` | `string` | Căn thức phân số độ dài cạnh. |
  | `A_display`, `B_display`, `C_display` | `string` | Góc kèm ký hiệu độ ($^\circ$). |
  | `area_display` | `string` | Dạng hiển thị diện tích. |

---

### 5.8. Schema: `wave`
* **Lệnh khởi tạo:** `\TrigWave`
* **Mục đích:** Lưu trữ đặc trưng vật lý - toán học của hàm sóng dao động điều hòa.
* **Bảng trường dữ liệu (Fields):**
  | Tên Trường | Kiểu | Ràng buộc | Ý nghĩa vật lý / toán học |
  | :--- | :--- | :--- | :--- |
  | `schema` | `string` | `wave` | Định danh schema. |
  | `A_val` | `fp` | $> 0$ | Biên độ dao động $A$. |
  | `omega_val` | `fp` | $> 0$ | Tần số góc $\omega$ (rad/s). |
  | `phi_val` | `fp` | $[-\pi, \pi]$ | Pha ban đầu $\varphi$ (rad). |
  | `C_val` | `fp` | Số thực | Hằng số dời trục cân bằng $y = C$. |
  | `period_val` | `fp` | $T = 2\pi/\omega$ | Chu kỳ dao động $T$. |
  | `freq_val` | `fp` | $f = 1/T$ | Tần số dao động $f$ (Hz). |
  | `min_y`, `max_y` | `fp` | $C \pm A$ | Giá trị nhỏ nhất và lớn nhất của sóng. |
  | `first_peak_t` | `fp` | $\ge 0$ | Thời điểm đạt cực đại đầu tiên ($t \ge 0$). |
  | `first_trough_t` | `fp` | $\ge 0$ | Thời điểm đạt cực tiểu đầu tiên ($t \ge 0$). |
  | `first_zero_t` | `fp` | $\ge 0$ | Thời điểm qua vị trí cân bằng đầu tiên. |
  | `analytic_display` | `string` | Chuỗi công thức toán dạng $A \cos(\omega t + \varphi) + C$. |

---

### 5.9. Schema: `extrema`
* **Lệnh khởi tạo:** `\TrigExtrema`
* **Mục đích:** Lưu trữ giá trị lớn nhất, giá trị nhỏ nhất và các điểm cực trị trên đoạn.
* **Bảng trường dữ liệu (Fields):**
  | Tên Trường | Kiểu | Ý nghĩa toán học |
  | :--- | :--- | :--- |
  | `schema` | `string` | `extrema` |
  | `min_val` | `fp` | Giá trị nhỏ nhất (GTNN). |
  | `max_val` | `fp` | Giá trị lớn nhất (GTLN). |
  | `min_display` | `string` | Biểu diễn giải tích của GTNN. |
  | `max_display` | `string` | Biểu diễn giải tích của GTLN. |
  | `min_points_list` | `clist / string` | Danh sách các điểm $x$ mà tại đó hàm đạt GTNN. |
  | `max_points_list` | `clist / string` | Danh sách các điểm $x$ mà tại đó hàm đạt GTLN. |
  | `domain_str` | `string` | Đoạn khảo sát dưới dạng chuỗi toán $[a, b]$. |

---

### 5.10. Schema: `model`
* **Lệnh khởi tạo:** `\TrigModel`
* **Mục đích:** Lưu trữ mô hình hàm lượng giác ứng dụng vào thực tế.
* **Bảng trường dữ liệu (Fields):**
  | Tên Trường | Kiểu | Ý nghĩa thực tế |
  | :--- | :--- | :--- |
  | `schema` | `string` | `model` |
  | `A_val` | `fp` | Biên độ dao động thực tế $A = (Max - Min)/2$. |
  | `C_val` | `fp` | Trục cơ sở trung bình $C = (Max + Min)/2$. |
  | `omega_val` | `fp` | Tần số góc thời gian $\omega = 2\pi / T$. |
  | `t0_val` | `fp` | Độ lệch pha thời gian ban đầu $t_0$. |
  | `model_formula_display`| `string` | Công thức hàm số hoàn chỉnh theo biến thời gian $t$. |
  | `min_val`, `max_val` | `fp` | Ngưỡng đo thực tế tối thiểu và tối đa. |
  | `period_val` | `fp` | Chu kỳ lặp lại của hiện tượng (ví dụ: 12h, 24h, 365 ngày). |

---

### 5.11. Schema: `equation` và `roots`
* **Lệnh khởi tạo:** `\TrigSolveEq`, `\TrigRootSet`, `\TrigCombineRoots`, `\TrigExcludeRoots`
* **Mục đích:** Quản lý họ nghiệm tổng quát và các điểm biểu diễn lượng giác.
* **Bảng trường dữ liệu (Fields):**
  | Tên Trường | Kiểu | Ý nghĩa toán học |
  | :--- | :--- | :--- |
  | `schema` | `string` | `equation` hoặc `roots` |
  | `eq_type` | `string` | Dạng phương trình (`basic`, `linear`, `quadratic`, `homogeneous`). |
  | `solutions_family_display` | `string` | Công thức biểu diễn các họ nghiệm kèm tham số nguyên $k \in \mathbb{Z}$. |
  | `solutions_count_in_domain`| `int` | Số lượng nghiệm tìm được nếu có giới hạn `domain`. |
  | `base_rad` | `fp` | Góc cơ sở $\alpha$ của họ nghiệm (radian). |
  | `step_rad` | `fp` | Bước chu kỳ $\Delta$ của họ nghiệm (radian). |
  | `points_count_on_circle` | `int` | Số điểm phân biệt trên đường tròn lượng giác ($2\pi/\Delta$). |
  | `formula_display` | `string` | Chuỗi hiển thị họ nghiệm đẹp mắt. |

---

### 5.12. Schema: `domain-roots`
* **Lệnh khởi tạo:** `\TrigFilterDomain`
* **Mục đích:** Lưu trữ danh sách hữu hạn các nghiệm số cụ thể rơi vào một miền khảo sát $[a, b]$.
* **Bảng trường dữ liệu (Fields):**
  | Tên Trường | Kiểu | Ý nghĩa toán học |
  | :--- | :--- | :--- |
  | `schema` | `string` | `domain-roots` |
  | `count_val` | `int` | Tổng số lượng nghiệm cụ thể thuộc đoạn. |
  | `roots_list_display` | `string` | Chuỗi định dạng danh sách nghiệm phân cách bởi dấu chấm phẩy. |
  | `roots_clist` | `clist` | Danh sách `comma-separated` chứa tọa độ nghiệm để vòng lặp duyệt qua. |
  | `k_min`, `k_max` | `int` | Giới hạn dưới và trên của chỉ số nguyên $k$ tìm được. |

---

### 5.13. Schema: `true-false`
* **Lệnh khởi tạo:** `\TrigBuildTrueFalse`
* **Mục đích:** Lưu trữ cấu trúc câu hỏi Đúng/Sai 4 ý chuẩn cấu trúc khảo thí THPT 2025.
* **Bảng trường dữ liệu (Fields):**
  | Tên Trường | Kiểu | Giá trị hợp lệ | Ý nghĩa khảo thí |
  | :--- | :--- | :--- | :--- |
  | `schema` | `string` | `true-false` | Định danh schema. |
  | `item_a_text`, `item_b_text`, `item_c_text`, `item_d_text` | `string` | Văn bản toán học | Nội dung mệnh đề của 4 ý a), b), c), d). |
  | `item_a_val`, `item_b_val`, `item_c_val`, `item_d_val` | `string` | `true \| false` | Tính chân lý đúng/sai thực tế của từng ý. |
  | `answer_key_string` | `string` | Ví dụ: `Đ-S-S-Đ` | Chuỗi đáp án tổng hợp nhanh cho phiếu chấm trắc nghiệm. |


---

<a id="sec-6-drivers"></a>
## 6. Điểm Tùy biến, Bảng màu, Style & Biến Trạng thái (Customization Hooks, Styling & Status Tokens)

### 6.1. Bảng màu Định hình Nhận diện Đồ họa (Public Color Palette)
Gói giao diện đồ họa `fasttrig-tikz-driver` và tập tin chủ đề `fasttrig-tikz-themes.code.tex` định nghĩa sẵn 11 mã màu RGB tiêu chuẩn công nghiệp xuất bản giáo dục, tối ưu hóa cho cả màn hình và in ấn:

| Tên Màu Công Khai | Hệ Màu & Mã RGB | Mã Hex Tương Đương | Mục Đích Thiết Kế & Ngữ Cảnh Sử Dụng |
| :--- | :--- | :--- | :--- |
| `ftBlue` | RGB `(20, 80, 160)` | `#1450A0` | Màu chủ đạo (Primary): Đồ thị hàm $\sin$, cung lượng giác chuẩn SGK. |
| `ftRed` | RGB `(190, 40, 40)` | `#BE2828` | Điểm nghiệm, điểm biểu diễn cần nhấn mạnh, cảnh báo sai lệch. |
| `ftGreen` | RGB `(30, 140, 60)` | `#1E8C3C` | Đồ thị hàm $\cos$, các đường gióng hình chiếu giá trị dương. |
| `ftOrange` | RGB `(220, 110, 20)` | `#DC6E14` | Cực đại, cực tiểu, mũi tên chiều quay lượng giác ngược chiều. |
| `ftPurple` | RGB `(120, 40, 140)`| `#78288C` | Trục $\tan$, đường tiệm cận đứng, các phân giác tam giác. |
| `ftCyan` | RGB `(0, 150, 180)` | `#0096B4` | Mô hình thực tế, đường mực nước thủy triều, chu kỳ dao động. |
| `ftGold` | RGB `(210, 160, 20)`| `#D2A014` | Đường tròn ngoại tiếp tam giác, trọng tâm, trực tâm. |
| `ftGray` | RGB `(100, 100, 100)`| `#646464` | Trục tọa độ $Ox, Oy$, nhãn mác phụ trợ, các cung phụ. |
| `ftLightGray` | RGB `(230, 230, 230)`| `#E6E6E6` | Lưới tọa độ phụ trợ (Grid lines), miền bóng đổ hình học. |
| `ftDarkInk` | RGB `(25, 25, 30)` | `#19191E` | Mực vẽ đường tròn lượng giác chính, trục số, chữ nhãn. |
| `ftBlueprintBg` | RGB `(15, 30, 60)` | `#0F1E3C` | Màu nền đồ họa chuyên sâu kỹ thuật chế độ Blueprint Dark. |

Ngoài các màu đơn lẻ, gói hỗ trợ các biến thể sắc độ pha trộn sẵn (Colorlets) như `ftBlue!15` (vùng tô diện tích), `ftRed!20` (vùng nghiệm bất phương trình), `ftDarkInk!10` (nền bảng).

---

### 6.2. Hệ thống Lớp Đồ họa PGF (PGF Layer Stack)
Nhằm triệt tiêu hiện tượng các nét vẽ đè lấp nhãn chữ hoặc đường lưới cắt ngang điểm mút, `fasttrig-tikz-driver` thiết lập ngăn xếp 5 lớp hiển thị theo thứ tự từ dưới lên trên:
1. `ftbg`: Lớp nền, chứa màu nền hình chữ nhật, vùng tô bóng đổ diện tích tích phân, mặt phẳng góc.
2. `ftgrid`: Chứa lưới ô vuông phụ trợ, các đường gióng nét đứt `dashed` từ điểm xuống hai trục.
3. `ftmain`: Chứa đường tròn đơn vị, đường cong đồ thị sóng, các cạnh của tam giác $ABC$.
4. `ftpoints`: Chứa các điểm mút nút bấm, điểm biểu diễn nghiệm tròn đặc `\fill`, tâm $O, I$.
5. `ftlabels`: Lớp trên cùng tuyệt đối, chứa toàn bộ văn bản và ký hiệu toán học $A, B, x, y, \pi$, đảm bảo chữ luôn sắc nét và không bao giờ bị nét vẽ che khuất.

---

### 6.3. Bộ Chủ đề Trực quan hóa Sẵn có (Theme Presets)
Người dùng có thể kích hoạt các chủ đề bằng tùy chọn `theme=<name>` trong `\TrigTheme` hoặc `\usepackage[theme=...]{fasttrig-tikz-driver}`:
* `sgk-vietnam` *(Mặc định)*: Bám sát mỹ thuật Sách giáo khoa Toán 10/11 chương trình mới (Kết nối tri thức, Cánh Diều, Chân trời sáng tạo). Nét vẽ chuẩn mực, thanh mảnh, màu sắc mực in tối ưu.
* `exam-bw`: Chế độ đen trắng tuyệt đối (Monochrome grayscale). Tự động chuyển tất cả màu sang các sắc độ xám, sử dụng kiểu nét đứt `dashed`, chấm gạch `dashdotted` để phân biệt các đồ thị, tối ưu 100% cho máy in đề thi photocopy.
* `modern-color`: Tươi sáng, độ tương phản cao, phong cách thiết kế phẳng hiện đại.
* `beamer-slide`: Đường nét dày dặn (`thick`, `very thick`), cỡ chữ nhãn phóng to, phục vụ trình chiếu slide bài giảng màn hình lớn.
* `blueprint-dark`: Nền xanh thẫm `ftBlueprintBg`, nét vẽ trắng sáng và cyan, phong cách bản vẽ thiết kế kỹ thuật cao cấp.

---

### 6.4. Cảnh báo Nghiêm ngặt về Bảo mật Không gian Tên (Namespace Integrity Warning)

> [!CAUTION]
> **QUY TẮC BẤT KHẢ XÂM PHẠM ĐỐI VỚI LẬP TRÌNH VIÊN VÀ NGƯỜI DÙNG:**
> Toàn bộ các macro và biến nội bộ có tiền tố:
> * `\__fasttrig_*` (Hàm nội bộ private)
> * `\l__fasttrig_*` (Biến cục bộ private)
> * `\g__fasttrig_*` (Biến toàn cục private)
> 
> **TUYỆT ĐỐI KHÔNG ĐƯỢC PHÉP TRUY CẬP HOẶC GHI ĐÈ TRỰC TIẾP** từ tài liệu người dùng bên ngoài tập tin nguồn của gói. Các cấu trúc dữ liệu nội bộ có thể thay đổi cách hiện thực hóa trong các bản cập nhật phụ (minor releases) mà không cần báo trước. Mọi nhu cầu truy xuất dữ liệu bắt buộc phải đi qua 3 cổng API công khai: `\TrigVal`, `\TrigPrint`, và `\TrigGet`.

---

### 6.5. Bảng Đồng bộ Lệnh Vẽ & Theme Chuẩn (`design-013` — Phương án A)
| Nhóm | Lệnh chuẩn mới (`\Trig*`) | Lệnh cũ tương thích |
|---|---|---|
| **Theme & Cấu hình** | `\TrigTheme`, `\TrigDefineTheme`, `\TrigTheme` | `\TrigTheme`, `\TrigDefineTheme` |
| **Vẽ & Xuất tọa độ** | `\TrigDrawBaseCircle`, `\TrigDrawDirectedArc`, `\TrigDrawPoints`, `\TrigDrawAxisLine`, `\TrigDrawUnitCircle`, `\TrigDrawWave`, `\TrigDrawTriangle`, `\TrigDrawModel`, `\TrigExportCoords` | `\TrigDrawBaseCircle`, `\TrigDrawDirectedArc`, `\TrigDrawPoints`, `\TrigDrawAxisLine`, `\TrigDrawUnitCircle`, `\TrigDrawWave`, `\TrigDrawTriangle`, `\TrigDrawModel`, `\TrigExportCoords` |

---

### Chuẩn Theme & Cầu nối `.cls` (`design-015`)
- **Bộ 4+1 Theme chuẩn (`kebab-case`, tự nhận `_` → `-`):** `sgk-vietnam` (mặc định), `cornell-pastel`, `handwriting-sketch`, `chalkboard-edu`, và `class-sync`.
- **API thống nhất:** `\TrigTheme{<tên>}` (đổi cục bộ trong nhóm TeX), `\TrigTheme*{<tên>}` (đổi toàn cục), và `\TrigDefineTheme{<tên>}[<base>]{<keys>}` (kế thừa từ `<base>`, mặc định `sgk-vietnam`).
- **Cầu nối `.cls` (`class-sync`):** Khi bộ thiết kế sách `.cls` định nghĩa Layer 1 Semantic Tokens (`tcCanvas`, `tcInk`, `tcPrimary`, `tcSecondary`, `tcAccent`, `tcHighlight`, `tcMuted`, `tcAxis`, `tcGrid`, `\tcClassBWMode`, `\tcClassLineWidth`, `\tcClassLabelFont`) và đặt `\tcClassThemeActive`, gói tự động đồng bộ theo `.cls` tại `begindocument`.

<a id="sec-7-diagnostics"></a>
## 7. Thông báo Chẩn đoán & Xử lý Lỗi (`l3msg` Diagnostics)

`fasttrig` sử dụng hệ thống thông điệp chuẩn `l3msg` của LaTeX3. Dưới đây là bảng tra cứu toàn bộ 20 mã thông báo chẩn đoán lỗi kèm mức độ nghiêm trọng, nguyên nhân kích hoạt và giải pháp khắc phục triệt để:

| Mã Thông Báo (Message ID) | Mức độ | Điều Kiện Kích Hoạt | Giải Pháp Khắc Phục |
| :--- | :--- | :--- | :--- |
| `conflicting-id` | Fatal / Error | Người dùng vừa truyền tham số vị trí `{id}` vừa truyền khóa `id=...` với hai tên khác nhau. | Chọn duy nhất một quy ước định danh: hoặc `\Lệnh{id}[...]` hoặc `\Lệnh[id=id, ...]`. |
| `missing-id` | Fatal / Error | Lệnh khởi tạo đối tượng nhưng không cung cấp bất kỳ định danh nào qua cả hai kênh. | Bổ sung tên định danh cho đối tượng để kho lưu trữ có thể lập chỉ mục. |
| `invalid-id` | Error | Tên định danh chứa ký tự đặc biệt bị cấm (`#`, `$`, `\`, `^`, `%`, dấu cách, hoặc ký tự điều khiển). | Đặt tên ID bằng chữ cái La-tinh không dấu, chữ số và dấu gạch nối (ví dụ: `alpha_1`, `tri-ABC`). |
| `duplicate-id` | Warning | Định danh tạo mới trùng với một đối tượng đã tồn tại trong phiên làm việc. | Đổi tên định danh mới, hoặc chấp nhận việc đối tượng cũ bị ghi đè hoàn toàn. |
| `unknown-id` | Error | Truy xuất thuộc tính từ một ID chưa từng được khởi tạo trong kho lưu trữ. | Kiểm tra lại thứ tự thực thi lệnh; đảm bảo lệnh tính toán chạy trước lệnh truy xuất `\TrigPrint`. |
| `wrong-object-kind` | Error | Dùng lệnh chuyên biệt của một schema này lên đối tượng của schema khác (ví dụ: vẽ tam giác bằng ID sóng). | Kiểm tra đối số `source=...` hoặc `id=...`, đảm bảo truyền đúng đối tượng tương thích. |
| `unknown-key` | Warning / Error | Nhập sai tên khóa tùy chọn trong danh sách `key-values` của module. | Tra cứu Bảng 3 trong tài liệu này để sửa lại chính xác chính tả của khóa. |
| `missing-required-key` | Error | Thiếu khóa bắt buộc để giải toán (ví dụ: giải tam giác mà chỉ cấp 2 yếu tố). | Cung cấp đầy đủ số lượng tham số đầu vào tối thiểu theo yêu cầu toán học. |
| `incompatible-option` | Error | Cấu hình các khóa mâu thuẫn nhau (ví dụ: vừa chỉ định `exact=true` vừa ép số làm tròn thô). | Loại bỏ một trong hai tùy chọn xung đột. |
| `invalid-angle-syntax` | Error | Biểu thức góc lượng giác không phân tích được cú pháp đại số hoặc chứa ký tự lạ. | Viết lại biểu thức góc theo chuẩn quy ước (ví dụ: `deg=150` hoặc `rad={5*pi/6}`). |
| `invalid-trig-value` | Error | Giá trị lượng giác vượt ngoài tập giá trị toán học (ví dụ: $\sin x = 2$ hoặc $\cos x = -1.5$). | Nhập giá trị hợp lệ trong đoạn $[-1, 1]$ đối với $\sin$ và $\cos$. |
| `undefined-trig-value` | Error | Truy vấn giá trị tại điểm kỳ dị tập xác định (ví dụ: tính $\tan 90^\circ$ hoặc $\cot 0^\circ$). | Kiểm tra tập xác định của hàm lượng giác trước khi truy xuất giá trị số học. |
| `invalid-triangle-data` | Error | Dữ liệu đầu vào vi phạm bất đẳng thức tam giác hoặc tổng 3 góc khác $180^\circ$. | Kiểm tra lại độ dài 3 cạnh ($a+b>c$) hoặc tổng 3 góc trong tam giác. |
| `ambiguous-ssa-triangle` | Warning | Trường hợp giải tam giác cạnh-cạnh-góc ($SSA$) cho ra 2 nghiệm hình khả dĩ. | Bổ sung thêm điều kiện ràng buộc góc tù/góc nhọn, hoặc xử lý cả 2 nghiệm. |
| `zero-denominator-extrema`| Error | Tìm cực trị của hàm lượng giác có mẫu số triệt tiêu bằng 0 trên miền khảo sát. | Thu hẹp đoạn khảo sát `domain` để tránh các điểm gián đoạn của phân thức. |
| `invalid-eq-syntax` | Error | Biểu thức phương trình lượng giác không đúng quy tắc toán học. | Kiểm tra lại chuỗi biểu thức phương trình, đảm bảo có dấu `=` và tên biến rõ ràng. |
| `invalid-interval-syntax`| Error | Cú pháp đoạn khảo sát sai định dạng (ví dụ: viết `0, 2pi` thay vì `[0, 2*pi]`). | Viết đúng định dạng ngoặc vuông hoặc tròn: `[a, b]`, `(a, b)`, `[a, b)`. |
| `insufficient-tf-candidates`| Error | Soạn câu hỏi Đúng/Sai nhưng cung cấp ít hơn 4 mệnh đề khẳng định. | Bổ sung đủ 4 ý khẳng định cho các mục a), b), c), d) trong `claims={...}`. |
| `short-answer-overflow` | Warning / Error | Kết quả câu trả lời ngắn vượt quá 4 ký tự quy định của phiếu trắc nghiệm. | Điều chỉnh tham số `precision` hoặc đổi đơn vị đo bài toán để kết quả $\le 4$ ký tự. |
| `protected-macro-target`| Fatal | Người dùng dùng `\TrigGet` trỏ đích lưu trữ vào một macro hệ thống cốt lõi (`\def`,...). | Đổi tên macro đích sang tiền tố an toàn của người dùng (ví dụ: `\myResult`). |

---

<a id="sec-8-pitfalls"></a>
## 8. Bẫy Thường gặp & Thực hành Chuẩn (Common Pitfalls & Best Practices)

Trong quá trình ứng dụng `fasttrig` vào các dự án sách giáo khoa, luận văn và đề thi thực tế, lập trình viên cần lưu ý các bẫy kỹ thuật tinh vi sau:

### 8.1. Quy tắc Mã loại Ký tự (Catcode Rules) Ngoài Khối `\ExplSyntaxOn`
* **Vấn đề:** Trong các tài liệu LaTeX thông thường, ký tự gạch dưới `_` có mã loại (catcode) là $8$ (toán học subscript). Khi người dùng gọi `\TrigPrint{my_angle.sin_display}`, nếu đặt trong chế độ văn bản thường mà không cẩn thận, LaTeX có thể báo lỗi `Missing $ inserted`.
* **Thực hành chuẩn:** Bộ phân tích `fasttrig-parser` đã chủ động chuẩn hóa catcode nội tại của đối số, do đó bạn có thể viết trực tiếp `\TrigPrint{my_obj.prop}` cả trong lẫn ngoài môi trường toán. Tuy nhiên, khi tự định nghĩa macro bao đóng mới chứa `_`, hãy luôn bọc đối số trong ngoặc nhọn `{}`.

### 8.2. Yêu cầu Đoạn Hữu hạn khi Khảo sát Hàm Tuần hoàn
* **Vấn đề:** Các hàm lượng giác $\sin, \cos, \tan$ có tính chất tuần hoàn vô hạn trên $\mathbb{R}$. Việc gọi các lệnh tìm nghiệm hoặc cực trị như `\TrigSolveEq` hoặc `\TrigExtrema` mà không giới hạn miền sẽ dẫn đến việc không thể xác định số nghiệm rời rạc.
* **Thực hành chuẩn:** Luôn chỉ định khóa `domain={[a, b]}` với khoảng cách hữu hạn (thường là một vài chu kỳ như `[0, 2*pi]`) khi cần đếm số nghiệm hoặc dựng bảng biến thiên.

### 8.3. Sự Khác biệt Tinh tế giữa `\TrigVal` và `\TrigPrint` (Lazy Warming)
* **Vấn đề:** 
  * `\TrigVal` được thiết kế thuần hàm để có thể khai triển tức thì (fully expandable), phục vụ tính toán số học lồng ghép trong `\fpeval` hoặc TikZ coordinate calculations. Do đó, `\TrigVal` **không thể** thực hiện các thao tác ghi (side-effects) như hâm nóng bộ nhớ đệm tính toán lười (`\fasttrig_store_warm:n`).
  * Ngược lại, `\TrigPrint` và `\TrigGet` là các hàm được bảo vệ (`protected`), tự động kích hoạt tiến trình tính toán trễ cho các trường phức tạp.
* **Thực hành chuẩn:** Nếu cần lấy giá trị số học thô của một trường tính toán trễ qua `\TrigVal`, hãy đảm bảo đã từng gọi một lệnh kích hoạt đối tượng trước đó, hoặc truy xuất các trường nguyên thủy (`*_val`).

### 8.4. Cơ chế Xóa và Ghi đè Payload (Atomic Payload Clearing)
* **Vấn đề:** Khi bạn gọi lại một lệnh với cùng một định danh `<id>` đã dùng:
  ```latex
  \TrigAngle{A}[deg=30]
  \TrigAngle{A}[deg=60]
  ```
* **Bản chất:** `fasttrig` thực hiện xóa sạch toàn bộ từ điển `prop` cũ của đối tượng `A` và khởi tạo lại từ đầu theo cơ chế giao dịch nguyên tử (Atomic Transaction). Bạn không bao giờ phải lo lắng về việc các trường thừa từ dữ liệu cũ bị rò rỉ sang dữ liệu mới.

### 8.5. Cơ chế Biên dịch Đơn Lượt (Single-Pass Execution)
* **Ưu điểm kiến trúc:** Khác với nhiều gói vẽ hình hoặc tính toán khác đòi hỏi phải biên dịch 2 đến 3 lần qua tập tin trung gian `.aux`, `fasttrig` thực thi toàn bộ thuật toán đại số và hình học nội vi trong bộ nhớ RAM ở **ngay lượt biên dịch đầu tiên (Single-Pass)**. Tài liệu luôn đạt trạng thái hội tụ tức thì, tiết kiệm thời gian build CI/CD.

### 8.6. Khả năng Tương thích Động cơ Biên dịch (`pdflatex`, `xelatex`, `lualatex`)
* `fasttrig` được viết 100% bằng chuẩn ngôn ngữ `expl3` nền tảng, hoàn toàn không phụ thuộc vào bất kỳ mô-đun Lua bên ngoài nào.
* Gói vận hành với độ ổn định tuyệt đối và cho kết quả giống hệt nhau trên cả 3 trình biên dịch phổ biến nhất hiện nay: `pdfLaTeX`, `XeLaTeX`, và `LuaLaTeX`. Khi sử dụng `XeLaTeX` hoặc `LuaLaTeX`, bạn chỉ cần khai báo thêm `fontspec` để hiển thị tiếng Việt trọn vẹn.

---
*Tài liệu Đặc tả API `fasttrig` hoàn tất kiểm toán tĩnh toàn diện — Sẵn sàng phục vụ triển khai xuất bản giáo dục.*
