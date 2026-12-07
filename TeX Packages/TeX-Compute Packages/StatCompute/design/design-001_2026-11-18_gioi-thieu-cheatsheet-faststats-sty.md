# ⚡ `fastStats.sty`
### Biến LaTeX thành Cỗ máy Thống kê & Xác suất Toàn năng

> **Nạp dữ liệu một lần. Truy xuất $O(1)$ mọi số đặc trưng. Tự động sinh bước thế số lời giải và xuất dữ liệu sang bất kỳ công cụ vẽ bảng/biểu đồ nào — chuẩn 100% Chương trình Giáo dục Phổ thông Việt Nam (Kết nối tri thức, Chân trời sáng tạo, Cánh diều).**

![Engine](https://img.shields.io/badge/Engine-LaTeX3_%2F_l3fp_16--digit-007AFF?style=flat-square) ![Architecture](https://img.shields.io/badge/Architecture-100%25_Headless_Backend-10B981?style=flat-square) ![Curriculum](https://img.shields.io/badge/Standard-SGK_Toán_VN_(Lớp_6--12)-F59E0B?style=flat-square)

---

## 🧩 Triết lý Kiến trúc "Headless": Tính toán một nơi, Hiển thị bất kỳ đâu

Các gói LaTeX truyền thống thường khóa chặt dữ liệu vào một kiểu bảng hoặc một mẫu biểu đồ cố định. **`fastStats.sty` tách biệt hoàn toàn Tầng Tính toán số học (`expl3`/`l3fp`) khỏi Tầng Giao diện (Frontend).**

```text
┌───────────────────────────┐
│  1. NẠP DỮ LIỆU ĐA DẠNG   │  Mẫu thô, Bảng tần số, Mẫu ghép nhóm [a;b)/n,
│     (Data Ingestion)      │  Biến ngẫu nhiên B(n,p), H(N,K,n), Bảng chéo 2D...
└─────────────┬─────────────┘
              ▼
┌───────────────────────────┐
│  2. LÕI TÍNH TOÁN & CACHE │  Tự động sắp xếp, gom nhóm, nội suy tuyến tính,
│   (Headless l3fp Engine)  │  thuật toán Welford 16 chữ số, lưu Cache O(1).
└─────────────┬─────────────┘
              ▼
┌───────────────────────────┐
│  3. TẦNG TRUNG GIAN (IR)  │  Xuất số thuần túy (Expandable), Chuỗi thế số,
│  (Getters & IR Exporters) │  Bộ lặp #1..#8, Tọa độ (x,y), Góc quạt, Box 5 số.
└─────────────┬─────────────┘
              ├──────────────────────┬──────────────────────┬──────────────────────┐
              ▼                      ▼                      ▼                      ▼
     ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
     │   Bảng biểu     │    │  Đồ thị & Hình  │    │ Hệ sinh thái Đề │    │  Lời giải Tự động│
     │ tabular / tblr  │    │ TikZ / pgfplots │    │   vnthpt.sty    │    │ Bước thế số mẫu │
     │   nicematrix    │    │  2D/3D Engine   │    │ cornellnote.sty │    │  \frac{...}{...}│
     └─────────────────┘    └─────────────────┘    └─────────────────┘    └─────────────────┘
```

**Tại sao kiến trúc này giải phóng giáo viên và người làm đề?**
* **Không bao giờ lệch số giữa Đề và Giải:** Sửa một con số ở đầu bài, toàn bộ bảng tần số, biểu đồ, đáp án trắc nghiệm và từng phân số trong lời giải tự động cập nhật đồng bộ.
* **Tự do thẩm mỹ tuyệt đối:** Bạn muốn kẻ bảng bằng `tabular`, `nicematrix` hay đóng khung `tcolorbox` trong `cornellnote.sty` và `vnthpt.sty`? `fastStats.sty` bơm dữ liệu thô vào đúng khuôn mẫu bạn chọn mà không áp đặt bất kỳ dòng code giao diện nào.

---

## ⚡ Quick Start: Trải nghiệm Phép màu trong 3 Bước

Giả sử bạn đang soạn một câu hỏi **Mẫu số liệu ghép nhóm (Toán 11 – 12)** khảo sát điểm thi của học sinh.

### Bước 1 — Khởi tạo dữ liệu theo chuẩn Key-Value trực quan
Hỗ trợ tự nhiên ký hiệu nửa khoảng `[a; b)` và đoạn đóng ở nhóm cuối `[a_k; a_{k+1}]` đúng chuẩn SGK Việt Nam:

```latex
\StatCreateGrouped{
  id   = diem_thi,
  data = {[4;5)/3, [5;6)/8, [6;7)/15, [7;8)/12, [8;9)/7, [9;10]/5}
}
\StatSetMeta{id=diem_thi, round=2} % Tự động làm tròn kết quả đến 2 chữ số thập phân
```

### Bước 2 — Truy xuất số đặc trưng trực tiếp vào văn bản
Mọi lệnh truy xuất đều **expandable 100%** (dùng `\keyval_parse:NNn`, hỗ trợ cả `id=...` lẫn shorthand `{diem_thi}`), trả về số thuần túy để nhúng thẳng vào công thức toán:

| Mã nguồn LaTeX bạn gõ | Kết quả biên dịch tức thì |
| :--- | :--- |
| `Cỡ mẫu $N = \StatN{id=diem_thi}$, chia làm $\StatGroupCount{id=diem_thi}$ nhóm.` | Cỡ mẫu $N = 50$, chia làm $6$ nhóm. |
| `Điểm trung bình $\bar{x} = \StatMean{id=diem_thi}$, trung vị $M_e = \StatMedian{id=diem_thi}$.` | Điểm trung bình $\bar{x} = 6.94$, trung vị $M_e = 6.93$. |
| `Tứ phân vị $Q_1 = \StatQuartile{id=diem_thi, r=1}$, $Q_3 = \StatQuartile{id=diem_thi, r=3} \Rightarrow \Delta_Q = \StatIQR{id=diem_thi}$.` | Tứ phân vị $Q_1 = 6.10$, $Q_3 = 7.92 \Rightarrow \Delta_Q = 1.82$. |
| `Nhóm chứa mốt là $\StatModalClass{id=diem_thi}$ với $M_o = \StatMode{id=diem_thi}$.` | Nhóm chứa mốt là $[6; 7)$ với $M_o = 6.70$. |
| `Phương sai $\sigma^2 = \StatVarPop{id=diem_thi}$, độ lệch chuẩn mẫu $s = \StatSDSample{id=diem_thi}$.` | Phương sai $\sigma^2 = 1.82$, độ lệch chuẩn mẫu $s = 1.36$. |

### Bước 3 — Tự động sinh bước thế số lời giải & Bảng biểu
Không cần gõ tay từng phép nhân hay công thức nội suy phân vị phức tạp:

```latex
% 1. Tự động in biểu thức thế số chưa rút gọn cho Tứ phân vị thứ nhất Q1:
\[
  Q_1 = \StatExportSymbolicSteps{id=diem_thi, key=q1, format=latex, round=2}
      = \StatQuartile{id=diem_thi, r=1}
\]
% -> Kết quả: Q_1 = 6 + \frac{12.5 - 11}{15} \cdot 1 = 6.10

% 2. Đổ dữ liệu vào bất kỳ môi trường bảng nào bạn muốn qua bộ lặp \StatMapRows:
\begin{tabular}{c|c|c|c}
  Nhóm điểm & Giá trị đại diện ($c_i$) & Tần số ($n_i$) & Tích lũy ($cf_i$) \\ \hline
  \StatMapRows{id=diem_thi}{#2 & #3 & #4 & #6 \\}
\end{tabular}
```

---

## 🌐 Bức tranh Toàn cảnh: 5 Module Siêu việt

### 📥 1. Nạp Dữ liệu Rời rạc & Ghép nhóm Tốc độ cao (31 Constructors)
Chấp nhận mọi định dạng đề bài: danh sách thô lộn xộn (`\StatCreateRaw`), bảng ma trận nhiều hàng $4 \times 10$ (`\StatCreateRawMatrix`), cú pháp lặp gọn `4*5, 10*6` (`\StatCreateRawRepeat`), bảng kiểm đếm gạch vạch Tiểu học/THCS `38/||||` (`\StatCreateFreqFromTally`), bảng tách 2 hàng giá trị – tần số (`\StatCreateFreqLists`), khôi phục ngược từ tần số tương đối `%`, tích lũy Ogive hoặc mật độ tần số (`\StatCreateGroupedDensity`), và tự động phân nhóm mẫu thô theo quy tắc Sturges/Scott/Freedman–Diaconis (`\StatGroupRaw`).

### 🎲 2. Xác suất Chuyên đề, Chuỗi Thời gian & Thống kê Đa biến (17 Constructors)
Phủ kín Chuyên đề Toán 10 – 12: khởi tạo biến ngẫu nhiên rời rạc (`\StatCreateRV`), tự động tìm ô xác suất ẩn `*` sao cho $\sum p_i = 1$ (`\StatCreateRVAutoLast`), sinh tự động phân phối Nhị thức $B(n,p)$ (`\StatCreateBinomial`), Siêu bội $H(N,K,n)$ (`\StatCreateHypergeometric`) với thuật toán tổ hợp chống tràn số. Hỗ trợ chuỗi thời gian đơn/đa chuỗi (`series`, `multiseries`), dữ liệu ghép cặp 2 biến $(X,Y)$ có trọng số (`bivariate`) và bảng chéo $R \times C$ (`contingency`) cho công thức xác suất toàn phần, Bayes và kiểm định $\chi^2$.

### 🧮 3. Kho Vũ khí Số đặc trưng Toàn diện (60+ Expandable Getters)
Truy xuất $O(1)$ từ bộ nhớ đệm: Xu thế trung tâm ($\bar{x}$, trung bình nhân, điều hòa, cắt tỉa, $M_e, M_o$), Phân vị ($Q_{1,2,3}$, thập phân vị $D_{1..9}$, bách phân vị $P_{1..99}$ hỗ trợ cả chuẩn `legacy` SGK Việt Nam lẫn chuẩn quốc tế), Phát hiện giá trị ngoại lệ (Outliers & Fences Toán 10), Phân tán ($\sigma^2, s^2, \sigma, s, \text{MAD}, CV, SE$), Xác suất biến cố $P(a \le X \le b)$, cùng trọn bộ Hồi quy tuyến tính $\hat{y} = ax + b$, hệ số tương quan Pearson $r$, $R^2$ và tốc độ tăng trưởng kép $\text{CAGR}$.

### ⚙️ 4. Toán tử Đại số, Lọc & Biến đổi Tập dữ liệu (24 Operations)
Biến đổi dữ liệu không phá hủy (non-destructive): đổi biến tuyến tính $Y = aX + b$ (`\StatTransformLinear` — tự động đảo chiều khoảng lớp nếu $a < 0$), chuẩn hóa Z-score (`\StatStandardize`), ánh xạ hàm bất kỳ $Y = g(X)$ (`\StatTransformMap`), lọc theo điều kiện logic (`\StatFilter`), tự động cắt bỏ điểm ngoại lệ (`\StatTrimOutliers`), gộp nhiều lớp học (`\StatMerge`), gộp nhóm kề nhau (`\StatRebin`), tích chập tổng hai biến ngẫu nhiên độc lập $Z = X + Y$ (`\StatConvolutionRV`) và trích xuất phân phối có điều kiện từ bảng chéo (`\StatConditionalSlice`).

### 📊 5. Tầng Xuất Dữ liệu Trung gian (IR) & Quản trị Vòng đời (40 APIs)
Cung cấp 4 bộ lặp thông minh (`\StatMapRows`, `\StatMapCells`, `\StatMapMultiSeries`, `\StatMapBivariate`) và 14 bộ xuất IR chuyên biệt: tọa độ `(x,y)`, hình chữ nhật Histogram (`a1/a2/h`), đỉnh đường gấp khúc Ogive, đa giác tần số, hàm phân phối bậc thang $F(x)$, bộ 5 số Box Plot, góc quạt tròn cộng dồn sẵn (`start/end/span/percent/label`), đoạn thẳng hồi quy và gói `key=value` nối thẳng sang Engine Đồ thị 2D/3D. Đi kèm sổ đăng ký toàn cục cho phép dọn dẹp RAM tự động sau mỗi câu hỏi (`\StatPurgePrefix`) và tuần tự hóa trạng thái (`\StatSerialize`).

---

## 📋 Cheat Sheet — Bảng Tra cứu Nhanh (100% Key-Value Interface)

### A. Khởi tạo & Biến đổi Dữ liệu (Module 1)

| Nhu cầu thực tế | Cú pháp Lệnh Document (`key=value`) | Ghi chú / Đặc trưng nổi bật |
| :--- | :--- | :--- |
| **Mẫu số liệu thô** | `\StatCreateRaw{id=<id>, values={7, 8.5, 6, 8.5, 9}}` | Tự sắp xếp tăng dần & gom tần số. |
| **Bảng thô nhiều hàng** | `\StatCreateRawMatrix{id=<id>, data={r1; r2; r3}}` | Copy trực tiếp bảng $m \times n$ từ đề Toán 10. |
| **Bảng tần số rời rạc** | `\StatCreateFreq{id=<id>, data={5/2, 6/5, 7/10}}` | Hoặc `\StatCreateFreqLists{id=<id>, values={...}, weights={...}}`. |
| **Mẫu ghép nhóm chuẩn** | `\StatCreateGrouped{id=<id>, data={[4;5)/3, [5;6]/7}}` | Hỗ trợ `[a;b)`, `[a;b]`, biểu thức phân số. |
| **Ghép nhóm đều nhanh** | `\StatCreateGroupedUniform{id=<id>, start=a0, width=h, weights={...}}` | Tự sinh các lớp liên tiếp có bề rộng $h$. |
| **Tự động phân nhóm** | `\StatGroupRaw{new_id=<new>, src_id=<src>, start=4, width=1}` | Hỗ trợ thêm quy tắc `sturges`, `scott`, `fd`. |
| **Biến ngẫu nhiên $X$** | `\StatCreateRVAutoLast{id=<id>, data={0/0.2, 1/*, 2/0.5}}` | Tự động tìm xác suất khuyết `*` bù đủ $1$. |
| **Phân phối Nhị thức** | `\StatCreateBinomial{id=<id>, n=<n>, p=<p>}` | Kèm Siêu bội `\StatCreateHypergeometric{id=..., N=..., K=..., n=...}`. |
| **Tương quan 2 biến** | `\StatCreateBivariate{id=<id>, data={1/2.1, 2/3.9, 3/6.2}}` | Phục vụ Scatter Plot & Hồi quy $\hat{y} = ax + b$. |
| **Biến đổi $Y = aX + b$** | `\StatTransformLinear{new_id=<new>, src_id=<src>, a=<a>, b=<b>}` | Tự đảo chiều & cận khoảng nếu $a < 0$. |
| **Lọc & Bỏ ngoại lệ** | `\StatTrimOutliers{new_id=<new>, src_id=<src>, method=iqr, threshold=1.5}` | Hoặc lọc tùy ý `\StatFilter{new_id=<new>, src_id=<src>, where={val>=5}}`. |
| **Cấu hình mặc định** | `\StatSetDefaultMeta{round=2, quantile_method=legacy}` | Đặt 1 lần ở đầu file cho toàn bộ đề thi. |

### B. Truy xuất Số đặc trưng (Module 2 — Expandable 100%)

| Nhóm chỉ số | Các lệnh Getter tiêu biểu (hỗ trợ `round=<int>` ghi đè làm tròn tại chỗ) |
| :--- | :--- |
| **Kích thước & Tần số** | `\StatN{id=...}`, `\StatGroupCount{id=...}`, `\StatValAt{id=..., index=i}`, `\StatFreqAt{id=..., index=i}`, `\StatPercentAt{id=..., index=i}`, `\StatCumFreqAt{id=..., index=i}`, `\StatDensityAt{id=..., index=i}` |
| **Xu thế Trung tâm** | `\StatMean{id=...}` ($\bar{x}$ / $E(X)$), `\StatMedian{id=...}` ($M_e$), `\StatMode{id=...}` ($M_o$), `\StatModalClass{id=...}`, `\StatGeoMean{id=...}`, `\StatTrimmedMean{id=..., alpha=0.1}` |
| **Phân vị & Ngoại lệ** | `\StatQuartile{id=..., r=1\|2\|3}` ($Q_{1,2,3}$), `\StatIQR{id=...}` ($\Delta_Q$), `\StatMin{id=...}`, `\StatMax{id=...}`, `\StatRange{id=...}` ($R$), `\StatOutlierBounds{id=...}`, `\StatOutliers{id=...}` |
| **Độ phân tán & Tổng** | `\StatVarPop{id=...}` ($\sigma^2$ / $V(X)$), `\StatSDPop{id=...}` ($\sigma$), `\StatVarSample{id=...}` ($s^2$), `\StatSDSample{id=...}` ($s$), `\StatCV{id=...}`, `\StatSumX{id=...}`, `\StatSumXSq{id=...}` |
| **Xác suất Rời rạc** | `\StatExpected{id=...}`, `\StatVariance{id=...}`, `\StatStdDev{id=...}`, `\StatProbEq{id=..., x=...}`, `\StatProbLe{id=..., x=...}`, `\StatProbGe{id=..., x=...}`, `\StatProbBetween{id=..., a=..., b=...}` |
| **Hồi quy & Bảng chéo** | `\StatPearsonR{id=...}` ($r$), `\StatRSquared{id=...}` ($R^2$), `\StatRegSlope{id=...}` ($a$), `\StatRegIntercept{id=...}` ($b$), `\StatPredictY{id=..., x=...}`, `\StatChiSquare{id=...}` ($\chi^2$), `\StatCAGR{id=...}` |

### C. Xuất Dữ liệu Trung gian (Tầng IR cho Bảng, Biểu đồ & Lời giải)

| Đầu ra mục tiêu | Lệnh IR Backend (`key=value`) | Định dạng chuỗi kết quả trả về |
| :--- | :--- | :--- |
| **Dựng bảng tùy biến** | `\StatMapRows{id=...}{<code dùng #1..#8>}` | `#2`: Nhãn/Khoảng, `#3`: $x_i/c_i$, `#4`: $n_i$, `#5`: $f_i$, `#6`: $cf_i$ |
| **Bước thế số lời giải** | `\StatExportSymbolicSteps{id=..., key=<metric>, format=latex}` | Chuỗi công thức đã thay số (VD: `6 + \frac{25-11}{15}\cdot 1`) |
| **Biểu đồ Cột / Đường** | `\StatExportCoords{id=..., y=freq\|percent\|cum}` | `(x1, y1) (x2, y2) ... (xk, yk)` |
| **Biểu đồ Histogram** | `\StatExportHistRects{id=..., y=freq\|density}` | `{a1/a2/h1, a2/a3/h2, ...}` (hỗ trợ cả bề rộng lớp không đều) |
| **Đường tích lũy Ogive** | `\StatExportOgiveCoords{id=..., y=freq\|percent}` | `(a1, 0) (a2, cf1) (a3, cf2) ... (ak+1, cfk)` |
| **Biểu đồ Quạt tròn** | `\StatExportPieAngles{id=..., start=90}` | `{start/end/span/percent/label, ...}` (đã cộng dồn góc) |
| **Biểu đồ Hộp (Box Plot)** | `\StatExportBoxSummary{id=..., mode=tukey}` | `{min_whisker, Q1, Q2, Q3, max_whisker}` |
| **Tán xạ & Hồi quy** | `\StatExportScatterCoords{id=...}` & `\StatExportRegressionSegment{id=...}` | Đám mây điểm `(xi, yi)` & 2 đầu mút đoạn thẳng hồi quy |

---

*Thiết kế đặc tả bởi hệ sinh thái LaTeX3 Headless Computing — Sẵn sàng tích hợp trực tiếp cùng `vnthpt.sty`, `cornellnote.sty` và `2D/3D Geometry & Graph Engine`.*