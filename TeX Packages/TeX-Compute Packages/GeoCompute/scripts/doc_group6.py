"""One-off: group 6 (radical axis, common tangents, power).  The commands accept keys and (for three of them) positional forms already;
COMMANDS.md showed {...}.  Write the real syntax; make id= the documented output key (out= and result= still work)."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ROWS = {
    "GeoRadicalAxis": (r"`\GeoRadicalAxis{id=L, circles={K1,K2}}` hoặc `\GeoRadicalAxis{L}{K1,K2}`, `\GeoRadicalAxis{L}{K1}{K2}`",
                       "Trục đẳng phương của hai đường tròn (tập các điểm có cùng phương tích đối với cả hai). Hai đường tròn đồng tâm: một cảnh báo và đường thẳng không xác định (`nan`)."),
    "GeoRadicalCenter": (r"`\GeoRadicalCenter{id=P, circles={K1,K2,K3}}` hoặc `\GeoRadicalCenter{P}{K1,K2,K3}`, `\GeoRadicalCenter{P}{K1}{K2}{K3}`",
                         "Tâm đẳng phương của ba đường tròn (giao của ba trục đẳng phương). Ba tâm thẳng hàng: không xác định. `result=` là tên khác của `id=`."),
    "GeoBitangents": (r"`\GeoBitangents{circle1=K1, circle2=K2, external={e1,e2}, internal={i1,i2}}` hoặc `\GeoBitangents{K1}{K2}{e1}{e2}` (dạng vị trí chỉ cho hai tiếp tuyến chung ngoài)",
                      "Các tiếp tuyến chung ngoài (`external`) và trong (`internal`) của hai đường tròn; số tiếp tuyến thực phụ thuộc vị trí tương đối, hai đường tròn đồng tâm không có."),
    "GeoPower": (r"`\GeoPower{id=p, point=P, circle=K}`",
                 "Phương tích của điểm `P` đối với đường tròn `K`: `PO^2 - r^2` (số vô hướng). `out=` và `result=` là các tên khác của `id=`."),
    "GeoTangentLength": (r"`\GeoTangentLength{id=t, point=P, circle=K}`",
                         "Độ dài tiếp tuyến kẻ từ `P` tới `K`: `sqrt(PO^2 - r^2)`; `P` nằm trong đường tròn thì không xác định (`nan`). `out=` và `result=` là các tên khác của `id=`."),
}
p = ROOT / "api" / "COMMANDS.md"
s = p.read_text(encoding="utf-8").replace("\r\n", "\n")
for name, (syn, desc) in ROWS.items():
    m = re.search(r"\| `\\%s` \|.*\n" % name, s)
    assert m, name
    s = s[:m.start()] + "| `\\%s` | %s | %s |\n" % (name, syn, desc) + s[m.end():]
s = s.replace("## 6. Hệ Trục Đẳng Phương, Tiếp Tuyến Chung & Phương Tích\n\n",
              "## 6. Hệ Trục Đẳng Phương, Tiếp Tuyến Chung & Phương Tích\n\nCả 5 lệnh nhận key–value; `\\GeoRadicalAxis`, `\\GeoRadicalCenter` và `\\GeoBitangents` còn có dạng vị trí (đối số đầu không chứa dấu `=`). "
              "Khóa kết quả thống nhất là `id=` (các tên cũ `out=`, `result=` vẫn dùng được).\n\n", 1)
p.write_text(s, encoding="utf-8", newline="\n")

API = {
    "geoRadicalCenter".lower(): (r"\GeoRadicalCenter{circles={<K1>,<K2>,<K3>}, result=<R>}", r"\GeoRadicalCenter{id=<P>, circles={<K1>,<K2>,<K3>}}"
                                 + "\n" + r"\GeoRadicalCenter{<P>}{<K1>,<K2>,<K3>}" + "\n" + r"\GeoRadicalCenter{<P>}{<K1>}{<K2>}{<K3>}"),
    "geopower": (r"\GeoPower{point=<P>, circle=<K>, out=<p>}", r"\GeoPower{id=<p>, point=<P>, circle=<K>}"),
    "geotangentlength": (r"\GeoTangentLength{point=<P>, circle=<K>, out=<t>}", r"\GeoTangentLength{id=<t>, point=<P>, circle=<K>}"),
}
for rel in ("docs/fastgeo-api-reference.md", "api/fastgeo-api-reference.md"):
    p = ROOT / rel
    s = p.read_text(encoding="utf-8").replace("\r\n", "\n")
    for anchor, (old, new) in API.items():
        a = s.index('<a id="%s"></a>' % anchor)
        b = s.index('<a id="', a + 10)
        blk = s[a:b]
        assert old in blk, anchor
        blk = blk.replace(old, new, 1)
        s = s[:a] + blk + s[b:]
    # note on the output key
    for anchor, note in (("geopower", "`id=` là khóa kết quả; `out=` và `result=` là các tên cũ vẫn dùng được."),
                         ("geotangentlength", "`id=` là khóa kết quả; `out=` và `result=` là các tên cũ vẫn dùng được."),
                         ("georadicalcenter", "`id=` là khóa kết quả; `result=` là tên cũ vẫn dùng được. Hai dạng vị trí đọc danh sách `K1,K2,K3` hoặc ba nhóm riêng.")):
        a = s.index('<a id="%s"></a>' % anchor)
        k = s.index("**Họ khóa:**", a)
        s = s[:k] + note + "\n\n" + s[k:]
    row = "| Chế độ mới |"
    new = "| Sửa lỗi nhỏ | `\\GeoRadicalAxis` của hai đường tròn đồng tâm cho đường thẳng không xác định (`nan`) thay vì đường thẳng vô nghĩa `0x+0y+c=0`; khóa kết quả của `\\GeoPower`, `\\GeoTangentLength`, `\\GeoRadicalCenter` thống nhất là `id=` | các mục lệnh tương ứng |\n"
    assert s.count(row) == 1
    s = s.replace(row, new + row)
    p.write_text(s, encoding="utf-8", newline="\n")
print("done")
