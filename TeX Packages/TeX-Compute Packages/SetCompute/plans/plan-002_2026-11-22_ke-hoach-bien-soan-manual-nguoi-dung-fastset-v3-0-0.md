# KẾ HOẠCH BIÊN SOẠN BỘ TÀI LIỆU HƯỚNG DẪN SỬ DỤNG (`plan-011`)

## Xây Dựng Bộ Manual Người Dùng Toàn Diện Cho Gói LaTeX `fastset` (`v3.0.0`)

* **Mã kế hoạch:** `plan-011`
* **Ngày lập:** `2026-11-22`
* **Tài liệu nguồn đối chiếu (SSOT):** `fastset-api-reference.md` (`fastset` `v3.0.0`, phát hành `2026/11/22`)
* **Thư mục đầu ra mục tiêu:** `manuals/`
* **Quy tắc đặt tên bắt buộc:** `manuals/manual-<STT>_2026-11-22_<noi-dung>.md` (kèm tệp điều hướng tổng `manuals/README.md`)
* **Độ phủ cam kết:** $100\%$ **bề mặt API người dùng** — đầy đủ $40 / 40$ **lệnh LaTeX2e** ($21$ lệnh lõi/truy xuất + $19$ lệnh driver), $16$ **loại Payload (`kind`)**, $5$ **chủ đề TikZ (`preset`)**, $11$ **màu chuẩn**, $20$ **mã lỗi `l3msg`** và trọn bộ $7$ bẫy cú pháp thực tế.

---

## MỤC LỤC KẾ HOẠCH

1. [Triết lý Biên soạn & Chuẩn Mực Trình bày Sư phạm](#phan-1)
2. [Kiến trúc Bộ 8 Tập Manual & Quy ước Đặt tên Tệp](#phan-2)
3. [Ma trận Độ phủ $100\%$ Toàn bộ $40$ Lệnh Công khai](#phan-3)
4. [Đề cương Chi tiết Từng Tập Manual (`manual-01` đến `manual-08`)](#phan-4)
5. [Khuôn mẫu Bắt buộc Cho Mỗi Lệnh & Mỗi Ví dụ MWE](#phan-5)
6. [Quy trình Kiểm chứng Kỹ thuật & Biên dịch Đa Engine (`QA Gate`)](#phan-6)
7. [Lộ trình Thực thi Theo Sprint & Tiêu chí Nghiệm thu (`DoD`)](#phan-7)

---

<a id="phan-1"></a>
## Phần 1: Triết lý Biên soạn & Chuẩn Mực Trình bày Sư phạm

Khác với `fastset-api-reference.md` (tài liệu tra cứu kỹ thuật kiêm đặc tả tầng `expl3` dành cho nhà phát triển), bộ tài liệu trong thư mục `manuals/` được biên soạn dành riêng cho **người dùng cuối** (giáo viên Toán THCS/THPT, học sinh chuyên Toán, tác giả đề thi và tài liệu LaTeX) dựa trên **5 nguyên tắc vàng**:

1. **Tường lửa Khán giả Tuyệt đối (Zero `expl3` Noise):**
   * Tuyệt đối **không** đưa hàm nội bộ (`\fastset_*`, `\__fastset_*`), chữ ký `:nn`/`:nN`/`:NN`, hay thuật ngữ `prop`/`tl`/`AST` vào nội dung hướng dẫn người dùng.
   * Mọi cơ chế bên dưới (*Dual-Entry*, *Fail-Before-Commit*, *Lazy Analysis*, *Sweep-Line*, *Smart Context*, *Z-Order 5 lớp*) được giải thích trực quan bằng ngôn ngữ sư phạm dễ hiểu.

2. **Học Theo Cấp độ Tăng tiến (Progressive Disclosure — Chạy được ngay trong 60 giây):**
   * Mỗi lệnh bắt đầu bằng **1–2 dòng cú pháp tối giản nhất** đáp ứng ngay nhu cầu phổ thông, sau đó mới mở rộng bảng khóa tùy chọn và các chế độ nâng cao (tham số $m$, cực trị Fréchet, nhóm cuốn 4 góc Karnaugh, Beamer overlay).
   * Người đọc có thể nhảy thẳng vào đúng tập mình cần (Toán 10 Khoảng thực & Tham số $m$, Biểu đồ Ven, Mệnh đề & Lượng từ, hay Đề thi THPT 2025+) mà không cần đọc tuần tự cả 8 tập.

3. **Mọi Lệnh Đều Có Ví dụ Tự chạy (Copy–Paste Ready MWE):**
   * $100\%$ trong số $40$ lệnh đều có tối thiểu $1$ ví dụ LaTeX hoàn chỉnh (`\documentclass` $\to$ `\end{document}`), kèm **kết quả PDF dự kiến** chính xác và preamble tương thích 3 engine (`pdfLaTeX` dùng `\ifpdftex\usepackage[T5]{fontenc}\fi`, `XeLaTeX`/`LuaLaTeX` dùng `fontspec`).

4. **Cảnh báo Sớm Các Bẫy Thực tế Của `fastset v3.0.0` (Proactive Pitfall Callouts):**
   * Đặt hộp cảnh báo (`> [!WARNING]`, `> [!TIP]`) ngay tại đúng lệnh phát sinh bẫy:
     * Luôn bọc **`$\SetPrint{A}$`** trong chế độ toán học khi in tập hợp giữa văn bản (vì kết quả chứa `\infty`, `\cup`, `\varnothing`, `\overline{...}`).
     * Dùng dấu `;` phân cách hai đầu mút khoảng (`[1/2; 3/2)`), còn dấu `,` dùng tách các phần tử trong `elements`/`counts` (và bọc `{...}` quanh giá trị chứa `,`).
     * Cấm đặt ID trùng $5$ từ khóa tập số dự trữ (`R`, `Z`, `N`, `Q`, `empty`) và không ghi đè ID cũ (tính bất biến của Store).
     * Bắt buộc cung cấp `domain-m` bị chặn khi dùng `int-count(A \cap B) = k`, và chỉ giao `Z`/`N` với tập thực bị chặn trong `\SetEval`.
     * Nhấn mạnh đúng tên lệnh và tên khóa thực tế của bản phát hành `v3.0.0` (như `\SetTikzThemeDefine` / `\SetTikzThemeUse`, `mode=student|teacher` trong `\SetPrintTrueFalseItems`, `target=\macro` và `sep=,` trong `\SetFormatShortAnswer`).

5. **Trung thực $100\%$ Với Mã nguồn `fastset-api-reference.md` (Zero Hallucination):**
   * Không bịa thêm tùy chọn preamble trong `\usepackage{fastset}` (gói không nhận preamble options).
   * Mọi tên lệnh, tên khóa, giá trị mặc định và tên màu (`fsPrimary`..`fsHighlight`) khớp tuyệt đối với bảng kiểm kê trong `fastset-api-reference.md`.

---

<a id="phan-2"></a>
## Phần 2: Kiến trúc Bộ 8 Tập Manual & Quy ước Đặt tên Tệp

Bộ tài liệu gồm **01 tệp Mục lục Điều hướng Tổng (`manuals/README.md`)** và **08 tập Manual chuyên đề** tuân thủ chuẩn đặt tên `manual-<STT>_2026-11-22_<noi-dung>.md`:

```
manuals/
├── README.md                                                                       # Bản đồ 8 tập manual, lộ trình đọc theo vai trò & chỉ mục 40 lệnh
├── manual-01_2026-11-22_khoi-dong-nhanh-va-quy-tac-su-dung.md                      # Tập 1: Cài đặt, 3 mẫu Preamble, Bài thực hành 60 giây & 6 Quy tắc vàng
├── manual-02_2026-11-22_khoang-so-thuc-bat-phuong-trinh-tham-so-m-va-truy-xuat.md  # Tập 2: 9 lệnh — Khoảng thực, BPT, Tham số m & 3 lệnh Truy xuất
├── manual-03_2026-11-22_tap-huu-han-tap-con-de-cac-va-bieu-do-ven.md               # Tập 3: 6 lệnh — Tập hữu hạn, Lũy thừa, A ⊂ X ⊂ B, Đề-các & Ven
├── manual-04_2026-11-22_logic-menh-de-dieu-kien-luong-tu-va-karnaugh.md            # Tập 4: 6 lệnh — Mệnh đề, Tương đương/Suy diễn, ĐK Cần–Đủ, Lượng từ & Karnaugh
├── manual-05_2026-11-22_trinh-bay-tu-luan-bang-chan-tri-va-khao-thi-thpt-2025.md   # Tập 5: 9 lệnh — 6 lệnh Tự luận/Bảng chân trị + 3 lệnh Khảo thí THPT 2025+
├── manual-06_2026-11-22_do-hoa-tikz-theme-truc-so-thuc-va-tap-so.md                # Tập 6: 5 lệnh — Theme 3 tầng (5 Preset, 11 màu), Trục số thực, So sánh trục & Tháp tập số
├── manual-07_2026-11-22_do-hoa-tikz-ven-hasse-de-cac-karnaugh-va-toa-do.md         # Tập 7: 5 lệnh — Vẽ Ven, Hasse, Lưới Đề-các, Bìa Karnaugh & Xuất tọa độ
└── manual-08_2026-11-22_xu-ly-loi-bay-thuong-gap-va-tra-cuu-nhanh.md               # Tập 8: 20 Mã lỗi l3msg, 7+ Bẫy phổ biến, Sổ tay 16 Payload & 4 Kịch bản Tổng hợp
```

### Lộ trình Đọc Nhanh Theo Vai trò (Đưa vào `manuals/README.md`)

| Vai trò Người dùng | Lộ trình Đọc Đề xuất |
| :--- | :--- |
| **Giáo viên Toán 10 (Khoảng thực, Tham số $m$ & Biểu đồ Ven)** | `manual-01` $\to$ `manual-02` $\to$ `manual-03` $\to$ `manual-05` $\to$ `manual-06` |
| **Giáo viên Dạy Chương I — Mệnh đề, ĐK Cần–Đủ & Lượng từ** | `manual-01` $\to$ `manual-04` $\to$ `manual-05` (Bảng chân trị & Giải thích) $\to$ `manual-07` |
| **Giáo viên Soạn Đề thi THPT 2025+ (Phần II & Phần III)** | `manual-01` $\to$ `manual-02` (mục Truy xuất) $\to$ `manual-05` (mục Khảo thí) $\to$ `manual-08` |
| **Giảng viên Toán Rời rạc / Bồi dưỡng HSG & Slide Beamer** | `manual-01` $\to$ `manual-03` $\to$ `manual-04` (Karnaugh) $\to$ `manual-06` & `manual-07` |

---

<a id="phan-3"></a>
## Phần 3: Ma trận Độ phủ $100\%$ Toàn bộ $40$ Lệnh Công khai

Bảng phân bổ dưới đây khóa chặt $40 / 40$ lệnh vào $6$ tập chuyên môn (`manual-02` đến `manual-07`), bảo đảm $0$ lệnh bị bỏ sót:

| Tập Manual | Số lệnh | Danh sách Lệnh Phủ Toàn diện | Chuyên đề / Thành phần Kèm theo |
| :--- | :---: | :--- | :--- |
| **`manual-01`** | *(Nền tảng)* | *(Bài thực hành 60 giây với `\SetFromIneq`, `\SetEval`, `\SetPrint`, `\SetTikzCompareLines`)* | 3 mẫu Preamble (`pdfLaTeX` T5, `XeLaTeX`/`LuaLaTeX`), 6 quy tắc vàng (Math mode, `;` vs `,`, $5$ ID cấm, bất biến, Smart Context) |
| **`manual-02`** | **9** | `\SetReal`, `\SetEval`, `\SetRelation`, `\SetFromIneq`, `\SetParamInterval`, `\SetParamCondition`, `\SetVal`, `\SetPrint`, `\SetGet` | Chuẩn hóa khoảng tôpô (đơn tử, mở/đóng, `QuadRad`), giải BPT bậc $\le 2$/trị tuyệt đối/phân thức, 5 dạng tham số $m$, giao $\mathbb{Z}/\mathbb{N}$, 3 cách truy xuất |
| **`manual-03`** | **6** | `\SetFinite`, `\SetPowerSet`, `\SetBetween`, `\SetCartesian`, `\SetVenn`, `\SetVennCount` | Set-Builder, $2^{50}$ không tràn, lọc `include`/`exclude`/`size`, $A \subseteq X \subseteq B$, 6 cờ quan hệ nhị phân, Ven 2–3 tập (`exact` & `bounds` Fréchet) |
| **`manual-04`** | **6** | `\LogicExpr`, `\LogicEquiv`, `\LogicTransform`, `\LogicCondition`, `\LogicQuantifier`, `\LogicKarnaugh` | $2^n$ hàng ($1..4$ biến), DNF/CNF, tương đương & suy diễn + phản ví dụ, 5 phép biến đổi AST, ĐK cần/đủ/cần và đủ, lượng từ trên tập hữu hạn & $\mathbb{R}$ ($\Delta=0$), Quine–McCluskey |
| **`manual-05`** | **9** | `\SetPrintSteps`, `\SetPrintVennReport`, `\SetPrintElements`, `\SetPrintBetween`, `\LogicPrintTruthTable`, `\LogicExplain`, `\SetBuildTrueFalse`, `\SetPrintTrueFalseItems`, `\SetFormatShortAnswer` | Lời giải tự luận chuẩn SGK, 3 bộ nhãn chân trị (`ds`/`tf`/`10`), sinh đề 4 mức `NB`–`VDC` theo `topic`/`seed`, `mode=student\|teacher`, chuẩn hóa 4 ô với `target=\macro` |
| **`manual-06`** | **5** | `\SetTikzThemeDefine`, `\SetTikzThemeUse`, `\SetTikzNumberLine`, `\SetTikzCompareLines`, `\SetTikzNumberHierarchy` | 5 Preset, 11 màu `fs*`, `bg=none` không đè nền, Z-Order 5 lớp, `rank` vs `linear`, ngoặc `vn` vs `dot`, so le nhãn, Beamer fallback & Tháp tập số $\mathbb{N}^* \subset \dots \subset \mathbb{R}$ |
| **`manual-07`** | **5** | `\SetTikzVenn`, `\SetTikzHasse`, `\SetTikzCartesian`, `\LogicTikzKarnaugh`, `\SetTikzExportCoords` | Tô miền Ven theo biểu thức logic + halo, Hasse theo tầng lực lượng, lưới Đề-các tô cặp `relation`, bìa Karnaugh nhóm cuốn 4 góc, xuất `\coordinate (<prefix>ep<k>)` |
| **`manual-08`** | *(Tổng hợp)* | *(Đối chiếu toàn bộ $40$ lệnh)* | Từ điển $20$ mã lỗi `l3msg` (Sai $\to$ Đúng), Checklist $7+$ bẫy phổ biến, Sổ tay $16$ loại Payload (`kind`), $4$ kịch bản End-to-End |
| **TỔNG CỘNG** | **$40 / 40$** | **Độ phủ $100\%$ lệnh công khai `fastset` `v3.0.0`** | **Độ phủ $100\%$ Preset, Màu `fs*`, Payload & Mã lỗi** |

---

<a id="phan-4"></a>
## Phần 4: Đề cương Chi tiết Từng Tập Manual (`manual-01` đến `manual-08`)

### Tập 1 — `manuals/manual-01_2026-11-22_khoi-dong-nhanh-va-quy-tac-su-dung.md`
* **Mục tiêu:** Đưa người dùng từ chưa biết gì đến biên dịch thành công tài liệu đầu tiên trong $5$ phút và nắm chắc các quy ước cốt lõi của `fastset`.
* **Nội dung chi tiết:**
  1. **Giới thiệu nhanh `fastset v3.0.0`:** Chạy thuần TeX (không cần `--shell-escape`, không cần Lua rời), tương thích $3$ engine, không nhận tùy chọn trong `\usepackage{fastset}`.
  2. **Chọn Engine & 3 Mẫu Preamble Copy–Paste:**
     * Mẫu 1: `XeLaTeX` / `LuaLaTeX` (`fontspec` cho Unicode tiếng Việt).
     * Mẫu 2: Đa engine tự động (`iftex` với `\ifpdftex\usepackage[T5]{fontenc}\fi`).
     * Mẫu 3: Preamble kèm khai báo theme dùng chung (`\SetTikzThemeDefine` + `\SetTikzThemeUse`).
  3. **Bài thực hành 60 giây đầu tiên:** Giải BPT $\frac{x-1}{x+2} \ge 0$ và $[-2; 4)$ $\to$ lấy giao $\to$ in kết quả bằng `$\SetPrint{...}$` + đếm số nguyên $\to$ vẽ chồng 3 trục số bằng `\SetTikzCompareLines`.
  4. **Sáu quy tắc vàng để dùng `fastset` không bao giờ lỗi:**
     * *Quy tắc 1 — Dual-Entry:* `\SetReal{A}[expr=...]` tương đương `\SetReal[id=A, expr=...]`.
     * *Quy tắc 2 — Luôn bọc `$\SetPrint{A}$` trong Math Mode:* Giải thích vì sao kết quả tập hợp chứa `\infty`, `\cup`, `\varnothing` cần dấu `$ ... $`.
     * *Quy tắc 3 — Phân biệt dấu `;` (khoảng) và dấu `,` (danh sách khóa/phần tử):* Luôn bọc `{...}` quanh `expr`, `elements`, `counts`, `samples`.
     * *Quy tắc 4 — Đặt tên ID & 5 từ khóa tập số bị cấm:* Chỉ dùng `[A-Za-z][A-Za-z0-9_-]*`, cấm đặt tên `R`, `Z`, `N`, `Q`, `empty`; ID là bất biến (`duplicate-id`) và có *Fail-Before-Commit*.
     * *Quy tắc 5 — Miền bị chặn khi đếm nguyên:* Giải thích quy định chống treo vòng lặp cho `A \cap Z` và `int-count(A \cap B) = k`.
     * *Quy tắc 6 — Smart Context TikZ:* Tự mở `tikzpicture` khi đứng ngoài và vẽ trực tiếp trong `tikzpicture` có sẵn (nên kèm `bg=none` khi lồng).

### Tập 2 — `manuals/manual-02_2026-11-22_khoang-so-thuc-bat-phuong-trinh-tham-so-m-va-truy-xuat.md`
* **Mục tiêu:** Làm chủ $6$ lệnh đại số khoảng thực / bất phương trình / tham số $m$ và $3$ lệnh truy xuất dữ liệu dùng cho toàn bộ gói.
* **Nội dung chi tiết:**
  1. **Phần A — Tập con của $\mathbb{R}$ & Phép toán (`\SetReal`, `\SetEval`, `\SetRelation`):**
     * Nhập khoảng, đoạn, nửa khoảng, tập đơn tử $\{3\}$, `R`, `empty`, đầu mút phân số và căn thức `sqrt(2)`; minh họa các ca biên tinh vi $(-\infty; 3] \cap [3; +\infty) = \{3\}$ vs $(-\infty; 3) \cap [3; +\infty) = \varnothing$, $(1; 3) \cup [3; 5) = (1; 5)$ vs $(1; 3) \cup (3; 5)$.
     * Phép toán tổng hợp `\SetEval`: `\cup`, `\cap`, `\setminus`, `\Delta`, `C(...)`, `\sim`, tùy chỉnh `universe=`, và giao tập số nguyên `A \cap Z`, `A \cap N`, `A \cap N*` (cảnh báo `unbounded-finite-operation` khi $A$ không bị chặn).
     * Kiểm tra quan hệ `\SetRelation`: `type=subset|equal|disjoint`, đọc `holds`.
  2. **Phần B — Giải Bất phương trình sang Khoảng (`\SetFromIneq`):**
     * Bậc 1, bậc 2 (kể cả $\Delta = 0$ và nghiệm vô tỉ căn bậc hai), giá trị tuyệt đối `abs(...)`, phân thức `(P(x))/(Q(x)) >= 0` (nhấn mạnh mút mẫu số **luôn mở**!), và hệ nối bằng `and`/`or`.
  3. **Phần C — Bài toán Khoảng chứa Tham số $m$ (`\SetParamInterval`, `\SetParamCondition`):**
     * Khai báo đầu mút tuyến tính `[m+5; 2m-1]` và tác dụng của khóa `require-nonempty=true` (mặc định `false`).
     * Minh họa trọn bộ $5$ dạng điều kiện `cond=`: `A \cap B = empty` / `!= empty`, `A \subset B`, `is-interval(A \cup B)`, `length(A \cap B) = L`, và `int-count(A \cap B) = k` (bắt buộc kèm `domain-m` bị chặn!).
  4. **Phần D — Bộ Ba Truy xuất (`\SetVal`, `\SetPrint`, `\SetGet`):**
     * Bảng so sánh 3 lệnh: `\SetVal{id.field}` hoặc `\SetVal[id=..., field=...]` (mở rộng hoàn toàn, tự kích hoạt Lazy Analysis, trả chuỗi rỗng nếu `id` không tồn tại), `\SetPrint{id}[fmt=tex|raw, sep=semicolon|comma]` (nhớ bọc `$...$`), `\SetGet{id.field}[into=\macro]` (cảnh báo `protected-macro-target`).

### Tập 3 — `manuals/manual-03_2026-11-22_tap-huu-han-tap-con-de-cac-va-bieu-do-ven.md`
* **Mục tiêu:** Làm chủ $6$ lệnh Tập hợp hữu hạn, Tập con, Quan hệ nhị phân và Biểu đồ Ven thực tế Toán 10.
* **Nội dung chi tiết:**
  1. **Tập hữu hạn (`\SetFinite`):** Chế độ liệt kê `elements={...}` (tự sắp xếp và khử trùng khi `sort=true`) và chế độ Set-Builder `rule={x \in Z : x^2 <= 4 and x != 0}`.
  2. **Tập lũy thừa $\mathcal{P}(A)$ (`\SetPowerSet`):** Tính chính xác lực lượng tới $2^{50} = 1125899906842624$ không tràn số, tự liệt kê `subsets` khi $|A| \le 10$, kết hợp bộ lọc `size=`, `proper-only=true`, `include={...}`, `exclude={...}`.
  3. **Tập trung gian $A \subseteq X \subseteq B$ (`\SetBetween`):** Chọn `lower`, `upper`, lọc `size=`, đặt biên ngặt `strict-lower=true` / `strict-upper=true`, và xử lý an toàn trường hợp $A \not\subseteq B$ (`is_valid=false`, `card=0`).
  4. **Tích Đề-các & Quan hệ nhị phân (`\SetCartesian`):** Cú pháp `relation={a <= b}` (hỗ trợ `=`, `!=`, `<`, `<=`, `>`, `>=`, `a+b=k`, `(a+b) mod k = r`, `a | b`) và đọc đủ $6$ cờ `is_reflexive`, `is_symmetric`, `is_antisymmetric`, `is_transitive`, `is_equivalence`, `is_partial_order`.
  5. **Biểu đồ Ven từ tập phần tử (`\SetVenn`) & Bài toán Đếm thực tế (`\SetVennCount`):**
     * `\SetVenn`: nhận 2 hoặc 3 tập `\SetFinite` + `universe=`, đọc `region.<mask>.card` và `region.<mask>.elements`.
     * `\SetVennCount`: đối chiếu `mode=exact` (bài 45 học sinh lớp 10A 3 môn Toán–Lý–Hóa; cảnh báo `inconsistent-venn-counts` khi dữ liệu sinh miền âm) và `mode=bounds` (tính cận Fréchet `inter_min`, `inter_max`, `union_min`, `union_max`, `neither_min`, `neither_max`).

### Tập 4 — `manuals/manual-04_2026-11-22_logic-menh-de-dieu-kien-luong-tu-va-karnaugh.md`
* **Mục tiêu:** Làm chủ trọn bộ $6$ lệnh phân hệ Logic Mệnh đề, Điều kiện Cần–Đủ, Lượng từ $\forall, \exists$ và Bìa Karnaugh.
* **Nội dung chi tiết:**
  1. **Biểu thức Logic & Bảng chân trị (`\LogicExpr`):** Thứ tự ưu tiên $6$ phép toán (`\neg` $>$ `\land` $>$ `\lor` $>$ `xor` $>$ `=>` $>$ `<=>`), tối đa $4$ biến (vượt ngưỡng báo `too-many-logic-vars`), bật `normal-forms=true` lấy `dnf`/`cnf`, đọc `truth_vector` (thứ tự chuẩn SGK giảm dần) và `classification` (`tautology`, `contradiction`, `contingency`).
  2. **Kiểm chứng Tương đương & Suy diễn (`\LogicEquiv`):** `mode=equiv` (`lhs`, `rhs` — De Morgan, phản đảo) vs `mode=infer` (`premises`, `conclusion` — Modus Ponens, Modus Tollens), đọc `is_equiv`, `is_valid` và hàng vi phạm `counterexample`.
  3. **Biến đổi Mệnh đề (`\LogicTransform`):** Minh họa đủ $5$ phép `op` (`negate`, `converse`, `inverse`, `contrapositive`, `demorgan` — lưu ý `converse`/`inverse`/`contrapositive` yêu cầu biểu thức gốc là phép kéo theo `=>`, nếu không báo `incompatible-option`).
  4. **Điều kiện Cần, Đủ, Cần và Đủ (`\LogicCondition`):** Giải tự động $T_P, T_Q$ trên `domain = R | [a;b] | {...}`, đọc `condition_type` (`sufficient-and-necessary`, `sufficient-only`, `necessary-only`, `neither`) và 2 phản ví dụ `counterexample_pq`, `counterexample_qp`.
  5. **Mệnh đề Chứa Lượng từ (`\LogicQuantifier`):** Nhập `quant=forall|exists`, tự động lập phủ định `neg_tex` (đổi lượng từ và đảo dấu quan hệ), kiểm chứng chân trị chính xác trên tập hữu hạn lẫn toàn trục $\mathbb{R}$ (minh họa rõ ca nghiệm kép $x^2 - 2x + 1 > 0$ có `counterexample = 1`!).
  6. **Rút gọn Hàm Boole bằng Bìa Karnaugh (`\LogicKarnaugh`):** Nhập `vars={A,B,C,D}` + `minterms={0,2,8,10}` hoặc `expr={...}`, đọc `group_count` và biểu thức tối thiểu `simplified_tex` (như $\overline{B}\overline{D}$).

### Tập 5 — `manuals/manual-05_2026-11-22_trinh-bay-tu-luan-bang-chan-tri-va-khao-thi-thpt-2025.md`
* **Mục tiêu:** Hướng dẫn giáo viên xuất nhanh lời giải tự luận chuẩn SGK, bảng chân trị và bộ đề Khảo thí THPT 2025+.
* **Nội dung chi tiết:**
  1. **Bốn lệnh Xuất lời giải & Liệt kê Tập hợp (`\SetPrintSteps`, `\SetPrintVennReport`, `\SetPrintElements`, `\SetPrintBetween`):**
     * `\SetPrintSteps`: tự thích nghi cho `real-set`, `param-cond`, `finite-set`.
     * `\SetPrintVennReport`: xuất công thức cộng / Fréchet kèm bảng kê miền nguyên tử.
     * `\SetPrintElements` (`sep={;~}`) và `\SetPrintBetween` (`max-items=16`).
  2. **Hai lệnh Trình bày Logic (`\LogicPrintTruthTable`, `\LogicExplain`):**
     * `\LogicPrintTruthTable`: minh họa đủ 3 bộ ký hiệu `labels=ds` (`Đ`/`S`), `tf` (`T`/`F`), `10` (`1`/`0`), cột kết quả in đậm.
     * `\LogicExplain`: xuất lập luận tiếng Việt cho `logic-condition`, `logic-quantifier`, `logic-equiv` và `logic-transform`.
  3. **Hệ thống Khảo thí THPT 2025+ (`\SetBuildTrueFalse`, `\SetPrintTrueFalseItems`, `\SetFormatShortAnswer`):**
     * `\SetBuildTrueFalse{<id>}[topic=real|finite|logic|mixed, seed=1]`: sinh tất định 4 câu `NB`–`TH`–`VD`–`VDC`.
     * `\SetPrintTrueFalseItems{<id>}[mode=student|teacher, layout=1col|2col]`: nhấn mạnh `mode=student` ẩn tuyệt đối đáp án và mức độ, `mode=teacher` hiện đáp án & lời giải.
     * `\SetFormatShortAnswer{<val>}[target=\macro, decimals=2, sep=,]`: làm tròn nửa ra xa $0$, chuẩn hóa `-0` $\to$ `0`, kiểm tra $\le 4$ ký tự và giữ nguyên `\macro` nếu gặp lỗi `short-answer-overflow`.

### Tập 6 — `manuals/manual-06_2026-11-22_do-hoa-tikz-theme-truc-so-thuc-va-tap-so.md`
* **Mục tiêu:** Làm chủ hệ thống Theme 3 tầng và $3$ lệnh vẽ trực quan hóa Trục số thực & Hệ thống Tập số.
* **Nội dung chi tiết:**
  1. **Kiến trúc Z-Order 5 Lớp & Theme Engine (`\SetTikzThemeDefine`, `\SetTikzThemeUse`):**
     * Bảng $5$ Preset (`sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark`) và $11$ tên màu công khai (`fsPrimary`, `fsSecondary`, `fsAccent`, `fsKeep`, `fsDiscard`, `fsGrid`, `fsText`, `fsBg`, `fsShadeA`, `fsShadeB`, `fsHighlight`).
     * Cách tạo theme con bằng `\SetTikzThemeDefine{chalkboard}[parent=blueprint-dark, bg=none, ...]` và kích hoạt toàn cục bằng `\SetTikzThemeUse{chalkboard}` (nhấn mạnh quy tắc `bg=none` không đè nền khi nhúng trong khung sẵn).
  2. **Trục số thực đơn (`\SetTikzNumberLine`):** Đối chiếu `scale-mode=rank` (chống dính nhãn khi có mút $-100, 2, \frac{5}{2}, 50$) vs `linear`; đối chiếu `bracket-style=vn` (ngoặc `[ ] ( )` chuẩn SGK VN) vs `dot` (chấm `● ○` quốc tế); tùy chọn `stagger-labels`, `show-discard`, `width`.
  3. **So sánh 2–4 Trục số Gióng dọc (`\SetTikzCompareLines`):** Truyền danh sách `{A, B, AB}` để đặt trên cùng 1 thang `rank` kèm đường gióng nét đứt (`row-gap=1.1`), và trình chiếu `step=beamer` (tự hạ cấp an toàn khi chạy trên `article` không lỗi `\only`).
  4. **Tháp Bao hàm Hệ thống Tập số (`\SetTikzNumberHierarchy`):** Vẽ 5 hộp lồng nhau $\mathbb{N}^* \subset \mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$ và tự động chấm đúng miền cho danh sách `samples={3, 0, -2, 1/2, sqrt(2)}`.

### Tập 7 — `manuals/manual-07_2026-11-22_do-hoa-tikz-ven-hasse-de-cac-karnaugh-va-toa-do.md`
* **Mục tiêu:** Làm chủ $5$ lệnh vẽ Biểu đồ Ven, Biểu đồ Hasse, Lưới Đề-các, Bìa Karnaugh và Kỹ thuật xuất tọa độ tích hợp TikZ thuần.
* **Nội dung chi tiết:**
  1. **Biểu đồ Ven 2–3 Tập (`\SetTikzVenn`):** Tự tô miền theo biểu thức logic `shade={...}` (như `A \cap B`, `(T \cup L) \setminus H`) bằng `\clip` + `even odd rule`, bật `show-counts=true` (có halo sạch), chỉnh `radius=1.45`.
  2. **Biểu đồ Hasse Tập con (`\SetTikzHasse`):** Vẽ trực tiếp từ `\SetPowerSet` hoặc `\SetBetween`, tinh chỉnh `xgap=1.6`, `ygap=1.1`.
  3. **Lưới Tích Đề-các (`\SetTikzCartesian`):** Vẽ lưới $A \times B$ với `step=0.85` và tô nổi bật các cặp thỏa mãn quan hệ `relation`.
  4. **Bìa Karnaugh 2–4 Biến (`\LogicTikzKarnaugh`):** Vẽ lưới mã Gray (`cell=0.85`) kèm vòng bo nhóm rút gọn tối thiểu (minh họa rõ ca nhóm cuốn 4 góc cho `minterms={0,2,8,10}`).
  5. **Xuất Tọa độ & Smart Context (`\SetTikzExportCoords`):** Hướng dẫn đặt `\SetTikzNumberLine{A}[bg=none]` và `\SetTikzExportCoords{A}[prefix=a_, width=10]` bên trong `\begin{tikzpicture}...\end{tikzpicture}` để lấy `\coordinate (a_ep1)`, `(a_ep2)` vẽ thêm mũi tên và chú thích bằng TikZ thuần.

### Tập 8 — `manuals/manual-08_2026-11-22_xu-ly-loi-bay-thuong-gap-va-tra-cuu-nhanh.md`
* **Mục tiêu:** Sổ tay tra cứu lỗi tức thì và tài liệu tổng hợp cuối cùng cho gói `fastset v3.0.0`.
* **Nội dung chi tiết:**
  1. **Từ điển $20$ Mã lỗi `l3msg` Cho Người dùng:** Phân thành $4$ nhóm (Định danh & Khóa; Khoảng, BPT & Số học; Hữu hạn, Ven & Logic; Khảo thí & Bảo vệ Macro) — mỗi lỗi gồm **Thông báo gốc** $\to$ **Nguyên nhân** $\to$ **Đoạn mã Sai vs Sửa Đúng**.
  2. **Checklist $7+$ Bẫy Phổ biến & Mẹo Thực hành Chuẩn:** Diễn giải chi tiết toàn bộ Mục 8 của `fastset-api-reference.md` (Math mode cho `$\SetPrint{A}$`, khoảng trắng trong `\ExplSyntaxOn`, dấu `;` vs `,`, bất biến ID, miền bị chặn cho `Z`/`N` & `int-count`, Smart Context + `bg=none`, Beamer fallback trên `article`).
  3. **Sổ tay Thuộc tính Nhanh Cho $16$ Loại Payload (`kind`):** Bảng tra cứu gọn các trường `<id>.<field>` thiết thực nhất dùng với `\SetVal` và `\SetGet`.
  4. **4 Kịch bản Thực chiến Tổng hợp (End-to-End Recipes):**
     * *Kịch bản A (Toán 10 — BPT, Khoảng & Chồng 3 Trục):* `\SetFromIneq` $\to$ `\SetEval` $\to$ `\SetPrintSteps` $\to$ `\SetTikzCompareLines`.
     * *Kịch bản B (Toán 10 — Tham số $m$ & Khảo thí THPT 2025+):* `\SetParamInterval` + `\SetParamCondition` (`\subset`, `length=L`, `int-count=k`) + `\SetBuildTrueFalse` + `\SetPrintTrueFalseItems` (`student`/`teacher`) + `\SetFormatShortAnswer`.
     * *Kịch bản C (Toán 10 — Ven 3 Tập, Cực trị Fréchet & Tập $A \subseteq X \subseteq B$):* `\SetVennCount` (`exact` & `bounds`) + `\SetTikzVenn` + `\SetBetween` + `\SetTikzHasse`.
     * *Kịch bản D (Logic & Toán Rời rạc):* `\LogicCondition` + `\LogicQuantifier` ($\Delta=0$ trên $\mathbb{R}$) + `\LogicPrintTruthTable` + `\LogicKarnaugh` (nhóm cuốn 4 góc) + `\LogicTikzKarnaugh`.

---

<a id="phan-5"></a>
## Phần 5: Khuôn mẫu Bắt buộc Cho Mỗi Lệnh & Mỗi Ví dụ MWE

Mọi lệnh trong `manual-02` đến `manual-07` **bắt buộc** tuân theo khung $6$ phần nhất quán:

1. **Tiêu đề & Mục đích 1 câu:** Tên lệnh + tác vụ cốt lõi + ghi chú cú pháp (*Dual-Entry* hoặc *Chuyên biệt*).
2. **Cú pháp chuẩn:** 1 dòng gọn dùng ngay + 1 khối đầy đủ các khóa thường dùng.
3. **Bảng Khóa Tham số (`Keys`) Dễ hiểu:** Cột `Khóa` | `Giá trị nhận` | `Mặc định` | `Giải thích thực tế cho người dùng` (in đậm khóa **bắt buộc**).
4. **Thuộc tính hay dùng nhất sau khi chạy:** Liệt kê $4$–$8$ trường `<id>.<field>` thực tế nhất (dẫn chiếu `manual-08` cho bảng đầy đủ).
5. **Ví dụ Tự chạy (Copy–Paste MWE) & Kết quả PDF Dự kiến:** Tài liệu LaTeX hoàn chỉnh, tương thích 3 engine, bọc đúng `$\SetPrint{...}$`, kèm kết quả đối chiếu chính xác.
6. **Hộp Mẹo / Cảnh báo (`> [!TIP]` / `> [!WARNING]`):** Chỉ rõ ngay các bẫy đặc thù liên quan đến lệnh đó.

---

<a id="phan-6"></a>
## Phần 6: Quy trình Kiểm chứng Kỹ thuật & Biên dịch Đa Engine (`QA Gate`)

Trước khi nghiệm thu mỗi Sprint, bắt buộc vượt qua đủ $4$ bước kiểm soát chất lượng:

1. **Kiểm toán Độ phủ ($100\%$ Coverage Audit):**
   * Xác minh `manual-02`..`manual-07` phủ đủ $40 / 40$ **lệnh công khai**, $16 / 16$ **loại Payload**, $5 / 5$ **preset**, $11 / 11$ **màu `fs*`** và $20 / 20$ **mã lỗi `l3msg`** theo `fastset-api-reference.md`.
2. **Kiểm toán Chống Lệch chuẩn (`Spec-Sync Audit`):**
   * Rà soát không bị lẫn tên lệnh/khóa của bản thiết kế cũ (đặc biệt xác minh: dùng đúng `\SetTikzThemeDefine`/`\SetTikzThemeUse`, `mode=student|teacher` trong `\SetPrintTrueFalseItems`, `target=\macro` và `sep=,` trong `\SetFormatShortAnswer`, `require-nonempty` mặc định `false`, `op` mặc định `demorgan` ở `\LogicTransform`, và luôn bọc `$\SetPrint{...}$` trong math mode).
3. **Trích xuất & Biên dịch Thử Toàn bộ Ví dụ MWE trên 3 Engine (`Multi-Engine Compile Check`):**
   * Trích toàn bộ khối ```` ```latex ```` hoàn chỉnh trong $8$ tập manual và biên dịch thực tế trên `pdfLaTeX`, `XeLaTeX` và `LuaLaTeX` với gói `fastset v3.0.0`.
   * Yêu cầu: $0$ lỗi biên dịch, $0$ lỗi `fastset` ngoài ý muốn (trừ mẫu minh họa lỗi ở `manual-08`), và toàn bộ giá trị kết quả khớp $100\%$ với thực thi thật.
4. **Kiểm tra Liên kết & Định dạng (`Link & Formatting Audit`):**
   * Xác minh $100\%$ neo `#anchor` giữa `manuals/README.md` và $8$ tập manual; toàn bộ công thức toán dùng LaTeX `$ ... $` / `$$ ... $$`; sạch bóng mã nội bộ `expl3`.

---

<a id="phan-7"></a>
## Phần 7: Lộ trình Thực thi Theo Sprint & Tiêu chí Nghiệm thu (`DoD`)

### 7.1. Lộ trình Thực thi 4 Sprint Cuốn chiếu

| Sprint | Sản phẩm Bàn giao trong `manuals/` | Số lệnh phủ | Mốc Kiểm tra (Checkpoint) |
| :--- | :--- | :---: | :--- |
| **Sprint 1 — Nền tảng, Khoảng, Tham số $m$ & Truy xuất** | `manuals/README.md` (khung), `manual-01_2026-11-22_...md`, `manual-02_2026-11-22_...md` | $9 / 40$ | Biên dịch sạch mọi MWE Tập 1 & 2 trên 3 engine; xác minh đủ ca biên tôpô, BPT phân thức mút mở, 5 dạng tham số $m$ và `$\SetPrint{...}$`. |
| **Sprint 2 — Tập Hữu hạn, Ven & Logic Mệnh đề** | `manual-03_2026-11-22_...md`, `manual-04_2026-11-22_...md` | $+12 \to 21 / 40$ | Biên dịch sạch mọi MWE Tập 3 & 4; khớp `card=4` cho `Between`, $2^{50}$ không tràn, Ven 45 HS & Fréchet, ĐK cần–đủ, lượng từ $\Delta=0$ và Karnaugh $\overline{B}\overline{D}$. |
| **Sprint 3 — Tự luận, Khảo thí 2025+ & Đồ họa TikZ** | `manual-05_2026-11-22_...md`, `manual-06_2026-11-22_...md`, `manual-07_2026-11-22_...md` | $+19 \to 40 / 40$ | Biên dịch sạch mọi MWE bảng chân trị (`ds`/`tf`/`10`), đề `student`/`teacher`, trả lời ngắn `target=\macro`, 10 lệnh TikZ (đủ 5 preset, Tháp tập số, Beamer fallback, nhóm cuốn Karnaugh). |
| **Sprint 4 — Xử lý lỗi, Tra cứu & QA Tổng** | `manual-08_2026-11-22_...md`, hoàn thiện `manuals/README.md`, chạy 4 bước QA Gate | $40 / 40$ ($100\%$) | Đủ $20$ mã lỗi `l3msg`, $16$ Payload, $4$ kịch bản End-to-End biên dịch `0` lỗi trên cả 3 engine TeX. |

### 7.2. Tiêu chí Nghiệm thu Cuối cùng (`Definition of Done`)

* [ ] Toàn bộ $8$ tệp manual trong `manuals/` tuân thủ chính xác quy tắc đặt tên `manual-<STT>_2026-11-22_<noi-dung>.md` cùng tệp chỉ mục `manuals/README.md`.
* [ ] Đạt độ phủ $40 / 40$ **lệnh công khai ($100\%$)**, $16 / 16$ **loại Payload**, $5 / 5$ **preset TikZ**, $11 / 11$ **màu `fs*`** và $20 / 20$ **mã lỗi `l3msg`**.
* [ ] Khớp $100\%$ tên lệnh, tên khóa và mặc định thực tế trong `fastset-api-reference.md`; không lẫn mã nội bộ `expl3` vào hướng dẫn người dùng.
* [ ] $100\%$ ví dụ MWE tự chạy trong cả $8$ tập manual biên dịch `0` lỗi trên `pdfLaTeX`, `XeLaTeX` và `LuaLaTeX`, kết quả khớp hoàn toàn bản phát hành `fastset v3.0.0`.
* [ ] Mọi liên kết chéo, mục lục 2 cấp và định dạng trình bày sạch đẹp, trực quan và dễ sử dụng.