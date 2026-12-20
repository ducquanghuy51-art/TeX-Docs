"""Tài liệu (G5): bảng khóa khớp từ điển, ví dụ biên dịch được."""
import os
import re
import tempfile
import tomllib
import unittest
from pathlib import Path

import keytable
from texrun import LIBRARY, compile_tex, discover, run, tex_env

EXAMPLE = re.compile(r"^% \\begin\{verbatim\}\n(.*?)^% \\end\{verbatim\}", re.M | re.S)


class KeyTableTest(unittest.TestCase):
    def test_up_to_date(self):
        for root in discover(LIBRARY):
            if found := keytable.render(LIBRARY, root):
                self.assertEqual(found[0].read_text(encoding="utf-8"), found[1],
                                 "chạy python tools/keytable.py")


class ExampleTest(unittest.TestCase):
    def test_examples_compile(self):
        for root in discover(LIBRARY):
            examples = [(path.name, re.sub(r"^% {0,4}", "", block, flags=re.M))
                        for path in sorted((root / "src").glob("*.dtx"))
                        for block in EXAMPLE.findall(path.read_text(encoding="utf-8"))]
            if not examples:
                continue
            run(["l3build", "unpack"], root)
            unpacked = (root / "build" / "unpacked").as_posix()
            env = tex_env(TEXINPUTS=os.pathsep.join([".", unpacked, ""]))
            name = tomllib.loads((root / "package.toml").read_text(encoding="utf-8"))["name"]
            for engine in ("pdflatex", "lualatex"):
                for source, body in examples:
                    with self.subTest(engine=engine, file=source, first=body.split("\n", 1)[0]):
                        with tempfile.TemporaryDirectory() as tmp:
                            compile_tex(Path(tmp), "\\documentclass{article}\n\\usepackage{" + name
                                        + "}\n\\begin{document}\n" + body + "x\n\\end{document}\n",
                                        env, engine=engine)


if __name__ == "__main__":
    unittest.main()
