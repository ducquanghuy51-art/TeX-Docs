"""One-off: group 11 (TikZ export, labels, marks, legends).  All take [options]{list} already.  New in 2.3: a wrong number of points, a missing
object or an undefined coordinate is one warning and the point or mark is skipped (\\GeoAutoLabel, \\GeoAutoClip used to stop TeX with
"Invalid operation fp_to_decimal(nan)"; the marks drew at (0,0)).  Write the real syntax in COMMANDS.md and in the API reference."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BS = chr(92)

p = ROOT / "api" / "COMMANDS.md"
s = p.read_text(encoding="utf-8").replace("\r\n", "\n")
a = s.index("## 11. Xuất TikZ")
b = s.index("\n---", a)
new = (
    "## 11. Xuất TikZ, Tự Động Gắn Nhãn & Trình Bày Đồ Họa\n\n"
    "Mọi lệnh có tham số đều theo một quy ước: `[khóa]{danh sách đối tượng}`, trong đó danh sách là các ID cách nhau bằng dấu phẩy (không phải mỗi điểm một nhóm `{A}{B}{C}`); "
    "mỗi lần gọi bắt đầu từ giá trị mặc định. Từ 2.3, sai số lượng điểm (`\\GeoDrawLine` cần đúng 2, `\\GeoMarkRightAngle` và `\\GeoMarkAngle` đúng 3, `\\GeoMarkEqualSegments` số chẵn), "
    "đối tượng không tồn tại hoặc tọa độ không xác định (`nan`) chỉ cho một cảnh báo và điểm hoặc ký hiệu đó bị bỏ qua (trước đó ký hiệu được vẽ tại (0,0), còn `\\GeoAutoLabel` và `\\GeoAutoClip` làm TeX dừng với "
    "\"Invalid operation fp_to_decimal(nan)\").\n\n"
    "| Tên Lệnh | Cú Pháp | Ý Nghĩa / Chức Năng |\n| :--- | :--- | :--- |\n"
    "| `" + BS + "GeoExportTikZ` | `" + BS + "GeoExportTikZ[projection=ortho|isometric|cabinet|cavalier|perspective, view={θ,φ}, angle=, foreshorten=, scale=, distance=, target={x,y,z}, axes=xy-depth|x-horizontal]{P1,P2,...}` | "
    "Xuất các điểm thành `" + BS + "coordinate (ID) at (x,y);` của TikZ; điểm 3D được chiếu lên mặt phẳng theo `projection`. Tọa độ không hữu hạn được xuất thành (0,0) kèm cảnh báo; bộ kẹp biên $[-500,500]$ cm tránh lỗi tràn. |\n"
    "| `" + BS + "GeoAutoLabel` | `" + BS + "GeoAutoLabel[distance=3.5mm, style=, leader=true, leader-style=, avoid={L1,...}, avoid-circles={K1,...}]{P1,P2,...}` | "
    "Tự đặt nhãn của các điểm theo hướng tránh tâm cụm điểm và các đường, đường tròn trong `avoid`; `leader=true` thêm đường gióng. |\n"
    "| `" + BS + "GeoAutoClip` | `" + BS + "GeoAutoClip[padding..., draw=true, fit-width=, fit-height=, outlier-factor=]{P1,K1,...}` | "
    "Tính khung chữ nhật bao các điểm, đường tròn, tam giác đã cho và thiết lập `" + BS + "clip` quanh hình (xem bảng khóa `fastgeo/auto clip`); điểm không xác định bị bỏ khỏi khung. |\n"
    "| `" + BS + "GeoDrawLine` | `" + BS + "GeoDrawLine[overshoot=0.6, style=]{A,B}` | Vẽ đường thẳng qua `A`, `B`, kéo dài `overshoot` về hai phía. |\n"
    "| `" + BS + "GeoMarkRightAngle` | `" + BS + "GeoMarkRightAngle[size=0.22, style=, fill=]{A,B,C}` | Ký hiệu góc vuông tại đỉnh `B` (điểm **giữa**) của góc `ABC`. |\n"
    "| `" + BS + "GeoMarkAngle` | `" + BS + "GeoMarkAngle[radius=0.45, arcs=1, gap=, label=, eccentricity=, style=, label-style=]{B,A,C}` | Cung ký hiệu góc `BAC` (đỉnh là điểm **giữa** `A`) kèm nhãn tùy chọn. |\n"
    "| `" + BS + "GeoMarkEqualSegments` | `" + BS + "GeoMarkEqualSegments[ticks=1, size=0.12, gap=0.05, style=]{A,B,C,D}` | Gạch đánh dấu hai đoạn bằng nhau `AB`, `CD` (các điểm lấy theo từng cặp: `AB`, `CD`, ...); `ticks=2` cho gạch đôi. |\n"
    "| `" + BS + "GeoActivateLayers` | `" + BS + "GeoActivateLayers` | Bật các lớp vẽ `geo-fill`, `geo-grid`, `main`, `geo-main`, `geo-nodes` của TikZ để màu tô không đè lên nét và điểm. |\n"
    "| `" + BS + "GeoActivatePrintStyles` | `" + BS + "GeoActivatePrintStyles` | Bộ kiểu nét an toàn cho in đơn sắc/thang xám (nét liền, nét đứt, độ đậm khác nhau, không dựa vào màu). |\n"
    "| `" + BS + "GeoPrintLegend` | `" + BS + "GeoPrintLegend[format=surd, precision=4, lang=en, header=true, align={c c l}, label-obj=, label-type=, label-val=]{P1,K1,...}` | Bảng chú giải: tên, loại và dữ liệu của các đối tượng. |\n"
    "| `" + BS + "GeoLegendBox` | `" + BS + "GeoLegendBox[...]{P1,K1,...}` | Như `" + BS + "GeoPrintLegend` với cột dữ liệu rộng 0.62 bề rộng dòng (ngắt dòng, tránh `Overfull " + BS + "hbox`). |\n"
)
s = s[:a] + new + s[b:]
p.write_text(s, encoding="utf-8", newline="\n")

SYN = {
    "geoexporttikz": ("\\GeoExportTikZ[<options>]{<argument 2>}",
                      "\\GeoExportTikZ[projection=ortho|isometric|cabinet|cavalier|perspective, view={<theta>,<phi>}, angle=<a>, foreshorten=<k>, scale=<s>, distance=<d>, target={<x>,<y>,<z>}, axes=xy-depth|x-horizontal]{<P1>,<P2>,...}"),
    "geoautolabel": ("\\GeoAutoLabel[<options>]{<argument 2>}",
                     "\\GeoAutoLabel[distance=<d>, style=<tikz>, leader=true, leader-style=<tikz>, avoid={<L1>,...}, avoid-circles={<K1>,...}]{<P1>,<P2>,...}"),
    "geomarkequalsegments": ("\\GeoMarkEqualSegments[<options>]{<argument 2>}",
                             "\\GeoMarkEqualSegments[ticks=<n>, size=<s>, gap=<g>, style=<tikz>]{<A>,<B>,<C>,<D>,...}"),
    "geoprintlegend": ("\\GeoPrintLegend[<options>]{<argument 2>}",
                       "\\GeoPrintLegend[format=<format>, precision=<n>, lang=<en|vi>, header=true|false, align={<cols>}, label-obj=<text>, label-type=<text>, label-val=<text>]{<P1>,<K1>,...}"),
    "geolegendbox": ("\\GeoLegendBox[<options>]{<argument 2>}", "\\GeoLegendBox[<legend keys>]{<P1>,<K1>,...}"),
}
NOTE = ("**Điểm không hợp lệ (từ 2.3).** Sai số lượng điểm, đối tượng không tồn tại hoặc tọa độ không xác định (`nan`) chỉ cho một cảnh báo và điểm (hoặc ký hiệu) đó bị bỏ qua; "
        "trước đó ký hiệu được vẽ tại (0,0), còn `\\GeoAutoLabel` và `\\GeoAutoClip` làm TeX dừng với \"Invalid operation fp_to_decimal(nan)\". ")
NOTED = {
    "geodrawline": "Cần đúng 2 điểm. ",
    "geomarkrightangle": "Cần đúng 3 điểm. ",
    "geomarkangle": "Cần đúng 3 điểm. ",
    "geomarkequalsegments": "Cần số chẵn các điểm (từ 2); mỗi cặp được kiểm tra riêng. ",
    "geoautolabel": "Điểm không xác định không có nhãn. ",
    "geoautoclip": "Điểm không xác định bị bỏ khỏi khung. ",
}
for rel in ("docs/fastgeo-api-reference.md", "api/fastgeo-api-reference.md"):
    p = ROOT / rel
    t = p.read_text(encoding="utf-8").replace("\r\n", "\n")
    for anchor, (old, new) in SYN.items():
        a = t.index('<a id="%s"></a>' % anchor)
        b = t.index('<a id="', a + 10)
        blk = t[a:b]
        assert old in blk, anchor
        t = t[:a] + blk.replace(old, new, 1) + t[b:]
    for anchor, extra in NOTED.items():
        a = t.index('<a id="%s"></a>' % anchor)
        k = t.index("**Họ khóa:**", a)
        t = t[:k] + NOTE + extra + "\n\n" + t[k:]
    row = "| Chế độ mới |"
    nr = ("| Vẽ và nhãn | `\\GeoDrawLine`, `\\GeoMarkRightAngle`, `\\GeoMarkAngle`, `\\GeoMarkEqualSegments`, `\\GeoAutoLabel`, `\\GeoAutoClip`: sai số lượng điểm, đối tượng không tồn tại hoặc tọa độ `nan` chỉ cho một cảnh báo và bị bỏ qua "
          "(trước đó vẽ tại (0,0) hoặc làm TeX dừng) | các mục lệnh tương ứng |\n")
    assert t.count(row) == 1
    t = t.replace(row, nr + row)
    p.write_text(t, encoding="utf-8", newline="\n")
print("done")
