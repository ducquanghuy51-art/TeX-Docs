"""One-off: group 12 (code display).  Nothing to change in the code; the table was inaccurate: \\GeoVerbatimSetup sets fancyvrb defaults for ALL
later verbatim environments (line numbers included), GeoCode needs fancyvrb loaded before \\begin{document}.  Write what they do."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BS = chr(92)

p = ROOT / "api" / "COMMANDS.md"
s = p.read_text(encoding="utf-8").replace("\r\n", "\n")
a = s.index("## 12. Môi Trường")
b = s.index("## 13.", a)
new = (
    "## 12. Môi Trường Trình Bày Mã Lệnh & Tiện Ích Văn Bản\n\n"
    "Ba mục này chỉ phục vụ trình bày mã nguồn trong tài liệu; chúng không dựng hay tính hình học. `GeoCode` cần gói `fancyvrb` được nạp **trước** `" + BS + "begin{document}` "
    "(nếu không, `" + BS + "begin{GeoCode}` là lỗi \"Environment GeoCode undefined\": bộ quét verbatim của LaTeX chỉ dừng ở `" + BS + "end{verbatim}` nên không có phương án thay thế).\n\n"
    "| Tên Lệnh / Môi Trường | Cú Pháp | Ý Nghĩa / Chức Năng |\n| :--- | :--- | :--- |\n"
    "| `GeoCode` *(môi trường)* | `" + BS + "begin{GeoCode}[tùy chọn fancyvrb] ... " + BS + "end{GeoCode}` | Hiển thị nguyên văn mã nguồn (verbatim của `fancyvrb`): đánh số dòng bên trái (`numbersep=5pt`), cỡ chữ `" + BS + "small`, `commandchars=none` nên `" + BS + "`, `{`, `}` là ký tự thường. "
    "Tùy chọn trong `[...]` ghi đè mặc định (ví dụ `[fontsize=" + BS + "scriptsize, numbers=none]`). Được định nghĩa ở `" + BS + "begin{document}` nếu `fancyvrb` đã nạp và tên `GeoCode` chưa bị dùng. |\n"
    "| `" + BS + "GeoCodeRule` | `" + BS + "GeoCodeRule[màu]` | Kẻ đường ngang dài bằng `" + BS + "linewidth`, dày 0.6pt, màu mặc định `gray!40` (cần `xcolor` hoặc `color`; không có thì nét đen). |\n"
    "| `" + BS + "GeoVerbatimSetup` | `" + BS + "GeoVerbatimSetup` | Gọi `" + BS + "fvset{commandchars=none, numbers=left, numbersep=6pt}`: đặt mặc định cho **mọi** môi trường verbatim của `fancyvrb` từ đó về sau (kể cả `Verbatim` của bạn, nay có số dòng). Không nhận đối số; không làm gì nếu `fancyvrb` chưa nạp. |\n\n"
)
s = s[:a] + new + s[b:]
p.write_text(s, encoding="utf-8", newline="\n")

for rel in ("docs/fastgeo-api-reference.md", "api/fastgeo-api-reference.md"):
    p = ROOT / rel
    t = p.read_text(encoding="utf-8").replace("\r\n", "\n")
    a = t.index('<a id="geoverbatimsetup"></a>')
    k = t.index("**Tham số**", a)
    t = t[:k] + ("**Phạm vi.** `\\fvset` đặt mặc định **toàn cục** cho mọi môi trường verbatim của `fancyvrb` từ điểm gọi về sau, không chỉ `GeoCode`: sau lệnh này `Verbatim` của chính bạn cũng có số dòng. "
                 "Muốn đổi cho một khối, đặt tùy chọn ngay trong `\\begin{GeoCode}[...]`. Không làm gì nếu `fancyvrb` chưa được nạp.\n\n") + t[k:]
    a = t.index('<a id="geocode"></a>')
    k = t.index("**Tham số**", a)
    t = t[:k] + ("**Điều kiện.** Cần nạp `fancyvrb` trước `\\begin{document}`; nếu không môi trường không tồn tại (lỗi \"Environment GeoCode undefined\"), vì bộ quét verbatim của LaTeX chỉ dừng ở `\\end{verbatim}` "
                 "nên không có phương án thay thế mà không cần gói. Ký tự điều khiển bị tắt (`commandchars=none`): `\\`, `{`, `}` là ký tự thường.\n\n") + t[k:]
    p.write_text(t, encoding="utf-8", newline="\n")
print("done")
