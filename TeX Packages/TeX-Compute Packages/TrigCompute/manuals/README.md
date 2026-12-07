# HỆ THỐNG TÀI LIỆU HƯỚNG DẪN SỬ DỤNG `fasttrig` (v3.0.0)

Chào mừng quý thầy cô, các bạn học sinh và tác giả soạn thảo tài liệu toán học đến với **Bộ Cẩm nang Hướng dẫn Sử dụng Gói LaTeX `fasttrig`** (phiên bản `v3.0.0`, phát hành ngày `2026-11-23`).

`fasttrig` là giải pháp toàn diện cho việc tính toán đại số lượng giác giải tích chính xác, giải tam giác, khảo sát hàm sóng, giải phương trình/bất phương trình, tự động lập bảng xét dấu/lời giải sư phạm, soạn đề thi trắc nghiệm theo định dạng mới của Bộ GD&ĐT từ năm 2025, và dựng hình đồ họa TikZ chất lượng cao.

---

## 1. Cấu Trúc Bộ 8 Tập Manual Người Dùng

Bộ tài liệu được chia thành 8 tập chuyên đề độc lập, giúp bạn nhanh chóng tra cứu và làm chủ từng tính năng:

| Tập | Tên Tập & Tệp Tài Liệu | Số Lệnh | Phạm Vi Chức Năng Chính |
| :-: | :--- | :-: | :--- |
| **01** | [Tập 1: Khởi động Nhanh & 6 Quy tắc Vàng](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-01_2026-11-23_khoi-dong-nhanh-va-quy-tac-su-dung.md) | *(Nền tảng)* | Cài đặt, 3 mẫu Preamble chuẩn (`pdflatex`, `xelatex`, `lualatex`), thực hành 60 giây và 6 nguyên tắc cốt lõi tránh lỗi. |
| **02** | [Tập 2: Góc Lượng Giác, Biến Đổi & Truy Xuất Dữ Liệu](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-02_2026-11-23_goc-luong-giac-bien-doi-dang-thuc-va-truy-xuat.md) | **9** | Khởi tạo góc, đổi đơn vị độ–rad–dms, suy diễn từ 1 giá trị, rút gọn góc lớn, khai triển hằng đẳng thức, kiểm chứng đẳng thức và 3 lệnh truy xuất dữ liệu (`\TrigVal`, `\TrigPrint`, `\TrigGet`). |
| **03** | [Tập 3: Giải Tam Giác, Hàm Sóng, Cực Trị & Mô Hình Thực Tế](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-03_2026-11-23_tam-giac-ham-song-cuc-tri-va-mo-hinh-thuc-te.md) | **4** | Giải 5 trường hợp tam giác phẳng (19 yếu tố hình học), khảo sát sóng điều hòa, tìm GTLN–GTNN trên đoạn và mô hình toán thực tế (đu quay, tháp, sóng). |
| **04** | [Tập 4: Phương Trình, Biện Luận Tham Số, BPT & Họ Nghiệm](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-04_2026-11-23_phuong-trinh-tham-so-bat-phuong-trinh-va-ho-nghiem.md) | **7** | Giải phương trình lượng giác, biện luận tham số $m$, giải bất phương trình cơ bản, thiết lập họ nghiệm, gộp nghiệm thông minh, loại nghiệm vi phạm ĐKXĐ và lọc nghiệm trên đoạn. |
| **05** | [Tập 5: Bảng Biểu, Lời Giải Sư Phạm & Khảo Thí THPT 2025+](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-05_2026-11-23_bang-bieu-loi-giai-sgk-va-khao-thi-thpt-2025.md) | **11** | Bảng giá trị đặc biệt, bảng biến thiên xét dấu, báo cáo tam giác, 5 dạng lời giải SGK tự động, soạn câu trắc nghiệm Đúng/Sai 4 ý và câu trả lời ngắn $\le 4$ ô điền. |
| **06** | [Tập 6: Đồ Họa TikZ — Bộ Chủ Đề, Màu Sắc & Đường Tròn Lượng Giác](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-06_2026-11-23_do-hoa-tikz-theme-va-duong-tron-luong-giac.md) | **7** | 5 chủ đề mỹ thuật (SGK, Trắng đen đề thi, Hiện đại, Beamer, Kỹ thuật), 11 màu chuẩn, 5 lớp chống đè nét và vẽ đường tròn lượng giác hoàn chỉnh. |
| **07** | [Tập 7: Đồ Họa TikZ — Đồ Thị Sóng, Tam Giác, Mô Hình & Xuất Tọa Độ](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-07_2026-11-23_do-hoa-tikz-do-thi-song-tam-giac-mo-hinh-va-toa-do.md) | **4** | Dựng đồ thị sóng tuần hoàn có vạch chia $\pi$, dựng hình học giải tích tam giác, đồ thị mô hình thực tế và xuất tọa độ tùy biến. |
| **08** | [Tập 8: Xử Lý Lỗi, 8 Bẫy Thường Gặp & Sổ Tay Tra Cứu Toàn Diện](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-08_2026-11-23_xu-ly-loi-bay-thuong-gap-va-tra-cuu-nhanh.md) | *(Tổng hợp)* | Cẩm nang 20 mã chẩn đoán lỗi (nguyên nhân $\to$ cách sửa), 8 bẫy kỹ thuật thực tế, bảng tra cứu 13 loại dữ liệu lưu trữ và 4 ví dụ kịch bản ứng dụng mẫu. |

---

## 2. Bốn Lộ Trình Đọc Nhanh Theo Vai Trò Người Dùng

Tùy theo mục đích sử dụng, bạn có thể lựa chọn lộ trình tinh gọn sau đây để nắm bắt ngay các lệnh cần thiết mà không phải đọc tuần tự từ đầu đến cuối:

```
[Người dùng mới] ──> Tập 1 (60s Khởi động)
                         │
        ┌────────────────┼────────────────┬────────────────┐
        ▼                ▼                ▼                ▼
[Lộ trình A]      [Lộ trình B]      [Lộ trình C]      [Lộ trình D]
Toán 9–10         Toán 11           Soạn Đề THPT      Slide & Sách
Tam giác, Góc     Hàm số, PT, BPT   Trắc nghiệm 2025  TikZ & Mỹ thuật
(Tập 2, 3)        (Tập 2, 4, 5)     (Tập 4, 5)        (Tập 6, 7)
```

### Lộ trình A: Dành cho Giáo viên Toán 9 & Toán 10 (Hệ thức lượng & Giải tam giác)
* **Mục tiêu:** Tính toán góc lượng giác, đổi đơn vị, giải tam giác tự động và vẽ hình minh họa tam giác chuẩn xác.
* **Các tập nên đọc:**
  1. [Tập 1](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-01_2026-11-23_khoi-dong-nhanh-va-quy-tac-su-dung.md): Cài đặt và quy tắc bọc tham số.
  2. [Tập 2](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-02_2026-11-23_goc-luong-giac-bien-doi-dang-thuc-va-truy-xuat.md): Sử dụng `\TrigAngle`, `\TrigConvert` và in kết quả bằng `\TrigPrint`.
  3. [Tập 3](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-03_2026-11-23_tam-giac-ham-song-cuc-tri-va-mo-hinh-thuc-te.md): Khai thác sức mạnh của `\TrigTriangle` (giải trọn bộ 19 đại lượng từ cạnh, góc đến $R, r, S, h_a, m_a$).
  4. [Tập 5](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-05_2026-11-23_bang-bieu-loi-giai-sgk-va-khao-thi-thpt-2025.md): In báo cáo tổng hợp tam giác bằng `\TrigPrintTriangleReport`.
  5. [Tập 7](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-07_2026-11-23_do-hoa-tikz-do-thi-song-tam-giac-mo-hinh-va-toa-do.md): Vẽ hình tam giác giải tích chuẩn xác tuyệt đối qua `\TrigTikzDrawTriangle`.

### Lộ trình B: Dành cho Giáo viên Toán 11 (Hàm số, Phương trình & Bất phương trình)
* **Mục tiêu:** Rút gọn góc lượng giác lớn, chứng minh đẳng thức, giải phương trình/bất phương trình, quản lý họ nghiệm và lập bảng biến thiên.
* **Các tập nên đọc:**
  1. [Tập 2](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-02_2026-11-23_goc-luong-giac-bien-doi-dang-thuc-va-truy-xuat.md): Dùng `\TrigReduce`, `\TrigIdentity`, `\TrigVerify` để biên soạn bài tập biến đổi.
  2. [Tập 3](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-03_2026-11-23_tam-giac-ham-song-cuc-tri-va-mo-hinh-thuc-te.md): Dùng `\TrigWave` (khảo sát sóng/dao động) và `\TrigExtrema` (tìm GTLN, GTNN).
  3. [Tập 4](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-04_2026-11-23_phuong-trinh-tham-so-bat-phuong-trinh-va-ho-nghiem.md): Nắm vững bộ 7 lệnh giải phương trình `\TrigSolveEq`, biện luận tham số `\TrigParamEq`, bất phương trình `\TrigSolveIneq`, gộp nghiệm `\TrigCombineRoots`, loại nghiệm `\TrigExcludeRoots` và lọc nghiệm `\TrigFilterDomain`.
  4. [Tập 5](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-05_2026-11-23_bang-bieu-loi-giai-sgk-va-khao-thi-thpt-2025.md): Xuất lời giải tự động qua `\TrigPrintSolutions`, `\TrigExplainEq` và bảng xét dấu `\TrigPrintSignTable`.
  5. [Tập 6](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-06_2026-11-23_do-hoa-tikz-theme-va-duong-tron-luong-giac.md): Biểu diễn các điểm ngọn của họ nghiệm trên đường tròn lượng giác bằng `\TrigTikzPlotPoints` và `\TrigTikzUnitCircle`.

### Lộ trình C: Dành cho Giáo viên Soạn Đề thi THPT Chương Trình Mới (2025+)
* **Mục tiêu:** Tự động tạo câu hỏi trắc nghiệm Đúng/Sai 4 ý phân hóa 4 mức độ nhận thức (NB–TH–VD–VDC) và định dạng câu trả lời ngắn chuẩn phiếu thi trắc nghiệm.
* **Các tập nên đọc:**
  1. [Tập 4](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-04_2026-11-23_phuong-trinh-tham-so-bat-phuong-trinh-va-ho-nghiem.md): Giải phương trình và đếm nghiệm trên đoạn qua `\TrigFilterDomain`.
  2. [Tập 5](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-05_2026-11-23_bang-bieu-loi-giai-sgk-va-khao-thi-thpt-2025.md): Tập trung vào phân hệ khảo thí gồm `\TrigBuildTrueFalse`, `\TrigPrintTrueFalseItems` (hỗ trợ chế độ đề thi `exam`, đáp án `key`, lời giải `solution`) và `\TrigFormatShortAnswer` (kiểm soát số chữ số $\le 4$ ký tự điền ô).
  3. [Tập 6](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-06_2026-11-23_do-hoa-tikz-theme-va-duong-tron-luong-giac.md): Kích hoạt chủ đề trắng đen in ấn `theme=exam-bw` tối ưu 100% cho máy photocopy đề thi.

### Lộ trình D: Dành cho Tác giả Biên soạn Sách Chuyên Khảo & Slide Beamer
* **Mục tiêu:** Tạo hình vẽ thẩm mỹ cao cấp, phối màu chuẩn xuất bản, quản lý lớp vẽ không bị che nhãn và hiệu ứng từng bước trên slide.
* **Các tập nên đọc:**
  1. [Tập 6](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-06_2026-11-23_do-hoa-tikz-theme-va-duong-tron-luong-giac.md): Làm chủ 11 mã màu RGB, 5 bộ chủ đề dựng sẵn (`sgk-vietnam`, `modern-color`, `beamer-slide`, `blueprint-dark`), hệ thống 5 lớp PGF và vẽ cung xoắn ốc định hướng.
  2. [Tập 7](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-07_2026-11-23_do-hoa-tikz-do-thi-song-tam-giac-mo-hinh-va-toa-do.md): Vẽ đồ thị sóng điều hòa tuần hoàn có ngắt tiệm cận, vẽ mô hình đu quay/tháp và xuất tọa độ tùy biến qua `\TrigTikzExportCoords`.

---

## 3. Bảng Tra Cứu Nhanh Toàn Bộ 42 Lệnh Công Khai

| STT | Tên Lệnh Công Khai | Phân Hệ Chức Năng | Tập Manual & Liên Kết Chi Tiết |
| :-: | :--- | :--- | :--- |
| 1 | `\TrigAngle` | Góc lượng giác & Giá trị cơ sở | [Tập 2 — Mục 1.1](#cmd-trigangle) |
| 2 | `\TrigFromValue` | Suy diễn giá trị lượng giác từ 1 giá trị đã biết | [Tập 2 — Mục 1.2](#cmd-trigfromvalue) |
| 3 | `\TrigConvert` | Chuyển đổi đơn vị góc (độ, radian, dms) | [Tập 2 — Mục 1.3](#cmd-trigconvert) |
| 4 | `\TrigReduce` | Rút gọn góc lớn & hạ chu kỳ | [Tập 2 — Mục 2.1](#cmd-trigreduce) |
| 5 | `\TrigIdentity` | Khai triển & biến đổi hằng đẳng thức | [Tập 2 — Mục 2.2](#cmd-trigidentity) |
| 6 | `\TrigVerify` | Kiểm chứng tính đúng đắn của đẳng thức | [Tập 2 — Mục 2.3](#cmd-trigverify) |
| 7 | `\TrigVal` | Truy xuất giá trị số thực nguyên thủy (mở rộng tức thì) | [Tập 2 — Mục 3.1](#cmd-trigval) |
| 8 | `\TrigPrint` | In giá trị toán học định dạng đẹp | [Tập 2 — Mục 3.2](#cmd-trigprint) |
| 9 | `\TrigGet` | Lưu giá trị vào macro tùy chỉnh (an toàn hệ thống) | [Tập 2 — Mục 3.3](#cmd-trigget) |
| 10 | `\TrigTriangle` | Giải tam giác phẳng toàn diện (19 đại lượng) | [Tập 3 — Mục 1.1](#cmd-trigtriangle) |
| 11 | `\TrigWave` | Khảo sát hàm sóng & dao động điều hòa | [Tập 3 — Mục 2.1](#cmd-trigwave) |
| 12 | `\TrigExtrema` | Tìm GTLN, GTNN và điểm cực trị | [Tập 3 — Mục 3.1](#cmd-trigextrema) |
| 13 | `\TrigModel` | Mô hình toán học thực tế (đu quay, tháp, sóng) | [Tập 3 — Mục 4.1](#cmd-trigmodel) |
| 14 | `\TrigSolveEq` | Giải phương trình lượng giác | [Tập 4 — Mục 1.1](#cmd-trigsolveeq) |
| 15 | `\TrigParamEq` | Biện luận phương trình chứa tham số $m$ | [Tập 4 — Mục 1.2](#cmd-trigparameq) |
| 16 | `\TrigSolveIneq` | Giải bất phương trình lượng giác cơ bản | [Tập 4 — Mục 1.3](#cmd-trigsolveineq) |
| 17 | `\TrigRootSet` | Khai báo & quản lý tập họ nghiệm | [Tập 4 — Mục 2.1](#cmd-trigrootset) |
| 18 | `\TrigCombineRoots` | Gộp thông minh các họ nghiệm cách đều | [Tập 4 — Mục 2.2](#cmd-trigcombineroots) |
| 19 | `\TrigExcludeRoots` | Loại bỏ điểm nghiệm vi phạm điều kiện xác định | [Tập 4 — Mục 2.3](#cmd-trigexcluderoots) |
| 20 | `\TrigFilterDomain` | Lọc danh sách nghiệm cụ thể trên đoạn số học | [Tập 4 — Mục 2.4](#cmd-trigfilterdomain) |
| 21 | `\TrigPrintValueTable` | In bảng giá trị lượng giác của các góc đặc biệt | [Tập 5 — Mục 1.1](#cmd-trigprintvaluetable) |
| 22 | `\TrigPrintSignTable` | Lập bảng biến thiên & xét dấu hàm lượng giác | [Tập 5 — Mục 1.2](#cmd-trigprintsigntable) |
| 23 | `\TrigPrintTriangleReport` | In báo cáo sư phạm tổng hợp 19 yếu tố tam giác | [Tập 5 — Mục 1.3](#cmd-trigprinttrianglereport) |
| 24 | `\TrigPrintSolutions` | Trình bày công thức họ nghiệm theo định dạng SGK | [Tập 5 — Mục 2.1](#cmd-trigprintsolutions) |
| 25 | `\TrigExplainEq` | Xuất lời giải chi tiết từng bước giải phương trình | [Tập 5 — Mục 2.2](#cmd-trigexplaineq) |
| 26 | `\TrigPrintDomainRoots` | Trình bày tập hợp nghiệm cụ thể trên đoạn | [Tập 5 — Mục 2.3](#cmd-trigprintdomainroots) |
| 27 | `\TrigExplainAngle` | Xuất lời giải sư phạm xác định góc & góc phần tư | [Tập 5 — Mục 2.4](#cmd-trigexplainangle) |
| 28 | `\TrigExplainExtrema` | Xuất lời giải sư phạm đánh giá cực trị GTLN–GTNN | [Tập 5 — Mục 2.5](#cmd-trigexplainextrema) |
| 29 | `\TrigBuildTrueFalse` | Tạo câu hỏi trắc nghiệm Đúng/Sai 4 ý chuẩn THPT 2025 | [Tập 5 — Mục 3.1](#cmd-trigbuildtruefalse) |
| 30 | `\TrigPrintTrueFalseItems` | In 4 ý câu hỏi Đúng/Sai (chế độ đề thi/đáp án/lời giải) | [Tập 5 — Mục 3.2](#cmd-trigprinttruefalseitems) |
| 31 | `\TrigFormatShortAnswer` | Định dạng đáp án câu trả lời ngắn ($\le 4$ ký tự) | [Tập 5 — Mục 3.3](#cmd-trigformatshortanswer) |
| 32 | `\TrigTikzSet` | Cấu hình tham số đồ họa TikZ mặc định toàn cục | [Tập 6 — Mục 1.1](#cmd-trigtikzset) |
| 33 | `\TrigTikzDefineStyle` | Định nghĩa phong cách hiển thị hình học tùy biến | [Tập 6 — Mục 1.2](#cmd-trigtikzdefinestyle) |
| 34 | `\TrigTikzBaseCircle` | Vẽ đường tròn cơ sở, trục tọa độ & lưới phụ | [Tập 6 — Mục 2.1](#cmd-trigtikzbasecircle) |
| 35 | `\TrigTikzDirectedArc` | Vẽ cung tròn lượng giác có mũi tên định hướng | [Tập 6 — Mục 2.2](#cmd-trigtikzdirectedarc) |
| 36 | `\TrigTikzPlotPoints` | Chấm các điểm biểu diễn của họ nghiệm trên đường tròn | [Tập 6 — Mục 2.3](#cmd-trigtikzplotpoints) |
| 37 | `\TrigTikzAxisLine` | Vẽ trục sin, cos hoặc các trục phụ tang, cotang | [Tập 6 — Mục 2.4](#cmd-trigtikzaxisline) |
| 38 | `\TrigTikzUnitCircle` | Vẽ trọn vẹn bức tranh đường tròn lượng giác SGK | [Tập 6 — Mục 2.5](#cmd-trigtikzunitcircle) |
| 39 | `\TrigDrawWave` / `\TrigTikzDrawWave` | Dựng đồ thị hàm sóng tuần hoàn hình sin/côsin | [Tập 7 — Mục 1.1](#cmd-trigtikzdrawwave) |
| 40 | `\TrigDrawTriangle` / `\TrigTikzDrawTriangle` | Dựng hình học giải tích tam giác chuẩn xác | [Tập 7 — Mục 1.2](#cmd-trigtikzdrawtriangle) |
| 41 | `\TrigDrawModel` / `\TrigTikzDrawModel` | Vẽ đồ thị mô hình thực tế (đu quay, tháp, sóng) | [Tập 7 — Mục 1.3](#cmd-trigtikzdrawmodel) |
| 42 | `\TrigTikzExportCoords` | Xuất các điểm mút thành tọa độ TikZ tùy biến | [Tập 7 — Mục 1.4](#cmd-trigtikzexportcoords) |

---
*Chúc quý thầy cô và các bạn có những trải nghiệm soạn thảo tài liệu toán học tuyệt vời cùng `fasttrig`!*
