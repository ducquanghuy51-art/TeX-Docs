# Design 001: Thiết kế các gói `TeX-Compute`

> Ngày: 2026-12-22. Trạng thái: **bản thiết kế tổng thể, chờ duyệt**.
> Phạm vi: mọi gói trong `TeX Packages/TeX-Compute Library/` (lõi `tccore` và các gói `*Compute`).
> Căn cứ: plan-003 (đặc tả), plan-005 (gói thử LinAlg đã xong), plan-006, plan-007 (lõi dùng chung), plan-008 (Prob), plan-009 (quy trình song song), và các số đo đã ghi trong các plan đó.
> Quy ước: **[có]** là đã có trong mã và đã chạy trên CI; **[đề xuất]** là thiết kế mới của tài liệu này, chưa làm, phải đo trước khi chốt.

---

## 0. Tóm tắt trong sáu câu

1. Mỗi gói chỉ làm một việc: **tính toán**. Kết quả nằm trong một kho đối tượng. Ngoài ra chỉ có **một** driver `draw` để vẽ hình.
2. Mọi thứ dùng chung (số, biểu thức, khóa, lệnh, lỗi, kho, theme) nằm **một lần** trong lõi `tccore`. Gói chỉ còn thuật toán của riêng mình.
3. Mỗi gói được **khai báo** trong một tệp `package.toml`. Từ tệp đó máy sinh ra và kiểm tra lớp lệnh, khóa, test hợp đồng, bài đo và tài liệu tra cứu.
4. Người dùng chỉ học **một kiểu câu lệnh**: `\<Tiền tố><Động từ><Đối tượng>{khóa = giá trị}`. Câu lệnh đó giống nhau ở mọi gói.
5. "Nhanh" là **con số đo được trên CI**: nạp gói dưới 0,5 giây, không chậm hơn gói cũ, mỗi commit không chậm đi quá 10%. Không có con số thì không nói là nhanh.
6. "Đúng" là **được máy chứng minh**: mọi kết quả khớp một chương trình Python viết độc lập (oracle) và khớp gói cũ. Mỗi sai khác đều phải giải thích được.

Thứ tự ưu tiên khi các mục tiêu xung đột (plan-003): **đúng → dự đoán được → nhanh → gọn**.

---

## 1. Năm lời hứa, mỗi lời hứa có cách kiểm

Những từ như "bền vững", "đồng bộ" hay "tốc độ ánh sáng" chỉ có giá trị khi có máy kiểm. Bảng dưới đổi từng mong muốn thành một quy tắc mà máy kiểm được.

| Mong muốn | Nghĩa cụ thể | Máy kiểm bằng |
| :--- | :--- | :--- |
| **Đúng** | Không bao giờ in ra kết quả sai mà không báo | Oracle Python (G1, T4), so với gói cũ (T8) |
| **Nhanh** | Nạp ≤ 0,5 s; giải nhanh hơn gói cũ; không hồi quy quá 10% | Job `perf` mỗi push (G2–G4) |
| **Đồng bộ** | Mọi gói cùng một bố cục, một kiểu lệnh, một từ điển khóa, một bộ thông báo lỗi | `check.py fast` (S1–S6, K1–K6, A1–A5) |
| **Dễ sửa, dễ phát triển** | Tệp nhỏ, việc nào ở chỗ đó, thêm lệnh chỉ cần khai báo và viết thuật toán | Giới hạn 600 dòng mỗi tệp, 60 dòng mỗi hàm; sổ đăng ký lệnh |
| **Bền vững lâu dài** | Chỉ dựa trên chuẩn của nhóm LaTeX3 (`expl3`, `.dtx`, `l3build`); hợp đồng có phiên bản | CI trên hai bản TeX Live; SemVer; `l3build ctan` |

---

## 2. Kiến trúc: ba tầng, một chiều phụ thuộc

```text
            Người soạn tài liệu
                    │   \ProbSolveUrn{ id = u, ... }   \ProbDrawTree{ id = u }
┌───────────────────▼────────────────────────────────────────────────┐
│ Tầng 1 · Lệnh người dùng (vỏ, sinh từ package.toml)                 │
│   đọc khóa → kiểm kiểu → gọi đúng một hàm tầng 2 → báo lỗi chuẩn    │
├────────────────────────────────────────────────────────────────────┤
│ Tầng 2 · Hàm cho nhà phát triển (expl3, có chữ ký, ổn định SemVer)  │
│   \fastprob_urn_solve:n     \tc_rat_add:nnN     \tc_store_set:nN    │
├──────────────────────────┬─────────────────────────────────────────┤
│ Gói: thuật toán riêng    │ Driver draw: chỉ đọc kho rồi vẽ, qua    │
│ (solve-*), ghi vào kho   │ vai trò theme (không tính toán)         │
├──────────────────────────┴─────────────────────────────────────────┤
│ Lõi tccore: bigint · rat · surd · number · expr · eval · lua ·      │
│             parse · store · setup · command · msg · theme           │
└────────────────────────────────────────────────────────────────────┘
```

Quy tắc chiều phụ thuộc **[có]**:

- Tầng trên gọi tầng dưới, không bao giờ ngược lại. Mã của gói không gọi lệnh người dùng (A4).
- Gói chỉ phụ thuộc `tccore` (L7), không nạp gói `*Compute` khác. Hai gói cùng cần một việc thì việc đó vào lõi (nguyên tắc 3).
- Trong một gói, module chỉ được dùng các module ghi trong `[modules]` của `package.toml`. `check.py` bắt lỗi nếu dùng sai.
- Không gọi hàm nội bộ `__` của mô-đun khác (L3, A5).

Vì sao như vậy: tầng 1 mỏng nên đổi cách viết lệnh không đụng thuật toán. Tầng 2 ổn định nên người viết gói mở rộng dựa vào được. Lõi dùng chung nên một lỗi chỉ sửa ở một chỗ.

---

## 3. Mô hình dữ liệu: khai báo → giải → dùng

Mọi gói đi đúng một đường:

```text
 Define (N2)        Solve (N3)            Val / Get / Print (N4)     Draw (N5)
 ghi dữ kiện   →    suy ra kết quả   →    đọc một giá trị       hoặc vẽ hình
 vào kho            ghi thêm vào kho      (không tính lại)           (không tính)
```

```latex
\usepackage[draw]{fastlinalg}
\LPDefineSystem{ id = S, eq = {2*x + y = 4, x - y = -1} }
\LPSolveSystem{ id = S }
Nghiệm $x = \LPPrint{ from = S.x }$.     % đọc trường trong kho
\LPDrawSystem{ id = S }                   % chỉ vẽ cái đã có
```

(Tên trường `S.x` ở trên chỉ để minh họa cách đọc `id.trường`; tên trường thật ghi trong tài liệu của từng lệnh.)

Ba điều làm cho mô hình này dễ bảo trì **[có]**:

1. **Kho đối tượng `{id.trường}`** (`tc_store`): đọc một trường mất thời gian cố định, không phụ thuộc số đối tượng (P5). Phân số lưu dạng `{p}{q}`.
2. **Mỗi lệnh thuộc đúng một nhóm N1–N8** (plan-003, mục 6.5). Lệnh vẽ (N5) thiếu kết quả thì báo lỗi, không tự gọi Solve. Nhờ vậy hình vẽ không bao giờ âm thầm tính lại khác đi.
3. **Lỗi không để lại đối tượng dở dang** (6.9). Có chín tên lỗi chuẩn chung cho mọi gói. Mỗi lỗi có hai ngôn ngữ, nói đầu vào sai và cách sửa.

**[đề xuất] Lược đồ đối tượng trong `package.toml`.** Hiện mỗi Solve tự biết mình ghi những trường nào, và tài liệu tự liệt kê. Đề xuất khai báo luôn trường của đối tượng:

```toml
[objects.Urn]
fields = { probability = "rat", outcomes = "int", draws = "int" }
written-by = ["ProbSolveUrn"]
read-by    = ["ProbDrawTree"]
```

Từ đó `check.py` kiểm ba điều: Solve chỉ ghi trường đã khai, Draw chỉ đọc trường đã khai, mọi trường có test. Bảng trường trong tài liệu cũng được sinh từ đây. Lợi ích là khi đổi một thuật toán, máy chỉ ra ngay lệnh vẽ nào bị ảnh hưởng. Nên làm ở gói đang chuyển kế tiếp và bổ sung dần cho LinAlg và Prob.

---

## 4. Một nguồn sự thật cho mỗi gói: `package.toml`

Đây là ý quan trọng nhất về **đồng bộ**: người viết gói không tự viết vỏ lệnh. Người đó **khai báo**, còn máy sinh và kiểm phần còn lại.

| Khai báo trong `package.toml` | Máy làm gì | Trạng thái |
| :--- | :--- | :--- |
| `name`, `prefixes` | Sinh các lệnh chung `Setup`, `Val`, `Get`, `Print`, `Clear`, `Scope` | [có] |
| `[modules]` và phụ thuộc | Kiểm thứ tự nạp và kiểm việc dùng sai module | [có] |
| `[commands.X]`: nhóm, mức, trạng thái, khóa | Kiểm lệnh có trong mã khớp với sổ; kiểm test đủ (T2) | [có] |
| `[keys.k]`: kiểu, lựa chọn, nghĩa | Kiểm trùng nghĩa với từ điển chung `keys.toml` (K6) | [có] |
| `[drivers] draw` | Test nạp, bài đo `load-drivers.tex` sinh sẵn | [có] |
| `[objects.X]` | Kiểm trường ghi/đọc, sinh bảng trường | [đề xuất] |
| Toàn bộ | Sinh bảng tra cứu lệnh và khóa trong PDF, dữ liệu cho `TeXAtlas` | [đề xuất], một phần đã có |

Lệnh người dùng được tạo qua `\tc_command_new:nnn` của lõi **[có]**. Vì vậy cách đọc khóa, thứ tự ưu tiên khóa (mặc định → `Setup` → `Scope` → `preset` → khóa tại lệnh) và cách báo lỗi giống hệt nhau ở mọi gói.

---

## 5. Lõi `tccore`: viết một lần, dùng cho mọi gói

| Module | Việc | Ghi chú |
| :--- | :--- | :--- |
| `bigint`, `rat` | Số nguyên lớn, phân số chính xác | Đường nhanh bằng `\int` khi số nhỏ (P1) |
| `surd` | Căn thức, bội của π | |
| `number` | Đọc, làm tròn, định dạng `vi`/`en` | |
| `expr` | Biểu thức một biến: `+ - * / ^`, ngoặc, nhân ngầm, hàm `sin cos tan cot exp abs ln log sqrt`, `pi`, `e` | Dùng chung cho Func, Seq, Trig, Stat |
| `eval` | Giá trị số thực, tổng, tích phân | Vòng lặp nặng chạy trong Lua khi có LuaTeX |
| `lua` | Tăng tốc trên LuaTeX | Tùy chọn, có nhánh TeX tương đương (T5) |
| `parse`, `store` | Đọc đầu vào, kho đối tượng | |
| `setup`, `command`, `msg` | Khóa, phạm vi, đăng ký lệnh, thông báo | |
| `theme` | Token, vai trò, kế thừa, bộ nhớ đệm tra cứu | |

Hai kiểu số, không hơn **[có]**:

- **Chính xác** (`rat`, `bigint`, `surd`). Đây là mặc định. Không tính chính xác được thì báo `not-exact`, không bao giờ tự đổi sang số thực.
- **Thực** (`\fp_*` của expl3; Lua khi có). Dùng khi đề bài vốn là số thực: lượng giác, tích phân, thống kê.

Không gói nào tự viết bộ số, bộ phân tích khóa hay kho riêng. Trước đây bảy gói cũ có tổng khoảng 12.900 dòng "hạ tầng" lặp lại nhau (plan-007, mục 1.1). Thiết kế này xóa phần lặp đó.

---

## 6. Tốc độ: đo trước, làm sau

### 6.1 Số đo đã có

| Đo gì | Kết quả | Nguồn |
| :--- | :--- | :--- |
| Nạp `fastlinalg` (không driver) | 0,035 s (gói cũ 0,048 s) | plan-005 |
| Nạp `fastlinalg` kèm `draw` | 0,181 s | plan-005 |
| Giải bài LinAlg so với gói cũ | nhanh hơn 5,0 đến 26,7 lần | plan-005 |
| Vòng lặp số thực 10.000 bước: `\fp_*` so với Lua | Lua nhanh hơn 70 đến hơn 9.000 lần | plan-007, 3.2 |
| `l3fp` so với phép số nguyên | đắt hơn khoảng 100 lần | plan-003, 0.1 |

### 6.2 Quy tắc rút ra từ số đo

1. **Đường nhanh trước** (P1–P3): số nhỏ dùng `\int`; phép chính xác không đi qua `l3fp`; vòng lặp nóng không dùng `\fp_*` khi số nguyên làm được.
2. **Nạp trễ** (P6): module nặng và driver chỉ nạp khi cần. Không tùy chọn `draw` thì không kéo TikZ vào (H6).
3. **Vòng lặp số thực nặng phải có nhánh Lua** (plan-007, D1 sửa lại). Trên pdfTeX và XeTeX, vòng lặp bị giới hạn bước và có cảnh báo `slow-loop`. Như vậy người dùng không bị treo máy mà không biết lý do.
4. **Có giới hạn đầu vào và báo `limit-exceeded`** thay vì treo (P9). Ví dụ đã gặp: bảng phân phối nhị thức chính xác với n = 80 mất hơn 100 giây trên pdfTeX vì `bigint` chậm (plan-008). Lõi phải tăng tốc `bigint` nhân và chia, rồi đặt giới hạn dựa trên số đo.
5. **Nhớ kết quả đắt** trong một tài liệu (P7): giai thừa, tổ hợp, số nguyên tố. Theme nhớ kết quả tra cứu vai trò (H5) **[có]**.

### 6.3 [đề xuất] Bộ nhớ đệm giữa các lần biên dịch

Một tài liệu LaTeX thường được biên dịch nhiều lần, và mỗi lần mọi bài lại giải từ đầu. Đề xuất:

- Khóa của một Solve = mã băm `\str_mdfive_hash:n` của (phiên bản thư viện, tên lệnh, các khóa đã chuẩn hóa và sắp theo tên). Việc sắp theo tên hợp lệ vì thứ tự khóa không ảnh hưởng kết quả (K2).
- Cuối tài liệu ghi các trường kết quả vào `\jobname.tcc`. Lần biên dịch sau, nếu khóa trùng thì lấy trường từ tệp, không tính lại.
- Đổi phiên bản thư viện hay xóa tệp thì bộ nhớ đệm mất hiệu lực.
- **Mặc định tắt**, bật bằng `\TCSetup{ cache = true }`, cho tới khi đạt hai điều kiện:
  - CI chạy mọi test hai lần, có và không có bộ nhớ đệm, ra kết quả giống từng ký tự.
  - Bài đo `solve` cho thấy nhanh hơn rõ rệt.

Đây là cách duy nhất làm cho lần biên dịch thứ hai gần như không tốn thời gian giải toán. Theo nguyên tắc 5 của plan-003, chỉ chốt khi đã đo.

### 6.4 Đo ở đâu

Job `perf` chạy mỗi lần push. Nó đo hai commit trên cùng một máy Actions, lấy trung vị, báo lỗi khi chậm đi quá 10% và quá 0,05 giây **[có]**. Mỗi gói có ba bài đo: `load.tex`, `load-drivers.tex` (sinh tự động) và `solve.tex` (viết tay, mỗi loại bài một lần).

---

## 7. Giao diện người dùng: học một lần, dùng cho mười gói

```latex
\<Tiền tố><Động từ><Đối tượng>{ khóa = giá trị, ... }
```

| Quy tắc | Lý do |
| :--- | :--- |
| Đúng một đối số chứa khóa, không đối số vị trí, không `[...]`, không `*` (K1) | Không phải nhớ thứ tự đối số |
| Thứ tự khóa không ảnh hưởng kết quả (K2) | Viết theo cách nào cũng ra cùng một kết quả |
| Mỗi khóa có kiểu; khóa lạ thì gợi ý tên gần đúng (K3, K4) | Lỗi đánh máy được bắt ngay |
| Một tên khóa chỉ có một nghĩa trong cả thư viện (K6) | `id`, `from`, `into`, `decimals` giống nhau ở mọi gói |
| Ngoại lệ duy nhất: `\<P>Val{id.trường}` | Phải mở rộng được để lồng trong công thức |

Tiền tố: `LP`, `Prob`, `Set`/`Logic`, `Seq`/`Fin`, `Trig`, `Stat`, `Graph`, `Calc`, `Geo`. Động từ: `Define`, `Solve`, `Draw`, `Export` và các lệnh chung. Đối tượng mang cùng một tên ở cả ba nhóm, ví dụ `\ProbDefineTree`, `\ProbSolveTree`, `\ProbDrawTree`.

Tích hợp chỉ cần một dòng: `\usepackage[draw]{fastprob}`. Nạp đủ mọi gói cùng lúc cũng phải chạy được, cùng `babel` tiếng Việt, `polyglossia`, `hyperref` và `beamer` (T6).

---

## 8. Hình vẽ: một driver `draw`, mọi thứ đi qua theme

Quyết định ngày 2026-12-21: thư viện **chỉ có driver `draw`**. Bảng, lời giải từng bước và định dạng đề thi đã bị bỏ. Nếu sau này thật cần một driver khác, phải đề xuất bằng văn bản, nêu lý do không đặt được vào `draw`, và chờ duyệt. `check.py` từ chối mọi tên driver khác (`DRIVER_NAME`).

Ba lớp theme **[có]**:

| Lớp | Ví dụ | Ai đổi |
| :--- | :--- | :--- |
| Token | `color.primary`, `line.thick`, `mark.radius`, `layout.figure` | Theme |
| Vai trò | `axis`, `tree.edge`, `venn.set`, `graph.edge.highlight`, `chart.series.3`, `plot.function` | Theme, `\TCStyle` |
| Ghi đè tại chỗ | `style = {...}` trên một hình | Người dùng |

- Vai trò **kế thừa theo tên**. `prob.tree.edge` chưa khai báo thì lấy `tree.edge`, rồi `edge`, rồi `line`. Một theme mới chỉ cần đổi vài token là mọi hình đổi theo.
- Driver **không viết cứng** màu, độ dày, phông hay cỡ (H1). `check.py` bắt các vi phạm này.
- Theme không bao giờ đổi giá trị tính toán (H4).
- Có sáu theme sẵn, đều viết bằng API công khai nên dùng làm mẫu được. Chế độ đen trắng phân biệt đường bằng kiểu nét, không chỉ bằng màu.
- Khi đổi phong cách là chưa đủ: dùng hook `tc/draw/<vai trò>/before|after`, hoặc thay hẳn bộ vẽ một loại phần tử bằng `\TCSetRenderer`. Bộ vẽ thay thế nhận tham số theo tên; hợp đồng này còn ở mức thử nghiệm và phải được chốt trước phiên bản 1.0.

---

## 9. Chứng minh đúng: bốn lưới an toàn

| Lưới | Bắt được gì | Chạy ở đâu |
| :--- | :--- | :--- |
| `check.py fast` | Sai cấu trúc, tên, quy tắc mã, thiếu test cho lệnh, khóa hay thông báo | Máy cục bộ (tức thì) và Actions |
| `l3build check` ba engine | Kết quả in ra khác bản chuẩn `.tlg` | Actions, mỗi gói mỗi engine một job |
| Oracle Python độc lập | Thuật toán sai mà test không nghĩ tới: dữ liệu ngẫu nhiên, hạt giống cố định | Actions (job `rest`) |
| So với gói cũ (`compare_legacy.py`) | Khác gói cũ; ít nhất 100 ca mỗi loại bài, mỗi sai khác phải giải thích | Actions |

Thêm hai kiểm tra cho phần nhìn thấy: so ảnh trang hình vẽ (T7), và một theme thử đổi mọi token để chắc chắn ảnh đổi theo (T9).

Oracle phải **viết độc lập** (Python, `fractions`), không dịch từng dòng từ mã TeX. Nếu chép cùng một cách làm thì cùng sai, và kiểm tra trở nên vô nghĩa.

---

## 10. Quy trình phát triển: song song, mọi kiểm tra nặng ở Actions

Máy cục bộ yếu, nên quy trình được thiết kế để máy đó không phải chạy gì nặng (plan-009) **[có]**:

```text
  Sửa mã ─► check.py fast (tức thì) ─► commit, push nhánh lib/<gói>
                                              │
         ┌────────────────────────────────────▼──────────────────────────┐
         │ Actions: fast → plan (chỉ chọn gói có đổi)                     │
         │   full(<gói>, pdftex) │ full(<gói>, xetex) │ full(<gói>, luatex)│
         │   full(<gói>, rest: tài liệu, ctan, cài sạch, so ảnh, oracle)  │
         │   perf (so hai commit) · tools · bless (sinh .tlg khi được gọi)│
         └────────────────────────────────────┬──────────────────────────┘
                                              ▼
                    Nhánh ci-report: báo cáo từng job, đọc bằng git
```

- Mỗi gói một nhánh, nên nhiều gói phát triển cùng lúc mà không giẫm chân nhau.
- Mỗi gói và mỗi engine chạy một job riêng, song song. Nhánh phụ chỉ kiểm gói có đổi, trên TeX Live mới nhất. Nhánh chính kiểm mọi gói trên hai bản TeX Live.
- Báo cáo lỗi ghi lên nhánh `ci-report`, nên người viết (hay subagent) đọc kết quả bằng `git fetch`, không cần token.
- Tệp `.tlg` mới được sinh trên Actions bằng dòng `[bless <engine> <Gói> <test>...]` trong thông điệp commit. Người viết vẫn phải đọc từng tệp trước khi đưa vào.
- Một hook trong `.claude/settings.json` chặn các lệnh kiểm tra nặng chạy ở máy cục bộ.

---

## 11. Thêm mới mà không phá cũ

### Thêm một lệnh

1. Khai báo `[commands.<Tên>]` (nhóm, mức, khóa) và khóa mới trong `package.toml`.
2. Viết hàm tầng 2 trong `solve-<chủ-đề>.dtx`, thêm oracle Python và test `.lvt`.
3. `check.py fast` báo ngay những gì còn thiếu: lệnh chưa có test, khóa chưa có nghĩa, thông báo chưa được dùng.

### Thêm một gói

1. Chép `tools/templates/SampleCompute`, đặt tên và tiền tố.
2. Kiểm kê gói cũ, viết bảng lệnh cũ → lệnh mới vào plan của gói (lệnh bỏ phải ghi lý do).
3. Làm lần lượt từng đợt `msg/parse/store` → `solve-*` → `draw` → so gói cũ → tài liệu và bài đo. Mỗi đợt kết thúc khi bốn job xanh.

### Đổi mà không làm hỏng người dùng

- Một `VERSION` cho cả thư viện, theo SemVer.
- Lệnh người dùng và hàm tầng 2 là hợp đồng. Muốn đổi thì đánh dấu `deprecated` (vẫn chạy, có cảnh báo) tới phiên bản chính kế tiếp.
- Hàm `__` nội bộ đổi lúc nào cũng được.
- Sửa lõi thì chạy test **mọi** gói. Nhánh chính luôn làm việc này, vì đổi `core/` hoặc `tools/` là mọi gói được kiểm.

---

## 12. Những thứ cố ý bỏ đi

Một thiết kế gọn được tạo nên cũng bởi những thứ nó từ chối:

| Bỏ | Lý do |
| :--- | :--- |
| Driver `explain`, bảng, lời giải, đề thi | Quyết định của người dùng (2026-12-21); thư viện tập trung vào tính toán và hình vẽ |
| Theme riêng của từng gói (`*-tikz-themes`) | Một hệ theme chung trong lõi |
| Nhân số, bộ phân tích, kho riêng trong từng gói | Lõi đã có, viết một lần |
| Driver `json`, `exporter` | Xuất dữ liệu là việc của `store`/N8, không phải một driver |
| Đối số vị trí, `[...]`, `*`, tên khóa bí danh | Một kiểu lệnh duy nhất |
| Tương thích ngược với gói cũ | Gói cũ giữ nguyên tới bước 7 rồi xóa; không mang nợ cũ sang |
| Tên tệp theo đợt (`batch`, `v2`, `misc`) | Tên theo việc, không theo lịch sử |

---

## 13. Điểm yếu đã biết (nói thẳng)

| Điểm yếu | Ảnh hưởng | Hướng xử lý |
| :--- | :--- | :--- |
| `bigint` chậm với số rất lớn | Bảng phân phối chính xác lớn mất hàng chục, hàng trăm giây trên pdfTeX | Tăng tốc nhân, chia ở lõi; đặt giới hạn theo số đo; nhánh Lua |
| Số thực trên pdfTeX và XeTeX chậm hơn Lua hàng nghìn lần ở vòng lặp lớn | Tích phân, thống kê nhiều số liệu chậm khi không dùng LuaTeX | Giới hạn bước và cảnh báo `slow-loop` [có]; khuyên dùng LuaTeX cho tài liệu nặng |
| Lua (`double`) và `\fp_*` (16 chữ số) không giống nhau tới từng chữ số | Quy tắc P8 ("giống từng ký tự") chỉ đúng với số chính xác | Sửa P8: số chính xác giống từng ký tự; số thực giống sau khi làm tròn tới ≤ 10 chữ số có nghĩa, và test kiểm cả hai nhánh |
| Bộ phân tích biểu thức chỉ nhận biến một chữ, chưa có `log(b,x)` | Một số đề của Func cũ chưa viết được | Quyết khi chuyển Func (plan-007, 3.3) |
| Chưa có lược đồ đối tượng (mục 3) | Đổi trường của Solve có thể làm hỏng Draw mà chỉ test hình bắt được | Đề xuất `[objects]` |
| Chuyển sáu gói còn lại là việc lớn (mỗi gói cũ 7.000–16.000 dòng) | Không xong trong một ngày dù chạy song song | Mỗi gói làm nhóm lệnh dùng nhiều trước, ghi rõ phần hoãn |

---

## 14. Việc cần làm để thiết kế này thành sự thật

| Thứ tự | Việc | Trạng thái |
| :---: | :--- | :--- |
| 1 | Chuyển sáu gói còn lại theo plan-009 (Set, Seq, Trig, Stat, Graph, Func) và hoàn tất Prob (8f, 8g) | Đang chạy song song, tạm dừng vì giới hạn sử dụng |
| 2 | Lược đồ đối tượng `[objects]` và kiểm tra trong `check.py` | [đề xuất] |
| 3 | Tăng tốc `bigint`, đặt giới hạn đầu vào theo số đo | [đề xuất] |
| 4 | Sửa quy tắc P8 cho số thực (mục 13) | [đề xuất] |
| 5 | Bộ nhớ đệm giữa các lần biên dịch, có cổng đo (mục 6.3) | [đề xuất] |
| 6 | Sinh tài liệu tra cứu và dữ liệu `TeXAtlas` từ `package.toml` | [đề xuất] |
| 7 | `GeoCompute` (bước 6), rồi xóa gói cũ và trỏ TeX Editor sang thư viện mới (bước 7) | Sau cùng |
