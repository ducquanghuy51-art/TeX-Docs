# LPCompute — Đặc tả API và cẩm nang sử dụng toàn diện

> **Công dụng** — Giải hệ tuyến tính, phân tích miền nghiệm, tối ưu hóa và tính ma trận hữu tỉ, từ đó tạo lời giải và hình TikZ.  
> **Nạp gói** — `\usepackage{lpcompute}`.  
> **Trạng thái** — Đặc tả thiết kế v3.0 · 20/11/2026. Mã LaTeX minh họa hợp đồng triển khai, với kết quả PDF dự kiến.

```latex
\documentclass{article}
\usepackage{lpcompute}
\begin{document}
\LPSystem{he}[eq={x+y=3,x-y=1}] \(x=\LPPrint{he.x},\ y=\LPPrint{he.y}\).
\end{document}
```

## Mục lục

1. [Khởi động trong 60 giây](#khoi-dong)
   - [Ba quy tắc](#quy-uoc) · [Luồng soạn bài](#luong) · [Chọn lệnh](#dinh-huong) · [Tra cứu toàn bộ](#tra-cuu)
2. [Từ điển lệnh](#tu-dien)
   - [Khởi tạo và giải toán](#khoi-tao) · [Truy xuất dữ liệu](#truy-xuat) · [Trình bày tự luận](#tu-luan) · [Đồ họa TikZ](#tikz) · [Thuộc tính](#schema) · [Khóa TikZ](#tikz-keys)
3. [Ba kịch bản hoàn chỉnh](#mwe)
   - [Quy hoạch tuyến tính](#mwe-qht) · [Hệ phương trình](#mwe-he) · [Ma trận](#mwe-mat)
4. [Kiến trúc và kỹ thuật lõi](#loi)
   - [DAG và Rat](#dag) · [Bộ giải và hình học](#bo-giai) · [Ánh xạ expl3](#anh-xa) · [Lộ trình](#kiem-thu)
5. [Phụ lục A · Khảo thí THPT 2025+ — Tham khảo, chưa thực hiện](#khao-thi)

<a id="khoi-dong"></a>
## 1. Khởi động trong 60 giây

<a id="quy-uoc"></a>
### 1.1. Ba quy tắc cú pháp

1. **Chỉ định đối tượng trước.** Viết `\LPCmd{<id>}[key=value,…]` cho lệnh có đối tượng và `\LPCmd[key=value,…]` cho lệnh không có đối tượng. Mọi lệnh có đích đều hỗ trợ dạng Pure Key-Value `[id=<id>, …]`. Với ba lệnh truy xuất, khóa id nhận đường dẫn đầy đủ id.prop, và khóa fmt thay tùy chọn định dạng đứng trước đường dẫn. Lệnh không có đích đã ở dạng Pure Key-Value và không nhận id. Hai nguồn chỉ định đích trong cùng lần gọi là lỗi.
2. **Đọc dữ liệu bằng dấu chấm.** Dùng `\LPVal{he.x}` trong biểu thức hoặc `\edef`, `\LPPrint{he.x}` để in và `\LPGet{he.x}[into=\NghiemX]` để lưu vào macro.
3. **Vẽ theo ngữ cảnh.** Gọi lệnh vẽ trực tiếp để có một hình riêng, hoặc đặt trong `tikzpicture` để chồng lớp lên hình đang mở. Dùng caption và align cho hình riêng. Xem [hợp đồng TikZ](#tikz-context) để dùng chung tọa độ với `\draw`.

ID phân biệt hoa thường và khớp `[A-Za-z][A-Za-z0-9_-]*`. Dấu chấm dành cho đường dẫn thuộc tính. Mỗi ID khai báo chỉ được dùng một lần trong tài liệu. Các lệnh khai báo và xử lý lưu bản ghi đến cuối tài liệu. Thiết lập đồ họa và các macro đầu ra tuân theo phạm vi nhóm được mô tả tại từng lệnh.

Dùng ngoặc nhọn cho giá trị chứa dấu phẩy. Số nhập dùng dấu chấm thập phân hoặc phân số p/q. Dùng * cho tích tường minh, chấp nhận dạng 2x cho hệ số nhân biến đơn chữ. Mọi chỉ số bắt đầu từ 1. Khóa lạ, khóa sai ngữ cảnh, ID trùng hoặc tham chiếu chưa sẵn sàng sinh chẩn đoán. Lệnh lỗi không ghi đè dữ liệu đã có.

<a id="luong"></a>
### 1.2. Luồng soạn bài

```mermaid
flowchart TD
  A["Khai báo và giải"] --> B["Truy xuất kết quả"]
  B --> C["Lời giải tự luận SGK"]
  B --> E["Hình minh họa TikZ"]
```

<a id="dinh-huong"></a>
### 1.3. Chọn lệnh theo tình huống

| Bạn muốn | Dùng |
| --- | --- |
| Giải hệ số hoặc biện luận theo m | [LPSystem](#cmd-lpsystem) với khóa param khi cần |
| Khai báo đề trước, giải ở phần lời giải | Đặt solve=false rồi gọi [LPSolve](#cmd-lpsolve) |
| Tìm miền và cực trị | [LPIneqSystem](#cmd-lpineqsystem) → [LPObjective](#cmd-lpobjective) → [LPOptimize](#cmd-lpoptimize) |
| Chèn nghiệm, diện tích, định thức vào câu văn | [LPPrint](#cmd-lpprint) và [bảng thuộc tính](#schema) |
| Viết lời giải thử điểm và bảng đỉnh | [LPExplainRegionSteps](#cmd-lpexplainregionsteps) và [LPPrintVertexTable](#cmd-lpprintvertextable) |
| Chồng miền, điểm nguyên và đường mức | [Các lệnh TikZ](#tikz) trong cùng `tikzpicture` |
| Tính tích hoặc nghịch đảo ma trận | [LPMatrix](#cmd-lpmatrix) với op=mul hoặc op=inv |

<a id="tra-cuu"></a>
### 1.4. Bảng tra cứu toàn bộ lệnh

| Nhóm | Lệnh |
| --- | --- |
| [Khởi tạo và giải toán](#khoi-tao) | [`\LPSystem`](#cmd-lpsystem) · [`\LPIneqSystem`](#cmd-lpineqsystem) · [`\LPObjective`](#cmd-lpobjective) · [`\LPMatrix`](#cmd-lpmatrix) · [`\LPSolve`](#cmd-lpsolve) · [`\LPOptimize`](#cmd-lpoptimize) |
| [Truy xuất dữ liệu](#truy-xuat) | [`\LPVal`](#cmd-lpval) · [`\LPPrint`](#cmd-lpprint) · [`\LPGet`](#cmd-lpget) |
| [Trình bày tự luận](#tu-luan) | [`\LPExplainRegionSteps`](#cmd-lpexplainregionsteps) · [`\LPPrintVertexTable`](#cmd-lpprintvertextable) · [`\LPPrintVertexList`](#cmd-lpprintvertexlist) · [`\LPPrintGaussSteps`](#cmd-lpprintgausssteps) · [`\LPPrintParamDiscussion`](#cmd-lpprintparamdiscussion) · [`\LPPrintMatrix`](#cmd-lpprintmatrix) · [`\LPCasioSystemKeys`](#cmd-lpcasiosystemkeys) · [`\LPBalanceChemEq`](#cmd-lpbalancechemeq) |
| [Cấu hình và phong cách](#tikz-cau-hinh) | [`\LPTikzSet`](#cmd-lptikzset) · [`\LPTikzDefineStyle`](#cmd-lptikzdefinestyle) |
| [Hình nền theo đối tượng toán học](#tikz-hinh-nen) | [`\LPTikzDrawRegion`](#cmd-lptikzdrawregion) · [`\LPTikzDrawSystem`](#cmd-lptikzdrawsystem) · [`\LPTikzDrawParamLine`](#cmd-lptikzdrawparamline) |
| [Phân tích và kiểm chứng](#tikz-phan-tich) | [`\LPTikzDrawStep`](#cmd-lptikzdrawstep) · [`\LPTikzDrawObjective`](#cmd-lptikzdrawobjective) · [`\LPTikzDrawLattice`](#cmd-lptikzdrawlattice) · [`\LPTikzTestPoint`](#cmd-lptikztestpoint) |
| [Xuất tọa độ cho TikZ thuần](#tikz-toa-do) | [`\LPTikzExportCoords`](#cmd-lptikzexportcoords) |

<a id="tu-dien"></a>
## 2. Từ điển 27 lệnh công khai

**Boolean** nhận `true` hoặc `false`. Cột mặc định dùng dấu — khi bỏ khóa mà không tạo giá trị. Khóa bắt buộc được ghi rõ. ID trong cú pháp là bắt buộc với lệnh có đích.

<a id="khoi-tao"></a>
### 2.1. Khởi tạo và giải toán

Bốn lệnh khởi tạo mặc định xử lý ngay (`auto-solve=true`). Dùng `solve=false` để trì hoãn rồi gọi [\LPSolve](#cmd-lpsolve). Khi trì hoãn, các tùy chọn in tự động chạy cùng bước giải. `auto-solve` là chính sách mặc định của gói và `solve` là khóa điều khiển tại lần gọi.

<a id="cmd-lpsystem"></a>
#### `\LPSystem`

Khai báo và giải hệ tuyến tính theo biến đã chọn, hoặc biện luận hệ hai ẩn theo một tham số.

**Cú pháp** `\LPSystem{id}[eq={…}, …]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| `eq` | Danh sách phương trình | Bắt buộc | Phân cách bằng dấu phẩy. |
| `vars` | Danh sách biến hoặc auto | auto | Lấy thứ tự xuất hiện nếu tự nhận diện, loại ký hiệu param. |
| `param` | Ký hiệu đơn | — | Kích hoạt biện luận hệ 2×2 có hệ số và vế phải affine theo tham số. |
| `method` | gauss / cramer / inverse | gauss | Chọn cách giải hệ số hữu tỉ. Cramer và nghịch đảo yêu cầu hệ vuông khả nghịch. Khi có param, dùng bộ biện luận và từ chối method tường minh. |
| `show-steps` | Boolean | false | In vết biến đổi hàng, yêu cầu hệ số hữu tỉ và phương pháp Gauss. |
| `show-keys` | 580 / 880 / none | none | In hướng dẫn nhập trên máy tương ứng khi kích thước hệ được hỗ trợ. |
| `solve` | Boolean | true | Xử lý ngay hoặc trì hoãn đến LPSolve. |

```latex
\LPSystem{he}[eq={2*x+y=4,x-y=-1}]
\LPSystem{he_m}[param=m,eq={m*x+y=m+1,x+m*y=2}]
Nghiệm của hệ số: $\LPPrint{he.x}$, $\LPPrint{he.y}$.
```

**PDF dự kiến** — In hai nghiệm $1$ và $2$. Kết quả biện luận của `he_m` dùng được ngay qua lệnh in biện luận.

<a id="cmd-lpineqsystem"></a>
#### `\LPIneqSystem`

Khai báo hệ bất phương trình hai ẩn và xác định miền nghiệm thực.

**Cú pháp** `\LPIneqSystem{id}[ineq={…}, …]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| `ineq` | Danh sách bất phương trình | Bắt buộc | Dùng <=, >=, < hoặc >. |
| `vars` | Hai biến | {x,y} | Đặt tên hai trục và thứ tự hệ số. |
| `window` | auto hoặc {xmin:xmax,ymin:ymax} | auto | Khung hiển thị gợi ý, độc lập với tập nghiệm. |
| `vertex-labels` | auto hoặc danh sách nhãn | auto | Gán O cho gốc nếu là đỉnh, rồi A, B, C… theo thứ tự đỉnh. |
| `explain` | Boolean | false | In lời giải thử điểm sau khi xử lý. |
| `solve` | Boolean | true | Xử lý ngay hoặc trì hoãn đến LPSolve. |

```latex
\LPIneqSystem{mien}[ineq={x+2*y<=10,2*x+y<=8,x>=0,y>=0}]
\LPPrintVertexList{mien}
Diện tích: $\LPPrint{mien.area}$.
```

**PDF dự kiến** — In bốn đỉnh của miền và diện tích $13$.

<a id="cmd-lpobjective"></a>
#### `\LPObjective`

Khai báo hàm mục tiêu affine dùng lại trên nhiều miền.

**Cú pháp** `\LPObjective{id}[expr={…}, …]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| `expr` | Biểu thức affine | Bắt buộc | Nhập biểu thức ax+by+c, dùng dấu * giữa các thừa số nếu cần. |
| `vars` | Hai biến | {x,y} | Cần trùng thứ tự với biến của miền khi tối ưu. |
| `solve` | Boolean | true | Xử lý ngay hoặc trì hoãn đến LPSolve. |

```latex
\LPObjective{f}[expr={40*x+30*y}]
Hệ số của $x$: $\LPPrint{f.coeff.x}$.
Hệ số của $y$: $\LPPrint{f.coeff.y}$.
```

**PDF dự kiến** — In các hệ số $40$ và $30$. Hàm đã được chuẩn hóa để dùng trong bài toán tối ưu.

<a id="cmd-lpmatrix"></a>
#### `\LPMatrix`

Khai báo ma trận hữu tỉ hoặc tạo kết quả từ một phép toán ma trận.

**Cú pháp** `\LPMatrix{id}[entries={…} hoặc op=…, …]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| `entries` | Chuỗi ma trận | Bắt buộc khi nhập trực tiếp | Dấu phẩy phân cách cột, chấm phẩy phân cách hàng. Các hàng phải dài bằng nhau. |
| `rows`, `cols` | Số nguyên dương | Suy từ entries | Nếu truyền, kiểm tra kích thước nhập. |
| `op` | Một trong 10 phép, xem bảng dưới | — | Dùng đúng một trong entries và op. |
| `a`, `b` | ID ma trận | Theo op | a bắt buộc với mọi phép, b bắt buộc với add, sub và mul. |
| `scalar` | Số hữu tỉ | 1 | Hệ số của smul. |
| `power` | Số nguyên không âm | 1 | Số mũ của power. |
| `print` | none / pmatrix / bmatrix / vmatrix | none | In ma trận theo kiểu đã chọn. Với kết quả vô hướng, dùng LPPrint và thuộc tính value. |
| `solve` | Boolean | true | Xử lý ngay hoặc trì hoãn đến LPSolve. |

```latex
\LPMatrix{A}[entries={1,2;3,4}]
\LPMatrix{AI}[op=inv,a=A]
\LPMatrix{D}[op=det,a=A]
\[ A^{-1}=\LPPrintMatrix{AI},\quad \det A=\LPPrint{D.value}. \]
```

**PDF dự kiến** — In nghịch đảo có hàng thứ hai $(3/2;-1/2)$ và định thức $-2$.

#### Mười phép toán theo khóa op

| op | Tính | Điều kiện ngoài a |
| --- | --- | --- |
| add | A+B | b cùng kích thước |
| sub | A−B | b cùng kích thước |
| mul | AB | Số cột a bằng số hàng b |
| smul | kA | scalar là số hữu tỉ |
| power | Aⁿ | a vuông, power là số nguyên không âm. Số mũ 0 trả về ma trận đơn vị |
| transpose | Aᵀ | Mọi ma trận |
| det | det A | a vuông, lưu vào id.value |
| inv | A⁻¹ | a vuông và khả nghịch |
| rank | Hạng A | Mọi ma trận, lưu vào id.value |
| trace | Vết A | a vuông, lưu vào id.value |

<a id="cmd-lpsolve"></a>
#### `\LPSolve`

Xử lý đối tượng đã khai báo bằng cấu hình lưu tại thời điểm khai báo.

**Cú pháp** `\LPSolve{id}`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| — | — | — | id là ID đã khai báo bằng một trong bốn lệnh khởi tạo. Chạy một lần, gọi lại trên kết quả sẵn có giữ nguyên dữ liệu và không lặp đầu ra tự động. |

```latex
\LPSystem{tre}[eq={x+y=3,x-y=1},solve=false]
\LPSolve{tre}
Nghiệm: $(\LPPrint{tre.x};\LPPrint{tre.y})$.
```

**PDF dự kiến** — In nghiệm $(2;1)$ sau khi lệnh giải chạy.

<a id="cmd-lpoptimize"></a>
#### `\LPOptimize`

Tìm cực trị của một hàm mục tiêu trên miền đã phân tích.

**Cú pháp** `\LPOptimize{id}[region=…, obj=…, …]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| `region` | ID miền | Bắt buộc | Miền đã được xử lý bằng LPIneqSystem. |
| `obj` | ID hàm hoặc biểu thức | Bắt buộc | Dùng obj=f với đối tượng đã có, obj={40*x+30*y} với biểu thức trực tiếp. Bộ đọc giữ thông tin ngoặc của giá trị để phân biệt obj={x} với ID x. |
| `goal` | max / min / both | both | Chọn phía tối ưu cần tính. |
| `domain` | real / integer | real | Tối ưu trên tập thực hoặc dò điểm nguyên trong miền bị chặn. |
| `show-table` | Boolean | false | In bảng giá trị tại đỉnh khi có đỉnh hữu hạn, kể cả đỉnh mở được chú thích. |

```latex
\LPIneqSystem{mienOpt}[ineq={x+2*y<=10,2*x+y<=8,x>=0,y>=0}]
\LPObjective{fOpt}[expr={40*x+30*y}]
\LPOptimize{opt}[region=mienOpt,obj=fOpt,goal=both]
\[ F_{\max}=\LPPrint{opt.max},\quad F_{\min}=\LPPrint{opt.min}. \]
```

**PDF dự kiến** — In cực đại $200$ tại $(2;4)$ và cực tiểu $0$ tại $(0;0)$.


<a id="truy-xuat"></a>
### 2.2. Truy xuất dữ liệu

<a id="cmd-lpval"></a>
#### `\LPVal`

Đọc giá trị máy theo đường dẫn thuộc tính bằng một phép mở rộng TeX.

**Cú pháp** `\LPVal{id.prop}`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| — | — | — | Đối số bắt buộc id.prop. Số hữu tỉ ở dạng p/q hoặc số nguyên, không có dấu phân cách hàng nghìn. |

```latex
\LPSystem{raw}[eq={2*x=5}]
\edef\RawX{\LPVal{raw.x}}
\texttt{\RawX}
```

**PDF dự kiến** — In chuỗi thô `5/2`.

<a id="cmd-lpprint"></a>
#### `\LPPrint`

Định dạng một thuộc tính để đưa vào văn bản hoặc công thức.

**Cú pháp** `\LPPrint[fmt]{id.prop}`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| `fmt` | frac / dec / mixed | frac | Tùy chọn đứng trước đường dẫn. frac in phân số, dec dùng dấu phẩy và tối đa 6 chữ số thập phân, mixed in hỗn số. Định dạng số áp dụng theo kiểu dữ liệu. |

```latex
\LPSystem{fmt}[eq={2*x=5}]
\[
  \LPPrint{fmt.x},\quad\LPPrint[dec]{fmt.x},\quad\LPPrint[mixed]{fmt.x}
\]
```

**PDF dự kiến** — In $\frac52$, $2{,}5$ và $2\frac12$.

<a id="cmd-lpget"></a>
#### `\LPGet`

Gán giá trị thô của thuộc tính vào một macro trong phạm vi nhóm hiện hành.

**Cú pháp** `\LPGet{id.prop}[into=\macro]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| `into` | Tên một control sequence | Bắt buộc | Gán giá trị đã mở rộng. Cho phép thay giá trị macro đích, không phát sinh chữ trên trang. |

```latex
\LPMatrix{grab}[entries={1/3,2;3,4}]
\LPGet{grab.cell.1.1}[into=\FirstCell]
\texttt{\FirstCell}
```

**PDF dự kiến** — In `1/3` từ macro `\FirstCell`.

<a id="schema"></a>
#### Bảng tra thuộc tính của bảy đối tượng

Hệ phương trình và kết quả dùng chung ID. Hệ bất phương trình và miền nghiệm cũng dùng chung ID. Thay id, i, j, k, var và V bằng định danh hoặc chỉ số cụ thể. Chẳng hạn, mien.vertex.2.x là hoành độ đỉnh thứ hai. Các đỉnh hữu hạn của bao đóng được đánh theo chiều ngược kim đồng hồ, bắt đầu ở O nếu có, nếu không thì ở điểm nhỏ nhất theo thứ tự (x,y). Tập đỉnh suy biến xếp tăng theo (x,y).

| Đối tượng | Thuộc tính | Kiểu và điều kiện |
| --- | --- | --- |
| Hệ phương trình | `id.dim`, `id.eq.i` | Cặp (số phương trình;số ẩn), biểu thức LaTeX của phương trình thứ i |
| | `id.eq.i.coeff.var`, `id.eq.i.const` | Hệ số của ẩn, vế phải. Hữu tỉ hoặc đa thức khi có tham số |
| Nghiệm hệ | `id.status` | unique, infinite, none hoặc parametric |
| | `id.var`, `id.det_D`, `id.det_Dx`, `id.det_Dy` | Nghiệm hữu tỉ cho hệ số có nghiệm duy nhất. Ba định thức chỉ có khi biện luận |
| Hệ bất phương trình | `id.count`, `id.item.i`, `id.item.i.line`, `id.item.i.rel` | Số điều kiện, biểu thức bất phương trình, phương trình bờ và dấu quan hệ |
| Miền nghiệm | `id.is_bounded`, `id.is_empty` | Boolean. Miền rỗng có is_bounded=true |
| | `id.vertex_count`, `id.vertex.k`, `id.vertex.k.name` | Số đỉnh thật hữu hạn của bao đóng, cặp tọa độ và nhãn. Miền rỗng có 0 đỉnh |
| | `id.vertex.k.x`, `id.vertex.k.y`, `id.vertex.k.included` | Hai tọa độ hữu tỉ, cờ đỉnh thuộc miền gốc |
| | `id.area`, `id.lattice_count` | Diện tích hữu tỉ của miền bị chặn, tổng điểm nguyên khả thi toàn miền bị chặn. Giá trị của miền rỗng bằng 0 |
| Hàm mục tiêu | `id.expr`, `id.coeff.x`, `id.coeff.y`, `id.const` | Biểu thức chuẩn hóa, hai hệ số theo thứ tự vars và hằng số. Hai hậu tố x,y chỉ vị trí tọa độ |
| Tối ưu hóa | `id.max_status`, `id.min_status` | attained, unattained, unbounded hoặc infeasible. Chỉ tồn tại cho phía đã yêu cầu |
| | `id.max`, `id.min`, `id.sup`, `id.inf` | max/min là giá trị đạt được. sup/inf là cận hữu hạn khi bài toán khả thi, kể cả khi không đạt |
| | `id.max_point`, `id.min_point`, `id.max_x`, `id.max_y`, `id.min_x`, `id.min_y` | Một điểm đại diện đạt cực trị và tọa độ thành phần. Nếu nhiều đỉnh tối ưu, chọn đỉnh đầu theo thứ tự của miền. Nếu không có đỉnh tối ưu, chọn một điểm khả thi theo phép dựng của bộ giải |
| | `id.max_vertex_name`, `id.min_vertex_name`, `id.val_at.V` | Nhãn đỉnh đại diện khi có. val_at.V là giá trị tại đỉnh bao đóng V, kể cả đỉnh mở |
| Ma trận | `id.rows`, `id.cols`, `id.cell.i.j` | Kích thước và ô hữu tỉ của bản ghi ma trận |
| | `id.det`, `id.rank`, `id.trace` | Định thức, hạng, vết. det và trace đòi hỏi ma trận vuông |
| | `id.value` | Giá trị của bản ghi tạo bằng op=det, rank hoặc trace |

`\LPVal` mở rộng được với thuộc tính hợp lệ đã có sẵn, kể cả các đại lượng ma trận. Dữ liệu tính theo yêu cầu phải được chuẩn bị trong bước giải. Đường dẫn thiếu hoặc sai báo lỗi bằng `\LPPrint` và \LPGet. `\LPVal` mở rộng thành chuỗi rỗng để giữ tính mở rộng trong \edef. Kiểm tra trạng thái nghiệm hoặc tối ưu trước khi đọc giá trị có điều kiện. Dùng `\LPPrint` cho thuộc tính kiểu biểu thức LaTeX.

Phép tối ưu phân biệt cận và điểm đạt cận. Chẳng hạn, với x<3, x>=0 và 0<=y<=1, tối đa hóa x trả về max_status=unattained và sup=3. Thuộc tính max chỉ có với max_status=attained.


<a id="tu-luan"></a>
### 2.3. Trình bày tự luận

<a id="cmd-lpexplainregionsteps"></a>
#### `\LPExplainRegionSteps`

In ba bước xác định miền nghiệm bằng đường bờ và điểm thử.

**Cú pháp** `\LPExplainRegionSteps{id}[point=…, style=…]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| `point` | auto hoặc {x,y} | auto | Thử O trước, rồi tìm điểm ngoài mỗi đường bờ. Nếu điểm chỉ định nằm trên một bờ, dùng điểm thay thế cho bờ đó và ghi rõ trong lời giải. |
| `style` | textbook / compact | textbook | In thành ba bước hoặc rút gọn trong một khối. |

```latex
\LPIneqSystem{buoc}[ineq={x+y<=4,x>=0,y>=0}]
\LPExplainRegionSteps{buoc}[point={1,1},style=textbook]
\LPPrintVertexList{buoc}
```

**PDF dự kiến** — In các đường bờ, phép thử $(1;1)$ và kết luận miền tam giác kể cả biên.

<a id="cmd-lpprintvertextable"></a>
#### `\LPPrintVertexTable`

In bảng đỉnh và giá trị của hàm mục tiêu tại từng đỉnh.

**Cú pháp** `\LPPrintVertexTable{id}[style=…, highlight=…]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| `style` | standard / compact | standard | Bảng đủ tên, tọa độ và giá trị hoặc bảng rút gọn. |
| `highlight` | both / max / min / none | both | Nhấn các đỉnh đạt cực trị đã tính. Cột giá trị ở đỉnh mở là giá trị giới hạn. Với tối ưu nguyên, bảng đỉnh chỉ dùng để đối chiếu. |

```latex
\LPIneqSystem{bang}[ineq={x+y<=4,x>=0,y>=0}]
\LPOptimize{kqBang}[region=bang,obj={2*x+y},goal=max]
\LPPrintVertexTable{kqBang}[highlight=max]
```

**PDF dự kiến** — In ba hàng đỉnh có giá trị $0,4,8$ và nhấn hàng $(4;0)$.

<a id="cmd-lpprintvertexlist"></a>
#### `\LPPrintVertexList`

In danh sách các đỉnh hữu hạn của miền theo thứ tự ổn định.

**Cú pháp** `\LPPrintVertexList{id}[sep=…]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| `sep` | semicolon / comma | semicolon | Chọn dấu phân cách hai tọa độ trong mỗi cặp. Các đỉnh phân cách bằng dấu phẩy, đỉnh mở có ký hiệu phân biệt. |

```latex
\LPIneqSystem{ds}[ineq={x+y<=3,x>=0,y>=0}]
\noindent Các đỉnh:\quad
\LPPrintVertexList{ds}[sep=semicolon]
```

**PDF dự kiến** — In các đỉnh $O(0;0)$, $A(3;0)$ và $B(0;3)$.

<a id="cmd-lpprintgausssteps"></a>
#### `\LPPrintGaussSteps`

In vết biến đổi hàng của hệ đã giải bằng Gauss.

**Cú pháp** `\LPPrintGaussSteps{id}[style=…, annotate=…]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| `style` | augmented / system | augmented | Hiển thị lần lượt dưới dạng ma trận bổ sung hoặc hệ phương trình. |
| `annotate` | Boolean | true | Ghi thao tác đổi hàng, nhân hàng hoặc cộng bội hàng. |

```latex
\LPSystem{gauss}[eq={2*x+y=4,x-y=-1}]
\LPPrintGaussSteps{gauss}[style=augmented,annotate=true]
\[ x=\LPPrint{gauss.x},\quad y=\LPPrint{gauss.y}. \]
```

**PDF dự kiến** — In chuỗi ma trận bổ sung có chú giải và kết thúc tại nghiệm $(1;2)$.

<a id="cmd-lpprintparamdiscussion"></a>
#### `\LPPrintParamDiscussion`

In các trường hợp nghiệm của hệ đã biện luận theo tham số.

**Cú pháp** `\LPPrintParamDiscussion{id}[style=…, show-determinants=…]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| `style` | textbook / cases | textbook | Lời giải theo đoạn hoặc bảng phân trường hợp. |
| `show-determinants` | Boolean | true | Hiện D, Dx và Dy trước phần phân nhánh. |

```latex
\LPSystem{thamso}[param=m,
  eq={m*x+y=m+1,x+m*y=2}]
\LPPrintParamDiscussion{thamso}[style=cases]
```

**PDF dự kiến** — In nhánh nghiệm duy nhất khi $m\ne\pm1$, vô số nghiệm khi $m=1$, vô nghiệm khi $m=-1$.

<a id="cmd-lpprintmatrix"></a>
#### `\LPPrintMatrix`

Định dạng ma trận hữu tỉ để chèn vào công thức.

**Cú pháp** `\LPPrintMatrix{id}[type=…]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| `type` | pmatrix / bmatrix / vmatrix / Vmatrix | pmatrix | Chọn ngoặc tròn, ngoặc vuông, một vạch hoặc hai vạch. Dùng được trong chế độ toán, tự vào toán nếu cần. Kiểu vmatrix chỉ đổi dấu bao. |

```latex
\LPMatrix{pm}[entries={1/2,2;3,-4/5}]
\[
  \LPPrintMatrix{pm}[type=bmatrix]
\]
```

**PDF dự kiến** — In ma trận ngoặc vuông với hai phân số tối giản.

<a id="cmd-lpcasiosystemkeys"></a>
#### `\LPCasioSystemKeys`

In hướng dẫn nhập hệ hữu tỉ vào chế độ phương trình đồng thời trên máy CASIO.

**Cú pháp** `\LPCasioSystemKeys{id}[model=…, display=…]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| `model` | 580 / 880 | 580 | Chọn fx-580VN X hoặc fx-880BTG. Chỉ chấp nhận hệ vuông số hữu tỉ có số ẩn mà mẫu máy hỗ trợ. |
| `display` | boxed / inline | boxed | Trình bày thành khối hoặc chuỗi phím trong dòng. |

```latex
\LPSystem{phim}[eq={2*x+y=4,x-y=-1},vars={x,y}]
\noindent Nhập hệ hai ẩn:
\LPCasioSystemKeys{phim}[model=580,display=boxed]
```

**PDF dự kiến** — In hộp hướng dẫn chọn hệ hai ẩn và nhập hai hàng hệ số $(2,1,4)$, $(1,-1,-1)$.

<a id="cmd-lpbalancechemeq"></a>
#### `\LPBalanceChemEq`

Cân bằng phương trình hóa học đơn giản bằng hệ bảo toàn nguyên tố.

**Cú pháp** `\LPBalanceChemEq[reaction={…}, …]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| `reaction` | Chuỗi công thức | Bắt buộc | Dùng + để tách chất, -> để tách vế. Chấp nhận công thức trung hòa có chỉ số và nhóm ngoặc. |
| `style` | equation / system | equation | In phương trình đã cân bằng hoặc in thêm hệ bảo toàn. |
| `into` | ID hệ | — | Nếu có, lưu hệ bảo toàn và kết quả Gauss dưới ID này. |

```latex
\noindent Cân bằng:
\LPBalanceChemEq[reaction={Fe + O2 -> Fe2O3},
  style=equation]
```

**PDF dự kiến** — In $4\mathrm{Fe}+3\mathrm{O}_2\to2\mathrm{Fe}_2\mathrm{O}_3$. Nếu không xác định được tỉ lệ nguyên dương duy nhất, lệnh báo lỗi.


<a id="tikz"></a>
### 2.4. Đồ họa TikZ

Khi dựng hình chồng lớp, chọn cấu hình, vẽ hình nền, thêm đường mức hoặc điểm thử, rồi dùng tọa độ đã xuất để vẽ thêm bằng TikZ thuần.

| Nhóm | Lệnh |
| --- | --- |
| [Cấu hình và phong cách](#tikz-cau-hinh) | [`\LPTikzSet`](#cmd-lptikzset) · [`\LPTikzDefineStyle`](#cmd-lptikzdefinestyle) |
| [Hình nền theo đối tượng toán học](#tikz-hinh-nen) | [`\LPTikzDrawRegion`](#cmd-lptikzdrawregion) · [`\LPTikzDrawSystem`](#cmd-lptikzdrawsystem) · [`\LPTikzDrawParamLine`](#cmd-lptikzdrawparamline) |
| [Phân tích và kiểm chứng](#tikz-phan-tich) | [`\LPTikzDrawStep`](#cmd-lptikzdrawstep) · [`\LPTikzDrawObjective`](#cmd-lptikzdrawobjective) · [`\LPTikzDrawLattice`](#cmd-lptikzdrawlattice) · [`\LPTikzTestPoint`](#cmd-lptikztestpoint) |
| [Xuất tọa độ cho TikZ thuần](#tikz-toa-do) | [`\LPTikzExportCoords`](#cmd-lptikzexportcoords) |

<a id="tikz-context"></a>
#### Ngữ cảnh và thứ tự lớp

| Ngữ cảnh | Cách chạy | Hệ quả cho tác giả |
| --- | --- | --- |
| Ngoài hình | Lệnh vẽ mở và đóng một tikzpicture. Xác định khung và tỉ lệ trước khi phát đường vẽ | caption in chú thích văn bản dưới hình, align căn cả khối. Dùng ở nơi cho phép khối văn bản |
| Trong hình có sẵn | Vẽ trực tiếp, dùng khung và ánh xạ tọa độ đã thiết lập trong hình | Lớp đầu thiết lập gốc và đơn vị cho hình. Lớp sau kế thừa, đồng thời dùng một hệ tọa độ với \draw. Khóa khung xung đột, caption hoặc align trong hình phát sinh chẩn đoán |
| Xuất tọa độ | LPTikzExportCoords chỉ khai báo điểm trong hình hiện tại | Nếu đây là lệnh LPCompute đầu tiên, dùng trực tiếp đơn vị TikZ hiện hành. Kiểm tra trùng tên, dùng prefix khi cần |

Trong hình do tác giả mở, lớp đầu mặc định dùng đơn vị TikZ hiện hành nếu bỏ width và height. Khi đặt kích thước vật lý cho lớp đầu, LPCompute thiết lập ánh xạ chung cho phần còn lại của hình. Hãy đặt các phần tử TikZ thuần cần trùng vị trí sau lớp đầu. Lệnh vẽ nền và biên trước, lưới điểm nguyên và đường mức sau. Các lớp bổ sung mặc định kế thừa khung, chỉ vẽ lại trục hoặc lưới nếu yêu cầu tường minh.

#### Style ba tầng

1. **Preset** cung cấp cấu hình xuất phát.
2. **Mặc định và mẫu đặt tên** cung cấp khóa dùng lại qua LPTikzSet và LPTikzDefineStyle. Mẫu được chọn ghi đè các giá trị chung tương ứng.
3. **Khóa tại lần gọi** ghi đè theo khóa, kể cả tùy chọn TikZ của từng lớp. Style riêng của đường thứ i ưu tiên hơn style theo loại đường.

Chọn preset theo thứ tự ưu tiên lần gọi → mẫu → cấu hình chung → sgk-vietnam, sau đó áp dụng các giá trị ghi đè ở trên. Một giá trị style thay toàn bộ danh sách tùy chọn của khóa tương ứng.

| Preset | Hiển thị mặc định |
| --- | --- |
| sgk-vietnam | Đường bờ rõ, nhãn có nền trắng, gạch từng nửa mặt phẳng |
| exam-bw | Nét và họa tiết đen trắng, mặc định gạch phần bù một lớp |
| modern-color | Tô phần khả thi và gạch băng biên |
| beamer-slide | Nét dày và nhãn lớn để trình chiếu |

| exclude-mode | Hiển thị phần bị loại |
| --- | --- |
| full-hatch | Gạch từng nửa mặt phẳng với góc luân phiên |
| band | Chỉ gạch dải sát phía ngoài của từng đường bờ |
| complement | Hợp các vùng bị loại, gạch một lớp bên trong khung |
| none | Tắt nét gạch bỏ |

<a id="tikz-keys"></a>
#### Khóa TikZ dùng chung

Các giá trị dưới đây áp dụng cho preset sgk-vietnam. Cột Phạm vi cho biết họ khóa được tham chiếu trong từng đặc tả lệnh.

| Phạm vi | Khóa | Kiểu và mặc định | Tác dụng |
| --- | --- | --- | --- |
| Khung và trục | preset, style | Tên preset hoặc tên mẫu, sgk-vietnam và rỗng | Chọn chủ đề và mẫu đặt tên |
| Khung và trục | window, window-padding | auto hoặc {xmin:xmax,ymin:ymax}, 25% | Chọn khung hoặc đệm theo mỗi trục khi tự tìm khung. Khung của miền đã khai báo được dùng trước khi tự suy ra |
| Khung và trục | width, height | Kích thước dương hoặc auto | Hình riêng mặc định 7.5cm và auto. Với hình mở xem [ngữ cảnh](#tikz-context) |
| Khung và trục | aspect-ratio | equal hoặc auto, equal | equal giữ cùng đơn vị theo hai trục và vừa hộp kích thước. auto cho phép hai tỉ lệ khi có đủ kích thước |
| Khung và trục | axes, grid | Boolean, true và false | Trục và lưới |
| Khung và trục | tick-step, stagger-ticks | auto, {dx,dy} hoặc none và Boolean, auto và true | Bước vạch, so le nhãn vạch gần nhau |
| Bao hình | caption, align | Nội dung LaTeX và left / center / right, rỗng và left | Chú thích không đánh số dưới hình riêng và căn khối |
| Vùng | show-intercepts | Boolean, false | Đánh giao điểm đường bờ với trục nếu là điểm đơn lẻ |
| Vùng | exclude-mode, band-width | Chế độ gạch và kích thước, full-hatch và 3.5mm | Cách gạch phần bị loại |
| Vùng | skip-axes-hatch | Boolean, true | Bỏ gạch riêng cho điều kiện x>=0 hoặc y>=0, giữ phép tính miền |
| Vùng | line-labels | id / eq / none, id | Tên đường, phương trình đường hoặc ẩn. Kết hợp none với show-intercepts=true để ra bài đọc đồ thị |
| Vùng | show-vertices, vertex-labels | Boolean và name / coords / both / none, true và name | Chấm đỉnh và kiểu nhãn. Vòng rỗng chỉ đỉnh thuộc bao đóng mà bị loại bởi bất phương trình ngặt |
| Vùng | show-projections, export-coords | Boolean, true và true | Dóng tọa độ chính xác và xuất tên đỉnh cho TikZ |
| Style lớp | axis-style, grid-style | Danh sách tùy chọn TikZ, theo preset | Trục và lưới |
| Style lớp | line-style, strict-line-style, line-<i>-style | Tùy chọn TikZ, theo preset hoặc theo loại đường | Nét đường thường, ngặt và đường thứ i |
| Style lớp | hatch-style, hatch-colors | Tùy chọn TikZ, danh sách màu, theo preset | Họa tiết và màu luân phiên |
| Style lớp | region-style | Tùy chọn TikZ, theo preset | Vùng khả thi, giữ quy tắc biên mở và cạnh cắt khung |
| Style lớp | vertex-style, vertex-label-style | Tùy chọn TikZ, theo preset | Điểm hoặc giao điểm và nhãn |
| Style lớp | line-label-style, proj-style, tick-label-style | Tùy chọn TikZ, theo preset | Nhãn đường, đường dóng và nhãn trục |

Bọc danh sách style trong ngoặc nhọn, ví dụ line-1-style={black,thick,dashed}. Đặt giới hạn hiển thị với window khi chỉ muốn minh họa một vùng của mặt phẳng. Khung ảnh không đổi kết quả giải hoặc tối ưu.

<a id="tikz-cau-hinh"></a>
#### 2.4.1. Cấu hình và phong cách

Đặt mặc định cho tài liệu hoặc lưu một mẫu dùng lại.

<a id="cmd-lptikzset"></a>
##### `\LPTikzSet`

Thiết lập mặc định dùng chung cho hình vẽ trong phạm vi nhóm TeX hiện hành.

**Cú pháp** `\LPTikzSet[…]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| [Khóa TikZ dùng chung](#tikz-keys) | Khung, trục và vùng | Theo bảng khóa dùng chung | Chấp nhận thêm style để chọn mẫu đặt tên. caption và align thuộc từng lần vẽ. |
| [Style lớp](#tikz-keys) | Style lớp dùng chung | Theo bảng style | Các khóa chỉ có hiệu lực với lệnh sử dụng lớp tương ứng. |

```latex
\LPTikzSet[preset=exam-bw,width=6cm,exclude-mode=complement]
\LPIneqSystem{setR}[ineq={x+y<=3,x>=0,y>=0}]
\LPTikzDrawRegion{setR}
```

**PDF dự kiến** — In hình rộng 6 cm theo phong cách đen trắng và gạch phần bù một lớp.

<a id="cmd-lptikzdefinestyle"></a>
##### `\LPTikzDefineStyle`

Lưu một mẫu cấu hình TikZ có tên để dùng lại.

**Cú pháp** `\LPTikzDefineStyle{style-name}[…]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| [Khóa TikZ dùng chung](#tikz-keys) | Khung, trục và vùng | Khóa bỏ qua được kế thừa | Cùng bộ khóa với LPTikzSet, trừ style. Tên mẫu theo quy tắc ID. |
| [Style lớp](#tikz-keys) | Style lớp dùng chung | Khóa bỏ qua được kế thừa | Chọn mẫu bằng style=<tên> khi vẽ hoặc khi đặt mặc định. |

```latex
\LPTikzDefineStyle{banIn}[preset=exam-bw,exclude-mode=complement]
\LPIneqSystem{styleR}[ineq={x+y<=3,x>=0,y>=0}]
\LPTikzDrawRegion{styleR}[style=banIn]
```

**PDF dự kiến** — In hình theo mẫu `banIn` với phần ngoài được gạch một lần.

<a id="tikz-hinh-nen"></a>
#### 2.4.2. Hình nền theo đối tượng toán học

Vẽ miền nghiệm, đồ thị hệ phương trình hoặc họ đường thẳng theo tham số.

<a id="cmd-lptikzdrawregion"></a>
##### `\LPTikzDrawRegion`

Vẽ đường bờ, gạch phần bị loại và biểu diễn miền nghiệm trong hệ trục.

**Cú pháp** `\LPTikzDrawRegion{id}[…]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| [Khóa TikZ dùng chung](#tikz-keys) | Khung, trục, vùng và bao hình | Theo bảng khóa dùng chung | Dùng ID miền đã phân tích. Khung phải chứa phần cần minh họa. |
| [Style lớp](#tikz-keys) | Toàn bộ style dùng chung | Theo bảng style | Biên ngặt dùng nét ngắt và đỉnh mở. Cạnh cắt khung không có nét biên thật. |

```latex
\LPIneqSystem{hinhR}[ineq={x+y<=3,x>=0,y>=0}]
\LPTikzDrawRegion{hinhR}[preset=exam-bw,align=center,
  caption={Miền nghiệm},exclude-mode=complement]
```

**PDF dự kiến** — Tự tạo hình tam giác, căn giữa, gạch phần bù và in chú thích bên dưới.

<a id="cmd-lptikzdrawsystem"></a>
##### `\LPTikzDrawSystem`

Vẽ hai đường thẳng của một hệ hai phương trình số hai ẩn và minh họa nghiệm.

**Cú pháp** `\LPTikzDrawSystem{id}[…]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| [Khung, trục và bao hình](#tikz-keys) | Khung, trục và bao hình | Theo bảng khóa dùng chung | Đòi hỏi hai phương trình có đường thẳng bờ hợp lệ. |
| [Style lớp](#tikz-keys) | Trục, lưới, đường, nhãn, đỉnh và dóng | Theo bảng style | Dùng line-1-style và line-2-style để phân biệt hai đường. |
| `intersection-label` | Nội dung LaTeX | M | Nhãn giao điểm nếu hệ có nghiệm duy nhất. |
| `show-projections` | Boolean | true | Dóng giao điểm xuống trục đang hiển thị. |

```latex
\LPSystem{graph}[eq={2*x+y=4,x-y=-1}]
\LPTikzDrawSystem{graph}[intersection-label=P,
  align=center,show-projections=true]
```

**PDF dự kiến** — In hai đường cắt nhau tại $P(1;2)$ và hai đường dóng. Hệ song song hoặc trùng đường không có chấm nghiệm duy nhất.

<a id="cmd-lptikzdrawparamline"></a>
##### `\LPTikzDrawParamLine`

Vẽ họ đường thẳng ứng với các giá trị đã chọn của tham số.

**Cú pháp** `\LPTikzDrawParamLine[eq={…}, values={…}, …]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| [Khung, trục và bao hình](#tikz-keys) | Khung, trục và bao hình | Theo bảng khóa dùng chung | Lấy khung từ các đường mẫu và điểm cố định nếu có. |
| [Style lớp](#tikz-keys) | Trục, lưới, đường và nhãn | Theo bảng style | line-<i>-style áp dụng theo thứ tự values. |
| `eq` | Phương trình | Bắt buộc | Dạng affine hai ẩn với hệ số và vế phải affine theo tham số. |
| `param` | Ký hiệu đơn | m | Tên tham số. |
| `vars` | Hai biến | {x,y} | Thứ tự tọa độ. |
| `values` | Danh sách số hữu tỉ | Bắt buộc | Các giá trị tham số để vẽ. Mẫu suy biến được bỏ qua kèm chẩn đoán. |
| `show-pivot` | Boolean | true | Chấm I nếu tồn tại đúng một điểm chung của họ. |

```latex
\LPTikzDrawParamLine[
  eq={(m-1)*x+y=2*m-1},param=m,
  values={-1,0,2},show-pivot=true,align=center]
```

**PDF dự kiến** — In ba đường thẳng qua $I(2;1)$.

<a id="tikz-phan-tich"></a>
#### 2.4.3. Phân tích và kiểm chứng

Minh họa từng bước lấy giao, chồng đường mức và điểm nguyên, hoặc đánh dấu điểm thử.

<a id="cmd-lptikzdrawstep"></a>
##### `\LPTikzDrawStep`

Minh họa riêng một bất phương trình hoặc tiến trình lấy giao các nửa mặt phẳng.

**Cú pháp** `\LPTikzDrawStep{id}[step=…, …]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| [Khóa TikZ dùng chung](#tikz-keys) | Khung, trục, vùng và bao hình | Theo bảng khóa dùng chung | Giữ cùng khung qua các bước khi dùng cùng ID và khung. |
| [Style lớp](#tikz-keys) | Toàn bộ style dùng chung | Theo bảng style | Áp dụng cho các lớp đang hiện. |
| `step` | k / 1..k / beamer | Bắt buộc | k vẽ riêng bất phương trình thứ k, 1..k vẽ giao k bất phương trình đầu. beamer hiện giao tích lũy tại từng overlay và yêu cầu lớp beamer. |
| `title` | Nội dung LaTeX | — | Nhãn bước đặt trong hình, dùng được ở cả hai ngữ cảnh. |

```latex
\LPIneqSystem{lop}[ineq={x+y<=3,x>=0,y>=0}]
\LPTikzDrawStep{lop}[step=1,title={Bước 1}]
\LPTikzDrawStep{lop}[step=1..3,title={Bước 3}]
```

**PDF dự kiến** — In hai hình cùng khung. Hình đầu biểu diễn một nửa mặt phẳng, hình cuối biểu diễn tam giác.

<a id="cmd-lptikzdrawobjective"></a>
##### `\LPTikzDrawObjective`

Vẽ các đường mức và hướng tăng của hàm mục tiêu.

**Cú pháp** `\LPTikzDrawObjective{id}[…]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| [Khung, trục và bao hình](#tikz-keys) | Khung, trục và bao hình | Theo bảng khóa dùng chung | Dùng ID kết quả tối ưu. Trong hình có sẵn, lớp mặc định kế thừa trục mà không vẽ trục lần nữa. |
| [Style lớp](#tikz-keys) | Trục, lưới và nhãn vạch | Theo bảng style | Áp dụng nếu lệnh vẽ trục hoặc lưới. |
| `show-gradient` | Boolean | true | Vẽ hướng tăng (a;b) khi véc-tơ khác 0. |
| `levels` | Danh sách số / max / min / all-vertices | {0,max,min} | Mỗi phần tử là mức F(x,y), kể cả hằng số. Mặc định bỏ mức cực trị chưa có, yêu cầu tường minh thì báo lỗi. Hàm hằng không tạo đường mức. |
| `level-line-style` | TikZ options | {dashed,red!75!black,thick} | Style đường mức thường. |
| `optimal-line-style` | TikZ options | {very thick,red} | Style đường mức cực trị đạt được. |
| `highlight-optimal` | Boolean | true | Nhấn điểm hoặc phần biên tối ưu đạt được. |
| `label-values` | Boolean | true | In nhãn giá trị F trên đường mức. |

```latex
\LPIneqSystem{odR}[ineq={x+y<=3,x>=0,y>=0}]
\LPOptimize{od}[region=odR,obj={2*x+y}]
\LPTikzDrawObjective{od}[levels={2,max},align=center]
```

**PDF dự kiến** — In hai đường mức $F=2$ và $F=6$, cùng hướng tăng và điểm tối ưu $(3;0)$.

<a id="cmd-lptikzdrawlattice"></a>
##### `\LPTikzDrawLattice`

Vẽ và đếm điểm nguyên thỏa bộ lọc trong miền nghiệm.

**Cú pháp** `\LPTikzDrawLattice{id}[…]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| [Khung, trục và bao hình](#tikz-keys) | Khung, trục và bao hình | Theo bảng khóa dùng chung | Miền hữu hạn đếm toàn miền. Miền không bị chặn cần window tường minh và chỉ đếm trong khung. |
| [Style lớp](#tikz-keys) | Trục, lưới và nhãn vạch | Theo bảng style | Áp dụng nếu lệnh vẽ trục hoặc lưới. |
| `filter` | feasible / interior / boundary | feasible | Lần lượt lấy mọi điểm khả thi, điểm trong nội thất, hoặc điểm khả thi trên biên thật. Không lấy biên ngặt. |
| `point-style` | TikZ options | {circle,fill=blue!75!black,inner sep=1.2pt} | Kiểu chấm điểm nguyên. |
| `show-coords` | Boolean | false | In tọa độ cạnh mỗi điểm vừa vẽ. |
| `optimize-obj` | ID hàm hoặc tối ưu | — | Nhấn các điểm đạt cực trị trên tập đã lọc. ID hàm xét cả hai phía, ID tối ưu dùng goal và phải cùng miền. |
| `count-into` | Tên một control sequence | — | Gán số điểm đã lọc, dùng được sau khi đóng hình trong nhóm gọi lệnh. |

```latex
\LPIneqSystem{lat}[ineq={x+y<=3,x>=0,y>=0}]
\LPTikzDrawLattice{lat}[filter=feasible,count-into=\Count]
\par Số điểm nguyên: \Count.
```

**PDF dự kiến** — In 10 chấm nguyên và dòng đếm `10`.

<a id="cmd-lptikztestpoint"></a>
##### `\LPTikzTestPoint`

Chấm điểm thử và đánh dấu điểm thỏa hoặc vi phạm hệ bất phương trình.

**Cú pháp** `\LPTikzTestPoint{id}[points={…}, …]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| [Khung, trục và bao hình](#tikz-keys) | Khung, trục và bao hình | Theo bảng khóa dùng chung | Dùng ID hệ bất phương trình hoặc miền cùng ID. Ở chế độ độc lập, tự đặt trục. |
| [Style lớp](#tikz-keys) | Trục, lưới và nhãn vạch | Theo bảng style | Áp dụng nếu lệnh vẽ trục hoặc lưới. |
| `points` | Danh sách Name(x,y) | Bắt buộc | Đọc dấu phẩy phân cách mục ở ngoài ngoặc tròn. |
| `auto-verify` | Boolean | true | Thay từng tọa độ vào hệ, gắn dấu kiểm hoặc dấu chéo. Nếu false, chỉ vẽ điểm và nhãn. |
| `pass-style`, `fail-style` | TikZ options | {text=green!40!black}, {text=red!75!black} | Style TikZ cho nhãn điểm đạt hoặc vi phạm. |

```latex
\LPIneqSystem{testR}[ineq={x+y<=3,x>=0,y>=0}]
\LPTikzTestPoint{testR}[points={O(0,0),N(4,1)},
  auto-verify=true]
```

**PDF dự kiến** — In nhãn có dấu kiểm cạnh $O$ và dấu chéo cạnh $N$.

<a id="tikz-toa-do"></a>
#### 2.4.4. Xuất tọa độ cho TikZ thuần

Đặt tên các đỉnh để dùng tiếp trong hình hiện hành.

<a id="cmd-lptikzexportcoords"></a>
##### `\LPTikzExportCoords`

Tạo tọa độ TikZ có tên để dùng trong các lệnh vẽ tiếp theo.

**Cú pháp** `\LPTikzExportCoords{id}[prefix=…]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| `prefix` | Tiền tố tên TikZ | Rỗng | Đặt trước nhãn đỉnh, ví dụ r- cho r-O. Lệnh cần tikzpicture đang mở và dùng phép đổi tọa độ của hình hiện hành. |

```latex
\LPIneqSystem{exR}[ineq={x+y<=3,x>=0,y>=0}]
\begin{tikzpicture}
  \LPTikzExportCoords{exR}[prefix=r-]
  \draw[thick] (r-O)--(r-A)--(r-B)--cycle;
\end{tikzpicture}
```

**PDF dự kiến** — In viền tam giác do `\draw` vẽ từ ba tọa độ đã xuất.

<a id="mwe"></a>
## 3. Ba kịch bản hoàn chỉnh

Mỗi khối là một tệp LaTeX độc lập. Các ví dụ ngắn ở phần 2 có thể dán vào thân tài liệu có cùng phần nạp gói. Dùng cấu hình LaTeX hỗ trợ chữ Việt khi ví dụ có văn bản tiếng Việt. Những kết quả dưới đây là tiêu chí đối chiếu khi triển khai lpcompute.sty.

<a id="mwe-qht"></a>
### 3.1. Quy hoạch tuyến tính và miền nghiệm

```latex
\documentclass{article}
\usepackage{lpcompute}
\usepackage{tikz}
\begin{document}
\LPIneqSystem{mien}[ineq={x+2*y<=10,2*x+y<=8,x>=0,y>=0}]
\LPObjective{f}[expr={40*x+30*y}]
\LPOptimize{loi}[region=mien,obj=f,goal=both]

\LPExplainRegionSteps{mien}
\LPPrintVertexTable{loi}[highlight=max]
\[ F_{\max}=\LPPrint{loi.max},\qquad S=\LPPrint{mien.area}. \]

\begin{center}
\begin{tikzpicture}
  \LPTikzDrawRegion{mien}[preset=exam-bw,width=8cm,
    vertex-labels=name,show-projections=false]
  \LPTikzDrawLattice{mien}[point-style={circle,fill=black,inner sep=0.9pt}]
  \LPTikzDrawObjective{loi}[levels={max},show-gradient=false,
    optimal-line-style={thick,dashed,black}]
  \draw[densely dotted] (O)--(B);
\end{tikzpicture}
\end{center}
\end{document}
```

**PDF dự kiến** — Miền có các đỉnh $O(0;0)$, $A(4;0)$, $B(2;4)$ và $C(0;5)$, diện tích $13$, cực đại $200$ tại $B$. Hình có 20 chấm nguyên, đường mức $F=200$ và đoạn $OB$.

<a id="mwe-he"></a>
### 3.2. Hệ phương trình, đồ thị và biện luận theo tham số

```latex
\documentclass{article}
\usepackage{lpcompute}
\usepackage{tikz}
\begin{document}
\LPSystem{he}[eq={2*x+y=4,x-y=-1},solve=false]
\LPSolve{he}
\LPPrintGaussSteps{he}[style=augmented]
\LPCasioSystemKeys{he}[model=580]
\LPTikzDrawSystem{he}[width=6.5cm,align=center,
  caption={$M(1;2)$}]

\LPSystem{he_m}[param=m,eq={m*x+y=m+1,x+m*y=2}]
\LPPrintParamDiscussion{he_m}[show-determinants=true]
\end{document}
```

**PDF dự kiến** — Bảng Gauss và đồ thị cho nghiệm $M(1;2)$. Phần tham số in $D=m^2-1$, $D_x=m^2+m-2$, $D_y=m-1$, một nghiệm khi $m\ne\pm1$, vô số nghiệm khi $m=1$ và vô nghiệm khi $m=-1$.

<a id="mwe-mat"></a>
### 3.3. Tính ma trận hữu tỉ chính xác

```latex
\documentclass{article}
\usepackage{lpcompute}
\begin{document}
\LPMatrix{A}[entries={1,2;3,4}]
\LPMatrix{B}[entries={2,-1;0,3}]
\LPMatrix{C}[op=mul,a=A,b=B,solve=false]
\LPSolve{C}
\LPMatrix{AI}[op=inv,a=A]
\LPMatrix{D}[op=det,a=A]
\[
  AB=\LPPrintMatrix{C},\qquad
  A^{-1}=\LPPrintMatrix{AI},\qquad
  \det A=\LPPrint{D.value}.
\]
\end{document}
```

**PDF dự kiến** — Tích có hai hàng $(2;5)$, $(6;9)$, nghịch đảo có hai hàng $(-2;1)$, $(3/2;-1/2)$ và định thức bằng $-2$.

<a id="loi"></a>
## 4. Kiến trúc và đặc tả kỹ thuật lõi

<a id="dag"></a>
### 4.1. DAG bảy tầng, Rat và mô hình dữ liệu

Mũi tên chỉ từ tầng tiêu thụ tới phụ thuộc trực tiếp. Mô-đun expl3 dùng tên lpcompute. Các mô-đun chỉ phụ thuộc theo hướng xuống và nhận dữ liệu qua giao diện tầng dưới.

```mermaid
flowchart TD
  L6["L6 Đồ họa TikZ"] --> L5["L5 Trình bày sư phạm"]
  L6 --> L3["L3 Kho trạng thái và truy xuất"]
  L5 --> L3
  L5 --> L4
  L4["L4 Bộ giải"] --> L3
  L4 --> L0["L0 Số học hữu tỉ"]
  L3 --> L2["L2 Kiểu dữ liệu"]
  L2 --> L0
  L1["L1 Cú pháp và khóa"] --> L0
  L6 --> L1
  L5 --> L1
  L4 --> L1
```

| Tầng | Hợp đồng |
| --- | --- |
| L0 · Rat | Cặp số nguyên đa chính xác p,q với q>0 và gcd(abs(p),q)=1. Số 0 có đại diện 0/1. Rút gọn chéo trước nhân, rút gọn mẫu bằng gcd trước cộng. Biểu diễn số lớn bằng dãy chữ số hoặc khối có cận trung gian an toàn trong TeX. Từ chối mẫu 0. Không dùng l3fp cho quyết định đại số |
| L1 · Cú pháp | l3keys chuẩn hóa hai cách gọi. Bộ đọc dấu phân cách theo độ sâu, chuẩn hóa quan hệ và phân tách biểu thức affine. Báo vị trí hàng hoặc khóa lỗi. Kiểm tra tuyến tính sau chuẩn hóa, phân biệt tham số với ẩn |
| L2 · Kiểu dữ liệu | system, sys_sol, ineq_system, region, objective, opt, matrix. Bản ghi ma trận có biến thể vô hướng. Dữ liệu giả thiết và kết quả có kiểu riêng dù chia sẻ ID |
| L3 · Trạng thái | Dùng l3prop ánh xạ ID đến loại, trạng thái và dữ liệu. Công bố bản ghi sau khi hoàn tất, dùng khóa riêng cho ID, loại và đường dẫn. Truy xuất thô từ dữ liệu đã chuẩn hóa. Câu hỏi, cấu hình TikZ và vết hiển thị phụ thuộc luồng được lưu riêng |
| L4 · Tính toán | Điều phối theo loại và tùy chọn. Nếu giải lỗi, bản ghi khai báo trì hoãn vẫn có thể gọi lại. Không sinh mã trình bày tại đây |
| L5 · Trình bày | Dùng bản ghi đã giải, dữ liệu vết và quy tắc định dạng. Các tác vụ cần tính toán chuyển yêu cầu qua lớp điều phối |
| L6 · Đồ họa TikZ | Tách tọa độ toán học khỏi biểu diễn TikZ. Các lần vẽ không thay đổi dữ liệu toán |

Lệnh công khai là lớp điều phối dùng chung L1, L3 và L4 rồi gọi trình bày khi cần. Cấu hình và kết quả được chuẩn bị trong biến cục bộ trước khi công bố. Lệnh đọc có lỗi không gán macro. Khi khai báo trì hoãn, dữ liệu công thức và số ô ma trận đầu vào đã kiểm tra có thể đọc ngay, thuộc tính kết quả chỉ có sau khi giải. Với hàm mục tiêu, bước giải là chuẩn hóa hệ số. Với ma trận nhập trực tiếp, bước giải chuẩn bị rank, det và trace hợp lệ. Với phép toán ma trận, bước giải thực hiện phép toán và chuẩn bị thuộc tính cho kết quả.

<a id="bo-giai"></a>
### 4.2. Năm bộ giải và sáu thuật toán hình học

| Bộ giải | Phương pháp | Điều kiện và biên |
| --- | --- | --- |
| GaussJordan | RREF trên số hữu tỉ, ghi từng phép biến đổi hàng với chỉ số hàng và hệ số. So sánh hạng của A và [A b] | Hệ chữ nhật, nghiệm duy nhất, vô số nghiệm và vô nghiệm. Cramer và nghịch đảo là chế độ của hệ vuông khả nghịch |
| ParametricLinear | Tính D, Dx, Dy chính xác. D khác 0 cho nghiệm theo Cramer. Tại mỗi nghiệm của D, kiểm tra hạng hệ đã thế | Hệ 2×2 affine theo một tham số, D bậc không quá 2. Xét nghiệm thực vô tỉ bằng biểu diễn đại số chính xác. Nếu D đồng nhất bằng 0, chia trường hợp tại nghiệm các định thức con cần thiết và kiểm tra hạng từng miền |
| HalfPlane2D | Chuẩn hóa nửa mặt phẳng, kiểm tra tính khả thi có dấu ngặt. Tìm đỉnh thật từ giao điểm, kiểm tra hướng lùi và tạo mặt biên bao đóng. Cắt đa giác khung bằng Sutherland–Hodgman để vẽ | Kiểm riêng hệ rỗng, miền điểm hoặc đoạn, đường, dải và đa giác không bị chặn. Đỉnh của khung không đi vào tập đỉnh thật |
| Simplex2D | Phân tích hướng lùi, rồi xác định cận trên mặt tối ưu của bao đóng. Có thể khử biến trong hệ mở rộng F=ax+by+c để chiếu lên trục F, nhất là miền không có đỉnh. Cắt mặt tối ưu với bất đẳng thức gốc để kiểm tra đạt cận | Cực trị không bị chặn, cận hữu hạn không đạt, nhiều nghiệm tối ưu và hàm hằng. Chế độ nguyên dò trong hộp nguyên bao miền bị chặn, kiểm tra từng điểm theo hệ gốc. Miền thực khả thi nhưng không có điểm nguyên trả infeasible cho cực trị nguyên |
| MatrixAlgebra | Dùng phép toán Rat trực tiếp, khử Gauss cho hạng và định thức, khử ma trận bổ sung cho nghịch đảo, bình phương liên tiếp cho lũy thừa | Kiểm kích thước trước tính. Trả ma trận hoặc bản ghi vô hướng, không công bố bản ghi khi phép toán thất bại |

Khi xử lý bất đẳng thức ngặt, kiểm tra khả thi trước khi lấy bao đóng bằng cách bỏ dấu ngặt. Có thể dùng khử Fourier–Motzkin với cờ mở hoặc thêm một độ dư dương dùng chung cho các bất đẳng thức ngặt. Một đỉnh mở vẫn có thể cung cấp cận. Việc tô miền và kiểm tra giá trị đạt được phải dùng cùng dữ liệu về tính thuộc miền.

| Thuật toán TikZ | Đầu vào → đầu ra | Trường hợp cần kiểm |
| --- | --- | --- |
| 1. Tự tìm khung | Đỉnh thật, giao trục, điểm đặc trưng và đệm → khung có bề rộng và chiều cao dương | Không có giao hữu hạn, giao trùng, tọa độ âm hoặc miền điểm. Dùng khung dự phòng khi suy biến |
| 2. Co giãn và vạch đẹp | Khung, kích thước vật lý → phép biến đổi chung và bước vạch 1–2–5 nhân lũy thừa 10 | Tính trên tọa độ chuẩn hóa trước khi chuyển sang chiều dài TeX. Kiểm tọa độ lớn và nhãn dày |
| 3. Đặt nhãn đỉnh | Đỉnh và trọng tâm → vị trí đẩy ra ngoài và đệm nền | Khi véc-tơ bằng 0 hoặc nhãn va chạm, thử vị trí dự phòng theo thứ tự xác định |
| 4. Lọc cạnh | Kết quả cắt → nét biên thật hoặc cạnh cắt khung | Giữ nét ngắt ở biên ngặt. Cạnh khung chỉ đóng đường tô |
| 5. Hình đọc ngược | Đường bờ và giao trục → nhãn tọa độ với phương trình ẩn | Bỏ giao không đơn lẻ, gộp giao trùng, bỏ điểm ngoài khung |
| 6. Dóng hữu tỉ | Tọa độ Rat → đường dóng và nhãn phân số chính xác | Gộp vạch trùng và so le nhãn sát nhau, giữ nguyên giá trị hữu tỉ |

Driver theo dõi ngữ cảnh tikzpicture bằng hook vòng đời môi trường và giữ ánh xạ tọa độ theo từng hình. Mọi lớp phải chia sẻ hợp đồng về đơn vị. Tên tọa độ xuất ra cần tồn tại đến cuối hình và các giá trị count-into phải gán được trong nhóm gọi. Có thể kiểm tra bố cục bằng ảnh hồi quy kèm phép đo hộp TeX.

<a id="anh-xa"></a>
### 4.3. Ánh xạ API sang hàm expl3

Tên dưới đây là điểm vào triển khai đề xuất. Hậu tố :nn nhận đích và bộ khóa đã chuẩn hóa. Các hàm :n nhận một đối số, hoặc nhận bộ khóa với lệnh không có đích. Alias getter ngữ nghĩa nằm trong lớp nội bộ và chuyển về cùng bộ đọc thuộc tính. Các lệnh khai báo hoặc giải phân rã của bản trước rời khỏi bề mặt công khai.

| Lệnh | Điểm vào expl3 |
| --- | --- |
| [`\LPSystem`](#cmd-lpsystem) | `\lpcompute_system_entry:nn` |
| [`\LPIneqSystem`](#cmd-lpineqsystem) | `\lpcompute_ineq_entry:nn` |
| [`\LPObjective`](#cmd-lpobjective) | `\lpcompute_objective_entry:nn` |
| [`\LPMatrix`](#cmd-lpmatrix) | `\lpcompute_matrix_entry:nn` |
| [`\LPSolve`](#cmd-lpsolve) | `\lpcompute_solve:n` |
| [`\LPOptimize`](#cmd-lpoptimize) | `\lpcompute_optimize_entry:nn` |
| [`\LPVal`](#cmd-lpval) | `\lpcompute_get_val:n` |
| [`\LPPrint`](#cmd-lpprint) | `\lpcompute_print_val:nn` |
| [`\LPGet`](#cmd-lpget) | `\lpcompute_assign_val:nn` |
| [`\LPExplainRegionSteps`](#cmd-lpexplainregionsteps) | `\lpcompute_pedagogy_explain_region:nn` |
| [`\LPPrintVertexTable`](#cmd-lpprintvertextable) | `\lpcompute_table_print_vertices:nn` |
| [`\LPPrintVertexList`](#cmd-lpprintvertexlist) | `\lpcompute_region_print_vertices:nn` |
| [`\LPPrintGaussSteps`](#cmd-lpprintgausssteps) | `\lpcompute_table_print_gauss:nn` |
| [`\LPPrintParamDiscussion`](#cmd-lpprintparamdiscussion) | `\lpcompute_pedagogy_print_param:nn` |
| [`\LPPrintMatrix`](#cmd-lpprintmatrix) | `\lpcompute_matrix_print:nn` |
| [`\LPCasioSystemKeys`](#cmd-lpcasiosystemkeys) | `\lpcompute_pedagogy_casio_keys:nn` |
| [`\LPBalanceChemEq`](#cmd-lpbalancechemeq) | `\lpcompute_app_balance_chem:n` |
| [`\LPTikzSet`](#cmd-lptikzset) | `\lpcompute_tikz_set:n` |
| [`\LPTikzDefineStyle`](#cmd-lptikzdefinestyle) | `\lpcompute_tikz_define_style:nn` |
| [`\LPTikzDrawRegion`](#cmd-lptikzdrawregion) | `\lpcompute_tikz_draw_region:nn` |
| [`\LPTikzDrawSystem`](#cmd-lptikzdrawsystem) | `\lpcompute_tikz_draw_system:nn` |
| [`\LPTikzDrawStep`](#cmd-lptikzdrawstep) | `\lpcompute_tikz_draw_step:nn` |
| [`\LPTikzDrawObjective`](#cmd-lptikzdrawobjective) | `\lpcompute_tikz_draw_objective:nn` |
| [`\LPTikzDrawLattice`](#cmd-lptikzdrawlattice) | `\lpcompute_tikz_draw_lattice:nn` |
| [`\LPTikzDrawParamLine`](#cmd-lptikzdrawparamline) | `\lpcompute_tikz_draw_param_line:n` |
| [`\LPTikzTestPoint`](#cmd-lptikztestpoint) | `\lpcompute_tikz_test_point:nn` |
| [`\LPTikzExportCoords`](#cmd-lptikzexportcoords) | `\lpcompute_tikz_export_coords:nn` |


<a id="kiem-thu"></a>
### 4.4. Lộ trình triển khai và kiểm thử

| Pha | Bàn giao | Điều kiện hoàn thành |
| --- | --- | --- |
| 1 · Số học và cú pháp | Rat đa chính xác, bộ đọc biểu thức và điều phối l3keys | Phân số lớn vượt miền số nguyên TeX, mẫu 0, khoảng trắng, danh sách lồng, hai dạng gọi tương đương và từ chối khóa sai |
| 2 · Kiểu dữ liệu và bộ giải | Kho bảy đối tượng, giải tự động và trì hoãn, năm bộ giải | Đối chiếu nghiệm có cả vô nghiệm và vô số nghiệm, nghiệm tham số kép hoặc vô tỉ, D đồng nhất 0. Đối chiếu miền rỗng, mở, suy biến, không bị chặn, có tối ưu cả cạnh và đủ 10 phép ma trận. Kiểm thử gọi lại và lỗi không làm bẩn dữ liệu |
| 3 · Truy xuất và sư phạm | Dot-Notation và tám lệnh in hoặc ứng dụng | So sánh \edef và dữ liệu thô với kết quả in, kiểm tra thuộc tính chưa có, vết Gauss, điểm thử trên bờ, bảng đỉnh có cực trị đồng hạng và cân bằng nguyên tố |
| 4 · TikZ và tài liệu | Mười lệnh TikZ và ba MWE | Kiểm lớp chồng dùng chung tọa độ, hình độc lập có chú thích, biên mở và cạnh cắt. Biên dịch các ví dụ khi gói sẵn sàng và đối chiếu kết quả PDF |

<a id="khao-thi"></a>
## Phụ lục A. Khảo thí THPT 2025+ — Tham khảo, chưa thực hiện

**Trạng thái** — Bốn lệnh dưới đây là đề xuất. Các ví dụ mô tả đầu ra dự kiến của tính năng chưa được triển khai.

<a id="cmd-lpexam"></a>
#### `\LPExam`

Sinh và in một câu Đúng/Sai, hoặc in đề mục Trả lời ngắn kèm đáp án tùy chọn.

**Cú pháp** `\LPExam{id}[type=…, …]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| `type` | true-false / short-answer | Bắt buộc | Chọn bộ dựng câu hỏi. |
| `region` | ID miền | Bắt buộc với true-false | Phải là miền phù hợp với bộ sinh. |
| `opt` | ID tối ưu | Bắt buộc | Bản ghi đã tính, cùng miền với region nếu dùng true-false. |
| `shuffle`, `seed` | Như LPBuildTrueFalse | Như lệnh đó | Chỉ dùng với true-false. |
| `layout` | 1col / 2col | 1col | Chỉ dùng với true-false, đặt số cột hiển thị. |
| `show-answers` | Boolean | false | Hiện nhãn Đúng/Sai hoặc in đáp án trong ô tùy loại. |
| `target`, `round`, `sep`, `into` | Như LPFormatShortAnswer | Như lệnh đó | Chỉ dùng với short-answer. into cho phép lưu đáp án trong cả bản đề. |
| `prompt` | Nội dung LaTeX | — | Bắt buộc với short-answer, là lời hỏi do tác giả soạn. |

```latex
\LPIneqSystem{deMien}[ineq={x+y<=4,x>=0,y>=0}]
\LPOptimize{deOpt}[region=deMien,obj={2*x+y}]
\LPExam{de}[type=short-answer,opt=deOpt,target=max,
  prompt={Tìm giá trị lớn nhất của $2x+y$.},show-answers=true]
```

**PDF dự kiến** — In lời hỏi và ô đáp án `8`. Với bản đề dùng `show-answers=false` để in ô trống.

<a id="cmd-lpbuildtruefalse"></a>
#### `\LPBuildTrueFalse`

Lưu bốn mệnh đề và khóa đáp án theo số liệu của miền và hàm mục tiêu.

**Cú pháp** `\LPBuildTrueFalse{id}[region=…, opt=…, …]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| `region` | ID miền | Bắt buộc | Miền đa giác đóng, bị chặn, có diện tích dương. |
| `opt` | ID tối ưu | Bắt buộc | Kết quả tối ưu thực trên cùng miền, có ít nhất một cực trị đạt được. |
| `shuffle` | Boolean | false | Khi bật, xáo bốn ý bằng nguồn ngẫu nhiên có thể tái lập từ seed. |
| `seed` | Số nguyên không âm | 0 | Hạt giống khi shuffle=true. |

```latex
\LPIneqSystem{tfR}[ineq={x+y<=4,x>=0,y>=0}]
\LPOptimize{tfO}[region=tfR,obj={2*x+y}]
\LPBuildTrueFalse{tf}[region=tfR,opt=tfO]
\LPPrintTrueFalseItems{tf}[show-answers=true]
```

**PDF dự kiến** — In bốn ý có khóa Đúng/Sai. Khi giữ thứ tự, các ý lần lượt hỏi số đỉnh, kiểm tra điểm, tọa độ đỉnh hoặc diện tích, và cực trị hoặc số điểm nguyên.

<a id="cmd-lpprinttruefalseitems"></a>
#### `\LPPrintTrueFalseItems`

In bốn ý từ một câu Đúng/Sai đã sinh.

**Cú pháp** `\LPPrintTrueFalseItems{id}[layout=…, show-answers=…]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| `layout` | 1col / 2col | 1col | Trình bày theo một hoặc hai cột, luôn đánh chữ a) đến d) theo thứ tự hiển thị. |
| `show-answers` | Boolean | false | Bật để in nhãn Đúng/Sai sau mỗi ý. |

```latex
\LPIneqSystem{inR}[ineq={x+y<=4,x>=0,y>=0}]
\LPOptimize{inO}[region=inR,obj={2*x+y}]
\LPBuildTrueFalse{inTF}[region=inR,opt=inO]
\LPPrintTrueFalseItems{inTF}[layout=2col]
```

**PDF dự kiến** — In bản đề hai cột gồm a)–d).

<a id="cmd-lpformatshortanswer"></a>
#### `\LPFormatShortAnswer`

Đổi cực trị đã đạt thành chuỗi đáp án vừa tối đa bốn ký tự.

**Cú pháp** `\LPFormatShortAnswer{id}[target=…, …]`

| Khóa | Kiểu hoặc giá trị | Mặc định | Hành vi |
| --- | --- | --- | --- |
| `target` | max / min | max | Chọn cực trị hữu hạn và đạt được. |
| `round` | Số nguyên không âm | 2 | Số chữ số thập phân tối đa, làm tròn nửa ra xa 0, bỏ số 0 thừa và chuẩn hóa -0 thành 0. |
| `sep` | comma / dot | comma | Ký tự thập phân. Dấu âm và dấu phân cách đều tính một ký tự. |
| `into` | Tên một control sequence | — | Nếu có, gán chuỗi thô trong nhóm hiện hành. Nếu bỏ, in chuỗi ngay. |

```latex
\LPIneqSystem{saR}[ineq={2*x+y<=5,x>=0,y>=0}]
\LPOptimize{saO}[region=saR,obj={x},goal=max]
\LPFormatShortAnswer{saO}[into=\SA]
\fbox{\SA}
```

**PDF dự kiến** — In ô `2,5`. Chuỗi dài quá bốn ký tự gây lỗi và giữ nguyên macro đích.

### Ví dụ nối tiếp kịch bản 3.1

Khi tính năng được triển khai, đặt đoạn sau trước `\end{document}` của kịch bản 3.1 để dùng lại miền và kết quả tối ưu.

```latex
\LPBuildTrueFalse{tf}[region=mien,opt=loi]
\LPPrintTrueFalseItems{tf}[layout=2col]
\LPExam{phanBa}[type=short-answer,opt=loi,target=max,
  prompt={$F_{\max}$?},show-answers=true]
```

**PDF dự kiến** — Bốn ý Đúng/Sai và ô Trả lời ngắn in 200.

### Ánh xạ lõi dự kiến

| Lệnh | Điểm vào expl3 |
| --- | --- |
| [`\LPExam`](#cmd-lpexam) | `\lpcompute_exam_entry:nn` |
| [`\LPBuildTrueFalse`](#cmd-lpbuildtruefalse) | `\lpcompute_exam_build_tf:nn` |
| [`\LPPrintTrueFalseItems`](#cmd-lpprinttruefalseitems) | `\lpcompute_exam_print_tf:nn` |
| [`\LPFormatShortAnswer`](#cmd-lpformatshortanswer) | `\lpcompute_exam_format_short_answer:nn` |

**Kiểm thử khi triển khai** — Kiểm giới hạn bốn ký tự, làm tròn số âm, ẩn đáp án trong bản đề và xáo mệnh đề có thể tái lập.
