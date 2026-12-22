"""Kiểm tra oracle.py (Phụ lục C4)."""
import io
import sys
import types
import unittest
from contextlib import redirect_stdout
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import oracle


class OracleHelpersTest(unittest.TestCase):
    def test_rat_val_and_text(self):
        self.assertEqual(oracle.rat_val(Fraction(5, 1)), "5")
        self.assertEqual(oracle.rat_val(Fraction(-6, 8)), "-3/4")
        self.assertEqual(oracle.rat_text(Fraction(3, 7)), "3/7")

    def test_point_val_and_list_val(self):
        self.assertEqual(oracle.point_val(Fraction(1), Fraction(-3, 2)), "(1, -3/2)")
        self.assertEqual(oracle.list_val(["1", "-2/3", "5"]), "1, -2/3, 5")

    def test_parse_kv_with_braces(self):
        got = oracle.parse_kv("a = 3/4, items = {red = 5, blue = 3}, replace")
        self.assertEqual(got, {"a": "3/4", "items": "{red = 5, blue = 3}", "replace": "true"})

    def test_values_match_exact_and_real(self):
        self.assertTrue(oracle._values_match("-3/4", "-3/4", "rat", 1e-9))
        self.assertFalse(oracle._values_match("-3/4", "-0.75", "rat", 1e-9))
        self.assertTrue(oracle._values_match(1.0, "1.0000000005", "real", 1e-9))
        self.assertFalse(oracle._values_match(1.0, "1.01", "real", 1e-9))

    def test_self_test_ok(self):
        mod = types.SimpleNamespace(
            solve=lambda a, b: {"sum": oracle.rat_val(a + b)},
            EXAMPLES=[({"a": Fraction(1, 2), "b": Fraction(1, 2)}, {"sum": "1"})],
            cases=lambda rng, n: [{"a": Fraction(1, 3), "b": Fraction(2, 3)} for _ in range(n)],
        )
        buf = io.StringIO()
        with redirect_stdout(buf):
            oracle._self_test(mod)
        self.assertEqual(buf.getvalue().strip(), "OK")


if __name__ == "__main__":
    unittest.main()
