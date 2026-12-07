# Báo Cáo Kỹ Thuật Mở Rộng: Tái Cấu Trúc Toàn Diện Các Giới Hạn Đã Xác Thực & Dự Đoán Các Khuyết Tật Cùng Loại Của Thư Viện FastGeo

> **Ngày cập nhật tái cấu trúc:** 08/11/2026  
> **Phiên bản tài liệu:** 2.0 (Cấu trúc phân loại theo 4 Trục Trọng tâm Đồng bộ)  
> **Cơ sở dữ liệu thực nghiệm:** 22 bộ kiểm thử chuyên đề & đề thi chọn học sinh giỏi quốc gia VMO (Feuerbach, Simson/Steiner, Brocard, Descartes/Soddy, VMO 2026 $\to$ 2009).  
> **Cơ sở ngoại suy lý thuyết:** Hình học phẳng sơ cấp, Hình học giải tích, Hình học xạ ảnh, CAS (Computer Algebra Systems) và Kiến trúc gói mở rộng LaTeX3 (`expl3`).

---

## MỤC LỤC TỔNG QUAN HỆ THỐNG

- [1. Giới thiệu & Phương Pháp Luận Tái Cấu Trúc Khoa Học](#1-giới-thiệu--phương-pháp-luận-tái-cấu-trúc-khoa-học)
- [2. TRỤC I: HẠ TẦNG KỸ THUẬT, BỘ BIÊN DỊCH & QUẢN TRỊ TRẠNG THÁI (Kernel, Parser & Memory Architecture)](#2-trục-i-hạ-tầng-kỹ-thuật-bộ-biên-dịch--quản-trị-trạng-thái-kernel-parser--memory-architecture)
  - [Nhóm 1.1: Quản lý Chuỗi Token, Ký tự Đặc biệt & Phân tích Cú pháp (Token Sanitization & Parser)](#nhóm-11-quản-lý-chuỗi-token-ký-tự-đặc-biệt--phân-tích-cú-pháp-token-sanitization--parser)
    - [1.1.1. [Xác thực] Lỗi Mở rộng Token (Token List Expansion Failure) trong \GeoSolve](#111-xác-thực-lỗi-mở-rộng-token-token-list-expansion-failure-trong-geosolve)
    - [1.1.2. [Xác thực] Lỗi Trình Phân Tích (Parser Crash) khi Định danh Chứa Dấu Gạch Dưới (_)](#112-xác-thực-lỗi-trình-phân-tích-parser-crash-khi-định-danh-chứa-dấu-gạch-dưới-_)
    - [1.1.3. [Dự đoán] Lỗi Crash khi Định danh Chứa Dấu Phẩy Trên / Prime (')](#113-dự-đoán-lỗi-crash-khi-định-danh-chứa-dấu-phẩy-trên--prime-)
    - [1.1.4. [Dự đoán] Xung Đột Dấu Phẩy Trong Biểu Thức Hàm Số l3keys (Comma Collision)](#114-dự-đoán-xung-đột-dấu-phẩy-trong-biểu-thức-hàm-số-l3keys-comma-collision)
    - [1.1.5. [Xác thực] Bất Tương Thích Kiểu Dữ Liệu giữa \GeoPrint và TikZ Math Parser](#115-xác-thực-bất-tương-thích-kiểu-dữ-liệu-giữa-geoprint-và-tikz-math-parser)
  - [Nhóm 1.2: Quản lý Không Gian Tên, Phạm Vi & Bộ Nhớ Hệ Thống (Scoping & Resource Management)](#nhóm-12-quản-lý-không-gian-tên-phạm-vi--bộ-nhớ-hệ-thống-scoping--resource-management)
    - [1.2.1. [Dự đoán] Thiếu Cơ Chế Không Gian Tên & Cô Lập Phạm Vi (Namespace & Scoping Failure)](#121-dự-đoán-thiếu-cơ-chế-không-gian-tên--cô-lập-phạm-vi-namespace--scoping-failure)
    - [1.2.2. [Dự đoán] Rò Rỉ Bộ Nhớ & Tràn Bảng Băm Macro Khi Dựng Hình Nhiều Trang (Global Hash Bloat)](#122-dự-đoán-rò-rỉ-bộ-nhớ--tràn-bảng-băm-macro-khi-dựng-hình-nhiều-trang-global-hash-bloat)
  - [Nhóm 1.3: Ổn Định Số Học, Điểm Kỳ Dị & Căn Thức Đại Số (Numerical Stability & Exact Surds)](#nhóm-13-ổn-định-số-học-điểm-kỳ-dị--căn-thức-đại-số-numerical-stability--exact-surds)
    - [1.3.1. [Dự đoán] Xử Lý Suy Biến Số Học & Điểm Kỳ Dị (Degenerate Cases & Division-by-Zero)](#131-dự-đoán-xử-lý-suy-biến-số-học--điểm-kỳ-dị-degenerate-cases--division-by-zero)
    - [1.3.2. [Xác thực & Dự đoán] Thiếu Biểu Diễn Dạng Căn Thức Đại Số Chính Xác (Exact Surds Representation)](#132-xác-thực--dự-đoán-thiếu-biểu-diễn-dạng-căn-thức-đại-số-chính-xác-exact-surds-representation)
- [3. TRỤC II: HỆ THỐNG DỰNG HÌNH & HÌNH HỌC TÍNH TOÁN (Geometric Constructors & Topology Engine)](#3-trục-ii-hệ-thống-dựng-hình--hình-học-tính-toán-geometric-constructors--topology-engine)
  - [Nhóm 2.1: Cấu Trúc Tam Giác Cổ Điển & Hệ Thống Cevian (Triangle Foundations & Cevians)](#nhóm-21-cấu-trúc-tam-giác-cổ-điển--hệ-thống-cevian-triangle-foundations--cevians)
    - [2.1.1. [Mở rộng theo yêu cầu] Hệ Thống Chân 3 Đường Cao & Tam Giác Trực Phân (Orthic Triangle)](#211-mở-rộng-theo-yêu-cầu-hệ-thống-chân-3-đường-cao--tam-giác-trực-phân-orthic-triangle)
    - [2.1.2. [Mở rộng theo yêu cầu] Hệ Thống Chân 3 Đường Phân Giác Trong & Phân Giác Ngoài (Kèm Đường Thẳng Menelaus)](#212-mở-rộng-theo-yêu-cầu-hệ-thống-chân-3-đường-phân-giác-trong--phân-giác-ngoài-kèm-đường-thẳng-menelaus)
    - [2.1.3. [Mở rộng theo yêu cầu] Hệ Thống 3 Đường Tròn Bàng Tiếp & 6 Tiếp Điểm Cạnh](#213-mở-rộng-theo-yêu-cầu-hệ-thống-3-đường-tròn-bàng-tiếp--6-tiếp-điểm-cạnh)
    - [2.1.4. [Xác thực] Đường Tròn Ngoại Tiếp Qua 3 Điểm Tự Do (\GeoCircumcircle)](#214-xác-thực-đường-tròn-ngoại-tiếp-qua-3-điểm-tự-do-geocircumcircle)
    - [2.1.5. [Xác thực] Đường Tròn Nội Tiếp & 3 Tiếp Điểm Cạnh (\GeoIncircle)](#215-xác-thực-đường-tròn-nội-tiếp--3-tiếp-điểm-cạnh-geoincircle)
    - [2.1.6. [Dự đoán] Đường Tròn 9 Điểm Euler (\GeoNinePointCircle)](#216-dự-đoán-đường-tròn-9-điểm-euler-geoninepointcircle)
    - [2.1.7. [Dự đoán] Hệ Thống Chân 3 Đường Trung Tuyến & Tam Giác Trung Bình (Medial Triangle)](#217-dự-đoán-hệ-thống-chân-3-đường-trung-tuyến--tam-giác-trung-bình-medial-triangle)
    - [2.1.8. [Dự đoán] Hệ Thống 3 Đường Trung Trực & Tam Giác Phản Trung Bình (Anticomplementary Triangle)](#218-dự-đoán-hệ-thống-3-đường-trung-trực--tam-giác-phản-trung-bình-anticomplementary-triangle)
    - [2.1.9. [Dự đoán] Tam Giác Bàn Đạp Tổng Quát (Pedal Triangle) & Công Thức Diện Tích Euler](#219-dự-đoán-tam-giác-bàn-đạp-tổng-quát-pedal-triangle--công-thức-diện-tích-euler)
    - [2.1.10. [Dự đoán] Tam Giác Cevian Tổng Quát & Trục Ceva / Trục Tam Tuyến (Trilinear Polar)](#2110-dự-đoán-tam-giác-cevian-tổng-quát--trục-ceva--trục-tam-tuyến-trilinear-polar)
    - [2.1.11. [Dự đoán] Tam Giác Tiếp Xúc Nội Tiếp (Intouch) & Tiếp Xúc Bàng Tiếp (Extouch)](#2111-dự-đoán-tam-giác-tiếp-xúc-nội-tiếp-intouch--tiếp-xúc-bàng-tiếp-extouch)
    - [2.1.12. [Dự đoán] Đường Thẳng Euler & Trục Tứ Tâm Đồng Tuyến (H - N9 - G - O)](#2112-dự-đoán-đường-thẳng-euler--trục-tứ-tâm-đồng-tuyến-h---n9---g---o)
    - [2.1.13. [Dự đoán] Hệ Thống Điểm Brocard, Góc Brocard & Đường Tròn Brocard](#2113-dự-đoán-hệ-thống-điểm-brocard-góc-brocard--đường-tròn-brocard)
    - [2.1.14. [Dự đoán] Đường Chia Đôi Chu Vi (Splitters, Cleavers) & Đường Tròn Spieker](#2114-dự-đoán-đường-chia-đôi-chu-vi-splitters-cleavers--đường-tròn-spieker)
  - [Nhóm 2.2: Tương Giao Phi Tuyến, Cát Tuyến, Tiếp Tuyến & Conic (Nonlinear Intersections & Curves)](#nhóm-22-tương-giao-phi-tuyến-cát-tuyến-tiếp-tuyến--conic-nonlinear-intersections--curves)
    - [2.2.1. [Mở rộng theo yêu cầu] Dựng Cát Tuyến Bất Kỳ Từ Một Điểm Đến Đường Tròn (4 Biến Thể Toán Học)](#221-mở-rộng-theo-yêu-cầu-dựng-cát-tuyến-bất-kỳ-từ-một-điểm-đến-đường-tròn-4-biến-thể-toán-học)
    - [2.2.2. [Xác thực] Giao Điểm Cát Tuyến - Đường Tròn & Hai Đường Tròn Cắt Nhau](#222-xác-thực-giao-điểm-cát-tuyến---đường-tròn--hai-đường-tròn-cắt-nhau)
    - [2.2.3. [Xác thực & Dự đoán] Tiếp Tuyến Từ Một Điểm & 4 Tiếp Tuyến Chung của Hai Đường Tròn](#223-xác-thực--dự-đoán-tiếp-tuyến-từ-một-điểm--4-tiếp-tuyến-chung-của-hai-đường-tròn)
    - [2.2.4. [Dự đoán] Đường Conic Bậc Hai Tổng Quát Qua 5 Điểm (\GeoConicFivePoints)](#224-dự-đoán-đường-conic-bậc-hai-tổng-quát-qua-5-điểm-geoconicfivepoints)
    - [2.2.5. [Xác thực & Dự đoán] Tiếp Tuyến Tại Điểm & Dây Cung Tiếp Điểm (Chord of Contact Engine)](#225-xác-thực--dự-đoán-tiếp-tuyến-tại-điểm--dây-cung-tiếp-điểm-chord-of-contact-engine)
    - [2.2.6. [Dự đoán] Dây Cung Qua Điểm Cho Trước & Cấu Hình Định Lý Con Bướm (Butterfly Theorem)](#226-dự-đoán-dây-cung-qua-điểm-cho-trước--cấu-hình-định-lý-con-bướm-butterfly-theorem)
    - [2.2.7. [Dự đoán] Chùm Đường Tròn Đồng Trục (Pencils of Coaxial Circles: Cắt nhau, Tiếp xúc, Không giao)](#227-dự-đoán-chùm-đường-tròn-đồng-trục-pencils-of-coaxial-circles-cắt-nhau-tiếp-xúc-không-giao)
    - [2.2.8. [Dự đoán] Hệ Thống Đường Tròn Trực Giao (Orthogonal Circles) & Đường Tròn Trực Giao Chung](#228-dự-đoán-hệ-thống-đường-tròn-trực-giao-orthogonal-circles--đường-tròn-trực-giao-chung)
    - [2.2.9. [Dự đoán] Hệ Bộ Giải Bài Toán Tiếp Xúc Apollonius Tổng Quát (Apollonius Problem: CCC, PCC, LLC...)](#229-dự-đoán-hệ-bộ-giải-bài-toán-tiếp-xúc-apollonius-tổng-quát-apollonius-problem-ccc-pcc-llc)
    - [2.2.10. [Dự đoán] Dựng Conic Theo Tiêu Điểm, Đường Chuẩn & Tâm Sai (Focus-Directrix-Eccentricity)](#2210-dự-đoán-dựng-conic-theo-tiêu-điểm-đường-chuẩn--tâm-sai-focus-directrix-eccentricity)
    - [2.2.11. [Dự đoán] Tiếp Tuyến Của Đường Conic & Giao Điểm Đường Thẳng - Conic](#2211-dự-đoán-tiếp-tuyến-của-đường-conic--giao-điểm-đường-thẳng---conic)
    - [2.2.12. [Dự đoán] Cung Chứa Góc & Quỹ Tích Điểm Nhìn Đoạn Thẳng (Inscribed Angle Arc)](#2212-dự-đoán-cung-chứa-góc--quỹ-tích-điểm-nhìn-đoạn-thẳng-inscribed-angle-arc)
  - [Nhóm 2.3: Hình Học Olympic Nâng Cao & Các Đường - Điểm - Chùm Đặc Biệt (Advanced Olympic Geometry)](#nhóm-23-hình-học-olympic-nâng-cao--các-đường---điểm---chùm-đặc-biệt-advanced-olympic-geometry)
    - [2.3.1. [Dự đoán] Đối Trung & Điểm Lemoine K (\GeoSymmedian, \GeoLemoinePoint)](#231-dự-đoán-đối-trung--điểm-lemoine-k-geosymmedian-geolemoinepoint)
    - [2.3.2. [Dự đoán] Hệ Thống Đường Tròn Mixtilinear (Incircle & Excircle Mixtilinear)](#232-dự-đoán-hệ-thống-đường-tròn-mixtilinear-incircle--excircle-mixtilinear)
    - [2.3.3. [Dự đoán] Đường Tròn Apollonius & Chùm Đường Tròn Tucker / Taylor / Lemoine](#233-dự-đoán-đường-tròn-apollonius--chùm-đường-tròn-tucker--taylor--lemoine)
    - [2.3.4. [Dự đoán] Điểm Gergonne & Điểm Nagel (\GeoGergonnePoint, \GeoNagelPoint)](#234-dự-đoán-điểm-gergonne--điểm-nagel-geogergonnepoint-geonagelpoint)
    - [2.3.5. [Dự đoán] Điểm Miquel của Tứ Giác Toàn Phần & Tam Giác Nội Tiếp](#235-dự-đoán-điểm-miquel-của-tứ-giác-toàn-phần--tam-giác-nội-tiếp)
    - [2.3.6. [Dự đoán] Đường Thẳng Simson & Đường Thẳng Steiner](#236-dự-đoán-đường-thẳng-simson--đường-thẳng-steiner)
    - [2.3.7. [Dự đoán] Điểm Liên Hợp Đẳng Giác & Đẳng Cự (Isogonal & Isotomic Conjugate)](#237-dự-đoán-điểm-liên-hợp-đẳng-giác--đẳng-cự-isogonal--isotomic-conjugate)
    - [2.3.8. [Dự đoán] Điểm Fermat - Torricelli (F1, F2) & Tam Giác Đều Napoleon](#238-dự-đoán-điểm-fermat---torricelli-f1-f2--tam-giác-đều-napoleon)
    - [2.3.9. [Dự đoán] Cặp Điểm Isodynamic (S1, S2) & Giao Điểm 3 Đường Tròn Apollonius](#239-dự-đoán-cặp-điểm-isodynamic-s1-s2--giao-điểm-3-đường-tròn-apollonius)
    - [2.3.10. [Dự đoán] Điểm Kosnita (Ko) & Định Lý Đối Đẳng Giác Tâm 9 Điểm Euler](#2310-dự-đoán-điểm-kosnita-ko--định-lý-đối-đẳng-giác-tâm-9-điểm-euler)
    - [2.3.11. [Dự đoán] Điểm Schiffler (Sc) & Đồng Quy 4 Đường Thẳng Euler](#2311-dự-đoán-điểm-schiffler-sc--đồng-quy-4-đường-thẳng-euler)
    - [2.3.12. [Dự đoán] Tam Giác Tiếp Tuyến (Tangential Triangle) & Trục Lemoine (Lemoine Axis)](#2312-dự-đoán-tam-giác-tiếp-tuyến-tangential-triangle--trục-lemoine-lemoine-axis)
    - [2.3.13. [Dự đoán] Đường Thẳng Newton & Cấu Hình Tứ Giác Ngoại Tiếp Đường Tròn](#2313-dự-đoán-đường-thẳng-newton--cấu-hình-tứ-giác-ngoại-tiếp-đường-tròn)
    - [2.3.14. [Dự đoán] Định Lý Terquem & Vòng Tròn Cevian Phối Cảnh Đôi](#2314-dự-đoán-định-lý-terquem--vòng-tròn-cevian-phối-cảnh-đôi)
  - [Nhóm 2.4: Phép Biến Hình, Hình Học Xạ Ảnh & Nghịch Đảo (Transformations & Projective Geometry)](#nhóm-24-phép-biến-hình-hình-học-xạ-ảnh--nghịch-đảo-transformations--projective-geometry)
    - [2.4.1. [Dự đoán] Phép Nghịch Đảo Qua Đường Tròn (\GeoInversion)](#241-dự-đoán-phép-nghịch-đảo-qua-đường-tròn-geoinversion)
    - [2.4.2. [Dự đoán] Cực & Đường Đối Cực (Pole & Polar Engine)](#242-dự-đoán-cực--đường-đối-cực-pole--polar-engine)
    - [2.4.3. [Dự đoán] Hàng Điểm Điều Hòa & Chùm Đường Thẳng Điều Hòa](#243-dự-đoán-hàng-điểm-điều-hòa--chùm-đường-thẳng-điều-hòa)
    - [2.4.4. [Dự đoán] Phép Vị Tự Tâm I Tỉ Số k & Phép Quay Quanh Tâm O Góc phi](#244-dự-đoán-phép-vị-tự-tâm-i-tỉ-số-k--phép-quay-quanh-tâm-o-góc-phi)
    - [2.4.5. [Xác thực] Chiếu Vuông Góc, Đối Xứng Trục & Điểm Trên Tia Theo Khoảng Cách](#245-xác-thực-chiếu-vuông-góc-đối-xứng-trục--điểm-trên-tia-theo-khoảng-cách)
    - [2.4.6. [Dự đoán] Điểm Chia Đoạn Thẳng Theo Tỷ Số Đại Số k](#246-dự-đoán-điểm-chia-đoạn-thẳng-theo-tỷ-số-đại-số-k)
    - [2.4.7. [Dự đoán] Phép Đồng Dạng Thuận & Tâm Vị Tự Quay (Spiral Similarity Center)](#247-dự-đoán-phép-đồng-dạng-thuận--tâm-vị-tự-quay-spiral-similarity-center)
    - [2.4.8. [Dự đoán] Phép Tịnh Tiến Vector & Phép Đối Xứng Tâm (Translation & Point Reflection)](#248-dự-đoán-phép-tịnh-tiến-vector--phép-đối-xứng-tâm-translation--point-reflection)
    - [2.4.9. [Dự đoán] Hàng Điểm Điều Hòa Trên Đường Chéo Tứ Giác Toàn Phần & Tam Giác Cực Tự Đối](#249-dự-đoán-hàng-điểm-điều-hòa-trên-đường-chéo-tứ-giác-toàn-phần--tam-giác-cực-tự-đối)
    - [2.4.10. [Dự đoán] Định Lý Desargues & Trục Phối Cảnh Của Hai Tam Giác (Perspectrix & Homology)](#2410-dự-đoán-định-lý-desargues--trục-phối-cảnh-của-hai-tam-giác-perspectrix--homology)
    - [2.4.11. [Dự đoán] Định Lý Pappus & Định Lý Pascal (Lục Giác Nội Tiếp Conic / Đường Tròn)](#2411-dự-đoán-định-lý-pappus--định-lý-pascal-lục-giác-nội-tiếp-conic--đường-tròn)
    - [2.4.12. [Dự đoán] Tâm Vị Tự Trong / Ngoài Của Hai Đường Tròn & Định Lý Monge - D'Alembert](#2412-dự-đoán-tâm-vị-tự-trong--ngoài-của-hai-đường-tròn--định-lý-monge---dalembert)
    - [2.4.13. [Dự đoán] Biến Đổi Nghịch Đảo Đại Số Của Đường Tròn & Đường Thẳng (Inversive Mapping)](#2413-dự-đoán-biến-đổi-nghịch-đảo-đại-số-của-đường-tròn--đường-thẳng-inversive-mapping)
- [4. TRỤC III: ĐO ĐẠC ĐỊNH LƯỢNG, HỆ PHƯƠNG TÍCH & VỊ TỪ KIỂM CHỨNG (Metrics, Radical Engine & Logic Predicates)](#4-trục-iii-đo-đạc-định-lượng-hệ-phương-tích--vị-từ-kiểm-chứng-metrics-radical-engine--logic-predicates)
  - [Nhóm 3.1: Đo Đạc Hình Học Căn Bản & Diện Tích Đa Giác (Basic Metrics & Polygon Area)](#nhóm-31-đo-đạc-hình-học-căn-bản--diện-tích-đa-giác-basic-metrics--polygon-area)
    - [3.1.1. [Xác thực] Đo Đạc Khoảng Cách & Góc (\GeoDistance, \GeoAngle)](#311-xác-thực-đo-đạc-khoảng-cách--góc-geodistance-geoangle)
    - [3.1.2. [Xác thực] Diện Tích Đa Giác Bất Kỳ Theo Tọa Độ Gauss (\GeoPolygonArea)](#312-xác-thực-diện-tích-đa-giác-bất-kỳ-theo-tọa-độ-gauss-geopolygonarea)
  - [Nhóm 3.2: Hệ Phương Tích, Trục Đẳng Phương & Tâm Đẳng Phương (Radical System & Circle Power)](#nhóm-32-hệ-phương-tích-trục-đẳng-phương--tâm-đẳng-phương-radical-system--circle-power)
    - [3.2.1. [Dự đoán] Phương Tích Của Điểm Đối Với Đường Tròn & Độ Dài Tiếp Tuyến](#321-dự-đoán-phương-tích-của-điểm-đối-với-đường-tròn--độ-dài-tiếp-tuyến)
    - [3.2.2. [Dự đoán] Trục Đẳng Phương của 2 Đường Tròn & Tâm Đẳng Phương của 3 Đường Tròn](#322-dự-đoán-trục-đẳng-phương-của-2-đường-tròn--tâm-đẳng-phương-của-3-đường-tròn)
  - [Nhóm 3.3: Hệ Tọa Độ Chuyên Dụng Tỉ Cự & Tam Tuyến (Barycentric & Trilinear Coordinates)](#nhóm-33-hệ-tọa-độ-chuyên-dụng-tỉ-cự--tam-tuyến-barycentric--trilinear-coordinates)
    - [3.3.1. [Dự đoán] Bộ Chuyển Đổi Hai Chiều Descartes <-> Tỉ Cự & Tam Tuyến](#331-dự-đoán-bộ-chuyển-đổi-hai-chiều-descartes---tỉ-cự--tam-tuyến)
  - [Nhóm 3.4: Bộ Vị Từ Logic Kiểm Chứng Hình Học Đầy Đủ (Geometric Predicates Suite)](#nhóm-34-bộ-vị-từ-logic-kiểm-chứng-hình-học-đầy-đủ-geometric-predicates-suite)
    - [3.4.1. [Xác thực & Dự đoán] Vị Từ Tuyến Tính & Đồng Quy: Thẳng hàng, Đồng quy, Song song, Vuông góc](#341-xác-thực--dự-đoán-vị-từ-tuyến-tính--đồng-quy-thẳng-hàng-đồng-quy-song-song-vuông-góc)
    - [3.4.2. [Xác thực & Dự đoán] Vị Từ Phi Tuyến & Tiếp Xúc: Đồng viên, Tiếp xúc, Đồng dạng](#342-xác-thực--dự-đoán-vị-từ-phi-tuyến--tiếp-xúc-đồng-viên-tiếp-xúc-đồng-dạng)
  - [Nhóm 3.5: Khảo Sát Quỹ Tích & Tối Ưu Cực Trị (Locus & Optimization Engine)](#nhóm-35-khảo-sát-quỹ-tích--tối-ưu-cực-trị-locus--optimization-engine)
    - [3.5.1. [Xác thực & Dự đoán] Quét Tham Số Tối Ưu Cực Trị & Dò Tìm Quỹ Tích](#351-xác-thực--dự-đoán-quét-tham-số-tối-ưu-cực-trị--dò-tìm-quỹ-tích)
- [5. TRỤC IV: TẦNG KỸ THUẬT HIỂN THỊ TIKZ, KÝ HIỆU & BỐ CỤC ĐỒ HỌA (Rendering Pipeline & Visual Semantics)](#5-trục-iv-tầng-kỹ-thuật-hiển-thị-tikz-ký-hiệu--bố-cục-đồ-họa-rendering-pipeline--visual-semantics)
  - [Nhóm 4.1: Xử Lý Nhãn & Tránh Xung Đột Typography (Label Placement & Typography)](#nhóm-41-xử-lý-nhãn--tránh-xung-đột-typography-label-placement--typography)
    - [4.1.1. [Xác thực] Xung Đột Nhãn Điểm & Giải Thuật Lực Đẩy (Force-Directed Repulsion)](#411-xác-thực-xung-đột-nhãn-điểm--giải-thuật-lực-đẩy-force-directed-repulsion)
  - [Nhóm 4.2: Ký Hiệu Quy Chuẩn Hình Học Tự Động (Standard Geometric Annotations)](#nhóm-42-ký-hiệu-quy-chuẩn-hình-học-tự-động-standard-geometric-annotations)
    - [4.2.1. [Dự đoán] Ký Hiệu Góc Vuông Tự Động Xoay (\GeoMarkRightAngle)](#421-dự-đoán-ký-hiệu-góc-vuông-tự-động-xoay-geomarkrightangle)
    - [4.2.2. [Dự đoán] Ký Hiệu Đoạn Thẳng & Cung Góc Bằng Nhau (\GeoMarkEqualSegments, \GeoMarkEqualAngles)](#422-dự-đoán-ký-hiệu-đoạn-thẳng--cung-góc-bằng-nhau-geomarkequalsegments-geomarkequalangles)
  - [Nhóm 4.3: Hộp Bao Thích Ứng & Cắt Xén Tự Động (Adaptive Viewport & Auto-Clipping)](#nhóm-43-hộp-bao-thích-ứng--cắt-xén-tự-động-adaptive-viewport--auto-clipping)
    - [4.3.1. [Dự đoán] Khung Cắt Auto-Clip Chống Tràn Trang (\GeoAutoClip)](#431-dự-đoán-khung-cắt-auto-clip-chống-tràn-trang-geoautoclip)
  - [Nhóm 4.4: Phân Tầng Đồ Họa Z-Index & Chuẩn Hóa Chú Giải (Layering Pipeline & Presentation)](#nhóm-44-phân-tầng-đồ-họa-z-index--chuẩn-hóa-chú-giải-layering-pipeline--presentation)
    - [4.4.1. [Dự đoán] Pipeline 4 Lớp Đồ Họa Z-Index Chuẩn Hóa](#441-dự-đoán-pipeline-4-lớp-đồ-họa-z-index-chuẩn-hóa)
    - [4.4.2. [Xác thực] Chuẩn Hóa Hộp Chú Giải Độc Lập Phía Dưới Hình Vẽ (\GeoPrintLegend)](#442-xác-thực-chuẩn-hóa-hộp-chú-giải-độc-lập-phía-dưới-hình-vẽ-geoprintlegend)
- [6. BẢNG MA TRẬN TỔNG HỢP & PHÂN LOẠI ĐỒNG BỘ 36 HẠNG MỤC](#6-bảng-ma-trận-tổng-hợp--phân-loại-đồng-bộ-36-hạng-mục)
- [7. LỘ TRÌNH TÁI THIẾT KIẾN TRÚC TOÀN DIỆN FASTGEO V2.0 (4-TIER BLUEPRINT)](#7-lộ-trình-tái-thiết-kiến-trúc-toàn-diện-fastgeo-v20-4-tier-blueprint)

---

## 1. Giới thiệu & Phương Pháp Luận Tái Cấu Trúc Khoa Học

Trong quá trình thực thi 22 kịch bản hình học chuyên sâu (gồm các định lý cổ điển như Feuerbach, Simson/Steiner, Brocard, Descartes/Soddy và toàn bộ đề thi VMO từ 2026 đến 2009), thư viện `fastgeo.sty` đã bộc lộ nhiều điểm nghẽn nghiêm trọng. Để tài liệu đánh giá không chỉ dừng lại ở việc liệt kê rời rạc mà trở thành **Cẩm nang Tham chiếu Kỹ thuật Chuẩn hóa (Standard Reference Manual)** cho quá trình nâng cấp FastGeo v2.0, tài liệu này tái cấu trúc toàn bộ các khiếm khuyết theo **4 Trục Trọng tâm Đồng bộ**:

```
=====================================================================================
            MÔ HÌNH PHÂN HẠNG 4 TRỤC TRỌNG TÂM KIẾN TRÚC FASTGEO
=====================================================================================

  TRỤC I: HẠ TẦNG KỸ THUẬT, BỘ BIÊN DỊCH & BỘ NHỚ (Kernel & Parser Architecture)
  ├── Nhóm 1.1: Quản lý Token, Ký tự Đặc biệt & Phân tích Cú pháp (Token Sanitization)
  ├── Nhóm 1.2: Quản lý Không gian tên, Phạm vi & Tràn Bảng băm (Scoping & Memory)
  └── Nhóm 1.3: Ổn định Số học, Điểm kỳ dị & Dạng Căn thức Đại số (Numerical Stability)

  TRỤC II: HỆ THỐNG DỰNG HÌNH & HÌNH HỌC TÍNH TOÁN (Geometric Constructors Engine)
  ├── Nhóm 2.1: Cấu trúc Tam giác Cổ điển & Hệ thống Cevian (Triangle Foundations)
  ├── Nhóm 2.2: Tương giao Phi tuyến, Cát tuyến, Tiếp tuyến & Conic (Nonlinear Intersections)
  ├── Nhóm 2.3: Hình học Olympic Nâng cao & Các Điểm/Đường Đặc biệt (Advanced Olympic)
  └── Nhóm 2.4: Phép Biến hình, Hình học Xạ ảnh & Nghịch đảo (Transformations & Projective)

  TRỤC III: ĐO ĐẠC ĐỊNH LƯỢNG, HỆ PHƯƠNG TÍCH & VỊ TỪ KIỂM CHỨNG (Metrics & Predicates)
  ├── Nhóm 3.1: Đo đạc Hình học Căn bản & Diện tích Đa giác (Basic Metrics)
  ├── Nhóm 3.2: Hệ Phương tích, Trục Đẳng phương & Tâm Đẳng phương (Radical System)
  ├── Nhóm 3.3: Hệ Tọa độ Chuyên dụng Tỉ cự & Tam tuyến (Barycentric & Trilinear)
  ├── Nhóm 3.4: Bộ Vị từ Logic Kiểm chứng Hình học Đầy đủ (Geometric Predicates)
  └── Nhóm 3.5: Khảo sát Quỹ tích & Tối ưu Cực trị Tham số (Locus & Optimization)

  TRỤC IV: TẦNG KỸ THUẬT HIỂN THỊ TIKZ, KÝ HIỆU & TRỰC QUAN HÓA (Rendering Pipeline)
  ├── Nhóm 4.1: Bố trí Nhãn & Tránh Xung đột Typography (Label Placement Engine)
  ├── Nhóm 4.2: Ký hiệu Quy chuẩn Hình học Tự động (Geometric Annotations)
  ├── Nhóm 4.3: Hộp bao Thích ứng & Cắt xén Tự động (Adaptive Viewport & Auto-Clip)
  └── Nhóm 4.4: Phân tầng Đồ họa Z-Index & Chuẩn hóa Chú giải (Layering & Presentation)
=====================================================================================
```

### Quy Chuẩn Đánh Giá 4 Tiêu Chí Đồng Bộ (Unified 4-Field Template)
Mọi đề mục khiếm khuyết trong tài liệu đều được mô tả chặt chẽ theo cấu trúc 4 trường:
1. **(a) Hiện trạng & Cơ chế lỗi / Khoảng trống kỹ thuật (Deficiency & Root Cause):** Giải thích chi tiết bản chất macro `expl3`, cấu trúc dữ liệu hoặc lỗ hổng giải thuật.
2. **(b) Bối cảnh xuất hiện & Tác động thực tế (Impact & Failure Scenarios):** Nêu rõ các ví dụ VMO/chuyên đề đã xác nhận lỗi hoặc kịch bản đề thi Olympic sẽ gây sập biên dịch.
3. **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0 Đồng bộ (Unified API & Resolution):** Thiết kế API chuẩn hóa của FastGeo, cú pháp `key-value`, giải pháp xử lý kỹ thuật triệt để.
4. **(d) Trạng thái & Phân loại (Classification & Status):** Gắn nhãn chuẩn xác `[XÁC THỰC THỰC NGHIỆM]` (kèm danh sách mã ví dụ) hoặc `[DỰ ĐOÁN MỞ RỘNG]` (dựa trên giải tích số học).

---

## 2. TRỤC I: HẠ TẦNG KỸ THUẬT, BỘ BIÊN DỊCH & QUẢN TRỊ TRẠNG THÁI (Kernel, Parser & Memory Architecture)

### Nhóm 1.1: Quản lý Chuỗi Token, Ký tự Đặc biệt & Phân tích Cú pháp (Token Sanitization & Parser)

#### 1.1.1. [Xác thực] Lỗi Mở rộng Token (Token List Expansion Failure) trong \GeoSolve
* **(a) Hiện trạng & Cơ chế lỗi:** Khi người dùng thực thi các macro giải hình học cấp cao như `\GeoSolve{ type = line-line-intersect, lines = {L1, L2}, result = M }` hoặc `\GeoPoint{ type = intersection }`, tầng lõi `expl3` của FastGeo không thực hiện mở rộng danh sách token trước khi chuyển dữ liệu vào hàm giải hệ phương trình tuyến tính `\__fastgeo_solve_intersection:nn`. Do thiếu tiền xử lý bằng `\tl_replace_all:Nnn` và không dùng đúng đặc tả mở rộng đối số (`x` hoặc `e`), các biểu thức macro chứa tọa độ chưa được tính toán bị giữ nguyên dưới dạng chuỗi chưa mở rộng. Hậu quả là bộ giải Cramer không thể đọc được hệ số và tự động gán tọa độ điểm về điểm gốc an toàn $(0, 0)$.
* **(b) Bối cảnh xuất hiện & Tác động:** Lỗi xuất hiện xuyên suốt trong cả 22 ví dụ thực nghiệm (VMO 2026 $\to$ 2009, Feuerbach, Simson/Steiner). Khi người dùng cố gắng lấy giao điểm của hai đường thẳng được định nghĩa động từ các điểm giải tích, điểm giao luôn rơi về $(0, 0)$, làm sai lệch toàn bộ hình vẽ.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * Áp dụng bắt buộc bộ mở rộng triệt để `\cs_generate_variant:Nn \tl_replace_all:Nnn { Nne, Nnx }`.
  * Chuẩn hóa hàm giải giao điểm mở rộng:
    ```latex
    \GeoIntersectLines[method = cramer, expand = full]{ line1 = L1, line2 = L2, id = M }
    ```
  * Bổ sung cơ chế kiểm định lỗi: Nếu định thức $D = a_1 b_2 - a_2 b_1 = 0$, ném cảnh báo `fastgeo/parallel-lines` thay vì âm thầm trả về $(0, 0)$.
* **(d) Trạng thái:** `[XÁC THỰC THỰC NGHIỆM]` (Xác thực 100% qua 22 ví dụ).

#### 1.1.2. [Xác thực] Lỗi Trình Phân Tích (Parser Crash) khi Định danh Chứa Dấu Gạch Dưới (_)
* **(a) Hiện trạng & Cơ chế lỗi:** Trong toán học và TeX, dấu gạch dưới `_` là ký tự điều khiển chỉ số dưới (subscript). Khi người dùng đặt tên định danh điểm như `M_0`, `A_opt`, `w_DMN`, `c_O`, hàm bóc tách chuỗi định danh `\__fastgeo_split_id_field:n` chuyển trực tiếp chuỗi chứa ký tự `_` sang bộ đánh giá số thực dấu phẩy động `\fp_eval:n`. Trình biên dịch `expl3` lập tức dừng khẩn cấp với thông báo:
  ```
  ! LaTeX3 Error: Invalid operation abs(())
  ```
* **(b) Bối cảnh xuất hiện & Tác động:** Xuất hiện tại mọi ví dụ cần lập chỉ số trung điểm, tâm đường tròn, hoặc điểm đối xứng (như VMO 2026 tìm điểm cực trị $M_0$, VMO 2022 điểm tối ưu $A_{\text{opt}}$, VMO 2018 đường tròn $\omega_{DMN}$). Người dùng buộc phải đổi tên thủ công thành `M0`, `Aopt`, `wDMN`.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * Xây dựng tầng tiền xử lý làm sạch định danh (ID Sanitizer) chạy trước khi nạp vào bảng tra cứu:
    ```latex
    \cs_new_protected:Npn \__fastgeo_sanitize_id:N #1 {
      \tl_replace_all:Nnn #1 { _ } { __SUB__ }
    }
    ```
  * Tách biệt hoàn toàn giữa **ID nội bộ** (Internal Storage Key) và **Nhãn hiển thị** (Display Label):
    ```latex
    \GeoPoint{ id = M0, label = "$M_0$", pos = {2, 3} }
    ```
* **(d) Trạng thái:** `[XÁC THỰC THỰC NGHIỆM]` (Ghi nhận trực tiếp tại VMO 2026, 2022, 2018, 2015, 2014).

#### 1.1.3. [Dự đoán] Lỗi Crash khi Định danh Chứa Dấu Phẩy Trên / Prime (')
* **(a) Hiện trạng & Cơ chế lỗi:** Tương tự như ký tự gạch dưới, trong môi trường toán học TeX, dấu phẩy trên `'` (prime) tự động được kích hoạt thành toán tử `^{\prime}`. Khi người dùng khai báo `id = A'`, chuỗi token được mở rộng thành `A^{\prime}`. Khi hàm bóc tách ID chuyển chuỗi này vào `\fp_eval:n`, `\prime` là một lệnh không thể chuyển đổi thành số thực, dẫn đến crash:
  ```
  ! LaTeX3 Error: Invalid token '\prime' in floating point expression.
  ```
* **(b) Bối cảnh xuất hiện & Tác động:** Đây là lỗi chí mạng trong hình học Olympic vì quy ước chuẩn quốc tế luôn gọi ảnh đối xứng, chân đường vuông góc hoặc điểm đối đường kính là $A', B', C', H', M'$. Nếu không khắc phục, người dùng không thể viết code tự nhiên theo đề bài.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * Bổ sung quy tắc khử `'` trong bộ làm sạch ID Sanitizer: chuyển đổi `'` thành token an toàn `__PRIME__`:
    ```latex
    \tl_replace_all:Nnn #1 { ' } { __PRIME__ }
    ```
  * Cho phép cú pháp khai báo tự động sinh nhãn có dấu phẩy:
    ```latex
    \GeoReflectPoint{ point = A, center = O, id = A', auto-label } % Nhãn tự động là "$A'$"
    ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]` (Cùng kiểu nguyên nhân hệ thống với lỗi `_`).

#### 1.1.4. [Dự đoán] Xung Đột Dấu Phẩy Trong Biểu Thức Hàm Số l3keys (Comma Collision)
* **(a) Hiện trạng & Cơ chế lỗi:** Trình phân tích cú pháp của `expl3` dựa trên gói `l3keys` sử dụng dấu phẩy `,` làm ký tự phân tách mặc định giữa các cặp `key = value`. Khi người dùng muốn nhập một tọa độ giải tích có chứa hàm 2 biến hoặc biểu thức số học phức tạp, ví dụ:
  ```latex
  \GeoPoint{ id = P, pos = {max(2.5, 3.8), min(1.2, 4.0)} }
  ```
  hoặc khai báo danh sách điểm lồng nhau:
  ```latex
  \GeoCircle{ id = c1, through = {point(1, 2), point(3, 4), point(5, 6)} }
  ```
  Trình bóc tách `l3keys` hiểu nhầm dấu phẩy bên trong hàm `max(2.5, 3.8)` là dấu kết thúc của khóa `pos`, làm đứt đoạn câu lệnh và phát sinh lỗi:
  ```
  ! LaTeX3 Error: The key '3.8)' is unknown and is being ignored.
  ```
* **(b) Bối cảnh xuất hiện & Tác động:** Xuất hiện khi người dùng muốn dựng hình tham số hoặc tính toán tọa độ biên trong các bài toán cực trị/hình học động.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * Triển khai bộ phân tích lồng sâu hai bước (Two-Stage Nested Key Parser).
  * Chuẩn hóa quy tắc bảo vệ ngoặc nhọn bắt buộc đối với mọi biểu thức chứa hàm hai biến:
    ```latex
    \GeoPoint{ id = P, x = {max(2.5, 3.8)}, y = {min(1.2, 4.0)} }
    ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]` (Khuyết tật cấu trúc kinh điển của hệ thống `l3keys`).

#### 1.1.5. [Xác thực] Bất Tương Thích Kiểu Dữ Liệu giữa \GeoPrint và TikZ Math Parser
* **(a) Hiện trạng & Cơ chế lỗi:** Macro `\GeoPrint` được thiết kế để in giá trị số ra văn bản (Text Mode Typography) với các định dạng như làm tròn số thập phân, thêm ký hiệu đơn vị hoặc bọc định dạng bảng. Khi người dùng cố gắng tái sử dụng giá trị này trong môi trường vẽ TikZ, ví dụ:
  ```latex
  \draw (0, 0) circle (\GeoPrint[format = dec]{cO.r});
  ```
  TikZ Math Parser sập hoàn toàn vì `\GeoPrint` không phải là một macro có thể mở rộng (unexpandable macro), nó chèn các lệnh hộp chữ nhật và font chữ vào luồng tính toán số thực của TikZ.
* **(b) Bối cảnh xuất hiện & Tác động:** Xuất hiện tại 100% các ví dụ khi vẽ đường tròn có bán kính tính toán từ `fastgeo` hoặc vẽ góc nghiêng của tiếp tuyến. Lập trình viên buộc phải lặp lại việc tính bán kính hai lần bằng lệnh `\pgfmathsetmacro`.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * Tách biệt rõ ràng 2 tầng chức năng:
    1. **Tầng In Ấn Văn Bản (Typographic Text Mode):** Sử dụng `\GeoPrint[options]{object.field}`.
    2. **Tầng Mở Rộng Số Thực Thuần Túy (Fully Expandable Math Engine):** Cung cấp macro `\GeoVal{object.field}` có khả năng mở rộng thuần túy (expandable token) tương thích 100% với `\fp_eval:n`, PGFMath và TikZ:
       ```latex
       \draw (0, 0) circle (\GeoVal{cO.r});
       \fill[blue!20] (\GeoVal{A.x}, \GeoVal{A.y}) circle (2pt);
       ```
* **(d) Trạng thái:** `[XÁC THỰC THỰC NGHIỆM]` (Ghi nhận tại toàn bộ 22 ví dụ).

---

### Nhóm 1.2: Quản lý Không Gian Tên, Phạm Vi & Bộ Nhớ Hệ Thống (Scoping & Resource Management)

#### 1.2.1. [Dự đoán] Thiếu Cơ Chế Không Gian Tên & Cô Lập Phạm Vi (Namespace & Scoping Failure)
* **(a) Hiện trạng & Cơ chế lỗi:** Hiện tại, FastGeo lưu trữ tọa độ và thuộc tính của các đối tượng hình học vào một danh sách thuộc tính toàn cục duy nhất `\g__fastgeo_points_prop`. Mọi định danh điểm như `A`, `B`, `C` đều là biến toàn cục (global variables). Khi tài liệu chứa nhiều bài toán hình học liên tiếp, các định danh của bài toán sau sẽ ghi đè không thể phục hồi lên dữ liệu của bài toán trước.
* **(b) Bối cảnh xuất hiện & Tác động:** Khi soạn thảo đề thi có 2-3 câu hình học (ví dụ: Đề thi VMO Ngày 1 có Bài 2 hình học, Ngày 2 có Bài 6 hình học), hoặc tài liệu kỷ yếu tuyển tập 20 năm VMO. Điểm $A$ của Bài 2015 sẽ làm biến dạng điểm $A$ của Bài 2014 nếu người dùng muốn đối chiếu dữ liệu.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * Thiết lập môi trường cô lập phạm vi `GeoScope` hoạt động tương tự như môi trường nhóm trong TeX:
    ```latex
    \begin{GeoScope}[name = VMO2014]
      \GeoPoint{ id = A, pos = {0, 0} }
      ...
    \end{GeoScope}
    ```
  * Cung cấp lệnh dọn sạch bộ nhớ toàn cục giữa các câu hỏi: `\GeoClearWorkspace`.
  * Hỗ trợ truy xuất chéo không gian tên an toàn: `\GeoVal{VMO2014::A.x}`.
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]` (Khuyết tật kiến trúc về quản trị trạng thái trong tài liệu lớn).

#### 1.2.2. [Dự đoán] Rò Rỉ Bộ Nhớ & Tràn Bảng Băm Macro Khi Dựng Hình Nhiều Trang (Global Hash Bloat)
* **(a) Hiện trạng & Cơ chế lỗi:** Mỗi khi một điểm phụ, đường tròn phụ hoặc phép chiếu được sinh ra, FastGeo tạo động hàng loạt biến macro dạng `\g__fastgeo_point_#1_x_tl`. Vì không có cơ chế thu hồi bộ nhớ (garbage collection), bảng băm điều khiển của TeX (Control Sequence Hash Pool) bị phình to liên tục.
* **(b) Bối cảnh xuất hiện & Tác động:** Khi biên dịch một cuốn sách hoặc tài liệu tổng hợp chuyên đề hình học có hơn 50 cấu hình phức tạp, trình biên dịch TeXLive sẽ bị sập giữa chừng với thông báo:
  ```
  ! TeX capacity exceeded, sorry [hash size = 500000].
  ```
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * Chuyển đổi cấu trúc lưu trữ từ việc tạo macro rời rạc sang lưu trữ trong cấu trúc dữ liệu dạng mảng băm gọn nhẹ `\prop_gput:Nnn`.
  * Bổ sung cờ dọn dẹp các điểm trung gian tính toán:
    ```latex
    \GeoPoint[temp = true]{ id = auxMid, ... } % Tự động hủy sau khi hoàn thành khối lệnh
    ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]` (Nguy cơ hệ thống khi triển khai quy mô lớn).

---

### Nhóm 1.3: Ổn Định Số Học, Điểm Kỳ Dị & Căn Thức Đại Số (Numerical Stability & Exact Surds)

#### 1.3.1. [Dự đoán] Xử Lý Suy Biến Số Học & Điểm Kỳ Dị (Degenerate Cases & Division-by-Zero)
* **(a) Hiện trạng & Cơ chế lỗi:** Trong quá trình dựng hình động hoặc tìm quỹ tích, một cấu hình có thể chuyển dịch vào trạng thái suy biến: hai đường thẳng tiến về song song ($D \to 0$), ba điểm tiến về thẳng hàng khi tính tâm ngoại tiếp, hoặc bán kính đường tròn nội tiếp triệt tiêu về $0$. Hiện tại, tầng tính toán đại số không có lớp màng bảo vệ ngưỡng sai số (Guard Check), dẫn đến việc bộ vi xử lý Expl3 thực hiện phép chia cho $0$ và ném lỗi dừng khẩn cấp:
  ```
  ! LaTeX3 Error: Division by zero in expression.
  ```
* **(b) Bối cảnh xuất hiện & Tác động:** Rất phổ biến khi khảo sát các bài toán quỹ tích có chứa tham số chuyển động hoặc khi người dùng vô tình nhập các trường hợp biên của hình học.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * Thiết lập ngưỡng phân giải số thực $\epsilon = 1.0 \times 10^{-7}$.
  * Cơ chế suy biến mềm (Graceful Degradation): Khi $|D| < \epsilon$, macro tự động gán cờ trạng thái `is_degenerate = true`, trả về điểm ở vô cực hoặc kích hoạt fallback do người dùng chỉ định:
    ```latex
    \GeoIntersectLines[
      on-parallel = { \MessageBreak Cảnh báo: Hai đường thẳng song song! },
      fallback = infinity
    ]{ line1 = d1, line2 = d2, id = M }
    ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]` (Lỗ hổng xử lý số học biên).

#### 1.3.2. [Xác thực & Dự đoán] Thiếu Biểu Diễn Dạng Căn Thức Đại Số Chính Xác (Exact Surds Representation)
* **(a) Hiện trạng & Cơ chế lỗi:** Mọi phép tính trong FastGeo hiện nay đều bị ép kiểu sang số thực dấu phẩy động dạng thập phân xấp xỉ (`2.828427`, `1.732050`). Thư viện hoàn toàn thiếu một engine đại số biểu tượng (Symbolic / Surd Engine) để lưu trữ và hiển thị kết quả dưới dạng đại số chính xác như $\sqrt{2}$, $\frac{a\sqrt{3}}{2}$, $2\sqrt{5}-1$.
* **(b) Bối cảnh xuất hiện & Tác động:** Xuất hiện tại toàn bộ các bài toán thi học sinh giỏi quốc gia yêu cầu tính giá trị cực trị hoặc độ dài chính xác (như VMO 2026 yêu cầu giá trị nhỏ nhất, VMO 2012 tính độ dài đoạn thẳng). Bản in bài toán bị mất tính thẩm mỹ sư phạm khi chỉ hiển thị các chuỗi số thập phân vô tỉ kéo dài.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * Tích hợp bộ nhận dạng số học bán biểu tượng (Semi-Symbolic Surd Recognizer):
    ```latex
    \GeoDistance[exact = true]{ point1 = A, point2 = B, id = distAB }
    \GeoPrint[format = surd]{ distAB } % Tự động in: 2\sqrt{2} thay vì 2.8284
    ```
* **(d) Trạng thái:** `[XÁC THỰC THỰC NGHIỆM & DỰ ĐOÁN MỞ RỘNG]` (Xác thực tại VMO 2026, 2022, 2012).

---

## 3. TRỤC II: HỆ THỐNG DỰNG HÌNH & HÌNH HỌC TÍNH TOÁN (Geometric Constructors & Topology Engine)

```
+-----------------------------------------------------------------------------------+
|            HỆ THỐNG DỰNG HÌNH FASTGEO: PHÂN HẠNG 4 NHÓM TOÁN HỌC ĐỒNG BỘ           |
+------------------------------------+----------------------------------------------+
| Nhóm Chức Năng Toán Học            | Danh Mục Đối Tượng & Macro Chuẩn Hóa         |
+------------------------------------+----------------------------------------------+
| Nhóm 2.1: Tam Giác & Hệ Thống     | - Chân 3 đường cao & Tam giác trực phân      |
|           Cevian Cổ Điển           | - Chân 3 phân giác trong & 3 phân giác ngoài |
|                                    | - 3 Đường tròn bàng tiếp & 6 tiếp điểm cạnh  |
|                                    | - Đường tròn ngoại tiếp qua 3 điểm tự do     |
|                                    | - Đường tròn nội tiếp & 3 tiếp điểm cạnh     |
|                                    | - Đường tròn 9 điểm Euler                    |
|                                    | - Chân trung tuyến & Tam giác trung bình     |
|                                    | - 3 Trung trực & Tam giác phản trung bình    |
|                                    | - Tam giác bàn đạp (Pedal Triangle) & Euler  |
|                                    | - Tam giác Cevian & Trục Ceva / Trilinear    |
|                                    | - Tam giác Intouch & Tam giác Extouch        |
|                                    | - Đường thẳng Euler: Trục tứ tâm H-N9-G-O    |
|                                    | - Điểm, góc và đường tròn Brocard            |
|                                    | - Splitters, Cleavers & Đường tròn Spieker   |
+------------------------------------+----------------------------------------------+
| Nhóm 2.2: Tương Giao Phi Tuyến,   | - Dựng Cát tuyến bất kỳ từ điểm đến đường tròn|
|           Tiếp Tuyến & Conic       | - Giao điểm Cát tuyến - Đường tròn           |
|                                    | - Giao điểm Hai đường tròn cắt nhau          |
|                                    | - Tiếp tuyến từ điểm & 4 Tiếp tuyến chung    |
|                                    | - Tiếp tuyến tại điểm & Dây cung tiếp điểm   |
|                                    | - Dây cung qua điểm & Định lý con bướm       |
|                                    | - Chùm đường tròn đồng trục (3 loại chùm)    |
|                                    | - Đường tròn trực giao & Trực giao chung     |
|                                    | - Bộ giải tiếp xúc Apollonius (CCC, PCC...)  |
|                                    | - Conic qua 5 điểm & Tiêu điểm/Đường chuẩn   |
|                                    | - Tiếp tuyến conic & Giao đường thẳng-conic  |
|                                    | - Cung chứa góc nhìn đoạn thẳng alpha        |
+------------------------------------+----------------------------------------------+
| Nhóm 2.3: Hình Học Olympic        | - Đối trung & Điểm Lemoine (K)               |
|           Nâng Cao                 | - 3 Đường tròn Mixtilinear (nội / bàng)      |
|                                    | - Đường tròn Apollonius tỉ số k              |
|                                    | - Chùm đường tròn Tucker, Taylor, Lemoine    |
|                                    | - Điểm Gergonne & Điểm Nagel                 |
|                                    | - Điểm Miquel của tứ giác toàn phần          |
|                                    | - Đường thẳng Simson & Steiner               |
|                                    | - Liên hợp đẳng giác & đẳng cự               |
|                                    | - Điểm Fermat-Torricelli & Tam giác Napoleon |
|                                    | - Cặp điểm Isodynamic S1, S2 (tâm Apollonius)|
|                                    | - Điểm Kosnita Ko (liên hợp đẳng giác N9)    |
|                                    | - Điểm Schiffler Sc (đồng quy 4 đường Euler) |
|                                    | - Tam giác tiếp tuyến & Trục Lemoine         |
|                                    | - Đường thẳng Newton tứ giác ngoại tiếp      |
|                                    | - Định lý Terquem: Vòng tròn cevian kép      |
+------------------------------------+----------------------------------------------+
| Nhóm 2.4: Biến Hình, Xạ Ảnh       | - Phép nghịch đảo qua đường tròn             |
|           & Nghịch Đảo             | - Cực & Đường đối cực (Pole / Polar)         |
|                                    | - Hàng điểm điều hòa & Chùm điều hòa         |
|                                    | - Phép vị tự tâm I tỉ số k                   |
|                                    | - Phép quay quanh tâm O góc phi              |
|                                    | - Chiếu vuông góc, đối xứng trục, chia tỉ số |
|                                    | - Đồng dạng thuận & Tâm vị tự quay (Spiral)  |
|                                    | - Tịnh tiến vector & Đối xứng qua tâm        |
|                                    | - Điều hòa tứ giác toàn phần & Tam giác cực  |
|                                    | - Định lý Desargues: Tâm & Trục phối cảnh    |
|                                    | - Định lý Pappus & Định lý Pascal            |
|                                    | - Tâm vị tự trong/ngoài & Monge-D'Alembert   |
|                                    | - Bản đồ nghịch đảo giải tích đường tròn     |
+------------------------------------+----------------------------------------------+
```

---

### Nhóm 2.1: Cấu Trúc Tam Giác Cổ Điển & Hệ Thống Cevian (Triangle Foundations & Cevians)

#### 2.1.1. [Mở rộng theo yêu cầu] Hệ Thống Chân 3 Đường Cao & Tam Giác Trực Phân (Orthic Triangle)
* **(a) Hiện trạng & Cơ chế lỗi:** Trong mọi bài toán tam giác, chân các đường vuông góc ($H_A, H_B, H_C$) từ các đỉnh xuống các cạnh đối diện là các nút mạng khởi nguồn để thiết lập các tứ giác nội tiếp kinh điển ($B H_C H_B C, A H_B H H_C$). Hiện tại, FastGeo buộc người dùng phải gọi thủ công 3 lần phép chiếu vuông góc và tự đặt tên biến, không có cấu trúc dữ liệu đại diện cho tam giác trực phân.
* **(b) Bối cảnh xuất hiện & Tác động:** Xuất hiện tại VMO 2024, 2020, 2017, 2016, 2013, 2012. Việc thiếu macro cevian đường cao làm phình to mã nguồn và gây nhầm lẫn tọa độ khi gọi các tính chất đối xứng trực tâm.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * Dựng đồng thời tọa độ của 3 chân đường cao bằng công thức vector hình chiếu:
    $$\vec{H_A} = \vec{B} + \left(\frac{(\vec{A} - \vec{B}) \cdot (\vec{C} - \vec{B})}{|\vec{C} - \vec{B}|^2}\right)(\vec{C} - \vec{B})$$
  * Tự động khởi tạo đối tượng **Tam giác Trực phân (Orthic Triangle)**: Trực tâm $H$ của $\triangle ABC$ là tâm đường tròn nội tiếp của $\triangle H_A H_B H_C$ (khi $\triangle ABC$ nhọn).
  * Cú pháp chuẩn hóa:
    ```latex
    \GeoAltitudesFeet{ triangle = ABC, idA = Ha, idB = Hb, idC = Hc }
    \GeoOrthicTriangle{ triangle = ABC, id = triOrthic, incircle = cOrthicIn }
    ```
* **(d) Trạng thái:** `[MỞ RỘNG THEO YÊU CẦU TRỰC TIẾP]`.

#### 2.1.2. [Mở rộng theo yêu cầu] Hệ Thống Chân 3 Đường Phân Giác Trong & Phân Giác Ngoài (Kèm Đường Thẳng Menelaus)
* **(a) Hiện trạng & Cơ chế lỗi:** Phân giác trong và phân giác ngoài là các đối tượng cơ bản nhất của hình học phẳng sơ cấp. `fastgeo.sty` hiện tại chỉ có thể tính đường phân giác dưới dạng đường thẳng không xác định điểm mút, hoàn toàn không có hàm tính trực tiếp tọa độ của chân phân giác trong ($D_A, D_B, D_C$) và chân phân giác ngoài ($E_A, E_B, E_C$) trên các cạnh.
* **(b) Bối cảnh xuất hiện & Tác động:** Xuất hiện trong các bài toán về tỉ số đoạn thẳng, hàng điểm điều hòa và định lý Menelaus (như VMO 2025, 2019, 2010). Người dùng phải tự giải hệ phương trình giao điểm đường thẳng vô cùng phức tạp.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * **Chân 3 phân giác trong ($D_A, D_B, D_C$):** Sử dụng hệ tọa độ tỉ cự theo độ dài 3 cạnh $a, b, c$:
    $$\vec{D_A} = \frac{b\vec{C} + c\vec{B}}{b + c}, \quad \vec{D_B} = \frac{c\vec{A} + a\vec{C}}{c + a}, \quad \vec{D_C} = \frac{a\vec{B} + b\vec{A}}{a + b}$$
    Ba đoạn thẳng $AD_A, BD_B, CD_C$ đồng quy tại tâm đường tròn nội tiếp $I$.
  * **Chân 3 phân giác ngoài ($E_A, E_B, E_C$):** Được xác định khi tam giác không cân ($b \neq c$):
    $$\vec{E_A} = \frac{b\vec{C} - c\vec{B}}{b - c}, \quad \vec{E_B} = \frac{c\vec{A} - a\vec{C}}{c - a}, \quad \vec{E_C} = \frac{a\vec{B} - b\vec{A}}{a - b}$$
  * **Tính chất điều hòa & Đường thẳng Menelaus:**
    * Bốn điểm $(B, C; D_A, E_A)$ tạo thành một **Hàng điểm điều hòa**: $(B, C; D_A, E_A) = -1$.
    * Theo định lý Menelaus: **Ba chân đường phân giác ngoài $E_A, E_B, E_C$ luôn luôn thẳng hàng** trên một đường thẳng gọi là *Outer Bisector Axis*.
  * Cú pháp chuẩn hóa:
    ```latex
    \GeoInBisectorsFeet{ triangle = ABC, idA = Da, idB = Db, idC = Dc }
    \GeoExBisectorsFeet{ triangle = ABC, idA = Ea, idB = Eb, idC = Ec }
    \GeoExBisectorLine{ triangle = ABC, id = lineOuterBisector } % Dựng đường thẳng chứa cả Ea, Eb, Ec
    ```
* **(d) Trạng thái:** `[MỞ RỘNG THEO YÊU CẦU TRỰC TIẾP]`.

#### 2.1.3. [Mở rộng theo yêu cầu] Hệ Thống 3 Đường Tròn Bàng Tiếp & 6 Tiếp Điểm Cạnh
* **(a) Hiện trạng & Cơ chế lỗi:** Tam giác có 3 đường tròn bàng tiếp ứng với 3 góc $A, B, C$. Hiện tại, `fastgeo.sty` hoàn toàn không hỗ trợ đường tròn bàng tiếp; nếu muốn vẽ, người dùng phải tự tính giao điểm của hai phân giác ngoài, tự tính khoảng cách đến cạnh để tìm bán kính và tự tìm 6 tiếp điểm.
* **(b) Bối cảnh xuất hiện & Tác động:** Đây là cấu hình trọng tâm trong định lý Feuerbach mở rộng (đường tròn 9 điểm tiếp xúc ngoài với 3 đường tròn bàng tiếp), các bài toán VMO 2014, VMO 2009 và các bài toán chứng minh hệ thức diện tích, đẳng thức độ dài tiếp tuyến.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * **Tâm & Bán kính 3 Đường tròn Bàng tiếp ($I_A, I_B, I_C$ và $r_a, r_b, r_c$):**
    $$\vec{I_A} = \frac{-a\vec{A} + b\vec{B} + c\vec{C}}{-a + b + c}, \quad r_a = \frac{S}{s - a} = \sqrt{\frac{s(s - b)(s - c)}{s - a}}$$
    Tam giác $\triangle I_A I_B I_C$ là **Tam giác bàng tiếp (Excentral Triangle)**. Tâm nội tiếp $I$ chính là trực tâm của $\triangle I_A I_B I_C$, và $\triangle ABC$ là tam giác trực phân của nó.
  * **Hệ thống 6 Tiếp điểm trên Cạnh và Cạnh kéo dài:**
    * Tiếp điểm của $(I_A)$ trên đường thẳng $BC$ là $X_A$, trên tia kéo dài $AB$ là $Y_A$, trên tia kéo dài $AC$ là $Z_A$.
    * Độ dài đại số kinh điển:
      $$AY_A = AZ_A = s, \quad BX_A = BY_A = s - c, \quad CX_A = CZ_A = s - b$$
    * Điểm $X_A$ và tiếp điểm đường tròn nội tiếp $D_A$ đối xứng nhau qua trung điểm $M_A$ của $BC$:
      $$M_A X_A = M_A D_A = \frac{|b - c|}{2}$$
  * **Đồng quy tại Điểm Nagel ($N_a$):** Ba đoạn thẳng nối đỉnh với tiếp điểm bàng tiếp trên cạnh đối diện $AX_A, BY_B, CZ_C$ đồng quy tại điểm Nagel $N_a$.
  * Cú pháp chuẩn hóa:
    ```latex
    \GeoExcircles{ triangle = ABC, idA = excA, idB = excB, idC = excC }
    \GeoExcircleTouchPoints{ triangle = ABC,
      on-BC = {Xa, Xb, Xc},
      on-CA = {Ya, Yb, Yc},
      on-AB = {Za, Zb, Zc}
    }
    ```
* **(d) Trạng thái:** `[MỞ RỘNG THEO YÊU CẦU TRỰC TIẾP]`.

#### 2.1.4. [Xác thực] Đường Tròn Ngoại Tiếp Qua 3 Điểm Tự Do (\GeoCircumcircle)
* **(a) Hiện trạng & Cơ chế lỗi:** `fastgeo.sty` chỉ cho phép sinh đường tròn ngoại tiếp thông qua macro phụ thuộc tam giác `\GeoTriangleCircumcircle{ triangle = ABC }`. Khi có 3 điểm tự do $P, Q, R$ (ví dụ: giao điểm của các cát tuyến), người dùng không thể tạo trực tiếp đường tròn qua 3 điểm mà buộc phải tạo một tam giác trung gian giả lập `\GeoTriangle{ points = {P, Q, R} }`.
* **(b) Bối cảnh xuất hiện & Tác động:** Gặp ở mọi bài toán dựng đường tròn Miquel, đường tròn qua 3 giao điểm cát tuyến (VMO 2023, 2018, 2014, 2011).
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * Giải trực tiếp định thức ma trận bậc 3 tìm tâm $O(x, y)$ và bán kính $R$:
    ```latex
    \GeoCircumcircle{ points = {P, Q, R}, id = cPQR, center = O_pqr, radius = R_pqr }
    ```
* **(d) Trạng thái:** `[XÁC THỰC THỰC NGHIỆM]` (VMO 2023, 2018, 2014, 2011).

#### 2.1.5. [Xác thực] Đường Tròn Nội Tiếp & 3 Tiếp Điểm Cạnh (\GeoIncircle)
* **(a) Hiện trạng & Cơ chế lỗi:** Lệnh `\GeoIncircle` của FastGeo hiện tại chỉ tính tọa độ tâm $I$ và bán kính $r$, nhưng hoàn toàn không tự động trích xuất tọa độ 3 tiếp điểm $D, E, F$ trên 3 cạnh $BC, CA, AB$.
* **(b) Bối cảnh xuất hiện & Tác động:** Xuất hiện tại VMO 2025, 2021, 2019, 2015 và bài toán Feuerbach. Người dùng phải tự gọi 3 lệnh hình chiếu vuông góc `\GeoProjection` từ tâm $I$ xuống 3 cạnh.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * Tự động sinh đồng thời tâm, bán kính và 3 tiếp điểm:
    ```latex
    \GeoIncircle{ triangle = ABC, id = cIn, center = I, radius = rIn, touch-points = {D, E, F} }
    ```
* **(d) Trạng thái:** `[XÁC THỰC THỰC NGHIỆM]` (VMO 2025, 2021, 2019, 2015, Feuerbach).

#### 2.1.6. [Dự đoán] Đường Tròn 9 Điểm Euler (\GeoNinePointCircle)
* **(a) Hiện trạng & Cơ chế lỗi:** Đường tròn Euler đi qua 9 điểm đặc biệt của tam giác: 3 trung điểm cạnh, 3 chân đường cao, và 3 trung điểm đoạn nối trực tâm tới các đỉnh. Hiện tại chưa có macro hỗ trợ.
* **(b) Bối cảnh xuất hiện & Tác động:** Trọng tâm trong chuyên đề Định lý Feuerbach và các bài toán đối xứng trực tâm VMO.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * Tâm $N_9$ là trung điểm của đoạn nối tâm ngoại tiếp $O$ và trực tâm $H$; bán kính $R_9 = R/2$:
    ```latex
    \GeoNinePointCircle{ triangle = ABC, id = cEuler, center = N9, radius = rEuler, points = {M_a, M_b, M_c, H_a, H_b, H_c, K_a, K_b, K_c} }
    ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.1.7. [Dự đoán] Hệ Thống Chân 3 Đường Trung Tuyến & Tam Giác Trung Bình (Medial Triangle)
* **(a) Hiện trạng & Cơ chế lỗi:** Ba đường trung tuyến nối 3 đỉnh tới 3 trung điểm cạnh đối diện $M_A, M_B, M_C$ đồng quy tại Trọng tâm $G$. Hiện tại, FastGeo buộc người dùng phải gọi 3 lần lệnh `\GeoMidpoint` và tự dựng từng đường thẳng nối đỉnh. Thư viện hoàn toàn thiếu cấu trúc dữ liệu nguyên thủy cho **Tam giác Trung bình (Medial Triangle $\triangle M_A M_B M_C$)**.
* **(b) Bối cảnh xuất hiện & Tác động:**
  * Trọng tâm $G$ là tâm vị tự biến $\triangle ABC$ thành tam giác trung bình $\triangle M_A M_B M_C$ theo tỉ số vị tự $k = -\frac{1}{2}$:
    $\mathcal{H}\left(G, -\frac{1}{2}\right): \triangle ABC \mapsto \triangle M_A M_B M_C$
  * Đường tròn ngoại tiếp tam giác trung bình chính là **Đường tròn 9 điểm Euler** của tam giác gốc!
  * Diện tích tam giác trung bình luôn bằng một phần tư diện tích tam giác gốc: $S_{\text{medial}} = \frac{1}{4} S_{ABC}$.
  * Xuất hiện tại VMO 2026, 2024, 2020, 2013, 2010.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * Dựng đồng thời 3 trung điểm và đối tượng tam giác trung bình:
    ```latex
    \GeoMediansFeet{ triangle = ABC, idA = Ma, idB = Mb, idC = Mc }
    \GeoMedialTriangle{ triangle = ABC, id = triMedial, centroid = G, circumcircle = cEuler }
    ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.1.8. [Dự đoán] Hệ Thống 3 Đường Trung Trực & Tam Giác Phản Trung Bình (Anticomplementary Triangle)
* **(a) Hiện trạng & Cơ chế lỗi:** Ba đường trung trực vuông góc với 3 cạnh tại các trung điểm đồng quy tại Tâm đường tròn ngoại tiếp $O$. Ngược lại, qua 3 đỉnh $A, B, C$ kẻ các đường thẳng song song với cạnh đối diện tạo thành **Tam giác Phản trung bình (Anticomplementary Triangle $\triangle A'B'C'$)**. Hiện tại FastGeo không có lệnh dựng nhanh tam giác này.
* **(b) Bối cảnh xuất hiện & Tác động:**
  * $\triangle ABC$ chính là tam giác trung bình của $\triangle A'B'C'$.
  * Trọng tâm $G$ là tâm vị tự biến $\triangle ABC$ thành $\triangle A'B'C'$ với tỉ số vị tự $k = -2$:
    $\mathcal{H}(G, -2): \triangle ABC \mapsto \triangle A'B'C'$
  * **Trực tâm của tam giác phản trung bình $\triangle A'B'C'$ chính là Tâm ngoại tiếp $O$ của $\triangle ABC$!**
  * Tâm ngoại tiếp của $\triangle A'B'C'$ chính là điểm đối xứng của trực tâm $H$ qua tâm ngoại tiếp $O$ ($O'$ sao cho $O$ là trung điểm của $HO'$).
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoPerpendicularBisectors{ triangle = ABC, idA = perpA, idB = perpB, idC = perpC, concurrent = O }
  \GeoAnticomplementaryTriangle{ triangle = ABC, id = triAnti, vertices = {A_prime, B_prime, C_prime}, orthocenter = O }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.1.9. [Dự đoán] Tam Giác Bàn Đạp Tổng Quát (Pedal Triangle) & Công Thức Diện Tích Euler
* **(a) Hiện trạng & Cơ chế lỗi:** Cho một điểm $P$ bất kỳ trong mặt phẳng tam giác $ABC$. Hình chiếu vuông góc của $P$ lên 3 đường thẳng chứa cạnh $BC, CA, AB$ tạo thành 3 điểm $P_A, P_B, P_C$. Tam giác $\triangle P_A P_B P_C$ được gọi là **Tam giác Bàn đạp (Pedal Triangle)** của điểm $P$ đối với $\triangle ABC$. FastGeo hiện tại thiếu hàm tổng quát để sinh tam giác bàn đạp này.
* **(b) Bối cảnh xuất hiện & Tác động:**
  * **Trường hợp suy biến kinh điển:** Khi điểm $P$ nằm trên đường tròn ngoại tiếp $(O)$, diện tích tam giác bàn đạp triệt tiêu ($S_{\text{pedal}} = 0$) và 3 điểm $P_A, P_B, P_C$ thẳng hàng trên **Đường thẳng Simson**!
  * **Các trường hợp đặc biệt:**
    * Khi $P \equiv H$ (Trực tâm) $\implies$ Tam giác bàn đạp là **Tam giác Trực phân (Orthic Triangle)**.
    * Khi $P \equiv I$ (Tâm nội tiếp) $\implies$ Tam giác bàn đạp là **Tam giác Tiếp xúc Nội tiếp (Intouch Triangle)**.
    * Khi $P \equiv O$ (Tâm ngoại tiếp) $\implies$ Tam giác bàn đạp là **Tam giác Trung bình (Medial Triangle)**.
  * **Định lý Diện tích Euler:**
    $S_{\text{pedal}}(P) = \frac{1}{4} S_{ABC} \left| 1 - \frac{OP^2}{R^2} \right|$
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoPedalTriangle{
    triangle = ABC, point = P,
    id = triPedal, vertices = {Pa, Pb, Pc},
    area = sPedal, circumcircle = cPedal
  }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.1.10. [Dự đoán] Tam Giác Cevian Tổng Quát & Trục Ceva / Trục Tam Tuyến (Trilinear Polar)
* **(a) Hiện trạng & Cơ chế lỗi:** Cho một điểm $P$ không nằm trên các đường thẳng chứa cạnh của $\triangle ABC$. Ba đường thẳng $AP, BP, CP$ cắt các đường thẳng $BC, CA, AB$ tương ứng tại $A_P, B_P, C_P$. Tam giác $\triangle A_P B_P C_P$ được gọi là **Tam giác Cevian** của điểm $P$ đối với $\triangle ABC$.
* **(b) Bối cảnh xuất hiện & Tác động:**
  * **Định lý Ceva đại số:**
    $\frac{\overline{A_P B}}{\overline{A_P C}} \cdot \frac{\overline{B_P C}}{\overline{B_P A}} \cdot \frac{\overline{C_P A}}{\overline{C_P B}} = -1$
  * **Định lý Desargues & Trục Ceva (Trilinear Polar / Cevian Axis):** Các cặp cạnh tương ứng của tam giác Cevian và tam giác gốc cắt nhau tại 3 điểm:
    $X = B_P C_P \cap BC, \quad Y = C_P A_P \cap CA, \quad Z = A_P B_P \cap AB$
    Ba điểm $X, Y, Z$ **luôn luôn thẳng hàng trên một đường thẳng** gọi là Trục Ceva (hay Trục tam tuyến - Trilinear Polar) của điểm $P$ đối với $\triangle ABC$!
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoCevianTriangle{ triangle = ABC, point = P, id = triCevP, vertices = {Ap, Bp, Cp} }
  \GeoCevianAxis{ triangle = ABC, point = P, id = lineTrilinearPolar, collinear-points = {X, Y, Z} }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.1.11. [Dự đoán] Tam Giác Tiếp Xúc Nội Tiếp (Intouch) & Tiếp Xúc Bàng Tiếp (Extouch)
* **(a) Hiện trạng & Cơ chế lỗi:**
  * **Tam giác Tiếp xúc Nội tiếp (Intouch Triangle $\triangle DEF$ / Tam giác Gergonne):** Đỉnh là 3 tiếp điểm của đường tròn nội tiếp $(I)$ trên 3 cạnh $BC, CA, AB$. Ba đoạn nối đỉnh $AD, BE, CF$ đồng quy tại Điểm Gergonne $G_e$.
  * **Tam giác Tiếp xúc Bàng tiếp (Extouch Triangle $\triangle X_A Y_B Z_C$ / Tam giác Nagel):** Đỉnh là 3 tiếp điểm của 3 đường tròn bàng tiếp $(I_A, I_B, I_C)$ trên các cạnh đối diện $BC, CA, AB$. Ba đoạn nối đỉnh $AX_A, BY_B, CZ_C$ đồng quy tại Điểm Nagel $N_a$.
* **(b) Bối cảnh xuất hiện & Tác động:**
  * **Đẳng thức diện tích:**
    $S_{\text{intouch}} = \frac{2r^2 s}{4R r s} S_{ABC} = \frac{r}{2R} S_{ABC}$
  * Các cạnh của tam giác Intouch vuông góc với các phân giác trong, các cạnh của tam giác Extouch vuông góc với các phân giác ngoài.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoIntouchTriangle{ triangle = ABC, id = triIntouch, vertices = {D, E, F}, gergonne = Ge }
  \GeoExtouchTriangle{ triangle = ABC, id = triExtouch, vertices = {Xa, Yb, Zc}, nagel = Na }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.1.12. [Dự đoán] Đường Thẳng Euler & Trục Tứ Tâm Đồng Tuyến (H - N9 - G - O)
* **(a) Hiện trạng & Cơ chế lỗi:** Trong một tam giác không đều, 4 điểm trọng yếu gồm: Trực tâm $H$, Tâm đường tròn 9 điểm $N_9$, Trọng tâm $G$, và Tâm đường tròn ngoại tiếp $O$ luôn cùng nằm trên một đường thẳng kinh điển gọi là **Đường thẳng Euler (Euler Line)**. FastGeo hiện tại chưa có macro đóng gói đường thẳng này.
* **(b) Bối cảnh xuất hiện & Tác động:**
  * **Tỉ lệ độ dài bất biến trên đường thẳng Euler:**
    $\vec{OH} = 3\vec{OG}, \quad \vec{ON_9} = \frac{1}{2}\vec{OH}, \quad HG = 2GO, \quad HN_9 = N_9 O$
  * Bốn điểm $(H, O; G, N_9)$ lập thành một hàng điểm có tỉ số kép điều hòa mở rộng:
    $(H, O; G, N_9) = \frac{\overline{GH}}{\overline{GO}} : \frac{\overline{N_9 H}}{\overline{N_9 O}} = \frac{-2}{1} : \frac{-1}{1} = 2$
  * Khi tam giác đều, 4 điểm này trùng nhau và đường thẳng Euler suy biến thành một điểm duy nhất.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoEulerLine{
    triangle = ABC, id = lineEuler,
    centers = {H, N9, G, O},
    on-equilateral = { \message{Tam giác đều: Đường thẳng Euler suy biến thành điểm!} }
  }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.1.13. [Dự đoán] Hệ Thống Điểm Brocard, Góc Brocard & Đường Tròn Brocard
* **(a) Hiện trạng & Cơ chế lỗi:** Trong tam giác $ABC$, tồn tại duy nhất hai điểm $P$ (Điểm Brocard thứ nhất) và $Q$ (Điểm Brocard thứ hai) sao cho các góc nhìn theo vòng quanh cạnh bằng nhau:
  $\widehat{PAB} = \widehat{PBC} = \widehat{PCA} = \omega, \quad \widehat{QBA} = \widehat{QCB} = \widehat{QAC} = \omega$
  với $\omega$ là **Góc Brocard** của tam giác, thỏa mãn hệ thức lượng giác:
  $\cot \omega = \cot A + \cot B + \cot C$
* **(b) Bối cảnh xuất hiện & Tác động:**
  * **Đường tròn Brocard:** Là đường tròn nhận đoạn thẳng nối Tâm đường tròn ngoại tiếp $O$ và Điểm Lemoine $K$ làm đường kính ($OK$). Cả hai điểm Brocard $P$ và $Q$ đều nằm trên đường tròn Brocard!
  * Tâm của đường tròn Brocard là trung điểm của đoạn thẳng $OK$.
  * Đã được kiểm thử trong chuyên đề `brocard_theorem` nhưng phải dùng mã PGF thuần túy.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoBrocardAngle{ triangle = ABC, id = omegaBrocard }
  \GeoBrocardPoints{ triangle = ABC, first = P_brocard, second = Q_brocard }
  \GeoBrocardCircle{ triangle = ABC, id = cBrocard, center = O_brocard, diameter = {O, K} }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.1.14. [Dự đoán] Đường Chia Đôi Chu Vi (Splitters, Cleavers) & Đường Tròn Spieker
* **(a) Hiện trạng & Cơ chế lỗi:**
  * **Đường Splitter:** Đường thẳng đi qua một đỉnh của tam giác và chia đôi chu vi tam giác. Đường splitter đi qua đỉnh $A$ cắt cạnh $BC$ tại tiếp điểm $X_A$ của đường tròn bàng tiếp $(I_A)$. Ba đường splitter $AX_A, BY_B, CZ_C$ đồng quy tại Điểm Nagel $N_a$.
  * **Đường Cleaver:** Đường thẳng đi qua trung điểm một cạnh và chia đôi chu vi tam giác. Đường cleaver của cạnh $BC$ đi qua trung điểm $M_A$ và song song với đường phân giác trong góc $A$.
* **(b) Bối cảnh xuất hiện & Tác động:**
  * **Tâm Spieker ($S_p$):** Ba đường cleaver đồng quy tại một điểm duy nhất gọi là **Tâm Spieker** (tâm $X_{10}$ trong danh lục Kimberling).
  * Tâm Spieker chính là **Tâm đường tròn nội tiếp của Tam giác Trung bình $\triangle M_A M_B M_C$**!
  * Bán kính đường tròn Spieker bằng một nửa bán kính đường tròn nội tiếp của tam giác gốc: $r_{\text{Spieker}} = r/2$.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoSplitters{ triangle = ABC, lines = {spA, spB, spC}, concurrent = Na }
  \GeoCleavers{ triangle = ABC, lines = {clA, clB, clC}, concurrent = SpiekerCenter }
  \GeoSpiekerCircle{ triangle = ABC, id = cSpieker, center = Sp, radius = rSp }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

---

---

### Nhóm 2.2: Tương Giao Phi Tuyến, Cát Tuyến, Tiếp Tuyến & Conic (Nonlinear Intersections & Curves)

#### 2.2.1. [Mở rộng theo yêu cầu] Dựng Cát Tuyến Bất Kỳ Từ Một Điểm Đến Đường Tròn (4 Biến Thể Toán Học)
* **(a) Hiện trạng & Cơ chế lỗi:** Hầu hết các đề thi học sinh giỏi (VMO 2018, 2017, 2014, 2011) đều bắt đầu bằng mệnh đề: *"Cho điểm $P$ nằm ngoài đường tròn $(O)$. Kẻ một cát tuyến bất kỳ $PAB$ cắt đường tròn tại hai điểm $A$ và $B$"*. FastGeo v1.0 hoàn toàn không có khả năng sinh cát tuyến tự nhiên, người dùng phải tự dựng điểm phụ hoặc gán cứng tọa độ góc.
* **(b) Bối cảnh xuất hiện & Tác động:** Thiếu khả năng dựng cát tuyến làm mất tính tổng quát của hình vẽ và làm phức tạp hóa mã nguồn gấp 3 lần.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0 (Hỗ trợ 4 biến thể toán học chuẩn):**
  1. **Biến thể 1: Cát tuyến theo góc xoay $\theta$ (`angle`):** Kẻ đường thẳng qua $P$ hợp với phương ngang một góc $\theta$:
     ```latex
     \GeoSecantLine{ point = P, circle = cO, angle = 35, id = secP, points = {A, B} }
     ```
  2. **Biến thể 2: Cát tuyến theo phương định hướng (`direction` / `parallel`):** Kẻ cát tuyến qua $P$ song song với một đường thẳng định hướng $d$:
     ```latex
     \GeoSecantLine{ point = P, circle = cO, parallel = lineD, id = secP, points = {A, B} }
     ```
  3. **Biến thể 3: Cát tuyến theo độ dài dây cung $L$ (`chord-length`):** Dựng cát tuyến qua $P$ chắn trên $(O)$ dây cung đúng bằng $L$ ($0 < L \le 2R$):
     ```latex
     \GeoSecantLine{ point = P, circle = cO, chord-length = 5.2, order = 1, id = secP, points = {A, B} }
     ```
  4. **Biến thể 4: Cát tuyến ngẫu nhiên/tham số $t \in [0, 1]$ (`param`):** Tự động chọn góc quét ngẫu nhiên đảm bảo khoảng cách $d(O, \text{secant}) < R$.
  * Tự động lưu trữ phương tích: $\mathcal{P}_{P/(O)} = \overline{PA} \cdot \overline{PB} = d(P, O)^2 - R^2$.
* **(d) Trạng thái:** `[MỞ RỘNG THEO YÊU CẦU TRỰC TIẾP]`.

#### 2.2.2. [Xác thực] Giao Điểm Cát Tuyến - Đường Tròn & Hai Đường Tròn Cắt Nhau
* **(a) Hiện trạng & Cơ chế lỗi:** Việc giải phương trình bậc hai giữa đường thẳng và đường tròn, hoặc giữa hai đường tròn (trừ trục đẳng phương) trong FastGeo v1.0 chưa có macro chuyên dụng nhận diện nghiệm thứ hai khi đã biết trước một nghiệm.
* **(b) Bối cảnh xuất hiện & Tác động:** Khi cát tuyến $PA$ cắt lại đường tròn tại điểm thứ hai $B$, người dùng phải dùng lượng giác thủ công (VMO 2018, 2014, 2011).
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * Giải phương trình bậc hai và loại trừ nghiệm đã biết:
    ```latex
    \GeoIntersectLineCircle{ line = linePA, circle = cO, other-than = A, id = B }
    \GeoIntersectCircles{ circle1 = c1, circle2 = c2, id1 = P, id2 = Q }
    ```
* **(d) Trạng thái:** `[XÁC THỰC THỰC NGHIỆM]` (VMO 2018, 2014, 2011).

#### 2.2.3. [Xác thực & Dự đoán] Tiếp Tuyến Từ Một Điểm & 4 Tiếp Tuyến Chung của Hai Đường Tròn
* **(a) Hiện trạng & Cơ chế lỗi:** FastGeo chưa có hàm dựng tự động 2 tiếp tuyến từ điểm ngoài đường tròn và 4 tiếp tuyến chung (2 tiếp tuyến ngoài, 2 tiếp tuyến trong) của hai đường tròn rời nhau.
* **(b) Bối cảnh xuất hiện & Tác động:** Xuất hiện tại VMO 2021, 2015, Descartes/Soddy circles.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * Tiếp tuyến từ điểm ngoài:
    ```latex
    \GeoTangentsFromPoint{ point = P, circle = cO, touch-points = {T1, T2}, lines = {tan1, tan2} }
    ```
  * 4 tiếp tuyến chung của hai đường tròn không lồng nhau ($O_1 O_2 > R_1 + R_2$):
    ```latex
    \GeoCommonTangents{ circle1 = c1, circle2 = c2,
      outer-tangents = {tOut1, tOut2}, outer-homothety = S_ext,
      inner-tangents = {tIn1, tIn2},   inner-homothety = S_int
    }
    ```
* **(d) Trạng thái:** `[XÁC THỰC THỰC NGHIỆM & DỰ ĐOÁN MỞ RỘNG]`.

#### 2.2.4. [Dự đoán] Đường Conic Bậc Hai Tổng Quát Qua 5 Điểm (\GeoConicFivePoints)
* **(a) Hiện trạng & Cơ chế lỗi:** Phương trình đường cong bậc hai tổng quát $Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0$ hoàn toàn vắng bóng trong FastGeo.
* **(b) Bối cảnh xuất hiện & Tác động:** Dựng elip nội tiếp Steiner, hyperbol cự trục trong các bài toán quỹ tích nâng cao.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * Giải định thức bậc 5 để xác định ma trận conic và phân loại (Elip, Hyperbol, Parabol):
    ```latex
    \GeoConicFivePoints{ points = {P1, P2, P3, P4, P5}, id = conicK, foci = {F1, F2}, center = O_conic }
    ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.


#### 2.2.5. [Xác thực & Dự đoán] Tiếp Tuyến Tại Điểm & Dây Cung Tiếp Điểm (Chord of Contact Engine)
* **(a) Hiện trạng & Cơ chế lỗi:**
  * Khi điểm $M$ nằm trên đường tròn $(O, R)$, tiếp tuyến tại $M$ là đường thẳng vuông góc với bán kính $OM$. Hiện tại người dùng phải gọi lệnh dựng đường thẳng vuông góc thủ công.
  * Khi điểm $P$ nằm ngoài đường tròn $(O)$, hai tiếp tuyến từ $P$ tiếp xúc với đường tròn tại $T_1$ và $T_2$. Đoạn thẳng nối hai tiếp điểm $T_1 T_2$ gọi là **Dây cung tiếp điểm (Chord of Contact)**.
  * **Đặc tính hình học xạ ảnh quan trọng:** Đường thẳng chứa dây cung tiếp điểm $T_1 T_2$ chính là **Đường đối cực (Polar Line)** của điểm $P$ đối với đường tròn $(O)$!
* **(b) Bối cảnh xuất hiện & Tác động:**
  * Xuất hiện tại VMO 2021, 2017, 2015, 2014 và hầu hết các bài toán tiếp tuyến.
  * Hiện tại lập trình viên phải tự tính góc tiếp xúc bằng lượng giác: $\alpha = \arccos(R / OP)$ và vẽ hai đoạn tiếp tuyến bằng phép quay thủ công trong TikZ.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  % Tiếp tuyến tại điểm trên đường tròn
  \GeoTangentAtPoint{ circle = cO, point = M, id = tanM }

  % Dây cung tiếp điểm và hai tiếp điểm từ điểm ngoài P
  \GeoChordOfContact{ circle = cO, point = P, id = lineT1T2, touch-points = {T1, T2} }
  ```
* **(d) Trạng thái:** `[XÁC THỰC THỰC NGHIỆM & DỰ ĐOÁN MỞ RỘNG]` (Xác thực tại VMO 2021, 2015).

#### 2.2.6. [Dự đoán] Dây Cung Qua Điểm Cho Trước & Cấu Hình Định Lý Con Bướm (Butterfly Theorem)
* **(a) Hiện trạng & Cơ chế lỗi:**
  * Cho điểm $M$ nằm bên trong đường tròn $(O, R)$. Trong vô số dây cung đi qua $M$:
    1. Dây cung có độ dài ngắn nhất là dây cung **nhận $M$ làm trung điểm** (vuông góc với bán kính $OM$).
    2. Dây cung có độ dài lớn nhất là **đường kính** đi qua $M$ (trùng với đường thẳng $OM$).
  * FastGeo v1.0 hoàn toàn không có hàm sinh dây cung nhận một điểm làm trung điểm.
* **(b) Bối cảnh xuất hiện & Tác động:**
  * **Cấu hình Định lý Con bướm (Butterfly Theorem) kinh điển:** Cho $M$ là trung điểm của một dây cung $PQ$ của đường tròn $(O)$. Hai dây cung bất kỳ $AB$ và $CD$ cùng đi qua $M$. Các đoạn thẳng $AD$ và $BC$ cắt dây cung $PQ$ lần lượt tại $X$ và $Y$. Khi đó:
    $MX = MY$
    tức là $M$ **luôn luôn là trung điểm của đoạn thẳng $XY$**!
  * Đây là định lý Olympic nổi tiếng thử thách độ chính xác của các phần mềm hình học động.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoChordMidpoint{ circle = cO, midpoint = M, id = chordPQ, endpoints = {P, Q} }
  \GeoButterflyConfiguration{
    circle = cO, midpoint = M,
    chords = {{A, B}, {C, D}},
    intersections = {X, Y}
  }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.2.7. [Dự đoán] Chùm Đường Tròn Đồng Trục (Pencils of Coaxial Circles: Cắt nhau, Tiếp xúc, Không giao)
* **(a) Hiện trạng & Cơ chế lỗi:** Cho hai đường tròn $C_1(x, y) = 0$ và $C_2(x, y) = 0$. Một **chùm đường tròn đồng trục** là tập hợp các đường tròn có phương trình tham số:
  $(1 - \lambda) C_1(x, y) + \lambda C_2(x, y) = 0 \quad (\lambda \in \mathbb{R})$
  Mọi cặp đường tròn bất kỳ trong chùm đều có chung một **Trục đẳng phương**.
* **(b) Bối cảnh xuất hiện & Tác động:**
  * Phân loại 3 họ chùm đường tròn trong hình học giải tích:
    1. **Chùm elip (Elliptic pencil):** Cắt nhau tại hai điểm cơ sở thực $A$ và $B$ (Trục đẳng phương là đường thẳng $AB$).
    2. **Chùm parabol (Parabolic pencil):** Tiếp xúc nhau tại một điểm duy nhất $T$ (Trục đẳng phương là tiếp tuyến chung tại $T$).
    3. **Chùm hyperbol (Hyperbolic pencil):** Không có điểm chung thực. Chùm này tồn tại **hai điểm giới hạn Poncelet** $L_1, L_2$ (là các đường tròn suy biến có bán kính bằng $0$).
  * Xuất hiện tại VMO 2018, 2014, 2009. Hiện tại người dùng phải tự lập phương trình giải tích rất phức tạp.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoCirclePencil{ circle1 = c1, circle2 = c2, param = lambda, id = cLambda }
  \GeoPonceletPoints{ circle1 = c1, circle2 = c2, id1 = L1, id2 = L2 }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.2.8. [Dự đoán] Hệ Thống Đường Tròn Trực Giao (Orthogonal Circles) & Đường Tròn Trực Giao Chung
* **(a) Hiện trạng & Cơ chế lỗi:** Hai đường tròn $(O_1, R_1)$ và $(O_2, R_2)$ được gọi là **trực giao nhau** (cắt nhau vuông góc) nếu hai tiếp tuyến tại giao điểm vuông góc với nhau, tương đương điều kiện Pythagore:
  $O_1 O_2^2 = R_1^2 + R_2^2 \iff \mathcal{P}_{O_1 / (O_2)} = R_1^2$
* **(b) Bối cảnh xuất hiện & Tác động:**
  * Phép nghịch đảo cực $O$ bảo toàn góc và biến hai đường tròn trực giao thành hai đường tròn trực giao.
  * **Đường tròn trực giao chung:** Ba đường tròn không đồng tâm luôn có duy nhất một đường tròn trực giao đồng thời với cả 3 đường tròn. Tâm của đường tròn này chính là **Tâm đẳng phương** của 3 đường tròn, và bình phương bán kính của nó chính là phương tích của tâm đẳng phương đối với các đường tròn!
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoOrthogonalCircleThroughTwoPoints{ circle = cO, points = {A, B}, id = cOrth }
  \GeoCommonOrthogonalCircle{ circles = {c1, c2, c3}, id = cCommonOrth, center = radCenter }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.2.9. [Dự đoán] Hệ Bộ Giải Bài Toán Tiếp Xúc Apollonius Tổng Quát (Apollonius Problem: CCC, PCC, LLC...)
* **(a) Hiện trạng & Cơ chế lỗi:** Bài toán Apollonius là bài toán dựng đường tròn tiếp xúc đồng thời với 3 đối tượng hình học cho trước (mỗi đối tượng có thể là một Điểm $P$, một Đường thẳng $L$, hoặc một Đường tròn $C$). Có tất cả 10 cấu hình kinh điển:
  * $PPP$ (Đường tròn qua 3 điểm), $PLL$, $PPL$, $LLL$ (Đường tròn nội/bàng tiếp).
  * $PPC$, $PLC$, $LLC$, $PCC$, $LCC$, và bài toán khó nhất: **$CCC$ (Dựng đường tròn tiếp xúc 3 đường tròn cho trước)**.
* **(b) Bối cảnh xuất hiện & Tác động:**
  * Bài toán $CCC$ tổng quát có tối đa **8 đường tròn nghiệm tiếp xúc**.
  * Chuyên đề `descartes_soddy_circles` đã kiểm nghiệm trường hợp tiếp xúc ngoài đôi một (Định lý Soddy Descartes $k = k_1 + k_2 + k_3 \pm 2\sqrt{k_1 k_2 + k_2 k_3 + k_3 k_1}$), nhưng chưa hỗ trợ tiếp xúc bao ngoài hoặc tiếp xúc đường thẳng.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoApolloniusSolver{
    objects = {c1, c2, c3},
    type = CCC,
    solution = {order = 1, signs = {outer, outer, outer}},
    id = cSoddyOuter
  }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.2.10. [Dự đoán] Dựng Conic Theo Tiêu Điểm, Đường Chuẩn & Tâm Sai (Focus-Directrix-Eccentricity)
* **(a) Hiện trạng & Cơ chế lỗi:** Đường conic là quỹ tích các điểm $M$ có tỉ số khoảng cách tới Tiêu điểm $F$ và khoảng cách tới Đường chuẩn $\Delta$ bằng Tâm sai $e$ không đổi:
  $\frac{MF}{d(M, \Delta)} = e$
  * $0 < e < 1$: Đường Elip (Ellipse).
  * $e = 1$: Đường Parabol.
  * $e > 1$: Đường Hyperbol.
* **(b) Bối cảnh xuất hiện & Tác động:** Xuất hiện trong các bài toán cực trị độ dài và giải tích hình học nâng cao (VMO 2022, 2012).
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoConicFocusDirectrix{
    focus = F, directrix = lineDelta, eccentricity = 0.65,
    id = elipE, center = O_elip, major-axis = 2a, minor-axis = 2b
  }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.2.11. [Dự đoán] Tiếp Tuyến Của Đường Conic & Giao Điểm Đường Thẳng - Conic
* **(a) Hiện trạng & Cơ chế lỗi:** Việc giải tương giao bậc hai giữa đường thẳng $d$ và đường conic $\mathcal{C}$ đòi hỏi giải phương trình bậc hai ma trận $X^T Q X = 0$. FastGeo hiện tại hoàn toàn chưa hỗ trợ tìm giao điểm hoặc dựng tiếp tuyến với conic.
* **(b) Bối cảnh xuất hiện & Tác động:** Cần thiết cho các định lý Pascal (lục giác nội tiếp conic), định lý Brianchon (lục giác ngoại tiếp conic) trong hình học xạ ảnh Olympic.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoIntersectLineConic{ line = lineD, conic = elipE, id1 = P1, id2 = P2 }
  \GeoTangentsToConic{ point = P, conic = elipE, lines = {tan1, tan2}, touch-points = {T1, T2} }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.2.12. [Dự đoán] Cung Chứa Góc & Quỹ Tích Điểm Nhìn Đoạn Thẳng (Inscribed Angle Arc)
* **(a) Hiện trạng & Cơ chế lỗi:** Quỹ tích các điểm $M$ nhìn đoạn thẳng cố định $AB$ dưới một góc $\alpha$ không đổi ($0^\circ < \alpha < 180^\circ$) là hai cung tròn đối xứng nhau qua đường thẳng $AB$ gọi là **Cung chứa góc $\alpha$**.
* **(b) Bối cảnh xuất hiện & Tác động:**
  * Tâm $O_{\text{arc}}$ của cung tròn nằm trên đường trung trực của $AB$, cách đoạn thẳng $AB$ một khoảng:
    $h = \frac{AB}{2} |\cot \alpha|$
  * Bán kính của đường tròn chứa cung:
    $R = \frac{AB}{2 \sin \alpha}$
  * Đây là công cụ cơ bản để khảo sát các bài toán quỹ tích điểm di động trong các đề thi VMO 2013, VMO 2010.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoInscribedAngleArc{
    segment = {A, B}, angle = 60, side = positive,
    id = arc60, center = O_arc, radius = R_arc, endpoints = {A, B}
  }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.
---

### Nhóm 2.3: Hình Học Olympic Nâng Cao & Các Đường - Điểm - Chùm Đặc Biệt (Advanced Olympic Geometry)

#### 2.3.1. [Dự đoán] Đối Trung & Điểm Lemoine K (\GeoSymmedian, \GeoLemoinePoint)
* **(a) Hiện trạng & Cơ chế lỗi:** Đường đối trung (Symmedian) là đường đối xứng của đường trung tuyến qua đường phân giác cùng đỉnh. Ba đường đối trung của tam giác đồng quy tại **Điểm Lemoine $K$** (tâm $X_6$ trong danh lục Kimberling). FastGeo chưa có macro dựng trực tiếp.
* **(b) Bối cảnh xuất hiện & Tác động:** Xuất hiện rất nhiều trong đề thi TST và VMO (VMO 2010, 2009). Điểm Lemoine là tâm tỉ cự của các đỉnh với trọng số là bình phương các cạnh: $K = (a^2 : b^2 : c^2)$.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoSymmedian{ triangle = ABC, vertex = A, id = symA }
  \GeoLemoinePoint{ triangle = ABC, id = K }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.3.2. [Dự đoán] Hệ Thống Đường Tròn Mixtilinear (Incircle & Excircle Mixtilinear)
* **(a) Hiện trạng & Cơ chế lỗi:** Đường tròn Mixtilinear góc $A$ (ký hiệu $\omega_A$) là đường tròn tiếp xúc với hai cạnh $AB, AC$ và **tiếp xúc trong với đường tròn ngoại tiếp $(O)$**.
* **(b) Bối cảnh xuất hiện & Tác động:** Đây là cấu hình kinh điển bậc nhất trong các kỳ thi IMO (IMO 1999 Bài 5) và các đề chọn đội tuyển quốc gia. Tiếp điểm của $\omega_A$ với $(O)$ thẳng hàng với tâm nội tiếp $I$ và điểm chính giữa cung $BC$.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoMixtilinearIncircle{ triangle = ABC, vertex = A, id = mixInA, center = O_mA, touch-circum = T_A }
  \GeoMixtilinearExcircle{ triangle = ABC, vertex = A, id = mixExA, center = O_exA, touch-circum = T'_A }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.3.3. [Dự đoán] Đường Tròn Apollonius & Chùm Đường Tròn Tucker / Taylor / Lemoine
* **(a) Hiện trạng & Cơ chế lỗi:** Tập hợp các điểm $M$ có tỉ số khoảng cách $\frac{MA}{MB} = k$ ($k \neq 1$) là một đường tròn Apollonius nhận đoạn nối hai chân phân giác trong và ngoài $D, E$ của đoạn $AB$ làm đường kính. Ngoài ra, chùm đường tròn Lemoine (thứ nhất, thứ hai), Tucker và Taylor được sinh ra từ các đoạn thẳng đối song.
* **(b) Bối cảnh xuất hiện & Tác động:** Phục vụ các bài toán quỹ tích tỉ số và đồng dạng trong các kỳ thi học sinh giỏi quốc tế.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoApolloniusCircle{ point1 = A, point2 = B, ratio = 1.5, id = cApol }
  \GeoTuckerCircle{ triangle = ABC, angle = 45, id = cTucker }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.3.4. [Dự đoán] Điểm Gergonne & Điểm Nagel (\GeoGergonnePoint, \GeoNagelPoint)
* **(a) Hiện trạng & Cơ chế lỗi:**
  * **Điểm Gergonne ($G_e$):** Giao điểm của ba đoạn thẳng nối đỉnh với tiếp điểm đường tròn nội tiếp trên cạnh đối diện ($AD_A, BD_B, CD_C$).
  * **Điểm Nagel ($N_a$):** Giao điểm của ba đoạn thẳng nối đỉnh với tiếp điểm đường tròn bàng tiếp trên cạnh đối diện ($AX_A, BY_B, CZ_C$).
* **(b) Bối cảnh xuất hiện & Tác động:** Xuất hiện tại các bài toán đồng quy cevian trong VMO 2014, 2009.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoGergonnePoint{ triangle = ABC, id = Ge }
  \GeoNagelPoint{ triangle = ABC, id = Na }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.3.5. [Dự đoán] Điểm Miquel của Tứ Giác Toàn Phần & Tam Giác Nội Tiếp
* **(a) Hiện trạng & Cơ chế lỗi:** Một tứ giác toàn phần tạo thành bởi 4 đường thẳng cắt nhau đôi một có 4 tam giác. Bốn đường tròn ngoại tiếp của 4 tam giác này luôn **đồng quy tại một điểm duy nhất gọi là Điểm Miquel**.
* **(b) Bối cảnh xuất hiện & Tác động:** Trọng tâm cấu hình của VMO 2018, 2014, 2011.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoMiquelPoint{ lines = {L1, L2, L3, L4}, id = MiquelP }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.3.6. [Dự đoán] Đường Thẳng Simson & Đường Thẳng Steiner
* **(a) Hiện trạng & Cơ chế lỗi:** Cho điểm $P$ nằm trên đường tròn ngoại tiếp $(O)$ của $\triangle ABC$:
  * Hình chiếu vuông góc của $P$ lên 3 cạnh thẳng hàng trên **Đường thẳng Simson** $s(P)$.
  * Điểm đối xứng của $P$ qua 3 cạnh thẳng hàng trên **Đường thẳng Steiner** $S(P)$. Đường thẳng Steiner luôn luôn đi qua trực tâm $H$ của tam giác.
* **(b) Bối cảnh xuất hiện & Tác động:** Đã được kiểm thử trong chuyên đề `simson_steiner_olympiad` nhưng phải viết mã PGF thủ công.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoSimsonLine{ point = P, triangle = ABC, id = lineSimson }
  \GeoSteinerLine{ point = P, triangle = ABC, id = lineSteiner }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.3.7. [Dự đoán] Điểm Liên Hợp Đẳng Giác & Đẳng Cự (Isogonal & Isotomic Conjugate)
* **(a) Hiện trạng & Cơ chế lỗi:** Hai đường thẳng đối xứng nhau qua đường phân giác gọi là hai đường đối đẳng giác. Ba đường đối đẳng giác của 3 đường cevian đồng quy cũng đồng quy tại điểm liên hợp đẳng giác $P^*$.
* **(b) Bối cảnh xuất hiện & Tác động:** Ví dụ: Tâm ngoại tiếp $O$ và Trực tâm $H$ là cặp điểm liên hợp đẳng giác; Trọng tâm $G$ và Điểm Lemoine $K$ là cặp điểm liên hợp đẳng giác.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoIsogonalConjugate{ triangle = ABC, point = P, id = P_star }
  \GeoIsotomicConjugate{ triangle = ABC, point = P, id = P_bullet }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.3.8. [Dự đoán] Điểm Fermat - Torricelli (F1, F2) & Tam Giác Đều Napoleon
* **(a) Hiện trạng & Cơ chế lỗi:**
  * **Điểm Fermat thứ nhất ($F_1$ hay $X_{13}$):** Dựng ra phía ngoài 3 cạnh của tam giác $ABC$ ba tam giác đều $\triangle B C A', \triangle C A B', \triangle A B C'$. Ba đoạn thẳng nối đỉnh $AA', BB', CC'$ luôn có độ dài bằng nhau và đồng quy tại Điểm Fermat $F_1$.
  * **Tính chất cực trị:** $F_1$ là điểm làm cực tiểu hóa tổng khoảng cách tới 3 đỉnh: $PA + PB + PC \to \min$ (khi không có góc nào $\ge 120^\circ$). Tại $F_1$, các góc nhìn cạnh đều bằng $120^\circ$: $\widehat{AF_1 B} = \widehat{BF_1 C} = \widehat{CF_1 A} = 120^\circ$.
  * **Định lý Napoleon:** Tâm của 3 tam giác đều dựng ra ngoài luôn tạo thành một tam giác đều gọi là **Tam giác Napoleon ngoài**!
  * **Điểm Fermat thứ hai ($F_2$ hay $X_{14}$):** Dựng 3 tam giác đều vào phía trong các cạnh, ba đoạn thẳng tương ứng đồng quy tại $F_2$.
* **(b) Bối cảnh xuất hiện & Tác động:** Trọng tâm các bài toán cực trị hình học không gian và phẳng trong các kỳ thi IMO/VMO.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoFermatPoints{ triangle = ABC, first = F1, second = F2 }
  \GeoNapoleonTriangle{ triangle = ABC, side = outer, id = triNapoleon, equilateral = true }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.3.9. [Dự đoán] Cặp Điểm Isodynamic (S1, S2) & Giao Điểm 3 Đường Tròn Apollonius
* **(a) Hiện trạng & Cơ chế lỗi:**
  * **Điểm Isodynamic thứ nhất ($S_1$ hay $X_{15}$) và thứ hai ($S_2$ hay $X_{16}$):** Chính là các **điểm liên hợp đẳng giác** của các điểm Fermat $F_1$ và $F_2$ tương ứng!
  * **Giao điểm của 3 đường tròn Apollonius:** Ba đường tròn Apollonius dựng trên 3 cạnh của tam giác $ABC$ cắt nhau tại đúng hai điểm, và hai điểm đó chính là $S_1$ và $S_2$!
  * **Tính chất bàn đạp:** Tam giác bàn đạp của điểm Isodynamic luôn luôn là một **tam giác đều**.
* **(b) Bối cảnh xuất hiện & Tác động:** Một trong những cấu hình hình học giải tích và biến hình đẹp nhất trong toán cao cấp.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoIsodynamicPoints{ triangle = ABC, first = S1, second = S2 }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.3.10. [Dự đoán] Điểm Kosnita (Ko) & Định Lý Đối Đẳng Giác Tâm 9 Điểm Euler
* **(a) Hiện trạng & Cơ chế lỗi:**
  * Cho $O$ là tâm đường tròn ngoại tiếp của $\triangle ABC$. Gọi $O_A, O_B, O_C$ lần lượt là tâm đường tròn ngoại tiếp của 3 tam giác $\triangle BOC, \triangle COA, \triangle AOB$.
  * **Định lý Kosnita:** Ba đường thẳng $A O_A, B O_B, C O_C$ **luôn luôn đồng quy tại một điểm duy nhất gọi là Điểm Kosnita $K_o$** (tâm $X_{54}$ trong danh lục Kimberling).
  * **Mối liên hệ đối đẳng giác kỳ thú:** Điểm Kosnita $K_o$ chính là **điểm liên hợp đẳng giác của Tâm đường tròn 9 điểm Euler ($N_9$)** đối với tam giác $ABC$!
* **(b) Bối cảnh xuất hiện & Tác động:** Thường xuyên xuất hiện trong các bài toán đồng quy đường nối tâm của VMO và các bài toán TST.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoKosnitaPoint{ triangle = ABC, id = Ko, isogonal-to = N9 }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.3.11. [Dự đoán] Điểm Schiffler (Sc) & Đồng Quy 4 Đường Thẳng Euler
* **(a) Hiện trạng & Cơ chế lỗi:**
  * Cho tam giác $ABC$ có tâm đường tròn nội tiếp $I$. Xét 4 tam giác: $\triangle ABC, \triangle IBC, \triangle ICA, \triangle IAB$.
  * Mỗi tam giác đều có một đường thẳng Euler riêng biệt.
  * **Định lý Schiffler:** **Bốn đường thẳng Euler của 4 tam giác này luôn luôn đồng quy tại một điểm duy nhất gọi là Điểm Schiffler $S_c$** (tâm $X_{21}$ trong danh lục Kimberling)!
* **(b) Bối cảnh xuất hiện & Tác động:** Một định lý kinh điển chứng minh sự hài hòa tuyệt đối của các đường thẳng Euler nội tiếp.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoSchifflerPoint{ triangle = ABC, id = Sc, euler-lines = {lineE, lineE_A, lineE_B, lineE_C} }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.3.12. [Dự đoán] Tam Giác Tiếp Tuyến (Tangential Triangle) & Trục Lemoine (Lemoine Axis)
* **(a) Hiện trạng & Cơ chế lỗi:**
  * **Tam giác Tiếp tuyến (Tangential Triangle $\triangle T_A T_B T_C$):** Được tạo bởi 3 tiếp tuyến của đường tròn ngoại tiếp $(O)$ tại 3 đỉnh $A, B, C$.
  * **Phối cảnh với tam giác gốc:** Tam giác tiếp tuyến $\triangle T_A T_B T_C$ và tam giác gốc $\triangle ABC$ đồng dạng phối cảnh (perspective). **Tâm phối cảnh của chúng chính là Điểm Lemoine $K$!**
  * **Trục Lemoine (Lemoine Axis):** Trục phối cảnh của $\triangle T_A T_B T_C$ và $\triangle ABC$ chính là **Trục Lemoine**. Đường thẳng này đồng thời là **Đường đối cực của Điểm Lemoine $K$** đối với đường tròn ngoại tiếp $(O)$!
* **(b) Bối cảnh xuất hiện & Tác động:** Nền tảng của mối liên hệ giữa đối trung, tiếp tuyến và cực - đối cực trong các đề thi VMO 2017, 2014.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoTangentialTriangle{ triangle = ABC, id = triTan, perspective-center = K }
  \GeoLemoineAxis{ triangle = ABC, id = lineLemoineAxis, polar-of = K }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.3.13. [Dự đoán] Đường Thẳng Newton & Cấu Hình Tứ Giác Ngoại Tiếp Đường Tròn
* **(a) Hiện trạng & Cơ chế lỗi:**
  * Cho tứ giác lồi $ABCD$ ngoại tiếp một đường tròn tâm $I$ (thỏa mãn điều kiện Pitot $AB + CD = BC + DA$).
  * Gọi $M$ là trung điểm của đường chéo $AC$, $N$ là trung điểm của đường chéo $BD$.
  * **Định lý Newton:** **Trung điểm $M$ của đường chéo $AC$, trung điểm $N$ của đường chéo $BD$, và Tâm $I$ của đường tròn nội tiếp luôn luôn thẳng hàng trên một đường thẳng gọi là Đường thẳng Newton!**
* **(b) Bối cảnh xuất hiện & Tác động:** Xuất hiện tại VMO 2019, 2015 trong các bài toán về tứ giác ngoại tiếp và trực tâm.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoNewtonLine{ quadrilateral = ABCD, incircle-center = I, id = lineNewton, midpoints = {M, N} }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.3.14. [Dự đoán] Định Lý Terquem & Vòng Tròn Cevian Phối Cảnh Đôi
* **(a) Hiện trạng & Cơ chế lỗi:**
  * Cho 3 đường cevian qua điểm $P$ cắt các cạnh của $\triangle ABC$ tại $A_1, B_1, C_1$. Đường tròn ngoại tiếp của tam giác cevian $\triangle A_1 B_1 C_1$ cắt lại 3 cạnh $BC, CA, AB$ tại 3 điểm thứ hai $A_2, B_2, C_2$.
  * **Định lý Terquem:** **Ba đường thẳng $A A_2, B B_2, C C_2$ cũng luôn luôn đồng quy tại một điểm thứ hai $Q$!**
  * Điểm $Q$ được gọi là **Điểm liên hợp Terquem** của điểm $P$.
* **(b) Bối cảnh xuất hiện & Tác động:** Tổng quát hóa định lý đường tròn 9 điểm Euler (khi $P \equiv H$ thì $A_1 \equiv A_2$, tức là đường tròn tiếp xúc cạnh).
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoTerquemPoints{ triangle = ABC, cevian-point = P, id = Q_terquem, second-feet = {A2, B2, C2} }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.


---

### Nhóm 2.4: Phép Biến Hình, Hình Học Xạ Ảnh & Nghịch Đảo (Transformations & Projective Geometry)

#### 2.4.1. [Dự đoán] Phép Nghịch Đảo Qua Đường Tròn (\GeoInversion)
* **(a) Hiện trạng & Cơ chế lỗi:** Phép nghịch đảo cực $O$, phương tích $k = R^2$ biến điểm $P \neq O$ thành $P'$ trên tia $OP$ sao cho $OP \cdot OP' = R^2$. Phép biến hình này biến đường tròn qua cực thành đường thẳng và ngược lại.
* **(b) Bối cảnh xuất hiện & Tác động:** Vũ khí tối thượng để giải các bài toán tiếp xúc đa đường tròn (như bài toán Soddy, bài toán Apollonius, VMO 2018).
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoInversion{ center = O, power = R^2, object = P, id = P_inv }
  \GeoInversion{ center = O, power = R^2, object = lineD, id = circle_inv }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.4.2. [Dự đoán] Cực & Đường Đối Cực (Pole & Polar Engine)
* **(a) Hiện trạng & Cơ chế lỗi:** Thiết lập mối tương ứng giữa một điểm (Cực - Pole) và một đường thẳng (Đường đối cực - Polar) đối với một đường tròn $(O, R)$:
  $$x_P x + y_P y = R^2$$
* **(b) Bối cảnh xuất hiện & Tác động:** Nền tảng của định lý La Hire và tứ giác toàn phần trong các đề thi VMO 2017, 2014, 2011.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoPolarLine{ point = P, circle = cO, id = polarP }
  \GeoPolePoint{ line = lineD, circle = cO, id = poleD }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.4.3. [Dự đoán] Hàng Điểm Điều Hòa & Chùm Đường Thẳng Điều Hòa
* **(a) Hiện trạng & Cơ chế lỗi:** Tính toán và dựng điểm liên hợp điều hòa $D$ của $C$ đối với $A, B$:
  $$(A, B; C, D) = \frac{\overline{CA}}{\overline{CB}} : \frac{\overline{DA}}{\overline{DB}} = -1$$
* **(b) Bối cảnh xuất hiện & Tác động:** Công cụ chuẩn mực để chứng minh đồng quy và thẳng hàng trong hình học Olympic hiện đại.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoHarmonicConjugate{ base = {A, B}, point = C, id = D }
  \GeoHarmonicBundle{ center = S, rays = {a, b, c}, id = ray_d }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.4.4. [Dự đoán] Phép Vị Tự Tâm I Tỉ Số k & Phép Quay Quanh Tâm O Góc phi
* **(a) Hiện trạng & Cơ chế lỗi:** Biến đổi affin và đẳng cự cơ bản (Homothety & Rotation) hiện chưa được đóng gói thành các toán tử đối tượng bậc một (First-class Operators) trong FastGeo.
* **(b) Bối cảnh xuất hiện & Tác động:** Cần thiết cho phép vị tự đường tròn 9 điểm biến thành đường tròn ngoại tiếp qua tâm trực tâm tỉ số $1/2$, hoặc phép quay vector $90^\circ$ trong các bài toán tam giác vuông cân (VMO 2016).
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoHomothety{ center = I, ratio = 2.0, object = cIn, id = cScaled }
  \GeoRotation{ center = O, angle = 90, object = A, id = A_rot }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.4.5. [Xác thực] Chiếu Vuông Góc, Đối Xứng Trục & Điểm Trên Tia Theo Khoảng Cách
* **(a) Hiện trạng & Cơ chế lỗi:** FastGeo v1.0 có các lệnh rời rạc nhưng thiếu tính nhất quán về cú pháp key-value (lúc dùng `point`, lúc dùng `through`).
* **(b) Bối cảnh xuất hiện & Tác động:** Gặp trong 100% các bài toán VMO.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoProjection{ point = P, line = lineD, id = P_proj }
  \GeoReflectLine{ point = P, axis = lineD, id = P_refl }
  \GeoPointOnRay{ from = A, through = B, distance = 4.5, id = M }
  ```
* **(d) Trạng thái:** `[XÁC THỰC THỰC NGHIỆM]`.

#### 2.4.6. [Dự đoán] Điểm Chia Đoạn Thẳng Theo Tỷ Số Đại Số k
* **(a) Hiện trạng & Cơ chế lỗi:** Dựng điểm $M$ trên đường thẳng $AB$ thỏa mãn $\vec{MA} = k \vec{MB}$ ($k \neq 1$).
* **(b) Bối cảnh xuất hiện & Tác động:** Dựng tâm tỉ cự hai điểm, trung điểm ($k = -1$), trọng tâm ($k = -2$).
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoDivideSegment{ point1 = A, point2 = B, ratio = -0.5, id = M }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.4.7. [Dự đoán] Phép Đồng Dạng Thuận & Tâm Vị Tự Quay (Spiral Similarity Center)
* **(a) Hiện trạng & Cơ chế lỗi:** Phép đồng dạng thuận (Spiral Similarity) là tích của một phép vị tự tâm $S$ tỉ số $k > 0$ và một phép quay quanh tâm $S$ góc $\theta$:
  $Z \mapsto S + k e^{i\theta} (Z - S)$
  Trong hình học Olympic, khi có hai đoạn thẳng định hướng $AB$ và $CD$ không song song và không bằng nhau, luôn tồn tại duy nhất một tâm vị tự quay $S$ biến đoạn $AB$ thành đoạn $CD$. FastGeo hiện tại hoàn toàn thiếu thuật toán tự động giải tìm tọa độ tâm $S$.
* **(b) Bối cảnh xuất hiện & Tác động:**
  * **Định lý Miquel về hai đoạn thẳng:** Tâm vị tự quay $S$ chính là giao điểm khác $M$ của hai đường tròn ngoại tiếp $\triangle MAC$ và $\triangle MBD$, với $M = AB \cap CD$.
  * Là chìa khóa giải quyết các bài toán đồng dạng trong các kỳ thi IMO (IMO 2005 Bài 5) và VMO (VMO 2016, 2011).
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoSpiralCenter{ segment1 = {A, B}, segment2 = {C, D}, id = S_spiral, ratio = k_sim, angle = theta_sim }
  \GeoSpiralSimilarity{ center = S, ratio = k, angle = theta, object = P, id = P_prime }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.4.8. [Dự đoán] Phép Tịnh Tiến Vector & Phép Đối Xứng Tâm (Translation & Point Reflection)
* **(a) Hiện trạng & Cơ chế lỗi:**
  * **Phép tịnh tiến theo vector $\vec{v}$:** Biến điểm $P$ thành $P'$ thỏa mãn $\vec{PP'} = \vec{v}$.
  * **Phép đối xứng qua tâm $I$ (Point Reflection):** Biến điểm $P$ thành $P'$ sao cho $I$ là trung điểm của $PP'$ (tương đương phép vị tự tâm $I$ tỉ số $k = -1$).
* **(b) Bối cảnh xuất hiện & Tác động:**
  * Thường dùng khi dời hình trong các bài toán hình bình hành, lục giác đối xứng tâm (VMO 2026, 2020, 2016).
  * Hiện tại người dùng phải tự cộng trừ tọa độ thủ công bằng PGFMath.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoTranslation{ vector = {dx, dy}, object = P, id = P_trans }
  \GeoReflectPoint{ point = P, center = I, id = P_symm }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.4.9. [Dự đoán] Hàng Điểm Điều Hòa Trên Đường Chéo Tứ Giác Toàn Phần & Tam Giác Cực Tự Đối
* **(a) Hiện trạng & Cơ chế lỗi:**
  * Một tứ giác toàn phần (Complete Quadrilateral) được tạo bởi 4 đường thẳng cắt nhau đôi một tại 6 đỉnh và có 3 đường chéo.
  * **Định lý Điều hòa Tứ giác Toàn phần:** Trên mỗi đường chéo, hai đỉnh của tứ giác toàn phần và hai giao điểm với hai đường chéo còn lại luôn lập thành một **Hàng điểm điều hòa**!
  * **Tam giác Cực Tự Đối (Self-Polar Triangle):** Tam giác tạo bởi 3 đường chéo của tứ giác toàn phần nội tiếp một đường tròn $(O)$ có tính chất: mỗi đỉnh là cực của cạnh đối diện đối với $(O)$!
* **(b) Bối cảnh xuất hiện & Tác động:** Nền tảng của phương pháp đối cực trong việc chứng minh đồng quy và thẳng hàng tại VMO 2017, 2014, 2011.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoCompleteQuadrilateral{
    lines = {L1, L2, L3, L4},
    diagonals = {diag1, diag2, diag3},
    diagonal-triangle = triSelfPolar
  }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.4.10. [Dự đoán] Định Lý Desargues & Trục Phối Cảnh Của Hai Tam Giác (Perspectrix & Homology)
* **(a) Hiện trạng & Cơ chế lỗi:**
  * Hai tam giác $\triangle ABC$ và $\triangle A'B'C'$ được gọi là **phối cảnh xuyên tâm (Perspective from a Point)** nếu 3 đường nối đỉnh $AA', BB', CC'$ đồng quy tại một điểm $S$ (Tâm phối cảnh - Center of Homology).
  * **Định lý Desargues:** Hai tam giác phối cảnh xuyên tâm khi và chỉ khi chúng **phối cảnh qua trục (Perspective from a Line)**: các giao điểm của các cặp cạnh tương ứng $X = BC \cap B'C', Y = CA \cap C'A', Z = AB \cap A'B'$ **luôn luôn thẳng hàng trên một đường thẳng gọi là Trục phối cảnh (Perspectrix / Desargues Line)**!
* **(b) Bối cảnh xuất hiện & Tác động:** Trụ cột của hình học xạ ảnh, xuất hiện trong mọi bài toán cevian và đối trung nâng cao.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoDesarguesAxis{
    triangle1 = ABC, triangle2 = A'B'C',
    perspective-center = S,
    id = lineDesargues, axis-points = {X, Y, Z}
  }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.4.11. [Dự đoán] Định Lý Pappus & Định Lý Pascal (Lục Giác Nội Tiếp Conic / Đường Tròn)
* **(a) Hiện trạng & Cơ chế lỗi:**
  * **Định lý Pappus:** Cho 3 điểm $A, B, C$ nằm trên đường thẳng $d_1$ và 3 điểm $D, E, F$ nằm trên đường thẳng $d_2$. Giao điểm các cặp đường chéo $X = AF \cap CD, Y = AE \cap BD, Z = BF \cap CE$ luôn thẳng hàng trên một đường thẳng.
  * **Định lý Pascal:** Sáu điểm $A, B, C, D, E, F$ cùng nằm trên một đường tròn (hoặc một đường conic bất kỳ). Khi đó các giao điểm của các cạnh đối diện của lục giác $ABCDEF$:
    $P = AB \cap DE, \quad Q = BC \cap EF, \quad R = CD \cap FA$
    **luôn luôn thẳng hàng trên Đường thẳng Pascal (Pascal Line)!**
* **(b) Bối cảnh xuất hiện & Tác động:** Vũ khí hàng đầu để chứng minh thẳng hàng trong các cấu hình 6 điểm đồng viên trong đề thi VMO và TST.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoPascalLine{
    hexagon = {A, B, C, D, E, F},
    id = linePascal, collinear-intersections = {P, Q, R}
  }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.4.12. [Dự đoán] Tâm Vị Tự Trong / Ngoài Của Hai Đường Tròn & Định Lý Monge - D'Alembert
* **(a) Hiện trạng & Cơ chế lỗi:**
  * Cho hai đường tròn không đồng tâm $(O_1, R_1)$ và $(O_2, R_2)$.
  * **Tâm vị tự ngoài ($S_{\text{ext}}$):** Biến $(O_1) \mapsto (O_2)$ theo tỉ số $+R_2 / R_1$:
    $\vec{S_{\text{ext}}} = \frac{R_2 \vec{O_1} - R_1 \vec{O_2}}{R_2 - R_1}$
  * **Tâm vị tự trong ($S_{\text{int}}$):** Biến $(O_1) \mapsto (O_2)$ theo tỉ số $-R_2 / R_1$:
    $\vec{S_{\text{int}}} = \frac{R_2 \vec{O_1} + R_1 \vec{O_2}}{R_2 + R_1}$
  * **Định lý Monge - D'Alembert:** Cho 3 đường tròn phân biệt trong mặt phẳng. **Ba tâm vị tự ngoài của 3 cặp đường tròn luôn luôn thẳng hàng trên một đường thẳng!**
* **(b) Bối cảnh xuất hiện & Tác động:** Nền tảng của lý thuyết tiếp tuyến chung và định lý tiếp xúc Soddy.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoHomothetyCenters{ circle1 = c1, circle2 = c2, external = S_ext, internal = S_int }
  \GeoMongeLine{ circle1 = c1, circle2 = c2, circle3 = c3, id = lineMonge }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 2.4.13. [Dự đoán] Biến Đổi Nghịch Đảo Đại Số Của Đường Tròn & Đường Thẳng (Inversive Mapping)
* **(a) Hiện trạng & Cơ chế lỗi:**
  * Phép nghịch đảo cực $O$, phương tích $k = R^2$ biến đường tròn $(C, r)$ không đi qua cực $O$ thành đường tròn $(C', r')$:
    $\vec{C'} = \vec{O} + \frac{k}{d^2 - r^2} (\vec{C} - \vec{O}), \quad r' = \frac{k}{|d^2 - r^2|} r$
    với $d = OC$.
  * Biến đường tròn đi qua cực $O$ thành đường thẳng vuông góc với đường nối tâm $OC$.
  * Biến đường thẳng không qua cực thành đường tròn đi qua cực $O$.
* **(b) Bối cảnh xuất hiện & Tác động:** Cho phép biến các bài toán tiếp xúc đa đường tròn phức tạp thành các bài toán song song hoặc tiếp xúc đường thẳng đơn giản hơn rất nhiều.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoInversionCircle{ center = O, power = R^2, circle = cIn, id = cOut, target-center = C_prime, target-radius = r_prime }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.


---

## 4. TRỤC III: ĐO ĐẠC ĐỊNH LƯỢNG, HỆ PHƯƠNG TÍCH & VỊ TỪ KIỂM CHỨNG (Metrics, Radical Engine & Logic Predicates)

```
+-----------------------------------------------------------------------------------+
|          ĐO ĐẠC, PHƯƠNG TÍCH & VỊ TỪ HÌNH HỌC: PHÂN HẠNG 5 NHÓM ĐỒNG BỘ           |
+------------------------------------+----------------------------------------------+
| Nhóm Chức Năng Toán Học            | Danh Mục Đối Tượng & Macro Chuẩn Hóa         |
+------------------------------------+----------------------------------------------+
| Nhóm 3.1: Đo Đạc Hình Học Căn Bản | - Khoảng cách Euclid hai điểm                |
|           & Diện Tích Đa Giác      | - Số đo góc (độ & radian)                    |
|                                    | - Diện tích đa giác theo công thức Gauss     |
+------------------------------------+----------------------------------------------+
| Nhóm 3.2: Hệ Phương Tích &        | - Phương tích điểm đối với đường tròn        |
|           Hệ Trục Đẳng Phương      | - Độ dài tiếp tuyến từ điểm ngoài            |
|                                    | - Trục đẳng phương của 2 đường tròn          |
|                                    | - Tâm đẳng phương của 3 đường tròn           |
+------------------------------------+----------------------------------------------+
| Nhóm 3.3: Hệ Tọa Độ Tỉ Cự         | - Chuyển đổi Descartes <-> Barycentric       |
|           & Tam Tuyến              | - Tọa độ tam tuyến (Trilinear)               |
+------------------------------------+----------------------------------------------+
| Nhóm 3.4: Bộ Vị Từ Logic           | - Vị từ tuyến tính: Thẳng hàng, Đồng quy,    |
|           Kiểm Chứng Hình Học      |   Song song, Vuông góc                       |
|                                    | - Vị từ phi tuyến: Đồng viên, Tiếp xúc,      |
|                                    |   Đồng dạng                                  |
+------------------------------------+----------------------------------------------+
| Nhóm 3.5: Khảo Sát Quỹ Tích       | - Bộ quét tham số tìm min/max                |
|           & Tối Ưu Cực Trị         | - Lấy mẫu đường cong quỹ tích                |
+------------------------------------+----------------------------------------------+
```

---

### Nhóm 3.1: Đo Đạc Hình Học Căn Bản & Diện Tích Đa Giác (Basic Metrics & Polygon Area)

#### 3.1.1. [Xác thực] Đo Đạc Khoảng Cách & Góc (\GeoDistance, \GeoAngle)
* **(a) Hiện trạng & Cơ chế lỗi:** `fastgeo.sty` có tính năng đo khoảng cách và góc nhưng chỉ in ra dạng chuỗi văn bản unexpandable. Người dùng không thể gán kết quả đo trực tiếp vào một biến số thực `\fp` để dùng cho các phép toán tiếp theo.
* **(b) Bối cảnh xuất hiện & Tác động:** Gặp tại 100% các bài toán kiểm tra đẳng thức độ dài hoặc so sánh góc (VMO 2026, 2024, 2013).
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * Hỗ trợ lưu trữ giá trị số thực thuần túy:
    ```latex
    \GeoDistance{ point1 = A, point2 = B, id = distAB } % Gán vào biến distAB
    \GeoAngle{ points = {A, B, C}, unit = deg, id = angleB } % Góc ABC theo độ
    ```
* **(d) Trạng thái:** `[XÁC THỰC THỰC NGHIỆM]`.

#### 3.1.2. [Xác thực] Diện Tích Đa Giác Bất Kỳ Theo Tọa Độ Gauss (\GeoPolygonArea)
* **(a) Hiện trạng & Cơ chế lỗi:** Hiện tại thư viện chỉ có công thức Heron cho tam giác (`\GeoTriangleArea`). Đối với tứ giác lồi bất kỳ hoặc đa giác $n$ cạnh, người dùng phải tự chia nhỏ hình thành các tam giác rời rạc và cộng dồn diện tích.
* **(b) Bối cảnh xuất hiện & Tác động:** Xuất hiện tại VMO 2022 (tứ giác lồi), VMO 2012, 2010.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * Áp dụng thuật toán dây giày (Shoelace Formula / Gauss Area Formula):
    $$S = \frac{1}{2} \left| \sum_{i=1}^n (x_i y_{i+1} - x_{i+1} y_i) \right|$$
  * Cú pháp chuẩn hóa:
    ```latex
    \GeoPolygonArea{ vertices = {A, B, C, D}, id = areaABCD }
    ```
* **(d) Trạng thái:** `[XÁC THỰC THỰC NGHIỆM]` (VMO 2022, 2012).

---

### Nhóm 3.2: Hệ Phương Tích, Trục Đẳng Phương & Tâm Đẳng Phương (Radical System & Circle Power)

#### 3.2.1. [Dự đoán] Phương Tích Của Điểm Đối Với Đường Tròn & Độ Dài Tiếp Tuyến
* **(a) Hiện trạng & Cơ chế lỗi:** Phương tích của điểm $P$ đối với đường tròn $(O, R)$ là đại lượng vô hướng định hướng:
  $$\mathcal{P}_{P/(O)} = PO^2 - R^2$$
  FastGeo v1.0 hoàn toàn thiếu engine tính toán phương tích, khiến việc kiểm tra vị trí tương đối (trong, trên, ngoài đường tròn) trở nên thủ công.
* **(b) Bối cảnh xuất hiện & Tác động:** Đây là nền tảng để giải các bài toán về trục đẳng phương, cát tuyến và tiếp tuyến trong toàn bộ các đề thi VMO.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoPower{ point = P, circle = cO, id = powP }
  \GeoTangentLength{ point = P, circle = cO, id = lenTan } % Trả về sqrt(PO^2 - R^2) khi PO >= R
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 3.2.2. [Dự đoán] Trục Đẳng Phương của 2 Đường Tròn & Tâm Đẳng Phương của 3 Đường Tròn
* **(a) Hiện trạng & Cơ chế lỗi:**
  * **Trục đẳng phương (Radical Axis):** Tập hợp các điểm có cùng phương tích đối với hai đường tròn $(O_1, R_1)$ và $(O_2, R_2)$. Trục đẳng phương luôn vuông góc với đường nối tâm $O_1 O_2$.
  * **Tâm đẳng phương (Radical Center):** Giao điểm của 3 trục đẳng phương tạo bởi 3 đường tròn không đồng tâm.
* **(b) Bối cảnh xuất hiện & Tác động:** Xuất hiện tại VMO 2023, 2018, 2014, 2009. Hiện tại người dùng phải tự lập phương trình đường thẳng giao tuyến bằng tay.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoRadicalAxis{ circle1 = c1, circle2 = c2, id = radAxis12 }
  \GeoRadicalCenter{ circle1 = c1, circle2 = c2, circle3 = c3, id = radCenter }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

---

### Nhóm 3.3: Hệ Tọa Độ Chuyên Dụng Tỉ Cự & Tam Tuyến (Barycentric & Trilinear Coordinates)

#### 3.3.1. [Dự đoán] Bộ Chuyển Đổi Hai Chiều Descartes <-> Tỉ Cự & Tam Tuyến
* **(a) Hiện trạng & Cơ chế lỗi:** Phương pháp tọa độ tỉ cự (Barycentric Coordinates) là phương pháp đại số mạnh mẽ nhất trong giải toán Olympic hình học hiện đại. Một điểm $P$ đối với tam giác quy chiếu $ABC$ được biểu diễn bằng bộ 3 số $(u : v : w)$ với $u + v + w = 1$:
  $$\vec{P} = u\vec{A} + v\vec{B} + w\vec{C}$$
* **(b) Bối cảnh xuất hiện & Tác động:** Cho phép người dùng nhập trực tiếp tọa độ của các tâm đặc biệt từ bảng Kimberly (như $I = (a : b : c)$, $G = (1 : 1 : 1)$, $K = (a^2 : b^2 : c^2)$) mà không cần tính giải tích Descartes phức tạp.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoPointBarycentric{ triangle = ABC, coords = {a^2, b^2, c^2}, id = K }
  \GeoToBarycentric{ triangle = ABC, point = P, id = coordsP }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

---

### Nhóm 3.4: Bộ Vị Từ Logic Kiểm Chứng Hình Học Đầy Đủ (Geometric Predicates Suite)

#### 3.4.1. [Xác thực & Dự đoán] Vị Từ Tuyến Tính & Đồng Quy: Thẳng hàng, Đồng quy, Song song, Vuông góc
* **(a) Hiện trạng & Cơ chế lỗi:** Người dùng cần kiểm tra tính đúng đắn của các mệnh đề hình học mà không cần tự tính định thức giải tích. FastGeo v1.0 thiếu hầu hết các macro vị từ có điều kiện rẽ nhánh `\ifthenelse`.
* **(b) Bối cảnh xuất hiện & Tác động:** Dùng để kiểm tra nghiệm bài toán, hỗ trợ viết lời giải tự động hoặc tạo bài tập trắc nghiệm hình học.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoIfCollinear{A, B, C}{ <nhánh đúng> }{ <nhánh sai> }
  \GeoIfConcurrent{L1, L2, L3}{ <nhánh đúng> }{ <nhánh sai> }
  \GeoIfParallel{L1, L2}{ <nhánh đúng> }{ <nhánh sai> }
  \GeoIfPerpendicular{L1, L2}{ <nhánh đúng> }{ <nhánh sai> }
  ```
* **(d) Trạng thái:** `[XÁC THỰC THỰC NGHIỆM & DỰ ĐOÁN MỞ RỘNG]`.

#### 3.4.2. [Xác thực & Dự đoán] Vị Từ Phi Tuyến & Tiếp Xúc: Đồng viên, Tiếp xúc, Đồng dạng
* **(a) Hiện trạng & Cơ chế lỗi:** Kiểm tra 4 điểm có cùng nằm trên một đường tròn hay không ($|\det M| < \epsilon$), hai đường cong có tiếp xúc nhau hay không ($d(O, line) = R$ hoặc $O_1 O_2 = R_1 \pm R_2$).
* **(b) Bối cảnh xuất hiện & Tác động:** Kiểm chứng các bài toán tứ giác nội tiếp, định lý Feuerbach (tiếp xúc trong/ngoài) trong VMO 2025, 2021, 2015.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoIfConcyclic{A, B, C, D}{ <4 điểm đồng viên> }{ <không đồng viên> }
  \GeoIfTangent{circle1 = c1, circle2 = c2}{ <tiếp xúc> }{ <không tiếp xúc> }
  \GeoIfSimilar{tri1 = ABC, tri2 = DEF}{ <đồng dạng> }{ <không đồng dạng> }
  ```
* **(d) Trạng thái:** `[XÁC THỰC THỰC NGHIỆM & DỰ ĐOÁN MỞ RỘNG]`.

---

### Nhóm 3.5: Khảo Sát Quỹ Tích & Tối Ưu Cực Trị (Locus & Optimization Engine)

#### 3.5.1. [Xác thực & Dự đoán] Quét Tham Số Tối Ưu Cực Trị & Dò Tìm Quỹ Tích
* **(a) Hiện trạng & Cơ chế lỗi:** Các bài toán tìm giá trị lớn nhất, nhỏ nhất (VMO 2026, VMO 2022) hoặc quỹ tích điểm (VMO 2013, 2010) đòi hỏi phải khảo sát một điểm di động $M(t)$ trên một cung tròn hoặc đoạn thẳng với tham số $t \in [a, b]$.
* **(b) Bối cảnh xuất hiện & Tác động:** FastGeo hiện tại không có bộ quét tham số tự động (Parameter Sweeper) để tìm nghiệm xấp xỉ cực trị hoặc vẽ đường cong quỹ tích.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoSweepParameter[samples = 100]{
    variable = t, range = {0, 1},
    point = { id = M, curve = segmentBC, param = t },
    target = \GeoDistance{A, M},
    find = min, result-param = t_opt, result-value = minVal
  }
  \GeoLocus[samples = 60]{ variable = t, range = {0, 360}, point = P(t), id = locusPath }
  ```
* **(d) Trạng thái:** `[XÁC THỰC THỰC NGHIỆM & DỰ ĐOÁN MỞ RỘNG]` (VMO 2026, 2022, 2013, 2010).

---

## 5. TRỤC IV: TẦNG KỸ THUẬT HIỂN THỊ TIKZ, KÝ HIỆU & BỐ CỤC ĐỒ HỌA (Rendering Pipeline & Visual Semantics)

```
+-----------------------------------------------------------------------------------+
|            TẦNG HIỂN THỊ ĐỒ HỌA FASTGEO: PHÂN HẠNG 4 NHÓM ĐỒNG BỘ                  |
+------------------------------------+----------------------------------------------+
| Nhóm Chức Năng Hiển Thị            | Danh Mục Công Cụ & Macro Chuẩn Hóa           |
+------------------------------------+----------------------------------------------+
| Nhóm 4.1: Bố Trí Nhãn & Typography| - Giải thuật vật lý lực đẩy (Force-Directed) |
|                                    | - Tránh đè nhãn điểm trong cụm dày đặc       |
+------------------------------------+----------------------------------------------+
| Nhóm 4.2: Ký Hiệu Hình Học         | - Đánh dấu góc vuông tự động xoay vector     |
|           Quy Chuẩn Tự Động        | - Đánh dấu đoạn thẳng bằng nhau (vạch đơn/kép)|
|                                    | - Đánh dấu cung góc bằng nhau                |
+------------------------------------+----------------------------------------------+
| Nhóm 4.3: Hộp Bao Thích Ứng        | - Khung cắt thích ứng Convex Hull            |
|           & Cắt Xén Tự Động        | - Auto-Clip bảo vệ trang tài liệu LaTeX      |
+------------------------------------+----------------------------------------------+
| Nhóm 4.4: Phân Tầng Z-Index        | - Pipeline 4 lớp: Lớp nền -> Phụ -> Chính -> |
|           & Chuẩn Hóa Chú Giải     |   Lớp đỉnh điểm nút & Nhãn văn bản           |
|                                    | - Hộp chú giải chuẩn hóa độc lập phía dưới   |
+------------------------------------+----------------------------------------------+
```

---

### Nhóm 4.1: Xử Lý Nhãn & Tránh Xung Đột Typography (Label Placement & Typography)

#### 4.1.1. [Xác thực] Xung Đột Nhãn Điểm & Giải Thuật Lực Đẩy (Force-Directed Repulsion)
* **(a) Hiện trạng & Cơ chế lỗi:** Trong các bài toán có mật độ điểm dày đặc (như cụm điểm trực tâm, chân đường cao, trung điểm trong VMO 2025, 2024, 2020), các nhãn chữ cái in hoa ($A, B, C, H, M$) thường xuyên bị vẽ đè lên nhau hoặc bị các đường thẳng cắt ngang qua thân chữ. FastGeo hiện tại chỉ hỗ trợ các vị trí neo thô sơ (`above`, `below`, `left`, `right`).
* **(b) Bối cảnh xuất hiện & Tác động:** Gặp ở 100% các ví dụ thực nghiệm. Người dùng phải tinh chỉnh thủ công góc neo bằng tay (`above left = 2pt`) vô cùng tốn thời gian.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * Tích hợp giải thuật vật lý lực đẩy (Force-Directed Repulsion Layout): Mỗi nhãn chữ được coi như một điện tích cùng dấu đẩy nhau và bị các đường thẳng đẩy ra xa, tự động tìm góc neo tối ưu không có vật cản.
  * Cú pháp chuẩn hóa:
    ```latex
    \GeoAutoLabel[repulsion = 1.2, padding = 3pt]{ points = {A, B, C, H, M, D, E} }
    ```
* **(d) Trạng thái:** `[XÁC THỰC THỰC NGHIỆM]` (Toàn bộ 22 ví dụ).

---

### Nhóm 4.2: Ký Hiệu Quy Chuẩn Hình Học Tự Động (Standard Geometric Annotations)

#### 4.2.1. [Dự đoán] Ký Hiệu Góc Vuông Tự Động Xoay (\GeoMarkRightAngle)
* **(a) Hiện trạng & Cơ chế lỗi:** Ký hiệu góc vuông trong hình học là một hình vuông nhỏ kích thước cố định tại đỉnh góc vuông. Trong TikZ, người dùng phải tự tính vector chỉ phương của 2 cạnh để xoay hình vuông đúng hướng.
* **(b) Bối cảnh xuất hiện & Tác động:** Mọi bài toán chứa đường cao, tiếp tuyến vuông góc bán kính (VMO 2024, 2020, 2017).
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * Tự động xoay theo hai vector đơn vị của cạnh:
    ```latex
    \GeoMarkRightAngle[size = 0.25cm, fill = gray!20]{ points = {A, H_A, B} }
    ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 4.2.2. [Dự đoán] Ký Hiệu Đoạn Thẳng & Cung Góc Bằng Nhau (\GeoMarkEqualSegments, \GeoMarkEqualAngles)
* **(a) Hiện trạng & Cơ chế lỗi:** Ký hiệu gạch chéo (1 gạch, 2 gạch, chữ thập, hình ziczac) lên các đoạn thẳng bằng nhau (như các cạnh tam giác cân, các đoạn tiếp tuyến bằng nhau) hoặc cung tròn kép đánh dấu các góc bằng nhau.
* **(b) Bối cảnh xuất hiện & Tác động:** Cần thiết cho tính trực quan của bản vẽ sư phạm và đề thi chuẩn quốc tế.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoMarkEqualSegments[mark = ||, size = 3pt]{ segments = {{A, B}, {A, C}} }
  \GeoMarkEqualAngles[mark = double-arc]{ angles = {{B, A, D}, {D, A, C}} }
  ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

---

### Nhóm 4.3: Hộp Bao Thích Ứng & Cắt Xén Tự Động (Adaptive Viewport & Auto-Clipping)

#### 4.3.1. [Dự đoán] Khung Cắt Auto-Clip Chống Tràn Trang (\GeoAutoClip)
* **(a) Hiện trạng & Cơ chế lỗi:** Khi kẻ các đường phân giác ngoài, tiếp tuyến hoặc cát tuyến kéo dài, các giao điểm có thể văng ra rất xa (tọa độ lên tới $x = 50\text{cm}$). Trình biên dịch TikZ sẽ tự động mở rộng hộp bao (Bounding Box) của hình vẽ, khiến hình vẽ bị co cụm lại thành một chấm nhỏ hoặc tràn ra ngoài mép trang giấy PDF.
* **(b) Bối cảnh xuất hiện & Tác động:** Xuất hiện thường trực khi vẽ đường thẳng Menelaus ngoại phân giác hoặc giao điểm cát tuyến ngoài (VMO 2025, 2014, 2010).
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * Tự động tính bao lồi (Convex Hull) của tập hợp các đối tượng trọng tâm (tam giác, đường tròn chính) và tự động thiết lập lệnh `\clip` thích ứng với biên an toàn:
    ```latex
    \GeoAutoClip[padding = 0.6cm, keep-aspect-ratio = true]
    ```
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

---

### Nhóm 4.4: Phân Tầng Đồ Họa Z-Index & Chuẩn Hóa Chú Giải (Layering Pipeline & Presentation)

#### 4.4.1. [Dự đoán] Pipeline 4 Lớp Đồ Họa Z-Index Chuẩn Hóa
* **(a) Hiện trạng & Cơ chế lỗi:** Trong TikZ, đối tượng nào được gọi lệnh `\draw` sau sẽ đè lên đối tượng trước. Khi vẽ các miền diện tích tô màu mờ hoặc đường tròn đậm nét, màu nền thường đè lên các đường gióng phụ và đè lấp nhãn điểm.
* **(b) Bối cảnh xuất hiện & Tác động:** Làm xấu bản vẽ trong các bài toán cần tô màu tam giác diện tích (VMO 2022, 2012).
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  * Thiết lập cấu trúc phân tầng 4 lớp đồ họa tự động (Z-Index Pipeline):
    1. **Layer 0 (Background / Fill Layer):** Tô màu diện tích đa giác, hình tròn mờ (opacity $0.1 - 0.2$).
    2. **Layer 1 (Auxiliary Construction Layer):** Các đường gióng đứt nét, đường nối phụ, trục đối xứng.
    3. **Layer 2 (Main Geometry Layer):** Các cạnh tam giác chính, đường tròn ngoại tiếp, cát tuyến chính.
    4. **Layer 3 (Foreground / Typography Layer):** Các chấm tròn điểm nút, ký hiệu góc vuông và toàn bộ nhãn văn bản.
* **(d) Trạng thái:** `[DỰ ĐOÁN MỞ RỘNG]`.

#### 4.4.2. [Xác thực] Chuẩn Hóa Hộp Chú Giải Độc Lập Phía Dưới Hình Vẽ (\GeoPrintLegend)
* **(a) Hiện trạng & Cơ chế lỗi:** Khi người dùng muốn in bảng số liệu tọa độ, độ dài cạnh hoặc bán kính đường tròn bên cạnh hoặc phía dưới hình vẽ, FastGeo v1.0 buộc người dùng phải tự lồng một khối TikZ node hoặc bảng `tabular` thủ công.
* **(b) Bối cảnh xuất hiện & Tác động:** Gặp ở toàn bộ 22 ví dụ khi trình bày báo cáo trực quan.
* **(c) Quy chuẩn Xử lý & Cú pháp FastGeo v2.0:**
  ```latex
  \GeoPrintLegend[
    position = bottom,
    columns = {name, coords, length},
    style = modern-table
  ]
  ```
* **(d) Trạng thái:** `[XÁC THỰC THỰC NGHIỆM]`.

---

## 6. BẢNG MA TRẬN TỔNG HỢP & PHÂN LOẠI ĐỒNG BỘ 36 HẠNG MỤC

Bảng dưới đây đồng bộ hóa toàn bộ 36 khuyết tật đã được kiểm chứng thực nghiệm và dự đoán ngoại suy, phân loại theo đúng 4 Trục Trọng tâm Kiến trúc:

| Trục Kiến Trúc | Phân Nhóm Chức Năng | Đề Mục / Khiếm Khuyết Chi Tiết | Trạng Thái Đánh Giá | Mức Độ Nghiêm Trọng | Khả Năng Xuất Hiện Trong VMO/IMO | Cơ Chế Xử Lý Đồng Bộ Trong FastGeo v2.0 |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| **TRỤC I: HẠ TẦNG & PARSER** | **1.1. Token & Parser** | Lỗi mở rộng token trong \GeoSolve | ❌ Đã xác thực | Cực kỳ nghiêm trọng | 100% | Sử dụng \tl_replace_all và đặc tả mở rộng :Nne |
| | | Crash khi ID chứa dấu gạch dưới `_` | ❌ Đã xác thực | Nghiêm trọng | 100% | Bộ làm sạch ID Sanitizer khử ký tự subscript TeX |
| | | Crash khi ID chứa dấu phẩy trên `'` | ⚠️ Dự đoán mở rộng | Nghiêm trọng | 90% | Chuyển đổi `'` thành token nội bộ __PRIME__ |
| | | Xung đột dấu phẩy trong `l3keys` | ⚠️ Dự đoán mở rộng | Trung bình | 70% | Bộ bóc tách cú pháp đa tầng bảo vệ ngoặc nhọn |
| | | Bất tương thích \GeoPrint với TikZ | ❌ Đã xác thực | Nghiêm trọng | 100% | Cung cấp macro số thực thuần túy \GeoVal |
| | **1.2. Scoping & Memory** | Thiếu không gian tên & cô lập phạm vi | ⚠️ Dự đoán mở rộng | Trung bình | 80% | Cơ chế \begin{GeoScope} và \GeoClearWorkspace |
| | | Rò rỉ bộ nhớ & Tràn bảng băm | ⚠️ Dự đoán mở rộng | Cao | 60% | Thu hồi bộ nhớ và lưu trữ dạng bảng băm \prop |
| | **1.3. Số học & Đại số** | Suy biến số học & Chia cho 0 | ⚠️ Dự đoán mở rộng | Cao | 75% | Bộ lọc ngưỡng sai số $\epsilon = 10^{-7}$ và suy biến mềm |
| | | Thiếu dạng căn thức đại số (Surds) | ❌ Đã xác thực | Trung bình | 85% | Tích hợp bộ nhận dạng đại số bán biểu tượng |
| **TRỤC II: DỰNG HÌNH & TOPOLOGY** | **2.1. Cấu trúc Tam giác** | Hệ thống Chân 3 đường cao & Tam giác trực phân | ✨ Yêu cầu bổ sung | Cao | 95% | Dựng đồng thời Ha, Hb, Hc và macro \GeoOrthicTriangle |
| | | Chân phân giác trong/ngoài & Menelaus | ✨ Yêu cầu bổ sung | Cực kỳ cao | 95% | Vector tỉ cự chân phân giác và trục ngoại phân giác |
| | | 3 Đường tròn bàng tiếp & 6 tiếp điểm | ✨ Yêu cầu bổ sung | Cực kỳ cao | 90% | Tọa độ tâm Ia, Ib, Ic, bán kính ra, rb, rc và 6 tiếp điểm |
| | | Đường tròn ngoại tiếp qua 3 điểm tự do | ❌ Đã xác thực | Nghiêm trọng | 100% | Giải định thức ma trận bậc 3 tìm tâm O và bán kính R |
| | | Đường tròn nội tiếp & 3 tiếp điểm cạnh | ❌ Đã xác thực | Cao | 95% | Tự động xuất đồng thời tâm I, bán kính r và tiếp điểm |
| | | Đường tròn 9 điểm Euler | ⚠️ Dự đoán mở rộng | Trung bình | 80% | Dựng tâm N9, bán kính R/2 và 9 điểm đặc biệt |
| | | Chân trung tuyến & Tam giác trung bình | ⚠️ Dự đoán mở rộng | Cao | 95% | Dựng Ma, Mb, Mc và macro \GeoMedialTriangle |
| | | 3 Trung trực & Tam giác phản trung bình | ⚠️ Dự đoán mở rộng | Cao | 85% | Dựng trung trực và \GeoAnticomplementaryTriangle |
| | | Tam giác bàn đạp (Pedal) & Euler area | ⚠️ Dự đoán mở rộng | Cực kỳ cao | 90% | Macro \GeoPedalTriangle và tính diện tích Euler |
| | | Tam giác Cevian & Trục Ceva (Trilinear) | ⚠️ Dự đoán mở rộng | Cực kỳ cao | 90% | Dựng tam giác Cevian và Trục Ceva Desargues |
| | | Tam giác Intouch & Tam giác Extouch | ⚠️ Dự đoán mở rộng | Cao | 90% | Dựng tam giác tiếp xúc nội/bàng và điểm Gergonne/Nagel |
| | | Đường thẳng Euler: Trục tứ tâm H-N9-G-O | ⚠️ Dự đoán mở rộng | Cực kỳ cao | 95% | Macro \GeoEulerLine và kiểm soát tam giác đều suy biến |
| | | Điểm, góc và đường tròn Brocard | ⚠️ Dự đoán mở rộng | Cao | 85% | Tính góc Brocard omega, 2 điểm Brocard và đường tròn OK |
| | | Splitters, Cleavers & Đường tròn Spieker | ⚠️ Dự đoán mở rộng | Trung bình | 80% | Phân chia chu vi, tâm Spieker X10 và đường tròn Spieker |
| | **2.2. Phi Tuyến & Conic** | Dựng Cát tuyến bất kỳ từ 1 điểm đến đ.tròn | ✨ Yêu cầu bổ sung | Cực kỳ cao | 95% | Hỗ trợ 4 biến thể: góc xoay, định hướng, dây cung, tự do |
| | | Giao điểm Cát tuyến - Đường tròn | ❌ Đã xác thực | Nghiêm trọng | 100% | Giải phương trình bậc 2 có cờ loại trừ nghiệm đã biết |
| | | Tiếp tuyến từ điểm & 4 Tiếp tuyến chung | ❌ Đã xác thực | Cao | 90% | Tự động tìm 2 tiếp tuyến từ điểm và 4 tiếp tuyến 2 đ.tròn |
| | | Đường conic bậc hai qua 5 điểm | ⚠️ Dự đoán mở rộng | Trung bình | 40% | Giải ma trận conic bậc 5 xác định tiêu điểm, đường chuẩn |
| | | Tiếp tuyến tại điểm & Dây cung tiếp điểm | ❌ Đã xác thực | Cao | 95% | Dựng tiếp tuyến vuông góc bán kính và đường đối cực T1T2 |
| | | Dây cung qua điểm & Định lý con bướm | ⚠️ Dự đoán mở rộng | Cao | 85% | Dây cung nhận M làm trung điểm và mô hình Butterfly |
| | | Chùm đường tròn đồng trục (Coaxial) | ⚠️ Dự đoán mở rộng | Cao | 85% | Chùm elliptic, parabolic, hyperbolic và điểm Poncelet |
| | | Đường tròn trực giao & Trực giao chung | ⚠️ Dự đoán mở rộng | Cao | 90% | Kiểm tra điều kiện trực giao và đường tròn tâm đẳng phương |
| | | Bộ giải tiếp xúc Apollonius (CCC, PCC...) | ⚠️ Dự đoán mở rộng | Cực kỳ cao | 85% | 8 nghiệm tiếp xúc Apollonius và định lý Descartes Soddy |
| | | Conic theo tiêu điểm, đường chuẩn, tâm sai | ⚠️ Dự đoán mở rộng | Trung bình | 60% | Dựng elip, hyperbol, parabol theo tỉ số khoảng cách e |
| | | Tiếp tuyến conic & Giao đường thẳng-conic | ⚠️ Dự đoán mở rộng | Trung bình | 65% | Giải hệ phương trình bậc 2 ma trận conic X^T Q X = 0 |
| | | Cung chứa góc nhìn đoạn thẳng alpha | ⚠️ Dự đoán mở rộng | Cao | 90% | Dựng cung tròn quỹ tích góc nhìn alpha và tâm cot(alpha) |
| | **2.3. Olympic Nâng Cao** | Đối trung & Điểm Lemoine K | ⚠️ Dự đoán mở rộng | Cao | 85% | Macro \GeoSymmedian và tỉ cự K = (a^2 : b^2 : c^2) |
| | | Đường tròn Mixtilinear (nội / bàng) | ⚠️ Dự đoán mở rộng | Cực kỳ cao | 80% | Dựng đường tròn tiếp xúc 2 cạnh và tiếp xúc trong/ngoài (O) |
| | | Đường tròn Apollonius & Tucker/Taylor | ⚠️ Dự đoán mở rộng | Trung bình | 70% | Dựng đường tròn tỉ số k và các đường tròn đối song |
| | | Điểm Gergonne & Điểm Nagel | ⚠️ Dự đoán mở rộng | Cao | 85% | Giao điểm 3 đoạn đỉnh nối tiếp điểm nội tiếp / bàng tiếp |
| | | Điểm Miquel tứ giác toàn phần | ⚠️ Dự đoán mở rộng | Cao | 80% | Giao điểm đồng quy 4 đường tròn ngoại tiếp |
| | | Đường thẳng Simson & Steiner | ⚠️ Dự đoán mở rộng | Cao | 85% | Đường thẳng hình chiếu và đường thẳng đối xứng qua cạnh |
| | | Điểm liên hợp đẳng giác & đẳng cự | ⚠️ Dự đoán mở rộng | Cao | 80% | Solver tìm điểm liên hợp P* và P^bullet |
| | | Điểm Fermat-Torricelli & Napoleon | ⚠️ Dự đoán mở rộng | Cực kỳ cao | 85% | Cực tiểu hóa PA+PB+PC và tam giác đều Napoleon |
| | | Cặp điểm Isodynamic S1, S2 | ⚠️ Dự đoán mở rộng | Cao | 80% | Giao điểm 3 đường tròn Apollonius và bàn đạp đều |
| | | Điểm Kosnita Ko & Đối đẳng giác N9 | ⚠️ Dự đoán mở rộng | Cao | 80% | Đồng quy tâm ngoại tiếp 3 tam giác con và đẳng giác N9 |
| | | Điểm Schiffler Sc | ⚠️ Dự đoán mở rộng | Cao | 75% | Giao điểm đồng quy 4 đường thẳng Euler tam giác nội |
| | | Tam giác tiếp tuyến & Trục Lemoine | ⚠️ Dự đoán mở rộng | Cực kỳ cao | 90% | Tam giác phối cảnh tại K và trục đối cực Lemoine Axis |
| | | Đường thẳng Newton tứ giác ngoại tiếp | ⚠️ Dự đoán mở rộng | Cao | 85% | Thẳng hàng 2 trung điểm đường chéo và tâm nội tiếp I |
| | | Định lý Terquem: Vòng tròn cevian đôi | ⚠️ Dự đoán mở rộng | Trung bình | 75% | Đồng quy cevian thứ hai từ vòng tròn cevian ngoại tiếp |
| | **2.4. Biến Hình & Xạ Ảnh** | Phép nghịch đảo qua đường tròn | ⚠️ Dự đoán mở rộng | Cực kỳ cao | 85% | Nghịch đảo điểm thành điểm, đường thẳng thành đường tròn |
| | | Cực & Đường đối cực (Pole / Polar) | ⚠️ Dự đoán mở rộng | Cực kỳ cao | 90% | Chuyển đổi điểm <-> đường thẳng qua ma trận đối cực |
| | | Hàng điểm điều hòa & Chùm điều hòa | ⚠️ Dự đoán mở rộng | Cực kỳ cao | 95% | Dựng điểm liên hợp điều hòa (AB, CD) = -1 |
| | | Phép vị tự tâm I & Phép quay tâm O | ⚠️ Dự đoán mở rộng | Cao | 90% | Toán tử biến hình đối tượng bậc 1 |
| | | Chiếu vuông góc, đối xứng trục, điểm trên tia | ❌ Đã xác thực | Cao | 100% | Chuẩn hóa cú pháp key-value nhất quán |
| | | Điểm chia đoạn theo tỉ số đại số k | ⚠️ Dự đoán mở rộng | Cao | 95% | Dựng điểm vector MA = k MB |
| | | Đồng dạng thuận & Tâm vị tự quay (Spiral) | ⚠️ Dự đoán mở rộng | Cực kỳ cao | 90% | Giải tìm tâm S biến đoạn AB thành CD và phép quay vị tự |
| | | Tịnh tiến vector & Đối xứng qua tâm | ⚠️ Dự đoán mở rộng | Cao | 95% | Dời hình theo vector v và đối xứng điểm qua tâm I |
| | | Điều hòa tứ giác toàn phần & Tam giác cực | ⚠️ Dự đoán mở rộng | Cực kỳ cao | 90% | Hàng điểm điều hòa trên đường chéo và Self-Polar Triangle |
| | | Định lý Desargues: Tâm & Trục phối cảnh | ⚠️ Dự đoán mở rộng | Cực kỳ cao | 95% | Trục phối cảnh Perspectrix của hai tam giác đồng dạng |
| | | Định lý Pappus & Định lý Pascal | ⚠️ Dự đoán mở rộng | Cực kỳ cao | 90% | Đường thẳng Pascal của lục giác nội tiếp conic / đường tròn |
| | | Tâm vị tự trong/ngoài & Monge-D'Alembert | ⚠️ Dự đoán mở rộng | Cao | 85% | 3 Tâm vị tự ngoài của 3 đường tròn luôn thẳng hàng |
| | | Bản đồ nghịch đảo giải tích đường tròn | ⚠️ Dự đoán mở rộng | Cao | 85% | Công thức biến đổi tọa độ tâm C' và bán kính r' |
| **TRỤC III: ĐO ĐẠC & VỊ TỪ** | **3.1. Đo đạc Cơ bản** | Đo khoảng cách và góc thuần số | ❌ Đã xác thực | Cao | 100% | Trả về số thực thuần túy cho phép tái tính toán |
| | | Diện tích đa giác theo công thức Gauss | ❌ Đã xác thực | Cao | 90% | Thuật toán Shoelace cho đa giác lồi n cạnh bất kỳ |
| | **3.2. Hệ Phương Tích** | Phương tích điểm đối với đường tròn | ⚠️ Dự đoán mở rộng | Cực kỳ cao | 95% | Hàm tính PO^2 - R^2 và độ dài tiếp tuyến |
| | | Trục đẳng phương & Tâm đẳng phương | ⚠️ Dự đoán mở rộng | Cực kỳ cao | 90% | Dựng trục đẳng phương 2 đ.tròn và tâm đẳng phương 3 đ.tròn |
| | **3.3. Hệ Tọa Độ** | Tọa độ Tỉ cự (Barycentric) & Tam tuyến | ⚠️ Dự đoán mở rộng | Cao | 85% | Bộ chuyển đổi hai chiều Descartes <-> Barycentric |
| | **3.4. Vị Từ Logic** | Bộ vị từ kiểm chứng tuyến tính & phi tuyến | ❌ Đã xác thực | Cao | 95% | Các lệnh \GeoIfCollinear, \GeoIfConcyclic, \GeoIfTangent... |
| | **3.5. Tối Ưu Cực Trị** | Quét tham số tìm min/max & quỹ tích | ❌ Đã xác thực | Cao | 85% | Bộ quét tham số Parameter Sweeper |
| **TRỤC IV: HIỂN THỊ TIKZ** | **4.1. Bố Trí Nhãn** | Xung đột nhãn điểm (Label Collision) | ❌ Đã xác thực | Rất nghiêm trọng | 100% | Giải thuật vật lý lực đẩy Force-Directed Repulsion |
| | **4.2. Ký Hiệu Đồ Họa** | Ký hiệu góc vuông tự động xoay | ⚠️ Dự đoán mở rộng | Trung bình | 95% | Macro \GeoMarkRightAngle tự xoay theo 2 vector |
| | | Ký hiệu đoạn thẳng & góc bằng nhau | ⚠️ Dự đoán mở rộng | Trung bình | 90% | Đánh dấu gạch đơn, gạch đôi, cung đôi tự động |
| | **4.3. Hộp Bao Viewport** | Khung cắt thích ứng (Auto-Clipping) | ⚠️ Dự đoán mở rộng | Nghiêm trọng | 90% | Convex Hull kết hợp lệnh \clip an toàn |
| | **4.4. Phân Tầng Z-Index** | Pipeline 4 lớp đồ họa Z-Index & Chú giải | ⚠️ Dự đoán mở rộng | Trung bình | 100% | Phân lớp Layer 0 -> Layer 3 và chuẩn hóa \GeoPrintLegend |

---

## 7. LỘ TRÌNH TÁI THIẾT KIẾN TRÚC TOÀN DIỆN FASTGEO V2.0 (4-TIER BLUEPRINT)

Dựa trên toàn bộ các khuyết tật đã kiểm chứng thực nghiệm và các dự báo ngoại suy có cơ sở toán học vững chắc, cấu trúc mô-đun của **FastGeo v2.0** được thiết kế như sau:

```
=====================================================================================
                      KIẾN TRÚC TỔNG THỂ FASTGEO PHIÊN BẢN 2.0
=====================================================================================

  [TẦNG 1: GIAO DIỆN & TIỀN XỬ LÝ (Interface & Lexical Sanitization Layer)]
  +---------------------------------------------------------------------------------+
  | - Bộ làm sạch định danh (ID Sanitizer): Khử triệt để '_', ''', '\prime'        |
  | - Quản lý không gian tên (Scoping Engine): \begin{GeoScope}, \GeoClearWorkspace|
  | - Trích xuất số thực thuần túy (Expandable Math): \GeoVal{object.field} cho TikZ|
  +---------------------------------------------------------------------------------+
                                       │
                                       ▼
  [TẦNG 2: ĐỘNG CƠ HÌNH HỌC & ĐẠI SỐ BIỂU TƯỢNG (Geometry & Algebraic Kernel)]
  +---------------------------------------------------------------------------------+
  | - Bộ giải hệ Cramer mở rộng (Full Expansion Linear Solver)                      |
  | - Bộ giải phi tuyến bậc hai (Line-Circle, Circle-Circle, Secant Line Generator) |
  | - Hệ thống Cevian tam giác (Đường cao, Phân giác trong/ngoài, 3 Bàng tiếp)      |
  | - Động cơ Hình học Xạ ảnh & Nghịch đảo (Inversion, Pole/Polar, Harmonics)       |
  | - Động cơ Hình học Olympic (Mixtilinear, Apollonius, Lemoine, Miquel, Simson)   |
  | - Bộ nhận dạng căn thức bán biểu tượng (Semi-Symbolic Surd Engine)              |
  +---------------------------------------------------------------------------------+
                                       │
                                       ▼
  [TẦNG 3: ĐO ĐẠC ĐỊNH LƯỢNG & VỊ TỪ KIỂM CHỨNG (Metrics & Predicates Engine)]
  +---------------------------------------------------------------------------------+
  | - Tính toán Metric: Khoảng cách, góc, diện tích đa giác Gauss (Shoelace)        |
  | - Hệ phương tích & Đẳng phương: Phương tích điểm, Trục đẳng phương, Tâm đẳng pt |
  | - Tọa độ tỉ cự & Tam tuyến: Chuyển đổi 2 chiều Descartes <-> Barycentric        |
  | - Bộ vị từ Logic: \GeoIfCollinear, \GeoIfConcyclic, \GeoIfTangent, \GeoIfSimilar|
  | - Bộ quét tối ưu cực trị & Khảo sát quỹ tích tham số (Parameter Sweeper)        |
  +---------------------------------------------------------------------------------+
                                       │
                                       ▼
  [TẦNG 4: HIỂN THỊ TIKZ & TRỰC QUAN HÓA (Rendering Pipeline & Visual Semantics)]
  +---------------------------------------------------------------------------------+
  | - Bố trí nhãn thông minh (Force-Directed Repulsion Layout chống đè nhãn)        |
  | - Ký hiệu chuẩn hóa: Góc vuông tự xoay, đoạn thẳng bằng nhau, cung góc kép      |
  | - Hộp bao an toàn (Adaptive Viewport & Auto-Clipping chống tràn trang giấy)     |
  | - Phân lớp đồ họa 4 tầng (Layer 0 Background -> Layer 3 Foreground Labels)      |
  | - Hộp chú giải chuẩn hóa độc lập (Standardized Legend Box Generator)            |
  +---------------------------------------------------------------------------------+
=====================================================================================
```

### KẾT LUẬN & KIẾN NGHỊ TRIỂN KHAI
Tài liệu tái cấu trúc này đã thiết lập một hệ thống phân loại toàn diện, khoa học và đồng bộ cho toàn bộ các khuyết tật của thư viện `fastgeo.sty`. Bằng cách phân chia thành **4 Trục Trọng tâm Kiến trúc** với **36 Hạng mục Chuẩn hóa**, nhóm phát triển có thể triển khai nâng cấp FastGeo v2.0 theo từng tầng chức năng độc lập, đảm bảo khả năng tương thích ngược hoàn hảo, loại bỏ triệt để các lỗi crash cú pháp, và đưa FastGeo trở thành công cụ hàng đầu trong việc dựng hình và kiểm chứng hình học Olympic trên nền tảng LaTeX.
