"""Cổng G2 và G4 của bench.py."""
import unittest

from bench import regressions, self_test


def jobs(**values):
    found = {name.replace("_", "/"): {"seconds": s, "ratio": s, "source": "a"} for name, s in values.items()}
    return {"reference_s": 1.0, "jobs": found}  # máy chuẩn: tỉ số bằng số giây


class Regressions(unittest.TestCase):
    def test_slower_by_more_than_ten_percent(self):
        self.assertEqual(len(regressions(jobs(x_solve=1.0), jobs(x_solve=1.2))), 1)

    def test_within_limit(self):
        self.assertEqual(regressions(jobs(x_solve=1.0), jobs(x_solve=1.08)), [])

    def test_noise_floor(self):
        self.assertEqual(regressions(jobs(x_solve=0.02), jobs(x_solve=0.04)), [])

    def test_changed_job_is_not_compared(self):
        current = jobs(x_solve=2.0)
        current["jobs"]["x/solve"]["source"] = "b"
        self.assertEqual(regressions(jobs(x_solve=1.0), current), [])

    def test_load_limit_only_for_load(self):
        found = regressions({"jobs": {}}, jobs(x_load=0.6, x_solve=0.6))
        self.assertEqual(len(found), 1)
        self.assertIn("[G2] x/load", found[0])

    def test_self_test_sees_the_gate(self):
        compared, missed = self_test(jobs(x_solve=1.0), jobs(x_solve=1.0))
        self.assertEqual((compared, missed), (["x/solve"], []))


if __name__ == "__main__":
    unittest.main()
