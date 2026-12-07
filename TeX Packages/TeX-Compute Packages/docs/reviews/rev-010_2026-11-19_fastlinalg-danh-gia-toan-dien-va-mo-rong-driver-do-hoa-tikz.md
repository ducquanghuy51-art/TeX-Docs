# BÁO CÁO THẨM ĐỊNH & THIẾT KẾ MỞ RỘNG TOÀN DIỆN: PHÂN HỆ ĐỒ HỌA TIKZ (`fastlinalg-tikz-driver`)
**Mã tài liệu:** `REV-006` · **Phiên bản:** `1.0` · **Ngày lập:** `2026/11/19`  
**Chuyên trách:** Kiến trúc sư Trưởng LaTeX3 (`expl3`), Chuyên gia Đồ họa Tính toán PGF/TikZ & Chuyên gia Phương pháp Giảng dạy Toán THPT (GDPT 2018)  
**Phạm vi áp dụng:** Phân hệ trực quan hóa hình học Tầng `L6` (`fastlinalg-tikz-driver.sty`) thuộc gói `fastLinAlg` / `LPCompute`  
**Trọng tâm thẩm định:**
1. Thiết kế Kiến trúc Truyền Style & Theming Đa Tầng (Multi-Level Styling & Pedagogical Presets).
2. Mở rộng Danh mục Lệnh Đồ họa TikZ bao phủ 100% các dạng toán trong chương trình GDPT 2018 (Toán 9, Toán 10, Chuyên đề 10.2, Khảo thí THPT 2025+).
3. Phân tích & Giải quyết 6 Bài toán Kỹ thuật Đồ họa Cốt lõi (Auto-Scaling, Auto-Window, Chống đè nhãn, Miền không bị chặn, Gạch bóng thông minh, Xuất tọa độ TikZ).

---

## 1. ĐẶT VẤN ĐỀ & ĐÁNH GIÁ HIỆN TRẠNG NHÓM ĐỒ HỌA TIKZ

### 1.1. Hiện Trạng Tại Tài Liệu Thiết Kế `design_02` (v2.1)
Trong phiên bản hiện tại của [design-002_2026-11-19_api-fastlinalg-lpcompute.md](../design/design-002_2026-11-19_api-fastlinalg-lpcompute.md) (Mục 5.6), phân hệ đồ họa TikZ mới chỉ dừng lại ở mức **khung cơ sở tối thiểu (MVP)** với 2 lệnh:
- `\LPTikzDrawRegion`: Vẽ miền nghiệm đa giác với 7 khóa boolean/màu sắc đơn giản (`axes`, `grid`, `shade-excluded`, `fill-feasible`, `show-vertices`, `show-projections`, `label-lines`).
- `\LPTikzTestPoint`: Chấm một điểm thử nghiệm trên mặt phẳng tọa độ.

### 1.2. Ba Khoảng Trống Lớn Cần Được Lấp Đầy
Khi đặt phân hệ này vào thực tiễn biên soạn sách giáo khoa, tài liệu dạy học, đề thi in đen trắng và trình chiếu bài giảng của giáo viên Toán tại Việt Nam, thiết kế hiện tại bộc lộ 3 khoảng trống lớn:

1. **Sự cứng nhắc về Phong cách Hiển thị (Lack of Style Forwarding & Theming):**
   - Người dùng chưa có cơ chế truyền các thuộc tính TikZ nguyên bản (`thick, dashed, red!80!black, pattern=north east lines, font=\footnotesize...`) vào từng lớp đối tượng (trục tọa độ, lưới, từng đường thẳng bờ $d_i$, vùng gạch bỏ, đa giác miền nghiệm, nhãn đỉnh, đường dóng).
   - Chưa có cơ chế chuyển đổi nhanh giữa các **phong cách xuất bản**: Phong cách SGK Việt Nam (gạch bỏ phần không thuộc, để trắng phần nghiệm) $\leftrightarrow$ Phong cách Đề thi Photocopy Đen-Trắng $\leftrightarrow$ Phong cách Hiện đại Quốc tế (tô màu miền nghiệm, không gạch rối mắt) $\leftrightarrow$ Phong cách Trình chiếu Slide Beamer.
2. **Thiếu các Lệnh Đồ họa Chuyên biệt cho các Dạng Toán trong Chương trình GDPT 2018:**
   - Chưa có lệnh vẽ minh họa hình học hệ phương trình bậc nhất 2 ẩn (giao điểm của 2 đường thẳng cắt nhau, song song, trùng nhau — Toán 9 & Toán 10).
   - Chưa có lệnh vẽ **Đường mức hàm mục tiêu (Iso-profit / Level Lines)** và **Véc-tơ pháp tuyến trượt tìm cực trị** $F(x,y) = ax + by$ (Chuyên đề học tập Toán 10.2).
   - Chưa có lệnh vẽ **Lưới điểm nguyên (Integer Lattice Points)** bên trong miền nghiệm cho các bài toán thực tế yêu cầu nghiệm nguyên $x, y \in \mathbb{Z}$ (Đề thi THPT 2025+).
   - Chưa có lệnh vẽ **Từng bước (Step-by-Step Clipping)** để dạy học sinh cách gạch bỏ lần lượt từng nửa mặt phẳng.
   - Chưa có lệnh vẽ **Họ đường thẳng chứa tham số $m$** quay quanh điểm cố định.
3. **Các Bẫy Kỹ thuật Đồ họa Tự động (Computational Geometry Pitfalls):**
   - Lỗi tràn kích thước `Dimension too large` của TeX khi bài toán thực tế có tọa độ lớn như $(100; 200)$ hoặc hình bé li ti khi tọa độ là phân số $\left(\frac{1}{10}; \frac{1}{5}\right)$.
   - Chữ nhãn đỉnh $A, B, C$ bị đường thẳng bờ cắt ngang hoặc bị nét gạch chéo đè lên không đọc được.
   - Miền nghiệm **không bị chặn (Unbounded Region)** bị vẽ viền đóng khung ở mép `window`, gây hiểu sai bản chất toán học cho học sinh.

---

## 2. TRỤ CỘT 1: KIẾN TRÚC TRUYỀN STYLE & THEMING ĐA TẦNG (MULTI-LEVEL STYLING ENGINE)

Để giáo viên có toàn quyền kiểm soát thẩm mỹ hình vẽ từ mức "1 chạm ăn ngay" (Preset) cho đến mức "Tinh chỉnh từng nét vẽ" (Granular TikZ Forwarding), `fastlinalg-tikz-driver` được thiết kế với **Kiến trúc Style 3 Tầng**:

```
┌─────────────────────────────────────────────────────────────────────────┐
│ TẦNG 1: PRESET THEMES (CHỦ ĐỀ SƯ PHẠM Đóng GÓI SẴN — 1 KHÓA DUY NHẤT)   │
│ preset = sgk-vietnam | exam-bw | modern-color | beamer-slide            │
├─────────────────────────────────────────────────────────────────────────┤
│ TẦNG 2: LAYER-SPECIFIC STYLE FORWARDING (TRUYỀN STYLE TIKZ TỪNG LỚP)    │
│ axis-style, grid-style, line-style, strict-line-style, line-<i>-style,  │
│ hatch-style, region-style, vertex-style, label-style, proj-style...     │
├─────────────────────────────────────────────────────────────────────────┤
│ TẦNG 3: USER CUSTOM TEMPLATES (ĐỊNH NGHĨA PHONG CÁCH CÁ NHÂN / TRƯỜNG)  │
│ \LPTikzDefineStyle{<style-name>}[ <key-value-list> ]                    │
│ \LPTikzSet[ <global-default-keys> ]                                     │
└─────────────────────────────────────────────────────────────────────────┘
```

### 2.1. Tầng 1: Bốn Chủ Đề Sư Phạm Đóng Gói Sẵn (`preset = <theme>`)

Chỉ cần truyền một khóa `preset = ...`, toàn bộ hàng chục thông số màu sắc, nét vẽ, kiểu gạch bóng sẽ tự động đồng bộ theo đúng mục đích xuất bản:

| Giá trị `preset` | Mục đích sử dụng | Đặc tả Hành vi Đồ họa Tự động |
| :--- | :--- | :--- |
| **`sgk-vietnam`** *(Mặc định)* | Chuẩn mực 3 bộ SGK Toán 10 Việt Nam (KNTT, CTST, Cánh Diều). | **Gạch chéo các nửa mặt phẳng bị loại bỏ** với góc gạch xoay tự động ($45^\circ, 135^\circ, 15^\circ, 105^\circ$). Phần miền nghiệm khả thi ở giữa để nền trắng tinh khiết (hoặc `cyan!8` rất nhạt), nhãn đỉnh có nền trắng bảo vệ (`fill=white`). |
| **`exam-bw`** | In đề thi trên giấy, photocopy đen trắng số lượng lớn. | **Tuyệt đối không dùng màu nền dễ bết đen khi photo.** Dùng mẫu gạch thưa `pattern=north east lines, pattern color=black!45`, đường bờ đen đậm (`thick`), đường dóng nét đứt rõ ràng, tương phản 100% đen-trắng. |
| **`modern-color`** | Sách tham khảo màu hiện đại, tài liệu quốc tế, hệ nhiều BPT ($\ge 5$ BPT). | **Không gạch chéo toàn mặt phẳng** (tránh rối hình khi có nhiều BPT). Mỗi đường bờ có một dải bóng mờ hẹp (`exclude-mode = band`) hoặc mũi tên pháp tuyến nhỏ chỉ hướng, và **tô màu nổi bật đa giác miền nghiệm** (`fill=teal!20, draw=teal!80!black, very thick`). |
| **`beamer-slide`** | Trình chiếu bài giảng trên màn hình / Máy chiếu. | Nét vẽ dày (`very thick`), cỡ chữ nhãn lớn (`\normalsize\bfseries`), hệ màu tương phản cao (Cam - Xanh dương - Đỏ tươi), chấm đỉnh lớn dễ quan sát từ cuối lớp. |

---

### 2.2. Tầng 2: Cơ Chế Truyền Style TikZ Nguyên Bản Từng Lớp Đồ Họa (Layer Style Forwarding)

Mọi thành phần trên hình vẽ đều được tách thành một **Graphical Layer** độc lập. Giáo viên có thể truyền trực tiếp **bất kỳ code style hợp lệ nào của TikZ** vào từng lớp thông qua hệ thống khóa `<layer>-style = {<tikz-options>}`:

| Khóa Style (`l3keys`) | Lớp đồ họa áp dụng | Mặc định (`sgk-vietnam`) | Ví dụ Tùy biến của Giáo viên |
| :--- | :--- | :--- | :--- |
| `axis-style` | Trục tọa độ $Ox, Oy$ | `{->, >=stealth, thick, black}` | `axis-style = {->, >=latex, very thick, blue!50!black}` |
| `grid-style` | Lưới tọa độ nền | `{very thin, gray!25}` | `grid-style = {dotted, teal!40, step=0.5}` |
| `line-style` | Các đường thẳng bờ $d_i$ ($\le, \ge$) | `{thick, black}` | `line-style = {very thick, navy}` |
| `strict-line-style`| Đường thẳng bờ của BPT ngặt ($<, >$) | `{thick, dashed, black}` | `strict-line-style = {thick, densely dashed, red}` |
| `line-<i>-style` | **Cá biệt hóa đường bờ thứ $i$** ($d_1, d_2\dots$) | Kế thừa từ `line-style` | `line-1-style = {red, very thick}, line-2-style = {blue, thick}` |
| `hatch-style` | Vùng gạch bỏ nửa mặt phẳng | `{pattern=north east lines, pattern color=gray!50}` | `hatch-style = {fill=gray!20, fill opacity=0.4}` |
| `hatch-colors` | Danh sách màu gạch cho từng BPT $1, 2, \dots$ | `{red!40, blue!40, green!50!black!40, orange!50}` | `hatch-colors = {gray!60, gray!40, gray!50}` |
| `region-style` | Đa giác miền nghiệm khả thi $S$ | `{fill=cyan!10, draw=blue!80!black, thick}` | `region-style = {fill=yellow!25, draw=red!80!black, very thick}` |
| `vertex-style` | Chấm tròn tại các đỉnh $O, A, B, C$ | `{circle, fill=red!80!black, inner sep=1.6pt}` | `vertex-style = {diamond, fill=blue, inner sep=2pt}` |
| `vertex-label-style`| Nhãn tên đỉnh và tọa độ | `{font=\small, fill=white, inner sep=1pt}` | `vertex-label-style = {font=\footnotesize\bfseries, text=red}` |
| `line-label-style` | Nhãn tên đường bờ ($d_1, d_2$ hoặc PT) | `{font=\footnotesize, sloped, above}` | `line-label-style = {font=\scriptsize, fill=white, inner sep=1pt}` |
| `proj-style` | Đường dóng nét đứt xuống $Ox, Oy$ | `{densely dashed, thin, black!60}` | `proj-style = {dotted, red!70, thick}` |
| `tick-label-style` | Chữ số tọa độ trên trục $Ox, Oy$ | `{font=\scriptsize, fill=white, inner sep=1pt}` | `tick-label-style = {font=\footnotesize, text=blue!80!black}` |

---

### 2.3. Tầng 3: Định Nghĩa Phong Cách Cá Nhân & Thiết Lập Toàn Cục (`\LPTikzDefineStyle` & `\LPTikzSet`)

Giáo viên có thể tự tạo các bộ style mang dấu ấn cá nhân ở phần khai báo đầu file (Preamble) và gọi lại ở bất cứ đâu bằng khóa `style = <tên-style>`:

```latex
% 1. Định nghĩa một phong cách riêng của giáo viên tại Preamble:
\LPTikzDefineStyle{PhongCachThayA}[
  preset             = sgk-vietnam,
  exclude-mode       = band,
  band-width         = 4mm,
  region-style       = {fill=yellow!20, draw=red!80!black, very thick},
  line-1-style       = {blue!80!black, thick},
  line-2-style       = {teal!80!black, thick},
  vertex-label-style = {font=\small\bfseries, text=red!80!black, fill=white, inner sep=1.5pt}
]

% 2. Hoặc đặt làm mặc định cho toàn bộ tài liệu:
\LPTikzSet[ style = PhongCachThayA, width = 7.5cm ]

% 3. Hoặc truyền linh hoạt vào từng hình vẽ cụ thể:
\begin{tikzpicture}
  \LPTikzDrawRegion{Mien1}[ style = PhongCachThayA, show-projections = true ]
\end{tikzpicture}
```

---

### 2.4. Bốn Chế Độ Biểu Diễn Miền Bị Loại Bỏ (`exclude-mode`) — Giải Pháp Đột Phá Cho Hệ Nhiều BPT

Một vấn đề nhứcối trong SGK là khi hệ có từ 4 đến 6 bất phương trình, nếu gạch chéo toàn bộ mặt phẳng cho cả 6 bất phương trình thì hình vẽ sẽ bị đen đặc, chồng chéo rối mắt. `fastlinalg-tikz-driver` cung cấp khóa `exclude-mode` với 4 chế độ thông minh:

```
┌──────────────────────────────────┬──────────────────────────────────┐
│ 1. exclude-mode = full-hatch     │ 2. exclude-mode = band           │
│    (Gạch toàn phần từng nửa MP)  │    (Gạch dải băng hẹp dọc đường) │
│    Phù hợp khi hệ có 1 - 3 BPT.  │    Đỉnh cao thẩm mỹ cho >= 4 BPT!│
├──────────────────────────────────┼──────────────────────────────────┤
│ 3. exclude-mode = complement     │ 4. exclude-mode = none           │
│    (Gạch hợp nhất 1 lớp phần bù) │    (Không gạch bỏ, chỉ tô đậm    │
│    Dùng Even-Odd Rule: sạch 100%!│     đa giác miền nghiệm ở trong) │
└──────────────────────────────────┴──────────────────────────────────┘
```

* **`exclude-mode = full-hatch`:** Gạch chéo toàn bộ từng nửa mặt phẳng bị loại theo đúng truyền thống SGK Việt Nam (mỗi BPT một góc nghiêng và một màu nhạt khác nhau). Có kèm khóa phụ `skip-axes-hatch = true` để không cần gạch đè lên góc phần tư âm khi có điều kiện $x \ge 0, y \ge 0$.
* **`exclude-mode = band` *(Khuyên dùng cho bài toán thực tế nhiều ràng buộc)*:** Thay vì gạch kín cả mặt phẳng, lệnh chỉ vẽ một **dải băng gạch chéo rộng `band-width = 3.5mm`** nằm dọc theo mép bị loại của từng đường thẳng bờ $d_i$! Học sinh nhìn vào dải băng biết ngay nửa mặt phẳng nào bị loại, trong khi toàn bộ hình vẽ vẫn sáng sủa, thoáng đãng tuyệt đối!
* **`exclude-mode = complement`:** Sử dụng thuật toán hợp phần bù (TikZ `even odd rule`), gom tất cả các nửa mặt phẳng bị loại thành **một vùng hợp nhất duy nhất** xung quanh đa giác miền nghiệm và chỉ gạch chéo 1 lớp đồng nhất!
* **`exclude-mode = none`:** Không gạch bỏ bên ngoài, chỉ tô màu phần miền nghiệm khả thi bên trong.

---

## 3. TRỤ CỘT 2: PHÁT TRIỂN HỆ THỐNG LỆNH ĐỒ HỌA MỚI BAO PHỦ TOÀN DIỆN CHƯƠNG TRÌNH GDPT 2018

Dưới đây là đặc tả chi tiết **8 Lệnh Đồ họa TikZ (2 lệnh nâng cấp toàn diện + 6 lệnh phát triển mới)** theo chuẩn **100% Pure & Targeted Key-Value (`REV-005`)**, giải quyết trọn vẹn mọi dạng toán từ lớp 9 đến lớp 12 và đề thi THPT 2025+:

### 3.1. Tổng Quan Bản Đồ Ánh Xạ Lệnh Đồ Họa $\leftrightarrow$ Chương Trình Phổ Thông

| STT | Lệnh Đồ Họa TikZ | Bài Toán & Chủ Đề Chương Trình GDPT 2018 | Đối tượng đầu vào |
| :-: | :--- | :--- | :---: |
| **1** | `\LPTikzDrawSystem` *(Mới)* | **Toán 9 & Toán 10:** Minh họa hình học nghiệm của hệ 2 phương trình bậc nhất 2 ẩn (2 đường thẳng cắt nhau, song song, trùng nhau). | `lp_system` |
| **2** | `\LPTikzDrawRegion` *(Nâng cấp)* | **Toán 10:** Biểu diễn miền nghiệm của BPT và Hệ BPT bậc nhất 2 ẩn trên mặt phẳng tọa độ. | `lp_region` |
| **3** | `\LPTikzDrawStep` *(Mới)* | **Toán 10 (Sư phạm giảng dạy):** Vẽ từng bước (Step-by-step) quá trình gạch bỏ lần lượt từng nửa mặt phẳng từ BPT 1 đến BPT $k$. | `lp_region` |
| **4** | `\LPTikzDrawObjective` *(Mới)* | **Chuyên đề Toán 10.2:** Vẽ họ đường mức (Iso-profit lines) $ax + by = c$, véc-tơ gradient $\vec{n}=(a;b)$ trượt tìm đỉnh cực trị Max/Min. | `lp_opt` |
| **5** | `\LPTikzDrawLattice` *(Mới)* | **Bài toán Thực tế & Đề thi 2025+:** Chấm và đếm các điểm có tọa độ nguyên $(x;y) \in \mathbb{Z}^2$ trong miền nghiệm (Quy hoạch tuyến tính nguyên). | `lp_region` |
| **6** | `\LPTikzDrawParamLine` *(Mới)* | **Toán 10 (Vận dụng cao):** Vẽ họ đường thẳng chứa tham số $m$ ($d_m$) quay quanh điểm cố định $I(x_0; y_0)$ cắt miền nghiệm. | Biểu thức chứa $m$ |
| **7** | `\LPTikzTestPoint` *(Nâng cấp)* | **Toán 10 & Đề thi Đúng/Sai:** Chấm một hoặc nhiều điểm kiểm chứng $M(x_0; y_0)$ kèm đường dóng và nhãn $\checkmark / \times$. | `lp_region` |
| **8** | `\LPTikzExportCoords` *(Mới)* | **Tích hợp nâng cao với TikZ / `tkz-euclide`:** Xuất tự động các đỉnh đa giác thành `\coordinate (A), (B)...` để giáo viên vẽ thêm hình tùy ý. | `lp_region` / `lp_system` |

---

### 3.2. Đặc Tả Chi Tiết Các Lệnh Phát Triển Mới

#### 1. Minh họa Hình học Hệ Phương Trình Bậc Nhất 2 Ẩn: `\LPTikzDrawSystem` *(Lệnh Mới)*
* **Bối cảnh sư phạm:** Trong SGK Toán 9 và Toán 10, học sinh học cách giải hệ 2 phương trình bậc nhất 2 ẩn bằng phương pháp đồ thị: vẽ $d_1: a_1 x + b_1 y = c_1$ và $d_2: a_2 x + b_2 y = c_2$ để tìm tọa độ giao điểm.
* **Cú pháp Targeted:** `\LPTikzDrawSystem{ <sys-id> }[ <keys> ]`
* **Cú pháp Pure:** `\LPTikzDrawSystem[ id = <sys-id>, <keys> ]`
* **Cú pháp `expl3`:** `\fastlinalg_tikz_draw_system:nn { <sys_id> } { <keys> }`
* **Hành vi thông minh:**
  1. Tự động giải hệ để tìm giao điểm $M(x_0; y_0)$ (nếu hệ có nghiệm duy nhất) và các giao điểm của $d_1, d_2$ với hai trục $Ox, Oy$.
  2. Tự động căn chỉnh khung nhìn `window = auto` sao cho giao điểm $M$ nằm ở vùng trung tâm đẹp nhất của đồ thị.
  3. Vẽ hai đường thẳng với màu/kiểu nét phân biệt (`line-1-style`, `line-2-style`), gán nhãn phương trình dọc theo đường thẳng.
  4. Chấm điểm giao nhau $M$, vẽ đường dóng nét đứt vuông góc xuống trục $Ox$ (in giá trị phân số $x_0$) và trục $Oy$ (in giá trị phân số $y_0$).
* **Ví dụ sử dụng:**
  ```latex
  \LPSystem{he1}[ eq = { 2*x + y = 4, x - y = -1 } ]
  \begin{tikzpicture}
    \LPTikzDrawSystem{he1}[
      preset           = sgk-vietnam,
      width            = 6.5cm,
      intersection-tag = M,
      show-projections = true,
      show-intercepts  = true
    ]
  \end{tikzpicture}
  ```

---

#### 2. Vẽ Lũy Tiến Từng Bước Gạch Bỏ Nửa Mặt Phẳng: `\LPTikzDrawStep` *(Lệnh Mới)*
* **Bối cảnh sư phạm:** Khi giảng bài trên lớp hoặc viết lời giải chi tiết trong sách, giáo viên không muốn tung ra ngay hình vẽ cuối cùng đã gạch chéo 4 lần phức tạp, mà muốn trình bày dãy 3–4 hình liên tiếp: *Bước 1 (Vẽ và gạch BPT 1) $\rightarrow$ Bước 2 (Thêm BPT 2) $\rightarrow$ Bước 3 (Hoàn thiện đa giác miền nghiệm)*.
* **Cú pháp Targeted:** `\LPTikzDrawStep{ <reg-id> }[ step = <int | range>, <keys> ]`
* **Cú pháp Pure:** `\LPTikzDrawStep[ id = <reg-id>, step = <int | range>, <keys> ]`
* **Các chế độ của khóa `step`:**
  * `step = 2`: Chỉ vẽ riêng đường thẳng bờ thứ 2 và gạch bỏ nửa mặt phẳng của bất phương trình thứ 2.
  * `step = 1..2`: Vẽ lũy tiến các bất phương trình từ 1 đến 2 (giao của 2 nửa mặt phẳng đầu tiên).
  * `step = beamer`: Tự động sinh các lệnh `\only<1>{...} \only<2>{...} \only<3>{...}` cho phép trình chiếu hiệu ứng động từng bước trên một slide Beamer duy nhất!
* **Ví dụ sử dụng (Tạo chuỗi 3 hình minh họa ngang nhau trong SGK):**
  ```latex
  \begin{tikzpicture} \LPTikzDrawStep{Mien1}[step = 1,    width = 4.5cm, title = {Bước 1: $x + 2y \le 100$}] \end{tikzpicture}\hfill
  \begin{tikzpicture} \LPTikzDrawStep{Mien1}[step = 1..2, width = 4.5cm, title = {Bước 2: Thêm $2x + y \le 80$}] \end{tikzpicture}\hfill
  \begin{tikzpicture} \LPTikzDrawStep{Mien1}[step = all,  width = 4.5cm, title = {Bước 3: Miền nghiệm $OABC$}] \end{tikzpicture}
  ```

---

#### 3. Minh Họa Đường Mức Hàm Mục Tiêu & Trượt Véc-tơ Tìm Cực Trị: `\LPTikzDrawObjective` *(Lệnh Mới)*
* **Bối cảnh sư phạm:** Giải quyết bài toán Quy hoạch tuyến tính (Chuyên đề Toán 10.2). Học sinh thường không hiểu tại sao cực trị của $F(x,y) = ax + by$ lại đạt được tại đỉnh của đa giác, hoặc tại sao khi đường thẳng $ax + by = c$ song song với một cạnh thì mọi điểm trên cạnh đó đều là nghiệm tối ưu.
* **Cú pháp Targeted:** `\LPTikzDrawObjective{ <opt-id> }[ <keys> ]`
* **Cú pháp Pure:** `\LPTikzDrawObjective[ id = <opt-id>, <keys> ]`
* **Cú pháp `expl3`:** `\fastlinalg_tikz_draw_objective:nn { <opt_id> } { <keys> }`
* **Bảng tham số `l3keys` chuyên biệt:**

| Khóa (`key`) | Mặc định | Ý nghĩa Sư phạm & Đồ họa |
| :--- | :--- | :--- |
| `show-gradient` | `true` | Vẽ mũi tên véc-tơ pháp tuyến $\vec{n} = (a; b)$ tại gốc tọa độ (được chuẩn hóa độ dài thẩm mỹ) chỉ hướng tăng của hàm mục tiêu $F(x,y)$. |
| `levels` | `{0, max, min}` | Các đường mức $\Delta_c: ax + by = c$ cần vẽ. Nhận: `0` (đường qua gốc), `max` (đường qua đỉnh cực đại), `min` (đường qua đỉnh cực tiểu), `all-vertices` (vẽ họ đường mức đi qua tất cả các đỉnh), hoặc danh sách số cụ thể `{100, 200, 350}`. |
| `level-line-style` | `{dashed, red!80!black, thick}` | Style TikZ cho các đường thẳng đồng mức. |
| `optimal-line-style`| `{very thick, red, ->}` | Style nổi bật cho đường mức tiếp xúc tại đỉnh tối ưu. |
| `highlight-optimal`| `true` | Tự động vẽ vòng tròn hào quang (halo) quanh đỉnh đạt Max/Min; **nếu cực trị đạt trên cả một cạnh $AB$, tự động tô đậm đoạn thẳng $AB$ với nét dày `ultra thick`**! |
| `label-values` | `true` | Ghi nhãn giá trị $F = c$ trực tiếp trên từng đường mức. |

* **Ví dụ sử dụng:**
  ```latex
  \begin{tikzpicture}
    \LPTikzDrawRegion{MienKhaThi}[ preset = modern-color ]
    \LPTikzDrawObjective{LoiNhuanOpt}[
      show-gradient     = true,
      levels            = {0, all-vertices, max},
      highlight-optimal = true
    ]
  \end{tikzpicture}
  ```

---

#### 4. Biểu Diễn Lưới Điểm Nguyên Trong Miền Nghiệm (Quy Hoạch Tuyến Tính Nguyên): `\LPTikzDrawLattice` *(Lệnh Mới)*
* **Bối cảnh sư phạm:** Trong các bài toán thực tế (số lượng máy móc, số chuyến xe, số gói hàng) và các câu hỏi Vận dụng cao Phần II, Phần III đề thi THPT 2025+, nghiệm $(x; y)$ bắt buộc phải là **số nguyên** $(x; y) \in \mathbb{Z}^2$. Khi đỉnh đa giác có tọa độ phân số, cực trị thực tế phải tìm trên tập các điểm nút lưới nguyên nằm trong miền nghiệm!
* **Cú pháp Targeted:** `\LPTikzDrawLattice{ <reg-id> }[ <keys> ]`
* **Cú pháp Pure:** `\LPTikzDrawLattice[ id = <reg-id>, <keys> ]`
* **Bảng tham số `l3keys`:**

| Khóa (`key`) | Mặc định | Ý nghĩa Sư phạm & Đồ họa |
| :--- | :--- | :--- |
| `filter` | `feasible` | Chế độ lọc điểm nguyên: `feasible` (mọi điểm nguyên thuộc miền nghiệm, kể cả trên biên trừ biên ngặt $<, >$), `interior` (chỉ lấy điểm nguyên nằm hẳn bên trong), `boundary` (chỉ lấy điểm nguyên trên cạnh biên). |
| `point-style` | `{circle, fill=blue!70!black, inner sep=1.2pt}` | Style chấm các điểm nguyên thỏa mãn. |
| `show-coords` | `false` | Hiển thị tọa độ $(m; n)$ cạnh từng điểm nguyên (hữu ích khi số điểm nguyên ít, $\le 15$ điểm). |
| `optimize-obj` | Trống | Truyền tên hàm mục tiêu `<obj-id>` để lệnh tự động duyệt qua tất cả các điểm nguyên, **khoanh tròn điểm nguyên đạt giá trị $F(x,y)$ lớn nhất / nhỏ nhất**! |
| `count-into` | Trống | Lưu tổng số điểm nguyên đếm được vào một macro (ví dụ `count-into = \SoDiemNguyen`) để in trực tiếp vào lời giải! |

---

#### 5. Vẽ Họ Đường Thẳng Chứa Tham Số $m$ & Điểm Cố Định: `\LPTikzDrawParamLine` *(Lệnh Mới)*
* **Bối cảnh sư phạm:** Giải quyết các câu hỏi Vận dụng cao: *"Tìm tham số $m$ để đường thẳng $d_m: (m-1)x + y = 2m - 1$ cắt miền nghiệm (hoặc để hệ BPT có nghiệm)"*.
* **Cú pháp:** `\LPTikzDrawParamLine[ eq = { (m-1)*x + y = 2*m - 1 }, param = m, values = {-1, 0, 1, 3}, show-pivot = true, <keys> ]`
* **Chức năng:**
  1. Tự động tìm tọa độ **Điểm cố định (Pivot Point)** $I(x_0; y_0)$ mà họ đường thẳng $d_m$ luôn đi qua với mọi $m$, chấm điểm $I$ nổi bật trên đồ thị.
  2. Vẽ chùm đường thẳng đi qua $I$ ứng với danh sách giá trị `values = {...}` kèm nhãn $m = -1, m = 0\dots$ để học sinh trực quan hóa góc quay của đường thẳng khi $m$ biến thiên!

---

#### 6. Nâng Cấp Lệnh Chấm Điểm Thử Đa Điểm: `\LPTikzTestPoint` *(Nâng Cấp)*
* **Nâng cấp v2.2:** Thay vì chỉ chấm được 1 điểm đơn lẻ, cho phép truyền danh sách nhiều điểm thử cùng lúc (phục vụ câu hỏi trắc nghiệm 4 đáp án A, B, C, D: *"Điểm nào sau đây thuộc miền nghiệm?"*):
  ```latex
  \LPTikzTestPoint{MienKhaThi}[
    points           = { O(0,0), M(1,2), N(5,4), P(-1,3) },
    auto-verify      = true,
    show-projections = true,
    pass-style       = {circle, fill=green!60!black, inner sep=1.8pt},
    fail-style       = {cross out, draw=red, thick, inner sep=1.8pt}
  ]
  ```
* Với `auto-verify = true`, hệ thống tự động thay tọa độ từng điểm vào hệ BPT: nếu thỏa mãn thì chấm xanh kèm dấu $\checkmark$, nếu vi phạm thì đánh dấu nhân đỏ $\times$!

---

#### 7. Xuất Tọa Độ Đỉnh Thành Native TikZ Coordinates: `\LPTikzExportCoords` *(Lệnh Mới)*
* **Cú pháp:** `\LPTikzExportCoords{ <reg-id> }[ prefix = <str> ]`
* **Chức năng:** Tự động sinh các lệnh `\coordinate (O) at (0,0); \coordinate (A) at (0,5); \coordinate (B) at (4,3); ...` bên trong môi trường `tikzpicture` hiện hành.
* **Giá trị mở rộng vô hạn:** Sau khi các đỉnh đã trở thành TikZ coordinate chuẩn, giáo viên có thể dùng toàn bộ sức mạnh của TikZ hoặc gói `tkz-euclide` để thao tác tiếp:
  ```latex
  \begin{tikzpicture}
    \LPTikzDrawRegion{Mien1} % Đã tự động gọi \LPTikzExportCoords{Mien1}
    % Giáo viên tự vẽ thêm đường chéo AC, đường tròn, hoặc chú thích tùy ý:
    \draw[red, dashed, thick] (A) -- (C) node[midway, sloped, above] {Đường chéo $AC$};
    \node[pin=45:{Đỉnh tối ưu!}] at (B) {};
  \end{tikzpicture}
  ```

---

## 4. TRỤ CỘT 3: ĐÁNH GIÁ & GIẢI QUYẾT 6 VẤN ĐỀ KỸ THUẬT ĐỒ HỌA CHUYÊN SÂU (ARCHITECTURAL DEEP-DIVE)

Dựa trên tư duy logic về Hình học Tính toán (Computational Geometry) và giới hạn của động cơ TeX, dưới đây là 6 vấn đề kỹ thuật cốt lõi bắt buộc phải được chuẩn hóa trong lõi `fastlinalg-tikz-driver`:

### 4.1. Vấn Đề 1: Chống Tràn Kích Thước TeX (`Dimension too large`) & Co Giãn Tỉ Lệ Tự Động (`Auto-Scaling`)
* **Phân tích lỗi thực tế:**
  - Động cơ TeX giới hạn kích thước tối đa của mọi đối tượng đồ họa ở mức `16383.99998pt` ($\approx 575\text{ cm}$).
  - Trong các bài toán thực tế về kinh tế/sản xuất (SGK Toán 10), hệ số tự do thường là hàng trăm hoặc hàng nghìn: $20x + 30y \le 12000 \Rightarrow$ tọa độ các đỉnh ở mức $(600; 400)$.
  - Nếu vẽ trực tiếp tọa độ $(600, 400)$ với đơn vị mặc định `1cm` của TikZ, hình vẽ sẽ rộng $6\text{ mét}$, lập tức gây crash trình biên dịch LaTeX với lỗi `! Dimension too large`!
  - Ngược lại, nếu giáo viên tự nhân `scale=0.01`, thì khoảng cách trục vừa vặn nhưng **các bước nhảy lưới (grid) và nhãn trục vẫn chia theo mỗi đơn vị $1, 2, 3\dots 600$**, làm 600 con số in đè lên nhau thành một vệt đen đặc!
* **Giải pháp Kiến trúc trong `fastLinAlg`:**
  1. **Tách rời Hệ tọa độ Toán học (Logical Math Space) và Hệ tọa độ Giấy in (Physical Paper Space):**
     Cung cấp khóa `width = 7.5cm` và `height = auto | <dim>`. Driver tự động tính hệ số biến đổi affine:
     $$x_{\text{tikz}} = \frac{W_{\text{target}}}{x_{\max} - x_{\min}} \cdot x_{\text{math}}, \quad y_{\text{tikz}} = \frac{H_{\text{target}}}{y_{\max} - y_{\min}} \cdot y_{\text{math}}$$
  2. **Hỗ trợ Tỉ lệ Dị hướng (`aspect-ratio = auto | equal`):**
     Nếu trục $Ox$ biểu diễn "Số máy" ($x \in [0; 10]$) còn trục $Oy$ biểu diễn "Chi phí (nghìn đồng)" ($y \in [0; 5000]$), chế độ `aspect-ratio = auto` sẽ co trục $Ox$ và $Oy$ độc lập để hình vẽ luôn cân đối trong khung $7.5\text{ cm} \times 6\text{ cm}$!
  3. **Chia Vạch Trục Thông Minh (Heckbert's Nice Numbers Tick Algorithm):**
     Tự động chọn bước nhảy vạch chia trục $\Delta \in \{1, 2, 5\} \times 10^k$ sao cho trên mỗi trục chỉ có từ 5 đến 8 vạch chia chính, đảm bảo các con số không bao giờ đè lên nhau ở mọi quy mô tọa độ từ $10^{-3}$ đến $10^6$!

---

### 4.2. Vấn Đề 2: Thuật Toán Tự Động Tìm Hộp Bao Khung Nhìn (`window = auto`)
* **Phân tích bất cập:** Ở thiết kế cũ, người dùng phải tự khai báo `window = {-10:60, -10:60}`. Nhưng trước khi giải hệ BPT, giáo viên chưa biết các đỉnh đa giác nằm ở đâu. Nếu khai báo `window` quá nhỏ, thuật toán cắt đa giác sẽ cắt cụt mất đỉnh thật của miền nghiệm!
* **Giải pháp Kiến trúc (Thuật toán 2 Pha Tìm Khung Nhìn Tối Ưu):**
  Khi `window = auto` (đặt làm **mặc định mới**):
  1. **Pha 1 (Quét Giao điểm Đại số):** Solver giải tất cả $\binom{m}{2}$ cặp giao điểm giữa các đường thẳng bờ $d_i \cap d_j$ và các giao điểm của $d_i$ với hai trục tọa độ $Ox, Oy$.
  2. **Pha 2 (Đóng khung Thẩm mỹ):** Tìm tập hợp tất cả các giao điểm hữu hạn $(x_k, y_k)$ (luôn kèm gốc tọa độ $O(0,0)$), xác định hộp bao $[x_{\min}^*, x_{\max}^*] \times [y_{\min}^*, y_{\max}^*]$, sau đó cộng thêm khoảng đệm thẩm mỹ `window-padding = 25%` ở cả 4 phía.
  3. **Kết quả:** Giáo viên chỉ cần nhập hệ bất phương trình, **không bao giờ cần khai báo `window` thủ công** trừ khi muốn zoom vào một góc cụ thể!

---

### 4.3. Vấn Đề 3: Thuật Toán Đặt Nhãn Đỉnh Không Bao Giờ Đè Lên Nét Vẽ (Exterior Bisector Smart Label Placement)
* **Phân tích lỗi thẩm mỹ:** Nếu cố định vị trí nhãn kiểu `above right` cho mọi đỉnh, thì ở đỉnh bên trái hoặc đỉnh phía dưới, chữ $A, B, C$ sẽ nhảy vào bên trong miền nghiệm hoặc bị chính đường thẳng bờ cắt ngang qua chữ.
* **Giải pháp Hình học Tính toán:**
  1. Vì miền nghiệm khả thi $S$ luôn là một **đa giác lồi** có các đỉnh $P_1, P_2, \dots, P_k$ đã được sắp xếp ngược chiều kim đồng hồ (CCW), ta tính được tọa độ **Trọng tâm hình học (Centroid)** của đa giác:
     $$G = \left( \frac{1}{k}\sum_{i=1}^k x_i \; ; \; \frac{1}{k}\sum_{i=1}^k y_i \right)$$
  2. Tại mỗi đỉnh $P_i(x_i, y_i)$, véc-tơ hướng từ trọng tâm $G$ ra đỉnh $P_i$ là $\vec{v}_i = (x_i - x_G, y_i - y_G)$ luôn hướng **ra phía ngoài đa giác** theo đúng đường phân giác góc ngoài!
  3. Ta tính góc phương vị $\alpha_i = \text{atan2}(y_i - y_G, x_i - x_G)$ và đặt node nhãn tại `anchor = 180 + \alpha_i` (đẩy nhãn ra ngoài đỉnh một khoảng `3pt`), đồng thời bọc nhãn trong lớp nền bảo vệ `fill=white, fill opacity=0.85, text opacity=1, inner sep=1pt, rounded corners=1pt`.
  4. **Đảm bảo 100%:** Không bao giờ có nhãn đỉnh nào bị lọt vào trong đa giác hay bị đường gạch chéo làm mờ!

---

### 4.4. Vấn Đề 4: Xử Lý Chuẩn Xác Miền Nghiệm Không Bị Chặn (Unbounded Feasible Regions)
* **Phân tích lỗi toán học:** Khi miền nghiệm không bị chặn (ví dụ: $x + y \ge 2, x \ge 0, y \ge 0$), miền nghiệm mở rộng ra vô cực ở góc phần tư thứ nhất. Khi cắt bởi khung nhìn `window`, đa giác thu được sẽ có 2 cạnh thật (trên trục $Ox$, $Oy$ và đường $x+y=2$) và **2 cạnh giả nằm trên mép phải và mép trên của khung nhìn `window`**. Nếu lệnh vẽ dùng `\filldraw[fill=cyan!15, draw=blue, thick]` cho cả đa giác này, nó sẽ vẽ cả đường viền xanh đậm ở mép khung nhìn, khiến học sinh tưởng lầm miền nghiệm là một đa giác khép kín!
* **Giải pháp Kiến trúc:**
  - Trong cấu trúc dữ liệu `lp_region`, mỗi cạnh $E_j = P_j P_{j+1}$ của đa giác sau khi cắt đều được gắn cờ phân loại: `edge_type = true_boundary` (nằm trên đường bờ $d_i$) hoặc `edge_type = viewport_clip` (nằm trên mép khung nhìn `window`).
  - Khi render TikZ:
    1. Lệnh `\fill` tô màu nền cho toàn bộ vùng đa giác cắt trong khung nhìn.
    2. Lệnh `\draw` **chỉ vẽ viền trên các cạnh có `edge_type = true_boundary`** (nét liền nếu $\le, \ge$ và nét đứt nếu $<, >$), tuyệt đối **không vẽ nét viền trên các cạnh `viewport_clip`**!

---

### 4.5. Vấn Đề 5: Chế Độ Đề Thi Ẩn Phương Trình ("Đọc Đồ Thị Ngược" — `exam-blind-mode`)
* **Bối cảnh khảo thí:** Một dạng câu hỏi trắc nghiệm xuất hiện trong hầu hết các đề thi lớp 10 và đề thi THPT là: **Cho sẵn hình vẽ miền nghiệm trên mặt phẳng tọa độ (không ghi phương trình trên đường thẳng, chỉ ghi tọa độ các giao điểm của đường thẳng với trục $Ox, Oy$)**, yêu cầu học sinh xác định hệ bất phương trình tương ứng.
* **Giải pháp Thiết kế:**
  Bổ sung khóa `line-labels = id | eq | none` và `show-intercepts = true | false` vào `\LPTikzDrawRegion`:
  - `line-labels = id`: Chỉ ghi $d_1, d_2, d_3$ cạnh đường thẳng.
  - `line-labels = eq`: Ghi phương trình $2x + y = 4$ dọc theo đường thẳng (dành cho lời giải).
  - `line-labels = none` kết hợp `show-intercepts = true`: **Ẩn phương trình đường thẳng, tự động chấm và ghi rõ các con số giao điểm của đường bờ với trục $Ox$ và $Oy$** — tạo ra đề thi đọc đồ thị chuẩn xác 100% chỉ với 1 khóa!

---

### 4.6. Vấn Đề 6: Hiển Thị Phân Số Chính Xác Tuyệt Đối Trên Trục Tọa Độ (`Exact Rational Projection Ticks`)
* Khi vẽ đường dóng (`show-projections = true`) từ đỉnh $C\left(\frac{11}{2}; \frac{7}{3}\right)$ xuống trục $Ox$ và $Oy$:
  - Không bao giờ dùng tọa độ số thực xấp xỉ của PGF/TikZ (như `5.5` hay `2.333`).
  - Driver truy xuất trực tiếp phân số gốc từ Kernel số học hữu tỉ `L0` để in ra trục $Ox$ nhãn $\frac{11}{2}$ và trục $Oy$ nhãn $\frac{7}{3}$ (hoặc tự động chuyển sang số thập phân dấu phẩy $5{,}5$ nếu người dùng bật `number-format = dec`).
  - Nếu có hai đường dóng rơi xuống trục quá gần nhau (khoảng cách trên giấy $< 4\text{mm}$, ví dụ $\frac{11}{2} = 5{,}5$ và $5$), hệ thống tự động so le độ cao nhãn (`stagger-ticks = true`) hoặc gộp làm 1 để hai phân số trên trục không bao giờ đè lên nhau!

---

## 5. BẢNG TỔNG HỢP THAM SỐ KEY-VALUE (`l3keys`) MỞ RỘNG CỦA `\LPTikzDrawRegion`

Dưới đây là bảng đặc tả đầy đủ các khóa `l3keys` của lệnh trung tâm `\LPTikzDrawRegion` sau khi nâng cấp theo `REV-006`:

| Nhóm cấu hình | Khóa (`key`) | Kiểu / Giá trị nhận | Mặc định | Mô tả chức năng |
| :--- | :--- | :--- | :--- | :--- |
| **1. Chủ đề & Kích thước** | `id` | Chuỗi định danh | Bắt buộc | Tên đối tượng hệ BPT / miền nghiệm (`lp_region`). |
| | `preset` | `sgk-vietnam` \| `exam-bw` \| `modern-color` \| `beamer-slide` | `sgk-vietnam` | Chọn nhanh chủ đề đồ họa đóng gói sẵn. |
| | `style` | Tên style tự định nghĩa | Trống | Áp dụng style do giáo viên tạo qua `\LPTikzDefineStyle`. |
| | `width` | Kích thước LaTeX | `7.5cm` | Chiều rộng vật lý của hình vẽ (tự động co giãn chống tràn). |
| | `height` | Kích thước \| `auto` | `auto` | Chiều cao vật lý của hình vẽ. |
| | `aspect-ratio` | `equal` \| `auto` | `equal` | `equal` giữ tỉ lệ $1:1$ hai trục; `auto` co giãn độc lập hai trục. |
| **2. Hệ trục & Lưới** | `axes` | Boolean | `true` | Hiển thị trục tọa độ $Ox, Oy$ và gốc $O$. |
| | `grid` | Boolean | `false` | Hiển thị lưới tọa độ nền. |
| | `tick-step` | `auto` \| `{dx, dy}` \| `none` | `auto` | Bước nhảy chia vạch trục tọa độ (tự động chọn Nice Numbers). |
| | `show-intercepts`| Boolean | `false` | Tự động đánh dấu và ghi tọa độ giao điểm của các đường bờ với $Ox, Oy$. |
| **3. Đường bờ & Gạch bỏ**| `exclude-mode` | `full-hatch` \| `band` \| `complement` \| `none` | `full-hatch` | Chế độ gạch bỏ phần không thuộc miền nghiệm. |
| | `band-width` | Kích thước LaTeX | `3.5mm` | Độ rộng dải băng gạch chéo khi `exclude-mode = band`. |
| | `skip-axes-hatch`| Boolean | `true` | Không gạch đè phần âm của điều kiện chuẩn $x \ge 0, y \ge 0$ để thoáng hình. |
| | `line-labels` | `id` \| `eq` \| `none` | `id` | Ghi nhãn đường bờ là tên ($d_1, d_2$), phương trình, hoặc ẩn (cho đề thi). |
| **4. Đỉnh & Đường dóng** | `show-vertices` | Boolean | `true` | Chấm tròn các đỉnh của đa giác miền nghiệm. |
| | `vertex-labels` | `name` \| `coords` \| `both` \| `none` | `name` | Nhãn đỉnh: chỉ tên ($A$), chỉ tọa độ ($(0;5)$), hoặc cả hai ($A(0;5)$). |
| | `show-projections`| Boolean | `true` | Vẽ đường dóng nét đứt từ các đỉnh xuống trục $Ox, Oy$ kèm giá trị phân số. |
| | `export-coords` | Boolean | `true` | Xuất các đỉnh thành `\coordinate (A), (B)...` của TikZ. |
| **5. Truyền Style TikZ** | `axis-style` | TikZ options | Theo `preset` | Truyền style TikZ cho hệ trục tọa độ. |
| | `grid-style` | TikZ options | Theo `preset` | Truyền style TikZ cho lưới tọa độ. |
| | `line-style` | TikZ options | Theo `preset` | Truyền style TikZ chung cho các đường thẳng bờ ($\le, \ge$). |
| | `strict-line-style`| TikZ options | Theo `preset` | Truyền style TikZ riêng cho đường bờ BPT ngặt ($<, >$). |
| | `line-<i>-style` | TikZ options | Kế thừa | Truyền style TikZ cá biệt cho đường bờ thứ $i$ (ví dụ `line-1-style={red}`). |
| | `hatch-style` | TikZ options | Theo `preset` | Truyền style TikZ cho vùng gạch chéo bị loại bỏ. |
| | `region-style` | TikZ options | Theo `preset` | Truyền style TikZ cho đa giác miền nghiệm khả thi. |
| | `vertex-style` | TikZ options | Theo `preset` | Truyền style TikZ cho điểm nút đỉnh đa giác. |
| | `vertex-label-style`| TikZ options | Theo `preset` | Truyền style TikZ cho chữ nhãn đỉnh. |
| | `proj-style` | TikZ options | Theo `preset` | Truyền style TikZ cho đường dóng tọa độ. |

---

## 6. MINH HỌA SỨC MẠNH CỦA HỆ THỐNG LỆNH TIKZ MỚI TRONG THỰC TẾ GIẢNG DẠY

```latex
% ======================================================================
% TÌNH HUỐNG 1: VẼ ĐỀ THI ĐỌC ĐỒ THỊ NGƯỢC (IN ĐEN TRẮNG PHOTOCOPY)
% ======================================================================
\begin{tikzpicture}
  \LPTikzDrawRegion{MienDeThi}[
    preset          = exam-bw,        % Tối ưu in đen trắng photocopy
    exclude-mode    = complement,     % Gạch 1 lớp hợp nhất cực sạch
    line-labels     = none,           % Ẩn phương trình để hỏi học sinh
    show-intercepts = true,           % Hiện giao điểm trên trục Ox, Oy
    show-vertices   = false
  ]
\end{tikzpicture}

% ======================================================================
% TÌNH HUỐNG 2: BÀI GIẢNG QUY HOẠCH TUYẾN TÍNH NGUYÊN & ĐƯỜNG MỨC CỰC TRỊ
% ======================================================================
\begin{tikzpicture}
  % 1. Vẽ miền nghiệm với dải băng gạch biên hiện đại và tùy biến style riêng:
  \LPTikzDrawRegion{MienSanXuat}[
    preset          = modern-color,
    exclude-mode    = band,
    band-width      = 4mm,
    region-style    = {fill=yellow!15, draw=blue!80!black, very thick},
    line-1-style    = {red!80!black, thick},
    vertex-labels   = both
  ]
  % 2. Chấm tất cả các phương án nguyên (x, y thuộc Z) trong miền nghiệm:
  \LPTikzDrawLattice{MienSanXuat}[
    filter          = feasible,
    point-style     = {circle, fill=teal, inner sep=1.2pt}
  ]
  % 3. Vẽ véc-tơ gradient và đường mức trượt qua đỉnh tối ưu:
  \LPTikzDrawObjective{LoiNhuanMax}[
    show-gradient     = true,
    levels            = {0, max},
    optimal-line-style= {ultra thick, red, ->}
  ]
\end{tikzpicture}
```

---

## 7. ĐỀ XUẤT CẬP NHẬT ĐỒNG BỘ VÀO TÀI LIỆU THIẾT KẾ GỐC `design_02`

Để toàn bộ những cải tiến đột phá này trở thành chuẩn mực chính thức của dự án, đề xuất cập nhật tài liệu gốc [design-002_2026-11-19_api-fastlinalg-lpcompute.md](../design/design-002_2026-11-19_api-fastlinalg-lpcompute.md) lên **phiên bản v2.2**:

1. **Nâng cấp toàn diện Section 5.6 (`fastlinalg-tikz-driver.sty`):**
   - Bổ sung Kiến trúc Style 3 Tầng (`preset`, Layer-specific `<layer>-style`, và `\LPTikzDefineStyle` / `\LPTikzSet`).
   - Đặc tả đầy đủ 4 chế độ gạch bỏ `exclude-mode` (`full-hatch`, `band`, `complement`, `none`).
   - Đưa toàn bộ **8 lệnh đồ họa TikZ** (`\LPTikzDrawRegion`, `\LPTikzDrawSystem`, `\LPTikzDrawStep`, `\LPTikzDrawObjective`, `\LPTikzDrawLattice`, `\LPTikzDrawParamLine`, `\LPTikzTestPoint`, `\LPTikzExportCoords`) vào danh mục API chính thức và Bảng Master Cheat Sheet (Mục 5.0.3).
2. **Bổ sung Phân hệ Thuật toán Đồ họa Tính toán vào Section 3 / Section 5.6:**
   - Ghi nhận 6 cơ chế tự động hóa: `window = auto` (2-Phase Auto-Bounding Box), `width = 7.5cm` (Auto-Scaling chống lỗi `Dimension too large` + Nice Numbers Tick), Đặt nhãn theo phân giác ngoài đa giác lồi, Phân biệt cạnh thật và cạnh cắt khung nhìn cho miền không bị chặn.
3. **Cập nhật MWE Section 6 & Lộ trình Section 7 (Giai đoạn 4):**
   - Cập nhật ví dụ minh họa sử dụng hệ thống `preset`, truyền style tùy biến và vẽ đường mức tối ưu hóa.
