"""One-off: document the extension of group 5 (version 2.3): the transformations move lines and circles as well as points;
new \\GeoRotation and \\GeoReflection.  Updates COMMANDS.md and the API reference (docs/ and api/)."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

EXT = (
    "**Đối tượng là đường thẳng hoặc đường tròn (từ 2.3).** Ngoài `point=`, đối tượng được chuyển có thể là đường thẳng phẳng (`line=`), "
    "đường tròn phẳng (`circle=`) hoặc `object=<id>` (điểm, đường thẳng hay đường tròn, tự nhận dạng); với đường và đường tròn khóa `id=` là bắt buộc. "
    "Ảnh của đường thẳng đi qua ảnh của hai điểm của nó; ảnh của đường tròn có tâm là ảnh của tâm. %s"
    "Đối tượng trong không gian cho một cảnh báo và không có ảnh. Ảnh của điểm không đổi so với trước."
)

ENTRIES = {
    "geotranslation": (
        [r"\GeoTranslation{id=<L'>, line=<L>, vector={<dx>,<dy>}}", r"\GeoTranslation{id=<K'>, circle=<K>, vector={<dx>,<dy>}}"],
        EXT % "Bán kính đường tròn giữ nguyên. ",
    ),
    "geohomothety": (
        [r"\GeoHomothety{id=<L'>, center=<O>, line=<L>, ratio=<k>}", r"\GeoHomothety{id=<K'>, center=<O>, circle=<K>, ratio=<k>}"],
        EXT % "Bán kính đường tròn nhân với |k|. ",
    ),
    "geopointreflection": (
        [r"\GeoPointReflection{id=<L'>, line=<L>, across=<M>}", r"\GeoPointReflection{id=<K'>, circle=<K>, across=<M>}"],
        EXT % "`across` là điểm hoặc đường thẳng; bán kính giữ nguyên. Từ 2.3 lệnh còn có tên `\\GeoReflection`. ",
    ),
    "geoglidereflection": (
        [r"\GeoGlideReflection{id=<K'>, circle=<K>, across=<L>, vector={<dx>,<dy>}}"],
        EXT % "Bán kính giữ nguyên. ",
    ),
    "geoinversion": (
        [r"\GeoInversion{id=<L'>, line=<L>, circle=<K>}", r"\GeoInversion{id=<K2>, object=<K1>, circle=<K>}"],
        "**Đường thẳng và đường tròn (từ 2.3).** `circle=` là đường tròn nghịch đảo, nên đường tròn cần nghịch đảo được viết là `object=<id>` "
        "(còn đường thẳng là `line=`); `id=` là bắt buộc. Đường thẳng không qua tâm $O$ cho đường tròn đi qua $O$; đường thẳng qua $O$ cho chính nó; "
        "đường tròn đi qua $O$ cho đường thẳng vuông góc với đường nối tâm; đường tròn khác cho đường tròn. Đường tròn phẳng của phép nghịch đảo là bắt buộc.",
    ),
}

PARAM = [
    ("id", "Chuỗi ID", "ID của đường hoặc đường tròn ảnh."),
]


def new_entry(cmd, anchor, syntaxes, desc, params, example):
    out = ['<a id="%s"></a>' % anchor, "", "### `%s`" % cmd, "", "**Cú pháp**", "", "```latex"] + syntaxes + ["```", "", "**Mô tả.** " + desc, "",
           "**Họ khóa:** [`fastgeo/point`](#keys-fastgeo-point). Chỉ những khóa thuộc phép dựng đang chọn mới có ý nghĩa.", "",
           "**Tham số**", "", "| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |", "|---|---|---|---|"]
    out += ["| %d | %s | %s | %s |" % (i, a, b, c) for i, (a, b, c) in enumerate(params, 1)]
    out += ["", "**Kết quả:** point, line hoặc circle.", "", "**Ví dụ**", "", "```latex", r"\documentclass{article}", r"\usepackage{fastgeo}", r"\begin{document}"]
    out += example + [r"\end{document}", "```", ""]
    return "\n".join(out) + "\n"


ROT = new_entry(
    r"\GeoRotation", "georotation",
    [r"\GeoRotation{id=<P'>, point=<P>, center=<O>, angle=<deg>}", r"\GeoRotation{id=<K'>, circle=<K>, center=<O>, angle=<deg>}",
     r"\GeoRotation{id=<L'>, line=<L>, center=<O>, angle=<deg>}"],
    "Quay điểm, đường thẳng phẳng hoặc đường tròn phẳng một góc `angle` (độ, ngược chiều kim đồng hồ) quanh `center` (gốc tọa độ nếu bỏ khóa này). "
    "Lệnh mới ở 2.3; trước đó phải viết `\\GeoPoint{type=rotation, ...}` và chỉ quay được điểm. Dạng 3D với `axis` là của `\\GeoPoint`.",
    [("keys", "Danh sách key–value", "`id`; một trong `point`, `line`, `circle`, `object`; `center` (ID điểm, tùy chọn); `angle` (độ).")],
    [r"\GeoPoint{id=O,pos={0,0}}\GeoPoint{id=P,pos={1,1}}\GeoPoint{id=Q,pos={4,2}}\GeoPoint{id=C,pos={2,3}}",
     r"\GeoLine{id=L,through={P,Q}}\GeoCircle{id=K,center=C,radius=1.5}",
     r"\GeoRotation{id=P2,point=Q,center=O,angle=90}   % (-2, 4)",
     r"\GeoRotation{id=K2,circle=K,center=O,angle=90}  % tâm (-3, 2), bán kính 1.5",
     r"\GeoRotation{id=L2,line=L,center=O,angle=90}",
     r"\noindent \GeoPrint{P2.x}, \GeoPrint{P2.y}; \GeoPrint{K2.cx}, \GeoPrint{K2.cy}; \GeoPrint{K2.r}"],
)
REFL = new_entry(
    r"\GeoReflection", "georeflection",
    [r"\GeoReflection{id=<P'>, point=<P>, across=<L>}"],
    "Tên đồng nghĩa của `\\GeoPointReflection`, thêm ở 2.3 vì vật đối xứng không nhất thiết là điểm. Nhận cả đường thẳng và đường tròn như `\\GeoPointReflection`.",
    [("keys", "Danh sách key–value", "Như `\\GeoPointReflection`.")],
    [r"\GeoPoint{id=O,pos={0,0}}\GeoPoint{id=P,pos={1,1}}\GeoPoint{id=C,pos={2,3}}",
     r"\GeoLine{id=M,through={O,P}}\GeoCircle{id=K,center=C,radius=1.5}",
     r"\GeoReflection{id=K2,circle=K,across=M}   % tâm (3, 2)",
     r"\noindent \GeoPrint{K2.cx}, \GeoPrint{K2.cy}"],
)


def patch_api(s):
    for anchor, (syns, text) in ENTRIES.items():
        a = s.index('<a id="%s"></a>' % anchor)
        b = s.index('<a id="', a + 10)
        blk = s[a:b]
        i = blk.index("```latex\n") + len("```latex\n")
        j = blk.index("```\n", i)
        blk = blk[:j] + "\n".join(syns) + "\n" + blk[j:]
        k = blk.index("**Tham số**")
        blk = blk[:k] + text + "\n\n" + blk[k:]
        s = s[:a] + blk + s[b:]
    # new entries after GeoPointReflection (reflection) and after GeoGlideReflection
    a = s.index('<a id="geopointreflect"></a>')
    s = s[:a] + REFL + s[a:]
    a = s.index('<a id="geohomothety"></a>')
    s = s[:a] + ROT + s[a:]
    s = s.replace("[`\\GeoPointReflection`](#geopointreflection) ·", "[`\\GeoPointReflection`](#geopointreflection) · [`\\GeoReflection`](#georeflection) · [`\\GeoRotation`](#georotation) ·", 1)
    # the earlier note that only points are moved
    s = s.replace("Chỉ nghịch đảo được điểm: với `line=` hoặc đường tròn làm đối tượng, kết quả là `nan`.",
                  "Từ 2.3 nghịch đảo được cả đường thẳng và đường tròn (xem bên dưới).")
    row = "| Chế độ mới |"
    new = ("| Phép biến hình | `\\GeoTranslation`, `\\GeoHomothety`, `\\GeoPointReflection`, `\\GeoGlideReflection`, `\\GeoInversion` biến cả đường thẳng và đường tròn phẳng (`line=`, `circle=`, `object=`), "
           "không chỉ điểm; thêm `\\GeoRotation` và `\\GeoReflection` | các mục lệnh tương ứng |\n")
    assert s.count(row) == 1
    return s.replace(row, new + row)


for rel in ("docs/fastgeo-api-reference.md", "api/fastgeo-api-reference.md"):
    p = ROOT / rel
    s = p.read_text(encoding="utf-8").replace("\r\n", "\n")
    assert "geotranslation" in s and "georotation" not in s
    p.write_text(patch_api(s), encoding="utf-8", newline="\n")

# COMMANDS.md
p = ROOT / "api" / "COMMANDS.md"
s = p.read_text(encoding="utf-8").replace("\r\n", "\n")


def row(name, syn, desc):
    global s
    m = re.search(r"\| `\\%s` \|.*\n" % name, s)
    assert m, name
    s = s[:m.start()] + "| `\\%s` | %s | %s |\n" % (name, syn, desc) + s[m.end():]


row("GeoTranslation", r"`\GeoTranslation{id=P', point=P, vector={dx,dy}}`; thay `point` bằng `line=` hoặc `circle=`",
    "Tịnh tiến một điểm, đường thẳng hoặc đường tròn (phẳng) theo vectơ `(dx, dy)`.")
row("GeoPointReflection", r"`\GeoPointReflection{id=P', point=P, across=L}`; thay `point` bằng `line=` hoặc `circle=`",
    "Ảnh của điểm, đường thẳng hoặc đường tròn qua `across`: đối xứng tâm khi `across` là điểm, đối xứng trục khi là đường thẳng (điểm còn qua mặt phẳng ở 3D). Có tên khác `\\GeoReflection`.")
row("GeoHomothety", r"`\GeoHomothety{id=P', center=O, point=P, ratio=k}`; thay `point` bằng `line=` hoặc `circle=`",
    "Phép vị tự tâm `O` tỉ số `k`; bán kính đường tròn nhân với `|k|`.")
row("GeoInversion", r"`\GeoInversion{id=P', point=P, circle=K}`; cũng `line=L` hoặc `object=K1` (đường tròn cần nghịch đảo)",
    "Nghịch đảo qua đường tròn `K` (`OP * OP' = r^2`). Đường thẳng không qua tâm cho đường tròn qua tâm, đường thẳng qua tâm cho chính nó, đường tròn qua tâm cho đường thẳng, đường tròn khác cho đường tròn.")
row("GeoGlideReflection", r"`\GeoGlideReflection{id=P', point=P, across=L, vector={dx,dy}}`; cũng `line=`, `circle=`",
    "Phép đối xứng trượt: phản chiếu qua đường thẳng `L` rồi tịnh tiến theo vectơ cho trước.")
# the two new rows go after GeoPointReflection
m = re.search(r"\| `\\GeoPointReflection` \|.*\n", s)
s = s[:m.end()] + ("| `\\GeoReflection` | `\\GeoReflection{id=P', point=P, across=L}` | Tên khác của `\\GeoPointReflection` (thêm ở 2.3). |\n"
                   "| `\\GeoRotation` | `\\GeoRotation{id=P', point=P, center=O, angle=deg}`; cũng `line=`, `circle=` | Quay một điểm, đường thẳng hoặc đường tròn (phẳng) góc `deg` độ, ngược chiều kim đồng hồ, quanh `O` (gốc tọa độ nếu bỏ `center`). Lệnh mới ở 2.3. |\n") + s[m.end():]
s = s.replace("Các phép biến hình ở đây tác động lên **điểm**; ảnh của một đường thẳng qua đường thẳng dùng `\\GeoSolve{type=reflect, line=, across=}` (xem nhóm 7).",
              "Từ 2.3 các phép biến hình tác động lên **điểm, đường thẳng và đường tròn phẳng** (khóa `point=`, `line=`, `circle=` hoặc `object=`); đối tượng trong không gian chỉ là điểm.")
p.write_text(s, encoding="utf-8", newline="\n")
print("done")
