# Tập 4 — Thuật toán Đồ thị Nâng cao & Bồi dưỡng Olympic

[Quay lại Mục lục](README.md) | [Trước: Tập 3 — Thuật toán Đồ thị Cơ bản](manual-03_2026-11-22_thuat-toan-do-thi-co-ban-chuyen-de-11-3.md)

Tập tài liệu này hướng dẫn **5 lệnh thuật toán đồ thị nâng cao** phục vụ chuyên đề đại học và bồi dưỡng học sinh giỏi: cặp ghép hai phía & Định lý Hall/Kőnig, luồng cực đại & Định lý Menger, tô màu đỉnh / 5-màu phẳng / Ramsey cạnh, đồ thị cực trị (Turán, Mantel, Max-Cut), và đồ thị giải đấu (Landau, Rédei, Camion, Kings).

---

<a id="graphmatching"></a>
## 1. `\GraphMatching` — Cặp ghép Hai phía, Phủ đỉnh Kőnig & Chứng nhân Hall

- **Công dụng:** Tìm cặp ghép cực đại trên đồ thị hai phía, tìm tập phủ đỉnh cực tiểu theo Định lý Kőnig, và tự động tìm tập chứng nhân $S^*$ vi phạm điều kiện Hall nếu không thể ghép bão hòa tập bên trái.
- **Loại cú pháp:** *Dual-Entry*.

### Cú pháp chuẩn

```latex
\GraphMatching{B}[into=m1]
\GraphMatching{B}[left={u1,u2,u3}, right={v1,v2,v3}, verify-hall=true, into=m2]
```

### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| **`into`** | Tên định danh mới | *(bắt buộc)* | Tên đối tượng lưu kết quả cặp ghép. |
| `left` | `{u1, u2, ...}` | *(tự phân hoạch 2 màu)* | Tập đỉnh bên trái $X$. |
| `right` | `{v1, v2, ...}` | *(tự phân hoạch 2 màu)* | Tập đỉnh bên phải $Y$. |
| `verify-hall` | `true` \| `false` | `true` | Kiểm tra điều kiện Hall và trích xuất tập vi phạm $S^*$ khi không ghép hết $X$. |
| `vertex-cover` | `true` \| `false` | `true` | Tính tập phủ đỉnh cực tiểu theo Định lý Kőnig. |
| `trace` | `true` \| `false` | `false` | Ghi nhật ký các đường tăng cặp ghép. |

### Thuộc tính hay dùng sau khi chạy

- `<into>.size`: Cỡ của cặp ghép cực đại $\nu(G)$ (bằng cỡ phủ đỉnh cực tiểu $\tau(G)$).
- `<into>.matching_edges`, `<into>.vertex_cover`: Danh sách cạnh ghép và tập phủ đỉnh cực tiểu.
- `<into>.hall_satisfied`: Tập $X$ có ghép bão hòa được không (`true` / `false`).
- `<into>.hall_witness`, `<into>.hall_neighbors`, `<into>.hall_defect`: Tập $S^*$ vi phạm Hall, tập lân cận $N(S^*)$ và độ thiếu hụt $|S^*| - |N(S^*)|$.

### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

% Tập X={u1,u2,u3} nối vào cùng {v1,v2} -> vi phạm điều kiện Hall
\GraphNew{B}[
  vertices = {u1, u2, u3, v1, v2, v3},
  edges    = {u1--v1, u1--v2, u2--v1, u2--v2, u3--v1, u3--v2}
]
\GraphMatching{B}[left={u1,u2,u3}, right={v1,v2,v3}, verify-hall=true, into=matB]

Cỡ cặp ghép cực đại: \GraphVal{matB.size};
thỏa điều kiện Hall cho $X$? \GraphPrint{matB.hall_satisfied}.

Tập chứng nhân vi phạm Hall $S^*$: \GraphPrint{matB.hall_witness}[fmt=list],
lân cận $N(S^*)$: \GraphPrint{matB.hall_neighbors}[fmt=list],
độ thiếu hụt: \GraphVal{matB.hall_defect}.

Phủ đỉnh cực tiểu Kőnig: \GraphPrint{matB.vertex_cover}[fmt=list].

\end{document}
```

**Kết quả PDF dự kiến:**
- Cỡ cặp ghép cực đại: `2`; thỏa điều kiện Hall cho $X$? `No`.
- Tập chứng nhân vi phạm Hall $S^*$: $\{u_1, u_2, u_3\}$, lân cận $N(S^*)$: $\{v_1, v_2\}$, độ thiếu hụt: `1`.
- Phủ đỉnh cực tiểu Kőnig: $\{v_1, v_2\}$.

---

<a id="graphflow"></a>
## 2. `\GraphFlow` — Luồng Cực đại & Định lý Menger

- **Công dụng:** Tìm luồng cực đại $s$-$t$ (kèm lát cắt cực tiểu) trên mạng có sức chứa không âm, hoặc tìm số lượng tối đa các đường đi rời cạnh / rời đỉnh giữa $s$ và $t$ theo Định lý Menger.
- **Loại cú pháp:** *Dual-Entry*.

### Cú pháp chuẩn

```latex
\GraphFlow{Net}[source=S, sink=T, mode=max-flow, into=fl1]
\GraphFlow{G}[source=A, sink=D, mode=edge-disjoint, into=men1]
```

### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| **`source`** | Tên đỉnh phát | *(bắt buộc)* | Đỉnh nguồn $s$. |
| **`sink`** | Tên đỉnh thu | *(bắt buộc)* | Đỉnh đích $t$ (khác `source`). |
| **`into`** | Tên định danh mới | *(bắt buộc)* | Tên đối tượng lưu kết quả luồng / Menger. |
| `mode` | `max-flow` \| `edge-disjoint` \| `vertex-disjoint` | `max-flow` | Tính luồng cực đại & lát cắt cực tiểu, hay số đường đi rời cạnh / rời đỉnh. |
| `trace` | `true` \| `false` | `false` | Ghi vết các đường tăng luồng và lát cắt cực tiểu. |

### Thuộc tính hay dùng sau khi chạy

- `<into>.max_flow`: Giá trị luồng cực đại (bằng công suất lát cắt cực tiểu).
- `<into>.min_cut`: Danh sách các cạnh thuộc lát cắt cực tiểu.
- `<into>.path_count`, `<into>.disjoint_paths`: Số đường đi rời nhau và danh sách các đường đi (ngăn cách nhau bởi dấu `;`).

### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphNew{Net}[
  directed = true,
  vertices = {S, A, B, T},
  edges    = {S->A/10, S->B/5, A->B/4, A->T/6, B->T/10}
]
\GraphFlow{Net}[source=S, sink=T, mode=max-flow, into=flNet]

Luồng cực đại $S \to T$: \GraphVal{flNet.max_flow};
lát cắt cực tiểu: \GraphPrint{flNet.min_cut}[fmt=list].

\GraphFlow{Net}[source=S, sink=T, mode=edge-disjoint, into=edNet]
Số đường đi rời cạnh tối đa: \GraphVal{edNet.path_count}.

\end{document}
```

**Kết quả PDF dự kiến:**
- Luồng cực đại $S \to T$: `15`; lát cắt cực tiểu: $\{e_1, e_2\}$ (các cạnh từ nguồn $S$).
- Số đường đi rời cạnh tối đa: `2`.

> [!WARNING]
> Mọi cạnh trong mạng luồng phải có sức chứa không âm; nếu tồn tại cạnh trọng số âm, `\GraphFlow` sẽ dừng và báo lỗi ngay.

---

<a id="graphcoloring"></a>
## 3. `\GraphColoring` — Tô màu Đỉnh, Tô 5 màu Đồ thị Phẳng & Ramsey Cạnh

- **Công dụng:** Giải 3 bài toán tô màu kinh điển: tô màu đỉnh (`greedy`, `dsatur`, hoặc `exact` tìm sắc số $\chi(G)$), thuật toán tô 5 màu đồ thị phẳng bằng chuỗi Kempe (`planar-5color`), và tìm clique đơn sắc trong bài toán Ramsey tô 2 màu cạnh (`edge-ramsey`).
- **Loại cú pháp:** *Dual-Entry*.

### Cú pháp chuẩn

```latex
\GraphColoring{Pet}[mode=vertex, algorithm=exact, into=colPet]
\GraphColoring{G}[mode=planar-5color, trace=true, into=col5]
\GraphColoring{K6}[mode=edge-ramsey, ramsey-target={3,3}, into=ram6]
```

### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| **`into`** | Tên định danh mới | *(bắt buộc)* | Tên đối tượng lưu kết quả tô màu. |
| `mode` | `vertex` \| `planar-5color` \| `edge-ramsey` | `vertex` | Chọn bài toán tô màu đỉnh, 5-màu phẳng hay Ramsey cạnh. |
| `algorithm` | `dsatur` \| `greedy` \| `exact` | `dsatur` | Thuật toán cho `mode=vertex` (`exact` tìm $\chi(G)$ chính xác). |
| `max-colors` | Số nguyên dương | `0` *(không giới hạn)* | Số màu tối đa được phép dùng trong `mode=vertex`. |
| `ramsey-target` | `{s, t}` | `{3, 3}` | Cỡ clique đơn sắc $K_s$ (màu 1) hoặc $K_t$ (màu 2) cần tìm ở `mode=edge-ramsey`. |
| `search-limit` | Số nguyên dương | `200000` | Ngân sách tìm kiếm cho `exact`. |
| `trace` | `true` \| `false` | `false` | Ghi vết tô màu / hoán đổi chuỗi Kempe. |

### Thuộc tính hay dùng sau khi chạy

- `<into>.color_count`, `<into>.color.<v>`: Tổng số màu đã dùng và màu của đỉnh `<v>` (`1, 2, ...`).
- `<into>.status`, `<into>.optimal`: Trạng thái (`colored`, `impossible`, `ok`, ...) và cờ chứng minh tối ưu (`true`/`false`).
- `<into>.has_monochromatic`, `<into>.mono_clique`: Có tồn tại clique đơn sắc hay không và danh sách đỉnh tạo thành clique đó (`mode=edge-ramsey`).

### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

% 1. Sắc số chính xác của đồ thị Petersen: chi(Petersen) = 3
\GraphNew{Pet}[preset=petersen]
\GraphColoring{Pet}[mode=vertex, algorithm=exact, into=colPet]
Sắc số $\chi(\text{Petersen}) = \GraphVal{colPet.color_count}$
(tối ưu? \GraphPrint{colPet.optimal}).

% 2. Định lý Ramsey R(3,3) = 6 trên K6 tô 2 màu cạnh red/blue
\GraphNew{R6}[
  vertices = {v1,v2,v3,v4,v5,v6},
  edges    = {
    v1--v2:red, v1--v3:blue, v1--v4:red, v1--v5:blue, v1--v6:red,
    v2--v3:red, v2--v4:blue, v2--v5:red, v2--v6:blue,
    v3--v4:red, v3--v5:blue, v3--v6:red,
    v4--v5:red, v4--v6:blue,
    v5--v6:red
  }
]
\GraphColoring{R6}[mode=edge-ramsey, ramsey-target={3,3}, into=ramR6]
Có tam giác đơn sắc trong $K_6$? \GraphPrint{ramR6.has_monochromatic}
(tập đỉnh: \GraphPrint{ramR6.mono_clique}[fmt=list]).

\end{document}
```

**Kết quả PDF dự kiến:**
- Sắc số $\chi(\text{Petersen}) = 3$ (tối ưu? `Yes`).
- Có tam giác đơn sắc trong $K_6$? `Yes` (tập đỉnh ví dụ: $\{v_1, v_2, v_3\}$ hoặc bộ 3 cùng màu).

---

<a id="graphextremal"></a>
## 4. `\GraphExtremal` — Đồ thị Cực trị (Clique, Tập Độc lập, Turán & Max-Cut)

- **Công dụng:** Tìm clique lớn nhất $\omega(G)$, tập độc lập lớn nhất $\alpha(G)$, kiểm tra đồ thị con cấm ($K_r$, $C_4$) đối chiếu cận Mantel / Turán / Zarankiewicz, và tìm lát cắt lớn nhất (`max-cut`).
- **Loại cú pháp:** *Dual-Entry*.

### Cú pháp chuẩn

```latex
\GraphExtremal{G}[forbidden=K3, clique=true, max-cut=true, into=ext1]
```

### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| **`into`** | Tên định danh mới | *(bắt buộc)* | Tên đối tượng lưu kết quả cực trị. |
| `forbidden` | `none` \| `C4` \| `K<r>` ($r \ge 2$) | `K3` | Đồ thị con cấm cần kiểm tra cùng cận lý thuyết tương ứng. |
| `clique` | `true` \| `false` | `true` | Tính $\omega(G)$ (`max_clique`) và $\alpha(G)$ (`max_independent`). |
| `max-cut` | `true` \| `false` | `false` | Tìm phân hoạch hai tập đỉnh có số cạnh cắt ngang lớn nhất. |
| `search-limit` | Số nguyên dương | `200000` | Ngân sách bước tìm kiếm. |

### Thuộc tính hay dùng sau khi chạy

- `<into>.omega`, `<into>.max_clique`: Chỉ số clique $\omega(G)$ và danh sách đỉnh của clique lớn nhất.
- `<into>.alpha`, `<into>.max_independent`: Chỉ số độc lập $\alpha(G)$ và tập độc lập lớn nhất.
- `<into>.is_forbidden_free`, `<into>.forbidden_witness`: Đồ thị có tránh được đồ thị con cấm không (`true`/`false`) và mẫu vi phạm nếu có.
- `<into>.mantel_bound`, `<into>.turan_bound`, `<into>.zarankiewicz_bound`: Các cận cực trị lý thuyết ứng với số đỉnh $n$.
- `<into>.max_cut_value`, `<into>.max_cut_part1`, `<into>.max_cut_part2`: Giá trị Max-Cut và hai tập phân hoạch.

### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

\GraphNew{T63}[preset={turan:6,3}]
\GraphExtremal{T63}[forbidden=K4, clique=true, max-cut=true, into=extT]

Với $T(6,3)$: $\omega = \GraphVal{extT.omega}$, $\alpha = \GraphVal{extT.alpha}$.
Không chứa $K_4$? \GraphPrint{extT.is_forbidden_free};
cận Turán $ex(6, K_4) = \GraphVal{extT.turan_bound}$.

Giá trị Max-Cut: \GraphVal{extT.max_cut_value}.

\end{document}
```

**Kết quả PDF dự kiến:**
- Với $T(6,3)$: $\omega = 3$, $\alpha = 2$. Không chứa $K_4$? `Yes`; cận Turán $ex(6, K_4) = 12$.
- Giá trị Max-Cut: `8` (tương ứng phân hoạch có nhiều cạnh cắt nhất).

> [!TIP]
> Chế độ `max-cut=true` giải chính xác bằng nhánh cận cho đồ thị có $n \le 16$ đỉnh; với $n > 16$, gói tự động chuyển sang tìm kiếm cục bộ để giữ tốc độ biên dịch nhanh.

---

<a id="graphtournament"></a>
## 5. `\GraphTournament` — Đồ thị Giải đấu (Landau, Rédei, Camion & 2-Kings)

- **Công dụng:** Hoạt động theo 2 chế độ:
  1. Kiểm định trực tiếp một dãy điểm bằng **Định lý Landau** (`score-sequence={...}`, không truyền ID đồ thị).
  2. Phân tích một đồ thị giải đấu có hướng (`preset=tournament:n` hoặc đồ thị giải đấu bất kỳ) để tìm đường đi Hamilton **Rédei**, chu trình Hamilton **Camion**, tập đỉnh **2-Kings** và số bộ ba chu trình nghịch lý.
- **Loại cú pháp:** *Dual-Entry*.

### Cú pháp chuẩn

```latex
% Chế độ 1: Kiểm định dãy điểm Landau
\GraphTournament[score-sequence={2,2,1,1}, into=tourSeq]

% Chế độ 2: Phân tích đồ thị giải đấu có sẵn
\GraphTournament{T5}[into=tour5]
```

### Bảng Khóa Tham số

| Khóa | Giá trị nhận | Mặc định | Giải thích thực tế cho người dùng |
| :--- | :--- | :--- | :--- |
| **`into`** | Tên định danh mới | *(bắt buộc)* | Tên đối tượng lưu kết quả giải đấu. |
| `score-sequence` | `{s1, s2, ...}` | *(rỗng)* | Kiểm định dãy điểm theo Landau và tự dựng đồ thị thực hiện *(không truyền ID đồ thị nguồn)*. |
| `find-kings` | `true` \| `false` | `true` | Tìm tập tất cả đỉnh Vua (`kings`). |
| `redei-path` | `true` \| `false` | `true` | Tìm đường đi có hướng qua mọi đỉnh theo Định lý Rédei. |
| `count-triples` | `true` \| `false` | `true` | Đếm số bộ ba chu trình nghịch lý và cận Moon cực đại. |

### Thuộc tính hay dùng sau khi chạy

- `<into>.is_landau_valid`, `<into>.status`: Dãy điểm có hợp lệ làm giải đấu không (`true`/`false`, `valid`/`invalid`).
- `<into>.scores`: Dãy bậc ra (điểm số) của các đỉnh.
- `<into>.redei_path`, `<into>.camion_circuit`: Đường đi Rédei và chu trình Camion (nếu liên thông mạnh).
- `<into>.kings`: Danh sách các đỉnh Vua.
- `<into>.cyclic_triples`, `<into>.max_cyclic_triples`: Số bộ ba chu trình thực tế và giá trị tối đa $\lfloor \frac{n(n^2-1)}{24} \rfloor$.

### Ví dụ Tự chạy (MWE)

```latex
\documentclass{article}
\usepackage{iftex}
\ifPDFTeX \usepackage[T5]{fontenc} \else \usepackage{fontspec} \fi
\usepackage{fastgraph}

\begin{document}

% Chế độ 1: Kiểm định dãy điểm Landau (2,2,1,1)
\GraphTournament[score-sequence={2,2,1,1}, into=tLandau]
Dãy $(2,2,1,1)$ hợp lệ? \GraphPrint{tLandau.is_landau_valid}.

% Chế độ 2: Phân tích giải đấu 5 đỉnh
\GraphNew{T5}[preset=tournament:5]
\GraphTournament{T5}[into=t5]

Đường đi Rédei: $\GraphPrint{t5.redei_path}[fmt=path]$.

Các đỉnh Vua (2-Kings): \GraphPrint{t5.kings}[fmt=list].

Số bộ ba chu trình: \GraphVal{t5.cyclic_triples} / tối đa \GraphVal{t5.max_cyclic_triples}.

\end{document}
```

**Kết quả PDF dự kiến:**
- Dãy $(2,2,1,1)$ hợp lệ? `Yes`.
- Đường đi Rédei: một đường đi có hướng qua đủ 5 đỉnh $v_1 \dots v_5$.
- Các đỉnh Vua (2-Kings): $\{v_1, v_2, v_3, v_4, v_5\}$.
- Số bộ ba chu trình: `5` / tối đa `5` (giải đấu chính quy 5 đỉnh đạt cực đại số bộ ba chu trình).
