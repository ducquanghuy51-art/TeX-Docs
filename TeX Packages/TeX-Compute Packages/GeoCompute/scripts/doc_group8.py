"""One-off: group 8 (measuring, reading values).  The measuring commands take keys and positional forms already; COMMANDS.md showed
one positional form each and left out \\GeoCalc, \\GeoValP, \\GeoValCheck and \\GeoValStrict.  Write all the forms."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
p = ROOT / "api" / "COMMANDS.md"
s = p.read_text(encoding="utf-8").replace("\r\n", "\n")
a = s.index("## 8. Đo Đạc")
b = s.index("\n---", a)
BS = chr(92)
new = (
    "## 8. Đo Đạc & Tính Toán Metric\n\n"
    "Ba lệnh đo (`\\GeoDistance`, `\\GeoAngle`, `\\GeoPolygonArea`, `\\GeoPolygonSignedArea`) viết được bằng key–value hoặc bằng đối số vị trí, và cho cùng một số; "
    "khóa kết quả là `id=` (`out=` và `into=` là tên khác). Các lệnh còn lại đọc hoặc in giá trị đã có.\n\n"
    "| Tên Lệnh | Cú Pháp | Ý Nghĩa / Chức Năng |\n| :--- | :--- | :--- |\n"
    "| `\\GeoDistance` | `\\GeoDistance{id=d, from=A, to=B}`; `\\GeoDistance{d}{A,B}`; `\\GeoDistance{d}{A}{B}`; `\\GeoDistance{A,B}` (chỉ in) | "
    "Khoảng cách giữa hai điểm, từ điểm tới đường thẳng hoặc mặt phẳng, hoặc giữa hai đường thẳng (kể cả chéo nhau). Khóa `from`/`to` còn viết được `points={A,B}` hoặc `between={A,B}`. |\n"
    "| `\\GeoAngle` | `\\GeoAngle{id=a, of={A,O,B}, unit=deg}`; `\\GeoAngle{a}{A,O,B}`; `\\GeoAngle{a}{A}{O}{B}`; `\\GeoAngle{A,O,B}` (chỉ in) | "
    "Góc `AOB` (đỉnh `O`, độ hoặc `unit=rad`), hoặc góc giữa hai đường thẳng `between={L,M}` (`lines=`); `directed=true` cho góc có dấu. Cạnh dài 0 cho `nan` kèm cảnh báo. |\n"
    "| `\\GeoPolygonArea` | `\\GeoPolygonArea{id=S, points={A,B,C,...}}`; `\\GeoPolygonArea{S}{A,B,C,...}`; `\\GeoPolygonArea{A,B,C,...}` (chỉ in) | "
    "Diện tích (luôn không âm) của đa giác theo tọa độ các đỉnh (công thức dây giày). |\n"
    "| `\\GeoPolygonSignedArea` | `\\GeoPolygonSignedArea{id=S, points={A,B,C,...}}`; `\\GeoPolygonSignedArea{S}{A,B,C,...}` | "
    "Diện tích có hướng: dương khi các đỉnh đi ngược chiều kim đồng hồ, âm khi ngược lại. |\n"
    "| `\\GeoVal` | `\\GeoVal{id.thuộc_tính}`; `\\GeoVal{scalar}` | Giá trị số của một thuộc tính hoặc scalar, khai triển được; thiếu thì `nan`. |\n"
    "| `\\GeoValP` | `\\GeoValP{id.thuộc_tính}` | Như `\\GeoVal` nhưng đặt trong ngoặc, dùng an toàn khi lũy thừa hoặc dấu âm (`\\GeoValP{x}^2`). |\n"
    "| `\\GeoValCheck` | `\\GeoValCheck{id.thuộc_tính}` | Kiểm tra đối tượng và thuộc tính có tồn tại (báo theo `on-error`), không in gì. |\n"
    "| `\\GeoValStrict` | `\\GeoValStrict{id.thuộc_tính}` | Như `\\GeoValCheck` rồi in giá trị; thiếu dữ liệu thì báo và cho `nan`. Không khai triển được. |\n"
    "| `\\GeoCalc` | `\\GeoCalc{biểu thức}` | Tính biểu thức l3fp (kể cả `\\GeoValP{...}` bên trong); khai triển được, tối đa khoảng 16 chữ số; `-0` thành `0`. |\n"
    "| `\\GeoNum` | `\\GeoNum{id.thuộc_tính}` hoặc `\\GeoNum{biểu thức}` | Khai triển hoàn toàn thành số, để nhúng vào lệnh vẽ TikZ (`(" + BS + "GeoNum{A.x}, " + BS + "GeoNum{A.y})`). |\n"
    "| `\\GeoGet` | `\\GeoGet{id=id.thuộc_tính, format=surd, precision=4, into=" + BS + "macro}` | Gán giá trị đã định dạng vào một macro, không in. |\n"
    "| `\\GeoPrint` | `\\GeoPrint[format=surd, precision=4]{id}`; `\\GeoPrint{id.thuộc_tính}` | In tọa độ, phương trình hoặc giá trị theo dạng toán học (`surd`, `frac`, `dec`, `raw`). |\n"
)
s = s[:a] + new + s[b:]
p.write_text(s, encoding="utf-8", newline="\n")
print("done")
