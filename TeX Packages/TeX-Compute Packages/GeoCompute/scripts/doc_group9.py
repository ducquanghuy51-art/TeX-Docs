"""One-off: group 9 (\\GeoAssert..., \\GeoIf...).  The predicates now examine every object and check the count (like the assertions);
\\GeoIfInside takes the list form {P,A,B,C} too.  COMMANDS.md showed the stale form {A}{B}{C}{true}{false}.  Update the docs."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BS = chr(92)

COUNT = {
    "ifcollinear": "Từ 3 điểm trở lên: ba điểm đầu được kiểm tra cùng nhau, rồi mỗi điểm còn lại cùng hai điểm đầu; tất cả phải thẳng hàng. Ít hơn 3 điểm: một cảnh báo và nhánh else.",
    "ifconcyclic": "Từ 4 điểm trở lên: bốn điểm đầu được kiểm tra cùng nhau, rồi mỗi điểm còn lại cùng ba điểm đầu; tất cả phải cùng nằm trên một đường tròn. Ít hơn 4 điểm: một cảnh báo và nhánh else.",
    "ifconcurrent": "Từ 3 đường trở lên: mỗi đường còn lại được kiểm tra cùng hai đường đầu. Ít hơn 3 đường: một cảnh báo và nhánh else.",
    "ifparallel": "Đúng hai đường; số khác là một cảnh báo và nhánh else.",
    "ifperpendicular": "Đúng hai đường; số khác là một cảnh báo và nhánh else.",
    "iftangent": "Đúng hai đối tượng (đường và đường tròn, hoặc hai đường tròn); số khác là một cảnh báo và nhánh else.",
}
HEAD = ("**Số đối tượng (từ 2.3).** Giống các lệnh `\\GeoAssert...`, mọi đối tượng trong danh sách đều được kiểm tra và số đối tượng được kiểm tra "
        "(trước 2.3 chỉ đọc 3, 4, 3 đối tượng đầu và bỏ qua phần còn lại, nên `\\GeoIfCollinear{A,B,C,D}` vẫn đúng khi D lệch). ")
TAIL = " `\\GeoSetup{compat=2.2}` (hoặc `assert-legacy=true`) quay về cách đọc cũ: đối tượng thừa bị bỏ qua, kèm một cảnh báo."

for rel in ("docs/fastgeo-api-reference.md", "api/fastgeo-api-reference.md"):
    p = ROOT / rel
    s = p.read_text(encoding="utf-8").replace("\r\n", "\n")
    for name, text in COUNT.items():
        a = s.index('<a id="geo%s"></a>' % name)
        k = s.index("**Họ khóa:**", a)
        s = s[:k] + HEAD + text + TAIL + "\n\n" + s[k:]
    a = s.index('<a id="geoifinside"></a>')
    b = s.index('<a id="', a + 10)
    blk = s[a:b]
    blk = blk.replace(r"\GeoIfInside[tol=<t>, strict=true|false]{P}{A,B,C}{<then>}{<else>}",
                      "\\GeoIfInside[tol=<t>, strict=true|false]{P,A,B,C}{<then>}{<else>}\n\\GeoIfInside[tol=<t>, strict=true|false]{P}{A,B,C}{<then>}{<else>}", 1)
    blk = blk.replace("**Họ khóa:**",
                      "Dạng danh sách `{P,A,B,C}` giống `\\GeoAssertInside` và các phép thử khác; dạng `{P}{A,B,C}` (đối số đầu là một đối tượng) vẫn dùng được.\n\n**Họ khóa:**", 1)
    s = s[:a] + blk + s[b:]
    row = "| Chế độ mới |"
    nr = ("| Phép thử `\\GeoIf...` | `\\GeoIfCollinear`, `\\GeoIfConcyclic`, `\\GeoIfConcurrent`, `\\GeoIfParallel`, `\\GeoIfPerpendicular`, `\\GeoIfTangent` kiểm tra mọi đối tượng và số đối tượng như `\\GeoAssert...` "
          "(trước đây bỏ qua đối tượng thừa); `\\GeoIfInside{P,A,B,C}` | các mục lệnh tương ứng |\n")
    assert s.count(row) == 1
    s = s.replace(row, nr + row)
    p.write_text(s, encoding="utf-8", newline="\n")

# COMMANDS.md
p = ROOT / "api" / "COMMANDS.md"
s = p.read_text(encoding="utf-8").replace("\r\n", "\n")
a = s.index("## 9. Bộ Khẳng Định")
b = s.index("## 10.", a)
new = (
    "## 9. Bộ Khẳng Định & Kiểm Chứng Hình Học (Assertions & Predicates)\n\n"
    "Hai họ lệnh cùng một quy ước: `[tùy chọn]{danh sách đối tượng}`; `\\GeoIf...` thêm hai nhóm `{then}{else}` ở cuối. Mọi đối tượng trong danh sách đều được kiểm tra "
    "(từ 2.3; trước đó chỉ đọc 3, 4 hoặc 3 đối tượng đầu), số đối tượng sai là một cảnh báo (FAIL với `\\GeoAssert`, nhánh else với `\\GeoIf`); `\\GeoSetup{compat=2.2}` quay về cách đọc cũ. "
    "Dạng cũ `\\GeoIfCollinear{A}{B}{C}{then}{else}` (mỗi điểm một nhóm) **không** còn được hỗ trợ.\n\n"
    "### A. Bộ Kiểm Chứng Tương Đối (Assertion Engine - Hỗ Trợ Xuất Sai Số & Trạng Thái)\n\n"
    "Tùy chọn chung: `tol=` (mặc định 1e-7, sai số tương đối), `status-out=<tên>` (PASS/FAIL), `error-out=<tên>` (sai số), `print=true|false`. "
    "Đối tượng cũng viết được bằng khóa `objects={...}` (hoặc `points=`, `lines=`, `circles=`, `point1=`, `line1=`...).\n\n"
    "| Tên Lệnh | Cú Pháp | Ý Nghĩa / Chức Năng |\n| :--- | :--- | :--- |\n"
    "| `\\GeoAssertCollinear` | `\\GeoAssertCollinear[opts]{A,B,C,...}` | Các điểm thẳng hàng (từ 3 điểm). |\n"
    "| `\\GeoAssertConcyclic` | `\\GeoAssertConcyclic[opts]{A,B,C,D,...}` | Các điểm đồng viên (từ 4 điểm). |\n"
    "| `\\GeoAssertConcurrent` | `\\GeoAssertConcurrent[opts]{L1,L2,L3,...}` | Các đường thẳng đồng quy (từ 3 đường). |\n"
    "| `\\GeoAssertOrthogonal` | `\\GeoAssertOrthogonal[opts]{L1,L2}` | Hai đường thẳng vuông góc (đúng 2 đối tượng). |\n"
    "| `\\GeoAssertTangent` | `\\GeoAssertTangent[opts]{L,K}` | Đường thẳng tiếp xúc đường tròn, hoặc hai đường tròn tiếp xúc (đúng 2 đối tượng). |\n"
    "| `\\GeoAssertParallel`, `Midpoint`, `EqualDistances`, `Bisector`, `Supplementary`, `Power`, `EqualPower`, `Between`, `Inside` | xem mục 13.1 | Chín phép khẳng định thêm ở 2.3. |\n\n"
    "### B. Bộ Rẽ Nhánh Điều Kiện Nhị Phân (Branching Predicates)\n\n"
    "Tùy chọn: `tol=` (mặc định lấy từ `\\GeoSetup{tol=}`, ban đầu 1e-9, so góc); `\\GeoIfInside` thêm `strict=`. Dữ liệu không xác định cho nhánh else và một cảnh báo.\n\n"
    "| Tên Lệnh | Cú Pháp | Ý Nghĩa / Chức Năng |\n| :--- | :--- | :--- |\n"
    "| `\\GeoIfCollinear` | `\\GeoIfCollinear[opts]{A,B,C,...}{then}{else}` | Các điểm thẳng hàng (từ 3 điểm). |\n"
    "| `\\GeoIfConcyclic` | `\\GeoIfConcyclic[opts]{A,B,C,D,...}{then}{else}` | Các điểm đồng viên (từ 4 điểm). |\n"
    "| `\\GeoIfConcurrent` | `\\GeoIfConcurrent[opts]{L1,L2,L3,...}{then}{else}` | Các đường thẳng đồng quy (từ 3 đường). |\n"
    "| `\\GeoIfParallel` | `\\GeoIfParallel[opts]{L1,L2}{then}{else}` | Hai đường thẳng song song (hoặc trùng nhau). |\n"
    "| `\\GeoIfPerpendicular` | `\\GeoIfPerpendicular[opts]{L1,L2}{then}{else}` | Hai đường thẳng vuông góc. |\n"
    "| `\\GeoIfTangent` | `\\GeoIfTangent[opts]{Obj1,Obj2}{then}{else}` | Tiếp xúc đường - tròn hoặc tròn - tròn. |\n"
    "| `\\GeoIfInside` | `\\GeoIfInside[opts]{P,A,B,C}{then}{else}` (hoặc `{P}{A,B,C}`) | Điểm `P` nằm trong (hoặc trên biên) tam giác `ABC`. |\n\n"
    "---\n\n"
)
s = s[:a] + new + s[b:]
p.write_text(s, encoding="utf-8", newline="\n")
print("done")
