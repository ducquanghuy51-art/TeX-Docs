# Hướng Dẫn Sử Dụng Chi Tiết Nhóm Lệnh 7: Hình Học Chiếu 3D & Xuất Dữ Liệu JSON (`man-007`)

- **Mã tài liệu:** `man-007`
- **Phạm vi:** Nhóm 7 (`7.1` $\to$ `7.2`) — Gói `fastcalc-projection-driver` & `fastcalc-json-driver`
- **Tài liệu tham chiếu API:** [fastcalc-user-api.md](../api/fastcalc-user-api.md) | [fastcalc-developer-api.md](../api/fastcalc-developer-api.md)
- **Đối tượng:** Người dùng muốn dựng hình chiếu phối cảnh 3D của khối tròn xoay trong TikZ hoặc xuất toàn bộ dữ liệu tính toán của `fastCalc` ra tệp `.json` để kết nối với web/Python/Manim.

---

## 1. Mục tiêu Bài học (Learning Objectives)

Sau khi hoàn thành tài liệu này, bạn sẽ nắm vững:

1. **Dựng khối tròn xoay 3D nhanh gọn:** Sử dụng lệnh cấp cao `\FastCalcTikzSolid` (tự động vẽ mặt cắt elip nét liền/nét đứt và đường bao) thay cho việc tự lặp thủ công, hoặc dùng `\FastCalcPlotSurface` cho mặt 3D $z = f(x, y)$.
2. **Chiếu phối cảnh tùy biến (`fastcalc-projection-driver`):** Kiểm soát góc nhìn và hệ số chiều sâu qua `\FastCalcProjectionBuild` kết hợp `\FastCalcTikzCoordinates`.
3. **Xuất dữ liệu sang hệ sinh thái ngoài (`fastcalc-json-driver`):** Đóng gói một payload (`\FastCalcJsonEncode`, `\FastCalcJsonWrite`) hoặc xuất toàn bộ đối tượng hiện hành ra tệp JSON (`\FastCalcJsonExportAll`).

---

## 2. Sơ đồ Tư duy (Mental Model)

Nhóm 7 là cầu nối xuất dữ liệu hình học 3D và trao đổi dữ liệu liên nền tảng:

```text
  [1. Tính Khối Tròn Xoay]       [2. Chiếu 3D / Vẽ TikZ]              [3. Xuất JSON]
  ────────────────────────       ───────────────────────              ──────────────
  \FastCalcGetSolid{...}{sol} ──► \FastCalcTikzSolid{sol}[...]   ──►  \FastCalcJsonWrite{sol}{out.json}
                              └──► \FastCalcProjectionBuild{...}      \FastCalcJsonExportAll{all.json}
```

---

## 3. Các Bài Thực Hành (Step-by-Step Recipes)

### Bài học 1: Dựng Khối Tròn Xoay 3D & Mặt Cong

#### Bài thực hành 1.1: Vẽ khối tròn xoay khi quay $y = \sqrt{x}$ quanh $Ox$ với `\FastCalcTikzSolid`

- **Đề bài / Tình huống:** Quay hình phẳng giới hạn bởi $y = \sqrt{x}$, $y = 0$, $x = 0$, $x = 4$ quanh trục $Ox$. Tính thể tích khối tròn xoay và vẽ hình chiếu phối cảnh 3D với góc nhìn $25^\circ$, có trục tọa độ và mặt cắt elip nét đứt/liền tự động.
- **Mã nguồn hoàn chỉnh (MWE):**

```latex
\documentclass[border=6pt]{standalone}
\usepackage[utf8]{inputenc}
\usepackage{fastcalc-tikz-driver}
\usepackage{fastcalc-projection-driver}

\begin{document}
\FastCalcSetTheme{modern_flat}

\FastCalcNewFunction{name=f, expr={sqrt(x)}}
\FastCalcGetSolid{
  outer=f, axis={y=0}, method=disk,
  from=0, to=4, sections=5
}{sol}

\begin{minipage}{9cm}
Thể tích khối tròn xoay: $V = \FastCalcGet{sol}{volume}$.

\medskip
\begin{tikzpicture}[fc theme=modern_flat]
  \FastCalcTikzSolid{sol}[angle=25, depth=0.35, show_axes=true]
\end{tikzpicture}
\end{minipage}
\end{document}
```

- **Giải phẫu Mã nguồn:**
  - `sections=5`: Tính sẵn 5 mặt cắt tròn tại các mốc chia đều trên $[0, 4]$.
  - `\FastCalcTikzSolid{sol}[angle=25, depth=0.35, show_axes=true]`: Lệnh cấp cao tự động chạy phép chiếu 3D, phân biệt cung elip khuất (nét đứt) / thấy (nét liền) và vẽ đường bao trên dưới theo theme `modern_flat`.

---

### Bài học 2: Mã Hóa & Xuất Dữ Liệu JSON (`fastcalc-json-driver`)

#### Bài thực hành 2.1: Xuất dữ liệu khảo sát & tọa độ đồ thị ra tệp `.json`

- **Đề bài / Tình huống:** Khảo sát hàm $f(x) = x^3 - 3x$, lấy gói đường cong `cp` và điểm đặc biệt `sp`, sau đó xuất toàn bộ dữ liệu ra tệp `ketqua.json` để sử dụng cho ứng dụng web hoặc kịch bản Python.
- **Mã nguồn hoàn chỉnh (MWE):**

```latex
\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage{fastcalc-json-driver}

\begin{document}
\FastCalcNewFunction{name=f, expr={x^3 - 3*x}}
\FastCalcGetCurvePath{func=f, range={-2.5, 2.5}, samples=60}{cp}
\FastCalcGetSpecialPoints{func=f, range={-2.5, 2.5}}{sp}

% Xuất từng gói cụ thể:
\FastCalcJsonWrite{sp}{special_points.json}

% Hoặc xuất toàn bộ đối tượng trong phiên làm việc:
\FastCalcJsonExportAll{ketqua_toanbo.json}

Đã xuất thành công dữ liệu JSON ra thư mục làm việc!
\end{document}
```

- **Giải phẫu Mã nguồn:**
  - `\FastCalcJsonWrite{sp}{special_points.json}`: Tuần tự hóa toàn bộ trường đơn và danh sách bản ghi trong `sp` thành định dạng JSON hợp lệ.
  - `\FastCalcJsonExportAll{ketqua_toanbo.json}`: Gom toàn bộ đối tượng đã tính trong tài liệu vào một tệp JSON duy nhất.

---

## 4. Cẩm nang Xử lý Lỗi (Troubleshooting)

| Triệu chứng / Lỗi thường gặp | Nguyên nhân gốc rễ | Cách khắc phục chuẩn |
| :--- | :--- | :--- |
| **Gọi `\FastCalcTikzSolid` báo lỗi chưa định nghĩa lệnh** | Chưa nạp gói `\usepackage{fastcalc-projection-driver}`. | Nạp cả `fastcalc-tikz-driver` và `fastcalc-projection-driver` ở phần preamble. |
| **Tệp `.json` không được tạo khi biên dịch** | Thư mục đích trong đường dẫn chưa tồn tại hoặc trình biên dịch bị chặn quyền ghi tệp. | Dùng tên tệp trực tiếp ở thư mục hiện hành (`ketqua.json`) hoặc tạo sẵn thư mục con trước khi biên dịch. |
| **Khối tròn xoay nhìn quá dẹt hoặc quá dựng đứng** | Tham số `angle` (độ) hoặc `depth` (hệ số chiều sâu) chưa phù hợp. | Điều chỉnh `angle` trong khoảng `15`–`35` và `depth` trong khoảng `0.25`–`0.45` để có góc phối cảnh tự nhiên nhất. |
