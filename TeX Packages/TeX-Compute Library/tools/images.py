"""T7 và T9: kiểm tra ảnh của hình vẽ và lời giải."""
import os
import shutil
import subprocess
from pathlib import Path

BODY = (
    "\\LPDefineRegion{id=R, ineq={x+y<=3, x>=0, y>0}}\\LPSolveRegion{id=R}\n"
    "\\LPDrawRegion{id=R}\n\\LPExplainRegion{id=R}\n"
)


def read_ppm(path):
    """Điểm ảnh của tệp PPM P6: (rộng, cao, bytes)."""
    data = path.read_bytes()
    fields, position = [], 0
    while len(fields) < 4:
        while data[position:position + 1].isspace():
            position += 1
        end = position
        while not data[end:end + 1].isspace():
            end += 1
        fields.append(data[position:end])
        position = end
    assert fields[0] == b"P6", "không phải PPM P6"
    return int(fields[1]), int(fields[2]), data[position + 1:]


def share(pixels, colour, tolerance=4):
    """Tỉ lệ điểm ảnh có màu gần `colour`."""
    count = total = 0
    for i in range(0, len(pixels) - 2, 3):
        total += 1
        if all(abs(pixels[i + k] - colour[k]) <= tolerance for k in range(3)):
            count += 1
    return count / max(total, 1)


def render(work, name, theme, engine, env, compile_tex, tag):
    select = f"\\TCTheme{{name={theme}}}\n" if theme else ""
    source = ("\\documentclass{article}\n\\usepackage[draw,explain]{" + name + "}\n"
              "\\ExplSyntaxOn\\tl_set:Nn\\l_tc_locale_tl{en}\\ExplSyntaxOff\n"
              "\\pagestyle{empty}\n\\begin{document}\n" + select + BODY + "\\end{document}\n")
    compile_tex(work, source, env, engine=engine, recorder=False)
    prefix = work / tag
    subprocess.run(["pdftoppm", "-r", "30", "-f", "1", "-l", "1", str(work / "job.pdf"), str(prefix)],
                   check=True, capture_output=True)
    found = sorted(work.glob(f"{tag}*.ppm"))
    if not found:
        raise RuntimeError("pdftoppm không tạo ảnh")
    return read_ppm(found[0])


def check(work, name, env, compile_tex, engine="pdflatex"):
    """Trả về danh sách lỗi; bỏ qua nếu máy không có pdftoppm."""
    if not shutil.which("pdftoppm"):
        if os.environ.get("CI"):  # trên Actions không được bỏ qua
            return ["[T7] máy CI không có pdftoppm"]
        print("  ảnh: bỏ qua (không có pdftoppm)", flush=True)
        return []
    errors = []
    first = render(work, name, "", engine, env, compile_tex, "a")
    again = render(work, name, "", engine, env, compile_tex, "b")
    dark = render(work, name, "chalkboard-edu", engine, env, compile_tex, "c")
    white = share(first[2], (255, 255, 255))
    if white > 0.999:
        errors.append("[T7] ảnh mặc định trống")
    if first != again:
        errors.append("[T7] hai lần dựng cùng một tài liệu cho ảnh khác nhau")
    if dark == first:
        errors.append("[T9] đổi theme không làm đổi ảnh")
    if share(dark[2], (0x1F, 0x3A, 0x33)) < 0.01:
        errors.append("[T9] theme nền tối không tô màu nền của hình và lời giải")
    print(f"  ảnh: {first[0]}x{first[1]}, trắng {white:.2f}, nền tối {share(dark[2], (0x1F, 0x3A, 0x33)):.2f}", flush=True)
    return errors
