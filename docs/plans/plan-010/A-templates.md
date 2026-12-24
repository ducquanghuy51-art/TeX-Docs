# Plan 010 · Phụ lục A: Khuôn tệp

Mọi khuôn dưới đây là **tệp thật** của gói mẫu `SampleCompute` (đối tượng `Pair`: hai số hữu tỉ `a`, `b`; `Solve` tính `sum`, `product`, `quotient`; `Draw` vẽ hai điểm trên trục số).

Cách dùng:

1. Chép nguyên khối.
2. Thay theo bảng sau, phân biệt hoa thường.
3. Thêm hoặc bớt dòng chỉ ở những chỗ ghi `% LẶP` (lặp cho mỗi khóa, trường) hoặc `% THUẬT TOÁN` (thân thuật toán).

| Trong khuôn | Thay bằng | Ví dụ ở gói Prob |
| :--- | :--- | :--- |
| `SampleCompute` | thư mục gói | `ProbCompute` |
| `fastsample` | `name` | `fastprob` |
| `Sample` | `prefix` | `Prob` |
| `Pair` | Kiểu đối tượng | `Urn` |
| `pair` | tên tệp của kiểu (luật S4) | `urn` |

R3-02 kiểm rằng các khuôn này khớp đúng từng ký tự với gói mẫu đang xanh. Khi khuôn và gói mẫu khác nhau, gói mẫu là chuẩn.

---

## A1 · Dòng của `keys.toml`

```toml
[keys.a]
type    = "rat"
meaning = "Số thứ nhất"
owner   = "fastsample"
example = "3/4"

[keys.b]
type    = "rat"
meaning = "Số thứ hai"
owner   = "fastsample"
example = "-2"
```

Mọi khóa PHẢI có `example`: một giá trị hợp lệ, dùng để sinh test hợp đồng. Kiểu `choice` có thêm `choices = ["...", "..."]`. Có giá trị mặc định thì thêm `default = "..."`. Không có thì không ghi dòng `default`.

---

## A2 · `package.toml`

```toml
name      = "fastsample"
prefix    = "Sample"
meaning   = "Gói mẫu của TeX-Compute Library"
draw      = true
tolerance = 1e-9

[objects.Pair]
module  = "pair"
meaning = "Hai số hữu tỉ"
input   = ["a!", "b!"]
solve   = { keys = [], fields = { sum = "rat", product = "rat", quotient = "rat" } }
draw    = { keys = [], reads = ["a", "b"] }
limits  = {}
uses    = []

[roles]

[messages]

[exceptions]
```

- Đối tượng không có `Solve` thì bỏ dòng `solve`. Không vẽ thì bỏ dòng `draw`.
- Thông báo riêng (chỉ khi danh mục chuẩn của design-001 mục 11 không có):
  ```toml
  [messages.empty-urn]
  vi   = "Hộp '#1' không có bi nào. Hãy cho ít nhất một loại bi số lượng dương."
  en   = "The urn '#1' has no balls. Give at least one kind with a positive count."
  args = 1
  ```
- Vai trò riêng: `"prob.tree.edge" = "tree.edge"` (tên = cha).

---

## A3 · `build.lua`

```lua
-- build.lua — fastsample
module = "fastsample"

usescore = true  -- gói nạp tccore

local dir = "."
while not io.open(dir .. "/build-common.lua", "r") do dir = dir .. "/.." end
dofile(dir .. "/build-common.lua")
```

---

## A4 · Module của một đối tượng: `src/fastsample-pair.dtx`

```latex
% \iffalse meta-comment
% Part of fastsample. Typeset through fastsample.dtx.
% \fi
%
% \begin{documentation}
%
% \section{Pair: two rational numbers}
%
% A |Pair| holds two exact rationals |a| and |b|. Solving it gives their
% sum, product and quotient. The keys and fields are listed in the tables
% generated from \texttt{package.toml}.
%
% \subsection{Method}
%
% Exact arithmetic with \pkg{tccore}; no real numbers are used.
%
% \subsection{Limits and errors}
%
% |b = 0| raises |no-solution|, and the object is not written.
%
% \begin{function}{\fastsample_pair_define:}
%   \begin{syntax}
%     \cs{fastsample_pair_define:}
%   \end{syntax}
%   Called inside a transaction opened by the generated commands.
%   Copies the keys |a| and |b| into the object.
%   Not expandable. Constant time.
% \end{function}
%
% \begin{function}{\fastsample_pair_solve:}
%   \begin{syntax}
%     \cs{fastsample_pair_solve:}
%   \end{syntax}
%   Called inside a transaction opened by the generated commands.
%   Writes |sum|, |product| and |quotient|.
%   Not expandable. Constant time.
% \end{function}
%
% \end{documentation}
%
% \begin{implementation}
%
% \section{Pair}
%
%    \begin{macrocode}
%<*code>
%<@@=fastsample>
\tl_new:N \l_@@_pair_a_tl % LẶP: một biến cho mỗi khóa, trường dùng
\tl_new:N \l_@@_pair_b_tl
%    \end{macrocode}
%
% \subsection{Define}
%
%    \begin{macrocode}
\cs_new_protected:Npn \fastsample_pair_define:
  {
    \tc_key_get:nN { a } \l_@@_pair_a_tl % LẶP: mỗi khóa nhập
    \tc_key_get:nN { b } \l_@@_pair_b_tl
    \exp_args:NnV \tc_value_read:nnNTF { rat } \l_@@_pair_a_tl
      \l_@@_pair_a_tl
      { \tc_object_put:nV { a } \l_@@_pair_a_tl }
      { \tc_object_fail:nn { bad-input } { a } }
    \exp_args:NnV \tc_value_read:nnNTF { rat } \l_@@_pair_b_tl
      \l_@@_pair_b_tl
      { \tc_object_put:nV { b } \l_@@_pair_b_tl }
      { \tc_object_fail:nn { bad-input } { b } }
  }
%    \end{macrocode}
%
% \subsection{Solve}
%
%    \begin{macrocode}
\cs_new_protected:Npn \fastsample_pair_solve:
  {
    \tc_object_get:nN { a } \l_@@_pair_a_tl
    \tc_object_get:nN { b } \l_@@_pair_b_tl
    % THUẬT TOÁN: từ đây
    \tc_object_put:ne { sum }
      { \tc_rat_add:VV \l_@@_pair_a_tl \l_@@_pair_b_tl }
    \tc_object_put:ne { product }
      { \tc_rat_mul:VV \l_@@_pair_a_tl \l_@@_pair_b_tl }
    \tc_rat_if_zero:VTF \l_@@_pair_b_tl
      { \tc_object_fail:nn { no-solution } { b~=~0 } }
      {
        \tc_object_put:ne { quotient }
          { \tc_rat_div:VV \l_@@_pair_a_tl \l_@@_pair_b_tl }
      }
    % THUẬT TOÁN: tới đây
  }
%</code>
%    \end{macrocode}
%
% \end{implementation}
```

Luật khi điền phần THUẬT TOÁN:

- Hàm dài quá 60 dòng thì tách thành `\@@_pair_<bước>:`, mỗi hàm có một dòng chú thích nói nó làm gì.
- Biến mới khai ở đầu tệp, tên `\l_@@_pair_<tên>_<kiểu>`, không có chữ số (`\l_@@_pair_x1_tl` là sai; dùng `\l_@@_pair_xa_tl`).
- Kiểm đầu vào trước, tính sau. Gặp lỗi thì gọi `\tc_object_fail:nn` và không tính tiếp: bọc phần tính trong `\tc_object_if_ok:T { ... }`.
- Cần một phép toán lõi chưa có (Phụ lục B): dừng và báo kẹt. Không tự viết.

---

## A5 · Test của một đối tượng: `testfiles/pair-01.lvt`

```latex
% T1: Pair; messages raised here: no-solution, unknown-id
\input{regression-test.tex}
\documentclass{article}
\ExplSyntaxOn
\debug_on:n { check-declarations, deprecation }
\msg_redirect_class:nn { warning } { info }
\ExplSyntaxOff
\usepackage{fastsample}
\SampleSetup{ locale = en }
\begin{document}
\START
\TEST{pair-define-then-solve}{
  \SampleDefinePair{ id = p1, a = 3/4, b = -2 }
  \SampleSolvePair{ id = p1 }
  \SampleShow{ id = p1 }
  $\SamplePrint{ from = p1.sum }, \SamplePrint{ from = p1.product }, \SamplePrint{ from = p1.quotient }$
}
\TEST{pair-solve-with-input}{
  \SampleSolvePair{ id = p2, b = 0.5, a = 7 }
  \SampleShow{ id = p2 }
}
\TEST{pair-no-solution}{
  \SampleSetup{ on-error = warning }
  \SampleSolvePair{ id = p3, a = 1, b = 0 }
  \SampleShow{ id = p3 }
}
\END
```

Mỗi tệp test có:

- Dòng đầu nêu mọi thông báo được gây ra (`messages raised here:`), để luật T2 thấy chúng.
- Một `TEST` cho mỗi nhóm, tên `<đối tượng>-<việc>`: `define-then-solve`, `solve-with-input`, mỗi `method`, mỗi giới hạn (`limit-<khóa>-ok`, `limit-<khóa>-over`), mỗi lỗi.
- Thứ tự khóa đảo ở ít nhất một `TEST` (ví dụ `b` trước `a` ở trên).
- Kết quả chỉ in bằng `\<P>Show{id = ...}` hoặc `\<P>Print`. Không tự viết `\iow_log`, trừ test của lõi.

Tệp quá 60 `TEST` thì tách sang `pair-02.lvt`.

---

## A6 · Oracle: `oracle/pair.py`

```python
"""Oracle của Pair (fastsample). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli, rat_text, rat_val  # noqa: E402

OBJECT = "Pair"
COMMAND = "SampleSolvePair"
FIELDS = ["sum", "product", "quotient"]


def solve(a, b):
    """Trả {trường: dạng Val}; vô nghiệm thì raise Fail(<tên thông báo>)."""
    if b == 0:
        raise Fail("no-solution")
    return {"sum": rat_val(a + b), "product": rat_val(a * b), "quotient": rat_val(a / b)}


def keys(inputs):
    """Chữ của các khóa nhập, như người dùng viết."""
    return f"a = {rat_text(inputs['a'])}, b = {rat_text(inputs['b'])}"


# Ca biên: luôn chạy, trước ca ngẫu nhiên.
EDGE = [
    {"a": Fraction(0), "b": Fraction(1)},
    {"a": Fraction(1), "b": Fraction(0)},
    {"a": Fraction(-7, 3), "b": Fraction(-7, 3)},
    {"a": Fraction(10**12), "b": Fraction(1, 10**12)},
]

# Ví dụ tính tay: --self-test so solve() với chúng.
EXAMPLES = [
    ({"a": Fraction(3, 4), "b": Fraction(-2)}, {"sum": "-5/4", "product": "-3/2", "quotient": "-3/8"}),
]


def cases(rng, count):
    def number():
        return Fraction(rng.randint(-50, 50), rng.randint(1, 12))
    return EDGE + [{"a": number(), "b": number()} for _ in range(count - len(EDGE))]


if __name__ == "__main__":
    cli(sys.modules[__name__])
```

- Trường `real`: `solve` trả `float`; `oracle.py` so với dung sai `tolerance` của `package.toml`.
- Trường `list<T>`: trả `list` các chuỗi dạng Val.
- `--self-test` (chỉ chạy trên CI, job `rest`) chạy `EXAMPLES` và gọi `solve` trên 1.000 ca để chắc không có ngoại lệ lạ. `--show "<khóa>"` in kết quả của một đầu vào.

---

## A7 · Vẽ một đối tượng: `drivers/fastsample-draw-pair.dtx`

```latex
% \iffalse meta-comment
% Part of fastsample. Typeset through fastsample.dtx.
% \fi
%
% \begin{documentation}
%
% \section{Drawing a Pair}
%
% \cs{SampleDrawPair} marks |a| and |b| on a number line. Roles:
% |axis| and |point|.
%
% \begin{function}{\fastsample_pair_draw:}
%   \begin{syntax}
%     \cs{fastsample_pair_draw:}
%   \end{syntax}
%   Called inside a read-only transaction. Not expandable.
% \end{function}
%
% \end{documentation}
%
% \begin{implementation}
%
% \section{Drawing a Pair}
%
%    \begin{macrocode}
%<*code>
%<@@=fastsample>
\fp_new:N \l_@@_pair_xa_fp
\fp_new:N \l_@@_pair_xb_fp
\cs_new_protected:Npn \fastsample_pair_draw:
  {
    \tc_object_get:nN { a } \l_@@_pair_a_tl
    \tc_object_get:nN { b } \l_@@_pair_b_tl
    \fp_set:Nn \l_@@_pair_xa_fp
      { \tc_value_fp:nV { rat } \l_@@_pair_a_tl }
    \fp_set:Nn \l_@@_pair_xb_fp
      { \tc_value_fp:nV { rat } \l_@@_pair_b_tl }
    \tc_draw_begin:e
      {
        \fp_eval:n
          { min(\l_@@_pair_xa_fp,\l_@@_pair_xb_fp) - 1 } ,
        \fp_eval:n
          { max(\l_@@_pair_xa_fp,\l_@@_pair_xb_fp) + 1 } ,
        -1 , 1
      }
    \tc_draw_axes:n { x }
    \tc_draw_point:nen { point }
      { ( \fp_use:N \l_@@_pair_xa_fp , 0 ) } { $a$ }
    \tc_draw_point:nen { point }
      { ( \fp_use:N \l_@@_pair_xb_fp , 0 ) } { $b$ }
    \tc_draw_end:
  }
%</code>
%    \end{macrocode}
%
% \end{implementation}
```

Luật: chỉ `\tc_object_get`, `\tc_value_*`, `\fp_*` (để tính cửa sổ, tọa độ), `\tc_draw_*`. CẤM `\tc_object_put`, mọi lệnh TikZ, tên màu, đơn vị độ dài (H1).

Test vẽ `testfiles/pair-draw-01.lvt`: như A5, nạp `\usepackage[draw]{fastsample}`, thêm vào phần mở đầu:

```latex
\ExplSyntaxOn
\tc_draw_trace:n { on }
\ExplSyntaxOff
```

Trong phần thân, mỗi `TEST` giải rồi vẽ: `\par\SampleSolvePair{...}\SampleDrawPair{ id = p1 }\par` (bọc `\par` để các hình không xếp ngang gây `Overfull \hbox`). Có thêm một `TEST` `pair-draw-not-solved` (thông báo `not-solved`). Dòng `draw ...` trong log là kết quả được so.

---

## A8 · Hồ sơ so với gói cũ: `oracle/legacy.py`

```python
"""So fastsample mới với gói cũ (luật T8). Mỗi hạng mục ≥ 100 ca."""
from fractions import Fraction

OLD_DIR = "SampleCompute"                 # thư mục trong TeX-Compute Packages/
OLD_PREAMBLE = r"\usepackage{fastsample}"  # nạp gói cũ
SEED = 20261222

# Sai khác đã giải thích: "<hạng mục>:<số ca>": "lý do"
KNOWN = {}


def pair(rng, i):
    """Trả (mã TeX cho gói cũ, khóa nhập cho gói mới, {trường: tên in ở gói cũ})."""
    a = Fraction(rng.randint(-20, 20), rng.randint(1, 9))
    b = Fraction(rng.randint(1, 20), rng.randint(1, 9))
    old = (rf"\OldSampleSum{{{a}}}{{{b}}}\typeout{{LEGACY c{i}.sum = \OldSampleResult}}")
    return old, {"a": a, "b": b}, ["sum"]


def normalize(field, text):
    """Đưa chữ của gói cũ về dạng Val của gói mới (bỏ khoảng trắng, \\frac{p}{q} → p/q)."""
    return text.replace(" ", "")


CATEGORIES = {"pair": (pair, 100)}
```

Dòng `\typeout{LEGACY c<i>.<trường> = ...}` là cách duy nhất gói cũ báo kết quả. Thợ đọc tài liệu và mã gói cũ để biết lệnh cũ nào cho ra giá trị.

---

## A9 · `bench/solve.tex`

```latex
% G4: mỗi kiểu đối tượng một bài, lặp năm vòng.
\documentclass{article}
\usepackage{fastsample}
\begin{document}
\ExplSyntaxOn
\cs_new_protected:Npn \ROUNDS { \int_step_inline:nn { 5 } }
\ExplSyntaxOff
\ROUNDS{%
  \SampleSolvePair{id=p, a=355/113, b=-22/7}% LẶP: một dòng mỗi kiểu
}
x
\end{document}
```

Chọn đầu vào cỡ trung bình (khoảng một nửa giới hạn), để bài chạy trên 0,2 giây trên pdfTeX. Bài quá nhẹ không bắt được hồi quy 10%.

---

## A10 · `README.md`

~~~markdown
# fastsample

Gói mẫu của TeX-Compute Library. Đối tượng: `Pair`.

```latex
\usepackage[draw]{fastsample}
\SampleSolvePair{ id = p, a = 3/4, b = -2 }
Tổng: $\SamplePrint{ from = p.sum }$.
\SampleDrawPair{ id = p }
```

Tài liệu đầy đủ: `fastsample.pdf` (người dùng), `fastsample-user.pdf` sinh bởi `l3build doc`.
~~~

---

## A11 · `CHANGELOG.md`

~~~markdown
# Changelog — fastsample

## Chưa phát hành

### Đối tượng
- `Pair`: `\SampleDefinePair`, `\SampleSolvePair`, `\SampleDrawPair`.

### Cổng (sha <sha>, lượt CI <số>)
| Cổng | Kết quả |
| :--- | :--- |
| G1 | oracle <n> ca, gói cũ <n> ca, <k> sai khác đã giải thích |
| G2 | nạp <s> s, kèm draw <s> s |
| G3 | nhanh hơn gói cũ <x> đến <y> lần |
| G4 | mốc `solve` <s> s |
| G5–G7 | đạt |

### Lệnh cũ bỏ hoặc hoãn
| Lệnh cũ | Kết luận | Lý do |
| :--- | :--- | :--- |
~~~
