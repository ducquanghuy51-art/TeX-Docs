#!/usr/bin/env python3
"""How often does a lean triangle get completed in the documents of the repository? (phase 5)

Compiles every document of the golden manifest once with an instrumented COPY of fastgeo.sty that prints a line each
time a triangle is created and each time a lean triangle is completed on demand (with the reason).

  python bench/count_realizations.py
"""
from __future__ import annotations

import concurrent.futures as cf
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "qa"))
import golden  # noqa: E402


def instrumented() -> str:
    s = (ROOT / "fastgeo.sty").read_text(encoding="utf-8")
    a = r"""            \group_begin:
              \bool_gset_true:N \g__fastgeo_realizing_bool"""
    assert s.count(a) == 1
    s = s.replace(a, r"            \iow_term:e { FGREAL:#1:#2 }" + "\n" + a)
    b = r"""    \__fastgeo_ctx_pop:
  }

% Complete a lean triangle"""
    assert s.count(b) == 1
    s = s.replace(b, r"    \iow_term:e { FGTRI=\l__fastgeo_tri_id_tl | L\int_use:N \l__fastgeo_tri_level_int }" + "\n" + b)
    return s


def one(tex: Path, sty: Path):
    work = Path(tempfile.mkdtemp(prefix="fgreal_"))
    try:
        shutil.copy(sty, work / "fastgeo.sty")
        src = tex.read_text(encoding="utf-8", errors="replace").replace("../../fastgeo", "fastgeo")
        (work / tex.name).write_text(src, encoding="utf-8", newline="")
        env = dict(os.environ, max_print_line="10000")
        subprocess.run(["pdflatex", "-interaction=nonstopmode", tex.name], cwd=work, env=env, capture_output=True, timeout=300)
        log = (work / (tex.stem + ".log")).read_text(encoding="utf-8", errors="replace") if (work / (tex.stem + ".log")).exists() else ""
        tri = re.findall(r"FGTRI=([^|\s]+)\|L(\d)", log)
        real = re.findall(r"FGREAL:([^:\s]*):(\d)", log)
        return tex, tri, real
    finally:
        shutil.rmtree(work, ignore_errors=True)


def main():
    tmp = Path(tempfile.mkdtemp(prefix="fgreal_sty_"))
    sty = tmp / "fastgeo.sty"
    sty.write_text(instrumented(), encoding="utf-8", newline="\n")
    docs = golden.manifest()
    print("| document | triangles created | completed on demand (id: level) |")
    print("|---|---:|---|")
    total_t = total_r = 0
    with cf.ThreadPoolExecutor(max_workers=4) as ex:
        for tex, tri, real in sorted(ex.map(lambda d: one(d, sty), docs), key=lambda r: str(r[0])):
            if not tri:
                continue
            total_t += len(tri)
            total_r += len(real)
            print(f"| {golden.name_of(tex)} | {len(tri)} | {', '.join(f'{i}:{l}' for i, l in real) or '-'} |")
    print(f"\ntriangles created: {total_t}; completed on demand: {total_r}")


if __name__ == "__main__":
    main()
