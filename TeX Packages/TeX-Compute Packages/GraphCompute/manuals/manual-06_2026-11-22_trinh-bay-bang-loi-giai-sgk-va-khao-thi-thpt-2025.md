# Tập 6 — Trình bày Bảng, Lời giải SGK & Khảo thí THPT 2025+

[Quay lại Mục lục](README.md) | [Trước: Tập 5 — Hình học Rời rạc](manual-05_2026-11-22_hinh-hoc-roi-rac-luoi-nguyen-va-lat-gach.md)

Tập tài liệu này hướng dẫn trọn bộ **8 lệnh xuất bản & khảo thí** của `fastgraph`: tạo bảng bậc đỉnh, ma trận biểu diễn đồ thị, bảng vết thuật toán từng bước, lời giải văn xuôi tiếng Việt, hộp chứng minh tự động và bộ công cụ sinh đề thi THPT 2025+ (Đúng/Sai 4 ý & Trả lời ngắn $\le 4$ ô).

---

## Phần A — Bảng Bậc đỉnh & Ma trận Đồ thị

<a id="graphprintdegreetable"></a>
### 1. `\GraphPrintDegreeTable` — Bảng Bậc đỉnh Kèm Định lý Bắt tay

- **Công dụng:** Tự động sinh bảng liệt kê bậc của mọi đỉnh (hoặc bậc vào/ra cho đồ thị có hướng), tô đậm các đỉnh bậc lẻ và kèm dòng kiểm chứng Định lý Bắt tay ($\sum \deg(v) = 2|E|$).
- **Loại cú pháp:** *Dual-Entry* (`\GraphPrintDegreeTable{<graph-id>}[...]` hoặc `\GraphPrintDegreeTable[id=<graph-id>, ...]`).

#### Cú pháp chuẩn

```latex
\GraphPrintDegreeTable{G}
\GraphPrintDegreeTable{G}[orientation=rows, handshake=true, highlight-odd=true, style=textbook]
```

#### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| `orientation` | `auto` \| `rows` \| `columns` | `auto` | Xếp theo hàng ngang hay cột dọc (`auto`: ngang nếu $n \le 8$, dọc nếu $n > 8$). |
| `handshake` | `true` \| `false` | `true` | Hiển thị dòng công thức kiểm tra Định lý Bắt tay ($\sum \deg = 2|E|$). |
| `highlight-odd` | `true` \| `false` | `true` | Tô đậm các đỉnh bậc lẻ (trên đồ thị vô hướng). |
| `style` | `textbook` \| `compact` | `textbook` | Bảng chuẩn sách giáo khoa hoặc bảng thu gọn. |

#### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphNew{W4}[preset=wheel:4]
\begin{center}
  \GraphPrintDegreeTable{W4}[orientation=rows, handshake=true, highlight-odd=true]
\end{center}

\end{document}
```

**Kết quả PDF dự kiến:**
- Bảng 4 đỉnh `v1, v2, v3, v4` đều có bậc `3` (được tô đậm vì là bậc lẻ) kèm dòng kiểm chứng Định lý Bắt tay: tổng bậc $= 12 = 2 \cdot 6$.

---

<a id="graphprintmatrix"></a>
### 2. `\GraphPrintMatrix` — Xuất Ma trận Đồ thị & Khoảng cách

- **Công dụng:** Xuất ma trận kề, ma trận trọng số, ma trận liên thuộc, ma trận Laplacian (từ đồ thị), ma trận khoảng cách (từ `\GraphFloydWarshall`) hoặc ma trận lũy thừa $A^k$ (từ `\GraphAlgebra`) dưới dạng ngoặc tròn, ngoặc vuông hoặc bảng có nhãn hàng/cột.
- **Loại cú pháp:** *Dual-Entry*.

#### Cú pháp chuẩn

```latex
\GraphPrintMatrix{G}[type=adj, delimiters=paren]
\GraphPrintMatrix{G}[type=weight, delimiters=table, labels=true, inf-symbol=\infty]
```

#### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| `type` | `adj` \| `weight` \| `inc` \| `laplacian` \| `dist` \| `power` | `adj` | Loại ma trận (`adj`/`weight`/`inc`/`laplacian` nhận đồ thị; `dist` nhận kết quả Floyd–Warshall; `power` nhận kết quả `\GraphAlgebra`). |
| `delimiters` | `paren` \| `bracket` \| `table` | `paren` | Kiểu ngoặc tròn (`pmatrix`), ngoặc vuông (`bmatrix`), hoặc bảng có đường kẻ kèm nhãn đỉnh (`table`). |
| `labels` | `true` \| `false` | `true` | Gắn tiêu đề tên đỉnh / tên cạnh xung quanh ma trận. |
| `inf-symbol` | Ký hiệu toán | `\infty` | Ký hiệu thay cho giá trị vô cực `inf` khi không có cạnh. |

#### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{amsmath} % Bắt buộc cho paren và bracket
\usepackage{fastgraph}

\begin{document}

\GraphNew{G}[
  vertices = {A, B, C},
  edges    = {A--B/2, B--C/5}
]

Ma trận kề (ngoặc vuông): \GraphPrintMatrix{G}[type=adj, delimiters=bracket]

\medskip
Ma trận trọng số (dạng bảng có nhãn):
\begin{center}
  \GraphPrintMatrix{G}[type=weight, delimiters=table, labels=true]
\end{center}

\end{document}
```

**Kết quả PDF dự kiến:**
- Dòng 1 in ma trận kề $3\times 3$ trong ngoặc vuông `[...]`.
- Khối dưới in bảng ma trận trọng số có tiêu đề hàng/cột $A, B, C$ và ký hiệu $\infty$ ở các ô không có cạnh nối trực tiếp.

> [!WARNING]
> **Không đặt `\GraphPrintMatrix` trong `\[...\]` hay `$...$`:** Khi dùng `delimiters=paren` hoặc `delimiters=bracket`, lệnh tự động mở sẵn chế độ toán `$ ... $`. Đặt thêm `\[...\]` bao ngoài sẽ gây lỗi LaTeX. Ngoài ra, hãy luôn nạp `\usepackage{amsmath}` trong Preamble.

---

## Phần B — Bảng Vết Thuật toán Từng bước

<a id="graphprinttracetable"></a>
### 3. `\GraphPrintTraceTable` — Bảng Vết Thực thi Thuật toán

- **Công dụng:** Tự động dàn trang bảng theo dõi từng bước thực thi của **9 nhóm thuật toán** (`dijkstra`, `mst`, `euler`, `traversal`, `floyd-warshall`, `hamilton`, `coloring`, `matching`, `flow`) kèm đánh dấu đỉnh vừa cố định hoặc cạnh vừa chọn.
- **Loại cú pháp:** *Dual-Entry* (`\GraphPrintTraceTable{<result-id>}[...]`).

#### Cú pháp chuẩn

```latex
\GraphPrintTraceTable{sp1}
\GraphPrintTraceTable{sp1}[from=1, to=4, detail=compact, highlight-fixed=true]
```

#### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| `from` | Số nguyên $\ge 1$ | `1` | Bước bắt đầu hiển thị. |
| `to` | Số nguyên | `0` *(hết tới bước cuối)* | Bước kết thúc hiển thị (`0` = lấy toàn bộ). |
| `detail` | `full` \| `compact` | `full` | Mức độ chi tiết các cột phụ (tập biên, tập DSU, bộ lặp). |
| `style` | `textbook` \| `compact` | `textbook` | Phong cách bảng chuẩn SGK hay bảng gọn. |
| `highlight-fixed` | `true` \| `false` | `true` | Gạch chân / gắn dấu `*` ở đỉnh vừa cố định hoặc cạnh vừa kết nạp. |
| `page-breaks` | `true` \| `false` | `false` | Cho phép bảng dài tự ngắt trang thay vì gom một khối. |

#### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphNew{G}[
  vertices = {A, B, C, D},
  edges    = {A--B/2, A--C/5, B--C/1, B--D/6, C--D/2}
]
% Bắt buộc bật trace=true khi chạy thuật toán!
\GraphDijkstra{G}[start=A, end=D, trace=true, into=spG]

\begin{center}
  \GraphPrintTraceTable{spG}[detail=full, highlight-fixed=true]
\end{center}

\end{document}
```

**Kết quả PDF dự kiến:**
- Bảng gồm các cột `Bước`, `Cố định`, cùng các cột khoảng cách–đỉnh trước của `A, B, C, D` qua từng bước `init` và `settle`, với giá trị vừa cố định được đánh dấu nổi bật.

> [!WARNING]
> **Bắt buộc bật `trace=true` khi chạy thuật toán:** Mặc định mọi thuật toán đều đặt `trace=false` để tối ưu tốc độ. Nếu truyền kết quả chưa bật `trace=true` vào `\GraphPrintTraceTable`, gói sẽ báo lỗi ngay lập tức.

---

## Phần C — Lời giải Văn xuôi & Hộp Chứng minh

<a id="graphexplaineuler"></a>
### 4. `\GraphExplainEuler` — Lời giải Văn xuôi Bài toán Euler & Người Đưa thư

- **Công dụng:** Tự động viết đoạn văn xuôi giải thích bằng tiếng Việt chuẩn sư phạm cho bài toán kiểm tra Euler (liệt kê bậc đỉnh, kết luận có chu trình/đường đi Euler hay không) và các bước lặp cạnh của bài toán Người đưa thư Trung Hoa.
- **Loại cú pháp:** *Dual-Entry* (`\GraphExplainEuler{<euler-id>}[...]`).

#### Cú pháp chuẩn

```latex
\GraphExplainEuler{eu1}
\GraphExplainEuler{cpp1}[show-walk=true, show-postman=auto]
```

#### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| `show-walk` | `true` \| `false` | `true` | Liệt kê chi tiết lộ trình đỉnh/cạnh tìm được. |
| `show-postman` | `auto` \| `true` \| `false` | `auto` | Hiện phần ghép cặp đỉnh bậc lẻ và tổng chi phí lặp cạnh khi chạy Người đưa thư Trung Hoa. |

#### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphNew{K4}[preset=complete:4]
\GraphEuler{K4}[chinese-postman=true, into=cppK4]

\GraphExplainEuler{cppK4}[show-walk=true, show-postman=auto]

\end{document}
```

**Kết quả PDF dự kiến:**
- Đoạn lời giải tiếng Việt hoàn chỉnh: phân tích `K4` có 4 đỉnh bậc lẻ, không có chu trình Euler, liệt kê cặp cạnh cần đi lặp lại, tổng trọng số gốc (`6`), trọng số thêm (`2`), tổng chi phí tối ưu (`8`) và hành trình đầy đủ.

---

<a id="graphprintproofbox"></a>
### 5. `\GraphPrintProofBox` — Hộp Chứng minh Toán học Tự động

- **Công dụng:** Sinh hộp lập luận chứng minh ngắn gọn cho **5 loại đối tượng**: cặp ghép/Hall (`matching`), đồ thị (`graph`), đa giác nguyên Pick/Minkowski (`lattice-polygon`), bàn cờ lát gạch (`grid-tile`) và đồ thị cực trị (`extremal`).
- **Loại cú pháp:** *Dual-Entry*.

#### Cú pháp chuẩn

```latex
\GraphPrintProofBox{B4}
\GraphPrintProofBox{matB}[style=olympiad, show-formula=true, lang=vi]
```

#### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| `style` | `textbook` \| `olympiad` | `textbook` | Phong cách lập luận đầy đủ chuẩn SGK hay súc tích kiểu đề thi HSG. |
| `show-formula` | `true` \| `false` | `true` | Hiển thị kèm công thức định lý gốc (Caro, Pick, Hall, Turán, Euler). |
| `lang` | `vi` \| `en` | `vi` | Ngôn ngữ trình bày lời chứng minh (`vi`: tiếng Việt, `en`: tiếng Anh). |

#### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphGridTile{B4}[rows=4, cols=4, holes={(1,1),(4,4)}, tile=1x2]
\GraphPrintProofBox{B4}[style=olympiad, show-formula=true, lang=vi]

\end{document}
```

**Kết quả PDF dự kiến:**
- Khung chứng minh tiếng Việt chỉ rõ số ô đen (`6`) khác số ô trắng (`8`), từ đó kết luận bàn cờ không thể lát kín bằng domino $1\times 2$.

---

## Phần D — Hệ thống Khảo thí THPT 2025+

<a id="graphbuildtruefalse"></a>
### 6. `\GraphBuildTrueFalse` — Sinh Bộ 4 Ý Đúng/Sai Chuẩn THPT 2025+

- **Công dụng:** Tự động tạo bộ **4 mệnh đề Đúng/Sai** (`a, b, c, d`) theo 4 mức độ nhận thức (`NB` – Nhận biết, `TH` – Thông hiểu, `VD` – Vận dụng, `VDC` – Vận dụng cao) từ một đồ thị (và tùy chọn kèm kết quả thuật toán `result=`), có kiểm chứng toán học chính xác và tái lập ổn định theo `seed`.
- **Loại cú pháp:** *Dual-Entry* (`\GraphBuildTrueFalse{<graph-id>}[...]`).

#### Cú pháp chuẩn

```latex
\GraphBuildTrueFalse{G}[into=tf1]
\GraphBuildTrueFalse{G}[result=spG, seed=2025, into=tf2]
```

#### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| **`into`** | Tên định danh mới | *(bắt buộc)* | Tên đối tượng lưu bộ 4 câu Đúng/Sai. |
| `result` | Tên kết quả thuật toán | *(rỗng)* | Gắn kết quả thuật toán (`dijkstra`, `mst`, `euler`, `hamilton`, `matching`, `grid-tile`, `lattice-polygon`, ...) để sinh ý VD/VDC. |
| `seed` | Số nguyên | `0` | Hạt giống chọn mẫu câu và đảo ý đúng/sai cố định. |

> [!WARNING]
> Không truyền vào `result=` các kết quả có trạng thái `limit-exceeded` hoặc `heuristic-failed` (ví dụ khi `\GraphHamilton` hay `\GraphColoring` chưa chứng minh tối ưu), vì gói sẽ từ chối sinh mệnh đề để bảo đảm tính đúng đắn tuyệt đối của đáp án.

---

<a id="graphprinttruefalseitems"></a>
### 7. `\GraphPrintTrueFalseItems` — Dàn trang Đề, Đáp án & Lời giải Đúng/Sai

- **Công dụng:** Xuất bộ 4 mệnh đề đã tạo bởi `\GraphBuildTrueFalse` dưới 3 chế độ: đề thi học sinh (`student`), bảng đáp án nhanh (`key`), hoặc đáp án kèm lời giải chi tiết (`solution`), dạng 1 cột hoặc 2 cột.
- **Loại cú pháp:** *Dual-Entry* (`\GraphPrintTrueFalseItems{<tf-id>}[...]`).

#### Cú pháp chuẩn

```latex
\GraphPrintTrueFalseItems{tf1}[mode=student, layout=1col]
\GraphPrintTrueFalseItems{tf1}[mode=solution, layout=2col, show-levels=true]
```

#### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| `mode` | `student` \| `key` \| `solution` | `student` | Xuất đề bài trống, bảng đáp án nhanh hay kèm lời giải chi tiết. |
| `layout` | `1col` \| `2col` | `1col` | Xếp dọc 1 cột hoặc chia 2 cột cân xứng. |
| `show-levels` | `true` \| `false` | `false` | Hiển thị thẻ `[NB]`, `[TH]`, `[VD]`, `[VDC]` khi in `key`/`solution`. |

#### Ví dụ Tự chạy (MWE — Kết hợp cả `\GraphBuildTrueFalse` & `\GraphPrintTrueFalseItems`)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphNew{G}[
  vertices = {A, B, C, D},
  edges    = {A--B/3, A--C/5, B--C/1, B--D/4, C--D/2}
]
\GraphDijkstra{G}[start=A, end=D, into=spG]
\GraphBuildTrueFalse{G}[result=spG, seed=2025, into=tfG]

\textbf{Phần đề học sinh:}
\GraphPrintTrueFalseItems{tfG}[mode=student, layout=1col]

\medskip
\textbf{Phần đáp án và lời giải giáo viên:}
\GraphPrintTrueFalseItems{tfG}[mode=solution, layout=2col, show-levels=true]

\end{document}
```

**Kết quả PDF dự kiến:**
- Phần trên in 4 phát biểu a), b), c), d) không lộ đáp án.
- Phần dưới in dạng 2 cột kèm nhãn mức độ `[NB]`, `[TH]`, `[VD]`, `[VDC]`, kết luận **Đúng** / **Sai** và lời giải thích từng ý.

---

<a id="graphformatshortanswer"></a>
### 8. `\GraphFormatShortAnswer` — Chuẩn hóa Đáp án Trả lời Ngắn $\le 4$ Ô (THPT 2025+)

- **Công dụng:** Làm tròn và định dạng kết quả thành chuỗi tối đa **4 ký tự** (kể cả dấu `-` và dấu thập phân) chuẩn phiếu tô Trả lời ngắn kỳ thi Tốt nghiệp THPT 2025+; tự động báo lỗi nếu kết quả tràn quá 4 ô.
- **Loại cú pháp:** *Dual-Entry* (`\GraphFormatShortAnswer{<id>.<prop>}[...]` hoặc `\GraphFormatShortAnswer[value=<số>, ...]`).

#### Cú pháp chuẩn

```latex
\GraphFormatShortAnswer{P5.avg_deg}
\GraphFormatShortAnswer[value=1/3, decimals=2, decimal-mark=comma, into=\ans]
```

#### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| `value` | Số nguyên, phân số `p/q`, thập phân | *(đọc từ `<id>.<prop>`)* | Giá trị số truyền trực tiếp nếu không đọc từ đối tượng đã lưu. |
| `decimals` | `auto` \| `0` \| `1` \| `2` \| `3` | `auto` | Số chữ số thập phân khi làm tròn. |
| `decimal-mark` | `comma` \| `dot` | `comma` | Dấu thập phân `,` (chuẩn Việt Nam) hoặc `.` (quốc tế). |
| `into` | Tên macro đích (bắt đầu bằng `\`) | *(in trực tiếp)* | Lưu chuỗi $\le 4$ ký tự vào macro để tái sử dụng. |

#### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphNew{P5}[preset=path:5]
% avg_deg = 8/5 = 1.6 -> in "1,6" (3 ô)
Đáp án bậc trung bình: \texttt{\GraphFormatShortAnswer{P5.avg_deg}}.

% Phân số tuần hoàn 1/3 cần chỉ định decimals=2 -> "0,33" (4 ô)
\GraphFormatShortAnswer[value=1/3, decimals=2, into=\ansVal]
Đáp án làm tròn: \texttt{\ansVal}.

\end{document}
```

**Kết quả PDF dự kiến:**
- Đáp án bậc trung bình: `1,6`.
- Đáp án làm tròn: `0,33`.

> [!WARNING]
> **Hai lưu ý quan trọng:**
> 1. **Phân số tuần hoàn như `1/3` với `decimals=auto`:** Chế độ `auto` chỉ xuất thập phân chính xác nếu mẫu số chỉ chứa ước nguyên tố $2$ và $5$. Với `1/3` hay `10/3`, `auto` sẽ báo lỗi tràn 4 ô — hãy chỉ định rõ `decimals=2` (hoặc `1`, `0`) để làm tròn thành `"0,33"`.
> 2. **15 tên macro bị cấm cho `into=`:** Ngoài 14 tên cấm của `\GraphGet` (`\def`, `\edef`, `\gdef`, `\xdef`, `\let`, `\box`, `\begin`, `\end`, `\document`, `\section`, `\GraphVal`, `\GraphNew`, `\GraphPrint`, `\GraphGet`), lệnh này cấm thêm `\GraphFormatShortAnswer`.
