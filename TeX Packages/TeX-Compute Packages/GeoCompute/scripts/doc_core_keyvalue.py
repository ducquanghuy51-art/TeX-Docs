"""One-off: add the key-value forms (version 2.3) of the eight core construction commands to the API reference
(docs/ and api/ copies) and to COMMANDS.md.   python tools/doc_core_keyvalue.py"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BS = chr(92)

# command -> (key line for the syntax block, paragraph, positional equivalent used in the paragraph)
ENTRIES = {
    "geopointreflect": (
        r"\GeoPointReflect{id=<P'>, point=<P>, across=<L>}",
        "Khóa: `id` (điểm đầu ra), `point` (điểm cần phản xạ), `across` (điểm, đường thẳng hoặc mặt phẳng). Tương đương "
        "`\\GeoPointReflection{id=,point=,across=}`.",
    ),
    "geoperpendicularlinefrompoints": (
        r"\GeoPerpendicularLineFromPoints{id=<L>, through=<P>, perpendicular-to={<A>,<B>}}",
        "Khóa: `id` (đường đầu ra), `through` (điểm đường đi qua), `perpendicular-to` (đúng hai điểm xác định đường AB).",
    ),
    "geocircumcenterfrompoints": (
        r"\GeoCircumcenterFromPoints{id=<O>, of={<A>,<B>,<C>}, radius=<radius-id>}",
        "Khóa: `id` (tâm đầu ra), `of` (đúng ba điểm), `radius` (tùy chọn: scalar bán kính).",
    ),
    "geoorthocenter": (
        r"\GeoOrthocenter{id=<H>, of={<A>,<B>,<C>}}",
        "Khóa: `id` (trực tâm đầu ra), `of` (đúng ba đỉnh).",
    ),
    "geoanglebisector": (
        r"\GeoAngleBisector{id=<L>, vertex=<A>, between={<B>,<C>}, foot=<D>}",
        "Khóa: `id` (đường đầu ra), `vertex` (đỉnh góc), `between` (hai điểm trên hai tia, đúng hai phần tử), `foot` (tùy chọn: giao điểm với BC). "
        "Dạng key viết đỉnh bằng khóa riêng nên không cần nhớ \"đỉnh đứng đầu\" của dạng vị trí.",
    ),
    "geoanglebisectorex": (
        r"\GeoAngleBisectorEx{id=<L>, vertex=<A>, between={<B>,<C>}, foot=<D>}",
        "Khóa như `\\GeoAngleBisector`: `id`, `vertex`, `between`, `foot` (tùy chọn).",
    ),
    "geoincenterandcontacts": (
        r"\GeoIncenterAndContacts{id=<I>, of={<A>,<B>,<C>}, contacts={<Ta>,<Tb>,<Tc>}, radius=<r>}",
        "Khóa: `id` (tâm nội tiếp), `of` (đúng ba đỉnh), `contacts` (tùy chọn: ba ID tiếp điểm trên BC, CA, AB; bỏ trống thì đặt tên "
        "`<id>_a`, `<id>_b`, `<id>_c`), `radius` (tùy chọn: scalar bán kính nội tiếp).",
    ),
}

COMMON = (
    "**Dạng key–value (từ 2.3).** Khi đối số thứ nhất chứa dấu `=`, lệnh đọc các khóa thay vì các đối số vị trí; có thể viết thêm "
    "`[<khóa>]` trước đối số đó. Dạng vị trí không đổi. Thiếu khóa hoặc sai số phần tử là một cảnh báo và kết quả không xác định (`nan`). "
)

for rel in ("docs/fastgeo-api-reference.md", "api/fastgeo-api-reference.md"):
    p = ROOT / rel
    s = p.read_text(encoding="utf-8").replace("\r\n", "\n")
    assert "Dạng key–value (từ 2.3)" not in s, "already applied"
    for anchor, (keyline, text) in ENTRIES.items():
        a = s.index('<a id="%s"></a>' % anchor)
        b = s.index('<a id="', a + 10)
        blk = s[a:b]
        # the key line goes at the end of the syntax block
        i = blk.index("```latex\n") + len("```latex\n")
        j = blk.index("```\n", i)
        blk = blk[:j] + keyline + "\n" + blk[j:]
        k = blk.index("**Tham số**")
        blk = blk[:k] + COMMON + text + "\n\n" + blk[k:]
        s = s[:a] + blk + s[b:]
    # the Midpoint entry already has the key form; nothing to add
    p.write_text(s, encoding="utf-8", newline="\n")

# COMMANDS.md: group 3 table
p = ROOT / "api" / "COMMANDS.md"
s = p.read_text(encoding="utf-8").replace("\r\n", "\n")
rows = {
    "| `\\GeoMidpoint` | `\\GeoMidpoint{M}{A}{B}` |": ("| `\\GeoMidpoint` | `\\GeoMidpoint{M}{A}{B}` hoặc `\\GeoMidpoint{id=M, of={A,B}}` |", None),
    "| `\\GeoPointReflect` | `\\GeoPointReflect{A'}{A}{O}` |": ("| `\\GeoPointReflect` | `\\GeoPointReflect{A'}{A}{O}` hoặc `\\GeoPointReflect{id=A', point=A, across=O}` |", None),
    "| `\\GeoPerpendicularLineFromPoints` | `\\GeoPerpendicularLineFromPoints{L}{P}{A}{B}` |": (
        "| `\\GeoPerpendicularLineFromPoints` | `\\GeoPerpendicularLineFromPoints{L}{P}{A}{B}` hoặc `\\GeoPerpendicularLineFromPoints{id=L, through=P, perpendicular-to={A,B}}` |", None),
    "| `\\GeoCircumcenterFromPoints` | `\\GeoCircumcenterFromPoints{O}[R]{A, B, C}` |": (
        "| `\\GeoCircumcenterFromPoints` | `\\GeoCircumcenterFromPoints{O}[R]{A, B, C}` hoặc `\\GeoCircumcenterFromPoints{id=O, of={A,B,C}, radius=R}` |", None),
    "| `\\GeoOrthocenter` | `\\GeoOrthocenter{H}{A}{B}{C}` |": ("| `\\GeoOrthocenter` | `\\GeoOrthocenter{H}{A}{B}{C}` hoặc `\\GeoOrthocenter{id=H, of={A,B,C}}` |", None),
    "| `\\GeoIncenterAndContacts` | `\\GeoIncenterAndContacts{I}{Ta}{Tb}{Tc}[r]{A}{B}{C}` |": (
        "| `\\GeoIncenterAndContacts` | `\\GeoIncenterAndContacts{I}{Ta}{Tb}{Tc}[r]{A}{B}{C}` hoặc `\\GeoIncenterAndContacts{id=I, of={A,B,C}, contacts={Ta,Tb,Tc}, radius=r}` |", None),
}
for old, (new, _) in rows.items():
    assert old in s, old
    s = s.replace(old, new, 1)
# the two bisector rows were wrong (vertex is the FIRST point, the optional argument is the foot D, not a vector): rewrite them
import re
def fix(name, kind, extra):
    global s
    m = re.search(r"\| `\\%s` \|.*\n" % name, s)
    assert m, name
    row = ("| `\\%s` | `\\%s{L}[D]{A}{B}{C}` hoặc `\\%s{id=L, vertex=A, between={B,C}, foot=D}` | Dựng đường phân giác %s `L` của góc `\\angle BAC` "
           "(đỉnh là điểm **đầu tiên** `A`; `D` tùy chọn là giao điểm với đường thẳng `BC`).%s |\n") % (name, name, name, kind, extra)
    s = s[:m.start()] + row + s[m.end():]
fix("GeoAngleBisector", "trong", "")
fix("GeoAngleBisectorEx", "ngoài", " Khi `AB = AC` đường này song song `BC`.")
p.write_text(s, encoding="utf-8", newline="\n")
print("done")
