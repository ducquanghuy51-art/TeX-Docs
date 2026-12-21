"""Khung so sánh gói cũ: hồ sơ, số ca và tính xác định (plan-007, 5.0a)."""
import random
import unittest

import compare_legacy as tool


class Profiles(unittest.TestCase):
    def test_linalg_has_606_cases(self):
        profile = tool.load_profile("linalg")
        self.assertEqual(sum(count for _, _, count in profile.CATEGORIES.values()), 606)

    def test_cases_are_deterministic(self):
        profile = tool.load_profile("linalg")
        generate, _view, _count = profile.CATEGORIES["systems"]
        first = [generate(random.Random(profile.SEED), i) for i in range(5)]
        again = [generate(random.Random(profile.SEED), i) for i in range(5)]
        self.assertEqual(first, again)

    def test_profile_contract(self):
        profile = tool.load_profile("linalg")
        for name in ("OLD", "NEW", "PACKAGE", "PREAMBLE", "CATEGORIES", "SEED", "BATCH",
                     "DUMP_OLD", "DUMP_NEW", "old_paths", "new_paths"):
            self.assertTrue(hasattr(profile, name), name)

    def test_unknown_profile(self):
        with self.assertRaises(SystemExit) as raised:
            tool.load_profile("nothing")
        self.assertIn("linalg", str(raised.exception))

    def test_old_names_for_the_bench(self):
        self.assertEqual((tool.OLD, tool.NEW, tool.BATCH), (tool.load_profile("linalg").OLD, tool.load_profile("linalg").NEW, 30))


if __name__ == "__main__":
    unittest.main()
