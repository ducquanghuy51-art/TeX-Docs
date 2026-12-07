"""One-off: document \\GeoSetupPush / \\GeoSetupPop and the package fastgeo-draw (plan PLAN-FRONTEND-01, phase 2)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BS = chr(92)


def sub(path, pairs):
    t = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    for old, new in pairs:
        assert t.count(old) == 1, (path.name, old[:70])
        t = t.replace(old, new)
    path.write_text(t, encoding="utf-8", newline="\n")


# ---- API reference: two entries after \GeoSetup
ENTRY = (
    '<a id="geosetuppush"></a>\n\n### `' + BS + 'GeoSetupPush` và `' + BS + 'GeoSetupPop`\n\n**Cú pháp**\n\n```latex\n' + BS + 'GeoSetupPush\n' + BS + 'GeoSetupPop\n```\n\n'
    "**Mô tả.** `" + BS + "GeoSetupPush` lưu các giá trị mà `" + BS + "GeoSetup` đặt (`on-error`, `overwrite`, `legacy-zero`, `tol`, `assert-legacy`, `snap-zero`, `surd-search`, `triangle-objects`; `compat` là tổ hợp của chúng), "
    "`" + BS + "GeoSetupPop` khôi phục bộ giá trị đã lưu gần nhất. Các cặp lồng nhau được; `" + BS + "GeoSetupPop` khi chưa có gì được lưu thì không làm gì. Hạt giống ngẫu nhiên và khóa `prefix` không được lưu.\n\n"
    "`" + BS + "GeoSetup` có hiệu lực toàn cục kể cả đặt trong nhóm TeX; đây là cách cho một hình cấu hình riêng. Môi trường `geofigure` của `fastgeo-draw.sty` dùng cặp lệnh này.\n\n"
    "**Tham số**\n\n| Đối số | Tên | Kiểu dữ liệu | Ý nghĩa |\n|---|---|---|---|\n| — | — | Không có | Hai lệnh không nhận đối số. |\n\n**Kết quả:** không có.\n\n**Ví dụ**\n\n```latex\n"
    + BS + "documentclass{article}\n" + BS + "usepackage{fastgeo}\n" + BS + "begin{document}\n"
    + BS + "GeoPoint{id=A,pos={0,0}}" + BS + "GeoPoint{id=B,pos={1,1}}" + BS + "GeoPoint{id=C,pos={2,2.00000002}}\n"
    + BS + "GeoIfCollinear{A,B,C}{collinear}{not collinear}; " + BS + "GeoSetupPush " + BS + "GeoSetup{tol=1e-3}" + BS + "GeoIfCollinear{A,B,C}{collinear}{not collinear}; " + BS + "GeoSetupPop " + BS + "GeoIfCollinear{A,B,C}{collinear}{not collinear}.\n"
    + BS + "end{document}\n```\n\n"
)
for rel in ("docs/fastgeo-api-reference.md", "api/fastgeo-api-reference.md"):
    p = ROOT / rel
    t = p.read_text(encoding="utf-8").replace("\r\n", "\n")
    a = t.index('<a id="geosetseed"></a>')
    t = t[:a] + ENTRY + t[a:]
    row = "| Chế độ mới |"
    assert t.count(row) == 1
    t = t.replace(row, ("| Cấu hình theo hình | `" + BS + "GeoSetupPush` / `" + BS + "GeoSetupPop` lưu và khôi phục các giá trị của `" + BS + "GeoSetup` (vốn toàn cục kể cả trong nhóm TeX) | [`" + BS + "GeoSetupPush`](#geosetuppush) |\n") + row)
    p.write_text(t, encoding="utf-8", newline="\n")

# ---- COMMANDS.md
p = ROOT / "api" / "COMMANDS.md"
t = p.read_text(encoding="utf-8").replace("\r\n", "\n")
row = "| `" + BS + "GeoSetSeed` |"
i = t.index(row)
t = t[:i] + ("| `" + BS + "GeoSetupPush`, `" + BS + "GeoSetupPop` | `" + BS + "GeoSetupPush` ... `" + BS + "GeoSetupPop` | Lưu và khôi phục các giá trị của `" + BS + "GeoSetup` (vốn toàn cục kể cả trong nhóm TeX); các cặp lồng nhau được. |\n") + t[i:]
t = t.rstrip("\n") + "\n\n" + (
    "## 14. Gói Vẽ Chung `fastgeo-draw.sty` (Sau 2.3.0, Phiên Bản 0.1.0)\n\n"
    "Gói riêng (`" + BS + "usepackage{fastgeo-draw}`, nạp cả `fastgeo` và `tikz`); chi tiết, ví dụ và kiểm thử: `docs/fastgeo-draw-reference.md`. Chỉ dùng API công khai của fastgeo; chưa có theme (Pha 3 của kế hoạch).\n\n"
    "| Tên | Cú pháp | Ý nghĩa |\n| :--- | :--- | :--- |\n"
    "| `geofigure` *(môi trường)* | `" + BS + "begin{geofigure}[tùy chọn tikzpicture] ... " + BS + "end{geofigure}` | `tikzpicture` có phạm vi đối tượng riêng (`" + BS + "GeoScopeBegin/End`) và cấu hình `" + BS + "GeoSetup` riêng (`" + BS + "GeoSetupPush/Pop`). |\n"
    "| `" + BS + "GeoDrawPoint` | `" + BS + "GeoDrawPoint[size=1.4pt]{A,B,...}` | Chấm tròn tại mỗi điểm. |\n"
    "| `" + BS + "GeoDrawSegment` | `" + BS + "GeoDrawSegment[extend=d]{A,B}` | Đoạn `AB`, kéo dài thêm `d` ở hai đầu. |\n"
    "| `" + BS + "GeoDrawStraight` | `" + BS + "GeoDrawStraight[length=d]{L}` | Đường thẳng `L` (đối tượng) dưới dạng đoạn dài `d` mỗi bên điểm gốc. |\n"
    "| `" + BS + "GeoDrawCircle` | `" + BS + "GeoDrawCircle{K1,K2,...}` | Đường tròn phẳng. |\n"
    "| `" + BS + "GeoDrawArc` | `" + BS + "GeoDrawArc{Ar1,...}` | Cung phẳng. |\n"
    "| `" + BS + "GeoDrawPolygon` | `" + BS + "GeoDrawPolygon{A,B,C,...}` | Đa giác khép kín (từ 3 điểm). |\n"
    "| `" + BS + "GeoDrawLabel` | `" + BS + "GeoDrawLabel[pos=below, text=...]{A,B,...}` | Tên điểm là một `node`. |\n\n"
    "Tùy chọn không phải khóa của lệnh là tùy chọn TikZ. Đối tượng không tồn tại, không xác định (`nan`) hoặc sai loại: **một cảnh báo** và bị bỏ qua; sai số lượng: một cảnh báo, không vẽ gì; không bao giờ là lỗi.\n"
)
p.write_text(t, encoding="utf-8", newline="\n")

# ---- api-conventions rule 7 and the draw package
sub(ROOT / "api" / "api-conventions.md", [(
    "the next one. A front end that changes them for one figure must restore them itself.",
    "the next one. A front end that changes them for one figure brackets the figure with `\\GeoSetupPush` and `\\GeoSetupPop` (they save and restore\n   the values; `geofigure` of `fastgeo-draw.sty` does it).")])

# ---- qa README
p = ROOT / "qa" / "README.md"
t = p.read_text(encoding="utf-8")
t = t.rstrip("\n") + "\n| Lớp vẽ chung | `python qa/test_draw.py [--engine xelatex]` và `python qa/qa.py run -k draw/` | `fastgeo-draw.sty`: nạp, `geofigure`, 26 ca lệnh vẽ (đếm đường vẽ qua SVG, cảnh báo, nhãn) |\n"
p.write_text(t, encoding="utf-8", newline="\n")

# ---- CHANGELOG
sub(ROOT / "CHANGELOG.md", [("- Backend for style packages (plan `plans/01_..._ke-hoach-frontend-styles.md`, phase 1):",
    "- `fastgeo-draw.sty` 0.1.0 (plan `plans/01_..._ke-hoach-frontend-styles.md`, phase 2; a separate package, written by hand, uses only the public API): environment `geofigure` (a `tikzpicture` with its own object scope and\n"
    "  its own `\\GeoSetup` values), and the commands `\\GeoDrawPoint`, `\\GeoDrawSegment`, `\\GeoDrawStraight` (a line *object*, which `\\GeoDrawLine{L}` cannot draw), `\\GeoDrawCircle`, `\\GeoDrawArc`, `\\GeoDrawPolygon`,\n"
    "  `\\GeoDrawLabel`; an object that is missing, undefined (nan) or of the wrong kind is one warning and is skipped, never an error. New in the backend: `\\GeoSetupPush` / `\\GeoSetupPop` (save and restore the\n"
    "  `\\GeoSetup` values, which are global even inside a TeX group). Tests: `qa/test_draw.py` (26 cases, path count through SVG), `tests/draw/d00*`, `d01_geofigure`, `c20_setup_push`. `docs/fastgeo-draw-reference.md`.\n"
    "  `build.lua` ships both files. `qa/qa.py` counts `Package fastgeo-draw Warning` too.\n"
    "- Backend for style packages (plan `plans/01_..._ke-hoach-frontend-styles.md`, phase 1):")])
print("done")
