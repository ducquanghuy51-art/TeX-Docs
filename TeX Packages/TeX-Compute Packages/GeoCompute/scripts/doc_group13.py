"""One-off: section 13 of COMMANDS.md ("added in 2.3") was written before sections 3-12 were brought up to date; it repeated tables that now
live in their own sections and ended with a footer that says sections 1-12 are not rewritten.  Replace it by a map of what 2.3 added,
pointing at the section of each item, and keep the GeoSetup / GeoAutoClip key table (which has no other home)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BS = chr(92)
p = ROOT / "api" / "COMMANDS.md"
s = p.read_text(encoding="utf-8").replace("\r\n", "\n")
a = s.index("## 13. Lệnh, chế độ và khóa thêm ở bản 2.3")
new = (
    "## 13. Bản Đồ Phần Thêm Ở Bản 2.3\n\n"
    "Mục này chỉ liệt kê **những gì bản 2.3 thêm hoặc đổi so với 2.2.0** và chỉ tới mục chứa cú pháp đầy đủ; các mục 3-12 ở trên đã được cập nhật cho 2.3. "
    "Thay đổi hành vi và cách quay về cũ: `UPGRADING.md`; lịch sử đầy đủ: `CHANGELOG.md`; ví dụ chạy được: Phần IV của sổ tay (`reference-commands.tex`, sinh từ `tools/reference_data.py`).\n\n"
    "### 13.1 Lệnh mới\n\n"
    "| Lệnh | Mục | Ghi chú |\n| :--- | :--- | :--- |\n"
    "| `" + BS + "GeoAssertParallel`, `Midpoint`, `EqualDistances`, `Bisector`, `Supplementary`, `Power`, `EqualPower`, `Between`, `Inside` | 9.A | cùng quy ước `[tùy chọn]{danh sách}`; đối số không xác định cho FAIL với sai số `nan` |\n"
    "| `" + BS + "GeoIfInside` | 9.B | `{P,A,B,C}{then}{else}` hoặc `{P}{A,B,C}{then}{else}` |\n"
    "| `" + BS + "GeoRotation`, `" + BS + "GeoReflection` | 5 | quay và đối xứng điểm, đường thẳng, đường tròn |\n\n"
    "### 13.2 Chế độ mới\n\n"
    "| Chế độ | Mục | Ghi chú |\n| :--- | :--- | :--- |\n"
    "| `" + BS + "GeoSolve`: `tangent-points`, `arc-midpoint`, `segment-segment-intersect`, `segment-circle-intersect` (khóa `domain=segment|ray|line`), `reflect` với `line=`, `parallel-tangents`, `isogonal-line`, `angle-copy`, `line-bisector` | 7 | `tangent-points`, `parallel-tangents` có hai kết quả: dùng `points-out`, `lines-out` (`id=` ở đó là một cảnh báo) |\n"
    "| `" + BS + "GeoPoint{type=parallelogram, of={A,B,C}}` (đỉnh thứ tư `A + C - B`) và `type=tangent-contact, of={K1,K2}` (tiếp điểm của hai đường tròn tiếp xúc) | 2 | kết quả không xác định (`nan`) kèm cảnh báo khi hai đường tròn không tiếp xúc |\n"
    "| dạng key–value của tám lệnh dựng cốt lõi (`" + BS + "GeoOrthocenter{id=H, of={A,B,C}}`...) | 3 | dạng vị trí cũ không đổi |\n"
    "| phép biến hình cho đường thẳng và đường tròn (`line=`, `circle=`, `object=`); nghịch đảo đường thẳng và đường tròn | 5 | |\n"
    "| `steps=` và `step=` cho `" + BS + "GeoSweep`, `" + BS + "GeoOptimize`, `" + BS + "GeoLocusPlot` | 10 | |\n\n"
    "### 13.3 Khóa mới\n\n"
    "| Khóa | Ý nghĩa |\n| :--- | :--- |\n"
    "| `" + BS + "GeoSetup{compat=2.1|2.2|2.3}` | `2.2` và `2.1` phục hồi hành vi cũ (xem `UPGRADING.md`); mặc định `2.3` |\n"
    "| `assert-legacy` | `" + BS + "GeoAssert...` và `" + BS + "GeoIf...` bỏ qua đối tượng thừa như trước 2.3 (kèm cảnh báo) |\n"
    "| `snap-zero` | tọa độ giao điểm nhỏ hơn 1e-13 kích thước hình là 0 (nhiễu làm tròn); mặc định bật |\n"
    "| `preamble-commands` | định nghĩa tám lệnh vỏ bọc ngay ở preamble |\n"
    "| `" + BS + "GeoAutoClip[fit-width=, fit-height=]` | đặt đơn vị của hình để hộp cắt đạt kích thước cho trước |\n"
    "| `" + BS + "GeoAutoClip[outlier-factor=, outlier-arrows=, outlier-style=]` | loại điểm xa khỏi hộp, tùy chọn vẽ mũi tên |\n"
    "| `" + BS + "GeoSolve{id=...}` | khóa kết quả chung cho mọi `type` (số, điểm, đường thẳng, đường tròn) |\n\n"
    "### 13.4 Hành vi đổi (chi tiết ở `UPGRADING.md`)\n\n"
    "- `" + BS + "GeoAssert...` và `" + BS + "GeoIf...` kiểm tra mọi đối tượng và số đối tượng.\n"
    "- Đường thẳng qua hai điểm trùng nhau (và trung trực của hai điểm trùng nhau) là không xác định (`nan`), không phải `0x + 0y + 0 = 0`; `legacy-zero=true` giữ số 0.\n"
    "- Trục đẳng phương của hai đường tròn đồng tâm là không xác định (`nan`).\n"
    "- `" + BS + "GeoSweep`, `" + BS + "GeoOptimize`, `" + BS + "GeoLocusPlot` bắt đầu mỗi lần gọi từ giá trị mặc định.\n"
    "- Lệnh vẽ và nhãn bỏ qua điểm không xác định (một cảnh báo) thay vì vẽ tại (0,0) hoặc làm TeX dừng.\n\n"
    "---\n\n"
    "*Các mục 3-12 được cập nhật cho bản 2.3; mục 1 và 2 còn ghi `{...}` thay cho cú pháp cụ thể (xem `docs/fastgeo-api-reference.md`).*\n"
)
s = s[:a] + new
p.write_text(s, encoding="utf-8", newline="\n")
print("done")
