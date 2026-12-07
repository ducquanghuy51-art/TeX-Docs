# Tập 4: Toán Tài chính Chuyên đề 12.3

[← Tập 3: Dãy số, Giới hạn & Quy nạp](manual-03_2026-11-22_day-so-truy-hoi-sai-phan-gioi-han-va-quy-nap.md) · [Mục lục Tổng](README.md) · [Tập 5: Bảng biểu, Lời giải & Khảo thí →](manual-05_2026-11-22_bang-bieu-loi-giai-sgk-va-khao-thi-thpt-2025.md)

---

## Quy ước Chung của Nhóm Lệnh Tài chính (`\Fin*`)

1. **Thoát dấu phần trăm:** Luôn viết `rate=6\%` hoặc `rate=0.06` (không viết `rate=6%`).
2. **Đơn vị & Làm tròn:** Mặc định `currency=VND` và `round-to=1` (làm tròn từng đồng). Có thể đổi sang `round-to=1000` (làm tròn nghìn đồng) hoặc `round-to=0.01` (với `USD` / triệu đồng).
3. **Bài toán xuôi vs Bài toán ngược:**
   * Truyền đủ các tham số đầu vào $\to$ tính kết quả cuối kỳ (`final_amount`, `total_interest`).
   * Truyền thêm `target=<số tiền mục tiêu>` và **bỏ trống đúng 1 ẩn** (`principal`, `deposit`, `rate`, hoặc `years`/`months`) $\to$ tự động giải ngược ẩn đó (`solved_var`, `solved_value`).
4. **In tiền tệ chuẩn VNĐ:** Dùng `\SeqPrint{<id>.<prop>}[fmt=money]` để tự động chèn dấu chấm phân cách hàng nghìn (ví dụ `133.822.558`).

---

## 1. `\FinSimple` — Lãi đơn ($A = P(1 + rt)$)

* **Mục đích:** Tính số tiền cuối kỳ và tổng lãi theo thể thức lãi đơn, hỗ trợ giải ngược tìm vốn gốc $P$, lãi suất $r$ hoặc thời gian $t$. *(Cú pháp: Dual-Entry)*

#### Cú pháp chuẩn
```latex
\FinSimple{fs1}[principal=100000000, rate=6\%, years=3]
\FinSimple{fs2}[rate=6\%, years=3, target=118000000]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| **`id`** | Tên định danh | *(từ `{id}`)* | **Bắt buộc**. |
| `principal` | Số tiền vốn $P$ | *(rỗng)* | Vốn ban đầu (bỏ trống khi giải ngược tìm $P$). |
| `rate` | Lãi suất (vd. `6\%`) | *(rỗng)* | Lãi suất danh nghĩa theo `rate-unit`. |
| `rate-unit` | `yearly` \| `semiannual` \| `quarterly` \| `monthly` | `yearly` | Đơn vị thời gian của lãi suất. |
| `years`, `months`, `periods` | Số thực dương | *(rỗng)* | Thời gian gửi (tính bằng năm, tháng hoặc số kỳ). |
| `target` | Số tiền mục tiêu | *(rỗng)* | Kích hoạt chế độ giải ngược 1 ẩn còn thiếu. |
| `currency`, `round-to` | `VND` \| `USD`, số bước | `VND`, `1` | Đơn vị tiền tệ và bước làm tròn. |

#### Thuộc tính hay dùng nhất
* `id.principal`, `id.final_amount`, `id.total_interest`: Vốn gốc, tổng thu về và tiền lãi.
* `id.effective_rate`, `id.periods`: Lãi suất năm và số kỳ quy đổi.
* `id.solved_var`, `id.solved_value`: Tên và giá trị ẩn giải ngược (khi dùng `target`).

#### Ví dụ Tự chạy (MWE)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{fastseq}

\begin{document}
\FinSimple{fs1}[principal=100000000, rate=6\%, years=3]
\FinSimple{fs2}[rate=6\%, years=3, target=118000000]

Lãi đơn 3 năm: tổng tiền $\SeqPrint{fs1.final_amount}[fmt=money]$ VNĐ
(lãi $\SeqPrint{fs1.total_interest}[fmt=money]$ VNĐ).
Muốn có 118 triệu sau 3 năm cần vốn gốc: $\SeqPrint{fs2.principal}[fmt=money]$ VNĐ.
\end{document}
```
> **Kết quả PDF dự kiến:** `fs1` $= 118.000.000$ VNĐ (lãi $18.000.000$ VNĐ); `fs2` giải ngược ra vốn $100.000.000$ VNĐ.

---

## 2. `\FinCompound` — Lãi kép Rời rạc, Liên tục ($Pe^{rt}$) & Sức mua Lạm phát

* **Mục đích:** Tính lãi kép theo 5 kỳ ghép lãi (bao gồm ghép lãi liên tục $Pe^{rt}$), lãi suất hiệu dụng năm (EAR), giá trị thực sau lạm phát và giải ngược số kỳ làm tròn lên. *(Cú pháp: Dual-Entry)*

#### Cú pháp chuẩn
```latex
\FinCompound{tk1}[principal=100000000, rate=6\%, years=5, inflation=3\%]
\FinCompound{tk2}[principal=100000000, rate=6\%, compounding=continuous, years=5]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| **`id`** | Tên định danh | *(từ `{id}`)* | **Bắt buộc**. |
| `principal`, `rate`, `rate-unit` | Số tiền, `%`, đơn vị | `rate-unit=yearly` | Vốn ban đầu và lãi suất danh nghĩa. |
| `compounding` | `yearly` \| `semiannual` \| `quarterly` \| `monthly` \| `continuous` | `yearly` | Kỳ hạn nhập gốc ($m = 1, 2, 4, 12$ hoặc liên tục $Pe^{rt}$). |
| `years`, `months`, `periods` | Số kỳ / thời gian | *(rỗng)* | Tổng thời gian gửi. |
| `inflation` | Tỷ lệ lạm phát (vd. `3\%`) | `0` | Tỷ lệ trượt giá hàng năm để tính `real_value`. |
| `target` | Số tiền mục tiêu | *(rỗng)* | Giải ngược $P$, $r$ hoặc số kỳ tối thiểu (làm tròn lên có kiểm chứng). |

#### Thuộc tính hay dùng nhất
* `id.final_amount`, `id.total_interest`: Số tiền danh nghĩa cuối kỳ và tổng lãi.
* `id.real_value`: Sức mua thực sau lạm phát $\frac{A_N}{(1+g)^t}$.
* `id.effective_rate`: Lãi suất thực hàng năm EAR (ví dụ `0.0616778...` với $6\%$ ghép tháng).
* `id.solved_var`, `id.solved_value`: Tên và giá trị ẩn giải ngược.

#### Ví dụ Tự chạy (MWE)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{fastseq}

\begin{document}
\FinCompound{tk1}[principal=100000000, rate=6\%, years=5, inflation=3\%]
\FinCompound{tkCont}[principal=100000000, rate=6\%, compounding=continuous, years=5]

Gửi 100 triệu (6\%/năm, 5 năm, lạm phát 3\%):
tiền nhận được $\SeqPrint{tk1.final_amount}[fmt=money]$ VNĐ,
sức mua thực $\SeqPrint{tk1.real_value}[fmt=money]$ VNĐ.
Nếu ghép lãi liên tục: $\SeqPrint{tkCont.final_amount}[fmt=money]$ VNĐ.
\end{document}
```
> **Kết quả PDF dự kiến:** `tk1` $= 133.822.558$ VNĐ, sức mua thực $= 115.436.514$ VNĐ; ghép lãi liên tục $= 134.985.881$ VNĐ.

---

## 3. `\FinSavings` — Gửi Tiết kiệm Định kỳ (Đầu kỳ / Cuối kỳ)

* **Mục đích:** Tính số tiền tích lũy khi gửi góp hàng tháng (hỗ trợ cả đầu kỳ chuẩn SGK Việt Nam lẫn cuối kỳ), hoặc giải ngược tìm số tháng tối thiểu đạt mục tiêu. *(Cú pháp: Dual-Entry)*

#### Cú pháp chuẩn
```latex
\FinSavings{savFwd}[deposit=5000000, rate=0.5\%, rate-unit=monthly, months=20, timing=begin]
\FinSavings{sav1}[deposit=5000000, rate=0.5\%, rate-unit=monthly, target=100000000, timing=begin]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| **`id`** | Tên định danh | *(từ `{id}`)* | **Bắt buộc**. |
| `deposit` | Số tiền gửi mỗi kỳ $M$ | *(rỗng)* | Khoản gửi định kỳ (bỏ trống khi giải ngược tìm $M$). |
| `initial` | Số tiền có sẵn ban đầu | `0` | Khoản vốn gửi sẵn từ $t = 0$. |
| `rate`, `rate-unit` | Lãi suất, đơn vị | `rate-unit=monthly` | Lãi suất mỗi kỳ (mặc định theo tháng). |
| `months`, `periods` | Số kỳ gửi $N$ | *(rỗng)* | Bỏ trống khi giải ngược tìm số tháng đạt `target`. |
| `timing` | `begin` \| `end` | `begin` | `begin` = gửi đầu kỳ (chuẩn SGK VN); `end` = gửi cuối kỳ. |
| `target`, `inflation` | Mục tiêu, lạm phát | `inflation=0` | Giải ngược tìm `deposit` hoặc `periods` ($S_{N-1} < \text{target} \le S_N$). |

#### Thuộc tính hay dùng nhất
* `id.periods`, `id.deposit`: Số tháng và mức gửi mỗi tháng.
* `id.final_amount`, `id.total_paid`, `id.total_interest`: Tổng tích lũy, tổng vốn đã góp và tổng lãi.
* `id.real_value`: Giá trị quy đổi theo lạm phát (nếu có).

#### Ví dụ Tự chạy (MWE)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{fastseq}

\begin{document}
\FinSavings{sav1}[deposit=5000000, rate=0.5\%, rate-unit=monthly, target=100000000, timing=begin]

Gửi đầu tháng 5 triệu (0,5\%/tháng) để đạt ít nhất 100 triệu:
cần tối thiểu \SeqVal{sav1.periods} tháng, khi đó số dư đạt
$\SeqPrint{sav1.final_amount}[fmt=money]$ VNĐ.
\end{document}
```
> **Kết quả PDF dự kiến:** Tối thiểu `20` tháng (vì $S_{19} < 100\text{tr} \le S_{20}$), số dư đạt `105.420.055` VNĐ.

---

## 4. `\FinLoan` — Vay Trả góp (Trả đều EMI & Gốc đều – Lãi giảm dần)

* **Mục đích:** Mô phỏng chi tiết lịch trả nợ từng kỳ cho khoản vay ngân hàng theo 2 phương thức phổ biến, tự động điều chỉnh kỳ cuối để dư nợ cuối đúng bằng `0`, và hỗ trợ giải ngược khi biết mức trả hàng tháng. *(Cú pháp: Dual-Entry)*

#### Cú pháp chuẩn
```latex
\FinLoan{vayDeu}[principal=120000000, rate=0.75\%, rate-unit=monthly, months=6, method=equal-payment]
\FinLoan{vayGoc}[principal=120000000, rate=0.75\%, rate-unit=monthly, months=6, method=equal-principal]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| **`id`** | Tên định danh | *(từ `{id}`)* | **Bắt buộc**. |
| **`principal`** | Số tiền vay $P$ | *(bắt buộc)* | Vốn gốc ban đầu. |
| **`rate`**, `rate-unit` | Lãi suất, đơn vị | `rate-unit=monthly` | Lãi suất vay (mặc định theo tháng). |
| `months`, `periods` | Số tháng vay $N$ | *(rỗng)* | Thời hạn vay (hỗ trợ từ vài tháng tới $360$ tháng). |
| `payment` | Mức trả hàng tháng $X$ | *(rỗng)* | Kích hoạt bài toán ngược tìm số tháng $N$ trả hết nợ. |
| `method` | `equal-payment` \| `equal-principal` | `equal-payment` | `equal-payment` = Trả đều (EMI); `equal-principal` = Gốc đều, lãi giảm dần. |

#### Thuộc tính hay dùng nhất
* `id.payment`, `id.first_payment`, `id.last_payment`: Khoản trả hàng tháng (kỳ 1 và kỳ cuối).
* `id.total_interest`, `id.total_paid`, `id.periods`: Tổng lãi, tổng phải trả và số kỳ hạn.
* `id.row.<k>.begin`, `id.row.<k>.interest`, `id.row.<k>.principal`, `id.row.<k>.payment`, `id.row.<k>.end`: Chi tiết từng ô của kỳ thứ $k$ (luôn bảo đảm `id.row.<N>.end = 0`).

#### Ví dụ Tự chạy (MWE)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{fastseq}

\begin{document}
\FinLoan{vayDeu}[principal=120000000, rate=0.75\%, rate-unit=monthly, months=6, method=equal-payment]
\FinLoan{vayGoc}[principal=120000000, rate=0.75\%, rate-unit=monthly, months=6, method=equal-principal]

EMI: trả đều $\SeqPrint{vayDeu.payment}[fmt=money]$ VNĐ/tháng,
tổng lãi $\SeqPrint{vayDeu.total_interest}[fmt=money]$ VNĐ,
dư nợ kỳ cuối = \SeqVal{vayDeu.row.6.end}.

Gốc đều: tổng lãi chính xác $\SeqPrint{vayGoc.total_interest}[fmt=money]$ VNĐ.
\end{document}
```
> **Kết quả PDF dự kiến:** `vayDeu` trả đều `20.528.269` VNĐ/tháng, tổng lãi `3.169.613` VNĐ, `row.6.end = 0`; `vayGoc` tổng lãi chính xác `3.150.000` VNĐ.

> [!WARNING]
> Khi giải ngược với `payment=X`, số tiền trả mỗi tháng bắt buộc phải lớn hơn tiền lãi tháng đầu ($X > P \cdot r$). Nếu $X \le P \cdot r$, nợ sẽ không bao giờ giảm nên gói lập tức báo lỗi `unsolvable-system` thay vì lặp vô hạn.

---

## 5. `\FinAnnuity` — Quỹ Rút tiền Định kỳ & Hiện giá NPV

* **Mục đích:** Tính số kỳ tối đa trước khi cạn quỹ (ví dụ quỹ học bổng/hưu trí), mô phỏng số dư còn lại sau $N$ kỳ, hoặc tính hiện giá NPV cần chuẩn bị ban đầu. *(Cú pháp: Dual-Entry)*

#### Cú pháp chuẩn
```latex
\FinAnnuity{quy1}[principal=500000000, rate=0.6\%, rate-unit=monthly, withdraw=6000000, timing=end]
\FinAnnuity{quyNPV}[rate=0.6\%, rate-unit=monthly, withdraw=6000000, months=12, timing=end]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| **`id`** | Tên định danh | *(từ `{id}`)* | **Bắt buộc**. |
| `principal` | Vốn quỹ ban đầu | *(rỗng)* | Bỏ trống để tính hiện giá NPV cần gửi ban đầu. |
| **`rate`**, `rate-unit` | Lãi suất, đơn vị | `rate-unit=monthly` | Lãi suất sinh lời của quỹ. |
| **`withdraw`** | Mức rút mỗi kỳ $W$ | *(bắt buộc)* | Số tiền rút ra định kỳ. |
| `months`, `periods` | Số kỳ $N$ | *(rỗng)* | Nếu bỏ trống (và có `principal`), tính `max_periods` trước khi hết quỹ. |
| `timing` | `end` \| `begin` | `end` | Rút cuối kỳ (`end`) hoặc đầu kỳ (`begin`). |

#### Thuộc tính hay dùng nhất
* `id.max_periods`: Số kỳ rút trọn vẹn tối đa (trả `inf` nếu $W \le P \cdot r$).
* `id.principal`, `id.final_amount`: Vốn ban đầu (hoặc NPV) và số dư còn lại.
* `id.total_paid`, `id.total_interest`: Tổng tiền đã rút và tổng lãi phát sinh.

#### Ví dụ Tự chạy (MWE)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{fastseq}

\begin{document}
\FinAnnuity{quy1}[principal=500000000, rate=0.6\%, rate-unit=monthly, withdraw=6000000, timing=end]
\FinAnnuity{quyNPV}[rate=0.6\%, rate-unit=monthly, withdraw=6000000, months=12, timing=end]

Quỹ 500 triệu rút 6 triệu/tháng duy trì được \SeqVal{quy1.max_periods} tháng.
Muốn rút 6 triệu/tháng trong 12 tháng cần vốn hiện giá:
$\SeqPrint{quyNPV.principal}[fmt=money]$ VNĐ.
\end{document}
```
> **Kết quả PDF dự kiến:** `quy1` duy trì được `116` tháng; `quyNPV` cần khoảng `69.316.059` VNĐ.

---

## 6. `\FinCompare` — So sánh Hai Phương án Tài chính

* **Mục đích:** Đối chiếu chênh lệch tổng lãi, số dư cuối kỳ và xác định phương án tối ưu hơn giữa hai đối tượng tài chính đã khai báo. *(Cú pháp: Dual-Entry)*

#### Cú pháp chuẩn
```latex
\FinCompare{ssVay}[first=vayDeu, second=vayGoc, labels={Trả đều EMI, Gốc đều}]
```

#### Bảng Khóa Tham số (`Keys`)
| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
|---|---|---|---|
| **`id`** | Tên định danh so sánh | *(từ `{id}`)* | **Bắt buộc**. |
| **`first`**, **`second`** | ID 2 phương án | *(bắt buộc)* | Tên 2 đối tượng `\Fin*` đã khai báo trước đó. |
| `labels` | `{Nhãn 1, Nhãn 2}` | `{first, second}` | Nhãn tiếng Việt hiển thị trên biểu đồ và lời giải. |

#### Thuộc tính hay dùng nhất
* `id.interest_diff`, `id.final_diff`: Chênh lệch tuyệt đối tổng lãi và số dư cuối kỳ.
* `id.better_plan`: ID phương án tối ưu hơn (tổng lãi nhỏ hơn đối với vay; số dư cuối lớn hơn đối với tiết kiệm), hoặc `tie` nếu bằng nhau.
* `id.first_label`, `id.second_label`, `id.summary_tex`: Nhãn hiển thị và chuỗi tóm tắt.

#### Ví dụ Tự chạy (MWE)
```latex
\documentclass[12pt,a4paper]{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{fastseq}

\begin{document}
\FinLoan{vayDeu}[principal=120000000, rate=0.75\%, rate-unit=monthly, months=6, method=equal-payment]
\FinLoan{vayGoc}[principal=120000000, rate=0.75\%, rate-unit=monthly, months=6, method=equal-principal]
\FinCompare{ssVay}[first=vayDeu, second=vayGoc, labels={Trả đều EMI, Gốc đều}]

Phương án có lợi hơn: \textbf{\SeqVal{ssVay.better_plan}},
tiết kiệm được $\SeqPrint{ssVay.interest_diff}[fmt=money]$ VNĐ tiền lãi.
\end{document}
```
> **Kết quả PDF dự kiến:** Phương án có lợi hơn là `vayGoc`, tiết kiệm được `19.613` VNĐ tiền lãi.
