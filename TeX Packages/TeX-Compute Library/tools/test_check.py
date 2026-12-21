"""Chứng minh các quy tắc của check.py thật sự bắt lỗi (chạy trong tầng đầy đủ)."""
import shutil
import tempfile
import unittest
from pathlib import Path

import bench
import check
import oracle
from texrun import LIBRARY

SAMPLE = LIBRARY / "tools" / "templates" / "SampleCompute"


class FastRules(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / "SampleCompute"
        shutil.copytree(SAMPLE, self.root, ignore=shutil.ignore_patterns("build"))

    def errors(self):
        return "\n".join(check.fast(LIBRARY, [self.root]))

    def edit(self, relative, old, new):
        path = self.root / relative
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def add_code(self, relative, code):
        self.edit(relative, "%    \\end{macrocode}", code + "\n%    \\end{macrocode}")

    def test_clean_sample(self):
        self.assertEqual(self.errors(), "")

    def test_code_rules(self):
        cases = {
            "L1": "\\def\\x{1}",
            "L6": "\\textbf{x}",
            "L7": "\\RequirePackage{fastprob}",
            "A5": "\\__fastprob_urn_solve:",
        }
        original = (self.root / "src/fastsample-msg.dtx").read_text(encoding="utf-8")
        for rule, code in cases.items():
            with self.subTest(rule):
                self.add_code("src/fastsample-msg.dtx", code)
                self.assertIn(f"[{rule}]", self.errors())
                (self.root / "src/fastsample-msg.dtx").write_text(original, encoding="utf-8")

    def test_driver_hardcoded_style(self):
        self.add_code("drivers/fastsample-draw.dtx", "\\tl_new:N \\c_red_tl red")
        self.assertIn("[H1]", self.errors())

    def test_bench_recipe(self):
        (self.root / "bench" / "load.tex").write_text("x", encoding="utf-8")
        self.assertIn("[G2]", self.errors())
        self.root.joinpath("bench", "load.tex").unlink()
        self.assertIn("[G2]", self.errors())

    def test_extra_entry(self):
        (self.root / "attic").mkdir()
        self.assertIn("`attic`", self.errors())

    def test_banned_module_name(self):
        self.edit("package.toml", "msg = []", "msg = []\nbatch2 = []")
        self.assertIn("[S5]", self.errors())

    def test_unregistered_and_untested_command(self):
        self.edit("package.toml", "[drivers]",
                  '[commands.SampleSolve]\ngroup = "N3"\nlevel = "basic"\n'
                  'status = "stable"\nkeys = ["id", "nope"]\n\n[drivers]')
        errors = self.errors()
        for rule in ("[6.7]", "[K6]", "[T2]"):
            self.assertIn(rule, errors)

    def test_contract_drift(self):
        self.edit("testfiles/contract-load-01.lvt", "loads-without-options", "changed")
        self.assertIn("[T3]", self.errors())


class Tools(unittest.TestCase):
    def test_oracle_reports_mismatch(self):
        cases = [("\\int_eval:n{2+3}", "5"), ("\\int_eval:n{2+2}", "5")]
        self.assertEqual(oracle.compare(cases), [("\\int_eval:n{2+2}", "5", "4")])

    def test_regressions(self):
        base = {"jobs": {"A/load": {"ratio": 0.5}, "A/loop": {"ratio": 1.0}}}
        current = {"reference_s": 1.0, "jobs": {
            "A/load": {"seconds": 0.52, "ratio": 0.52},
            "A/loop": {"seconds": 1.3, "ratio": 1.3},
        }}
        found = bench.regressions(base, current)
        self.assertEqual([f[:4] for f in found], ["[G2]", "[G4]"])


if __name__ == "__main__":
    unittest.main()
