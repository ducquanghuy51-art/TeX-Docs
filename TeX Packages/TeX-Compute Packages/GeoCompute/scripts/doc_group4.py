"""One-off: group 4 of COMMANDS.md showed {...} for sixteen commands that are all key-value commands; write their real syntax.
Also make two vague syntax blocks of the API reference concrete (GeoPascalLine, GeoHarmonicPoint)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SYN = {
    "GeoSimsonLine": r"\GeoSimsonLine{id=L, point=P, in=T}",
    "GeoSteinerLine": r"\GeoSteinerLine{id=L, point=P, in=T}",
    "GeoMiquelPoint": r"\GeoMiquelPoint{id=M, of={L1,L2,L3,L4}}",
    "GeoNewtonLine": r"\GeoNewtonLine{id=L, through={A,B,C,D}}",
    "GeoDrozFarnyLine": r"\GeoDrozFarnyLine{id=L, in=T, angle=deg}",
    "GeoOrthopole": r"\GeoOrthopole{id=O, in=T, line=L}",
    "GeoLemoineAxis": r"\GeoLemoineAxis{id=L, in=T}",
    "GeoDesarguesAxis": r"\GeoDesarguesAxis{id=L, through={T1,T2}}",
    "GeoPascalLine": r"\GeoPascalLine{id=L, through={P1,...,P6}, intersections={X,Y,Z}}",
    "GeoPappusLine": r"\GeoPappusLine[id=L]{A1,A2,A3 ; B1,B2,B3}` hoặc `\GeoPappusLine{id=L, through={sáu điểm theo thứ tự lục giác}}",
    "GeoMongeLine": r"\GeoMongeLine{id=L, circles={K1,K2,K3}}",
    "GeoPolarLine": r"\GeoPolarLine{id=L, circle=K, point=P}",
    "GeoPolePoint": r"\GeoPolePoint{id=P, circle=K, line=L}",
    "GeoHarmonicPoint": r"\GeoHarmonicPoint{id=D, of={A,B}, point=C}",
    "GeoHarmonicConjugate": r"\GeoHarmonicConjugate{id=D, of={A,B}, point=C}",
    "GeoDivideSegment": r"\GeoDivideSegment{id=P, of={A,B}, ratio=r}",
}
p = ROOT / "api" / "COMMANDS.md"
s = p.read_text(encoding="utf-8").replace("\r\n", "\n")
for name, syn in SYN.items():
    old = "| `\\%s` | `\\%s{...}` |" % (name, name)
    assert old in s, name
    s = s.replace(old, "| `\\%s` | `%s` |" % (name, syn), 1)
s = s.replace("## 4. Định Lý Hình Học & Các Đường/Điểm Nổi Tiếng\n\n",
              "## 4. Định Lý Hình Học & Các Đường/Điểm Nổi Tiếng\n\nCả 16 lệnh của nhóm này đã nhận key–value (cũng như `\\GeoPoint`, `\\GeoLine`); không có dạng đối số vị trí. "
              "`\\GeoPappusLine` thêm một dạng ngắn với danh sách `A1,A2,A3 ; B1,B2,B3`.\n\n", 1)
p.write_text(s, encoding="utf-8", newline="\n")

for rel in ("docs/fastgeo-api-reference.md", "api/fastgeo-api-reference.md"):
    p = ROOT / rel
    s = p.read_text(encoding="utf-8").replace("\r\n", "\n")
    a = s.index('<a id="geopascalline"></a>')
    s = s[:a] + s[a:].replace("\\GeoPascalLine{<keys>}", "\\GeoPascalLine{id=<L>, through={<P1>,...,<P6>}, intersections={<X>,<Y>,<Z>}}", 1)
    a = s.index('<a id="geoharmonicpoint"></a>')
    s = s[:a] + s[a:].replace("\\GeoHarmonicPoint{<keys>}", "\\GeoHarmonicPoint{id=<D>, of={<A>,<B>}, point=<C>}", 1)
    p.write_text(s, encoding="utf-8", newline="\n")
print("done")
