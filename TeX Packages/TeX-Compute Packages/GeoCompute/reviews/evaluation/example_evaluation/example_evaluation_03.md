# Báo Cáo Tổng Hợp: Các Giới Hạn Của FastGeo Qua 18 Ví Dụ Hình Học IMO (2009–2026), Đối Chiếu Với Phiên Bản 2.2.0

**Mã tài liệu:** `EVAL-EXAMPLE-03`  
**Dự án:** GeoCompute – LaTeX3 / Expl3 Computational Geometry Engine  
**Vị trí lưu trữ:** `evaluation/example_evaluation/example_evaluation_03.md`  
**Ngày lập báo cáo:** 11/11/2026  
**Tập tài liệu cơ sở:** 18 tệp `limitations_evaluation.md` thuộc `examples/imo_2009_geometry` → `examples/imo_2026_geometry` (viết cho "FastGeo 2.1"); 18 tệp `imo_YYYY_geometry.tex`  
**Phiên bản đối tượng của các phép đo trong báo cáo:** `fastgeo.sty` 2.2.0 (commit `4f6be0e`), TeX Live 2025, pdfLaTeX  
**Báo cáo liên quan:** `EVAL-EXAMPLE-01` (v1.0, VMO), `EVAL-EXAMPLE-02` (v2.0, VMO), `evaluation_03_backend_strengths_weaknesses.md` (ĐG-03)

---

## MỤC LỤC

1. [Phạm vi và phương pháp](#1-phạm-vi-và-phương-pháp)
2. [Ma trận 18 bài toán IMO](#2-ma-trận-18-bài-toán-imo)
3. [Tổng hợp 60 mục giới hạn mà các tệp đã nêu](#3-tổng-hợp-60-mục-giới-hạn-mà-các-tệp-đã-nêu)
4. [Đối chiếu từng giới hạn với FastGeo 2.2.0](#4-đối-chiếu-từng-giới-hạn-với-fastgeo-220)
5. [Phát hiện mới từ chính các tệp `.tex`](#5-phát-hiện-mới-từ-chính-các-tệp-tex)
6. [Phân tích nguyên nhân gốc](#6-phân-tích-nguyên-nhân-gốc)
7. [Kiến nghị](#7-kiến-nghị)
8. [Những điều báo cáo này chưa kiểm tra](#8-những-điều-báo-cáo-này-chưa-kiểm-tra)

---

## 1. Phạm Vi Và Phương Pháp

Mỗi thư mục `examples/imo_YYYY_geometry/` có một bài toán hình học của kỳ thi IMO, một tài liệu LaTeX/TikZ (6–8 trang) và một tệp `limitations_evaluation.md` do người dựng ví dụ viết sau khi làm xong. Các tệp đó nêu **điểm mạnh** và **giới hạn** của gói lệnh, kèm đề xuất cho "FastGeo 2.2". Báo cáo này:

1. **Gom** mọi giới hạn đã nêu (60 mục) và nhóm theo loại;
2. **Kiểm chứng từng giới hạn** với phiên bản hiện tại 2.2.0 bằng tài liệu thử riêng (tài liệu thử và kết quả ghi ở mục 4), vì các tệp được viết cho bản 2.1 và nhiều lệnh được yêu cầu đã có;
3. **Đọc và biên dịch chính các tệp `.tex`** để xem ví dụ thực sự dùng gói đến đâu (mục 5), điều mà các tệp đánh giá không nói.

Số liệu về biên dịch do tôi đo: mỗi tài liệu được biên dịch hai lượt bằng pdfLaTeX trong thư mục tạm với `fastgeo.sty` của kho.

---

## 2. Ma Trận 18 Bài Toán IMO

| Năm | Bài (theo tệp) | Số trang đo được | Lỗi / cảnh báo fastgeo | Overfull | Lời gọi fastgeo thật trong thân tài liệu¹ | Số giới hạn nêu |
|---|---|---:|---|---:|---:|---:|
| 2009 | 2 | 6 | 0 / 0 | 6 | 140 (`\GeoNum` 108, `\GeoPrint` 22, `\GeoPoint` 5, `\GeoMidpoint` 3, `\GeoCircumcenterFromPoints` 2) | 4 |
| 2010 | 2 | 7 | 0 / 0 | 5 | 122 | 3 |
| 2011 | 6 | 7 | 0 / 0 | 5 | 100 | 3 |
| 2012 | 1 | 8 | 0 / 0 | 4 | 55 | 3 |
| 2013 | 4 | 8 | 0 / 0 | 6 | 60 | 3 |
| 2014 | 4 | 8 | 0 / 0 | 5 | 45 | 3 |
| 2015 | 4 | 8 | 0 / 0 | 6 | 55 | 4 |
| 2016 | 1 | 8 | 0 / 0 | 6 | 22 | 3 |
| 2017 | 4 | 8 | 0 / 0 | 8 | 16 | 3 |
| 2018 | 1 | 8 | 0 / 0 | 5 | 20 | 3 |
| 2019 | 2 | 8 | 0 / 0 | 9 | 25 | 3 |
| 2020 | 1 | 8 | 0 / 0 | 3 | 17 | 3 |
| 2021 | 4 | 8 | 0 / 0 | 3 | 24 | 3 |
| 2022 | 4 | 8 | 0 / 0 | 4 | 24 | 3 |
| 2023 | 2 | 8 | 0 / 0 | 0 | **0** | 4 |
| 2024 | 4 | 8 | 0 / 0 | 0 | **0** | 4 |
| 2025 | 2 | 8 | 0 / 0 | 0 | **0** | 4 |
| 2026 | 2 | 8 | 0 / 0 | 0 | **0** | 4 |

¹ Đếm các `\Geo...` ngoài khối `Verbatim`, ngoài `\texttt{...}` và ngoài dòng chú thích.

Cả 18 tài liệu biên dịch với 0 lỗi và 0 cảnh báo của fastgeo trên 2.2.0. Các tệp đánh giá của 2009–2011 nói "6–8 trang" và "không có cảnh báo Overfull"; số đo cho thấy 6/7/7 trang cho 2009–2011 và 3–9 hộp Overfull trong mọi tài liệu 2009–2022 (2023–2026 không có).

---

## 3. Tổng Hợp 60 Mục Giới Hạn Mà Các Tệp Đã Nêu

Các tệp nêu 60 mục (3–4 mục mỗi bài; trong bốn bài 2023–2026 một số mục là nhận xét điểm mạnh). Gộp theo nội dung (phán đoán của tôi) còn **38 giới hạn khác nhau**, thuộc 5 nhóm; mục 4 liệt kê từng giới hạn với bài nêu nó và kết quả kiểm chứng trên 2.2.0. Số liệu gộp từ bảng ở mục 4:

| Nhóm | Số giới hạn khác nhau | ✔ đã có | ~ một phần | ✘ còn thiếu |
|---|---:|---:|---:|---:|
| A. Dựng điểm / đường (giao điểm, tiếp tuyến, đối xứng, vị tự, đẳng giác...) | 17 | 11 | 2 | 4 |
| B. Kiểm tra tự động (`\GeoAssert...`) | 13 | 4 | 1 | 8 |
| C. Hạ tầng (phạm vi định nghĩa lệnh, tên biến) | 2 | 1 | 0 | 1 |
| D. Bố cục đồ họa (nhãn, khung nhìn, lớp) | 4 | 2 | 1 | 1 |
| E. Bộ giải ngoài phạm vi (hệ góc phi tuyến, điểm trong tam giác) | 2 | 0 | 1 | 1 |
| **Tổng** | **38** | **18** | **5** | **15** |

(Một số mục trong các tệp là nhận xét về điểm mạnh hoặc về bố cục chứ không phải thiếu sót; tôi chỉ đưa vào bảng những mục nêu một tính năng còn thiếu hoặc một khó khăn có thể kiểm chứng.)

**Kết luận chính của mục này:** **18 trên 38 giới hạn đã được giải quyết bằng một lệnh có sẵn** mà người dựng ví dụ không dùng hoặc không biết (phần lớn do bản 2.1 chưa có tài liệu: 83 trên 103 lệnh vắng sổ tay, ĐG-03 #19; nay đã có Phần IV); 5 giải quyết một phần; **15 còn đúng.**

---

## 4. Đối Chiếu Từng Giới Hạn Với FastGeo 2.2.0

Ký hiệu: ✔ = đã có, kiểm chứng bằng một tài liệu thử; ✘ = còn thiếu hoặc còn đúng; ~ = có một phần.

### 4.1 Nhóm A: dựng điểm và đường

| # | Giới hạn đã nêu (bài) | 2.2.0 | Chi tiết kiểm chứng |
|---|---|---|---|
| A1 | Không có giao điểm đường thẳng–đường tròn (2010, 2015) | ✔ | `\GeoSolve{type=line-circle-intersect, line=L, circle=K, points-out={X1,X2}}`. Với đường thẳng đi qua hai điểm của đường tròn, các nghiệm có sai số ~1e-13 (ví dụ hoành độ `-9.4e-14` thay cho 0) |
| A2 | Không có điểm thứ hai của cát tuyến (2015, 2017, 2021) | ✔ | `type=line-circle-other-intersect, other-than=A`; cùng sai số ~1e-13 |
| A3 | Không có giao điểm hai đường tròn, kể cả khi có điểm chung (2013, 2015, 2023) | ✔ | `type=circle-circle-intersect` và `circle-circle-other-intersect` |
| A4 | Không có giao điểm hai đường thẳng (2012, 2014, 2016) | ✔ | `\GeoPoint{type=intersection, of={L1,L2}}` |
| A5 | Không có tâm và tiếp điểm đường tròn bàng tiếp (2012, 2025) | ✔ | `\GeoTriangle` có `<T>_excenterA...` (kiểm chứng `T_excenterA` = 5.7025 cho tam giác (0,0),(4,0),(1,3)) và các tiếp điểm; `\GeoRealize` nếu cần |
| A6 | Không có tâm đẳng phương (2016) | ✔ | `\GeoRadicalCenter{circles={C1,C2,C3}, result=R}` |
| A7 | Không có phân giác trong tam giác (2018) | ✔ | `\GeoAngleBisector{L}{A}{B}{C}` (dạng vị trí) |
| A8 | Không có vị tự (2014) | ✔ | `\GeoHomothety{id=, center=, point=, ratio=}` |
| A9 | Không có tiếp tuyến tại một điểm của đường tròn (2023) | ✔ | `\GeoLine{id=Tg, tangent-circle=K, at=X}` (kiểm chứng: đường `2x - 4 = 0` cho K(0,0,2), X(2,0)) |
| A10 | Không có tiếp điểm của hai đường tròn tiếp xúc (2011) | ~ | Tiếp điểm là tâm vị tự trong (tiếp xúc ngoài) hoặc ngoài (tiếp xúc trong): `\GeoPoint{type=homothety-center, of={K,K2}, branch=internal}` (kiểm chứng: (2,0) cho K(0,0,2), K2(5,0,3)). Chưa có lệnh đặt tên "tiếp điểm" |
| A11 | Không có chân đường cao đồng thời (2013) | ✔ | `<T>_footA, _footB, _footC` của `\GeoTriangle` |
| A12 | Không có đối xứng tâm / đầu mút đường kính (2013) | ✔ | `\GeoPointReflection{id=, point=, across=}` với `across` là điểm |
| A13 | **Không có đối xứng của đường thẳng qua đường thẳng (2011)** | ✘ | `\GeoSolve{type=reflect, line=L, across=L2}` cho `nan`: chỉ có phản xạ **điểm**. Cách làm: phản xạ hai điểm của đường rồi dựng đường qua ảnh |
| A14 | **Không có tiếp tuyến song song với đường thẳng cho trước (2024, 2025)** | ✘ | Không có lệnh; cách làm: đường song song với khoảng cách `r` tới tâm (`\GeoLine` song song + `\GeoSolve` giao) |
| A15 | **Không có điểm hình bình hành (2016)** | ✘ | Cách làm: `\GeoPoint{type=translation}` hoặc phản xạ qua trung điểm; không có lệnh riêng |
| A16 | **Không có dựng điểm theo góc / đẳng giác / chuyển góc (2010, 2014, 2019, 2022)** | ~ | Có `type=isogonal` cho **điểm** đối với tam giác (liên hợp đẳng giác), `type=rotation`; không có "chuyển góc" hay đỉnh từ hai góc bằng nhau |
| A17 | **Dựng từ phương tích, cát tuyến song song, tam giác biết cạnh và hai góc, tứ giác ngoại tiếp, trung trực ∩ cung (2009, 2018, 2019, 2020, 2021)** | ✘ | Năm lệnh tiện ích riêng; không có. Trung trực ∩ đường tròn làm được bằng `type=perp-bisector` + `line-circle-intersect`, nhưng không có bộ lọc theo cung |

### 4.2 Nhóm B: kiểm tra tự động

| # | Giới hạn đã nêu (bài) | 2.2.0 | Chi tiết |
|---|---|---|---|
| B1 | Không có kiểm tra thẳng hàng (2010, 2015) | ✔ | `\GeoAssertCollinear[tol=, status-out=]{A,B,C}` (và `\GeoIfCollinear`) |
| B2 | Không có kiểm tra đồng viên (2015, 2019) | ~ | `\GeoAssertConcyclic{A,B,C,D}`: đúng 4 điểm; không nhận danh sách dài hơn |
| B3 | Không có kiểm tra đồng quy (2016, 2020) | ✔ | `\GeoAssertConcurrent{L1,L2,L3}` |
| B4 | Không có kiểm tra tiếp xúc đường thẳng–đường tròn (2009, 2017, 2025) | ✔ | `\GeoAssertTangent{L,K}` |
| B5 | Không có kiểm tra hai đường tròn tiếp xúc (2011) | ✔ | `\GeoAssertTangent{K,K2}` (kiểm chứng PASS cho hai đường tròn tiếp xúc ngoài) |
| B6 | **Không có `\GeoAssertParallel` (2017, 2018)** | ✘ | Chỉ có `\GeoIfParallel{L1,L2}{...}{...}` (kiểm chứng: `\GeoAssertParallel` chưa định nghĩa) |
| B7 | **Không có `\GeoAssertMidpoint` (2012)** | ✘ | chưa định nghĩa |
| B8 | **Không có kiểm tra phân giác (2020, 2023)** | ✘ | Cách làm: so hai `\GeoAngle` hoặc hai khoảng cách tới cạnh |
| B9 | **Không có kiểm tra góc bù (2024)** | ✘ | |
| B10 | **Không có kiểm tra chu vi đường gấp khúc bằng nhau (2021)** | ✘ | |
| B11 | **Không có kiểm tra phương tích qua điểm trong (2022)** | ✘ | Có `\GeoPower`, so sánh bằng tay |
| B12 | **Không có kiểm tra thứ tự điểm trên đường thẳng (2022)** | ✘ | |
| B13 | **Không có kiểm tra hai khoảng cách bằng nhau (2026)** | ✘ | Có `\GeoDistance`, so sánh bằng tay |

### 4.3 Nhóm C, D, E

| # | Giới hạn đã nêu (bài) | 2.2.0 | Chi tiết |
|---|---|---|---|
| C1 | **Lệnh `\GeoMidpoint`, `\GeoCircumcenterFromPoints`... không dùng được ở preamble (2009)** | ✘ | **Còn đúng.** Chúng được đăng ký bằng hook `begindocument`; gọi `\GeoMidpoint{M}{A}{B}` trước `\begin{document}` cho `Undefined control sequence` (kiểm chứng). Phần IV của sổ tay chưa nói điều này. Các lệnh `\GeoPoint`, `\GeoLine`... dùng được ở preamble? Không kiểm chứng ở đây |
| C2 | Tên bán kính chứa `_` (`R_ABC`) bị hiểu nhầm (2009) | ✔ | `\GeoCircumcenterFromPoints{O}[R_ABC]{A}{B}{C}` cho `R_ABC = 2.236…` (đúng); ĐG-03 mục 11.1 cũng ghi nhận |
| D1 | Chưa có đặt nhãn tự động tránh chồng lấn (2015, 2026) | ✔ | `\GeoAutoLabel` (phần IV, mini 09) — không thay được việc chọn tay trong hình rất dày; không đo hiệu quả ở báo cáo này |
| D2 | Chưa có khung nhìn / cắt tỉa tự động (2023, 2025) | ✔ | `\GeoAutoClip{...}`; từ Pha 9 các khóa `[padding=]` hoạt động và lệnh không còn treo khi thiếu danh sách |
| D3 | Chưa có lớp và hướng dẫn kiểu nét (2024, 2026) | ~ | `\GeoActivateLayers`, `\GeoActivatePrintStyles` có; **không có hướng dẫn kiểu nét** trong sổ tay |
| D4 | **Bố cục khi điểm phụ nằm xa (2023, 2025)** | ✘ | `\GeoAutoClip` cắt theo hộp bao nhưng không tự đặt `scale`; không có tự co giãn |
| E1 | **Không có bộ giải hệ phương trình góc phi tuyến (2026)** | ✘ | Ngoài phạm vi của một gói tính hình học trực tiếp; cách làm: giải số bên ngoài |
| E2 | **Không có kiểm tra điểm nằm trong tam giác (2026)** | ~ | `\GeoToBarycentric` cho tọa độ trọng tâm; so sánh dấu bằng tay, không có `\GeoIfInside` |

---

## 5. Phát Hiện Mới Từ Chính Các Tệp `.tex`

Đây là phần quan trọng nhất của báo cáo, vì nó làm thay đổi cách đọc các giới hạn ở trên.

### 5.1 Ví dụ 2009–2022: toàn bộ điểm được nhập bằng tọa độ số tính sẵn

Trên 14 tài liệu IMO 2009–2022 có **237 lệnh `\GeoPoint`, cả 237 đều dạng `pos = { <số thập phân> , <số thập phân> }`** (6 chữ số thập phân), và **0 lệnh `\GeoSolve`**. Các điểm dẫn xuất (giao điểm, tiếp điểm, đối xứng, điểm trên cát tuyến...) do tác giả tính ngoài TeX rồi gõ vào. Gói chỉ được dùng cho: nhập điểm, `\GeoMidpoint`, `\GeoCircumcenterFromPoints` (17 lần), và nhúng số/in số (`\GeoNum` 534 lần, `\GeoPrint` 311 lần). Hệ quả: **phần lớn các "giới hạn" nhóm A, B ở mục 4 là giới hạn của cách làm, không phải của gói**: người dựng không gọi `\GeoSolve` (đã có giao điểm đường–tròn, tròn–tròn, tiếp tuyến, tâm vị tự...).

Độ chính xác của các hình này cũng bị giới hạn bởi 6 chữ số thập phân đã gõ, không phải 16 chữ số của `l3fp`.

### 5.2 Ví dụ 2023–2026: không có lời gọi fastgeo nào được thực thi

Trong bốn tài liệu 2023–2026, **số lời gọi `\Geo...` thật bằng 0** (chỉ có gói được nạp). Hình vẽ dùng `\coordinate (A) at (-0.898333, 3.447898);` với tọa độ gõ sẵn (16–26 điểm mỗi hình). Không có gì được tính bằng fastgeo trong các tài liệu này, nên chúng **không thể** làm bằng chứng cho điểm mạnh hay giới hạn của gói, dù các tệp đánh giá viết như thể có.

### 5.3 Mã "FastGeo" trong PDF dùng cú pháp không tồn tại

Trang mã nguồn của các tài liệu (đặc biệt 2015, 2023–2026) in ra các dòng như

```latex
\GeoPoint{A}{0.0}{4.0}
\GeoPointReflection{B}{A}{MN}
\GeoCircleCircleIntersection{C1}{C2}{P1}{P2}
```

Dạng vị trí `\GeoPoint{A}{x}{y}` không phải cú pháp của gói (cú pháp là `\GeoPoint{id=A, pos={x,y}}`); `\GeoCircleCircleIntersection`, `\GeoLineIntersection`, `\GeoAssertMidpoint` và một số lệnh khác xuất hiện trong văn bản như **đề xuất** nhưng không tồn tại. Người đọc nào sao chép đoạn mã này sẽ gặp lỗi.

### 5.4 Các con số kiểm chứng được gõ sẵn

Bảng "kiểm chứng" ghi các sai số như `$0.00 \times 10^{-16}$` và `$1.78 \times 10^{-14}$` (2026), `$< 10^{-15}$` (2009) **là văn bản gõ tay**, không được tính trong tài liệu. Trong 2009, bảng ghi "Chính xác" cho các điểm mà thực chất là tọa độ đã gõ. Câu "độ chính xác dấu phẩy động Expl3 IEEE-754" (2009) cũng sai: `l3fp` là số thập phân 16 chữ số, không phải IEEE-754.

### 5.5 Những điều đúng trong các tệp đánh giá

* Cả 18 tài liệu biên dịch sạch trên 2.2.0 (0 lỗi, 0 cảnh báo).
* `\GeoCircumcenterFromPoints` cho tâm và bán kính đúng; `\GeoNum` nhúng số vào TikZ được; `\GeoMidpoint` dùng được trong thân tài liệu.
* Các giới hạn ✘ của mục 4 (đối xứng của đường thẳng, `\GeoAssertParallel`, `\GeoAssertMidpoint`, dùng ở preamble...) là có thật.

### 5.6 Mâu thuẫn nội bộ giữa các tệp

Tệp 2023 có bảng "15 năm" ghi IMO 2010 là **Bài 4** và IMO 2012 là **Bài 5**, trong khi tệp của hai năm đó ghi **Bài 2** và **Bài 1**; bảng cũng ghi mọi tài liệu "8 trang" (đo được: 6, 7, 7 cho 2009–2011). Cần thống nhất.

---

## 6. Phân Tích Nguyên Nhân Gốc

| Nguyên nhân | Biểu hiện | Hệ quả |
|---|---|---|
| **Tài liệu của gói thiếu khi các ví dụ được viết** (bản 2.1: 83/103 lệnh không có trong sổ tay) | Người dựng yêu cầu `\GeoCircleCircleIntersection`, `\GeoAssertCollinear`, `\GeoHomothety`, `\GeoRadicalCenter` mà các lệnh tương đương đã có | 18/38 giới hạn (cộng 5 một phần) thực ra là "chưa biết lệnh". Đã xử lý bằng Phần IV sổ tay (Pha 9) |
| **Tính ngoài, gõ vào** | 237/237 điểm nhập số tính sẵn; 0 lời gọi `\GeoSolve` | Ví dụ không thử gói; sai số bị chặn ở 1e-6 |
| **Mã minh họa không chạy được** | Cú pháp giả trong trang mã nguồn | Hướng dẫn sai cho người dùng |
| **Số liệu kiểm chứng gõ tay** | `0.00 × 10^-16` là văn bản | Tuyên bố độ chính xác không có cơ sở trong tài liệu |
| **Hạ tầng**: lệnh tiện ích đăng ký ở `begindocument` | C1 | Không dùng được ở preamble; chưa ghi trong sổ tay |
| **Phạm vi**: gói chưa có lớp lệnh `\GeoAssert` đầy đủ | B6–B13 | 8 lệnh kiểm tra thiếu |

---

## 7. Kiến Nghị

### 7.1 Cho các ví dụ IMO (việc cần làm trước khi dùng làm bằng chứng)

1. **Viết lại các điểm dẫn xuất bằng lệnh của gói**: giao điểm bằng `\GeoSolve{type=line-circle-intersect|circle-circle-intersect}`, tiếp tuyến bằng `\GeoLine{tangent-circle=,at=}`, tâm vị tự bằng `type=homothety-center`, tâm bàng tiếp bằng `<T>_excenterA`. Mỗi ví dụ nên chỉ còn nhập các điểm gốc của đề bài.
2. **Tính các sai số kiểm chứng trong tài liệu** (bằng `\GeoDistance`, `\GeoAngle`, `\GeoAssert...`) thay vì gõ tay.
3. **Sửa trang mã nguồn** để in đúng đoạn mã đã chạy (dùng `\VerbatimInput` từ tệp, hoặc `\input` có đánh dấu) – tương tự cách Phần IV của sổ tay lấy mã từ `examples/mini/`.
4. **Thêm ví dụ vào bộ kiểm thử**: hiện 18 tài liệu nằm trong golden (đầu ra), nhưng không có kiểm tra giá trị. Sau khi tính trong TeX, thêm khối `% expect:` do một oracle độc lập tính (`qa/mini_oracle.py`).
5. Đồng bộ lại bảng tổng hợp (số bài, số trang) giữa các tệp.

### 7.2 Cho gói FastGeo

| Ưu tiên | Việc | Giới hạn nguồn |
|---|---|---|
| Cao | Tài liệu: nói rõ trong sổ tay rằng các lệnh vỏ bọc vị trí (`\GeoMidpoint`, `\GeoCircumcenterFromPoints`...) **chỉ dùng được trong thân tài liệu**; hoặc đăng ký ngay khi nạp gói | C1 |
| Cao | `\GeoAssertParallel`, `\GeoAssertMidpoint`, `\GeoAssertEqualDistances` (thêm vào họ `\GeoAssert` hiện có, cùng quy ước `tol=`, `status-out=`) | B6, B7, B13 |
| Trung bình | Phản xạ đường thẳng qua đường thẳng (`type=reflect` với `line=`) | A13 |
| Trung bình | `\GeoAssertConcyclic` nhận danh sách dài hơn 4 điểm | B2 |
| Trung bình | Tiếp tuyến song song với một đường thẳng cho trước; điểm hình bình hành | A14, A15 |
| Thấp | Kiểm tra phân giác, góc bù, chu vi, thứ tự điểm, phương tích | B8–B12 |
| Thấp | Hướng dẫn kiểu nét và lớp cho hình nhiều đường tròn | D3 |
| Ngoài phạm vi | Bộ giải hệ phương trình góc phi tuyến | E1 |

---

## 8. Những Điều Báo Cáo Này Chưa Kiểm Tra

* Mỗi dòng ✔/✘ ở mục 4 dựa trên **một** tài liệu thử nhỏ (cấu hình đơn giản); không chứng minh lệnh đúng cho mọi cấu hình. Sai số ~1e-13 của giao điểm đường–tròn khi một nghiệm nằm trên đường tròn là số đo thật nhưng chỉ thấy ở một cấu hình.
* Tôi **không** kiểm tra tính đúng của các bài chứng minh toán học trong 18 tài liệu, cũng không kiểm tra các tọa độ đã gõ có thỏa điều kiện đề bài hay không.
* Không đánh giá chất lượng hình vẽ (mật độ nhãn, chồng lấn) ngoài số đếm Overfull.
* Việc gom 60 → 38 giới hạn khác nhau và phân vào nhóm là phán đoán của tôi; một số mục (ví dụ "đẳng giác") có thể tách hoặc gộp khác.
* Các tệp được viết cho "FastGeo 2.1"; tôi đo trên 2.2.0, nên bảng ở mục 4 trả lời "hiện nay còn thiếu không", không phải "người dựng đã sai".
