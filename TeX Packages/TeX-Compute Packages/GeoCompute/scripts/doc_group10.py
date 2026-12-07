"""One-off: group 10 (\\GeoSweep, \\GeoOptimize, \\GeoLocusPlot).  The three take keys already; the defaults are now restored at every
call and steps= / step= are understood by all three.  Update COMMANDS.md and the API reference."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BS = chr(92)

p = ROOT / "api" / "COMMANDS.md"
s = p.read_text(encoding="utf-8").replace("\r\n", "\n")
a = s.index("## 10. Quét Quỹ Tích")
b = s.index("\n---", a)
new = (
    "## 10. Quét Quỹ Tích & Tối Ưu Hóa Cực Trị\n\n"
    "Cả ba lệnh có dạng `{khóa}{mã}` (`\\GeoLocusPlot` thêm `[tùy chọn TikZ]` ở đầu): mã được chạy lại với mỗi giá trị của tham số `var` (một macro như `\\t`) từ `from` đến `to`. "
    "Cặp khóa chung: `step=h` (độ dài mỗi khoảng) hoặc `steps=n` (số khoảng, tức n+1 giá trị). Từ 2.3 mỗi lần gọi bắt đầu từ giá trị mặc định (trước đó `from`, `to`, `var`... của lần gọi trước "
    "được giữ lại khi bỏ khóa); thiếu `to` là một cảnh báo và chỉ có một giá trị (tại `from`).\n\n"
    "| Tên Lệnh | Cú Pháp | Ý Nghĩa / Chức Năng |\n| :--- | :--- | :--- |\n"
    "| `" + BS + "GeoSweep` | `" + BS + "GeoSweep{var=" + BS + "t, from=a, to=b, step=h}{mã}` hoặc `steps=n` | Lặp mã với `t = a, a+h, ...` đến hết `b` (mặc định `from=0`, `step=1`); `step` âm đếm ngược. Dùng để kiểm tra sự biến thiên hoặc dựng hình lặp. |\n"
    "| `" + BS + "GeoOptimize` | `" + BS + "GeoOptimize{var=" + BS + "t, from=a, to=b, steps=n, mode=max|min, target=id.attr, opt-var-out=tên, opt-val-out=tên}{mã}` | "
    "Cực đại (`mode=max`, mặc định) hoặc cực tiểu của `target` theo tham số: quét lưới `steps` khoảng (mặc định 50, hoặc `step=h`), rồi tinh chỉnh quanh mẫu tốt nhất bằng tìm kiếm tỉ lệ vàng (`tol`, `max-iter`). "
    "Tham số và giá trị cực trị lưu vào scalar `opt-var-out`, `opt-val-out`. |\n"
    "| `" + BS + "GeoLocusPlot` | `" + BS + "GeoLocusPlot[tùy chọn TikZ]{var=" + BS + "u, from=a, to=b, steps=n, point=id, cycle=true, path-out=tên}{mã}` | "
    "Chạy mã qua n+1 giá trị và nối các vị trí của điểm `point` thành đường quỹ tích TikZ (mặc định `steps=50`; `draw=false` chỉ lưu tọa độ vào `path-out`). |\n"
)
s = s[:a] + new + s[b:]
p.write_text(s, encoding="utf-8", newline="\n")

for rel in ("docs/fastgeo-api-reference.md", "api/fastgeo-api-reference.md"):
    p = ROOT / rel
    t = p.read_text(encoding="utf-8").replace("\r\n", "\n")

    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:60]
        t = t.replace(old, new)

    # \GeoSweep: syntax and keys
    a = t.index('<a id="geosweep"></a>')
    i = t.index("```latex\n", a) + len("```latex\n")
    j = t.index("```\n", i)
    t = t[:j] + BS + "GeoSweep{var=" + BS + "t, from=<a>, to=<b>, steps=<n>}{<code>}\n" + t[j:]
    k = t.index("**Họ khóa:**", a)
    t = t[:k] + ("**Mặc định mỗi lần gọi (từ 2.3).** `from=0`, `step=1`, không có `steps`; trước đó `from`, `to`, `var` của lần gọi trước được giữ khi bỏ khóa. "
                 "`steps=n` là n khoảng (n+1 giá trị) và thay `step`. Thiếu `to`: một cảnh báo và chỉ một giá trị. `step` âm đếm ngược; `step` dương với `from>to` không chạy lần nào.\n\n") + t[k:]
    rep("| `step` | Số thực / biểu thức l3fp | Bước quét số thực; locus dùng steps khi step=0. |\n\n<a id=\"keys-fastgeo-pred\"></a>",
        "| `step` | Số thực / biểu thức l3fp | Bước quét số thực; locus dùng steps khi step=0. |\n| `steps` | Số nguyên | Số khoảng (n+1 giá trị); đặt `step=(to-from)/n` (từ 2.3). |\n\n<a id=\"keys-fastgeo-pred\"></a>")
    # \GeoOptimize
    a = t.index('<a id="geooptimize"></a>')
    k = t.index("**Họ khóa:**", a)
    t = t[:k] + ("**Từ 2.3.** Mỗi lần gọi bắt đầu từ mặc định (`from=0`, `steps=50`, `mode=max`, `target`, `var` rỗng); `step=h` thay `steps` (số khoảng = |to-from|/h, làm tròn, ít nhất 1). "
                 "Thiếu `to` là một cảnh báo và chỉ thử `from`; thiếu `target` là một cảnh báo.\n\n") + t[k:]
    rep("| `steps` | Số nguyên | Số khoảng lấy mẫu; số mẫu thông thường là steps+1. |\n| `mode` | Chuỗi / token list | optimize: min/max;",
        "| `steps` | Số nguyên | Số khoảng lấy mẫu; số mẫu thông thường là steps+1. |\n| `step` | Số thực / biểu thức l3fp | Độ dài một khoảng lấy mẫu; thay `steps` khi dương (từ 2.3). |\n| `mode` | Chuỗi / token list | optimize: min/max;")
    rep("**Mặc định mỗi lần gọi:** `steps=50`, `mode=max`, `tol=1e-7`, `max-iter=40`; các tên đầu ra rỗng. Luôn chỉ định `var`, `from`, `to`, `target` rõ ràng.",
        "**Mặc định mỗi lần gọi:** `from=0`, `steps=50`, `step=0`, `mode=max`, `tol=1e-7`, `max-iter=40`; `var`, `target` và các tên đầu ra rỗng, `to` chưa đặt (cảnh báo). Nên chỉ định `var`, `from`, `to`, `target` rõ ràng.")
    # \GeoLocusPlot
    rep("**Mặc định mỗi lần gọi:** `style={blue,thick}`, `steps=50`, `step=0`, `draw=true`, `cycle=false`, `path-out={}`.",
        "**Mặc định mỗi lần gọi:** `from=0`, `style={blue,thick}`, `steps=50`, `step=0`, `draw=true`, `cycle=false`; `var`, `point`, `path-out` rỗng, `to` chưa đặt (cảnh báo, chỉ một vị trí). Từ 2.3 `var`, `from`, `to`, `point` của lần gọi trước không còn được giữ.")
    row = "| Chế độ mới |"
    nr = ("| Quét và tối ưu | `\\GeoSweep`, `\\GeoOptimize`, `\\GeoLocusPlot`: mỗi lần gọi bắt đầu từ giá trị mặc định (trước đó `from`, `to`, `var`, `target`, `point` của lần gọi trước được giữ khi bỏ khóa); `steps=` và `step=` dùng được cho cả ba | các mục lệnh tương ứng |\n")
    assert t.count(row) == 1
    t = t.replace(row, nr + row)
    p.write_text(t, encoding="utf-8", newline="\n")
print("done")
