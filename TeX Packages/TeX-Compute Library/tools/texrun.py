"""Tiện ích dùng chung cho check.py, oracle.py và bench.py."""
import os
import subprocess
from pathlib import Path

LIBRARY = Path(__file__).resolve().parents[1]
TEMPLATES = LIBRARY / "tools" / "templates"


def discover(library=LIBRARY):
    """Mọi gói: core, *Compute và gói mẫu."""
    roots = [library / "core", *library.glob("*Compute"), *(library / "tools" / "templates").glob("*Compute")]
    return sorted((r for r in roots if (r / "package.toml").is_file()), key=lambda r: r.name)


def tex_env(**extra):
    return {**os.environ, **extra}


def run(command, cwd, env=None, timeout=1800):
    done = subprocess.run(command, cwd=cwd, env=env, capture_output=True, timeout=timeout)
    if done.returncode:
        output = (done.stdout + done.stderr).decode("utf-8", errors="replace")
        raise RuntimeError(f"`{' '.join(map(str, command))}` trả mã {done.returncode}\n{output[-3000:]}")


def compile_tex(work, source, env=None, engine="pdflatex", recorder=False):
    """Biên dịch `source` thành job.tex trong `work`, trả nội dung log."""
    (work / "job.tex").write_text(source, encoding="utf-8")
    command = [engine, "-interaction=nonstopmode", "-halt-on-error"]
    if recorder:
        command.append("-recorder")
    run([*command, "job.tex"], work, env)
    return (work / "job.log").read_text(encoding="utf-8", errors="replace")
