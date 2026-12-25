#!/usr/bin/env python3
"""T7 và T9: so ảnh mọi hàm vẽ và kiểm đổi theme (Phụ lục C5).

    python tools/images.py --package <Gói> [--update] [--out-dir <thư mục>]
"""
import argparse
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from texrun import LIBRARY, TEMPLATES, compile_tex, discover, load_package, tex_env

MIN_NON_BG_SHARE = 0.001
MIN_DIFF_SHARE = 0.01
DPI = "50"
PROBE_THEME = TEMPLATES / "tctheme-probe.code.tex"


def read_ppm(path):
    """Điểm ảnh của tệp PPM P6: (rộng, cao, bytes)."""
    data = Path(path).read_bytes()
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


def non_bg_share(pixels, bg=(255, 255, 255), tolerance=4):
    """Tỉ lệ điểm ảnh khác màu nền."""
    return 1.0 - share(pixels, bg, tolerance=tolerance)


def diff_share(pixels_a, pixels_b, tolerance=4):
    """Tỉ lệ điểm ảnh khác nhau giữa hai ảnh cùng kích thước."""
    if len(pixels_a) != len(pixels_b):
        return 1.0
    diff = total = 0
    for i in range(0, len(pixels_a) - 2, 3):
        total += 1
        if any(abs(pixels_a[i + k] - pixels_b[i + k]) > tolerance for k in range(3)):
            diff += 1
    return diff / max(total, 1)


def md5_file(path):
    return hashlib.md5(Path(path).read_bytes()).hexdigest()


def parse_md5_file(path):
    """Đọc testfiles/figures.md5 -> dict {tên trang: md5}."""
    result = {}
    p = Path(path)
    if not p.is_file():
        return result
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        digest, name = line.split(None, 1)
        result[name.strip()] = digest.strip()
    return result


def _parse_md5_sets(path):
    """Đọc testfiles/figures.md5 -> dict {tên trang: tập md5 hợp lệ}."""
    result = {}
    p = Path(path)
    if not p.is_file():
        return result
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        digest, name = line.split(None, 1)
        result.setdefault(name.strip(), set()).add(digest.strip())
    return result


def format_md5_file(entries):
    """Định dạng dict {tên trang: md5} thành nội dung figures.md5."""
    return "\n".join(f"{digest}  {name}" for name, digest in sorted(entries.items())) + "\n"


def compare_pages(default_ppms, probe_ppms, default_pngs, expected_md5):
    """Kiểm 3 điều kiện C5(3) cho từng trang; trả (errors, md5_entries)."""
    errors = []
    entries = {}
    if not default_ppms:
        return ["[T7] không tạo được ảnh nào từ figures.tex"], entries
    if len(default_ppms) != len(probe_ppms):
        errors.append(f"[T9] số trang default ({len(default_ppms)}) khác probe ({len(probe_ppms)})")
    for idx, (def_ppm, prb_ppm, def_png) in enumerate(zip(default_ppms, probe_ppms, default_pngs), 1):
        page_name = f"page-{idx:02d}.png"
        w, h, def_px = read_ppm(def_ppm)
        _, _, prb_px = read_ppm(prb_ppm)
        fg = non_bg_share(def_px)
        if fg < MIN_NON_BG_SHARE:
            errors.append(f"[T7] {page_name}: ảnh trống ({w}x{h}, chỉ {fg:.2%} khác nền)")
        changed = diff_share(def_px, prb_px)
        if changed < MIN_DIFF_SHARE:
            errors.append(f"[T9] {page_name}: đổi theme probe ({w}x{h}, chỉ khác {changed:.2%} < 1%)")
        digest = md5_file(def_png)
        entries[page_name] = digest
        if expected_md5 is not None:
            want = expected_md5.get(page_name)
            if want is None:
                errors.append(f"[T7] {page_name}: thiếu dòng trong figures.md5 (MD5={digest})")
            else:
                allowed = want if isinstance(want, (set, frozenset, list, tuple)) else {want}
                if digest not in allowed:
                    errors.append(f"[T7] {page_name}: MD5 {digest} khác chuẩn {sorted(allowed)}")
    return errors, entries


def _render_figures(figures_tex, work, env, tag, probe=False):
    source = figures_tex.read_text(encoding="utf-8")
    if probe:
        probe_tex = PROBE_THEME.read_text(encoding="utf-8")
        source = source.replace(r"\begin{document}", probe_tex + "\n\\begin{document}", 1)
    compile_tex(work, source, env, engine="pdflatex", recorder=False)
    pdf = work / "job.pdf"
    ppm_prefix = work / f"{tag}-ppm"
    png_prefix = work / f"{tag}-png"
    subprocess.run(["pdftoppm", "-r", DPI, str(pdf), str(ppm_prefix)], check=True, capture_output=True)
    subprocess.run(["pdftoppm", "-r", DPI, "-png", str(pdf), str(png_prefix)], check=True, capture_output=True)
    return sorted(work.glob(f"{tag}-ppm*.ppm")), sorted(work.glob(f"{tag}-png*.png"))


def check_package(root, update=False, out_dir=None):
    """Chạy C5 cho một gói; thiếu pdftoppm là lỗi cứng."""
    if not shutil.which("pdftoppm"):
        return ["[T7] thiếu công cụ pdftoppm"]
    manifest = load_package(root)
    if not manifest.get("draw"):
        return []
    figures_tex = root / "bench" / "figures.tex"
    if not figures_tex.is_file():
        return [f"[T7] {root.name}: thiếu bench/figures.tex"]
    unpacked = (root / "build" / "unpacked").as_posix()
    core = (LIBRARY / "core" / "build" / "unpacked").as_posix()
    env = tex_env(TEXINPUTS=os.pathsep.join([".", unpacked, core, ""]))
    md5_path = root / "testfiles" / "figures.md5"

    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        def_ppms, def_pngs = _render_figures(figures_tex, work, env, "def", probe=False)
        prb_ppms, _ = _render_figures(figures_tex, work, env, "prb", probe=True)
        expected = None if update else _parse_md5_sets(md5_path)
        errors, entries = compare_pages(def_ppms, prb_ppms, def_pngs, expected)
        if update:
            md5_path.parent.mkdir(parents=True, exist_ok=True)
            md5_path.write_text(format_md5_file(entries), encoding="utf-8", newline="\n")
        if out_dir:
            dest = Path(out_dir)
            dest.mkdir(parents=True, exist_ok=True)
            for idx, png in enumerate(def_pngs, 1):
                shutil.copy2(png, dest / f"page-{idx:02d}.png")
    return errors


def check(work, name, env, compile_tex_fn=compile_tex, engine="pdflatex"):
    """Giữ chữ ký tương thích ngược cho lời gọi cũ từ check.py."""
    if not shutil.which("pdftoppm"):
        return ["[T7] thiếu công cụ pdftoppm"]
    pkg = LIBRARY / name
    if not pkg.is_dir():
        for cand in discover(LIBRARY):
            if load_package(cand).get("name") == name:
                pkg = cand
                break
    return check_package(pkg) if (pkg / "bench" / "figures.tex").is_file() else []


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    parser.add_argument("--package", required=True, help="tên thư mục gói")
    parser.add_argument("--update", action="store_true", help="ghi lại testfiles/figures.md5")
    parser.add_argument("--out-dir", help="chép PNG trang default ra thư mục này")
    args = parser.parse_args()

    root = Path(args.package) if Path(args.package).is_dir() else LIBRARY / args.package
    if not root.is_dir():
        sys.exit(f"không có gói `{args.package}`")
    errors = check_package(root, update=args.update, out_dir=args.out_dir)
    if errors:
        for err in errors:
            print(err)
        sys.exit(1)
    print("ảnh đạt")


if __name__ == "__main__":
    main()
