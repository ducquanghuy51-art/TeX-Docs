"""One-off: group 5 (transformations). All nine commands are key-value already. COMMANDS.md showed {...} and claimed that the
commands transform points, lines and circles; they transform POINTS (\\GeoInversion given a line= gives nan).  Write the real
syntax and scope.  Also make GeoInversion's documented syntax use id= (result= and point-out= are accepted synonyms) and
make GeoHomotheticCenter concrete."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ROWS = {
    "GeoTranslation": (r"\GeoTranslation{id=P', point=P, vector={dx,dy}}",
                       "Tịnh tiến điểm `P` theo vectơ `(dx, dy)`; kết quả là điểm `P'`. (Chỉ điểm; để tịnh tiến một đường, tịnh tiến hai điểm của nó.)"),
    "GeoPointReflection": (r"\GeoPointReflection{id=P', point=P, across=L}",
                           "Ảnh của điểm `P` qua `across`: đối xứng tâm khi `across` là điểm, đối xứng trục khi là đường thẳng, đối xứng mặt khi là mặt phẳng. Dạng vị trí: `\\GeoPointReflect{P'}{P}{L}`."),
    "GeoHomothety": (r"\GeoHomothety{id=P', center=O, point=P, ratio=k}",
                     "Phép vị tự tâm `O` tỉ số `k` biến điểm `P` thành `P'`."),
    "GeoHomothetyCenter": (r"\GeoHomothetyCenter{id=X, of={K1,K2}, branch=external|internal}",
                           "Tâm vị tự (ngoài hoặc trong, mặc định ngoài) của hai đường tròn."),
    "GeoHomotheticCenter": (r"\GeoHomotheticCenter{id=X, of={K1,K2}, branch=external|internal}",
                            "Bí danh đồng nghĩa với `\\GeoHomothetyCenter`."),
    "GeoInversion": (r"\GeoInversion{id=P', point=P, circle=K}",
                     "Nghịch đảo điểm `P` qua đường tròn `K`: `OP * OP' = r^2`, `P'` nằm trên tia `OP`. Chỉ nghịch đảo **điểm** (đường thẳng và đường tròn chưa được hỗ trợ; "
                     "`result=` và `point-out=` là các tên khác của `id=`)."),
    "GeoGlideReflection": (r"\GeoGlideReflection{id=P', point=P, across=L, vector={dx,dy}}",
                           "Phép đối xứng trượt: phản chiếu điểm `P` qua đường thẳng `L` rồi tịnh tiến theo vectơ cho trước."),
    "GeoSpiralCenter": (r"\GeoSpiralCenter{id=S, segment1={A,B}, segment2={C,D}}",
                        "Tâm của phép đồng dạng xoắn (quay kèm vị tự) biến đoạn `AB` thành đoạn `CD` (`A` thành `C`, `B` thành `D`)."),
    "GeoSimilarityCenter": (r"\GeoSimilarityCenter{id=S, segment1={A,B}, segment2={C,D}}",
                            "Bí danh đồng nghĩa với `\\GeoSpiralCenter`."),
}
p = ROOT / "api" / "COMMANDS.md"
s = p.read_text(encoding="utf-8").replace("\r\n", "\n")
for name, (syn, desc) in ROWS.items():
    m = re.search(r"\| `\\%s` \| `\\%s\{\.\.\.\}` \|.*\n" % (name, name), s)
    assert m, name
    s = s[:m.start()] + "| `\\%s` | `%s` | %s |\n" % (name, syn, desc) + s[m.end():]
s = s.replace("## 5. Phép Biến Hình Hình Học\n\n",
              "## 5. Phép Biến Hình Hình Học\n\nCả 9 lệnh đã nhận key–value, không có dạng đối số vị trí (ngoại lệ duy nhất là `\\GeoPointReflect` ở nhóm 3). "
              "Các phép biến hình ở đây tác động lên **điểm**; ảnh của một đường thẳng qua đường thẳng dùng `\\GeoSolve{type=reflect, line=, across=}` (xem nhóm 7).\n\n", 1)
p.write_text(s, encoding="utf-8", newline="\n")

for rel in ("docs/fastgeo-api-reference.md", "api/fastgeo-api-reference.md"):
    p = ROOT / rel
    s = p.read_text(encoding="utf-8").replace("\r\n", "\n")
    for old, new in (("\\GeoInversion{point=<P>, circle=<K>, result=<P'>}", "\\GeoInversion{id=<P'>, point=<P>, circle=<K>}"),
                     ("\\GeoHomotheticCenter{<keys>}", "\\GeoHomotheticCenter{id=<X>, of={<K1>,<K2>}, branch=external|internal}")):
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    old = "\\GeoInversion{point=P,circle=K1,result=Iv}"
    assert old in s
    s = s.replace(old, "\\GeoInversion{id=Iv,point=P,circle=K1}")
    a = s.index('<a id="geoinversion"></a>')
    m = re.compile(r"\*\*Mô tả\.\*\* .*\n").search(s, a)
    s = s[:m.end()] + "\n`result=` và `point-out=` là các tên khác của `id=`. Chỉ nghịch đảo được điểm: với `line=` hoặc đường tròn làm đối tượng, kết quả là `nan`.\n" + s[m.end():]
    p.write_text(s, encoding="utf-8", newline="\n")
print("done")
