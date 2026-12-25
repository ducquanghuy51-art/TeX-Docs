"""Tiện ích dùng chung cho check.py, tcgen.py, oracle.py và bench.py."""
import os
import subprocess
import tomllib
from pathlib import Path

LIBRARY = Path(__file__).resolve().parents[1]
TEMPLATES = LIBRARY / "tools" / "templates"


def discover(library=LIBRARY):
    """Mọi thư mục có package.toml; core đứng đầu."""
    candidates = [
        library / "core",
        *library.glob("*Compute"),
        *(library / "tools" / "templates").glob("*Compute"),
    ]
    found = {r.resolve(): r for r in candidates if (r / "package.toml").is_file()}
    return sorted(found.values(), key=lambda r: (r.name != "core", r.name))


def load_package(root):
    """Đọc package.toml của gói tại `root`."""
    return tomllib.loads((Path(root) / "package.toml").read_text(encoding="utf-8"))


def load_keys(library=LIBRARY):
    """Đọc từ điển khóa từ keys.toml (hỗ trợ cả `[keys.<tên>]` và cấp gốc)."""
    data = tomllib.loads((Path(library) / "keys.toml").read_text(encoding="utf-8"))
    if isinstance(data.get("keys"), dict) and "type" not in data["keys"]:
        return data["keys"]
    return data


def tex_env(**extra):
    return {**os.environ, **extra}


def run(command, cwd, env=None, timeout=1800):
    done = subprocess.run(command, cwd=cwd, env=env, capture_output=True, timeout=timeout)
    if done.returncode:
        output = (done.stdout + done.stderr).decode("utf-8", errors="replace")
        raise RuntimeError(f"`{' '.join(map(str, command))}` trả mã {done.returncode}\n{output[-3000:]}")


def compile_tex(work, source, env=None, engine="pdflatex", recorder=False, timeout=1800):
    """Biên dịch `source` thành job.tex trong `work`, trả nội dung log."""
    (work / "job.tex").write_text(source, encoding="utf-8")
    command = [engine, "-interaction=nonstopmode", "-halt-on-error"]
    if recorder:
        command.append("-recorder")
    run([*command, "job.tex"], work, env, timeout=timeout)
    return (work / "job.log").read_text(encoding="utf-8", errors="replace")
