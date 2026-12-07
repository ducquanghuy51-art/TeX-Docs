"""Bring docs/fastgeo-api-reference.md (and its copy api/fastgeo-api-reference.md) up to 2.3.0.

The reference was written for 2.2.0 by hand/semi-automatically; this script applies the 2.3.0 changes once:
new command entries (GeoAssert..., GeoIfInside), changed entries, the key tables, the type tables, the version and scope notes.
It refuses to run twice (it looks for the marker 'id="changes"').   python tools/update_api_reference.py [--write]
"""
from __future__ import annotations
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOC = ROOT / "api" / "fastgeo-api-reference.md"
COPY = ROOT / "api" / "fastgeo-api-reference.md"

s = DOC.read_text(encoding="utf-8").replace("\r\n", "\n")
if 'id="changes"' in s:
    sys.exit("already updated")


def must(old: str, new: str, count: int = 1) -> None:
    global s
    assert s.count(old) >= 1, "not found: " + old[:80]
    s = s.replace(old, new, count)


def entry(cmd, syntaxes, desc, family, params, result, example, notes=""):
    anchor = cmd.lstrip("\\").lower()
    out = [f'<a id="{anchor}"></a>', "", f"### `{cmd}`", "", "**Cú pháp**", "", "```latex"] + syntaxes + ["```", "", f"**Mô tả.** {desc}", ""]
    if family:
        out += [f"**Họ khóa:** [`{family}`](#keys-{family.replace('/', '-').replace(' ', '-')}). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.", ""]
    out += ["**Tham số**", "", "| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |", "|---|---|---|---|"]
    out += [f"| {i} | {a} | {b} | {c} |" for i, (a, b, c) in enumerate(params, 1)]
    out += ["", f"**Kết quả:** {result}", ""]
    if notes:
        out += [f"**Ghi chú.** {notes}", ""]
    out += ["**Ví dụ**", "", "```latex", r"\documentclass{article}", r"\usepackage{fastgeo}", r"\begin{document}"] + example + [r"\end{document}", "```", ""]
    return "\n".join(out) + "\n"


OPT = ("options", "Key–value, tùy chọn", "`tol` (mặc định 1e-7, sai số tương đối), `status-out`, `error-out`, `print` (mặc định true).")
ASSERT_FAIL = "Số đối tượng ngoài miền cho phép gây một cảnh báo và kết quả FAIL (`error-out` nhận `nan`); `compat=2.2` giữ cách đọc cũ cho `Collinear`/`Concyclic`/`Concurrent`."

# ----------------------------------------------------------------------------------------------------- 1. version and changes
must(
    s[s.index("**Phiên bản:**"):s.index("\n", s.index("**Phiên bản:**"))],
    "**Phiên bản:** `2.3.0` · **Ngày phát hành trong mã nguồn:** `2026/11/11`. Tài liệu đã được cập nhật cho 2.3.0; các thay đổi so với 2.2.0 được tóm tắt ở mục \"Thay đổi trong 2.3.0\" ngay sau mục lục và được đưa vào đúng chỗ trong từng mục.",
)
must("- [Quy ước và cách nạp package](#conventions)", "- [Thay đổi trong 2.3.0](#changes)\n- [Quy ước và cách nạp package](#conventions)")
changes = r"""<a id="changes"></a>

## Thay đổi trong 2.3.0

Chi tiết từng thay đổi nằm trong `CHANGELOG.md` và `UPGRADING.md` (cách quay về hành vi cũ: `\GeoSetup{compat=2.2}` hoặc `compat=2.1`).

| Nhóm | Thay đổi | Xem |
|---|---|---|
| Sửa lỗi | `\GeoAssertCollinear`, `\GeoAssertConcyclic`, `\GeoAssertConcurrent` kiểm tra **mọi** đối tượng (trước đó chỉ đọc 3, 4, 3 đối tượng đầu và có thể báo PASS sai); `\GeoAssertOrthogonal`/`\GeoAssertTangent` nhận đúng 2 đối tượng; sai số lượng là FAIL kèm cảnh báo | [Điều kiện và kiểm chứng](#checks) |
| Lệnh mới | `\GeoAssertParallel`, `\GeoAssertMidpoint`, `\GeoAssertEqualDistances`, `\GeoAssertBisector`, `\GeoAssertSupplementary`, `\GeoAssertPower`, `\GeoAssertEqualPower`, `\GeoAssertBetween`, `\GeoAssertInside`, `\GeoIfInside` | [Điều kiện và kiểm chứng](#checks) |
| Chế độ mới | `\GeoSolve`: `tangent-points`, `arc-midpoint`, `segment-segment-intersect`, `segment-circle-intersect`, `parallel-tangents`, `isogonal-line`, `angle-copy`, `line-bisector`, và `reflect` nhận `line=`; `\GeoPoint`: `parallelogram`, `tangent-contact` | [Các nhánh type](#types) |
| Khóa mới | `\GeoSetup`: `compat=2.3`, `assert-legacy`, `snap-zero`, `preamble-commands`; `\GeoSolve`: `domain`; `\GeoAutoClip`: `fit-width`, `fit-height`, `outlier-factor`, `outlier-arrows`, `outlier-style`; họ mới `fastgeo/predinside` | [Danh mục khóa](#keys) |
| Đổi hành vi (có đường lui) | giao đường–đường tròn và hai đường tròn: tọa độ nhỏ hơn 1e-13 kích thước hình là 0 (`snap-zero`); `reflect` với `line=` là ảnh của một đường thẳng (trước đây là `nan`) | [Danh mục khóa](#keys) |
| Phiên bản và kiểm thử | 120 lệnh `\Geo...`; 2437 kiểm tra tự động trên pdfLaTeX, XeLaTeX và LuaLaTeX (TeX Live 2025) | [Phạm vi](#source) |

"""
must('<a id="conventions"></a>', changes + '<a id="conventions"></a>')
i = s.index("\n## Bổ sung bản 2.3")
s = s[:i].rstrip("\n") + "\n"
# (the appended summary is replaced by the section above)

# ----------------------------------------------------------------------------------------------------- 2. checks section
links_old = s[s.index("[`\\GeoIfCollinear`](#geoifcollinear)"):s.index("\n", s.index("[`\\GeoIfCollinear`](#geoifcollinear)"))]
names = ["GeoIfCollinear", "GeoIfConcyclic", "GeoIfConcurrent", "GeoIfParallel", "GeoIfPerpendicular", "GeoIfTangent", "GeoIfInside",
         "GeoAssertCollinear", "GeoAssertConcyclic", "GeoAssertConcurrent", "GeoAssertOrthogonal", "GeoAssertTangent", "GeoAssertParallel",
         "GeoAssertMidpoint", "GeoAssertEqualDistances", "GeoAssertBisector", "GeoAssertSupplementary", "GeoAssertPower", "GeoAssertEqualPower",
         "GeoAssertBetween", "GeoAssertInside"]
must(links_old, " · ".join("[`\\%s`](#%s)" % (n, n.lower()) for n in names))


def patch(anchor, syntax_old_first_line, syntax_new, desc_old_prefix, desc_new):
    global s
    a = s.index(f'<a id="{anchor}"></a>')
    b = s.index('<a id="', a + 10)
    blk = s[a:b]
    assert syntax_old_first_line in blk, anchor
    blk = blk.replace(syntax_old_first_line, syntax_new, 1)
    m = re.search(r"\*\*Mô tả\.\*\* .*\n", blk)
    blk = blk[:m.start()] + "**Mô tả.** " + desc_new + "\n" + blk[m.end():]
    s = s[:a] + blk + s[b:]


patch("geoassertcollinear", r"\GeoAssertCollinear[print=false, tol=<t>, status-out=<name>, error-out=<id>]{A,B,C}",
      r"\GeoAssertCollinear[print=false, tol=<t>, status-out=<name>, error-out=<id>]{A,B,C,...}", "",
      "Đo sai số thẳng hàng của ba điểm hoặc nhiều hơn (mỗi điểm sau hai điểm đầu được so với đường thẳng qua hai điểm đó; sai số báo cáo là lớn nhất) và in PASS/FAIL, hoặc lưu kết quả theo các khóa đầu ra. Từ 2.3 mọi điểm trong danh sách đều được kiểm tra, ít hơn ba điểm là FAIL kèm cảnh báo; `compat=2.2` giữ cách đọc cũ (chỉ ba điểm đầu).")
patch("geoassertconcyclic", r"\GeoAssertConcyclic", r"\GeoAssertConcyclic", "",
      "Đo sai số đồng viên của bốn điểm hoặc nhiều hơn: đường tròn đi qua ba điểm đầu, sai số là lớn nhất của |khoảng cách − bán kính| / bán kính trên các điểm còn lại. Ba điểm đầu thẳng hàng cho `nan` (FAIL) và một cảnh báo. Ít hơn bốn điểm là FAIL kèm cảnh báo; `compat=2.2` chỉ đọc bốn điểm đầu.")
patch("geoassertconcurrent", r"\GeoAssertConcurrent", r"\GeoAssertConcurrent", "",
      "Đo sai số đồng quy của ba đường thẳng hoặc nhiều hơn (giao điểm của hai đường đầu, khoảng cách tới các đường còn lại). Ít hơn ba đường là FAIL kèm cảnh báo; `compat=2.2` chỉ đọc ba đường đầu.")
patch("geoassertorthogonal", r"\GeoAssertOrthogonal", r"\GeoAssertOrthogonal", "",
      "Đo sai số vuông góc của hai đường thẳng (hoặc hai mặt phẳng, hai vectơ). Nhận đúng hai đối tượng: từ 2.3 số lượng khác là FAIL kèm cảnh báo.")
patch("geoasserttangent", r"\GeoAssertTangent", r"\GeoAssertTangent", "",
      "Đo sai số tiếp xúc giữa đường thẳng và đường tròn, hoặc giữa hai đường tròn, rồi in hoặc lưu PASS/FAIL. Nhận đúng hai đối tượng: từ 2.3 số lượng khác là FAIL kèm cảnh báo.")

# GeoIfInside after GeoIfTangent
if_inside = entry(
    r"\GeoIfInside", [r"\GeoIfInside[tol=<t>, strict=true|false]{P}{A,B,C}{<then>}{<else>}"],
    "Chạy nhánh then khi điểm $P$ nằm trong tam giác $ABC$: các tọa độ trọng tâm của $P$ đều $\\ge -\\mathrm{tol}$ (biên được tính là trong; với `strict=true` đòi $>\\mathrm{tol}$). Tam giác suy biến cho nhánh else và một cảnh báo.",
    "fastgeo/predinside",
    [("options", "Key–value, tùy chọn", "`tol` (mặc định lấy từ `\\GeoSetup{tol=}`, ban đầu 1e-9), `strict`."), ("P", "ID điểm", "Điểm cần kiểm tra."),
     ("triangle", "Danh sách 3 ID điểm", "Ba đỉnh; hướng của tam giác không quan trọng."), ("then", "Mã LaTeX", "Thực thi khi điều kiện đúng."),
     ("else", "Mã LaTeX", "Thực thi khi điều kiện sai hoặc dữ liệu không xác định.")],
    "branch.",
    [r"\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={0,4}}", r"\GeoPoint{id=P,pos={1,1}}\GeoPoint{id=Q,pos={5,5}}\GeoPoint{id=E,pos={2,0}}",
     r"\GeoIfInside{P}{A,B,C}{P inside}{P outside}; \GeoIfInside{Q}{A,B,C}{Q inside}{Q outside};", r"\GeoIfInside{E}{A,B,C}{E on the edge: inside}{outside};", r"\GeoIfInside[strict=true]{E}{A,B,C}{inside}{E on the edge: not strictly inside}"])
a = s.index('<a id="geoassertcollinear"></a>')
s = s[:a] + if_inside + s[a:]

PTS3 = [r"\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=C,pos={0,4}}\GeoPoint{id=P,pos={1,1}}"]
new_asserts = ""
new_asserts += entry(r"\GeoAssertParallel", [r"\GeoAssertParallel[<options>]{L1,L2}"],
    "Đo sai số song song của hai đường thẳng (hoặc hai mặt phẳng): $|\\vec u\\times\\vec v|/(|\\vec u||\\vec v|)$ với $\\vec u,\\vec v$ là hai vectơ chỉ phương (pháp tuyến). Hai đường trùng nhau cho PASS.",
    "fastgeo/assert", [OPT, ("objects", "Danh sách 2 ID", "Hai đường thẳng (hoặc hai mặt phẳng) cùng loại.")], "`PASS` / `FAIL`, sai số.",
    [r"\GeoPoint{id=O,pos={0,0}}\GeoPoint{id=P,pos={1,2}}\GeoPoint{id=Q,pos={0,1}}\GeoPoint{id=R,pos={1,3}}",
     r"\GeoLine{id=L1,through={O,P}}\GeoLine{id=L2,through={Q,R}}", r"\GeoAssertParallel{L1,L2}"], ASSERT_FAIL)
new_asserts += entry(r"\GeoAssertMidpoint", [r"\GeoAssertMidpoint[<options>]{M,A,B}"],
    "Kiểm tra $M$ là trung điểm của $AB$. Sai số là $|M-(A+B)/2|$ chia cho lớn nhất của $|AB|,|MA|,|MB|$; ba điểm trùng nhau cho PASS.",
    "fastgeo/assert", [OPT, ("objects", "Danh sách 3 ID điểm", "Thứ tự $M, A, B$.")], "`PASS` / `FAIL`, sai số.",
    [r"\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,2}}\GeoPoint{id=M,pos={2,1}}", r"\GeoAssertMidpoint{M,A,B}"], ASSERT_FAIL)
new_asserts += entry(r"\GeoAssertEqualDistances", [r"\GeoAssertEqualDistances[<options>]{A,B,C,D,...}"],
    "Kiểm tra các đoạn lấy theo cặp bằng nhau: $|AB|=|CD|=\\dots$ Sai số là lớn nhất của $|d_i-d_1|/\\max(d_i,d_1)$ (0 khi cả hai bằng 0). Số điểm phải chẵn và không ít hơn bốn.",
    "fastgeo/assert", [OPT, ("objects", "Danh sách ID điểm, số chẵn", "Các cặp $(A,B),(C,D),\\dots$.")], "`PASS` / `FAIL`, sai số.",
    [r"\GeoPoint{id=O,pos={0,0}}\GeoPoint{id=P,pos={3,4}}\GeoPoint{id=Q,pos={5,0}}\GeoPoint{id=R,pos={0,-5}}", r"\GeoAssertEqualDistances{O,P,O,Q,O,R}"], ASSERT_FAIL)
new_asserts += entry(r"\GeoAssertBisector", [r"\GeoAssertBisector[<options>]{P,A,B,C}"],
    "Kiểm tra đường thẳng $AP$ là phân giác trong của góc $BAC$: sai số là $|\\angle BAP-\\angle PAC|/\\pi$, nên phân giác ngoài cho $1/2$. Tia đối của phân giác trong cũng cho PASS; một cạnh dài 0 cho `nan` (FAIL) và cảnh báo.",
    "fastgeo/assert", [OPT, ("objects", "Danh sách 4 ID điểm", "Thứ tự $P, A, B, C$ (đỉnh là $A$).")], "`PASS` / `FAIL`, sai số.",
    [r"\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={1,0}}\GeoPoint{id=C,pos={0,1}}\GeoPoint{id=P,pos={1,1}}", r"\GeoAssertBisector{P,A,B,C}"], ASSERT_FAIL)
new_asserts += entry(r"\GeoAssertSupplementary", [r"\GeoAssertSupplementary[<options>]{A,B,C,D,E,F}"],
    "Kiểm tra $\\angle ABC+\\angle DEF=180^\\circ$ (đỉnh là điểm thứ hai và thứ năm). Sai số là $|\\angle ABC+\\angle DEF-\\pi|/\\pi$; một cạnh dài 0 cho `nan` (FAIL).",
    "fastgeo/assert", [OPT, ("objects", "Danh sách 6 ID điểm", "$A,B,C$ rồi $D,E,F$.")], "`PASS` / `FAIL`, sai số.",
    [r"\GeoPoint{id=A,pos={1,0}}\GeoPoint{id=B,pos={0,0}}\GeoPoint{id=C,pos={0,1}}", r"\GeoPoint{id=D,pos={11,0}}\GeoPoint{id=E,pos={10,0}}\GeoPoint{id=F,pos={10,1}}",
     r"\GeoAssertSupplementary{A,B,C,D,E,F}"], ASSERT_FAIL)
new_asserts += entry(r"\GeoAssertPower", [r"\GeoAssertPower[<options>]{P,K,value}"],
    "Kiểm tra phương tích của $P$ đối với đường tròn phẳng $K$ bằng số `value`: sai số $|\\mathrm{pow}-v|/\\max(|\\mathrm{pow}|,|v|,r^2)$.",
    "fastgeo/assert", [OPT, ("objects", "3 phần tử", "ID điểm, ID đường tròn, rồi một số (biểu thức l3fp).")], "`PASS` / `FAIL`, sai số.",
    [r"\GeoPoint{id=O,pos={0,0}}\GeoPoint{id=P,pos={3,0}}\GeoCircle{id=K,center=O,radius=2}", r"\GeoAssertPower{P,K,5}"], ASSERT_FAIL)
new_asserts += entry(r"\GeoAssertEqualPower", [r"\GeoAssertEqualPower[<options>]{P,K,Q,L}"],
    "Kiểm tra phương tích của $P$ đối với $K$ bằng phương tích của $Q$ đối với $L$ (đường tròn phẳng).",
    "fastgeo/assert", [OPT, ("objects", "Danh sách 4 ID", "Điểm, đường tròn, điểm, đường tròn.")], "`PASS` / `FAIL`, sai số.",
    [r"\GeoPoint{id=O,pos={0,0}}\GeoPoint{id=P,pos={3,0}}\GeoPoint{id=Q,pos={0,3}}\GeoCircle{id=K,center=O,radius=2}", r"\GeoAssertEqualPower{P,K,Q,K}"], ASSERT_FAIL)
new_asserts += entry(r"\GeoAssertBetween", [r"\GeoAssertBetween[<options>]{A,M,B}"],
    "Kiểm tra $M$ thuộc đoạn $AB$: sai số là $\\max(|\\vec{AM}\\times\\vec{AB}|/|AB|^2,\\,-t,\\,t-1,\\,0)$ với $t=\\vec{AM}\\cdot\\vec{AB}/|AB|^2$. Nếu $A=B$ sai số là 0 khi $M=A$, ngược lại là 1.",
    "fastgeo/assert", [OPT, ("objects", "Danh sách 3 ID điểm", "Thứ tự $A, M, B$.")], "`PASS` / `FAIL`, sai số.",
    [r"\GeoPoint{id=A,pos={0,0}}\GeoPoint{id=B,pos={4,0}}\GeoPoint{id=M,pos={1,0}}", r"\GeoAssertBetween{A,M,B}"], ASSERT_FAIL)
new_asserts += entry(r"\GeoAssertInside", [r"\GeoAssertInside[<options>]{P,A,B,C}"],
    "Kiểm tra $P$ nằm trong (hoặc trên biên) tam giác $ABC$: sai số là $\\max(0,-\\min\\lambda_i)$ với $\\lambda_i$ là các tọa độ trọng tâm của $P$. Tam giác suy biến cho `nan` (FAIL).",
    "fastgeo/assert", [OPT, ("objects", "Danh sách 4 ID điểm", "Thứ tự $P, A, B, C$.")], "`PASS` / `FAIL`, sai số.",
    PTS3 + [r"\GeoAssertInside{P,A,B,C}"], ASSERT_FAIL)
a = s.index('<a id="analysis"></a>')
s = s[:a] + new_asserts + s[a:]

# ----------------------------------------------------------------------------------------------------- 3. other entries
sol = s.index('<a id="geosolve"></a>')
m = re.compile(r"\*\*Mô tả\.\*\* .*\n").search(s, sol)
extra = r"""
**Chế độ thêm ở 2.3** (tất cả cho `nan` kèm một cảnh báo khi không xác định; chỉ hình phẳng):

| `type` | Đầu vào | Đầu ra |
|---|---|---|
| `tangent-points` | `point`, `circle` | `points-out={T1,T2}`, `lines-out={t1,t2}` (hai tiếp điểm và hai tiếp tuyến) |
| `arc-midpoint` | `circle`, `from`, `to`, `ref-point` hoặc `which=1\|2` | `point-out` (trung điểm của cung không chứa `ref-point`) |
| `segment-segment-intersect` | `segment1`, `segment2`, `domain=segment\|ray\|line` | `point-out` |
| `segment-circle-intersect` | `segment1`, `circle`, `domain` | `points-out={X1,X2}` (X1 gần điểm đầu hơn) hoặc `point-out` + `which` |
| `reflect` với `line=` | `line`, `across` (đường thẳng) | `line-out` (ảnh của đường thẳng) |
| `parallel-tangents` | `line`, `circle` | `lines-out={t1,t2}` |
| `isogonal-line` | `line` (chỉ lấy hướng), `points={A,B,C}` | `line-out` (đẳng giác tại $A$) |
| `angle-copy` | `between={X,Y,Z}`, `vertex`, `point` | `point-out` ($P$ quay quanh `vertex` theo góc có dấu $\angle XYZ$) |
| `line-bisector` | `lines={L1,L2}`, `which=1\|2` | `line-out` (hai đường song song chỉ có một phân giác) |

"""
s = s[:m.end()] + extra + s[m.end():]
gp = s.index("### `\\GeoPoint`")
m = re.compile(r"\*\*Mô tả\.\*\* .*\n").search(s, gp)
s = s[:m.end()] + "\n**Thêm ở 2.3:** `type=parallelogram, of={A,B,C}` cho đỉnh thứ tư $D=A+C-B$ (2D hoặc 3D); `type=tangent-contact, of={K1,K2}` cho tiếp điểm của hai đường tròn tiếp xúc (khoảng cách tâm bằng $r_1+r_2$ hoặc $|r_1-r_2|$ trong dung sai `tol` của `\\GeoSetup`; ngược lại `nan` và một cảnh báo).\n" + s[m.end():]
su = s.index("### `\\GeoSetup`")
m = re.compile(r"\*\*Mô tả\.\*\* .*\n").search(s, su)
s = s[:m.end()] + "\n**Thêm ở 2.3:** `compat=2.3` (mặc định; `2.2` và `2.1` phục hồi hành vi cũ), `assert-legacy`, `snap-zero`, `preamble-commands` — xem bảng khóa `fastgeo/setup`.\n" + s[m.end():]
ac = s.index("### `\\GeoAutoClip`")
m = re.compile(r"\*\*Mô tả\.\*\* .*\n").search(s, ac)
s = s[:m.end()] + "\n**Thêm ở 2.3:** `fit-width=<dim>` / `fit-height=<dim>` đặt đơn vị `x`, `y` của hình để hộp cắt (kể cả đệm) có kích thước đó (nếu có cả hai, lấy đơn vị nhỏ hơn; gọi trước khi vẽ); `outlier-factor=<f>` bỏ khỏi hộp các điểm xa hơn $f$ lần khoảng cách trung vị tới điểm trung vị, `outlier-arrows=true` vẽ mũi tên ở biên về phía các điểm đó, `outlier-style` là kiểu mũi tên.\n" + s[m.end():]

# ----------------------------------------------------------------------------------------------------- 4. key tables
must("| `compat` | Lựa chọn: `2.1`, `2.2` | 2.1 đặt legacy-zero=true, triangle-objects=all, surd-search=false; 2.2 phục hồi các mặc định mới. |",
     "| `compat` | Lựa chọn: `2.1`, `2.2`, `2.3` | 2.1: legacy-zero=true, triangle-objects=all, surd-search=false, assert-legacy=true, snap-zero=false; 2.2: các mặc định của 2.2 (assert-legacy=true, snap-zero=false); 2.3: mặc định hiện nay. |\n"
     "| `assert-legacy` | Boolean `true` / `false` | true: `\\GeoAssertCollinear/Concyclic/Concurrent` chỉ đọc 3/4/3 đối tượng đầu như trước 2.3 (kèm cảnh báo); mặc định false. |\n"
     "| `snap-zero` | Boolean `true` / `false` | true: tọa độ của giao đường–đường tròn và hai đường tròn nhỏ hơn 1e-13 kích thước hình là 0; mặc định true. |\n"
     "| `preamble-commands` | Lựa chọn: `true`, `false` | true: định nghĩa ngay tám lệnh vỏ bọc (`\\GeoMidpoint`, `\\GeoPointReflect`, `\\GeoPerpendicularLineFromPoints`, `\\GeoCircumcenterFromPoints`, `\\GeoOrthocenter`, `\\GeoAngleBisector`, `\\GeoAngleBisectorEx`, `\\GeoIncenterAndContacts`) để dùng ở preamble; mặc định chúng được định nghĩa ở `\\begin{document}` và chỉ khi tài liệu chưa tự định nghĩa. |")
must("`legacy-zero=false`, `tol=1e-9`, `triangle-objects=lean`, `surd-search=true`.", "`legacy-zero=false`, `tol=1e-9`, `triangle-objects=lean`, `surd-search=true`, `assert-legacy=false`, `snap-zero=true`.")
must("**Dùng bởi:** `\\GeoAssertCollinear`, `\\GeoAssertConcyclic`, `\\GeoAssertConcurrent`, `\\GeoAssertOrthogonal`, `\\GeoAssertTangent`.",
     "**Dùng bởi:** `\\GeoAssertCollinear`, `\\GeoAssertConcyclic`, `\\GeoAssertConcurrent`, `\\GeoAssertOrthogonal`, `\\GeoAssertTangent`, `\\GeoAssertParallel`, `\\GeoAssertMidpoint`, `\\GeoAssertEqualDistances`, `\\GeoAssertBisector`, `\\GeoAssertSupplementary`, `\\GeoAssertPower`, `\\GeoAssertEqualPower`, `\\GeoAssertBetween`, `\\GeoAssertInside`. Các lệnh mới chỉ đọc danh sách vị trí (không dùng khóa `point1`, `line1`...).")
must("| `style` | Chuỗi / token list | Danh sách tùy chọn TikZ; bọc trong {} nếu có dấu phẩy. |\n\n**Mặc định:** `padding-x=padding-y=1`, `draw=false`.",
     "| `style` | Chuỗi / token list | Danh sách tùy chọn TikZ; bọc trong {} nếu có dấu phẩy. |\n| `fit-width` | Kích thước TeX | Đặt đơn vị x, y sao cho hộp cắt rộng đúng bằng giá trị này (nhận cả `0.5\\linewidth`). |\n| `fit-height` | Kích thước TeX | Tương tự cho chiều cao; có cả hai thì lấy đơn vị nhỏ hơn. |\n| `outlier-factor` | Số thực | Bỏ khỏi hộp các điểm xa hơn hệ số này lần khoảng cách trung vị; cần ít nhất 3 điểm; 0 (mặc định) là tắt. |\n| `outlier-arrows` | Boolean `true` / `false` | Vẽ mũi tên ở biên hộp về phía mỗi điểm bị bỏ; mặc định false. |\n| `outlier-style` | Chuỗi / token list | Kiểu TikZ của mũi tên; mặc định `->, thick`. |\n\n**Mặc định:** `padding-x=padding-y=1`, `draw=false`, `outlier-factor=0`, `outlier-arrows=false`.")
sk = s.index('<a id="keys-fastgeo-solve"></a>')
sep = s.index("|---|---|---|\n", sk) + len("|---|---|---|\n")
s = s[:sep] + "| `domain` | Lựa chọn: `segment`, `ray`, `line` | Độ dài các đoạn của `segment-segment-intersect` và `segment-circle-intersect`: đoạn (mặc định), tia từ điểm đầu qua điểm thứ hai, hoặc cả đường thẳng. |\n" + s[sep:]
must("- [`fastgeo/pred`](#keys-fastgeo-pred)\n", "- [`fastgeo/pred`](#keys-fastgeo-pred)\n- [`fastgeo/predinside`](#keys-fastgeo-predinside)\n")
must('<a id="keys-fastgeo-conic"></a>', '<a id="keys-fastgeo-predinside"></a>\n\n### `fastgeo/predinside`\n\n**Dùng bởi:** `\\GeoIfInside`.\n\n| Khóa | Kiểu / miền giá trị | Ý nghĩa |\n|---|---|---|\n| `tol` | Số thực / biểu thức l3fp | Dung sai tương đối trên các tọa độ trọng tâm. |\n| `strict` | Boolean `true` / `false` | true: biên không tính là trong; mặc định false. |\n\n**Mặc định:** `tol` lấy từ `\\GeoSetup{tol=...}`, `strict=false`.\n\n<a id="keys-fastgeo-conic"></a>')

# ----------------------------------------------------------------------------------------------------- 5. type tables
pt = s.index("### `point`: giá trị `type`")
sep = s.index("|---|---|\n", pt) + len("|---|---|\n")
s = s[:sep] + "| `parallelogram` | `of` (ba điểm $A,B,C$; kết quả $A+C-B$) |\n| `tangent-contact` | `of` (hai đường tròn) |\n" + s[sep:]
must("| `reflect` | `point-out`, `point`, `across` |", "| `reflect` | `point-out`, `point`, `across`; với `line` thay cho `point`: `line-out` (ảnh của đường thẳng) |\n"
     "| `tangent-points` | `point`, `circle`, `points-out`, `lines-out` |\n| `arc-midpoint` | `circle`, `from`, `to`, `ref-point`, `which`, `point-out` |\n"
     "| `segment-segment-intersect` | `segment1`, `segment2`, `domain`, `point-out` |\n| `segment-circle-intersect` | `segment1`, `circle`, `domain`, `points-out`, `point-out`, `which` |\n"
     "| `parallel-tangents` | `line`, `circle`, `lines-out` |\n| `isogonal-line` | `line`, `points`, `line-out` |\n| `angle-copy` | `between`, `vertex`, `point`, `point-out` |\n| `line-bisector` | `lines`, `which`, `line-out` |")

# ----------------------------------------------------------------------------------------------------- 6. outputs and scope
must("Dữ liệu dùng số thực hữu hạn,", "Từ 2.3, một đại lượng không xác định (điểm trong đường tròn không có tiếp tuyến, hai đường song song không cắt nhau, ...) là `nan` kèm đúng một cảnh báo; các lệnh `\\GeoAssert...` cho `nan` là FAIL.\n\nDữ liệu dùng số thực hữu hạn,")
sha = hashlib.sha256((ROOT / "fastgeo.sty").read_bytes()).hexdigest()
a = s.index('<a id="source"></a>')
tail = s[a:]
tail = re.sub(r"Tài liệu ghi nhận \*\*110 tên lệnh công khai duy nhất\*\*, \*\*2 môi trường\*\* và \*\*532 khai báo khóa trong 30 họ l3keys\*\*\.",
              "Bản 2.2.0 của tài liệu ghi nhận **110 tên lệnh công khai duy nhất**, **2 môi trường** và **532 khai báo khóa trong 30 họ l3keys**; bản 2.3.0 có **120 lệnh `\\\\Geo...` được định nghĩa** (đếm bằng `python tools/coverage.py`) và thêm họ khóa `fastgeo/predinside`. Các con số về khai báo khóa không được đếm lại cho 2.3.", tail)
tail = re.sub(r"SHA-256 của `fastgeo.sty` gốc: `[0-9a-f]{64}`\.", f"SHA-256 của `fastgeo.sty` 2.3.0 (dạng tệp trong thư mục làm việc): `{sha}`.", tail)
tail = re.sub(r"\*\*Kiểm chứng ví dụ:\*\*.*", "**Kiểm chứng ví dụ:** bản 2.2.0 của tài liệu ghi 112 tài liệu ví dụ biên dịch được. Với 2.3.0: bộ kiểm thử tự động (`python qa/qa.py run`, 2437 kiểm tra) chạy trên pdfLaTeX, XeLaTeX và LuaLaTeX của TeX Live 2025, gồm các ví dụ nhỏ `examples/mini/` (có giá trị mong đợi tính độc lập) và dựng hình của 18 ví dụ IMO; các ví dụ **mới** của tài liệu này đã được biên dịch bằng pdfLaTeX. Không có thử nghiệm trên phiên bản TeX Live khác hay hệ điều hành khác.", tail, flags=re.S) if False else tail
s = s[:a] + tail

out = s.replace("\n", "\r\n") if "\r\n" in DOC.read_bytes().decode("utf-8", "replace") else s
if "--write" in sys.argv:
    DOC.write_text(s, encoding="utf-8", newline="\n")
    COPY.write_text(s, encoding="utf-8", newline="\n")
    print("wrote", DOC, "and", COPY, len(s.splitlines()), "lines")
else:
    print("dry run ok", len(s.splitlines()), "lines")
