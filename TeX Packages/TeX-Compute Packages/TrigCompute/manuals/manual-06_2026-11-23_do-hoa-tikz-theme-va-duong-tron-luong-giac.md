# fastTrig -- Sổ tay Hướng dẫn Người dùng (User Manual)
## Tập 6: Đồ họa TikZ -- Hệ Chủ đề Mỹ thuật, Bảng màu và Đường tròn Lượng giác

---

### Thông tin Tài liệu
- **Gói phần mềm:** `fasttrig` (v3.0.0, phát hành 2026-11-23)
- **Tập tài liệu:** Tập 6 / 8 tập (`manual-06`)
- **Chủ đề trung tâm:** Động cơ đồ họa TikZ (`fasttrig-tikz-driver.sty` & `fasttrig-tikz-themes.code.tex`), kiến trúc 5 lớp hiển thị PGF z-order, 5 bộ chủ đề giao diện thẩm mỹ và kỹ thuật vẽ đường tròn lượng giác trọn gói hoặc ghép lớp.
- **Tài liệu liên quan:** [README Master Portal](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/README.md) | [Tập 1: Khởi động Nhanh](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-01_2026-11-23_khoi-dong-nhanh-va-quy-tac-su-dung.md) | [Tập 4: Phương trình & Họ nghiệm](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-04_2026-11-23_phuong-trinh-tham-so-bat-phuong-trinh-va-ho-nghiem.md) | [Tập 5: Bảng biểu & Khảo thí](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-05_2026-11-23_bang-bieu-loi-giai-sgk-va-khao-thi-thpt-2025.md) | [Tập 7: Đồ thị Sóng & Tam giác](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-07_2026-11-23_do-hoa-tikz-do-thi-song-tam-giac-mo-hinh-va-toa-do.md)

---

### Mục lục Tập 6
1. [Kiến trúc Đồ họa TikZ Lõi: 5 Lớp Z-Order & 11 Màu Sắc Thẩm mỹ](#1-kien-truc-do-hoa-tikz-loi-5-lop-z-order--11-mau-sac-tham-my)
2. [Bộ Chủ đề Giao diện (Themes) & Thiết lập Phong cách](#2-bo-chu-de-giao-dien-themes--thiet-lap-phong-cach)
   - 2.1 [\TrigTikzSet](#cmd-trigtikzset) -- Cấu hình chủ đề, bán kính và nền toàn cục
   - 2.2 [\TrigTikzDefineStyle](#cmd-trigtikzdefinestyle) -- Định nghĩa phong cách hiển thị hình học cá nhân hóa
3. [Vẽ Đường tròn Lượng giác Trọn gói & Ghép lớp Độc lập](#3-ve-duong-tron-luong-giac-tron-goi--ghep-lop-doc-lap)
   - 3.1 [\TrigTikzUnitCircle](#cmd-trigtikzunitcircle) -- Vẽ trọn gói bức tranh đường tròn lượng giác SGK
   - 3.2 [\TrigTikzBaseCircle](#cmd-trigtikzbasecircle) -- Dựng đường tròn cơ sở, hệ trục tọa độ và vạch chia
   - 3.3 [\TrigTikzDirectedArc](#cmd-trigtikzdirectedarc) -- Vẽ cung định hướng và cung xoắn ốc Archimedes
   - 3.4 [\TrigTikzPlotPoints](#cmd-trigtikzplotpoints) -- Chấm điểm ngọn, đa giác đối xứng và chống đè nhãn
   - 3.5 [\TrigTikzAxisLine](#cmd-trigtikzaxisline) -- Vẽ đường cắt trục sin, cos và đường gióng nghiệm

---

### 1. Kiến trúc Đồ họa TikZ Lõi: 5 Lớp Z-Order & 11 Màu Sắc Thẩm mỹ

#### 1.1 Kiến trúc 5 Lớp Hiển thị PGF (Immutable 5-Layer Z-Order)
Một trong những lỗi phổ biến nhất khi vẽ hình toán học bằng TikZ thuần là hiện tượng **nét đè chữ**: đường tròn hoặc tia nối vô tình cắt ngang qua nhãn ký hiệu góc, số đo tọa độ hoặc điểm chấm nghiệm.

`fasttrig` giải quyết dứt điểm vấn đề này bằng kiến trúc phân lớp Z-order bất biến gồm 5 lớp chuyên biệt, bảo đảm các thành phần luôn được vẽ theo đúng thứ tự từ dưới lên trên:

```
    Lớp 5: ftlabels   ───> Nhãn điểm, nhãn số đo, tên trục (Luôn ở trên cùng)
    Lớp 4: ftpoints   ───> Điểm tròn nghiệm, dấu x loại trừ ĐKXĐ
    Lớp 3: ftmain     ───> Đường tròn chính, cung định hướng, đa giác nghiệm
    Lớp 2: ftgrid     ───> Trục tọa độ, lưới chia, các góc phần tư, trục tiếp tuyến
    Lớp 1: ftbg       ───> Nền hình học, vùng tô bóng miền nghiệm bất phương trình
```

Nhờ cơ chế này, dù bạn gọi lệnh vẽ nhãn trước hay sau, TikZ vẫn định tuyến nhãn vào đúng lớp `ftlabels`, giúp văn bản luôn nổi rõ ràng, sắc nét và không bao giờ bị nét vẽ che khuất.

#### 1.2 Bảng 11 Màu Sắc Công khai (`ft*`)
Gói cung cấp sẵn 11 mã màu chuẩn RGB độ tương phản cao, tối ưu cho cả in ấn giấy trắng lẫn trình chiếu:

| Tên màu | Giá trị RGB | Mô tả công dụng sư phạm |
| :--- | :--- | :--- |
| `ftBlue` | `(25, 118, 210)` | Màu xanh dương chuẩn SGK, dùng cho đường tròn lượng giác và đồ thị sóng sin. |
| `ftRed` | `(211, 47, 47)` | Màu đỏ nổi bật, dùng cho điểm nghiệm được nhận, đường cắt trục tọa độ. |
| `ftGreen` | `(56, 142, 60)` | Màu xanh lá cây, dùng cho đa giác đối xứng nối các họ nghiệm. |
| `ftOrange` | `(245, 124, 0)` | Màu cam ấm, dùng cho cung định hướng và góc xoay tia. |
| `ftPurple` | `(123, 31, 162)` | Màu tím hoa cà, dùng cho các trục phụ hoặc đồ thị tham số. |
| `ftCyan` | `(0, 151, 167)` | Màu xanh lơ thanh lịch, dùng cho trục tiếp tuyến tang và cotang. |
| `ftGold` | `(251, 192, 45)` | Màu vàng kim loại, dùng cho điểm nhấn nổi bật trên nền tối. |
| `ftGray` | `(117, 117, 117)` | Màu xám trung tính, dùng cho điểm ngọn bị loại trừ bởi điều kiện xác định. |
| `ftLightGray` | `(224, 224, 224)` | Màu xám nhạt, dùng cho lưới tọa độ và vạch chia phụ. |
| `ftDarkInk` | `(33, 37, 41)` | Màu mực đen đậm, dùng cho hệ trục $Ox, Oy$ và nhãn ký hiệu chuẩn. |
| `ftBlueprintBg` | `(13, 35, 66)` | Màu xanh thẫm kỹ thuật, dùng làm màu nền cho chủ đề kỹ sư (`blueprint-dark`). |

#### 1.3 Năm Bộ Chủ đề Giao diện Mỹ thuật (Preset Themes)
1. **`sgk-vietnam` (Mặc định):** Phù hợp với màu sắc sách giáo khoa Việt Nam hiện hành (đường tròn xanh `ftBlue`, điểm nghiệm đỏ `ftRed`, trục đen `ftDarkInk`, đa giác xanh lá `ftGreen`).
2. **`exam-bw`:** Tối ưu hóa cho photocopy và in ấn đề thi đen trắng, vạch nét rõ ràng, phân biệt điểm nhận (đen đặc) và điểm loại (xám kèm dấu chéo).
3. **`modern-color`:** Tươi sáng, hiện đại, thích hợp cho tài liệu bồi dưỡng học sinh giỏi hoặc sách chuyên khảo màu.
4. **`beamer-slide`:** Độ tương phản cực cao, kích thước nhãn đậm nét, tối ưu cho màn hình máy chiếu và bài giảng điện tử Beamer.
5. **`blueprint-dark`:** Phong cách bản vẽ kỹ thuật nền xanh thẫm `ftBlueprintBg`, chữ trắng và đường nét màu vàng kim/xanh lơ phát sáng.

---

### 2. Bộ Chủ đề Giao diện (Themes) & Thiết lập Phong cách

#### 2.1 \TrigTikzSet
<a id="cmd-trigtikzset"></a>

##### 1. Tên lệnh & Cú pháp chuẩn
```latex
\TrigTikzSet[theme=..., bg=..., dark-theme=true|false, radius=...]
```

##### 2. Bảng tham số & Khóa tùy chọn
| Khóa tùy chọn | Kiểu dữ liệu | Mặc định | Ý nghĩa & Quy tắc định dạng |
| :--- | :--- | :--- | :--- |
| `theme` | `chuỗi` | `sgk-vietnam` | Chọn chủ đề mặc định toàn cục: `sgk-vietnam`, `exam-bw`, `modern-color`, `beamer-slide`, `blueprint-dark` hoặc tên phong cách cá nhân đã định nghĩa qua `\TrigTikzDefineStyle`. |
| `bg` | `chuỗi` | `auto` | Màu nền: `auto` (kế thừa theo theme), `none` (trong suốt) hoặc mã màu TikZ cụ thể. |
| `dark-theme` | `boolean` | `false` | Bật chế độ nền tối (tự động đảo màu chữ và trục sang trắng sáng). |
| `radius` | `kích thước` | `2.5cm` | Bán kính mặc định toàn cục cho các đường tròn lượng giác sau này. |

##### 3. Cơ chế hoạt động & Quy tắc kết xuất
- Lệnh áp dụng cấu hình cho toàn bộ các lệnh vẽ TikZ xuất hiện sau nó trong tài liệu (ở phạm vi nhóm hiện tại hoặc toàn cục nếu đặt ở preamble).
- Cho phép người dùng chuyển đổi toàn bộ hình vẽ trong sách từ chế độ màu SGK sang chế độ in đen trắng thi cử chỉ bằng một dòng lệnh duy nhất `\TrigTikzSet[theme=exam-bw]`.

##### 4. Trạng thái và Dữ liệu Payload
- Cập nhật các biến cấu hình nội bộ. Không yêu cầu đối tượng lưu trữ.

##### 5. Các bẫy thường gặp & Xử lý lỗi
- **Truyền tên theme chưa định nghĩa:** Nếu nhập tên theme lạ, hệ thống sẽ tự động khôi phục về chủ đề mặc định `sgk-vietnam` để tài liệu không bị gián đoạn biên dịch.

##### 6. Mã nguồn MWE hoàn chỉnh chạy được
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\subsection*{Cấu hình Bộ Chủ đề Đồ họa Toàn cục}
% Thiết lập chủ đề in ấn đề thi đen trắng cho toàn bộ tài liệu
\TrigTikzSet[theme=exam-bw, radius=2.2cm]

\TrigSolveEq{ptMau}[expr={ sin(x) = 1/2 }, var=x]

\noindent Hình vẽ tự động áp dụng chủ đề đen trắng \texttt{exam-bw}:
\par\noindent\TrigTikzUnitCircle{ptMau}

\bigskip
% Chuyển sang chủ đề hiện đại
\TrigTikzSet[theme=modern-color, radius=2.5cm]
\noindent Hình vẽ sau khi chuyển sang chủ đề \texttt{modern-color}:
\par\noindent\TrigTikzUnitCircle{ptMau}

\end{document}
```

---

#### 2.2 \TrigTikzDefineStyle
<a id="cmd-trigtikzdefinestyle"></a>

##### 1. Tên lệnh & Cú pháp chuẩn
```latex
\TrigTikzDefineStyle{<style-name>}[preset=..., bg=..., circle-color=..., accept-color=..., ...]
```

##### 2. Bảng tham số & Khóa tùy chọn
| Tham số / Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa & Quy tắc định dạng |
| :--- | :--- | :--- | :--- |
| `{<style-name>}` | Tham số bắt buộc | *(Bắt buộc)* | Tên định danh của phong cách đồ họa mới cần tạo (ví dụ: `my-green`, `giao-an-vip`). |
| `preset` | `chuỗi` | `sgk-vietnam` | Bộ theme nền tảng làm gốc kế thừa trước khi ghi đè các màu sắc riêng biệt. |
| `bg` | `chuỗi` | `auto` | Màu nền của hình vẽ (`auto`, `none` hoặc tên màu). |
| `circle-color` | `chuỗi` | *(Theo preset)* | Màu của đường tròn lượng giác chính. |
| `accept-color` | `chuỗi` | *(Theo preset)* | Màu của các điểm ngọn nghiệm được nhận. |
| `exclude-color`| `chuỗi` | *(Theo preset)* | Màu của các điểm ngọn bị loại bỏ do ĐKXĐ. |
| `arc-color` | `chuỗi` | *(Theo preset)* | Màu của cung góc định hướng hoặc cung nghiệm BPT. |
| `wave-color` | `chuỗi` | *(Theo preset)* | Màu vẽ đường cong hàm sóng. |
| `label-color` | `chuỗi` | *(Theo preset)* | Màu sắc của nhãn chữ và ký hiệu toán. |

##### 3. Cơ chế hoạt động & Quy tắc kết xuất
- Lệnh đăng ký một kiểu phối màu mới vào danh mục phong cách của `fasttrig`.
- Sau khi định nghĩa, bạn có thể gọi tên phong cách này ở bất kỳ lệnh vẽ nào qua khóa `theme=<style-name>` hoặc đặt làm mặc định qua `\TrigTikzSet[theme=<style-name>]`.

##### 4. Trạng thái và Dữ liệu Payload
- Lưu trữ cấu hình vào bảng định nghĩa phong cách toàn cục của hệ thống.

##### 5. Các bẫy thường gặp & Xử lý lỗi
- Tên phong cách nên đặt ngắn gọn bằng chữ cái không dấu, dấu gạch ngang (ví dụ `style-a`).

##### 6. Mã nguồn MWE hoàn chỉnh chạy được
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\subsection*{Tạo và Ứng dụng Phong cách Mỹ thuật Cá nhân}
% Định nghĩa phong cách "tim-mong-mo" với đường tròn tím và nghiệm vàng
\TrigTikzDefineStyle{tim-vang}[
  preset       = sgk-vietnam,
  circle-color = ftPurple,
  accept-color = ftOrange,
  label-color  = ftDarkInk
]

\TrigSolveEq{ptDemo}[expr={ cos(2*x) = 0 }, var=x]

\noindent Biểu diễn nghiệm với phong cách tùy biến \texttt{tim-vang}:
\par\noindent\TrigTikzUnitCircle{ptDemo}[theme=tim-vang, connect-polygon=true]

\end{document}
```

---

### 3. Vẽ Đường tròn Lượng giác Trọn gói & Ghép lớp Độc lập

```
                      \TrigTikzUnitCircle (Lệnh trọn gói cấp cao)
                                   │
      ┌────────────────────────────┼────────────────────────────┐
      ▼                            ▼                            ▼
\TrigTikzBaseCircle      \TrigTikzDirectedArc         \TrigTikzPlotPoints
(Trục, đường tròn,       (Cung định hướng,            (Nghiệm, đa giác,
tiếp tuyến, vạch chia)   cung xoắn Archimedes)        chống đè nhãn)
                                   │
                                   ▼
                          \TrigTikzAxisLine
                          (Đường cắt giá trị, gióng nghiệm)
```

---

#### 3.1 \TrigTikzUnitCircle
<a id="cmd-trigtikzunitcircle"></a>

##### 1. Tên lệnh & Cú pháp chuẩn
```latex
\TrigTikzUnitCircle{<id>}[radius=..., show-excluded=true|false, connect-polygon=true|false, ...]
```

##### 2. Bảng tham số & Khóa tùy chọn
| Tham số / Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa & Quy tắc định dạng |
| :--- | :--- | :--- | :--- |
| `{<id>}` | Tham số bắt buộc | *(Bắt buộc)* | Định danh đối tượng toán học cần vẽ: phương trình (`equation`), nghiệm sau loại (`roots`), góc (`angle`), bất phương trình (`inequality`). |
| `radius` | `kích thước` | `2.5cm` | Bán kính đường tròn lượng giác trên trang vẽ. |
| `axes` | `boolean` | `true` | Vẽ hệ trục tọa độ vuông góc $Ox, Oy$. |
| `axis-labels` | `danh sách` | `x, y` | Nhãn tên hai trục tọa độ (mặc định là $x$ và $y$, hoặc $\cos, \sin$). |
| `quadrants` | `boolean` | `false` | Hiển thị các chữ số La Mã biểu diễn 4 góc phần tư (I, II, III, IV). |
| `tangent-axes` | `chuỗi` | `none` | Hiển thị trục tiếp tuyến phụ: `none`, `tan` (trục đứng tại $x=1$), `cot` (trục ngang tại $y=1$), hoặc `both`. |
| `show-special-ticks` | `boolean` | `false` | Hiển thị các vạch chia góc đặc biệt ($\pm\frac{\pi}{6}, \pm\frac{\pi}{4}, \pm\frac{\pi}{3}, \dots$). |
| `show-projections` | `boolean` | `false` | Vẽ các đoạn gióng nét đứt từ điểm ngọn vuông góc vào hai trục tọa độ. |
| `show-excluded` | `boolean` | `true` | Đánh dấu các điểm ngọn bị loại bằng vòng tròn rỗng kèm dấu gạch chéo đỏ $\times$. |
| `connect-polygon` | `boolean` | `false` | Tự động nối các điểm nghiệm liên tiếp thành một đa giác đều/đối xứng lồi. |
| `show-arc` | `chuỗi` | `auto` | Vẽ cung góc quay xuất phát từ điểm gốc $(1, 0)$ đến điểm ngọn. |
| `step` | `chuỗi` | `none` | Chế độ trình chiếu: `none` hoặc `beamer` (tự động phân rã thành các slide nối tiếp `\only<1>`, `\only<2>` trong Beamer). |
| `theme` | `chuỗi` | *(Mặc định)* | Áp dụng chủ đề cục bộ cho riêng hình vẽ này. |
| `context` | `chuỗi` | `auto` | Môi trường nhúng: `auto` (tự bọc `tikzpicture` nếu gọi độc lập), `standalone`, `inline`. |

##### 3. Cơ chế hoạt động & Quy tắc kết xuất
- **Tự động nhận diện bản chất đối tượng:**
  - Nếu `<id>` là phương trình/họ nghiệm: Lệnh tự động lấy toàn bộ danh sách điểm ngọn trên đường tròn, sắp xếp theo chiều dương lượng giác.
  - Nếu có điểm bị loại bởi điều kiện xác định: Hệ thống vẽ điểm hợp lệ bằng hình tròn tô đặc màu `accept-color` và điểm vi phạm bằng dấu chéo `\times` màu xám/đỏ.
  - Nếu `<id>` là bất phương trình (`inequality`): Lệnh tự động tô bóng miền cung nghiệm trên đường tròn và phân biệt chính xác mút tròn tô đặc (biên đóng $\ge, \le$) hay mút tròn rỗng (biên mở $>, <$).
- **Thuật toán Đẩy nhãn Tự động Chống đè chữ (Angular Repulsion Algorithm):**
  Khi hai điểm nghiệm nằm rất sát nhau trên đường tròn (khoảng cách góc $< 15^\circ$), hệ thống tự động đẩy vị trí nhãn của điểm thứ hai ra xa tâm hơn theo phương bán kính, đảm bảo nhãn số đo không bao giờ bị dính đè lên nhau.

##### 4. Trạng thái và Dữ liệu Payload
- Truy xuất trực tiếp dữ liệu từ kho lưu trữ toàn cục đối với `<id>`.

##### 5. Các bẫy thường gặp & Xử lý lỗi
- **Dùng trong Beamer:** Khi đặt `step=beamer`, nếu chạy trong lớp tài liệu thông thường (`article`), hệ thống sẽ kích hoạt cơ chế thoái lui an toàn (*graceful fallback*), vẽ hình tĩnh hoàn chỉnh mà không báo lỗi.

##### 6. Mã nguồn MWE hoàn chỉnh chạy được
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\subsection*{Vẽ Đường tròn Lượng giác Hoàn chỉnh}
% 1. Phương trình có điều kiện loại nghiệm
\TrigSolveEq{ptMau}[expr={ cos(3*x) = 0 }, var=x]
\TrigExcludeRoots{ptMau}[exclude={ cos(x) = 0 }, into=nghiemThoa]

\noindent Điểm nghiệm nhận (chấm tròn đỏ) và điểm loại trừ (dấu $\times$):
\par\noindent\TrigTikzUnitCircle{nghiemThoa}[
  radius          = 2.6cm,
  connect-polygon = true,
  show-excluded   = true,
  quadrants       = true
]

\bigskip
% 2. Biểu diễn cung nghiệm bất phương trình lượng giác
\TrigSolveIneq{bptMau}[expr={ sin(x) > 1/2 }, var=x]

\noindent Cung nghiệm bất phương trình $\sin x > \frac{1}{2}$ tô bóng nổi bật:
\par\noindent\TrigTikzUnitCircle{bptMau}[
  theme        = modern-color,
  tangent-axes = tan
]

\end{document}
```

---

#### 3.2 \TrigTikzBaseCircle
<a id="cmd-trigtikzbasecircle"></a>

##### 1. Tên lệnh & Cú pháp chuẩn
```latex
\TrigTikzBaseCircle[radius=..., axes=true|false, quadrants=true|false, tangent-axes=none|tan|cot|both]
```

##### 2. Bảng tham số & Khóa tùy chọn
| Khóa tùy chọn | Kiểu dữ liệu | Mặc định | Ý nghĩa & Quy tắc định dạng |
| :--- | :--- | :--- | :--- |
| `radius` | `kích thước` | `2.5cm` | Bán kính đường tròn cơ sở. |
| `axes` | `boolean` | `true` | Vẽ trục hoành $Ox$ và trục tung $Oy$ có mũi tên định hướng. |
| `axis-labels` | `danh sách` | `x, y` | Nhãn tên hai trục tọa độ. |
| `quadrants` | `boolean` | `false` | Bật/tắt nhãn 4 góc phần tư La Mã (I, II, III, IV). |
| `tangent-axes` | `chuỗi` | `none` | Vẽ trục tiếp tuyến: `none`, `tan` ($x=1$), `cot` ($y=1$) hoặc `both`. |
| `show-special-ticks` | `boolean` | `false` | Đánh dấu các vạch chia góc đặc biệt trên đường tròn. |
| `theme` | `chuỗi` | *(Mặc định)* | Chủ đề hiển thị. |
| `context` | `chuỗi` | `auto` | Ngữ cảnh vẽ: `auto`, `standalone` hoặc `inline` (dùng trong môi trường `tikzpicture` sẵn có). |

##### 3. Cơ chế hoạt động & Quy tắc kết xuất
- Lệnh vẽ phần khung nền tảng của đường tròn lượng giác.
- Tự động nhận diện ngữ cảnh: nếu đặt độc lập, lệnh tự tạo môi trường `\begin{tikzpicture}...\end{tikzpicture}`; nếu đặt bên trong một khối `tikzpicture` đã mở, lệnh vẽ lồng ghép trực tiếp mà không sinh lỗi lồng môi trường.

##### 4. Trạng thái và Dữ liệu Payload
- Không yêu cầu đối tượng nguồn.

##### 5. Các bẫy thường gặp & Xử lý lỗi
- Được dùng làm lớp khung đầu tiên khi bạn muốn tự vẽ thêm các đối tượng TikZ thủ công bằng tay.

##### 6. Mã nguồn MWE hoàn chỉnh chạy được
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\subsection*{Dựng Khung Đường tròn Cơ sở và Trục Tiếp tuyến}
\begin{tikzpicture}
  % Dựng đường tròn cơ sở bán kính 2.5cm kèm cả trục tan và cot
  \TrigTikzBaseCircle[
    radius       = 2.5cm,
    quadrants    = true,
    tangent-axes = both
  ]
  % Vẽ thêm điểm tùy ý bằng lệnh TikZ thuần
  \fill[red] (2.5, 0) circle (2pt) node[below right] {$A(1;0)$};
\end{tikzpicture}

\end{document}
```

---

#### 3.3 \TrigTikzDirectedArc
<a id="cmd-trigtikzdirectedarc"></a>

##### 1. Tên lệnh & Cú pháp chuẩn
```latex
\TrigTikzDirectedArc[start=..., end=..., spiral=auto|none|true, radius=..., label=...]
```

##### 2. Bảng tham số & Khóa tùy chọn
| Khóa tùy chọn | Kiểu dữ liệu | Mặc định | Ý nghĩa & Quy tắc định dạng |
| :--- | :--- | :--- | :--- |
| `start` | `chuỗi` | `0` | Góc bắt đầu (hỗ trợ góc độ hoặc biểu thức radian chứa `pi`). |
| `end` | `chuỗi` | `pi/2` | Góc kết thúc của cung quay. |
| `spiral` | `chuỗi` | `auto` | Chế độ xoắn ốc Archimedes: `auto` (tự động bật khi góc quay $|\Delta\alpha| > 2\pi$), `none` (chỉ vẽ cung tròn bán kính cố định), `true` (ép buộc vẽ xoắn ốc). |
| `radius` | `kích thước` | `2.5cm` | Bán kính quy chiếu đường tròn. Cung quay sẽ có bán kính thu nhỏ tỉ lệ để nằm gọn trong lòng đường tròn. |
| `label` | `chuỗi` | *(Rỗng)* | Ký hiệu nhãn toán học đặt tại vị trí trung điểm cung (ví dụ: `\alpha`, `\frac{13\pi}{6}`). |

##### 3. Cơ chế hoạt động & Quy tắc kết xuất
- Tự động xác định chiều quay: nếu $\text{end} > \text{start}$, mũi tên chỉ ngược chiều kim đồng hồ (chiều dương); nếu $\text{end} < \text{start}$, mũi tên chỉ cùng chiều kim đồng hồ (chiều âm).
- **Thuật toán Cung Xoắn ốc Archimedes:** Với các góc lượng giác lớn hơn 1 vòng tròn ($> 2\pi$ hoặc $< -2\pi$), nếu vẽ cung tròn thông thường thì các vòng sau sẽ đè khít lên vòng trước khiến người học không đếm được số vòng quay. Ở chế độ `spiral=auto`, bán kính cung $r(\theta)$ tự động nở dần theo góc quay, tạo thành đường xoắn ốc Archimedes mỹ thuật trực quan.

##### 4. Trạng thái và Dữ liệu Payload
- Tính toán trực tiếp từ các tham số hình học được truyền vào.

##### 5. Các bẫy thường gặp & Xử lý lỗi
- Bọc dấu ngoặc nhọn `{...}` quanh các biểu thức góc có chứa phép chia hoặc phân số LaTeX (như `end={13*pi/6}`, `label={\frac{13\pi}{6}}`).

##### 6. Mã nguồn MWE hoàn chỉnh chạy được
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\subsection*{Vẽ Cung Định hướng và Cung Xoắn ốc Góc Lớn}
\begin{tikzpicture}
  \TrigTikzBaseCircle[radius=2.5cm]
  % Góc quay lớn hơn 2pi: 13pi/6 = 2pi + pi/6
  \TrigTikzDirectedArc[
    start  = 0,
    end    = {13*pi/6},
    spiral = auto,
    label  = {\alpha = \frac{13\pi}{6}}
  ]
\end{tikzpicture}

\end{document}
```

---

#### 3.4 \TrigTikzPlotPoints
<a id="cmd-trigtikzplotpoints"></a>

##### 1. Tên lệnh & Cú pháp chuẩn
```latex
\TrigTikzPlotPoints{<id>}[radius=..., show-excluded=true|false, connect-polygon=true|false, ...]
```

##### 2. Bảng tham số & Khóa tùy chọn
| Tham số / Khóa | Kiểu dữ liệu | Mặc định | Ý nghĩa & Quy tắc định dạng |
| :--- | :--- | :--- | :--- |
| `{<id>}` | Tham số bắt buộc | *(Bắt buộc)* | Định danh đối tượng nghiệm hoặc góc cần chấm điểm ngọn. |
| `radius` | `kích thước` | `2.5cm` | Bán kính đường tròn quy chiếu. |
| `label-angles` | `chuỗi` | `none` | Hiển thị nhãn giá trị góc tại mỗi điểm ngọn: `none`, `rad` (dạng radian $\frac{\pi}{6}$), `deg` (dạng độ $30^\circ$). |
| `show-excluded` | `boolean` | `true` | Vẽ dấu $\times$ đánh dấu các điểm ngọn bị loại trừ. |
| `show-projections` | `boolean` | `false` | Kẻ các đường vuông góc nét đứt gióng vào hai trục $Ox, Oy$. |
| `connect-polygon` | `boolean` | `false` | Nối các điểm ngọn hợp lệ thành đa giác đều/đối xứng khép kín. |

##### 3. Cơ chế hoạt động & Quy tắc kết xuất
- Lệnh quét danh sách điểm ngọn từ đối tượng `<id>` và định tuyến vẽ vào lớp PGF `ftpoints` (cho các chấm tròn) và `ftlabels` (cho nhãn góc).
- Đa giác nối được tô viền màu `ftPolyColor` (xanh lá cây), giúp học sinh dễ dàng nhận ra tính chất đối xứng hình học của tập nghiệm (tam giác đều, hình vuông, lục giác đều).

##### 4. Trạng thái và Dữ liệu Payload
- Đọc các thuộc tính mảng điểm từ đối tượng đã khởi tạo.

##### 5. Các bẫy thường gặp & Xử lý lỗi
- Cần đặt trong một khối `tikzpicture` đã có sẵn đường tròn cơ sở, hoặc dùng lệnh này để vẽ đè lên hình vẽ khác.

##### 6. Mã nguồn MWE hoàn chỉnh chạy được
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\subsection*{Chấm Điểm Ngọn và Nối Đa giác Nghiệm}
\TrigSolveEq{ptB}[expr={ cos(4*x) = 0 }, var=x]

\begin{tikzpicture}
  \TrigTikzBaseCircle[radius=2.6cm]
  \TrigTikzPlotPoints{ptB}[
    connect-polygon  = true,
    show-projections = true
  ]
\end{tikzpicture}

\end{document}
```

---

#### 3.5 \TrigTikzAxisLine
<a id="cmd-trigtikzaxisline"></a>

##### 1. Tên lệnh & Cú pháp chuẩn
```latex
\TrigTikzAxisLine[func=sin|cos, value=..., radius=...]
```

##### 2. Bảng tham số & Khóa tùy chọn
| Khóa tùy chọn | Kiểu dữ liệu | Mặc định | Ý nghĩa & Quy tắc định dạng |
| :--- | :--- | :--- | :--- |
| `func` | `chuỗi` | `sin` | Hàm số lượng giác cần cắt trục: `sin` (vẽ đường nằm ngang $y = v$) hoặc `cos` (vẽ đường thẳng đứng $x = v$). |
| `value` | `chuỗi` | `0` | Giá trị cắt trục (ví dụ: `1/2`, `sqrt(2)/2`, `0.5`, `-1/2`). |
| `radius` | `kích thước` | `2.5cm` | Bán kính đường tròn quy chiếu. |
| `theme` | `chuỗi` | *(Mặc định)* | Áp dụng màu sắc cho đường cắt. |

##### 3. Cơ chế hoạt động & Quy tắc kết xuất
- Lệnh kẻ một đường thẳng màu nổi bật song song với trục hoành (nếu `func=sin`) hoặc trục tung (nếu `func=cos`) cắt qua vòng tròn lượng giác.
- Giúp minh họa trực quan phương pháp giải phương trình lượng giác cơ bản theo phương pháp hình học: nghiệm chính là giao điểm của đường thẳng giá trị với đường tròn lượng giác.

##### 4. Trạng thái và Dữ liệu Payload
- Tính toán trực tiếp tọa độ đường cắt dựa trên giá trị số học.

##### 5. Các bẫy thường gặp & Xử lý lỗi
- Nếu $|v| > 1$, đường cắt sẽ nằm hoàn toàn bên ngoài đường tròn, minh họa trực quan cho trường hợp phương trình vô nghiệm.

##### 6. Mã nguồn MWE hoàn chỉnh chạy được
```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage{fasttrig}

\begin{document}

\subsection*{Minh họa Phương pháp Giao điểm Trục Tọa độ}
\TrigSolveEq{ptSin}[expr={ sin(x) = 1/2 }, var=x]

\begin{tikzpicture}
  \TrigTikzBaseCircle[radius=2.5cm]
  % Kẻ đường thẳng giá trị y = 1/2 cắt trục sin
  \TrigTikzAxisLine[func=sin, value=1/2]
  % Chấm 2 giao điểm nghiệm trên đường tròn
  \TrigTikzPlotPoints{ptSin}[show-projections=true]
\end{tikzpicture}

\end{document}
```

---
*(Xem tiếp [Tập 7: Đồ họa TikZ -- Đồ thị Sóng, Tam giác Giải tích, Mô hình Thực tế và Xuất Tọa độ](file:///d:/1.%20TexLive%20Wrapper/Package_Sources/TrigCompute/manuals/manual-07_2026-11-23_do-hoa-tikz-do-thi-song-tam-giac-mo-hinh-va-toa-do.md))*
