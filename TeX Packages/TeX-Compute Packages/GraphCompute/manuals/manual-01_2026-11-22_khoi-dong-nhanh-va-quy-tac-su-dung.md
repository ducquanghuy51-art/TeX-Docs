# Tập 1 — Khởi động Nhanh & Quy tắc Sử dụng `fastgraph` (`v2.0.0`)

[Quay lại Mục lục Bộ Tài liệu](README.md) | [Tiếp theo: Tập 2 — Khởi tạo, Biến đổi, Phân tích & Truy xuất](manual-02_2026-11-22_khoi-tao-bien-doi-phan-tich-va-truy-xuat-do-thi.md)

---

## 1. Giới thiệu ngắn & Yêu cầu Hệ thống

**`fastgraph` (`v2.0.0`)** là gói LaTeX **thuần TeX** giúp bạn khai báo đồ thị, chạy thuật toán tối ưu/tổ hợp, xuất bảng lời giải tự luận, tạo câu hỏi trắc nghiệm THPT 2025+ và vẽ hình TikZ ngay trong quá trình biên dịch PDF.

- **Không cần `--shell-escape`:** Mọi phép tính số nguyên lớn, phân số chính xác và bố cục đồ thị chạy trực tiếp bên trong TeX.
- **Không cần Lua hay Python bên ngoài:** Hoạt động đồng bộ trên **cả 3 trình biên dịch** `pdflatex`, `xelatex` và `lualatex` (khuyến nghị bản TeX Live hiện đại hoặc MiKTeX cập nhật).
- **Không có tùy chọn khi nạp gói:** Luôn nạp bằng `\usepackage{fastgraph}` (không truyền `[...]` vào `\usepackage{fastgraph}`; mọi thiết lập giao diện được chỉnh qua `\GraphTikzSet[...]` sau khi nạp gói).

---

## 2. Chọn Engine & 3 Mẫu Preamble Copy–Paste

### Mẫu 1 — Khuyến nghị cho tiếng Việt Unicode (`LuaLaTeX` / `XeLaTeX`)

```latex
\documentclass{article}
\usepackage{fontspec}
\usepackage{fastgraph}

\begin{document}
  % Nội dung tài liệu của bạn ở đây
\end{document}
```

### Mẫu 2 — Tương thích cả 3 Engine (`pdflatex` + `xelatex` + `lualatex`)

Nếu bạn chia sẻ mã nguồn `.tex` cho nhiều máy khác nhau (có máy chạy `pdflatex`, có máy chạy `lualatex`), hãy dùng `iftex` để tự động nạp bảng mã tiếng Việt `T5` khi biên dịch bằng `pdflatex`:

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{fastgraph}

\begin{document}
  % Chạy mượt trên cả pdflatex, xelatex và lualatex
\end{document}
```

### Mẫu 3 — Nạp nhẹ không TikZ (Tăng tốc biên dịch khi chỉ tính toán & xuất bảng/đề thi)

Khi tài liệu của bạn chỉ cần tính toán, xuất bảng lời giải hoặc câu hỏi trắc nghiệm mà **không vẽ hình TikZ**, bạn có thể nạp riêng từng gói thay vì `\usepackage{fastgraph}`:

```latex
\documentclass{article}
\usepackage{fastgraph-core}
\usepackage{fastgraph-algo-path}
\usepackage{fastgraph-table-driver}
\usepackage{fastgraph-exam}

\begin{document}
  % Chỉ nạp nhân tính toán, đường đi, bảng biểu và đề thi THPT
\end{document}
```

---

## 3. Bài thực hành 60 Giây Đầu tiên

Ví dụ hoàn chỉnh dưới đây tạo một mạng đường đi 4 đỉnh, tìm đường đi ngắn nhất từ `A` đến `D` bằng thuật toán Dijkstra, in kết quả ra văn bản và vẽ hình minh họa tô sáng đường đi ngắn nhất.

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T5]{fontenc}
\else
  \usepackage{fontspec}
\fi
\usepackage{fastgraph}

\begin{document}

% 1. Khai báo đồ thị G1 với tọa độ và trọng số cạnh
\GraphNew{G1}[
  vertices = {A/(0,0), B/(2,1.4), C/(2,-1.2), D/(4.5,0)},
  edges    = {A--B/3, A--C/6, B--C/2, B--D/5, C--D/1},
  labels   = {A=$A$, B=$B$, C=$C$, D=$D$}
]

% 2. Chạy thuật toán Dijkstra từ đỉnh A đến D
\GraphDijkstra{G1}[start=A, end=D, into=sp1]

% 3. In kết quả ra văn bản bằng \GraphPrint
\textbf{Kết quả tìm đường:}
Độ dài ngắn nhất từ $A$ đến $D$ là \GraphPrint{sp1.dist.D},
theo lộ trình \GraphPrint{sp1.path_to.D}.

\medskip
\begin{center}
  % 4. Vẽ đồ thị G1 kèm đường đi ngắn nhất sp1
  \GraphTikzDraw{G1}[highlight=sp1, target=D, show-weights=true]
\end{center}

\end{document}
```

**Kết quả PDF dự kiến:**
- Dòng chữ: **Kết quả tìm đường:** Độ dài ngắn nhất từ $A$ đến $D$ là $6$, theo lộ trình $A \to B \to C \to D$.
- Hình vẽ 4 đỉnh `A, B, C, D` có nhãn trọng số trên từng cạnh, trong đó đường đi $A \to B \to C \to D$ được tô màu nổi bật.

---

## 4. Năm Quy tắc Cốt lõi Cần Nắm

### Quy tắc 1 — Cú pháp Dual-Entry và Ngoại lệ của Nhóm Lệnh TikZ

Hầu hết các lệnh tính toán, phân tích, truy vấn, bảng biểu và đề thi (**32 lệnh**) đều hỗ trợ **cả hai cách viết** tương đương nhau (gọi là *Dual-Entry*):

- **Cách 1 (gọn nhanh):** Đưa tên đối tượng vào ngoặc nhọn đầu tiên, các tùy chọn vào ngoặc vuông:
  ```latex
  \GraphNew{G1}[preset=cycle:5]
  \GraphDijkstra{G1}[start=v1, into=sp1]
  ```
- **Cách 2 (thuần key-value, dễ căn lề nhiều dòng):** Đặt luôn `id=...` bên trong ngoặc vuông:
  ```latex
  \GraphNew[id=G1, preset=cycle:5]
  \GraphDijkstra[id=G1, start=v1, into=sp1]
  ```

> [!WARNING]
> **Ngoại lệ bắt buộc của nhóm lệnh TikZ:**
> - **9 lệnh vẽ TikZ** (`\GraphTikzDraw`, `\GraphTikzEdges`, `\GraphTikzHighlightPath`, `\GraphTikzVertices`, `\GraphTikzDrawStep`, `\GraphTikzDrawTree`, `\GraphTikzDrawHull`, `\GraphTikzDrawGrid`, `\GraphTikzExportCoords`) **bắt buộc** đặt tên đối tượng trong `{...}` ở vị trí đầu tiên: `\GraphTikzDraw{G1}[...]`. Không viết `\GraphTikzDraw[id=G1, ...]`.
> - **`\GraphTikzSet`** chỉ nhận `[...]` và **không** nhận `{...}`: `\GraphTikzSet[theme=exam-bw]`.
> - **`\GraphVal`** hỗ trợ `\GraphVal{G1.edge_count}` hoặc `\GraphVal[id=G1.edge_count]`.

### Quy tắc 2 — Đặt Tên Định danh (`id`) & Tính Bất biến của Đối tượng

Mỗi đối tượng (đồ thị, kết quả thuật toán, đa giác, bàn cờ...) được gắn một mã định danh (`id`) duy nhất.

- **Quy chuẩn hợp lệ:** Bắt đầu bằng chữ cái (`A-Z`, `a-z`), tiếp theo chỉ gồm chữ cái, chữ số (`0-9`), dấu gạch dưới `_` hoặc gạch nối `-`. **Không** dùng dấu cách, dấu chấm `.`, dấu tiếng Việt hoặc ký tự đặc biệt.
- **8 từ khóa bị cấm tuyệt đối làm `id`:** `na`, `inf`, `-inf`, `true`, `false`, `auto`, `all`, `none`.
- **Tính bất biến (Immutability):** Một khi `id` đã được tạo thành công, bạn **không thể ghi đè** lại `id` đó bằng một lệnh `\GraphNew` hay thuật toán khác. Muốn tạo phiên bản biến đổi của `G1`, hãy dùng `\GraphTransform{G1}[..., into=G2]` với một tên mới `G2`.

### Quy tắc 3 — Luôn Bọc `{...}` Quanh Giá trị Chứa Dấu Phẩy hoặc Dấu `=`

Trong hệ thống tùy chọn key-value của LaTeX, dấu phẩy `,` dùng để ngăn cách các khóa với nhau. Vì vậy, mọi giá trị bên phải dấu `=` mà tự thân có chứa dấu phẩy hoặc dấu `=` **bắt buộc** phải bọc trong cặp ngoặc nhọn `{...}`:

- **Đúng:**
  - `preset={bipartite:2,3}`
  - `preset={turan:6,3}`
  - `preset={regular:6,3}`
  - `vertices={A/(0,0), B/(2,1)}`
  - `holes={(1,1), (4,4)}`
  - `labels={A=$s$, B=$t$}`
- **Sai (gây lỗi tách khóa):**
  - `preset=bipartite:2,3` *(bị hiểu nhầm thành `preset=bipartite:2` và khóa lạ tên là `3`)*

### Quy tắc 4 — Cơ chế An toàn "Kiểm tra xong mới Lưu" (Fail-Before-Commit)

Nếu một lệnh khởi tạo hoặc thuật toán gặp dữ liệu sai (ví dụ: đồ thị có trọng số âm khi chạy Dijkstra, dãy Prüfer sai miền giá trị, trùng tên `id`), gói `fastgraph` sẽ dừng lệnh, báo lỗi rõ ràng và **không lưu** đối tượng lỗi đó vào bộ nhớ. Mỗi đối tượng hợp lệ được cấp một mã phiên duy nhất để đảm bảo các driver bảng/hình vẽ không bao giờ đọc nhầm dữ liệu cũ.

### Quy tắc 5 — Phân biệt `\GraphVal` (Nhanh, Không Tự Tính) và `\GraphPrint` / `\GraphGet` (Tự động Làm ấm Lazy Cache)

Để giữ tốc độ biên dịch cực nhanh, khi bạn tạo một đồ thị bằng `\GraphNew`, gói **chỉ tính sẵn thông tin bậc đỉnh**. Các chỉ số nặng hơn (tính liên thông, hai phía, cây khung Kirchhoff, ma trận, tính phẳng, mã Prüfer...) chỉ được tính khi cần đến (*Lazy Cache*).

- **`\GraphPrint{G.spanning_trees}`** và **`\GraphGet{G.spanning_trees}[into=\tau]`** sẽ **tự động kích hoạt tính toán** (làm ấm bộ nhớ đệm) nếu nhóm chỉ số đó chưa từng được tính trước đó.
- **`\GraphVal{G.spanning_trees}`** được thiết kế siêu nhẹ để lồng được vào `\inteval{...}` hoặc điều kiện `\ifnum`. Vì vậy **`\GraphVal` KHÔNG tự động tính các chỉ số Lazy Cache**: nếu chưa gọi `\GraphAnalyze`, `\GraphPrint` hoặc `\GraphGet` cho nhóm tương ứng trước đó, `\GraphVal` sẽ trả về chữ `na`.

> [!TIP]
> Nếu bạn muốn dùng `\GraphVal` cho mọi chỉ số ngay từ đầu mà không cần lo nghĩ, chỉ cần gọi một dòng `\GraphAnalyze{G}` (mặc định `fields=all`) ngay sau `\GraphNew{G}[...]`.

---

## 5. Bước Tiếp theo

Bây giờ bạn đã sẵn sàng làm chủ toàn bộ **8 lệnh nền tảng** (tạo đồ thị, biến đổi đồ thị, giải mã Prüfer, phân tích cấu trúc, đại số ma trận và 3 cách trích xuất kết quả) tại:

- **[Tập 2 — Khởi tạo, Biến đổi, Phân tích & Truy xuất Đồ thị](manual-02_2026-11-22_khoi-tao-bien-doi-phan-tich-va-truy-xuat-do-thi.md)**
