# Hướng Dẫn Sử Dụng Chi Tiết Nhóm Lệnh 6: Bảng Biến Thiên Tự Động (`man-006`)

- **Mã tài liệu:** `man-006`
- **Phạm vi:** Nhóm 6 (`6.1`) — Gói `fastcalc-tkztab-driver` (tự động nạp `fastcalc` và `tkz-tab`)
- **Tài liệu tham chiếu API:** [fastcalc-user-api.md](../api/fastcalc-user-api.md) | [fastcalc-developer-api.md](../api/fastcalc-developer-api.md)
- **Đối tượng:** Giáo viên Toán và tác giả tài liệu muốn xuất Bảng biến thiên & Bảng xét dấu chuẩn sách giáo khoa Việt Nam hoàn toàn tự động mà không phải gõ tay các lệnh `\tkzTabLine`, `\tkzTabVar`.

---

## 1. Mục tiêu Bài học (Learning Objectives)

Sau khi hoàn thành tài liệu này, bạn sẽ nắm vững:

1. **Vẽ Bảng biến thiên một chạm (Best Practice):** Khai báo hàm $\to$ gọi thẳng `\FastCalcTkzTab{func=f}` (tương tự phong cách `\FastCalcPlot`), không cần tạo biến payload trung gian.
2. **Quy trình Payload (khi cần tái sử dụng):** Dùng `\FastCalcGetVariationTable{func=f}{vt}` khi muốn chia sẻ cùng một kết quả cho cả `\FastCalcTkzTabSign{vt}`, `\FastCalcTkzTab{vt}` hoặc xuất JSON mà không phải tính lại.
3. **Hiểu cơ chế luân chuyển dữ liệu tự động:** Biết cách `fastCalc` tự động chuyển các điểm dừng, điểm không xác định (hai vạch đứng `||`), dấu đạo hàm và giới hạn vô cực sang mã `tkz-tab`.
4. **Tùy biến giao diện & Bảng xét dấu:** Áp dụng `\FastCalcTkzTabSetTheme` để đổi phong cách bảng và dùng `\FastCalcTkzTabSign` cho các bài toán chỉ cần xét dấu đạo hàm / đa thức.

---

## 2. Sơ đồ Tư duy (Mental Model)

Người dùng **không bao giờ** phải tự đếm số cột, tự ghép ký hiệu `+/0/-/+/0/-`, hay tự canh mũi tên lên/xuống (`+/...`, `-/...`). Bạn có thể chọn một trong hai luồng:

```text
  Luồng Một Chạm (90% trường hợp):
  \FastCalcNewFunction{name=f, ...}  ──────────────────────►  \FastCalcTkzTab{func=f}

  Luồng Payload (khi tái sử dụng nhiều lần):
  \FastCalcNewFunction{name=f, ...}  ──►  \FastCalcGetVariationTable{func=f}{vt}
                                               ├──► \FastCalcTkzTabSign{vt}
                                               └──► \FastCalcTkzTab{vt}
```

---

## 3. Các Bài Thực Hành (Step-by-Step Recipes)

### Bài học 1: Vẽ Bảng Biến Thiên Một Chạm (Declarative First)

#### Bài thực hành 1.1: Bảng biến thiên hàm phân thức có tiệm cận đứng (`||`) chỉ với 2 dòng

- **Đề bài / Tình huống:** Dựng bảng biến thiên đầy đủ cho hàm số $y = \dfrac{x^2 - 3}{x + 1}$ trên $\mathbb{R} \setminus \{-1\}$ (tự động thể hiện hai gạch dọc tại $x = -1$, giới hạn $\pm\infty$ và 2 điểm cực trị).
- **Mã nguồn hoàn chỉnh (MWE):**

```latex
\documentclass[border=8pt]{standalone}
\usepackage[utf8]{inputenc}
\usepackage{fastcalc-tkztab-driver}

\begin{document}
% 1. Khai báo hàm số
\FastCalcNewFunction{name=h, expr={(x^2 - 3)/(x + 1)}}

% 2. Vẽ thẳng Bảng Biến Thiên một chạm (tự tính & tự dựng tkz-tab)
\FastCalcTkzTab[lgt=1.5, espcl=2.2]{func=h}
\end{document}
```

- **Giải phẫu Mã nguồn:**
  - `\usepackage{fastcalc-tkztab-driver}`: Tự động nạp cả `fastcalc` lẫn `tkz-tab` cùng thư viện TikZ cần thiết.
  - `\FastCalcTkzTab[lgt=1.5, espcl=2.2]{func=h}`: Khi phát hiện `func=`, driver tự động gọi ngầm bộ tính biến thiên (`\fastcalc_get_variation_table:nN`) rồi chuyển ngay sang `\tkzTabInit`, `\tkzTabLine`, `\tkzTabVar`. Tùy chọn trong ngoặc vuông `[...]` được chuyển thẳng xuống `\tkzTabInit` để chỉnh độ rộng cột nhãn (`lgt`) và khoảng cách giữa các mốc $x$ (`espcl`).

---

### Bài học 2: Bảng Biến Thiên Có Đạo Hàm Cấp 2, Đổi Theme & Bảng Xét Dấu

#### Bài thực hành 2.1: Kết hợp Bảng biến thiên với Đồ thị một chạm `\FastCalcPlot`

- **Đề bài / Tình huống:** Trình bày hoàn chỉnh phần khảo sát hàm bậc bốn trùng phương $y = x^4 - 2x^2 + 1$: vừa có Bảng biến thiên (áp dụng theme `modern`), vừa có Bảng xét dấu riêng và Đồ thị đồng bộ màu sắc bằng `\FastCalcPlot`.
- **Mã nguồn hoàn chỉnh (MWE):**

```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastcalc-tikz-driver}
\usepackage{fastcalc-tkztab-driver}

\begin{document}
\FastCalcSetTheme{modern_flat}
\FastCalcTkzTabSetTheme{modern}

\FastCalcNewFunction{name=f4, expr={x^4 - 2*x^2 + 1}}
\FastCalcGetVariationTable{func=f4, with_concavity=true}{vt4}

\noindent\textbf{1. Bảng xét dấu đạo hàm $y'$:}
\begin{center}
  \FastCalcTkzTabSign{vt4}
\end{center}

\noindent\textbf{2. Bảng biến thiên đầy đủ:}
\begin{center}
  \FastCalcTkzTab[espcl=2.2]{vt4}
\end{center}

\noindent\textbf{3. Đồ thị hàm số:}
\begin{center}
  \FastCalcPlot{
    func=f4, range={-2, 2},
    theme=modern_flat, width=7.5cm, height=5cm,
    labels=true, projections=true,
    title={Đồ thị $y = x^4 - 2x^2 + 1$}
  }
\end{center}
\end{document}
```

- **Giải phẫu Mã nguồn:**
  - `\FastCalcTkzTabSetTheme{modern}`: Đổi phong cách trực quan của bảng biến thiên (`classic`, `modern`, `colorful`).
  - `with_concavity=true`: Tính kèm thông tin đạo hàm cấp 2 / điểm uốn vào payload `vt4`.
  - `\FastCalcTkzTabSign{vt4}`: Chỉ trích xuất phần bảng xét dấu gọn nhẹ (gồm dòng $x$ và dòng dấu $y'$) thay vì in cả bảng mũi tên.

---

## 4. Cẩm nang Xử lý Lỗi (Troubleshooting)

| Triệu chứng / Lỗi thường gặp | Nguyên nhân gốc rễ | Cách khắc phục chuẩn |
| :--- | :--- | :--- |
| **Đặt `\FastCalcTkzTab{vt}` bên trong `\begin{tikzpicture}` gây lỗi biên dịch** | Bản thân `tkz-tab` tự mở môi trường `tikzpicture` bên trong. | Luôn đặt `\FastCalcTkzTab` **bên ngoài** `tikzpicture` (chỉ đặt trong `center`, `minipage` hoặc văn bản bình thường). |
| **Bảng biến thiên của $\sin(x), \cos(x)$ bị báo lỗi hoặc quá dài** | Hàm lượng giác tuần hoàn có vô số điểm cực trị trên $\mathbb{R}$. | Luôn truyền `range={a, b}` vào `\FastCalcGetVariationTable{func=f, range={0, 6.283}}{vt}`. |
| **Các số trên dòng $x$ hoặc $y$ bị dính sát vào nhau** | Khoảng cách cột mặc định `espcl` hơi hẹp khi giá trị là phân số hoặc căn thức dài. | Tăng `espcl` trong tùy chọn của `\FastCalcTkzTab[espcl=2.8]{vt}` (hoặc `lgt=1.8`). |
| **Cảnh báo `Undefined control sequence \tkzTabInit`** | Chỉ nạp `fastcalc` mà quên nạp driver `fastcalc-tkztab-driver`. | Thay `\usepackage{fastcalc}` bằng `\usepackage{fastcalc-tkztab-driver}` ở phần preamble. |
