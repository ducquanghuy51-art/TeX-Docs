"""One-off: group 7 (\\GeoSolve).  id= is now the main-result key of every solver (it was point-out); document that, and replace the
short table of COMMANDS.md (6 of about 65 types) by the full list, generated from the type table of the API reference."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

MEANING = {
    "random-points": "Sinh điểm ngẫu nhiên (`count`, `seed`, `prefix`, miền `range-x`...).",
    "inversion": "Nghịch đảo một điểm qua đường tròn (xem `\\GeoInversion`).",
    "spiral": "Phép đồng dạng xoắn (quay và vị tự) một điểm.",
    "spiral-center": "Tâm phép đồng dạng xoắn biến đoạn này thành đoạn kia.",
    "line-plane-intersect": "Giao của đường thẳng và mặt phẳng (3D).",
    "line-line-intersect": "Giao của hai đường thẳng (2D, hoặc 3D khi cắt nhau).",
    "plane-plane-intersect": "Giao tuyến của hai mặt phẳng.",
    "skew-lines": "Khoảng cách, chân và đường vuông góc chung của hai đường chéo nhau.",
    "plane-sphere-intersect": "Đường tròn giao của mặt phẳng và mặt cầu (tâm, bán kính).",
    "project": "Hình chiếu của một điểm lên đường thẳng hoặc mặt phẳng.",
    "reflect": "Điểm đối xứng của một điểm (hoặc ảnh của đường thẳng, khi có `line=`) qua điểm, đường hoặc mặt phẳng.",
    "tangent-points": "Hai tiếp điểm và hai tiếp tuyến kẻ từ một điểm tới đường tròn.",
    "arc-midpoint": "Điểm chính giữa của một cung.",
    "segment-segment-intersect": "Giao của hai đoạn (hoặc tia, đường thẳng) theo `domain`.",
    "segment-circle-intersect": "Giao của đoạn (hoặc tia) và đường tròn.",
    "parallel-tangents": "Hai tiếp tuyến của đường tròn song song với một đường cho trước.",
    "isogonal-line": "Đường đẳng giác của một đường qua đỉnh của tam giác.",
    "angle-copy": "Quay một điểm quanh đỉnh theo góc có dấu cho trước.",
    "line-bisector": "Phân giác của hai đường thẳng.",
    "distance": "Khoảng cách giữa hai đối tượng.",
    "angle": "Góc (độ) và cos, sin của nó.",
    "tetrahedron-volume": "Thể tích tứ diện.",
    "triangle-area": "Diện tích tam giác.",
    "line-conic-intersect": "Giao của đường thẳng và conic.",
    "area": "Diện tích đa giác hoặc hình tròn.",
    "perimeter": "Chu vi.",
    "perspective-triangles": "Tâm và trục phối cảnh của hai tam giác.",
    "isogonal-conjugate": "Liên hợp đẳng giác của một điểm.",
    "isotomic-conjugate": "Liên hợp đẳng trọng của một điểm.",
    "cyclocevian-conjugate": "Liên hợp cyclocevian của một điểm.",
    "simson-line": "Đường Simson của một điểm trên đường tròn ngoại tiếp.",
    "steiner-line": "Đường Steiner của một điểm trên đường tròn ngoại tiếp.",
    "trilinear-polar": "Đường cực tam tuyến của một điểm.",
    "orthic-axis": "Trục trực tâm của tam giác.",
    "mixtilinear-circle": "Đường tròn mixtilinear nội tiếp tại một đỉnh.",
    "polar-line": "Đường đối cực của một điểm đối với đường tròn.",
    "pole-point": "Cực của một đường thẳng đối với đường tròn.",
    "polar-triangle": "Tam giác đối cực.",
    "secant": "Cát tuyến qua một điểm theo góc hoặc độ dài dây.",
    "chord-of-contact": "Dây tiếp xúc (nối hai tiếp điểm) kẻ từ một điểm.",
    "common-tangent": "Tiếp tuyến chung của hai đường tròn.",
    "chord-of-length": "Dây có độ dài cho trước qua một điểm.",
    "butterfly-chord": "Dây cánh bướm.",
    "apollonius-circle": "Đường tròn Apollonius của tam giác tại một đỉnh.",
    "isodynamic1": "Điểm đẳng động thứ nhất.",
    "isodynamic2": "Điểm đẳng động thứ hai.",
    "circle-tangent-ppl": "Đường tròn qua hai điểm và tiếp xúc một đường thẳng.",
    "circle-tangent-pll": "Đường tròn qua một điểm và tiếp xúc hai đường thẳng.",
    "circle-tangent-ppc": "Đường tròn qua hai điểm và tiếp xúc một đường tròn.",
    "circle-tangent-llr": "Đường tròn bán kính cho trước tiếp xúc hai đường thẳng.",
    "circle-tangent-ccc": "Đường tròn tiếp xúc ba đường tròn (Apollonius, Soddy).",
    "polygon-area": "Diện tích đa giác (có hoặc không dấu).",
    "power": "Phương tích của điểm đối với đường tròn.",
    "tangent-length": "Độ dài tiếp tuyến từ điểm tới đường tròn.",
    "radical-center": "Tâm đẳng phương của ba đường tròn.",
    "barycentric-coords": "Tọa độ trọng tâm của một điểm.",
    "barycentric": "Tọa độ trọng tâm của một điểm (tên khác).",
    "line-circle-intersect": "Giao của đường thẳng và đường tròn.",
    "line-circle-other-intersect": "Giao điểm thứ hai của đường thẳng và đường tròn, khác `other-than`.",
    "circle-circle-intersect": "Giao của hai đường tròn.",
    "circle-circle-other-intersect": "Giao điểm thứ hai của hai đường tròn, khác `other-than`.",
    "common-perpendicular": "Đường vuông góc chung của hai đường chéo nhau.",
}

api = (ROOT / "api" / "fastgeo-api-reference.md").read_text(encoding="utf-8")
a = api.index("### `solve`: giá trị `type`")
b = api.index("### `triangle`: giá trị `type`")
types = []
for line in api[a:b].splitlines():
    m = re.match(r"\| `([a-z0-9-]+)` \| (.*) \|$", line)
    if m and m.group(1) != "type":
        types.append((m.group(1), m.group(2)))
missing = [t for t, _ in types if t not in MEANING]
assert not missing, missing

# COMMANDS.md
p = ROOT / "api" / "COMMANDS.md"
s = p.read_text(encoding="utf-8").replace("\r\n", "\n")
a = s.index("## 7. Bộ Giải")
b = s.index("\n---", a)
head = (
    "## 7. Bộ Giải Hình Học Đa Năng `\\GeoSolve`\n\n"
    "`\\GeoSolve{type=<loại>, ...}` là động cơ giải trung tâm; mọi chế độ đều dùng key–value (không có dạng vị trí). Khóa kết quả thống nhất là `id=`: tên của kết quả chính, "
    "dù đó là điểm, đường thẳng, đường tròn hay số (từ 2.3; trước đó `id=` chỉ có nghĩa với kết quả là điểm). Các khóa kết quả riêng (`point-out`, `line-out`, `circle-out`, `out`, "
    "`points-out`...) vẫn dùng được và được ưu tiên hơn `id=`; các lệnh có nhiều kết quả (ví dụ `secant`, `tangent-points`) dùng `id=` cho điểm đầu. `result=` là tên khác của `id=` cho mọi loại.\n\n"
    "Bảng dưới liệt kê **mọi** giá trị `type` (được sinh từ bảng khóa của tài liệu API) với các khóa mà chế độ đó đọc.\n\n"
    "| `type` | Ý nghĩa | Khóa liên quan |\n| :--- | :--- | :--- |\n"
)
rows = "".join("| `%s` | %s | %s |\n" % (t, MEANING[t], k) for t, k in types)
rest = (
    "\nBộ lọc nghiệm ngữ nghĩa cho các chế độ giao điểm: `filter = near-point / far-point / on-segment` (cùng `ref-point`, `segment`).\n"
)
s = s[:a] + head + rows + rest + s[b:]
p.write_text(s, encoding="utf-8", newline="\n")

# API reference
for rel in ("docs/fastgeo-api-reference.md", "api/fastgeo-api-reference.md"):
    p = ROOT / rel
    t = p.read_text(encoding="utf-8").replace("\r\n", "\n")
    old = "| `id` | Chuỗi / token list | Đồng nghĩa `point-out` trong cùng họ khóa. |"
    new = ("| `id` | Chuỗi / token list | Tên của kết quả chính, dù là điểm, đường thẳng, đường tròn hay số (từ 2.3; trước đó chỉ là đồng nghĩa của `point-out`, nên với kết quả "
           "không phải điểm lệnh âm thầm không làm gì). Khóa riêng `point-out`/`line-out`/`circle-out`/`out` nếu có thì được ưu tiên; lệnh nhiều kết quả dùng `id` cho điểm đầu. |")
    assert old in t
    t = t.replace(old, new)
    row = "| Chế độ mới |"
    nr = "| `\\GeoSolve` | `id=` là khóa kết quả chung cho mọi `type` (số, điểm, đường thẳng, đường tròn); trước đây chỉ áp dụng cho kết quả là điểm | [`fastgeo/solve`](#keys-fastgeo-solve) |\n"
    assert t.count(row) == 1
    t = t.replace(row, nr + row)
    p.write_text(t, encoding="utf-8", newline="\n")
print("done", len(types), "types")
