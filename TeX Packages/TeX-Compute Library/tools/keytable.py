#!/usr/bin/env python3
"""Bảng khóa trong tài liệu, sinh từ từ điển khóa (plan-003, 6.8).

    python tools/keytable.py          # ghi lại bảng trong <name>.dtx
"""
import tomllib

from texrun import LIBRARY, discover

BEGIN, END = "% BEGIN KEYS\n", "% END KEYS\n"


def table(library, root):
    """Bảng các khóa mà lệnh của gói nhận; gói chưa có lệnh thì bảng rỗng."""
    shared = tomllib.loads((library / "keys.toml").read_text(encoding="utf-8"))
    manifest = tomllib.loads((root / "package.toml").read_text(encoding="utf-8"))
    keys = {**shared, **manifest.get("keys", {})}
    used = sorted({k for spec in manifest.get("commands", {}).values() for k in spec.get("keys", [])})
    lines = [r"\begin{center}", r"\begin{tabular}{@{}llll@{}}",
             r"Key & Type & Default & Meaning \\", r"\hline"]
    for name in used:
        spec = keys[name]
        kind = " / ".join(spec["choices"]) if "choices" in spec else spec["type"]
        default = f"|{spec['default']}|" if "default" in spec else "--"
        lines.append(f"|{name}| & {kind} & {default} & {spec['meaning']} \\\\")
    lines += [r"\end{tabular}", r"\end{center}"]
    return "".join(f"% {line}\n" for line in lines)


def render(library, root):
    """Trả (tệp, nội dung đúng) hoặc None nếu gói không có chỗ đặt bảng."""
    name = tomllib.loads((root / "package.toml").read_text(encoding="utf-8"))["name"]
    path = root / "src" / f"{name}.dtx"
    text = path.read_text(encoding="utf-8")
    if BEGIN not in text:
        return None
    head, rest = text.split(BEGIN, 1)
    return path, head + BEGIN + table(library, root) + END + rest.split(END, 1)[1]


if __name__ == "__main__":
    for package in discover(LIBRARY):
        if found := render(LIBRARY, package):
            found[0].write_text(found[1], encoding="utf-8", newline="\n")
