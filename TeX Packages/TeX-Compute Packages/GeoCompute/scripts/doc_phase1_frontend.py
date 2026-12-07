"""One-off: document \\GeoIfDefined and \\GeoRequireVersion (plan PLAN-FRONTEND-01, phase 1): COMMANDS.md, API reference (docs/ and api/),
and the notes in the change table.  The manual data (tools/reference_data.py) is edited by hand."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BS = chr(92)


def entry(cmd, anchor, syntaxes, desc, params, result, notes, example):
    out = ['<a id="%s"></a>' % anchor, "", "### `%s`" % cmd, "", "**Cú pháp**", "", "```latex"] + syntaxes + ["```", "", "**Mô tả.** " + desc, ""]
    if notes:
        out += [notes, ""]
    out += ["**Tham số**", "", "| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |", "|---|---|---|---|"]
    out += ["| %d | %s | %s | %s |" % (i, a, b, c) for i, (a, b, c) in enumerate(params, 1)]
    out += ["", "**Kết quả:** " + result, "", "**Ví dụ**", "", "```latex", BS + "documentclass{article}", BS + "usepackage{fastgeo}", BS + "begin{document}"]
    out += example + [BS + "end{document}", "```", ""]
    return "\n".join(out) + "\n"


IFDEF = entry(
    BS + "GeoIfDefined", "geoifdefined",
    [BS + "GeoIfDefined{<id>}{<then>}{<else>}", BS + "GeoIfDefined{<id>.<attr>}{<then>}{<else>}"],
    "Chạy nhánh then khi đối tượng tồn tại và các số xác định nó đều hữu hạn (không phải `nan`, không vô cực); với `<id>.<attr>`, khi thuộc tính đó tồn tại và hữu hạn. "
    "Lệnh **không bao giờ cảnh báo**: đây là phép thử mà lệnh vẽ phải làm trước khi viết một số vào `" + BS + "draw`, nơi `nan` là lỗi cứng (`Unknown function nan`). "
    "Các số xác định theo loại: số `value`; đường tròn và mặt cầu `cx, cy, cz, r`; mặt phẳng `a, b, c, d`; đường thẳng 2D và tam giác `a, b, c`; đường thẳng 3D `x0, y0, z0, ux, uy, uz`; "
    "điểm `x, y, z`; đối tượng loại khác: chỉ cần tồn tại. Các tên `.d`, `.diam`, `.diameter` của đường tròn tính từ bán kính. Đối tượng con của tam giác \"lean\" chưa dựng sẽ được dựng khi hỏi.",
    [("id hoặc id.attr", "Chuỗi", "Đối tượng hoặc thuộc tính cần kiểm tra."), ("then", "Mã LaTeX", "Thực thi khi xác định."), ("else", "Mã LaTeX", "Thực thi khi không tồn tại hoặc không xác định.")],
    "branch.",
    "Thuộc tính ổn định của từng loại đối tượng (hợp đồng giữa backend và các gói giao diện): `docs/api-conventions.md`, mục \"Backend API\".",
    [BS + "GeoPoint{id=A,pos={0,0}}" + BS + "GeoPoint{id=B,pos={4,0}}",
     BS + "GeoLine{id=L1,through={A,B}}" + BS + "GeoLine{id=L2,through={A,B}}",
     BS + "GeoPoint{id=X,type=intersection,of={L1,L2}}   % hai đường trùng nhau: X không xác định",
     BS + "GeoIfDefined{A}{A defined}{A undefined}; " + BS + "GeoIfDefined{X}{X defined}{X undefined}; " + BS + "GeoIfDefined{X.x}{x defined}{x undefined}."],
)
REQV = entry(
    BS + "GeoRequireVersion", "georequireversion",
    [BS + "GeoRequireVersion{<major>[.<minor>[.<patch>]]}"],
    "Gói giao diện gọi lệnh này ngay sau `" + BS + "RequirePackage{fastgeo}`: một lỗi khi bản fastgeo đang nạp cũ hơn bản yêu cầu; im lặng nếu bằng hoặc mới hơn. "
    "Các thành phần thiếu coi là 0 (`2.3` là `2.3.0`). `" + BS + "GeoVersion` cho biết bản đang nạp.",
    [("version", "major[.minor[.patch]]", "Bản fastgeo tối thiểu.")],
    "không có (hoặc một lỗi).",
    "",
    [BS + "GeoRequireVersion{2.3}",
     "fastgeo " + BS + "GeoVersion{} is at least 2.3."],
)

# COMMANDS.md
p = ROOT / "api" / "COMMANDS.md"
s = p.read_text(encoding="utf-8").replace("\r\n", "\n")
row = "| `" + BS + "GeoIfInside` |"
i = s.index(row)
j = s.index("\n", i) + 1
s = s[:j] + ("| `" + BS + "GeoIfDefined` | `" + BS + "GeoIfDefined{id}{then}{else}` hoặc `" + BS + "GeoIfDefined{id.thuộc_tính}{then}{else}` | Đối tượng (hoặc thuộc tính) tồn tại và hữu hạn, không phải `nan`; không bao giờ cảnh báo. "
             "Dùng trước khi viết số vào `" + BS + "draw` (`nan` là lỗi cứng của TikZ). |\n") + s[j:]
row = "| `" + BS + "GeoSetSeed` |"
i = s.index(row)
j = s.index("\n", i) + 1
s = s[:j] + ("| `" + BS + "GeoRequireVersion` | `" + BS + "GeoRequireVersion{2.3}` | Gói giao diện yêu cầu phiên bản fastgeo tối thiểu; một lỗi nếu bản đang nạp cũ hơn. |\n") + s[j:]
s = s.replace("bản 2.3 có tổng cộng **122** lệnh", "bản 2.3 có tổng cộng **122** lệnh (thêm `" + BS + "GeoIfDefined` và `" + BS + "GeoRequireVersion` sau 2.3.0: 124)")
p.write_text(s, encoding="utf-8", newline="\n")

for rel in ("docs/fastgeo-api-reference.md", "api/fastgeo-api-reference.md"):
    p = ROOT / rel
    t = p.read_text(encoding="utf-8").replace("\r\n", "\n")
    a = t.index('<a id="geoassertcollinear"></a>')
    t = t[:a] + IFDEF + t[a:]
    a = t.index('<a id="geosetseed"></a>')
    t = t[:a] + REQV + t[a:]
    t = t.replace("[`" + BS + "GeoIfTangent`](#geoiftangent) ·", "[`" + BS + "GeoIfTangent`](#geoiftangent) · [`" + BS + "GeoIfDefined`](#geoifdefined) ·", 1)
    row = "| Chế độ mới |"
    assert t.count(row) == 1
    t = t.replace(row, ("| Gói giao diện | `" + BS + "GeoIfDefined{id}{then}{else}` (phép thử \"xác định\", không cảnh báo) và `" + BS + "GeoRequireVersion{2.3}` (kiểm bản) dành cho các gói vẽ dùng backend fastgeo; "
                        "hợp đồng ở `docs/api-conventions.md` | các mục lệnh tương ứng |\n") + row)
    p.write_text(t, encoding="utf-8", newline="\n")
print("done")
