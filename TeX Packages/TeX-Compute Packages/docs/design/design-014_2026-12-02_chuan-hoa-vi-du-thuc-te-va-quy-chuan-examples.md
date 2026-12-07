# Quy chuẩn Ví dụ Thực tế & Hệ thống `examples/` cho Dự án `TeX-Compute Packages`

> **Mã tài liệu:** `design-014` · **Ngày ban hành:** 2026-12-02 · **Trạng thái:** Hiệu lực toàn dự án
> **Phạm vi:** Áp dụng thống nhất cho toàn bộ 9 gói `*Compute` (`FuncCompute`, `GeoCompute`, `GraphCompute`, `LinAlgCompute`, `ProbCompute`, `SeqCompute`, `SetCompute`, `StatCompute`, `TrigCompute`).
> **Tài liệu liên quan:**
> - [design-000_2026-12-02_package-structure-rules.md](./design-000_2026-12-02_package-structure-rules.md) — Quy chuẩn cấu trúc gói & đặt tên thư mục `examples/`
> - [design-012_2026-12-02_chuan-hoa-he-thong-api-va-tai-lieu-api.md](./design-012_2026-12-02_chuan-hoa-he-thong-api-va-tai-lieu-api.md) — Chuẩn hóa hệ thống API
> - [design-013_2026-12-02_chuan-hoa-quy-uoc-dat-ten-lenh-toan-du-an.md](./design-013_2026-12-02_chuan-hoa-quy-uoc-dat-ten-lenh-toan-du-an.md) — Quy ước đặt tên lệnh chuẩn toàn dự án

---

## 1. Mục tiêu & Triết lý Thiết kế Ví dụ

Mỗi ví dụ trong `<Pkg>/examples/` không chỉ là một tệp kiểm thử biên dịch, mà phải là một **Case Study toán học thực tế** hoàn chỉnh, phục vụ đồng thời 4 mục tiêu:

1. **Giá trị sư phạm & thực tiễn:** Người dùng (giáo viên, tác giả giáo trình, sinh viên, kỹ sư) nhìn thấy ngay bài toán thực tế có ý nghĩa và cách gói `*Compute` giải quyết trọn vẹn bài toán đó.
2. **Minh bạch mã nguồn (Copy-and-Run):** Đọc trực tiếp đoạn mã sử dụng gói ngay trong tài liệu PDF/LaTeX để tái sử dụng nhanh mà không cần mò ngược tệp `.tex`.
3. **Minh bạch phụ thuộc (Dependency Clarity):** Phân tách rạch ròi đâu là năng lực tính toán/vẽ của gói chính và đâu là gói LaTeX phụ trợ trình bày.
4. **Vòng phản hồi cải tiến API (Feedback Loop):** Mỗi ví dụ thực tế là một phép thử thực chiến giúp phát hiện sớm các điểm rườm rà (boilerplate), khóa tùy chọn còn thiếu hoặc lệnh mới cần bổ sung cho gói.

---

## 2. Phân loại Ví dụ & Chuẩn Nguồn gốc Bài toán (Provenance)

### 2.1. Ba phân loại chuẩn

| Phân loại | Mức ưu tiên | Mô tả & Phạm vi sử dụng |
|---|---|---|
| `Real-World Case Study` | **Ưu tiên hàng đầu** | Bài toán ứng dụng thực tế (vật lý, kinh tế, tài chính, kỹ thuật, xác suất thống kê thực nghiệm, tối ưu hóa...) có số liệu và ngữ cảnh rõ ràng. |
| `Exam / Textbook Problem` | **Khuyến khích** | Bài toán chuẩn mực từ SGK Chương trình GDPT 2018, đề thi THPT Quốc gia, đề HSG, hoặc giáo trình đại học chuẩn. |
| `Feature / Theme Showcase` | **Hạn chế / Có chọn lọc** | Chỉ dùng khi cần trưng bày hệ thống theme, bảng màu hoặc gallery tính năng trình bày của `drivers/`. Vẫn phải gắn với bài toán cụ thể, không dùng hàm/dữ liệu vô nghĩa. |

### 2.2. Quy tắc Trích dẫn Nguồn gốc (Metadata Provenance)

- **Bài toán trích từ nguồn có sẵn:** Ghi đầy đủ `Tên tài liệu / Kỳ thi · Năm · Trang / Câu số · Tác giả/Đơn vị (hoặc URL nếu có)`.
  - *Ví dụ:* `Đề tham khảo THPT Quốc gia môn Toán 2024 (Bộ GD&ĐT), Câu 45` hoặc `Toán 12 Kết nối tri thức (Tập 1, 2024), Ví dụ 3, tr. 32`.
- **Bài toán tự thiết kế theo bối cảnh thực tế:** Ghi rõ `[Tự xây dựng theo bối cảnh thực tế — <lĩnh vực>]` và nêu rõ giả định mô hình hóa (ví dụ: đơn vị tính, mô hình lãi kép, hệ số ma sát...).
- **Cấm tuyệt đối:** Không tạo bài toán "rỗng" không có ngữ cảnh hoặc không rõ xuất xứ (ví dụ chỉ viết "Cho $f(x)=x^3-3x$" mà không có mục đích sư phạm hoặc nguồn trích dẫn).

---

## 3. Cấu trúc Bắt buộc 6 Thành phần trong Một Ví dụ (`.tex` / `.pdf`)

Mọi ví dụ mới trong `examples/example-NN_YYYY-MM-DD_<mo-ta>/` bắt buộc thể hiện đầy đủ **6 thành phần** sau theo đúng thứ tự logic trong tài liệu biên dịch ra PDF:

### Thành phần 1 — Khung Metadata Bài toán
Đặt ở đầu mỗi bài toán/ví dụ (dạng bảng hoặc hộp thông tin gọn):
- **Tiêu đề bài toán:** Tên ngắn gọn, mô tả đúng bản chất thực tế.
- **Gói & Nhóm lệnh trọng tâm:** Tên gói (ví dụ `FuncCompute / fastcalc`) và các lệnh cốt lõi được minh họa.
- **Phân loại:** `Real-World Case Study` | `Exam / Textbook Problem` | `Feature / Theme Showcase`.
- **Nguồn gốc (Provenance):** Trích dẫn chính xác theo Mục 2.2.
- **Engine đã kiểm chứng:** `pdflatex`, `xelatex`, `lualatex` (ghi rõ nếu bắt buộc `lualatex` cho `backend=lua`).

### Thành phần 2 — Đề bài Chuẩn (Problem Statement)
- Nêu lại đề bài **nguyên văn** (nếu trích từ đề thi/SGK) hoặc **chuẩn mực, chặt chẽ** (nếu tự xây dựng) trong một khung nổi bật (ví dụ `Đề bài`).
- Phải đầy đủ: giả thiết đầu vào, miền xác định / điều kiện ràng buộc, đơn vị đo lường, và yêu cầu cần tính/vẽ rõ ràng.

### Thành phần 3 — Kết quả Trực quan & Lời giải Tự động (Rendered Output)
- Toàn bộ kết quả tính toán, bảng biến thiên/thống kê, đồ thị, hình học phải được **sinh trực tiếp từ lệnh của gói**.
- **Cấm tuyệt đối hard-code** con số kết quả bằng tay trong lời giải: mọi giá trị số/biểu thức kết quả chèn vào văn bản phải lấy động qua cơ chế truy xuất của gói (`\*Val`, `\*Print`, `\*Get`, `\*GetFP`...).

### Thành phần 4 — Mã nguồn Sử dụng Gói (Package Code Listing)
- Hiển thị đầy đủ, sạch đẹp đoạn mã LaTeX cốt lõi sử dụng gói đang xây dựng ví dụ (từ bước khai báo dữ liệu/hàm, tính toán, truy xuất kết quả đến gọi driver vẽ).
- **Bắt buộc dùng bộ tiền tố chuẩn mới theo `design-013`:**
  - `FuncCompute`: `\Calc*` (và `\CalcDraw*`, `\CalcTheme`)
  - `GeoCompute`: `\Geo*` (và `\GeoDraw*`, `\GeoTheme`)
  - `GraphCompute`: `\Graph*` (và `\GraphDraw*`, `\GraphTheme`)
  - `LinAlgCompute`: `\LinAlg*` (và `\LinAlgDraw*`, `\LinAlgTheme`)
  - `ProbCompute`: `\Prob*` (và `\ProbDraw*`, `\ProbTheme`)
  - `SeqCompute`: `\Seq*`, `\Fin*` (và `\SeqDraw*`, `\FinDraw*`, `\SeqTheme`)
  - `SetCompute`: `\Set*`, `\Logic*` (và `\SetDraw*`, `\LogicDraw*`, `\SetTheme`)
  - `StatCompute`: `\Stat*` (và `\StatDraw*`, `\StatTheme`)
  - `TrigCompute`: `\Trig*` (và `\TrigDraw*`, `\TrigTheme`)
- **Nguyên tắc Single Source of Truth (Khuyến nghị mạnh):** Dùng `tcblisting` (của `tcolorbox`) hoặc cơ chế nạp mã trực tiếp để khối mã nguồn hiển thị cho người đọc **trùng khớp 100%** với mã đã thực thi sinh ra Thành phần 3, tránh tình trạng sửa code nhưng quên sửa đoạn listing minh họa.

### Thành phần 5 — Danh mục Các gói Phụ trợ & Mục đích Sử dụng (External Packages Table)
- Bắt buộc có bảng tổng hợp **mọi gói LaTeX bên ngoài** được nạp trong ví dụ (ngoài gói `*Compute` chính), theo cấu trúc 3 cột:

| Tên gói | Vai trò trong ví dụ | Phân loại phụ thuộc |
|---|---|---|
| `amsmath`, `amssymb` | Định dạng công thức và ký hiệu toán học chuẩn | Phụ thuộc trình bày chuẩn |
| `tikz` / `pgfplots` | Nền tảng đồ họa cho `drivers/` của gói | Phụ thuộc lõi của driver vẽ |
| `tcolorbox` | Khung `Đề bài`, khung `Mã nguồn`, hộp kết quả | Chỉ phục vụ trình bày ví dụ |
| `booktabs`, `siunitx` | Kẻ bảng chuẩn học thuật & căn chỉnh đơn vị/số | Chỉ phục vụ trình bày ví dụ |

- Nếu sử dụng macro dùng chung trong `examples/common/`, cũng phải liệt kê rõ tên tệp `.sty` và vai trò trong bảng này.

### Thành phần 6 — Đánh giá & Đề xuất Tính năng Mới cho Gói (Feedback & Feature Suggestions)
Mỗi ví dụ phải kết thúc bằng mục đánh giá thực chiến gồm 3 ý:
1. **Điểm mạnh đã đáp ứng tốt:** Những bước nào gói xử lý tự động, giảm tải tính tay đáng kể.
2. **Điểm ma sát (Friction) khi viết ví dụ:** Chỗ nào còn phải viết code LaTeX/TikZ thủ công, lặp lại nhiều (boilerplate), hoặc cần ép kiểu thủ công.
3. **Đề xuất tính năng / lệnh / khóa mới (nếu có):** Trình bày dạng bảng gồm `Tên lệnh / Khóa đề xuất (chuẩn design-013)`, `Mức ưu tiên (P1/P2/P3)`, `Mô tả nhu cầu thực tế`.
   - *Lưu ý:* Nếu ví dụ hiện tại đã mượt mà và chưa phát sinh đề xuất mới, vẫn phải giữ mục này và ghi rõ: *"Chưa phát sinh đề xuất tính năng mới; API hiện tại đáp ứng trọn vẹn bài toán này."* (Tuyệt đối không xóa bỏ mục).

---

## 4. Quy chuẩn Cấu trúc Thư mục, Đặt tên & Tái lập (Kế thừa `design-000`)

1. **Đặt tên thư mục và tệp chính:**
   - Theo `design-000`:
     ```text
     examples/example-NN_YYYY-MM-DD_<mo-ta-khong-dau>/
     ├── example-NN_YYYY-MM-DD_<mo-ta-khong-dau>.tex
     └── example-NN_YYYY-MM-DD_<mo-ta-khong-dau>.pdf
     ```
   - Không tạo các phiên bản `_v2.tex` song song trong cùng thư mục; khi nâng cấp, cập nhật trực tiếp tệp chính (hoặc tách thành `example-(NN+1)` nếu là bài toán khác).
2. **Tài nguyên dùng chung (`examples/common/`):**
   - Khung đề bài, hộp code `tcblisting`, bảng Metadata, bảng Gói phụ trợ và khối Đề xuất tính năng nên được đóng gói thành macro/environment chuẩn đặt trong `examples/common/` để tái sử dụng đồng bộ cho toàn bộ ví dụ trong gói.
3. **Độc lập môi trường & Đa engine:**
   - Không dùng đường dẫn tuyệt đối cá nhân (`D:\...`, `C:\Users\...`), không phụ thuộc font hệ thống hiếm nếu không cần thiết.
   - Phải biên dịch sạch trên cả 3 engine chuẩn (`pdflatex`, `xelatex`, `lualatex`) thông qua `python <Pkg>/qa/qa.py`. Trường hợp ví dụ chuyên biệt dùng `backend=lua` (chỉ chạy `lualatex`), phải ghi chú rõ ngay tại Thành phần 1 (Metadata).
4. **Sạch artifacts biên dịch:**
   - Sau khi biên dịch ra `.pdf`, **bắt buộc xóa sạch** `*.aux`, `*.log`, `*.out`, `*.toc`, `*.listing`, `texput.log`, `missfont.log` trước khi kết thúc công việc hoặc commit.

---

## 5. Quy chuẩn Thẩm mỹ & Ngôn ngữ Toán học (Typographic Standards)

- **Mã hóa & Ngôn ngữ:** Tệp `.tex` dùng UTF-8 chuẩn; văn bản tiếng Việt đúng chính tả, thuật ngữ thống nhất theo Chương trình GDPT 2018.
- **Ký hiệu toán học chuẩn mực:** Dùng `\sin`, `\cos`, `\ln`, `\log`, `\mathrm{d}x`, `\operatorname{...}` thay vì chữ nghiêng thô; đơn vị đo tách khoảng chuẩn hoặc dùng `siunitx`.
- **Định dạng số nhất quán:** Thiết lập `locale` (ví dụ dấu phẩy/dấu chấm thập phân, số chữ số sau dấu phẩy) thống nhất giữa lời giải văn bản, bảng số liệu và nhãn trên hình vẽ.
- **Kiểm tra trình bày:** Không để tràn lề nghiêm trọng (`Overfull \hbox`), bảng hoặc khung code bị cắt ngang vô lý, hay chữ trên đồ thị chồng lấn nhau; bắt buộc mở/kiểm tra PDF sau khi biên dịch.

---

## 6. Quy chuẩn Chỉ mục `examples/README.md` của Từng Gói

Mỗi gói `*Compute` phải duy trì tệp `<Pkg>/examples/README.md` dạng bảng chỉ mục chuẩn gồm đầy đủ các cột sau:

```markdown
| STT | Ví dụ (`.tex` / `.pdf`) | Phân loại & Nguồn gốc | Lệnh trọng tâm | Gói phụ trợ chính | Đề xuất tính năng | QA 3 engine |
|---:|---|---|---|---|---|---|
| 01 | [example-01_...](./example-01_.../example-01_....tex) ([PDF](./example-01_.../example-01_....pdf)) | `Real-World` · ... | `\Calc...` | `tcolorbox`, `booktabs` | Có (1 đề xuất P2) | ✅ pdflatex / xelatex / lualatex |
```

---

## 7. Khuôn mẫu Dùng chung (`tc-example.sty`) & Mẫu Khung `.tex` Chuẩn

Thay vì tự viết lại cấu trúc hộp và bảng cho từng gói, toàn bộ 9 gói `*Compute` sử dụng chung bộ khuôn mẫu chuẩn tại **`docs/templates/examples/`** (được đồng bộ vào `<Pkg>/examples/common/` bằng `python docs/templates/examples/sync_template.py`):

- **`tc-example.sty`:** Gói macro/style chuẩn tương thích cả 3 engine (`pdflatex`, `xelatex`, `lualatex`) với tiếng Việt UTF-8, cung cấp:
  - `\tcExampleHeader`, `\tcMetadata{pkg=..., category=..., source=..., commands=..., engines=...}` (Thành phần 1)
  - `\begin{tcProblem} ... \end{tcProblem}` (Thành phần 2)
  - `\begin{tcSolution} ... \end{tcSolution}`, `\tcResultBadge{...}{...}` (Thành phần 3)
  - `\begin{tcCodeAndOutput}` / `\begin{tcCodeListing}` (Thành phần 4 — `tcblisting`)
  - `\begin{tcPackages} \tcPkgRow{...}{...}{...} \end{tcPackages}` (Thành phần 5)
  - `\begin{tcFeedback}`, `\tcStrength`, `\tcFriction`, `\tcSuggestion`, `\tcNoSuggestion` (Thành phần 6)
- **`example-template.tex`:** Tệp khung chuẩn sẵn sàng copy vào `examples/example-NN_YYYY-MM-DD_<mo-ta>/`:

```latex
\documentclass[11pt,a4paper]{article}

\IfFileExists{tc-example.sty}{%
  \usepackage{tc-example}%
}{%
  \IfFileExists{../common/tc-example.sty}{%
    \usepackage{../common/tc-example}%
  }{%
    \usepackage{examples/common/tc-example}%
  }%
}
% \tcSetAccent{1E3A5F} % (Tùy chọn) đổi màu nhấn theo gói
% \usepackage{fastcalc}
% \usepackage{fastcalc-tikz-driver}

\begin{document}

\tcExampleHeader{FuncCompute (fastcalc) — Ví dụ 01}{<Tiêu đề>}{<Tóm tắt>}
\tcMetadata{
  pkg      = {FuncCompute (\texttt{fastcalc})},
  category = {Real-World Case Study},
  source   = {<Nguồn trích dẫn hoặc bối cảnh thực tế>},
  commands = {\texttt{\textbackslash Calc...}},
  engines  = {pdflatex, xelatex, lualatex},
}

\begin{tcProblem}[<Ngữ cảnh>]
<Đề bài chuẩn đầy đủ giả thiết, điều kiện, đơn vị.>
\end{tcProblem}

\begin{tcSolution}
<Lời giải và đồ thị/bảng sinh trực tiếp từ gói; dùng \*Val/\*Print/\*Get.>
\end{tcSolution}

\begin{tcCodeListing}[4.~Mã nguồn Sử dụng Gói (chuẩn \texttt{design-013})]
% Ma nguon su dung bo lenh chuan design-013
\end{tcCodeListing}

\begin{tcPackages}
  \tcPkgRow{tc-example}{Khuôn mẫu chuẩn 6 thành phần (\texttt{design-014})}{Hạ tầng ví dụ chung}
\end{tcPackages}

\begin{tcFeedback}
  \tcStrength{<Điểm mạnh.>}
  \tcFriction{<Điểm ma sát hoặc "Không có".>}
  \tcNoSuggestion
\end{tcFeedback}

\end{document}
```

---

## 8. Checklist Kiểm chứng (QA Gate) & Lộ trình Chuyển tiếp

### 8.1. Checklist 8 điểm bắt buộc trước khi chốt một ví dụ
1. Đúng đường dẫn và đặt tên `examples/example-NN_YYYY-MM-DD_<mo-ta-khong-dau>/` với `.tex` và `.pdf` trùng tên thư mục.
2. Có đủ **6 thành phần bắt buộc** (Metadata & Nguồn gốc, Đề bài chuẩn, Kết quả tự động không hard-code, Mã nguồn dùng lệnh chuẩn `design-013`, Bảng gói phụ trợ, Đánh giá & Đề xuất tính năng).
3. Chỉ sử dụng bộ lệnh chuẩn mới (`design-013`), không dùng alias cũ hoặc macro `[Deprecated]`.
4. Biên dịch thành công và tạo `.pdf` sạch đẹp; không có `Overfull \hbox` nghiêm trọng hay chồng lấn nhãn đồ họa.
5. Chạy `python <Pkg>/qa/qa.py` kiểm tra pass trên `pdflatex`, `xelatex`, `lualatex` (hoặc ghi chú rõ nếu ví dụ chỉ định riêng `lualatex`).
6. Chạy `python <Pkg>/gate/check.py` → `exit 0`.
7. Đã dọn sạch toàn bộ artifacts (`*.aux`, `*.log`, `*.out`, `*.listing`, `missfont.log`).
8. Đã cập nhật bảng chỉ mục trong `<Pkg>/examples/README.md` và `<Pkg>/CHANGELOG.md` (`[Unreleased]`).

### 8.2. Chính sách Chuyển tiếp
- **Bắt buộc 100%** đối với mọi ví dụ **tạo mới** hoặc **nâng cấp lớn** kể từ ngày 2026-12-02.
- Các ví dụ cũ đang tồn tại ở 9 gói (như tệp `.tex` rời tại `GeoCompute/examples/`, bản `_v2` tại `FuncCompute/examples/`, hay tệp `.listing`/`missfont.log` còn sót tại `SeqCompute/examples/`) sẽ được rà soát và nâng cấp đồng bộ theo kế hoạch migration riêng, tránh sửa xáo trộn ngoài phạm vi khi chưa có yêu cầu.
