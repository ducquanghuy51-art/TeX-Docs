"""Kiểm tra legacy.py (Phụ lục C7)."""
import sys
import tempfile
import types
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import legacy


class LegacyTest(unittest.TestCase):
    def test_parse_legacy_log(self):
        log = "noise\nLEGACY c0.sum = 3/4\nLEGACY c1.product = -2\nend\n"
        got = legacy.parse_legacy_log(log)
        self.assertEqual(got, {"c0.sum": "3/4", "c1.product": "-2"})

    def test_compare_results_match_known_and_unknown(self):
        profile = types.SimpleNamespace(
            KNOWN={"pair:1": "old bug"},
            normalize=lambda _field, text: text.replace(" ", ""),
        )
        cases = [
            ("", {}, ["sum"]),
            ("", {}, ["sum"]),
            ("", {}, ["sum"]),
        ]
        old_map = {"c0.sum": "3 / 4", "c1.sum": "1", "c2.sum": "5"}
        new_map = {"c0.sum": "3/4", "c1.sum": "2", "c2.sum": "6"}
        errors, explained = legacy.compare_results("pair", cases, old_map, new_map, profile)
        self.assertEqual(len(explained), 1)
        self.assertIn("pair:1.sum", explained[0])
        self.assertIn("old bug", explained[0])
        self.assertEqual(len(errors), 1)
        self.assertIn("pair:2.sum", errors[0])

    def test_load_profile_reads_module(self):
        with tempfile.TemporaryDirectory() as tmp:
            pkg = Path(tmp) / "SampleCompute"
            (pkg / "oracle").mkdir(parents=True)
            (pkg / "oracle" / "legacy.py").write_text(
                'OLD_DIR = "SampleCompute"\nOLD_PREAMBLE = ""\nSEED = 1\nKNOWN = {}\nCATEGORIES = {}\n',
                encoding="utf-8",
            )
            mod = legacy.load_profile(pkg)
            self.assertEqual(mod.OLD_DIR, "SampleCompute")


if __name__ == "__main__":
    unittest.main()
